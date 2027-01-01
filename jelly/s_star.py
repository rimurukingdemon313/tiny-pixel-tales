"""THE WISH: a star falls right next to Mint on the hill. Make a wish! He has a list. But the star is small, and crying, and looks
up. He tears up the list and builds: a pillow, a seesaw of a branch, and lets a rock drop. Up it goes. The sky is dark again and
he has no wish... then the stars move, and draw him a friend. Shape: a gift given away."""
from kit3 import *

END = 11.9
GY = 1420
LAND, LIST, CRY, TEAR, PUSH, BACK, ANS, FR = 0.9, 1.9, 3.2, 4.6, 5.9, 6.6, 7.9, 9.6
GOLD = "#FFD84A"
META = dict(
    title="He caught a falling star... and gave up his wish 🌠",
    description="One falling star, one wish. He has waited all his life for this. Then he sees the star is crying.",
    tags=["jelly", "falling star", "shooting star", "make a wish", "kindness", "heartwarming", "wholesome", "night sky", "cute", "shorts"])


def starpath(c, x, y, r, rot=0.0, n=5, k=0.56):
    for i in range(n * 2):
        a = rot - math.pi / 2 + i * math.pi / n
        rr = r if i % 2 == 0 else r * k
        (c.move_to if i == 0 else c.line_to)(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path()


def star(cv, x, y, r, t, face=None, rot=0.0, glow=0.5):
    c = cv.c
    c.set_source(cv.rgrad(x, y, r * 4.2, "#FFF3B0", GOLD, glow, 0))
    c.rectangle(x - r * 4.3, y - r * 4.3, r * 8.6, r * 8.6)
    c.fill()
    starpath(c, x, y, r, rot)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    cv.stroke("#FFB92E", r * 0.34)
    starpath(c, x, y, r, rot)
    cv.fill(GOLD)
    if face:
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        draw_face(cv, r * 0.95, t, **face)
        c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    cv.vgrad("#0E1240", "#4A3B8C")
    cam = key(t, [(0, (540, 860, 1.0)), (LAND, (540, 900, 1.0)), (LAND + 0.5, (520, 1180, 1.35)), (CRY, (540, 1190, 1.4)), (CRY + 0.5, (560, 1220, 1.6)), (TEAR - 0.1, (540, 1210, 1.5)),
                  (TEAR + 0.4, (540, 1120, 1.15)), (PUSH, (540, 1100, 1.1)), (BACK, (540, 860, 0.95)), (BACK + 0.5, (500, 1160, 1.3)), (ANS - 0.1, (500, 1160, 1.3)), (ANS + 0.5, (540, 830, 0.95)),
                  (FR - 0.1, (540, 830, 0.95)), (FR + 0.5, (540, 1060, 1.1)), (END, (540, 1090, 1.2))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [LAND, PUSH, FR + 0.25], 16), t)
    c.save()
    cm.apply(c)
    # the sky: stars, at ANS they gather into a drawing
    g = ease(span(t, ANS, ANS + 0.9)) * (1 - 0.0)
    fall = span(t, FR - 0.25, FR + 0.25)
    draw = []                                                # target outline: a jelly with a smile
    for k in range(30):
        a = k * TAU / 30
        rx = 230 * (1 - 0.18 * max(0, -math.sin(a)))
        draw.append((540 + math.cos(a) * rx, 640 + math.sin(a) * 210 - 40 * max(0, -math.sin(a)) ** 3))
    draw += [(465, 620), (615, 620)] + [(470 + q * 28, 715 + 34 * math.sin((q + 0.5) / 6 * math.pi)) for q in range(6)]
    for k in range(95):
        x0, y0 = -150 + (k * 283) % 1400, -250 + (k * 197) % 1300
        r = 4 + k % 5
        a = 0.45 + 0.45 * math.sin(t * 2 + k)
        x, y = x0, y0
        if k < len(draw):
            x, y = lerp(x0, draw[k][0], g), lerp(y0, draw[k][1], g)
            r = lerp(r, 15, g)
            a = lerp(a, 1, g)
            if fall > 0:
                x, y = lerp(x, 760, fall ** 2), lerp(y, GY - 90, fall ** 2)
                a *= 1 - span(t, FR + 0.15, FR + 0.25)
        if a > 0.02:
            starpath(c, x, y, r * 1.5, t * 0.5 + k, 4, 0.35)
            cv.fill("#FFFFFF" if k % 3 else "#FFE9A8", clamp(a))
    if 0.05 < g and fall == 0:
        c.move_to(*draw[0])
        for k in range(1, 30):
            c.line_to(*draw[k])
        c.close_path()
        cv.stroke("#FFE9A8", 5, 0.5 * g)
    # hills
    for k, (x, r, col) in enumerate(((-100, 640, "#2C2A6B"), (1150, 720, "#332F78"))):
        cv.ellipse(x, GY + 430, r, 520)
        cv.fill(col)
    cv.ellipse(540, GY + 690, 1150, 720)
    cv.fill("#2F6B58")
    cv.ellipse(540, GY + 710, 1150, 720)
    cv.fill("#275A4B")
    for k in range(26):
        x = -260 + k * 64
        y = GY + 690 - 720 * math.sqrt(max(0, 1 - ((x - 540) / 1150) ** 2))
        for q in (-9, 0, 9):
            c.move_to(x + q, y + 6)
            c.line_to(x + q * 2 + 4 * math.sin(t * 2 + k), y - 24)
            cv.stroke("#3F8A70", 6)
    # the falling star and its life
    sx, sy, sr, srot, sf, on = 700, GY - 66, 74, 0.0, None, True
    if t < LAND:
        u = (t / LAND) ** 1.3
        sx, sy = lerp(60, 700, u), lerp(60, GY - 66, u)
        srot = t * 9
        for k in range(12):
            v = k / 12
            cv.ellipse(sx - 42 * k, sy - 92 * k, 34 * (1 - v), 34 * (1 - v))
            cv.fill("#FFF3B0", 0.5 * (1 - v))
        sf = dict(mouth="o", wide=0.8, open_=0.6)
    elif t < PUSH:
        sf = dict(mouth="flat", blink=True) if t < LAND + 0.35 else dict(mouth="flat", look=(-1, 0)) if t < LIST + 0.2 else dict(mouth="sad", look=(0, -1), brows=-0.8, tear=0.5 + 0.5 * math.sin(t * 3))
        srot = 0.12 * math.sin(t * 4)
        if t > TEAR + 0.3:
            sf = dict(mouth="o", wide=0.6, look=(-1, -0.2), open_=0.2)
            v = span(t, TEAR + 0.55, TEAR + 0.85)
            sx, sy = lerp(700, 810, v), lerp(GY - 66, GY - 100, v) - 110 * math.sin(v * math.pi)
    else:
        u = span(t, PUSH, BACK)
        sx, sy, sr = lerp(810, 620, u), lerp(GY - 100, 330, 1 - (1 - u) ** 2), lerp(74, 34, u)
        srot = (1 - u) * 12
        sf = dict(mouth="grin", squint=1.0) if u < 1 else None
        if u < 1:
            for k in range(10):
                v = k / 10
                cv.ellipse(sx + 9 * k, sy + 70 * k, 24 * (1 - v), 24 * (1 - v))
                cv.fill("#FFF3B0", 0.5 * (1 - v))
        if t > ANS:
            sr = 34 + 8 * math.sin(t * 9)
    # branch seesaw
    if t > TEAR + 0.25:
        u = back(span(t, TEAR + 0.25, TEAR + 0.5))
        a = key(t, [(0, 0.16), (PUSH - 0.02, 0.16), (PUSH + 0.06, -0.2)])
        cv.ellipse(620, GY - 14, 46 * u, 38 * u)
        cv.fill("#8B90B5")
        c.save()
        c.translate(620, GY - 52)
        c.rotate(a)
        cv.rrect(-250 * u, -13, 500 * u, 26, 12)
        cv.fill("#A9743F")
        c.restore()
    if sr > 0:
        star(cv, sx, sy, sr, t, sf, srot, 0.55 if t < BACK else 0.9)
    if LAND <= t < LAND + 0.5:
        v = (t - LAND) / 0.5
        for k in range(12):
            b = math.pi + k * math.pi / 11
            starpath(c, 700 + math.cos(b) * 260 * v, GY - 40 + math.sin(b) * 220 * v, 20 * (1 - v) + 1, t * 6, 4, 0.35)
            cv.fill("#FFF3B0")
    # Mint
    x, y, sq, f = 330, GY + 10, 1.0, dict(mouth="o", open_=0.3, look=(-0.3, -1), wide=0.4)
    if t >= LAND:
        f = dict(mouth="o", wide=1.0, open_=0.7, look=(1, 0))
        y -= 80 * math.sin(span(t, LAND, LAND + 0.3) * math.pi)
    if t >= LAND + 0.6:
        f = dict(mouth="grin", look=(1, -0.1), wide=0.3)
    if t >= CRY:
        f = dict(mouth="flat", look=(1, 0)) if t < CRY + 0.9 else dict(mouth="sad", look=(1, 0.1), brows=-0.7)
    if t >= TEAR - 0.1:
        f = dict(mouth="smile", look=(1, 0), brows=0.5)
    if TEAR + 0.9 <= t < PUSH:                               # up, and down on the branch
        v = span(t, PUSH - 0.75, PUSH)
        x = lerp(330, 395, v)
        y = GY + 10 - 520 * 4 * v * (1 - v) * (1 if v > 0 else 0) - 20 * v
        sq = 1.12 if v > 0 else 0.8
        f = dict(mouth="grin", brows=0.7, look=(0.5, 0.3))
    if t >= PUSH:
        x = lerp(395, 330, ease(span(t, PUSH + 0.3, BACK)))
        sq = 1 - 0.3 * math.sin(span(t, PUSH, PUSH + 0.25) * math.pi)
        f = dict(mouth="grin", look=(0.5, -1))
    if t >= BACK + 0.4:
        f = dict(mouth="smile", look=(0.4, -1)) if t < BACK + 0.85 else dict(mouth="smile", look=(0.2, 0.7), brows=-0.5)
        sq = 0.92
    if t >= ANS:
        f = dict(mouth="o", wide=1.0, open_=0.6, look=(0.5, -1))
        sq = 1.05
    if t >= FR + 0.3:
        f = dict(mouth="grin", look=(1, 0), wide=0.5) if t < FR + 0.9 else dict(mouth="grin", squint=1.0)
        y -= 46 * abs(math.sin(t * 8))
        x = lerp(330, 430, ease(span(t, FR + 0.7, FR + 1.1)))
    jelly2(cv, x, y, 105, GREEN, t, squash=sq, wob=0.3, face=f, ground=GY + 14)
    if LIST <= t < TEAR + 0.5:                               # the list
        u = back(span(t, LIST, LIST + 0.25))
        rip = ease(span(t, TEAR, TEAR + 0.5))
        for s in (-1, 1):
            c.save()
            c.translate(350 + s * 130 * rip, GY - 350 + 260 * rip * rip)
            c.rotate(-0.06 + s * 0.9 * rip)
            c.scale(u, u)
            c.rectangle(-130 if s < 0 else 0, -150, 130, 290)
            c.clip()
            c.new_path()
            cv.rrect(-125, -140, 250, 270, 14)
            cv.fill("#FFF6DC", 1 - rip * 0.7)
            words(cv, "MY WISH", 0, -98, 40, "#5A3A8C", 1 - rip)
            words(cv, "1. A", 0, -30, 44, "#1C1326", 1 - rip)
            words(cv, "FRIEND", 0, 34, 50, "#FF5F7D", 1 - rip)
            heart(cv, 0, 92, 0.45, 1 - rip, "#FF5F7D")
            c.restore()
            c.new_path()
    if t >= FR + 0.2:                                        # the friend, made of stars
        u = back(span(t, FR + 0.2, FR + 0.5))
        fx = lerp(760, 650, ease(span(t, FR + 0.7, FR + 1.1)))
        c.set_source(cv.rgrad(fx, GY - 90, 380, "#FFF3B0", GOLD, 0.45, 0))
        c.rectangle(fx - 400, GY - 490, 800, 800)
        c.fill()
        jelly2(cv, fx, GY + 10 - 46 * abs(math.sin(t * 8 + 0.6)), 100 * u + 1, GOLD, t, wob=0.35, face=dict(mouth="grin", look=(-1, 0), squint=0 if t < FR + 0.9 else 1.0), ground=GY + 14)
        hearts(cv, 540, GY - 240, FR + 1.0, t, 7, 1.1)
    c.restore()
    vignette(cv, 0.3)
    headline(cv, t, [(0, "A FALLING STAR!", "#FFFFFF"), (LAND + 0.3, "MAKE A WISH", "#FFD84A"), (CRY, "...IT'S CRYING", "#BBD4FF"), (TEAR, "FORGET THE WISH", "#FFFFFF"), (PUSH, "GO HOME!", "#FFD84A"),
                     (BACK + 0.5, "NO WISH LEFT", "#BBD4FF"), (ANS + 0.1, "WAIT...", "#FFFFFF"), (FR + 0.3, "WISH GRANTED", "#FFD84A")])
    return cv


def sound(path):
    b = new_buf(END)
    place(b, tone(2400, 0.9, "sine", 0.13, 500), 0)
    for k in range(9):
        place(b, tone(note(96 - k * 2), 0.3, "bell", 0.08), k * 0.09)
    place(b, bonk(0.5), LAND)
    place(b, chord([note(79), note(84), note(88)], 0.9, "bell", 0.1), LAND + 0.02)
    bed(b, LAND + 0.5, CRY, [72, 76, 79, 76, 74, 77, 81, 77], 0.17, "mallet", 0.1, [48, 53])
    place(b, pop(0.4), LIST)
    for k, m in enumerate([76, 75, 72, 71, 69]):
        place(b, tone(note(m), 0.8, "bell", 0.11), CRY + k * 0.27)
    for k in range(3):
        place(b, tone(1250, 0.14, "sine", 0.07, 1000), CRY + 0.3 + k * 0.4)
    place(b, noise(int(0.3 * SR), 2, 3) * np.hanning(int(0.3 * SR)) * 0.4, TEAR)
    place(b, bonk(0.35), TEAR + 0.35)
    place(b, boing(0.25), TEAR + 0.55)
    place(b, tone(320, 0.7, "sine", 0.12, 760), PUSH - 0.75)
    place(b, bonk(0.9), PUSH)
    place(b, tone(400, 0.8, "sine", 0.2, 2400), PUSH)
    for k in range(8):
        place(b, tone(note(76 + k * 2), 0.3, "bell", 0.09), PUSH + 0.05 + k * 0.08)
    place(b, tone(note(100), 0.9, "bell", 0.14), BACK)
    for k, m in enumerate([67, 64, 62, 60]):
        place(b, tone(note(m), 0.8, "pluck", 0.17), BACK + 0.45 + k * 0.2)
    for k in range(20):
        place(b, tone(note([72, 76, 79, 83, 84, 88, 91][k % 7] + 12 * (k // 14)), 0.5, "bell", 0.06), ANS + k * 0.07)
    place(b, chord([note(60), note(67), note(72), note(76)], 1.5, "bell", 0.08), ANS + 0.8)
    place(b, tone(1800, 0.5, "sine", 0.13, 400), FR - 0.25)
    place(b, chord([note(60), note(64), note(67), note(72), note(76)], 1.2, "bell", 0.11), FR + 0.22)
    place(b, pop(0.6), FR + 0.22)
    bed(b, FR + 0.4, END, [72, 76, 79, 84, 83, 79, 76, 79], 0.14, "mallet", 0.12, [48, 53, 55, 48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
