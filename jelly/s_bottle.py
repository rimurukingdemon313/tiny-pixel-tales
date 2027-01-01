"""MESSAGE IN A BOTTLE: a jelly alone on a tiny island sends a bottle every day. Day 1, 2, 10, 50, 99. Nothing comes back.
On day 100 he stops and lies down... clink. One bottle. Then the whole sea is full of them, and boats behind them.
Shape: heart, a day counter, an answer that comes all at once."""
from kit3 import *

END = 11.3
GY = 1330
DAYS = [(0, 1), (1.5, 2), (2.7, 10), (3.6, 50), (4.5, 99)]
STOP, CLINK, MANY = 5.5, 7.1, 8.6
CORAL = "#FF7D66"
META = dict(
    title="Nobody ever wrote back... 🍾 (day 100)",
    description="One tiny island, one message in a bottle every day. On day 100 he stops waiting. Then: clink.",
    tags=["jelly", "message in a bottle", "island", "lonely", "friendship", "heartwarming", "wholesome", "twist ending", "shorts"])


def bottle(cv, x, y, a, s=1.0, col="#7FE0C0", h=True):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(s, s)
    cv.rrect(-28, -50, 56, 100, 20)
    cv.fill(col, 0.75, keep=True)
    cv.stroke("#FFFFFF", 5, 0.8)
    cv.rrect(-12, -82, 24, 38, 6)
    cv.fill(col, 0.85)
    cv.rrect(-13, -98, 26, 20, 5)
    cv.fill("#B9784C")
    cv.rrect(-16, -30, 32, 62, 8)
    cv.fill("#FFF6DC")
    if h:
        heart(cv, 0, 2, 0.28, 1, "#FF5F7D")
    c.restore()


def wave(x, t, k=0):
    return 16 * math.sin(x * 0.008 + t * 2.2 + k) + 8 * math.sin(x * 0.019 - t * 1.7 + k)


