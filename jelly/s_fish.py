"""WHO IS FISHING WHO: Mint fishes. A boot. A tyre. An old lamp. Then a donut on a string hangs in front of his face. Yum... and he
is pulled under. Below, three fish stand with a rod and a photo camera: biggest catch of the day. Shape: collecting, then the roles turn."""
from kit3 import *

END = 11.0
WL = 1180                                              # water line
C1, C2, C3, DON, BITE, UNDER, PIC = 1.3, 2.7, 4.1, 5.4, 6.9, 7.8, 9.3
META = dict(
    title="He's been fishing for 6 hours 🎣 (who's fishing who?)",
    description="A boot. A tire. A lamp. No fish today. Then a donut comes down on a string, and he doesn't ask why.",
    tags=["jelly", "fishing", "donut", "lake", "trap", "reverse", "plot twist", "unexpected", "funny animation", "shorts"])


def fish(cv, x, y, s, d, col, t, k=0, mouth=0.0, cap=False):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s * d, s)
    w = 16 * math.sin(t * 9 + k)
    c.move_to(-70, 0)
    c.curve_to(-110, -20, -140, -60 + w, -160, -66 + w)
    c.curve_to(-136, -20 + w * 0.5, -136, 20 + w * 0.5, -160, 66 + w)
    c.curve_to(-140, 60 + w, -110, 20, -70, 0)
    cv.fill(mix(col, "#1C1326", 0.15))
    cv.ellipse(0, 0, 104, 74)
    c.set_source(cv.rgrad(-20, -40, 150, mix(col, "#FFFFFF", 0.45), col, 1, 1))
    c.fill()
    cv.ellipse(-6, 30, 66, 30)
    cv.fill("#FFFFFF", 0.35)
    c.save()
    c.translate(-14, 14)
    c.rotate(0.5 + 0.3 * math.sin(t * 7 + k))
    cv.ellipse(-26, 0, 34, 15)
    cv.fill(mix(col, "#1C1326", 0.15))
    c.restore()
    for e in (30, 66):
        cv.ellipse(e, -18, 18, 21)
        cv.fill("#FFFFFF")
        cv.ellipse(e + 5, -16, 10, 12)
        cv.fill("#1C1326")
        cv.ellipse(e + 2, -21, 4, 4)
        cv.fill("#FFFFFF")
    if mouth:
        c.move_to(34, 18)
        c.curve_to(44, 46, 74, 46, 84, 18)
        c.close_path()
        cv.fill("#4A1426")
    else:
        c.move_to(44, 24)
        c.curve_to(52, 34, 68, 34, 76, 24)
        cv.stroke("#1C1326", 6)
    if cap:
        cv.ellipse(20, -72, 62, 30)
        cv.fill("#FFD23F")
        cv.rrect(-46, -74, 150, 15, 7)
        cv.fill("#E8A92E")
    c.restore()


