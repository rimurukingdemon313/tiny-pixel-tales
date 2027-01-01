"""THE PAINTING: a night guard in a museum and a group portrait of five. The light flickers: four. He yawns. Three, two,
one... an empty frame. He turns round: they all stand behind him, with a cake. Then the flash: now he is in the painting.
Shape: a countdown the viewer sees before he does."""
from kit3 import *

END = 11.2
GY = 1500
OFFS = [1.7, 2.9, 3.9, 4.8, 5.5]                       # each blackout takes one away
SEES, TURN, FLASH = 6.1, 7.2, 9.3
COL5 = [PINK, BLUE, ORANGE, PURPLE, YELLOW]
GONE = [3, 0, 4, 1, 2]
FX, FY, FW, FH = 540, 760, 800, 520
META = dict(
    title="Count the people in the painting 🖼️ (every time it blinks)",
    description="A quiet night at the museum. Five friends in one painting. The light blinks, and then there are four.",
    tags=["jelly", "museum", "painting", "night guard", "count them", "spot the difference", "surprise", "twist ending", "shorts"])


def portrait(cv, t, who, mint=False):
    c = cv.c
    c.save()
    c.rectangle(FX - FW / 2, FY - FH / 2, FW, FH)
    c.clip()
    c.new_path()
    c.rectangle(FX - FW / 2, FY - FH / 2, FW, FH)
    cv.fill("#F2D9A8")
    cv.ellipse(FX, FY - 40, 380, 300)
    cv.fill("#F9E8C4")
    for k in range(5):
        cv.ellipse(FX - 420 + k * 210, FY + 270, 190, 120)
        cv.fill(["#8DB67B", "#9CC48A"][k % 2])
    base = FY + FH / 2 - 46
    n = 6 if mint else 5
    for k in range(5):
        if k in who:
            x = FX - 320 + 128 * (k + (k > 2)) if mint else FX + (k - 2) * 152
            jelly2(cv, x, base - 20 * (k % 2), 66 if mint else 84 + 6 * (k == 2), COL5[k], 0.3 * k, wob=0.0, face=dict(mouth="grin" if mint else "smile", squint=1.0 if mint else 0.0, look=(0, 0)))
    if mint:
        jelly2(cv, FX + 64, base + 10, 74, GREEN, 0.5, wob=0.0, face=dict(mouth="grin", look=(0, 0), wide=0.3))
        cap(cv, FX + 64, base + 10, 74)
    c.restore()
    c.new_path()
    for w, col in ((58, "#8A5A1E"), (40, "#E8B23F"), (14, "#FFE39A")):
        cv.rrect(FX - FW / 2 - 24, FY - FH / 2 - 24, FW + 48, FH + 48, 10)
        cv.stroke(col, w)


