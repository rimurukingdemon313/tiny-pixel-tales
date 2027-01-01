"""THE LAST COLOUR: a grey world, one green jelly. He gives a little to the tree, to the grass, to the balloon of a grey kid,
to the whole sky: each time he gets paler, until he is grey himself. Then it rains colour: everyone he helped gives some back,
and he is every colour. Shape: a gift that empties the giver."""
from kit3 import *

END = 11.6
GY = 1440
TREE, GRASS, KID, SKY, GONE, RET, FULL = 1.1, 2.3, 3.6, 4.9, 6.2, 7.6, 9.2
META = dict(
    title="He gave away all his color 🎨 (what happens next...)",
    description="One green jelly in a grey world. He gives a little color to everyone who asks. Soon there is none left for him.",
    tags=["jelly", "color", "grey world", "kindness", "heartwarming", "wholesome", "satisfying", "rainbow", "animation", "shorts"])


def gray(col, u):
    """col when u = 1, its grey when u = 0"""
    r, g, b = hexc(col)[:3]
    v = 0.35 + 0.5 * (0.3 * r + 0.59 * g + 0.11 * b)
    return mix("#%02x%02x%02x" % ((int(v * 255),) * 3), col, clamp(u))


def splash(cv, x, y, t, t0, col):
    u = (t - t0) / 0.6
    if not 0 <= u < 1:
        return
    for k in range(14):
        a = k * TAU / 14
        d = 190 * (1 - (1 - u) ** 2) * (0.7 + 0.3 * (k % 3))
        r = 26 * (1 - u) + 1
        cv.ellipse(x + math.cos(a) * d, y + math.sin(a) * d, r, r)
        cv.fill(col)
    cv.ellipse(x, y, 260 * u, 260 * u)
    cv.stroke(col, 26 * (1 - u) + 1, 1 - u)


