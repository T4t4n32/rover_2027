<!-- Template: registro_decisiones.md -->
<!-- Generado por robotics-sdd — Registro continuo -->

# Registro de Decisiones: ROVER YODA 6379

**Fecha de creación:** 2026-11-24  
**Última actualización:** 2026-12-04  
**Versión:** 1.1.0  
**Propósito:** Trazabilidad de decisiones de diseño, justificaciones técnicas y mitigación de riesgos de arquitectura.

---

## Entradas

### [RD-001] 2026-11-24 — Stack confirmado: ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi) + Ubuntu 22.04, modo semi-autónomo

**Fase:** Inception (G0)  
**Tipo:** Decisión de Arquitectura  
**Severidad:** Mayor  

**Descripción:**  
Sebastián confirmó el modo semi-autónomo con ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi) sobre Ubuntu 22.04 LTS para navegación asistida y telemetría avanzada.

**Causa Raíz:** Maximizar puntaje en la rúbrica oficial de Software, Red y Telemetría.  
**Solución Aplicada:** Fijado en `contexto_funcional.md` como baseline de software.  
**Lección Aprendida:** Un sistema semi-autónomo ofrece el balance óptimo entre gobernanza por teleoperación humana y automatización de sensado/siembra.  
**Acción Preventiva:** Aislar el entorno de dependencias mediante Python venv (`--system-site-packages`).

---

### [RD-002] 2026-11-29 — Plataforma de hardware: Chasis nuevo a medida, descarte definitivo de Dongguan

**Fase:** Inception (G0) → Cerrada  
**Tipo:** Decisión de Arquitectura / Hardware  
**Severidad:** Crítico  

**Descripción:**  
Se descartó definitivamente reutilizar la plataforma "Dongguan" (Jetson TX1). Se aprueba el diseño y manufactura de un chasis nuevo a medida dentro de 60x60x60 cm.

**Causa Raíz / Justificación:**
1. Dongguan es un activo institucional del semillero de investigación; no puede ser intervenido ni desmontado.
2. Sus dimensiones no se adaptan a los requerimientos de la pista ni a la integración vertical del tornillo sinfín.
3. El hardware (Jetson TX1) corre Ubuntu 18.04 / ROS1 Melodic (EOL), lo cual violaría el baseline ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi).

**Solución Aplicada:**
- Compute principal: Raspberry Pi 4 o 5 corriendo Ubuntu 22.04 LTS + ROS 2 LTS (evaluación entre Humble y Jazzy según versión de RPi).
- Capa de control y potencia: ESP32 con micro-ROS para control PWM de tracción, lectura analógica/I2C de sensores y actuación del tornillo sinfín.

**Lección Aprendida:** Validar la disponibilidad legal y la condición de propiedad de los equipos existentes antes de considerarlos en la arquitectura de un proyecto de competencia.

---

### [RD-003] 2026-11-24 — Fecha de campo oficial confirmada: 23 de abril de 2027

**Fase:** Inception (G0)  
**Tipo:** Planificación / Gestión de Cronograma  
**Severidad:** Mayor  

**Descripción:**  
La organización del reto confirmó que la prueba de campo y sustentación presencial se realizará el **23 de abril de 2027** en la sede Aduanilla de Paiba de la Universidad Distrital.

**Solución Aplicada:** Fijar el 23 de abril de 2027 como hito final TRL5.

---

### [RD-004] 2026-11-29 — Mecanismo de siembra: Perforador por Tornillo Sinfín Vertical (Auger Drill)

**Fase:** Inception (G0)  
**Tipo:** Decisión de Mecánica / Actuación  
**Severidad:** Crítico  

**Descripción:**  
Se seleccionó un sistema de perforación mediante tornillo sinfín vertical acoplado a una tolva dosificadora para la siembra de 3 semillas de maíz a 3 cm exactos de profundidad. Se descartó explícitamente el uso de un brazo robótico articulado.

