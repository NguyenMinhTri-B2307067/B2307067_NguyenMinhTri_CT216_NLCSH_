from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Image, KeepTogether, Flowable, HRFlowable
)
from PIL import Image as PILImage

ROOT = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce")
OUT = ROOT / "output" / "pdf" / "kich-ban-demo-he-thong-elite-pc.pdf"
ASSETS = ROOT / "tmp" / "report-doc"
OUT.parent.mkdir(parents=True, exist_ok=True)

pdfmetrics.registerFont(TTFont("Arial", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Italic", r"C:\Windows\Fonts\ariali.ttf"))
pdfmetrics.registerFont(TTFont("Consolas", r"C:\Windows\Fonts\consola.ttf"))

PAGE_W, PAGE_H = A4
NAVY = colors.HexColor("#0F172A")
SLATE = colors.HexColor("#475569")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#DCE5F0")
PAPER = colors.HexColor("#F7FAFC")
BLUE = colors.HexColor("#2563EB")
CYAN = colors.HexColor("#0891B2")
GREEN = colors.HexColor("#059669")
AMBER = colors.HexColor("#D97706")
RED = colors.HexColor("#DC2626")
WHITE = colors.white

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="BodyVN", fontName="Arial", fontSize=9.3, leading=13.4,
    textColor=NAVY, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="SmallVN", fontName="Arial", fontSize=7.7, leading=10.5,
    textColor=SLATE
))
styles.add(ParagraphStyle(
    name="TinyVN", fontName="Arial", fontSize=6.8, leading=8.7,
    textColor=SLATE
))
styles.add(ParagraphStyle(
    name="TitleVN", fontName="Arial-Bold", fontSize=25, leading=29,
    textColor=NAVY, alignment=TA_CENTER
))
styles.add(ParagraphStyle(
    name="SubtitleVN", fontName="Arial", fontSize=11.5, leading=16,
    textColor=SLATE, alignment=TA_CENTER
))
styles.add(ParagraphStyle(
    name="H1VN", fontName="Arial-Bold", fontSize=18, leading=22,
    textColor=NAVY, spaceAfter=9
))
styles.add(ParagraphStyle(
    name="H2VN", fontName="Arial-Bold", fontSize=12.2, leading=15,
    textColor=NAVY, spaceBefore=7, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="H3VN", fontName="Arial-Bold", fontSize=9.5, leading=12,
    textColor=BLUE, spaceBefore=4, spaceAfter=3
))
styles.add(ParagraphStyle(
    name="CodeVN", fontName="Consolas", fontSize=7.2, leading=10,
    textColor=colors.HexColor("#E2E8F0"), backColor=NAVY,
    borderPadding=7, spaceBefore=4, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="QuoteVN", fontName="Arial-Italic", fontSize=9.4, leading=13.4,
    textColor=NAVY, leftIndent=10, rightIndent=8, borderColor=BLUE,
    borderWidth=0, borderLeftWidth=2.5, borderPadding=7,
    backColor=colors.HexColor("#EFF6FF"), spaceBefore=4, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="CaptionVN", fontName="Arial-Italic", fontSize=7.5, leading=10,
    textColor=MUTED, alignment=TA_CENTER, spaceBefore=3, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="TableHeadVN", fontName="Arial-Bold", fontSize=7.7, leading=9.5,
    textColor=WHITE
))
styles.add(ParagraphStyle(
    name="TableVN", fontName="Arial", fontSize=7.5, leading=10,
    textColor=NAVY
))
styles.add(ParagraphStyle(
    name="TableSmallVN", fontName="Arial", fontSize=6.8, leading=8.6,
    textColor=NAVY
))


def P(text, style="BodyVN"):
    return Paragraph(text, styles[style])


def bullet(text, color=BLUE):
    return Table(
        [[Paragraph("●", ParagraphStyle("dot", fontName="Arial", fontSize=6, textColor=color)), P(text, "BodyVN")]],
        colWidths=[5 * mm, 165 * mm],
        style=TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 2),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ])
    )


def callout(title, body, tone=BLUE):
    data = [[P(title, "H3VN")], [P(body, "SmallVN")]]
    t = Table(data, colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ("BOX", (0, 0), (-1, -1), 0.7, LINE),
        ("LINEBEFORE", (0, 0), (0, -1), 4, tone),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def data_table(rows, widths, header=True, font_small=False):
    styled = []
    for r_idx, row in enumerate(rows):
        style = "TableHeadVN" if header and r_idx == 0 else ("TableSmallVN" if font_small else "TableVN")
        styled.append([cell if isinstance(cell, Flowable) else P(str(cell), style) for cell in row])
    t = Table(styled, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.45, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        commands.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
    for i in range(1 if header else 0, len(rows)):
        if i % 2 == 0:
            commands.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F8FAFC")))
    t.setStyle(TableStyle(commands))
    return t


def screenshot(filename, caption, max_w=170 * mm, max_h=86 * mm):
    path = ASSETS / filename
    with PILImage.open(path) as im:
        w, h = im.size
    scale = min(max_w / w, max_h / h)
    img = Image(str(path), width=w * scale, height=h * scale)
    img.hAlign = "CENTER"
    frame = Table([[img]], colWidths=[w * scale + 4 * mm])
    frame.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.7, LINE),
        ("BACKGROUND", (0, 0), (-1, -1), WHITE),
        ("LEFTPADDING", (0, 0), (-1, -1), 2 * mm),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2 * mm),
        ("TOPPADDING", (0, 0), (-1, -1), 2 * mm),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2 * mm),
    ]))
    return [frame, P(caption, "CaptionVN")]


class FlowDiagram(Flowable):
    def __init__(self, labels, width=170 * mm, height=34 * mm, colors_list=None):
        super().__init__()
        self.labels = labels
        self.width = width
        self.height = height
        self.colors_list = colors_list or [BLUE, CYAN, GREEN, AMBER, NAVY]

    def draw(self):
        c = self.canv
        n = len(self.labels)
        gap = 5 * mm
        box_w = (self.width - gap * (n - 1)) / n
        box_h = 18 * mm
        y = 8 * mm
        for i, label in enumerate(self.labels):
            x = i * (box_w + gap)
            tone = self.colors_list[i % len(self.colors_list)]
            c.setFillColor(colors.Color(tone.red, tone.green, tone.blue, alpha=0.09))
            c.setStrokeColor(tone)
            c.roundRect(x, y, box_w, box_h, 3 * mm, fill=1, stroke=1)
            c.setFillColor(NAVY)
            c.setFont("Arial-Bold", 7.2)
            words = label.split("\n")
            base_y = y + box_h / 2 + (len(words) - 1) * 4
            for j, line in enumerate(words):
                c.drawCentredString(x + box_w / 2, base_y - j * 9, line)
            if i < n - 1:
                ax = x + box_w + 1.2 * mm
                ay = y + box_h / 2
                c.setStrokeColor(MUTED)
                c.setFillColor(MUTED)
                c.line(ax, ay, ax + gap - 2.3 * mm, ay)
                c.line(ax + gap - 3.5 * mm, ay + 1.3 * mm, ax + gap - 2.3 * mm, ay)
                c.line(ax + gap - 3.5 * mm, ay - 1.3 * mm, ax + gap - 2.3 * mm, ay)


