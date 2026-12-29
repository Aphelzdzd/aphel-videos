# Streets modelled in Blender, standing on the real 3D map
Owner's order (Dec 30, 2026): when a video shows a street, build it in Blender so it looks like a real street, then put it on the map.

1. `uv venv -p python3.13 v && uv pip install -p v/bin/python bpy==5.2.6 numpy pillow oidn` (no Blender program needed, no GPU).
2. `kit3.py` = shapes, dirty materials, signs, light. `parts.py` = pole with meters and cables, wires, motorcycle, food cart, stools, plants, cone, aircon, jeepney, car, shop. `espana.py`, `ortigas.py` = two finished streets (`build()` + `CAM`). x = across the sidewalk, y = away from the camera, z = up, metres.
3. Look first: `FONTS=<folder with Montserrat.ttf> v/bin/python espana.py out/a.png` (about 30 s).
4. `bash all.sh` paints light and shadow into one picture per group (`bake.py`, 6 samples), cleans the grain (`den.py`), then `fill.py <jpg>` fills empty parts. About 20 min on 4 cores.
5. The story loads `out/<street>_<group>.bin/.jpg` as plain pictures (see `strip()` in `../examples/sidewalk/story.js`), scale `RM=.0015` km per metre, along the real road. Things that move (jeep, bus, falling column) are their own group.

Rules: made-up shop names only, no real brands or plate numbers; write "ilustrasyon" on the picture. A real place gets its real map around it, but the street itself is not an exact copy: say so.
