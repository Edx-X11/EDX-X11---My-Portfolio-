#!/usr/bin/env python3
"""
Builds the portfolio website (GitHub Pages) into _site/.

  python3 site/build.py [--out _site] [--base-url URL] [--offline]

--base-url  where the site is published, for the sitemap, canonical links and the 404 page
            (default: https://maddie.etworks.xyz/)
--offline   don't ask GitHub for the newest releases; use the fallbacks in projects.toml

Content:
  site/content/projects.toml  the projects on the home page and their facts
  site/content/wiki/*.md      the wiki pages (a small header between --- lines, then Markdown)

Needs Python 3.11+ and the `markdown` package. With GITHUB_TOKEN set, release lookups use it.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
import urllib.request
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
REPO = "Edx-X11/EDX-X11---My-Portfolio-"
GITHUB = "https://github.com/Edx-X11"
EMAIL = "matt@etworks.xyz"
DISCORD = "spano._"
NAME = "Maddie/Matta"
HANDLE = "E_DX"
DESCRIPTION = ("Maddie/Matta (E_DX), a software developer in Glasgow: desktop apps, command-line tools and VRChat world "
               "systems, shipped with installers, updates and documentation.")
SECTIONS = ["Start here", "Projects", "Engineering"]
PALETTE = ["#331a26", "#4a2735", "#c46b78", "#e7a3ad", "#f3c1c9", "#f1dfe3", "#b9a0a7", "#8fd6a5"]


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------- data

def load_projects() -> list[dict]:
    return tomllib.loads((SITE / "content" / "projects.toml").read_text(encoding="utf-8"))["project"]


def tidy_version(tag: str) -> str:
    """v1.0.7 -> 1.0.7, weatherboard-1.0.1 -> 1.0.1, gromfetchv1.1 -> 1.1"""
    m = re.search(r"(\d+(?:\.\d+)+)", tag or "")
    return m.group(1) if m else (tag or "")


def github_json(path: str):
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "edx-portfolio-build"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def add_live_data(projects: list[dict], offline: bool) -> None:
    for p in projects:
        p["version"] = tidy_version(p.get("release", ""))
        p["released"] = None
        if offline:
            continue
        try:
            rel = github_json(f"repos/{p['repo']}/releases/latest")
            p["version"] = tidy_version(rel.get("tag_name", "")) or p["version"]
            p["released"] = (rel.get("published_at") or "")[:10] or None
        except Exception as e:  # no release, offline, or rate-limited: keep the fallback
            print(f"  {p['repo']}: using the fallback release ({type(e).__name__})", file=sys.stderr)


def nice_date(iso: str | None) -> str:
    if not iso:
        return ""
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b %Y')}"


# ---------------------------------------------------------------- wiki pages

def load_wiki() -> list[dict]:
    pages = []
    for f in sorted((SITE / "content" / "wiki").glob("*.md")):
        text = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            raise SystemExit(f"{f.name}: missing the header between --- lines")
        meta = {}
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        for need in ("title", "section", "order", "summary"):
            if need not in meta:
                raise SystemExit(f"{f.name}: header has no {need}")
        if meta["section"] not in SECTIONS:
            raise SystemExit(f"{f.name}: unknown section {meta['section']!r}")
        md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"],
                               extension_configs={"toc": {"permalink": False, "toc_depth": "2-2"}})
        body = md.convert(text[m.end():])
        pages.append({
            "slug": f.stem, "file": f, "title": meta["title"], "section": meta["section"],
            "order": int(meta["order"]), "summary": meta["summary"], "project": meta.get("project"),
            "description": meta.get("description") or meta["summary"],
            "html": body, "toc": [(t["id"], t["name"]) for t in md.toc_tokens],
            "updated": git_date(f),
        })
    pages.sort(key=lambda p: (SECTIONS.index(p["section"]), p["order"]))
    return pages


def git_date(f: Path) -> str | None:
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(f)], cwd=ROOT,
                             capture_output=True, text=True, timeout=10).stdout.strip()
        return out or None
    except Exception:
        return None


def plain_text(fragment: str) -> str:
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", fragment, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


# ---------------------------------------------------------------- shared page frame

def frame(*, title: str, description: str, body: str, root: str, current: str, canonical: str,
          site_url: str, base: str | None = None, jsonld: str = "") -> str:
    """root is the path back to the site's top ('' or '../')."""
    nav = [("index.html#work", "Work", "work"), ("wiki/index.html", "Wiki", "wiki"),
           ("wiki/about.html", "About", "about"), ("index.html#contact", "Contact", "contact")]
    links = "".join(
        f'<a href="{root}{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a>'
        for href, label, key in nav)
    full = f"{title} | {NAME} ({HANDLE})" if title != NAME else f"{NAME} ({HANDLE}): software developer"
    base_tag = f'\n<base href="{esc(base)}">' if base else ""
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">{base_tag}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{"noindex" if base else "index, follow"}">
<meta name="theme-color" content="#160c12" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#fbf4f5" media="(prefers-color-scheme: light)">
<script>try{{var t=localStorage.getItem('edx-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<meta name="color-scheme" content="dark light">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(site_url)}static/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}static/img/icon.svg" type="image/svg+xml">
<link rel="preload" href="{root}static/fonts/SourceSans3.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="{root}static/fonts/Gelasio.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{root}static/site.css">
<link rel="stylesheet" href="{root}static/edx-load.css">
<script src="{root}static/edx-load.js"></script>
<script>document.documentElement.classList.add("js")</script>
<script src="{root}static/site.js" defer></script>
{jsonld}</head>
<body data-root="{root}">
<div class="edx-load follow-scheme" aria-hidden="true"><img src="{root}static/edx-logo.png" width="112" height="112" alt=""><p>Maddie/Matta<span>E_DX</span></p><b><i></i></b></div>
<a class="skip" href="#main">Skip to the content</a>
<header class="top">
  <div class="top-in">
    <a class="mark" href="{root}index.html"><span class="mark-name">{NAME}</span><span class="mark-handle">{HANDLE}</span></a>
    <div class="top-right">
    <nav aria-label="Site">{links}<a class="gh" href="{GITHUB}">GitHub</a></nav>
    <button class="theme-toggle" type="button" aria-label="Switch to the light theme"><svg class="moon" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg><svg class="sun" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
    </div>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="foot-in">
    <p><strong>{NAME} ({HANDLE})</strong>, Glasgow. Software for Linux, VRChat and Minecraft.</p>
    <p class="foot-links"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{GITHUB}">GitHub</a><a href="https://github.com/{REPO}">Source for this site</a></p>
    <p class="fine">Set in Gelasio, Source Sans 3 and Anonymous Pro, and coloured with <a href="{root}wiki/edx-rose.html">E_DX Rose</a>.</p>
  </div>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- home page

def picture(p: dict, root: str, eager: bool) -> str:
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    if p.get("image_svg"):
        img = (f'<img src="{root}static/img/work/{p["image"]}.svg" alt="{esc(p["image_alt"])}" width="1000" '
               f'height="1116" {load} decoding="async">')
    else:
        name = p["image"]
        w, h = p.get("image_size", [1280, 800])
        img = (f'<img src="{root}static/img/work/{name}-lg.jpg" srcset="{root}static/img/work/{name}-sm.jpg 720w, '
               f'{root}static/img/work/{name}-lg.jpg 1280w" sizes="(max-width: 900px) 100vw, 58vw" '
               f'alt="{esc(p["image_alt"])}" width="{w}" height="{h}" {load} decoding="async">')
    note = f'<figcaption>{esc(p["image_note"])}</figcaption>' if p.get("image_note") else ""
    return f'<figure class="shot{" shot-map" if p.get("image_svg") else ""}"><div class="shot-frame">{img}</div>{note}</figure>'


def release_text(p: dict) -> str:
    if not p.get("version"):
        return ""
    when = f", {nice_date(p['released'])}" if p.get("released") else ""
    return f"{p['version']}{when}"


def featured_block(p: dict, i: int) -> str:
    facts = [("Runs on", p["platforms"]), ("Built with", ", ".join(p["stack"]))]
    if release_text(p):
        facts.append(("Latest release", release_text(p)))
    facts.append(("Licence", p.get("licence", "")))
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in facts if v)
    links = []
    if p.get("site"):
        links.append(f'<a class="btn" href="{esc(p["site"])}">Visit the website</a>')
    links.append(f'<a class="btn quiet" href="wiki/{p["slug"]}.html">Read the case study</a>')
    links.append(f'<a class="text-link" href="https://github.com/{p["repo"]}">Source code</a>')
    return f"""
<article class="project" id="{p['slug']}" aria-labelledby="{p['slug']}-title">
  {picture(p, "", i == 0)}
  <div class="project-text">
    <h3 id="{p['slug']}-title">{esc(p['name'])}</h3>
    <p class="project-summary">{esc(p['summary'])}</p>
    <p>{esc(p['detail'])}</p>
    <dl class="facts">{dl}</dl>
    <div class="actions">{"".join(links)}</div>
  </div>
</article>"""


def more_row(p: dict) -> str:
    rel = f'<span class="more-rel">{esc(release_text(p))}</span>' if release_text(p) else ""
    return f"""<li>
  <h3><a href="wiki/{p['slug']}.html">{esc(p['name'])}</a></h3>
  <p>{esc(p['summary'])}</p>
  <p class="more-meta"><span>{esc(", ".join(p['stack']))}</span>{rel}<a href="https://github.com/{p['repo']}">Source</a></p>
</li>"""


def fetch_card(projects: list[dict]) -> str:
    dated = [p for p in projects if p.get("released")]
    latest = max(dated, key=lambda p: p["released"]) if dated else projects[0]
    latest_line = f"{latest['name']} {latest['version']}" + (f", {nice_date(latest['released'])}" if latest.get("released") else "")
    rows = [
        ("Name", f"{NAME} ({HANDLE})"),
        ("Based in", "Glasgow, Scotland"),
        ("Builds", "desktop apps, CLI tools, VRChat worlds"),
        ("Languages", "Java, C, Python, Bash, C#, JavaScript"),
        ("Ships to", "Windows, macOS, Linux, VRChat"),
        ("Projects", f"{len(projects)} open source"),
        ("Latest", latest_line),
        ("Theme", "E_DX Rose"),
    ]
    lines = "".join(f'<div class="fl"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in rows)
    blocks = "".join(f'<i style="background:{c}"></i>' for c in PALETTE)
    return f"""<figure class="fetch" aria-label="A system summary in the style of Gromfetch, describing me">
  <div class="fetch-bar" aria-hidden="true"><span></span><span></span><span></span><b>maddie@glasgow: ~</b></div>
  <div class="fetch-body">
    <p class="prompt" aria-hidden="true"><span class="ps">~ $</span> gromfetch<span class="caret"></span></p>
    <p class="rule r1" aria-hidden="true"></p>
    <dl>{lines}</dl>
    <p class="rule r2" aria-hidden="true"></p>
    <p class="blocks" aria-hidden="true">{blocks}</p>
  </div>
</figure>"""


def app_site(p: dict) -> bool:
    """True when the project has its own *.etworks.xyz site describing it as an app (#app)."""
    site = p.get("site") or ""
    return site.startswith("https://") and site.endswith(".etworks.xyz/") and not site.startswith("https://maddie.")


def person_jsonld(projects: list[dict], base_url: str) -> str:
    """Who this site is about, and what they make, in the form search engines read (schema.org).
    Google's ProfilePage check wants dateModified as a full date and time with a timezone, not a bare date."""
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "ProfilePage", "@id": base_url + "#page", "url": base_url, "name": f"{NAME} ({HANDLE})",
             "mainEntity": {"@id": base_url + "#me"}, "dateModified": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
            {"@type": "Person", "@id": base_url + "#me", "name": "Maddie/Matta", "alternateName": ["Maddie", "Matta", "E_DX", "Edx-X11"],
             "jobTitle": "Software developer", "url": base_url, "image": base_url + "static/img/og.png",
             "email": "mailto:" + EMAIL, "address": {"@type": "PostalAddress", "addressLocality": "Glasgow", "addressCountry": "GB"},
             "knowsAbout": ["Linux", "VRChat", "Minecraft", "Java", "Python", "C", "UdonSharp"],
             "sameAs": [GITHUB, "https://orcid.org/0009-0005-7074-9329"] + [p["site"] for p in projects if p.get("site")]},
            {"@type": "WebSite", "@id": base_url + "#site", "name": f"{NAME} ({HANDLE})", "url": base_url,
             "author": {"@id": base_url + "#me"}},
            {"@type": "ItemList", "name": "Projects", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "item": {
                    "@type": "SoftwareSourceCode", "name": p["name"], "description": p["summary"],
                    "url": p.get("site") or f"https://github.com/{p['repo']}",
                    "codeRepository": f"https://github.com/{p['repo']}",
                    # the app this code is for, by the id its own etworks.xyz site uses, so the sites join up
                    **({"targetProduct": {"@id": p["site"] + "#app"}} if app_site(p) else {}),
                    "author": {"@id": base_url + "#me"}}}
                for i, p in enumerate(projects)]},
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


def home(projects: list[dict]) -> str:
    featured = [p for p in projects if p.get("featured")]
    more = [p for p in projects if not p.get("featured")]
    return f"""
<section class="hero" aria-labelledby="hero-title">
  <div class="hero-text">
    <h1 id="hero-title">Maddie/<wbr>Matta</h1>
    <p class="role">Software developer in Glasgow</p>
    <p class="lede">I build desktop apps, command-line tools and VRChat world systems, and I ship them properly: installers
      for Windows, macOS and Linux, automatic updates, app store listings and documentation people can follow.</p>
    <div class="actions">
      <a class="btn" href="#work">See my work</a>
      <a class="btn quiet" href="#contact">Get in touch</a>
    </div>
  </div>
  {fetch_card(projects)}
</section>

<section class="band" id="work" aria-labelledby="work-title">
  <div class="band-head">
    <h2 id="work-title">Selected work</h2>
    <p>Four projects I maintain, each with automated releases, installers for its platforms and its own documentation.</p>
  </div>
  {"".join(featured_block(p, i) for i, p in enumerate(featured))}
</section>

<section class="band" aria-labelledby="more-title">
  <div class="band-head">
    <h2 id="more-title">More projects</h2>
    <p>A chat app, a VRChat video player, smaller tools, a file format, a community bot and the theme that ties everything together.</p>
  </div>
  <ul class="more">{"".join(more_row(p) for p in more)}</ul>
</section>

<section class="band approach" aria-labelledby="approach-title">
  <div class="band-head">
    <h2 id="approach-title">How I work</h2>
  </div>
  <div class="principles">
    <div>
      <h3>Ship it everywhere</h3>
      <p>Each project reaches its users in the format they expect: an installer on Windows, a disk image for each kind of
        Mac, AppImage, Flatpak and snap on Linux, and a package in VRChat's Creator Companion.</p>
      <a class="text-link" href="wiki/shipping.html">How I ship software</a>
    </div>
    <div>
      <h3>Test it where it runs</h3>
      <p>CI installs each release on real Windows, macOS and Linux machines and uses it before anything is published. The
        Minecraft mod is opened in a real game client for every version it supports.</p>
      <a class="text-link" href="wiki/edx-screen-terminal-plus.html#how-its-tested">How the mod is tested</a>
    </div>
    <div>
      <h3>Write it down</h3>
      <p>Every project has a README written for the person installing it, and the larger ones have full wikis that are
        reviewed alongside the code.</p>
      <a class="text-link" href="wiki/index.html">Browse the wiki</a>
    </div>
  </div>
</section>

<section class="band contact" id="contact" aria-labelledby="contact-title">
  <div class="band-head">
    <h2 id="contact-title">Get in touch</h2>
    <p>I'm open to collaborating on Linux tools, VRChat projects and open-source software.</p>
  </div>
  <ul class="channels">
    <li>
      <span class="ch-label">Email</span>
      <a class="ch-value" href="mailto:{EMAIL}" id="email">{EMAIL}</a>
      <button class="copy" type="button" data-copy="{EMAIL}">Copy</button>
    </li>
    <li>
      <span class="ch-label">Discord</span>
      <span class="ch-value">{DISCORD}</span>
      <button class="copy" type="button" data-copy="{DISCORD}">Copy</button>
    </li>
    <li>
      <span class="ch-label">GitHub</span>
      <a class="ch-value" href="{GITHUB}">github.com/Edx-X11</a>
      <span class="ch-note">Issues and pull requests welcome</span>
    </li>
  </ul>
</section>
"""


# ---------------------------------------------------------------- wiki

def wiki_nav(pages: list[dict], current: str) -> str:
    out = []
    for sec in SECTIONS:
        items = "".join(
            f'<li><a href="{p["slug"]}.html"{" aria-current=\"page\"" if p["slug"] == current else ""}>{esc(p["title"])}</a></li>'
            for p in pages if p["section"] == sec)
        out.append(f'<h2>{esc(sec)}</h2><ul>{items}</ul>')
    return "".join(out)


def project_facts(p: dict) -> str:
    facts = [("Runs on", p["platforms"]), ("Built with", ", ".join(p["stack"]))]
    if release_text(p):
        facts.append(("Latest release", release_text(p)))
    if p.get("licence"):
        facts.append(("Licence", p["licence"]))
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in facts)
    links = []
    if p.get("site"):
        links.append(f'<a class="btn" href="{esc(p["site"])}">Website</a>')
    links.append(f'<a class="btn quiet" href="https://github.com/{p["repo"]}">Source code</a>')
    return f'<aside class="facts-box" aria-label="Project facts"><dl class="facts">{dl}</dl><div class="actions">{"".join(links)}</div></aside>'


