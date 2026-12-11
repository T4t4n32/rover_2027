<!-- Template: reglas_arquitectura.md -->
<!-- Generado por robotics-sdd — Reglas permanentes del proyecto -->

# Reglas de Arquitectura Inquebrantables: ROVER YODA 6379

**Versión:** 1.0.0  
**Fecha de emisión:** 2026-11-29  
**Ámbito:** Obligatorio para todos los integrantes del equipo (Sebastián, Juan Diego, Juan José, Juan Sebastián) y agentes IA.

---

## 1. Reglas de Entorno y Software

- **RA-01: Aislamiento estricto de Python (Regla Dura de Cátedra)**  
  Toda dependencia Python debe residir exclusivamente en el entorno virtual local `.venv` generado con:  
  `python3 -m venv --system-site-packages .venv`.  
  **PROHIBIDO** ejecutar `pip install` en el Python raíz del sistema operativo. Se debe verificar la activación (`source .venv/bin/activate`) antes de compilar con `colcon build` o ejecutar cualquier script.

- **RA-02: Definición formal de mensajes e interfaces**  
  Toda comunicación entre el cómputo de alto nivel y el microcontrolador debe emplear tipos de mensaje estándar de ROS 2 (`geometry_msgs`, `sensor_msgs`, `std_msgs`) o un paquete de interfaces propio (`rover_interfaces`) gestionado por `micro-ROS`. Queda prohibido el uso de tramas seriales de texto plano no tipadas (e.g. `println("X,Y,Z")`).

- **RA-03: Single Source of Truth Documental**  
  El código nunca debe preceder a la arquitectura. Cualquier modificación en las cotas mecánicas, la asignación de pines del ESP32, los tópicos ROS2 o el esquema de telemetría MQTT debe documentarse primero en `docs/` y registrarse en `registro_decisiones.md`.

---

## 2. Reglas de Hardware y Electrónica

- **RA-04: Aislamiento galvánico de alimentación**  
  La Raspberry Pi y la lógica del ESP32 deben estar alimentadas por un circuito regulador DC-DC (Buck) independiente con filtrado inductivo/capacitivo. La etapa de potencia de motores (puentes H, motores de tracción y motor de barrena) debe operar en ramal separado para prevenir caídas de tensión (brownouts) que reinicien el SoC durante picos de corriente en terreno pesado.

- **RA-05: Parada de seguridad pasiva (Watchdog E-STOP)**  
  Todo nodo de control de tracción debe incorporar un temporizador de vigilancia (Watchdog) con timeout máximo de 2.0 segundos. Si la Estación Base o el enlace inalámbrico no renuevan el comando de control dentro de esa ventana temporal, la señal de salida a los motores debe forzarse a cero inmediatamente.

---

## 3. Reglas Mecánicas y de Siembra

- **RA-06: Redundancia en límite de profundidad de siembra (3 cm)**  
  La profundidad de 3 cm de la barrena no debe depender exclusivamente de temporización por software. Desde RD-019 (manipulador de 4 GDL, revierte RD-004), el tope mecánico ya no está en una corredera vertical fija — debe reubicarse en el propio efector final del manipulador. Debe existir una doble restricción:
  1. **Tope mecánico rígido** en el efector final (antes en la corredera vertical fija, ya obsoleta) que impida físicamente penetrar más de 30 mm, independientemente de la pose/ángulo del brazo.
  2. **Sensor de fin de carrera o encoder lineal** que detecte el contacto con el sustrato y el descenso efectivo a cota.

- **RA-07: Respeto estricto del cubo de 60x60x60 cm (±25%)**  
  Ningún elemento desplegable o componente estático del rover en reposo o tránsito puede exceder los límites dimensionales de la rúbrica oficial de la interventoría.

## 4. Reglas de Locomoción VGSTR (RD-014)

- **RA-08: Redundancia de límite de carrera en actuadores de pivote de geometría**  
  El VGSTR (Variable Geometry Single-Tracked Robot, RD-014) añade 4 motores de pivote de geometría nuevos frente a la línea base de ruedas — el mismo perfil de actuadores que `analisis_morfologico_locomocion.md` calificó como el de mayor riesgo mecánico (2.53/5.0) entre 5 alternativas evaluadas. Esta decisión se aceptó por mandato directo del equipo, no por resultado de esa matriz, por lo que la mitigación mecánica es obligatoria, no opcional. Existe un anteproyecto previo concreto (Juan José, UAO, `hardware/Informacion_anteproyecto/`, RD-016) que validó empíricamente un rango de **70° por soporte sin colisión** (3 modos discretos: 50° externo, recto, 20° interno) con tensión de cadena conservada solo por geometría — esa cifra es la referencia de diseño, no una garantía para nuestra escala (60x60x60 cm) ni para suelo suelto (arena), que ni el propio anteproyecto ensayó:
  1. Cada uno de los 4 actuadores de pivote debe tener su **propio límite de carrera físico independiente** (microswitch o equivalente) que impida el sobre-recorrido mecánico de la articulación.
  2. El mecanismo completo de cambio de geometría debe probarse en banco (bajo las mismas condiciones de TP-01: arena/piedra/tierra) **antes** de integrarse al chasis definitivo — no puede validarse únicamente por simulación o cálculo, y el ensayo en suelo suelto es el hueco empírico más crítico heredado (ni el anteproyecto de referencia lo hizo).
  3. Si el mecanismo falla en banco, debe escalarse de inmediato a Ferney con los datos de falla documentados (no existe una alternativa preaprobada lista para sustituirlo sin reabrir la decisión de locomoción desde cero).