**Causa Raíz / Justificación:**
1. **Direccionalidad del vector de fuerza:** La siembra es exclusivamente vertical hacia el suelo (eje Z-). Un brazo robótico de 3+ grados de libertad añade peso muerto, juego mecánico, holguras cinemáticas y tiempo de cálculo innecesario.
2. **Tiempo de ciclo en pista:** El reto impone un límite de <10 minutos para todo el circuito. El tornillo sinfín perfora, deposita la semilla y retrae en un solo movimiento lineal en segundos.
3. **Consumo energético y robustez:** Un motorreductor de torque para el sinfín y un servomotor de compuerta son sustancialmente más simples de controlar via micro-ROS y demandan menor corriente que servomotores dinámicos de brazo.

**Solución Aplicada:** Mecanismo vertical con guía lineal, motorreductor de barrena y dispensador rotativo indexado para 3 semillas.

---

### [RD-005] 2026-11-29 — Identidad del equipo y asignación de placa: "JJSS 7369"

**Fase:** Inception (G0)  
**Tipo:** Requerimiento Administrativo / Convocatoria  
**Severidad:** Normal  

**Descripción:**  
Se definió la placa oficial exigida por la convocatoria bajo la regla "4 letras + 4 dígitos no consecutivos".

**Definición:**
- **Placa:** `JJSS 7369` (Iniciales de los cuatro integrantes: Juan Diego, Juan José, Juan Sebastián y Sebastián; dígitos representativos del equipo 7, 3, 6, 9).
- **Equipo oficial:**
  - Sebastián (Líder)
  - Juan Diego (Electrónica / Red)
  - Juan José (Mecánica / Potencia)
  - Juan Sebastián (Software Base / Dashboard)

---

### [RD-006] 2026-11-30 — Toolchain y pipeline de procesamiento CAD/3D para modelado URDF y simulación en ROS 2

**Fase:** Elaboration (Sprint 2.1 — Mecánica y Modelado 3D)  
**Tipo:** Decisión de Arquitectura / Tooling  
**Severidad:** Media  

**Descripción:**  
Se estandarizó la cadena de herramientas de software para el análisis, diagnóstico, extracción de propiedades físicas (inercia, masa, centro de masa) y renderizado de componentes mecánicos del rover en entorno Linux aislado (`.venv`).

**Toolchain adoptado:**
1. **Librerías principales:** `trimesh`, `numpy-stl`, y `gmsh` (kernel OpenCASCADE) instalados en `.venv`.
2. **Estrategia de formatos:**
   - **STL:** Uso prioritario para mallas de visualización (`<visual>`) y mallas simplificadas de colisión (`<collision>`) en URDF/Gazebo.
   - **STEP (AP214):** Formato universal de intercambio CAD (B-Rep). Procesado con OpenCASCADE para tessellation automática y cálculo dimensional.
   - **SLDASM / SLDPRT (SolidWorks):** Al ser formatos binarios propietarios (Dassault Systèmes), la regla de arquitectura exige exportar desde SolidWorks hacia STEP o STL antes de su integración a los paquetes de ROS 2.
3. **Mecanismo de mitigación y auto-sanitización:**
   Se implementó un pre-filtro que detecta y remueve dinámicamente bloques de ceros iniciales (`\x00` padding) generados por anomalías de disco o transferencias binarias.
4. **Inspección visual interactiva:**
   Generación de reportes automáticos multi-vista en PNG (`docs/media/renders_3d/`) y visor 3D interactivo en navegador (`docs/media/visor_3d.html` con Three.js).

**Acción Preventiva:**
Todo cálculo inercial debe parametrizarse con la densidad del material correspondiente (PLA: 1.25 g/cm³, Aluminio 6061: 2.70 g/cm³, Acero: 7.85 g/cm³).

---

### [RD-007] 2026-12-04 — Corrección de línea base: placa oficial actualizada de "JJSS 7369" a "YODA 6379" (supera RD-005)

