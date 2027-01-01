"""HOW HIGH: a trampoline. 1 m, 10 m, 1 km, the moon. Each jump goes past something new: a cat on the roof, birds, a plane with
faces in the windows, the moon. On the moon stands another trampoline, and somebody has been jumping towards him. They pass in the
middle and wave. Shape: heights, and a swap."""
from kit3 import *

END = 11.3
# (start, top, end, height in world units, label)
J = [(0.25, 0.65, 1.05, 420, "3 m"), (1.25, 1.85, 2.45, 1350, "30 m"), (2.7, 3.55, 4.4, 3300, "3,000 m"), (4.75, 7.2, 99, 9000, "384,000 km")]
MOON, PASS_, LANDM = 7.2, 9.0, 10.1
GY = 1500
TOP = 9000
META = dict(
    title="How high can he jump? 🚀 (the last one is silly)",
    description="One trampoline. The roof. The birds. An airplane. And then the moon, where somebody is already jumping.",
    tags=["jelly", "trampoline", "how high", "moon", "jump", "satisfying", "funny animation", "space", "wait for it", "shorts"])


def h(t):
    for a, m, e, hh, _ in J[:3]:
        if a <= t < e:
            u = (t - a) / (e - a)
            return hh * 4 * u * (1 - u)
    if t >= 4.75:
        if t < MOON - 0.15:
            u = span(t, 4.75, MOON - 0.15)
            return TOP * (1 - (1 - u) ** 1.7)
        if t < 8.1:
            return TOP
        u = span(t, 8.1, LANDM)
        return TOP * (1 - u ** 1.35)
    return 0.0


def h2(t):
    """the moon jelly goes the other way"""
    if t < 8.1:
        return TOP
    return TOP


def tramp(cv, x, y, dip, s=1.0, flip=1, col="#FF5F6D"):
    c = cv.c
    for k in (-1, 1):
        c.move_to(x + k * 190 * s, y)
        c.line_to(x + k * 210 * s, y + flip * 120 * s)
    cv.stroke("#5B6F9E", 20 * s)
    c.move_to(x - 200 * s, y)
    c.curve_to(x - 90 * s, y + flip * dip, x + 90 * s, y + flip * dip, x + 200 * s, y)
    cv.stroke("#1C1326", 18 * s)
    cv.rrect(x - 235 * s, y - 18 * s, 70 * s, 36 * s, 16 * s)
    cv.fill(col)
    cv.rrect(x + 165 * s, y - 18 * s, 70 * s, 36 * s, 16 * s)
    cv.fill(col)


