<!-- Generado por robotics-sdd — Extensión RUP (Elaboration, Gate G1) -->

# Ruta de Acción y Cuadro de Precedencia para Cumplimiento de Requisitos Funcionales: ROVER YODA 6379

**Fecha de creación:** 2026-12-10
**Versión:** 1.9.0
**Autor:** robotic-rup (orquestador RUP/robotics-sdd) + Equipo YODA 6379
**Estado:** PROPUESTA para aprobación del equipo (Gate G1)
**Trazabilidad:** REQ-01 a REQ-010 (`rover_2027.json`), `fases_desarrollo.md` (fases/gates/fechas), `registro_decisiones.md` (RD-001 a RD-019), `requisitos_no_funcionales.md` v2.4.0.

---

## 1. Estado actual de cobertura por requisito (punto de partida real, no estimado)

Tomado directamente de `rover_2027.json` (`coverage`: usecase/design/code/test). Esto es el inventario real de dónde está cada requisito hoy, no una proyección.

| REQ | Nombre | Prioridad | Caso de uso | Diseño | Código | Prueba | Bloqueo documental activo |
|---|---|---|---|---|---|---|---|
| REQ-01 | Locomoción todo-terreno VGSTR | **Alta** | ✅ | ✅ | ❌ | ❌ | Ninguno — **RD-014 CERRADO** (VGSTR confirmado; riesgo mecánico aceptado, mitigado por RA-08) |
| REQ-03 | Extracción+siembra+tape (manipulador 4 GDL + barrena) | **Alta** | ✅ | ❌ | ❌ | ✅ | **RD-019 ABIERTO parcialmente** (manipulador adoptado por mandato, pero diseño CAD/modelo de motores aún sin especificar — el diseño anterior del sinfín fijo quedó obsoleto) |
| REQ-05 | Secuencia de siembra automática | **Alta** | ✅ | ❌ | ✅ | ❌ | Ninguno directo; depende de REQ-03/REQ-06 |
| REQ-06 | Navegación autónoma por GPS-RTK | **Alta** | ✅ | ❌ | ✅ | ✅ | Ninguno — **RD-012/RD-013 ya propagados** a `documentacion_arquitectura.md`/`bom_preliminar.md` (hueco de contexto remanente: modelo concreto de receptor, no arquitectura) |
| REQ-02 | Cumplimiento de tiempo de misión (<10 min) | Media | ✅ | ❌ | ✅ | ❌ | Es un RF de sistema integrado (ver §3) |
| REQ-04 | Georreferenciación de lecturas ambientales | Media | ✅ | ❌ | ✅ | ✅ | Depende de REQ-06 |
| REQ-07 | Sensado agro-ambiental multiparamétrico | Media | ✅ | ❌ | ❌ | ✅ | Ninguno |
| REQ-09 | Enlace de telemetría bidireccional | Media | ✅ | ❌ | ✅ | ❌ | Ninguno |
| REQ-010 | Gestión y publicación de datos en estación base | Media | ✅ | ❌ | ✅ | ❌ | Depende de REQ-09/REQ-04 |
| REQ-08 | Percepción audiovisual a bordo | Baja | ✅ | ❌ | ✅ | ❌ | Ninguno |

**Lectura crítica (actualizada 2026-12-10):** RD-008 y la deuda documental de RD-012/RD-013 ya se cerraron (RD-014, RD-012/RD-013 propagados). El riesgo que queda abierto no es documental sino **mecánico**: el VGSTR fue adoptado por mandato del equipo con el mismo perfil de actuadores (4 motores de pivote nuevos) que la matriz comparativa de `analisis_morfologico_locomocion.md` ya calificó como el de mayor riesgo (2.53/5.0). La mitigación mínima exigida (RA-08: límite de carrera físico en cada pivote + validación de banco TP-01 antes de integración final) es ahora la condición real que gobierna si Oleada 2 puede avanzar sin retrabajo.

---

## 2. Cuadro de Precedencia (dependencias técnicas entre requisitos)

