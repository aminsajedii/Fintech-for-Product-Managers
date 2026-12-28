#!/usr/bin/env python3
"""Build the static site in site/ from the lessons file, extras.md and roadmap.md.  Usage: python3 build.py

Set the public address in site.json ("url") or with SITE_URL=https://example.com python3 build.py
Preview locally with: python3 build.py --serve   (lesson URLs are folders, so they need a web server)

Only the lesson, questions, model answers, glossary and key points are published. Everything else in
the markdown (learner profile, scores, replies, feedback) stays out of the HTML.
"""
import html
import hashlib
import json
import os
import re
import shutil
import sys
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = Path(os.environ.get("LESSONS_FILE") or Path.home() / "OpenBot/Agents/agent-6f36eafe-7e4c-4766-a6db-b77c0a026ee4/fintech-lessons.md")
EXTRAS = ROOT / "extras.md"
ROADMAP = ROOT / "roadmap.md"
ABOUT = ROOT / "about.md"
PREPARED = ROOT / "prepared.md"
SRC = ROOT / "src"
SITE = ROOT / "site"
CONFIG = ROOT / "site.json"


TODAY = __import__("datetime").date.today().isoformat()


def fail(message):
    sys.exit(f"Build failed: {message}")


def inline(text):
    text = html.escape(text.strip())
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


def to_html(block):
    """Paragraphs plus nested bullet / numbered lists."""
    out, stack = [], []  # stack of (indent, tag)

    def close(indent=-1):
        while stack and stack[-1][0] > indent:
            out.append(f"</li></{stack.pop()[1]}>")

    rows = []

    def table():
        if not rows:
            return
        cells = [[inline(c) for c in r.strip().strip("|").split("|")] for r in rows if not re.fullmatch(r"[|\s:-]+", r.strip())]
        head = "".join(f"<th>{c}</th>" for c in cells[0])
        body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in cells[1:])
        out.append(f'<div class="table"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        rows.clear()

    for line in block.splitlines():
        if line.strip().startswith("|"):
            close()
            rows.append(line)
            continue
        table()
        if not line.strip() or line.strip() == "---":
            continue
        item = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if not item:
            close()
            out.append(f"<p>{inline(line)}</p>")
            continue
        indent, tag = len(item[1]), "ol" if item[2][0].isdigit() else "ul"
        close(indent)
        if stack and stack[-1][0] == indent:
            out.append("</li><li>")
        else:
            stack.append((indent, tag))
            out.append(f"<{tag}><li>")
        out.append(inline(item[3]))
    close()
    table()
    return "".join(out)


def numbered(block, where):
    items = [m.strip() for m in re.split(r"(?m)^\d+\.\s+", block.strip().removesuffix("---"))[1:]]
    if not items:
        fail(f"{where} has no numbered items")
    return items


def split_sections(body):
    chunks = re.split(r"(?m)^### +(.+)$", body)
    return chunks[0], {name.strip().lower(): text for name, text in zip(chunks[1::2], chunks[2::2])}


def parse_extras(markdown):
    parts = re.split(r"(?m)^## Day (\d+).*$", markdown)
    return {int(n): split_sections(body)[1] for n, body in zip(parts[1::2], parts[2::2])}


def parse(markdown, extras):
    parts = re.split(r"(?m)^## Day (\d+):\s*(.+)$", markdown)
    days = []
    for number, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        where = f"Day {number}"
        head, sections = split_sections(body)
        sections = {**extras.get(int(number), {}), **sections}

        def field(name, pattern=r"(.+)"):
            match = re.search(rf"(?m)^\*\*{name}:\*\*\s*{pattern}", head)
            if not match:
                fail(f"{where} is missing **{name}:**")
            return match[1].strip()

        for name in ("lesson summary", "questions", "model answers"):
            if name not in sections:
                fail(f"{where} is missing the '### {name}' section")
        questions = numbered(sections["questions"], f"{where} questions")
        answers = numbered(sections["model answers"], f"{where} model answers")
        if len(questions) != len(answers):
            fail(f"{where} has {len(questions)} questions but {len(answers)} model answers")

        points = [[] for _ in questions]
        if "key points" in sections:
            points = [[inline(p) for p in row.split("|")] for row in numbered(sections["key points"], f"{where} key points")]
            if len(points) != len(questions):
                fail(f"{where} has {len(questions)} questions but {len(points)} key point rows")
        else:
            print(f"Note: {where} has no '### Key points' section")
        terms = re.findall(r"(?m)^- \*\*(.+?):\*\*\s*(.+)$", sections.get("glossary", ""))
        if not terms:
            print(f"Note: {where} has no glossary terms")

        week = re.match(r"(\d+)\s*(?:\((.+)\))?,?\s*(.*)", field("Week"))
        if not week:
            fail(f"{where} has an unreadable **Week:** line")
        days.append({
            "day": int(number),
            "title": title.strip(),
            "date": min(field("Date", r"(\d{4}-\d{2}-\d{2})"), TODAY),   # never publish a future date
            "week": int(week[1]),
            "theme": (week[2] or week[3]).strip(),
            "takeaway": inline(field("Takeaway")),
            "lesson": to_html(sections["lesson summary"]),
            "qa": [{"q": to_html(q), "a": to_html(a), "points": p} for q, a, p in zip(questions, answers, points)],
            "terms": [{"term": t.strip(), "def": inline(d)} for t, d in terms],
        })
    if not days:
        fail("no '## Day N: title' headings found")
    numbers = [d["day"] for d in days]
    if len(numbers) != len(set(numbers)):
        fail("two days share the same number")
    return sorted(days, key=lambda d: d["day"])


def parse_roadmap(markdown):
    weeks = [{"week": int(n), "theme": t.strip(), "topics": x.strip()}
             for n, t, x in re.findall(r"(?m)^(\d+)\.\s+\*\*(.+?):\*\*\s*(.+)$", markdown)]
    if not weeks:
        fail("roadmap.md has no '1. **Theme:** topics' lines")
    return weeks


def embed(value):
    return json.dumps(value, ensure_ascii=False).replace("</", "<\\/")


# ---------- helpers ----------

E = html.escape


def plain(text):
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def trim(text, limit=158):
    if len(text) <= limit:
        return text
    return text[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:.") + "…"


def slugify(text):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower())).strip("-")


