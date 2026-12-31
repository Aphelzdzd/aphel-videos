# Facts: which free university fits your course? (Part 2 of `free_universities`)
Video `ms74_free_university_courses.mp4`, made Dec 31, 2026. Topic asked for by viewers in the comments of Part 1; only free (public) schools.

| Line | Fact | Source |
|---|---|---|
| Fashion, TUP | Bachelor of Technology in Apparel and Fashion Technology; DISENYO is the students' yearly fashion show (17th in 2025) | tup.edu.ph news, read as a search excerpt only (site blocked) |
| Aviation, 93 of 103 | November 2026 aeronautical engineering board: National Aviation Academy (PhilSCA), Villamor, 90.29%, second in the country; WCC (private) first with 51 of 56 | Journal News, page read |
| Computer, three schools | THE Subject Rankings 2026, computer science: Mapua 801-1000, DLSU and UP 1001+ | Philstar, Jan 23, 2026, page read |
| Architecture, 50 of 50 | June 2026 board: PUP Sta. Mesa 50 of 50; UST 130 of 130 and San Carlos 51 of 51 are also 100% (both private) | The Varsitarian, page read |
| Law, UP and PUP | 2025 Bar: UP 94.63%, PUP 89.89% | Philstar, page read |
| Law school not included | RA 10931 covers bachelor's, certificate and similar undergraduate programs; bills for free law school were filed, no such law found | ABS-CBN and Wikipedia on RA 10931, HB 7433 |

- NAAP was PhilSCA until RA 12255 (Sept 2025).
- **Never say:** "best" for fashion, a pilot result for aviation, or that PUP alone was perfect. The screen says that UST and San Carlos were also 100%.
- The request bars follow the comments of Part 1. No numbers on the screen, no names or pictures of viewers.
- The receipt is a joke and shows no amounts. The gavel, laptop and gates are illustrations.

## Build notes
- `prepc.py <tup|naap|pup|upd>` builds the four 3D cities from the merged street data (`mg.py` joins three downloads: the first one had no houses south of 14.523, which let the blurry photo show through Pasay). `flat.py` draws M3 (2.6 m) and M5 (5 m) for the whole metro.
- Models worth using again: patchwork gown, sewing machine, runway with audience, airliner, control tower, person with an electric fan as propeller, laptop with a live screen, gavel, bars with signs, building that lights one window per passer, stacked house that falls, gates, receipt that unrolls.
- When the camera leaves or enters the metro scene, its big models must appear only after the camera is high.
