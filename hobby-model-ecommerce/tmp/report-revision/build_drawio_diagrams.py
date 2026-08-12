from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Tuple
from xml.etree.ElementTree import Element, SubElement, ElementTree
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
DRAWIO_DIR = ROOT / "drawio"
PNG_DIR = ROOT / "diagram_png"
DRAWIO_DIR.mkdir(parents=True, exist_ok=True)
PNG_DIR.mkdir(parents=True, exist_ok=True)

W, H = 1800, 1050
BLACK = "#000000"
WHITE = "#FFFFFF"
LIGHT = "#F2F2F2"
MID = "#D9D9D9"


@dataclass
class Node:
    key: str
    x: int
    y: int
    w: int
    h: int
    title: str
    subtitle: str = ""
    shape: str = "rect"
    fill: str = WHITE
    stroke_width: int = 3
    font_size: int = 31
    bold: bool = True


@dataclass
class Edge:
    source: str
    target: str
    label: str = ""
    dashed: bool = False


@dataclass
class Diagram:
    slug: str
    nodes: List[Node] = field(default_factory=list)
    edges: List[Edge] = field(default_factory=list)
    note: str = ""


def font(size: int, bold: bool = False):
    path = Path(r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf")
    return ImageFont.truetype(str(path), size=size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_width: int) -> List[str]:
    if not text:
        return []
    result = []
    for raw in text.split("\n"):
        words = raw.split()
        if not words:
            result.append("")
            continue
        line = words[0]
        for word in words[1:]:
            test = f"{line} {word}"
            if draw.textbbox((0, 0), test, font=fnt)[2] <= max_width:
                line = test
            else:
                result.append(line)
                line = word
        result.append(line)
    return result


def text_center(draw, box, title, subtitle="", title_size=31, bold=True):
    x, y, w, h = box
    tf = font(title_size, bold)
    sf = font(max(20, title_size - 8), False)
    title_lines = wrap(draw, title, tf, w - 30)
    sub_lines = wrap(draw, subtitle, sf, w - 34)
    title_h = len(title_lines) * (title_size + 5)
    sub_h = len(sub_lines) * (title_size - 2) if sub_lines else 0
    gap = 13 if sub_lines else 0
    total = title_h + gap + sub_h
    cy = y + (h - total) / 2
    for line in title_lines:
        bb = draw.textbbox((0, 0), line, font=tf)
        draw.text((x + (w - (bb[2] - bb[0])) / 2, cy), line, fill=BLACK, font=tf)
        cy += title_size + 5
    if sub_lines:
        cy += gap
        for line in sub_lines:
            bb = draw.textbbox((0, 0), line, font=sf)
            draw.text((x + (w - (bb[2] - bb[0])) / 2, cy), line, fill=BLACK, font=sf)
            cy += title_size - 2


def node_center(n: Node) -> Tuple[float, float]:
    return n.x + n.w / 2, n.y + n.h / 2


def boundary_point(n: Node, toward: Tuple[float, float]) -> Tuple[float, float]:
    cx, cy = node_center(n)
    tx, ty = toward
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    if n.shape == "ellipse":
        rx, ry = n.w / 2, n.h / 2
        scale = 1 / max(abs(dx) / rx, abs(dy) / ry)
        return cx + dx * scale, cy + dy * scale
    scale = 1 / max(abs(dx) / (n.w / 2), abs(dy) / (n.h / 2))
    return cx + dx * scale, cy + dy * scale


def draw_arrow(draw, p1, p2, dashed=False, width=3):
    import math
    if dashed:
        x1, y1 = p1; x2, y2 = p2
        length = math.hypot(x2-x1, y2-y1)
        if length:
            ux, uy = (x2-x1)/length, (y2-y1)/length
            step = 22
            for start in range(0, int(length)-18, step):
                a = (x1 + ux*start, y1 + uy*start)
                b = (x1 + ux*min(start+12, length), y1 + uy*min(start+12, length))
                draw.line([a, b], fill=BLACK, width=width)
    else:
        draw.line([p1, p2], fill=BLACK, width=width)
    angle = math.atan2(p2[1]-p1[1], p2[0]-p1[0])
    size = 16
    left = (p2[0]-size*math.cos(angle-0.55), p2[1]-size*math.sin(angle-0.55))
    right = (p2[0]-size*math.cos(angle+0.55), p2[1]-size*math.sin(angle+0.55))
    draw.polygon([p2, left, right], fill=BLACK)


def render_png(d: Diagram, path: Path):
    image = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(image)
    by_key = {n.key: n for n in d.nodes}

    for e in d.edges:
        s, t = by_key[e.source], by_key[e.target]
        sc, tc = node_center(s), node_center(t)
        p1, p2 = boundary_point(s, tc), boundary_point(t, sc)
        draw_arrow(draw, p1, p2, dashed=e.dashed)
        if e.label:
            f = font(22, False)
            mx, my = (p1[0]+p2[0])/2, (p1[1]+p2[1])/2
            bb = draw.textbbox((0, 0), e.label, font=f)
            pad = 6
            draw.rectangle([mx-(bb[2]-bb[0])/2-pad, my-22, mx+(bb[2]-bb[0])/2+pad, my+8], fill=WHITE)
            draw.text((mx-(bb[2]-bb[0])/2, my-19), e.label, fill=BLACK, font=f)

    for n in d.nodes:
        box = [n.x, n.y, n.x+n.w, n.y+n.h]
        if n.shape == "ellipse":
            draw.ellipse(box, fill=n.fill, outline=BLACK, width=n.stroke_width)
        elif n.shape == "diamond":
            pts = [(n.x+n.w/2,n.y),(n.x+n.w,n.y+n.h/2),(n.x+n.w/2,n.y+n.h),(n.x,n.y+n.h/2)]
            draw.polygon(pts, fill=n.fill, outline=BLACK)
            draw.line(pts+[pts[0]], fill=BLACK, width=n.stroke_width)
        else:
            draw.rectangle(box, fill=n.fill, outline=BLACK, width=n.stroke_width)
        text_center(draw, (n.x,n.y,n.w,n.h), n.title, n.subtitle, n.font_size, n.bold)

    if d.note:
        f = font(24, False)
        lines = wrap(draw, d.note, f, W - 180)
        y = H - 80 - len(lines)*30
        for line in lines:
            bb = draw.textbbox((0,0), line, font=f)
            draw.text(((W-(bb[2]-bb[0]))/2, y), line, fill=BLACK, font=f)
            y += 32
    image.save(path, dpi=(220,220), optimize=True)


def drawio_style(n: Node) -> str:
    shape = "ellipse" if n.shape == "ellipse" else "rhombus" if n.shape == "diamond" else "rounded=0"
    return (f"{shape};whiteSpace=wrap;html=1;fillColor={n.fill};strokeColor=#000000;"
            f"fontColor=#000000;fontFamily=Times New Roman;fontSize={n.font_size};"
            f"fontStyle={'1' if n.bold else '0'};strokeWidth={n.stroke_width};align=center;verticalAlign=middle;")


def write_drawio(d: Diagram, path: Path):
    mxfile = Element("mxfile", host="Electron", agent="Codex", version="24.7.17")
    diagram = SubElement(mxfile, "diagram", id=d.slug, name="Page-1")
    model = SubElement(diagram, "mxGraphModel", dx="1800", dy="1050", grid="1", gridSize="10",
                       guides="1", tooltips="1", connect="1", arrows="1", fold="1", page="1",
                       pageScale="1", pageWidth=str(W), pageHeight=str(H), math="0", shadow="0")
    root = SubElement(model, "root")
    SubElement(root, "mxCell", id="0")
    SubElement(root, "mxCell", id="1", parent="0")
    id_map = {}
    for idx, n in enumerate(d.nodes, 2):
        cid = str(idx); id_map[n.key] = cid
        value = f"<b>{n.title}</b>" + (f"<br><font style='font-size: {max(18,n.font_size-8)}px'>{n.subtitle}</font>" if n.subtitle else "")
        cell = SubElement(root, "mxCell", id=cid, value=value, style=drawio_style(n), vertex="1", parent="1")
        SubElement(cell, "mxGeometry", x=str(n.x), y=str(n.y), width=str(n.w), height=str(n.h), **{"as":"geometry"})
    next_id = len(d.nodes) + 2
    for e in d.edges:
        style = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;endArrow=block;endFill=1;strokeColor=#000000;fontColor=#000000;fontFamily=Times New Roman;fontSize=22;"
        if e.dashed:
            style += "dashed=1;"
        cell = SubElement(root, "mxCell", id=str(next_id), value=e.label, style=style, edge="1", parent="1", source=id_map[e.source], target=id_map[e.target])
        SubElement(cell, "mxGeometry", relative="1", **{"as":"geometry"})
        next_id += 1
    ElementTree(mxfile).write(path, encoding="utf-8", xml_declaration=True)


diagrams = [
    Diagram("actors", [
        Node("guest",70,170,260,125,"KHÁCH VÃNG LAI",shape="rect",fill=LIGHT),
        Node("customer",70,440,260,125,"KHÁCH HÀNG",fill=LIGHT),
        Node("admin",70,710,260,125,"QUẢN TRỊ VIÊN",fill=LIGHT),
        Node("catalog",560,115,350,125,"Danh mục và tìm kiếm",shape="ellipse"),
        Node("detail",1110,115,350,125,"Chi tiết và gợi ý",shape="ellipse"),
        Node("cart",560,365,350,125,"Giỏ hàng và checkout",shape="ellipse"),
        Node("builder",1110,365,350,125,"Xây dựng cấu hình PC",shape="ellipse"),
        Node("orders",560,615,350,125,"Đơn hàng và điểm thưởng",shape="ellipse"),
        Node("manage",1110,615,350,125,"Quản trị catalog và đơn",shape="ellipse"),
        Node("crm",1110,830,350,105,"CRM và tự động hóa",shape="ellipse"),
    ], [
        Edge("guest","catalog"), Edge("guest","detail"), Edge("customer","catalog"),
        Edge("customer","cart"), Edge("customer","builder"), Edge("customer","orders"),
        Edge("admin","manage"), Edge("admin","orders"), Edge("admin","crm"),
    ]),
    Diagram("architecture", [
        Node("ui",45,235,270,185,"GIAO DIỆN","Blade · Bootstrap\nVite · JavaScript",fill=LIGHT),
        Node("http",385,235,270,185,"TẦNG HTTP","Route · Middleware\nController · Validation"),
        Node("service",725,235,270,185,"NGHIỆP VỤ","Service layer\nCheckout · Builder · CRM",fill=LIGHT),
        Node("orm",1065,235,270,185,"TRUY CẬP DỮ LIỆU","Eloquent ORM\nTransaction · Lock"),
        Node("db",1405,235,270,185,"CƠ SỞ DỮ LIỆU","MariaDB · InnoDB",fill=LIGHT),
        Node("queue",520,655,285,165,"QUEUE","Database queue\nBroadcast · Email"),
        Node("reverb",895,655,285,165,"REVERB","WebSocket server",fill=LIGHT),
        Node("scheduler",1270,655,285,165,"SCHEDULER","Tác vụ định kỳ"),
    ], [
        Edge("ui","http","HTTP"), Edge("http","service"), Edge("service","orm"), Edge("orm","db","SQL"),
        Edge("service","queue"), Edge("queue","reverb"), Edge("reverb","ui","Echo",dashed=True), Edge("scheduler","db"),
    ]),
    Diagram("erd", [
        Node("users",55,110,290,135,"USERS","PK id\nrole · loyalty_points",fill=LIGHT,font_size=28),
        Node("carts",420,110,290,135,"CARTS","PK id · FK user_id",font_size=28),
        Node("cart_items",785,110,290,135,"CART_ITEMS","FK cart_id · product_id",fill=LIGHT,font_size=28),
        Node("products",1150,110,320,150,"PRODUCTS","PK id · FK category_id\nFK brand_id · PC fields",font_size=28),
        Node("categories",1510,40,250,125,"CATEGORIES","PK id · localized name",fill=LIGHT,font_size=25),
        Node("brands",1510,245,250,120,"BRANDS","PK id · name",font_size=25),
        Node("orders",420,440,290,145,"ORDERS","PK id · FK user_id\nstatus · total · payment",fill=LIGHT,font_size=28),
        Node("order_items",785,440,290,145,"ORDER_ITEMS","FK order_id · product_id\nsnapshot",font_size=28),
        Node("status",1150,440,320,145,"STATUS_HISTORY","FK order_id · old/new",fill=LIGHT,font_size=26),
        Node("points",55,735,290,135,"POINT_TRANSACTIONS","FK user_id · order_id",font_size=24),
        Node("automation",420,735,290,135,"AUTOMATION_LOGS","FK user_id · cart_id",fill=LIGHT,font_size=25),
        Node("views",785,735,290,135,"PRODUCT_VIEWS","FK product_id · session",font_size=26),
        Node("images",1150,735,320,135,"PRODUCT_IMAGES","FK product_id · url",fill=LIGHT,font_size=26),
    ], [
        Edge("users","carts","1 — 1"), Edge("carts","cart_items","1 — N"), Edge("products","cart_items","1 — N"),
        Edge("categories","products","1:N"), Edge("brands","products","1:N"), Edge("users","orders","1:N"),
        Edge("orders","order_items","1:N"), Edge("products","order_items","1:N"), Edge("orders","status","1:N"),
        Edge("users","points","1:N"), Edge("users","automation","1:N"), Edge("products","views","1:N"), Edge("products","images","1:N"),
    ]),
    Diagram("checkout", [
        Node("request",45,300,265,150,"1. NHẬN YÊU CẦU","Thông tin giao hàng",fill=LIGHT,font_size=28),
        Node("validate",360,300,265,150,"2. KIỂM TRA","Tồn tại · trạng thái giỏ",font_size=28),
        Node("lock",675,300,265,150,"3. KHÓA DÒNG","lockForUpdate sản phẩm",fill=LIGHT,font_size=28),
        Node("recalc",990,300,265,150,"4. TÍNH LẠI","Giá · tồn · phí giao",font_size=28),
        Node("create",1305,300,265,150,"5. TẠO ĐƠN","Order + item snapshot",fill=LIGHT,font_size=28),
        Node("commit",1460,595,265,135,"COMMIT","Trừ kho · xóa giỏ",font_size=28),
        Node("rollback",835,595,265,135,"ROLLBACK","Khôi phục toàn bộ",fill=LIGHT,font_size=28),
        Node("after",1180,760,300,120,"SAU COMMIT","Broadcast · email",fill=LIGHT,font_size=28),
    ], [
        Edge("request","validate"), Edge("validate","lock"), Edge("lock","recalc"), Edge("recalc","create"), Edge("create","commit"),
        Edge("recalc","rollback","Có lỗi",dashed=True), Edge("commit","after","Thành công"),
    ]),
    Diagram("pc_builder", [
        Node("cpu",90,155,290,130,"CPU","socket",fill=LIGHT),
        Node("mainboard",640,155,320,130,"MAINBOARD","socket · RAM type · form factor"),
        Node("ram",1190,155,290,130,"RAM","memory type",fill=LIGHT),
        Node("cooler",90,690,290,130,"COOLER","socket"),
        Node("gpu",640,690,320,130,"GPU","length · power"),
        Node("case",1190,690,290,130,"CASE","form factor · GPU length",fill=LIGHT),
        Node("psu",1510,430,230,130,"PSU","công suất"),
    ], [
        Edge("cpu","mainboard","socket"), Edge("mainboard","ram","RAM type"), Edge("cpu","cooler","socket"),
        Edge("mainboard","case","form factor"), Edge("gpu","case","chiều dài"), Edge("gpu","psu","công suất"),
    ], note="Bộ lọc ứng viên được tính lại sau mỗi lần chọn linh kiện; lựa chọn không tương thích sẽ bị loại hoặc cảnh báo."),
    Diagram("realtime", [
        Node("business",45,255,270,155,"NGHIỆP VỤ","Tạo hoặc cập nhật đơn",fill=LIGHT,font_size=28),
        Node("event",375,255,270,155,"SỰ KIỆN","OrderCreated\nOrderStatusUpdated",font_size=28),
        Node("queue",705,255,270,155,"QUEUE","database worker",fill=LIGHT,font_size=28),
        Node("broadcast",1035,255,270,155,"BROADCAST","Private channel",font_size=28),
        Node("reverb",1365,255,270,155,"REVERB","WebSocket",fill=LIGHT,font_size=28),
        Node("auth",730,665,300,145,"XÁC THỰC KÊNH","/broadcasting/auth",font_size=27),
        Node("admin",1130,665,300,145,"ECHO – ADMIN","private: admins",fill=LIGHT,font_size=27),
        Node("customer",1510,665,260,145,"ECHO – KHÁCH","private: orders.{id}",font_size=25),
    ], [
        Edge("business","event"), Edge("event","queue"), Edge("queue","broadcast"), Edge("broadcast","reverb"),
        Edge("auth","broadcast","ủy quyền",dashed=True),
        Edge("reverb","admin"), Edge("reverb","customer"),
    ], note="Dashboard, danh sách đơn, trạng thái, timeline và thông báo được cập nhật mà không cần tải lại trang."),
    Diagram("dev_processes", [
        Node("composer",570,115,660,170,"composer run dev","concurrently điều phối bốn tiến trình",fill=LIGHT,font_size=34),
        Node("server",60,590,360,170,"LARAVEL SERVER","php artisan serve · cổng 8000",font_size=29),
        Node("queue",490,590,360,170,"QUEUE WORKER","php artisan queue:listen",fill=LIGHT,font_size=29),
        Node("reverb",920,590,360,170,"REVERB SERVER","php artisan reverb:start · cổng 8080",font_size=29),
        Node("vite",1350,590,360,170,"VITE DEV SERVER","npm run dev · cổng 5173",fill=LIGHT,font_size=29),
    ], [Edge("composer","server"), Edge("composer","queue"), Edge("composer","reverb"), Edge("composer","vite")],
    note="Nếu chỉ chạy php artisan serve, trang web có thể mở nhưng queue, realtime và HMR sẽ không hoạt động đầy đủ."),
    Diagram("test_results", [
        Node("feature_label",120,230,360,115,"Feature/Unit tests","",shape="rect",stroke_width=0,font_size=30),
        Node("feature_bar",520,245,300,80,"21 đạt","",shape="rect",fill=MID,font_size=28),
        Node("assert_label",120,500,360,115,"Assertions","",shape="rect",stroke_width=0,font_size=30),
        Node("assert_bar",520,515,980,80,"128 đạt","",shape="rect",fill="#BFBFBF",font_size=28),
        Node("command",520,770,980,105,"Lệnh kiểm chứng","php artisan test --compact",fill=LIGHT,font_size=28),
    ], [], note="Kết quả tại thời điểm lập báo cáo: 21 bài kiểm thử đạt, 128 assertions đạt, không có lỗi."),
]


for index, diagram in enumerate(diagrams, 1):
    write_drawio(diagram, DRAWIO_DIR / f"{index:02d}-{diagram.slug}.drawio")
    render_png(diagram, PNG_DIR / f"image{index if index <= 6 else index + 6}.png")
    print(diagram.slug)
