<!-- Generado por robotics-sdd — Extensión RUP (Elaboration, Gate G1) -->

# Requisitos No Funcionales: ROVER YODA 6379

**Fecha de creación:** 2026-12-10
**Versión:** 2.4.0 (Reestructuración Hardware/Software + eliminación de LiDAR + corrección RD-016 anteproyecto + RD-017/RD-018 hardware real en inventario)
**Autor:** robotic-rup (orquestador RUP/robotics-sdd) + Equipo YODA 6379
**Estado:** PROPUESTA para aprobación del equipo (Gate G1)
**Fase RUP:** Elaboration
**Trazabilidad:** Deriva de los Requisitos Funcionales REQ-01 a REQ-010 (`rover_2027.json` / `contexto_funcional.md` F-01 a F-08), `reglas_arquitectura.md` (RA-01 a RA-08), `fases_pruebas.md` (TP-01 a TP-07) y `registro_decisiones.md` (RD-001 a RD-014).

---

## 0. Decisiones base de esta versión (no reabrir sin registrar RD nuevo)

- **Decisión (RD-014, cierra RD-008/RD-008 bis; corregido por RD-016):** La locomoción es **VGSTR (Variable Geometry Single-Tracked Robot)** — oruga de geometría variable por lado, 6 motores en total (1 de tracción + 2 de pivote por lado), **adaptado de un anteproyecto previo concreto de un integrante del equipo** (curso Diseño Mecatrónico 1, UAO: CAD, prototipo físico parcial validado a 70° sin colisión, componentes verificados — RD-016), no diseño desde cero. Reemplaza la línea base de ruedas de goma. **Riesgo mecánico documentado y aceptado explícitamente por el equipo, no resuelto por la matriz comparativa** de `analisis_morfologico_locomocion.md` (que seguía prefiriendo la rueda compliant TPU) — mitigación mínima obligatoria: RA-08 (límite de carrera físico en cada uno de los 4 actuadores de pivote) + validación de banco (TP-01) antes de integración final, incluyendo el ensayo en suelo suelto que ni el anteproyecto de referencia completó.
- **Decisión (RD-012 + RD-013):** La navegación autónoma usa **GPS-RTK** como sensor primario de posición absoluta, con **estación base RTK propia en la pista** (baseline corto <50 m, sin NTRIP ni datos celulares). El modo de operación es **autónomo de principio a fin**; el operador solo emite comando de inicio de misión y E-STOP.
- **Decisión (RD-013 — vigente, corrige RD-012):** **No se monta LiDAR.** No existe ningún RNF de detección/evasión de obstáculos ni de fusión de localización asistida por LiDAR en este documento. La estimación de pose combina únicamente **GPS-RTK + IMU + odometría de encoders** (EKF/UKF de 3 fuentes). Esta ausencia es intencional y reduce el margen de tolerancia a pérdida de "fix" RTK frente a lo que se había estimado en RD-012 — ver RNF-SW-09.
- **Riesgo heredado sin cerrar (RD-012/RD-013):** No está validado si el entorno físico de la prueba de campo permite "fix" RTK estable (cielo despejado para rover y base). Los RNF de precisión de navegación son objetivos de diseño, no garantías de campo, hasta ejecutar la validación temprana exigida en RD-012/RD-013.
- **Propagación ya realizada (2026-12-10):** `documentacion_arquitectura.md`, `contexto_funcional.md` (F-01, F-07) y `bom_preliminar.md` ya incorporan VGSTR y GPS-RTK (sin LiDAR). Los huecos de contexto que permanecen son solo de modelo/costo concreto de hardware (receptor GPS-RTK, actuadores de pivote), no de arquitectura.

---

## A. Requisitos No Funcionales de HARDWARE

