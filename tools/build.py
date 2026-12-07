"""Renders the static site from tools/content.py.

Outputs (repo root, ready for GitHub Pages or any static host):
  index.html, projects/<slug>/index.html, 404.html, sitemap.xml, robots.txt, assets/og/*.jpg

Run:  python tools/build.py      (run tools/media.py first if media changed)
"""

import json
import re
import sys
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MEDIA = json.loads((ROOT / "tools" / "media.json").read_text())
BASE_PATH = urlparse(C.SITE_URL).path  # e.g. /MyPortfolio/
ARROW = '<span class="arrow" aria-hidden="true">→</span>'
OUT_ARROW = '<span class="arrow" aria-hidden="true">↗</span>'
BY_SLUG = {p["slug"]: p for p in C.CASE_STUDIES}


def e(s):
    return escape(str(s), quote=True)


def meta(parts, cls="meta"):
    """A row of short facts. Items are separated by spacing and a hairline in CSS, not by a glyph."""
    if isinstance(parts, str):
        parts = [parts]
    return f'<span class="{cls}">' + "".join(f"<span>{e(x)}</span>" for x in parts) + "</span>"


def plain(parts):
    return ", ".join(parts) if not isinstance(parts, str) else parts


def mint(title, part):
    """Exactly one mint glyph or word per headline (the MRR monogram rule)."""
    i = title.find(part)
    t = e(title)
    if i < 0:
        return t
    return e(title[:i]) + f'<span class="m">{e(part)}</span>' + e(title[i + len(part):])


def wbr(html):
    return html.replace("://", "://<wbr>").replace("_", "<wbr>_")


# ── Media helpers ─────────────────────────────────────────────────────────
def variants(key):
    """[(width, height, path)] for an image key, smallest first."""
    exact = f"assets/media/{key}.webp"
    if exact in MEDIA:
        w, h = MEDIA[exact]
        return [(w, h, exact)]
    pat = re.compile(rf"^assets/media/{re.escape(key)}-(\d+)\.webp$")
    out = sorted((MEDIA[p][0], MEDIA[p][1], p) for p in MEDIA if pat.match(p))
    if not out:
        raise KeyError(f"no media for {key}")
    return out


def img(key, alt, pre, sizes="100vw", eager=False, cls=""):
    v = variants(key)
    w, h, src = v[-1] if len(v) == 1 else v[min(1, len(v) - 1)]
    srcset = ", ".join(f"{pre}{p} {vw}w" for vw, _, p in v)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{pre}{src}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{e(alt)}" {load} decoding="async">')


def largest(key):
    return variants(key)[-1][2]


def video(key, label, pre, ratio, eager=False, vt=""):
    mp4 = f"assets/media/{key}.mp4"
    w, h = MEDIA[mp4]
    poster = f"assets/media/{key}-poster.webp"
    return (f'<div class="frame {ratio}{" vt-cover" if vt else ""}"{vt_style(vt)}>'
            f'<video data-loop="{e(label)}" muted loop playsinline preload="none" poster="{pre}{poster}" '
            f'width="{w}" height="{h}" aria-label="{e(label)} (silent loop)">'
            f'<source src="{pre}{mp4}" type="video/mp4"></video>'
            f'<button class="video-toggle" type="button" hidden>Pause</button></div>')


def vt_style(name):
    """Shared-element name: the same element on two pages morphs between them on navigation."""
    return f' style="view-transition-name:{name}" data-vt="{name[6:]}"' if name else ""


def og_image(name, key):
    """1200×630 social preview cropped from a project image."""
    dest = ROOT / "assets" / "og" / f"{name}.jpg"
    dest.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(ROOT / largest(key)).convert("RGB")
    tw, th = 1200, 630
    scale = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left, top = (im.width - tw) // 2, (im.height - th) // 2
    im.crop((left, top, left + tw, top + th)).save(dest, quality=82, optimize=True, progressive=True)
    return f"assets/og/{name}.jpg"


