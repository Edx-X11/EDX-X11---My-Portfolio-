---
title: Thistledown
section: Projects
order: 12
project: thistledown
summary: A chat app with no server of its own, and IRC, Matrix, XMPP and Twitch chat in the same window.
description: How Thistledown keeps spaces, calls and files between friends with no server of its own, and brings IRC, Matrix, XMPP and Twitch chat into the same window.
---

Thistledown is a group chat app that works the way people expect, with spaces, channels, voice, video and screen sharing, but with no company's server in the middle. What you send goes straight to your friends' devices.

## How it works with no server

- **Spaces live on their members' devices.** Each message is a signed event. When two people are online together, their devices compare lists and swap what's missing.
- **Devices find each other** over the local network, and through public Nostr relays that only see sealed data. Text can travel by relay when two networks won't connect. Files and calls only ever go directly.
- **Your account is a key** made on your own device. There's no email address or phone number, and a backup file moves it to another device.
- **A spare computer can help.** A copy running as a keeper stays on and holds messages and files for a space while everyone's asleep.

## Other networks in the same window

| Network | What works |
|---|---|
| IRC | A full client with SASL, server history, replies and reactions. Your own computer can carry it to your phone. |
| Matrix | Rooms and private chats on any server. Encrypted rooms can't be read yet. |
| XMPP | Rooms, private chats and the server's archive. OMEMO can't be read yet. |
| Twitch | Any channel's chat with its emotes, without an account. |

## Made to be changed

Themes, profile cards and bots are written in [RBIScript](rbiscript.html), running in the same interpreter as the Thistle browser. A theme can change how things look and nothing else: its CSS can't load anything from the web.

## How it's built

The app is plain JavaScript with no framework. A small Go program, using only the standard library, serves it to the device, keeps an encrypted folder and carries the connections a web page can't make. The same page is the web version. Every release is tested with several copies talking to each other, over stand-in relays and servers.

It's young, and nobody outside the project has reviewed its security yet. The [wiki](https://github.com/Edx-X11/Thistledown/wiki/Privacy-and-Security) says plainly what it does and doesn't protect.

## Links

- [Website](https://edx-x11.github.io/Thistledown/)
- [Web version](https://edx-x11.github.io/Thistledown/app/)
- [Downloads](https://github.com/Edx-X11/Thistledown/releases/latest)
- [Guide](https://github.com/Edx-X11/Thistledown/wiki)
- [Source code](https://github.com/Edx-X11/Thistledown)
