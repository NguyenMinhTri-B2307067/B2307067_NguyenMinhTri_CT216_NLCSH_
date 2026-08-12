from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Image, Flowable, HRFlowable, KeepTogether
)
from PIL import Image as PILImage

ROOT = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce")
OUT = ROOT / "output" / "pdf" / "kich-ban-demo-he-thong-elite-pc.pdf"
ASSETS = ROOT / "tmp" / "report-doc"

pdfmetrics.registerFont(TTFont("Arial", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Italic", r"C:\Windows\Fonts\ariali.ttf"))
pdfmetrics.registerFont(TTFont("Consolas", r"C:\Windows\Fonts\consola.ttf"))

W, H = A4
NAVY = colors.HexColor("#0F172A")
BLUE = colors.HexColor("#2563EB")
CYAN = colors.HexColor("#0891B2")
GREEN = colors.HexColor("#059669")
AMBER = colors.HexColor("#D97706")
RED = colors.HexColor("#DC2626")
SLATE = colors.HexColor("#475569")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#D7E2EE")
WHITE = colors.white

s = getSampleStyleSheet()
s.add(ParagraphStyle(name="BodyVN", fontName="Arial", fontSize=9.7, leading=14, textColor=NAVY, spaceAfter=5))
s.add(ParagraphStyle(name="SmallVN", fontName="Arial", fontSize=7.8, leading=10.6, textColor=SLATE))
s.add(ParagraphStyle(name="TitleVN", fontName="Arial-Bold", fontSize=25, leading=30, textColor=NAVY, alignment=TA_CENTER))
s.add(ParagraphStyle(name="SubVN", fontName="Arial", fontSize=11.3, leading=15, textColor=SLATE, alignment=TA_CENTER))
s.add(ParagraphStyle(name="H1VN", fontName="Arial-Bold", fontSize=18, leading=22, textColor=NAVY, spaceAfter=8))
s.add(ParagraphStyle(name="H2VN", fontName="Arial-Bold", fontSize=12, leading=15, textColor=NAVY, spaceBefore=6, spaceAfter=4))
s.add(ParagraphStyle(name="H3VN", fontName="Arial-Bold", fontSize=9.5, leading=12, textColor=BLUE, spaceBefore=3, spaceAfter=2))
s.add(ParagraphStyle(name="TableHeadVN", fontName="Arial-Bold", fontSize=7.8, leading=9.8, textColor=WHITE))
s.add(ParagraphStyle(name="TableVN", fontName="Arial", fontSize=7.6, leading=10, textColor=NAVY))
s.add(ParagraphStyle(name="TableSmallVN", fontName="Arial", fontSize=6.9, leading=8.7, textColor=NAVY))
s.add(ParagraphStyle(name="QuoteVN", fontName="Arial-Italic", fontSize=9.6, leading=14, textColor=NAVY, leftIndent=8, rightIndent=8, borderColor=BLUE, borderLeftWidth=2.5, borderPadding=7, backColor=colors.HexColor("#EFF6FF"), spaceBefore=4, spaceAfter=7))
s.add(ParagraphStyle(name="CodeVN", fontName="Consolas", fontSize=7.4, leading=10.4, textColor=colors.HexColor("#E2E8F0"), backColor=NAVY, borderPadding=7, spaceBefore=4, spaceAfter=6))
s.add(ParagraphStyle(name="CaptionVN", fontName="Arial-Italic", fontSize=7.5, leading=10, textColor=MUTED, alignment=TA_CENTER, spaceBefore=3, spaceAfter=5))


def P(text, style="BodyVN"):
    return Paragraph(text, s[style])


def table(rows, widths, small=False, header=True):
    out = []
    for i, row in enumerate(rows):
        st = "TableHeadVN" if header and i == 0 else ("TableSmallVN" if small else "TableVN")
        out.append([x if isinstance(x, Flowable) else P(str(x), st) for x in row])
    t = Table(out, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), .45, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
    for i in range(1 if header else 0, len(rows)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F8FAFC")))
    t.setStyle(TableStyle(cmds))
    return t


def bullet(text, tone=BLUE):
    return Table([[P("●", "SmallVN"), P(text)]], colWidths=[5 * mm, 165 * mm], style=TableStyle([
        ("TEXTCOLOR", (0, 0), (0, 0), tone),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))


def callout(title, body, tone=BLUE):
    t = Table([[P(title, "H3VN")], [P(body, "SmallVN")]], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ("BOX", (0, 0), (-1, -1), .6, LINE),
        ("LINEBEFORE", (0, 0), (0, -1), 4, tone),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def shot(name, caption, max_h=78 * mm):
    path = ASSETS / name
    with PILImage.open(path) as im:
        iw, ih = im.size
    scale = min((166 * mm) / iw, max_h / ih)
    img = Image(str(path), width=iw * scale, height=ih * scale)
    frame = Table([[img]], colWidths=[iw * scale + 4 * mm], hAlign="CENTER")
    frame.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), .7, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 2 * mm),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2 * mm),
        ("TOPPADDING", (0, 0), (-1, -1), 2 * mm),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2 * mm),
    ]))
    return [frame, P(caption, "CaptionVN")]


