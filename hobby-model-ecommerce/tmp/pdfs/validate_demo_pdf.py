from pathlib import Path
import re
import pdfplumber
from pypdf import PdfReader

pdf_path = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\output\pdf\kich-ban-demo-he-thong-elite-pc.pdf")
reader = PdfReader(str(pdf_path))
assert len(reader.pages) == 11, f"Expected 11 pages, got {len(reader.pages)}"

texts = []
with pdfplumber.open(pdf_path) as pdf:
    for index, page in enumerate(pdf.pages, start=1):
        width, height = page.width, page.height
        assert abs(width - 595.276) < 1 and abs(height - 841.89) < 1, (index, width, height)
        text = page.extract_text() or ""
        assert len(text.strip()) > 80, f"Page {index} has too little text"
        texts.append(text)

all_text = "\n".join(texts)
for secret in [
    "88303997799",
    "Cb9s5lcoDyefhYd3v4QGdtD/dUThf0Nrn+FnY2A9IP4",
    "elite-collect-secret",
]:
    assert secret not in all_text, f"Sensitive value found: {secret}"

assert "KỊCH BẢN DEMO" in all_text
assert "Cách lấy dữ liệu" in all_text
assert "21 passed" in all_text
assert not re.search(r"turn\d+(search|fetch|view)\d+", all_text)

print({
    "pages": len(reader.pages),
    "characters": len(all_text),
    "sensitive_matches": 0,
    "a4_pages": 11,
})
