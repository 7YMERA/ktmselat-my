<div align="center">

<a href="https://mindthetrain-my.vercel.app"><img src="docs/clips/sky-ride.webp" width="100%" alt="The words Mind the Train in the sky. A yellow train flies through the clouds, past Port Dickson and Ipoh stations"></a>

# Mind the Train

**Railways Malaysia could have, dreamed up by Muhammad Alif Najmi.**

**[Ride it live](https://mindthetrain-my.vercel.app)**

[KTM Selat + KBK](https://mindthetrain-my.vercel.app/ktmkbk) · [LRT Laluan Ipoh](https://mindthetrain-my.vercel.app/ipoh) · [KBK](https://mindthetrain-my.vercel.app/ktmkbk#kbk) · [Melaka tram](https://mindthetrain-my.vercel.app/melaka) · [LRT Elmina](https://mindthetrain-my.vercel.app/elmina) · [Putrajaya Monorail](https://mindthetrain-my.vercel.app/putrajaya) · [Klang Valley wishlist](https://mindthetrain-my.vercel.app/wishlist)

The big three: **Mind the Train** · [KakiLima](https://kakilima-my.vercel.app), safer streets · [7YMERA](https://7ymera.github.io), my portfolio

</div>

### Watch the trailer

[![Port Dickson station by the sea, with a train at the platform](trailer/poster.jpg)](https://mindthetrain-my.vercel.app/#trailer)

*Click the picture for the trailer: 40 seconds, with sound. The file itself is [here](trailer/mind-the-train.mp4).*

### Take the tour

[![A tour of the site: the train flies through clouds, the map crosses from the peninsula to Borneo and drops into a station, then the coast ride, LRT Elmina, the Melaka tram and the Putrajaya Monorail](docs/gif/showcase.gif)](docs/showcase/mind-the-train.mp4)

*Click it for the full-size video, 28 seconds.*

Six imagined railways in one place to explore, every one with stations in 3D. Everything that moves on this page is the real site, recorded.

| Click a line and fly there | Malaysia, day and night |
|---|---|
| ![Clouds roll in, a train bursts out of them, and the next page appears](docs/gif/flight.gif) | ![The map zooms out from the west coast to all of Malaysia, then night falls](docs/gif/malaysia.gif) |
| **KBK, from Kuching to Kota Kinabalu** | **LRT Elmina, down through the park** |
| ![The KBK line drawing itself across Sarawak and Sabah](docs/gif/kbk.gif) | ![The view sinks from a playground to a train platform below it](docs/gif/elmina.gif) |

Plain HTML, CSS and JavaScript, served by Vercel. There is no framework and no build step: edit a file, push to `main`, and the site updates in a minute or two.

> **Independent concepts, not KTMB, Prasarana or government projects.** None of these lines is being built.

> **AI agents:** start with [`CLAUDE.md`](CLAUDE.md) and [`docs/HANDOFF.md`](docs/HANDOFF.md), then read only the README section you need.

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

**Current version: 3.17.** The old versions below were started up again from git and recorded, so you can watch them move. The first number changes when the site changes character. The second goes up for a major overhaul or a notable new feature. Small fixes don't get a number. To see a version's changes, run `git show <commit>`.

### Early versions (1.x): KTM Selat, station by station

The stations grew from small models into full ones, and then into whole places.

| 1.3, from orbit | 1.7, four phases |
|---|---|
| ![A fall from space down to the Malaysian coast](docs/gif/v1-from-orbit.gif) | ![The line growing along the coast, one phase at a time](docs/gif/v1-phases.gif) |

| 1.2, a full station | 1.5, the whole area |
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

| 2.0, the window seat | 2.2, From and To |
|---|---|
| ![The blind lifts and the coast goes by outside the window](docs/gif/v2-window-seat.gif) | ![The satellite map and the rail map of 26 stations](docs/gif/v2-rail-map.gif) |

| Version | Date | What changed | Commit |
|---|---|---|---|
| **2.0** | 24 Dec | **The window seat.** Scroll lifts the blind and the coast goes by, from dawn at Port Klang to night in the north. The first sound: rails, waves, birds and a slow tune, all made in the browser. | `bc355dd` |
| **2.1** | 24 Dec | **A proper front page.** The real satellite map, then all 26 stations on a rail map. The window seat becomes its own ride. Station pages get compact on phones. | `e4f2cc7`, `1c34949` |
| **2.2** | 24 Dec | **From and To.** Pick two stations to light up the trip, plus *Easy from the kerb to your seat*. Both ideas came from looking at KTMB's own site. | `5e5dfaf` |

### Latest version (3.x): Mind the Train

Every line on one site. The front page began as a drawn platform and became a 3D ride.

| 3.0, the platform | 3.0, the Melaka tram |
|---|---|
| ![A train pulls into a drawn platform and opens its doors](docs/gif/v3-platform.gif) | ![A tiled tram rides past shophouses as the sky changes](docs/gif/melaka.gif) |

| Version | Date | What changed | Commit |
|---|---|---|---|
| **3.0** | 25 Dec | **One site for every line.** A new front page, LRT Laluan Ipoh brought in from its own site, and a new page for the Melaka tram. The lines get icons: a tiger for Selat, limestone hills for Ipoh and a mouse-deer for Melaka. | `75f90dc`, `2483646` |
| **3.1** | 25 Dec | **Going underground, sort of.** LRT Elmina runs in a green trench, with the park carrying on over the top: three cut-open stations and a scroll from the street to the platform. The Klang Valley wishlist maps the Circle Line, extensions people are asking for and our own ideas, with a new station hidden in a hill at Semenyih. | `d90c1bc` |
| **3.2** | 25 Dec | **A railway in the sky.** The front page is now real 3D. A train with a carriage for each line flies above the clouds from dawn to night, and stops at a floating station for every line. The last station is made of stars. | `9268efb` |
| **3.3** | 25 Dec | **All of Malaysia.** Clicking a line flies you there through the clouds. The globe is gone: the map is now Malaysia itself, lifted out of the sea. Sabah and Sarawak get a railway, KBK, with stations at Bintulu and Tanjung Aru. | `f302236` |
| **3.4** | 25 Dec | **The bridge gets its train.** The Putrajaya Monorail stopped in 2004 with its lake bridge already built. Here it runs, beside the walking and cycling path that opened there in December 2026. | `a7ca3f8` |
| **3.5** | 25 Dec | **Two railways, one map.** KTM Selat and KBK now open together. Push your mouse to the edge of the screen to cross the sea, zoom in on a side, then keep going until you're inside a station. The Borneo line also got its name, KBK, and its hornbill. You can also lay the government's own RFN5 rail map over KTM Selat. | `3e4cec9`, `ae5eaed` |
| **3.6** | 25 Dec | **Sound on, and all aboard.** Ten original tunes, one for each part of the country, with waves, birds, ports and towns behind them. The station list is now a ride past the real 3D stations, for KTM Selat and KBK. Both railways share one page, addresses are shorter, and every page has a way home. | `e3338d6` |
| **3.7** | 25 Dec | **One smooth crossing.** Going from KTM Selat to KBK is now one movement: the map zooms out, glides over the sea and zooms in, and panels wait until it lands. KBK no longer has a page of its own. It shares one with KTM Selat. A *Lines* menu on every page reaches every line, and links to KakiLima and 7YMERA. | `a6e82e1` |
| **3.8** | 26 Dec | **Selamat datang.** Trains now arrive to a chime in the sound of a caklempong and gong, and a Malay voice welcomes you to each line and station. The front page has a big *Experience with sound* button. | `001b892` |
| **3.9** | 26 Dec | **Free to roam.** The shared map moves like a real one: drag, throw, zoom, and dive through clouds into a station that now stands in a whole landscape. LRT Laluan Ipoh opens on the Kinta Valley in 3D. Every line has its own jingle. | `a14b60f` |
| **3.10** | 26 Dec | **Melaka, for real.** Tram Melaka gets a 3D city built from satellite pictures and mapped buildings, a longer route and six new stops, from the tiger bank at the zoo to the red square. New voices welcome you on every line. | `33c96a1` |
| **3.11** | 26 Dec | **The trailer.** Forty seconds, all six railways, with the site's own music. Open it from the front page or send people the link. | `5ebdfe8` |
| **3.12** | 27 Dec | **Hear the stations.** Every station with a recording has a Play announcement button. Tram Melaka turns old town red with a new logo, and the tram and Ipoh pages get a proper phone layout. The six line logos become one set. | `da1661d` |
| **3.13** | 27 Dec | **Light on its feet.** A low-poly version with stations on their round base, and a switch in the Lines menu. The train above the clouds waits until the next page is ready, and carriage doors shut between stops. | `21f370c` |
| **3.14** | 27 Dec | **The train always comes.** Every flight waits for the train, keeps it on screen while the next page loads, then lets it burst past. Full 3D is the default everywhere, with a 3D switch that rebuilds the train as it changes version. | `6a3a756` |
| **3.15** | 27 Dec | **Sound on by default.** Music starts with the first press anywhere, and every visit begins with sound again. | `46b373c` |
| **3.16** | 27 Dec | **Every saucer is full.** The station ride waits until all its stations are loaded, and nine KBK stops got their first design. KLIA has its whole airport behind it. The tram's last stop is now Kota Lama, with a new recording. | `c4dcd4c` |
| **3.17** | 27 Dec | **Not just a daydream.** A new page of studies and news, with a link for every number, what is on record for each line, and what goes against us. | `b14a632` |

Tried and dropped along the way (still in git history): the globe, the fall from orbit, the drawn platform, a scroll through the four building phases, and a hand-drawn map that lost to the real satellite one. The design sheets are on the site, under *Early concepts*.

---

## The lines

### KTM Selat (`ktmkbk.html`)

A coastal railway from Butterworth to Iskandar Puteri: about 662 km, 26 stations, four phases. The front page has the map, the rail map and the From and To picker. Then there is a 3D map, a 3D page for each station, the window seat ride, *How it runs* and *Early concepts*.

| Pontian | Taiping |
|---|---|
| ![Pontian station turning around, with its giant pineapple](docs/gif/pontian.gif) | ![Taiping station turning around](docs/gif/taiping.gif) |
| **Muar** | **Sekinchan** |
| ![Muar station turning around](docs/gif/muar.gif) | ![Sekinchan station turning around](docs/gif/sekinchan.gif) |

### LRT Laluan Ipoh (`ipoh.html`)

Light rail from Ipoh to Seri Iskandar and UiTM Perak: about 32 km, nine stations, then an express bus to meet KTM Selat at Manjung. The page opens on the Kinta Valley in 3D, with its real hills. It began in its own repo.

![Tronoh station seen from inside the train](docs/screens/v3-ipoh.webp)

### Both on one map (`map.html`)

KTM Selat and KBK side by side. Drag to move, scroll or pinch to zoom. Go close to a station and you drop through the clouds into it. Hold the mouse at the left or right edge and the map glides across the sea to the other side, like in a strategy game.

![The mouse pushes the map from the peninsula to Borneo and back, then zooms down to Sekinchan](docs/gif/two-railways.gif)

![The map glides from the peninsula to Borneo, then dives through the clouds to Bintulu station](docs/clips/borneo-dive.webp)

### KBK, Keretapi Bayu Kenyalang (`ktmkbk.html#kbk`)

The peninsula has KTM, so Sabah and Sarawak get KBK. It runs from Kuching to Beaufort, then joins the Sabah State Railway, which is real and running. The route follows the towns in the 2026 Trans-Borneo Railway study. The name, the stations and the join are ours.

Bayu is the wind, for Sabah, the land below the wind. Kenyalang is the hornbill, for Sarawak, the land of the hornbills.

| Bintulu, under three terendak | Tanjung Aru, a setting sun |
|---|---|
| ![Bintulu station turning around, with roofs like woven sun hats](docs/gif/bintulu.gif) | ![Tanjung Aru station turning around, with arches from yellow to pink](docs/gif/tanjung-aru.gif) |

### Tram Melaka (`melaka.html`)

![A flight over Melaka along the tram line, down to the red square in the old town](docs/clips/melaka.webp)

A ground-level tram from KTM Selat at Ayer Keroh to the old town: about 18 km and seven stops, all in 3D. The page opens on a 3D Melaka with its real streets and buildings. The stops borrow from the places around them and aren't copies.

### LRT Elmina (`elmina.html`)

A neighbourhood railway in an open trench, so parks and streets carry on over the top: about 23 km on two routes that split at Denai Alam. Three stations are in 3D. Selangor is studying its own Kita Selangor Rail Line; this is our idea, not the state's.

### Putrajaya Monorail (`putrajaya.html`)

Putrajaya built a monorail bridge and never ran a train on it. Our version is shorter than the old plan: eight stops, about 5 km, no tunnel, and the bridge keeps its walking and cycling path. The page also covers why the real one stopped, and what could go wrong with ours.

![A monorail crossing the lake bridge beside cyclists, then arriving under giant hibiscus](docs/gif/putrajaya.gif)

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
| `ktmkbk.html`, `data.js` | KTM Selat and KBK: the ride past every station, KTM Selat's 3D stations, and its station text and map lines |
| `sound.js`, `music/` | Music and place sounds for every page. `music/src/compose.py` writes the tunes |
| `stops/cut/` | Cut-out pictures of each 3D station for the ride |
| `ipoh/` | LRT Laluan Ipoh, with its own models and pictures |
| `melaka.html`, `melaka/` | Tram Melaka: the 3D city and its seven stops |
| `elmina.html`, `wishlist.html` | LRT Elmina and the Klang Valley wishlist |
| `map.html`, `map.js` | The shared map of KTM Selat and KBK |
| `borneo-line.js` | KBK's stops and lines |
| `nav.js` | The *Lines* menu on every page |
| `putrajaya.html` | The Putrajaya Monorail |
| `slice.js` | The 3D viewer for LRT Elmina, the wishlist, KBK, Putrajaya and Tram Melaka |
| `pierce.js` | The flight through the clouds between pages |
| `malaysia.js`, `malaysia/` | The 3D map of Malaysia, and its pictures |
| `models/` | The stations (GLB), plus `area.glb` with shared trees, houses and cars |
| `icons/`, `stops/`, `fonts/` | Line icons, small station pictures and fonts |
| `concepts/` | Design sheets shown on the early concepts page |
| `map*.jpg` | The flat satellite maps |
| `vendor/` | three.js 0.147.0, its loader and the Meshopt decoder |
| `blender/` | Editable Blender files and the scripts that export them |
| `data/` | Clean station and route data (JSON, GeoJSON) |
| `docs/` | Handoff, maps, station renders and the pictures and loops in this README |
| `archive/illustrated-site/` | The earlier flat site, with drawings of all 28 stations |

Vercel leaves out `blender/`, `data/`, `docs/` and `archive/`.

## Editing the site

- **A station's text:** change `data.js` and the matching file in `data/`.
- **A station's model:** read the Blender notes in [`docs/HANDOFF.md`](docs/HANDOFF.md) first. `blender/build.py` overwrites hand edits.
- **A new line:** add a carriage and an island in `dream.js`, then a card, a button, a row in the map list and a path on the map in `index.html`. Give its page an entry in `pierce.js`.
- **LRT Laluan Ipoh:** its builder looks after it. The handoff lists what to change when copying in a newer version.
- **A new version:** add a row to the table above and a loop in `docs/gif/`. The handoff says how they are made.
- **Before pushing:** look at it at 390 px wide and on a desktop, with the browser console open.

## Credits

Satellite imagery: Esri, Maxar, Earthstar Geographics. City lights at night: NASA. Malaysia outline: Natural Earth. Hills of the Kinta Valley: SRTM heights from [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/). Station positions on the wishlist map: Wikidata. Streets, route and buildings of Melaka: © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, ODbL. Announcements: voices by [ElevenLabs](https://elevenlabs.io). Fonts on the newer pages: Saira Stencil One, Overpass, Chonburi, Baloo 2, Bowlby One and Righteous, licences in [`fonts/LICENSE.txt`](fonts/LICENSE.txt).
