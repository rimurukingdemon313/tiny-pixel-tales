"""Tomorrow's Coins: a night barista's regular always pays with coins from next year."""
import math
from engine.px import ease
from engine import chip
from engine.sprites import hero, girl, CUP, CUP_KEY, COIN, COIN_KEY

HOOK = "HE PAYS WITH TOMORROW"
SEED, BPM = 7, 104
VOICE = "af_heart"
LINES = [
    ("Three a.m. Same guy. Same coffee. Every single night.", "sleepy"),
    ("And he always pays with coins from next year.", "whisper"),
    ("Tonight I check the coin. It says... today.", "excited"),
    ("He smiles and says: keep the change. You'll need it yesterday.", "confused"),
    ("Wait. What does that even mean?", "panicked"),
]
TAIL = 1.6


def cafe(c, t, clock="3:07"):
    c.rect(0, 60, 270, 300, "navy")
    c.rect(0, 250, 270, 110, "brown")  # counter
    c.rect(0, 246, 270, 6, "wood")
    c.rect(20, 80, 70, 50, "night")  # window
    c.rect(24, 84, 62, 42, "dark")
    for k in range(6):  # rain
        y = 84 + int((t * 60 + k * 17) % 40)
        c.rect(28 + k * 10, y, 1, 3, "fog")
    c.rect(180, 80, 64, 28, "black")  # clock
    c.text(clock, 212, 89, "red", 2, center=True)
    c.rect(118, 120, 34, 6, "gold")  # lamp


def draw(c, i, f, t):
    blink = (t % 2.7) < 0.12
    if i <= 1:
        cafe(c, t)
        girl(c, 150, 118, 8, blink)
        hero(c, 14, 128, 8, (t % 3.3) < 0.1, flip=True, j="grey", h="black")
        c.sprite(CUP, 108, 232, CUP_KEY, 3)
        if i == 1:
            c.sprite(COIN, 92, 236, COIN_KEY, 3)
            c.rect(70, 300, 130, 40, "black")
            c.text("2028", 135, 306, "yellow", 4, center=True)
        if i == 0 and 0.5 < f < 0.8:  # golden egg: the same coat hanging by the window
            c.rect(92, 96, 8, 26, "grey")
        return None
    if i == 2:  # the coin, close
        z = ease(f * 1.5)
        c.rect(0, 60, 270, 300, "dark")
        c.sprite(COIN, 75, 120, COIN_KEY, int(18 + 6 * z))
        c.rect(40, 300, 190, 44, "black")
        c.text("TODAY" if f > 0.55 else "2028", 135, 308, "yellow", 4, center=True)
        return (1, 0) if 0.55 < f < 0.62 else None
    if i == 3:
        cafe(c, t)
        girl(c, 150, 118, 8, blink)
        x = 14 - int(90 * ease(f))
        hero(c, x, 128, 8, False, flip=True, j="grey", h="black")
        return None
    # panic, then the clock runs backwards and she is the one walking in
    back = ease(f) if i == 4 else 1
    m = 7 - int(7 * back)
    cafe(c, t, f"3:0{m}")
    if i == 4:
        girl(c, 150, 118, 8)
        return (int(2 * math.sin(t * 40)), 0)
    girl(c, 10 + int(40 * f), 128, 8, flip=True, j="grey")
    c.sprite(COIN, 100, 250, COIN_KEY, 2)
    return None


def sfx(track, times):
    chip.place(track, chip.blip(True, 0.12), times[1][0] + 0.3)
    chip.place(track, chip.boom(0.2), times[2][0] + (times[2][1] - times[2][0]) * 0.55)
    for k in range(8):
        chip.place(track, chip.blip(False, 0.08), times[4][0] + k * 0.15)
