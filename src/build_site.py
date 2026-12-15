# -*- coding: utf-8 -*-
"""Build the portfolio v3 static site (fa + en) with baked content and full SEO/GEO.

Usage: python3 build_site.py [output_dir]
"""
import json
import os
import re
import shutil
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "dist")

# ---------------- load inputs ----------------
with open(os.path.join(BASE, "data", "content.json"), encoding="utf-8") as f:
    C = json.load(f)

SITE = C["site"]
URL = SITE["url"].rstrip("/")

def load_icon(name):
    p = os.path.join(BASE, "icons", name + ".svg")
    with open(p, encoding="utf-8") as f:
        s = f.read()
    d = re.search(r' d="([^"]+)"', s).group(1)
    return d

BRAND = {n: load_icon(n) for n in [
    "python", "html5", "css3", "javascript", "typescript",
    "react", "nextdotjs", "django", "github", "telegram", "linkedin"]}

def fill_icon(name):
    return ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<path fill="currentColor" d="{BRAND[name]}"/></svg>')

def stroke_icon(paths, sw=2):
    body = "".join(f'<{p}/>' for p in paths)
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{body}</svg>')

CUSTOM = {
    "phone": stroke_icon(['path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"']),
    "mail": stroke_icon(['rect x="2" y="4" width="20" height="16" rx="2"', 'path d="m22 6-10 7L2 6"']),
    "arrow": stroke_icon(['line x1="5" y1="12" x2="19" y2="12"', 'polyline points="12 5 19 12 12 19"']),
    "chevron": stroke_icon(['polyline points="6 9 12 15 18 9"']),
    "sun": stroke_icon(['circle cx="12" cy="12" r="4"', 'path d="M12 2v2"', 'path d="M12 20v2"', 'path d="m4.93 4.93 1.41 1.41"', 'path d="m17.66 17.66 1.41 1.41"', 'path d="M2 12h2"', 'path d="M20 12h2"', 'path d="m6.34 17.66-1.41 1.41"', 'path d="m19.07 4.93-1.41 1.41"']),
    "moon": stroke_icon(['path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"']),
    "menu": stroke_icon(['line x1="4" y1="6" x2="20" y2="6"', 'line x1="4" y1="12" x2="20" y2="12"', 'line x1="4" y1="18" x2="20" y2="18"']),
    "x": stroke_icon(['line x1="5" y1="5" x2="19" y2="19"', 'line x1="19" y1="5" x2="5" y2="19"']),
    "cap": stroke_icon(['path d="M22 10 12 5 2 10l10 5 10-5z"', 'path d="M6 12.5V17c0 1.66 2.69 3 6 3s6-1.34 6-3v-4.5"', 'path d="M22 10v6"']),
    "info": stroke_icon(['circle cx="12" cy="12" r="9"', 'line x1="12" y1="16" x2="12" y2="11"', 'line x1="12" y1="8" x2="12.01" y2="8"']),
    "spark": stroke_icon(['path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"', 'path d="M19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9z"']),
    "download": stroke_icon(['path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"', 'polyline points="7 10 12 15 17 10"', 'line x1="12" y1="15" x2="12" y2="3"']),
}

# ---------------- asset helpers ----------------
def copy_assets(rel_out):
    src = os.path.join(BASE, "assets_src")
    dst = os.path.join(rel_out, "assets")
    os.makedirs(os.path.join(dst, "fonts"), exist_ok=True)
    for f in ["avatar.webp", "taskyar-logo.webp",
              "taskyar-banner.webp", "taskyar-banner-640.webp", "taskyar-banner-960.webp", "og-image.jpg", "resume.pdf"]:
        shutil.copy2(os.path.join(src, f), os.path.join(dst, f))
    shutil.copy2(os.path.join(src, "Vazirmatn-var.woff2"),
                 os.path.join(dst, "fonts", "Vazirmatn-var.woff2"))
    # GitHub Pages custom domain marker (repo root)
    cname = os.path.join(BASE, "CNAME")
    if os.path.exists(cname):
        shutil.copy2(cname, os.path.join(rel_out, "CNAME"))

