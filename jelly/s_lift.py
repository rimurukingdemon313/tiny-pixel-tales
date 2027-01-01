"""THE ELEVATOR: Mint only wants floor 5, bed. Floor 1 is the sea. Floor 2 is upside down. Floor 3 is the moon. Floor 4
is... him, in an elevator, looking just as surprised. Floor 5: his bed at last, he jumps in, and the bed goes DING and
starts to go up. Shape: floors, each door a surprise."""
from kit3 import *

END = 11.6
GY = 1440
OPEN = [1.1, 3.0, 4.9, 6.8, 8.7]               # doors start to open
HOLD = 1.15
BED = OPEN[4] + 0.9
DING = BED + 0.9
META = dict(
    title="He just wants floor 5 🛗 (every door is wrong)",
    description="One tired jelly, one strange elevator. Floor 5 is his bed. First he has to survive floors 1 to 4.",
    tags=["jelly", "elevator", "strange floors", "surreal", "bedtime", "guess what's next", "funny animation", "twist ending", "shorts"])


def door(t):
    v = 0.0
    for k, o in enumerate(OPEN):
        v = max(v, back(span(t, o, o + 0.3), 0.8) * (1 - ease(span(t, o + HOLD, o + HOLD + 0.25)) if k < 4 else 1))
    return v


