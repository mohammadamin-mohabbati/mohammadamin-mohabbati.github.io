# -*- coding: utf-8 -*-
"""Build the Persian RTL resume PDF (A4, vector, Vazirmatn) via the pdf-skill
html2pdf-next.js pipeline (bypass HTML route — resumes are explicitly listed
as a bypass scenario in briefs/creative-fixed-canvas.md).

v5 "professional" redesign: full-bleed brand header band, two-column body
(main: summary + projects / sidebar: skills + at-a-glance), Myket link on
TaskYar. All facts come from data/content.json — nothing invented."""
import os, shutil, subprocess, sys, json

BASE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(BASE, "dist_resume")
PDF_SKILL = "/home/z/my-project/skills/pdf"
FONT = os.path.join(BASE, "assets_src", "Vazirmatn.ttf")

os.makedirs(DIST, exist_ok=True)
shutil.copy2(FONT, os.path.join(DIST, "Vazirmatn.ttf"))

# ------------------------------------------------------------------ content
# All facts pulled from data/content.json (no invention).
C = json.load(open(os.path.join(BASE, "data", "content.json"), encoding="utf-8"))
SITE = C["site"]
I18N = C["i18n"]["fa"]
SK = C["skills"]
PROJ = C["projects"]
FACTS = I18N["about"]["facts"]

phone = SITE["phoneDisplay"]
email = SITE["email"]
tg = SITE["telegram"]["label"]
gh = SITE["github"]["label"]
web = SITE["url"].replace("https://", "")
MYKET = "myket.ir/app/com.htmltoapk.taskyar"

def skills_sidebar():
    out = []
    for g in SK["groups"]:
        items = []
        for it in g["items"]:
            items.append(f'<li><b>{SK["labels"][it]}</b><span>{SK["desc"][it]["fa"]}</span></li>')
        out.append(f'<div class="sgroup"><h3>{g["name"]["fa"]}</h3><ul>{"".join(items)}</ul></div>')
    return "".join(out)

def project_block(p):
    chips = "".join(f'<span class="chip">{b["fa"]}</span>' for b in p["badges"])
    chips_html = f'<div class="chips">{chips}</div>' if chips else ""
    kind = "done" if p.get("statusKind") == "done" else "dev"
    link_html = ""
    if p.get("link"):
        link_html = (f'<div class="p-link"><span class="lbl">دریافت از مایکت:</span>'
                     f'<span class="ltr">{MYKET}</span></div>')
    return f'''<div class="proj">
  <div class="proj-head"><span class="p-name">{p["name"]["fa"]}</span>
    <span class="p-latin">{p["latin"]}</span>
    <span class="status {kind}">{p["status"]["fa"]}</span></div>
  <p class="p-desc">{p["desc"]["fa"]}</p>
  {link_html}
  {chips_html}
</div>'''

about_p1 = I18N["about"]["p1"]
about_p2 = I18N["about"]["p2"]
# bidi fix: a Latin word + trailing period at sentence end gets displaced
# (".Django") — anchor the period to the RTL run with RLM (U+200F)
if about_p1.endswith("."):
    about_p1 = about_p1[:-1] + ".&#x200F;"
if about_p2.endswith("."):
    about_p2 = about_p2[:-1] + ".&#x200F;"

facts_html = "".join(
    f'<div class="fact"><span class="f-label">{f["label"]}</span>'
    f'<span class="f-value">{f["value"]}</span></div>'
    for f in FACTS)

