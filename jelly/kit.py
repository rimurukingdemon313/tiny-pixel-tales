"""Fast 2D toolkit: cairo vector drawing at 1080x1920, 30 fps, PIL text on top, numpy sound, ffmpeg out."""
import math, subprocess, wave
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
BLACK_FONT = str(__import__("pathlib").Path(__file__).resolve().parent / "fonts" / "InterDisplay-Black.otf")
TAU = math.tau


def hexc(h, a=1.0):
    h = h.lstrip("#")
    return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)


def mix(c1, c2, t):
    a, b = hexc(c1), hexc(c2)
    return "#%02x%02x%02x" % tuple(int(255 * (a[i] + (b[i] - a[i]) * t)) for i in range(3))


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def eout(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def back(x, s=1.8):
    x = clamp(x) - 1
    return 1 + x * x * ((s + 1) * x + s)


def span(t, a, b):
    return clamp((t - a) / (b - a))


def lerp(a, b, t):
    return a + (b - a) * t


class Canvas:
    def __init__(self):
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        self.c = cairo.Context(self.surf)
        self.c.set_line_join(cairo.LINE_JOIN_ROUND)
        self.c.set_line_cap(cairo.LINE_CAP_ROUND)
        self.texts = []

    # ---- fills
    def vgrad(self, top, bottom, y0=0, y1=H):
        g = cairo.LinearGradient(0, y0, 0, y1)
        g.add_color_stop_rgba(0, *hexc(top))
        g.add_color_stop_rgba(1, *hexc(bottom))
        self.c.set_source(g)
        self.c.paint()

    def rgrad(self, x, y, r, inner, outer, a_in=1.0, a_out=0.0):
        g = cairo.RadialGradient(x, y, 0, x, y, r)
        g.add_color_stop_rgba(0, *hexc(inner, a_in))
        g.add_color_stop_rgba(1, *hexc(outer, a_out))
        return g

    def shadow(self, x, y, rx, ry, a=0.28):
        c = self.c
        c.save()
        c.translate(x, y)
        c.scale(1, ry / rx)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, rx)
        g.add_color_stop_rgba(0, 0, 0, 0, a)
        g.add_color_stop_rgba(0.6, 0, 0, 0, a * 0.55)
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(g)
        c.arc(0, 0, rx, 0, TAU)
        c.fill()
        c.restore()

    def rrect(self, x, y, w, h, r):
        c = self.c
        r = min(r, w / 2, h / 2)
        c.new_sub_path()
        c.arc(x + w - r, y + r, r, -TAU / 4, 0)
        c.arc(x + w - r, y + h - r, r, 0, TAU / 4)
        c.arc(x + r, y + h - r, r, TAU / 4, TAU / 2)
        c.arc(x + r, y + r, r, TAU / 2, 3 * TAU / 4)
        c.close_path()

    def ellipse(self, x, y, rx, ry):
        c = self.c
        c.save()
        c.translate(x, y)
        c.scale(rx if abs(rx) > 1e-3 else 1e-3, ry if abs(ry) > 1e-3 else 1e-3)     # a size of zero would stop cairo
        c.arc(0, 0, 1, 0, TAU)
        c.restore()

    def fill(self, col, a=1.0, keep=False):
        self.c.set_source_rgba(*hexc(col, a))
        (self.c.fill_preserve if keep else self.c.fill)()

    def stroke(self, col, w, a=1.0, keep=False):
        self.c.set_source_rgba(*hexc(col, a))
        self.c.set_line_width(w)
        (self.c.stroke_preserve if keep else self.c.stroke)()

    def glow_path(self, path_fn, col, w=10, glow=1.0):
        """Neon: the same path stroked wide and faint, then narrow and bright, then a white core."""
        for k, (ww, aa) in enumerate(((w * 6, 0.06), (w * 3.5, 0.12), (w * 2, 0.25))):
            path_fn()
            self.stroke(col, ww, aa * glow)
        path_fn()
        self.stroke(col, w)
        path_fn()
        self.stroke(mix(col, "#FFFFFF", 0.75), w * 0.38)

    # ---- text drawn later with PIL (antialiased, real fonts)
    def text(self, s, x, y, size, fill="#FFFFFF", stroke="#1C1326", sw=None, anchor="mm", rot=0.0, alpha=1.0):
        self.texts.append((s, x, y, size, fill, stroke, sw if sw is not None else max(4, size // 9), anchor, rot, alpha))

    def image(self):
        self.surf.flush()
        buf = np.frombuffer(self.surf.get_data(), dtype=np.uint8).reshape(H, W, 4)
        rgb = buf[..., [2, 1, 0]].copy()
        img = Image.fromarray(rgb, "RGB")
        if self.texts:
            over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            for s, x, y, size, fill, stroke, sw, anchor, rot, alpha in self.texts:
                f = _font(int(size))
                layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(layer)
                d.text((x + size * 0.05, y + size * 0.08), s, font=f, anchor=anchor, fill=(0, 0, 0, int(90 * alpha)),
                       stroke_width=sw, stroke_fill=(0, 0, 0, int(90 * alpha)))
                fc = tuple(int(255 * v) for v in hexc(fill)[:3]) + (int(255 * alpha),)
                sc = tuple(int(255 * v) for v in hexc(stroke)[:3]) + (int(255 * alpha),)
                d.text((x, y), s, font=f, anchor=anchor, fill=fc, stroke_width=sw, stroke_fill=sc)
                if rot:
                    layer = layer.rotate(rot, center=(x, y), resample=Image.BICUBIC)
                over.alpha_composite(layer)
            img = img.convert("RGBA")
            img.alpha_composite(over)
            img = img.convert("RGB")
        return img


_FONTS = {}


def _font(size):
    if size not in _FONTS:
        _FONTS[size] = ImageFont.truetype(BLACK_FONT, size)
    return _FONTS[size]


# ---------------------------------------------------------------- a jelly character
def jelly(cv, x, y, r, col, t, squash=1.0, look=(0, 0), mouth="smile", blink=False, wide=0.0, rot=0.0, shadow_y=None,
          brows=0.0, tear=0.0):
    """A glossy round jelly with big eyes. (x, y) is where its bottom touches the ground."""
    c = cv.c
    if shadow_y is not None:
        h = max(0.0, shadow_y - y)
        s = 1 / (1 + h / 300)
        cv.shadow(x, shadow_y + 4, r * 1.05 * s, r * 0.26 * s, 0.3 * s)
    sx, sy = 1 / math.sqrt(squash), squash
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sx, sy)
    c.translate(0, -r)
    # body: base colour, a darker rim, a soft inner light
    g = cairo.RadialGradient(-r * 0.3, -r * 0.35, r * 0.1, 0, 0, r * 1.05)
    g.add_color_stop_rgba(0, *hexc(mix(col, "#FFFFFF", 0.45)))
    g.add_color_stop_rgba(0.55, *hexc(col))
    g.add_color_stop_rgba(1, *hexc(mix(col, "#1C1326", 0.35)))
    c.set_source(g)
    c.arc(0, 0, r, 0, TAU)
    c.fill_preserve()
    c.set_source_rgba(*hexc(mix(col, "#1C1326", 0.55)))
    c.set_line_width(r * 0.06)
    c.stroke()
    # gloss
    cv.ellipse(-r * 0.38, -r * 0.5, r * 0.32, r * 0.18)
    cv.fill("#FFFFFF", 0.55)
    cv.ellipse(r * 0.45, -r * 0.2, r * 0.07, r * 0.07)
    cv.fill("#FFFFFF", 0.45)
    # cheeks
    for s in (-1, 1):
        cv.ellipse(s * r * 0.52, r * 0.18, r * 0.16, r * 0.09)
        cv.fill("#FF6F91", 0.45)
    # eyes
    er = r * (0.27 + 0.06 * wide)
    for s in (-1, 1):
        ex, ey = s * r * 0.3, -r * 0.08
        if blink:
            c.move_to(ex - er * 0.8, ey)
            c.curve_to(ex - er * 0.3, ey + er * 0.5, ex + er * 0.3, ey + er * 0.5, ex + er * 0.8, ey)
            cv.stroke("#1C1326", r * 0.07)
            continue
        cv.ellipse(ex, ey, er * 0.86, er)
        cv.fill("#FFFFFF")
        px, py = ex + look[0] * er * 0.32, ey + look[1] * er * 0.3
        pr = er * (0.62 - 0.12 * wide)
        cv.ellipse(px, py, pr, pr * 1.08)
        cv.fill("#1C1326")
        cv.ellipse(px - pr * 0.35, py - pr * 0.4, pr * 0.32, pr * 0.32)
        cv.fill("#FFFFFF")
        cv.ellipse(px + pr * 0.35, py + pr * 0.35, pr * 0.14, pr * 0.14)
        cv.fill("#FFFFFF", 0.8)
        if brows:
            c.move_to(ex - er * 0.8, ey - er * (1.25 + 0.2 * abs(brows)) + s * brows * er * 0.3)
            c.line_to(ex + er * 0.8, ey - er * (1.25 + 0.2 * abs(brows)) - s * brows * er * 0.3)
            cv.stroke("#1C1326", r * 0.07)
    # mouth
    my = r * 0.3
    if mouth == "smile":
        c.move_to(-r * 0.16, my)
        c.curve_to(-r * 0.08, my + r * 0.12, r * 0.08, my + r * 0.12, r * 0.16, my)
        cv.stroke("#1C1326", r * 0.065)
    elif mouth == "o":
        cv.ellipse(0, my + r * 0.05, r * 0.1, r * 0.13)
        cv.fill("#5A1B2C")
    elif mouth == "grin":
        c.move_to(-r * 0.24, my - r * 0.02)
        c.curve_to(-r * 0.15, my + r * 0.24, r * 0.15, my + r * 0.24, r * 0.24, my - r * 0.02)
        c.close_path()
        cv.fill("#5A1B2C")
        cv.ellipse(0, my + r * 0.12, r * 0.09, r * 0.05)
        cv.fill("#FF7A8A")
    elif mouth == "flat":
        c.move_to(-r * 0.12, my + r * 0.04)
        c.line_to(r * 0.12, my + r * 0.04)
        cv.stroke("#1C1326", r * 0.06)
    elif mouth == "sad":
        c.move_to(-r * 0.15, my + r * 0.1)
        c.curve_to(-r * 0.07, my, r * 0.07, my, r * 0.15, my + r * 0.1)
        cv.stroke("#1C1326", r * 0.065)
    if tear:
        for s in (-1, 1):
            cv.ellipse(s * r * 0.34, r * 0.18 + tear * r * 0.3, r * 0.05, r * 0.08)
            cv.fill("#7FD3FF", 0.9)
    c.restore()


# ---------------------------------------------------------------- sound
def env(n, a=0.004, r=0.25):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)


def tone(f, dur, kind="pluck", vol=0.3, f_end=None):
    n = int(dur * SR)
    t = np.arange(n) / SR
    if f_end is not None:
        ff = np.linspace(f, f_end, n)
        ph = 2 * np.pi * np.cumsum(ff) / SR
    else:
        ph = 2 * np.pi * f * t
    if kind == "pluck":
        s = sum(np.sin(ph * h) / h ** 1.6 for h in range(1, 6))
        return vol * s * env(n, 0.003, 0.16)
    if kind == "mallet":
        s = np.sin(ph) + 0.35 * np.sin(ph * 3.93) * np.exp(-t / 0.05)
        return vol * s * env(n, 0.002, 0.3)
    if kind == "bell":
        s = np.sin(ph) + 0.5 * np.sin(ph * 2.76) + 0.25 * np.sin(ph * 5.4)
        return vol * s * env(n, 0.002, 0.8)
    if kind == "bass":
        s = np.sin(ph) + 0.35 * np.sin(2 * ph)
        return vol * s * env(n, 0.005, 0.22)
    if kind == "sine":
        return vol * np.sin(ph) * env(n, 0.005, dur / 2)
    if kind == "square":
        return vol * np.sign(np.sin(ph)) * env(n, 0.002, 0.12)
    raise ValueError(kind)


def noise(n, smooth=1, seed=1):
    x = np.random.default_rng(seed).standard_normal(n)
    if smooth > 1:
        x = np.convolve(x, np.ones(smooth) / smooth, mode="same")
    return x


def boing(vol=0.35):
    return tone(180, 0.35, "sine", vol, f_end=620) * (1 + 0.3 * np.sin(np.arange(int(0.35 * SR)) / SR * 2 * np.pi * 28))


def bonk(vol=0.5):
    n = int(0.18 * SR)
    return vol * (np.sin(2 * np.pi * 140 * np.arange(n) / SR) * env(n, 0.001, 0.05) + 0.4 * noise(n, 6) * env(n, 0.001, 0.02))


def pop(vol=0.4):
    return tone(900, 0.08, "sine", vol, f_end=300)


def whoosh(dur=0.35, vol=0.25):
    n = int(dur * SR)
    return noise(n, 30) * np.hanning(n) * vol


def tick(vol=0.3):
    n = int(0.03 * SR)
    return vol * noise(n, 2) * env(n, 0.0005, 0.006)


def chord(fs, dur, kind="bell", vol=0.1):
    return sum(tone(f, dur, kind, vol) for f in fs)


def note(n):
    return 440 * 2 ** ((n - 69) / 12)


def place(buf, clip, at):
    s = int(at * SR)
    if s >= len(buf) or s < 0:
        return
    e = min(len(buf), s + len(clip))
    buf[s:e] += clip[:e - s]


def save_wav(path, a):
    # even loudness: bring quiet mixes up to about -18 dB, and round off single sharp peaks instead of turning everything down
    a = a * np.clip(0.125 / max(1e-6, np.sqrt(np.mean(a ** 2))), 0.7, 3.5)
    p = np.abs(a)
    a = np.where(p > 0.7, np.sign(a) * (0.7 + 0.24 * np.tanh((p - 0.7) / 0.24)), a)
    with wave.open(path, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


def render(frame_fn, seconds, out_mp4, wav):
    n = int(seconds * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                           out_mp4], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame_fn(i / FPS).image().tobytes())
    ff.stdin.close()
    ff.wait()
