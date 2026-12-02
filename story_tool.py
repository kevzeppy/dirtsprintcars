#!/usr/bin/env python3
"""Create and check DirtSprintCars.com story pages in the exact house format.

Used by both Grok and Claude so every story, homepage entry and archive entry looks identical.

    python3 story_tool.py new story-spec.json          # add a story (not top story)
    python3 story_tool.py new story-spec.json --top    # add it as the homepage top story
    python3 story_tool.py check                        # validate changed pages + homepage/archive rules (read-only)
    python3 story_tool.py check --all                  # also hold every older page to the standard

Run from the site root. `new` writes the story page, then updates index.html (Latest card or
hero, category list, Updated date), archive.html and search-index.json. Image files must already
be in images/. Nothing is pushed anywhere. See STORY-FORMAT.md and story-spec.example.json.
"""
from __future__ import annotations
import hashlib, html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MON = "January February March April May June July August September October November December".split()
CATS = {"wing": ("sprint", "Wing sprint cars"), "midget": ("midget", "Midgets"),
        "nonwing": ("nonwing", "Non-wing"), "iracing": ("iracing", "iRacing")}
LIST_MAX = {"sprint": 10, "midget": 10, "nonwing": 10, "iracing": 3}
LATEST_MAX = 10
FOOTER_SOCIAL = ('<a href="https://www.facebook.com/1479464831912616" target="_blank" rel="noopener" '
                 'aria-label="DirtSprintCars on Facebook">Facebook</a> &middot; <a href="https://twitter.com/dirtsprintcars" '
                 'target="_blank" rel="noopener" aria-label="DirtSprintCars on X">X</a>')
FOOTER_TEXT = ("DirtSprintCars.com is independent and not affiliated with any series, track, team or driver. "
               "Logos and names visible in photos belong to their owners. ")


def rd(p): return (ROOT / p).read_text(encoding="utf-8")
def wr(p, s): (ROOT / p).write_text(s, encoding="utf-8")
def esc(s): return html.escape(s, quote=True)


def typo(s: str) -> str:
    """Plain text -> house typography (curly quotes, em dash) as HTML entities. Existing &entities; and <tags> pass through."""
    parts = re.split(r"(<[^>]+>|&[#\w]+;)", s)
    out, open_q = [], False
    for p in parts:
        if p.startswith("<") or (p.startswith("&") and p.endswith(";")):
            out.append(p); continue
        res = []
        for i, ch in enumerate(p):
            if ch == '"':
                res.append("&rdquo;" if open_q else "&ldquo;"); open_q = not open_q
            elif ch == "'":
                res.append("&rsquo;")
            else:
                res.append(ch)
        out.append("".join(res).replace(" -- ", " &mdash; ").replace("&", "&amp;").replace("&amp;rsquo;", "&rsquo;")
                   .replace("&amp;ldquo;", "&ldquo;").replace("&amp;rdquo;", "&rdquo;").replace("&amp;mdash;", "&mdash;")
                   .replace("&amp;amp;", "&amp;"))
    return "".join(out)


def date_parts(d: str):
    y, m, dd = map(int, d.split("-")); return y, m, dd

def long_date(d): y, m, dd = date_parts(d); return f"{MON[m-1]} {dd}, {y}"
def short_date(d): y, m, dd = date_parts(d); return f"{MON[m-1][:3]} {dd}"


def img_size(path: Path):
    try:
        from PIL import Image
        with Image.open(path) as im: return im.size
    except Exception:
        return None


# ---------- scaffold: taken from the newest modal story page so it always matches the live site ----------
def story_pages():
    for p in sorted(ROOT.glob("*.html")):
        s = p.read_text(encoding="utf-8")
        m = re.search(r'<article data-date="(\d{4}-\d\d-\d\d)"', s)
        if m: yield p.name, m.group(1), s

def css_hash(s):
    """Hash of the CSS rules, ignoring rule order (some pages list the same rules in a different order)."""
    m = re.search(r"<style>(.*?)</style>", s, re.S)
    return hashlib.md5("\n".join(sorted(l.strip() for l in m.group(1).splitlines() if l.strip())).encode()).hexdigest() if m else None

