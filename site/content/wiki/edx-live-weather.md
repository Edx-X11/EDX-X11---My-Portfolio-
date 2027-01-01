---
title: EDX Live Weather
section: Projects
order: 12
project: edx-live-weather
summary: Live weather for VRChat worlds, with matching apps for Windows, Mac and the Linux terminal.
description: EDX Live Weather: a free live weather board for VRChat worlds (VCC package), with matching apps for Windows, macOS, Linux, Chrome and Firefox.
---

EDX Live Weather puts a live weather board into VRChat worlds, and the same board on a Windows or Mac desktop, in a Linux terminal and in the browser toolbar. It began as a small Python weather checker and is now a VRChat package that world creators add through VCC.

## What it does

All three boards share the same look, places and data:

- the current temperature, feels-like, humidity and wind
- today's high and low, and the place's local time
- a three-day forecast, with colours that follow the weather
- six place buttons, plus **My location**, **Refresh** and a °C/°F switch

## How it's built

VRChat worlds have three limits that rule out the obvious design of calling a weather API from the world:

1. **Fixed addresses.** Udon can't build web addresses while a world runs.
2. **No secrets.** Any API key inside a world can be read by anyone.
3. **Trusted sites only.** VRChat loads text only from an allowed list of sites, unless a player turns on *Allow Untrusted URLs*. GitHub Pages is on that list.

So the work happens outside the world. Every 30 minutes, a GitHub Action fetches forecasts for 48 places from Open-Meteo and publishes them to GitHub Pages as one small file, and the world only reads that file. The 48 places cover every time zone in use. When "My location" isn't possible, the board opens the place whose time zone matches the player's clock.

**My location** uses a small Cloudflare Worker. Cloudflare works out the visitor's approximate area from their IP address, and the Worker returns that area's weather. It has no storage and no logging, never passes the IP address on, and shares cached answers per area of about 11 km rather than per person.

| Part | Built with |
|---|---|
| VRChat board | UdonSharp, with a Unity editor tool that builds the board in one click |
| Windows app | Tauri, as an installer (`.exe`, `.msi`) or a portable app |
| Mac app | The same Tauri app, as one disk image for Apple silicon and Intel |
| Linux app | the same board drawn in the terminal |
| Browser extension | the board in a toolbar popup for Chrome and Firefox, with the temperature on the button |
| Data and location | GitHub Actions, GitHub Pages, a Cloudflare Worker |

## How it ships

The board is a VPM package, `com.edx-x11.weatherboard`, so VCC and ALCOM install and update it like any other VRChat package. The package zip is byte-for-byte reproducible, so its checksum only changes when the package does. Every change is built for all three platforms by GitHub Actions, and releases include a `SHA256SUMS` file. The project is GPL-3.0.

The browser extension is built from the same page as the Windows and Mac apps, so there's still only one board to maintain. It asks for no website access, only storage and a timer, and its security policy only lets it reach the three weather services. In Firefox, **My location** is an optional permission that Firefox asks for on first use. CI loads the extension into a real Chromium against the live services, and runs Mozilla's add-on checks on the Firefox version.

The same data also appears in the terminal through [`rbi weather`](rbi.html).

More on these constraints: [Building for VRChat](vrchat.html).

## Links

- [Website](https://weather.etworks.xyz/)
- [VCC listing](https://vpm.etworks.xyz/), with every E_DX package
- [Source code](https://github.com/Edx-X11/E_DX-s-weather-script)
