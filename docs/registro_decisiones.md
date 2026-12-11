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

### [RD-008 bis] 2026-12-10 — Segunda ronda de grilling sobre RD-008: propuesta VGSTR (Variable Geometry Single-Tracked Robot) — hueco de actuadores cerrado, pero contradicción detectada con la matriz ya existente

**Fase:** Elaboration (G1) — Continuación de RD-008, sigue SIN cerrarse
**Tipo:** Decisión de Mecánica / Locomoción (pendiente, segunda ronda de grilling)
**Severidad:** Crítica (misma que RD-008 original — bloquea Oleada 2 de `ruta_accion_cumplimiento_rf.md`, fabricación de REQ-01)

**Descripción:**
El equipo (Sebastián) propuso una variante concreta de oruga: **VGSTR (Variable Geometry Single-Tracked Robot)**. Se verificó que es una categoría real y documentada en literatura robótica (VGSTV — Variable Geometry Single-Tracked Vehicle: una sola oruga por lado montada sobre un bastidor articulado/actuado que cambia la forma del lazo de la oruga para trepar obstáculos; usada en robots de rescate y UGV todo-terreno desde ~2008). Esto resuelve el déficit conceptual original de RD-008 (la propuesta ya no es un nombre sin sustento técnico).

**Resultado del grilling (aplicando la skill `grill-me`, 2026-12-10):**
1. **Conteo de actuadores (pregunta directa):** el equipo especificó **1 motor de tracción + 2 motores de pivote por lado = 6 motores en total** (2 de tracción + 4 de pivote de geometría).
2. **Diseño de partida:** el equipo confirmó que **no existe un CAD/paper/kit concreto a adaptar** — es un diseño propio desde cero, solo inspirado en el concepto VGSTR de la literatura.
3. **Margen de cronograma:** el equipo afirmó que el plazo del 2027-01-20 (ya fijado en `ruta_accion_cumplimiento_rf.md` para el ensayo de banco TP-01 de REQ-01) es alcanzable, sin consultar antes con el subequipo mecánico (la opción de "hay que estimarlo primero" estaba disponible y no se eligió).

**Contradicción detectada (cruce de respuestas contra el documento ya existente, no inventada):**
`analisis_morfologico_locomocion.md` descartó "Oruga Adaptativa (Con Flippers)" explícitamente por requerir *"mínimo 4 motorreductores adicionales... riesgo de fallo mecánico inaceptable para una carrera de 6 metros"* (calificación 2.53/5.0, la más baja de 5 alternativas). La especificación del VGSTR dada por el equipo —4 motores de pivote NUEVOS frente a la línea base de ruedas— es numéricamente **idéntica** al criterio que causó ese descarte. No es una variante con menos grados de libertad que supere el análisis previo; es, en conteo de actuadores nuevos, el mismo perfil de riesgo ya evaluado y rechazado, con una categoría de nombre distinto y sin un diseño de referencia propio que la respalde.

**Causa Raíz:** El nombre académico (VGSTR) aporta validez conceptual al mecanismo en general, pero no reduce por sí solo el número de actuadores ni el riesgo mecánico que la matriz ya cuantificó para ese número de actuadores en esta pista específica (6 m, <10 min, fabricación propia sin diseño de referencia).

**Estado:** RD-008 **SIGUE ABIERTO**. No se cierra como RD-014 ni se modifica `documentacion_arquitectura.md`/`bom_preliminar.md`/`contexto_funcional.md`. La línea base vigente de locomoción sigue siendo ruedas de goma convencionales (M-01/M-02) hasta que esta decisión se cierre formalmente, igual que en RD-008 original.

**Acción Requerida (hereda y concreta las 4 acciones de RD-008, ahora con datos reales):**
1. Repetir la matriz comparativa de `analisis_morfologico_locomocion.md` incluyendo el VGSTR como 6ª alternativa **con los números reales ya obtenidos** (6 motores, 4 nuevos de pivote, sin diseño de referencia) — no con una versión optimista hipotética. Si al aplicar los mismos criterios y pesos el VGSTR puntúa igual o peor que "Oruga Adaptativa (Con Flippers)" (2.53/5.0), la propuesta queda formalmente descartada por el propio marco comparativo del equipo, no por veto del orquestador.
2. Antes de comprometer el plazo del 2027-01-20, validar la estimación de cronograma con el subequipo mecánico explícitamente (Juan José), no solo con la afirmación verbal ya registrada aquí.
3. Si el equipo decide seguir adelante con el VGSTR pese al punto 1, debe producirse una justificación escrita explicando por qué el mismo número de actuadores que causó el descarte de la alternativa anterior no representa el mismo riesgo en esta variante — no basta con el cambio de nombre.
4. Validar con Ferney por escrito (no solo verbal), igual que exigía RD-008 original.

**Lección Aprendida:** Nombrar una propuesta con una categoría académica real resuelve el déficit de "no sé cómo especificar esto", pero no exime de repetir el comparativo cuantitativo cuando los parámetros concretos (conteo de actuadores) resultan ser los mismos que ya fueron evaluados y rechazados — la skill `grill-me` existe precisamente para detectar esto por cruce de respuestas, no para aceptar la respuesta más reciente como la más informada.

---

### [RD-014] 2026-12-10 — Cierre de RD-008/RD-008 bis: VGSTR adoptado como línea base de locomoción por mandato directo del equipo (riesgo conocido, aceptado explícitamente, no resuelto por victoria en la matriz)

**Fase:** Elaboration (G1) — Cierre de decisión bloqueante, instruido directamente por el equipo (Sebastián: "lo que te estoy contando ahora es lo que tenemos y lo que se ha hablado con el equipo")
**Tipo:** Cierre de Decisión de Arquitectura / Mecánica y Locomoción
**Severidad:** Crítica (desbloquea Oleada 2 de `ruta_accion_cumplimiento_rf.md`; reemplaza la línea base de ruedas de M-01/M-02 de `bom_preliminar.md` y el "PROPUESTA GANADORA" de rueda compliant TPU de `analisis_morfologico_locomocion.md`)

**Descripción:**
El equipo confirmó, fuera del repositorio pero con autoridad directa sobre la decisión, que la locomoción del rover **sí será un VGSTR (Variable Geometry Single-Tracked Robot)**: una oruga por lado montada sobre un bastidor articulado, con **6 motores en total (1 de tracción + 2 de pivote de geometría, por lado)**, diseño propio desde cero inspirado en la categoría de literatura VGSTV. Esta instrucción se da de forma explícita como la posición real del equipo, no como una propuesta a seguir evaluando.

**Lo que esto cierra formalmente:**
1. **RD-008** (2026-12-04, oruga adaptativa simplificada, abierta) — CERRADA.
2. **RD-008 bis** (2026-12-10, segunda ronda de grilling, que detectó que el conteo de actuadores del VGSTR es idéntico al de "Oruga Adaptativa con Flippers" ya descartada en `analisis_morfologico_locomocion.md` con 2.53/5.0) — CERRADA.
3. La línea base de locomoción vigente deja de ser "ruedas de goma convencionales (M-01/M-02)" y pasa a ser **VGSTR**.

**Riesgo conocido que se acepta explícitamente (no se oculta ni se resuelve, se documenta):**
El equipo adopta el VGSTR **por mandato directo, no porque haya superado la matriz comparativa cuantitativa** de `analisis_morfologico_locomocion.md`. Esa matriz, con los mismos criterios y pesos, seguía dando como óptima a la rueda compliant TPU (4.69/5.0) y calificaba con 2.53/5.0 (la más baja de las 5 alternativas) exactamente el perfil de actuadores (4 motorreductores adicionales de articulación) que el VGSTR replica. No se recalcula un puntaje nuevo para el VGSTR porque hacerlo sin un modelo de masa/consumo/fallo real sería inventar un dato técnico que no existe — se registra en cambio que la decisión se tomó por autoridad del equipo (Ferney + los 4 integrantes), aceptando el riesgo mecánico ya documentado en RD-008 bis, no por haberlo mitigado.

