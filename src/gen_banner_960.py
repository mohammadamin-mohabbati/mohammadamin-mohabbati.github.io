# -*- coding: utf-8 -*-
"""Generate 960w banner variant for mobile DPRs (between 640w and 1280w)."""
import os
from PIL import Image

SRC = "/home/z/my-project/scripts/resume_v3/assets_src"
im = Image.open(os.path.join(SRC, "taskyar-banner.webp"))
out = os.path.join(SRC, "taskyar-banner-960.webp")
im.resize((960, 540), Image.LANCZOS).save(out, "WEBP", quality=72, method=6)
print("banner-960:", os.path.getsize(out) // 1024, "KB")
