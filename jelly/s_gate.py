"""5 WAYS IN. A sunny garden. Pinky waits on the other side of a fence with two ice creams; a smug padlock
guards the gate. Mint tries: jump over (bonk), dig under (a rock), squeeze through the bars (stuck, pop),
a spoon catapult (over-shoots into a bush)... On try 5 Pinky just pushes the gate. It was never locked.
The padlock whistles and looks away."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.6
GY = 1480
MINT, PINK = "#5FE36A", "#FF6FA8"
GATE_X = 600          # gate centre
FENCE_H = 560
TRIES = [(0.8, "jump"), (2.9, "dig"), (4.9, "squeeze"), (7.0, "catapult"), (9.2, "push")]
META = dict(
    title="He tried 5 ways in. Number 5 hurts 😂",
    description="A smug padlock, a tall fence and an ice cream on the other side. Keep count... then look at the gate.",
    tags=["jelly", "padlock", "fail", "funny animation", "garden", "twist ending", "shorts"])


def try_at(t):
    i = -1
    for k, (t0, _) in enumerate(TRIES):
        if t >= t0:
            i = k
    return i


def garden(cv, c, t):
    g = cairo.LinearGradient(0, -600, 0, GY)
    g.add_color_stop_rgba(0, *hexc("#63C7FF"))
    g.add_color_stop_rgba(1, *hexc("#CFF1FF"))
    c.rectangle(-1400, -900, 3900, GY + 900)
    c.set_source(g)
    c.fill()
    cv.ellipse(1500, -300, 160, 160)
    c.set_source(cv.rgrad(1500, -300, 500, "#FFF6B0", "#FFE066", 1, 0))
    c.paint()
    cv.ellipse(1500, -300, 140, 140)
    cv.fill("#FFF3A0")
    for cx, cy, s in ((-300, -200, 1.0), (500, -420, 0.8), (1100, 0, 0.7), (2000, -100, 1.1)):
        for dx, r in ((-80, 60), (0, 90), (90, 70), (30, 55)):
            cv.ellipse(cx + dx * s + 40 * math.sin(t * 0.3), cy - (r - 50) * s * 0.5, r * s * 1.3, r * s * 0.75)
            cv.fill("#FFFFFF", 0.9)
    # rolling hills and trees, far
    for k, (col, y, amp) in enumerate((("#9BE07A", 1000, 90), ("#6FCB5A", 1130, 70))):
        c.move_to(-1400, GY)
        for i in range(0, 41):
            x = -1400 + i * 100
            c.line_to(x, y + amp * math.sin(i * 0.5 + k * 2))
        c.line_to(2500, GY)
        c.close_path()
        cv.fill(col)
    for x in (-900, -300, 1300, 1900):
        c.rectangle(x - 20, 960, 40, 200)
        cv.fill("#7A5A3C")
        for dx, dy, r in ((0, -40, 130), (-80, 20, 100), (80, 20, 100)):
            cv.ellipse(x + dx, 900 + dy, r, r * 0.9)
            cv.fill("#3FA55F", keep=True)
        cv.ellipse(x - 40, 850, 50, 40)
        cv.fill("#7ED67A", 0.6)
    # lawn with flowers
    c.rectangle(-1400, GY - 80, 3900, 900)
    g = cairo.LinearGradient(0, GY - 80, 0, GY + 600)
    g.add_color_stop_rgba(0, *hexc("#7ED957"))
    g.add_color_stop_rgba(1, *hexc("#3F9E3A"))
    c.set_source(g)
    c.fill()
    for k in range(80):
        h = (k * 2654435761) % 1000
        x, y = -1300 + (k * 53 + h) % 3700, GY - 60 + (h * 7) % 560
        if h % 3 == 0:
            for q in range(5):
                a = q * TAU / 5
                cv.ellipse(x + 10 * math.cos(a), y + 10 * math.sin(a), 8, 8)
                cv.fill(["#FFFFFF", "#FFD23F", "#FF8FAB"][h % 3])
            cv.ellipse(x, y, 6, 6)
            cv.fill("#FFB020")
        else:
            c.move_to(x, y)
            c.line_to(x - 6, y - 24)
            c.move_to(x, y)
            c.line_to(x + 7, y - 22)
            cv.stroke("#2F7F2C", 4, 0.7)


def fence(cv, c, t, gate_open=0.0, squeeze_bend=0.0):
    top = GY - FENCE_H
    for k in range(-9, 11):
        x = GATE_X + k * 110
        if abs(x - GATE_X) < 200:
            continue
        c.move_to(x - 36, GY)
        c.line_to(x - 36, top + 40)
        c.line_to(x, top)
        c.line_to(x + 36, top + 40)
        c.line_to(x + 36, GY)
        c.close_path()
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#C9C2D6", 5)
    for y in (top + 120, GY - 140):
        c.rectangle(GATE_X - 1200, y, 2400, 34)
        cv.fill("#F4F0FA", keep=True)
        cv.stroke("#C9C2D6", 4)
    # the gate: bars that swing (squash to the hinge on the left)
    k = 1 - gate_open
    c.save()
    c.translate(GATE_X - 190, 0)
    c.scale(max(0.05, k), 1)
    for i in range(5):
        bx = 30 + i * 80
        bend = squeeze_bend if i == 2 else (squeeze_bend * 0.6 if i in (1, 3) else 0.0)
        c.move_to(bx - 10, GY)
        c.curve_to(bx - 10 - bend * (1 if i < 2 else -1 if i > 2 else 0), GY - 250, bx - 10, GY - 400, bx - 10, top - 20)
        c.line_to(bx + 10, top - 20)
        c.curve_to(bx + 10, GY - 400, bx + 10 + bend * (1 if i < 2 else -1 if i > 2 else 0), GY - 250, bx + 10, GY)
        c.close_path()
        cv.fill("#3D4A5E", keep=True)
        cv.stroke("#1C2230", 3)
        cv.ellipse(bx, top - 30, 18, 18)
        cv.fill("#FFD23F", keep=True)
        cv.stroke("#8A6A12", 3)
    for y in (top + 60, GY - 120):
        c.rectangle(10, y, 360, 26)
        cv.fill("#3D4A5E", keep=True)
        cv.stroke("#1C2230", 3)
    c.restore()
    c.rectangle(GATE_X - 214, top - 40, 28, FENCE_H + 40)
    c.rectangle(GATE_X + 186, top - 40, 28, FENCE_H + 40)
    cv.fill("#5A6A80")


def padlock(cv, x, y, s, t, smug=1.0, whistle=0.0, look=(0, 0)):
    """The padlock hangs on the right post only: it never went through the gate."""
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(0.08 * math.sin(t * 2.2))
    c.arc(0, -70, 55, math.pi, 0)
    cv.stroke("#AEB7C4", 22)
    cv.rrect(-85, -70, 170, 150, 30)
    c.set_source(cv.rgrad(-30, -40, 200, "#FFE27A", "#D9A20F", 1, 1))
    c.fill_preserve()
    cv.stroke("#8A6A12", 6)
    for sd in (-1, 1):
        ex, ey = sd * 32, -20
        cv.ellipse(ex, ey, 18, 20 - 10 * smug)
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#1C1326", 3)
        cv.ellipse(ex + look[0] * 6, ey + look[1] * 4, 8, 9 - 4 * smug)
        cv.fill("#1C1326")
        c.move_to(ex - 20, ey - 22 - sd * 6 * smug)
        c.line_to(ex + 20, ey - 22 + sd * 6 * smug)
        cv.stroke("#5C3A0E", 6)
    if whistle > 0:
        cv.ellipse(10, 40, 12, 12)
        cv.fill("#5C1A1A")
        for q in range(3):
            c.move_to(40 + q * 30, 30 - q * 30)
            c.curve_to(50 + q * 30, 20 - q * 30, 60 + q * 30, 40 - q * 30, 70 + q * 30, 30 - q * 30)
            cv.stroke("#1C1326", 5, 0.7)
    else:
        c.move_to(-30, 35)
        c.curve_to(-10, 50 + 10 * smug, 20, 50 + 10 * smug, 35, 28)
        cv.stroke("#5C1A1A", 6)
    cv.ellipse(0, 5, 0.01, 0.01)
    c.restore()


def ice_cream(cv, x, y, s, t, col="#FF8FC0"):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(-40, -60)
    c.line_to(40, -60)
    c.line_to(0, 60)
    c.close_path()
    cv.fill("#E8A35A", keep=True)
    cv.stroke("#A86A2A", 4)
    cv.ellipse(0, -90, 52, 46)
    cv.fill(col, keep=True)
    cv.stroke(mix(col, "#1C1326", 0.4), 4)
    cv.ellipse(0, -140, 36, 32)
    cv.fill("#FFF6E0", keep=True)
    cv.stroke("#D9C9A0", 4)
    cv.ellipse(8, -168, 12, 12)
    cv.fill("#E5335F")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    i = try_at(t)
    kind = TRIES[i][1] if i >= 0 else None
    tt = t - TRIES[i][0] if i >= 0 else t
    # ---- Mint's motion per try (world coords)
    home = GATE_X - 330
    mx, my, sq, rot = home, GY + 60, 1.0, 0.0
    face = dict(mouth="smile", look=(1, -0.2), brows=0.3)
    vel, trail = (0, 0), 0.0
    squeeze = 0.0
    dirt = 0.0
    if kind == "jump":                           # leaps, smacks the top bar, slides down
        u = span(tt, 0.2, 0.9)
        mx = lerp(home, GATE_X - 80, u)
        my = GY + 60 - 620 * math.sin(min(u, 0.7) / 0.7 * math.pi / 2) if u < 0.7 else GY + 60 - 620 + 620 * ease(span(tt, 0.9, 1.5))
        if 0.9 <= tt:
            mx = GATE_X - 90
            sq = 0.6 if tt < 1.2 else 1.0
            face = dict(mouth="o", wide=1.0, open_=0.6, look=(0, 0), brows=-0.5)
        else:
            sq = 1.25
            face = dict(mouth="grin", look=(1, -0.5))
        if tt >= 1.55:
            mx = lerp(GATE_X - 90, home, ease(span(tt, 1.55, 1.95)))
            my = GY + 60
            face = dict(mouth="sad", look=(0.5, 0), brows=-0.3)
    elif kind == "dig":                          # digs under: dirt flies, hits a rock, BONK
        mx = GATE_X - 120
        dirt = 1.0 if 0.3 < tt < 1.3 else 0.0
        my = GY + 60 + 120 * ease(span(tt, 0.3, 1.2))
        sq = 0.85 + 0.1 * math.sin(tt * 30)
        face = dict(mouth="flat", squint=0.7, look=(1, 0.5))
        if 1.3 <= tt < 1.9:
            face = dict(mouth="o", wide=1.0, open_=0.5, look=(0, 0), brows=-0.6)
            my = GY + 60 + 120 - 200 * math.sin(span(tt, 1.3, 1.7) * math.pi)
        if tt >= 1.7:
            mx = lerp(GATE_X - 120, home, ease(span(tt, 1.7, 2.0)))
            my = GY + 60
            face = dict(mouth="sad", look=(0.5, 0), brows=-0.3)
    elif kind == "squeeze":                      # squeezes between the bars, stuck halfway, POP back out
        squeeze = math.sin(span(tt, 0.3, 1.6) * math.pi) * 60
        mx = lerp(home, GATE_X - 40, ease(span(tt, 0.0, 0.5)))
        sq = 1.0 + 0.9 * ease(span(tt, 0.4, 0.9)) if tt < 1.5 else 1.0
        face = dict(mouth="flat", squint=1.0)
        if 0.9 <= tt < 1.5:
            face = dict(mouth="o", wide=1.0, open_=0.3, look=(1, 0), brows=-0.6, sweat=1.0)
            mx += 10 * math.sin(tt * 40)
        if tt >= 1.5:
            u = span(tt, 1.5, 2.0)
            mx = lerp(GATE_X - 40, home - 100, eout(u))
            my = GY + 60 - 260 * math.sin(u * math.pi)
            rot = -u * TAU
            sq = 1.0
            face = dict(mouth="o", wide=1.0, open_=0.8, look=(0, 0))
            vel, trail = (-900, 0), 1.0
    elif kind == "catapult":                     # a spoon on a rock: launches way too high, lands in a bush
        sp = ease(span(tt, 0.2, 0.7))
        mx = home - 20
        my = GY + 60 - 60
        face = dict(mouth="grin", look=(1, -0.8), brows=0.4)
        if tt >= 0.75:
            u = span(tt, 0.75, 1.7)
            mx = lerp(home - 20, GATE_X + 900, u)
            my = lerp(GY, GY - 200, u) - 1100 * math.sin(u * math.pi)
            rot = u * TAU * 1.5
            face = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -1))
            vel, trail = (1200, -600 * math.cos(u * math.pi)), 1.0
        if tt >= 1.7:                            # in the bush beyond the fence, then hops back round
            mx = GATE_X + 900
            my = GY - 100
            face = dict(mouth="sad", squint=0.6, look=(-1, 0))
            if tt >= 1.9:
                mx = lerp(GATE_X + 900, home, ease(span(tt, 1.9, 2.15)))
                my = GY + 60
    elif kind == "push":                          # Pinky pushes the gate: it swings open
        face = dict(mouth="o", wide=1.0, open_=0.7, look=(1, 0), brows=-0.3)
        if tt >= 1.3:
            face = dict(mouth="flat", squint=0.4, look=(0, 0), brows=-0.5)   # the deadpan look at camera
        if tt >= 2.1:
            mx = lerp(home, GATE_X + 200, ease(span(tt, 2.1, 2.7)))
            face = dict(mouth="grin", look=(1, 0))
        if t >= 12.0:
            mx = GATE_X + 200
    gate_open = ease(span(t, 9.55, 10.0)) if t >= 9.55 else 0.0
    if t >= 11.7:
        gate_open = 1 - ease(span(t, 11.7, 12.1))
    # ---- camera
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    wide = (GATE_X - 20, GY - 300, 1.3)
    cam = wide
    if kind == "jump" and 0.8 < tt < 1.5:
        cam = blend(wide, (GATE_X - 80, GY - 480, 1.45), (tt - 0.8) / 0.15)
    if kind == "squeeze" and 0.6 < tt < 1.5:
        cam = blend(wide, (GATE_X - 30, GY - 200, 1.7), (tt - 0.6) / 0.3)
    if kind == "catapult" and 0.75 < tt < 1.9:
        cam = blend(wide, (lerp(GATE_X, GATE_X + 700, span(tt, 0.75, 1.7)), GY - 700, 0.8), (tt - 0.75) / 0.2)
    if kind == "push":
        if 1.3 <= tt < 2.0:
            cam = blend(wide, (home, GY - 120, 2.0), (tt - 1.3) / 0.2)     # deadpan close-up
        if tt >= 2.0:
            cam = blend((home, GY - 120, 2.0), wide, (tt - 2.0) / 0.3)
    shake = 0.0
    for t0, amp in ((1.7, 24), (4.2, 26), (6.45, 20), (8.55, 22)):
        if t0 <= t < t0 + 0.3:
            shake = max(shake, amp * (1 - (t - t0) / 0.3))
    cm = Cam(cam[0], cam[1], cam[2], 0.02 * math.sin(t * 1.6), shake, t)
    c.save()
    cm.apply(c, 1.0)
    garden(cv, c, t)
    # Pinky behind the fence with two ice creams
    px = GATE_X + 20
    pface = dict(mouth="smile", look=(-1, 0))
    if kind in ("jump", "dig", "squeeze", "catapult") and tt > 0.9:
        pface = dict(mouth="o", wide=0.7, open_=0.4, look=(-1, 0.2), brows=-0.3)
    if kind == "push":
        pface = dict(mouth="smile", look=(-1, 0))
        if tt >= 0.2 and tt < 0.8:
            px = lerp(GATE_X + 20, GATE_X - 40, ease(span(tt, 0.2, 0.5)))
        elif tt >= 0.8:
            px = GATE_X - 40 + 300 * ease(span(tt, 2.1, 2.7))
    jelly2(cv, px, GY - 20, 100, PINK, t, wob=0.3, face=pface, ground=GY - 20)
    ice_cream(cv, px + 110, GY - 110, 0.9, t, "#8BE36A")
    # bush where the catapult lands
    for dx, dy, r in ((0, 0, 160), (-130, 30, 120), (130, 30, 120)):
        cv.ellipse(GATE_X + 900 + dx, GY - 60 + dy, r, r * 0.8)
        cv.fill("#3FA55F", keep=True)
        cv.stroke("#2A7A43", 5)
    fence(cv, c, t, gate_open=gate_open, squeeze_bend=squeeze)
    padlock(cv, GATE_X + 200, GY - 330, 0.9, t, smug=1.0 if t < 10.0 else 0.0,
            whistle=1.0 if t >= 10.0 else 0.0, look=(-1, 0) if t < 10 else (1, -1))
    # rock and spoon for the catapult
    if kind == "catapult":
        cv.ellipse(home + 110, GY + 50, 70, 40)
        cv.fill("#9AA2B1", keep=True)
        cv.stroke("#5F6675", 5)
        sp = ease(span(tt, 0.2, 0.7))
        c.save()
        c.translate(home + 110, GY + 10)
        c.rotate(0.35 - 0.9 * sp)
        cv.rrect(-260, -14, 400, 28, 14)
        cv.fill("#DDE4EE", keep=True)
        cv.stroke("#6B7688", 4)
        cv.ellipse(-250, -10, 70, 40)
        cv.fill("#C9D2DE", keep=True)
        cv.stroke("#6B7688", 4)
        c.restore()
    if kind == "dig":                             # the hole and the rock
        cv.ellipse(GATE_X - 120, GY + 80, 150, 40)
        cv.fill("#5A3A22")
        if tt > 1.2:
            cv.ellipse(GATE_X - 60, GY + 130, 80, 50)
            cv.fill("#9AA2B1", keep=True)
            cv.stroke("#5F6675", 5)
        if dirt:
            for k in range(8):
                u = (tt * 3 + k * 0.13) % 1
                cv.ellipse(GATE_X - 160 - 300 * u, GY - 400 * math.sin(u * math.pi) + 40, 14, 12)
                cv.fill("#6B4226")
    # Mint (during the squeeze, drawn stretched tall and thin between the bars)
    jelly2(cv, mx, my, 125, MINT, t, squash=sq, rot=rot, wob=0.35, face=face, vel=vel, trail=trail,
           ground=GY + 60 if my < GY + 100 else None)
    droplets(cv, GATE_X - 90, GY - 560, MINT, 1.7, t, n=8, r=15, seed=31)
    droplets(cv, home - 100, GY + 60, MINT, 6.45, t, n=7, r=14, seed=33)
    if kind == "push" and tt >= 2.7:              # they share the ice cream
        ice_cream(cv, mx + 110, GY - 60, 0.8, t, "#8BE36A")
    c.restore()
    vignette(cv, 0.3)
    # HUD: tries as five dots, the headline changes at the twist
    if t < 9.2:
        head_t, col = "5 WAYS IN", "#FFFFFF"
    elif t < 10.0:
        head_t, col = "TRY 5...", "#FFD23F"
    elif t < 11.7:
        head_t, col = "IT WAS OPEN.", "#FF8FC0"
    else:
        head_t, col = "5 WAYS IN", "#FFFFFF"
    pop_ = 1.0
    for t0 in (9.2, 10.0, 11.7):
        if t0 <= t < t0 + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, t0, t0 + 0.2))
    cv.text(head_t, W / 2, 170, int(100 * pop_) + 1, fill=col)
    for k in range(5):
        failed = (k < i) or (k == i and tt > 1.6 and k < 4)
        cur = k == i
        cv.ellipse(W / 2 - 200 + k * 100, 290, 34 if cur else 28, 34 if cur else 28)
        if k == 4 and t >= 10.0:
            cv.fill("#8BE36A", keep=True)
        else:
            cv.fill("#FF6F59" if failed else "#FFFFFF", 1.0 if (failed or cur) else 0.4, keep=True)
        cv.stroke("#1C1326", 5)
        cv.text("✓" if (k == 4 and t >= 10.0) else ("X" if failed else str(k + 1)), W / 2 - 200 + k * 100, 290, 36,
                fill="#1C1326" if not failed else "#FFFFFF", stroke="#FFFFFF" if not failed else "#1C1326", sw=3)
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    e = 60 / 124 / 2
    mel = [72, 74, 76, 79, 76, 74, 72, 67, 69, 72, 74, 76, 74, 72, 69, 67]
    t, k = 0.0, 0
    while t < END:
        quiet = 9.9 <= t < 10.6
        if not quiet:
            place(buf, tone(note(mel[k % 16] + (5 if t > 10.6 else 0)), 0.2, "pluck", 0.1), t)
            if k % 2 == 0:
                place(buf, tone(note([48, 43, 45, 41][(k // 4) % 4] - 12), 0.3, "bass", 0.2), t)
                place(buf, tick(0.06), t + e / 2)
        t += e
        k += 1
    for q in range(5):                                          # birds
        place(buf, tone(2600 + 300 * (q % 2), 0.06, "sine", 0.04, f_end=3200), 0.3 + q * 2.3)
    place(buf, boing(0.35), 1.0)
    place(buf, bonk(0.55), 1.7)
    for q in range(6):
        place(buf, noise(int(0.05 * SR), seed=q) * 0.15 * np.linspace(1, 0, int(0.05 * SR)), 3.2 + q * 0.15)
    place(buf, bonk(0.7), 4.2)
    place(buf, tone(500, 0.6, "sine", 0.1, f_end=260), 5.3)     # squeeze
    place(buf, pop(0.6), 6.4)
    place(buf, tone(300, 0.2, "pluck", 0.2, f_end=150), 7.5)     # spoon twang
    place(buf, whoosh(0.9, 0.3), 7.75)
    place(buf, tone(1200, 0.9, "sine", 0.1, f_end=300), 7.8)
    place(buf, noise(int(0.3 * SR), seed=7) * 0.2 * np.linspace(1, 0, int(0.3 * SR)), 8.7)   # bush
    place(buf, tone(240, 0.8, "sine", 0.12, f_end=330), 9.55)    # gate creak
    for q in range(3):
        place(buf, tone(1600 + q * 200, 0.2, "sine", 0.07), 10.1 + q * 0.25)   # padlock whistles
    place(buf, chord([note(72), note(76), note(79), note(84)], 0.9, "bell", 0.08), 11.1)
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
