---
title: RBI packages
section: Projects
order: 29
project: rbi-packages
summary: A pacman repository with everything RBI, built every day.
description: The RBI package repository lets Arch Linux and CachyOS install RBiPlaneDE, RB-Term, RB-Files, RBIScript and the rest of RBI with pacman.
---

The RBI package repository puts everything RBI one `pacman` away on Arch Linux and CachyOS:
[RBiPlaneDE](rbiplanede.html), [RB-Term](rb-term.html), [RB-Files](rb-files.html), [RBIScript](rbiscript.html),
[the RBIndustries Archive](rbi.html), [Gromfetch](gromfetch.html), [EDX Quill](edx-quill.html),
[RBI Crate](rbicrate.html), [E_DX Rose](edx-rose.html) and the [RBI Kernel](rbi-os.html). `rbi-desktop` installs the
lot.

```ini
[rbi]
SigLevel = Optional TrustAll
Server = https://github.com/Edx-X11/rbi-packages/releases/download/repo
```

## How it works

Each package is a PKGBUILD. Every day, and on every change, GitHub Actions moves each one to its project's latest
release, fills in the checksums, builds whatever is new with `makepkg` in a clean Arch Linux container (running each
package's tests), adds it to the database with `repo-add`, and uploads it to a GitHub release that pacman reads as
its server.

Then a second, fresh Arch container adds the repository the way the instructions say, installs everything, and uses
it: it runs `gromfetch`, `rbis`, `rbiplane` and `rb-files`, lists RB-Term's profiles, and boots the RBI Kernel from
its package in QEMU until it reaches the `rbi>` prompt.

The packages aren't signed with a key yet, which is why `SigLevel` accepts them without one.

## Links

- [Source code and PKGBUILDs](https://github.com/Edx-X11/rbi-packages)
- [The repository's release](https://github.com/Edx-X11/rbi-packages/releases/tag/repo)
