"""Convierte los Markdown de ../evaluaciones a Word (.docx) con un estilo sobrio.

Soporta títulos, párrafos con **negrita**, `código` y *cursiva*, listas con viñetas
y numeradas, tablas y bloques de código. Uso: python md_a_docx.py
"""
import glob
import os
import re

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AZUL = RGBColor(0x0F, 0x6F, 0xC6)
CARPETA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "evaluaciones")


def _runs(par, texto):
    patron = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
    for parte in patron.split(texto):
        if not parte:
            continue
        if parte.startswith("**"):
            r = par.add_run(parte[2:-2]); r.bold = True
        elif parte.startswith("`"):
            r = par.add_run(parte[1:-1]); r.font.name = "Courier New"; r.font.size = Pt(9.5)
        elif parte.startswith("*") and len(parte) > 2:
            r = par.add_run(parte[1:-1]); r.italic = True
        else:
            par.add_run(parte.replace("\\|", "|"))


def _sombrear(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def _celdas(linea):
    linea = linea.strip().strip("|")
    return [c.strip() for c in re.split(r"(?<!\\)\|", linea)]


def convertir(ruta_md):
    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(2.2)
    sec.top_margin = sec.bottom_margin = Cm(2)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    for nivel, tam in ((1, 18), (2, 14), (3, 12)):
        st = doc.styles[f"Heading {nivel}"]
        st.font.name = "Calibri"; st.font.size = Pt(tam); st.font.color.rgb = AZUL; st.font.bold = True

    lineas = open(ruta_md, encoding="utf-8").read().split("\n")
    i = 0
    while i < len(lineas):
        l = lineas[i]
        if l.startswith("```"):
            bloque = []
            i += 1
            while i < len(lineas) and not lineas[i].startswith("```"):
                bloque.append(lineas[i]); i += 1
            t = doc.add_table(rows=1, cols=1)
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = t.cell(0, 0)
            _sombrear(c, "F2F4F7")
            p = c.paragraphs[0]
            for k, b in enumerate(bloque):
                r = p.add_run(b); r.font.name = "Courier New"; r.font.size = Pt(9)
                if k < len(bloque) - 1:
                    r.add_break()
            doc.add_paragraph()
        elif l.startswith("|") and i + 1 < len(lineas) and re.match(r"^\|\s*-", lineas[i + 1]):
            enc = _celdas(l)
            filas = []
            i += 2
            while i < len(lineas) and lineas[i].startswith("|"):
                filas.append(_celdas(lineas[i])); i += 1
            i -= 1
            t = doc.add_table(rows=1 + len(filas), cols=len(enc))
            t.style = "Table Grid"
            for j, h in enumerate(enc):
                c = t.cell(0, j); _sombrear(c, "0F6FC6")
                p = c.paragraphs[0]; r = p.add_run(h); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
                r.font.size = Pt(10)
            for fi, f in enumerate(filas, 1):
                for j in range(len(enc)):
                    p = t.cell(fi, j).paragraphs[0]
                    _runs(p, f[j] if j < len(f) else "")
                    for r in p.runs:
                        r.font.size = Pt(10)
            doc.add_paragraph()
        elif l.startswith("#"):
            nivel = len(l) - len(l.lstrip("#"))
            doc.add_heading(l.lstrip("#").strip(), level=min(nivel, 3))
        elif re.match(r"^\s*[-*] ", l):
            sangria = len(l) - len(l.lstrip())
            p = doc.add_paragraph(style="List Bullet 2" if sangria >= 2 else "List Bullet")
            _runs(p, re.sub(r"^\s*[-*] ", "", l))
        elif re.match(r"^\s*\d+\. ", l):
            p = doc.add_paragraph()  # numeración explícita: Word no reinicia "List Number"
            p.paragraph_format.left_indent = Cm(0.9)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            _runs(p, l.strip())
        elif l.strip():
            p = doc.add_paragraph()
            _runs(p, l.strip())
        i += 1
    salida = ruta_md[:-3] + ".docx"
    doc.save(salida)
    return salida


if __name__ == "__main__":
    for md in sorted(glob.glob(os.path.join(CARPETA, "*.md"))):
        print("OK", os.path.basename(convertir(md)))
