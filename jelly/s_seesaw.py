"""THE SEESAW: an elephant sits on one end, Mint on the other, high in the air. He calls for weight: a brick, an anvil, a
piano, a car. The elephant does not move. Then a ladybug lands on the very top... and it tips. The elephant flies, and comes
down again: now Mint is the one who shoots off, and he lands on its head. Shape: a balance with a growing pile."""
from kit3 import *

END = 11.0
GY = 1470
PX, L = 560, 430                        # pivot and half length
ADD = [1.2, 2.3, 3.4, 4.5]
BUG, TIP, OFF = 6.4, 7.2, 8.9
META = dict(
    title="Can he lift an elephant? 🐘 (wait for the last one)",
    description="A brick. An anvil. A piano. A car. The elephant still won't move. Then something very small lands on top.",
    tags=["jelly", "elephant", "seesaw", "balance", "physics", "playground", "ladybug", "twist ending", "funny animation", "shorts"])
KG = [60, 260, 760, 2160]


def tilt(t):
    a = 0.30                                              # + = elephant (right) side down
    for q in ADD:
        u = t - q - 0.3
        if u > 0:
            a -= 0.035 * math.exp(-u * 5) * math.cos(u * 26)
    if t > BUG + 0.25:
        a = lerp(0.30, 0.27, span(t, BUG + 0.25, TIP)) + 0.006 * math.sin(t * 40)
    if t > TIP:
        a = lerp(0.27, -0.30, ease(span(t, TIP, TIP + 0.16)))
    if t > OFF:
        a = lerp(-0.30, 0.30, ease(span(t, OFF, OFF + 0.12)))
    return a


