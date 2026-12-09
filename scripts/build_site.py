#!/usr/bin/env python3
"""Build the Infrenic Keel Skills website (GitHub Pages) from every SKILL.md.

Standard library only. Run from the repo root:
    python3 scripts/build_site.py [output_dir]   # default: _site
"""
import datetime, html, json, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site"
SITE = "https://infrenic.github.io/keel-skills"
REPO = "https://github.com/infrenic/keel-skills"
BRAND = "Infrenic Keel Skills"
INSTALL = "npx skills add infrenic/keel-skills"
TODAY = datetime.date.today().isoformat()
esc = html.escape


# ---------- minimal Markdown to HTML ----------

def inline(text, base):
    codes = []

    def keep(m):
        codes.append(f"<code>{esc(m.group(1), quote=False)}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep, text)
    text = esc(text, quote=False)

    def link(m):
        label, url = m.group(1), m.group(2)
        if not re.match(r"[a-z]+:|#|/", url):
            url = f"{base}/{url}"
        ext = "" if url.startswith(SITE) or url.startswith("#") else ' rel="noopener"'
        return f'<a href="{esc(url)}"{ext}>{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"(?<![\w\"=/])(https?://[^\s<)]+[^\s<).,;:])", r'<a href="\1" rel="noopener">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<em>\1</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", text).lower()).strip("-")


def render_list(lines, base):
    """lines: list of (indent, raw_line) for one list block."""
    out, stack, blank = [], [], False  # stack of (indent, tag)
    for indent, line in lines:
        if not line.strip():
            blank = True
            continue
        m = re.match(r"\s*([-*+]|\d+[.)])\s+(.*)", line)
        if not m:  # continuation line: belongs to the deepest item it is indented under
            while len(stack) > 1 and indent <= stack[-1][0]:
                out.append(f"</{stack.pop()[1]}></li>")
            text = inline(line.strip(), base)
            if out:
                out[-1] = out[-1][:-5] + (f"<p>{text}</p>" if blank else " " + text) + "</li>"
            blank = False
            continue
        blank = False
        tag = "ol" if m.group(1)[0].isdigit() else "ul"
        while stack and indent < stack[-1][0]:
            out.append(f"</{stack.pop()[1]}></li>")
        if not stack or indent > stack[-1][0]:
            if stack and out and out[-1].endswith("</li>"):
                out[-1] = out[-1][:-5]
            out.append(f"<{tag}>")
            stack.append((indent, tag))
        out.append(f"<li>{inline(m.group(2), base)}</li>")
    while stack:
        out.append(f"</{stack.pop()[1]}>" + ("</li>" if stack else ""))
    return "\n".join(out)


def markdown(md, base, shift=0):
    lines = md.splitlines()
    out, i, para = [], 0, []

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para), base)}</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            flush()
            lang = s[3:].strip()
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            cls = f' class="language-{esc(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{esc(chr(10).join(lines[i + 1:j]), quote=False)}</code></pre>")
            i = j + 1
            continue
        if not s:
            flush(); i += 1; continue
        m = re.match(r"(#{1,6})\s+(.*)", s)
        if m:
            flush()
            lvl = min(6, len(m.group(1)) + shift)
            body = inline(m.group(2), base)
            out.append(f'<h{lvl} id="{slug(body)}">{body}</h{lvl}>')
            i += 1; continue
        if re.match(r"^(-{3,}|\*{3,})$", s):
            flush(); out.append("<hr>"); i += 1; continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            flush()
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            rows = ["<table>", "<thead><tr>" + "".join(f"<th>{inline(c, base)}</th>" for c in cells(s)) + "</tr></thead>", "<tbody>"]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append("<tr>" + "".join(f"<td>{inline(c, base)}</td>" for c in cells(lines[i])) + "</tr>")
                i += 1
            out.append('<div class="table">' + "\n".join(rows) + "</tbody></table></div>")
            continue
        if s.startswith(">"):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].lstrip()); i += 1
            out.append(f"<blockquote>{markdown(chr(10).join(quote), base)}</blockquote>")
            continue
        if re.match(r"([-*+]|\d+[.)])\s+", s):
            flush()
            block = []
            while i < len(lines):
                l = lines[i]
                if not l.strip():
                    nxt = lines[i + 1] if i + 1 < len(lines) else ""
                    if re.match(r"\s*([-*+]|\d+[.)])\s+", nxt) or (nxt.startswith("  ") and nxt.strip()):
                        block.append((0, "")); i += 1; continue
                    break
                if l.strip().startswith("```"):
                    break
                if not re.match(r"\s*([-*+]|\d+[.)])\s+", l) and not l.startswith(" ") and block == []:
                    break
                if not re.match(r"\s*([-*+]|\d+[.)])\s+", l) and not l.startswith(" "):
                    break
                block.append((len(l) - len(l.lstrip()), l)); i += 1
            out.append(render_list(block, base))
            continue
        para.append(s); i += 1
    flush()
    return "\n".join(out)


