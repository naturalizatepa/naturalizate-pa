# Etapa 2 (cierre) — Sistema de logotipo, isotipo y aplicaciones digitales

**Proyecto:** Naturalízate.pa · marca y landing para un despacho de nacionalidad panameña
**Fecha:** 5 dic 2026 · **Estado:** VALIDADA el 5 dic 2026 con «Si a todo»: `.pa` en oro (`#7A5E31` sobre claro, `#C5A572` sobre navy), submarca con descriptor «ABOGADO · NACIONALIDAD PANAMEÑA», sello solo en interiores de informe (revisión deontológica pendiente), logotipo derivado a SVG (opción b). Nada aplicado al sitio todavía: `svg/`, favicons y `brandbook.html` se actualizan después de la Etapa 7.
**Parte de:** Etapa 2 — Marca e identidad (validada el 5 dic 2026; ver `ETAPA2-MARCA.md`)

**Entregables de esta parte**

| Archivo | Qué es |
|---|---|
| `marca/propuesta-logo.html` | Vista previa visual autocontenida (SVG incrustados, `noindex`): auditoría, versiones, construcción, prohibidos, portadas, aplicación en web |
| `marca/svg/*.svg` | 31 archivos vectoriales listos para producción (lista en §2, §5, §6, §7) |
| `marca/generar-marca.py` | Script que los genera a partir de los trazos existentes y las fuentes del repo (reproducible) |
| Este documento | Criterios, reglas de uso, decisiones y pendientes |

---

## 0. Resumen

1. **No se redibuja el logotipo.** El repositorio ya tiene «NATURALÍZATE.pa» vectorizado (letras convertidas a trazos, sin dependencia de fuentes) y un isotipo «N.» bien construido. Cambiar sus letras sería un rediseño sin motivo; «mantener el `.pa`» es una regla del proyecto.
2. **Se corrigen tres defectos de producción:** el `.pa` está en gris `#6C757D` en las versiones claras (no es un color de la marca) y en blanco en la oscura (el brandbook ordena dorado); el `favicon.svg` no coincide con los PNG (N. navy sobre transparente, invisible en pestañas oscuras).
3. **Se completa el sistema:** cuatro monocromos, compacto oscuro, teclas del isotipo (favicon, avatar, maskable, apple-touch), submarca con descriptor definido y seis portadas para redes con texto convertido a trazos.
4. **Se restringe el sello circular** a interiores de documentos: un sello puede leerse como documento oficial y el sitio declara «despacho privado, no afiliado al Estado».

---

## 1. Auditoría de lo existente

| Archivo actual | Qué está bien | Hallazgo | Acción |
|---|---|---|---|
| `svg/logo-principal-navy.svg` · `svg/logo-compacto-navy.svg` | Trazos limpios; palabra en Playfair Display 500 mayúsculas; `.pa` cursiva minúscula sobre la línea base; altura de capital 71/100 = 0,708 em (coincide con la fuente) | `.pa` relleno `#6C757D` (gris de Bootstrap) | **Corregido:** `#7A5E31` (oro de texto) |
| `svg/logo-principal-blanco.svg` | Mismos trazos que la versión navy (verificado: paths idénticos) | Todo blanco: el `.pa` pierde el oro | **Corregido:** `.pa` `#C5A572` |
| Versiones monocromas | — | No existen | **Nuevas:** navy, negro, blanco, oro |
| `svg/isotipo-n-navy.svg` · `-blanco.svg` | Concepto «N.»: la N de Naturalízate con el punto de `.pa`. 85,1 × 72,2 unidades (1,18 : 1); legible a 16 px | Falta versión oro y negro; falta una **tecla** que lo haga independiente del fondo | **Nuevas:** `isotipo-oro`, `isotipo-negro`, `isotipo-tecla-navy`, `isotipo-tecla-oro`, `favicon-maskable`, `isotipo-tecla-navy-180` |
| `favicon.svg` · `favicon-*.png` · `apple-touch-icon.png` | Los PNG ya son tecla navy con N. blanco | El SVG no coincide (sin tecla, punto sin oro); el punto no es dorado en ningún formato | **Nuevo `favicon.svg`** en tecla (navy · N. blanco · punto oro); los PNG se reexportan cuando se apruebe |
| `svg/submarca-horizontal-*.svg` | Logotipo + descriptor a dos líneas | El descriptor no está definido en el brandbook y usa `#6C757D` | **Redefinido** (§6) |
| `svg/sello-circular-navy.svg` | Bien construido (dos anillos, texto circular, «N.» al centro) | Riesgo de lectura como sello oficial | **Restringido** (§9) |
| Cabecera de la web (`index.html`) | Usa `logo-principal-navy.svg` a 462 px dentro de un bloque de 129 px | El `.pa` se muestra gris; el bloque entero desaparece en Etapa 5 | Aplicación en §9 |

