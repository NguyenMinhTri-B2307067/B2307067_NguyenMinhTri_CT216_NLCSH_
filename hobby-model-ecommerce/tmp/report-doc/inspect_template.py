from pathlib import Path
from docx import Document

DOCX = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\report-doc\template.docx")
doc = Document(DOCX)

print(f"paragraphs={len(doc.paragraphs)} tables={len(doc.tables)} sections={len(doc.sections)}")
for i, p in enumerate(doc.paragraphs):
    text = " ".join(p.text.split())
    if text:
        print(f"P{i:03d} [{p.style.name}] {text}")

for ti, table in enumerate(doc.tables):
    print(f"TABLE {ti} rows={len(table.rows)} cols={len(table.columns)}")
    for ri, row in enumerate(table.rows):
        cells = [" ".join(c.text.split()) for c in row.cells]
        print(f"  R{ri}: {' | '.join(cells)}")

for si, section in enumerate(doc.sections, start=1):
    print(f"SECTION {si}")
    for label, container in (
        ("header", section.header),
        ("first_header", section.first_page_header),
        ("footer", section.footer),
        ("first_footer", section.first_page_footer),
    ):
        vals = [" ".join(p.text.split()) for p in container.paragraphs if p.text.strip()]
        print(f"  {label}: {vals}")

print("STYLES")
for style in doc.styles:
    if style.type == 1:
        font = style.font
        size = font.size.pt if font.size else None
        print(f"  {style.name}: font={font.name} size={size} bold={font.bold} italic={font.italic}")
