"""PUDDLE FRIEND: after the rain, Mint finds a friend in a puddle: his reflection. He waves, it waves. He hops,
it hops. Then the sun comes out and the puddle starts to shrink. He tries to shade it, to fill it with a bottle
cap of water. It dries to a dot. He sits down, sad. Thunder: the rain is back, the puddle grows, his friend
returns... and a second reflection appears beside his: a pink jelly under an umbrella, a real friend, standing
next to him. Shape: heart, a shrinking meter, a warm twist."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 11.6
GY = 1250                  # street level (puddle surface)
MINT, PINK = "#5FE36A", "#FF86B8"
SUN = 3.6
DRY = 6.4
RAIN = 7.4
FRIEND = 8.6
META = dict(
    title="His only friend was a puddle 💧",
    description="After the rain, Mint finds a friend in a puddle. Then the sun comes out.",
    tags=["jelly", "puddle", "rain", "reflection", "friendship", "wholesome", "cute", "animation", "shorts"])


def puddle_size(t):
    s = 1.0 - 0.95 * ease(span(t, SUN, DRY))
    s += 0.95 * ease(span(t, RAIN, RAIN + 1.0))
    return clamp(s, 0.05, 1.0)


def mint(t):
    x, h, sq, rot = 540, 0.0, 1.0, 0.0
    face = dict(mouth="grin", look=(0, 1), squint=0.3)
    if t < SUN:
        if 0.8 < t < 1.6:                              # waves
            rot = 0.2 * math.sin((t - 0.8) * 14)
        if 1.8 < t < 2.6:                              # hops
            u = span(t, 1.8, 2.6)
            h = 220 * abs(math.sin(u * TAU))
            sq = 1.1 if h > 30 else 0.9
        if 2.8 < t < SUN:
            face = dict(mouth="grin", squint=1.0)
    if SUN <= t < DRY:
        face = dict(mouth="o", wide=0.8, open_=0.4, look=(0, 1), brows=-0.6, sweat=1.0)
        x = 540 + 60 * math.sin((t - SUN) * 4)
    if DRY <= t < RAIN:
        face = dict(mouth="sad", look=(0, 1), brows=-0.8, tear=ease(span(t, DRY + 0.2, DRY + 0.7)))
        sq = 0.88
    if t >= RAIN:
        face = dict(mouth="o", wide=0.8, open_=0.4, look=(0, -1))
    if t >= RAIN + 0.8:
        face = dict(mouth="grin", squint=0.5, look=(0, 1))
    if t >= FRIEND + 0.5:
        face = dict(mouth="o", wide=1.0, open_=0.5, look=(1, 0))
    if t >= FRIEND + 1.2:
        face = dict(mouth="grin", squint=1.0)
    return x, h, sq, rot, face


def scene(t):
    cv = Canvas()
    c = cv.c
    x, h, sq, rot, face = mint(t)
    ps = puddle_size(t)
    sun = ease(span(t, SUN - 0.3, SUN + 0.3)) * (1 - ease(span(t, RAIN - 0.3, RAIN + 0.2)))
    rain = 1 - ease(span(t, 0, 0.6)) if t < SUN else ease(span(t, RAIN - 0.2, RAIN + 0.3))
    fx = lerp(1300, 760, ease(span(t, FRIEND, FRIEND + 0.8)))
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (560, GY + 20, 1.55)
    if DRY - 0.4 <= t < RAIN:
        cam = blend(cam, (540, GY - 20, 1.9), (t - DRY + 0.4) / 0.5)
    if t >= RAIN:
        cam = blend((540, GY - 20, 1.9), (650, GY + 20, 1.5), (t - RAIN) / 0.6)
    shake = 0.0
    if RAIN - 0.2 <= t < RAIN + 0.3:
        shake = 16 * (1 - (t - RAIN + 0.2) / 0.5)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # sky: grey rain, then sunny, then rain again
    top = mix("#7D8AA8", "#6FC0F2", sun)
    bot = mix("#B8C2D6", "#DDF3FF", sun)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc(top))
    g.add_color_stop_rgba(1, *hexc(bot))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.5)
    if sun > 0:
        cv.ellipse(1100, GY - 1500, 150, 150)
        cv.fill("#FFE27A", sun)
        sunbeams(cv, 1100, GY - 1500, "#FFF3B0", 0.15 * sun, n=6, spread=1.2, t=t)
    for k in range(-2, 9):                           # houses across the street
        hx = -500 + k * 300
        hh = 500 + (k * 83) % 300
        cv.rrect(hx, GY - 250 - hh, 260, hh, 12)
        cv.fill(mix(["#E8A0A0", "#A0C8E8", "#F2D08A", "#B8E0A8"][k % 4], "#8A90A8", 0.4 * (1 - sun)))
        for q in range(2):
            cv.rrect(hx + 40 + q * 110, GY - 150 - hh + 60, 70, 90, 8)
            cv.fill("#FFF3D0", 0.8)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    # pavement
    cv.rrect(-2000, GY, 6000, 1400, 0)
    cv.fill(mix("#7A8096", "#A8AEBE", sun))
    for k in range(-10, 20):
        c.move_to(k * 220, GY)
        c.line_to(k * 220 - 160, GY + 900)
        cv.stroke("#5A6078", 4, 0.4)
    cv.rrect(-2000, GY - 40, 6000, 40, 0)            # curb
    cv.fill("#C9CED8")
    # the puddle: an ellipse that mirrors everything above it
    pw, ph = 420 * ps, 120 * ps
    dry = ps < 0.12                                 # just a damp spot, no reflection in it
    c.save()
    cv.ellipse(600, GY + 140, pw, ph)
    c.clip()
    g = cairo.LinearGradient(0, GY + 20, 0, GY + 260)
    g.add_color_stop_rgba(0, *hexc(mix("#8FA0C0", "#8FD3FF", sun)))
    g.add_color_stop_rgba(1, *hexc(mix("#5A6A8A", "#5FB0E0", sun)))
    c.set_source(g)
    c.paint()
    # reflections: flipped jellies
    c.save()
    c.translate(0, 2 * (GY + 60))
    c.scale(1, -1)
    if not dry:
        jelly2(cv, x, GY + 60 - h, 120, MINT, t + 0.3, squash=sq, rot=-rot, wob=0.35, face=face, alpha=0.6)
    if t >= FRIEND:
        jelly2(cv, fx, GY + 60, 110, PINK, t + 2, wob=0.3, face=dict(mouth="grin", squint=0.6, look=(-1, 0)), alpha=0.6)
    c.restore()
    for q in range(6):                                # ripples
        a = ((t * 0.9 + q * 0.37) % 1)
        rx = 480 + (q * 71) % 260
        cv.ellipse(rx, GY + 120 + (q % 3) * 30, 30 + 80 * a, 8 + 20 * a)
        cv.stroke("#FFFFFF", 4, 0.5 * (1 - a) * (0.3 + rain))
    c.restore()
    # Mint standing at the puddle's edge (behind it, on the curb side)
    jelly2(cv, x, GY + 40 - h, 120, MINT, t, squash=sq, rot=rot, wob=0.35, face=face, ground=GY + 40)
    if SUN + 0.6 <= t < DRY:                         # a leaf umbrella to shade the puddle
        c.save()
        c.translate(x + 150, GY - 200)
        c.rotate(0.4)
        cv.ellipse(0, 0, 160, 60)
        cv.fill("#3FAF5A")
        c.move_to(-150, 0)
        c.line_to(150, 0)
        cv.stroke("#2A8A44", 6)
        c.restore()
    # the friend under an umbrella
    if t >= FRIEND:
        jelly2(cv, fx, GY + 40, 110, PINK, t + 2, wob=0.3, face=dict(mouth="grin", squint=0.6, look=(-1, 0)), ground=GY + 40)
        c.save()
        c.translate(fx + 20, GY - 300)
        c.move_to(95, -20)
        c.line_to(95, 270)
        cv.stroke("#2A2D3E", 8)
        c.move_to(-200, 0)
        c.curve_to(-200, -170, 200, -170, 200, 0)
        c.close_path()
        cv.fill("#FFD23F")
        c.restore()
    # rain
    if rain > 0:
        for k in range(90):
            rx = (k * 97 + t * 180) % 1800 - 300
            ry = (k * 211 + t * 2200) % 2400 + GY - 2300
            c.move_to(rx, ry)
            c.line_to(rx - 10, ry + 60)
            cv.stroke("#DFEBFF", 4, 0.7 * rain)
    if t >= FRIEND + 1.2:                            # hearts
        for q in range(4):
            a = t - FRIEND - 1.2 - q * 0.3
            if a > 0:
                c.save()
                c.translate(650 + 30 * math.sin(a * 3 + q), GY - 350 - a * 200)
                c.scale(0.5, 0.5)
                c.move_to(0, 30)
                c.curve_to(-60, -10, -30, -60, 0, -30)
                c.curve_to(30, -60, 60, -10, 0, 30)
                cv.fill("#FF6F9A", max(0, 1 - a / 1.6))
                c.restore()
    c.restore()
    vignette(cv, 0.3)
    if t < SUN:
        head_t, col = "HIS NEW FRIEND", "#FFFFFF"
    elif t < DRY:
        head_t, col = "NO NO NO...", "#FF8A95"
    elif t < RAIN:
        head_t, col = "GONE.", "#9FD0FF"
    elif t < FRIEND + 1.2:
        head_t, col = "RAIN!", "#FFFFFF"
    else:
        head_t, col = "TWO FRIENDS", "#FFD23F"
    pop_ = 1.0
    for tt in (SUN, DRY, RAIN, FRIEND + 1.2):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(92 * pop_) + 1, fill=col)
    # puddle meter
    cv.text("PUDDLE " + "■" * int(round(ps * 5)) + "□" * (5 - int(round(ps * 5))), W / 2, 285, 60,
            fill="#9FD0FF" if ps > 0.4 else "#FF8A95")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    r = noise(n, smooth=3, seed=44) * 0.05
    env_ = np.ones(n)
    for i, tt in enumerate(np.arange(n) / SR):
        pass
    tt = np.arange(n) / SR
    env_ = np.clip(1 - tt / 0.6, 0, 1) + np.clip((tt - RAIN) / 0.4, 0, 1)
    buf += r * np.clip(env_, 0, 1)
    mel = [72, 76, 74, 79, 76, 72, 74, 71]
    for q in range(int(SUN / 0.3)):
        place(buf, tone(note(mel[q % 8]), 0.3, "bell", 0.08), 0.2 + q * 0.3)
    for q in range(4):                                                   # splashy hops
        place(buf, tone(500, 0.08, "sine", 0.08, f_end=900), 1.8 + q * 0.2)
    for q in range(8):                                                   # worried ticking as it dries
        place(buf, tone(note(64 - q % 2), 0.25, "bell", 0.07), SUN + q * 0.35)
    sad = [67, 64, 62, 60]
    for q in range(4):
        place(buf, tone(note(sad[q]), 0.5, "bell", 0.07), DRY + q * 0.25)
    place(buf, noise(int(1.2 * SR), smooth=40, seed=9) * 0.25, RAIN - 0.2)  # thunder rumble
    place(buf, chord([note(72), note(76), note(79)], 1.0, "bell", 0.1), RAIN + 0.8)
    place(buf, chord([note(72), note(76), note(79), note(84)], 1.6, "bell", 0.12), FRIEND + 1.2)
    warm = [76, 79, 84, 83, 79, 81]
    for q in range(6):
        place(buf, tone(note(warm[q]), 0.3, "mallet", 0.09), FRIEND + 1.4 + q * 0.22)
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
