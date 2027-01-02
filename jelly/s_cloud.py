"""NOBODY WANTS THE CLOUD: a tiny rain cloud only wants to join in. Beach: go away. Picnic: go away. Football: go away. It drifts off
alone and small... over a desert where one jelly has waited with one dry seed for a hundred days. Shape: sent away three times, then needed."""
from kit3 import *

END = 12.0
GY = 1500
S = [0.0, 1.9, 3.5, 5.0]                     # beach, picnic, football, alone
DES, SEE, RAIN, BLOOM = 6.5, 7.3, 8.1, 9.7
META = dict(
    title="Nobody wants this little cloud 🌧️ (until...)",
    description="He only wants to join in, but every time he comes close, they all shout at him. Somewhere, somebody is waiting for him.",
    tags=["jelly", "cloud", "nobody wants him", "heartwarming", "wholesome", "emotional", "friendship", "rain", "animation", "shorts"])


def cloud(cv, x, y, s, t, face, dark=0.35, drops=0.0):
    c = cv.c
    c.save()
    c.translate(x, y + 9 * math.sin(t * 3))
    c.scale(s, s)
    for k in range(int(8 * drops)):
        v = (t * 1.6 + k * 0.37) % 1
        cv.ellipse(-90 + (k * 67) % 190, 60 + v * 240, 7, 13)
        cv.fill("#6FC3F2", 0.95 * (1 - v * 0.5))
    lo, hi = mix("#DCE9F7", "#7E90B5", dark), mix("#FFFFFF", "#B4C2DC", dark)
    parts = ((-88, 22, 62), (88, 22, 62), (-42, -28, 74), (40, -34, 80), (0, 22, 84))
    for px, py, r in parts:
        cv.ellipse(px, py + 7, r + 5, r * 0.86 + 5)
        cv.fill(mix(lo, "#3A4468", 0.45))
    for px, py, r in parts:
        cv.ellipse(px, py, r, r * 0.86)
        c.set_source(cv.rgrad(px - 20, py - 40, r * 1.7, hi, lo, 1, 1))
        c.fill()
    cv.ellipse(0, 20, 110, 52)
    cv.fill(mix(hi, lo, 0.5))
    c.translate(0, 6)
    draw_face(cv, 105, t, **face)
    c.restore()


def sun(cv, x, y, t, r=90):
    c = cv.c
    for k in range(12):
        a = k * TAU / 12 + t * 0.4
        c.move_to(x + math.cos(a) * r * 1.25, y + math.sin(a) * r * 1.25)
        c.line_to(x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6)
    cv.stroke("#FFE27A", 15)
    cv.ellipse(x, y, r, r)
    cv.fill("#FFD23F")


