from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from docx import Document
from docx.oxml.ns import qn

path = Path(__file__).resolve().parents[2] / 'output' / 'docs' / 'bao-cao-nien-luan-elite-pc-den-trang.docx'
doc = Document(path)

print('sections', len(doc.sections), 'paragraphs', len(doc.paragraphs), 'tables', len(doc.tables), 'images', len(doc.inline_shapes))
print('page_borders_python', sum(s._sectPr.find(qn('w:pgBorders')) is not None for s in doc.sections))
print('normal_style_alignment', doc.styles['Normal'].paragraph_format.alignment)
print('justified_normal_body', sum(
    1 for i,p in enumerate(doc.paragraphs)
    if i >= 34 and p.style and p.style.name == 'Normal' and p.text.strip() and p.alignment == 3
))

ns = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
color_values = set()
table_fills = set()
pg_borders = 0
with ZipFile(path) as z:
    for name in z.namelist():
        if not (name.startswith('word/') and name.endswith('.xml')):
            continue
        try:
            root = etree.fromstring(z.read(name))
        except etree.XMLSyntaxError:
            continue
        for el in root.xpath('.//w:color', namespaces=ns):
            color_values.add(el.get(qn('w:val')))
        for el in root.xpath('.//w:tbl//w:tcPr/w:shd', namespaces=ns):
            table_fills.add(el.get(qn('w:fill')))
        pg_borders += len(root.xpath('.//w:sectPr/w:pgBorders', namespaces=ns))

print('color_values', sorted(str(x) for x in color_values))
print('table_fills', sorted(str(x) for x in table_fills))
print('page_borders_xml', pg_borders)