**Causa Raíz:** Decisión de alcance/diseño del equipo, confirmada explícitamente (2026-12-10): el equipo busca deliberadamente evitar una solución "cotidiana" que varios equipos de la convocatoria puedan presentar por igual (p. ej. ruedas todo-terreno o incluso la rueda compliant TPU, que aunque innovadora en materiales sigue siendo conceptualmente una rueda). El VGSTR se elige por su valor diferenciador ante el jurado (Sustentación y Documentación, 18 pts; también pesa en "Puntaje Innovación Rúbrica" de la matriz), aceptando a cambio el riesgo mecánico ya cuantificado en esa misma matriz para el perfil de 4 actuadores de pivote adicionales.

**Solución Aplicada (propagación a documentos canónicos, mismo commit que este RD-014):**
- `documentacion_arquitectura.md`: Capa 1 (ESP32) actualizada — tracción VGSTR (2 motores de tracción + 4 motores de pivote de geometría, 6 drivers/canales de potencia en total), reemplaza "Puente H (PWM motores DC con encoders de cuadratura)" genérico.
- `bom_preliminar.md`: sección 2.2 reemplazada — de M-01/M-02 (motores+ruedas) a ítems de VGSTR (motores de tracción por lado, servos/motores de pivote de geometría, oruga/banda y rodachines, drivers adicionales).
- `contexto_funcional.md`: F-01 actualizado con nota de VGSTR; §6 Supuestos actualizado con esta decisión.
- `analisis_morfologico_locomocion.md`: se añade nota de cierre indicando que el VGSTR fue adoptado por mandato del equipo y no por resultado de la matriz, preservando la matriz original sin alterar sus puntajes (no se inventa una 6ª fila con puntaje ficticio).
- `reglas_arquitectura.md`: se añade RA-08 (redundancia de límites de carrera en los actuadores de pivote), como mitigación mínima exigible dado el riesgo mecánico ya documentado y aceptado.
- `requisitos_no_funcionales.md` y `ruta_accion_cumplimiento_rf.md`: actualizados para reflejar VGSTR como línea base cerrada (no bloqueo abierto) y detallar las actividades de Capa 1/Oleada 2 en consecuencia.

**Mitigación mínima exigida (no sustituye la validación en campo):** Dado que el riesgo mecánico de 4 actuadores de pivote nuevos en terreno de arena/piedra fue documentado y no refutado (RD-008 bis), se exige instrumentar cada actuador de pivote con su propio límite de carrera físico (RA-08) y probar el mecanismo completo en banco bajo las mismas condiciones de TP-01 antes de integrarlo al chasis definitivo — esto no es opcional porque sustituye la mitigación que la matriz comparativa habría exigido si el VGSTR hubiera entrado formalmente a competir en ella.

**Estado:** CERRADA. VGSTR es la línea base vigente de locomoción. El riesgo mecánico queda documentado como aceptado por el equipo, no como resuelto por análisis cuantitativo — si falla en banco (TP-01, plazo 2027-01-20 ya fijado), no hay matriz de respaldo preaprobada a la cual volver; habría que reabrir esta decisión desde cero con el tiempo de cronograma ya consumido.

**Lección Aprendida:** Un mandato directo del equipo es una decisión de arquitectura legítima y debe cerrarse como tal (no queda "abierta" indefinidamente esperando un comparativo que el equipo ya decidió no requerir) — pero el registro debe dejar explícito que el riesgo ya cuantificado por un análisis previo no desapareció, solo fue aceptado por una autoridad distinta a la del propio marco comparativo, y por una razón de diferenciación competitiva válida (no caer en lo que otros equipos también presentan), no por haber refutado el riesgo. Ocultar esa aceptación de riesgo detrás de un cierre silencioso sería peor que no cerrar la decisión.

**Acción Requerida:**
1. Instrumentar límite de carrera físico en cada uno de los 4 actuadores de pivote (RA-08) antes de la integración final.
2. Ejecutar TP-01 (banco) específicamente sobre el mecanismo de cambio de geometría, no solo sobre la tracción longitudinal, antes del 2027-01-20.
3. Si el VGSTR falla en banco, escalar de inmediato a Ferney con los datos de falla — no hay alternativa preaprobada lista para sustituirlo sin perder tiempo de cronograma.

---

### [RD-012] 2026-12-10 — Cambio de arquitectura de navegación: GPS-RTK autónomo + LiDAR de fusión de localización (supera parcialmente RD-001)

**Fase:** Elaboration (G1) — Cambio de línea base de navegación, instruido directamente por el equipo (Sebastián)
**Tipo:** Decisión de Arquitectura / Navegación y Percepción
**Severidad:** Crítica (reemplaza el modo de navegación fijado en RD-001 y el contenido de F-07 de `contexto_funcional.md`)

**Descripción:**
El equipo instruyó explícitamente tres decisiones de arquitectura de navegación que no estaban en ningún documento canónico (ni LiDAR ni GPS-RTK aparecían en `documentacion_arquitectura.md` ni en `bom_preliminar.md`):

1. **Navegación 100% autónoma, no semi-autónoma asistida.** El rover navega la pista completa sin teleoperación continua. El operador solo emite: (a) comando de inicio de misión y (b) parada de emergencia (E-STOP). Esto **supera** la parte de modo de navegación de RD-001 (que fijaba "semi-autónomo asistido") y el contenido de F-07 (`contexto_funcional.md`, "Navegación asistida (Semi-autónoma)... con parada de emergencia").
2. **Sensor primario de posición: GPS-RTK**, con corrección de **estación base RTK propia instalada en la pista** (enlace radio/WiFi local, baseline corto <50 m) — no se usa red NTRIP pública ni datos celulares.
3. **El LiDAR a bordo NO se usa para detección/evasión de obstáculos.** Su función es exclusivamente de **fusión de localización**: mejora de estimación de pose (scan matching / corrección de deriva) combinado con GPS-RTK, IMU y odometría de encoders. No existe ningún requisito ni nodo de evasión de obstáculos basado en LiDAR en este proyecto.

**Causa Raíz:** La pista oficial (1x6 m, terreno irregular) y el límite de <10 min de la rúbrica exigen navegación punto-a-punto autónoma y repetible; la navegación por odometría/IMU pura (RD-001) no da precisión absoluta de posición necesaria para georreferenciar lecturas ambientales (REQ-04) ni para repetir trayectorias entre ensayos. RTK con estación base corta ofrece precisión centimétrica sin depender de infraestructura externa (coherente con RA-01 "disponibilidad local" del BOM). El LiDAR se añade como sensor de corrección de pose porque el GPS-RTK puede perder "fix" por oclusión/multipath en terreno con piedras y porque el ciclo de siembra requiere pose estable durante la parada.

**Solución Aplicada (pendiente de propagar a los documentos canónicos en un commit posterior a este):**
- `documentacion_arquitectura.md`: añadir módulo GPS-RTK (receptor + radio de corrección) y LiDAR (2D, corto alcance) a la Capa 1/2, y un nodo de fusión de localización (`localization_fusion_node`, EKF/UKF: GPS-RTK + LiDAR + IMU + encoders) a la Capa 2. Actualizar diagrama y tabla de tópicos (`/gps/fix`, `/scan`, `/odom/filtered`).
- `contexto_funcional.md`: reescribir F-07 de "Navegación asistida (Semi-autónoma)" a "Navegación autónoma GPS-RTK" (operador solo inicia misión y controla E-STOP).
- `bom_preliminar.md`: añadir ítems de receptor GPS-RTK (rover) + estación base RTK (radio local) + módulo LiDAR 2D de corto alcance; no se añade ningún actuador de evasión.
- Este documento (`requisitos_no_funcionales.md`, nuevo) deriva sus RNF de navegación, precisión y disponibilidad de esta decisión.

