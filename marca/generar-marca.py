#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar-marca.py — Sistema de logotipo Naturalízate.pa (Etapa 2, cierre).

Qué hace
  1. Toma los trazos YA vectorizados del logotipo (svg/*.svg del repositorio) y NO
     redibuja las letras: solo corrige colores y deriva versiones.
  2. Genera: versiones clara/oscura con el «.pa» dorado, monocromas (navy, negro,
     blanco, oro), teclas del isotipo «N.», favicon SVG (normal + maskable) y
     portadas para redes con el texto convertido a trazos (fontTools).
  3. Escribe marca/propuesta-logo.html (autocontenida, noindex) con todo incrustado.

Uso (desde la raíz del repositorio)
  python3 -m venv /tmp/venv && /tmp/venv/bin/pip install fonttools brotli
  /tmp/venv/bin/python marca/generar-marca.py

Entradas:  svg/logo-principal-navy.svg · svg/logo-compacto-navy.svg · svg/isotipo-n-navy.svg
           assets/fonts/*.woff2 (Playfair Display 500/itálica · Inter 400/700)
Salidas:   marca/svg/*.svg · marca/propuesta-logo.html
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "svg"
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "marca" / "svg"
OUT.mkdir(parents=True, exist_ok=True)

# ---- Paleta (Etapa 2 validada) -------------------------------------------------
NAVY = "#0D1B2A"
WHITE = "#FFFFFF"
GOLD = "#C5A572"        # oro sobre oscuro
GOLD_TEXT = "#7A5E31"   # oro sobre claro (mismo token que el texto pequeño)
BLACK = "#111111"
ON_NAVY = "#C6D1DB"
CREAM = "#F8F4EC"

SLOGAN = "Saber antes de empezar."
DESCRIPTOR_1 = "ABOGADO · NACIONALIDAD PANAMEÑA"
DESCRIPTOR_2 = "Naturalización panameña · Evaluación jurídica de caso"

PLAYFAIR = "playfair-display-latin-wght-normal.woff2"
PLAYFAIR_IT = "playfair-display-latin-wght-italic.woff2"
INTER = "inter-latin-wght-normal.woff2"


# ---- Lectura de los trazos existentes -------------------------------------------
def read_source(name: str):
    s = (SRC / name).read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    tr = re.search(r'<g transform="([^"]+)"', s).group(1)
    ds = re.findall(r'<path d="([^"]+)"', s)
    return vb, tr, ds


def parse_translate(tr: str):
    m = re.match(r"translate\(([-\d.]+),([-\d.]+)\)", tr)
    return float(m.group(1)), float(m.group(2))


# bbox aproximada de un path con comandos absolutos (M/L/H/V/Q/C/Z)
_NUM = re.compile(r"-?\d+\.?\d*(?:e-?\d+)?")


def bbox(d: str):
    toks = re.findall(r"[MLHVQCZ]|-?\d+\.?\d*(?:e-?\d+)?", d)
    xs: list[float] = []
    ys: list[float] = []
    cmd = None
    i = 0
    n = 0
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            continue
        if cmd in ("M", "L"):
            xs.append(float(t)); ys.append(float(toks[i + 1])); i += 2
        elif cmd == "H":
            xs.append(float(t)); i += 1
        elif cmd == "V":
            ys.append(float(t)); i += 1
        elif cmd in ("Q", "C"):
            k = 4 if cmd == "Q" else 6
            xs += [float(toks[i + j]) for j in range(0, k, 2)]
            ys += [float(toks[i + j]) for j in range(1, k, 2)]
            i += k
        else:
            i += 1
        n += 1
        if n > 200000:
            break
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None


# ---- Texto → trazos (fontTools) -------------------------------------------------
from fontTools.ttLib import TTFont                     # noqa: E402
from fontTools.varLib import instancer                 # noqa: E402
from fontTools.pens.svgPathPen import SVGPathPen       # noqa: E402
from fontTools.pens.transformPen import TransformPen   # noqa: E402
from fontTools.pens.boundsPen import BoundsPen         # noqa: E402

_fonts: dict = {}
KERN_NOTE = {"pairs": 0}


def font(path: str, wght: float):
    key = (path, wght)
    if key not in _fonts:
        f = TTFont(str(FONTS / path))
        if "fvar" in f:
            f = instancer.instantiateVariableFont(f, {"wght": wght}, inplace=False, updateFontNames=False)
        _fonts[key] = f
    return _fonts[key]


def kern_pairs(f, glyphs):
    pairs = {}
    if "GPOS" not in f:
        return pairs
    order = f.getGlyphOrder()
    idx = {g: i for i, g in enumerate(order)}
    gset = set(glyphs)

    def cov(c):
        if getattr(c, "Format", 1) == 1:
            return list(c.glyphs)
        out = []
        for rr in c.RangeRecord:
            out.extend(order[idx[rr.Start]: idx[rr.End] + 1])
        return out

    def cls(cd, g):
        if cd is None:
            return 0
        if getattr(cd, "Format", 1) == 1:
            return cd.classDefs.get(g, 0)
        gi = idx[g]
        for rr in cd.ClassRangeRecord:
            if idx[rr.Start] <= gi <= idx[rr.End]:
                return rr.Class
        return 0

    for lk in f["GPOS"].table.LookupList.Lookup:
        for st in lk.SubTable:
            if st.LookupType != 2:
                continue
            if st.Format == 1:
                for i, g1 in enumerate(cov(st.Coverage)):
                    if g1 not in gset:
                        continue
                    for rec in st.PairSet[i].PairValueRecord:
                        g2 = rec.SecondGlyph
                        if g2 not in gset or rec.Value1 is None:
                            continue
                        v = rec.Value1.XAdvance
                        if v:
                            pairs[(g1, g2)] = pairs.get((g1, g2), 0) + v
            elif st.Format == 2:
                for g1 in cov(st.Coverage):
                    if g1 not in gset:
                        continue
                    c1 = cls(st.ClassDef1, g1)
                    if c1 >= len(st.Class1Record):
                        continue
                    for g2 in gset:
                        c2 = cls(st.ClassDef2, g2)
                        if c2 >= len(st.Class1Record[c1].Class2Record):
                            continue
                        v = st.Class1Record[c1].Class2Record[c2].Value1
                        if v is not None and v.XAdvance:
                            pairs[(g1, g2)] = pairs.get((g1, g2), 0) + v.XAdvance
    return pairs


def ntos(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s


def text_path(fontfile: str, wght: float, text: str, size: float, tracking: float = 0.0):
    """Devuelve (d, ancho) con la línea base en y=0 (SVG, y hacia abajo)."""
    f = font(fontfile, wght)
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    hmtx = f["hmtx"]
    upem = f["head"].unitsPerEm
    names = [cmap.get(ord(c), ".notdef") for c in text]
    kp = kern_pairs(f, set(names))
    KERN_NOTE["pairs"] = max(KERN_NOTE["pairs"], len(kp))
    s = size / upem
    x = 0.0
    parts = []
    for i, g in enumerate(names):
        if i > 0:
            x += kp.get((names[i - 1], g), 0) * s + tracking
        pen = SVGPathPen(gs, ntos=ntos)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        d = pen.getCommands()
        if d:
            parts.append(d)
        x += hmtx[g][0] * s
    return " ".join(parts), x


def cap_height(fontfile: str, wght: float) -> float:
    f = font(fontfile, wght)
    g = f.getBestCmap()[ord("H")]
    bp = BoundsPen(f.getGlyphSet())
    f.getGlyphSet()[g].draw(bp)
    return bp.bounds[3] / f["head"].unitsPerEm  # fracción de la caja


# ---- Escritura de SVG -----------------------------------------------------------
def svg_doc(viewbox: tuple[float, float, float, float], title: str, desc: str, body: str) -> str:
    x, y, w, h = viewbox
    vb = f"{x:g} {y:g} {w:g} {h:g}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="{vb}" role="img">'
        f"<title>{title}</title><desc>{desc}</desc>{body}</svg>\n"
    )


def paths_svg(ds, fills, transform=None) -> str:
    out = []
    if transform:
        out.append(f'<g transform="{transform}">')
    for d, fill in zip(ds, fills):
        out.append(f'<path d="{d}" fill="{fill}"/>')
    if transform:
        out.append("</g>")
    return "".join(out)


FILES: dict[str, str] = {}


def save(name: str, content: str):
    (OUT / name).write_text(content, encoding="utf-8")
    FILES[name] = content


# =================================================================================
# 1. LOGOTIPO PRINCIPAL Y COMPACTO
# =================================================================================
def build_wordmarks():
    # --- principal ---
    vb, tr, (d_wm, d_pa) = read_source("logo-principal-navy.svg")
    vbw, vbh = 1054.0, 139.9
    variants = {
        "claro": (NAVY, GOLD_TEXT, "fondos claros", "Palabra en navy #0D1B2A y «.pa» en oro de texto #7A5E31"),
        "oscuro": (WHITE, GOLD, "fondos oscuros", "Palabra en blanco y «.pa» en oro #C5A572"),
        "mono-navy": (NAVY, NAVY, "una tinta navy", "Monocromo navy #0D1B2A"),
        "mono-negro": (BLACK, BLACK, "una tinta negra", "Monocromo negro #111111 (impresión 1 tinta)"),
        "mono-blanco": (WHITE, WHITE, "una tinta blanca", "Monocromo blanco (reserva, tampografía, láser)"),
        "mono-oro": (GOLD, GOLD, "una tinta oro", "Monocromo oro #C5A572 (hot stamping / foil)"),
    }
    for key, (c1, c2, uso, desc) in variants.items():
        body = paths_svg([d_wm, d_pa], [c1, c2], tr)
        save(f"logotipo-{key}.svg", svg_doc((0, 0, vbw, vbh), f"Naturalízate.pa · logotipo {key}", f"Logotipo principal para {uso}. {desc}.", body))

    # --- compacto ---
    _, trc, (dc_wm, dc_pa) = read_source("logo-compacto-navy.svg")
    for key, (c1, c2, uso, desc) in variants.items():
        body = paths_svg([dc_wm, dc_pa], [c1, c2], trc)
        save(f"logotipo-compacto-{key}.svg", svg_doc((0, 0, 944.0, 135.9), f"Naturalízate.pa · logotipo compacto {key}", f"Logotipo compacto (interletrado reducido) para {uso}. {desc}.", body))

    # geometría útil para portadas y submarca
    b_wm = bbox(d_wm)
    b_pa = bbox(d_pa)
    tx, ty = parse_translate(tr)
    return {"d_wm": d_wm, "d_pa": d_pa, "tr": tr, "cap": 71.0,
            "ink": (b_wm[0] + tx, b_wm[1] + ty, b_pa[2] + tx, b_pa[3] + ty),   # x0,y0,x1,y1 en coords del viewBox
            "dc_wm": dc_wm, "dc_pa": dc_pa, "trc": trc}


# =================================================================================
# 2. ISOTIPO «N.» + TECLAS + FAVICON
# =================================================================================
def build_isotipo():
    _, tr, (d_n, d_dot) = read_source("isotipo-n-navy.svg")
    W, H = 105.1, 92.2
    for key, c, uso in (("navy", NAVY, "fondos claros"), ("blanco", WHITE, "fondos oscuros"), ("oro", GOLD, "fondos oscuros / foil"), ("negro", BLACK, "impresión 1 tinta")):
        save(f"isotipo-{key}.svg", svg_doc((0, 0, W, H), f"Naturalízate.pa · isotipo N. {key}", f"Isotipo «N.» para {uso}.", paths_svg([d_n, d_dot], [c, c], tr)))

    # bbox del isotipo en coords del viewBox
    bn = bbox(d_n); bd = bbox(d_dot)
    tx, ty = parse_translate(tr)
    x0, y0, x1, y1 = bn[0] + tx, bn[1] + ty, bd[2] + tx, bd[3] + ty
    iw, ih = x1 - x0, y1 - y0

    def tile(name, size, radius_ratio, fill_tile, fill_n, fill_dot, symbol_ratio, title, desc, maskable=False):
        s = size * symbol_ratio / iw
        h_sym = ih * s
        left = (size - iw * s) / 2 - x0 * s
        top = (size - h_sym) / 2 - y0 * s
        rr = size * radius_ratio
        body = f'<rect width="{size:g}" height="{size:g}" rx="{rr:g}" fill="{fill_tile}"/>'
        if maskable:
            body += f'<circle cx="{size/2:g}" cy="{size/2:g}" r="{size*0.4:g}" fill="none" stroke="{fill_n}" stroke-width="{size*0.004:g}" opacity="0"/>'
        body += paths_svg([d_n, d_dot], [fill_n, fill_dot], f"translate({left:.3f},{top:.3f}) scale({s:.5f}) {tr}")
        save(name, svg_doc((0, 0, size, size), title, desc, body))

    tile("isotipo-tecla-navy.svg", 512, 0.22, NAVY, WHITE, GOLD, 0.62, "Naturalízate.pa · isotipo en tecla navy",
         "Tecla navy con «N.» blanco y punto dorado. Avatar universal (redes, WhatsApp Business, Google Business), favicon.")
    tile("isotipo-tecla-oro.svg", 512, 0.22, GOLD, NAVY, NAVY, 0.62, "Naturalízate.pa · isotipo en tecla oro",
         "Tecla oro #C5A572 con «N.» navy. Usos especiales: sello digital, portadas impresas con foil.")
    tile("favicon.svg", 32, 0.22, NAVY, WHITE, GOLD, 0.64, "Naturalízate.pa · favicon", "Favicon SVG: tecla navy, «N.» blanco, punto dorado.")
    tile("favicon-maskable.svg", 512, 0.0, NAVY, WHITE, GOLD, 0.50, "Naturalízate.pa · favicon maskable (Android)",
         "Versión maskable: fondo navy a sangrar sin radios; símbolo dentro de la zona segura del 80 %.")
    tile("isotipo-tecla-navy-180.svg", 180, 0.30, NAVY, WHITE, GOLD, 0.66, "Naturalízate.pa · apple-touch-icon", "Tecla navy 180 px (iOS recorta a la mascota del sistema).")
    return {"x0": x0, "y0": y0, "iw": iw, "ih": ih, "tr": tr, "d_n": d_n, "d_dot": d_dot}


# =================================================================================
# 3. SUBMARCA CON DESCRIPTOR (logotipo + 2 líneas)
# =================================================================================
def build_submarca(wm):
    tx, ty = parse_translate(wm["tr"])
    # descriptor en unidades del logotipo (cap = 71)
    s1 = 21.0   # Inter 700 mayúsculas
    s2 = 29.0   # Playfair itálica 500
    x_desc = wm["ink"][2] + 58 - tx   # coords de path (se resta la traslación del grupo)
    d1, w1 = text_path(INTER, 700, DESCRIPTOR_1, s1, tracking=s1 * 0.14)
    d2, w2 = text_path(PLAYFAIR_IT, 500, DESCRIPTOR_2, s2, tracking=-s2 * 0.005)
    base1, base2 = -50.0, -8.0
    total_w = x_desc + max(w1, w2) + 28
    vbw = total_w + tx + 10
    for key, (c_wm, c_pa, c1, c2, uso) in {
        "claro": (NAVY, GOLD_TEXT, NAVY, GOLD_TEXT, "fondos claros"),
        "oscuro": (WHITE, GOLD, WHITE, GOLD, "fondos oscuros"),
        "mono-navy": (NAVY, NAVY, NAVY, NAVY, "una tinta navy"),
        "mono-blanco": (WHITE, WHITE, WHITE, WHITE, "una tinta blanca"),
    }.items():
        body = paths_svg([wm["d_wm"], wm["d_pa"]], [c_wm, c_pa], wm["tr"])
        body += f'<g transform="translate({x_desc:.2f},{base1 + ty:.2f})"><path d="{d1}" fill="{c1}"/></g>'
        body += f'<g transform="translate({x_desc:.2f},{base2 + ty:.2f})"><path d="{d2}" fill="{c2}"/></g>'
        save(f"submarca-{key}.svg", svg_doc((0, 0, round(vbw, 1), 139.9), f"Naturalízate.pa · submarca con descriptor {key}",
             f"Logotipo con descriptor «{DESCRIPTOR_1}» / «{DESCRIPTOR_2}» para {uso}.", body))
    return {"w1": w1, "w2": w2, "vbw": vbw}


# =================================================================================
# 4. PORTADAS PARA REDES (texto convertido a trazos)
# =================================================================================
def build_covers(wm, iso):
    tx, ty = parse_translate(wm["tr"])
    ink = wm["ink"]  # en coords viewBox del logotipo (1054×139.9)
    cap = wm["cap"]

    # trazos del eslogan (una sola vez): se reescalan por portada mediante scale()
    SLOGAN_SIZE = 100.0
    d_slogan, w_slogan = text_path(PLAYFAIR_IT, 500, SLOGAN, SLOGAN_SIZE, tracking=-SLOGAN_SIZE * 0.01)
    CONTACT = "naturalizate.pa   ·   WhatsApp +507 6255-7583   ·   Scotia Plaza, Piso 7 · Ciudad de Panamá"
    CONTACT_SIZE = 100.0
    d_contact, w_contact = text_path(INTER, 400, CONTACT, CONTACT_SIZE)

    def wordmark(x_left, baseline, cap_px, c_wm=WHITE, c_pa=GOLD):
        k = cap_px / cap
        # la tinta empieza en ink[0] y la línea base está en ty (coords del viewBox de origen)
        txk = x_left - ink[0] * k
        tyk = baseline - ty * k
        return paths_svg([wm["d_wm"], wm["d_pa"]], [c_wm, c_pa], f"translate({txk:.2f},{tyk:.2f}) scale({k:.5f}) {wm['tr']}"), (ink[2] - ink[0]) * k

    def slogan(x_right, baseline, size_px, color=GOLD):
        k = size_px / SLOGAN_SIZE
        return f'<g transform="translate({x_right - w_slogan * k:.2f},{baseline:.2f}) scale({k:.5f})"><path d="{d_slogan}" fill="{color}"/></g>'

    def contact(x_left, baseline, size_px, color=ON_NAVY):
        k = size_px / CONTACT_SIZE
        return f'<g transform="translate({x_left:.2f},{baseline:.2f}) scale({k:.5f})"><path d="{d_contact}" fill="{color}"/></g>'

    WM_W_PER_CAP = (wm["ink"][2] - wm["ink"][0]) / cap   # ancho del logotipo por unidad de altura de letra
    SLOGAN_W_PER_PX = w_slogan / SLOGAN_SIZE

    def check_fit(W, margin, cap_px, slogan_px, gap=80):
        need = WM_W_PER_CAP * cap_px + gap + SLOGAN_W_PER_PX * slogan_px
        avail = W - 2 * margin
        if need > avail:
            raise SystemExit(f"{W}px: logotipo + eslogan necesitan {need:.0f}px y hay {avail}px (cap {cap_px}, eslogan {slogan_px})")

    def cover(name, W, H, margin, cap_px, slogan_px, rule_y=None, contact_y=None, title="", desc="", bg=NAVY, gap=80):
        check_fit(W, margin, cap_px, slogan_px, gap)
        wm_svg, wm_w = wordmark(margin, H / 2 + cap_px * 0.36, cap_px)
        body = f'<rect width="{W}" height="{H}" fill="{bg}"/>'
        body += wm_svg
        body += slogan(W - margin, H / 2 + cap_px * 0.36, slogan_px)
        if rule_y:
            body += f'<rect x="{margin}" y="{rule_y}" width="{W - 2 * margin}" height="1.5" fill="{GOLD}" opacity="0.6"/>'
        if contact_y:
            body += contact(margin, contact_y, 19)
        save(name, svg_doc((0, 0, W, H), title, desc, body))

    cover("portada-linkedin-personal.svg", 1584, 396, 96, 54, 36, rule_y=318, title="Naturalízate.pa · portada LinkedIn personal (1584×396)",
          desc="Fondo navy, logotipo a la izquierda, eslogan a la derecha, filete dorado. Sin datos de contacto: la foto de perfil tapa la esquina inferior izquierda.")
    cover("portada-linkedin-empresa.svg", 1128, 191, 56, 36, 25, title="Naturalízate.pa · portada LinkedIn empresa (1128×191)",
          desc="Versión baja: logotipo y eslogan sobre la misma línea base.")
    cover("portada-x.svg", 1500, 500, 96, 56, 38, rule_y=416, title="Naturalízate.pa · portada X (1500×500)", desc="Logotipo, eslogan y filete dorado.")
    cover("portada-facebook.svg", 820, 312, 48, 30, 20, rule_y=256, gap=64, title="Naturalízate.pa · portada Facebook (820×312)",
          desc="Logotipo, eslogan y filete dorado. El avatar de la página tapa la esquina inferior izquierda.")
    cover("portada-google-business.svg", 1024, 576, 72, 36, 26, rule_y=452, contact_y=496, gap=64, title="Naturalízate.pa · portada Google Business Profile (1024×576)",
          desc="Incluye línea de contacto: es la única portada sin elementos superpuestos.")
    # YouTube: la zona visible en TV/móvil es una banda central de 1238×104
    W, H = 1546, 418
    band_cy = H / 2
    cap_px = 40
    check_fit(1238, 0, cap_px, 27, gap=80)
    wm_svg, wm_w = wordmark(154, band_cy + cap_px * 0.36, cap_px)
    body = f'<rect width="{W}" height="{H}" fill="{NAVY}"/>'
    body += wm_svg + slogan(154 + 1238, band_cy + cap_px * 0.36, 27)
    body += f'<rect x="154" y="{band_cy - 52}" width="1238" height="104" fill="none" stroke="{GOLD}" stroke-width="1" opacity="0"/>'
    save("portada-youtube.svg", svg_doc((0, 0, W, H), "Naturalízate.pa · portada YouTube (1546×418)", "Logotipo y eslogan dentro de la zona segura 1238×104.", body))

    # tarjetas de presentación del isotipo: avatar cuadrado (WhatsApp Business / Google / LinkedIn)
    return {"slogan_w": w_slogan, "contact_w": w_contact}


# =================================================================================
# 5. VISTA PREVIA AUTOCONTENIDA
# =================================================================================
_DEFS: dict[str, str] = {}


def inline(name: str, width: int | str, extra: str = "") -> str:
    """Incrusta un SVG generado; los trazos se sustituyen por <use> a una librería <defs> común."""
    s = FILES[name]
    s = re.sub(r'<svg([^>]*?) width="[^"]+" height="[^"]+"', r"<svg\1", s, count=1)

    def rep(m):
        d = m.group(1)
        if d not in _DEFS:
            _DEFS[d] = f"p{len(_DEFS) + 1}"
        return f'<use href="#{_DEFS[d]}"'

    s = re.sub(r'<path d="([^"]+)"', rep, s)
    return f'<div class="fit" style="width:{width}{extra}">{s}</div>'


def defs_svg() -> str:
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true" focusable="false"><defs>']
    out += [f'<path id="{i}" d="{d}"/>' for d, i in _DEFS.items()]
    out.append("</defs></svg>")
    return "".join(out)


def build_preview(wm, iso, sub, cov):
    def swatch(name, bg, color="#fff", pad=28, width=420, caption=""):
        return f'<figure class="sp" style="background:{bg};color:{color}">{inline(name, width)}<figcaption>{caption}</figcaption></figure>'

    cap = wm["cap"]
    # diagrama de área de resguardo: altura de la N
    k = 1.0
    tx, ty = parse_translate(wm["tr"])
    x0, y0, x1, y1 = wm["ink"]
    N = cap
    vx, vy = x0 - N - 12, y0 - N - 34
    vw, vh = (x1 - x0) + 2 * N + 24, (y1 - y0) + 2 * N + 46
    clear = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx:.1f} {vy:.1f} {vw:.1f} {vh:.1f}" style="width:100%;height:auto;display:block" role="img" aria-label="Área de resguardo igual a la altura de la N">'
             f'<rect x="{x0 - N:.1f}" y="{y0 - N:.1f}" width="{x1 - x0 + N:.1f}" height="{y1 - y0 + 2 * N:.1f}" fill="{CREAM}" stroke="{GOLD}" stroke-dasharray="6 6"/>'
             f'{paths_svg([wm["d_wm"], wm["d_pa"]], [NAVY, GOLD_TEXT], wm["tr"])}'
             f'<rect x="{x0 - N:.1f}" y="{y0 - N:.1f}" width="{N}" height="{N}" fill="{GOLD}" opacity=".3"/><rect x="{x0 - N:.1f}" y="{y0 - N:.1f}" width="{N}" height="{N}" fill="none" stroke="{GOLD_TEXT}"/>'
             f'<text x="{x0 - N / 2:.1f}" y="{y0 - N - 8:.1f}" font-family="Inter, Arial, sans-serif" font-size="14" fill="{GOLD_TEXT}" text-anchor="middle">N</text></svg>')

    # mock de cabecera web con el compacto
    header = f'''<div class="site"><div class="hd"><div class="hd-in"><a class="lg" href="#" aria-label="Naturalízate.pa">{inline("logotipo-compacto-claro.svg", 184)}</a>
<nav aria-label="Principal"><a href="#como">Cómo funciona</a><a href="#servicios">Servicios</a><a href="#abogado">El abogado</a><a href="#honorarios">Honorarios</a></nav>
<a class="btn" href="#form">Evaluar mi caso</a></div></div>
<div class="hd-body"><span class="eyebrow">Naturalización panameña · Orientación inicial gratuita</span><h1>¿Puede solicitar la nacionalidad panameña? <em>Descúbralo con una evaluación jurídica seria</em>.</h1><p class="lead">Complete el formulario en un minuto y envíelo por WhatsApp.</p></div></div>'''

    footer = f'''<div class="ft"><div class="ft-in"><div class="ft-brand">{inline("isotipo-tecla-navy.svg", 56)}<div><strong>Naturalízate<span>.pa</span></strong><small>Abogado · Nacionalidad panameña<br/>Saber antes de empezar.</small></div></div>
<div class="ft-cols"><div><b>Contacto</b><span>WhatsApp +507 6255-7583</span><span>villarreallawyers@proton.me</span><span>Scotia Plaza, Piso 7 · Ciudad de Panamá</span></div><div><b>Despacho</b><span>Servicios</span><span>Honorarios</span><span>Verificación</span></div></div></div>
<div class="ft-legal">Despacho privado. No afiliado al Estado panameño. La información es general y no garantiza un resultado.</div></div>'''

    tab_light = f'<div class="tab light"><span class="fav">{inline("favicon.svg", 16)}</span>Naturalízate.pa · Abogado de nacionalidad</div>'
    tab_dark = f'<div class="tab dark"><span class="fav">{inline("favicon.svg", 16)}</span>Naturalízate.pa · Abogado de nacionalidad</div>'

    html = f'''<!doctype html>
<html lang="es-PA"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><meta name="robots" content="noindex, nofollow"/><meta name="theme-color" content="{NAVY}"/>
<title>Sistema de logotipo · Etapa 2 — Naturalízate.pa</title>
<style>
  :root{{--navy:{NAVY};--white:{WHITE};--gold:{GOLD};--gold-text:{GOLD_TEXT};--cream:{CREAM};--slate:#5C6772;--ink:#212529;--on-navy:{ON_NAVY};--gray:#F1F3F5;--line:#E9ECEF}}
  *{{box-sizing:border-box}} body{{margin:0;color:var(--ink);background:#fff;font:400 15px/1.65 -apple-system,"Segoe UI",Inter,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
  .fit svg{{width:100%;height:auto;display:block}}
  .notice{{background:var(--cream);border-bottom:1px solid var(--gold);color:var(--gold-text);font-size:13px;font-weight:700;letter-spacing:.02em}}
  .notice div{{width:min(100% - 48px,1180px);margin:0 auto;display:flex;flex-wrap:wrap;gap:4px 18px;padding:10px 0}}
  .board-nav{{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line)}} .board-nav div{{width:min(100% - 48px,1180px);margin:0 auto;display:flex;flex-wrap:wrap;gap:4px 16px;padding:10px 0;font-size:13px}}
  .board-nav strong{{color:var(--navy);margin-right:10px;font-family:Georgia,serif;font-size:15px}} .board-nav a{{color:#1B3A57;text-decoration:none;font-weight:700}} .board-nav a:hover{{text-decoration:underline;text-underline-offset:3px}}
  .wrap{{width:min(100% - 48px,1180px);margin:0 auto}} section{{padding:72px 0;border-top:1px solid var(--line)}} section.gray{{background:var(--gray)}} section.navy{{background:var(--navy);color:#fff;border-top:0}}
  .eyebrow{{display:inline-block;color:var(--gold-text);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}} section.navy .eyebrow{{color:var(--gold)}}
  h2{{margin:8px 0 10px;color:var(--navy);font:500 30px/1.2 Georgia,serif}} section.navy h2{{color:#fff}}
  .lead{{margin:0 0 26px;max-width:70ch;color:var(--slate);font-size:16px}} section.navy .lead{{color:var(--on-navy)}}
  .grid{{display:grid;gap:18px}} .g2{{grid-template-columns:1fr 1fr}} .g3{{grid-template-columns:repeat(3,1fr)}} .g4{{grid-template-columns:repeat(4,1fr)}}
  .sp{{margin:0;padding:28px;border-radius:12px;border:1px solid var(--line)}} .sp figcaption{{margin-top:14px;font-size:12.5px;opacity:.85;line-height:1.45}}
  .sp.cream{{background:var(--cream);color:var(--gold-text)}} .sp.light{{background:#fff}} .sp.dark{{background:var(--navy);color:var(--on-navy)}} .sp.photo{{background:linear-gradient(135deg,#1B3A57 0%,#060F17 100%);color:var(--on-navy)}}
  table{{width:100%;border-collapse:collapse;font-size:14px}} th,td{{text-align:left;vertical-align:top;padding:10px 12px;border-top:1px solid var(--line)}} th{{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--slate)}} td code{{font-size:12.5px;color:#1B3A57}}
  .ok{{color:#1E6B4A;font-weight:700}} .bad{{color:#8A3D3B;font-weight:700}} .pend{{display:inline-block;padding:1px 7px;border:1px dashed var(--gold);border-radius:4px;color:var(--gold-text);font-size:11.5px;font-weight:700;letter-spacing:.04em}}
  .row{{display:flex;flex-wrap:wrap;gap:18px;align-items:flex-end}} .sizes{{display:flex;gap:28px;align-items:flex-end;flex-wrap:wrap}} .sizes figure{{margin:0}} .sizes figcaption{{font-size:12px;color:var(--slate);margin-top:6px;text-align:center}}
  .tab{{display:inline-flex;align-items:center;gap:10px;padding:10px 18px;border-radius:10px 10px 0 0;font-size:13px;margin-right:8px;border:1px solid var(--line);border-bottom:0}} .tab .fav{{width:16px;height:16px;display:block}} .tab.light{{background:#F1F3F5;color:#333}} .tab.dark{{background:#202124;color:#ddd}}
  .wrong{{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}} .wrong figure{{margin:0;padding:22px 18px;border:1px solid var(--line);border-radius:12px;background:#fff}} .wrong .demo{{height:90px;display:flex;align-items:center;justify-content:center}} .wrong figcaption{{font-size:12.5px;color:#8A3D3B;margin-top:10px;line-height:1.4}}
  .site{{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff}} .hd{{border-bottom:1px solid var(--line);background:#fff}} .hd-in{{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:12px 28px}}
  .hd nav{{display:flex;gap:22px}} .hd nav a{{color:#1B3A57;text-decoration:none;font-size:13px;font-weight:600}} .btn{{display:inline-flex;align-items:center;min-height:44px;padding:8px 18px;border-radius:4px;background:var(--navy);color:#fff;text-decoration:none;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}}
  .hd-body{{padding:56px 28px 64px;background:var(--navy);color:#fff}} .hd-body h1{{margin:12px 0 14px;max-width:22ch;font:500 40px/1.15 Georgia,serif}} .hd-body h1 em{{color:#D4B788}} .hd-body .lead{{color:var(--on-navy);margin:0;font-size:17px}}
  .ft{{background:#060F17;color:var(--on-navy);margin-top:0}} .ft-in{{display:grid;grid-template-columns:1fr 1fr;gap:32px;padding:44px 28px 28px}} .ft-brand{{display:flex;gap:16px;align-items:flex-start}} .ft-brand strong{{display:block;color:#fff;font:500 20px/1.2 Georgia,serif}} .ft-brand strong span{{color:var(--gold)}} .ft-brand small{{display:block;margin-top:6px;font-size:12.5px;line-height:1.5}}
  .ft-cols{{display:grid;grid-template-columns:1fr 1fr;gap:24px;font-size:13px}} .ft-cols b{{display:block;color:#fff;margin-bottom:8px;font-size:12px;letter-spacing:.1em;text-transform:uppercase}} .ft-cols span{{display:block;padding:3px 0}} .ft-legal{{padding:16px 28px 22px;border-top:1px solid rgba(255,255,255,.08);font-size:12px}}
  .covers figure{{margin:0}} .covers figcaption{{font-size:12.5px;color:var(--slate);margin-top:8px}} .covers .shot{{border-radius:8px;overflow:hidden;border:1px solid var(--line)}} .covers .fit svg{{display:block}}
  .note{{margin-top:22px;font-size:14px;color:var(--slate);max-width:80ch}} .note b{{color:var(--navy)}}
  @media (max-width:960px){{.g3,.g4,.wrong{{grid-template-columns:1fr 1fr}} .g2{{grid-template-columns:1fr}} .hd nav{{display:none}} .ft-in{{grid-template-columns:1fr}}}}
  @media (max-width:560px){{.g3,.g4,.wrong{{grid-template-columns:1fr}}}}
</style></head>
<body>
<div class="notice"><div><span>Sistema de logotipo · Etapa 2 (cierre)</span><span>Propuesta — no aplicado al sitio</span><span>Archivo autocontenido, noindex</span></div></div>
<nav class="board-nav"><div><strong>Naturalízate.pa</strong><a href="#auditoria">Auditoría</a><a href="#principal">Principal</a><a href="#compacto">Compacto</a><a href="#isotipo">Isotipo</a><a href="#submarca">Submarca</a><a href="#construccion">Construcción</a><a href="#prohibidos">Prohibidos</a><a href="#portadas">Portadas</a><a href="#web">En la web</a></div></nav>

<section id="auditoria"><div class="wrap">
  <span class="eyebrow">01 · Punto de partida</span>
  <h2>Lo que ya existe y lo que se corrige</h2>
  <p class="lead">El repositorio ya tiene el logotipo vectorizado (letras convertidas a trazos, sin dependencia de fuentes) y un isotipo «N.» sólido. No se redibuja nada: se corrigen colores, se completan las versiones que faltan y se define dónde se usa cada una.</p>
  <table><thead><tr><th>Archivo actual</th><th>Qué está bien</th><th>Qué se corrige</th></tr></thead><tbody>
  <tr><td><code>svg/logo-principal-navy.svg</code><br/><code>svg/logo-compacto-navy.svg</code></td><td>Trazos limpios; palabra en navy; <code>.pa</code> cursiva minúscula sobre la línea base.</td><td>El <code>.pa</code> está en gris <code>#6C757D</code> (gris de Bootstrap, no de la marca). El brandbook ordena dorado. → <span class="bad">corregido</span>: <code>#7A5E31</code>.</td></tr>
  <tr><td><code>svg/logo-principal-blanco.svg</code></td><td>Mismos trazos que la versión navy.</td><td>Todo blanco: el <code>.pa</code> pierde el oro que el brandbook pide sobre oscuro. → <span class="bad">corregido</span>: <code>#C5A572</code>.</td></tr>
  <tr><td>Versiones monocromas</td><td>—</td><td>No existen. → <span class="bad">nuevas</span>: navy, negro, blanco y oro (sellos, láser, foil, 1 tinta).</td></tr>
  <tr><td><code>svg/isotipo-n-*.svg</code> + <code>favicon-512.png</code></td><td>Concepto «N.» (la N con el punto de <code>.pa</code>): breve, propio y legible. Los PNG ya son tecla navy con N. blanco.</td><td><code>favicon.svg</code> no coincide con los PNG (N. navy sobre transparente: invisible en pestañas oscuras). El punto no es dorado. → <span class="bad">nuevas</span>: tecla SVG (favicon), maskable, apple-touch 180, tecla oro.</td></tr>
  <tr><td><code>svg/submarca-horizontal-*.svg</code></td><td>Logotipo + descriptor a dos líneas.</td><td>El descriptor no está definido en el brandbook y usa gris <code>#6C757D</code>. → <span class="bad">redefinido</span>: «Abogado · Nacionalidad panameña» / «Saber antes de empezar.».</td></tr>
  <tr><td><code>svg/sello-circular-navy.svg</code></td><td>Pieza bien construida.</td><td>Un sello circular puede leerse como documento oficial. → <span class="bad">restringido</span>: solo interiores de informes; nunca en web, publicidad ni portadas públicas (revisión deontológica <span class="pend">pendiente</span>).</td></tr>
  </tbody></table>
  <p class="note"><b>Criterio:</b> el logotipo es un activo con valor estratégico («mantener el <code>.pa</code>» es una regla del proyecto). Cambiar sus letras sería un rediseño sin motivo; cambiar el gris por el oro es corregir un defecto de producción.</p>
</div></section>

<section id="principal" class="gray"><div class="wrap">
  <span class="eyebrow">02 · Logotipo principal</span>
  <h2>Dos versiones a color, cuatro monocromas</h2>
  <p class="lead">Regla única: sobre fondos claros, palabra navy y <code>.pa</code> en oro de texto; sobre fondos oscuros, palabra blanca y <code>.pa</code> en oro. Un solo oro para claros y uno para oscuros, en todo el sistema.</p>
  <div class="grid g2">
    {swatch("logotipo-claro.svg", "#FFFFFF", caption="logotipo-claro.svg · fondos claros (blanco, crema, grises). Cabecera web, membrete, tarjetas, documentos.")}
    {swatch("logotipo-oscuro.svg", NAVY, caption="logotipo-oscuro.svg · fondos oscuros (navy, fotos con velo). Pie de página, portadas, señalización, vídeos.")}
  </div>
  <div class="grid g4" style="margin-top:18px">
    {swatch("logotipo-mono-navy.svg", "#FFFFFF", caption="mono-navy · tampografía, sello digital")}
    {swatch("logotipo-mono-negro.svg", "#FFFFFF", caption="mono-negro · impresión 1 tinta, fax, periódico")}
    {swatch("logotipo-mono-blanco.svg", NAVY, caption="mono-blanco · reserva sobre foto, grabado láser")}
    {swatch("logotipo-mono-oro.svg", NAVY, caption="mono-oro · hot stamping / foil sobre papel oscuro")}
  </div>
  <p class="note"><b>Fotografía:</b> sobre foto siempre con velo navy (≥ 70 %) y la versión oscura o mono-blanco; nunca la versión clara sobre foto.</p>
</div></section>

<section id="compacto"><div class="wrap">
  <span class="eyebrow">03 · Logotipo compacto</span>
  <h2>Interletrado reducido para espacios cortos</h2>
  <p class="lead">Es la versión que va en la cabecera de la web (altura de letra ≈ 18–20 px) y en el pie de documentos. Mismo dibujo, misma regla de color.</p>
  <div class="grid g2">
    {swatch("logotipo-compacto-claro.svg", "#FFFFFF", caption="compacto-claro · cabecera de la web sobre blanco")}
    {swatch("logotipo-compacto-oscuro.svg", NAVY, caption="compacto-oscuro · pie de página, cabecera fija sobre navy")}
  </div>
  <p class="note"><b>Tamaño mínimo:</b> 120 px de ancho en pantalla (altura de letra ≈ 9 px). Por debajo, usar el isotipo en tecla.</p>
</div></section>

<section id="isotipo" class="gray"><div class="wrap">
  <span class="eyebrow">04 · Isotipo «N.» y teclas</span>
  <h2>El punto de <code>.pa</code> se convierte en el símbolo</h2>
  <p class="lead">La N con el punto: la N de Naturalízate y el punto del dominio. Funciona a 16 px. En tecla (fondo navy con radios) resuelve favicon, avatares y apps sin depender del fondo donde caiga.</p>
  <div class="grid g4">
    {swatch("isotipo-navy.svg", "#FFFFFF", pad=40, width=140, caption="isotipo-navy · fondos claros")}
    {swatch("isotipo-blanco.svg", NAVY, pad=40, width=140, caption="isotipo-blanco · fondos oscuros")}
    {swatch("isotipo-oro.svg", "#060F17", pad=40, width=140, caption="isotipo-oro · acento sobre oscuro")}
    {swatch("isotipo-negro.svg", "#FFFFFF", pad=40, width=140, caption="isotipo-negro · 1 tinta")}
  </div>
  <div class="grid g4" style="margin-top:18px">
    {swatch("isotipo-tecla-navy.svg", "#FFFFFF", pad=40, width=180, caption="tecla-navy · avatar universal: WhatsApp Business, Google Business, LinkedIn, Instagram, firmas")}
    {swatch("isotipo-tecla-oro.svg", "#FFFFFF", pad=40, width=180, caption="tecla-oro · usos especiales (sello digital, portadas con foil)")}
    {swatch("favicon-maskable.svg", "#FFFFFF", pad=40, width=180, caption="maskable · Android: fondo a sangrar, símbolo en zona segura")}
    {swatch("favicon.svg", "#FFFFFF", pad=40, width=180, caption="favicon.svg · 32 px de caja (se muestra ampliado)")}
  </div>
  <div class="row" style="margin-top:28px">
    <div class="sizes">
      <figure>{inline("favicon.svg", 16)}<figcaption>16 px</figcaption></figure>
      <figure>{inline("favicon.svg", 32)}<figcaption>32 px</figcaption></figure>
      <figure>{inline("favicon.svg", 48)}<figcaption>48 px</figcaption></figure>
      <figure>{inline("isotipo-tecla-navy-180.svg", 64)}<figcaption>64 px</figcaption></figure>
    </div>
    <div style="flex:1;min-width:320px"><div style="border:1px solid var(--line);border-bottom:0;border-radius:10px 10px 0 0;padding:14px 14px 0;background:#DEE1E6">{tab_light}{tab_dark}</div><div style="height:70px;background:#fff;border:1px solid var(--line);border-radius:0 0 10px 10px"></div></div>
  </div>
  <p class="note"><b>Foto de perfil:</b> hasta que exista la sesión fotográfica real, el avatar es la tecla navy. Cuando haya retrato, el avatar pasa a ser el retrato (recorte cuadrado, rostro al 60 %) y la tecla queda para favicon y apps. <span class="pend">pendiente</span> sesión fotográfica.</p>
</div></section>

<section id="submarca"><div class="wrap">
  <span class="eyebrow">05 · Submarca con descriptor</span>
  <h2>Cuando hace falta decir qué se hace</h2>
  <p class="lead">Logotipo + dos líneas: la especialidad (Inter, mayúsculas espaciadas) y el eslogan (Playfair itálica). Para firma de correo, membretes, portadas de informes y plantillas. En la web no: allí el descriptor lo dice el héroe.</p>
  <div class="grid g2">
    {swatch("submarca-claro.svg", "#FFFFFF", width=560, caption="submarca-claro · documentos claros")}
    {swatch("submarca-oscuro.svg", NAVY, width=560, caption="submarca-oscuro · portadas oscuras")}
  </div>
  <p class="note"><b>Regla:</b> el descriptor no se separa del logotipo ni se reescribe. Si el espacio no cabe, se usa el logotipo solo.</p>
</div></section>

<section id="construccion" class="gray"><div class="wrap">
  <span class="eyebrow">06 · Construcción</span>
  <h2>Resguardo, tamaños mínimos y proporciones</h2>
  <p class="lead">Se mantiene la regla del brandbook: área de resguardo igual a la altura de la «N» en los cuatro lados. Ningún otro elemento entra en esa caja.</p>
  <div class="grid g2">
    <figure class="sp light" style="margin:0">{clear}<figcaption>Área de resguardo = altura de la N (se muestra el cuadrado de referencia).</figcaption></figure>
    <div>
      <table><thead><tr><th>Versión</th><th>Mínimo pantalla</th><th>Mínimo impresión</th><th>Proporción</th></tr></thead><tbody>
      <tr><td>Logotipo principal</td><td>140 px ancho</td><td>32 mm</td><td>9,2 : 1 (ancho : alto de tinta)</td></tr>
      <tr><td>Logotipo compacto</td><td>120 px ancho</td><td>28 mm</td><td>8,3 : 1</td></tr>
      <tr><td>Submarca</td><td>360 px ancho</td><td>80 mm</td><td>variable (según descriptor)</td></tr>
      <tr><td>Isotipo «N.»</td><td>28 px alto</td><td>7 mm</td><td>1,18 : 1</td></tr>
      <tr><td>Tecla (favicon/avatar)</td><td>16 px</td><td>—</td><td>1 : 1 · radios 22 %</td></tr>
      </tbody></table>
      <p class="note"><b>Colores del logo (no cambian con el fondo):</b> navy <code>#0D1B2A</code> · oro <code>#C5A572</code> (oscuros) · oro de texto <code>#7A5E31</code> (claros) · blanco. Impresión: usar los valores Pantone que defina la imprenta a partir de estos HEX <span class="pend">pendiente</span>.</p>
    </div>
  </div>
</div></section>

<section id="prohibidos"><div class="wrap">
  <span class="eyebrow">07 · Usos prohibidos</span>
  <h2>Lo que no se hace con el logotipo</h2>
  <div class="wrong" style="margin-top:20px">
    <figure><div class="demo" style="background:#fff">{inline("logotipo-claro.svg", 220, ";transform:scaleX(1.35)")}</div><figcaption>No estirar ni condensar. Escalar siempre en proporción.</figcaption></figure>
    <figure><div class="demo" style="background:#fff">{inline("logotipo-compacto-claro.svg", 220).replace("#7A5E31", "#6C757D")}</div><figcaption>No poner el <code>.pa</code> en gris ni en otro color (es lo que hace el archivo actual).</figcaption></figure>
    <figure><div class="demo" style="background:#fff">{inline("logotipo-claro.svg", 220, ";filter:drop-shadow(2px 3px 0 #0D1B2A)").replace('fill="#0D1B2A"', 'fill="#fff" stroke="#0D1B2A" stroke-width="2"')}</div><figcaption>No contornear, sombrear, rotar ni aplicar efectos.</figcaption></figure>
    <figure><div class="demo" style="background:linear-gradient(135deg,#C9D3DC,#7E8C99);color:#fff">{inline("logotipo-oscuro.svg", 220)}</div><figcaption>No sobre fotos sin velo ni fondos de contraste insuficiente.</figcaption></figure>
  </div>
  <p class="note"><b>Tampoco:</b> <code>.PA</code> en mayúsculas · separar el <code>.pa</code> de la palabra · cambiar la serif por una sans · encuadrar el logotipo en una caja o darle línea inferior · colocar el logotipo y el isotipo juntos en el mismo bloque.</p>
</div></section>

<section id="portadas" class="gray"><div class="wrap covers">
  <span class="eyebrow">08 · Portadas para redes</span>
  <h2>Un solo diseño, seis formatos</h2>
  <p class="lead">Fondo navy, logotipo a la izquierda, eslogan en itálica dorada a la derecha sobre la misma línea base, filete dorado. Todo el texto está convertido a trazos: los SVG son artwork final (se exportan a PNG a tamaño real cuando se aprueben).</p>
  <div class="grid g2">
    <figure><div class="shot">{inline("portada-linkedin-personal.svg", "100%")}</div><figcaption>LinkedIn personal · 1584×396 · sin contacto (la foto de perfil tapa abajo-izquierda)</figcaption></figure>
    <figure><div class="shot">{inline("portada-linkedin-empresa.svg", "100%")}</div><figcaption>LinkedIn empresa · 1128×191</figcaption></figure>
    <figure><div class="shot">{inline("portada-x.svg", "100%")}</div><figcaption>X · 1500×500</figcaption></figure>
    <figure><div class="shot">{inline("portada-facebook.svg", "100%")}</div><figcaption>Facebook · 820×312</figcaption></figure>
    <figure><div class="shot">{inline("portada-google-business.svg", "100%")}</div><figcaption>Google Business Profile · 1024×576 · con línea de contacto</figcaption></figure>
    <figure><div class="shot">{inline("portada-youtube.svg", "100%")}</div><figcaption>YouTube · 1546×418 · contenido dentro de la zona segura 1238×104</figcaption></figure>
  </div>
  <p class="note"><b>Exportación:</b> <code>rsvg-convert -w 1584 portada-linkedin-personal.svg -O portada.png</code> (o Inkscape) · <span class="pend">pendiente</span> hasta la aprobación. El contacto va solo donde nada lo tapa; en el resto, el dato de contacto vive en el perfil, no en la portada.</p>
</div></section>

<section id="web" class="navy"><div class="wrap">
  <span class="eyebrow">09 · Aplicación en la web (Etapa 5)</span>
  <h2>Cabecera compacta, isotipo en el pie</h2>
  <p class="lead">Así entraría el sistema en la portada rediseñada: logotipo compacto a la izquierda (184 px), cuatro secciones y un solo botón. El pie lleva la tecla del isotipo con el <code>.pa</code> en oro.</p>
  {header}
  {footer}
  <p class="note" style="color:var(--on-navy)"><b style="color:#fff">Qué cambia respecto a hoy:</b> desaparece el bloque de marca de 129 px con el logotipo centrado a 462 px; la cabecera se vuelve barra única; el <code>.pa</code> pasa de gris a oro.</p>
</div></section>

<footer><div class="wrap" style="padding:28px 0 48px;color:var(--slate);font-size:12.5px;border-top:1px solid var(--line)">Sistema de logotipo · Etapa 2 del proyecto de marca · Naturalízate.pa · Archivo de demostración: no forma parte del sitio publicado, no está enlazado y lleva <code>noindex, nofollow</code>. Todos los logotipos de esta página son SVG incrustados con trazos; no dependen de fuentes instaladas.</div></footer>
</body></html>'''
    html = html.replace("<body>", "<body>" + defs_svg(), 1)
    (ROOT / "marca" / "propuesta-logo.html").write_text(html, encoding="utf-8")
    return len(html)


if __name__ == "__main__":
    wm = build_wordmarks()
    iso = build_isotipo()
    sub = build_submarca(wm)
    cov = build_covers(wm, iso)
    n = build_preview(wm, iso, sub, cov)
    sizes = {k: len(v) for k, v in sorted(FILES.items())}
    print(f"SVG generados: {len(FILES)} en {OUT}")
    for k, v in sizes.items():
        print(f"  {k:40s} {v/1024:6.1f} KB")
    print(f"propuesta-logo.html: {n/1024:.1f} KB")
    print(f"pares de kerning GPOS aplicados: {KERN_NOTE['pairs']}")
    print(f"ink del logotipo (viewBox): {wm['ink']}  cap={wm['cap']}")
    print(f"isotipo bbox: x0={iso['x0']:.1f} y0={iso['y0']:.1f} w={iso['iw']:.1f} h={iso['ih']:.1f}")
    print(f"submarca: descriptor w1={sub['w1']:.0f} w2={sub['w2']:.0f} viewBox w={sub['vbw']:.0f}")
    print("cap height Playfair 500 (fracción upem):", round(cap_height(PLAYFAIR, 500), 3))
