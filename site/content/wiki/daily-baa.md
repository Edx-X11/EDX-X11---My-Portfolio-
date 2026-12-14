---
title: Daily Baa
section: Projects
order: 22
project: daily-baa
summary: Find the sheep in six guesses, once a day.
description: Daily Baa is a daily number puzzle (find the sheep from 1 to 100 in six guesses) on the web, in a terminal, and as a shared field in VRChat worlds.
---

A sheep is hiding in a field numbered 1 to 100. You get six guesses, and every guess tells you whether it's higher or lower. Everyone gets the same sheep each day: it comes from SHA-256 of the date, so no server picks it.

- **On the [website](https://guess.etworks.xyz/)**: a 10 by 10 field, streaks and stats kept in your browser, and a spoiler-free result to share.
- **In a terminal**: the `daily-baa` command, with the same daily sheep.
- **In VRChat**: a Sheep Field where a whole instance hunts today's sheep together, synced for late joiners, with each player's tally saved by VRChat's persistence.

It grew out of my first guessing game. The VRChat field is tested against 400 days of the website's sheep and 400 whole games played by the Python version.

- [Play](https://guess.etworks.xyz/) · [Source](https://github.com/Edx-X11/NumberGuessingGame) · [VRChat wiki](https://github.com/Edx-X11/NumberGuessingGame/wiki/VRChat)
