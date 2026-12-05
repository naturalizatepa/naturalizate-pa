# Etapa 4 — Rediseño de la portada (landing)

**Proyecto:** Naturalízate.pa · marca y landing para un despacho de nacionalidad panameña
**Fecha:** 5 dic 2026 · **Estado:** VALIDADA por el despacho el 5 dic 2026 (8 secciones, sin segundo formulario, FAQ de 9, cabecera con un solo botón «Evaluar mi caso»). **Aún no se ha tocado** `index.html`, `pages_content.py`, `styles.css` ni `app.js`: el porte al sitio real ocurre en la Etapa 7.
**Maqueta:** **`propuesta-landing.html`** (archivo independiente, `noindex`, autocontenido; el formulario abre WhatsApp con el mismo mensaje que el sitio real)
**Sistema aplicado:** Etapa 2 (marca, logotipo) y Etapa 3 (papelería), ambas validadas

---

## 1. Qué cambia, en una frase

La portada pasa de **15 secciones y 2 576 palabras** que repiten tres veces lo mismo a **8 secciones y 1 740 palabras** que responden, en orden, a las seis preguntas del visitante — con un solo formulario, un solo botón primario por pantalla y ninguna afirmación que el despacho no pueda sostener.

---

## 2. Las seis preguntas y dónde se responden

| Pregunta del visitante | Sección | Respuesta concreta |
|---|---|---|
| **¿Cómo empiezo?** | 1 · Héroe + formulario · 8 · Cierre | Formulario de 5 preguntas → WhatsApp. Orientación inicial gratuita. Cuatro pasos visibles desde el héroe |
| **¿Cómo funciona?** | 2 · Cómo funciona | 01 Envíe su caso · 02 Coordine la Auditoría US$49 · 03 Llamada con el abogado · 04 Resultado y propuesta por escrito |
| **¿Qué problema legal resuelve? ¿Me aplica?** | 3 · Tres vías (art. 10) | Las tres vías constitucionales con su requisito clave; el visitante se reconoce en una |
| **Qué pasa si me equivoco** | 4 · Por qué revisar antes | Los cuatro riesgos reales de presentar sin evaluar (cédula E, cambios de categoría, ausencias, antecedentes documentales) |
| **¿Qué servicios hay y qué cuestan?** | 5 · Dos puertas | Puerta A gratuita (qué incluye / qué no) · Puerta B US$49 (qué incluye / qué no) |
| **¿Quién está detrás? ¿Por qué confiar? ¿Qué le diferencia?** | 6 · Quién le atiende | Abogado idóneo, oficina verificable con Google Maps, precio publicado, sin promesas, «si no procede, se lo decimos» |
| **Objeciones** | 7 · Preguntas | 9 preguntas (antes 12) con respuestas breves |

---

## 3. Estructura: de 15 secciones a 8

| # | Sección nueva | Id | Secciones actuales que absorbe | Palabras aprox. | CTA primario |
|---|---|---|---|---|---|
| — | **Cabecera** (barra única fija) | — | Bloque de marca de 129 px + barra de navegación + buscador | — | «Evaluar mi caso» (único botón) |
| 1 | **Héroe + formulario** | `#evaluar` | `#inicio` / `#calificacion` | 300 | «Enviar por WhatsApp» (verde) |
| 2 | **Cómo funciona** | `#pasos` | `#como-trabajamos` + resumen de `#contratacion` | 260 | «Evaluar mi caso» |
| 3 | **Tres vías** | `#vias` | `#quien-puede` | 230 | «Evaluar mi caso» |
| 4 | **Por qué revisar antes** | `#riesgos` | `#riesgos` (5 → 4 riesgos) | 220 | «Solicitar la Auditoría US$49» |
| 5 | **Dos puertas** | `#servicios` | `#servicios-inicio` + `#auditoria` (listas duplicadas, unificadas) | 330 | «Solicitar la Auditoría US$49» |
| 6 | **Quién le atiende** | `#abogado` | `#despacho` + `#abogado` | 260 | «Evaluar mi caso» |
| 7 | **Preguntas** | `#preguntas` | `#preguntas` (12 → 9, respuestas más cortas) | 300 | — |
| 8 | **Cierre + contacto** | `#contacto` | `#evaluar` (2.º formulario) + `#contacto` | 120 | «Evaluar mi caso» |
| — | **Pie** simplificado | — | Pie con formulario, mapa esquemático y 4 columnas | 90 | enlaces |
| — | **Barra fija** (móvil) | — | barra actual de 2 botones | — | «Evaluar mi caso» · «Auditoría US$49» |

**Lo que desaparece y por qué**

| Elemento actual | Decisión | Razón |
|---|---|---|
| Bloque de marca de 129 px con el logotipo centrado a 462 px | Fuera | Consume el primer pantallazo sin aportar; el logotipo va en la barra (184 px) |
| Buscador en la portada | Fuera | Una landing de conversión no busca: guía. El buscador se evalúa en las páginas internas (Etapa 7) |
| Menú de 8 ítems + 13 del submenú | 4 ítems + CTA | «Cómo funciona · Servicios · El abogado · Preguntas»; el resto vive en el pie |
| Segundo formulario al final | Fuera | Con 1 740 palabras, la barra fija y el botón de cabecera cubren al visitante decidido; se evita el contenido duplicado y el mantenimiento de dos formularios |
| Formulario de contacto del pie | Fuera | Tercer punto de entrada; el cierre ya tiene WhatsApp, correo y mapa |
| Mapa esquemático CSS | Fuera | Sustituido por el enlace a Google Maps (dato verificable) |
| Sección «Dos puertas» + sección «Auditoría» | Fusionadas | Repetían las mismas listas de «incluye» |
| «Sobre el despacho» + «El abogado» | Fusionadas | Dos fichas de autoridad para una sola persona |
| 5.º riesgo («la nacionalidad de origen puede determinar una vía especial») | Fuera | Lo cubre la sección de vías |
| 3 preguntas del FAQ (nacionalidad de otro país · vía por matrimonio · «debo estar en Panamá» se conserva) | 2 fuera | Cubiertas por la sección de vías |

