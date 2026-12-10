<!-- Template: paper_ieee_borrador.md -->
<!-- Generado por robotic-rup — Entregable Teórico Oficial (30 de enero de 2027) -->

# Estado de Avance del Proyecto ROVER YODA 6379: Sistema Robótico Terrestre para Monitoreo Agro-Ambiental y Siembra de Precisión en Terrenos Hostiles

**Autores:**  
Sebastián, Juan Diego, Juan José, Juan Sebastián  
*Facultad de Ingeniería, Universidad Distrital Francisco José de Caldas / Red T4OS*  
Bogotá D.C., Colombia  

---

## Resumen (Abstract)
El presente artículo describe el estado de desarrollo del vehículo robótico terrestre **ROVER YODA 6379**, concebido en el marco del certamen tecnológico *Reto de Innovación ROVER 2027* organizado por IEEE AESS Colombia. El sistema implementa una arquitectura IoT desacoplada de tres capas integrando el framework ROS 2 en un sistema embebido Linux de alto nivel (Raspberry Pi) y control determinista de tiempo real mediante micro-ROS sobre microcontrolador ESP32. Para solventar los requerimientos de la misión en una pista de terreno simulado no estructurado (~1 x 6 m en <10 min), se diseñó un chasis modular de bajo costo con componentes locales y un mecanismo vertical de perforación y siembra de precisión basado en barrena helicoidal (tornillo sinfín) que garantiza la colocación de tres semillas de maíz a una cota exacta de 3 cm. Asimismo, se incorpora una suite sensorial para la caracterización microclimática (temperatura, humedad, presión, radiación UV y pH) enlazada mediante telemetría MQTT cifrada hacia una estación base remota orientada a la apertura de datos públicos.

**Palabras clave:** Robótica móvil, ROS 2, micro-ROS, Siembra de precisión, Telemetría IoT, Reto ROVER 2027, Sensores agro-ambientales.

---

## I. Introducción
La exploración robótica en entornos no estructurados y la modernización de la agricultura mediante tecnologías de precisión demandan plataformas móviles compactas, energéticamente eficientes y de bajo costo. En Colombia, el acceso a sistemas comerciales de robótica agrícola suele verse limitado por costos elevados y escasa disponibilidad de refacciones locales.

El *Reto de Innovación ROVER 2027* plantea un escenario riguroso que emula simultáneamente los desafíos de la exploración de superficies planetarias (suelo marciano con arena, roca y tierra arcillosa) y las exigencias de la agricultura de precisión. La plataforma debe ser capaz de:
1. Navegar de forma autónoma por GPS-RTK (sin teleoperación continua; el operador solo inicia la misión y controla el E-STOP) una pista de prueba confinada ($1\text{ m} \times 6\text{ m}$) en un tiempo máximo de 10 minutos.
2. Adquirir y calibrar variables agro-climáticas superficiales.
3. Ejecutar una tarea mecánica de precisión crítica: excavar y depositar exactamente tres semillas de maíz a una profundidad de $3\text{ cm}$.
4. Retransmitir telemetría estructurada bajo protocolos estándar (MQTT) a una distancia de 10 metros.

Este trabajo presenta la línea base de diseño arquitectónico, mecánico y electrónico del prototipo **ROVER YODA 6379**, destacando el cumplimiento de las restricciones de la interventoría y la priorización de componentes disponibles en el mercado nacional.

---

## II. Arquitectura General y Distribución de Cómputo

Para garantizar alta fiabilidad sin comprometer el presupuesto, el sistema adopta una **arquitectura en capas distribuidas**:

### A. Capa de Percepción y Tiempo Real (Firmware Embebido)
Gobernada por un microcontrolador ESP32 DevKit V1 operando bajo el middleware `micro-ROS`. Esta capa asume de forma determinista:
- Bucles de control del mecanismo de locomoción VGSTR (Variable Geometry Single-Tracked Robot): 6 motores en total (2 de tracción + 4 de pivote de geometría, 1+2 por lado) sobre drivers MOSFET BTS7960 de alta corriente (43A), con límite de carrera físico independiente en cada actuador de pivote.
- Lectura periódica de buses I2C (sensor ambiental BME280) y entradas analógicas (sensor UV GUVA-S12SD y electrodo de pH).
- Control de los actuadores del mecanismo de siembra y lectura del fin de carrera mecánico.

