#!/bin/bash
# bash new.sh <empty project folder> [flag codes...]   e.g.  bash new.sh /tmp/x/palawan ph my
# EXAMPLE=coastline bash new.sh ...  starts from another folder in examples/ (default: straight_east)
set -e
here=$(cd "$(dirname "$0")" && pwd); out=$1; shift
eng=$(for f in ~/.claude/plugins/*/*/*/map-shorts/engine ~/.claude/plugins/*/*/*/skills/map-shorts/engine ~/.claude/plugins/*/*/*/*/skills/map-shorts/engine ~/.claude/plugins/*/*/*/*/*/skills/map-shorts/engine; do [ -f "$f/geo_render2.py" ] && echo "$f" && break; done; true)
[ -n "$MAP_ENGINE" ] && eng=$MAP_ENGINE
[ -f "$eng/geo_render2.py" ] || { echo "Map Shorts plugin not found: install or enable it, or set MAP_ENGINE"; exit 1; }
[ -e "$out/scene.js" ] && { echo "$out already holds a project"; exit 1; }
mkdir -p "$out/data" "$out/tiles"; cp "$here"/{prep.py,seafix.py,voice_rhythm.py,city.js,cityprops.js,city_prep.py,city_get.py,scene.js,shoot.js,index.html,mix.py,render.sh,sheet.sh,check.sh,mkwords.py,kit.js,sets.js,photo.py} "$out"/; cp "$here/examples/${EXAMPLE:-straight_east}"/* "$out"/
ln -sfn "$eng" "$out/ENGINE"; ln -sfn "$here/.." "$out/SKILL"; cd "$out"
cp ENGINE/fonts/{Anton-Regular,Montserrat,Montserrat-Italic}.ttf data/
for f in ph jp tw "$@"; do [ -f ENGINE/data/flags/$f.png ] && cp ENGINE/data/flags/$f.png data/flag_$f.png || echo "no flag file for $f"; done
python3 -c "import numpy,PIL,shapely" || pip install -q numpy pillow shapely
npm init -y >/dev/null; npm i --silent three
echo "ready: $out"
