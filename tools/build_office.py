#!/usr/bin/env python3
"""Generate the Word and PowerPoint templates from brand/tokens.json.

    pip install -r tools/requirements.txt
    python tools/build_office.py

The result is made of real styles, theme colours and slide layouts, so it can
be edited in Office, LibreOffice and Google Docs like any other template.
"""
import copy
import json
import re
from datetime import datetime
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Mm, Pt, RGBColor
from pptx import Presentation
from pptx.util import Mm as PMm

ROOT = Path(__file__).resolve().parent.parent
TOKENS = json.loads((ROOT / "brand/tokens.json").read_text(encoding="utf-8"))
C = {n: c["hex"][1:] for n, c in TOKENS["colors"].items()}
SERIES = [h[1:] for h in TOKENS["chart"]["series"]]
HEAD, BODY = TOKENS["fonts"]["office-heading"], TOKENS["fonts"]["office-body"]
LOGO, LOGO_WHITE = ROOT / "brand/logo/unipd-logo.png", ROOT / "brand/logo/unipd-logo-white.png"
SCHEMA = ROOT / "tools/assets/schema.png"
ALT = "Università di Padova"
STAMP = datetime(2026, 12, 31)


def retheme(xml, head, body):
    """Put the UniPD palette and fonts in an Office theme part."""
    slots = {
        "dk1": C["ink"], "lt1": "FFFFFF", "dk2": C["grey-dark"], "lt2": C["grey-tint"],
        **{f"accent{i + 1}": h for i, h in enumerate(SERIES)}, "accent6": C["grey"],
        "hlink": C["red"], "folHlink": C["red-dark"],
    }
    text = xml.decode("utf-8")
    for slot, value in slots.items():
        text = re.sub(rf"<a:{slot}>.*?</a:{slot}>", f'<a:{slot}><a:srgbClr val="{value}"/></a:{slot}>', text, flags=re.S)
    for tag, font in (("majorFont", head), ("minorFont", body)):
        text = re.sub(rf'(<a:{tag}>\s*<a:latin typeface=")[^"]*', rf"\g<1>{font}", text)
    text = re.sub(r'(<a:clrScheme name=")[^"]*', r"\g<1>UniPD", text)
    text = re.sub(r'(<a:fontScheme name=")[^"]*', r"\g<1>UniPD", text)
    return text.encode("utf-8")


# ================================================================= Word ===

def rgb(name):
    return RGBColor.from_string(C.get(name, name))


def set_font(style, name, size=None, color=None, bold=None, italic=None):
    f = style.font
    f.name = name
    fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    for key in list(fonts.attrib):  # theme fonts would win over the names
        if "Theme" in key:
            del fonts.attrib[key]
    for key in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(key), name)
    if size:
        f.size = Pt(size)
    if color:
        f.color.rgb = rgb(color)
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic


def spacing(style, before=0, after=0, line=None, keep=False):
    p = style.paragraph_format
    p.space_before, p.space_after = Pt(before), Pt(after)
    if line:
        p.line_spacing = line
    p.keep_with_next = keep


def border(ppr, **sides):
    old = ppr.find(qn("w:pBdr"))
    if old is not None:
        ppr.remove(old)
    inner = "".join(f'<w:{s} w:val="single" w:sz="{sz}" w:space="{sp}" w:color="{col}"/>' for s, (sz, sp, col) in sides.items())
    ppr.insert_element_before(
        parse_xml(f'<w:pBdr {nsdecls("w")}>{inner}</w:pBdr>'),
        "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind", "w:contextualSpacing", "w:jc", "w:outlineLvl", "w:rPr")


def shade(ppr, fill):
    ppr.insert_element_before(
        parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill}"/>'),
        "w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind", "w:contextualSpacing", "w:jc", "w:outlineLvl", "w:rPr")


