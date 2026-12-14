# -*- coding: utf-8 -*-
"""Prepare optimized web assets for the portfolio v3 site."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageOps

UP = "/home/z/my-project/upload"
OUT = "/home/z/my-project/scripts/resume_v3/assets_src"
os.makedirs(OUT, exist_ok=True)

def save_webp(im, name, quality=82):
    p = os.path.join(OUT, name)
    im.save(p, "WEBP", quality=quality, method=6)
    print(name, im.size, os.path.getsize(p) // 1024, "KB")

# 1) avatar (square headshot)
av = Image.open(os.path.join(UP, "IMG_20261213_225652_123.jpg")).convert("RGB")
av512 = av.resize((512, 512), Image.LANCZOS)
save_webp(av512, "avatar.webp", 85)

# 2) hero full-body transparent PNG -> trimmed webp with alpha
fb = Image.open(os.path.join(UP, "file_000000004f248210a13b846aee94c9bf.png")).convert("RGBA")
bbox = fb.getbbox()
fb = fb.crop(bbox)
print("fullbody trimmed:", fb.size)
w, h = fb.size
target_h = 1100
fb2 = fb.resize((int(w * target_h / h), target_h), Image.LANCZOS)
save_webp(fb2, "hero-fullbody.webp", 82)

# 3) taskyar logo -> rounded corners with alpha
lg = Image.open(os.path.join(UP, "1.png")).convert("RGBA")
s = 512
lg = lg.resize((s, s), Image.LANCZOS)
mask = Image.new("L", (s, s), 0)
d = ImageDraw.Draw(mask)
d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.235), fill=255)
lg.putalpha(mask)
save_webp(lg, "taskyar-logo.webp", 85)

# 4) taskyar banner
bn = Image.open(os.path.join(UP, "file_000000001b5c81f48aa852f7860f7662.png")).convert("RGB")
bw = 1280
bn2 = bn.resize((bw, int(bn.height * bw / bn.width)), Image.LANCZOS)
save_webp(bn2, "taskyar-banner.webp", 82)

# small banner for srcset (mobile)
bw2 = 640
bn3 = bn.resize((bw2, int(bn.height * bw2 / bn.width)), Image.LANCZOS)
save_webp(bn3, "taskyar-banner-640.webp", 78)

print("done")