class Flow(Flowable):
    def __init__(self, labels, width=170 * mm, height=31 * mm):
        super().__init__()
        self.labels = labels
        self.width = width
        self.height = height

    def draw(self):
        palette = [BLUE, CYAN, GREEN, AMBER, NAVY]
        n = len(self.labels)
        gap = 4 * mm
        bw = (self.width - gap * (n - 1)) / n
        bh = 17 * mm
        y = 7 * mm
        for i, label in enumerate(self.labels):
            x = i * (bw + gap)
            tone = palette[i % len(palette)]
            self.canv.setFillColor(colors.Color(tone.red, tone.green, tone.blue, alpha=.08))
            self.canv.setStrokeColor(tone)
            self.canv.roundRect(x, y, bw, bh, 3 * mm, fill=1, stroke=1)
            self.canv.setFillColor(NAVY)
            self.canv.setFont("Arial-Bold", 7.1)
            lines = label.split("\n")
            yy = y + bh / 2 + (len(lines) - 1) * 4
            for j, line in enumerate(lines):
                self.canv.drawCentredString(x + bw / 2, yy - j * 9, line)
            if i < n - 1:
                ax = x + bw + 1 * mm
                ay = y + bh / 2
                self.canv.setStrokeColor(MUTED)
                self.canv.line(ax, ay, ax + gap - 2 * mm, ay)
                self.canv.line(ax + gap - 3 * mm, ay + 1.2 * mm, ax + gap - 2 * mm, ay)
                self.canv.line(ax + gap - 3 * mm, ay - 1.2 * mm, ax + gap - 2 * mm, ay)


def heading(no, title, subtitle=""):
    items = [P(f"{no}  {title}", "H1VN")]
    if subtitle:
        items.append(P(subtitle, "SmallVN"))
    items.append(HRFlowable(width="100%", thickness=1, color=LINE, spaceBefore=3, spaceAfter=9))
    return items


def page_decor(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setStrokeColor(LINE)
        canvas.line(20 * mm, H - 15 * mm, W - 20 * mm, H - 15 * mm)
        canvas.setFont("Arial-Bold", 7.4)
        canvas.setFillColor(NAVY)
        canvas.drawString(20 * mm, H - 11.5 * mm, "ELITE PC - KỊCH BẢN DEMO 6-7 PHÚT")
        canvas.setFont("Arial", 7.2)
        canvas.setFillColor(MUTED)
        canvas.drawRightString(W - 20 * mm, H - 11.5 * mm, "Niên luận cơ sở | 12/08/2026")
        canvas.line(20 * mm, 14 * mm, W - 20 * mm, 14 * mm)
        canvas.drawString(20 * mm, 9.5 * mm, "Nguồn dữ liệu: MySQL qua Laravel Eloquent | Cấu trúc frontend/ + backend/")
        canvas.drawRightString(W - 20 * mm, 9.5 * mm, f"Trang {doc.page}")
    canvas.restoreState()


doc = BaseDocTemplate(
    str(OUT), pagesize=A4,
    leftMargin=20 * mm, rightMargin=20 * mm,
    topMargin=20 * mm, bottomMargin=18 * mm,
    title="Kịch bản demo ELITE PC trong 6-7 phút",
    author="Nguyễn Minh Trí",
    subject="Kịch bản demo ngắn, luồng hoạt động và cách lấy dữ liệu",
)
doc.addPageTemplates([PageTemplate(id="main", frames=Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height), onPage=page_decor)])
story = []

