"""SHEEP NUMBER 4: Mint counts sheep to fall asleep. 1, 2, 3... number 4 stops at the fence. It looks at it. It looks at him.
He shows it how: jumps, falls. Pushes. Nothing. At last it walks round the end of the fence, which is one metre long. Then it goes
into his bed and sleeps, and he counts himself: 5. Shape: a stuck queue."""
from kit3 import *

END = 11.4
GY = 1420
FX = 560
JMP = [0.35, 1.05, 1.75]
STOP, SHOW, PUSH, WALK, BED = 2.6, 4.3, 5.9, 7.6, 9.2
META = dict(
    title="Sheep number 4 won't jump 🐑 (he can't sleep)",
    description="One, two, three... and then number four just stands there. So he gets out of bed to help. Big mistake.",
    tags=["jelly", "counting sheep", "can't sleep", "sheep", "insomnia", "relatable", "stubborn", "funny animation", "wait for it", "shorts"])


def sheep(cv, x, y, s, t, k=0, face=None, sq=1.0, flip=1, legs=0.0, num=None):
    c = cv.c
    face = face or dict()
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s * sq)
    for q, lx in enumerate((-58, -26, 30, 62)):
        d = 16 * math.sin(t * 16 + q * 1.6) * legs
        c.move_to(lx, -50)
        c.line_to(lx + d, 0)
        cv.stroke("#3A3040", 18)
    for q in range(11):
        a = q * TAU / 11
        cv.ellipse(math.cos(a) * 82, -108 + math.sin(a) * 50, 42, 40)
        cv.fill("#FFFFFF" if k != 9 else "#FFE9F2")
    cv.ellipse(0, -108, 92, 62)
    cv.fill("#FFFFFF")
    cv.ellipse(104, -148, 46, 52)                            # head
    cv.fill("#4A3E52")
    cv.ellipse(70, -176, 28, 13)
    cv.fill("#4A3E52")
    for q in range(4):
        cv.ellipse(82 + q * 15, -198 - 6 * (q % 2), 19, 17)
        cv.fill("#FFFFFF")
    lk = face.get("look", (0, 0))
    for e in (96, 126):
        if face.get("blink"):
            c.move_to(e - 11, -152)
            c.curve_to(e - 5, -145, e + 5, -145, e + 11, -152)
            cv.stroke("#FFFFFF", 5)
        else:
            cv.ellipse(e, -154, 13, 15 * (0.55 if face.get("half") else 1))
            cv.fill("#FFFFFF")
            cv.ellipse(e + lk[0] * 5, -154 + lk[1] * 5, 7, 8 * (0.8 if face.get("half") else 1))
            cv.fill("#1C1326")
    if face.get("chew"):
        cv.ellipse(118 + 5 * math.sin(t * 9), -118, 13, 6)
    else:
        cv.ellipse(118, -118, 10, 4)
    cv.fill("#FFB3C7")
    c.restore()
    if num:
        cv.ellipse(x - 8 * s * flip, y - 108 * s * sq, 44 * s, 42 * s)
        cv.fill("#FFD23F")
        words(cv, str(num), x - 8 * s * flip, y - 108 * s * sq, 58 * s, "#1C1326")


