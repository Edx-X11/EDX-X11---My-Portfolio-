---
title: E_DX Rose
section: Projects
order: 17
project: edx-rose
summary: The colour theme every project here shares.
description: E_DX Rose: a warm rose colour theme, dark or light (Rose Dawn), for terminals, editors, desktops, Discord and Firefox, and these projects' design system.
---

E_DX Rose is a warm, dark colour palette: deep rose-black backgrounds, soft blush text and signal colours named after weather. It started as the look of the EDX Live Weather board and EDX Screen Terminal Plus, and became a theme of its own. Now it covers my apps, websites (this one included), terminal, editor, desktop and Discord.

## The palette

The palette has four families. Each colour has a role, so ports stay consistent.

<div class="palette">
<div class="swatch" style="--c:#0f080c"><b>Deep Night</b><code>#0f080c</code><span>Outer frame, title bars</span></div>
<div class="swatch" style="--c:#160c12"><b>Night</b><code>#160c12</code><span>Main background</span></div>
<div class="swatch" style="--c:#24131b"><b>Panel</b><code>#24131b</code><span>Panels, cards, sidebars</span></div>
<div class="swatch" style="--c:#331a26"><b>Raised</b><code>#331a26</code><span>Buttons, hover, selection</span></div>
<div class="swatch" style="--c:#4a2735"><b>Border</b><code>#4a2735</code><span>Borders and dividers</span></div>
<div class="swatch light" style="--c:#9e8c99"><b>Fog</b><code>#9e8c99</code><span>Comments, placeholders</span></div>
<div class="swatch light" style="--c:#b9a0a7"><b>Dim</b><code>#b9a0a7</code><span>Secondary text</span></div>
<div class="swatch light" style="--c:#f1dfe3"><b>Ink</b><code>#f1dfe3</code><span>Main text</span></div>
<div class="swatch light" style="--c:#c46b78"><b>Deep Rose</b><code>#c46b78</code><span>Primary buttons, focus</span></div>
<div class="swatch light" style="--c:#e7a3ad"><b>Rose</b><code>#e7a3ad</code><span>Headings, accents</span></div>
<div class="swatch light" style="--c:#f3c1c9"><b>Blush</b><code>#f3c1c9</code><span>Links, highlights</span></div>
</div>

- **Night** colours are backgrounds, from the outer frame up to raised surfaces and borders.
- **Petal** colours are text, from quiet comments to the brightest highlight.
- **Bloom** colours are the rose accents.
- **Weather** colours are signal colours, named after the weather board's conditions.

## Rose Dawn: the light version

E_DX Rose also comes in a light version, **E_DX Rose Dawn**: soft blush backgrounds, deep plum text and rose accents, made for daytime. Every colour keeps its id and its job, and only the shade changes, so anything built on the palette's roles works in both. This site uses it too: it follows your browser's light or dark setting, and the sun and moon button at the top switches it. Every text colour is at least 4.5:1 on its background, the same check as the dark palette.

<div class="palette">
<div class="swatch" style="--c:#efe2e5"><b>Deep Night</b><code>#efe2e5</code><span>Outer frame, title bars</span></div>
<div class="swatch" style="--c:#fbf4f5"><b>Night</b><code>#fbf4f5</code><span>Main background</span></div>
<div class="swatch" style="--c:#f5e9ec"><b>Panel</b><code>#f5e9ec</code><span>Panels, cards, sidebars</span></div>
<div class="swatch" style="--c:#ecd9de"><b>Raised</b><code>#ecd9de</code><span>Buttons, hover, selection</span></div>
<div class="swatch" style="--c:#dcc0c7"><b>Border</b><code>#dcc0c7</code><span>Borders and dividers</span></div>
<div class="swatch" style="--c:#725a68"><b>Fog</b><code>#725a68</code><span>Comments, placeholders</span></div>
<div class="swatch" style="--c:#5c4452"><b>Dim</b><code>#5c4452</code><span>Secondary text</span></div>
<div class="swatch" style="--c:#3a2430"><b>Ink</b><code>#3a2430</code><span>Main text</span></div>
<div class="swatch" style="--c:#933f53"><b>Deep Rose</b><code>#933f53</code><span>Primary buttons, focus</span></div>
<div class="swatch" style="--c:#9e475c"><b>Rose</b><code>#9e475c</code><span>Headings, accents</span></div>
<div class="swatch" style="--c:#8a3449"><b>Blush</b><code>#8a3449</code><span>Links, highlights</span></div>
</div>

Every port comes in Rose Dawn too, as the same file with *Dawn* in its name, so both can be installed side by side. VS Code and Zed carry both themes in one install, and the Obsidian theme follows Obsidian's own light or dark mode.

## How it's built

The palette, both versions of it, lives in one `palette.json` file, and a build script generates every port and the documentation's colour tables from it, so no port drifts from the source. Each release is published as downloadable files on GitHub Releases and as an npm package, so other projects can depend on it.

## Ports

Ports cover terminals, desktops, editors and developer tools, design and web tools, and apps including a Discord theme. The project's website shows each one with install steps.

## On this site

This site uses the palette as its design system. Night colours make the backgrounds, Ink is the body text, Rose and Blush mark headings and links, and Deep Rose fills buttons. The type is Gelasio for headings, Source Sans 3 for reading and Anonymous Pro for code, the same as the EDX Quill and RBI Archive websites.

## Links

- [Website](https://edx-x11.github.io/E_DX-Rose/)
- [Source code and downloads](https://github.com/Edx-X11/E_DX-Rose)
