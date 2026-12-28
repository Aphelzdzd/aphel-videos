---
name: aphel-geography
description: House rules for every @4phel (TikTok) and JerJer Stories (Facebook) video - geography first, on a real satellite map, with a small stickman guide, Taglish script and the James voice. Use for ANY new video, script, topic list, caption or post for these channels, together with the map-shorts skill.
---

# Aphel Geography

**Geography is the video. The stickman is only the guide.** Every video teaches one map fact the viewer can
retell. Build on the `map-shorts` skill (research, facts, map, render); these rules win where they differ.

## Always
1. **Ask before making a video, and again before posting it.** Offer topics first; post only what was approved.
   When the owner types `/geo-make <topic>`, that is the yes to make that one video. Posting still needs its own yes.
2. **Voice: James only** - ElevenLabs "James - Filipino, Warm, and Gravely", `M9umV91aYFeyuewSREwA`.
   No other voice, and never the free Edge fallback in map-shorts `voice.py`. If James is unavailable or
   credits are short, stop and say so.
3. Taglish script, English hook title, 1080x1920, **30-36 s** (never over 45 s).
4. Every number has a source or is measured with `geofacts.py`; say "mga" for rounded numbers. If two
   sources disagree, use the safer wording. Check every "pinaka-" claim twice.
5. Keep the map credit line in every caption, and turn on the AI label (TikTok: `is_ai_generated`;
   Facebook: the owner does it by hand - remind them).