def section_title(number, title, subtitle=None):
    items = [P(f"{number}  {title}", "H1VN")]
    if subtitle:
        items.append(P(subtitle, "SmallVN"))
    items.append(HRFlowable(width="100%", thickness=1, color=LINE, spaceBefore=3, spaceAfter=9))
    return items


def page_header_footer(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.5)
        canvas.line(20 * mm, PAGE_H - 15 * mm, PAGE_W - 20 * mm, PAGE_H - 15 * mm)
        canvas.setFont("Arial-Bold", 7.3)
        canvas.setFillColor(NAVY)
        canvas.drawString(20 * mm, PAGE_H - 11.5 * mm, "ELITE PC - KỊCH BẢN DEMO HỆ THỐNG")
        canvas.setFont("Arial", 7.2)
        canvas.setFillColor(MUTED)
        canvas.drawRightString(PAGE_W - 20 * mm, PAGE_H - 11.5 * mm, "Niên luận cơ sở | 12/08/2026")

        canvas.line(20 * mm, 14 * mm, PAGE_W - 20 * mm, 14 * mm)
        canvas.setFont("Arial", 7.2)
        canvas.drawString(20 * mm, 9.5 * mm, "Mã nguồn: frontend/ + backend/ | Dữ liệu lấy trực tiếp từ MySQL/Eloquent")
        canvas.drawRightString(PAGE_W - 20 * mm, 9.5 * mm, f"Trang {doc.page}")
    canvas.restoreState()


doc = BaseDocTemplate(
    str(OUT), pagesize=A4,
    leftMargin=20 * mm, rightMargin=20 * mm,
    topMargin=20 * mm, bottomMargin=18 * mm,
    title="Kịch bản demo hệ thống ELITE PC",
    author="Nguyễn Minh Trí",
    subject="Kịch bản trình diễn, luồng hoạt động và cách lấy dữ liệu",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=page_header_footer)])

story = []

# COVER
story += [Spacer(1, 24 * mm)]
story.append(P("TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", "SubtitleVN"))
story.append(Spacer(1, 15 * mm))
badge = Table([[P("TÀI LIỆU DEMO NIÊN LUẬN CƠ SỞ", "TableHeadVN")]], colWidths=[76 * mm])
badge.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), BLUE),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("BOX", (0, 0), (-1, -1), 0, BLUE),
    ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ("TOPPADDING", (0, 0), (-1, -1), 7),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