**Fase:** Elaboration (G1) — Hallazgo de auditoría de trazabilidad  
**Tipo:** Corrección de Línea Base / Gestión de Configuración  
**Severidad:** Mayor  

**Descripción:**  
Durante la auditoría del repositorio contra la metodología robotic-rup se detectó que el equipo ya venía usando "YODA 6379" en los entregables oficiales de inscripción (`paquete_inscripcion.md`, `cdr_presentacion.md`, `paper_ieee_borrador.md`, `bom_preliminar.md`, `diseno_mecanismo_siembra.md`, `topologia_electrica_potencia.md`, `analisis_morfologico_locomocion.md`), mientras que los 4 documentos canónicos (`contexto_funcional.md`, `documentacion_arquitectura.md`, `registro_decisiones.md`, `reglas_arquitectura.md`) seguían fijando "JJSS 7369" como línea base aprobada de G0 (RD-005). Esto rompía RA-03 (Single Source of Truth).

**Causa Raíz:** El cambio de placa se decidió y aplicó en los entregables de convocatoria sin propagarse a los documentos canónicos ni registrarse como decisión formal.

**Solución Aplicada:**  
- Placa oficial vigente: `YODA 6379`.
- Se actualizaron encabezados y referencias de placa en `contexto_funcional.md` (v1.1.0), `documentacion_arquitectura.md`, `reglas_arquitectura.md` y `fases_desarrollo.md`.
- RD-005 se conserva sin modificar como registro histórico de la decisión original; este RD-007 la supera formalmente.

**Lección Aprendida:** Todo cambio de identificador/línea base debe propagarse el mismo día a los 6 documentos canónicos y registrarse aquí antes de generar entregables derivados (BOM, CDR, paper), no después.

**Acción Preventiva:** Antes de cerrar cualquier entregable de convocatoria, verificar con `grep` el nombre/placa en los 6 documentos canónicos y en los entregables; si no coinciden, bloquear el entregable hasta sincronizar.

---

### [RD-008] 2026-12-04 — Propuesta de locomoción por oruga adaptativa (simplificada): DECISIÓN ABIERTA — hueco de contexto identificado

**Fase:** Elaboration (G1) — Riesgo técnico mayor, NO cerrado  
**Tipo:** Decisión de Mecánica / Locomoción (pendiente)  
**Severidad:** Crítica (bloquea cierre de G1 en el eje de locomoción)  

**Descripción:**  
El equipo (Sebastián, junto con el resto del equipo y el mentor Ferney) propone, en conversación externa al repositorio, reemplazar la línea base de locomoción (ruedas de goma convencionales, ver `bom_preliminar.md` ítems M-01/M-02 y `documentacion_arquitectura.md` §2) por un sistema de **oruga adaptativa simplificada**, cuya huella de contacto pueda variarse para abarcar más o menos superficie según el terreno.

Esto contradice directamente la conclusión de `analisis_morfologico_locomocion.md` (mismo Gate G1), que evaluó "Oruga Adaptativa (Con Flippers)" y la descartó explícitamente: *"Requiere mínimo 4 motorreductores adicionales... añade un riesgo de fallo mecánico inaceptable para una carrera de 6 metros"* (calificación ponderada 2.53/5.0, la más baja de las 5 alternativas comparadas).

**Resultado del grilling (auditoría robotic-rup, 2026-12-04):**
1. Se preguntó qué cambió respecto al análisis que descartó la oruga adaptativa. Respuesta del equipo: el análisis no consideró una versión simplificada con menos motores/grados de libertad.
2. Se pidió especificar esos grados de libertad y el/los actuador(es) concretos de la versión simplificada. Respuesta del equipo: **no se pudo especificar** ("no tengo idea de cómo ver eso o argumentar eso").
3. Se preguntó por el margen de cronograma. Respuesta del equipo: "tenemos margen suficiente, ya tenemos referencias/diseño de partida".

