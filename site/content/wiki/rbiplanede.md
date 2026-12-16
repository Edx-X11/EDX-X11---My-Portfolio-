---
title: RBiPlaneDE
section: Projects
order: 26
project: rbiplanede
summary: Rose glass for KDE Plasma 6, and the desktop of RBI OS.
description: RBiPlaneDE dresses KDE Plasma 6 in E_DX Rose glass, with Global Themes for night and day, Aero-style window frames, a Rose icon pack, wallpapers, a login screen and a boot splash.
---

RBiPlaneDE is the look of RBI OS, made for KDE Plasma 6 so it works on any Arch or CachyOS desktop today. It is a
set of themes that work together: two Global Themes (Rose for night, Rose Dawn for day, which Plasma switches
between at sunset and sunrise), a Plasma style of blurred, tinted glass for panels and pop-ups, Aero-style glass
window frames, colour schemes, Konsole profiles, an SDDM login screen with a blurred glass card, a splash screen
and a Plymouth boot splash.

It also has a full icon pack, about 240 icons per theme: folders in twelve colours, file types (RBIScript scripts and
.rbicrate archives included), devices, categories, KDE's apps and every RBI app. And five original wallpapers (glass
panes, petals, contours, ribbons and Glasgow rain), each at four times of day, with a dynamic wallpaper plugin that
fades between them through the day.

## How it's made

Nothing is drawn by hand. Python generators read the [E_DX Rose](edx-rose.html) palette and write every SVG, QML
file, colour scheme and picture, so one palette change re-colours the whole desktop. A `--check` mode fails the build
if anything in the repository differs from what the generators would write.

CI installs RBiPlaneDE for a fresh user on Arch Linux and runs a real Plasma session in a container, with KWin
compositing in software. It checks that KWin loaded the window frames and blur, that `rbiplane apply` switched
themes, and takes screenshots of the desktop, the launcher, the login screen and the splash. Every change that
passes becomes a release with an Arch package.

## Links

- [Source code and guide](https://github.com/Edx-X11/RBiPlaneDE)
- [Releases](https://github.com/Edx-X11/RBiPlaneDE/releases)
- [RBI packages](rbi-packages.html): `sudo pacman -S rbiplanede`
