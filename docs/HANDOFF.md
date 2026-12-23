# KTM Selat handoff

Updated 23 December 2026. Covers the whole discussion from first note to first 3D build, for the builder agent taking over. The sister project is LRT Laluan Ipoh (earlier called LRT Ipoh): https://github.com/7YMERA/lrtlaluanipoh-my

## Start here: builder tasks

The site works and is ready to deploy. Work in this order. Sections 1 to 11 explain why things are the way they are.

| # | Task | Done when |
|---|---|---|
| 1 | Deploy to Vercel as `ktmselat-my` (preset Other, no build command). Najmi may do this himself, so check first | The site opens at https://ktmselat-my.vercel.app and models load |
| 2 | Test on a real iPhone and a mid-range Android | Turning, pinching and tapping work, and a station opens without a crash |
| 3 | Shrink the models with Meshopt or Draco. Merlimau and Sekinchan are over 5 MB; most are about 2 MB | Every model is under 1.5 MB and looks the same |
| 4 | Show Seri Iskandar in 3D. Its model exists in the LRT Laluan Ipoh repo: copy `models/seri-iskandar.glb`, or link to that site | Its card no longer says the model is still to come |
| 5 | Build the first five missing stations: Ayer Keroh hub, Banting, Port Dickson, Batu Pahat, Manjung | Each has a `.blend`, a GLB, a render and an entry in `MODELS` |
| 6 | Build the other 12: Butterworth, Temerlok, Teluk Intan, Sungai Besar, KLIA, Teluk Kemang, Kuala Linggi, Kuala Sungai Baru, Telok Mas, Semerah, Parit Raja Selatan, Iskandar Puteri | Same as above |
| 7 | Add a sharing image and an icon | Links show a picture in WhatsApp and Instagram |

**Ask Najmi before doing these**

- **A 3D model for Bagan Datuk.** It is now a bus stop, so it has no model planned.
- **Malay version:** suggested, not requested.
- **Changing the name, route, train types or station list.** Those are his decisions.

**Don't change without a reason:** the "Independent concept" line, the imagery credit, 160 km/h, two tracks with passing tracks, no Intercity service, Bagan Datuk served by bus, a tram (not an LRT) in Melaka.

**For every change:** follow `CLAUDE.md`, test at 390 px and on desktop with the console open, and update this file.

## 1. The idea in short

Najmi wants a coastal railway on the west of Peninsular Malaysia that **brings growth to small towns**, carries people and cargo, and has a station in every place that **looks like that place and is looked after by its own district**.

Decisions marked **[Najmi]** are his. **[Suggested]** came from Claude and he hasn't objected, but they are open to change.

## 2. How it developed

1. **First note [Najmi].** "KTM Selatan", Iskandar Puteri to KLIA or Port Klang, along the coast through Port Dickson and Melaka. Cargo runs through, passengers transfer at Melaka Sentral.
2. **Route chosen [Suggested].** Go to both KLIA and Port Klang, build the Port Klang end first because cargo pays. Stay coastal, since inland repeats KTM and HSR.
3. **Johor stations [Najmi].** Telok Mas, Merlimau, Muar, something between Muar and Batu Pahat (Semerah suggested), Batu Pahat, then his own inland curve between Ayer Hitam and Senggarang (Parit Raja Selatan suggested), Pontian, Iskandar Puteri, maybe Tuas Link.
4. **Not HSR [Najmi].** He prefers growth and cargo to speed. He settled on **160 km/h**. Land can be reserved for faster trains later.
5. **Melaka hub moved [Najmi raised it].** Melaka Sentral is crowded. Ayer Keroh was suggested as the hub.
6. **Community stations [Najmi, long-held idea].** Districts must decorate and maintain their stations: local people, murals, cool spots. In a paddy field, the station must not overpower the surroundings.
7. **Renamed KTM Selat [Najmi],** after the strait and the historical Negeri-Negeri Selat (Straits Settlements).
8. **Phase 4 [Najmi],** if there is budget: north to Butterworth through Kuala Selangor, Sekinchan, Sungai Besar, Teluk Intan, Kampung Gajah, Manjung, Temerlok and Taiping, joining the inland KTM. Bagan Datuk was on the main line at first; he moved it to an express bus from Teluk Intan.
9. **LRT Laluan Ipoh [Najmi].** A line for Seri Iskandar's students grew into a separate ground-level light rail, first called LRT Ipoh and planned all the way from Manjung. It is now light rail from Ipoh to UiTM Perak, with an express bus on to Manjung. It has its own repo and site.
10. **Melaka Heritage Line [Najmi asked for it].** A tram from Ayer Keroh to the old town.
11. **3D showcase [Najmi].** Landing page, real satellite map, hover to see the station, rotate it like a hero in MLBB, with surroundings such as paddy fields. Models in Blender, in this repo.

