# Mind the Train

One site for six imagined railways: KTM Selat, LRT Laluan Ipoh, KBK in Sabah and Sarawak, the Melaka tram, LRT Elmina and the Putrajaya Monorail.

Read `docs/HANDOFF.md` first. It has the full story, decisions and next steps.

- Static site, no build step. Serve with `python3 -m http.server`; models don't load from `file://`.
- `index.html` is the front page, a 3D ride drawn by `dream.js`. `ktmkbk.html` is KTM Selat and KBK together, `melaka.html` is the tram, `ipoh.html` is LRT Laluan Ipoh, with its files in `ipoh/`. `elmina.html` is LRT Elmina, `wishlist.html` is the Klang Valley wishlist, `studies.html` is the studies and news page, `map.html` is the shared map of both and `putrajaya.html` is the Putrajaya Monorail. KBK has no page of its own: it lives in `ktmkbk.html`. `slice.js` is the 3D viewer and `land.js` is the world around a round station. `nav.js` is the Lines menu on every page. `pierce.js` is the flight between pages, `lite.js` is the light 3D for weaker devices and the wait between stops, `malaysia.js` is the 3D map of Malaysia, `sound.js` is the music and place sounds on every page.
- KTM Selat's code is in `ktmkbk.html`; its station content is in `data.js`. `data/` is the clean reference copy and isn't loaded by the site, so change both.
- `blender/build.py` overwrites the `.blend` and GLB. Never run it on a station that was edited by hand.
- After changing a station's GLB, run `node lite.mjs <name>` in `blender/`. Weaker devices load that copy.
- Test at 390 px wide as well as desktop, and check the browser console.
- English only unless asked. Plain, short wording.
- Keep the "Independent concept, not a KTMB project" line and the Esri credit.
- Don't invent local facts. If a detail about a town is unsure, say so.
- No Claude co-author or "Generated with" lines in commits or pull requests.
