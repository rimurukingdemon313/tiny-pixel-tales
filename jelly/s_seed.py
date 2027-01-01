"""THE SEED: a tiny planet, one seed. Mint waters it, warms it, sings to it, hugs it. Nothing. He sits down sad. The camera
slides round the planet: it grew straight down and out of the other side, a giant flower, where somebody else has been
looking at it with love. Shape: care in vain, and the world turned over to see why it was not."""
from kit3 import *

END = 11.2
R = 400
CX, CY = 540, 1120
W8, SUN, SONG, HUG, SAD, TURN, MEET = 1.3, 2.4, 3.5, 4.6, 5.7, 7.0, 9.4
META = dict(
    title="He did everything. It never grew. 🌱 (or did it?)",
    description="One tiny planet, one seed. Water, sunshine, a song, a hug: nothing. Then look at the other side.",
    tags=["jelly", "seed", "flower", "tiny planet", "patience", "never give up", "heartwarming", "wholesome", "twist ending", "shorts"])


def pol(a, r):
    """Point over the planet; a = 0 is the top, clockwise."""
    return CX + math.sin(a) * r, CY - math.cos(a) * r


def stand(cv, a, r=0):
    x, y = pol(a, R + r)
    cv.c.save()
    cv.c.translate(x, y)
    cv.c.rotate(a)


