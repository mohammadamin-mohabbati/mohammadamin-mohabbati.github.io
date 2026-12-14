# -*- coding: utf-8 -*-
"""Recompress TaskYar banner webp files (Lighthouse 'Improve image delivery')."""
from PIL import Image
import os

BASE = "/home/z/my-project/scripts/resume_v3/assets_src"
for name, q in [("taskyar-banner.webp", 72), ("taskyar-banner-640.webp", 72)]:
    src = os.path.join(BASE, name)
    im = Image.open(src)
    out = os.path.join(BASE, name + ".new")
    im.save(out, "WEBP", quality=q, method=6)
    old, new = os.path.getsize(src), os.path.getsize(out)
    if new < old * 0.92:  # only keep if meaningfully smaller
        os.replace(out, src)
        print(f"{name}: {old//1024}KB -> {new//1024}KB  (q{q}) OK")
    else:
        os.remove(out)
        print(f"{name}: {old//1024}KB -> {new//1024}KB not worth it, kept original")
