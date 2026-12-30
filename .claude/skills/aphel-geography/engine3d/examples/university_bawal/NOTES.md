# Things you must not do at your university (77 s, James)
Times in `t0` (story.js) come from the word times in data/words.json; `node t0dump.js > t0.json` gives the same times to cues.py.
- Every fun fact opens with the same yellow "ALAM N'YO BA?" plate (`FF`) and the same bell.
- New parts to reuse: `mkArch` + two copies sliding apart (half copy, half original), an object flying between two real places with a dashed line, `coins` (instanced coins thrown into a pile), a stream drawn in the lawn shader (`cr`), a giant spirit in front of a mountain (`DW`).
- ElevenLabs speech-to-text on the same flow was quoted at 0 credits (read the account before and after) and returns exact word times: use it instead of align.py.
- Stops: UST Arch of the Centuries, UST Quadricentennial fountain, UP Diliman Oblation, UP Diliman Sunken Garden, UP Los Banos Mariang Banga (points from Overture Maps).
- City data: `city_get.py` for each campus, then `build.py city` / `build.py map`.
- New parts to reuse: `cut` shader (a hole seen through the ground, for sinking land), `rel()` (place a person right/near of a landmark as the camera sees it), the GRADUATION meter, the attendance sheet.
- Flattened buildings (`cx`, `cy` in city.js) kept 10 % of their height here (`p.y*=.10`): 0 made the roofs flicker.
- Landmark models are simple and enlarged; say "ilustrasyon" in the caption.
- The Rector's "urban legend" is about the UST arch only.
