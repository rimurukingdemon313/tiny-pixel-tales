# Tiny Pixel Tales: how this repository works

A YouTube channel of short pixel-art "what if" stories with a twist, for viewers in the USA and Europe.
Everything public is in simple English. 


| Piece | What it does |
|---|---|
| `engine/px.py` | 270x480 pixel canvas scaled 4x to 1080x1920, 5x7 pixel font, hook strip, captions |
| `engine/sprites.py` | characters and props drawn as text |
| `engine/voice.py` | Kokoro narrator; times every line so pictures follow the voice |
| `engine/chip.py` | 8-bit music and sound effects made in code |
| `engine/story.py` | glue: a story module in `shorts/` defines HOOK, LINES, draw(), sfx() |
| `queue.json` | stories in publishing order; `ready: true` means checked and allowed to go out |
| `studio/make.py`, `studio/upload.py` | render one story; upload it (state in `published.json`) |
| `.github/workflows/publish.yml` | three runs a day, 17:10, 19:10, 21:10 UTC (evening in Europe, afternoon in the USA) |

## Rules for every short (from another shorts channel's numbers)
- 15 to 30 seconds, 35 to 60 words. The promise is on the yellow strip from the first frame (at most 20 letters).
- The hero talks to you in the first person, short spoken sentences, a feeling on every line.
- One idea anyone gets without knowledge. The ending turns the story round and runs back into the first frame. No end card.
- Something on screen counts (a clock, a floor number, a level). Hide one golden detail for a second viewing.
- Every story is new: never the same situation or ending twice (YouTube removes monetization for repetitive, templated content).
- Fiction only, and the description says so. No real people, no real tragedies, nothing made to upset for views, nothing for small children.
- Never buy views, never misleading titles, never copy another channel's story, words or characters.

## Publishing
Nothing uploads until the owner has seen the first batch and `UPLOAD` is `on`. Uploads stay private until `PRIVACY` = `public`.
