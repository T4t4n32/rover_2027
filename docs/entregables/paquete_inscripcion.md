<!-- Template: paquete_inscripcion.md -->
<!-- Generado por robotic-rup — Formulario Oficial de Convocatoria AESS -->

# Paquete de Inscripción Oficial: Reto de Innovación ROVER 2027

**Convocatoria:** Reto de Innovación ROVER 2027  
**Entidad organizadora:** IEEE AESS Colombia / Universidad Distrital Francisco José de Caldas  
**Fecha límite de envío:** 15 de febrero de 2027 (corregido por RD-010/RD-015 — la fecha original de 15 de diciembre de 2026 quedó obsoleta por una actualización posterior de la convocatoria)  

---

## 1. Identificación y Placa del Rover

- **Placa Oficial:** `YODA 6379`  
  *(Cumple regla: 4 letras + 4 dígitos no consecutivos con 6, 3, 7, 9).*
- **Nombre Oficial del Proyecto:**  
  *ROVER YODA 6379: Sistema Robótico Terrestre de Sensado Agro-Ambiental y Siembra de Precisión para Exploración en Terrenos Hostiles.*

---

## 2. Conformación del Equipo (Estructura Horizontal Multidisciplinar)

> *Nota de equipo:* El equipo opera sin jerarquías rígidas ni cargos fijos. Para efectos administrativos de registro ante AESS, Sebastián actúa como contacto representativo.

| Integrante         | Condición en Formulario | Modalidad de Trabajo           |
| ------------------ | ----------------------- | ------------------------------ |
| **Sebastián**      | Integrante expositor    | Co-desarrollo multidisciplinar |
| **Juan Diego**     | Integrante expositor    | Co-desarrollo multidisciplinar |
| **Juan José**      | Integrante expositor    | Co-desarrollo multidisciplinar |
| **Juan Sebastián** | Integrante expositor    | Co-desarrollo multidisciplinar |

---

## 3. Abstract Técnico para Inscripción (Máximo 90 palabras)
> **Conteo oficial:** 88 palabras

El proyecto ROVER YODA 6379 presenta un vehículo robótico terrestre con arquitectura IoT de tres capas diseñado para el Reto de Innovación ROVER 2027. Integra cómputo distribuido mediante ROS 2 en Raspberry Pi y control en tiempo real con micro-ROS en ESP32. Su sistema móvil supera terreno no estructurado, adquiere variables agro-climáticas calibradas (temperatura, humedad, presión, radiación UV y pH) y ejecuta siembra de precisión de tres semillas de maíz a 3 cm mediante un manipulador articulado con barrena, transmitiendo telemetría cifrada vía MQTT a una estación base.

---

## 4. Descripción General de la Arquitectura (Máximo 120 palabras)
> **Conteo oficial:** 119 palabras

ROVER YODA 6379 aborda los desafíos de soberanía tecnológica y agricultura de precisión mediante robótica móvil de bajo costo. Diseñado sobre un chasis robusto de 60x60x60 cm, implementa locomoción VGSTR (oruga de geometría variable) y navega de forma autónoma por GPS-RTK en terreno irregular (arena, piedra, tierra) en ciclo inferior a 10 minutos. Su arquitectura desacopla el procesamiento de misión en Linux embebido y el control determinista de bajo nivel, gobernando un manipulador de 4 GDL con barrena en el efector final (tope físico + sensor) a 3 cm exactos para tres semillas de maíz. Una suite sensorial monitorea el microclima edáfico, canalizando paquetes JSON cifrados hacia una estación base a 10 metros, facilitando datos abiertos según Gobierno Digital.

---

## 5. Checklist para el Formulario de Inscripción
- [x] Placa asignada bajo normativa (`YODA 6379`).
- [x] Abstract neutral de distribución ROS 2 dentro del límite estricto (88 / 90 palabras).
- [x] Descripción dentro del límite estricto (119 / 120 palabras).
- [x] Nómina completa de los cuatro integrantes sin cargos rígidos.
- [ ] Radicación en el formulario oficial antes del 15 de febrero de 2027.
