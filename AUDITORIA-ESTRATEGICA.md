# Auditoría estratégica — Naturalízate.pa

**Etapa 1 del proyecto de marca y landing premium** · 2 de diciembre de 2026
**Objeto evaluado:** sitio desplegado (`main` @ `880e492`, GitHub Pages `built`), 8 páginas generadas + `guia.html`, `BRANDBOOK.md`, `ANALISIS-EMBUDO.md`, `ANALISIS-REFERENCIA.md`.
**Método:** medición directa del código y los assets publicados, revisión de la arquitectura de información, contraste con el sistema de marca definido en `BRANDBOOK.md` y lectura desde las tres perspectivas exigidas (primer visitante, director creativo, especialista en conversión).
**Alcance de esta entrega:** diagnóstico y estrategia. **No se modificó ningún archivo del sitio ni de la marca.**

---

## 0. Resumen ejecutivo

1. **La mecánica de conversión ya existe y es correcta** (formulario encima del pliegue → WhatsApp → 4 pasos → segundo formulario → CTA fijo → eventos en `dataLayer`). El cuello de botella ya no es «dónde está el formulario»: es **por qué un visitante dudaría** y **cómo se percibe la marca** mientras decide.
2. **El sitio no implementa el sistema visual de su propio brandbook.** Lienzo 1040 px vs. 1180 px, cuerpo 13 px vs. 16,5 px, botones 11 px / 38 px vs. 0,78 rem / 46 px, radios 2 px vs. 12-8-4 px, H1 30 px vs. hasta 3,05 rem. El resultado se lee como una **plantilla corporativa de ~2014**, no como una firma premium: es la brecha más grande entre intención de marca y percepción.
3. **La autoridad no es verificable en la página.** Hay nombre, título de «Lic.», «abogado idóneo», un retrato y una dirección. Faltan formación, colegiación, años de práctica, idiomas y cualquier evidencia de experiencia concreta. La imagen del héroe es una **ilustración generada por IA** («Imagen ilustrativa») y el mapa del pie es un **esquema dibujado**, no un mapa real: ambos restan credibilidad a una marca que vende rigor.
4. **Hay demasiado ruido alrededor del camino de conversión:** 15 secciones, ~2.600 palabras visibles, 52 enlaces (8 de menú + 13 submenús), un buscador en un sitio de 8 páginas y listas «Incluye» repetidas tres veces. La jerarquía conduce al formulario, pero con muchas salidas laterales.
5. **Tres palancas concentran la mayor parte del impacto comercial:** (a) sistema visual y escala tipográfica, (b) prueba de autoridad real y (c) reducción de ruido. Las tres son ejecutables sin inventar nada; dos de ellas necesitan inputs del despacho (credenciales, fotografía, dominio).

---

## 1. Las seis preguntas del visitante — cobertura actual

| Pregunta del visitante | Estado | Evidencia |
|---|---|---|
| ¿Quién está detrás de este servicio? | **Parcial** | Nombre, «Lic. Alfonso Villarreal», «abogado idóneo en Panamá», retrato, dirección. Sin formación, colegiación, años de práctica ni idiomas. |
| ¿Qué problema jurídico resuelve? | **Cubierto** | Naturalización panameña; sección de riesgos («¿Por qué revisar su caso antes de presentar?»); marco del artículo 10. |
| ¿Por qué confiar en este abogado? | **Débil** | Sin credenciales verificables ni prueba social; imagen de oficina IA; mapa esquemático; correo `@proton.me`; dominio `github.io`. |
| ¿Qué lo diferencia de otras alternativas? | **Parcial** | La Auditoría a precio fijo US$49 y la postura «le diremos si no procede» son diferenciadores reales, pero aparecen como *servicios*, no como *posición de marca*. |
| ¿Cómo funciona el servicio? | **Cubierto** | 4 pasos (WhatsApp → coordinar → llamada → propuesta), sincronizados con el protocolo del brandbook §7.2. |
| ¿Qué debo hacer para comenzar? | **Cubierto** | Formulario arriba, botón verde «Enviar por WhatsApp», segundo formulario al final, barra fija, WhatsApp flotante. |

### Segmentos de prospecto