**Inconsistencia detectada:** Las respuestas (1) y (3) afirman que existe una versión simplificada con diseño de partida, pero (2) muestra que ningún grado de libertad, actuador o presupuesto de masa de esa versión puede nombrarse hoy. Esto es un **hueco de contexto real**, no una decisión de arquitectura lista para aprobar.

**Causa Raíz:** La propuesta se originó en una conversación de equipo (con Ferney) fuera del flujo documental, y nunca pasó por el mismo marco comparativo cuantitativo que sí se aplicó a las otras 5 alternativas en `analisis_morfologico_locomocion.md`.

**Estado:** ABIERTA. No se modifica `documentacion_arquitectura.md` ni `bom_preliminar.md`. La línea base vigente de locomoción sigue siendo ruedas de goma convencionales (M-01/M-02) hasta que esta decisión se cierre formalmente.

**Acción Requerida antes de cerrar (Gate G1, eje locomoción):**
1. Producir una ficha técnica mínima de la "oruga adaptativa simplificada": qué parte de la huella varía (ancho de vía, longitud de contacto, ángulo de flippers, u otra), cuántos actuadores nuevos añade frente a la línea base de ruedas, y el incremento de masa/consumo estimado.
2. Repetir la matriz comparativa de `analisis_morfologico_locomocion.md` incluyendo esta variante simplificada como 6ª alternativa, con los mismos criterios y pesos ya usados (no inventar una tabla nueva ad hoc).
3. Validar con Ferney el argumento técnico por escrito (no solo verbal) y anexarlo como fuente en este registro.
4. Solo si la variante simplificada supera a la rueda convencional y a la rueda compliant TPU en la matriz, se promueve a RD-009 (decisión cerrada) y se actualizan `documentacion_arquitectura.md` y `bom_preliminar.md` en el mismo commit.

**Workspace de verificación adversarial (`cogentic-prove-verify`):** inicializado en `verificacion/RD-008_locomocion_oruga_adaptativa/` (2026-12-04). Contiene `literature.md` con el corpus interno ya verificado ([R1]-[R4]: análisis morfológico, BOM, arquitectura, convocatoria oficial), `ledger.md` con los 3 callejones ya descartados en `analisis_morfologico_locomocion.md` (llantas normales, oruga continua convencional, oruga con flippers completa) precargados para no revisitarlos, y `directions.md` con las 3 direcciones pre-planificadas (D1 presupuesto de masa/potencia, D2 matriz comparativa extendida, D3 riesgo de fallo vs. callejón ya descartado) para la Ronda 1. El run permanece en ronda 0 ("open", sin provers despachados) hasta que se cumpla la Acción Requerida 1 de este RD-008 — despachar provers antes de tener la ficha técnica produciría borradores sobre una afirmación sin objeto, lo que la skill prohíbe.

**Lección Aprendida:** Las decisiones de arquitectura discutidas verbalmente con mentores externos deben pasar por el mismo rigor comparativo que las que ya están en los documentos antes de tratarse como "decididas" — de lo contrario el registro de decisiones pierde su función de huella auditable.

---

### [RD-009] 2026-12-04 — Corrección de liderazgo + hallazgos de verificación contra la fuente normativa oficial (aesscolombia.blogspot.com/p/rover-2027.html)

**Fase:** Elaboration (G1) — Corrección de línea base + riesgos de cumplimiento normativo  
**Tipo:** Corrección de Gobernanza / Verificación de Fuente Primaria  
**Severidad:** Crítica (varias fechas y cotas de la convocatoria oficial no coinciden con la línea base documentada)  