### A.1 Mecánica y Estructura (trazado a REQ-01)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-HW-01 | Envolvente dimensional del chasis | 60 x 60 x 60 cm (±25%) en reposo y en tránsito | RA-07, TP-01, REQ-01 |
| RNF-HW-02 | Tracción en terreno irregular (VGSTR) | El sistema de tracción VGSTR (oruga de geometría variable, RD-014: 2 motores de tracción + 4 motores de pivote) debe completar la pista de arena/piedra/tierra arcillosa sin detenerse ni volcar | REQ-01, TP-04 |
| RNF-HW-03 | Masa total del rover con batería instalada | Compatible con el par motor disponible (M-01/M-02/M-03, `bom_preliminar.md`, VGSTR); debe cuantificarse explícitamente al cerrar el BOM de tracción | REQ-01, TP-01 |
| RNF-HW-20 | Redundancia de límite de carrera en actuadores de pivote (VGSTR) | Cada uno de los 4 motores de pivote de geometría debe tener su propio límite de carrera físico independiente, sin depender solo de software. Rango de referencia validado en anteproyecto (RD-016): 70° por soporte sin colisión (50° externo, recto, 20° interno) | RA-08, RD-014, RD-016 |
| RNF-HW-21 | Validación de banco del mecanismo de geometría variable antes de integración final | El VGSTR debe probarse en banco bajo condiciones TP-01 (arena/piedra/tierra) antes de integrarse al chasis definitivo — el ensayo en suelo suelto es el hueco empírico más crítico, ya que ni el anteproyecto de referencia (RD-016) lo hizo | RA-08, RD-014, RD-016 |

### A.2 Potencia y Energía (trazado a REQ-01, REQ-02, REQ-06)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-HW-04 | Autonomía de batería | **> 30 minutos** de operación continua (navegación + siembra + sensado + telemetría) | contexto_funcional.md §7 (rúbrica Mecánica y Energía) |
| RNF-HW-05 | Aislamiento galvánico de alimentación | Ramal de potencia de motores/barrena separado del ramal lógico (RPi/ESP32/receptor GPS-RTK) mediante convertidor DC-DC Buck independiente con filtrado LC | RA-04 |
| RNF-HW-06 | Rizado/caída de tensión en el carril de 5V de la Raspberry Pi | **ΔV < 0.2 V** durante picos de corriente de motores de tracción y barrena | RA-04, TP-07 |
| RNF-HW-07 | Reinicios no controlados del SoC (Raspberry Pi) por brownout | **Cero** reinicios durante arranque/parada de tracción o del motor de la barrena | RA-04, TP-07 |
| RNF-HW-08 | Protección contra sobrecorriente | Fusible dimensionado en el banco de baterías (línea base: 15A, `bom_preliminar.md` P-05) | bom_preliminar.md |

### A.3 Sensórica e Instrumentación (trazado a REQ-04, REQ-07, REQ-08)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-HW-09 | Error de calibración de sensores ambientales (temperatura, humedad, presión — BME280) | **< 5%** de desviación contra instrumento de referencia | REQ-07, TP-03 |
| RNF-HW-10 | Linealidad/monotonicidad de sensores UV y pH | Respuesta monotónica sin inversión de signo en el rango de operación de la pista | REQ-07, TP-03 |
| RNF-HW-11 | Resolución de la cámara de navegación/monitoreo | Mínimo 720p a 30 fps | REQ-08, bom_preliminar.md C-04 |
| RNF-HW-12 | Captura de audio a bordo | Micrófono USB con captación continua durante el recorrido, sin cortes audibles | REQ-08, bom_preliminar.md A-04 |

### A.4 Navegación — Hardware GPS-RTK (trazado a REQ-06; RD-012/RD-013; sin LiDAR)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-HW-13 | Receptor GPS-RTK a bordo del rover | Debe soportar modo "rover" de una solución RTK y entregar estado de fix (`fixed`/`float`/`none`) a la capa de software | RD-012/RD-013 (hueco de contexto: modelo de hardware aún no seleccionado en `bom_preliminar.md`) |
| RNF-HW-14 | Estación base RTK | Unidad fija en la pista con enlace de corrección radio/WiFi local hacia el rover, baseline <50 m, sin dependencia de NTRIP ni datos celulares | RD-012/RD-013 |
| RNF-HW-15 | Línea de vista de cielo (GNSS) | El montaje del receptor en el rover no debe tener obstrucciones (chasis, cámara, antenas) que bloqueen la vista cenital de satélites | RD-012/RD-013 — pendiente de validar en campo |
| RNF-HW-16 | Masa y consumo adicional del módulo GPS-RTK | Debe cuantificarse explícitamente en `bom_preliminar.md` antes de cerrar el presupuesto de masa/energía del chasis (acción pendiente de RD-012/RD-013) | RD-012/RD-013, RA-07 |
| RNF-HW-17 | IMU y encoders de respaldo | Deben estar presentes físicamente como única fuente de respaldo de pose ante pérdida de "fix" RTK (no hay LiDAR de respaldo — RD-013) | RD-013 |

