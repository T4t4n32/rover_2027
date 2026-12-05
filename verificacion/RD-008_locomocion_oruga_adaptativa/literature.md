# Literature review — RD-008 locomoción oruga adaptativa simplificada

A diferencia del caso de uso original de la skill (literatura académica externa),
el corpus relevante aquí es documental interno del proyecto, ya verificado contra
la fuente normativa oficial. No se despachan literature reviewers externos hasta
que una ronda se estanque por falta de un dato técnico identificable (p. ej.
curvas de torque de un motorreductor específico) — ver regla 4 del procedimiento
por rondas de `cogentic-prove-verify`.

## Corpus interno verificado ([R1]-[R4])

- **[R1]** `docs/analisis_morfologico_locomocion.md` — Matriz comparativa de 5
  alternativas de locomoción (llantas normales, llantas buggy, oruga continua,
  oruga con flippers, rueda compliant TPU) con criterios ponderados. 3 de las 5
  ya están registradas como callejones (`ledger.md`) con su calificación y razón
  de descarte. La "oruga adaptativa simplificada" (objeto de este run) NO fue
  evaluada en esta matriz — es una variante nueva, propuesta verbalmente por el
  equipo y Ferney, sin ficha técnica todavía (ver `docs/registro_decisiones.md`
  RD-008).

- **[R2]** `docs/bom_preliminar.md` §2.2 — Presupuesto de locomoción vigente
  (ruedas convencionales): 4x motorreductores DC 12V/150-200RPM/7-10kg·cm
  (~$180.000 COP), 4x ruedas 100-130mm (~$90.000 COP), 2x drivers BTS7960
  (~$60.000 COP). Línea base de comparación de masa/costo para cualquier
  propuesta de oruga.

- **[R3]** `docs/documentacion_arquitectura.md` §2-3 — Arquitectura de control:
  ESP32 con micro-ROS para PID de tracción, encoders de cuadratura. Cualquier
  propuesta de oruga adaptativa debe encajar en esta capa de control sin
  multiplicar el número de drivers/actuadores más allá de lo que el ESP32 y el
  presupuesto de potencia (ver `docs/topologia_electrica_potencia.md`) soportan.

- **[R4]** Convocatoria oficial (https://aesscolombia.blogspot.com/p/rover-2027.html,
  Sección II): "Locomoción: Libre elección (ruedas, orugas, arácnidos)" —
  confirma que no hay restricción normativa contra una solución de oruga (ver
  `docs/registro_decisiones.md` RD-009/RD-010). La restricción dura es el cubo
  60x60x60 cm (±25%) y el tiempo de pista <10 min en terreno de arena/piedra/tierra
  de dimensión aún por confirmar (1x6 m vs 3x6 m, ver RD-009 remanente).

## Qué falta para que una ronda de provers pueda empezar

El corpus anterior es necesario pero NO suficiente. Falta el dato que convierte
esto de "idea verbal" a "afirmación verificable": una ficha técnica mínima de la
oruga adaptativa simplificada (ver `docs/registro_decisiones.md` RD-008, Acción
Requerida 1-3). Sin eso, cualquier prover estaría demostrando una afirmación sin
objeto — ver Pitfall "orquestador convertido en experto" y la prohibición de
fabricar resultados sin verificación en `references/derivative-deliverables.md`
de la skill.
