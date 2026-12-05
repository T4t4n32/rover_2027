#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Herramienta de Diagnóstico, Análisis y Renderizado 3D para Robótica (ROS 2 / URDF).
Proyecto: Rover JJSS 7369

Capacidades:
- Escaneo y catálogo de archivos 3D (STL, STEP, STP, SLDASM, SLDPRT, DXF, OBJ).
- Detección y auto-reparación en memoria de headers con padding nulo (anomalía de disco/exportador).
- Métricas físicas exactas: Bounding Box (X,Y,Z), Volumen, Área, Centro de Masa y Tensor de Inercia.
- Generación de snippets XML listos para tags <inertial> de URDF / Gazebo.
- Renderizado automático multi-vista (Isométrica, Superior, Frontal, Lateral) con sombreado de normales.
- Generación de reportes técnicos ejecutivos en Markdown.
"""

import os
import sys
import argparse
import struct
import io
import tempfile
from pathlib import Path
import numpy as np

# Configuración de matplotlib sin GUI para entorno de servidor / terminal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

try:
    import trimesh
except ImportError:
    print("ERROR: 'trimesh' no está instalado. Ejecute en su .venv: pip install trimesh")
    sys.exit(1)

try:
    import gmsh
    GMSH_AVAILABLE = True
except ImportError:
    GMSH_AVAILABLE = False

# Densidades estándar en g/cm³ para cálculo de masa e inercia
DENSITIES = {
    'pla': 1.25,        # Impresión 3D PLA
    'petg': 1.27,       # Impresión 3D PETG
    'abs': 1.05,        # Impresión 3D ABS
    'al6061': 2.70,     # Aluminio 6061-T6
    'steel': 7.85,      # Acero estructural
    'acrylic': 1.18,    # Acrílico / PMMA
    'delrin': 1.42,     # Acetal / POM (engranajes mecanizados)
}

def sanitize_stl_bytes(data: bytes):
    """
    Detecta y remueve padding de bytes nulos al inicio de archivos STL binarios.
    Retorna los bytes limpios y el offset donde inicia el STL válido.
    """
    first_nz = next((i for i, b in enumerate(data) if b != 0), None)
    if first_nz is None:
        return None, 0
    
    # Si ya empieza en 0, verificar si el header coincide con tamaño de archivo
    if first_nz == 0:
        return data, 0
    
    # Si tiene ceros iniciales, verificar si a partir del offset es un STL binario válido
    candidate = data[first_nz:]
    if len(candidate) >= 84:
        num_triangles = struct.unpack('<I', candidate[80:84])[0]
        expected_len = 84 + num_triangles * 50
        if len(candidate) == expected_len:
            return candidate, first_nz
        
    return candidate, first_nz

def sanitize_step_bytes(data: bytes):
    """
    Detecta y remueve padding de bytes nulos al inicio de archivos STEP (ISO-10303-21).
    """
    iso_idx = data.find(b'ISO-10303-21')
    if iso_idx != -1:
        return data[iso_idx:], iso_idx
    return data, 0

def load_mesh_from_step(file_path: Path):
    """
    Carga un archivo STEP usando OpenCASCADE via Gmsh y lo convierte en una malla trimesh.
    """
    if not GMSH_AVAILABLE:
        return None, "gmsh no está disponible para procesar STEP"
    
    with open(file_path, 'rb') as f:
        data = f.read()
    
    clean_data, offset = sanitize_step_bytes(data)
    if offset == -1 and b'ISO-10303-21' not in clean_data:
        return None, "Encabezado ISO-10303-21 no encontrado en el archivo STEP"
    
    with tempfile.NamedTemporaryFile(suffix='.step', delete=False) as tmp:
        tmp.write(clean_data)
        tmp_step = tmp.name
        
    tmp_stl = tmp_step.replace('.step', '.stl')
    try:
        gmsh.initialize()
        gmsh.option.setNumber('General.Verbosity', 0)
        gmsh.model.occ.importShapes(tmp_step)
        gmsh.model.occ.synchronize()
        
        # Malla superficial con calidad adecuada
        gmsh.option.setNumber('Mesh.CharacteristicLengthMin', 0.5)
        gmsh.option.setNumber('Mesh.CharacteristicLengthMax', 5.0)
        gmsh.model.mesh.generate(2)
        gmsh.write(tmp_stl)
        gmsh.finalize()
        
        mesh = trimesh.load(tmp_stl)
        return mesh, None
    except Exception as e:
        if gmsh.isInitialized():
            gmsh.finalize()
        return None, f"Error en tessellation OpenCASCADE/Gmsh: {e}"
    finally:
        if os.path.exists(tmp_step):
            os.remove(tmp_step)
        if os.path.exists(tmp_stl):
            os.remove(tmp_stl)

def load_mesh_from_stl(file_path: Path):
    """
    Carga un archivo STL con tolerancia a headers corruptos / con ceros iniciales.
    """
    with open(file_path, 'rb') as f:
        raw_data = f.read()
    
    clean_data, offset = sanitize_stl_bytes(raw_data)
    if clean_data is None:
        return None, "Archivo vacío o solo contiene bytes nulos"
    
    try:
        mesh = trimesh.load(io.BytesIO(clean_data), file_type='stl')
        return mesh, None
    except Exception as e:
        # Intento fallback directo
        try:
            mesh = trimesh.load(str(file_path))
            return mesh, None
        except Exception as e2:
            return None, f"Fallo al cargar STL: {e} / {e2}"

def render_mesh_multiview(mesh, output_png_path: Path, title: str):
    """
    Genera un render en imagen 2x2 (Isométrica, Superior, Frontal, Lateral)
    con iluminación difusa basada en vectores normales de caras.
    """
    fig, axes = plt.subplots(2, 2, figsize=(12, 10), subplot_kw={'projection': '3d'})
    
    # Vector de luz direccional (desde arriba a la derecha y al frente)
    light = np.array([0.5, 0.5, 1.0])
    light = light / np.linalg.norm(light)
    
    # Shading con normales
    normals = mesh.face_normals
    intensity = np.clip(np.dot(normals, light), 0.25, 1.0)
    base_color = np.array([0.15, 0.48, 0.82]) # Azul ingeniería
    colors = intensity[:, np.newaxis] * base_color

    views = [
        (axes[0, 0], 30, 45, 'Vista Isométrica (30°, 45°)'),
        (axes[0, 1], 90, 0,  'Vista Superior (Z-X/Y)'),
        (axes[1, 0], 0, 0,   'Vista Frontal (X-Z)'),
        (axes[1, 1], 0, 90,  'Vista Lateral (Y-Z)')
    ]
    
    verts = mesh.vertices
    faces = mesh.faces
    
    # Calcular centro y rango para escalado uniforme
    max_range = np.array([
        verts[:, 0].max() - verts[:, 0].min(),
        verts[:, 1].max() - verts[:, 1].min(),
        verts[:, 2].max() - verts[:, 2].min()
    ]).max() / 2.0

    mid_x = (verts[:, 0].max() + verts[:, 0].min()) * 0.5
    mid_y = (verts[:, 1].max() + verts[:, 1].min()) * 0.5
    mid_z = (verts[:, 2].max() + verts[:, 2].min()) * 0.5

    for ax, elev, azim, v_title in views:
        poly = Poly3DCollection(verts[faces], facecolors=colors, edgecolors='k', linewidths=0.1, alpha=0.95)
        ax.add_collection3d(poly)
        ax.view_init(elev=elev, azim=azim)
        
        ax.set_xlim(mid_x - max_range, mid_x + max_range)
        ax.set_ylim(mid_y - max_range, mid_y + max_range)
        ax.set_zlim(mid_z - max_range, mid_z + max_range)
        
        ax.set_title(v_title, fontsize=10, fontweight='bold', pad=2)
        ax.set_axis_off()

    dims = mesh.extents
    fig.suptitle(f"{title}\nDimensiones: {dims[0]:.2f} x {dims[1]:.2f} x {dims[2]:.2f} mm | Caras: {len(faces)}", 
                 fontsize=12, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    output_png_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(str(output_png_path), dpi=130, bbox_inches='tight')
    plt.close(fig)

def analyze_mesh(mesh, density_g_cm3: float = 1.25):
    """
    Calcula propiedades físicas completas para URDF y simulación.
    """
    dims = mesh.extents  # [dx, dy, dz] en mm
    vol_mm3 = mesh.volume if mesh.is_watertight else abs(mesh.convex_hull.volume)
    vol_cm3 = vol_mm3 / 1000.0
    mass_g = vol_cm3 * density_g_cm3
    mass_kg = mass_g / 1000.0
    
    com_mm = mesh.center_mass if mesh.is_watertight else mesh.centroid
    area_mm2 = mesh.area
    
    # Tensor de inercia
    # Trimesh calcula inercia asumiendo densidad = 1.0 en sus unidades.
    # Si las unidades son mm, convertimos a metros para URDF (SI: kg*m²).
    scale_m = 0.001
    scaled_mesh = mesh.copy()
    scaled_mesh.apply_scale(scale_m)
    scaled_mesh.density = density_g_cm3 * 1000.0  # kg/m³
    
    if mesh.is_watertight:
        inertia_tensor = scaled_mesh.moment_inertia
        com_m = scaled_mesh.center_mass
    else:
        inertia_tensor = scaled_mesh.convex_hull.moment_inertia
        com_m = scaled_mesh.centroid

    return {
        'dims_mm': dims,
        'bounds_mm': mesh.bounds,
        'area_mm2': area_mm2,
        'volume_cm3': vol_cm3,
        'mass_kg': mass_kg,
        'com_mm': com_mm,
        'com_m': com_m,
        'is_watertight': mesh.is_watertight,
        'vertices': len(mesh.vertices),
        'faces': len(mesh.faces),
        'inertia': {
            'ixx': inertia_tensor[0, 0],
            'iyy': inertia_tensor[1, 1],
            'izz': inertia_tensor[2, 2],
            'ixy': inertia_tensor[0, 1],
            'ixz': inertia_tensor[0, 2],
            'iyz': inertia_tensor[1, 2],
        }
    }

def generate_urdf_snippet(link_name: str, metrics: dict, mesh_rel_path: str):
    """
    Genera un snippet XML URDF oficial con <inertial>, <visual> y <collision>.
    """
    m = metrics
    ixx = m['inertia']['ixx']
    iyy = m['inertia']['iyy']
    izz = m['inertia']['izz']
    ixy = m['inertia']['ixy']
    ixz = m['inertia']['ixz']
    iyz = m['inertia']['iyz']
    cx, cy, cz = m['com_m']
    mass = m['mass_kg']

    xml = f"""  <link name="{link_name}">
    <inertial>
      <origin xyz="{cx:.6f} {cy:.6f} {cz:.6f}" rpy="0 0 0"/>
      <mass value="{mass:.6f}"/>
      <inertia ixx="{ixx:.8e}" ixy="{ixy:.8e}" ixz="{ixz:.8e}"
               iyy="{iyy:.8e}" iyz="{iyz:.8e}" izz="{izz:.8e}"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/{mesh_rel_path}" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/{mesh_rel_path}" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>"""
    return xml

def scan_directory(target_dir: Path):
    """
    Escanea recursivamente el directorio y agrupa los archivos 3D por formato.
    """
    categorized = {
        'stl': [],
        'step': [],
        'sldasm': [],
        'sldprt': [],
        'dxf': [],
        'other': []
    }
    
    for root, _, files in os.walk(target_dir):
        for f in files:
            path = Path(root) / f
            ext = path.suffix.lower()
            if ext == '.stl':
                categorized['stl'].append(path)
            elif ext in ('.step', '.stp'):
                categorized['step'].append(path)
            elif ext == '.sldasm':
                categorized['sldasm'].append(path)
            elif ext == '.sldprt':
                categorized['sldprt'].append(path)
            elif ext == '.dxf':
                categorized['dxf'].append(path)
            elif ext in ('.obj', '.dae', '.ply', '.gltf', '.glb'):
                categorized['other'].append(path)
                
    return categorized

def main():
    parser = argparse.ArgumentParser(description="Analizador y Diagnóstico de Archivos 3D (Rover YODA 6379)")
    parser.add_argument('--dir', type=str, default='hardware/cad', help="Directorio a escanear")
    parser.add_argument('--render', action='store_true', default=True, help="Generar renders multi-vista en PNG")
    parser.add_argument('--out-renders', type=str, default='docs/media/renders_3d', help="Directorio destino para renders")
    parser.add_argument('--material', type=str, default='pla', choices=list(DENSITIES.keys()), help="Material para cálculo de inercia y masa")
    parser.add_argument('--report', type=str, default='docs/reporte_analisis_3d.md', help="Ruta del reporte Markdown")
    args = parser.parse_args()

    target_dir = Path(args.dir)
    if not target_dir.exists():
        print(f"ERROR: El directorio '{target_dir}' no existe.")
        sys.exit(1)

    density = DENSITIES[args.material]
    out_renders = Path(args.out_renders)
    out_renders.mkdir(parents=True, exist_ok=True)
    report_path = Path(args.report)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"\n==================================================================")
    print(f"🛰️  INICIANDO AUDITORÍA Y ANÁLISIS 3D — PROYECTO ROVER JJSS 7369")
    print(f"Directorio objetivo: {target_dir}")
    print(f"Material base: {args.material.upper()} (Densidad: {density} g/cm³)")
    print(f"==================================================================\n")

    files = scan_directory(target_dir)
    total_files = sum(len(v) for v in files.values())
    print(f"Archivos encontrados: {total_files}")
    for k, v in files.items():
        print(f" - {k.upper()}: {len(v)} archivos")

    results = []

    # 1. Procesar STLs
    print("\n--- [1/3] Procesando archivos STL ---")
    for stl_path in sorted(files['stl']):
        rel_name = stl_path.name
        print(f"▶ Analizando STL: {rel_name}...", end=" ", flush=True)
        mesh, err = load_mesh_from_stl(stl_path)
        if err:
            print(f"❌ FALLO ({err})")
            results.append({'path': stl_path, 'type': 'STL', 'status': 'Error', 'error': err})
            continue

        metrics = analyze_mesh(mesh, density)
        print(f"✅ OK ({metrics['faces']} caras, {'Cerrado' if metrics['is_watertight'] else 'Abierto'})")

        render_rel = None
        if args.render:
            safe_name = rel_name.replace(" ", "_").replace("#", "").replace(".STL", ".png").replace(".stl", ".png")
            render_file = out_renders / f"render_{safe_name}"
            render_mesh_multiview(mesh, render_file, f"Pieza: {rel_name}")
            render_rel = render_file.relative_to(report_path.parent)

        link_id = rel_name.lower().replace(" ", "_").replace(".stl", "").replace("#", "")
        urdf_xml = generate_urdf_snippet(link_id, metrics, rel_name)

        results.append({
            'path': stl_path,
            'type': 'STL',
            'status': 'OK',
            'metrics': metrics,
            'render': render_rel,
            'urdf': urdf_xml
        })

    # 2. Procesar STEPs
    print("\n--- [2/3] Procesando archivos STEP ---")
    for step_path in sorted(files['step']):
        rel_name = step_path.name
        print(f"▶ Analizando STEP: {rel_name}...", end=" ", flush=True)
        mesh, err = load_mesh_from_step(step_path)
        if err:
            print(f"❌ FALLO ({err})")
            results.append({'path': step_path, 'type': 'STEP', 'status': 'Error', 'error': err})
            continue

        metrics = analyze_mesh(mesh, DENSITIES['steel']) # Motores típicamente acero/ensamble
        print(f"✅ OK ({metrics['faces']} caras)")

        render_rel = None
        if args.render:
            safe_name = rel_name.replace(" ", "_").replace(".step", ".png").replace(".stp", ".png")
            render_file = out_renders / f"render_{safe_name}"
            render_mesh_multiview(mesh, render_file, f"Modelo CAD: {rel_name}")
            render_rel = render_file.relative_to(report_path.parent)

        link_id = rel_name.lower().replace(" ", "_").replace(".step", "").replace(".stp", "")
        urdf_xml = generate_urdf_snippet(link_id, metrics, rel_name.replace(".step", ".stl"))

        results.append({
            'path': step_path,
            'type': 'STEP',
            'status': 'OK',
            'metrics': metrics,
            'render': render_rel,
            'urdf': urdf_xml
        })

    # 3. Catalogar SolidWorks (SLDASM / SLDPRT)
    print("\n--- [3/3] Diagnosticando ensambles SolidWorks (SLDASM/SLDPRT) ---")
    for sld in sorted(files['sldasm'] + files['sldprt']):
        rel_name = sld.name
        sz_kb = os.path.getsize(sld) / 1024.0
        results.append({
            'path': sld,
            'type': 'SolidWorks (' + sld.suffix.upper() + ')',
            'status': 'Propietario / Requiere Exportación',
            'size_kb': sz_kb
        })
        print(f"ℹ️  {sld.suffix.upper()}: {rel_name} ({sz_kb:.1f} KB)")

    # 4. Generar reporte Markdown
    print(f"\nGenerando reporte técnico en: {report_path}")
    with open(report_path, 'w', encoding='utf-8') as rep:
        rep.write(f"# Reporte Técnico de Auditoría Geométrica 3D\n\n")
        rep.write(f"**Proyecto:** ROVER JJSS 7369  \n")
        rep.write(f"**Directorio analizado:** `{target_dir}`  \n")
        rep.write(f"**Material por defecto:** {args.material.upper()} ({density} g/cm³)  \n")
        rep.write(f"**Fecha de generación:** 2026-11-30  \n\n")
        rep.write(f"---\n\n")
        
        rep.write(f"## 1. Resumen Ejecutivo de Archivos\n\n")
        rep.write(f"| Formato | Cantidad | Estado / Capacidad en Linux |\n")
        rep.write(f"|---|---|---|\n")
        rep.write(f"| **STL** | {len(files['stl'])} | Directamente evaluado (Malla, Inercia, Renders multi-vista, URDF) |\n")
        rep.write(f"| **STEP/STP** | {len(files['step'])} | Procesado via OpenCASCADE/Gmsh (Tessellation, Sólido B-Rep) |\n")
        rep.write(f"| **SLDASM / SLDPRT** | {len(files['sldasm']) + len(files['sldprt'])} | Ensambles nativos SolidWorks (Archivos OLE binarios propietarios) |\n")
        rep.write(f"| **DXF** | {len(files['dxf'])} | Planos vectoriales 2D (Corte láser / CNC) |\n\n")

        rep.write(f"## 2. Métricas Físicas y Dimensionales (STL y STEP)\n\n")
        rep.write(f"| Pieza | Formato | Dim. X×Y×Z (mm) | Volumen (cm³) | Masa Estimada | Watertight | Caras |\n")
        rep.write(f"|---|---|---|---|---|---|---|\n")
        
        for r in results:
            if r['status'] == 'OK':
                m = r['metrics']
                dx, dy, dz = m['dims_mm']
                wt = "✅ Sí" if m['is_watertight'] else "⚠️ No (abierto)"
                mass_str = f"{m['mass_kg']*1000:.1f} g" if m['mass_kg'] < 1.0 else f"{m['mass_kg']:.2f} kg"
                rep.write(f"| `{r['path'].name}` | {r['type']} | {dx:.1f} × {dy:.1f} × {dz:.1f} | {m['volume_cm3']:.1f} | {mass_str} | {wt} | {m['faces']} |\n")

        rep.write(f"\n---\n\n")
        rep.write(f"## 3. Galería de Vistas Renderizadas y Snippets URDF\n\n")

        for r in results:
            if r['status'] == 'OK':
                name = r['path'].name
                rep.write(f"### Pieza: `{name}`\n\n")
                if r.get('render'):
                    rep.write(f"![Render Multi-vista]({r['render']})\n\n")
                rep.write(f"**Bounding Box:** [{r['metrics']['bounds_mm'][0][0]:.1f}, {r['metrics']['bounds_mm'][0][1]:.1f}, {r['metrics']['bounds_mm'][0][2]:.1f}] a [{r['metrics']['bounds_mm'][1][0]:.1f}, {r['metrics']['bounds_mm'][1][1]:.1f}, {r['metrics']['bounds_mm'][1][2]:.1f}] mm  \n")
                rep.write(f"**Centro de Masa:** [{r['metrics']['com_mm'][0]:.2f}, {r['metrics']['com_mm'][1]:.2f}, {r['metrics']['com_mm'][2]:.2f}] mm  \n\n")
                rep.write(f"#### Snippet URDF `<link>`:\n```xml\n{r['urdf']}\n```\n\n")

        rep.write(f"---\n\n")
        rep.write(f"## 4. Diagnóstico de Archivos SolidWorks (SLDASM / SLDPRT)\n\n")
        rep.write(f"> [!IMPORTANT]\n")
        rep.write(f"> Los archivos `.SLDASM` y `.SLDPRT` contienen el árbol de operaciones paramétrico privativo de SolidWorks. ")
        rep.write(f"> En entornos Linux (ROS 2 / Gazebo), se debe exportar desde SolidWorks hacia **STEP AP214** (para sólidos geométricos) ")
        rep.write(f"> o **STL Binario** (para mallas de colisión y visuales en simulación).\n\n")
        
        rep.write(f"| Archivo SolidWorks | Tipo | Tamaño (KB) | Recomendación de Integración |\n")
        rep.write(f"|---|---|---|---|\n")
        for r in results:
            if 'SolidWorks' in r['type']:
                rep.write(f"| `{r['path'].name}` | {r['type']} | {r['size_kb']:.1f} | Exportar a STEP AP214 / STL para URDF |\n")

    print(f"\n🎉 Análisis finalizado con éxito. Reporte: {report_path}\n")

if __name__ == '__main__':
    main()
