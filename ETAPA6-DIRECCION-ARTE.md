# Etapa 6 — Dirección de arte premium

**Proyecto:** Naturalízate.pa · marca y landing para un despacho de nacionalidad panameña
**Fecha:** 5 dic 2026 · **Estado:** propuesta para validación
**Aplica sobre:** la maqueta de la Etapa 4 con los ajustes de la Etapa 5 (`propuesta-landing.html`, ambas validadas). Los ajustes de esta etapa ya están incorporados en la maqueta (§4). **No se ha tocado** `index.html`, `styles.css`, `app.js` ni `pages_content.py`: el porte ocurre en la Etapa 7.
**Principio rector:** la jerarquía la llevan la tipografía y el espacio. Ningún elemento decorativo sin función; nada que no sea verdad.

---

## 0. Resumen

La maqueta nació con el sistema de la Etapa 2 (navy y oro, Playfair Display + Inter, retícula 7/5, fotografía real). Esta etapa hace tres cosas: (1) la audita contra la lista anti-«look IA» del PROMPT MAESTRO, punto por punto; (2) corrige los cuatro restos que quedaban —cinco iconos idénticos repetidos, cuatro píldoras, una sombra de «elemento flotante» y una escala tipográfica con tamaños intermedios—; y (3) fija por escrito las reglas que la Etapa 7 debe portar al sitio real y lo que se rechazó, con su razón.

---

## 1. Auditoría anti-«look IA»

| Elemento a evitar | Cómo estaba la maqueta | Decisión |
|---|---|---|
| Sobrecarga de tarjetas | Tres cajas en toda la página: la del formulario (lo contiene) y las dos puertas (comparación A/B) | Se mantienen las tres, con su función. Ninguna otra sección va en caja: pasos, vías, riesgos, verificación, preguntas y contactos se separan con reglas de 1 px |
| Iconos decorativos | Cinco iconos «escudo» idénticos repetidos en la lista «Lo que puede verificar hoy»; iconos de WhatsApp, correo y dirección en contacto y cierre | **Eliminados los cinco repetidos** (§4). Se conservan los tres de canal: identifican el medio, trazo 1,5 px, un solo color |
| Brillos (glow) | Ninguno. Sombra solo en la tarjeta del formulario y en la barra fija móvil | Sombra de la tarjeta rebajada (8 % de opacidad) y borde de 1 px: se lee como una hoja sobre el fondo, no como un objeto flotante |
| Degradados sin función | Ninguno (solo la flecha del `select`, construida con gradiente) | Se mantiene |
| Píldoras (pills) | Cuatro etiquetas en los pasos: «Gratuito», «Honorario único US$49», «Auditoría Jurídica de Caso», «Usted decide si contrata» | **Sustituidas** por etiquetas de texto en versalitas, sin caja ni borde (§4) |
| Animaciones constantes | Ninguna de aparición. Solo `transition` de 180 ms en botones y 250 ms en la barra de progreso | Se mantiene; `prefers-reduced-motion` lo desactiva todo |
| «Transforma tu futuro» y similares | Ninguno; el copy es factual (Etapa 4) | — |
| Cifras inventadas | Ninguna; lo no verificable va marcado [pendiente] | — |
| Testimonios falsos | Ninguno | — |
| Fondos ocupados | Fondos planos: blanco, gris 50, navy, navy profundo, crema (puerta B) | Se mantiene: sin texturas, tramas, vídeo ni mapas embebidos |

Resultado: **cero glows, cero degradados decorativos, cero píldoras, cero iconos repetidos, cero animaciones de aparición.**

---

## 2. Sistema visual

### 2.1 Paleta restringida