### A.5 Comunicaciones — Hardware (trazado a REQ-09)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-HW-18 | Alcance del enlace WiFi a Estación Base | Cobertura confiable a **10 metros lineales** en línea de vista desde el inicio de pista | F-05, TP-05 |
| RNF-HW-19 | Pulsador de parada de emergencia físico | E-STOP de desconexión total de potencia de motores, accesible al operador durante toda la misión autónoma | F-05, bom_preliminar.md P-04 |

---

## B. Requisitos No Funcionales de SOFTWARE

### B.1 Rendimiento y Tiempo de Respuesta (trazado a REQ-02, REQ-05, REQ-06)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-SW-01 | Tiempo total de misión (navegación + siembra) | **< 10 minutos** desde inicio de pista hasta confirmación de siembra | REQ-02, TP-04 |
| RNF-SW-02 | Frecuencia de control de tracción | `/cmd_vel` a **10 Hz** mínimo, jitter **< 50 ms** | documentacion_arquitectura.md §3.2 |
| RNF-SW-03 | Frecuencia de estimación de pose (fusión GPS-RTK + IMU + odometría, sin LiDAR) | **≥ 20 Hz** de salida del nodo `localization_fusion_node` | RD-013 |
| RNF-SW-04 | Frecuencia de publicación de telemetría ambiental | **1 Hz** hacia el broker MQTT | documentacion_arquitectura.md §3.2, TP-05 |
| RNF-SW-05 | Latencia de parada de emergencia (watchdog E-STOP) | Corte de señal a motores en **≤ 2.0 s** tras pérdida de enlace o comando explícito | RA-05, TP-06 |
| RNF-SW-06 | Ciclo de siembra (perforación + dosificación + retracción) | Objetivo de diseño **≤ 60 s** por ciclo completo, dentro del presupuesto de 10 min totales | REQ-05, REQ-03 |
| RNF-SW-07 | Tiempo hasta primer "fix" RTK (TTFF) antes de iniciar misión | **≤ 60 s** desde encendido de estación base y rover en posición de arranque | RD-012/RD-013 — sin dato de hardware aún, validar en campo |

### B.2 Precisión y Fusión de Datos (trazado a REQ-03, REQ-04, REQ-06; sin LiDAR)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-SW-08 | Precisión de posicionamiento horizontal en modo RTK "fix" | **≤ 2-3 cm** (1σ) con estación base de baseline corto <50 m | RD-012/RD-013 — valor típico de literatura, pendiente de validar con receptor concreto |
| RNF-SW-09 | Tolerancia a pérdida de "fix" RTK (endurecida por eliminación de LiDAR) | El sistema debe declarar el estado de fix (`fixed`/`float`/`none`) en tiempo real; si pierde "fix" por más de **1.5 s** (ventana reducida frente al diseño con LiDAR de RD-012, ya que solo quedan IMU + odometría como respaldo), debe forzar parada segura en vez de continuar navegando a ciegas. El umbral exacto debe recalibrarse con datos reales de deriva de IMU+odometría (Acción Requerida RD-013) | RD-013 (corrige RNF-09 de v1.0.0) |
| RNF-SW-10 | Profundidad de siembra (control software del tope) | **30 mm ± 2 mm**, verificado por software contra el sensor de fin de carrera (no solo temporización) | REQ-03, RA-06, TP-02 |
| RNF-SW-11 | Asociación espacial de lecturas ambientales a posición | Cada lectura publicada en `/env/sensors` debe asociarse a la pose vigente de `localization_fusion_node` con desfase temporal **< 200 ms** | REQ-04 |