| REQ | Depende de (predecesores) | Habilita (sucesores) | Tipo de dependencia |
|---|---|---|---|
| **REQ-01** Locomoción VGSTR | — (requisito base; RD-014 cerrado) | REQ-06, REQ-02, REQ-05 (indirecto vía REQ-06) | Física: sin chasis+tracción VGSTR funcional no hay plataforma para navegar ni para sostener el mecanismo de siembra sin volcar |
| **REQ-03** Extracción+siembra+tape (manipulador 4 GDL) | — (subsistema independiente, desarrollable en banco, pero diseño/hardware aún abiertos por RD-019) | REQ-05 | Mecánica: el manipulador+barrena es el actuador que REQ-05 orquesta |
| **REQ-07** Sensado agro-ambiental | — (subsistema independiente, calibración en banco) | REQ-04 | Datos: REQ-04 georreferencia las lecturas que produce REQ-07 |
| **REQ-08** Percepción audiovisual | — (subsistema independiente) | — (no bloquea a ningún otro REQ) | Ninguna — puede desarrollarse en cualquier momento sin afectar la ruta crítica |
| **REQ-09** Enlace de telemetría | — (subsistema independiente, banco con broker MQTT) | REQ-010 | Comunicación: REQ-010 necesita el enlace ya operativo para recibir datos |
| **REQ-06** Navegación autónoma GPS-RTK | **REQ-01** (chasis/tracción VGSTR funcional) + hardware GPS-RTK concreto cotizado (N-01/N-02 de `bom_preliminar.md`, hueco de contexto remanente, no de arquitectura) | REQ-05, REQ-04, REQ-02 | Control: no se puede navegar autónomamente sin plataforma móvil ni sensor de posición definido |
| **REQ-05** Secuencia de siembra automática | **REQ-03** (mecanismo de excavación) + **REQ-06** (el rover debe llegar y detenerse en el punto de siembra) | REQ-02 (indirecto, vía tiempo total) | Orquestación: la FSM de misión dispara REQ-05 cuando REQ-06 confirma llegada al punto |
| **REQ-04** Georreferenciación ambiental | **REQ-06** (pose) + **REQ-07** (lecturas) | REQ-010 | Datos: cada lectura de REQ-07 se etiqueta con la pose de REQ-06 |
| **REQ-010** Gestión y publicación de datos | **REQ-09** (enlace) + **REQ-04** (datos ya georreferenciados) | — | Datos: la estación base no tiene nada que publicar sin REQ-09 y REQ-04 |
| **REQ-02** Cumplimiento de tiempo de misión (<10 min) | **REQ-01 + REQ-06 + REQ-05** integrados y funcionando juntos | — (es la validación de sistema, no habilita nada más) | Emergente: no es un subsistema que se construya aparte, es el resultado medido de integrar los tres anteriores |

### Diagrama de precedencia (capas de ejecución)

```
Capa 0 (bloqueos documentales — YA CERRADOS al 2026-12-10)
    RD-014 (VGSTR, cierra RD-008/RD-008 bis — CERRADO, riesgo mecánico mitigado por RA-08)      RD-012/RD-013 (GPS-RTK sin LiDAR — YA PROPAGADO)
         |                                         |
         v                                         v
Capa 1 (subsistemas independientes, en paralelo — banco de pruebas)
    REQ-01 (locomoción VGSTR)   REQ-03 (extracción+siembra+tape, manipulador 4 GDL)   REQ-07 (sensado)   REQ-08 (A/V)   REQ-09 (telemetría)
         |                     |                     |
         v                     |                     |
Capa 2 (integración de navegación)                    |
    REQ-06 (navegación GPS-RTK) <---------------------+ (requiere REQ-01 listo)
         |           |
         v           v
Capa 3 (orquestación de misión)
    REQ-05 (siembra automática) <--- REQ-03         REQ-04 (georreferenciación) <--- REQ-07, REQ-06
         |                                               |
         v                                               v
Capa 4 (publicación y validación de sistema)
    REQ-010 (dashboard/datos abiertos) <--- REQ-09, REQ-04      REQ-02 (<10 min) <--- REQ-01+REQ-06+REQ-05
```

---

## 3. Ruta de Acción Secuenciada (oleadas), alineada a `fases_desarrollo.md`

### Oleada 0 — Bloqueos documentales (CERRADOS al 2026-12-10)
1. ~~Cerrar RD-008~~ — **CERRADO por RD-014**: VGSTR confirmado como línea base de locomoción por mandato del equipo. Riesgo mecánico (4 actuadores de pivote nuevos, mismo perfil que la alternativa ya descartada en la matriz) documentado y mitigado mínimamente por RA-08.
2. ~~Cerrar deuda documental RD-012/RD-013~~ — **CERRADO**: GPS-RTK (sin LiDAR) ya propagado a `documentacion_arquitectura.md`, `contexto_funcional.md` (F-07) y `bom_preliminar.md`. Hueco de contexto remanente: cotización real del receptor GPS-RTK concreto (no bloquea el inicio de diseño/banco).
3. Mantener seguimiento de RD-009 (fechas/pista) y RD-011 (logística) — no bloquean código, pero sí el cronograma oficial.

### Oleada 1 — Subsistemas independientes en banco (Elaboration/Construction, en paralelo)
Ningún REQ de esta oleada depende de otro; pueden repartirse entre los 4 integrantes simultáneamente.
- **REQ-03** (Alta): completar diseño/código del manipulador de 4 GDL + barrena (RD-019) — hoy no tiene ni diseño CAD a escala real ni código (`coverage.design = false, code = false`); es el requisito "Alta" más atrasado tras la reversión de RD-004.
- **REQ-07** (Media): completar diseño y código de calibración de sensores (`coverage.design = false, code = false` — es el más atrasado del subsistema de sensado).
- **REQ-08** (Baja): mantener/estabilizar código existente de cámara+micrófono.
- **REQ-09** (Media): completar diseño del enlace MQTT/cifrado (`coverage.design = false`).

