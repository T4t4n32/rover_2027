# ROVER YODA 6379 — Reto de Innovación ROVER 2027

Rover terrestre con arquitectura IoT de tres capas (percepción, red, aplicación),
construido por el **Semillero de Robótica de la Universidad Autónoma de Occidente
(UAO), Cali, Valle del Cauca**, para el **Reto de Innovación ROVER 2027**
(convocado por IEEE AESS Colombia y la Universidad Distrital Francisco José de
Caldas, sede del evento en Bogotá — NO es la institución del equipo). Misión:
identificar condiciones climáticas y ambientales y sembrar tres semillas de maíz
a 3 cm de profundidad en terreno simulado marciano, en menos de 10 minutos,
transmitiendo telemetría MQTT cifrada a una estación base.

Fuente normativa oficial: https://aesscolombia.blogspot.com/p/rover-2027.html

> ⚠️ **Estado del proyecto:** Fase Elaboration (RUP), Gate G1 **no cerrado**.
> Hay decisiones técnicas abiertas que bloquean el cierre — ver
> `docs/registro_decisiones.md` (RD-008 locomoción, remanente de RD-009, RD-011
> logística). No tomar ningún dato de este repo como definitivo sin revisar
> primero `docs/registro_decisiones.md`, que es la única fuente de verdad sobre
> qué está cerrado y qué sigue abierto.

## Equipo

- **Liderazgo técnico del proyecto:** Ferney (mentor del semillero; no figura en
  el formulario oficial AESS — los docentes no se inscriben como expositores).
- **4 expositores oficiales ante AESS (placa `YODA 6379`):** Sebastián, Juan Diego,
  Juan José, Juan Sebastián — rango igual entre sí, roles por distribuir. Uno de
  ellos deberá figurar como "líder" puramente administrativo en el formulario
  AESS (pendiente de decidir cuál).
- **Equipo ampliado del semillero:** ~11-12 colaboradores a la fecha, solo los 4
  anteriores figuran en el formulario de inscripción.
- **Institución de origen:** Semillero de Robótica, Universidad Autónoma de
  Occidente (UAO), Cali, Valle del Cauca — ver RD-011 sobre la implicación
  logística de desplazarse a Bogotá para el evento del 23-abr-2027.
- **Categoría de competencia:** "Cóndores" (1°-7° semestre), según la definición
  textual del formulario oficial de expositores — ver RD-010.

## Metodología: cómo navegar este repo

Este proyecto se gestiona con **RUP (Rational Unified Process)** usando
**Spec-Driven Development para robótica (robotics-sdd)** como marco documental,
y adoptó además **`cogentic-prove-verify`** como protocolo de verificación
adversarial para decisiones técnicas de alto riesgo (ver sección dedicada abajo).
El código y el hardware NUNCA deben adelantarse a la documentación: toda decisión
de arquitectura, interfaz o cota mecánica se fija primero en `docs/` y se
registra en `docs/registro_decisiones.md`.

Orden de lectura recomendado (de la fuente de verdad hacia los entregables derivados):

| # | Documento | Qué responde |
|---|---|---|
| 1 | `docs/contexto_funcional.md` | Qué es el proyecto, qué problema resuelve, equipo, restricciones (Gate G0) |
| 2 | `docs/documentacion_arquitectura.md` | Cómo se construye: capas IoT, nodos ROS2, topics, payload (Gate G1) |
| 3 | `docs/fases_desarrollo.md` | Cronograma RUP, entorno de desarrollo, hitos de la convocatoria |
| 4 | `docs/fases_pruebas.md` | Matriz de pruebas de aceptación, trazada a la rúbrica oficial de 100 pts |
| 5 | `docs/registro_decisiones.md` | **Fuente de verdad de decisiones** — histórico completo, incluye lo abierto/pendiente |
| 6 | `docs/reglas_arquitectura.md` | Reglas inquebrantables derivadas del registro de decisiones |

