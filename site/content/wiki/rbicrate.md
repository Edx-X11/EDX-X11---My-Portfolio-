---
title: RBI Crate
section: Projects
order: 19
project: rbicrate
summary: The self-checking archive format that RBI Archive and EDX Quill share.
description: The .rbicrate file format: a ZIP-based archive whose manifest records the size and SHA-256 digest of every file, so whoever opens it can tell it arrived intact.
---

An RBI crate (`.rbicrate`) is an archive that can prove it arrived intact. It's an ordinary ZIP file with two additions: a fixed first entry that identifies the file, and a manifest listing every file inside with its size and SHA-256 digest. Any ZIP tool can open a crate; a tool that knows the format can also check it.

## How the format works

- **It identifies itself.** The first entry is an uncompressed file called `mimetype` holding `application/x-rbicrate`, at a fixed position, so file managers and the `file` command can recognise a crate from its first bytes.
- **It describes itself.** `rbi-crate.json`, at the root, lists every file under `files/` with its size and digest.
- **It can be checked.** A reader recomputes each digest and compares it with the manifest, so a damaged or altered file is caught.

The specification is written in the same MUST/SHOULD style as other format standards, with a JSON Schema for the manifest, both under the MIT licence.

## Where it's used

[RBI Archive](rbi.html) packs project folders into crates and checks them. [EDX Quill](edx-quill.html) exports a document as a crate holding three copies of it (a Word file, a JSON copy with every detail, and plain text), so the person receiving it can open whichever suits them and can tell it wasn't changed on the way.

## Links

- [The specification and schema](https://github.com/Edx-X11/rbicrate)
