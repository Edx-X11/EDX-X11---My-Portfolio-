---
title: RB-Term
section: Projects
order: 27
project: rb-term
summary: A terminal for Linux, Windows, Mac and the RBI Kernel, in E_DX Rose.
description: RB-Term is a terminal for Linux, Windows and macOS with tabs, splits, a drop-down mode and glass, and profiles for the shell, RBIScript and the RBI Kernel's serial console.
---

RB-Term is the terminal of [RBiPlaneDE](rbiplanede.html) and RBI OS. It runs your shell, the
[RBIScript](rbiscript.html) REPL and the [RBI Kernel](rbi-os.html)'s console in tabs and splits, in
[E_DX Rose](edx-rose.html), with a see-through background that KDE Plasma, Windows 11 and macOS blur, and a drop-down mode
that F12 shows and hides.

Its profiles are built around RBI: one boots the RBI Kernel in QEMU with its serial console in the tab, one opens a
serial port to a real PC running it, one connects to QEMU over TCP. The kernel sends its colours as terminal codes and
reads keys from the serial port, so its prompt looks and works the same in RB-Term as on its own screen.

## How it's made

The screen is drawn by libvterm (the library behind Neovim's terminal) under a C++ core with no Qt in it: programs
run in a pseudo-terminal through `forkpty` on Linux and macOS and ConPTY on Windows, serial ports and TCP sockets are channels
too, and the profiles and settings live in one INI file. The window is Qt 6.

The core has its own tests, which type into a real shell on Linux and macOS and into `cmd` through ConPTY on Windows. CI builds
the window on Arch Linux, Windows and macOS, runs a colour demo, takes a screenshot and checks it for the palette's colours.
Every change that passes becomes a release with a Windows installer, a Mac disk image and an Arch package.

## Links

- [Source code and guide](https://github.com/Edx-X11/-RB-Term)
- [Wiki](https://github.com/Edx-X11/-RB-Term/wiki)
- [Releases](https://github.com/Edx-X11/-RB-Term/releases)