# 1 - Cover
story += [Spacer(1, 25 * mm), P("TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", "SubVN"), Spacer(1, 15 * mm)]
badge = Table([[P("KỊCH BẢN DEMO RÚT GỌN", "TableHeadVN")]], colWidths=[68 * mm], hAlign="CENTER")
badge.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), BLUE), ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
story += [badge, Spacer(1, 13 * mm), P("DEMO HỆ THỐNG<br/>THƯƠNG MẠI ĐIỆN TỬ LINH KIỆN PC", "TitleVN"), Spacer(1, 6 * mm)]
story.append(P("ELITE PC - PC Builder, VietQR và cập nhật thời gian thực", "SubVN"))
story.append(Spacer(1, 18 * mm))
stats = Table([
    [P("6:30", "H1VN"), P("4", "H1VN"), P("21/21", "H1VN")],
    [P("Thời lượng", "SmallVN"), P("Điểm demo chính", "SmallVN"), P("Bài kiểm thử đạt", "SmallVN")],
], colWidths=[56.6 * mm] * 3)
stats.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("GRID", (0, 0), (-1, -1), .5, LINE), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")), ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]))
story += [stats, Spacer(1, 28 * mm), P("Sinh viên thực hiện: Nguyễn Minh Trí", "SubVN"), P("Ngày cập nhật: 12/08/2026", "SubVN"), Spacer(1, 22 * mm)]
story.append(P("Mục tiêu: chứng minh nhanh bốn giá trị nổi bật - tìm kiếm, PC Builder, checkout an toàn và realtime.", "QuoteVN"))
story.append(PageBreak())

# 2 - Preparation
story += heading("01", "Chuẩn bị trong 2 phút trước khi demo", "Chỉ cần một terminal và hai cửa sổ trình duyệt.")
story.append(P("Khởi động", "H2VN"))
story.append(P("cd G:\\HK3-2026\\CT216H\\hobby-model-ecommerce\\backend<br/>php artisan optimize:clear<br/>composer run dev", "CodeVN"))
story.append(P("<font name='Consolas'>composer run dev</font> chạy đồng thời Laravel server, queue worker, Reverb WebSocket và Vite Frontend. Không cần mở thêm terminal nếu cả bốn nhãn đều đang hoạt động.", "BodyVN"))
story.append(P("Chuẩn bị hai cửa sổ", "H2VN"))
story.append(table([
    ["Cửa sổ khách hàng", "Cửa sổ quản trị"],
    ["Đăng nhập customer; mở trang chủ/PC Builder.", "Đăng nhập admin; mở Dashboard."],
    ["Sau checkout, giữ trang chi tiết đơn.", "Mở đơn mới và chuẩn bị đổi trạng thái."],
], [85 * mm, 85 * mm]))
story.append(P("Checklist bắt buộc", "H2VN"))
for item in [
    "MySQL XAMPP đang chạy; trang chủ mở tại http://127.0.0.1:8000.",
    "Có một bộ linh kiện PC hợp lệ để chọn nhanh.",
    "VietQR đã cấu hình nhưng không mở tệp .env khi trình chiếu.",
    "Admin Dashboard và trang đơn khách sẵn sàng cho bước realtime.",
]:
    story.append(bullet(item))
story.append(Spacer(1, 5 * mm))
story.append(callout("Phương án dự phòng", "Nếu realtime gặp lỗi, tiếp tục giải thích luồng bằng sơ đồ trong PDF và cho xem kết quả kiểm thử 21 passed - 128 assertions.", AMBER))
story.append(PageBreak())