# ── Page shell ───────────────────────────────────────────────────────────
# Card ↔ header morph runs only when the image doing it is actually on screen.
# Old page (pageswap): keep only the element tied to the destination, if visible.
# New page (pagereveal): drop the name from any shared element that is off screen.
VT_GUARD = (
    "(()=>{const els=()=>document.querySelectorAll('[data-vt]'),"
    "seen=e=>{const r=e.getBoundingClientRect(),v=Math.min(r.bottom,innerHeight)-Math.max(r.top,0);return v>Math.min(r.height,innerHeight)*.3},"
    "reset=()=>els().forEach(e=>e.style.viewTransitionName='cover-'+e.dataset.vt);"
    "addEventListener('pageswap',ev=>{if(!ev.viewTransition)return;"
    "const to=(ev.activation&&ev.activation.entry&&ev.activation.entry.url)||'';"
    "els().forEach(e=>{const tied=to.includes('/projects/'+e.dataset.vt+'/')||!to.includes('/projects/');"
    "if(!tied||!seen(e))e.style.viewTransitionName='none'})});"
    "addEventListener('pagereveal',ev=>{reset();if(ev.viewTransition)els().forEach(e=>{if(!seen(e))e.style.viewTransitionName='none'})})"
    "})()"
)


def head(title, desc, path, pre, og, jsonld, home=False):
    url = C.SITE_URL + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0a0c10">
<meta name="author" content="{e(C.PERSON['name'])}">
<meta property="og:type" content="{'website' if home else 'article'}">
<meta property="og:site_name" content="{e(C.PERSON['brand'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.SITE_URL}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@RadhMakesGames">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}assets/media/brand/mrr-icon-32.png">
<link rel="apple-touch-icon" href="{pre}assets/media/brand/mrr-icon-180.png">
<link rel="preload" href="{pre}fonts/bebas-neue-latin.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="{pre}fonts/outfit-latin.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{pre}assets/css/site.css">
<script>document.documentElement.classList.add("js")</script>
<script>{VT_GUARD}</script>
<script defer src="{pre}assets/js/site.js"></script>
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(pre, home, current=""):
    h = "" if home else pre
    links = [("Work", f"{h}#work"), ("Systems", f"{h}#systems"), ("Jams", f"{h}#jams"), ("About", f"{h}#about"), ("Contact", f"{h}#contact")]
    items = "".join(f'<li><a href="{u}"{' aria-current="page"' if t == current else ""}>{t}</a></li>' for t, u in links)
    return f"""<header class="site-header{' is-home' if home else ''}">
<div class="wrap header-inner">
<a class="brand" href="{pre or './'}" aria-label="{e(C.PERSON['brand'])}, home">
<img src="{pre}assets/media/brand/mrr-icon-180.webp" width="32" height="32" alt="">
<span class="brand-name"><span class="m">R</span>adhMakesGames</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="site-nav" id="site-nav" aria-label="Primary">
<ul class="nav-list">{items}</ul>
</nav>
</div>
</header>
"""


def footer(pre):
    links = "".join(f'<a class="tlink" href="{u}" rel="me noopener" target="_blank">{e(t)} {OUT_ARROW}</a>' for t, u in C.PERSON["links"])
    return f"""<footer class="site-footer">
<div class="wrap footer-inner">
<p class="footer-id small muted"><span>© {date.today().year} {e(C.PERSON['name'])}</span><a class="tlink" href="mailto:{C.PERSON['email']}">{C.PERSON['email']}</a></p>
<div class="footer-links">{links}<a class="tlink" href="{pre}{C.PERSON['cv']}">CV (PDF)</a></div>
</div>
</footer>
</body>
</html>
"""


# ── Homepage ─────────────────────────────────────────────────────────────
def section_head(eyebrow, title_html, hid, intro=""):
    p = f'<p class="muted">{intro}</p>' if intro else ""
    return (f'<div class="section-head"><div><p class="label">{eyebrow}</p>'
            f'<h2 class="h2" id="{hid}">{title_html}</h2></div>{p}</div>')


