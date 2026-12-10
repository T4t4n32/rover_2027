<!-- Template: documentacion_arquitectura.md -->
<!-- Generado por robotics-sdd — Fase 2 (Elaboration RUP, Gate G1) -->

# Documentación de Arquitectura de Sistema: ROVER YODA 6379

**Fecha:** 2026-11-29  
**Versión:** 1.0.0 (Línea Base de Elaboration)  
**Autor:** robotic-rup / Lucky (Arquitecto de Sistemas) + Equipo YODA 6379  
**Estado:** Propuesta de Arquitectura para Gate G1  

---

## 1. Visión General de la Arquitectura

El sistema se basa en una **arquitectura IoT de tres capas** integrada con el framework robótico **ROS2 Humble**, combinando cómputo distribuido entre un cerebro de alto nivel (Raspberry Pi), una capa de tiempo real embebida (ESP32 con micro-ROS) y una Estación Base de control y telemetría.

```
+-----------------------------------------------------------------------------------+
|                        CAPA 3: APLICACIÓN (Estación Base a 10m)                   |
|  - Dashboard Web (Datos Abiertos / JSON)                                         |
|  - Broker MQTT (Eclipse Mosquitto) con Cifrado Simétrico MSPI                    |
|  - Teleoperación / Botón de Parada de Emergencia (E-STOP)                         |
|  - Estación Base RTK (corrección GPS, baseline corto <50 m, radio/WiFi local)    |
+------------------------------------------^----------------------------------------+
                                           | WiFi 2.4/5 GHz (MQTT / CoAP) + Radio RTK
+------------------------------------------v----------------------------------------+
|                   CAPA 2: RED Y CÓMPUTO SUPERIOR (Raspberry Pi 4/5)               |
|   Sistema Operativo: Ubuntu 22.04 LTS | Middleware: ROS 2 Humble                  |
|                                                                                   |
|   [Telemetry Bridge] <-> [Misión/FSM] <-> [localization_fusion_node] <-> [Cámara] |
|          ^                     ^                  ^         ^                     |
|          | (Topics ROS2)       |            GPS-RTK Rx   IMU+Odom                |
|   [micro-ROS Agent] <----------+                                                  |
+----------^--------------------------------------------------------+---------------+
           | UART / Serial (115200 / 921600 baud)                   | USB
+----------v--------------------------------------------------------v---------------+
|              CAPA 1: PERCEPCIÓN Y TIEMPO REAL (ESP32 Micro-ROS Client)             |
|                                                                                   |
|  - Tracción: VGSTR (oruga de geometría variable) — 2 motores de tracción + 4      |
|    motores de pivote de geometría (1 tracción + 2 pivote por lado), con           |
|    encoders de cuadratura y límite de carrera físico en cada pivote (RA-08)       |
|  - Siembra: Manipulador 4 GDL + Barrena como efector final (extracción+siembra+tape)|
|  - Suite Ambiental: BME280 (Temp, Hum, Presión), Sensor UV, Sensor de pH          |
|  - Fin de carrera / Sensor de profundidad a 3 cm exactos                          |
+-----------------------------------------------------------------------------------+
```

---

## 2. Componentes de Hardware y Distribución de Cómputo

### 2.1 Cómputo de Alto Nivel: Raspberry Pi 4B (4GB/8GB) o Raspberry Pi 5
- **Función:** Coordinador de misión, nodo de telemetría MQTT, procesamiento de video HD, servidor micro-ROS agent.
- **Alimentación:** Convertidor DC-DC Buck regulado a 5.1V / 3.5A aislado de la etapa de potencia de motores.
- **Comunicaciones:**
  - WiFi para enlace a Estación Base (distancia nominal: 10 metros en línea de vista).
  - Serial UART hacia ESP32.
  - Cámara USB / CSI para video en cabina.

### 2.2 Controlador de Tiempo Real y Actuación: ESP32 NodeMCU-32S
- **Función:** Ejecución de bucles de control PID de motores, decodificación de pulsos de encoders, lectura periódica de buses I2C y entradas analógicas, control de estado del mecanismo de siembra y del mecanismo de geometría variable de la oruga.
- **Middleware:** `micro-ROS` para comunicación nativa con ROS 2 Humble sin intermediarios seriales customizados frágiles.
- **Periféricos:**
  - Tracción VGSTR (Variable Geometry Single-Tracked Robot, RD-014): **6 motores en total** — 1 motor de tracción + 2 motores de pivote de geometría por lado (2 tracción + 4 pivote), cada uno con su propio driver de potencia (e.g. BTS7960) y encoder de cuadratura. Cada actuador de pivote lleva límite de carrera físico independiente (RA-08) para evitar sobre-recorrido mecánico.
  - Driver de control para los 4 motores del manipulador (transmisión por poleas + diferencial de muñeca por engranajes cónicos, RD-019) + Servo SG90/MG995 para la compuerta de semillas.
  - Bus I2C para sensor agro-ambiental BME280.
  - Entradas ADC para sonda de pH y sensor de radiación UV.

