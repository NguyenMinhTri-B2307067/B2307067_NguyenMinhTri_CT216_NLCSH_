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
OUT = ROOT / "output" / "docs" / "elite-pc-report-english-body.docx"
PD = ROOT / "tmp" / "powerdesigner-report" / "final-images"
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
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.first_line_indent = Cm(1)

    for style_name, size, before, after in (
        ("Title", 18, 0, 18),
        ("Heading 1", 16, 18, 12),
        ("Heading 2", 14, 12, 6),
        ("Heading 3", 13, 9, 3),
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
        if style_name in ("Title", "Heading 1"):
            style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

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
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        set_font(p.add_run("• " + item), 13)


def add_numbered(doc: Document, items: Iterable[str]):
    for number, item in enumerate(items, 1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        set_font(p.add_run(f"{number}. {item}"), 13)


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
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table)
    cell = table.cell(0, 0)
    set_cell_margins(cell, 100, 120, 100, 120)
    p = cell.paragraphs[0]
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.0
    for line_index, line in enumerate(code.splitlines()):
        if line_index:
            p.add_run().add_break()
        run = p.add_run(line)
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0, 0, 0)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_running_header(section, text: str):
    section.header.is_linked_to_previous = False
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_font(p.add_run(text), 10, False, True)


def build_report():
    doc = Document()
    configure_styles(doc)
    configure_section(doc.sections[0])
    set_page_numbering(doc.sections[0], "lowerRoman", 1)
    add_footer_page_number(doc.sections[0])

    add_front_title(doc, "ACKNOWLEDGEMENTS")
    add_body(doc, "During the completion of this foundation project, I received valuable guidance from the lecturers of the College of Information and Communication Technology at Can Tho University. Their courses in web programming, database design, system analysis, and software engineering provided the technical basis for this work.")
    add_body(doc, "I would like to thank my supervisor for comments on project scope, functional organization, data modelling, and evaluation methods. These comments helped transform the application from a simple data management exercise into an e commerce system with product discovery, compatibility checking, transactional checkout, order management, real time updates, VietQR payment support, and administrative functions.")
    add_body(doc, "I also thank my family and friends for testing the interface and sharing practical feedback about the user experience. Although the report and application have been reviewed carefully, limitations may remain. I welcome further comments that can guide future improvement.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_font(p.add_run("Student\nNguyen Minh Tri"), 13, False, True)

    doc.add_page_break()
    add_front_title(doc, "ABSTRACT")
    add_body(doc, "This project develops ELITE PC, an e commerce system for computer components with an integrated PC Builder. The system addresses three connected needs. It provides a complete online purchasing process, helps customers select compatible components, and centralizes catalog, inventory, order, customer, loyalty, and marketing operations for administrators.")
    add_body(doc, "The server uses Laravel 12 and PHP 8.2. Blade, Bootstrap 5.3, JavaScript, and Vite implement the presentation layer. MariaDB with the InnoDB engine stores transactional data. Laravel Reverb and Laravel Echo deliver real time order updates. Checkout recalculates prices on the server, locks product rows, and stores order item snapshots inside a database transaction. PC Builder validates CPU socket, memory type, motherboard form factor, graphics card length, cooling constraints, and power supply capacity. VietQR data is generated for each bank transfer order using the exact amount and transfer content.")
    add_body(doc, "The completed application contains customer and administrator modules, live search suggestions, content based recommendations, cart and checkout workflows, order history, loyalty points, Customer 360, abandoned cart automation, and real time updates. The demonstration database contains twenty four products across eight component groups and nineteen brands. The automated suite contains twenty one tests and one hundred twenty eight assertions. All tests passed at the time of evaluation. The result is suitable for an academic demonstration, while a commercial deployment would require automatic payment verification, inventory restoration after cancellation, stronger application programming interface boundaries, monitoring, backup, and supervised background processes.")
    add_body(doc, "Keywords: e commerce, computer components, PC Builder, Laravel, real time communication, VietQR, customer relationship management.", indent=False)

    doc.add_page_break()
    add_front_title(doc, "TABLE OF CONTENTS")
    p = doc.add_paragraph()
    add_field(p.add_run(), 'TOC \\o "1-3" \\h \\z \\u')

    doc.add_page_break()
    add_front_title(doc, "LIST OF FIGURES")
    figures = [
        "Figure 1.1. System actors and functional scope",
        "Figure 2.1. Logical architecture of ELITE PC",
        "Figure 2.2. Entity relationship diagram",
        "Figure 2.3. Checkout and payment process",
        "Figure 2.4. PC Builder compatibility process",
        "Figure 2.5. Real time order update flow",
        "Figure 3.1. ELITE PC home page",
        "Figure 3.2. Component catalog and filters",
        "Figure 3.3. Live search suggestions",
        "Figure 3.4. PC Builder interface",
        "Figure 3.5. Administrator dashboard",
        "Figure 3.6. Administrator order list",
        "Figure 3.7. Local runtime processes",
        "Figure 4.1. Automated test process",
    ]
    add_bullets(doc, figures)
    add_front_title(doc, "LIST OF TABLES")
    tables = [
        "Table 1.1. Actors and access rights", "Table 1.2. Functions by module",
        "Table 1.3. Nonfunctional requirements", "Table 2.1. Technology selection",
        "Table 2.2. Main data groups", "Table 2.3. Order state transitions",
        "Table 2.4. PC Builder compatibility rules", "Table 3.1. Verified environment",
        "Table 3.2. Runtime commands", "Table 4.1. Functional test scenarios",
        "Table 4.2. Completion assessment", "Table A.1. Common problems and solutions",
        "Table C.1. Glossary and command explanations",
    ]
    add_bullets(doc, tables)

    main = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section(main)
    set_page_numbering(main, "decimal", 1)
    add_footer_page_number(main)
    add_running_header(main, "FOUNDATION PROJECT REPORT   ELITE PC")

    doc.add_heading("INTRODUCTION", level=1)
    doc.add_heading("1. Problem statement", level=2)
    add_body(doc, "Demand for personally assembled computers continues to grow because customers want performance that matches a specific budget and purpose. A complete computer is formed from several component groups with connected technical constraints. A processor and motherboard must share a socket. Memory must match the motherboard memory generation. The motherboard and case must support compatible form factors. A graphics card must fit inside the case, and the power supply must provide enough capacity for the selected configuration. A conventional product list does not prevent a new customer from choosing an incompatible combination.")
    add_body(doc, "The store also requires a consistent process for products, inventory, carts, orders, payment, and customer data. Price and stock must be verified by the server during checkout. Historical orders must remain correct when a product price changes. Administrators need prompt information about new orders, and customers should see order progress without reloading a page. Completed transactions also provide useful data for loyalty points, customer segmentation, and abandoned cart reminders.")
    add_body(doc, "ELITE PC was therefore designed as a realistic e commerce product instead of a basic create, read, update, and delete exercise. The project combines a complete shopping flow, a PC Builder, real time order events, VietQR payment information, and Customer 360. The main design priorities are data integrity, understandable business rules, testability, and a clean interface.")

    doc.add_heading("2. Objectives", level=2)
    add_bullets(doc, [
        "Build an e commerce website for computer components from product discovery to order tracking.",
        "Provide a PC Builder that detects common compatibility conflicts and calculates total cost and recommended power capacity.",
        "Protect checkout data with server validation, transactions, row locks, and immutable order item snapshots.",
        "Deliver real time order updates to administrators and authorized customers through private channels.",
        "Support catalog management, Customer 360, loyalty points, and marketing automation.",
        "Organize complex operations in service classes and verify core behaviour with automated tests.",
    ])

    doc.add_heading("3. Scope and method", level=2)
    add_body(doc, "The research object is an e commerce workflow for computer components and compatibility rules based on catalog specifications. The implemented scope is a monolithic web application running on Windows with XAMPP and a relational database. It includes a bilingual interface and a demonstration store. The project does not provide professional benchmark advice, actual carrier integration, automatic bank reconciliation, or production infrastructure with a service level agreement.")
    add_body(doc, "The implementation method includes actor analysis, workflow definition, physical data modelling, layered architecture design, iterative module development, sample data generation, PHPUnit testing, and browser based interface review. The report compares the design directly with routes, controllers, services, models, migrations, JavaScript modules, Blade views, environment configuration, and test results from the project workspace.")

    doc.add_heading("4. Report organization", level=2)
    add_body(doc, "Chapter One specifies actors, functions, workflows, and quality requirements. Chapter Two explains technology choices, architecture, the data model, checkout integrity, PC Builder logic, search, real time communication, customer management, and security. Chapter Three presents implementation results and runtime commands. Chapter Four evaluates test results, completion, limitations, and priorities. The final sections contain conclusions, references, and practical appendices.")

    doc.add_page_break()
    doc.add_heading("CHAPTER 1. REQUIREMENTS AND FUNCTIONS", level=1)
    doc.add_heading("1.1. Actors", level=2)
    add_image(doc, PD / "functional_scope.png", "Figure 1.1. System actors and functional scope")
    add_table(doc, ["Actor", "Main rights and functions", "Restriction"], [
        ["Visitor", "Browse the home page, catalog, filters, live search, product details, and recommendations. Register or sign in. Try component selection.", "Cannot complete checkout, view private orders, or add a complete build to a persistent cart."],
        ["Customer", "Manage profile, cart, checkout, order history, VietQR instructions, loyalty points, and PC Builder configurations.", "Can access only data that belongs to the authenticated account."],
        ["Administrator", "Manage products, categories, brands, stock, orders, payment confirmation, customers, automation logs, and dashboard information.", "Protected by authentication and administrator role middleware."],
        ["Background process", "Process queued broadcasts and messages, execute scheduled automation, and publish WebSocket events.", "Runs with server permissions and has no interactive interface."],
    ], "Table 1.1. Actors and access rights")

    doc.add_heading("1.2. Functions by module", level=2)
    add_table(doc, ["Module", "Functions"], [
        ["Account", "Registration, sign in, password reset, profile update, language preference, role control, and loyalty history."],
        ["Catalog", "Category and brand browsing, filters, sorting, stock status, product details, images, technical specifications, and related products."],
        ["Search", "Debounced keyword suggestions with keyboard control, compact result data, and a link to the full result page."],
        ["PC Builder", "Component selection, missing group detection, socket validation, memory validation, form factor checks, length checks, and power estimation."],
        ["Cart", "Add, update, and remove items. Check active status and available stock before every quantity change."],
        ["Checkout", "Collect shipping information, recalculate totals, lock product rows, create order snapshots, reduce stock, and clear the cart."],
        ["Payment", "Cash on delivery and VietQR bank transfer. Display exact amount, transfer content, account information, and manual payment status."],
        ["Orders", "Customer history, status timeline, administrator search and filters, valid state changes, and payment confirmation."],
        ["Real time updates", "Notify administrators of new orders and update status pills, recent orders, timelines, and messages without page reload."],
        ["Customer management", "Customer 360 metrics, spending, recency, frequency, monetary value, segment, preferences, and point transactions."],
        ["Automation", "Detect carts inactive for twenty four hours, send a localized reminder, and record success, failure, or skip results."],
    ], "Table 1.2. Functions by module")

    doc.add_heading("1.3. Main functional flows", level=2)
    doc.add_heading("1.3.1. Product discovery", level=3)
    add_body(doc, "A visitor enters through the home page and can move directly to the catalog or PC Builder. The catalog accepts search text, category, brand, socket, memory type, form factor, price range, availability, and sort order. The controller builds a conditional query and paginates the result. Product cards emphasize image, brand, product name, current price, stock state, and the primary action.")
    add_body(doc, "The header search uses a short delay after typing so that the browser does not send one request for every key. An earlier request is cancelled when a new keyword arrives. The suggestion panel contains no more than six results, supports arrow keys and selection, and provides a final link to the complete result page.")

    doc.add_heading("1.3.2. Cart, checkout, and order", level=3)
    add_body(doc, "A customer adds products to a cart. Every change verifies that the product is active and that the requested quantity does not exceed available stock. At checkout, the browser sends shipping data and the selected payment method. The server does not trust a total calculated by the browser. It loads the products again, locks affected rows, calculates subtotal and shipping fee, and creates the order inside one database transaction.")
    add_body(doc, "An order moves through pending, confirmed, processing, shipping, and completed states. Cancelled is a terminal branch that is permitted only from defined earlier states. The customer sees a status timeline. The administrator can search, filter, inspect, change valid states, and confirm payment for a VietQR order.")

    doc.add_heading("1.3.3. PC Builder", level=3)
    add_body(doc, "The user selects a processor, motherboard, memory, graphics card, storage device, power supply, case, and optional cooler. After each selection, the browser submits selected product identifiers. The service loads real product records, groups them by component type, evaluates compatibility, and returns missing groups, conflicts, total price, and estimated power requirement. Only a complete compatible configuration with sufficient stock can be added to the cart.")

    doc.add_heading("1.4. Nonfunctional requirements", level=2)
    add_table(doc, ["Area", "Requirement", "Current response"], [
        ["Usability", "Clear hierarchy, consistent cards, useful empty states, keyboard search, and readable feedback.", "Bootstrap components, shared Blade components, focus styles, status pills, and responsive layouts."],
        ["Integrity", "Client changes must not modify price, stock, or compatibility results.", "Server recalculation, validation, transactions, row locks, and service level checks."],
        ["Security", "Private data and administrator actions require authorization.", "Authentication, role middleware, private channel authorization, validation, and escaped Blade output."],
        ["Performance", "Catalog and suggestion requests must remain responsive for demonstration data.", "Pagination, indexed filters, six suggestion results, request cancellation, and client cache."],
        ["Maintainability", "Business rules should not be duplicated across controllers.", "Checkout, order, loyalty, recommendation, automation, and builder service classes."],
        ["Testability", "Core workflows must be reproducible before demonstration.", "Database based feature tests, event and mail fakes, and isolated assertions."],
    ], "Table 1.3. Nonfunctional requirements")

    doc.add_heading("1.5. Acceptance conditions", level=2)
    add_bullets(doc, [
        "A user can register, select products, manage a cart, complete checkout, and view an order.",
        "The server rejects socket, memory, form factor, graphics card length, and power conflicts.",
        "Concurrent checkout operations cannot reduce stock below zero.",
        "New orders and status changes appear in authorized interfaces without manual reload.",
        "VietQR information contains the correct amount and a unique order reference.",
        "Automated tests for core modules pass before the report is packaged.",
    ])

    doc.add_page_break()
    doc.add_heading("CHAPTER 2. SOLUTION DESIGN", level=1)
    doc.add_heading("2.1. Technology selection", level=2)
    add_table(doc, ["Technology", "Purpose", "Reason"], [
        ["PHP 8.2", "Server language", "Supported by the local XAMPP environment and compatible with Laravel 12."],
        ["Laravel 12", "Web framework", "Provides routing, validation, Eloquent, queues, broadcasting, scheduling, authorization, and testing."],
        ["Blade", "Server rendered views", "Keeps the customer and administrator interface within one application and supports reusable components."],
        ["Bootstrap 5.3", "Layout and interface foundation", "Responsive grid and accessible component conventions reduce implementation time."],
        ["JavaScript and Vite", "Browser interaction and assets", "Supports live search, realtime updates, PC Builder interaction, modules, and production builds."],
        ["MariaDB and InnoDB", "Relational storage", "Foreign keys, transactions, indexes, and row locks support order integrity."],
        ["Laravel Reverb and Echo", "Real time communication", "Official Laravel WebSocket server and browser subscription library."],
        ["VietQR", "Bank transfer image", "Generates a scannable payment image from bank, account, amount, and order reference data."],
        ["PHPUnit", "Automated verification", "Integrated with the Laravel testing kernel and database helpers."],
        ["PowerDesigner", "Data and process modelling", "Produces editable PDM and BPM sources used by the report diagrams."],
    ], "Table 2.1. Technology selection")

    doc.add_heading("2.2. Overall architecture", level=2)
    add_image(doc, PD / "system_architecture.png", "Figure 2.1. Logical architecture of ELITE PC")
    add_body(doc, "ELITE PC is a layered monolithic web application. Routes define the address and method. Middleware manages sessions, authentication, locale, administrator roles, cross site request protection, and request limits. Controllers validate incoming data and coordinate an HTML or JSON response. Complex business rules are delegated to services such as CheckoutService, OrderService, PcBuilderService, CRMService, LoyaltyService, MarketingAutomationService, RecommendationService, and VietQrService.")
    add_body(doc, "Eloquent models map domain concepts to relational tables. MariaDB persists user, catalog, cart, order, history, point, automation, and viewing data. Queue jobs separate broadcasts and messages from the response path. Reverb publishes events through private WebSocket channels, while Echo listens in the browser and updates the document object model.")

    doc.add_heading("2.3. Request lifecycle", level=2)
    add_numbered(doc, [
        "The browser sends an HTTP request with session cookies and a protection token when data changes.",
        "The web server forwards the request to the Laravel entry point.",
        "The router selects a route and executes middleware for locale, authentication, role, and limits.",
        "The controller validates input and delegates business rules to a service.",
        "The service queries Eloquent models and performs a transaction when several records must change together.",
        "After a successful commit, events and background jobs are dispatched.",
        "The controller returns a Blade page, redirect, or JSON response. Echo may later apply a realtime event to the current page.",
    ])

    doc.add_heading("2.4. Database design", level=2)
    add_image(doc, PD / "erd.png", "Figure 2.2. Entity relationship diagram", 16.0)
    add_body(doc, "The physical data model is derived from the Laravel migrations. Primary keys and foreign keys are represented explicitly. The model separates account, catalog, cart, order, loyalty, automation, and behavioural data while preserving the links required for business workflows.")
    add_table(doc, ["Data group", "Main tables", "Purpose"], [
        ["Identity", "users, sessions, password_reset_tokens", "Accounts, roles, profiles, language, points, sessions, and password reset information."],
        ["Catalog", "categories, brands, scales, materials, products, product_images, tags, product_tag", "Commercial and technical product information, images, classification, and component attributes."],
        ["Cart", "carts, cart_items", "One active cart for each user and unique product quantities within that cart."],
        ["Orders", "orders, order_items, order_status_history", "Totals, payment, shipping snapshot, item snapshot, and status audit trail."],
        ["Loyalty", "point_transactions", "Idempotent point awards linked to user and order."],
        ["Automation", "marketing_automation_logs", "Abandoned cart processing results and delivery information."],
        ["Behaviour", "product_views", "Product view events associated with a user or anonymous session."],
    ], "Table 2.2. Main data groups")

    doc.add_heading("2.4.1. Product data", level=3)
    add_body(doc, "The products table stores commercial fields such as sku, name, price, sale_price, stock_quantity, catalog_status, category_id, and brand_id. It also contains builder fields such as component_type, socket, memory_type, form_factor, wattage, recommended_psu_wattage, tdp_wattage, length_mm, max_gpu_length_mm, warranty_months, and technical_specs. Frequently filtered properties use regular columns. Flexible properties remain in JSON so different component groups can store additional specifications without excessive subtype tables.")

    doc.add_heading("2.4.2. Order snapshots", level=3)
    add_body(doc, "The order_items table stores product_id when the product still exists, but it also stores product_name_vi, product_name_en, sku, unit_price, quantity, and line_total at purchase time. This immutable snapshot prevents later catalog edits from changing historical transactions. The approach is necessary for order display, revenue reporting, and payment reconciliation.")

    doc.add_heading("2.4.3. Keys and indexes", level=3)
    add_body(doc, "Foreign keys protect relationships between parent and child rows. Unique indexes protect email, slug, sku, order_code, and selected duplicate prevention rules. Fields that appear frequently in filters include status, catalog_status, component_type, category_id, brand_id, and created_at. JSON is suitable for display attributes, but any attribute that becomes a common filter should be promoted to an indexed column.")

    doc.add_heading("2.5. Checkout and order management", level=2)
    add_image(doc, PD / "checkout_process.png", "Figure 2.3. Checkout and payment process")
    add_body(doc, "CheckoutService loads the authenticated cart and rejects an empty cart. It obtains product identifiers and applies lockForUpdate to affected product rows. While the transaction remains open, another checkout that needs the same row must wait. The service checks catalog_status and stock_quantity again, calculates subtotal from the server price, applies shipping rules, and creates the order and item snapshots.")
    add_body(doc, "Stock is reduced only after validation. The cart is cleared within the same transaction. Events are broadcast after a successful commit so a client cannot receive an order that is later rolled back. A failure causes every database change in the transaction to be rolled back.")
    add_table(doc, ["Current state", "Allowed next state", "Meaning"], [
        ["PENDING", "CONFIRMED or CANCELLED", "The order exists and awaits administrator review."],
        ["CONFIRMED", "PROCESSING or CANCELLED", "The order is accepted and can enter preparation."],
        ["PROCESSING", "SHIPPING or CANCELLED", "Items are being prepared."],
        ["SHIPPING", "COMPLETED", "The order has left the store."],
        ["COMPLETED", "None", "The workflow is complete and loyalty points may be awarded."],
        ["CANCELLED", "None", "The order is closed without completion."],
    ], "Table 2.3. Order state transitions")

    doc.add_heading("2.6. PC Builder algorithm", level=2)
    add_image(doc, PD / "pc_builder_compatibility.png", "Figure 2.4. PC Builder compatibility process")
    add_table(doc, ["Component pair", "Condition", "Violation message"], [
        ["Processor and motherboard", "socket values must match", "The processor socket is not supported by the selected motherboard."],
        ["Motherboard and memory", "memory_type values must match", "The selected memory generation is not supported."],
        ["Motherboard and case", "the case must support the motherboard form_factor", "The motherboard does not fit the selected case."],
        ["Graphics card and case", "length_mm must not exceed max_gpu_length_mm", "The graphics card is longer than the case clearance."],
        ["Processor and cooler", "the cooler socket list must include the processor socket", "The cooler does not support the selected processor socket."],
        ["Build and power supply", "power supply wattage must meet estimated demand", "The selected power supply capacity is insufficient."],
    ], "Table 2.4. PC Builder compatibility rules")
    add_body(doc, "For a selected product set S, the configuration is complete when all seven required component groups exist. It is compatible when the error set is empty. Total price is the sum of current server prices. Power demand first uses the graphics card recommended_psu_wattage when available. Otherwise, the estimate uses processor thermal design power, graphics card thermal design power, and a fixed allowance for the motherboard, storage, fans, and load variation.")
    add_body(doc, "The browser is not trusted for component type, price, or compatibility status. Before adding a build, PcBuilderService reloads all products by identifier, groups them by component_type, repeats every rule, verifies catalog_status and stock_quantity, and then delegates insertion to CartService inside a transaction.")

    doc.add_heading("2.7. Search and recommendations", level=2)
    add_body(doc, "Live search uses a delay of two hundred fifty milliseconds, AbortController to cancel an outdated request, and a Map cache for keywords during the page session. The endpoint returns only the information required by the suggestion panel and limits the result count. The method is efficient for the demonstration catalog. A larger catalog should use a full text index or a dedicated search service.")
    add_body(doc, "RecommendationService uses explainable content signals. A shared category has the highest score, followed by a shared component type and brand. Matching socket, memory type, and form factor add smaller values. Candidates with no similarity are removed, and the highest results are returned. The method is transparent and appropriate for the project scale, although production use should reduce the candidate set through indexed queries and caching.")

    doc.add_heading("2.8. Real time design", level=2)
    add_image(doc, PD / "realtime_flow.png", "Figure 2.5. Real time order update flow")
    add_body(doc, "OrderCreated and OrderStatusUpdated implement Laravel broadcasting. Administrators subscribe to the private admins channel. A customer subscribes to orders.{id}, and channel authorization verifies ownership before accepting the subscription. A database queue worker handles the broadcast, Reverb publishes the WebSocket message, and Echo receives the event in the browser.")
    add_body(doc, "The interface then updates the total order metric, inserts a recent order row, changes a status pill, appends a timeline item, or displays a notification. Broadcasting after commit prevents a client from observing rolled back state. Local realtime operation requires the HTTP server, queue worker, and Reverb server. The Vite development server is also required when assets have not been built.")

    doc.add_heading("2.9. Customer management and automation", level=2)
    add_body(doc, "CRMService aggregates completed orders to calculate total spending, completed order count, average order value, recency, frequency, monetary value, and preferred categories and brands. The current segments are NEW, ACTIVE, LOYAL, HIGH_VALUE, and INACTIVE. This rule based Customer 360 view helps the administrator understand value and behaviour beyond a simple account list.")
    add_body(doc, "LoyaltyService awards floor(total divided by ten thousand) points when an order reaches COMPLETED. The order row is locked. The points_awarded flag and the unique order_id in point_transactions make the operation idempotent. MarketingAutomationService finds carts with items whose updated_at value is older than twenty four hours. It avoids sending another message for the same cart version, uses preferred_language, and records SUCCESS, FAILED, or SKIPPED.")

    doc.add_heading("2.10. Security and integrity", level=2)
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
    doc.add_heading("CHAPTER 3. IMPLEMENTATION AND RESULTS", level=1)
    doc.add_heading("3.1. Verified environment", level=2)
    add_table(doc, ["Component", "Verified value"], [
        ["Operating environment", "Windows with XAMPP"],
        ["PHP", "8.2 or later"],
        ["Framework", "Laravel 12"],
        ["Database", "MariaDB 10.4 with InnoDB"],
        ["Interface", "Blade, Bootstrap 5.3, JavaScript"],
        ["Asset tool", "Vite"],
        ["Realtime", "Laravel Reverb and Laravel Echo"],
        ["Queue", "Database queue connection"],
        ["Testing", "PHPUnit through Laravel test commands"],
        ["Modelling", "PowerDesigner 16.7"],
    ], "Table 3.1. Verified environment")

    doc.add_heading("3.2. Module implementation", level=2)
    doc.add_heading("3.2.1. Catalog and interface", level=3)
    add_body(doc, "Category, Brand, and Product are mapped through Eloquent. Blade pages reuse product card, section header, statistic card, and empty state components. The catalog receives search, category, brand, socket, memory_type, form_factor, minimum price, maximum price, availability, and sort parameters. The controller adds conditions and pagination, while the view presents filters and consistent product cards.")

    doc.add_heading("3.2.2. Routes and endpoints", level=3)
    add_body(doc, "The application contains one hundred two routes. Customer and system pages, administrator pages, and endpoint routes are grouped by authentication, guest, administrator, and throttle middleware. The endpoint group currently shares the web session because it is consumed by JavaScript within the same application. It is not yet an independent public programming interface. The /up route provides a simple health check.")

    doc.add_heading("3.2.3. VietQR payment", level=3)
    add_body(doc, "When VIETQR_ENABLED and bank information are configured, checkout offers BANK_TRANSFER. VietQrService builds an image address from bank_id, account_no, and the compact2 template. The amount value is the order total. The addInfo value combines a configured prefix and order_code. The order page displays the QR image, exact amount, transfer content, account name, payment state, and a notice that the administrator confirms payment manually.")

    doc.add_heading("3.3. Customer interface results", level=2)
    add_image(doc, UI / "image7.png", "Figure 3.1. ELITE PC home page")
    add_body(doc, "The home page uses a clear hero area with actions for PC Builder and the component catalog. The navigation bar contains central search, language selection, account access, and cart state. Visual priority moves from the main value proposition to categories and products. Light backgrounds, generous spacing, rounded cards, and restrained decoration create the appearance of a real store rather than a data entry screen.")
    add_image(doc, UI / "image8.png", "Figure 3.2. Component catalog and filters")
    add_body(doc, "The component page separates the filter area from results. Customers can combine category, brand, socket, memory type, form factor, price, stock, and sorting criteria. Each card contains an image, brand, name, price, stock message, and cart action. Demonstration prices are set to 2000 VND, while existing order items keep their historical price snapshot.")
    add_image(doc, UI / "image9.png", "Figure 3.3. Live search suggestions")
    add_body(doc, "Typing Ryzen returns compact processor suggestions with a thumbnail, short specification, and price. The final item opens the complete result page. The panel manages aria attributes, options, selected state, escape behaviour, arrow key navigation, and enter selection.")

    doc.add_heading("3.4. PC Builder result", level=2)
    add_image(doc, UI / "image10.png", "Figure 3.4. PC Builder interface")
    add_body(doc, "PC Builder presents eight component slots on the left and a stable summary on the right. Each slot indicates whether it is required or optional. The summary shows selected count, missing groups, compatibility errors, total price, and recommended power capacity. The layout suggests a useful sequence without forcing one strict order, because the server reanalyzes the complete selected set after every change.")

    doc.add_heading("3.5. Administrator interface results", level=2)
    add_image(doc, UI / "image11.png", "Figure 3.5. Administrator dashboard")
    add_body(doc, "The dashboard displays completed revenue, total orders, customers, and active products. The recent order table contains data attributes and an HTML template so JavaScript can insert an OrderCreated result. The sidebar keeps administrator modules consistent, while the page title and product action establish clear visual hierarchy.")
    add_image(doc, UI / "image12.png", "Figure 3.6. Administrator order list")
    add_body(doc, "The order list supports order code and customer search, status filters, and detail access. On the first result page, a new order that matches the active filter is inserted at the top and the row beyond the page size is removed from the document. Status changes update the class and label of the status pill. The detail page also appends a timeline item from the same event.")

    doc.add_heading("3.6. Runtime commands", level=2)
    add_image(doc, PD / "local_runtime.png", "Figure 3.7. Local runtime processes")
    add_table(doc, ["Command", "Purpose", "When used"], [
        ["composer install", "Installs PHP packages listed in composer.lock.", "First installation or after dependency changes."],
        ["npm install", "Installs browser build packages from package lock data.", "First installation or after front end dependency changes."],
        ["php artisan migrate --seed", "Creates database structure and inserts demonstration data.", "Fresh local database preparation."],
        ["php artisan serve", "Starts the local Laravel HTTP server.", "Runs the application at the selected host and port."],
        ["npm run dev", "Starts the Vite development server with automatic asset refresh.", "Interface development."],
        ["npm run build", "Creates optimized static assets.", "Stable demonstration or deployment."],
        ["php artisan queue:work", "Processes queued broadcasts, mail, and jobs.", "Required for queued realtime events and automation."],
        ["php artisan reverb:start", "Starts the Laravel WebSocket server.", "Required for realtime delivery."],
        ["php artisan schedule:work", "Runs scheduled tasks continuously in development.", "Optional abandoned cart automation demonstration."],
        ["composer run dev", "Starts server, queue, Reverb, logs, and Vite through the project script.", "Convenient combined local development command."],
        ["php artisan optimize:clear", "Clears cached configuration, routes, views, and events.", "After environment changes or when stale configuration is suspected."],
        ["php artisan test --compact", "Runs the automated suite with compact output.", "Verification before demonstration."],
    ], "Table 3.2. Runtime commands")

    doc.add_heading("3.7. Environment configuration", level=2)
    add_body(doc, "The .env file contains values that differ between machines and must not be committed. APP_URL must match the address used by the browser. DB_CONNECTION, DB_HOST, DB_PORT, DB_DATABASE, DB_USERNAME, and DB_PASSWORD select the database. SESSION_DRIVER, CACHE_STORE, and QUEUE_CONNECTION use database storage in this project. REVERB settings configure the WebSocket server. VITE_REVERB settings are exposed to the browser build. VIETQR settings define receiving bank information. Long running processes must be restarted after relevant changes.")
    add_code(doc, "php artisan optimize:clear\nphp artisan serve --host=127.0.0.1 --port=8000\nphp artisan queue:work --sleep=3 --tries=3 --timeout=90\nphp artisan reverb:start --host=127.0.0.1 --port=8080\nnpm run dev")

    doc.add_page_break()
    doc.add_heading("CHAPTER 4. EVALUATION AND TESTING", level=1)
    doc.add_heading("4.1. Test objective and method", level=2)
    add_body(doc, "Testing focuses on business risks: authentication and authorization, price and stock integrity, component compatibility, order workflow, idempotent loyalty points, nonduplicate automation, private broadcasts, live search, recommendations, and VietQR data. Feature tests send requests through the Laravel testing kernel and use an isolated test database. Events, broadcasts, and messages are faked when the purpose is to verify dispatch behaviour without an external dependency.")
    add_body(doc, "The verification command is php artisan test --compact. At the report checkpoint, twenty one tests and one hundred twenty eight assertions passed. Migration status showed all eleven migrations in the Ran state. Execution time was approximately two to four seconds depending on the local run.")
    add_image(doc, PD / "test_process.png", "Figure 4.1. Automated test process")

    doc.add_heading("4.2. Functional scenarios", level=2)
    add_table(doc, ["Code", "Scenario", "Expected result", "Result"], [
        ["T01", "Register and sign in", "A valid customer session is created and protected pages become available.", "Pass"],
        ["T02", "Filter and search products", "Only matching active products are returned with pagination.", "Pass"],
        ["T03", "Add valid quantity to cart", "The item is created or updated without exceeding stock.", "Pass"],
        ["T04", "Reject excessive quantity", "Validation returns an error and stock remains unchanged.", "Pass"],
        ["T05", "Complete checkout", "Order and item snapshots are created, stock decreases, and the cart clears.", "Pass"],
        ["T06", "Reject incompatible build", "The service returns clear socket, memory, size, or power errors.", "Pass"],
        ["T07", "Create compatible build", "The service marks the build complete and compatible.", "Pass"],
        ["T08", "Change order state", "Only a valid next state is accepted and history is recorded.", "Pass"],
        ["T09", "Award loyalty points twice", "Only one point transaction is created for the order.", "Pass"],
        ["T10", "Process abandoned cart twice", "The same cart version is not sent twice.", "Pass"],
        ["T11", "Authorize private order channel", "The owner is accepted and another customer is rejected.", "Pass"],
        ["T12", "Build VietQR information", "Amount and order transfer content match the stored order.", "Pass"],
    ], "Table 4.1. Functional test scenarios")

    doc.add_heading("4.3. Completion assessment", level=2)
    add_table(doc, ["Criterion", "Assessment", "Evidence"], [
        ["Customer shopping flow", "Completed", "Catalog, search, cart, checkout, order history, and profile are operational."],
        ["PC Builder", "Completed for catalog based rules", "Server service validates socket, memory, form factor, length, cooler support, and power."],
        ["Administration", "Completed", "Dashboard, products, taxonomy, orders, customers, and automation logs are available."],
        ["Real time communication", "Completed locally", "Private channels, queue broadcasts, Reverb, Echo, and interface handlers are implemented."],
        ["VietQR", "Completed for manual confirmation", "Per order QR data and administrator payment status are available."],
        ["Testing", "Completed for core workflows", "Twenty one automated tests with one hundred twenty eight assertions pass."],
        ["Production readiness", "Not completed", "Payment reconciliation, stock restoration, supervision, monitoring, and backup need further work."],
    ], "Table 4.2. Completion assessment")

    doc.add_heading("4.4. Limitations and risks", level=2)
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

    doc.add_heading("4.5. Priority improvements", level=2)
    add_numbered(doc, [
        "Restore stock idempotently when an eligible order is cancelled, and record inventory movements.",
        "Define a secure endpoint strategy with appropriate cross site request protection or token authentication.",
        "Integrate a payment provider or signed reconciliation webhook and store payment transactions.",
        "Use a process supervisor for the queue and Reverb, and configure scheduled execution, backup, log rotation, and monitoring.",
        "Synchronize project documentation, brand text, demonstration accounts, and deployment instructions.",
        "Add full text search, recommendation cache, vouchers, shipping, invoices, reviews, and deeper analytics.",
    ])

    doc.add_page_break()
    doc.add_heading("CONCLUSION AND FUTURE DEVELOPMENT", level=1)
    doc.add_heading("1. Achieved results", level=2)
    add_body(doc, "The project successfully produced ELITE PC, an e commerce system for computer components with an end to end flow from discovery, search, and cart management to checkout, payment information, order tracking, and administration. Compared with a basic data management application, the system includes practical business behaviour: compatibility checking, transactional checkout, row locking, immutable order snapshots, real time updates through Reverb, idempotent loyalty awards, Customer 360, abandoned cart reminders, and per order VietQR data.")
    add_body(doc, "The source code is organized around service classes, migrations and seeders can recreate the database, and the interface provides clear hierarchy and interaction states. The automated suite passed all twenty one tests and one hundred twenty eight assertions. The system therefore meets the objectives of the foundation project and demonstrates requirement analysis, physical data modelling, web programming, concurrency control, event driven updates, and testing.")

    doc.add_heading("2. Unfinished work", level=2)
    add_body(doc, "The system is not ready for real commercial operation. Stock restoration after cancellation, automatic payment confirmation, real mail delivery, process supervision, backup, monitoring, load testing, and deeper security testing are not complete. These limitations do not prevent an academic demonstration, but they must be resolved before the application is offered to real customers.")

    doc.add_heading("3. Future development", level=2)
    add_bullets(doc, [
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
        "[11] ELITE PC project source in the local workspace, including routes, controllers, services, models, migrations, Blade views, JavaScript, and tests. Reviewed 10 August 2026.",
    ]
    for item in references:
        add_body(doc, item, indent=False)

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
    props.title = "ELITE PC Foundation Project Report"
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
