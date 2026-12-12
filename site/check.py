#!/usr/bin/env python3
"""
Checks a built site before it's published:

  python3 site/check.py _site

- every link and image inside the site points at a file that exists, and every #anchor at an id on that page
- every image has alt text, and every page has a title, a description, one h1 and a main landmark
- search.json lists every wiki page

Exits 1 and lists the problems if anything is wrong.
"""
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.imgs, self.h1, self.title, self.desc, self.main = [], set(), [], 0, "", False, False
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for k in ("href", "src"):
            if a.get(k) and tag in ("a", "img", "link", "script"):
                self.links.append(a[k])
        if tag == "img":
            self.imgs.append(a)
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self._in_title = True
        if tag == "meta" and a.get("name") == "description" and a.get("content"):
            self.desc = True
        if tag == "main":
            self.main = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def main(root: Path) -> int:
    problems = []
    pages = {}
    for f in sorted(root.rglob("*.html")):
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        pages[f.resolve()] = p
    for f, p in pages.items():
        name = f.relative_to(root.resolve())
        if not p.title.strip():
            problems.append(f"{name}: no title")
        if not p.desc:
            problems.append(f"{name}: no description")
        if p.h1 != 1:
            problems.append(f"{name}: {p.h1} h1 headings (want 1)")
        if not p.main:
            problems.append(f"{name}: no <main>")
        for img in p.imgs:
            if "alt" not in img:
                problems.append(f"{name}: image {img.get('src')} has no alt text")
        if f.name == "404.html":
            continue   # its links are relative to the site's address, not its own folder
        for link in p.links:
            link = html.unescape(link)
            if re.match(r"^(https?:|mailto:|data:)", link):
                continue
            path, _, frag = link.partition("#")
            target = (f.parent / path).resolve() if path else f
            if not target.exists():
                problems.append(f"{name}: broken link {link}")
            elif frag and target.suffix == ".html":
                if frag not in pages.get(target, Page()).ids:
                    problems.append(f"{name}: no #{frag} on {path or 'this page'}")
    try:
        listed = {e["u"] for e in json.loads((root / "search.json").read_text(encoding="utf-8"))}
        for f in (root / "wiki").glob("*.html"):
            if f"wiki/{f.name}" not in listed:
                problems.append(f"search.json: missing wiki/{f.name}")
    except Exception as e:
        problems.append(f"search.json: {e}")

    for line in problems:
        print("✗", line)
    print(f"Checked {len(pages)} pages: " + (f"{len(problems)} problem(s)" if problems else "all good"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "_site")))
