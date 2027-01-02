"""WHO IS BIGGER: two jellies argue about it in a long hallway. The far one looks huge. Slide him over: the same. Round two: same trick with
big and small neighbours: the same again. Round three: everybody now says "the same!"... and one really is bigger.
Shape: an illusion that trains you, then uses it against you."""
from kit3 import *

END = 12.0
R1, A1, R2, A2, R3, A3, OUT = 0.0, 2.3, 3.9, 5.9, 7.4, 9.3, 10.7
META = dict(
    title="Who is bigger? 👀 (round 3 tricks everyone)",
    description="Three rounds. Look carefully before he moves. How many did you get right?",
    tags=["jelly", "optical illusion", "who is bigger", "brain test", "eye test", "illusion", "can you guess", "quiz", "animation", "shorts"])
R = 92


def hallway(cv):
    c = cv.c
    vx, vy = 540, 820
    c.rectangle(0, 0, W, H)
    cv.fill("#F4C9A0")
    c.move_to(0, H)
    c.line_to(vx - 40, vy + 40)
    c.line_to(vx + 40, vy + 40)
    c.line_to(W, H)
    c.close_path()
    cv.fill("#C98A5A")
    c.move_to(0, 300)
    c.line_to(vx - 40, vy - 50)
    c.line_to(vx + 40, vy - 50)
    c.line_to(W, 300)
    c.line_to(W, 0)
    c.line_to(0, 0)
    c.close_path()
    cv.fill("#FFE8CC")
    for k in range(-9, 10):                                  # floor boards to the vanishing point
        c.move_to(vx + k * 4, vy + 40)
        c.line_to(vx + k * 150, H)
        cv.stroke("#A96E42", 5)
    z = 1.0
    for k in range(13):
        y = vy + 40 + (H - vy - 40) * z
        half = 40 + 500 * z
        c.move_to(vx - half, y)
        c.line_to(vx + half, y)
        cv.stroke("#A96E42", 2 + 6 * z)
        for s in (-1, 1):
            xa = vx + s * (40 + 500 * z)
            z2 = z * 0.84
            xb = vx + s * (40 + 500 * z2)
            if k % 2 == 0:                                   # doors along the walls
                h = lambda q: 60 + 760 * q
                ya, yb = vy + 40 + (H - vy - 40) * z, vy + 40 + (H - vy - 40) * z2
                c.move_to(xa, ya)
                c.line_to(xb, yb)
                c.line_to(xb, yb - h(z2))
                c.line_to(xa, ya - h(z))
                c.close_path()
                cv.fill(["#4F9BC4", "#E8718A", "#7BBF6A"][k // 2 % 3])
        z *= 0.78
    cv.rrect(vx - 40, vy - 50, 80, 90, 4)
    cv.fill("#FFF6C8")


def tagbox(cv, s, x, y, col, p, size=70):
    if p <= 0.02:
        return
    w = (len(s) * size * 0.72 + 60) * p
    cv.rrect(x - w / 2, y - 62 * p, w, 124 * p, 50 * p)
    cv.fill("#FFFFFF")
    words(cv, s, x, y, size * p + 1, col)


def lines(cv, x0, x1, top, bot, p):
    c = cv.c
    c.save()
    c.set_dash([22, 14])
    for y in (top, bot):
        c.move_to(540 - (540 - x0) * p, y)
        c.line_to(540 + (x1 - 540) * p, y)
    cv.stroke("#FFFFFF", 9)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    yes = dict(mouth="grin", brows=0.7)
    if t < R2:                                               # the hallway
        z = key(t, [(0, 1.0), (A1, 1.06), (A1 + 0.5, 1.12), (R2, 1.14)])
        c.save()
        c.translate(W / 2, 1060)
        c.scale(z, z)
        c.translate(-W / 2, -1060)
        hallway(cv)
        m = ease(span(t, A1, A1 + 0.5))
        ax, ay = 320, 1560
        bx, by = lerp(632, 320 + 2.25 * R, m), lerp(1090, 1560, m)
        fa = dict(mouth="grin", look=(1, -0.6), brows=0.5) if t < A1 + 0.5 else dict(mouth="o", wide=1.0, open_=0.3, look=(1, 0))
        fb = dict(mouth="grin", look=(-0.7, 0.8), brows=0.5) if t < A1 + 0.5 else dict(mouth="o", wide=1.0, open_=0.3, look=(-1, 0))
        hop = lambda q: 26 * abs(math.sin(t * 8 + q)) * (t < 1.0)
        cv.shadow(bx, by + 4, R, R * 0.2, 0.35)
        jelly2(cv, bx, by - hop(1), R, PINK, 0.4, face=fb)
        cv.shadow(ax, ay + 4, R, R * 0.2, 0.35)
        jelly2(cv, ax, ay - hop(0), R, GREEN, 0.4, face=fa)
        if t > A1 + 0.5:
            lines(cv, 180, 700, 1560 - R * 1.86, 1562, ease(span(t, A1 + 0.5, A1 + 0.8)))
        c.restore()
        tagbox(cv, "ME!", 320, 1310, "#2F8F5B", back(span(t, 0.25, 0.4)) * (1 - span(t, A1 - 0.1, A1)))
        tagbox(cv, "NO, ME!", 690, 850, "#D6407A", back(span(t, 0.6, 0.75)) * (1 - span(t, A1 - 0.1, A1)))
    elif t < R3:                                             # big and small neighbours
        cv.vgrad("#5B4BB8", "#9C7BE8")
        m = ease(span(t, A2, A2 + 0.5))
        for k in range(30):
            cv.ellipse((k * 211) % W, (k * 173) % H, 10, 10)
            cv.fill("#FFFFFF", 0.13)
        u = back(span(t, R2, R2 + 0.3))
        cx1, cx2 = 332, 832
        cy = 1060
        for k in range(6):                                   # giants around the left one
            a = k * TAU / 6 + 0.25 * math.sin(t)
            q = 1 - span(t, A2, A2 + 0.35)
            if q > 0:
                jelly2(cv, cx1 + math.cos(a) * 205, cy + math.sin(a) * 330 + 125, 112 * u * q + 0.1, BLUE, 1 + k, face=dict(mouth="smile", look=(-math.cos(a), -math.sin(a))))
        for k in range(8):                                   # tiny ones around the right one
            a = k * TAU / 8 - 0.3 * math.sin(t)
            q = 1 - span(t, A2, A2 + 0.35)
            if q > 0:
                jelly2(cv, cx2 + math.cos(a) * 138, cy + math.sin(a) * 138 + 26, 30 * u * q + 0.1, YELLOW, 1 + k, face=dict(mouth="smile"))
        rr = 84
        base = cy + 72
        x1, x2 = lerp(cx1, 540 - rr * 1.12, m), lerp(cx2, 540 + rr * 1.12, m)
        f = lambda s: dict(mouth="grin", look=(s, 0), brows=0.5) if t < A2 + 0.5 else dict(mouth="o", wide=1.0, open_=0.3, look=(s, 0))
        jelly2(cv, x1, base, rr * u + 0.1, GREEN, 0.4, face=f(1))
        jelly2(cv, x2, base, rr * u + 0.1, PINK, 0.4, face=f(-1))
        if t > A2 + 0.5:
            lines(cv, 250, 830, base - rr * 1.86, base + 2, ease(span(t, A2 + 0.5, A2 + 0.8)))
    else:                                                    # round three: it is no trick
        cv.vgrad("#2F9C8F", "#A8F0C8")
        sunbeams(cv, 540, -300, a=0.25, t=t)
        c.rectangle(0, 1420, W, 700)
        cv.fill("#237A70")
        cv.ellipse(540, 1480, 430, 80)
        cv.fill("#3FB8A8")
        u = back(span(t, R3, R3 + 0.3))
        g = 1.0
        ra, rb = 120, 146
        m = ease(span(t, A3, A3 + 0.4))
        x1, x2 = lerp(290, 540 - ra * 1.04, m), lerp(790, 540 + rb * 1.04, m)
        smug = t > A3 + 0.45
        fa = dict(mouth="grin", look=(1, 0), squint=0.3) if not smug else dict(mouth="o", wide=1.0, open_=0.9, look=(0.9, -0.5), brows=-0.8)
        fb = dict(mouth="smile", look=(-0.6, 0), wide=0.2) if not smug else dict(mouth="grin", look=(-0.7, 0.5), brows=0.9)
        if t > OUT:                                          # she was on a balloon pump / he pulls the plug
            v = span(t, OUT + 0.1, OUT + 0.55)
            rb = lerp(146, 70, ease(v))
            fb = dict(mouth="o", wide=1.0, open_=0.8, look=(0, 0), brows=-0.9) if v < 1 else dict(mouth="grin", look=(-1, 0), sweat=1.0)
            fa = dict(mouth="grin", look=(1, 0.3), brows=0.8)
            x2 = 540 + 146 * 1.04 + 46 * math.sin(t * 40) * (0 < v < 1)
            for k in range(8):
                w = (t * 3 + k / 8) % 1
                if 0 < v < 1:
                    cv.ellipse(x2 + 80 + 260 * w, 1400 - 60 * w + 14 * (k % 3), 12 + 24 * w, 10 + 20 * w)
                    cv.fill("#FFFFFF", 0.8 * (1 - w))
        jelly2(cv, x1, 1480, ra * u, GREEN, 0.4, face=fa)
        jelly2(cv, x2, 1480, rb * u, PINK, 0.4, face=fb)
        if t > A3 + 0.4 and t < OUT + 0.1:
            p = ease(span(t, A3 + 0.4, A3 + 0.7))
            c.save()
            c.set_dash([22, 14])
            for yy, a_, b_ in ((1480 - ra * 1.86, 250, 560), (1480 - rb * 1.86, 560, 900)):
                c.move_to(a_, yy)
                c.line_to(lerp(a_, b_, p), yy)
            cv.stroke("#FFFFFF", 9)
            c.restore()
        if t > OUT + 0.5:
            p = back(span(t, OUT + 0.5, OUT + 0.65))
            tagbox(cv, "SHE PUFFED UP!", 540, 1090, "#D6407A", p, 62)
    for s in (R2, R3):
        if abs(t - s) < 0.1:
            c.rectangle(0, 0, W, H)
            cv.fill("#FFFFFF", 0.9 * (1 - abs(t - s) / 0.1))
    for a, e in ((0.9, A1), (R2 + 0.5, A2), (R3 + 0.4, A3)):  # thinking bar
        if a <= t < e:
            cv.rrect(290, 300, 500, 34, 17)
            cv.fill("#1C1326", 0.4)
            cv.rrect(290, 300, max(34, 500 * (1 - span(t, a, e))), 34, 17)
            cv.fill("#FFD23F")
    vignette(cv, 0.2)
    headline(cv, t, [(0, "WHO IS BIGGER?", "#FFFFFF"), (A1 + 0.5, "THE SAME!", "#FFD23F"), (R2, "ROUND 2", "#FFFFFF"), (R2 + 0.8, "GREEN OR PINK?", "#FFFFFF"), (A2 + 0.5, "THE SAME!", "#FFD23F"), (R3, "ROUND 3", "#FFFFFF"), (R3 + 0.7, "THE SAME... RIGHT?", "#FFFFFF"),
                     (A3 + 0.45, "NOPE. SHE'S BIGGER", "#FF9CCB"), (OUT + 0.5, "CHEATER!", "#8CF0A8")], 88)
    return cv


def sound(path):
    b = new_buf(END)
    place(b, tone(500, 0.13, "sine", 0.25, 620), 0.27)
    place(b, tone(700, 0.1, "sine", 0.22, 640), 0.62)
    place(b, tone(760, 0.15, "sine", 0.22, 900), 0.74)
    for a, e, k in ((0.9, A1, 0), (R2 + 0.5, A2, 1), (R3 + 0.4, A3, 2)):
        bed(b, a, e, [60 + k, 63 + k, 67 + k, 63 + k], 0.12, "pluck", 0.14, [36 + k])
        q = a
        while q < e:
            place(b, tick(0.45), q)
            q += 0.24
    for a in (A1, A2, A3):
        place(b, whoosh(0.5, 0.45), a)
    for a in (A1, A2):
        place(b, chord([note(67), note(71), note(74), note(79)], 0.9, "bell", 0.14), a + 0.5)
        place(b, pop(0.5), a + 0.5)
        bed(b, a + 0.75, a + 1.5, [79, 74, 71, 74], 0.11, "mallet", 0.13, [43])
    for s in (R2, R3):
        place(b, tone(300, 0.2, "sine", 0.22, 900), s - 0.05)
    place(b, tone(note(48), 0.9, "square", 0.08), A3 + 0.45)
    place(b, tone(note(54), 0.9, "square", 0.08), A3 + 0.45)
    place(b, bonk(0.9), A3 + 0.45)
    bed(b, A3 + 0.8, OUT, [55, 58, 61, 58], 0.11, "pluck", 0.14, [31])
    place(b, pop(0.7), OUT + 0.1)
    n = int(0.5 * SR)
    place(b, noise(n, 3, 6) * np.linspace(0.5, 0.1, n), OUT + 0.1)
    place(b, tone(900, 0.5, "square", 0.07, 180), OUT + 0.1)
    place(b, chord([note(72), note(76), note(79)], 0.8, "bell", 0.15), OUT + 0.55)
    bed(b, OUT + 0.65, END, [72, 76, 79, 76], 0.1, "mallet", 0.14, [48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
