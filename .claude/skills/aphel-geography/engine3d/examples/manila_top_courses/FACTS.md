# Facts: the top board-exam course of eight Metro Manila schools
Video `ms75_manila_top_courses.mp4`, made Dec 31, 2026. A road trip on real streets, not a ranking of schools.

| Line | Fact | Source (page read) |
|---|---|---|
| UP Diliman, electronics | 54 of 54 passed, top school, October 2026 electronics engineers | The Varsitarian |
| Ateneo, psychology | 89 of 89, September 2026 psychometricians; one of ten schools at 100%, with the most examinees | Daily Tribune, Sept 24, 2026 |
| UST, pharmacy | 270 of 273 (98.90%), top school, October 2026 pharmacists | Daily Tribune, Oct 21, 2026 |
| UE and CEU, dentistry | UE Manila 87 of 87 and CEU Makati 51 of 51, Nov-Dec 2026 dentists | Daily Tribune, Dec 15, 2026 |
| Mapua, sanitary engineering | 24 of 25 (96%), top school, August 2026 | Daily Tribune, Aug 27, 2026 |
| PLM, chemical engineering | 100%, November 2026; six schools tie (UP Diliman, San Carlos, Ateneo de Davao, La Salle, Xavier) | The Varsitarian |
| UP Manila, medicine | 100%, October 2026 physicians; five tie (UST, UERM, Ateneo School of Medicine, West Visayas State) | The Varsitarian |
| La Salle, mechanical engineering | 49 of 56, first among schools with 50 or more examinees, August 2026 | GMA News |
| Neighbours | Mapua to PLM, about 450 m between campus centres | measured on Overture Maps |

- PRC pages were blocked, so the numbers come from the news, not from PRC itself.
- **Never say:** "best program" or "best school". Say "top in this board exam", with month and year, and say ties out loud.
- It is CEU **Makati** that tied, not Mendiola.
- 54 bulbs, 89 people, 270 capsules, 87 teeth, 25 and 56 engineers: every count in the picture is the real number.

## Build notes
- `scene.js` needs one more line before `if(ST.follow)`: `if(ST.fol){const f=ST.fol(t);if(f&&f[2]>0){c[0]=lerp(c[0],f[0],f[2]);c[1]=lerp(c[1],f[1],f[2])}}`
- `prepc.py <qc|mnl>` builds two big 3D cities (4 x 4 km and 3.7 x 7 km), so the camera flies from school to school without a cut. `route.py` finds the jeepney's way on real roads.
- `est.py` guesses word times from the script, so the whole picture can be made before James's audio exists.
- Opening (owner's order): real map, campus outlines in school colours, name chips with "?" and Juan pointing. No toy school buildings.
- Camera leaves for the next school only about 0.3-0.6 s before its name; earlier cuts off the previous count.
- Models worth using again: open jeepney with Juan hanging on, circuit board with bulbs, brain, therapy couch, pill bottle that pours, prescription, giant smile, podiums, toilet with pipes, flask, heart and monitor, gears, trophy.
