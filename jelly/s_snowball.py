"""THE SNOWBALL: Mint makes one tiny snowball and lets it go. It rolls, it grows, it eats a sled, a tree, a cow, a house. He
runs in front of it all the way down... everything flies apart and lands as a perfect snowman with Mint as the nose... no: with
Mint as the head. Then he sneezes, and on the top another little ball starts to roll. Shape: a growing roll."""
from kit3 import *

END = 10.9
SL = 0.34                                               # slope, radians
GO, EAT, HIT, DONE, SNEEZE = 1.0, [2.3, 3.4, 4.5, 5.6], 7.1, 8.2, 9.5
META = dict(
    title="He made ONE tiny snowball ❄️ (watch it grow)",
    description="One very small snowball, one very big hill. It takes the sled. Then the tree. Then the cow. Then the house.",
    tags=["jelly", "snowball", "snow", "winter", "snowball effect", "avalanche", "chase", "satisfying", "funny animation", "shorts"])


def xs(t):
    """distance down the slope of the ball"""
    return key(t, [(0, 0), (GO, 0), (1.8, 420), (HIT, 9200)], lambda u: u if t > 1.8 else u * u)


def rb(t):
    return key(t, [(0, 34), (GO, 34), (2.2, 90), (EAT[0] + 0.3, 130), (EAT[1] + 0.3, 185), (EAT[2] + 0.3, 250), (EAT[3] + 0.3, 340), (HIT, 380)], lambda u: u)