def elephant(cv, x, y, s, t, face, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    col, dk = "#9FB0CC", "#7D8FB0"
    for k in (-95, 60):
        cv.rrect(k, -90, 64, 92, 24)
        cv.fill(dk)
    cv.ellipse(0, -190, 200, 160)
    c.set_source(cv.rgrad(-50, -270, 330, "#C3D0E6", col, 1, 1))
    c.fill()
    cv.ellipse(-130, -265, 120, 112)
    c.set_source(cv.rgrad(-160, -320, 220, "#CAD6EA", col, 1, 1))
    c.fill()
    fl = 0.1 * math.sin(t * 5)
    c.save()
    c.translate(-50, -280)
    c.rotate(fl)
    cv.ellipse(46, 10, 84, 100)
    cv.fill(dk)
    cv.ellipse(46, 14, 58, 74)
    cv.fill("#F2B8C6")
    c.restore()
    c.move_to(-215, -240)                                 # trunk
    c.curve_to(-290, -210, -285, -110, -240 + 12 * math.sin(t * 3), -84)
    cv.stroke(col, 52)
    c.save()
    c.translate(-152, -285)
    draw_face(cv, 105, t, **face)
    c.restore()
    c.restore()


def thing(cv, k, x, y, a=0.0, t=0.0):
    """0 brick, 1 anvil, 2 piano, 3 car; base centre at (x, y). Heights: 70, 110, 190, 190."""
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(a)
    if k == 0:
        cv.rrect(-85, -70, 170, 70, 8)
        cv.fill("#D2603F")
        for q in (-28, 28):
            c.move_to(q, -70)
            c.line_to(q, 0)
            cv.stroke("#F0A285", 6)
        c.move_to(-85, -35)
        c.line_to(85, -35)
        cv.stroke("#F0A285", 6)
    elif k == 1:
        c.move_to(-120, -110)
        c.line_to(95, -110)
        c.line_to(95, -74)
        c.line_to(40, -62)
        c.line_to(34, -34)
        c.line_to(80, 0)
        c.line_to(-80, 0)
        c.line_to(-34, -34)
        c.line_to(-40, -62)
        c.curve_to(-80, -66, -110, -80, -120, -110)
        cv.fill("#4A5068")
        c.move_to(-100, -104)
        c.line_to(88, -104)
        cv.stroke("#8C95B2", 10)
    elif k == 2:
        cv.rrect(-130, -190, 260, 190, 14)
        cv.fill("#3A2436")
        cv.rrect(-142, -98, 284, 30, 8)
        cv.fill("#5A3A52")
        for q in range(12):
            cv.rrect(-132 + q * 22, -96, 19, 24, 3)
            cv.fill("#FFFFFF")
        cv.rrect(-60, -170, 120, 50, 6)
        cv.fill("#FFF3D0")
    else:
        cv.rrect(-190, -118, 380, 84, 34)
        cv.fill("#FFC93C")
        c.move_to(-110, -112)
        c.curve_to(-90, -190, -60, -194, 0, -194)
        c.curve_to(70, -194, 90, -170, 120, -112)
        c.close_path()
        cv.fill("#FFC93C")
        c.move_to(-88, -116)
        c.curve_to(-74, -172, -50, -176, -8, -176)
        c.line_to(-8, -116)
        c.close_path()
        c.move_to(8, -116)
        c.line_to(8, -176)
        c.curve_to(60, -176, 74, -160, 94, -116)
        c.close_path()
        cv.fill("#BFE9FF")
        for q in (-105, 105):
            cv.ellipse(q, -34, 44, 36)
            cv.fill("#2A2D3E")
            cv.ellipse(q, -34, 18, 15)
            cv.fill("#C9CED8")
        cv.ellipse(178, -84, 12, 15)
        cv.fill("#FFFFFF")
    c.restore()


def bug(cv, x, y, s, t, fly):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if fly:
        for sd in (-1, 1):
            c.save()
            c.rotate(sd * (0.7 + 0.5 * math.sin(t * 70)))
            cv.ellipse(0, -46, 14, 40)
            cv.fill("#FFFFFF", 0.7)
            c.restore()
    cv.ellipse(24, -16, 15, 15)
    cv.fill("#1C1326")
    cv.ellipse(29, -20, 6, 7)
    cv.fill("#FFFFFF")
    cv.ellipse(0, -18, 30, 23)
    cv.fill("#FF3E4E")
    for q in ((-12, -24), (6, -28), (-2, -10), (12, -14)):
        cv.ellipse(*q, 5, 5)
        cv.fill("#1C1326")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    a = tilt(t)
    flyH = 0.0
    if t > TIP + 0.1:
        u = span(t, TIP + 0.1, OFF)
        flyH = 1150 * 4 * u * (1 - u) * 0.9
    cam = key(t, [(0, (600, GY - 380, 1.0)), (ADD[1], (590, GY - 420, 1.02)), (ADD[3], (540, GY - 560, 0.86)), (BUG - 0.4, (520, GY - 590, 0.86)),
                  (BUG + 0.1, (330, GY - 960, 1.5)), (TIP - 0.05, (330, GY - 960, 1.5)), (TIP + 0.2, (560, GY - 640, 0.78)), (OFF - 0.1, (560, GY - 660, 0.76)),
                  (OFF + 0.35, (560, GY - 760, 0.72)), (OFF + 1.0, (620, GY - 480, 0.95)), (END, (640, GY - 420, 1.05))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [q + 0.3 for q in ADD] + [TIP + 0.14, OFF], 18), t)
    cv.vgrad("#7FD0F8", "#FFF3D2")
    sunbeams(cv, 960, -100, a=0.18, t=t)
    c.save()
    cm.apply(c, 0.5)
    for k in range(-3, 10):
        cv.ellipse(k * 300, GY - 40, 230, 260 + 80 * (k % 3))
        cv.fill(["#9ADB8A", "#7FCB76"][k % 2])
    for k in range(5):
        x = (k * 420 + t * 20) % 2000 - 400
        cv.ellipse(x, GY - 1050 - 120 * (k % 2), 130, 40)
        cv.ellipse(x + 40, GY - 1080 - 120 * (k % 2), 70, 44)
        cv.fill("#FFFFFF", 0.85)
    c.restore()
    c.save()
    cm.apply(c)
    c.rectangle(-2000, GY, 5200, 1500)
    cv.fill("#F3CF93")
    c.rectangle(-2000, GY, 5200, 20)
    cv.fill("#7CC66E")
    for k in range(-12, 24):
        cv.ellipse(k * 150, GY + 120 + 70 * (k % 4), 18, 7)
        cv.fill("#D9AE6C")
    py = GY - 190
    ends = lambda s, d=0: (PX + s * L * math.cos(a) + d * math.sin(a), py + s * L * math.sin(a) - d * math.cos(a))
    c.move_to(PX - 110, GY)
    c.line_to(PX - 20, py)
    c.line_to(PX + 20, py)
    c.line_to(PX + 110, GY)
    c.close_path()
    cv.fill("#E2574C")
    # elephant
    on = t < TIP + 0.1 or t >= OFF
    ex, ey = ends(0.78, 22)
    ef = dict(mouth="smile", look=(-1, -0.2), squint=0.4)
    er = a
    if t > BUG + 0.2:
        ef = dict(mouth="flat", look=(-1, -0.8), wide=0.3)
    if t >= TIP:
        ef = dict(mouth="o", wide=1.0, open_=1.0, brows=-0.8, look=(0, 1))
    if not on:
        ex0, ey0 = PX + 0.78 * L * 0.95, GY - 340
        ey, ex = ey0 - flyH, ex0
        er = -TAU * ease(span(t, TIP + 0.1, OFF))
    if t >= OFF:
        ef = dict(mouth="grin", squint=1.0)
    # the pile on Mint's side: each thing lands on the last; Mint on top of it all
    hs = [70, 110, 190, 190]
    bx, by = ends(-0.8, 22)
    top = 0
    launch = max(0.0, t - OFF - 0.04)
    for k, q in enumerate(ADD):
        if t < q:
            break
        u = span(t, q, q + 0.3)
        drop = (1 - u * u) * 900
        px = bx + math.sin(a) * top
        pyy = by - math.cos(a) * top
        rot = a
        if launch > 0:
            vx, vy = -260 + k * 120, -2300 - 150 * k
            px += vx * launch
            pyy += vy * launch + 900 * launch * launch
            rot += launch * (4 + k) * (1 if k % 2 else -1)
        thing(cv, k, px, pyy - drop, rot, t)
        if u < 1:
            top += hs[k] * 0
        else:
            top += hs[k]
    lift = 0
    for k, q in enumerate(ADD):                           # he hops up as each one arrives
        if q - 0.1 <= t < q + 0.45:
            lift = 260 * math.sin(span(t, q - 0.1, q + 0.45) * math.pi) + hs[k] * (1 if t < q + 0.3 else 0) * span(t, q, q + 0.3)
    mx, my = bx + math.sin(a) * top, by - math.cos(a) * top - lift
    f = dict(mouth="grin", look=(1, 0.4))
    n = sum(1 for q in ADD if t >= q + 0.3)
    if n >= 1:
        f = [dict(mouth="smile", look=(1, 0.5)), dict(mouth="flat", look=(1, 0.6), brows=0.5), dict(mouth="flat", look=(1, 0.7), brows=0.9, squint=0.3),
             dict(mouth="sad", look=(1, 0.8), brows=-0.7, sweat=0.8)][n - 1]
    mr = a * 0.5
    if t > BUG - 0.5:
        f = dict(mouth="o", wide=0.7, open_=0.2, look=(0.2, -1))
    if t > TIP:
        f = dict(mouth="grin", squint=0.8) if t < OFF - 0.5 else dict(mouth="o", wide=1.0, open_=0.8, look=(1, -1), brows=-0.8)
    if launch > 0:
        u = clamp(launch / 1.15)
        mx = lerp(mx, ex - 110, u)
        my = lerp(my, ey - 335, u) - 1250 * 4 * u * (1 - u)
        mr = TAU * 2 * u
        f = dict(mouth="o", wide=1.0, open_=1.2, brows=-0.9)
        if u == 1:
            k = launch - 1.15
            my -= 60 * abs(math.sin(k * 9)) * math.exp(-k * 1.5)
            f = dict(mouth="grin", squint=0.9)
    # plank in front
    c.save()
    c.translate(PX, py)
    c.rotate(a)
    cv.rrect(-L - 30, -22, 2 * L + 60, 40, 18)
    cv.fill("#3F8FE0")
    cv.rrect(-L - 30, -22, 2 * L + 60, 12, 6)
    cv.fill("#7DBBF5")
    c.restore()
    cv.ellipse(PX, py, 24, 24)
    cv.fill("#FFD23F")
    elephant(cv, ex, ey, 0.92, t, ef, er)
    jelly2(cv, mx, my, 96, GREEN, t, rot=mr, wob=0.35, face=f)
    if t >= BUG - 1.0:
        u = span(t, BUG - 1.0, BUG)
        tx, tyy = mx + 4, my - 200
        lx = lerp(900, tx, ease(u)) + 40 * math.sin(t * 9) * (1 - u)
        ly = lerp(my - 700, tyy, ease(u))
        if launch > 0.02:
            lx, ly = bx + 30 + 60 * math.sin(t * 5), by - 760 + 20 * math.sin(t * 9)
        bug(cv, lx, ly, 1.0, t, u < 1 or launch > 0.02)
    if OFF <= t < OFF + 0.4 or TIP + 0.1 <= t < TIP + 0.5:
        q = OFF if t >= OFF else TIP + 0.1
        u = (t - q) / 0.4
        for k in range(8):
            cv.ellipse((ex if q == OFF else bx) + (k - 3.5) * 70 * (1 + u), GY - 20 - 60 * u * (k % 3), 40 * (1 - u) + 1, 30 * (1 - u) + 1)
            cv.fill("#FFF3D2", 0.8 * (1 - u))
    c.restore()
    vignette(cv, 0.2)
    kg = ([30] + [30 + v for v in KG])[n]
    headline(cv, t, [(0, "LIFT THE ELEPHANT", "#FFFFFF"), (ADD[0], "+ A BRICK", "#FFB49A"), (ADD[1], "+ AN ANVIL", "#C6D0EE"), (ADD[2], "+ A PIANO", "#FFF3D0"),
                     (ADD[3], "+ A CAR!", "#FFD23F"), (ADD[3] + 1.0, "STILL NO...", "#FF8A95"), (BUG, "+ 1 LADYBUG", "#FF8A95"), (TIP, "YEEES!", "#7BE08F"),
                     (OFF, "OH NO", "#FF8A95"), (OFF + 1.2, "AGAIN!", "#FFD23F")], 86, 150)
    if t < BUG - 0.2:
        cv.text(f"{kg} kg  vs  3000 kg", W / 2, 265, 62, fill="#FFFFFF")
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, BUG - 0.9, [48, None, 55, None, 52, None, 55, None], 0.16, "pluck", 0.12, [36, 31])
    place(b, tone(note(72), 0.3, "mallet", 0.14), 0.05)
    for k, q in enumerate(ADD):
        place(b, tone(1200, 0.3, "sine", 0.12, 380), q)
        place(b, bonk(0.5 + 0.12 * k), q + 0.3)
        place(b, tone(90 - 8 * k, 0.4, "sine", 0.35, 50), q + 0.3)
        place(b, tone(260, 0.3, "square", 0.035, 210), q + 0.4)        # creak
    for m in (43, 47, 50, 55, 59):
        place(b, tone(note(m), 0.9, "pluck", 0.16), ADD[2] + 0.3)       # the piano lands
    place(b, tone(440, 0.22, "square", 0.08), ADD[3] + 0.42)
    place(b, tone(440, 0.3, "square", 0.08), ADD[3] + 0.68)             # car horn
    nn = int(1.0 * SR)
    place(b, np.sin(2 * np.pi * 210 * np.arange(nn) / SR + 6 * np.sin(np.arange(nn) / SR * 40)) * np.hanning(nn) * 0.12, BUG - 1.0)
    place(b, tone(note(96), 0.5, "bell", 0.2), BUG)
    for q in range(6):
        place(b, tone(180 + q * 14, 0.14, "square", 0.04, 160), BUG + 0.25 + q * 0.11)
    place(b, whoosh(0.6, 0.5), TIP)
    place(b, tone(260, 1.2, "sine", 0.2, 1000), TIP + 0.1)
    place(b, chord([note(67), note(71), note(74), note(79)], 0.8, "bell", 0.1), TIP + 0.05)
    nn = int(0.5 * SR)
    place(b, np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(330, 620, nn)) / SR)) * np.hanning(nn) * 0.09, TIP + 0.35)   # trumpet
    place(b, tone(1000, 0.5, "sine", 0.15, 300), OFF - 0.5)
    place(b, bonk(0.9), OFF)
    place(b, tone(60, 0.5, "sine", 0.5, 38), OFF)
    place(b, tone(300, 0.6, "sine", 0.2, 1700), OFF + 0.06)
    place(b, tone(1700, 0.5, "sine", 0.14, 400), OFF + 0.68)
    place(b, boing(0.4), OFF + 1.19)
    bed(b, OFF + 0.3, END, [67, 71, 74, 79, 76, 74, 71, 74], 0.12, "mallet", 0.11, [43])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
