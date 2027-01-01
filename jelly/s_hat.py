"""THE MAGIC HAT: Mint the magician pulls a rabbit, a dove, endless scarves, a bigger hat... and then something in the hat
pulls back. In he goes. A tiny hand of glitter, silence... and the rabbit puts on his bow tie: tonight's new magician,
who pulls out Mint by the ears. Shape: a magic show that turns around."""
from kit3 import *

END = 11.2
GY = 1400
P1, P2, P3, P4 = 1.1, 2.7, 4.3, 5.9
GRAB, GONE, SHOW = 7.3, 8.2, 9.3
TX = 620
META = dict(
    title="He pulled a rabbit out of his hat... then this 🎩",
    description="Trick one: a rabbit. Trick two: a dove. Trick four: something in the hat pulls back.",
    tags=["jelly", "magic show", "magician", "rabbit", "magic hat", "surprise", "funny animation", "twist ending", "shorts"])


def rabbit(cv, x, y, s, t, face=None, bow=False, ears=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sd in (-1, 1):
        c.save()
        c.translate(sd * 34, -150)
        c.rotate(sd * (0.12 + ears) + 0.05 * math.sin(t * 7 + sd))
        cv.ellipse(0, -75, 26, 84)
        cv.fill("#FFFFFF")
        cv.ellipse(0, -70, 13, 62)
        cv.fill("#FFB3C7")
        c.restore()
    cv.ellipse(0, -48, 84, 70)
    cv.fill("#F1EEF7")
    cv.ellipse(0, -112, 78, 66)
    cv.fill("#FFFFFF")
    c.translate(0, -118)
    draw_face(cv, 92, t, **(face or dict(mouth="smile")))
    cv.ellipse(0, 18, 9, 7)
    cv.fill("#FF7FA0")
    if bow:
        for sd in (-1, 1):
            c.move_to(0, 74)
            c.line_to(sd * 46, 50)
            c.line_to(sd * 46, 98)
            c.close_path()
            cv.fill("#FF3E55")
        cv.ellipse(0, 74, 12, 12)
        cv.fill("#B81F35")
    c.restore()


def dove(cv, x, y, t, s=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    fl = math.sin(t * 22)
    cv.ellipse(0, 0, 62, 36)
    cv.fill("#FFFFFF")
    cv.ellipse(50, -26, 27, 25)
    cv.fill("#FFFFFF")
    c.move_to(74, -28)
    c.line_to(96, -20)
    c.line_to(74, -14)
    cv.fill("#FF9A3C")
    cv.ellipse(56, -30, 5, 6)
    cv.fill("#1C1326")
    c.move_to(-20, -10)
    c.curve_to(-40, -70 * fl - 20, -90, -110 * fl - 10, -70, -120 * fl)
    c.curve_to(-20, -80 * fl, 20, -40 * fl, 26, -8)
    c.close_path()
    cv.fill("#E6E9F5")
    c.move_to(-54, 0)
    c.line_to(-110, -16)
    c.line_to(-104, 20)
    c.close_path()
    cv.fill("#FFFFFF")
    c.restore()


def hat(cv, x, y, s=1.0, tilt=0.0, sq=1.0, back_only=False, front_only=False):
    """Upside-down top hat, opening at the top. (x, y) is its base on the table."""
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s / math.sqrt(sq), s * sq)
    if not front_only:
        cv.ellipse(0, -230, 176, 42)
        cv.fill("#2B2440")
        cv.ellipse(0, -230, 118, 26)
        cv.fill("#0C0814")
    if not back_only:
        c.move_to(-118, -228)
        c.curve_to(-110, -200, 110, -200, 118, -228)
        c.line_to(100, 0)
        c.curve_to(60, 14, -60, 14, -100, 0)
        c.close_path()
        g = cairo.LinearGradient(-118, 0, 118, 0)
        g.add_color_stop_rgba(0, *hexc("#3E3560"))
        g.add_color_stop_rgba(0.3, *hexc("#57497F"))
        g.add_color_stop_rgba(1, *hexc("#1E1730"))
        c.set_source(g)
        c.fill()
        c.move_to(-112, -176)
        c.curve_to(-60, -158, 60, -158, 112, -176)
        c.line_to(107, -126)
        c.curve_to(60, -108, -60, -108, -107, -126)
        c.close_path()
        cv.fill("#FF3E55")
        c.new_path()                                       # front half of the brim
        c.save()
        c.scale(1, 42 / 176)
        c.arc(0, -230 * 176 / 42, 176, 0.05, math.pi - 0.05)
        c.arc_negative(0, -230 * 176 / 42, 118, math.pi - 0.05, 0.05)
        c.close_path()
        c.restore()
        cv.fill("#4A3F6E")
    c.restore()


def spark(cv, x, y, t0, t, n=16, r=300):
    u = span(t, t0, t0 + 0.7)
    if not 0 < u < 1:
        return
    for k in range(n):
        a = k * 2.4
        d = r * eout(u) * (0.5 + 0.5 * ((k * 37) % 10) / 10)
        s = 15 * (1 - u) + 2
        cv.c.save()
        cv.c.translate(x + math.cos(a) * d, y + math.sin(a) * d)
        cv.c.rotate(u * 4 + k)
        for q in range(2):
            cv.c.rotate(math.pi / 2)
            cv.ellipse(0, 0, s * 1.6, s * 0.35)
            cv.fill(["#FFD23F", "#FFFFFF", "#FF86B8"][k % 3], 1 - u * 0.5)
        cv.c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    cam = key(t, [(0, (520, GY - 300, 1.12)), (GRAB - 0.2, (520, GY - 300, 1.12)), (GRAB + 0.1, (600, GY - 330, 1.35)), (GONE, (600, GY - 330, 1.35)),
                  (GONE + 0.3, (560, GY - 260, 1.25)), (SHOW - 0.1, (520, GY - 260, 1.25)), (SHOW + 0.3, (540, GY - 330, 1.15))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [P4 + 0.25, GRAB, GRAB + 0.4, GONE, SHOW], 15), t)
    cv.vgrad("#2B1246", "#5B1F5E")
    c.save()
    cm.apply(c, 0.6)
    for k in range(-5, 18):                               # stage curtain
        g = cairo.LinearGradient(k * 110, 0, k * 110 + 110, 0)
        g.add_color_stop_rgba(0, *hexc("#3A1560"))
        g.add_color_stop_rgba(0.5, *hexc("#7A35B0"))
        g.add_color_stop_rgba(1, *hexc("#3A1560"))
        c.rectangle(k * 110, -300, 111, GY + 300)
        c.set_source(g)
        c.fill()
    for k in range(-3, 12):
        cv.ellipse(k * 170, GY - 1190, 100, 80)
        cv.fill("#FFD23F" if k % 2 else "#E0A82A")
    c.restore()
    c.move_to(200, -50)                                    # spotlight
    c.line_to(120, 1700)
    c.line_to(1000, 1700)
    c.line_to(420, -50)
    c.close_path()
    cv.fill("#FFF3C0", 0.13)
    c.save()
    cm.apply(c)
    c.rectangle(-1200, GY, 3600, 1300)
    cv.fill("#8A4A2C")
    for k in range(-8, 18):
        c.move_to(540 + (k - 5) * 150, GY)
        c.line_to(540 + (k - 5) * 330, GY + 900)
        cv.stroke("#6A3319", 5)
    # the round table with a cloth of stars
    ty = GY - 130
    c.move_to(TX - 220, ty)
    c.line_to(TX - 250, GY + 40)
    c.curve_to(TX - 100, GY + 80, TX + 100, GY + 80, TX + 250, GY + 40)
    c.line_to(TX + 220, ty)
    c.close_path()
    cv.fill("#2F4FB8")
    for q in range(5):
        cv.ellipse(TX - 170 + q * 85, GY - 50 + 36 * (q % 2), 11, 11)
        cv.fill("#FFD23F")
    cv.ellipse(TX, ty, 226, 44)
    cv.fill("#3F66DB")
    hy = ty + 8
    mouth_y = hy - 232
    big = ease(span(t, P4 + 0.05, P4 + 0.4))
    wob = 0.07 * math.sin(t * 46) if GRAB - 0.5 < t < GONE + 0.25 or SHOW - 0.6 < t < SHOW else 0
    # where he stands
    mx = 215
    f = dict(mouth="grin", look=(0.7, -0.3))
    x, y, sq, rot, r = mx, GY + 30, 1.0, 0.0, 130
    for p in (P1, P2, P3, P4):
        if p - 0.3 <= t < p:
            sq = 1 - 0.2 * ease((t - p + 0.3) / 0.3)
            f = dict(mouth="flat", brows=0.5, look=(1, -0.2), squint=0.3)
        if p <= t < p + 0.35:
            sq = 1 + 0.22 * math.sin((t - p) / 0.35 * math.pi)
            f = dict(mouth="grin", squint=1.0)
    hat(cv, TX, hy, 1.0, wob, back_only=True)
    # rabbit
    if P1 <= t:
        u = span(t, P1, P1 + 0.55)
        rx, ry = TX, lerp(mouth_y + 130, mouth_y + 60, 1)
        if t < P2 - 0.3:
            ry = lerp(mouth_y + 260, mouth_y + 40, back(u))
        q = span(t, P2 - 0.35, P2)
        if t >= P2 - 0.35:
            rx, ry = lerp(TX, 905, q), lerp(mouth_y + 40, GY + 30, q) - 200 * math.sin(q * math.pi)
        bow = t >= SHOW - 0.55
        rf = dict(mouth="smile", look=(-0.6, 0))
        if GRAB <= t < GONE + 0.4:
            rf = dict(mouth="o", wide=0.9, open_=0.5, look=(-1, 0))
        if GONE + 0.4 <= t < SHOW - 0.5:
            rf = dict(mouth="smile", look=(0, 0.2), squint=0.3)
        if t >= SHOW - 0.5:
            rf = dict(mouth="grin", look=(-0.8, -0.3)) if t < SHOW + 0.1 else dict(mouth="grin", squint=1.0)
        if t >= P2:
            hp = 30 * abs(math.sin(t * 6)) if (P2 < t < GRAB or t > SHOW) else 0
            rabbit(cv, rx, ry - hp, 1.0, t, rf, bow)
        else:
            c.save()
            c.rectangle(TX - 400, mouth_y - 900, 800, 900 + 12)
            if t < P2 - 0.35:
                c.clip()
            c.new_path()
            rabbit(cv, rx, ry, 1.0, t, dict(mouth="grin", squint=1.0 if u > 0.6 else 0), False)
            c.restore()
    if t >= P2:                                            # dove circles and then sits on the curtain rail
        u = t - P2
        a = -math.pi / 2 + u * 2.6
        dr = 330 * ease(min(1, u / 0.6))
        dx, dy = TX - 60 + dr * math.cos(a), mouth_y - 330 * ease(min(1, u / 0.5)) + 90 * math.sin(a)
        if u < 9:
            dove(cv, dx, dy, t, 0.9)
    if P3 <= t < P4 + 0.3:                                 # scarves on a string, out of the hat and into his hands
        u = span(t, P3, P3 + 1.1)
        out = ease(span(t, P4, P4 + 0.3))
        n = int(1 + 13 * u)
        for q in range(n):
            s0 = q / 13
            px = lerp(TX, 250, s0)
            py = mouth_y - 420 * math.sin(s0 * math.pi) + 30 * math.sin(t * 8 + q) + 700 * out
            c.save()
            c.translate(px, py)
            c.rotate(0.5 * math.sin(t * 6 + q))
            c.move_to(-36, -24)
            c.line_to(36, -24)
            c.line_to(0, 46)
            c.close_path()
            cv.fill(["#FF5F6D", "#FFD23F", "#5FD3E8", "#7BE08F", "#FF9A3C"][q % 5])
            c.restore()
    if t >= P4:                                            # a bigger hat comes out and lands on his head
        u = span(t, P4, P4 + 0.5)
        hx, hyy = lerp(TX, mx, u), lerp(mouth_y + 60, GY - 190, u) - 360 * math.sin(u * math.pi)
        if t < GRAB:
            hat_on = (hx, hyy, lerp(0.4, 1.05, u))
        elif t < GONE:
            v = span(t, GRAB + 0.1, GONE)
            hat_on = (mx - 130 * v, GY - 190 + (190 + 40) * v * v - 300 * v * (1 - v), 1.05)
        else:
            hat_on = (mx - 130, GY + 40, 1.05)
    # he leans into the hat, something grabs him
    if P4 + 0.55 <= t < GRAB - 0.5:
        f = dict(mouth="grin", look=(0.6, -0.9), wide=0.3)
    if GRAB - 0.5 <= t < GRAB:
        f = dict(mouth="o", open_=0.2, wide=0.6, look=(1, -0.4))
    if GRAB <= t < GONE:
        u = span(t, GRAB, GRAB + 0.45)
        v = span(t, GRAB + 0.5, GONE)
        x = lerp(mx, TX - 60, ease(u))
        y = lerp(GY + 30, mouth_y + 30, ease(u)) - 170 * math.sin(u * math.pi)
        x = lerp(x, TX, v)
        y += 260 * v * v
        rot = 0.9 * ease(u) + 2.24 * v
        sq = 1 + 0.7 * v
        r = 130 - 38 * v
        f = dict(mouth="o", wide=1.0, open_=1.2, brows=-0.8, look=(0, 1))
    if t < GONE:
        if GRAB + 0.3 <= t:
            c.save()
            c.rectangle(-500, -1000, 2200, 1000 + mouth_y + 10)
            c.clip()
        jelly2(cv, x, y, r, GREEN, t, squash=sq, rot=rot, wob=0.4, face=f, ground=GY + 30 if t < GRAB else None)
        if GRAB + 0.3 <= t:
            c.restore()
        if t < GRAB - 0.3:                                 # his bow tie
            for sd in (-1, 1):
                c.move_to(x, GY + 4)
                c.line_to(x + sd * 44, GY - 18)
                c.line_to(x + sd * 44, GY + 26)
                c.close_path()
                cv.fill("#FF3E55")
            cv.ellipse(x, GY + 4, 11, 11)
            cv.fill("#B81F35")
    if t >= SHOW:                                          # the rabbit's first trick: him
        u = span(t, SHOW, SHOW + 0.4)
        yy = lerp(mouth_y + 250, mouth_y + 20, back(u))
        c.save()
        c.rectangle(TX - 500, mouth_y - 1000, 1000, 1000 + 12)
        c.clip()
        jelly2(cv, TX, yy, 104, GREEN, t, squash=1 + 0.15 * math.sin(t * 9) * (1 - u) , wob=0.6, rot=0.08 * math.sin(t * 8),
               face=dict(mouth="o", wide=1.0, open_=0.6, look=(0.9, 0)) if t < SHOW + 1.1 else dict(mouth="grin", squint=0.7, look=(0.9, 0)))
        for sd in (-1, 1):                                 # with rabbit ears
            c.save()
            c.translate(TX + sd * 40, yy - 190)
            c.rotate(sd * 0.2 + 0.08 * math.sin(t * 8 + sd))
            cv.ellipse(0, -56, 20, 66)
            cv.fill("#FFFFFF")
            cv.ellipse(0, -52, 10, 48)
            cv.fill("#FFB3C7")
            c.restore()
        c.restore()
    hat(cv, TX, hy, 1.0, wob, front_only=True)
    if t >= P4:
        hx, hyy, hs = hat_on
        c.save()                                           # right way up on his head: flipped
        c.translate(hx, hyy)
        c.scale(1, -1)
        c.translate(0, 230 * hs * 0.62)
        hat(cv, 0, 0, hs * 0.62)
        c.restore()
    for p in (P1, P2, P3, P4, SHOW):
        spark(cv, TX, mouth_y - 60, p, t)
    spark(cv, TX, mouth_y - 20, GONE, t, 26, 420)
    if t > SHOW:
        confetti(cv, SHOW + 0.1, t, 50, 0, W, 300)
    c.restore()
    vignette(cv, 0.35)
    headline(cv, t, [(0, "4 MAGIC TRICKS", "#FFFFFF"), (P1, "1: A RABBIT", "#FFB3C7"), (P2, "2: A DOVE", "#FFFFFF"), (P3, "3: SCARVES", "#5FD3E8"),
                     (P4, "4: A BIGGER HAT", "#FFD23F"), (GRAB, "WAIT WHAT", "#FF8A95"), (GONE, "...", "#FFFFFF"), (SHOW, "NEW MAGICIAN", "#FFD23F")])
    return cv


def sound(path):
    b = new_buf(END)
    drum = lambda a, z: [place(b, noise(int(0.05 * SR), 3, q) * env(int(0.05 * SR), 0.001, 0.02) * (0.12 + 0.12 * (a + q * 0.055 - a) / (z - a)),
                               a + q * 0.055) for q in range(int((z - a) / 0.055))]
    s = 0
    for k, p in enumerate((P1, P2, P3, P4)):
        drum(max(s, p - 0.9), p)
        place(b, pop(0.5), p)
        place(b, chord([note(60 + 2 * k), note(64 + 2 * k), note(67 + 2 * k), note(72 + 2 * k)], 0.7, "bell", 0.1), p + 0.02)
        bed(b, p + 0.25, p + 0.9, [72 + 2 * k, 76 + 2 * k, 79 + 2 * k], 0.12, "mallet", 0.08)
        s = p + 0.7
    bed(b, 0, 0.5, [60, 64, 67, 72], 0.11, "mallet", 0.1)
    for q in range(8):
        place(b, tone(900 + 200 * (q % 2), 0.05, "sine", 0.06), P2 + 0.1 + q * 0.09)
    for q in range(12):
        place(b, tone(500 + q * 60, 0.07, "sine", 0.07, 700 + q * 60), P3 + q * 0.09)
    for q in range(6):
        place(b, tone(70, 0.12, "sine", 0.35, 50), GRAB - 0.5 + q * 0.085)
    place(b, tone(250, 0.5, "sine", 0.3, 1100), GRAB)
    place(b, whoosh(0.6, 0.5), GRAB + 0.3)
    place(b, pop(0.7), GONE)
    for q in range(5):
        place(b, tone(note(96 - q * 2), 0.5, "bell", 0.05), GONE + 0.1 + q * 0.07)
    place(b, tick(0.4), GONE + 0.65)
    place(b, tone(600, 0.12, "sine", 0.12, 800), SHOW - 0.55)
    drum(SHOW - 0.5, SHOW)
    place(b, pop(0.6), SHOW)
    place(b, chord([note(65), note(69), note(72), note(77)], 1.8, "bell", 0.12), SHOW + 0.02)
    bed(b, SHOW + 0.2, END, [77, 81, 84, 81, 79, 82, 86, 82], 0.13, "mallet", 0.1, [41, 46])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