def scaffold():
    pages = list(story_pages())
    if not pages: sys.exit("No story pages found; run from the site root.")
    from collections import Counter
    recent = sorted(pages, key=lambda x: x[1])[-30:]
    modal = Counter(css_hash(s) for _, _, s in recent).most_common(1)[0][0]
    ref = [s for n, d, s in sorted(recent, key=lambda x: x[1], reverse=True) if css_hash(s) == modal][0]
    return re.search(r"<style>.*?</style>", ref, re.S).group(0)


# ---------- story page ----------
def build_page(sp: dict, style: str) -> str:
    slug, title, date = sp["slug"], sp["title"], sp["date"]
    t, dek = typo(title), typo(sp["dek"])
    img = sp.get("image")
    url = f"https://dirtsprintcars.com/{slug}.html"
    metas = [f'<meta name="description" content="{esc_attr(dek)}">', '<meta property="og:type" content="article">',
             f'<meta property="og:title" content="{esc_attr(t)}">', f'<meta property="og:description" content="{esc_attr(dek)}">',
             f'<meta property="og:url" content="{url}">']
    if img:
        metas += [f'<meta name="twitter:image" content="https://dirtsprintcars.com/{img["file"]}">',
                  f'<meta property="og:image" content="https://dirtsprintcars.com/{img["file"]}">']
    metas += ['<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{esc_attr(t)}">',
              f'<meta name="twitter:description" content="{esc_attr(dek)}">']
    fig = ""
    if img:
        size = img_size(ROOT / img["file"]); wh = f' width="{size[0]}" height="{size[1]}"' if size else ""
        fig = (f'<figure><img src="{img["file"]}" alt="{esc_attr(typo(img["alt"]))}"{wh} loading="eager">'
               f'<figcaption>Photo: {typo(img["credit"])}</figcaption></figure>\n')
    body = "\n".join(f"<p>{typo(p)}</p>" for p in sp["paragraphs"])
    srcs = "; ".join(src_html(x) for x in sp["sources"])
    photo = f' Photo: {typo(img["credit"])}.' if img and img.get("credit") else ""
    anchor = CATS[sp["category"]][0]
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{t} | DirtSprintCars.com</title>\n'
            + "\n".join(metas) + '\n<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">\n'
            f'{style}\n</head>\n<body>\n<header class="top">\n<div class="wrap">\n'
            f'<a href="index.html" class="logo disp" aria-label="DirtSprintCars.com home">Dirt Sprint Cars</a>\n'
            f'<a href="index.html#{anchor}" class="lbl">&larr; {CATS[sp["category"]][1] if sp["category"] != "wing" else "Wing sprint cars"}</a>\n'
            f'</div>\n</header>\n<main class="wrap">\n<article data-date="{date}">\n'
            f'<span class="lbl tag">{typo(sp["tag"]).replace(" · ", " &middot; ")}</span>\n<h1 class="disp">{t}</h1>\n<p class="dek">{dek}</p>\n'
            f'<div class="meta">Published {long_date(date)} &middot; DirtSprintCars.com</div>\n{fig}<div class="body">\n{body}\n</div>\n'
            f'<div class="src">Sources: {srcs}.{photo}</div>\n<a href="index.html" class="back lbl">&larr; Back to the homepage</a>\n'
            f'</article>\n</main>\n<footer>\n<div class="wrap">{FOOTER_TEXT}{FOOTER_SOCIAL}</div>\n</footer>\n'
            f'<script src="to-top.js" defer></script>\n</body>\n</html>\n')

def esc_attr(s): return s.replace("&amp;", "&").replace('"', "&quot;") if "&" not in s else s.replace('"', "&quot;")

def src_html(x):
    if isinstance(x, str): return typo(x)
    if not x.get("url"): return typo(x["text"])
    return f'<a href="{esc(x["url"])}" rel="noopener">{typo(x["text"])}</a>'


