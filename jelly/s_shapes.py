"""THE WRONG SHAPE: a wooden shape sorter. Circle fits, square fits, triangle fits. Mint fits nowhere: too big, too soft,
stuck. The lid closes on the others' party and he sits outside. Then a star block is stuck half way, crying, and he
remembers what he is: jelly. He turns into a circle, a square, a triangle, a star:
the one hole on the box that never had a block.
Shape: heart, looking for the hole that fits."""
from kit3 import *

END = 11.8
GY = 1420
SAD, IDEA, SHOW = 5.5, 7.1, 7.7
STEPS = [SHOW, SHOW + 0.55, SHOW + 1.1, SHOW + 1.65]
DROP = SHOW + 2.35
META = dict(
    title="Will he ever fit in? 🔺🟦 (wait for it)",
    description="Every block has its own hole. Mint doesn't fit any of them. Then he remembers what he's made of.",
    tags=["jelly", "fit in", "shapes", "satisfying", "heartwarming", "be yourself", "wholesome", "cute", "shorts"])
HX = [250, 540, 830]
HY = 860
COL = ["#FF5F6D", "#4F9BF0", "#FFD23F", "#B98CFF"]


def outline(kind, r, n=48):
    pts = []
    for i in range(n):
        a = i / n * TAU - math.pi / 2
        if kind == 0:
            q = r
        elif kind == 1:
            q = r * 0.92 / max(abs(math.cos(a)), abs(math.sin(a)))
        elif kind == 2:
            b = (a + math.pi / 2 + TAU / 6) % (TAU / 3) - TAU / 6
            q = r * 1.25 * 0.5 / math.cos(TAU / 6 - abs(b))
        else:
            b = abs(((a + math.pi / 2 + TAU / 10) % (TAU / 5)) - TAU / 10) / (TAU / 10)
            q = r * lerp(1.22, 0.56, b)
        pts.append((q * math.cos(a), q * math.sin(a) + (r * 0.16 if kind == 2 else 0)))
    return pts


def draw(cv, pts):
    c = cv.c
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()


