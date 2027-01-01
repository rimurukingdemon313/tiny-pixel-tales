"""TUG OF WAR: Mint wants the last sugar cube; one ant pulls back. Then three, then eight, then twenty. He digs in and is
winning... until he sees where the line of ants leads: a tiny baby ant with an empty plate. He lets go, then pushes.
Shape: rivals, a pulling meter, a change of heart."""
from kit3 import *

END = 11.3
GY = 1380
SEE, GIVE, FEED = 6.1, 7.5, 9.2
META = dict(
    title="1 jelly vs 20 ants 🐜 (why won't they let go?)",
    description="One sugar cube. One jelly. Twenty very stubborn ants. Then Mint sees why they need it.",
    tags=["jelly", "ants", "tug of war", "picnic", "kindness", "wholesome", "funny animation", "twist ending", "shorts"])
JOIN = [0.0, 1.5, 1.7] + [2.8 + 0.1 * k for k in range(5)] + [4.1 + 0.07 * k for k in range(12)]


def ant(cv, x, y, s, t, face=-1, pull=0.0, look=0.0, happy=False):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    c.rotate(-0.16 * pull)
    for k in range(3):
        sw = math.sin(t * 16 + k * 2.1) * 12
        c.move_to(-20 + k * 20, -34)
        c.line_to(-34 + k * 30 + sw, 0)
        cv.stroke("#5A2A22", 7)
    for ex, ey, rx, ry in ((-46, -46, 36, 28), (0, -42, 20, 18), (40, -56, 30, 28)):
        cv.ellipse(ex, ey, rx, ry)
        c.set_source(cv.rgrad(ex - 8, ey - 14, rx * 1.5, "#C4604A", "#7A2F26", 1, 1))
        c.fill()
    c.move_to(50, -80)
    c.curve_to(60, -110, 76, -112, 84, -104)
    c.move_to(34, -82)
    c.curve_to(38, -116, 52, -124, 62, -118)
    cv.stroke("#5A2A22", 6)
    if happy:
        c.move_to(40, -60)
        c.curve_to(44, -70, 54, -70, 58, -60)
        cv.stroke("#1C1326", 5)
    else:
        cv.ellipse(50, -62, 11, 13)
        cv.fill("#FFFFFF")
        cv.ellipse(52 + look * 3, -61, 6, 8)
        cv.fill("#1C1326")
    c.restore()