# ---------- index / archive ----------
def card_html(slug, sp):
    ph = ""
    if sp.get("image"): ph = f'<span class="ph"><img src="{sp["image"]["file"]}" alt="{esc_attr(typo(sp["image"]["alt"]))}"></span>\n'
    summary = typo(sp.get("card_summary") or sp["dek"]); src = sp.get("card_sources", "")
    tail = f" Sources: {typo(src)}." if src else ""
    return (f'<a href="{slug}.html" class="card" data-date="{sp["date"]}">\n{ph}<span class="lbl red">{typo(sp["tag"]).replace(" · ", " &middot; ")}</span>\n'
            f'<h3 class="disp">{typo(sp["title"])}</h3>\n<p>{summary}{tail}</p>\n<span class="date">{long_date(sp["date"])}</span>\n</a>\n')

def hero_to_card(s):
    m = re.search(r'<a href="([^"]+)" class="hero">\s*<img src="([^"]+)" alt="([^"]*)">.*?<span class="lbl tag">(.*?)</span>\s*<h1 class="disp">(.*?)</h1>\s*<p>(.*?)</p>', s, re.S)
    if not m: sys.exit("Could not read the current hero block.")
    href, src, alt, tag, h1, p = m.groups()
    page = rd(href); dm = re.search(r'<article data-date="([^"]+)"', page); d = dm.group(1)
    return href, (f'<a href="{href}" class="card" data-date="{d}">\n<span class="ph"><img src="{src}" alt="{alt}"></span>\n'
                  f'<span class="lbl red">{tag.replace(" · ", " &middot; ")}</span>\n<h3 class="disp">{h1}</h3>\n<p>{p}</p>\n'
                  f'<span class="date">{long_date(d)}</span>\n</a>\n')

def update_index(sp, top):
    s = rd("index.html"); slug = sp["slug"]
    if f'href="{slug}.html"' in s: sys.exit(f"{slug} is already on the homepage; refusing to add twice.")
    if top:
        old_href, old_card = hero_to_card(s)
        img = sp.get("image") or sys.exit("A top story needs an image.")
        hero = (f'<a href="{slug}.html" class="hero">\n<img src="{img["file"]}" alt="{esc_attr(typo(img["alt"]))}">\n<div class="shade"></div>\n<div class="copy">\n'
                f'<span class="lbl tag">{typo(sp["tag"])}</span>\n<h1 class="disp">{typo(sp["title"])}</h1>\n<p>{typo(sp.get("card_summary") or sp["dek"])}'
                f'{(" Source: " + typo(sp["card_sources"]) + ".") if sp.get("card_sources") else ""}</p>\n<span class="lbl red">Read the story →</span>\n</div>\n</a>\n'
                f'<p class="note" style="margin-top:8px">Photo: {typo(img["credit"])}</p>')
        s, n = re.subn(r'<a href="[^"]+" class="hero">.*?</a>\n<p class="note" style="margin-top:8px">.*?</p>', lambda m: hero, s, count=1, flags=re.S)
        if n != 1: sys.exit("Could not replace the hero block.")
        new_card = old_card
    else:
        new_card = card_html(slug, sp)
    a = s.index("<!-- NEWS FLOW"); a = s.index("-->", a) + 4
    nd = re.search(r'data-date="([^"]+)"', new_card).group(1)
    b0 = s.index('<p class="note" id="news-window">')
    pos = s.rindex("</div>", a, b0)            # end of the card grid
    for m in re.finditer(r'<a href="[^"]+" class="card" data-date="([^"]+)">', s[a:b0]):
        if m.group(1) <= nd: pos = a + m.start(); break   # newest first; a new item goes above older ones
    s = s[:pos] + new_card + s[pos:]
    # trim Latest to the 10 newest
    b = s.index('<p class="note" id="news-window">'); blk = s[a:b]
    cards = re.findall(r'<a href="[^"]+" class="card" data-date="[^"]+">.*?</a>\n', blk, re.S)
    arch = rd("archive.html")
    for c in cards[LATEST_MAX:]:
        h = re.search(r'href="([^"]+)"', c).group(1)
        if h not in arch: print(f"WARNING: {h} left Latest but is not in archive.html; add it.")
        blk = blk.replace(c, "")
    s = s[:a] + blk + s[b:]
    # category list
    anchor = CATS[sp["category"]][0]
    j = s.index(f'id="{anchor}"'); u = s.index('<ul class="list">', j) + len('<ul class="list">\n')
    li = f'<li data-date="{sp["date"]}"><a href="{slug}.html">{short_date(sp["date"])}: {typo(sp.get("list_title") or sp["title"])}</a></li>\n'
    s = s[:u] + li + s[u:]
    e = s.index("</ul>", u); items = re.findall(r"<li data-date=.*?</li>\n", s[u:e], re.S)
    for it in items[LIST_MAX[anchor]:]: s = s.replace(it, "", 1)
    s = re.sub(r'(<time id="site-updated" datetime=")([^"]+)(">)[^<]*(</time>)',
               lambda m: m.group(1) + max(m.group(2), sp["date"]) + m.group(3) + long_date(max(m.group(2), sp["date"])).replace(f"{MON[date_parts(max(m.group(2), sp['date']))[1]-1]}", MON[date_parts(max(m.group(2), sp['date']))[1]-1][:3]) + m.group(4), s, count=1)
    wr("index.html", s)

