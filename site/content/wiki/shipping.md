---
title: How I ship software
section: Engineering
order: 30
summary: Releases, installers, checksums, updates and app stores, done the same way across every project.
---

Code on GitHub isn't software anyone can use yet. These are the habits my projects share for getting from a commit to something people can install with confidence. [EDX Quill](edx-quill.html) follows all of them, so it's the example throughout.

## Every merge is a release

Merging to the main branch starts a release workflow in GitHub Actions. The version number comes from the run, so nobody has to remember to bump it, and the release notes list every merged pull request. If any part of the build or its tests fails, nothing is published.

## Packages for every system people use

Each project ships in the formats its users expect, not one archive for everybody:

| System | EDX Quill ships |
|---|---|
| Windows | a per-user `.msi` that needs no administrator, and a portable `.zip` |
| macOS | separate `.dmg` files for Apple silicon and Intel Macs |
| Linux | AppImage, `.deb`, `.tar.gz`, Flatpak and snap |
| Anywhere else | a plain `.jar` |

Java is bundled with `jpackage`, so nobody has to install a runtime first. [EDX Screen Terminal Plus](edx-screen-terminal-plus.html) does the same with Node.js, including a separate build for Windows 7.

## Tested where it will run

Unit tests run on every push, but they can't tell you whether an installer works. So CI also does what a user would:

- installs each EDX Quill package on a real Windows, macOS (both chip types) and Linux machine, starts it, and converts sample documents with it
- installs the Flatpak and the snap inside their sandboxes and saves a file, which once caught a bug where saving to the home folder failed inside a snap
- starts a real Minecraft client for every version and loader [EDX Screen Terminal Plus](edx-screen-terminal-plus.html)'s mod supports, and opens every screen

## Checksums for everything

Every release includes a `SHA256SUMS` file. Updaters check each download against it before installing anything, and [RBI crates](rbi.html) carry a SHA-256 for every file inside them. The [EDX Live Weather](edx-live-weather.html) package is built byte-for-byte reproducibly, so its checksum only changes when its contents do.

## Updates that respect the user

A downloaded copy of EDX Quill checks for a new version once a day. It downloads in the background, verifies the checksum and installs when the app closes. People choose whether it asks first, installs by itself, only tells them, or never checks. A copy installed through a store or package manager doesn't fight it: EDX Quill notices and leaves updating to the store.

## App stores and package managers

After each release, a workflow writes the listing for each store from that release's files and checksums. It then installs the result on a real system before publishing:

| Store | How it's published |
|---|---|
| Homebrew | a cask in my own tap, `edx-x11/tap` |
| winget | a pull request to Microsoft's package repository, opened automatically |
| Flathub | a manifest pinned to the release tag, built by Flathub itself |
| Snap Store | an upload of the tested snap |
| AUR | a `PKGBUILD` built and installed in an Arch container |
| VCC | a VPM listing on GitHub Pages ([EDX Live Weather](edx-live-weather.html)) |
| Firefox add-ons | a copy signed by Mozilla with each release ([EDX Live Weather](edx-live-weather.html)'s extension) |

Homebrew and VCC are live. The winget listing is waiting for Microsoft's review, and Flathub, the Snap Store and the AUR are next.

## Documentation with every project

Each README is written for the person installing the software, and the larger projects have full wikis. EDX Quill's wiki lives in its repository and GitHub Actions publishes it, so documentation is reviewed in the same pull request as the code it describes. RBI Archive goes a step further: its website is generated from its wiki pages, so the two can't disagree.
