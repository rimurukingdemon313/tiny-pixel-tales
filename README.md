# Tiny Pixel Tales

Short pixel-art "what if" stories with a twist, drawn in code, narrated by a free AI voice and published by GitHub Actions. Every story is fiction and says so in its description.

- **Stop it:** Actions > publish > "..." > Disable workflow.
- **Switch uploads on:** Settings > Secrets and variables > Actions > Variables > `UPLOAD` = `on`.
- **Go public:** the same place, `PRIVACY` = `public`. Without it, uploads are private.
- **Channel connection (Secrets):** `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
- **Site and privacy policy:** `docs/` (GitHub Pages).

Music and sound are made in code (`engine/chip.py`). The narrator is Kokoro (open model, kokoro-onnx).