def place_(cv, n, t):
    """the three places that send it away"""
    c = cv.c
    if n == 0:
        cv.vgrad("#6FD3F5", "#FFF2CF")
        sun(cv, 880, 420, t)
        c.rectangle(0, 1240, W, 300)
        cv.fill("#2FA9D6")
        for k in range(7):
            x = (k * 190 + t * 50) % 1300 - 100
            c.move_to(x, 1290 + 40 * (k % 3))
            c.curve_to(x + 30, 1278 + 40 * (k % 3), x + 60, 1278 + 40 * (k % 3), x + 90, 1290 + 40 * (k % 3))
            cv.stroke("#FFFFFF", 7, 0.7)
        c.rectangle(0, 1400, W, 600)
        cv.fill("#F7DDA0")
        for x, col in ((250, "#FF5F6D"), (830, "#7B6BE0")):
            cv.rrect(x - 7, 1150, 14, 350, 6)
            cv.fill("#FFFFFF")
            for q in range(4):
                c.move_to(x, 1130)
                c.line_to(x - 160 + q * 80, 1250)
                c.line_to(x - 80 + q * 80, 1250)
                c.close_path()
                cv.fill(col if q % 2 == 0 else "#FFFFFF")
    elif n == 1:
        cv.vgrad("#8FE3E8", "#F4FFD9")
        sun(cv, 180, 400, t)
        for k in range(5):
            cv.ellipse(k * 260, 1420, 260, 180)
            cv.fill(["#7CCB6A", "#8FD67A"][k % 2])
        c.rectangle(0, 1400, W, 700)
        cv.fill("#8ADB6E")
        for i in range(8):
            for j in range(4):
                c.move_to(200 + i * 85 - j * 26, 1500 + j * 50)
                c.rel_line_to(85, 0)
                c.rel_line_to(-26, 50)
                c.rel_line_to(-85, 0)
                c.close_path()
                cv.fill("#FF6B78" if (i + j) % 2 else "#FFFFFF")
        cv.ellipse(540, 1590, 120, 30)
        cv.fill("#FFFFFF")
        for k in range(3):
            cv.ellipse(480 + k * 60, 1572, 32, 26)
            cv.fill(["#FFB347", "#E8476A", "#F7D24A"][k])
    else:
        cv.vgrad("#7DC8FF", "#E8F7FF")
        sun(cv, 880, 400, t)
        c.rectangle(0, 1180, W, 260)
        cv.fill("#5B6AA8")
        for k in range(44):
            cv.ellipse(30 + (k % 15) * 74, 1220 + (k // 15) * 62 - 8 * abs(math.sin(t * 6 + k)), 24, 24)
            cv.fill([PINK, YELLOW, BLUE, ORANGE, "#FFFFFF"][k * 7 % 5], 0.85)
        for k in range(9):
            c.rectangle(k * 135, 1400, 135, 700)
            cv.fill(["#57BE63", "#64CB70"][k % 2])
        cv.ellipse(540, 1660, 190, 50)
        cv.stroke("#FFFFFF", 9, 0.8)


WHO = [[(230, PINK), (560, YELLOW), (850, ORANGE)], [(200, BLUE), (900, PINK), (760, PURPLE)], [(240, ORANGE), (540, BLUE), (850, YELLOW)]]
TXT = ["GO AWAY!", "NOT HERE!", "SHOO!"]


def scene(t):
    cv = Canvas()
    c = cv.c
    n = sum(1 for s in S if t >= s) - 1
    if n < 3:
        u = t - S[n]
        L = (S[n + 1] - S[n])
        mad = 0.62 if n else 0.85
        c.save()
        cm = Cam(540, 1060, 1.05 + 0.03 * u, 0, shake_at(t, [S[n] + mad], 12), t)
        cm.apply(c)
        place_(cv, n, t)
        for k, (x, col) in enumerate(WHO[n]):
            f = dict(mouth="grin", squint=0.6, look=(0.3 * math.sin(t * 3 + k), 0))
            hop = 24 * abs(math.sin(t * 7 + k)) if n != 1 else 0
            if u > mad - 0.3:
                f = dict(mouth="flat", look=((540 - x) / 400, -1), wide=0.5)
            if u > mad:
                f = dict(mouth="o", open_=1.0, look=((540 - x) / 400, -1), brows=1.0)
                hop = 30 * abs(math.sin(t * 15 + k))
            jelly2(cv, x, GY - hop + (40 if n == 2 and k == 1 else 0), 100, col, t + k, wob=0.3, face=f, ground=GY + (40 if n == 2 and k == 1 else 0))
        if n == 2:                                          # ball in play
            bx = 400 + 260 * abs(math.sin(t * 2.6)) if u < mad else 660
            by = 1650 - (150 * abs(math.sin(t * 5.2)) if u < mad else 0)
            cv.ellipse(bx, by, 40, 40)
            cv.fill("#FFFFFF", keep=True)
            cv.stroke("#1C1326", 5)
            for q in range(5):
                a = q * TAU / 5 + t * 5 * (u < mad)
                cv.ellipse(bx + math.cos(a) * 27, by + math.sin(a) * 27, 9, 9)
                cv.fill("#1C1326")
        x = key(u, [(0, 540 if n == 0 else 130), (mad - 0.25, 540), (mad + 0.2, 540), (L, 930 if n % 2 == 0 else 960)])
        y = key(u, [(0, 760), (mad - 0.15, 830), (mad + 0.1, 790), (L, 640)])
        f = dict(mouth="grin", look=(0, 0.6)) if u < mad else dict(mouth="sad", look=(0, 0.7), brows=-0.9, tear=clamp((u - mad) * 2))
        cloud(cv, x, y, 1.15 if u < mad else 1.05 - 0.1 * n, t, f, 0.3 + 0.12 * n, 0.5)
        if u > mad:
            p = back(span(u, mad, mad + 0.15))
            words(cv, TXT[n], 540, 1020, 90 * p + 1, "#FFFFFF")
            words(cv, TXT[n], 536, 1016, 90 * p + 1, "#E2374A")
        c.restore()
    elif t < DES:                                           # alone above the evening
        u = span(t, S[3], DES)
        cv.vgrad("#2B2F6B", "#D9788F")
        for k in range(40):
            cv.ellipse((k * 311) % W, (k * 197) % 900, 3 + k % 3, 3 + k % 3)
            cv.fill("#FFFFFF", 0.4 + 0.5 * abs(math.sin(t * 2 + k)))
        for k in range(8):
            xx = (k * 260 - t * 160) % 2000 - 400
            c.move_to(xx - 260, H)
            c.line_to(xx, 1380 + 90 * (k % 3))
            c.line_to(xx + 260, H)
            cv.fill(["#4A3A78", "#3D3069"][k % 2])
        cloud(cv, 540 + 30 * math.sin(t * 2), 980, 0.82, t, dict(mouth="sad", look=(0, 0.8), squint=0.3, tear=1.0), 0.75, 0.35)
    else:                                                    # the desert
        g = ease(span(t, RAIN + 0.5, BLOOM + 0.6))
        cv.vgrad(mix("#FFB45E", "#86DDF2", g), mix("#FFE9B0", "#F4FFE0", g))
        cam = key(t, [(DES, (540, 1230, 1.35)), (SEE, (540, 1200, 1.25)), (RAIN, (540, 1080, 1.0)), (BLOOM, (540, 1080, 1.0)), (END, (540, 1120, 1.1))])
        c.save()
        Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [BLOOM], 10), t).apply(c)
        sun(cv, 900, 520, t, 80)
        for k in range(-1, 5):
            cv.ellipse(k * 330, 1480, 330, 130)
            cv.fill(mix("#E8A85A", "#8FD67A", g))
        c.rectangle(-600, GY - 40, 2400, 900)
        cv.fill(mix("#F0BE72", "#7CCB6A", g))
        for k in range(12):                                 # cracks close as it rains
            x = -60 + k * 110
            c.move_to(x, GY + 50 + (k * 61) % 260)
            c.rel_line_to(40, 20)
            c.rel_line_to(-10, 34)
            c.rel_line_to(44, 16)
            cv.stroke("#B97A3A", 6, 0.8 * (1 - g))
        if g > 0:                                            # everything flowers
            for k in range(26):
                p = back(clamp(g * 2.2 - (k * 0.377) % 1.1))
                if p <= 0:
                    continue
                x, y = -60 + (k * 173) % 1200, GY + 30 + (k * 97) % 330
                c.move_to(x, y)
                c.line_to(x, y - 62 * p)
                cv.stroke("#3E9A4A", 9)
                for q in range(6):
                    a = q * TAU / 6 + 0.2 * math.sin(t * 2 + k)
                    cv.ellipse(x + math.cos(a) * 19 * p, y - 66 * p + math.sin(a) * 19 * p, 14 * p, 14 * p)
                    cv.fill([PINK, YELLOW, PURPLE, "#FFFFFF", ORANGE][k % 5])
                cv.ellipse(x, y - 66 * p, 11 * p, 11 * p)
                cv.fill("#FFD23F" if k % 5 != 1 else "#FF8A3C")
        if t > RAIN + 0.3:                                   # rainbow
            a = 0.6 * span(t, BLOOM, BLOOM + 0.5)
            for q, col in enumerate(("#FF6F7D", "#FFB347", "#FFE25A", "#7BE08F", "#5FB9F0", "#B98CFF")):
                c.new_sub_path()
                c.arc(540, 1480, 640 - q * 26, math.pi * 1.02, math.pi * 1.98)
                cv.stroke(col, 26, a * 0.75)
        # the sign with the day
        cv.rrect(812, 1310, 18, 200, 6)
        cv.fill("#8A5A35")
        cv.rrect(690, 1220, 262, 130, 14)
        cv.fill("#B98250")
        words(cv, "DAY 100", 821, 1262, 46, "#FFF6DC")
        words(cv, "NO RAIN" if t < RAIN + 0.5 else "RAIN!!!", 821, 1315, 38, "#FFF6DC" if t < RAIN + 0.5 else "#BFF0FF")
        # his one plant
        p = 0.25 + 0.0 * t
        gr = back(span(t, BLOOM - 0.3, BLOOM + 0.25))
        px = 640
        c.move_to(px, GY + 30)
        c.curve_to(px + 20 * (1 - gr), GY - 40 - 110 * gr, px - 10, GY - 60 - 200 * gr, px + 34 * (1 - gr), GY - 40 - 250 * gr + 24 * (1 - gr))
        cv.stroke(mix("#A98A4A", "#3E9A4A", span(t, RAIN + 0.3, BLOOM - 0.3)), 15)
        if gr > 0.02:
            for q in range(9):
                a = q * TAU / 9 + 0.15 * math.sin(t * 2)
                cv.ellipse(px + math.cos(a) * 66 * gr, GY - 300 * gr + math.sin(a) * 66 * gr, 36 * gr, 36 * gr)
                cv.fill("#FF86B8")
            cv.ellipse(px, GY - 300 * gr, 46 * gr, 46 * gr)
            cv.fill("#FFD23F")
        # Mint, dry then happy
        dry = 1 - span(t, RAIN + 0.3, RAIN + 1.1)
        f = dict(mouth="sad", squint=0.5, look=(1, 0.6))
        hop = 0
        if t >= SEE:
            f = dict(mouth="o", wide=1.0, open_=0.5, look=(0.2, -1))
        if t >= SEE + 0.35:
            f = dict(mouth="grin", wide=1.0, look=(0.2, -1))
            hop = 60 * abs(math.sin((t - SEE) * 9))
        if t >= RAIN:
            f = dict(mouth="grin", squint=1.0)
        jelly2(cv, 400, GY + 40 - hop, 112 - 18 * dry, mix(GREEN, "#C9C77A", dry * 0.75), t, squash=1 - 0.16 * dry, wob=0.3, face=f, ground=GY + 40)
        # the cloud arrives
        cx = key(t, [(DES + 0.3, -200), (SEE + 0.1, 380), (RAIN, 500), (END, 520)])
        cy = key(t, [(DES + 0.3, 760), (RAIN, 760), (RAIN + 0.9, 720), (BLOOM + 0.3, 800), (END, 800)])
        f = dict(mouth="sad", look=(0, 0.7), brows=-0.5)
        if t > SEE + 0.3:
            f = dict(mouth="o", wide=1.0, open_=0.3, look=(-0.2, 1))
        if t > RAIN + 0.1:
            f = dict(mouth="grin", squint=0.8, look=(0, 1))
        big = ease(span(t, RAIN, RAIN + 0.6))
        wide = max(big, 0.22)
        if t > RAIN:
            for k in range(70):
                v = (t * 1.9 + k * 0.381) % 1
                x = 540 + ((k * 197) % 1100 - 550) * wide
                cv.ellipse(x, cy + 90 + v * (GY + 60 - cy), 6, 20)
                cv.fill("#5FB9F0", 0.8 * (1 - 0.6 * span(t, BLOOM, BLOOM + 1)))
        cloud(cv, cx, cy, 0.9 + 0.55 * big, t, f, 0.6 - 0.5 * big, 0.4 if t < RAIN else 0)
        if t > SEE + 0.2 and t < RAIN + 0.2:
            pp = back(span(t, SEE + 0.3, SEE + 0.5))
            if pp > 0.05:
                words(cv, "YOU CAME!", 404, 1190, 66 * pp + 1, "#FFFFFF")
                words(cv, "YOU CAME!", 400, 1186, 66 * pp + 1, "#2F8F5B")
        hearts(cv, 430, 1290, BLOOM + 0.2, t, 7, 1.1)
        c.restore()
    for s in S[1:] + [DES]:
        if s - 0.06 <= t < s + 0.1:
            c.rectangle(0, 0, W, H)
            cv.fill("#FFFFFF", 0.55 * (1 - abs(t - s) / 0.1) if abs(t - s) < 0.1 else 0)
    vignette(cv, 0.22)
    headline(cv, t, [(0, "CAN I PLAY TOO?", "#FFFFFF"), (S[1], "MAYBE HERE?", "#FFFFFF"), (S[2], "OR HERE?", "#FFFFFF"), (S[3], "NOBODY WANTS HIM", "#C9C3FF"), (DES, "MEANWHILE...", "#FFFFFF"), (RAIN + 0.1, "SOMEBODY DID", "#8CE8FF"),
                     (BLOOM, "HE WAITED FOR YOU", "#FFD23F")], 88)
    return cv


