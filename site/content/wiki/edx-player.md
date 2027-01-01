---
title: EDX Player
section: Projects
order: 11
project: edx-player
summary: One player for music, videos, radio, podcasts, streaming services and torrents.
description: How EDX Player brings files, radio, podcasts, YouTube, Spotify and torrents into one window, with a mixer, visualisers and RBIScript themes.
---

EDX Player puts everything you listen to or watch in one window: your own files, radio stations, podcasts, YouTube, SoundCloud, Mixcloud, Spotify and torrents.

## What it does

- **Searches everywhere at once.** One box asks Audius, Mixcloud, the Live Music Archive, radio, podcasts and libraries of free music, and YouTube and Spotify once you add them.
- **Mixes.** Two decks blend songs into each other, match their speed, and share an equaliser and a mixer.
- **Draws.** MilkDrop presets, plus visualisers written in GLSL or [RBIScript](rbiscript.html).
- **Remembers.** Podcasts, mixes and films carry on from where you stopped.
- **Tells VRChat.** What's playing can appear in a chat bubble over OSC.

Three original songs come with it.

## How it's built

The engine is a Go program that uses only the standard library. It serves the player to its own window and nowhere else: websites and other programs can't use it. The torrent client, the radio tag reader and the encrypted settings store are its own code.

The same engine runs inside the Android and iPhone apps. On iPhone, where a web page sleeps as soon as the screen goes off, a small Swift player takes over the queue and the page catches up later.

Themes, plug-ins and visualisers are RBIScript, and a theme can rearrange the whole window.

## How it's tested

More than 160 checks drive the finished program in a browser for every change. GitHub's machines also open the real Windows and Mac downloads, play a song and listen for sound, and the phone apps are tried on emulators. The guide has [a list of what has been tried and what hasn't](https://github.com/Edx-X11/EDX-Player/wiki/Getting-Started#what-has-been-tried).

## Links

- [Website](https://edx-x11.github.io/EDX-Player/)
- [Web version](https://edx-x11.github.io/EDX-Player/app/)
- [Downloads](https://github.com/Edx-X11/EDX-Player/releases/latest)
- [Guide](https://github.com/Edx-X11/EDX-Player/wiki)
- [Source code](https://github.com/Edx-X11/EDX-Player)
