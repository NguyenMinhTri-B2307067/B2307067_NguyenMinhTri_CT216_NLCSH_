from pathlib import Path
from lxml import etree

path = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\output\powerdesigner\elite_pc_data_model.pdm")

expected = {
    "users": ["id", "name", "email", "phone", "password", "role", "loyalty_points", "preferred_language", "created_at"],
    "categories": ["id", "name", "slug", "name_en", "status"],
    "brands": ["id", "name", "slug", "status"],
    "scales": ["id", "name", "slug"],
    "materials": ["id", "name", "slug"],
    "products": ["id", "category_id", "brand_id", "scale_id", "material_id", "sku", "name", "name_en", "price", "sale_price", "stock_quantity", "catalog_status", "component_type", "socket", "memory_type", "form_factor", "wattage", "recommended_psu_wattage", "tdp_wattage", "length_mm", "max_gpu_length_mm", "warranty_months", "technical_specs"],
    "product_images": ["id", "product_id", "image_url", "is_primary", "sort_order"],
    "tags": ["id", "name", "slug"],
    "product_tag": ["product_id", "tag_id"],
    "carts": ["id", "user_id", "updated_at"],
    "cart_items": ["id", "cart_id", "product_id", "quantity", "updated_at"],
    "orders": ["id", "user_id", "order_code", "subtotal", "shipping_fee", "discount", "total", "payment_method", "payment_status", "status", "shipping_name", "shipping_phone", "shipping_email", "shipping_address", "created_at"],
    "order_items": ["id", "order_id", "product_id", "product_name_vi", "product_name_en", "sku", "unit_price", "quantity", "line_total"],
    "order_status_history": ["id", "order_id", "changed_by", "old_status", "new_status", "created_at"],
    "point_transactions": ["id", "user_id", "order_id", "type", "points", "description"],
    "marketing_automation_logs": ["id", "user_id", "cart_id", "automation_type", "recipient_email", "language", "status", "cart_updated_at", "sent_at", "error_message"],
    "product_views": ["id", "product_id", "user_id", "session_id", "ip_hash", "created_at"],
}

parser = etree.XMLParser(remove_blank_text=False)
tree = etree.parse(str(path), parser)
root = tree.getroot()
ns = {"a": "attribute", "c": "collection", "o": "object"}

tables = root.xpath(".//c:Tables/o:Table", namespaces=ns)
seen = set()
for table in tables:
    code_nodes = table.xpath("./a:Code", namespaces=ns)
    if not code_nodes:
        continue
    table_code = code_nodes[0].text
    if table_code not in expected:
        continue
    columns = table.xpath("./c:Columns/o:Column", namespaces=ns)
    names = expected[table_code]
    if len(columns) != len(names):
        raise RuntimeError(f"{table_code}: expected {len(names)} columns, found {len(columns)}")
    for column, field_name in zip(columns, names):
        name_node = column.xpath("./a:Name", namespaces=ns)[0]
        code_node = column.xpath("./a:Code", namespaces=ns)[0]
        name_node.text = field_name
        code_node.text = field_name
    seen.add(table_code)

missing = sorted(set(expected) - seen)
if missing:
    raise RuntimeError(f"Missing tables: {missing}")

tree.write(str(path), encoding="UTF-8", xml_declaration=True, pretty_print=False)
print(path)