### 3.1 Detalle de Capa 1 — Actividades, Entregables y Plazos por Requisito

Capa 1 agrupa los requisitos que **no dependen de ningún otro** para empezar a avanzar (REQ-03, REQ-07, REQ-08, REQ-09) más la parte de **REQ-01 que SÍ puede avanzar en banco/diseño sin esperar la fabricación final** (la fabricación e integración física de REQ-01 queda en Oleada 2, condicionada al cierre de RD-008 — ver nota de alcance en REQ-01 abajo). Todos los plazos están fijados dentro de la ventana de Elaboration vigente (`fases_desarrollo.md`), con margen antes del Gate G1 (30-ene-2027) para dejar tiempo a la redacción de CDR/Paper/BOM.

#### REQ-01 — Locomoción todo-terreno VGSTR (alcance de Capa 1: diseño/banco del mecanismo ya decidido, SIN fabricación final)

| #    | Actividad                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Entregable                                                                                                                          | Plazo          |
| ---- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | -------------- |
| NO)1 | Confirmar con Juan José qué piezas del CAD/ficha técnica del anteproyecto (`hardware/Informacion_anteproyecto/`, RD-016) se reutilizan y cuáles se rediseñan; formalizar ficha técnica final de los 6 motores (2 tracción + 4 pivote)<br><br>Sebastian:<br>No hace falta preguntar con juan, juan esta en el proyecto y en manufactura entonces no tenemos que preguntales nada, estamos con el y con el vamos a usar de inspiracion y hacer todo, me parece innecesario                                                                                                                                   | Ficha técnica de actuadores en `hardware/` + confirmación escrita de Juan José sobre qué partes del anteproyecto se adaptan         | **2026-12-18** |
| 2    | Adaptar el CAD del anteproyecto (bastidor articulado + lazo de oruga por lado, rango de referencia 70°/3 modos: 50° externo, recto, 20° interno) al envolvente de 60x60x60 cm (±25%) — no diseño desde cero<br><br>Sebastian:<br>Tomar y adaptar CAD y las diferentes versiones que se tienen para el rover.                                                                                                                                                                                                                                                                                               | Archivos de solidworks y  un ensamble  preliminar del rover con las medidas solicitadas                                             | **2027-01-05** |
| 3    | Ordenar de inmediato los 3 motores Pololu y los 3 drivers BTS7960 faltantes (3/6 de cada uno ya en inventario, mapeo 1:1 driver-motor confirmado — RD-017/RD-018, misma orden de compra combinada); el IMU MPU6050 y el ACS712 ya no requieren cotización, están en inventario con specs verificadas.<br><br>Sebastian: <br>Esta parte considero que no va aqui pero seria bueno hacer este tipo de actividades en grupo porque hablamos de gastos para el proyecto que van por todos. Mejor, podemos hacer una cotizacion o una busqueda dentro del semillero para ver que falta y toca comprar realmente | Orden de compra combinada (3 motores + 3 drivers) enviada + `bom_preliminar.md` actualizado reflejando inventario real 3/6          | **2027-01-10** |
| 4    | Ensayo de banco del mecanismo de geometría variable (RA-08) sobre sustrato simulado (caja con arena/piedra/tierra) — no solo tracción longitudinal, también el cambio de geometría. **Limitado a 3 motores simultáneos hasta completar la compra combinada de 3 motores + 3 drivers (RD-017/RD-018)**; documentar esa limitación en la hoja de ensayo, no presentarlo como validación del VGSTR completo<br><br>Sebastian:<br>Primero hay que hacer un banco de prueba: DIseñarlo, armarlo y montar el mecanismo                                                                                           | Hoja de ensayo preliminar TP-01 con registro fotográfico/video, medición de par efectivo y verificación de los 4 límites de carrera | **2027-01-20** |
| 5    | Cálculo de presupuesto de masa del chasis y verificación contra la capacidad de los 6 motores elegidos<br><br>Sebastian:<br>Esta parte de presupuestar o hacer una lista de los elementos que me cumplan con lo que necesito es mas como de grupo porque debemos evaluar y analizar que se debe comprar y si eso que se piensa comprar, cumple con los esfuerzos o con lo que se hara con esos elementos.                                                                                                                                                                                                  | Memoria de cálculo de masa/torque en `docs/`                                                                                        | **2027-01-20** |
Presupuesto considera cualquier tipo de actividad en conjunto porque son decisiones que definen lo que se gastara y justifican porque la eleccion de determinado componente. Por eso debe ser en grupo para que todos sepan el como y el porque de X componente
#### REQ-03 — Extracción + siembra + tape mediante manipulador de 4 GDL + barrena (RD-019, revierte RD-004; falta código y hardware del manipulador)