def cube(cv, x, y, a=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(a)
    cv.rrect(-75, -150, 150, 150, 18)
    c.set_source(cv.rgrad(-30, -120, 210, "#FFFFFF", "#D9E2F2", 1, 1))
    c.fill_preserve()
    cv.stroke("#B6C2DA", 5)
    for k in range(12):
        cv.rrect(-60 + (k * 47) % 118, -138 + (k * 31) % 122, 10, 10, 2)
        cv.fill("#FFFFFF" if k % 2 else "#C6D2E8")
    c.restore()


def cubex(t):
    x = key(t, [(0, 540), (1.5, 470), (2.8, 540), (4.1, 600), (5.0, 690), (SEE, 560), (GIVE, 560), (FEED, 1560), (END, 1560)])
    if t < SEE:
        x += 10 * math.sin(t * 15)
    return x


def scene(t):
    cv = Canvas()
    c = cv.c
    cx = cubex(t)
    cam = key(t, [(0, (560, GY - 230, 1.25)), (2.6, (620, GY - 230, 1.15)), (4.3, (800, GY - 250, 0.9)), (SEE - 0.5, (700, GY - 250, 1.0)),
                  (SEE + 0.1, (1780, GY - 200, 1.3)), (SEE + 0.9, (1780, GY - 200, 1.4)), (GIVE - 0.1, (520, GY - 220, 1.5)),
                  (GIVE + 0.3, (620, GY - 230, 1.2)), (FEED, (1560, GY - 230, 1.15)), (END, (1580, GY - 220, 1.25))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [4.2], 10) + (4 if 1.5 < t < SEE - 0.4 else 0), t)
    cv.vgrad("#9ADCF7", "#FFF4D6")
    sunbeams(cv, 120, -120, a=0.18, t=t)
    c.save()
    cm.apply(c, 0.4)
    for k in range(-4, 12):
        cv.ellipse(k * 360, GY - 100, 300, 420 + 90 * (k % 3))
        cv.fill(["#A9DB8E", "#8FCB78"][k % 2])
    c.restore()
    c.save()
    cm.apply(c, 0.8)                                      # a basket and a lemonade jug behind
    cv.rrect(-250, GY - 520, 480, 520, 40)
    cv.fill("#C98F4E")
    for k in range(7):
        cv.rrect(-250, GY - 500 + k * 70, 480, 22, 8)
        cv.fill("#E0AE6C")
    cv.rrect(1050, GY - 470, 240, 470, 50)
    cv.fill("#FFE88A", 0.85)
    cv.ellipse(1170, GY - 380, 70, 70)
    cv.fill("#FFC93C")
    c.restore()
    c.save()
    cm.apply(c)
    c.rectangle(-2500, GY, 7000, 1500)                    # checked cloth
    cv.fill("#FFFFFF")
    for i in range(-10, 30):
        for j in range(7):
            if (i + j) % 2 == 0:
                c.rectangle(i * 170, GY + j * 130, 170, 130)
                cv.fill("#F0616D", 0.85)
    # the baby ant's table: a bottle cap and a leaf plate
    bx = 1840
    cv.ellipse(bx - 90, GY - 8, 95, 20)
    cv.fill("#5DB65A")
    eat = t >= FEED
    jump = abs(math.sin(t * 9)) * 50 if eat else 0
    ant(cv, bx + 60, GY - jump, 0.72, t * (1 if eat else 0.1), -1, happy=eat)
    if not eat and t > SEE - 0.3:                         # dreaming of sugar
        cv.ellipse(bx + 110, GY - 290, 90, 66)
        cv.fill("#FFFFFF", 0.95)
        for q in range(2):
            cv.ellipse(bx + 82 - q * 14, GY - 200 + q * 32, 17 - q * 6, 15 - q * 5)
            cv.fill("#FFFFFF", 0.95)
        c.save()
        c.translate(bx + 110, GY - 262)
        c.scale(0.4, 0.4)
        cube(cv, 0, 0)
        c.restore()
    # the pulling ants: a line to the right of the cube
    for k, tj in enumerate(JOIN):
        if t < tj:
            continue
        row = k % 2
        ax = cx + 130 + (k // 2) * 88 + row * 40
        inn = ease(span(t, tj, tj + 0.35)) if k else 1.0
        ax = lerp(ax + 500, ax, inn)
        ay = GY + row * 26
        if t >= GIVE:                                     # now they walk beside it
            ax += 60
        if t >= FEED:
            ay -= abs(math.sin(t * 8 + k)) * 40
            if ax > 1700 and ax < 2010:
                ax += 320
        ant(cv, ax, ay, 0.8, t + k * 0.37, -1 if t < GIVE or t >= FEED else 1, 1.0 if t < GIVE else 0, happy=t >= FEED)
    tilt = 0.06 * math.sin(t * 15) if t < SEE else 0
    cube(cv, cx, GY + 6 - (abs(math.sin(t * 11)) * 14 if GIVE + 0.3 < t < FEED else 0), tilt)
    # Mint
    f = dict(mouth="flat", brows=0.7, squint=0.5, look=(1, 0))
    lean = -0.22 + 0.05 * math.sin(t * 15)
    sq, hop = 1.0, 0
    if 2.8 <= t < 4.1:
        f = dict(mouth="o", brows=-0.5, wide=0.7, open_=0.4, look=(1, 0), sweat=0.5)
    if 4.1 <= t < 5.2:
        f = dict(mouth="o", brows=-0.8, wide=1.0, open_=0.9, look=(1, 0), sweat=1.0)
        lean = 0.15
    if 5.2 <= t < SEE:
        f = dict(mouth="grin", brows=0.8, look=(1, 0), sweat=0.7)
        lean = -0.4
    if SEE <= t < GIVE:
        lean = 0
        f = dict(mouth="o", wide=0.9, open_=0.2, look=(1, 0.1)) if t < GIVE - 0.35 else dict(mouth="smile", look=(1, 0), tear=0.3)
    if t >= GIVE:
        lean = 0.2
        hop = abs(math.sin(t * 11)) * 30
        f = dict(mouth="grin", brows=0.4, look=(1, 0))
    if t >= FEED:
        lean, hop = 0, abs(math.sin(t * 7)) * 60
        f = dict(mouth="grin", squint=1.0)
    mx = cx - 185
    jelly2(cv, mx, GY + 20 - hop, 125, GREEN, t, squash=sq, rot=lean, wob=0.35, face=f, ground=GY + 20)
    if t < FEED and not SEE <= t < GIVE:
        for dy in (0, 34):                                # his hands on the cube
            c.move_to(mx + 90, GY - 90 - hop + dy)
            c.line_to(cx - 62, GY - 80 + dy)
            cv.stroke("#45C352", 24)
    if t >= FEED:
        hearts(cv, 1900, GY - 180, FEED + 0.1, t, 6)
        confetti(cv, FEED, t, 40, 1150, 2050, GY - 1100)
    c.restore()
    vignette(cv, 0.22)
    n = sum(1 for q in JOIN if t >= q)
    headline(cv, t, [(0, "MINE!", "#FFFFFF"), (1.5, "3 ANTS?", "#FFFFFF"), (2.8, "8 ANTS?!", "#FFD23F"), (4.1, "20 ANTS!!", "#FF8A95"),
                     (5.2, "I'M WINNING!", "#7BE08F"), (SEE, "...OH.", "#9FD0FF"), (GIVE, "GO GO GO!", "#FFFFFF"),
                     (FEED, "DINNER TIME", "#FFD23F")])
    if t < SEE:
        cv.text(f"1 vs {n}", W / 2, 290, 76, fill="#FFFFFF")
    return cv


def sound(path):
    b = new_buf(END)
    for k, (a, z) in enumerate(((0, 1.5), (1.5, 2.8), (2.8, 4.1), (4.1, SEE))):
        bed(b, a, z, [52 + k * 2, 52 + k * 2, 55 + k * 2, 57 + k * 2], 0.17 - 0.015 * k, "pluck", 0.11, [33 + k * 2])
    for q in range(12):
        place(b, tone(170 + (q % 3) * 22, 0.18, "sine", 0.09, 230), 0.3 + q * 0.47)   # straining
    for tj in JOIN[1:]:
        place(b, tone(1100 + 300 * (tj * 7 % 1), 0.05, "square", 0.035), tj + 0.3)     # little feet
    place(b, tone(700, 0.5, "sine", 0.12, 420), SEE)
    for q, n in enumerate([76, 74, 72, 67]):
        place(b, tone(note(n), 0.8, "bell", 0.1), SEE + 0.15 + q * 0.3)
    bed(b, GIVE, FEED, [60, 64, 67, 72, 62, 65, 69, 74], 0.13, "mallet", 0.11, [36, 38])
    place(b, pop(0.5), FEED)
    for j in range(4):
        place(b, tick(0.35), FEED + 0.15 + j * 0.14)
    place(b, chord([note(72), note(76), note(79), note(84)], 1.6, "bell", 0.1), FEED)
    bed(b, FEED + 0.2, END, [84, 79, 76, 79, 81, 84, 88, 84], 0.17, "mallet", 0.09, [48, 53])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