def scene(t):
    cv = Canvas()
    c = cv.c
    cam = key(t, [(0, (560, GY - 230, 1.12)), (STOP - 0.1, (600, GY - 230, 1.02)), (STOP + 0.5, (500, GY - 130, 1.5)), (CLINK - 0.1, (520, GY - 120, 1.55)),
                  (CLINK + 0.3, (620, GY - 120, 1.5)), (MANY - 0.1, (600, GY - 170, 1.4)), (MANY + 0.7, (700, GY - 260, 0.82)), (END, (700, GY - 270, 0.78))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [CLINK], 6), t)
    day = [d for d in DAYS if t >= d[0]][-1][1] if t < STOP else 100
    # the sky runs through its days
    ph = key(t, [(0, 0.0), (1.4, 0.0), (1.6, 1.0), (2.6, 1.0), (2.8, 0.0), (3.2, 1.0), (3.6, 0.0), (4.0, 1.0), (4.4, 0.0), (STOP, 1.0), (MANY, 1.0), (MANY + 0.9, 0.0)])
    cv.vgrad(mix("#63C7F5", "#4B3F86", ph), mix("#FFF0C9", "#FF9E7A", ph), 0, H * 0.7)
    c.save()
    cm.apply(c, 0.2)
    cv.ellipse(760, lerp(560, 1130, ph), 110, 110)
    cv.fill(mix("#FFF3A8", "#FFC46B", ph))
    for k in range(5):
        x = (k * 340 + t * 30) % 1700 - 300
        cv.ellipse(x, 470 + 70 * (k % 3), 120, 34)
        cv.ellipse(x + 50, 445 + 70 * (k % 3), 70, 40)
        cv.fill("#FFFFFF", 0.65)
    c.restore()
    c.save()
    cm.apply(c)
    for k, (dy, col) in enumerate(((-120, mix("#4FB5E6", "#6A62B8", ph)), (-50, mix("#35A0DA", "#564FA6", ph)))):
        c.move_to(-1500, GY + dy)
        for x in range(-1500, 3000, 60):
            c.line_to(x, GY + dy + wave(x, t, k * 2))
        c.line_to(3000, GY + 1500)
        c.line_to(-1500, GY + 1500)
        cv.fill(col)
        if k == 0 and t >= MANY - 0.1:                       # boats of friends, far out
            for q in range(4):
                u = ease(span(t, MANY + 0.1 * q, MANY + 1.3 + 0.1 * q))
                bx, by = 2300 - u * (1500 - q * 330) , GY - 96 + wave(q * 300, t) - 14 * (q % 2)
                c.move_to(bx - 110, by - 40)
                c.line_to(bx + 110, by - 40)
                c.line_to(bx + 70, by + 24)
                c.line_to(bx - 70, by + 24)
                c.close_path()
                cv.fill(["#FFFFFF", "#FFD23F", "#FF86B8", "#FFFFFF"][q])
                jelly2(cv, bx - 20, by - 34, 54, [PINK, BLUE, YELLOW, PURPLE][q], t + q, wob=0.3, face=dict(mouth="grin", look=(-1, 0), squint=0.5))
                c.move_to(bx + 60, by - 40)
                c.line_to(bx + 60, by - 190)
                cv.stroke("#6A4A30", 9)
                c.move_to(bx + 66, by - 190)
                c.line_to(bx + 130, by - 120)
                c.line_to(bx + 66, by - 70)
                c.close_path()
                cv.fill([PINK, BLUE, YELLOW, PURPLE][q])
    # the island: sand, one palm, a calendar of scratches
    cv.ellipse(330, GY + 70, 420, 130)
    cv.fill("#F7DCA0")
    cv.ellipse(300, GY + 40, 360, 84)
    cv.fill("#FFEBBD")
    c.move_to(90, GY + 10)
    c.curve_to(60, GY - 200, 90, GY - 380, 170, GY - 520)
    cv.stroke("#A9743F", 44)
    for q in range(7):
        a = -math.pi * (0.02 + q * 0.16) + 0.05 * math.sin(t * 1.5 + q)
        ex, ey = 170 + math.cos(a) * 250, GY - 520 + math.sin(a) * 150 + 90
        c.move_to(170, GY - 530)
        c.curve_to(170 + math.cos(a) * 120, GY - 620 + math.sin(a) * 90, ex, ey - 60, ex, ey)
        c.curve_to(ex - 40 * math.cos(a), ey - 40, 170 + math.cos(a) * 60, GY - 540, 170, GY - 510)
        c.close_path()
        cv.fill(["#3FAF6A", "#58C57C"][q % 2])
    for q in range(2):
        cv.ellipse(160 + q * 40, GY - 490 + q * 14, 24, 24)
        cv.fill("#7A4A2A")
    # water in front
    c.move_to(-1500, GY + 110)
    for x in range(-1500, 3000, 60):
        c.line_to(x, GY + 110 + wave(x, t, 5))
    c.line_to(3000, GY + 1700)
    c.line_to(-1500, GY + 1700)
    cv.fill(mix("#2A92CF", "#47418F", ph), 0.96)
    for k in range(16):
        x = (k * 233 + t * 40) % 2600 - 700
        y = GY + 190 + (k * 67) % 500
        c.move_to(x, y)
        c.curve_to(x + 30, y - 12, x + 60, y - 12, x + 90, y)
        cv.stroke("#FFFFFF", 6, 0.35)
    # bottles he throws
    for k, (d0, n) in enumerate(DAYS):
        q = d0 + (0.55 if k < 2 else 0.25)
        u = t - q
        if 0 < u < 1.6:
            f = min(1, u / 0.5)
            bx = 470 + 330 * f + max(0, u - 0.5) * 520
            by = lerp(GY - 110, GY + 100, f) - 260 * 4 * f * (1 - f) * 0.7 + (wave(bx, t, 5) if f == 1 else 0)
            bottle(cv, bx, by, u * 9 if f < 1 else 0.5 + 0.2 * math.sin(t * 5), 0.85)
            if 0.5 <= u < 1.0:
                cv.ellipse(800, GY + 120, 50 + 160 * (u - 0.5), 14 + 40 * (u - 0.5))
                cv.stroke("#FFFFFF", 7, 1 - (u - 0.5) * 2)
    # the answer
    if t >= CLINK - 0.9:
        bx = key(t, [(CLINK - 0.9, 1150), (CLINK, 668), (CLINK + 0.15, 690), (CLINK + 0.4, 672)])
        if t < CLINK + 0.75:
            bottle(cv, bx, GY + 84 + wave(bx, t, 5) * 0.4, 0.5 + 0.12 * math.sin(t * 4), 1.0, "#FFB3D0")
    if t >= MANY:
        for k in range(44):
            u = eout(span(t, MANY + 0.02 * (k % 13), MANY + 1.0 + 0.02 * (k % 13)))
            x = lerp(2600, 620 + (k * 149) % 1000, u) if k % 4 else lerp(-1300, 20 + (k * 97) % 560, u)
            y = GY + 150 + (k * 83) % 620
            bottle(cv, x, y + wave(x, t, k), 0.35 * math.sin(t * 2 + k), 0.9, ["#FFB3D0", "#7FE0C0", "#FFE08A", "#A9C8FF"][k % 4])
    # him
    x, y, sq, rot, f = 400, GY + 30, 1.0, 0.0, dict(mouth="smile", look=(1, 0))
    if t < STOP:
        cur = [d for d in DAYS if t >= d[0]][-1]
        k = DAYS.index(cur)
        q = cur[0] + (0.55 if k < 2 else 0.25)
        f = [dict(mouth="grin", look=(1, 0)), dict(mouth="smile", look=(1, 0)), dict(mouth="flat", look=(1, 0.1)), dict(mouth="flat", look=(1, 0.2), brows=-0.4),
             dict(mouth="sad", look=(1, 0.2), brows=-0.6)][k]
        sq = 1 - 0.2 * span(t, q - 0.25, q) if t < q else 1 + 0.2 * math.sin(span(t, q, q + 0.3) * math.pi)
        if t < q:
            bottle(cv, x + 95, y - 130, 0.3, 0.85)
    elif t < CLINK:
        sq = 0.82
        f = dict(mouth="sad", look=(0, 0.7), brows=-0.8, tear=ease(span(t, STOP + 0.3, STOP + 1.0)))
        if t > CLINK - 0.5:
            f = dict(mouth="sad", blink=True)
    elif t < MANY:
        f = dict(mouth="o", wide=1.0, open_=0.4, look=(1, 0.4)) if t < CLINK + 0.75 else dict(mouth="grin", look=(0.6, 0.3), tear=0.5, wide=0.3)
        y -= 50 * math.sin(span(t, CLINK, CLINK + 0.3) * math.pi)
    else:
        f = dict(mouth="o", wide=1.0, open_=0.9, look=(1, 0)) if t < MANY + 0.9 else dict(mouth="grin", squint=1.0)
        y -= 80 * abs(math.sin(t * 7)) if t > MANY + 0.6 else 0
    jelly2(cv, x, y, 118, CORAL, t, squash=sq, rot=rot, wob=0.3, face=f, ground=GY + 30)
    if CLINK + 0.75 <= t < MANY + 0.3:                       # he holds up the letter
        u = back(span(t, CLINK + 0.75, CLINK + 1.0))
        c.save()
        c.translate(x + 235, y - 330)
        c.rotate(0.08)
        c.scale(u + 0.01, u + 0.01)
        cv.rrect(-120, -80, 240, 160, 14)
        cv.fill("#FFF6DC")
        words(cv, "WE'RE", 0, -30, 50)
        words(cv, "COMING!", 0, 32, 43, "#FF5F7D")
        c.restore()
    if t > MANY + 0.6:
        hearts(cv, 400, GY - 260, MANY + 0.6, t, 8, 1.0)
    c.restore()
    vignette(cv, 0.28)
    headline(cv, t, [(0, "ANYONE OUT THERE?", "#FFFFFF"), (STOP, "NOBODY.", "#9FD0FF"), (CLINK, "...CLINK?", "#FFD23F"), (MANY, "EVERYBODY!", "#FFD23F")])
    if t < CLINK:
        p = 1 + 0.25 * max([0] + [1 - (t - d[0]) / 0.25 for d in DAYS + [(STOP, 100)] if 0 <= t - d[0] < 0.25])
        cv.text(f"DAY {day}", W / 2, 295, int(80 * p), fill="#FFFFFF")
    return cv