| #   | Actividad                                                                                                                                                                                                                                                                                          | Entregable                                                                                            | Plazo          |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | -------------- |
| 1   | Especificar el modelo/torque de los 4 motores del manipulador y su transmisión por poleas + diferencial de muñeca (RD-019 Acción Requerida 2 — hueco de contexto, no inventar modelo)                                                                                                              | Ficha técnica de actuadores del manipulador en `bom_preliminar.md` (S-02/S-03/S-04 cerrados)          | **2026-12-18** |
| 2   | Diseñar/adaptar en CAD las piezas nuevas del manipulador escaladas al rover real (el brazo de referencia en `hardware/brazo/` es >1 m, no utilizable literalmente) — entregable "Diseño CAD MANIPULADOR" ya programado en `rover_2027.json`                                                        | Archivos CAD del manipulador escalado + reporte dimensional                                           | **2027-01-05** |
| 3   | Implementar el driver de control de los 4 motores del manipulador + de la barrena en ESP32 vía micro-ROS (cinemática directa/inversa básica para posicionar el efector final)                                                                                                                      | Nodo `manipulator_control` (código fuente en `src/`)                                                  | **2026-12-22** |
| 4   | Implementar la lógica de validación del límite de profundidad con doble restricción (tope mecánico + sensor de fin de carrera, reubicado en el efector final — RA-06)                                                                                                                              | Función/módulo `depth_limit_check()` con prueba unitaria                                              | **2027-01-05** |
| 5   | Implementar el control del servomotor dosificador para indexación de 3 semillas, integrado al efector final móvil                                                                                                                                                                                  | Nodo `seed_dispenser_control` (código fuente)                                                         | **2027-01-08** |
| 6   | Ejecutar el presupuesto de masa/centro de masa, consumo y **tiempo de ciclo** del manipulador en extensión máxima (RA-09) — contrastar el ciclo real contra la cifra de referencia de 45-90s/orificio de `diseno_mecanismo_siembra.md` (RD-020) — condición de entrada antes de integrar al chasis | Memoria de cálculo + hoja de ensayo de estabilidad y tiempo de ciclo (RD-019/RD-020 Acción Requerida) | **2027-01-12** |
| 7   | Ejecutar el ensayo de banco TP-02 (10 ciclos de extraer+sembrar+tapar en mezcla de arena/tierra/piedra fina) con el código y el manipulador ya integrados                                                                                                                                          | Hoja de resultados TP-02 con desviación medida (objetivo: 30 mm ± 2 mm)                               | **2027-01-18** |

#### REQ-07 — Sensado agro-ambiental multiparamétrico (falta diseño y código — el más atrasado del subsistema de sensado)

| #   | Actividad                                                                                                 | Entregable                                                                                      | Plazo          |
| --- | --------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | -------------- |
| 1   | Diseñar el nodo ROS2 `agro_sensors_node` (arquitectura de lectura I2C/ADC, mensaje `AgroSensors.msg`)     | Sección nueva en `documentacion_arquitectura.md` + definición del mensaje en `rover_interfaces` | **2026-12-22** |
| 2   | Implementar el driver I2C del BME280 (temperatura, humedad, presión)                                      | Código del driver integrado en `agro_sensors_node`                                              | **2027-01-05** |
| 3   | Implementar la lectura analógica y la curva de calibración del sensor UV (GUVA-S12SD) y de la sonda de pH | Tabla de calibración (lectura cruda vs. valor de referencia) documentada en `docs/`             | **2027-01-12** |
| 4   | Ejecutar el ensayo TP-03 (comparación contra estación ambiental de referencia)                            | Hoja de resultados TP-03 con error % medido por variable (objetivo: < 5%)                       | **2027-01-18** |

#### REQ-08 — Percepción audiovisual a bordo (código parcial existente — estabilizar, prioridad Baja)

| #   | Actividad                                                                                             | Entregable                                                                       | Plazo          |
| --- | ----------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------- |
| 1   | Verificar y documentar la configuración de captura de la cámara (resolución, fps, formato)            | Sección de especificación en `documentacion_arquitectura.md`                     | **2026-12-18** |
| 2   | Validar la sincronización de audio (micrófono USB) con el stream de video                             | Clip de prueba corto con audio y video sincronizados, archivado en `docs/media/` | **2027-01-05** |
| 3   | Implementar el almacenamiento local en la Raspberry Pi con política de rotación/retención de archivos | Script/nodo de grabación con política de retención documentada                   | **2027-01-10** |
| 4   | Ejecutar una prueba de banco de captura continua de 10 minutos simulando la duración de la misión     | Archivo de log + reporte de captura sin cortes audibles/visuales                 | **2027-01-15** |

#### REQ-09 — Enlace de telemetría bidireccional (falta diseño formal; código parcial existente)

