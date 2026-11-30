<!-- Template: registro_decisiones.md -->
<!-- Generado por robotics-sdd — Registro continuo -->

# Registro de Decisiones: ROVER JJSS 7369

**Fecha de creación:** 2026-11-24  
**Última actualización:** 2026-11-29  
**Versión:** 1.0.0  
**Propósito:** Trazabilidad de decisiones de diseño, justificaciones técnicas y mitigación de riesgos de arquitectura.

---

## Entradas

### [RD-001] 2026-11-24 — Stack confirmado: ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi) + Ubuntu 22.04, modo semi-autónomo

**Fase:** Inception (G0)  
**Tipo:** Decisión de Arquitectura  
**Severidad:** Mayor  

**Descripción:**  
Sebastián confirmó el modo semi-autónomo con ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi) sobre Ubuntu 22.04 LTS para navegación asistida y telemetría avanzada.

**Causa Raíz:** Maximizar puntaje en la rúbrica oficial de Software, Red y Telemetría.  
**Solución Aplicada:** Fijado en `contexto_funcional.md` como baseline de software.  
**Lección Aprendida:** Un sistema semi-autónomo ofrece el balance óptimo entre gobernanza por teleoperación humana y automatización de sensado/siembra.  
**Acción Preventiva:** Aislar el entorno de dependencias mediante Python venv (`--system-site-packages`).

---

### [RD-002] 2026-11-29 — Plataforma de hardware: Chasis nuevo a medida, descarte definitivo de Dongguan

**Fase:** Inception (G0) → Cerrada  
**Tipo:** Decisión de Arquitectura / Hardware  
**Severidad:** Crítico  

**Descripción:**  
Se descartó definitivamente reutilizar la plataforma "Dongguan" (Jetson TX1). Se aprueba el diseño y manufactura de un chasis nuevo a medida dentro de 60x60x60 cm.

**Causa Raíz / Justificación:**
1. Dongguan es un activo institucional del semillero de investigación; no puede ser intervenido ni desmontado.
2. Sus dimensiones no se adaptan a los requerimientos de la pista ni a la integración vertical del tornillo sinfín.
3. El hardware (Jetson TX1) corre Ubuntu 18.04 / ROS1 Melodic (EOL), lo cual violaría el baseline ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi).

**Solución Aplicada:**
- Compute principal: Raspberry Pi 4 o 5 corriendo Ubuntu 22.04 LTS + ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi).
- Capa de control y potencia: ESP32 con micro-ROS para control PWM de tracción, lectura analógica/I2C de sensores y actuación del tornillo sinfín.

**Lección Aprendida:** Validar la disponibilidad legal y la condición de propiedad de los equipos existentes antes de considerarlos en la arquitectura de un proyecto de competencia.

---

### [RD-003] 2026-11-24 — Fecha de campo oficial confirmada: 23 de abril de 2027

**Fase:** Inception (G0)  
**Tipo:** Planificación / Gestión de Cronograma  
**Severidad:** Mayor  

**Descripción:**  
La organización del reto confirmó que la prueba de campo y sustentación presencial se realizará el **23 de abril de 2027** en la sede Aduanilla de Paiba de la Universidad Distrital.

**Solución Aplicada:** Fijar el 23 de abril de 2027 como hito final TRL5.

---

### [RD-004] 2026-11-29 — Mecanismo de siembra: Perforador por Tornillo Sinfín Vertical (Auger Drill)

**Fase:** Inception (G0)  
**Tipo:** Decisión de Mecánica / Actuación  
**Severidad:** Crítico  

**Descripción:**  
Se seleccionó un sistema de perforación mediante tornillo sinfín vertical acoplado a una tolva dosificadora para la siembra de 3 semillas de maíz a 3 cm exactos de profundidad. Se descartó explícitamente el uso de un brazo robótico articulado.

**Causa Raíz / Justificación:**
1. **Direccionalidad del vector de fuerza:** La siembra es exclusivamente vertical hacia el suelo (eje Z-). Un brazo robótico de 3+ grados de libertad añade peso muerto, juego mecánico, holguras cinemáticas y tiempo de cálculo innecesario.
2. **Tiempo de ciclo en pista:** El reto impone un límite de <10 minutos para todo el circuito. El tornillo sinfín perfora, deposita la semilla y retrae en un solo movimiento lineal en segundos.
3. **Consumo energético y robustez:** Un motorreductor de torque para el sinfín y un servomotor de compuerta son sustancialmente más simples de controlar via micro-ROS y demandan menor corriente que servomotores dinámicos de brazo.

**Solución Aplicada:** Mecanismo vertical con guía lineal, motorreductor de barrena y dispensador rotativo indexado para 3 semillas.

---

### [RD-005] 2026-11-29 — Identidad del equipo y asignación de placa: "JJSS 7369"

**Fase:** Inception (G0)  
**Tipo:** Requerimiento Administrativo / Convocatoria  
**Severidad:** Normal  

**Descripción:**  
Se definió la placa oficial exigida por la convocatoria bajo la regla "4 letras + 4 dígitos no consecutivos".

**Definición:**
- **Placa:** `JJSS 7369` (Iniciales de los cuatro integrantes: Juan Diego, Juan José, Juan Sebastián y Sebastián; dígitos representativos del equipo 7, 3, 6, 9).
- **Equipo oficial:**
  - Sebastián (Líder)
  - Juan Diego (Electrónica / Red)
  - Juan José (Mecánica / Potencia)
  - Juan Sebastián (Software Base / Dashboard)

---

## Estadísticas

| Métrica | Valor |
|---------|-------|
| Total entradas | 5 |
| Errores críticos | 0 |
| Decisiones de arquitectura cerradas | 5 (RD-001 a RD-005) |
| Fase actual | Cierre Gate G0 -> Apertura Gate G1 (Elaboration) |
| Última actualización | 2026-11-29 |
