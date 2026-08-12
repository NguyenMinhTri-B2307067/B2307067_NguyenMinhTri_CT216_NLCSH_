from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import RGBColor
from lxml import etree


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source.docx"
INTERMEDIATE = ROOT / "formatted-intermediate.docx"
OUTPUT = ROOT.parents[1] / "output" / "docs" / "bao-cao-nien-luan-elite-pc-den-trang.docx"
DIAGRAM_PNG = ROOT / "diagram_png"

OUTPUT.parent.mkdir(parents=True, exist_ok=True)


def set_run_black(run):
    run.font.color.rgb = RGBColor(0, 0, 0)
    rpr = run._r.get_or_add_rPr()
    color = rpr.find(qn("w:color"))
    if color is None:
        color = OxmlElement("w:color")
        rpr.append(color)
    color.set(qn("w:val"), "000000")
    for attr in ("themeColor", "themeTint", "themeShade"):
        color.attrib.pop(qn(f"w:{attr}"), None)


def paragraphs_in_container(container):
    for paragraph in container.paragraphs:
        yield paragraph
    for table in container.tables:
        for row in table.rows:
            for cell in row.cells:
                yield from paragraphs_in_container(cell)


doc = Document(SOURCE)

# Remove the page frame from every section.
for section in doc.sections:
    sect_pr = section._sectPr
    pg_borders = sect_pr.find(qn("w:pgBorders"))
    if pg_borders is not None:
        sect_pr.remove(pg_borders)

# Make every style inherit black text, including headings, captions and links.
for style in doc.styles:
    if getattr(style, "font", None) is not None:
        style.font.color.rgb = RGBColor(0, 0, 0)

# Main document: justify narrative text, center figures/captions and preserve covers/headings.
for index, paragraph in enumerate(doc.paragraphs):
    style_name = paragraph.style.name if paragraph.style else ""
    has_drawing = bool(paragraph._p.xpath(".//w:drawing | .//w:pict"))
    for run in paragraph.runs:
        set_run_black(run)

    if has_drawing:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif style_name == "Caption":
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif index >= 34 and style_name == "Normal" and paragraph.text.strip():
        # Existing explicit center/right alignment is meaningful (signature or title block).
        if paragraph.alignment not in (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT):
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

# Headers, footers and tables: black text; no colored fills; tables centered on the page.
containers = []
for section in doc.sections:
    containers.extend([section.header, section.footer])

for container in containers:
    for paragraph in paragraphs_in_container(container):
        for run in paragraph.runs:
            set_run_black(run)

for table in doc.tables:
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for row in table.rows:
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            tc_pr = cell._tc.get_or_add_tcPr()
            shd = tc_pr.find(qn("w:shd"))
            if shd is None:
                shd = OxmlElement("w:shd")
                tc_pr.append(shd)
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), "FFFFFF")
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    set_run_black(run)

doc.save(INTERMEDIATE)

# Deterministic OOXML pass: catches hyperlink/text-box runs that python-docx does not expose.
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}

diagram_map = {
    "word/media/image1.png": DIAGRAM_PNG / "image1.png",
    "word/media/image2.png": DIAGRAM_PNG / "image2.png",
    "word/media/image3.png": DIAGRAM_PNG / "image3.png",
    "word/media/image4.png": DIAGRAM_PNG / "image4.png",
    "word/media/image5.png": DIAGRAM_PNG / "image5.png",
    "word/media/image6.png": DIAGRAM_PNG / "image6.png",
    "word/media/image13.png": DIAGRAM_PNG / "image13.png",
    "word/media/image14.png": DIAGRAM_PNG / "image14.png",
}

with ZipFile(INTERMEDIATE, "r") as zin, ZipFile(OUTPUT, "w", ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        name = item.filename
        if name in diagram_map:
            data = diagram_map[name].read_bytes()
        else:
            data = zin.read(name)
        if name.startswith("word/") and name.endswith(".xml"):
            try:
                root = etree.fromstring(data)
            except etree.XMLSyntaxError:
                zout.writestr(item, data)
                continue

            for color in root.xpath(".//w:color", namespaces=NS):
                color.set(qn("w:val"), "000000")
                for attr in ("themeColor", "themeTint", "themeShade"):
                    color.attrib.pop(qn(f"w:{attr}"), None)

            for shd in root.xpath(".//w:tbl//w:tcPr/w:shd", namespaces=NS):
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), "FFFFFF")

            for border in root.xpath(".//w:tblBorders/*", namespaces=NS):
                border.set(qn("w:color"), "000000")
                for attr in ("themeColor", "themeTint", "themeShade"):
                    border.attrib.pop(qn(f"w:{attr}"), None)

            for highlight in root.xpath(".//w:highlight", namespaces=NS):
                parent = highlight.getparent()
                if parent is not None:
                    parent.remove(highlight)

            for pg_borders in root.xpath(".//w:sectPr/w:pgBorders", namespaces=NS):
                parent = pg_borders.getparent()
                if parent is not None:
                    parent.remove(pg_borders)

            data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")
        zout.writestr(item, data)

print(OUTPUT)