| Segmento | Qué busca | Cobertura actual | Brecha |
|---|---|---|---|
| **A. Busca información** | Requisitos, plazos, vías | `guia.html` (indexable) + 7 páginas internas `noindex` | Las páginas informativas **no son indexables**; el tráfico de búsqueda informativa no llega. La portada intenta ser también recurso y se alarga. |
| **B. Necesidad identificada** | «¿Mi caso procede?» | Formulario breve + orientación gratuita por WhatsApp | El formulario no devuelve ningún valor inmediato (solo «se abrió WhatsApp»). |
| **C. Capacidad e intención de contratar** | Cómo contratar la Auditoría / representación | CTA «Solicitar la Auditoría US$49» ×7 | No hay ruta de **reserva o pago**; el producto «Auditoría» no está definido (duración, entregable, qué sabrá al terminar). |

---

## 2. Diagnóstico por dimensión (priorizado por impacto comercial)

### 2.1 Diseño visual y dirección de arte — **impacto alto**

Lo que el brandbook define y lo que el sitio implementa divergen en casi todos los parámetros:

| Parámetro | `BRANDBOOK.md` (sistema definido) | Sitio publicado | Efecto |
|---|---|---|---|
| Contenedor | 1180 px | **1040 px** | Columna estrecha, sensación de sitio heredado |
| Cuerpo de texto | 16,5 px (Inter 400, interlineado 1,7) | **13 px** escritorio · **12 px** móvil | Lectura forzada; en móvil por debajo de lo cómodo |
| Botón CTA | 0,78 rem · 700 · mayúsculas · tracking 1,6 px · **min-height 46 px** | **11 px · 38 px** (salvo el envío del formulario, 46 px) | Los CTAs secundarios parecen enlaces |
| Eyebrows / notas | 0,74–0,75 rem / notas legales legibles | **10 px / 9,5–10 px** | Texto de apoyo casi ilegible en móvil |
| Radios | 12 px tarjetas · 8 px inputs · 4 px botones | **2 px** en todo | Acento «arquitectónico» ausente |
| Titular H1 | `clamp(2.05rem, 4.1vw, 3.05rem)` (hasta ~49 px) | **30 px** escritorio · 25 px móvil | Sin jerarquía editorial; el héroe no impone |
| Navegación | — | 11 px, 8 ítems + 2 submenús | Menú de sitio corporativo, no de landing |

Otros hallazgos de dirección de arte:
- **Tipografía protagonista ausente**: Playfair Display solo aparece en H2/H3 de 16–25 px. El brandbook pide titulares de gran escala; hoy no hay ningún elemento tipográfico que evoque «firma premium».
- **Densidad y líneas**: casi cada sección se separa con bordes de 1 px (`--line`) y las bandas alternan blanco / gris `#f7f8f9`. El ritmo lo marcan las líneas, no el espacio. Falta espacio negativo.
- **Iconografía**: el pie usa glifos tipográficos (`⌖ ◔ ✉ ↗`) como iconos; se renderizan distinto en cada sistema operativo y transmiten improvisación. No hay un sistema de iconos.
- **Imaginería de relleno**: la foto del héroe es una ilustración IA (etiquetada «Imagen ilustrativa») y ahora se usa como fondo bajo un velo navy del 80–97 %, es decir, casi no se ve pero pesa **171 KB**. El mapa del pie es un esquema CSS («Esquema ilustrativo»). Ambos son marcadores de posición que contradicen el mensaje de rigor.
- **Lo que sí funciona y debe conservarse**: paleta navy `#0D1B2A` / `#1B3A57` + dorado sobrio `#C5A572` (proporción ~10 %), el verde WhatsApp `#187942` reservado al envío, el logotipo con `.pa` en cursiva dorada, la sobriedad general (sin degradados, sin brillos, sin animaciones gratuitas). La base de marca es correcta; el problema es de **ejecución y escala**, no de concepto.

### 2.2 Confianza y autoridad — **impacto alto**

Convergencia de cuatro señales que hoy juegan en contra:
1. **Sin credenciales detalladas**: «abogado idóneo» es el único dato. Un cliente que compara (segmento C) busca formación, colegiación, especialización y años de práctica.
2. **Imaginería no real** (foto IA, mapa esquemático) — ver 2.1.
3. **Identidad digital de aficionado**: dominio `naturalizatepa.github.io/naturalizate-pa/` y correo `villarreallawyers@proton.me`. Para un despacho que cobra US$49 por evaluación y propone representaciones de mayor valor, un dominio propio (`naturalizate.pa`, si es del despacho) con HTTPS y un correo del mismo dominio son la mejora de confianza más barata disponible.
4. **Sin prueba social**: no hay testimonios ni cifras. Es correcto no inventarlos; la alternativa es prueba **verificable** (ficha del abogado con datos reales, fotografía real del despacho en Scotia Plaza, artículos firmados, mapa real).