def donut(cv, x, y, s, a=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(s, s)
    cv.ellipse(0, 0, 68, 68)
    cv.fill("#D99A55")
    cv.ellipse(0, -3, 60, 58)
    cv.fill("#FF8FC0")
    for k in range(10):
        b = k * 2.4
        c.save()
        c.translate(math.cos(b) * 41, -3 + math.sin(b) * 40)
        c.rotate(b * 2)
        cv.rrect(-8, -3, 16, 6, 3)
        cv.fill(["#FFFFFF", "#FFD23F", "#5FD3E8", "#7BE08F"][k % 4])
        c.restore()
    cv.ellipse(0, 0, 21, 21)
    cv.fill("#B9784C")
    cv.ellipse(0, 3, 17, 16)
    cv.fill("#7FC8EC")
    c.restore()


def junk(cv, k, x, y, a=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(a)
    if k == 0:
        cv.rrect(-38, -66, 62, 110, 14)
        cv.fill("#8A5A35")
        cv.rrect(-38, 6, 124, 46, 20)
        cv.fill("#8A5A35")
        cv.rrect(-44, 46, 136, 16, 6)
        cv.fill("#3A2416")
        cv.rrect(-44, -76, 74, 20, 8)
        cv.fill("#B98250")
    elif k == 1:
        cv.ellipse(0, 0, 76, 76)
        cv.fill("#33384E")
        for q in range(12):
            b = q * TAU / 12
            c.move_to(math.cos(b) * 64, math.sin(b) * 64)
            c.line_to(math.cos(b) * 78, math.sin(b) * 78)
            cv.stroke("#1F2336", 9)
        cv.ellipse(0, 0, 40, 40)
        cv.fill("#8C95B2")
        cv.ellipse(0, 0, 14, 14)
        cv.fill("#33384E")
    else:
        c.rectangle(-7, -20, 14, 90)
        cv.fill("#E8B23F")
        cv.rrect(-42, 62, 84, 18, 8)
        cv.fill("#E8B23F")
        c.move_to(-34, -86)
        c.line_to(34, -86)
        c.line_to(64, -14)
        c.line_to(-64, -14)
        c.close_path()
        cv.fill("#7BE08F")
        c.move_to(-90, -50)
        for q in range(3):
            c.move_to(-80 + q * 80, 0)
            c.line_to(-90 + q * 90, 24)
        cv.stroke("#FFF3A8", 9)
    c.restore()


def above(cv, t):
    c = cv.c
    cam = key(t, [(0, (540, 1060, 1.1)), (C3, (540, 1060, 1.1)), (DON, (540, 1060, 1.1)), (DON + 0.4, (500, 960, 1.35)), (BITE - 0.05, (500, 960, 1.4)), (BITE + 0.25, (560, 1100, 1.1)), (UNDER, (560, 1900, 1.1))], lambda u: ease(u))
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [BITE, BITE + 0.45], 14), t)
    cv.vgrad("#FFB98A", "#FFE9C4")
    c.save()
    cm.apply(c, 0.4)
    cv.ellipse(780, 700, 120, 120)
    cv.fill("#FFF3C4")
    for k in range(-2, 8):
        c.move_to(k * 260 - 260, 1260)
        c.line_to(k * 260, 820 + 110 * (k % 2))
        c.line_to(k * 260 + 260, 1260)
        c.line_to(k * 260 + 260, 2400)
        c.line_to(k * 260 - 260, 2400)
        c.close_path()
        cv.fill(["#B98AB5", "#A577A8"][k % 2])
    c.restore()
    c.save()
    cm.apply(c)
    c.rectangle(-900, WL, 2900, 2600)
    cv.fill("#3E9CC4")
    for k in range(26):
        y = WL + 26 + (k * 71) % 700
        x = (k * 263 + t * 30) % 1900 - 400
        c.move_to(x, y)
        c.curve_to(x + 30, y - 9, x + 60, y - 9, x + 90, y)
        cv.stroke("#BFE9F7", 6, 0.5)
    # boat
    bob = 8 * math.sin(t * 2.2)
    bx = 400
    gone = t >= BITE + 0.3
    x, y, sq, rot = bx, WL - 20 + bob, 1.0, 0.0
    f = dict(mouth="smile", look=(1, 0.6))
    bends = 0.0
    for k, q in enumerate((C1, C2, C3)):
        if q - 0.45 <= t < q:
            bends = math.sin(span(t, q - 0.45, q) * math.pi * 0.5)
            f = dict(mouth="grin", look=(1, 0.5), wide=0.5)
            sq = 1 - 0.08 * bends
        elif q <= t < q + 0.85:
            f = [dict(mouth="flat", look=(0.8, -0.6)), dict(mouth="flat", look=(0.8, -0.6), brows=0.7), dict(mouth="sour", look=(0.8, -0.6), brows=1.0)][k]
    if C3 + 0.85 <= t < DON + 0.3:
        f = dict(mouth="sad", squint=0.5, look=(0, 0.6))
    elif DON + 0.3 <= t < BITE:
        f = dict(mouth="o", wide=1.0, open_=0.4, look=(0.3, -0.7)) if t < DON + 0.85 else dict(mouth="grin", wide=0.3, look=(0.4, -0.5))
        sq = 1 + 0.05 * math.sin(t * 12) * (t > DON + 0.85)
    dx, dy = key(t, [(DON - 0.1, (540, 300)), (DON + 0.35, (540, WL - 300)), (BITE - 0.3, (540, WL - 300)), (BITE, (510, WL - 200)), (BITE + 0.12, (510, WL - 200))]) if t >= DON - 0.1 else (0, 0)
    if t >= DON + 0.35 and t < BITE - 0.3:
        dx += 26 * math.sin(t * 4)
    pulled = span(t, BITE + 0.12, BITE + 0.5)
    if t >= BITE - 0.3:
        u = span(t, BITE - 0.3, BITE)
        x, y = lerp(bx, 500, u), lerp(WL - 20, WL - 110, u) - 50 * math.sin(u * math.pi)
        f = dict(mouth="o", open_=1.9, squint=1.0)
        if t > BITE:
            f = dict(mouth="smile", squint=1.0) if t < BITE + 0.12 else dict(mouth="o", wide=1.0, open_=0.9, look=(1, 0.6), brows=-0.9)
        if pulled > 0:
            x = lerp(500, 800, pulled)
            y = lerp(WL - 110, WL + 200, pulled) - 300 * math.sin(pulled * math.pi)
            rot = 2.2 * pulled
            dx, dy = x + 60 * math.cos(rot - 1), y - 90 + 60 * math.sin(rot - 1)
    if t >= DON - 0.1:                                       # string goes up, over, and down into the lake
        c.move_to(dx, dy - 60)
        if pulled <= 0:
            c.line_to(dx - 4, 320)
            c.curve_to(dx, 180, 900, 180, 900, 420)
            c.line_to(900, WL + 30)
        else:
            c.line_to(lerp(700, 860, pulled), WL + 60)
        cv.stroke("#FFFFFF", 5)
        donut(cv, dx, dy, 0.9 if t < BITE else 0.6, 0.2 * math.sin(t * 4))
    if not (pulled >= 1):
        jelly2(cv, x, y, 112, GREEN, t, squash=sq, rot=rot, wob=0.3, face=f)
        if pulled <= 0:                                      # straw hat
            top = y - 112 * 1.75 * sq
            cv.ellipse(x, top + 20, 112, 24)
            cv.fill("#F0C766")
            cv.ellipse(x, top + 2, 60, 46)
            cv.fill("#F7D98A")
            c.rectangle(x - 60, top + 2, 120, 15)
            cv.fill("#FF5F6D")
    c.move_to(bx - 260, WL - 50 + bob)
    c.line_to(bx + 260, WL - 50 + bob)
    c.curve_to(bx + 240, WL + 40 + bob, bx + 190, WL + 70 + bob, bx + 150, WL + 74 + bob)
    c.line_to(bx - 150, WL + 74 + bob)
    c.curve_to(bx - 200, WL + 70 + bob, bx - 246, WL + 30 + bob, bx - 260, WL - 50 + bob)
    cv.fill("#C2683E")
    cv.rrect(bx - 276, WL - 64 + bob, 552, 26, 12)
    cv.fill("#E28A55")
    n = sum(1 for q in (C1, C2, C3) if t >= q + 0.8)
    for k in range(n):
        junk(cv, k, bx - 215 + k * 22, WL - 120 + bob - 26 * k, -0.3 + 0.3 * k)
    # rod
    if t < BITE - 0.3:
        tipx, tipy = 760, WL - 300 + 110 * bends + bob
        c.move_to(bx + 70, WL - 90 + bob)
        c.curve_to(bx + 180, WL - 250 + bob, tipx - 120, tipy - 30, tipx, tipy)
        cv.stroke("#7A4A2A", 13)
        hx, hy = tipx + 10, WL + 20
        hold = None
        for k, q in enumerate((C1, C2, C3)):
            if q <= t < q + 0.8:
                u = span(t, q, q + 0.25)
                hx, hy = tipx, lerp(WL + 30, WL - 130, back(u))
                v = span(t, q + 0.6, q + 0.8)
                hx, hy = lerp(hx, bx - 215 + k * 22, v), lerp(hy, WL - 130, v) - 170 * math.sin(v * math.pi)
                hold = k
        c.move_to(tipx, tipy)
        c.line_to(hx, hy - (60 if hold is not None else 0))
        cv.stroke("#FFFFFF", 5)
        if hold is not None:
            junk(cv, hold, hx, hy, 0.2 * math.sin(t * 9))
        else:
            b2 = 10 * math.sin(t * 5) + 34 * bends
            cv.ellipse(hx, WL + 14 + b2, 20, 20)
            cv.fill("#FF5F6D")
            cv.ellipse(hx, WL + 6 + b2, 19, 11)
            cv.fill("#FFFFFF")
    c.rectangle(-900, WL + 60, 2900, 2600)
    cv.fill("#3E9CC4", 0.55)
    for q in (C1, C2, C3, BITE + 0.45):
        if q <= t < q + 0.4:
            v = (t - q) / 0.4
            for k in range(9):
                a = math.pi + k * math.pi / 8
                cv.ellipse((760 if q < BITE else 800) + math.cos(a) * 190 * v, WL + 10 + math.sin(a) * 230 * v + 220 * v * v, 15 * (1 - v) + 1, 18 * (1 - v) + 1)
                cv.fill("#DFF6FF")
    c.restore()


