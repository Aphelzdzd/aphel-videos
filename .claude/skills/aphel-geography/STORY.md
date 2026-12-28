# Story and hook: write, check, learn

## Hook: four ways it dies
| Check | Fails when | Fix |
|---|---|---|
| Late | the topic is not clear within 2 s | delete every word before the topic; no greeting, no "alam mo ba na..." |
| Confusing | it needs a second reading | fewer and simpler words, one idea |
| Not for me | the viewer is not in it | say "tayo", "mo", or a place they live in |
| No pull | nothing clashes | put what people believe against what is true |

Voice hook: 12 words at most. Banned: "hindi ka maniniwala", "walang nagsasabi nito", "ayaw nilang malaman mo",
"wait for it", asking for a comment as the opener, any shock the video does not prove.

## Script: order of work
1. **Angle** first, then the **last line**, then the first line. The last line should be good enough to repeat to a friend
   and should lead back into the first line when the video replays.
2. Fill the middle with **PERO** (a problem) and **KAYA** (what it caused). If two beats only fit with "tapos", cut or
   reorder one. A list of places needs a turn after three names.
3. A new question must open before the last one is answered, at least once before 10 s and once near 20 s.
4. **Rhythm:** one sentence per line; short, then medium, then one long. A straight right edge means it drones.
5. **Plain words:** a 13-year-old follows it on one hearing. One number per sentence, each with something to compare it to.
6. **Concrete, not grand:** "putol ang tulay", not "malaking epekto". Skip empty "hindi lang X, kundi Y" lines.
7. True only. No invented people, scenes or numbers; mark a joke as a joke.

## How James talks: cheerful (owner's order, later on Dec 28, 2026)
**Default: the cheerful James of the MOA, Irosin and Barracuda videos.** The owner tried the slow "rhythmic" voice on the student bar video and did not like it.
In the voice text (`eleven_v4`): start with `[excited]`, end most sentences with `!`, one or two light turns such as `[curious]`, `[laughs]`, `[mischievously]`.
No `[slowly]`, `[pause]`, `[calm]`, `[sad]`; at most one `...` in the whole script. Use the take at its natural speed. The rules below about clear points and true facts stay; the slow delivery does not.

### Slow rhythmic style (only if the owner asks for it; model: @kienobimedia)
Rushing is bad, dragging is only a little better, rhythmic is good, **tone + rhythm is the best**. Every script is written and cut this way:
1. **Fast setup, slow point.** Plain setup words run on without commas. The one word to remember stands alone, slower.
2. **A short silence right before the main point**, about 0.5-0.6 s, two to four times a video. That gap makes people lean in. Never the same gap everywhere.
3. **Three kinds of pause:** inside a sentence 0.1-0.25 s, after a sentence 0.3-0.35 s, before a reveal or the last question 0.45-0.6 s.
4. **The voice goes up and comes down:** up on the question and the surprise, down and calm on the fact that follows. Change the feeling 3-5 times, not on every sentence.
5. Read the script out loud in your head and mark each breath with `|`. No natural breath in 12 words means the sentence is too long.
In the voice text (`eleven_v4`): `[pause]` or `...` before the reveal, `[slowly]` on the key words, then a new tag such as `[warmly]` or `[excited]` to leave it;
CAPITALS on one word in a sentence at most. Example: `[curious] Akala ng marami... [pause] [excited] nasa PARIS sila! [warmly] Ngayon, uso na...`
Afterwards run `engine3d/voice_rhythm.py`: it lengthens the pauses that came out too short, without touching the speech. **Never trim pauses to one equal length**:
that left the first Binondo cut with nearly the same 0.1-0.35 s gap everywhere, which is the "rushing" pattern. If the video gets too long, cut words, not breaths. Speech stays under 43.7 s, 30-35 s is better.

## Checklist before the voice is paid for
- [ ] `TIKTOK_RULES.md`: nothing red in the topic, words or planned pictures (`tiktok_check.py`)
- [ ] Cheerful tags and `!`; no `[slowly]`, `[pause]`, `[calm]` or `[sad]`
- [ ] Four hook checks pass, and the first frame shows the tension
- [ ] Every join is PERO or KAYA; no "tapos... tapos..."
- [ ] A turn before 10 s and another near 20 s
- [ ] Last line works alone and leads back to the first
- [ ] Send line written: "Ipapasa ito sa kaibigan na ___ dahil ___." Blank means the topic is too weak
- [ ] 75-90 words, every fact in `FACTS.md`
- [ ] Justification table ready: each line, why it is there, its source (show it to the owner every time)

## Learn from posts (48 h or older)
1. Compare each post with **the page's own median**, never with other people's numbers. An outlier has 5x the median or more.
2. Read in this order: was it shown at all -> did they stay (average seconds, % viewed) -> finished -> shared -> followed.
3. **Target: the average viewer stays for more than half of the video, about 20 s of 35.** On this page that has gone
   together with the posts that travelled. A small sample and a link, not proof.
4. Take an outlier apart: hook on screen, hook in voice, first frame, seconds until the topic is clear, each turn, the
   ending, and why someone would send it. Reuse the **structure**, never the topic.
5. Change **one thing** at a time (hook type, length or hour) and write down what changed. Do not post near-copies.
6. Say "too early" for posts under 48 h, and never call a small difference a win.
Keep all view counts and rates out of this public repository.

Studied, ideas only, no text or code copied (MIT): artemnovitckii/content-skills, SaifMHAlrefay/viral-teardown-testing.
