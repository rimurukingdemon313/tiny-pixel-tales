"""WHO ATE THE CAKE: an empty plate, a detective, three suspects. He asks each one under the lamp. All three point at the same
place: him. He turns round: his back is full of pink frosting. The cherry has been on his hat since the first frame.
Shape: a whodunit the viewer can solve at once."""
from kit3 import *

END = 11.2
GY = 1500
Q = [1.6, 3.2, 4.8]
POINT, TURN, FLASH, RUNS = 6.3, 7.3, 8.3, 9.7
SUS = [(250, PINK), (540, BLUE), (830, YELLOW)]
META = dict(
    title="Who ate the cake? 🍰 (the clue is there from the start)",
    description="One empty plate, three suspects, one very serious detective. Did you see the clue in the first second?",
    tags=["jelly", "who did it", "detective", "mystery", "spot the clue", "cake", "guess", "plot twist", "funny animation", "shorts"])


def frost(cv, x, y, s):
    for k, (dx, dy, r) in enumerate(((-34, -70, 26), (6, -92, 30), (40, -60, 24), (-10, -46, 28), (24, -28, 18))):
        cv.ellipse(x + dx * s, y + dy * s, r * s, r * s * 0.85)
        cv.fill("#FF9CC8")
    for k, (dx, dy) in enumerate(((-20, -78), (16, -62), (32, -84), (0, -40))):
        cv.c.save()
        cv.c.translate(x + dx * s, y + dy * s)
        cv.c.rotate(k * 1.1)
        cv.rrect(-9 * s, -3 * s, 18 * s, 6 * s, 3 * s)
        cv.fill(["#FFD23F", "#4F9BF0", "#FFFFFF", "#7BE08F"][k])
        cv.c.restore()


