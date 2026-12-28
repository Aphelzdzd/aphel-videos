---
name: geo-make
description: Make one finished 3D geography video for TikTok @4phel and Facebook JerJer Stories, start to end - topic, checked facts, Taglish script, James voice, 3D map animation, checks, captions. Usage - /geo-make <topic>, or /geo-make alone to get topic ideas. Never posts by itself.
argument-hint: "[topic] [walang boses]"
disable-model-invocation: true
---

# /geo-make

Request: $ARGUMENTS

First read `../aphel-geography/SKILL.md` (house rules) and `../aphel-geography/engine3d/README.md` (3D engine).

## What typing this command allows
- **With a topic:** the owner has said yes to making **one** video, including one James take (about 500-700
  ElevenLabs credits). Do not stop to ask; decide the details and finish.
- **Without a topic:** suggest 5 topics (step 1), then stop and wait for the pick.
- **"walang boses" / "sample":** no ElevenLabs. Estimate word times; music and effects only.
- **Never allowed by this command:** posting, scheduling, a second paid voice take, another voice, or changing the
  main branch. Each needs its own yes.

Talk to the owner in short, simple Taglish. Send a one-line update at each big step.

## Steps
1. **Topic.** Check it against `../aphel-geography/TIKTOK_RULES.md`; if it is on the red list, stop, say why and offer the safe angle.
   Follow `../aphel-geography/IDEAS.md`. One surprising map question about the Philippines. If Windsor is connected, read recent posts on both
   pages so nothing is repeated and winners guide the pick; if not, say it was not checked.
2. **Facts.** Two sources for every number; measure distances and sizes with map-shorts `geofacts.py` and
   `python ../aphel-geography/ph.py <place>`. Keep a `FACTS.md` with links in the project folder. A claim that cannot
   be confirmed is changed or cut. If the main claim is false, stop and say so with a better angle.
3. **Script.** Follow `../aphel-geography/STORY.md` and pass its checklist. 75-90 words, Taglish, 30-36 s, following the timing table in the house rules. Write numbers as words
   for the voice. Check every sentence against `FACTS.md`, and run
   `../aphel-geography/tiktok_check.py` on the script and caption, before paying for the voice.
4. **Project.** `bash ../aphel-geography/engine3d/new.sh <scratch folder>/<id> <flag codes>`
5. **Voice.** Check credits with `account_get_usage`; if they do not cover the script, stop and say so.
   `creative_generate_speech`: voice `M9umV91aYFeyuewSREwA`, model `eleven_v4`, tags and pauses as in "How James talks" in `STORY.md`,
   **`generations_count: 1`** (the default of 2 costs double). Poll `creative_get_flow_run_status`; never call
   generate again to retry. Save the file as `voice.mp3`.
6. **Word times.** `creative_transcribe_audio` on that same flow gives each word's start and end. Write
   `data/words.json` as `[{"t": start, "d": end - start, "w": "word"}]` (`mkwords.py` does it); correct spelling to match the script, never
   the times. Then set the pauses with `python voice_rhythm.py "word=0.55" ...` (longest right before each reveal). If the recording is over 41 s, tell the owner instead of speeding it up.
7. **Scene.** Set the map boxes and flag shapes in `patches.py`, run `prep.py`, then write `story.js` (Juan, camera,
   titles, scoreboard, props) and `cues.py` (sounds). Start from the closest folder in `engine3d/examples/`; nothing from
   that story may remain. Leave `scene.js` alone.
8. **Look.** `bash sheet.sh <times> <times>` for 0, 2 and 5 s and every scene. Fix, and look again, until: no text
   covers text, a place or Juan's face; Juan is on screen when he acts and never behind the scoreboard; flags are
   right; each picture matches its word; captions stay clear of labels.
9. **Render.** Test with `DRAFT_SECONDS=2 bash render.sh`, then run `bash render.sh` in the background. One render at a
   time. A 31 s video has taken about 5 minutes.
10. **Check the MP4.** 1080x1920, 30 fps, under 45 s, no black or frozen parts, sound peak below 0 dB; look at one
    frame per second. Say plainly that you cannot listen to it.
11. **Deliver.** Send the MP4 with: a TikTok caption and a Facebook caption (place names, one question for comments,
    3-5 hashtags, the map credits, and elevenlabs.io), the fact sources, anything not verified, and the credits used.
    Then ask one question: whether to post it, where and when.

## Posting (only after a yes to that exact video)
Follow "Posting" in the house rules. A public video link is needed, so say that the MP4 will be placed in this public
repository. TikTok posts at once with the AI label on; remind the owner to switch on Facebook's AI label by hand.
