"""SUGAR TOWER: a strawberry sits on top of a tall cake. Mint stacks sugar cubes, one by one, 10 to reach it.
Each cube is a new little problem: one lands crooked, a fly sits on his head, the tower sways. At 10 he hugs the
strawberry. Then a giant hand reaches in, pinches him like a sugar cube and drops him in the coffee. He comes up
with a foam moustache, strawberry on his head. Shape: a build-up tower with a counter, twist from outside."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.0
GY = 1500                  # table top
MINT = "#5FE36A"
TX = 540                   # tower x
CUBE = 104
N = 10
T0, DT = 0.9, 0.58         # cube k lands at T0 + k*DT
GOT = T0 + N * DT + 0.15   # grabs the strawberry
HAND = GOT + 1.3           # the giant hand reaches in
DROP = HAND + 1.0          # dropped into the coffee
UP = DROP + 0.9            # pops up with a foam moustache
CAKE_X, CAKE_TOP = 860, GY - 1000
CUP_X, CUP_TOP = 170, GY - 330
META = dict(
    title="10 sugar cubes for one strawberry 🍓",
    description="Mint stacks sugar cubes to reach the strawberry on top of the cake. Ten to go. Nobody told him whose table it is.",
    tags=["jelly", "strawberry", "sugar cubes", "cake", "coffee", "twist ending", "funny animation", "shorts"])


def landed(t):
    return sum(1 for k in range(N) if t >= T0 + k * DT + 0.22)


def cube(cv, x, y, rot=0.0, a=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    cv.rrect(-CUBE / 2, -CUBE, CUBE, CUBE, 14)
    c.set_source(cv.rgrad(-20, -CUBE * 0.7, CUBE, "#FFFFFF", "#E6E1DA", a, a))
    c.fill_preserve()
    cv.stroke("#CFC6BA", 4, a)
    for k in range(14):                                   # sugar grains
        gx = ((k * 37) % 80) - 40
        gy = -((k * 53) % 86) - 8
        cv.ellipse(gx, gy, 4, 3)
        cv.fill("#D8D0C4", 0.8 * a)
    cv.rrect(-CUBE / 2 + 10, -CUBE + 8, CUBE - 30, 12, 6)
    cv.fill("#FFFFFF", 0.9 * a)
    c.restore()


def tower_sway(t):
    n = landed(t)
    base = 0.0
    if n >= 4:                                            # the crooked fourth cube
        base += 0.03
    if n >= 8:
        base += 0.05 * math.sin(t * 5.5)
    if GOT <= t < HAND:
        base += 0.03 * math.sin(t * 7) * math.exp(-(t - GOT) * 1.5)
    return base


def cake(cv, c, t):
    # stand
    cv.rrect(CAKE_X - 30, GY - 360, 60, 360, 20)
    c.set_source(cv.rgrad(CAKE_X - 10, GY - 200, 200, "#FFFFFF", "#C9D6E8", 1, 1))
    c.fill()
    cv.ellipse(CAKE_X, GY - 4, 170, 26)
    cv.fill("#DCE6F2")
    cv.ellipse(CAKE_X, GY - 360, 300, 40)
    cv.fill("#EEF3FA")
    cv.stroke("#B9C7DA", 5)
    # three tiers
    for k, (w, h, col, top) in enumerate(((270, 240, "#F7B7C9", "#FFE7EE"), (210, 200, "#FFD98A", "#FFF3D2"),
                                          (150, 180, "#C9A7F2", "#F1E6FF"))):
        y0 = GY - 380 - sum((240, 200, 180)[:k])
        cv.rrect(CAKE_X - w, y0 - h, 2 * w, h, 30)
        c.set_source(cv.rgrad(CAKE_X - w * 0.4, y0 - h * 0.6, w * 2, top, col, 1, 1))
        c.fill()
        c.move_to(CAKE_X - w, y0 - h + 30)               # icing drips
        for q in range(9):
            x = CAKE_X - w + (q + 0.5) * (2 * w / 9)
            c.line_to(x - 10, y0 - h + 30)
            c.curve_to(x - 10, y0 - h + 80 + (q % 3) * 20, x + 10, y0 - h + 80 + (q % 3) * 20, x + 10, y0 - h + 30)
        c.line_to(CAKE_X + w, y0 - h + 30)
        c.line_to(CAKE_X + w, y0 - h + 10)
        c.line_to(CAKE_X - w, y0 - h + 10)
        c.close_path()
        cv.fill("#FFFFFF", 0.95)
        for q in range(6):                                # sprinkles
            sx = CAKE_X - w + 40 + ((q * 71 + k * 29) % (2 * w - 80))
            sy = y0 - h * 0.35 + ((q * 41) % 50)
            c.save()
            c.translate(sx, sy)
            c.rotate(q)
            cv.rrect(-12, -4, 24, 8, 4)
            cv.fill(["#FF6F8A", "#5FD3E8", "#FFD23F", "#7BE08F"][q % 4])
            c.restore()


def strawberry(cv, x, y, s=1.0, rot=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.move_to(0, 70)
    c.curve_to(-90, 20, -70, -60, 0, -55)
    c.curve_to(70, -60, 90, 20, 0, 70)
    c.set_source(cv.rgrad(-20, -20, 110, "#FF8A8A", "#D9283E", 1, 1))
    c.fill()
    for k in range(12):
        cv.ellipse(-45 + (k * 23) % 90, -30 + (k * 17) % 80, 4, 6)
        cv.fill("#FFE27A")
    for k in range(5):                                    # leaves
        c.save()
        c.translate(0, -55)
        c.rotate(-1.2 + k * 0.6)
        cv.ellipse(0, -18, 14, 30)
        cv.fill("#3FBF5A")
        c.restore()
    cv.ellipse(-25, -20, 14, 22)
    cv.fill("#FFFFFF", 0.45)
    c.restore()


def cup(cv, c, t, splash=0.0):
    x, top = CUP_X, CUP_TOP
    cv.ellipse(x, GY - 6, 230, 34)
    cv.fill("#E9E2F7")                                    # saucer
    cv.stroke("#C9BFE6", 5)
    c.move_to(x - 180, top)
    c.line_to(x + 180, top)
    c.curve_to(x + 180, top + 250, x + 120, top + 320, x, top + 320)
    c.curve_to(x - 120, top + 320, x - 180, top + 250, x - 180, top)
    c.set_source(cv.rgrad(x - 60, top + 120, 300, "#FFFFFF", "#DCD3F2", 1, 1))
    c.fill()
    c.arc(x + 200, top + 130, 60, -1.4, 1.4)              # handle
    cv.stroke("#DCD3F2", 26)
    cv.ellipse(x, top, 180, 36)
    cv.fill("#F3EEFF")
    cv.ellipse(x, top + 6, 160, 28)                       # coffee
    cv.fill("#6B3F26")
    cv.ellipse(x - 20, top + 2, 110, 16)                  # foam heart-ish swirl
    cv.fill("#C99A6E", 0.9)
    for k in range(3):                                    # steam
        c.move_to(x - 60 + k * 60, top - 40)
        for q in range(6):
            c.line_to(x - 60 + k * 60 + 18 * math.sin(t * 3 + q + k), top - 40 - q * 40)
        cv.stroke("#FFFFFF", 8, 0.35)


def hand(cv, c, x, y, pinch=0.0):
    """A giant human hand coming down from the top, thumb and finger pinching."""
    c.save()
    c.translate(x, y)
    cv.rrect(-150, -1400, 300, 1100, 120)                 # wrist and sleeve
    cv.fill("#F2B48C")
    cv.rrect(-190, -1500, 380, 520, 60)
    cv.fill("#4C6FD6")
    cv.ellipse(0, -330, 190, 200)                         # palm
    cv.fill("#F5BE98")
    for side in (-1, 1):                                  # thumb and finger
        c.save()
        c.translate(side * 110, -260)
        c.rotate(side * (0.35 - 0.3 * pinch))
        cv.rrect(-46, 0, 92, 250, 46)
        c.set_source(cv.rgrad(0, 80, 200, "#FFD2B0", "#E9A47C", 1, 1))
        c.fill()
        cv.ellipse(0, 220, 30, 20)
        cv.fill("#FFE3D0", 0.8)
        c.restore()
    c.restore()


def fly(cv, x, y, t):
    c = cv.c
    for s in (-1, 1):
        cv.ellipse(x + s * 20, y - 20, 24, 14 + 6 * math.sin(t * 90))
        cv.fill("#DDEBFF", 0.7)
    cv.ellipse(x, y, 26, 20)
    cv.fill("#2B2B3A")
    cv.ellipse(x + 14, y - 6, 9, 9)
    cv.fill("#FF4D4D")


def scene(t):
    cv = Canvas()
    c = cv.c
    n = landed(t)
    sway = tower_sway(t)
    # Mint: stands on top of the tower; hops as each cube slides under him
    top_y = GY - n * CUBE
    mx, my = TX, top_y
    face = dict(mouth="grin", look=(1, -0.6))
    sq, rot = 1.0, 0.0
    for k in range(N):
        tk = T0 + k * DT
        if tk - 0.08 <= t < tk + 0.3:
            u = span(t, tk - 0.08, tk + 0.3)
            my = GY - k * CUBE - 190 * math.sin(u * math.pi)
            sq = 1.12 if u < 0.5 else 0.88
            face = dict(mouth="o", wide=0.5, open_=0.5, look=(0, 1))
    if 2.6 < t < 3.3:                                     # crooked cube: arms out, balancing
        face = dict(mouth="o", wide=1.0, open_=0.4, brows=-0.5, sweat=1.0, look=(-1, 0))
        rot = 0.12 * math.sin(t * 14)
    if 3.5 < t < 4.6:                                     # the fly sits on his head
        face = dict(mouth="flat", squint=0.6, look=(0, -1))
    if t >= T0 + 7 * DT:                                  # high up: sweaty
        face = dict(mouth="o", wide=0.8, open_=0.3, brows=-0.6, sweat=1.0, look=(1, -0.5))
    holding = t >= GOT
    if holding:
        u = span(t, GOT, GOT + 0.35)
        mx = TX + 60 * ease(u)
        face = dict(mouth="grin", squint=1.0)
        sq = 1 + 0.08 * math.sin(t * 18) * math.exp(-(t - GOT) * 2)
    # the hand pinches him and drops him in the cup
    hx, hy, pinch = 1400, -400, 0.0
    if t >= HAND:
        u = span(t, HAND, HAND + 0.5)
        hx = lerp(1400, mx, ease(u))
        hy = lerp(-600, my - 230, ease(u))
        pinch = ease(span(t, HAND + 0.45, HAND + 0.6))
        if t >= HAND + 0.45:
            face = dict(mouth="o", wide=1.0, open_=1.0, brows=-0.8, sweat=1.0, look=(0, -1))
            sq = 0.8
        if t >= HAND + 0.6:
            v = ease(span(t, HAND + 0.6, DROP))
            hx = lerp(mx, CUP_X, v)
            hy = lerp(my - 230, CUP_TOP - 420 - 120 * math.sin(v * math.pi), v)
            mx, my = hx, hy + 230
            rot = 0.3 * math.sin(t * 20)
    if t >= DROP:
        v = span(t, DROP, DROP + 0.25)
        mx, my = CUP_X, lerp(CUP_TOP - 190, CUP_TOP + 120, v * v)
        hx, hy = lerp(CUP_X, 1400, ease(span(t, DROP, DROP + 0.6))), lerp(CUP_TOP - 420, -700, ease(span(t, DROP, DROP + 0.6)))
        pinch = 1 - span(t, DROP, DROP + 0.1)
    if t >= UP:
        w_ = t - UP
        mx = CUP_X
        my = CUP_TOP + 40 - 70 * eout(span(t, UP, UP + 0.3))
        sq = 1 - 0.25 * math.exp(-w_ * 4) * abs(math.cos(w_ * 10))
        face = dict(mouth="flat", squint=0.5, look=(1, 0))
        if w_ > 0.9:
            face = dict(mouth="smile", squint=0.7, look=(1, -0.3))
    # camera
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    start = (CAKE_X - 100, CAKE_TOP + 100, 1.4)
    follow = (TX + 90, min(GY - 520, top_y - 160), 1.05)
    cam = blend(start, follow, (t - 0.3) / 0.6)
    if t >= GOT:
        cam = blend(follow, (TX + 140, top_y - 120, 1.35), (t - GOT) / 0.3)
    if t >= HAND:
        cam = blend((TX + 140, top_y - 120, 1.35), (TX - 20, GY - 900, 0.78), (t - HAND) / 0.4)
    if t >= DROP:
        cam = blend((TX - 20, GY - 900, 0.78), (CUP_X + 160, CUP_TOP + 20, 1.45), (t - DROP) / 0.4)
    shake = 0.0
    for t0, amp in ((T0 + 3 * DT, 12), (HAND + 0.45, 18), (DROP + 0.25, 22)):
        if t0 <= t < t0 + 0.3:
            shake = max(shake, amp * (1 - (t - t0) / 0.3))
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # background: a cosy café wall, far layer moves slower
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#2E6F73"))
    g.add_color_stop_rgba(1, *hexc("#1D4B52"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.45)
    for k in range(-3, 6):                                # window with warm lights
        x = -400 + k * 420
        cv.rrect(x, GY - 2300, 300, 700, 40)
        cv.fill("#FFD9A0", 0.25)
        cv.rrect(x + 20, GY - 2280, 260, 660, 30)
        cv.fill("#FFB86B", 0.18)
    for k in range(12):                                   # hanging bulbs
        bx = -600 + k * 240
        c.move_to(bx, GY - 3200)
        c.line_to(bx, GY - 2700 - (k % 3) * 80)
        cv.stroke("#0E2A2E", 4)
        cv.ellipse(bx, GY - 2660 - (k % 3) * 80, 30, 38)
        cv.fill("#FFE3A6")
        c.save()
        c.translate(bx, GY - 2660 - (k % 3) * 80)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 160)
        g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.35)
        g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0.0)
        c.set_source(g)
        c.arc(0, 0, 160, 0, TAU)
        c.fill()
        c.restore()
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    # table
    cv.rrect(-1500, GY, 4000, 1600, 0)
    g = cairo.LinearGradient(0, GY, 0, GY + 900)
    g.add_color_stop_rgba(0, *hexc("#C98456"))
    g.add_color_stop_rgba(1, *hexc("#8A5230"))
    c.set_source(g)
    c.fill()
    for k in range(8):
        c.move_to(-1500, GY + 60 + k * 110)
        c.line_to(2500, GY + 40 + k * 110)
        cv.stroke("#7A4526", 3, 0.35)
    cake(cv, c, t)
    if not (GOT - 0.05 <= t):
        strawberry(cv, CAKE_X, CAKE_TOP - 50)
    cup(cv, c, t)
    # sugar bowl at the left edge, cubes fly from it
    cv.ellipse(-60, GY - 100, 170, 120)
    c.set_source(cv.rgrad(-100, GY - 150, 200, "#FFFFFF", "#CFE3F2", 1, 1))
    c.fill()
    # the tower
    c.save()
    c.translate(TX, GY)
    c.rotate(sway)
    c.translate(-TX, -GY)
    for k in range(n):
        off = 14 if k == 3 else 0                         # the crooked one
        cube(cv, TX + off * (1 if k >= 3 else 0), GY - k * CUBE, rot=0.08 if k == 3 else 0.0)
    c.restore()
    cv.shadow(TX, GY + 4, 70, 14, 0.35)
    # a cube in flight
    for k in range(N):
        tk = T0 + k * DT
        if tk - 0.3 <= t < tk + 0.22:
            u = span(t, tk - 0.3, tk + 0.22)
            fx = lerp(-40, TX, u)
            fy = lerp(GY - 160, GY - k * CUBE, u) - 360 * math.sin(u * math.pi)
            cube(cv, fx, fy, rot=u * TAU)
    # Mint (the tower's sway moves him too)
    if t < HAND + 0.6:
        px = mx + math.sin(sway) * (GY - my)
    else:
        px = mx
    inside_cup = t >= DROP + 0.15
    jelly2(cv, px, my, 112, MINT, t, squash=sq, rot=rot + (sway if t < HAND else 0), wob=0.35, face=face,
           ground=None if inside_cup else (GY - n * CUBE if t < HAND + 0.6 else None))
    if holding and t < DROP + 0.1:
        strawberry(cv, px + 85, my - 120, 0.9, 0.3)
    if t >= UP:                                           # foam moustache and the strawberry hat
        for s in (-1, 1):
            cv.ellipse(px + s * 38, my - 92, 46, 22)
            cv.fill("#F4E1C8")
        strawberry(cv, px, my - 250, 0.75, 0.2)
    if inside_cup:                                        # front rim of the cup hides his bottom half
        c.move_to(CUP_X - 180, CUP_TOP + 6)
        c.curve_to(CUP_X - 180, CUP_TOP + 260, CUP_X + 180, CUP_TOP + 260, CUP_X + 180, CUP_TOP + 6)
        c.curve_to(CUP_X + 120, CUP_TOP + 40, CUP_X - 120, CUP_TOP + 40, CUP_X - 180, CUP_TOP + 6)
        c.set_source(cv.rgrad(CUP_X - 60, CUP_TOP + 120, 300, "#FFFFFF", "#DCD3F2", 1, 1))
        c.fill()
    droplets(cv, CUP_X, CUP_TOP, "#8A5535", DROP + 0.22, t, n=12, r=18, seed=61)
    # the fly: buzzes in, sits on his head, gets blown off by a sneeze
    if 3.0 < t < 5.2:
        if t < 3.5:
            u = span(t, 3.0, 3.5)
            fx, fy = lerp(1100, px, u), lerp(top_y - 700, my - 250, u) + 40 * math.sin(t * 30)
        elif t < 4.6:
            fx, fy = px + 10, my - 240 + 4 * math.sin(t * 40)
        else:
            u = span(t, 4.6, 5.2)
            fx, fy = px + 900 * u, my - 240 - 500 * u
        fly(cv, fx, fy, t)
    if 4.6 <= t < 4.9:                                    # the sneeze
        for q in range(8):
            a = -1.1 + q * 0.12
            r = 160 + 200 * span(t, 4.6, 4.9)
            cv.ellipse(px + r * math.cos(a), my - 150 + r * math.sin(a), 10, 10)
            cv.fill("#BFF6C4", 0.8)
    if HAND - 0.2 <= t:
        hand(cv, c, hx, hy, pinch)
    c.restore()
    vignette(cv, 0.35)
    # HUD: headline and counter at the top, never over Mint (he stays in the lower half of the frame)
    if t < GOT:
        head_t, col = "10 CUBES TO THE TOP", "#FFFFFF"
    elif t < HAND + 0.45:
        head_t, col = "GOT IT!", "#FFD23F"
    elif t < UP:
        head_t, col = "...ONE SUGAR?", "#FF6F59"
    else:
        head_t, col = "ONE GUMMY LATTE", "#FFFFFF"
    pop_ = 1.0
    for tt in (GOT, HAND + 0.45, UP):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(84 * pop_) + 1, fill=col)
    if t < HAND:
        k = n
        bump = 1.0
        for q in range(N):
            tq = T0 + q * DT + 0.22
            if tq <= t < tq + 0.15:
                bump = 1.25
        cv.text(f"{k}/10", W / 2, 290, int(90 * bump), fill="#FFD23F" if k == N else "#FFFFFF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=900, seed=22) * 0.03                           # café murmur
    scale = [60, 62, 64, 65, 67, 69, 71, 72, 74, 76]
    for k in range(N):
        tk = T0 + k * DT
        place(buf, whoosh(0.25, 0.12), tk - 0.3)
        place(buf, tone(160, 0.08, "square", 0.12, f_end=90), tk + 0.2)    # cube thunk
        place(buf, tone(note(scale[k] + 12), 0.18, "mallet", 0.13), tk + 0.22)   # counting up
        place(buf, boing(0.12), tk - 0.05)
    # a bouncy bass under the build
    e = 60 / 124
    for q in range(int((GOT - 0.6) / (e / 2))):
        place(buf, tone(note([36, 43, 41, 43][q % 4]), 0.18, "bass", 0.16), 0.6 + q * e / 2)
    place(buf, tone(300, 0.5, "sine", 0.1, f_end=220), T0 + 3 * DT + 0.2)    # creak of the crooked cube
    buzz = np.sign(np.sin(np.arange(int(1.6 * SR)) / SR * TAU * 190)) * 0.05 * (
        0.6 + 0.4 * np.sin(np.arange(int(1.6 * SR)) / SR * TAU * 7))
    place(buf, buzz, 3.0)
    place(buf, tone(700, 0.25, "sine", 0.18, f_end=300), 4.6)               # achoo
    place(buf, whoosh(0.4, 0.25), 4.6)
    for q in range(6):
        place(buf, tone(200 + 30 * q, 0.12, "sine", 0.05, f_end=150), T0 + 7 * DT + q * 0.3)   # sway creaks
    place(buf, chord([note(72), note(76), note(79)], 0.8, "bell", 0.14), GOT)
    place(buf, whoosh(0.6, 0.3), HAND)
    place(buf, tone(90, 0.6, "square", 0.1, f_end=60), HAND + 0.2)
    place(buf, pop(0.5), HAND + 0.45)
    place(buf, tone(900, 0.5, "sine", 0.12, f_end=200), HAND + 0.6)
    place(buf, pop(0.7), DROP + 0.22)                                        # plop
    for q in range(8):
        place(buf, tone(300 + q * 60, 0.07, "sine", 0.06, f_end=500), DROP + 0.3 + q * 0.07)
    mel = [67, 64, 60, 62, 64, 60]
    for q in range(6):
        place(buf, tone(note(mel[q]), 0.22, "mallet", 0.12), UP + 0.3 + q * 0.2)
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
