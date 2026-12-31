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
   Then `python voice_rhythm.py "reveal word=0.55" ...` gives the voice its pauses back (rules in `STORY.md`). Do it before `story.js`: all timing follows it.
3. Set `patches.py`, then `python prep.py`.
4. Write `story.js` and `cues.py`. Everything is timed with `w('word', nth)`; the word must be spelled exactly as in
   `words.json`, capitals and `!` included.
5. `bash sheet.sh 0,1.8,3 5,7,9`, look, fix, look again. Then `bash render.sh`, then `bash check.sh` and look at
   `final.jpg`. One render at a time. Globe scenes: about 5-8 minutes for 33 s.

**Never let the 10 m satellite photo fill a close view (owner's order, Dec 30, 2026: it looks blurry).** Run `flat.py <name> <folder with building, segment, water, land_use parquet> <west> <south> <east> <north> <height px>` for the area around every 3D city and use that picture instead of an `L_` photo. In `data/meta.json` list the bigger map before the smaller one, name each one under its parent in `cfg.nest`, and flatten the relief of the map below it near the edges.

## Examples (`examples/`)
| Name | Use it for |
|---|---|
| `straight_east` | travel along a line: 3D ship, camera that follows it, km counter, calendar cards, trade route, confetti |
| `coastline` | A vs B scoreboard, green island close-up, glowing rings around the globe |
| `eight_countries` | one side against many: stacked bar that fills as each country is named |
| `top5_mountains` | real mountains: `maps.py` makes sharp drawn close maps and 3D peaks from 30 m heights, `mount()` grows them out of the map or cuts them out as blocks; height ruler, sea of clouds, frost |
| `everest_cutaway` | cross-section of the sea with things dropped into it; needs its `prep2.py` as well |
| `bus_ferry` | a road trip: bus on the real route, RoRo ferry with ramps, real-shape bridge, island strip, ticket. Run its `route.py` for `data/route.json` first |
| `barkada_gitna` | cities as raised pieces of the real photo, population as height, rubber bands and a moving knot. `lib.js` = Juan on screen, stick friends, chat bubble, phone alert, pin |
| `farthest_from_ex` | distance runs on the wide map, country coloured into zones, range circle |
| `nasaan_c1_c4` | real city roads drawn on their true line (`rings.py`), cars on them, road signs as a scoreboard, a gap with barriers, a walking spider |
| `aurum_bar` | gold club, woman turning into a ghost, 30-day counter, one sign dropping inside another on the map, DJ, ticket. Needs `student_bar/toon.js`; map part + people part joined by `join.py` |
| `fusion_alley` | food street: stalls popping up along a real street at 4 PM with bulbs and a crowd, night alley backdrop (`alley.html`), nine foods (`foods.js`), three vloggers with cap, shades that slide, headset, ring lights, shopping bags, take counter, price tags. Its `city.js` hides houses along a line (`cx`-`cy`) instead of two circles. Needs `street.py` centred on the street; map part + people part joined by `join.py` |
| `samgyupan` | food and friends: round grill with pork that cooks (`strip(c)`: 0 raw, 1 cooked), scissors, lettuce wrap, side dishes (`sam.js`), restaurant backdrop (`resto.html`), four friends, plates that stack, calendar; map with 1,159 lights that switch on from south to north, small pins, 24-hour clock. `maps.json` holds the frame ranges of the map part; map and people joined by `join.py`; `pv.sh` = fast preview |
| `study_cafe` | couple at a table holding hands (`duo`, `hold`), iced coffee whose ice melts (`iced(m)`), books that flip, two-floor cut-away with sockets and wifi, cafe and home backdrops (`cafe.html`); 213 cafe pins on the 3D Sampaloc city of `fusion_alley`. `build.py` = common head + friends of `samgyupan` + own `scenes.js` -> `film.html` |
| `food_province` | four dishes (`food.js`: lomi that is built step by step, batchoy, kinalas, chicharon), Juan whose belly grows and who rolls home, wok, eatery backdrop (`kar.html`); maps with glowing pins, lit province outlines (`area`), count tags. `data.py` = pins and outlines |
| `bgc` | three invented people each in a coloured picture frame (`fr`): RK with ten shopping bags (`sbag`), Nepo Baby in a spinning chair, Sir with falling shades; coloured shadows with "?", front-view cars, `bgc.html` backdrops (shop, office, garage, street); cutaways of a flood tank that fills and a tunnel under a road. Map: pin drop, army camp of barracks and tents, city that grows, embassy tags, 737 dots. `toon.js` has `extra` (drawn on the head) and `bodyx` (drawn on the body) |
| `school_names` | nine small 3D cities in one film (`city.js` with a name), long hop flights between provinces, campus blocks that rise in colour with a black name tag, student crowd around it, trees placed on the green parts of the photo, pond with cows and carabaos (`beast`), 1 km ring between two schools, ten numbered pins on the national map |
| `barangay_names` | same look as `school_names` for five villages: name, then the reason as one picture on the real map: two paths that miss each other at a creek, a shade tree with resting travelers, a palm that becomes a hut roof, a fat fish jumping by the real coast, a man in the river and a thigh that lights up |
| `sm_mercury` | a brand history told on two real 3D places (SM City North EDSA with its real outline, Carriedo Street): small shop, 91 pins with a counter, crossed-out shop, legend scene with a clear label, two sides that do not agree, a city outline used as a size for a number, snow for aircon |
| `top5_pinoy_brands` | a countdown over five real 3D places with a 5-4-3-2-crown progress strip: shops with a real object on the roof, fries, chip bags, bananas and ketchup, noodle bowl, ice cream, crown; branch dots on the map and two bars that compare counts |
| `malls_top10` | ranking video on eight real 3D cities: name sign, count-up, size bar with one fixed yellow line, true-size squares on the map for the top three, floors that slide out into a carpet, pins with counts |
| `sm_land_before` | before and after on real 3D cities: sea, soil and mud that spread over the ground (`pool`), buildings that appear one by one with years, bidding paddles, a child that grows up for the last question |
| `sm_seaside_reclaimed` | how sea became a mall, one scene per line: real outline of the reclaimed land that turns into sea and fills with soil (one shader), rock wall with a km counter, cutaway with tipping trucks, quarry, rows of 855 trucks, a round mall that grows floor by floor, factories, ice rink |
| `university_dorm` | four dorm towers on the whole metro, then four real 3D campuses with a coloured outline: a dorm room that opens like a doll house, a condo balcony seen from the air (free close-up camera), a run from dorm to class, a jeep on the UP oval, glowing lines home, a house with Nanay's dish, and three models for the last question |
| `mrt_philippines` | route that grows over land, 3D train on it, train in a tunnel under the sea floor, crowd in a line |
| `reef_beach` | underwater reef with living polyps, coral breaking into sand, real satellite beach colours, volcano to coast. `patches.py` needs scipy |
| `phantom_island` | old paper map that unrolls over the globe, year timeline, eraser, floating island with hills, cutaway of the real trench. Run its `antique.py` after `prep.py` (needs scipy) |
| `lubang_1974` | history on the map with people: 3D jungle camp, extra stick people in costumes (`man`), plane dropping paper, year strip, candles for the dead |
| `fort_battleship` | 3D fort-ship in the sea: rock that is blasted flat, concrete pour, turrets that fire, war sky, rusty present day |
| `lost_bomb` | aircraft carrier and jet, sinking with a depth counter, spotlight on the seabed, claim circle against the true distance |
| `silver_dump` | barge at night dropping crates with splashes, submarine, falling stack of crates, divers, crates raised by rope, coins |
| `manila_mexico` | stone palace at night, Mexican plaza, jail, eyelid blink, TOTOO / ALAMAT cards for legend against fact |
| `galleon_oregon` | galleon, cargo on a pier (silk, porcelain, beeswax), storm, beach wash-up, sea cave, ghost ship |
| `sunken_cemetery` | volcano that grows with lava, land that sinks under the sea, underwater graves with coral and fish, big cross |
| `fake_cannons` | comedy: mat rolled and painted into a cannon, coconut pile, march, white flag, broom and slipper |
| `scripted_battle` | warship against a walled fort, clapperboard, secret deal with a script page, calendar flip, news line that stops short, closing gate |
| `island_for_hat` | golden hat over the map, crowded boats, beach crowds, trade by hand, balance scale with an island, old book, debate |
| `moa_reclaimed` | **the owner's reference style**: land built step by step on the real coast (rock wall, sand spreading, roller, mall), two short cutaways |
| `irosin_caldera` | real terrain cut open: eruption, magma chamber that empties, ground that drops, pit that fills, new volcano |
| `barracuda_lake` | karst lake cutaway with real shapes: depth ruler, thermometer, fresh water over salt water, heat that stays below |
| `binondo` | **real 3D city**: old Manila and back, a glowing island, night with lit windows, Jones Bridge, church, Chinatown arch, lantern street, couples |
| `review_centers` | same real city and look as `university_belt`: two scoreboards (20+ schools, 40+ review centers), map pins that change colour inside a 300 m ring, Juan in a toga on the real street, lanyard swap, licence card, night ending. Needs `university_belt/geo.py` and `rc.py` for the pins. **Close to the ground (camera under 0.6 km) the map photo is blurry: use `street.py`**, which draws the real roads, lane lines, crossings and pavements as sharp shapes (owner's note, Dec 28, 2026) |
| `bus_terminals` | provinces in terminal colours (one striped), bus fronts with signboards riding on lines (`drawBus`, `run`), viewer comment cards, three buses for the end question |
| `bus_owners` | reusable 3D parts on the map (`prop`): post-war truck with bottles and riders, bus with any sign (`mkBus`), house with a yard and repair shop, terminal; people with caps, wrench, toga or hard hat; letter tiles that drop out of a name |
| `hepa_lane` | one food street that lives, dies, returns and dies again on the real U-Belt map: gate with a two-sided board that flips and falls, stalls that go one by one with smoke, a big street-food cart (wok, sauces, umbrella, stick that dips), day counter, distance line to the new street. `street()` makes a food street on any line; `c()` aims the camera at a point on it. Its `city.js` hides houses along two lines. Uses the data of `fusion_alley` |
| `free_universities` | five real campuses on one map of Manila, ranked: each campus lights up (`camp()`), a round lawn (`yard()`) carries one big moving model for its specialty (gears, 105 examinees, blackboard, calculator, beating heart), a yellow line leads to the next campus, a tower of 229 schools fills up, five school models open their gates. `prep25.py` builds the 3D area on a plain drawn ground (no satellite blur), `flat.py` draws everything outside it, and `city.js` stops the satellite layer from showing through |
| `free_university_courses` | Part 2: one course per campus on four 3D areas (TUP, NAAP, UP Diliman, PUP) joined by a map of the whole metro. Comment cards pile on Juan, sewing machine and runway, 103 examinees with an airliner, laptop with a live ranking, request bars, a tower that lights one window per passer, gavel, two gates with a receipt that unrolls. `mg.py` joins several street downloads, so no strip of the blurry photo shows |
| `road_1_to_10` | ten real roads as ten chase scenes: `path(t)` (put `if(ST.path)c=ST.path(t);` in `camera()` of scene.js) follows a vehicle along `road()` and turns like a clock hand; `ahead()` puts the destination in front of the camera; vehicles with a destination board (`mkBus`, `mkJeep`, `mkCar`, `mkTrk`); `viaduct()` + `mkTrain()`; landmarks (church, monument, UST, QC shrine, dome, toll gate, crane, bancas, big shoe, duck); 1-10 list at the side; `map26.py` draws a map that stays sharp from 10 to 80 km |
| `school_names_2` | ten 3D campuses joined by one road trip: legs `LG` with jeep `j`, ferry `s` (jeep on deck) and small plane `p`, Juan at the wheel (`rider`), `path(t)` goes campus - map - campus (needs `if(ST.path)c=ST.path(t);` in `camera()`), the vehicle waits until the camera is high, `near2` keeps it in the picture, 2D clouds hide the soft heights of the photo (2 to 25 km); one picture per name: copying students, astronaut and rocket, report card with heartbeat, hammock, giant graduation cap, hiding trees, swamp, clock, spotlights. Layer boxes: keep a campus well inside its M box or the P layer covers it. `VW` = wide look from the school to a second place (`extra.json`: streets as `tubeOn`, second campus by `city2.py` as colour id 2); `l(n,word)` reads times by script line; `align.py` + `pauses.py` make word times from the pauses and add ride time to the voice |
| `university_bawal` | SAMPLE stage: three campuses, landmarks (arch, fountain, Oblation, jar statue), `cut` shader = ground that really sinks, `rel()` = place people beside a landmark as the camera sees it, meter that grows, attendance sheet |
| `train_lines` | three real railway lines ridden end to end: raised track that dips underground (`viaduct`, `HF`), trains with Juan sitting on the roof (`seat()`), city blocks that rise ahead, route bar with all stations, station names passing by, a station inside a slice of ground, a mall that lifts to show the depot, toy train for the wide views, loop on the real rails. `lines.py` takes tracks and stations from Overture; `mapN.py` = sharper inner map. Riding on a roof needs its warnings: see its `NOTES.md` |
| `university_belt` | **real 3D city**: campuses as raised colour blocks, 1 km circle with a counter, Intramuros walls, a building that flies to its new place, crowds on real streets, stall, dorm, jeep |
| `japan_closer` | first version of the engine: distances. It brings its own older `scene.js` and `mix.py` |

## photo.py: natural satellite close-ups
`patch()` paints the sea neon and leaves dark shadows when the camera is near. For close-ups put `exec(open('photo.py').read())` in
`patches.py` and use `photo('N',14,13,lon0,lat0,lon1,lat1,width,feather,...)`: real sea colours, water kept flat. `flat(name,polygon,grow)`
flattens the ground inside a shape. Needs scipy. Land is drawn x6 too high; near mountains multiply the `.bin` heights by .3-.4
(last lines of the `irosin_caldera` patches).
- Speech bubbles before about 1.3 s float without Juan during the dive from space: start him off screen, first bubble at 1.3 s.

## The real 3D city (any town, from OpenStreetMap / Overture Maps)
Use it when the story is inside a town. Every footprint, street and river is real; most heights are estimated by size, so say so in the caption.
1. In a `city/` folder beside the project run `python city_get.py buildings building W,S,E,N`, then `transportation segment`, `base water`,
   `base land_use`, `base infrastructure`, `places place` (free, no key, needs `pip install pyarrow mapbox_earcut`). About 5 km x 5 km is plenty.
2. `patches.py`: after `photo()` call `city('../city',(lat,lon),(km east,km north),4096,{id:[polygons]})`. The ids can be coloured one by one.
3. `story.js`: `city.js` gives the city, `cityprops.js` gives people, church, bridge, arch, walls, old houses, lanterns, stalls, jeep, crowds.
   Dials in `U`: `gr`/`gc` buildings grow from a point, `old` land before the city, `ni` night, `wg` glowing water, `isl` glowing area, `dim` grey city,
   `hc[id]` colour and strength (1 to 2 also grows it alone), `cx`/`cy` circles where buildings are hidden so a landmark or a person can be seen.
- Good camera: 0.8-2 km away, tilt 45-60. In a street: 0.1-0.2 km, look along the street's own direction, aim about 40 m behind the subject.
- Credit in the caption: `© OpenStreetMap contributors, Overture Maps Foundation`. In `words.json`, `"b":1` ends a caption group at a full stop.

## kit.js: ready parts for scenes that are not on the map
`import kit from './kit.js'; const X=kit(A)` gives: `world({wave,dry})` (sky, animated sea, lights; `mood(t,night,red)`),
`deep()` (underwater with light rays and sand; `mood(t,dark,rise)`), `camJ(x,y,z,distance,yaw,pitch,t,shake)`,
`man(scene,{limb,torso,hat})` with `.set(t,x,y,z,size,pose,face,opacity)`, `galleon`, `crate`, `puffs`, `boom`, `splash`, `pts`,
`chip`, `arrow`, title colours `RD GR BL WT`, and `Q(t,x,y,pose,face,bubble,size)`: Juan at a screen place in pixels
(x 165 or 905, y 1395 keeps his feet above the caption). `fort_battleship` and the five after it use it.

## sets.js: props for history scenes
`import sets from './sets.js'; const Z=sets(A,X)` gives: `box cyl add line hull` (simple shapes), `ground`, `beach`, `mts`, `palm`, `room` (night
room with a table), `cannon`, `matM`, `roll`, `coco`, `stM` (stone wall), `cloth`+`flagM` (waving flag), `goldHat`, `slipper`, `walis`, `confetti`,
and for people `salakot(m)`, `rifle(m)`, `stache(m,colour)`. The last three examples use it.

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

- Point lights and spotlights: start near 5-25. Above 60 they burn the ground white or yellow.
- `w('Word')` with a word that is not in `words.json` stops the page: the sheet then times out after 30 s.

Known limits: heights are exaggerated (land x6, sea x2.2) for looks, so never read a height off the picture.
Outlines of tiny islands are simplified; pin them by coordinates.

`python3 seafix.py . C N Q` (from the project folder) gives the close-up patches N and Q the sea of the wide patch C, so no square shows. Run once, after `prep.py`.

**Street scenes:** build the street in Blender (`blender/README.md`, example `examples/sidewalk/`) and stand it on the 3D map.