def new_document(title):
    doc = Document()
    for rel in doc.part.package.iter_parts():
        if rel.partname.endswith("theme1.xml"):
            rel._blob = retheme(rel.blob, HEAD, BODY)
    p = doc.core_properties
    p.title, p.author, p.comments, p.language = title, "Nome Cognome", "", "it-IT"
    p.created = p.modified = STAMP
    st = doc.styles
    lang = st.element.find(".//" + qn("w:lang"))
    lang.set(qn("w:val"), "it-IT")

    set_font(st["Normal"], BODY, 10.5, "ink")
    spacing(st["Normal"], 0, 7, 1.25)
    for level, (size, color, before, after) in enumerate(
            [(20, "red", 24, 10), (14, "ink", 18, 6), (11.5, "grey-dark", 14, 4)], 1):
        s = st[f"Heading {level}"]
        set_font(s, HEAD, size, color, bold=True)
        spacing(s, before, after, 1.1, keep=True)
    set_font(st["Title"], HEAD, 28, "red", bold=True)
    spacing(st["Title"], 0, 6, 1.1)
    border(st["Title"].element.get_or_add_pPr())
    set_font(st["Subtitle"], HEAD, 13, "grey-dark", bold=False, italic=False)
    spacing(st["Subtitle"], 0, 10, 1.2)
    for tracking in st["Subtitle"].element.rPr.findall(qn("w:spacing")):
        st["Subtitle"].element.rPr.remove(tracking)
    set_font(st["Caption"], HEAD, 8.5, "grey-dark", bold=False)
    spacing(st["Caption"], 6, 6, 1.2)
    st["Caption"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(st["Header"], HEAD, 8, "grey")
    set_font(st["Footer"], HEAD, 8, "grey")
    set_font(st["Quote"], BODY, 10.5, "grey-dark", italic=True)
    for name in ("List Bullet", "List Number"):
        spacing(st[name], 0, 3, 1.25)

    def add(name, base="Normal", kind=WD_STYLE_TYPE.PARAGRAPH):
        s = st.add_style(name, kind)
        s.base_style = st[base]
        s.quick_style = True
        return s

    for name, bar, fill in (("Nota", C["grey"], C["grey-tint"]), ("Attenzione", C["red"], C["red-tint"]),
                            ("Definizione", C["red"], C["grey-tint"])):
        s = add(name)
        ppr = s.element.get_or_add_pPr()
        border(ppr, top=(4, 6, fill), left=(18, 8, bar), bottom=(4, 6, fill), right=(4, 8, fill))
        shade(ppr, fill)
        spacing(s, 10, 12, 1.25)
        s.paragraph_format.left_indent = s.paragraph_format.right_indent = Mm(4)
    s = add("Codice")
    set_font(s, "Consolas", 9)
    ppr = s.element.get_or_add_pPr()
    fill = C["grey-tint"]
    border(ppr, top=(4, 5, fill), left=(4, 8, fill), bottom=(4, 5, fill), right=(4, 8, fill))
    shade(ppr, fill)
    spacing(s, 8, 10, 1.1)
    s.paragraph_format.left_indent = s.paragraph_format.right_indent = Mm(4)
    s.element.get_or_add_rPr().append(OxmlElement("w:noProof"))
    s = add("Titolo non numerato", "Heading 1")  # abstract, contents: not in the TOC
    s.element.get_or_add_pPr().append(parse_xml(f'<w:outlineLvl {nsdecls("w")} w:val="9"/>'))
    for name, size, color in (("Copertina", 10.5, "ink"), ("Copertina piccola", 9, "grey-dark")):
        s = add(name)
        set_font(s, HEAD, size, color)
        spacing(s, 0, 3, 1.2)
    return doc


def number_headings(doc, chapter=None):
    """Attach a multilevel list to Heading 1-3, so Word numbers them."""
    numbering = doc.part.numbering_part.element
    levels = ""
    for i, text in enumerate(["%1", "%1.%2", "%1.%2.%3"]):
        levels += (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="decimal"/>'
                   f'<w:pStyle w:val="Heading{i + 1}"/><w:suff w:val="space"/><w:lvlText w:val="{text}"/>'
                   f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="0" w:firstLine="0"/></w:pPr></w:lvl>')
    abstract = parse_xml(f'<w:abstractNum {nsdecls("w")} w:abstractNumId="90"><w:multiLevelType w:val="multilevel"/>{levels}</w:abstractNum>')
    numbering.insert(0, abstract)
    numbering.append(parse_xml(f'<w:num {nsdecls("w")} w:numId="90"><w:abstractNumId w:val="90"/></w:num>'))
    for i in range(3):
        ppr = doc.styles[f"Heading {i + 1}"].element.get_or_add_pPr()
        num = ppr.get_or_add_numPr()
        num.get_or_add_ilvl().val = i
        num.get_or_add_numId().val = 90
    # unnumbered headings opt out
    ppr = doc.styles["Titolo non numerato"].element.get_or_add_pPr()
    ppr.get_or_add_numPr().get_or_add_numId().val = 0


def field(paragraph, code, shown="1", dirty=False):
    def char(kind):
        r = paragraph.add_run()
        e = OxmlElement("w:fldChar")
        e.set(qn("w:fldCharType"), kind)
        if dirty and kind == "begin":
            e.set(qn("w:dirty"), "true")
        r._r.append(e)
    char("begin")
    r = paragraph.add_run()
    t = OxmlElement("w:instrText")
    t.set(qn("xml:space"), "preserve")
    t.text = f" {code} "
    r._r.append(t)
    char("separate")
    paragraph.add_run(shown)
    char("end")


def folio(section):
    """Page number beside a thin red rule."""
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    border(p._p.get_or_add_pPr(), left=(6, 6, C["red"]))
    p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(0)
    field(p, "PAGE")


def page_numbers(section, fmt=None, start=1):
    e = section._sectPr.find(qn("w:pgNumType"))
    if e is None:
        e = OxmlElement("w:pgNumType")
        section._sectPr.insert_element_before(e, "w:cols", "w:titlePg", "w:docGrid")
    e.set(qn("w:start"), str(start))
    if fmt:
        e.set(qn("w:fmt"), fmt)


def margins(section, x, top, bottom):
    section.page_width, section.page_height = Mm(210), Mm(297)
    section.left_margin = section.right_margin = Mm(x)
    section.top_margin, section.bottom_margin = Mm(top), Mm(bottom)
    section.header_distance = section.footer_distance = Mm(13)


def picture(paragraph, path, alt, **size):
    shape = paragraph.add_run().add_picture(str(path), **size)
    shape._inline.docPr.set("descr", alt)
    return shape


def caption(doc, kind, text):
    p = doc.add_paragraph(style="Caption")
    r = p.add_run(f"{kind} ")
    r.bold, r.font.color.rgb = True, rgb("red")
    before = len(p.runs)
    field(p, f"SEQ {kind} \\* ARABIC")
    for r in p.runs[before:]:
        r.bold, r.font.color.rgb = True, rgb("red")
    p.add_run("  " + text)
    if kind == "Tabella":
        p.paragraph_format.keep_with_next = True


def table(doc, rows, right_from=1):
    t = doc.add_table(len(rows), len(rows[0]))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}><w:top w:val="single" w:sz="8" w:color="{C["red"]}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:color="{C["red"]}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:color="{C["grey-line"]}"/></w:tblBorders>'))
    header = OxmlElement("w:tblHeader")  # repeated on each page, read by screen readers
    t.rows[0]._tr.get_or_add_trPr().append(header)
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            cell = t.cell(i, j)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1
            if j >= right_from:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            r = p.add_run(value)
            if i == 0:
                r.bold, r.font.name, r.font.size = True, HEAD, Pt(9)
                cell._tc.get_or_add_tcPr().append(parse_xml(
                    f'<w:tcBorders {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:color="{C["red"]}"/></w:tcBorders>'))
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    spacer.paragraph_format.line_spacing = Pt(8)


def callout(doc, style, title, text):
    p = doc.add_paragraph(style=style)
    r = p.add_run(title)
    r.bold, r.font.name, r.font.size = True, HEAD, Pt(9)
    r.font.color.rgb = rgb("grey-dark" if style == "Nota" else "red")
    p.add_run().add_break()
    p.add_run(text)


def contents(doc):
    doc.add_paragraph("Indice", style="Titolo non numerato")
    for i in range(1, 4):
        name = f"toc {i}"
        s = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH) if name not in [x.name for x in doc.styles] else doc.styles[name]
        s.base_style = doc.styles["Normal"]
        spacing(s, 6 if i == 1 else 0, 2, 1.15)
        s.font.bold = i == 1
        s.paragraph_format.left_indent = Mm(5 * (i - 1))
    p = doc.add_paragraph()
    field(p, 'TOC \\o "1-3" \\h \\z \\u', "Clic destro qui, poi «Aggiorna campo», per creare l’indice.", dirty=True)