**Verificación técnica:** los paths de `logo-principal-navy.svg` y `logo-principal-blanco.svg` son idénticos (solo cambia el relleno), así que todas las variantes se derivan del mismo dibujo sin tocar una sola curva.

---

## 2. Sistema: versiones y uso

### 2.1 Logotipo principal (1054 × 139,9 unidades · altura de capital 71 · tinta 9,2 : 1)

| Archivo | Palabra | `.pa` | Fondo | Uso |
|---|---|---|---|---|
| `logotipo-claro.svg` | navy `#0D1B2A` | oro de texto `#7A5E31` | blancos, crema, grises | Cabecera web, membrete, tarjetas, documentos |
| `logotipo-oscuro.svg` | blanco | oro `#C5A572` | navy, fotos con velo ≥ 70 % | Pie de página, portadas, señalización, vídeo |
| `logotipo-mono-navy.svg` | navy | navy | cualquier claro | Tampografía, sello digital |
| `logotipo-mono-negro.svg` | `#111111` | `#111111` | papel | Impresión a una tinta, fax, prensa |
| `logotipo-mono-blanco.svg` | blanco | blanco | oscuro / foto | Reserva, grabado láser |
| `logotipo-mono-oro.svg` | `#C5A572` | `#C5A572` | oscuro | Hot stamping / foil |

### 2.2 Logotipo compacto (944 × 135,9 · interletrado reducido · 8,3 : 1)

Mismas seis variantes (`logotipo-compacto-*.svg`). Es la versión de la **cabecera web** (184 px de ancho ≈ 18 px de altura de letra) y del pie de documentos con poco espacio.

### 2.3 Regla de color (una sola, para todo el sistema)

> Sobre claro: palabra navy, `.pa` `#7A5E31`. Sobre oscuro: palabra blanca, `.pa` `#C5A572`.
> Un solo oro para claros y uno para oscuros — el mismo que el texto de la web (§7 de `ETAPA2-MARCA.md`).

`#8C6D3B` deja de usarse: solo alcanzaba 4,38:1 sobre crema y obligaba a mantener dos oros «oscuros». `#C5A572` nunca se usa como texto pequeño sobre claro (2,3:1); `#7A5E31` nunca sobre oscuro.

---

## 3. Construcción

- **Área de resguardo:** la altura de la «N» en los cuatro lados (regla del brandbook, se mantiene). En la práctica: logotipo a 180 px de ancho → 13 px libres alrededor.
- **Tamaños mínimos:**

| Versión | Pantalla | Impresión |
|---|---|---|
| Principal | 140 px de ancho | 32 mm |
| Compacto | 120 px de ancho | 28 mm |
| Submarca | 360 px de ancho | 80 mm |
| Isotipo «N.» | 28 px de alto | 7 mm |
| Tecla (favicon / avatar) | 16 px | — |

- **Alineación:** la línea base del logotipo es la referencia; el eslogan, el descriptor y cualquier texto vecino se apoyan en esa misma línea base (no en el centro de la caja).
- **Fuentes del sistema (solo para textos nuevos junto al logo):** Playfair Display 500 / itálica 500 · Inter 400 / 700. Ambas son SIL Open Font License: el uso de sus trazos en un logotipo está permitido.

---

## 4. Isotipo «N.» y teclas

