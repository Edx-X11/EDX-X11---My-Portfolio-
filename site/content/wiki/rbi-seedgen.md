---
title: RBI Seedgen
section: Projects
order: 20
project: rbi-seedgen
summary: Minecraft seeds from any text, a seed of the day, and VRChat building blocks.
description: RBI Seedgen makes Minecraft Java Edition seeds from any text, publishes a free seed of the day, and ships E_DX Udon Core and E_DX Studio for VRChat worlds.
---

RBI Seedgen started as a small Minecraft seed generator and is now three things that share one set of rules.

## Seeds

The [website](https://seeds.etworks.xyz/) turns any text into the seed Minecraft: Java Edition would make from it, explains how, and keeps a vault of favourites. A **seed of the day** is the same for everyone, worked out from SHA-256 of the date, and is published as a small JSON API. A Java command and library do the same and export seeds as text, JSON, CSV, `server.properties` or NBT.

## In VRChat

- **RBI Seed Board** shows the seed of the day in a world, makes phrase and random seeds, and shares one with the room.
- **E_DX Udon Core** is the shared code behind all my new world tools: SHA-256 written for UdonSharp, daily seeds every player agrees on without any networking, a seeded random generator, Perlin noise, UUIDs and short codes, a listener events helper, a UI shader and an editor kit that builds world-space boards.
- **E_DX Studio** adds Toon, Glass, Water and Vape shaders, a matcap maker, a normal-map maker, and a synced paint tool in the spirit of the classic building-game paint bucket.

## Tested three ways

The Java library, the website's JavaScript and the UdonSharp code are tested against the same answer files on every push. The C# is compiled with .NET and checked against Python's `hashlib` and `uuid`, Ken Perlin's reference noise, numpy and those files: tens of thousands of checks.

## Links

- [Website](https://seeds.etworks.xyz/) and [source](https://github.com/Edx-X11/seedgen)
- Wiki: [Udon Core](https://github.com/Edx-X11/seedgen/wiki/Udon-Core), [Studio](https://github.com/Edx-X11/seedgen/wiki/Studio), [Seed Board](https://github.com/Edx-X11/seedgen/wiki/Seed-Board)