def specs(rows):
    return '<dl class="specs">' + "".join(f'<div><dt class="label">{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in rows) + "</dl>"


INTRO = """<div class="intro" id="intro" role="dialog" aria-modal="true" aria-labelledby="intro-title">
<div class="intro-stage">
<div class="tv">
<div class="tv-antenna" aria-hidden="true"></div>
<div class="tv-body">
<button class="tv-screen" type="button">
<canvas class="tv-noise" width="160" height="120" aria-hidden="true"></canvas>
<span class="tv-ui">
<span class="tv-ch" aria-hidden="true">CH 01</span>
<span class="tv-title" id="intro-title">Press start</span>
<span class="tv-hint"><span class="hint-fine">Click the screen</span><span class="hint-touch">Tap the screen</span></span>
</span>
</button>
<div class="tv-panel" aria-hidden="true"><span class="knob"></span><span class="knob"></span><span class="grille"></span><span class="led"></span></div>
</div>
<div class="tv-feet" aria-hidden="true"></div>
</div>
<p class="intro-caption label">Radhi Reychico, Unity game developer</p>
</div>
<button class="intro-skip" type="button">Skip intro <span aria-hidden="true">→</span></button>
</div>
"""


def page_home():
    pre = ""
    feat, *rest = C.CASE_STUDIES
    links = "".join(f'<a class="btn btn-secondary" href="{u}" target="_blank" rel="noopener">{e(t)} {OUT_ARROW}</a>' for t, u in feat["links"])

    hero = f"""<section class="hero" aria-labelledby="hero-title">
<div class="hero-bg" aria-hidden="true"></div>
<div class="wrap hero-inner">
<p class="label hero-kicker">{meta([C.PERSON['brand'], "Unity & C#", "Tunisia"])}</p>
<h1 class="hero-name" id="hero-title" tabindex="-1"><span><span class="m">R</span>adhi</span> <span>Reychico</span></h1>
<p class="lead hero-lead">I build gameplay systems and complete games in Unity: award-winning jam entries, AI-driven educational games and a solo cyberpunk tower defense for Android.</p>
<div class="btn-row">
<a class="btn btn-primary btn-lg" href="#work">Explore my work {ARROW}</a>
</div>
<ul class="proof" aria-label="Recognition">
<li><strong>2nd</strong><span class="small muted">Global Game Jam 2026<br>Wear, Tunisia site</span></li>
<li><strong>3rd</strong><span class="small muted">Global Game Jam 2025<br>Bubble Trouble, Tunisia site</span></li>
</ul>
</div>
</section>"""

    h = feat["hero"]
    feature = f"""<section class="section" id="work" aria-labelledby="work-title">
<div class="wrap">
{section_head("Selected work", 'Games I <span class="m">built</span>', "work-title", "Five projects with full case studies: what the game is, what I personally built, and what went wrong along the way.")}
<article class="feature" aria-labelledby="feat-title">
<div class="feature-media">
{video(*feat["feature_video"], pre, "ratio-9x16", vt="cover-" + feat["slug"])}
<div class="frame ratio-9x16">{img(h["images"][0][0], h["images"][0][1], pre, "(min-width: 1000px) 22vw, 46vw")}</div>
</div>
<div class="feature-body">
<p class="card-meta"><span class="index">01</span>{meta(["Featured", *feat["kind"]])}</p>
<h3 class="h1" id="feat-title">{wbr(mint(feat["title"], feat["mint"]))}</h3>
<p class="lead">{e(feat["summary"])} {e(feat["card"])}</p>
{specs([r for r in feat["specs"] if r[0] in ("Platform", "My role", "Status")])}
<div class="btn-row">
<a class="btn btn-primary" href="projects/{feat['slug']}/">Read the case study {ARROW}</a>
{links}
</div>
</div>
</article>
<div class="work-grid">
{"".join(work_card(p, i + 2, pre) for i, p in enumerate(rest))}
</div>
</div>
</section>"""

    systems = "".join(f"""<li class="system">
<p class="index" aria-hidden="true">{i:02d}</p>
<div>
<h3 class="h3">{e(s["title"])}</h3>
<p class="muted system-text">{e(s["text"])}</p>
<a class="tlink" href="projects/{s['project']}/">From {wbr(e(BY_SLUG[s['project']]['title']))} {ARROW}</a>
</div>
{system_visual(s, pre)}
</li>""" for i, s in enumerate(C.SYSTEMS, 1))
    tools = "".join(f"<li>{e(t)}</li>" for t in C.TOOLS)
    systems_sec = f"""<section class="section" id="systems" aria-labelledby="systems-title">
<div class="wrap">
{section_head("Skills, shown", 'Systems I\'ve <span class="m">made</span>', "systems-title", "Not a list of buzzwords: each of these is a system you can see working in one of my games.")}
<ol class="systems">{systems}</ol>
<p class="label toolbox-label">Toolbox</p>
<ul class="toolbelt" aria-label="Tools I use">{tools}</ul>
</div>
</section>"""

    jams = "".join(f"""<li class="jam">
<span class="jam-year">{y}</span>
<span class="jam-game">{f'<a href="projects/{slug}/">{e(game)}</a>' if slug else e(game)}</span>
<span class="small muted">{e(event)}</span>
<span class="jam-result">{f'<span class="badge">{e(res)}</span>' if "place" in res else f'<span class="small">{e(res)}</span>'}</span>
</li>""" for y, event, game, slug, res in C.JAMS)
    wear_img, wear_alt = C.WEAR["image"]
    jams_sec = f"""<section class="section" id="jams" aria-labelledby="jams-title">
<div class="wrap">
{section_head("Game jams", 'Made under <span class="m">pressure</span>', "jams-title", "Jams are where I learned to scope, prototype fast and finish. Two of them ended on the podium.")}
<div class="jams-with-art">
<ul class="jams">{jams}</ul>
<figure>
<div class="frame ratio-16x9">{img(wear_img, wear_alt, pre, "(min-width: 1000px) 32vw, 100vw")}</div>
<figcaption class="caption"><strong class="caption-title">Wear, 2nd place.</strong> {e(C.WEAR["text"])}</figcaption>
</figure>
</div>
</div>
</section>"""

    arch = "".join(archive_item(a, pre) for a in C.ARCHIVE)
    archive_sec = f"""<section class="section" id="more" aria-labelledby="more-title">
<div class="wrap">
{section_head("Everything else", 'More <span class="m">p</span>rojects', "more-title", "Team jams, class projects, a first freelance job and the prototypes I learned on. Open any one for details.")}
<div class="archive">{arch}</div>
</div>
</section>"""

    about = "".join(f"<p>{e(p)}</p>" for p in C.ABOUT)
    facts = "".join(f'<li><span class="label">{e(k)}</span><span>{e(v)}</span></li>' for k, v in C.FACTS)
    about_sec = f"""<section class="section" id="about" aria-labelledby="about-title">
<div class="wrap split">
<div><p class="label">About</p><h2 class="h2" id="about-title">I make the game <span class="m">work</span></h2></div>
<div>
<div class="prose">{about}</div>
<ul class="facts">{facts}</ul>
<div class="btn-row block-gap"><a class="btn btn-secondary" href="{C.PERSON['cv']}">Download my CV (PDF) {ARROW}</a></div>
</div>
</div>
</section>"""

    chans = "".join(f'<a href="{u}" target="_blank" rel="me noopener">{e(t)} {OUT_ARROW}</a>' for t, u in C.PERSON["links"])
    contact_sec = f"""<section class="section" id="contact" aria-labelledby="contact-title">
<div class="wrap split">
<div>
<p class="label">Contact</p>
<h2 class="h2" id="contact-title">Got a game to <span class="m">build</span>?</h2>
<p class="muted contact-text">I'm open to gameplay programming and game design roles, jam teams and small Unity freelance jobs. Email is the fastest way to reach me.</p>
</div>
<div>
<a class="email-big" href="mailto:{C.PERSON['email']}">{C.PERSON['email']}</a>
<div class="channels block-gap">{chans}<a href="{C.PERSON['cv']}">CV (PDF) {ARROW}</a></div>
</div>
</div>
</section>"""

    desc = ("Portfolio of Radhi Reychico (RadhMakesGames), a Unity and C# game developer from Tunisia: "
            "Global Game Jam Tunisia 2nd place 2026 and 3rd place 2025, a solo Android tower defense, and gameplay and AI case studies.")
    og = og_image("home", "neon-ghost-protocol/loop-wide-poster")
    jsonld = {"@context": "https://schema.org", "@type": "Person", "name": C.PERSON["name"], "alternateName": C.PERSON["brand"],
              "jobTitle": C.PERSON["role"], "url": C.SITE_URL, "email": "mailto:" + C.PERSON["email"],
              "sameAs": [u for _, u in C.PERSON["links"]], "address": {"@type": "PostalAddress", "addressCountry": "TN"}}
    html = (head(f"{C.PERSON['name']}, Unity game developer and game designer", desc, "", pre, og, jsonld, home=True)
            + INTRO + hero + header(pre, True) + '<main id="main">' + feature + systems_sec + jams_sec + archive_sec
            + about_sec + contact_sec + "</main>" + footer(pre))
    html = html.replace('<script>document.documentElement.classList.add("js")</script>',
        '<script>document.documentElement.classList.add("js");'
        'try{if(!sessionStorage.getItem("rmg-intro")&&!location.hash&&!/[?&]nointro/.test(location.search))'
        'document.documentElement.classList.add("intro-on")}catch(e){}</script>', 1)
    (ROOT / "index.html").write_text(html, encoding="utf-8")


def system_visual(s, pre):
    if "image" in s:
        return f'<div class="frame ratio-16x9">{img(s["image"][0], s["image"][1], pre, "(min-width: 900px) 34vw, 100vw")}</div>'
    d = s["diagram"]
    row = lambda tag, steps, cls: (f'<div class="ld-row {cls}"><span class="ld-tag">{e(tag)}</span><span class="ld-steps">'
                                   + '<span class="ld-arrow" aria-hidden="true">→</span>'.join(f'<span class="ld-step">{e(x)}</span>' for x in steps)
                                   + "</span></div>")
    return (f'<div class="frame ratio-16x9 loop-diagram" role="img" aria-label="{e(d["label"])}">'
            + row("Day", d["day"], "is-day") + row("Night", d["night"], "is-night")
            + f'<p class="ld-note" aria-hidden="true"><span>↺</span> {e(d["note"])}</p></div>')


def work_card(p, n, pre):
    key, alt = p["cover"]
    badge = f'<span class="badge">{e(p["badge"])}</span>' if p.get("badge") else ""
    return f"""<article class="work-card">
<div class="frame ratio-16x9 vt-cover"{vt_style("cover-" + p["slug"])}>{img(key, alt, pre, "(min-width: 800px) 46vw, 100vw")}</div>
<p class="card-meta"><span class="index">{n:02d}</span>{meta(p["kind"])}{badge}</p>
<h3 class="h2"><a href="projects/{p['slug']}/">{mint(p["title"], p["mint"])}</a></h3>
<p class="muted">{e(p["card"])}</p>
<span class="cta" aria-hidden="true">Read the case study {ARROW}</span>
</article>"""


def archive_item(a, pre):
    pts = "".join(f"<li>{e(x)}</li>" for x in a["points"])
    imgs = "".join(f'<div class="frame ratio-16x9">{img(k, alt, pre, "(min-width: 800px) 22vw, 100vw")}</div>' for k, alt in a.get("images", []))
    media = f'<div class="archive-media">{imgs}</div>' if imgs else ""
    text = f'<div class="prose"><p>{e(a["text"])}</p>{f"<ul>{pts}</ul>" if pts else ""}</div>'
    return f"""<details>
<summary><span class="archive-title">{e(a["title"])}</span>{meta(a["meta"], "meta archive-meta")}</summary>
<div class="archive-body">{media}{text}</div>
</details>"""


# ── Case study pages ─────────────────────────────────────────────────────
def render_blocks(blocks):
    out = []
    problems = []
    for b in blocks:
        kind = b[0]
        if kind != "problem" and problems:
            out.append('<div class="points">' + "".join(problems) + "</div>")
            problems = []
        if kind == "p":
            out.append(f'<p class="prose">{b[1]}</p>')
        elif kind == "ul":
            out.append('<ul class="bullets">' + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>")
        elif kind == "note":
            out.append(f'<p class="credit-note">{e(b[1])}</p>')
        elif kind == "problem":
            problems.append(f'<div class="problem"><p><span class="label">Problem</span>{e(b[1])}</p>'
                            f'<p><span class="label">What I did</span>{e(b[2])}</p></div>')
    if problems:
        out.append('<div class="points">' + "".join(problems) + "</div>")
    return '<div class="blocks">' + "".join(out) + "</div>"


def page_case(p, idx):
    pre = "../../"
    slug = p["slug"]
    h = p["hero"]
    head_media, head_links = "", ""
    if p.get("head_video"):
        hv_key, hv_label, hv_caption, *hv_ratio = p["head_video"]
        head_media = (f'<figure class="cs-head-media">{video(hv_key, hv_label, pre, hv_ratio[0] if hv_ratio else "ratio-4x3", eager=True, vt="cover-" + slug)}'
                      f'<figcaption class="caption">{e(hv_caption)}</figcaption></figure>')
        head_links = '<div class="btn-row">' + "".join(
            f'<a class="btn btn-primary" href="{u}" target="_blank" rel="noopener">{e(tx)} {OUT_ARROW}</a>' for tx, u in p["links"]) + "</div>"
    if h["type"] == "none":
        hero = ""
    elif h["type"] == "portrait":
        vid = video(h["video"], h["video_label"], pre, "ratio-9x16", eager=True) if h.get("video") else ""
        hero = (f'<div class="cs-hero is-portrait">{vid}'
                + "".join(f'<div class="frame ratio-9x16">{img(k, a, pre, "(min-width: 700px) 30vw, 48vw", eager=True)}</div>' for k, a in h["images"])
                + "</div>")
    elif h["type"] == "wide":
        hero = f'<div class="cs-banner">{video(h["video"], h["video_label"], pre, "ratio-16x9", eager=True, vt="cover-" + slug)}</div>'
    else:
        ck, ca = p["cover"]  # same image as the homepage card, so it morphs into place
        hero = f'<div class="cs-banner"><div class="frame ratio-16x9 vt-cover"{vt_style("cover-" + slug)}>{img(ck, ca, pre, "100vw", eager=True)}</div></div>'

    links = "".join(f'<a class="btn btn-primary" href="{u}" target="_blank" rel="noopener">{e(t)} {OUT_ARROW}</a>' for t, u in p["links"])
    secs = "".join(f'<section aria-labelledby="s{i}"><h2 class="h3" id="s{i}">{e(t)}</h2>{render_blocks(b)}</section>'
                   for i, (t, b) in enumerate(p["sections"]))
    g = p["gallery"]
    def gal_item(i, k, cap, fit=""):
        # "natural" = boards and diagrams with text: shown whole, never cropped to a ratio
        ratio = "" if fit == "natural" else ("ratio-9x16" if g["portrait"] else "ratio-16x9")
        wide = (not g["portrait"] and i == 0) or fit == "natural"
        return (f'<figure{" class=" + chr(34) + "wide" + chr(34) if wide else ""}>'
                f'<a href="{pre}{largest(k)}" aria-label="Open full-size image: {e(cap)}">'
                f'<div class="frame {ratio}">{img(k, cap, pre, "(min-width: 1000px) 60vw, 100vw" if wide else "(min-width: 1000px) 30vw, (min-width: 700px) 45vw, 100vw")}</div></a>'
                f'<figcaption class="caption">{e(cap)}</figcaption></figure>')
    gal_items = "".join(gal_item(i, *item) for i, item in enumerate(g["items"]))
    gallery = (f'<section aria-labelledby="gal"><h2 class="h3" id="gal">Screens and footage</h2>'
               f'<div class="gallery{" portrait" if g["portrait"] else ""}">{gal_items}</div></section>')
    credits = f'<section aria-labelledby="cred"><h2 class="h3" id="cred">Credits</h2><p class="credit-note">{e(p["credits"])}</p></section>' if p.get("credits") else ""
    badge = f'<p><span class="badge">{e(p["badge"])}</span></p>' if p.get("badge") else ""
    nxt = C.CASE_STUDIES[(idx + 1) % len(C.CASE_STUDIES)]

    body = f"""<main id="main">
<div class="wrap">
<a class="crumb cs-crumb" href="{pre}#work"><span aria-hidden="true">←</span> All work</a>
{"" if head_media else hero}
<div class="cs-head{' has-media' if head_media else ''}">
<div class="cs-head-text">
<p class="label">{meta(p["kind"])}</p>
<h1 class="h1">{wbr(mint(p["title"], p["mint"]))}</h1>
{badge}
<p class="lead">{e(p["summary"])}</p>
{head_links}
</div>
{head_media}
</div>
{hero if head_media else ""}
<div class="cs-layout">
<aside class="cs-aside" aria-label="Project facts">
{specs(p["specs"])}
{links}
</aside>
<div class="cs-body">
{secs}
{gallery}
{credits}
</div>
</div>
<a class="next-project" href="{pre}projects/{nxt['slug']}/">
<span class="label">Next case study</span>
<span class="h2">{wbr(mint(nxt["title"], nxt["mint"]))} <span aria-hidden="true">→</span></span>
</a>
</div>
</main>"""
    platform = dict(p["specs"]).get("Platform", "")
    jsonld = {"@context": "https://schema.org", "@type": "VideoGame", "name": p["title"], "description": p["summary"],
              "genre": dict(p["specs"]).get("Genre", ""), "gamePlatform": platform, "url": f"{C.SITE_URL}projects/{slug}/",
              "author": {"@type": "Person", "name": C.PERSON["name"], "url": C.SITE_URL}}
    og = og_image(slug, p["cover"][0])
    title = f'{p["title"]}: case study by {C.PERSON["name"]}'
    desc = f'{p["summary"]} {plain(p["kind"])}.'
    out = ROOT / "projects" / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head(title, desc, f"projects/{slug}/", pre, og, jsonld) + header(pre, False, "Work") + body + footer(pre), encoding="utf-8")


def page_404():
    pre = BASE_PATH  # 404 is served at any depth, so use root-relative URLs
    body = f"""<main id="main" class="wrap lost">
<p class="label">Error 404</p>
<h1 class="h1">Wrong <span class="m">level</span></h1>
<p class="lead">This page doesn't exist, or it moved when the portfolio was rebuilt.</p>
<div class="btn-row"><a class="btn btn-primary" href="{pre}">Back to the homepage {ARROW}</a><a class="btn btn-secondary" href="{pre}#work">See my work</a></div>
</main>"""
    html = head(f"Page not found, {C.PERSON['brand']}", "This page doesn't exist.", "404.html", pre, "assets/og/home.jpg",
                {"@context": "https://schema.org", "@type": "WebPage", "name": "Page not found"})
    html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"')
    (ROOT / "404.html").write_text(html + header(pre, False) + body + footer(pre), encoding="utf-8")


def seo_files():
    today = date.today().isoformat()
    urls = [C.SITE_URL] + [f"{C.SITE_URL}projects/{p['slug']}/" for p in C.CASE_STUDIES]
    xml = "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{xml}</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {C.SITE_URL}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    page_home()
    for i, p in enumerate(C.CASE_STUDIES):
        page_case(p, i)
    page_404()
    seo_files()
    print(f"Built index, {len(C.CASE_STUDIES)} case studies, 404, sitemap and robots for {C.SITE_URL}")