| Archivo | Composición | Uso |
|---|---|---|
| `isotipo-navy.svg` · `-blanco.svg` · `-oro.svg` · `-negro.svg` | «N.» a un color, sin fondo | Marca de agua, cabeceras internas, pies, bordes |
| `isotipo-tecla-navy.svg` | Tecla navy (radios 22 %) · N. blanco · **punto oro** | **Avatar universal**: WhatsApp Business, Google Business Profile, LinkedIn, Instagram, firma de correo; favicon |
| `isotipo-tecla-oro.svg` | Tecla oro · N. y punto navy | Usos especiales: sello digital, portadas con foil |
| `favicon.svg` | Tecla navy en caja de 32 | `<link rel="icon" type="image/svg+xml">` |
| `favicon-maskable.svg` | Navy a sangrar, sin radios; símbolo en la zona segura del 80 % | `manifest` → `purpose: "maskable"` (Android) |
| `isotipo-tecla-navy-180.svg` | Tecla navy con radios mayores (iOS recorta) | `apple-touch-icon` |

**Por qué el punto es oro:** el punto es el `.pa` — el activo distintivo de la marca. En los PNG actuales es blanco y el símbolo pierde su vínculo con el logotipo.

**Foto de perfil profesional:** es una sesión real (dirección en §9 de `ETAPA2-MARCA.md`); no se sustituye por una imagen generada. Hasta que exista, el avatar es la tecla navy. Cuando exista: avatar = retrato (recorte cuadrado, rostro al 60 %), tecla = favicon y apps. **[pendiente]**

---

## 5. Submarca con descriptor — definición nueva

Logotipo + dos líneas a su derecha, sobre la misma caja vertical:

- Línea 1 — **«ABOGADO · NACIONALIDAD PANAMEÑA»** · Inter 700, mayúsculas, tracking 0,14 em, tamaño 0,30 × altura de capital.
- Línea 2 — **«Naturalización panameña · Evaluación jurídica de caso»** · Playfair itálica 500, tamaño 0,41 × altura de capital, en el oro que corresponda al fondo.

Archivos: `submarca-claro.svg`, `submarca-oscuro.svg`, `submarca-mono-navy.svg`, `submarca-mono-blanco.svg`.

**Dónde:** firma de correo, membrete, portada de informes y propuestas, plantilla de presentación. **Dónde no:** en la web (el descriptor lo dice el héroe) ni en la tarjeta (frente: logotipo; reverso: isotipo en tecla).

**Decisión para validar:** el texto del descriptor es nuevo (el actual no está documentado). Si el despacho prefiere otra fórmula (p. ej. solo «Abogado · Naturalización panameña»), se regenera en un minuto con el script.

---

## 6. Portadas para redes — un diseño, seis formatos

Fondo navy · logotipo a la izquierda · eslogan «Saber antes de empezar.» en Playfair itálica dorada a la derecha, sobre la misma línea base · filete dorado al 60 % · todo el texto convertido a trazos: son archivos finales, listos para exportar.

| Archivo | Formato | Particularidad |
|---|---|---|
| `portada-linkedin-personal.svg` | 1584 × 396 | Sin línea de contacto: la foto de perfil tapa abajo-izquierda |
| `portada-linkedin-empresa.svg` | 1128 × 191 | Solo logotipo + eslogan |
| `portada-x.svg` | 1500 × 500 | Logotipo + eslogan + filete |
| `portada-facebook.svg` | 820 × 312 | Logotipo reducido (formato estrecho) |
| `portada-google-business.svg` | 1024 × 576 | **Única con línea de contacto** (nada la tapa) |
| `portada-youtube.svg` | 1546 × 418 | Contenido dentro de la zona segura 1238 × 104 |

El script comprueba que logotipo + eslogan + holgura (64–80 px) quepan en cada formato y detiene la generación si no.

**Exportación:** `rsvg-convert -w 1584 portada-linkedin-personal.svg -O portada.png` (o Inkscape) — **[pendiente]** hasta la aprobación; también para favicon 16/32/48, `favicon-192.png`, `favicon-512.png`, `apple-touch-icon.png`.

