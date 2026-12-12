---
title: RBI Archive
section: Projects
order: 11
project: rbi
summary: A single-file command-line tool for project archives, Minecraft seeds and VRChat world checks.
description: RBI Archive (rbi): a free command-line tool to archive project folders, search Minecraft seeds, check VRChat world projects and show live weather.
---

RBI Archive (`rbi`) is a command-line tool for people who keep many small projects across many games. It's one Java file with no dependencies beyond Java 21, plus an optional local web dashboard. It's named for RB Industries, the running joke behind my Minecraft and VRChat worlds.

## What it does

- **Archives project folders.** It indexes every file, tags it by project, owner and category, searches names and contents, finds duplicates, and takes snapshots it can restore with every file's hash checked.
- **Surveys Minecraft seeds** with Minecraft's own structure-placement algorithm: nearest structures for 15 structure types, slime chunks, witch-hut clusters, multi-condition seed search and SVG maps.
- **Checks VRChat and Unity world projects.** It finds UdonSharp methods that any player can trigger over the network, editor tools that set fields that don't exist, broken `.meta` GUID references, texture sets and OBJ meshes.
- **Packs verified bundles.** A `.rbicrate` is a zip with a manifest holding a SHA-256 for every file. Unpacking stops if anything has changed, and double-clicking one opens it on Windows and KDE.
- **Shows live weather** with `rbi weather`: the [EDX Live Weather](edx-live-weather.html) board's 48 places and colours in the terminal, with a 3-day forecast.
- **Prints system information** with `rbi baafetch`, the [Gromfetch](gromfetch.html) idea built in.

## How it's built

- **No runtime dependencies.** JSON, Minecraft's NBT format, PNG and JPEG headers, zips and the web dashboard all use the JDK or small readers written for the project.
- **Safe by default.** Writes are atomic with backup copies, and extraction refuses any path that would leave the target folder. The dashboard sends a strict Content Security Policy and escapes everything it shows.
- **Checked maths.** The structure-placement code is compared against a separate Python implementation on thousands of values.
- **The same output everywhere.** Numbers and reports are formatted the same way regardless of the machine's language settings.

## How it ships

Releases are built automatically, and one command installs the tool on each system: `curl -fsSL https://edx-x11.github.io/rbi/install.sh | sh` on macOS and Linux, or `irm https://edx-x11.github.io/rbi/install.ps1 | iex` in Windows PowerShell. After that, `rbi update` keeps it current. The project website is built from the repository's wiki, with a structure map drawn by `rbi` itself.

The repository also holds a Minecraft data pack, *Marshintine Seasons*, which recolours forests, jungles and plains into seasonal biomes.

## Links

- [Website](https://edx-x11.github.io/rbi/)
- [Source code](https://github.com/Edx-X11/rbi)
- [RBI Archive's own wiki](https://github.com/Edx-X11/rbi/wiki)
