from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\rendered-final")
pages = sorted(root.glob("page-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
out = root / "contacts"
out.mkdir(exist_ok=True)
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 18)
cols, rows = 4, 3
thumb_w, thumb_h = 390, 550
gap, label_h = 18, 28
canvas_w = cols * thumb_w + (cols + 1) * gap
canvas_h = rows * (thumb_h + label_h) + (rows + 1) * gap

for start in range(0, len(pages), cols * rows):
    canvas = Image.new("RGB", (canvas_w, canvas_h), "#d7d7d7")
    draw = ImageDraw.Draw(canvas)
    for offset, page in enumerate(pages[start:start + cols * rows]):
        image = Image.open(page).convert("RGB")
        image.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        col, row = offset % cols, offset // cols
        x = gap + col * (thumb_w + gap) + (thumb_w - image.width) // 2
        y = gap + row * (thumb_h + label_h + gap)
        canvas.paste(image, (x, y))
        draw.text((x, y + thumb_h + 4), f"Page {start + offset + 1}", fill="black", font=font)
    canvas.save(out / f"contact-{start // (cols * rows) + 1}.png")

print(len(pages), len(list(out.glob("contact-*.png"))))
