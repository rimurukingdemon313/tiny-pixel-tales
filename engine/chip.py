"""8-bit music and sound effects, made in code (nobody else's music, so no claims)."""
import wave, numpy as np

SR = 44100


def note(f, dur, kind="square", vol=0.18, duty=0.5):
    t = np.arange(int(SR * dur)) / SR
    if f <= 0:
        return np.zeros_like(t)
    if kind == "square":
        w = np.where((t * f) % 1 < duty, 1.0, -1.0)
    elif kind == "tri":
        w = 2 * np.abs(2 * ((t * f) % 1) - 1) - 1
    else:  # noise
        w = np.random.default_rng(int(f)).uniform(-1, 1, len(t))
    env = np.minimum(1, np.linspace(0, dur * 200, len(t))) * np.exp(-t * 3)
    return w * env * vol


def hz(n):  # semitones from A4
    return 440 * 2 ** (n / 12) if n is not None else 0


def mystery(length, bpm=112, seed=0):
    """A sneaky minor loop: triangle bass, square melody, quiet hi-hat."""
    beat = 60 / bpm / 2
    bass = [-24, -24, -17, -17, -19, -19, -21, -22]
    mel = [3, None, 7, 5, 3, None, 0, None, 2, None, 3, 5, 7, None, 10, 7]
    rng = np.random.default_rng(seed)
    out = np.zeros(int(SR * length) + SR)
    i, pos = 0, 0
    while pos < length:
        s = int(pos * SR)
        b = note(hz(bass[(i // 2) % len(bass)]), beat * 0.95, "tri", 0.22)
        out[s:s + len(b)] += b
        m = mel[i % len(mel)]
        if m is not None:
            mm = note(hz(m + 12 * (1 if (i // 16) % 2 else 0) - 12), beat * 0.9, "square", 0.07, 0.25)
            out[s:s + len(mm)] += mm
        if i % 2:
            h = note(8000 + rng.integers(0, 3), 0.03, "noise", 0.04)
            out[s:s + len(h)] += h
        i += 1
        pos += beat
    return out[:int(SR * length)]


def blip(up=True, vol=0.15):
    seq = [0, 4, 7, 12] if up else [12, 7, 4, 0]
    return np.concatenate([note(hz(n + 3), 0.05, "square", vol) for n in seq])


def boom(vol=0.3):
    return note(60, 0.4, "noise", vol) * np.linspace(1, 0, int(SR * 0.4))


def place(track, clip, at):
    s = int(at * SR)
    e = min(len(track), s + len(clip))
    track[s:e] += clip[:e - s]


def save(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32000).astype(np.int16).tobytes())
