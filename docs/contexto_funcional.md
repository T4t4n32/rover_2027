<!-- Template: contexto_funcional.md -->
<!-- Generado por robotics-sdd — Fase 1 (Inception RUP, Gate G0 Cerrado) -->

# Contexto Funcional: ROVER YODA 6379

**Fecha de creación:** 2026-11-24  
**Última actualización:** 2026-12-10  
**Versión:** 1.4.0 (Línea Base Aprobada - Gate G0 Cerrado; placa actualizada por RD-007; locomoción VGSTR por RD-014, corregida por RD-016; navegación GPS-RTK sin LiDAR por RD-012/RD-013; mecanismo de siembra revertido a manipulador 4 GDL por RD-019)  
**Autor:** Lucky / robotic-rup (orquestador RUP/robotics-sdd) + Equipo YODA 6379  
**Estado:** APROBADO por el equipo (líder: Ferney)  

**Fuente normativa:** https://aesscolombia.blogspot.com/p/rover-2027.html  
(Reto de Innovación ROVER 2027, AESS Colombia / Universidad Distrital Francisco José de Caldas, IEEE AESS. Documento original: Germán Cabuya Parra.)

---

## 1. ¿Qué es el proyecto?

Un rover terrestre con arquitectura IoT de tres capas (percepción, red, aplicación) construido para el "Reto de Innovación ROVER 2027": certamen de robótica terrestre y simulación de exploración marciana organizado por IEEE AESS Colombia y la Universidad Distrital Francisco José de Caldas. 

El rover debe recorrer de forma autónoma (GPS-RTK, sin teleoperación continua — RD-012/RD-013) una pista de terreno irregular que simula suelo marciano/agrícola (~1 x 6 m) en un tiempo inferior a 10 minutos, portando una suite de sensores ambientales calibrados, cámara de video y micrófono, ejecutando en cabecera o punto designado una siembra de precisión de tres semillas de maíz a exactamente 3 cm de profundidad mediante un tornillo sinfín vertical, mientras transmite telemetría en tiempo real mediante MQTT a una estación base situada a 10 metros. El operador humano solo emite el comando de inicio de misión y controla la parada de emergencia (E-STOP).

## 2. ¿Qué problema resuelve?

Demostrar un sistema robótico móvil robusto de bajo costo con componentes locales para agricultura de precisión y exploración en terrenos hostiles, capaz de:
1. Navegar terreno no estructurado (arena, piedra, tierra arcillosa).
2. Adquirir y validar variables agro-climáticas (temperatura, humedad, presión atmosférica, radiación UV, pH).
3. Transmitir telemetría segura bajo lineamientos de Gobierno Digital (MSPI / datos abiertos).
4. Ejecutar siembra de precisión mecánica confiable sin depender de mecanismos complejos de múltiples grados de libertad que eleven el consumo de energía y la masa.

## 3. Idea Central

Rover de exploración y siembra de maíz con telemetría MQTT segura, arquitectura híbrida ROS 2 + micro-ROS ESP32, chasis todo-terreno a medida (60x60x60 cm ±25%) y sistema de perforación/dosificación por tornillo sinfín a 3 cm de profundidad.

## 4. Funcionalidades Principales

### 4.1 Funcionalidades Core (MVP — Rúbrica Oficial de Evaluación)

| ID | Funcionalidad | Descripción | Prioridad |
|---|---|---|---|
| F-01 | Locomoción todo-terreno (VGSTR) | Chasis nuevo (60x60x60 cm ±25%), tracción por oruga de geometría variable (VGSTR — Variable Geometry Single-Tracked Robot, RD-014) en terreno simulado (1x6 m arena/piedra/tierra) en <10 min | Alta (Obligatorio) |
| F-02 | Sensado agro-ambiental | Monitoreo y calibración de temperatura, humedad de aire, presión atmosférica, radiación UV y pH | Alta (Obligatorio) |
| F-03 | Mecanismo de siembra sinfín | Actuador vertical de tornillo sinfín con tolva dosificadora para 3 semillas de maíz a 3 cm exactos | Alta (Obligatorio) |
| F-04 | Percepción audiovisual | Cámara HD para navegación/monitoreo de pista + micrófono a bordo | Alta (Obligatorio) |
| F-05 | Telemetría bidireccional | Enlace inalámbrico (WiFi 2.4/5GHz) a estación base (10 m), protocolo MQTT con cifrado simétrico (MSPI) | Alta (Obligatorio) |
| F-06 | Estación Base / Dashboard | Interfaz gráfica receptora de telemetría, almacenamiento estructurado (JSON/XML) y formato Datos Abiertos | Alta (Obligatorio) |

### 4.2 Funcionalidades Extendidas (Elaboration / Construction)

