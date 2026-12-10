<!-- Template: fases_desarrollo.md -->
<!-- Generado por robotics-sdd — Plan de Fases RUP -->

# Plan de Fases de Desarrollo: ROVER YODA 6379

**Versión:** 1.1.0  
**Fecha:** 2026-11-29  
**Modelo de Ciclo de Vida:** Rational Unified Process (RUP) adaptado a Robótica Competitiva (TRL 3 a TRL 5).  
**Hito Final:** Prueba de Campo Presencial (23 de abril de 2027).  

---

## 1. Configuración de Entorno de Desarrollo (Hard Rule)

Cada estación de trabajo y el SoC del rover deben configurar el entorno de ejecución mediante:
```bash
cd /home/t4t4n32/Documents/rover_2027
# Creación del entorno virtual aislado con acceso a paquetes del sistema (rclpy)
python3 -m venv --system-site-packages .venv
# Activación obligatoria
source .venv/bin/activate

# Instalación de dependencias de modelado y análisis geométrico 3D:
pip install trimesh numpy-stl gmsh charset-normalizer
```
*Toda compilación con `colcon` y ejecución de scripts Python debe realizarse con `.venv` activo.*

### Pipeline de Auditoría Geométrica 3D y Generación URDF
Para auditar mallas STL y modelos CAD STEP:
```bash
# Ejecutar escaneo completo, cálculo inercial y generación de renders:
python3 scripts/analisis_3d.py --dir "hardware/cad" --material pla

# Generar visor web interactivo en 3D:
python3 scripts/generar_visor_3d.py
# Abrir docs/media/visor_3d.html en el navegador web
```

---

## 2. Cronograma de Fases e Hitos (WBS)

### Fase 1: Inception (Concepción y Requisitos) — [CERRADA: 2026-11-29]
- **Gate G0 Aprobado:** Requisitos oficiales de AESS analizados, descarte de Dongguan, confirmación de tornillo sinfín y stack ROS2 Humble + Ubuntu 22.04.
- **Entregables:** `docs/contexto_funcional.md` v1.0.0 y `docs/registro_decisiones.md` v1.0.0.

---

### Hito Administrativo Inmediato: Inscripción Oficial AESS (15 de febrero de 2027, corregido por RD-010/RD-015)
- **Objetivo:** Formalizar la participación ante IEEE AESS Colombia y la Universidad Distrital.
- **Entregables:**
  1. Placa oficial registrada: `YODA 6379`.
  2. Abstract técnico de 90 palabras.
  3. Descripción de arquitectura de 120 palabras.
  4. Registro de equipo: Sebastián, Juan Diego, Juan José, Juan Sebastián (rango igual; liderazgo real del proyecto: Ferney — ver RD-009 sobre rol formal en el formulario AESS, pendiente de confirmar).

---

### Fase 2: Elaboration (Arquitectura y Retiro de Riesgos) — [2026-11-30 a 2027-01-30]
- **Objetivo:** Retirar los tres riesgos técnicos mayores (TRL 3 / CDR) y generar la documentación teórica evaluable.
- **Sprint 2.1 (Mecánica y Sinfín):**
  - Modelado CAD del chasis dentro del cubo de 60x60x60 cm.
  - Prototipo de banco del mecanismo de tornillo sinfín (perforación vertical a 3 cm y dispensador de 3 semillas).
- **Sprint 2.2 (Electrónica y micro-ROS):**
  - Montaje de banco de pruebas ESP32 con micro-ROS Agent en Raspberry Pi.
  - Calibración de bus I2C (BME280) y lecturas de radiación UV y pH.
- **Sprint 2.3 (Telemetría y Dashboard):**
  - Implementación del broker MQTT con payload JSON cifrado (MSPI).
  - Mock del Dashboard web de datos abiertos.
- **Gate G1 y Entregables Oficiales (Fecha límite: 30 de enero de 2027):**
  - Presentación CDR (Critical Design Review): 6–8 diapositivas.
  - Paper IEEE de avance: 3 páginas con formato de conferencia IEEE.
  - BOM (Bill of Materials): Análisis de viabilidad con componentes locales.