**Estado:** DECISIÓN CERRADA EN SU ALCANCE (modo de navegación, fuente RTK, rol del LiDAR) — instruida y confirmada directamente por el equipo el 2026-12-10. **Pendiente de ejecución:** la propagación física a `documentacion_arquitectura.md`, `contexto_funcional.md` (F-07) y `bom_preliminar.md` sigue abierta como deuda documental (viola RA-03 hasta que se haga). No se cierra RD-001 por completo: su parte de stack ROS 2 LTS + Ubuntu 22.04 sigue vigente, solo se reemplaza el modo de navegación.

**Riesgo técnico no resuelto (heredado, requiere validación en campo):** RTK con estación base propia requiere línea de vista de cielo abierto para ambos receptores (rover y base) y un baseline estable <50 m; no está validado si la pista real (posiblemente bajo cubierta o con estructuras cercanas en Aduanilla de Paiba) permite "fix" RTK confiable. Esto debe verificarse con una prueba de campo temprana (Construction), no asumirse.

**Lección Aprendida:** Una instrucción directa del equipo en una sesión de trabajo (fuera del flujo de "propuesta → grilling → matriz comparativa" usado en RD-008) sigue siendo una decisión de arquitectura y debe registrarse con la misma causa raíz y riesgos explícitos, aunque no haya pasado por un comparativo formal — la ausencia de comparativo se documenta como tal, no se oculta.

**Acción Requerida:**
1. Propagar el cambio a `documentacion_arquitectura.md`, `contexto_funcional.md` (F-07) y `bom_preliminar.md` en un commit dedicado.
2. Definir y cotizar el hardware RTK (receptor rover + estación base + radio de corrección) y el LiDAR 2D corto alcance en `bom_preliminar.md`.
3. Diseñar el nodo `localization_fusion_node` (EKF/UKF) como parte de Elaboration (G1) antes de Construction.
4. Validar en campo (prueba temprana, no esperar a Transition) que la pista permite RTK "fix" estable con estación base de baseline corto.

---

### [RD-013] 2026-12-10 — Corrección de RD-012: el LiDAR se elimina del alcance del proyecto; fusión de localización solo GPS-RTK + IMU + odometría

**Fase:** Elaboration (G1) — Corrección de línea base técnica, instruida directamente por el equipo (Sebastián)
**Tipo:** Corrección de Arquitectura / Navegación y Percepción
**Severidad:** Crítica (modifica el nodo de fusión y los RNF de precisión/degradación definidos en RD-012)

**Descripción:**
El equipo confirmó que **no se monta LiDAR** en el rover bajo ninguna circunstancia. Esto corrige RD-012, que había introducido el LiDAR como sensor de fusión de localización (sin detección de obstáculos). Se elimina toda referencia a LiDAR en arquitectura y RNF.

**Impacto directo sobre RD-012:**
1. `localization_fusion_node` (EKF/UKF) queda definido como fusión de **solo tres fuentes: GPS-RTK + IMU + odometría de encoders**. Se elimina la entrada de `/scan` y el "scan matching" previstos en RD-012.
2. **El riesgo de pérdida de "fix" RTK aumenta respecto a RD-012.** Sin LiDAR como respaldo de corrección de deriva, la única fuente de posición durante una pérdida de "fix" es dead-reckoning puro (IMU + odometría), que drifta más rápido y sin corrección externa. El RNF de "degradación aceptable sin fix" (antes RNF-09 en v1.0.0 del documento de RNF) debe volverse **más conservador** (ventana de tolerancia más corta antes de forzar parada segura) que lo que RD-012 asumía con LiDAR disponible.
3. `bom_preliminar.md` **no debe incorporar ningún ítem de LiDAR** — la acción 2 de RD-012 ("cotizar LiDAR 2D corto alcance") queda anulada. Solo se mantiene la acción de cotizar el hardware GPS-RTK (receptor rover + estación base + radio de corrección).
4. El presupuesto de masa adicional (antes RNF-40, "GPS-RTK + LiDAR") se reduce a **solo GPS-RTK**.

**Causa Raíz:** Decisión de alcance del equipo — no se menciona justificación técnica adicional más allá de "no se le piensa montar"; se registra como decisión de alcance del proyecto, no como hallazgo técnico.

**Solución Aplicada:**
- Se reescribe `docs/requisitos_no_funcionales.md` (v2.0.0) eliminando toda referencia a LiDAR, reestructurado en RNF de Hardware y RNF de Software, y endureciendo el RNF de tolerancia a pérdida de "fix" RTK para reflejar la ausencia de respaldo LiDAR.
- RD-012 se conserva sin borrar como registro histórico de la decisión original (incluía LiDAR); este RD-013 lo corrige formalmente en la parte de LiDAR y queda como la versión vigente.
- Pendiente (deuda documental, igual que en RD-012): si en algún momento se redacta `documentacion_arquitectura.md`/`contexto_funcional.md` con el módulo de navegación GPS-RTK, debe hacerse ya sin ninguna mención de LiDAR.

**Riesgo técnico nuevo, explícito:** Sin LiDAR, el margen de tolerancia a pérdida de "fix" RTK es menor. Si el entorno de prueba (Aduanilla de Paiba) no garantiza cielo despejado, el rover tiene menos capacidad de sostener una pose confiable durante una pérdida de fix que en el diseño de RD-012. Este riesgo debe evaluarse en la validación de campo temprana ya exigida por RD-012 (Acción Requerida 4), con mayor urgencia que antes.

**Estado:** CERRADO en su alcance (eliminación de LiDAR confirmada por el equipo). Hereda de RD-012 la deuda documental pendiente (propagación a `documentacion_arquitectura.md`, `contexto_funcional.md` F-07, `bom_preliminar.md`) y la validación de campo de "fix" RTK, ahora con el riesgo de fallback agravado.

**Lección Aprendida:** Introducir un sensor nuevo en el documento de decisiones (RD-012) antes de que esté confirmado como parte física del BOM generó trabajo de reversión inmediato. Antes de fijar sensores en `registro_decisiones.md`/RNF, confirmar con el equipo si el componente va a fabricarse/comprarse o si es solo una hipótesis de diseño.

**Acción Requerida:**
1. Verificar que `docs/requisitos_no_funcionales.md` (v2.0.0) no contenga ninguna mención de LiDAR tras esta corrección.
2. Mantener la acción pendiente de RD-012 de propagar solo GPS-RTK (sin LiDAR) a `documentacion_arquitectura.md`, `contexto_funcional.md` (F-07) y `bom_preliminar.md`.
3. Incluir en la validación de campo temprana (Construction) una prueba específica de pérdida de "fix" RTK para medir la deriva real de IMU+odometría sin respaldo LiDAR y ajustar el umbral de parada segura con datos reales, no solo con el valor de diseño.

---

### [RD-015] 2026-12-10 — Propagación tardía de RD-010: fecha de inscripción corregida en `paquete_inscripcion.md`

**Fase:** Elaboration (G1) — Cierre de deuda documental menor
**Tipo:** Corrección Administrativa / Propagación de Decisión ya Cerrada
**Severidad:** Normal

**Descripción:** RD-010 (2026-12-04) ya había confirmado con 3 fuentes independientes que la fecha de inscripción de expositores es **15 de febrero de 2027**, no 15 de diciembre de 2026. Esa corrección nunca se propagó a `docs/entregables/paquete_inscripcion.md` (encabezado y checklist seguían con la fecha obsoleta).

**Solución Aplicada:** Corregida la fecha en `paquete_inscripcion.md` (línea de encabezado "Fecha límite de envío" y checklist final) a 15 de febrero de 2027.

**Estado:** CERRADO. No introduce información nueva, solo completa la propagación de RD-010.

---

