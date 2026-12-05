# Etapa 3 — Papelería y documentos institucionales

**Proyecto:** Naturalízate.pa · marca y landing para un despacho de nacionalidad panameña
**Fecha:** 5 dic 2026 · **Estado:** VALIDADA por el despacho el 5 dic 2026 (tarjeta centrada sobre crema, estructuras de propuesta e informe, sello como opción interior, prácticas de las plantillas confirmadas tal como están redactadas). Nada impreso ni publicado todavía.
**Sistema aplicado:** Etapa 2 validada (`ETAPA2-MARCA.md`, `ETAPA2-LOGOTIPO.md`)

**Entregables**

| Archivo | Qué es |
|---|---|
| `marca/propuesta-papeleria.html` | Vista previa autocontenida (`noindex`): las seis piezas impresas a escala, la firma de correo y los enlaces a las plantillas |
| `marca/svg/papeleria-*.svg` | 6 archivos vectoriales en milímetros reales, texto convertido a trazos, sangrado y marcas de corte donde hay fondo a sangre |
| `marca/firma-email.html` · `marca/firma-email-corta.html` | Firma de correo completa y corta, con estilos en línea (Gmail / Outlook / móvil) |
| `marca/plantilla-propuesta.html` | Propuesta / presupuesto, tamaño carta, cabecera y pie repetidos, imprimible a PDF |
| `marca/portada-informe.html` | Portada del Informe de Auditoría + estructura del informe + nota metodológica |
| `marca/plantilla-presentacion.html` | 8 diapositivas 16:9 para la llamada de Auditoría o la reunión de propuesta |
| `marca/generar-papeleria.py` | Script que genera las piezas impresas (reutiliza el motor de `generar-marca.py`) |
| Este documento | Decisiones, especificaciones de producción, reglas de uso y pendientes |

---

## 1. Decisiones de diseño

| Decisión | Qué se eligió | Por qué |
|---|---|---|
| Formato de tarjeta | 3,5 × 2 in (88,9 × 50,8 mm) | Es el formato de Panamá (junto con el papel carta) |
| Tarjeta: frente | Crema `#F8F4EC`, **todo centrado sobre el eje** | El logotipo manda arriba, el nombre debajo, el contacto al pie; el centrado es lo que espera un despacho y evita el solapamiento nombre / contacto en 89 mm |
| Tarjeta: reverso | Navy a sangre, solo isotipo «N.» (blanco, punto oro) y eslogan | Es la cara que queda sobre la mesa; un solo símbolo, un solo mensaje |
| Membrete | Carta, logotipo claro arriba-izquierda, contacto derecha, filete dorado, pie con eslogan + aviso legal | El cuerpo dispone de 45–245 mm; la continuación solo lleva el compacto |
| Sobre | #10 (104,8 × 241,3 mm), remite arriba-izquierda, isotipo abajo-derecha | Deja libre la zona de la ventana |
| Carpeta | Carta, cubierta navy con logotipo oscuro, eslogan, filete y tecla oro | Es la pieza «premium» que acompaña la Auditoría y las propuestas en papel |
| Firma de correo | Tabla con estilos en línea, tecla 56 px, Georgia / Arial, cuatro líneas | Lo único que respetan todos los clientes de correo; sin banners ni iconos |
| Plantillas | HTML + CSS de impresión (carta), campos entre corchetes | Se abren en el navegador, se rellenan y se imprimen a PDF; Word/PowerPoint nativos después de aprobar |

**Regla común:** ninguna pieza lleva promesas de resultado, cifras ni testimonios. El aviso «Despacho privado. No afiliado al Estado panameño. La información es general y no garantiza un resultado» va en el pie del membrete y en la portada de la propuesta.

---

## 2. Inventario

| Pieza | Archivo | Medida | Sangrado | Contenido |
|---|---|---|---|---|
| Tarjeta · frente | `papeleria-tarjeta-frente.svg` | 88,9 × 50,8 mm | 3 mm + marcas | Logotipo claro · «Lic. Alfonso Villarreal» · «Abogado · Nacionalidad panameña» · WhatsApp · correo · dirección |
| Tarjeta · reverso | `papeleria-tarjeta-reverso.svg` | 88,9 × 50,8 mm | 3 mm + marcas | Isotipo N. blanco + punto oro · «Saber antes de empezar.» |
| Membrete · 1.ª página | `papeleria-membrete-primera.svg` | 215,9 × 279,4 mm | — | Logotipo claro 5,2 mm · contacto · filete dorado · pie |
| Membrete · continuación | `papeleria-membrete-continuacion.svg` | 215,9 × 279,4 mm | — | Logotipo compacto derecha · filete gris · pie |
| Sobre #10 | `papeleria-sobre-10.svg` | 104,8 × 241,3 mm (horizontal) | — | Logotipo claro 4,6 mm · línea de contacto · isotipo 7 mm |
| Carpeta | `papeleria-carpeta.svg` | 241,3 × 304,8 mm | 3 mm + marcas | Logotipo oscuro 10 mm · eslogan 6,2 mm · filete · tecla oro 26 mm · contacto |
| Firma completa | `firma-email.html` | ≤ 460 px | — | Tecla 56 px · nombre · especialidad · contacto · eslogan |
| Firma corta | `firma-email-corta.html` | ≤ 520 px | — | Tecla 40 px · nombre · eslogan · WhatsApp · correo |
| Propuesta / presupuesto | `plantilla-propuesta.html` | Carta | — | Portada + 7 secciones (ver §4) |
| Informe de Auditoría | `portada-informe.html` | Carta | — | Portada navy + estructura de 10 secciones + nota metodológica + cierre |
| Presentación | `plantilla-presentacion.html` | 13,333 × 7,5 in | — | 8 diapositivas (ver §4) |

