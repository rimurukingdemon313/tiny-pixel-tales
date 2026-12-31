"""The narrator: Kokoro, a free open voice (the one another shorts channel's old documentaries used).

narrate(lines) turns [(words, feeling), ...] into one track at 44.1 kHz and the start and end
of every line, so pictures and captions follow the real voice."""
import os, pathlib
import numpy as np

SR = 44100
GAP = 0.18  # breath between lines
DIR = pathlib.Path(os.environ.get("KOKORO_DIR", pathlib.Path.home() / "kokoro"))

# a feeling only changes the speed: Kokoro has no emotion control, so the words must carry it
SPEED = {"whisper": 1.0, "excited": 1.18, "screaming": 1.25, "shocked": 1.1, "sleepy": 0.95, "calm": 1.0,
         "offended": 1.08, "panicked": 1.25, "giggling": 1.15, "confused": 1.02, "horrified": 1.05}

_k = None


def _kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(str(DIR / "kokoro-v1.0.onnx"), str(DIR / "voices-v1.0.bin"))
    return _k


def say(words, feeling="calm", voice="am_puck"):
    s, sr = _kokoro().create(words, voice=voice, speed=SPEED.get(feeling.split()[0], 1.08), lang="en-us")
    n = int(len(s) * SR / sr)
    return np.interp(np.linspace(0, len(s) - 1, n), np.arange(len(s)), s).astype(np.float64)


def narrate(lines, voice="am_puck", start=0.25):
    clips, times, t = [], [], start
    for words, feeling in lines:
        c = say(words, feeling, voice)
        d = len(c) / SR
        clips.append((t, c))
        times.append((t, t + d))
        t += d + GAP
    track = np.zeros(int((t + 3) * SR))
    for at, c in clips:
        s = int(at * SR)
        track[s:s + len(c)] += c * 0.9
    return track, times
