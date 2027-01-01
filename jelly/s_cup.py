"""TRICK SHOTS: five throws into a paper cup. Every throw is perfect... and every throw misses. Sharp eyes see it: the cup
moves. On the fifth, a bank shot off everything, it goes in, and the cup stands up on little legs: a hermit crab lives
there, and it throws the ball back. Shape: tries with a hidden clue."""
from kit3 import *

END = 11.6
GY = 1420
THROW = [0.9, 2.5, 4.1, 5.7, 7.5]
AIR = 0.62
CUP = [820, 940, 760, 980, 860]                 # where the cup stands when he throws
IN = THROW[4] + 1.35
META = dict(
    title="5 perfect shots. Why does he keep missing? 🏀",
    description="Watch the cup, not the ball. Five trick shots, four misses, and one very good reason.",
    tags=["jelly", "trick shot", "ping pong", "watch closely", "hidden clue", "crab", "twist ending", "funny animation", "shorts"])


def cupx(t):
    x = CUP[0]
    for k in range(4):                                     # it slides just as the ball comes down
        x = lerp(x, CUP[k + 1], ease(span(t, THROW[k] + AIR - 0.24, THROW[k] + AIR + 0.02)))
    return x


def path5(t):
    u = t - THROW[4]
    pts = [(0, (240, GY - 170)), (0.28, (1010, GY - 620)), (0.55, (620, GY - 1010)), (0.8, (110, GY - 560)), (1.05, (560, GY - 830)),
           (1.35, (CUP[4], GY - 200))]
    return key(u, pts, lambda q: q)


def ball(cv, x, y):
    cv.ellipse(x, y, 34, 34)
    cv.c.set_source(cv.rgrad(x - 10, y - 12, 50, "#FFD9A8", "#FF8A3C", 1, 1))
    cv.c.fill()


