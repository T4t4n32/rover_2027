# Reporte Técnico de Auditoría Geométrica 3D

**Proyecto:** ROVER YODA 6379  
**Directorio analizado:** `hardware/cad` (renombrado desde `Versiones oruga/` — ver reorganización de repo 2026-12-04)  
**Material por defecto:** PLA (1.25 g/cm³)  
**Fecha de generación:** 2026-11-30  

---

## 1. Resumen Ejecutivo de Archivos

| Formato | Cantidad | Estado / Capacidad en Linux |
|---|---|---|
| **STL** | 5 | Directamente evaluado (Malla, Inercia, Renders multi-vista, URDF) |
| **STEP/STP** | 9 | Procesado via OpenCASCADE/Gmsh (Tessellation, Sólido B-Rep) |
| **SLDASM / SLDPRT** | 16 | Ensambles nativos SolidWorks (Archivos OLE binarios propietarios) |
| **DXF** | 3 | Planos vectoriales 2D (Corte láser / CNC) |

## 2. Métricas Físicas y Dimensionales (STL y STEP)

| Pieza | Formato | Dim. X×Y×Z (mm) | Volumen (cm³) | Masa Estimada | Watertight | Caras |
|---|---|---|---|---|---|---|
| `Engranaje motor V0.1.STL` | STL | 41.7 × 41.7 × 15.0 | 19.8 | 24.8 g | ⚠️ No (abierto) | 848 |
| `Soporte lateral V0.1.STL` | STL | 42.8 × 165.8 × 46.0 | 52.8 | 66.0 g | ✅ Sí | 1208 |
| `Soporte motor V0.1.STL` | STL | 37.0 × 41.4 × 45.0 | 14.3 | 17.9 g | ✅ Sí | 1088 |
| `engranaje eje V0.1.STL` | STL | 41.7 × 41.7 × 15.0 | 19.8 | 24.8 g | ⚠️ No (abierto) | 792 |
| `soporte lateral variante.STL` | STL | 38.0 × 170.2 × 10.0 | 48.9 | 61.1 g | ✅ Sí | 376 |
| `37d-gearmotor-100-131-150-encoder.step` | STEP | 36.9 × 41.2 × 94.6 | 87.4 | 686.4 g | ⚠️ No (abierto) | 8510 |
| `37d-gearmotor-100-131-150.step` | STEP | 36.8 × 36.8 × 84.2 | 56.4 | 442.5 g | ✅ Sí | 5512 |
| `37d-gearmotor-19-30-encoder.step` | STEP | 36.9 × 41.2 × 89.6 | 81.8 | 642.3 g | ⚠️ No (abierto) | 8410 |
| `37d-gearmotor-19-30.step` | STEP | 36.8 × 36.8 × 79.2 | 51.1 | 401.2 g | ✅ Sí | 5480 |
| `37d-gearmotor-50-70-encoder.step` | STEP | 36.9 × 41.2 × 92.1 | 84.6 | 664.3 g | ⚠️ No (abierto) | 8544 |
| `37d-gearmotor-50-70.step` | STEP | 36.8 × 36.8 × 81.7 | 53.7 | 421.8 g | ✅ Sí | 5486 |
| `37d-gearmotor-6-10-encoder.step` | STEP | 36.9 × 41.2 × 88.1 | 80.1 | 629.0 g | ⚠️ No (abierto) | 8490 |
| `37d-gearmotor-6-10.step` | STEP | 36.8 × 36.8 × 77.7 | 49.5 | 388.7 g | ✅ Sí | 5444 |
| `37d-gearmotor-without-gearbox-with-helical-pinion-gear.step` | STEP | 55.1 × 40.2 × 35.9 | 49.6 | 389.4 g | ⚠️ No (abierto) | 4912 |

---

## 3. Galería de Vistas Renderizadas y Snippets URDF

### Pieza: `Engranaje motor V0.1.STL`

![Render Multi-vista](media/renders_3d/render_Engranaje_motor_V0.1.png)

