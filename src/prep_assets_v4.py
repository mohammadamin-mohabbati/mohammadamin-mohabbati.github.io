# -*- coding: utf-8 -*-
"""Prepare optimized web assets for the portfolio v4 site (new portraits)."""
import os
from PIL import Image, ImageDraw, ImageOps

UP = "/home/z/my-project/upload"
OUT = "/home/z/my-project/scripts/resume_v3/assets_src"
os.makedirs(OUT, exist_ok=True)

def save_webp(im, name, quality=82):
    p = os.path.join(OUT, name)
    im.save(p, "WEBP", quality=quality, method=6)
    print(name, im.size, os.path.getsize(p) // 1024, "KB")

# 1) header avatar — circular mask on the new bust cutout (پیوست 2)
av = Image.open(os.path.join(UP, "Formal Black Suit Portrait Cutout (1).png")).convert("RGBA")
bbox = av.getbbox()
av = av.crop(bbox)
w, h = av.size
side = min(w, h)
# center-crop square around the head area (slightly top-weighted)
sq = av.crop(((w - side) // 2, 0, (w - side) // 2 + side, side)) if h >= w else av
s = 512
sq = sq.resize((s, s), Image.LANCZOS)
mask = Image.new("L", (s, s), 0)
ImageDraw.Draw(mask).ellipse([0, 0, s, s], fill=255)
sq.putalpha(mask)
save_webp(sq, "avatar.webp", 86)

# 2) hero full-body — new cutout (پیوست 3)
fb = Image.open(os.path.join(UP, "Formal Full-Body Portrait Cutout.png")).convert("RGBA")
bbox = fb.getbbox()
fb = fb.crop(bbox)
print("fullbody trimmed:", fb.size)
w, h = fb.size
target_h = 1150
fb2 = fb.resize((int(w * target_h / h), target_h), Image.LANCZOS)
save_webp(fb2, "hero-fullbody.webp", 82)