---

## 4. Copy

- **H1** (validado en Etapa 2): «¿Puede solicitar la nacionalidad panameña? *Descúbralo con una evaluación jurídica seria*.»
- **Eslogan** como línea de apoyo en héroe, cierre y pie: «Saber antes de empezar.»
- **Titular de riesgos** (opción B validada en Etapa 2): «Saber si su caso procede cuesta US$49. Presentar sin saberlo, mucho más.»
- **Tres promesas del héroe** (sin prometer resultados): sabrá si procede antes de invertir · orientación gratuita por WhatsApp · atención a distancia sin promesas de aprobación.
- **Voz:** «usted» en todo. El mensaje de WhatsApp es el actual (formal, sin emojis).
- **Prohibido y ausente:** testimonios, cifras de éxito, años de experiencia, fotos generadas, «transforma tu futuro», contadores, urgencias artificiales.
- Todo el texto procede del sitio actual, condensado. Lo único nuevo son los titulares de sección, que reorganizan información existente.

---

## 5. Formulario de calificación

| Decisión | Valor |
|---|---|
| Campos obligatorios | 5: Nombre · Nacionalidad · Situación migratoria · Tiempo de residencia · Vínculo familiar — los mismos datos que el abogado necesita para clasificar el caso |
| Campo opcional | «Cuéntenos brevemente su situación» (máx. 400 caracteres) — para el segmento que ya identificó su necesidad |
| Microcopy de la tarjeta | «No le pedimos correo ni teléfono: el contacto es por WhatsApp» (Etapa 5: reduce el miedo a compartir datos) |
| Campos que **no** se piden | Correo, teléfono, fecha de nacimiento, pasaporte, presupuesto: WhatsApp ya entrega el contacto; el resto llega en la Auditoría |
| Comportamiento | Progreso «n de 5 respondidas» · validación nativa con estado visual · abre `wa.me/50762557583` con el mensaje estructurado · panel «Paso 1 completado» con botón para reabrir WhatsApp |
| Nota legal bajo el botón | «Al enviar se abre WhatsApp con su mensaje listo para que lo revise y lo envíe al +507 6255-7583. No guardamos sus datos ni enviamos spam.» |
| Línea roja | El formulario **no emite ningún dictamen ni declara elegibilidad**: solo recoge datos y los envía por WhatsApp |

---

## 6. Jerarquía de acciones

- **Un botón primario por sección**, alternando según el segmento: «Evaluar mi caso» (segmento A y B, aún sin decidir) en héroe, pasos, vías, abogado y cierre; «Solicitar la Auditoría US$49» (segmento C, ya decidido) en riesgos y dos puertas.
- «Solicitar la Auditoría US$49» abre WhatsApp con el mensaje de solicitud (igual que hoy): no hay pasarela de pago todavía — **[pendiente]** enlace de pago o reserva (Etapa 7).
- El verde de WhatsApp solo en el envío del formulario y en la barra fija.
- En móvil: cabecera con logotipo + «Evaluar mi caso» + menú; barra fija inferior con dos acciones cuando el formulario sale de pantalla.

---

## 7. Páginas internas

Se mantienen (`servicios`, `vias`, `honorarios`, `guia`, `informacion-legal`, `aviso-legal`, `verificacion`, `contacto`) enlazadas desde el texto y el pie. En Etapa 7 recibirán la misma barra de cabecera y el mismo sistema tipográfico; el buscador y el submenú se reevalúan allí.

---

## 8. Lo que la maqueta ya resuelve de las prioridades de la auditoría (Etapa 1)

| Prioridad P1 de la auditoría | Estado en la maqueta |
|---|---|
| Aplicar la escala del brandbook (cuerpo 16,5 px, H1 44, contenedor 1180) | Hecho |
| Reducir ruido: menú 4 + CTA, sin buscador, 15 → 8 secciones, ~1 500 palabras | Hecho (1 740) |
| Ficha de autoridad verificable + mapa real | Hecho con lo verificable hoy; credenciales y retrato nuevos **[pendiente]** del despacho |
| Dominio propio y correo institucional | **[pendiente]** — la maqueta no lo resuelve |

---

## 9. Pendientes para aplicar (Etapas 5–7)

1. **Entradas del despacho:** credenciales (universidad, año, colegiatura), horario de atención, retrato 4:5 real, dominio `naturalizate.pa` y correo institucional, enlace de pago/reserva para la Auditoría.
2. **Etapa 5 (psicología de ventas):** revisar el orden y la redacción de cada pantalla desde los tres segmentos; definir los eventos de conversión.
3. **Etapa 7 (técnica y SEO):** portar la estructura a `pages_content.py` / `site_builder.py`, mantener los ids que ya usan los analytics, schema, sitemap, OG, cabecera compartida con las internas, `_headers`, GA4.
4. **Validación de la maqueta en navegador real** (móvil y escritorio) por parte del despacho antes de portar.

---

## 10. Criterio de validación de esta etapa

- Un visitante nuevo entiende en cinco segundos quién habla, para quién y cuánto cuesta saber si procede.
- Las seis preguntas tienen respuesta explícita sin salir de la portada.
- Ninguna sección repite lo que dice otra.
- El formulario se completa en un móvil sin zoom y sin campos innecesarios.
- No hay ningún dato, cifra, testimonio o imagen que el despacho no pueda sostener.