**Bounding Box:** [0.0, 0.0, 0.0] a [41.7, 41.7, 15.0] mm  
**Centro de Masa:** [21.02, 20.81, 7.50] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="engranaje_motor_v0.1">
    <inertial>
      <origin xyz="0.021023 0.020813 0.007500" rpy="0 0 0"/>
      <mass value="0.024783"/>
      <inertia ixx="2.45865609e-09" ixy="3.82080151e-17" ixz="-0.00000000e+00"
               iyy="2.45865630e-09" iyz="1.24077092e-24" izz="4.17383703e-09"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/Engranaje motor V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/Engranaje motor V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `Soporte lateral V0.1.STL`

![Render Multi-vista](media/renders_3d/render_Soporte_lateral_V0.1.png)

**Bounding Box:** [0.2, 0.0, 0.0] a [43.0, 165.8, 46.0] mm  
**Centro de Masa:** [21.48, 93.79, 33.88] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="soporte_lateral_v0.1">
    <inertial>
      <origin xyz="0.021476 0.093793 0.033877" rpy="0 0 0"/>
      <mass value="0.066035"/>
      <inertia ixx="1.42496106e-04" ixy="8.31094128e-09" ixz="-2.80220334e-09"
               iyy="1.18481493e-05" iyz="5.62070187e-06" izz="1.46126520e-04"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/Soporte lateral V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/Soporte lateral V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `Soporte motor V0.1.STL`

![Render Multi-vista](media/renders_3d/render_Soporte_motor_V0.1.png)

**Bounding Box:** [0.0, 0.1, 0.0] a [37.0, 41.5, 45.0] mm  
**Centro de Masa:** [18.50, 30.66, 29.88] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="soporte_motor_v0.1">
    <inertial>
      <origin xyz="0.018501 0.030663 0.029885" rpy="0 0 0"/>
      <mass value="0.017914"/>
      <inertia ixx="5.50795229e-06" ixy="2.99620982e-10" ixz="-1.60425499e-10"
               iyy="5.17079712e-06" iyz="1.47947949e-06" izz="3.71363383e-06"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/Soporte motor V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/Soporte motor V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `engranaje eje V0.1.STL`

![Render Multi-vista](media/renders_3d/render_engranaje_eje_V0.1.png)

**Bounding Box:** [0.0, 0.0, 0.0] a [41.7, 41.7, 15.0] mm  
**Centro de Masa:** [20.84, 20.84, 7.50] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="engranaje_eje_v0.1">
    <inertial>
      <origin xyz="0.020841 0.020841 0.007500" rpy="0 0 0"/>
      <mass value="0.024783"/>
      <inertia ixx="2.45865609e-09" ixy="3.82080102e-17" ixz="-4.13590306e-25"
               iyy="2.45865630e-09" iyz="-4.13590306e-25" izz="4.17383703e-09"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/engranaje eje V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/engranaje eje V0.1.STL" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `soporte lateral variante.STL`

![Render Multi-vista](media/renders_3d/render_soporte_lateral_variante.png)

**Bounding Box:** [0.0, 0.0, 0.0] a [38.0, 170.2, 10.0] mm  
**Centro de Masa:** [18.98, 88.06, 5.01] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="soporte_lateral_variante">
    <inertial>
      <origin xyz="0.018981 0.088062 0.005011" rpy="0 0 0"/>
      <mass value="0.061102"/>
      <inertia ixx="1.14932510e-04" ixy="-1.06879347e-08" ixz="-4.12406720e-11"
               iyy="6.96655070e-06" iyz="5.58952739e-09" izz="1.20875430e-04"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/soporte lateral variante.STL" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/soporte lateral variante.STL" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-100-131-150-encoder.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-100-131-150-encoder.png)

**Bounding Box:** [1.5, -22.8, -52.7] a [38.4, 18.4, 41.9] mm  
**Centro de Masa:** [20.04, -0.43, -22.14] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-100-131-150-encoder">
    <inertial>
      <origin xyz="0.020044 -0.000427 -0.022140" rpy="0 0 0"/>
      <mass value="0.686368"/>
      <inertia ixx="5.57588080e-08" ixy="6.81741194e-10" ixz="7.71103475e-10"
               iyy="5.52431595e-08" iyz="-3.06021459e-10" izz="1.46206645e-08"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-100-131-150-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-100-131-150-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-100-131-150.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-100-131-150.png)

