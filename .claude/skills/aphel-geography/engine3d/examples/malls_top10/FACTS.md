# Facts: top 10 largest malls in the Philippines (made Dec 30, 2026, `ms58_top10_malls.mp4`)
Owner's order: remake a list video in our own style, fact-checked. Own words, own pictures, nothing of the other video is used.

Gross floor area (GFA), square metres. May include parking and offices.
| # | Mall | GFA | Source |
|---|---|---|---|
| 1 | SM Mall of Asia, Pasay | 675,000 | SM Prime 2025 annual report (17-A), read on financialfilings.com |
| 2 | SM Megamall, Mandaluyong | 611,000 | same |
| 3 | SM North EDSA, Quezon City | 532,000 | same |
| 4 tie | Festival Alabang, Muntinlupa | about 400,000 | Filinvest Land 2017 report, via Wikipedia |
| 4 tie | Ayala Malls Manila Bay, Parañaque | about 400,000 | Manila Standard, Oct 2019, via Wikipedia |
| 6 | SM Seaside, Cebu City | 394,000 | SM Prime 2025 |
| 7 | Gateway Mall 1 + 2, Cubao | about 300,000 | Wikipedia (290,000 to 300,000) |
| 8 | Ayala Center Cebu | about 290,000 | Wikipedia, no source given there; under redevelopment |
| 9 | SM Fairview, Quezon City | 276,000 | SM Prime 2025 |
| 10 | SM City Cebu | 267,000 | SM Prime 2025 |

- **What the older list had wrong:** it used old SM numbers. Megamall is now second, North EDSA third, Seaside sixth.
- **Vatican City:** 0.44 km², 440,000 sqm (vaticanstate.va). Wikipedia says 0.49; the top three are larger than both. MOA is 1.5 times 0.44.
- Seven in Metro Manila, three in Cebu. "Hari ng Visayas" = largest by GFA in Visayas among the malls found.
- 1.7 km between SM City Cebu and Ayala Center Cebu: measured in a straight line on the map.
- Gold and coloured squares are true size on the map: side = square root of the area. The mall model, wheel, globe and parking lot are illustrations.
- State facts only, no "go there": it must not read as an advertisement.

## Build notes
Eight real 3D cities (Overture Maps, Dec 2026). **Check the marked building with the shop names inside it:** "Main Building" near Fairview was Robinsons Novaliches, not SM.
In `city.js` a marked building is not hidden by the clearing circles. Never run a second renderer next to four render workers (16 GB): the GPU process
is killed and restarts with black textures, so frames after it must be drawn again.