# 3 - Timeline
story += heading("02", "Timeline chính xác 6 phút 30 giây", "Không demo CRM/automation trong phần chính; chỉ trả lời nếu được hỏi.")
timeline = [
    ["Mốc", "Thời lượng", "Nội dung", "Mục tiêu chứng minh"],
    ["0:00-0:30", "30 giây", "Giới thiệu", "Bài toán và bốn tính năng nổi bật."],
    ["0:30-1:15", "45 giây", "Tìm kiếm", "Frontend gọi API, Backend lấy dữ liệu thật."],
    ["1:15-2:45", "90 giây", "PC Builder", "Quy tắc tương thích chuyên biệt."],
    ["2:45-4:00", "75 giây", "Checkout + VietQR", "Transaction, giá/tồn kho từ DB, QR theo đơn."],
    ["4:00-5:45", "105 giây", "Admin + realtime", "Đơn mới và trạng thái cập nhật không cần F5."],
    ["5:45-6:30", "45 giây", "Luồng dữ liệu + kết luận", "Route-Controller-Service-Eloquent-MySQL."],
]
story.append(table(timeline, [26 * mm, 25 * mm, 46 * mm, 73 * mm]))
story.append(Spacer(1, 6 * mm))
story.append(P("Câu mở đầu 30 giây", "H2VN"))
story.append(P("“ELITE PC là hệ thống thương mại điện tử bán linh kiện máy tính. Ngoài các chức năng mua hàng cơ bản, hệ thống có tìm kiếm gợi ý realtime, PC Builder kiểm tra tương thích, thanh toán VietQR và cập nhật đơn bằng Laravel Reverb. Mã nguồn được quản lý riêng trong hai thư mục frontend và backend.”", "QuoteVN"))
story.append(P("Nguyên tắc giữ đúng giờ", "H2VN"))
story.append(bullet("Không đăng ký tài khoản mới trong lúc demo; dùng tài khoản chuẩn bị sẵn."))
story.append(bullet("Không mở mọi bộ lọc hoặc mọi trang Admin; mỗi chức năng chỉ thực hiện một thao tác chứng minh."))
story.append(bullet("Nếu một bước chậm quá 10 giây, chuyển ngay sang bước kế tiếp và giải thích bằng sơ đồ."))
story.append(PageBreak())

# 4 - Search
story += heading("03", "0:30-1:15 - Tìm kiếm gợi ý realtime", "Thao tác duy nhất: gõ một từ khóa và mở kết quả.")
story += shot("ui-live-search.png", "Hình 1. Dropdown tìm kiếm theo keyword, không tải lại trang.", 80 * mm)
story.append(P("Thao tác", "H2VN"))
story.append(bullet("Gõ tên hãng, socket hoặc chuẩn RAM vào thanh tìm kiếm; chọn một gợi ý."))
story.append(P("Lời thoại 25 giây", "H2VN"))
story.append(P("“Sau 250 mili giây ngừng gõ, JavaScript gọi GET /api/search. ProductController tìm tối đa 6 sản phẩm ACTIVE theo tên, SKU, socket, RAM, form factor, thương hiệu và tag. Backend trả JSON; Frontend dựng dropdown ngay trên trang.”", "QuoteVN"))
story.append(Flow(["Gõ từ khóa", "Debounce\n250 ms", "GET /api/search", "Eloquent\nLIKE + relation", "JSON", "Dropdown"]))
story.append(P("Cách lấy dữ liệu", "H2VN"))
story.append(P("$request->merge(['search' => $request->input('keyword'), 'limit' => 6]);<br/>$products = $this->filteredQuery($request)->take(6)->get();", "CodeVN"))
story.append(callout("Điểm cần chốt", "Dữ liệu không viết cứng trong JavaScript; Frontend chỉ gửi từ khóa, Backend mới truy vấn MySQL và quyết định kết quả.", GREEN))
story.append(PageBreak())

# 5 - PC Builder
story += heading("04", "1:15-2:45 - PC Builder", "Phần quan trọng nhất: chọn nhanh cấu hình và tạo một lỗi tương thích.")
story += shot("ui-pc-builder.png", "Hình 2. PC Builder phân tích linh kiện theo dữ liệu kỹ thuật.", 75 * mm)
story.append(table([
    ["Mốc", "Thao tác", "Lời giải thích"],
    ["1:15-2:05", "Chọn CPU, mainboard, RAM, GPU, storage, PSU và case.", "Sản phẩm được lấy từ products, lọc ACTIVE/còn hàng và nhóm theo component_type."],
    ["2:05-2:25", "Cố ý đổi mainboard khác socket.", "PcBuilderService phát hiện cpu.socket khác motherboard.socket."],
    ["2:25-2:45", "Khôi phục cấu hình hợp lệ.", "Hệ thống kiểm tra RAM, form factor, GPU-case, cooler và wattage."],
], [25 * mm, 67 * mm, 78 * mm], small=True))
story.append(P("Lời thoại ngắn", "H2VN"))
story.append(P("“PC Builder không chỉ cộng giá. Backend đọc thuộc tính kỹ thuật của Product và áp dụng rule CPU-mainboard, RAM-mainboard, mainboard-case, GPU-case, cooler-CPU và công suất nguồn. Chỉ cấu hình đầy đủ, tương thích và còn hàng mới được thêm vào giỏ.”", "QuoteVN"))
story.append(table([
    ["Quy tắc", "Dữ liệu"],
    ["CPU ↔ Mainboard", "socket"],
    ["RAM ↔ Mainboard", "memory_type"],
    ["GPU ↔ Case", "length_mm ≤ max_gpu_length_mm"],
    ["PSU", "wattage ≥ mức nguồn đề xuất"],
], [60 * mm, 110 * mm]))
story.append(PageBreak())

