<!-- Template: fases_pruebas.md -->
<!-- Generado por robotics-sdd — Plan de Pruebas y Validación -->

# Plan de Pruebas y Verificación: ROVER JJSS 7369

**Versión:** 1.0.0  
**Fecha:** 2026-11-29  
**Objetivo:** Establecer los protocolos de ensayo cuantitativos alineados con los 100 puntos de la rúbrica oficial de interventoría.

---

## Matriz de Pruebas de Aceptación

| ID | Área / Requisito | Procedimiento de Ensayo | Criterio de Éxito | Fase RUP |
|---|---|---|---|---|
| **TP-01** | **Dimensiones y Masa** | Medición con cinta métrica y pesaje del rover completo con batería instalada | Dimensiones dentro de $60 \times 60 \times 60\text{ cm} \pm 25\%$; peso compatible con tracción | Elaboration / Construction |
| **TP-02** | **Profundidad de Siembra** | 10 ensayos de perforación con tornillo sinfín en mezcla de arena, tierra y piedra fina | Profundidad del orificio = $30\text{ mm} \pm 2\text{ mm}$; depósito de exactamente 3 semillas | Elaboration (banco) y Transition (campo) |
| **TP-03** | **Calibración Ambiental** | Comparación de lecturas de BME280, sensor UV y sonda de pH contra estación de referencia | Desviación inferior al $5\%$ en temperatura, humedad y presión; respuesta monotónica en UV y pH | Elaboration |
| **TP-04** | **Tracción y Tiempo** | Cronometraje de recorrido autónomo/asistido en pista simulada de $1\text{ m} \times 6\text{ m}$ | Recorrido completado en $<10\text{ minutos}$ sin atascos mecánicos en pendiente irregular | Transition |
| **TP-05** | **Telemetría y Enlace** | Transmisión continua MQTT a $1\text{ Hz}$ hacia Estación Base ubicada a 10 metros lineales | Pérdida de paquetes $<1\%$; visualización en tiempo real en Dashboard; payload JSON válido | Construction |
| **TP-06** | **Seguridad Watchdog (E-STOP)** | Interrupción forzada del enlace WiFi / broker durante avance del rover | Detención completa de motores en un tiempo $t \le 2.0\text{ segundos}$ tras la pérdida de señal | Construction |
| **TP-07** | **Aislamiento Eléctrico** | Monitoreo de carril de 5V de Raspberry Pi con osciloscopio durante arranque de motores y barrena | Rizado y caídas de voltaje $\Delta V < 0.2\text{ V}$; cero reinicios no controlados de la Pi | Construction |

---

## Registro de Resultados y Criterios de Aprobación
Cada prueba debe ejecutarse con una hoja de ensayo firmada por el responsable del área y documentarse en `docs/registro_decisiones.md` en caso de fallos o lecciones aprendidas.