| Color | Hex | Uso | Contraste |
|---|---|---|---|
| Navy | `#0D1B2A` | Fondos de héroe y cierre; texto de titulares; botón «Evaluar mi caso» | 17,4:1 sobre blanco |
| Navy medio | `#1B3A57` | Enlaces, iconos de contacto, foco de campos, hover del botón navy | 11,7:1 sobre blanco |
| Navy profundo | `#060F17` | Pie; texto del botón dorado | 8,3:1 sobre oro |
| Oro | `#C5A572` | `.pa` del logotipo, viñetas, numerales de paso sobre oscuro, botón de pago, foco visible | 7,5:1 sobre navy |
| Oro texto | `#7A5E31` | Etiquetas de versalitas y numerales sobre claro (nunca el oro claro sobre blanco: 2,1:1) | 6,1:1 sobre blanco · 5,5:1 sobre crema |
| Crema | `#F8F4EC` | Puerta B, cita, nota «después de los pasos», aviso de la maqueta | — |
| Pizarra | `#5C6772` | Entradillas, texto secundario, notas legales | 5,8:1 sobre blanco · 5,5:1 sobre gris 50 |
| Gris 50 / 200 / 300 | `#F8F9FA` · `#E9ECEF` · `#DEE2E6` | Fondos alternos, reglas, bordes de campo | — |
| Sobre navy | `#C6D1DB` | Texto secundario sobre navy | 11,2:1 |
| Verde WhatsApp | `#187942` | **Solo** el envío del formulario y el botón de la barra fija | 5,5:1 con texto blanco |
| Verde ok / rojo error | `#1E6B4A` · `#8A3D3B` | Panel de éxito · campo inválido | 5,7:1 sobre su tinte |

Regla: el oro claro nunca lleva texto sobre blanco; el verde de WhatsApp nunca se usa fuera del formulario y la barra fija; no entra ningún color nuevo sin una función semántica.

### 2.2 Tipografía

Playfair Display 500 para titulares, numerales y la cita (voz editorial). Inter para todo lo demás (voz contemporánea, legible en pantalla y en móvil).

| Papel | Fuente | Tamaño / interlineado | Detalles |
|---|---|---|---|
| H1 (uno por página) | Playfair 500 | `clamp(32 px → 44 px)` / 1,15 | ≤ 22 caracteres por línea; la segunda frase en cursiva oro |
| H2 (uno por sección) | Playfair 500 | `clamp(26 px → 32 px)` / 1,2 | ≤ 22 caracteres por línea |
| H3 | Playfair 500 | 20–22 px / 1,3 | Titulares de riesgo, puerta, paso |
| Numerales de paso | Playfair 500 | 44 px | «01–04» en oro texto: la única «ilustración» de la página |
| Entradilla | Inter 400 | 18 px / 1,6 | Pizarra; ≤ 58 caracteres por línea |
| Cuerpo | Inter 400 | 16 px / 1,7 | Texto y listas |
| Texto compacto | Inter 400 | 15 px / 1,6 | Riesgos, vías, puertas, respuestas de preguntas |
| Etiqueta de versalitas | Inter 700 | 12 px · tracking 0,14 em | Oro texto (sobre claro) u oro (sobre navy); sin caja |
| Botón | Inter 700 | 13 px · tracking 0,08 em · versalitas | Altura 46 px (40 px en la barra fija) |
| Campo | Inter 400 | 16 px | Evita el zoom automático de iOS; altura 48 px |
| Legal | Inter 400 | 12,5 px / 1,5 | Pizarra |

Escala final: 12 · 12,5 · 13 · 14 · 15 · 16 · 18 · 20 · 22 · 26–32 · 32–44 (once tamaños; se eliminaron 15,5 y 16,5). `text-wrap: balance` en titulares y `pretty` en párrafos (mejora progresiva: líneas más parejas sin tocar el copy).

### 2.3 Retícula, ritmo y composición

