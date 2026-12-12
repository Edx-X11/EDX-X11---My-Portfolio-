---
title: EDX Quill
section: Projects
order: 10
project: edx-quill
summary: A document editor for Windows, macOS and Linux that reads Word files old and new.
description: EDX Quill: a free, open-source Word and Google Docs editor for Windows, macOS and Linux. How it reads .docx and .doc, exports PDF and updates itself.
---

EDX Quill is a free, open-source document editor. It opens Word documents (`.docx` and the old Word 97–2003 `.doc`), Google Docs, RTF, web pages, Markdown, text and JSON. It saves files Word opens, and exports PDF, web pages, Markdown and archives. It started as a small note-keeping program and grew into a full editor.

## What it does

- **Reads Word files without Office.** EDX Quill has its own readers for `.docx` and the binary `.doc` format. It looks at what's inside a file, not just its name, so a `.doc` that is really RTF or a web page still opens.
- **Opens Google Docs** from a shared link, or from a `.gdoc` file left by Google Drive for desktop.
- **Writes** headings, lists, tables, links, fonts and sizes, quotes and code blocks, with Word's keyboard shortcuts and Markdown-style typing (`#`, `-`, `1.`).
- **Exports a PDF** laid out exactly as it prints, with searchable text, clickable links and bookmarks for every heading, plus web pages, Markdown, `.zip` and `.tar.gz` archives, and [RBI crates](rbi.html).
- **Keeps work safe.** Saving never half-writes a file, and unsaved work is kept every 30 seconds and offered back after a crash.
- **Respects privacy.** No account and no tracking. The only network use is the update check, which can be switched off.

## How it's built

EDX Quill is Java 21 with Swing, and the interface is themed with [E_DX Rose](edx-rose.html). The document model is shared by every format, so each reader and writer converts to and from one structure rather than to each other. The PDF exporter lays out pages with the same code that prints, which is why an export matches a printout.

The project has a test suite of 86 tests. It covers round trips through every format, a corpus of real Word documents, PDF output and the updater.

## How it ships

Every change to the main branch becomes a release, built by GitHub Actions:

| Platform | Package |
|---|---|
| Windows 10 and 11 | `.msi` installer (no administrator needed) and a portable `.zip` |
| macOS 11 and later | separate `.dmg` files for Apple silicon and Intel Macs |
| Linux | AppImage, `.deb`, `.tar.gz`, Flatpak and snap |
| Anything with Java 21 | a plain `.jar` |

Java is bundled with every package except the `.jar`, built with `jpackage`. Before a release is published, CI installs and starts each package on a real Windows, macOS and Linux machine and converts sample documents with it.

**Updates.** A downloaded copy checks for new versions once a day. It downloads them in the background, checks each against the release's `SHA256SUMS`, and installs when the editor closes. Copies installed through a store or a package manager leave updating to that store.

**Stores.** EDX Quill is on Homebrew (`brew install --cask edx-x11/tap/edx-quill`), and its winget listing is waiting for Microsoft's review. The Flatpak and snap come as files with each release. See [How I ship software](shipping.html).

## Links

- [Website](https://quill.etworks.xyz/)
- [Source code](https://github.com/Edx-X11/EDX-Quill)
- [EDX Quill's own wiki](https://github.com/Edx-X11/EDX-Quill/wiki), with install guides for each system
