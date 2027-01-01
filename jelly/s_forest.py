"""THE STRANGE FOREST: Mint walks through a lovely forest. Round trees. Red boulders. A white rock with a sun in it. Warm rain
that smells of lemon. A huge silver thing falls from the sky... the camera goes up: it is a salad. Shape: a zoom that changes what
everything was."""
from kit3 import *

END = 10.8
GY = 1420
RAIN, FORK, ZOOM, SEEN = 4.6, 6.0, 7.1, 8.7
META = dict(
    title="Something is wrong with this forest 🌳 (zoom out)",
    description="Round trees. Red boulders. Rain that smells like lemon. Can you guess where he is before the camera goes up?",
    tags=["jelly", "zoom out", "illusion", "guess where", "forest", "optical illusion", "plot twist", "unexpected", "funny animation", "shorts"])


def broccoli(cv, x, y, s, t=0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx in (-46, 46):
        c.move_to(0, -90)
        c.curve_to(dx * 0.4, -150, dx, -180, dx * 1.5, -230)
        cv.stroke("#A8D67A", 40)
    c.move_to(-40, 10)
    c.curve_to(-34, -80, -40, -150, -60, -240)
    c.line_to(60, -240)
    c.curve_to(40, -150, 34, -80, 40, 10)
    c.close_path()
    cv.fill("#B9E28A")
    for k in range(17):
        a = k * 2.39996
        r = 20 + 31 * math.sqrt(k)
        cv.ellipse(math.cos(a) * r, -330 + math.sin(a) * r * 0.78, 52, 48)
        cv.fill(["#3E9A4A", "#4BAE57", "#358A41"][k % 3])
    for k in range(20):
        a = k * 2.39996 + 1
        r = 29 * math.sqrt(k)
        cv.ellipse(math.cos(a) * r, -345 + math.sin(a) * r * 0.75, 11, 10)
        cv.fill("#7FD07A", 0.8)
    c.restore()


def tomato(cv, x, y, r):
    cv.ellipse(x, y - r * 0.85, r, r * 0.9)
    cv.c.set_source(cv.rgrad(x - r * 0.3, y - r * 1.2, r * 1.5, "#FF8A74", "#E0352F", 1, 1))
    cv.c.fill()
    cv.ellipse(x - r * 0.35, y - r * 1.25, r * 0.2, r * 0.13)
    cv.fill("#FFFFFF", 0.75)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.62
        cv.c.move_to(x, y - r * 1.72)
        cv.c.line_to(x + math.cos(a) * r * 0.52, y - r * 1.68 - math.sin(a) * r * 0.2 - r * 0.05)
        cv.stroke("#3E9A4A", r * 0.11)


def egg(cv, x, y, s, top=False):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    cv.ellipse(0, -78, 130, 96)
    cv.fill("#FFFFFF")
    cv.ellipse(0, -72, 128, 88)
    cv.fill("#F4F1EA")
    cv.ellipse(4, -80, 62, 54)
    c.set_source(cv.rgrad(-10, -100, 90, "#FFE27A", "#FFB52E", 1, 1))
    c.fill()
    c.restore()


def cucumber(cv, x, y, s):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    cv.ellipse(0, 0, 170, 44)
    cv.fill("#2F8A45")
    cv.ellipse(0, -7, 158, 37)
    cv.fill("#CFF0A8")
    for k in range(9):
        a = k * TAU / 9
        cv.ellipse(math.cos(a) * 78, -7 + math.sin(a) * 18, 15, 6)
        cv.fill("#F7FFE0")
    c.restore()


def leaf(cv, x, y, s, k):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s * (1 if k % 2 else -1), s)
    c.move_to(-260, 40)
    for q in range(9):
        c.curve_to(-250 + q * 60, -50 - 30 * (q % 2), -215 + q * 60, -60 - 20 * (q % 3), -200 + q * 58, -14)
    c.line_to(300, 70)
    c.line_to(-260, 70)
    c.close_path()
    cv.fill(["#8FD66B", "#A3E07C", "#7CC95C"][k % 3])
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    mx = key(t, [(0, 200), (RAIN, 2250), (FORK, 2560), (END, 2560)], lambda u: u)
    u = ease(span(t, ZOOM, SEEN))
    if u < 0.52:                                             # side view
        v = u / 0.52
        z = lerp(1.0, 0.3, v)
        k0 = key(t, [(0, 0.0), (RAIN, 1.0), (ZOOM, 1.0)])
        cv.vgrad(mix("#8FE0F2", "#FFF0D8", v), mix("#F1FFD8", "#FFF6E6", v))
        sunbeams(cv, 800, -100, a=0.22 * (1 - v), t=t)
        cx = mx + 60
        c.save()
        c.translate(W / 2 + shake_at(t, [FORK + 0.3], 26, 0.5) * math.sin(t * 60), lerp(1180, 1300, v))
        c.scale(z, z)
        c.translate(-cx, -(GY - 240))
        c.save()
        c.translate(cx * 0.45, 0)
        for k in range(-4, 22):                              # far woods
            broccoli(cv, k * 210, GY - 40, 0.62 + 0.14 * (k % 3))
            if k % 2:
                c.rectangle(0, 0, 0, 0)
        c.restore()
        c.rectangle(cx - 4000, GY - 420, 8000, 420)
        cv.fill("#EAFFD0", 0.35)
        c.rectangle(cx - 6000, GY, 12000, 3000)
        cv.fill("#8FD66B")
        for k in range(-8, 24):
            leaf(cv, k * 230, GY + 20, 1.0, k)
        for x, kind, s in ((-500, 0, 1.5), (-120, 0, 1.25), (330, 0, 1.35), (700, 1, 130), (980, 0, 1.6), (1330, 2, 1.35), (1650, 1, 95), (1830, 1, 150), (2110, 0, 1.3), (2300, 3, 1.0), (2960, 0, 1.55), (3330, 1, 170), (3650, 2, 1.5), (4050, 0, 1.4)):
            if kind == 0:
                broccoli(cv, x, GY + 16, s)
            elif kind == 1:
                tomato(cv, x, GY + 24, s)
            elif kind == 2:
                egg(cv, x, GY + 34, s)
            else:
                cucumber(cv, x + 260, GY + 46, 1.5)
        # Mint
        walk = t < RAIN or RAIN + 0.9 < t < FORK - 0.3
        hop = 44 * abs(math.sin(t * 9)) if walk else 0
        f = dict(mouth="smile", look=(1, -0.3))
        if 1.3 < t < 2.1:
            f = dict(mouth="o", wide=0.6, open_=0.3, look=(0.2, -1))
        elif 2.5 < t < 3.3:
            f = dict(mouth="grin", look=(0.7, 0))
        elif 3.7 < t < RAIN:
            f = dict(mouth="flat", look=(1, -0.5), brows=0.5)
        if RAIN <= t < RAIN + 0.9:
            f = dict(mouth="flat", look=(0, -1), wide=0.5) if t < RAIN + 0.45 else dict(mouth="sour", squint=0.9)
        elif RAIN + 0.9 <= t < FORK - 0.3:
            f = dict(mouth="flat", look=(0.8 * math.sin(t * 7), -0.4), wide=0.6, brows=-0.4)
        elif t >= FORK - 0.3:
            f = dict(mouth="o", wide=1.0, open_=1.0, look=(0.8, -1), brows=-0.9)
        y = GY + 60 - hop
        if t >= FORK + 0.3:
            y -= 120 * math.sin(span(t, FORK + 0.3, FORK + 0.65) * math.pi)
        jelly2(cv, mx, y, 112, GREEN, t, wob=0.3, face=f, ground=GY + 60)
        if RAIN - 0.2 <= t < FORK + 0.2:                     # dressing
            for k in range(26):
                w = (t * 1.5 + k * 0.173) % 1
                x = cx - 620 + (k * 251) % 1240
                yy = GY - 1250 + w * 1330
                cv.ellipse(x, yy, 15, 24)
                cv.fill(["#FFE25A", "#F4C93A"][k % 2], 0.9)
                cv.ellipse(x - 4, yy - 6, 4, 7)
                cv.fill("#FFFFFF", 0.8)
        if t >= FORK:                                        # four silver towers
            d = span(t, FORK, FORK + 0.3)
            yy = lerp(-1900, 0, d * d)
            for k in range(4):
                x = mx + 250 + k * 130
                cv.rrect(x - 30, GY - 1000 + yy, 60, 1040, 26)
                c.set_source(cv.rgrad(x - 14, GY - 500 + yy, 600, "#FFFFFF", "#AEB9CF", 1, 1))
                c.fill()
            cv.rrect(mx + 220, GY - 1400 + yy, 450, 440, 120)
            c.set_source(cv.rgrad(mx + 380, GY - 1260 + yy, 420, "#FFFFFF", "#AEB9CF", 1, 1))
            c.fill()
            c.rectangle(mx + 400, GY - 4200 + yy, 90, 2860)
            cv.fill("#C4CDDF")
        c.restore()
        if v > 0.55:
            c.rectangle(0, 0, W, H)
            cv.fill("#FFF6E6", ease((v - 0.55) / 0.45))
    else:                                                    # from above: the table
        v = (u - 0.52) / 0.48
        z = lerp(2.4, 1.0, ease(v)) * (1 + 0.05 * span(t, SEEN, END))
        cv.vgrad("#F7D9B0", "#EBC08E")
        c.save()
        c.translate(W / 2, 1040)
        c.scale(z, z)
        for k in range(-6, 7):                               # checked cloth
            for j in range(-8, 9):
                if (k + j) % 2 == 0:
                    c.rectangle(k * 150, j * 150, 150, 150)
                    cv.fill("#FF8F8F", 0.75)
                else:
                    c.rectangle(k * 150, j * 150, 150, 150)
                    cv.fill("#FFFFFF", 0.9)
        cv.ellipse(10, 22, 424, 424)
        cv.fill("#7A4A32", 0.28)
        cv.ellipse(0, 0, 420, 420)
        cv.fill("#FFFFFF")
        cv.ellipse(0, 0, 350, 350)
        cv.fill("#E4ECF7")
        for k in range(15):
            a = k * 2.39996
            r = 66 * math.sqrt(k)
            c.save()
            c.translate(math.cos(a) * r, math.sin(a) * r)
            c.rotate(a)
            leaf(cv, 0, 0, 0.52, k)
            c.restore()
        for k in range(8):
            a = k * TAU / 8 + 0.2
            broccoli(cv, math.cos(a) * 250, math.sin(a) * 250 + 90, 0.34)
        for k in range(6):
            a = k * TAU / 6 + 0.6
            tomato(cv, math.cos(a) * 165, math.sin(a) * 165 + 40, 44)
        egg(cv, -130, 70, 0.55)
        egg(cv, 150, -90, 0.5)
        cucumber(cv, 10, 190, 0.5)
        cucumber(cv, -150, -130, 0.45)
        f = dict(mouth="o", wide=1.0, open_=0.8, look=(0.6, -0.8), brows=-0.8) if t < SEEN + 0.5 else dict(mouth="flat", wide=0.8, look=(0, 0)) if t < SEEN + 1.0 else dict(mouth="sad", wide=0.5, look=(0.6, -1), brows=-0.8, sweat=1.0)
        jelly2(cv, 0, 64, 60, GREEN, t, wob=0.35, squash=1 + 0.04 * math.sin(t * 20), face=f)
        # fork, held by a big jelly at the top
        fy = key(t, [(0, 0), (SEEN + 0.3, 0), (SEEN + 0.7, -170), (SEEN + 1.2, -170), (END, -20)])
        c.save()
        c.translate(120, -20 + fy)
        c.rotate(0.35)
        for k in range(4):
            cv.rrect(-46 + k * 26, -120, 12, 130, 6)
            cv.fill("#BCC6DA")
        cv.rrect(-50, -200, 104, 96, 30)
        cv.fill("#CBD4E5")
        c.rectangle(-9, -620, 24, 430)
        cv.fill("#BCC6DA")
        c.restore()
        by = lerp(-1250, -560, ease(span(t, SEEN - 0.2, SEEN + 0.35)))
        jelly2(cv, 0, by + 330, 330, PURPLE, t, wob=0.25, face=dict(mouth="grin", look=(0, 1)) if t < SEEN + 1.2 else dict(mouth="o", wide=0.9, open_=0.3, look=(0, 1)))
        c.restore()
        if v < 0.35:
            c.rectangle(0, 0, W, H)
            cv.fill("#FFF6E6", 1 - v / 0.35)
    vignette(cv, 0.2)
    headline(cv, t, [(0, "WHAT A NICE FOREST", "#FFFFFF"), (1.3, "ROUND TREES?", "#C8F58A"), (2.5, "RED ROCKS?", "#FF9C8A"), (3.6, "HMM...", "#FFE27A"), (RAIN, "LEMON RAIN?!", "#FFE25A"), (FORK, "WHAT IS THAT", "#FFFFFF"),
                     (ZOOM + 0.1, "ZOOM OUT", "#FFD23F"), (SEEN + 0.1, "HE'S LUNCH", "#FF8A95")], 86, 150)
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, RAIN, [67, None, 71, None, 74, 71, None, 72, None, 76, 74, None], 0.17, "mallet", 0.1, [43, 48, 50])
    for k in range(6):
        place(b, tone(2400 + 200 * (k % 3), 0.08, "sine", 0.07, 3000), 0.3 + k * 0.62)
        place(b, tone(2700, 0.07, "sine", 0.06, 2200), 0.42 + k * 0.62)
    for k in range(17):
        place(b, tone(190, 0.05, "sine", 0.15, 120), 0.17 + k * 0.35 * (math.pi / 9) / 0.35)
    for q, m in ((1.3, 79), (2.5, 74), (3.6, 70)):
        place(b, tone(note(m), 0.4, "bell", 0.14), q)
    for k in range(18):
        place(b, tone(500 + (k * 173) % 500, 0.07, "sine", 0.12, 1000), RAIN - 0.1 + k * 0.085)
    bed(b, RAIN + 0.2, FORK, [55, None, 56, None, 55, None, 54, None], 0.14, "pluck", 0.13, [31])
    place(b, tone(1600, 0.35, "sine", 0.16, 300), FORK - 0.05)
    place(b, tone(55, 0.7, "sine", 0.7, 34), FORK + 0.3)
    for k in range(4):
        place(b, tone(2100 + 170 * k, 1.1, "bell", 0.09), FORK + 0.3 + 0.01 * k)
    place(b, whoosh(1.4, 0.5), ZOOM)
    place(b, tone(200, 1.5, "sine", 0.17, 1200), ZOOM)
    place(b, chord([note(60), note(66), note(69), note(75)], 1.0, "bell", 0.11), SEEN)
    for k in range(3):
        place(b, tone(170 - 12 * k, 0.25, "sine", 0.28, 140), SEEN + 0.3 + k * 0.28)       # mmm
    for k in range(8):
        place(b, tone(65, 0.12, "sine", 0.4, 45), SEEN + 1.15 + k * 0.11)
    place(b, tone(900, 0.8, "sine", 0.1, 400), END - 0.8)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
