# Tiny Jelly Tales: how this repository works

A YouTube channel of short jelly cartoons for viewers in the USA and Europe. Everything public is in simple English.
Keep everything public free of anything that points to who runs the channel: no names, emails, places, languages or
links to other channels, in files, commits, titles, descriptions, tags or translations.

| Piece | What it does |
|---|---|
| `jelly/kit.py` | canvas (1080x1920, 30 fps), text layer, sound synth, render to mp4 |
| `jelly/kit2.py` | the see-through gumdrop jelly (`jelly2`), faces, camera with parallax, droplets, light |
| `jelly/s_*.py` | one short each: `scene(t)`, `sound(path)`, `END`, `META` |
| `queue.json` | shorts in order; `shape` and `place` feed the learning; `ready: true` only after the full check below |
| `settings.json` | upload on/off, privacy, daily slots, shorts per run |
| `studio/make.py`, `studio/upload.py` | render one short; upload it private with a publish time (state in `published.json`) |
| `studio/stats.py`, `studio/adapt.py` | read-only numbers every 6 hours; which shapes, places and hours do best |
| `.github/workflows/publish.yml`, `stats.yml` | publish the ready queue; collect numbers |

## Quality gate (every short, before it enters the queue)
1. Watch it start to end, then look at a contact sheet of at least 30 frames. Compare with our best shorts so far.
2. The goal or question is on screen in the first second. Something changes at least every second.
3. A new world, villain, shape and opening: never repeat the previous five shorts in any of the four.
   Shapes so far: chase, guess, tries, walk, rounds, nested, mirror, suspense, stealth.
4. Text never covers a face or a character. Move the camera or put the text at the bottom.
5. Every gag has a sound. The music changes at the twist.
6. The title's promise really arrives in the video. No fake numbers ("only 1% can...").
7. The ending is a real surprise and, where it can, runs back into the first frame.
8. Nothing for small children only, nothing scary for its own sake, no real people, no copied characters, music or scripts.
9. Render time stays under two minutes per short.
10. No held ending: after the twist, at most about 1.5 seconds on a still shot with a label. Keep something moving or cut.

## Publishing
The owner gave a standing yes for everything to the end of 2027: no list to approve, no question to ask. What decides is
the quality gate: `ready: true` only for a short that was rendered and looked at from start to end. Then a push to `main`
uploads them, a few at a time (YouTube took 10 in one day from this new channel, then refused; the daily run goes on). After each upload, check `published.json` for the id and `public_at`.
