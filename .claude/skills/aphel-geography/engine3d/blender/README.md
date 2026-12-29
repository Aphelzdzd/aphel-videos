# Streets modelled in Blender, standing on the real 3D map
Owner's order (Dec 30, 2026): when a video shows a street, build it in Blender so it looks like a real street, then put it on the map.

1. `uv venv -p python3.13 v && uv pip install -p v/bin/python bpy==5.2.6 numpy pillow oidn` (no Blender program needed, no GPU).
2. `kit3.py` = shapes, dirty materials, signs, light. `parts.py` = pole with meters and cables, wires, motorcycle, food cart, stools, plants, cone, aircon, jeepney, car, shop. `espana.py`, `ortigas.py` = two finished streets (`build()` + `CAM`). x = across the sidewalk, y = away from the camera, z = up, metres.
3. Look first: `FONTS=<folder with Montserrat.ttf> v/bin/python espana.py out/a.png` (about 30 s).
4. `bash all.sh` paints light and shadow into one picture per group (`bake.py`, 6 samples), cleans the grain (`den.py`), then `fill.py <jpg>` fills empty parts. About 20 min on 4 cores.
5. The story loads `out/<street>_<group>.bin/.jpg` as plain pictures (see `strip()` in `../examples/sidewalk/story.js`), scale `RM=.0015` km per metre, along the real road. Things that move (jeep, bus, falling column) are their own group.

Rules: made-up shop names only, no real brands or plate numbers; write "ilustrasyon" on the picture. A real place gets its real map around it, but the street itself is not an exact copy: say so.

## Juan, version 2 (real walking figure)
Owner's order (Dec 30, 2026): Juan must look presentable and his moves must be realistic.
- `juan.py`: one soft 3D figure (salakot, red polo, blue shorts, watch, white shoes, bayong). `Juan()` builds him, `pose({...})` bends him: hips, back, head, hands to a point in the world, feet on the ground.
- `act.py <street> <outdir> 0 87 1 720 4`: he walks up, avoids the obstacle and walks on. `Path` lays the footprints once, so no foot slides. Moves so far: turn sideways with the bag held high (`cebu`), duck (`baclaran`), lean round the post (`espana`), side steps with the back to the wall (`edsa`), stop and scratch the head (`ortigas`).
- The street is rendered once (`bg.png`); each frame renders only the box around Juan and his shadow. `put.py` joins them with a soft edge and a slow push-in. About 10 minutes for 435 frames at 720 px wide on 4 cores.
- Newer streets: `cebu.py`, `baclaran.py`, `edsa.py` (shared pieces in `street2.py`). `still.py <street> out.png` makes one picture.
- He stays on the sidewalk in every move; he never steps down to the road.

## A whole video from these pieces (sidewalk Top 5, Dec 30, 2026)
- `ph_map.py` draws the whole Philippines from above. `intro.py` is Juan alone on a clear background, for the opening.
- `fly.py <city> <outdir> 30 540 4`: the real city (every building footprint) in Blender light; the camera drops to the named road, painted yellow, with a red pin. It reads `<city>_cv.bin`, `_cc.bin`, `_ct.jpg`, `_city.json` made by the city builder; set `CITY_DATA`.
- `why.py`: reason, count, solution and question on one small street that changes in front of Juan.
- `full.py` joins all of it with titles and captions, `sfx.py` makes music and effects. Send this version without the voice first, so the owner can correct it before any credits are used.
