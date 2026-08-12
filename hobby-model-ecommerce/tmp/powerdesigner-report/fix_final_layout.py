from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from copy import deepcopy

from lxml import etree


DOCX = Path(
    r"G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\bao-cao-nien-luan-elite-pc-english-powerdesigner-final.docx"
)
TEMP = DOCX.with_suffix(".layout-fix.docx")

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = f"{{{W_NS}}}"
NS = {"w": W_NS}


def paragraph_text(paragraph):
    return "".join(
        node.text or "" for node in paragraph.xpath(".//w:t", namespaces=NS)
    ).strip()


with ZipFile(DOCX, "r") as source:
    members = {name: source.read(name) for name in source.namelist()}

# The second cover is its own section. Its footer is footer4.xml and must be
# blank so the cover remains identical to the supplied university template.
footer_name = "word/footer4.xml"
footer = etree.fromstring(members[footer_name])
for child in list(footer):
    footer.remove(child)
empty_footer_paragraph = etree.SubElement(footer, W + "p")
etree.SubElement(empty_footer_paragraph, W + "pPr")
members[footer_name] = etree.tostring(
    footer, xml_declaration=True, encoding="UTF-8", standalone="yes"
)

document = etree.fromstring(members["word/document.xml"])
body = document.find(W + "body")

# Duplicate the visual definition of Heading 1 for the two cover headings, but
# make the duplicate body text so Word does not treat the cover as report
# content. This preserves the supplied cover typography exactly.
styles = etree.fromstring(members["word/styles.xml"])
source_heading = styles.find("./w:style[@w:styleId='Heading1']", namespaces=NS)
cover_style_id = "CoverHeadingNoToc"
cover_style = styles.find(f"./w:style[@w:styleId='{cover_style_id}']", namespaces=NS)
if cover_style is None and source_heading is not None:
    cover_style = deepcopy(source_heading)
    cover_style.set(W + "styleId", cover_style_id)
    name = cover_style.find(W + "name")
    if name is not None:
        name.set(W + "val", "Cover Heading No TOC")
    p_pr = cover_style.find(W + "pPr")
    if p_pr is None:
        p_pr = etree.SubElement(cover_style, W + "pPr")
    outline = p_pr.find(W + "outlineLvl")
    if outline is None:
        outline = etree.SubElement(p_pr, W + "outlineLvl")
    outline.set(W + "val", "9")
    styles.append(cover_style)

# Force every style-level text colour to black. Hyperlinks are formatted as
# ordinary report text so tables of contents and references do not turn blue.
for color in styles.xpath(".//w:color", namespaces=NS):
    color.set(W + "val", "000000")
    for attribute in list(color.attrib):
        if attribute != W + "val":
            del color.attrib[attribute]
for style_id in ("Hyperlink", "FollowedHyperlink"):
    hyperlink_style = styles.find(
        f"./w:style[@w:styleId='{style_id}']", namespaces=NS
    )
    if hyperlink_style is not None:
        r_pr = hyperlink_style.find(W + "rPr")
        if r_pr is None:
            r_pr = etree.SubElement(hyperlink_style, W + "rPr")
        color = r_pr.find(W + "color")
        if color is None:
            color = etree.SubElement(r_pr, W + "color")
        color.set(W + "val", "000000")
        underline = r_pr.find(W + "u")
        if underline is None:
            underline = etree.SubElement(r_pr, W + "u")
        underline.set(W + "val", "none")
members["word/styles.xml"] = etree.tostring(
    styles, xml_declaration=True, encoding="UTF-8", standalone="yes"
)

# Keep the cover's appearance but exclude its paragraphs from the generated
# table of contents by assigning a body-text outline level directly.
section_breaks_seen = 0
for paragraph in body.xpath(".//w:p", namespaces=NS):
    p_pr = paragraph.find(W + "pPr")
    if p_pr is None:
        p_pr = etree.Element(W + "pPr")
        paragraph.insert(0, p_pr)

    if section_breaks_seen < 2:
        outline = p_pr.find(W + "outlineLvl")
        if outline is None:
            outline = etree.SubElement(p_pr, W + "outlineLvl")
        outline.set(W + "val", "9")
        if paragraph_text(paragraph) == "BỘ GIÁO DỤC VÀ ĐÀO TẠO":
            style = p_pr.find(W + "pStyle")
            if style is None:
                style = etree.SubElement(p_pr, W + "pStyle")
            style.set(W + "val", cover_style_id)

    if p_pr.find(W + "sectPr") is not None:
        section_breaks_seen += 1

# Remove the two stale cover entries from the cached TOC result. If Word later
# refreshes the field, the outline-level change above prevents them returning.
for paragraph in list(body.xpath(".//w:p", namespaces=NS)):
    text = paragraph_text(paragraph)
    style = paragraph.find("./w:pPr/w:pStyle", namespaces=NS)
    style_name = style.get(W + "val", "") if style is not None else ""
    if text.startswith("BỘ GIÁO DỤC VÀ ĐÀO TẠO") and style_name.lower().startswith("toc"):
        parent = paragraph.getparent()
        parent.remove(paragraph)

# Some generated hyperlinks carry direct blue and underline formatting in the
# document rather than inheriting it from the Hyperlink style.
for color in document.xpath(".//w:color", namespaces=NS):
    color.set(W + "val", "000000")
    for attribute in list(color.attrib):
        if attribute != W + "val":
            del color.attrib[attribute]
for hyperlink in document.xpath(".//w:hyperlink", namespaces=NS):
    for underline in hyperlink.xpath(".//w:u", namespaces=NS):
        underline.set(W + "val", "none")

# A final table requires one closing paragraph in WordprocessingML. Make that
# paragraph one point high so it stays on the glossary page instead of creating
# a separate blank page.
children = list(body)
body_sect_pr = children[-1] if children and children[-1].tag == W + "sectPr" else None
closing_paragraphs = []
for child in reversed(children[:-1] if body_sect_pr is not None else children):
    if child.tag == W + "p" and not paragraph_text(child):
        closing_paragraphs.append(child)
        continue
    break

for extra in closing_paragraphs[1:]:
    body.remove(extra)

if closing_paragraphs:
    paragraph = closing_paragraphs[0]
    p_pr = paragraph.find(W + "pPr")
    if p_pr is None:
        p_pr = etree.Element(W + "pPr")
        paragraph.insert(0, p_pr)
    spacing = p_pr.find(W + "spacing")
    if spacing is None:
        spacing = etree.SubElement(p_pr, W + "spacing")
    spacing.set(W + "before", "0")
    spacing.set(W + "after", "0")
    spacing.set(W + "line", "20")
    spacing.set(W + "lineRule", "exact")
    mark = p_pr.find(W + "rPr")
    if mark is None:
        mark = etree.SubElement(p_pr, W + "rPr")
    size = mark.find(W + "sz")
    if size is None:
        size = etree.SubElement(mark, W + "sz")
    size.set(W + "val", "2")
    size_cs = mark.find(W + "szCs")
    if size_cs is None:
        size_cs = etree.SubElement(mark, W + "szCs")
    size_cs.set(W + "val", "2")

members["word/document.xml"] = etree.tostring(
    document, xml_declaration=True, encoding="UTF-8", standalone="yes"
)

with ZipFile(TEMP, "w", ZIP_DEFLATED) as target:
    for name, data in members.items():
        target.writestr(name, data)

TEMP.replace(DOCX)
print(DOCX)