def hat(cv, x, y, r, sq=1.0, rot=0.0):
    """deerstalker-like cap, with a cherry nobody mentions"""
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    ty = -r * 1.72 * sq
    for s in (-1, 1):
        cv.ellipse(s * r * 0.62, ty + r * 0.16, r * 0.34, r * 0.12)
        cv.fill("#8A5A35")
    c.move_to(-r * 0.56, ty + r * 0.14)
    c.curve_to(-r * 0.56, ty - r * 0.52, r * 0.56, ty - r * 0.52, r * 0.56, ty + r * 0.14)
    c.close_path()
    cv.fill("#B98250")
    for k in (-1, 0, 1):
        c.move_to(k * r * 0.26, ty + r * 0.12)
        c.line_to(k * r * 0.18, ty - r * 0.34)
        cv.stroke("#9C6A3E", r * 0.04)
    c.move_to(0, ty - r * 0.5)
    c.curve_to(r * 0.02, ty - r * 0.68, r * 0.1, ty - r * 0.74, r * 0.2, ty - r * 0.78)
    cv.stroke("#4F8A3A", r * 0.05)
    cv.ellipse(0, ty - r * 0.46, r * 0.17, r * 0.16)
    cv.fill("#E2213F")
    cv.ellipse(-r * 0.05, ty - r * 0.52, r * 0.045, r * 0.045)
    cv.fill("#FFFFFF", 0.9)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    lamp = 1.0 if Q[0] - 0.3 < t < TURN else 0.0
    cam = key(t, [(0, (540, 1180, 1.12)), (1.1, (540, 1180, 1.12)), (Q[0], (380, 1260, 1.35)), (Q[1] - 0.35, (380, 1260, 1.35)), (Q[1], (540, 1260, 1.35)), (Q[2] - 0.35, (540, 1260, 1.35)),
                  (Q[2], (700, 1260, 1.35)), (POINT - 0.2, (700, 1260, 1.35)), (POINT, (540, 1160, 1.0)), (TURN - 0.1, (540, 1180, 1.02)), (TURN + 0.3, (540, 1375, 1.45)), (FLASH - 0.1, (540, 1375, 1.5)),
                  (FLASH, (540, 1180, 1.12)), (RUNS, (540, 1180, 1.12)), (RUNS + 0.1, (540, 1160, 1.0)), (END, (540, 1160, 1.02))])
    fb = FLASH <= t < RUNS                                   # what really happened
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [POINT + 0.05, TURN + 0.3], 14), t)
    c.save()
    cm.apply(c)
    c.rectangle(-900, -500, 2900, 2200)
    cv.fill("#3E6E7E")
    for k in range(-6, 18):
        c.rectangle(k * 130, -500, 64, 1700)
        cv.fill("#4A7D8D")
    c.rectangle(-900, 1160, 2900, 400)
    cv.fill("#7A4A32")
    for k in range(-5, 12):
        cv.rrect(k * 200, 1190, 176, 260, 10)
        cv.stroke("#925C40", 10)
    c.rectangle(-900, GY - 30, 2900, 1400)
    cv.fill("#B98560")
    cv.ellipse(540, GY + 210, 720, 190)
    cv.fill("#C4455A")
    cv.ellipse(540, GY + 210, 640, 160)
    cv.fill("#D95C70")
    for k in range(9):                                       # bunting from the party
        x = -40 + k * 145
        y = 560 + 46 * math.sin(k / 8 * math.pi)
        c.move_to(x, y)
        c.line_to(x + 110, y)
        c.line_to(x + 55, y + 100)
        c.close_path()
        cv.fill([PINK, YELLOW, "#7BE08F", BLUE][k % 4])
    # table with the plate
    for s in (-1, 1):
        cv.rrect(540 + s * 150 - 14, 1130, 28, 330, 8)
        cv.fill("#5A3320")
    cv.rrect(330, 1100, 420, 40, 16)
    cv.fill("#8A5A35")
    cv.ellipse(540, 1094, 150, 24)
    cv.fill("#FFFFFF")
    if fb and t < FLASH + 0.75:
        n = 3 - int((t - FLASH) / 0.25)
        for k in range(max(0, n)):
            cv.rrect(460 + k * 54, 980, 52, 108, 6)
            cv.fill("#FFE3B8")
            cv.rrect(460 + k * 54, 964, 52, 36, 10)
            cv.fill("#FF9CC8")
            cv.ellipse(486 + k * 54, 956, 13, 13)
            cv.fill("#E2213F")
    else:
        for k in range(8):
            cv.ellipse(450 + (k * 53) % 190, 1088 + (k * 7) % 12, 9 + k % 4, 6)
            cv.fill(["#E8B77A", "#FF9CC8"][k % 3 == 0])
    if fb:                                                   # night, sleepwalking, eyes shut
        c.rectangle(-900, -500, 2900, 3200)
        cv.fill("#151A4A", 0.55)
        u = t - FLASH
        bite = abs(math.sin(u * 13)) if u < 0.8 else 0
        x = lerp(790, 720, ease(u / 0.2)) if u < 0.9 else lerp(720, 1300, ease((u - 0.9) / 0.5))
        y = 1420 - 20 * bite
        jelly2(cv, x, y, 118 + 16 * clamp(u / 0.8), GREEN, t, squash=1 - 0.1 * bite, wob=0.3, face=dict(mouth="o" if bite > 0.5 else "grin", open_=1.2, blink=True))
        hat(cv, x, y, 118, 1 - 0.1 * bite)
        for k in range(3):
            v = (t * 1.1 + k / 3) % 1
            words(cv, "Z", x + 130 + 50 * v, y - 240 - 170 * v, 40 + 40 * v, "#FFFFFF", 1 - v)
        if u < 0.8:
            for k in range(7):
                v = (u * 3 + k / 7) % 1
                cv.ellipse(600 + 150 * v * math.cos(k * 2), 1040 - 140 * v + 220 * v * v, 9, 7)
                cv.fill(["#E8B77A", "#FF9CC8"][k % 2])
    else:
        # suspects
        for k, (x, col) in enumerate(SUS):
            f = dict(mouth="flat", look=(0.3 - 0.3 * k, 0.4))
            sq = 1.0
            if t < 1.3:
                f = dict(mouth="o", open_=0.2, look=(0, -0.8), wide=0.3)
            q = Q[k]
            if q - 0.1 <= t < q + 1.35:
                f = dict(mouth="o", wide=1.0, open_=0.3, look=(0, 0.6), brows=-0.7, sweat=0.9) if t < q + 0.7 else dict(mouth="sad", look=(0.8 * math.sin(t * 16), 0.3), brows=-0.8, sweat=1.0)
                sq = 1 + 0.03 * math.sin(t * 40)
            if t >= POINT:
                f = dict(mouth="flat", look=((540 - x) / 300, 0.8), brows=0.7)
            if t >= TURN + 0.2:
                f = dict(mouth="flat", look=((540 - x) / 300, 0.9), squint=0.45)
            if t >= RUNS:
                f = dict(mouth="sour", brows=1.0, look=(1, 0.2))
            hx = x + 620 * ease(span(t, RUNS + 0.35 + 0.08 * k, END + 0.5)) * 1.6
            hop = 44 * abs(math.sin(t * 13 + k)) * (t > RUNS + 0.35)
            jelly2(cv, hx, 1440 - hop, 108, col, t + k, squash=sq, wob=0.25, face=f, ground=1442)
            if t >= POINT and t < RUNS + 0.3:                # little arms point down at him
                u = back(span(t, POINT + 0.05 * k, POINT + 0.15 + 0.05 * k))
                tx, ty = (540 - x) * 0.34 * u, 120 * u
                c.move_to(hx + (60 if x < 540 else -60 if x > 540 else 0), 1370)
                c.line_to(hx + (60 if x < 540 else -60 if x > 540 else 0) + tx, 1370 + ty)
                cv.stroke(mix(col, "#1C1326", 0.15), 26)
        if lamp:                                             # the lamp swings over the one he asks
            k = max(0, sum(1 for q in Q if t >= q - 0.3) - 1)
            lx = key(t, [(Q[0] - 0.3, 250), (Q[1] - 0.35, 250), (Q[1], 540), (Q[2] - 0.35, 540), (Q[2], 830), (POINT - 0.2, 830), (POINT, 540)]) + 12 * math.sin(t * 4)
            c.rectangle(-900, -500, 2900, 3200)
            cv.fill("#0E0A20", 0.42)
            c.move_to(lx - 50, 930)
            c.line_to(lx + 50, 930)
            c.line_to(lx + 250, 1500)
            c.line_to(lx - 250, 1500)
            c.close_path()
            cv.fill("#FFF3B0", 0.28)
            c.move_to(lx, -300)
            c.line_to(lx, 860)
            cv.stroke("#1C1326", 8)
            c.move_to(lx - 30, 860)
            c.line_to(lx + 30, 860)
            c.line_to(lx + 84, 940)
            c.line_to(lx - 84, 940)
            c.close_path()
            cv.fill("#2F8F5B")
        # the detective, in front
        x = key(t, [(0, 540), (1.1, 540), (Q[0] - 0.1, 480), (Q[1] - 0.35, 480), (Q[1], 690), (Q[2] - 0.35, 690), (Q[2], 600), (POINT, 600), (POINT + 0.3, 540)])
        y, r, sq = GY + 255, 125, 1.0
        f = dict(mouth="flat", look=(0.3 * math.sin(t * 5), -0.7), brows=0.7)
        if t < 1.1:
            f = dict(mouth="o", wide=1.0, open_=0.6, look=(0, -1)) if t < 0.6 else dict(mouth="flat", look=(0, -1), brows=0.8)
        for k, q in enumerate(Q):
            if q <= t < q + 1.25:
                f = dict(mouth="o", open_=0.9 if int(t * 8) % 2 else 0.2, look=((SUS[k][0] - x) / 220, -0.9), brows=1.0)
        if POINT <= t < TURN:
            f = dict(mouth="grin", look=(0, -1)) if t < POINT + 0.35 else dict(mouth="flat", look=(0.9 * math.sin(t * 8), 0), wide=0.8)
        back_ = TURN + 0.1 <= t < FLASH
        if TURN <= t < TURN + 0.25:
            sq = 1 + 0.15 * math.sin(span(t, TURN, TURN + 0.25) * math.pi)
        if t >= RUNS:
            f = dict(mouth="grin", wide=0.8, look=(0, -0.6), sweat=1.0, brows=-0.6) if t < RUNS + 0.45 else dict(mouth="grin", look=(1, 0), sweat=1.0)
            x = 540 + 1500 * ease(span(t, RUNS + 0.45, RUNS + 1.5)) ** 1.2
            y -= 60 * abs(math.sin(t * 14)) * (t > RUNS + 0.45)
        jelly2(cv, x, y, r, GREEN, t, squash=sq, wob=0.25, face=False if back_ else f, ground=GY + 255)
        if back_:
            frost(cv, x, y - 20, 1.25)
            cv.rrect(x + 58, y - 230, 12, 110, 6)            # and the fork is still in there
            cv.fill("#DDE4F2")
            for q in (-16, 0, 16):
                cv.rrect(x + 61 + q, y - 268, 7, 50, 3)
                cv.fill("#DDE4F2")
            cv.rrect(x + 44, y - 232, 42, 12, 5)
            cv.fill("#DDE4F2")
        hat(cv, x, y, r, sq)
        if t < POINT:                                        # magnifier
            gx, gy = x + 160 + 10 * math.sin(t * 5), y - 150 + 8 * math.sin(t * 7)
            c.move_to(gx + 30, gy + 40)
            c.line_to(gx + 70, gy + 104)
            cv.stroke("#5A3320", 20)
            cv.ellipse(gx, gy, 56, 56)
            cv.fill("#CFF0FF", 0.55, keep=True)
            cv.stroke("#E8B23F", 13)
        for k, q in enumerate(Q):
            if q + 0.05 <= t < q + 1.15:
                u = back(span(t, q + 0.05, q + 0.2)) * (1 - span(t, q + 1.0, q + 1.15))
                if u > 0.05:
                    sx = [500, 400, 590][k]
                    c.save()
                    c.translate(sx, 1020)
                    c.scale(u, u)
                    cv.rrect(-175, -60, 350, 120, 52)
                    cv.fill("#FFFFFF")
                    words(cv, ["WAS IT YOU?", "OR YOU?", "YOU!!!"][k], 0, 0, [46, 58, 72][k], "#E2374A")
                    c.restore()
    c.restore()
    vignette(cv, 0.35)
    headline(cv, t, [(0, "WHO ATE THE CAKE?", "#FFFFFF"), (Q[0], "SUSPECT 1", "#FFB3D0"), (Q[1], "SUSPECT 2", "#AED2FF"), (Q[2], "SUSPECT 3", "#FFE27A"), (POINT, "HUH?", "#FFFFFF"),
                     (TURN + 0.15, "OH.", "#FF9CC8"), (FLASH, "LAST NIGHT...", "#C9C3FF"), (RUNS, "CASE CLOSED. BYE!", "#FFD23F")])
    return cv