def scene(t):
    cv = Canvas()
    c = cv.c
    cv.vgrad("#1E1B55", "#7A5BB5")
    for k in range(60):
        cv.ellipse((k * 197) % W, (k * 331) % 1200, 2 + k % 4, 2 + k % 4)
        cv.fill("#FFFFFF", 0.4 + 0.5 * abs(math.sin(t * 1.5 + k)))
    cam = key(t, [(0, (540, 1120, 1.02)), (STOP, (540, 1120, 1.02)), (STOP + 0.4, (600, 1200, 1.14)), (SHOW - 0.35, (600, 1200, 1.17)), (SHOW, (540, 1150, 1.12)), (PUSH, (430, 1180, 1.25)), (WALK - 0.1, (430, 1180, 1.25)),
                  (WALK + 0.4, (540, 1130, 0.95)), (BED - 0.1, (540, 1130, 0.95)), (BED + 0.4, (790, 1180, 1.25)), (END, (830, 1180, 1.32))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [SHOW + 0.55], 16), t)
    c.save()
    cm.apply(c, 0.4)
    cv.ellipse(260, 560, 120, 120)
    cv.fill("#FFF3C4")
    cv.ellipse(310, 530, 105, 105)
    cv.fill("#3A3178")
    for k in range(5):
        x = (k * 380 + t * 18) % 1900 - 400
        cv.ellipse(x, 800 + 90 * (k % 2), 190, 46)
        cv.ellipse(x + 60, 765 + 90 * (k % 2), 100, 58)
        cv.fill("#B9A6E8", 0.5)
    c.restore()
    c.save()
    cm.apply(c)
    for k in range(-4, 14):                                  # a meadow of cloud
        cv.ellipse(k * 170, GY + 70, 150, 84)
        cv.fill(["#CDBDF5", "#BFADF0"][k % 2])
    c.rectangle(-900, GY + 70, 3000, 1400)
    cv.fill("#B3A0E8")
    for k in range(22):
        cv.ellipse((k * 263) % 1700 - 300, GY + 170 + (k * 97) % 460, 110, 24)
        cv.fill("#C6B6F4", 0.8)
    # his bed, on a cloud at the right
    bx, by = 900, GY + 10
    cv.rrect(bx - 190, by - 90, 380, 96, 26)
    cv.fill("#FFFFFF")
    cv.rrect(bx + 170, by - 230, 34, 260, 16)
    cv.fill("#8A5A35")
    cv.rrect(bx - 204, by - 130, 30, 160, 14)
    cv.fill("#8A5A35")
    cv.ellipse(bx + 110, by - 100, 84, 40)
    cv.fill("#DCE8FF")
    inbed = t < SHOW - 0.35
    # fence: very short
    fx = FX - 130
    # sheep 1 to 3
    for k, q in enumerate(JMP):
        if q - 0.8 <= t < q + 1.5:
            u = (t - q + 0.35) / 0.7
            x = fx + 4 * 0 + (u - 0.5) * 520
            lift = 260 * math.sin(clamp(u) * math.pi)
            if x < 1500:
                sheep(cv, x, GY + 20 - lift, 0.95, t, k, legs=1.0, face=dict(look=(1, 0)), num=k + 1)
    # number 4
    sx = key(t, [(STOP - 0.9, -260), (STOP, 250), (PUSH + 0.3, 250), (PUSH + 1.0, 262), (WALK, 255), (WALK + 0.25, 250), (WALK + 0.75, 430), (WALK + 1.3, 650), (BED - 0.1, 760)], lambda u: u)
    sy = GY + 20 + key(t, [(0, 0), (WALK, 0), (WALK + 0.35, 175), (WALK + 0.9, 175), (WALK + 1.35, 20)])
    walking = STOP - 0.9 < t < STOP or WALK < t < BED - 0.1
    sf = dict(look=(1, 0.5))
    if STOP <= t < SHOW:
        sf = dict(look=(1, 0.3), half=True) if t < STOP + 0.6 else dict(look=(0, 0), half=True, chew=True)
    elif SHOW <= t < PUSH:
        sf = dict(look=(1, 0.2), half=True, chew=True)
    elif PUSH <= t < WALK:
        sf = dict(look=(0, 0), half=True, chew=True)
    elif t >= WALK:
        sf = dict(look=(1, 0), half=True)
    front = t > WALK + 0.2 and t < WALK + 1.2
    # Mint
    x, y, sq, rot = bx + 10, by - 70, 0.9, 0.0
    f = dict(mouth="smile", look=(-1, 0))
    if t < JMP[0]:
        f = dict(mouth="flat", look=(-1, 0), squint=0.3)
    elif t < STOP:
        f = dict(mouth="smile", squint=0.25 + 0.2 * sum(t > q for q in JMP), look=(-1, 0))
    elif t < SHOW - 0.35:
        f = dict(mouth="flat", look=(-1, 0), wide=0.4) if t < STOP + 0.9 else dict(mouth="sour", look=(-1, 0), brows=0.9)
    elif t < SHOW + 0.15:                                    # hops over to the sheep side
        u = span(t, SHOW - 0.35, SHOW + 0.15)
        x, y = lerp(bx, 410, u), lerp(by - 70, GY + 30, u) - 260 * math.sin(u * math.pi)
        x = lerp(bx, 690, u)
        f = dict(mouth="grin", look=(-1, 0))
        sq = 1.1
    elif t < PUSH - 0.35:                                    # shows it: jump, clip the bar, flat on the face
        u = span(t, SHOW + 0.3, SHOW + 0.55)
        x = lerp(690, 560, u) if t < SHOW + 0.55 else 560
        y = GY + 30 - 260 * math.sin(u * math.pi * 0.9)
        f = dict(mouth="grin", look=(-1, 0), brows=0.6)
        if t >= SHOW + 0.55:
            v = span(t, SHOW + 0.55, SHOW + 0.8)
            x, y, sq = 560, lerp(GY - 50, GY + 34, v), lerp(1, 0.5, v) + 0.5 * ease(span(t, SHOW + 1.05, SHOW + 1.2))
            f = dict(mouth="sour", squint=1.0) if t < SHOW + 1.05 else dict(mouth="flat", look=(-1, 0), brows=0.9)
    elif t < WALK:                                           # goes behind it and pushes
        u = span(t, PUSH - 0.35, PUSH + 0.15)
        x, y = lerp(560, 66, u), GY + 30 - 330 * math.sin(u * math.pi)
        f = dict(mouth="sour", look=(1, 0), brows=1.0, sweat=0.9, squint=0.4)
        if u == 1:
            k = math.sin(t * 24)
            x = 66 + 7 * k
            sq = 1 - 0.14 * abs(k)
            rot = 0.24
    elif t < BED + 0.3:
        x, y = 70, GY + 30
        f = dict(mouth="o", wide=0.9, open_=0.4, look=(1, 0.3)) if t < WALK + 1.1 else dict(mouth="flat", wide=0.8, look=(0.4, 0)) if t < BED - 0.2 else dict(mouth="sad", look=(1, 0), brows=-0.5)
        if t > WALK - 0.02 and t < WALK + 0.25:              # nothing to lean on any more
            pass
    else:
        u = span(t, BED + 0.3, BED + 1.1)
        x = lerp(70, 880, u)
        y = GY + 30 - 420 * math.sin(clamp(u) * math.pi) * (1 - 0.2 * u) - 70 * u
        f = dict(mouth="grin", look=(1, 0)) if u < 1 else dict(mouth="smile", blink=True)
        sq = 1.1 if u < 1 else 0.86 + 0.03 * math.sin(t * 3)
    def fence():
        for k in range(2):
            cv.rrect(fx - 62 + k * 100, GY - 150, 26, 186, 8)
            cv.fill("#C98F5A")
        for k in range(2):
            cv.rrect(fx - 84, GY - 124 + k * 64, 172, 26, 8)
            cv.fill("#E0AD74")
    def me():
        jelly2(cv, x, y, 92, GREEN, t, squash=sq, rot=rot, wob=0.3, face=f)
        if x != 0:                                           # night cap
            top = y - 92 * 1.82 * sq
            c.save()
            c.translate(x, top + 14)
            c.rotate(rot)
            c.move_to(-46, 10)
            c.curve_to(-30, -70, 30, -90, 84, -30 + 8 * math.sin(t * 4))
            c.curve_to(50, -40, 44, -20, 46, 10)
            c.close_path()
            cv.fill("#5FA8F5")
            cv.rrect(-54, 0, 108, 22, 11)
            cv.fill("#FFFFFF")
            cv.ellipse(88, -24 + 8 * math.sin(t * 4), 17, 17)
            cv.fill("#FFFFFF")
            c.restore()
    fence()
    if t >= STOP - 0.9 and t < BED - 0.1 and not front:
        sheep(cv, sx, sy, 0.95, t, 3, sf, legs=1.0 * walking, num=4)
    if t < BED + 0.3:
        me()
    if front and t < BED - 0.1:
        sheep(cv, sx, sy, 0.95, t, 3, sf, legs=1.0, num=4)
    if t >= BED - 0.1:                                       # asleep in the bed
        u = span(t, BED - 0.1, BED + 0.15)
        sheep(cv, lerp(760, 890, u), by - 66 - 120 * math.sin(u * math.pi), 0.95, t, 3, dict(blink=True), sq=0.86 + 0.03 * math.sin(t * 3), num=4)
        if t >= BED + 0.3:
            x2, y2 = x, y
            if span(t, BED + 0.3, BED + 1.1) >= 1:
                x, y = 866, by - 226
            me()
        zz = BED + 0.25
        for k in range(3):
            v = ((t - zz) * 0.7 + k / 3) % 1
            words(cv, "Z", 1010 + 40 * math.sin(v * 7), by - 320 - 190 * v, 34 + 40 * v, "#FFFFFF", (1 - v) * clamp((t - zz) * 3))
    if inbed or t > 99:
        bl = 80
        c.move_to(bx - 180, by + 4)
        c.curve_to(bx - 180, by - 60 - bl, bx + 40, by - 40 - bl, bx + 90, by - 60)
        c.line_to(bx + 90, by + 4)
        c.close_path()
        cv.fill("#FF8FB3")
    cv.ellipse(bx, by + 50, 290, 62)
    cv.fill("#D8CBFA")
    if SHOW + 0.55 <= t < SHOW + 1.05:
        for k in range(5):
            a = t * 7 + k * TAU / 5
            cv.c.save()
            words(cv, "*", 560 + math.cos(a) * 96, GY - 110 + math.sin(a) * 24, 60, "#FFD23F")
            cv.c.restore()
    c.restore()
    vignette(cv, 0.3)
    headline(cv, t, [(0, "CAN'T SLEEP...", "#FFFFFF"), (JMP[0], "1", "#FFD23F"), (JMP[1], "2", "#FFD23F"), (JMP[2], "3", "#FFD23F"), (STOP, "4?", "#FF8A95"), (STOP + 0.9, "JUMP.", "#FFFFFF"),
                     (SHOW - 0.2, "LIKE THIS!", "#8CF0A8"), (SHOW + 0.6, "OUCH", "#FF8A95"), (PUSH, "GOOOO!", "#FFD23F"), (WALK + 0.3, "OH COME ON", "#FFFFFF"), (BED, "THAT'S MY BED", "#FF8A95"),
                     (BED + 1.15, "5. GOOD NIGHT", "#8CF0A8")], 104)
    return cv


