---
title: VideoRBI
section: Projects
order: 18
project: videorbi
summary: Synced video players for VRChat worlds.
description: VideoRBI: synced video players for VRChat worlds, with playlists, queues, livestreams, AudioLink and access control, installed through the VRChat Creator Companion.
---

VideoRBI is a set of video players for VRChat worlds. Everyone in an instance watches the same video at the same moment, and world creators get playlists, queues, livestreams, AudioLink and access control without writing any code. It's styled in [E_DX Rose](edx-rose.html), with neutral Gray and Black profiles for worlds that want something quieter.

## What it does

- **Synced and local players**: a full synced player, a simple one, and local-only players on either of VRChat's video engines (AVPro or Unity video).
- **Playlists and queues**: ready-made playlists with a catalogue, and a queue players can add their own links to.
- **Livestreams and videos in one player**, switching between the two video engines automatically when one can't play a link.
- **Access control**: limit who can change the video to the instance owner, the master, the first person to join, a whitelist, or anyone.
- **Screens and audio**: screens sized to the video, audio profiles with fade zones and 2D/3D switching, AudioLink, and VRSL DMX for lighting rigs.

## How it's built

VideoRBI started as a fork of Texelsaur's MIT-licensed VideoTXL. It has since been renamed, restyled and given its own shared library, **CommonRBI** (events, access control, debug panels, player zones and editor helpers), so it needs nothing from the original packages. VideoTXL's copyright notice stays, as its licence requires; CommonRBI is entirely new code.

Both packages are installed through the VRChat Creator Companion, from VideoRBI's own listing or from [vpm.etworks.xyz](https://vpm.etworks.xyz/) with everything else. A check that runs without Unity makes sure every asset has its metadata, no two assets share an ID and every reference points at something that exists, and CI runs it on every pull request. Releases are one button in GitHub Actions: it builds reproducible package zips, publishes the release and updates the website and listing.

The VRChat limits behind this are on [Building for VRChat](vrchat.html).

## Links

- [Website](https://videorbi.etworks.xyz/)
- [Source code](https://github.com/Edx-X11/VideoRBI)
- [VideoRBI's own wiki](https://github.com/Edx-X11/VideoRBI/wiki)
