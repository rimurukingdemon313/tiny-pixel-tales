"""HOW SPICY: five peppers in a row on the counter. 1: nothing. 2: pink cheeks. 3: steam from the ears. 4: he turns red and runs in place.
5 glows. He eats it... nothing. A hiccup. A huge flame. Next to him sits a small dragon who has never managed a spark: "Teach me."
Shape: levels on a meter."""
from kit3 import *

END = 11.6
GY = 1470
L = [0.9, 2.1, 3.4, 4.9]
FIVE, EAT, FIRE, SHOW, TRY = 6.4, 7.0, 8.0, 9.1, 10.1
PC = ["#8FD66B", "#F4C93A", "#FF9A3C", "#F2453D", "#7A1FE0"]
META = dict(
    title="5 peppers, 1 jelly, level 5 is a mistake 🌶️",
    description="Level 1 is easy. Level 3 hurts. Level 5 glows in the dark. And somebody next to him is taking notes.",
    tags=["jelly", "spicy challenge", "hot pepper", "levels", "dragon", "challenge", "food", "funny animation", "unexpected", "shorts"])


def pepper(cv, x, y, s, k, t, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if k == 4:
        r = 110 + 12 * math.sin(t * 9)
        c.set_source(cv.rgrad(0, 0, r, "#FF6BFF", "#FF6BFF", 0.65, 0.0))
        c.arc(0, 0, r, 0, TAU)
        c.fill()
    c.move_to(-26, -44)
    c.curve_to(-46, 0, -24, 46, 16, 72)
    c.curve_to(8, 40, 44, 6, 26, -44)
    c.curve_to(12, -56, -12, -56, -26, -44)
    cv.fill(PC[k], keep=True)
    cv.stroke(mix(PC[k], "#1C1326", 0.4), 5)
    c.move_to(-14, -26)
    c.curve_to(-22, 0, -16, 20, -6, 34)
    cv.stroke("#FFFFFF", 8, 0.6)
    c.move_to(0, -50)
    c.curve_to(0, -68, 10, -76, 20, -80)
    cv.stroke("#3E8A3A", 11)
    cv.ellipse(0, -50, 24, 9)
    cv.fill("#4BAE57")
    c.restore()


def flame(cv, x, y, ln, t, d=1, s=1.0):
    c = cv.c
    for col, w, l in (("#FF5A2A", 1.0, 1.0), ("#FF9A3C", 0.7, 0.85), ("#FFE25A", 0.42, 0.66), ("#FFFFFF", 0.18, 0.4)):
        q = ln * l
        ww = 130 * w * s
        c.move_to(x, y)
        c.curve_to(x + d * q * 0.3, y - ww * 0.5, x + d * q * 0.55, y - ww * (1.3 + 0.15 * math.sin(t * 31)), x + d * q * (0.97 + 0.03 * math.sin(t * 40)), y - ww * 0.55 + 24 * math.sin(t * 27))
        c.curve_to(x + d * q * 0.8, y - ww * 0.2, x + d * q * 0.9, y + ww * 0.2, x + d * q * 0.93, y + ww * 0.5 + 20 * math.sin(t * 33))
        c.curve_to(x + d * q * 0.55, y + ww * (1.2 + 0.12 * math.sin(t * 29)), x + d * q * 0.3, y + ww * 0.5, x, y)
        cv.fill(col)


def dragon(cv, x, y, t, face, puff=0.0, hop=0.0):
    c = cv.c
    col = "#8E6BE8"
    y -= hop
    c.move_to(x + 70, y - 30)
    c.curve_to(x + 190, y + 10, x + 210, y - 70, x + 180 + 14 * math.sin(t * 4), y - 130)
    cv.stroke(col, 34)
    c.save()
    c.translate(x + 180 + 14 * math.sin(t * 4), y - 135)
    c.move_to(-34, 10)
    c.line_to(0, -44)
    c.line_to(34, 10)
    c.close_path()
    cv.fill("#FFB347")
    c.restore()
    for s in (-1, 1):                                        # wings
        c.save()
        c.translate(x + s * 84, y - 120)
        c.rotate(s * (0.2 + 0.25 * math.sin(t * 7)))
        c.move_to(0, 20)
        c.line_to(s * 90, -60)
        c.line_to(s * 76, -10)
        c.line_to(s * 100, 14)
        c.line_to(s * 50, 20)
        c.close_path()
        cv.fill("#FFB347")
        c.restore()
    for k in (-1, 0, 1):
        c.move_to(x + k * 36 - 17, y - 196 + 12 * abs(k))
        c.line_to(x + k * 36, y - 246 + 20 * abs(k))
        c.line_to(x + k * 36 + 17, y - 196 + 12 * abs(k))
        c.close_path()
        cv.fill("#FFB347")
    jelly2(cv, x, y, 106, col, t, wob=0.2, face=face, ground=GY)
    cv.ellipse(x, y - 30, 48, 28)
    cv.fill("#E9DCFF", 0.5)
    for s in (-1, 1):
        cv.rrect(x + s * 50 - 26, y - 12, 52, 26, 13)
        cv.fill(mix(col, "#1C1326", 0.12))


def scene(t):
    cv = Canvas()
    c = cv.c
    hot = key(t, [(0, 0), (L[1], 0.1), (L[2], 0.35), (L[3], 0.65), (FIVE, 0.6), (EAT + 0.2, 0.2), (FIRE - 0.05, 0.2), (FIRE, 1), (SHOW, 0.6), (END, 0.3)])
    cam = key(t, [(0, (540, 1150, 1.08)), (L[0], (480, 1200, 1.2)), (L[3], (480, 1200, 1.25)), (FIVE, (540, 1200, 1.22)), (EAT + 0.3, (400, 1250, 1.55)), (FIRE - 0.05, (400, 1250, 1.65)), (FIRE + 0.1, (540, 1130, 1.0)),
                  (SHOW - 0.1, (540, 1130, 1.0)), (SHOW + 0.3, (640, 1230, 1.3)), (TRY, (600, 1230, 1.25)), (END, (600, 1210, 1.2))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [L[2] + 0.35, L[3] + 0.35], 12) + (16 if FIRE < t < FIRE + 0.9 else 0), t)
    c.save()
    cm.apply(c)
    c.rectangle(-700, -500, 2600, 2100)
    cv.fill(mix("#F2B04E", "#C2362A", hot))
    for k in range(-5, 15):                                  # papel picado style flags are avoided: plain lamps
        for j in range(-3, 10):
            cv.rrect(k * 150 + 6, j * 150 + 6, 138, 138, 16)
            cv.fill(mix("#F7C46E", "#DB5138", hot), 0.7)
    for k in range(4):
        x = 80 + k * 310
        c.move_to(x, -500)
        c.line_to(x, 560)
        cv.stroke("#1C1326", 7)
        cv.ellipse(x, 600, 70, 44)
        cv.fill("#FFD98A")
        c.set_source(cv.rgrad(x, 620, 260, "#FFE9A8", "#FFE9A8", 0.35, 0))
        c.arc(x, 620, 260, 0, TAU)
        c.fill()
    # level meter
    lvl = sum(1 for q in L if t >= q + 0.3) + (1 if t >= EAT + 0.3 else 0)
    cv.rrect(108, 720, 70, 520, 35)
    cv.fill("#FFFFFF")
    for k in range(5):
        cv.rrect(120, 1130 - k * 98, 46, 88, 18)
        cv.fill(PC[k] if k < lvl else "#DADDE8")
    c.rectangle(-700, GY - 10, 2600, 60)
    cv.fill("#F2C48A")
    c.rectangle(-700, GY + 50, 2600, 900)
    cv.fill("#B5633C")
    for k in range(-4, 12):
        cv.rrect(k * 190, GY + 90, 168, 420, 16)
        cv.fill("#C77A4C")
    # peppers still waiting, in front of the counter edge
    eaten = sum(1 for q in L if t >= q) + (1 if t >= EAT - 0.3 else 0)
    for k in range(5):
        if k >= eaten:
            px = 190 + k * 165
            bump = 20 * abs(math.sin(t * 8)) if k == eaten else 0
            cv.rrect(px - 62, GY + 190, 124, 26, 13)
            cv.fill("#FFFFFF")
            pepper(cv, px, GY + 128 - bump, 0.92, k, t, 0.1 * math.sin(t * 5 + k))
            words(cv, str(k + 1), px, GY + 262, 50, "#FFFFFF")
    x, y, r, sq = 360, GY, 128, 1.0
    f, col, hop = dict(mouth="grin", look=(0.3, 0.9)), GREEN, 0
    for k, q in enumerate(L):                                # throw, chew, react
        if t >= q:
            a = t - q
            nx = (L + [FIVE])[k + 1]
            if a < 0.3:
                f = dict(mouth="o", open_=1.5, look=(0.3, 0.5))
                v = a / 0.3
                pepper(cv, lerp(190 + k * 165, x, v), lerp(GY + 128, y - 90, v) - 260 * math.sin(v * math.pi), 0.92 * (1 - 0.35 * v), k, t, v * 6)
            elif a < 0.5:
                f = dict(mouth="flat", squint=0.8)
                sq = 1 - 0.1 * math.sin(a * 60)
            elif k == 0:
                f = dict(mouth="grin", look=(1, 0), brows=0.3)
            elif k == 1:
                f = dict(mouth="smile", look=(0, 0), wide=0.4, sweat=0.7)
                col = mix(GREEN, YELLOW, 0.35)
            elif k == 2:
                f = dict(mouth="sour", wide=1.0, brows=-0.7, sweat=1.0)
                col = mix(YELLOW, ORANGE, span(a, 0.5, 0.7))
                sq = 1 + 0.05 * math.sin(t * 44)
            else:
                f = dict(mouth="o", open_=1.3, wide=1.0, brows=-1.0, tear=1.0, sweat=1.0)
                col = mix(ORANGE, "#F2352D", span(a, 0.5, 0.7))
                hop = 70 * abs(math.sin(t * 17))
                x += 30 * math.sin(t * 21)
            if k == 2 and a < 0.5:
                col = mix(GREEN, YELLOW, 0.35)
            if k == 3 and a < 0.5:
                col = ORANGE
    if t >= FIVE:
        col, hop, x = mix(ORANGE, YELLOW, 0.6), 0, 360
        f = dict(mouth="flat", look=(1, 0.8), brows=0.9)
        if t >= EAT - 0.3:
            v = span(t, EAT - 0.3, EAT)
            if v < 1:
                f = dict(mouth="o", open_=1.5)
                pepper(cv, lerp(850, x, v), lerp(GY + 128, y - 90, v) - 280 * math.sin(v * math.pi), 0.9 * (1 - 0.3 * v), 4, t, v * 6)
            else:
                f = dict(mouth="flat", look=(0, 0)) if t < EAT + 0.45 else dict(mouth="smile", look=(1, 0))
                col = GREEN
        if EAT + 0.75 < t < FIRE:
            f = dict(mouth="o", wide=1.0, open_=0.1)
            sq = 1 + 0.22 * math.sin(span(t, EAT + 0.75, EAT + 0.9) * math.pi)
            col = mix(GREEN, "#9A3CFF", span(t, EAT + 0.85, FIRE))
        if FIRE <= t < SHOW:
            col = mix("#FF4A2A", "#9A3CFF", 0.5 + 0.5 * math.sin(t * 30))
            f = dict(mouth="o", open_=1.8, wide=1.0, brows=-1.0)
            sq = 1 + 0.06 * math.sin(t * 50)
        if t >= SHOW:
            col = mix("#FF7A3C", GREEN, span(t, SHOW, SHOW + 0.6))
            f = dict(mouth="flat", squint=0.5, look=(1, 0)) if t < TRY else dict(mouth="o", wide=0.8, open_=0.3, look=(1, 0))
    if L[2] + 0.5 < t < L[3] or L[3] + 0.5 < t < FIVE:       # steam from both sides
        for s in (-1, 1):
            for k in range(6):
                v = (t * 2.6 + k / 6) % 1
                cv.ellipse(x + s * (110 + 190 * v), y - 130 - 60 * v, 16 + 32 * v, 14 + 28 * v)
                cv.fill("#FFFFFF", 0.85 * (1 - v))
    # the little dragon, who has been watching all along
    df = dict(mouth="o", open_=0.2, look=(-1, 0), wide=0.4)
    dh = 0
    if t >= FIVE:
        df = dict(mouth="flat", look=(-1, 0), wide=0.9)
    if t >= FIRE:
        df = dict(mouth="o", wide=1.0, open_=1.0, look=(-0.6, -0.6))
    if t >= SHOW:
        df = dict(mouth="grin", wide=1.0, look=(-1, 0))
        dh = 50 * abs(math.sin(t * 10))
    if t >= TRY:
        u = t - TRY
        dh = 0
        df = dict(mouth="o", open_=1.0, squint=0.9, brows=0.6) if u < 0.7 else dict(mouth="sad", look=(-1, 0), brows=-0.6) if u < 0.0 else dict(mouth="grin", squint=0.8)
    dx = 770
    dragon(cv, dx, GY, t, df, 0, dh)
    jelly2(cv, x, y - hop, r, col, t, squash=sq, wob=0.3, face=f, ground=GY)
    if FIRE <= t < SHOW - 0.05:
        u = back(span(t, FIRE, FIRE + 0.15)) * (1 - span(t, SHOW - 0.2, SHOW - 0.05))
        c.save()
        c.translate(x + 30, y - 118)
        c.rotate(-0.95)
        flame(cv, 0, 0, 1150 * u + 1, t, 1, 1.25)
        c.restore()
    if t >= SHOW + 0.15 and t < TRY:
        p = back(span(t, SHOW + 0.15, SHOW + 0.3))
        cv.rrect(760 - 190 * p, 1120 - 52 * p, 380 * p, 104 * p, 46 * p)
        cv.fill("#FFFFFF")
        words(cv, "TEACH ME!", 760, 1120, 58 * p + 1, "#6A45D0")
    if t >= TRY + 0.35:                                      # first spark: a small heart-sized flame that toasts a marshmallow
        u = back(span(t, TRY + 0.35, TRY + 0.5))
        flame(cv, dx - 30, GY - 92, 120 * u + 1, t, -1, 0.32)
        confetti(cv, TRY + 0.45, t, 40, 100, 1000, 500)
    if t >= SHOW + 0.3:                                      # black ceiling lamp smoke
        for k in range(5):
            v = ((t - SHOW) * 0.8 + k / 5) % 1
            cv.ellipse(x + 30 * math.sin(k * 2 + t * 2), y - 250 - 240 * v, 20 + 26 * v, 18 + 22 * v)
            cv.fill("#3A3048", 0.5 * (1 - v))
    c.restore()
    vignette(cv, 0.3)
    headline(cv, t, [(0, "HOW SPICY CAN HE GO?", "#FFFFFF"), (L[0], "LEVEL 1: EASY", "#B9F58A"), (L[1], "LEVEL 2: OK...", "#FFE27A"), (L[2], "LEVEL 3: HOT", "#FFB36B"), (L[3], "LEVEL 4: HELP!", "#FF8A80"), (FIVE, "LEVEL 5...", "#E29CFF"),
                     (EAT + 0.1, "...NOTHING?", "#FFFFFF"), (EAT + 0.75, "HIC!", "#E29CFF"), (FIRE, "LEVEL 5!!!", "#FFD23F"), (SHOW, "HE SAW IT ALL", "#D9C4FF"), (TRY + 0.35, "HIS FIRST SPARK!", "#FFD23F")], 82)
    return cv


def sound(path):
    b = new_buf(END)
    for k, q in enumerate(L + [FIVE]):
        a = ([0] + [x + 0.5 for x in L])[k]
        st = [0.17, 0.16, 0.14, 0.115, 0.085][k]
        bed(b, a, q, [note_ + k for note_ in (57, 60, 64, 62, 60, 64, 67, 64)], st, "pluck", 0.14, [45 + k, 40 + k])
    for k, q in enumerate(L + [EAT - 0.3]):
        place(b, whoosh(0.28, 0.35), q)
        for j in range(3):
            place(b, noise(int(0.05 * SR), 4, j) * np.hanning(int(0.05 * SR)) * 0.7, q + 0.3 + j * 0.07)
        place(b, tone([500, 540, 600, 700, 400][k], 0.25, "bell", 0.15), q + 0.52)
    place(b, noise(int(0.8 * SR), 2, 2) * np.hanning(int(0.8 * SR)) * 0.3, L[2] + 0.5)
    place(b, tone(1500, 0.7, "sine", 0.07, 2300), L[2] + 0.5)
    for k in range(5):
        place(b, tone(700, 0.16, "square", 0.06, 1000), L[3] + 0.5 + k * 0.18)
    for k in range(3):
        place(b, tone(55, 0.25, "sine", 0.35, 48), FIVE + k * 0.2)
    place(b, tone(600, 0.13, "sine", 0.32, 1300), EAT + 0.75)
    n = int((SHOW - FIRE) * SR)
    place(b, noise(n, 14, 9) * np.minimum(1, np.linspace(0, 14, n)) * np.linspace(1, 0.4, n) * 1.0, FIRE)
    place(b, tone(90, 1.0, "square", 0.1, 60), FIRE)
    place(b, chord([note(52), note(57), note(64)], 0.8, "square", 0.05), FIRE)
    place(b, noise(int(0.5 * SR), 2, 5) * env(int(0.5 * SR), 0.01, 0.2) * 0.25, SHOW)
    for k in range(3):
        place(b, tone([700, 620, 880][k], 0.12, "sine", 0.2, [760, 700, 1000][k]), SHOW + 0.15 + k * 0.14)
    bed(b, SHOW + 0.55, TRY, [72, 76, 79, 76], 0.1, "mallet", 0.14)
    place(b, tone(250, 0.35, "sine", 0.2, 700), TRY)
    place(b, noise(int(0.4 * SR), 8, 7) * env(int(0.4 * SR), 0.005, 0.15) * 0.45, TRY + 0.35)
    place(b, chord([note(60), note(64), note(67), note(72), note(76)], 1.2, "bell", 0.13), TRY + 0.4)
    bed(b, TRY + 0.5, END, [72, 76, 79, 84], 0.11, "bell", 0.13, [48, 53])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
