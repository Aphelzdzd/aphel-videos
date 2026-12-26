"""Look up Philippine places for a spec: python ph.py mayon | python ph.py cebu
Prints provinces (area, centre), volcanoes and mountains (lat, lon, height). Check key facts with a second source."""
import json
import os
import sys

from shapely.geometry import shape

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
q = " ".join(sys.argv[1:]).lower() or sys.exit(__doc__)
for f in json.load(open(os.path.join(D, "ph_provinces.geojson"), encoding="utf-8"))["features"]:
    if q in f["properties"]["name"].lower():
        c = shape(f["geometry"]).representative_point()
        print(f'province  {f["properties"]["name"]}: {f["properties"]["area_km2"]:,} km2, centre [{c.y:.2f}, {c.x:.2f}]')
for kind in ("volcanoes", "mountains"):
    for m in json.load(open(os.path.join(D, f"ph_{kind}.json"), encoding="utf-8")):
        if q in m["name"].lower():
            print(f'{kind[:-1] if kind == "mountains" else "volcano"}  {m["name"]}: [{m["lat"]:.3f}, {m["lon"]:.3f}], '
                  f'{m["elev"]} m, {m["class"] or ""} {", ".join(m["prov"] or [])}')
