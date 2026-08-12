from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile
from lxml import etree

path = Path(__file__).resolve().parents[2] / 'output' / 'docs' / 'bao-cao-nien-luan-elite-pc-den-trang.docx'
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
q = lambda name: f"{{{ns['w']}}}{name}"

temp = path.with_suffix('.sanitized.docx')
with ZipFile(path, 'r') as zin, ZipFile(temp, 'w', ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename.startswith('word/') and item.filename.endswith('.xml'):
            try:
                root = etree.fromstring(data)
            except etree.XMLSyntaxError:
                zout.writestr(item, data)
                continue
            for color in root.xpath('.//w:color', namespaces=ns):
                color.set(q('val'), '000000')
                for attr in ('themeColor', 'themeTint', 'themeShade'):
                    color.attrib.pop(q(attr), None)
            for shd in root.xpath('.//w:tbl//w:tcPr/w:shd', namespaces=ns):
                shd.set(q('val'), 'clear')
                shd.set(q('color'), 'auto')
                shd.set(q('fill'), 'FFFFFF')
            for border in root.xpath('.//w:tblBorders/*', namespaces=ns):
                border.set(q('color'), '000000')
            for pg_borders in root.xpath('.//w:sectPr/w:pgBorders', namespaces=ns):
                pg_borders.getparent().remove(pg_borders)
            data = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone='yes')
        zout.writestr(item, data)
temp.replace(path)
print(path)