| #   | Actividad                                                                                                                  | Entregable                                                                                           | Plazo          |
| --- | -------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | -------------- |
| 1   | Formalizar el diseño del nodo `telemetry_bridge_node` (estructura de payload JSON, cifrado AES-128/MSPI)                   | Sección §4 de `documentacion_arquitectura.md` consolidada (hoy existe solo como borrador de payload) | **2026-12-22** |
| 2   | Implementar el cifrado simétrico y el hash de integridad (`seguridad_hash`) del payload                                    | Módulo `crypto_utils` con pruebas unitarias                                                          | **2027-01-05** |
| 3   | Configurar y probar el broker MQTT (Eclipse Mosquitto) en la Estación Base                                                 | `mosquitto.conf` + script de arranque, documentado en `docs/`                                        | **2027-01-10** |
| 4   | Ejecutar un ensayo preliminar de TP-05 (transmisión a 1 Hz hacia la Estación Base a 10 m, medición de pérdida de paquetes) | Hoja de resultados TP-05 preliminar con % de pérdida medido (objetivo: < 1%)                         | **2027-01-18** |

**Nota de gestión:** todos los plazos de Capa 1 cierran a más tardar el **2027-01-20**, dejando ~10 días de margen antes del Gate G1 (30-ene-2027) para consolidar CDR, Paper IEEE y BOM final con los entregables ya producidos. Oleada 2 (REQ-01, fabricación final del VGSTR) puede iniciar en cuanto la actividad 4 de REQ-01 (ensayo de banco del mecanismo de geometría, plazo 2027-01-20) confirme que el mecanismo no falla — RD-014 ya cerró la decisión de arquitectura, pero la validación mecánica real sigue siendo la condición de entrada a Oleada 2. Entre el cierre de Capa 1 (20-ene) y el inicio real de Oleada 2 (05-feb, inicio de Construction) quedan ~16 días de margen para compras/logística de los componentes cotizados en la actividad 3.

**Nota de reconciliación de cronograma (2026-12-10):** el equipo registró en `rover_2027.json` un calendario interno propio de "Capa 1 a Capa 4" (acordado con Ferney: 18-ene, 23-ene, 1-feb y 15-feb-2027 respectivamente) — más agresivo que las Oleadas 1-5 de este documento, que llegan hasta 15-abr-2027. El equipo confirmó que son **fechas ideales acordadas con Ferney, congruentes con los compromisos de los integrantes** — se toman como el objetivo interno de trabajo real del equipo (más estricto que el margen de este documento), sin que esto elimine los Gates oficiales de la competencia (G1 30-ene, G2 20-mar, G3 15-abr) como los plazos duros externos. No se comprime este documento a esas fechas por ahora — queda como pendiente de reconciliación formal si el equipo lo solicita explícitamente.

### Oleada 2 — Integración física de locomoción VGSTR (Construction, tras validar en banco RA-08/TP-01)
- **REQ-01** (Alta): fabricación y ensamble del VGSTR definitivo (Sprint 3.1 de `fases_desarrollo.md`). Esta oleada **no puede empezar fabricación final hasta que el ensayo de banco (actividad 4 de Capa 1, plazo 2027-01-20) confirme que el mecanismo de geometría variable no falla mecánicamente** — si falla, se escala a Ferney sin alternativa preaprobada (ver Acción Requerida 3 de RD-014).

#### Detalle de Oleada 2 — Actividades, Entregables y Plazos (REQ-01, fabricación final)

| # | Actividad | Entregable | Plazo |
|---|---|---|---|
| 1 | Corte/impresión y ensamble del bastidor articulado + lazo de oruga por lado (2 unidades) | VGSTR ensamblado mecánicamente (sin electrónica aún), fotos de verificación dimensional contra 60x60x60 cm | **2027-02-05** |
| 2 | Montaje e integración de los 6 motores + 6 drivers BTS7960 + cableado de potencia aislado (RA-04) | Chasis VGSTR con tracción y pivote cableados, prueba de continuidad eléctrica documentada | **2027-02-15** |
| 3 | Instalación y calibración de los 4 límites de carrera físicos (RA-08) en cada actuador de pivote | Reporte de calibración de límites de carrera (posición cero y máxima por actuador) | **2027-02-20** |
| 4 | Integración del firmware de control VGSTR en el ESP32 (PWM tracción + control de posición de pivote, micro-ROS) | Firmware `vgstr_control` cargado y verificado en banco (sin terreno aún) | **2027-02-26** |
| 5 | Ensayo integrado en pista simulada (arena/piedra/tierra) con el VGSTR completo — repetir TP-01 y TP-04 preliminar | Hoja de resultados TP-01/TP-04 con tiempo de recorrido y verificación de ausencia de desorugamiento/atasco | **2027-03-04** |

**Nota de gestión:** el plazo 5 (2027-03-04) deja **16 días** de margen antes del Gate G2 (20-mar-2027) y, crucialmente, deja **6 días de margen antes de la actividad 5 de Oleada 3** (2027-03-10, validación de campo de GPS-RTK), que necesita el chasis VGSTR ya integrado y funcional — este orden (Oleada 2 termina antes de que Oleada 3 lo necesite) es la corrección de la incoherencia que tenían ambas oleadas cuando terminaban el mismo día (03-15).

