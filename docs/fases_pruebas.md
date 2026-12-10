<!-- Template: fases_pruebas.md -->
<!-- Generado por robotics-sdd — Plan de Pruebas y Validación -->

# Plan de Pruebas y Verificación: ROVER YODA 6379

**Versión:** 1.1.0  
**Fecha:** 2026-12-10 (actualizado de 2026-11-29)  
**Objetivo:** Establecer los protocolos de ensayo cuantitativos alineados con los 100 puntos de la rúbrica oficial de interventoría.

---

## Matriz de Pruebas de Aceptación

| ID        | Área / Requisito                                     | Procedimiento de Ensayo                                                                                                                               | Criterio de Éxito                                                                                                                                           | Fase RUP                                 |
| --------- | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| **TP-01** | **Dimensiones y Masa**                               | Medición con cinta métrica y pesaje del rover completo (VGSTR + GPS-RTK) con batería instalada                                                        | Dimensiones dentro de $60 \times 60 \times 60\text{ cm} \pm 25\%$; peso compatible con los 6 motores de tracción/pivote (RA-08)                             | Elaboration / Construction               |
| **TP-02** | **Profundidad de Siembra**                           | 10 ensayos de perforación con tornillo sinfín en mezcla de arena, tierra y piedra fina                                                                | Profundidad del orificio = $30\text{ mm} \pm 2\text{ mm}$; depósito de exactamente 3 semillas                                                               | Elaboration (banco) y Transition (campo) |
| **TP-03** | **Calibración Ambiental**                            | Comparación de lecturas de BME280, sensor UV y sonda de pH contra estación de referencia                                                              | Desviación inferior al $5\%$ en temperatura, humedad y presión; respuesta monotónica en UV y pH                                                             | Elaboration                              |
| **TP-04** | **Tracción y Tiempo**                                | Cronometraje de recorrido autónomo (navegación GPS-RTK sin teleoperación continua, RD-012/RD-013) en pista simulada de $1\text{ m} \times 6\text{ m}$ | Recorrido completado en $<10\text{ minutos}$ sin atascos mecánicos ni fallo del mecanismo de geometría variable (VGSTR) en pendiente irregular              | Transition                               |
| **TP-05** | **Telemetría y Enlace**                              | Transmisión continua MQTT a $1\text{ Hz}$ hacia Estación Base ubicada a 10 metros lineales                                                            | Pérdida de paquetes $<1\%$; visualización en tiempo real en Dashboard; payload JSON válido                                                                  | Construction                             |
| **TP-06** | **Seguridad Watchdog (E-STOP + pérdida de fix RTK)** | Interrupción forzada del enlace WiFi/broker, y por separado interrupción forzada del "fix" GPS-RTK, durante avance del rover                          | Detención completa de motores en $t \le 2.0\text{ s}$ tras pérdida de enlace; detención/parada segura tras pérdida de "fix" conforme al umbral de RNF-SW-09 | Construction                             |
| **TP-07** | **Aislamiento Eléctrico**                            | Monitoreo de carril de 5V de Raspberry Pi con osciloscopio durante arranque de los 6 motores VGSTR y de la barrena                                    | Rizado y caídas de voltaje $\Delta V < 0.2\text{ V}$; cero reinicios no controlados de la Pi                                                                | Construction                             |

---

## Registro de Resultados y Criterios de Aprobación
Cada prueba debe ejecutarse con una hoja de ensayo firmada por el responsable del área y documentarse en `docs/registro_decisiones.md` en caso de fallos o lecciones aprendidas.

---

**Histórico de cambios:**
| Fecha | Versión | Cambio | Autor |
|---|---|---|---|
| 2026-11-29 | 1.0.0 | Creación inicial del plan de pruebas (placa JJSS 7369, locomoción por ruedas genérica) | robotic-rup + Sebastián |
| 2026-12-10 | 1.1.0 | Corregida placa obsoleta (JJSS 7369 → YODA 6379, ver RD-007); TP-01/TP-04/TP-07 actualizados a VGSTR (6 motores); TP-04 corregido de "autónomo/asistido" a "autónomo" puro (RD-012/RD-013); TP-06 ampliado con pérdida de "fix" GPS-RTK como condición de seguridad independiente del watchdog de enlace | robotic-rup + Sebastián |
