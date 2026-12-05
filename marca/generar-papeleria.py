#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar-papeleria.py — Etapa 3: papelería impresa en SVG (unidades = mm reales).

Piezas: tarjeta (frente/reverso), membrete (1.ª página / continuación), sobre #10,
carpeta tamaño carta. Las piezas con fondo a sangrar llevan 3 mm de sangrado y marcas
de corte. Todo el texto está convertido a trazos (reutiliza el motor de generar-marca.py).

Uso (desde la raíz del repositorio):  /tmp/venv/bin/python marca/generar-papeleria.py
Salidas: marca/svg/papeleria-*.svg · marca/propuesta-papeleria.html
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("gm", ROOT / "marca" / "generar-marca.py")
gm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gm)

NAVY, WHITE, GOLD, GOLD_TEXT, CREAM, ON_NAVY = gm.NAVY, gm.WHITE, gm.GOLD, gm.GOLD_TEXT, gm.CREAM, gm.ON_NAVY
SLATE = "#5C6772"
INK = "#212529"
LINE = "#DEE2E6"
PLAYFAIR, PLAYFAIR_IT, INTER = gm.PLAYFAIR, gm.PLAYFAIR_IT, gm.INTER
SLOGAN = gm.SLOGAN

# ---- Datos de contacto (tomados literalmente del sitio) -------------------------
NOMBRE = "Lic. Alfonso Villarreal"
TITULO = "Abogado · Nacionalidad panameña"
WHATSAPP = "WhatsApp +507 6255-7583"
EMAIL = "villarreallawyers@proton.me"
DIRECCION = "Scotia Plaza, Piso 7 · Avenida Federico Boyd · Ciudad de Panamá"
DIRECCION_CORTA = "Scotia Plaza, Piso 7 · Ciudad de Panamá"
LEGAL = "Despacho privado. No afiliado al Estado panameño. La información es general y no garantiza un resultado."

wm = gm.build_wordmarks()
iso = gm.build_isotipo()
TX, TY = gm.parse_translate(wm["tr"])            # (10, 107.8) → línea base del logotipo
CTX, CTY = gm.parse_translate(wm["trc"])          # compacto
C_INK = gm.bbox(wm["dc_wm"]); C_PA = gm.bbox(wm["dc_pa"])
ISO_BASE_Y = 80.8  # línea base de la N en coords del viewBox del isotipo (tr = translate(6, 80.8))
COMPACT_W = (max(C_PA[2], C_INK[2]) - min(C_PA[0], C_INK[0]))   # ancho de tinta del compacto en unidades de path

OUT = ROOT / "marca" / "svg"
OUT.mkdir(parents=True, exist_ok=True)
FILES: dict[str, str] = {}


def f(v: float) -> str:
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ---- Colocadores (mm) ------------------------------------------------------------
def wordmark(x_left, baseline, cap, c_wm, c_pa):
    k = cap / wm["cap"]
    txk = x_left - wm["ink"][0] * k
    tyk = baseline - TY * k
    return gm.paths_svg([wm["d_wm"], wm["d_pa"]], [c_wm, c_pa], f"translate({f(txk)},{f(tyk)}) scale({k:.5f}) {wm['tr']}"), (wm["ink"][2] - wm["ink"][0]) * k


def wordmark_compacto(x_left, baseline, cap, c_wm, c_pa):
    k = cap / wm["cap"]
    x0 = min(C_INK[0], C_PA[0]) + CTX
    txk = x_left - x0 * k
    tyk = baseline - CTY * k
    return gm.paths_svg([wm["dc_wm"], wm["dc_pa"]], [c_wm, c_pa], f"translate({f(txk)},{f(tyk)}) scale({k:.5f}) {wm['trc']}")


def isotipo(x_left, baseline, cap, c_n, c_dot=None):
    k = cap / 71.0
    txk = x_left - iso["x0"] * k
    tyk = baseline - ISO_BASE_Y * k
    return gm.paths_svg([iso["d_n"], iso["d_dot"]], [c_n, c_dot or c_n], f"translate({f(txk)},{f(tyk)}) scale({k:.5f}) {iso['tr']}")