---

### Fase 3: Construction (Integración de Hardware y Software) — [2027-02-01 a 2027-03-20]
- **Objetivo:** Construir el rover físico completo y funcional (TRL 4).
- **Sprint 3.1:** Fabricación y ensamble mecánico del VGSTR definitivo (bastidor articulado + lazo de oruga por lado, 6 motores: 2 tracción + 4 pivote de geometría — RD-014/RA-08) y fabricación de las piezas nuevas del manipulador de 4 GDL + barrena (RD-019, escaladas al rover real, no al brazo de referencia de `hardware/brazo/`). Ver detalle de actividades en `ruta_accion_cumplimiento_rf.md` Oleada 2.
- **Sprint 3.2:** Cableado y aislamiento de potencia (batería, regulador DC-DC buck, 6 drivers de motor VGSTR y sensores), integración del receptor GPS-RTK a bordo y de la estación base RTK en pista (RD-012/RD-013).
- **Sprint 3.3:** Integración del software ROS 2 (`localization_fusion_node` GPS-RTK + IMU + odometría sin LiDAR, nodo FSM de misión autónoma, y Watchdog de seguridad con doble condición: pérdida de enlace **y** pérdida de "fix" RTK). El operador NO teleopera de forma continua — solo emite el comando de inicio de misión y controla el E-STOP (RD-012/RD-013). Ver detalle en `ruta_accion_cumplimiento_rf.md` Oleada 3 y Oleada 4.
- **Gate G2 (20 de marzo de 2027):** Video demostrativo de funcionamiento continuo de ≤2 minutos en banco/piso plano (requisito TRL 4 de la convocatoria).

---

### Hito intermedio: Prueba de banco del mecanismo de geometría variable (RA-08)
Antes de iniciar Sprint 3.1, debe completarse el ensayo de banco de Capa 1 (`ruta_accion_cumplimiento_rf.md`, plazo 2027-01-20) que confirma que el mecanismo de pivote del VGSTR no falla mecánicamente. Si falla, se escala a Ferney sin alternativa preaprobada (RD-014).

---

### Fase 4: Transition (Pruebas de Campo y Calibración Final) — [2027-03-21 a 2027-04-22]
- **Objetivo:** Validación en entorno representativo de pista de arena/piedra (TRL 5).
- **Sprint 4.1:** Ensayos en pista de prueba de 1 x 6 metros; ajuste de velocidad y tracción para cumplir recorrido en <10 minutos.
- **Sprint 4.2:** Pruebas repetitivas de perforación y siembra de 3 semillas a 3 cm en sustrato compactado.
- **Sprint 4.3:** Elaboración del póster ilustrativo para la defensa presencial.
- **Gate G3 (Prueba General Cero - 15 de abril de 2027):** Simulación completa de la misión con cronómetro oficial y verificación de telemetría a 10 metros.

---

### Hito Final: Certamen Presencial ROVER 2027 (23 de abril de 2027)
- **Lugar:** Universidad Distrital Francisco José de Caldas, sede Aduanilla de Paiba (Calle 13 # 31-75, Bogotá).
- **Actividades:** Defensa teórica del proyecto + Prueba oficial en pista de competencia (100 puntos de rúbrica).

---

**Histórico de cambios:**
| Fecha | Versión | Cambio | Autor |
|---|---|---|---|
| 2026-11-29 | 1.0.0 | Creación inicial del plan de fases RUP | robotic-rup + Sebastián |
| 2026-12-10 | 1.1.0 | Sprint 3.1-3.3 actualizados: locomoción VGSTR (RD-014/RA-08) reemplaza "tren de tracción" genérico; GPS-RTK sin LiDAR (RD-012/RD-013) añadido a Sprint 3.2-3.3; eliminada la mención de "teleoperación asistida con joystick/web" (contradice la navegación 100% autónoma); añadido hito intermedio de validación de banco del mecanismo de geometría variable antes de Sprint 3.1 | robotic-rup + Sebastián |
