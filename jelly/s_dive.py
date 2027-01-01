"""HOW DEEP: a jelly with a snorkel sinks: 10 m, 100 m, 1000 m, 10000 m. Fish, a whale, the dark, a lantern fish. At the
very bottom there is a plug on a chain. The sign says do not pull. He pulls. Shape: a descent with a meter, one bad idea."""
from kit3 import *

END = 11.3
SEE, PULL, DRY = 6.4, 8.0, 9.9
META = dict(
    title="What's at the very bottom of the ocean? 🌊 (don't pull it)",
    description="10 meters. 100. 1,000. 10,000. The deeper he goes, the darker it gets. And at the bottom, there's a sign.",
    tags=["jelly", "deep sea", "ocean", "how deep", "whale", "bottom of the ocean", "twist ending", "funny animation", "shorts"])
DEP = [(0, 0), (0.7, 0), (1.7, 10), (2.9, 100), (4.3, 1000), (SEE, 10000)]
FL = 5200                                              # sea floor, world units


def yy(t):
    return key(t, [(0, -60), (0.55, -60), (0.8, 120), (1.7, 800), (2.9, 1900), (4.3, 3300), (SEE, FL - 10)], lambda u: u)


def fish(cv, x, y, s, d, col, t, k=0):
    c = cv.c
    c.save()
    c.translate(x, y + 10 * math.sin(t * 3 + k))
    c.scale(s * d, s)
    w = 14 * math.sin(t * 14 + k)
    c.move_to(-50, 0)
    c.line_to(-100, -36 + w)
    c.line_to(-100, 36 + w)
    c.close_path()
    cv.fill(col)
    cv.ellipse(0, 0, 66, 42)
    cv.fill(col)
    cv.ellipse(0, 12, 46, 22)
    cv.fill("#FFFFFF", 0.35)
    cv.ellipse(36, -8, 12, 13)
    cv.fill("#FFFFFF")
    cv.ellipse(39, -8, 6, 7)
    cv.fill("#1C1326")
    c.restore()