def load_config():
    cfg = {"url": "", "name": "Fintech for PMs", "author": "", "linkedin": "", "locale": "en_GB", "google_site_verification": ""}
    if CONFIG.exists():
        cfg.update(json.loads(CONFIG.read_text(encoding="utf-8")))
    cfg["url"] = (os.environ.get("SITE_URL") or cfg["url"]).rstrip("/")
    return cfg


def digest(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]


# ---------- shared page parts (mirrors what src/app.js draws, so the page is readable without JavaScript) ----------

def tabs(root, current, latest):
    def a(href, label, on):
        return f'<a href="{href}"{" aria-current=\"page\"" if on else ""}>{label}</a>'
    return "".join([
        a(root or "#map", "12-week map", current == "home"),
        a(root + latest["url"], "Lessons", current == "lesson"),
        a(root + "flashcards/", "Flashcards", current == "flashcards"),
        a(root + "glossary/", "Glossary", current == "glossary"),
        a(root + "#interview", "Interview mode", False),
        a(root + "about/", "About", current == "about"),
    ])


def rail(root, days, current_day=None):
    out, week = [], None
    for d in days:
        if d["week"] != week:
            week = d["week"]
            out.append(f'<div class="group">Week {week}: {E(d["theme"])}</div>')
        on = ' aria-current="page"' if d is current_day else ""
        out.append(f'<a href="{root}{d["url"]}"{on}><span class="n">{d["day"]}</span><span class="t">{E(d["title"])}</span></a>')
    return "".join(out)


