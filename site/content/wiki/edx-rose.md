---
title: E_DX Rose
section: Projects
order: 17
project: edx-rose
summary: The colour theme every project here shares.
description: E_DX Rose: a warm, dark rose colour theme for terminals, editors, desktops, Discord and Firefox, and the design system behind these projects.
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

## How it's built

The palette lives in one `palette.json` file, and a build script generates every port and the documentation's colour tables from it, so no port drifts from the source. Each release is published as downloadable files on GitHub Releases and as an npm package, so other projects can depend on it.

## Ports

Ports cover terminals, desktops, editors and developer tools, design and web tools, and apps including a Discord theme. The project's website shows each one with install steps.

## On this site

This site uses the palette as its design system. Night colours make the backgrounds, Ink is the body text, Rose and Blush mark headings and links, and Deep Rose fills buttons. The type is Gelasio for headings, Source Sans 3 for reading and Anonymous Pro for code, the same as the EDX Quill and RBI Archive websites.

## Links

- [Website](https://edx-x11.github.io/E_DX-Rose/)
- [Source code and downloads](https://github.com/Edx-X11/E_DX-Rose)
