# Análisis del embudo comercial — Naturalízate.pa

**Fecha:** 2 de diciembre de 2026 · **Alcance:** `index.html` (embudo comercial de 6 etapas
en 12 secciones) y versión móvil · **Versión:** v7.1 (formulario encima del pliegue, recorrido en 4 pasos, segundo formulario final y CTA unificados).

---

## 1. Arquitectura comercial (6 etapas)

```
CONTACTO → CALIFICACIÓN → CONFIANZA → CONVERSIÓN → EVALUACIÓN → CONTRATACIÓN
```

Posicionamiento central:
**«Primero evaluamos su caso. Después determinamos si conviene iniciar el proceso.»**

### Mapa de la portada (`index.html`)

| # | Sección (`id`) | Etapa del embudo | Rol comercial |
|---|---|---|---|
| 1 | `#inicio` / `#calificacion` | Contacto / Calificación | **Héroe con el formulario encima del pliegue**: titular-pregunta, 4 promesas de beneficio, ficha del abogado y tarjeta-formulario (5 preguntas) → «Enviar por WhatsApp» |
| 2 | `#como-trabajamos` | Calificación / Evaluación | **4 pasos** después del formulario: WhatsApp → coordinar Auditoría US$49 → llamada con el Lic. Villarreal → resultado y propuesta escrita |
| 3 | `#servicios-inicio` | Contacto / Calificación | Separación explícita entre **Orientación Inicial Gratuita** y **Auditoría Jurídica de Caso (US$49)** |
| 4 | `#despacho` | Confianza | Presentación breve del despacho |
| 5 | `#quien-puede` | Confianza | Marco constitucional (Arts. 10, 12, 13 y 14) y competencias institucionales (SNM, Tribunal Electoral, Órgano Ejecutivo, Gobernación) |
| 6 | `#riesgos` | Confianza | 5 riesgos frecuentes que justifican revisar el caso antes de presentar una solicitud |
| 7 | `#auditoria` | Conversión / Evaluación | Oferta núcleo **US$49** — llamada telefónica con el Lic. Alfonso Villarreal, alcances y límite de servicio independiente |
| 8 | `#abogado` | Confianza | Autoridad profesional del Lic. Alfonso Villarreal y especialidad en naturalización |
| 9 | `#preguntas` | Confianza / Conversión | 12 preguntas frecuentes verificadas (sin promesas ni tarifas ocultas) |
| 10 | `#contratacion` | Contratación | 7 servicios posteriores contratables por separado bajo propuesta escrita si el caso es viable |
| 11 | `#evaluar` | Conversión | **Segundo formulario** al final para quien leyó toda la página |
| 12 | `#contacto` + barra fija | Conversión | Cierre con WhatsApp y Auditoría US$49; barra fija «Evaluar mi caso» / «WhatsApp» cuando ningún formulario está en pantalla |

---

## 2. Separación de las dos puertas de entrada

### A. Orientación Inicial Gratuita
- Primer contacto breve para conocer nacionalidad, estatus migratorio general y necesidad.
- Permite clasificar preliminarmente el caso e indicar el siguiente paso.
- **Límites explícitos:** no incluye opinión jurídica, revisión completa de expediente,
  análisis exhaustivo, diagnóstico definitivo de elegibilidad, redacción legal ni garantía de
  aprobación.

### B. Auditoría Jurídica de Caso — US$49
- Precio transparente y visible en la página (**US$49**).
- Modalidad: **llamada telefónica con el Lic. Alfonso Villarreal**.
- Incluye análisis de antecedentes, revisión de documentos pertinentes aportados por el
  cliente, evaluación migratoria, identificación de riesgos u obstáculos, posibles vías
  legales, requisitos y próximos pasos.
- **Servicio independiente:** no incluye automáticamente representación legal, redacción de
  escritos, presentaciones, recursos ni trámites administrativos o judiciales; cualquier
  servicio posterior se cotiza por separado por escrito.

---

## 3. Formulario de la portada (`#calificacion`)

- **5 preguntas obligatorias + comentario opcional**: nombre, nacionalidad, situación
  migratoria actual, tiempo de residencia en Panamá y vínculo familiar con panameños.
  Vive en la primera pantalla (tarjeta blanca sobre el héroe); en móvil una barra fija
  inferior conduce a él desde cualquier punto de la página.
- **Regla jurídica clave:** nunca declara elegibilidad ni inelegibilidad automática; la
  clasificación se hace en la conversación de WhatsApp y, si corresponde, en la auditoría.
- **Mensaje post-envío:** panel **«Paso 1 completado · revise y envíe el mensaje»** con
  botón para reabrir WhatsApp (por si el navegador bloqueó la pestaña) y enlace a los 4
  pasos siguientes. Botón de envío: **«ENVIAR POR WHATSAPP»**.
---

## 4. Medición del embudo (`window.dataLayer` y `window.NaturalizateFunnel`)

| Evento | Cuándo se dispara | Propósito |
|---|---|---|
| `visita_embudo` | Al cargar `index.html` | Volumen de visitas y fuente/UTM |
| `cta_click` | Al pulsar CTAs estratégicos | Eficiencia de llamados a la acción |
| `evaluacion_iniciada` | Al interactuar por primera vez con el formulario de 8 preguntas | Inicio de calificación |
| `evaluacion_completada` | Al completar y enviar las 8 preguntas | Prospecto calificado + vías preliminares |
| `auditoria_solicitada` | Al pulsar los CTAs de Auditoría Jurídica (US$49) | Intención directa de compra |
| `whatsapp_click` | Al abrir WhatsApp desde botones o desde el resultado del formulario | Conversión a contacto directo |
| `faq_abierta` | Al desplegar una pregunta frecuente | Objeciones más consultadas |

Todos los eventos incluyen atribución de origen (`utm_source`, `utm_medium`, `utm_campaign`,
`utm_term`, `utm_content` y `referrer`), y el mensaje enviado a WhatsApp incluye también la
fuente capturada para medir conversión real fuera del sitio.

- Con `GA4_ID = ""`, la telemetría se registra en `window.dataLayer` sin peticiones externas.
- Al configurar un Measurement ID `G-XXXXXXXXXX` en `GA4_ID`, `index.html` carga `gtag.js` y
  reenvía automáticamente los eventos a GA4.

---

## 5. Verificación realizada (23 nov 2026)

- Carga HTTP `200 OK` en todas las páginas y recursos locales.
- Validación de sintaxis JS (`node --check`) y ejecución del flujo completo de eventos,
  clasificación no diagnóstica y armado de mensaje WhatsApp en simulación DOM.
- Comprobación de que los 12 ítems de `#preguntas` coinciden con `FAQPage` JSON-LD.
- Comprobación de cero peticiones externas bloqueantes con `GA4_ID = ""`.

---

## 6. Mejoras opcionales futuras

1. **Activar GA4**: pegar un ID real en `GA4_ID` dentro de `index.html` y configurar
   conversiones en Google Analytics 4 (`evaluacion_completada`, `auditoria_solicitada`,
   `whatsapp_click`).
2. **Cobro en línea de la Auditoría (US$49)**: añadir un enlace de pago directo si el
   despacho decide automatizar el pago previo a la llamada telefónica.
3. **Integración CRM / seguimiento**: registrar sistemáticamente la etapa de cada contacto
   (`calificado → auditoría pagada → llamada realizada → propuesta enviada → contratado`).