def whale(cv, x, y, s, t, f, d=1):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s * d, s)
    w = 30 * math.sin(t * 2)
    c.move_to(-330, -10)
    c.curve_to(-430, -20, -470, -90 + w, -540, -110 + w)
    c.curve_to(-500, -50 + w, -500, 0 + w, -540, 60 + w)
    c.curve_to(-460, 50 + w, -410, 60, -320, 70)
    c.close_path()
    cv.fill("#3F6FB5")
    cv.ellipse(0, 0, 380, 190)
    cv.fill("#4B82CC")
    c.save()
    cv.ellipse(0, 0, 380, 190)
    c.clip()
    cv.ellipse(70, 150, 360, 120)
    cv.fill("#DCEBFA")
    c.restore()
    c.new_path()
    c.save()
    c.translate(255, -10)
    draw_face(cv, 110, t, **f)
    c.restore()
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    my = yy(t)
    drain = ease(span(t, PULL + 0.35, DRY))
    dk = clamp(my / 3600)
    deep = mix(mix("#38B6EC", "#14507F", clamp(dk * 2)), "#070B22", clamp(dk * 2 - 1))
    top = mix(mix("#7EDCF8", "#1F7AB4", clamp(dk * 2)), "#0B1232", clamp(dk * 2 - 1))
    cam = key(t, [(0, (540, 60, 1.15)), (0.6, (540, 60, 1.15)), (1.0, (540, my + 60, 1.0)), (SEE - 0.8, (540, my + 60, 1.0)), (SEE, (600, FL - 330, 1.0)),
                  (SEE + 0.4, (680, FL - 260, 1.25)), (PULL - 0.1, (680, FL - 260, 1.3)), (PULL + 0.3, (600, FL - 360, 1.0)), (DRY, (560, FL - 420, 0.86)), (END, (560, FL - 400, 0.9))])
    if 1.0 < t < SEE - 0.8:
        cam = (540, my + 60, 1.0)
    cm = Cam(cam[0], cam[1], cam[2], 0, 10 * (PULL + 0.3 < t < DRY) + shake_at(t, [PULL + 0.3], 16), t)
    cv.vgrad(mix(top, "#8FD8FA", drain), mix(deep, "#FFE9C4", drain))
    if dk < 0.5:
        sunbeams(cv, 700, -200, a=0.3 * (1 - dk * 2), t=t)
    c.save()
    cm.apply(c)
    if t < 2.2:                                              # the surface
        c.rectangle(-900, -2400, 3000, 2400)
        cv.fill("#BDEBFF")
        cv.ellipse(850, -520, 90, 90)
        cv.fill("#FFF0A0")
        for k in range(3):
            cv.ellipse(120 + k * 380 + t * 20, -430 - 90 * (k % 2), 120, 36)
            cv.fill("#FFFFFF")
        c.move_to(-900, 14)
        for x in range(-900, 2100, 40):
            c.line_to(x, 14 * math.sin(x * 0.012 + t * 3))
        c.line_to(2100, 60)
        c.line_to(-900, 60)
        cv.fill("#FFFFFF", 0.6)
    for k in range(34):                                      # floating specks give the speed
        y = k * 155 + 60
        cv.ellipse(90 + (k * 367) % 920, y, 5 + k % 4, 5 + k % 4)
        cv.fill("#FFFFFF", 0.3 * (1 - drain))
    if drain < 0.05:
        for k in range(9):                                   # 10 m: a school crosses
            fish(cv, -260 + (t - 0.9) * 720 - (k % 3) * 150, 760 + k * 52, 0.8, 1, ["#FF9A3D", "#FFD23F", "#FF6F91"][k % 3], t, k)
        whale(cv, 1500 - (t - 1.7) * 620, 1960 + 260, 1.0, t, dict(mouth="smile", look=(0.5, -0.6)), -1)
        for k in range(5):                                   # dark: only eyes
            if t > 3.1:
                ex, ey = 130 + (k * 397) % 840, 2750 + k * 210
                bl = ((t + k * 0.5) % 1.1) < 0.1
                for s in (-1, 1):
                    cv.ellipse(ex + s * 24, ey, 17, 2 if bl else 19)
                    cv.fill("#FFF6B0")
                    if not bl:
                        cv.ellipse(ex + s * 24 + clamp((540 - ex) / 60, -6, 6), ey, 7, 10)
                        cv.fill("#1C1326")
        lx = key(t, [(4.1, 1300), (4.8, 820), (5.4, 820), (6.0, 1400)])      # lantern fish, polite
        if 4.1 < t < 6.0:
            ly = my + 60
            c.set_source(cv.rgrad(lx - 150, ly - 120, 330, "#FFF6B0", "#FFF6B0", 0.6, 0))
            c.rectangle(lx - 500, ly - 460, 700, 700)
            c.fill()
            fish(cv, lx, ly, 1.9, -1, "#6B4A8C", t)
            c.move_to(lx - 40, ly - 70)
            c.curve_to(lx - 60, ly - 190, lx - 130, ly - 190, lx - 150, ly - 120)
            cv.stroke("#6B4A8C", 9)
            cv.ellipse(lx - 150, ly - 112, 24, 24)
            cv.fill("#FFF6B0")
    # the floor
    c.rectangle(-1500, FL, 4500, 1600)
    cv.fill(mix("#3A3560", "#EBCB92", drain))
    for k in range(14):
        cv.ellipse(-700 + k * 190, FL + 8, 130, 34)
        cv.fill(mix("#443E6E", "#F4D9A6", drain))
    for k in range(6):
        x = [-160, 30, 190, 1010, 1160, 1330][k]
        c.move_to(x, FL)
        sw = 30 * math.sin(t * 2 + k) * (1 - drain)
        c.curve_to(x - 30, FL - 110, x + 40 + sw, FL - 170, x + sw + 90 * drain, FL - 260 + 190 * drain)
        cv.stroke(mix("#2F7D6B", "#4FA86A", drain), 24)
    if t > SEE - 1.2:
        PXX = 800
        if drain < 1:                                        # a glow round the plug
            c.set_source(cv.rgrad(PXX - 60, FL - 120, 620, "#9FE8FF", "#9FE8FF", 0.45 * (1 - drain), 0))
            c.rectangle(PXX - 700, FL - 760, 1400, 1300)
            c.fill()
        cv.ellipse(PXX, FL + 40, 118, 34)
        cv.fill("#8D97AE")
        cv.ellipse(PXX, FL + 36, 94, 24)
        cv.fill("#0A0A18")
        up = 190 * ease(span(t, PULL, PULL + 0.3))
        ppx, ppy = PXX - up * 0.5, FL + 30 - up
        cv.ellipse(ppx, ppy, 88, 26)
        cv.fill("#2A2D3E")
        cv.ellipse(ppx, ppy - 14, 78, 20)
        cv.fill("#4A5068")
        hx, hy = (PXX - 110, FL - 120) if t < PULL else (ppx - 110, ppy - 90)
        for q in range(9):
            u = q / 8
            cv.ellipse(lerp(ppx, hx, u), lerp(ppy - 20, hy, u) + 26 * math.sin(u * math.pi) * (t < PULL), 11, 8)
            cv.stroke("#E8EDF7", 6)
        c.save()                                             # the sign
        c.translate(952, FL)
        c.rotate(0.05)
        c.rectangle(-9, -250, 18, 250)
        cv.fill("#8A5A35")
        cv.rrect(-128, -350, 256, 150, 12)
        cv.fill("#FFE9B0")
        words(cv, "DO NOT", 0, -304, 50, "#E2374A")
        words(cv, "PULL", 0, -246, 58, "#E2374A")
        c.restore()
        if PULL + 0.25 < t < DRY + 0.1:                      # the drain
            for q in range(7):
                v = (t * 1.9 + q / 7) % 1
                w = lerp(520, 70, v)
                cv.ellipse(PXX + 20 * math.sin(t * 20 + q), lerp(FL - 620, FL + 20, v), w, w * 0.2)
                cv.stroke("#DFF7FF", 12, 0.7 * (1 - drain * 0.8))
            for k in range(7):
                v = clamp((t - PULL - 0.5 - k * 0.12) / 0.6)
                if 0 < v < 1:
                    a = v * 9 + k
                    r = 560 * (1 - v)
                    fish(cv, PXX + math.cos(a) * r, lerp(FL - 640, FL, v), 0.9 * (1 - v * 0.6), 1 if math.sin(a) < 0 else -1, ["#FF9A3D", "#FFD23F", "#FF6F91"][k % 3], t, k)
        if t > DRY - 0.5:                                    # everyone is left standing in it
            u = back(span(t, DRY - 0.5, DRY + 0.05))
            whale(cv, 690, lerp(FL - 1700, FL - 560, u) + 390, 0.9, t, dict(mouth="flat", look=(-0.2, 0.9), squint=0.45, brows=0.9), -1)
    # him
    x = key(t, [(0, 540), (SEE - 0.6, 540), (SEE, 480), (PULL - 0.5, 480), (PULL - 0.2, 560), (PULL, 590), (PULL + 0.3, 470), (DRY - 0.4, 430), (DRY - 0.05, 170)])
    y, rot, sq = my, 0.0, 1.0
    f = dict(mouth="grin", look=(0, 0.6))
    if t < 0.8:
        sq = 1 + 0.15 * math.sin(t * 9)
        y = my + 20 * math.sin(t * 5)
    elif t < SEE:
        rot = 0.12 * math.sin(t * 2.4)
        sq = 1.06
        f = dict(mouth="grin", look=(-1, 0)) if t < 1.9 else dict(mouth="o", wide=0.8, open_=0.3, look=(0.7, 0.3)) if t < 3.1 else \
            dict(mouth="flat", wide=0.8, look=(math.sin(t * 5), 0), brows=-0.8, sweat=0.7) if t < 4.5 else dict(mouth="smile", look=(1, 0)) if t < 5.7 else dict(mouth="o", look=(0.3, 1), wide=0.6, open_=0.2)
    elif t < PULL:
        u = t - SEE
        f = dict(mouth="o", wide=0.8, open_=0.3, look=(1, -0.6)) if u < 0.7 else dict(mouth="flat", look=(-0.1, 0), squint=0.4) if u < 1.1 else dict(mouth="grin", look=(1, 0.3), brows=0.6)
    elif t < DRY:
        f = dict(mouth="o", wide=1.0, open_=1.0, brows=-0.9, look=(1, 0.3))
        rot = 0.1 * math.sin(t * 30)
    else:
        f = dict(mouth="sad", wide=0.5, look=(1, -0.8), brows=-0.8, sweat=1.0) if t < DRY + 0.7 else dict(mouth="grin", wide=0.3, look=(0, 0), brows=-0.7, sweat=1.0)
    R = 112
    jelly2(cv, x, y, R, GREEN, t, squash=sq, rot=rot, wob=0.4, face=f, ground=FL if t > SEE else None)
    c.save()                                                 # snorkel, beside the face
    c.translate(x, y)
    c.rotate(rot)
    c.move_to(-R * 1.02, -R * 0.55)
    c.curve_to(-R * 1.5, -R * 0.6, -R * 1.35, -R * 1.6, -R * 1.35, -R * 2.5)
    cv.stroke("#FF8A3D", 20)
    c.move_to(-R * 1.35, -R * 2.15)
    c.line_to(-R * 1.35, -R * 2.5)
    cv.stroke("#FFFFFF", 20)
    c.restore()
    if 0.8 < t < SEE + 1:
        for k in range(7):
            v = (t * 0.9 + k / 7) % 1
            cv.ellipse(x - 150 + 26 * math.sin(k * 2 + t * 4), y - 290 - v * 480, 8 + 12 * v, 8 + 12 * v)
            cv.stroke("#FFFFFF", 5, 0.7 * (1 - v))
    c.restore()
    if 3.0 < t < SEE + 0.3:                                  # darkness round him
        a = 0.75 * ease(span(t, 3.0, 4.0)) * (1 - ease(span(t, SEE - 0.5, SEE + 0.3)))
        c.set_source(cv.rgrad(W / 2, 900, 950, "#04061A", "#04061A", 0, a))
        c.paint()
    vignette(cv, 0.25)
    headline(cv, t, [(0, "HOW DEEP IS IT?", "#FFFFFF"), (1.9, "WOW", "#FFD23F"), (3.1, "WHO'S THERE?", "#FF8A95"), (4.5, "OH. THANKS!", "#FFF6B0"), (SEE, "THE BOTTOM", "#FFFFFF"),
                     (SEE + 1.05, "DON'T. DO. IT.", "#FF8A95"), (PULL + 0.2, "HE DID IT", "#FFD23F"), (DRY + 0.1, "...SORRY", "#FFFFFF")])
    if t < SEE + 1:
        d = key(t, [(a, math.log10(v + 1)) for a, v in DEP], lambda u: u)
        m = int(round(10 ** d - 1))
        m = m if m < 100 else m // 10 * 10
        cv.text(f"{m:,} m", W / 2, 290, 84, fill="#9FF0FF")
    return cv


