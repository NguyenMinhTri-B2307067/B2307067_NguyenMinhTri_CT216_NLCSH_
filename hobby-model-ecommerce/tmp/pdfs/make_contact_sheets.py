from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

folder = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\pdfs\rendered-7min")
pages = sorted(folder.glob("page-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 20)

for sheet_idx, start in enumerate(range(0, len(pages), 6), start=1):
    subset = pages[start:start + 6]
    sheet = Image.new("RGB", (1260, 1200), "#DDE5EE")
    for j, page in enumerate(subset):
        im = Image.open(page).convert("RGB")
        im.thumbnail((390, 552))
        card = Image.new("RGB", (420, 600), "white")
        card.paste(im, ((420 - im.width) // 2, 35))
        ImageDraw.Draw(card).text((210, 10), f"Trang {start + j + 1}", font=font, fill="#0F172A", anchor="ma")
        sheet.paste(card, ((j % 3) * 420, (j // 3) * 600))
    sheet.save(folder / f"contact-{sheet_idx}.png")
