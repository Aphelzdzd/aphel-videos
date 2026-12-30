# School names part 2 (ms66): what is checked and what is not
All ten campuses have a mapped shape with a name in Overture Maps 2026-12-16.0 (`python camp.py`):
Bolbolo ES (Pilar, Abra; DepEd ID 135149, TeacherPH), Gaya-Gaya ES (San Jose del Monte, Bulacan), Moonwalk National HS (Paranaque), Buhay ES (Siniloan, Laguna),
Pahinga Norte ES (Candelaria, Quezon), College ES (Salcedo, Eastern Samar), Tinago ES (Dauis, Bohol), Talon-Talon ES (Zamboanga City), Bayag ES (Leon, Iloilo),
Sigma Central ES (Sigma, Capiz; ID 115766, TeacherPH).
- "Bolbol ES" (as a viewer wrote it) was not found. The real name is Bolbolo.
- "Sigma ES" is mapped and listed as Sigma CENTRAL ES, so voice and picture say Central.
- Bayag ES stands beside Bayag National High School of part 1.
- Ilocano "bayag" = length of time: Wiktionary (Ilocano, "long") and the Bolinao dictionary (gives Ilocano bayag for a duration). Said with "daw". It does not explain the Iloilo name.
- Talon-Talon: local story of people jumping across swamps; said with "daw", picture marked as an illustration.
- Moonwalk: the Paranaque subdivision was named after the Apollo 11 landing of 1969.
- Distances on screen: straight line between campuses, rounded. The route line follows highway towns and sea lanes by hand; it is an illustration, not a travel guide.

## Second version (slower, 95 s): facts added and measured on the map (centre to centre)
- Bolbolo National High School is about 570 m from Bolbolo ES (both in Wikipedia's list for Pilar and on the map).
- Moonwalk: Neil Armstrong Avenue passes about 90 m from the school; Aldrin Street (710 m) and Apollo Street (465 m) are in the same village. Subdivision named after Apollo 11 (Wikipedia, citing a city post).
- Buhay Street ends beside the campus of Buhay ES.
- Pahinga Norte ES and Pahinga Sur ES: about 1.6 km apart, both in Candelaria (Wikipedia school list and map).
- Eastern Samar State University, Salcedo campus: about 660 m from College ES. This is NOT given as the reason for the name.
- Sigma: "named after the legendary Datu Sikma" (Wikipedia, marked citation needed; blogs tell other versions). Said with "daw".
- Voice times: the generator gave no word times for this voice, so `align.py` matched every phrase to the pauses in the audio; words inside a phrase are estimated by length.
- maps.json must hold more frames than the film: [[0,2000]] stops a render at 66 s (happened here); use [[0,4000]].
