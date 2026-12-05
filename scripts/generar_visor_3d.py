#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de Visor 3D Interactivo Web (Three.js) para Piezas del Rover JJSS 7369.
Permite inspeccionar piezas en 3D en el navegador web con controles orbitales,
cálculo de cotas, visualización de normales y soporte de arrastrar y soltar (Drag & Drop).
"""

import os
import sys
import base64
from pathlib import Path

def sanitize_stl_bytes(data: bytes):
    first_nz = next((i for i, b in enumerate(data) if b != 0), None)
    if first_nz is None or first_nz == 0:
        return data
    candidate = data[first_nz:]
    return candidate

def build_viewer_html(stl_files: dict, output_html_path: Path):
    """
    Genera un archivo HTML autocontenido con Three.js (via CDN y soporte offline básico)
    con las piezas precargadas en Base64 y selector dinámico.
    """
    html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Visor 3D Interactivo - Rover JJSS 7369</title>
  <style>
    body {{
      margin: 0;
      overflow: hidden;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background-color: #1a1e24;
      color: #e2e8f0;
    }}
    #canvas-container {{
      width: 100vw;
      height: 100vh;
      display: block;
    }}
    #ui-panel {{
      position: absolute;
      top: 16px;
      left: 16px;
      background: rgba(30, 41, 59, 0.92);
      backdrop-filter: blur(8px);
      padding: 16px 20px;
      border-radius: 10px;
      box-shadow: 0 8px 32px rgba(0,0,0,0.4);
      border: 1px solid rgba(255,255,255,0.1);
      max-width: 340px;
      z-index: 10;
    }}
    h1 {{
      margin: 0 0 6px 0;
      font-size: 16px;
      color: #38bdf8;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}
    .subtitle {{
      font-size: 12px;
      color: #94a3b8;
      margin-bottom: 14px;
    }}
    label {{
      display: block;
      font-size: 12px;
      font-weight: 600;
      margin-top: 10px;
      margin-bottom: 4px;
      color: #cbd5e1;
    }}
    select, button, input[type="file"] {{
      width: 100%;
      background: #0f172a;
      color: #f8fafc;
      border: 1px solid #334155;
      padding: 8px 10px;
      border-radius: 6px;
      font-size: 13px;
      box-sizing: border-box;
      outline: none;
      cursor: pointer;
    }}
    select:hover, button:hover {{
      border-color: #38bdf8;
    }}
    .btn-group {{
      display: flex;
      gap: 6px;
      margin-top: 12px;
    }}
    .btn-group button {{
      flex: 1;
      padding: 6px 8px;
      font-size: 11px;
    }}
    #info-card {{
      margin-top: 14px;
      padding: 10px;
      background: #0f172a;
      border-radius: 6px;
      font-size: 11px;
      line-height: 1.5;
      color: #94a3b8;
      border: 1px solid #1e293b;
    }}
    #info-card b {{
      color: #f1f5f9;
    }}
    #dropzone-hint {{
      margin-top: 10px;
      border: 1px dashed #475569;
      border-radius: 6px;
      padding: 8px;
      text-align: center;
      font-size: 11px;
      color: #64748b;
    }}
  </style>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/loaders/STLLoader.js"></script>
</head>
<body>
  <div id="ui-panel">
    <h1>🛰️ Rover JJSS 7369</h1>
    <div class="subtitle">Inspección CAD / Malla 3D Interactiva</div>
    
    <label for="mesh-select">Pieza precargada:</label>
    <select id="mesh-select">
      <option value="">-- Seleccionar pieza --</option>
    </select>

    <label for="file-input" style="margin-top: 12px;">O cargar archivo local (STL):</label>
    <input type="file" id="file-input" accept=".stl">

    <div class="btn-group">
      <button id="btn-wireframe">Malla / Sólido</button>
      <button id="btn-reset">Centrar Vista</button>
      <button id="btn-grid">Grid On/Off</button>
    </div>

    <div id="info-card">
      <div><b>Pieza:</b> <span id="info-name">Ninguna</span></div>
      <div><b>Dimensiones:</b> <span id="info-dims">-</span></div>
      <div><b>Vértices / Triángulos:</b> <span id="info-tris">-</span></div>
    </div>

    <div id="dropzone-hint">
      Arrastra y suelta cualquier archivo .STL aquí
    </div>
  </div>

  <div id="canvas-container"></div>

  <script>
    const preloadedMeshes = {{}};
"""

    for name, b64_str in stl_files.items():
        html_content += f"    preloadedMeshes['{name}'] = '{b64_str}';\n"

    html_content += """
    let scene, camera, renderer, controls, currentMesh, gridHelper, axesHelper;
    let isWireframe = false;

    function init() {
      const container = document.getElementById('canvas-container');
      
      scene = new THREE.Scene();
      scene.background = new THREE.Color(0x13171f);

      camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 2000);
      camera.position.set(100, 100, 150);

      renderer = new THREE.WebGLRenderer({ antialias: true });
      renderer.setPixelRatio(window.devicePixelRatio);
      renderer.setSize(window.innerWidth, window.innerHeight);
      renderer.shadowMap.enabled = true;
      container.appendChild(renderer.domElement);

      controls = new THREE.OrbitControls(camera, renderer.domElement);
      controls.enableDamping = true;
      controls.dampingFactor = 0.05;

      // Luces de estudio
      const hemiLight = new THREE.HemisphereLight(0xffffff, 0x444444, 0.7);
      hemiLight.position.set(0, 200, 0);
      scene.add(hemiLight);

      const dirLight1 = new THREE.DirectionalLight(0xffffff, 0.8);
      dirLight1.position.set(100, 200, 100);
      scene.add(dirLight1);

      const dirLight2 = new THREE.DirectionalLight(0x38bdf8, 0.4);
      dirLight2.position.set(-100, -100, -100);
      scene.add(dirLight2);

      // Grid y ejes
      gridHelper = new THREE.GridHelper(200, 40, 0x38bdf8, 0x334155);
      gridHelper.position.y = -0.1;
      scene.add(gridHelper);

      axesHelper = new THREE.AxesHelper(30);
      scene.add(axesHelper);

      // Llenar selector
      const select = document.getElementById('mesh-select');
      for (const name in preloadedMeshes) {
        const opt = document.createElement('option');
        opt.value = name;
        opt.textContent = name;
        select.appendChild(opt);
      }

      select.addEventListener('change', (e) => {
        if (e.target.value) {
          loadBase64STL(e.target.value, preloadedMeshes[e.target.value]);
        }
      });

      // Primer archivo por defecto
      const firstKey = Object.keys(preloadedMeshes)[0];
      if (firstKey) {
        select.value = firstKey;
        loadBase64STL(firstKey, preloadedMeshes[firstKey]);
      }

      // Eventos UI
      document.getElementById('btn-wireframe').addEventListener('click', toggleWireframe);
      document.getElementById('btn-reset').addEventListener('click', resetCamera);
      document.getElementById('btn-grid').addEventListener('click', () => {
        gridHelper.visible = !gridHelper.visible;
      });

      document.getElementById('file-input').addEventListener('change', handleFileSelect);

      // Drag and Drop
      window.addEventListener('dragover', (e) => e.preventDefault());
      window.addEventListener('drop', handleFileDrop);

      window.addEventListener('resize', onWindowResize);
      animate();
    }

    function displayGeometry(geometry, name) {
      if (currentMesh) {
        scene.remove(currentMesh);
        currentMesh.geometry.dispose();
      }

      geometry.computeVertexNormals();
      geometry.center();

      const material = new THREE.MeshStandardMaterial({
        color: 0x38bdf8,
        metalness: 0.2,
        roughness: 0.4,
        wireframe: isWireframe
      });

      currentMesh = new THREE.Mesh(geometry, material);
      currentMesh.castShadow = true;
      currentMesh.receiveShadow = true;
      scene.add(currentMesh);

      // Bounding box y medidas
      geometry.computeBoundingBox();
      const bb = geometry.boundingBox;
      const dx = (bb.max.x - bb.min.x).toFixed(1);
      const dy = (bb.max.y - bb.min.y).toFixed(1);
      const dz = (bb.max.z - bb.min.z).toFixed(1);

      document.getElementById('info-name').textContent = name;
      document.getElementById('info-dims').textContent = `${dx} × ${dy} × ${dz} mm`;
      const tris = geometry.attributes.position.count / 3;
      document.getElementById('info-tris').textContent = `${geometry.attributes.position.count} / ${tris} tris`;

      resetCamera();
    }

    function loadBase64STL(name, b64) {
      const binaryString = atob(b64);
      const bytes = new Uint8Array(binaryString.length);
      for (let i = 0; i < binaryString.length; i++) {
        bytes[i] = binaryString.charCodeAt(i);
      }
      const loader = new THREE.STLLoader();
      const geometry = loader.parse(bytes.buffer);
      displayGeometry(geometry, name);
    }

    function loadFileBuffer(file) {
      const reader = new FileReader();
      reader.onload = function(e) {
        let buffer = e.target.result;
        // Detección de ceros iniciales
        const u8 = new Uint8Array(buffer);
        let firstNz = 0;
        while (firstNz < u8.length && u8[firstNz] === 0) {
          firstNz++;
        }
        if (firstNz > 0 && firstNz < u8.length) {
          buffer = buffer.slice(firstNz);
        }
        const loader = new THREE.STLLoader();
        const geometry = loader.parse(buffer);
        displayGeometry(geometry, file.name);
      };
      reader.readAsArrayBuffer(file);
    }

    function handleFileSelect(e) {
      const file = e.target.files[0];
      if (file) loadFileBuffer(file);
    }

    function handleFileDrop(e) {
      e.preventDefault();
      if (e.dataTransfer.files.length > 0) {
        loadFileBuffer(e.dataTransfer.files[0]);
      }
    }

    function toggleWireframe() {
      isWireframe = !isWireframe;
      if (currentMesh) {
        currentMesh.material.wireframe = isWireframe;
      }
    }

    function resetCamera() {
      if (!currentMesh) return;
      const bb = currentMesh.geometry.boundingBox;
      const maxDim = Math.max(bb.max.x - bb.min.x, bb.max.y - bb.min.y, bb.max.z - bb.min.z);
      camera.position.set(maxDim * 1.5, maxDim * 1.5, maxDim * 2.0);
      controls.target.set(0, 0, 0);
      controls.update();
    }

    function onWindowResize() {
      camera.aspect = window.innerWidth / window.innerHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(window.innerWidth, window.innerHeight);
    }

    function animate() {
      requestAnimationFrame(animate);
      controls.update();
      renderer.render(scene, camera);
    }

    window.onload = init;
  </script>
</body>
</html>
"""
    with open(output_html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"Visor 3D interactivo generado en: {output_html_path}")

def main():
    stl_dir = Path("hardware/cad/STL V0.1")
    output_html = Path("docs/media/visor_3d.html")
    
    stls = {}
    if stl_dir.exists():
        for stl_path in stl_dir.glob("*.STL"):
            with open(stl_path, "rb") as f:
                raw = f.read()
            clean = sanitize_stl_bytes(raw)
            b64 = base64.b64encode(clean).decode('ascii')
            stls[stl_path.name] = b64

    build_viewer_html(stls, output_html)

if __name__ == '__main__':
    main()
