<!-- Template: diseno_mecanismo_siembra.md -->
<!-- Generado por robotic-rup — Elaboration (Gate G1) -->

# Diseño Técnico del Mecanismo de Siembra de Precisión: Barrena Vertical y Tolva Indexada

**Rover:** YODA 6379  
**Requisito Normativo:** Siembra de 3 semillas de maíz a exactamente $3.0\text{ cm}$ de profundidad en suelo irregular en $<10\text{ min}$.  
**Fecha:** 2026-11-30  
**Versión:** 1.0.0  

---

## 1. Justificación Mecatrónica: Barrena Vertical vs. Brazo

| Parámetro | Brazo Articulado (Descartado) | Barrena Vertical Helicoidal (Seleccionado) |
|---|---|---|
| **Grados de Libertad (DoF)** | 3 o 4 servomotores / articulaciones | 1 eje lineal Z + 1 eje rotacional de barrena + 1 servo tolva |
| **Vector de Fuerza de Excavación** | Momento de torsión complejo que desestabiliza el chasis | Fuerza axial normal colineal con el peso del rover ($F_z$) |
| **Tiempo de Ciclo en Pista** | 45 - 90 segundos por orificio | 8 - 15 segundos por orificio |
| **Consumo y Masa** | Alto consumo continuo en servos; masa suspendida alta | Motorreductor DC apagado en reposo; centro de masa bajo |
| **Repetibilidad a 3 cm** | Dependiente de cinemática inversa y juego de engranajes | **Garantizada mecánicamente por tope rígido colineal** |

---

## 2. Cinemática y Componentes del Mecanismo

```
              [Micro-Servo MG90S]
                      |
              [Tolva Giratoria 3 Alvéolos]
                      |
                      v  (Tubo de caída de semilla)
 [Motor Descenso Z]   |
       |              |
  [Husillo T8]        |
       |              |
 [Placa Móvil Z] -----+---- [Motorreductor DC de Barrena]
       |                          |
 [Tope Físico + Endstop]          |
       |                          v
       |               [Barrena Helicoidal Ø 28 mm]
=======|==========================|========================= (Nivel de Suelo)
       |                          |  Profundidad = 30 mm
       +--- (Tope mecánico a 3cm) v  
```

### 2.1 Eje de Penetración Vertical (Eje Z)
- **Actuador:** Mecanismo de husillo trapezoidal T8 con tuerca antibacklash o motorreductor N20 con cremallera vertical.
- **Carrera Total (Stroke):** $100\text{ mm}$
  - Posición de tránsito (Home): $+70\text{ mm}$ sobre el nivel del suelo (evita colisiones con piedras y montículos en pista).
  - Posición de penetración máxima: $-30\text{ mm}$ dentro del sustrato.
- **Redundancia de Cota (30 mm):**
  1. *Tope mecánico rígido:* Collarín de aluminio fijado en la corredera que frena el avance axial a exactamente 30 mm respecto al patín de apoyo.
  2. *Sensor eléctrico de contacto:* Microswitch de final de carrera conectado al ESP32 que interrumpe la alimentación del motor Z al dispararse.

### 2.2 Barrena Helicoidal (Tornillo Sinfín)
- **Geometría:** Espiral helicoidal continua de paso corto ($P = 15\text{ mm}$, diámetro exterior $\varnothing = 28\text{ mm}$, longitud activa $50\text{ mm}$).
- **Material:** Acero al carbono o filamento PETG reforzado con fibra de carbono (impresión 3D con relleno al 100% y perímetros múltiples).
- **Accionamiento:** Motorreductor DC metálico de 12V con reductora planetaria (100 - 150 RPM, torque mínimo $8\text{ kg}\cdot\text{cm}$).
- **Modo de Operación:**
  - Giro directo (horario): Desplaza el material hacia la superficie abriendo una cavidad limpia de 30 mm.
  - Giro inverso (antihorario): Compactación suave del terreno tras la caída de la semilla.

