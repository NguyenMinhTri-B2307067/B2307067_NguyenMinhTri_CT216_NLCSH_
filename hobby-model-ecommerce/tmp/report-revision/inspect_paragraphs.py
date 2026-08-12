from docx import Document
from pathlib import Path

doc = Document(Path(__file__).with_name('source.docx'))
for i, p in enumerate(doc.paragraphs):
    if i < 55 or i in range(145, 180):
        print(i, repr(p.style.name), p.alignment, repr(p.text[:120]))
