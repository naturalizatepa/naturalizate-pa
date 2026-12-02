# Landing «Nacionalidad panameña por naturalización» — Naturalízate.pa

Página principal del embudo comercial de Naturalízate.pa: captura prospectos con un
**formulario breve en la parte superior**, los lleva a **WhatsApp** y desde ahí los
conduce a la **Auditoría Jurídica de Caso (US$49)** con el Lic. Alfonso Villarreal en
**4 pasos**.

**Archivo principal:** `index.html` (generado) · **Última revisión:** 2 de diciembre de 2026

## 0. Cómo se genera el sitio (importante)

`index.html` y las 7 páginas de apoyo **se generan** con Python (sin dependencias):

| Archivo | Rol |
|---|---|
| `pages_content.py` | Todo el contenido de las páginas (textos, secciones, formulario, pasos, FAQ). |
| `site_builder.py` | Plantilla común: cabecera, menú, buscador, pie, JSON-LD y salida de los `.html`. |
| `styles.css` / `app.js` | Estilos y comportamiento compartidos (se editan directamente). |

Después de cambiar `pages_content.py` o `site_builder.py`, ejecutar:

```bash
python3 site_builder.py      # reescribe index.html y las páginas internas
```

Comprobado: las páginas internas se regeneran idénticas byte a byte; solo cambia lo que
se edita. **No editar `index.html` a mano** (se sobrescribiría al regenerar).
`guia.html`, `brandbook.html`, `formulario-interno.html` y `404.html` son archivos
sueltos que no pasan por el generador.

## 1. Recorrido de conversión

```
FORMULARIO (arriba) → WHATSAPP → [Paso 2] Coordinar Auditoría US$49
                                   → [Paso 3] Llamada con el Lic. Villarreal
                                   → [Paso 4] Resultado y propuesta escrita
```

El formulario es el **paso 1** y está encima del pliegue; la sección «4 pasos» explica
lo que ocurre después de enviar el mensaje por WhatsApp. El mismo formulario se repite al
final (`#evaluar`) para quien lee toda la página.

Textos de CTA unificados: **«Evaluar mi caso»** (formulario gratuito) y **«Solicitar la
Auditoría US$49»** (servicio profesional) en todas las secciones.

## 2. Estructura de la portada (`index.html`), en orden de lectura

| # | Ancla | Contenido | Función |
|---|---|---|---|
| 1 | `#inicio` / `#calificacion` | **Héroe de conversión**: titular-pregunta («¿Puede solicitar la nacionalidad panameña?»), 4 promesas orientadas al beneficio, ficha del abogado y la **tarjeta-formulario** (Nombre, Nacionalidad, Situación migratoria, Tiempo de residencia, Vínculo familiar + comentario opcional). Botón verde **«Enviar por WhatsApp»**. | Captura inmediata |
| 2 | `#como-trabajamos` | **4 pasos**: 1) Envíe su caso por WhatsApp (gratuito) · 2) Coordine su Auditoría · US$49 · 3) Llamada con el Lic. Alfonso Villarreal · 4) Resultado y propuesta por escrito. | «Qué pasa después» |
| 3 | `#servicios-inicio` | Dos puertas: Orientación Inicial Gratuita vs. Auditoría Jurídica (US$49). | Diferenciación de alcance |
| 4 | `#despacho` | Presentación breve del despacho con retrato y firma. | Confianza |
| 5 | `#quien-puede` | Marco del artículo 10 de la Constitución (3 vías). | Autoevaluación |
| 6 | `#riesgos` | 5 riesgos de presentar sin evaluación previa. | Urgencia responsable |
| 7 | `#auditoria` | **Oferta US$49**: qué incluye, modalidad, límites y CTA directo a WhatsApp. | Conversión directa |
| 8 | `#abogado` | Perfil y principios del Lic. Alfonso Villarreal. | Autoridad |
| 9 | `#preguntas` | 12 preguntas frecuentes (acordeón, sincronizadas con el JSON-LD `FAQPage`). | Objeciones |
| 10 | `#contratacion` | 7 servicios posteriores bajo propuesta escrita. | Continuidad |
| 11 | `#evaluar` | **Segundo formulario** (los mismos 5 campos) con «lo que recibe» a la izquierda. | Captura de quien leyó todo |
| 12 | `#contacto` | Cierre: WhatsApp directo + «Solicitar la Auditoría US$49». | Canal directo |
| — | barra fija | **«Evaluar mi caso»** + **WhatsApp»**; aparece cuando ningún formulario está en pantalla (todos los tamaños; sin JS, solo móvil). | Captura permanente |

## 3. Formulario (`#calificacion`)

- 5 campos obligatorios + comentario opcional. Barra de progreso «n de 5 respondidas».
- **No emite diagnóstico ni declara elegibilidad**; clasifica el caso en la conversación.
- Al enviar: `app.js` arma el mensaje con las respuestas (y los parámetros UTM si
  existen), abre `https://wa.me/50762557583?text=…` y muestra el panel
  **«Paso 1 completado»** con un botón para reabrir WhatsApp (por si el navegador
  bloqueó la pestaña) y un enlace a los 4 pasos.
- No se guarda ningún dato en la página: el visitante revisa y envía desde su WhatsApp.

Mensaje de ejemplo:

```
Hola, les escribo desde el sitio de Naturalízate.pa. Completé el formulario para evaluar mi caso de naturalización.

Nombre: María Pérez
Nacionalidad: Venezuela
Situación migratoria: Cédula E · residencia permanente
Tiempo de residencia: Más de 5 años
Vínculo familiar: Cónyuge panameño(a)
Comentario: …
```

## 4. Dónde tocar cada cosa

| Quiero cambiar… | Editar |
|---|---|
| Preguntas / opciones del formulario (ambas instancias) | `lead_form()` en `pages_content.py` |
| Textos del héroe y promesas | `lead_hero()` en `pages_content.py` |
| Los 4 pasos | `STEPS` en `pages_content.py` |
| Preguntas frecuentes | `FAQ` en `pages_content.py` (el HTML y el JSON-LD salen de la misma lista) |
| Número de WhatsApp | `WA_NUMBER` en `pages_content.py` **y** `WA_NUMBER` en `app.js` |
| Colores, tarjetas, barra móvil | bloque «Portada orientada a conversión» al final de `styles.css` |
| Eventos del embudo | `track()` en `app.js` |

Después: `python3 site_builder.py`.

## 5. Medición

`app.js` empuja eventos a `window.dataLayer` (sin peticiones externas). Al añadir un
contenedor GA4/TM leerá estos eventos: `visita_embudo`, `evaluacion_iniciada`,
`evaluacion_completada`, `whatsapp_click` (con `origen`: `formulario_portada`,
`formulario_final`, `barra_fija`, `boton_flotante`, `seccion_auditoria`, `enlace`), `cta_click`,
`auditoria_solicitada` y `faq_abierta`. Todos incluyen `utm_*` y `referrer` cuando existen.

## 6. Reglas editoriales que se mantienen

- Precio visible (**US$49**) sin ocultarlo.
- Ninguna promesa de aprobación, plazo garantizado ni resultado que dependa del Estado.
- Enfoque estricto en naturalización panameña.
- Paleta institucional: navy `#0D1B2A`, dorado sobrio `#C5A572` y verde WhatsApp sobrio
  `#187942` solo para el envío del formulario y la barra móvil (ver `BRANDBOOK.md`).