# ---------- read the repo ----------

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm, body = m.group(1), text[m.end():]
    name = re.search(r"^name:\s*(\S+)", fm, re.M).group(1)
    d = re.search(r"^description:\s*>?-?\s*\n?(.*?)(?=^\S)", fm + "\nx:", re.M | re.S)
    return name, " ".join(d.group(1).split()).strip("\"'"), body


def short(text, limit=158):
    text = re.sub(r"`|\*\*|\[([^\]]+)\]\([^)]*\)", lambda m: m.group(1) or "", text)
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:(")
    return cut + "…"


market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
readme = (ROOT / "README.md").read_text()
areas = {m.group(2): m.group(1) for m in re.finditer(r"^### ([^:\n]+): \[`(keel-[a-z-]+)`\]", readme, re.M)}
summaries = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| \[`([a-z0-9-]+)`\]\([^)]*\) \| ([^|]+)\|", readme, re.M)}

plugins = []
for p in market["plugins"]:
    pname = p["name"]
    skills = []
    for f in sorted((ROOT / "plugins" / pname / "skills").glob("*/SKILL.md")):
        name, desc, body = frontmatter(f.read_text())
        h1 = re.search(r"^# (.+)$", body, re.M)
        title = h1.group(1).strip() if h1 else name.replace("-", " ").capitalize()
        if h1:
            body = body[:h1.start()] + body[h1.end():]
        skills.append({
            "name": name, "title": title, "desc": desc, "body": body,
            "summary": summaries.get(name, desc),
            "src": f"{REPO}/blob/main/plugins/{pname}/skills/{name}/SKILL.md",
            "base": f"{REPO}/blob/main/plugins/{pname}/skills/{name}",
        })
    plugins.append({"name": pname, "area": areas.get(pname, pname.split("-", 1)[1].title()),
                    "desc": p["description"], "skills": skills})
all_skills = [(p, s) for p in plugins for s in p["skills"]]
N = len(all_skills)


# ---------- templates ----------

CSS = """
:root{--ink:#12324A;--accent:#0F766E;--muted:#4b5b68;--bg:#fff;--soft:#f3f7f7;--line:#dfe7e9}
@media (prefers-color-scheme:dark){:root{--ink:#e6eef2;--accent:#5eead4;--muted:#a6b4bd;--bg:#0f1a20;--soft:#172630;--line:#2a3a44}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--accent)}a:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.wrap{max-width:860px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:var(--bg);padding:8px}
header.site{border-bottom:1px solid var(--line)}header.site .wrap{display:flex;gap:16px;align-items:center;justify-content:space-between;padding:14px 20px}
header.site a{text-decoration:none;font-weight:600}
main{padding:24px 0 48px}h1{font-size:2rem;line-height:1.2;margin:.4em 0}h2{margin-top:1.8em}
.lead{font-size:1.15rem;color:var(--muted)}
pre{background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:12px 14px;overflow:auto;font-size:.9rem}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.92em}
.table{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.95rem}th,td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}th{background:var(--soft)}
blockquote{margin:1em 0;padding:.2em 1em;border-left:4px solid var(--accent);background:var(--soft)}
.banner{width:100%;height:auto;border-radius:10px}
ul.skills{list-style:none;padding:0;display:grid;gap:10px}ul.skills li{border:1px solid var(--line);border-radius:8px;padding:10px 14px}
ul.skills a{font-weight:600}ul.skills p{margin:.2em 0 0;color:var(--muted);font-size:.95rem}
nav.crumbs{font-size:.9rem;color:var(--muted)}nav.crumbs a{color:inherit}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:.9rem;padding:20px 0}
"""


def page(path, title, desc, body, ld, og_type="website"):
    url = f"{SITE}/{path}"
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    img = f"{SITE}/assets/social-preview.png"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="{SITE}/assets/icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="{BRAND}: open agent skills for running a business">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<style>{CSS}</style>
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap"><a href="{SITE}/">{BRAND}</a><a href="{REPO}" rel="noopener">GitHub</a></div></header>
<main id="main" class="wrap">
{body}
</main>
<footer><div class="wrap">{BRAND} by <a href="https://infrenic.com" rel="noopener">Infrenic</a>. MIT licensed. <a href="{REPO}" rel="noopener">Source on GitHub</a>.</div></footer>
</body>
</html>
"""
    target = OUT / path / "index.html" if path and not path.endswith(".html") else OUT / (path or "index.html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(doc)


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for f in ("banner.svg", "social-preview.png", "icon.png"):
        shutil.copy(ROOT / "assets" / f, OUT / "assets" / f)
    (OUT / ".nojekyll").write_text("")

    # index
    title = f"{BRAND}: {N} open agent skills for Claude Code, Codex & OpenCode"
    desc = (f"{N} open, MIT-licensed agent skills by Infrenic for running a business: strategy, design, "
            "development, decks, video, marketing, sales and more. Works with any SKILL.md agent.")
    groups = []
    for p in plugins:
        items = "".join(
            f'<li><a href="{SITE}/skills/{s["name"]}/">{esc(s["title"])}</a> <code>{s["name"]}</code>'
            f'<p>{inline(short(s["summary"], 220), REPO)}</p></li>' for s in p["skills"])
        groups.append(f'<h2 id="{p["name"]}">{esc(p["area"])} <small><code>{p["name"]}</code></small></h2>\n'
                      f'<p>{esc(p["desc"])}</p>\n<ul class="skills">{items}</ul>')
    body = f"""<img class="banner" src="{SITE}/assets/banner.svg" alt="{BRAND}: open agent skills for running a business" width="1280" height="320">
