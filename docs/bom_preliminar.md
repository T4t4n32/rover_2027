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

### 2.2 Locomoción, Chasis y Potencia de Tracción — VGSTR (Variable Geometry Single-Tracked Robot, RD-014; hardware real en inventario, RD-016/RD-017)
| Ítem | Componente                                               | Especificaciones Técnicas                                                         | Fuente Local Recomendada       | Estado Inventario  | Costo Est. (COP)    |
| ---- | -------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------------------------ | ------------------ | ------------------- |
| M-01 | **2x Motorreductor de tracción (1 por lado)** — Pololu 37D 150:1 12V con encoder (ítem #2828). Specs oficiales verificadas (datasheet Rev 1.2, RD-017): sin carga 67 rpm/0.12A; máx. eficiencia 44% a 65 kg·mm (58 rpm, 0.72A, 3.8W); bloqueo extrapolado ≈4.8A/≈49 kg·cm. **Corrección RD-018: solo 3/6 motores en inventario**, no 6/6 | 12V DC, reducción 150:1, encoder de cuadratura 64 CPR integrado | 3 EN INVENTARIO + 3 PENDIENTES DE COMPRA | **3/6 EN INVENTARIO (RD-018)** | $90.000 (3 faltantes) |
| M-02 | **4x Motorreductor de pivote de geometría (2 por lado)** — mismo modelo Pololu 37D 150:1 que M-01 (incluido en el conteo 3/6 de M-01) | Actuador de par medio-alto con control de posición, acoplado al bastidor articulado; rango validado en CAD del anteproyecto (RD-018: validación geométrica, no ensayo motorizado filmado): **70° por soporte sin colisión** (3 modos discretos: 50° externo, recto, 20° interno) | 3 EN INVENTARIO + 3 PENDIENTES DE COMPRA | **Incluido en los 3/6 de M-01 (RD-018)** | Incluido en costo de M-01 |
| M-03 | **Orugas/bandas de tracción + rodachines (1 lazo por lado)** | Banda de oruga de goma/PETG reforzado impresa o ensamblada localmente, con rueda dentada motriz y tensores — el anteproyecto confirma que la tensión de cadena se conserva por geometría en todo el rango de 70° sin resortes tensores | Taller 3D / Ferretería | En fabricación local | $120.000 (juego x2) |
| M-04 | **Drivers de motor puente H BTS7960 (43A), mapeo 1:1 driver-motor (RD-017)** | Doble puente MOSFET de alta corriente, disipador integrado. **3/6 EN INVENTARIO**; **faltan 3 por comprar junto con los 3 motores faltantes de M-01/M-02 (RD-018 — misma orden de compra combinada)** — hasta que lleguen, solo 3 de los 6 motores pueden operar simultáneos con control independiente | Cra 9 / Sigma / MercadoLibre | **3 EN INVENTARIO + 3 PENDIENTES DE COMPRA** | $90.000 (3 faltantes) |
| M-05 | **4x Microswitch de límite de carrera (pivote de geometría, RA-08)** | Un límite de carrera físico independiente por cada actuador de pivote, para evitar sobre-recorrido mecánico | Cra 9 / Sigma | Por adquirir | $24.000 (x4) |
| M-06 | **Estructura de Chasis (Perfilería 2020 + Placas + bastidor articulado)** | Perfil de aluminio estructural V-Slot 2020 + escuadras + placas acrílico/aluminio + bastidor articulado del VGSTR (adaptar cotas del CAD del anteproyecto a 60x60x60 cm ±25%, no copiar literalmente — el CAD de referencia apunta a masa ≤30 kg y ancho ≥35 cm para un robot de campo agrícola, escala distinta a la nuestra) | Distribuidores CNC Bogotá      | Por diseñar/cortar (adaptar CAD de `hardware/Informacion_anteproyecto/`) | $180.000            |
| M-07 | **Sensor de corriente ACS712-20A — YA ADQUIRIDO (RD-017)** | 100 mV/A; usado en el anteproyecto para medir corriente de los motores de geometría/tracción | En inventario | EN INVENTARIO | $0 adicional (ya adquirido) |

**Nota de riesgo (RD-014/RD-016/RD-017/RD-018):** el VGSTR reemplaza la línea base de ruedas de goma (antes M-01/M-02 de esta sección) por decisión directa del equipo, no por resultado de la matriz comparativa de `analisis_morfologico_locomocion.md` (que seguía prefiriendo la rueda compliant TPU). A diferencia de lo registrado inicialmente en RD-013/RD-014, **sí existe un diseño de referencia concreto**: el anteproyecto de Juan José (`hardware/Informacion_anteproyecto/`, curso Diseño Mecatrónico 1 UAO) con CAD, validación geométrica de 70° sin colisión (verificada visualmente por el orquestador, RD-018) y componentes verificados. **Inventario real confirmado por RD-018: solo 3/6 motores y 3/6 drivers en mano** — faltan 3 de cada uno (una sola orden de compra combinada). Diferencias que NO se adoptan de la referencia del anteproyecto: LiDAR (no se monta, RD-013), brazo SCARA de siembra (usamos tornillo sinfín, RD-004), controlador Arduino Mega (nuestra arquitectura exige ESP32/micro-ROS), y batería 5x26650 Li-ion (nuestra línea base sigue siendo LiPo 3S, P-01 — pendiente decisión formal). El riesgo de tracción en suelo suelto (arena) sigue sin validar — ni el anteproyecto de referencia lo hizo.

---

### 2.3 Navegación Autónoma — GPS-RTK (RD-012/RD-013, sin LiDAR)
| Ítem | Componente | Especificaciones Técnicas | Fuente Local Recomendada | Estado Inventario | Costo Est. (COP) |
|---|---|---|---|---|---|
| N-01 | **Receptor GPS-RTK (modo rover, a bordo)** | Debe soportar "fix" RTK y entregar estado (`fixed`/`float`/`none`) por interfaz estándar | Por definir — hueco de contexto, modelo aún no seleccionado | Por cotizar | Por cotizar |
| N-02 | **Estación base RTK (fija en pista)** | Unidad fija con enlace de corrección radio/WiFi local, baseline <50 m, sin NTRIP ni datos celulares | Por definir — hueco de contexto | Por cotizar | Por cotizar |
| N-03 | **IMU MPU6050 — YA ADQUIRIDO (RD-017)** | 6 DOF (acelerómetro + giroscopio, sin magnetómetro); fusión con GPS-RTK y odometría en `localization_fusion_node`; única fuente de respaldo ante pérdida de fix (no hay LiDAR — RD-013) | En inventario | EN INVENTARIO | $0 adicional (ya adquirido) |

**Nota:** N-01/N-02 son huecos de contexto explícitos — no se inventa un modelo ni un costo concreto; deben cotizarse antes de cerrar el presupuesto total de Elaboration. **No se incluye ningún ítem de LiDAR en este BOM (RD-013)** — pese a que el anteproyecto de referencia (RD-016) sí usaba LiDAR para evasión de obstáculos, esa subfunción no aplica a nuestra pista fija de competencia.

---

### 2.3 Mecanismo de Siembra — Manipulador de 4 GDL + Barrena (RD-019, revierte RD-004)
| Ítem | Componente | Especificaciones Técnicas | Fuente Local Recomendada | Estado Inventario | Costo Est. (COP) |
|---|---|---|---|---|---|
| S-01 | **Barrena helicoidal / Tornillo sinfín (Broca de tierra 25-30 mm)** | Broca salomónica de acero o barrena helicoidal en espiral impresa en PETG reforzado, acoplada en ángulo al extremo del manipulador (`hardware/brazo/tornillo_Barrena.jpeg`) | Ferretería / Taller 3D | En fabricación local | $35.000 |
| S-02 | **4x Motor/servo del manipulador (transmisión por poleas, muñeca con engranajes cónicos)** | **Hueco de contexto — modelo y torque aún no especificados por el equipo (RD-019 Acción Requerida 2); no se infiere un modelo genérico** | Por definir | Por cotizar | Por cotizar |
| S-03 | **Poleas y correas de transmisión (por articulación)** | Relación de transmisión por definir junto con el modelo de motor (S-02) | Por definir | Por diseñar | Por cotizar |
| S-04 | **Par de engranajes cónicos (diferencial de muñeca)** | Visible en `hardware/brazo/Transmicion.jpeg` — modelo/módulo de diente aún sin especificar | Por definir | Por diseñar/cotizar | Por cotizar |
| S-05 | **Sensor de fin de carrera / profundidad en la barrena (RA-06)** | Debe reubicarse en el efector final (antes montado en la guía lineal fija, ya obsoleta) para seguir garantizando los 30 mm ±2 mm exactos independientemente de la pose del brazo | Cra 9 / Sigma | Validar en T4OS | $6.000 |
| S-06 | **Micro-servomotor de tolva (MG90S)** | Piñonería metálica, rotación para indexación de 3 semillas de maíz — función de "sembrar" se mantiene, integrada al efector final | Sigma / MercadoLibre | Validar en T4OS | $18.000 |
| S-07 | **Tolva dosificadora de semillas** | Diseño impreso en 3D con conducto vertical concéntrico al orificio, adaptado para montarse en el efector final móvil | Fabricación propia 3D | Semillero | $10.000 (filamento) |

**Nota de riesgo (RD-019):** Se eliminan de esta sección el motorreductor de eje vertical fijo y el mecanismo lineal Z con husillo/cremallera de la línea base anterior (RD-004) — el manipulador de 4 GDL los reemplaza. Los 4 motores del manipulador (S-02), su transmisión por poleas (S-03) y el diferencial de muñeca por engranajes cónicos (S-04) son **huecos de contexto explícitos**: no existe modelo, torque ni costo real todavía — el equipo debe especificarlos (RD-019 Acción Requerida 2) antes de cerrar el presupuesto de esta sección. El riesgo de consumo/vuelco que esto reintroduce está documentado en RA-09 y RD-019, no resuelto.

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
| Locomoción VGSTR y Chasis (RD-014) | $734.000 (parcial — M-02/M-05 aún sin cotización real) | $184 USD (parcial) |
| Navegación GPS-RTK (RD-012/RD-013) | Por cotizar — hueco de contexto (N-01/N-02 sin modelo seleccionado) | Por cotizar |
| Mecanismo de Siembra: Manipulador 4 GDL + Barrena (RD-019, parcial — S-02/S-03/S-04 sin cotizar) | $69.000 (parcial) | $17 USD (parcial) |
| Suite Agro-Ambiental | $172.000 | $43 USD |
| Sistema Eléctrico y Potencia | $221.000 | $55 USD |
| **Total Estimado Proyecto Completo (parcial, pendiente GPS-RTK)** | **$1.794.000+ COP** | **~$450+ USD** |

*Nota:* Dado que Sebastián y el semillero ya cuentan con componentes en inventario (sensores, placas, perfilería, tornillería), el gasto real de compras nuevas será sustancialmente inferior tras la auditoría de stock. El total es parcial porque N-01/N-02 (GPS-RTK), el modelo concreto de M-02/M-05 (actuadores de pivote VGSTR, parcialmente cerrado por RD-017/RD-018 — 3/6 motores y 3/6 drivers aún pendientes de compra) y S-02/S-03/S-04 (motores/transmisión del manipulador de 4 GDL, RD-019) siguen siendo huecos de contexto sin cotización real.