def wiki_page(page: dict, pages: list[dict], projects: dict[str, dict]) -> str:
    i = pages.index(page)
    prev_p = pages[i - 1] if i > 0 else None
    next_p = pages[i + 1] if i + 1 < len(pages) else None
    pager = '<nav class="pager" aria-label="Previous and next pages">'
    if prev_p:
        pager += f'<a class="prev" href="{prev_p["slug"]}.html"><span>Previous</span>{esc(prev_p["title"])}</a>'
    if next_p:
        pager += f'<a class="next" href="{next_p["slug"]}.html"><span>Next</span>{esc(next_p["title"])}</a>'
    pager += "</nav>"
    toc = ""
    if len(page["toc"]) >= 2:
        toc = ('<nav class="toc" aria-label="On this page"><h2>On this page</h2><ul>' +
               "".join(f'<li><a href="#{esc(a)}">{esc(t)}</a></li>' for a, t in page["toc"]) + "</ul></nav>")
    facts = project_facts(projects[page["project"]]) if page.get("project") in projects else ""
    image = ""
    p = projects.get(page.get("project") or "")
    if p and p.get("image"):
        image = picture(p, "../", True)
    updated = f'Updated {nice_date(page["updated"])}. ' if page.get("updated") else ""
    edit = f"https://github.com/{REPO}/blob/main/site/content/wiki/{page['file'].name}"
    crumbs = (f'<a href="index.html">Wiki</a><span aria-hidden="true">/</span>{esc(page["section"])}'
              if page["slug"] != "index" else "Portfolio wiki")
    return f"""
<div class="wiki">
  <aside class="wiki-side">
    <div class="search" role="search">
      <label for="q">Search the wiki</label>
      <input id="q" type="search" placeholder="Search" autocomplete="off" spellcheck="false" aria-controls="results" aria-describedby="q-hint">
      <span id="q-hint" class="hint">Press / to search</span>
      <ul id="results" class="results" hidden></ul>
    </div>
    <details class="wiki-nav" open>
      <summary>Wiki pages</summary>
      <nav aria-label="Wiki">{wiki_nav(pages, page["slug"])}</nav>
    </details>
  </aside>
  <article class="doc">
    <p class="crumbs">{crumbs}</p>
    <h1>{esc(page["title"]) if page["slug"] != "index" else "Portfolio wiki"}</h1>
    <p class="doc-lede">{esc(page["summary"])}</p>
    {facts}
    {image}
    <div class="prose">{page["html"]}</div>
    <p class="doc-meta">{updated}<a href="{edit}">Edit this page on GitHub</a></p>
    {pager}
  </article>
  {toc}
</div>"""


