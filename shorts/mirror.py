"""The Late Mirror: his reflection is always a second late, until the day it is early."""
import math
from engine.px import ease
from engine import chip
from engine.sprites import hero

HOOK = "MY MIRROR IS LATE"
SEED, BPM = 21, 98
VOICE = "am_michael"
LINES = [
    ("My reflection is always one second late. I tested it.", "whisper"),
    ("I wave. One. Two. Then it waves.", "giggling"),
    ("Today I wave... and it waves first.", "horrified"),
    ("It smiles and says: your turn to be the mirror.", "whisper"),
    ("And now I can't stop copying him!", "panicked"),
]
TAIL = 1.5


def room(c):
    c.rect(0, 60, 270, 300, "teal")
    for y in range(60, 360, 16):  # tiles
        c.rect(0, y, 270, 1, "steel")
    c.rect(0, 300, 270, 60, "fog")  # sink
    c.rect(130, 84, 120, 200, "brown")  # mirror frame
    c.rect(136, 90, 108, 188, "navy")


def wave(t):
    return math.sin(t * 6) > 0 and (t % 2.0) < 1.0


def body(c, x, y, s, flip, up, **col):
    hero(c, x, y, s, flip=flip, **col)
    if up:  # a raised hand
        hx = x - s if not flip else x + 10 * s
        c.rect(hx, y + 6 * s, s, 4 * s, "skin")


def draw(c, i, f, t):
    room(c)
    me_up, it_up = False, False
    if i <= 1:
        me_up = wave(t)
        it_up = wave(t - 1.0)  # one second late
    elif i == 2:
        it_up = wave(t)
        me_up = wave(t - 1.0)
    elif i == 3:
        it_up = True
    else:
        it_up = wave(t)
        me_up = wave(t - 0.3)
    # inside the mirror: the reflection (flipped, slightly darker shirt)
    body(c, 160, 130, 6, True, it_up, j="green" if i >= 3 else "teal", p="dark")
    if i >= 3:
        c.rect(178, 172, 24, 4, "red")  # a wide smile
    # outside: the hero, back three-quarters, on the left
    body(c, 28, 150, 7, False, me_up, j="teal")
    if i == 0 and 0.5 < f < 0.8:  # golden egg: a toothbrush that is only in the mirror
        c.rect(222, 250, 3, 18, "pink")
    shake = (int(2 * math.sin(t * 45)), 0) if i == 4 else None
    if i == 2 and f < 0.15:
        shake = (2, 0)
    return shake


def sfx(track, times):
    chip.place(track, chip.boom(0.2), times[2][0] + 0.6)
    chip.place(track, chip.blip(False, 0.12), times[3][1])
    for k in range(6):
        chip.place(track, chip.blip(k % 2 == 0, 0.08), times[4][0] + k * 0.2)
