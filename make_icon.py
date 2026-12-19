#!/usr/bin/env python3
"""AI活用ナビ アイコン生成: 生成り地 + 墨色タイル(金の影) + AI + 三色バー"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)

INK = (25, 24, 23)
PAPER = (244, 239, 230)
CREAM = (247, 241, 227)
GOLD = (201, 162, 39)
VERMILION = (200, 80, 46)
GREEN = (13, 92, 77)

S = 1024
img = Image.new("RGB", (S, S), PAPER)
d = ImageDraw.Draw(img)
# subtle dot pattern (site background motif)
for y in range(40, S, 56):
    for x in range(40, S, 56):
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(221, 211, 192))

# tile layer, rotated -4deg like header logo
tile = Image.new("RGBA", (S, S), (0, 0, 0, 0))
td = ImageDraw.Draw(tile)
box = [150, 150, 874, 874]
# gold offset shadow
td.rounded_rectangle([box[0] + 34, box[1] + 34, box[2] + 34, box[3] + 34],
                     radius=150, fill=GOLD + (255,))
# ink tile
td.rounded_rectangle(box, radius=150, fill=INK + (255,))
# thin cream inner rule
td.rounded_rectangle([box[0] + 26, box[1] + 26, box[2] - 26, box[3] - 26],
                     radius=128, outline=(247, 241, 227, 70), width=3)

font_path = os.path.expanduser("~/.local/share/fonts/MPLUSRounded1c-800.ttf")
font = ImageFont.truetype(font_path, 400)
text = "AI"
bbox = td.textbbox((0, 0), text, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
cx, cy = S // 2, 470
td.text((cx - tw / 2 - bbox[0], cy - th / 2 - bbox[1]), text, font=font, fill=CREAM)

# tricolor bar (h1 underline motif): vermilion / gold / green
bar_y, bar_h, bar_w = 712, 34, 380
x0 = cx - bar_w // 2
segments = [(VERMILION, 0.38), (GOLD, 0.30), (GREEN, 0.32)]
x = x0
for color, frac in segments:
    w = int(bar_w * frac)
    td.rounded_rectangle([x, bar_y, x + w, bar_y + bar_h], radius=bar_h // 2, fill=color)
    x += w - bar_h // 2  # slight overlap to keep pill continuous

# vermilion diamond (h2 motif), top-right inside tile
dx, dy, r = 756, 268, 26
td.polygon([(dx, dy - r), (dx + r, dy), (dx, dy + r), (dx - r, dy)], fill=VERMILION)

tile = tile.rotate(4, resample=Image.BICUBIC, center=(S // 2, S // 2))
img.paste(tile, (0, 0), tile)

img.save(os.path.join(ASSETS, "icon-1024.png"))
for name, size in [("icon-512.png", 512), ("apple-touch-icon.png", 180),
                   ("favicon-32x32.png", 32), ("favicon-16x16.png", 16)]:
    img.resize((size, size), Image.LANCZOS).save(os.path.join(ASSETS, name))
img.save(os.path.join(ASSETS, "favicon.ico"),
         sizes=[(16, 16), (32, 32), (48, 48)])
print("icons written to", ASSETS)