<h1>{BRAND}: open agent skills for running a business</h1>
<p class="lead">{BRAND} is a set of {N} original <a href="https://agentskills.io" rel="noopener">Agent Skills</a> that teach an AI agent to do the work of a small company well. They work with Claude Code and the Claude apps, OpenAI Codex, OpenCode, Cursor, Gemini CLI and any agent that reads <code>SKILL.md</code>.</p>
<p>Measured, not just written: in Infrenic's evals, answers scored <strong>82% with a Keel skill vs 25% without</strong>. Every skill is Markdown only and MIT licensed.</p>
<h2 id="install">Install</h2>
<pre><code>{INSTALL}</code></pre>
<p>The command asks which agents to install into. For Claude Code you can also add the plugin marketplace with <code>/plugin marketplace add infrenic/keel-skills</code>. See the <a href="{REPO}#install-for-any-agent" rel="noopener">install guide</a> for manual setup.</p>
<h2 id="areas">Skills by area</h2>
<p>The {N} skills are grouped into {len(plugins)} plugins, one per area of the business: {", ".join(f'<a href="#{p["name"]}">{esc(p["area"])}</a>' for p in plugins)}.</p>
{chr(10).join(groups)}"""
    ld = [
        {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": BRAND,
         "description": desc, "url": f"{SITE}/", "codeRepository": REPO, "license": "https://opensource.org/licenses/MIT",
         "programmingLanguage": "Markdown", "keywords": "agent skills, SKILL.md, Claude Code, Codex, OpenCode",
         "author": {"@type": "Organization", "name": "Infrenic", "url": "https://infrenic.com"},
         "image": f"{SITE}/assets/social-preview.png"},
        {"@context": "https://schema.org", "@type": "ItemList", "name": f"{BRAND} list", "numberOfItems": N,
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["title"], "url": f"{SITE}/skills/{s['name']}/"}
                             for i, (_, s) in enumerate(all_skills)]},
    ]
    page("", title, desc, body, ld)

    # skill pages
    for p, s in all_skills:
        url = f"{SITE}/skills/{s['name']}/"
        t = f"{s['title']}: agent skill for {p['area']} | {BRAND}"
        d = short(s["summary"])
        body = f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="{SITE}/">{BRAND}</a> › <a href="{SITE}/#{p['name']}">{esc(p['area'])}</a> › {esc(s['title'])}</nav>
<h1>{esc(s['title'])}</h1>
<p class="lead">{inline(s['summary'], s['base'])}</p>
<p>Skill <code>{s['name']}</code> in the <code>{p['name']}</code> plugin. <a href="{s['src']}" rel="noopener">View SKILL.md on GitHub</a>.</p>
<h2 id="install">Install</h2>
<pre><code>{INSTALL} --skill {s['name']}</code></pre>
<p>Or install the whole plugin in Claude Code: <code>/plugin install {p['name']}@keel-skills</code> after <code>/plugin marketplace add infrenic/keel-skills</code>.</p>
<h2 id="when">When the agent uses it</h2>
<p>{inline(s['desc'], s['base'])}</p>
<h2 id="skill">The skill</h2>
{markdown(s['body'], s['base'], shift=1)}
<p><a href="{s['src']}" rel="noopener">Source on GitHub</a> · <a href="{SITE}/#{p['name']}">More {esc(p['area'])} skills</a></p>"""
        ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": BRAND, "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": p["area"], "item": f"{SITE}/#{p['name']}"},
            {"@type": "ListItem", "position": 3, "name": s["title"], "item": url}]}]
        page(f"skills/{s['name']}", t, d, body, ld, og_type="article")

    page("404.html", f"Page not found | {BRAND}", "This page does not exist.",
         f'<h1>Page not found</h1><p>Try the <a href="{SITE}/">list of all {N} skills</a>.</p>', [])

    urls = [f"{SITE}/"] + [f"{SITE}/skills/{s['name']}/" for _, s in all_skills]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print(f"Built {len(urls)} pages into {OUT}")


build()
