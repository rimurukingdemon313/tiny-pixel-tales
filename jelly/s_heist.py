"""THE GUMMY HEIST: a bakery at night. One gummy bear under a glass dome at the end of the counter, four red laser
beams in the way. Mint gets past each one a different way: flat as a pancake, a high jump, thin as a noodle, a slow
motion twist. He lifts the dome and grabs the bear. Then one more red dot lands on his face. It isn't a laser
alarm. It's the cat's toy. Two big eyes open in the dark: the cat pounces, he runs. Shape: a heist with obstacles."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.2
GY = 1500
MINT = "#5FE36A"
BEAMS = [(1.4, 300, "duck"), (2.9, 150, "jump"), (4.4, 0, "thin"), (5.9, 330, "slow")]   # (time, height above counter, move)
BX = [900, 1500, 2100, 2700]           # beam x in the world
DOME_X = 3300
GRAB = 7.5
DOT = 8.6
POUNCE = 9.8
META = dict(
    title="The gummy heist: 4 lasers, 1 bear 🐻",
    description="Midnight in the bakery. Four red beams between Mint and the last gummy bear. He has a plan for each one. Not for the fifth.",
    tags=["jelly", "heist", "lasers", "gummy bear", "cat", "bakery", "twist ending", "funny animation", "shorts"])


def mint_path(t):
    """x along the counter, height above the counter, squash, rot, face"""
    x = lerp(300, DOME_X - 180, clamp((t - 0.6) / (GRAB - 0.9)))
    h, sq, rot = 0.0, 1.0, 0.0
    face = dict(mouth="flat", look=(1, 0), squint=0.4, brows=0.3)
    hop = abs(math.sin(t * 6.5)) * 40                    # sneaky little hops
    h = hop
    for tb, bh, move in BEAMS:
        u = span(t, tb - 0.45, tb + 0.45)
        if 0 < u < 1:
            if move == "duck":
                h, sq = 0, 1 - 0.65 * math.sin(u * math.pi)
                face = dict(mouth="o", wide=0.6, open_=0.3, look=(0, -1), brows=-0.4)
            elif move == "jump":
                h, rot = 420 * math.sin(u * math.pi), u * TAU
                face = dict(mouth="grin", squint=0.6, look=(1, 0))
            elif move == "thin":
                h, sq = 0, 1 + 0.9 * math.sin(u * math.pi)
                face = dict(mouth="o", wide=0.3, open_=0.2, look=(0, 0), sweat=1.0)
            elif move == "slow":                          # a slow-motion limbo lean under the beam
                h, rot, sq = 0, -0.9 * math.sin(u * math.pi), 1 - 0.45 * math.sin(u * math.pi)
                face = dict(mouth="o", wide=0.8, open_=0.6, look=(0, -1), brows=-0.5, sweat=1.0)
    if t >= GRAB - 0.3:
        x = DOME_X - 180
        h = 0
        face = dict(mouth="grin", squint=1.0)
    if t >= DOT:
        face = dict(mouth="o", wide=1.0, open_=0.3, look=(-0.3, -1), brows=-0.6)
    if t >= POUNCE - 0.3:
        face = dict(mouth="o", wide=1.0, open_=1.0, look=(-1, 0), brows=-0.8, sweat=1.0)
    if t >= POUNCE:
        u = span(t, POUNCE, POUNCE + 0.5)
        x = DOME_X - 180 + 700 * eout(u)
        h = 380 * math.sin(clamp(u * 1.4) * math.pi)
        rot = -u * TAU
    if t >= POUNCE + 0.6:
        w_ = t - POUNCE - 0.6
        x = DOME_X + 520 + 380 * w_
        h = abs(math.sin(w_ * 9)) * 90
        rot = 0
        face = dict(mouth="grin", wide=0.6, look=(1, 0), sweat=1.0)
    return x, h, sq, rot, face


def slow_mo(t):
    tb = BEAMS[3][0]
    return 1.0 if not (tb - 0.45 < t < tb + 0.45) else 0.35


def bear(cv, x, y, s=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    col = "#FF5A6E"
    for px, py, rx, ry in ((0, -70, 48, 60), (0, -150, 40, 36), (-30, -180, 14, 14), (30, -180, 14, 14),
                           (-42, -90, 16, 24), (42, -90, 16, 24), (-24, -16, 18, 20), (24, -16, 18, 20)):
        cv.ellipse(px, py, rx, ry)
        c.set_source(cv.rgrad(px - rx * 0.3, py - ry * 0.4, max(rx, ry) * 1.3, "#FFB0B8", col, 0.95, 0.95))
        c.fill()
    cv.ellipse(-12, -155, 5, 6); cv.fill("#5A1020")
    cv.ellipse(12, -155, 5, 6); cv.fill("#5A1020")
    cv.ellipse(-16, -100, 10, 22); cv.fill("#FFFFFF", 0.5)
    c.restore()


def dome(cv, c, x, lift):
    y = GY - lift
    c.move_to(x - 170, y)
    c.curve_to(x - 170, y - 330, x + 170, y - 330, x + 170, y)
    c.close_path()
    cv.fill("#DFF3FF", 0.16)
    c.move_to(x - 170, y)
    c.curve_to(x - 170, y - 330, x + 170, y - 330, x + 170, y)
    cv.stroke("#FFFFFF", 6, 0.6)
    cv.ellipse(x, y - 260, 24, 18)
    cv.fill("#FFFFFF", 0.7)
    c.move_to(x - 110, y - 60)
    c.curve_to(x - 120, y - 200, x - 60, y - 250, x - 20, y - 250)
    cv.stroke("#FFFFFF", 10, 0.35)


def cat(cv, c, x, y, s, t, eyes, pounce):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-0.3 * pounce)
    cv.ellipse(0, 0, 420, 330)
    cv.fill("#15121E")
    for sd in (-1, 1):                                       # ears
        c.move_to(sd * 160, -250)
        c.line_to(sd * 330, -520)
        c.line_to(sd * 330, -160)
        c.close_path()
        cv.fill("#15121E")
    if eyes > 0:
        for sd in (-1, 1):
            cv.ellipse(sd * 140, -60, 80, 80 * eyes)
            cv.fill("#FFD23F")
            cv.ellipse(sd * 140 + 10, -60, 18, 64 * eyes)
            cv.fill("#15121E")
    if pounce > 0:                                           # a big paw
        cv.ellipse(-300, 200 + 100 * pounce, 110, 80)
        cv.fill("#15121E")
        for q in range(3):
            cv.ellipse(-360 + q * 55, 150 + 100 * pounce, 24, 20)
            cv.fill("#FF9FB8")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    x, h, sq, rot, face = mint_path(t)
    my = GY - h
    # camera follows him along the counter; pulls back for the cat
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    follow = (x + 120, GY - 330, 1.35)
    cam = follow
    if t < 0.8:
        cam = blend((DOME_X, GY - 330, 1.6), follow, t / 0.8)
    tb = BEAMS[3][0]
    if tb - 0.45 < t < tb + 0.45:
        cam = (x + 60, GY - 300, 1.35 + 0.35 * math.sin(span(t, tb - 0.45, tb + 0.45) * math.pi))
    if t >= GRAB - 0.3:
        cam = blend(follow, (DOME_X - 120, GY - 330, 1.5), (t - GRAB + 0.3) / 0.4)
    if t >= DOT + 0.5:
        cam = blend((DOME_X - 120, GY - 330, 1.5), (DOME_X - 250, GY - 700, 0.8), (t - DOT - 0.5) / 0.5)
    if t >= POUNCE + 0.6:
        cam = blend((DOME_X - 250, GY - 700, 0.8), (x - 280, GY - 450, 0.9), (t - POUNCE - 0.6) / 0.4)
    shake = 0.0
    if POUNCE <= t < POUNCE + 0.4:
        shake = 26 * (1 - (t - POUNCE) / 0.4)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # night bakery: moonlight through the window, far shelves of bread
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#1A1D3F"))
    g.add_color_stop_rgba(1, *hexc("#0D0F24"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.5)
    for k in range(-2, 12):
        sx = -600 + k * 460
        for row in (0, 1):
            yy = GY - 700 - row * 330
            cv.rrect(sx, yy, 380, 20, 6)
            cv.fill("#2E3260")
            for q in range(3):                               # loaves and buns
                cv.ellipse(sx + 70 + q * 120, yy - 40, 55, 38)
                c.set_source(cv.rgrad(sx + 60 + q * 120, yy - 60, 70, "#9C7A8E", "#5A4257", 0.95, 0.95))
                c.fill()
        if k % 3 == 0:                                       # moon windows
            cv.rrect(sx, GY - 1800, 300, 420, 150)
            cv.fill("#3C4C9A", 0.6)
            cv.ellipse(sx + 150, GY - 1640, 60, 60)
            cv.fill("#FFF3C4", 0.8)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    # moonlight pools on the counter from the windows
    for k in range(-1, 6):
        mx0 = -400 + k * 1380
        c.move_to(mx0 - 200, GY - 1800)
        c.line_to(mx0 + 120, GY - 1800)
        c.line_to(mx0 + 700, GY)
        c.line_to(mx0 + 200, GY)
        c.close_path()
        g = cairo.LinearGradient(0, GY - 1800, 0, GY)
        g.add_color_stop_rgba(0, 0.7, 0.8, 1, 0.0)
        g.add_color_stop_rgba(1, 0.7, 0.8, 1, 0.16)
        c.set_source(g)
        c.fill()
    # counter
    cv.rrect(-2000, GY, 8000, 1500, 0)
    g = cairo.LinearGradient(0, GY, 0, GY + 800)
    g.add_color_stop_rgba(0, *hexc("#4A3A6A"))
    g.add_color_stop_rgba(1, *hexc("#251C3A"))
    c.set_source(g)
    c.fill()
    c.move_to(-2000, GY + 8)
    c.line_to(6000, GY + 8)
    cv.stroke("#8C7BC0", 6, 0.6)
    # lasers: red beams between two little posts
    for (tb, bh, move), bx in zip(BEAMS, BX):
        y = GY - 60 - bh if move != "thin" else None
        cv.rrect(bx - 16, GY - 520, 32, 520, 10)
        cv.fill("#2A2442")
        if move == "thin":                                   # two vertical beams with a thin gap
            for sd in (-1, 1):
                c.move_to(bx + sd * 70, GY - 520)
                c.line_to(bx + sd * 70, GY)
                cv.stroke("#FF3048", 10, 0.9)
                c.move_to(bx + sd * 70, GY - 520)
                c.line_to(bx + sd * 70, GY)
                cv.stroke("#FF3048", 34, 0.18)
        else:
            c.move_to(bx - 300, y)
            c.line_to(bx + 300, y)
            cv.stroke("#FF3048", 10, 0.9)
            c.move_to(bx - 300, y)
            c.line_to(bx + 300, y)
            cv.stroke("#FF3048", 36, 0.18)
    # the dome and the bear
    lift = 340 * ease(span(t, GRAB - 0.3, GRAB + 0.1))
    held = t >= GRAB
    if not held:
        bear(cv, DOME_X, GY - 10, 1.2)
    dome(cv, c, DOME_X, lift)
    # the cat in the dark behind the counter: eyes open after the dot
    eyes = ease(span(t, DOT + 0.6, DOT + 0.9))
    pounce = ease(span(t, POUNCE - 0.1, POUNCE + 0.25))
    if t >= DOT + 0.4:
        cx_, cy_ = DOME_X - 650 + 500 * pounce, GY - 900 + 500 * pounce
        if t >= POUNCE + 0.6:                                # the cat gives chase, bounding along behind him
            w_ = t - POUNCE - 0.6
            cx_ = DOME_X - 150 + 340 * w_
            cy_ = GY - 400 - abs(math.sin(w_ * 6)) * 120
        cat(cv, c, cx_, cy_, 0.75 if t >= POUNCE + 0.6 else 1.0, t, eyes, pounce)
    # Mint
    jelly2(cv, x, my, 105, MINT, t, squash=sq, rot=rot, wob=0.3, face=face, ground=GY)
    if held:
        bear(cv, x + 90, my - 60, 0.75)
    # the red dot: wanders the counter, then sits on his face
    if t >= DOT - 0.5 and t < POUNCE:
        u = span(t, DOT - 0.5, DOT)
        dx = lerp(DOME_X - 700, x, ease(u)) + 20 * math.sin(t * 9)
        dy = lerp(GY - 30, my - 110, ease(u)) + 14 * math.cos(t * 11)
        cv.ellipse(dx, dy, 22, 22)
        cv.fill("#FF2A3E")
        cv.ellipse(dx, dy, 48, 48)
        cv.fill("#FF2A3E", 0.25)
    c.restore()
    vignette(cv, 0.5)
    # HUD
    passed = sum(1 for tb, _, _ in BEAMS if t >= tb + 0.45)
    if t < GRAB:
        head_t, col = "4 LASERS. 1 BEAR.", "#FFFFFF"
    elif t < DOT:
        head_t, col = "GOT IT!", "#FFD23F"
    elif t < POUNCE:
        head_t, col = "...A 5TH LASER?", "#FF6F7D"
    else:
        head_t, col = "RUN!!", "#FFFFFF"
    pop_ = 1.0
    for tt in [tb + 0.45 for tb, _, _ in BEAMS] + [GRAB, DOT, POUNCE]:
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(92 * pop_) + 1, fill=col)
    if t < GRAB:
        cv.text(f"{passed}/4", W / 2, 290, 84, fill="#FFD23F" if passed == 4 else "#FF6F7D")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    # sneaky plucked bass walk (original)
    e = 60 / 112 / 2
    walk = [40, 43, 45, 46, 45, 43, 40, 38]
    q = 0
    tt = 0.3
    while tt < GRAB:
        place(buf, tone(note(walk[q % 8]), 0.16, "pluck", 0.2), tt)
        if q % 4 == 2:
            place(buf, tone(2000, 0.03, "square", 0.03), tt)
        tt += e * (2.5 if BEAMS[3][0] - 0.45 < tt < BEAMS[3][0] + 0.45 else 1)
        q += 1
    hum = np.sin(np.arange(n) / SR * TAU * 120) * 0.015
    buf += hum
    for tb, bh, move in BEAMS:
        place(buf, whoosh(0.4, 0.2), tb - 0.3)
        sfx = {"duck": tone(300, 0.3, "sine", 0.15, f_end=120), "jump": boing(0.25),
               "thin": tone(200, 0.4, "sine", 0.15, f_end=900), "slow": tone(500, 0.9, "sine", 0.1, f_end=150)}[move]
        place(buf, sfx, tb - 0.2)
        place(buf, tone(note(79), 0.15, "mallet", 0.1), tb + 0.45)
    place(buf, tone(700, 0.4, "sine", 0.08, f_end=900), GRAB - 0.3)      # dome lifts
    place(buf, chord([note(72), note(76), note(79)], 0.6, "bell", 0.12), GRAB)
    place(buf, tone(1200, 0.08, "square", 0.06), DOT - 0.5)              # click of a laser toy
    for q in range(3):
        place(buf, tone(note(60 - q), 0.35, "bass", 0.2), DOT + 0.6 + q * 0.35)
    place(buf, tone(900, 0.2, "sine", 0.15, f_end=1400), POUNCE - 0.2)    # meow-ish rising squeak
    place(buf, bonk(0.5), POUNCE + 0.25)
    place(buf, whoosh(0.5, 0.3), POUNCE)
    e2 = 60 / 160 / 2
    chase = [72, 74, 76, 79, 76, 74, 72, 74]
    for q in range(int((END - POUNCE - 0.6) / e2)):
        place(buf, tone(note(chase[q % 8]), 0.1, "square", 0.06), POUNCE + 0.6 + q * e2)
        if q % 2 == 0:
            place(buf, tone(note(chase[q % 8] - 24), 0.12, "bass", 0.12), POUNCE + 0.6 + q * e2)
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