def below(cv, t):
    c = cv.c
    cv.vgrad("#3FB3D9", "#0E4C7F")
    sunbeams(cv, 700, -200, a=0.28, t=t)
    cam = key(t, [(UNDER, (540, 1000, 1.0)), (PIC - 0.3, (540, 1040, 1.05)), (PIC, (540, 1120, 1.2)), (END, (540, 1120, 1.24))])
    Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [UNDER + 0.45], 12), t).apply(c)
    c.rectangle(-900, 1540, 2900, 1200)
    cv.fill("#E3C98E")
    for k in range(10):
        cv.ellipse(-60 + k * 140, 1560 + 40 * (k % 3), 90, 20)
        cv.fill("#D2B577")
    for k, x in enumerate((40, 110, 990, 1060)):
        c.move_to(x, 1560)
        s = 36 * math.sin(t * 2 + k)
        c.curve_to(x - 30, 1420, x + 40 + s, 1330, x + s, 1180 + 50 * (k % 2))
        cv.stroke("#2F9A6B", 28)
    # a board with the best catches
    cv.rrect(730, 1000, 24, 560, 8)
    cv.fill("#8A5A35")
    cv.rrect(600, 860, 290, 250, 16)
    cv.fill("#FFE9B0")
    words(cv, "TODAY", 745, 905, 44, "#5A3A12")
    words(cv, "1 JELLY", 745, 980, 52, "#E2374A" if t > UNDER + 0.9 else "#FFE9B0")
    words(cv, "BAIT: DONUT", 745, 1060, 28, "#8A6A3A")
    u = ease(span(t, UNDER - 0.05, UNDER + 0.45))
    x, y = lerp(700, 500, u), lerp(200, 1390, u)
    rot = lerp(3.0, 0, u)
    sq = 1 - 0.25 * math.sin(span(t, UNDER + 0.45, UNDER + 0.7) * math.pi)
    f = dict(mouth="o", wide=1.0, open_=1.0, brows=-0.9) if t < UNDER + 0.6 else dict(mouth="flat", wide=0.8, look=(0.9 * math.sin(t * 6), 0)) if t < PIC - 0.35 else dict(mouth="grin", look=(0, 0), wide=0.3)
    # rod of the fish
    c.move_to(150, 1330)
    c.curve_to(190, 1120, 300, 1010, 470, 990)
    cv.stroke("#7A4A2A", 14)
    c.move_to(470, 990)
    c.line_to(x - 10, y - 190)
    cv.stroke("#FFFFFF", 5)
    jelly2(cv, x, y, 124, GREEN, t, squash=sq, rot=rot, wob=0.35, face=f)
    donut(cv, x + 92, y - 60, 0.62, 0.3)
    hop = lambda k: 34 * abs(math.sin(t * 8 + k)) * (t > UNDER + 0.5)
    fish(cv, 170, 1380 - hop(0), 1.15, 1, "#FF9A3C", t, 0, 1.0, True)
    fish(cv, 320, 1500 - hop(1), 0.8, 1, "#FFD23F", t, 1, 1.0)
    fish(cv, 840, 1400 - hop(2), 1.05, -1, "#FF6F91", t, 2, 1.0)
    cx_, cy_ = 700, 1440 - hop(2)                            # the photographer's camera
    cv.rrect(cx_ - 44, cy_ - 34, 88, 66, 12)
    cv.fill("#2A2D3E")
    cv.ellipse(cx_ - 22, cy_, 24, 24)
    cv.fill("#8FD3F5")
    cv.rrect(cx_ - 12, cy_ - 50, 36, 20, 6)
    cv.fill("#FFFFFF")
    for k in range(14):
        v = (t * 0.4 + k / 14) % 1
        cv.ellipse((k * 197) % 1080 + 14 * math.sin(t * 3 + k), 1560 - v * 1500, 8 + k % 7, 8 + k % 7)
        cv.stroke("#FFFFFF", 4, 0.6)


