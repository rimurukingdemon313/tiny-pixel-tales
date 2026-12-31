"""Glue for one short. A story module in shorts/ defines:

    HOOK   the yellow promise strip (at most 20 letters)
    LINES  [(words, feeling), ...] what the narrator says, in order
    TAIL   seconds of picture after the last word (the loop back), about 1.2
    VOICE  optional Kokoro voice, default am_puck
    BPM, SEED  optional music settings
    draw(c, i, f, t)  draw line i (-1 before the first word, len(LINES) for the tail),
                      f = 0..1 through that line, t = seconds
    sfx(track, times)  optional: place sound effects; times[i] = (start, end) of line i
"""
import numpy as np
from engine.px import Canvas, caption, hook
from engine import chip, voice


class Story:
    def __init__(self, mod):
        self.m = mod
        self.track, self.times = voice.narrate(mod.LINES, getattr(mod, "VOICE", "am_puck"))
        self.end = self.times[-1][1] + getattr(mod, "TAIL", 1.2)

    def where(self, t):
        for i, (a, b) in enumerate(self.times):
            nxt = self.times[i + 1][0] if i + 1 < len(self.times) else b
            if t < a and i == 0:
                return -1, 0.0
            if a <= t < nxt or (i + 1 == len(self.times) and a <= t < b):
                return i, min(1.0, (t - a) / max(0.01, b - a))
        return len(self.times), min(1.0, (t - self.times[-1][1]) / max(0.01, self.end - self.times[-1][1]))

    def frame(self, t):
        c = Canvas(getattr(self.m, "BG", "night"))
        i, f = self.where(t)
        shake = self.m.draw(c, i, f, t) or (0, 0)
        hook(c, self.m.HOOK)
        if 0 <= i < len(self.m.LINES):
            a, b = self.times[i]
            if t < b + 0.15:
                caption(c, self.m.LINES[i][0], (t - a) / max(0.01, b - a))
        return c.image(shake)

    def sound(self, path):
        n = int(self.end * chip.SR)
        music = chip.mystery(self.end, bpm=getattr(self.m, "BPM", 116), seed=getattr(self.m, "SEED", 1))[:n]
        v = self.track[:n]
        if len(v) < n:
            v = np.pad(v, (0, n - len(v)))
        # music steps back while the narrator speaks
        env = np.convolve((np.abs(v) > 0.01).astype(float), np.ones(4410) / 4410, mode="same")
        music = music * (1 - 0.6 * np.clip(env * 3, 0, 1))
        out = music + v
        if hasattr(self.m, "sfx"):
            self.m.sfx(out, self.times)
        chip.save(path, out * 0.95)
