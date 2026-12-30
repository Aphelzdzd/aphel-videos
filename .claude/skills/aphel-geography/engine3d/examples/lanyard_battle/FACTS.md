# Lanyard war of the U-Belt (MADE Dec 31, 2026 PH time: `ms70_palakasan_ng_lanyard.mp4`, not posted yet)
Idea from the two most-liked comments under the University Belt video. The owner's reading: TWO separate rounds. Round 1 = students of different universities. Round 2 = graduates whose different review centers compete. Never "university against review center".

| Line | Basis |
|---|---|
| "Mahigit dalawampu ang school dito, sa loob ng isang kilometro" | 20 campuses found on the map (OpenStreetMap / Overture) inside a 1 km circle around 14.6025, 120.9895, exactly 20, not more; Wikipedia counts at least 27 in the wider belt, and the map may miss some. Same wording as the earlier U-Belt videos; the caption gives both counts |
| "Mahigit apatnapu sila" (review centers) | 44 mapped review centers inside the same circle (`review_centers` example) |
| "karamihan, malapit lang sa PRC" | 32 of the 44 are within 300 m of the PRC main office on P. Paredes Street |
| PRC | PRC-NCR public transactions moved to Eton Centris, Quezon City in Oct 2025: said in the caption |
| Colours | UST gold, black, white; FEU green, gold; NU blue, gold (Wikipedia infoboxes) |
| FEU lanyard matched with the outfit | FEU Advocate article; the runway on Morayta is a joke |
| NU "May aircon!" | a viewer's joke, NOT checked: the caption says it is only a joke |
- No school logos, no real ID design, no real review center names (NURSING, CPA, ENGINEERING, REVIEW A / B). No school is called better than another
- Real places: Morayta corner Recto, España in front of UST, Nicanor Reyes (Morayta) beside FEU, M.F. Jhocson beside NU
- Voice: one James take of 49.5 s; silent gaps shortened, tempo 1.05, video 45.6 s. The audio was not listened to

Owner's order for this video (use it again): when a name is said, that person's own lanyard shows the same name, large, with a glowing frame; everything else goes darker; the campus lights up in the school colour on the same word.
Build: data from `review_centers` (city, campuses, pins); sharp streets from `street.py`. `FRM(z,y,d,tilt)` in `story.js` gives the camera spot that puts a person's feet at a chosen screen height: use it instead of guessing.
`lany(m,colour,name,bg,text,size)` = lanyard with a readable card; `L.c.position.z` moves it out from a gown or skirt. In `cues.py` never use `n` as a loop name (it is the length of the mix).

Opening the owner chose (Dec 31, 2026; model: the `review_centers` opening): the U-Belt from above, campuses lit in colour, one big figure in the middle and the title on frame 0. UST, FEU and NU stand on their campuses with lanyards; the camera dives to the street on "LANYARD mo!".
