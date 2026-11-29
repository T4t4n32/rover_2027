<!-- Template: paquete_inscripcion.md -->
<!-- Generado por robotic-rup — Formulario Oficial de Convocatoria AESS -->

# Paquete de Inscripción Oficial: Reto de Innovación ROVER 2027

**Convocatoria:** Reto de Innovación ROVER 2027  
**Entidad organizadora:** IEEE AESS Colombia / Universidad Distrital Francisco José de Caldas  
**Fecha límite de envío:** 15 de diciembre de 2026  
**Línea base de proyecto:** T4OS / Universidad Distrital  

---

## 1. Identificación y Placa del Rover

- **Placa Oficial:** `JJSS 7369`  
  *(Cumple regla: 4 letras representativas del equipo + 4 dígitos no consecutivos 7, 3, 6, 9).*
- **Nombre del Proyecto:**  
  *ROVER JJSS 7369: Sistema Robótico Móvil Agro-Ambiental y de Siembra de Precisión para Exploración Terrestre y Marciana.*

---

## 2. Conformación del Equipo de Expositores

| Rol | Nombre | Especialidad / Función en el Reto |
|---|---|---|
| **Líder de Equipo** | Sebastián | Arquitectura General, Integración de Sistemas y Control ROS 2 |
| **Integrante 1** | Juan Diego | Hardware Embebido, Red y Telemetría IoT / MQTT |
| **Integrante 2** | Juan José | Diseño Mecánico, Estructura de Chasis y Mecanismo Sinfín |
| **Integrante 3** | Juan Sebastián | Estación Base, Dashboard de Datos Abiertos y Documentación |

---

## 3. Abstract Técnico para Inscripción (Máximo 90 palabras)
> **Conteo oficial:** 88 palabras

El proyecto ROVER JJSS 7369 presenta un vehículo robótico terrestre con arquitectura IoT de tres capas diseñado para el Reto de Innovación ROVER 2027. Integra cómputo distribuido mediante ROS 2 Humble en Raspberry Pi y control en tiempo real con micro-ROS en ESP32. Su sistema móvil supera terreno no estructurado, adquiere variables agro-climáticas calibradas (temperatura, humedad, presión, radiación UV y pH) y ejecuta siembra de precisión de tres semillas de maíz a 3 cm mediante un tornillo sinfín vertical, transmitiendo telemetría cifrada vía MQTT a una estación base.

---

## 4. Descripción General de la Arquitectura (Máximo 120 palabras)
> **Conteo oficial:** 117 palabras

ROVER JJSS 7369 aborda los desafíos de soberanía tecnológica y agricultura de precisión mediante robótica móvil de bajo costo. Diseñado sobre un chasis robusto de 60x60x60 cm, implementa locomoción adaptativa para pistas de terreno irregular (arena, piedra y tierra) con tiempo de ciclo inferior a 10 minutos. Su arquitectura desacopla el procesamiento de misión en Linux embebido y el control determinista de bajo nivel, gobernando una barrena helicoidal vertical con tope físico y sensor que garantiza una profundidad exacta de 3 cm para tres semillas de maíz. Una suite sensorial monitorea el microclima edáfico, canalizando paquetes estructurados JSON cifrados hacia una estación base a 10 metros, facilitando la integración de datos abiertos según lineamientos de Gobierno Digital.

---

## 5. Checklist para el Formulario de Inscripción
- [x] Placa asignada bajo normativa (`JJSS 7369`).
- [x] Abstract dentro del límite estricto (88 / 90 palabras).
- [x] Descripción dentro del límite estricto (117 / 120 palabras).
- [x] Datos de líder y 3 integrantes confirmados.
- [ ] Diligenciamiento en el enlace oficial de AESS Colombia antes del 15 de diciembre de 2026.