def sound(path):
    b = new_buf(END)
    tunes = [[72, 76, 79, 76], [71, 74, 79, 74], [72, 77, 81, 77]]
    for n in range(3):
        mad = S[n] + (0.62 if n else 0.85)
        bed(b, S[n], mad - 0.05, tunes[n], 0.12, "mallet", 0.14, [48 + n])
        place(b, tone(300, 0.25, "square", 0.08, 200), mad)
        place(b, tone(390, 0.25, "square", 0.08, 260), mad + 0.02)
        place(b, tone(250, 0.3, "square", 0.08, 170), mad + 0.22)
        place(b, bonk(0.6), mad)
        for k, m in enumerate([67 - n, 64 - n, 60 - n]):
            place(b, tone(note(m), 0.5, "pluck", 0.18), mad + 0.4 + k * 0.18)
    i0, i1 = int(S[3] * SR), int(DES * SR)
    b[i0:i1] += noise(i1 - i0, 60, 3) * np.hanning(i1 - i0) * 0.4
    for k, m in enumerate([69, 67, 64, 60, 57]):
        place(b, tone(note(m), 1.1, "bell", 0.15), S[3] + 0.05 + k * 0.28)
    for k, m in enumerate([57, None, 60, 57]):
        if m:
            place(b, tone(note(m), 0.5, "pluck", 0.15), DES + k * 0.22)
    place(b, tone(500, 0.3, "sine", 0.18, 1100), SEE)
    for k, m in enumerate([72, 76, 79]):
        place(b, tone(note(m), 0.35, "bell", 0.16), SEE + 0.35 + k * 0.12)
    n = int((END - RAIN) * SR)
    b[int(RAIN * SR):int(RAIN * SR) + n] += noise(n, 4, 5) * np.linspace(1, 0.15, n) ** 1.2 * 0.13
    place(b, tone(70, 0.9, "sine", 0.4, 42), RAIN)
    bed(b, RAIN + 0.2, BLOOM, [60, 64, 67, 72, 62, 67, 71, 74], 0.14, "pluck", 0.14, [36, 43])
    place(b, tone(300, 0.5, "sine", 0.15, 900), BLOOM - 0.4)
    place(b, chord([note(60), note(64), note(67), note(72), note(76)], 1.6, "bell", 0.12), BLOOM)
    bed(b, BLOOM + 0.15, END, [72, 76, 79, 84, 83, 79, 77, 74], 0.15, "bell", 0.12, [48, 53, 55, 48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
