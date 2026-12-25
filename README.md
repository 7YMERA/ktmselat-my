# Mind the Train

Railways Malaysia could have, by **Muhammad Alif Najmi**. Four imagined lines in one place to explore: **KTM Selat**, **LRT Laluan Ipoh**, the **Melaka Heritage Line** and **LRT Elmina**, plus a wishlist map for the Klang Valley. Live at **<https://mindthetrain-my.vercel.app>**.

Plain HTML, CSS and JavaScript, served by Vercel. There is no framework and no build step: edit a file, push to `main`, and the site updates in a minute or two.

> **Independent concepts, not KTMB, Prasarana or government projects.** None of these lines is being built.

> **AI agents:** start with [`CLAUDE.md`](CLAUDE.md) and [`docs/HANDOFF.md`](docs/HANDOFF.md), then read only the README section you need.

![The front page today: a 3D train above the clouds](docs/screens/v32-sky.webp)

The site's main pages are: **[`/`](https://mindthetrain-my.vercel.app)** (the ride), **[`/selat.html`](https://mindthetrain-my.vercel.app/selat.html)** (KTM Selat), **[`/ipoh/`](https://mindthetrain-my.vercel.app/ipoh/index.html)** (LRT Laluan Ipoh), **[`/melaka.html`](https://mindthetrain-my.vercel.app/melaka.html)** (the Melaka tram), **[`/elmina.html`](https://mindthetrain-my.vercel.app/elmina.html)** (LRT Elmina) and **[`/wishlist.html`](https://mindthetrain-my.vercel.app/wishlist.html)** (the Klang Valley wishlist).

---

## Contents

