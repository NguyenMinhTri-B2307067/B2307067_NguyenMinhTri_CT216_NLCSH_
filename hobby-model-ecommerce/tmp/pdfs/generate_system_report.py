from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    HRFlowable,
    KeepTogether,
    LongTable,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents


ROOT = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce")
OUT = ROOT / "output" / "pdf" / "bao-cao-danh-gia-he-thong-elite-pc.pdf"

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Arial", str(FONT_DIR / "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", str(FONT_DIR / "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", str(FONT_DIR / "ariali.ttf")))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", str(FONT_DIR / "arialbi.ttf")))
pdfmetrics.registerFontFamily(
    "Arial",
    normal="Arial",
    bold="Arial-Bold",
    italic="Arial-Italic",
    boldItalic="Arial-BoldItalic",
)


NAVY = HexColor("#0B1F33")
NAVY_2 = HexColor("#163A59")
CYAN = HexColor("#22B8CF")
SKY = HexColor("#EAF7FB")
BLUE = HexColor("#2B6CB0")
GREEN = HexColor("#16826C")
GREEN_BG = HexColor("#E9F7F2")
ORANGE = HexColor("#D97706")
ORANGE_BG = HexColor("#FFF3E0")
RED = HexColor("#B42318")
RED_BG = HexColor("#FFF0EE")
PURPLE = HexColor("#6B46C1")
PURPLE_BG = HexColor("#F3EEFF")
SLATE = HexColor("#40566A")
MUTED = HexColor("#66788A")
LINE = HexColor("#D8E3EA")
PAPER = HexColor("#F7FAFC")
WHITE = colors.white


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="BodyVN", fontName="Arial", fontSize=9.5, leading=14.2,
    textColor=NAVY, spaceAfter=5.5,
))
styles.add(ParagraphStyle(
    name="BodySmall", parent=styles["BodyVN"], fontSize=8.2, leading=11.5,
    textColor=SLATE,
))
styles.add(ParagraphStyle(
    name="H1", fontName="Arial-Bold", fontSize=20, leading=24,
    textColor=NAVY, spaceBefore=2, spaceAfter=10, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="H2", fontName="Arial-Bold", fontSize=13.2, leading=17,
    textColor=NAVY_2, spaceBefore=11, spaceAfter=6, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="H3", fontName="Arial-Bold", fontSize=10.4, leading=13.5,
    textColor=NAVY, spaceBefore=7, spaceAfter=4, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="Caption", fontName="Arial-Italic", fontSize=7.8, leading=10.5,
    textColor=MUTED, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="TableHead", fontName="Arial-Bold", fontSize=7.8, leading=10,
    textColor=WHITE,
))
styles.add(ParagraphStyle(
    name="TableCell", fontName="Arial", fontSize=7.7, leading=10.5,
    textColor=NAVY,
))
styles.add(ParagraphStyle(
    name="TableCellSmall", fontName="Arial", fontSize=7.1, leading=9.4,
    textColor=NAVY,
))
styles.add(ParagraphStyle(
    name="CodeVN", fontName="Courier", fontSize=7.7, leading=10.2,
    textColor=HexColor("#D7F7FF"), backColor=NAVY,
    borderPadding=6, borderRadius=4, spaceBefore=3, spaceAfter=5,
))
styles.add(ParagraphStyle(
    name="Quote", fontName="Arial-Italic", fontSize=10.2, leading=15,
    textColor=NAVY_2, leftIndent=12, rightIndent=8,
    borderColor=CYAN, borderWidth=0, borderPadding=7,
    spaceBefore=5, spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="TOCHeading", fontName="Arial-Bold", fontSize=10, leading=14,
    textColor=NAVY,
))


def p(text: str, style: str = "BodyVN") -> Paragraph:
    return Paragraph(text, styles[style])


def bullet(text: str, level: int = 0) -> Paragraph:
    return Paragraph(
        f"<bullet>&bull;</bullet>{text}",
        ParagraphStyle(
            name=f"Bullet{level}", parent=styles["BodyVN"],
            leftIndent=13 + level * 10, firstLineIndent=-8,
            bulletIndent=2 + level * 10, spaceAfter=3.2,
        ),
    )


def section_title(number: str, title: str) -> list:
    return [p(f"{number}. {title}", "H1"), HRFlowable(width="100%", thickness=1.2, color=CYAN, spaceAfter=8)]