def update_archive(sp):
    a = rd("archive.html"); slug = sp["slug"]; y, m, _ = date_parts(sp["date"]); key = f"{y}-{m:02d}"
    src = typo(sp.get("archive_sources") or sp.get("card_sources") or "")
    li = (f'<li data-date="{sp["date"]}" data-href="{slug}.html"><span class="lbl red">{typo(sp["tag"]).replace(" · ", " &middot; ")}</span>'
          f'<a href="{slug}.html">{typo(sp["title"])}</a><span class="when">{long_date(sp["date"])}</span>'
          f'{f"<span class=\"srcnote\">Sources: {src}</span>" if src else ""}</li>\n')
    mark = f'<ul class="alist" data-month="{key}">\n'
    if mark not in a:
        first = re.search(r'<h2 class="disp mo">', a); start = a.index('<div id="archive-news">') + len('<div id="archive-news">\n')
        a = a[:start] + f'<h2 class="disp mo">{MON[m-1]} {y}</h2>\n{mark}</ul>\n' + a[start:]
    i = a.index(mark) + len(mark); e = a.index("</ul>", i)
    lis = list(re.finditer(r'<li data-date="([^"]+)"', a[i:e])); pos = e - i
    for x in lis:
        if x.group(1) <= sp["date"]: pos = x.start(); break
    a = a[:i + pos] + li + a[i + pos:]
    wr("archive.html", a)


def cmd_new(spec_path, top):
    sp = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    for k in ("slug", "title", "tag", "dek", "date", "paragraphs", "sources", "category"):
        if k not in sp: sys.exit(f"Spec is missing '{k}'")
    if sp["category"] not in CATS: sys.exit("category must be one of: " + ", ".join(CATS))
    if sp.get("image") and not (ROOT / sp["image"]["file"]).exists(): sys.exit(f"Image not found: {sp['image']['file']}")
    if (ROOT / f"{sp['slug']}.html").exists(): sys.exit("That story page already exists.")
    wr(f"{sp['slug']}.html", build_page(sp, scaffold()))
    update_index(sp, top); update_archive(sp)
    subprocess.run([sys.executable, str(ROOT / "build_search_index.py")], cwd=ROOT, check=True)
    print(f"Created {sp['slug']}.html and updated index.html, archive.html, search-index.json.\nNow run: python3 story_tool.py check")


# ---------- check ----------
def changed_files():
    """Files that differ from origin/main (or are untracked). Empty if git is unavailable."""
    out = set()
    for cmd in (["git", "status", "--porcelain"], ["git", "diff", "--name-only", "origin/main"]):
        try:
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout
        except Exception:
            continue
        for line in r.splitlines():
            out.add(line[3:].strip() if cmd[1] == "status" else line.strip())
    return out


