from pathlib import Path
from zipfile import ZipFile
from docx import Document
from lxml import etree

path = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\B2307067_NguyenMinhTri_CT216H_NLCS_PC_Components_Ecommerce_Custom_PC_Builder.docx")
doc = Document(path)
text = "\n".join(p.text for p in doc.paragraphs)

colored = []
for p_index, paragraph in enumerate(doc.paragraphs):
    for run in paragraph.runs:
        color = run.font.color.rgb
        if color is not None and str(color).upper() not in {"000000", "AUTO"}:
            colored.append((p_index, str(color), run.text[:60]))

with ZipFile(path) as archive:
    names = set(archive.namelist())
    xml = etree.fromstring(archive.read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    insertions = xml.xpath("//w:ins", namespaces=ns)
    deletions = xml.xpath("//w:del", namespaces=ns)
    comments = [name for name in names if name.startswith("word/comments")]

required = [
    "2.4.1 Overall Use Case Diagram",
    "2.4.2 Visitor Use Case Diagram",
    "2.4.3 Customer Use Case Diagram",
    "2.4.4 Administrator Use Case Diagram",
    "3.3.1 Conceptual Data Model",
    "3.3.2 Logical Data Model",
    "3.3.3 Physical Data Model",
]

print(f"paragraphs={len(doc.paragraphs)}")
print(f"sections={len(doc.sections)}")
print(f"tables={len(doc.tables)}")
print(f"inline_shapes={len(doc.inline_shapes)}")
print(f"colored_runs={len(colored)}")
print(f"tracked_insertions={len(insertions)}")
print(f"tracked_deletions={len(deletions)}")
print(f"comment_parts={len(comments)}")
print(f"old_student_present={'Tran Thi Thuy Quynh' in text or 'B2306680' in text}")
print(f"selected_title_present={'PC Components E-commerce and Custom PC Builder System' in text}")
print(f"old_project_name_present={'ELITE PC' in text or 'Elite PC' in text}")
print(f"required_sections_missing={[item for item in required if item not in text]}")
if colored:
    print(f"colored_examples={colored[:10]}")
