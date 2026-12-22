"""Motor que arma las presentaciones con el estilo de las clases M1_Cxxx.

Parte de plantilla.pptx (una copia de M1_C2): conserva sus layouts y fondos,
borra sus diapositivas y dibuja las nuevas con las mismas medidas, fuentes y
colores. Cada módulo se describe en contenido/sNN.py como una lista de dicts, y cursada.py
arma con ellos la presentación de cada semana.

Uso: python motor.py            (genera todas las clases)
     python motor.py 1 3 10     (genera solo esas semanas)
"""
import copy
import math
import os
import sys

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_THEME_COLOR
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

BASE = os.path.dirname(os.path.abspath(__file__))
PLANTILLA = os.path.join(BASE, "plantilla.pptx")
ILUS = os.path.join(BASE, "ilustraciones")
SALIDA = os.path.join(os.path.dirname(BASE), "clases")

# Paleta tomada de las clases M1
AZUL = "0F6FC6"        # encabezados de cajas, banda de portada
CELESTE = "009DD9"     # encabezados de tabla y flechas
NEGRO = "000000"       # cuerpos de cajas
NOTA_BG = "DBEFF9"     # banda de nota
NOTA_TX = "17406D"
OPCION = "0277BD"      # opciones del quiz
VERDE = "089761"       # marca de respuesta correcta
AZULES = ["115FCC", "1670D3", "1879CA", "1D93E0", "0C4799"]
OSCUROS = ["0C4799", "10539E", "115A97", "0E4C8A", "0A3D73"]
TITULO_FONT = "Bebas Neue"
TEXTO_FONT = "Open Sans"
MONO_FONT = "Courier New"

AVISOS = []


# ---------------------------------------------------------------- utilidades
def _rgb(h):
    return RGBColor.from_string(h)


def _aviso(msg):
    AVISOS.append(msg)


def _lineas(texto, ancho_in, size_pt, mono=False):
    """Estima cuántas líneas ocupa un texto en un ancho dado."""
    factor = 0.60 if mono else 0.53
    cpl = max(1, int(ancho_in * 72 / (size_pt * factor)))
    total = 0
    for parte in str(texto).split("\n"):
        palabras, linea, n = parte.split(" "), 0, 1
        for p in palabras:
            l = len(p) + (1 if linea else 0)
            if linea + l > cpl:
                n += 1
                linea = len(p)
            else:
                linea += l
        total += n
    return total


def _alto_texto(parrafos, ancho_in, size_pt, interlineado=1.2, esp_despues=0, mono=False):
    lineas = sum(_lineas(p, ancho_in, size_pt, mono) for p in parrafos)
    return lineas * size_pt * interlineado / 72 + len(parrafos) * esp_despues / 72


def _ajustar(parrafos, ancho_in, alto_in, size, minimo, donde, esp=0, mono=False):
    """Baja el tamaño hasta que entra; si ni así entra, deja un aviso."""
    ancho_util = ancho_in - 0.25 - (0.25 if not mono else 0)
    alto_util = alto_in - 0.15
    s = size
    while s > minimo and _alto_texto(parrafos, ancho_util, s, esp_despues=esp, mono=mono) > alto_util:
        s -= 1
    if _alto_texto(parrafos, ancho_util, s, esp_despues=esp, mono=mono) > alto_util:
        _aviso(f"DESBORDE en {donde}: el texto no entra ni a {s} pt -> acortar")
    return s


def _bullet(p, char="•", color="FFFFFF", size=16):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(Inches(0.25)))
    pPr.set("indent", str(-Inches(0.2)))
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
        for e in pPr.findall(qn(tag)):
            pPr.remove(e)
    bclr = etree.SubElement(pPr, qn("a:buClr"))
    etree.SubElement(bclr, qn("a:srgbClr")).set("val", color)
    etree.SubElement(pPr, qn("a:buSzPts")).set("val", str(int(size * 100)))
    bf = etree.SubElement(pPr, qn("a:buFont"))
    bf.set("typeface", "Arial")
    bc = etree.SubElement(pPr, qn("a:buChar"))
    bc.set("char", char)


def _sin_bullet(p):
    pPr = p._p.get_or_add_pPr()
    etree.SubElement(pPr, qn("a:buNone"))