def cap(cv, x, y, r, rot=0.0, sq=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    ty = -r * 1.78 * sq
    cv.rrect(-r * 0.5, ty - r * 0.34, r, r * 0.42, r * 0.16)
    cv.fill("#2F4A8C")
    cv.rrect(-r * 0.62, ty + r * 0.02, r * 1.24, r * 0.14, r * 0.07)
    cv.fill("#1F3266")
    cv.ellipse(0, ty - r * 0.12, r * 0.12, r * 0.12)
    cv.fill("#FFD23F")
    c.restore()


def cake(cv, x, y, s, t):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    cv.ellipse(0, 4, 150, 22)
    cv.fill("#FFFFFF")
    cv.rrect(-120, -90, 240, 92, 18)
    cv.fill("#FFB3CC")
    cv.rrect(-80, -158, 160, 78, 16)
    cv.fill("#FFF1D6")
    for k in range(6):
        cv.ellipse(-100 + k * 40, -84, 24, 20)
        cv.fill("#FFFFFF")
    for k in range(3):
        cv.rrect(-52 + k * 46, -208, 12, 54, 4)
        cv.fill(["#5FA8F5", "#7BE08F", "#FF7D66"][k])
        cv.ellipse(-46 + k * 46, -222 + 2 * math.sin(t * 20 + k), 9, 15)
        cv.fill("#FFD23F")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    lit = 1.0
    for q in OFFS:
        if q <= t < q + 0.22:
            lit = 0.0
        elif q - 0.28 <= t < q:
            lit = 1.0 if int((t - q) * 22) % 2 else 0.45
    party = t >= TURN + 0.25
    n = sum(1 for q in OFFS if t >= q + 0.11)
    who = [k for k in range(5) if k not in GONE[:n]]
    cam = key(t, [(0, (540, 980, 1.0)), (OFFS[1], (540, 960, 1.05)), (OFFS[3], (540, 930, 1.1)), (SEES, (540, 900, 1.14)), (TURN - 0.1, (540, 1060, 1.2)),
                  (TURN + 0.3, (540, 1060, 0.96)), (FLASH, (540, 1040, 1.0)), (FLASH + 0.3, (540, 900, 1.05)), (END, (540, 800, 1.3))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [TURN + 0.25], 14), t)
    c.save()
    cm.apply(c)
    c.rectangle(-800, -800, 2700, 3400)
    cv.fill("#7C3148")
    for k in range(-6, 18):
        c.rectangle(k * 120, -800, 50, 2100)
        cv.fill("#87394F")
    c.rectangle(-800, 1290, 2700, 40)
    cv.fill("#E8C98A")
    c.rectangle(-800, 1330, 2700, 1400)
    cv.fill("#C98F5A")
    for k in range(-8, 16):
        c.move_to(540 + k * 130, 1330)
        c.line_to(540 + k * 330, 2400)
        cv.stroke("#A9733F", 7, 0.7)
    c.move_to(FX - 90, 380)                                  # picture lamp and its light
    c.line_to(FX + 90, 380)
    c.line_to(FX + 620, 1330)
    c.line_to(FX - 620, 1330)
    c.close_path()
    cv.fill("#FFE9A8", 0.16 * lit)
    for s in (-1, 1):                                        # ropes
        cv.rrect(540 + s * 440 - 12, 1210, 24, 200, 10)
        cv.fill("#E8B23F")
        cv.ellipse(540 + s * 440, 1206, 24, 24)
        cv.fill("#FFE39A")
    if t < FLASH:
        portrait(cv, t, who)
    else:
        portrait(cv, t, range(5), True)
    cv.rrect(FX - 110, 372, 220, 26, 12)
    cv.fill("#E8B23F")
    cv.rrect(FX - 150, 1086, 300, 66, 8)
    cv.fill("#FFE39A")
    words(cv, "FIVE FRIENDS" if t < FLASH else "SIX FRIENDS", FX, 1120, 38, "#5A3A12")
    if t < FLASH:
        # the friends, out of the picture
        if party:
            for k in range(5):
                x = [90, 250, 540, 830, 990][k]
                y = [1560, 1440, 1400, 1440, 1560][k]
                u = back(span(t, TURN + 0.25 + 0.02 * k, TURN + 0.45 + 0.02 * k))
                jelly2(cv, x, y - 46 * abs(math.sin(t * 7 + k)), 92 * u + 1, COL5[k], t + k, wob=0.3, face=dict(mouth="grin", squint=1.0 if k % 2 else 0.2, look=(0, 0.5)), ground=y)
        x, y, rot, sq = 300, GY + 20, 0.0, 1.0
        f = dict(mouth="smile", look=(0.3, 0.2))
        if t > 1.2:
            f = dict(mouth="flat", look=(0.8, 0.3), squint=0.3)
        if OFFS[1] - 0.7 < t < OFFS[1]:
            f = dict(mouth="o", open_=0.9, squint=1.0)       # yawn
        if OFFS[1] + 0.2 < t < OFFS[3]:
            f = dict(mouth="flat", look=(-0.6, 0.2), squint=0.45)
        if t > OFFS[3] + 0.2:
            f = dict(mouth="flat", look=(0.5, -0.6), wide=0.3)
        if t > SEES:
            f = dict(mouth="o", wide=1.0, open_=0.8, look=(0.6, -1), brows=-0.8, sweat=0.9)
            sq = 1.12
            rot = 0.03 * math.sin(t * 50)
        if t > TURN:
            x = lerp(300, 540, ease(span(t, TURN, TURN + 0.3)))
            y = GY + 190
            f = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -0.6)) if t < TURN + 0.9 else dict(mouth="grin", squint=0.9, tear=0.5)
            sq = 1.0
            y -= 90 * math.sin(span(t, TURN + 0.25, TURN + 0.6) * math.pi)
        else:
            x = key(t, [(0, 260), (1.2, 300), (SEES, 300), (SEES + 0.2, 260)])
        jelly2(cv, x, y, 112, GREEN, t, squash=sq, rot=rot, wob=0.3, face=f, ground=GY + (190 if t > TURN else 20))
        cap(cv, x, y, 112, rot, sq)
        if t < TURN:                                         # torch on the floor beside him
            cv.rrect(x + 118, y - 26, 84, 26, 10)
            cv.fill("#3A3F55")
            cv.rrect(x + 190, y - 34, 26, 42, 6)
            cv.fill("#FFD23F")
        if party:
            cake(cv, 850, GY + 210, back(span(t, TURN + 0.35, TURN + 0.6)), t)
    if lit < 1:
        c.rectangle(-900, -900, 2900, 3600)
        cv.fill("#0C0718", 0.93 * (1 - lit))
        if lit == 0 and n >= 1 and t > OFFS[0] + 0.05:       # eyes pass in the dark
            u = (t % 1)
            for s in (-1, 1):
                cv.ellipse(700 + s * 26 - 40 * u, 1380, 18, 21)
                cv.fill("#FFFFFF")
                cv.ellipse(700 + s * 26 - 46 * u, 1380, 8, 11)
                cv.fill("#1C1326")
    c.restore()
    if party and t < FLASH:
        confetti(cv, TURN + 0.25, t)
    if 0 <= t - FLASH < 0.45:
        cv.c.rectangle(0, 0, W, H)
        cv.fill("#FFFFFF", 1 - (t - FLASH) / 0.45)
    vignette(cv, 0.35)
    headline(cv, t, [(0, "COUNT THEM", "#FFFFFF"), (OFFS[0] + 0.2, "HOW MANY NOW?", "#FFD23F"), (OFFS[2] + 0.2, "HE HASN'T SEEN IT", "#FF8A95"), (SEES, "WHERE ARE THEY?!", "#FF8A95"),
                     (TURN + 0.25, "HAPPY BIRTHDAY!", "#FFD23F"), (FLASH + 0.25, "NOW COUNT AGAIN", "#FFFFFF")], 88)
    return cv


