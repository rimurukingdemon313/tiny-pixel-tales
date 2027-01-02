"""STUCK: night, an empty station, one vending machine. He pays, the chocolate bar turns, and hangs. He knocks. Bumps. Pays again.
A train thunders past: everything falls out, a mountain of snacks. Everything except his bar. He sits on the mountain and stares at it.
Shape: one tiny thing that will not fall."""
from kit3 import *

END = 11.4
GY = 1560
BUY, STUCK, K1, K2, K3, TRAIN, FALL, SIT, LAST = 0.5, 1.5, 2.4, 3.5, 4.6, 6.1, 6.6, 8.4, 10.0
MX, MY, MW, MH = 330, 560, 560, 980
META = dict(
    title="His snack is STUCK 🍫 (and then the train came)",
    description="He paid. It turned. It stopped. We have all been there. Watch the third row, second from the right.",
    tags=["jelly", "vending machine", "stuck", "relatable", "snack", "train station", "so close", "funny animation", "satisfying", "shorts"])
COLS = ["#FFD23F", "#5FD3E8", "#FF86B8", "#7BE08F", "#B98CFF", "#FF9A3C"]
HX, HY = 2, 2                                                # his bar: column, row


def snack(cv, x, y, k, rot=0.0, s=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    kind = k % 3
    col = COLS[k % 6]
    if kind == 0:                                            # bag
        cv.rrect(-36, -50, 72, 100, 10)
        cv.fill(col, keep=True)
        cv.stroke(mix(col, "#1C1326", 0.4), 4)
        cv.ellipse(0, 2, 23, 23)
        cv.fill("#FFFFFF", 0.9)
        cv.ellipse(0, 2, 12, 12)
        cv.fill(mix(col, "#1C1326", 0.2))
    elif kind == 1:                                          # can
        cv.rrect(-27, -46, 54, 92, 14)
        cv.fill(col, keep=True)
        cv.stroke(mix(col, "#1C1326", 0.4), 4)
        c.rectangle(-27, -10, 54, 24)
        cv.fill("#FFFFFF", 0.85)
        cv.ellipse(0, -44, 23, 7)
        cv.fill("#DDE4F2")
    else:                                                    # candy
        for q in (-1, 1):
            c.move_to(q * 24, 0)
            c.line_to(q * 52, -20)
            c.line_to(q * 52, 20)
            c.close_path()
            cv.fill(mix(col, "#FFFFFF", 0.35))
        cv.ellipse(0, 0, 32, 28)
        cv.fill(col, keep=True)
        cv.stroke(mix(col, "#1C1326", 0.4), 4)
    c.restore()


def bar(cv, x, y, rot, s=1.0, glow=0.0, t=0):
    c = cv.c
    c.save()
    c.translate(x, y)
    if glow:
        c.set_source(cv.rgrad(0, 0, 130, "#FFF3A8", "#FFF3A8", 0.8 * glow, 0))
        c.arc(0, 0, 130, 0, TAU)
        c.fill()
    c.rotate(rot)
    c.scale(s, s)
    cv.rrect(-30, -56, 60, 112, 8)
    cv.fill("#C2283F", keep=True)
    cv.stroke("#6A1024", 5)
    c.rectangle(-30, -56, 60, 32)
    cv.fill("#6B3A22")
    for k in (-1, 1):
        cv.rrect(k * 14 - 11, -52, 22, 22, 4)
        cv.fill("#8A4F30")
    heart(cv, 0, 20, 0.42, 1, "#FFFFFF")
    c.restore()


def spot(c_, r_):
    return MX + 72 + c_ * 100, MY + 130 + r_ * 150


def scene(t):
    cv = Canvas()
    c = cv.c
    sx, sy = spot(HX, HY)
    train = TRAIN <= t < FALL + 1.1
    cam = key(t, [(0, (540, 1110, 1.04)), (BUY + 0.3, (560, 1060, 1.15)), (STUCK - 0.1, (sx, sy + 30, 2.6)), (STUCK + 0.6, (sx, sy + 30, 2.75)), (K1 - 0.1, (540, 1110, 1.08)), (K3 + 0.7, (540, 1110, 1.08)), (K3 + 0.95, (540, 1080, 1.15)),
                  (TRAIN, (540, 1110, 1.05)), (SIT, (540, 1120, 1.08)), (LAST - 0.1, (540, 1100, 1.1)), (LAST + 0.25, (sx, sy + 40, 2.6)), (END, (sx, sy + 40, 2.75))])
    hits = [K1, K1 + 0.3, K2, K3 + 0.5]
    c.save()
    Cam(cam[0], cam[1], cam[2], 0, shake_at(t, hits, 14, 0.22) + (22 if train else 0), t).apply(c)
    c.rectangle(-700, -500, 2600, 2200)
    cv.fill("#2A3566")
    for k in range(-5, 15):
        for j in range(12):
            cv.rrect(k * 130 + 65 * (j % 2), 60 + j * 124, 122, 116, 8)
            cv.fill("#33407A")
    c.rectangle(-700, 420, 2600, 70)
    cv.fill("#FFB347")
    words(cv, "PLATFORM 3", 540, 455, 48, "#2A1A3A")
    c.rectangle(-700, GY - 30, 2600, 900)
    cv.fill("#6A6F98")
    c.rectangle(-700, GY + 190, 2600, 26)
    cv.fill("#FFD23F")
    c.rectangle(-700, GY + 216, 2600, 700)
    cv.fill("#1B1F40")
    # machine
    j = 0
    for h in hits:
        if h <= t < h + 0.25:
            j = 10 * math.sin((t - h) * 70) * (1 - (t - h) / 0.25)
    if train:
        j = 9 * math.sin(t * 70)
    c.save()
    c.translate(j, 0)
    cv.rrect(MX - 30, MY - 40, MW + 60, MH, 40)
    cv.fill("#7A1C38")
    cv.rrect(MX - 18, MY - 30, MW + 36, MH - 20, 32)
    cv.fill("#E2374A")
    words(cv, "SNACKS", MX + 210, MY + 16, 56, "#FFFFFF")
    c.set_source(cv.rgrad(MX + 200, MY + 400, 560, "#F4FBFF", "#9CC4E8", 1, 1))
    cv.rrect(MX + 12, MY + 54, 410, 690, 18)
    c.fill()
    for r_ in range(4):                                      # shelves with springs
        c.rectangle(MX + 12, MY + 184 + r_ * 150, 410, 13)
        cv.fill("#7F8FB4")
        for q in range(4):
            x, y = spot(q, r_)
            his = (q, r_) == (HX, HY)
            dl = ((q * 3 + r_ * 5) % 7) * 0.07
            if not his:
                v = t - FALL - dl
                if v < 0:
                    wb = 0.1 * math.sin(t * 50 + q) if train else 0
                    snack(cv, x, y + 2, q + r_ * 4, wb)
                elif v < 0.45:
                    snack(cv, x, y + 2 + 1900 * v * v, q + r_ * 4, v * 5) if y + 1900 * v * v < MY + 720 else None
            for z in range(3):
                cv.ellipse(x - 24 + z * 24, y + 42, 15, 15)
                cv.stroke("#5A6A94", 5)
    tilt = key(t, [(STUCK - 0.55, 0.0), (STUCK, 0.62)])
    for h, a in ((K1, 0.1), (K1 + 0.3, 0.1), (K2, 0.25), (K3 + 0.5, 0.3)):
        if h <= t < h + 0.6:
            tilt += a * math.sin((t - h) * 24) * (1 - (t - h) / 0.6)
    if train:
        tilt += 0.16 * math.sin(t * 37)
    if t > LAST:
        tilt += 0.07 * math.sin(t * 5)
    by = sy + 2 + 32 * span(t, STUCK - 0.55, STUCK)
    bar(cv, sx, by, tilt, 0.96, 0.9 * (abs(math.sin(t * 5)) if t < BUY + 0.5 or t > LAST else 0), t)
    c.new_path()
    c.arc(sx + 12, sy + 44, 16, -1.2, 3.6)
    cv.stroke("#5A6A94", 6)
    c.move_to(MX + 40, MY + 330)                             # glass shine
    c.line_to(MX + 210, MY + 70)
    c.move_to(MX + 40, MY + 430)
    c.line_to(MX + 270, MY + 70)
    cv.stroke("#FFFFFF", 20, 0.22)
    # keypad, slot, flap
    cv.rrect(MX + 444, MY + 190, 104, 150, 14)
    cv.fill("#3A1020")
    for q in range(6):
        cv.ellipse(MX + 472 + (q % 2) * 48, MY + 222 + (q // 2) * 44, 15, 15)
        cv.fill("#FFFFFF" if not (BUY + 0.1 < t < BUY + 0.5 and q == int(t * 12) % 6) else "#7BE08F")
    cv.rrect(MX + 462, MY + 380, 70, 16, 8)
    cv.fill("#1C1326")
    flap = span(t, FALL + 0.1, FALL + 0.3) * (1 - span(t, SIT - 0.5, SIT - 0.2))
    cv.rrect(MX + 60, MY + 770, 320, 124, 18)
    cv.fill("#1C1326")
    cv.rrect(MX + 70, MY + 780 - 40 * flap, 300, 104 * (1 - 0.65 * flap), 14)
    cv.fill("#8A1C30")
    words(cv, "PUSH", MX + 220, MY + 832 - 62 * flap, 36, "#FFB3BD")
    c.restore()
    # the mountain of snacks
    if t > FALL + 0.15:
        n = int(64 * span(t, FALL + 0.15, SIT - 0.35))
        for k in range(64):
            row = 0
            i = k
            w = 15
            while i >= w:
                i -= w
                row += 1
                w -= 2
            tx = 540 + (i - (w - 1) / 2) * 66 + 12 * math.sin(k * 5)
            ty = GY + 130 - row * 56 + 8 * math.sin(k * 3)
            if k < n:
                v = clamp((span(t, FALL + 0.15, SIT - 0.35) * 64 - k) / 7)
                px, py = lerp(MX + 220, tx, v), lerp(MY + 840, ty, v) - 170 * math.sin(v * math.pi)
                snack(cv, px, py, k * 5 + k // 3, k * 1.7 + 6 * (1 - v), 0.95)
    # Mint
    f = dict(mouth="grin", look=(0.6, -1), wide=0.4)
    x, y, sq, rot, hop = 170, GY + 90, 1.0, 0.0, 0
    if BUY - 0.1 < t < BUY + 0.35:
        hop = 300 * math.sin(span(t, BUY - 0.1, BUY + 0.35) * math.pi)
        x = 170 + 90 * math.sin(span(t, BUY - 0.1, BUY + 0.35) * math.pi)
    elif STUCK - 0.6 < t < K1 - 0.2:
        f = dict(mouth="o", wide=1.0, open_=0.5, look=(0.8, -1))
    for h in (K1, K1 + 0.3):
        if h - 0.15 <= t < h + 0.15:
            u = 1 - abs(t - h) / 0.15
            x += 60 * u
            f = dict(mouth="flat", look=(1, -0.3), brows=0.6)
    if K1 + 0.45 < t < K2 - 0.35:
        f = dict(mouth="flat", look=(0.8, -1), brows=0.7)
    if K2 - 0.35 <= t < K2 + 0.35:
        x = key(t, [(K2 - 0.35, 60), (K2, 230), (K2 + 0.3, 150)])
        rot = 0.3 * (1 - abs(span(t, K2 - 0.35, K2 + 0.35) * 2 - 1))
        sq = 1 - 0.25 * (abs(t - K2) < 0.08)
        f = dict(mouth="o", open_=0.8, brows=1.0, look=(1, 0))
    elif K2 + 0.35 <= t < K3:
        f = dict(mouth="sour", look=(0.8, -1), brows=1.0)
    if K3 <= t < K3 + 0.9:                                   # pays again: kisses the glass
        hop = 300 * math.sin(span(t, K3, K3 + 0.45) * math.pi)
        f = dict(mouth="smile", look=(1, -1), brows=-0.7, sweat=0.8)
    if K3 + 0.9 <= t < TRAIN:
        f = dict(mouth="sad", look=(0, 0.8), brows=-0.7)
        sq = 0.86
    if TRAIN <= t < SIT:
        f = dict(mouth="o", wide=1.0, open_=0.7, look=(0.5, -0.6))
        sq = 1 + 0.05 * math.sin(t * 60)
        if t > FALL + 0.5:
            f = dict(mouth="grin", wide=1.0, look=(0.6, 0.6))
            hop = 60 * abs(math.sin(t * 11))
        u = ease(span(t, SIT - 0.55, SIT))
        x = lerp(170, 540, u)
        y = lerp(GY + 90, GY - 130, u)
        hop = max(hop * (1 - u), 190 * math.sin(u * math.pi))
    if t >= SIT:
        x, y = 540, GY - 130
        f = dict(mouth="grin", squint=0.8) if t < SIT + 0.45 else dict(mouth="flat", look=(0.1, -1), squint=0.15) if t < LAST else dict(mouth="sad", look=(0, -1))
    if t < TRAIN and STUCK < t:
        pass
    jelly2(cv, x, y - hop, 110, GREEN, t, squash=sq, rot=rot, wob=0.3, face=f, ground=None if t > SIT - 0.5 else y)
    if (BUY - 0.1 < t < BUY + 0.15) or (K3 < t < K3 + 0.22):
        v = span(t, BUY - 0.1, BUY + 0.15) if t < 2 else span(t, K3, K3 + 0.22)
        cv.ellipse(lerp(x + 60, MX + 497, v), lerp(y - hop - 120, MY + 388, v), 20, 20)
        cv.fill("#FFD23F", keep=True)
        cv.stroke("#C98A1E", 5)
    for h, s in ((K1, "KNOCK KNOCK"), (K2, "BAM!")):
        if h <= t < h + 0.75:
            p = back(span(t, h, h + 0.12))
            words(cv, s, 540, 1400, 62 * p + 1, "#FFFFFF")
    if train:                                                # the train, in front, very fast
        v = span(t, TRAIN, FALL + 1.1)
        off = -1500 + v * 7200
        for k in range(8):
            wx = off - k * 640
            if -700 < wx < 1300:
                cv.rrect(wx, GY + 250, 620, 380, 40)
                cv.fill("#3FB3A8")
                c.rectangle(wx, GY + 470, 620, 30)
                cv.fill("#FFFFFF")
                for q in range(4):
                    cv.rrect(wx + 40 + q * 145, GY + 300, 110, 120, 18)
                    cv.fill("#FFF3B0")
        for k in range(12):
            xx = (k * 331 + t * 5200) % 2400 - 600
            c.move_to(xx, 640 + (k * 173) % 900)
            c.rel_line_to(220, 0)
        cv.stroke("#FFFFFF", 7, 0.35)
    c.restore()
    vignette(cv, 0.35)
    headline(cv, t, [(0, "ONE SNACK, PLEASE", "#FFFFFF"), (STUCK - 0.15, "OH NO.", "#FF9CA6"), (K1, "TRY 1: KNOCK", "#FFFFFF"), (K2 - 0.3, "TRY 2: RUN", "#FFD8A8"), (K3, "TRY 3: PAY AGAIN", "#FFE27A"), (K3 + 1.0, "HE GIVES UP", "#C9C3FF"), (TRAIN, "WAIT...", "#FFFFFF"),
                     (FALL + 0.1, "YES! YES! YES!", "#8CF0A8"), (SIT + 0.45, "EXCEPT...", "#FFD23F"), (LAST + 0.1, "HIS ONE.", "#FF9CA6")], 86)
    return cv


def sound(path):
    b = new_buf(END)
    b[:] += noise(len(b), 90, 2) * 0.05
    bed(b, 0, STUCK - 0.6, [60, 64, 67, 64], 0.13, "mallet", 0.15, [48])
    for h in (BUY, K3):
        place(b, tone(2100, 0.25, "bell", 0.18), h + 0.14)
        place(b, tone(1700, 0.2, "bell", 0.14), h + 0.22)
    for k in range(3):
        place(b, tone(880 + 110 * k, 0.08, "square", 0.06), BUY + 0.25 + k * 0.09)
    place(b, tone(90, 0.6, "square", 0.08, 110), STUCK - 0.6)
    place(b, tone(700, 0.25, "sine", 0.24, 350), STUCK)
    for k, m in enumerate([63, 62, 61, 60]):
        place(b, tone(note(m), 0.22 if k < 3 else 0.6, "square", 0.06), STUCK + 0.1 + k * 0.16)
    for h in (K1, K1 + 0.3):
        place(b, bonk(0.6), h)
        place(b, tone(1900, 0.2, "bell", 0.05), h)
    place(b, whoosh(0.3, 0.4), K2 - 0.3)
    place(b, bonk(1.0), K2)
    place(b, noise(int(0.3 * SR), 8, 1) * env(int(0.3 * SR), 0.002, 0.1) * 0.6, K2)
    bed(b, K1 + 0.5, K2 - 0.3, [57, None, 58, None], 0.12, "pluck", 0.14)
    bed(b, K2 + 0.3, K3, [57, None, 58, None, 59], 0.12, "pluck", 0.14)
    place(b, tone(600, 0.3, "sine", 0.16, 480), K3 + 0.5)
    for k, m in enumerate([60, 57, 53]):
        place(b, tone(note(m), 0.6, "pluck", 0.18), K3 + 0.95 + k * 0.17)
    n = int((FALL + 1.1 - TRAIN + 0.3) * SR)
    place(b, noise(n, 22, 8) * np.sin(np.linspace(0, math.pi, n)) ** 0.6 * 1.3, TRAIN - 0.1)
    for k in range(12):
        place(b, tone(70, 0.07, "sine", 0.5, 50), TRAIN + 0.05 + k * 0.13)
    place(b, chord([440, 554, 659], 0.5, "square", 0.05), TRAIN)
    for k in range(20):
        place(b, pop(0.35), FALL + 0.2 + k * 0.075)
        place(b, tone(note([60, 64, 67, 72, 76, 79][k % 6]), 0.15, "mallet", 0.15), FALL + 0.2 + k * 0.075)
    place(b, chord([note(60), note(64), note(67), note(72)], 0.8, "bell", 0.14), SIT)
    place(b, tone(note(72), 0.5, "sine", 0.18, note(66)), SIT + 0.5)
    for k in range(5):
        place(b, tone(1100, 0.05, "sine", 0.1, 900), SIT + 0.9 + k * 0.14)
    for k, m in enumerate([63, 62, 61, 60]):
        place(b, tone(note(m), 0.22 if k < 3 else 0.7, "square", 0.07), LAST + 0.1 + k * 0.17)
    place(b, tone(500, 0.35, "sine", 0.1, 440), LAST + 0.9)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