def caja(slide, x, y, w, h, fill=None, parrafos=None, size=16, bold=False, color="FFFFFF",
         align="l", anchor="ctr", font=TEXTO_FONT, bullets=False, forma=MSO_SHAPE.RECTANGLE,
         theme_fill=None, theme_color=None, esp=0, margen=0.12, nombre=None, italic=False,
         sombra=None):
    shp = slide.shapes.add_shape(forma, Inches(x), Inches(y), Inches(w), Inches(h))
    if nombre:
        shp.name = nombre
    if theme_fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.theme_color = theme_fill
    elif fill:
        shp.fill.solid()
        shp.fill.fore_color.rgb = _rgb(fill)
    else:
        shp.fill.background()
    shp.line.fill.background()
    if sombra is None:
        sombra = bool(fill or theme_fill is not None)
    eff = etree.SubElement(shp._element.spPr, qn("a:effectLst"))
    if sombra:
        sh = etree.SubElement(eff, qn("a:outerShdw"))
        for k, v in (("blurRad", "40000"), ("rotWithShape", "0"), ("dir", "5400000"), ("dist", "23000")):
            sh.set(k, v)
        c = etree.SubElement(sh, qn("a:srgbClr")); c.set("val", "000000")
        etree.SubElement(c, qn("a:alpha")).set("val", "34902")
    tf = shp.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    for side in ("margin_left", "margin_right"):
        setattr(tf, side, Inches(margen))
    tf.margin_top = tf.margin_bottom = Inches(0.06)
    tf.vertical_anchor = {"ctr": MSO_ANCHOR.MIDDLE, "t": MSO_ANCHOR.TOP, "b": MSO_ANCHOR.BOTTOM}[anchor]
    if parrafos is None:
        parrafos = []
    if isinstance(parrafos, str):
        parrafos = [parrafos]
    for i, texto in enumerate(parrafos):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        if esp:
            p.space_after = Pt(esp)
        runs = texto if isinstance(texto, list) else [(texto, {})]
        for rt, ropts in runs:
            r = p.add_run()
            r.text = rt
            f = r.font
            f.name = ropts.get("font", font)
            f.size = Pt(ropts.get("size", size))
            f.bold = ropts.get("bold", bold)
            f.italic = ropts.get("italic", italic)
            if theme_color is not None and "color" not in ropts:
                f.color.theme_color = theme_color
            else:
                f.color.rgb = _rgb(ropts.get("color", color))
        if bullets:
            _bullet(p, color=color, size=size)
        else:
            _sin_bullet(p)
    return shp


def imagen(slide, nombre, x, y, w=None, h=None):
    if h is not None and h < 1.6:
        _aviso(f"Ilustración '{nombre}' omitida: queda menos de 1.6 pulgadas de alto")
        return None
    ruta = os.path.join(ILUS, nombre + ".png")
    if not os.path.exists(ruta):
        _aviso(f"Falta la ilustración '{nombre}'")
        return None
    from PIL import Image
    iw, ih = Image.open(ruta).size
    if w and h:  # encajar manteniendo proporción, centrado en el área
        esc = min(w / iw, h / ih)
        ww, hh = iw * esc, ih * esc
        return slide.shapes.add_picture(ruta, Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2),
                                        Inches(ww), Inches(hh))
    return slide.shapes.add_picture(ruta, Inches(x), Inches(y), Inches(w) if w else None,
                                    Inches(h) if h else None)


def flecha(slide, x1, y1, x2, y2, color="000000", ancho=1.75):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = _rgb(color)
    c.line.width = Pt(ancho)
    ln = c.line._get_or_add_ln()
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle")
    return c


# ---------------------------------------------------------------- estructura
class Deck:
    def __init__(self):
        self.prs = Presentation(PLANTILLA)
        lst = self.prs.slides._sldIdLst
        for sldId in list(lst):
            self.prs.part.drop_rel(sldId.rId)
            lst.remove(sldId)
        self.lay_portada = self.prs.slide_layouts[0]
        self.lay_contenido = self.prs.slide_layouts[1]
        self.n = 0

    def nueva(self, portada=False):
        s = self.prs.slides.add_slide(self.lay_portada if portada else self.lay_contenido)
        for ph in list(s.placeholders):
            ph._element.getparent().remove(ph._element)
        if portada:
            cSld = s._element.find(qn("p:cSld"))
            bg = etree.fromstring('<p:bg xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                                  'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:bgPr>'
                                  '<a:solidFill><a:srgbClr val="F7F8FA"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>')
            cSld.insert(0, bg)
        self.n += 1
        return s

    def guardar(self, ruta):
        self.prs.save(ruta)


