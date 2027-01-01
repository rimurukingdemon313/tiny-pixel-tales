"""FIVE MORE MINUTES: the alarm rings, Mint hits snooze. Five more minutes... and behind the window it is noon, autumn, winter,
spring. The room fills with cobwebs, plants, a family of birds on his head. He wakes, late!, rushes out of the door... the calendar
says SUNDAY. Back to bed. Shape: one button, bigger consequences every time."""
from kit3 import *

END = 11.4
GY = 1440
RING = [0.25, 1.8, 3.3, 4.7]
HIT = [1.0, 2.35, 3.8, 5.15]
WAKE, RUN, SUN = 6.3, 7.4, 8.7
META = dict(
    title="\"Just 5 more minutes\" ⏰ (look at the window)",
    description="He presses snooze once. Then again. Then again. Watch what happens behind the window, and on his head.",
    tags=["jelly", "snooze", "alarm", "five more minutes", "monday morning", "sleepy", "relatable", "funny animation", "shorts"])
SEASON = [("#9FDCFF", "#FFE9B8"), ("#FFB36B", "#FF7D5E"), ("#C9DCEE", "#F4F8FF"), ("#8FE0F5", "#D8F7C8")]


def window_(cv, t, s, u):
    c = cv.c
    x, y, w, h = 690, 560, 300, 400
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    c.new_path()
    a, b = SEASON[s]
    cv.c.rectangle(x, y, w, h)
    cv.fill(a)
    c.rectangle(x, y + h * 0.5, w, h * 0.5)
    cv.fill(b, 0.8)
    v = (t * (1.6 if u else 0.05)) % 1                       # days fly past
    cv.ellipse(x + w * v, y + 120 - 70 * math.sin(v * math.pi) + 60, 34, 34)
    cv.fill("#FFF3A8")
    cv.ellipse(x + w / 2, y + h + 60, 240, 130)
    cv.fill(["#7CCB6B", "#D98B45", "#FFFFFF", "#8FDB74"][s])
    c.move_to(x + 150, y + h)
    c.line_to(x + 150, y + h - 150)
    cv.stroke("#7A4A2A", 22)
    if s != 2:
        for k in range(5):
            cv.ellipse(x + 150 + 52 * math.cos(k * 1.26), y + h - 185 + 40 * math.sin(k * 1.26), 50, 46)
            cv.fill(["#4FAE5A", "#F08A32", "#FFFFFF", "#FFB3D0"][s])
    for k in range(14):
        v = (t * 0.6 + k * 0.137) % 1
        if s in (1, 2, 3):
            cv.ellipse(x + (k * 67) % w + 14 * math.sin(t * 3 + k), y + v * h, 7, 7 if s == 2 else 5)
            cv.fill(["", "#E8622C", "#FFFFFF", "#FF9CC2"][s])
    c.restore()
    c.new_path()
    cv.rrect(x - 12, y - 12, w + 24, h + 24, 10)
    cv.stroke("#FFFFFF", 26)
    c.move_to(x + w / 2, y)
    c.line_to(x + w / 2, y + h)
    c.move_to(x, y + h / 2)
    c.line_to(x + w, y + h / 2)
    cv.stroke("#FFFFFF", 14)


def clock(cv, x, y, ring, t, broken):
    c = cv.c
    c.save()
    c.translate(x, y)
    if ring:
        c.rotate(0.22 * math.sin(t * 60))
    for s in (-1, 1):
        cv.ellipse(s * 46, -132, 36, 30)
        cv.fill("#FFD23F")
        c.move_to(s * 40, -20)
        c.line_to(s * 58, 2)
        cv.stroke("#A83A45", 14)
    cv.ellipse(0, -70, 82, 78)
    cv.fill("#FF5F6D")
    cv.ellipse(0, -70, 62, 60)
    cv.fill("#FFFFFF")
    c.move_to(0, -70)
    c.line_to(0, -112)
    c.move_to(0, -70)
    c.line_to(28, -62)
    cv.stroke("#1C1326", 9)
    for k in range(broken):
        a = k * 1.9 + 0.5
        c.move_to(math.cos(a) * 14, -70 + math.sin(a) * 14)
        c.line_to(math.cos(a + 0.2) * 40, -70 + math.sin(a + 0.2) * 40)
        c.line_to(math.cos(a) * 60, -70 + math.sin(a) * 58)
        cv.stroke("#8892AA", 5)
    c.restore()
    if ring:
        for s in (-1, 1):
            for k in range(3):
                v = (t * 4 + k / 3) % 1
                c.move_to(x + s * (100 + 60 * v), y - 130 - 20 * v)
                c.line_to(x + s * (130 + 60 * v), y - 142 - 24 * v)
                cv.stroke("#FFD23F", 10, 1 - v)