def tecla(x, y, size, fill_tile, fill_n, fill_dot, radius_ratio=0.22, symbol_ratio=0.62):
    s = size * symbol_ratio / iso["iw"]
    left = x + (size - iso["iw"] * s) / 2 - iso["x0"] * s
    top = y + (size - iso["ih"] * s) / 2 - iso["y0"] * s
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(size)}" height="{f(size)}" rx="{f(size * radius_ratio)}" fill="{fill_tile}"/>'
            + gm.paths_svg([iso["d_n"], iso["d_dot"]], [fill_n, fill_dot], f"translate({f(left)},{f(top)}) scale({s:.5f}) {iso['tr']}"))


def text(fontfile, wght, s, size, x, baseline, fill, tracking=0.0, align="left"):
    d, w = gm.text_path(fontfile, wght, s, size, tracking)
    xx = x if align == "left" else (x - w if align == "right" else x - w / 2)
    return f'<g transform="translate({f(xx)},{f(baseline)})"><path d="{d}" fill="{fill}"/></g>', w


def rule(x1, y, x2, color, w=0.25, opacity=1.0):
    return f'<rect x="{f(min(x1, x2))}" y="{f(y)}" width="{f(abs(x2 - x1))}" height="{f(w)}" fill="{color}" opacity="{opacity}"/>'


def svg_mm(name, W, H, title, desc, body, bleed=0.0, marks=False):
    off = bleed + (5.0 if marks else 0.0)
    cw, ch = W + 2 * off, H + 2 * off
    out = [f'<g transform="translate({f(off)},{f(off)})">{body}</g>']
    if marks:
        mk = f'<g stroke="{SLATE}" stroke-width="0.15" fill="none">'
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx = 0 if sx < 0 else W
                cy = 0 if sy < 0 else H
                x1, x2 = (cx - sx * (bleed + 1.0), cx - sx * (bleed + 4.5))
                y1, y2 = (cy - sy * (bleed + 1.0), cy - sy * (bleed + 4.5))
                mk += f'<line x1="{f(x1)}" y1="{f(cy)}" x2="{f(x2)}" y2="{f(cy)}"/><line x1="{f(cx)}" y1="{f(y1)}" x2="{f(cx)}" y2="{f(y2)}"/>'
        out.append(mk + "</g>")
    content = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(cw)}mm" height="{f(ch)}mm" viewBox="0 0 {f(cw)} {f(ch)}" role="img">'
               f"<title>{title}</title><desc>{desc}</desc>{''.join(out)}</svg>\n")
    (OUT / name).write_text(content, encoding="utf-8")
    FILES[name] = content
    gm.FILES[name] = content
    return content


# =================================================================================
# TARJETA 3,5 × 2 in (88,9 × 50,8 mm) · sangrado 3 mm · marcas
# =================================================================================
def tarjeta():
    W, H = 88.9, 50.8
    cx = W / 2
    # ---- frente: crema ----
    b = f'<rect x="-3" y="-3" width="{W + 6}" height="{H + 6}" fill="{CREAM}"/>'
    wm_svg, wm_w = wordmark(0, 17.0, 3.6, NAVY, GOLD_TEXT)
    b += f'<g transform="translate({f(cx - wm_w / 2)},0)">{wm_svg}</g>'
    b += text(PLAYFAIR, 500, NOMBRE, 3.7, cx, 30.5, NAVY, align="center")[0]
    b += text(INTER, 400, TITULO, 2.35, cx, 34.9, SLATE, tracking=0.08, align="center")[0]
    b += text(INTER, 400, f"{WHATSAPP}  ·  {EMAIL}", 2.3, cx, 41.6, NAVY, align="center")[0]
    b += text(INTER, 400, DIRECCION, 2.3, cx, 45.4, SLATE, align="center")[0]
    svg_mm("papeleria-tarjeta-frente.svg", W, H, "Naturalízate.pa · tarjeta de presentación, frente",
           "88,9 × 50,8 mm (3,5 × 2 in). Fondo crema #F8F4EC; logotipo claro centrado; nombre, título y contacto centrados.", b, bleed=3, marks=True)

    # ---- reverso: navy ----
    b = f'<rect x="-3" y="-3" width="{W + 6}" height="{H + 6}" fill="{NAVY}"/>'
    iso_svg = isotipo(0, 27.5, 7.6, WHITE, GOLD)
    iso_w = iso["iw"] * 7.6 / 71.0
    b += f'<g transform="translate({f(cx - iso_w / 2)},0)">{iso_svg}</g>'
    b += text(PLAYFAIR_IT, 500, SLOGAN, 3.3, cx, 38.0, GOLD, align="center")[0]
    svg_mm("papeleria-tarjeta-reverso.svg", W, H, "Naturalízate.pa · tarjeta de presentación, reverso",
           "Fondo navy #0D1B2A a sangrar; isotipo N. blanco con punto dorado; eslogan en Playfair itálica dorada.", b, bleed=3, marks=True)