def encabezado(slide, titulo, subtitulo=None, donde=""):
    caja(slide, 0, 0, 0.20, 1.45, theme_fill=MSO_THEME_COLOR.ACCENT_1, nombre="Barra")
    if len(titulo) > 34:
        _aviso(f"Título largo ({len(titulo)} car.) en {donde}: '{titulo}'")
    caja(slide, 0.38, 0.02, 11.70, 1.11, parrafos=[titulo], size=60 if len(titulo) <= 30 else 52,
         bold=True, font=TITULO_FONT, theme_color=MSO_THEME_COLOR.ACCENT_1, anchor="t",
         nombre="Título")
    if subtitulo:
        if len(subtitulo) > 95:
            _aviso(f"Subtítulo largo en {donde}")
        caja(slide, 0.45, 1.01, 11.63, 0.40, parrafos=[subtitulo], size=18, color="000000",
             anchor="t", nombre="Subtítulo")


def nota(slide, texto, x, y, w, h, donde):
    s = _ajustar([texto], w, h, 16, 14, donde + " (nota)")
    caja(slide, x, y, w, h, fill=NOTA_BG, parrafos=[texto], size=s, color=NOTA_TX, align="c",
         nombre="Nota")


# ---------------------------------------------------------------- tipos
def t_portada(d, s, c, donde):
    caja(s, 0, 2.60, 13.333, 2.29, fill=AZUL, nombre="Banda")
    titulo = c["titulo"]
    size = 72 if len(titulo) <= 40 else 60
    caja(s, 0.4, 2.55, 12.53, 2.39, parrafos=[titulo], size=size, bold=True, font=TITULO_FONT,
         color="FFFFFF", align="c", nombre="Título")
    if c.get("etiqueta"):
        caja(s, 0.4, 5.05, 12.53, 0.5, parrafos=[c["etiqueta"]], size=18, color="17406D",
             align="c", bold=True, nombre="Etiqueta")


def t_separador(d, s, c, donde):
    caja(s, 0, 3.24, 13.333, 1.68, theme_fill=MSO_THEME_COLOR.ACCENT_1, nombre="Banda")
    caja(s, 0, 3.24, 13.333, 1.68 if not c.get("detalle") else 1.15, parrafos=[c["titulo"]],
         size=72, bold=True, font=TITULO_FONT, color="FFFFFF", align="c", nombre="Título")
    if c.get("detalle"):
        caja(s, 0.5, 4.27, 12.33, 0.55, parrafos=[c["detalle"]], size=20, color="FFFFFF",
             align="c", nombre="Detalle")


def t_cierre(d, s, c, donde):
    t_separador(d, s, {"titulo": c.get("titulo", "En la próxima clase"), "detalle": c.get("detalle")}, donde)


def _bloque(s, x, y, w, h_cab, h_cuerpo, titulo, items, donde, size=16, fill_cab=AZUL,
            fill_cuerpo=NEGRO, bullets=True, size_cab=18):
    caja(s, x, y, w, h_cab, fill=fill_cab, parrafos=[titulo], size=size_cab, bold=True, align="c",
         nombre="Cabecera")
    if isinstance(items, str):
        items = [items]
    sz = _ajustar(items, w - (0.25 if bullets else 0), h_cuerpo, size, 12, donde, esp=4)
    caja(s, x, y + h_cab, w, h_cuerpo, fill=fill_cuerpo, parrafos=items, size=sz, bullets=bullets,
         esp=4, margen=0.2, nombre="Cuerpo")