### B.3 Confiabilidad y Disponibilidad (trazado a REQ-01, REQ-06, REQ-09)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-SW-12 | Pérdida de paquetes de telemetría MQTT | **< 1%** en condiciones nominales (10 m, línea de vista) | TP-05 |
| RNF-SW-13 | Disponibilidad del "fix" RTK durante la ventana de misión | Objetivo de diseño: **≥ 95%** del tiempo de misión en estado "fixed" o "float" aceptable; por debajo de ese umbral se considera riesgo de campo no mitigado | RD-012/RD-013 — objetivo de diseño, no medido |
| RNF-SW-14 | Resiliencia del nodo de fusión ante pérdida de una fuente | `localization_fusion_node` debe degradar de forma controlada (de 3 fuentes a 2, o a 1) sin caída total del sistema si GPS-RTK, IMU u odometría fallan individualmente | RD-013 |
| RNF-SW-15 | Estabilidad del software de misión (FSM) | Sin bloqueos/deadlocks durante la transición `ESTADO_NAVEGACION -> ESTADO_SENSADO -> ESTADO_SIEMBRA -> ESTADO_FIN` | documentacion_arquitectura.md §3.1 |

### B.4 Seguridad Operacional del Software (Safety — trazado a RA-05)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-SW-16 | Watchdog de enlace inalámbrico | Timeout máximo **2.0 s**; al expirar, el software fuerza la señal a motores a cero de inmediato | RA-05, TP-06 |
| RNF-SW-17 | Watchdog de pérdida de "fix" RTK | Debe tratarse como condición de seguridad independiente del watchdog de enlace (RNF-SW-16); ver umbral endurecido en RNF-SW-09 | RD-013 (nuevo, sin LiDAR de respaldo) |
| RNF-SW-18 | Prioridad de parada segura | Ante pérdida simultánea de enlace y de "fix" RTK, el software debe priorizar la parada segura sobre cualquier intento de continuar navegación "a ciegas" | RD-012/RD-013 |

### B.5 Seguridad de la Información (Security — trazado a REQ-09, REQ-010)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-SW-19 | Cifrado de payload de telemetría MQTT | Cifrado simétrico (AES-128 / lineamiento MSPI) aplicado antes de publicar en el broker | documentacion_arquitectura.md §4, F-05 |
| RNF-SW-20 | Integridad del payload | Hash de verificación (`seguridad_hash`) incluido en cada mensaje JSON | documentacion_arquitectura.md §4 |
| RNF-SW-21 | Canal de corrección RTK (estación base → rover) | Debe operar en un enlace local propio (radio/WiFi), sin exponer la corrección a la red pública ni depender de servicios externos | RD-012/RD-013 |

### B.6 Mantenibilidad y Modificabilidad del Software

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-SW-22 | Aislamiento de entorno Python | Todo el software en `.venv --system-site-packages`; prohibido instalar dependencias en el Python del sistema | RA-01, AGENTS.md (regla dura de cátedra) |
| RNF-SW-23 | Tipado de interfaces entre nodos | Prohibido texto plano serial no tipado; uso exclusivo de mensajes ROS2 estándar o `rover_interfaces` propio | RA-02 |
| RNF-SW-24 | Trazabilidad documental (Single Source of Truth) | Ningún cambio de arquitectura (tópicos, nodos, sensores) se implementa antes de documentarse en `docs/` y registrarse en `registro_decisiones.md` | RA-03 |
| RNF-SW-25 | Prohibición explícita de módulos LiDAR en el código | Ningún nodo, launch file, dependencia o mensaje del repositorio debe referenciar drivers de LiDAR (p. ej. `rplidar_ros`, `sllidar_ros2`) ni tópicos `/scan` asociados a percepción de obstáculos | RD-013 |

### B.7 Gestión de Datos e Interoperabilidad (trazado a REQ-010)

| ID | Requisito No Funcional | Valor Objetivo | Fuente |
|---|---|---|---|
| RNF-SW-26 | Formato de almacenamiento/exportación | JSON y CSV con metadatos y licencia abierta, alineado a datos.gov.co | REQ-010, F-06 |
| RNF-SW-27 | Validación de esquema en la Estación Base | Las lecturas recibidas deben validarse contra un esquema JSON antes de publicarse en el Dashboard | REQ-010 |
| RNF-SW-28 | Stack de software | ROS 2 LTS (Humble/Jazzy según RPi) sobre Ubuntu 22.04 LTS | RD-001 (parte vigente, no afectada por RD-012/RD-013) |

---

## C. Preguntas Abiertas (no resolver por inferencia — requieren decisión o dato de hardware concreto)

