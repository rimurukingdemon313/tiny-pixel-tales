"""THE CLAW: one coin left, one teddy. Slips. Slips. Mint climbs in by himself, and the claw comes down... on him. It carries
him to the chute: a giant happy face outside. He is the prize. And the teddy sits in the glass and waves. Shape: trade places."""
from kit3 import *

END = 11.0
FL = 1330                                              # floor of the glass box
T1, T2, T3, IN, GRAB, LIFT, DROP, WIN = 0.3, 2.3, 4.2, 5.2, 6.6, 7.2, 8.3, 9.0
META = dict(
    title="The claw machine is rigged 🧸 (so he climbed in)",
    description="First try: it slips. Second try: it slips. Third try: he goes in himself. Bad idea.",
    tags=["jelly", "claw machine", "arcade", "teddy bear", "rigged", "unexpected", "funny animation", "twist ending", "shorts"])


def teddy(cv, x, y, s, t, wave=False, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    br, lt = "#C98A4E", "#F2CF9C"
    for k in (-1, 1):
        cv.ellipse(k * 58, -6, 40, 30)
        cv.fill(br)
        cv.ellipse(k * 62, -6, 22, 18)
        cv.fill(lt)
        cv.ellipse(k * 62, -232, 32, 32)
        cv.fill(br)
        cv.ellipse(k * 62, -232, 18, 18)
        cv.fill(lt)
    cv.ellipse(0, -66, 78, 74)
    cv.fill(br)
    cv.ellipse(0, -60, 50, 50)
    cv.fill(lt)
    a = -1.0 + 0.45 * math.sin(t * 12) if wave else 0.9
    for k in (-1, 1):
        c.save()
        c.translate(k * 66, -104)
        c.rotate(k * (a if k == 1 else 0.9))
        cv.ellipse(k * 36, 0, 46, 23)
        cv.fill(br)
        c.restore()
    cv.ellipse(0, -178, 88, 78)
    cv.fill(br)
    cv.ellipse(0, -158, 40, 30)
    cv.fill(lt)
    cv.ellipse(0, -170, 14, 10)
    cv.fill("#3A2416")
    for k in (-1, 1):
        cv.ellipse(k * 34, -194, 11, 13)
        cv.fill("#1C1326")
        cv.ellipse(k * 34 - 3, -198, 4, 4)
        cv.fill("#FFFFFF")
    c.move_to(-14, -152)
    c.curve_to(-6, -142, 6, -142, 14, -152)
    cv.stroke("#3A2416", 6)
    c.move_to(-34, -112)
    c.line_to(34, -94)
    c.line_to(34, -122)
    c.line_to(-34, -94)
    c.close_path()
    cv.fill("#FF5F6D")
    c.restore()


def claw(cv, x, y, op):
    """y = tip of the closed claw."""
    c = cv.c
    c.move_to(x, 380)
    c.line_to(x, y - 190)
    cv.stroke("#B9C3DB", 12)
    cv.rrect(x - 46, y - 220, 92, 66, 18)
    cv.fill("#FF5F6D")
    for s in (-1, 1):
        o = 30 + 90 * op
        c.move_to(x + s * 26, y - 160)
        c.line_to(x + s * (50 + o), y - 92)
        c.line_to(x + s * (14 + o * 0.9), y - 4)
        cv.stroke("#E8EDF7", 20)
        cv.ellipse(x + s * (50 + o), y - 92, 13, 13)
        cv.fill("#8892AA")


def scene(t):
    cv = Canvas()
    c = cv.c
    cv.vgrad("#2A1250", "#6A1F6E")
    cam = key(t, [(0, (540, 980, 1.0)), (T2, (540, 960, 1.04)), (IN, (540, 960, 1.0)), (GRAB - 0.1, (540, 1010, 1.2)), (LIFT, (540, 960, 1.05)), (DROP, (460, 980, 1.05)),
                  (WIN, (470, 1080, 1.1)), (END, (480, 1060, 1.16))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [GRAB, DROP + 0.45], 14), t)
    for k in range(26):
        x, y = (k * 223) % W, (k * 397) % H
        cv.ellipse(x, y, 34, 34)
        cv.fill(["#FF6FA3", "#5FD3E8", "#FFD23F"][k % 3], 0.10 + 0.10 * math.sin(t * 3 + k))
    c.save()
    cm.apply(c)
    # cabinet
    cv.rrect(60, 250, 960, 1560, 50)
    cv.fill("#FF4F86")
    cv.rrect(60, 1400, 960, 410, 50)
    cv.fill("#D93670")
    cv.rrect(110, 360, 860, 980, 26)
    cv.fill("#BFEBFF")
    c.rectangle(110, 1040, 860, 290)
    cv.fill("#A5DAF5")
    cv.rrect(90, 262, 900, 84, 30)
    cv.fill("#FFD23F")
    for k in range(12):
        cv.ellipse(140 + k * 73, 304, 17, 17)
        cv.fill("#FFFFFF" if (k + int(t * 6)) % 2 else "#FF8A3D")
    c.rectangle(110, FL - 6, 860, 30)
    cv.fill("#7A5CFF")
    for k in range(11):                                      # soft balls
        x = 330 + k * 62
        cv.ellipse(x, FL - 24 - 12 * (k % 2), 42, 42)
        cv.fill(["#FFD23F", "#5FD3E8", "#FF9CC2", "#7BE08F", "#C79BFF"][k % 5])
        cv.ellipse(x - 12, FL - 40 - 12 * (k % 2), 11, 9)
        cv.fill("#FFFFFF", 0.6)
    cv.rrect(116, FL - 190, 180, 210, 12)                    # chute
    cv.fill("#FFFFFF", 0.5, keep=True)
    cv.stroke("#7A5CFF", 10)
    words(cv, "PRIZE", 206, FL - 225, 40, "#7A5CFF")
    # claw path
    rest = 690
    cx = key(t, [(0, 600), (T1, 600), (T1 + 1.5, 600), (T2 - 0.2, 380), (T2, 380), (T2 + 0.3, 600), (GRAB - 0.9, 600), (LIFT + 0.3, 600), (DROP, 206), (END, 206)])
    low = FL - 250
    cy = key(t, [(0, rest), (T1, rest), (T1 + 0.5, low), (T1 + 0.75, low), (T1 + 1.25, rest), (T2 + 0.3, rest), (T2 + 0.75, low), (T2 + 0.95, low), (T2 + 1.5, rest),
                 (GRAB - 0.5, rest), (GRAB, FL - 150), (LIFT, FL - 150), (LIFT + 0.45, rest + 60), (END, rest)])
    op = key(t, [(0, 1), (T1 + 0.5, 1), (T1 + 0.72, 0.35), (T1 + 1.0, 0.35), (T1 + 1.1, 1), (T2 + 0.75, 1), (T2 + 0.93, 0.35), (T2 + 1.25, 0.35), (T2 + 1.33, 1), (GRAB - 0.05, 1.1),
                 (GRAB + 0.12, 0.62), (DROP, 0.62), (DROP + 0.1, 0.75), (END, 0.75)])
    # teddy: lifted a little twice, falls twice
    tx, ty, tr = 600, FL - 44, 0.0
    for q, lift in ((T1, 1.05), (T2, 1.28)):
        if q + 0.75 <= t < q + lift:
            ty = FL - 44 - (low - key(t, [(q + 0.75, low), (q + (1.25 if q == T1 else 1.5), rest)]))
        elif q + lift <= t < q + lift + 0.35:
            h0 = low - key(q + lift, [(q + 0.75, low), (q + (1.25 if q == T1 else 1.5), rest)])
            v = (t - q - lift) / 0.35
            ty = FL - 44 - h0 * max(0, 1 - (v * 1.5) ** 2) - 30 * math.sin(clamp((v - 0.66) * 3) * math.pi)
            tr = 0.3 * math.sin(v * 9) * (1 - v)
    if t > IN + 0.6:
        tx = key(t, [(IN + 0.6, 600), (IN + 0.9, 800)])
    teddy(cv, tx, ty, 1.0, t, wave=t > WIN, rot=tr)
    # Mint: outside at the lower right, then in through the top, then the prize
    x, y, r, sq, rot = 790, 1790, 120, 1.0, 0.0
    f = dict(mouth="grin", look=(-0.5, -1))
    inside = IN <= t < DROP + 0.5
    if t < T2:
        f = dict(mouth="grin", look=(-0.6, -1)) if t < T1 + 1.05 else dict(mouth="o", wide=1.0, open_=0.7, look=(-0.6, -0.8))
    elif t < T3:
        f = dict(mouth="flat", look=(-0.6, -1), brows=0.5) if t < T2 + 1.3 else dict(mouth="sour", look=(-0.5, -0.8), brows=1.0)
    elif t < IN:
        f = dict(mouth="sour", look=(0, 0), brows=1.0) if t < T3 + 0.55 else dict(mouth="grin", look=(-0.2, -1), brows=0.7)
        sq = 1 - 0.3 * ease(span(t, IN - 0.35, IN - 0.05))
    if t < IN:
        y -= 20 * abs(math.sin(t * 5))
        jelly2(cv, x, y, r, GREEN, t, squash=sq, wob=0.3, face=f, ground=1795)
    if inside:
        v = span(t, IN, IN + 0.6)
        x, y = lerp(790, 600, v), lerp(1790, FL - 50, v) - 1000 * math.sin(v * math.pi) ** 0.8 * (1 - 0.3 * v)
        r = lerp(120, 108, v)
        sq = 1.1 if v < 1 else 1 - 0.25 * math.sin(span(t, IN + 0.6, IN + 0.85) * math.pi)
        f = dict(mouth="grin", look=(1, 0)) if t < GRAB - 0.55 else dict(mouth="flat", wide=0.6, look=(0.2, -1))
        if t >= GRAB:
            f = dict(mouth="o", wide=1.0, open_=1.0, look=(0, 0), brows=-0.9)
            x = cx
            y = cy + 100
            rot = 0.14 * math.sin(t * 9) if t > LIFT else 0
            sq = 1.06
        if t >= DROP + 0.05:
            v = span(t, DROP + 0.05, DROP + 0.5)
            x, y = 206, lerp(rest + 110, FL + 20, v * v)
            sq = 1.2
            r = 86
        if v > 0 and t < DROP + 0.5:
            jelly2(cv, x, y, r, GREEN, t, squash=sq, rot=rot, wob=0.35, face=f)
    claw(cv, cx, cy, op)
    # glass shine
    for k in range(2):
        c.move_to(780 + k * 90, 380)
        c.line_to(820 + k * 90, 380)
        c.line_to(560 + k * 90, 1320)
        c.line_to(520 + k * 90, 1320)
        c.close_path()
        cv.fill("#FFFFFF", 0.13)
    # control panel and prize flap
    cv.rrect(420, 1440, 300, 110, 30)
    cv.fill("#A8225A")
    c.move_to(500, 1480)
    jx = 26 * math.sin(t * 8) * (t < T3)
    c.line_to(500 + jx, 1400)
    cv.stroke("#E8EDF7", 16)
    cv.ellipse(500 + jx, 1390, 34, 34)
    cv.fill("#FFD23F")
    cv.ellipse(640, 1490, 36, 26)
    cv.fill("#FF8A3D")
    cv.rrect(110, 1460, 250, 250, 24)
    cv.fill("#3A0F2C")
    if t > DROP + 0.5:                                       # out he comes
        u = back(span(t, DROP + 0.55, DROP + 0.8))
        f = dict(mouth="flat", wide=0.8, look=(1, -0.3)) if t < WIN + 0.3 else dict(mouth="sad", look=(1, -0.6), wide=0.5, brows=-0.7)
        up = 260 * ease(span(t, WIN + 0.3, WIN + 0.8))
        hx = lerp(235, 430, ease(span(t, WIN + 0.3, WIN + 0.8)))
        jelly2(cv, hx, 1700 - up, 92 * u + 1, GREEN, t, wob=0.5, face=f, rot=0.1 * math.sin(t * 6))
    if t > WIN - 0.25:                                       # the winner: a big pink one
        u = ease(span(t, WIN - 0.25, WIN + 0.15))
        gx = lerp(1700, 850, u)
        jelly2(cv, gx, 1830, 300, PINK, t, wob=0.35, face=dict(mouth="grin", look=(-1, -0.1), squint=0.0 if t < WIN + 0.9 else 1.0))
        if t > WIN + 0.8:
            hearts(cv, 640, 1330, WIN + 0.8, t, 5, 1.3)
    c.restore()
    vignette(cv, 0.3)
    headline(cv, t, [(0, "ONE TEDDY, PLEASE", "#FFFFFF"), (T1 + 1.05, "IT SLIPPED!", "#FF8A95"), (T2, "AGAIN", "#FFFFFF"), (T2 + 1.3, "RIGGED!!!", "#FF8A95"), (T3 + 0.5, "FINE. I'LL GO IN", "#FFD23F"),
                     (GRAB - 0.5, "UH OH", "#FFFFFF"), (GRAB, "NOT ME!", "#FF8A95"), (WIN - 0.2, "WINNER!", "#FFD23F"), (WIN + 1.0, "BYE, SAYS TEDDY", "#FFFFFF")], 84, 150)
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, GRAB - 0.5, [72, 76, 79, 84, 79, 76, 74, 77, 81, 86, 81, 77], 0.11, "square", 0.02, [48, 48, 50, 43])
    for q in (T1, T2 + 0.3, GRAB - 0.5):
        nn = int(0.5 * SR)
        place(b, np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(150, 110, nn)) / SR)) * np.hanning(nn) * 0.06, q)
        place(b, tick(0.8), q + 0.55)
    for q in (T1 + 1.05, T2 + 1.28):
        place(b, tone(700, 0.35, "sine", 0.2, 200), q)
        place(b, bonk(0.4), q + 0.27)
        for k, m in enumerate([58, 57, 56]):
            place(b, tone(note(m), 0.25, "pluck", 0.22), q + 0.4 + k * 0.14)
    place(b, tone(160, 0.3, "square", 0.07, 130), T3 + 0.1)
    place(b, whoosh(0.6, 0.5), IN)
    place(b, tone(300, 0.6, "sine", 0.18, 900), IN)
    place(b, boing(0.4), IN + 0.6)
    place(b, bonk(0.7), GRAB)
    place(b, tone(500, 0.3, "sine", 0.22, 950), GRAB + 0.05)
    bed(b, GRAB + 0.3, DROP, [60, 63, 66, 69], 0.1, "pluck", 0.14, [36])
    place(b, tone(900, 0.45, "sine", 0.2, 250), DROP + 0.05)
    place(b, bonk(0.8), DROP + 0.5)
    place(b, pop(0.6), DROP + 0.58)
    for k, m in enumerate([72, 72, 72, 76, 79, 84]):
        place(b, tone(note(m), 0.3, "bell", 0.16), WIN - 0.2 + k * 0.1)
    bed(b, WIN + 0.5, END, [72, 76, 79, 84, 79, 76], 0.13, "mallet", 0.1, [48, 53])
    place(b, tone(600, 0.2, "sine", 0.15, 900), WIN + 1.05)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