### [RD-016] 2026-12-10 — Corrección mayor de RD-013/RD-014: existe un anteproyecto previo concreto (CAD + prototipo físico + componentes verificados) del VGSTR, desarrollado por Juan José (equipo) en curso universitario — no es "diseño propio desde cero"

**Fase:** Elaboration (G1) — Corrección de hallazgo de grilling, instruida por el equipo (Sebastián)
**Tipo:** Corrección Mayor de Trazabilidad Técnica / Hueco de Contexto Cerrado por Evidencia Real
**Severidad:** Crítica (corrige una afirmación central de RD-013/RD-014 y de RD-008 bis)

**Descripción:**
El equipo informó que la decisión de locomoción VGSTR no partió de cero: **Juan José Ruales Clavijo** (integrante del equipo YODA 6379, co-desarrollador de Diseño Mecánico/Chasis según `contexto_funcional.md` §5) desarrolló previamente, como anteproyecto del curso "Diseño Mecatrónico 1" (Universidad Autónoma de Occidente, 2026, profesor Jorge Andrés Cortés Muñoz), un sistema robótico de oruga de geometría variable para siembra de precisión. El anteproyecto está documentado en 3 entregas PDF en `hardware/Informacion_anteproyecto/`: Primera Entrega, Segunda Entrega e Informe Final de Diseño Mecatrónico 1.

**Esto corrige directamente una afirmación de RD-013 (segunda ronda de grilling):** "el equipo confirmó que no existe un CAD/paper/kit concreto a adaptar — es un diseño propio desde cero, solo inspirado en el concepto VGSTR de la literatura". Esa afirmación era incompleta: **sí existe un CAD concreto, un prototipo físico parcial ya construido y probado, y componentes electrónicos con especificaciones verificadas**, documentados con metodología formal (Ulrich & Eppinger: CVCA, QFD, SBCE, matrices de tamizaje y evaluación con 4 iteraciones).

**Hechos verificados del anteproyecto (extraídos directamente de los 3 PDF, no inferidos):**

1. **Concepto seleccionado (C1a+):** oruga única de geometría variable por lado (VGSTV — mismo acrónimo de literatura ya citado en RD-008 bis), sostenida por **dos soportes laterales articulados por lado**, con brazo SCARA + pinza de dedos blandos para siembra (conceptual, no construido), LiDAR para obstáculos/terreno, RTK-GPS + IMU para localización.
2. **Conteo de actuadores de locomoción (coincide exactamente con lo ya registrado en RD-013/RD-014):** cada media plataforma (un lado) lleva **3 motores** — 2 de geometría (en los extremos de los soportes articulados) + 1 de tracción (monta el piñón motriz). Total para el robot completo: **6 motores (2 tracción + 4 geometría)**. El número de actuadores que RD-008 bis identificó como "idéntico al perfil ya descartado" no cambia — pero ahora tiene una validación empírica parcial detrás, no es solo una cifra teórica.
3. **Prototipo físico construido (media plataforma, un lado, con 2 de los 3 motores — falta el de tracción):** se probó por separado (a) el recorrido angular de los soportes: **70° sin colisiones, con la tensión de la cadena conservada solo por geometría (sin resortes tensores)**, y (b) la medición de corriente con un sensor ACS712-20A. CAD muestra además 3 modos geométricos discretos: 50° externo, recto, 20° interno.
4. **Componentes electrónicos con especificaciones verificadas (no genéricas):** Motorreductor Pololu 150:1 37Dx73L 12V con encoder de 64 CPR (67 rpm y 0.2 A en vacío; bloqueo de 5.5 A y 49 kg·cm; eficiencia máxima 44% a 58 rpm); Driver BTS7960 (ya usado como línea base en nuestro BOM); Sensor de corriente ACS712-20A; Controlador **Arduino Mega** (no ESP32 — diferencia a resolver, ver Acción Requerida); Alimentación: placa BCPB4 (PS-BC12113) con 5 celdas 26650 en serie, 90-125 Wh, 21V a carga plena, salida regulada a 12V/9A (diferente de la línea base LiPo 3S de `bom_preliminar.md` P-01 — diferencia a resolver).
5. **Cálculos de ingeniería con factor de seguridad (no solo afirmaciones):** con masa <20 kg (cota superior, sin ensamblar el robot completo) y radio de piñón 2.1 cm, cada motor de tracción trabaja al 30% de su torque de bloqueo a 25° (factor de seguridad 3.3) y al 37% a 35° (factor de seguridad 2.7). Tracción objetivo ≥0.6 del peso alcanzada analíticamente (exige 32% del bloqueo).
6. **Riesgo reconocido explícitamente por el propio anteproyecto, aún sin cerrar:** el informe final del anteproyecto lista como "trabajo futuro" el motor de tracción real, la plataforma completa, y **el ensayo en suelo suelto** — es decir, ni siquiera el anteproyecto de referencia ha validado tracción en terreno suelto (arena), que es exactamente la condición de nuestra pista. Esto no cierra el riesgo mecánico ya registrado en RD-014; lo hereda con una base empírica parcial mejor que cero, pero no con una validación completa.
7. **Selección de concepto independiente y rigurosa:** el anteproyecto comparó VGSTV contra ruedas motorizadas (C2) y patas articuladas (C3) con una matriz de tamizaje y evaluación de 4 iteraciones (metodología SBCE), descartando ruedas y patas por incumplir necesidades obligatorias de estabilidad/patinaje en pendientes de hasta 35°. Esta es una comparación válida pero **para un problema distinto al nuestro** (agricultura de ladera en Cundinamarca, autonomía en horas, masa objetivo ≤30 kg, ancho ≥35 cm) — no reemplaza ni invalida la matriz de `analisis_morfologico_locomocion.md` (pista de 6 m, <10 min, cubo de 60x60x60 cm), que sigue siendo la referencia cuantitativa específica de nuestra competencia.

**Diferencias que NO se adoptan de la referencia (alcance explícito de lo que SÍ tomamos):**
- **LiDAR:** el anteproyecto lo usa para evasión de obstáculos (necesidad "navega esquivando obstáculos"). Nuestro rover **no monta LiDAR** (RD-013, vigente, sin cambios) — la pista de competencia es un circuito fijo conocido, no requiere evasión dinámica de obstáculos.
- **Mecanismo de siembra:** el anteproyecto usa un brazo SCARA + pinza (conceptual, no construido). Nuestro rover usa tornillo sinfín vertical (RD-004, ya construido y probado parcialmente) — no se reemplaza.
- **Controlador:** el anteproyecto valida con Arduino Mega. Nuestra arquitectura exige ESP32 + micro-ROS (RA-02, `documentacion_arquitectura.md`) — debe re-portarse la lógica de control, no reutilizar el firmware del anteproyecto literalmente.
- **Alimentación:** el anteproyecto usa un paquete de 5 celdas 26650 Li-ion (21V, 90-125 Wh). Nuestra línea base es LiPo 3S 11.1V (`bom_preliminar.md` P-01) — queda como decisión abierta cuál química/topología de batería usar; no se decide aquí.
- **Escala:** el anteproyecto apunta a masa ≤30 kg (ideal 25, estimado <20) y ancho ≥35 cm para un robot de campo agrícola real. Nuestro rover debe caber en el cubo de 60x60x60 cm ±25% de la convocatoria — las dimensiones del CAD de referencia deben adaptarse, no copiarse literalmente.

**Causa Raíz:** La información del anteproyecto existía en el repositorio (`hardware/Informacion_anteproyecto/`) desde antes de RD-008, pero nunca se consultó durante el grilling de RD-008 bis ni al registrar RD-014 — el orquestador preguntó por un "diseño de referencia" sin revisar primero el propio repositorio del equipo.