1. [How it started](#how-it-started)
2. [Version history](#version-history)
3. [The lines](#the-lines)
4. [Run it](#run-it)
5. [Repository layout](#repository-layout)
6. [Editing the site](#editing-the-site)
7. [Credits](#credits)

---

## How it started

The first version (23 December 2026) was KTM Selat alone: one paddy-field station on a floating disk, a map, and ten station models. The idea was a railway for the towns along the Strait of Melaka, where every station belongs to its place.

![The first version, with one station in a paddy field](docs/screens/v1-first.webp)

*The first version.*

The idea is still the same. Almost everything else has been rebuilt since.

## Version history

**Current version: 3.2.** The first number changes when the site changes character. The second goes up for a major overhaul or a notable new feature. Small fixes don't get a number. To see a version's changes, run `git show <commit>`.

### Early versions (1.x): KTM Selat, station by station

The stations grew from small models into full ones, and then into whole places.

| A full station | The whole area |
|---|---|
| ![Taiping as a full station](docs/screens/v1-full-station.webp) | ![Port Dickson with its beach and town](docs/screens/v1-whole-area.webp) |

| Version | Date | What changed | Commit |
|---|---|---|---|
| **1.0** | 23 Dec 2026 | **The first showcase.** KTM Selat with its first station models, the map, and the Blender files behind them. | `2db0f44` |
| **1.1** | 23 Dec | **Every station in 3D.** Models compressed so they load on phones. Bagan Datuk is served by bus from Teluk Intan. | `2f2d058`, `33abc11` |
| **1.2** | 23 Dec | **Full stations.** Two tracks, ticket counters and amenities everywhere, and an early concepts page that keeps the old designs. | `e0603b5` |
| **1.3** | 23 Dec | **From orbit.** A scroll from space down to the coast, and a globe for the map. | `eecac35` |
| **1.4** | 23 Dec | **A logo.** A3, picked from a set of sketches. | `053f72e` |
| **1.5** | 23 Dec | **The whole area.** Stations stand in their towns, with close-up stops, entry gates, seats on the platform, priority seats and a route map. | `18b2f02` to `858bf59` |
| **1.6** | 24 Dec | **Pick-up loops.** Roads no longer cut into the stations. LRT Laluan Ipoh becomes a line with its own site. | `10b7ad4`, `935bfda` |
| **1.7** | 24 Dec | **Four phases.** The intro follows the order the line would be built in. | `40d5f9a` |

### Middle versions (2.x): a seat by the window

The opening stops looking like a space film and starts looking like a train.

| The window seat | The front page |
|---|---|
| ![The window seat with its blind down](docs/screens/v2-window-seat.webp) | ![The KTM Selat front page on the satellite map](docs/screens/v2-front-page.webp) |

| Version | Date | What changed | Commit |
|---|---|---|---|
| **2.0** | 24 Dec | **The window seat.** Scroll lifts the blind and the coast goes by, from dawn at Port Klang to night in the north. The first sound: rails, waves, birds and a slow tune, all made in the browser. | `bc355dd` |
| **2.1** | 24 Dec | **A proper front page.** The real satellite map, then all 26 stations on a rail map. The window seat becomes its own ride. Station pages get compact on phones. | `e4f2cc7`, `1c34949` |
| **2.2** | 24 Dec | **From and To.** Pick two stations to light up the trip, plus *Easy from the kerb to your seat*. Both ideas came from looking at KTMB's own site. | `5e5dfaf` |

### Latest version (3.x): Mind the Train

Every line on one site. The front page began as a drawn platform and became a 3D ride.

| A carriage | The Melaka tram |
|---|---|
| ![The LRT Laluan Ipoh carriage with its doors open](docs/screens/v3-carriage.webp) | ![The tram at Melaka Old Town at night](docs/screens/v3-melaka.webp) |

| Version | Date | What changed | Commit |
|---|---|---|---|
| **3.0** | 25 Dec | **One site for every line.** A new front page, LRT Laluan Ipoh brought in from its own site, and a new page for the Melaka tram. The lines get icons: a tiger for Selat, limestone hills for Ipoh and a mouse-deer for Melaka. | `75f90dc`, `2483646` |
| **3.1** | 25 Dec | **Going underground, sort of.** LRT Elmina runs in a green trench, with the park carrying on over the top: three cut-open stations and a scroll from the street to the platform. The Klang Valley wishlist maps the Circle Line, extensions people are asking for and our own ideas, with a new station hidden in a hill at Semenyih. | `d90c1bc` |
| **3.2** | 25 Dec | **A railway in the sky.** The front page is now real 3D. A train with a carriage for each line flies above the clouds from dawn to night, and stops at a floating station for every line. The last station is made of stars. | this commit |

| The new opening | Melaka at sunset |
|---|---|
| ![A yellow train above the clouds, in front of the words Mind the Train](docs/screens/v32-sky.webp) | ![Melaka Old Town station floating at sunset](docs/screens/v32-melaka.webp) |

| LRT Elmina | The Klang Valley wishlist |
|---|---|
| ![Elmina Central Park, cut open to show the train under the park](docs/screens/v31-elmina.webp) | ![Semenyih station inside a green hill](docs/screens/v31-semenyih.webp) |

Tried and dropped along the way (still in git history): the fall from orbit, a scroll through the four building phases, and a hand-drawn map that lost to the real satellite one. The design sheets are on the site, under *Early concepts*.

---

## The lines

### KTM Selat (`selat.html`)

A coastal railway from Butterworth to Iskandar Puteri: about 662 km, 26 stations, four phases. The front page has the map, the rail map and the From and To picker. Then there is a 3D map, a 3D page for each station, the window seat ride, *How it runs* and *Early concepts*.

![Muar station by the river](docs/screens/v3-selat-station.webp)

### LRT Laluan Ipoh (`ipoh/`)

Light rail from Ipoh to Seri Iskandar and UiTM Perak: about 32 km, nine stations, then an express bus to meet KTM Selat at Manjung. It was made in its own repo, by its own builder, and copied in here.

![Tronoh station seen from inside the train](docs/screens/v3-ipoh.webp)

### Melaka Heritage Line (`melaka.html`)

A ground-level tram from Ayer Keroh to the old town: about 11 km and four stops. Two of the stops are in 3D. The street on this page is imagined, not drawn from real buildings.

### LRT Elmina (`elmina.html`)

A neighbourhood railway in an open trench, so parks and streets carry on over the top: about 23 km on two routes that split at Denai Alam. Three stations are in 3D. Selangor is studying its own Kita Selangor Rail Line; this is our idea, not the state's.

### The Klang Valley wishlist (`wishlist.html`)

One satellite map with each new line marked as an official plan, something people are asking for, or our idea. Every request has a source. LRT Bangi–Semenyih has one station in 3D.

---

## Run it

```
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Opening the files directly won't work, because browsers block loading the 3D models from disk.

## Repository layout

| Path | What it is |
|---|---|
| `index.html`, `dream.js` | The front page: the 3D ride, the shared map and every stop |
| `selat.html`, `data.js` | KTM Selat, and its station text and map lines |
| `ipoh/` | LRT Laluan Ipoh, with its own models and pictures |
| `melaka.html` | The Melaka tram |
| `elmina.html`, `wishlist.html` | LRT Elmina and the Klang Valley wishlist |
| `slice.js` | The 3D viewer both of those pages use |
| `models/` | KTM Selat and Melaka stations (GLB), plus `area.glb` with shared trees, houses and cars |
| `icons/`, `stops/`, `fonts/` | Line icons, small station pictures and fonts |
| `concepts/` | Design sheets shown on the early concepts page |
| `earth/`, `map*.jpg` | Globe pictures and the satellite maps |
| `vendor/` | three.js 0.147.0, its loader and the Meshopt decoder |
| `blender/` | Editable Blender files and the scripts that export them |
| `data/` | Clean station and route data (JSON, GeoJSON) |
| `docs/` | Handoff, maps, station renders and the pictures in this README |
| `archive/illustrated-site/` | The earlier flat site, with drawings of all 28 stations |

Vercel leaves out `blender/`, `data/`, `docs/` and `archive/`.

## Editing the site

- **A station's text:** change `data.js` and the matching file in `data/`.
- **A station's model:** read the Blender notes in [`docs/HANDOFF.md`](docs/HANDOFF.md) first. `blender/build.py` overwrites hand edits.
- **A new line:** add a carriage and an island in `dream.js`, then a card, a button, a row in the map list and a path on the map in `index.html`.
- **LRT Laluan Ipoh:** its builder looks after it. The handoff lists what to change when copying in a newer version.
- **A new version:** add a row to the table above and a picture in `docs/screens/`.
- **Before pushing:** look at it at 390 px wide and on a desktop, with the browser console open.

## Credits

Satellite imagery: Esri, Maxar, Earthstar Geographics. Earth: NASA. Malaysia outline: Natural Earth. Station positions on the wishlist map: Wikidata. Fonts on the newer pages: Saira Stencil One, Overpass, Chonburi and Baloo 2, licences in [`fonts/LICENSE.txt`](fonts/LICENSE.txt).
