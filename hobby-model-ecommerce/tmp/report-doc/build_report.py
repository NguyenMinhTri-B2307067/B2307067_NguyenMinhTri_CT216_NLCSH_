from __future__ import annotations

from pathlib import Path
from typing import Iterable, Sequence

from PIL import Image, ImageDraw, ImageFont
import textwrap
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


ROOT = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce")
TEMPLATE = ROOT / "tmp" / "report-doc" / "template.docx"
TMP = ROOT / "tmp" / "report-doc"
OUT = ROOT / "output" / "docs" / "bao-cao-nien-luan-elite-pc.docx"
FIG = TMP / "figures"
FIG.mkdir(parents=True, exist_ok=True)
OUT.parent.mkdir(parents=True, exist_ok=True)

BLUE = "2F88B8"
LIGHT_BLUE = "EAF6FC"
NAVY = "15354A"
GRAY = "F2F5F7"
MID_GRAY = "D9E1E6"
GREEN = "2F855A"
ORANGE = "B7791F"
RED = "B83232"


def clear_document(doc: Document) -> None:
    body = doc._element.body
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=90, start=100, bottom=90, end=100) -> None:
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_keep_with_next(paragraph, value=True) -> None:
    paragraph.paragraph_format.keep_with_next = value


def add_field(run, instruction: str) -> None:
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "Cập nhật trường trong Microsoft Word"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for node in (begin, instr, separate, text, end):
        run._r.append(node)


def set_page_numbering(section, fmt: str, start: int = 1) -> None:
    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    pg_num.set(qn("w:start"), str(start))


def add_footer_page_number(section) -> None:
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.style = "Footer"
    add_field(p.add_run(), "PAGE")


def add_running_header(section, text: str) -> None:
    section.header.is_linked_to_previous = False
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.italic = True
    r.font.color.rgb = RGBColor.from_string("666666")
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "4")
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), MID_GRAY)
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_page_border(section) -> None:
    sect_pr = section._sectPr
    borders = OxmlElement("w:pgBorders")
    borders.set(qn("w:offsetFrom"), "page")
    for edge in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "18")
        e.set(qn("w:space"), "24")
        e.set(qn("w:color"), "000000")
        borders.append(e)
    sect_pr.append(borders)