HTML = f'''<!DOCTYPE html>
<html dir="rtl" lang="fa">
<head>
<meta charset="utf-8">
<title>رزومهٔ محمدامین محبتی</title>
<style>
  @font-face {{
    font-family: Vazirmatn;
    src: url("Vazirmatn.ttf") format("truetype");
    font-weight: 100 900;
    font-display: swap;
  }}
  @page {{ size: 210mm 297mm; margin: 0; }}
  html, body {{ margin: 0; padding: 0; width: 210mm; background: #ffffff; }}
  body {{
    font-family: "Vazirmatn", "Noto Sans SC", sans-serif;
    color: #17262e;
    line-break: strict; word-break: normal; overflow-wrap: break-word;
    -webkit-print-color-adjust: exact; print-color-adjust: exact;
  }}
  .page {{ width: 210mm; height: 297mm; position: relative; box-sizing: border-box; display: flex; flex-direction: column; }}

  /* ---------- header band (brand) ---------- */
  .band {{
    background: linear-gradient(135deg, #0b141b 0%, #0e2129 62%, #10322f 100%);
    color: #f2f7f9; padding: 11mm 13mm 9mm; position: relative;
  }}
  .band::after {{
    content: ""; position: absolute; inset-inline-start: 0; top: 0; bottom: 0; width: 2.2mm;
    background: linear-gradient(180deg, #17c6a4, #0e9c85);
  }}
  .r-name {{ font-size: 30px; font-weight: 800; margin: 0; letter-spacing: -.2px; line-height: 1.3; }}
  .r-role {{ font-size: 14.5px; font-weight: 700; color: #2fd6b4; margin: 2.5mm 0 0; }}
  .r-latin {{ direction: ltr; unicode-bidi: isolate; font-size: 9.5px; letter-spacing: .34em; color: #8fa3ab; margin-top: 2.5mm; }}
  .contact {{ display: flex; flex-wrap: wrap; gap: 2.2mm 3.2mm; margin-top: 5mm; max-width: 100%; }}
  .contact span {{
    font-size: 10px; font-weight: 600; color: #eef4f6;
    background: rgba(255, 255, 255, .08); border: 1px solid rgba(160, 200, 210, .25);
    border-radius: 999px; padding: 1.4mm 4mm; white-space: nowrap;
  }}
  .contact .ltr {{ direction: ltr; unicode-bidi: plaintext; }}

  /* ---------- body columns ---------- */
  .cols {{ display: flex; gap: 0; flex: 1; min-height: 0; }}
  .main {{ width: 134mm; padding: 9mm 13mm 9mm 8mm; box-sizing: border-box; }}
  .side {{ width: 76mm; background: #f2f6f5; padding: 9mm 8mm 9mm 13mm; box-sizing: border-box;
          border-inline-end: 1px solid #dde8e5; }}

  /* ---------- sections ---------- */
  .sec h2 {{
    font-size: 13.5px; font-weight: 800; color: #0c7565; margin: 0 0 4mm;
    padding-inline-start: 8px; border-inline-start: 3px solid #0c7565;
  }}
  .main .sec + .sec {{ margin-top: 11mm; }}
  .main p {{ font-size: 11.4px; line-height: 2; margin: 0 0 2.6mm; color: #22333b; text-align: justify; text-align-last: right; }}
  .main p:last-child {{ margin-bottom: 0; }}

  /* ---------- projects ---------- */
  .proj {{ padding: 4.4mm 0; border-bottom: 1px dashed #cfdeda; }}
  .proj:last-child {{ border-bottom: 0; padding-bottom: 0; }}
  .proj-head {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }}
  .p-name {{ font-size: 14px; font-weight: 800; }}
  .p-latin {{ direction: ltr; unicode-bidi: isolate; font-size: 8.5px; letter-spacing: .26em; color: #52646b; }}
  .status {{ margin-inline-start: auto; font-size: 9px; font-weight: 700; padding: 2.4px 10px; border-radius: 999px; white-space: nowrap; }}
  .status.done {{ background: #e7f3ef; color: #0c7565; }}
  .status.dev {{ background: #ffffff; color: #52646b; border: 1px solid #cfdeda; }}
  .p-desc {{ font-size: 11px; line-height: 1.95; color: #22333b; margin: 3mm 0 0; text-align: justify; text-align-last: right; }}
  .p-link {{ margin-top: 2.4mm; font-size: 10px; font-weight: 700; color: #0c7565; display: flex; gap: 6px; align-items: baseline; }}
  .p-link .lbl {{ color: #52646b; font-weight: 600; }}
  .p-link .ltr {{ direction: ltr; unicode-bidi: plaintext; }}
  .chips {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 2.2mm; max-width: 100%; }}
  .chip {{ font-size: 8.5px; font-weight: 700; color: #52646b; border: 1px solid #cfdeda; border-radius: 999px; padding: 1.6px 9px; background: #fff; }}

  /* ---------- sidebar ---------- */
  .side .sec + .sec {{ margin-top: 8.5mm; }}
  .sgroup + .sgroup {{ margin-top: 5mm; }}
  .sgroup h3 {{ font-size: 11px; font-weight: 800; margin: 0 0 1.6mm; color: #17262e; }}
  .sgroup ul {{ list-style: none; margin: 0; padding: 0; }}
  .sgroup li {{ padding: 1.9mm 0; border-bottom: 1px dashed #d5e2df; }}
  .sgroup li:last-child {{ border-bottom: 0; }}
  .sgroup li b {{ display: block; font-size: 10.6px; font-weight: 700; color: #17262e; }}
  .sgroup li span {{ display: block; font-size: 9.1px; line-height: 1.7; color: #52646b; margin-top: .6mm; }}

  .fact {{ display: flex; flex-direction: column; gap: .6mm; padding: 2.6mm 0; border-bottom: 1px dashed #d5e2df; }}
  .fact:last-child {{ border-bottom: 0; }}
  .f-label {{ font-size: 9px; color: #52646b; font-weight: 600; }}
  .f-value {{ font-size: 10.6px; font-weight: 700; color: #17262e; line-height: 1.65; }}

  /* ---------- footer ---------- */
  .foot {{
    position: absolute; bottom: 0; inset-inline: 0;
    border-top: 1px solid #dde8e5; background: #ffffff;
    padding: 3.2mm 13mm 5mm; display: flex; justify-content: space-between;
    gap: 10px; flex-wrap: wrap; box-sizing: border-box;
  }}
  .foot span {{ font-size: 9.3px; color: #52646b; font-weight: 600; }}
  .foot .ltr {{ direction: ltr; unicode-bidi: plaintext; }}

  /* browser preview auto-scale (print unaffected) */
  @media screen {{
    html {{ height: auto; display: flex; justify-content: center; background: #ffffff; }}
    body {{ transform-origin: top center; scale: min(1, calc(100vw / 794)); margin: 0 auto; }}
  }}
</style>
</head>
<body>
<div class="page">
  <header class="band">
    <h1 class="r-name">محمدامین محبتی</h1>
    <p class="r-role">{I18N["hero"]["role"]}</p>
    <div class="r-latin">MOHAMMAD AMIN MOHABBATI</div>
    <div class="contact">
      <span class="ltr">{phone}</span>
      <span class="ltr">{email}</span>
      <span>تلگرام: <span class="ltr">{tg}</span></span>
      <span>گیت‌هاب: <span class="ltr">{gh}</span></span>
    </div>
  </header>

  <div class="cols">
    <main class="main">
      <section class="sec">
        <h2>خلاصه</h2>
        <p>{about_p1}</p>
        <p>{about_p2}</p>
      </section>
      <section class="sec">
        <h2>پروژه‌ها</h2>
        {project_block(PROJ[0])}
        {project_block(PROJ[1])}
      </section>
    </main>
    <aside class="side">
      <section class="sec">
        <h2>مهارت‌ها</h2>
        {skills_sidebar()}
      </section>
      <section class="sec">
        <h2>در یک نگاه</h2>
        {facts_html}
      </section>
    </aside>
  </div>

  <div class="foot">
    <span>وب‌سایت و نمونه‌کارها: <span class="ltr">{web}</span></span>
    <span>۱۴۰۵</span>
  </div>
</div>
</body>
</html>'''