### 2.3 Navegación Autónoma: Receptor GPS-RTK (RD-012/RD-013)
- **Función:** Sensor primario de posición absoluta para la navegación autónoma de principio a fin. No hay LiDAR en el rover bajo ninguna circunstancia (RD-013).
- **Componentes:** Receptor GPS-RTK en modo "rover" a bordo + estación base RTK fija en la pista (baseline corto <50 m, corrección por radio/WiFi local, sin NTRIP ni datos celulares).
- **Fusión de pose:** `localization_fusion_node` (Capa 2, Raspberry Pi) combina GPS-RTK + IMU + odometría de encoders mediante EKF/UKF. Declara el estado de "fix" (`fixed`/`float`/`none`) en tiempo real; ante pérdida de "fix" prolongada, prioriza la parada segura (no hay LiDAR de respaldo de deriva).

### 2.4 Mecanismo de Siembra — Manipulador de 4 GDL + Barrena (RD-019, revierte RD-004)
- **Principio físico (línea base original, RD-004, revertida):** Barrena helicoidal guiada verticalmente sobre el eje Z con tope mecánico y sensor de fin de carrera calibrado a **3 cm** — mecanismo lineal fijo, sin grados de libertad adicionales.
- **Principio físico vigente (RD-019):** Manipulador articulado de **4 GDL** (transmisión por poleas en sus 4 motores, muñeca con diferencial de engranajes cónicos) que porta la barrena como efector final. El sensor de fin de carrera/profundidad (antes en la guía lineal fija) debe reubicarse en el propio efector final para seguir garantizando los 30 mm ±2 mm independientemente de la pose del brazo (RA-09).
- **Secuencia de operación (ampliada: extraer + sembrar + tapar, RD-019):**
  1. El rover se detiene en la estación de siembra designada (`cmd_vel = 0`).
  2. El manipulador posiciona la barrena sobre el punto de siembra.
  3. La barrena perfora y **extrae una porción de suelo** hasta el sensor de profundidad de 3 cm.
  4. La tolva rotativa/servo dosificador libera 1 semilla de maíz por ciclo (3 repeticiones consecutivas o simultáneas según tolva) — **sembrar**.
  5. El manipulador reposiciona la barrena/efector para **tapar** el hoyo con el suelo extraído.
  6. El manipulador se retrae a posición de reposo.
  7. Se emite evento de confirmación de siembra vía telemetría a la Estación Base.

**Riesgo abierto (RD-019/RA-09):** el presupuesto de masa, centro de masa y consumo de los 4 motores del manipulador aún no se ha calculado — ver Acción Requerida de RD-019.

---

## 3. Arquitectura de Software y Nodos ROS2

### 3.1 Grafo de Nodos Principales
1. **`micro_ros_agent`:** Puente serial-DDS entre el microcontrolador ESP32 y el grafo ROS 2.
2. **`localization_fusion_node`:** Fusiona GPS-RTK + IMU + odometría de encoders (EKF/UKF, sin LiDAR — RD-013) y publica la pose estimada junto con el estado de "fix" RTK.
3. **`telemetry_bridge_node`:**
   - Suscribe a `/environment_data`, `/rover_status`, `/seeding_status`.
   - Serializa a JSON bajo estándar de la convocatoria.
   - Aplica cifrado simétrico ligero (AES-128 / MSPI) y publica en el broker MQTT de la Estación Base (`topic: rover/jjss7369/telemetry`).
4. **`mission_controller_node`:** Máquina de estados finitos (FSM) que orquesta las fases de la prueba, navegando de forma autónoma con la pose de `localization_fusion_node`:
   - `ESTADO_INICIO` -> `ESTADO_NAVEGACION` -> `ESTADO_SENSADO` -> `ESTADO_SIEMBRA` -> `ESTADO_FIN`.
5. **`safety_watchdog_node`:** Monitoreo de heartbeat de enlace inalámbrico **y** del estado de "fix" RTK. En caso de pérdida de señal >2 segundos o pérdida de "fix" prolongada, frena el rover (`E-STOP activo`).

