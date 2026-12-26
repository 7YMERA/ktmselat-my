# KTM Selat handoff

Updated 23 December 2026. Covers the whole discussion from first note to first 3D build, for the builder agent taking over. The sister project is LRT Laluan Ipoh (earlier called LRT Ipoh): https://github.com/7YMERA/lrtlaluanipoh-my


## Mind the Train: one site for every line

**[Najmi, 25 December 2026]:** put KTM Selat, LRT Laluan Ipoh and the Melaka tram in one place, "like my portfolio site, but for a daydreamer like me who loves trains". Najmi chose the name. Najmi renamed the repo and added the new address on 25 December 2026: `7YMERA/mindthetrain-my` and https://mindthetrain-my.vercel.app

| File | What it is |
|---|---|
| `index.html` | The front page. Scrolling rides a 3D train above the clouds, from dawn to night, past a floating station for each line. Then the shared map, every stop, and about |
| `dream.js` | That 3D ride: track, train, clouds, islands (`IS`), time of day (`DAY`) and camera |
| `ktmkbk.html` | KTM Selat and KBK: front section, the ride past every station (`RL`, `SKY`, `paintRide`), trip planner, KTM Selat's 3D stations, window seat, How it runs, concepts. It was `selat.html` until 25 December 2026, and `index.html` before that. Where these notes say `index.html`, read `ktmkbk.html` |
| `sound.js`, `music/` | Music and place sounds, on every page. See Sound below |
| `stops/cut/` | Transparent pictures of the 3D stations for the ride. Made with `blender/cutouts/`, so redo them if a model changes |
| `ipoh.html`, `ipoh/` | LRT Laluan Ipoh, now part of this site and served at `/ipoh`. `ipoh.html` has `<base href="ipoh/">`, so its paths start in `ipoh/`. `ipoh/valley.js` draws the 3D Kinta Valley it opens on, `ipoh/valley/` holds the land, heights and station cut-outs (made by the scripts in `blender/valley/`). It began as a copy of `7YMERA/lrtlaluanipoh-my` at `c5bde79` |
| `land.js` | The world around a round station: ground to the horizon, sea or river, tracks, road, trees, the gerbang and drop-off. Used by `ktmkbk.html` and by the 3D pop-ups in `slice.js`. A new round station needs a line in `PL` and `AR` there, or it floats alone on its disc |
| `melaka.html`, `melaka/` | Tram Melaka: the 3D city and seven stops. `melaka-street.html` is its first page, a drawn street |
| `elmina.html` | LRT Elmina. Scrolling moves a camera from the street down to the platform |
| `wishlist.html` | The Klang Valley wishlist map, and LRT Bangi–Semenyih |
| `nav.js` | The Lines menu, on every page. A page puts `<span data-nav></span>` in its header. Its foot links to KakiLima and 7YMERA, Najmi's other two big sites |
| `putrajaya.html` | The Putrajaya Monorail, tried again: a scroll over the real lake bridge to a station at Dataran Rakyat. Model code is `blender/putrajaya.js`, built with `blender/putrajaya.py` |
| `map.html`, `map.js` | KTM Selat and KBK on one map, where the front page's two Board buttons go. Three depths (both, one side, one station), then the station opens in 3D with `slice.js`. Holding the mouse at the left or right edge moves to the other side. `ktmkbk.html` is the full page, linked from here. `#ktm`, `#kbk` or a station name in the address opens there |
| `borneo-line.js` | KBK's stops and lines. The Sabah part is the real railway, the rest is a rough sketch |
| `malaysia.js`, `malaysia/` | The 3D map of Malaysia used by `map.html` and `ktmkbk.html`. It replaced the globe |
| `pierce.js` | The flight between pages. The train comes in, cruises until the next page's files are ready, and bursts past on the new page. The last frame is carried over (`keep`), so the train never leaves the screen. Time is counted in frames of 50 ms at most, so a slow computer makes the train late, never missing. `change` is the switch between light and full. A new page needs an entry in `LINE`, and its big files in `first` |
| `lite.js` | Loaded before `pierce.js` on every page. Everyone starts with full 3D. `Lite` turns the light version on by itself only when the device shows it can't cope: no real 3D chip, 2 GB of memory or less, data saver or 2G, a page that died while loading, or under about 16 frames a second. A visitor's own choice always wins. The header button, the Lines menu and `?3d=light` or `?3d=full` set it. Light means models from the `lite/` folders, no land around a station and fewer pixels. `Doors.run(line, name, job)` covers a stop while `job` loads it: the train in full 3D, carriage doors in light. `Lite.hold(promise)` tells the flight what to wait for: a new page with 3D should call it |
| `slice.js` | The 3D viewer for those two pages: one canvas, moved between the scroll and the full-screen view |
| `icons/` | Line icons: tiger (T2) and limestone hills (L1) picked by Najmi. Rules from Najmi (27 December 2026): no animals and no religious signs on any logo, the same clean train in front, the personality in the background, and a clearly different colour per line. The set is drawn by `icons/make.py`: sun and sea (Selat), Mount Kinabalu and a longhouse (KBK), clock tower (Melaka), tree (Elmina), lake bridge (Putrajaya). Older ones are in `concepts/` |
| `stops/` | Small copies of the station pictures, for the front page |