### 2.3 Tolva Dosificadora de Precisión para Maíz
- **Desafío:** El maíz tiene forma irregular y puede atascarse fácilmente en orificios estrechos.
- **Solución (Rueda dosificadora de alvéolos):**
  - Disco horizontal con 3 alvéolos calibrados para albergar 1 grano de maíz por cavidad.
  - El servomotor MG90S rota en pasos discretos de $120^\circ$.
  - Cada paso alinea un alvéolo con el tubo de caída vertical adyacente a la barrena.
  - Un cepillo flexible o lámina de silicona superior enrasa el grano excedente evitando atascos.

---

## 3. Máquina de Estados de la Secuencia de Siembra (micro-ROS)

```
[IDLE] 
  |--> Recibe `/seeding/command = START` desde ROS 2
  v
[APOYAR_PATIN] Rover frenado con motores de tracción en lock
  v
[ACTIVAR_BARRENA] Motor de barrena arranca en sentido horario (120 RPM)
  v
[DESCENDER_Z] Motor lineal Z baja la barrena hasta accionar endstop de -30 mm
  v
[DETENER_Z] Barrena gira 2 segundos adicionales en cota para limpiar el orificio
  v
[DISPENSAR_SEMILLA] Servo de tolva gira 120°, semilla cae al fondo del hoyo (3 cm)
  v
[RETRAER_Z] Motor Z asciende a posición Home (+70 mm) mientras barrena gira en reversa
  v
[CONFIRMAR_MISION] ESP32 publica `/seeding/status = DONE` con timestamp y telemetría
  v
[IDLE]
```

---

## 4. Cierre de la Decisión (RD-019, 2026-12-10): el equipo revierte a Brazo Articulado, no a la Barrena Vertical que este documento recomendaba

**Este documento NO se modifica ni se recalcula con datos inventados.** Se deja constancia formal de que, pese a que el análisis de la sección 1 concluye que la Barrena Vertical era la opción **"Seleccionada"** frente al Brazo Articulado **"Descartado"**, el equipo instruyó directamente (mandato de Ferney, confirmado el 2026-12-10, registrado en RD-019) adoptar un **manipulador articulado de 4 GDL** con la barrena como efector final.

**Hallazgo relevante para quien lea este documento después:** este análisis cuantificó explícitamente tres riesgos del brazo que RD-019 no refuta ni mitiga todavía:
1. **Tiempo de ciclo:** 45-90 s por orificio (brazo) vs 8-15 s (barrena fija) — hasta 75 s de diferencia sobre el presupuesto total de misión de 600 s (<10 min, REQ-02). No se ha recalculado el presupuesto de tiempo total con el manipulador real.
2. **Consumo y masa:** "Alto consumo continuo en servos; masa suspendida alta" — exactamente el riesgo que RA-09 (nueva regla de RD-019) exige mitigar con un presupuesto de masa/estabilidad todavía no hecho.
3. **Repetibilidad a 3 cm:** "Dependiente de cinemática inversa y juego de engranajes" (brazo) vs "garantizada mecánicamente por tope rígido colineal" (barrena fija) — el manipulador requiere posicionar el efector final con precisión angular antes de confiar en el tope mecánico reubicado (RA-06), lo cual es un riesgo de control, no solo mecánico.

No se reevalúa el manipulador con una fila nueva en esta tabla porque hacerlo sin datos reales de ciclo/consumo/masa del diseño del equipo sería inventar una cifra — en su lugar, se registra en `registro_decisiones.md` (RD-019, con hallazgo adicional en RD-020) que la decisión se tomó por mandato del equipo, aceptando explícitamente estos tres riesgos ya cuantificados por este documento, sin resolverlos.

**Este documento permanece como el análisis cuantitativo de referencia** — si el manipulador falla el presupuesto de tiempo/masa/repetibilidad en banco (actividades 6-7 de REQ-03 en `ruta_accion_cumplimiento_rf.md`), este documento es el punto de partida para evaluar si revertir de nuevo a la barrena fija, no algo a descartar por haber sido "superado" por una decisión que nunca compitió formalmente en él.
