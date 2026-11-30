<!-- Template: bom_preliminar.md -->
<!-- Generado por robotic-rup — Elaboration (Gate G1) -->

# Bill of Materials (BOM) Preliminar: ROVER YODA 6379
**Estrategia:** Componentes Locales (Mercado Colombiano / Bogotá), Bajo Costo y Alta Disponibilidad  
**Fecha:** 2026-11-30  
**Versión:** 1.0.0 (Borrador de Elaboration)  
**Autor:** robotic-rup / Lucky + Sebastián  

---

## 1. Criterios de Selección de Hardware

Siguiendo la rúbrica de interventoría del Reto de Innovación ROVER 2027:
1. **Disponibilidad Local Inmediata:** Ningún componente crítico debe depender de importaciones lentas (AliExpress/Mouser) que pongan en riesgo los hitos de enero o abril. Todo debe poder adquirirse en tiendas de electrónica locales (Carrera 9 en Bogotá, Sigma Electrónica, Dynamis, MercadoLibre Colombia) o fabricarse en el semillero (impresión 3D PETG/PLA y corte láser).
2. **Modularidad y Desacoplamiento:** Control de tiempo real en microcontrolador (ESP32) y misión/telemetría en Linux embebido (Raspberry Pi).
3. **Cruce contra inventario T4OS:** Se clasifica cada ítem para validar si ya existe en el laboratorio antes de presupuestar compra.

---

## 2. Desglose de Componentes

### 2.1 Cómputo, Comunicaciones y Lógica
| Ítem | Componente | Especificaciones Técnicas | Fuente Local Recomendada | Estado Inventario | Costo Est. (COP) |
|---|---|---|---|---|---|
| C-01 | **Raspberry Pi 4B (4GB) o RPi 5** | SoC Quad-Core, WiFi dual band, 4GB RAM, ejecuta Ubuntu + ROS 2 | Sigma / MercadoLibre / Semillero | Validar en T4OS | $360.000 - $480.000 |
| C-02 | **MicroSD 64GB Clase 10 A2** | Kingston Canvas / SanDisk Extreme (alta durabilidad I/O) | Almacén de cadena local | Disponible | $45.000 |
| C-03 | **ESP32 DevKit V1 (30 pines)** | Dual Core Xtensa 240MHz, soporte oficial micro-ROS, I2C/UART/ADC | Cra 9 / Sigma / MercadoLibre | Validar en T4OS | $28.000 |
| C-04 | **Cámara Web USB HD / Pi Cam V2** | Resolución 720p/1080p a 30fps para visión y monitoreo en pista | Almacén local / Semillero | Validar en T4OS | $65.000 |

---

### 2.2 Locomoción, Chasis y Potencia de Tracción
| Ítem | Componente                                               | Especificaciones Técnicas                                                         | Fuente Local Recomendada       | Estado Inventario  | Costo Est. (COP)    |
| ---- | -------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------------------------ | ------------------ | ------------------- |
| M-01 | **4x Motores DC con reductora metálica y Encoders**      | 12V DC, 150-200 RPM, torque 7-10 kg.cm (tipo JGB37-520 o similar)                 | Sigma / Dynamis / MercadoLibre | Por cotizar        | $180.000 (juego x4) |
| M-02 | **4x Ruedas todo-terreno de goma (diámetro 100-130 mm)** | Acople hexagonal de 4 mm / 12 mm, dibujo profundo para arena y piedra             | Tiendas robótica local         | Por cotizar        | $90.000 (juego x4)  |
| M-03 | **2x Drivers de motor puente H BTS7960 (43A)**           | Doble puente MOSFET de alta corriente, disipador integrado                        | Cra 9 / Sigma / MercadoLibre   | Validar en T4OS    | $60.000 (x2)        |
| M-04 | **Estructura de Chasis (Perfilería 2020 + Placas)**      | Perfil de aluminio estructural V-Slot 2020 + escuadras + placas acrílico/aluminio | Distribuidores CNC Bogotá      | Por diseñar/cortar | $140.000            |

---

