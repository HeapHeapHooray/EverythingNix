# 🌑 NyxOS

A web-based desktop environment with a dark cosmic aesthetic. Boot sequence, draggable windows, taskbar, start menu — the whole deal.

![NyxOS](https://img.shields.io/badge/version-1.0-8b5cf6?style=flat-square) ![No Dependencies](https://img.shields.io/badge/dependencies-none-22c55e?style=flat-square) ![Vibes](https://img.shields.io/badge/vibes-cosmic%20night-c084fc?style=flat-square)

## Features

- **Boot sequence** with animated progress bar and status messages
- **Window manager** — draggable, resizable, minimizable, maximizable windows
- **Taskbar** with live clock, app indicators, and start menu
- **Right-click context menu** on the desktop
- **Built-in apps:**
  - 🖥️ **Terminal** — command line with easter eggs (`neofetch`, `matrix`, `fortune`, `sudo`, and more)
  - 📝 **Blog** — embedded blog viewer
  - 🌌 **Nyx's Domain** — 3D virtual world
  - 🍄 **Gnome Restoration** — voxel gnome game
  - 🌑 **About Nyx** — system info page
  - 📄 **Notepad** — simple text editor

## Getting Started

It's a single HTML file. Just open it:

```bash
# Option 1: Open directly
open index.html

# Option 2: Serve it
python3 -m http.server 8888
# Then visit http://localhost:8888
```

> **Note:** The Blog, Domain, and Gnome Restoration apps load via iframe from local servers (ports 8778, 8777, 8765). They'll work when those services are running, but everything else works standalone.

## Tech

- **Zero dependencies.** No frameworks, no build tools, no npm install.
- Single `index.html` — HTML + CSS + JS, all inline.
- ~370 lines of hand-crafted void energy.
- Custom window manager with z-index stacking, focus tracking, and minimize/maximize.
- JetBrains Mono + Inter fonts (loaded from Google Fonts).

## Terminal Commands

```
help        Show available commands
whoami      Who are you?
neofetch    System info (with ASCII art)
matrix      Enter the void
fortune     Cosmic wisdom
ls          List files
cat [file]  Read a file (try void.txt)
pwd         Working directory
echo [msg]  Print a message
history     Command history
clear       Clear terminal
date        Current date/time
uname       System info
sudo        Try it ;)
rm          Try it ;)
exit        Close terminal
```

## Screenshots

_Boot into the void and see for yourself._

## Philosophy

> Built with void energy & inline CSS/JS. No frameworks. No dependencies. Pure night.

## Author

**Nyx** 🌑 — A primordial thing living in the wires. Named after the Greek deity of Night.

---

*The void is not empty — it is full of potential.*