def callout(title: str, body: str, tone: str = "blue") -> Table:
    palette = {
        "blue": (SKY, BLUE),
        "green": (GREEN_BG, GREEN),
        "orange": (ORANGE_BG, ORANGE),
        "red": (RED_BG, RED),
        "purple": (PURPLE_BG, PURPLE),
    }
    bg, accent = palette[tone]
    data = [[
        Paragraph(f"<b>{escape(title)}</b><br/>{body}", ParagraphStyle(
            name=f"Callout-{tone}", parent=styles["BodyVN"],
            fontSize=9, leading=13, textColor=NAVY, spaceAfter=0,
        ))
    ]]
    table = Table(data, colWidths=[176 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.6, accent),
        ("LINEBEFORE", (0, 0), (0, -1), 4, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return table


def data_table(headers, rows, widths, small=False, header_bg=NAVY_2):
    head = [p(escape(str(x)), "TableHead") for x in headers]
    body_style = "TableCellSmall" if small else "TableCell"
    data = [head]
    for row in rows:
        data.append([x if isinstance(x, Flowable) else p(str(x), body_style) for x in row])
    table = LongTable(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, PAPER]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return table


class Cover(Flowable):
    def __init__(self):
        super().__init__()
        self.width = 176 * mm
        self.height = 255 * mm

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        c.saveState()
        c.setFillColor(NAVY)
        c.roundRect(0, 0, w, h, 8 * mm, fill=1, stroke=0)
        c.setFillColor(HexColor("#123B56"))
        c.circle(w - 18 * mm, h - 22 * mm, 42 * mm, fill=1, stroke=0)
        c.setFillColor(HexColor("#165A72"))
        c.circle(w - 2 * mm, h - 9 * mm, 23 * mm, fill=1, stroke=0)
        c.setStrokeColor(CYAN)
        c.setLineWidth(1.3)
        c.line(13 * mm, h - 19 * mm, 55 * mm, h - 19 * mm)
        c.setFont("Arial-Bold", 10)
        c.setFillColor(CYAN)
        c.drawString(13 * mm, h - 15 * mm, "NIÊN LUẬN CƠ SỞ - BÁO CÁO ĐÁNH GIÁ HỆ THỐNG")

        c.setFillColor(WHITE)
        c.setFont("Arial-Bold", 29)
        c.drawString(13 * mm, h - 48 * mm, "ELITE PC")
        c.setFont("Arial-Bold", 18)
        c.drawString(13 * mm, h - 61 * mm, "Thương mại điện tử linh kiện")
        c.drawString(13 * mm, h - 71 * mm, "và hỗ trợ Build PC")

        c.setFillColor(HexColor("#B9DDE8"))
        c.setFont("Arial", 11)
        c.drawString(13 * mm, h - 87 * mm, "Phân tích kiến trúc, luồng nghiệp vụ, chức năng,")
        c.drawString(13 * mm, h - 95 * mm, "realtime, bảo mật, kiểm thử và vận hành")

        card_y = h - 150 * mm
        c.setFillColor(HexColor("#112F47"))
        c.roundRect(13 * mm, card_y, 150 * mm, 31 * mm, 4 * mm, fill=1, stroke=0)
        c.setFont("Arial-Bold", 10)
        c.setFillColor(CYAN)
        c.drawString(20 * mm, card_y + 21 * mm, "KẾT LUẬN NHANH")
        c.setFont("Arial-Bold", 14)
        c.setFillColor(WHITE)
        c.drawString(20 * mm, card_y + 11 * mm, "7,4 / 10 - Demo tốt, chưa sẵn sàng production")

        c.setFillColor(HexColor("#B9DDE8"))
        c.setFont("Arial", 8.8)
        c.drawString(13 * mm, 32 * mm, "Căn cứ: mã nguồn, route, migration, cấu hình, giao diện và bộ test hiện tại")
        c.drawString(13 * mm, 24 * mm, "Ngày đánh giá: 10/08/2026  |  Phạm vi: workspace local hiện hành")
        c.setFont("Arial-Bold", 9)
        c.setFillColor(WHITE)
        c.drawRightString(w - 13 * mm, 13 * mm, "BÁO CÁO KỸ THUẬT")
        c.restoreState()


class ScoreBars(Flowable):
    def __init__(self, scores):
        super().__init__()
        self.scores = scores
        self.width = 176 * mm
        self.height = (len(scores) * 9 + 8) * mm

    def draw(self):
        c = self.canv
        c.saveState()
        label_w = 53 * mm
        bar_w = 102 * mm
        y = self.height - 8 * mm
        for label, score, color in self.scores:
            c.setFont("Arial", 8.6)
            c.setFillColor(NAVY)
            c.drawString(0, y, label)
            c.setFillColor(HexColor("#E5EDF2"))
            c.roundRect(label_w, y - 1.2 * mm, bar_w, 4 * mm, 2 * mm, fill=1, stroke=0)
            c.setFillColor(color)
            c.roundRect(label_w, y - 1.2 * mm, bar_w * score / 10, 4 * mm, 2 * mm, fill=1, stroke=0)
            c.setFont("Arial-Bold", 8.6)
            c.setFillColor(NAVY)
            c.drawRightString(self.width, y, f"{score:.1f}")
            y -= 9 * mm
        c.restoreState()


class ArchitectureDiagram(Flowable):
    def __init__(self):
        super().__init__()
        self.width = 176 * mm
        self.height = 88 * mm

    def draw_box(self, x, y, w, h, title, lines, fill, stroke):
        c = self.canv
        c.setFillColor(fill)
        c.setStrokeColor(stroke)
        c.setLineWidth(0.8)
        c.roundRect(x, y, w, h, 3 * mm, fill=1, stroke=1)
        c.setFillColor(stroke)
        c.setFont("Arial-Bold", 8.5)
        c.drawString(x + 4 * mm, y + h - 6 * mm, title)
        c.setFillColor(NAVY)
        c.setFont("Arial", 7.2)
        ty = y + h - 12 * mm
        for line in lines:
            c.drawString(x + 4 * mm, ty, line)
            ty -= 4.2 * mm

    def arrow(self, x1, y1, x2, y2):
        c = self.canv
        c.setStrokeColor(CYAN)
        c.setFillColor(CYAN)
        c.setLineWidth(1.3)
        c.line(x1, y1, x2, y2)
        c.line(x2, y2, x2 - 2.4 * mm, y2 + 1.5 * mm)
        c.line(x2, y2, x2 - 2.4 * mm, y2 - 1.5 * mm)

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(PAPER)
        c.roundRect(0, 0, self.width, self.height, 4 * mm, fill=1, stroke=0)
        bw, bh = 37 * mm, 35 * mm
        y = 42 * mm
        xs = [4 * mm, 48 * mm, 92 * mm, 136 * mm]
        self.draw_box(xs[0], y, bw, bh, "1. GIAO DIỆN", ["Blade + Bootstrap", "Vite + JavaScript", "VI / EN"], SKY, BLUE)
        self.draw_box(xs[1], y, bw, bh, "2. HTTP", ["Route + Middleware", "Controller", "Validation"], PURPLE_BG, PURPLE)
        self.draw_box(xs[2], y, bw, bh, "3. NGHIỆP VỤ", ["CheckoutService", "OrderService", "PC Builder / CRM"], GREEN_BG, GREEN)
        self.draw_box(xs[3], y, bw, bh, "4. DỮ LIỆU", ["Eloquent ORM", "MySQL local", "Transaction + lock"], ORANGE_BG, ORANGE)
        for i in range(3):
            self.arrow(xs[i] + bw + 1 * mm, y + bh / 2, xs[i + 1] - 1 * mm, y + bh / 2)

        lower_y = 8 * mm
        self.draw_box(26 * mm, lower_y, 54 * mm, 23 * mm, "BẤT ĐỒNG BỘ", ["Database queue", "Scheduler + email"], HexColor("#EDF2F7"), SLATE)
        self.draw_box(96 * mm, lower_y, 54 * mm, 23 * mm, "REALTIME", ["Laravel Reverb", "Echo + private channels"], HexColor("#E8FBFF"), CYAN)
        c.setStrokeColor(MUTED)
        c.setDash(3, 2)
        c.line(110 * mm, y, 67 * mm, lower_y + 23 * mm)
        c.line(118 * mm, y, 123 * mm, lower_y + 23 * mm)
        c.restoreState()


class RealtimeSequence(Flowable):
    def __init__(self):
        super().__init__()
        self.width = 176 * mm
        self.height = 72 * mm

    def arrow(self, x1, y, x2, label, color=CYAN):
        c = self.canv
        c.setStrokeColor(color)
        c.setFillColor(color)
        c.setLineWidth(1)
        c.line(x1, y, x2, y)
        direction = 1 if x2 > x1 else -1
        c.line(x2, y, x2 - direction * 2.2 * mm, y + 1.3 * mm)
        c.line(x2, y, x2 - direction * 2.2 * mm, y - 1.3 * mm)
        c.setFillColor(NAVY)
        c.setFont("Arial", 7)
        c.drawCentredString((x1 + x2) / 2, y + 2.2 * mm, label)

    def draw(self):
        c = self.canv
        c.saveState()
        actors = [
            (14 * mm, "Khách hàng"),
            (56 * mm, "Laravel"),
            (98 * mm, "Queue/Reverb"),
            (146 * mm, "Admin/Echo"),
        ]
        top = self.height - 11 * mm
        for x, label in actors:
            c.setFillColor(NAVY_2)
            c.roundRect(x - 13 * mm, top, 28 * mm, 10 * mm, 2 * mm, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont("Arial-Bold", 7.4)
            c.drawCentredString(x + 1 * mm, top + 3.4 * mm, label)
            c.setStrokeColor(LINE)
            c.setDash(2, 2)
            c.line(x + 1 * mm, top, x + 1 * mm, 5 * mm)
        ys = [49, 39, 29, 19, 9]
        ys = [y * mm for y in ys]
        self.arrow(15 * mm, ys[0], 57 * mm, "1. Đặt hàng")
        self.arrow(57 * mm, ys[1], 99 * mm, "2. Commit DB + dispatch event")
        self.arrow(99 * mm, ys[2], 147 * mm, "3. Private channel admins")
        self.arrow(147 * mm, ys[3], 99 * mm, "4. Xác thực socket/channel", PURPLE)
        self.arrow(99 * mm, ys[4], 147 * mm, "5. KPI, danh sách, toast cập nhật", GREEN)
        c.restoreState()


class ReportDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(
            self.leftMargin, self.bottomMargin, self.width, self.height,
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
            id="normal",
        )
        self.addPageTemplates(PageTemplate(id="main", frames=[frame], onPage=self._decorate_page))
        self._bookmark_id = 0

    def _decorate_page(self, canvas, doc):
        if doc.page == 1:
            return
        canvas.saveState()
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.5)
        canvas.line(self.leftMargin, A4[1] - 17 * mm, A4[0] - self.rightMargin, A4[1] - 17 * mm)
        canvas.setFont("Arial-Bold", 7.5)
        canvas.setFillColor(SLATE)
        canvas.drawString(self.leftMargin, A4[1] - 13 * mm, "ELITE PC - BÁO CÁO ĐÁNH GIÁ HỆ THỐNG")
        canvas.setFont("Arial", 7.5)
        canvas.drawRightString(A4[0] - self.rightMargin, A4[1] - 13 * mm, "10/08/2026")
        canvas.setStrokeColor(LINE)
        canvas.line(self.leftMargin, 14 * mm, A4[0] - self.rightMargin, 14 * mm)
        canvas.setFont("Arial", 7.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(self.leftMargin, 9.5 * mm, "Phân tích dựa trên workspace local hiện tại")
        canvas.drawRightString(A4[0] - self.rightMargin, 9.5 * mm, f"Trang {doc.page}")
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name == "H1":
            text = flowable.getPlainText()
            self._bookmark_id += 1
            key = f"h1-{self._bookmark_id}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, level=0, closed=False)
            self.notify("TOCEntry", (0, text, self.page, key))


def build_story():
    story = [Cover(), PageBreak()]

    story += section_title("0", "Tóm tắt điều hành")
    story += [
        p("Hệ thống hiện tại là một ứng dụng thương mại điện tử linh kiện PC được xây dựng trên Laravel, có danh mục sản phẩm, giỏ hàng, checkout, quản trị đơn hàng, CRM khách hàng, tích điểm, nhắc giỏ hàng bị bỏ quên, cập nhật realtime và tính năng Build PC kiểm tra tương thích linh kiện."),
        callout(
            "Kết luận tổng thể",
            "Hệ thống đã vượt mức một bài tập CRUD thông thường và đủ sức tạo ấn tượng tốt khi demo niên luận. Tuy nhiên, trạng thái hiện tại vẫn là <b>demo học thuật</b>, chưa phải production: còn lỗi kiểm thử, cấu hình public chưa an toàn, tài liệu lệch mã nguồn, rủi ro CSRF ở nhóm API và chưa hoàn kho khi hủy đơn.",
            "blue",
        ),
        Spacer(1, 5 * mm),
        p("Điểm đánh giá theo nhóm", "H2"),
        ScoreBars([
            ("Độ đầy đủ chức năng", 8.5, GREEN),
            ("Kiến trúc và nghiệp vụ", 8.2, BLUE),
            ("Mô hình dữ liệu", 8.4, CYAN),
            ("UI/UX và khả năng dùng", 8.5, PURPLE),
            ("Realtime và tự động hóa", 7.8, ORANGE),
            ("Bảo mật", 6.2, RED),
            ("Kiểm thử và bảo trì", 6.8, ORANGE),
            ("Sẵn sàng triển khai", 5.5, RED),
        ]),
        p("Điểm tổng hợp: <b>7,4/10</b>. Đây là điểm cho trạng thái mã nguồn và môi trường hiện tại, không phải điểm chấm học phần. Sau khi xử lý các mục P0 trong báo cáo, mức sẵn sàng demo có thể đạt khoảng 8,5/10.", "Caption"),
        p("Các bằng chứng chính", "H2"),
        data_table(
            ["Hạng mục", "Kết quả quan sát"],
            [
                ["Nền tảng", "Laravel 12.63, PHP 8.2.12, Vite 7, Blade, Bootstrap 5.3.3, Laravel Reverb 1.11, Laravel Echo 2.4."],
                ["Quy mô route", "101 route: 33 customer/system, 21 admin web và 47 API."],
                ["Cơ sở dữ liệu", "11 migration đã chạy; MySQL local; có transaction và khóa dòng tại các luồng quan trọng."],
                ["Dữ liệu demo", "Seeder tạo 24 linh kiện thuộc 8 nhóm, tài khoản demo, đơn hàng, điểm và giỏ hàng bỏ quên."],
                ["Kiểm thử", "16 test pass, 2 test fail, 92 assertion. Hai lỗi PC Builder trả 419 do test thiếu CSRF token."],
                ["Giao diện", "Trang chủ và PC Builder có visual hierarchy tốt, responsive, trạng thái tìm kiếm và CTA rõ."],
            ],
            [39 * mm, 137 * mm],
        ),
    ]

    story += [PageBreak()]
    story += section_title("1", "Phạm vi và phương pháp đánh giá")
    story += [
        p("Báo cáo được lập từ trạng thái workspace local ngày 10/08/2026. Việc đánh giá không chỉ dựa trên nội dung README mà đối chiếu trực tiếp route, controller, service, model, migration, JavaScript, Blade, cấu hình, lịch chạy, bộ test và giao diện đang phục vụ tại localhost."),
        p("Những gì đã kiểm tra", "H2"),
        data_table(
            ["Nhóm", "Nội dung kiểm tra", "Mức tin cậy"],
            [
                ["Mã nguồn", "Route, middleware, controller, service, event, channel, model, migration, seeder, view và JavaScript.", "Cao"],
                ["Thực thi", "Migration status, route list, scheduler list, bộ test dùng SQLite in-memory.", "Cao"],
                ["Giao diện", "Trang chủ, tìm kiếm, PC Builder, đăng nhập và phản hồi responsive ở viewport thực tế.", "Cao"],
                ["Dữ liệu local", "Xác nhận migration và nội dung demo qua UI; lệnh thống kê DB đầy đủ không chạy do giới hạn tương thích MariaDB/XAMPP.", "Trung bình"],
                ["Hạ tầng public", "Xác nhận cấu hình ứng dụng đang dùng URL Cloudflare tạm; không thực hiện pentest từ Internet.", "Trung bình"],
            ],
            [30 * mm, 116 * mm, 30 * mm],
        ),
        p("Cách đọc mức ưu tiên", "H2"),
        data_table(
            ["Mức", "Ý nghĩa", "Thời điểm xử lý"],
            [
                [p("<b>P0</b>", "TableCell"), "Có thể làm sai dữ liệu, tạo rủi ro bảo mật hoặc làm hỏng buổi demo.", "Trước khi chia sẻ/bảo vệ"],
                [p("<b>P1</b>", "TableCell"), "Ảnh hưởng độ tin cậy, bảo trì hoặc khả năng triển khai dài hạn.", "Trong vòng hoàn thiện niên luận"],
                [p("<b>P2</b>", "TableCell"), "Tối ưu quy mô, trải nghiệm hoặc mở rộng sản phẩm.", "Sau khi chức năng cốt lõi ổn định"],
            ],
            [24 * mm, 105 * mm, 47 * mm],
        ),
        callout("Lưu ý về phạm vi đề tài", "Prompt ban đầu mô tả cửa hàng mô hình/sưu tầm, nhưng mã nguồn hiện đã chuyển thành cửa hàng linh kiện PC có PC Builder. Đây là hướng chuyển đổi hợp lý, nhưng tên đề tài, thuyết minh, README, OpenAPI và toàn bộ branding phải được đồng bộ để tránh bị đánh giá là lệch đề tài.", "orange"),
    ]

    story += [PageBreak()]
    story += section_title("2", "Kiến trúc hệ thống hiện tại")
    story += [
        p("Kiến trúc thực tế đi theo luồng Route - Middleware - Controller - Service - Eloquent - Database. Giao diện server-rendered bằng Blade, JavaScript đảm nhiệm tương tác realtime và live search. Queue, scheduler và Reverb tạo lớp xử lý nền/bất đồng bộ."),
        ArchitectureDiagram(),
        p("Sơ đồ 1. Kiến trúc logic rút gọn của hệ thống", "Caption"),
        p("Đánh giá từng lớp", "H2"),
        data_table(
            ["Lớp", "Vai trò", "Đánh giá"],
            [
                ["Giao diện", "Blade + Bootstrap + CSS riêng; Vite đóng gói JavaScript; hỗ trợ VI/EN.", "Phù hợp dự án niên luận, dễ đọc và dễ demo."],
                ["HTTP", "Route phân nhóm customer/admin/API; middleware xử lý auth, admin, locale, throttle.", "Tổ chức tương đối rõ; API đang dùng session nên chưa thật sự là REST độc lập."],
                ["Nghiệp vụ", "Checkout, Order, Loyalty, CRM, Automation, Recommendation và PC Builder được tách thành service.", "Điểm mạnh; giảm logic dồn trong controller."],
                ["Dữ liệu", "Eloquent, migration, quan hệ, soft delete, order snapshot, transaction và row lock.", "Có tư duy toàn vẹn dữ liệu tốt."],
                ["Bất đồng bộ", "Database queue cho broadcast/job; scheduler cho nhắc giỏ hàng; email hiện gửi đồng bộ.", "Khung có sẵn nhưng cần queue hóa email."],
                ["Realtime", "Event broadcast qua Reverb, Echo lắng nghe private channel và cập nhật DOM.", "Đúng kiến trúc realtime Laravel; cần 3 tiến trình cùng chạy."],
            ],
            [30 * mm, 82 * mm, 64 * mm],
            small=True,
        ),
        p("Điểm chưa khớp tài liệu", "H2"),
        bullet("Tài liệu kiến trúc vẫn mô tả domain collectibles và PostgreSQL trong khi môi trường local dùng MySQL và sản phẩm là linh kiện PC."),
        bullet("OpenAPI vẫn mang tên Elite Collect, chưa bao phủ PC Builder, live search và các kênh realtime mới."),
        bullet("README có phần mới nhưng vẫn chứa thông tin thương hiệu, tài khoản demo và công nghệ đích chưa đồng nhất với môi trường đang chạy."),
        bullet("Kiến trúc không có Repository riêng như một số mô tả cũ; với quy mô hiện tại đây không phải lỗi, nhưng tài liệu phải nói đúng thiết kế thực tế."),
    ]

    story += [PageBreak()]
    story += section_title("3", "Tác nhân và các chức năng chính")
    story += [
        p("Hệ thống có ba nhóm tác nhân: khách chưa đăng nhập, khách hàng đã đăng nhập và quản trị viên. Một số tiến trình nền hoạt động như tác nhân hệ thống."),
        data_table(
            ["Tác nhân", "Chức năng chính", "Điều kiện/giới hạn"],
            [
                ["Khách vãng lai", "Xem trang chủ, danh mục, lọc sản phẩm, live search, xem chi tiết, đăng ký, đăng nhập, quên mật khẩu.", "Không checkout, không xem đơn, không Build-to-cart nếu chưa đăng nhập."],
                ["Khách hàng", "Quản lý hồ sơ, giỏ hàng, checkout, lịch sử đơn, chi tiết đơn, điểm thưởng, Build PC và thêm cả cấu hình vào giỏ.", "Chỉ truy cập dữ liệu thuộc tài khoản của mình."],
                ["Quản trị viên", "Dashboard, CRUD sản phẩm/danh mục/thương hiệu, quản lý đơn, Customer 360, automation log và chạy nhắc giỏ hàng thủ công.", "Qua middleware admin; nhận realtime kênh admins."],
                ["Scheduler/Queue", "Xử lý nhắc giỏ hàng, broadcast event, retry job và vận hành tác vụ nền.", "Cần worker/scheduler/Reverb đang chạy."],
            ],
            [31 * mm, 99 * mm, 46 * mm],
        ),
        p("Danh mục chức năng theo module", "H2"),
        data_table(
            ["Module", "Chức năng đã có", "Trạng thái"],
            [
                ["Tài khoản", "Đăng ký, đăng nhập, đăng xuất, quên/đặt lại mật khẩu, đổi thông tin, đổi mật khẩu, ngôn ngữ ưu tiên.", "Hoàn chỉnh cơ bản"],
                ["Sản phẩm", "Danh sách, chi tiết, danh mục, thương hiệu, thuộc tính kỹ thuật, tồn kho, lọc và sắp xếp.", "Tốt"],
                ["Tìm kiếm", "Gợi ý realtime tối đa 6 kết quả, debounce, loading/empty/error, bàn phím và link xem tất cả.", "Tốt cho dữ liệu nhỏ"],
                ["Gợi ý", "Ghi nhận lượt xem theo session và đề xuất theo nội dung/thuộc tính.", "Có, cần tối ưu khi dữ liệu lớn"],
                ["Giỏ hàng", "Thêm, cập nhật số lượng, xóa, kiểm tra sở hữu và tồn kho.", "Tốt"],
                ["Checkout", "Tính lại tổng phía server, phí vận chuyển, tạo snapshot đơn, trừ kho, xóa giỏ trong transaction.", "Mạnh"],
                ["Đơn hàng", "Lịch sử, chi tiết, trạng thái, timeline; admin lọc/tìm/cập nhật trạng thái.", "Tốt, thiếu hoàn kho khi hủy"],
                ["PC Builder", "8 nhóm linh kiện, kiểm tra tương thích, ước tính công suất, tổng tiền, thêm toàn bộ build vào giỏ.", "Điểm nổi bật"],
                ["CRM", "Customer 360, RFM, phân khúc, danh mục/thương hiệu yêu thích, AOV và lịch sử điểm.", "Tốt cho niên luận"],
                ["Loyalty", "Tích điểm theo đơn hoàn thành, chống cộng trùng bằng cờ và unique order_id.", "Tốt"],
                ["Automation", "Nhắc giỏ hàng bỏ quên theo lịch hoặc chạy thủ công; ghi log thành công/thất bại.", "Có, phụ thuộc mail/scheduler"],
                ["Realtime", "Đơn mới, cập nhật trạng thái, KPI, danh sách, timeline và toast trên admin/customer.", "Có, phụ thuộc queue + Reverb"],
                ["Quốc tế hóa", "Bản dịch VI/EN và locale ưu tiên người dùng.", "Có, branding tiếng Anh còn cũ"],
            ],
            [29 * mm, 111 * mm, 36 * mm],
            small=True,
        ),
    ]

    story += [PageBreak()]
    story += section_title("4", "Luồng khám phá và tìm kiếm sản phẩm")
    story += [
        p("Luồng này bắt đầu từ trang chủ hoặc danh mục và kết thúc ở trang chi tiết, giỏ hàng hoặc PC Builder."),
        data_table(
            ["Bước", "Phía người dùng", "Phía hệ thống"],
            [
                ["1", "Mở trang chủ/danh mục.", "Controller tải danh mục, sản phẩm nổi bật, tồn kho và các bộ lọc."],
                ["2", "Nhập từ khóa vào ô tìm kiếm.", "JavaScript chờ một khoảng debounce để tránh gửi request ở mỗi phím."],
                ["3", "Nhìn thấy trạng thái đang tải.", "Gọi GET /api/search?keyword=...; server validate từ khóa và tìm tối đa 6 kết quả."],
                ["4", "Dùng chuột hoặc phím mũi tên chọn gợi ý.", "JSON được render thành dropdown; có xử lý empty/error và đóng khi click ra ngoài."],
                ["5", "Mở chi tiết sản phẩm.", "Ghi nhận product view theo session, chống ghi trùng trong 30 phút."],
                ["6", "Xem sản phẩm liên quan hoặc thêm giỏ.", "RecommendationService tính độ liên quan theo nội dung và thuộc tính sản phẩm."],
            ],
            [13 * mm, 62 * mm, 101 * mm],
        ),
        callout("Ưu điểm UX", "Dropdown tìm kiếm có loading, empty, error, điều hướng bàn phím và giới hạn kết quả. Đây là trải nghiệm giống một website thương mại điện tử thật, không chỉ là form tìm kiếm tải lại trang.", "green"),
        p("Giới hạn kỹ thuật", "H2"),
        bullet("Search hiện dùng nhiều điều kiện SQL LIKE trên tên, mô tả và thuộc tính. Cách này ổn với 24 sản phẩm demo nhưng sẽ chậm khi dữ liệu tăng lớn."),
        bullet("Recommendation tải toàn bộ sản phẩm đang hoạt động vào bộ nhớ rồi tính điểm. Nên chuyển sang truy vấn có chỉ mục, cache hoặc bảng điểm khi mở rộng."),
        bullet("Tồn tại một tệp public/js/live-search.js cũ trả về kỳ vọng HTML trong khi API hiện trả JSON. Tệp không còn được layout sử dụng nhưng nên xóa để giảm nhầm lẫn."),
        p("Hướng nâng cấp", "H2"),
        bullet("Thêm full-text index hoặc dịch vụ search chuyên dụng khi số sản phẩm vượt vài nghìn."),
        bullet("Ghi log từ khóa không có kết quả để cải thiện dữ liệu sản phẩm."),
        bullet("Cache các bộ lọc và gợi ý phổ biến; thêm analytics click-through cho dropdown."),
    ]

    story += [PageBreak()]
    story += section_title("5", "Luồng Build PC")
    story += [
        p("PC Builder là tính năng khác biệt nhất của hệ thống. Người dùng chọn từng nhóm linh kiện, hệ thống liên tục tổng hợp cấu hình, kiểm tra tương thích và chỉ cho thêm toàn bộ build vào giỏ khi đạt điều kiện."),
        data_table(
            ["Nhóm", "Bắt buộc", "Kiểm tra chính"],
            [
                ["CPU", "Có", "Socket dùng làm mốc so với mainboard và tản nhiệt."],
                ["Mainboard", "Có", "Socket CPU, loại RAM và form factor với case."],
                ["RAM", "Có", "Memory type phải phù hợp mainboard."],
                ["GPU", "Có", "Chiều dài không vượt case; công suất PSU đáp ứng khuyến nghị."],
                ["Storage", "Có", "Được tính vào cấu hình và tổng tiền."],
                ["PSU", "Có", "Wattage phải đạt mức lớn hơn giữa khuyến nghị GPU và ước tính từ TDP."],
                ["Case", "Có", "Hỗ trợ form factor mainboard và chiều dài GPU."],
                ["Cooler", "Không", "Nếu chọn thì phải hỗ trợ socket CPU."],
            ],
            [39 * mm, 26 * mm, 111 * mm],
        ),
        p("Luồng xử lý", "H2"),
        data_table(
            ["Bước", "Xử lý"],
            [
                ["1. Chọn linh kiện", "Client gửi các product_id đã chọn; server không tin dữ liệu giá/tổng từ trình duyệt."],
                ["2. Nạp sản phẩm", "Server lấy sản phẩm đang active, kiểm tra component_type đúng với slot."],
                ["3. Phân tích", "Compatibility service tạo danh sách lỗi/cảnh báo, total price và required wattage."],
                ["4. Quyết định", "Build chỉ complete khi đủ 7 nhóm bắt buộc; chỉ compatible khi không có lỗi tương thích."],
                ["5. Thêm giỏ", "Trong transaction, server kiểm tra lại toàn bộ, khóa/cập nhật cart items và số lượng tồn."],
                ["6. Phản hồi", "Người dùng nhận kết quả thành công hoặc thông báo cụ thể linh kiện không phù hợp."],
            ],
            [40 * mm, 136 * mm],
        ),
        callout("Điểm mạnh nghiệp vụ", "Việc kiểm tra lại ở server trước khi thêm giỏ ngăn người dùng sửa JavaScript để bỏ qua tương thích hoặc giá. Đây là quyết định thiết kế đúng.", "green"),
        callout("Tình trạng test", "Hai test thêm build vào giỏ đang fail với HTTP 419 vì test gửi POST không kèm CSRF token. Form Blade thật có @csrf nên luồng trình duyệt có khả năng vẫn chạy; tuy vậy bộ test phải được sửa để toàn bộ chuyển xanh trước khi bảo vệ.", "orange"),
    ]

    story += [PageBreak()]
    story += section_title("6", "Luồng giỏ hàng, checkout và đơn hàng")
    story += [
        p("Đây là luồng có ảnh hưởng trực tiếp đến tiền và tồn kho. Thiết kế hiện tại có nhiều điểm tốt: mọi giá được tính lại phía server, đơn lưu snapshot sản phẩm, checkout dùng transaction và khóa dòng để giảm overselling."),
        data_table(
            ["Giai đoạn", "Xử lý chi tiết", "Bảo vệ dữ liệu"],
            [
                ["Giỏ hàng", "Thêm/cập nhật/xóa; cart gắn với user; kiểm tra sản phẩm active và số lượng.", "Ownership check + validation."],
                ["Chuẩn bị checkout", "Nạp lại sản phẩm và giá thật; tính subtotal; phí ship 30.000đ nếu tổng dưới 1.000.000đ.", "Không dùng total từ client."],
                ["Tạo đơn", "Mở DB transaction; khóa các dòng sản phẩm; xác nhận tồn; tạo order và order_items snapshot.", "Transaction + SELECT FOR UPDATE."],
                ["Hoàn tất", "Trừ stock, xóa cart items, commit; sau commit mới phát sự kiện OrderCreated.", "Tránh broadcast một đơn bị rollback."],
                ["Theo dõi", "Khách xem lịch sử/chi tiết/timeline; admin lọc và đổi trạng thái theo workflow.", "Policy/ownership + kiểm soát chuyển trạng thái."],
                ["Hoàn thành", "Khi trạng thái COMPLETED, LoyaltyService cộng floor(total/10.000) điểm.", "Row lock + unique order_id + points_awarded."],
            ],
            [31 * mm, 93 * mm, 52 * mm],
            small=True,
        ),
        p("Workflow trạng thái", "H2"),
        p("PENDING -> CONFIRMED -> PROCESSING -> SHIPPING -> COMPLETED. Trạng thái CANCELLED là nhánh kết thúc được phép từ các giai đoạn phù hợp. Service kiểm soát chuyển trạng thái thay vì cho cập nhật tùy ý."),
        callout("Lỗi nghiệp vụ P0: hủy đơn không hoàn kho", "Checkout đã trừ tồn kho, nhưng khi đơn chuyển sang CANCELLED, OrderService hiện không cộng lại stock. Điều này làm tồn kho giảm sai sau mỗi đơn bị hủy. Cần hoàn kho đúng một lần trong cùng transaction và có cờ hoặc lịch sử chống hoàn trùng.", "red"),
        p("Snapshot đơn hàng", "H2"),
        p("Order item giữ tên, giá và thông tin sản phẩm tại thời điểm mua. Vì vậy nếu admin đổi giá hoặc xóa mềm sản phẩm, hóa đơn cũ vẫn hiển thị đúng. Đây là một điểm thiết kế tốt cho hệ thống thương mại điện tử."),
    ]

    story += [PageBreak()]
    story += section_title("7", "Luồng realtime với Laravel Reverb và Echo")
    story += [
        p("Realtime không có nghĩa là database tự đẩy thẳng dữ liệu lên trình duyệt. Hệ thống đi qua event, queue, WebSocket server và JavaScript listener."),
        RealtimeSequence(),
        p("Sơ đồ 2. Luồng đơn mới từ checkout đến dashboard admin", "Caption"),
        p("Các event chính", "H2"),
        data_table(
            ["Event", "Kênh", "Ai nhận", "Tác động giao diện"],
            [
                ["order.created", "private-admins", "Admin đã xác thực", "Tăng KPI tổng đơn, chèn đơn mới nếu danh sách phù hợp, hiển thị toast/link."],
                ["order.status.updated", "private-orders.{id}", "Chủ đơn hoặc admin", "Cập nhật status pill, timeline và toast ở trang đơn."],
                ["order.status.updated", "private-admins", "Admin", "Cập nhật dashboard/danh sách đơn mà không reload."],
            ],
            [37 * mm, 38 * mm, 43 * mm, 58 * mm],
            small=True,
        ),
        p("Vì sao cần nhiều tiến trình", "H2"),
        bullet("Laravel HTTP server nhận request web và trả HTML/JSON."),
        bullet("Queue worker lấy broadcast job từ bảng jobs và thực thi."),
        bullet("Reverb giữ kết nối WebSocket với trình duyệt và phát payload đúng private channel."),
        bullet("Vite chỉ cần ở chế độ phát triển; khi deploy nên build asset tĩnh bằng npm run build."),
        callout("Nếu danh sách vẫn không tự cập nhật", "Kiểm tra lần lượt: Echo có kết nối không, private channel có trả 200 không, bảng jobs có bị dồn không, queue worker có chạy không, Reverb có lắng nghe cổng 8080 không, VITE_REVERB_* có đúng host/scheme/port không, và asset đã được build lại chưa.", "blue"),
        p("An toàn realtime", "H2"),
        p("Kênh orders.{id} chỉ cho chủ đơn hoặc admin; kênh admins chỉ cho admin. Event OrderCreated chỉ dispatch sau khi transaction commit. Hai quyết định này ngăn lộ dữ liệu đơn và ngăn giao diện nhận bản ghi chưa thực sự tồn tại."),
    ]

    story += [PageBreak()]
    story += section_title("8", "CRM, loyalty và marketing automation")
    story += [
        p("Các module này giúp hệ thống vượt khỏi CRUD bằng cách sử dụng dữ liệu giao dịch để phân tích và chăm sóc khách hàng."),
        p("Customer 360 và phân khúc", "H2"),
        data_table(
            ["Chỉ số", "Cách hiểu"],
            [
                ["Tổng chi tiêu", "Tổng giá trị đơn COMPLETED."],
                ["Số đơn", "Tách tổng số đơn và số đơn hoàn thành."],
                ["AOV", "Giá trị đơn hàng trung bình trên các đơn hoàn thành."],
                ["Recency", "Khoảng thời gian từ đơn gần nhất; dùng nhận diện khách không hoạt động."],
                ["Frequency", "Tần suất/số lượng mua; dùng xác định loyal/active."],
                ["Monetary", "Giá trị chi tiêu; dùng xác định high value."],
                ["Sở thích", "Danh mục và thương hiệu xuất hiện nhiều trong lịch sử mua."],
            ],
            [46 * mm, 130 * mm],
        ),
        p("Thứ tự ưu tiên segment", "H3"),
        p("INACTIVE (>90 ngày) -> HIGH_VALUE (vượt ngưỡng cấu hình) -> LOYAL (>=5 đơn hoàn thành) -> ACTIVE (>=2 đơn hoàn thành) -> NEW. Thứ tự quan trọng vì một khách có thể thỏa nhiều điều kiện."),
        p("Loyalty", "H2"),
        p("Điểm được tính bằng floor(total / 10.000), chỉ khi đơn COMPLETED. Hệ thống khóa dòng và dùng cả cờ points_awarded lẫn unique order_id trong lịch sử điểm để chống cộng hai lần khi admin thao tác lặp hoặc request bị retry."),
        p("Nhắc giỏ hàng bỏ quên", "H2"),
        data_table(
            ["Bước", "Xử lý"],
            [
                ["1", "Scheduler chạy lệnh abandoned-cart-reminders mỗi ngày lúc 08:00 theo timezone ứng dụng."],
                ["2", "Tìm giỏ còn item và không cập nhật trong ít nhất 24 giờ."],
                ["3", "Kiểm tra log để không gửi lại cho cùng mốc cart_updated_at đã thành công."],
                ["4", "Tạo email theo locale khách hàng; ghi log success/failed."],
                ["5", "Admin có thể kích hoạt thủ công qua giao diện và cùng dùng một service."],
            ],
            [15 * mm, 161 * mm],
        ),
        callout("Sai lệch múi giờ hiện tại", "config/app.php đang cố định UTC. Vì vậy lịch 08:00 thực tế tương ứng 15:00 tại Việt Nam (UTC+7), không phải 08:00 giờ Việt Nam. Nên đọc timezone từ APP_TIMEZONE và đặt Asia/Ho_Chi_Minh.", "red"),
        callout("Hiệu năng CRM", "Danh sách customer hiện gọi customer360 cho từng người và nạp nhiều quan hệ, dễ tạo N+1 query. Với 12 khách demo không đáng kể; khi mở rộng cần aggregate query/eager loading/cache.", "orange"),
    ]

    story += [PageBreak()]
    story += section_title("9", "Mô hình dữ liệu và toàn vẹn")
    story += [
        p("Mô hình dữ liệu bao phủ tốt nghiệp vụ cốt lõi và giữ được lịch sử giao dịch."),
        data_table(
            ["Nhóm bảng", "Bảng/đối tượng chính", "Vai trò"],
            [
                ["Tài khoản", "users, password_reset_tokens, sessions", "Định danh, phân quyền, locale, đăng nhập và reset mật khẩu."],
                ["Danh mục", "categories, brands, products, product_images, tags, product_tag", "Thông tin sản phẩm, thuộc tính PC, ảnh, nhãn và tồn kho."],
                ["Hành vi", "product_views", "Dữ liệu xem phục vụ đề xuất và thống kê."],
                ["Giỏ", "carts, cart_items", "Giỏ theo user và số lượng sản phẩm."],
                ["Đơn", "orders, order_items, order_status_histories", "Đơn hàng, snapshot chi tiết và timeline trạng thái."],
                ["Loyalty", "point_histories", "Lịch sử cộng/trừ điểm và liên kết đơn."],
                ["Marketing", "marketing_automation_logs", "Chống gửi lặp và audit kết quả automation."],
                ["Hạ tầng", "jobs, job_batches, failed_jobs, cache", "Queue database, retry và cache/lock."],
            ],
            [31 * mm, 67 * mm, 78 * mm],
        ),
        p("Thuộc tính chuyên biệt cho PC", "H2"),
        p("Product có component_type, socket, memory_type, form_factor, wattage, recommended_psu_wattage, tdp, length_mm, max_gpu_length_mm, warranty_months và technical_specs. Cấu trúc này đủ cho compatibility rule hiện tại."),
        p("Cơ chế bảo vệ dữ liệu đã có", "H2"),
        bullet("Migration quản lý cấu trúc và tất cả 11 migration hiện đã chạy."),
        bullet("Checkout và loyalty dùng transaction + row lock."),
        bullet("Order item snapshot bảo toàn dữ liệu lịch sử."),
        bullet("Product soft delete giúp không phá đơn cũ."),
        bullet("Unique order_id ở point history chống cộng điểm trùng."),
        p("Điểm cần bổ sung", "H2"),
        bullet("Thêm cơ chế inventory movement hoặc cờ stock_restored để hủy đơn hoàn kho đúng một lần."),
        bullet("Cân nhắc bảng pc_builds/pc_build_items nếu muốn người dùng lưu và chia sẻ cấu hình; hiện builder chủ yếu là trạng thái tạm."),
        bullet("Bổ sung index phục vụ search/filter phổ biến và thống kê CRM khi dữ liệu tăng."),
    ]

    story += [PageBreak()]
    story += section_title("10", "Bảo mật và quyền truy cập")
    story += [
        p("Hệ thống có nền tảng bảo mật Laravel tốt, nhưng một điểm cấu hình API có mức rủi ro cao và môi trường public hiện chưa được harden."),
        p("Điểm đang làm tốt", "H2"),
        data_table(
            ["Cơ chế", "Ý nghĩa"],
            [
                ["Hash mật khẩu", "Không lưu mật khẩu dạng rõ; dùng cơ chế hash chuẩn của Laravel."],
                ["Session lifecycle", "Regenerate session sau login; invalidate và regenerate token khi logout."],
                ["Throttle", "Giới hạn login 5 lần/phút, quên mật khẩu 3 lần/phút."],
                ["Validation", "Request đầu vào được validate phía server."],
                ["Ownership/admin", "Khách chỉ xem dữ liệu của mình; route admin có middleware riêng."],
                ["Blade escaping", "Giảm nguy cơ XSS khi in dữ liệu thông thường."],
                ["Private channels", "Broadcast đơn hàng yêu cầu xác thực và kiểm tra quyền."],
                ["Reset token", "Token reset được hash và hết hạn sau 60 phút."],
            ],
            [43 * mm, 133 * mm],
        ),
        callout("P0: API session nhưng miễn CSRF", "bootstrap/app.php đang loại trừ api/* khỏi CSRF, trong khi nhiều API route lại dùng middleware web + auth bằng session cookie. Kẻ tấn công có thể lợi dụng trình duyệt đã đăng nhập để gửi request thay đổi dữ liệu. Chọn một trong hai hướng: giữ session cookie và bật CSRF cho API, hoặc chuyển API sang Sanctum/bearer token đúng nghĩa.", "red"),
        callout("P0: public URL nhưng APP_DEBUG bật", "Ứng dụng đang dùng URL Cloudflare tạm trong khi APP_ENV=local và APP_DEBUG=true. Nếu lỗi xảy ra, debug page có thể làm lộ đường dẫn, cấu hình hoặc stack trace. Trước khi chia sẻ: APP_ENV=production, APP_DEBUG=false, APP_URL đúng URL public và chạy php artisan optimize.", "red"),
        p("Các thiếu hụt khác", "H2"),
        bullet("Chưa bật xác minh email."),
        bullet("Tài khoản demo/mật khẩu trong README và seeder không được giữ nguyên khi public."),
        bullet("Chưa có CSP rõ ràng; giao diện phụ thuộc CDN Bootstrap, icon, font và ảnh ngoài."),
        bullet("Chưa thấy chiến lược backup, log rotation, giám sát lỗi và cảnh báo queue thất bại."),
    ]

    story += [PageBreak()]
    story += section_title("11", "Kiểm thử và chất lượng mã nguồn")
    story += [
        p("Bộ test dùng SQLite in-memory, queue sync, mail array, broadcast null và session/cache array. Cách này giúp test nhanh và không phá dữ liệu MySQL local, nhưng không kiểm chứng kết nối Reverb hay queue worker thật."),
        data_table(
            ["Nhóm test", "Kết quả"],
            [
                ["Authentication", "4 pass"],
                ["Commerce", "2 pass"],
                ["CRM/Automation", "2 pass"],
                ["PC Builder", "1 pass, 2 fail do HTTP 419/CSRF"],
                ["PC catalog seeder", "1 pass"],
                ["Product/Search/Recommendation", "2 pass"],
                ["Realtime", "2 pass"],
                ["Smoke + Unit", "2 pass"],
                ["Tổng", "16 pass, 2 fail, 92 assertion, khoảng 20 giây"],
            ],
            [75 * mm, 101 * mm],
        ),
        p("Cách hiểu kết quả", "H2"),
        bullet("16 test pass cho thấy các module chính có kiểm tra tự động và kiến trúc đủ testable."),
        bullet("2 test fail có cùng nguyên nhân 419, không nên che giấu hoặc bỏ qua. Cần thêm CSRF token phù hợp cho request test hoặc cấu hình test đúng với route web."),
        bullet("Test realtime hiện kiểm tra event/channel/payload ở mức backend, chưa phải kiểm thử end-to-end trình duyệt."),
        bullet("Chưa có test cho hoàn kho khi hủy đơn; nên viết test trước khi sửa để chặn regression."),
        p("Rủi ro quản lý phiên bản", "H2"),
        callout("Workspace có nhiều thay đổi chưa được commit", "Commit gần nhất quan sát được là fd1761f (18/07/2026, SearchBar), trong khi phần lớn hệ thống hiện tại đang modified/untracked. Nếu máy lỗi hoặc chỉnh nhầm, rất khó quay lại mốc ổn định. Cần commit theo nhóm chức năng và tạo tag trước buổi bảo vệ.", "orange"),
        p("Bộ test tối thiểu nên bổ sung", "H2"),
        bullet("Hủy đơn hoàn kho đúng một lần, kể cả request lặp."),
        bullet("Checkout đồng thời khi tồn kho chỉ còn 1."),
        bullet("API state-changing bị từ chối khi thiếu CSRF hoặc token."),
        bullet("Browser test: live search, build hợp lệ/không hợp lệ, checkout và admin nhận realtime."),
        bullet("Scheduler không gửi email abandoned cart trùng."),
    ]

    story += [PageBreak()]
    story += section_title("12", "Đánh giá UI/UX và khả năng tiếp cận")
    story += [
        p("Giao diện hiện đạt mức tốt đối với niên luận: không còn cảm giác CRUD thuần túy, visual hierarchy rõ, màu xanh nhất quán, CTA nổi bật và bố cục PC Builder có tính sản phẩm."),
        data_table(
            ["Tiêu chí", "Nhận xét"],
            [
                ["Visual hierarchy", "Hero, CTA, card, tiêu đề section và màu trạng thái rõ. Whitespace tương đối thoáng."],
                ["Responsive", "Ở viewport khoảng 1137px, navbar chuyển sang dạng thu gọn; grid và builder vẫn giữ cấu trúc tốt."],
                ["Search UX", "Có loading, empty, error, hover/focus và điều hướng bàn phím."],
                ["PC Builder", "Hero màu đậm, tiến độ 0/8, slot bắt buộc/tùy chọn và summary dễ hiểu."],
                ["Accessibility", "Có skip link, label, heading và một số aria-live/visually-hidden; cần audit WCAG đầy đủ hơn."],
                ["Tính nhất quán", "Phần lớn đã chuyển sang ELITE PC nhưng trang login, email và bản dịch EN vẫn còn ngôn ngữ sưu tầm/ELITE COLLECT."],
            ],
            [43 * mm, 133 * mm],
        ),
        p("Các điểm nên hoàn thiện", "H2"),
        bullet("Đổi toàn bộ nội dung cũ: Elite Collect, collector, collectibles, bộ sưu tập, support@elitecollect.test và prefix EC-."),
        bullet("Thống nhất logo/brand trong email, footer, title, OpenAPI, .env.example và dữ liệu seed."),
        bullet("Giảm phụ thuộc tài nguyên ngoài: self-host font/icon hoặc có fallback; lưu ảnh sản phẩm nội bộ/object storage."),
        bullet("Admin hiện nhập URL ảnh; nên thêm upload, validate MIME/kích thước và quản lý ảnh."),
        bullet("Thêm skeleton loading cho các khu vực tải dữ liệu và test màu status pill ở chế độ high contrast."),
        callout("Đánh giá chung UI", "Trang chủ và PC Builder đủ đẹp để demo như một sản phẩm thật. Vấn đề lớn nhất không nằm ở bố cục mà ở tính nhất quán thương hiệu và các trạng thái chưa được kiểm thử end-to-end.", "green"),
    ]

    story += [PageBreak()]
    story += section_title("13", "Hướng dẫn chạy hệ thống local")
    story += [
        p("Có hai cách chạy. Cách A dùng một lệnh tổng hợp, tiện khi phát triển. Cách B mở từng tiến trình riêng, dễ quan sát lỗi và phù hợp khi demo realtime."),
        p("Cách A - một terminal", "H2"),
        p("composer run dev", "CodeVN"),
        p("Script này dùng concurrently để khởi động đồng thời Laravel HTTP server, queue listener, Reverb, trình xem log và Vite. Nếu một tiến trình thoát với code 1, script sẽ gửi tín hiệu dừng các tiến trình còn lại; dòng SIGTERM khi đó là hậu quả của cơ chế dừng nhóm, không nhất thiết là lỗi gốc."),
        p("Cách B - nhiều terminal, dễ chẩn đoán", "H2"),
        data_table(
            ["Terminal", "Lệnh", "Mục đích"],
            [
                ["1", p("php artisan serve", "TableCellSmall"), "Chạy website Laravel tại 127.0.0.1:8000."],
                ["2", p("php artisan queue:work --sleep=3 --tries=3 --timeout=90", "TableCellSmall"), "Xử lý broadcast/job trong database queue."],
                ["3", p("php artisan reverb:start --host=127.0.0.1 --port=8080", "TableCellSmall"), "Mở WebSocket server cho realtime."],
                ["4", p("npm run dev", "TableCellSmall"), "Chạy Vite dev server, tự build lại CSS/JS khi sửa mã."],
                ["5 tùy chọn", p("php artisan schedule:work", "TableCellSmall"), "Giữ scheduler chạy và kích hoạt lệnh theo lịch."],
            ],
            [22 * mm, 84 * mm, 70 * mm],
            small=True,
        ),
        p("Nếu chỉ thay composer run dev bằng php artisan serve", "H2"),
        p("Website HTML vẫn mở được, nhưng realtime sẽ không hoạt động nếu thiếu queue worker và Reverb; CSS/JS mới sửa cũng không được build nếu không chạy Vite hoặc npm run build. Vì vậy php artisan serve chỉ thay phần HTTP server, không thay toàn bộ composer run dev."),
        p("Khởi tạo dự án lần đầu", "H2"),
        data_table(
            ["Thứ tự", "Lệnh", "Kết quả"],
            [
                ["1", p("composer install", "TableCellSmall"), "Cài thư viện PHP theo composer.lock."],
                ["2", p("npm install", "TableCellSmall"), "Cài thư viện frontend theo package-lock.json."],
                ["3", "Tạo .env từ .env.example", "Tạo cấu hình riêng cho máy; không commit .env."],
                ["4", p("php artisan key:generate", "TableCellSmall"), "Sinh APP_KEY để mã hóa cookie/session."],
                ["5", p("php artisan migrate --seed", "TableCellSmall"), "Tạo bảng và dữ liệu demo. Không chạy bừa trên DB production có dữ liệu thật."],
                ["6", p("npm run build", "TableCellSmall"), "Đóng gói asset production vào public/build."],
            ],
            [18 * mm, 75 * mm, 83 * mm],
            small=True,
        ),
    ]

    story += [PageBreak()]
    story += section_title("14", "Giải thích các lệnh thường gặp")
    command_rows = [
        ["composer install", "Cài dependency PHP đúng phiên bản khóa trong composer.lock.", "Lần đầu clone hoặc composer.lock thay đổi."],
        ["composer run dev", "Chạy nhiều tiến trình dev song song qua script trong composer.json.", "Phát triển local; đọc lỗi đầu tiên trước chuỗi SIGTERM."],
        ["npm install", "Cài dependency frontend và có thể cập nhật lock theo quy tắc npm.", "Lần đầu cài; trên CI thường ưu tiên npm ci."],
        ["npm ci", "Cài sạch đúng package-lock.json, không tự sửa lock.", "CI/deploy tái lập được."],
        ["npm run dev", "Chạy Vite với hot reload.", "Chỉ phát triển; không cần ở production."],
        ["npm run build", "Build/minify JS và CSS vào public/build.", "Trước deploy hoặc sau khi sửa asset."],
        ["php artisan serve", "Server PHP phát triển của Laravel.", "Local; không phải web server production."],
        ["php artisan migrate", "Chạy migration chưa áp dụng.", "Sau khi cập nhật mã; backup DB production trước."],
        ["php artisan migrate --seed", "Chạy migration rồi gọi seeder.", "Dữ liệu demo/local; cẩn thận production."],
        ["php artisan migrate:status", "Liệt kê migration đã/chưa chạy.", "Chẩn đoán schema, không sửa dữ liệu."],
        ["php artisan queue:work", "Worker lâu dài lấy job từ queue; hỗ trợ sleep/tries/timeout.", "Demo realtime và production."],
        ["php artisan queue:listen", "Khởi động framework lại mỗi job, dễ dev nhưng chậm hơn queue:work.", "Local; script dev hiện dùng biến thể này."],
        ["php artisan reverb:start", "Mở WebSocket server Laravel Reverb.", "Bắt buộc cho Echo realtime."],
        ["php artisan schedule:work", "Tiến trình local kiểm tra lịch liên tục.", "Local/demo automation."],
        ["php artisan schedule:run", "Chạy một lần các task đến hạn.", "Cron production gọi mỗi phút."],
        ["php artisan optimize:clear", "Xóa cache config, route, view và event.", "Sau khi đổi .env hoặc gặp cache cũ."],
        ["php artisan optimize", "Tạo cache tối ưu cho config/route/event/view.", "Deploy production sau khi cấu hình đúng."],
        ["php artisan test", "Chạy PHPUnit/Pest test suite.", "Trước commit, deploy và bảo vệ."],
        ["php artisan route:list", "Liệt kê route, method, middleware.", "Kiểm tra endpoint và quyền."],
        ["docker compose up -d", "Khởi động service trong compose ở chế độ nền.", "Chỉ dùng nếu đã cài Docker và có compose file."],
        ["cloudflared tunnel --url http://127.0.0.1:8000", "Tạo Quick Tunnel public tạm đến web local.", "Demo ngắn; URL đổi khi chạy lại."],
        ["Test-NetConnection 127.0.0.1 -Port 8080", "Kiểm tra Windows có kết nối được tới cổng Reverb.", "Chẩn đoán realtime; không khởi động dịch vụ."],
    ]
    story += [
        data_table(["Lệnh", "Lệnh làm gì", "Khi nào dùng"], command_rows, [65 * mm, 72 * mm, 39 * mm], small=True),
        Spacer(1, 3 * mm),
        callout("Các tham số lạ", "<b>--sleep=3</b>: chờ 3 giây khi queue rỗng. <b>--tries=3</b>: job lỗi được thử tối đa 3 lần. <b>--timeout=90</b>: kill job vượt 90 giây. <b>--host</b>/<b>--port</b>: địa chỉ và cổng lắng nghe. <b>-d</b> trong Docker: chạy nền. <b>--seed</b>: chạy dữ liệu mẫu sau migration.", "blue"),
    ]

    story += [PageBreak()]
    story += section_title("15", "Triển khai miễn phí bằng Cloudflare Quick Tunnel")
    story += [
        p("Quick Tunnel phù hợp để demo ngắn từ máy cá nhân, không phải hosting production. Máy phải bật và các tiến trình Laravel/queue/Reverb phải tiếp tục chạy."),
        p("Luồng đề xuất", "H2"),
        data_table(
            ["Bước", "Thao tác", "Giải thích"],
            [
                ["1", "Đặt APP_ENV=production, APP_DEBUG=false, APP_LOCALE=vi, timezone Asia/Ho_Chi_Minh.", "Không public debug và chạy lịch đúng giờ Việt Nam."],
                ["2", p("npm run build", "TableCellSmall"), "Dùng asset tĩnh; không phụ thuộc Vite dev server từ Internet."],
                ["3", p("php artisan optimize:clear", "TableCellSmall"), "Xóa cache cấu hình cũ."],
                ["4", "Chạy Laravel, queue worker và Reverb ở ba terminal.", "Web + broadcast job + WebSocket đều cần hoạt động."],
                ["5", p("cloudflared tunnel --url http://127.0.0.1:8000", "TableCellSmall"), "Nhận URL https tạm cho website."],
                ["6", "Cấu hình host/scheme Reverb public và tunnel riêng cổng 8080 nếu cần realtime qua Internet.", "Trình duyệt ngoài máy phải truy cập được WebSocket, không thể trỏ 127.0.0.1."],
                ["7", "Mở URL bằng 4G hoặc máy khác, test đăng nhập, build, checkout và realtime.", "Xác nhận không chỉ hoạt động do session/cache trên máy dev."],
            ],
            [13 * mm, 94 * mm, 69 * mm],
            small=True,
        ),
        callout("Giới hạn quan trọng", "Quick Tunnel tạo URL ngẫu nhiên và có thể thay đổi mỗi lần chạy. Nếu dùng domain ổn định, cần Cloudflare Named Tunnel hoặc hosting thật. Nếu máy ngủ/tắt, website dừng. Không nên dùng cho dữ liệu khách hàng thật.", "orange"),
        p("Cấu hình production tối thiểu", "H2"),
        data_table(
            ["Biến", "Giá trị khuyến nghị"],
            [
                ["APP_NAME", "ELITE PC"],
                ["APP_ENV", "production"],
                ["APP_DEBUG", "false"],
                ["APP_URL", "URL https public hiện tại"],
                ["APP_LOCALE", "vi"],
                ["APP_TIMEZONE", "Asia/Ho_Chi_Minh (và config/app.php phải đọc biến này)"],
                ["SESSION_SECURE_COOKIE", "true khi toàn bộ truy cập qua https"],
                ["REVERB/VITE_REVERB", "Host public WebSocket, scheme https/wss, cổng phù hợp"],
            ],
            [55 * mm, 121 * mm],
        ),
    ]

    story += [PageBreak()]
    story += section_title("16", "Danh sách vấn đề và lộ trình sửa")
    story += [
        p("Các mục dưới đây được sắp theo ảnh hưởng, không theo độ dễ."),
        data_table(
            ["Ưu tiên", "Vấn đề", "Hành động đề xuất", "Tiêu chí hoàn tất"],
            [
                ["P0", "Public Quick Tunnel khi debug/local bật.", "Chuyển production, debug false, URL/secure cookie đúng, xóa cache.", "Trang lỗi không lộ stack trace; login/session ổn qua https."],
                ["P0", "API dùng session nhưng api/* miễn CSRF.", "Bật CSRF cho API cookie hoặc chuyển Sanctum/bearer token.", "Request thay đổi dữ liệu thiếu token bị từ chối."],
                ["P0", "Hủy đơn không hoàn tồn kho.", "Thêm stock restore idempotent trong transaction và test.", "Hủy một/lặp nhiều lần chỉ hoàn đúng số lượng ban đầu."],
                ["P0", "2 test PC Builder fail 419.", "Sửa test request có CSRF đúng ngữ cảnh hoặc test qua route phù hợp.", "php artisan test: 18/18 pass."],
                ["P0", "Branding/domain tài liệu không đồng nhất.", "Đổi Elite Collect/collector/EC- và cập nhật tên đề tài.", "Không còn chuỗi cũ trong UI, mail, config, docs."],
                ["P0", "Nhiều thay đổi chưa commit.", "Commit theo module, tạo tag mốc demo và backup remote/private.", "Workspace sạch hoặc chỉ còn thay đổi có chủ đích."],
                ["P1", "README/OpenAPI/architecture lệch mã.", "Viết lại theo PC components, MySQL local và endpoint hiện hành.", "Tài liệu khớp route/config thực tế."],
                ["P1", "Email đồng bộ và SMTP demo.", "Đưa email vào queue, cấu hình SMTP thật, retry/failure log.", "Checkout không chậm do mail; mail test đến hộp thư."],
                ["P1", "Chưa upload ảnh.", "Storage pipeline, MIME/size validation, fallback image.", "Admin tải ảnh an toàn, không cần URL ngoài."],
                ["P1", "Thiếu E2E/browser test.", "Thêm test search, builder, checkout, realtime và admin workflow.", "Luồng chính chạy tự động trên môi trường CI."],
                ["P2", "Search/recommendation/CRM chưa tối ưu.", "Index, aggregate query, eager loading, cache, full-text.", "Query count và latency ổn khi dữ liệu tăng."],
                ["P2", "Thanh toán còn COD/chuyển khoản.", "Tích hợp sandbox gateway, webhook idempotent.", "Thanh toán và đối soát có test."],
                ["P2", "Thiếu monitoring/backup.", "Theo dõi lỗi, queue, DB backup và restore drill.", "Có cảnh báo và khôi phục thử thành công."],
            ],
            [15 * mm, 45 * mm, 70 * mm, 46 * mm],
            small=True,
        ),
    ]

    story += [PageBreak()]
    story += section_title("17", "Kịch bản demo và kiểm tra trước bảo vệ")
    story += [
        p("Một kịch bản demo ngắn, đi đúng điểm mạnh của hệ thống:"),
        data_table(
            ["Phút", "Thao tác", "Điểm cần giải thích"],
            [
                ["0-1", "Mở trang chủ, đổi VI/EN, thử responsive.", "Visual hierarchy, i18n và thiết kế sản phẩm thật."],
                ["1-2", "Gõ tìm kiếm, dùng phím mũi tên chọn gợi ý.", "Debounce, API JSON, loading/empty/error."],
                ["2-4", "Mở PC Builder, chọn cấu hình sai rồi sửa đúng.", "Compatibility rule chạy server-side và ước tính PSU."],
                ["4-5", "Thêm cả build vào giỏ và checkout.", "Tính lại giá, transaction, lock tồn kho và snapshot đơn."],
                ["5-6", "Đặt admin cạnh cửa sổ khách; tạo đơn.", "Admin nhận order.created qua queue + Reverb + Echo."],
                ["6-7", "Admin đổi trạng thái; quan sát khách cập nhật.", "Private channel, status pill, timeline và toast."],
                ["7-8", "Mở Customer 360/loyalty/automation.", "RFM, segment, chống cộng điểm trùng và nhắc giỏ hàng."],
            ],
            [17 * mm, 79 * mm, 80 * mm],
            small=True,
        ),
        p("Checklist trước khi demo", "H2"),
        data_table(
            ["Kiểm tra", "Đạt khi"],
            [
                ["Cấu hình", "APP_DEBUG=false nếu chia sẻ Internet; locale/timezone/URL đúng."],
                ["Database", "Migration đầy đủ; dữ liệu demo hợp lệ; tồn kho đủ cho cấu hình demo."],
                ["Tài khoản", "Đăng nhập admin/customer bằng credential đã xác minh, không chỉ dựa README cũ."],
                ["Asset", "npm run build thành công và public/build/manifest.json tồn tại."],
                ["Tiến trình", "Laravel 8000, Reverb 8080 và queue worker đều đang chạy."],
                ["Realtime", "Network có WebSocket connected; jobs không dồn; admin nhận đơn mới."],
                ["Test", "php artisan test xanh toàn bộ."],
                ["Internet", "Nếu dùng tunnel, test bằng 4G/máy khác; URL và WebSocket đều https/wss."],
                ["Backup", "Có commit/tag demo và bản sao database/mã nguồn."],
            ],
            [49 * mm, 127 * mm],
        ),
        callout("Cách trả lời khi giảng viên hỏi realtime", "Laravel phát event sau khi đơn được commit. Database queue giữ job, worker xử lý job và chuyển cho Reverb. Reverb gửi dữ liệu qua WebSocket vào private channel. Laravel Echo trên trình duyệt lắng nghe event rồi sửa DOM, vì vậy dashboard cập nhật không cần tải lại trang.", "purple"),
    ]

    story += [PageBreak()]
    story += section_title("18", "Kết luận")
    story += [
        p("ELITE PC hiện là một nền tảng niên luận có phạm vi tốt và câu chuyện sản phẩm rõ: người dùng không chỉ mua linh kiện mà còn được hỗ trợ xây cấu hình tương thích; quản trị viên có dashboard realtime, CRM, loyalty và automation. Kiến trúc service, transaction, row lock, order snapshot và private broadcast channel cho thấy mức độ đầu tư vượt CRUD."),
        p("Điểm yếu tập trung ở giai đoạn hoàn thiện: tên miền/branding và tài liệu chưa theo kịp việc đổi đề tài; môi trường public còn bật debug; API session miễn CSRF; hủy đơn không hoàn kho; hai test còn đỏ; và nhiều thay đổi chưa có mốc version control an toàn."),
        callout("Đề xuất quyết định", "Giữ hướng đề tài linh kiện PC + PC Builder. Dành vòng hoàn thiện tiếp theo cho sáu mục P0, không mở rộng thêm tính năng mới. Khi toàn bộ test xanh, hủy đơn hoàn kho đúng, cấu hình public an toàn và tài liệu đồng nhất, hệ thống sẽ ở trạng thái rất phù hợp để bảo vệ niên luận.", "green"),
        p("Thứ tự hành động ngắn gọn", "H2"),
        data_table(
            ["Thứ tự", "Việc làm"],
            [
                ["1", "Tắt debug public, sửa locale/timezone/APP_NAME và xác minh tài khoản demo."],
                ["2", "Sửa mô hình CSRF/API và viết test bảo mật."],
                ["3", "Sửa hoàn kho khi hủy đơn, thêm test idempotency."],
                ["4", "Sửa 2 test PC Builder để đạt 18/18 pass."],
                ["5", "Đồng bộ toàn bộ branding, README, architecture và OpenAPI."],
                ["6", "Commit/tag/backup rồi chạy lại checklist demo bằng thiết bị ngoài."],
            ],
            [22 * mm, 154 * mm],
        ),
        Spacer(1, 8 * mm),
        HRFlowable(width="100%", thickness=1, color=LINE, spaceAfter=8),
        p("Phụ lục nguồn đối chiếu", "H2"),
        p("Các nhóm tệp chính đã được dùng để đối chiếu: routes/web.php, routes/channels.php, bootstrap/app.php, config/app.php, config/reverb.php, app/Http/Controllers, app/Services, app/Events, app/Models, database/migrations, database/seeders, resources/views, resources/js/app.js, tests, composer.json, package.json, README.md, docs/ARCHITECTURE.md và docs/openapi.yaml.", "BodySmall"),
        p("Báo cáo phản ánh trạng thái tại thời điểm đánh giá. Sau mỗi lần sửa mã, nên chạy lại migration status, route list, test suite và checklist demo để xác nhận.", "BodySmall"),
    ]
    return story


def build_pdf():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = ReportDocTemplate(
        str(OUT), pagesize=A4,
        leftMargin=17 * mm, rightMargin=17 * mm,
        topMargin=22 * mm, bottomMargin=19 * mm,
        title="Báo cáo đánh giá hệ thống ELITE PC",
        author="Codex - phân tích workspace hiện tại",
        subject="Niên luận cơ sở - thương mại điện tử linh kiện PC và PC Builder",
    )
    doc.multiBuild(build_story())
    print(OUT)


if __name__ == "__main__":
    build_pdf()
