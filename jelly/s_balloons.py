"""FIVE BALLOONS: Mint floats over the desert hanging from five balloons, counted at the top. A cactus pops one,
a bird pecks one, a gust smacks two together, and the last one slowly squeals flat, zipping him around. He drops
out of the sky... right into the middle of a birthday cake at a party. Candles, confetti, he's the topper.
Shape: a countdown descent, twist landing."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 10.6
GY = 1700
MINT = "#5FE36A"
POPS = [1.6, 3.2, 4.6, 4.85]          # cactus, bird, wind x2
LAST = 6.2                            # the last one deflates
FALL = 7.4
LAND = 8.1
CAKE_X = 4300
BCOL = ["#FF5F6D", "#FFD23F", "#5FD3E8", "#C79BFF", "#FF9A3C"]
OFFS = [(-130, -620), (0, -700), (130, -620), (-70, -520), (70, -520)]
POP_ORDER = [0, 2, 3, 4]             # which balloon each pop removes; 1 (top) is the last
META = dict(
    title="5 balloons, 1 jelly, 0 plan 🎈",
    description="He floats over the desert on five balloons. The desert has other plans. Count down with him.",
    tags=["jelly", "balloons", "desert", "flying", "countdown", "birthday", "twist ending", "funny animation", "shorts"])


def path(t):
    """Mint's world position (base of the jelly)"""
    x = 300 + 420 * t
    y = GY - 900 + 60 * math.sin(t * 2.2)
    y += 70 * sum(1 for p in POPS if t >= p)          # sinks a little with every pop
    rot = 0.08 * math.sin(t * 3)
    if LAST <= t < FALL:                              # zips around as the last balloon squeals
        u = span(t, LAST, FALL)
        x += 180 * math.sin(u * 14)
        y += 120 * math.cos(u * 11)
        rot = 0.5 * math.sin(u * 14)
    if t >= FALL:
        u = span(t, FALL, LAND)
        x0 = 300 + 420 * FALL
        x = lerp(x0, CAKE_X, u)
        y = lerp(GY - 900 + 280, GY - 420, u * u)
        rot = u * TAU
    if t >= LAND:
        x, y, rot = CAKE_X, GY - 420, 0.0
    return x, y, rot