## 3. The network

Lengths are measured from approximate lines. See `data/routes.geojson` and `docs/maps/`.

| Part | Length | Notes |
|---|---|---|
| Phase 1: Port Klang, Banting, KLIA, Port Dickson | 80 km | Cargo and airport. Useful even alone |
| Phase 2: Teluk Kemang, Kuala Linggi, Kuala Sungai Baru, Pengkalan Balak, Ayer Keroh | 65 km | Beaches and forts |
| Phase 3: Telok Mas, Merlimau, Muar, Semerah, Batu Pahat, Parit Raja Selatan, Pontian, Iskandar Puteri | 185 km | Over half the original line |
| Tuas shuttle | 12 km | Separate train. Johor proposed a similar "RTS2" in 2025 |
| Phase 4: Port Klang to Taiping | 255 km | Only if budget allows |
| Bagan Datuk bus | 27 km | Express bus from Teluk Intan, timed to meet the trains |
| Taiping to Butterworth | 80 km | Shares KTM's existing track |
| Melaka Heritage Line | 11 km | Tram |
| LRT Laluan Ipoh | 32 km rail, 39 km bus | Separate project |

**Express stops:** Butterworth, Taiping, Manjung, Teluk Intan, Kuala Selangor, Port Klang, KLIA, Port Dickson, Ayer Keroh, Muar, Batu Pahat, Iskandar Puteri.

**Freight:** Port Klang, a spur to Tanjung Pelepas (PTP), and yards near Banting and Batu Pahat. A link to Senawang fits the government's own Senawang to Port Klang bypass idea.

**Bagan Datuk [Najmi]:** served by express bus from Teluk Intan. Keeping it on the main line would have added about 29 km and a sharp turn, roughly 15 to 20 minutes per through train.

## 4. How it runs

| Type | Stops | How often |
|---|---|---|
| ETS (express) | Main stations only | Every hour |
| Komuter (local) | Every station, in shorter sections | Every 30 to 60 minutes |
| Freight | Yards and ports only | Mostly at night |

No Intercity service: ETS does that job, and a fourth speed on the same track adds delays.

**Against delays:** the problem is mixing fast and slow trains, not the number of trains.

1. Two tracks all the way, with side tracks at small stations so the express can pass.
2. Split the local service, such as Port Dickson to Ayer Keroh and Ayer Keroh to Batu Pahat.
3. Set time slots for freight, plus a third track from Port Klang to KLIA if cargo gets busy.
4. Keep the Tuas shuttle separate, so border queues never touch the main line.

**Express times,** assuming a 110 km/h average including stops: KLIA to Ayer Keroh 50 min, Port Klang to Ayer Keroh 1 hr 15, Ayer Keroh to Batu Pahat 50 min, Batu Pahat to Iskandar Puteri 50 min, Port Klang to Iskandar Puteri about 3 hr.

## 5. Melaka Heritage Line

Ayer Keroh hub, Zoo Melaka and MITC, Melaka Sentral, edge of the old town by the river. About 11 km, 25 to 30 minutes.

It should be a **ground-level tram, not an LRT**. An LRT needs fenced-off track, which doesn't suit narrow heritage streets. A full KTM train through the UNESCO area would mean demolition and vibration.

- Trams in Peranakan colours with new tile patterns by local artists
- Last stop in the style of an old Malayan railway station
- One ticket for ETS, tram and river cruise
- Later trams on Jonker Walk nights

Earlier attempts: a tram from Ayer Keroh to Banda Hilir planned in 2010, and a 19 km system put to the public in 2023. No sign was found that either was built. Check again before publishing claims about them.

## 6. Community and growth

**Community:** each district adopts its station. KTM keeps trains, tracks and safety. The district gets a yearly budget and paid local artists, because upkeep without money leads to neglect. Real people are painted with permission and named. Steps: listen, design, make, look after.