def bird(cv, x, y, s, t, k):
    c = cv.c
    cv.ellipse(x, y, 24 * s, 21 * s)
    cv.fill(["#5FA8F5", "#FFC93C", "#FFC93C"][k % 3])
    cv.ellipse(x + 8 * s, y - 6 * s, 5 * s, 6 * s)
    cv.fill("#1C1326")
    o = 8 * abs(math.sin(t * 12 + k))
    c.move_to(x + 20 * s, y - 6 * s)
    c.line_to(x + 42 * s, y - o * s * 0.7)
    c.line_to(x + 20 * s, y + 6 * s)
    c.close_path()
    cv.fill("#FF8A3D")


def scene(t):
    cv = Canvas()
    c = cv.c
    n = sum(1 for h in HIT if t >= h)                       # how many snoozes so far
    u = any(h <= t < h + 0.75 for h in HIT)
    s = max(0, min(3, n - 1)) if n else 0
    if n and t < HIT[n - 1] + 0.3:
        s = max(0, n - 2)
    cam = key(t, [(0, (540, 1060, 1.06)), (HIT[0], (540, 1060, 1.1)), (HIT[2], (560, 1040, 1.1)), (WAKE - 0.1, (480, 1140, 1.3)), (WAKE + 0.25, (500, 1080, 1.1)),
                  (RUN, (540, 1060, 1.0)), (SUN - 0.2, (540, 1060, 1.0)), (SUN + 0.3, (480, 1020, 1.12)), (END, (460, 1040, 1.2))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, HIT, 16) + shake_at(t, [WAKE], 20), t)
    c.save()
    cm.apply(c)
    c.rectangle(-900, -900, 2900, 2400)
    cv.fill("#7A8FD6")
    for k in range(-7, 18):
        for j in range(-5, 11):
            cv.ellipse(k * 120 + 60 * (j % 2), j * 130, 11, 11)
            cv.fill("#8FA2E2")
    c.rectangle(-900, GY + 60, 2900, 1400)
    cv.fill("#C99A6B")
    for k in range(9):
        c.rectangle(-900, GY + 60 + k * 90, 2900, 6)
        cv.fill("#AD7F53", 0.6)
    c.rectangle(-900, GY + 40, 2900, 24)
    cv.fill("#FFFFFF")
    window_(cv, t, s, u)
    # calendar
    flip = span(t, SUN - 0.1, SUN + 0.1)
    c.save()
    c.translate(300, 640)
    cv.rrect(-125, -90, 250, 250, 16)
    cv.fill("#FFFFFF")
    cv.rrect(-125, -90, 250, 74, 16)
    cv.fill("#FF5F6D")
    if t >= RUN + 0.5:
        words(cv, "SUNDAY", 0, -52, 46, "#FFFFFF")
        words(cv, "7", 0, 70, 130, "#FF5F6D")
    else:
        for k in range(4):
            c.rectangle(-90, 10 + k * 34, 180 - 40 * (k % 2), 9)
            cv.fill("#C9D2E8")
    if t < RUN + 0.5:                                        # a towel hides the day until he runs past
        sw = 0.04 * math.sin(t * 2)
        c.rotate(sw)
        cv.rrect(-112, -104, 224, 236, 20)
        cv.fill("#FFE08A")
        for k in range(3):
            c.rectangle(-112, -50 + k * 62, 224, 16)
            cv.fill("#FFC24D")
    c.restore()
    if RUN + 0.5 <= t < RUN + 1.2:
        q = t - RUN - 0.5
        c.save()
        c.translate(300 + 300 * q, 640 + 1500 * q * q)
        c.rotate(3 * q)
        cv.rrect(-112, -104, 224, 236, 20)
        cv.fill("#FFE08A")
        c.restore()
    # door, right edge is off; he leaves to the right and comes back
    # bed
    cv.rrect(60, GY - 330, 46, 400, 20)
    cv.fill("#8A5A35")
    cv.rrect(70, GY - 130, 620, 150, 30)
    cv.fill("#FFFFFF")
    cv.rrect(660, GY - 190, 40, 260, 18)
    cv.fill("#8A5A35")
    cv.ellipse(190, GY - 140, 115, 52)
    cv.fill("#DCE8FF")
    # nightstand
    cv.rrect(770, GY - 130, 210, 200, 16)
    cv.fill("#A86E42")
    cv.rrect(790, GY - 100, 170, 60, 8)
    cv.fill("#C68A58")
    cv.ellipse(875, GY - 70, 10, 10)
    cv.fill("#FFD23F")
    if n >= 2:                                               # dust, webs, a vine
        g = ease(span(t, HIT[1], HIT[1] + 0.8))
        for k in range(4):
            c.move_to(-60, 330)
            b = 0.15 + k * 0.4
            c.line_to(-60 + math.cos(b) * 330 * g, 330 + math.sin(b) * 330 * g)
            cv.stroke("#FFFFFF", 5, 0.75)
        for j in range(1, 4):
            for k in range(3):
                b0, b1 = 0.15 + k * 0.4, 0.55 + k * 0.4
                rr = j * 90 * g
                c.move_to(-60 + math.cos(b0) * rr, 330 + math.sin(b0) * rr)
                c.curve_to(-60 + math.cos(b0 + 0.13) * rr * 0.86, 330 + math.sin(b0 + 0.13) * rr * 0.86, -60 + math.cos(b1 - 0.13) * rr * 0.86, 330 + math.sin(b1 - 0.13) * rr * 0.86,
                           -60 + math.cos(b1) * rr, 330 + math.sin(b1) * rr)
                cv.stroke("#FFFFFF", 4, 0.7)
    if n >= 3:
        g = ease(span(t, HIT[2], HIT[2] + 0.9))
        for k in range(int(18 * g)):
            v = k / 18
            x, y = 700 + 34 * math.sin(v * 9), GY - 180 - v * 620
            cv.ellipse(x + (26 if k % 2 else -26), y, 32, 17)
            cv.fill(["#4FAE5A", "#67C96F"][k % 2])
            if k % 5 == 4:
                cv.ellipse(x, y, 17, 17)
                cv.fill("#FF9CC2")
    ring = next((r for r, h in zip(RING, HIT) if r <= t < h), None)
    for h in HIT:                                            # the glove-like jelly arm is just him stretching
        pass
    clock(cv, 875, GY - 130, ring is not None, t, n)
    # Mint
    x, y, sq, rot = 330, GY - 130, 0.78 + 0.03 * math.sin(t * 2.4), 0.0
    f = dict(mouth="smile", blink=True)
    blanket = 1.0
    if ring is not None:
        f = dict(mouth="sour", squint=0.5, look=(1, 0), brows=0.7)
        sq = 0.82 + 0.03 * math.sin(t * 40)
    for k, h in enumerate(HIT):
        if h - 0.18 <= t < h + 0.22:                         # he leaps, lands on the clock, springs back
            v = span(t, h - 0.18, h + 0.22)
            w = math.sin(v * math.pi)
            x = lerp(330, 860, w)
            y = GY - 130 - 210 * math.sin(v * math.pi) ** 2 * (1 if v < 2 else 0)
            sq = 1.15
            f = dict(mouth="flat", blink=True)
    if t >= WAKE:
        blanket = 1 - ease(span(t, WAKE, WAKE + 0.15))
        f = dict(mouth="o", wide=1.0, open_=1.0, look=(1, -0.5), brows=-0.8)
        y = GY - 130 - 130 * math.sin(span(t, WAKE, WAKE + 0.35) * math.pi)
        sq = 1.15
    if t >= RUN - 0.35:
        u2 = span(t, RUN - 0.35, RUN + 0.75)
        x = lerp(330, 1350, ease(u2))
        y = lerp(GY - 130, GY + 130, clamp(u2 * 4)) - 50 * abs(math.sin(t * 15))
        f = dict(mouth="sour", look=(1, 0), brows=0.9, sweat=1.0)
        rot = 0.18
    if t >= SUN - 0.35:                                      # comes back, slowly, and reads it
        u2 = ease(span(t, SUN - 0.35, SUN + 0.1))
        x, y, rot = lerp(1350, 640, u2), GY + 150, 0
        sq = 1.0
        f = dict(mouth="flat", wide=0.5, look=(-1, -1))
        if t > SUN + 0.9:
            v = span(t, SUN + 0.9, SUN + 1.3)
            x, y = lerp(640, 330, v), lerp(GY + 150, GY - 130, v) - 330 * math.sin(v * math.pi)
            f = dict(mouth="grin", squint=1.0)
            if v == 1:
                sq = 0.78 + 0.1 * math.sin(t * 20) * math.exp(-(t - SUN - 1.3) * 6)
                blanket = ease(span(t, SUN + 1.35, SUN + 1.55))
                f = dict(mouth="smile", blink=True)
    jelly2(cv, x, y, 118, GREEN, t, squash=sq, rot=rot, wob=0.25, face=f)
    top = y - 118 * 1.9 * sq
    if n >= 4 and t < RUN + 2:                               # the nest on his head
        g = back(span(t, HIT[3] + 0.25, HIT[3] + 0.6))
        for k in range(3):
            bird(cv, x - 30 + k * 30, top - 20 - 20 * (k == 1) - 10 * abs(math.sin(t * 8 + k)), g * (1.25 if k == 1 else 0.85), t, k + 1 if k != 1 else 0)
        cv.ellipse(x, top + 8, 74 * g, 28 * g)
        cv.fill("#8A5A35")
        for k in range(5):
            c.move_to(x - 66 * g + k * 28 * g, top + 2)
            c.line_to(x - 40 * g + k * 24 * g, top + 22)
            cv.stroke("#B98250", 6)
    if blanket > 0.02 and (t < WAKE + 0.2 or t > SUN + 1.35):
        h = 130 * blanket
        c.move_to(215, GY + 20)
        c.curve_to(215, GY - 10 - h, 420, GY - 60 - h, 690, GY - 20 - h * 0.75)
        c.line_to(690, GY + 20)
        c.close_path()
        cv.fill("#FF8FB3")
        for k in range(4):
            heart(cv, 330 + k * 95, GY - 30 - 0.15 * h, 0.5, 0.8 * blanket, "#FFFFFF")
    if (t < WAKE and ring is None and t > HIT[0] + 0.3) or t > SUN + 1.5:
        for k in range(3):
            v = (t * 0.7 + k / 3) % 1
            cv.c.save()
            words(cv, "Z", 440 + 60 * v + 14 * math.sin(v * 7), GY - 360 - 170 * v, 36 + 40 * v, "#FFFFFF", 1 - v)
            cv.c.restore()
    c.restore()
    vignette(cv, 0.25)
    headline(cv, t, [(0, "GET UP!", "#FFFFFF"), (HIT[0], "5 MORE MINUTES", "#FFD23F"), (HIT[1], "5 MORE...", "#FFB36B"), (HIT[2], "5 MORE...", "#CFE4FF"), (HIT[3], "JUST 5...", "#FFB3D0"),
                     (WAKE, "I'M LATE!!!", "#FF8A95"), (SUN + 0.1, "...IT'S SUNDAY", "#FFD23F"), (SUN + 1.35, "GOOD NIGHT", "#FFFFFF")])
    return cv