def pager(root, days, d):
    i = days.index(d)
    links = []
    if i > 0:
        p = days[i - 1]
        links.append(f'<a class="prev" href="{root}{p["url"]}"><span class="small">Previous lesson</span>Day {p["day"]}: {E(p["title"])}</a>')
    if i < len(days) - 1:
        n = days[i + 1]
        links.append(f'<a class="next" href="{root}{n["url"]}"><span class="small">Next lesson</span>Day {n["day"]}: {E(n["title"])}</a>')
    return f'<nav class="pager" aria-label="More lessons">{"".join(links)}</nav>' if links else ""


def home_main(root, weeks, days):
    out = ['<h1>Fintech for product managers</h1>',
           f'<p class="lead">{HOME_LEAD}</p>']
    for w in weeks:
        mine = [d for d in days if d["week"] == w["week"]]
        lessons = "".join(f'<li><a href="{root}{d["url"]}">Day {d["day"]}: {E(d["title"])}</a></li>' for d in mine)
        body = f'<h3>{E(w["theme"])}</h3><p class="small">{E(w["topics"])}</p>'
        body += f'<ul class="small">{lessons}</ul>' if mine else '<p class="small">Not published yet</p>'
        out.append(f'<section class="week{" live" if mine else ""}"><div class="q-num" aria-label="Week {w["week"]}">{w["week"]}</div><div>{body}</div></section>')
    return "".join(out)


def lesson_main(root, days, d):
    out = ['<noscript><p class="small">Turn on JavaScript to type your answers and track progress. The lesson and model answers work without it.</p></noscript>',
           "<article>",
           f'<p class="kicker">Day {d["day"]}, week {d["week"]}: {E(d["theme"])}</p>',
           f'<h1>{E(d["title"])}</h1>',
           f'<p class="take"><span>{d["takeaway"]}</span></p>',
           f'<div class="prose">{d["lesson"]}</div>',
           "<h2>Check yourself</h2>",
           '<p class="lead" style="margin-top:0">Answer in your own words before you look at the model answer.</p>']
    for i, x in enumerate(d["qa"], 1):
        out.append(f'<section class="q"><div class="q-num" aria-label="Question {i}">{i}</div><div class="q-body">'
                   f'<div class="q-text">{x["q"]}</div>'
                   f'<details class="static"><summary>Show model answer</summary><div class="answer"><h3>Model answer</h3>{x["a"]}</div></details>'
                   "</div></section>")
    out.append("</article>")
    out.append(pager(root, days, d))
    return "".join(out)


def glossary_main(root, terms):
    rows = "".join(f'<div><dt>{E(t["term"])}</dt><dd>{t["def"]}</dd><a class="small" href="{root}{t["d"]["url"]}">Day {t["d"]["day"]}</a></div>'
                   for t in sorted(terms, key=lambda t: t["term"].lower()))
    return f'<h1>Glossary</h1><p class="lead">{GLOSSARY_LEAD}</p><dl class="terms">{rows}</dl>'


def flashcards_main(root):
    return (f'<h1>Flashcards</h1><p class="lead">{FLASHCARDS_LEAD}</p>'
            f'<noscript><p>Flashcards need JavaScript. The same terms are listed with their definitions in the <a href="{root}glossary/">glossary</a>.</p></noscript>')


def footer(cfg, root):
    if not cfg["author"]:
        return ""
    who = f'<a href="{root}about/">{E(cfg["author"])}</a>'
    link = f' · <a href="{E(cfg["linkedin"])}" target="_blank" rel="me noopener noreferrer">LinkedIn</a>' if cfg["linkedin"] else ""
    return f'<footer class="site-footer"><p>Created by {who}{link}</p></footer>'


def about_main(cfg, text):
    button = (f'<p><a class="link-btn" href="{E(cfg["linkedin"])}" target="_blank" rel="me noopener noreferrer">Connect on LinkedIn</a></p>'
              if cfg["linkedin"] else "")
    return f'<div class="about"><h1>About {E(cfg["author"])}</h1>{to_html(text)}{button}</div>'


