from __future__ import annotations

from pathlib import Path
from typing import Iterable, Sequence

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce")
OUT = ROOT / "tmp" / "template-rewrite" / "pc-components-ecommerce-builder-body.docx"
PD = ROOT / "tmp" / "powerdesigner-report" / "final-images"
DIAGRAMS = ROOT / "tmp" / "template-rewrite" / "diagram-work" / "final"
UI = ROOT / "tmp" / "report-revision" / "media"


def set_font(run, size=13, bold=False, italic=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)


def add_field(run, instruction: str):
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "Update this field in Microsoft Word"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for node in (begin, instr, separate, text, end):
        run._r.append(node)


def set_page_numbering(section, fmt: str, start: int = 1):
    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    pg_num.set(qn("w:start"), str(start))


def add_footer_page_number(section):
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(p.add_run(), "PAGE")


def configure_section(section):
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3)
    section.bottom_margin = Cm(3)
    section.left_margin = Cm(3.5)
    section.right_margin = Cm(2)
    section.header_distance = Cm(1.3)
    section.footer_distance = Cm(1.3)


def configure_styles(doc: Document):
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(13)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.first_line_indent = Cm(1)

    for style_name, size, before, after in (
        ("Title", 16, 0, 18),
        ("Heading 1", 14, 12, 12),
        ("Heading 2", 13, 6, 6),
        ("Heading 3", 13, 3, 3),
    ):
        style = doc.styles[style_name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    for style_name in ("Caption", "Footer", "Header"):
        style = doc.styles[style_name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        style.font.color.rgb = RGBColor(0, 0, 0)
    doc.styles["Caption"].font.size = Pt(11)
    doc.styles["Caption"].font.italic = True
    doc.styles["Caption"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_front_title(doc: Document, text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run(text)
    set_font(r, 16, True)
    return p


def add_body(doc: Document, text: str, indent=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.first_line_indent = Cm(1) if indent else Cm(0)
    r = p.add_run(text)
    set_font(r, 13)
    return p


def add_bullets(doc: Document, items: Iterable[str]):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        set_font(p.add_run(item), 13)


def add_compact_bullets(doc: Document, items: Iterable[str]):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.2
        p.paragraph_format.space_after = Pt(1)
        set_font(p.add_run(item), 13)


def add_numbered(doc: Document, items: Iterable[str]):
    numbering = doc.part.numbering_part.element
    style = doc.styles["List Number"]
    base_num_id = style._element.pPr.numPr.numId.val
    base_num = numbering.find(qn("w:num") + f"[@{qn('w:numId')}='{base_num_id}']")
    abstract_num_id = base_num.find(qn("w:abstractNumId")).get(qn("w:val"))
    existing_ids = [int(node.get(qn("w:numId"))) for node in numbering.findall(qn("w:num"))]
    num_id = max(existing_ids, default=0) + 1
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(num_id))
    abstract = OxmlElement("w:abstractNumId")
    abstract.set(qn("w:val"), str(abstract_num_id))
    num.append(abstract)
    override = OxmlElement("w:lvlOverride")
    override.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:startOverride")
    start.set(qn("w:val"), "1")
    override.append(start)
    num.append(override)
    numbering.append(num)

    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        num_pr = p._p.get_or_add_pPr().get_or_add_numPr()
        num_pr.get_or_add_ilvl().val = 0
        num_pr.get_or_add_numId().val = num_id
        set_font(p.add_run(item), 13)


def add_labeled_item(doc: Document, label: str, text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.left_indent = Cm(0.7)
    p.paragraph_format.space_after = Pt(3)
    set_font(p.add_run(label + ": "), 13, True)
    set_font(p.add_run(text), 13)
    return p


def add_labeled_items(doc: Document, items: Iterable[tuple[str, str]]):
    for label, text in items:
        add_labeled_item(doc, label, text)


def set_cell_margins(cell, top=80, start=90, bottom=80, end=90):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for side, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{side}"))
        if node is None:
            node = OxmlElement(f"w:{side}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    node = OxmlElement("w:tblHeader")
    node.set(qn("w:val"), "true")
    tr_pr.append(node)


def set_table_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = borders.find(qn(f"w:{edge}"))
        if el is None:
            el = OxmlElement(f"w:{edge}")
            borders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "5")
        el.set(qn("w:color"), "000000")


def add_table(doc: Document, headers: Sequence[str], rows: Sequence[Sequence[str]], caption: str):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_table_borders(table)
    set_repeat_header(table.rows[0])
    for index, text in enumerate(headers):
        cell = table.rows[0].cells[index]
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        set_font(p.add_run(text), 11, True)
    for row_data in rows:
        cells = table.add_row().cells
        for index, text in enumerate(row_data):
            cell = cells[index]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.line_spacing = 1.0
            set_font(p.add_run(str(text)), 11)
    p = doc.add_paragraph(caption, style="Caption")
    p.paragraph_format.space_after = Pt(9)
    return table


def add_image(doc: Document, path: Path, caption: str, width_cm=15.3):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    cap = doc.add_paragraph(caption, style="Caption")
    cap.paragraph_format.space_after = Pt(9)


def add_code(doc: Document, code: str):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.left_indent = Cm(0.35)
    p.paragraph_format.right_indent = Cm(0.35)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.0
    p_pr = p._p.get_or_add_pPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), "F2F2F2")
    p_pr.append(shading)
    borders = OxmlElement("w:pBdr")
    for edge in ("top", "left", "bottom", "right"):
        border = OxmlElement(f"w:{edge}")
        border.set(qn("w:val"), "single")
        border.set(qn("w:sz"), "4")
        border.set(qn("w:color"), "808080")
        border.set(qn("w:space"), "4")
        borders.append(border)
    p_pr.append(borders)
    for line_index, line in enumerate(code.splitlines()):
        if line_index:
            p.add_run().add_break()
        run = p.add_run(line)
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0, 0, 0)
    return p


def add_running_header(section, text: str):
    section.header.is_linked_to_previous = False
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Cm(0)
    set_font(p.add_run(text), 9, False, True)
    p_pr = p._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "000000")
    borders.append(bottom)
    p_pr.append(borders)


def build_report():
    doc = Document()
    configure_styles(doc)
    configure_section(doc.sections[0])
    set_page_numbering(doc.sections[0], "lowerRoman", 1)
    add_footer_page_number(doc.sections[0])
    add_running_header(doc.sections[0], "Foundational Major Project CT216H - PC Components E-commerce and Custom PC Builder System")

    add_front_title(doc, "ACKNOWLEDGMENTS")
    add_body(doc, "During the completion of this foundation project, I received valuable guidance from the lecturers of the College of Information and Communication Technology at Can Tho University. Their courses in web programming, database design, system analysis, and software engineering provided the technical basis for this work.")
    add_body(doc, "I would like to thank my supervisor for comments on project scope, functional organization, data modelling, and evaluation methods. These comments helped transform the application from a simple data management exercise into an e commerce system with product discovery, compatibility checking, transactional checkout, order management, real time updates, VietQR payment support, and administrative functions.")
    add_body(doc, "I also thank my family and friends for testing the interface and sharing practical feedback about the user experience. Although the report and application have been reviewed carefully, limitations may remain. I welcome further comments that can guide future improvement.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_font(p.add_run("Student\nNguyen Minh Tri"), 13, False, True)

    doc.add_page_break()
    add_front_title(doc, "ABSTRACT")
    add_body(doc, "This project develops the PC Components E-commerce and Custom PC Builder System. The system addresses three connected needs. It provides a complete online purchasing process, helps customers select compatible components, and centralizes catalog, inventory, order, customer, loyalty, and marketing operations for administrators.")
    add_body(doc, "The current workspace separates the Laravel backend from the interface source. The backend uses Laravel 12.63.0 and PHP 8.2.12. The frontend directory contains Blade views, Bootstrap based styling, modular JavaScript, and Vite 7. MariaDB stores transactional data through the InnoDB engine. Laravel Reverb and Laravel Echo deliver real time order updates. Checkout recalculates prices on the server, locks product rows, and stores order item snapshots inside a database transaction. PC Builder validates CPU socket, memory type, motherboard form factor, graphics card length, cooling constraints, and power supply capacity. VietQR data is generated for each bank transfer order using the exact amount and transfer content.")
    add_body(doc, "The application currently exposes one hundred two routes, thirty one Blade views, nine JavaScript modules, sixteen domain models, ten services, and eleven database migrations. The demonstration database contains twenty four active products across eight component categories and nineteen brands. It also contains thirteen users, twenty seven orders, twenty eight order items, nine loyalty transactions, and one automation log. The automated suite contains twenty one tests and one hundred twenty eight assertions, all of which passed in 2.51 seconds during the latest verification. The result is suitable for an academic demonstration, while a commercial deployment would still require automatic payment verification, inventory restoration after cancellation, stronger endpoint protection, monitoring, backup, and supervised background processes.")
    add_body(doc, "Keywords: e commerce, computer components, PC Builder, Laravel, real time communication, VietQR, customer relationship management.", indent=False)

    doc.add_page_break()
    add_front_title(doc, "TABLE OF CONTENTS")
    p = doc.add_paragraph()
    add_field(p.add_run(), 'TOC \\o "1-3" \\h \\z \\u')

    doc.add_page_break()
    add_front_title(doc, "LIST OF FIGURES")
    p = doc.add_paragraph()
    add_field(p.add_run(), 'TOC \\h \\z \\t "Caption,1"')

    main = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section(main)
    set_page_numbering(main, "decimal", 1)
    add_footer_page_number(main)
    add_running_header(main, "Foundational Major Project CT216H - PC Components E-commerce and Custom PC Builder System")

    doc.add_heading("CHAPTER 1: INTRODUCTION", level=1)
    doc.add_heading("1.1 Problem Statement", level=2)
    add_body(doc, "Demand for personally assembled computers continues to grow because customers want performance that matches a specific budget and purpose. A complete computer is formed from several component groups with connected technical constraints. A processor and motherboard must share a socket. Memory must match the motherboard memory generation. The motherboard and case must support compatible form factors. A graphics card must fit inside the case, and the power supply must provide enough capacity for the selected configuration. A conventional product list does not prevent a new customer from choosing an incompatible combination.")
    add_body(doc, "The store also requires a consistent process for products, inventory, carts, orders, payment, and customer data. Price and stock must be verified by the server during checkout. Historical orders must remain correct when a product price changes. Administrators need prompt information about new orders, and customers should see order progress without reloading a page. Completed transactions also provide useful data for loyalty points, customer segmentation, and abandoned cart reminders.")
    add_body(doc, "The PC Components E-commerce and Custom PC Builder System was therefore designed as a realistic e commerce product instead of a basic create, read, update, and delete exercise. The project combines a complete shopping flow, a PC Builder, real time order events, VietQR payment information, and Customer 360. The main design priorities are data integrity, understandable business rules, testability, and a clean interface.")

    doc.add_heading("1.2 Purpose of the Study", level=2)
    add_body(doc, "The purpose of this study is to design and implement a dependable web application for selling computer components. The application combines product discovery, compatibility guidance, checkout, payment instructions, order tracking, customer relationship management, and administrative operations in one system. It is intended both as a practical academic product and as evidence that business rules, data integrity, user experience, and realtime communication can be addressed within a Laravel application.")

    doc.add_heading("1.3 Objectives of the Study", level=2)
    add_bullets(doc, [
        "Build an e commerce website for computer components from product discovery to order tracking.",
        "Provide a PC Builder that detects common compatibility conflicts and calculates total cost and recommended power capacity.",
        "Protect checkout data with server validation, transactions, row locks, and immutable order item snapshots.",
        "Deliver real time order updates to administrators and authorized customers through private channels.",
        "Support catalog management, Customer 360, loyalty points, and marketing automation.",
        "Organize complex operations in service classes and verify core behaviour with automated tests.",
    ])

    doc.add_heading("1.4 Research Scope", level=2)
    doc.add_heading("1.4.1 Research Subjects", level=3)
    add_body(doc, "The research subject is an e commerce workflow for computer components and the compatibility rules that connect processors, motherboards, memory, cases, graphics cards, cooling devices, and power supplies. The study also considers customers, carts, orders, bank transfer information, loyalty points, recommendations, and marketing automation as related business objects.")
    doc.add_heading("1.4.2 Scope of the Project", level=3)
    add_body(doc, "The implemented scope is a monolithic web application running on Windows with XAMPP and a relational database. It includes a bilingual interface, a demonstration catalog, customer and administrator modules, a PC Builder, VietQR payment instructions, Customer 360, and realtime order updates. The project does not provide professional benchmark advice, actual carrier integration, automatic bank reconciliation, or production infrastructure with a service level agreement.")

    doc.add_heading("1.5 Research Methodology", level=2)
    add_body(doc, "The implementation method includes actor analysis, workflow definition, physical data modelling, layered architecture design, iterative module development, sample data generation, PHPUnit testing, and browser based interface review. This revised report was verified directly against the current backend and frontend directories. The analysis covers route composition, controllers, services, models, migrations, Blade views, JavaScript modules, environment configuration, database contents, and the latest automated test result.")
    doc.add_heading("1.6 General Approach", level=2)
    add_body(doc, "The project follows an incremental software engineering approach. Requirements are identified first, followed by interface and database design. Core modules are implemented through Laravel services and controllers, then integrated with Blade views and JavaScript. Migrations and seeders create a reproducible database. Automated tests verify high risk workflows, and the completed system is reviewed through realistic customer and administrator scenarios.")

    doc.add_page_break()
    doc.add_heading("CHAPTER 2: REQUIREMENTS SPECIFICATION", level=1)
    doc.add_heading("2.1 System Overview", level=2)
    add_body(doc, "The PC Components E-commerce and Custom PC Builder System serves visitors, registered customers, administrators, and background processes. Visitors discover products and inspect compatible components. Customers manage carts, place orders, receive VietQR instructions, and follow order status. Administrators maintain the catalog, inventory, orders, customers, loyalty information, and automation logs. Queue workers and scheduled tasks deliver broadcasts and automation without delaying web requests.")
    add_body(doc, "The functional scope is organized around four actors. Their permissions are intentionally separated so that public discovery remains open while personal and administrative information stays protected.")
    add_labeled_items(doc, [
        ("Visitor", "A visitor can browse the home page and component catalog, use filters and live search, inspect product details and recommendations, and try component selection in PC Builder. Checkout, private orders, and persistent build insertion require authentication."),
        ("Customer", "A registered customer can update a profile, manage the cart, complete checkout, review VietQR instructions, follow order history, receive realtime status changes, and use loyalty features. The customer can access only resources that belong to the authenticated account."),
        ("Administrator", "An administrator can maintain products, categories, brands, inventory, orders, payment confirmation, customers, automation logs, and dashboard information. Every page and endpoint in this area requires both authentication and the administrator role."),
        ("Background process", "The queue worker handles broadcasts and messages, Reverb publishes WebSocket events, and the scheduler executes abandoned cart reminders. These processes have no interactive page and must run with server permissions."),
    ])

    doc.add_heading("2.2 Functional Requirements", level=2)
    add_body(doc, "The current system implements the following functional groups. The list follows the routes and service classes in the workspace rather than a proposed design.")
    add_labeled_items(doc, [
        ("Account and profile", "Registration, sign in, sign out, password reset, profile editing, password change, language preference, role checks, and loyalty information."),
        ("Catalog", "Category and brand browsing, keyword and technical filters, sorting, stock state, product detail, images, technical specifications, view tracking, and related products."),
        ("Live search", "Debounced keyword suggestions, six compact results, request cancellation, short term browser cache, keyboard control, accessible state, and a link to the full result page."),
        ("PC Builder", "Selection of seven required components and one optional cooler, missing group detection, socket and memory validation, form factor and length checks, cooler support, power estimation, and one action insertion into the cart."),
        ("Cart and checkout", "Add, update, and remove products; verify stock; collect shipping data; recalculate server totals; lock product rows; create immutable order snapshots; reduce inventory; and clear the cart atomically."),
        ("Payment and orders", "Cash on delivery, VietQR bank transfer, exact transfer information, manual payment confirmation, customer history, status timeline, administrator search, filters, and controlled state changes."),
        ("Realtime communication", "Notify administrators about newly created orders and update metrics, recent rows, order lists, status pills, timelines, and toast messages without a page reload."),
        ("Customer relationship management", "Customer 360 metrics, total spending, average order value, recency, frequency, monetary value, segments, preferences, loyalty points, and point transaction history."),
        ("Marketing automation", "Detect carts inactive for twenty four hours, send a localized reminder, prevent duplicate delivery for the same cart version, and record success, failure, or skip results."),
        ("Administration", "Dashboard metrics, product management, catalog taxonomy, order and payment processing, customer analysis, and automation monitoring through both web pages and session backed endpoint routes."),
    ])

    doc.add_heading("2.2.1 Authentication and Account", level=3)
    add_body(doc, "The account module supports registration, sign in, sign out, password recovery, profile editing, password change, language preference, and role based access. Authentication is required before checkout, private order access, persistent PC build insertion, and every administrator operation. Authorization checks ensure that a customer can only open an order belonging to the current account.")

    doc.add_heading("2.2.2 Visitor Functional Requirements", level=3)
    add_body(doc, "A visitor enters through the home page and can move directly to the catalog or PC Builder. The catalog accepts search text, category, brand, socket, memory type, form factor, price range, availability, and sort order. The controller builds a conditional query and paginates the result. Product cards emphasize image, brand, product name, current price, stock state, and the primary action.")
    add_body(doc, "The header search uses a short delay after typing so that the browser does not send one request for every key. An earlier request is cancelled when a new keyword arrives. The suggestion panel contains no more than six results, supports arrow keys and selection, and provides a final link to the complete result page.")

    doc.add_heading("2.2.3 Customer Functional Requirements", level=3)
    add_body(doc, "A customer adds products to a cart. Every change verifies that the product is active and that the requested quantity does not exceed available stock. At checkout, the browser sends shipping data and the selected payment method. The server does not trust a total calculated by the browser. It loads the products again, locks affected rows, calculates subtotal and shipping fee, and creates the order inside one database transaction.")
    add_body(doc, "An order moves through pending, confirmed, processing, shipping, and completed states. Cancelled is a terminal branch that is permitted only from defined earlier states. The customer sees a status timeline. The administrator can search, filter, inspect, change valid states, and confirm payment for a VietQR order.")
    add_body(doc, "The user selects a processor, motherboard, memory, graphics card, storage device, power supply, case, and optional cooler. After each selection, the browser submits selected product identifiers. The service loads real product records, groups them by component type, evaluates compatibility, and returns missing groups, conflicts, total price, and estimated power requirement. Only a complete compatible configuration with sufficient stock can be added to the cart.")

    doc.add_heading("2.2.4 Administrator Functional Requirements", level=3)
    add_body(doc, "An administrator reviews operational metrics, manages products, categories, brands, stock, customers, orders, and payment confirmation. The order module enforces permitted state transitions and broadcasts accepted changes. Customer 360 summarizes spending and behavioural indicators. The automation area runs abandoned cart reminders and preserves execution results for review.")

    doc.add_heading("2.3 Nonfunctional Requirements", level=2)
    add_body(doc, "Nonfunctional requirements guide the implementation even when the user does not see them as separate features.")
    add_labeled_items(doc, [
        ("Usability", "Pages use a clear hierarchy, consistent cards, responsive layouts, empty states, focus styles, status pills, bilingual labels, and keyboard accessible live search."),
        ("Data integrity", "The browser cannot choose the authoritative price, stock, or compatibility result. Controllers validate input and services recalculate data inside database transactions with row locks where concurrent changes matter."),
        ("Security", "Private data requires authentication, administrator actions require role middleware, order pages verify ownership, private broadcast channels authorize every subscription, and Blade escapes normal output."),
        ("Performance", "Catalog results are paginated, technical fields are indexed, live search returns at most six products, outdated requests are cancelled, and repeated keywords use a page session cache."),
        ("Maintainability", "Business behaviour is concentrated in ten service classes instead of being duplicated across seventeen controllers. Routes are divided into storefront, administrator, endpoint, console, and channel files."),
        ("Testability", "Nine feature test files exercise the high risk workflows through an isolated database. Events and mail are faked when the assertion concerns dispatch rather than an external service."),
    ])

    doc.add_heading("2.4 Use Case Diagram", level=2)
    add_body(doc, "Use case diagrams describe the services visible to each role and the boundary between public functions, authenticated customer functions, and administrative functions. The diagrams were created as editable PowerDesigner object models and exported for this report.")

    doc.add_heading("2.4.1 Overall Use Case Diagram", level=3)
    add_body(doc, "The overall view summarizes the main interaction groups. Visitors discover products and try the PC Builder. Customers continue with cart, checkout, and realtime order tracking. Administrators operate the catalog, orders, dashboard, and customer information.")
    add_image(doc, DIAGRAMS / "usecase-overall.png", "Figure 2-1. Overall use case diagram", 15.3)

    heading = doc.add_heading("2.4.2 Visitor Use Case Diagram", level=3)
    heading.paragraph_format.page_break_before = True
    add_body(doc, "A visitor can browse the storefront, search and filter the catalog, inspect product details and recommendations, and experiment with PC Builder. Registration and sign in provide the transition to protected customer operations.")
    add_image(doc, DIAGRAMS / "usecase-visitor.png", "Figure 2-2. Visitor use case diagram", 8.5)

    heading = doc.add_heading("2.4.3 Customer Use Case Diagram", level=3)
    heading.paragraph_format.page_break_before = True
    add_body(doc, "A customer manages personal data, language, cart, and a compatible PC configuration. Checkout supports cash on delivery and VietQR. The customer can review order history, receive realtime status changes, and view loyalty points.")
    add_image(doc, DIAGRAMS / "usecase-customer.png", "Figure 2-3. Customer use case diagram", 7.8)

    heading = doc.add_heading("2.4.4 Administrator Use Case Diagram", level=3)
    heading.paragraph_format.page_break_before = True
    add_body(doc, "An administrator manages the operational side of the store. The role maintains catalog data, processes orders and bank transfer confirmation, analyses customers, and supervises abandoned cart automation.")
    add_image(doc, DIAGRAMS / "usecase-administrator.png", "Figure 2-4. Administrator use case diagram", 8.1)

    doc.add_page_break()
    doc.add_heading("CHAPTER 3: SYSTEM DESIGN", level=1)
    doc.add_heading("3.1 System Architecture", level=2)
    add_image(doc, PD / "system_architecture.png", "Figure 3-1. System architecture of the PC Components E-commerce and Custom PC Builder System")
    add_body(doc, "The PC Components E-commerce and Custom PC Builder System is implemented as a layered Laravel web application. The presentation layer contains Blade templates, responsive styles, and JavaScript modules. The application layer contains routes, middleware, controllers, services, events, jobs, and authorization rules. Eloquent models connect business operations to MariaDB. Reverb, the database queue, and scheduled tasks support realtime events and deferred work.")
    add_body(doc, "The application currently registers one hundred two routes. Forty seven routes use the api prefix, twenty two are administrator web routes, and thirty three serve the storefront or framework functions. The endpoint group is loaded through web middleware and shares the Laravel session. This structure is suitable for the current same origin interface, although a future public programming interface should use explicit token authentication and a separate request protection policy.")

    doc.add_heading("3.1.1 Request Lifecycle", level=3)
    add_numbered(doc, [
        "The browser sends an HTTP request with session cookies and a protection token when data changes.",
        "The web server forwards the request to the Laravel entry point.",
        "The router selects a route and executes middleware for locale, authentication, role, and limits.",
        "The controller validates input and delegates business rules to a service.",
        "The service queries Eloquent models and performs a transaction when several records must change together.",
        "After a successful commit, events and background jobs are dispatched.",
        "The controller returns a Blade page, redirect, or JSON response. Echo may later apply a realtime event to the current page.",
    ])

    doc.add_heading("3.2 System Components", level=2)
    add_body(doc, "Technology and component selection was verified against Composer, the frontend package manifest, framework diagnostics, routes, service classes, and the current configuration files.")
    add_labeled_items(doc, [
        ("PHP 8.2.12 and Laravel 12.63.0", "They implement routing, validation, Eloquent models, sessions, queues, broadcasting, scheduling, authorization, localization, and the automated testing kernel."),
        ("Blade and Bootstrap", "Thirty one Blade views provide the storefront and administrator interfaces. Shared components and responsive Bootstrap conventions keep page structure consistent."),
        ("JavaScript and Vite 7", "Nine modular JavaScript files implement live search, PC Builder interaction, and realtime document updates. Vite compiles separate storefront and administrator entry points."),
        ("MariaDB with InnoDB", "The MySQL connection uses relational foreign keys, transactions, indexes, and row locks to protect catalog and order data."),
        ("Laravel Reverb and Echo", "Reverb is the configured broadcast driver and WebSocket server. Echo and Pusher JS provide browser subscriptions over WebSocket transport."),
        ("Database queue and scheduler", "Broadcast events and other deferred work use the database queue. A scheduled task runs the abandoned cart reminder daily at 08:00 without overlapping executions."),
        ("VietQR", "The service produces a scannable bank transfer image from bank identifier, account number, account name, order total, and unique transfer content."),
        ("PHPUnit and Laravel test utilities", "The project uses database refresh, HTTP assertions, event fakes, mail fakes, and direct service assertions to verify core behaviour."),
        ("PowerDesigner", "Editable physical data and business process models provide the ERD and workflow diagrams used in this report."),
    ])

    doc.add_heading("3.2.1 Presentation and Application Components", level=3)
    add_body(doc, "The system remains one Laravel application at runtime, but its source is organized into two sibling directories. The backend directory owns Composer dependencies, configuration, routes, controllers, middleware, services, events, models, migrations, seeders, tests, and runtime storage. The frontend directory owns Blade templates, CSS, JavaScript, Vite configuration, and the public web root. The backend explicitly points its view path and public path to these frontend locations.")
    add_body(doc, "Routes define the address and method. Middleware manages sessions, locale, authentication, administrator roles, request limits, and request protection. Seventeen controllers validate incoming data and coordinate HTML, redirects, or JSON. Ten service classes contain checkout, order, cart, PC Builder, recommendation, customer relationship, loyalty, marketing, email, and VietQR rules. Sixteen Eloquent models map domain concepts to relational tables. Queue jobs separate broadcasts and messages from the response path. Reverb publishes events through private WebSocket channels, while Echo listens in the browser and updates the document object model.")

    doc.add_heading("3.2.2 Data and Integration Components", level=3)
    add_body(doc, "MariaDB stores account, catalog, cart, order, loyalty, automation, and behaviour data with relational constraints. Reverb and Echo provide authorized WebSocket communication. VietQR creates bank transfer information from configured account data, exact order value, and an order specific transfer reference. PHPUnit and Laravel testing utilities verify the highest risk workflows in an isolated database.")

    doc.add_heading("3.3 Database Design", level=2)
    add_body(doc, "The physical data model is derived from the Laravel migrations. Primary keys and foreign keys are represented explicitly. The model separates account, catalog, cart, order, loyalty, automation, and behavioural data while preserving the links required for business workflows.")
    add_body(doc, "Eleven migrations have been applied to the current database. The schema is divided into related data groups rather than one large record structure.")
    add_labeled_items(doc, [
        ("Identity data", "The users, sessions, and password_reset_tokens tables store accounts, roles, profiles, language preference, points, authenticated sessions, and password recovery data."),
        ("Catalog data", "The categories, brands, scales, materials, products, product_images, tags, and product_tag tables store commercial descriptions, technical attributes, images, classification, and component relationships."),
        ("Cart data", "The carts and cart_items tables provide one active cart for each user and prevent the same product from appearing twice in that cart."),
        ("Order data", "The orders, order_items, and order_status_history tables preserve totals, payment state, shipping snapshot, item snapshot, and the audit trail for every state transition."),
        ("Relationship and automation data", "The point_transactions table stores idempotent loyalty awards. Marketing_automation_logs stores abandoned cart outcomes. Product_views stores product interest associated with a user or anonymous session."),
    ])

    doc.add_heading("3.3.1 Conceptual Data Model", level=3)
    add_body(doc, "The conceptual model presents the principal business entities and their cardinalities without depending on a particular database engine. It focuses on users, catalog classification, products, carts, orders, status history, and loyalty transactions. Supporting tables for images, tags, sessions, automation logs, and product views remain part of the implemented schema but are omitted from this overview to preserve readability.")
    add_image(doc, DIAGRAMS / "elite-pc-erd-cdm.png", "Figure 3-2. Conceptual data model and entity relationship diagram", 15.8)

    doc.add_heading("3.3.2 Logical Data Model", level=3)
    add_body(doc, "The logical model converts each major entity into a relation with one primary key. Users own carts and place orders. Categories and brands classify products. Cart items resolve the many item relationship between carts and products. Order items preserve purchased product information. Order status history records every accepted transition, while point transactions associate a loyalty award with a user and, when applicable, an order.")
    add_body(doc, "The products relation stores commercial fields such as sku, name, price, sale_price, stock_quantity, catalog_status, category_id, and brand_id. Builder attributes include component_type, socket, memory_type, form_factor, wattage, recommended_psu_wattage, tdp_wattage, length_mm, max_gpu_length_mm, warranty_months, and technical_specs. Flexible technical properties remain in JSON, while frequently filtered values use normal indexed columns.")
    add_body(doc, "The order_items relation stores product_id when the product remains available, but also preserves product names, sku, unit_price, quantity, and line_total at purchase time. This immutable snapshot prevents a later catalog edit from changing historical transactions. Foreign keys protect parent and child relationships, while unique and search indexes protect identifiers and common filters.")

    doc.add_heading("3.3.3 Physical Data Model", level=3)
    add_body(doc, "The physical data model specifies concrete MariaDB tables, column names, data types, primary keys, and foreign keys. It was recreated as an editable PowerDesigner model in the same visual style as the reference report. The diagram shows the core transaction path from users and catalog data to carts, orders, history, and loyalty records.")
    add_image(doc, DIAGRAMS / "elite-pc-pdm.png", "Figure 3-3. Physical data model", 15.8)

    doc.add_heading("3.4 Checkout and Order Management", level=2)
    add_body(doc, "CheckoutService loads the authenticated cart and rejects an empty cart. It obtains product identifiers and applies lockForUpdate to affected product rows. While the transaction remains open, another checkout that needs the same row must wait. The service checks catalog_status and stock_quantity again, calculates subtotal from the server price, applies shipping rules, and creates the order and item snapshots.")
    add_body(doc, "Stock is reduced only after validation. The cart is cleared within the same transaction. Events are broadcast after a successful commit so a client cannot receive an order that is later rolled back. A failure causes every database change in the transaction to be rolled back.")
    add_body(doc, "OrderService defines a strict state machine. A pending order can become confirmed or cancelled. A confirmed order can become processing or cancelled. A processing order can become shipping or cancelled. A shipping order can only become completed. Completed and cancelled are terminal states. Every accepted change is written to order_status_history with the previous state, the new state, the administrator, and the time. Completion also sets the payment state to paid and calls the idempotent loyalty service.")

    doc.add_heading("3.5 PC Builder Algorithm", level=2)
    add_body(doc, "PcBuilderService uses direct, explainable rules rather than an opaque recommendation model.")
    add_labeled_items(doc, [
        ("Processor and motherboard", "The socket values must be equal. A mismatch prevents the build from being accepted."),
        ("Motherboard and memory", "The memory type must be equal, such as DDR5 on both the module and the board."),
        ("Motherboard and case", "The list of supported form factors stored in the case technical specifications must include the motherboard form factor."),
        ("Graphics card and case", "The graphics card length must not exceed the maximum clearance stored for the case."),
        ("Processor and cooler", "When a cooler is selected, its supported socket list must contain the processor socket."),
        ("Build and power supply", "The power supply wattage must meet the graphics card recommendation when available. Otherwise, the service estimates demand from processor and graphics card thermal design power plus a fixed allowance."),
    ])
    add_body(doc, "For a selected product set S, the configuration is complete when all seven required component groups exist. It is compatible when the error set is empty. Total price is the sum of current server prices. Power demand first uses the graphics card recommended_psu_wattage when available. Otherwise, the estimate uses processor thermal design power, graphics card thermal design power, and a fixed allowance for the motherboard, storage, fans, and load variation.")
    add_body(doc, "The browser is not trusted for component type, price, or compatibility status. Before adding a build, PcBuilderService reloads all products by identifier, groups them by component_type, repeats every rule, verifies catalog_status and stock_quantity, and then delegates insertion to CartService inside a transaction.")

    doc.add_heading("3.6 Search and Recommendations", level=2)
    add_body(doc, "Live search uses a delay of two hundred fifty milliseconds, AbortController to cancel an outdated request, and a Map cache for keywords during the page session. The endpoint returns only the information required by the suggestion panel and limits the result count. The method is efficient for the demonstration catalog. A larger catalog should use a full text index or a dedicated search service.")
    add_body(doc, "RecommendationService uses explainable content signals. A shared category has the highest score, followed by a shared component type and brand. Matching socket, memory type, and form factor add smaller values. Candidates with no similarity are removed, and the highest results are returned. The method is transparent and appropriate for the project scale, although production use should reduce the candidate set through indexed queries and caching.")

    doc.add_heading("3.7 Real Time Design", level=2)
    add_image(doc, PD / "realtime_flow.png", "Figure 3-4. Real time order update flow")
    add_body(doc, "OrderCreated and OrderStatusUpdated implement Laravel broadcasting. Administrators subscribe to the private admins channel. A customer subscribes to orders.{id}, and channel authorization verifies ownership before accepting the subscription. A database queue worker handles the broadcast, Reverb publishes the WebSocket message, and Echo receives the event in the browser.")
    add_body(doc, "The interface then updates the total order metric, inserts a recent order row, changes a status pill, appends a timeline item, or displays a notification. Broadcasting after commit prevents a client from observing rolled back state. Local realtime operation requires the HTTP server, queue worker, and Reverb server. The Vite development server is also required when assets have not been built.")

    doc.add_heading("3.8 Customer Management and Automation", level=2)
    add_body(doc, "CRMService aggregates completed orders to calculate total spending, completed order count, average order value, recency, frequency, monetary value, and preferred categories and brands. The current segments are NEW, ACTIVE, LOYAL, HIGH_VALUE, and INACTIVE. This rule based Customer 360 view helps the administrator understand value and behaviour beyond a simple account list.")
    add_body(doc, "LoyaltyService awards floor(total divided by ten thousand) points when an order reaches COMPLETED. The order row is locked. The points_awarded flag and the unique order_id in point_transactions make the operation idempotent. MarketingAutomationService finds carts with items whose updated_at value is older than twenty four hours. It avoids sending another message for the same cart version, uses preferred_language, and records SUCCESS, FAILED, or SKIPPED.")

    doc.add_heading("3.9 Security and Integrity", level=2)
    add_bullets(doc, [
        "Passwords are hashed and protected routes require authentication.",
        "Administrator routes require an explicit role check.",
        "Blade escapes output by default, and incoming data is validated.",
        "State changing web requests use cross site request protection.",
        "Private broadcast channels authorize every subscription.",
        "Checkout price and stock are calculated by the server.",
        "Transactions and row locks protect concurrent stock changes.",
        "Secrets remain in .env and must not be included in source control or a public report.",
    ])

    doc.add_page_break()
    doc.add_heading("CHAPTER 4: SOLUTION IMPLEMENTATION, RESULT AND TESTING", level=1)
    doc.add_heading("4.1 Solution Implementation", level=2)
    doc.add_heading("4.1.1 Programming Languages and Core Frameworks", level=3)
    add_body(doc, "The latest local diagnostic reports the configured application name, Laravel 12.63.0, PHP 8.2.12, Composer 2.10.2, local environment mode, Vietnamese default locale, and MySQL database connection. Broadcasting uses Reverb. Session, cache, and queue storage use the database. Mail currently uses the log driver, which is appropriate for demonstration but does not deliver a real message. The workspace runs on Windows with XAMPP and uses PowerDesigner 16.7 for editable diagrams.")

    doc.add_heading("4.1.2 Catalog and Interface", level=3)
    add_body(doc, "Category, Brand, and Product are mapped through Eloquent. Blade pages reuse product card, section header, statistic card, and empty state components. The catalog receives search, category, brand, socket, memory_type, form_factor, minimum price, maximum price, availability, and sort parameters. The controller adds conditions and pagination, while the view presents filters and consistent product cards.")

    doc.add_heading("4.1.3 Routes and Endpoints", level=3)
    add_body(doc, "The application contains one hundred two routes: forty seven endpoint routes, twenty two administrator web routes, and thirty three storefront or framework routes. Customer and system pages, administrator pages, and endpoint routes are grouped by authentication, guest, administrator, and throttle middleware. The endpoint group currently shares the web session because it is consumed by JavaScript within the same application. It is not yet an independent public programming interface. The up route provides a simple health check.")

    doc.add_heading("4.1.4 VietQR Payment", level=3)
    add_body(doc, "When VIETQR_ENABLED and bank information are configured, checkout offers BANK_TRANSFER. VietQrService builds an image address from bank_id, account_no, and the compact2 template. The amount value is the order total. The addInfo value combines a configured prefix and order_code. The order page displays the QR image, exact amount, transfer content, account name, payment state, and a notice that the administrator confirms payment manually.")

    doc.add_heading("4.2 Result", level=2)
    doc.add_heading("4.2.1 Customer Interface", level=3)
    add_image(doc, UI / "image7.png", "Figure 4-1. Home page of the system")
    add_body(doc, "The home page uses a clear hero area with actions for PC Builder and the component catalog. The navigation bar contains central search, language selection, account access, and cart state. Visual priority moves from the main value proposition to categories and products. Light backgrounds, generous spacing, rounded cards, and restrained decoration create the appearance of a real store rather than a data entry screen.")
    add_image(doc, UI / "image8.png", "Figure 4-2. Component catalog and filters")
    add_body(doc, "The component page separates the filter area from results. Customers can combine category, brand, socket, memory type, form factor, price, stock, and sorting criteria. Each card contains an image, brand, name, price, stock message, and cart action. Demonstration prices are set to 2000 VND, while existing order items keep their historical price snapshot.")
    add_image(doc, UI / "image9.png", "Figure 4-3. Live search suggestions")
    add_body(doc, "Typing Ryzen returns compact processor suggestions with a thumbnail, short specification, and price. The final item opens the complete result page. The panel manages aria attributes, options, selected state, escape behaviour, arrow key navigation, and enter selection.")

    doc.add_heading("4.2.2 PC Builder Interface", level=3)
    add_image(doc, UI / "image10.png", "Figure 4-4. PC Builder interface")
    add_body(doc, "PC Builder presents eight component slots on the left and a stable summary on the right. Each slot indicates whether it is required or optional. The summary shows selected count, missing groups, compatibility errors, total price, and recommended power capacity. The layout suggests a useful sequence without forcing one strict order, because the server reanalyzes the complete selected set after every change.")

    doc.add_heading("4.2.3 Administrator Interface", level=3)
    add_image(doc, UI / "image11.png", "Figure 4-5. Administrator dashboard")
    add_body(doc, "The dashboard displays completed revenue, total orders, customers, and active products. The recent order table contains data attributes and an HTML template so JavaScript can insert an OrderCreated result. The sidebar keeps administrator modules consistent, while the page title and product action establish clear visual hierarchy.")
    add_image(doc, UI / "image12.png", "Figure 4-6. Administrator order list")
    add_body(doc, "The order list supports order code and customer search, status filters, and detail access. On the first result page, a new order that matches the active filter is inserted at the top and the row beyond the page size is removed from the document. Status changes update the class and label of the status pill. The detail page also appends a timeline item from the same event.")

    doc.add_heading("4.2.4 Runtime Commands", level=3)
    add_image(doc, PD / "local_runtime.png", "Figure 4-7. Local runtime processes")
    add_body(doc, "The following commands are used by the current two directory workspace. PHP commands run from the backend directory, while frontend package commands target the sibling frontend directory.")
    add_labeled_items(doc, [
        ("composer install", "Installs the exact PHP dependencies recorded in composer.lock. It is needed after the first source checkout or a dependency update."),
        ("npm --prefix ../frontend install", "Installs interface build packages in the frontend directory from package lock data."),
        ("php artisan migrate --seed", "Applies database migrations and inserts demonstration data. It should be used only after confirming the selected database."),
        ("php artisan serve", "Starts the Laravel HTTP server, normally at 127.0.0.1 on port 8000."),
        ("npm --prefix ../frontend run dev", "Starts the Vite development server and refreshes assets when frontend or watched backend files change."),
        ("npm --prefix ../frontend run build", "Creates optimized static assets in the frontend public directory for a stable demonstration or deployment."),
        ("php artisan queue:work", "Processes queued broadcasts, mail, and jobs. Realtime events can be created without reaching the browser when this process is stopped."),
        ("php artisan reverb:start", "Starts the WebSocket server that carries private order events to Laravel Echo in the browser."),
        ("php artisan schedule:work", "Runs scheduled commands continuously during local development. The abandoned cart reminder is scheduled daily at 08:00."),
        ("composer run dev", "Uses Concurrently to start the Laravel server, queue listener, Reverb, and frontend Vite process together. If one child fails, the combined command stops the others."),
        ("php artisan optimize:clear", "Clears cached configuration, routes, views, and events after environment changes or when stale values are suspected."),
        ("php artisan test --compact", "Runs the automated test suite in compact form before a demonstration or document checkpoint."),
    ])

    doc.add_heading("4.2.5 Environment Configuration", level=3)
    add_body(doc, "The .env file contains values that differ between machines and must not be committed. APP_URL must match the address used by the browser. DB_CONNECTION, DB_HOST, DB_PORT, DB_DATABASE, DB_USERNAME, and DB_PASSWORD select the database. SESSION_DRIVER, CACHE_STORE, and QUEUE_CONNECTION use database storage in this project. REVERB settings configure the WebSocket server. VITE_REVERB settings are exposed to the browser build. VIETQR settings define receiving bank information. Long running processes must be restarted after relevant changes.")
    add_code(doc, "cd backend\nphp artisan optimize:clear\nphp artisan serve --host=127.0.0.1 --port=8000\nphp artisan queue:work --sleep=3 --tries=3 --timeout=90\nphp artisan reverb:start --host=127.0.0.1 --port=8080\nnpm --prefix ../frontend run dev")

    doc.add_heading("4.3 Testing", level=2)
    doc.add_heading("4.3.1 Test Objective and Method", level=3)
    add_body(doc, "Testing focuses on business risks: authentication and authorization, price and stock integrity, component compatibility, order workflow, idempotent loyalty points, nonduplicate automation, private broadcasts, live search, recommendations, and VietQR data. Feature tests send requests through the Laravel testing kernel and use an isolated test database. Events, broadcasts, and messages are faked when the purpose is to verify dispatch behaviour without an external dependency.")
    add_body(doc, "The verification command is php artisan test --compact from the backend directory. At the latest report checkpoint, twenty one tests and one hundred twenty eight assertions passed in 2.51 seconds. Migration status showed all eleven migrations in the Ran state.")
    add_image(doc, PD / "test_process.png", "Figure 4-8. Automated test process")

    doc.add_heading("4.3.2 Functional Scenarios", level=3)
    add_body(doc, "The feature suite covers twelve representative business scenarios. All scenarios passed in the latest run.")
    add_numbered(doc, [
        "Registration and sign in create a valid customer session and make protected pages available.",
        "Catalog filtering and keyword search return only matching active products with pagination.",
        "Adding a valid quantity creates or updates the cart item without exceeding stock.",
        "An excessive quantity is rejected and leaves inventory unchanged.",
        "Checkout creates the order and immutable item snapshots, reduces stock, clears the cart, and rejects access by another customer.",
        "An incompatible PC build returns clear socket, memory, size, cooler, or power errors and cannot enter the cart.",
        "A complete compatible build is accepted and adds all selected components in one transaction.",
        "Only an allowed order state transition is accepted, and the change is written to history.",
        "Completing the same order cannot award loyalty points twice because the operation is idempotent.",
        "Processing an abandoned cart twice does not send the same cart version twice and records the selected language.",
        "The owner and an administrator can authorize the private order channel, while another customer receives a forbidden response.",
        "VietQR information contains the stored order total and order specific transfer content, and an administrator can confirm payment manually.",
    ])

    doc.add_heading("4.3.3 Completion Assessment", level=3)
    add_labeled_items(doc, [
        ("Customer shopping flow", "Completed. Catalog, search, cart, checkout, profile, order history, and order detail are operational."),
        ("PC Builder", "Completed for catalog based rules. The server validates socket, memory type, form factor, graphics card length, cooler support, and power capacity."),
        ("Administration", "Completed for the project scope. Dashboard, products, taxonomy, orders, payment confirmation, customers, Customer 360, and automation logs are available."),
        ("Realtime communication", "Completed in the local environment. Private channels, queued broadcasts, Reverb, Echo, dashboard insertion, administrator order list insertion, status updates, timelines, and toast messages are implemented."),
        ("VietQR", "Completed with manual confirmation. The customer receives per order QR information, while the administrator controls the paid or unpaid state."),
        ("Testing", "Completed for core workflows. Twenty one automated tests and one hundred twenty eight assertions pass."),
        ("Production readiness", "Not completed. Payment reconciliation, stock restoration, public endpoint security, mail delivery, process supervision, monitoring, and backup need further work."),
    ])

    doc.add_heading("4.3.4 Limitations and Risks", level=3)
    add_bullets(doc, [
        "Order cancellation does not yet restore stock through an idempotent inventory transaction.",
        "The current session based endpoint group needs a clearer cross site request boundary before public exposure.",
        "VietQR generates payment information but does not verify a bank transaction automatically.",
        "Local mail writes to logs, so actual delivery and retry behaviour are not demonstrated.",
        "Search based on LIKE conditions and recommendations that scan the catalog will not scale to a large inventory.",
        "Product images depend on external addresses and need managed storage, resizing, and rights review.",
        "End to end browser tests, accessibility automation, load tests, and security scans remain future tasks.",
        "A production database should use a supported version with regular backup and recovery verification.",
    ])

    doc.add_heading("4.3.5 Priority Improvements", level=3)
    add_numbered(doc, [
        "Restore stock idempotently when an eligible order is cancelled, and record inventory movements.",
        "Define a secure endpoint strategy with appropriate cross site request protection or token authentication.",
        "Integrate a payment provider or signed reconciliation webhook and store payment transactions.",
        "Use a process supervisor for the queue and Reverb, and configure scheduled execution, backup, log rotation, and monitoring.",
        "Synchronize project documentation, brand text, demonstration accounts, and deployment instructions.",
        "Add full text search, recommendation cache, vouchers, shipping, invoices, reviews, and deeper analytics.",
    ])

    doc.add_page_break()
    doc.add_heading("CHAPTER 5: CONCLUSION", level=1)
    doc.add_heading("5.1 Achieved Results", level=2)
    add_body(doc, "The project successfully produced the PC Components E-commerce and Custom PC Builder System with an end to end flow from discovery, search, and cart management to checkout, payment information, order tracking, and administration. Compared with a basic data management application, the system includes practical business behaviour: compatibility checking, transactional checkout, row locking, immutable order snapshots, real time updates through Reverb, idempotent loyalty awards, Customer 360, abandoned cart reminders, and per order VietQR data.")
    add_body(doc, "The source code is organized into backend and frontend directories. Ten service classes contain the main business rules, while eleven applied migrations and the seeders can recreate the database. The interface provides clear hierarchy and interaction states through thirty one Blade views and modular browser code. At the latest checkpoint, the system registered one hundred two routes and the automated suite passed all twenty one tests and one hundred twenty eight assertions. The system therefore meets the objectives of the foundation project and demonstrates requirement analysis, physical data modelling, web programming, concurrency control, event driven updates, and testing.")

    doc.add_heading("5.2 Limitations", level=2)
    add_body(doc, "The system is not ready for real commercial operation. Stock restoration after cancellation, automatic payment confirmation, real mail delivery, process supervision, backup, monitoring, load testing, and deeper security testing are not complete. These limitations do not prevent an academic demonstration, but they must be resolved before the application is offered to real customers.")

    doc.add_heading("5.3 Future Development", level=2)
    add_compact_bullets(doc, [
        "Create an inventory ledger with idempotent restoration, stock intake, and low stock alerts.",
        "Integrate signed payment notifications, payment transaction storage, refunds, and reconciliation.",
        "Extend PC Builder with benchmark data, purpose, budget, automatic selection, and shared configurations.",
        "Add vouchers, multiple shipping addresses, carriers, invoices, product reviews, and wish lists.",
        "Create a token based programming interface for mobile or a separate client and publish complete OpenAPI documentation.",
        "Introduce a search index, cache, Redis, monitoring, browser tests, security tests, and continuous delivery.",
    ])

    doc.add_page_break()
    doc.add_heading("REFERENCES", level=1)
    references = [
        "[1] Laravel. Laravel 12 documentation. https://laravel.com/docs/12.x. Accessed 10 August 2026.",
        "[2] Laravel. Broadcasting documentation. https://laravel.com/docs/12.x/broadcasting. Accessed 10 August 2026.",
        "[3] Laravel. Queue documentation. https://laravel.com/docs/12.x/queues. Accessed 10 August 2026.",
        "[4] Laravel. Database transaction documentation. https://laravel.com/docs/12.x/database#database-transactions. Accessed 10 August 2026.",
        "[5] PHP Documentation Group. PHP language reference. https://www.php.net/manual/en/langref.php. Accessed 10 August 2026.",
        "[6] MariaDB. Transactions and InnoDB lock modes. https://mariadb.com/docs/server. Accessed 10 August 2026.",
        "[7] Bootstrap Team. Bootstrap 5.3 documentation. https://getbootstrap.com/docs/5.3/getting-started/introduction/. Accessed 10 August 2026.",
        "[8] Vite Team. Vite guide and production build guide. https://vite.dev/guide/. Accessed 10 August 2026.",
        "[9] VietQR. Quick QR creation programming interface. https://vietqr.io/danh-sach-api/link-tao-ma-nhanh/api-tao-ma-qr/. Accessed 10 August 2026.",
        "[10] OWASP Foundation. Cross Site Request Forgery Prevention Cheat Sheet. https://cheatsheetseries.owasp.org. Accessed 10 August 2026.",
        "[11] PC Components E-commerce and Custom PC Builder System source in the local workspace, including backend routes, controllers, services, models, migrations and tests, together with frontend Blade views, JavaScript, CSS and Vite configuration. Reviewed 12 August 2026.",
    ]
    for item in references:
        add_body(doc, item, indent=False)

    props = doc.core_properties
    props.title = "PC Components E-commerce and Custom PC Builder System Foundation Project Report"
    props.subject = "E commerce system for computer components with PC Builder"
    props.author = "Nguyen Minh Tri"
    props.keywords = "Laravel, e commerce, PC Builder, Reverb, VietQR, PowerDesigner"
    props.comments = "Rewritten in the CT216H foundation project form."

    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    doc.settings.element.append(update)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(OUT)
    return

    doc.add_page_break()
    doc.add_heading("APPENDIX A. INSTALLATION GUIDE", level=1)
    doc.add_heading("A.1. Prerequisites", level=2)
    add_bullets(doc, [
        "PHP 8.2 or later with extensions required by Laravel, Composer, Node.js, and npm.",
        "A running MariaDB or MySQL service and an empty hobby_ecommerce database using utf8mb4.",
        "A project source copy and write permission for storage and bootstrap/cache.",
        "PowerDesigner is optional for running the application and is required only for editing the supplied PDM and BPM diagrams.",
    ])

    doc.add_heading("A.2. Installation", level=2)
    add_code(doc, "cd G:\\HK3-2026\\CT216H\\hobby-model-ecommerce\ncomposer install\nCopy-Item .env.example .env\nphp artisan key:generate\nnpm install\nphp artisan migrate --seed\nnpm run build\nphp artisan test")
    add_numbered(doc, [
        "Copy .env.example to .env and enter the database values for the local machine.",
        "Run key:generate once to create an application key. Never publish the .env file.",
        "Run migrate --seed. Back up valuable data and do not use migrate:fresh when the database must be preserved.",
        "Use npm run build for stable static assets or npm run dev while editing the interface.",
        "Run the automated suite and confirm that every test passes before demonstration.",
    ])

    doc.add_heading("A.3. Development runtime", level=2)
    add_body(doc, "The combined command starts the project development processes. If it exits with code 1, run each process in a separate terminal so the first specific error remains visible.")
    add_code(doc, "composer run dev\n\n# Terminal 1\nphp artisan serve --host=127.0.0.1 --port=8000\n\n# Terminal 2\nphp artisan queue:work --sleep=3 --tries=3 --timeout=90\n\n# Terminal 3\nphp artisan reverb:start --host=127.0.0.1 --port=8080\n\n# Terminal 4\nnpm run dev\n\n# Optional terminal for scheduled automation\nphp artisan schedule:work")
    add_body(doc, "Open http://127.0.0.1:8000. Demonstration accounts defined by the seeder must be used only in the local environment and must be changed or removed before public access.")

    doc.add_heading("A.4. Common problems", level=2)
    add_table(doc, ["Symptom", "Common cause", "Solution"], [
        ["No data", "Migrations or seeders were not executed, or the application uses another database.", "Review .env, run php artisan migrate:status, and run php artisan db:seed."],
        ["composer run dev exits", "One child process failed and the combined script stopped the remaining processes.", "Run each process separately and inspect the first error."],
        ["No realtime update", "Queue or Reverb is stopped, browser settings are stale, or the channel is unauthorized.", "Start queue and Reverb, clear caches, rebuild assets, and inspect channel authorization."],
        ["Port 8000 or 8080 is busy", "An earlier process is still listening.", "Stop the earlier process or use another port and update .env."],
        ["QR image is absent", "VietQR is disabled or bank information is incomplete.", "Complete the configuration, clear caches, and reopen a BANK_TRANSFER order."],
        ["419 Page Expired", "Protection token or session domain does not match.", "Use @csrf or X-CSRF-TOKEN and verify APP_URL and SESSION_DOMAIN."],
        ["Old interface assets", "The Vite build or browser cache is stale.", "Run npm run build, clear Laravel caches, and perform a hard reload."],
    ], "Table A.1. Common problems and solutions")

    doc.add_page_break()
    doc.add_heading("APPENDIX B. USER GUIDE", level=1)
    doc.add_heading("B.1. Customer", level=2)
    add_numbered(doc, [
        "Register or sign in. Use the header search for live suggestions or open the component catalog for filters.",
        "Open a product, review specifications and recommendations, and add the product to the cart.",
        "In PC Builder, select processor, motherboard, memory, graphics card, storage, power supply, and case. Resolve every compatibility warning.",
        "Open the cart, update quantities, continue to checkout, enter shipping information, and select cash on delivery or VietQR bank transfer.",
        "Open order history to view details, payment information, and the status timeline. For VietQR, transfer the exact amount and content, then wait for administrator confirmation.",
        "Open the account page to update profile information, change the password, and review loyalty points.",
    ])

    doc.add_heading("B.2. Administrator", level=2)
    add_numbered(doc, [
        "Sign in with an administrator account and open /admin. Review dashboard indicators and recent orders.",
        "Create or edit products and provide the correct component_type and compatibility specifications.",
        "Manage categories and brands while preserving relationships for products that still use them.",
        "Search and filter orders, confirm BANK_TRANSFER payment, and move each order through an allowed state transition.",
        "Review Customer 360, spending, average order value, recency, frequency, monetary value, segment, preferences, and loyalty history.",
        "Review marketing automation logs and run the abandoned cart process manually for a demonstration when required.",
    ])

    doc.add_heading("B.3. Manual realtime test", level=2)
    add_numbered(doc, [
        "Confirm that the HTTP server, queue worker, Reverb, and built or development assets are active.",
        "Sign in as administrator in browser window A.",
        "Sign in as customer in a private browser window B and create an order.",
        "Observe window A. The order metric, recent order row, and notification should update without reload.",
        "Change the order state as administrator and observe window B on the order detail page. The status and timeline should update.",
        "If no update appears, inspect the browser console, Reverb output, jobs, failed_jobs, and channel authorization.",
    ])

    doc.add_page_break()
    doc.add_heading("APPENDIX C. GLOSSARY AND COMMAND NOTES", level=1)
    add_table(doc, ["Term or command", "Explanation"], [
        ["Artisan", "The Laravel command line tool. Laravel framework commands begin with php artisan."],
        ["Migration", "A versioned description of a database structure change used to create a controlled schema."],
        ["Seeder", "Code that inserts sample or baseline data."],
        ["Eloquent", "The Laravel object relational mapper that maps tables to models and relationships."],
        ["Middleware", "A layer that runs before or after a controller for authentication, locale, role, protection, or limits."],
        ["Transaction", "A group of database changes that commit together or roll back together."],
        ["lockForUpdate", "A SELECT FOR UPDATE operation that locks selected rows until the transaction ends."],
        ["Queue", "A task list used for work that should not delay the current request."],
        ["Worker", "A long running process that receives and executes queue jobs."],
        ["Scheduler", "The Laravel scheduling system. schedule:work or an operating system task activates scheduled commands."],
        ["Reverb", "The official Laravel WebSocket server used by the project."],
        ["Echo", "A JavaScript library that subscribes to channels and listens for broadcast events."],
        ["Private channel", "A realtime channel that requires authentication and authorization before subscription."],
        ["Vite", "The development server and asset build tool for CSS and JavaScript."],
        ["CSRF", "An attack that abuses an authenticated browser cookie to send an unwanted state changing request from another site."],
        ["Idempotent", "A repeated operation produces the intended business effect only once."],
        ["VietQR bank ID", "The bank identifier or BIN, such as 970422 for MB Bank. It is not the account number."],
    ], "Table C.1. Glossary and command explanations")

    trailing = doc.paragraphs[-1]._element
    trailing.getparent().remove(trailing)

    props = doc.core_properties
    props.title = "PC Components E-commerce and Custom PC Builder System Foundation Project Report"
    props.subject = "E commerce system for computer components with PC Builder"
    props.author = "Nguyen Minh Tri"
    props.keywords = "Laravel, e commerce, PC Builder, Reverb, VietQR, PowerDesigner"
    props.comments = "English report with PowerDesigner data and process diagrams."

    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    doc.settings.element.append(update)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build_report()