def behind_panel(paragraph, width, height, name="Sfondo"):
    """Full-page red gradient with construction lines, as native shapes behind the text."""
    emu = lambda mm: int(mm * 36000)
    r = max(width, height) * 0.42
    cx, cy = width - r * 0.55, height * 0.62
    line = '<a:ln w="7620"><a:solidFill><a:srgbClr val="FFFFFF"><a:alpha val="20000"/></a:srgbClr></a:solidFill></a:ln>'

    def shape(i, geom, x, y, w, h, fill):
        return (f'<wps:wsp><wps:cNvPr id="{i}" name="{name} {i}"/><wps:cNvSpPr/><wps:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
                f'<a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm><a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>{fill}</wps:spPr><wps:bodyPr/></wps:wsp>')
    grad = (f'<a:gradFill><a:gsLst><a:gs pos="0"><a:srgbClr val="{C["red"]}"/></a:gs><a:gs pos="100000"><a:srgbClr val="{C["red-dark"]}"/></a:gs></a:gsLst>'
            '<a:lin ang="1500000" scaled="0"/></a:gradFill><a:ln><a:noFill/></a:ln>')
    items = [shape(101, "rect", 0, 0, width, height, grad)]
    # circles that stay on the page; Word does not clip shapes to a group
    # verticals start below the logo, whose clear space must stay empty
    top = max(0, cy - r * 0.8)
    items += [shape(110 + n, "line", cx + r * k, top, 0, height - top, line) for n, k in enumerate((-0.42, 0, 0.42))]
    items += [shape(120 + n, "line", 0, cy + r * k, width, 0, line) for n, k in enumerate((-0.8, 0.42))]
    items += [shape(130, "ellipse", cx - r * 0.42, cy - r * 0.42, r * 0.84, r * 0.84, "<a:noFill/>" + line)]
    ns = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
          'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
          'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
          'xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" '
          'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"')
    W, H = emu(width), emu(height)
    paragraph.add_run()._r.append(parse_xml(
        f'<w:drawing {ns}><wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="1" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">'
        '<wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH>'
        '<wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV>'
        f'<wp:extent cx="{W}" cy="{H}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
        f'<wp:docPr id="100" name="{name}" descr=""/><wp:cNvGraphicFramePr/>'
        '<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"><wpg:wgp><wpg:cNvGrpSpPr/>'
        f'<wpg:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{W}" cy="{H}"/><a:chOff x="0" y="0"/><a:chExt cx="{W}" cy="{H}"/></a:xfrm></wpg:grpSpPr>'
        f'{"".join(items)}</wpg:wgp></a:graphicData></a:graphic></wp:anchor></w:drawing>'))


def line_of(doc, text, style="Copertina", color=None, bold=None, size=None, align=None, before=0):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    r.bold = bold
    if color:
        r.font.color.rgb = rgb(color)
    if size:
        r.font.size = Pt(size)
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_before = Pt(before)
    return p


