# Facts: the five largest SM malls and the ground before them (made Dec 30, 2026, `ms59_sm_dating_lupa.mp4`)
Owner's order: remake a "top 5 malls" video in our own style. Same ranking as `malls_top10`, so the angle is new: what was there before.
Say "pinakamalaking SM", never "pinakamalaking mall": Festival Alabang and Ayala Malls Manila Bay (about 400,000 each) are larger than SM Seaside.

- **Sizes and order:** 675,000 / 611,000 / 532,000 / 394,000 / 276,000 sqm, SM Prime 2025 annual report (17-A).
- **SM Fairview:** opened Oct 25, 1997 with one building; annexes 2004, 2009, 2019; now a four-building complex (Wikipedia; Philstar, July 12, 2009 for the 1997 opening).
- **SM Seaside:** stands on the South Road Properties, 300 ha reclaimed from the Mactan Channel (Wikipedia, South Road Properties). Mall opened Nov 27, 2015.
- **SM North EDSA:** 16-hectare marshland (Philstar, Sept 18 and Dec 18, 2015); "They said that SM City would not succeed, but the mall was an instant success"; opened Nov 8, 1985.
- **SM Megamall:** Henry Sy lost the bid for the Ortigas Avenue corner EDSA lot and then got this site; opened June 28, 1991 (Philstar, Sept 18, 2015; smprime.com). Do not name the winner.
- **Mall of Asia:** on land reclaimed from Manila Bay (Wikipedia, SM Mall of Asia and Bay City). See also `moa_reclaimed` (ms34), which tells that story alone.
- Illustrations: the edge of the old water and mud, trucks, boats, fish, the bidding paddles, the two doubters. Not exact shorelines.
- State facts only: no praise, no "go there", no opinion on reclamation.

## Build notes
Uses the cities of `malls_top10`; Fairview is prepared again with one id per building (`ids.py`). `pool()` in the story covers the ground with sea, soil or mud; a mall without
a colour is hidden by the clearing circle, so it can disappear under the water and come back.