def sound(path):
    b = new_buf(END)
    place(b, chord([note(48), note(54), note(60)], 0.8, "pluck", 0.14), 0)
    bed(b, 0.4, POINT, [45, None, 48, 50, None, 51, 50, 48, None, 45, 43, None], 0.2, "pluck", 0.14, [33, 38, 40])
    for k in range(int((POINT - 0.4) / 0.4)):
        place(b, tick(0.25), 0.6 + k * 0.4)
    for k, q in enumerate(Q):
        place(b, tick(0.8), q - 0.28)
        for j in range(4):
            place(b, tone(330 + 40 * k + 30 * j, 0.1, "sine", 0.18, 400 + 60 * j), q + 0.05 + j * 0.12)
        for j in range(4):
            place(b, tone([620, 420, 520][k], 0.08, "sine", 0.1, [700, 480, 600][k]), q + 0.72 + j * 0.13)
    for k in range(3):
        place(b, pop(0.5), POINT + 0.05 * k)
    place(b, chord([note(56), note(59), note(62), note(65)], 0.8, "square", 0.04), POINT)
    place(b, whoosh(0.25, 0.4), TURN)
    place(b, bonk(0.9), TURN + 0.3)
    for k, m in enumerate([62, 61, 60, 55]):
        place(b, tone(note(m), 0.28, "pluck", 0.22), TURN + 0.35 + k * 0.15)
    place(b, tone(900, 0.5, "bell", 0.12, 500), FLASH)
    for k in range(6):
        place(b, noise(int(0.06 * SR), 5, k) * np.hanning(int(0.06 * SR)) * 0.5, FLASH + 0.1 + k * 0.12)
    bed(b, FLASH + 0.1, RUNS, [72, 67, 76, 72], 0.24, "bell", 0.08)
    place(b, tone(150, 0.35, "square", 0.07, 90), FLASH + 0.92)               # burp
    place(b, chord([note(60), note(64), note(67), note(70)], 0.6, "pluck", 0.14), RUNS)
    bed(b, RUNS + 0.4, END, [60, 64, 67, 70, 72, 70, 67, 64], 0.09, "pluck", 0.15, [36])
    place(b, whoosh(0.5, 0.5), RUNS + 0.45)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