def sample_body(doc, report=False):
    doc.add_heading("Introduzione", 1)
    doc.add_paragraph("Sostituisci questo testo con il tuo. Usa gli stili della scheda Home: Titolo 1, 2 e 3 "
                      "per i titoli, Nota, Attenzione e Definizione per i riquadri, Codice per i listati.")
    doc.add_heading("Obiettivi", 2)
    for t in ("Primo obiettivo", "Secondo obiettivo", "Terzo obiettivo"):
        doc.add_paragraph(t, style="List Bullet")
    callout(doc, "Definizione", "Definizione · Minimi quadrati",
            "Lo stimatore dei minimi quadrati minimizza la somma dei quadrati degli scarti.")
    callout(doc, "Attenzione", "Attenzione", "Non cambiare i colori a mano: modifica lo stile, così il documento resta coerente.")
    doc.add_heading("Risultati", 1)
    caption(doc, "Tabella", "Confronto su dati di esempio.")
    table(doc, [["Metodo", "Accuratezza", "Tempo (s)"], ["Riferimento", "0,71", "12,4"], ["Proposto", "0,88", "9,1"]])
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    picture(p, SCHEMA, "Tre fasi in sequenza: raccolta, analisi, verifica", width=Mm(130))
    caption(doc, "Figura", "Fasi del lavoro.")
    callout(doc, "Nota", "Nota", "Aggiungi un testo alternativo a ogni figura: clic destro, «Modifica testo alternativo».")
    doc.add_heading("Codice", 2)
    p = doc.add_paragraph(style="Codice")
    for i, row in enumerate(["def media(valori):", "    return sum(valori) / len(valori)"]):
        if i:
            p.add_run().add_break()
        p.add_run(row)


def notes():
    doc = new_document("Titolo del documento")
    number_headings(doc)
    cover = doc.sections[0]
    margins(cover, 25, 28, 20)
    p = doc.add_paragraph(style="Copertina")
    behind_panel(p, 210, 297)
    picture(p, LOGO_WHITE, ALT, height=Mm(24))
    t = doc.add_paragraph("Titolo del documento", style="Title")
    t.runs[0].font.color.rgb, t.runs[0].bold = rgb("FFFFFF"), False
    t.paragraph_format.space_before = Pt(110)
    s = doc.add_paragraph("Appunti delle lezioni", style="Subtitle")
    s.runs[0].font.color.rgb = rgb("FFFFFF")
    line_of(doc, "Nome Cognome", color="FFFFFF", size=12, before=20)
    line_of(doc, "Anno accademico 2026/2027", color="FFFFFF")
    line_of(doc, "Nome del corso", color="FFFFFF", bold=True, before=220)
    line_of(doc, "Dipartimento di Matematica «Tullio Levi-Civita»", color="FFFFFF")
    body = doc.add_section()
    margins(body, 27, 28, 26)
    folio(body)
    page_numbers(body)
    contents(doc)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    sample_body(doc)
    doc.save(ROOT / "Notes/Word/notes.docx")


def report():
    doc = new_document("Titolo della relazione")
    number_headings(doc)
    for level, size in ((1, 15), (2, 12.5)):
        doc.styles[f"Heading {level}"].font.size = Pt(size)
    sec = doc.sections[0]
    margins(sec, 24, 20, 24)
    folio(sec)
    p = doc.add_paragraph(style="Copertina piccola")
    p.paragraph_format.tab_stops.add_tab_stop(Mm(162), WD_TAB_ALIGNMENT.RIGHT)
    picture(p, LOGO, ALT, height=Mm(16))
    p.add_run("\t")
    p.add_run("Nome del corso, Dipartimento").bold = False
    border(p._p.get_or_add_pPr(), bottom=(5, 8, C["red"]))
    p.paragraph_format.space_after = Pt(16)
    t = doc.add_paragraph("Titolo della relazione", style="Title")
    t.runs[0].font.size = Pt(22)
    doc.add_paragraph("Relazione di laboratorio", style="Subtitle")
    p = line_of(doc, "Nome Cognome (1234567), Nome Cognome (7654321)\t15 gennaio 2027")
    p.paragraph_format.tab_stops.add_tab_stop(Mm(162), WD_TAB_ALIGNMENT.RIGHT)
    callout(doc, "Nota", "Sommario", "Descrivi in poche righe che cosa hai fatto, come e con quale risultato.")
    sample_body(doc)
    doc.save(ROOT / "Report/Word/report.docx")


