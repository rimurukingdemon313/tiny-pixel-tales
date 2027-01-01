"""WILL ANYONE PICK HIM? A jar of jellies at a candy shop. Tongs pick them one by one, every colour, each one
happy to go. The blue one waves, bounces, smiles wider. Nobody picks him. The counter falls to 1. The lights go
out: CLOSED. He cries. Then a tap on the window: a tiny blue jelly, just like him, squeezes through the mail slot,
hops into the jar and leans on him. "PICKED." Shape: heart, a countdown to being alone, a warm twist."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.4
GY = 1420                 # jar floor
BLUE = "#4FA3FF"
JX, JW, JTOP = 540, 330, 620      # jar centre, half width, top rim
PICK0, PDT = 0.7, 0.52            # pick k starts at PICK0 + k*PDT
OTHERS = [("#FF6F8A", 330, -10), ("#FFD23F", 750, -10), ("#7BE08F", 420, -270), ("#C79BFF", 660, -280),
          ("#FF9F45", 310, -420), ("#5FE3D6", 770, -410), ("#FF86D1", 540, -330), ("#B8F05A", 430, -540),
          ("#FF5F5F", 660, -550), ("#FFC0A0", 545, -660)]
ORDER = [9, 7, 8, 6, 4, 5, 2, 3, 0, 1]      # top ones first
HX, HY = 540, -20                           # the blue one's spot (offset from GY)
ALONE = PICK0 + len(OTHERS) * PDT + 0.2
CLOSED = ALONE + 1.0
TAP = CLOSED + 1.3
IN = TAP + 0.9                              # squeezes through the slot
HOP = IN + 0.9                              # hops into the jar
META = dict(
    title="Will anyone pick him? 💙",
    description="Every jelly in the jar gets picked. One by one. He waits. He waves. He waits some more.",
    tags=["jelly", "candy shop", "cute", "wholesome", "lonely", "friendship", "animation", "shorts"])


def pick_t(i):
    return PICK0 + ORDER.index(i) * PDT


def world_text(c, txt, x, y, size, col):
    c.save()
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    xb, yb, w, h, _, _ = c.text_extents(txt)
    c.move_to(x - w / 2 - xb, y - h / 2 - yb)
    c.set_source_rgba(*hexc(col))
    c.show_text(txt)
    c.restore()


def jar_back(cv, c, dark):
    cv.rrect(JX - JW, JTOP, 2 * JW, GY - JTOP + 30, 60)
    cv.fill("#DFF3FF", 0.18 * (1 - 0.85 * clamp(dark)))
    cv.stroke("#FFFFFF", 6, 0.35)


cv_t = [0.0]


def jar_front(cv, c, dark):
    c.save()
    cv.rrect(JX - JW + 30, JTOP + 60, 60, GY - JTOP - 120, 30)
    cv.fill("#FFFFFF", 0.22 * (1 - 0.6 * dark))
    cv.rrect(JX + JW - 70, JTOP + 100, 24, GY - JTOP - 300, 12)
    cv.fill("#FFFFFF", 0.15 * (1 - 0.6 * dark))
    cv.ellipse(JX, JTOP, JW + 20, 40)
    cv.stroke("#FFFFFF", 10, 0.6)
    cv.rrect(JX - JW - 30, JTOP - 70, 2 * JW + 60, 60, 24)        # lid ring
    cv.fill("#E86A9A", 1 - 0.4 * dark)
    c.restore()
    c.save()                                                       # a price tag hanging off the lid, outside
    c.translate(JX - JW - 20, JTOP - 30)
    c.rotate(-0.25 + 0.04 * math.sin(cv_t[0] * 2))
    c.move_to(0, 0)
    c.line_to(0, 90)
    cv.stroke("#FFFFFF", 4, 0.8)
    cv.rrect(-80, 90, 160, 90, 18)
    cv.fill("#FFF6E0", 1 - 0.5 * dark)
    cv.stroke("#E86A9A", 5, 1 - 0.5 * dark)
    world_text(c, "25¢", 0, 135, 50, "#E86A9A")
    c.restore()


def tongs(cv, c, x, y, grip):
    for s in (-1, 1):
        c.save()
        c.translate(x, y)
        c.rotate(s * (0.18 - 0.14 * grip))
        cv.rrect(-14 + s * 10, -1300, 28, 1250, 14)
        cv.fill("#C9D3DE")
        cv.stroke("#8C99A8", 4)
        cv.rrect(-30 + s * 18, -70, 50, 80, 16)
        cv.fill("#A9B5C3")
        c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    cv_t[0] = t
    dark = ease(span(t, CLOSED, CLOSED + 0.5)) - 0.35 * ease(span(t, HOP, HOP + 0.6))
    # camera
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (JX, GY - 420, 1.15)
    cam = blend(cam, (JX, GY - 300, 1.35), (t - (ALONE - 1.5)) / 1.5)
    if t >= ALONE:
        cam = blend((JX, GY - 300, 1.35), (HX, GY - 200, 1.9), (t - ALONE) / 0.8)
    if t >= TAP:
        cam = blend((HX, GY - 200, 1.9), (JX + 120, GY - 520, 0.85), (t - TAP) / 0.5)
    if t >= HOP:
        cam = blend((JX + 120, GY - 520, 0.85), (HX + 40, GY - 220, 1.7), (t - HOP) / 0.6)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, 0.0, t)
    # room: warm shop by day, blue night after closing
    top = mix("#FFE6C7", "#1B2548", dark)
    bot = mix("#F4BE91", "#0E1430", dark)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc(top))
    g.add_color_stop_rgba(1, *hexc(bot))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.5)
    for k in range(-2, 6):                                          # shelves of candy behind
        y = GY - 1500 + (k % 2) * 380
        cv.rrect(-700 + k * 380, y, 300, 22, 8)
        cv.fill(mix("#B97A4E", "#2A2F55", dark))
        for q in range(3):
            cv.rrect(-680 + k * 380 + q * 95, y - 150, 80, 150, 20)
            cv.fill(["#FF9FC0", "#9FE0FF", "#FFE08A", "#B9F5B0"][(k + q) % 4], 0.8 - 0.5 * dark)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    # shop window and door on the right with the CLOSED sign and the mail slot
    WX = JX + 640
    cv.rrect(WX - 240, GY - 1000, 480, 1000, 30)
    cv.fill(mix("#8CD3FF", "#243A7A", dark))
    cv.stroke(mix("#B97A4E", "#3A3F66", dark), 24)
    flip = ease(span(t, CLOSED, CLOSED + 0.35))
    c.save()
    c.translate(WX, GY - 760)
    c.scale(1, abs(1 - 2 * flip) + 0.02)
    cv.rrect(-150, -55, 300, 110, 20)
    cv.fill("#FFFFFF" if flip < 0.5 else "#FF5F6D")
    world_text(c, "OPEN" if flip < 0.5 else "CLOSED", 0, 0, 58, "#2FA85A" if flip < 0.5 else "#FFFFFF")
    c.restore()
    cv.rrect(WX - 90, GY - 330, 180, 36, 12)                         # mail slot
    cv.fill("#2A2030")
    # counter top
    cv.rrect(-1500, GY + 30, 4200, 1400, 0)
    g = cairo.LinearGradient(0, GY + 30, 0, GY + 700)
    g.add_color_stop_rgba(0, *hexc(mix("#F27FA6", "#3A2A5A", dark)))
    g.add_color_stop_rgba(1, *hexc(mix("#B84C77", "#1E1633", dark)))
    c.set_source(g)
    c.fill()
    jar_back(cv, c, dark)
    # the others: picked one by one
    for i, (col, ox, oy) in enumerate(OTHERS):
        tp = pick_t(i)
        x, y = ox, GY + oy
        if t >= tp:
            u = span(t, tp, tp + 0.45)
            y = lerp(GY + oy, JTOP - 900, ease(u))
            if u >= 1:
                continue
        happy = dict(mouth="grin" if t < tp else "o", squint=0.8 if t < tp else 0.0, open_=0.5,
                     look=((HX - x) / 400, 0.2))
        jelly2(cv, x, y, 78, col, t + i, wob=0.25, face=happy, alpha=0.92)
        if tp - 0.2 <= t < tp + 0.45:
            u = span(t, tp - 0.2, tp)
            tongs(cv, c, x, lerp(JTOP - 500, y - 120, ease(u)) if t < tp else y - 120, ease(u))
    # the blue one
    hx, hy = HX, GY + HY
    face = dict(mouth="grin", look=(0, -1))
    sq, rot = 1.0, 0.0
    for k in range(len(OTHERS)):                                    # waves and bounces at every pick
        tp = PICK0 + k * PDT
        if tp <= t < tp + 0.4:
            u = span(t, tp, tp + 0.4)
            hy -= (110 - 8 * k) * math.sin(u * math.pi)
            sq = 1.1 if u < 0.5 else 0.92
    sad = span(t, PICK0 + 4 * PDT, ALONE)
    if t > PICK0 + 4 * PDT:
        face = dict(mouth="smile" if sad < 0.5 else "flat", look=(0, -1), brows=-0.5 * sad)
    if t >= ALONE:
        face = dict(mouth="sad", look=(0, 0.3), brows=-0.7)
    if t >= CLOSED:
        face = dict(mouth="sad", look=(0.3, 0.6), brows=-0.8, tear=ease(span(t, CLOSED + 0.3, CLOSED + 1.0)))
    if t >= TAP:
        face = dict(mouth="o", wide=1.0, open_=0.5, look=(1, 0))
    if t >= HOP + 0.4:
        face = dict(mouth="grin", squint=1.0, look=(1, 0))
        sq = 1 + 0.08 * math.sin(t * 16) * math.exp(-(t - HOP - 0.4) * 2)
    if t >= HOP:                                                    # a warm glow wraps the two of them
        gl = ease(span(t, HOP, HOP + 0.8))
        c.save()
        c.translate(hx + 60, hy - 100)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 520)
        g.add_color_stop_rgba(0, 1, 0.82, 0.55, 0.55 * gl)
        g.add_color_stop_rgba(1, 1, 0.82, 0.55, 0.0)
        c.set_source(g)
        c.arc(0, 0, 520, 0, TAU)
        c.fill()
        c.restore()
    jelly2(cv, hx, hy, 118, BLUE, t, squash=sq, rot=rot, wob=0.3, face=face, ground=GY + HY, alpha=0.92)
    # the tiny blue visitor: at the window, through the slot, across the counter, into the jar
    if t >= TAP - 0.3:
        vx, vy, vs, vsq = WX + 40, GY - 480, 62, 1.0
        vface = dict(mouth="smile", look=(-1, 0), squint=0.3)
        if t >= IN:
            u = span(t, IN, IN + 0.5)
            vx, vy = WX, GY - 312
            vsq = 1 - 0.7 * math.sin(u * math.pi)                   # squish through the slot
            if t >= IN + 0.5:
                v = span(t, IN + 0.5, HOP)
                vx = lerp(WX - 60, HX + 240, v)
                vy = GY + 20 - 140 * abs(math.sin(v * math.pi * 2))
                vsq = 1.0
        if t >= HOP:
            v = span(t, HOP, HOP + 0.4)
            vx = lerp(HX + 240, HX + 140, v)
            vy = lerp(GY + 20, GY + HY + 10, v) - 260 * math.sin(v * math.pi)
            vface = dict(mouth="grin", squint=1.0, look=(-1, 0))
        jelly2(cv, vx, vy, vs, BLUE, t + 3, squash=vsq, wob=0.35, face=vface, alpha=0.95)
        if TAP <= t < TAP + 0.5:                                    # knock knock
            for q in range(2):
                a = span(t, TAP + q * 0.2, TAP + q * 0.2 + 0.25)
                if 0 < a < 1:
                    cv.ellipse(vx - 90, vy - 60, 30 + 40 * a, 30 + 40 * a)
                    cv.stroke("#FFFFFF", 5, 1 - a)
    jar_front(cv, c, dark)
    if t >= HOP + 0.5:                                              # little hearts
        for q in range(5):
            a = (t - HOP - 0.5 - q * 0.25)
            if a > 0:
                x = HX + 60 + 40 * math.sin(q * 2 + a * 3)
                y = GY + HY - 280 - a * 220
                c.save()
                c.translate(x, y)
                c.scale(0.5 + 0.1 * q, 0.5 + 0.1 * q)
                c.move_to(0, 30)
                c.curve_to(-60, -10, -30, -60, 0, -30)
                c.curve_to(30, -60, 60, -10, 0, 30)
                cv.fill("#FF6F9A", max(0, 1 - a / 1.5))
                c.restore()
    c.restore()
    vignette(cv, 0.35 + 0.2 * dark)
    # HUD
    left = len(OTHERS) + 1 - sum(1 for i in range(len(OTHERS)) if t >= pick_t(i) + 0.3)
    if t < ALONE:
        head_t, col = "WILL ANYONE PICK HIM?", "#FFFFFF"
    elif t < CLOSED:
        head_t, col = "...JUST HIM.", "#9FD0FF"
    elif t < TAP:
        head_t, col = "CLOSED.", "#FF8A95"
    elif t < HOP + 0.4:
        head_t, col = "KNOCK KNOCK?", "#FFFFFF"
    else:
        head_t, col = "PICKED. 💙", "#9FD0FF"
    pop_ = 1.0
    for tt in (ALONE, CLOSED, TAP, HOP + 0.4):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t.replace(" 💙", ""), W / 2, 170, int(84 * pop_) + 1, fill=col)
    if t < CLOSED:
        cv.text(f"{left} LEFT", W / 2, 285, 76, fill="#FFD23F" if left > 1 else "#FF8A95")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    # a gentle music box tune that slows and thins as the jar empties (original)
    mel = [72, 76, 79, 76, 77, 74, 71, 74, 72, 76, 79, 81, 79, 77, 76, 74]
    tt, gap = 0.2, 0.26
    q = 0
    while tt < CLOSED:
        vol = 0.11 * (1 - 0.6 * span(tt, PICK0, ALONE))
        place(buf, tone(note(mel[q % 16]), 0.4, "bell", vol), tt)
        if q % 2 == 0 and tt < ALONE:
            place(buf, tone(note(mel[q % 16] - 24), 0.3, "bass", 0.08), tt)
        tt += gap
        gap = min(0.55, gap * 1.035)
        q += 1
    for k in range(len(OTHERS)):
        tp = PICK0 + k * PDT
        place(buf, tone(1400, 0.05, "square", 0.05), tp - 0.05)          # tong click
        place(buf, tone(note(79 + (k % 5) * 2), 0.18, "mallet", 0.12), tp + 0.1)   # happy pick
        place(buf, boing(0.07), tp)
    place(buf, tone(300, 0.6, "sine", 0.1, f_end=200), ALONE)
    place(buf, tone(700, 0.08, "square", 0.08), CLOSED)                   # sign flip
    place(buf, tone(500, 0.08, "square", 0.06), CLOSED + 0.15)
    place(buf, tone(110, 1.2, "sine", 0.1), CLOSED + 0.2)
    for q in range(2):
        place(buf, tone(220, 0.06, "square", 0.18, f_end=160), TAP + q * 0.2)   # knock
    place(buf, tone(900, 0.4, "sine", 0.1, f_end=300), IN + 0.1)         # squish
    place(buf, pop(0.4), IN + 0.45)
    place(buf, boing(0.2), HOP)
    place(buf, chord([note(72), note(76), note(79), note(84)], 1.6, "bell", 0.12), HOP + 0.4)
    warm = [76, 79, 84, 83, 79, 81]
    for q in range(6):
        place(buf, tone(note(warm[q]), 0.35, "mallet", 0.1), HOP + 0.6 + q * 0.28)
    save_wav(path, buf)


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