def sound(path):
    b = new_buf(END)
    n = len(b)
    tt = np.arange(n) / SR
    b += noise(n, 40, 8) * 0.28 * (0.6 + 0.4 * np.sin(tt * 1.4))
    bed(b, 0, STOP, [67, None, 72, 74, None, 76, 74, 72], 0.2, "mallet", 0.08, [43, 48])
    for k, (d, m) in enumerate(DAYS):
        q = d + (0.55 if k < 2 else 0.25)
        place(b, whoosh(0.3, 0.25), q)
        place(b, noise(int(0.25 * SR), 6, k) * env(int(0.25 * SR), 0.003, 0.07) * 0.35, q + 0.5)
        if k:
            place(b, tick(0.5), d)
    for q, m in enumerate([72, 71, 69, 64]):
        place(b, tone(note(m), 1.0, "bell", 0.1), STOP + q * 0.36)
    place(b, tone(2300, 0.5, "bell", 0.28), CLINK)
    place(b, tone(2750, 0.4, "bell", 0.16), CLINK + 0.13)
    place(b, pop(0.4), CLINK + 0.75)
    place(b, chord([note(67), note(72), note(76)], 1.0, "bell", 0.1), CLINK + 0.8)
    for k in range(18):
        place(b, tone(1900 + (k * 313) % 1300, 0.3, "bell", 0.07), MANY + k * 0.08)
    place(b, chord([note(60), note(67), note(72), note(76), note(79)], 1.8, "bell", 0.09), MANY + 0.1)
    bed(b, MANY + 0.2, END, [72, 76, 79, 84, 83, 79, 76, 79], 0.15, "mallet", 0.11, [48, 53, 55, 48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