### 2.3 Mecanismo de Siembra de Precisión (Sinfín + Tolva)
| Ítem | Componente | Especificaciones Técnicas | Fuente Local Recomendada | Estado Inventario | Costo Est. (COP) |
|---|---|---|---|---|---|
| S-01 | **Barrena helicoidal / Tornillo sinfín (Broca de tierra 25-30 mm)** | Broca salomónica de acero o barrena helicoidal en espiral impresa en PETG reforzado | Ferretería / Taller 3D | En fabricación local | $35.000 |
| S-02 | **Motorreductor de barrena (Eje vertical)** | 12V DC, torque alto (relación 1:100 o motor paso a paso con reducción) | Cra 9 / Tiendas CNC | Validar en T4OS | $45.000 |
| S-03 | **Mecanismo lineal Z (Descenso 3 cm)** | Guía lineal con husillo T8 o mecanismo de cremallera con motor N20 | Tiendas CNC / 3D Bogotá | Por ensamblar | $55.000 |
| S-04 | **Sensor de fin de carrera mecánico (Endstop)** | Microswitch con palanca y rodillo para tope a 30 mm exactos | Cra 9 / Sigma | Validar en T4OS | $6.000 |
| S-05 | **Micro-servomotor de tolva (MG90S)** | Piñonería metálica, rotación para indexación de 3 semillas de maíz | Sigma / MercadoLibre | Validar en T4OS | $18.000 |
| S-06 | **Tolva dosificadora de semillas** | Diseño impreso en 3D con conducto vertical concéntrico al orificio | Fabricación propia 3D | Semillero | $10.000 (filamento) |

---

### 2.4 Suite de Sensores Agro-Ambientales
| Ítem | Componente | Especificaciones Técnicas | Fuente Local Recomendada | Estado Inventario | Costo Est. (COP) |
|---|---|---|---|---|---|
| A-01 | **Sensor BME280 (I2C/SPI)** | Presión atmosférica, temperatura y humedad relativa (alta precisión) | Sigma / Dynamis | Validar en T4OS | $28.000 |
| A-02 | **Sensor de Radiación UV (GUVA-S12SD)** | Fotodiodo UV con amplificador operacional, salida analógica para índice UV | Sigma / MercadoLibre | Validar en T4OS | $24.000 |
| A-03 | **Módulo Sonda de pH de Suelo** | Electrodo de pH analógico (E-201-C) con tarjeta de acondicionamiento | Tiendas científicas / MercadoLibre | Por cotizar | $95.000 |
| A-04 | **Micrófono USB omnidireccional** | Monitoreo acústico en tiempo real (exigido por convocatoria) | Tienda de cómputo local | Disponible | $25.000 |

---

### 2.5 Sistema Eléctrico, Protección y Potencia
| Ítem | Componente | Especificaciones Técnicas | Fuente Local Recomendada | Estado Inventario | Costo Est. (COP) |
|---|---|---|---|---|---|
| P-01 | **Batería LiPo 3S (11.1V, 3000-4200 mAh, 25C)** | O pack de 3S2P Li-Ion (6x 18650 con BMS de 20A) | Tiendas RC / Baterías Bogotá | Validar en T4OS | $150.000 |
| P-02 | **Regulador DC-DC Buck 12V -> 5.1V (5A)** | Conector USB-C con filtro de rizado dedicado para Raspberry Pi | Sigma / MercadoLibre | Por adquirir | $28.000 |
| P-03 | **Regulador DC-DC Buck 12V -> 5V/6V (3A)** | Alimentación aislada para ESP32, sensores y servomotor | Sigma / MercadoLibre | Validar en T4OS | $15.000 |
| P-04 | **Pulsador de Parada de Emergencia (E-STOP hongo rojo)** | Desconexión física total de potencia de motores | Cra 9 / Tiendas industriales | Por adquirir | $20.000 |
| P-05 | **Portafusible automotriz + Fusible 15A** | Protección contra sobrecorriente de banco de baterías | Ferretería local | Por adquirir | $8.000 |

---

## 3. Resumen Consolidado de Costos Estimados

| Subsistema | Rango Estimado (COP) | Rango Estimado (USD) |
|---|---|---|
| Cómputo y Lógica | $498.000 - $618.000 | $125 - $155 USD |
| Locomoción y Chasis | $470.000 | $118 USD |
| Mecanismo de Siembra Sinfín | $169.000 | $42 USD |
| Suite Agro-Ambiental | $172.000 | $43 USD |
| Sistema Eléctrico y Potencia | $221.000 | $55 USD |
| **Total Estimado Proyecto Completo** | **$1.530.000 - $1.650.000 COP** | **~$385 - $415 USD** |

*Nota:* Dado que Sebastián y el semillero ya cuentan con componentes en inventario (sensores, placas, perfilería, tornillería), el gasto real de compras nuevas será sustancialmente inferior tras la auditoría de stock.