**Bounding Box:** [1.5, -18.4, -42.3] a [38.3, 18.4, 41.9] mm  
**Centro de Masa:** [19.93, -0.13, -7.04] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-100-131-150">
    <inertial>
      <origin xyz="0.019926 -0.000134 -0.007043" rpy="0 0 0"/>
      <mass value="0.442505"/>
      <inertia ixx="1.57544349e-04" ixy="-2.91703551e-08" ixz="1.57300349e-09"
               iyy="1.57206379e-04" iyz="2.09229068e-06" izz="6.94565636e-05"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-100-131-150.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-100-131-150.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-19-30-encoder.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-19-30-encoder.png)

**Bounding Box:** [1.5, -22.8, -47.7] a [38.4, 18.4, 41.9] mm  
**Centro de Masa:** [20.05, -0.44, -19.11] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-19-30-encoder">
    <inertial>
      <origin xyz="0.020047 -0.000443 -0.019110" rpy="0 0 0"/>
      <mass value="0.642301"/>
      <inertia ixx="4.69660629e-08" ixy="6.37719380e-10" ixz="6.74701710e-10"
               iyy="4.64823873e-08" iyz="-2.17776195e-10" izz="1.36061494e-08"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-19-30-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-19-30-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-19-30.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-19-30.png)

**Bounding Box:** [1.5, -18.4, -37.3] a [38.3, 18.4, 41.9] mm  
**Centro de Masa:** [19.93, -0.15, -4.61] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-19-30">
    <inertial>
      <origin xyz="0.019925 -0.000149 -0.004607" rpy="0 0 0"/>
      <mass value="0.401163"/>
      <inertia ixx="1.25134607e-04" ixy="-3.55281247e-08" ixz="3.07316973e-09"
               iyy="1.24796913e-04" iyz="1.94895498e-06" izz="6.25141095e-05"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-19-30.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-19-30.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-50-70-encoder.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-50-70-encoder.png)

**Bounding Box:** [1.5, -22.8, -50.2] a [38.4, 18.4, 41.9] mm  
**Centro de Masa:** [20.05, -0.44, -20.63] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-50-70-encoder">
    <inertial>
      <origin xyz="0.020046 -0.000435 -0.020628" rpy="0 0 0"/>
      <mass value="0.664335"/>
      <inertia ixx="5.12324810e-08" ixy="6.59227683e-10" ixz="7.22345102e-10"
               iyy="5.07281420e-08" iyz="-2.61394696e-10" izz="1.41135238e-08"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-50-70-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-50-70-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-50-70.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-50-70.png)

**Bounding Box:** [1.5, -18.4, -39.8] a [38.3, 18.4, 41.9] mm  
**Centro de Masa:** [19.93, -0.14, -5.82] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-50-70">
    <inertial>
      <origin xyz="0.019926 -0.000141 -0.005825" rpy="0 0 0"/>
      <mass value="0.421766"/>
      <inertia ixx="1.40700757e-04" ixy="-3.33983829e-08" ixz="8.04667613e-11"
               iyy="1.40341051e-04" iyz="2.01927483e-06" izz="6.59571671e-05"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-50-70.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-50-70.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-6-10-encoder.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-6-10-encoder.png)

**Bounding Box:** [1.5, -22.8, -46.2] a [38.4, 18.4, 41.9] mm  
**Centro de Masa:** [20.05, -0.45, -18.20] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-6-10-encoder">
    <inertial>
      <origin xyz="0.020049 -0.000446 -0.018196" rpy="0 0 0"/>
      <mass value="0.629008"/>
      <inertia ixx="4.45293465e-08" ixy="6.24355026e-10" ixz="6.46711597e-10"
               iyy="4.40501144e-08" iyz="-1.93111513e-10" izz="1.32986690e-08"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-6-10-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-6-10-encoder.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-6-10.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-6-10.png)

**Bounding Box:** [1.5, -18.4, -35.8] a [38.3, 18.4, 41.9] mm  
**Centro de Masa:** [19.92, -0.15, -3.88] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-6-10">
    <inertial>
      <origin xyz="0.019924 -0.000154 -0.003883" rpy="0 0 0"/>
      <mass value="0.388683"/>
      <inertia ixx="1.16384939e-04" ixy="-3.22198758e-08" ixz="7.57768854e-09"
               iyy="1.16024278e-04" iyz="1.90198702e-06" izz="6.04087004e-05"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-6-10.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-6-10.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

