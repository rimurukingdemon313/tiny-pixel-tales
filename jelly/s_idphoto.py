"""THE ID PHOTO: one good photo, please. 1: eyes shut. 2: a sneeze. 3: a fly on the nose... 4: he is perfect, the flash goes, the
strip comes out: on the last one the whole family of a pigeon is in front of him. The card arrives anyway: with the worst one.
Shape: tries, shown as real pictures."""
from kit3 import *

END = 11.1
SH = [1.35, 3.0, 4.75, 6.6]                            # flashes
STRIP, CARD = 7.5, 9.5
SKIN = "#8FD0FF"
META = dict(
    title="One normal ID photo. That's all he wants 📸",
    description="Four tries, one photo booth, zero normal pictures. Guess which one ends up on his ID card.",
    tags=["jelly", "id photo", "passport photo", "photo booth", "relatable", "fail", "funny animation", "don't blink", "shorts"])


def bow(cv, x, y, r, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    for s in (-1, 1):
        c.move_to(0, 0)
        c.line_to(s * r * 0.34, -r * 0.18)
        c.line_to(s * r * 0.34, r * 0.18)
        c.close_path()
        cv.fill("#FF5F6D")
    cv.ellipse(0, 0, r * 0.09, r * 0.1)
    cv.fill("#C93A4B")
    c.restore()


def pigeon(cv, x, y, s, t, look=1):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in (-14, 14):
        c.move_to(k, 0)
        c.line_to(k, 34)
        cv.stroke("#FF8A3D", 9)
    cv.ellipse(0, -46, 84, 62)
    cv.fill("#8E97B5")
    cv.ellipse(-34, -42, 52, 36)
    cv.fill("#727B9C")
    cv.ellipse(56, -112, 44, 46)
    cv.fill("#7C86A8")
    cv.ellipse(44, -78, 40, 20)
    cv.fill("#63B79B")
    cv.ellipse(70, -120, 16, 17)
    cv.fill("#FFB43C")
    cv.ellipse(73, -120, 8, 9)
    cv.fill("#1C1326")
    c.move_to(94, -116)
    c.line_to(132, -102)
    c.line_to(92, -94)
    c.close_path()
    cv.fill("#FFE0A0")
    c.restore()


def pose(cv, k, x, y, r, t):
    """What the camera saw at flash k."""
    if k == 0:
        jelly2(cv, x, y, r, SKIN, 0.2, wob=0.0, squash=0.97, face=dict(mouth="sour", blink=True))
        bow(cv, x, y - r * 0.28, r)
    elif k == 1:
        jelly2(cv, x, y, r, SKIN, 0.4, wob=0.5, squash=0.72, rot=0.18, face=dict(mouth="o", open_=2.6, squint=1.0))
        bow(cv, x - r * 0.1, y - r * 0.16, r, 0.5)
        for q in range(9):
            cv.ellipse(x + r * (0.3 + 0.1 * q), y - r * (0.2 + 0.13 * ((q * 5) % 7)), r * 0.05, r * 0.05)
            cv.fill("#FFFFFF")
    elif k == 2:
        jelly2(cv, x, y, r, SKIN, 0.9, wob=0.2, face=dict(mouth="flat", wide=0.9, look=(0.0, 0.9), brows=0.8))
        bow(cv, x, y - r * 0.28, r)
        fly(cv, x, y - r * 0.80, r / 120, 0)
    else:
        jelly2(cv, x, y, r, SKIN, 0.5, wob=0.0, face=dict(mouth="smile", look=(0, 0)))
        bow(cv, x, y - r * 0.28, r)
        pigeon(cv, x - r * 0.1, y - r * 0.1, r / 78, 0)


def fly(cv, x, y, s, t):
    c = cv.c
    for k in (-1, 1):
        c.save()
        c.translate(x, y)
        c.rotate(k * (0.9 + 0.4 * math.sin(t * 90)))
        cv.ellipse(0, -20 * s, 9 * s, 20 * s)
        cv.fill("#FFFFFF", 0.85)
        c.restore()
    cv.ellipse(x, y, 15 * s, 12 * s)
    cv.fill("#1C1326")
    for k in (-1, 1):
        cv.ellipse(x + k * 7 * s, y - 7 * s, 5 * s, 5 * s)
        cv.fill("#FF5F6D")


def scene(t):
    cv = Canvas()
    c = cv.c
    cv.vgrad("#FFC46B", "#FF8F6B")
    cam = key(t, [(0, (540, 1000, 1.12)), (SH[0], (540, 1000, 1.18)), (SH[1], (540, 1000, 1.18)), (SH[2] - 0.5, (540, 960, 1.3)), (SH[2], (540, 960, 1.34)), (SH[3] - 0.8, (540, 1000, 1.15)), (STRIP - 0.2, (540, 1000, 1.15)),
                  (STRIP, (540, 1000, 1.0)), (END, (540, 1000, 1.0))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, SH, 9, 0.2), t)
    c.save()
    cm.apply(c)
    # inside of the booth: curtain, stool, light panels
    cv.rrect(70, 330, 940, 1400, 50)
    cv.fill("#F4F0FF")
    for k in range(13):
        cv.rrect(96 + k * 69, 360, 60, 1340, 22)
        cv.fill(["#7C6BE8", "#8D7DF2"][k % 2])
    for k in (-1, 1):
        cv.rrect(540 + k * 410 - 50, 560, 100, 560, 40)
        cv.fill("#FFFFFF", 0.9)
        c.set_source(cv.rgrad(540 + k * 410, 840, 420, "#FFFFFF", "#FFFFFF", 0.35, 0))
        c.rectangle(540 + k * 410 - 420, 420, 840, 840)
        c.fill()
    cv.rrect(390, 1390, 300, 50, 22)
    cv.fill("#FF5F6D")
    c.rectangle(520, 1430, 40, 300)
    cv.fill("#8892AA")
    x, y, r, sq, rot = 540, 1396, 185, 1.0, 0.0
    f = dict(mouth="smile", look=(0, 0))
    n = sum(1 for q in SH if t >= q)
    if t < SH[0]:
        f = dict(mouth="smile", look=(0, 0)) if t < SH[0] - 0.14 else dict(mouth="sour", blink=True)
        if t < 0.5:
            f = dict(mouth="grin", look=(0, 0))
    elif t < SH[1]:
        u = t - SH[0]
        f = dict(mouth="o", wide=0.8, open_=0.3, look=(0, 0), brows=-0.5) if u < 0.6 else dict(mouth="flat", wide=0.7, look=(0, 0))
        if t > SH[1] - 0.6:
            f = dict(mouth="o", open_=0.9 * span(t, SH[1] - 0.6, SH[1]), squint=0.9, brows=-0.7)
            sq = 1 + 0.16 * span(t, SH[1] - 0.6, SH[1] - 0.05)
    elif t < SH[2]:
        u = t - SH[1]
        if u < 0.2:
            sq, rot = 0.72, 0.18
            f = dict(mouth="o", open_=2.4, squint=1.0)
        else:
            f = dict(mouth="sour", look=(0, 0), brows=0.6) if u < 0.6 else dict(mouth="flat", look=(0.9 * math.sin(t * 5), 0.7 * math.sin(t * 7)), wide=0.5)
        if t > SH[2] - 0.5:
            f = dict(mouth="flat", wide=0.9, look=(0, 0.9), brows=0.8)
    elif t < SH[3]:
        u = t - SH[2]
        f = dict(mouth="sour", brows=1.0, look=(0, 0)) if u < 0.6 else dict(mouth="flat", look=(0, 0), squint=0.2) if u < 1.2 else dict(mouth="smile", look=(0, 0))
    else:
        f = dict(mouth="o", wide=0.9, open_=0.5, look=(-0.3, 0.3)) if t < STRIP - 0.3 else dict(mouth="grin", look=(0, 0.5))
    jelly2(cv, x, y, r, SKIN, t, squash=sq, rot=rot, wob=0.12, face=f)
    bow(cv, x, y - r * 0.28 * sq, r, rot)
    if SH[1] <= t < SH[1] + 0.35:
        for k in range(14):
            v = (t - SH[1]) / 0.35
            cv.ellipse(x + 260 * v * math.cos(k), y - 180 + 230 * v * math.sin(k * 1.7), 13 * (1 - v) + 1, 13 * (1 - v) + 1)
            cv.fill("#FFFFFF")
    if SH[1] + 0.5 < t < SH[2] + 0.5:                        # the fly comes, circles and lands on the nose
        u = ease(span(t, SH[1] + 0.5, SH[2] - 0.5))
        fx = lerp(980, 540, u) + 170 * math.cos(t * 6) * (1 - u)
        fy_ = lerp(620, y - r * 0.80, u) + 110 * math.sin(t * 7) * (1 - u)
        if t > SH[2] + 0.1:
            v = (t - SH[2] - 0.1) / 0.4
            fx, fy_ = fx + 600 * v, fy_ - 500 * v
        fly(cv, fx, fy_, 1.6, t)
    if SH[3] - 0.22 <= t < STRIP:                            # and a pigeon, just in time
        u = back(span(t, SH[3] - 0.22, SH[3] - 0.06))
        out = span(t, SH[3] + 0.4, SH[3] + 0.8)
        pigeon(cv, lerp(-150, 500, u) + 900 * out, 1380 - 160 * (1 - u) - 300 * out, 2.3, t)
    # countdown lamp
    c.restore()
    for q in SH:
        for k in range(3):
            a = q - 0.75 + k * 0.25
            if a <= t < a + 0.25:
                s = back(span(t, a, a + 0.1))
                cv.ellipse(W / 2, 1660, 92 * s, 92 * s)
                cv.fill("#1C1326", 0.7)
                words(cv, str(3 - k), W / 2, 1660, 110 * s + 1, "#FFFFFF")
    # earlier pictures pile up at the bottom
    if t < STRIP - 0.05:
        for k in range(n):
            u = back(span(t, SH[k] + 0.15, SH[k] + 0.45))
            px = 165 + k * 250
            small(cv, k, px, lerp(2100, 1790, u), 0.5, t, [-0.06, 0.05, -0.04, 0.06][k])
    else:                                                    # the strip, then the card
        u = ease(span(t, STRIP - 0.05, STRIP + 0.5))
        c.rectangle(0, 0, W, H)
        cv.fill("#2A1A4A", 0.72 * u)
        out = ease(span(t, CARD - 0.1, CARD + 0.25))
        for k in range(4):
            px, py = 300 + 480 * (k % 2), 700 + 600 * (k // 2)
            v = back(span(t, STRIP + 0.05 + k * 0.28, STRIP + 0.3 + k * 0.28))
            small(cv, k, px, lerp(-500, py, v) + 2300 * out, 1.18, t, [-0.05, 0.04, 0.05, -0.04][k])
        if t > CARD:
            sh = shake_at(t, [CARD + 0.85], 20)
            c.translate(sh * math.sin(t * 70), sh * math.cos(t * 60))
            v = back(span(t, CARD, CARD + 0.3))
            c.save()
            c.translate(540, lerp(2400, 1010, v))
            c.rotate(-0.05 + 0.03 * math.sin(t * 2))
            c.scale(1.03, 1.03)
            cv.rrect(-470, -310, 940, 620, 46)
            cv.fill("#FFFFFF")
            cv.rrect(-470, -310, 940, 130, 46)
            cv.fill("#4F9BF0")
            words(cv, "OFFICIAL ID", 0, -246, 64, "#FFFFFF")
            c.save()
            cv.rrect(-430, -150, 380, 420, 20)
            c.clip()
            c.new_path()
            c.rectangle(-430, -150, 380, 420)
            cv.fill("#FFE3B8")
            pose(cv, 1, -250, 225, 135, t)
            c.restore()
            c.new_path()
            words(cv, "JELLY", 200, -90, 78)
            words(cv, "VALID:", 200, 20, 50, "#8892AA")
            words(cv, "100 YEARS", 205, 92, 62, "#FF5F6D")
            for k in range(14):
                c.rectangle(20 + k * 27, 170, 8 + 8 * (k % 3), 84)
                cv.fill("#1C1326")
            if t > CARD + 0.75:                              # approved, sadly
                k = lerp(2.2, 1, ease(span(t, CARD + 0.75, CARD + 0.87)))
                c.translate(170, 140)
                c.rotate(-0.22)
                c.scale(k, k)
                cv.rrect(-235, -70, 470, 140, 20)
                cv.stroke("#E2374A", 14)
                words(cv, "APPROVED", 0, 0, 78, "#E2374A")
            c.restore()
    for q in SH:
        if q <= t < q + 0.28:
            c.rectangle(0, 0, W, H)
            cv.fill("#FFFFFF", 1 - (t - q) / 0.28)
    vignette(cv, 0.2)
    headline(cv, t, [(0, "ID PHOTO. BE NORMAL", "#FFFFFF"), (SH[0] + 0.1, "HE BLINKED", "#FF6F7D"), (SH[1] - 0.7, "DON'T SNEEZE...", "#FFFFFF"), (SH[1] + 0.1, "HE SNEEZED", "#FF6F7D"),
                     (SH[1] + 0.9, "DON'T MOVE...", "#FFFFFF"), (SH[2] + 0.1, "A FLY. REALLY?", "#FF6F7D"), (SH[2] + 0.9, "LAST ONE. PERFECT", "#FFD23F"), (SH[3] + 0.05, "WHO WAS THAT?!", "#FF6F7D"),
                     (STRIP + 0.1, "PICK ONE", "#FFFFFF"), (CARD, "THEY PICKED THIS", "#FFD23F")], 84)
    return cv


def small(cv, k, x, y, s, t, rot):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    cv.rrect(-195, -235, 390, 470, 14)
    cv.fill("#FFFFFF")
    c.save()
    c.rectangle(-172, -212, 344, 380)
    c.clip()
    c.new_path()
    c.rectangle(-172, -212, 344, 380)
    cv.fill(["#FFE3B8", "#D6F5D0", "#FFD3E2", "#DAD6FF"][k])
    pose(cv, k, 0, 150, 126, t)
    c.restore()
    c.new_path()
    words(cv, f"#{k + 1}", 0, 202, 42, "#8892AA")
    c.restore()


def sound(path):
    b = new_buf(END)
    bed(b, 0, SH[3], [67, None, 72, None, 76, 74, 72, None, 69, None, 74, None, 77, 76, 74, None], 0.15, "pluck", 0.1, [43, 48, 45, 50])
    for q in SH:
        for k in range(3):
            place(b, tone(880, 0.09, "sine", 0.2), q - 0.75 + k * 0.25)
        place(b, tick(0.5), q)
        place(b, noise(int(0.12 * SR), 2, 1) * env(int(0.12 * SR), 0.001, 0.03) * 0.2, q)
        place(b, tone(2500, 0.5, "sine", 0.06, 5200), q + 0.03)
    for q in SH[:3]:
        for k, m in enumerate([58, 57, 53]):
            place(b, tone(note(m), 0.22, "pluck", 0.24), q + 0.2 + k * 0.12)
    place(b, tone(320, 0.5, "sine", 0.18, 700), SH[1] - 0.55)
    place(b, noise(int(0.25 * SR), 3, 4) * env(int(0.25 * SR), 0.002, 0.07) * 0.35, SH[1] - 0.02)
    place(b, tone(750, 0.16, "sine", 0.25, 300), SH[1])
    nn = int(1.3 * SR)
    w = np.arange(nn) / SR
    place(b, np.sin(2 * np.pi * 230 * w + 7 * np.sin(w * 30)) * np.hanning(nn) * 0.16, SH[1] + 0.5)
    for k in range(4):
        place(b, tone(430, 0.1, "sine", 0.18, 330), SH[3] - 0.2 + k * 0.12)
        place(b, noise(int(0.06 * SR), 4, k) * np.hanning(int(0.06 * SR)) * 0.4, SH[3] + 0.4 + k * 0.08)
    for k in range(4):
        place(b, whoosh(0.2, 0.25), STRIP + 0.05 + k * 0.28)
        place(b, tone(note([60, 64, 67, 72][k]), 0.3, "mallet", 0.2), STRIP + 0.25 + k * 0.28)
    place(b, whoosh(0.3, 0.4), CARD - 0.1)
    place(b, bonk(0.9), CARD + 0.22)
    place(b, bonk(1.0), CARD + 0.85)
    place(b, tone(80, 0.3, "sine", 0.5, 50), CARD + 0.85)
    for k, m in enumerate([67, 66, 65, 64]):
        place(b, tone(note(m), 0.3 if k < 3 else 0.9, "square", 0.05), CARD + 0.4 + k * 0.24)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