# =================================================================================
# MEMBRETE · tamaño carta (215,9 × 279,4 mm)
# =================================================================================
def membrete():
    W, H = 215.9, 279.4
    L, R = 22.0, W - 22.0
    footer = (rule(L, 251.5, R, LINE, 0.2)
              + text(PLAYFAIR_IT, 500, SLOGAN, 2.9, L, 258.5, GOLD_TEXT)[0]
              + text(INTER, 400, LEGAL, 2.05, R, 258.5, SLATE, align="right")[0])
    # 1.ª página
    b = wordmark(L, 27.0, 5.2, NAVY, GOLD_TEXT)[0]
    b += text(INTER, 400, f"{WHATSAPP}  ·  {EMAIL}", 2.5, R, 17.5, NAVY, align="right")[0]
    b += text(INTER, 400, DIRECCION, 2.5, R, 21.4, SLATE, align="right")[0]
    b += rule(L, 31.5, R, GOLD, 0.3)
    b += footer
    svg_mm("papeleria-membrete-primera.svg", W, H, "Naturalízate.pa · membrete, primera página",
           "Tamaño carta 215,9 × 279,4 mm. Logotipo claro arriba a la izquierda, contacto a la derecha, filete dorado, pie con eslogan y aviso legal.", b)
    # continuación: logotipo compacto a la derecha
    k = 3.4 / wm["cap"]
    cw = COMPACT_W * k
    b = f'<g transform="translate({f(R - cw)},0)">{wordmark_compacto(0, 22.0, 3.4, NAVY, GOLD_TEXT)}</g>'
    b += rule(L, 27.0, R, LINE, 0.2)
    b += footer
    svg_mm("papeleria-membrete-continuacion.svg", W, H, "Naturalízate.pa · membrete, páginas de continuación",
           "Logotipo compacto arriba a la derecha, filete gris, mismo pie que la primera página.", b)


# =================================================================================
# SOBRE #10 (4 1/8 × 9 1/2 in = 104,8 × 241,3 mm), horizontal
# =================================================================================
def sobre():
    W, H = 241.3, 104.8
    iw = iso["iw"] * 7.0 / 71.0
    b = wordmark(16.0, 24.0, 4.6, NAVY, GOLD_TEXT)[0]
    b += text(INTER, 400, f"{WHATSAPP}  ·  {EMAIL}  ·  {DIRECCION_CORTA}", 2.3, 16.0, 30.5, SLATE)[0]
    b += f'<g transform="translate({f(W - 16.0 - iw)},0)">{isotipo(0, 94.0, 7.0, NAVY, GOLD_TEXT)}</g>'
    svg_mm("papeleria-sobre-10.svg", W, H, "Naturalízate.pa · sobre #10, anverso",
           "Sobre #10 (104,8 × 241,3 mm) en horizontal. Logotipo claro y línea de contacto arriba a la izquierda (zona libre de la ventana); isotipo abajo a la derecha.", b)


# =================================================================================
# CARPETA tamaño carta (9,5 × 12 in = 241,3 × 304,8 mm) · sangrado · marcas
# =================================================================================
def carpeta():
    W, H = 241.3, 304.8
    L = 24.0
    b = f'<rect x="-3" y="-3" width="{W + 6}" height="{H + 6}" fill="{NAVY}"/>'
    b += wordmark(L, 46.0, 10.0, WHITE, GOLD)[0]
    b += text(PLAYFAIR_IT, 500, SLOGAN, 6.2, L, 62.0, GOLD)[0]
    b += rule(L, 70.0, W - 24.0, GOLD, 0.3, 0.7)
    b += tecla(W - 24.0 - 26.0, 24.0, 26.0, GOLD, NAVY, NAVY)
    b += text(INTER, 400, f"{WHATSAPP}  ·  {EMAIL}  ·  {DIRECCION}", 2.7, L, 282.0, ON_NAVY)[0]
    svg_mm("papeleria-carpeta.svg", W, H, "Naturalízate.pa · carpeta tamaño carta",
           "Carpeta 241,3 × 304,8 mm. Cubierta navy a sangrar; logotipo oscuro, eslogan, filete dorado, tecla oro con el isotipo y línea de contacto.", b, bleed=3, marks=True)