# 6 - Checkout
story += heading("05", "2:45-4:00 - Giỏ hàng, checkout và VietQR", "Tạo một đơn chuyển khoản với dữ liệu demo.")
story.append(Flow(["Cart", "Kiểm tra\ntồn kho", "DB transaction", "Order + Items", "Trừ kho", "VietQR + Event"]))
story.append(P("Thao tác", "H2VN"))
story.append(bullet("Thêm cấu hình hợp lệ vào giỏ, mở checkout, điền thông tin có sẵn và chọn BANK_TRANSFER."))
story.append(bullet("Đặt hàng, chỉ vào mã đơn, số tiền và nội dung chuyển khoản trên QR."))
story.append(P("Lời thoại 35 giây", "H2VN"))
story.append(P("“Backend không tin giá gửi từ trình duyệt. CheckoutService khóa Product bằng lockForUpdate, đọc current_price và tồn kho từ MySQL rồi tạo Order trong transaction. order_items lưu snapshot tên, SKU và giá, vì vậy đơn cũ không đổi khi giá sản phẩm thay đổi.”", "QuoteVN"))
story.append(P("Dữ liệu được ghi", "H2VN"))
story.append(table([
    ["Bảng", "Dữ liệu chính"],
    ["orders", "Mã đơn, tổng tiền, payment_method, status và địa chỉ giao hàng."],
    ["order_items", "Tên/SKU/giá snapshot, số lượng và thành tiền."],
    ["order_status_histories", "PENDING và người tạo thay đổi."],
    ["products/cart_items", "Giảm tồn kho; xóa giỏ sau khi commit."],
], [48 * mm, 122 * mm]))
story.append(callout("VietQR", "QR được tạo theo bank_id, account_no, số tiền và nội dung ELITEPC {mã đơn}. Hệ thống hiện xác nhận thanh toán thủ công, chưa có webhook ngân hàng.", AMBER))
story.append(PageBreak())

# 7 - Admin realtime
story += heading("06", "4:00-5:45 - Admin và realtime", "Chuyển qua cửa sổ Admin, sau đó quay lại trang đơn khách hàng.")
story += shot("ui-admin-dashboard.png", "Hình 3. Dashboard Admin lấy số liệu trực tiếp từ database.", 68 * mm)
story.append(table([
    ["Mốc", "Thao tác", "Kết quả"],
    ["4:00-4:35", "Quan sát Dashboard/danh sách đơn.", "Đơn vừa tạo xuất hiện ở đầu bảng và có toast."],
    ["4:35-5:05", "Mở đơn và đổi PENDING → CONFIRMED.", "Backend ghi history và dispatch OrderStatusUpdated."],
    ["5:05-5:45", "Quay về trang đơn khách hàng, không nhấn F5.", "Status pill và timeline tự cập nhật."],
], [27 * mm, 72 * mm, 71 * mm], small=True))
story.append(P("Lời thoại 35 giây", "H2VN"))
story.append(P("“Sau khi database commit, OrderCreated hoặc OrderStatusUpdated được đưa vào queue. Laravel Reverb phát event qua private channel; Laravel Echo lắng nghe và cập nhật DOM. Kênh orders.{id} chỉ cho chủ đơn hoặc Admin tham gia.”", "QuoteVN"))
story.append(Flow(["DB commit", "Event", "Queue worker", "Reverb\nWebSocket", "Echo", "DOM cập nhật"]))
story.append(P("Dashboard lấy dữ liệu", "H2VN"))
story.append(P("Doanh thu dùng SUM đơn COMPLETED; tổng đơn/khách/sản phẩm dùng COUNT; bảng gần đây dùng Order::with('user')->latest()->take(8); biểu đồ dùng GROUP BY status.", "BodyVN"))
story.append(PageBreak())