def configure_styles(doc: Document) -> None:
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(13)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    normal.paragraph_format.line_spacing = 1.2
    normal.paragraph_format.space_after = Pt(5)

    for name, size, color, before, after in (
        ("Heading 1", 15, NAVY, 12, 8),
        ("Heading 2", 13.5, NAVY, 10, 5),
        ("Heading 3", 13, "000000", 8, 3),
    ):
        style = styles[name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.line_spacing = 1.0

    styles["Heading 1"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    styles["Heading 1"].font.all_caps = True

    caption = styles["Caption"]
    caption.font.name = "Times New Roman"
    caption._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    caption.font.size = Pt(11)
    caption.font.italic = True
    caption.font.color.rgb = RGBColor.from_string("333333")
    caption.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.paragraph_format.space_before = Pt(3)
    caption.paragraph_format.space_after = Pt(8)

    if "Front Title" not in styles:
        front = styles.add_style("Front Title", WD_STYLE_TYPE.PARAGRAPH)
    else:
        front = styles["Front Title"]
    front.font.name = "Times New Roman"
    front._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    front.font.size = Pt(15)
    front.font.bold = True
    front.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    front.paragraph_format.space_after = Pt(14)
    front.paragraph_format.keep_with_next = True

    if "Code Block" not in styles:
        code = styles.add_style("Code Block", WD_STYLE_TYPE.PARAGRAPH)
    else:
        code = styles["Code Block"]
    code.font.name = "Consolas"
    code._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
    code.font.size = Pt(9.5)
    code.font.color.rgb = RGBColor.from_string(NAVY)
    code.paragraph_format.left_indent = Cm(0.6)
    code.paragraph_format.right_indent = Cm(0.3)
    code.paragraph_format.space_before = Pt(2)
    code.paragraph_format.space_after = Pt(2)
    code.paragraph_format.line_spacing = 1.0


def add_body(doc: Document, text: str, *, indent=True, bold_lead: str | None = None):
    p = doc.add_paragraph(style="Normal")
    if indent:
        p.paragraph_format.first_line_indent = Cm(1)
    if bold_lead and text.startswith(bold_lead):
        p.add_run(bold_lead).bold = True
        p.add_run(text[len(bold_lead):])
    else:
        p.add_run(text)
    return p


def add_bullets(doc: Document, items: Iterable[str], level=0) -> None:
    for item in items:
        p = doc.add_paragraph(style="Normal")
        p.paragraph_format.left_indent = Cm(0.8 + level * 0.6)
        p.paragraph_format.first_line_indent = Cm(-0.45)
        p.paragraph_format.space_after = Pt(3)
        p.add_run("• ").bold = True
        p.add_run(item)


def add_numbered(doc: Document, items: Iterable[str]) -> None:
    for idx, item in enumerate(items, start=1):
        p = doc.add_paragraph(style="Normal")
        p.paragraph_format.left_indent = Cm(0.9)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        p.add_run(f"{idx}. ").bold = True
        p.add_run(item)


def add_note(doc: Document, title: str, text: str, color=LIGHT_BLUE) -> None:
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_shading(cell, color)
    set_cell_margins(cell, 140, 160, 140, 160)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.add_run(title + ": ").bold = True
    p.add_run(text)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_table(doc: Document, headers: Sequence[str], rows: Sequence[Sequence[str]], widths=None, caption=None):
    if caption:
        p = doc.add_paragraph(caption, style="Caption")
        p.paragraph_format.keep_with_next = True
    table = doc.add_table(rows=1, cols=len(headers))
    if "Table Grid" in [style.name for style in doc.styles]:
        table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        node = OxmlElement(f"w:{edge}")
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), "4")
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), "B8C4CC")
        borders.append(node)
    tbl_pr.append(borders)
    set_repeat_table_header(table.rows[0])
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        set_cell_shading(cell, NAVY)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_margins(cell)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(10.5)
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
    for row_data in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row_data):
            cells[i].text = str(value)
            set_cell_margins(cells[i])
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in cells[i].paragraphs:
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(10.5)
        if len(table.rows) % 2 == 1:
            for cell in cells:
                set_cell_shading(cell, "F8FAFB")
    if widths:
        for row in table.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Cm(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return table


def add_image(doc: Document, path: Path, caption: str, width_cm=15.3) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(str(path), width=Cm(width_cm))
    for node in run._r.iter(qn("wp:docPr")):
        node.set("title", caption)
        node.set("descr", caption)
    cap = doc.add_paragraph(caption, style="Caption")
    cap.paragraph_format.keep_with_next = False


def add_code(doc: Document, lines: str) -> None:
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F5F7F9")
    set_cell_margins(cell, 100, 120, 100, 120)
    cell.text = ""
    for i, line in enumerate(lines.strip().splitlines()):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.style = "Code Block"
        p.add_run(line)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def cover_line(doc, text, size=14, bold=False, italic=False, space_after=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    return p


def add_spacer(doc, points):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(points)
    p.paragraph_format.line_spacing = 1


def setup_axes(path: Path, figsize=(12, 7)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, title, subtitle="", fc="#EAF6FC", ec="#2F88B8", fs=12):
    patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03,rounding_size=0.12", fc=fc, ec=ec, lw=1.5)
    ax.add_patch(patch)
    ax.text(x + w/2, y + h*0.62, title, ha="center", va="center", fontsize=fs, fontweight="bold", color="#15354A")
    if subtitle:
        ax.text(x + w/2, y + h*0.28, subtitle, ha="center", va="center", fontsize=9, color="#4B5B66", wrap=True)
    return patch


def arrow(ax, x1, y1, x2, y2, color="#59717F"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=13, lw=1.3, color=color))


def save_fig(fig, path: Path):
    fig.savefig(path, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def build_figures() -> dict[str, Path]:
    figures = {}

    path = FIG / "architecture.png"
    fig, ax = setup_axes(path)
    layers = [
        (0.4, "GIAO DIỆN", "Blade · Bootstrap\nVite · JavaScript"),
        (2.8, "HTTP", "Route · Middleware\nController · Validation"),
        (5.2, "NGHIỆP VỤ", "Service Layer\nCheckout · Builder · CRM"),
        (7.6, "DỮ LIỆU", "Eloquent ORM\nMariaDB/InnoDB"),
        (10.0, "PHẢN HỒI", "HTML / JSON\nSự kiện realtime"),
    ]
    for x, title, sub in layers:
        box(ax, x, 3.6, 1.7, 1.45, title, sub)
    for i in range(len(layers)-1):
        arrow(ax, layers[i][0]+1.7, 4.32, layers[i+1][0], 4.32)
    box(ax, 3.0, 1.15, 2.1, 1.15, "QUEUE", "database queue", fc="#F3EEFF", ec="#7C5CBF")
    box(ax, 5.35, 1.15, 2.1, 1.15, "REVERB", "WebSocket server", fc="#E9F8F0", ec="#2F855A")
    box(ax, 7.7, 1.15, 2.1, 1.15, "SCHEDULER", "Automation định kỳ", fc="#FFF7E5", ec="#B7791F")
    arrow(ax, 6.05, 3.6, 4.05, 2.3)
    arrow(ax, 5.1, 1.72, 5.35, 1.72)
    arrow(ax, 6.4, 2.3, 8.75, 2.3)
    ax.text(6, 6.15, "KIẾN TRÚC LOGIC CỦA ELITE PC", ha="center", fontsize=17, fontweight="bold", color="#15354A")
    save_fig(fig, path); figures["architecture"] = path

    path = FIG / "actors.png"
    fig, ax = setup_axes(path)
    actors = [(0.5, 4.7, "KHÁCH VÃNG LAI"), (0.5, 2.8, "KHÁCH HÀNG"), (0.5, 0.9, "QUẢN TRỊ VIÊN")]
    modules = [(4.0, 5.1, "Danh mục & tìm kiếm"), (7.3, 5.1, "Chi tiết & gợi ý"), (4.0, 3.45, "Giỏ hàng & checkout"), (7.3, 3.45, "Build PC"), (4.0, 1.8, "Đơn hàng & điểm"), (7.3, 1.8, "CRM & automation"), (9.9, 3.45, "Quản trị catalog")]
    for x, y, title in actors:
        box(ax, x, y, 2.2, 0.9, title, fc="#15354A", ec="#15354A", fs=10)
        ax.text(x+1.1, y+0.3, "", color="white")
        ax.text(x+1.1, y+0.5, title, ha="center", va="center", fontsize=10, fontweight="bold", color="white")
    for x, y, title in modules:
        box(ax, x, y, 2.3 if x < 9 else 1.8, 0.85, title, fc="#EAF6FC", ec="#2F88B8", fs=10)
    for target in [(4,5.5),(7.3,5.5)]: arrow(ax,2.7,5.15,target[0],target[1])
    for target in [(4,3.85),(7.3,3.85),(4,2.2)]: arrow(ax,2.7,3.25,target[0],target[1])
    for target in [(4,2.0),(7.3,2.0),(9.9,3.8)]: arrow(ax,2.7,1.35,target[0],target[1])
    ax.text(6, 6.55, "TÁC NHÂN VÀ PHẠM VI CHỨC NĂNG", ha="center", fontsize=17, fontweight="bold", color="#15354A")
    save_fig(fig, path); figures["actors"] = path

    path = FIG / "erd.png"
    fig, ax = setup_axes(path, (13, 8))
    entities = {
        "USERS": (0.5, 4.9, "id · role\nloyalty_points"),
        "CARTS": (3.1, 5.7, "user_id"),
        "CART_ITEMS": (5.6, 5.7, "cart_id · product_id"),
        "ORDERS": (3.1, 3.7, "user_id · status\ntotal · payment"),
        "ORDER_ITEMS": (5.6, 3.7, "order_id · snapshot"),
        "STATUS_HISTORY": (8.2, 3.7, "order_id · changed_by"),
        "POINT_TRANSACTIONS": (0.5, 2.4, "user_id · order_id"),
        "PRODUCTS": (8.2, 5.7, "category_id · brand_id\ncomponent fields"),
        "CATEGORIES": (10.3, 6.1, "id · localized name"),
        "BRANDS": (10.3, 4.9, "id · name"),
        "PRODUCT_IMAGES": (8.2, 1.9, "product_id · url"),
        "PRODUCT_VIEWS": (10.3, 2.5, "product_id · session"),
        "AUTOMATION_LOGS": (3.1, 1.4, "user_id · cart_id"),
    }
    for title, (x,y,sub) in entities.items():
        box(ax,x,y,2.0,0.8,title,sub,fs=8.7)
    for a,b in [((2.5,5.3),(3.1,6.1)),((2.5,5.1),(3.1,4.1)),((5.1,6.1),(5.6,6.1)),((7.6,6.1),(8.2,6.1)),((5.1,4.1),(5.6,4.1)),((7.6,4.1),(8.2,4.1)),((2.5,4.7),(1.5,3.2)),((4.1,3.7),(4.1,2.2)),((9.2,5.7),(11.3,6.1)),((9.2,5.7),(11.3,5.3)),((9.2,5.7),(9.2,2.7)),((10.2,5.9),(11.3,3.3))]:
        arrow(ax,*a,*b)
    ax.text(6, 7.35, "MÔ HÌNH THỰC THỂ - QUAN HỆ RÚT GỌN", ha="center", fontsize=17, fontweight="bold", color="#15354A")
    ax.text(6, 0.45, "Quan hệ 1-n được thể hiện bằng mũi tên từ thực thể cha đến thực thể con", ha="center", fontsize=9, color="#5B6870")
    save_fig(fig, path); figures["erd"] = path

    path = FIG / "checkout.png"
    fig, ax = setup_axes(path)
    steps = [
        (0.3,"1. NHẬN YÊU CẦU","Thông tin giao hàng"),
        (2.6,"2. KHÓA DÒNG","lockForUpdate sản phẩm"),
        (4.9,"3. TÍNH LẠI","Giá, tồn kho, phí ship"),
        (7.2,"4. TẠO ĐƠN","Order + snapshot items"),
        (9.5,"5. COMMIT","Trừ kho · xóa giỏ"),
    ]
    for x,t,s in steps: box(ax,x,3.4,2.0,1.25,t,s,fs=9.5)
    for i in range(4): arrow(ax,steps[i][0]+2.0,4.02,steps[i+1][0],4.02)
    box(ax,3.7,1.2,2.2,1.0,"ROLLBACK","Bất kỳ lỗi nào",fc="#FFF0F0",ec="#B83232")
    box(ax,6.3,1.2,2.2,1.0,"AFTER COMMIT","Broadcast + email",fc="#E9F8F0",ec="#2F855A")
    arrow(ax,5.9,3.4,4.8,2.2,color="#B83232")
    arrow(ax,10.5,3.4,7.4,2.2,color="#2F855A")
    ax.text(6, 6.1, "LUỒNG CHECKOUT BẢO TOÀN DỮ LIỆU", ha="center", fontsize=17, fontweight="bold", color="#15354A")
    save_fig(fig,path); figures["checkout"] = path

    path = FIG / "builder_rules.png"
    fig, ax = setup_axes(path)
    components = {"CPU":(1.0,4.8),"MAINBOARD":(4.4,4.8),"RAM":(7.8,4.8),"COOLER":(1.0,2.1),"GPU":(4.4,2.1),"CASE":(7.8,2.1),"PSU":(10.2,3.45)}
    for title,(x,y) in components.items(): box(ax,x,y,1.8,0.9,title,fc="#EAF6FC",ec="#2F88B8",fs=10)
    links=[("CPU","MAINBOARD","socket"),("MAINBOARD","RAM","memory type"),("CPU","COOLER","socket"),("MAINBOARD","CASE","form factor"),("GPU","CASE","chiều dài"),("GPU","PSU","công suất")]
    for a,b,label in links:
        xa,ya=components[a]; xb,yb=components[b]
        arrow(ax,xa+0.9,ya+0.45,xb+0.9,yb+0.45)
        ax.text((xa+xb)/2+0.9,(ya+yb)/2+0.62,label,fontsize=8.5,color="#5B6870",ha="center")
    ax.text(6, 6.2, "ĐỒ THỊ RÀNG BUỘC TƯƠNG THÍCH PC BUILDER", ha="center", fontsize=17, fontweight="bold", color="#15354A")
    save_fig(fig,path); figures["builder_rules"] = path

    path = FIG / "realtime.png"
    fig, ax = setup_axes(path)
    box(ax,0.4,4.4,2.0,1.1,"NGHIỆP VỤ","Tạo/cập nhật đơn")
    box(ax,3.0,4.4,2.0,1.1,"EVENT","OrderCreated\nOrderStatusUpdated")
    box(ax,5.6,4.4,2.0,1.1,"QUEUE","database worker",fc="#F3EEFF",ec="#7C5CBF")
    box(ax,8.2,4.4,2.0,1.1,"REVERB","WebSocket",fc="#E9F8F0",ec="#2F855A")
    box(ax,4.2,1.5,2.1,1.1,"ECHO - ADMIN","private: admins")
    box(ax,7.0,1.5,2.1,1.1,"ECHO - KHÁCH","private: orders.{id}")
    for i in range(3): arrow(ax,[2.4,5.0,7.6][i],4.95,[3.0,5.6,8.2][i],4.95)
    arrow(ax,9.2,4.4,5.25,2.6)
    arrow(ax,9.2,4.4,8.05,2.6)
    ax.text(6,0.65,"Kết quả: KPI, bảng đơn hàng, trạng thái, timeline và toast cập nhật không cần tải lại trang",ha="center",fontsize=10,color="#15354A")
    ax.text(6,6.15,"LUỒNG CẬP NHẬT THỜI GIAN THỰC",ha="center",fontsize=17,fontweight="bold",color="#15354A")
    save_fig(fig,path); figures["realtime"] = path

    path = FIG / "run_processes.png"
    fig, ax = setup_axes(path)
    box(ax,4.5,5.1,3.0,1.0,"composer run dev","concurrently điều phối 4 tiến trình",fc="#15354A",ec="#15354A",fs=11)
    ax.text(6,5.65,"composer run dev",ha="center",va="center",fontsize=11,fontweight="bold",color="white")
    children=[(0.5,"LARAVEL","php artisan serve\nHTTP :8000"),(3.35,"QUEUE","queue:listen\nbroadcast/job"),(6.2,"REVERB","reverb:start\nWebSocket :8080"),(9.05,"VITE","npm run dev\nassets :5173")]
    for x,t,s in children: box(ax,x,2.6,2.45,1.35,t,s)
    for x,_,_ in children: arrow(ax,6,5.1,x+1.22,3.95)
    ax.text(6,1.35,"Nếu chỉ chạy php artisan serve: trang HTML có thể mở nhưng realtime, queue và HMR không hoạt động đầy đủ.",ha="center",fontsize=10,color="#B83232")
    ax.text(6,6.55,"CÁC TIẾN TRÌNH KHI PHÁT TRIỂN CỤC BỘ",ha="center",fontsize=17,fontweight="bold",color="#15354A")
    save_fig(fig,path); figures["run_processes"] = path

    path = FIG / "test_summary.png"
    fig, ax = plt.subplots(figsize=(10,4.8))
    ax.barh(["Feature/Unit tests","Assertions"],[21,128],color=["#2F88B8","#2F855A"])
    ax.set_xlim(0,140); ax.grid(axis="x",alpha=.18); ax.set_axisbelow(True)
    for i,v in enumerate([21,128]): ax.text(v+2,i,str(v)+" đạt",va="center",fontweight="bold",color="#15354A")
    ax.set_title("KẾT QUẢ KIỂM THỬ TỰ ĐỘNG",fontweight="bold",fontsize=16,color="#15354A",pad=18)
    ax.spines[['top','right','left']].set_visible(False)
    fig.tight_layout(); save_fig(fig,path); figures["test_summary"] = path

    return figures


def build_figures_pil() -> dict[str, Path]:
    """Create report diagrams without external office/chart dependencies."""
    figures: dict[str, Path] = {}
    W, H = 1800, 1050
    font_regular_path = r"C:\Windows\Fonts\arial.ttf"
    font_bold_path = r"C:\Windows\Fonts\arialbd.ttf"

    def font(size, bold=False):
        return ImageFont.truetype(font_bold_path if bold else font_regular_path, size)

    def canvas(title):
        img = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(img)
        d.text((W//2, 55), title, font=font(42, True), fill="#15354A", anchor="ma")
        return img, d

    def pbox(d, xy, title, subtitle="", fill="#EAF6FC", outline="#2F88B8", dark=False):
        x1,y1,x2,y2=xy
        d.rounded_rectangle(xy, radius=24, fill=fill, outline=outline, width=4)
        color="white" if dark else "#15354A"
        d.text(((x1+x2)//2, y1+42), title, font=font(25, True), fill=color, anchor="ma")
        if subtitle:
            lines=textwrap.wrap(subtitle, width=max(14,int((x2-x1)/15)))
            d.multiline_text(((x1+x2)//2, y1+92), "\n".join(lines), font=font(18), fill="white" if dark else "#4B5B66", anchor="ma", align="center", spacing=5)

    def parrow(d, a, b, color="#59717F", width=4):
        x1,y1=a; x2,y2=b
        d.line((x1,y1,x2,y2), fill=color, width=width)
        import math
        ang=math.atan2(y2-y1,x2-x1); size=16
        pts=[(x2,y2),(x2-size*math.cos(ang-0.5),y2-size*math.sin(ang-0.5)),(x2-size*math.cos(ang+0.5),y2-size*math.sin(ang+0.5))]
        d.polygon(pts, fill=color)

    def save(img, name):
        path=FIG/name; img.save(path, "PNG", optimize=True); return path

    # Architecture
    img,d=canvas("KIẾN TRÚC LOGIC CỦA ELITE PC")
    xs=[45,385,725,1065,1405]; titles=[("GIAO DIỆN","Blade · Bootstrap\nVite · JavaScript"),("HTTP","Route · Middleware\nController · Validation"),("NGHIỆP VỤ","Service Layer\nCheckout · Builder · CRM"),("DỮ LIỆU","Eloquent ORM\nMariaDB/InnoDB"),("PHẢN HỒI","HTML / JSON\nSự kiện realtime")]
    for x,(t,s) in zip(xs,titles): pbox(d,(x,330,x+280,535),t,s)
    for x in xs[:-1]: parrow(d,(x+280,432),(x+340,432))
    pbox(d,(380,700,680,875),"QUEUE","database queue",fill="#F3EEFF",outline="#7C5CBF")
    pbox(d,(750,700,1050,875),"REVERB","WebSocket server",fill="#E9F8F0",outline="#2F855A")
    pbox(d,(1120,700,1420,875),"SCHEDULER","Automation định kỳ",fill="#FFF7E5",outline="#B7791F")
    parrow(d,(865,535),(530,700)); parrow(d,(680,787),(750,787)); parrow(d,(900,700),(1270,535))
    figures["architecture"]=save(img,"architecture.png")

    # Actors
    img,d=canvas("TÁC NHÂN VÀ PHẠM VI CHỨC NĂNG")
    actor_y=[230,485,740]; actor_names=["KHÁCH VÃNG LAI","KHÁCH HÀNG","QUẢN TRỊ VIÊN"]
    for y,t in zip(actor_y,actor_names): pbox(d,(40,y,340,y+125),t,fill="#15354A",outline="#15354A",dark=True)
    mods=[(590,200,"Danh mục & tìm kiếm"),(1000,200,"Chi tiết & gợi ý"),(590,440,"Giỏ hàng & checkout"),(1000,440,"Build PC"),(590,680,"Đơn hàng & điểm"),(1000,680,"CRM & automation"),(1400,440,"Quản trị catalog")]
    for x,y,t in mods: pbox(d,(x,y,x+330 if x<1400 else x+300,y+125),t)
    for a,b in [((340,292),(590,262)),((340,292),(1000,262)),((340,547),(590,502)),((340,547),(1000,502)),((340,547),(590,742)),((340,802),(590,742)),((340,802),(1000,742)),((340,802),(1400,502))]: parrow(d,a,b)
    figures["actors"]=save(img,"actors.png")

    # ERD
    img,d=canvas("MÔ HÌNH THỰC THỂ – QUAN HỆ RÚT GỌN")
    ents={"USERS":(35,300),"CARTS":(350,190),"CART_ITEMS":(680,190),"PRODUCTS":(1010,190),"CATEGORIES":(1390,145),"BRANDS":(1390,335),"ORDERS":(350,490),"ORDER_ITEMS":(680,490),"STATUS_HISTORY":(1010,490),"POINT_TRANSACTIONS":(35,650),"AUTOMATION_LOGS":(350,785),"PRODUCT_IMAGES":(1010,760),"PRODUCT_VIEWS":(1390,650)}
    subs={"USERS":"role · loyalty_points","CARTS":"user_id","CART_ITEMS":"cart_id · product_id","PRODUCTS":"category · brand · PC fields","CATEGORIES":"localized name","BRANDS":"name","ORDERS":"status · total · payment","ORDER_ITEMS":"snapshot","STATUS_HISTORY":"old/new status","POINT_TRANSACTIONS":"user_id · order_id","AUTOMATION_LOGS":"user_id · cart_id","PRODUCT_IMAGES":"product_id · url","PRODUCT_VIEWS":"product_id · session"}
    for t,(x,y) in ents.items(): pbox(d,(x,y,x+270,y+120),t,subs[t])
    pairs=[("USERS","CARTS"),("USERS","ORDERS"),("USERS","POINT_TRANSACTIONS"),("CARTS","CART_ITEMS"),("CART_ITEMS","PRODUCTS"),("ORDERS","ORDER_ITEMS"),("ORDER_ITEMS","PRODUCTS"),("ORDERS","STATUS_HISTORY"),("CARTS","AUTOMATION_LOGS"),("PRODUCTS","CATEGORIES"),("PRODUCTS","BRANDS"),("PRODUCTS","PRODUCT_IMAGES"),("PRODUCTS","PRODUCT_VIEWS")]
    for a,b in pairs:
        xa,ya=ents[a]; xb,yb=ents[b]; parrow(d,(xa+135,ya+60),(xb+135,yb+60),width=3)
    figures["erd"]=save(img,"erd.png")

    # Checkout
    img,d=canvas("LUỒNG CHECKOUT BẢO TOÀN DỮ LIỆU")
    steps=[("1. NHẬN YÊU CẦU","Thông tin giao hàng"),("2. KHÓA DÒNG","lockForUpdate sản phẩm"),("3. TÍNH LẠI","Giá · tồn · phí ship"),("4. TẠO ĐƠN","Order + snapshot items"),("5. COMMIT","Trừ kho · xóa giỏ")]
    for i,(t,s) in enumerate(steps):
        x=35+i*350; pbox(d,(x,350,x+300,540),t,s)
        if i<4: parrow(d,(x+300,445),(x+350,445))
    pbox(d,(430,740,750,900),"ROLLBACK","Bất kỳ lỗi nào",fill="#FFF0F0",outline="#B83232")
    pbox(d,(1020,740,1340,900),"AFTER COMMIT","Broadcast + email",fill="#E9F8F0",outline="#2F855A")
    parrow(d,(885,540),(590,740),color="#B83232"); parrow(d,(1585,540),(1180,740),color="#2F855A")
    figures["checkout"]=save(img,"checkout.png")

    # Builder rules
    img,d=canvas("ĐỒ THỊ RÀNG BUỘC TƯƠNG THÍCH PC BUILDER")
    comp={"CPU":(60,250),"MAINBOARD":(560,250),"RAM":(1060,250),"COOLER":(60,700),"GPU":(560,700),"CASE":(1060,700),"PSU":(1450,475)}
    for t,(x,y) in comp.items(): pbox(d,(x,y,x+250,y+130),t)
    links=[("CPU","MAINBOARD","socket"),("MAINBOARD","RAM","memory type"),("CPU","COOLER","socket"),("MAINBOARD","CASE","form factor"),("GPU","CASE","chiều dài"),("GPU","PSU","công suất")]
    for a,b,label in links:
        xa,ya=comp[a]; xb,yb=comp[b]; parrow(d,(xa+125,ya+65),(xb+125,yb+65)); d.text(((xa+xb)//2+125,(ya+yb)//2+30),label,font=font(18),fill="#5B6870",anchor="mm")
    figures["builder_rules"]=save(img,"builder_rules.png")

    # Realtime
    img,d=canvas("LUỒNG CẬP NHẬT THỜI GIAN THỰC")
    tops=[(30,"NGHIỆP VỤ","Tạo/cập nhật đơn"),(390,"EVENT","OrderCreated\nOrderStatusUpdated"),(750,"QUEUE","database worker"),(1110,"REVERB","WebSocket")]
    for x,t,s in tops: pbox(d,(x,260,x+310,430),t,s,fill="#E9F8F0" if t=="REVERB" else "#EAF6FC",outline="#2F855A" if t=="REVERB" else "#2F88B8")
    for x in [30,390,750]: parrow(d,(x+310,345),(x+360,345))
    pbox(d,(520,700,870,875),"ECHO – ADMIN","private: admins")
    pbox(d,(1000,700,1370,875),"ECHO – KHÁCH","private: orders.{id}")
    parrow(d,(1265,430),(695,700)); parrow(d,(1265,430),(1185,700))
    d.text((900,970),"KPI, danh sách, trạng thái, timeline và toast cập nhật không cần tải lại trang",font=font(22),fill="#15354A",anchor="mm")
    figures["realtime"]=save(img,"realtime.png")

    # Run processes
    img,d=canvas("CÁC TIẾN TRÌNH KHI PHÁT TRIỂN CỤC BỘ")
    pbox(d,(600,180,1200,340),"composer run dev","concurrently điều phối 4 tiến trình",fill="#15354A",outline="#15354A",dark=True)
    children=[(35,"LARAVEL","php artisan serve\nHTTP :8000"),(475,"QUEUE","queue:listen\nbroadcast/job"),(915,"REVERB","reverb:start\nWebSocket :8080"),(1355,"VITE","npm run dev\nassets :5173")]
    for x,t,s in children: pbox(d,(x,610,x+360,800),t,s); parrow(d,(900,340),(x+180,610))
    d.text((900,930),"Chỉ chạy php artisan serve: web có thể mở nhưng realtime, queue và HMR không hoạt động đầy đủ.",font=font(23,True),fill="#B83232",anchor="mm")
    figures["run_processes"]=save(img,"run_processes.png")

    # Test summary
    img,d=canvas("KẾT QUẢ KIỂM THỬ TỰ ĐỘNG")
    d.text((180,320),"Feature/Unit tests",font=font(30,True),fill="#15354A")
    d.rounded_rectangle((550,315,550+21*8,390),radius=18,fill="#2F88B8")
    d.text((750,352),"21 đạt",font=font(29,True),fill="#15354A",anchor="lm")
    d.text((180,590),"Assertions",font=font(30,True),fill="#15354A")
    d.rounded_rectangle((550,585,550+128*8,660),radius=18,fill="#2F855A")
    d.text((1600,622),"128 đạt",font=font(29,True),fill="#15354A",anchor="lm")
    d.text((900,840),"Thực thi bằng: php artisan test --compact",font=font(25),fill="#4B5B66",anchor="mm")
    figures["test_summary"]=save(img,"test_summary.png")
    return figures


def add_front_title(doc, text):
    return doc.add_paragraph(text, style="Front Title")


def add_toc(doc):
    add_front_title(doc, "MỤC LỤC")
    p = doc.add_paragraph()
    add_field(p.add_run(), 'TOC \\o "1-3" \\h \\z \\u')


def build_document():
    figures = build_figures_pil()
    doc = Document(TEMPLATE)
    clear_document(doc)
    configure_styles(doc)

    cover = doc.sections[0]
    cover.page_width = Cm(21)
    cover.page_height = Cm(29.7)
    cover.top_margin = Cm(1.8)
    cover.bottom_margin = Cm(1.8)
    cover.left_margin = Cm(2.2)
    cover.right_margin = Cm(2.2)
    cover.header_distance = Cm(0.5)
    cover.footer_distance = Cm(0.5)
    cover.header.is_linked_to_previous = False
    cover.footer.is_linked_to_previous = False
    add_page_border(cover)

    # Outer cover
    cover_line(doc, "BỘ GIÁO DỤC VÀ ĐÀO TẠO", 14)
    cover_line(doc, "TRƯỜNG ĐẠI HỌC CẦN THƠ", 14, bold=True)
    cover_line(doc, "TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", 13, bold=True)
    add_spacer(doc, 55)
    cover_line(doc, "NIÊN LUẬN CƠ SỞ", 17, bold=True)
    cover_line(doc, "NGÀNH CÔNG NGHỆ THÔNG TIN", 15, bold=True)
    add_spacer(doc, 30)
    cover_line(doc, "ĐỀ TÀI", 14, bold=True)
    add_spacer(doc, 8)
    cover_line(doc, "XÂY DỰNG HỆ THỐNG THƯƠNG MẠI ĐIỆN TỬ", 17, bold=True)
    cover_line(doc, "LINH KIỆN MÁY TÍNH VÀ HỖ TRỢ", 17, bold=True)
    cover_line(doc, "XÂY DỰNG CẤU HÌNH PC", 17, bold=True)
    add_spacer(doc, 48)
    cover_line(doc, "Sinh viên thực hiện: NGUYỄN MINH TRÍ", 13, bold=True)
    cover_line(doc, "Mã số sinh viên: [ĐIỀN MSSV]", 13, bold=True)
    cover_line(doc, "Khóa: [ĐIỀN KHÓA]", 13, bold=True)
    add_spacer(doc, 58)
    cover_line(doc, "Cần Thơ, 08/2026", 13, bold=True)

    doc.add_page_break()

    # Inner cover
    cover_line(doc, "BỘ GIÁO DỤC VÀ ĐÀO TẠO", 14)
    cover_line(doc, "TRƯỜNG ĐẠI HỌC CẦN THƠ", 14, bold=True)
    cover_line(doc, "TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", 13, bold=True)
    cover_line(doc, "KHOA CÔNG NGHỆ THÔNG TIN", 13, bold=True)
    add_spacer(doc, 32)
    cover_line(doc, "NIÊN LUẬN CƠ SỞ", 17, bold=True)
    cover_line(doc, "NGÀNH CÔNG NGHỆ THÔNG TIN", 15, bold=True)
    add_spacer(doc, 20)
    cover_line(doc, "ĐỀ TÀI", 14, bold=True)
    cover_line(doc, "XÂY DỰNG HỆ THỐNG THƯƠNG MẠI ĐIỆN TỬ", 16, bold=True)
    cover_line(doc, "LINH KIỆN MÁY TÍNH VÀ HỖ TRỢ XÂY DỰNG CẤU HÌNH PC", 16, bold=True)
    add_spacer(doc, 40)
    info = doc.add_table(rows=1, cols=2)
    info.alignment = WD_TABLE_ALIGNMENT.CENTER
    info.autofit = False
    info.columns[0].width = Cm(7.5)
    info.columns[1].width = Cm(7.5)
    left, right = info.rows[0].cells
    left.text = "Người hướng dẫn\n[ĐIỀN HỌ TÊN VÀ HỌC HÀM GVHD]"
    right.text = "Sinh viên thực hiện\nNGUYỄN MINH TRÍ\nMSSV: [ĐIỀN MSSV]\nKhóa: [ĐIỀN KHÓA]"
    for cell in (left,right):
        set_cell_margins(cell,150,100,150,100)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = "Times New Roman"; r.font.size = Pt(13); r.font.bold = True
        tc_pr = cell._tc.get_or_add_tcPr()
        tc_borders = OxmlElement("w:tcBorders")
        for edge in ("top","left","bottom","right","insideH","insideV"):
            e=OxmlElement(f"w:{edge}"); e.set(qn("w:val"),"nil"); tc_borders.append(e)
        tc_pr.append(tc_borders)
    add_spacer(doc, 72)
    cover_line(doc, "Cần Thơ, 08/2026", 13, bold=True, italic=True)

    prelim = doc.add_section(WD_SECTION.NEW_PAGE)
    prelim.page_width = Cm(21); prelim.page_height = Cm(29.7)
    prelim.top_margin = Cm(3); prelim.bottom_margin = Cm(3)
    prelim.left_margin = Cm(3.5); prelim.right_margin = Cm(2)
    prelim.header_distance = Cm(1.3); prelim.footer_distance = Cm(1.3)
    set_page_numbering(prelim,"lowerRoman",1); add_footer_page_number(prelim)

    add_front_title(doc,"LỜI CẢM ƠN")
    for text in [
        "Trong quá trình thực hiện niên luận cơ sở với đề tài “Xây dựng hệ thống thương mại điện tử linh kiện máy tính và hỗ trợ xây dựng cấu hình PC”, em đã nhận được nhiều sự hướng dẫn, hỗ trợ và động viên quý báu. Trước hết, em xin gửi lời cảm ơn chân thành đến quý Thầy, Cô Trường Công nghệ Thông tin và Truyền thông, Trường Đại học Cần Thơ đã trang bị nền tảng kiến thức về lập trình web, cơ sở dữ liệu, phân tích hệ thống và kỹ nghệ phần mềm.",
        "Em xin trân trọng cảm ơn giảng viên hướng dẫn đã góp ý về phạm vi đề tài, cách tổ chức chức năng, mô hình dữ liệu và phương pháp đánh giá. Những nhận xét này giúp em chuyển hệ thống từ một bài tập CRUD đơn giản thành một sản phẩm thương mại điện tử có quy trình nghiệp vụ tương đối đầy đủ, có kiểm tra tương thích linh kiện, cập nhật thời gian thực, thanh toán qua VietQR và các chức năng hỗ trợ quản trị.",
        "Em cũng cảm ơn gia đình và bạn bè đã tạo điều kiện, thử nghiệm giao diện và góp ý về trải nghiệm sử dụng. Mặc dù đã cố gắng kiểm tra và hoàn thiện, báo cáo và sản phẩm vẫn có thể còn hạn chế. Em kính mong nhận được thêm ý kiến từ quý Thầy, Cô để tiếp tục cải tiến hệ thống trong thời gian tới.",
    ]: add_body(doc,text)
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.add_run("Sinh viên thực hiện\nNguyễn Minh Trí").italic=True

    doc.add_page_break(); add_front_title(doc,"TÓM LƯỢC")
    for text in [
        "Đề tài xây dựng ELITE PC, một hệ thống thương mại điện tử chuyên kinh doanh linh kiện máy tính và hỗ trợ người dùng tự xây dựng cấu hình PC. Hệ thống được phát triển nhằm giải quyết ba vấn đề chính: tổ chức quy trình mua sắm linh kiện trực tuyến; hỗ trợ lựa chọn các linh kiện có khả năng tương thích; và cung cấp công cụ quản trị đơn hàng, khách hàng, tồn kho và hoạt động tiếp thị trên cùng một nền tảng.",
        "Giải pháp sử dụng Laravel 12 và PHP 8.2 ở phía máy chủ, Blade và Bootstrap 5.3 cho giao diện, JavaScript cùng Vite cho tương tác phía trình duyệt, MariaDB/InnoDB cho lưu trữ dữ liệu, Laravel Reverb và Echo cho cập nhật thời gian thực. Hệ thống được tổ chức theo luồng Route – Middleware – Controller – Service – Eloquent – Database. Các nghiệp vụ có ảnh hưởng đến tiền và tồn kho được thực hiện trong transaction và sử dụng khóa dòng. PC Builder kiểm tra socket CPU, loại RAM, kích thước mainboard, chiều dài GPU, khả năng hỗ trợ tản nhiệt và công suất nguồn. Thanh toán chuyển khoản sinh mã VietQR riêng theo số tiền và nội dung của từng đơn hàng.",
        "Kết quả thực hiện gồm 102 route, 24 sản phẩm demo thuộc 8 nhóm linh kiện, 19 thương hiệu và đầy đủ các module tài khoản, danh mục, tìm kiếm realtime, gợi ý sản phẩm, giỏ hàng, checkout, đơn hàng, điểm thưởng, Customer 360, nhắc giỏ hàng bị bỏ quên, quản trị và cập nhật realtime. Bộ kiểm thử tự động hiện có 21 test với 128 assertion và tất cả đều đạt. Hệ thống đáp ứng tốt mục tiêu demo niên luận; tuy nhiên cần bổ sung hoàn tồn kho khi hủy đơn, cơ chế xác nhận thanh toán tự động, bảo vệ CSRF phù hợp cho API và hạ tầng vận hành production.",
    ]: add_body(doc,text)
    add_note(doc,"Từ khóa","thương mại điện tử, linh kiện máy tính, PC Builder, Laravel, realtime, VietQR, CRM.")

    doc.add_page_break(); add_front_title(doc,"ABSTRACT")
    for text in [
        "This project develops ELITE PC, an e-commerce system for computer components with an integrated PC configuration builder. The work addresses three practical needs: providing a complete online purchasing workflow, reducing component incompatibility during configuration, and centralizing catalog, inventory, order, customer and marketing management.",
        "The server side is implemented with Laravel 12 and PHP 8.2. Blade, Bootstrap 5.3, JavaScript and Vite form the presentation layer, while MariaDB/InnoDB stores transactional data. Laravel Reverb and Echo deliver real-time updates. The solution follows a Route–Middleware–Controller–Service–Eloquent–Database flow. Checkout operations recalculate prices on the server, lock product rows and persist order-item snapshots inside a database transaction. The PC Builder validates CPU socket, memory type, motherboard form factor, GPU length, cooler support and power-supply capacity. VietQR data is generated for each bank-transfer order using the order amount and a unique transfer reference.",
        "The completed system exposes 102 routes and includes authentication, catalog browsing, live search, content-based recommendations, cart, checkout, order tracking, loyalty points, Customer 360, abandoned-cart automation, administration and real-time order updates. The demonstration database contains 24 products across eight component groups and 19 brands. All 21 automated tests and 128 assertions pass. The project is suitable for an academic demonstration, while production deployment would require automatic payment verification, stock restoration on cancellation, stronger API/CSRF boundaries, monitoring, backup and process supervision.",
    ]: add_body(doc,text)
    add_note(doc,"Keywords","e-commerce, computer components, PC Builder, Laravel, realtime, VietQR, CRM.")

    doc.add_page_break(); add_toc(doc)
    doc.add_page_break(); add_front_title(doc,"DANH MỤC HÌNH")
    figure_list=[
        "Hình 1.1. Tác nhân và phạm vi chức năng của hệ thống",
        "Hình 2.1. Kiến trúc logic của ELITE PC",
        "Hình 2.2. Mô hình thực thể – quan hệ rút gọn",
        "Hình 2.3. Luồng checkout bảo toàn dữ liệu",
        "Hình 2.4. Đồ thị ràng buộc tương thích PC Builder",
        "Hình 2.5. Luồng cập nhật thời gian thực",
        "Hình 3.1. Giao diện trang chủ ELITE PC",
        "Hình 3.2. Giao diện danh sách và bộ lọc linh kiện",
        "Hình 3.3. Gợi ý tìm kiếm realtime theo từ khóa",
        "Hình 3.4. Giao diện PC Builder",
        "Hình 3.5. Dashboard quản trị",
        "Hình 3.6. Danh sách đơn hàng quản trị",
        "Hình 3.7. Các tiến trình khi chạy môi trường phát triển",
        "Hình 4.1. Tổng hợp kết quả kiểm thử tự động",
    ]
    add_bullets(doc,figure_list)
    add_front_title(doc,"DANH MỤC BẢNG")
    table_list=[
        "Bảng 1.1. Tác nhân và quyền truy cập", "Bảng 1.2. Chức năng theo module",
        "Bảng 1.3. Yêu cầu phi chức năng", "Bảng 2.1. Công nghệ sử dụng",
        "Bảng 2.2. Các nhóm bảng dữ liệu", "Bảng 2.3. Quy tắc chuyển trạng thái đơn",
        "Bảng 2.4. Quy tắc tương thích PC Builder", "Bảng 2.5. Trọng số gợi ý sản phẩm",
        "Bảng 3.1. Môi trường cài đặt", "Bảng 3.2. Ý nghĩa các lệnh vận hành",
        "Bảng 4.1. Kịch bản kiểm thử chức năng", "Bảng 4.2. Đánh giá mức độ hoàn thành",
    ]
    add_bullets(doc,table_list)

    main = doc.add_section(WD_SECTION.NEW_PAGE)
    main.page_width=Cm(21); main.page_height=Cm(29.7)
    main.top_margin=Cm(3); main.bottom_margin=Cm(3); main.left_margin=Cm(3.5); main.right_margin=Cm(2)
    main.header_distance=Cm(1.3); main.footer_distance=Cm(1.3)
    set_page_numbering(main,"decimal",1); add_footer_page_number(main)
    add_running_header(main,"NIÊN LUẬN CƠ SỞ — ELITE PC")

    # INTRODUCTION
    doc.add_heading("GIỚI THIỆU", level=1)
    doc.add_heading("1. Đặt vấn đề", level=2)
    for text in [
        "Nhu cầu tự lắp ráp và nâng cấp máy tính cá nhân ngày càng phổ biến vì người dùng muốn tối ưu hiệu năng theo ngân sách và mục đích sử dụng. Tuy nhiên, một bộ máy hoàn chỉnh được tạo thành từ nhiều nhóm linh kiện có ràng buộc kỹ thuật chéo. CPU và mainboard phải cùng socket; RAM phải phù hợp loại bộ nhớ của mainboard; mainboard và vỏ máy phải tương thích kích thước; card đồ họa không được dài hơn không gian lắp đặt; nguồn phải đáp ứng công suất của toàn hệ thống. Nếu chỉ cung cấp một danh sách sản phẩm như website bán hàng thông thường, người mua mới dễ lựa chọn sai và chỉ phát hiện khi lắp ráp.",
        "Ở góc độ cửa hàng, việc quản lý sản phẩm, tồn kho, giỏ hàng, đơn hàng, thanh toán và khách hàng cần được liên kết thành một quy trình nhất quán. Giá và tồn kho phải được xác nhận tại máy chủ khi checkout; lịch sử đơn cần giữ nguyên ngay cả khi sản phẩm đổi giá; quản trị viên cần nhận đơn mới kịp thời; khách hàng cần theo dõi tiến độ mà không phải tải lại trang. Ngoài ra, dữ liệu giao dịch có thể được dùng để tính điểm thưởng, phân khúc khách hàng và tự động nhắc những giỏ hàng bị bỏ quên.",
        "Từ các vấn đề trên, đề tài lựa chọn xây dựng ELITE PC theo hướng một sản phẩm thương mại điện tử thực tế thay vì một bài tập CRUD. Hệ thống kết hợp quy trình mua hàng, công cụ Build PC, cập nhật realtime, thanh toán VietQR và chức năng Customer 360. Các quyết định thiết kế ưu tiên tính toàn vẹn dữ liệu, khả năng kiểm thử, trải nghiệm giao diện rõ ràng và khả năng giải thích trong phạm vi niên luận cơ sở.",
    ]: add_body(doc,text)
    doc.add_heading("2. Mục tiêu đề tài", level=2)
    add_bullets(doc,[
        "Xây dựng website thương mại điện tử linh kiện PC có đầy đủ luồng từ khám phá sản phẩm đến theo dõi đơn hàng.",
        "Tạo công cụ Build PC kiểm tra các ràng buộc tương thích phổ biến và tính tổng chi phí, công suất nguồn đề xuất.",
        "Bảo đảm dữ liệu checkout bằng validation phía máy chủ, transaction, khóa dòng và snapshot sản phẩm trong đơn.",
        "Cập nhật đơn hàng theo thời gian thực cho quản trị viên và khách hàng thông qua kênh riêng tư.",
        "Hỗ trợ quản trị catalog, đơn hàng, Customer 360, điểm thưởng và marketing automation.",
        "Tổ chức mã nguồn theo lớp dịch vụ và xây dựng bộ kiểm thử tự động cho các nghiệp vụ chính.",
    ])
    doc.add_heading("3. Đối tượng, phạm vi và phương pháp", level=2)
    add_body(doc,"Đối tượng nghiên cứu là quy trình thương mại điện tử dành cho linh kiện máy tính và các quy tắc tương thích ở mức thông số catalog. Phạm vi triển khai là ứng dụng web đơn khối chạy trên môi trường Windows/XAMPP, sử dụng cơ sở dữ liệu quan hệ, giao diện song ngữ Việt–Anh và một cửa hàng demo. Đề tài không thực hiện tư vấn hiệu năng chuyên sâu theo benchmark, không tích hợp vận chuyển thực tế, chưa đối soát ngân hàng tự động và chưa triển khai hạ tầng production có SLA.")
    add_body(doc,"Phương pháp thực hiện gồm phân tích yêu cầu theo tác nhân và luồng nghiệp vụ; mô hình hóa dữ liệu; thiết kế kiến trúc nhiều lớp; cài đặt lặp theo module; tạo dữ liệu mẫu; kiểm thử tự động bằng PHPUnit; và kiểm tra giao diện trên trình duyệt. Báo cáo đối chiếu trực tiếp route, controller, service, model, migration, JavaScript, Blade, cấu hình và kết quả test tại thời điểm 10/08/2026.")
    doc.add_heading("4. Bố cục báo cáo", level=2)
    add_body(doc,"Ngoài phần giới thiệu, báo cáo gồm bốn chương. Chương 1 đặc tả yêu cầu và các chức năng. Chương 2 trình bày công nghệ, kiến trúc, cơ sở dữ liệu và thiết kế các luồng quan trọng. Chương 3 mô tả cài đặt, giao diện và cách vận hành. Chương 4 trình bày chiến lược kiểm thử, kết quả và đánh giá. Phần cuối nêu kết luận, hướng phát triển, tài liệu tham khảo và phụ lục hướng dẫn cài đặt, sử dụng cùng bảng giải thích các lệnh.")

    # CHAPTER 1
    doc.add_page_break(); doc.add_heading("CHƯƠNG 1. ĐẶC TẢ YÊU CẦU VÀ CHỨC NĂNG", level=1)
    doc.add_heading("1.1. Tác nhân của hệ thống", level=2)
    add_image(doc,figures["actors"],"Hình 1.1. Tác nhân và phạm vi chức năng của hệ thống",14.8)
    add_table(doc,["Tác nhân","Quyền và chức năng tiêu biểu","Giới hạn"],[
        ["Khách vãng lai","Xem trang chủ, danh mục, bộ lọc, tìm kiếm realtime, chi tiết, gợi ý; đăng ký, đăng nhập, khôi phục mật khẩu; thử chọn cấu hình PC.","Không checkout, không xem đơn, không thêm cả build vào giỏ."],
        ["Khách hàng","Quản lý hồ sơ; giỏ hàng; checkout COD/VietQR; lịch sử và timeline đơn; điểm thưởng; Build PC.","Chỉ xem và thao tác dữ liệu thuộc tài khoản của mình."],
        ["Quản trị viên","Dashboard; CRUD catalog; tìm/lọc/cập nhật đơn; xác nhận thanh toán; Customer 360; automation.","Phải qua middleware xác thực và kiểm tra vai trò ADMIN."],
        ["Tiến trình nền","Xử lý queue, broadcast, lịch nhắc giỏ hàng và ghi log.","Phụ thuộc worker, scheduler và Reverb đang hoạt động."],
    ],[2.3,8.5,4.0],"Bảng 1.1. Tác nhân và quyền truy cập")
    doc.add_heading("1.2. Chức năng theo module", level=2)
    rows=[
        ["Tài khoản","Đăng ký, đăng nhập/đăng xuất, quên và đặt lại mật khẩu, hồ sơ, đổi mật khẩu, ngôn ngữ."],
        ["Catalog","Danh sách, chi tiết, danh mục, thương hiệu, thuộc tính kỹ thuật, tồn kho, lọc và sắp xếp."],
        ["Tìm kiếm","Dropdown realtime tối đa 6 kết quả; debounce 250 ms; cache; loading/empty/error; bàn phím."],
        ["Gợi ý","Ghi nhận lượt xem theo session; tính điểm tương đồng theo loại linh kiện, danh mục, hãng và thông số."],
        ["Giỏ hàng","Thêm/cập nhật/xóa; kiểm tra sở hữu, trạng thái catalog và số lượng tồn."],
        ["Checkout","Tính lại giá; phí vận chuyển; khóa sản phẩm; tạo đơn và snapshot; trừ kho; xóa giỏ."],
        ["PC Builder","8 nhóm linh kiện, kiểm tra tương thích, tổng tiền, công suất đề xuất, thêm build vào giỏ."],
        ["Đơn hàng","Lịch sử, chi tiết, timeline; workflow trạng thái; admin xác nhận thanh toán chuyển khoản."],
        ["CRM & Loyalty","Customer 360, RFM, phân khúc, giá trị đơn trung bình, sở thích, tích điểm idempotent."],
        ["Automation","Tìm giỏ hàng không hoạt động trên 24 giờ, gửi nhắc, ghi log thành công/thất bại/bỏ qua."],
        ["Realtime","Đơn mới, cập nhật trạng thái, KPI, danh sách, timeline và toast qua kênh riêng tư."],
        ["Quản trị","Dashboard, sản phẩm, danh mục, thương hiệu, đơn hàng, khách hàng và automation log."],
    ]
    add_table(doc,["Module","Chức năng"],rows,[3.3,11.7],"Bảng 1.2. Chức năng theo module")
    doc.add_heading("1.3. Các luồng chức năng chính", level=2)
    doc.add_heading("1.3.1. Khám phá và tìm kiếm sản phẩm", level=3)
    add_numbered(doc,[
        "Người dùng mở trang chủ hoặc danh sách linh kiện; hệ thống trả về danh mục, sản phẩm đang hoạt động và dữ liệu bộ lọc.",
        "Khi nhập ít nhất hai ký tự ở thanh tìm kiếm, JavaScript chờ 250 ms để gộp thao tác gõ rồi gọi GET /api/search.",
        "Máy chủ validation từ khóa, tìm tối đa sáu sản phẩm và trả JSON gồm tên, ảnh, thông số ngắn, giá và URL.",
        "Dropdown hỗ trợ trạng thái đang tải, không có kết quả, lỗi mạng, phím mũi tên, Enter, Escape và liên kết xem tất cả.",
        "Khi mở chi tiết, hệ thống ghi nhận lượt xem theo session và hiển thị các sản phẩm tương tự.",
    ])
    doc.add_heading("1.3.2. Giỏ hàng, checkout và đơn hàng", level=3)
    add_body(doc,"Khách hàng thêm sản phẩm vào giỏ; mỗi thay đổi đều kiểm tra sản phẩm còn hoạt động và số lượng không vượt tồn kho. Tại checkout, trình duyệt chỉ gửi thông tin giao hàng và phương thức thanh toán. Máy chủ không nhận tổng tiền từ client mà nạp lại sản phẩm, khóa dòng, tính tạm tính và phí vận chuyển. Sau khi tạo đơn thành công, giỏ được xóa, tồn kho giảm và sự kiện đơn mới được phát sau commit.")
    add_body(doc,"Đơn hàng đi qua các trạng thái PENDING, CONFIRMED, PROCESSING, SHIPPING và COMPLETED; CANCELLED là nhánh kết thúc ở các giai đoạn được phép. Khách hàng theo dõi timeline; quản trị viên tìm kiếm, lọc, cập nhật trạng thái và xác nhận đã nhận tiền cho đơn VietQR.")
    doc.add_heading("1.3.3. Build PC", level=3)
    add_body(doc,"Người dùng chọn lần lượt CPU, mainboard, RAM, GPU, lưu trữ, nguồn, vỏ máy và tản nhiệt. Bảy nhóm đầu trừ tản nhiệt là bắt buộc. Sau mỗi lần chọn, client gửi các mã sản phẩm lên máy chủ. Dịch vụ Builder nạp sản phẩm thật, phân tích các cặp ràng buộc, trả danh sách lỗi, số nhóm còn thiếu, tổng giá và công suất đề xuất. Chỉ một cấu hình đầy đủ, tương thích và còn hàng mới được thêm vào giỏ.")
    doc.add_heading("1.4. Yêu cầu phi chức năng", level=2)
    add_table(doc,["Nhóm","Yêu cầu","Cách đáp ứng hiện tại"],[
        ["Bảo mật","Mật khẩu băm; phân quyền; kiểm soát sở hữu; validation; chống brute force.","Auth Laravel, middleware admin, throttle đăng nhập/quên mật khẩu."],
        ["Toàn vẹn dữ liệu","Không dùng giá client; hạn chế overselling; không phát sự kiện cho transaction lỗi.","Tính lại phía server, DB::transaction, lockForUpdate, broadcast sau commit."],
        ["Khả dụng","Giao diện rõ, responsive, có loading/empty/error/focus.","Bootstrap, CSS riêng, component Blade và JavaScript trạng thái."],
        ["Hiệu năng","Giảm request dư và truy vấn N+1 trong phạm vi demo.","Debounce/cache tìm kiếm, eager loading; giới hạn kết quả."],
        ["Bảo trì","Nghiệp vụ tách khỏi controller; schema tái tạo được.","Service layer, migration, seeder, test tự động."],
        ["Quốc tế hóa","Có tiếng Việt và tiếng Anh.","Middleware locale, messages và preferred_language."],
        ["Quan sát vận hành","Có log ứng dụng, failed jobs, automation log.","Laravel logging và các bảng database queue/log."],
    ],[2.3,5.4,7.3],"Bảng 1.3. Yêu cầu phi chức năng")
    doc.add_heading("1.5. Điều kiện chấp nhận", level=2)
    add_bullets(doc,[
        "Người dùng có thể hoàn thành luồng đăng ký → chọn sản phẩm → giỏ hàng → checkout → xem đơn.",
        "Cấu hình sai socket, RAM, form factor, chiều dài GPU hoặc công suất nguồn phải bị phát hiện ở máy chủ.",
        "Hai checkout đồng thời không được làm tồn kho âm; lỗi trong transaction không để lại đơn dở dang.",
        "Admin nhận đơn mới và các trang đang mở cập nhật trạng thái qua Reverb mà không cần tải lại.",
        "Đơn VietQR có đúng số tiền, nội dung chuyển khoản duy nhất và trạng thái thanh toán tách khỏi trạng thái giao hàng.",
        "Bộ kiểm thử tự động cho các module cốt lõi phải chạy thành công trước khi đóng gói báo cáo.",
    ])

    # CHAPTER 2
    doc.add_page_break(); doc.add_heading("CHƯƠNG 2. THIẾT KẾ GIẢI PHÁP", level=1)
    doc.add_heading("2.1. Công nghệ sử dụng", level=2)
    add_table(doc,["Công nghệ","Phiên bản/mục đích","Lý do lựa chọn"],[
        ["PHP","8.2.12","Phù hợp Laravel 12, hệ sinh thái phổ biến và dễ triển khai trong XAMPP."],
        ["Laravel","12.63.0","Routing, validation, auth, Eloquent, queue, scheduler, broadcasting và testing tích hợp."],
        ["Blade","Theo Laravel","Server-rendered, đơn giản cho dự án đơn khối và tái sử dụng component."],
        ["Bootstrap","5.3.3 trong dự án","Grid, component và responsive; kết hợp CSS riêng để tạo nhận diện ELITE PC."],
        ["JavaScript + Vite","Vite 7.0.7","Live search, DOM realtime, đóng gói asset và HMR khi phát triển."],
        ["MariaDB/InnoDB","10.4.32 qua XAMPP","Cơ sở dữ liệu quan hệ, transaction, foreign key và khóa dòng."],
        ["Laravel Reverb/Echo","Reverb 1.11, Echo 2.4","WebSocket tự quản lý, kênh private và tích hợp sự kiện Laravel."],
        ["PHPUnit","11.5.x","Kiểm thử feature/unit tích hợp với Laravel testing."],
        ["VietQR","Quick link/API","Sinh ảnh QR theo ngân hàng, tài khoản, số tiền và nội dung đơn."],
    ],[3.0,4.0,8.0],"Bảng 2.1. Công nghệ sử dụng")
    doc.add_heading("2.2. Kiến trúc tổng thể", level=2)
    add_image(doc,figures["architecture"],"Hình 2.1. Kiến trúc logic của ELITE PC",15.2)
    for text in [
        "ELITE PC được tổ chức theo kiến trúc ứng dụng web đơn khối có phân lớp. Route xác định URL, phương thức HTTP và middleware. Middleware xử lý session, xác thực, vai trò quản trị, locale và giới hạn tần suất. Controller tiếp nhận request, validation dữ liệu và điều phối phản hồi HTML hoặc JSON. Nghiệp vụ phức tạp được chuyển vào các service như CheckoutService, OrderService, PcBuilderService, CRMService, LoyaltyService, MarketingAutomationService, RecommendationService và VietQrService.",
        "Eloquent ORM ánh xạ model với các bảng quan hệ và cung cấp eager loading, query builder cùng liên kết hasMany/belongsTo/belongsToMany. MariaDB/InnoDB lưu dữ liệu giao dịch. Queue, scheduler và Reverb là các tiến trình phụ: queue xử lý broadcast/job; scheduler kích hoạt automation; Reverb duy trì kết nối WebSocket. Trình duyệt dùng Laravel Echo để đăng ký các kênh riêng tư và cập nhật DOM.",
        "Việc không bổ sung Repository riêng là lựa chọn có chủ đích cho quy mô niên luận. Query tương đối ngắn và gắn chặt với Eloquent; đưa thêm một lớp trừu tượng chỉ để chuyển tiếp phương thức sẽ làm mã dài hơn nhưng không tăng khả năng thay đổi. Khi hệ thống lớn hơn hoặc có nhiều nguồn dữ liệu, lớp repository/query object có thể được cân nhắc.",
    ]: add_body(doc,text)
    doc.add_heading("2.3. Vòng đời một yêu cầu", level=2)
    add_numbered(doc,[
        "Web server chuyển yêu cầu vào public/index.php; Laravel khởi tạo application và service container.",
        "Router khớp route, áp dụng nhóm web, session, CSRF, locale, auth và middleware admin nếu có.",
        "Controller validation dữ liệu; nếu là nghiệp vụ nhiều bước, controller gọi service tương ứng.",
        "Service truy vấn model Eloquent, mở transaction hoặc khóa dòng khi cần và phát event sau khi dữ liệu ổn định.",
        "Controller trả Blade view cho giao diện hoặc JSON cho API/live search; session lưu flash message và trạng thái đăng nhập.",
        "Nếu có event broadcast, queue worker chuyển payload đến Reverb; Echo nhận trên trình duyệt và cập nhật giao diện.",
    ])
    doc.add_heading("2.4. Thiết kế cơ sở dữ liệu", level=2)
    add_image(doc,figures["erd"],"Hình 2.2. Mô hình thực thể – quan hệ rút gọn",15.3)
    add_table(doc,["Nhóm dữ liệu","Bảng chính","Vai trò"],[
        ["Người dùng","users, sessions, password_reset_tokens","Tài khoản, vai trò, hồ sơ, điểm và phiên đăng nhập."],
        ["Catalog","categories, brands, products, product_images, tags, product_tag","Thông tin bán hàng, thuộc tính PC, hình ảnh và phân loại."],
        ["Hành vi","product_views","Ghi nhận lượt xem có session để phục vụ phân tích/gợi ý."],
        ["Giỏ hàng","carts, cart_items","Một giỏ theo người dùng, các dòng sản phẩm và số lượng."],
        ["Đơn hàng","orders, order_items, order_status_history","Tổng tiền, giao hàng, thanh toán, snapshot sản phẩm và timeline."],
        ["Chăm sóc","point_transactions, marketing_automation_logs","Lịch sử điểm và bằng chứng các lần automation."],
        ["Hạ tầng","jobs, job_batches, failed_jobs, cache, cache_locks","Queue và cache dùng database trong môi trường local."],
    ],[3.0,6.0,6.0],"Bảng 2.2. Các nhóm bảng dữ liệu")
    doc.add_heading("2.4.1. Thiết kế bảng products", level=3)
    add_body(doc,"Bảng products vừa lưu thuộc tính thương mại điện tử như SKU, tên song ngữ, mô tả, giá, giá khuyến mãi, tồn kho, trạng thái catalog, danh mục và thương hiệu; vừa lưu thuộc tính kỹ thuật cho PC Builder: component_type, socket, memory_type, form_factor, wattage, recommended_psu_wattage, tdp_wattage, length_mm, max_gpu_length_mm, warranty_months và technical_specs dạng JSON. Cách kết hợp cột chuẩn hóa với JSON giúp truy vấn các tiêu chí phổ biến nhanh, đồng thời cho phép từng loại linh kiện có thêm thông số riêng mà không phải tạo quá nhiều bảng con.")
    doc.add_heading("2.4.2. Snapshot đơn hàng", level=3)
    add_body(doc,"order_items lưu product_id để liên kết khi sản phẩm còn tồn tại, đồng thời lưu product_name_vi, product_name_en, sku, unit_price, quantity và line_total tại thời điểm mua. Đây là snapshot bất biến của giao dịch. Khi admin thay đổi giá hoặc xóa mềm sản phẩm, đơn cũ vẫn hiển thị đúng. Cách thiết kế này đặc biệt quan trọng với báo cáo doanh thu và đối soát.")
    doc.add_heading("2.4.3. Khóa ngoại và chỉ mục", level=3)
    add_body(doc,"Các bảng con sử dụng foreign key tới bảng cha; unique index được dùng cho SKU, slug, email, mã đơn và một số khóa chống lặp. Những trường thường lọc như status, catalog_status, component_type, category_id, brand_id và created_at cần chỉ mục. Dữ liệu JSON phù hợp hiển thị, nhưng nếu một thuộc tính trở thành tiêu chí lọc phổ biến thì nên tách thành cột có chỉ mục.")
    doc.add_heading("2.5. Thiết kế checkout và quản lý đơn", level=2)
    add_image(doc,figures["checkout"],"Hình 2.3. Luồng checkout bảo toàn dữ liệu",15.2)
    for text in [
        "CheckoutService nạp giỏ theo người dùng và từ chối giỏ rỗng. Dịch vụ lấy toàn bộ product_id rồi thực hiện lockForUpdate. Trong thời gian transaction chưa kết thúc, các checkout khác muốn sửa cùng dòng sản phẩm phải chờ. Hệ thống kiểm tra lại catalog_status và stock_quantity, tính subtotal bằng current_price trên server, áp dụng phí vận chuyển 30.000 đồng nếu subtotal dưới 1.000.000 đồng, sau đó tạo order.",
        "Mỗi cart item được chuyển thành order item snapshot và số lượng tồn bị giảm. Hệ thống tạo mốc PENDING đầu tiên trong order_status_history, xóa các dòng giỏ hàng và commit. Chỉ sau khi transaction thành công, OrderCreated mới được dispatch và email xác nhận mới được gửi. Nếu bất kỳ bước nào ném exception, toàn bộ thay đổi được rollback; không có đơn nửa chừng hoặc tồn kho giảm mà không có order.",
        "Điểm còn thiếu là luồng CANCELLED chưa hoàn stock_quantity. Đây là lỗi nghiệp vụ cần sửa bằng cách khóa order và các sản phẩm, cộng lại số lượng theo order_items đúng một lần, đồng thời lưu cờ stock_restored_at hoặc một inventory_transaction duy nhất cho đơn để chống hoàn trùng.",
    ]: add_body(doc,text)
    add_table(doc,["Trạng thái hiện tại","Trạng thái được phép tiếp theo","Ý nghĩa"],[
        ["PENDING","CONFIRMED, CANCELLED","Đơn mới, chờ kiểm tra."],
        ["CONFIRMED","PROCESSING, CANCELLED","Đã xác nhận và chuẩn bị hàng."],
        ["PROCESSING","SHIPPING, CANCELLED","Đang đóng gói/xử lý."],
        ["SHIPPING","COMPLETED","Đã bàn giao vận chuyển."],
        ["COMPLETED","Không","Hoàn tất; cộng điểm một lần; thanh toán được đánh dấu PAID."],
        ["CANCELLED","Không","Kết thúc hủy; hiện cần bổ sung hoàn kho."],
    ],[3.5,5.0,6.5],"Bảng 2.3. Quy tắc chuyển trạng thái đơn")
    doc.add_heading("2.6. Thiết kế thuật toán PC Builder", level=2)
    add_image(doc,figures["builder_rules"],"Hình 2.4. Đồ thị ràng buộc tương thích PC Builder",15.0)
    add_table(doc,["Cặp linh kiện","Điều kiện","Thông báo khi vi phạm"],[
        ["CPU – Mainboard","cpu.socket = motherboard.socket","Socket CPU không phù hợp mainboard."],
        ["RAM – Mainboard","ram.memory_type = motherboard.memory_type","Chuẩn RAM không được hỗ trợ."],
        ["Mainboard – Case","form_factor thuộc supported_form_factors","Vỏ máy không hỗ trợ kích thước mainboard."],
        ["GPU – Case","gpu.length_mm ≤ case.max_gpu_length_mm","Card đồ họa dài hơn không gian lắp đặt."],
        ["Cooler – CPU","cpu.socket thuộc supported_sockets","Tản nhiệt không hỗ trợ socket CPU."],
        ["PSU – Build","psu.wattage ≥ required_wattage","Nguồn yếu hơn mức đề xuất."],
    ],[3.2,6.1,5.7],"Bảng 2.4. Quy tắc tương thích PC Builder")
    add_body(doc,"Với tập sản phẩm đã chọn S, hệ thống xác định complete khi tất cả bảy nhóm bắt buộc xuất hiện; compatible khi tập lỗi I rỗng. Tổng giá T = Σ current_price(p), p ∈ S. Công suất yêu cầu ưu tiên recommended_psu_wattage của GPU. Nếu không có, W = max(300, TDP_CPU + TDP_GPU + 150), trong đó 150 W là phần dự phòng cho mainboard, ổ lưu trữ, quạt và dao động tải.")
    add_body(doc,"Server không tin component_type, giá hoặc kết quả compatible từ JavaScript. Khi thêm build vào giỏ, PcBuilderService nạp lại sản phẩm theo id, nhóm theo component_type, phân tích lại, kiểm tra catalog_status và stock_quantity, rồi gọi CartService trong transaction. Nhờ đó người dùng không thể sửa DOM để bỏ qua ràng buộc.")
    doc.add_heading("2.7. Thiết kế tìm kiếm và gợi ý", level=2)
    add_body(doc,"Live search dùng debounce 250 ms để tránh request ở mỗi phím, AbortController để hủy request cũ và Map để cache kết quả theo từ khóa trong phiên trang. API chỉ trả dữ liệu cần hiển thị và giới hạn sáu kết quả. Cách này đủ nhanh với 24 sản phẩm demo. Khi dữ liệu lớn, truy vấn LIKE trên nhiều cột cần được thay bằng full-text index hoặc công cụ search chuyên dụng.")
    add_table(doc,["Tín hiệu tương đồng","Điểm"],[
        ["Cùng component_type","+5"],["Cùng category","+3"],["Cùng brand","+2"],
        ["Cùng socket","+3"],["Cùng memory_type","+2"],["Cùng form_factor","+2"],
        ["Giá chênh không quá 25%","+1"],["Mỗi tag chung","+1"],
    ],[10.5,4.5],"Bảng 2.5. Trọng số gợi ý sản phẩm")
    add_body(doc,"RecommendationService tải các sản phẩm đang hoạt động, tính điểm theo bảng trên, bỏ ứng viên có điểm bằng 0, sắp xếp giảm dần và lấy tối đa sáu sản phẩm. Thuật toán minh bạch, dễ giải thích và phù hợp quy mô niên luận. Hạn chế là tải toàn bộ catalog vào bộ nhớ; hướng mở rộng là tính candidate bằng query có chỉ mục, cache kết quả hoặc lưu bảng similarity.")
    doc.add_heading("2.8. Thiết kế realtime", level=2)
    add_image(doc,figures["realtime"],"Hình 2.5. Luồng cập nhật thời gian thực",15.0)
    add_body(doc,"OrderCreated và OrderStatusUpdated triển khai ShouldBroadcast. Admin đăng ký private channel admins; khách hàng đăng ký orders.{id} và channel authorization kiểm tra đơn thuộc người dùng. Broadcast job đi qua database queue tới Reverb. Echo ở trình duyệt lắng nghe tên sự kiện tùy chỉnh và cập nhật KPI tổng đơn, chèn dòng đơn mới, đổi status pill, thêm timeline và hiển thị toast.")
    add_body(doc,"Thiết kế private channel ngăn khách hàng nghe sự kiện đơn của người khác. Việc broadcast sau commit tránh trường hợp client nhận một order đã bị rollback. Để realtime hoạt động, cần đồng thời có HTTP server, queue worker và Reverb; Vite dev server cần thêm trong khi phát triển nếu chưa build asset production.")
    doc.add_heading("2.9. CRM, điểm thưởng và automation", level=2)
    add_body(doc,"CRMService tổng hợp các đơn COMPLETED để tính total_spending, completed_orders, average_order_value, recency, frequency, monetary, danh mục và thương hiệu yêu thích. Phân khúc hiện gồm NEW, ACTIVE, LOYAL, HIGH_VALUE và INACTIVE. Đây là Customer 360 ở mức quy tắc, giúp admin nhìn nhanh giá trị và hành vi thay vì chỉ xem danh sách tài khoản.")
    add_body(doc,"LoyaltyService cộng floor(total/10.000) điểm khi đơn chuyển COMPLETED. Order bị khóa; cờ points_awarded và unique order_id trong point_transactions giúp thao tác idempotent. MarketingAutomationService tìm giỏ có item và updated_at quá 24 giờ, bỏ qua nếu cùng phiên bản giỏ đã gửi thành công, gửi email theo preferred_language và ghi log SUCCESS/FAILED/SKIPPED.")
    doc.add_heading("2.10. Bảo mật và toàn vẹn", level=2)
    add_bullets(doc,[
        "Authentication dùng session Laravel; mật khẩu được Hash::make; login bị throttle 5 lần/phút, quên mật khẩu 3 lần/phút.",
        "Middleware EnsureAdmin kiểm tra role; controller đơn hàng kiểm soát user_id để ngăn truy cập chéo.",
        "Validation được thực hiện phía server; giá và trạng thái tương thích không lấy từ client.",
        "Transaction và row lock bảo vệ luồng checkout, cập nhật trạng thái và cộng điểm.",
        "Kênh broadcast private cần xác thực qua broadcasting/auth và callback trong routes/channels.php.",
        "Biến bí mật nằm trong .env; báo cáo không công bố APP_KEY, Reverb secret hoặc số tài khoản đầy đủ.",
    ])
    add_note(doc,"Rủi ro cần xử lý","bootstrap/app.php đang miễn CSRF cho toàn bộ api/*. Vì API hiện dùng session/cookie, các route thay đổi dữ liệu có thể bị CSRF. Cần bỏ miễn trừ, dùng web CSRF token cho API session-based, hoặc tách API stateless dùng Sanctum token và CORS chặt chẽ.","FFF0F0")

    # CHAPTER 3
    doc.add_page_break(); doc.add_heading("CHƯƠNG 3. CÀI ĐẶT VÀ KẾT QUẢ THỰC HIỆN", level=1)
    doc.add_heading("3.1. Môi trường cài đặt", level=2)
    add_table(doc,["Thành phần","Giá trị kiểm chứng"],[
        ["Hệ điều hành","Windows; dự án tại G:\\HK3-2026\\CT216H\\hobby-model-ecommerce"],
        ["PHP","8.2.12 ZTS x64"],["Laravel","12.63.0"],["Composer","2.10.2"],
        ["Node.js / npm","v24.16.0 / 11.13.0"],["CSDL","MariaDB 10.4.32 trong XAMPP; database hobby_ecommerce"],
        ["Frontend","Blade, Bootstrap 5.3.3, CSS riêng, Vite 7, JavaScript"],
        ["Realtime","Reverb 1.11, Echo 2.4, pusher-js 8.6, database queue"],
        ["Quy mô","102 route; 113 file mã nguồn chính, khoảng 5.494 dòng"],
        ["Dữ liệu demo","13 user, 8 category, 19 brand, 24 product, 26 order tại thời điểm báo cáo"],
    ],[5.0,10.0],"Bảng 3.1. Môi trường cài đặt")
    doc.add_heading("3.2. Cài đặt theo module", level=2)
    doc.add_heading("3.2.1. Catalog và giao diện", level=3)
    add_body(doc,"Category, Brand và Product được ánh xạ bằng Eloquent; các trang Blade tái sử dụng product-card, section-header, stat-card và empty-state. Trang danh sách nhận tham số search, category, brand, socket, memory_type, form_factor, khoảng giá, còn hàng và sort. Controller dựng query có điều kiện và paginate; view hiển thị filter sidebar, số kết quả, trạng thái tồn kho và card sản phẩm.")
    doc.add_heading("3.2.2. API và route", level=3)
    add_body(doc,"Hệ thống hiện có 102 route: 33 route web customer/system, 22 route web admin và 47 route có tiền tố API. API dùng lại controller và middleware web/session, phù hợp cho JavaScript trong cùng ứng dụng nhưng chưa phải REST API độc lập. Route được nhóm theo auth, guest, admin và throttle. Health check /up phục vụ kiểm tra nhanh ứng dụng.")
    doc.add_heading("3.2.3. Thanh toán VietQR", level=3)
    add_body(doc,"Nếu VIETQR_ENABLED và thông tin ngân hàng được cấu hình, checkout cho phép BANK_TRANSFER. VietQrService tạo đường dẫn ảnh bằng bank_id, account_no và template compact2; query amount là tổng đơn, addInfo là chuỗi tiền tố cùng order_code, accountName là tên chủ tài khoản. Trang chi tiết đơn hiển thị QR, số tiền, nội dung chuyển khoản, trạng thái UNPAID/PAID và lưu ý admin xác nhận thủ công.")
    add_code(doc,"VIETQR_ENABLED=true\nVIETQR_BANK_ID=970422\nVIETQR_ACCOUNT_NO=8830••••799\nVIETQR_ACCOUNT_NAME=NGUYEN MINH TRI\nVIETQR_TEMPLATE=compact2\nVIETQR_TRANSFER_PREFIX=ELITEPC")
    add_note(doc,"Giới hạn","QR giúp điền đúng thông tin chuyển khoản nhưng không tự chứng minh tiền đã vào tài khoản. Phiên bản hiện tại dùng admin xác nhận PAID/UNPAID; production nên tích hợp webhook từ cổng thanh toán/đối tác đối soát và kiểm tra chữ ký.")
    doc.add_heading("3.3. Kết quả giao diện người dùng", level=2)
    add_image(doc,TMP/"ui-home.png","Hình 3.1. Giao diện trang chủ ELITE PC",15.3)
    add_body(doc,"Trang chủ sử dụng hero rõ ràng với hai lời kêu gọi hành động: bắt đầu Build PC và khám phá linh kiện. Thanh điều hướng chứa tìm kiếm trung tâm, chuyển ngôn ngữ và khu vực tài khoản. Visual hierarchy ưu tiên thông điệp, sau đó là danh mục và sản phẩm. Màu xanh nhạt, khoảng trắng và card bo góc tạo cảm giác của một website thương mại điện tử thay vì trang quản lý dữ liệu.")
    add_image(doc,TMP/"ui-products.png","Hình 3.2. Giao diện danh sách và bộ lọc linh kiện",15.3)
    add_body(doc,"Trang linh kiện tách filter sidebar khỏi vùng kết quả. Người dùng có thể kết hợp danh mục, thương hiệu, socket, loại RAM, form factor, giá, còn hàng và sắp xếp. Card hiển thị ảnh, hãng, tên, giá, trạng thái tồn và nút thêm giỏ. Với dữ liệu demo, giá sản phẩm đã được đặt 2.000 đồng để dễ trình diễn; các order item cũ vẫn giữ snapshot giá lịch sử.")
    add_image(doc,TMP/"ui-live-search.png","Hình 3.3. Gợi ý tìm kiếm realtime theo từ khóa",15.3)
    add_body(doc,"Khi gõ “Ryzen”, dropdown trả về hai CPU, ảnh nhỏ, thông số ngắn và giá; liên kết cuối cho phép mở toàn bộ kết quả. Dropdown có aria-expanded, role option, aria-selected và hỗ trợ phím, giúp khả năng dùng tốt hơn một danh sách tuyệt đối chỉ điều khiển bằng chuột.")
    doc.add_heading("3.4. Kết quả PC Builder", level=2)
    add_image(doc,TMP/"ui-pc-builder.png","Hình 3.4. Giao diện PC Builder",15.3)
    add_body(doc,"PC Builder trình bày tám slot ở cột trái và bản tóm tắt cố định ở cột phải. Mỗi slot có trạng thái bắt buộc/tùy chọn. Tóm tắt hiển thị số linh kiện, các mục còn thiếu, lỗi tương thích, tổng tiền và nguồn đề xuất. Thiết kế làm rõ thứ tự thao tác nhưng không ép người dùng phải chọn tuyệt đối theo thứ tự; server luôn phân tích lại tập hiện có.")
    doc.add_heading("3.5. Kết quả giao diện quản trị", level=2)
    add_image(doc,TMP/"ui-admin-dashboard.png","Hình 3.5. Dashboard quản trị",15.3)
    add_body(doc,"Dashboard tổng hợp doanh thu đơn hoàn tất, tổng đơn hàng, khách hàng và sản phẩm hoạt động. Bảng đơn gần đây được đánh dấu bằng data attribute và template HTML để JavaScript có thể chèn đơn mới khi nhận OrderCreated. Sidebar giữ các module quản trị nhất quán; tiêu đề trang và nút thêm sản phẩm tạo phân cấp thị giác rõ.")
    add_image(doc,TMP/"ui-admin-orders.png","Hình 3.6. Danh sách đơn hàng quản trị",15.3)
    add_body(doc,"Trang đơn hàng cho phép tìm mã đơn hoặc khách hàng, lọc trạng thái và xem chi tiết. Khi đang ở trang đầu, đơn mới phù hợp bộ lọc được chèn vào đầu bảng và dòng cuối vượt page size bị loại khỏi DOM. Khi trạng thái thay đổi, status pill được thay class và nhãn; trang chi tiết cập nhật timeline theo event.")
    doc.add_heading("3.6. Chạy hệ thống và ý nghĩa lệnh", level=2)
    add_image(doc,figures["run_processes"],"Hình 3.7. Các tiến trình khi chạy môi trường phát triển",15.0)
    add_table(doc,["Lệnh","Ý nghĩa","Khi nào dùng"],[
        ["composer install","Đọc composer.lock và cài thư viện PHP vào vendor.","Lần đầu tải dự án hoặc khi dependency PHP thay đổi."],
        ["npm install","Cài thư viện JavaScript vào node_modules theo package-lock.","Lần đầu hoặc khi package frontend thay đổi."],
        ["php artisan key:generate","Tạo APP_KEY dùng mã hóa cookie/session và dữ liệu framework.","Sau khi tạo .env mới; không đổi tùy tiện trên hệ thống có dữ liệu thật."],
        ["php artisan migrate --seed","Chạy migration và seeder dữ liệu demo.","Khởi tạo database; --seed có thể tạo/cập nhật dữ liệu mẫu."],
        ["composer run dev","Dùng concurrently chạy server, queue:listen, Reverb và Vite cùng lúc.","Cách thuận tiện nhất trong lúc phát triển."],
        ["php artisan serve","Chỉ chạy HTTP server phát triển ở cổng 8000.","Có thể mở web, nhưng realtime/queue/Vite không tự chạy."],
        ["php artisan queue:work","Xử lý job nền và broadcast trong queue.","Môi trường ổn định/production; cần process manager."],
        ["php artisan reverb:start","Mở WebSocket server, mặc định cổng 8080.","Bắt buộc nếu dùng realtime Reverb."],
        ["npm run dev","Mở Vite dev server và HMR.","Khi chỉnh CSS/JS; không dùng làm asset server production."],
        ["npm run build","Tạo asset tối ưu trong public/build.","Trước khi deploy hoặc khi không chạy Vite dev server."],
        ["php artisan schedule:work","Giữ scheduler chạy và kích hoạt lịch trong routes/console.php.","Để nhắc giỏ hàng tự động hoạt động ở local."],
        ["php artisan test","Chạy bộ kiểm thử PHPUnit của dự án.","Trước demo, commit hoặc deploy."],
        ["php artisan optimize:clear","Xóa cache config/route/view cũ.","Khi sửa .env nhưng ứng dụng vẫn dùng cấu hình cũ."],
    ],[4.1,6.2,4.7],"Bảng 3.2. Ý nghĩa các lệnh vận hành")
    add_note(doc,"Giải thích lỗi composer run dev","concurrently có tùy chọn --kill-others: chỉ cần một tiến trình thoát mã lỗi 1 thì ba tiến trình còn lại được dừng. Vì vậy phải đọc dòng lỗi đầu tiên của server/queue/reverb/vite, chạy riêng tiến trình nghi lỗi để xác định cổng bị chiếm, cấu hình .env sai, database chưa chạy hoặc dependency chưa cài.")
    doc.add_heading("3.7. Cấu hình môi trường", level=2)
    add_body(doc,".env chứa cấu hình riêng của từng máy và không được commit. APP_URL phải khớp URL truy cập; DB_* trỏ tới MariaDB; SESSION_DRIVER, CACHE_STORE và QUEUE_CONNECTION dùng database; REVERB_* cấu hình server WebSocket; VITE_REVERB_* được đưa vào bundle frontend; VIETQR_* chứa cấu hình nhận tiền. Sau khi đổi .env cần chạy php artisan optimize:clear và khởi động lại các tiến trình dài hạn.")
    add_code(doc,"APP_ENV=local\nAPP_DEBUG=true\nAPP_URL=http://127.0.0.1:8000\nDB_CONNECTION=mysql\nDB_HOST=127.0.0.1\nDB_PORT=3306\nDB_DATABASE=hobby_ecommerce\nSESSION_DRIVER=database\nCACHE_STORE=database\nQUEUE_CONNECTION=database\nBROADCAST_CONNECTION=reverb\nREVERB_HOST=127.0.0.1\nREVERB_PORT=8080\nREVERB_SCHEME=http")
    add_note(doc,"Khi triển khai public","Đặt APP_ENV=production, APP_DEBUG=false, APP_URL=https://ten-mien; dùng HTTPS; thay toàn bộ key/secret; chạy npm run build; quản lý queue/Reverb bằng service; cấu hình backup, log rotation và giới hạn origin.")

    # CHAPTER 4
    doc.add_page_break(); doc.add_heading("CHƯƠNG 4. ĐÁNH GIÁ VÀ KIỂM THỬ", level=1)
    doc.add_heading("4.1. Mục tiêu và phương pháp kiểm thử", level=2)
    add_body(doc,"Kiểm thử tập trung vào các rủi ro nghiệp vụ: xác thực và phân quyền; tính đúng giá/tồn kho; kiểm tra tương thích; workflow đơn; điểm thưởng không cộng trùng; automation không gửi lặp; broadcast đúng kênh; tìm kiếm/gợi ý và VietQR đúng dữ liệu. Feature test gửi request qua Laravel testing kernel và dùng database test tách biệt. Event, broadcast và mail được fake khi cần để kiểm tra hành vi mà không phụ thuộc dịch vụ ngoài.")
    add_body(doc,"Lệnh kiểm chứng tại thời điểm lập báo cáo là php artisan test --compact. Kết quả: 21 test đạt, 128 assertion, thời gian khoảng 2–4 giây tùy lần chạy. Migration status cho thấy 11 migration đều ở trạng thái Ran.")
    add_image(doc,figures["test_summary"],"Hình 4.1. Tổng hợp kết quả kiểm thử tự động",13.5)
    doc.add_heading("4.2. Kịch bản kiểm thử chức năng", level=2)
    add_table(doc,["Mã","Kịch bản","Kết quả mong đợi","Kết quả"],[
        ["TC01","Đăng ký dữ liệu hợp lệ","Tạo user CUSTOMER và đăng nhập/redirect đúng.","Đạt"],
        ["TC02","Đăng nhập sai nhiều lần","Validation/throttle ngăn thử vượt giới hạn.","Đạt"],
        ["TC03","Khách truy cập trang admin","Bị từ chối bởi auth/admin middleware.","Đạt"],
        ["TC04","Lọc và tìm sản phẩm","Trả đúng catalog đang hoạt động và tiêu chí.","Đạt"],
        ["TC05","Live search Ryzen","JSON tối đa 6 kết quả, dữ liệu hiển thị hợp lệ.","Đạt"],
        ["TC06","Thêm quá tồn kho","Không cập nhật giỏ và trả lỗi validation.","Đạt"],
        ["TC07","Checkout hợp lệ","Tạo order/items, trừ kho, xóa giỏ, phát event.","Đạt"],
        ["TC08","Checkout khi tồn thay đổi","Rollback và báo stock_changed.","Đạt"],
        ["TC09","Chuyển trạng thái sai","OrderService từ chối transition ngoài bảng.","Đạt"],
        ["TC10","Cộng điểm hoàn tất hai lần","Chỉ tạo một giao dịch điểm.","Đạt"],
        ["TC11","Build thiếu linh kiện","complete=false và không thêm giỏ.","Đạt"],
        ["TC12","Build sai socket/RAM/PSU","Trả danh sách issue và compatible=false.","Đạt"],
        ["TC13","Build hợp lệ","Thêm toàn bộ linh kiện vào giỏ trong transaction.","Đạt"],
        ["TC14","Nhắc giỏ hàng bị bỏ quên","Gửi/lưu log một lần cho cùng updated_at.","Đạt"],
        ["TC15","Broadcast đơn và trạng thái","Đúng tên event, payload và private channel.","Đạt"],
        ["TC16","Tạo thanh toán VietQR","Đúng bank id, amount, addInfo; ẩn nếu chưa cấu hình.","Đạt"],
    ],[1.2,4.2,7.4,2.2],"Bảng 4.1. Kịch bản kiểm thử chức năng")
    doc.add_heading("4.3. Đánh giá mức độ hoàn thành", level=2)
    add_table(doc,["Tiêu chí","Đánh giá","Bằng chứng"],[
        ["Chức năng thương mại điện tử","Tốt","Đã có tài khoản, catalog, cart, checkout, order, admin và payment state."],
        ["Tính năng khác biệt","Tốt","PC Builder kiểm tra 6 nhóm ràng buộc và tính công suất."],
        ["Toàn vẹn dữ liệu","Khá tốt","Transaction, lockForUpdate, snapshot; còn thiếu hoàn kho khi hủy."],
        ["Realtime","Tốt trong local","Private channel, queue, Reverb, Echo và cập nhật DOM."],
        ["UI/UX","Tốt","Visual hierarchy rõ, responsive, live search và trạng thái đầy đủ."],
        ["Kiểm thử","Tốt cho niên luận","21/21 test, 128 assertion; thiếu E2E, tải và kiểm thử bảo mật chuyên sâu."],
        ["Bảo mật production","Cần cải thiện","CSRF API, debug, secret/origin, HTTPS và giám sát phải được siết chặt."],
        ["Thanh toán","Đạt mức demo","QR động theo đơn; đối soát tiền vẫn thủ công."],
        ["Khả năng triển khai","Đạt demo/local","Cần process manager, build asset, backup và tên miền/SSL cho production."],
    ],[4.0,3.2,7.8],"Bảng 4.2. Đánh giá mức độ hoàn thành")
    doc.add_heading("4.4. Hạn chế và rủi ro", level=2)
    add_bullets(doc,[
        "OrderService chưa hoàn tồn kho khi đơn chuyển CANCELLED; dữ liệu kho sẽ sai nếu hủy nhiều đơn.",
        "Nhóm api/* đang được miễn CSRF nhưng dùng session/cookie; cần đổi ranh giới bảo mật trước khi public.",
        "VietQR mới sinh mã và xác nhận thủ công; chưa có webhook, chữ ký và đối soát tự động.",
        "Email local dùng MAIL_MAILER=log; automation chưa chứng minh khả năng gửi thật và retry ở môi trường production.",
        "Tìm kiếm LIKE và recommendation quét toàn catalog phù hợp dữ liệu nhỏ nhưng không mở rộng tốt.",
        "Một số chuỗi cũ còn thương hiệu ELITE COLLECT trong auth/footer và cần đồng bộ hoàn toàn.",
        "Ảnh sản phẩm phụ thuộc URL ngoài; cần lưu trữ nội bộ/CDN, tối ưu kích thước và chính sách bản quyền.",
        "Chưa có kiểm thử E2E trình duyệt, accessibility audit tự động, performance/load test và security scan.",
        "MariaDB 10.4.32 là phiên bản cũ trong XAMPP; production nên dùng phiên bản còn được hỗ trợ và có backup định kỳ.",
    ])
    doc.add_heading("4.5. Kế hoạch khắc phục ưu tiên", level=2)
    add_numbered(doc,[
        "P0: hoàn kho idempotent khi hủy đơn; bỏ miễn CSRF api/* hoặc chuyển API sang Sanctum token; tắt debug khi public.",
        "P0: thay APP_KEY/Reverb secret/VietQR thông tin công khai nếu từng chia sẻ; giới hạn REVERB_ALLOWED_ORIGINS.",
        "P1: tích hợp cổng thanh toán/đối soát có webhook ký số và bảng payment_transactions.",
        "P1: dùng process manager cho queue và Reverb; cron cho schedule:run; backup database và file; log rotation/monitoring.",
        "P1: đồng bộ README, OpenAPI, branding, tài khoản demo và hướng dẫn triển khai với mã nguồn hiện tại.",
        "P2: full-text search, cache recommendation, inventory ledger, mã giảm giá, vận chuyển và báo cáo phân tích sâu hơn.",
    ])

    # CONCLUSION
    doc.add_page_break(); doc.add_heading("KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", level=1)
    doc.add_heading("1. Kết quả đạt được", level=2)
    for text in [
        "Đề tài đã xây dựng thành công ELITE PC, một hệ thống thương mại điện tử linh kiện máy tính có quy trình xuyên suốt từ khám phá sản phẩm, tìm kiếm, giỏ hàng, checkout, thanh toán, theo dõi đơn đến quản trị. So với một ứng dụng CRUD cơ bản, hệ thống đã bổ sung các nghiệp vụ có giá trị thực tế: Build PC kiểm tra tương thích, transaction và khóa dòng cho checkout, order snapshot, realtime qua Reverb, điểm thưởng idempotent, Customer 360, nhắc giỏ hàng bị bỏ quên và VietQR động theo từng đơn.",
        "Mã nguồn được tổ chức theo lớp dịch vụ, migration và seeder cho phép tái tạo dữ liệu, giao diện có phân cấp thị giác rõ và các trạng thái tương tác cần thiết. Bộ kiểm thử 21 test với 128 assertion đều đạt tại thời điểm báo cáo. Vì vậy, hệ thống đáp ứng mục tiêu niên luận cơ sở và có thể trình diễn thuyết phục các khía cạnh phân tích yêu cầu, thiết kế cơ sở dữ liệu, lập trình web, xử lý đồng thời và kiểm thử.",
    ]: add_body(doc,text)
    doc.add_heading("2. Những nội dung chưa hoàn thiện", level=2)
    add_body(doc,"Hệ thống chưa sẵn sàng vận hành thương mại thật do còn các giới hạn: hủy đơn chưa hoàn kho, API session chưa có biên CSRF phù hợp, xác nhận VietQR thủ công, email local chỉ ghi log, chưa có process manager/backup/monitoring và chưa thực hiện kiểm thử tải hay bảo mật chuyên sâu. Các vấn đề này không làm mất giá trị demo nhưng phải được xử lý trước khi công khai cho người dùng thật.")
    doc.add_heading("3. Hướng phát triển", level=2)
    add_bullets(doc,[
        "Xây dựng sổ giao dịch kho, hoàn kho idempotent, nhập kho và cảnh báo tồn thấp.",
        "Tích hợp payment gateway hoặc webhook đối soát, lưu payment transaction và hoàn tiền.",
        "Nâng cấp PC Builder với benchmark, mục đích sử dụng, ngân sách, lựa chọn tự động và chia sẻ cấu hình.",
        "Bổ sung voucher, địa chỉ giao hàng, vận chuyển, hóa đơn, đánh giá sản phẩm và wishlist.",
        "Tách API token-based cho mobile/SPA; OpenAPI đầy đủ; rate limit và audit log.",
        "Thêm search index, cache, queue email, Redis, monitoring, E2E/security tests và pipeline CI/CD.",
    ])

    # REFERENCES
    doc.add_page_break(); doc.add_heading("TÀI LIỆU THAM KHẢO", level=1)
    refs=[
        "[1] Laravel, “Laravel 12.x Documentation – Request Lifecycle, Routing, Controllers, Database và Eloquent Relationships”, https://laravel.com/docs/12.x, truy cập 10/08/2026.",
        "[2] Laravel, “Broadcasting – Laravel 12.x”, https://laravel.com/docs/12.x/broadcasting, truy cập 10/08/2026.",
        "[3] Laravel, “Queues – Laravel 12.x”, https://laravel.com/docs/12.x/queues, truy cập 10/08/2026.",
        "[4] Laravel, “Database Transactions – Laravel 12.x”, https://laravel.com/docs/12.x/database#database-transactions, truy cập 10/08/2026.",
        "[5] PHP Documentation Group, “PHP Manual – Language Reference”, https://www.php.net/manual/en/langref.php, truy cập 10/08/2026.",
        "[6] MariaDB, “Transactions and InnoDB Lock Modes”, https://mariadb.com/docs/server/reference/sql-statements/transactions và https://mariadb.com/docs/server/server-usage/storage-engines/innodb/innodb-lock-modes, truy cập 10/08/2026.",
        "[7] Bootstrap Team, “Bootstrap 5.3 Documentation”, https://getbootstrap.com/docs/5.3/getting-started/introduction/, truy cập 10/08/2026.",
        "[8] Vite Team, “Vite – Getting Started and Building for Production”, https://vite.dev/guide/ và https://vite.dev/guide/build.html, truy cập 10/08/2026.",
        "[9] VietQR, “API tạo mã QR”, https://vietqr.io/danh-sach-api/link-tao-ma-nhanh/api-tao-ma-qr/, truy cập 10/08/2026.",
        "[10] OWASP Foundation, “Cross Site Request Forgery Prevention Cheat Sheet”, https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html, tham khảo định hướng bảo vệ CSRF.",
        "[11] Mã nguồn dự án ELITE PC, workspace local tại thời điểm 10/08/2026: route, controller, service, model, migration, Blade, JavaScript và tests.",
    ]
    for ref in refs: add_body(doc,ref,indent=False)

    # APPENDIX
    doc.add_page_break(); doc.add_heading("PHỤ LỤC A. HƯỚNG DẪN CÀI ĐẶT", level=1)
    doc.add_heading("A.1. Điều kiện chuẩn bị", level=2)
    add_bullets(doc,[
        "PHP 8.2 trở lên với các extension Laravel cần thiết; Composer; Node.js và npm.",
        "MariaDB/MySQL đang chạy; tạo database rỗng hobby_ecommerce với bảng mã utf8mb4.",
        "Git hoặc bản sao mã nguồn; quyền ghi vào storage và bootstrap/cache.",
    ])
    doc.add_heading("A.2. Các bước cài đặt", level=2)
    add_code(doc,"cd G:\\HK3-2026\\CT216H\\hobby-model-ecommerce\ncomposer install\nCopy-Item .env.example .env\nphp artisan key:generate\nnpm install\nphp artisan migrate --seed\nnpm run build\nphp artisan test")
    add_numbered(doc,[
        "Sao chép .env.example thành .env và điền DB_DATABASE, DB_USERNAME, DB_PASSWORD đúng máy.",
        "Chạy key:generate một lần để tạo khóa ứng dụng. Không gửi file .env lên Git hoặc đính kèm báo cáo.",
        "Chạy migrate --seed. Nếu dự án đã có dữ liệu cần giữ, sao lưu trước và không dùng migrate:fresh.",
        "Dùng npm run build để tạo asset tĩnh; dùng npm run dev nếu đang chỉnh giao diện.",
        "Chạy test và xác nhận tất cả test đạt trước khi demo.",
    ])
    doc.add_heading("A.3. Chạy trong lúc phát triển", level=2)
    add_code(doc,"composer run dev")
    add_body(doc,"Lệnh trên chạy đồng thời bốn tiến trình. Nếu bị lỗi, mở bốn terminal và chạy riêng để nhìn rõ nguyên nhân:")
    add_code(doc,"# Terminal 1\nphp artisan serve --host=127.0.0.1 --port=8000\n\n# Terminal 2\nphp artisan queue:work --sleep=3 --tries=3 --timeout=90\n\n# Terminal 3\nphp artisan reverb:start --host=127.0.0.1 --port=8080\n\n# Terminal 4\nnpm run dev\n\n# Terminal 5, tùy chọn cho automation\nphp artisan schedule:work")
    add_body(doc,"Mở http://127.0.0.1:8000. Tài khoản demo trong seeder: admin@example.com / Admin@123 và customer@example.com / Customer@123. Chỉ dùng các mật khẩu này cho môi trường demo; phải đổi hoặc xóa trước khi public.")
    doc.add_heading("A.4. Xử lý lỗi thường gặp", level=2)
    add_table(doc,["Hiện tượng","Nguyên nhân thường gặp","Cách xử lý"],[
        ["Không có dữ liệu","Chưa migrate/seed hoặc kết nối nhầm database.","Kiểm tra .env, php artisan migrate:status, chạy php artisan db:seed."],
        ["composer run dev thoát code 1","Một trong bốn tiến trình lỗi; --kill-others dừng phần còn lại.","Chạy riêng từng lệnh; kiểm tra dòng lỗi đầu tiên."],
        ["Không nhận realtime","Queue/Reverb chưa chạy; cấu hình VITE_REVERB sai; cache cũ.","Khởi động worker/Reverb, optimize:clear, chạy lại Vite."],
        ["Cổng 8000/8080 bị chiếm","Có tiến trình cũ đang lắng nghe.","Dừng tiến trình cũ hoặc chọn cổng khác và sửa .env tương ứng."],
        ["QR không hiển thị","VIETQR_ENABLED=false hoặc thiếu bank/account/name.","Điền cấu hình, optimize:clear, tải lại trang đơn BANK_TRANSFER."],
        ["419 Page Expired","Thiếu CSRF token hoặc session/cookie không khớp domain.","Dùng @csrf/fetch X-CSRF-TOKEN; kiểm tra APP_URL, SESSION_DOMAIN."],
        ["Ảnh/CSS cũ","Vite/build hoặc cache trình duyệt.","npm run build, optimize:clear, hard reload."],
    ],[3.7,5.3,6.0],"Bảng A.1. Lỗi thường gặp và cách xử lý")

    doc.add_page_break(); doc.add_heading("PHỤ LỤC B. HƯỚNG DẪN SỬ DỤNG", level=1)
    doc.add_heading("B.1. Khách hàng", level=2)
    add_numbered(doc,[
        "Đăng ký hoặc đăng nhập. Dùng thanh tìm kiếm để xem dropdown realtime, hoặc mở Linh kiện để lọc.",
        "Mở chi tiết, kiểm tra thông số và gợi ý; thêm sản phẩm vào giỏ.",
        "Tại Build PC, chọn tối thiểu CPU, Mainboard, RAM, GPU, Storage, PSU và Case; xử lý các cảnh báo cho đến khi compatible.",
        "Mở giỏ, chỉnh số lượng, chuyển checkout, nhập thông tin giao hàng và chọn COD hoặc Quét mã VietQR.",
        "Sau khi đặt, mở Đơn hàng để xem chi tiết, số tiền, thanh toán và timeline. Với VietQR, chuyển đúng nội dung và chờ admin xác nhận.",
        "Mở Tài khoản để cập nhật hồ sơ, mật khẩu và xem lịch sử điểm thưởng.",
    ])
    doc.add_heading("B.2. Quản trị viên", level=2)
    add_numbered(doc,[
        "Đăng nhập tài khoản ADMIN và mở /admin. Kiểm tra KPI cùng bảng đơn gần đây.",
        "Tại Sản phẩm, tạo/sửa/xóa mềm, điền đúng component_type và thông số tương thích.",
        "Tại Danh mục & Thương hiệu, quản lý taxonomy; tránh xóa mục đang có sản phẩm nếu chưa xử lý liên kết.",
        "Tại Đơn hàng, tìm/lọc, mở chi tiết, xác nhận thanh toán BANK_TRANSFER và chuyển trạng thái theo workflow.",
        "Tại Khách hàng, xem Customer 360, tổng chi tiêu, AOV, RFM, phân khúc, sở thích và lịch sử điểm.",
        "Tại Marketing Automation, xem log và có thể chạy nhắc giỏ hàng thủ công để demo.",
    ])
    doc.add_heading("B.3. Kiểm tra realtime thủ công", level=2)
    add_numbered(doc,[
        "Bảo đảm server, queue worker, Reverb và Vite/build hoạt động; đăng nhập admin ở cửa sổ A.",
        "Đăng nhập customer ở cửa sổ ẩn danh B, tạo một đơn mới.",
        "Quan sát cửa sổ A: tổng đơn tăng, dòng đơn xuất hiện và toast hiển thị mà không tải lại.",
        "Admin đổi trạng thái; quan sát cửa sổ B ở trang chi tiết đơn: status pill và timeline cập nhật.",
        "Nếu không cập nhật, xem console trình duyệt, log Reverb, jobs/failed_jobs và cấu hình channel authorization.",
    ])

    doc.add_page_break(); doc.add_heading("PHỤ LỤC C. TỪ ĐIỂN THUẬT NGỮ VÀ LỆNH", level=1)
    add_table(doc,["Thuật ngữ/lệnh","Giải thích ngắn"],[
        ["Artisan","Công cụ dòng lệnh đi kèm Laravel; mọi lệnh bắt đầu bằng php artisan."],
        ["Migration","Tệp mô tả thay đổi cấu trúc database theo phiên bản; cho phép dựng schema có kiểm soát."],
        ["Seeder","Mã tạo dữ liệu mẫu hoặc dữ liệu nền."],
        ["Eloquent","ORM của Laravel ánh xạ bảng thành model và quan hệ."],
        ["Middleware","Lớp chạy trước/sau controller để xử lý auth, locale, CSRF, role và throttle."],
        ["Transaction","Nhóm thao tác dữ liệu cùng commit hoặc cùng rollback."],
        ["lockForUpdate","SELECT ... FOR UPDATE; khóa các dòng được đọc đến khi transaction kết thúc."],
        ["Queue","Hàng đợi tác vụ nền, giúp request không phải chờ broadcast/email/job dài."],
        ["Worker","Tiến trình liên tục lấy job trong queue để thực thi."],
        ["Scheduler","Bộ lập lịch của Laravel; schedule:work hoặc cron kích hoạt tác vụ theo thời gian."],
        ["Reverb","WebSocket server chính thức của Laravel."],
        ["Echo","Thư viện JavaScript đăng ký channel và lắng nghe event broadcast."],
        ["Private channel","Kênh realtime yêu cầu xác thực/ủy quyền trước khi đăng ký."],
        ["Vite","Dev server và build tool cho CSS/JavaScript; hỗ trợ HMR."],
        ["CSRF","Tấn công lợi dụng cookie đăng nhập để gửi yêu cầu thay đổi dữ liệu từ website khác."],
        ["Idempotent","Gọi lặp cùng thao tác vẫn chỉ tạo hiệu ứng nghiệp vụ một lần."],
        ["VietQR bank ID/BIN","Mã định danh ngân hàng, ví dụ 970422 cho MB Bank; không phải số tài khoản."],
    ],[4.2,10.8],"Bảng C.1. Giải thích thuật ngữ và lệnh thường gặp")
    # Remove the helper paragraph after the last table so it cannot spill to a blank final page.
    trailing = doc.paragraphs[-1]._element
    trailing.getparent().remove(trailing)

    # Metadata and save
    props = doc.core_properties
    props.title = "Báo cáo niên luận cơ sở — ELITE PC"
    props.subject = "Hệ thống thương mại điện tử linh kiện máy tính và hỗ trợ xây dựng cấu hình PC"
    props.author = "Nguyễn Minh Trí"
    props.keywords = "Laravel, e-commerce, PC Builder, Reverb, VietQR, niên luận"
    props.comments = "Tạo từ mẫu niên luận CTU; nội dung đối chiếu mã nguồn và kiểm thử ngày 10/08/2026."

    doc.settings.element.append(OxmlElement("w:updateFields"))
    doc.settings.element[-1].set(qn("w:val"), "true")
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build_document()
