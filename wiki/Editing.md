# Editing the site

- **Projects** live in `site/content/projects.toml`: each has a summary, platforms, stack, screenshot and links. The home page cards come from here.
- **Wiki pages** are `site/content/wiki/*.md`, written in Markdown with a short header:

```text
---
title: RBI Seedgen
section: Projects
order: 20
project: rbi-seedgen
summary: One line for cards and search.
description: One or two sentences for search engines.
---
```

`order` sorts pages within their section. `project` links the page to its card.
