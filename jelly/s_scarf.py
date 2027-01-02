"""WHO IS THE SCARF FOR: Mint knits. And knits. It is longer than he is, it fills the room, it goes out of the window. A friend tries it
on: much too long. He shakes his head. The last shot follows the scarf over the snow to the one who has never had a scarf that fits: a snake.
Shape: one thing that grows, with a question. The snake's hug ends where the first stitch began."""
from kit3 import *

END = 11.6
GY = 1480
L1, L2, ASK, WIN, TRAVEL, SNAKE, WRAP, HUG = 1.3, 2.7, 4.0, 5.5, 6.3, 7.9, 8.8, 10.1
RED, CREAM = "#E8476A", "#FFF0DC"
META = dict(
    title="This scarf is way too long 🧣 (who is it for?)",
    description="He knits all winter and the scarf keeps growing. It's too long for everybody. Well... almost everybody.",
    tags=["jelly", "knitting", "scarf", "snake", "who is it for", "heartwarming", "wholesome", "cozy", "winter", "shorts"])


def strip(cv, pts, w=58, off=0.0, step=46):
    """striped knitted band along a polyline"""
    c = cv.c
    if len(pts) < 2:
        return
    def path():
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
    c.save()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    path()
    c.set_line_width(w + 12)
    c.set_source_rgba(*hexc("#7A1C38"))
    c.stroke()
    path()
    c.set_line_width(w)
    c.set_source_rgba(*hexc(RED))
    c.stroke()
    c.set_dash([step, step], off)
    path()
    c.set_source_rgba(*hexc(CREAM))
    c.stroke()
    c.set_dash([5, 9], off)
    path()
    c.set_line_width(w * 0.72)
    c.set_source_rgba(*hexc("#7A1C38", 0.13))
    c.stroke()
    c.set_dash([])
    c.restore()


def snow(cv, t, n=60, a=0.9):
    for k in range(n):
        v = (t * (0.12 + 0.05 * (k % 4)) + k * 0.137) % 1
        cv.ellipse((k * 197 + 40 * math.sin(t + k)) % W, v * H, 6 + k % 5, 6 + k % 5)
        cv.fill("#FFFFFF", a)


def needles(cv, x, y, t, busy):
    c = cv.c
    for s in (-1, 1):
        a = s * (0.75 + 0.18 * math.sin(t * 26 + s) * busy)
        c.save()
        c.translate(x, y)
        c.rotate(a)
        cv.rrect(-6, -150, 12, 175, 6)
        cv.fill("#E8B23F")
        cv.ellipse(0, -152, 14, 14)
        cv.fill("#7B6BE0")
        c.restore()