### Oleada 3 — Navegación autónoma (Construction, tras Oleada 2 + cierre RD-012/RD-013)
- **REQ-06** (Alta): integración del receptor GPS-RTK + estación base + `localization_fusion_node` (GPS-RTK + IMU + odometría, sin LiDAR — RD-013) sobre el chasis ya funcional de REQ-01.

#### Detalle de Oleada 3 — Actividades, Entregables y Plazos (REQ-06)

| # | Actividad | Entregable | Plazo |
|---|---|---|---|
| 1 | Cotizar y adquirir el receptor GPS-RTK (rover) y la estación base RTK (cerrar huecos de contexto N-01/N-02 de `bom_preliminar.md`) | `bom_preliminar.md` actualizado con modelo, proveedor y costo real; hardware físico disponible | **2027-02-05** |
| 2 | Implementar el driver/nodo de lectura del receptor GPS-RTK en la Raspberry Pi (publica `/gps/fix` con estado de fix) | Nodo `gps_rtk_driver` (código fuente) | **2027-02-15** |
| 3 | Implementar `localization_fusion_node` (EKF/UKF: GPS-RTK + IMU + odometría de encoders, sin LiDAR — RD-013), publica `/odom/filtered` | Nodo `localization_fusion_node` con prueba unitaria de fusión | **2027-02-22** |
| 4 | Implementar el watchdog de pérdida de "fix" RTK (RNF-SW-17, umbral 1.5 s) integrado con `safety_watchdog_node` | Módulo de watchdog de fix + prueba de corte forzado de "fix" en banco | **2027-02-28** |
| 5 | Validar en campo abierto (fuera de laboratorio) el TTFF (RNF-SW-07, objetivo ≤60 s) y la precisión de "fix" (RNF-SW-08, objetivo 2-3 cm) con el chasis VGSTR integrado | Hoja de resultados de campo con TTFF medido, precisión medida y % de tiempo en "fixed"/"float" | **2027-03-10** |

**Nota de gestión:** las actividades 1-4 son de banco/software y corren en paralelo a Oleada 2 (no dependen del chasis). La actividad 5 **sí depende del chasis VGSTR ya integrado** (Oleada 2, que cierra el 2027-03-04) — se fija al 2027-03-10 para dejar 6 días de margen tras Oleada 2, en vez de coincidir el mismo día como en la versión anterior de este documento. Esto deja **10 días de margen antes del Gate G2** (20-mar-2027) para reaccionar si el "fix" RTK no es estable en campo abierto.

### Oleada 4 — Orquestación de misión (Construction tardía / inicio de Transition)
- **REQ-05** (Alta): FSM de siembra automática, disparada cuando REQ-06 confirma llegada al punto de siembra y usando el mecanismo de REQ-03.
- **REQ-04** (Media): nodo de georreferenciación que asocia pose de REQ-06 con lecturas de REQ-07.

#### Detalle de Oleada 4 — Actividades, Entregables y Plazos (REQ-05 + REQ-04)

| # | Actividad | Entregable | Plazo |
|---|---|---|---|
| 1 | Implementar la FSM completa de `mission_controller_node` (`ESTADO_INICIO -> NAVEGACION -> SENSADO -> SIEMBRA -> FIN`), consumiendo `/odom/filtered` de REQ-06 | Nodo `mission_controller_node` (código fuente) con diagrama de estados documentado | **2027-03-11** |
| 2 | Implementar el nodo de georreferenciación: asocia cada lectura de `/env/sensors` (REQ-07) con la pose vigente de `/odom/filtered` (REQ-06), desfase **< 200 ms** (RNF-SW-11) | Nodo de georreferenciación (código fuente) con prueba de desfase temporal medido | **2027-03-13** |
| 3 | Implementar la lógica de disparo automático de REQ-05 al llegar al punto de siembra (umbral de proximidad sobre `/odom/filtered`) y orquestar la secuencia completa de REQ-03 (posicionamiento del manipulador, extracción, dosificación, tape, retracción, confirmación — RD-019) | Integración FSM + `manipulator_control` + `seed_dispenser_control` probada en banco | **2027-03-14** |
| 4 | Ensayo de integración en banco/piso plano (navegación autónoma + siembra automática + georreferenciación simultáneas, cronometrado) — este es el ensayo que satisface literalmente el requisito del Gate G2 ("video demostrativo de funcionamiento continuo ≤2 min en banco/piso plano", `fases_desarrollo.md`), no una prueba de pista completa | Hoja de resultados de integración + video demostrativo ≤2 min (entregable oficial de Gate G2, TRL4) | **2027-03-16** |
| 5 | Ajuste de parámetros de velocidad/PID tras el ensayo de banco, si el ciclo de siembra excede el presupuesto de 60 s (RNF-SW-06) | Reporte de ajuste con nuevos tiempos medidos | **2027-03-18** |

