import sys
from pathlib import Path
from PIL import Image, ImageDraw

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(r"G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\template-usecase-final-render")
pages = sorted(folder.glob("page-*.png"))
thumb_w, thumb_h = 248, 350
cols, rows = 4, 3
for start in range(0, len(pages), cols * rows):
    selected = pages[start:start + cols * rows]
    sheet = Image.new("RGB", (cols * thumb_w, rows * (thumb_h + 26)), "#d8d8d8")
    draw = ImageDraw.Draw(sheet)
    for index, path in enumerate(selected):
        image = Image.open(path).convert("RGB")
        image.thumbnail((thumb_w - 8, thumb_h - 8))
        x = (index % cols) * thumb_w + (thumb_w - image.width) // 2
        y = (index // cols) * (thumb_h + 26) + 4
        sheet.paste(image, (x, y))
        draw.text((index % cols * thumb_w + 8, y + thumb_h), path.stem, fill="black")
    sheet.save(folder / f"contact-{start // (cols * rows) + 1:02d}.png")