badge.hAlign = "CENTER"
story.append(badge)
story.append(Spacer(1, 12 * mm))
story.append(P("KỊCH BẢN DEMO HỆ THỐNG<br/>THƯƠNG MẠI ĐIỆN TỬ LINH KIỆN PC", "TitleVN"))
story.append(Spacer(1, 6 * mm))
story.append(P("ELITE PC - PC Builder, VietQR, Mini CRM và cập nhật thời gian thực", "SubtitleVN"))
story.append(Spacer(1, 20 * mm))
cover_stats = [
    ["24", "27", "98", "21/21"],
    ["Sản phẩm", "Đơn hàng", "Route", "Bài kiểm thử đạt"],
]
ct = Table([[P(x, "H1VN") for x in cover_stats[0]], [P(x, "SmallVN") for x in cover_stats[1]]], colWidths=[42.5 * mm] * 4)
ct.setStyle(TableStyle([
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
    ("BOX", (0, 0), (-1, -1), 0.8, LINE),
    ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
    ("TOPPADDING", (0, 0), (-1, -1), 8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
]))
story.append(ct)
story.append(Spacer(1, 24 * mm))
story.append(P("Sinh viên thực hiện: Nguyễn Minh Trí", "SubtitleVN"))
story.append(P("Ngày cập nhật: 12/08/2026", "SubtitleVN"))
story.append(Spacer(1, 22 * mm))
story.append(P("Mục tiêu: demo mạch lạc trong 12-15 phút, chứng minh dữ liệu thật, nghiệp vụ thật và realtime thật.", "QuoteVN"))
story.append(PageBreak())

# 1 OVERVIEW
story += section_title("01", "Mục tiêu và cách sử dụng tài liệu", "Dùng như lời thoại trình bày, checklist thao tác và tài liệu giải thích kỹ thuật.")
story.append(P("Kịch bản được thiết kế cho một buổi bảo vệ ngắn. Người trình bày mở hai cửa sổ trình duyệt: một cửa sổ khách hàng và một cửa sổ quản trị. Mỗi bước đều có phần <b>thao tác</b>, <b>lời nói gợi ý</b>, <b>dữ liệu được lấy ở đâu</b> và <b>kết quả cần quan sát</b>.", "BodyVN"))
story.append(Spacer(1, 3 * mm))
story.append(data_table([
    ["Mục tiêu demo", "Bằng chứng cần thể hiện"],
    ["Trải nghiệm thương mại điện tử", "Danh mục, tìm kiếm realtime, chi tiết sản phẩm, giỏ hàng và checkout."],
    ["Nghiệp vụ chuyên biệt", "PC Builder kiểm tra socket, RAM, kích thước GPU, case, cooler và công suất nguồn."],
    ["Quản trị có dữ liệu thật", "Dashboard tổng hợp trực tiếp từ đơn hàng, khách hàng và sản phẩm trong database."],
    ["Realtime", "Đơn hàng mới xuất hiện ở Admin; trạng thái đơn cập nhật ở trang khách hàng mà không tải lại."],
    ["Thanh toán", "Đơn chuyển khoản tạo QR theo số tiền và nội dung riêng; Admin xác nhận thủ công."],
], [52 * mm, 118 * mm]))
story.append(Spacer(1, 5 * mm))
story.append(callout("Thời lượng đề xuất", "12-15 phút trình diễn + 3-5 phút trả lời câu hỏi. Nếu thời gian chỉ còn 8 phút, ưu tiên: tìm kiếm → PC Builder → checkout → Admin realtime.", AMBER))
story.append(P("Nguyên tắc an toàn khi demo", "H2VN"))
story.append(bullet("Không hiển thị toàn bộ tệp <b>.env</b>, APP_KEY, REVERB_APP_SECRET hoặc số tài khoản VietQR đầy đủ."))
story.append(bullet("Dùng dữ liệu demo và giữ sẵn một đơn hàng ở trạng thái PENDING để thao tác cập nhật."))
story.append(bullet("Chuẩn bị phương án dự phòng: ảnh giao diện trong tài liệu này và kết quả kiểm thử 21/21."))
story.append(PageBreak())

# 2 PREP
story += section_title("02", "Chuẩn bị trước khi demo", "Cấu trúc mã nguồn hiện tại gồm hai thư mục frontend và backend.")
story.append(FlowDiagram(["frontend/\nBlade + Vite", "backend/\nLaravel + API", "MySQL\nDữ liệu", "Reverb\nRealtime"]))
story.append(P("Cấu trúc vật lý", "H2VN"))
story.append(data_table([
    ["Thư mục", "Nội dung", "Vai trò khi demo"],
    ["frontend/", "Blade, JavaScript, CSS, Vite và public assets", "Hiển thị Storefront và giao diện Admin."],
    ["backend/", "Controller, Service, Model, Route, Migration, Test", "Xử lý nghiệp vụ, truy vấn dữ liệu và API."],
    ["backend/storage", "Session, log, cache, file upload", "Dữ liệu runtime của Laravel."],
    ["frontend/public", "index.php, CSS, ảnh, Vite build", "Web root khi Laravel phục vụ HTTP."],
], [31 * mm, 76 * mm, 63 * mm]))
story.append(P("Lệnh khởi động", "H2VN"))
story.append(P("cd G:\\HK3-2026\\CT216H\\hobby-model-ecommerce\\backend<br/>php artisan optimize:clear<br/>composer run dev", "CodeVN"))
story.append(P("<b>Giải thích:</b> <font name='Consolas'>optimize:clear</font> xóa cache cấu hình/route/view cũ. <font name='Consolas'>composer run dev</font> dùng Concurrently để chạy Laravel HTTP server, queue worker, Reverb WebSocket và Vite Frontend trong cùng một terminal.", "BodyVN"))
story.append(P("Kiểm tra nhanh trước khi trình bày", "H2VN"))
story.append(data_table([
    ["Kiểm tra", "Lệnh/URL", "Kết quả mong đợi"],
    ["Trang khách", "http://127.0.0.1:8000", "Trang chủ ELITE PC mở bình thường."],
    ["Trang Admin", "http://127.0.0.1:8000/admin", "Chuyển đến đăng nhập nếu chưa có phiên."],
    ["Route", "php artisan route:list --except-vendor", "98 route."],
    ["Test", "php artisan test --compact", "21 passed, 128 assertions."],
    ["Build", "npm --prefix ../frontend run build", "Vite build thành công."],
], [35 * mm, 73 * mm, 62 * mm], font_small=True))
story.append(PageBreak())

# 3 DATA SNAPSHOT
story += section_title("03", "Dữ liệu demo hiện tại", "Số liệu được đọc trực tiếp từ MySQL thông qua Eloquent tại thời điểm tạo tài liệu.")
metric_rows = [
    ["13", "8", "19", "24"],
    ["Người dùng", "Danh mục", "Thương hiệu", "Sản phẩm"],
    ["27", "28", "2", "2.000 đ"],
    ["Đơn hàng", "Dòng đơn hàng", "Giỏ hàng", "Giá demo/sản phẩm"],
]
mt = Table([[P(x, "H1VN") for x in metric_rows[0]], [P(x, "SmallVN") for x in metric_rows[1]], [P(x, "H1VN") for x in metric_rows[2]], [P(x, "SmallVN") for x in metric_rows[3]]], colWidths=[42.5 * mm] * 4)
mt.setStyle(TableStyle([
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("GRID", (0, 0), (-1, -1), 0.5, LINE),
    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
    ("TOPPADDING", (0, 0), (-1, -1), 8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
]))
story.append(mt)
story.append(Spacer(1, 6 * mm))
story.append(P("Dữ liệu được lấy như thế nào?", "H2VN"))
story.append(FlowDiagram(["Model\nEloquent", "SELECT / COUNT\nMySQL", "Collection\nLaravel", "Blade / JSON\nTrình duyệt"]))
story.append(P("Ví dụ thống kê số sản phẩm:", "BodyVN"))
story.append(P("Product::count();<br/>Product::where('catalog_status', 'ACTIVE')->count();", "CodeVN"))
story.append(P("Eloquent chuyển biểu thức PHP thành câu SQL gửi tới MySQL. Kết quả được Laravel chuyển thành số, model hoặc collection. Controller có thể truyền collection sang Blade bằng <font name='Consolas'>view(...)</font>, hoặc trả JSON bằng <font name='Consolas'>response()->json(...)</font>.", "BodyVN"))
story.append(callout("Lưu ý về giá demo", "Toàn bộ giá sản phẩm hiện được đặt 2.000 đồng để dễ tạo đơn trong buổi trình diễn. Giá đã lưu trong các đơn hàng cũ vẫn giữ nguyên vì order_items lưu ảnh chụp giá tại thời điểm mua.", AMBER))
story.append(P("Nguồn dữ liệu chính", "H2VN"))
story.append(data_table([
    ["Màn hình", "Bảng/Model chính", "Cách lấy"],
    ["Trang chủ", "categories, products", "Lọc trạng thái ACTIVE, sản phẩm đề xuất, còn hàng và mới nhất."],
    ["Tìm kiếm", "products, brands, tags", "LIKE theo tên, mô tả, SKU, socket, RAM, form factor và quan hệ."],
    ["PC Builder", "products", "Lọc component_type, còn hàng; groupBy loại linh kiện."],
    ["Dashboard", "orders, users, products", "COUNT, SUM và GROUP BY trạng thái."],
    ["Đơn hàng", "orders, order_items, histories", "Eager load user/items; sắp xếp mới nhất."],
], [34 * mm, 51 * mm, 85 * mm], font_small=True))
story.append(PageBreak())

# 4 HOME
story += section_title("04", "Demo 1 - Trang chủ và khám phá sản phẩm", "Thời lượng: 1 phút 30 giây.")
story += screenshot("ui-home.png", "Hình 1. Trang chủ Storefront - dữ liệu sản phẩm và danh mục lấy từ MySQL.", max_h=82 * mm)
story.append(data_table([
    ["Bước", "Thao tác", "Lời nói gợi ý"],
    ["1", "Mở trang chủ.", "Đây là Storefront dành cho khách hàng, được quản lý trong thư mục frontend nhưng dữ liệu do Laravel Backend cung cấp."],
    ["2", "Chỉ vào danh mục/sản phẩm nổi bật.", "Các card không viết cứng; HomeController truy vấn Category và Product có trạng thái ACTIVE."],
    ["3", "Đổi VI/EN nếu cần.", "Locale được lưu trong session và toàn bộ nhãn giao diện được đọc từ lang/messages."],
], [12 * mm, 53 * mm, 105 * mm]))
story.append(P("Luồng lấy dữ liệu", "H2VN"))
story.append(FlowDiagram(["GET /", "HomeController\nindex()", "Eloquent\nCategory + Product", "home.blade.php", "HTML\ntrình duyệt"]))
story.append(P("Backend thực hiện bốn truy vấn chính: 6 danh mục hoạt động kèm số sản phẩm; 4 sản phẩm đề xuất; 8 sản phẩm còn hàng mới nhất; và tối đa 4 sản phẩm đặt trước. Các quan hệ brand/category được eager load để tránh truy vấn lặp N+1.", "BodyVN"))
story.append(P("<b>Kết quả phải quan sát:</b> card sản phẩm có ảnh, tên, thương hiệu, giá demo và trạng thái tồn kho; bố cục responsive không giống một trang CRUD thuần túy.", "BodyVN"))
story.append(PageBreak())

# 5 SEARCH
story += section_title("05", "Demo 2 - Tìm kiếm gợi ý realtime", "Thời lượng: 1 phút.")
story += screenshot("ui-live-search.png", "Hình 2. Dropdown gợi ý realtime theo từ khóa, không cần tải lại trang.", max_h=78 * mm)
story.append(P("Thao tác", "H2VN"))
story.append(bullet("Đặt con trỏ vào thanh tìm kiếm và gõ ít nhất 2 ký tự, ví dụ tên hãng, socket, RAM hoặc SKU."))
story.append(bullet("Dùng phím mũi tên lên/xuống để chọn kết quả; nhấn Enter hoặc bấm vào card gợi ý."))
story.append(bullet("Nhấn 'Xem tất cả' để chuyển sang trang danh sách với bộ lọc từ khóa."))
story.append(P("Lời nói gợi ý", "H2VN"))
story.append(P("“Sau 250 mili giây ngừng gõ, Frontend gọi endpoint GET /api/search?keyword=... bằng fetch. Backend tìm tối đa 6 sản phẩm đang ACTIVE. Kết quả JSON gồm tên, URL, giá, ảnh và thông tin kỹ thuật; JavaScript dựng dropdown ngay tại trình duyệt.”", "QuoteVN"))
story.append(P("Cách lấy dữ liệu", "H2VN"))
story.append(P("$request->merge(['search' => $request->input('keyword'), 'limit' => 6]);<br/>$products = $this->filteredQuery($request)->take(6)->get();", "CodeVN"))
story.append(P("<font name='Consolas'>filteredQuery()</font> tạo truy vấn Eloquent và thêm điều kiện LIKE theo tên VI/EN, mô tả, dòng sản phẩm, SKU, socket, chuẩn RAM, form factor, technical_specs, thương hiệu và tag. Frontend dùng AbortController để hủy request cũ khi người dùng tiếp tục gõ và dùng cache Map để tránh gọi lại cùng một từ khóa.", "BodyVN"))
story.append(FlowDiagram(["Gõ từ khóa", "Debounce\n250 ms", "GET /api/search", "SQL LIKE\n+ relations", "JSON 6 kết quả", "Render\ndropdown"]))
story.append(PageBreak())

# 6 CATALOG & DETAIL
story += section_title("06", "Demo 3 - Danh mục và chi tiết sản phẩm", "Thời lượng: 1 phút 30 giây.")
story += screenshot("ui-products.png", "Hình 3. Danh mục linh kiện với bộ lọc kỹ thuật và phân trang.", max_h=76 * mm)
story.append(data_table([
    ["Thao tác", "Điều cần giải thích"],
    ["Lọc theo component type/socket/RAM/form factor", "Mỗi điều kiện được nối vào Builder; chỉ truy vấn khi request có giá trị."],
    ["Bật chỉ còn hàng", "Thêm điều kiện stock_quantity > 0."],
    ["Sắp xếp giá hoặc bán chạy", "COALESCE(sale_price, price); bán chạy dùng tổng quantity của orderItems."],
    ["Mở chi tiết sản phẩm", "Backend eager load brand, category, images, tags và ghi lượt xem tối đa một lần/30 phút/session."],
    ["Quan sát sản phẩm tương tự", "RecommendationService chấm điểm theo category, brand và thuộc tính tương thích."],
], [60 * mm, 110 * mm]))
story.append(P("Lời nói gợi ý", "H2VN"))
story.append(P("“Bộ lọc không tải toàn bộ sản phẩm về trình duyệt rồi lọc. Backend tạo SQL theo từng tham số, phân trang tối đa 48 bản ghi và giữ lại query string. Điều này phù hợp khi dữ liệu tăng lớn.”", "QuoteVN"))
story.append(P("Luồng trang chi tiết", "H2VN"))
story.append(FlowDiagram(["GET /products/{slug}", "ProductController\nshow()", "Product + relations", "Ghi ProductView", "Recommendation\nService", "Blade / JSON"]))
story.append(callout("Điểm kỹ thuật nên nhấn mạnh", "Lượt xem không lưu IP thô; hệ thống chỉ lưu SHA-256 của IP. Cùng một session không bị tính lại trong vòng 30 phút.", GREEN))
story.append(PageBreak())

# 7 PC BUILDER
story += section_title("07", "Demo 4 - Xây dựng cấu hình PC", "Thời lượng: 2 phút 30 giây - chức năng nổi bật nhất.")
story += screenshot("ui-pc-builder.png", "Hình 4. PC Builder chọn linh kiện và phân tích tương thích.", max_h=78 * mm)
story.append(P("Kịch bản thao tác", "H2VN"))
story.append(data_table([
    ["Bước", "Thao tác", "Kết quả mong đợi"],
    ["1", "Chọn CPU và mainboard cùng socket.", "Không có lỗi socket."],
    ["2", "Chọn RAM đúng chuẩn mainboard.", "Không có lỗi memory type."],
    ["3", "Chọn GPU, case và PSU.", "Hệ thống kiểm tra chiều dài GPU, form factor và wattage."],
    ["4", "Cố ý đổi sang mainboard khác socket.", "Hiển thị cảnh báo không tương thích ngay trong phần phân tích."],
    ["5", "Khôi phục cấu hình hợp lệ và thêm cả bộ vào giỏ.", "7-8 linh kiện được thêm trong một transaction."],
], [11 * mm, 70 * mm, 89 * mm], font_small=True))
story.append(P("Lời nói gợi ý", "H2VN"))
story.append(P("“PC Builder không chỉ cộng giá. PcBuilderService đọc thuộc tính kỹ thuật của từng Product và áp dụng các quy tắc CPU-mainboard, RAM-mainboard, mainboard-case, GPU-case, cooler-CPU và công suất PSU.”", "QuoteVN"))
story.append(P("Các quy tắc lấy dữ liệu", "H2VN"))
story.append(data_table([
    ["Quy tắc", "Trường dữ liệu sử dụng"],
    ["CPU ↔ Mainboard", "products.socket"],
    ["RAM ↔ Mainboard", "products.memory_type"],
    ["Mainboard ↔ Case", "form_factor + technical_specs.supported_form_factors"],
    ["GPU ↔ Case", "length_mm ≤ max_gpu_length_mm"],
    ["Cooler ↔ CPU", "technical_specs.supported_sockets chứa CPU.socket"],
    ["PSU", "wattage ≥ recommended_psu_wattage hoặc TDP CPU + GPU + 150W"],
], [55 * mm, 115 * mm]))
story.append(PageBreak())

# 8 CART CHECKOUT
story += section_title("08", "Demo 5 - Giỏ hàng, checkout và VietQR", "Thời lượng: 2 phút.")
story.append(FlowDiagram(["Giỏ hàng", "Kiểm tra tồn kho", "DB transaction", "Tạo Order + Items", "Trừ tồn kho", "QR / Email / Event"]))
story.append(P("Kịch bản thao tác", "H2VN"))
story.append(bullet("Mở giỏ hàng sau khi thêm cấu hình; thay đổi số lượng để chứng minh tổng tiền được tính từ giá database."))
story.append(bullet("Mở checkout, điền thông tin nhận hàng và chọn BANK_TRANSFER để tạo QR VietQR."))
story.append(bullet("Đặt hàng, ghi lại mã đơn; mở chi tiết đơn và chỉ vào số tiền/nội dung chuyển khoản riêng."))
story.append(P("Lời nói gợi ý", "H2VN"))
story.append(P("“CheckoutService không tin giá gửi từ trình duyệt. Backend khóa các dòng Product bằng lockForUpdate, đọc current_price trực tiếp từ database, kiểm tra tồn kho và tạo Order trong một transaction. Nếu có lỗi, toàn bộ thao tác được rollback.”", "QuoteVN"))
story.append(P("Dữ liệu được ghi", "H2VN"))
story.append(data_table([
    ["Bảng", "Dữ liệu"],
    ["orders", "Mã đơn, user, tổng tiền, phương thức/trạng thái thanh toán, trạng thái đơn, địa chỉ giao hàng."],
    ["order_items", "product_id, tên VI/EN, SKU, unit_price, quantity và line_total tại thời điểm mua."],
    ["order_status_histories", "Trạng thái cũ/mới, người thay đổi và thời điểm."],
    ["products", "Giảm stock_quantity theo số lượng đặt."],
    ["cart_items", "Xóa sau khi transaction tạo đơn thành công."],
], [48 * mm, 122 * mm]))
story.append(P("Cách tạo QR", "H2VN"))
story.append(P("VietQrService ghép bank_id, account_no và template thành URL ảnh VietQR; query string chứa <b>amount</b>, <b>addInfo</b> và <b>accountName</b>. Nội dung chuyển khoản có dạng <font name='Consolas'>ELITEPC {mã đơn}</font>. Hệ thống hiện dùng xác nhận thanh toán thủ công ở Admin, chưa có webhook ngân hàng.", "BodyVN"))
story.append(callout("Bảo mật khi trình chiếu", "Chỉ cho thấy QR và phần cuối số tài khoản nếu cần. Không mở .env. Trong tài liệu này không lưu số tài khoản nhận tiền.", RED))
story.append(PageBreak())

# 9 REALTIME
story += section_title("09", "Demo 6 - Cập nhật đơn hàng theo thời gian thực", "Thời lượng: 2 phút. Cần mở hai cửa sổ trình duyệt.")
story.append(data_table([
    ["Cửa sổ A - Khách hàng", "Cửa sổ B - Quản trị"],
    ["Đăng nhập customer; giữ trang chi tiết đơn vừa tạo.", "Đăng nhập admin; giữ Dashboard hoặc Danh sách đơn hàng."],
    ["Quan sát timeline và status pill.", "Quan sát đơn mới tự xuất hiện và toast thông báo."],
    ["Không tải lại trang.", "Mở đơn, đổi PENDING → CONFIRMED/PROCESSING."],
    ["Status và timeline tự cập nhật.", "Danh sách và dashboard nhận trạng thái mới."],
], [85 * mm, 85 * mm]))
story.append(P("Luồng kỹ thuật", "H2VN"))
story.append(FlowDiagram(["Checkout / Admin\nupdate", "Dispatch Event\nafter commit", "Queue worker", "Laravel Reverb\nWebSocket", "Laravel Echo", "DOM cập nhật"]))
story.append(P("Lời nói gợi ý", "H2VN"))
story.append(P("“Sau khi transaction hoàn tất, Backend dispatch OrderCreated lên private channel admins. Khi Admin đổi trạng thái, OrderStatusUpdated được phát lên cả orders.{id} và admins. Laravel Echo ở Frontend lắng nghe event và cập nhật DOM, nên người dùng không cần F5.”", "QuoteVN"))
story.append(P("Phân quyền channel", "H2VN"))
story.append(bullet("Kênh <font name='Consolas'>private-admins</font>: chỉ user có role ADMIN được xác thực."))
story.append(bullet("Kênh <font name='Consolas'>private-orders.{id}</font>: chỉ chủ đơn hoặc Admin được tham gia."))
story.append(bullet("Endpoint <font name='Consolas'>/broadcasting/auth</font> dùng session hiện tại để xác nhận quyền."))
story.append(P("Bốn tiến trình phải hoạt động", "H2VN"))
story.append(data_table([
    ["Tiến trình", "Vai trò"],
    ["php artisan serve", "Phục vụ HTTP."],
    ["php artisan queue:listen", "Nhận job/event broadcast từ database queue."],
    ["php artisan reverb:start", "WebSocket server chuyển event tới trình duyệt."],
    ["npm --prefix ../frontend run dev", "Vite và JavaScript Laravel Echo."],
], [70 * mm, 100 * mm]))
story.append(PageBreak())

# 10 ADMIN DASHBOARD
story += section_title("10", "Demo 7 - Dashboard và quản lý đơn hàng", "Thời lượng: 2 phút.")
story += screenshot("ui-admin-dashboard.png", "Hình 5. Dashboard Admin tổng hợp dữ liệu trực tiếp từ database.", max_h=73 * mm)
story.append(P("Cách Dashboard lấy dữ liệu", "H2VN"))
story.append(data_table([
    ["Chỉ số", "Truy vấn Eloquent/SQL"],
    ["Doanh thu", "Order::where('status', 'COMPLETED')->sum('total')"],
    ["Tổng đơn", "Order::count()"],
    ["Khách hàng", "User::whereRaw('UPPER(role) = ?', ['CUSTOMER'])->count()"],
    ["Sản phẩm hoạt động", "Product::where('catalog_status', 'ACTIVE')->count()"],
    ["Đơn gần đây", "Order::with('user')->latest()->take(8)->get()"],
    ["Biểu đồ trạng thái", "SELECT status, COUNT(*) ... GROUP BY status"],
], [50 * mm, 120 * mm], font_small=True))
story.append(P("Lời nói gợi ý", "H2VN"))
story.append(P("“Dashboard không dùng số cố định. Mỗi lần tải trang, DashboardController tổng hợp dữ liệu từ orders, users và products. Đơn mới sau đó được chèn realtime vào đầu bảng bằng event OrderCreated.”", "QuoteVN"))
story.append(P("Thao tác quản trị", "H2VN"))
story.append(bullet("Mở danh sách đơn, tìm theo mã/email, lọc trạng thái và mở chi tiết."))
story.append(bullet("Cập nhật trạng thái theo chuỗi hợp lệ; trạng thái được ghi vào lịch sử và phát realtime."))
story.append(bullet("Nếu là BANK_TRANSFER, cập nhật payment_status sang PAID sau khi kiểm tra giao dịch."))
story.append(PageBreak())

# 11 ADMIN ORDERS & CRM
story += section_title("11", "Demo 8 - Đơn hàng, khách hàng 360 và automation", "Phần mở rộng nếu còn thời gian: 1-2 phút.")
story += screenshot("ui-admin-orders.png", "Hình 6. Danh sách đơn hàng Admin có tìm kiếm, lọc và cập nhật realtime.", max_h=69 * mm)
story.append(data_table([
    ["Chức năng", "Luồng dữ liệu"],
    ["Danh sách đơn", "Admin OrderController eager load user, lọc search/status, latest và paginate."],
    ["Customer 360", "Kết hợp User, orders, loyalty points và lịch sử giao dịch điểm."],
    ["RFM/segment", "CRMService tính recency, frequency, monetary từ lịch sử đơn hoàn tất."],
    ["Giỏ hàng bỏ quên", "MarketingAutomationService tìm cart cũ, kiểm tra log chống gửi trùng rồi gửi email."],
    ["Automation log", "MarketingAutomationLog lưu loại chiến dịch, trạng thái, người nhận và thời gian."],
], [45 * mm, 125 * mm]))
story.append(P("Lời nói gợi ý", "H2VN"))
story.append(P("“Phần CRM tận dụng dữ liệu giao dịch đã có thay vì tạo một hệ thống tách rời. Từ đơn hàng hoàn tất, hệ thống có thể tính mức chi tiêu, tần suất và thời gian mua gần nhất để phân nhóm khách hàng.”", "QuoteVN"))
story.append(P("Lệnh scheduler", "H2VN"))
story.append(P("cd G:\\HK3-2026\\CT216H\\hobby-model-ecommerce\\backend<br/>php artisan schedule:work", "CodeVN"))
story.append(P("Scheduler phù hợp cho reminder chạy theo lịch. Nút chạy thủ công ở Admin dùng cho demo và gọi cùng MarketingAutomationService, nên không nhân đôi nghiệp vụ.", "BodyVN"))
story.append(PageBreak())

# 12 END-TO-END FLOW
story += section_title("12", "Luồng hoạt động tổng thể", "Từ thao tác người dùng đến dữ liệu hiển thị và cập nhật realtime.")
story.append(P("Luồng đọc dữ liệu", "H2VN"))
story.append(FlowDiagram(["Trình duyệt\nGET", "Route", "Controller", "Service\n(nếu cần)", "Eloquent", "MySQL", "Blade / JSON"]))
story.append(P("Ví dụ GET /products: Route gọi ProductController@index → filteredQuery tạo Builder → MySQL trả bản ghi và quan hệ → Laravel paginate → Controller truyền sang products/index.blade.php → Browser nhận HTML.", "BodyVN"))
story.append(P("Luồng ghi dữ liệu", "H2VN"))
story.append(FlowDiagram(["Form / fetch\nPOST", "CSRF + Auth", "Validation", "Service", "DB transaction", "Event / Email", "Redirect / JSON"]))
story.append(P("Ví dụ checkout: request được xác thực user → CheckoutController validate shipping → CheckoutService khóa tồn kho và tạo Order → commit → dispatch OrderCreated và gửi email → trả trang chi tiết/JSON.", "BodyVN"))
story.append(P("Bản đồ trách nhiệm", "H2VN"))
story.append(data_table([
    ["Lớp", "Trách nhiệm", "Không nên làm"],
    ["Route", "Ánh xạ URL, middleware, tên route.", "Không viết nghiệp vụ dài."],
    ["Controller", "Nhận request, validate/ủy quyền, gọi service, trả response.", "Không tự xử lý transaction phức tạp."],
    ["Service", "Checkout, PC Builder, CRM, recommendation, email.", "Không phụ thuộc trực tiếp vào giao diện."],
    ["Model/Eloquent", "Quan hệ, casts, scope và truy vấn database.", "Không trả HTML."],
    ["Blade/JavaScript", "Hiển thị, tương tác, fetch và realtime DOM.", "Không quyết định giá/tồn kho cuối cùng."],
], [30 * mm, 74 * mm, 66 * mm]))
story.append(callout("Điểm trả lời phản biện", "Frontend chỉ hiển thị và gửi yêu cầu. Backend mới là nguồn sự thật: giá, tồn kho, quyền truy cập, trạng thái đơn và tương thích đều được kiểm tra lại phía server.", GREEN))
story.append(PageBreak())

# 13 DATABASE MAP
story += section_title("13", "Cách lấy dữ liệu theo từng chức năng", "Bảng tra nhanh khi giảng viên hỏi 'dữ liệu này đến từ đâu?'.")
story.append(data_table([
    ["Chức năng", "Route/Controller", "Model/bảng", "Kiểu truy vấn"],
    ["Trang chủ", "GET / - HomeController", "Category, Product", "where, withCount, take, latest"],
    ["Danh mục", "GET /products - ProductController", "Product, Category, Brand, Tag", "whereHas, paginate, orderBy"],
    ["Live search", "GET /api/search", "Product + Brand/Tag", "LIKE đa trường, take(6)"],
    ["Chi tiết", "GET /products/{slug}", "Product + relations, ProductView", "firstOrFail, eager load, insert view"],
    ["PC Builder", "GET /pc-builder", "Product", "whereIn component_type, groupBy"],
    ["Giỏ hàng", "GET/POST /cart", "Cart, CartItem, Product", "firstOrCreate, relation CRUD"],
    ["Checkout", "POST /checkout", "Order, OrderItem, Product", "transaction, lockForUpdate"],
    ["Dashboard", "GET /admin", "Order, User, Product", "count, sum, groupBy"],
    ["Đơn hàng", "GET /admin/orders", "Order + User", "filter, latest, paginate"],
    ["Realtime", "broadcasting/auth + channels", "Order/User session", "private channel authorization"],
], [32 * mm, 47 * mm, 45 * mm, 46 * mm], font_small=True))
story.append(P("Mẫu giải thích khi được hỏi", "H2VN"))
story.append(P("“Dữ liệu này không nằm trong JavaScript. Browser gửi request đến route; Controller sử dụng Eloquent để truy vấn MySQL. Nếu là nghiệp vụ phức tạp, Controller gọi Service. Kết quả được trả về Blade hoặc JSON. Với realtime, dữ liệu mới được gửi tiếp qua Reverb sau khi database commit.”", "QuoteVN"))
story.append(P("Tại sao dùng eager loading?", "H2VN"))
story.append(P("Các truy vấn như <font name='Consolas'>Product::with(['brand','category'])</font> và <font name='Consolas'>Order::with('user')</font> tải quan hệ theo nhóm. Điều này tránh mỗi card/hàng trong bảng lại phát sinh một truy vấn riêng - hiện tượng N+1.", "BodyVN"))
story.append(P("Tại sao lưu snapshot vào order_items?", "H2VN"))
story.append(P("Tên, SKU và unit_price được sao chép khi tạo đơn. Vì vậy, nếu Admin đổi tên hoặc giá sản phẩm sau này, hóa đơn cũ vẫn phản ánh đúng giao dịch tại thời điểm mua.", "BodyVN"))
story.append(PageBreak())

# 14 TIMELINE SCRIPT
story += section_title("14", "Kịch bản lời thoại 12-15 phút", "Có thể in riêng trang này và đặt cạnh máy khi trình bày.")
story.append(data_table([
    ["Mốc", "Màn hình", "Lời thoại rút gọn"],
    ["0:00", "Trang chủ", "ELITE PC là hệ thống bán linh kiện có PC Builder, realtime, VietQR và CRM; mã nguồn đã chia frontend/backend."],
    ["0:45", "Tìm kiếm", "Gõ từ khóa: Frontend debounce 250 ms, gọi API; Backend tìm đa trường và trả tối đa 6 kết quả JSON."],
    ["1:45", "Danh mục", "Bộ lọc chạy tại Backend, có phân trang và eager loading; không tải toàn bộ dữ liệu về trình duyệt."],
    ["3:00", "PC Builder", "Chọn cấu hình đúng, sau đó cố ý tạo một lỗi socket để chứng minh rule tương thích."],
    ["5:30", "Giỏ/checkout", "Giá và tồn kho được đọc lại từ DB trong transaction; tạo order_items snapshot và trừ kho."],
    ["7:30", "VietQR", "QR mang số tiền và nội dung mã đơn; xác nhận thanh toán hiện là thủ công."],
    ["8:30", "Admin Dashboard", "Chỉ số là count/sum/groupBy từ database; đơn mới xuất hiện không cần tải lại."],
    ["10:00", "Admin Order", "Đổi trạng thái đơn; event phát qua queue và Reverb."],
    ["11:00", "Trang đơn khách", "Status/timeline tự đổi nhờ Laravel Echo trên private channel."],
    ["12:00", "Kết luận", "Hệ thống hoàn chỉnh từ khám phá sản phẩm đến xử lý đơn, có kiểm thử 21/21."],
], [16 * mm, 35 * mm, 119 * mm], font_small=True))
story.append(P("Câu kết đề xuất", "H2VN"))
story.append(P("“Qua phần demo, hệ thống đã thể hiện đầy đủ vòng đời của một đơn thương mại điện tử: tìm sản phẩm, kiểm tra tương thích, tạo giỏ, checkout an toàn, thanh toán QR, quản trị và cập nhật trạng thái theo thời gian thực. Dữ liệu đều được lấy từ MySQL qua Eloquent, không phải dữ liệu giả viết cứng trên giao diện.”", "QuoteVN"))
story.append(callout("Nếu demo bị chậm", "Bỏ phần CRM/automation, nhưng không bỏ PC Builder, checkout và realtime vì đây là ba điểm khác biệt chính của đề tài.", AMBER))
story.append(PageBreak())

# 15 TROUBLESHOOTING
story += section_title("15", "Xử lý sự cố trong buổi demo", "Checklist ngắn, ưu tiên khôi phục nhanh thay vì sửa mã trực tiếp.")
story.append(data_table([
    ["Hiện tượng", "Nguyên nhân thường gặp", "Cách xử lý"],
    ["Không mở được web", "Sai thư mục chạy hoặc port 8000 bị chiếm.", "cd backend; php artisan serve. Kiểm tra terminal báo Server running."],
    ["CSS/JS cũ", "Vite chưa chạy hoặc cache cũ.", "php artisan optimize:clear; ở frontend chạy npm run dev."],
    ["Realtime không cập nhật", "Queue/Reverb/Vite chưa chạy hoặc sai REVERB_*.", "Dùng composer run dev; kiểm tra đủ server, queue, reverb, vite."],
    ["Không có dữ liệu", "MySQL chưa bật/sai DB_* hoặc chưa seed.", "Bật MySQL XAMPP; kiểm tra .env; php artisan migrate --seed (chỉ khi được phép reset demo)."],
    ["QR không hiện", "VIETQR_ENABLED=false hoặc thiếu cấu hình.", "Kiểm tra 3 biến bank_id/account_no/account_name mà không chiếu bí mật."],
    ["Admin bị 403", "Đăng nhập user CUSTOMER.", "Đăng xuất và dùng tài khoản role ADMIN."],
], [43 * mm, 58 * mm, 69 * mm], font_small=True))
story.append(P("Các lệnh kiểm tra an toàn", "H2VN"))
story.append(P("cd G:\\HK3-2026\\CT216H\\hobby-model-ecommerce\\backend<br/>php artisan about<br/>php artisan route:list --except-vendor<br/>php artisan test --compact<br/>npm --prefix ../frontend run build", "CodeVN"))
story.append(P("Không chạy các lệnh xóa dữ liệu như <font name='Consolas'>migrate:fresh</font> ngay trước buổi bảo vệ nếu chưa có bản sao. Lệnh này xóa toàn bộ bảng rồi tạo lại.", "BodyVN"))
story.append(P("Các lệnh lạ thường gặp", "H2VN"))
story.append(data_table([
    ["Lệnh", "Ý nghĩa"],
    ["php artisan optimize:clear", "Xóa cache config, route, event và view của Laravel."],
    ["php artisan queue:listen --tries=1 --timeout=0", "Lắng nghe database queue; job lỗi không thử lại quá một lần; không đặt giới hạn thời gian job."],
    ["php artisan reverb:start", "Khởi động WebSocket server Laravel Reverb."],
    ["npm --prefix ../frontend run dev", "Chạy script npm trong thư mục frontend dù terminal đang đứng ở backend."],
    ["npx/npm exec concurrently", "Chạy nhiều tiến trình cùng lúc và gắn nhãn output."],
], [69 * mm, 101 * mm]))
story.append(PageBreak())

# 16 Q&A
story += section_title("16", "Câu hỏi phản biện và câu trả lời ngắn", "Chuẩn bị trước giúp phần bảo vệ tự tin và nhất quán.")
qa = [
    ("Frontend và Backend đã tách chưa?", "Đã tách vật lý thành frontend/ và backend/. Frontend chứa Blade/Vite/public; Backend chứa Laravel/API/database. Hai phần vẫn chạy chung một ứng dụng để giữ xác thực session và triển khai đơn giản."),
    ("Tại sao không dùng React/Vue?", "Phạm vi niên luận tập trung nghiệp vụ thương mại điện tử và tương thích PC. Blade giảm độ phức tạp triển khai nhưng mã JavaScript và asset vẫn được tách bundle Storefront/Admin."),
    ("Dữ liệu lấy từ đâu?", "Từ MySQL qua Eloquent. Controller/Service truy vấn Model, sau đó trả Blade hoặc JSON. Dashboard dùng COUNT/SUM/GROUP BY; tìm kiếm dùng LIKE và quan hệ."),
    ("Làm sao chống sửa giá ở trình duyệt?", "CheckoutService bỏ qua giá từ client, đọc current_price từ Product trong database và dùng lockForUpdate trong transaction."),
    ("Realtime có an toàn không?", "Event dùng private channel. Laravel xác thực session và kiểm tra chủ đơn/Admin tại broadcasting/auth trước khi cho subscribe."),
    ("QR đã tự xác nhận chưa?", "Chưa. VietQR hiện tạo mã chuyển khoản đúng số tiền/nội dung; Admin xác nhận thủ công. Webhook ngân hàng là hướng phát triển tiếp theo."),
    ("Nếu đổi giá sản phẩm, đơn cũ có đổi không?", "Không. order_items lưu snapshot tên, SKU và unit_price khi checkout."),
    ("Đã kiểm thử gì?", "21 feature/unit test, 128 assertions: auth, catalog, PC Builder, checkout, ownership, realtime broadcasting, CRM automation, seeder và VietQR."),
]
for q, a in qa:
    story.append(KeepTogether([P(q, "H3VN"), P(a, "BodyVN")]))
story.append(Spacer(1, 4 * mm))
story.append(callout("Thông điệp chốt", "Giá trị chính của đề tài không chỉ là CRUD sản phẩm. Hệ thống kết hợp quy tắc tương thích PC, transaction checkout, dữ liệu CRM, thanh toán QR và realtime trong một luồng nghiệp vụ thống nhất.", BLUE))
story.append(PageBreak())

# 17 FINAL CHECKLIST
story += section_title("17", "Checklist trước khi bắt đầu trình bày", "Đánh dấu từng mục trong 10 phút chuẩn bị cuối.")
check_rows = [
    ["□", "MySQL đang chạy và trang chủ mở được."],
    ["□", "Terminal composer run dev hiển thị đủ server, queue, reverb và vite."],
    ["□", "Cửa sổ khách hàng đã đăng nhập customer."],
    ["□", "Cửa sổ quản trị đã đăng nhập admin."],
    ["□", "Có ít nhất một cấu hình PC hợp lệ và một ví dụ không tương thích."],
    ["□", "Giỏ hàng có sản phẩm; thông tin shipping demo đã chuẩn bị."],
    ["□", "VietQR đã cấu hình nhưng .env không mở trên màn hình trình chiếu."],
    ["□", "Admin Dashboard và trang đơn khách cùng mở để demo realtime."],
    ["□", "Đã chạy php artisan test --compact và ghi nhận 21 passed."],
    ["□", "Có tài liệu PDF này làm phương án dự phòng khi mạng/realtime gặp sự cố."],
]
story.append(data_table(check_rows, [13 * mm, 157 * mm], header=False))
story.append(Spacer(1, 8 * mm))
story.append(P("Kết quả xác nhận tại thời điểm tạo PDF", "H2VN"))
story.append(data_table([
    ["Hạng mục", "Kết quả"],
    ["Laravel", "12.63.0 / PHP 8.2.12"],
    ["Route ứng dụng", "98"],
    ["Kiểm thử", "21 passed - 128 assertions"],
    ["Dữ liệu", "13 users, 24 products, 27 orders, 28 order_items"],
    ["Frontend build", "Vite build thành công"],
    ["Cấu trúc", "frontend/ và backend/ hoạt động"],
], [70 * mm, 100 * mm]))
story.append(Spacer(1, 12 * mm))
story.append(P("CHÚC BẠN DEMO TỰ TIN VÀ MẠCH LẠC", "TitleVN"))
story.append(Spacer(1, 5 * mm))
story.append(P("Hãy ưu tiên chứng minh luồng dữ liệu thật và kết quả quan sát được, sau đó mới đi sâu vào chi tiết mã nguồn.", "SubtitleVN"))

doc.build(story)
print(OUT)
