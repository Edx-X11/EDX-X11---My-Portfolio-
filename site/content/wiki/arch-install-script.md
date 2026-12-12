---
title: E_DX's Arch Install Script
section: Projects
order: 15
project: arch-install-script
summary: A one-shot Arch Linux installer for gaming, VR and VRChat creation.
description: E_DX's Arch Install Script: a one-shot Arch Linux installer for KDE Plasma, NVIDIA drivers, Steam, VR headsets and VRChat creation tools.
---

A single script that turns the official Arch Linux ISO into a finished KDE Plasma desktop, ready for gaming, VR and VRChat creation. Version 3 is called *Blood Moon*, after its desktop theme. It checks the hardware first and picks drivers and audio settings to match.

## What it sets up

| Area | What you get |
|---|---|
| Base system | Btrfs with separate subvolumes, Snapper snapshots in the boot menu, zram swap, the regular and LTS kernels |
| Desktop | KDE Plasma 6 on Wayland, with the *Blood Moon* theme: a rose and plum colour scheme, floating top bar, dock, desktop clock and system rings |
| Graphics | Detected automatically: current NVIDIA drivers for RTX 20-series cards and newer, the legacy driver for older NVIDIA cards, Mesa and Vulkan for AMD and Intel, and hybrid laptop graphics |
| Audio | PipeWire, with fixes chosen for the hardware: laptop sound firmware, no popping on desktops, and audio that stays on while a VR headset is plugged in |
| Gaming | Steam, Gamemode, MangoHud, Gamescope and ProtonUp-Qt |
| VRChat creation | ALCOM, Unity Hub and VRCX |
| VR | SteamVR fixes, Envision for Monado, WiVRn for wireless headsets, and udev rules for HTC VIVE hardware |
| My own tools | [Gromfetch](gromfetch.html) in every new terminal, and the [weather checker](edx-live-weather.html) in the app menu |

## How it's built

The installer is Bash, with the desktop theme written for KDE Plasma (including QML for the panel widgets). Every optional part can be switched off with an environment variable, such as `INSTALL_VR=0`. Optional pieces never stop the install: anything that fails is listed at the end and saved to a log, and what the hardware check found is saved for later.

The script shows what hardware it found, asks for the disk, username and passwords, and confirms before wiping anything. The theme applies itself at the first login, and can be re-applied or given a new wallpaper with one command.

## Links

- [Source code](https://github.com/Edx-X11/E_DX-s-Arch-install-Script)
