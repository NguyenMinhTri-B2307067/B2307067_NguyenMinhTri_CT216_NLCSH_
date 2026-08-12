from pathlib import Path
import re

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor


REPORT = Path(
    r"G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\B2307067_NguyenMinhTri_CT216H_NLCS_PC_Components_Ecommerce_Custom_PC_Builder.docx"
)


def set_page_numbering(section, fmt: str, start: int):
    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    pg_num.set(qn("w:start"), str(start))


def configure_unnumbered_heading(style):
    style.font.name = "Times New Roman"
    style._element.get_or_add_rPr().get_or_add_rFonts().set(
        qn("w:eastAsia"), "Times New Roman"
    )
    style.font.size = Pt(14)
    style.font.bold = True
    style.font.color.rgb = RGBColor(0, 0, 0)
    style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    style.paragraph_format.space_before = Pt(12)
    style.paragraph_format.space_after = Pt(12)
    style.paragraph_format.line_spacing = 1.2
    style.paragraph_format.keep_with_next = True
    style.paragraph_format.page_break_before = True
    p_pr = style._element.get_or_add_pPr()
    outline = p_pr.find(qn("w:outlineLvl"))
    if outline is None:
        outline = OxmlElement("w:outlineLvl")
        p_pr.append(outline)
    outline.set(qn("w:val"), "0")


def configure_table_caption(style):
    style.font.name = "Times New Roman"
    style._element.get_or_add_rPr().get_or_add_rFonts().set(
        qn("w:eastAsia"), "Times New Roman"
    )
    style.font.size = Pt(9)
    style.font.italic = True
    style.font.color.rgb = RGBColor(0, 0, 0)
    style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.space_after = Pt(10)
    style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE


def set_style_font(style, size=None, bold=None, italic=None):
    style.font.name = "Times New Roman"
    r_pr = style._element.get_or_add_rPr()
    fonts = r_pr.get_or_add_rFonts()
    for attribute in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn(f"w:{attribute}"), "Times New Roman")
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    style.font.color.rgb = RGBColor(0, 0, 0)


def set_run_font(run, size=None):
    run.font.name = "Times New Roman"
    r_pr = run._element.get_or_add_rPr()
    fonts = r_pr.get_or_add_rFonts()
    for attribute in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn(f"w:{attribute}"), "Times New Roman")
    if size is not None:
        run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0, 0, 0)


document = Document(REPORT)

if len(document.sections) != 3:
    raise RuntimeError(f"Expected three sections, found {len(document.sections)}")

set_page_numbering(document.sections[1], "lowerRoman", 1)
set_page_numbering(document.sections[2], "decimal", 1)

styles = document.styles
if "Unnumbered Heading 1" not in styles:
    unnumbered_heading = styles.add_style(
        "Unnumbered Heading 1", WD_STYLE_TYPE.PARAGRAPH
    )
else:
    unnumbered_heading = styles["Unnumbered Heading 1"]
configure_unnumbered_heading(unnumbered_heading)

if "Table Caption" not in styles:
    table_caption = styles.add_style("Table Caption", WD_STYLE_TYPE.PARAGRAPH)
else:
    table_caption = styles["Table Caption"]
configure_table_caption(table_caption)
configure_table_caption(styles["Caption"])

# Reapply the typography and paragraph rhythm measured from the ThuyQuynh
# reference. The two source cover pages are preserved below as intentional
# direct-formatting exceptions.
for style_name, size, before, after in (
    ("Heading 1", 14, 12, 12),
    ("Heading 2", 13, 6, 6),
    ("Heading 3", 13, 3, 3),
):
    style = styles[style_name]
    set_style_font(style, size, bold=True)
    style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    style.paragraph_format.keep_with_next = True
    style.paragraph_format.first_line_indent = Pt(0)

for style_name in ("List Bullet", "List Number"):
    if style_name in styles:
        set_style_font(styles[style_name], 13)
        styles[style_name].paragraph_format.line_spacing = 1.2
        styles[style_name].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

body_started = False
for paragraph in document.paragraphs:
    style_name = paragraph.style.name if paragraph.style else ""
    text = paragraph.text.strip()

    if text == "ACKNOWLEDGMENTS":
        body_started = True

    if style_name == "Heading 1":
        if text == "REFERENCES":
            paragraph.style = unnumbered_heading
            continue
        cleaned = re.sub(r"^CHAPTER\s+\d+\s*:\s*", "", text, flags=re.I)
        if cleaned != text:
            paragraph.text = cleaned
            paragraph.style = styles["Heading 1"]
    elif style_name in {"Heading 2", "Heading 3", "Heading 4"}:
        cleaned = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", text)
        if cleaned != text:
            paragraph.text = cleaned
            paragraph.style = styles[style_name]
    elif style_name == "Caption" and text.startswith("Table "):
        paragraph.style = table_caption

    if paragraph.style and paragraph.style.name in {"Caption", "Table Caption"}:
        for run in paragraph.runs:
            run.font.color.rgb = RGBColor(0, 0, 0)

    if body_started:
        final_style = paragraph.style.name if paragraph.style else ""
        if final_style not in {"Caption", "Table Caption"}:
            for run in paragraph.runs:
                set_run_font(run)
        is_code_block = bool(paragraph._p.xpath("./w:pPr/w:shd"))
        is_front_title = text in {
            "ACKNOWLEDGMENTS",
            "ABSTRACT",
            "TABLE OF CONTENTS",
            "LIST OF FIGURES",
        }
        is_signature = text.startswith("Student") and "Nguyen Minh Tri" in text
        if is_front_title:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.first_line_indent = Pt(0)
            paragraph.paragraph_format.line_spacing = 1.2
            paragraph.paragraph_format.space_after = Pt(18)
            for run in paragraph.runs:
                set_run_font(run, 16)
                run.font.bold = True
        elif is_signature:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            paragraph.paragraph_format.first_line_indent = Pt(0)
        elif is_code_block:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            paragraph.paragraph_format.first_line_indent = Pt(0)
            paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            paragraph.paragraph_format.space_before = Pt(4)
            paragraph.paragraph_format.space_after = Pt(8)
            for run in paragraph.runs:
                set_run_font(run, 9.5)
        elif final_style == "Normal" and text:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            paragraph.paragraph_format.line_spacing = 1.2
            paragraph.paragraph_format.space_after = Pt(0)
            if not paragraph._p.xpath(".//w:drawing"):
                paragraph.paragraph_format.first_line_indent = Pt(28.35)
        elif final_style in {"List Bullet", "List Number"}:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            paragraph.paragraph_format.line_spacing = 1.2

# Normalize the running header and footer typography in the report sections.
for section in document.sections[1:]:
    for story in (section.header, section.footer):
        for paragraph in story.paragraphs:
            for run in paragraph.runs:
                set_run_font(run)

for style_name in ("Hyperlink", "FollowedHyperlink"):
    if style_name in styles:
        style = styles[style_name]
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.font.underline = False

settings = document.settings.element
for existing in settings.findall(qn("w:updateFields")):
    settings.remove(existing)
update = OxmlElement("w:updateFields")
update.set(qn("w:val"), "true")
settings.append(update)

document.save(REPORT)
print(REPORT)