| ID | Funcionalidad | Descripción | Prioridad |
|---|---|---|---|
| F-07 | Navegación autónoma GPS-RTK | Navegación autónoma de principio a fin (GPS-RTK + IMU + odometría, sin LiDAR — RD-012/RD-013) en ROS 2; el operador solo inicia la misión y controla la parada de emergencia | Alta |
| F-08 | Telemetría de diagnóstico | Monitoreo de batería (voltaje/corriente), temperatura de SoC Raspberry Pi y estado de nodos | Media |

## 5. Stakeholders y Equipo de Trabajo

### Equipo (Placa: YODA 6379)
- **Sebastián:** Integrante — Hardware, Integración y Control ROS2 (rango igual al resto del equipo; roles y cargos se distribuirán formalmente más adelante).
- **Juan Diego:** Co-desarrollador (Electrónica / Telemetría MQTT / Sensores).
- **Juan José:** Co-desarrollador (Diseño Mecánico / Mecanismo Sinfín / Chasis).
- **Juan Sebastián:** Co-desarrollador (Software de Estación Base / Dashboard / Documentación).

> **Nota de gobernanza (RD-009):** El liderazgo técnico y real del proyecto corresponde a **Ferney** (mentor del semillero). Ferney no figura en el formulario oficial de inscripción AESS (los docentes/mentores no pueden inscribirse como expositores); uno de los 4 integrantes listados arriba figurará como "líder" puramente administrativo en ese formulario, pendiente de decidir cuál. Adicionalmente, el equipo ampliado de colaboradores del semillero que participa en el desarrollo es de ~11-12 personas a la fecha; solo los 4 nombres anteriores figuran como expositores oficiales ante AESS.

### Stakeholders Externos
- **Jurado de Interventoría (IEEE AESS / IEEE PES):** Evaluación contra rúbrica de 100 puntos.
- **AESS Colombia / Universidad Distrital Francisco José de Caldas:** Entidad convocante y sede del evento (Bogotá) — NO es la institución de origen del equipo.
- **Institución de origen del equipo:** Semillero de Robótica, Universidad Autónoma de Occidente (UAO), Cali, Valle del Cauca. El equipo participa como grupo externo/regional en una convocatoria organizada en Bogotá (ver RD-011 sobre implicación logística de desplazamiento Cali-Bogotá para el evento presencial del 23-abr-2027).
- **Comunidad de Datos Abiertos:** Consumo de telemetría en formatos estandarizados.

## 6. Restricciones y Supuestos