# 8 - Data flow conclusion
story += heading("07", "5:45-6:30 - Luồng dữ liệu và kết luận", "Dùng sơ đồ này để chốt cách hệ thống lấy dữ liệu.")
story.append(P("Luồng đọc", "H2VN"))
story.append(Flow(["Browser\nGET", "Route", "Controller", "Service\n(nếu cần)", "Eloquent", "MySQL", "Blade / JSON"]))
story.append(P("Luồng ghi", "H2VN"))
story.append(Flow(["Form\nPOST", "Auth + CSRF", "Validation", "Service", "Transaction", "Event / Email", "Response"]))
story.append(P("Lời kết 30 giây", "H2VN"))
story.append(P("“Qua phần demo, hệ thống đã thể hiện vòng đời chính của một đơn thương mại điện tử: tìm sản phẩm, kiểm tra tương thích, checkout an toàn, tạo QR và xử lý đơn realtime. Frontend chỉ hiển thị và gửi request; Backend là nguồn sự thật về giá, tồn kho, quyền truy cập và trạng thái. Dữ liệu đều lấy từ MySQL qua Eloquent, không viết cứng trên giao diện.”", "QuoteVN"))
story.append(P("Số liệu xác nhận", "H2VN"))
story.append(table([
    ["Người dùng", "Danh mục", "Thương hiệu", "Sản phẩm", "Đơn hàng", "Kiểm thử"],
    ["13", "8", "19", "24", "27", "21 passed / 128 assertions"],
], [24 * mm, 24 * mm, 28 * mm, 25 * mm, 25 * mm, 44 * mm]))
story.append(Spacer(1, 7 * mm))
story.append(callout("Dừng đúng giờ tại đây", "Không mở thêm CRM, automation hoặc CRUD sản phẩm. Chỉ trình bày các phần đó khi giảng viên đặt câu hỏi.", RED))
story.append(PageBreak())

# 9 - Exact speech script
story += heading("08", "Lời thoại liền mạch để luyện tập", "Đọc thử với đồng hồ; mục tiêu 6 phút 15 giây đến 6 phút 40 giây.")
speech = [
    ("0:00", "ELITE PC là hệ thống bán linh kiện máy tính, có tìm kiếm realtime, PC Builder, VietQR và quản trị đơn theo thời gian thực. Mã nguồn được chia thành frontend và backend."),
    ("0:30", "Tôi gõ một từ khóa. Sau debounce 250 ms, Frontend gọi API; Backend tìm sản phẩm ACTIVE theo nhiều trường và trả tối đa sáu kết quả JSON."),
    ("1:15", "Tại PC Builder, sản phẩm được nhóm theo loại linh kiện. Backend kiểm tra socket, chuẩn RAM, form factor, kích thước GPU, cooler và công suất PSU."),
    ("2:45", "Khi checkout, Backend đọc lại giá và tồn kho từ database, khóa sản phẩm và tạo đơn trong transaction. Order item lưu snapshot giá tại thời điểm mua."),
    ("3:30", "VietQR dùng đúng số tiền và nội dung chứa mã đơn. Phiên bản hiện tại xác nhận thanh toán thủ công ở Admin."),
    ("4:00", "Dashboard tổng hợp count, sum và group by từ database. Đơn mới xuất hiện realtime qua OrderCreated."),
    ("4:40", "Khi Admin đổi trạng thái, Backend ghi lịch sử và phát OrderStatusUpdated qua queue và Reverb."),
    ("5:10", "Ở trang khách hàng, Laravel Echo nhận event trên private channel và cập nhật trạng thái mà không cần tải lại."),
    ("5:45", "Toàn bộ luồng là Browser, Route, Controller, Service, Eloquent, MySQL rồi trả Blade hoặc JSON."),
    ("6:15", "Như vậy hệ thống không chỉ CRUD mà có nghiệp vụ tương thích PC, transaction checkout và realtime. Bộ kiểm thử hiện đạt 21 bài với 128 assertions."),
]
story.append(table([["Mốc", "Nội dung nói"]] + [[t, text] for t, text in speech], [20 * mm, 150 * mm], small=True))
story.append(Spacer(1, 5 * mm))
story.append(callout("Cách luyện", "Luyện ba lần: lần 1 đọc đúng câu; lần 2 vừa nói vừa thao tác; lần 3 xử lý tình huống một bước chậm 10 giây nhưng vẫn kết thúc trước phút 7.", GREEN))
story.append(PageBreak())