def t_cajas(d, s, c, donde):
    """1 a 3 cajas (cabecera azul + cuerpo negro) apiladas, con ilustración al costado."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    cajas = c["cajas"]
    lado = c.get("lado", "izq")  # lado de las cajas
    tiene_img = bool(c.get("imagen"))
    w = 5.9 if tiene_img else 11.9
    x = 0.65 if lado == "izq" or not tiene_img else 6.85
    y0, y1 = 1.65, (6.35 if c.get("nota") else 7.15)
    n = len(cajas)
    gap = 0.3
    disp = y1 - y0 - gap * (n - 1)
    hc = 0.5
    alturas = []
    pesos = [max(1, sum(_lineas(i, w - 0.5, 16) for i in (b["items"] if isinstance(b["items"], list) else [b["items"]]))) for b in cajas]
    for p in pesos:
        alturas.append(max(1.0, (disp - n * hc) * p / sum(pesos)))
    y = y0
    for b, hb in zip(cajas, alturas):
        _bloque(s, x, y, w, hc, hb, b["titulo"], b["items"], donde)
        y += hc + hb + gap
    if tiene_img:
        ix = 6.75 if lado == "izq" else 0.5
        imagen(s, c["imagen"], ix, 1.6, 6.1, 5.6 if not c.get("nota") else 4.7)
    if c.get("nota"):
        nota(s, c["nota"], 0.65, 6.5, 12.05, 0.75, donde)


def t_pasos(d, s, c, donde):
    """3 a 5 pasos en columnas con flechas, nota y opcional ilustración abajo."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    pasos = c["pasos"]
    n = len(pasos)
    total, gap = 12.05, 0.32
    w = (total - gap * (n - 1)) / n
    hc = 0.75
    hb = c.get("alto", 2.1 if c.get("imagen") else 3.2)
    y = 1.75
    for i, p in enumerate(pasos):
        x = 0.65 + i * (w + gap)
        titulo = p["titulo"] if c.get("sin_numero") else f"{i + 1}  {p['titulo']}"
        caja(s, x, y, w, hc, fill=AZUL, parrafos=[titulo], size=16 if n > 3 else 18, bold=True,
             align="c", nombre="Cabecera")
        sz = _ajustar([p["texto"]], w, hb, 16 if n <= 3 else 14, 12, f"{donde} paso {i + 1}")
        caja(s, x, y + hc, w, hb, fill=NEGRO, parrafos=[p["texto"]], size=sz, anchor="t",
             margen=0.15, nombre="Cuerpo")
        if i < n - 1:
            caja(s, x + w + 0.05, y + hc / 2 - 0.15, gap - 0.1, 0.3, fill=CELESTE,
                 forma=MSO_SHAPE.RIGHT_ARROW, nombre="Flecha")
    yn = y + hc + hb + 0.3
    if c.get("nota"):
        nota(s, c["nota"], 0.65, yn, 12.05, 0.75, donde)
        yn += 0.85
    if c.get("imagen"):
        imagen(s, c["imagen"], 3.5, yn, 6.3, 7.35 - yn)


def t_tabla(d, s, c, donde):
    """Tabla con cabecera celeste, primera columna azul y celdas negras."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    enc, filas = c["encabezados"], c["filas"]
    ncol = len(enc)
    total, gap = 11.9, 0.15
    anchos = c.get("anchos")
    if not anchos:
        primero = 2.8 if ncol >= 3 else 3.6
        resto = (total - primero - gap * (ncol - 1)) / (ncol - 1)
        anchos = [primero] + [resto] * (ncol - 1)
    else:
        esc = (total - gap * (ncol - 1)) / sum(anchos)
        anchos = [a * esc for a in anchos]
    y = 1.75
    xs = [0.65]
    for a in anchos[:-1]:
        xs.append(xs[-1] + a + gap)
    for j, h in enumerate(enc):
        caja(s, xs[j], y, anchos[j], 0.55, fill=CELESTE, parrafos=[h], size=18, bold=True,
             align="c", nombre="Encabezado")
    y += 0.55 + 0.1
    disp = 7.2 - y - 0.1 * (len(filas) - 1)
    # alto de fila según contenido
    size = 14
    req = [max(_alto_texto([str(t)], anchos[j] - 0.3, size) + 0.2 for j, t in enumerate(f)) for f in filas]
    esc = min(1.0, disp / sum(req)) if sum(req) > disp else 1.0
    hmin = min(0.95, disp / len(filas))
    altos = [max(hmin if sum(req) < disp else r * esc, r * esc) for r in req]
    if sum(altos) > disp + 0.01:
        altos = [disp / len(filas)] * len(filas)
    for i, f in enumerate(filas):
        h = altos[i]
        for j, t in enumerate(f):
            sz = _ajustar([str(t)], anchos[j], h, 14, 11, f"{donde} fila {i + 1} col {j + 1}")
            caja(s, xs[j], y, anchos[j], h, fill=AZUL if j == 0 else NEGRO, parrafos=[str(t)],
                 size=sz, bold=False, nombre="Celda")
        y += h + 0.1


def t_letras(d, s, c, donde):
    """Ilustración a la izquierda y 3 a 5 filas con letra o ícono + título + texto."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    items = c["items"]
    n = len(items)
    imagen(s, c.get("imagen", "tableros"), 0.25, 1.6, 5.5, 5.6)
    y0, y1, gap = 1.62, 7.15, 0.2
    h = (y1 - y0 - gap * (n - 1)) / n
    for i, it in enumerate(items):
        y = y0 + i * (h + gap)
        col = AZULES[i % len(AZULES)]
        caja(s, 5.89, y, 1.04, h, fill=col, parrafos=[it["letra"]], size=30 if len(it["letra"]) <= 2 else 18,
             bold=True, align="c", font="Montserrat", nombre="Letra")
        texto = [[(it["titulo"], {"bold": True, "size": 18})], [(it["texto"], {"bold": False, "size": 15})]]
        sz_ok = _alto_texto([it["titulo"]], 5.2, 18) + _alto_texto([it["texto"]], 5.2, 15) <= h - 0.1
        if not sz_ok:
            texto = [[(it["titulo"], {"bold": True, "size": 16})], [(it["texto"], {"bold": False, "size": 13})]]
            if _alto_texto([it["titulo"]], 5.2, 16) + _alto_texto([it["texto"]], 5.2, 13) > h - 0.1:
                _aviso(f"DESBORDE en {donde} item {i + 1}")
        caja(s, 7.01, y, 5.49, h, fill=col, parrafos=texto, margen=0.2, nombre="Texto")