def thesis():
    doc = new_document("Titolo della tesi")
    number_headings(doc)
    st = doc.styles["Heading 1"]
    st.font.size = Pt(24)
    st.paragraph_format.page_break_before = True
    spacing(st, 0, 24, 1.1, keep=True)
    centre = WD_ALIGN_PARAGRAPH.CENTER
    margins(doc.sections[0], 28, 28, 24)
    p = doc.add_paragraph(style="Copertina")
    p.alignment = centre
    picture(p, LOGO, ALT, height=Mm(26))
    line_of(doc, "Università degli Studi di Padova", size=13, align=centre, before=26)
    line_of(doc, "Dipartimento di Matematica «Tullio Levi-Civita»", color="grey-dark", align=centre, before=4)
    line_of(doc, "Corso di laurea magistrale in Informatica", color="grey-dark", align=centre)
    t = doc.add_paragraph("Titolo della tesi", style="Title")
    t.alignment, t.paragraph_format.space_before = centre, Pt(110)
    s = doc.add_paragraph("Sottotitolo facoltativo", style="Subtitle")
    s.alignment = centre
    for i, (left, right) in enumerate([("Relatrice/Relatore", "Laureanda/o"), ("Prof. Nome Cognome", "Nome Cognome"), ("", "Matricola 1234567")]):
        p = line_of(doc, f"{left}\t{right}", style="Copertina" if i == 1 else "Copertina piccola", before=170 if i == 0 else 0)
        p.paragraph_format.tab_stops.add_tab_stop(Mm(154), WD_TAB_ALIGNMENT.RIGHT)
    p = line_of(doc, "Anno accademico 2026/2027", align=centre, before=46)
    border(p._p.get_or_add_pPr(), top=(5, 10, C["red"]))

    front = doc.add_section()
    margins(front, 28, 28, 26)
    folio(front)
    page_numbers(front, "lowerRoman")
    for i, (head, text) in enumerate([("Sommario", "Riassumi in una pagina il problema, il metodo, i risultati e le conclusioni."),
                                      ("Ringraziamenti", "Ringrazia qui chi ti ha aiutato.")]):
        h = doc.add_paragraph(head, style="Titolo non numerato")
        if i == 0:
            h.paragraph_format.page_break_before = False
        doc.add_paragraph(text)
    contents(doc)

    main = doc.add_section()
    folio(main)
    page_numbers(main, "decimal")
    main.header.is_linked_to_previous = False
    field(main.header.paragraphs[0], 'STYLEREF "Heading 1"', "Introduzione")
    sample_body(doc)
    # the section break already starts a page
    next(p for p in doc.paragraphs if p.style.name == "Heading 1").paragraph_format.page_break_before = False
    doc.add_paragraph("Bibliografia", style="Titolo non numerato")
    doc.add_paragraph("D. E. Knuth, «Literate Programming», The Computer Journal, vol. 27, n. 2, pp. 97–111, 1984.")
    doc.save(ROOT / "Thesis/Word/thesis.docx")


# =========================================================== PowerPoint ===

P_NS = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"')
E = lambda mm: int(round(mm * 36000))
RED_BG = ('<p:bg><p:bgPr><a:gradFill rotWithShape="1"><a:gsLst><a:gs pos="0"><a:srgbClr val="%s"/></a:gs>'
          '<a:gs pos="100000"><a:srgbClr val="%s"/></a:gs></a:gsLst><a:lin ang="1500000" scaled="0"/></a:gradFill>'
          '<a:effectLst/></p:bgPr></p:bg>' % (C["red"], C["red-dark"]))


