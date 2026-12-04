# ROVER YODA 6379 — Reto de Innovación ROVER 2027

Rover terrestre con arquitectura IoT de tres capas (percepción, red, aplicación),
construido para el **Reto de Innovación ROVER 2027** (IEEE AESS Colombia /
Universidad Distrital Francisco José de Caldas). Misión: identificar condiciones
climáticas y ambientales y sembrar tres semillas de maíz a 3 cm de profundidad en
terreno simulado marciano, en menos de 10 minutos, transmitiendo telemetría MQTT
cifrada a una estación base.

Fuente normativa oficial: https://aesscolombia.blogspot.com/p/rover-2027.html

> ⚠️ **Estado del proyecto:** Fase Elaboration (RUP), Gate G1 **no cerrado**.
> Hay dos decisiones técnicas abiertas que bloquean el cierre — ver
> `docs/registro_decisiones.md` (RD-008 locomoción, RD-009 fechas/roles).
> No tomar ningún dato de este repo como definitivo sin revisar primero
> `docs/registro_decisiones.md`.

## Equipo

- **Liderazgo técnico del proyecto:** Ferney (mentor del semillero; no figura en
  el formulario oficial AESS — los docentes no se inscriben como expositores).
- **4 expositores oficiales ante AESS (placa `YODA 6379`):** Sebastián, Juan Diego,
  Juan José, Juan Sebastián — rango igual entre sí, roles por distribuir.
- **Equipo ampliado del semillero:** ~11-12 colaboradores a la fecha, solo los 4
  anteriores figuran en el formulario de inscripción.

## Metodología: cómo navegar este repo

Este proyecto se gestiona con **RUP (Rational Unified Process)** usando
**Spec-Driven Development para robótica (robotics-sdd)** como marco documental.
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
- `docs/analisis_morfologico_locomocion.md` — Comparativa de locomoción (ver RD-008, decisión abierta).
- `docs/cdr_presentacion.md`, `docs/paper_ieee_borrador.md`, `docs/paquete_inscripcion.md` — Entregables de convocatoria.
- `docs/reporte_analisis_3d.md`, `docs/renders_3d/`, `docs/visor_3d.html` — Auditoría geométrica generada por `scripts/analisis_3d.py` y `scripts/generar_visor_3d.py`.

## Estructura del repositorio

```
rover_2027/
├── docs/              Documentación canónica RUP/robotics-sdd (ver tabla arriba)
├── hardware/cad/      Fuente CAD (SolidWorks .SLDASM/.SLDPRT, .STEP, .STL, .DXF) — versionado con git-lfs
├── scripts/           Utilidades Python: auditoría geométrica 3D, cálculo de potencia/tracción
├── .venv/             Entorno virtual aislado del proyecto (NO se versiona)
└── README.md          Este archivo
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

Los archivos CAD pesados en `hardware/cad/` se versionan con **git-lfs**
(`.gitattributes` en la raíz). Ejecuta `git lfs install` localmente antes de
clonar/pull si no lo tienes configurado.

Pipeline de auditoría geométrica 3D:
```bash
python3 scripts/analisis_3d.py --dir "hardware/cad" --material pla
python3 scripts/generar_visor_3d.py   # genera docs/visor_3d.html
```

## Reglas duras (resumen — ver docs/reglas_arquitectura.md para el detalle completo)

1. Ningún `pip install` fuera de `.venv`.
2. Toda interfaz (topics ROS2, pines ESP32, payload MQTT) se define primero en `docs/`.
3. El código nunca precede a la arquitectura documentada.
4. Aislamiento galvánico obligatorio entre lógica (Raspberry Pi/ESP32) y potencia (motores).
5. Redundancia física + eléctrica en la profundidad de siembra (3 cm).
6. El cubo de 60x60x60 cm (±25%) es un límite duro de la convocatoria.

## Puntos abiertos que bloquean el cierre de Gate G1

Ver el detalle completo y las acciones requeridas en `docs/registro_decisiones.md`:

- **RD-008:** decisión de locomoción (oruga adaptativa simplificada vs. rueda convencional) sin ficha técnica de grados de libertad/actuadores todavía.
- **RD-009:** confirmación escrita con el organizador AESS de fechas (inscripción, CDR/Paper/BOM, evento presencial) y de la dimensión real de la pista (1x6 m vs 3x6 m), además de la categoría de competencia (tentativamente "Águilas", sin confirmar).
