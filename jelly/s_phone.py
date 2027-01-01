"""INSIDE YOUR PHONE: Mint runs in a wheel to keep the battery alive. 9%, then every app asks for power: a video, a game, the
torch. 1%. He crawls... the charger: a flood of light, he is huge and happy. 100%... and the cable comes out again: 99%.
Shape: an energy meter seen from the inside."""
from kit3 import *

END = 11.0
A1, A2, A3, ONE, OUT, CH, FULL, UN = 1.3, 2.7, 4.0, 5.3, 6.6, 7.1, 8.6, 9.7
WX, WY, WR = 540, 1230, 330
META = dict(
    title="What happens inside your phone at 1% 🔋",
    description="Somebody in there is running so your phone stays on. Then you open a video. And a game. And the flashlight.",
    tags=["jelly", "phone battery", "1 percent", "inside your phone", "relatable", "charger", "funny animation", "pov", "shorts"])


def pct(t):
    return key(t, [(0, 9), (A1, 8), (A1 + 0.8, 6), (A2, 6), (A2 + 0.8, 4), (A3, 4), (A3 + 0.7, 2), (ONE, 1), (CH + 0.2, 1), (FULL, 100), (UN + 0.25, 100), (UN + 0.3, 99)], lambda u: u)


def app(cv, x, y, s, k, t):
    c = cv.c
    if s < 0.03:
        return
    c.save()
    c.translate(x, y)
    c.rotate(0.06 * math.sin(t * 16))
    c.scale(s, s)
    cv.rrect(-105, -105, 210, 210, 50)
    cv.fill(["#22B8E6", "#7A5CFF", "#FFC93C"][k])
    cv.rrect(-105, -105, 210, 100, 50)
    cv.fill("#FFFFFF", 0.16)
    if k == 0:
        c.move_to(-34, -50)
        c.line_to(54, 0)
        c.line_to(-34, 50)
        c.close_path()
        cv.fill("#FFFFFF")
    elif k == 1:
        cv.rrect(-70, -36, 140, 80, 38)
        cv.fill("#FFFFFF")
        c.rectangle(-46, -2, 36, 10)
        c.rectangle(-33, -15, 10, 36)
        cv.fill("#7A5CFF")
        for q in ((24, 12), (44, -8)):
            cv.ellipse(*q, 9, 9)
            cv.fill("#FF6FA3")
    else:
        cv.rrect(-24, -10, 48, 74, 10)
        cv.fill("#FFFFFF")
        c.move_to(-44, -54)
        c.line_to(44, -54)
        c.line_to(24, -6)
        c.line_to(-24, -6)
        c.close_path()
        cv.fill("#FFFFFF")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    p = pct(t)
    low = t < CH
    glow = ease(span(t, CH, CH + 0.35)) * (1 - 0.6 * ease(span(t, UN, UN + 0.3)))
    dark = ease(span(t, ONE, OUT)) * (1 - span(t, CH, CH + 0.15))
    red = mix("#123B66", "#5A1430", clamp((8 - p) / 6)) if low else mix("#123B66", "#0E7C66", glow)
    cv.vgrad(red, mix(red, "#05060F", 0.65))
    cam = key(t, [(0, (540, 960, 1.0)), (ONE, (540, 960, 1.0)), (OUT, (540, 1130, 1.3)), (CH, (540, 1130, 1.3)), (CH + 0.3, (540, 960, 1.0)), (END, (540, 960, 1.02))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [A1 + 0.1, A2 + 0.1, A3 + 0.1, UN + 0.3], 14) + 7 * (CH < t < FULL), t)
    c.save()
    cm.apply(c)
    for k in range(16):                                      # circuit lines
        x = -60 + k * 80
        y0 = 420 + (k * 137) % 500
        c.move_to(x, 2200)
        c.line_to(x, y0 + 80)
        c.line_to(x + 50, y0)
        cv.stroke(mix("#3E7FB5", "#7BFFCB", glow), 7, 0.35)
        cv.ellipse(x + 50, y0, 13, 13)
        cv.fill(mix("#3E7FB5", "#7BFFCB", glow), 0.5)
        v = (t * (0.7 + 2 * glow) + k * 0.37) % 1
        if dark < 0.5:
            cv.ellipse(x, lerp(2000, y0 + 80, v), 9, 20)
            cv.fill("#9FF0FF" if glow < 0.5 else "#FFFFFF", 0.85)
    # the battery on the wall
    cv.rrect(250, 480, 560, 190, 44)
    cv.fill("#0A1020", 0.85, keep=True)
    cv.stroke("#FFFFFF", 14)
    cv.rrect(826, 530, 34, 90, 14)
    cv.fill("#FFFFFF")
    col = "#FF3E4E" if p < 9.5 else "#FFC93C" if p < 45 else "#4FE07F"
    if p >= 1.5 or int(t * 6) % 2:
        cv.rrect(274, 504, max(26, 512 * p / 100), 142, 26)
        cv.fill(col)
    # the wheel
    speed = key(t, [(0, 8), (A1, 9), (A3, 15), (ONE, 13), (OUT - 0.2, 0.6), (OUT, 0), (CH + 0.2, 0), (CH + 0.5, 20), (FULL, 8), (UN, 6), (END, 11)], lambda u: u)
    tt = np.linspace(0, t, 90)
    ang = float(np.sum([key(q, [(0, 8), (A1, 9), (A3, 15), (ONE, 13), (OUT - 0.2, 0.6), (OUT, 0), (CH + 0.2, 0), (CH + 0.5, 20), (FULL, 8), (UN, 6), (END, 11)], lambda u: u) for q in tt])) * t / 90 * 0.5
    c.move_to(WX - 250, 1680)
    c.line_to(WX, WY)
    c.line_to(WX + 250, 1680)
    cv.stroke("#6D86B5", 30)
    c.rectangle(-300, 1670, 1700, 900)
    cv.fill("#0B1830")
    c.rectangle(-300, 1670, 1700, 14)
    cv.fill(mix("#3E7FB5", "#7BFFCB", glow))
    cv.ellipse(WX, WY, WR, WR)
    cv.fill("#FFFFFF", 0.06)
    for k in range(10):
        b = ang + k * TAU / 10
        c.move_to(WX + math.cos(b) * 40, WY + math.sin(b) * 40)
        c.line_to(WX + math.cos(b) * WR, WY + math.sin(b) * WR)
        cv.stroke("#9FB6E0", 7, 0.35)
    cv.ellipse(WX, WY, WR, WR)
    cv.stroke("#C4D4F5", 24)
    for k in range(20):
        b = ang + k * TAU / 20
        cv.ellipse(WX + math.cos(b) * WR, WY + math.sin(b) * WR, 9, 9)
        cv.fill("#5B6F9E")
    # Mint
    x, y, r, sq, rot = WX, WY + WR - 14, 128, 1.0, 0.0
    run_ = speed > 2
    hop = 30 * abs(math.sin(t * (9 + speed * 0.5))) * run_
    f = dict(mouth="grin", look=(1, 0))
    if t < A1:
        pass
    elif t < A2:
        f = dict(mouth="o", open_=0.4, look=(1, -0.5), sweat=0.4)
    elif A2 <= t < A3:
        f = dict(mouth="sour", look=(1, -0.4), sweat=0.8, brows=-0.5)
    elif A3 <= t < ONE:
        f = dict(mouth="o", open_=1.0, wide=0.9, sweat=1.0, brows=-0.9)
    elif ONE <= t < OUT:
        u = span(t, ONE, OUT)
        sq = 1 - 0.4 * u
        f = dict(mouth="sad", squint=0.6 * u, look=(0.6, 0.4), sweat=1.0, brows=-0.7)
    elif OUT <= t < CH:
        sq, hop = 0.55, 0
        f = dict(mouth="flat", blink=True)
    elif t < FULL:
        u = back(span(t, CH + 0.1, CH + 0.5))
        r, sq = 128 + 32 * u, 0.55 + 0.45 * u
        f = dict(mouth="grin", wide=1.0 if t < CH + 0.5 else 0.2, look=(0, -0.3))
    elif t < UN:
        r = 160 - 32 * ease(span(t, FULL, UN))
        f = dict(mouth="grin", squint=1.0)
    else:
        r = 128
        f = dict(mouth="flat", wide=1.0, look=(0, 0)) if t < UN + 0.55 else dict(mouth="sour", look=(1, 0), brows=0.8)
    if glow > 0.05:
        c.set_source(cv.rgrad(x, y - r, 620, "#D6FFE9", "#7BFFCB", 0.6 * glow, 0))
        c.rectangle(-400, 300, 1900, 1800)
        c.fill()
    jelly2(cv, x, y - hop, r, GREEN, t, squash=sq, rot=0.12 if run_ and t < ONE else rot, wob=0.35, face=f)
    for k, q in enumerate((A1, A2, A3)):                     # apps drop in and drink
        if q - 0.1 <= t < q + 1.15:
            s = back(span(t, q - 0.1, q + 0.15)) * (1 - span(t, q + 1.0, q + 1.15))
            ax = [210, 870, 540][k]
            ay = [860, 860, 820][k]
            for j in range(6):
                v = (t * 2.4 + j / 6) % 1
                cv.ellipse(lerp(540, ax, v) + 20 * math.sin(j), lerp(665, ay, v), 13 * (1 - v) + 5, 13 * (1 - v) + 5)
                cv.fill("#FFE066", 0.9)
            app(cv, ax, ay, s, k, t)
    if t >= CH - 0.15 and t < UN + 0.5:                      # the plug
        u = back(span(t, CH - 0.15, CH + 0.05)) - 1.3 * ease(span(t, UN + 0.1, UN + 0.4))
        px = lerp(1300, 980, u)
        c.move_to(px + 90, 575)
        c.line_to(1700, 575)
        cv.stroke("#FFFFFF", 36)
        cv.rrect(px - 40, 520, 150, 110, 24)
        cv.fill("#FFFFFF")
        cv.rrect(px - 100, 548, 66, 54, 8)
        cv.fill("#C4D4F5")
        if CH + 0.02 < t < FULL:
            for k in range(7):
                b = t * 23 + k * 2.1
                c.move_to(868, 575)
                c.line_to(868 + math.cos(b) * 60, 575 + math.sin(b) * 60)
                c.line_to(868 + math.cos(b + 0.3) * 120, 575 + math.sin(b + 0.3) * 120)
                cv.stroke("#FFF6B0", 7)
    c.restore()
    if dark > 0:
        c.rectangle(0, 0, W, H)
        cv.fill("#000000", 0.62 * dark)
    if CH <= t < CH + 0.3:
        c.rectangle(0, 0, W, H)
        cv.fill("#FFFFFF", 0.8 * (1 - (t - CH) / 0.3))
    vignette(cv, 0.3)
    headline(cv, t, [(0, "INSIDE YOUR PHONE", "#FFFFFF"), (A1, "YOU OPEN A VIDEO", "#FF8A95"), (A2, "THEN A GAME", "#C9B8FF"), (A3, "FLASHLIGHT TOO?!", "#FFD23F"), (ONE, "HE CAN'T...", "#FF5F6D"),
                     (OUT, "...", "#FFFFFF"), (CH + 0.1, "CHARGER!!!", "#7BFFCB"), (FULL, "FINALLY", "#FFFFFF"), (UN + 0.3, "99%. HERE WE GO", "#FF8A95")], 86)
    if not ONE + 0.35 < t < CH + 0.1:
        cv.text(f"{int(round(p))}%", W / 2, 330, 120 if low or t > UN else 130, fill=col if dark < 0.9 else "#FF5F6D")
    return cv