**Nota de gestión:** esta oleada **inicia después** de que Oleada 3 confirme REQ-06 funcional en campo (2027-03-10) — la versión anterior de este documento tenía la actividad 1 empezando el 03-10, antes de que esa dependencia estuviera resuelta; se corrige a 03-11. El ensayo de la actividad 4 es deliberadamente de banco/piso plano (no de pista de arena/piedra) porque así lo exige el propio Gate G2 según `fases_desarrollo.md` — la primera prueba de integración completa en la pista real de arena/piedra/tierra se hace en Oleada 5 (Transition, Sprint 4.1), no aquí. La actividad 5 (03-18) deja **2 días de margen** antes del Gate G2 (20-mar-2027).

### Oleada 5 — Publicación y cierre de sistema (Transition)
- **REQ-010** (Media): Dashboard y exportación JSON/CSV, consumiendo el enlace de REQ-09 y los datos georreferenciados de REQ-04.
- **REQ-02** (Media, pero es la validación final): medición del tiempo total de misión en pista real (Sprint 4.1, Gate G3) — solo es alcanzable si REQ-01, REQ-06 y REQ-05 ya están integrados y estables.

#### Detalle de Oleada 5 — Actividades, Entregables y Plazos (REQ-010 + REQ-02)

| # | Actividad | Entregable | Plazo |
|---|---|---|---|
| 1 | Implementar la validación de esquema JSON de las lecturas recibidas en la Estación Base (RNF-SW-27) antes de publicarlas | Módulo de validación de esquema con casos de prueba (válido/inválido) | **2027-03-25** |
| 2 | Implementar la exportación en JSON y CSV con metadatos y licencia abierta, alineada a datos.gov.co (RNF-SW-26) | Exportador funcional + archivo de ejemplo exportado | **2027-03-28** |
| 3 | Desplegar el Dashboard web público (estado de misión, batería, "fix" RTK, lecturas ambientales en tiempo real — RNF-29) | Dashboard accesible y verificado con datos reales de un ensayo | **2027-04-02** |
| 4 | Ejecutar la primera prueba de integración de sistema completo en la pista real de arena/piedra/tierra (1x6 m, Sprint 4.1): navegación GPS-RTK + siembra automática + georreferenciación + telemetría/dashboard funcionando juntos, ajustando velocidad/tracción del VGSTR para cumplir <10 min (REQ-02), con cronómetro oficial | Bitácora de ensayos repetidos en pista real con tiempos medidos por intento | **2027-04-10** |
| 5 | Prueba General Cero (Gate G3): simulación completa de la misión con cronómetro oficial y verificación de telemetría a 10 m, tiempo total <10 min | Reporte de Gate G3 firmado, con tiempo total oficial registrado | **2027-04-15** |

**Nota de gestión:** la actividad 4 es la **primera vez que todo el sistema se prueba junto en la pista real** (arena/piedra/tierra), porque el ensayo de Oleada 4 (Gate G2) fue deliberadamente de banco/piso plano. Si aparecen fallos de integración nuevos en pista (p. ej. el VGSTR en terreno real afecta la estabilidad del "fix" RTK de forma distinta a la prueba de campo abierto de Oleada 3), hay 5 días de margen hasta el Gate G3 (15-abr) para ajustar. Si la actividad 5 (Gate G3) no cumple <10 min o el "fix" RTK no es estable en campo, quedan solo 8 días de margen antes del evento oficial (23-abr-2027) para ajustar — cualquier hallazgo de esta prueba debe escalarse a Ferney el mismo día, no esperar al evento.

---

## 4. Resumen de prioridad vs. secuencia (por qué "Alta prioridad" no siempre va primero)

| Prioridad declarada | Requisitos | Posición real en la secuencia |
|---|---|---|
| Alta | REQ-01, REQ-03, REQ-05, REQ-06 | REQ-01 y REQ-03 van primero (son predecesores físicos); REQ-06 va después de REQ-01; REQ-05 va después de REQ-03 **y** REQ-06 — es el que más tarde se puede cerrar de los 4 "Alta", pese a su prioridad |
| Media | REQ-02, REQ-04, REQ-07, REQ-09, REQ-010 | REQ-07 y REQ-09 pueden avanzar en paralelo desde el día 1 (no dependen de nada); REQ-04 y REQ-010 son los últimos de toda la ruta porque dependen de encadenar casi todo lo demás; REQ-02 se valida al final como medida de sistema, no se "construye" |
| Baja | REQ-08 | Sin restricción de secuencia — se puede hacer en cualquier momento sin impactar la ruta crítica |

**Conclusión operativa:** la prioridad de la rúbrica (Alta/Media/Baja) define *cuánto importa* cada requisito para el puntaje, pero la **ruta crítica real** (lo que determina cuándo se puede cerrar cada uno) está gobernada por las dependencias técnicas de la Sección 2, no por la prioridad por sí sola. REQ-06 y REQ-05 (ambos "Alta") siguen siendo los de mayor riesgo de cronograma porque acumulan más predecesores — ya no por bloqueos documentales (RD-008 y la deuda de RD-012/RD-013 cerraron el 2026-12-10), sino por el riesgo mecánico real y aún no validado en banco del VGSTR (RD-014/RA-08).