def t_tarjetas(d, s, c, donde):
    """2 a 4 tarjetas numeradas (cabecera negra con número, cuerpo azul), nota e imagen."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    tarjetas = c["tarjetas"]
    n = len(tarjetas)
    total, gap = 12.1, 0.18
    w = (total - gap * (n - 1)) / n
    y = 1.6
    hb = c.get("alto", 2.25 if c.get("imagen") else 3.6)
    for i, t in enumerate(tarjetas):
        x = 0.58 + i * (w + gap)
        caja(s, x, y, w, hb, fill=AZULES[i % 4], nombre="Fondo")
        caja(s, x, y, w, 0.55, theme_fill=MSO_THEME_COLOR.TEXT_1, nombre="Cabecera")
        st = 18 if _lineas(t["titulo"], w - 0.6, 18) == 1 else 15
        caja(s, x + 0.46, y, w - 0.46, 0.55, parrafos=[t["titulo"]], size=st, bold=True, align="c",
             color="FFFFFF", margen=0.05, nombre="Título tarjeta")
        caja(s, x, y, 0.46, 0.55, fill=OSCUROS[i % 5], parrafos=[str(i + 1)], size=16, bold=True,
             align="c", margen=0.02, nombre="Número")
        items = t["items"] if isinstance(t["items"], list) else [t["items"]]
        sz = _ajustar(items, w - 0.5, hb - 0.75, 16 if n <= 3 else 14, 12, f"{donde} tarjeta {i + 1}", esp=4)
        caja(s, x + 0.1, y + 0.7, w - 0.2, hb - 0.8, parrafos=items, size=sz, bullets=True, anchor="t",
             esp=4, nombre="Cuerpo")
    yn = y + hb + 0.2
    if c.get("nota"):
        nota(s, c["nota"], 0.58, yn, 12.1, 0.65, donde)
        yn += 0.75
    if c.get("imagen"):
        imagen(s, c["imagen"], 3.9, yn, 5.5, 7.4 - yn)


def t_filas(d, s, c, donde):
    """Filas etiqueta (azul) + contenido (negro), como las diapositivas de prompts."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    filas = c["filas"]
    n = len(filas)
    y0 = 1.75 if n > 5 else 2.05
    gap = 0.1
    disp = 7.25 - y0 - gap * (n - 1)
    h = min(0.9 if n <= 5 else 1.0, disp / n)
    we = c.get("ancho_etiqueta", 2.1)
    for i, (et, tx) in enumerate(filas):
        y = y0 + i * (h + gap)
        caja(s, 0.65, y, we, h, fill=AZUL, parrafos=[et], size=16, bold=True, align="c", nombre="Etiqueta")
        sz = _ajustar([tx], 11.8 - we, h, 16, 12, f"{donde} fila {i + 1}")
        caja(s, 0.65 + we, y, 11.8 - we, h, fill=NEGRO, parrafos=[tx], size=sz, margen=0.2, nombre="Contenido")