def balloon(cv, c, x, y, col, r=100, squish=1.0):
    c.save()
    c.translate(x, y)
    c.scale(squish, 1 / max(0.3, squish) if squish < 1 else 1)
    c.move_to(0, r * 1.15)
    c.curve_to(-r * 1.1, r * 0.6, -r * 0.95, -r * 1.1, 0, -r * 1.1)
    c.curve_to(r * 0.95, -r * 1.1, r * 1.1, r * 0.6, 0, r * 1.15)
    c.set_source(cv.rgrad(-r * 0.35, -r * 0.45, r * 1.6, mix(col, "#FFFFFF", 0.55), col, 1, 1))
    c.fill()
    cv.ellipse(-r * 0.4, -r * 0.45, r * 0.18, r * 0.28)
    cv.fill("#FFFFFF", 0.7)
    c.move_to(-12, r * 1.15)
    c.line_to(12, r * 1.15)
    c.line_to(0, r * 1.3)
    c.close_path()
    cv.fill(col)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    x, y, rot = path(t)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (x + 60, y - 330, 1.0)
    if t >= FALL:
        cam = blend((300 + 420 * FALL + 60, GY - 900 + 280 - 330, 1.0), (CAKE_X, GY - 600, 1.0), (t - FALL) / 0.7)
    if t >= LAND:
        cam = blend((CAKE_X, GY - 600, 1.0), (CAKE_X + 40, GY - 560, 1.2), (t - LAND) / 0.5)
    shake = 0.0
    for th, amp in [(p, 12) for p in POPS] + [(LAND, 30)]:
        if th <= t < th + 0.25:
            shake = max(shake, amp * (1 - (t - th) / 0.25))
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # desert sky
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#5FB8F2"))
    g.add_color_stop_rgba(1, *hexc("#FFD9A0"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.15)
    cv.ellipse(1600, GY - 2200, 180, 180)
    cv.fill("#FFF1A6")
    c.restore()
    c.save()
    cm.apply(c, 0.4)                                  # far mesas
    for k in range(-2, 20):
        mx_ = -600 + k * 520
        h_ = 380 + (k * 97) % 260
        cv.rrect(mx_, GY - h_, 420, h_ + 400, 30)
        cv.fill("#E0925A", 0.8)
        cv.rrect(mx_ - 30, GY - h_, 480, 40, 20)
        cv.fill("#C9784A", 0.8)
    c.restore()
    c.save()
    cm.apply(c, 0.7)                                  # soft clouds
    for k in range(14):
        cx_ = -200 + k * 480
        cy_ = GY - 1800 + (k * 131) % 500
        for q in range(3):
            cv.ellipse(cx_ + q * 90, cy_ - (q % 2) * 40, 110, 70)
            cv.fill("#FFFFFF", 0.75)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    cv.rrect(-2000, GY, 9000, 1400, 0)               # sand
    g = cairo.LinearGradient(0, GY, 0, GY + 600)
    g.add_color_stop_rgba(0, *hexc("#F7C98A"))
    g.add_color_stop_rgba(1, *hexc("#E0A062"))
    c.set_source(g)
    c.fill()
    for k in range(40):
        c.move_to(-1000 + k * 180, GY + 40 + (k % 3) * 60)
        c.curve_to(-940 + k * 180, GY + 20 + (k % 3) * 60, -880 + k * 180, GY + 60 + (k % 3) * 60, -820 + k * 180, GY + 40 + (k % 3) * 60)
        cv.stroke("#E0A062", 5, 0.6)
    # the tall cactus that pops balloon 1
    kx = 300 + 420 * POPS[0] - 120
    cv.rrect(kx - 70, GY - 1500, 140, 1500, 70)
    cv.fill("#3FAF5A")
    for sd, hy in ((-1, 900), (1, 700)):
        cv.rrect(kx + sd * 70 - (140 if sd < 0 else 0), GY - hy, 140, 60, 30)
        cv.fill("#3FAF5A")
        cv.rrect(kx + sd * 180 - 40, GY - hy - 300, 80, 360, 40)
        cv.fill("#3FAF5A")
    for q in range(20):
        sy_ = GY - 1480 + q * 70
        c.move_to(kx + (70 if q % 2 else -70), sy_)
        c.line_to(kx + (100 if q % 2 else -100), sy_ - 14)
        cv.stroke("#FFFFFF", 4)
    # the party at the end: a tent, kids' hands, a big cake
    tx = CAKE_X
    c.move_to(tx - 900, GY)
    c.line_to(tx - 700, GY - 1100)
    c.line_to(tx + 700, GY - 1100)
    c.line_to(tx + 900, GY)
    c.close_path()
    cv.fill("#FFFFFF", 0.0)
    for k in range(8):                               # bunting
        bx_ = tx - 700 + k * 200
        c.move_to(bx_, GY - 1100)
        c.line_to(bx_ + 100, GY - 1100)
        c.line_to(bx_ + 50, GY - 980)
        c.close_path()
        cv.fill(BCOL[k % 5])
    c.move_to(tx - 800, GY - 1100)
    c.line_to(tx + 800, GY - 1100)
    cv.stroke("#8A5A36", 8)
    cv.rrect(tx - 600, GY - 160, 1200, 160, 20)      # table
    cv.fill("#FF86B8")
    cv.rrect(tx - 300, GY - 420, 600, 260, 60)       # cake
    c.set_source(cv.rgrad(tx - 100, GY - 360, 600, "#FFF3E0", "#F7C9A8", 1, 1))
    c.fill()
    cv.rrect(tx - 300, GY - 440, 600, 80, 40)
    cv.fill("#FF6F9A")
    for q in range(5):                               # candles
        cx_ = tx - 220 + q * 110
        cv.rrect(cx_ - 12, GY - 560, 24, 120, 8)
        cv.fill(BCOL[q])
        lit = t >= LAND + 0.3
        if lit:
            cv.ellipse(cx_, GY - 590 + 4 * math.sin(t * 20 + q), 14, 24)
            cv.fill("#FFD23F")
    if t >= LAND:                                    # kids' hands clapping at the sides
        for sd in (-1, 1):
            clap = math.sin(t * 16) * 30
            cv.ellipse(tx + sd * 700 + clap * sd, GY - 500, 80, 100)
            cv.fill("#F5C6A5")
            cv.ellipse(tx + sd * 820 - clap * sd, GY - 480, 80, 100)
            cv.fill("#E8B08A")
    # balloons and strings
    alive = [i for i in range(5) if not any(t >= POPS[k] and POP_ORDER[k] == i for k in range(len(POPS)))]
    for i in alive:
        ox, oy = OFFS[i]
        bx_ = x + ox + 20 * math.sin(t * 2 + i)
        by_ = y + oy + 15 * math.cos(t * 2.3 + i)
        squish = 1.0
        if i == 1 and t >= LAST:                      # last one: squeals flat, then gone
            squish = 1 - 0.8 * span(t, LAST, FALL)
            if t >= FALL:
                continue
        c.move_to(x, y - 200)
        c.curve_to(x + ox * 0.3, y - 300, bx_, by_ + 200, bx_, by_ + 120)
        cv.stroke("#FFFFFF", 4, 0.9)
        balloon(cv, c, bx_, by_, BCOL[i], 100, squish)
        if i == 1 and LAST <= t < FALL:               # air jet
            for q in range(4):
                a = ((t * 6 + q * 0.25) % 1)
                cv.ellipse(bx_ - 60 - 80 * a, by_ + 110 + 40 * a, 16 + 20 * a, 12 + 10 * a)
                cv.fill("#FFFFFF", 0.6 * (1 - a))
    # pop bursts
    for k, tp in enumerate(POPS):
        a = span(t, tp, tp + 0.3)
        if 0 < a < 1:
            ox, oy = OFFS[POP_ORDER[k]]
            px_, py_ = path(tp)[0] + ox, path(tp)[1] + oy
            for q in range(10):
                ang = q * TAU / 10
                cv.rrect(px_ + 140 * a * math.cos(ang) - 10, py_ + 140 * a * math.sin(ang) - 6, 20, 12, 4)
                cv.fill(BCOL[POP_ORDER[k]], 1 - a)
    # the bird
    if POPS[1] - 0.8 < t < POPS[1] + 0.8:
        u = span(t, POPS[1] - 0.8, POPS[1] + 0.8)
        ox, oy = OFFS[POP_ORDER[1]]
        bx_ = lerp(x + 700, x - 600, u)
        by_ = y + oy - 60 + 60 * math.sin(u * 8)
        cv.ellipse(bx_, by_, 60, 38)
        cv.fill("#2A2D3E")
        cv.ellipse(bx_ - 50, by_ - 20, 30, 28)
        cv.fill("#2A2D3E")
        c.move_to(bx_ - 80, by_ - 20)
        c.line_to(bx_ - 120, by_ - 10)
        c.line_to(bx_ - 80, by_ - 6)
        cv.fill("#FFB23F")
        for sd in (-1, 1):
            c.move_to(bx_, by_)
            c.line_to(bx_ + 40, by_ - 80 * sd * math.sin(t * 30))
            cv.stroke("#2A2D3E", 12)
    # wind gust lines
    if POPS[2] - 0.6 < t < POPS[3] + 0.3:
        for q in range(6):
            a = span(t, POPS[2] - 0.6 + q * 0.06, POPS[3] + 0.3)
            wx = x - 700 + 1400 * a
            wy = y - 700 + q * 90
            c.move_to(wx, wy)
            c.curve_to(wx + 100, wy - 30, wx + 200, wy + 30, wx + 300, wy)
            cv.stroke("#FFFFFF", 8, 0.7 * (1 - a))
    # Mint
    face = dict(mouth="grin", look=(1, -0.5), squint=0.3)
    n_left = len(alive) - (1 if t >= FALL else 0)
    if n_left <= 3:
        face = dict(mouth="o", wide=0.6, open_=0.3, look=(0, -1), brows=-0.5)
    if n_left <= 1:
        face = dict(mouth="o", wide=0.8, open_=0.5, look=(0, -1), brows=-0.7, sweat=1.0)
    if t >= FALL:
        face = dict(mouth="o", wide=1.0, open_=1.0, look=(0, 1), brows=-0.8, sweat=1.0)
    sq = 1.0
    if t >= LAND:
        w = t - LAND
        sq = 1 - 0.45 * math.exp(-w * 4) * abs(math.cos(w * 9))
        face = dict(mouth="o", wide=0.8, open_=0.4, look=(0, 0)) if w < 0.6 else dict(mouth="grin", squint=1.0)
    jelly2(cv, x, y, 110, MINT, t, squash=sq, rot=rot, wob=0.3, face=face, vel=(300, 1200) if FALL <= t < LAND else (0, 0),
           trail=1.0 if FALL <= t < LAND else 0.0)
    droplets(cv, CAKE_X, GY - 430, "#FFF3E0", LAND, t, n=14, r=22, seed=81)
    if t >= LAND:                                    # confetti
        a = t - LAND
        for q in range(36):
            cx_ = CAKE_X + (q - 18) * 45 + 30 * math.sin(a * 3 + q)
            cy_ = GY - 1500 + ((q * 113 + a * 800) % 1300)
            c.save()
            c.translate(cx_, cy_)
            c.rotate(a * 5 + q)
            cv.rrect(-14, -8, 28, 16, 4)
            cv.fill(BCOL[q % 5])
            c.restore()
    c.restore()
    vignette(cv, 0.25)
    left = n_left
    if t < FALL:
        head_t, col = "BALLOONS LEFT", "#FFFFFF"
    elif t < LAND:
        head_t, col = "UH OH", "#FF6F59"
    else:
        head_t, col = "HAPPY BIRTHDAY?!", "#FFD23F"
    pop_ = 1.0
    for tt in POPS + [FALL, LAND]:
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(90 * pop_) + 1, fill=col)
    if t < FALL:
        cv.text(str(left), W / 2, 310, 130, fill="#FF6F59" if left <= 1 else "#FFFFFF")
    return cv