6. **Every new video must pass `TIKTOK_RULES.md`** (owner's order, Dec 29, 2026, after TikTok removed the student bar video):
   check the idea, the script (`tiktok_check.py`), the pictures, and once more before posting. Show the owner the result
   with the script. No bars, drinking or drunk jokes, and never alcohol together with students.

## Look: cinematic 3D first
Use `engine3d/` (read its README) for every video. The flat map-shorts map is only the fallback; the owner found it
too plain. Checklist, learned from top-rated open-source video skills (credits below):
- **The real satellite map is the stage** (owner's order, Dec 27, 2026, after a cartoon-set edit was called ugly). 3D objects stand on
  the map itself. Leave it only for what a map cannot show (under water, under the ground), with one clean cutaway, then come back.
  No extra cartoon sets, confetti or toy props. One visible change at a time, calm camera, few speech bubbles.
- No credit text on the picture; the small APHEL tag stays. Credits go in the caption.
- Open on the globe and dive in. Big zoom-ins travel first, then dive; big zoom-outs rise first, then travel.
- One visible change at a time. After a reveal, hold about 1 s so it can be read.
- At most **3 whole-screen shakes** per video, saved for the biggest reveals. Other hits move only their own object.
- Speed comes from easing, never constant-speed motion.
- Every number counts up, and a scoreboard keeps the old numbers visible so the shock is the comparison.
- The picture lands on the exact word that names it. Sound lands on the same frame as the action.
- A short dip in the music plus a riser before a big reveal. Do not put a boom on every beat.
- Real 3D objects before flat emoji. Icons in `assets/icons` are for small support roles only.
- Hook shapes: scale shock (small thing vs giant thing), myth then truth, or zoom into one tiny surprising place.

Studied, ideas only, no code copied: Vincentwei1021/video-shotcraft, doorlessai/stickman-video-director,
doorlessai/explainer-video, SpaceZephyr/map-motion, NovaAutonomous/map-story-skill, 21prnv/mapcast,
nispa/stickman-video.

## Topic: one big map question
**Default (owner's order):** educational geography like the page's best Facebook posts: a "why" about something every
Filipino has lived, answered by the map. See section 0 of `IDEAS.md`.
**Asked for ideas, or choosing a topic? Drop the red topics in `TIKTOK_RULES.md`, then follow `IDEAS.md`**: used-topic ledger, 11 lenses, filter, three-layer hook.

Pick a question a Filipino can answer *wrong* in one second, whose answer is **visible on the map**.
- Strong shapes: can X fit in the Philippines / how big are we really / what is on the other side /
  what is closer than you think / what if we moved it.
- Scale it to the whole country or the whole world. Trivia about one place travels less, unless everyone in
  the country knows that place (Cubao, Tagaytay, EDSA).
- Avoid as the main idea: gossip skits, politics, lists with no map. Humour is one line, not the topic.
- Never repeat a topic already on the page.

## What wins on @4phel (studied Dec 27, 2026, from the page's own TikTok numbers)
**The proven shape: "the Philippines against the world", as one simple question you can picture.**

| Works | Does not travel |
|---|---|
| Size or "what if" questions: can the whole world fit here, dig straight down from Manila, we are bigger than you think | Comedy skits, gossip, tambay and Marites stories |
| One giant visual idea that is clear with the sound off | Politics and "buwaya" jokes |
| Short English question as title, Taglish voice | Trivia about one local place |
| Playful scale: holding hands to the Moon, all roads lead to Cubao | Long generic captions with #fyp-type tags |

- Almost all views come from the For You page, not from followers. The hook decides, not the hashtags.
- The best ones hold most viewers past 5 s and run 32-47 s. The weak ones lose them before the answer starts.
- So: question on screen from frame 0, a real answer by 5 s, then a bigger number every 3-4 s, a funny last line.
- Good next topics have the same shape: PH vs USA, 8 countries, Japan, Everest, Mexico. These five are already made.
- This is what the numbers show together, not proof of cause. Check again when newer posts are 48 h old.
- This repository is public: write lessons here, never view counts or other account numbers.

## Caption and hashtags
1. `English question with the KEY WORDS in capitals?!` + 2-3 emoji + ` | elevenlabs.io`
2. One Taglish line with the surprise, and one easy question to answer in the comments (a place, a guess, a choice).
3. Sources, and one honest note when something is an illustration or depends on the method.
4. Map credit, `Voice: ElevenLabs`.
5. **3-5 specific hashtags**: #Philippines #Pilipinas + the topic (#Baler, #Japan, #MountEverest) + #geography.
   No #fyp, #viral or unrelated trends.

## Script (75-90 words)
**Write and check every script with `STORY.md`** before paying for the voice; after posting, learn with its last section.
**Justify every script (owner's order, Dec 29, 2026: "ijustify mo yung script palagi").** Always show it as a table: the line, why it is there, its source.
A joke or an invented scene is marked as one. If a claim has no source, say so and offer a true wording before the voice is paid for.

| Time | Job |
|---|---|
| 0-2 s | The question or impossible claim, said AND stamped on screen. Bright map from frame 0. No greeting. |
| 2-5 s | First proof already on the map. **Goal: at least 55 % still watching at 5 s.** |
| 5-25 s | Guess -> reveal -> bigger reveal. One new number or place every 3-4 s, each shown as it is said. |
| 25-33 s | The biggest twist, then one funny everyday comparison (Luneta to Alabang, EDSA, uwi galing trabaho). |
| Last line | One short punchline, then **one question the viewer can answer in a word or two, said AND shown on screen** (owner's order, Dec 27, 2026): their barangay, KM number, plate letter, a choice of two. The video must have just taught them how to answer it. No "follow for more". Repeat the question in the caption. |

Keep the final answer for the end, but give a real answer early too, so nobody feels tricked.

## Map grammar
- One place per shot. Order: fly in -> outline/flag -> distance or size -> number.
- Show distance with `dashline`, size with `drag` at true scale, position with `tag`.
- Label at most two places at a time. Place names in the voice = names on the map.
- `view` may be used only once (first event); every later cut is a `fly` or `zoom`.
- Something changes every 1-2 s. Then hold long enough to read it (0.3 s per word + 0.5 s).

## Illustration kit (built in, free to use, see `assets/CREDITS.md`)
- **Provinces**: `"shapes": {"albay": {"province": "Albay", ...}}` - all Philippine provinces, real outlines.
- **Pictures**: `"stickers": [{"at": "Mayon", "icon": "volcano", "pos": [13.257, 123.685], "size": 200}]`.
  Add `"to": [lat, lon]` to make a plane, ship or bus travel. Names = files in `assets/icons/`.
- **Place finder**: `python ph.py mayon` gives position, height and province for volcanoes, mountains and
  provinces. It is a starting point; confirm any number used in the script with a second source.
  Known gap: its "active" volcano list has 27 entries, so take the count from PHIVOLCS itself, never from here.
- One picture per idea, on the exact place it explains. Never decoration. At most two on screen.
- Show a province outline -> add its credit line (in `assets/CREDITS.md`) to the caption.

## Stickman grammar (`geo_stick.py`)
- One guide, "Juan": orange, salakot, scale about 0.7. A second one only if the story needs it.
- He stands **beside** the point (`off`), never on a label, number or caption.
- He does a job: stands at the place, jumps the real distance, reacts to the number.
- Snap, then hold. Prepare -> act -> react. One clear emotion per beat. Speech bubble: 3 words at most.
- `hit: true` only on real arrivals; it adds the impact star, shake and sound on the same frame.
- Off screen when he has nothing to do.

Run it exactly like the map renderer:
```
MAP_ENGINE=<map-shorts>/engine python .claude/skills/aphel-geography/geo_stick.py specs/<id>.json --preview 0,1,3
MAP_ENGINE=<map-shorts>/engine python .claude/skills/aphel-geography/geo_stick.py specs/<id>.json
```
The `stickmen` key is documented at the top of that file. James's audio goes to `work/<id>/voice.mp3`, with
its real word times in `work/<id>/words.json` (`[{"t","d","w"}]`), taken from a transcription of that audio.

## Before showing it
- Look at frames 0, 2 and 5 s, then every event. Reject: covered labels, badge over a label, text off-screen,
  a point that is not where the voice says it is, 2 s with nothing moving.
- `check.py` passes; say plainly that the audio was not listened to.

## Posting and learning
- **Thumbnail (owner's order, Dec 28, 2026):** same as on TikTok: the opening seconds of the video itself. Never make a separate new cover.
  So the first frame must already work as a thumbnail: hook title plus the subject and Juan, not an empty map.
  The Facebook posting tool has no thumbnail setting; Facebook picks a frame itself (usually the first, sometimes one at 30-70 % of
  the video). After posting, look at the picture it chose (`full_picture`) and tell the owner if it is not the opening. Never delete or repost without a clear yes.
- Followers are most active in the evening, Philippine time (about 7-9 PM): test it against other hours. Space posts out; do not dump several at once.
- TikTok and Facebook behave differently: judge each on its own numbers and do not assume a TikTok winner
  works on Facebook.
- **Different content for each platform (owner's order, Dec 29, 2026).** Do not offer one video for both unless the owner asks. First split,
  from the pages' own numbers, to be checked again as posts get older:
  - TikTok: places young Filipinos go and recognise (malls, schools, student hangouts, dates, beaches), and trips they have taken.
  - Facebook: giant what-ifs, everyday roads and trips, and strange or hidden places (an island that never existed, a giant volcano).
  - Weak on both: skits and politics.
  - Facebook reels posted from late morning to noon, or as the 2nd or 3rd in a batch, often got almost no reach, so their topics are untested,
    not bad. Evening posts were all shown. Suggest one Facebook reel at a time, in the evening, with hours between.
- After 48 h read each post: % at 2 s and 5 s, finish rate, average watch time, shares. Below 55 % at 5 s ->
  fix the hook. Good at 5 s but low finish -> shorten the middle. Repeat what beats the page's median.