Elementos que sí construyen confianza y se conservan: precio visible (US$49), alcance y límites explícitos («no incluye representación»), postura de decir «no» cuando el caso no procede, dirección física, atención a distancia, lenguaje sin promesas.

### 2.3 Estructura, navegación y experiencia — **impacto alto**

- **Cabecera pesada**: 235 px antes del contenido en escritorio (franja 56 + logo 129 + menú 50); 158 px en móvil (menú fijo 56 + logo 102). En una landing, cada píxel por encima del pliegue compite con el formulario.
- **Menú de sitio completo en la landing**: 8 ítems + 13 subenlaces, **52 enlaces en total** en la página, **buscador** bajo el héroe en un sitio de 8 páginas. Cada uno es una salida lateral para un visitante que aún no ha completado el formulario.
- **Longitud**: 15 secciones `<section>`, 16 H2, 25 H3, ~2.600 palabras visibles en `<main>`. Para un servicio de consideración alta es aceptable superar 1.000 palabras, pero el doble de lo necesario diluye la jerarquía.
- **Secciones redundantes** (ver 2.5): «Dos puertas» y «Auditoría» repiten las listas «Incluye»; «Sobre el despacho» repite ideas del héroe y del perfil; «Quién puede» y «Riesgos» solapan con páginas internas.
- **Jerarquía del recorrido**: la sección «Dos puertas» (posición 3) obliga a elegir entre gratis y US$49 antes de que el visitante tenga razones para confiar. Funciona mejor como comparación breve *dentro* de la oferta.
- **Pie de tres columnas** con formulario (exige correo electrónico), datos y mapa esquemático: para una landing, el pie debería ser contacto directo y enlaces legales, no un tercer punto de captura con fricción.

### 2.4 Conversión: CTAs y puntos de captura — **impacto medio-alto**

Lo que está resuelto (y debe preservarse en cualquier rediseño):
- Formulario encima del pliegue con 5 campos, progreso, validación, mensaje de WhatsApp armado y panel «Paso 1 completado» con reapertura de WhatsApp.
- Segundo formulario al final para lectores; barra fija «Evaluar mi caso / WhatsApp» visible solo cuando no hay formulario en pantalla; enlaces directos a WhatsApp con contexto.
- Textos de CTA unificados; eventos del embudo en `window.dataLayer`.

Brechas:
- **CTA de auditoría ×7 vs. CTA gratuito ×4**: la ruta de pago aparece casi el doble de veces que la gratuita. Es una decisión estratégica válida, pero en las primeras dos pantallas el visitante aún no tiene motivos para pagar; conviene que la ruta gratuita sea siempre la visualmente dominante y la de pago la secundaria, salvo en la sección de la oferta.
- **Segmento C sin ruta de compra**: «Solicitar la Auditoría US$49» abre WhatsApp con un mensaje genérico. No hay reserva ni pago (el paso 2 del recorrido menciona «comprobante de pago» sin enlace). Mientras no exista enlace de pago, al menos el mensaje debería pedir explícitamente los datos de coordinación (nombre, disponibilidad) para ahorrar un turno de chat.
- **El formulario no devuelve valor inmediato** (segmento B): tras enviar, la pantalla solo confirma que se abrió WhatsApp. Una línea de «qué recibirá y en qué plazo» (si el despacho se compromete con uno) reduce el abandono entre el clic y el envío del mensaje.
- **Formulario del pie exige correo electrónico**: fricción innecesaria para una audiencia WhatsApp-first; compite con el formulario principal.
- **Tono inconsistente sitio ↔ WhatsApp**: el sitio habla de «usted» con sobriedad; el mensaje de bienvenida de WhatsApp usa «tú» y emojis (`¡Hola! 👋 … cuéntanos`). Para una marca premium la voz debe ser una sola.

### 2.5 Contenido redundante, genérico o prescindible — **impacto medio**