def world(cv, k, t, u):
    """What is behind the door, drawn around (540, GY). u = seconds since it opened."""
    c = cv.c
    if k == 0:                                               # the sea
        c.rectangle(0, 0, W, H)
        g = cairo.LinearGradient(0, 500, 0, GY)
        g.add_color_stop_rgba(0, *hexc("#3FC3E8"))
        g.add_color_stop_rgba(1, *hexc("#0C4E8F"))
        c.set_source(g)
        c.fill()
        for q in range(14):
            cv.ellipse(300 + (q * 83) % 480, GY - ((t * 260 + q * 120) % 900), 10 + q % 3 * 6, 10 + q % 3 * 6)
            cv.stroke("#FFFFFF", 4, 0.7)
        for q, (fx, fy, s, col) in enumerate(((1, 1120, 1.0, ORANGE), (-1, 960, 0.7, YELLOW), (1, 820, 0.6, PINK))):
            x = 540 - fx * (420 - 560 * u)
            c.save()
            c.translate(x, fy + 14 * math.sin(t * 6 + q))
            c.scale(s * fx, s)
            c.move_to(-70, 0)
            c.line_to(-130, -50 + 12 * math.sin(t * 14))
            c.line_to(-130, 50 + 12 * math.sin(t * 14))
            c.close_path()
            cv.fill(col)
            cv.ellipse(0, 0, 90, 58)
            cv.fill(col)
            cv.ellipse(44, -12, 17, 19)
            cv.fill("#FFFFFF")
            cv.ellipse(49, -11, 9, 11)
            cv.fill("#1C1326")
            c.restore()
        for q in range(5):
            x = 320 + q * 110
            c.move_to(x, GY)
            c.curve_to(x - 50 * math.sin(t * 3 + q), GY - 90, x + 50 * math.sin(t * 3 + q), GY - 170, x, GY - 240)
            cv.stroke("#2FA36B", 22)
    elif k == 1:                                             # a living room, upside down
        c.rectangle(0, 0, W, H)
        cv.fill("#FFD9E6")
        c.rectangle(0, 0, W, 640)
        cv.fill("#B9784C")
        c.save()
        c.translate(540, 640)
        c.scale(1, -1)
        cv.rrect(-190, -170, 300, 170, 40)
        cv.fill("#5FA8D3")
        cv.rrect(-210, -110, 340, 110, 36)
        cv.fill("#4A90BC")
        cv.rrect(170, -320, 14, 320, 4)
        cv.fill("#5A4030")
        c.move_to(110, -300)
        c.line_to(244, -300)
        c.line_to(210, -400)
        c.line_to(144, -400)
        c.close_path()
        cv.fill("#FFE27A")
        jelly2(cv, -40, -105, 84, PINK, t, wob=0.3, face=dict(mouth="grin", look=(0, -1)))
        c.restore()
        cv.ellipse(540, GY - 50, 60, 20)                      # the ceiling lamp stands on the floor
        cv.fill("#FFF3C0")
        cv.rrect(534, GY - 40, 12, 40, 3)
        cv.fill("#5A4030")
        a = (t * 1.2) % 1                                     # tea falling up
        cv.ellipse(660, GY - 200 - 500 * a, 12, 18)
        cv.fill("#8A5A30", 1 - a)
    elif k == 2:                                             # the moon
        c.rectangle(0, 0, W, H)
        cv.fill("#0A0E26")
        for q in range(40):
            cv.ellipse(260 + (q * 97) % 560, 480 + (q * 61) % 760, 2 + q % 4, 2 + q % 4)
            cv.fill("#FFFFFF", 0.5 + 0.5 * math.sin(t * 4 + q) ** 2)
        cv.ellipse(680, 760, 110, 110)
        cv.fill("#4FA3F0")
        cv.ellipse(650, 740, 46, 34)
        cv.fill("#6FCF7A")
        cv.ellipse(718, 800, 36, 28)
        cv.fill("#6FCF7A")
        cv.ellipse(540, GY + 120, 620, 240)
        cv.fill("#C9CBD8")
        for q in range(5):
            cv.ellipse(330 + q * 110, GY - 50 + 30 * (q % 2), 42, 13)
            cv.fill("#A6A9BC")
        yy = GY - 110 - 240 * abs(math.sin(u * 1.8))          # an alien bouncing slowly
        cv.ellipse(440, yy, 54, 66)
        cv.fill(PURPLE)
        cv.ellipse(440, yy - 14, 32, 34)
        cv.fill("#FFFFFF")
        cv.ellipse(448, yy - 10, 17, 19)
        cv.fill("#1C1326")
        c.move_to(414, yy + 30)
        c.curve_to(430, yy + 46, 450, yy + 46, 466, yy + 30)
        cv.stroke("#1C1326", 6)
        for sd in (-1, 1):
            c.move_to(440 + sd * 20, yy - 60)
            c.line_to(440 + sd * 36, yy - 110)
            cv.stroke(PURPLE, 8)
            cv.ellipse(440 + sd * 36, yy - 114, 11, 11)
            cv.fill(YELLOW)
    elif k == 3:                                             # an elevator with him in it
        c.rectangle(0, 0, W, H)
        cv.fill("#8D97B5")
        for q in range(4):
            cv.rrect(330 + q * 110, 560, 96, GY - 620, 10)
            cv.fill("#A3ADCA")
        c.rectangle(0, GY - 50, W, 400)
        cv.fill("#5F6885")
        hop = 80 * abs(math.sin(u * 7)) if 0.35 < u < 0.8 else 0
        jelly2(cv, 540, GY - 20 - hop, 105, GREEN, t, wob=0.35, ground=GY - 20,
               face=dict(mouth="o", wide=1.0, open_=0.9, brows=-0.6, look=(0, 0.3)))
    else:                                                    # his bedroom
        c.rectangle(-400, 0, W + 800, H)
        cv.fill("#3B3F7A")
        for q in range(26):
            cv.ellipse((q * 131) % W, 430 + (q * 77) % 560, 4, 4)
            cv.fill("#FFE9A0", 0.7)
        cv.ellipse(770, 720, 74, 74)
        cv.fill("#FFF3C0")
        cv.ellipse(740, 700, 66, 66)
        cv.fill("#3B3F7A")
        c.rectangle(-400, GY - 30, W + 800, 600)
        cv.fill("#6A4A7A")


def bedroom_bed(cv, t, lift, front=False):
    c = cv.c
    y = GY + 10 - lift
    if not front:
        cv.rrect(250, y - 330, 60, 330, 24)
        cv.fill("#B9784C")
        cv.rrect(800, y - 220, 50, 220, 22)
        cv.fill("#B9784C")
        cv.rrect(280, y - 170, 550, 100, 34)
        cv.fill("#FFFFFF")
        cv.rrect(310, y - 226, 160, 84, 40)
        cv.fill("#DCEBFF")
    else:
        cv.rrect(430, y - 200, 400, 150, 50)
        c.set_source(cv.rgrad(560, y - 190, 400, "#FF9FC0", "#E2628F", 1, 1))
        c.fill()
        for q in range(3):
            heart(cv, 530 + q * 110, y - 120, 0.5, 0.8, "#FFFFFF")