### Pieza: `37d-gearmotor-without-gearbox-with-helical-pinion-gear.step`

![Render Multi-vista](media/renders_3d/render_37d-gearmotor-without-gearbox-with-helical-pinion-gear.png)

**Bounding Box:** [-9.0, -22.8, -17.4] a [46.1, 17.4, 18.5] mm  
**Centro de Masa:** [28.64, -0.21, 0.16] mm  

#### Snippet URDF `<link>`:
```xml
  <link name="37d-gearmotor-without-gearbox-with-helical-pinion-gear">
    <inertial>
      <origin xyz="0.028640 -0.000214 0.000155" rpy="0 0 0"/>
      <mass value="0.389415"/>
      <inertia ixx="7.87836325e-09" ixy="2.90512061e-10" ixz="-2.04345619e-10"
               iyy="1.36475261e-08" iyz="4.25902250e-10" izz="1.39540535e-08"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-without-gearbox-with-helical-pinion-gear.stl" scale="0.001 0.001 0.001"/>
      </geometry>
      <material name="rover_blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry>
        <mesh filename="package://rover_description/meshes/37d-gearmotor-without-gearbox-with-helical-pinion-gear.stl" scale="0.001 0.001 0.001"/>
      </geometry>
    </collision>
  </link>
```

---

## 4. Diagnóstico de Archivos SolidWorks (SLDASM / SLDPRT)

> [!IMPORTANT]
> Los archivos `.SLDASM` y `.SLDPRT` contienen el árbol de operaciones paramétrico privativo de SolidWorks. > En entornos Linux (ROS 2 / Gazebo), se debe exportar desde SolidWorks hacia **STEP AP214** (para sólidos geométricos) > o **STL Binario** (para mallas de colisión y visuales en simulación).

| Archivo SolidWorks | Tipo | Tamaño (KB) | Recomendación de Integración |
|---|---|---|---|
| `#1.SLDASM` | SolidWorks (.SLDASM) | 59.9 | Exportar a STEP AP214 / STL para URDF |
| `#2.SLDASM` | SolidWorks (.SLDASM) | 109.8 | Exportar a STEP AP214 / STL para URDF |
| `#3.SLDASM` | SolidWorks (.SLDASM) | 1044.4 | Exportar a STEP AP214 / STL para URDF |
| `#4.SLDASM` | SolidWorks (.SLDASM) | 1053.8 | Exportar a STEP AP214 / STL para URDF |
| `#C1A V0.1.SLDASM` | SolidWorks (.SLDASM) | 7901.8 | Exportar a STEP AP214 / STL para URDF |
| `#C1A V0.2.SLDASM` | SolidWorks (.SLDASM) | 16332.4 | Exportar a STEP AP214 / STL para URDF |
| `#C1A V0.3.SLDASM` | SolidWorks (.SLDASM) | 16877.1 | Exportar a STEP AP214 / STL para URDF |
| `#C1A.SLDASM` | SolidWorks (.SLDASM) | 9313.7 | Exportar a STEP AP214 / STL para URDF |
| `37d-gearmotor-100-131-150-encoder.SLDPRT.SLDPRT` | SolidWorks (.SLDPRT) | 2138.6 | Exportar a STEP AP214 / STL para URDF |
| `INTENTO CARCASA.SLDPRT` | SolidWorks (.SLDPRT) | 667.4 | Exportar a STEP AP214 / STL para URDF |
| `Soporte motor.SLDPRT` | SolidWorks (.SLDPRT) | 216.4 | Exportar a STEP AP214 / STL para URDF |
| `VGSTR V0.1.SLDASM` | SolidWorks (.SLDASM) | 6683.9 | Exportar a STEP AP214 / STL para URDF |
| `engranaje eje.SLDPRT` | SolidWorks (.SLDPRT) | 180.0 | Exportar a STEP AP214 / STL para URDF |
| `engranaje motor.SLDPRT` | SolidWorks (.SLDPRT) | 363.2 | Exportar a STEP AP214 / STL para URDF |
| `motorpololu150.SLDPRT` | SolidWorks (.SLDPRT) | 10560.2 | Exportar a STEP AP214 / STL para URDF |
| `soporte lateral variante.SLDPRT` | SolidWorks (.SLDPRT) | 10221.9 | Exportar a STEP AP214 / STL para URDF |