**Descripción:**  
1. **Corrección de liderazgo:** Sebastián NO es el líder del proyecto. El liderazgo completo corresponde a Ferney. El resto del equipo (Sebastián, Juan Diego, Juan José, Juan Sebastián) opera en rango igual; los cargos se distribuirán formalmente más adelante según avance el proyecto. Se corrigieron las referencias a "Sebastián (Líder)" en `contexto_funcional.md`, `documentacion_arquitectura.md` y `fases_desarrollo.md`.
   - **Confirmado por el equipo (2026-12-04):** Ferney NO se inscribe en el formulario AESS (los profesores/mentores no pueden figurar como expositores). Los 4 nombres oficiales ante AESS siguen siendo Sebastián, Juan Diego, Juan José y Juan Sebastián — uno de ellos deberá figurar como "líder" puramente administrativo en el formulario (pendiente de decidir cuál, es una formalidad de inscripción, no refleja liderazgo técnico real). El liderazgo técnico/real del proyecto es de Ferney como mentor del semillero.
   - **Dato adicional:** el equipo de "backstage" del semillero que participa en el desarrollo es más grande (~11-12 personas a la fecha), pero solo los 4 nombres anteriores figuran oficialmente ante AESS. Esto no estaba documentado en `contexto_funcional.md` — se recomienda añadir una nota de "equipo ampliado / colaboradores del semillero" distinta del roster oficial de 4, para no perder el crédito de quienes contribuyen sin figurar en el formulario.

2. **Verificación directa de la fuente normativa (2026-12-04):** Se extrajo el texto completo de la página oficial vigente del Reto ROVER 2027 y se comparó contra la línea base documental. Se encontraron las siguientes discrepancias:

   a. **Fecha de cierre de inscripción de expositores:** La convocatoria oficial vigente dice **15 de febrero de 2027** (Sección IV nota y Sección XI). La línea base del proyecto (`contexto_funcional.md`) tiene **15 de diciembre de 2026**. **Aclaración del equipo (2026-12-04):** el 15 de febrero corresponde a la entrega de documentos e información específica y detallada de los 4 integrantes oficiales (formulario completo), no necesariamente al primer registro de intención/placa. Aun así, como la página no distingue explícitamente dos momentos de inscripción, se mantiene como pendiente de confirmación escrita con el organizador para no arriesgar el cumplimiento de plazo — se usa 15-feb-2027 como fecha de trabajo más conservadora mientras se confirma.

   b. **Fecha de entrega de CDR + Paper IEEE + BOM (Fase I / TRL3):** La convocatoria oficial liga esta entrega al mismo plazo de **15 de febrero de 2027** ("Plazo de entrega de documentos de exposición: 15 de febrero de 2027"). La línea base del proyecto tiene **30 de enero de 2027**. Se adopta 15-feb-2027 como fecha de trabajo (más conservadora que mantener una fecha de convocatoria desactualizada), sujeta a confirmación.

   c. **Fecha/lugar del evento presencial:** La convocatoria oficial es internamente ambigua: el párrafo introductorio dice "el 23 de abril de 2027 (12 de marzo de 2027)" y la Sección II dice explícitamente "El rover debe presentarse en el evento, el día viernes **12 de marzo de 2027**, de 8 AM a 1 PM". La línea base del proyecto fija el hito final (TRL5, prueba de campo) en **23 de abril de 2027**. No es seguro cuál de las dos fechas es la vigente, ni si son dos eventos distintos (presentación vs. prueba de campo final) o un error de la página. **Requiere aclaración directa con el organizador** (german.cabuya@ieee.org / gcabuyap@udistrital.edu.co) antes de fijar el cronograma de Construction/Transition.

   d. **Dimensión de la pista de pruebas:** La Sección II (Términos de Referencia Técnicos) dice pista de "aproximadamente 1 m x 6 m". La Sección VIII (Fase III / TRL5) dice "pista de pruebas físicas (pista de 3 x 6 m, aproximadamente)". La línea base del proyecto usa 1 x 6 m en todos los documentos. Misma ambigüedad de fuente — requiere aclaración con el organizador.

   e. **Locomoción — dato favorable:** La convocatoria oficial dice explícitamente "Locomoción: Libre elección (**ruedas, orugas, arácnidos**)". Esto respalda que una solución de oruga (RD-008) es completamente válida ante la rúbrica; no hay restricción normativa en contra. No resuelve, sin embargo, el hueco de contexto mecánico de RD-008 (diseño concreto pendiente).

   f. **Entregable de video — posible duplicidad no resuelta:** La rúbrica oficial (18 pts, "Sustentación Económica y Académica") exige un "video de presentación de 2 minutos (YouTube)" como entregable de esa sección. Separadamente, la Fase II (TRL4) exige un "video demostrativo (máximo 2 minutos)" de tracción/telemetría/calibración, titulado "ROVER 2027 - ROVER XXXX". No está claro si es el mismo video reutilizado o dos videos distintos con propósitos diferentes. `fases_desarrollo.md` solo documenta uno (Gate G2, 20-mar-2027). Requiere aclaración.

   g. **Categorías de competencia:** La agenda oficial del evento referencia categorías "Papagayos" y "Cóndores" (y "Águilas" en la convocatoria ROVER 2024 precedente). **Memoria no confirmada del equipo (2026-12-04):** posiblemente "Águilas", ya que la mayoría de integrantes está en 5º semestre o superior (las categorías del reto suelen correlacionarse con nivel académico/semestre). No confirmado — pendiente de verificar con el organizador antes de usarlo en cualquier entregable oficial.

