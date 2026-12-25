# Mind the Train

Railways Malaysia could have: KTM Selat, LRT Laluan Ipoh and the Melaka tram, by Alif Najmi. Independent concepts, not official projects.

Run it with `python3 -m http.server`, then open `index.html`. The notes below are about KTM Selat, in `selat.html`.

# KTM Selat

A concept railway along the Strait of Melaka, with a 3D showcase of its stations. An independent idea by Najmi, not a KTMB or government project.

**Site flow:** front page with the real globe and a rail map of every station, an optional window-seat ride with sound, globe map, then a station in its surroundings, with close-up stops, a route line and a small map of Malaysia. An early design concepts page shows how the stations took shape. "How it runs" explains the trains and the Melaka Heritage Line.

## Run it

It is a static site with no build step.

```
python3 -m http.server 8000
```

Open http://localhost:8000. Opening `selat.html` directly will not work, because browsers block loading the models from disk.

## Deploy

Import the repo in Vercel with framework preset **Other**, no build command, output directory **/**. `.vercelignore` keeps the Blender files and docs off the site.

## What is where

| Path | What it is |
|---|---|
| `selat.html` | The whole site: styles, views and viewer code |
| `data.js` | Station text, map positions, route lines, thumbnails |
| `models/` | 3D stations exported from Blender (GLB), plus `area.glb` with shared trees, houses and cars |
| `concepts/` | Pictures on the early design concepts page |
| `earth/` | Earth pictures for the globe, from NASA |
| `map.jpg` | Satellite map, credit Esri, Maxar, Earthstar Geographics |
| `vendor/` | three.js 0.147.0, its loader, and the Meshopt decoder |
| `logo.svg` | The logo |
| `share.jpg`, `icon.svg`, `icon-180.png` | Link preview picture and icons |
| `blender/blend/` | Editable Blender files |
| `blender/build.py` | Turns a draft into a `.blend`, a GLB and a render |
| `blender/shrink.mjs` | Compresses the GLBs for the web |
| `data/` | Clean station and route data (JSON, GeoJSON). The Malaysia outline is from Natural Earth, public domain |
| `docs/` | Handoff, maps and renders |
| `archive/illustrated-site/` | The earlier flat site, with drawings of all 28 stations |

Start with [docs/HANDOFF.md](docs/HANDOFF.md).