HOME_LEAD = "A 12-week course in plain English. Read one lesson a day, answer the questions, then check yourself. Weeks open up as their lessons are published."
GLOSSARY_LEAD = "Every term from the lessons so far."
FLASHCARDS_LEAD = "Say the definition out loud, then flip the card. Cards you miss come back the next day."


# ---------- <head>: title, description, canonical, social cards, structured data ----------

def head(cfg, *, root, title, desc, path, kind, ld, published=None, section=None):
    base = cfg["url"]
    absolute = lambda p: f"{base}/{p}" if base else None
    page_url, image = absolute(path), absolute("assets/og.png")
    meta = [f"<title>{E(title)}</title>",
            f'<meta name="description" content="{E(desc)}">',
            '<meta name="robots" content="index, follow, max-image-preview:large">',
            '<meta name="theme-color" content="#f5f6fb" media="(prefers-color-scheme: light)">',
            '<meta name="theme-color" content="#0b0f2e" media="(prefers-color-scheme: dark)">',
            f'<link rel="icon" type="image/svg+xml" href="{root}assets/favicon.svg">']
    if page_url:
        meta.append(f'<link rel="canonical" href="{page_url}">')
    if cfg["google_site_verification"]:
        meta.append(f'<meta name="google-site-verification" content="{E(cfg["google_site_verification"])}">')
    og = [("og:type", kind), ("og:site_name", cfg["name"]), ("og:locale", cfg["locale"]),
          ("og:title", title), ("og:description", desc)]
    if page_url:
        og.append(("og:url", page_url))
    if image:
        og += [("og:image", image), ("og:image:width", "1200"), ("og:image:height", "630"),
               ("og:image:alt", "Fintech for product managers: a 12-week course")]
    if published:
        og += [("article:published_time", published), ("article:section", section)]
    meta += [f'<meta property="{k}" content="{E(v)}">' for k, v in og]
    meta += ['<meta name="twitter:card" content="summary_large_image">',
             f'<meta name="twitter:title" content="{E(title)}">',
             f'<meta name="twitter:description" content="{E(desc)}">']
    if image:
        meta.append(f'<meta name="twitter:image" content="{image}">')
    for font in ("bricolage-grotesque", "instrument-sans"):
        meta.append(f'<link rel="preload" href="{root}assets/fonts/{font}.woff2" as="font" type="font/woff2" crossorigin>')
    graph = [strip_none(node) for node in ld]
    meta.append(f'<script type="application/ld+json">{embed({"@context": "https://schema.org", "@graph": graph})}</script>')
    return "\n".join(meta)


def strip_none(node):
    if isinstance(node, dict):
        return {k: strip_none(v) for k, v in node.items() if v is not None}
    if isinstance(node, list):
        return [strip_none(v) for v in node]
    return node


def breadcrumbs(cfg, crumbs):
    ab = lambda p: f"{cfg['url']}/{p}" if cfg["url"] else None
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": name, "item": ab(path)} for i, (name, path) in enumerate(crumbs, 1)]}


# ---------- build ----------

