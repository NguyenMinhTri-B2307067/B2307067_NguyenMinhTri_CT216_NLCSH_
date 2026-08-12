from pathlib import Path
from zipfile import ZipFile
from PIL import Image
from docx import Document
from docx.oxml.ns import qn

src = Path(__file__).with_name('source.docx')
doc = Document(src)

print('sections', len(doc.sections), 'paragraphs', len(doc.paragraphs), 'tables', len(doc.tables), 'inline_shapes', len(doc.inline_shapes))

for si, section in enumerate(doc.sections, 1):
    sectPr = section._sectPr
    print('SECTION', si, 'pgBorders', sectPr.find(qn('w:pgBorders')) is not None,
          'header_shapes', len(section.header.paragraphs), 'footer_paras', len(section.footer.paragraphs))

print('\nIMAGE PARAGRAPHS / NEARBY CAPTIONS')
for i, p in enumerate(doc.paragraphs):
    drawings = p._p.xpath('.//w:drawing')
    picts = p._p.xpath('.//w:pict')
    if drawings or picts:
        rels = []
        for blip in p._p.xpath('.//a:blip'):
            rid = blip.get(qn('r:embed'))
            if rid and rid in doc.part.rels:
                rels.append(Path(doc.part.rels[rid].target_ref).name)
        before = doc.paragraphs[i-1].text.strip() if i else ''
        after = doc.paragraphs[i+1].text.strip() if i+1 < len(doc.paragraphs) else ''
        print(f'P{i}: drawings={len(drawings)} picts={len(picts)} media={rels} before={before[:100]!r} after={after[:140]!r}')

print('\nCAPTIONS')
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t.lower().startswith(('hình ', 'biểu đồ ', 'sơ đồ ')):
        print(i, p.style.name, repr(t))

print('\nTABLE SHADING SUMMARY')
for ti, table in enumerate(doc.tables, 1):
    fills = {}
    for row in table.rows:
        for cell in row.cells:
            shd = cell._tc.tcPr.find(qn('w:shd'))
            fill = shd.get(qn('w:fill')) if shd is not None else None
            fills[fill] = fills.get(fill, 0) + 1
    print(ti, table.style.name if table.style else None, len(table.rows), len(table.columns), fills)

with ZipFile(src) as z:
    media = sorted(n for n in z.namelist() if n.startswith('word/media/'))
    print('\nMEDIA')
    for name in media:
        data = z.read(name)
        out = src.parent / 'media' / Path(name).name
        out.parent.mkdir(exist_ok=True)
        out.write_bytes(data)
        try:
            with Image.open(out) as im:
                print(Path(name).name, im.size, im.mode, len(data))
        except Exception as e:
            print(Path(name).name, 'non-raster', len(data), type(e).__name__)