def t_codigo(d, s, c, donde):
    """Bloque de código (fondo negro, monoespaciada) con explicación opcional a la derecha."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    lineas = c["codigo"].strip("\n").split("\n")
    expl = c.get("explicacion")
    w = 7.6 if expl else 12.05
    h = 5.05
    caja(s, 0.65, 1.65, w, 0.45, fill=AZUL, parrafos=[c.get("archivo", "Python")], size=14, bold=True,
         nombre="Archivo")
    # tamaño: que entren las líneas a lo alto y a lo ancho
    larga = max(len(l) for l in lineas)
    size = 14
    while size > 9 and (len(lineas) * size * 1.18 / 72 > h - 0.3 or larga * size * 0.6 / 72 > w - 0.35):
        size -= 0.5
    if len(lineas) * size * 1.18 / 72 > h - 0.3 or larga * size * 0.6 / 72 > w - 0.35:
        _aviso(f"DESBORDE de código en {donde}: {len(lineas)} líneas, la más larga de {larga} car.")
    shp = caja(s, 0.65, 2.1, w, h, fill="111111", parrafos=lineas, size=size, font=MONO_FONT,
               color="E6EDF3", anchor="t", margen=0.18, nombre="Código")
    for p in shp.text_frame.paragraphs:
        p.line_spacing = 1.0
        for r in p.runs:
            t = r.text.lstrip()
            if t.startswith("#"):
                r.font.color.rgb = _rgb("7EE787")
    if expl:
        _bloque(s, 8.5, 1.65, 4.2, 0.45, 5.05, c.get("titulo_explicacion", "Qué hace"), expl, donde,
                size=15, size_cab=16)


def t_grafico(d, s, c, donde):
    """Gráfico nativo (líneas, barras o dispersión) + comentario a la derecha."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    tipo = c.get("tipo_grafico", "linea")
    w = 7.6 if c.get("comentario") else 12.05
    if tipo == "dispersion":
        cd = XyChartData()
        for nombre, puntos in c["series"].items():
            ser = cd.add_series(nombre)
            for xx, yy in puntos:
                ser.add_data_point(xx, yy)
        ct = XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS
    else:
        cd = CategoryChartData()
        cd.categories = c["categorias"]
        for nombre, vals in c["series"].items():
            cd.add_series(nombre, vals)
        ct = XL_CHART_TYPE.LINE_MARKERS if tipo == "linea" else XL_CHART_TYPE.COLUMN_CLUSTERED
    gf = s.shapes.add_chart(ct, Inches(0.65), Inches(1.65), Inches(w), Inches(5.55), cd)
    ch = gf.chart
    ch.has_title = False
    ch.font.name = TEXTO_FONT
    ch.font.size = Pt(12)
    colores = ["0F6FC6", "000000", "009DD9", "0C4799"]
    for i, ser in enumerate(ch.series):
        col = _rgb(colores[i % 4])
        if tipo == "barras":
            ser.invert_if_negative = False
            ser.format.fill.solid()
            ser.format.fill.fore_color.rgb = col
        else:
            ser.format.line.color.rgb = col
            ser.format.line.width = Pt(2.5)
            ser.smooth = False
            if tipo == "linea":
                ser.marker.format.fill.solid()
                ser.marker.format.fill.fore_color.rgb = col
                ser.marker.format.line.color.rgb = col
        if tipo == "barras" and c.get("valores", True):
            ser.data_labels.show_value = True
            ser.data_labels.font.size = Pt(11)
            ser.data_labels.number_format = c.get("formato", "General")
            ser.data_labels.number_format_is_linked = False
    if len(c["series"]) > 1:
        ch.has_legend = True
        ch.legend.position = XL_LEGEND_POSITION.BOTTOM
        ch.legend.include_in_layout = False
    else:
        ch.has_legend = False
    va = ch.value_axis
    va.major_gridlines.format.line.color.rgb = _rgb("D9D9D9")
    va.format.line.fill.background()
    for eje, clave in ((ch.category_axis, "eje_x"), (va, "eje_y")):
        if c.get(clave):
            eje.has_title = True
            eje.axis_title.text_frame.text = c[clave]
            r = eje.axis_title.text_frame.paragraphs[0].runs[0]
            r.font.size = Pt(12)
            r.font.bold = False
    if c.get("y_max") is not None:
        va.maximum_scale = c["y_max"]
    if c.get("y_min") is not None:
        va.minimum_scale = c["y_min"]
    if tipo == "dispersion" and c.get("x_max") is not None:
        ch.category_axis.maximum_scale = c["x_max"]
        ch.category_axis.minimum_scale = c.get("x_min", 0)
    if c.get("comentario"):
        _bloque(s, 8.5, 1.65, 4.2, 0.5, 5.05, c.get("titulo_comentario", "Cómo leerlo"), c["comentario"],
                donde, size=15)