**Causa Raíz:** La línea base documental se generó a partir de una lectura de la convocatoria en un momento anterior a sus actualizaciones de fecha (oct/nov 2026) y nunca se revalidó contra el documento vigente antes de fijar fechas de gates (G1/G2/G3) y cronograma de `fases_desarrollo.md`.

**Estado:** ABIERTO. No se modifican las fechas en `fases_desarrollo.md`/`contexto_funcional.md` todavía — se requiere primero resolver las ambigüedades (c) y (d) directamente con el organizador antes de reescribir el cronograma, para no reemplazar una fecha incorrecta por otra igualmente incierta.

**Acción Requerida:**
1. Confirmar con Ferney el rol formal de inscripción (líder vs. mentor externo) antes de llenar el formulario AESS.
2. Escribir a german.cabuya@ieee.org / gcabuyap@udistrital.edu.co solicitando aclaración escrita de: fecha de cierre de inscripción, fecha de entrega de CDR/Paper/BOM, fecha del evento presencial (12-mar vs 23-abr), dimensión real de la pista (1x6 vs 3x6 m), y si el video de sustentación (18 pts) es el mismo que el video demostrativo de TRL4.
3. Una vez haya respuesta oficial, actualizar `contexto_funcional.md` y `fases_desarrollo.md` en el mismo commit y cerrar este RD-009 referenciando la fuente (correo o actualización de la página) con fecha.

**Lección Aprendida:** Una fuente normativa externa (blog de la convocatoria) no es estática; debe revalidarse contra el documento vigente antes de cada gate, no solo una vez al inicio del proyecto (Inception). Las convocatorias institucionales cambian fechas sin aviso directo al equipo.

---

### [RD-010] 2026-12-04 — Verificación directa de los formularios oficiales de Google (expositores y visitantes): fechas y categoría corregidas

**Fase:** Elaboration (G1) — Cierre parcial de RD-009  
**Tipo:** Corrección de Línea Base / Verificación de Fuente Primaria  
**Severidad:** Mayor  

**Descripción:**  
Se accedió directamente a la portada pública del blog (aesscolombia.blogspot.com, entrada publicada vigente al 2026-12-04), al formulario oficial de EXPOSITORES y al formulario de VISITANTES:
- Portada pública: confirma de forma limpia, sin mencionar diciembre ni marzo en absoluto: "Reto de Innovación ROVER 2027, el viernes 23 de abril de 2027... Inscripciones hasta el 15 de febrero de 2027."
- Formulario de EXPOSITORES (equipos): confirma "Inscripción gratuita hasta el 15 de febrero de 2027", y que ese único formulario recoge en un solo paso: correo, placa (ID del rover), abstract (90 palabras), descripción general (120 palabras), nombre del grupo/semillero, documento de identidad del líder (un solo campo, singular), categoría (Águilas/Cóndores/Papagayos) e institución.
- Formulario de VISITANTES (distinto del de expositores, URL diferente): confirma el evento presencial "el día viernes 23 de abril de 2027, 7:50 AM a 1:10 PM" en la sede Aduanilla de Paiba.

