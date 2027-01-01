# Tiny Jelly Tales

Short, wordless jelly cartoons for viewers in the USA and Europe: a goal you see in the first second, fast gags, a twist
at the end. Drawn and scored in code (cairo + numpy), rendered and published by GitHub Actions. Every short is fiction
and says so in its description. Audience: everyone (not made for kids).

- **Stop publishing:** set `"upload": false` in `settings.json` (or Actions > publish > Disable workflow).
- **Times:** `slots_utc` in `settings.json` (ten a day, 11:10 to 01:10 UTC = US daytime and evening, European afternoon and evening).
  Each short goes up private and YouTube makes it public at its slot.
- **What goes out:** entries in `queue.json` with `"ready": true`, only after the short was watched in full against the quality gate.
- **Numbers:** `stats.json` (views, likes per short) and `channel.json` (the channel page as viewers see it), every 6 hours.
- **Channel connection (Secrets):** `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
- **Site and privacy policy:** `docs/` (GitHub Pages).

The first looks (pixel art with a narrator, and 3D clay) were dropped; their code stays in `engine/`, `shorts/` and
`archive/pixel_queue.json` and is not used.