def scene(t):
    cv = Canvas()
    c = cv.c
    hh = h(t)
    z = key(t, [(0, 1.05), (J[1][0], 1.0), (4.75, 1.0), (5.4, 1.0), (MOON, 1.0), (END, 1.02)])
    fy = GY - 300 - hh                                       # camera follows, in world units
    sky = clamp(hh / 6500)
    cv.vgrad(mix(mix("#4FB4F2", "#2C5FC4", clamp(sky * 2)), "#080A26", clamp(sky * 2 - 1)), mix(mix("#CFF0FF", "#5A9BEA", clamp(sky * 2)), "#1B1650", clamp(sky * 2 - 1)))
    if sky > 0.4:
        for k in range(80):
            cv.ellipse((k * 211) % W, ((k * 337) + hh * 0.15) % H, 2 + k % 4, 2 + k % 4)
            cv.fill("#FFFFFF", (sky - 0.4) * 1.6 * (0.6 + 0.4 * math.sin(t * 3 + k)) if sky < 1 else 0.8)
    hits = [J[0][2], J[1][2], J[2][2], MOON - 0.15, LANDM]
    sh = shake_at(t, hits, 16)
    c.save()
    c.translate(W / 2 + sh * math.sin(t * 60), 1120 + sh * math.cos(t * 50))
    c.scale(z, z)
    c.translate(-540, -fy)
    # ground: garden, house with a cat
    if hh < 2600:
        for k in range(-2, 7):
            cv.ellipse(k * 260, GY + 90, 220, 300 + 70 * (k % 2))
            cv.fill(["#6CC46E", "#7FD07A"][k % 2])
        c.rectangle(-900, GY + 110, 2900, 1500)
        cv.fill("#58B45F")
        for k in range(30):
            cv.ellipse((k * 217) % 1400 - 160, GY + 190 + (k * 71) % 420, 26, 8)
            cv.fill("#4AA352")
        c.rectangle(760, GY - 760, 420, 880)
        cv.fill("#FFE2B0")
        c.move_to(700, GY - 750)
        c.line_to(970, GY - 960)
        c.line_to(1240, GY - 750)
        c.close_path()
        cv.fill("#D9574A")
        for k in range(3):
            cv.rrect(830, GY - 660 + k * 250, 110, 140, 12)
            cv.fill("#8FD3F5")
            cv.rrect(830, GY - 660 + k * 250, 110, 140, 12)
            cv.stroke("#FFFFFF", 12)
        up = 40 * (1.4 < t < 2.4)                            # cat follows him with its eyes
        cv.ellipse(930, GY - 975, 62, 54)
        cv.fill("#FF9A3C")
        cv.ellipse(915, GY - 1050, 50, 44)
        cv.fill("#FF9A3C")
        for k in (-1, 1):
            c.move_to(915 + k * 46, GY - 1070)
            c.line_to(915 + k * 40, GY - 1122)
            c.line_to(915 + k * 10, GY - 1088)
            c.close_path()
            cv.fill("#FF9A3C")
            cv.ellipse(915 + k * 19, GY - 1054, 14, 16)
            cv.fill("#FFFFFF")
            cv.ellipse(915 + k * 19 - 5, GY - 1054 + clamp((GY - 1054 - (GY - hh)) / -60, -6, 6), 7, 9)
            cv.fill("#1C1326")
        c.move_to(980, GY - 970)
        c.curve_to(1060, GY - 960, 1050, GY - 1050 + 20 * math.sin(t * 5), 1090, GY - 1060)
        cv.stroke("#FF9A3C", 22)
    # birds, clouds, a plane
    for k in range(14):
        y = GY - 1300 - k * 330
        x = (k * 389 + t * 40 * (1 + k % 2)) % 1500 - 200
        if k < 11:
            cv.ellipse(x, y, 150, 46)
            cv.ellipse(x + 50, y - 36, 86, 56)
            cv.ellipse(x - 60, y - 22, 66, 42)
            cv.fill("#FFFFFF", 0.9)
    for k in range(5):
        x, y = 180 + k * 170 + 60 * math.sin(t + k), GY - 1660 + 60 * (k % 2)
        w = 26 * math.sin(t * 11 + k)
        c.move_to(x - 44, y - w)
        c.curve_to(x - 20, y - 16, x - 8, y - 6, x, y)
        c.curve_to(x + 8, y - 6, x + 20, y - 16, x + 44, y - w)
        cv.stroke("#1C1326", 9)
    px = 1500 - ((t - 2.7) * 560) if t < 4.75 else 1500 - ((t - 4.75) * 900)
    py = GY - 3650
    c.save()
    c.translate(px, py)
    c.move_to(150, -60)
    c.line_to(330, -210)
    c.line_to(390, -210)
    c.line_to(330, -40)
    c.close_path()
    cv.fill("#FF5F6D")
    cv.rrect(-330, -95, 690, 180, 90)
    cv.fill("#FFFFFF")
    c.rectangle(-300, 30, 620, 22)
    cv.fill("#FF5F6D")
    for k in range(5):
        cv.ellipse(-190 + k * 95, -25, 36, 40)
        cv.fill("#8FD3F5")
        jelly2(cv, -190 + k * 95, 12, 27, [PINK, BLUE, YELLOW, PURPLE, ORANGE][k], t + k, wob=0.1, face=dict(mouth="o", wide=1.0, open_=0.6, look=(0, clamp((py - (GY - hh)) / -100, -1, 1))))
    c.move_to(-20, 60)
    c.line_to(120, 60)
    c.line_to(210, 190)
    c.line_to(130, 190)
    c.close_path()
    cv.fill("#D5DDEE")
    c.restore()
    # satellite on the way
    sx, sy = 260 + 30 * math.sin(t), GY - 6100
    c.save()
    c.translate(sx, sy)
    c.rotate(0.3)
    for k in (-1, 1):
        cv.rrect(k * 130 - 75, -38, 150, 76, 6)
        cv.fill("#3F6FE0")
        for q in range(4):
            c.rectangle(k * 130 - 75 + q * 38, -38, 5, 76)
            cv.fill("#A9C4FF")
    cv.rrect(-46, -56, 92, 112, 14)
    cv.fill("#E8EDF7")
    c.restore()
    # the moon, its floor faces down to us
    my = GY - TOP
    if hh > 5200:
        R = 1500
        cv.ellipse(540, my - 330 - R, R, R)
        cv.fill("#F3EFD8")
        for k in range(9):
            cv.ellipse(-60 + k * 150, my - 420 - (k * 83) % 330 - ((k - 4) * 20) ** 2 / 60, 66, 30)
            cv.fill("#DAD4B4")
        for s in (-1, 1):
            pass
        # earth, small and far, behind
    tramp(cv, 540, GY + 0, 20 + 90 * max([0] + [math.sin(span(t, q - 0.1, q + 0.2) * math.pi) for q in [0.25, J[0][2] + 0.1, J[1][2] + 0.12, J[2][2] + 0.17, LANDM]]), 1.15)
    if hh > 5200 or t > MOON - 0.5:
        tramp(cv, 540, my - 300, 20 + 70 * math.sin(span(t, MOON - 0.2, MOON + 0.05) * math.pi) + 70 * math.sin(span(t, 8.0, 8.2) * math.pi), 1.15, -1, "#B98CFF")
    # him
    vy = (h(t + 0.02) - h(t - 0.02)) / 0.04
    sq = 1 + clamp(abs(vy) / 9000, 0, 0.3)
    y = GY - 6 - hh
    rot = 0.0
    f = dict(mouth="grin", look=(0, -0.6))
    for q in (J[0][2], J[1][2], J[2][2]):
        if q <= t < q + 0.35:
            sq = 1 - 0.35 * math.sin(span(t, q, q + 0.3) * math.pi)
            y += 60 * math.sin(span(t, q, q + 0.3) * math.pi)
            f = dict(mouth="sour", brows=0.8, look=(0, -1))
    if J[1][0] <= t < J[1][2]:
        rot = TAU * span(t, 1.5, 2.2)
    if 3.2 < t < 3.95:
        f = dict(mouth="o", wide=1.0, open_=0.5, look=(1, 0))
    if 5.0 < t < MOON:
        f = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -1)) if t < 6.4 else dict(mouth="grin", look=(0, -1), wide=0.4)
    nx = 540
    if MOON - 0.3 < t < 8.1:                                 # upside down on the moon
        rot = math.pi * ease(span(t, MOON - 0.45, MOON - 0.15))
        y = my - 300 + 6
        f = dict(mouth="grin", look=(-0.3, 0)) if t < MOON + 0.25 else dict(mouth="o", wide=1.0, open_=0.3, look=(-1, 0))
        if t > 7.95:
            sq = 0.75
    if 8.1 <= t:
        rot = math.pi * (1 - ease(span(t, 8.3, 9.4)))
        nx = lerp(540, 380, ease(span(t, 8.1, 8.9))) + 160 * ease(span(t, 9.5, LANDM))
        y = GY - 6 - hh - 300 * (hh / TOP)
        f = dict(mouth="grin", look=(1, 0), wide=0.3)
        if t > LANDM:
            y += 40 * math.sin(span(t, LANDM, LANDM + 0.3) * math.pi)
            sq = 1 - 0.3 * math.sin(span(t, LANDM, LANDM + 0.3) * math.pi)
            f = dict(mouth="grin", look=(-0.2, -1)) if t < LANDM + 0.6 else dict(mouth="grin", squint=1.0)
    if abs(vy) > 2500 and t > 4.75 and t < MOON - 0.2:       # speed lines
        for k in range(8):
            x0 = nx - 190 + k * 54
            c.move_to(x0, y + 40 + 30 * (k % 3))
            c.line_to(x0, y + 260 + 90 * (k % 3))
            cv.stroke("#FFFFFF", 8, 0.5)
    jelly2(cv, nx, y, 118, GREEN, t, squash=sq, rot=rot, wob=0.3, face=f)
    # the moon jelly: waits beside, jumps with him, and they pass each other on the way down
    if MOON - 0.5 < t < 8.15:
        jelly2(cv, 200, my - 312, 92, "#C9B8FF", t, rot=math.pi, wob=0.3, face=dict(mouth="grin", look=(-1, 0), squint=1.0 if int(t * 2.5) % 2 else 0.0))
    elif t >= 8.15:
        v = span(t, 8.15, LANDM + 0.05)
        hh2 = TOP * (1 - v ** 1.35)
        yy = GY - 6 - hh2 - 330 * (hh2 / TOP) - 30 * (1 - v)
        jx = lerp(200, 720, ease(span(t, 8.15, 9.0))) + 40 * ease(span(t, 9.5, LANDM))
        jelly2(cv, jx, yy + (40 * math.sin(span(t, LANDM, LANDM + 0.3) * math.pi)), 96, "#C9B8FF", t, rot=math.pi * (1 - ease(span(t, 8.4, 9.5))), wob=0.35,
               face=dict(mouth="grin", look=(-1, 0), squint=1.0 if t > LANDM + 0.6 else 0.0))
        if t > LANDM + 0.3:
            hearts(cv, 640, GY - 300, LANDM + 0.3, t, 4, 1.1)
    c.restore()
    vignette(cv, 0.2)
    headline(cv, t, [(0, "HOW HIGH?", "#FFFFFF"), (J[1][0], "HIGHER!", "#FFD23F"), (J[2][0], "HIGHER!!", "#FF9CC2"), (J[3][0], "HIGHER!!!", "#8CF0A8"), (MOON, "OH. HELLO?", "#C9B8FF"),
                     (8.15, "HE TOOK HER HOME" if False else "RACE YOU DOWN", "#FFD23F"), (LANDM, "AGAIN!", "#FFFFFF")], 92)
    lab = [j for j in J if t >= j[0]]
    if t < 8.1:
        hmax = {420: 3, 1350: 30, 3300: 3000, 9000: 384000}
        j = lab[-1] if lab else J[0]
        peak = hmax[j[3]]
        v = peak * clamp(hh / j[3]) ** (1 if peak < 100 else 2)
        tx = f"{v / 1:,.0f} m" if peak < 100000 else (f"{v:,.0f} km")
        cv.text(tx, W / 2, 295, 80, fill="#FFFFFF")
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, 4.7, [60, 64, 67, 64, 62, 65, 69, 65], 0.16, "pluck", 0.1, [36, 38])
    for k, (a, m, e, hh, _) in enumerate(J):
        place(b, boing(0.5), a - 0.02)
        place(b, tone(300, m - a, "sine", 0.15, 500 + 350 * k), a)
        if k < 3:
            place(b, tone(500 + 350 * k, e - m, "sine", 0.12, 260), m)
            place(b, tone(90, 0.25, "sine", 0.4, 60), e)
    for k in range(3):
        place(b, tone(2300, 0.07, "sine", 0.08, 2900), 1.6 + k * 0.14)
    nn = int(1.6 * SR)
    place(b, noise(nn, 14, 2) * np.hanning(nn) * 0.3, 2.9)                     # plane
    for k in range(18):
        place(b, tone(note(60 + k * 2), 0.25, "bell", 0.07), 4.8 + k * 0.13)
    place(b, whoosh(1.0, 0.5), 4.75)
    place(b, boing(0.3), MOON - 0.15)
    place(b, chord([note(72), note(78), note(81)], 1.0, "bell", 0.1), MOON)
    for k in range(2):
        place(b, tone(700, 0.1, "sine", 0.14, 900), MOON + 0.35 + k * 0.14)
        place(b, tone(950, 0.1, "sine", 0.14, 1200), MOON + 0.62 + k * 0.12)
    place(b, boing(0.5), 8.1)
    place(b, tone(1900, 1.9, "sine", 0.14, 260), 8.15)
    bed(b, 8.2, LANDM - 0.05, [72, 76, 79, 83, 84, 83, 79, 76], 0.1, "pluck", 0.13, [48, 43])
    place(b, bonk(0.8), LANDM)
    place(b, boing(0.5), LANDM + 0.02)
    place(b, chord([note(60), note(67), note(72), note(76)], 1.0, "bell", 0.12), LANDM + 0.1)
    bed(b, LANDM + 0.3, END, [72, 76, 79, 84], 0.14, "mallet", 0.12, [48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
