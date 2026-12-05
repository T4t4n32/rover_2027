<!-- Template: cdr_presentacion.md -->
<!-- Generado por robotic-rup — Entregable Teórico Oficial (30 de enero de 2027) -->

# Estructura del CDR (Critical Design Review): ROVER YODA 6379

**Convocatoria:** Reto de Innovación ROVER 2027 (IEEE AESS / Universidad Distrital Francisco José de Caldas)  
**Requisito de Entrega:** Presentación ejecutiva de 6 a 8 diapositivas (Fecha límite: 30 de enero de 2027)  
**Formato Recomendado:** Diapositivas 16:9 en PDF o PowerPoint técnico  

---

## Diapositiva 1: Portada y Contexto Institucional
- **Título:** ROVER YODA 6379: Sistema Robótico Terrestre de Sensado Agro-Ambiental y Siembra de Precisión
- **Placa Oficial:** `YODA 6379`
- **Equipo de Desarrollo:** Sebastián, Juan Diego, Juan José, Juan Sebastián
- **Filiación:** Facultad de Ingeniería, Universidad Distrital Francisco José de Caldas
- **Certamen:** Reto de Innovación ROVER 2027 — IEEE Aerospace and Electronic Systems Society (AESS) Colombia

---

## Diapositiva 2: Planteamiento del Problema y Objetivos de Misión
- **Desafío Oficial:** Navegación en terreno simulado marciano/agrícola ($1\text{ m} \times 6\text{ m}$) en $<10\text{ minutos}$.
- **Misión Crítica 1:** Monitoreo y calibración de microclima edáfico (temperatura, humedad, presión barométrica, radiación UV y pH).
- **Misión Crítica 2:** Perforación y siembra de precisión de 3 semillas de maíz a una cota estricta de $3.0\text{ cm}$.
- **Misión Crítica 3:** Telemetría continua a 10 metros mediante MQTT estructurado (JSON) bajo lineamientos de Datos Abiertos.

---

## Diapositiva 3: Arquitectura IoT de 3 Capas y Software
- **Diagrama de Bloques General:**
  - *Capa 1 (Tiempo Real):* ESP32 con micro-ROS $\leftrightarrow$ PWM tracción, sensores I2C/ADC y actuador sinfín.
  - *Capa 2 (Linux Embebido):* Raspberry Pi monoplaca $\leftrightarrow$ ROS 2, agente micro-ROS, FSM de misión, cámara HD y cliente MQTT.
  - *Capa 3 (Estación Base):* Dashboard web en tiempo real + Broker MQTT Mosquitto + almacenamiento JSON compatible con `datos.gov.co`.
- **Ventaja Competitiva:** Modularidad y desacoplamiento; tolerancia a fallos y teleoperación asistida con joystick/web.

---

## Diapositiva 4: Estructura Mecánica y Locomoción Todo-Terreno
- **Cotas Dimensionales:** Chasis en perfilería de aluminio estructural V-Slot 2020 ($55 \times 50 \times 45\text{ cm}$, dentro del margen de $60 \times 60 \times 60\text{ cm} \pm 25\%$).
- **Tracción:** 4 motorreductores DC metálicos de 12V con encoders ópticos/magnéticos de cuadratura (150 RPM, torque $8\text{ kg}\cdot\text{cm}$).
- **Ruedas:** Goma de alto agarre ($\varnothing 110\text{ mm}$) con dibujo profundo para tracción en arena, piedra suelta y suelo arcilloso.
- **Despeje del Suelo:** $70\text{ mm}$ de altura libre para superar obstáculos sin empanzamiento.

---

## Diapositiva 5: Mecanismo de Siembra de Precisión (Barrena Vertical)
- **Justificación:** Se descarta el brazo articulado por ineficiencia en grados de libertad y riesgo de desestabilización del centro de masa.
- **Barrena Sinfín:** Broca espiral helicoidal ($\varnothing 28\text{ mm}$) accionada por motorreductor DC de alto torque.
- **Garantía Inquebrantable de 3 cm:**
  - *Tope físico rígido:* Collarín mecánico en la corredera Z que frena el descenso a exactamente 30 mm.
  - *Endstop eléctrico:* Microswitch que corta el avance y dispara la secuencia de dispensado.
- **Tolva Dosificadora:** Rueda horizontal indexada a $120^\circ$ con micro-servo MG90S para liberación unitaria de 3 granos de maíz.

---

## Diapositiva 6: Suite Sensorial y Ciberseguridad de Telemetría (MSPI)
- **Instrumentación Integrada:**
  - Sensor barométrico BME280 (Temp, Humedad, Presión) en bus I2C calibrado.
  - Sensor de Radiación UV GUVA-S12SD con lectura analógica filtrada.
  - Sonda analógica con electrodo de pH para caracterización del sustrato.
- **Ciberseguridad y Enlace:**
  - Enlace WiFi 2.4/5 GHz hacia Estación Base a 10 metros.
  - Cifrado simétrico liviano en payload JSON conforme a lineamientos de Gobierno Digital (MSPI).
  - Watchdog de seguridad: Parada automática de motores si la pérdida de señal supera $2.0\text{ s}$.

---

## Diapositiva 7: Sistema de Energía y Aislamiento de Señal
- **Fuente de Alimentación:** Pack de baterías LiPo 3S 11.1V / 12.6V (4000 mAh, 25C).
- **Aislamiento Galvánico:**
  - Convertidor Buck independiente $12\text{V} \rightarrow 5.15\text{V}$ (5A) exclusivo para la Raspberry Pi.
  - Convertidor Buck separado para ESP32, sensores y servomotor.
  - Drivers BTS7960 optoacoplados con tierra en estrella (Star Ground) para eliminar caídas de tensión por inductancia de motores (*brownout immunity*).
- **Protección Física:** Botón de desconexión de emergencia tipo hongo (E-STOP) + fusible automotriz de 15A.

---

## Diapositiva 8: Presupuesto Local (BOM), Cronograma y Madurez TRL
- **Presupuesto Consolidado:** Estimado total de $1.530.000 a $1.650.000 COP (~$385 - $415 USD), optimizable mediante aprovechamiento de componentes ya existentes en el laboratorio.
- **Economía Local:** 100% de componentes adquiribles en tiendas de Bogotá (Cra 9 / Sigma / Dynamis) sin dependencia de envíos internacionales.
- **Cronograma RUP:**
  - *30 de enero de 2027:* Entrega formal CDR + Paper IEEE + BOM (TRL 3).
  - *20 de marzo de 2027:* Ensamble e integración física con video demostrativo de 2 min (TRL 4).
  - *23 de abril de 2027:* Sustentación presencial y prueba de campo oficial en Aduanilla de Paiba (TRL 5).
