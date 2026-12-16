---
title: RBI OS
section: Projects
order: 25
project: rbi-os
summary: The RBI Kernel, a kernel written in RBIScript, and the plan for the RBI OS desktop.
description: RBI OS is RBIndustries' operating system. Its first part is the RBI Kernel, a kernel written in RBIScript that boots on UEFI and BIOS PCs through Limine.
---

RBI OS is RBIndustries' operating system. Its first part, the **RBI Kernel**, is a kernel written entirely in
[RBIScript](rbiscript.html). `rbis build` compiles it straight to x86-64 machine code, with no C and no runtime
underneath. It boots through the Limine bootloader on UEFI and BIOS PCs, draws an [E_DX Rose](edx-rose.html)
screen, takes keys from a UK keyboard and runs the `rbi>` shell.

```
rbi> mem
Physical memory: 208 MiB free of 254 MiB
rbi> cpuinfo
Vendor:  AuthenticAMD (highest leaf 13)
Model:   QEMU Virtual CPU version 2.5+
rbi> echo "hi" £5 @ #
"hi" £5 @ #
```

## What the kernel does

- **Screen:** an E_DX Rose framebuffer console with the RBI 8x8 font, £ and ¬ included, mirrored to the serial port.
- **Interrupts and a timer:** a 256-entry interrupt table, kernel panics that name the fault and its address, the
  8259 PIC, and a timer ticking 100 times a second.
- **Keyboard:** PS/2, read in its interrupt into a ring buffer, with the UK layout by default and US as an option.
- **Memory:** a page allocator built from Limine's memory map.
- **Shell:** `help`, `about`, `mem`, `uptime`, `cpuinfo`, `echo`, `layout`, `clear` and `reboot`.

## How it's built and tested

The kernel is about 900 lines of RBIScript across one file per part (console, interrupts, PIC, timer, keyboard,
keymaps, memory, shell). Growing RBIScript into a language a kernel can be written in meant adding a compiler to
it. The compiler covers structs with methods, `match`, constant tables, `@interrupt` handlers that it writes the
entry stubs for, and a full x86-64 assembler whose output is checked byte for byte against GNU `as`.

Every change is tested two ways. The keymaps, memory manager and shell are compiled as ordinary Linux programs and
their output checked line by line. Then CI boots the image in QEMU on BIOS and on UEFI, presses real keys in the
shell through QEMU's monitor, and checks every answer and the colours on screen. Every change to the kernel that
passes becomes a release with the bootable ISO. Images can be signed for Secure Boot, with the kernel and its
config pinned by BLAKE2b hash so a changed kernel is refused.

The code is MIT and written fresh: hardware documentation and other kernels' sources are read to learn from, and
GPL code is never copied in.

## What's next

For the kernel, one QEMU-tested step at a time: user mode with its own page tables and an ELF loader, a kernel
heap, a scheduler, a RAM disk, then PCI and NVMe storage.

For RBI OS as a whole: a desktop operating system on CachyOS and Arch, with the linux-rbios kernel, the RBI Kernel in
its boot menu as a diagnostics tool, and E_DX's desktop and apps. The desktop parts have started:
[RBiPlaneDE](rbiplanede.html) (the look), [RB-Term](rb-term.html) (the terminal, which can talk to the RBI Kernel
over its serial port), [RB-Files](rb-files.html) (the file manager), and the [RBI packages](rbi-packages.html)
repository that installs them all with `sudo pacman -S rbi-desktop`. They come together in **RBI OS live**, a preview
ISO: it boots straight into KDE Plasma dressed in RBiPlaneDE (with its dynamic wallpaper), with RB-Term, RB-Files and
the RBI apps, and an **Install RBI OS** icon that runs E_DX's Arch install script. CI builds it with archiso and boots it
in QEMU on BIOS and UEFI until the desktop draws. It runs Arch's own kernel for now: linux-rbios, CachyOS's
repositories and a Calamares installer come later.

## Links

- [Source code, kernel and guide](https://github.com/Edx-X11/RBI-OS-)
- [Wiki](https://github.com/Edx-X11/RBI-OS-/wiki)
- [Releases](https://github.com/Edx-X11/RBI-OS-/releases)
- [RBIScript's bare-metal guide](https://script.etworks.xyz/bare-metal.html)