Documentos de soporte de Elaboration (derivados de los 6 anteriores, no son fuente
de verdad por sí mismos):

- `docs/bom_preliminar.md` — Lista de materiales con proveedores locales.
- `docs/diseno_mecanismo_siembra.md` — Diseño del sinfín/tolva de siembra.
- `docs/topologia_electrica_potencia.md` — Power tree y aislamiento galvánico.
- `docs/analisis_morfologico_locomocion.md` — Comparativa de locomoción (ver RD-008, decisión abierta — candidata a pasar por `cogentic-prove-verify` cuando exista una ficha técnica de la oruga adaptativa).
- `docs/reporte_analisis_3d.md` — Auditoría geométrica generada por `scripts/analisis_3d.py` (imágenes en `docs/media/renders_3d/`).

Entregables ya preparados para/con la convocatoria AESS (en `docs/entregables/`,
NO son fuente de verdad, se regeneran a partir de los 6 canónicos):

- `docs/entregables/paquete_inscripcion.md` — Placa, abstract (90 palabras), descripción (120 palabras).
- `docs/entregables/cdr_presentacion.md` — Guión del Critical Design Review (6-8 diapositivas).
- `docs/entregables/paper_ieee_borrador.md` — Borrador del paper IEEE (3 páginas).
- `docs/entregables/dossier_ejecutivo_yoda6379.pdf` — Dossier ejecutivo compilado.
- `docs/entregables/correo_aclaracion_aess.md` — Correo de aclaración enviado/por enviar a AESS (ver RD-009/RD-011).

Multimedia (`docs/media/`):

- `docs/media/renders_3d/` — Renders PNG multi-vista de cada pieza CAD (salida de `scripts/analisis_3d.py`).
- `docs/media/visor_3d.html` — Visor 3D interactivo en navegador (Three.js, salida de `scripts/generar_visor_3d.py`).
- `docs/media/comparativa_locomocion_radar.png` — Gráfica radar de la comparativa de locomoción (`docs/analisis_morfologico_locomocion.md`).
- `docs/media/rover_yoda_6379_concept.jpg` — Imagen de concepto del rover.

No hay video generado todavía (ver Fase II / Gate G2 en `docs/fases_desarrollo.md` — video demostrativo pendiente, TRL4).

## Estructura del repositorio

```
rover_2027/
├── docs/
│   ├── *.md                 6 documentos canónicos RUP/robotics-sdd + soporte de Elaboration
│   ├── entregables/         Lo que se envía/envió a AESS (inscripción, CDR, paper, correo, dossier PDF)
│   └── media/               Imágenes, renders 3D, visor HTML
├── hardware/cad/            Fuente CAD (SolidWorks .SLDASM/.SLDPRT, .STEP, .STL, .DXF) — versionado con git-lfs
├── scripts/                 Utilidades Python: auditoría geométrica 3D, cálculo de potencia/tracción
├── verificacion/            Workspaces de cogentic-prove-verify (ledger, literature, direcciones) por decisión abierta de alto riesgo
├── .venv/                   Entorno virtual aislado del proyecto (NO se versiona)
├── .gitattributes           Reglas de git-lfs para binarios CAD/imagen/PDF
└── README.md                Este archivo
```

`src/` (paquetes ROS2) y `references/` (código de terceros) todavía no existen:
el proyecto sigue en Elaboration, no hay código ROS2 real todavía — ver
`docs/documentacion_arquitectura.md` para la arquitectura de nodos planeada y
`docs/registro_decisiones.md` para por qué G1 aún no cierra.

## Entorno de desarrollo

```bash
cd /home/t4t4n32/Documents/rover_2027
python3 -m venv --system-site-packages .venv   # regla dura: aislamiento Python por proyecto
source .venv/bin/activate
pip install trimesh numpy-stl gmsh charset-normalizer
```

