# Utilidades comunes para los Word de Derecho Procesal II, unidad 2 (python-docx). Copia adaptada de la de Civil II.
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Arial"
ESTUDIANTE = "Jhonny Mauricio Padilla Alvear"
DOCENTE = "Mgtr. Ximena Alexandra Orosco Aguilar"


def nuevo_doc():
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    for m in ("left_margin", "right_margin"):
        setattr(s, m, Cm(2.5))
    s.top_margin = s.bottom_margin = Cm(2.5)
    st = d.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = st.paragraph_format
    pf.space_after = Pt(6)
    pf.line_spacing = 1.15
    for name, size in (("Heading 1", 14), ("Heading 2", 12), ("Heading 3", 11)):
        h = d.styles[name]
        h.font.name = FONT
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5A)
        h.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        h.paragraph_format.space_before = Pt(12 if name != "Heading 3" else 8)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True
    # idioma español
    rpr = st.element.get_or_add_rPr()
    lang = OxmlElement("w:lang")
    lang.set(qn("w:val"), "es-EC")
    rpr.append(lang)
    return d


def _runs(p, texto, size=None, color=None):
    # **negrita** y *cursiva*
    partes = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", texto)
    for parte in partes:
        if not parte:
            continue
        if parte.startswith("**"):
            r = p.add_run(parte[2:-2]); r.bold = True
        elif parte.startswith("*"):
            r = p.add_run(parte[1:-1]); r.italic = True
        else:
            r = p.add_run(parte)
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = RGBColor.from_string(color)
    return p


def par(d, texto, align="j", size=None, after=None, before=None, indent=None, color=None, keep=False):
    p = d.add_paragraph()
    _runs(p, texto, size, color)
    p.alignment = {"j": WD_ALIGN_PARAGRAPH.JUSTIFY, "c": WD_ALIGN_PARAGRAPH.CENTER,
                   "l": WD_ALIGN_PARAGRAPH.LEFT, "r": WD_ALIGN_PARAGRAPH.RIGHT}[align]
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    if before is not None:
        p.paragraph_format.space_before = Pt(before)
    if indent is not None:
        p.paragraph_format.left_indent = Cm(indent)
    if keep:
        p.paragraph_format.keep_with_next = True
    return p


def titulo(d, texto, nivel=1):
    return d.add_heading(texto, level=nivel)


def viñetas(d, items, numerada=False):
    for it in items:
        p = d.add_paragraph(style="List Number" if numerada else "List Bullet")
        _runs(p, it)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(3)


def _sombra(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def tabla(d, filas, anchos_cm, cabecera=True, color_cab="1F3A5A", size=9.5, zebra="F2F5F9"):
    t = d.add_table(rows=len(filas), cols=len(filas[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, fila in enumerate(filas):
        for j, txt in enumerate(fila):
            c = t.cell(i, j)
            c.width = Cm(anchos_cm[j])
            c.paragraphs[0].text = ""
            p = c.paragraphs[0]
            _runs(p, txt, size)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.05
            if cabecera and i == 0:
                for r in p.runs:
                    r.bold = True; r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                _sombra(c, color_cab)
            elif zebra and i % 2 == 0:
                _sombra(c, zebra)
    # repetir cabecera
    if cabecera:
        trPr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def salto(d):
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def portada(d, actividad, titulo_trabajo, extra=None, version=""):
    par(d, "UNIVERSIDAD NACIONAL DE LOJA", "c", 15, after=2).runs[0].bold = True
    par(d, "Facultad Jurídica, Social y Administrativa", "c", 12, after=2)
    par(d, "Carrera de Derecho · Unidad de Educación a Distancia", "c", 12, after=60)
    par(d, "Derecho Procesal II (No Penal)", "c", 13, after=4).runs[0].bold = True
    par(d, actividad, "c", 12, after=30)
    p = par(d, titulo_trabajo, "c", 17, after=60)
    for r in p.runs:
        r.bold = True; r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5A)
    filas = [["Estudiante:", ESTUDIANTE], ["Docente:", DOCENTE], ["Ciclo y paralelo:", "IV ciclo, paralelo D"],
             ["Unidad:", "Unidad 2. Procedimientos ordinario y sumario"], ["Fecha:", "Diciembre de 2026"]]
    if extra:
        filas += extra
    t = d.add_table(rows=len(filas), cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (a, b) in enumerate(filas):
        t.cell(i, 0).width = Cm(4.5); t.cell(i, 1).width = Cm(9)
        t.cell(i, 0).paragraphs[0].add_run(a).bold = True
        t.cell(i, 1).paragraphs[0].add_run(b)
    par(d, "", after=80)
    par(d, "Loja, Ecuador", "c", 11, after=0)
    salto(d)


def seccion(d, horizontal):
    s = d.add_section(WD_SECTION.NEW_PAGE)
    if horizontal:
        s.orientation = WD_ORIENT.LANDSCAPE
        s.page_width, s.page_height = Cm(29.7), Cm(21)
        s.left_margin = s.right_margin = Cm(1.5)
        s.top_margin = s.bottom_margin = Cm(1.3)
    else:
        s.orientation = WD_ORIENT.PORTRAIT
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = s.right_margin = Cm(2.5)
        s.top_margin = s.bottom_margin = Cm(2.5)
    return s


def numeracion_paginas(d):
    for s in d.sections[:1]:
        p = s.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r = p.add_run()
        for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
            if tag:
                f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), tag); r._r.append(f)
            else:
                it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; r._r.append(it)
        r.font.size = Pt(9)


def referencias(d, refs, titulo_txt="Referencias"):
    titulo(d, titulo_txt, 1)
    for r in refs:
        p = par(d, r, "l", after=6)
        p.paragraph_format.left_indent = Cm(1.27)
        p.paragraph_format.first_line_indent = Cm(-1.27)