- Contenedor de 1 180 px; márgenes laterales de 24 px (18 px en ≤ 560 px).
- Composición asimétrica: héroe 7/5 (texto / formulario), «Quién le atiende» 4/8 (retrato / texto), cierre 7/5, pie 5/7, pasos 88 px / 1fr / 200 px (numeral / texto / etiqueta).
- Ritmo vertical: 96 px por sección (64 px en ≤ 960 px; 56 px en ≤ 560 px). Mismo ritmo en todas las secciones: la página respira de forma regular.
- Alternancia de fondos: navy → blanco → gris 50 → blanco → gris 50 → blanco → gris 50 → navy → navy profundo. Nunca dos secciones seguidas con el mismo fondo.
- Separación por reglas, no por cajas: 1 px gris 200 (pasos, riesgos, verificación, preguntas, contactos), 2 px navy (vías), 3 px oro a la izquierda (cita y nota posterior a los pasos).
- Medida de lectura ≤ 62–70 caracteres por línea.
- En móvil, el formulario pasa debajo del titular y antes de los puntos de confianza: el primer pantallazo sigue siendo titular + formulario.

### 2.4 Imagen

- Solo fotografía real del despacho: retrato del Lic. Villarreal (4:5 en la sección «Quién le atiende»; avatar de 56 px con filete de oro en el héroe). Sin bancos de imágenes, sin ilustraciones, sin maquetas de dispositivos, sin superposiciones ni filtros.
- Tratamiento: radio de 12 px en el retrato, pie de foto de 12,5 px. El retrato definitivo 4:5 de la sesión fotográfica está **[pendiente]**; hoy se recorta el archivo cuadrado existente.
- **[confirmar]** `assets/panama-office.jpg`: si es la oficina real, es candidata a acompañar «Quién le atiende» en la Etapa 7; si es una imagen de banco, no se usa.

### 2.5 Iconografía y movimiento

- Trazo de 1,5 px, 20–22 px, un color (navy medio sobre claro; oro sobre navy). Solo para canales de contacto (WhatsApp, correo, dirección). Ningún icono junto a titulares, servicios o listas: el texto es la jerarquía.
- Movimiento: hover de botón (fondo y 1 px de elevación) 180 ms; barra de progreso 250 ms; desplazamiento suave por ancla. Nada «aparece» al hacer scroll: retrasaría la lectura del formulario, que es la conversión. `prefers-reduced-motion` desactiva todo.

### 2.6 Botones, colores semánticos y formulario

| Color del botón | Significado | Dónde |
|---|---|---|
| Navy | Acción principal sin costo: «Evaluar mi caso» | Cabecera, pasos, vías, abogado, barra fija |
| Oro | Acción de pago: «Solicitar la Auditoría US$49» | Riesgos, puerta B, cierre |
| Verde WhatsApp | Envío del formulario | «Enviar por WhatsApp» y «Auditoría US$49» de la barra fija |
| Contorno | Opción sin costo en una comparación | Puerta A |
| Contorno claro | Acción secundaria sobre navy | Cierre |

Altura 46 px, radio de 4 px, versalitas de 13 px, foco visible de 2 px en oro con desfase de 3 px. La tarjeta del formulario es la única superficie con elevación; sus campos: 48 px, radio de 8 px, borde de 1 px gris 300, foco navy medio de 2 px; campo inválido: borde y fondo rojizos al salir del campo (nunca solo el color: cambia el borde y el fondo).

---

## 3. Reglas que la Etapa 7 portará al sitio real

1. Tokens CSS: `--navy*`, `--gold*`, grises, radios (12 / 8 / 4 / 3) y la sombra única de la tarjeta.
2. Escala tipográfica de §2.2 con Playfair 500 + Inter; `text-wrap` como mejora progresiva.
3. Alternancia de fondos y ritmo de 96 / 64 / 56 px; reglas de 1 px como separador; cajas solo en el formulario y en las dos puertas.
4. Semántica de color de los botones (§2.6) en `styles.css`; un solo botón primario por sección.
5. Sin píldoras, sin glows, sin degradados decorativos, sin animaciones de aparición; iconos solo en canales de contacto.
6. `prefers-reduced-motion` respetado; `theme-color` navy; sin modo oscuro en esta fase (el sistema está definido en claro; un modo oscuro improvisado rompería la paleta).
7. Las páginas internas heredan cabecera, pie, tokens y escala (hoy no comparten el sistema de la portada).

