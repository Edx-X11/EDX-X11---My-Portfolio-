---
title: EDX Screen Terminal Plus
section: Projects
order: 13
project: edx-screen-terminal-plus
summary: A Minecraft server panel that runs from the server folder, with a mod that brings it into the game.
description: EDX Screen Terminal Plus: a free, open-source Minecraft server panel, with a Fabric, Quilt and NeoForge mod that brings it into the game.
---

EDX Screen Terminal Plus is a free, open-source Minecraft server manager in two parts: a web panel you start from your server folder, and a client mod that opens the panel inside the game. Its design draws on Multicraft and Crafty Controller, and on the look of MS-DOS and early Linux consoles.

## What it does

**The panel** runs on Windows 7 to 11, Linux and OpenBSD, and works from the same PC, a phone on the same Wi-Fi, or anywhere over the internet. It covers:

- start, stop and restart, a live console and command box, players, TPS, memory and uptime
- files, plugins and mods, server software, schedules and user accounts with roles
- backups by hand or on a schedule, with the world's saving paused during the copy so the files on disk are consistent
- remote access with HTTPS and FTPS, and router port forwarding through UPnP

**The mod** supports Fabric and Quilt for Minecraft 1.14.4 to 26.4, and NeoForge from 1.20.4. Pressing **J** in game logs in to the panel with the same accounts and roles. In single player, **Host for friends** opens the world to the internet, forwards the port on the router and removes the forward when the world closes.

## How it's built

- **The panel is plain Node.js with no npm dependencies** and no build step. It targets Node 12, so it still runs on Windows 7, and a test enforces that. Each feature lives in its own module.
- **The mod** keeps its screens in plain Java 8 with no Minecraft code, plus one small bridge per Minecraft version and one entry point per loader, so one codebase covers dozens of game versions.
- **The website** includes a click-through demo: the real panel, running against a pretend server in the browser.

## How it's tested

- Unit and end-to-end tests run a real panel against a pretend Paper server, with real HTTPS and FTPS requests.
- GitHub runs them on Windows, Linux and macOS with four Node versions, and on OpenBSD.
- The mod has unit tests on each Minecraft version's own Java, and an integration test against a real panel.
- An in-game test starts a real Minecraft client for every version and loader on a virtual screen, opens every screen of the mod, logs in, hosts a world and saves screenshots.

## Links

- [Website and live demo](https://edx-x11.github.io/EDX-Screen-Terminal-Plus/)
- [Source code](https://github.com/Edx-X11/EDX-Screen-Terminal-Plus)
- [Its own wiki](https://github.com/Edx-X11/EDX-Screen-Terminal-Plus/wiki)