def sound(path):
    b = new_buf(END)
    t = 0.0
    while t < OUT - 0.15:                                    # steps in the wheel
        place(b, tone(210, 0.06, "sine", 0.17, 130), t)
        t += key(t, [(0, 0.17), (A3, 0.11), (ONE, 0.12), (OUT, 0.5)], lambda u: u)
    bed(b, 0, ONE, [64, 67, 71, 67, 64, 67, 72, 67], 0.17, "square", 0.022, [40, 40, 45, 43])
    for k, q in enumerate((A1, A2, A3)):
        place(b, pop(0.5), q)
        place(b, tone(700, 0.12, "bell", 0.18), q + 0.04)
        place(b, tone(900 - 120 * k, 0.8, "sine", 0.14, 260), q + 0.15)
    for k in range(4):
        place(b, tone(880, 0.1, "square", 0.05), ONE + k * 0.3)
    place(b, tone(300, 1.3, "sine", 0.17, 60), ONE)
    place(b, tone(120, 0.4, "sine", 0.3, 50), OUT)
    place(b, bonk(0.6), CH - 0.02)
    place(b, tone(140, 1.5, "sine", 0.24, 1500), CH)
    place(b, noise(int(1.3 * SR), 2, 5) * np.hanning(int(1.3 * SR)) * 0.12, CH)
    for k in range(14):
        place(b, tone(note(60 + [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19, 21, 24][k]), 0.25, "bell", 0.1), CH + 0.1 + k * 0.1)
    place(b, chord([note(72), note(76), note(79), note(84)], 1.0, "bell", 0.11), FULL)
    bed(b, FULL, UN, [72, 76, 79, 76], 0.14, "mallet", 0.1, [48])
    place(b, pop(0.8), UN + 0.12)
    place(b, tone(500, 0.3, "square", 0.07, 250), UN + 0.3)
    for k in range(5):
        place(b, tone(210, 0.06, "sine", 0.2, 130), UN + 0.6 + k * 0.14)
    bed(b, UN + 0.55, END, [64, 67, 71, 67], 0.17, "square", 0.022, [40])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
