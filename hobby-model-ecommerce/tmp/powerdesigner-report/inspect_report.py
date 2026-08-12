from pathlib import Path
from docx import Document
from docx.oxml.ns import qn

path = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\bao-cao-nien-luan-elite-pc-den-trang.docx")
doc = Document(path)

for index, paragraph in enumerate(doc.paragraphs):
    drawings = paragraph._p.xpath('.//w:drawing')
    targets = []
    for drawing in drawings:
        for blip in drawing.xpath('.//a:blip'):
            rid = blip.get(qn('r:embed'))
            if rid and rid in doc.part.rels:
                targets.append(str(doc.part.rels[rid].target_ref))
    text = paragraph.text.strip().replace('\n', ' ')
    if text or targets:
        print(f"{index:04d}\t{paragraph.style.name}\t{text}\t{','.join(targets)}")

print(f"TABLES={len(doc.tables)}")
for ti, table in enumerate(doc.tables):
    print(f"TABLE {ti} rows={len(table.rows)} cols={len(table.columns)}")
    for ri, row in enumerate(table.rows[:4]):
        print("  ", ri, " | ".join(cell.text.replace('\n', ' / ')[:180] for cell in row.cells))
