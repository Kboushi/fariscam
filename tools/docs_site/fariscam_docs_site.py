import sys, importlib, html
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] / "docs"
GUEST_HOME = "https://github.com/Kboushi/fariscam"
VERSION = "0.1.0"
LANGS = [("en", "English"), ("zh", "简体中文"), ("ar", "العربية"), ("de", "Deutsch"), ("fr", "Français"), ("es", "Español")]
GROUPS = [("start", ["overview", "install"]), ("workflow", ["dxf", "toolpath", "nest", "export"]), ("run", ["simulate", "machine"]), ("threed", ["threed"]), ("reference", ["appearance", "faq"])]
ORDER = [s for _, slugs in GROUPS for s in slugs]
GLOBE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'

def esc(s):
    return html.escape(s, quote=True)

def rel(lang, level):
    p = "../" * (level + (0 if lang == "en" else 1))
    return p

def page_shell(lang, level, slug, title, body, mod):
    ui = mod.UI
    p = rel(lang, level)
    direction = ' dir="rtl"' if lang == "ar" else ""
    home = p + "index.html"
    guide_href = lambda s: ("" if level == 1 else "guide/") + s + ".html"
    # language switcher
    lang_links = []
    for code, native in LANGS:
        if code == lang:
            href = "index.html" if level == 0 else slug + ".html"
            cls = ' class="on"'
        elif code == "en":
            href = p + ("index.html" if level == 0 else "guide/" + slug + ".html")
            cls = ""
        else:
            href = p + code + "/" + ("index.html" if level == 0 else "guide/" + slug + ".html")
            cls = ""
        lang_links.append(f'        <a{cls} href="{href}" hreflang="{code}" lang="{code}">{esc(native)}</a>')
    nav = "\n".join(lang_links)
    # sidebar
    side = []
    for gkey, slugs in GROUPS:
        side.append(f'      <p class="group">{esc(ui["groups"][gkey])}</p>')
        for s in slugs:
            cls = ' class="active"' if s == slug else ""
            side.append(f'      <a{cls} href="{guide_href(s)}">{esc(mod.CHAPTERS[s]["title"])}</a>')
    sidebar = "\n".join(side)
    native = dict(LANGS)[lang]
    html_doc = f'''<!DOCTYPE html>
<html lang="{lang}"{direction}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(ui["meta_description"])}">
<link rel="stylesheet" href="{p}assets/style.css">
</head>
<body>
<header class="topbar">
  <button class="nav-toggle" id="navToggle" aria-label="{esc(ui["nav_aria"])}">☰</button>
  <a class="brand" href="{home}"><span class="brand-mark">F</span> FarisCAM <span class="brand-sub">{esc(ui["brand_sub"])}</span></a>
  <nav class="topnav">
    <a href="{guide_href("overview")}">{esc(ui["quick"])}</a>
    <details class="lang-menu">
      <summary lang="{lang}">{esc(native)}</summary>
      <div class="lang-list">
{nav}
      </div>
    </details>
    <a href="{GUEST_HOME}" target="_blank" rel="noopener">GitHub</a>
  </nav>
</header>
<div class="layout">
  <aside class="sidebar" id="sidebar">
    <nav>
{sidebar}
    </nav>
  </aside>
  <main class="content">
{body}
  </main>
</div>
<script src="{p}assets/docs.js"></script>
</body>
</html>
'''
    out = ROOT / ("" if lang == "en" else lang + "/")
    if level == 0:
        out = out / "index.html"
    else:
        out = out / "guide" / (slug + ".html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_doc, encoding="utf-8")

def build_index(lang, mod):
    ui = mod.UI
    p = rel(lang, 0)
    tags = "\n".join(f"        <span>{t}</span>" for t in ui["hero_tags"])
    steps = "\n".join(f"      <li>{s}</li>" for s in ui["start_steps"])
    cards = []
    for gkey, slugs in GROUPS:
        cards.append(f'    <p class="group-title">{esc(ui["groups"][gkey])}</p>')
        cards.append('    <div class="card-grid">')
        for s in slugs:
            n = ORDER.index(s) + 1
            ch = mod.CHAPTERS[s]
            cards.append(f'''      <a class="card" href="guide/{s}.html">
        <h3><span class="num">{n:02d}</span>{esc(ch["title"])}</h3>
        <p>{esc(ch["summary"])}</p>
      </a>''')
        if gkey == "reference":
            cards.append(f'''      <a class="card" href="guide/overview.html#menus">
        <h3><span class="num">{esc(ui["appendix_num"])}</span>{esc(ui["appendix_title"])}</h3>
        <p>{esc(ui["appendix_desc"])}</p>
      </a>''')
        cards.append('    </div>')
    cards_html = "\n".join(cards)
    body = f'''    <section class="hero">
      <p class="eyebrow">{esc(ui["hero_eyebrow"])}</p>
      <h1>{esc(ui["hero_title"])}</h1>
      <p>{ui["hero_p"]}</p>
      <div class="hero-tags">
{tags}
      </div>
    </section>

    <figure class="shot hero-figure">
      <img src="{p}images/interface-overview.png" alt="{esc(ui["hero_img_alt"])}">
      <figcaption>{ui["hero_caption"]}</figcaption>
    </figure>

    <div class="meta-note">
      {GLOBE}
      <span>{ui["meta_note"]}</span>
    </div>

    <h2>{esc(ui["start_heading"])}</h2>
    <ol class="steps">
{steps}
    </ol>

    <h2>{esc(ui["browse_heading"])}</h2>

{cards_html}

<div class="site-foot">{esc(ui["footer"])}</div>'''
    page_shell(lang, 0, None, ui["hero_title"], body, mod)

def build_chapter(lang, mod, slug):
    ch = mod.CHAPTERS[slug]
    ui = mod.UI
    i = ORDER.index(slug)
    # pager
    if i == 0:
        prev = f'<a class="prev" href="../index.html"><span class="lbl">{esc(ui["back"])}</span><span class="ttl">{esc(ui["home"])}</span></a>'
    else:
        ps = ORDER[i - 1]
        prev = f'<a class="prev" href="{ps}.html"><span class="lbl">{esc(ui["back"])}</span><span class="ttl">{esc(mod.CHAPTERS[ps]["title"])}</span></a>'
    if i == len(ORDER) - 1:
        nxt = ''
    else:
        ns = ORDER[i + 1]
        nxt = f'\n      <a class="next" href="{ns}.html"><span class="lbl">{esc(ui["next"])}</span><span class="ttl">{esc(mod.CHAPTERS[ns]["title"])}</span></a>'
    p = rel(lang, 1)
    crumb_home = p + "index.html"
    ch_body = ch["body"].replace("{{P}}", p)
    body = f'''<p class="crumb"><a href="{crumb_home}">{esc(ui["home"])}</a> / {esc(ch["title"])}</p>
    <h1>{esc(ch["title"])}</h1>
    <p class="lead">{ch["lead"]}</p>

{ch_body}

<nav class="pager">
      {prev}{nxt}
    </nav>
<div class="site-foot">{esc(ui["footer"])}</div>'''
    page_shell(lang, 1, slug, f'{ch["title"]} · FarisCAM User Guide' if lang == "en" else f'{ch["title"]} · {ui["site_title_suffix"]}', body, mod)

def main(langs):
    sys.path.insert(0, str(HERE))
    for lang in langs:
        mod = importlib.import_module(f"fariscam_docs_{lang}")
        build_index(lang, mod)
        for slug in ORDER:
            build_chapter(lang, mod, slug)
        print(lang, "built", len(ORDER) + 1, "pages")

if __name__ == "__main__":
    main(sys.argv[1:] or [c for c, _ in LANGS])