def scene(t):
    cv = Canvas()
    c = cv.c
    c.save()
    (above if t < UNDER else below)(cv, t)
    c.restore()
    for q in (PIC, PIC + 0.6):
        if q <= t < q + 0.3:
            c.rectangle(0, 0, W, H)
            cv.fill("#FFFFFF", 1 - (t - q) / 0.3)
    if UNDER - 0.12 <= t < UNDER + 0.15:
        for k in range(26):
            cv.ellipse((k * 173) % W, (k * 311 - (t - UNDER) * 2600) % H, 50 + 12 * (k % 5), 50 + 12 * (k % 5))
            cv.fill("#E6F8FF", 0.85 * (1 - abs(t - UNDER) / 0.16) if abs(t - UNDER) < 0.16 else 0)
    vignette(cv, 0.25)
    headline(cv, t, [(0, "6 HOURS. NO FISH.", "#FFFFFF"), (C1, "A BOOT", "#FFD8A8"), (C2, "A TIRE", "#D5DCF2"), (C3, "A LAMP?!", "#B9F5C8"), (DON + 0.2, "...A DONUT?", "#FF9CCB"), (DON + 0.95, "DON'T DO IT", "#FF8A95"),
                     (BITE, "YUM", "#FF9CCB"), (BITE + 0.35, "AAAAH!", "#FFFFFF"), (UNDER + 0.2, "THEY GOT ONE!", "#FFD23F"), (PIC - 0.3, "SMILE!", "#FFFFFF")])
    return cv