**Fair growth:** homes, shops and schools within a 10-minute walk; a share of affordable homes; feeder buses from opening day; part of the rise in land value pays for upkeep; paddy fields and mangroves protected.

## 7. What is built

- Landing page with a live 3D station
- Satellite map: drag, pinch, zoom, hover or tap a station for a turning preview
- Station view: rotate, zoom, day and evening, thumbnail strip, arrow keys
- "How it runs" page with the passing-track animation and the Melaka line
- **10 stations in 3D:** Merlimau, Sekinchan, Kuala Selangor, Pontian, Muar, Pengkalan Balak, Kampung Gajah, Taiping, Port Klang, Melaka Old Town
- The other 18 map stations show a flat drawing. Bagan Datuk is a bus stop and shows text only

**How the models were made:** shapes were first written as code (`blender/stations.js`), exported, then brought into Blender by `blender/build.py`, which bevels edges, sorts objects into collections, adds sun, sky and camera, saves a `.blend`, exports the GLB and renders a preview. You can now edit the `.blend` files by hand. **Running `build.py` again overwrites hand edits,** so stop using it for a station once you have edited it.

**Adding a station**

1. Model it in Blender, or add it to `stations.js` and run the two scripts.
2. Export to `models/<slug>.glb`. The slug is the lowercase name with hyphens.
3. Add its name to `MODELS` in `index.html`.

**Model rules the site relies on:** disk radius 40 m, station centred, track in front. Materials named `glow…` light up in the evening. Materials named `plants…` sway. Kuala Selangor's fireflies are added in `index.html`.

## 8. Notes for the tasks

- Station ideas are in `data/stations.json`.
- Paddy fields are the heaviest part of a model. Merging small objects helps too.
- Confirm Esri's terms allow this public use, or switch to a licensed or illustrated map.
- `docs/maps/full-route.jpg`, `phase-4.jpg` and `lrt-ipoh.jpg` are early drawings. They show the Ipoh line as rail all the way to Manjung, and the main line going through Bagan Datuk. The site's own map is the current one: rail from Ipoh to UiTM Perak, then a dashed bus line to Manjung, with another from Teluk Intan to Bagan Datuk.
- `archive/illustrated-site/` also keeps the old "LRT Ipoh" name. Leave it as a record.

## 9. Check before going public

- The name uses "KTM". Keep the "Independent concept, not a KTMB project" line on the landing page. Avoid KTMB logos and colours used as branding.
- Local details (murals, spots, histories) are mostly general knowledge. Check them with people from each town.
- Mah Meri designs at Banting need the community's agreement and payment.
- Temerlok: almost nothing is known. Leave its walls to the residents.
- Station positions, lengths, times and costs are rough. Nothing has been checked for land ownership, flooding, soil or demand.

## 10. Cost, very roughly

At Gemas to Johor Bahru's rate (RM8.9 billion for 192 km, about RM46 million per km): Phases 1 to 3 about RM15 billion, Phase 4 about RM12 billion more. Real costs would likely be higher, with new land, bridges and soft ground.

## 11. Sources

- Gemas to JB cost: https://paultan.org/2025/11/21/ktm-ets-to-johor-bahru-by-dec-12-trains-daily-covering-kl-jb-jb-padang-besar-jb-butterworth/
- Senawang to Port Klang bypass: https://paultan.org/2026/07/21/senawang-port-klang-bypass-to-encourage-freight-by-rail-aid-connectivity-between-industrial-areas-and-port/
- HSR still undecided (Oct 2025): https://theedgemalaysia.com/node/773159
- Second RTS link, Iskandar Puteri to Tuas: https://paultan.org/2025/08/01/johor-proposes-second-rts-link-connecting-iskandar-puteri-and-tuas-to-complement-jb-woodlands-link/
- ETS train speeds: https://en.wikipedia.org/wiki/KTM_Class_93
- Melaka tram, 2010: https://transitmalaysia.com/2010/10/03/melaka-tram-project-gets-the-nod/
- Melaka tram, 2023: https://www.freemalaysiatoday.com/category/nation/2023/12/10/public-views-sought-on-19km-tram-system-for-melaka
- Ayer Keroh HSR site moved: https://www.malaymail.com/news/malaysia/2020/07/22/new-kl-singapore-high-speed-rail-station-location-for-melaka-identified-say/1886992