def scene(t):
    cv = Canvas()
    c = cv.c
    up = ease(span(t, IN + 0.5, IN + 0.9))
    cx = cupx(t)
    hits = [q + AIR for q in THROW[:4]]
    cam = key(t, [(0, (560, GY - 330, 1.05)), (THROW[3] + 1.0, (560, GY - 330, 1.05)), (THROW[4], (560, GY - 430, 0.97)),
                  (IN, (600, GY - 380, 1.0)), (IN + 0.6, (760, GY - 240, 1.45)), (IN + 1.4, (760, GY - 240, 1.45)), (IN + 1.8, (560, GY - 300, 1.12))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [THROW[4] + 0.28, THROW[4] + 0.55, THROW[4] + 0.8, IN], 14, 0.2), t)
    cv.vgrad("#FFE3B8", "#FFC38F")
    c.save()
    cm.apply(c, 0.7)
    for k in range(-3, 12):                                # kitchen wall: tall tiles, a window, hanging pans
        for j in range(9):
            cv.rrect(-500 + k * 190, GY - 1750 + j * 190, 178, 178, 18)
            cv.fill("#FFEFD6", 0.65)
    cv.rrect(60, GY - 1180, 400, 440, 30)
    cv.fill("#A6DDF7")
    cv.stroke("#FFFFFF", 26)
    c.move_to(260, GY - 1180)
    c.line_to(260, GY - 740)
    cv.stroke("#FFFFFF", 16)
    c.restore()
    c.save()
    cm.apply(c)
    c.move_to(540, GY - 1120)                              # a pan, a pot lid and a shelf: the things it bounces off
    c.line_to(700, GY - 1120)
    cv.stroke("#7A5230", 20)
    dz = lambda q: 0.25 * math.sin((t - q) * 26) * math.exp(-(t - q) * 4) if t > q else 0
    c.save()
    c.translate(620, GY - 1120)
    c.rotate(dz(THROW[4] + 0.55))
    c.move_to(0, 0)
    c.line_to(0, 30)
    cv.stroke("#5A6070", 16)
    cv.ellipse(0, 66, 86, 46)
    cv.fill("#5A6070")
    c.restore()
    c.save()
    c.translate(1040, GY - 620)
    c.rotate(dz(THROW[4] + 0.28))
    cv.rrect(-10, -100, 46, 200, 20)
    cv.fill("#C9CED8")
    c.restore()
    c.save()
    c.translate(70, GY - 560)
    c.rotate(dz(THROW[4] + 0.8))
    cv.ellipse(-20, 0, 50, 110)
    cv.fill("#E2574C")
    c.restore()
    c.rectangle(-1500, GY, 4200, 1500)                     # table
    c.set_source(cv.rgrad(500, GY, 1400, "#D99A5E", "#A9683A", 1, 1))
    c.fill()
    for k in range(5):
        c.move_to(-1500, GY + 60 + k * 90)
        c.line_to(2700, GY + 60 + k * 90)
        cv.stroke("#8E5630", 4, 0.5)
    # missed balls stay on the table
    for k in range(4):
        q = THROW[k] + AIR
        if t >= q:
            u = t - q
            bx = CUP[k] + (150 + k * 24) * eout(u / 0.7) * (-1 if k in (1, 3) else 1)
            by = GY - 34 - abs(math.sin(min(u, 0.7) / 0.7 * math.pi * 2)) * 150 * (1 - clamp(u / 0.7))
            if k == 2:
                bx = CUP[k] - 170 * eout(u / 0.7)
            ball(cv, bx, by + 30 + 12 * k)
    # the crab under the cup
    wig = 5 * math.sin(t * 40) if any(q - 0.3 < t < q + 0.05 for q in hits) else 0
    lift = 95 * up
    if up > 0:
        for sd in (-1, 1):
            for k in range(3):
                c.move_to(cx + sd * (20 + k * 18), GY - 70)
                c.line_to(cx + sd * (70 + k * 30), GY - 60 - 20 * up)
                c.line_to(cx + sd * (80 + k * 34) + 6 * math.sin(t * 14 + k), GY + 6)
                cv.stroke("#E2574C", 14)
        cv.ellipse(cx, GY - 62, 88 * up + 4, 52)
        cv.fill("#F0695C")
        for sd in (-1, 1):                                 # eyes on stalks peeking out under the rim
            c.move_to(cx + sd * 30, GY - 70)
            c.line_to(cx + sd * 36, GY - 82 - 4 * up)
            cv.stroke("#F0695C", 12)
            cv.ellipse(cx + sd * 36, GY - 66, 21, 23)
            cv.fill("#FFFFFF")
            cv.ellipse(cx + sd * 36 - 7, GY - 64, 10, 12)
            cv.fill("#1C1326")
        cl = math.sin(t * 9) * 0.25
        for sd in (-1, 1):
            c.save()
            c.translate(cx + sd * 150, GY - 120 - 30 * up)
            c.rotate(sd * (0.3 + cl))
            cv.ellipse(0, 0, 44, 34)
            cv.fill("#F0695C")
            c.move_to(0, 0)
            c.line_to(sd * 50, -44)
            c.line_to(sd * 10, -30)
            c.close_path()
            cv.fill("#FFC38F")
            c.restore()
            c.move_to(cx + sd * 78, GY - 74)
            c.line_to(cx + sd * 122, GY - 110 - 20 * up)
            cv.stroke("#E2574C", 18)
    c.save()
    c.translate(cx + wig, GY - lift)
    c.rotate(0.05 * math.sin(t * 16) * up)
    cv.shadow(0, 6 + lift, 110, 20, 0.3)
    c.move_to(-112, -250)
    c.line_to(112, -250)
    c.line_to(84, 0)
    c.line_to(-84, 0)
    c.close_path()
    g = cairo.LinearGradient(-112, 0, 112, 0)
    g.add_color_stop_rgba(0, *hexc("#FF6B6B"))
    g.add_color_stop_rgba(0.35, *hexc("#FF9C94"))
    g.add_color_stop_rgba(1, *hexc("#CF3D46"))
    c.set_source(g)
    c.fill()
    c.move_to(-104, -180)
    c.line_to(104, -180)
    c.line_to(94, -90)
    c.line_to(-94, -90)
    c.close_path()
    cv.fill("#FFFFFF", 0.92)
    cv.ellipse(0, -250, 116, 26)
    cv.fill("#FFFFFF")
    cv.ellipse(0, -250, 98, 18)
    cv.fill("#7A1F2A")
    c.restore()
    # Mint and the ball in the air
    f, sq, hop = dict(mouth="flat", look=(1, 0), squint=0.4, brows=0.3), 1.0, 0
    back_t = IN + 2.0                                      # the crab throws it back
    for k, q in enumerate(THROW):
        if q - 0.35 <= t < q:
            sq = 1 - 0.25 * ease((t - q + 0.35) / 0.35)
        if q <= t < q + 0.3:
            sq = 1 + 0.3 * math.sin((t - q) / 0.3 * math.pi)
        if k < 4 and q <= t < q + AIR:
            f = dict(mouth="grin", look=(0.8, -0.8), wide=0.3)
        if k < 4 and q + AIR <= t < q + AIR + 0.75:
            f = [dict(mouth="o", wide=0.8, open_=0.4, look=(1, 0)), dict(mouth="sad", brows=-0.5, look=(1, 0)),
                 dict(mouth="flat", brows=0.9, look=(1, 0)), dict(mouth="sour", brows=1.0, look=(1, 0), squint=0.3)][k]
    if t >= THROW[4]:
        bx, by = path5(t) if t < IN else (cx, GY)
        f = dict(mouth="o", wide=0.8, open_=0.5, look=(clamp((bx - 240) / 300, -1, 1), clamp((by - GY + 200) / 400, -1, 1)))
    if IN <= t < IN + 0.5:
        f, hop = dict(mouth="grin", squint=1.0), 170 * math.sin((t - IN) / 0.5 * math.pi)
    if t >= IN + 0.6:
        f = dict(mouth="o", wide=1.0, open_=0.9, look=(1, 0), brows=-0.6)
    if t >= back_t + 0.4:
        f, sq = dict(mouth="o", squint=1.0, open_=0.3), 0.85 + 0.15 * clamp((t - back_t - 0.4) / 0.2)
    jelly2(cv, 200, GY + 16 - hop, 125, GREEN, t, squash=sq, wob=0.3, face=f, ground=GY + 16)
    for k, q in enumerate(THROW[:4]):
        if q <= t < q + AIR:
            u = (t - q) / AIR
            ball(cv, lerp(280, CUP[k], u), lerp(GY - 200, GY - 60, u) - 620 * 4 * u * (1 - u) * 0.9)
        elif q - 0.7 <= t < q:
            ball(cv, 310, GY - 130)
    if THROW[4] - 0.8 <= t < THROW[4]:
        ball(cv, 310, GY - 130)
    if THROW[4] <= t < IN:
        for k in range(4, 0, -1):
            tt = t - k * 0.025
            if tt > THROW[4]:
                x, y = path5(tt)
                cv.ellipse(x, y, 30 - k * 4, 30 - k * 4)
                cv.fill("#FFB070", 0.35)
        ball(cv, *path5(t))
    for q, (x, y) in ((0.28, (1010, GY - 620)), (0.55, (620, GY - 1010)), (0.8, (110, GY - 560)), (1.05, (560, GY - 830))):
        a = span(t, THROW[4] + q, THROW[4] + q + 0.25)
        if 0 < a < 1:
            cv.ellipse(x, y, 30 + 90 * a, 30 + 90 * a)
            cv.stroke("#FFFFFF", 9, 1 - a)
    if back_t <= t:
        u = span(t, back_t, back_t + 0.4)
        if u < 1:
            ball(cv, lerp(cx, 240, u), lerp(GY - 340, GY - 180, u) - 300 * u * (1 - u) * 4 * 0.6)
        else:                                              # bonk on the head, rolls off
            w = t - back_t - 0.4
            ball(cv, 240 - 260 * w, GY - 260 - 300 * w + 1100 * w * w if w < 0.62 else GY - 34)
    if IN <= t < IN + 0.6:
        confetti(cv, IN - 0.2, t, 30, cx - 300, cx + 200, GY - 800)
    c.restore()
    vignette(cv, 0.22)
    headline(cv, t, [(0, "5 SHOTS. 1 CUP.", "#FFFFFF"), (THROW[1] + AIR + 0.1, "HOW?!", "#FF8A95"), (THROW[3] - 0.2, "WATCH THE CUP", "#FFD23F"),
                     (THROW[4] - 0.3, "LAST ONE...", "#FFFFFF"), (IN, "YES!!!", "#7BE08F"), (IN + 0.7, "...OCCUPIED.", "#FF8A95")])
    done = sum(1 for q in hits if t >= q)
    if t < IN:
        cv.text("✕" * 0 + f"MISSED {done}/5", W / 2, 290, 70, fill="#FF8A95" if done else "#FFFFFF")
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, THROW[4] - 0.3, [57, None, 60, 62, None, 60, 64, None], 0.2, "pluck", 0.1, [33, 38])
    for k, q in enumerate(THROW[:4]):
        place(b, whoosh(0.4, 0.3), q)
        place(b, tone(300, AIR, "sine", 0.1, 800), q)
        place(b, noise(int(0.2 * SR), 12, 3) * np.hanning(int(0.2 * SR)) * 0.25, q + AIR - 0.22)   # the cup slides
        for j in range(3):
            place(b, tone(1300 - 120 * j, 0.05, "sine", 0.25 * 0.6 ** j, 900), q + AIR + j * 0.17)
        place(b, tone(280 - 15 * k, 0.28, "square", 0.05, 200), q + AIR + 0.3)
    q = THROW[4]
    place(b, whoosh(0.5, 0.35), q)
    for d, n, kd in ((0.28, 91, "bell"), (0.55, 79, "bell"), (0.8, 84, "bell"), (1.05, 96, "mallet")):
        place(b, tone(note(n), 0.6, kd, 0.17), q + d)
    place(b, pop(0.5), IN)
    place(b, chord([note(72), note(76), note(79), note(84)], 0.9, "bell", 0.11), IN + 0.03)
    place(b, tone(160, 0.35, "sine", 0.22, 320), IN + 0.5)
    for j in range(5):
        place(b, tick(0.3), IN + 0.9 + j * 0.16)
    bed(b, IN + 1.0, END, [45, None, 48, None, 50, 48, None, 45], 0.15, "pluck", 0.15, [33])
    place(b, whoosh(0.35, 0.3), IN + 2.0)
    place(b, bonk(0.7), IN + 2.4)
    place(b, boing(0.3), IN + 2.42)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