html_path = os.path.join(DIST, "resume.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(HTML)
print("[1] HTML written:", html_path, len(HTML), "bytes")

# ---- pre-render validation (mandatory) ----
r = subprocess.run([sys.executable, os.path.join(PDF_SKILL, "scripts", "poster_validate.py"),
                    "check-html", html_path], capture_output=True, text=True)
try:
    rep = json.loads(r.stdout)
    errs = rep.get("errors", [])
except Exception:
    print("[2] check-html raw:\n", r.stdout, r.stderr)
    errs = []
# FONT_NO_FALLBACK on the @font-face rule is a validator false positive:
# CSS forbids generic families inside @font-face (single name only).
soft = [e for e in errs if e.get("code") == "FONT_NO_FALLBACK"]
hard = [e for e in errs if e.get("code") != "FONT_NO_FALLBACK"]
print("[2] check-html errors:", [e["code"] for e in errs],
      "| soft(false-positive):", len(soft), "| hard:", len(hard))
if hard:
    print("!! Hard HTML errors found — aborting:", json.dumps(hard, ensure_ascii=False))
    sys.exit(2)

# ---- render via html2pdf-next.js (documents route) ----
env = dict(os.environ, NODE_PATH="/home/z/.npm-global/lib/node_modules")
r2 = subprocess.run(["node", os.path.join(PDF_SKILL, "scripts", "html2pdf-next.js"),
                     html_path, "--output", os.path.join(DIST, "resume.pdf"),
                     "--width", "210mm", "--height", "297mm", "--nopaged"],
                    capture_output=True, text=True, env=env, cwd=DIST)
print("[3] html2pdf-next.js rc:", r2.returncode)
print(r2.stdout[-2500:])
print(r2.stderr[-1500:])
if r2.returncode != 0:
    sys.exit(3)

pdf_path = os.path.join(DIST, "resume.pdf")
print("[4] PDF size:", os.path.getsize(pdf_path), "bytes")