def t_diagrama(d, s, c, donde):
    """Nodos con posición en pulgadas (zona útil x 0.6–12.7, y 1.6–7.2) y flechas entre ellos."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    estilos = {
        "azul": dict(fill=AZUL, color="FFFFFF"),
        "negro": dict(fill=NEGRO, color="FFFFFF"),
        "celeste": dict(fill=CELESTE, color="FFFFFF"),
        "oscuro": dict(fill="0C4799", color="FFFFFF"),
        "nota": dict(fill=NOTA_BG, color=NOTA_TX),
        "marco": dict(fill="FFFFFF", color=AZUL),
    }
    pos = {}
    for nd in c["nodos"]:
        e = estilos[nd.get("estilo", "azul")]
        txt = nd["texto"] if isinstance(nd["texto"], list) else [nd["texto"]]
        x, y, w, h = nd["x"], nd["y"], nd["w"], nd["h"]
        if x < 0.5 or x + w > 12.85 or y < 1.5 or y + h > 7.35:
            _aviso(f"Nodo '{nd['id']}' fuera de la zona útil en {donde}")
        sz = _ajustar(txt, w, h if nd.get("estilo") != "marco" else 0.5, nd.get("size", 16), 11,
                      f"{donde} nodo {nd['id']}")
        shp = caja(s, x, y, w, h, fill=e["fill"], parrafos=txt, size=sz, color=e["color"],
                   bold=nd.get("bold", nd.get("estilo") in (None, "azul", "oscuro", "celeste", "marco")),
                   align="c", anchor="t" if nd.get("estilo") == "marco" else "ctr",
                   nombre=f"Nodo {nd['id']}")
        if nd.get("estilo") == "marco":
            shp.line.color.rgb = _rgb(AZUL)
            shp.line.width = Pt(2)
        pos[nd["id"]] = (x, y, w, h)
    for f in c.get("flechas", []):
        a, b = pos[f[0]], pos[f[1]]
        ax, ay = a[0] + a[2] / 2, a[1] + a[3] / 2
        bx, by = b[0] + b[2] / 2, b[1] + b[3] / 2
        # salir y entrar por el borde más cercano
        if abs(bx - ax) * (a[3] + b[3]) >= abs(by - ay) * (a[2] + b[2]):
            x1 = a[0] + a[2] if bx > ax else a[0]
            x2 = b[0] if bx > ax else b[0] + b[2]
            y1 = y2 = (max(a[1], b[1]) + min(a[1] + a[3], b[1] + b[3])) / 2 \
                if min(a[1] + a[3], b[1] + b[3]) > max(a[1], b[1]) else None
            if y1 is None:
                y1, y2 = ay, by
        else:
            y1 = a[1] + a[3] if by > ay else a[1]
            y2 = b[1] if by > ay else b[1] + b[3]
            x1 = x2 = (max(a[0], b[0]) + min(a[0] + a[2], b[0] + b[2])) / 2 \
                if min(a[0] + a[2], b[0] + b[2]) > max(a[0], b[0]) else None
            if x1 is None:
                x1, x2 = ax, bx
        flecha(s, x1, y1, x2, y2)
        if len(f) > 2 and f[2]:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            if abs(x2 - x1) > abs(y2 - y1):  # horizontal: encima de la línea, sin pisar nodos
                largo = max(abs(x2 - x1) - 0.1, 0.5)
                if _lineas(f[2], largo + 0.15, 10 if largo < 1 else 11) > 1:
                    _aviso(f"Etiqueta de flecha '{f[2]}' larga para el espacio en {donde}")
                caja(s, mx - largo / 2, my - 0.38, largo, 0.34, parrafos=[f[2]], size=10 if largo < 1 else 11,
                     color="17406D", align="c", italic=True, margen=0.0, sombra=False, nombre="Etiqueta flecha")
            else:  # vertical: a la derecha, o a la izquierda si no entra
                largo = 1.8
                a_derecha = mx + 0.1 + largo <= 12.85
                xl = mx + 0.1 if a_derecha else mx - 0.1 - largo
                caja(s, xl, my - 0.18, largo, 0.36, parrafos=[f[2]], size=11, color="17406D",
                     align="l" if a_derecha else "r", italic=True, margen=0.0, sombra=False,
                     nombre="Etiqueta flecha")
    if c.get("nota"):
        nota(s, c["nota"], 0.65, 6.55, 12.05, 0.7, donde)


def t_metricas(d, s, c, donde):
    """2 a 4 cifras grandes con su etiqueta, nota e ilustración opcional."""
    encabezado(s, c["titulo"], c.get("subtitulo"), donde)
    items = c["items"]
    n = len(items)
    total, gap = 12.05, 0.3
    w = (total - gap * (n - 1)) / n
    y = 1.75
    compacto = bool(c.get("imagen") and c.get("nota"))
    hc, he = (1.3, 1.05) if compacto else (1.6, 1.3)
    largo = max(len(it["valor"]) for it in items)
    sv = 54 if largo <= 6 else 40
    if compacto:
        sv = min(sv, 46)
    for i, it in enumerate(items):
        x = 0.65 + i * (w + gap)
        caja(s, x, y, w, hc, fill=AZULES[i % 4], parrafos=[it["valor"]], size=sv,
             bold=True, font=TITULO_FONT, align="c", nombre="Cifra")
        sz = _ajustar([it["etiqueta"]], w, he, 16, 12, f"{donde} cifra {i + 1}")
        caja(s, x, y + hc, w, he, fill=NEGRO, parrafos=[it["etiqueta"]], size=sz, align="c",
             nombre="Etiqueta")
    yn = y + hc + he + 0.25
    if c.get("nota"):
        hn = 0.65 if compacto else 0.75
        nota(s, c["nota"], 0.65, yn, 12.05, hn, donde)
        yn += hn + 0.1
    if c.get("imagen"):
        imagen(s, c["imagen"], 3.9, yn, 5.5, 7.4 - yn)


def t_laboratorio(d, s, c, donde):
    """Diapositiva de laboratorio: ilustración, objetivo, pasos y herramientas."""
    encabezado(s, c.get("titulo", "Laboratorio"), c.get("subtitulo"), donde)
    imagen(s, c.get("imagen", "codigo"), 0.35, 1.6, 5.6, 5.0)
    herr = c.get("herramientas", [])
    if herr:
        n = len(herr)
        wp = min(1.7, (5.6 - 0.15 * (n - 1)) / n)
        x0 = 0.35 + (5.6 - (wp * n + 0.15 * (n - 1))) / 2
        for i, h in enumerate(herr):
            caja(s, x0 + i * (wp + 0.15), 6.7, wp, 0.45, fill=AZUL, parrafos=[h.upper()], size=12,
                 bold=True, align="c", forma=MSO_SHAPE.ROUNDED_RECTANGLE, margen=0.04, nombre="Herramienta")
    _bloque(s, 6.3, 1.65, 6.4, 0.5, 0.95, "Objetivo", [c["objetivo"]], donde, bullets=False)
    _bloque(s, 6.3, 3.3, 6.4, 0.5, 3.4, "Pasos", c["pasos"], donde, size=15)


def t_pregunta(d, s, c, donde):
    """Pregunta de quiz con cuatro opciones; la correcta lleva la marca verde."""
    encabezado(s, f"Pregunta N°{c['numero']}", c["pregunta"], donde)
    imagen(s, c.get("imagen", "quiz"), 0.06, 2.0, 6.5, 5.0)
    for i, op in enumerate(c["opciones"]):
        y = 2.25 + i * 1.24
        sz = _ajustar([op], 5.55, 0.98, 16, 13, f"{donde} opción {i + 1}")
        caja(s, 6.85, y, 5.55, 0.98, fill=OPCION, parrafos=[op], size=sz, nombre=f"Opción {i + 1}")
        if i == c["correcta"]:
            caja(s, 6.65, y, 0.20, 0.98, fill=VERDE, nombre="Correcta")


TIPOS = {k[2:]: v for k, v in globals().items() if k.startswith("t_")}


def construir(archivo, diapositivas):
    d = Deck()
    for i, c in enumerate(diapositivas, 1):
        tipo = c["tipo"]
        donde = f"{archivo} diap. {i} ({tipo})"
        s = d.nueva(portada=tipo in ("portada", "separador", "cierre"))
        TIPOS[tipo](d, s, c, donde)
        if c.get("notas"):
            s.notes_slide.notes_text_frame.text = c["notas"]
        else:
            _aviso(f"Sin notas del orador en {donde}")
    ruta = os.path.join(SALIDA, archivo + ".pptx")
    d.guardar(ruta)
    return ruta, d.n


if __name__ == "__main__":
    from cursada import SEMANAS
    os.makedirs(SALIDA, exist_ok=True)
    semanas = [int(a) for a in sys.argv[1:]] or sorted(SEMANAS)
    for sem in semanas:
        if sem not in SEMANAS:
            print(f"(la semana {sem} no tiene presentación)")
            continue
        archivo, diapositivas = SEMANAS[sem]()
        ruta, n = construir(archivo, diapositivas)
        print(f"OK {os.path.basename(ruta)}: {n} diapositivas")
    for a in AVISOS:
        print("AVISO:", a)
