---
title: Gromfetch
section: Projects
order: 16
project: gromfetch
summary: A fast system-information tool in C for Linux, Mac and Windows.
description: Gromfetch: a fast neofetch alternative written in C for Linux, macOS and Windows. One static binary that shows your OS, CPU, memory and every GPU.
---

Gromfetch prints a short summary of the computer it runs on (operating system, kernel, uptime, processor, cores, memory and every graphics card) the moment a terminal opens. It's my take on Neofetch, written to start instantly.

```text
------------------------------------------------
OS: Arch Linux x86_64
Kernel: 6.18.4-arch1-1
Uptime: 2 days 7 hours 33 minutes
CPU: AMD Ryzen 7 7800X3D 8-Core Processor
Cores: 8 (16 threads)
Memory: 31944 MB
GPU: NVIDIA Corporation AD107 [GeForce RTX 4060]
------------------------------------------------
```

## What makes it different

- **Instant.** Native C, with no interpreter to start.
- **Linux, macOS and Windows from one source file**, with the same output on each.
- **No dependencies.** The Linux build is fully static, and the Mac and Windows programs need nothing installed.
- **Every graphics card**, including a laptop's dedicated card when no screen is attached to it.
- **One-click Windows install** that adds it to Windows Terminal with a matching colour scheme, without administrator rights.

## How it ships

Releases include static Linux binaries for PCs and for ARM boards such as the Raspberry Pi, one Mac program for Apple silicon and Intel, and a Windows `.exe`. A PowerShell one-liner installs it on Windows, and the [Arch install script](arch-install-script.html) sets it up in every new terminal. The same idea lives on as `rbi baafetch` in [RBI Archive](rbi.html).

## Links

- [Source code and downloads](https://github.com/Edx-X11/Gromfetch)
