"""Floor 13: a man presses a button that should not exist and finds himself already at home."""
import math
from engine.px import ease
from engine import chip
from engine.sprites import hero, CAT, CAT_KEY, PIZZA, PIZZA_KEY

HOOK = "FLOOR 13 ISN'T REAL"
SEED, BPM = 13, 120
LINES = [
    ("My building has no floor thirteen. Today, there's a button!", "excited"),
    ("So, obviously, I press it.", "giggling"),
    ("The doors open. It's my apartment! My couch! My cat!", "shocked"),
    ("And me. On my couch. Eating my pizza.", "horrified"),
    ("He looks up and says: you're late. Again.", "offended"),
    ("Twelve! Twelve! TWELVE!", "screaming"),
]
TAIL = 1.4


def elevator(c, t, open_amt, label="13", press=None):
    c.rect(0, 60, 270, 300, "steel")
    c.rect(10, 70, 160, 290, "dark")
    w = 80 * (1 - open_amt)
    c.rect(10, 70, w, 290, "fog")
    c.rect(170 - w, 70, w, 290, "fog")
    if open_amt < 0.05:
        c.rect(89, 70, 2, 290, "grey")
    c.rect(186, 120, 70, 200, "navy")
    for k, lab in enumerate(["14", "12", "11", "10"]):
        c.rect(196, 135 + k * 42, 50, 30, "grey")
        lit = press == lab and int(t * 10) % 2 == 0
        c.text(lab, 221, 146 + k * 42, "yellow" if lit else "white", 1, center=True)
    if label:
        c.rect(193, 297, 56, 18, "yellow" if int(t * 4) % 2 == 0 else "gold")
        c.text(label, 221, 302, "black", 1, center=True)


def apartment(c):
    c.rect(10, 70, 160, 290, "navy")
    c.rect(10, 250, 160, 110, "wood")
    c.rect(24, 210, 132, 50, "purple")
    c.rect(24, 196, 18, 64, "purple")
    c.rect(138, 196, 18, 64, "purple")
    c.rect(116, 180, 30, 22, "fog")
    c.sprite(CAT, 128, 196, CAT_KEY, 3)


def draw(c, i, f, t):
    blink = (t % 3.1) < 0.12
    if i <= 1:
        elevator(c, t, 0, press="13" if i == 1 and f > 0.5 else None)
        if i == 1:
            p = ease(f * 1.6)
            c.rect(150 + 40 * p, 300, 30, 8, "skin")
        hero(c, 40, 150, 7, blink)
        if i == 0 and 0.4 < f < 0.8:  # golden egg: a pizza box in the corner
            c.rect(150, 330, 16, 6, "gold")
        return None
    if i <= 4:
        op = ease(f * 2) if i == 2 else 1
        apartment(c)
        if i >= 3:
            hero(c, 58, 128, 7, (t % 2.3) < 0.1, j="orange")
            c.sprite(PIZZA, 104, 200 + int(2 * math.sin(t * 6)), PIZZA_KEY, 3)
        cover = 1 - op
        c.rect(10, 70, 80 * cover, 290, "fog")
        c.rect(170 - 80 * cover, 70, 80 * cover, 290, "fog")
        c.rect(170, 60, 100, 300, "steel")
        hero(c, 180, 150, 7, blink)
        return (2, 0) if i == 4 and f < 0.1 else None
    closing = ease(f * 1.4) if i == 5 else 1
    elevator(c, t, 1 - closing, label="13\u00bd" if i > 5 else None, press="12")
    hero(c, 40, 150, 7)
    return (int(3 * math.sin(t * 50)), int(2 * math.cos(t * 43))) if i == 5 else None


def sfx(track, times):
    chip.place(track, chip.blip(True), times[1][0] + 0.8)
    chip.place(track, chip.blip(True, 0.1), times[2][0])
    chip.place(track, chip.boom(0.25), times[4][0])
    a, b = times[5]
    k = a
    while k < b:
        chip.place(track, chip.blip(False, 0.12), k)
        k += 0.3
    chip.place(track, chip.blip(True, 0.15), b + 0.1)