FONT_FACE = """
@font-face {{
  font-family: "Vazirmatn";
  src: url("{rel}assets/fonts/Vazirmatn-var.woff2") format("woff2-variations");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}}"""

# ---------------- json-ld ----------------
def json_ld(lang):
    t = C["i18n"][lang]
    person = {
        "@type": "Person", "@id": f"{URL}/#person",
        "name": SITE["name"], "alternateName": SITE["nameFa"],
        "url": f"{URL}/" if lang == "fa" else f"{URL}/en/",
        "image": f"{URL}/assets/og-image.jpg",
        "jobTitle": SITE["role"]["en"],
        "description": SITE["role"]["en"] + " focused on web and mobile products; works with Python, JavaScript/TypeScript, React, Next.js and Django.",
        "email": f"mailto:{SITE['email']}",
        "telephone": "+989143695567",
        "knowsLanguage": ["Persian (fa)", "English (en)"],
        "knowsAbout": ["Software Development", "Web Development", "Python", "JavaScript", "TypeScript", "React", "Next.js", "Django", "HTML", "CSS", "Artificial Intelligence", "Automation"],
        "sameAs": [SITE["github"]["url"], SITE["linkedin"]["url"], SITE["telegram"]["url"]],
    }
    graph = [
        {"@type": "ProfilePage", "@id": f"{URL}/#profile",
         "mainEntity": {"@id": f"{URL}/#person"},
         "inLanguage": lang, "isFamilyFriendly": True},
        person,
        {"@type": "WebSite", "@id": f"{URL}/#website", "url": f"{URL}/",
         "name": {"fa": "وب‌سایت شخصی محمدامین محبتی", "en": "Mohammad Amin Mohabbati Portfolio"}[lang],
         "inLanguage": lang, "publisher": {"@id": f"{URL}/#person"}},
        {"@type": "MobileApplication", "@id": f"{URL}/#taskyar",
         "name": "TaskYar (تسک‌یار)",
         "applicationCategory": "MobileApplication",
         "operatingSystem": "Android",
         "url": "https://myket.ir/app/com.mohabbati.taskyar",
         "author": {"@id": f"{URL}/#person"}},
        {"@type": "FAQPage", "@id": f"{URL}/#faq",
         "inLanguage": lang,
         "mainEntity": [
             {"@type": "Question", "name": item["q"],
              "acceptedAnswer": {"@type": "Answer", "text": item["a"]}}
             for item in t["faq"]["items"]
         ]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"))

# ---------------- page render ----------------
NAV = [("home", "#home"), ("about", "#about"), ("skills", "#skills"),
       ("projects", "#projects"), ("faq", "#faq"), ("contact", "#contact")]

def render_page(lang):
    t = C["i18n"][lang]
    rel = "" if lang == "fa" else "../"
    canonical = f"{URL}/" if lang == "fa" else f"{URL}/en/"
    other = "en/" if lang == "fa" else ""
    og_locale = "fa_IR" if lang == "fa" else "en_US"
    og_alt = "en_US" if lang == "fa" else "fa_IR"
    name = SITE["name"] if lang == "en" else SITE["nameFa"]
    # header brand: family name wrapped so it can drop to a 2nd line on small screens (EN)
    _first, _fam = name.rsplit(" ", 1)
    brand_name = f'{_first} <span class="b-fam">{_fam}</span>'
    css = open(os.path.join(BASE, "template", "style.css"), encoding="utf-8").read()
    js = open(os.path.join(BASE, "template", "app.js"), encoding="utf-8").read()
    css = FONT_FACE.format(rel=rel) + css
    theme_label = {"fa": "تغییر تم", "en": "Toggle theme"}[lang]
    lang_label = "EN" if lang == "fa" else "FA"

    nav_html = "".join(
        f'<a href="{h}">{t["nav"][k]}</a>' for k, h in NAV)

    # ---- skills ----
    groups_html = ""
    for g in C["skills"]["groups"]:
        rows = ""
        for item in g["items"]:
            label = C["skills"]["labels"][item]
            desc = C["skills"]["desc"].get(item, {}).get(lang, "")
            s_info = f'<span class="s-name">{label}</span>'
            if desc:
                s_info += f'<span class="s-desc">{desc}</span>'
            rows += (f'<div class="skill-row"><span class="skill-icon icon-{item}">{fill_icon(item)}</span>'
                     f'<span class="s-info">{s_info}</span><span class="s-tag">{label.upper()}</span></div>')
        groups_html += (f'<div class="card skill-group">'
                        f'<h3>{g["name"][lang]}</h3>{rows}</div>')

    # ---- projects ----
    projs_html = ""
    for i, p in enumerate(C["projects"]):
        status_html = f'<span class="badge {p.get("statusKind", "dev")}"><span class="b-dot"></span>{p["status"][lang]}</span>'
        badges = "".join(f'<span class="badge">{b[lang]}</span>' for b in p["badges"])
        topline = f'<span class="badge featured">{t["projects"]["featuredBadge"]}</span>{status_html}' if p["featured"] else status_html
        tags = "".join(f'<span class="chip">{b[lang]}</span>' for b in p["badges"])
        cta_html = ""
        if p.get("link"):
            cta_html = (f'<div class="proj-cta"><a class="btn btn-primary btn-sm" href="{p["link"]["url"]}"'
                        f' target="_blank" rel="noopener">{CUSTOM["download"]}{p["link"]["label"][lang]}</a></div>')
        if p["featured"]:
            projs_html += f'''
<article class="card proj-featured">
  <div class="proj-visual">
    <div class="proj-banner" data-lightbox="{rel}{p["banner"]}" role="button" tabindex="0" aria-label="{"بزرگ‌نمایی تصویر پروژه" if lang == "fa" else "Enlarge project image"}">
      <img src="{rel}{p["banner"]}" srcset="{rel}{p["bannerSmall"]} 640w, {rel}assets/taskyar-banner-960.webp 960w, {rel}{p["banner"]} 1280w"
           sizes="(max-width: 980px) 92vw, 540px" alt="{p["name"][lang]} — {p["latin"]}"
           width="1280" height="720" loading="lazy" decoding="async">
    </div>
  </div>
  <div class="proj-body">
    <div class="proj-topline">{topline}{badges}</div>
    <h3 class="proj-name"><img class="p-logo" src="{rel}{p["logo"]}" alt="" width="44" height="44" loading="lazy" decoding="async">{p["name"][lang]}</h3>
    <div class="proj-latin">{p["latin"]}</div>
    <p class="proj-desc">{p["desc"][lang]}</p>
    <div class="proj-tags">{tags}</div>{cta_html}
  </div>
</article>'''
        else:
            projs_html += f'''
<article class="card proj-simple">
  <div class="status-line">{topline}</div>
  <div class="visual" role="img" aria-label="{p["name"][lang]}"></div>
  <h3 class="proj-name">{p["name"][lang]}</h3>
  <div class="proj-latin">{p["latin"]}</div>
  <p class="proj-desc">{p["desc"][lang]}</p>
  <p class="contact-note">{CUSTOM["info"]}<span>{t["projects"]["noLinkNote"]}</span></p>
</article>'''

    # ---- contact ----
    con = t["contact"]["labels"]
    contacts = [
        ("phone", CUSTOM["phone"], con["phone"], SITE["phoneDisplay"], SITE["phoneHref"], "nofollow"),
        ("mail", CUSTOM["mail"], con["email"], SITE["email"], f"mailto:{SITE['email']}", ""),
        ("telegram", fill_icon("telegram"), con["telegram"], SITE["telegram"]["label"], SITE["telegram"]["url"], "noopener"),
        ("github", fill_icon("github"), con["github"], SITE["github"]["label"], SITE["github"]["url"], "noopener"),
        ("linkedin", fill_icon("linkedin"), con["linkedin"], SITE["linkedin"]["label"], SITE["linkedin"]["url"], "noopener"),
    ]
    contacts_html = ""
    for i, (_, ic, lab, val, href, rl) in enumerate(contacts):
        reltxt = f' rel="{rl}"' if rl else ""
        contacts_html += (f'<a class="card is-link contact-card" '
                          f'href="{href}"{reltxt}><span class="c-icon">{ic}</span><span class="c-label">{lab}</span>'
                          f'<span class="c-value">{val}</span></a>')

    facts = "".join(
        f'<tr><th scope="row">{f["label"]}</th><td>{f["value"]}</td></tr>'
        for f in t["about"]["facts"])

    faq_html = "".join(
        f'<div class="card faq-item"><h3>{item["q"]}</h3><p>{item["a"]}</p></div>'
        for item in t["faq"]["items"])

    return f'''<!DOCTYPE html>
<html lang="{t["htmlLang"]}" dir="{t["dir"]}" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<meta name="author" content="{SITE["name"]}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="preload" href="{rel}assets/fonts/Vazirmatn-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="fa" href="{URL}/">
<link rel="alternate" hreflang="en" href="{URL}/en/">
<link rel="alternate" hreflang="x-default" href="{URL}/">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0a1016" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f6f3ee" media="(prefers-color-scheme: light)">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="{SITE["name"]}">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:image" content="{URL}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{SITE["name"]} — {SITE["role"]["en"]}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:locale:alternate" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t["title"]}">
<meta name="twitter:description" content="{t["description"]}">
<meta name="twitter:image" content="{URL}/assets/og-image.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230a1016'/%3E%3Ctext x='32' y='42' font-size='30' font-family='monospace' fill='%232fd6b4' text-anchor='middle'%3EMA%3C/text%3E%3C/svg%3E">
<link rel="apple-touch-icon" href="{rel}assets/avatar.webp">
<link rel="preload" as="font" type="font/woff2" href="{rel}assets/fonts/Vazirmatn-var.woff2" crossorigin>
<script>
(function(){{
  try {{
    var s = localStorage.getItem("portfolio-theme");
    document.documentElement.setAttribute("data-theme",
      s || (window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark"));
  }} catch (e) {{}}
}})();
</script>
<style>{css}</style>
<script type="application/ld+json">{json_ld(lang)}</script>
</head>
<body>
<a class="skip-link" href="#main">{"پرش به محتوا" if lang == "fa" else "Skip to content"}</a>

<header id="siteHeader" class="site-header">
  <div class="header-inner">
    <a class="brand" href="#home">
      <span class="brand-avatar" data-lightbox="{rel}assets/avatar.webp" role="button" tabindex="0" aria-label="{"بزرگ‌نمایی عکس پروفایل" if lang == "fa" else "Enlarge profile photo"}"><img src="{rel}assets/avatar.webp" alt="" width="38" height="38" fetchpriority="high"></span>
      <span class="brand-name">{brand_name}</span>
    </a>
    <nav class="main-nav" aria-label="{"ناوبری اصلی" if lang == "fa" else "Main navigation"}">{nav_html}</nav>
    <div class="header-actions">
      <a class="icon-btn lang-btn" data-lang-alt data-target="{rel}{other}" href="{rel}{other}" hreflang="{"en" if lang == "fa" else "fa"}">{lang_label}</a>
      <button id="themeToggle" class="icon-btn theme-toggle" type="button" aria-label="{theme_label}">{CUSTOM["sun"]}{CUSTOM["moon"]}</button>
      <button id="burger" class="icon-btn burger" type="button" aria-expanded="false" aria-controls="mobileNav" aria-label="{"منو" if lang == "fa" else "Menu"}">{CUSTOM["menu"]}</button>
    </div>
  </div>
</header>
<nav id="mobileNav" class="mobile-nav" aria-label="{"منوی موبایل" if lang == "fa" else "Mobile navigation"}">{nav_html}</nav>

<main id="main">

<!-- ================= HERO ================= -->
<section id="home" class="hero">
  <div class="container">
    <div class="hero-text">
      <h1 class="ent" style="--d:.05s">{name}</h1>
      <div class="role ent" style="--d:.12s">{t["hero"]["role"]}</div>
      <span class="role-en ent" style="--d:.18s">{SITE["name"].upper()}</span>
      <p class="lead ent" style="--d:.24s">{t["hero"]["lead"]}</p>
      <div class="hero-ctas ent" style="--d:.32s">
        <a class="btn btn-primary" href="#projects">{t["hero"]["ctaProjects"]}{CUSTOM["arrow"]}</a>
        <a class="btn btn-ghost" href="#contact">{t["hero"]["ctaContact"]}</a>
      </div>
    </div>
  </div>
  <div class="scroll-hint" aria-hidden="true">{CUSTOM["chevron"]}</div>
</section>

<!-- ================= ABOUT ================= -->
<section id="about">
  <div class="container">
    <div class="section-head">
      <span class="kicker">{t["about"]["kicker"]}</span>
      <h2 class="h2">{t["about"]["title"]}</h2>
    </div>
    <div class="about-grid">
      <div class="about-text">
        <p>{t["about"]["p1"]}</p>
        <p>{t["about"]["p2"]}</p>
      </div>
      <div class="card facts-card">
        <h3 class="facts-title">{CUSTOM["spark"]}{t["about"]["factsTitle"]}</h3>
        <table class="facts-table">
          <caption>{t["about"]["factsCaption"]}</caption>
          <tbody>
            {facts}
          </tbody>
        </table>
      </div>
    </div>
  </div>
</section>

<!-- ================= SKILLS ================= -->
<section id="skills">
  <div class="container">
    <div class="section-head">
      <span class="kicker">{t["skills"]["kicker"]}</span>
      <h2 class="h2">{t["skills"]["title"]}</h2>
      <p class="lead">{t["skills"]["lead"]}</p>
    </div>
    <div class="skills-grid">{groups_html}</div>
  </div>
</section>

<!-- ================= PROJECTS ================= -->
<section id="projects">
  <div class="container">
    <div class="section-head">
      <span class="kicker">{t["projects"]["kicker"]}</span>
      <h2 class="h2">{t["projects"]["title"]}</h2>
      <p class="lead">{t["projects"]["lead"]}</p>
    </div>
    <div class="projects-wrap">{projs_html}</div>
  </div>
</section>

<!-- ================= FAQ (AEO) ================= -->
<section id="faq">
  <div class="container">
    <div class="section-head">
      <span class="kicker">{t["faq"]["kicker"]}</span>
      <h2 class="h2">{t["faq"]["title"]}</h2>
      <p class="lead">{t["faq"]["lead"]}</p>
    </div>
    <div class="faq-list">{faq_html}</div>
  </div>
</section>

<!-- ================= CONTACT ================= -->
<section id="contact">
  <div class="container">
    <div class="section-head">
      <span class="kicker">{t["contact"]["kicker"]}</span>
      <h2 class="h2">{t["contact"]["title"]}</h2>
      <p class="lead">{t["contact"]["lead"]}</p>
    </div>
    <div class="contact-grid">{contacts_html}</div>
    <p class="contact-note">{CUSTOM["info"]}<span>{"برای شروع گفت‌وگو، تلگرام یا ایمیل انتخاب سریع‌تری هستند." if lang == "fa" else "Telegram or email is usually the quickest way to start a conversation."}</span></p>
    <div class="resume-dl">
      <a class="btn btn-primary" href="{rel}assets/resume.pdf" download="Mohammad-Amin-Mohabbati-Resume.pdf">{CUSTOM["download"]}{t["contact"]["downloadResume"]}</a>
    </div>
  </div>
</section>
</main>

<!-- ================= FOOTER ================= -->
<footer class="site-footer">
  <div class="container footer-minimal"><span>{t["footer"]["line"]}</span></div>
</footer>

<div id="lightbox" class="lightbox" hidden aria-hidden="true">
  <button class="lb-close" type="button" aria-label="{"بستن" if lang == "fa" else "Close"}">{CUSTOM["x"]}</button>
  <img alt="">
</div>

<script>{js}</script>
</body>
</html>'''


# ---------------- extra SEO files ----------------
def write_seo_files(out):
    with open(os.path.join(out, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"""# {SITE["name"]} — personal portfolio
User-agent: *
Allow: /

# Explicit welcome for search & AI answer engines (SEO / GEO / AEO)
User-agent: Googlebot
Allow: /
User-agent: Bingbot
Allow: /
User-agent: Googlebot-Image
Allow: /
User-agent: DuckDuckBot
Allow: /
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Perplexity-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: anthropic-ai
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: meta-externalagent
Allow: /
User-agent: YouBot
Allow: /

Sitemap: {URL}/sitemap.xml
""")

    with open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{URL}/</loc>
    <xhtml:link rel="alternate" hreflang="fa" href="{URL}/"/>
    <xhtml:link rel="alternate" hreflang="en" href="{URL}/en/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{URL}/"/>
  </url>
  <url>
    <loc>{URL}/en/</loc>
    <xhtml:link rel="alternate" hreflang="fa" href="{URL}/"/>
    <xhtml:link rel="alternate" hreflang="en" href="{URL}/en/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{URL}/"/>
  </url>
</urlset>
''')

    t = C["i18n"]
    faq_lines = "".join(f'- Q: {item["q"]}\n  A: {item["a"]}\n' for item in t["fa"]["faq"]["items"])
    with open(os.path.join(out, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(f'''# {SITE["name"]} — {SITE["role"]["en"]}

> Personal portfolio of {SITE["name"]} ({SITE["nameFa"]}), a software developer.
> Bilingual: Persian (RTL, default) and English.

## Identity
- Name: {SITE["name"]} / {SITE["nameFa"]}
- Role: {SITE["role"]["en"]} / {SITE["role"]["fa"]}
- Resume (PDF): {URL}/assets/resume.pdf
- TaskYar app: released on Myket — https://myket.ir/app/com.mohabbati.taskyar
- Approach: builds software products; uses AI as a development accelerator while keeping analysis, design and decisions on his own side.

## Skills
- Web & Frontend: HTML5, CSS3, JavaScript, TypeScript, React, Next.js
- Backend & Automation: Python, Django

## Projects
- TaskYar (تسک‌یار): Android task-management app with a smart approach for simpler, more organized daily work. Released on Myket — https://myket.ir/app/com.mohabbati.taskyar
- FroshYar (فروش‌یار): sales-management app, currently in development; details and release will be introduced later.

## FAQ (short factual answers)
{faq_lines}
## Contact
- Phone: {SITE["phoneDisplay"]}
- Email: {SITE["email"]}
- Telegram: {SITE["telegram"]["url"]}
- GitHub: {SITE["github"]["url"]}
- LinkedIn: {SITE["linkedin"]["url"]}

## Pages
- Persian (default): {URL}/
- English: {URL}/en/
- Sitemap: {URL}/sitemap.xml
''')

# ---------------- main ----------------
def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(os.path.join(OUT, "en"), exist_ok=True)

    for lang, path in [("fa", "index.html"), ("en", os.path.join("en", "index.html"))]:
        html = render_page(lang)
        full = os.path.join(OUT, path)
        with open(full, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"[ok] {path}: {len(html) // 1024} KB")

    write_seo_files(OUT)
    copy_assets(OUT)
    print("[ok] robots.txt, sitemap.xml, llms.txt, assets/")

    # -------- validation --------
    fa = open(os.path.join(OUT, "index.html"), encoding="utf-8").read()
    en = open(os.path.join(OUT, "en", "index.html"), encoding="utf-8").read()
    llms = open(os.path.join(OUT, "llms.txt"), encoding="utf-8").read()
    checks = [
        ("no badanyar (fa)", "بدن‌یار" not in fa and "BADANYAR" not in fa.upper()),
        ("no badanyar (en)", "BadanYar" not in en),
        ("hidden overlay guard (v4.8)", ".lightbox[hidden]" in fa and ".lightbox[hidden]" in en
            and "pointer-events: none" in fa and "pointer-events: none" in en
            and "brand-avatar" in fa and "brand-avatar" in en),
        ("project lightbox (v4.7.2)", 'data-lightbox' in fa and 'data-lightbox' in en
            and 'id="lightbox"' in fa and 'id="lightbox"' in en
            and "zoom-in" in fa and "zoom-in" in en),
        ("llms release consistency (v4.7)", "No public release link yet" not in llms
            and "Released on Myket" in llms and "myket.ir/app/com.mohabbati.taskyar" in llms),
        ("taskyar banner baked", "taskyar-banner.webp" in fa and "taskyar-banner.webp" in en),
        ("no logo on banner (v4)", "proj-logo" not in fa and "proj-logo" not in en),
        ("no chips on photo (v4)", "float-chip" not in fa and "float-chip" not in en),
        ("no fullbody photo (v4.1)", "hero-fullbody" not in fa and "hero-fullbody" not in en),
        ("no hero kicker (v4.1)", "hero-kicker" not in fa and "hero-kicker" not in en
            and "پورتفولیوی حرفه‌ای" not in fa and "Professional Portfolio" not in en),
        ("no education section (v4.2)", "#education" not in fa and "#education" not in en
            and "edu-card" not in fa and "edu-card" not in en and "تحصیلات" not in fa
            and "04 · Education" not in en),
        ("footer minimal (v4.3)", "footer-grid" not in fa and "footer-grid" not in en
            and "footer-minimal" in fa and "footer-minimal" in en),
        ("skills per-item desc (v4.3)", fa.count("s-desc") >= 8 and en.count("s-desc") >= 8
            and 'class="g-sub"' not in fa),
        ("project statuses (v4.4)", "منتشرشده" in fa and "در حال توسعه" in fa
            and "Released" in en and "In development" in en and "statusBadge" not in fa
            and "myket.ir/app/com.mohabbati.taskyar" in fa and "myket.ir/app/com.mohabbati.taskyar" in en
            and "تکمیل‌شده" not in fa and "Completed" not in en),
        ("light theme contrast (v4.4)", "#0c7565" in fa and "#07654a" in fa
            and "#94450a" in fa and "#0e8a76" not in fa and "#0e9f6e" not in fa),
        ("font preload (v4.4)", 'rel="preload"' in fa and 'rel="preload"' in en
            and "Vazirmatn-var.woff2" in fa),
        ("resume pdf baked (v4.3)", 'assets/resume.pdf' in fa and 'assets/resume.pdf' in en
            and os.path.exists(os.path.join(OUT, "assets", "resume.pdf"))),
        ("no scroll reveal (v4)", 'class="reveal"' not in fa and 'class="reveal"' not in en
            and "reveal(" not in fa),
        ("faq section baked", 'id="faq"' in fa and 'id="faq"' in en and "FAQPage" in fa),
        ("facts table baked", "facts-table" in fa and "<th scope=" in fa),
        ("json-ld present", "application/ld+json" in fa and "application/ld+json" in en),
        ("hreflang pair", fa.count('rel="alternate" hreflang') >= 3),
        ("canonical fa", f'<link rel="canonical" href="{URL}/">' in fa),
        ("canonical en", f'<link rel="canonical" href="{URL}/en/">' in en),
        ("no violet accent (v4)", "7d8dff" not in fa and "a97dff" not in fa),
        ("no placeholder", "TODO" not in fa and "undefined" not in fa and "None" not in fa),
    ]
    for label, ok in checks:
        print(("  PASS " if ok else "  FAIL ") + label)
    if not all(ok for _, ok in checks):
        sys.exit(1)

if __name__ == "__main__":
    main()