---

## 7. Usos prohibidos

1. `.pa` en mayúsculas (`.PA`) o separado de la palabra.
2. `.pa` en gris o en un color que no sea el oro de la versión.
3. Estirar, condensar, rotar, contornear, sombrear o aplicar efectos.
4. Cambiar la serif por una sans.
5. Encuadrar el logotipo en una caja o añadirle línea inferior.
6. Logotipo claro sobre foto, o sobre cualquier fondo de contraste insuficiente.
7. Logotipo e isotipo juntos en el mismo bloque (el isotipo reemplaza, no acompaña).
8. El sello circular en la web, la publicidad o cualquier pieza pública.

---

## 8. Dónde entra cada versión

| Soporte | Versión | Tamaño | Etapa |
|---|---|---|---|
| Cabecera web (barra única) | compacto-claro | 184 px | 5 |
| Pie de página web | isotipo-tecla-navy + palabra en texto | tecla 56 px | 5 |
| Favicon / PWA | `favicon.svg`, maskable, PNG exportados | 16–512 px | 7 |
| WhatsApp Business · Google Business · LinkedIn | tecla-navy (avatar) + portadas | — | 7 |
| Tarjeta de presentación | principal-claro (frente) · tecla-navy (reverso) | 32 mm | 3 |
| Membrete · sobre · carpeta | submarca-claro / isotipo-navy | — | 3 |
| Firma de correo | tecla-navy 44 px + texto | — | 3 |
| Portada de informe · propuesta | principal-oscuro sobre banda navy | — | 3 |
| Sello circular | **solo** interior de informes, a 1 tinta, ≤ 30 mm | 3 |

---

## 9. Qué no cambia y por qué

- **Las letras del logotipo.** Están bien dibujadas y el despacho ya las usa; redibujarlas introduciría cambios imperceptibles hoy y costosos mañana (papelería, sellos, redes).
- **El concepto del isotipo.** «N.» es breve, propio y legible a 16 px; la mayoría de las firmas legales no tienen un símbolo que sobreviva a ese tamaño.
- **La palabra «Naturalízate» en mayúsculas con `.pa` cursiva minúscula.** Es el contraste formal que hace reconocible la marca; la mayúscula espaciada da institucionalidad, la cursiva da cercanía.
- **La regla de resguardo y los mínimos del brandbook.** No había motivo para cambiarlos.

---

## 10. Pendientes y riesgos

| # | Pendiente | Quién | Impacto |
|---|---|---|---|
| 1 | Aprobar el texto del descriptor de la submarca (§5) | Despacho | Bajo: se regenera |
| 2 | Exportar PNG (favicon 16/32/48/192/512, apple-touch 180, portadas) | Agencia, tras aprobación | Necesario para publicar |
| 3 | Sesión fotográfica real → avatar de perfil | Despacho | El avatar sigue siendo la tecla |
| 4 | Pantone / valores de imprenta para navy y oro | Imprenta | Solo papel |
| 5 | Revisión deontológica del sello circular y del descriptor «Abogado» | Despacho / colegio | Uso restringido hasta confirmar |
| 6 | Archivos fuente (AI/EPS/PDF), si existen | Despacho | No bloquean: los SVG son vectoriales finales |

**Riesgo técnico controlado:** los textos nuevos (eslogan, descriptor, contacto) se convirtieron a trazos desde las fuentes variables del repositorio aplicando el kerning GPOS (163 pares). Para imprenta que exija archivos nativos, se reexporta desde las fuentes de escritorio con el mismo resultado.

---

## 11. Criterio de validación de esta parte

- El `.pa` se ve dorado sobre claro y sobre oscuro, y gris en ningún archivo.
- El isotipo en tecla se reconoce a 16 px y coincide con el logotipo en tipografía.
- Las seis portadas comparten una sola composición y ninguna tiene solapamientos.
- Ningún archivo contiene una afirmación, un dato ni un símbolo que el despacho no pueda sostener (el sello queda restringido hasta la revisión deontológica).
