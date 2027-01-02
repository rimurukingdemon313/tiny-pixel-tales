# Handoff: how this channel runs

Tiny Jelly Tales: wordless jelly cartoon shorts (about 11 seconds) for viewers in the USA and Europe. Audience is
everyone, set as not made for kids. Everything here is drawn and scored in code and published by GitHub Actions.
The repo is public: never put a name, email, place, language, link to another channel or any secret in it.

## State on Jan 1, 2027 (07:10 UTC)
- **Public or scheduled (10):** Jan 1: toast-chase, where-is-pinky, five-ways-in, dont-look-down, which-door.
  Jan 2: whats-in-the-box, copy-me, shark-tank, shh-dont-wake-him, sugar-tower. Ids and publish times in `published.json`.
- **Approved, waiting to upload (10), `ready: true`:** Jan 3: will-anyone-pick-him, gummy-heist, raindrop-race,
  one-friend, piano-hop. Jan 4: freezer-escape, red-or-blue, waited-all-day, robot-vacuum, dollhouse.
  YouTube refused the 11th upload of the day with `uploadLimitExceeded` (see `refused.json`): a new channel may only
  upload a limited number of videos per 24 hours. The daily run (11:20 UTC) retries; the publisher now stops at the
  first refusal instead of looping. Verifying the channel with a phone number in YouTube Studio usually raises the
  limit; that step is the owner's.
- **Checked again and repaired, `ready: true` from Jan 5 on:** five-balloons, puddle-friend, which-is-soap, ten-dominoes.
- **Channel page:** name, picture, banner and description are set. Country is empty on purpose and must stay empty.
  Keywords are empty.

## Making a short
1. Copy a similar `jelly/s_*.py`. Each file has `END` (seconds), `META` (title, description, tags), `scene(t)` that
   returns a Canvas, and `sound(path)`. `jelly/kit.py` is the canvas, text layer (screen space only), synth and
   renderer; `jelly/kit2.py` has `jelly2` (the glossy jelly with faces), `Cam` (camera with parallax), `droplets`,
   `vignette`, `sunbeams`. `jelly/kit3.py` adds keyframes (`key`), headlines, hearts, confetti, music beds and `run()`:
   start new shorts from `s_shapes.py` or `s_bike.py`. After a conditional `clip()` call `new_path()`, or the next fill
   paints the whole clip box.
2. Test stills: `python jelly/s_name.py out/test 0.5 3.0 6.0 9.0` writes PNGs; look at them, fix, then render:
   `python jelly/s_name.py out/name` (about 30 to 40 seconds on 4 cores).
3. Watch it start to end and make a contact sheet (`ffmpeg -i video.mp4 -vf "fps=2,scale=180:-1,tile=8x3"`).
4. Pitfalls: `cv.text` draws in screen space (headline and counter only); text inside the world needs cairo
   `show_text`. Any ellipse, scale or shape with size 0 crashes cairo: guard values that ease in from 0. Keep a
   headline under about 20 characters at size 84.
5. Add it to `queue.json` (`ready: true` once it was watched in full), a `shape` and `place` (used by `studio/adapt.py`), tags, hashtags and
   `localizations` (de, fr, es, it, pt titles and descriptions, each ending with the fiction/AI line).

## Quality gate
The full list is in `CLAUDE.md`. In short: goal on screen in the first second, something changes every second,
new world, villain, shape and opening each time, text never over a face, a sound for every gag, the title's promise
really arrives, a real surprise at the end, no held ending longer than about 1.5 seconds.

## Publishing
- `settings.json`: `upload` on/off, `privacy` public, `slots_utc` ten a day, one hour apart (the owner's wish), 13:10 to
  22:10 (US morning to afternoon, European afternoon and evening). `studio/reslot.py` runs before each upload run and moves
  videos that still wait onto these slots, `per_run` how many per run.
- `.github/workflows/publish.yml` runs at 07:20, 11:20 and 19:20 UTC and on any push that changes `settings.json` or
  `queue.json`. For each `ready` short not in `published.json`: render, upload private with `publishAt` at the next
  free slot, commit `published.json`. It skips a title already on the channel and stops at the first refusal.
- `.github/workflows/stats.yml` (read only) writes `stats.json` and `channel.json` every 6 hours; `studio/adapt.py`
  prints which shapes, places and hours do best.
- Secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` (Google Cloud OAuth client named Pixel).

## Stock and lessons
- `STOCK.md` lists every short and the batch 3 ideas still to build: magic hat, elevator, ant tug of war, learning
  to ride a bike (heart), cup shots, turning room.
- `LEARNINGS.md`: shorts with feelings (a small hero who is left out or waiting) did about 5 times better than jokes
  on a similar channel we studied. Aim for 2 or 3 of those in every 10.
- Monetization needs original, varied shorts: never near-duplicates, always a different place, villain and twist.