def sound(path):
    b = new_buf(END)
    b[:int(UNDER * SR)] += noise(int(UNDER * SR), 50, 6) * 0.14
    bed(b, 0, DON - 0.1, [55, None, 60, None, 64, None, 62, None, 60, None, 57, None], 0.2, "pluck", 0.12, [36, 41, 43])
    for k, q in enumerate((C1, C2, C3)):
        for j in range(5):
            place(b, tick(0.5), q - 0.42 + j * 0.08)
        place(b, tone(300, 0.3, "sine", 0.15, 800), q - 0.1)
        place(b, noise(int(0.3 * SR), 5, k) * env(int(0.3 * SR), 0.003, 0.09) * 0.4, q)
        for j, m in enumerate([60 - k, 58 - k, 55 - k]):
            place(b, tone(note(m), 0.2, "square", 0.05), q + 0.25 + j * 0.12)
        place(b, bonk(0.5), q + 0.8)
    place(b, chord([note(72), note(76), note(79), note(84)], 1.2, "bell", 0.12), DON + 0.3)
    for k in range(6):
        place(b, tone(note([72, 76, 79, 84, 79, 76][k]), 0.3, "bell", 0.1), DON + 0.55 + k * 0.13)
    place(b, noise(int(0.1 * SR), 3, 1) * np.hanning(int(0.1 * SR)) * 0.7, BITE)
    place(b, tone(400, 0.5, "sine", 0.24, 1300), BITE + 0.14)
    for k in range(6):
        place(b, tick(0.6), BITE + 0.12 + k * 0.05)
    place(b, noise(int(0.5 * SR), 7, 8) * env(int(0.5 * SR), 0.003, 0.15) * 0.6, BITE + 0.47)
    for k in range(14):
        place(b, tone(400 + (k * 173) % 500, 0.08, "sine", 0.12, 1000), BITE + 0.55 + k * 0.07)
    place(b, bonk(0.6), UNDER + 0.45)
    place(b, chord([note(67), note(71), note(74), note(79)], 0.8, "pluck", 0.14), UNDER + 0.5)
    bed(b, UNDER + 0.6, END, [67, 71, 74, 71, 72, 76, 79, 76], 0.13, "mallet", 0.13, [43, 48])
    for q in (PIC, PIC + 0.6):
        place(b, tick(0.7), q)
        place(b, tone(2800, 0.4, "sine", 0.07, 5000), q)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
