# -*- coding: utf-8 -*-
"""WCAG 2.1 contrast ratios for the flagged Lighthouse elements (v4.4 fixes)."""
def lin(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def lum(hexstr):
    h = hexstr.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

def ratio(fg, bg):
    l1, l2 = sorted((lum(fg), lum(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)

def comp(fg_rgba, bg):  # composite rgba over bg
    (fr, fgc, fb, a) = fg_rgba
    h = bg.lstrip("#"); br, bgc, bb = (int(h[i:i+2], 16) for i in (0, 2, 4))
    out = tuple(round(a * f + (1 - a) * b0) for f, b0 in zip((fr, fgc, fb), (br, bgc, bb)))
    return "#%02x%02x%02x" % out

hdr_d = comp((150, 195, 205, .07), "#0a1016")   # dark scrolled header glass over page bg
hdr_l = comp((255, 255, 255, .66), "#f6f3ee")   # light scrolled header glass over page bg

tests = [
    # (label, fg, bg, needed)
    ("DARK kicker/nav-active (accent #2fd6b4) vs page bg", "#2fd6b4", "#0a1016", 4.5),
    ("DARK accent vs scrolled header bg", "#2fd6b4", hdr_d, 4.5),
    ("DARK muted #94a3b0 (nav idle/hero role) vs page bg", "#94a3b0", "#0a1016", 4.5),
    ("DARK muted vs scrolled header bg", "#94a3b0", hdr_d, 4.5),
    ("LIGHT kicker/nav-active (accent #0e8a76) vs page bg", "#0e8a76", "#f6f3ee", 4.5),
    ("LIGHT accent vs scrolled header bg", "#0e8a76", hdr_l, 4.5),
    ("LIGHT muted #5b6873 vs page bg", "#5b6873", "#f6f3ee", 4.5),
    ("LIGHT muted vs scrolled header bg", "#5b6873", hdr_l, 4.5),
]
for label, fg, bg, need in tests:
    r = ratio(fg, bg)
    print(f"{'PASS' if r >= need else 'FAIL':4} {r:5.2f}:1  (need {need})  {label}   [bg {bg}]")

print("\n--- candidate fixes ---")
cands = [
    ("DARK muted brighter #a7b4c1", "#a7b4c1", hdr_d),
    ("DARK muted brighter #aeb9c4", "#aeb9c4", hdr_d),
    ("LIGHT muted darker #525f6a", "#525f6a", hdr_l),
    ("LIGHT muted darker #4d5963", "#4d5963", hdr_l),
    ("LIGHT accent darker #0c7565", "#0c7565", hdr_l),
    ("LIGHT accent darker #0a6a5c", "#0a6a5c", hdr_l),
    ("DARK kicker alt (accent stays, on bg)", "#2fd6b4", "#0d151d"),
]
for label, fg, bg in cands:
    print(f"{ratio(fg, bg):5.2f}:1  {label}  [bg {bg}]")