def sound(path):
    b = new_buf(END)
    for r, h in zip(RING, HIT):
        q = r
        while q < h - 0.05:
            place(b, tone(1750, 0.05, "bell", 0.2), q)
            place(b, tone(2100, 0.05, "bell", 0.16), q + 0.04)
            q += 0.085
        place(b, whoosh(0.18, 0.3), h - 0.18)
        place(b, bonk(0.9), h)
        place(b, tone(1500, 0.5, "bell", 0.1, 900), h + 0.02)
        bed(b, h + 0.3, h + 0.8, [67, 64, 60], 0.17, "bell", 0.09)
    for k, h in enumerate(HIT[1:]):
        place(b, tone(300, 0.7, "sine", 0.09, 700 + 100 * k), h + 0.1)
    for k in range(7):
        place(b, tone(2600 + 300 * (k % 2), 0.07, "sine", 0.1, 3300), HIT[3] + 0.45 + k * 0.1)          # chicks
    place(b, tone(300, 0.4, "sine", 0.25, 1000), WAKE)
    place(b, chord([note(56), note(62), note(68)], 0.6, "square", 0.04), WAKE)
    for k in range(5):
        place(b, tone(2600 + 300 * (k % 2), 0.07, "sine", 0.1, 3300), WAKE + 0.35 + k * 0.12)
    bed(b, WAKE + 0.3, SUN - 0.3, [64, 67, 70, 73, 72, 70, 67, 66], 0.09, "pluck", 0.14, [40, 41])
    place(b, whoosh(0.5, 0.5), RUN)
    for k in range(5):
        place(b, tone(320 - 20 * k, 0.1, "sine", 0.14, 240), SUN - 0.35 + k * 0.1)
    for k, m in enumerate([60, 59, 58]):
        place(b, tone(note(m), 0.35, "pluck", 0.24), SUN + 0.15 + k * 0.24)
    place(b, boing(0.4), SUN + 0.9)
    place(b, tone(130, 0.25, "sine", 0.3, 80), SUN + 1.3)
    bed(b, SUN + 1.45, END, [72, 67, 64, 60], 0.24, "bell", 0.1, [48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
