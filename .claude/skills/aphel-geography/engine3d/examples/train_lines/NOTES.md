# train_lines: three real railway lines with a giant Juan on the roof
- `lines.py` joins the real track pieces (Overture `segment`, class light_rail / subway) and gives the km of all 51 stations (Overture `infrastructure`).
- `mapN.py L` draws a second, sharper Metro Manila map (`N`, 306 px/km) inside `L`; `scene.js` needs `N:5` in the layer list.
- `story.js` = parts of `road_1_to_10` + new parts: `viaduct(k)` with a height profile `HF` (the track goes down before Katipunan), `mkTrain` with `seat()`, `toy()` for wide views,
  `BD` city blocks that rise ahead of the train, `kat` (station inside a slice of ground), `mall` (lifts to show the depot), `TRI` (the loop on the real rails), `bar()` (route bar with one dot per station).
- `KM` = where the train is at each spoken word. New sitting poses for Juan in `scene.js`: sit, sitcheer, sitpoint, sitshock, zzz; `k[9]` may be a function, so Juan keeps one size in the world.
- **Riding on a train roof can be copied, so it is a red topic on TikTok.** The owner asked for it. Kept safe by: Juan is a giant on a toy-size train, "Cartoon lang ha, huwag gagayahin!" in the voice, a BAWAL sign on screen and a warning in the caption.
