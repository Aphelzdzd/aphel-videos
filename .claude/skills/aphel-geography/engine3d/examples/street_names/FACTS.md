# Ten streets with funny names (MADE Dec 30, 2026: `ms69_kalye_names.mp4`, not posted yet)
Same shape as `school_names` (ms53): a short joking talk whose answer IS the street name, 1/10 counter, big name on top. The owner asked for exactly this model after refusing a longer table of reasons.
| Street | Place | What the map shows (Overture Maps 2026-12-16.0 / OpenStreetMap) |
|---|---|---|
| Teka Street | Makati | among streets with tree names (Yakal, Kamagong, Guijo, Dungon); Wiktionary: teka = teak, from Spanish "teca" |
| Walang Walang Street | Panabo, Davao del Norte | about 340 m |
| Paramdam Street | Taytay, Rizal | about 130 m |
| Pakiusap Street | Caloocan | about 80 m |
| Manahimik Street | Taguig | about 200 m |
| Biglang Liko Street | Silang, Cavite | 250 m, no sharp bend (the swerve is a joke) |
| Cheese Whiz Street, Eden Cheese Street | Davao City | about 130 m apart, straight line |
| Tsismosa Street | Santa Cruz, Laguna | 149 m, off Zamora Street |
| Dito Street, Doon Street | Valenzuela | 107 m and 101 m; 30 m apart at the nearest point, straight line, own measure |
| Batugan Street | Siruma, Camarines Sur | 1.1 km; Siruma Central School and Siruma National High School both carry it in their map address |
- Most names have only the map as source. Nobody wrote down why, so the video gives no reasons except "Puno pala" for Teka
- Lit blocks are the real buildings beside each street, drawn taller. People, signs, wallet, bread, neighbours, bed and students are drawings
- Kind tone: the joke is on Juan, never on the people who live there. The crush scene is two adults
- Voice: one James take of 55.2 s; silent gaps shortened, tempo 1.16, video 46.8 s (`getv.py`). The audio was not listened to

Build: download with `getall.py` (as in `school_names`), `camp.py` (real line of each street from its name), `city2.py <name>` per city, `patches.py` inside `prep.py`,
then `flat.py` + `blend.py`: the area outside the 3D city is a sharp drawn map that fades into the photo at its edge, so no blurry photo and no grey box on the flights.
Maps in Metro Manila must sit side by side, not overlap. `city.js`: the uniform `cx` cuts the houses around the stage down to `cx.w` km, so a real tower never hides Juan.
`lines.txt` = one spoken line per row; `l(line, word)` in `story.js` and `cues.py` gives its time. The camera leaves only after the sentence is finished.