def sound(path):
    b = new_buf(END)
    n = len(b)
    b[:int(0.8 * SR)] += noise(int(0.8 * SR), 30, 1) * 0.15
    place(b, noise(int(0.6 * SR), 5, 2) * env(int(0.6 * SR), 0.003, 0.2) * 0.5, 0.75)
    bed(b, 0.9, 3.0, [72, 76, 79, 76, 74, 77, 81, 77], 0.17, "mallet", 0.1, [48, 53])
    for k in range(22):
        place(b, tone(500 + (k * 173) % 500, 0.08, "sine", 0.08, 1100), 0.95 + k * 0.25)
    nn = int(1.4 * SR)
    place(b, np.sin(2 * np.pi * np.cumsum(150 + 60 * np.sin(np.linspace(0, 5, nn))) / SR) * np.hanning(nn) * 0.3, 1.8)   # whale song
    nn = int(3.6 * SR)
    place(b, np.sin(2 * np.pi * 55 * np.arange(nn) / SR) * np.hanning(nn) * 0.3, 3.0)
    for q in range(4):
        place(b, tone(note([59, 58, 59, 56][q]), 0.5, "bell", 0.1), 3.1 + q * 0.34)
    place(b, chord([note(72), note(76), note(79)], 0.9, "bell", 0.12), 4.6)
    place(b, tone(980, 1.2, "bell", 0.18), 5.5)
    place(b, bonk(0.35), SEE)
    for q in range(5):
        place(b, tone(note(48 + q % 2), 0.16, "pluck", 0.2), SEE + 0.6 + q * 0.19)
    place(b, tone(300, 0.3, "square", 0.05, 500), PULL - 0.1)
    place(b, pop(0.9), PULL + 0.28)
    nn = int((DRY - PULL - 0.3) * SR)
    w = np.linspace(0, 1, nn)
    g = noise(nn, 9, 4) * 0.4 * np.minimum(1, w * 6) * (1 - w) ** 0.4
    place(b, g * (0.65 + 0.35 * np.sin(2 * np.pi * np.cumsum(4 + 12 * w) / SR)), PULL + 0.3)
    bed(b, PULL + 0.4, DRY - 0.3, [60, 64, 67, 70, 72, 70, 67, 64], 0.09, "pluck", 0.13, [36, 37])
    place(b, bonk(0.9), DRY - 0.1)
    place(b, tone(70, 0.5, "sine", 0.5, 40), DRY - 0.1)
    for q in range(6):
        place(b, tone(420 - 40 * q, 0.1, "sine", 0.1, 900 - 90 * q), DRY + 0.05 + q * 0.07)          # last gurgles
    for q, m in enumerate([55, 54, 53, 48]):
        place(b, tone(note(m), 0.4, "pluck", 0.22), DRY + 0.6 + q * 0.24)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