### 3.2 Tópicos e Interfaces de Mensajes (Topics ROS2)
| Tópico | Tipo de Mensaje | Frecuencia | Descripción |
|---|---|---|---|
| `/cmd_vel` | `geometry_msgs/msg/Twist` | 10 Hz | Comandos de velocidad lineal y angular |
| `/gps/fix` | `sensor_msgs/msg/NavSatFix` | ≥ 5 Hz | Lectura cruda del receptor GPS-RTK (rover), incluye estado de fix |
| `/odom/filtered` | `nav_msgs/msg/Odometry` | 20 Hz | Pose fusionada de `localization_fusion_node` (GPS-RTK + IMU + odometría) |
| `/track/geometry_status` | `std_msgs/msg/String` | 2 Hz | Estado de los 4 actuadores de pivote de geometría del VGSTR (posición, límite de carrera) |
| `/env/sensors` | `rover_interfaces/msg/AgroSensors` | 1 Hz | Lecturas calibradas: temp, hum, pres, UV, pH |
| `/seeding/command` | `std_msgs/msg/String` | On-demand | Disparo de secuencia de siembra (`START`, `ABORT`) |
| `/seeding/status` | `std_msgs/msg/String` | 2 Hz | Estado del mecanismo (`IDLE`, `DRILLING`, `DROPPING`, `DONE`) |

---

## 4. Telemetría IoT y Formato de Datos Abiertos

### Estructura de Payload JSON (Broker MQTT)
```json
{
  "placa": "YODA 6379",
  "timestamp": 1795874400,
  "telemetria": {
    "bateria_volt": 11.8,
    "temperatura_cpu": 48.2,
    "modo": "SEMI_AUTONOMO"
  },
  "sensores_ambientales": {
    "temperatura_aire_c": 19.4,
    "humedad_relativa_pct": 68.1,
    "presion_hpa": 745.2,
    "radiacion_uv_index": 3.2,
    "ph_suelo": 6.8
  },
  "mision_siembra": {
    "semillas_sembradas": 3,
    "profundidad_cm": 3.0,
    "estado": "COMPLETADA"
  },
  "seguridad_hash": "a4f89b3c10e6d2..."
}
```

---

## 5. Decisiones de Diseño y Trade-offs
- **micro-ROS vs Serial Manual:** Se adopta micro-ROS por garantizar tipos de datos fuertemente tipados, serialización CDR eficiente y trazabilidad ROS2 nativa, reduciendo errores de parseo por strings seriales.
- **Tornillo Sinfín vs Brazo (RD-004, revertido por RD-019):** RD-004 eliminó 3 servomotores de alto consumo para reducir el riesgo de vuelco por centro de masa alto, asegurando los 3 cm exactos mediante tope lineal directo. **RD-019 revierte esta decisión por mandato del equipo/Ferney**: el manipulador adoptado tiene 4 motores — una unidad más que los 3 que se habían eliminado — reintroduciendo el mismo riesgo cuantitativo que RD-004 buscaba evitar, sin que se haya recalculado todavía (RA-09, presupuesto de masa/consumo/estabilidad pendiente).
- **VGSTR vs Ruedas (RD-014, corregido por RD-016/RD-017/RD-018):** El equipo adoptó por mandato directo una oruga de geometría variable (6 motores: 2 tracción + 4 pivote) en vez de la línea base de ruedas de goma. Esta decisión **no está respaldada por la matriz comparativa de `analisis_morfologico_locomocion.md`**, que seguía calificando como óptima la rueda compliant TPU (4.69/5.0) y penalizaba con la nota más baja (2.53/5.0) exactamente este perfil de 4 actuadores adicionales. Existe un anteproyecto de referencia concreto (Juan José, UAO, `hardware/Informacion_anteproyecto/`) con CAD y validación geométrica de 70° sin colisión (revisión visual de imágenes confirmada por el orquestador, RD-018 — es una validación de diseño en CAD, no un ensayo motorizado filmado). **Inventario real confirmado: solo 3/6 motores y 3/6 drivers BTS7960 en mano** (RD-018 corrige la cifra de 6/6 motores que se había registrado en RD-017) — falta una compra combinada de 3 motores + 3 drivers. Hasta completarla, no puede probarse el VGSTR completo en banco. Se documenta como riesgo mecánico aceptado explícitamente, mitigado por RA-08 y por la validación geométrica parcial heredada del anteproyecto (que sigue sin probar tracción en suelo suelto).
- **GPS-RTK vs Odometría/IMU pura (RD-012):** Se adopta GPS-RTK con estación base propia para obtener precisión de posición absoluta (necesaria para georreferenciar lecturas ambientales y repetir trayectorias), en vez de depender solo de odometría/IMU. Sin LiDAR de respaldo (RD-013), la ventana de tolerancia a pérdida de "fix" es más estricta (ver `requisitos_no_funcionales.md` RNF-SW-09).
