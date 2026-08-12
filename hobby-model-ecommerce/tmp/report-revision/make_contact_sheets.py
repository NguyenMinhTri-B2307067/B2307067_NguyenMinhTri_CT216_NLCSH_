from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent / 'rendered'
pages = sorted(root.glob('page-*.png'), key=lambda p: int(p.stem.split('-')[-1]))
out_dir = root / 'contacts'
out_dir.mkdir(exist_ok=True)
font = ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf', 22)

cols, rows = 3, 2
thumb_w, thumb_h = 760, 1075
gap, label_h = 28, 38
canvas_w = cols * thumb_w + (cols + 1) * gap
canvas_h = rows * (thumb_h + label_h) + (rows + 1) * gap

for group_index in range(0, len(pages), cols * rows):
    canvas = Image.new('RGB', (canvas_w, canvas_h), '#D9D9D9')
    draw = ImageDraw.Draw(canvas)
    for offset, page in enumerate(pages[group_index:group_index + cols * rows]):
        image = Image.open(page).convert('RGB')
        image.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        col, row = offset % cols, offset // cols
        x = gap + col * thumb_w + col * gap + (thumb_w - image.width) // 2
        y = gap + row * (thumb_h + label_h) + row * gap
        canvas.paste(image, (x, y))
        label = f'Trang {group_index + offset + 1}'
        draw.text((x, y + thumb_h + 7), label, fill='black', font=font)
    canvas.save(out_dir / f'contact-{group_index // (cols * rows) + 1}.png', optimize=True)
print(len(pages), len(list(out_dir.glob('contact-*.png'))))
