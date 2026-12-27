# 3D map engine (the default look)

Real 3D Earth in three.js: satellite photos on true mountains and seafloor, raised flag-countries, routes, light beams,
3D objects, 3D Juan, scoreboards, captions. Rendered frame by frame in headless Chromium.

`scene.js` is the shared engine: do not edit it for one story. A story lives in three small files.

| File | What it holds |
|---|---|
| `patches.py` | map boxes and raised flag shapes. `A` globe is always there; add close-ups `B`, `C`, `D`... |
| `story.js` | camera, Juan, titles, scoreboard, props |
| `cues.py` | sound effects, and the short music dips before reveals |

## New video
1. `EXAMPLE=<name> bash new.sh <empty folder> <flag codes>` makes a project outside this repository (needs the Map
   Shorts plugin). Pick the closest example; everything of its story must be replaced. Save the voice as `voice.mp3`.
2. `python mkwords.py raw.json "spoken number=numeral" ...` makes `data/words.json` from the transcription.
3. Set `patches.py`, then `python prep.py`.
4. Write `story.js` and `cues.py`. Everything is timed with `w('word', nth)`; the word must be spelled exactly as in
   `words.json`, capitals and `!` included.
5. `bash sheet.sh 0,1.8,3 5,7,9`, look, fix, look again. Then `bash render.sh`, then `bash check.sh` and look at
   `final.jpg`. One render at a time. Globe scenes: about 5-8 minutes for 33 s.

## Examples (`examples/`)
| Name | Use it for |
|---|---|
| `straight_east` | travel along a line: 3D ship, camera that follows it, km counter, calendar cards, trade route, confetti |
| `coastline` | A vs B scoreboard, green island close-up, glowing rings around the globe |
| `eight_countries` | one side against many: stacked bar that fills as each country is named |
| `everest_cutaway` | cross-section of the sea with things dropped into it; needs its `prep2.py` as well |
| `bus_ferry` | a road trip: bus on the real route, RoRo ferry with ramps, real-shape bridge, island strip, ticket. Run its `route.py` for `data/route.json` first |
| `reef_beach` | underwater reef with living polyps, coral breaking into sand, real satellite beach colours, volcano to coast. `patches.py` needs scipy |
| `phantom_island` | old paper map that unrolls over the globe, year timeline, eraser, floating island with hills, cutaway of the real trench. Run its `antique.py` after `prep.py` (needs scipy) |
| `lubang_1974` | history on the map with people: 3D jungle camp, extra stick people in costumes (`man`), plane dropping paper, year strip, candles for the dead |
| `japan_closer` | first version of the engine: distances. It brings its own older `scene.js` and `mix.py` |

## story.js in short
- `export const cfg={flags,lifts:[[name,patch]],icons,nest:{B:['D']}}`; `nest` says which close-up lies inside which.
- `export default async A=>({K,C,SH,pre(t),post(t),local?,top?,follow?,clouds?})`.
- `K` Juan: `[time, lat, lon, pose, face, jump, 'bubble']`. The place can also be a function of time, or `[x,y,z]`
  (then the lon is a dummy 0). Poses: stand cheer point shock think shrug sad crouch fly; `null` hides him.
- `C` camera: `[start, seconds, lat, lon, distance, tilt, heading, drift, bump]`.
- `SH` whole-screen shakes, 3 at most. `follow(t)` returns `[lon, 0..1]` to keep the camera on something moving.
- `pre` moves 3D things, `post` draws on top: `hook`, `big`, `label`, `panel`, `txt`, `flash`.

## Learned the hard way
- Portrait is narrow: Juan leaves the frame easily. At distance 3,300 keep him within about 4.5 degrees of the camera's
  centre, at 8,000 within about 12.
- Juan sinks into the globe when seen from straight above. Give him a raised point, e.g. `P(-4,190,1100).toArray()`.
- Titles sit at y 300-470, captions at y 1500. Under a two-row scoreboard, put titles at y 600 or lower.
- Fly to a country before its word is spoken, or the label lands on the wrong place.
- For something around the whole Earth, look down from latitude 66 at distance 29,500.
- No credit text at the bottom of the picture. Credits go in the caption.

- Hide nothing behind Juan: put him on open sea beside the action, and keep 60 px between his feet and the caption.
- Check every count said in the voice (islands, ferries) against the real route before paying for the voice.

Known limits: heights are exaggerated (land x6, sea x2.2) for looks, so never read a height off the picture.
Outlines of tiny islands are simplified; pin them by coordinates.