def cmd_check(check_all=False):
    errs, warns = [], []
    pages = list(story_pages()); chg = changed_files()
    if not check_all:
        newest_pages = {n for n, _, _ in sorted(pages, key=lambda x: x[1])[-3:]}
        target = chg | newest_pages
    else:
        target = None
    style = scaffold(); sh = css_hash(style)
    for name, d, s in pages:
        if d < "2026-11-01" or (target is not None and name not in target): continue
        if css_hash(s) != sh: errs.append(f"{name}: CSS block differs from the house style")
        for need, msg in [('<script src="to-top.js" defer></script>', "missing to-top.js"), ("facebook.com/1479464831912616", "footer social links missing"),
                          ('property="og:type"', "missing og:type"), ('property="og:url"', "missing og:url"), ('name="twitter:title"', "missing twitter:title"),
                          ('class="back lbl"', "missing back link"), ('<div class="src">Source', "missing Source(s) line"), ('<div class="meta">Published', "missing Published line")]:
            if need not in s: errs.append(f"{name}: {msg}")
        if "<figure>" in s:
            if not re.search(r"<figure><img[^>]*width=\"\d+\" height=\"\d+\"", s): errs.append(f"{name}: figure image missing width/height")
            if 'og:image' not in s: errs.append(f"{name}: has a photo but no og:image")
        if re.search(r"https?://[^\"' ]+\.(jpg|jpeg|png)", re.sub(r'<meta[^>]+>', '', s)): errs.append(f"{name}: hotlinked image (use a local file in images/)")
    # local links and images
    for p in ROOT.glob("*.html"):
        for ref in re.findall(r'(?:href|src)="([^"#?:]+\.(?:html|jpg|jpeg|png|js|css|json))"', p.read_text(encoding="utf-8")):
            if not (ROOT / ref.lstrip("/")).exists(): errs.append(f"{p.name}: broken local reference {ref}")
    s = rd("index.html")
    hero = re.search(r'<a href="([^"]+)" class="hero">', s); hero = hero.group(1) if hero else None
    a = s.index("<!-- NEWS FLOW"); b = s.index('<p class="note" id="news-window">')
    cards = re.findall(r'<a href="([^"]+)" class="card" data-date="([^"]+)">', s[a:b])
    if len(cards) > LATEST_MAX: errs.append(f"index: Latest has {len(cards)} cards (max {LATEST_MAX})")
    if hero and hero in [c[0] for c in cards]: errs.append("index: the top story also appears in Latest")
    if [c[1] for c in cards] != sorted([c[1] for c in cards], reverse=True): errs.append("index: Latest is not newest first")
    arch = rd("archive.html")
    for h in [hero] + [c[0] for c in cards]:
        if h and h not in arch: errs.append(f"archive: {h} is on the homepage but not in the archive")
    for k, mx in LIST_MAX.items():
        j = s.index(f'id="{k}"'); e = s.index("</ul>", j); li = re.findall(r'<li data-date="([^"]+)"><a href="([^"]+)"', s[j:e])
        if len(li) > mx: errs.append(f"index: {k} list has {len(li)} items (max {mx})")
        if [x[0] for x in li] != sorted([x[0] for x in li], reverse=True): errs.append(f"index: {k} list is not newest first")
        for _, h in li:
            if not (ROOT / h).exists(): errs.append(f"index: {k} list links to missing {h}")
    upd = re.search(r'id="site-updated" datetime="([^"]+)"', s)
    newest = max(d for _, d, _ in pages)
    if upd and upd.group(1) < newest: errs.append(f"index: Updated date {upd.group(1)} is older than newest story {newest}")
    idx = json.loads(rd("search-index.json")); urls = {x["url"] for x in idx}
    for name, d, _ in pages:
        if name not in urls: warns.append(f"search-index.json: {name} missing (run build_search_index.py)")
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print(f"\n{len(errs)} errors, {len(warns)} warnings across {len(pages)} story pages.")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["check"]: cmd_check("--all" in a)
    elif a[:1] == ["new"] and len(a) >= 2: cmd_new(a[1], "--top" in a)
    else: print(__doc__)