# 10 - Q&A
story += heading("09", "Câu hỏi phản biện ngắn", "Phần này nằm ngoài 6-7 phút trình bày chính.")
qa = [
    ("Dữ liệu được lấy từ đâu?", "Từ MySQL qua Eloquent. Route gọi Controller; Controller/Service truy vấn Model rồi trả Blade hoặc JSON."),
    ("Tại sao giá trên trình duyệt không đáng tin?", "Client có thể sửa request. CheckoutService luôn đọc current_price trong database và dùng lockForUpdate."),
    ("PC Builder kiểm tra bằng gì?", "Các trường socket, memory_type, form_factor, length_mm, max_gpu_length_mm, wattage và technical_specs."),
    ("Realtime có phân quyền không?", "Có. Channel admins chỉ dành cho Admin; orders.{id} chỉ chủ đơn hoặc Admin được xác thực tại broadcasting/auth."),
    ("QR tự xác nhận chưa?", "Chưa. VietQR tạo mã đúng thông tin; Admin xác nhận thủ công. Webhook là hướng phát triển tiếp theo."),
    ("Frontend và Backend đã tách chưa?", "Đã tách vật lý thành frontend/ và backend/, nhưng vẫn chạy chung Laravel Blade để giữ triển khai và session đơn giản."),
    ("Đã kiểm thử gì?", "21 test, 128 assertions cho auth, catalog, PC Builder, checkout, ownership, broadcasting, CRM, seeder và VietQR."),
]
for q, a in qa:
    story.append(KeepTogether([P(q, "H3VN"), P(a)]))
story.append(PageBreak())

# 11 - Troubleshooting and checklist
story += heading("10", "Checklist và xử lý sự cố", "Đặt trang này cạnh máy trong lúc demo.")
story.append(table([
    ["□", "MySQL chạy; trang chủ mở được."],
    ["□", "Terminal có đủ server, queue, reverb và vite."],
    ["□", "Customer và Admin đã đăng nhập ở hai cửa sổ."],
    ["□", "Có cấu hình PC hợp lệ và một ví dụ sai socket."],
    ["□", "Thông tin checkout demo đã chuẩn bị."],
    ["□", "Trang Dashboard và trang đơn khách đang mở."],
    ["□", "Không mở .env hoặc thông tin ngân hàng đầy đủ."],
], [12 * mm, 158 * mm], header=False))
story.append(P("Xử lý nhanh", "H2VN"))
story.append(table([
    ["Lỗi", "Cách xử lý trong 10 giây"],
    ["Web không mở", "Kiểm tra MySQL và nhãn server trong composer run dev."],
    ["CSS/JS cũ", "php artisan optimize:clear; đảm bảo Vite đang chạy."],
    ["Realtime không chạy", "Kiểm tra queue, reverb và vite; chuyển sang sơ đồ nếu chưa khôi phục ngay."],
    ["QR không hiện", "Giải thích luồng VietQrService; không sửa .env trên màn hình chiếu."],
], [54 * mm, 116 * mm]))
story.append(P("Lệnh xác nhận", "H2VN"))
story.append(P("cd G:\\HK3-2026\\CT216H\\hobby-model-ecommerce\\backend<br/>php artisan test --compact<br/>npm --prefix ../frontend run build", "CodeVN"))
story.append(Spacer(1, 8 * mm))
story.append(P("CHÚC BẠN DEMO ĐÚNG GIỜ VÀ TỰ TIN", "TitleVN"))
story.append(Spacer(1, 5 * mm))
story.append(P("Kết thúc ở phút 6:30; dành thời gian còn lại cho câu hỏi của giảng viên.", "SubVN"))

doc.build(story)
print(OUT)