def room(cv, t):
    c = cv.c
    cam = key(t, [(0, (540, 1270, 1.42)), (L1 - 0.1, (540, 1270, 1.42)), (L1, (540, 1190, 1.15)), (L2, (540, 1150, 1.02)), (ASK, (560, 1200, 1.12)), (WIN - 0.1, (560, 1200, 1.12)), (WIN + 0.15, (700, 1060, 1.1)), (TRAVEL, (860, 940, 1.6))])
    Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [L1, L2], 8), t).apply(c)
    c.rectangle(-600, -400, 2600, 2000)
    cv.fill("#7A4B5A")
    for k in range(-4, 16):
        for j in range(9):
            heart(cv, k * 130 + 65 * (j % 2), 120 + j * 170, 0.28, 0.35, "#B87A86")
    c.rectangle(-600, GY - 20, 2600, 1200)
    cv.fill("#A86A42")
    for k in range(6):
        c.rectangle(-600, GY + 40 + k * 90, 2600, 6)
        cv.fill("#8E5634")
    # window with the seasons of his work
    cv.rrect(700, 560, 320, 420, 20)
    cv.fill("#F4E3C8")
    cv.rrect(724, 584, 272, 372, 10)
    c.save()
    c.clip()
    d = sum(1 for q in (L1, L2) if t >= q)
    c.rectangle(700, 560, 320, 420)
    cv.fill(["#FFB36B", "#3A4A9A", "#8FB9E8"][d])
    if d == 1:
        cv.ellipse(900, 670, 36, 36)
        cv.fill("#FFF3C4")
    for k in range(24):
        v = (t * 0.5 + k * 0.17) % 1
        if d:
            cv.ellipse(720 + (k * 71) % 280, 570 + v * 400, 6, 6)
            cv.fill("#FFFFFF")
        elif k < 7:
            cv.ellipse(720 + (k * 71 + 40 * math.sin(t * 3 + k)) % 280, 570 + v * 400, 13, 8)
            cv.fill("#E2603A")
    cv.ellipse(860, 985, 220, 70)
    cv.fill("#FFFFFF" if d else "#8A7A4A")
    c.restore()
    if t < WIN:
        c.rectangle(852, 584, 14, 372)
        cv.fill("#F4E3C8")
        c.rectangle(724, 760, 272, 14)
        cv.fill("#F4E3C8")
    # fireplace
    cv.rrect(40, 900, 300, 590, 16)
    cv.fill("#8C4A4A")
    cv.rrect(90, 1120, 200, 370, 60)
    cv.fill("#2A1420")
    for k in range(3):
        fl = 1 + 0.2 * math.sin(t * 14 + k * 2)
        c.move_to(110 + k * 52, 1480)
        c.curve_to(90 + k * 52, 1380, 130 + k * 52, 1360, 134 + k * 52, 1480 - 210 * fl * (0.7 + 0.3 * (k == 1)))
        c.curve_to(150 + k * 52, 1370, 184 + k * 52, 1390, 166 + k * 52, 1480)
        cv.fill(["#FF8A3C", "#FFD23F", "#FF6B4A"][k])
    cv.rrect(20, 880, 340, 40, 12)
    cv.fill("#5A2E24")
    cv.ellipse(540, GY + 130, 560, 110)
    cv.fill("#4F8A8B")
    # the scarf so far
    mx, my = 540, GY + 70
    o = t * 60
    if t < L1:
        n = 90 + 190 * t / L1
        strip(cv, [(mx - 20, my - 90), (mx - 120, my - 40), (mx - 150, my + 30), (mx - 150 - n * 0.6, my + 50)], 58, o)
    if L1 <= t:
        u = ease(span(t, L1, L2))
        pts = [(mx - 20, my - 90), (mx - 130, my - 30), (mx - 190, my + 60)]
        n = int(6 + 60 * u + 0 * t)
        for k in range(n):
            x = mx - 190 + (k / 11 % 1) * 620 if (k // 11) % 2 == 0 else mx + 430 - (k / 11 % 1) * 620
            pts.append((x, my + 90 + (k / 11) * 44 + 12 * math.sin(k)))
        strip(cv, pts, 54, o)
    if t >= L2:                                              # piles on both sides
        u = back(span(t, L2, L2 + 0.35))
        for s, px in ((-1, 210), (1, 900)):
            for k in range(7):
                yy = GY + 60 - k * 44 * u
                wd = (170 - 15 * k)
                strip(cv, [(px - wd, yy + 10), (px - wd * 0.4, yy - 6), (px + wd * 0.4, yy + 8), (px + wd, yy - 4)], 46, 20 * k)
    if t >= WIN - 0.3:                                       # and out of the window
        u = ease(span(t, WIN - 0.3, WIN + 0.2))
        pts = [(900, GY - 220)]
        for k in range(1, int(20 * u) + 1):
            v = k / 20
            pts.append((lerp(900, 850, v) + 40 * math.sin(v * 6), lerp(GY - 220, 880, v)))
        if u >= 1:
            pts.append((860, 760 if t < TRAVEL else 700))
        strip(cv, pts, 54, -t * 260)
    # armchair and Mint
    f = dict(mouth="smile", look=(-0.2, 1))
    busy = 1.0
    if t < 0.5:
        f = dict(mouth="grin", look=(0, 1), brows=0.4)
    if L1 <= t < L2:
        f = dict(mouth="flat", look=(0, 1), sweat=0.5)
    if L2 <= t < ASK:
        f = dict(mouth="grin", look=(-0.3, 1), sweat=0.4, squint=0.3)
    if ASK + 0.3 <= t < WIN - 0.2:
        busy = 0
        f = dict(mouth="smile", look=(1, -0.2)) if t < ASK + 0.75 else dict(mouth="grin", look=(0.9 * math.sin(t * 15), 0), squint=0.5)
    if t >= WIN - 0.2:
        busy = 0
        f = dict(mouth="grin", look=(1, -1))
    jelly2(cv, mx, my, 118, GREEN, t, wob=0.25, squash=1 + 0.02 * math.sin(t * 26) * busy, face=f, ground=my + 2)
    if busy:
        needles(cv, mx - 10, my - 50, t, 1)
    # the friend who tries it on
    if ASK - 0.15 <= t < WIN + 0.3:
        x = key(t, [(ASK - 0.15, 1300), (ASK + 0.25, 800), (WIN - 0.1, 800), (WIN + 0.3, 1300)])
        y = GY + 110
        ff = dict(mouth="o", open_=0.3, look=(-1, 0), wide=0.5)
        if t > ASK + 0.75:
            ff = dict(mouth="flat", look=(-0.3, 0.9), wide=0.6)
        jelly2(cv, x, y, 105, PINK, t, wob=0.3, face=ff, ground=y)
        for k in range(3 if t > ASK + 0.25 else 0):
            strip(cv, [(x - 98 + 6 * k, y - 20 - k * 30), (x, y - 4 - k * 30), (x + 98 - 6 * k, y - 20 - k * 30)], 32, k * 30)
        for (q, s, wx, col) in ((ASK + 0.25, "FOR ME?", 790, "#D6407A"), (ASK + 0.8, "NOPE", 560, "#2F8F5B")):
            if q <= t < (ASK + 0.78 if wx == 790 else WIN - 0.15):
                p = back(span(t, q, q + 0.15))
                cv.rrect(wx - 130 * p, 1215 - 46 * p, 260 * p, 92 * p, 40 * p)
                cv.fill("#FFFFFF")
                words(cv, s, wx, 1215, 50 * p + 1, col)


def hills(cv, off, t):
    c = cv.c
    cv.vgrad("#6FA0DC", "#E6F1FF")
    for k in range(-1, 12):
        x = k * 420 - off * 0.35 % 420
        cv.ellipse(x, 1500, 330, 300)
        cv.fill("#C5DAF2")
    for k in range(-1, 9):
        x = (k * 330 - off * 0.7) % 2640 - 400
        for q in range(3):
            c.move_to(x - 90 + q * 14, 1400 - q * 90)
            c.line_to(x, 1230 - q * 90)
            c.line_to(x + 90 - q * 14, 1400 - q * 90)
            c.close_path()
            cv.fill("#3F7F78")
            c.move_to(x - 36, 1298 - q * 90)
            c.line_to(x, 1230 - q * 90)
            c.line_to(x + 36, 1298 - q * 90)
            c.close_path()
            cv.fill("#FFFFFF")
    c.rectangle(0, 1400, W, 700)
    cv.fill("#F7FBFF")
    for k in range(14):
        cv.ellipse((k * 211 - off) % 1400 - 100, 1460 + (k * 83) % 380, 90, 12)
        cv.fill("#DCE9F8")


def scene(t):
    cv = Canvas()
    c = cv.c
    if t < TRAVEL:
        c.save()
        room(cv, t)
        c.restore()
    elif t < SNAKE:                                          # run along the scarf over the snow
        u = span(t, TRAVEL, SNAKE)
        off = 4200 * u
        hills(cv, off, t)
        pts = [(x, 1560 + 70 * math.sin((x + off) / 190)) for x in range(-80, 1161, 30)]
        strip(cv, pts, 76, off, 60)
        for k in range(5):                                   # who watches it go by
            x = 500 + k * 900 - off
            if -200 < x < 1280:
                jelly2(cv, x, 1480, 84, [BLUE, YELLOW, PURPLE, ORANGE, PINK][k], t + k, wob=0.3, face=dict(mouth="o", wide=0.8, open_=0.3, look=(1, 0.7)), ground=1482)
        snow(cv, t)
    else:
        hills(cv, 4200, t)
        cam = key(t, [(SNAKE, (540, 1240, 1.25)), (WRAP, (540, 1180, 1.08)), (HUG, (540, 1200, 1.15)), (END, (540, 1200, 1.22))])
        c.save()
        Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [HUG], 8), t).apply(c)
        # snake body: a wave, then curled round Mint
        h = ease(span(t, HUG - 0.45, HUG))
        cold = 1 - span(t, WRAP, HUG - 0.3)
        N = 60
        body = []
        for k in range(N + 1):
            v = k / N
            x1 = 880 - 800 * (1 - v)
            y1 = 1560 + 60 * math.sin(v * 12) * 1.0 + 5 * math.sin(t * 50 + k) * cold
            a = math.pi * 0.75 + v * TAU * 1.35
            x2 = 540 + math.cos(a) * (330 - 40 * v)
            y2 = 1570 + math.sin(a) * 78 - 60 * v
            body.append((lerp(x1, x2, h), lerp(y1, y2, h)))
        hx, hy = body[-1]
        headx, heady = lerp(hx + 10, 760, h), lerp(hy - 190, 1260, h)
        neck = [body[-1], (lerp(hx + 60, 850, h), lerp(hy - 30, 1470, h)), (lerp(hx + 40, 830, h), lerp(hy - 120, 1350, h)), (headx, heady + 30)]
        # smooth neck
        nk = []
        for k in range(16):
            v = k / 15
            p = [(1 - v) ** 3, 3 * v * (1 - v) ** 2, 3 * v * v * (1 - v), v ** 3]
            nk.append((sum(p[i] * neck[i][0] for i in range(4)), sum(p[i] * neck[i][1] for i in range(4))))
        body += nk
        w = span(t, WRAP, HUG - 0.35)
        m = int(len(body) * ease(w))
        def draw(seg, lo=0):
            if len(seg) < 2:
                return
            c.set_line_join(cairo.LINE_JOIN_ROUND)
            for col, lw in (("#2C5C96", 92), (mix("#6FA8E8", "#5FC9B8", 1 - cold), 80)):
                c.move_to(*seg[0])
                for q in seg[1:]:
                    c.line_to(*q)
                cv.stroke(col, lw)
        mx = key(t, [(WRAP - 0.5, -140), (WRAP, 200), (HUG - 0.5, 420), (HUG, 540)])
        hop = 50 * abs(math.sin(t * 10)) if t < HUG - 0.1 else 0
        if h < 0.5:
            draw(body)
            strip(cv, body[:m], 74, 0, 52)
        else:                                                # back half, Mint, front half
            draw(body)
            strip(cv, body[:m], 74, 0, 52)
        f = dict(mouth="grin", look=(1, -0.2)) if t < HUG else dict(mouth="grin", squint=1.0)
        if t > WRAP - 0.5:
            jelly2(cv, mx, 1540 - hop + 45 * h, 122, GREEN, t, wob=0.3, squash=1 + 0.05 * h * math.sin(t * 5), face=f, ground=1562)
        if h > 0.5:                                          # front of the coil, over his feet
            front = [p for k, p in enumerate(body[:N]) if 28 <= k <= 50]
            strip(cv, front, 74, 0, 52)
        # head
        shiver = 5 * math.sin(t * 60) * cold
        c.save()
        c.translate(headx + shiver, heady)
        cv.ellipse(0, 0, 112, 84)
        cv.fill("#2C5C96")
        cv.ellipse(0, 0, 105, 77)
        cc = mix("#6FA8E8", "#5FC9B8", 1 - cold)
        c.set_source(cv.rgrad(-30, -40, 170, mix(cc, "#FFFFFF", 0.5), cc, 1, 1))
        c.fill()
        ff = dict(mouth="sour", squint=0.5, look=(-0.6, 0), brows=-0.8)
        if t > WRAP - 0.3:
            ff = dict(mouth="o", wide=1.0, open_=0.3, look=(-1, 0.5))
        if t > WRAP + 0.5:
            ff = dict(mouth="grin", look=(-0.6, 0.6))
        if t > HUG - 0.2:
            ff = dict(mouth="smile", squint=1.0)
        draw_face(cv, 100, t, **ff)
        if int(t * 2.2) % 2 and t > WRAP:
            c.move_to(0, 52)
            c.line_to(0, 78)
            c.line_to(-12, 92)
            c.move_to(0, 78)
            c.line_to(12, 92)
            cv.stroke("#FF4F86", 7)
        c.restore()
        if t < WRAP:
            for k in range(2):
                p = back(span(t, SNAKE + 0.2 + k * 0.2, SNAKE + 0.35 + k * 0.2))
                words(cv, "BRRR", headx - 210 + 40 * k, heady - 60 - 90 * k, 54 * p + 1, "#3A6FB8")
        hearts(cv, 560, 1240, HUG, t, 6, 1.1)
        c.restore()
        snow(cv, t, 50)
    for s in (TRAVEL, SNAKE):
        if abs(t - s) < 0.1:
            c.rectangle(0, 0, W, H)
            cv.fill("#FFFFFF", 0.7 * (1 - abs(t - s) / 0.1))
    vignette(cv, 0.3)
    headline(cv, t, [(0, "WHO IS IT FOR?", "#FFFFFF"), (L1, "ONE MONTH LATER", "#FFD8A8"), (L2, "TOO LONG!", "#FF9CA6"), (ASK + 0.2, "NOT HER", "#FFFFFF"), (WIN, "STILL NOT DONE", "#FFD8A8"), (TRAVEL, "SO WHO?!", "#FFD23F"), (SNAKE, "HE'S SO COLD", "#BFE3FF"),
                     (WRAP + 0.2, "IT FITS!", "#8CF0A8"), (HUG, "LONG SCARF, LONG HUG", "#FFD23F")], 84)
    return cv