def build_site(cfg, days, weeks):
    for d in days:
        d["slug"] = f"day-{d['day']}-{slugify(d['title'])}"
        d["url"] = f"lessons/{d['slug']}/"
    latest = days[-1]
    terms = list({t["term"].lower(): {**t, "d": d} for d in days for t in d["terms"]}.values())
    base, name = cfg["url"], cfg["name"]
    ab = lambda p: f"{base}/{p}" if base else None
    author = ({"@type": "Person", "name": cfg["author"], "url": ab("about/"), "sameAs": [cfg["linkedin"]] if cfg["linkedin"] else None}
              if cfg["author"] else None)

    if SITE.exists():
        if SITE.resolve() != ROOT / "site":
            fail("refusing to delete an unexpected folder")
        shutil.rmtree(SITE)
    (SITE / "assets").mkdir(parents=True)
    shutil.copytree(SRC / "fonts", SITE / "assets" / "fonts")
    shutil.copy(SRC / "favicon.svg", SITE / "assets" / "favicon.svg")
    if (SRC / "og.png").exists():
        shutil.copy(SRC / "og.png", SITE / "assets" / "og.png")
    else:
        print("Note: src/og.png is missing, so social cards will have no image")
    css = (SRC / "fonts.css").read_text(encoding="utf-8") + (SRC / "style.css").read_text(encoding="utf-8")
    data = f"const WEEKS = {embed(weeks)};\nconst DAYS = {embed(days)};\n"
    app = (SRC / "app.js").read_text(encoding="utf-8")
    (SITE / "assets" / "style.css").write_text(css, encoding="utf-8")
    (SITE / "assets" / "data.js").write_text(data, encoding="utf-8")
    (SITE / "assets" / "app.js").write_text(app, encoding="utf-8")
    versions = {"__CSSV__": digest(css), "__DATAV__": digest(data), "__JSV__": digest(app)}
    shell = (SRC / "page.html").read_text(encoding="utf-8")

    def write(path, *, root, page, current, current_day, hd, main):
        text = (shell.replace("__HEAD__", hd).replace("__TABS__", tabs(root, current, latest))
                .replace("__RAIL__", rail(root, days, current_day)).replace("__MAIN__", main)
                .replace("__BOOT__", embed({"page": page, "root": root})).replace("__HOME__", root or "./")
                .replace("__FOOTER__", footer(cfg, root)))
        for key, value in versions.items():
            text = text.replace(key, value)
        text = text.replace("__ROOT__", root)
        out = SITE / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")

    home_desc = trim(f"A {len(weeks)}-week fintech course for product managers: one lesson a day, with quizzes, flashcards and interview practice. "
                     f"Starts with {weeks[0]['theme'][0].lower() + weeks[0]['theme'][1:]}.")
    home_title = f"Fintech for product managers: a {len(weeks)}-week course"
    items = [{"@type": "ListItem", "position": i, "name": d["title"], "url": ab(d["url"])} for i, d in enumerate(days, 1)]
    write("", root="", page="home", current="home", current_day=None, main=home_main("", weeks, days),
          hd=head(cfg, root="", title=home_title, desc=home_desc, path="", kind="website", ld=[
              {"@type": "WebSite", "name": name, "url": ab(""), "description": home_desc, "inLanguage": "en-GB"},
              {"@type": "ItemList", "name": "Lessons", "itemListElement": items}]))

    for d in days:
        root = "../../"
        suffix = f" | {name}"
        title = d["title"] + (suffix if len(d["title"]) + len(suffix) <= 62 else "")
        desc = trim(plain(d["takeaway"]))
        write(d["url"], root=root, page=f"day-{d['day']}", current="lesson", current_day=d, main=lesson_main(root, days, d),
              hd=head(cfg, root=root, title=title, desc=desc, path=d["url"], kind="article", published=d["date"], section=d["theme"], ld=[
                  {"@type": "Article", "headline": d["title"], "description": desc, "datePublished": d["date"], "dateModified": d["date"],
                   "inLanguage": "en-GB", "isAccessibleForFree": True, "articleSection": d["theme"],
                   "keywords": ", ".join(t["term"] for t in d["terms"]) or None, "author": author,
                   "mainEntityOfPage": ab(d["url"]), "image": ab("assets/og.png")},
                  breadcrumbs(cfg, [(name, ""), (d["title"], d["url"])])]))

    some = [t["term"] for t in sorted(terms, key=lambda t: t["term"].lower())][:3]
    g_desc = trim(f"Plain-English definitions of {len(terms)} fintech terms for product managers, including {', '.join(some[:-1])} and {some[-1]}.")
    write("glossary", root="../", page="glossary", current="glossary", current_day=None, main=glossary_main("../", terms),
          hd=head(cfg, root="../", title=f"Fintech glossary for product managers | {name}", desc=g_desc, path="glossary/", kind="website", ld=[
              {"@type": "DefinedTermSet", "name": "Fintech glossary", "url": ab("glossary/"), "inLanguage": "en-GB",
               "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t["term"], "description": plain(t["def"])} for t in terms]},
              breadcrumbs(cfg, [(name, ""), ("Glossary", "glossary/")])]))

    f_desc = trim(f"Fintech flashcards for product managers: {len(terms)} terms to say out loud, flip and revisit until they stick.")
    write("flashcards", root="../", page="flashcards", current="flashcards", current_day=None, main=flashcards_main("../"),
          hd=head(cfg, root="../", title=f"Fintech flashcards for product managers | {name}", desc=f_desc, path="flashcards/", kind="website", ld=[
              {"@type": "WebPage", "name": "Fintech flashcards", "url": ab("flashcards/"), "description": f_desc, "inLanguage": "en-GB"},
              breadcrumbs(cfg, [(name, ""), ("Flashcards", "flashcards/")])]))

    if cfg["author"] and ABOUT.exists():
        text = ABOUT.read_text(encoding="utf-8").strip()
        about_desc = trim(plain(to_html(text.split("\n\n")[0])) + " Creator of " + name + ".")
        write("about", root="../", page="about", current="about", current_day=None, main=about_main(cfg, text),
              hd=head(cfg, root="../", title=f"About {cfg['author']} | {name}", desc=about_desc, path="about/", kind="profile", ld=[
                  {"@type": "AboutPage", "name": f"About {cfg['author']}", "url": ab("about/"), "inLanguage": "en-GB",
                   "mainEntity": {"@type": "Person", "name": cfg["author"], "url": ab("about/"),
                                  "sameAs": [cfg["linkedin"]] if cfg["linkedin"] else None}},
                  breadcrumbs(cfg, [(name, ""), ("About", "about/")])]))

    (SITE / "404.html").write_text(
        '<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Page not found</title><meta name="robots" content="noindex"></head>'
        '<body style="font:18px/1.6 system-ui,sans-serif;max-width:32rem;margin:15vh auto;padding:0 1rem">'
        "<h1>Page not found</h1><p>That page does not exist. Try the "
        f'<a href="{base or ""}/">course home page</a> or the <a href="{base or ""}/{latest["url"]}">latest lesson</a>.</p></body></html>', encoding="utf-8")

    robots = "User-agent: *\nAllow: /\n" + (f"\nSitemap: {base}/sitemap.xml\n" if base else "")
    (SITE / "robots.txt").write_text(robots, encoding="utf-8")
    if base:
        urls = [("", max(d["date"] for d in days)), ("glossary/", max(d["date"] for d in days)), ("flashcards/", max(d["date"] for d in days))] + ([("about/", max(d["date"] for d in days))] if cfg["author"] else []) + [(d["url"], d["date"]) for d in days]
        entries = "".join(f"  <url><loc>{base}/{p}</loc><lastmod>{m}</lastmod></url>\n" for p, m in urls)
        (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + "</urlset>\n", encoding="utf-8")
    else:
        print('Warning: no public address set. Add "url" to site.json to get canonical links, social cards and sitemap.xml.')


def main():
    if not SOURCE.exists():
        fail(f"lessons file not found: {SOURCE}")
    extras = parse_extras(EXTRAS.read_text(encoding="utf-8"))
    days = parse(SOURCE.read_text(encoding="utf-8"), extras)
    if PREPARED.exists():
        have = {d["day"] for d in days}
        days += [d for d in parse(PREPARED.read_text(encoding="utf-8"), extras) if d["day"] not in have]
        days.sort(key=lambda d: d["day"])
    weeks = parse_roadmap(ROADMAP.read_text(encoding="utf-8"))
    build_site(load_config(), days, weeks)
    print(f"Built site/: {len(days)} lesson page(s), {sum(len(d['qa']) for d in days)} question(s)")
    if "--serve" in sys.argv:
        server = ThreadingHTTPServer(("127.0.0.1", 8000), partial(SimpleHTTPRequestHandler, directory=str(SITE)))
        print("Preview at http://localhost:8000  (Ctrl+C to stop)")
        webbrowser.open("http://localhost:8000")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
