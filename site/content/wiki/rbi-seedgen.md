---
title: RBI Seedgen
section: Projects
order: 20
project: rbi-seedgen
summary: Minecraft seeds from any text, a seed of the day, and VRChat building blocks.
description: RBI Seedgen makes Minecraft Java Edition seeds from any text, publishes a free seed of the day, and ships ten packages for VRChat worlds, from shared Udon code to weather, a currency, a neon city, weathering, block worlds and a whole world kit.
---

RBI Seedgen started as a small Minecraft seed generator and is now three things that share one set of rules.

## Seeds

The [website](https://seeds.etworks.xyz/) turns any text into the seed Minecraft: Java Edition would make from it, explains how, and keeps a vault of favourites. A **seed of the day** is the same for everyone, worked out from SHA-256 of the date, and is published as a small JSON API. A Java command and library do the same and export seeds as text, JSON, CSV, `server.properties` or NBT.

## In VRChat

- **RBI Seed Board** shows the seed of the day in a world, makes phrase and random seeds, and shares one with the room.
- **E_DX Udon Core** is the shared code behind all my new world tools: SHA-256 written for UdonSharp, daily seeds every player agrees on without any networking, a seeded random generator, Perlin noise, UUIDs and short codes, a listener events helper, a UI shader and an editor kit that builds world-space boards.
- **E_DX Studio** adds Toon, Glass, Water and Vape shaders, a matcap maker, a normal-map maker, and a synced paint tool in the spirit of the classic building-game paint bucket.
- **RBI Atmos** brings weather. Eight weathers fade into each other. Rain and snow fall around each player, Minecraft style. Storms have lightning and thunder, wet ground grows puddles and ripples, and indoor zones keep rooms dry. The sounds are made from scratch, and a daily schedule gives every instance the same weather. Since 1.1 it runs day and night too: a sun that follows the real sky over Glasgow (or anywhere), on a day cycle or real time shared by everyone, a sky with drifting clouds, and baked lighting that blends from day to night (works with Bakery), with sunlight moving through windows, swaying plants, an LED ticker and moods like Rainy night and Neon noir.
- **RBI BaaBucks** is a currency shared with my own world's gacha:
  - Baa Drinks, with a liquid shader that stays level and sloshes
  - a vending machine and a caps stash
  - the Baa Gacha, with odds you set, a pity timer, duplicate refunds and a collection
  - shop items to buy, and daily visit streaks
- **RBI Punked** builds a rainy neon city: windows with a whole room behind each one, lights that come on through the evening, holographic ad pillars everyone sees in sync, neon signs bent from any words, and a wet street that mirrors it all.
- **RBI Weathered** ages a world: paint that chips off edges, rust and its streaks, grime, plaster peeling off brick and faded enamel, all on one Age slider that an in-world controller moves for everyone. Its Workshop is a build mode where players arrange furniture on a grid, saved between visits.
- **RBI Blocks & Cel** builds block landscapes from original pixel tiles, with glass that joins into windows and water that gets deeper, plus cel shading with outlines for any model and floors that never visibly repeat.
- **RBI World Kit** is 27 pieces taken out of my cosy world and reworked for any world:
  - doors with a fade, a Welcome Guide with Night Mode, and a guestbook that shows times in each visitor's own time zone
  - mirrors that pause when you leave, a tip jar and a live supporters board for VRChat's creator economy
  - lamps, moods, curtains, seats, a stage that carries your voice, clocks and a fish tank
  - settings that each player's world remembers
- **RBI World Tools** is for the editor: a LOD generator and fixer, a room builder, a light probe grid and a texture painter.

## Tested three ways

The Java library, the website's JavaScript and the UdonSharp code are tested against the same answer files on every push. The C# is compiled with .NET and checked against Python's `hashlib` and `uuid`, Ken Perlin's reference noise, numpy and those files: tens of thousands of checks.

## Links

- [Website](https://seeds.etworks.xyz/) and [source](https://github.com/Edx-X11/RBI-Seedgen)
- Wiki: [Udon Core](https://github.com/Edx-X11/RBI-Seedgen/wiki/Udon-Core), [Studio](https://github.com/Edx-X11/RBI-Seedgen/wiki/Studio), [Seed Board](https://github.com/Edx-X11/RBI-Seedgen/wiki/Seed-Board), [Atmos](https://github.com/Edx-X11/RBI-Seedgen/wiki/Atmos), [BaaBucks](https://github.com/Edx-X11/RBI-Seedgen/wiki/BaaBucks), [Punked](https://github.com/Edx-X11/RBI-Seedgen/wiki/Punked), [Weathered](https://github.com/Edx-X11/RBI-Seedgen/wiki/Weathered), [Blocks & Cel](https://github.com/Edx-X11/RBI-Seedgen/wiki/Blocks-and-Cel), [World Kit](https://github.com/Edx-X11/RBI-Seedgen/wiki/World-Kit), [World Tools](https://github.com/Edx-X11/RBI-Seedgen/wiki/World-Tools)
