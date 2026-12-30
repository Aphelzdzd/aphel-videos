# train_lines: three real railway lines with a giant Juan on the roof
- `lines.py` joins the real track pieces (Overture `segment`, class light_rail / subway) and gives the km of all 51 stations (Overture `infrastructure`).
- `mapN.py L` draws a second, sharper Metro Manila map (`N`, 306 px/km) inside `L`; `scene.js` needs `N:5` in the layer list.
- `story.js` = parts of `road_1_to_10` + new parts: `viaduct(k)` with a height profile `HF` (the track goes down before Katipunan), `mkTrain` with `seat()`, `toy()` for wide views,
  `BD` city blocks that rise ahead of the train, `kat` (station inside a slice of ground), `mall` (lifts to show the depot), `TRI` (the loop on the real rails), `bar()` (route bar with one dot per station).
- `KM` = where the train is at each spoken word. Sitting poses for Juan in `scene.js` (sit, sitcheer, sitpoint, sitshock, zzz) use a chair pose: knees forward, shins down, never legs spread; `k[9]` may be a function, so Juan keeps one size in the world.
- **Riding on a train roof can be copied, so it is a red topic on TikTok.** The owner asked for it. Kept safe by: Juan is a giant on a toy-size train, he sits on a real seat with a backrest and a belt (`seatG`, `belt` in `scene.js`), "SA VIDEO LANG ITO, HUWAG GAGAYAHIN" in the opening, a small "Cartoon lang" line on every later frame, and a warning in the caption. The warning never names the dangerous act on screen.
- **Second version (Dec 30, owner's order).** The first cut was 95 s and he found James slow and changed. Causes: long gaps added between lines (73 s of speech became 95 s), no speed-up, script sent as separate lines.
  Rule from now on: **send the script as one paragraph, cut pauses to .22 s, then `atempo` (at most 1.16) to about 35-40 s** (`getv.py 35`). Never stretch the voice to make room for pictures.
- Order he wants for "explain" videos: where it goes (whole line on the map, both ends) -> what it passes, one by one -> one fun fact -> next. No jokes.