def flower(cv, s, t, op):
    """Root at (0, 0), grows up."""
    c = cv.c
    c.move_to(0, 20)
    c.curve_to(40 * s, -130 * s, -40 * s, -260 * s, 0, -400 * s)
    cv.stroke("#3FA35B", 30 * s + 2)
    for sd in (-1, 1):
        c.move_to(0, -150 * s)
        c.curve_to(sd * 60 * s, -230 * s, sd * 150 * s, -220 * s, sd * 190 * s, -170 * s)
        c.curve_to(sd * 130 * s, -120 * s, sd * 60 * s, -110 * s, 0, -150 * s)
        cv.fill("#5CC777")
    c.save()
    c.translate(0, -430 * s)
    c.rotate(0.06 * math.sin(t * 2))
    for ring, (n, rr, pr, col) in enumerate(((9, 150, 82, "#FF6FA3"), (9, 105, 66, "#FF9CC2"))):
        for k in range(n):
            b = k * TAU / n + ring * 0.35
            cv.ellipse(math.cos(b) * rr * s * op, math.sin(b) * rr * s * op, pr * s * (0.3 + 0.7 * op), pr * s * (0.3 + 0.7 * op))
            cv.fill(col)
    cv.ellipse(0, 0, 84 * s, 84 * s)
    cv.fill("#FFD23F")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    cv.vgrad("#1D1650", "#6A3E8E")
    for k in range(70):
        tw = 0.35 + 0.5 * abs(math.sin(t * 1.3 + k))
        cv.ellipse((k * 197) % W, (k * 331) % H, 2 + k % 4, 2 + k % 4)
        cv.fill("#FFFFFF", tw)
    cv.ellipse(170, 520, 60, 60)
    cv.fill("#F7B267")
    c.save()
    c.translate(170, 520)
    c.rotate(-0.35)
    cv.ellipse(0, 0, 106, 20)
    cv.stroke("#FFE0B8", 9)
    c.restore()
    turn = math.pi * ease(span(t, TURN, TURN + 1.5))
    back2 = 0.0
    z = key(t, [(0, 1.45), (1.2, 1.5), (SAD, 1.5), (SAD + 0.5, 1.75), (TURN, 1.75), (TURN + 1.3, 0.84), (END, 0.88)])
    fy = key(t, [(0, CY - R - 90), (TURN, CY - R - 90), (TURN + 1.3, CY - 290), (END, CY - 290)])
    c.save()
    c.translate(W / 2, 1000)
    c.scale(z, z)
    c.translate(-CX, -fy)
    c.translate(CX, CY)
    c.rotate(turn)
    c.translate(-CX, -CY)
    grow = ease(span(t, TURN + 0.5, TURN + 1.9))
    # far side: the flower and the one who loves it
    stand(cv, math.pi)
    flower(cv, 0.35 + 0.75 * back(grow) if grow > 0 else 0.35, t, grow)
    c.restore()
    # planet, cut open a little by the roots
    cv.ellipse(CX, CY, R + 34, R + 34)
    cv.fill("#FFFFFF", 0.07)
    cv.ellipse(CX, CY, R, R)
    c.set_source(cv.rgrad(CX - 130, CY - 170, R * 1.9, "#8FE08A", "#2F9C78", 1, 1))
    c.fill()
    c.save()
    cv.ellipse(CX, CY, R, R)
    c.clip()
    c.new_path()
    for k in range(9):
        b = k * 2.4
        rr = 90 + (k * 71) % 250
        cv.ellipse(CX + math.cos(b) * rr, CY + math.sin(b) * rr, 46 + 12 * (k % 3), 34 + 9 * (k % 3))
        cv.fill("#247F63", 0.28)
    c.restore()
    c.new_path()
    if t > TURN:                                            # the way it went
        u = ease(span(t, TURN + 0.1, TURN + 0.8))
        c.move_to(CX, CY - R + 20)
        for q in range(1, 41):
            v = q / 40
            if v > u:
                break
            c.line_to(CX + 26 * math.sin(v * 14) * (1 - v), CY - R + 20 + v * (2 * R - 20))
        cv.stroke("#FFF3C4", 20, 0.95)
    for k, a in enumerate((-1.25, -0.95, 0.95, 1.3, 2.2, 2.5, -2.3, -2.0)):        # small trees
        stand(cv, a)
        cv.rrect(-8, -50, 16, 56, 6)
        cv.fill("#8A5A35")
        cv.ellipse(0, -84, 42 + 6 * (k % 3), 50)
        cv.fill(["#43B581", "#F7A8C4", "#67C98F"][k % 3])
        c.restore()
    # the plot
    stand(cv, 0.0)
    cv.ellipse(0, 4, 66, 22)
    cv.fill("#8A5A35")
    cv.ellipse(0, -2, 50, 16)
    cv.fill("#A9743F")
    if t < 0.75:                                            # the seed goes in
        u = ease(t / 0.55)
        cv.ellipse(0, lerp(-190, -6, u * u), 15, 21)
        cv.fill("#FFD79A")
    c.move_to(58, 0)
    c.line_to(58, -84)
    cv.stroke("#C99A62", 8)
    cv.rrect(28, -116, 62, 46, 6)
    cv.fill("#FFF6DC")
    heart(cv, 59, -94, 0.2, 1, "#FF5F7D")
    c.restore()
    # Mint
    a = key(t, [(0, -0.38), (HUG - 0.25, -0.38), (HUG, -0.20), (SAD - 0.1, -0.20), (SAD + 0.25, -0.38)])
    f = dict(mouth="grin", look=(0.7, 0.4))
    sq, hop = 1.0, 0
    if t >= 0.6:
        hop = 40 * abs(math.sin(span(t, 0.6, 1.1) * math.pi * 2))
    if W8 <= t < SUN:
        f = dict(mouth="smile", look=(1, 0.3))
    elif SUN <= t < SONG:
        f = dict(mouth="smile", look=(0.6, -0.8))
    elif SONG <= t < HUG - 0.1:
        f = dict(mouth="o", squint=1.0, open_=0.3 + 0.5 * abs(math.sin(t * 9)))
        sq = 1 + 0.08 * math.sin(t * 18)
    elif HUG - 0.1 <= t < SAD:
        f = dict(mouth="smile", squint=1.0)
        sq = 0.92 + 0.04 * math.sin(t * 8)
    elif SAD <= t:
        f = dict(mouth="sad", look=(0.5, 0.6), brows=-0.8, tear=ease(span(t, SAD + 0.3, SAD + 1.0)))
        sq = 0.84
    if t >= MEET:
        a = lerp(-0.38, -2.72, ease(span(t, MEET - 0.5, MEET + 0.5)))
    if t >= MEET - 0.5:
        a = lerp(-0.38, -math.pi + 0.47, ease(span(t, MEET - 0.5, MEET + 0.55)))
        f = dict(mouth="o", wide=1.0, open_=0.6, look=(-0.6, -0.9)) if t < MEET + 0.75 else dict(mouth="grin", squint=0.9)
        sq = 1.0
        hop = 46 * abs(math.sin(t * 11))
    stand(cv, a, hop)
    jelly2(cv, 0, 4, 82, GREEN, t, squash=sq, wob=0.3, face=f)
    if W8 <= t < SUN - 0.05:                                # watering can
        u = back(span(t, W8, W8 + 0.2))
        c.save()
        c.translate(96, -140)
        c.rotate(0.5 * span(t, W8 + 0.1, W8 + 0.3))
        c.scale(u, u)
        cv.rrect(-44, -38, 80, 70, 14)
        cv.fill("#5FA8F5")
        c.move_to(34, 14)
        c.line_to(84, -26)
        cv.stroke("#5FA8F5", 16)
        c.restore()
    c.restore()
    if W8 + 0.25 <= t < SUN:
        for k in range(12):
            v = (t * 2.2 + k / 12) % 1
            cv.ellipse(CX + 6 + (k % 4) * 12 - 14 - 20 * (1 - v), CY - R - 110 + 110 * v, 5, 10)
            cv.fill("#9FDCFF")
    if SUN <= t < SONG:                                     # he pulls the sun closer
        u = back(span(t, SUN, SUN + 0.3)) * (1 - span(t, SONG - 0.15, SONG))
        sx, sy = CX + 60, CY - R - 330
        for k in range(10):
            b = k * TAU / 10 + t * 2
            c.move_to(sx + math.cos(b) * 84 * u, sy + math.sin(b) * 84 * u)
            c.line_to(sx + math.cos(b) * 118 * u, sy + math.sin(b) * 118 * u)
            cv.stroke("#FFD23F", 14)
        cv.ellipse(sx, sy, 70 * u + 1, 70 * u + 1)
        cv.fill("#FFE066")
    if SONG <= t < HUG:
        for k in range(5):
            v = (t - SONG) * 1.1 - k * 0.18
            if 0 < v < 1:
                nx, ny = CX - 90 + v * 150 + 20 * math.sin(v * 9), CY - R - 190 - 90 * math.sin(v * math.pi) - k * 8
                cv.ellipse(nx, ny, 15, 12)
                cv.fill(["#FFD23F", "#9FDCFF", "#FF9CC2"][k % 3], 1 - v * 0.4)
                c.move_to(nx + 13, ny)
                c.line_to(nx + 13, ny - 48)
                c.line_to(nx + 34, ny - 38)
                cv.stroke(["#FFD23F", "#9FDCFF", "#FF9CC2"][k % 3], 7, 1 - v * 0.4)
    if HUG <= t < SAD:
        hearts(cv, CX - 30, CY - R - 170, HUG, t, 4, 0.7)
    # the other one
    stand(cv, math.pi - 0.5, 20 * abs(math.sin(t * 6)) if t > MEET + 0.6 else 0)
    jelly2(cv, 0, 4, 82, PINK, t, wob=0.3, face=dict(mouth="grin", squint=0.8 if t > MEET + 0.6 else 0.0, look=(-0.7 if t < MEET - 0.1 else -1, -0.9 if t < MEET - 0.1 else 0)))
    c.restore()
    c.restore()
    if t > MEET + 0.6:
        hearts(cv, 540, 820, MEET + 0.6, t, 9, 1.2)
    vignette(cv, 0.3)
    headline(cv, t, [(0, "GROW, PLEASE!", "#FFFFFF"), (W8, "WATER", "#9FDCFF"), (SUN, "SUNSHINE", "#FFE066"), (SONG, "A SONG", "#FF9CC2"), (HUG, "A HUG", "#7BE08F"),
                     (SAD, "NOTHING.", "#C9C3E6"), (TURN + 0.3, "WAIT...", "#FFFFFF"), (TURN + 1.5, "WRONG WAY UP!", "#FFD23F"), (MEET + 0.6, "IT WORKED", "#FF9CC2")])
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, SONG, [72, None, 76, 79, None, 76, 77, None, 74, 76, None, 72], 0.16, "mallet", 0.09, [48, 53, 43])
    place(b, tone(900, 0.4, "sine", 0.12, 300), 0.1)
    place(b, pop(0.5), 0.55)
    for k in range(2):
        place(b, boing(0.15), 0.62 + k * 0.25)
    place(b, noise(int(0.8 * SR), 4, 3) * np.hanning(int(0.8 * SR)) * 0.22, W8 + 0.25)
    place(b, chord([note(79), note(83), note(86)], 0.9, "bell", 0.11), SUN + 0.05)
    for k, m in enumerate([72, 76, 79, 84, 81, 79]):
        nn = int(0.17 * SR)
        w = np.arange(nn) / SR
        place(b, np.sin(2 * np.pi * note(m) * w + 1.2 * np.sin(2 * np.pi * 7 * w)) * np.hanning(nn) * 0.26, SONG + k * 0.17)
    place(b, chord([note(60), note(64), note(67)], 1.0, "pluck", 0.14), HUG)
    place(b, tone(500, 0.3, "sine", 0.12, 640), HUG + 0.05)
    for q, m in enumerate([72, 71, 67, 64]):
        place(b, tone(note(m), 0.9, "bell", 0.11), SAD + q * 0.33)
    place(b, tone(120, 1.5, "sine", 0.22, 420), TURN)
    place(b, whoosh(1.4, 0.4), TURN + 0.05)
    for q in range(12):
        place(b, tone(note([60, 64, 67, 72, 76, 79, 84, 88, 91, 96, 98, 100][q]), 0.5, "bell", 0.1), TURN + 0.5 + q * 0.1)
    place(b, chord([note(60), note(67), note(72), note(76)], 1.4, "bell", 0.11), TURN + 1.75)
    for k in range(6):
        place(b, boing(0.1), MEET - 0.5 + k * 0.18)
    bed(b, TURN + 1.9, END, [72, 76, 79, 84, 83, 79, 76, 79], 0.15, "mallet", 0.1, [48, 53, 55, 48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
