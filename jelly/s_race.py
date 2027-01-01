"""RAINDROP RACE: two jellies race down a rainy car window, first to the bottom wins. The orange rival grabs a
fat raindrop and zooms ahead. Mint gets stuck on a dry spot, then surfs a giant drop and catches up. Neck and neck,
he wins by a nose. Then the camera pulls back: the car is in a car wash, and the giant brushes are coming.
Shape: a race between rivals with lead changes, twist from outside."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.0
MINT, RIVAL = "#5FE36A", "#FF9A3C"
TOPY, BOTY = 0, 3400            # glass top and the rubber seal at the bottom (world y)
FIN = 7.6                       # Mint crosses first
WASH = 8.8                      # the pull-back
BRUSH = 9.6                     # brushes hit
META = dict(
    title="Raindrop race: first to the bottom wins 🌧️",
    description="Two jellies, one rainy window, one rule. It's close. Then they find out where the car is parked.",
    tags=["jelly", "race", "rain", "raindrops", "car wash", "twist ending", "funny animation", "shorts"])


def racers(t):
    """world y of Mint and the rival (base of the jelly), their faces"""
    def prog(keys):
        for (t0, y0), (t1, y1) in zip(keys, keys[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / (t1 - t0)
                return lerp(y0, y1, ease(u) if t1 - t0 > 0.6 else u)
        return keys[-1][1]
    m = prog([(0, 300), (1.6, 900), (2.4, 1050), (3.4, 1250), (4.6, 1290), (5.4, 2200), (6.6, 2850), (FIN, BOTY - 20), (99, BOTY - 20)])
    r = prog([(0, 300), (1.6, 880), (2.3, 1500), (3.4, 1750), (4.6, 1900), (5.4, 2300), (6.6, 2870), (FIN + 0.15, BOTY - 40), (99, BOTY - 40)])
    mf = dict(mouth="grin", look=(0, 1), squint=0.3)
    rf = dict(mouth="grin", look=(-1, 0), squint=0.5)
    if 2.3 <= t < 4.6:
        rf = dict(mouth="grin", squint=1.0, look=(-1, -1))          # smug, zooming
        mf = dict(mouth="o", wide=1.0, open_=0.5, look=(1, 1), brows=-0.5)
    if 3.4 <= t < 4.6:
        mf = dict(mouth="flat", look=(0, 1), brows=-0.5, sweat=1.0)  # stuck on a dry spot
    if 4.6 <= t < 6.6:
        mf = dict(mouth="grin", wide=0.6, look=(1, 1), squint=0.2)   # surfing the big drop
        rf = dict(mouth="o", wide=1.0, open_=0.5, look=(-1, -1), brows=-0.5)
    if 6.6 <= t < FIN:
        mf = dict(mouth="flat", look=(0, 1), brows=-0.7, squint=0.5)
        rf = dict(mouth="flat", look=(0, 1), brows=-0.7, squint=0.5)
    if t >= FIN:
        mf = dict(mouth="grin", squint=1.0)
        rf = dict(mouth="sad", look=(-1, 0), brows=-0.5)
    if t >= WASH + 0.3:
        mf = dict(mouth="o", wide=1.0, open_=1.0, look=(1, -0.5), brows=-0.8, sweat=1.0)
        rf = dict(mouth="o", wide=1.0, open_=1.0, look=(1, -0.5), brows=-0.8, sweat=1.0)
    return m, r, mf, rf


def drop(cv, c, x, y, r, a=0.75):
    if r < 1:
        return
    c.save()
    c.translate(x, y)
    c.move_to(0, -r * 1.6)
    c.curve_to(r * 0.9, -r * 0.4, r, r * 0.9, 0, r)
    c.curve_to(-r, r * 0.9, -r * 0.9, -r * 0.4, 0, -r * 1.6)
    c.set_source(cv.rgrad(-r * 0.3, -r * 0.2, r * 1.6, "#FFFFFF", "#9FD8FF", a, a * 0.5))
    c.fill()
    cv.ellipse(-r * 0.3, -r * 0.3, r * 0.22, r * 0.3)
    cv.fill("#FFFFFF", 0.8 * a)
    c.restore()


def brush(cv, c, x, y, t, k):
    c.save()
    c.translate(x, y)
    cv.rrect(-260, -1800, 520, 3600, 200)
    cv.fill("#1E5FD0")
    for q in range(40):                                      # spinning bristles
        yy = -1800 + ((q * 95 + t * 1800 * (1 if k else -1)) % 3600)
        cv.rrect(-300, yy, 600, 40, 20)
        cv.fill(["#3C8CFF", "#63B2FF", "#2A6FE0"][q % 3], 0.9)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    m, r, mf, rf = racers(t)
    MX, RX = 380, 700
    # camera rides down with the leader; pulls back to show the car and the wash
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    spread = abs(m - r)
    z = clamp(1100 / (spread + 900), 0.82, 1.1)
    ride = (540, min(BOTY - 450, (m + r) / 2 - 60), z)
    cam = ride
    if 6.6 <= t < FIN + 0.2:
        cam = (540, min(BOTY - 400, (m + r) / 2 - 60), z + 0.25 * span(t, 6.6, FIN))
    if t >= FIN + 0.2:
        cam = blend((540, BOTY - 400, 1.25), (540, BOTY - 400, 1.25), 1)
    if t >= WASH:
        cam = blend((540, BOTY - 400, 1.25), (540, BOTY - 800, 0.7), (t - WASH) / 0.6)
    shake = 0.0
    if BRUSH <= t < BRUSH + 0.5:
        shake = 18 * (1 - (t - BRUSH) / 0.5)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # behind the glass: night city bokeh in the rain (far layer)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#1C2A4A"))
    g.add_color_stop_rgba(1, *hexc("#2E2240"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.35)
    for k in range(70):
        bx = (k * 211) % 1800 - 400
        by = (k * 157) % 4400 - 500
        rad = 30 + (k * 13) % 70
        col = ["#FFB86B", "#FF6F9A", "#6FC8FF", "#FFE27A"][k % 4]
        c.save()
        c.translate(bx, by)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, rad)
        g.add_color_stop_rgba(0, *hexc(col, 0.5))
        g.add_color_stop_rgba(1, *hexc(col, 0.0))
        c.set_source(g)
        c.arc(0, 0, rad, 0, TAU)
        c.fill()
        c.restore()
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    # the glass: a faint sheen and streaks of rain
    cv.rrect(-40, TOPY - 200, 1160, BOTY + 200, 60)
    cv.fill("#BFE3FF", 0.08)
    for k in range(26):
        sx = (k * 97) % 1100
        sy = (k * 331 + t * 500) % (BOTY + 400) - 200
        c.move_to(sx, sy)
        c.line_to(sx + 6, sy + 180)
        cv.stroke("#DFF2FF", 5, 0.25)
    for k in range(40):                                      # still drops on the glass
        drop(cv, c, (k * 137) % 1080, (k * 263) % BOTY, 10 + (k * 7) % 14, 0.5)
    # the dry spot that stops Mint, and the giant drop he surfs
    if 3.0 < t < 4.8:
        cv.ellipse(MX, 1350, 160, 110)
        cv.fill("#FFFFFF", 0.05)
    if 4.2 < t < 6.7:
        big = ease(span(t, 4.2, 4.6))
        drop(cv, c, MX, m + 30 - 40 * big, 150 * big, 0.6)
    if 2.0 < t < 2.5:                                        # the rival swallows a fat raindrop
        drop(cv, c, RX, 1100, 90 * (1 - span(t, 2.2, 2.45)), 0.7)
    # car frame at the bottom: rubber seal, door, and later the whole car in the wash
    cv.rrect(-400, BOTY, 1900, 80, 30)
    cv.fill("#15131C")
    cv.rrect(-400, BOTY + 80, 1900, 1400, 0)
    g = cairo.LinearGradient(0, BOTY + 80, 0, BOTY + 900)
    g.add_color_stop_rgba(0, *hexc("#E8484A"))
    g.add_color_stop_rgba(1, *hexc("#A52030"))
    c.set_source(g)
    c.fill()
    cv.rrect(760, BOTY + 240, 200, 50, 25)                   # door handle
    cv.fill("#D9D9E3")
    c.move_to(-400, TOPY - 100)                              # window frame
    c.line_to(1500, TOPY - 100)
    cv.stroke("#15131C", 80)
    c.move_to(-60, TOPY - 100)
    c.line_to(-60, BOTY)
    cv.stroke("#15131C", 60)
    c.move_to(1140, TOPY - 100)
    c.line_to(1140, BOTY)
    cv.stroke("#15131C", 60)
    # neon CAR WASH sign above the car, seen in the pull-back
    sa = span(t, WASH, WASH + 0.4)
    c.save()
    c.translate(540, BOTY - 1480 - 200 * (1 - ease(sa)))
    if sa > 0:
        cv.rrect(-520, -140, 1040, 280, 60)
        cv.fill("#15131C", 0.9 * sa)
    cv.stroke("#5FD3FF", 14, 0.9 * span(t, WASH, WASH + 0.4))
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(150)
    xb, yb, w_, h_, _, _ = c.text_extents("CAR WASH")
    c.move_to(-w_ / 2 - xb, -h_ / 2 - yb)
    c.set_source_rgba(*hexc("#7FE0FF", span(t, WASH, WASH + 0.4)))
    c.show_text("CAR WASH")
    c.restore()
    # finish line
    for q in range(12):
        cv.rrect(q * 95, BOTY - 30, 47, 25, 4)
        cv.fill("#FFFFFF" if q % 2 == 0 else "#1C1326", 0.8)
    # racers (shoved around by the brushes at the end)
    mx, rx = MX, RX
    mrot = rrot = 0.0
    if t >= BRUSH:
        u = span(t, BRUSH, BRUSH + 1.2)
        mx = 540 - 200 * math.sin(u * 7)
        rx = 540 + 200 * math.sin(u * 7)
        m = lerp(m, BOTY - 900, eout(u))
        r = lerp(r, BOTY - 1100, eout(u))
        mrot, rrot = u * TAU * 3, -u * TAU * 3
    sq_m = 1 + 0.15 * math.sin(t * 14) if 4.6 <= t < 6.6 else 1.0
    jelly2(cv, rx, r, 130, RIVAL, t + 1, rot=rrot, wob=0.4, face=rf, vel=(0, 900) if 2.3 <= t < 3.4 else (0, 0),
           trail=1.0 if 2.3 <= t < 3.4 else 0.0)
    jelly2(cv, mx, m, 130, MINT, t, squash=sq_m, rot=mrot, wob=0.4, face=mf,
           vel=(0, 900) if 4.6 <= t < 6.6 else (0, 0), trail=1.0 if 4.6 <= t < 6.6 else 0.0)
    if t >= FIN and t < WASH:                                # confetti for the winner
        for q in range(16):
            a = t - FIN
            cx_ = MX + (q - 8) * 50 + 30 * math.sin(a * 4 + q)
            cy_ = BOTY - 500 - 250 * a + 360 * a * a * (0.5 + (q % 3) * 0.2)
            cv.rrect(cx_, cy_, 22, 12, 4)
            cv.fill(["#FFD23F", "#FF6F8A", "#5FD3E8", "#7BE08F"][q % 4])
    # the car wash: brushes roll in from both sides, foam everywhere
    if t >= WASH + 0.3:
        u = ease(span(t, WASH + 0.3, BRUSH))
        brush(cv, c, lerp(-1400, -200, u), BOTY - 900, t, 0)
        brush(cv, c, lerp(2500, 1280, u), BOTY - 900, t, 1)
        for q in range(30):
            fx = (q * 373) % 1500 - 200
            fy = BOTY - 1700 + (q * 587) % 1700
            cv.ellipse(fx, fy, 60 + q % 4 * 20, 50 + q % 3 * 20)
            cv.fill("#FFFFFF", 0.5 * span(t, BRUSH - 0.2, BRUSH + 0.4))
    c.restore()
    vignette(cv, 0.4)
    # HUD
    if t < FIN:
        head_t, col = "FIRST TO THE BOTTOM", "#FFFFFF"
    elif t < WASH:
        head_t, col = "WINNER!", "#FFD23F"
    elif t < BRUSH:
        head_t, col = "...WAIT. CAR WASH?", "#6FC8FF"
    else:
        head_t, col = "ROUND TWO?", "#FFFFFF"
    pop_ = 1.0
    for tt in (FIN, WASH, BRUSH):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(88 * pop_) + 1, fill=col)
    if t < FIN:
        lead_t = "ORANGE LEADS" if r > m + 30 else ("GREEN LEADS" if m > r + 30 else "NECK AND NECK")
        cv.text(lead_t, W / 2, 280, 60, fill=RIVAL if r > m + 30 else (MINT if m > r + 30 else "#FFFFFF"))
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=3, seed=31) * 0.05                              # rain
    for k in range(60):
        place(buf, tone(2000 + (k * 137) % 1500, 0.03, "sine", 0.03), (k * 0.19) % END)   # drips on glass
    e = 60 / 140 / 2
    mel = [67, 71, 74, 71, 69, 72, 76, 72]
    for q in range(int(FIN / e)):
        tt = q * e
        speed = 1.0
        place(buf, tone(note(mel[q % 8] - (0 if tt < 6.6 else -5)), 0.12, "mallet", 0.08), tt)
        if q % 2 == 0:
            place(buf, tone(note(mel[q % 8] - 24), 0.14, "bass", 0.12), tt)
    place(buf, pop(0.5), 2.25)                                             # rival gulps a drop
    place(buf, whoosh(0.6, 0.25), 2.3)
    place(buf, tone(400, 0.6, "sine", 0.1, f_end=260), 3.4)                # stuck: squeak
    place(buf, tone(300, 0.9, "sine", 0.12, f_end=900), 4.4)               # big drop swells
    place(buf, whoosh(0.8, 0.3), 4.6)
    for q in range(8):                                                     # drum roll to the line
        place(buf, tone(180, 0.05, "square", 0.08), 6.6 + q * 0.12)
    place(buf, chord([note(72), note(76), note(79), note(84)], 0.9, "bell", 0.14), FIN)
    place(buf, tone(80, 1.2, "square", 0.1, f_end=60), WASH + 0.3)
    brr = noise(int(2.2 * SR), smooth=2, seed=9) * 0.16
    place(buf, brr, BRUSH - 0.2)
    place(buf, bonk(0.4), BRUSH)
    for q in range(10):
        place(buf, tone(500 + q * 80, 0.07, "sine", 0.06, f_end=800), BRUSH + 0.3 + q * 0.12)   # bubbles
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