**Confirmación triangulada (3 fuentes independientes, alta confianza):** 15-feb-2027 (inscripción) y 23-abr-2027 (evento) son las fechas vigentes. La fecha "15 de diciembre de 2026" que manejaba el equipo originalmente quedó obsoleta por una actualización posterior de la convocatoria (entre oct y nov de 2026) y ya no aparece en ninguna de las 3 fuentes revisadas — no hay ambigüedad real en estos dos puntos, quedan CERRADOS.

**Hallazgos aplicados:**
1. **Fecha de inscripción de expositores:** confirmada en **15 de febrero de 2027** (no 15-dic-2026). Corregido en `contexto_funcional.md`.
2. **Categoría del equipo:** el formulario define exactamente "Águilas: 8°-10° semestre y posgrados; Cóndores: 1°-7° semestre, técnicos/tecnológicos/escuelas militares; Papagayos: educación media." La hipótesis previa del equipo ("Águilas" por tener integrantes de 5° semestre o más) es **incorrecta** bajo esta definición: 5° semestre cae en el rango de Cóndores (1°-7°), no de Águilas (8°-10°). Se corrige la categoría tentativa a **"Cóndores"**, sujeta a verificar la composición exacta de semestres del equipo antes de enviar el formulario.
3. **Evento presencial:** confirmado 23 de abril de 2027, 7:50 AM-1:10 PM. Se mantiene como hito final TRL5 (RD-003).
4. **Líder único en el formulario:** el campo "Documento de Identidad del Líder" es singular — confirma que el equipo debe designar formalmente a UNO de los 4 estudiantes como líder administrativo del formulario antes del 15-feb-2027. Esta es una decisión interna del equipo (no depende de AESS) y sigue pendiente (ver RD-009).

**Lo que sigue genuinamente sin resolver (pendiente de respuesta escrita de AESS — correo enviado, ver `docs/entregables/correo_aclaracion_aess.md`):**
- Dimensión real de la pista de pruebas (1 m x 6 m vs. 3 m x 6 m — ambas cifras aparecen en la página oficial, sin una tercera fuente que las desempate).
- Si "12 de marzo de 2027, 8 AM-1 PM" (Sección II) es una actividad de presentación previa distinta del evento final del 23 de abril, o es texto desactualizado. No se pudo inspeccionar la segunda página del formulario de expositores (datos de los 3 integrantes restantes) sin diligenciar campos obligatorios con datos reales; revisar directamente al momento de inscribirse.

**Retirado de la lista de preguntas a AESS (ya resueltos sin necesidad de correo):**
- Fecha de inscripción/entrega de documentos: 15-feb-2027, triple-confirmado (portada, convocatoria, formulario). La Sección VIII liga explícitamente "documentos de exposición" (CDR/Paper/BOM) a esa misma fecha — no es una pregunta nueva, es lectura directa del texto.
- Categoría del equipo: "Cóndores" es la categoría correcta por definición textual del propio formulario (no es algo que AESS deba confirmar, es una regla ya publicada).
- Duplicidad del video (18 pts vs. TRL4): se deja fuera del correo por ahora a petición del equipo (no es la duda más urgente); si al preparar los entregables de Elaboration sigue sin estar claro, se puede retomar en un correo de seguimiento.

**Estado:** PARCIALMENTE CERRADO. Fechas de inscripción/evento: CERRADAS (3 fuentes). Categoría: CERRADA (regla textual). Pendiente real y único: dimensión de pista + fecha marzo-vs-abril de la Sección II — correo de aclaración ya redactado en `docs/entregables/correo_aclaracion_aess.md`, a la espera de que el equipo lo envíe desde el correo institucional.