## 5. Reglas del Manipulador de Siembra (RD-019, revierte RD-004)

- **RA-09: Presupuesto de masa/centro de masa, consumo y tiempo de ciclo del manipulador de 4 GDL, obligatorio antes de integración**  
  RD-019 revirtió RD-004 (que había descartado un brazo robótico por "ineficiencia en grados de libertad y peso") y adoptó un manipulador articulado de 4 GDL con la barrena como efector final, por mandato directo del equipo/Ferney. El manipulador tiene **4 motores** — una unidad más que los "3 servomotores de alto consumo" que RD-004 citaba como la razón original del descarte. **RD-020 encontró además** que `diseno_mecanismo_siembra.md` ya había cuantificado el riesgo de tiempo de ciclo (45-90 s por orificio del brazo vs 8-15 s de la barrena fija) y de repetibilidad de la cota de 3 cm (dependiente de cinemática inversa, no de un tope mecánico directo). El equipo confirmó explícitamente que **no se ha hecho todavía** la evaluación de masa, centro de masa y consumo de esta alternativa. Por lo tanto:
  1. Antes de integrar el manipulador al chasis definitivo, debe calcularse el presupuesto de masa y la posición del centro de masa combinado (manipulador + VGSTR + chasis), y compararlo contra el margen de estabilidad del cubo de 60x60x60 cm.
  2. Debe ejecutarse un ensayo de banco de estabilidad (riesgo de vuelco) con el manipulador en su posición de máximo alcance/extensión, no solo en reposo.
  3. Debe documentarse el consumo eléctrico real de los 4 motores (pico y continuo) una vez seleccionado el modelo concreto — no se asume ni se infiere un valor genérico.
  4. Debe medirse el tiempo de ciclo real completo (posicionamiento + extracción + siembra + tape + retracción) y compararlo contra el presupuesto total de misión (<10 min, REQ-02) y contra la cifra de referencia de 45-90s/orificio de `diseno_mecanismo_siembra.md` (RD-020) — si el ciclo real excede significativamente los 8-15s de la barrena fija, debe documentarse como trade-off aceptado, no omitirse.
  5. Si el presupuesto de masa/estabilidad/ciclo falla, debe escalarse de inmediato a Ferney con los datos documentados — igual que RA-08, no existe alternativa preaprobada lista para sustituir el manipulador sin reabrir la decisión desde cero.

---

## 6. Reglas de Gobernanza y Toma de Decisiones (RD-021)

- **RA-10: Toda decisión de diseño/selección de componente y toda cotización/compra requiere visibilidad y aprobación de todo el equipo, no solo del departamento ejecutor**  
  El WBS de Capa 1 se organiza por departamento (Manufactura/Electrónica/Programación), pero esa organización es de **ejecución**, no de **autoridad de decisión**. El equipo aclaró explícitamente (RD-021) que:
  1. La **ejecución técnica** dentro del alcance ya decidido (cableados, implementación de drivers, ensayos de banco, cálculos de memoria) la hace el departamento responsable sin necesidad de aprobación previa de todo el equipo — solo debe informar el resultado.
  2. Toda **decisión que implique debatir o escoger entre alternativas** (selección de sensor, de componente, de diseño, o cualquier punto que requiera "democracia" del equipo) debe tomarse en grupo, nunca unilateralmente por el departamento que ejecuta la tarea relacionada.
  3. Toda **cotización o compra** debe socializarse con todo el equipo antes de cerrarse: qué se compra, por qué, y cuánto cuesta — como mecanismo de justificación y contexto compartido, no solo registro contable del departamento de Electrónica.
  4. La **documentación NO se reparte como tarea separada por departamento** — es una responsabilidad transversal ya asumida por todo el equipo; cada entregable técnico (ficha técnica, reporte dimensional, hoja de ensayo) ya es, en sí mismo, la documentación de ese trabajo.
  5. Toda tarjeta del Kanban que sea una decisión de diseño o una cotización/compra debe marcarse explícitamente con el prefijo `[DECISIÓN DE EQUIPO]` en el título, para que no se cierre como si fuera una tarea de ejecución ordinaria.
