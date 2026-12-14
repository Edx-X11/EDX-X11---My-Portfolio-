<p align="center"><img src="site/static/edx-logo.png" alt="E_DX logo" width="96"></p>

<h1 align="center">Maddie/Matta (E_DX): portfolio and wiki</h1>

<p align="center">The projects I build and maintain, and a wiki with the long version of each one.<br>Themed with <a href="https://github.com/Edx-X11/E_DX-Rose">E_DX Rose</a>.</p>

<p align="center">
<a href="https://github.com/Edx-X11/EDX-X11---My-Portfolio-/actions/workflows/pages.yml"><img alt="Website" src="https://img.shields.io/github/actions/workflow/status/Edx-X11/EDX-X11---My-Portfolio-/pages.yml?branch=main&style=for-the-badge&labelColor=160c12&color=8fd6a5&label=website"></a>
<a href="https://maddie.etworks.xyz/"><img alt="Live site" src="https://img.shields.io/badge/live-maddie.etworks.xyz-e7a3ad?style=for-the-badge&labelColor=160c12"></a>
<a href="https://github.com/Edx-X11/EDX-X11---My-Portfolio-/wiki"><img alt="Wiki" src="https://img.shields.io/badge/wiki-read%20me-f3c1c9?style=for-the-badge&labelColor=160c12"></a>
</p>

My portfolio website: the projects I build and maintain, and a wiki with the long version of each one. It's themed with [E_DX Rose](https://github.com/Edx-X11/E_DX-Rose).

**Live site:** [maddie.etworks.xyz](https://maddie.etworks.xyz/)

## What's here

| Path | What it is |
|---|---|
| `site/content/projects.toml` | Every project on the home page: summary, platforms, stack, screenshot and links |
| `site/content/wiki/*.md` | The wiki pages, in Markdown with a short header |
| `site/static/` | The stylesheet, script, fonts and images |
| `site/build.py` | Builds the site into `_site/` |
| `site/check.py` | Checks a build: links, anchors, alt text, titles and the search index |
| `.github/workflows/pages.yml` | Builds, checks and publishes the site |

The site is plain HTML, CSS and a little JavaScript, with no framework. It works without JavaScript; the script only adds wiki search, copy buttons and the "On this page" highlight.

## Editing

**Add or change a wiki page.** Edit or add a file in `site/content/wiki/`. Each page starts with a header:

```markdown
---
title: Page title
section: Projects        # Start here, Projects or Engineering
order: 18                # position within its section
project: edx-quill       # optional: shows that project's facts and screenshot
summary: One sentence shown under the title, in search and in link previews.
---
```

**Add a project.** Add a `[[project]]` block to `projects.toml`, and a wiki page with the same `slug`. Set `featured = true` to show it with a screenshot on the home page. The build refuses a project without a wiki page.

**Release numbers** come from each repository's newest GitHub release at build time. The site rebuilds every night, so new releases appear without a commit.

## Building it yourself

You need Python 3.11 or newer and the `markdown` package:

```bash
pip install markdown
python3 site/build.py              # builds _site/, looking up releases on GitHub
python3 site/build.py --offline    # uses the release numbers in projects.toml instead
python3 site/check.py _site
python3 -m http.server -d _site    # then open http://localhost:8000
```

## Publishing

Every push to `main` builds, checks and publishes the site to GitHub Pages. Pull requests are built and checked, but not published. In the repository's **Settings → Pages**, the source must be **GitHub Actions**.

The site lives at **maddie.etworks.xyz**: a CNAME record for `maddie` on etworks.xyz points at `edx-x11.github.io`, and the domain is set under **Settings → Pages → Custom domain**. The build reads the address from that setting, so links, the sitemap and link previews follow it. The old `edx-x11.github.io/EDX-X11---My-Portfolio-/` address redirects here.

## Licence

The code is MIT licensed (see [LICENSE](LICENSE)). The fonts are under the SIL Open Font License, with their licence files in `site/static/fonts/`. Screenshots are from my own projects.
