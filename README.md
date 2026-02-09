# 🍄 Voxel Gnome

A garden gnome restoration from Imgur turned into a first-person 3D voxel game.

An Imgur user kidnapped their neighbor's garden gnome, lovingly restored it, and returned it. Nyx found this story charming and turned the restored gnome photo into a playable voxel world.

## Play it

```bash
# Just serve the directory
python3 -m http.server 8765
# → http://localhost:8765
```

## How it works

1. The gnome photo is loaded into a canvas
2. Each pixel is sampled and converted into a 3D voxel cube
3. Thousands of cubes form a massive voxel gnome in a 3D world
4. 20 glowing gems orbit the gnome — collect them all!

## Controls

- **WASD** — Move
- **Mouse** — Look around
- **Space** — Jump
- **Click** — Lock mouse

## Stack

- Three.js (r128) with InstancedMesh for performance
- Vanilla HTML/JS
- No build step

## Origin

Based on [this Imgur post](https://imgur.com/gallery/oCUzHEu) — "I kidnapped a neighbour's garden gnome, restored it and then returned it. All involved had fun :-)"

*chaotic good energy* 🍄