def tree(cv, x, y, s, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.rectangle(-16, -50, 32, 54)
    cv.fill("#7A4A2A")
    for k in range(3):
        w, yy = 130 - 30 * k, -40 - 80 * k
        c.move_to(-w, yy)
        c.line_to(0, yy - 130)
        c.line_to(w, yy)
        c.close_path()
        cv.fill(["#2F8F5B", "#37A268", "#45B578"][k])
        c.move_to(-w * 0.45, yy - 72)
        c.line_to(0, yy - 130)
        c.line_to(w * 0.45, yy - 72)
        c.line_to(w * 0.15, yy - 56)
        c.line_to(-w * 0.12, yy - 74)
        c.close_path()
        cv.fill("#FFFFFF")
    c.restore()


def sled(cv, x, y, s, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.move_to(-110, -8)
    c.line_to(90, -8)
    c.curve_to(140, -8, 140, -70, 100, -70)
    cv.stroke("#C23B3B", 13)
    cv.rrect(-110, -62, 190, 22, 8)
    cv.fill("#E8A04F")
    for k in (-70, 30):
        c.move_to(k, -42)
        c.line_to(k, -10)
        cv.stroke("#C23B3B", 10)
    c.restore()


def cow(cv, x, y, s, t, rot=0.0, scared=False):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    for k in (-70, -36, 40, 74):
        cv.rrect(k - 12, -60, 24, 62, 8)
        cv.fill("#FFFFFF")
        c.rectangle(k - 12, -12, 24, 14)
        cv.fill("#3A3040")
    cv.rrect(-105, -160, 210, 116, 50)
    cv.fill("#FFFFFF")
    for q in ((-50, -120, 36, 28), (34, -92, 34, 24), (76, -134, 24, 18)):
        cv.ellipse(*q)
        cv.fill("#3A3040")
    cv.ellipse(-122, -170, 54, 50)
    cv.fill("#FFFFFF")
    cv.ellipse(-134, -150, 38, 26)
    cv.fill("#FFB3C7")
    for k in (-1, 1):
        cv.ellipse(-122 + k * 20, -186, 13 if scared else 9, 15 if scared else 10)
        cv.fill("#FFFFFF" if scared else "#1C1326", keep=True)
        cv.stroke("#1C1326", 4)
        cv.ellipse(-122 + k * 20, -186, 6, 7)
        cv.fill("#1C1326")
        cv.ellipse(-122 + k * 52, -206, 20, 11)
        cv.fill("#3A3040")
        cv.ellipse(-134 + k * 12, -150, 5, 6)
        cv.fill("#C7627F")
    c.restore()


def house(cv, x, y, s, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.rectangle(-150, -200, 300, 204)
    cv.fill("#E28A55")
    for k in range(5):
        c.rectangle(-150, -200 + k * 40, 300, 5)
        cv.fill("#B96A3B")
    cv.rrect(-32, -110, 64, 114, 8)
    cv.fill("#7A3F22")
    for k in (-96, 96):
        cv.rrect(k - 32, -150, 64, 60, 6)
        cv.fill("#FFE58A")
    c.move_to(-190, -190)
    c.line_to(0, -330)
    c.line_to(190, -190)
    c.close_path()
    cv.fill("#FFFFFF")
    c.rectangle(86, -330, 40, 80)
    cv.fill("#B5563B")
    c.restore()


DRAW = [lambda cv, x, y, s, t, r, sc: sled(cv, x, y, s, r), lambda cv, x, y, s, t, r, sc: tree(cv, x, y, s, r), lambda cv, x, y, s, t, r, sc: cow(cv, x, y, s, t, r, sc),
        lambda cv, x, y, s, t, r, sc: house(cv, x, y, s, r)]


def ball(cv, x, y, r, a, t, n):
    c = cv.c
    for k in range(n):                                       # what it has eaten sticks out
        b = a + k * 1.75
        q = max(0.0, r * 0.86)
        s = [0.8, 0.8, 0.85, 0.8][k]
        c.save()
        c.translate(x + math.sin(b) * q, y - math.cos(b) * q)
        DRAW[k](cv, 0, 0, s, t, 0, True) if False else None
        c.rotate(b)
        DRAW[k](cv, 0, 14, s, t, 0.0, True)
        c.restore()
    cv.ellipse(x, y, r, r)
    c.set_source(cv.rgrad(x - r * 0.35, y - r * 0.4, r * 1.6, "#FFFFFF", "#B9D6F2", 1, 1))
    c.fill()
    for k in range(6):
        b = a + k * 1.05
        q = r * (0.35 + 0.1 * (k % 4))
        cv.ellipse(x + math.sin(b) * q, y - math.cos(b) * q, r * 0.13, r * 0.09)
        cv.fill("#9CC2E6", 0.7)


def scene(t):
    cv = Canvas()
    c = cv.c
    cv.vgrad("#6DB9EE", "#EAF6FF")
    c.save()
    for k in range(5):                                       # mountains
        x = k * 330 - 140 - (xs(min(t, HIT)) * 0.03) % 330
        c.move_to(x - 260, 1250)
        c.line_to(x + 90, 560 + 90 * (k % 2))
        c.line_to(x + 430, 1250)
        c.close_path()
        cv.fill(["#9FBEDF", "#B3CDE8"][k % 2])
    c.restore()
    roll = t < HIT + 0.05
    if roll or t < HIT + 0.3:
        d, r = xs(min(t, HIT)), rb(min(t, HIT))
        z = key(t, [(0, 1.5), (GO, 1.5), (2.2, 1.15), (EAT[1], 0.95), (EAT[3], 0.78), (HIT, 0.72)])
        fd = d + key(t, [(0, 60), (GO, 60), (2.2, 190), (HIT, 250)])
        c.save()
        c.translate(W / 2, 1120)
        sh = shake_at(t, EAT, 18) + 5 * (t > 3)
        c.translate(sh * math.sin(t * 61), sh * math.cos(t * 53))
        c.scale(z, z)
        c.rotate(SL)
        c.translate(-fd, 120)
        for k in range(int(fd / 210) - 6, int(fd / 210) + 9):        # far trees
            tree(cv, k * 210 + 40 * (k % 3), 6, 0.62 + 0.12 * (k % 3), -SL)
        c.rectangle(fd - 2600, 0, 5200, 3200)
        cv.fill("#F4FAFF")
        c.rectangle(fd - 2600, 0, 5200, 26)
        cv.fill("#FFFFFF")
        for k in range(int(fd / 130) - 12, int(fd / 130) + 14):
            cv.ellipse(k * 130, 110 + 90 * (k % 7), 60, 12)
            cv.fill("#CFE3F5")
        for k, q in enumerate(EAT):                                  # things waiting on the way
            if t < q:
                xx = xs(q) + rb(q) * 0.8
                DRAW[k](cv, xx, 4, 1.0, t, 0.0, t > q - 0.5)
        if t > GO:
            c.rectangle(fd - 2600, 0, d - fd + 2600, 12 + r * 0.1)
            cv.fill("#BCD7EE")
        n = sum(1 for q in EAT if t >= q)
        ball(cv, d, -r * 0.96, r, d / max(60, r) * 0.9, t, n)
        for k, q in enumerate(EAT):
            if q <= t < q + 0.3:
                v = (t - q) / 0.3
                for j in range(9):
                    b = j * 0.7
                    cv.ellipse(d + math.cos(b) * r * (1 + v), -r - math.sin(b) * r * (1 + v), 26 * (1 - v) + 1, 26 * (1 - v) + 1)
                    cv.fill("#FFFFFF")
        if t > 1.8:
            for j in range(8):
                v = (t * 3 + j / 8) % 1
                cv.ellipse(d - r * 0.5 - v * 260, -v * 120 * (j % 3), 30 * (1 - v) + 2, 24 * (1 - v) + 2)
                cv.fill("#FFFFFF", 1 - v)
        # Mint runs in front
        if t < GO + 0.35:
            mx = -70
            f = dict(mouth="grin", look=(1, 0.5)) if t < GO + 0.15 else dict(mouth="smile", look=(1, 0.2))
            hop = 0
            rr = 84
        else:
            v = span(t, GO + 0.35, 1.9)
            mx = lerp(-70, d + r + 210, ease(v)) if v < 1 else d + r + 200 + 50 * math.sin(t * 2)
            hop = 46 * abs(math.sin(t * 13)) + 240 * math.sin(v * math.pi)
            f = dict(mouth="o", wide=1.0, open_=0.9, look=(-1, -0.3), brows=-0.8, sweat=1.0) if t > 2.5 else dict(mouth="grin", look=(-0.6, 0))
            if 3.0 < t and int(t * 1.5) % 2:
                f = dict(mouth="sour", look=(1, 0), brows=-0.9, sweat=1.0, wide=0.6)
            rr = lerp(92, 128, span(t, 2.2, EAT[3]))
        jelly2(cv, mx, 2 - hop, rr, GREEN, t, rot=-SL * 0.5 + (0.15 if t > 2 else 0), wob=0.35, face=f)
        c.restore()
    if t >= HIT:                                             # flat valley: pieces land as a snowman
        c.save()
        cam = key(t, [(HIT, (540, 1000, 1.0)), (DONE, (540, 1000, 1.0)), (END, (540, 930, 1.12))])
        Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [HIT, HIT + 0.65, DONE - 0.15], 16) + shake_at(t, [SNEEZE], 20), t).apply(c)
        c.rectangle(-900, 1500, 2900, 1500)
        cv.fill("#F4FAFF")
        for k in range(20):
            cv.ellipse((k * 211) % 1500 - 200, 1560 + (k * 67) % 420, 70, 12)
            cv.fill("#CFE3F5")
        hx, hy, ha = key(t, [(HIT, (400, 300, 2.5)), (HIT + 0.8, (890, 1520, 0.0))])
        house(cv, hx, hy, 0.9, ha)
        tx, tyy, ta = key(t, [(HIT, (600, 200, -4)), (HIT + 0.9, (120, 1520, 0))])
        tree(cv, tx, tyy, 1.1, ta)
        fall = lambda q: (1 - span(t, HIT, q) ** 2) * 1500
        for (yy, rad), q in zip(((1390, 215), (1085, 155)), (HIT + 0.45, HIT + 0.7)):
            sq = 1 - 0.12 * math.sin(span(t, q, q + 0.2) * math.pi)
            y0 = yy - fall(q)
            c.save()
            c.translate(540, y0 + rad)
            c.scale(2 - sq, sq)
            cv.ellipse(0, -rad, rad, rad)
            c.set_source(cv.rgrad(-rad * 0.35, -rad * 1.4, rad * 1.6, "#FFFFFF", "#B9D6F2", 1, 1))
            c.fill()
            c.restore()
        if t > HIT + 0.7:
            for k in range(3):
                cv.ellipse(540, 1020 + k * 62, 15, 15)
                cv.fill("#2A2D3E")
            for s in (-1, 1):
                c.move_to(540 + s * 140, 1070)
                c.line_to(540 + s * 270, 960 + 20 * math.sin(t * 6) * (t > DONE))
                c.move_to(540 + s * 225, 998)
                c.line_to(540 + s * 285, 1010)
                cv.stroke("#7A4A2A", 15)
        v = span(t, HIT, DONE - 0.15)
        my = lerp(-300, 966, v * v)
        sq = 1 - 0.3 * math.sin(span(t, DONE - 0.15, DONE + 0.1) * math.pi)
        f = dict(mouth="o", wide=1.0, open_=1.2, brows=-0.9) if t < DONE - 0.1 else dict(mouth="flat", wide=0.7, look=(math.sin(t * 7), 0)) if t < DONE + 0.5 else dict(mouth="grin", look=(0, 0))
        if SNEEZE - 0.45 < t < SNEEZE:
            f = dict(mouth="o", open_=0.9, squint=1.0, brows=-0.7)
            sq = 1 + 0.15 * span(t, SNEEZE - 0.45, SNEEZE)
        elif SNEEZE <= t < SNEEZE + 0.2:
            sq = 0.7
            f = dict(mouth="o", open_=1.4, squint=1.0)
        elif t >= SNEEZE + 0.2:
            f = dict(mouth="o", wide=1.0, open_=0.5, look=(0.9, 0.3 + 0.5 * span(t, SNEEZE + 0.2, END)), brows=-0.8)
        jelly2(cv, 540, my, 128, GREEN, t, squash=sq, rot=(1 - v) * 9, wob=0.3, face=f)
        if t > DONE - 0.1:
            yk = 958
            cv.rrect(540 - 118, yk - 14, 236, 42, 20)
            cv.fill("#FF5F6D")
            cv.rrect(580, yk + 8, 46, 120, 14)
            cv.fill("#E04455")
            q = ease(span(t, DONE, DONE + 0.25))
            hy2 = lerp(-200, my - 128 * 1.82 * sq, q)
            cv.rrect(540 - 62, hy2 - 104, 124, 112, 10)
            cv.fill("#2A2D3E")
            cv.rrect(540 - 100, hy2 - 6, 200, 20, 10)
            cv.fill("#2A2D3E")
            c.rectangle(540 - 62, hy2 - 36, 124, 20)
            cv.fill("#FF5F6D")
        cow(cv, *key(t, [(HIT, (900, -300)), (HIT + 1.1, (250, 1640))]), 1.0, t, 0, t < DONE)
        if t >= SNEEZE:                                      # one tiny new snowball leaves
            v = t - SNEEZE
            for j in range(12):
                b = -0.5 + j * 0.09
                if v < 0.4:
                    cv.ellipse(600 + math.cos(b) * v * 900, 920 + math.sin(b) * v * 900, 14 * (1 - v * 2.4) + 1, 14 * (1 - v * 2.4) + 1)
                    cv.fill("#FFFFFF")
            bx = 640 + v * 330
            rr = 26 + 50 * v
            by = min(1500 + 130 - rr, 960 + 1900 * v * v)
            ball(cv, bx, by, rr, v * 9, t, 0)
        c.restore()
    for k in range(40):
        y = (k * 173 + t * (260 + 40 * (k % 5))) % H
        cv.ellipse((k * 263 - t * 120 * (1 + k % 3)) % W, y, 5 + k % 5, 5 + k % 5)
        cv.fill("#FFFFFF", 0.8)
    if HIT - 0.06 < t < HIT + 0.35:
        c.rectangle(0, 0, W, H)
        cv.fill("#FFFFFF", 1 - abs(t - HIT - 0.05) / 0.32 if abs(t - HIT - 0.05) < 0.32 else 0)
    vignette(cv, 0.15)
    headline(cv, t, [(0, "ONE TINY SNOWBALL", "#FFFFFF"), (EAT[0], "+ SLED", "#FF8A95"), (EAT[1], "+ TREE", "#8CF0A8"), (EAT[2], "+ COW?!", "#FFD23F"), (EAT[3], "+ A HOUSE!!", "#FF8A95"),
                     (HIT + 0.1, "...", "#FFFFFF"), (DONE, "PERFECT", "#FFD23F"), (SNEEZE, "ACHOO", "#FFFFFF"), (SNEEZE + 0.6, "OH NO. AGAIN.", "#FF8A95")])
    return cv


def sound(path):
    b = new_buf(END)
    place(b, tone(note(79), 0.4, "bell", 0.16), 0.05)
    place(b, tone(note(84), 0.5, "bell", 0.16), 0.25)
    place(b, pop(0.3), GO)
    bed(b, 1.2, EAT[1], [60, 64, 67, 72, 71, 67, 64, 62], 0.14, "pluck", 0.12, [36, 43])
    bed(b, EAT[1], HIT - 0.1, [60, 64, 67, 72, 73, 70, 67, 64], 0.1, "pluck", 0.15, [36, 37, 38, 39])
    nn = int((HIT - 1.5) * SR)
    w = np.linspace(0, 1, nn)
    place(b, noise(nn, 60, 3) * w ** 1.3 * 0.75, 1.5)
    for k, q in enumerate(EAT):
        place(b, bonk(0.5 + 0.12 * k), q)
        place(b, noise(int(0.25 * SR), 5, k) * env(int(0.25 * SR), 0.003, 0.08) * 0.4, q)
    nn = int(0.7 * SR)
    place(b, np.sign(np.sin(2 * np.pi * np.cumsum(170 - 40 * np.linspace(0, 1, nn) + 6 * np.sin(np.linspace(0, 40, nn))) / SR)) * np.hanning(nn) * 0.1, EAT[2] + 0.05)     # moo
    for k in range(3):
        place(b, tone(440, 0.1, "bell", 0.14), EAT[3] + 0.15 + k * 0.12)
    place(b, tone(60, 0.6, "sine", 0.6, 35), HIT)
    place(b, noise(int(0.6 * SR), 8, 9) * env(int(0.6 * SR), 0.003, 0.2) * 0.5, HIT)
    place(b, tone(1400, 0.8, "sine", 0.12, 400), HIT + 0.15)
    for q, f0 in ((HIT + 0.45, 110), (HIT + 0.7, 150)):
        place(b, tone(f0, 0.25, "sine", 0.45, 60), q)
    place(b, boing(0.4), DONE - 0.15)
    place(b, pop(0.5), DONE + 0.24)
    place(b, chord([note(72), note(76), note(79), note(84)], 1.0, "bell", 0.12), DONE + 0.3)
    bed(b, DONE + 0.5, SNEEZE - 0.5, [79, 84, 83, 79], 0.15, "bell", 0.08, [48])
    place(b, tone(300, 0.42, "sine", 0.16, 620), SNEEZE - 0.45)
    place(b, noise(int(0.25 * SR), 3, 4) * env(int(0.25 * SR), 0.002, 0.07) * 0.6, SNEEZE)
    place(b, tone(700, 0.15, "sine", 0.25, 300), SNEEZE)
    for k, m in enumerate([60, 61, 62, 63, 64]):
        place(b, tone(note(m), 0.16, "pluck", 0.2), SNEEZE + 0.5 + k * 0.14)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