---

## 3. Especificaciones de producción

| Pieza | Papel | Acabado | Tintas |
|---|---|---|---|
| Tarjeta | 350 g/m² (crema para el frente) | Mate o soft-touch | Navy + oro (2 tintas directas o CMYK); reverso navy a sangre |
| Membrete / sobre | 100–120 g/m² blanco o crema, igual al correo | Láser | Navy + oro |
| Carpeta | Cartulina 350–400 g/m² | Laminado mate; tecla oro en foil opcional | Navy a sangre + oro |

- **Archivos:** RGB con los HEX de la marca; la imprenta convierte a CMYK o define Pantone **[pendiente]**. Todo el texto es vectorial: no hay que instalar fuentes.
- **Marcas de corte:** solo en tarjeta y carpeta (únicas piezas con fondo a sangre). El área de impresión es la interior; el sangrado es de 3 mm.
- **Reexportación:** `marca/generar-papeleria.py` regenera las seis piezas si cambia un dato (teléfono, dirección, nombre) — se edita una constante y se vuelve a ejecutar.

---

## 4. Contenido de las plantillas

### 4.1 Propuesta / presupuesto (`plantilla-propuesta.html`)

Portada (referencia, cliente, fecha, validez) y siete secciones: **01** Resumen de su situación · **02** Lo que recomendamos — con dos redacciones alternativas: **A** «el caso puede avanzar» y **B** «no recomendamos presentar en este momento» (la postura de *decir que no*, por escrito) · **03** Alcance por etapas con plazos · **04** Honorarios y forma de pago (la Auditoría de US$49 figura como pagada) · **Qué incluye / qué no incluye** · **05** Riesgos y salvedades · **06** Cómo empezamos (4 pasos) · **07** Aceptación con dos líneas de firma.

### 4.2 Informe de Auditoría (`portada-informe.html`)

Portada navy («Informe de evaluación de su caso», cliente, fecha, referencia, confidencialidad) y la **estructura de diez secciones**: información recibida · situación migratoria · documentación revisada · requisitos aplicables · análisis requisito por requisito (cumple / con salvedades / no cumple / no acreditado) · riesgos y obstáculos · alternativas · **recomendación (una sola)** · siguientes pasos · anexo. Cierra con la nota metodológica (basado en lo recibido, normativa a la fecha, sin garantía) y la firma. El **sello circular** aparece solo aquí, como opción marcada para la revisión deontológica.

### 4.3 Presentación (`plantilla-presentacion.html`)

Ocho diapositivas 16:9: portada · «En los próximos veinte minutos» · su situación (ficha + cifra grande) · lo que encontramos (cumple / con salvedades / no cumple / documentación) · riesgos y qué los resuelve (tabla) · **recomendación** (navy, una frase) · honorarios y pasos (tabla + 4 pasos) · cierre (contacto y un solo botón: «Aceptar la propuesta»). Una idea por diapositiva, ningún icono decorativo, ninguna cifra que no venga del caso.

---

## 5. Reglas de uso

1. El sello circular no aparece en ninguna pieza pública (web, redes, tarjeta, carpeta, sobre). Solo interior del informe, si se autoriza.
2. El isotipo nunca acompaña al logotipo en la misma cara: el frente de la tarjeta lleva logotipo, el reverso isotipo.
3. La tarjeta no lleva «Naturalízate.pa» escrito aparte del logotipo ni lemas distintos del eslogan.
4. La firma de correo no lleva imágenes distintas de la tecla ni citas legales largas; el aviso legal va solo en los documentos.
5. Toda cifra de la presentación y de la propuesta sale del caso o de la tarifa del despacho; ninguna se estima.
6. Las plantillas se imprimen a PDF con márgenes «Ninguno» (ya traen sus márgenes) y tamaño carta; la presentación, 13,333 × 7,5 in.

---

## 6. Pendientes

| # | Pendiente | Quién | Bloquea |
|---|---|---|---|
| 1 | Aprobar el diseño de las seis piezas y las tres plantillas | Despacho | Imprenta |
| 2 | Confirmar los datos impresos (nombre, título, WhatsApp, correo, dirección) — son los del sitio | Despacho | Imprenta |
| 3 | Exportar `isotipo-tecla-navy.png` (112 × 112) y publicarlo con el sitio para la firma de correo | Agencia, tras aprobar | Firma |
| 4 | Valores Pantone / perfil CMYK | Imprenta | Papel |
| 5 | Revisión deontológica: sello circular, descriptor «Abogado», redacción de la sección «Qué no incluye» | Despacho / colegio | Sello |
| 6 | ~~Prácticas marcadas `[confirmar]`~~ — confirmadas por el despacho el 5 dic 2026; se retira la marca al aplicar | Agencia | — |
| 7 | Versiones nativas Word / PowerPoint | Agencia, tras aprobar | Uso diario |

---

## 7. Criterio de validación de esta etapa

- Las seis piezas se reconocen como un solo sistema (misma paleta, misma serif, mismo oro) y ninguna parece de otra firma.
- La tarjeta se lee en tres segundos: logotipo, nombre, contacto.
- La propuesta permite decir «no» por escrito con la misma dignidad que «sí».
- El informe deja clara la diferencia entre hecho, requisito y recomendación.
- Nada inventado; todo lo que es práctica del despacho está marcado `[confirmar]`.