class Layout:
    """Collects the shapes of one slide layout."""

    def __init__(self, name, kind=None, red=False):
        self.name, self.kind, self.red, self.items, self.id = name, kind, red, [], 1
        self.pictures = []

    def box(self, x, y, w, h):
        return f'<a:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm>'

    def next(self):
        self.id += 1
        return self.id

    def shape(self, geom, x, y, w, h, fill="<a:noFill/>", line="<a:ln><a:noFill/></a:ln>"):
        i = self.next()
        self.items.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Decorazione {i}"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr>'
            f'{self.box(x, y, w, h)}<a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>{fill}{line}</p:spPr></p:sp>')

    def lines(self, W, H, y0=0):
        """Construction lines, cut at the slide edge by PowerPoint."""
        r = max(W, H) * 0.42
        cx, cy = W - r * 0.55, y0 + H * 0.62
        ln = '<a:ln w="7620"><a:solidFill><a:srgbClr val="FFFFFF"><a:alpha val="20000"/></a:srgbClr></a:solidFill></a:ln>'
        for k in (-0.42, 0, 0.42):
            top = max(y0, cy - r * 0.8)
            self.shape("line", cx + r * k, top, 0, y0 + H - top, line=ln)
        for k in (-0.8, 0.42):
            if y0 <= cy + r * k <= y0 + H:
                self.shape("line", 0, cy + r * k, W, 0, line=ln)
        if not y0 and W > H:
            for k in (1.0, 0.8, 0.42):
                self.shape("ellipse", cx - r * k, cy - r * k, 2 * r * k, 2 * r * k, line=ln)

    def logo(self, x, y, h):
        self.pictures.append((x, y, h))

    def ph(self, kind, idx, x, y, w, h, prompt, size=None, color=None, bold=None, anchor=None, font=None, bullets=None, align=None, fill=None):
        i = self.next()
        inset = f' lIns="{E(12)}" rIns="{E(12)}"' if fill else ""
        attrs = "".join([f' sz="{int(size * 100)}"' if size else "", f' b="{int(bold)}"' if bold is not None else ""])
        paint = f'<a:solidFill><a:schemeClr val="{color}"/></a:solidFill>' if color else ""
        face = f'<a:latin typeface="{font}"/>' if font else ""
        ppr = (f' algn="{align}"' if align else "") + (' marL="0" indent="0"' if bullets is False else "")
        lvl = f'<a:lvl1pPr{ppr}>{"<a:buNone/>" if bullets is False else ""}<a:defRPr{attrs}>{paint}{face}</a:defRPr></a:lvl1pPr>'
        body = f'<a:bodyPr{inset}{f" anchor={chr(34)}{anchor}{chr(34)}" if anchor else ""}><a:normAutofit/></a:bodyPr>'
        text = (f'<a:r><a:rPr lang="it-IT"/><a:t>{prompt}</a:t></a:r>' if kind != "sldNum"
                else '<a:fld id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum"><a:rPr lang="it-IT"/><a:t>‹N›</a:t></a:fld>')
        t = f' type="{kind}"' if kind else ""
        n = f' idx="{idx}"' if idx is not None else ""
        self.items.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{prompt[:24]} {i}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            f'<p:nvPr><p:ph{t}{n}/></p:nvPr></p:nvSpPr><p:spPr>{self.box(x, y, w, h)}{fill or ""}</p:spPr>'
            f'<p:txBody>{body}<a:lstStyle>{lvl}</a:lstStyle><a:p>{text}</a:p></p:txBody></p:sp>')

    def footer(self, H):
        self.shape("line", 18, H - 14.5, 0, 6, line=f'<a:ln w="7620"><a:solidFill><a:srgbClr val="{C["red"]}"/></a:solidFill></a:ln>')
        self.ph("sldNum", 12, 19.5, H - 15, 14, 7, "Numero", 10, anchor="ctr", align="l")
        self.ph("ftr", 11, 36, H - 15, 200, 7, "Titolo breve · Nome Cognome", 10, anchor="ctr", align="l")

    def write(self, layout):
        root = layout._element
        bg = RED_BG if self.red else ""
        c_sld = parse_pptx(
            f'<p:cSld {P_NS} name="{self.name}">{bg}<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            f'<p:grpSpPr/>{"".join(self.items)}</p:spTree></p:cSld>')
        for key in ("type", "preserve"):
            root.attrib.pop(key, None)
        root.set("userDrawn", "1")
        if self.kind:
            root.set("type", self.kind)
        root.replace(root.find("{http://schemas.openxmlformats.org/presentationml/2006/main}cSld"), c_sld)
        for x, y, h in self.pictures:
            image, rid = layout.part.get_or_add_image_part(str(LOGO_WHITE))
            w = h * image.image.size[0] / image.image.size[1]
            i = self.next()
            layout.shapes._spTree.append(parse_pptx(
                f'<p:pic {P_NS}><p:nvPicPr><p:cNvPr id="{i}" name="Logo" descr="{ALT}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>'
                f'<p:nvPr userDrawn="1"/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
                f'<p:spPr>{self.box(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'))


def parse_pptx(xml):
    from pptx.oxml import parse_xml as parse
    return parse(xml)


def new_deck(W, H, layouts, title, body_size, scale=1.0):
    prs = Presentation()
    prs.slide_width, prs.slide_height = PMm(W), PMm(H)
    p = prs.core_properties
    p.title, p.author, p.language, p.comments = title, "Nome Cognome", "it-IT", ""
    p.created = p.modified = STAMP
    master = prs.slide_master
    for rel in master.part.rels.values():
        if rel.reltype.endswith("/theme"):
            rel.target_part._blob = retheme(rel.target_part.blob, HEAD, HEAD)
    while len(prs.slide_layouts) > len(layouts):
        prs.slide_layouts.remove(prs.slide_layouts[-1])

    # master: positions and text styles inherited by every layout
    m = Layout("Master")
    m.ph("title", None, 18, 12, W - 36, 18, "Titolo", anchor="b")
    m.ph("body", 1, 18, 38, W - 36, H - 60, "Testo")
    m.ph("ftr", 3, 36, H - 15, 200, 7, "Titolo breve · Nome Cognome")
    m.ph("sldNum", 4, 19.5, H - 15, 14, 7, "Numero")
    tree = parse_pptx(f'<p:cSld {P_NS}><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/>'
                      f'<p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>{"".join(m.items)}</p:spTree></p:cSld>')
    root = master._element
    pns = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
    root.replace(root.find(pns + "cSld"), tree)
    levels = "".join(
        f'<a:lvl{i}pPr marL="{int((228600 + 285750 * (i - 1)) * scale)}" indent="{-int(228600 * scale)}" algn="l"><a:lnSpc><a:spcPct val="105000"/></a:lnSpc>'
        f'<a:spcBef><a:spcPts val="{int(700 * scale)}"/></a:spcBef><a:buClr><a:schemeClr val="accent1"/></a:buClr><a:buFont typeface="Arial"/><a:buChar char="{ch}"/>'
        f'<a:defRPr sz="{int(size * 100)}"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill><a:latin typeface="+mn-lt"/></a:defRPr></a:lvl{i}pPr>'
        for i, (ch, size) in enumerate([("•", body_size), ("–", body_size * .88), ("·", body_size * .8), ("·", body_size * .8), ("·", body_size * .8)], 1))
    other = root.find(pns + "txStyles").find(pns + "otherStyle")
    styles = parse_pptx(
        f'<p:txStyles {P_NS}><p:titleStyle><a:lvl1pPr algn="l"><a:lnSpc><a:spcPct val="95000"/></a:lnSpc><a:spcBef><a:spcPct val="0"/></a:spcBef><a:buNone/>'
        f'<a:defRPr sz="{int(28 * scale * 100)}" b="1"><a:solidFill><a:schemeClr val="accent1"/></a:solidFill><a:latin typeface="+mj-lt"/></a:defRPr></a:lvl1pPr></p:titleStyle>'
        f'<p:bodyStyle>{levels}</p:bodyStyle></p:txStyles>')
    styles.append(copy.deepcopy(other))
    root.replace(root.find(pns + "txStyles"), styles)
    for spec, layout in zip(layouts, prs.slide_layouts):
        spec.write(layout)
    return prs


def fill(slide, **by_idx):
    for shape in slide.placeholders:
        value = by_idx.get(f"p{shape.placeholder_format.idx}")
        if value is None:
            continue
        lines = value if isinstance(value, list) else [value]
        shape.text_frame.text = lines[0]
        for text in lines[1:]:
            shape.text_frame.add_paragraph().text = text


def add_footer(prs, slide):
    """python-pptx does not copy footer placeholders from the layout."""
    for shape in slide.slide_layout.placeholders:
        if shape.placeholder_format.type in (13, 15):  # SLIDE_NUMBER, FOOTER
            new = copy.deepcopy(shape._element)
            sp_pr = new.find(".//{*}spPr")
            for child in list(sp_pr):
                sp_pr.remove(child)
            style = new.find(".//{*}lstStyle")
            for child in list(style):
                style.remove(child)
            slide.shapes._spTree.append(new)
            new.find(".//{*}cNvPr").set("id", str(max(int(e.get("id")) for e in slide.shapes._spTree.iter("{*}cNvPr")) + 1))


def ppt_table(placeholder, rows):
    t = placeholder.insert_table(len(rows), len(rows[0])).table
    style = t._tbl.tblPr
    style.set("firstRow", "1")
    style.set("bandRow", "0")
    sid = style.find("{*}tableStyleId")
    if sid is not None:
        sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # no style, no grid
    from pptx.enum.text import PP_ALIGN
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            cell = t.cell(i, j)
            cell.text = value
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if j else PP_ALIGN.LEFT
            p.font.bold = i == 0
            tc = cell._tc.get_or_add_tcPr()
            for side, width, color in [("lnT", 12700, C["red"])] * (i == 0) + [("lnB", 9525, C["red"] if i in (0, len(rows) - 1) else C["grey-line"])]:
                tc.append(parse_pptx(f'<a:{side} {P_NS} w="{width}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill></a:{side}>'))
    return t


def slides():
    W, H = 338.667, 190.5
    white = "bg1"

    def red(name, kind=None, logo=True):
        l = Layout(name, kind, red=True)
        l.lines(W, H)
        if logo:
            l.logo(18, 16, 26)
        return l
    title = red("Titolo", "title")
    title.ph("ctrTitle", None, 18, 64, 230, 36, "Titolo della presentazione", 38, white, False, "b")
    title.ph("subTitle", 1, 18, 102, 230, 16, "Sottotitolo", 20, white, bullets=False)
    title.ph("body", 13, 18, 150, 230, 26, "Autore, dipartimento, data", 14, white, anchor="b", bullets=False)
    section = red("Sezione", "secHead", logo=False)
    section.ph("title", None, 18, 70, 240, 40, "Titolo della sezione", 36, white, False, "ctr")
    content = Layout("Titolo e contenuto", "obj")
    content.ph("title", None, 18, 12, W - 36, 18, "Titolo: scrivi la conclusione")
    content.ph(None, 1, 18, 38, W - 36, H - 60, "Testo, tabella, grafico o immagine")
    content.footer(H)
    two = Layout("Due contenuti", "twoObj")
    two.ph("title", None, 18, 12, W - 36, 18, "Titolo: scrivi la conclusione")
    half = (W - 36 - 12) / 2
    two.ph(None, 1, 18, 38, half, H - 60, "Contenuto a sinistra")
    two.ph(None, 2, 30 + half, 38, half, H - 60, "Contenuto a destra")
    two.footer(H)
    image = Layout("Testo e immagine", "picTx")
    image.ph("title", None, 18, 12, 130, 18, "Titolo")
    image.ph("body", 2, 18, 38, 130, H - 60, "Testo", bullets=False)
    image.ph("pic", 1, 165, 0, W - 165, H, "Immagine")
    image.footer(H)
    only = Layout("Solo titolo", "titleOnly")
    only.ph("title", None, 18, 12, W - 36, 18, "Titolo")
    only.footer(H)
    focus = red("Messaggio", logo=False)
    focus.ph("title", None, 18, 50, 250, 90, "Una frase da ricordare", 34, white, False, "ctr")
    closing = red("Chiusura")
    closing.ph("title", None, 18, 70, 230, 36, "Grazie per l’attenzione", 36, white, False, "ctr")
    closing.ph("body", 13, 18, 150, 230, 26, "Contatti", 14, white, anchor="b", bullets=False)

    prs = new_deck(W, H, [title, section, content, two, image, only, focus, closing], "Titolo della presentazione", 20)
    L = {l.name: l for l in prs.slide_layouts}

    def add(name, footer=True, **text):
        s = prs.slides.add_slide(L[name])
        fill(s, **text)
        if footer:
            add_footer(prs, s)
        return s
    add("Titolo", False, p0="Titolo della presentazione", p1="Sottotitolo facoltativo",
        p13=["Nome Cognome", "Dipartimento di Matematica «Tullio Levi-Civita»", "15 gennaio 2027"])
    add("Sezione", False, p0="Contesto")
    add("Titolo e contenuto", p0="Una slide, un’idea",
        p1=["Il titolo dice la conclusione, non l’argomento", "Tre punti al massimo", "Ogni immagine ha un testo alternativo"])
    add("Due contenuti", p0="Due colonne", p1=["Prima", "Quattro rossi diversi", "Sigillo del 2006"],
        p2=["Dopo", "Un solo rosso, #B20E10", "Logo del 2026"])
    for shape in list(prs.slides[-1].placeholders)[1:3]:  # column headings
        first = shape.text_frame.paragraphs[0]
        first.font.bold = True
        first._p.get_or_add_pPr().set("marL", "0")
        first._p.pPr.set("indent", "0")
        first._p.pPr.insert(0, parse_pptx(f"<a:buNone {P_NS}/>"))
    s = add("Titolo e contenuto", p0="Tabelle")
    holder = next(x for x in s.placeholders if x.placeholder_format.idx == 1)
    left, top, width = holder.left, holder.top, holder.width
    holder._element.getparent().remove(holder._element)
    frame = s.shapes.add_table(3, 3, left, top, int(width * .7), PMm(36))
    frame.name = "Confronto tra metodi"

    class Existing:
        insert_table = staticmethod(lambda *_: frame)
    ppt_table(Existing, [["Metodo", "Accuratezza", "Tempo (s)"], ["Riferimento", "0,71", "12,4"], ["Proposto", "0,88", "9,1"]])
    add("Messaggio", False, p0="La frase che il pubblico deve ricordare.")
    add("Chiusura", False, p0="Grazie per l’attenzione", p13=["Nome Cognome", "nome.cognome@studenti.unipd.it"])
    prs.save(ROOT / "Slides/PowerPoint/slides.pptx")


def poster():
    W, H, m = 841, 1189, 42
    col = (W - 3 * m) / 2
    p = Layout("Poster A0")
    grad = (f'<a:gradFill><a:gsLst><a:gs pos="0"><a:srgbClr val="{C["red"]}"/></a:gs><a:gs pos="100000"><a:srgbClr val="{C["red-dark"]}"/></a:gs></a:gsLst>'
            '<a:lin ang="1500000" scaled="0"/></a:gradFill>')
    p.shape("rect", 0, 0, W, 250, grad)
    p.lines(W, 250)
    p.logo(m, 32, 62)
    p.ph("title", None, m, 108, W - 2 * m, 72, "Un titolo che dice il risultato", 108, "bg1", True, "b")
    p.ph("body", 10, m, 184, W - 2 * m, 48, "Autori e affiliazione", 40, "bg1", bullets=False)
    red_fill = f'<a:solidFill><a:srgbClr val="{C["red"]}"/></a:solidFill>'
    p.ph("body", 11, m, 280, col, 110, "La frase da ricordare", 54, "bg1", True, "ctr", bullets=False, fill=red_fill)
    blocks = [(12, m, 410, 270), (14, m, 700, 430), (16, 2 * m + col, 280, 400), (18, 2 * m + col, 700, 270), (20, 2 * m + col, 990, 140)]
    for idx, x, y, h in blocks:
        p.ph("body", idx, x, y, col, 26, "Titolo del blocco", 58, "accent1", True, "b", bullets=False)
        p.shape("line", x, y + 28, col, 0, line=f'<a:ln w="25400"><a:solidFill><a:srgbClr val="{C["red"]}"/></a:solidFill></a:ln>')
        p.ph(None, idx + 1, x, y + 34, col, h - 34, "Testo, tabella o figura")
    p.shape("rect", 0, H - 36, W, 36, f'<a:solidFill><a:srgbClr val="{C["grey-tint"]}"/></a:solidFill>')
    p.ph("body", 30, m, H - 32, W - 2 * m, 28, "Contatti ed evento", 30, "tx2", anchor="ctr", bullets=False)
    prs = new_deck(W, H, [p], "Un titolo che dice il risultato", 42, scale=2.4)
    s = prs.slides.add_slide(prs.slide_layouts[0])
    fill(s, p0="Un titolo che dice il risultato",
         p10=["Nome Cognome, Nome Cognome", "Dipartimento di Ingegneria dell’informazione"],
         p11="Scrivi qui, in una frase, ciò che chi passa deve ricordare.",
         p12="Problema", p13=["Che cosa non si sapeva, e perché conta", "Tre o quattro righe bastano"],
         p14="Metodo", p15=["Primo passaggio", "Secondo passaggio", "Terzo passaggio"],
         p16="Risultati", p17=["Sostituisci questo riquadro con un grafico o una tabella"],
         p18="Conclusioni", p19=["Primo risultato", "Secondo risultato", "Limite principale e prossimo passo"],
         p20="Riferimenti", p21="N. Cognome, «Titolo dell’articolo», Rivista, 2026.",
         p30="nome.cognome@unipd.it · Nome del convegno, Padova 2027")
    prs.save(ROOT / "Poster/PowerPoint/poster-a0.pptx")


if __name__ == "__main__":
    for build in (notes, report, thesis, slides, poster):
        build()
        print("built", build.__name__)