1. **Modelo/alcance del receptor GPS-RTK:** RNF-HW-13/14/16 y RNF-SW-07/08 usan valores típicos de literatura (RTK fijo ~2-3 cm), no datos de un receptor ya seleccionado. Deben recalibrarse en cuanto `bom_preliminar.md` incorpore el hardware real. (Nota: para la locomoción VGSTR, RD-018 corrigió el inventario real a 3/6 motores + 3/6 drivers — el GPS-RTK sigue sin candidato ni hardware adquirido, pero el IMU y el sensor de corriente sí están cerrados.)
2. **3 motores Pololu + 3 drivers BTS7960 faltantes (RD-017, corregido por RD-018):** el mapeo de control es 1 driver = 1 motor (sin excepción, confirmado por el equipo); el inventario real es simétrico 3/6 en ambos. Hasta que se complete la compra combinada, no puede ejecutarse el ensayo de banco completo del VGSTR (6 motores simultáneos) exigido por RA-08/TP-01 — solo un subconjunto de 3.
3. **Validación de línea de vista de cielo en la sede de prueba:** RNF-HW-15 y RNF-SW-13 dependen de que Aduanilla de Paiba permita "fix" RTK estable. Si no, estos RNF deben reabrirse con un plan de contingencia explícito — sin LiDAR de respaldo, la única alternativa discutible sería odometría/IMU pura con menor precisión absoluta, lo cual reabre la pregunta original que motivó RD-012.
4. **Umbral exacto de RNF-SW-09 (1.5 s):** es un valor de diseño provisional, no medido. Debe fijarse con datos reales de deriva de IMU+odometría (Acción Requerida 3 de RD-013) antes de implementar `localization_fusion_node` en Construction.
5. **Definición operativa de "parada segura" (RNF-SW-18):** no está definido si significa frenado total inmediato (como RA-05) o un comportamiento intermedio (reducción de velocidad + intento de recuperación de fix por N segundos). Requiere decisión explícita antes de implementación.

---

**Histórico de cambios:**
| Fecha | Versión | Cambio | Autor |
|---|---|---|---|
| 2026-12-10 | 1.0.0 | Creación inicial de RNF, incorporando RD-012 (GPS-RTK autónomo + LiDAR de fusión de localización, sin detección de obstáculos) | robotic-rup + Sebastián |
| 2026-12-10 | 2.0.0 | Eliminación total de LiDAR (RD-013); reestructuración completa del documento en RNF de Hardware (A) y RNF de Software (B), trazados explícitamente a REQ-01..REQ-010; endurecimiento del umbral de tolerancia a pérdida de fix RTK (RNF-SW-09) por ausencia de respaldo LiDAR | robotic-rup + Sebastián |
| 2026-12-10 | 2.1.0 | Propagación de RD-014 (VGSTR cierra RD-008/RD-008 bis): RNF-HW-02 actualizado a VGSTR, nuevos RNF-HW-20/21 (redundancia de límite de carrera y validación de banco por RA-08); eliminado el bloqueo "RD-008 abierto" de todo el documento | robotic-rup + Sebastián |
| 2026-12-10 | 2.2.0 | Corrección RD-016: existe anteproyecto previo concreto (CAD + prototipo + componentes verificados, Pololu 150:1 37Dx73L); RNF-HW-20/21 actualizados con cifra validada (70°/3 modos); hueco de contexto de motores VGSTR marcado como cerrado (solo pendiente disponibilidad local) | robotic-rup + Sebastián |
| 2026-12-10 | 2.3.0 | RD-017: motores (6/6), IMU (MPU6050) y ACS712 confirmados EN INVENTARIO con specs oficiales de datasheet; nuevo hueco de contexto abierto sobre 3 drivers BTS7960 faltantes (mapeo 1:1 driver-motor) que bloquean el ensayo de banco completo de RA-08/TP-01 | robotic-rup + Sebastián |
| 2026-12-10 | 2.4.0 | Corrección RD-018: inventario real de motores es 3/6, no 6/6 como decía RD-017 (faltan comprar 3 motores Y 3 drivers, no solo drivers); revisión visual de imágenes del anteproyecto confirma banco de pruebas electrónico real y matiza que el rango de 70° es validación geométrica en CAD, no ensayo motorizado filmado | robotic-rup + Sebastián |