# ---------------------------------------------------------------- build

def build(out: Path, base_url: str, offline: bool) -> None:
    projects = load_projects()
    add_live_data(projects, offline)
    by_slug = {p["slug"]: p for p in projects}
    pages = load_wiki()
    for page in pages:
        if page.get("project") and page["project"] not in by_slug:
            raise SystemExit(f"{page['file'].name}: no project {page['project']!r} in projects.toml")
    for p in projects:
        if not any(pg["slug"] == p["slug"] for pg in pages):
            raise SystemExit(f"projects.toml: {p['slug']} has no wiki page")

    if out.exists():
        shutil.rmtree(out)
    (out / "wiki").mkdir(parents=True)
    shutil.copytree(SITE / "static", out / "static")

    base_url = base_url.rstrip("/") + "/"
    # GitHub Pages can report http:// for a custom domain until its certificate is ready; the site is always
    # served over HTTPS, so its links and link previews should say so
    if base_url.startswith("http://") and not re.match(r"http://(localhost|127\.0\.0\.1)(:|/)", base_url):
        base_url = "https://" + base_url[len("http://"):]
    (out / "index.html").write_text(frame(
        title=NAME, description=DESCRIPTION, body=home(projects), root="", current="home",
        canonical=base_url, site_url=base_url, jsonld=person_jsonld(projects, base_url)), encoding="utf-8")

    search = []
    for page in pages:
        key = "about" if page["slug"] == "about" else "wiki"
        title = page["title"]
        (out / "wiki" / f"{page['slug']}.html").write_text(frame(
            title=title, description=page["description"], body=wiki_page(page, pages, by_slug), root="../",
            current=key, canonical=f"{base_url}wiki/{page['slug']}.html", site_url=base_url), encoding="utf-8")
        search.append({"t": title, "u": f"wiki/{page['slug']}.html", "s": page["section"], "d": page["summary"],
                       "h": [t for _, t in page["toc"]], "x": plain_text(page["html"])[:4000]})
    (out / "search.json").write_text(json.dumps(search, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    path = re.sub(r"^https?://[^/]+", "", base_url)
    (out / "404.html").write_text(frame(
        title="Page not found", description="This page isn't on the portfolio of Maddie/Matta (E_DX). Go to the home page, or browse the project wiki.", root="", current="",
        canonical=base_url + "404.html", site_url=base_url, base=path, body="""
<section class="band notfound">
  <h1>Page not found</h1>
  <p class="lede">This page doesn't exist, or it has moved.</p>
  <div class="actions"><a class="btn" href="index.html">Go to the home page</a><a class="btn quiet" href="wiki/index.html">Browse the wiki</a></div>
</section>"""), encoding="utf-8")

    # each page with the day it last changed (git), the home page with today, since its release numbers are live
    today = dt.date.today().isoformat()
    urls = [(base_url, today)] + [(f"{base_url}wiki/{p['slug']}.html", p.get("updated") or today) for p in pages]
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{esc(u)}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n", encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base_url}sitemap.xml\n", encoding="utf-8")
    (out / ".nojekyll").write_text("")
    print(f"Built {out}: home + {len(pages)} wiki pages, {len(projects)} projects")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--base-url", default="https://maddie.etworks.xyz/")
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    build(Path(a.out), a.base_url, a.offline)


if __name__ == "__main__":
    main()
