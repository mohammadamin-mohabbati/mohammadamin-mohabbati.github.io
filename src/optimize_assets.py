# -*- coding: utf-8 -*-
"""Optimize heavy assets: subset Vazirmatn (111KB -> small) + downscale TaskYar logo (34KB -> small)."""
import os
import subprocess
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter, Options
from PIL import Image

SRC = "/home/z/my-project/scripts/resume_v3/assets_src"
FONT = os.path.join(SRC, "Vazirmatn-var.woff2")
LOGO = os.path.join(SRC, "taskyar-logo.webp")

# ---- 1) subset variable font (keep Arabic + Latin + punctuation + ZWNJ/RLM) ----
sub_path = FONT + ".sub"
opts = Options()
opts.flavor = "woff2"
opts.layout_features = ["*"]          # keep all shaping features (init/medi/fina/liga...)
opts.name_IDs = [1, 2]
opts.drop_tables += ["DSIG"]
font = TTFont(FONT)
cmap = font.getBestCmap()
requested = [
    (0x0020, 0x00FF),   # latin + punctuation + middle dot
    (0x0600, 0x06FF),   # Arabic + Persian letters/digits
    (0x0750, 0x077F),   # Arabic supplement
    (0x08A0, 0x08FF),   # Arabic extended-A
    (0x200C, 0x200F),   # ZWNJ / ZWJ / RLM / LRM
    (0x2010, 0x203B),   # dashes, quotes, ellipsis, bullets
    (0x2044, 0x2044),   # fraction slash
    (0xFD3E, 0xFD3F),   # ornate parens
    (0xFDF2, 0xFDFC),   # few ligatures (SAW, rial)
]
have = [cp for lo, hi in requested for cp in range(lo, hi + 1) if cp in cmap]
print(f"requested {sum(hi-lo+1 for lo,hi in requested)}, present in font: {len(have)}")
ss = Subsetter(opts)
ss.populate(unicodes=have)
ss.subset(font)
font.save(sub_path)
old, new = os.path.getsize(FONT), os.path.getsize(sub_path)
if new < old * 0.75:
    os.replace(sub_path, FONT)
    print(f"font subset: {old//1024}KB -> {new//1024}KB OK")
else:
    os.remove(sub_path)
    print(f"font subset not worth it: {old//1024} -> {new//1024}")

# ---- 2) downscale taskyar logo (displayed at 44px; 96px covers retina + hover) ----
im = Image.open(LOGO)
print("logo original:", im.size)
side = min(im.size)
box = ((im.size[0] - side) // 2, (im.size[1] - side) // 2,
       (im.size[0] + side) // 2, (im.size[1] + side) // 2)
sq = im.crop(box)
logo96 = os.path.join(SRC, "taskyar-logo-96.webp")
sq.resize((96, 96), Image.LANCZOS).save(logo96, "WEBP", quality=85, method=6)
old = os.path.getsize(LOGO)
new = os.path.getsize(logo96)
if new < old * 0.6:
    os.replace(logo96, LOGO)
    print(f"logo: {old//1024}KB -> {new//1024}KB at 96x96 OK")
else:
    os.remove(logo96)
    print(f"logo not worth it: {old//1024} -> {new//1024}")
