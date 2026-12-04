<!-- Template: reglas_arquitectura.md -->
<!-- Generado por robotics-sdd — Reglas permanentes del proyecto -->

# Reglas de Arquitectura Inquebrantables: ROVER YODA 6379

**Versión:** 1.0.0  
**Fecha de emisión:** 2026-11-29  
**Ámbito:** Obligatorio para todos los integrantes del equipo (Sebastián, Juan Diego, Juan José, Juan Sebastián) y agentes IA.

---

## 1. Reglas de Entorno y Software

- **RA-01: Aislamiento estricto de Python (Regla Dura de Cátedra)**  
  Toda dependencia Python debe residir exclusivamente en el entorno virtual local `.venv` generado con:  
  `python3 -m venv --system-site-packages .venv`.  
  **PROHIBIDO** ejecutar `pip install` en el Python raíz del sistema operativo. Se debe verificar la activación (`source .venv/bin/activate`) antes de compilar con `colcon build` o ejecutar cualquier script.

- **RA-02: Definición formal de mensajes e interfaces**  
  Toda comunicación entre el cómputo de alto nivel y el microcontrolador debe emplear tipos de mensaje estándar de ROS 2 (`geometry_msgs`, `sensor_msgs`, `std_msgs`) o un paquete de interfaces propio (`rover_interfaces`) gestionado por `micro-ROS`. Queda prohibido el uso de tramas seriales de texto plano no tipadas (e.g. `println("X,Y,Z")`).

- **RA-03: Single Source of Truth Documental**  
  El código nunca debe preceder a la arquitectura. Cualquier modificación en las cotas mecánicas, la asignación de pines del ESP32, los tópicos ROS2 o el esquema de telemetría MQTT debe documentarse primero en `docs/` y registrarse en `registro_decisiones.md`.

---

## 2. Reglas de Hardware y Electrónica

- **RA-04: Aislamiento galvánico de alimentación**  
  La Raspberry Pi y la lógica del ESP32 deben estar alimentadas por un circuito regulador DC-DC (Buck) independiente con filtrado inductivo/capacitivo. La etapa de potencia de motores (puentes H, motores de tracción y motor de barrena) debe operar en ramal separado para prevenir caídas de tensión (brownouts) que reinicien el SoC durante picos de corriente en terreno pesado.

- **RA-05: Parada de seguridad pasiva (Watchdog E-STOP)**  
  Todo nodo de control de tracción debe incorporar un temporizador de vigilancia (Watchdog) con timeout máximo de 2.0 segundos. Si la Estación Base o el enlace inalámbrico no renuevan el comando de control dentro de esa ventana temporal, la señal de salida a los motores debe forzarse a cero inmediatamente.

---

## 3. Reglas Mecánicas y de Siembra

- **RA-06: Redundancia en límite de profundidad de siembra (3 cm)**  
  La profundidad de 3 cm de la barrena sinfín no debe depender exclusivamente de temporización por software. Debe existir una doble restricción:
  1. **Tope mecánico rígido** en la corredera vertical del sinfín que impida físicamente penetrar más de 30 mm.
  2. **Sensor de fin de carrera o encoder lineal** que detecte el contacto con el sustrato y el descenso efectivo a cota.

- **RA-07: Respeto estricto del cubo de 60x60x60 cm (±25%)**  
  Ningún elemento desplegable o componente estático del rover en reposo o tránsito puede exceder los límites dimensionales de la rúbrica oficial de la interventoría.
