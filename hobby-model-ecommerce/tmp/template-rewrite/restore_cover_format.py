from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn


REFERENCE = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\reference-template.docx")
REPORT = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\B2307067_NguyenMinhTri_CT216H_NLCS_PC_Components_Ecommerce_Custom_PC_Builder.docx")


def replace_properties(parent, tag, source_properties):
    existing = parent.find(tag)
    if existing is not None:
        parent.remove(existing)
    if source_properties is not None:
        parent.insert(0, deepcopy(source_properties))


reference = Document(REFERENCE)
report = Document(REPORT)

# Keep the reference Normal style unchanged. Body paragraphs carry explicit
# Times New Roman and paragraph settings; preserving the source Normal style
# prevents empty cover spacer paragraphs from inheriting body line spacing.
source_normal = reference.styles["Normal"]._element
target_normal = report.styles["Normal"]._element
styles_root = target_normal.getparent()
normal_index = styles_root.index(target_normal)
styles_root.remove(target_normal)
styles_root.insert(normal_index, deepcopy(source_normal))

for index in range(67):
    source = reference.paragraphs[index]
    target = report.paragraphs[index]
    replace_properties(target._p, qn("w:pPr"), source._p.pPr)

    source_runs = source.runs
    for run_index, target_run in enumerate(target.runs):
        source_run = source_runs[min(run_index, len(source_runs) - 1)] if source_runs else None
        replace_properties(
            target_run._r,
            qn("w:rPr"),
            source_run._r.rPr if source_run is not None else None,
        )

    if target.text.strip() == "PC COMPONENTS E-COMMERCE AND CUSTOM PC BUILDER SYSTEM":
        for run in target.runs:
            run.font.size = None
            r_pr = run._element.get_or_add_rPr()
            size = r_pr.find(qn("w:sz"))
            if size is None:
                from docx.oxml import OxmlElement
                size = OxmlElement("w:sz")
                r_pr.append(size)
            size.set(qn("w:val"), "30")
            size_cs = r_pr.find(qn("w:szCs"))
            if size_cs is None:
                from docx.oxml import OxmlElement
                size_cs = OxmlElement("w:szCs")
                r_pr.append(size_cs)
            size_cs.set(qn("w:val"), "30")

report.save(REPORT)
print(REPORT)