---

## 4. Cambios aplicados en la maqueta por esta etapa

| Antes (Etapas 4–5) | Después (Etapa 6) | Por qué |
|---|---|---|
| Cinco iconos de escudo idénticos en «Lo que puede verificar hoy» | Lista con reglas de 1 px, sin iconos | Un icono repetido no aporta información: es ruido decorativo; el texto ya es la prueba |
| Cuatro píldoras en los pasos | Etiquetas de texto en versalitas (oro texto las gratuitas; navy las de pago) | La sección ya tiene numeral serif y regla; la caja repetía la jerarquía |
| Sombra de tarjeta `0 10 30` al 14 % | `0 8 24` al 8 % + borde de 1 px gris 200 | Hoja sobre el fondo, no «elemento flotante» |
| Cuerpo 16,5 px y textos compactos 15,5 px | Cuerpo 16 px y compactos 15 px | Coherente con la Etapa 2 (cuerpo 16) y sin tamaños intermedios |
| Titulares sin equilibrio de líneas | `text-wrap: balance` en titulares, `pretty` en párrafos | Líneas más parejas sin retocar el copy |
| Aviso y título «Etapa 4» | «Etapas 4–6» | La maqueta acumula las tres etapas |

Verificado tras los cambios: prueba jsdom de la maqueta en verde (contador, envío, URL de `wa.me`, mensaje, panel de éxito, barra fija, menú; sin errores de JavaScript).

---

## 5. Lo que se rechazó (y por qué)

| Recurso habitual | Por qué no aquí |
|---|---|
| Degradado o «auroras» de color en el héroe | Sin función; el navy plano es lo que da al formulario blanco el contraste que necesita |
| Un icono por servicio o por titular | Repite lo que el texto dice y ocupa el lugar del aire |
| Tarjetas con sombra en cada sección (pasos, vías, riesgos, preguntas) | Es la «sobrecarga de tarjetas»: todo parece igual de importante |
| Animación de aparición al hacer scroll | Retrasa la lectura y el envío del formulario |
| Contadores de clientes, barras de «éxito», cifras redondas | No verificables |
| Mapa embebido en la portada | Peso y ruido visual; el enlace a Google Maps cumple la función de verificación |
| Fotografía de banco («abogado con martillo», apretón de manos, mazas) | Genérica y contraria a la promesa «quién le atiende» |
| Modo oscuro | El sistema está definido en claro; improvisar un modo oscuro rompería la paleta |
| Sello o escudo junto al nombre en la web | Reservado a los interiores de los informes (decisión de la Etapa 2, pendiente de revisión deontológica) |

---

## 6. Criterios de validación de esta etapa

- A cinco segundos, la página se lee como un despacho y no como una plantilla: serif en los titulares, mucho aire, dos colores.
- Ningún elemento decorativo sin función: ni un icono repetido, ni una píldora, ni un brillo, ni un degradado, ni una animación de aparición.
- Un solo botón primario por sección (más la barra fija en móvil); el color del botón dice si cuesta dinero.
- La jerarquía se entiende sin color: impresa en blanco y negro se distingue titular, subtítulo y cuerpo.
- Todo lo que se ve es verdad: ni cifras ni testimonios inventados; lo que falta está marcado.
- En móvil el primer pantallazo es titular + formulario.

---

## 7. Pendientes externos (no bloquean la validación)

1. Retrato 4:5 de la sesión fotográfica (hoy se recorta el archivo cuadrado).
2. **[confirmar]** Si `assets/panama-office.jpg` es la oficina real.
3. Archivos fuente del logotipo; mientras tanto se usa el compacto claro en SVG.