def scene(t):
    cv = Canvas()
    c = cv.c
    k = max([0] + [i for i, o in enumerate(OPEN) if t >= o])
    u = t - OPEN[k]
    d = door(t)
    moving = not any(o - 0.1 < t < o + HOLD + 0.25 for o in OPEN)
    zoomin = ease(span(t, OPEN[4] + 0.15, BED - 0.1))
    z = key(t, [(0, 1.0), (OPEN[0], 1.06)]) + 0.1 * (0 < u < HOLD and k < 4) * ease(u / 0.5)
    z = lerp(z, 1.55, zoomin) if t > OPEN[4] else z
    if t > DING:
        z = lerp(1.55, 1.3, ease((t - DING) / 0.8))
    cm = Cam(540, lerp(1060, 1180, zoomin) if t > OPEN[4] else 1060, z, 0, 5 if moving and t < OPEN[4] else shake_at(t, [o for o in OPEN] + [DING], 12), t)
    cv.vgrad("#2A2D3E", "#1C1E2C")
    c.save()
    cm.apply(c)
    # behind the door
    c.save()
    if t < BED - 0.3:
        c.rectangle(250, 470, 580, GY - 470 + 10)
        c.clip()
    world(cv, k, t, max(0, u))
    if k == 4:
        lift = 0 if t < DING else 90 * (t - DING) + 260 * max(0, t - DING) ** 2
        bedroom_bed(cv, t, lift)
    c.restore()
    if t < BED - 0.3:
        c.save()
        c.rectangle(250, 470, 580, GY - 470)
        c.clip()
        for sd in (-1, 1):                                    # sliding doors
            x = 250 + (0 if sd < 0 else 290) + sd * 292 * d
            c.rectangle(x, 470, 290, GY - 470)
            g = cairo.LinearGradient(x, 0, x + 290, 0)
            g.add_color_stop_rgba(0, *hexc("#AEB8D0"))
            g.add_color_stop_rgba(0.5, *hexc("#E3E9F5"))
            g.add_color_stop_rgba(1, *hexc("#98A3BF"))
            c.set_source(g)
            c.fill()
            c.move_to(x + (290 if sd < 0 else 0), 470)
            c.line_to(x + (290 if sd < 0 else 0), GY)
            cv.stroke("#5A6380", 6)
        c.restore()
        a = 1 - zoomin * 0.0
        for x0, x1 in ((-600, 250), (830, 1700)):             # the cabin wall round the door
            c.rectangle(x0, -400, x1 - x0, GY + 400)
            cv.fill("#C98F5A", a)
        c.rectangle(-600, -400, 2300, 870)
        cv.fill("#C98F5A", a)
        for q in range(-4, 12):
            if not 230 < q * 130 < 820:
                c.rectangle(q * 130, -400, 6, GY + 400)
                cv.fill("#A87042", 0.6)
        cv.rrect(238, 458, 604, GY - 446, 10)
        cv.stroke("#E8C36A", 22)
        cv.rrect(420, 340, 240, 96, 22)                       # the floor display
        cv.fill("#1C1326")
        fl = k + 1 if t >= OPEN[0] - 0.05 else 0
        nx = sum(1 for o in OPEN if t >= o - 0.05)
        words(cv, "▲ " + str(nx) if moving else str(nx), 540, 388, 74, "#FF6F59")
        c.rectangle(-600, GY, 2300, 900)
        cv.fill("#7A3044")
        c.rectangle(-600, GY, 2300, 14)
        cv.fill("#E8C36A")
        cv.rrect(880, 900, 110, 330, 26)                      # buttons
        cv.fill("#E3E9F5")
        for q in range(5):
            cv.ellipse(935, 945 + q * 60, 22, 22)
            cv.fill("#FFD23F" if q == 0 or nx == 5 - q else "#9AA5C0")
            words(cv, str(5 - q), 935, 945 + q * 60, 26)
    # Mint: seen from the side/back of the cabin, he turns to us when shocked
    faces = [dict(mouth="o", wide=1.0, open_=0.8, look=(0, -1)), dict(mouth="o", wide=0.8, open_=0.4, look=(0, -1), brows=-0.5),
             dict(mouth="flat", look=(-0.5, -0.6), squint=0.4), dict(mouth="o", wide=1.0, open_=0.9, brows=-0.6, look=(0, -0.7)),
             dict(mouth="grin", squint=1.0)]
    x, y, sq, r = 540, GY + 190, 1.0, 120
    f = dict(mouth="flat", blink=(t % 1.1) > 0.45, look=(0, -0.3))
    if OPEN[k] + 0.1 <= t < OPEN[k] + HOLD and k < 4:
        f = faces[k]
        if k == 3 and 0.35 < u < 0.8:
            y -= 80 * abs(math.sin(u * 7))
    elif t > OPEN[0] + HOLD and t < OPEN[4]:
        f = dict(mouth="flat", look=(0.6, -0.4), brows=0.3, squint=0.3) if (t % 0.9) < 0.6 else dict(mouth="flat", blink=True)
    if t < 1.1:
        f = dict(mouth="o" if 0.3 < t < 0.9 else "flat", open_=1.3, blink=True)       # a yawn
    if t >= OPEN[4]:
        f = faces[4]
        q = span(t, OPEN[4] + 0.35, BED)
        x = lerp(540, 430, ease(q))
        y = lerp(GY + 190, GY - 135, q) - 420 * math.sin(q * math.pi)
        r = lerp(120, 92, q)
        if t >= BED:
            sq = 1 - 0.3 * math.exp(-(t - BED) * 6) * math.cos((t - BED) * 20)
            f = dict(mouth="smile", blink=True)
        if t >= DING:
            y -= 90 * (t - DING) + 260 * (t - DING) ** 2
            f = dict(mouth="o", wide=1.0, open_=1.0, look=(0, 1), brows=-0.8)
    jelly2(cv, x, y, r, GREEN, t, squash=sq, wob=0.25, face=f, ground=y if t < OPEN[4] + 0.35 else None)
    if t >= BED - 0.3:
        bedroom_bed(cv, t, 0 if t < DING else 90 * (t - DING) + 260 * (t - DING) ** 2, front=True)
        if t > DING:                                          # the bed has its own elevator light and a shaft
            lf = 90 * (t - DING) + 260 * (t - DING) ** 2
            cv.rrect(470, GY - 440 - lf, 150, 76, 18)
            cv.fill("#1C1326")
            words(cv, "▲ 6", 545, GY - 402 - lf, 54, "#FF6F59")
            for sd in (270, 825):
                c.move_to(sd, GY - lf)
                c.line_to(sd, GY + 30)
                cv.stroke("#8D97B5", 16)
    c.restore()
    vignette(cv, 0.3)
    names = [(0, "FLOOR 5, PLEASE", "#FFFFFF"), (OPEN[0] + 0.15, "FLOOR 1: THE SEA?", "#7FE0FF"), (OPEN[1] + 0.15, "2: UPSIDE DOWN?", "#FFB3CC"),
             (OPEN[2] + 0.15, "3: THE MOON?!", "#D9C6FF"), (OPEN[3] + 0.15, "4: ...ME?!", "#7BE08F"), (OPEN[4] + 0.15, "5: BED!", "#FFD23F"),
             (DING + 0.1, "FLOOR 6?!", "#FF8A95")]
    headline(cv, t, names, 84, 125)
    return cv