def sound(path):
    b = new_buf(END)
    for k in range(int(TURN / 0.5)):
        place(b, tick(0.35 if k % 2 else 0.5), k * 0.5)
    bed(b, 0, SEES, [57, None, 60, None, 64, None, 63, None, 60, None, 59, None], 0.2, "pluck", 0.11, [33, 32])
    for k, q in enumerate(OFFS):
        for j in range(3):
            place(b, noise(int(0.04 * SR), 2, j) * 0.25, q - 0.28 + j * 0.09)
        place(b, tone(110, 0.25, "sine", 0.4, 70), q)
        for j in range(3):
            place(b, tone(600 + 60 * k, 0.05, "sine", 0.14, 800), q + 0.03 + j * 0.06)
        place(b, tone(note(76 - k), 0.5, "bell", 0.12), q + 0.24)
    nn = int(0.6 * SR)
    place(b, np.sin(2 * np.pi * np.cumsum(np.linspace(420, 210, nn)) / SR) * np.hanning(nn) * 0.2, OFFS[1] - 0.7)
    place(b, chord([note(56), note(62), note(68)], 1.0, "square", 0.045), SEES)
    for k in range(8):
        place(b, tone(65, 0.12, "sine", 0.45, 45), SEES + 0.15 + k * 0.12)
    place(b, pop(0.9), TURN + 0.25)
    place(b, noise(int(0.3 * SR), 2, 9) * env(int(0.3 * SR), 0.002, 0.08) * 0.35, TURN + 0.25)
    place(b, chord([note(60), note(64), note(67), note(72)], 0.9, "bell", 0.12), TURN + 0.27)
    bed(b, TURN + 0.5, END, [72, 76, 79, 76, 77, 81, 79, 76], 0.14, "mallet", 0.12, [48, 53, 55, 48])
    place(b, tick(0.9), FLASH - 0.03)
    place(b, tone(3000, 0.5, "sine", 0.12, 5200), FLASH)
    place(b, chord([note(72), note(79), note(84)], 1.0, "bell", 0.1), FLASH + 0.3)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
