# Ten schools with funny names (MADE Dec 29, 2026: `ms53_school_names.mp4`, Facebook only, not posted yet)
Owner's order: the ten schools of a "Top 10" reel on Facebook, shown like our "20+ schools in 1 km". Only the list was used: own script, order and pictures.
**Facebook only.** "Inuman" trips the TikTok word check, and "Suso" and "Bayag" can be misread. Place names only: no alcohol, no body jokes, no jokes about gender.
| School | Place | Source |
|---|---|---|
| Walang ES | Lambunao, Iloilo | https://www.philatlas.com/visayas/r06/iloilo/lambunao/walang.html |
| Hindi ES | Bacacay, Albay | https://www.philatlas.com/luzon/r05/albay/bacacay/hindi.html |
| Ano ES | San Carlos City, Pangasinan | https://sites.google.com/deped.gov.ph/102227-aes/about-us |
| Parang ES | Marikina | Overture Maps campus |
| Tulo ES | Taal, Batangas | https://www.teacherph.com/schools/batangas/taal/tulo-elementary-school-107735/ |
| Putik Central School | Zamboanga City | Overture Maps campus |
| Suso ES | Santa Maria, Ilocos Sur | https://www.philatlas.com/luzon/r01/ilocos-sur/santa-maria/suso.html |
| Inuman ES, Cabading ES | Antipolo | https://www.gmanetwork.com/news/balitambayan/trending/842639/mga-paaralang-kuwela-ang-pangalan-kinagiliwan-sa-pagbubukas-ng-klase/story/ |
| Bayag National HS | Leon, Iloilo | https://www.teacherph.com/schools/iloilo/leon/bayag-national-high-school-311031/ |
- **Inuman:** cows and carabaos drank there. **Cabading:** surname of the first families. Both from the GMA News story; the pond, animals and family are drawings
- **About 1 km:** Inuman ES to Cabading ES, straight line, own measurement on the campus shapes: 0.98 km (1.00 km between the map pins)
- **Corrected:** the reel puts Tulo ES in Calamba. No such school was found there; barangay Tulo in Calamba became Milagrosa in 2011 (https://lawphil.net/executive/mo/mo2011/mo_27_2011.html). The one in Taal is used
- Origin of the other names was not found, so the video does not explain them
- Coloured blocks are the real buildings inside each campus shape, drawn taller. Trees and students are pictures, not a count
- Pages read as search summaries, most sites are blocked here
- Voice: one James take of 44.2 s; only silent gaps shortened, now 42.7 s (`getv.py`)

Build: `getall` = `city_get`-type Overture download per place into `city/<name>/` (building, segment, land_use, water; 0.016 degrees each way), `camp.py`, then `prep.py` with this `patches.py`.
`city.js` here takes a city name, so one video can hold many 3D cities; only the one on screen is drawn. `scene.js` needs two changes: map layers ordered by letter (A, B, P, M, L) and the long "hop" flight (rise, travel, dive).