**Lección Aprendida:** Los formularios de inscripción de Google suelen contener la definición operativa más precisa y menos ambigua que el texto libre de la convocatoria (ej. rangos exactos de semestre por categoría) — deben revisarse directamente, no solo inferirse del blog.

---

### [RD-011] 2026-12-04 — Institución de origen del equipo: Semillero de Robótica, Universidad Autónoma de Occidente (Cali) — riesgo logístico de desplazamiento identificado

**Fase:** Elaboration (G1) — Corrección de línea base + riesgo nuevo identificado  
**Tipo:** Corrección de Contexto / Riesgo de Gestión de Proyecto  
**Severidad:** Mayor  

**Descripción:**  
`contexto_funcional.md` nunca documentó la institución de origen real del equipo. Solo mencionaba a la Universidad Distrital Francisco José de Caldas, que es la entidad **convocante** (organizadora, sede en Bogotá), no la institución a la que pertenece el equipo. Se corrige: el equipo pertenece al **Semillero de Robótica de la Universidad Autónoma de Occidente (UAO), Cali, Valle del Cauca**.

**Riesgo nuevo identificado:** La convocatoria oficial (Sección VII, "Justificación y Enfoque de Innovación Abierta") describe explícitamente un "modelo híbrido y multirregional, permitiendo la participación de nodos regionales mediante simulación virtual previa y telemetría descentralizada (ejemplo, Universidad Nacional Abierta y a Distancia -UNAD)". Esto sugiere que la convocatoria contempla equipos de regiones distintas a Bogotá, pero **no queda claro en ningún documento revisado si la prueba de campo final del 23 de abril de 2027 admite participación remota/híbrida, o si es obligatorio el desplazamiento físico del rover y del equipo a la sede Aduanilla de Paiba, Bogotá.** Para un equipo de Cali esto es una decisión logística y presupuestal mayor (transporte del rover armado, viáticos del equipo) que no está en `fases_desarrollo.md` ni en el BOM.

**Estado:** ABIERTO — pregunta ya incluida en el correo de aclaración (`docs/entregables/correo_aclaracion_aess.md`, punto 3), a la espera de respuesta escrita de AESS. El equipo confirmó que, si la modalidad presencial resulta obligatoria, asumen el desplazamiento Cali-Bogotá; la pregunta se hace de todas formas para no asumir sin verificar si existe la modalidad híbrida/remota que la convocatoria menciona para nodos regionales.

**Acción Requerida:**
1. ~~Decidir con el equipo si el desplazamiento Cali-Bogotá para el 23-abr-2027 ya está presupuestado/planeado, o si se necesita preguntar a AESS por la modalidad híbrida.~~ Resuelto: se pregunta a AESS y, si la respuesta exige presencialidad, el equipo viaja.
2. Si se confirma desplazamiento físico, añadir una línea de presupuesto de transporte/logística en `bom_preliminar.md` (hoy el BOM solo cubre componentes del rover, no logística de equipo).

**Lección Aprendida:** La institución de origen del equipo y la entidad organizadora del evento son datos distintos que deben documentarse por separado desde Inception — confundirlos oculta riesgos logísticos reales (desplazamiento, presupuesto de viaje) que no aparecen en ningún BOM ni cronograma si no se nombran explícitamente.

---

## Estadísticas

| Métrica | Valor |
|---------|-------|
| Total entradas | 11 |
| Errores críticos | 0 |
| Decisiones de arquitectura cerradas | 8 (RD-001 a RD-007, RD-010 parcial) |
| Decisiones abiertas / huecos de contexto | 3 (RD-008 — locomoción; RD-009 — pista y fecha marzo/abril; RD-011 — logística Cali-Bogotá) |
| Fase actual | Elaboration (G1) — pendiente cierre; bloqueado por RD-008, RD-009 y RD-011 |
| Última actualización | 2026-12-04 |
