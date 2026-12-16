---
title: RB-Files
section: Projects
order: 28
project: rb-files
summary: A file manager for Linux, Windows and RBI OS that checks .rbicrate archives.
description: RB-Files is a file manager in E_DX Rose that checks .rbicrate archives as you select them, knows RBI's own files and opens RB-Term where you are.
---

RB-Files is the file manager of [RBiPlaneDE](rbiplanede.html) and RBI OS, for Linux and Windows. It has places, drives
and the bin on the left, a path bar of clickable folders, icon and detail views, find-as-you-type, and an info panel
with previews. Copies never overwrite anything (`notes (copy).txt`), deleting goes to the bin, and F4 opens
[RB-Term](rb-term.html) in the folder you're in. It carries the RBiPlane icons, so it looks the same on every system.

## Crates, checked

Select an [.rbicrate](rbicrate.html) and RB-Files checks it in the background, the way the spec says a reader must: the
signature at the start of the file, the manifest, every file's SHA-256 and size, files missing or slipped in, and
paths that could escape the folder. The info panel shows the crate's name, kind, author and tags, and either
"Verified" or exactly what changed. Crates from before the v1.0 spec are checked too.

## How it's made

The crate checks live in a C++ core with no Qt and no zlib: its own DEFLATE decoder, SHA-256, ZIP and JSON readers,
tested with the SHA-256 test vectors, ZIPs at every compression level, and RBI Crate's good and tampered sample crates.
The window is Qt 6. CI builds it on Arch Linux and Windows, opens a demo folder with a crate selected in Rose and Rose
Dawn, and checks the screenshots. Every change that passes becomes a release with a Windows zip and an Arch package.

## Links

- [Source code and guide](https://github.com/Edx-X11/RB-Files)
- [Wiki](https://github.com/Edx-X11/RB-Files/wiki)
- [Releases](https://github.com/Edx-X11/RB-Files/releases)