def sound(path):
    b = new_buf(END)
    q = 0.0
    while q < ASK + 0.3:
        place(b, tick(0.35), q)
        place(b, tone(1500, 0.03, "sine", 0.05), q + 0.06)
        q += 0.12
    bed(b, 0, L2, [67, None, 72, 71, 67, None, 64, None], 0.16, "pluck", 0.14, [48, 45, 41, 43])
    for s in (L1, L2):
        place(b, whoosh(0.3, 0.4), s - 0.1)
        place(b, chord([note(60), note(65), note(69)], 0.5, "bell", 0.11), s)
    bed(b, L2, WIN, [69, None, 74, 72, 69, None, 65, None], 0.14, "pluck", 0.14, [50, 46, 43])
    place(b, tone(520, 0.1, "sine", 0.2, 640), ASK + 0.28)
    place(b, tone(600, 0.16, "sine", 0.2, 820), ASK + 0.42)
    for k in range(2):
        place(b, tone(330 - 60 * k, 0.16, "sine", 0.22, 300 - 60 * k), ASK + 0.82 + k * 0.18)
    place(b, whoosh(0.8, 0.5), WIN - 0.2)
    bed(b, TRAVEL, SNAKE, [60, 64, 67, 72, 74, 72, 67, 64], 0.09, "mallet", 0.17, [36, 41, 43])
    for k in range(5):
        place(b, tone(600 + 60 * k, 0.12, "sine", 0.14, 900), TRAVEL + 0.15 + k * 0.33)
    i = int(SNAKE * SR)
    n = int((WRAP - SNAKE) * SR)
    b[i:i + n] += noise(n, 30, 4) * 0.3
    for k in range(11):
        place(b, tone(210 + 20 * (k % 2), 0.05, "square", 0.05), SNAKE + 0.05 + k * 0.075)
    bed(b, WRAP, HUG, [64, 67, 72, 76, 65, 69, 72, 77], 0.12, "pluck", 0.16, [48, 53])
    place(b, tone(250, 0.9, "sine", 0.14, 900), WRAP)
    place(b, chord([note(60), note(64), note(67), note(72), note(79)], 1.6, "bell", 0.13), HUG)
    bed(b, HUG + 0.15, END, [79, 76, 72, 76, 77, 74, 71, 74], 0.17, "bell", 0.11, [48, 43])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
