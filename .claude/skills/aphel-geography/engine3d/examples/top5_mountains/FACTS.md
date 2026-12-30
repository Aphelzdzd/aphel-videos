# Ano ang pinakamataas na bundok sa Pilipinas?! (ms73)

Top 5 countdown, every mountain grows out of the map with its real shape.

| Said or shown | Checked | Source |
|---|---|---|
| Order: Apo, Dulang-dulang, Pulag, Kitanglad, Kalatungan | same order in the usual lists and in our own measure | Wikipedia pages; Copernicus DEM |
| Apo 2,954 m, "halos tatlong libong metro" | our measure 2,946 (30 m cells read sharp tops a little low) | Wikipedia: Mount Apo |
| Dulang-dulang 2,938 m, Pulag 2,928 m, "halos tabla" | others give 2,941 and 2,922; our measure 2,922.8 and 2,922.6 | Wikipedia; SummitPost |
| Kitanglad 2,899 m, relay stations on the top | our measure 2,877 | Wikipedia: Mount Kitanglad |
| Kalatungan "lampas 2,800 metro" | sources give 2,824 to 2,880; our measure 2,872, so no exact number is said | Wikipedia: Mount Kalatungan |
| Pulag: frost on the grass at times, sea of clouds | cold months | Wikipedia; SummitPost |
| Apo "Lolo ng lahat" | "grandfather of all", shown in quotes as its nickname | Wikipedia: Mount Apo |
| Three of five in Bukidnon | Kalatungan, Kitanglad, Dulang-dulang | Province of Bukidnon |
| Three Apos = about one Everest | 3 x 2,954 = 8,862 m against 8,849 m | Wikipedia |

Not confirmed: no official NAMRIA list was found. The caption says so.
Left out on purpose: the plane crash on Kalatungan (2025), the Pulag fire (2018), any joke about Dulang-dulang (sacred to the Talaandig).
Heights on screen: all five stand on the same scale (x1.75 on the map, x1.75 in the line-up, x1.9 beside Everest).

How it was built: `maps.py` (run with rasterio, scipy; Copernicus tiles in `../dem/`) paints close maps from height and slope, because the satellite photo is cloudy and blurry over the tops;
`mount()` in `story.js` is a real mountain that grows out of the flat map, or a cut block with soil layers. `seaalpha.py` keeps the sea of the country map. `scene_patch.txt` = the small changes to the engine's scene.js.
Voice: James, one take, 473 credits; `pad.py` adds a short breath before each flight.
Opening changed at the owner's request: not blocks in the sea ("panget") but the whole country, bright (`ph.py`), with the provinces of the five mountains lit in gold and one "?" tied to each place. Same voice, no new credits.
