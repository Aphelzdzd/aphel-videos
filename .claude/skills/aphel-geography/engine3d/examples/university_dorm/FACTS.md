# Facts: dorm battle, UST, La Salle, Ateneo and UP
Version 2 (Dec 30, 2026): the owner asked for only the top universities and the dorm as the focus. Video made Dec 30, 2026 (`ms57_dorm_battle.mp4`).

- **Why these four:** called the "Big Four" (Wikipedia, Metro Manila). Say it is that nickname, not our own ranking.
- **UST:** 85 places named dorm, boarding house or bedspace within 1 km (Overture Maps, Dec 2026, own count). Six-bed rooms exist in listings; the shampoo is a joke.
- **La Salle:** about 160 places with condo, tower or residences in the name within 1 km, 41 dorms without the seamen's ones (same count; includes offices and rentals, so say "ang daming condo", never the number).
- **Ateneo:** Cervini, Eliazo, University Dormitory North and South, International Residence Hall, all on campus (Wikipedia; Ateneo University Residence Halls). Four to a room in 2023.
- **UP Diliman:** residence halls on campus; 493 ha; the only university in Metro Manila with its own jeepney routes, Ikot and Toki (Wikipedia).
- **Friday trip home:** illustration. Draw only a few sample provinces. Nobody "wins": the joke answer is Nanay's cooking.
- Jokes are about dorm life, never about the students of one school. Do not name or show a real private dorm or condo.
- **On-screen "mga 370 m":** 365 m in a straight line, University Dorms South to Science and Engineering Complex A (map outlines).
- **Jeep direction:** Ikot runs counterclockwise, Toki clockwise (iskomunidad.upd.edu.ph). The yellow loop is only the Academic Oval, not the full route.
- **Taft towers in light blue:** real buildings of 50 m or more within 800 m, drawn taller. Not all are condos, so the screen says "matataas na gusali".

## Build notes
`cam(t)` in the story (free close-up camera, called after the map camera) is in the engine now. Order: getall.sh with places.json, `prep_city.py <ust|dlsu|admu|upd>` (four at once), `patches.py`, `geo15.py`, `mix.py`, `render.sh`.

**Version 2 (owner: "medyo nagba-blur"):** the satellite photo (10 m per pixel) looked blurry around the 3D city in close views, and the square edge of the city showed. Fix: `flat.py` draws a sharp map of real streets, houses and water for the whole metro (M3 2.2 m per pixel, M5 5 m per pixel for the wider area, M4 the home province); the 3D cities stand directly on it, no `L_` photos. The UP city now covers the whole campus. Put a clean lawn (`yard`) under models, because street shadows look blurry there.