def scene(t):
    cv = Canvas()
    c = cv.c
    tr, gr, kd, sk = (ease(span(t, q + 0.25, q + 0.8)) for q in (TREE, GRASS, KID, SKY))
    cv.vgrad(gray("#5CC4F7", sk), gray("#FFE3B8", sk))
    cam = key(t, [(0, (540, 1060, 1.15)), (TREE, (560, 1060, 1.1)), (GRASS, (540, 1120, 1.15)), (KID, (640, 1120, 1.2)), (SKY - 0.1, (600, 1120, 1.15)), (SKY + 0.5, (540, 900, 0.95)), (GONE - 0.1, (540, 920, 0.95)),
                  (GONE + 0.5, (500, 1200, 1.55)), (RET - 0.1, (500, 1200, 1.55)), (RET + 0.5, (540, 1080, 1.05)), (FULL, (540, 1080, 1.1)), (END, (540, 1120, 1.25))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [FULL], 18), t)
    c.save()
    cm.apply(c, 0.35)
    if sk > 0.02:                                            # a sun and a rainbow come with the sky
        for k, col in enumerate(("#FF5F6D", "#FF9A3C", "#FFD23F", "#5FE36A", "#4F9BF0", "#B98CFF")):
            c.new_path()
            c.arc(540, 1180, 700 - k * 38, math.pi, math.pi + math.pi * sk)
            cv.stroke(col, 38, 0.75 * ease(span(t, FULL - 0.4, FULL + 0.3)) + 0.0)
    cv.ellipse(860, 430, 86, 86)
    cv.fill(gray("#FFD84A", sk))
    for k in range(4):
        x = (k * 410 + t * 26) % 1700 - 300
        cv.ellipse(x, 520 + 110 * (k % 2), 130, 42)
        cv.ellipse(x + 46, 490 + 110 * (k % 2), 74, 46)
        cv.fill(mix("#C9C9C9", "#FFFFFF", sk))
    for k in range(-2, 8):
        cv.ellipse(k * 260, 1330, 230, 250 + 60 * (k % 2))
        cv.fill(gray(["#8FD08A", "#7CC47E"][k % 2], gr))
    c.restore()
    c.save()
    cm.apply(c)
    c.rectangle(-900, GY, 2900, 1500)
    cv.fill(gray("#58B863", gr))
    c.rectangle(-900, GY, 2900, 26)
    cv.fill(gray("#86DB7C", gr))
    for k in range(40):                                      # grass and flowers
        x = -500 + k * 54
        c.move_to(x, GY + 8)
        c.line_to(x + 8 + 5 * math.sin(t * 2 + k), GY - 28 - 8 * (k % 3))
        cv.stroke(gray("#4FAE5A", gr), 8)
        if k % 4 == 0:
            y = GY + 90 + (k * 53) % 330
            g = 0.55 + 0.6 * back(clamp(gr * 1.3 - 0.3))
            for q in range(5):
                a = q * TAU / 5
                cv.ellipse(x + math.cos(a) * 17 * g, y + math.sin(a) * 17 * g, 12 * g, 12 * g)
                cv.fill(gray(["#FF6FA3", "#FFD23F", "#FFFFFF", "#B98CFF"][(k // 4) % 4], gr))
            cv.ellipse(x, y, 9 * g, 9 * g)
            cv.fill(gray("#FF9A3C", gr))
    # the tree
    c.move_to(900, GY + 10)
    c.curve_to(880, GY - 160, 910, GY - 260, 900, GY - 360)
    cv.stroke(gray("#8A5A35", tr), 60)
    for k, (dx, dy, r) in enumerate(((-120, -400, 120), (110, -410, 125), (0, -520, 150), (-60, -380, 110), (60, -390, 110))):
        sw = 8 * math.sin(t * 1.6 + k)
        cv.ellipse(900 + dx + sw, GY + dy, r, r * 0.92)
        cv.fill(gray(["#3FA35B", "#4BB868", "#5CCB77"][k % 3], tr))
    for k in range(7):
        cv.ellipse(810 + (k * 67) % 190, GY - 590 + (k * 91) % 220, 19, 19)
        cv.fill(gray("#FF4D5E", tr))
    # the kid and a balloon
    kx = key(t, [(0, 1300), (KID - 0.7, 1300), (KID - 0.1, 700), (SKY - 0.3, 700), (SKY + 0.3, 760)])
    kh = 40 * abs(math.sin(t * 12)) * (KID - 0.7 < t < KID - 0.1) + 34 * abs(math.sin(t * 9)) * (KID + 0.5 < t < SKY)
    bx, by = kx + 76 + 14 * math.sin(t * 2), GY - 420 - kh
    c.move_to(kx + 40, GY - 50 - kh)
    c.curve_to(kx + 70, GY - 160 - kh, bx - 20, by + 190, bx, by + 84)
    cv.stroke("#FFFFFF", 5)
    cv.ellipse(bx, by, 72, 84)
    cv.fill(gray("#FF4D6D", kd))
    cv.ellipse(bx - 24, by - 30, 15, 22)
    cv.fill("#FFFFFF", 0.6)
    kf = dict(mouth="sad", look=(-1, 0), brows=-0.6) if t < KID + 0.3 else dict(mouth="grin", look=(-0.6, -0.6)) if t < GONE else dict(mouth="o", look=(-1, 0), wide=0.5, open_=0.2) if t < RET else dict(mouth="grin", look=(-1, 0))
    jelly2(cv, kx, GY + 14 - kh, 70, gray("#FF86B8", kd), t, wob=0.3, face=kf, ground=GY + 14)
    # Mint: how green is he
    full = key(t, [(0, 1), (TREE, 1), (TREE + 0.4, 0.78), (GRASS, 0.78), (GRASS + 0.4, 0.54), (KID, 0.54), (KID + 0.4, 0.34), (SKY, 0.34), (SKY + 0.5, 0.0)])
    x = key(t, [(0, 440), (TREE - 0.25, 440), (TREE, 600), (GRASS - 0.35, 600), (GRASS, 420), (KID - 0.1, 420), (KID, 480), (SKY - 0.3, 480), (SKY, 440), (END, 440)])
    y, sq = GY + 20, 1.0
    f = dict(mouth="smile", look=(0.6, -0.5))
    for q, h in ((TREE, 200), (GRASS, 160), (KID, 90), (SKY, 330)):
        u = span(t, q - 0.35, q + 0.25)
        if 0 < u < 1:
            y -= h * math.sin(u * math.pi)
            sq = 1.12
            f = dict(mouth="grin", squint=1.0)
    if KID - 0.6 < t < KID - 0.35:
        f = dict(mouth="smile", look=(1, 0))
    if SKY + 0.25 <= t < GONE:
        f = dict(mouth="smile", look=(0.2, -1))
        sq = 0.95
    if GONE <= t < RET:
        f = dict(mouth="flat", look=(0, 1), wide=0.3) if t < GONE + 0.5 else dict(mouth="smile", look=(0.7, 0), brows=-0.6, tear=0.4)
        sq = 0.86
    if RET <= t < FULL:
        f = dict(mouth="o", wide=1.0, open_=0.6, look=(math.sin(t * 5), -0.6))
        sq = 1 + 0.05 * math.sin(t * 22)
    if t >= FULL:
        f = dict(mouth="grin", look=(0, 0), wide=0.4) if t < FULL + 0.6 else dict(mouth="grin", squint=1.0)
        y -= 70 * abs(math.sin((t - FULL) * 6.5))
    col = gray(GREEN, full)
    if t >= RET:
        got = ease(span(t, RET + 0.5, FULL))
        wheel = ["#FF6FA3", "#FF9A3C", "#FFD23F", "#5FE36A", "#4FC3F0", "#B98CFF"]
        p = (t * 2.2) % 6
        rb_ = mix(wheel[int(p)], wheel[(int(p) + 1) % 6], p - int(p))
        col = mix("#BDBDBD", rb_, got)
    jelly2(cv, x, y, 120, col, t, squash=sq, wob=0.3, face=f, ground=GY + 20)
    if t >= FULL - 0.5:                                      # bands of colour inside him
        g = 0.02 + span(t, FULL - 0.5, FULL + 0.1)
        for k in range(6):
            a = k * TAU / 6 + t * 2
            cv.ellipse(x + math.cos(a) * 210, y - 120 + math.sin(a) * 190, 22 * g, 22 * g)
            cv.fill(["#FF6FA3", "#FF9A3C", "#FFD23F", "#5FE36A", "#4FC3F0", "#B98CFF"][k])
    for q, tx, ty in ((TREE, 830, GY - 380), (GRASS, 420, GY + 10), (KID, bx, by), (SKY, 540, GY - 640)):
        splash(cv, tx, ty, t, q + 0.15, GREEN)
        u = span(t, q - 0.05, q + 0.2)
        if 0 < u < 1:
            cv.ellipse(lerp(x, tx, u), lerp(y - 130, ty, u), 34, 34)
            cv.fill(GREEN)
    if RET <= t < FULL + 0.1:                                # it all comes back
        for k in range(36):
            u = span(t, RET + 0.03 * (k % 18), RET + 0.9 + 0.03 * (k % 18))
            if 0 < u < 1:
                sx, sy, col2 = [(900, GY - 430, "#4BB868"), (kx, GY - 80, "#FF86B8"), (540, 420, "#4FC3F0"), (860, 560, "#FFD23F"), (120 + k * 20, GY + 60, "#FF9A3C"), (bx, by, "#FF4D6D")][k % 6]
                px, py = lerp(sx, x, u * u), lerp(sy, y - 110, u * u) - 190 * math.sin(u * math.pi)
                r = 24 - 8 * u
                cv.ellipse(px, py, r, r)
                cv.fill(col2)
    if t > FULL + 0.2:
        hearts(cv, 440, GY - 320, FULL + 0.2, t, 7, 1.1)
    c.restore()
    if FULL <= t < FULL + 0.3:
        c.rectangle(0, 0, W, H)
        cv.fill("#FFFFFF", 0.75 * (1 - (t - FULL) / 0.3))
    vignette(cv, 0.22)
    headline(cv, t, [(0, "THE LAST COLOR", "#FFFFFF"), (TREE, "SOME FOR THE TREE", "#8CF0A8"), (GRASS, "SOME FOR THE GRASS", "#8CF0A8"), (KID, "SOME FOR YOU", "#FFB3D0"), (SKY, "AND THE SKY", "#AEE4FF"),
                     (GONE, "NONE LEFT FOR HIM", "#E4E4E4"), (RET, "WAIT...", "#FFFFFF"), (FULL, "ALL OF THEM", "#FFD23F")], 82)
    if t < RET:                                              # how much is left
        cv.rrect(290, 262, 500, 46, 23)
        cv.fill("#1C1326", 0.65)
        if full > 0.02:
            cv.rrect(298, 270, max(30, 484 * full), 30, 15)
            cv.fill(GREEN)
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, SKY, [60, None, 64, None, 67, None, 64, None, 65, None, 69, None, 67, None, 64, None], 0.16, "mallet", 0.1, [36, 41, 43])
    for k, (q, m) in enumerate(((TREE, 72), (GRASS, 74), (KID, 76), (SKY, 79))):
        place(b, tone(300, 0.3, "sine", 0.14, 700), q - 0.3)
        place(b, pop(0.6), q + 0.17)
        place(b, chord([note(m), note(m + 4), note(m + 7)], 0.9, "bell", 0.11), q + 0.2)
    for k in range(3):
        place(b, tone(1100, 0.15, "sine", 0.06, 850), KID - 0.5 + k * 0.2)
    for k, m in enumerate([67, 65, 64, 60, 59]):
        place(b, tone(note(m), 0.9, "bell", 0.12), GONE + k * 0.26)
    for k in range(24):
        place(b, tone(note([60, 64, 67, 72, 76, 79, 84, 88][k % 8]), 0.3, "bell", 0.07), RET + k * 0.065)
    place(b, tone(180, 1.5, "sine", 0.18, 900), RET + 0.05)
    place(b, whoosh(0.5, 0.5), FULL - 0.45)
    place(b, chord([note(60), note(64), note(67), note(72), note(76), note(79)], 1.6, "bell", 0.11), FULL)
    place(b, tone(65, 0.4, "sine", 0.45, 45), FULL)
    bed(b, FULL + 0.3, END, [72, 76, 79, 84, 81, 79, 77, 79], 0.13, "mallet", 0.13, [48, 53, 55, 48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