**Solución Aplicada (propagación en este commit):**
- `bom_preliminar.md`: M-01/M-02 actualizados con el candidato concreto (Pololu 150:1 37Dx73L) en vez de "hueco de contexto sin modelo"; se añade nota de riesgo de disponibilidad local (Pololu es tienda estadounidense, verificar equivalente en Sigma/Dynamis o inventario UAO) y se añade ACS712-20A como sensor de corriente opcional.
- `documentacion_arquitectura.md`, `reglas_arquitectura.md` (RA-08), `requisitos_no_funcionales.md`, `ruta_accion_cumplimiento_rf.md`, `analisis_morfologico_locomocion.md`: se añaden referencias al anteproyecto como fuente concreta de diseño, con las cifras verificadas (70° de rango, factores de seguridad 2.7-3.3) y las 5 diferencias explícitas que no se adoptan (LiDAR, SCARA, Arduino Mega, química de batería, escala).

**Estado:** CERRADO como hallazgo; ABIERTO como decisión de adaptación — el equipo debe decidir formalmente (no en este documento) qué partes del CAD/electrónica del anteproyecto se adaptan literalmente y cuáles se rediseñan para el cubo de 60x60x60 cm y el controlador ESP32.

**Acción Requerida:**
1. Verificar disponibilidad local (o en inventario UAO/semillero) del motorreductor Pololu 150:1 37Dx73L o un equivalente; si no hay equivalente local, documentar el riesgo de importación contra el Principio 1 del BOM.
2. Decidir y registrar formalmente la química/topología de batería (LiPo 3S vs 5x26650 Li-ion) antes de cerrar `bom_preliminar.md` sección de energía.
3. Adaptar (no copiar) las cotas del CAD del anteproyecto al cubo de 60x60x60 cm (±25%) de la convocatoria — actividad ya prevista en Oleada 1/Capa 1 de `ruta_accion_cumplimiento_rf.md`, ahora con un punto de partida real en vez de diseño desde cero.
4. Portar la lógica de control del Arduino Mega del anteproyecto al ESP32/micro-ROS de nuestra arquitectura (RA-02) — no es un simple cambio de placa, requiere reescribir el firmware.
5. Ejecutar el ensayo de banco en suelo suelto (arena) que el propio anteproyecto deja como trabajo futuro — es el hueco empírico más crítico que seguimos heredando.

**Lección Aprendida:** Antes de concluir en un grilling que "no existe diseño de referencia", se debe auditar primero el propio repositorio del proyecto (carpetas de hardware, anteproyectos de los integrantes) y no solo preguntar verbalmente al equipo — la pregunta correcta pudo haberse respondido con una búsqueda de archivos, no con una ronda adicional de interrogatorio.

### [RD-017] 2026-12-10 — Hardware real ya en inventario: 6 motores Pololu 37D 150:1 (verificados por datasheet oficial), 3/6 drivers BTS7960, IMU MPU6050, ACS712 20A — cierra parcialmente la Acción Requerida 1 de RD-016

**Fase:** Elaboration (G1) — Cierre de hueco de contexto con evidencia de inventario real
**Tipo:** Corrección de BOM / Hueco de Contexto Cerrado por Adquisición Confirmada
**Severidad:** Alta (afecta presupuesto, cronograma de Oleada 2 y topología de control de RA-08)

**Descripción:** El equipo confirmó que ya posee físicamente parte del hardware de locomoción y sensado que `bom_preliminar.md` tenía como "por cotizar" o genérico:

