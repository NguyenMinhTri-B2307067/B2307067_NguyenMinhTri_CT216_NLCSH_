from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

folder = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\report-doc\rendered")
pages = sorted(folder.glob("page-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 22)

for sheet_idx, start in enumerate(range(0, len(pages), 6), start=1):
    subset = pages[start:start + 6]
    thumbs = []
    for i, page in enumerate(subset, start=start + 1):
        im = Image.open(page).convert("RGB")
        im.thumbnail((420, 594))
        card = Image.new("RGB", (440, 640), "white")
        x = (440 - im.width) // 2
        card.paste(im, (x, 35))
        ImageDraw.Draw(card).text((220, 12), f"Trang {i}", font=font, fill="#15354A", anchor="ma")
        thumbs.append(card)
    sheet = Image.new("RGB", (1320, 1280), "#DDE4E8")
    for j, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((j % 3) * 440, (j // 3) * 640))
    sheet.save(folder / f"contact-{sheet_idx}.png")