# =================================================================================
# VISTA PREVIA
# =================================================================================
def preview():
    def shot(name, caption, width="100%", bg="#fff"):
        return f'<figure class="shot" style="background:{bg}">{gm.inline(name, width)}<figcaption>{caption}</figcaption></figure>'

    firma = '''<table cellpadding="0" cellspacing="0" border="0" style="font-family:Georgia,'Times New Roman',serif;color:#0D1B2A">
<tr><td style="padding-right:16px;vertical-align:middle"><svg width="56" height="56" viewBox="0 0 512 512" aria-hidden="true"><rect width="512" height="512" rx="112.64" fill="#0D1B2A"/><g transform="translate(LEFT,TOP) scale(S) translate(6,80.8)"><path d="DN" fill="#FFFFFF"/><path d="DD" fill="#C5A572"/></g></svg></td>
<td style="vertical-align:middle;line-height:1.35">
<div style="font-size:17px;font-weight:600">Lic. Alfonso Villarreal</div>
<div style="font-size:12px;color:#7A5E31;letter-spacing:.06em;text-transform:uppercase">Abogado · Nacionalidad panameña</div>
<div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;color:#5C6772;margin-top:6px">WhatsApp +507 6255-7583 &nbsp;·&nbsp; <a href="mailto:villarreallawyers@proton.me" style="color:#0D1B2A;text-decoration:none">villarreallawyers@proton.me</a><br>Scotia Plaza, Piso 7 · Avenida Federico Boyd · Ciudad de Panamá</div>
<div style="font-size:12px;font-style:italic;color:#7A5E31;margin-top:6px">Saber antes de empezar.</div>
</td></tr></table>'''
    s_tile = 56 * 0.62 / iso["iw"]
    firma = firma.replace("LEFT", f(iso["x0"] and (56 - iso["iw"] * s_tile) / 2 - iso["x0"] * s_tile)).replace("TOP", f((56 - iso["ih"] * s_tile) / 2 - iso["y0"] * s_tile)).replace("S", f"{s_tile:.5f}").replace('"DN"', f'"{iso["d_n"]}"').replace('"DD"', f'"{iso["d_dot"]}"')

    html = f'''<!doctype html>
<html lang="es-PA"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><meta name="robots" content="noindex, nofollow"/><meta name="theme-color" content="{NAVY}"/>
<title>Papelería y documentos · Etapa 3 — Naturalízate.pa</title>
<style>
  :root{{--navy:{NAVY};--gold:{GOLD};--gold-text:{GOLD_TEXT};--cream:{CREAM};--slate:#5C6772;--on-navy:{ON_NAVY};--gray:#F1F3F5;--line:#E9ECEF}}
  *{{box-sizing:border-box}} body{{margin:0;color:#212529;background:#fff;font:400 15px/1.65 -apple-system,"Segoe UI",Inter,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
  .fit svg{{width:100%;height:auto;display:block}}
  .notice{{background:var(--cream);border-bottom:1px solid var(--gold);color:var(--gold-text);font-size:13px;font-weight:700}} .notice div{{width:min(100% - 48px,1180px);margin:0 auto;display:flex;flex-wrap:wrap;gap:4px 18px;padding:10px 0}}
  .board-nav{{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line)}} .board-nav div{{width:min(100% - 48px,1180px);margin:0 auto;display:flex;flex-wrap:wrap;gap:4px 16px;padding:10px 0;font-size:13px}}
  .board-nav strong{{color:var(--navy);margin-right:10px;font-family:Georgia,serif;font-size:15px}} .board-nav a{{color:#1B3A57;text-decoration:none;font-weight:700}} .board-nav a:hover{{text-decoration:underline;text-underline-offset:3px}}
  .wrap{{width:min(100% - 48px,1180px);margin:0 auto}} section{{padding:72px 0;border-top:1px solid var(--line)}} section.gray{{background:var(--gray)}}
  .eyebrow{{display:inline-block;color:var(--gold-text);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}}
  h2{{margin:8px 0 10px;color:var(--navy);font:500 30px/1.2 Georgia,serif}} .lead{{margin:0 0 26px;max-width:72ch;color:var(--slate);font-size:16px}}
  .grid{{display:grid;gap:18px}} .g2{{grid-template-columns:1fr 1fr}} .g3{{grid-template-columns:repeat(3,1fr)}}
  .shot{{margin:0;padding:22px;border-radius:12px;border:1px solid var(--line);background:#fff}} .shot.dark{{background:var(--navy)}} .shot figcaption{{margin-top:14px;font-size:12.5px;color:var(--slate);line-height:1.45}}
  table{{width:100%;border-collapse:collapse;font-size:14px}} th,td{{text-align:left;vertical-align:top;padding:10px 12px;border-top:1px solid var(--line)}} th{{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--slate)}} td code{{font-size:12.5px;color:#1B3A57}}
  .pend{{display:inline-block;padding:1px 7px;border:1px dashed var(--gold);border-radius:4px;color:var(--gold-text);font-size:11.5px;font-weight:700;letter-spacing:.04em}}
  .card{{border:1px solid var(--line);border-radius:12px;padding:24px;background:#fff}} .card h3{{margin:0 0 10px;color:var(--navy);font:500 20px/1.3 Georgia,serif}} .card p{{margin:0 0 10px;font-size:14px;color:var(--slate)}} .card ul{{margin:0;padding-left:18px;font-size:14px;color:var(--slate)}} .card li{{margin:4px 0}}
  .card a{{color:#1B3A57;font-weight:700}} .frames iframe{{width:100%;height:560px;border:1px solid var(--line);border-radius:8px;background:#fff}}
  .note{{margin-top:22px;font-size:14px;color:var(--slate);max-width:80ch}} .note b{{color:var(--navy)}}
  @media (max-width:960px){{.g2,.g3{{grid-template-columns:1fr}}}}
</style></head>
<body>
<div class="notice"><div><span>Papelería y documentos · Etapa 3</span><span>Propuesta — no aplicada a nada público</span><span>Archivo autocontenido, noindex</span></div></div>
<nav class="board-nav"><div><strong>Naturalízate.pa</strong><a href="#tarjeta">Tarjeta</a><a href="#membrete">Membrete</a><a href="#sobre">Sobre</a><a href="#carpeta">Carpeta</a><a href="#firma">Firma de correo</a><a href="#plantillas">Plantillas</a><a href="#spec">Especificaciones</a></div></nav>

<section id="tarjeta"><div class="wrap">
  <span class="eyebrow">01 · Tarjeta de presentación</span>
  <h2>Frente crema con los datos; reverso navy con el símbolo</h2>
  <p class="lead">3,5 × 2 in (88,9 × 50,8 mm), formato de Panamá. Todo centrado sobre el eje: el logotipo manda arriba, el nombre y el contacto debajo. El reverso solo lleva el isotipo y el eslogan — es la cara que queda sobre la mesa.</p>
  <div class="grid g2">
    {shot("papeleria-tarjeta-frente.svg", "Frente · crema #F8F4EC · logotipo claro · nombre en Playfair 500 (10,5 pt) · contacto en Inter (6,5 pt)", "100%", "#fff")}
    {shot("papeleria-tarjeta-reverso.svg", "Reverso · navy a sangrar · isotipo N. blanco con punto dorado · eslogan en itálica dorada", "100%", "#fff")}
  </div>
  <p class="note"><b>Archivo:</b> incluye 3 mm de sangrado y marcas de corte; el área impresa es la interior. <b>Papel:</b> 300–350 g/m², acabado mate o soft-touch; el reverso en tinta directa o laminado navy.</p>
</div></section>

<section id="membrete" class="gray"><div class="wrap">
  <span class="eyebrow">02 · Membrete</span>
  <h2>Dos páginas: la primera presenta, las siguientes acompañan</h2>
  <p class="lead">Tamaño carta (215,9 × 279,4 mm), márgenes de 22 mm. La primera página lleva el logotipo, el contacto y el filete dorado; las de continuación solo el logotipo compacto. El pie es idéntico en ambas: eslogan a la izquierda, aviso legal a la derecha.</p>
  <div class="grid g2">
    {shot("papeleria-membrete-primera.svg", "Primera página · logotipo claro (altura de letra 5,2 mm) · contacto Inter 7 pt · filete dorado 0,3 mm")}
    {shot("papeleria-membrete-continuacion.svg", "Continuación · logotipo compacto a la derecha · filete gris · mismo pie")}
  </div>
  <p class="note"><b>Uso:</b> el despacho redacta en Word o Google Docs sobre esta hoja (se entrega también como plantilla HTML para imprimir a PDF). El cuerpo empieza en y = 45 mm y termina en y = 245 mm.</p>
</div></section>

<section id="sobre"><div class="wrap">
  <span class="eyebrow">03 · Sobre #10</span>
  <h2>Remite arriba a la izquierda, símbolo abajo a la derecha</h2>
  <p class="lead">4 1/8 × 9 1/2 in (104,8 × 241,3 mm), el estándar de Panamá para cartas. La ventana (si el sobre es de ventana) queda libre: nada de texto en el tercio inferior izquierdo.</p>
  {shot("papeleria-sobre-10.svg", "Anverso · logotipo claro (4,6 mm) · línea de contacto Inter 6,5 pt · isotipo navy con punto oro 7 mm")}
  <p class="note"><b>Papel:</b> 100–120 g/m² blanco o crema, igual al membrete. <b>Solapa:</b> sin imprimir (o con el isotipo en navy al 40 %, opcional).</p>
</div></section>

<section id="carpeta" class="gray"><div class="wrap">
  <span class="eyebrow">04 · Carpeta para documentos</span>
  <h2>La cubierta navy que entrega el despacho</h2>
  <p class="lead">9,5 × 12 in (241,3 × 304,8 mm) para hojas tamaño carta. Fondo navy a sangrar, logotipo oscuro grande, eslogan y filete dorado; la tecla oro con el isotipo arriba a la derecha. Es la pieza que acompaña la Auditoría y las propuestas en papel.</p>
  {shot("papeleria-carpeta.svg", "Cubierta · navy · logotipo oscuro (altura de letra 10 mm) · eslogan 6,2 mm · tecla oro 26 mm · contacto Inter 7,6 pt", "min(100%, 720px)", "#fff")}
  <p class="note"><b>Papel:</b> cartulina 350–400 g/m², laminado mate. <b>Sueltas:</b> dos bolsillos interiores (opcional) con el isotipo navy en bajo contraste.</p>
</div></section>

<section id="firma"><div class="wrap">
  <span class="eyebrow">05 · Firma de correo</span>
  <h2>Una firma que se ve igual en Gmail, Outlook y el móvil</h2>
  <p class="lead">Tabla con estilos en línea (lo único que respetan todos los clientes de correo), Georgia como serif del sistema, tecla del isotipo como imagen de 56 px, cuatro líneas: nombre, especialidad, contacto, eslogan. Nada de banners, ni iconos, ni citas legales largas.</p>
  <div class="grid g2">
    <div class="card"><h3>Así se ve</h3><div style="padding:18px 0">{firma}</div></div>
    <div class="card"><h3>Cómo se instala</h3>
      <ul><li>Imagen: <code>isotipo-tecla-navy.png</code> 112 × 112 px (se ve a 56) publicada en el dominio del despacho. <span class="pend">pendiente exportar y publicar</span></li>
      <li>Gmail: Ajustes → Firma → pegar el HTML de <code>firma-email.html</code> con una extensión de HTML o pegar la vista previa directamente.</li>
      <li>Outlook: Archivo → Opciones → Correo → Firmas → pegar.</li>
      <li>WhatsApp Business y Google Business: el avatar es la misma tecla (SVG → PNG 500 × 500).</li>
      <li>Variante corta para respuestas: <code>firma-email-corta.html</code> (nombre · WhatsApp · eslogan).</li></ul>
      <p style="margin-top:12px"><a href="firma-email.html">Abrir firma-email.html</a> · <a href="firma-email-corta.html">corta</a></p></div>
  </div>
</div></section>

<section id="plantillas" class="gray"><div class="wrap frames">
  <span class="eyebrow">06 · Plantillas de documentos</span>
  <h2>Propuesta, informe de Auditoría y presentación</h2>
  <p class="lead">HTML con CSS de impresión (tamaño carta): se abren en el navegador, se rellenan los campos entre corchetes y se imprimen a PDF. La portada del informe es una página navy con el logotipo; el sello circular no aparece en ninguna pieza pública.</p>
  <div class="grid g3">
    <div class="card"><h3>Propuesta / presupuesto</h3><p>Portada, resumen del caso, alcance, honorarios y pago, qué incluye y qué no, próximos pasos, aceptación.</p><a href="plantilla-propuesta.html">Abrir</a></div>
    <div class="card"><h3>Informe de Auditoría</h3><p>Portada navy + estructura del informe (situación, documentación, riesgos, alternativas, recomendación, próximos pasos).</p><a href="portada-informe.html">Abrir</a></div>
    <div class="card"><h3>Presentación</h3><p>8 diapositivas 16:9 para acompañar la llamada: situación, qué encontramos, opciones, honorarios, próximos pasos.</p><a href="plantilla-presentacion.html">Abrir</a></div>
  </div>
  <p class="note"><b>PowerPoint / Word nativos:</b> <span class="pend">pendiente</span> hasta aprobar el diseño; requieren exportar el logotipo a PNG de alta resolución (se genera con el mismo sistema).</p>
</div></section>

<section id="spec"><div class="wrap">
  <span class="eyebrow">07 · Especificaciones de producción</span>
  <h2>Lo que necesita la imprenta</h2>
  <table><thead><tr><th>Pieza</th><th>Medida</th><th>Sangrado</th><th>Papel</th><th>Tintas</th><th>Archivo</th></tr></thead><tbody>
  <tr><td>Tarjeta frente</td><td>88,9 × 50,8 mm</td><td>3 mm + marcas</td><td>350 g/m² crema, mate</td><td>navy + oro (2 tintas o CMYK)</td><td><code>papeleria-tarjeta-frente.svg</code></td></tr>
  <tr><td>Tarjeta reverso</td><td>88,9 × 50,8 mm</td><td>3 mm + marcas</td><td>misma, reverso navy</td><td>navy a sangre + oro</td><td><code>papeleria-tarjeta-reverso.svg</code></td></tr>
  <tr><td>Membrete 1.ª / continuación</td><td>215,9 × 279,4 mm</td><td>— (sin fondos)</td><td>100–120 g/m² blanco o crema</td><td>navy + oro</td><td><code>papeleria-membrete-*.svg</code></td></tr>
  <tr><td>Sobre #10</td><td>104,8 × 241,3 mm</td><td>—</td><td>100–120 g/m²</td><td>navy + oro</td><td><code>papeleria-sobre-10.svg</code></td></tr>
  <tr><td>Carpeta</td><td>241,3 × 304,8 mm</td><td>3 mm + marcas</td><td>cartulina 350–400 g/m², laminado mate</td><td>navy a sangre + oro (foil opcional)</td><td><code>papeleria-carpeta.svg</code></td></tr>
  </tbody></table>
  <p class="note"><b>Color:</b> los archivos están en RGB con los HEX de la marca; la imprenta convierte a CMYK o usa las tintas Pantone que defina <span class="pend">pendiente</span>. <b>Vectorial:</b> todo el texto está convertido a trazos — no hace falta instalar fuentes. <b>Regla:</b> ninguna pieza lleva promesas de resultado ni datos no verificables; el aviso «Despacho privado. No afiliado al Estado panameño…» va en el pie del membrete.</p>
</div></section>

<footer><div class="wrap" style="padding:28px 0 48px;color:var(--slate);font-size:12.5px;border-top:1px solid var(--line)">Papelería y documentos · Etapa 3 del proyecto de marca · Naturalízate.pa · Archivo de demostración: no forma parte del sitio publicado, no está enlazado y lleva <code>noindex, nofollow</code>.</div></footer>
</body></html>'''
    html = html.replace("<body>", "<body>" + gm.defs_svg(), 1)
    (ROOT / "marca" / "propuesta-papeleria.html").write_text(html, encoding="utf-8")
    return len(html)


if __name__ == "__main__":
    tarjeta(); membrete(); sobre(); carpeta()
    n = preview()
    print("SVG papelería:", [k for k in FILES])
    print(f"propuesta-papeleria.html: {n/1024:.1f} KB")
    print(f"compacto ink: {C_INK} {C_PA} tr={wm['trc']}")
