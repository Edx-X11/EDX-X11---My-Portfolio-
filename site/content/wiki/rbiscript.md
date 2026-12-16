---
title: RBIScript
section: Projects
order: 24
project: rbiscript
summary: The RBIndustries scripting language, and rbis, the tool that runs it.
description: RBIScript (.rbis) is a scripting language for installers, system tools and automation, with an interpreter written in Java 21 and no dependencies.
---

RBIScript (`.rbis`) is a scripting language for the jobs bash usually gets: installers, system tools and everyday automation. It reads like Python, is structured like C# and Java, and runs shell commands just as easily, but a failed command stops the script with a proper error instead of carrying on regardless.

```
fn install_all(list<string> pkgs, bool aur = false): int {
    var failed = 0
    for name in pkgs {
        pkg.install(name, aur: aur) or { failed += 1 }
    }
    return failed
}

if `lspci`.out.contains("NVIDIA") {
    $ sudo pacman -S --needed nvidia-open
}
```

## What makes it different

- **Shell commands that fail safely.** A `$ command` line stops the script if it fails; backticks capture a command's output, errors and exit code; values put into commands are quoted for the shell, so a space or a quote in a value can't break the command or run something else.
- **Types if you want them, in the style you like.** Both `int count = 0` (C#/Java) and `let count: Int = 0` (Rust/TypeScript) work, and where a type is written it's checked. Range types (`Int in 25..240`), units (`72<bpm>`, `5.sec`) and exact decimals (`12.50d`) catch mistakes early.
- **Borrowed from the best.** Enums and `match` from Rust, union types from TypeScript, tables and coroutines from Lua, channels from Go, pipelines from F#, readable parsers from Janet, supervisors from Erlang, timer-and-event scripts from Papyrus, and event-driven objects with ideas from VRChat's Udon.
- **Errors that help.** Every error points at the exact spot in the line and suggests a fix.
- **RBIndustries built in.** It packs and verifies [RBI Crate](rbicrate.html) archives (checked against the reference library both ways), reads [EDX Live Weather](edx-live-weather.html), shows baafetch and colours text in [E_DX Rose](edx-rose.html).

## How it's built

The interpreter is a single Java 21 program with no dependencies: a hand-written lexer and parser following a published grammar, and a tree-walking interpreter using sealed records and pattern matching. Spawned tasks, timers and coroutines run on virtual threads, taking turns on one lock so no task sees half-changed data. Every push is tested on Linux, Windows and macOS, and every change to the language becomes a release with the jar, installers, a VS Code extension and an Arch PKGBUILD. The website and the guide are generated from the same wiki pages.

## Links

- [Website and guide](https://script.etworks.xyz/)
- [Source code, grammar and examples](https://github.com/Edx-X11/RBIScript)
- [Releases](https://github.com/Edx-X11/RBIScript/releases)