- **The Ipoh page is ours now [Najmi, 26 December 2026]:** Najmi found it "like a neglected child" next to the others, so it was rebuilt here. Don't copy the old version back over it
- **Addresses:** the live site shows `/ktmkbk`, `/map` and so on. `vercel.json` serves them and `pierce.js` tidies the address bar. Links in the code keep `.html`, so a local server works. `/selat` and `/selat.html` forward to `/ktmkbk`, and `/kbk` to `/ktmkbk#kbk`; keep that, because other sites link there. A new page needs a line in `vercel.json`
- **Sound is on by default:** browsers stay silent until someone presses something, so it starts on the first press anywhere, and the page's tune is downloaded ahead so there is no wait. Turning it off lasts for that visit only (`mtt-sound` in sessionStorage). The front page has a big "Experience with sound" button (`.sbig`), and other pages show a short "Tap anywhere for sound". An iPhone's silent switch still mutes it, unless the visitor presses a sound button.
- **Arrivals [Najmi]:** every line has its own jingle (`music/jingle/`, from `music/src/jingles.py` and `chime.py`) and its own spoken welcome (`music/voice/`). `Sound.arrive(key)` plays them. A line's jingle and welcome play once a visit, each station is named once a visit, and never within 20 seconds of the last one, so it doesn't get spammy. Our own tunes only, never an operator's jingle
- **Announcement style [Najmi's notes]:** how a welcome should be said, the way Malaysian train calls go
  1. "Selamat datang!" bright and happy, then a short pause
  2. "ke LRT Laluan Ipoh"
  3. "Laluan ini menghala ke UiTM Perak". The last stop is the tune of it: **UiTM** goes up high, then **Perak** slows down and settles
  - Malaysian Malay, not Indonesian: a last "a" is said like "e" (saya is "saye", Melaka is "Melake"). LRT is run together, "elarti", not three separate letters
  - The tram is said "Trem Melaka", never the English "tram". **Kota Lama is the exception to the "e" rule:** Najmi wants a clear "a" in both words (ko-ta la-ma), and approved the take now in use, 27 December 2026
  - It has to sound enthusiastic. Najmi found the first voices flat
  - **Voices [Najmi picked them]: only Zain and Vyrantinie, from ElevenLabs.** Zain says the front page, KTM Selat, KBK and their stations. Vyrantinie says every other line. Voice ids `5AJNmy3mzgQSxSMUy4q7` and `Iz6sgrDWkBkgxoO7eJ3r`, model `eleven_v4`
  - Write letters with dots so they're read out: "U.I.T.M.", "L.R.T.", "K.T.M."
  - `music/src/cut.py` cuts a long take into clips. The free ElevenLabs plan is for non-commercial use with credit, so keep the credit on the front page and in the README
- **The ride's loading buffer [Najmi, 27 December 2026]:** no saucer in "Ride past every station" shows until all of that railway's pictures are in and decoded (`fill` in `ktmkbk.html`). If one fails after three tries, a "Try again" button shows. The middle stop always shows its name
- **The other nine KBK stops** are first sketches: built in `blender/stations.js`, but only used for the pictures in `stops/cut/`. No 3D walk yet. What each is based on: Kuching, the State Assembly's umbrella roof (https://en.wikipedia.org/wiki/New_Sarawak_State_Legislative_Assembly_Building); Samarahan, the UNIMAS campus and lake (https://www.unimas.my/campus-life); Sri Aman, Fort Alice and the benak (https://en.wikipedia.org/wiki/Fort_Alice); Sarikei, pineapples (https://en.wikipedia.org/wiki/Sarikei); Sibu, the Rajang express boats (https://penang-traveltips.com/malaysia/sarawak/sibu/sibu-express-boat-terminal.htm); Miri, the Grand Old Lady oil well (https://sarawaktourism.com/attraction/canada-hill); Limbang, its river front (https://dayakdaily.com/first-phase-of-limbang-waterfront-project-expected-to-complete-by-aug-31); Beaufort, shophouses raised above the Padas floods (https://en.wikipedia.org/wiki/Beaufort,_Sabah); Tenom, coffee (https://en.wikipedia.org/wiki/Tenom)
- **KLIA's airport** is drawn by `airport` in `land.js`, so it shows in full 3D only. The layout is squeezed, not to scale, and the planes carry no real airline. The roof follows Kisho Kurokawa's vaults (https://archis.org/volume/kisho-kurokawa-in-maleisia-malaysia-kuala-lumpur-international-airport/)
- **KBK east, parked [Najmi, 27 December 2026]: don't forget it, build it later.** Najmi wants KBK to go on to Lahad Datu, Semporna and Tawau, with a change of lines like Gemas, and today's Sabah State Railway drawn in with some upgrades. The draft is `docs/kbk-east-draft.jpg`: change at Tenom (idea A, recommended), or go through the hills from Kota Kinabalu (idea B). Najmi hasn't picked yet. Lengths from the state's 2023 proposal: Tenom to Tawau 301 km, Sandakan to Lahad Datu to Tawau 323 km (https://dailyexpress.com.my/news/213982/sabah-sees-benefits-in-a-trans-borneo-railway)
- **Studies and news [Najmi, 27 December 2026]:** `studies.html` holds the evidence, so the site is credible. Every number links to a page that was opened and read (the two journal papers were read as abstracts). It also lists what goes against us, and says no source backs our lines; keep both. Left out because we couldn't open the source: Sabah's 2023 route lengths (301 km and 323 km) and the 25.9% public transport share
- **KBK has no page of its own** (Najmi, 25 December 2026: a separate one is counter-intuitive). `ktmkbk.html` holds both. `#ktm` and `#kbk` pick a line, `#stations` and `#stops` go to the ride, `#bintulu` and `#tanjung-aru` open in 3D there. The old scrolling page is on the early concepts page
- **The shared map moves like a map [Najmi].** Drag to move, wheel or pinch to zoom to where you point, a throw glides. That is the free camera, `F` and `roam()` in `map.js`. Zooming down on a station with a model goes through clouds into it (`dive()`, `Pierce.through`), and pulling all the way back out of a station rises to the map again (`Slice.leave`). The buttons, the edge push and picking a station still fly the camera along one spring from KTM Selat (0) to KBK (1); `fr` blends between the two, so nothing jumps. Panels hide during those flights (`off()`, `land()`), never while someone is dragging
- **A way home:** every page and view has the yellow train sign, linking to `index.html`. Keep it on anything new
- **Old links:** `index.html` sends any old KTM Selat address, such as `/#muar`, to `ktmkbk.html`. Keep that
- **Each line keeps its own look.** The front page has its own too: yellow, asphalt grey and stencil letters
- **Add a new line:** a carriage (`LV`) and an island (`IS`) in `dream.js`; a card, a button, a row in the map list and a path on the map in `index.html`
- **Putrajaya facts and sources:** two planned lines, 13.2 and 6.8 km, stopped in 2004 (EdgeProp 2018, TRANSIT 2009). Called not viable in July 2026 (The Star, Malay Mail). Bridge opened to walkers and cyclists on 17 December 2026 (The Star). Homes within 1 km of an LRT station were worth 12.3% more (Dziauddin 2021, doi 10.22146/ijg.46302). Dataran Rakyat and the other stop names come from the old plan as listed on Wikipedia; their positions, the route, the station design and sharing the bridge are ours. It isn't a carriage on the front page ride, to keep that ride short
- **RFN5 rail map:** Najmi supplied the picture, `rfn5-rail-map.jpg` (Rajah 4.15). It's on `ktmkbk.html#rfn5` with its references. `rfn5-line.js` is traced from it by eye, good to about 10 km, and shows on `map.html#plan`. Approval on 12 October 2026 is from Utusan Malaysia. The full RFN5 document couldn't be opened from here (myplan.planmalaysia.gov.my was down), so check the figure against it when you can. Never say the government backs KTM Selat
- **KBK facts and sources:** Najmi chose the name on 25 December 2026. Bayu is from Negeri di Bawah Bayu (Sabah), Kenyalang from Bumi Kenyalang (Sarawak). It was first called KKB, Keretapi Kepulauan Borneo. The hornbill icon was replaced on 27 December 2026. The Sabah State Railway is real: 134 km, Tanjung Aru to Tenom, first built from 1896 (https://en.wikipedia.org/wiki/Sabah_State_Railway). The Trans-Borneo Railway study was finished in August 2026 and names Kuching, Samarahan, Sri Aman, Sarikei, Sibu, Bintulu, Miri, Brunei and Limbang (https://www.bernama.com/en/general/news.php?id=2620171). Sarawak wants Bintulu to Samalaju first (The Borneo Post, 30 May 2026). The Kuching line closed in 1933 (borneohistory.net). Terendak: roots.gov.sg. The company, stations and passenger service are ours
- **README loops:** `docs/gif/` is made by stepping the page frame by frame in headless Chromium and joining the frames with ffmpeg. The old versions were checked out from git and recorded the same way. Keep the top one under about 8 MB
- **Play announcement:** `Sound.ann(id)` in `sound.js` makes the button for a station, and every 3D station view has one. It always plays the jingle and the welcome, even with the site's sound off. The automatic calls keep their own rules. It stops when the station closes or changes. Stations in `DUMB` have no recording, so no button
- **Phone station sheet:** on `melaka.html` and `ipoh.html` everything sits in one sheet at the bottom, and the 3D view is framed in the space above it (`Slice.free`, and `size()` in `ipoh.html`)
- **Clips:** `docs/clips/` has three loops as MP4 (1280 x 720, 30 fps, no sound) and WebP (800 x 450, for the README): sky ride, Melaka, Borneo dive. `src/rec.js` steps the real pages on a fake clock, so frames are even however slow the machine is; `src/shots.js` has the camera moves; `src/join.py` joins shots into a loop. GIFs of the satellite map come out near 28 MB, so use WebP for those
- **Trailer:** `trailer/mind-the-train.mp4` is on the site, not in `docs/`, because Vercel leaves `docs/` out. Made with `docs/clips/src/trailer.py`: cuts sit on the bars of "Down the Strait" (104 bpm), Zain's welcome from `music/voice/home.mp3`, names and end card from `cards.js`. The front page button opens it and the file only loads then. `index.html#trailer` opens it straight away, for sharing. `Sound.film(true)` keeps the site's own music quiet meanwhile
- **Showcase:** `docs/showcase/` has the tour of the site as MP4 and WebM (1280 x 720, no sound) and a poster picture, for the README and for Najmi's portfolio. `docs/gif/showcase.gif` is the short loop of it. Vercel leaves `docs/` out, so other sites should copy the files, not link to them
- **Front page models:** `models/front/` holds light copies of five stations, 1.4 to 2 MB each. After changing one of those stations, run `node front.mjs <selat|ipoh|kbk|melaka|elmina>` in `blender/`
- **No drawn front page:** the first one was a flat platform. Najmi called it plain for a site full of 3D (25 December 2026). It's kept on the concepts page
- **Why trains (`#why`):** Najmi's meme (`train-meme.webp`, the same picture KakiLima uses) and East Coast Rail Link ticket sales, right after the ride. His caption and the "great tradeoff" line stay word for word. The three trains are drawn to scale by `--w`
  - Figures are from Malay Mail, 6 and 12 December 2026: nearly 40,000 in 3 hours, 72,646 by midnight, 120,000 in 7 days. They are tickets sold, not people carried, and don't prove demand for our lines. Keep saying so
- **Without 3D**, the front page shows station pictures. With reduced motion, nothing moves unless you scroll

**Live since 25 December 2026.** Two loose ends: `ktmselat-my.vercel.app` answers 404 since the rename, so old shared links break until Najmi adds that address back to the Vercel project; and the old LRT site still runs on its own and should redirect to `/ipoh/index.html`.

**Versions:** the README keeps the version history. Add a row there for a notable change, and a picture in `docs/screens/`.

## LRT Elmina and the wishlist

**[Najmi, 25 December 2026]:** a line for homes, not for growth ("just to make the community feel connected and safer"), that doesn't cut the area with fences. Najmi suggested the Elizabeth line's half-underground stations, then asked for the Circle Line and extensions of the Kajang, Putrajaya and Shah Alam lines on a map as "my suggestion and demands from others", and an LRT for Bangi and Semenyih if an MRT would be too long.

- **Icon:** Najmi picked E2, the train that is also a tree trunk, in December 2026. E1 to E3 are in `concepts/`
- **Najmi asked to say it's an idea from the Selangor government.** The state's real idea is the Kita Selangor Rail Line: first study done, feasibility study next, route not final (Media Selangor, August 2026). Only Wikipedia's list names an Elmina stop. So the page says the state is studying rail here and LRT Elmina is our own touch. Don't write that the state proposed or backs LRT Elmina
- **Design:** track 7 m down in an open trench, garden bridges over it, timber net roof (Canary Wharf), patterned brick and daylight (Paddington). Purple and lime. Don't copy the roundel or the Elizabeth line's branding
- **Route:** a sketch read off the satellite map, about 13 km plus a 10 km branch from Denai Alam to Stadium Shah Alam. Not surveyed. No trench cost was found, so none is given
- **Semenyih:** one oral story says the name comes from a word for "hidden" (Wikipedia), so the station is inside a hill. The hills and waterfall stand for the ones around the town, not a real place
- **Who is asking:** Semenyih's assemblyman raised the missing link between the Kajang and Putrajaya lines (The Star, 5 August 2026). FMT, 16 May 2019, is an opinion piece. Bangi comes from a 2013 forum thread. Rawang is from MalaysiaNow, 6 June 2022. Banting is our idea
- **Circle Line:** 51 km, Final Railway Scheme approved 17 July 2025, building expected from 2027. Our shape is rough between the interchanges

**Models:** `blender/elmina.js` draws them with the helpers in `stations.js`; `blender/elmina.py` bevels, renders and exports; then `node shrink.mjs <name>`. These are cut-open slices, 100 m wide, not 40 m disks, so `build.py` doesn't fit them. Trains are separate models and the page moves them. Like `build.py`, don't run `elmina.py` on a `.blend` edited by hand.

## Start here: builder tasks

The site is live at https://mindthetrain-my.vercel.app. Vercel publishes `main`, so ask Najmi before merging there. Every rail station and the old town tram stop is in 3D. Sections 1 to 11 explain why things are the way they are.

| # | Task | Status |
|---|---|---|
| 1 | Deploy to Vercel as `ktmselat-my` | Done by Najmi, 23 December 2026 |
| 2 | Test on a real iPhone and a mid-range Android: turning, pinching, tapping, and opening many stations in a row without a crash | **To do.** Only checked in an emulated 390 px phone. Pinching the map with a finger on a station pin now works. The site now keeps at most four models in memory |
| 3 | Shrink the models | Done with Meshopt. The full stations are 1.5 to 2.9 MB each, inside Najmi's limit of 5 MB. |
| 4 | Show LRT Laluan Ipoh | Done as a link. Najmi asked for the LRT to be left to its own builder, so this site only draws the line and links to https://lrtlaluanipoh-my.vercel.app. The links are on the Seri Iskandar map card, in the route strip next to Manjung, and on How it runs. The old Seri Iskandar model was removed. **Don't build LRT stations here** |
| 5 | Build Ayer Keroh hub, Banting, Port Dickson, Batu Pahat, Manjung | Done, to the quality standard in section 7 |
| 6 | Build the other 12 stations | Done, to the same standard |
| 7 | Add a sharing image and an icon | Done: `share.jpg`, `icon.svg`, `icon-180.png`. Send the link in WhatsApp to check it. |
| 8 | Make every station a full, working one | Done for 27 stations, see section 7. Seri Iskandar belongs to the LRT project, see task 4 |
| 9 | Early design concepts page | Done, at `#concepts`. Najmi wants every design sheet kept there, so add new ones as they are made |
| 10 | Logo | **Done.** Najmi picked A3: thin white tracks along the coast, crossing the sun. `logo.svg` is the full mark, `icon.svg` has thicker lines for small sizes, `icon-180.png` is for phones. All are on the concepts page, drawn in `concepts/logo-*.svg`. The red KTM train sign he first suggested looks like KTMB's own branding, so it isn't used |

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
11. **Full stations [Najmi].** Each station should have what a real one has: two tracks, a ticket counter, amenities and a proper design.
12. **3D showcase [Najmi].** Landing page, real satellite map, hover to see the station, rotate it like a hero in MLBB, with surroundings such as paddy fields. Models in Blender, in this repo.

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
| Tram Melaka | 18 km | Tram |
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

## 5. Tram Melaka (`melaka.html`)

**[Najmi, 26 December 2026]:** the page was neglected, so "build Tram Melaka to its fullest". It was the Melaka Heritage Line, part of the KTM Selat page. Now KTM Selat only says "Check out Tram Melaka" and links here. `ktmkbk.html#melaka-old-town` forwards to `melaka.html#old-town`.

Seven stops, about 18.3 km: Ayer Keroh (0), Zoo Melaka (1.5), Bukit Beruang (7.2), Al-Azim (12.4), Melaka Sentral (15.1), Kampung Morten (17.7), Old Town (18.3). 45 to 50 minutes is our estimate at 22 to 25 km/h with stops. The route follows real roads from OpenStreetMap, except the first leg. Nobody has checked that a tram fits on them.

It should be a **ground-level tram, not an LRT**. An LRT needs fenced-off track, which doesn't suit narrow heritage streets. A full KTM train through the UNESCO area would mean demolition and vibration.

- **City scene:** `melaka/city.js`, with its data in `melaka/city/`. `blender/melaka-city/` holds the scripts that made it: `get.py` fetches, `route.py` finds the way along the roads, `build.py` writes the ground, heights and `buildings.bin`. `cut.js` takes the cut-out pictures of the stops
- **Stops:** `blender/melaka.js` draws them and `python3 melaka.py <name>` builds them, then `node shrink.mjs <name>`. The building kit is shared with `stations.js`. Ayer Keroh is KTM Selat's own model
- **3D view:** the shared `slice.js` viewer, kept inside the page with `Slice.embed`, `at` and `view`. The land around is in `land.js`, with `tram:2` for track set flush in grass or paving
- Battery trams with a charging arm at each stop, so no wires near the old streets
- **Old versions are kept:** the drawn street is `melaka-street.html` and the first old town station opens at `melaka.html#melaka-old-town`. Both are linked from the page's early concepts

Sources for the stops: Kampung Morten https://en.wikipedia.org/wiki/Kampung_Morten, Zoo Melaka https://en.wikipedia.org/wiki/Malacca_Zoo, Al-Azim https://en.wikipedia.org/wiki/Al_Azim_Mosque (its roof colour wasn't confirmed, ours is inspired by it), MMU https://en.wikipedia.org/wiki/Multimedia_University, Melaka Sentral https://en.wikipedia.org/wiki/Melaka_Sentral.

Earlier attempts: a tram from Ayer Keroh to Banda Hilir planned in 2010, and a 19 km system put to the public in 2023. No news of progress was found after early 2024. Check again before publishing claims about them.

## 6. Community and growth

**Community:** each district adopts its station. KTM keeps trains, tracks and safety. The district gets a yearly budget and paid local artists, because upkeep without money leads to neglect. Real people are painted with permission and named. Steps: listen, design, make, look after.

**Fair growth:** homes, shops and schools within a 10-minute walk; a share of affordable homes; feeder buses from opening day; part of the rise in land value pays for upkeep; paddy fields and mangroves protected.

## 7. What is built

- Scroll-driven landing intro: the Earth at night, the line lighting up from Butterworth to Iskandar Puteri, dawn over the coast, then a fall through cloud into Merlimau, Pontian and Kuala Selangor. The idea comes from Najmi's own site (7ymera.github.io). People who ask for reduced motion get a still page with one station
- Globe map: a 3D Earth with the satellite map laid on it. Drag to turn, scroll or pinch to zoom, switch to night for city lights. Hover or tap a station for a large panel with a turning preview, joined to its pin by a dotted line. Without WebGL the old flat map is used
- Station view: the whole area to the horizon, close-up stops with captions, a route line with phases, a map of Malaysia with the line lit up to this station, day and evening, arrow keys
- "How it runs" page with the passing-track animation and the Melaka line
- "Early design concepts" page (`#concepts`): floor plans, front views, tests and logo ideas, oldest first. Pictures are in `concepts/`
- **27 stations in 3D.** Bagan Datuk is a bus stop and shows text only. Seri Iskandar shows a drawing and a link to the LRT site
- The map always names the main stops. Other names appear when you zoom in or pick a station
- **Banting's screens are plain slats on purpose.** The carving waits for Mah Meri artists. **Temerlok has a blank board on purpose,** for residents to fill

**How the models were made:** shapes were first written as code (`blender/stations.js`), exported, then brought into Blender by `blender/build.py`, which bevels edges, sorts objects into collections, adds sun, sky and camera, saves a `.blend`, exports the GLB and renders a preview. You can now edit the `.blend` files by hand. **Running `build.py` again overwrites hand edits,** so stop using it for a station once you have edited it. It now stops if a `.blend` already exists, unless you add `--force`.

**Quality standard:** the branch `reference` sets it (`reference/README.md`). New stations and renders should be at least that good: soft edges, real plant shapes, two-tone ground, people and things that belong to the place, warm low sun. Match the quality, not the colours. The model rules below win where the two differ. All 27 stations built here follow it.

**What every station has**

- Two electrified tracks and two platforms. Melaka Old Town has two tram tracks, low platforms and no overhead wire
- A row of ticket gates in the middle, with covered seats behind them and about 5 m of open platform in front. The ticket hall is on the right (staffed counter, machines, departure board) and the amenities are on the left. Najmi asked for this layout: gates in the middle, counter to one side, seats behind the gates
- Both platforms have sheltered seats, two priority seats with armrests, wheelchair spaces and a tactile path from the wide gate (`restSpot`, `priority`, `bay` and `guide`). Najmi asked for these with disabled people in mind, so keep them on every station
- Amenities on the left: toilets, an accessible toilet, baby care, a surau and a kiosk
- A covered footbridge with stairs and lifts. Melaka has a level crossing instead
- Tactile strips, a wide gate, ramps, seats, bins, clear signs, and a road with buses, motorbikes and bicycles

These are general station parts, not claims about a town. Each station's own look is in `STYLE` in `stations.js`: wall, roof, post and accent colours, and where the wings start.

**Layout, in metres from the centre (+z is the front):** waiting area at z 3.5 to 6.4, gates at z 7.2, platform 1 up to z 13.1, tracks at z 15 and 19.2, platform 2 at z 21.1 to 25 with its gates at z 26.1, road at about z 29 to 33, front garden from z 33.7. Props left over from the old layout are removed by `build()` if they would sit on the tracks or inside a wing. Station drawings still use the older positions: `build()` moves everything behind platform 1 back by `BACK` (4.5 m) and everything past the road out by `FRONT` (2 m).

`life` holds each station's people, traffic and local details. Renders are in `docs/renders/`: `<slug>.jpg` from above, `<slug>-close.jpg` at eye level, `<slug>-gates.jpg` for the ticket gates, and `<slug>-local.jpg` for five stations with local life worth a closer look. Label them "Concept" before posting.

**Front page [Najmi, 24 December 2026].** The site opens on `#front`, a plain, semi-corporate page: the real satellite globe with the line, then a rail map of all 26 stations that folds into rows to fit the screen, then "Experience riding it". Use the real Earth imagery for maps, not a drawn outline (his words: "use the real earth model"). `hero`, `rail` and `ride1` in `index.html` draw it. The window seat below is now its own page at `#ride`: it plays by itself in about 72 seconds, and scrolling takes over. With reduced motion or no 3D the ride isn't offered.

**Train icon for signs [Najmi: "unique for KTM trains", with "Selat" below].** Three original options in `concepts/train-icon-T1.svg` to `T3.svg`, on the concepts page. **Najmi picked T2, the tiger.** It isn't used on the signs, trains or rail map yet. They don't replace the A3 logo. Don't copy the icon used on real Klang Valley signs or KTMB's logo.

**From and To, and "Easy from the kerb to your seat" [Najmi: "can we take inspo from their site"].** Ideas from [KTMB's Komuter Lembah Klang page](https://www.ktmb.com.my/komuter-lembah-klang/), in our own look. Don't copy its logo, photos or wording. The picker (`trip` in `index.html`) works out distance, stops, train and phases from `data.js`. It gives no travel times, because there is no worked timetable. The on-board coach is an idea, not a decided design. `easy-*.jpg` are screenshots of our own station pages.

**Station pages on phones [Najmi: "too full. compact it"].** One card holds the name, arrows, close-up stops and a slim route line. Tapping the route line opens the small map and the station strip.

**Intro: the window seat [Najmi, 24 December 2026].** The globe intro was too close to his personal site, so it became a train window. The title is printed on a pulled-down blind; scrolling lifts it and rolls the train. Towns pass in building order: phases 1 to 3 south from Port Klang (dawn to sunset), the blind drops for the change at Port Klang, then phase 4 north overnight, and KTM's existing track to Butterworth at dawn. A ticket gets a hole punched as each phase is finished. At the end the doors open onto the real globe map.

- `KEY` and `KN` in `index.html` are the timetable (scroll position to station number). `HR`, `HK` and `HN` set the light by station. `ZN` and `PLACE` say what stands outside at each station.
- The view uses only facts already in `data.js` and the light `models/area.glb` parts. It is imagined, not surveyed. Section 10 of the concepts page says so.
- The map on the page is only drawn at the end, so the Esri and NASA credit shows there.

**Sound [Najmi].** `sound.js` runs on every page. Ten tunes of our own, written in `music/src/compose.py` with sampled instruments (FluidR3 GM, MIT licence): platform, selat, night, melaka, ipoh, sarawak, sabah, elmina, putrajaya, klang. `DEF` sets the tune per page and `SPOT` per station. Place sounds (`AIR`: waves, port, birds, insects, town, aircraft, leaves) are made live in the browser. Browsers block sound until the first tap, so it starts there. The button turns it off and that is remembered. No KTM announcements, no songs by others, no imitation of the call to prayer. The styles are inspired by kroncong, sape and gong music, not taken from any real piece. Nobody has checked them by ear with players of those instruments yet

**Pick-up loop [Najmi, 24 December 2026: "should have a road to pick up"].** Every station has one, drawn in `land` in `index.html`, not in the models: in through the gerbang, a covered kerb on the left, round an island and back out, with parking off the way out. The bus stands at Manjung and Ayer Keroh hub have their own road to it. A road must never just stop at a station. The land's road and tracks start under the edge of the model, so keep that overlap if the model's edge changes.

**Pictures in `docs/renders/`** (86) show the current stations. They were rendered from the committed `.blend` files with the camera and exposure settings now in `build.py`. The `.blend` files themselves don't have the gates camera, the wider overhead camera or Kuala Selangor's brighter exposure yet.

**The station page.** `land` in `index.html` draws everything beyond the 40 m model: ground, sea or river, tracks, road, trees, houses, hills, sky, and the arrival side (gerbang, parking, drop-off, path to the gates). `PL` holds each station's ground, coast, road and mural position, and must match `blender/stations.js`. `AR` says what grows and stands around it. The land is a typical setting for the area, not a survey of the real site. Repeated props come from `models/area.glb`. The home page and the map card still show the model on its round base. `LIFE`, `WALL` and `tourOf` hold the close-up stops, and captions only describe what is in the model. `PH` holds the phases for the route line. The outline of Malaysia is Natural Earth, public domain (`data/outline.json`, copied into `data.js`).

**The globe** is `world` in `index.html`, shared by the intro and the map. One unit is 0.3 degrees. `map.jpg` covers 100.0004 to 103.9004 E and 1.1206 to 5.6116 N, and all pins and lines are placed from it. `intro` holds the scroll timings: each caption's `data-a` and `data-b` are its start and end, from 0 to 1.

**Earth pictures** in `earth/` come from NASA (Blue Marble and city lights, public domain), taken from Najmi's own site. The colour map was shifted to line up over South-East Asia and tinted to match this site's sea.

**Adding a station**

1. Model it in Blender, or add it to `stations.js` and run the two scripts.
2. Export to `models/<slug>.glb`. The slug is the lowercase name with hyphens.
3. After shrinking (next line), make its light copy too: `node lite.mjs <slug>`. Without it, phones get a missing file. It only reads the full model.
   Shrink it: `node shrink.mjs <slug>` from `blender/` (setup is at the top of that file). It skips models that are already shrunk. For the shared props, export `area` from `draft.html`, copy it to `models/area.glb` and run `node shrink.mjs area`.
4. Add its name to `MODELS` in `index.html`, and set `model_3d` to true in `data/stations.json`.

**Model rules the site relies on:** disk radius 40 m, station centred, tracks in front. Materials named `glow…` light up in the evening. Materials named `plants…` sway. Kuala Selangor's fireflies are added in `index.html`.

## 8. Notes for the tasks

- Station ideas are in `data/stations.json`.
- Paddy fields are the heaviest part of a model. `shrink.mjs` merges small objects and compresses the rest. The `.blend` files keep full quality.
- The new models are concepts drawn from the short station notes, not surveys. The leaning tower, the lighthouse and Fort Supai are simplified and not to scale.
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

### Local details in the stations added after the first ten

Read on the page itself, 23 December 2026:

| Station | Detail in the model | Source |
|---|---|---|
| Teluk Intan | Tower looks eight storeys high from outside, has a clock, built 1885, leans | https://en.wikipedia.org/wiki/Leaning_Tower_of_Teluk_Intan |
| Telok Mas | Small gold boat on the roof, for the legend of the boat that sank with its gold | https://penang-traveltips.com/malaysia/malacca/telok-mas.htm |
| Semerah | Blue shophouses at the back | https://www.penang-traveltips.com/malaysia/johor/batu-pahat/semerah.htm |
| Batu Pahat | Well cut from rock, linked by legend to the town's name. The real well is at Minyak Beku | https://en.wikipedia.org/wiki/Batu_Pahat_Well |
| Kuala Linggi | Fort with four cannon | https://en.wikipedia.org/wiki/Kota_Supai |
| Teluk Kemang | Birdwatchers and migrating raptors, mid-February to mid-April | https://www.freemalaysiatoday.com/category/leisure/2022/03/24/watching-migrating-birds-of-prey-at-tanjung-tuan-lighthouse |
| Banting | Oil palms and mangroves, as on Carey Island | https://www.malaysiakini.com/news/123773 |
| Sungai Besar | Fishing, coconuts and farming | https://en.wikipedia.org/wiki/Sungai_Besar |
| Kuala Sungai Baru | Fishing as the main work | https://en.wikipedia.org/wiki/Kuala_Sungai_Baru |
| KLIA | "Airport in the forest" idea | https://bernama.com/en/thoughts/news.php?id=2519829 |
| Ayer Keroh hub | Long-roofed Melaka house, as shown at Mini Malaysia | https://en.wikipedia.org/wiki/Malaysia_Heritage_Studios |
| Butterworth | Double-deck ferry. Yellow is confirmed only for the preserved museum ferry | https://www.thestar.com.my/lifestyle/culture/2026/01/28/penang-ferry-museum-charts-a-cross-channel-legacy |

**Not confirmed. Check with local people:**

- Manjung: the charcoal clay ovens for gong pian. A Malay Mail article describes them, but the page could not be opened, only its search summary: https://malaymail.com/news/eat-drink/2018/04/29/ready-to-savour-sitiawan/1624925
- Kuala Linggi: that the fort's walls are red laterite.
- Port Dickson: the opening year of the old railway. The town council's page gives 1891 as the year it was proposed. No date is shown in the model.
- Butterworth: motorbikes and bicycles waiting to board (search summary only).
- Batu Pahat: the art deco shops and the garment trade. Semerah: the orchards. Both come from the station notes.
- Iskandar Puteri: facts about the Sungai Pulai mangroves. The Ramsar site was down.
- Parit Raja Selatan: nothing was found on UTHM student building projects.
- Temerlok: nothing was found. The model claims nothing and its board stays blank.

Vegetable plots, parks, goats, cats, food stalls and traffic are general scenery, not claims about a town.
