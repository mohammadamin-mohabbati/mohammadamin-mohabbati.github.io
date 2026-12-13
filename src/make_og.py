# -*- coding: utf-8 -*-
"""Compose the Open Graph image (1200x630) for the portfolio."""
import os
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import arabic_reshaper
from bidi.algorithm import get_display

SRC = "/home/z/my-project/scripts/resume_v3/assets_src"
OUT = os.path.join(SRC, "og-image.jpg")

# convert Vazirmatn variable woff2 -> ttf for PIL
woff = "/home/z/my-project/scripts/assets/Vazirmatn-var.woff2"
ttf_path = "/home/z/my-project/scripts/resume_v3/assets_src/Vazirmatn.ttf"
if not os.path.exists(ttf_path):
    f = TTFont(woff)
    f.flavor = None
    f.save(ttf_path)
print("vazirmatn ttf ready")

CARL_B = "/usr/share/fonts/truetype/english/Carlito-Bold.ttf"
CARL_R = "/usr/share/fonts/truetype/english/Carlito-Regular.ttf"

W, H = 1200, 630
img = Image.new("RGB", (W, H), (10, 13, 24))
dr = ImageDraw.Draw(img)

# vertical gradient
top = (11, 15, 28)
bot = (16, 22, 42)
for y in range(H):
    t = y / H
    r = int(top[0] + (bot[0] - top[0]) * t)
    g = int(top[1] + (bot[1] - top[1]) * t)
    b = int(top[2] + (bot[2] - top[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# glow layer
glow = Image.new("RGB", (W, H), (0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-260, -200, 480, 340], fill=(38, 46, 110))
gd.ellipse([700, 380, 1340, 800], fill=(48, 30, 96))
glow = glow.filter(ImageFilter.GaussianBlur(120))
img = Image.blend(img, Image.blend(img, glow, 0.55), 0.9)
dr = ImageDraw.Draw(img)

# subtle grid (very low alpha overlay)
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd2 = ImageDraw.Draw(grid)
for x in range(0, W, 90):
    gd2.line([(x, 0), (x, H)], fill=(160, 170, 220, 14), width=1)
for y in range(0, H, 90):
    gd2.line([(0, y), (W, y)], fill=(160, 170, 220, 14), width=1)
img = Image.alpha_composite(img.convert("RGBA"), grid).convert("RGB")
dr = ImageDraw.Draw(img)

# headshot circle (right side)
av = Image.open(os.path.join(SRC, "avatar.webp")).convert("RGB")
D = 300
av = av.resize((D, D), Image.LANCZOS)
cx, cy = 960, 285
ring_w = 6
# ring glow
ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(ring)
rd.ellipse([cx - D//2 - 14, cy - D//2 - 14, cx + D//2 + 14, cy + D//2 + 14], outline=(109, 124, 255, 160), width=10)
ring = ring.filter(ImageFilter.GaussianBlur(14))
img.paste(Image.alpha_composite(img.convert("RGBA"), ring).convert("RGB"), (0, 0))
mask = Image.new("L", (D, D), 0)
ImageDraw.Draw(mask).ellipse([0, 0, D, D], fill=255)
img.paste(av, (cx - D//2, cy - D//2), mask)
dr = ImageDraw.Draw(img)
dr.ellipse([cx - D//2 - 5, cy - D//2 - 5, cx + D//2 + 5, cy + D//2 + 5], outline=(139, 152, 255), width=4)

# text (left side)
f_name = ImageFont.truetype(CARL_B, 58)
f_role = ImageFont.truetype(CARL_B, 34)
f_sub = ImageFont.truetype(CARL_R, 26)
f_fa = ImageFont.truetype(ttf_path, 30)
f_meta = ImageFont.truetype(CARL_R, 22)

x = 80
dr.text((x, 158), "Mohammad Amin", font=f_name, fill=(245, 247, 255))
dr.text((x, 226), "Mohabbati", font=f_name, fill=(245, 247, 255))
dr.text((x, 322), "Software Developer", font=f_role, fill=(139, 152, 255))
fa = get_display(arabic_reshaper.reshape("توسعه‌دهنده نرم‌افزار و هوش مصنوعی"))
dr.text((x, 376), fa, font=f_fa, fill=(196, 202, 224), direction="rtl")
dr.text((x, 468), "Python · TypeScript · React · Django · Next.js", font=f_sub, fill=(150, 158, 185))
dr.text((x, 536), "mohammadamin-mohabbati.github.io", font=f_meta, fill=(120, 128, 155))

img.save(OUT, "JPEG", quality=88, optimize=True)
print("og-image:", os.path.getsize(OUT) // 1024, "KB")
