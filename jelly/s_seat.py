"""THE SEAT: the cinema fills up. Everybody wants the seat next to Mint. Taken. Taken. Taken! The film starts: a huge monster
roars on the screen... the seat is still empty. Then the monster climbs out of the screen, squeezes past the knees, and sits
down: sorry I'm late. They share the popcorn. Shape: refusals, and who it was for."""
from kit3 import *

END = 11.2
ASK = [1.0, 2.3, 3.5]
DARK, ROAR, EMPTY, CLIMB, SIT = 4.9, 5.7, 6.9, 7.7, 9.0
SEAT, ME = 660, 400
SY = 1500
TEAL = "#37C9B4"
META = dict(
    title="He saved this seat for somebody... 🍿 (not who you think)",
    description="The movie is sold out and everyone wants the seat next to Mint. It's taken. But by who?",
    tags=["jelly", "movie theater", "cinema", "saved seat", "monster", "popcorn", "plot twist", "unexpected", "funny animation", "shorts"])


def monster(cv, x, y, s, t, f, arms=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(-3, 4):                                   # spikes
        a = k * 0.34
        px, py = math.sin(a) * 205, -330 - math.cos(a) * 130
        c.move_to(px - 34, py + 40)
        c.line_to(px + math.sin(a) * 70, py - 60)
        c.line_to(px + 34, py + 40)
        c.close_path()
        cv.fill("#FF8A3D")
    for k in (-1, 1):
        c.save()
        c.translate(k * 190, -230)
        c.rotate(k * (-0.9 * arms + 0.12 * math.sin(t * 8)) + k * 0.5)
        cv.ellipse(k * 70, 0, 100, 44)
        cv.fill("#2BA896")
        for q in (-22, 0, 22):
            cv.ellipse(k * 160, q, 18, 11)
            cv.fill("#FFFFFF")
        c.restore()
    cv.ellipse(0, -220, 235, 232)
    c.set_source(cv.rgrad(-70, -320, 420, "#7CF0DC", TEAL, 1, 1))
    c.fill()
    cv.ellipse(0, -120, 150, 110)
    cv.fill("#D8FFF4", 0.55)
    c.save()
    c.translate(0, -270)
    draw_face(cv, 190, t, **f)
    if f.get("mouth") == "o":
        for k in (-1, 1):
            c.move_to(k * 22, 62)
            c.line_to(k * 10, 92)
            c.line_to(k * 2, 62)
            c.close_path()
            cv.fill("#FFFFFF")
    c.restore()
    c.restore()


def chair(cv, x, y, dark):
    cv.rrect(x - 118, y - 250, 236, 290, 46)
    cv.fill(mix("#D43B52", "#5A1830", dark))
    cv.rrect(x - 96, y - 228, 192, 200, 34)
    cv.fill(mix("#EE5A70", "#722041", dark))
    for k in (-1, 1):
        cv.rrect(x + k * 122 - 17, y - 90, 34, 150, 14)
        cv.fill(mix("#8E2338", "#3A1024", dark))


def sign(cv, x, y, s, txt):
    c = cv.c
    if s < 0.05:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(-60, 58)
    c.line_to(-112, 112)
    c.line_to(-10, 62)
    c.close_path()
    cv.fill("#FFFFFF")
    cv.rrect(-165, -66, 330, 132, 56)
    cv.fill("#FFFFFF")
    words(cv, txt, 0, 0, 62, "#E2374A")
    c.restore()


def popcorn(cv, x, y, s, t):
    c = cv.c
    for k in range(12):
        cv.ellipse(x + (-50 + (k * 37) % 100) * s, y - (118 + (k * 23) % 34) * s, 21 * s, 19 * s)
        cv.fill(["#FFF6DC", "#FFE9A8", "#FFFFFF"][k % 3])
    c.move_to(x - 62 * s, y - 112 * s)
    c.line_to(x + 62 * s, y - 112 * s)
    c.line_to(x + 46 * s, y)
    c.line_to(x - 46 * s, y)
    c.close_path()
    cv.fill("#FFFFFF")
    for k in (-1, 0, 1):
        c.move_to(x + (k * 40 - 10) * s, y - 112 * s)
        c.line_to(x + (k * 40 + 10) * s, y - 112 * s)
        c.line_to(x + (k * 30 + 8) * s, y)
        c.line_to(x + (k * 30 - 8) * s, y)
        c.close_path()
        cv.fill("#FF5F6D")


def scene(t):
    cv = Canvas()
    c = cv.c
    dark = ease(span(t, DARK, DARK + 0.4))
    cam = key(t, [(0, (540, 1220, 1.2)), (ASK[0], (560, 1230, 1.22)), (ASK[2], (540, 1230, 1.22)), (DARK, (540, 1060, 1.0)), (ROAR, (540, 960, 1.0)), (EMPTY - 0.1, (540, 980, 1.0)), (EMPTY + 0.3, (540, 1260, 1.45)),
                  (CLIMB - 0.1, (540, 1260, 1.45)), (CLIMB + 0.3, (540, 1000, 1.0)), (SIT, (540, 1120, 1.05)), (END, (560, 1200, 1.16))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [ROAR, SIT], 22, 0.5) + 7 * (CLIMB < t < SIT - 0.5), t)
    cv.vgrad(mix("#54305E", "#140A22", dark), mix("#7A4266", "#1E0E2A", dark))
    c.save()
    cm.apply(c)
    for s in (-1, 1):                                        # curtains
        for k in range(5):
            cv.rrect(540 + s * (500 + k * 62) - 34, 200, 68, 1000, 20)
            cv.fill(mix(["#C42F48", "#A92540"][k % 2], "#3A0E20", dark))
    cv.rrect(90, 400, 900, 620, 14)
    cv.fill(mix("#DAD3E6", "#FFFFFF", dark))
    c.save()
    c.rectangle(102, 412, 876, 596)
    c.clip()
    c.new_path()
    if t >= DARK + 0.2:
        c.rectangle(90, 400, 900, 620)
        cv.fill("#2B2358")
        cv.ellipse(800, 540, 66, 66)
        cv.fill("#FFF3B0")
        for k in range(9):                                   # city of the film
            hh = 130 + (k * 71) % 190
            c.rectangle(90 + k * 104, 1020 - hh, 92, hh)
            cv.fill("#171236")
            for q in range(6):
                if (k * 3 + q) % 4:
                    c.rectangle(106 + k * 104 + 34 * (q % 2), 1040 - hh + 40 * (q // 2), 18, 20)
                    cv.fill("#FFD86B")
        if t < CLIMB + 0.1:
            u = back(span(t, ROAR - 0.3, ROAR)) - 1.45 * ease(span(t, EMPTY - 0.25, EMPTY + 0.1)) + 1.45 * ease(span(t, CLIMB - 0.15, CLIMB + 0.1))
            f = dict(mouth="o", open_=2.2, brows=1.0, look=(0, 0.4)) if t < EMPTY - 0.2 else dict(mouth="o", open_=1.2 + math.sin(t * 9), brows=1.0, look=(0, 0.5))
            monster(cv, 500, 1480 - 420 * u, 1.05, t, f)
    c.restore()
    c.new_path()
    if t >= DARK:                                            # light of the screen on the room
        c.move_to(90, 1020)
        c.line_to(990, 1020)
        c.line_to(1500, 2100)
        c.line_to(-420, 2100)
        c.close_path()
        cv.fill("#B9B4FF", 0.10)
    climbing = t >= CLIMB + 0.1
    if climbing and t < SIT - 0.25:                          # out of the screen, over the rows
        u = span(t, CLIMB + 0.1, SIT - 0.25)
        mx = lerp(500, 840, ease(u))
        my = lerp(1060, 1480, ease(u)) - 150 * abs(math.sin(u * math.pi * 2))
        monster(cv, mx, my, 1.0, t, dict(mouth="grin", look=(-0.2, 0.7), sweat=0.7, brows=-0.5), 0.4)
    # row in front of the screen: backs of heads
    for k in range(7):
        x = -20 + k * 185
        hop = 34 * abs(math.sin(t * 11 + k)) * (CLIMB + 0.3 < t < SIT)
        jelly2(cv, x, 1230 - hop, 62, mix(["#FF86B8", "#4F9BF0", "#FFD23F", "#B98CFF"][k % 4], "#2A1638", 0.25 + 0.4 * dark), t + k, wob=0.3)
    # our row
    c.rectangle(-500, SY + 30, 2200, 900)
    cv.fill(mix("#4A2340", "#1A0C1E", dark))
    for k in range(-1, 6):
        chair(cv, ME + (k - 1) * 260, SY, dark * 0.75)
    for k, (x, col) in enumerate(((140, YELLOW), (920, PURPLE))):
        f = dict(mouth="smile", look=(0, -0.5))
        if ROAR <= t < EMPTY:
            f = dict(mouth="o", wide=1.0, open_=0.8, look=(0.3 - 0.6 * k, -1), brows=-0.8)
        elif t >= CLIMB + 0.1:
            f = dict(mouth="o", wide=1.0, open_=0.6, look=(1 if k == 0 else -1, -0.3), brows=-0.8)
        elif t > 4.6:
            f = dict(mouth="smile", look=(0, -1))
        jelly2(cv, x, SY + 6, 92, col, t + k, wob=0.25, face=f)
    if EMPTY - 0.2 < t < CLIMB + 0.2:
        cv.ellipse(SEAT, SY - 60, 120, 150)
        cv.fill("#FFFFFF", 0.10 + 0.06 * math.sin(t * 9))
    # those who ask
    for k, q in enumerate(ASK):
        if q - 0.5 <= t < q + 1.05:
            inn = ease(span(t, q - 0.5, q - 0.1))
            out = ease(span(t, q + 0.65, q + 1.05))
            x = lerp(1350, 700, inn) + 700 * out
            hop = 36 * abs(math.sin(t * 13)) * (inn < 1 or out > 0)
            f = dict(mouth="o", open_=0.4 if int(t * 8) % 2 else 0.1, look=(-1, 0)) if t < q + 0.35 else dict(mouth="sad", look=(-0.6, 0.4), brows=-0.6)
            r = [104, 78, 138][k]
            jelly2(cv, x, SY + 130 - hop, r, [PINK, BLUE, ORANGE][k], t + k, wob=0.3, face=f)
            if k == 1:
                popcorn(cv, x + 120, SY + 130 - hop, 0.8, t)
    # Mint and his popcorn
    f = dict(mouth="smile", look=(0.2, -0.6))
    sq = 1.0
    for k, q in enumerate(ASK):
        if q - 0.15 <= t < q + 0.95:
            f = [dict(mouth="smile", look=(1, 0)), dict(mouth="flat", look=(1, 0)), dict(mouth="sour", look=(1, -0.1), brows=1.0)][k]
            sq = 1 + 0.1 * math.sin(span(t, q + 0.15, q + 0.4) * math.pi)
    if ROAR <= t < EMPTY:
        f = dict(mouth="grin", look=(0, -1), wide=0.4)
    elif EMPTY <= t < CLIMB:
        f = dict(mouth="sad", look=(1, 0), brows=-0.6) if t < EMPTY + 0.55 else dict(mouth="flat", look=(0.2, -1))
    elif CLIMB <= t:
        f = dict(mouth="grin", look=(0.6, -0.8)) if t < SIT else dict(mouth="grin", look=(1, -0.5)) if t < SIT + 0.9 else dict(mouth="grin", squint=1.0)
        sq = 1 + 0.06 * math.sin(t * 15)
    lift = 90 * math.sin(span(t, SIT, SIT + 0.35) * math.pi)
    if t >= SIT - 0.25:                                      # he sits down, and the row jumps
        u = span(t, SIT - 0.25, SIT)
        mx, my = lerp(840, SEAT + 30, u), lerp(1480, SY + 40, u * u) - 190 * math.sin(u * math.pi)
        fm = dict(mouth="grin", look=(-1, 0.2), sweat=0.6) if t < SIT + 0.9 else dict(mouth="grin", squint=1.0)
        monster(cv, mx, my, 0.84, t, fm, 0.05)
    jelly2(cv, ME - (46 if t > SIT - 0.1 else 0), SY + 6 - lift, 104, GREEN, t, squash=sq, wob=0.25, face=f)
    px = ME + (70 if t < SIT else 40)
    popcorn(cv, px, SY + 90 - lift * 1.3, 0.95, t)
    if t > SIT + 0.5:
        for k in range(4):
            v = ((t - SIT - 0.5) * 1.2 + k / 4) % 1
            s = 1 if k % 2 else -1
            cv.ellipse(px + s * 110 * v, SY - 40 - 190 * math.sin(v * math.pi * 0.8), 15, 14)
            cv.fill("#FFF6DC")
    for k, q in enumerate(ASK):
        sign(cv, 540, SY - 385, back(span(t, q + 0.15, q + 0.3)) * (1 - span(t, q + 0.9, q + 1.0)), ["TAKEN", "TAKEN.", "TAKEN!"][k])
    if t > SIT + 0.25:
        sign(cv, 600, SY - 590, 0.95 * back(span(t, SIT + 0.25, SIT + 0.4)), "I'M LATE")
    c.restore()
    vignette(cv, 0.35)
    headline(cv, t, [(0, "WHO IS THIS SEAT FOR?", "#FFFFFF"), (DARK + 0.1, "SHH. IT STARTS", "#C9B8FF"), (ROAR, "ROOOAR!", "#FF8A95"), (EMPTY, "STILL EMPTY...", "#9FD0FF"),
                     (CLIMB + 0.2, "WAIT. WHAT?!", "#FFD23F"), (SIT, "HIS BEST FRIEND", "#7CF0DC")], 76)
    return cv


def sound(path):
    b = new_buf(END)
    b[:int(4.9 * SR)] += noise(int(4.9 * SR), 20, 2) * 0.05
    bed(b, 0, DARK, [67, None, 71, 74, None, 71, 72, None, 69, 66, None, 69], 0.17, "mallet", 0.1, [43, 48, 50])
    for k, q in enumerate(ASK):
        for j in range(3):
            place(b, tone([430, 620, 260][k] + j * 40, 0.1, "sine", 0.17, [520, 760, 330][k] + j * 50), q - 0.05 + j * 0.11)
        place(b, tone(330, 0.1, "square", 0.07), q + 0.16)
        place(b, tone(262, 0.22, "square", 0.07), q + 0.28)
        place(b, tone([430, 620, 260][k], 0.35, "sine", 0.12, [330, 480, 190][k]), q + 0.5)
    place(b, tone(700, 0.5, "sine", 0.12, 200), DARK)
    for k, m in enumerate([48, 55, 60]):
        place(b, tone(note(m), 0.6, "pluck", 0.2), DARK + 0.25 + k * 0.15)
    nn = int(1.1 * SR)
    w = np.arange(nn) / SR
    roar = np.sin(2 * np.pi * np.cumsum(120 - 50 * w + 14 * np.sin(w * 160)) / SR) * 0.4 + noise(nn, 10, 4) * 0.35
    place(b, roar * np.minimum(1, w * 12) * np.exp(-w * 2.0), ROAR)
    for k in range(4):
        place(b, tone(900 + 100 * k, 0.25, "sine", 0.06, 1300), ROAR + 0.15 + k * 0.05)
    for k, m in enumerate([69, 68, 64]):
        place(b, tone(note(m), 0.5, "bell", 0.12), EMPTY + k * 0.24)
    place(b, pop(0.9), CLIMB + 0.1)
    for k in range(4):
        place(b, tone(70, 0.3, "sine", 0.55, 42), CLIMB + 0.28 + k * 0.25)
        place(b, tone(420 + 60 * k, 0.12, "sine", 0.1, 700), CLIMB + 0.34 + k * 0.25)
    place(b, bonk(1.0), SIT)
    place(b, tone(60, 0.5, "sine", 0.6, 35), SIT)
    place(b, boing(0.4), SIT + 0.05)
    place(b, chord([note(67), note(71), note(74), note(79)], 1.0, "bell", 0.12), SIT + 0.3)
    bed(b, SIT + 0.5, END, [67, 71, 74, 79, 78, 74, 71, 74], 0.14, "mallet", 0.12, [43, 48, 50, 43])
    for k in range(7):
        place(b, noise(int(0.05 * SR), 3, k) * np.hanning(int(0.05 * SR)) * 0.3, SIT + 0.9 + k * 0.17)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