def sound(path_):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=500, seed=17) * 0.03                           # wind
    e = 60 / 116 / 2
    mel = [67, 72, 76, 72, 74, 71, 67, 71]
    for q in range(int(FALL / e)):
        place(buf, tone(note(mel[q % 8]), 0.16, "mallet", 0.08), q * e)
        if q % 2 == 0:
            place(buf, tone(note(mel[q % 8] - 24), 0.2, "bass", 0.1), q * e)
    for tp in POPS:
        place(buf, pop(0.6), tp)
        place(buf, tone(note(84), 0.1, "square", 0.05), tp + 0.05)
    for q in range(4):
        place(buf, tone(2400 + q * 300, 0.06, "sine", 0.06), POPS[1] - 0.6 + q * 0.12)   # bird
    place(buf, whoosh(0.8, 0.3), POPS[2] - 0.5)
    place(buf, tone(900, 1.2, "square", 0.06, f_end=200), LAST)            # deflating squeal
    place(buf, whoosh(0.7, 0.3), FALL)
    place(buf, tone(700, 0.7, "sine", 0.12, f_end=150), FALL)
    place(buf, bonk(0.5), LAND)
    place(buf, pop(0.6), LAND)
    hb = [60, 60, 62, 60, 65, 64]                                          # a generic 'ta-da' party tune (original)
    for q, nn in enumerate([72, 76, 79, 84, 79, 84]):
        place(buf, tone(note(nn), 0.2, "square", 0.08), LAND + 0.3 + q * 0.18)
    place(buf, noise(int(1.5 * SR), smooth=3, seed=8) * 0.06, LAND + 0.2)  # cheering crowd noise
    save_wav(path_, buf)


if __name__ == "__main__":
    out = sys.argv[1]
    t0 = time.time()
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]:
            scene(float(tt)).image().save(f"{out}_{tt}.png")
        print("stills", round(time.time() - t0, 1))
    else:
        sound(out + ".wav")
        render(scene, END, out + ".mp4", out + ".wav")
        print("render seconds", round(time.time() - t0, 1))