### B. Capa de Coordinación de Misión, Localización y Red (Linux Embebido)
Implementada sobre un computador monoplaca Raspberry Pi corriendo Ubuntu Linux y el framework **ROS 2**. Aloja:
- El agente micro-ROS (`micro_ros_agent`) comunicándose vía UART serie con el ESP32.
- Un nodo de fusión de localización (`localization_fusion_node`) que combina un receptor GPS-RTK (con estación base de corrección propia en pista, baseline corto) junto con IMU y odometría de encoders mediante un filtro EKF/UKF, sin depender de LiDAR.
- Nodo gestor de misión basado en máquina de estados finitos (FSM) que ejecuta la navegación de forma autónoma de principio a fin; el operador humano solo emite el comando de inicio de misión y controla la parada de emergencia.
- Nodo puente de telemetría (`telemetry_bridge`) que serializa los datos en JSON y publica a través de WiFi mediante un cliente MQTT con cifrado simétrico hacia la estación base.
- Nodo de parada de emergencia pasiva (*Watchdog*) con desconexión automática si el retardo de comunicación supera los 2.0 segundos, o si se pierde el "fix" de posicionamiento GPS-RTK más allá de una ventana de tolerancia definida.

---

## III. Mecanismo de Siembra de Precisión por Barrena Sinfín

Aunque los esquemas basados en brazos robóticos articulados de múltiples grados de libertad introducen holguras cinemáticas, mayor consumo energético y perturbaciones dinámicas sobre el chasis, el equipo adoptó por decisión directa (RD-019) un **manipulador articulado de 4 GDL** con la barrena como efector final, en vez del actuador vertical fijo de la línea base original (RD-004):

### A. Cinemática de Penetración
Se utiliza una barrena helicoidal cilíndrica de paso corto ($\varnothing 28\text{ mm}$, longitud activa $50\text{ mm}$) acoplada a un motorreductor DC de alto torque ($8\text{ kg}\cdot\text{cm}$), montada como efector final de un manipulador de 4 GDL (transmisión por poleas, muñeca con diferencial de engranajes cónicos — RD-019) que posiciona la barrena sobre el punto de siembra antes de la extracción.

### B. Garantía Mecánica de la Cota de 3 cm (RD-019, revierte RD-004: reubicada del eje Z fijo al efector final del manipulador de 4 GDL)
La exactitud de la profundidad de 30 mm exigida por la rúbrica se asegura mediante una doble barrera, ahora integrada en el efector final del manipulador en vez de en una corredera vertical fija:
1. **Tope mecánico rígido colineal:** Un collarín de aluminio en el efector final hace tope físico contra el punto de contacto con el suelo, impidiendo cualquier sobre-penetración.
2. **Sensor de final de carrera:** Un microswitch conmutable al contactar el tope detiene el avance del manipulador e inicia el ciclo de dosificación.

**Nota de transparencia (RD-019/RD-020):** este mecanismo reemplaza el tornillo sinfín vertical fijo de la línea base original, por mandato directo del equipo. El análisis técnico propio del equipo (`diseno_mecanismo_siembra.md`) había cuantificado el mecanismo fijo como más rápido (8-15 s/ciclo vs 45-90 s/ciclo estimado para un brazo articulado) y de repetibilidad mecánica garantizada; el manipulador reintroduce ese trade-off de tiempo y depende de precisión cinemática en vez de un tope lineal directo. El presupuesto de masa, consumo y tiempo de ciclo del manipulador aún está pendiente de validación en banco (RA-09).

