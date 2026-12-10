<!-- Template: topologia_electrica_potencia.md -->
<!-- Generado por robotic-rup — Elaboration (Gate G1) -->

# Topología Eléctrica, Distribución de Potencia y Aislamiento de Señal

**Rover:** YODA 6379  
**Requisitos Críticos:** Cero reinicios de Raspberry Pi/ESP32 por picos de inductancia de motores; protección contra sobrecorriente; telemetría de batería continua.  
**Fecha:** 2026-11-30  
**Versión:** 1.2.0  

---

## 1. Esquema de Distribución de Potencia (Power Tree)

```
       [Batería LiPo 3S 11.1V / 12.6V (4000 mAh)]
                           |
                     [Fusible 15A]
                           |
                 [Interruptor Maestro]
                    |             |
        (Ramal Lógica)           (Ramal Potencia)
                    |             |
                    |       [Pulsador E-STOP Hongo]
                    |             |
                    |             +-----> [Drivers BTS7960 x6] ----> [2x Motores Tracción VGSTR + 4x Motores Pivote Geometría VGSTR (RA-08)]
                    |             |
                    |             +-----> [4x Driver Manipulador] ----> [4x Motor Manipulador 4 GDL + Barrena] (RD-019, revierte RD-004)
                    |
      +-------------+-------------+
      |                           |
[Buck DC-DC 12V->5.1V 5A]   [Buck DC-DC 12V->5.0V 3A]
      |                           |
[Filtro LC / USB-C]               +-----> [ESP32 DevKit V1]
      |                           |
[Raspberry Pi 4B/5]               +-----> [Sensor BME280 (I2C)]
      |                           |
[Cámara HD / USB Audio]           +-----> [Sensor UV + pH]
      |                           |
[Receptor GPS-RTK (RD-012/RD-013)]|
                                  +-----> [Servo MG90S Tolva Maíz]
```

**Nota (RD-014/RA-08):** el ramal de potencia alimenta 6 motores en total para locomoción (antes 4 genéricos) — 2 de tracción + 4 de pivote de geometría del VGSTR — por lo que el presupuesto de corriente pico del ramal de potencia debe recalcularse con el consumo real de los 4 actuadores de pivote adicionales en cuanto se cotice el modelo concreto (`bom_preliminar.md` M-02, hueco de contexto). El receptor GPS-RTK se alimenta desde el ramal lógico (Buck DC-DC 12V->5.0V 3A, junto al ESP32), no desde el ramal de potencia de motores, para evitar que el ruido inductivo de los 6 motores degrade su "fix" (RD-012/RD-013).

---

## 2. Prevención de Fallas Críticas (Brownouts y Ruido Inductivo)

En robots móviles que operan en arena o terreno irregular, los picos de arranque y bloqueo de los motores DC pueden generar caídas bruscas de tensión ($\Delta V > 3\text{ V}$) y picos inductivos inversos de alta frecuencia. Si la computadora de abordo comparte la misma línea de alimentación sin desacoplo, se producen reinicios espontáneos del sistema operativo (*brownout resets*), corrompiendo la tarjeta microSD y abortando la misión.

### 2.1 Medidas de Aislamiento Implementadas
1. **Doble Ramal Regulador Independiente:**
   - La Raspberry Pi dispone de su propio convertidor Buck sincrónico ajustado a $5.15\text{ V}$ con capacidad de pico de $5\text{ A}$.
   - La lógica del ESP32, sensores y servomotores se alimentan desde un segundo regulador Buck independiente.
2. **Topología de Tierra en Estrella (Star Ground):**
   - El punto de unión entre la tierra de potencia ($GND_{PWR}$) y la tierra lógica ($GND_{LOG}$) se realiza exclusivamente en el borne negativo de la batería.
   - Queda prohibido conectar la tierra de los puentes H en serie a través de la protoboard o placa de sensores.
3. **Optoaislamiento en Drivers de Potencia:**
   - Los módulos BTS7960 cuentan con optoacopladores integrados en las líneas de control PWM y habilitación, separando galvánicamente las señales digitales del ESP32 de la conmutación de los MOSFETs de 12V.
4. **Filtrado Capacitivo Local:**
   - Condensador electrolítico de $1000\,\mu\text{F} / 25\text{V}$ colocado directamente en los bornes de entrada de cada driver BTS7960 para absorber picos de corriente transitorios.

---

## 3. Telemetría de Batería y Monitoreo de Estado

Para la visualización en el Dashboard y la alerta preventiva de descarga, el ESP32 monitorea la tensión del bus principal mediante un divisor resistivo conectado a un pin analógico ADC:

```
V_BAT (11.1V - 12.6V)
       |
     [R1 = 30 kΩ, 1%]
       |
       +-----> Pin ADC ESP32 (GPIO 34) ---> [Lectura V_ADC: 0 - 3.15V]
       |
     [R2 = 10 kΩ, 1%]
       |
      GND
```

### Cálculo de Conversión en Firmware:
$$V_{BAT} = V_{ADC} \times \left(\frac{R_1 + R_2}{R_2}\right) = V_{ADC} \times 4.0$$

- **Umbral de Alerta Amarilla:** $10.5\text{ V}$ ($3.5\text{ V}$ por celda) $\rightarrow$ Advertencia en telemetría MQTT.
- **Umbral de Alerta Roja / Corte:** $9.9\text{ V}$ ($3.3\text{ V}$ por celda) $\rightarrow$ Parada segura de tracción para evitar daños irreversibles a la batería LiPo.

---

**Histórico de cambios:**
| Fecha | Versión | Cambio | Autor |
|---|---|---|---|
| 2026-11-30 | 1.0.0 | Creación inicial del esquema de potencia (4 motores de tracción genéricos) | robotic-rup + Sebastián |
| 2026-12-10 | 1.1.0 | Actualizado el power tree a 6 motores VGSTR (2 tracción + 4 pivote de geometría, RD-014/RA-08); receptor GPS-RTK añadido al ramal lógico (no al de potencia, para proteger el "fix" de ruido inductivo — RD-012/RD-013); nota de recálculo de corriente pico pendiente de cotización real | robotic-rup + Sebastián |
| 2026-12-10 | 1.2.0 | Reemplazados "Driver Barrena/Motor Barrena Sinfín" y "Driver Eje Z/Motor Descenso Z" (obsoletos, RD-004) por "4x Driver Manipulador / 4x Motor Manipulador 4 GDL + Barrena" (RD-019, revierte RD-004) | robotic-rup + Sebastián |