def sound(path):
    b = new_buf(END)
    def baa(q, f0=330, d=0.45, v=0.1):
        n = int(d * SR)
        w = np.arange(n) / SR
        place(b, np.sign(np.sin(2 * np.pi * np.cumsum(f0 + 26 * np.sin(w * 2 * np.pi * 13) - 60 * w) / SR)) * np.hanning(n) ** 0.5 * v * 0.6, q)
    bed(b, 0, STOP, [72, 79, 76, 79, 74, 81, 77, 81], 0.18, "bell", 0.07, [48, 53])
    for k, q in enumerate(JMP):
        place(b, tone(note(72 + 4 * k), 0.4, "mallet", 0.24), q)
        place(b, tone(350, 0.35, "sine", 0.12, 760), q - 0.3)
        place(b, boing(0.15), q + 0.33)
    for k in range(5):
        place(b, tone(210, 0.05, "sine", 0.2, 130), STOP - 0.8 + k * 0.16)
    place(b, tone(500, 0.3, "square", 0.05, 300), STOP)
    baa(STOP + 0.55, 300, 0.55)
    for k in range(3):
        place(b, tick(0.5), STOP + 1.0 + k * 0.25)
    place(b, boing(0.3), SHOW - 0.35)
    place(b, tone(350, 0.25, "sine", 0.16, 760), SHOW + 0.3)
    place(b, bonk(1.0), SHOW + 0.55)
    place(b, tone(900, 0.5, "sine", 0.1, 1200), SHOW + 0.7)
    baa(SHOW + 1.1, 310, 0.3)
    place(b, whoosh(0.4, 0.4), PUSH - 0.35)
    for k in range(7):
        place(b, tone(150 + 12 * k, 0.16, "square", 0.05, 190 + 14 * k), PUSH + 0.2 + k * 0.2)
    bed(b, PUSH + 0.1, WALK - 0.1, [55, 56, 57, 58, 59, 60], 0.12, "pluck", 0.14, [31])
    baa(WALK - 0.25, 280, 0.3)
    bed(b, WALK + 0.1, BED - 0.1, [60, None, 62, None, 64, None, 65, None], 0.12, "pluck", 0.16, [36, 43])
    for k in range(9):
        place(b, tone(210, 0.05, "sine", 0.2, 130), WALK + 0.15 + k * 0.15)
    place(b, boing(0.2), BED - 0.1)
    place(b, tone(130, 0.25, "sine", 0.3, 80), BED + 0.13)
    for k, m in enumerate([60, 59, 58]):
        place(b, tone(note(m), 0.3, "pluck", 0.2), BED + 0.1 + k * 0.1)
    place(b, tone(350, 0.6, "sine", 0.14, 900), BED + 0.35)
    place(b, boing(0.3), BED + 1.1)
    place(b, tone(note(88), 0.5, "mallet", 0.24), BED + 1.15)
    bed(b, BED + 1.25, END, [72, 67, 64, 60], 0.24, "bell", 0.1, [48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