### Restricciones Normativas (Convocatoria)
- **Dimensiones:** Chasis de 60 x 60 x 60 cm (±25%).
- **Pista de prueba:** 1 m ancho x 6 m largo con arena, piedra y tierra; tiempo límite <10 minutos.
- **Siembra:** Exactamente 3 semillas de maíz a 3 cm de profundidad.
- **Estación Base:** Separada 10 m lineales del inicio de pista. Protocolo MQTT/CoAP con cifrado básico.
- **Formato:** JSON/XML en Dashboard público de Datos Abiertos.
- **Fechas Hito (CORREGIDAS 2026-12-04 por verificación directa del formulario oficial de expositores — ver RD-010):**
  - **15 de febrero de 2027:** Cierre de inscripción de expositores (formulario completo: placa, abstract 90 palabras, descripción 120 palabras, nombre del grupo, documento de identidad del líder, categoría, institución).
  - **30 de enero de 2027:** Entrega de CDR (6-8 diapositivas), Paper IEEE (3 páginas), BOM local — NOTA (RD-010): la convocatoria liga "documentos de exposición" al mismo 15-feb-2027 de inscripción; esta fecha interna del 30-ene queda como margen de seguridad propio del equipo (1er borrador listo antes del plazo oficial), no como fecha distinta exigida por AESS.
  - **23 de abril de 2027, 7:50 AM a 1:10 PM:** Evento presencial y prueba de campo en sede Aduanilla de Paiba (Calle 13 # 31-75, Bogotá) — confirmado por el formulario de inscripción de visitantes.
  - **Categoría del equipo: "Cóndores"** (1° a 7° semestre / técnicos / tecnológicos), NO "Águilas" (8°-10° semestre y posgrados) — corregido tras leer la definición exacta en el formulario de expositores. Verificar composición real del equipo (semestres) antes de marcar la categoría definitiva.

### Supuestos y Decisiones Técnicas Consolidadas (Línea Base G0)
- ✅ **Stack de Software:** ROS 2 LTS (Humble/Jazzy) LTS en Compute Principal (Raspberry Pi 4 o 5). Modo semi-autónomo asistido (RD-001).
- ✅ **Chasis y Cómputo (RD-002):** Chasis nuevo diseñado y fabricado para el certamen. Se descarta Dongguan (incompatible con ROS 2, dimensiones no aptas y activo restringido del semillero). Microcontrolador ESP32 con micro-ROS para tiempo real.
- ✅ **Mecanismo de Siembra (RD-004, revertida por RD-019):** Línea base original: perforación vertical con tornillo sinfín (auger drill) accionado por motor DC/paso a paso y servomecanismo de tolva para dosificación de 3 semillas. **Revertido por mandato del equipo/Ferney (RD-019):** manipulador articulado de 4 GDL (transmisión por poleas, muñeca con engranajes cónicos) que porta la barrena como efector final para extraer suelo, sembrar y tapar. Riesgo de consumo/vuelco reintroducido explícitamente (4 motores, uno más que los 3 ya descartados en RD-004) y aceptado sin resolver — ver RA-09 (mitigación mínima exigida, presupuesto de masa/estabilidad pendiente).
- ✅ **Placa e Identidad (RD-005, superada por RD-007):** Placa oficial vigente `YODA 6379`.
- ✅ **Locomoción (RD-014, cierra RD-008/RD-008 bis; corregido por RD-016):** VGSTR (Variable Geometry Single-Tracked Robot) — oruga de geometría variable por lado, 6 motores en total (1 de tracción + 2 de pivote por lado), **adaptado de un anteproyecto previo concreto** de un integrante del equipo (curso Diseño Mecatrónico 1, UAO; CAD, prototipo físico parcial y componentes verificados — ver RD-016), no diseño desde cero. Reemplaza la línea base de ruedas de goma (M-01/M-02). Riesgo mecánico documentado y aceptado explícitamente por el equipo, no resuelto por matriz comparativa — ver RA-08 (mitigación mínima exigida).
- ✅ **Navegación (RD-012, corregido por RD-013):** GPS-RTK autónomo de principio a fin, con estación base RTK propia en pista (baseline corto <50 m). Sin LiDAR bajo ninguna circunstancia — la estimación de pose fusiona solo GPS-RTK + IMU + odometría de encoders.

## 7. Métricas de Éxito (Rúbrica de 100 Puntos)

| Componente | Puntos | Criterio de Cumplimiento en Diseño |
|---|---|---|
| Mecánica y Energía | 22 pts | Chasis dentro de cotas, tracción efectiva en arena/piedra, autonomía de batería >30 min |
| Hardware e Instrumentación | 20 pts | Sensores calibrados con error <5%, siembra a 3 cm (±2 mm) con tornillo sinfín |
| Software, Red y Telemetría | 20 pts | Nodos ROS2 estables, publicación MQTT periódica (1 Hz), cifrado en payload |
| Gestión de Datos y Dashboard | 20 pts | Visualización en Dashboard, esquemas JSON validados, exportación a datos abiertos |
| Sustentación y Documentación | 18 pts | CDR riguroso, Paper IEEE 3 páginas, BOM sustentado en economía local |
| **Total** | **100 pts** | **Evaluación Global de Interventoría** |

---

**Histórico de cambios:**
| Fecha | Versión | Cambio | Autor |
|---|---|---|---|
| 2026-11-24 | 0.1.0 | Creación inicial de requerimientos | Lucky |
| 2026-11-29 | 1.0.0 | Cierre de Gate G0: Descarte de Dongguan, confirmación de tornillo sinfín, asignación de placa JJSS 7369 y equipo completo | robotic-rup + Sebastián |
| 2026-12-04 | 1.1.0 | Corrección de línea base: placa oficial actualizada a YODA 6379 (ver RD-007); sincronización con paquete_inscripcion.md | robotic-rup (auditoría) |
| 2026-12-10 | 1.2.0 | F-01 actualizado a locomoción VGSTR (RD-014, cierra RD-008/RD-008 bis); F-07 reescrito de "Semi-autónoma" a "Navegación autónoma GPS-RTK" (RD-012/RD-013, sin LiDAR); nuevos supuestos consolidados en §6 | robotic-rup + Sebastián |
| 2026-12-10 | 1.3.0 | Corrección RD-016: eliminada la afirmación "diseño propio desde cero" del VGSTR — existe un anteproyecto previo concreto (CAD + prototipo + componentes verificados) de un integrante del equipo | robotic-rup + Sebastián |
| 2026-12-10 | 1.4.0 | RD-019: mecanismo de siembra revertido de tornillo sinfín fijo (RD-004) a manipulador de 4 GDL + barrena como efector final, por mandato del equipo/Ferney — riesgo de consumo/vuelco reintroducido y aceptado sin resolver (RA-09) | robotic-rup + Sebastián |
