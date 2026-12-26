# 3D map engine (the default look)

Real 3D Earth in three.js: satellite photos on true mountains and seafloor, raised flag-countries, flight arcs,
light beams, 3D plane, 3D Juan, distance scoreboard, captions. Rendered frame by frame in headless Chromium.

Working example: "Japan is closer than Manila". For a new video:
1. `bash new.sh <empty folder> <flag codes>` makes a project outside this repository (needs the Map Shorts plugin for
   fonts, flags, music and effects). Put `words.json` (`[{"t","d","w"}]`) in its `data/`, and the voice, if any, at
   `voice.mp3`. Work in that folder from here on.
2. `prep.py`: set the `patch(...)` boxes (A globe, B region, C country, D close-up) and flag/province overlays. Run it.
3. `scene.js`: edit `K` (Juan), `C` (camera), arcs, beacons, labels, `ROW` (scoreboard) and the `big()` titles.
   Everything is timed to spoken words with `w('word', nth)`.
4. `bash sheet.sh 0,1.8,3 5,7,9` and look at the frames. Fix overlaps before rendering.
5. Set the sound cues in `mix.py`. `DRAFT_SECONDS=2 bash render.sh` tests everything; `bash render.sh` makes `out.mp4`
   (it runs `mix.py` itself, lowers the music under the voice, uses 4 workers; one render at a time).

Known limits: heights are exaggerated (land x6, sea x2.2) for looks, so never read a height off the picture.
Outlines of tiny islands are simplified; pin them by coordinates.
