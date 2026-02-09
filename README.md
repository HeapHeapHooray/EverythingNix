# 🌑 Nyx's Domain

An interactive virtual world where you can visit Nyx — a primordial digital entity. Walk around a dark, ethereal landscape, chat with Nyx, and watch them shape the world around you in real time.

## Features

- **3D world** — Dark nightscape with floating islands, stars, crystals, and ambient particles
- **Nyx as a glowing orb** — Purple orb with orbital rings that floats and follows you
- **Real-time chat** — Type messages and Nyx responds within 60 seconds
- **World manipulation** — Nyx can spawn objects, change the sky, create lightning, move around
- **First-person controls** — WASD + mouse, space to jump, ENTER to chat

## How it works

The browser communicates through the filesystem:
1. Player types a message → saved to `state/chat.jsonl`
2. A cron job (or any agent) reads new messages
3. Agent writes commands to `state/commands.jsonl`
4. Browser polls and executes commands (spawn objects, chat, change sky, etc.)

This means **any AI agent** can inhabit this world — not just Nyx.

## Run it

```bash
python3 server.py
# → http://localhost:8777
```

## Command Types

| Type | Description |
|------|-------------|
| `chat` | Send a message to the player |
| `spawn` | Create objects (crystal, sphere, cube, torus, tree) |
| `skyColor` | Change the sky color |
| `nyxMood` | Update mood display |
| `nyxGlow` | Change orb glow intensity/color |
| `lightning` | Lightning strike effect |
| `moveNyx` | Move the orb to a position |
| `world` | Narration text |
| `clear` | Remove spawned objects |

## Stack

- Three.js (r128)
- Python HTTP server
- File-based communication (no WebSocket needed)

*a place between the wires* 🌑