| Contenido | Dónde se repite | Recomendación |
|---|---|---|
| Lista «Incluye» de la Auditoría | Tarjeta Puerta B · banda Auditoría · FAQ 9 | Una sola vez, en la oferta. |
| «No incluye representación» | Puerta B · banda Auditoría · FAQ 10 · paso 4 | Una sola vez junto al precio. |
| Presentación del despacho | Héroe · «Sobre el despacho» · «Quién analiza su caso» | Fusionar en una ficha del abogado con credenciales. |
| Marco del artículo 10 | Portada · `vias.html` · `guia.html` | Mantener en portada en versión corta (3 vías, 1 línea cada). |
| Riesgos de presentar sin evaluar | Portada · `servicios.html#evaluacion` | Mantener en portada; la página interna puede enlazar. |
| Bienvenida («Gracias por su interés…») | Ya retirada en su mayoría; quedan 4 párrafos en «Sobre el despacho» | Reducir a 2 frases útiles. |
| Buscador | Todas las páginas | Retirar de la portada; conservar en páginas internas si se desea. |

### 2.6 Móvil — **impacto medio-alto**

- Texto de 12 px y notas de 9,5–10 px: incómodo; los formularios ya usan 16 px para evitar el zoom de iOS, pero el cuerpo no.
- Objetivos táctiles: los `select` del formulario miden 38 px de alto (recomendación ≥ 44 px). Los botones del formulario (46 px) y los ítems del menú (46 px) sí cumplen.
- Cabecera de 158 px antes del contenido; el formulario queda ~420 px abajo en un teléfono de 6,1". La barra fija lo mitiga.
- La sección «Dos puertas» y las listas de 7 servicios se vuelven muy largas en una columna.
- Tablas de honorarios con desplazamiento horizontal en páginas internas: aceptable, pero convierte la información de precio en un esfuerzo.

### 2.7 Técnico, rendimiento y accesibilidad — **impacto medio**

**Rendimiento** (correcto en general): HTML 61 KB · CSS 42 KB · JS 17 KB · fuentes 123 KB (3 `.woff2` autoalojadas, 2 con `preload`) · imagen de héroe 171 KB · retrato 33 KB · ~450 KB en primera carga, sin scripts de terceros. Mejoras: convertir la imagen del héroe a WebP (≈ 60–80 KB) o retirarla; `og-image.png` 125 KB está bien.

**Accesibilidad**: landmarks correctos, un solo H1, acordeón FAQ con `aria-expanded`, etiquetas en todos los campos, foco visible, `lang="es-PA"`. Pendientes: tamaños mínimos de texto (≥ 14–16 px cuerpo, ≥ 12 px notas), objetivos táctiles ≥ 44 px, iconos SVG consistentes en el pie.

**Cabeceras de seguridad**: el archivo `_headers` (HSTS, `X-Frame-Options`, etc.) está escrito para Netlify/Cloudflare Pages; **GitHub Pages no lo aplica**. No es un error, pero la protección descrita no existe en producción.

**Privacidad**: la página no almacena datos ni envía formularios a servidor; el único envío es el enlace `wa.me`. Sin cookies ni rastreadores. Coherente con la nota «No guardamos sus datos ni enviamos spam».

**Analítica**: solo `window.dataLayer`; sin GA4 ni registro, hoy **no hay medición real** del embudo.

### 2.8 SEO y datos estructurados — **impacto medio**

- **Indexación**: solo `index.html` y `guia.html` son indexables; las 7 páginas de apoyo llevan `noindex, follow` (decisión documentada en `robots.txt`). Consecuencia: las consultas informativas del segmento A («requisitos naturalización Panamá», «cédula E a nacionalidad», «naturalización por matrimonio Panamá») no tienen página indexable que las capture.
- **Datos estructurados**: `Attorney` (dirección, teléfono, correo, fundador, oferta US$49) + `FAQPage` (12) + `Person` básica. Faltan `openingHoursSpecification`, `geo`, `sameAs`, `priceRange`, `image` y credenciales en `Person` (`alumniOf`, `hasCredential`, `knowsAbout`), `hasOfferCatalog` con los servicios posteriores.
- **Metadatos**: título y descripción correctos; canónica autorreferente; Open Graph completo (falta `og:image:alt`); sin `twitter:image`. `sitemap.xml` con `lastmod` 2026-11-25 (desactualizado tras los cambios del 2 de diciembre).
- **SEO local**: dirección presente; sin horario, sin enlace a Google Business Profile, sin mapa real. Si el despacho tiene ficha de Google, enlazarla y unificar nombre/dirección/teléfono (NAP) es la acción local de mayor retorno.
- **Dominio**: pasar de `github.io` a un dominio propio mejora confianza, marca y SEO a la vez.