def sound(path):
    b = new_buf(END)
    lounge = [60, 64, 67, 69, 67, 64, 62, 65]                 # silly elevator music
    bed(b, 0, OPEN[4], lounge, 0.2, "mallet", 0.075, [36, 43, 41, 43])
    for k, o in enumerate(OPEN):
        place(b, tone(note(84), 0.8, "bell", 0.16), o - 0.1)
        place(b, whoosh(0.35, 0.28), o)
        if k < 4:
            place(b, bonk(0.3), o + HOLD + 0.2)
    for q in range(8):
        place(b, tone(500 + q * 90, 0.07, "sine", 0.09, 900 + q * 60), OPEN[0] + 0.15 + q * 0.11)     # bubbles
    place(b, tone(900, 0.8, "sine", 0.13, 250), OPEN[1] + 0.15)
    for q in range(6):
        place(b, tone(600 + 200 * math.sin(q * 2), 0.2, "sine", 0.09, 900), OPEN[2] + 0.1 + q * 0.16)  # alien
    for q in (0.2, 0.42):
        place(b, tone(520, 0.2, "square", 0.07, 760), OPEN[3] + q)
    place(b, boing(0.35), OPEN[4] + 0.35)
    place(b, noise(int(0.3 * SR), 40, 5) * np.hanning(int(0.3 * SR)) * 1.3, BED)
    bed(b, BED + 0.05, DING, [76, None, 72, None], 0.2, "bell", 0.09)
    place(b, tone(note(84), 1.0, "bell", 0.22), DING)
    place(b, tone(110, END - DING, "sine", 0.3, 520), DING + 0.1)
    bed(b, DING + 0.15, END, [72, 76, 79, 84], 0.11, "mallet", 0.1, [48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