def block(cv, x, y, kind, r, rot=0.0, face=None, a=1.0, t=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    p = outline(kind, r)
    draw(cv, [(q[0] + 8, q[1] + 12) for q in p])
    cv.fill(mix(COL[kind], "#1C1326", 0.45), a)
    draw(cv, p)
    c.set_source(cv.rgrad(-r * 0.3, -r * 0.4, r * 1.9, mix(COL[kind], "#FFFFFF", 0.35), COL[kind], a, a))
    c.fill()
    draw_face(cv, r * 0.8, t, **(face or {}))
    c.restore()


def morph(cv, x, y, r, a, b, u, t, face):
    """Mint as a shape: blends outline a into b, drawn with the same glossy look."""
    c = cv.c
    p, q = outline(a, r), outline(b, r)
    u = back(u, 2.2)
    pts = [(lerp(m[0], n[0], u), lerp(m[1], n[1], u)) for m, n in zip(p, q)]
    c.save()
    c.translate(x, y)
    s = 1 + 0.03 * math.sin(t * 20)
    c.scale(s, 1 / s)
    _path(c, pts)
    c.set_source(cv.rgrad(-r * 0.15, r * 0.25, r * 1.5, mix(GREEN, "#FFFFFF", 0.5), mix(GREEN, "#1C1326", 0.25), 0.95, 0.95))
    c.fill_preserve()
    cv.stroke(mix(GREEN, "#1C1326", 0.5), 6, 0.8)
    cv.ellipse(-r * 0.34, -r * 0.44, r * 0.26, r * 0.13)
    cv.fill("#FFFFFF", 0.75)
    draw_face(cv, r * 0.95, t, **face)
    c.restore()


def _path(c, pts):
    from kit2 import _smooth_path
    _smooth_path(c, pts)


def scene(t):
    cv = Canvas()
    c = cv.c
    cam = key(t, [(0, (540, 1080, 1.0)), (SAD - 0.2, (540, 1080, 1.0)), (SAD + 0.4, (540, GY - 170, 1.55)), (IDEA, (540, GY - 190, 1.7)),
                  (SHOW, (540, 1150, 1.15)), (STEPS[3] + 0.3, (540, 1130, 1.1)), (DROP + 0.1, (540, 1050, 1.02))])
    hits = [1.25, 2.15, 3.05, 3.75, 4.35, 4.95, DROP + 0.1]
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, hits, 10), t)
    cv.vgrad("#C9F0E4", "#FFF2D9")
    c.save()
    cm.apply(c, 0.5)
    for k in range(-2, 9):                                # nursery wall: clouds and bunting
        cv.ellipse(k * 230, 420 + 60 * (k % 2), 110, 46)
        cv.fill("#FFFFFF", 0.8)
        cv.ellipse(k * 230 + 60, 400 + 60 * (k % 2), 70, 50)
        cv.fill("#FFFFFF", 0.8)
    c.restore()
    c.save()
    cm.apply(c)
    c.rectangle(-1200, GY, 3600, 1400)
    cv.fill("#F4B183")
    for k in range(-5, 12):
        c.move_to(k * 260, GY)
        c.line_to(k * 260 - 120, GY + 800)
        cv.stroke("#D98F60", 6, 0.6)
    # the sorter box: a big wooden front with three holes
    cv.shadow(540, GY + 14, 620, 60, 0.3)
    cv.rrect(40, 330, 1000, 770, 50)
    c.set_source(cv.rgrad(300, 700, 1000, "#EBC08A", "#C48A4E", 1, 1))
    c.fill()
    cv.rrect(40, 330, 1000, 770, 50)
    cv.stroke("#A56E38", 10)
    for x in (90, 950):
        cv.rrect(x, 1090, 50, GY - 1090, 12)
        cv.fill("#A56E38")
    glow = ease(span(t, DROP, DROP + 0.2))
    c.save()                                              # the star hole nobody has a block for
    c.translate(540, 545)
    draw(cv, outline(3, 142))
    cv.fill("#FFD98A" if glow else "#5A3A22")
    draw(cv, outline(3, 142))
    cv.stroke("#8A5A2E", 8)
    c.restore()
    for k, x in enumerate(HX):
        c.save()
        c.translate(x, HY)
        draw(cv, outline(k, 132))
        cv.fill("#FFD98A" if glow else "#5A3A22")
        draw(cv, outline(k, 132))
        cv.stroke("#8A5A2E", 8)
        c.restore()
        if t >= [1.25, 2.15, 3.05][k] + 0.05:             # each block looks out of its own window
            u = t - [1.25, 2.15, 3.05][k]
            sad = SAD - 0.6 <= t < IDEA
            f = dict(mouth="grin", squint=1.0 if u < 0.7 or t > DROP else 0.0, look=(0, 1)) if not sad else dict(mouth="sad", look=(0, 1), brows=-0.5)
            if SHOW < t < DROP:
                f = dict(mouth="o", wide=0.8, open_=0.5, look=(0, 1))
            hop = 14 * abs(math.sin(t * 8)) if t > DROP else 0
            block(cv, x, HY - hop, k, 118, 0, f, 1.0, t)
    # blocks hop in one by one
    for k, q in enumerate([1.25, 2.15, 3.05]):
        if q - 0.75 <= t < q + 0.05:
            u = span(t, q - 0.75, q)
            sx = [150, 540, 930][k]
            block(cv, lerp(sx, HX[k], u), lerp(GY - 110, HY, ease(u)) - 260 * math.sin(u * math.pi), k, 118, (1 - u) * (k - 1) * 0.6 + TAU * u * (1 if k == 2 else 0),
                  dict(mouth="grin"), 1.0, t)
        elif t < q - 0.75:
            block(cv, [150, 540, 930][k], GY - 110 - 20 * abs(math.sin(t * 6 + k)), k, 118, 0, dict(mouth="grin", look=(0, -0.6)), 1.0, t)
    # Mint
    tries = [3.75, 4.35, 4.95]
    bottom = GY + 150
    x, y, sq, rot, f = 540, bottom, 1.0, 0.0, dict(mouth="grin", look=(0, -0.8))
    if t < 3.05:
        y -= 26 * abs(math.sin(t * 5))
        f["look"] = (math.sin(t * 1.5), -0.9)
    for k, q in enumerate(tries):                          # thuds against every hole and slides down
        if q - 0.35 <= t < q:
            u = span(t, q - 0.35, q)
            x, y = lerp(540 if k == 0 else HX[k - 1], HX[k], u), lerp(bottom if k == 0 else HY + 330, HY + 110, u) - 90 * math.sin(u * math.pi)
            f = dict(mouth="grin", look=(0, -1))
        elif q <= t < q + 0.25:
            x, y = HX[k], HY + 110 + 220 * ease((t - q) / 0.25)
            sq = 0.7
            f = dict(mouth="o", squint=1.0, open_=0.5)
    if 5.2 <= t < SAD:
        u = span(t, 5.2, SAD)
        x, y, rot = lerp(HX[2], 540, u), lerp(HY + 330, bottom, u * u), 0.5 * (1 - u)
        f = dict(mouth="sad", brows=-0.7)
    if SAD <= t < IDEA:
        x, y, sq = 540, bottom, 0.86
        f = dict(mouth="sad", brows=-0.8, look=(0, 0.8), tear=ease(span(t, SAD + 0.2, SAD + 0.9)))
        if t > IDEA - 0.45:                                # his own belly wobbles: wait a second...
            f = dict(mouth="o", wide=0.8, open_=0.2, look=(0, 0.9))
            sq = 0.95 + 0.1 * math.sin(t * 30)
    if t < IDEA:
        jelly2(cv, x, y, 125, GREEN, t, squash=sq, rot=rot, wob=0.6 if SAD < t else 0.3, face=f, ground=bottom)
    elif t < DROP + 0.1:
        k = sum(1 for q in STEPS if t >= q)                # circle, square, triangle, star
        seq = [0, 0, 1, 2, 3]
        u = span(t, STEPS[k - 1], STEPS[k - 1] + 0.22) if k else 0
        cv.shadow(540, bottom + 8, 150, 26, 0.3)
        hop = 90 * math.sin(span(t, STEPS[k - 1], STEPS[k - 1] + 0.4) * math.pi) if k else 20
        f = dict(mouth="grin", look=(0, -0.3), wide=0.3) if k < 4 else dict(mouth="grin", squint=1.0)
        yy, xx, rr = bottom - 130 - hop, 540, 140
        if t > DROP - 0.35:
            v = span(t, DROP - 0.35, DROP + 0.05)
            yy = lerp(bottom - 130, 545, v) - 60 * math.sin(v * math.pi)
        morph(cv, xx, yy, rr, seq[k - 1] if k else 0, seq[k], u, t, f)
        for q in range(8):
            a = span(t, STEPS[k - 1], STEPS[k - 1] + 0.35) if k else 0
            if 0 < a < 1:
                b = q * TAU / 8
                c.move_to(540 + math.cos(b) * (190 + 60 * a), yy + math.sin(b) * (190 + 60 * a))
                c.line_to(540 + math.cos(b) * (220 + 90 * a), yy + math.sin(b) * (220 + 90 * a))
                cv.stroke("#FFD23F", 12, 1 - a)
    else:                                                  # on top of the box as the star of the party
        w = t - DROP - 0.1
        yy = 545 - 12 * abs(math.sin(w * 8))
        for q in range(12):
            a = span(t, DROP + 0.05, DROP + 0.6)
            if 0 < a < 1:
                b = q * TAU / 12
                c.move_to(540 + math.cos(b) * (190 + 80 * a), 545 + math.sin(b) * (190 + 80 * a))
                c.line_to(540 + math.cos(b) * (230 + 190 * a), 545 + math.sin(b) * (230 + 190 * a))
                cv.stroke("#FFD23F", 14, 1 - a)
        morph(cv, 540, yy, 134, 3, 3, 1, t, dict(mouth="grin", squint=1.0))
        hearts(cv, 860, 620, DROP + 0.2, t, 5)
        confetti(cv, DROP, t, 60, 0, W, 300)
    c.restore()
    vignette(cv, 0.2)
    headline(cv, t, [(0, "FIND YOUR PLACE", "#FFFFFF"), (3.4, "NOPE.", "#FF8A95"), (4.05, "NOPE!", "#FF8A95"), (4.65, "NOPE!!", "#FF8A95"),
                     (SAD, "HE FITS NOWHERE", "#9FD0FF"), (IDEA, "WAIT. I'M JELLY!", "#7BE08F"), (DROP, "THE MISSING PIECE", "#FFD23F")])
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, 3.4, [72, 76, 79, 76, 74, 77, 81, 77], 0.18, "mallet", 0.09, [48, 43])
    for k, q in enumerate([1.25, 2.15, 3.05]):
        place(b, whoosh(0.4, 0.2), q - 0.6)
        place(b, bonk(0.45), q)
        place(b, tone(note([72, 76, 79][k]), 0.6, "bell", 0.17), q + 0.03)
    for k, q in enumerate([3.75, 4.35, 4.95]):
        place(b, tone(240, 0.22, "sine", 0.35, 110), q)
        place(b, noise(int(0.12 * SR), 10, k) * env(int(0.12 * SR), 0.002, 0.03) * 0.5, q)
        place(b, tone(700 - k * 90, 0.25, "sine", 0.1, 260), q + 0.05)
    for q, n in enumerate([72, 71, 67, 64]):
        place(b, tone(note(n), 0.9, "bell", 0.1), SAD + q * 0.33)
    place(b, tone(300, 0.4, "sine", 0.16, 900), IDEA - 0.1)
    for k, q in enumerate(STEPS):
        place(b, pop(0.45), q)
        place(b, chord([note(60 + [0, 4, 7, 12][k]), note(64 + [0, 4, 7, 12][k])], 0.5, "mallet", 0.14), q)
    place(b, whoosh(0.4, 0.35), DROP - 0.35)
    place(b, chord([note(72), note(76), note(79), note(84)], 1.6, "bell", 0.11), DROP + 0.05)
    bed(b, DROP + 0.1, END, [84, 79, 76, 79, 86, 81, 77, 81], 0.14, "mallet", 0.1, [48, 53])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