---

**Histórico de cambios:**
| Fecha | Versión | Cambio | Autor |
|---|---|---|---|
| 2026-12-10 | 1.0.0 | Creación inicial de la ruta de acción y cuadro de precedencia, a partir del estado real de `coverage` en `rover_2027.json` y de las dependencias técnicas derivadas de `documentacion_arquitectura.md` y `registro_decisiones.md` (RD-001 a RD-013) | robotic-rup + Sebastián |
| 2026-12-10 | 1.1.0 | Cierre de RD-014 (VGSTR) propagado: eliminado el bloqueo "RD-008 ABIERTO"; Oleada 0 marcada como cerrada; Oleada 2 recondicionada a la validación de banco del mecanismo de geometría (no a una decisión documental); actividades de REQ-01 en Capa 1 actualizadas a los 6 motores del VGSTR | robotic-rup + Sebastián |
| 2026-12-10 | 1.2.0 | Detalle de Oleadas 2, 3, 4 y 5 (Capas 2-4): ≥4 actividades, entregable y plazo por requisito (REQ-01 fabricación, REQ-06 GPS-RTK, REQ-05/REQ-04 orquestación, REQ-010/REQ-02 publicación y validación de sistema), alineadas a Gate G2 (20-mar-2027) y Gate G3 (15-abr-2027) | robotic-rup + Sebastián |
| 2026-12-10 | 1.3.0 | Revisión de coherencia de fechas entre oleadas: (1) Oleada 2 y Oleada 3 terminaban el mismo día (03-15) pese a que Oleada 3 depende del chasis de Oleada 2 — se adelantó Oleada 2 a cerrar el 03-04 y se dejó la actividad dependiente de Oleada 3 en 03-10; (2) Oleada 4 empezaba (03-10) antes de que Oleada 3 confirmara REQ-06 funcional — se corrigió a iniciar el 03-11; (3) Oleada 4 terminaba exactamente el día del Gate G2 (03-20) sin margen — se adelantó a 03-18 (2 días de margen) y se aclaró que su ensayo de integración es de banco/piso plano (lo que el Gate G2 exige literalmente), reservando la primera prueba de pista real completa para Oleada 5 (Sprint 4.1); (4) corregida la nota de Capa 1 que decía "cierran antes del 20-ene" cuando dos actividades vencían exactamente ese día | robotic-rup + Sebastián |
| 2026-12-10 | 1.4.0 | Corrección RD-016: actividades 1-3 de REQ-01 (Capa 1) reescritas de "diseño/modelado desde cero" a "adaptar CAD y componentes del anteproyecto previo" (`hardware/Informacion_anteproyecto/`), con candidato de motor concreto (Pololu 150:1 37Dx73L) y cifra de rango validado (70°/3 modos) | robotic-rup + Sebastián |
| 2026-12-10 | 1.5.0 | RD-017: motores (6/6), IMU y ACS712 confirmados EN INVENTARIO — actividad 3 de REQ-01 reescrita de "cotizar" a "ordenar los 3 drivers BTS7960 faltantes"; actividad 4 (ensayo de banco) aclarada como limitada a 3 motores simultáneos hasta completar los drivers | robotic-rup + Sebastián |
| 2026-12-10 | 1.6.0 | Corrección RD-018: inventario real de motores es 3/6 (no 6/6); actividad 3 de REQ-01 reescrita a "orden de compra combinada" (3 motores + 3 drivers) | robotic-rup + Sebastián |
| 2026-12-10 | 1.7.0 | Nota de reconciliación con el calendario interno "Capa 1-4" de `rover_2027.json` (acordado con Ferney, 18-ene a 15-feb-2027) — se mantiene como objetivo interno sin comprimir las Oleadas de este documento | robotic-rup + Sebastián |
| 2026-12-10 | 1.8.0 | Corrección pendiente de RD-019: las actividades de REQ-03 (Capa 1) y la actividad 3 de Oleada 4 (REQ-05) seguían describiendo el tornillo sinfín fijo (RD-004) tras la reversión — reescritas a manipulador de 4 GDL + barrena (extracción+siembra+tape); coverage de REQ-03 corregido (`design` pasa a ❌, diseño anterior obsoleto); tabla de cobertura, cuadro de precedencia y diagrama ASCII actualizados | robotic-rup + Sebastián |
| 2026-12-10 | 1.9.0 | RD-020: hallazgo de `diseno_mecanismo_siembra.md` (análisis cuantitativo previo, no auditado antes de RD-019) — actividad 6 de REQ-03 ampliada con verificación de tiempo de ciclo (45-90s/orificio del brazo vs 8-15s de la barrena fija) además de masa/estabilidad | robotic-rup + Sebastián |
