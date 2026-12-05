# Direcciones pre-planificadas — Ronda 1 (RD-008)

Este archivo fija las direcciones que el orquestador asignará a los provers
EN CUANTO exista la ficha técnica mínima exigida por RD-008 (Acción Requerida 1).
No se despacha ningún prover todavía — hacerlo ahora produciría borradores sobre
una afirmación sin objeto, lo cual la skill prohíbe explícitamente. Este archivo
es el punto de partida para no perder tiempo re-planificando cuando la ficha
llegue.

## Precondición de arranque (bloqueante)

- [ ] Ficha técnica de la oruga adaptativa simplificada con: qué parte de la
      huella varía (ancho de vía / longitud de contacto / ángulo de flippers /
      otra), actuador(es) nuevo(s) frente a la línea base de ruedas, incremento
      de masa estimado, y validación por escrito con Ferney (no solo verbal) —
      ver RD-008, Acción Requerida 1 y 3.
- [ ] Confirmación de AESS sobre la dimensión real de la pista (1x6 m vs 3x6 m,
      RD-009 remanente) — afecta directamente el cálculo de tracción/torque que
      cualquier prover tendría que usar.

## Direcciones candidatas para la Ronda 1 (una vez cumplida la precondición)

- **D1 — Presupuesto de masa y potencia.** ¿La ficha técnica de la oruga
  adaptativa simplificada cabe dentro del presupuesto de masa/consumo que hoy
  soporta el BOM (`[R2]`) y la topología eléctrica (`docs/topologia_electrica_potencia.md`),
  sin exceder el número de drivers que el ESP32 puede controlar (`[R3]`)?
  Objeción esperable si no se justifica: "no hay cálculo de corriente pico del
  actuador nuevo" (ver callejón de oruga continua, que fue descartada
  precisamente por picos de 15-20A).

- **D2 — Matriz comparativa extendida.** Repetir la matriz de `[R1]` incluyendo
  la oruga adaptativa simplificada como 6ª alternativa, con los MISMOS criterios
  y pesos ya usados (tracción, eficiencia energética/giro, masa y complejidad
  mecánica, riesgo en pista, fabricación local, puntaje de innovación). Objeción
  esperable: "cambiar los pesos o criterios respecto a `[R1]` invalida la
  comparación" (deny-list literal: los 6 criterios y sus pesos de `[R1]`).

- **D3 — Riesgo de fallo mecánico frente al callejón ya descartado.** La "oruga
  con flippers" se descartó por "mínimo 4 motorreductores adicionales... riesgo
  de fallo mecánico inaceptable". La propuesta simplificada afirma tener MENOS
  motores/DoF que esa versión. Objeción esperable si no se cuantifica: "simplificada"
  es un adjetivo, no un número de actuadores — el prover debe nombrar la cifra
  exacta y compararla 1 a 1 contra el callejón ya registrado.

## Nota de proceso

Cuando la precondición se cumpla, NO relanzar literature reviewers externos: el
corpus de `literature.md` ya cubre lo que hay que saber del proyecto. Solo se
justifica una búsqueda externa nueva si un prover se estanca por falta de un
dato de catálogo (p. ej. curva de torque de un motorreductor específico que no
está en `docs/bom_preliminar.md`).
