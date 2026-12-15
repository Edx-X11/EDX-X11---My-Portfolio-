---
title: Building for VRChat
section: Engineering
order: 31
summary: What VRChat's limits mean for world tools, and how my projects work within them.
description: Building VRChat world tools with UdonSharp: loading web data safely, ownership and sync without surprises, VCC packages, and creating on Linux.
---

VRChat worlds run scripts written in UdonSharp, a subset of C# that compiles to VRChat's Udon virtual machine. Udon is deliberately limited for safety, and many of those limits fail silently rather than with an error. These are the patterns my VRChat projects use to work within them.

## Data from the web

A world can only download text from addresses that are fixed when the world is uploaded, and by default only from a list of trusted sites. It also can't keep a secret: anything inside a world, an API key included, can be read by anyone.

[EDX Live Weather](edx-live-weather.html) handles this by moving the work out of the world:

- A scheduled GitHub Action calls the weather API with its key, and publishes the results as one static file on GitHub Pages, which VRChat trusts.
- The world reads that file from a fixed address. No key ever reaches the world.
- Features that need a live request (**My location**) degrade gracefully: if a player hasn't allowed untrusted URLs, the board picks the place in their time zone and tells them which setting would turn on precise location.

## Networking without surprises

In Udon, changing a synced value without owning the object does nothing, and a value isn't sent until the owner asks for it to be sent. Neither mistake produces an error. My world code follows a few rules:

- **Ownership before changes.** Take ownership, change the value, then request serialisation.
- **Late joiners see the current state.** Anything that matters lives in synced variables, not in one-off network events that people who join later never receive.
- **No public methods by accident.** In Udon, any public method can be called by any player over the network. [RBI Archive](rbi.html)'s world checker finds methods that are exposed this way.

## Packages, not copy and paste

World tools reach creators as VPM packages, so the VRChat Creator Companion (and ALCOM on Linux) installs and updates them like the official SDK. One listing, [vpm.etworks.xyz](https://vpm.etworks.xyz/), carries all of them: [VideoRBI](videorbi.html), its CommonRBI library, the weather board, and the newer tools from [RBI Seedgen](rbi-seedgen.html) (Udon Core, Studio, Atmos weather and day-night, BaaBucks, Punked, Weathered, Blocks & Cel, and the World Kit and World Tools taken from my own cosy world), the retro room props of [RBI UnX WorldTools](rbi-unx-worldtools.html), and the [EDX Days](edx-days.html), [Daily Baa](daily-baa.html) and [Terminal Arcade](edx-terminal-arcade.html) packages. It's rebuilt every ten minutes from each project's own listing, so a release shows up without anyone touching it. The [EDX Live Weather](edx-live-weather.html) package includes a Unity editor tool that builds the board, wires up its scripts and checks the scene in one click. Creators don't have to follow a page of setup steps.

## From one world to every world

My cosy world grew its tools one pass at a time, as scripts written for that one scene. The best of them now live in packages. The door teleporter, Welcome Guide, guestbook, mirror switch, tip jar, supporters board, gacha and room builder were each pulled out and given settings in place of names baked into one scene. Each also gained the features it was missing: remembered choices, a pity timer, local time zones, LODs. The original world keeps working untouched. Its currency, BaaBucks, is shared rather than replaced, because the new wallet reads and writes the same saved key the old gacha does.

## Creating on Linux

My [Arch install script](arch-install-script.html) sets up the whole VRChat creation toolchain on Linux: ALCOM in place of the Windows-only Creator Companion, Unity Hub, VRCX, and SteamVR or Monado for testing in a headset.

## Shared code, tested without Unity

The newer tools share one library, E_DX Udon Core, in the `RBI.Core` namespace beside CommonRBI's `RBI`. Each tool keeps its rules in a plain static class that UdonSharp and ordinary .NET can both compile. On every push, CI compiles those classes with .NET and checks them against answers from somewhere else entirely: Python's `hashlib`, numpy, Ken Perlin's reference noise, or the same test files the project's website and Python code pass. A separate check fails the build on C# that UdonSharp can't compile (generic lists, LINQ, try/catch, static fields) and on buttons wired to events that don't exist. Unity is still needed to see a board render, but the logic is proven before anything is uploaded.