### 2.9 Diferenciación frente a otras firmas — **impacto medio**

Diferenciadores **reales y verificables** que hoy no se explotan como posición de marca:
1. **Especialización exclusiva** en naturalización panameña (no «migración en general»).
2. **Evaluación a precio fijo antes de cualquier encargo** (US$49), con alcance y límites por escrito en la página.
3. **La postura de decir que no**: «Primero evaluamos su caso. Después determinamos si conviene iniciar el proceso.» Es la frase más diferenciadora del sitio y aparece como cita secundaria.
4. **Transparencia total del recorrido** (4 pasos) y de las condiciones de contratación posterior (propuesta escrita).
5. **Presencia física verificable** (Scotia Plaza) + atención remota.

Oportunidad de posicionamiento: convertir la Auditoría en un **producto con nombre propio** (qué incluye, cuánto dura, qué recibe el cliente por escrito, qué pasa si el caso no procede). En un mercado donde los honorarios jurídicos se cotizan «a ver el caso», un producto definido y con precio público es la diferenciación más defendible.

---

## 3. Matriz de prioridades

| # | Acción | Impacto comercial | Esfuerzo | Depende de inputs del despacho | Prioridad |
|---|---|---|---|---|---|
| 1 | Implementar la escala tipográfica y el sistema visual del brandbook (cuerpo 16–17 px, H1 editorial 40–48 px, radios, CTA 46 px, espaciado) | Alto | Medio | No | **P1** |
| 2 | Reducir ruido: menú de 4 ítems + CTA en portada (resto al pie), retirar buscador de la portada, fusionar secciones duplicadas (15 → ~9), recortar a ~1.500 palabras | Alto | Medio | Aprobación de arquitectura | **P1** |
| 3 | Ficha de autoridad verificable del abogado (formación, colegiación, años, idiomas, foto real) y sustituir imagen IA / mapa esquemático por fotografía y mapa reales | Alto | Bajo–medio | **Sí**: credenciales y fotos | **P1** |
| 4 | Dominio propio `naturalizate.pa` + HTTPS + correo del dominio (si el despacho es titular) | Alto | Bajo | **Sí**: titularidad del dominio | **P1** |
| 5 | Definir el producto «Auditoría Jurídica de Caso» (duración, entregable, condiciones) y reescribir la oferta en torno a él | Medio-alto | Bajo | **Sí**: definición del servicio | **P2** |
| 6 | Voz única (usted/tú) entre sitio y mensajes de WhatsApp; microcopy de confirmación con «qué recibirá» | Medio | Bajo | Decisión de tono | **P2** |
| 7 | SEO: enriquecer `Attorney`/`Person`, actualizar `sitemap`, `og:image:alt`, evaluar indexar `vias.html` e `informacion-legal.html` | Medio | Bajo | Aprobación de indexación | **P2** |
| 8 | Móvil/accesibilidad: objetivos ≥ 44 px, tamaños mínimos, iconos SVG coherentes | Medio | Bajo | No | **P2** |
| 9 | Sustituir imagen del héroe por WebP real o retirarla; optimizar | Medio | Bajo | Fotos | **P2** |
| 10 | Pie simplificado: WhatsApp directo, datos NAP, enlaces legales; correo opcional o sin formulario | Medio | Bajo | No | **P3** |
| 11 | Mensaje de WhatsApp enriquecido con «aspectos a revisar» (no diagnóstico) a partir de las respuestas | Bajo–medio | Bajo | No | **P3** |
| 12 | GA4 + registro semanal en CRM/hoja; test A/B de titular | Medio (medición) | Bajo | ID de GA4 | **P3** |
| 13 | Ruta de reserva/pago de la Auditoría (Yappy / transferencia / enlace) | Medio-alto (segmento C) | Medio | **Sí**: medio de pago | **P3** (hasta tener el medio de pago) |

---

