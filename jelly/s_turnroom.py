"""THE ROOM TURNS: a space station room that flips a quarter turn each time Mint gets near the cookie. He chases it
across the floor, up what was a wall, over the ceiling. Four misses. Then he stops, sits, opens his mouth, and the next
turn drops the cookie right in. Shape: physics loop with a lesson."""
from kit3 import *

END = 10.9
R = 430                         # half size of the room
CX, CY = 540, 1060
TURNS = [1.9, 3.7, 5.5, 7.3, 9.1]
DUR = 0.55
META = dict(
    title="He chased it 4 times. Then he just waited 🍪",
    description="Every time Mint gets close to the cookie, the whole room turns. So he tries something new: nothing.",
    tags=["jelly", "space station", "cookie", "satisfying", "patience", "funny animation", "twist ending", "cute", "shorts"])


def turn(t):
    a = 0.0
    for k in TURNS:
        a += math.pi / 2 * back(span(t, k, k + DUR), 1.1)
    return a


def fall(t, k):
    return span(t, TURNS[k] + 0.18, TURNS[k] + 0.62) ** 2


def cookie(cv, x, y, a, s=1.0, bites=0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(s, s)
    cv.ellipse(0, 0, 62, 62)
    c.set_source(cv.rgrad(-18, -20, 100, "#F3C27C", "#B9773A", 1, 1))
    c.fill()
    for k in range(7):
        b = k * 2.4
        cv.ellipse(math.cos(b) * (14 + k * 5), math.sin(b) * (14 + k * 5), 10, 9)
        cv.fill("#4A2A1A")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    done = TURNS[4] + 0.62
    cv.vgrad("#0B1030", "#2A1E55")
    for k in range(90):
        x, y = (k * 197.3 + t * 12) % W, (k * 311.7) % H
        r = 1.5 + (k % 4)
        cv.ellipse(x, y, r, r)
        cv.fill("#FFFFFF", 0.35 + 0.5 * abs(math.sin(t * 2 + k)))
    c.set_source(cv.rgrad(150, 1750, 560, "#6FC8FF", "#2A5FBF", 1, 0.0))
    c.arc(150, 1750, 560, 0, TAU)
    c.fill()
    z = key(t, [(0, 1.0), (TURNS[3] + 0.9, 1.0), (TURNS[4], 1.16), (END, 1.22)])
    c.save()
    c.translate(W / 2 + shake_at(t, [k + 0.62 for k in TURNS], 14) * math.sin(t * 90), CY)
    c.scale(z, z)
    c.save()
    c.rotate(turn(t))
    cv.rrect(-R - 60, -R - 60, 2 * R + 120, 2 * R + 120, 70)
    c.set_source(cv.rgrad(-200, -300, 1300, "#E6ECF7", "#8D99BD", 1, 1))
    c.fill()
    cv.rrect(-R, -R, 2 * R, 2 * R, 30)
    cv.fill("#35406E")
    for k in range(4):                                    # four different walls so the turn is easy to read
        c.save()
        c.rotate(k * math.pi / 2)
        cv.rrect(-R, R - 26, 2 * R, 26, 8)
        cv.fill(["#7BE08F", "#FFD23F", "#FF86B8", "#5FD3E8"][k])
        for q in range(5):
            cv.ellipse(-300 + q * 150, R + 30, 9, 9)
            cv.fill("#5A6690")
        c.restore()
    cv.ellipse(0, -60, 170, 170)                          # porthole
    cv.fill("#0B1030")
    cv.stroke("#C9D3EA", 24)
    for k in range(8):
        cv.ellipse(-120 + (k * 67) % 240, -150 + (k * 97) % 190, 4, 4)
        cv.fill("#FFFFFF", 0.9)
    c.restore()
    # actors live in screen directions: each turn they slide to a new floor
    fl = R - 26
    k = sum(1 for q in TURNS if t >= q)                    # turns begun
    u = fall(t, k - 1) if k else 1.0
    side = 1 if k % 2 == 0 else -1
    # the cookie always ends on the opposite corner from him
    jx0, cx0 = -250, 290
    start = 0 if k == 0 else TURNS[k - 1] + 0.62
    stop = TURNS[k] if k < 5 else END
    face = dict(mouth="grin", look=(side, 0))
    flip = 1
    if k < 4:
        run_u = span(t, start + 0.15, stop - 0.05)
        jx = side * lerp(jx0, 150, run_u)
        jh = abs(math.sin(run_u * math.pi * 3)) * 80
        cox, coy = side * cx0, fl - 62
        face = dict(mouth="grin", look=(side, 0), wide=0.2)
    else:
        jx, jh = -250 * side if k == 4 else 250, 0
        cox, coy = side * cx0, fl - 62
    rot, sq = 0.0, 1.0
    if k and u < 1:                                       # tumbling to the new floor
        ps = -side
        pj, pc = (ps * 150, fl), (ps * cx0, fl - 62)
        if k == 5:
            pj, pc = (-250, fl), (cx0, fl - 62)
        tj = (side * jx0, fl)
        tc = (cox, coy)
        if k == 5:                                        # he holds on; the cookie drops into his mouth
            tj, tc = (-250, fl), (-250, fl - 120)
            jx, jh = -250, 0
            a = math.pi * 0.5 * span(t, TURNS[4], TURNS[4] + DUR)
            cox = lerp(pc[0], tc[0], u)
            coy = lerp(pc[1], tc[1], u) - 560 * math.sin(u * math.pi)
        else:
            jx = lerp(pj[0], tj[0], u)
            jh = 330 * math.sin(u * math.pi)
            rot = side * -TAU * u
            cox = lerp(pc[0], tc[0], u)
            coy = lerp(pc[1], tc[1], u) - 480 * math.sin(u * math.pi)
            face = dict(mouth="o", wide=1.0, open_=0.8, brows=-0.7)
    elif k and t < start + 0.2:
        sq = 1 - 0.35 * math.sin(span(t, start, start + 0.2) * math.pi)
        face = dict(mouth="flat", squint=0.9)
    if k == 4 and u >= 1:
        jx = -250
        w = t - start
        face = dict(mouth="flat", look=(1, 0), brows=0.4, squint=0.4) if w < 0.45 else \
            dict(mouth="smile", blink=True) if w < 0.85 else dict(mouth="o", open_=1.8, look=(0.4, -1), wide=0.3)
        sq = 0.93
    if k == 5:
        jx, jh, sq = -250, 0, 0.95
        face = dict(mouth="o", open_=2.2, look=(0.6, -1), wide=0.5)
        if t >= done:
            sq = 1 + 0.12 * math.sin((t - done) * 22) * math.exp(-(t - done) * 2)
            face = dict(mouth="grin", squint=1.0)
    if not (k == 5 and t >= done):
        cookie(cv, cox, coy, t * 2 if u < 1 else side * 0.3)
    jelly2(cv, jx, fl - jh, 112, GREEN, t, squash=sq, rot=rot, wob=0.3, face=face, ground=fl if u >= 1 or k == 5 else None)
    if t >= done:
        droplets(cv, -250, fl - 120, "#D99A52", done, t, 9, 13, 260)
        hearts(cv, -250, fl - 260, done + 0.3, t, 4)
    c.restore()
    vignette(cv, 0.35)
    tries = min(4, sum(1 for q in TURNS if t >= q))
    headline(cv, t, [(0, "GET THE COOKIE", "#FFFFFF"), (TURNS[3] + 1.0, "...JUST WAIT", "#9FD0FF"),
                     (done, "WORTH IT", "#FFD23F")])
    if t < TURNS[3] + 1.0:
        cv.text(f"MISSED: {tries}", W / 2, 290, 72, fill="#FF8A95" if tries else "#FFFFFF")
    return cv


def sound(path):
    b = new_buf(END)
    s = 0
    for k, q in enumerate(TURNS[:4]):
        up = k * 2
        bed(b, s, q, [60 + up, 64 + up, 67 + up, 64 + up], 0.14, "pluck", 0.1, [36 + up])
        place(b, tone(90, 0.5, "sine", 0.35, 190), q)     # the room groans round
        place(b, whoosh(0.5, 0.3), q + 0.1)
        place(b, bonk(0.5), q + 0.62)
        place(b, tone(500, 0.3, "sine", 0.12, 220), q + 0.75)
        s = q + 0.8
    bed(b, TURNS[3] + 1.0, TURNS[4], [72, None, 76, None], 0.3, "bell", 0.07)
    q = TURNS[4]
    place(b, tone(90, 0.5, "sine", 0.35, 190), q)
    place(b, tone(1100, 0.5, "sine", 0.14, 400), q + 0.12)
    place(b, pop(0.5), q + 0.62)
    for j in range(3):
        place(b, tick(0.5), q + 0.7 + j * 0.13)           # crunch
    place(b, chord([note(72), note(76), note(79), note(84)], 1.3, "bell", 0.12), q + 0.75)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