Los archivos CAD/imagen/PDF pesados se versionan con **git-lfs**
(`.gitattributes` en la raíz). Ejecuta `git lfs install` localmente antes de
clonar/pull si no lo tienes configurado.

Pipeline de auditoría geométrica 3D:
```bash
python3 scripts/analisis_3d.py --dir "hardware/cad" --material pla
python3 scripts/generar_visor_3d.py   # genera docs/media/visor_3d.html
```

## Reglas duras (resumen — ver docs/reglas_arquitectura.md para el detalle completo)

1. Ningún `pip install` fuera de `.venv`.
2. Toda interfaz (topics ROS2, pines ESP32, payload MQTT) se define primero en `docs/`.
3. El código nunca precede a la arquitectura documentada.
4. Aislamiento galvánico obligatorio entre lógica (Raspberry Pi/ESP32) y potencia (motores).
5. Redundancia física + eléctrica en la profundidad de siembra (3 cm).
6. El cubo de 60x60x60 cm (±25%) es un límite duro de la convocatoria.

## `cogentic-prove-verify`: verificación adversarial para decisiones de alto riesgo

A partir de 2026-12-04 el proyecto adopta `cogentic-prove-verify` (skill en la
que trabajó Ferney) como protocolo complementario a RUP para afirmaciones
técnicas de largo alcance que no se pueden aceptar de un solo intento (p. ej.
"esta locomoción cumple el presupuesto de masa y DoF") — NO para tareas
mecánicas ni para organización de archivos. El flujo: varios "provers" proponen
direcciones en competencia, cada borrador pasa por un verificador individual y
uno transversal (ambos adversariales), y solo lo que pasa ambos se promueve al
`ledger.md`. Ver skill `cogentic-prove-verify` para el procedimiento completo
por rondas.

**Workspace ya inicializado:** `verificacion/RD-008_locomocion_oruga_adaptativa/`
— contiene `literature.md` (corpus interno ya verificado: análisis morfológico,
BOM, arquitectura, convocatoria oficial), `ledger.md` (3 callejones ya
descartados precargados: llantas normales, oruga continua convencional, oruga
con flippers completa) y `directions.md` (3 direcciones pre-planificadas para
la Ronda 1). El run está en ronda 0, "open", SIN provers despachados aún — eso
es correcto, no un error: falta la ficha técnica mínima de RD-008 (Acción
Requerida 1) antes de que tenga sentido verificar nada. En cuanto esa ficha
exista, el run arranca desde `directions.md` sin tener que re-planificar.

```bash
# Ruta exacta de scripts/ledger.py: la de tu instalación de la skill
# (consultar con `hermes skills list | grep cogentic` o skill_view).
python3 /ruta/a/cogentic-prove-verify/scripts/ledger.py status \
  verificacion/RD-008_locomocion_oruga_adaptativa
```

## Puntos abiertos que bloquean el cierre de Gate G1

Ver el detalle completo y las acciones requeridas en `docs/registro_decisiones.md`:

- **RD-008 (abierto):** decisión de locomoción (oruga adaptativa simplificada vs. rueda convencional) sin ficha técnica de grados de libertad/actuadores todavía.
- **RD-009 (parcial, ver RD-010):** confirmación escrita con el organizador AESS de la dimensión real de la pista (1x6 m vs 3x6 m) y de si "12 de marzo de 2027" es una actividad distinta del evento final del 23-abr — correo ya redactado en `docs/entregables/correo_aclaracion_aess.md`, a la espera de que el equipo lo envíe.
- **RD-010 (cerrado):** fechas de inscripción (15-feb-2027) y evento (23-abr-2027) y categoría ("Cóndores") confirmadas por 3 fuentes independientes.
- **RD-011 (abierto):** si la prueba de campo final admite modalidad híbrida/remota para equipos regionales (UAO, Cali) o exige desplazamiento físico — pregunta incluida en el mismo correo de RD-009.
