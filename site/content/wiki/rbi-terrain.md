---
title: RBI Terrain
section: Projects
order: 11
project: rbi-terrain
summary: A terrain editor for real and made-up places, with exports for games, 3D tools and printers.
description: How RBI Terrain fetches real places from open map data, makes up landscapes, lets you sculpt them, and exports to Minecraft, Unity, Unreal, Godot, Roblox, Blender and 3D printers.
---

RBI Terrain is a desktop app for shaping land. Start from a real place or let it make one up, change it by hand, then take it into a game, an engine, a 3D tool or a printer.

## Where land comes from

- **Real places.** Search by name, paste coordinates or a map link, or drag a relief map. It fetches ground height from the Terrain Tiles open dataset, and roads, buildings, woods and water from OpenStreetMap. Lochs are laid level and the sea is filled in from the coastline. Where Scotland has been surveyed by laser, small places use those heights instead, every metre or less, so streets, banks and ditches show.
- **Made-up places.** Highlands, hills, mountains, islands, desert or a flat sheet. Hundreds of thousands of simulated raindrops then wash gullies into the slopes, so the land looks weathered.

## Shaping it

There are tools to raise, lower, smooth, flatten and roughen the ground, rain on it, let scree slide, cut terraces, paint what covers it and fill hollows with water. Undo keeps only the squares of ground each change touched, so a long session fits in memory.

## Taking it somewhere

| For | It makes |
|---|---|
| Minecraft: Java Edition 1.21 and newer | A world for the saves folder, or a `.schem` schematic |
| Unity and VRChat | A `.rbiterrain` for the E_DX tool in the Creator Companion, or height maps |
| Godot 4 | A project that plays straight away |
| Roblox | A model that builds the land as smooth terrain |
| A web browser | One page with the land in 3D, which works with no internet |
| Unreal and others | 16-bit height maps, a colour picture and a mask for each kind of ground |
| Blender and other 3D tools | glTF or OBJ |
| 3D printers | A solid STL with a flat base |

Which Minecraft blocks it uses is one JSON file, so anyone can add a look of their own.

## One program for old and new computers

The app is under half a megabyte and has no dependencies. It's compiled for Java 8, the last version that runs on Windows 7 and 8, and it draws its 3D view with the processor alone: its own triangle filler, shadows, haze and levels of detail, split across every core. That means no graphics drivers to go wrong. While the view moves, it lowers its own sharpness to stay smooth on slow machines.

Every change is tested on Java 8 and Java 21, and GitHub's machines open the finished app on Windows, macOS and Linux before a release goes out. [How I ship software](shipping.html) has more on that.

## Links

- [Website, with Loch Lomond in 3D](https://terrain.etworks.xyz/)
- [Downloads](https://github.com/Edx-X11/RBI-Terrain/releases/latest)
- [Guide](https://github.com/Edx-X11/RBI-Terrain/wiki)
- [Source code](https://github.com/Edx-X11/RBI-Terrain)