### C. Tolva Dosificadora de Semillas
Para evitar atascos provocados por la morfología asimétrica del grano de maíz, se implementó un disco horizontal rotativo de 3 alvéolos indexados a $120^\circ$ gobernado por un micro-servomotor con piñonería metálica (MG90S). Cada rotación posiciona un grano sobre el ducto de descarga concéntrico a la cavidad abierta por el sinfín.

---

## IV. Suite Agro-Ambiental y Telemetría IoT

### A. Sensores Integrados
- **BME280:** Adquiere temperatura superficial ($[-40, +85]^\circ\text{C}$), humedad relativa ($[0, 100]\%$) y presión barométrica con precisión de $\pm 1\text{ hPa}$.
- **GUVA-S12SD:** Sensado espectral de radiación ultravioleta ($240 - 370\text{ nm}$).
- **Sonda Analógica de pH:** Electrodo de inmersión para caracterización química preliminar del sustrato.

### B. Enlace MQTT y Datos Abiertos
Los paquetes se transmiten a 1 Hz hacia un broker Mosquitto en la estación base (10 m de alcance en línea de vista). Cada paquete incluye firma criptográfica básica de integridad (MSPI) y se almacena en esquemas normalizados JSON aptos para su carga en portales gubernamentales de datos abiertos (`datos.gov.co`).

---

## V. Plan de Ensayos y Resultados Preliminares

La validación se divide en tres hitos:
1. **Banco de Pruebas (TRL 3 - Enero 2027):** Ensayos de perforación y dosificación repetitiva en sustrato compactado de arena y tierra arcillosa en laboratorio. Verificación de caída de voltaje $\Delta V < 0.2\text{ V}$ en la Raspberry Pi.
2. **Integración en Chasis (TRL 4 - Marzo 2027):** Ensayos de tracción en pendiente y demostración continua en video de 2 minutos.
3. **Validación de Campo (TRL 5 - Abril 2027):** Simulación completa en la pista de $1\text{ m} \times 6\text{ m}$ cronometrando tiempo de ciclo total $<10\text{ min}$.

---

## VI. Conclusiones y Trabajo Futuro

El diseño del **ROVER YODA 6379** demuestra la viabilidad de implementar robótica móvil avanzada para agricultura de precisión y exploración en terrenos irregulares a partir de una arquitectura distribuida (ROS 2 / micro-ROS), navegación autónoma por GPS-RTK y componentes comerciales de fácil sustitución en Colombia. Los próximos pasos contemplan el ensamble estructural del VGSTR definitivo, la validación de banco del mecanismo de geometría variable y la calibración experimental del disco dosificador de maíz.

**Nota de transparencia metodológica:** la locomoción por oruga de geometría variable (VGSTR) fue adoptada por decisión directa del equipo, con el objetivo explícito de diferenciarse de soluciones de locomoción convencionales (ruedas) que otros equipos de la convocatoria podrían presentar por igual. El análisis morfológico cuantitativo interno del equipo seguía favoreciendo una rueda compliant de material flexible; la variante de oruga introduce actuadores adicionales (motores de pivote de geometría) cuyo riesgo mecánico se mitiga mediante límites de carrera físicos redundantes y validación obligatoria de banco antes de la integración final. El diseño parte de un anteproyecto previo concreto de uno de los integrantes del equipo (curso Diseño Mecatrónico 1, UAO), con CAD, prototipo físico parcial y componentes verificados, adaptado al envolvente de competencia de 60x60x60 cm.

---

## Referencias
[1] IEEE AESS Colombia, "Bases Generales del Reto de Innovación ROVER 2027," Universidad Distrital Francisco José de Caldas, Bogotá, 2026.  
[2] Open Source Robotics Foundation (OSRF), "ROS 2 Documentation and Best Practices," 2024. [Online]. Disponible: https://docs.ros.org  
[3] micro-ROS Consortium, "micro-ROS for Microcontrollers: Bridging Real-Time Embedded Systems and Robotics Middleware," 2023.  
[4] MinTIC Colombia, "Manual de Gobierno Digital: Lineamientos para Apertura y Reutilización de Datos Públicos," Ministerio de Tecnologías de la Información y las Comunicaciones, Bogotá, 2022.  