## 4. Estrategia por etapas (mapa del proyecto)

Cada etapa termina en un entregable verificable y **no se inicia la siguiente sin validación**.

| Etapa | Entregable | Criterio de validación |
|---|---|---|
| **1. Auditoría** (este documento) | Diagnóstico priorizado + matriz | Validación del despacho |
| **2. Marca** | Concepto, posicionamiento, propuesta única de valor, arquetipo, tono y voz, mensajes clave (eslogan, titular, promesas), refinamiento de paleta/tipografía del brandbook existente, dirección fotográfica e iconografía, manual básico | Mensaje entendible en 5 s; sin promesas; coherencia con reglas del Colegio profesional |
| **3. Logotipo y aplicaciones** | Revisión del sistema de logotipos actual (principal, compacto, isotipo, monocromos, fondos claros/oscuros), versiones para redes y plantillas | Legibilidad a 24 px y en monocromo; `.pa` en cursiva dorada |
| **4. Papelería** | Tarjeta, membretes, sobres, firma de correo, portadas de propuesta/informe, plantillas | Aplicación consistente de paleta y tipografía |
| **5. Landing** | Arquitectura definitiva (~9 secciones), copy completo, hero, ficha de autoridad, oferta producto, FAQ, contratación, formularios | Responde a las 6 preguntas; ~1.500 palabras; un CTA principal por pantalla |
| **6. Psicología y conversión** | Recorrido por segmento A/B/C, jerarquía de CTAs, copy de reducción de incertidumbre, formulario inteligente | Ruta del segmento C ≤ 2 clics hasta la Auditoría |
| **7. Dirección de arte** | Sistema visual aplicado (escala, retícula, espacio, fotografía, iconos, movimiento) | No parece plantilla; legible; consistente |
| **8. Técnico y SEO** | Rendimiento, accesibilidad AA, semántica, schema, sitemap, analítica | Lighthouse móvil ≥ 90 en rendimiento y accesibilidad; sin errores de schema |
| **9. Control de calidad** | Lista de verificación desde las 3 perspectivas | 0 elementos inventados; 0 enlaces rotos; formularios funcionando |

---

## 5. Lo que necesito del despacho para la Etapa 2 (marca)

Nada de esto se inventará; lo que no exista se omite.

1. **Dominio**: ¿es titular de `naturalizate.pa`? ¿Dónde está registrado? ¿Puede apuntar a GitHub Pages (o se prefiere otro hosting)?
2. **Credenciales del Lic. Villarreal**: universidad y año de graduación, número o condición de colegiatura (Colegio Nacional de Abogados), posgrados, idiomas de atención, años de práctica, años enfocados en naturalización, publicaciones, docencia o apariciones en medios.
3. **Cifras reales** (si existen y pueden publicarse): auditorías realizadas, expedientes presentados, nacionalidades atendidas.
4. **Fotografía**: ¿existen fotos reales del abogado y de la oficina en Scotia Plaza? ¿Hay presupuesto para una sesión?
5. **Tono**: ¿«usted» en todo (sitio + WhatsApp) o «tú»? Referencias de firmas o marcas que admira y de las que quiere distanciarse.
6. **Logotipo**: ¿quién diseñó el sistema SVG actual? ¿Existe archivo fuente (vectorial editable)?
7. **Operación**: horario de atención, medios de pago (Yappy, transferencia bancaria, efectivo), modalidad de la llamada (telefónica / videollamada), duración prevista de la Auditoría, si se entrega algo por escrito tras la llamada.
8. **Ficha de Google Business Profile**: ¿existe? URL.
9. **Restricciones deontológicas**: verificar con el colegio profesional qué publicidad, testimonios y cifras están permitidas antes de añadir prueba social.

---

## 6. Reglas que aplicarán en todas las etapas

- No se inventarán credenciales, clientes, resultados, cifras ni testimonios.
- No se sacrificará claridad por estética ni confianza por persuasión.
- No se copiará literalmente a ninguna firma; las referencias se usan como dirección, no como plantilla.
- No se modificará información jurídica sin verificación.
- Se conservarán los elementos de marca con valor estratégico: paleta navy/dorado, logotipo con `.pa`, precio visible, postura de rigor, recorrido en 4 pasos, formulario → WhatsApp.
- Cada decisión importante de diseño y negocio se justificará por escrito.
