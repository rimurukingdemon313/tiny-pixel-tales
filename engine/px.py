"""Tiny Pixel Tales: a small pixel-art engine. Everything is drawn on a 270x480 canvas and scaled 4x
(nearest neighbour) to 1080x1920, so every pixel stays a crisp square."""
import numpy as np
from PIL import Image

W, H, S, FPS = 270, 480, 4, 30

PAL = {
    "night": (18, 20, 46), "navy": (32, 38, 84), "steel": (86, 98, 140), "fog": (170, 180, 210),
    "white": (245, 244, 236), "black": (10, 10, 18), "yellow": (255, 210, 60), "gold": (232, 160, 40),
    "red": (226, 70, 70), "pink": (246, 150, 170), "skin": (240, 190, 150), "skin2": (200, 140, 100),
    "brown": (120, 76, 50), "wood": (164, 108, 64), "green": (90, 200, 120), "teal": (60, 170, 180),
    "purple": (140, 90, 200), "orange": (245, 140, 60), "grey": (120, 120, 130), "dark": (50, 52, 70),
}

# 5x7 bitmap font: each glyph is 7 rows of 5 bits
_F = {
 "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
 "C": "01111 10000 10000 10000 10000 10000 01111", "D": "11110 10001 10001 10001 10001 10001 11110",
 "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
 "G": "01111 10000 10000 10011 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
 "I": "11111 00100 00100 00100 00100 00100 11111", "J": "00111 00010 00010 00010 00010 10010 01100",
 "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
 "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 11001 10101 10011 10001 10001 10001",
 "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
 "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
 "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
 "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
 "W": "10001 10001 10001 10101 10101 10101 01010", "X": "10001 10001 01010 00100 01010 10001 10001",
 "Y": "10001 10001 01010 00100 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
 "0": "01110 10011 10101 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
 "2": "01110 10001 00001 00010 00100 01000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
 "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
 "6": "00110 01000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
 "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00010 01100",
 ".": "00000 00000 00000 00000 00000 01100 01100", ",": "00000 00000 00000 00000 01100 00100 01000",
 "!": "00100 00100 00100 00100 00100 00000 00100", "?": "01110 10001 00001 00010 00100 00000 00100",
 "'": "00100 00100 01000 00000 00000 00000 00000", "-": "00000 00000 00000 01110 00000 00000 00000",
 ":": "00000 01100 01100 00000 01100 01100 00000", " ": "00000 00000 00000 00000 00000 00000 00000",
 "/": "00001 00010 00010 00100 01000 01000 10000", "%": "11001 11010 00010 00100 01000 01011 10011",
 "\u00bd": "10000 10010 10100 01011 10001 00010 00111",
}
FONT = {k: np.array([[c == "1" for c in row] for row in v.split()]) for k, v in _F.items()}


class Canvas:
    def __init__(self, bg="night"):
        self.a = np.zeros((H, W, 3), np.uint8)
        self.a[:] = PAL[bg]

    def rect(self, x, y, w, h, col):
        x0, y0, x1, y1 = max(0, int(x)), max(0, int(y)), min(W, int(x + w)), min(H, int(y + h))
        if x1 > x0 and y1 > y0:
            self.a[y0:y1, x0:x1] = PAL[col] if isinstance(col, str) else col

    def sprite(self, art, x, y, key, scale=1, flip=False):
        rows = [r for r in art.strip("\n").split("\n")]
        for j, row in enumerate(rows):
            r = row[::-1] if flip else row
            for i, ch in enumerate(r):
                if ch in key:
                    self.rect(x + i * scale, y + j * scale, scale, scale, key[ch])

    def text(self, s, x, y, col="white", scale=1, shadow=None, center=False):
        s = s.upper()
        w = len(s) * 6 * scale - scale
        if center:
            x = x - w // 2
        if shadow:
            self.text(s, x + scale, y + scale, shadow, scale)
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT["?"])
            ys, xs = np.nonzero(g)
            for yy, xx in zip(ys, xs):
                self.rect(cx + xx * scale, y + yy * scale, scale, scale, col)
            cx += 6 * scale
        return w

    def image(self, shake=(0, 0)):
        img = Image.fromarray(np.roll(self.a, shake, axis=(0, 1)))
        return img.resize((W * S, H * S), Image.NEAREST)


def wrap(s, width):
    out, line = [], ""
    for word in s.split():
        if len(line) + len(word) + (1 if line else 0) > width:
            out.append(line)
            line = word
        else:
            line = (line + " " + word).strip()
    if line:
        out.append(line)
    return out


def pages(s, width=21):
    """Two lines a page, balanced so no page is a lonely word or two."""
    lines = wrap(s, width)
    if len(lines) % 2 == 1 and len(lines) > 1:
        for w in range(width - 1, 11, -1):  # try narrower lines until the count is even
            alt = wrap(s, w)
            if len(alt) % 2 == 0:
                lines = alt
                break
    return [lines[i:i + 2] for i in range(0, len(lines), 2)]


def caption(c, s, frac=0.0, y=380):
    """Narration caption: big pixel words on a dark band, 2 lines of 21 characters per page.
    frac (0..1) is how far through the line we are, so long lines turn the page."""
    pg = pages(s)
    lines = pg[min(len(pg) - 1, int(frac * len(pg)))]
    c.rect(0, y - 8, W, 19 * len(lines) + 12, "black")
    for k, ln in enumerate(lines):
        c.text(ln, W // 2, y + k * 19, "white", 2, center=True)


def hook(c, s):
    """The yellow promise strip at the top, from the first frame."""
    c.rect(0, 22, W, 26, "yellow")
    c.text(s, W // 2, 28, "black", 2, center=True)


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)