1. **6x Motorreductor Pololu 37D 150:1 12V con encoder (ítem Pololu #2828)** — especificaciones **verificadas contra el datasheet oficial** (`hardware/Informacion_anteproyecto/pololu-37d-metal-gearmotors-rev-1-2.pdf`, Rev 1.2, enero 2020), no contra la aproximación del anteproyecto de RD-016: a 12V, velocidad sin carga 67 rpm / 0.12 A; máxima eficiencia 44% a 65 kg·mm (58 rpm, 0.72 A, 3.8 W); corriente de bloqueo extrapolada ≈4.8 A y torque de bloqueo extrapolado ≈490 kg·mm (≈49 kg·cm). Estas cifras oficiales son la referencia correcta de ahora en adelante (la cifra de 5.5 A de bloqueo citada en RD-016 era una aproximación del informe del anteproyecto, no del fabricante).
2. **3x Driver BTS7960** (de los 6 necesarios). **Mapeo confirmado por el equipo: 1 driver por motor (1:1)** — no hay multiplexado ni motores en paralelo. Faltan comprar 3 drivers más; la compra ya está decidida pero **aún no se ha ordenado**. Hasta que lleguen, solo 3 de los 6 motores del VGSTR pueden operar simultáneamente con control independiente.
3. **1x IMU MPU6050** — cierra el placeholder genérico "IMU" de `bom_preliminar.md` N-03 con un modelo concreto (6 DOF: acelerómetro + giroscopio, sin magnetómetro).
4. **1x Sensor de corriente ACS712 20A** — confirmado en inventario (ya no es "opcional", como se había registrado provisionalmente en RD-016/M-07).

**Nota sobre material fotográfico:** existe en `hardware/Informacion_anteproyecto/` un archivo de imagen (`orugas_pruebas_NO_TOMAR_EN_CUENTA_ESTAS_ORUGAS_NO_SERA_LA_CONFIGURACION_FINAL`, JPEG 1600x900) que el propio equipo marcó explícitamente en el nombre del archivo como **no representativo de la configuración final**. Se documenta su existencia por trazabilidad, pero **no se usa como referencia de diseño** — la evidencia fotográfica vigente es la del informe final del anteproyecto (`Entrega final Juan (1).pdf`), ya incorporada en RD-016.

**Clarificación obtenida (grilling):** Pregunta directa al equipo sobre la aparente incoherencia (6 motores, solo 3 drivers). Respuesta confirmada: "Tenemos 3 drivers pero el plan final de compra ya incluye llegar a 6 antes de integración — aún no se han pedido/comprado los otros 3." Mapeo de control: 1 driver = 1 motor, sin excepción.

**Solución Aplicada (propagación en este commit):**
- `bom_preliminar.md`: M-01/M-02 (motores) marcados **EN INVENTARIO (6/6)** con especificaciones oficiales del datasheet; M-04 (drivers) desglosado en 3/6 EN INVENTARIO + 3 PENDIENTES DE COMPRA (costo estimado solo de los 3 faltantes); N-03 (IMU) actualizado a MPU6050 EN INVENTARIO; M-07 (ACS712) actualizado a EN INVENTARIO (ya no opcional).
- `requisitos_no_funcionales.md`: hueco de contexto de motores VGSTR cerrado por completo (ya no "verificar disponibilidad local" — ya están en inventario); nuevo hueco de contexto específico sobre los 3 drivers faltantes.
- `ruta_accion_cumplimiento_rf.md`: actividad 3 de REQ-01 (Capa 1) reescrita de "verificar disponibilidad + cotizar" a "ordenar los 3 drivers BTS7960 faltantes" (la cotización de motores/IMU/ACS712 ya no aplica, están adquiridos).
- `documentacion_arquitectura.md`: nota sobre riesgo de integración — con solo 3 drivers no se puede probar el VGSTR completo (6 motores) hasta que lleguen los 3 restantes; el ensayo de banco de RA-08/TP-01 en su forma completa está bloqueado por este faltante de hardware, no solo por diseño.

**Estado:** PARCIALMENTE CERRADO. Motores, IMU y sensor de corriente: CERRADO (en inventario, specs verificadas). Drivers: ABIERTO — faltan 3 unidades, compra decidida pero no ordenada.

**Acción Requerida:**
1. Ordenar los 3 drivers BTS7960 faltantes de inmediato — es la única pieza de hardware de locomoción que bloquea el ensayo de banco completo (TP-01/RA-08) de las 4 piezas originales de RD-016.
2. Mientras llegan, limitar el ensayo de banco a 3 motores simultáneos (ej. un lado completo: tracción + 2 pivote) y documentar esa limitación en la hoja de ensayo de TP-01, no presentarlo como validación del VGSTR completo.
3. Recalcular los factores de seguridad de RD-016 (2.7-3.3) con las cifras oficiales del datasheet (stall ≈4.8 A / 49 kg·cm) en vez de la aproximación del informe del anteproyecto (5.5 A) — la diferencia es pequeña pero debe documentarse como corrección, no arrastrarse sin verificar.

**Lección Aprendida:** Cuando el equipo dice "ya tenemos X", se debe pedir el dato exacto (cantidad, modelo, datasheet) antes de registrar "cerrado" — la primera respuesta del equipo sobre los drivers ("cada driver mueve un motor") parecía contradecir la cantidad reportada (3 drivers, 6 motores) hasta la segunda pregunta de aclaración. No asumir que una afirmación de inventario es completa sin verificar la aritmética.

---

### [RD-018] 2026-12-10 — Corrección de RD-017: solo 3/6 motores en inventario (no 6/6); revisión visual completa de las imágenes del anteproyecto confirma banco de pruebas real con cableado (atribuido a "Agy")

**Fase:** Elaboration (G1) — Corrección de inventario + revisión de evidencia visual
**Tipo:** Corrección de BOM / Verificación de Evidencia Fotográfica
**Severidad:** Alta (corrige una cifra de inventario crítica para presupuesto y cronograma)

**Descripción:** El equipo corrigió RD-017: el inventario real es **simétrico 3/3**, no 3 drivers con 6 motores como se había registrado.
- **Motores Pololu 37D 150:1:** solo **3 en inventario**, faltan comprar **3 más** (no 6/6 como decía RD-017).
- **Drivers BTS7960:** 3 en inventario, faltan comprar 3 más (sin cambio respecto a RD-017).
- Mapeo de control confirmado sin cambios: 1 driver = 1 motor.

**Revisión visual de evidencia (a pedido explícito del equipo):** se extrajeron las 13 imágenes incrustadas en `Entrega final Juan (1).pdf` (vía `pdfimages`) y se analizó cada una con visión real, más la foto `orugas_pruebas_NO_TOMAR_EN_CUENTA_ESTAS_ORUGAS_NO_SERA_LA_CONFIGURACION_FINAL`. Hallazgos verificados (no inferidos):
1. **4 imágenes son renders CAD** del bastidor articulado y la plataforma completa (confirman visualmente el mecanismo de geometría variable con cadena y piñones ya descrito en texto).
2. **4 imágenes son fotos de producto/datasheet** (motorreductor Pololu con arnés de 6 cables, driver BTS7960, Arduino Mega, sensor ACS712, tarjeta de batería) — coinciden con los modelos ya registrados en RD-016/RD-017, sin información nueva.
3. **3 imágenes son el mismo render CAD con cotas angulares** (50°/20°, radio R71.00 mm) mostrando el rango de 70° por soporte — **esta es la fuente gráfica exacta de la cifra "70° sin colisión"** ya citada en RD-016.
4. **2 imágenes son fotos reales de banco de pruebas** (no CAD, no renders): muestran un bastidor negro con 1 motorreductor Pololu montado (arnés de 6 colores visible y conectado), al menos 2 tarjetas driver tipo BTS7960, un protoboard, un Arduino/ESP y cableado denso de prueba. **El equipo atribuye este cableado a "Agy"** (no identificado en la nómina de `rover_2027.json` — puede ser un apodo de algún integrante; no se asume identidad sin confirmación).
5. **La foto excluida (`orugas_pruebas_NO_TOMAR_EN_CUENTA...`)** muestra el mismo tipo de banco electrónico (protoboard + 2 drivers + cableado) sobre **una única oruga de tipo cadena de eslabones plásticos negros** — el nombre del archivo confirma que esta oruga específica NO es la configuración final, pero la electrónica de prueba visible (drivers, protoboard, cableado) sí es evidencia física consistente con los otros hallazgos.

**Nuance importante detectado en la imagen:** la validación de "70° sin colisión" parece corresponder a un **mock-up geométrico CAD con cotas angulares** (no una foto de ensayo motorizado real) — es decir, es una verificación de diseño (geometría/colisión en CAD), no necesariamente un ensayo físico dinámico con los motores girando. Esto no invalida la cifra, pero precisa su naturaleza: es una validación de diseño verificada en CAD, reforzada por evidencia fotográfica de que SÍ existe electrónica de control real en banco (no solo teoría), pero no hay, entre las imágenes revisadas, una foto que muestre el mecanismo de geometría completo moviéndose motorizado a 70°.

**Solución Aplicada:**
- `bom_preliminar.md`: M-01/M-02 corregidos de "EN INVENTARIO (6/6)" a "EN INVENTARIO (3/6)", con 3 pendientes de compra (mismo estado que M-04/drivers).
- `requisitos_no_funcionales.md`, `ruta_accion_cumplimiento_rf.md`, `documentacion_arquitectura.md`: propagada la corrección 3/6 motores + 3/6 drivers; aclarado que el ensayo de banco de TP-01/RA-08 queda limitado a 3 motores simultáneos por partida doble (motores Y drivers), no solo por drivers.

**Estado:** CERRADO como corrección de inventario; la evidencia fotográfica queda documentada como respaldo, no como nuevo hallazgo técnico (no cambia specs ni decisiones de arquitectura).

**Acción Requerida:**
1. Comprar 3 motores Pololu 37D 150:1 adicionales junto con los 3 drivers BTS7960 ya pendientes (RD-017) — es una sola orden de compra combinada, no dos procesos separados.
2. Si se quiere citar la cifra de 70° en el Paper IEEE/CDR con mayor rigor, aclarar que es una validación geométrica en CAD (con cotas verificables en los archivos de diseño), no un ensayo motorizado filmado — evitar sobre-representarla ante el jurado.

**Lección Aprendida:** Al revisar material multimedia de un anteproyecto, extraer y analizar cada imagen individualmente (no solo el texto del PDF) permite detectar tanto correcciones de inventario como matices sobre qué fue realmente validado (diseño en CAD vs. ensayo físico motorizado) — la extracción de texto por sí sola había dado una impresión de validación física más completa de la que las imágenes realmente respaldan.

---

### [RD-019] 2026-12-10 — Reversión de RD-004: se adopta un manipulador de 4 GDL con la barrena como efector final (extracción + siembra + tape), por mandato del equipo/Ferney, riesgo de consumo/vuelco aceptado sin resolver

**Fase:** Elaboration (G1) — Reversión de decisión cerrada por mandato directo del equipo
**Tipo:** Decisión de Mecánica / Actuación — Reversión de RD-004
**Severidad:** Crítica (reabre una decisión que RD-004 había cerrado como "Crítico")

**Descripción:** El equipo confirmó la adopción de un **manipulador articulado de 4 grados de libertad (GDL)**, con transmisión por poleas en sus 4 motores y una articulación de muñeca por engranajes cónicos (diferencial), que porta la barrena (tornillo sinfín) como efector final en su extremo. Existe evidencia fotográfica real (no solo texto) en `hardware/brazo/` (`grados_libertad.jpeg`, `Transmicion.jpeg`, `tornillo_Barrena.jpeg`) de un brazo de referencia físico — **de escala mayor a 1 m, de un diseño ajeno, no nuestro hardware final** — que ilustra el concepto (igual rol que el anteproyecto del VGSTR en RD-016: inspiración/referencia, no artefacto final).

**Esto corrige directamente RD-004**, que decía textualmente: *"Se descartó explícitamente el uso de un brazo robótico articulado"* por *"ineficiencia en grados de libertad y peso"*, citando como causa raíz *"Un brazo robótico de 3+ grados de libertad añade peso muerto, juego mecánico, holguras cinemáticas y tiempo de cálculo innecesario"* y *"servomotores dinámicos de brazo"* como fuente de mayor consumo que el mecanismo lineal simple.

**Contradicción cuantitativa encontrada en el grilling (no resuelta, solo expuesta):** el manipulador nuevo tiene **4 motores** — es decir, el mismo tipo de actuador y una unidad MÁS que los "3 servomotores de alto consumo" que `documentacion_arquitectura.md` §5 citaba como justamente lo que el tornillo sinfín fijo eliminaba. Por el mismo criterio cuantitativo que cerró RD-004 (conteo de actuadores → consumo → riesgo de vuelco por centro de masa alto), esta propuesta es numéricamente **peor**, no mejor, que la alternativa ya rechazada.

**Causa raíz dada por el equipo (textual, incompleta por admisión propia):** "nos estamos complicando más y debemos sensar varias cosas y no habíamos evaluado debidamente la funcionalidad y la efectividad que nos ayuda en este rover". Esta respuesta **no refuta** el riesgo de consumo/vuelco de RD-004 — es una admisión explícita de que esa evaluación (masa, centro de masa, presupuesto de potencia) todavía no se ha hecho. Siguiendo el protocolo de grilling, esto se registra como un hueco de contexto real, no se rellena con una cifra inventada.

**Alcance funcional ampliado (no solo un cambio de mecanismo):** el equipo confirmó que la barrena, al final del brazo, ahora debe **extraer la porción de suelo, sembrar y tapar** — tres funciones, frente a las dos originales de REQ-03/REQ-05 (perforar + depositar 3 semillas). Esto requiere actualizar la redacción de REQ-03/REQ-05 en `rover_2027.json` (la fuente de verdad gestionada desde la plataforma de IDE) — no se edita aquí, se deja como acción requerida para el equipo.

**Validación de la grilling (confirmación explícita del usuario):** ante la pregunta directa de si esto es "decisión final del equipo (con autoridad de Ferney), aceptando el riesgo sin resolverlo todavía — igual que se hizo con el VGSTR en RD-014", el usuario respondió: **"Sí, es decisión final del equipo/Ferney — procedan a registrar el brazo de 4 GDL como nueva línea base, riesgo de consumo/vuelco aceptado explícitamente (no resuelto)."**

**Solución Aplicada:**
- Se adopta el manipulador de 4 GDL + barrena como nueva línea base del mecanismo de siembra, reemplazando el tornillo sinfín vertical fijo de RD-004.
- Nueva regla **RA-09** en `reglas_arquitectura.md`: presupuesto de masa/centro de masa y de consumo del manipulador obligatorio, con ensayo de estabilidad (vuelco) en banco, **antes** de integrar el manipulador al chasis definitivo — mitigación mínima exigida, análoga a RA-08 para el VGSTR.
- `contexto_funcional.md`, `documentacion_arquitectura.md`: actualizados para reflejar el manipulador de 4 GDL (ver commits de propagación).
- `bom_preliminar.md`: nueva sección de manipulador con **hueco de contexto explícito** — modelo/torque de los 4 motores aún no especificado por el equipo; no se inventa un modelo.

**Estado:** CERRADO como decisión de arquitectura (por mandato); ABIERTO como riesgo técnico — el presupuesto de masa/consumo/estabilidad exigido por RA-09 no se ha hecho todavía.

**Acción Requerida:**
1. Ejecutar el presupuesto de masa y centro de masa del manipulador + barrena, y compararlo contra el margen de estabilidad del chasis VGSTR (que ya tiene su propio riesgo aceptado por RD-014) — el riesgo de vuelco se compone entre ambos subsistemas, no se evalúa aislado.
2. Especificar el modelo concreto de los 4 motores/servos del manipulador y su consumo real (no genérico) para `bom_preliminar.md`.
3. Actualizar la redacción de REQ-03 y REQ-05 en `rover_2027.json` para reflejar la secuencia de 3 funciones (extraer, sembrar, tapar), no 2 — pendiente del equipo en su herramienta de gestión.
4. Diseñar y cotizar las piezas nuevas del manipulador escaladas a las dimensiones reales del rover (el brazo fotografiado es de referencia a escala >1 m, no utilizable literalmente) — ya programado como entregable "Diseño CAD MANIPULADOR" (5-enero-2027, `rover_2027.json`).

**Lección Aprendida:** Un mandato de equipo que revierte una decisión ya cerrada por razones cuantitativas (conteo de actuadores, consumo, vuelco) debe registrarse con el riesgo original intacto y visible, no reescribiendo ni suavizando la cifra que motivó el rechazo original — la nueva propuesta tiene, por ahora, el mismo problema que la que reemplaza (4 motores ≥ los 3 ya rechazados), solo que el equipo decidió aceptarlo.

---

### [RD-020] 2026-12-10 — Hallazgo adicional sobre RD-019: existe un análisis cuantitativo dedicado (`diseno_mecanismo_siembra.md`) que ya había rechazado el brazo articulado con cifras de ciclo/consumo/repetibilidad, no auditado antes de cerrar RD-019

**Fase:** Elaboration (G1) — Corrección de proceso de grilling
**Tipo:** Hallazgo de Auditoría Documental / Riesgo Cuantitativo Adicional
**Severidad:** Alta (no cambia la decisión de RD-019, pero expone riesgos cuantitativos que no se consideraron al cerrarla)

**Descripción:** Al propagar RD-019 a `ruta_accion_cumplimiento_rf.md`, el equipo señaló que la ruta de acción seguía sin reflejar el cambio, lo que llevó a una revisión más completa del repositorio. Se encontró `docs/diseno_mecanismo_siembra.md` (v1.0.0, 2026-11-30) — un documento de diseño técnico dedicado, con la misma función que `analisis_morfologico_locomocion.md` tuvo para el VGSTR, que **nunca se consultó durante el grilling de RD-019**. Repite exactamente el error que RD-016 ya identificó y corrigió una vez (auditar el repositorio antes de asumir que "no existe análisis previo").

**Hallazgos cuantitativos del documento, no inventados, citados textualmente:**
1. **Tiempo de ciclo:** Brazo Articulado 45-90 s por orificio vs Barrena Vertical 8-15 s — diferencia de hasta 75 s sobre el presupuesto total de misión de 600 s (REQ-02, <10 min). No se ha recalculado si el manipulador real cabe en ese presupuesto.
2. **Consumo y masa:** el documento ya calificaba al brazo de "alto consumo continuo en servos; masa suspendida alta" — es el mismo riesgo que RA-09 exige mitigar, confirmando que no es una preocupación nueva inventada por este orquestador, sino un riesgo ya documentado por el equipo antes de RD-019.
3. **Repetibilidad a 3 cm:** el documento señalaba que el brazo depende de "cinemática inversa y juego de engranajes" para la precisión de cota, frente a la garantía mecánica directa de la barrena fija — esto añade un riesgo de **control** (no solo mecánico) al reubicar el sensor de profundidad en un efector final móvil (RA-06).

**Esto NO revierte RD-019** — el mandato de Ferney sigue vigente y con autoridad plena. Pero corrige el proceso: RD-019 se cerró sin cruzar la decisión contra este análisis cuantitativo ya existente, lo cual viola el mismo principio que RD-016 ya había enseñado.

**Solución Aplicada:**
- `diseno_mecanismo_siembra.md`: añadida §4 "Cierre de la Decisión (RD-019)" — igual tratamiento que `analisis_morfologico_locomocion.md` §5: la tabla original NO se modifica ni se recalcula, se añade una nota de cierre que preserva las cifras originales y expone los 3 riesgos no resueltos.
- `ruta_accion_cumplimiento_rf.md`: ya reescritas las actividades de REQ-03/REQ-05 en el mismo commit que corrigió el rezago señalado por el usuario; se añade la actividad 6 (presupuesto de masa/estabilidad, RA-09) como condición de entrada — pendiente añadir explícitamente una verificación de presupuesto de tiempo de ciclo contra los 45-90s citados aquí.

**Estado:** CERRADO como hallazgo de proceso; el riesgo cuantitativo (tiempo de ciclo, consumo, repetibilidad) queda ABIERTO dentro del alcance ya definido por RA-09 y las Acciones Requeridas de RD-019 — no se abre una acción duplicada.

**Acción Requerida:**
1. Al ejecutar la actividad 6 de REQ-03 (presupuesto de masa/estabilidad, RA-09), medir también el tiempo de ciclo real del manipulador completo (posicionamiento + extracción + siembra + tape + retracción) y compararlo contra el presupuesto de REQ-02 (<10 min total) y contra la cifra de referencia de 45-90s de este hallazgo.
2. Antes de afirmar en el Paper IEEE/CDR que el manipulador "mejora" la siembra, verificar que no se está contradiciendo tácitamente la cifra de ciclo ya documentada — si el ciclo real excede 15s, debe decirse explícitamente como trade-off aceptado, no omitirse.

**Lección Aprendida (refuerzo de la lección de RD-016):** Esta es la segunda vez en el mismo proyecto que se cierra una decisión de reversión (VGSTR en RD-016, manipulador en RD-020) sin haber revisado primero un documento de análisis cuantitativo ya existente en el propio repositorio. El protocolo de grilling (paso 4c) debe aplicarse como checklist obligatorio antes de registrar cualquier decisión que reabra o reemplace una línea base ya cerrada, no solo cuando el usuario lo señala después.

---

### [RD-021] 2026-12-10 — Regla de gobernanza: toda decisión de diseño/selección de componente y toda cotización/compra requiere visibilidad y aprobación de todo el equipo, no solo del departamento ejecutor

**Fase:** Elaboration (G1) — Gobernanza / Project Management
**Tipo:** Regla de Proceso de Equipo (no técnica)
**Severidad:** Alta — gobierna cómo se cierra cualquier decisión futura, incluidas las de las 3 pistas de Capa 1 (Manufactura/Electrónica/Programación)

**Descripción:** Al repartir el WBS de Capa 1 por departamento (Manufactura/Electrónica/Programación), el usuario aclaró dos reglas de proceso que no estaban escritas en ningún documento:

1. **La documentación no se reparte explícitamente por departamento** — es una responsabilidad transversal que todo el equipo ya asumió ("firmaron verbalmente" que la documentación va con cada tarea, sin necesidad de una tarjeta separada por eso). No se crean tarjetas de Kanban de "entregar documentación" por departamento; cada entregable técnico YA incluye su documentación como parte del mismo entregable (esto es coherente con cómo se definieron los entregables de Capa 1: "ficha técnica", "reporte dimensional", "hoja de ensayo" — todos son, en sí mismos, documentación del trabajo técnico).
2. **Toda decisión que implique debatir o escoger entre alternativas** (selección de sensor, de componente, de diseño, o cualquier punto que requiera "democracia" del equipo) **debe tomarse en grupo**, no unilateralmente por el departamento que ejecuta la tarea. Esto incluye explícitamente las **cotizaciones/compras**: todo el equipo debe saber **qué** se va a comprar y **por qué** se gastará determinado dinero en determinado elemento, como mecanismo de justificación y contexto compartido — no solo el departamento de Electrónica que gestiona la compra.

**Impacto sobre el Kanban ya construido:** de las 48 tarjetas actuales, se identifican como "decisión de equipo / cotización" (requieren socialización antes de cerrarse, no solo ejecución del departamento):
- `[REQ-01] Decidir con Juan José qué piezas del CAD... se reutilizan` (Manufactura) — decisión de diseño.
- `[REQ-01] Emitir la orden de compra combinada (3 motores + 3 drivers)` (Electrónica) — cotización/gasto.
- `[REQ-03] Especificar y cotizar el modelo/torque de los 4 motores del manipulador` (Electrónica) — decisión de diseño + cotización, hueco de contexto ya marcado en RD-019 Acción Requerida 2.
- Pendiente al agregarse en el futuro: la cotización del receptor GPS-RTK (N-01/N-02 de `bom_preliminar.md`, Oleada 3) tendrá la misma marca cuando se registre como tarjeta.

El resto de las tarjetas (cableados, implementación de drivers, ensayos de banco, cálculos de memoria) son **ejecución técnica dentro del alcance ya decidido**, no debates — no requieren aprobación de todo el equipo antes de ejecutarse, solo informar el resultado.

**Solución Aplicada:**
- `reglas_arquitectura.md`: nueva regla **RA-10** (gobernanza de decisiones de equipo), sección "## 6. Reglas de Gobernanza y Toma de Decisiones".
- `rover_2027.json` (`customKanbanTasks`): las 3 tarjetas identificadas arriba se marcan con el prefijo `[DECISIÓN DE EQUIPO]` en el título y una nota en `description` explicando qué debe socializarse antes de cerrarse.

**Estado:** CERRADO — regla de gobernanza activa desde el 2026-12-10, aplica retroactivamente a toda decisión ya registrada en este documento y prospectivamente a toda decisión futura.

**Acción Requerida:**
1. Cuando se agregue la tarjeta de cotización del receptor GPS-RTK (Oleada 3, REQ-06), aplicar el mismo prefijo `[DECISIÓN DE EQUIPO]`.
2. Antes de cerrar cualquiera de las 3 tarjetas ya marcadas, confirmar que hubo una instancia de socialización con todo el equipo (reunión, mensaje de grupo, etc.) — no basta con que el departamento ejecutor decida y reporte el resultado ya hecho.

**Lección Aprendida:** Una regla de gobernanza sobre CÓMO se toman las decisiones del equipo es, en sí misma, una decisión de arquitectura de proceso (RUP: disciplina de Project Management / Change Management) y debe registrarse con el mismo rigor que una decisión técnica — no es "solo una aclaración de flujo de trabajo" que se puede dejar sin documentar, porque gobierna la validez de todas las decisiones futuras del proyecto.

---

## Estadísticas

| Métrica | Valor |
|---------|-------|
| Total entradas | 22 |
| Errores críticos | 0 |
| Decisiones de arquitectura cerradas | 20 (RD-001 parcial, RD-002 a RD-007 (RD-004 revertida por RD-019), RD-008 cerrada por RD-014, RD-008 bis cerrada por RD-014, RD-010 parcial, RD-012 corregido por RD-013, RD-013, RD-014, RD-015, RD-016, RD-017 parcial, RD-018, RD-019 parcial, RD-020, RD-021) |
| Decisiones abiertas / huecos de contexto | 5 (RD-009 — pista y fecha marzo/abril; RD-011 — logística Cali-Bogotá; RD-016 — adaptación formal del anteproyecto: química de batería, firmware ESP32; RD-017 — compra de 3 motores Pololu + 3 drivers BTS7960 faltantes, corregido por RD-018; RD-019/RD-020 — presupuesto de masa/consumo/estabilidad/tiempo de ciclo del manipulador de 4 GDL, RA-09) |
| Deuda documental pendiente | Ninguna activa |
| Riesgo mecánico aceptado (no resuelto) | RD-014 (VGSTR) y RD-019 (manipulador de 4 GDL) — ambos adoptados por mandato del equipo contra el criterio cuantitativo de un análisis o decisión previa ya cerrada (matriz comparativa en RD-014; `diseno_mecanismo_siembra.md` en RD-019/RD-020: 45-90s de ciclo vs 8-15s, consumo, repetibilidad). Sin presupuesto de masa/consumo/estabilidad/tiempo de ciclo todavía hecho (RA-09 pendiente) |
| Fase actual | Elaboration (G1) — pendiente cierre; bloqueado por RD-009, RD-011 y las decisiones de adaptación de RD-016/RD-017/RD-018/RD-019/RD-020 |
| Última actualización | 2026-12-10 |
| Reglas de gobernanza activas | RA-10: toda decisión de diseño/selección de componente y toda cotización/compra requiere visibilidad y aprobación de todo el equipo, no solo del departamento ejecutor (RD-021) |
