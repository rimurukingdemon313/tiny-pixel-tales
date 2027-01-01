"""ONE FRIEND: a little ice-blue jelly on a winter window sill, snow falling outside. He tries to make a friend.
A snowflake lands on the glass: he waves, it melts. A bird lands on the sill outside: he smiles, it flies off. He
sits down, sad. Then he breathes on the glass and draws a smiley in the fog. A mitten on the other side draws one
back, and presses a palm to the glass. He presses his face to it. Shape: heart, three tries, a warm twist."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.4
GY = 1380                  # sill top
ICE = "#9FDCFF"
HX = 430
FLAKE = 0.8                # try 1
BIRD = 3.2                 # try 2
SAD = 5.6
BREATH = 6.6
DRAW = 7.3
MITTEN = 9.0
HUG = 10.6
META = dict(
    title="He just wants one friend ❄️",
    description="A snowy window. A snowflake, a bird, and a little jelly who keeps waving. The third try is the one.",
    tags=["jelly", "winter", "snow", "friendship", "wholesome", "cute", "window", "animation", "shorts"])


def scene(t):
    cv = Canvas()
    c = cv.c
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (560, GY - 420, 1.3)
    if t >= SAD - 0.4:
        cam = blend(cam, (HX + 60, GY - 330, 1.55), (t - SAD + 0.4) / 0.6)
    if t >= MITTEN - 0.4:
        cam = blend((HX + 60, GY - 330, 1.55), (720, GY - 480, 1.2), (t - MITTEN + 0.4) / 0.5)
    if t >= HUG:
        cam = blend((720, GY - 480, 1.2), (760, GY - 360, 1.5), (t - HUG) / 0.6)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, 0.0, t)
    # warm room
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#F7C89A"))
    g.add_color_stop_rgba(1, *hexc("#C9865A"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 1.0)
    WL, WR, WT = 60, 1060, GY - 1250            # the window opening
    # outside: snowy night, far houses with lit windows
    c.rectangle(WL, WT, WR - WL, GY - WT)
    c.save()
    c.clip()
    g = cairo.LinearGradient(0, WT, 0, GY)
    g.add_color_stop_rgba(0, *hexc("#1E2E5A"))
    g.add_color_stop_rgba(1, *hexc("#5A6FA8"))
    c.set_source(g)
    c.paint()
    for k in range(6):                           # houses far away
        hx0 = WL - 100 + k * 220
        cv.rrect(hx0, GY - 330 - (k % 2) * 60, 180, 400, 10)
        cv.fill("#2A3A6A")
        c.move_to(hx0 - 20, GY - 330 - (k % 2) * 60)
        c.line_to(hx0 + 90, GY - 430 - (k % 2) * 60)
        c.line_to(hx0 + 200, GY - 330 - (k % 2) * 60)
        cv.fill("#EAF2FF")
        cv.rrect(hx0 + 60, GY - 260 - (k % 2) * 60, 50, 60, 6)
        cv.fill("#FFD68A", 0.9)
    cv.rrect(WL, GY - 140, WR - WL, 160, 0)      # snow on the ground outside
    cv.fill("#EAF2FF")
    for k in range(70):                          # falling snow
        sx = (k * 137 + 30 * math.sin(t + k)) % (WR - WL) + WL
        sy = WT + ((k * 211 + t * (60 + k % 5 * 25)) % (GY - WT))
        cv.ellipse(sx, sy, 4 + k % 3 * 3, 4 + k % 3 * 3)
        cv.fill("#FFFFFF", 0.85)
    # the bird outside on the far sill ledge
    if BIRD - 0.6 < t < BIRD + 2.0:
        u = span(t, BIRD - 0.6, BIRD)
        bx = lerp(WR + 200, 820, ease(u))
        by = lerp(WT + 200, GY - 60, ease(u))
        if t > BIRD + 1.3:
            v = span(t, BIRD + 1.3, BIRD + 2.0)
            bx, by = 820 + 600 * v, GY - 60 - 700 * v
        cv.ellipse(bx, by - 40, 60, 45)
        cv.fill("#D8483C")
        cv.ellipse(bx + 40, by - 80, 32, 30)
        cv.fill("#D8483C")
        cv.ellipse(bx + 50, by - 86, 6, 6)
        cv.fill("#1C1326")
        c.move_to(bx + 70, by - 80)
        c.line_to(bx + 95, by - 74)
        c.line_to(bx + 70, by - 68)
        cv.fill("#FFB23F")
        wing = 0.5 * math.sin(t * 30) if t > BIRD + 1.3 or t < BIRD else 0.0
        c.save()
        c.translate(bx - 10, by - 50)
        c.rotate(-0.3 + wing)
        cv.ellipse(-20, 0, 45, 22)
        cv.fill("#A8322A")
        c.restore()
    # the mitten outside: draws an answer with its fingertip, then presses flat on the glass
    if t >= MITTEN - 0.2:
        u = ease(span(t, MITTEN - 0.2, MITTEN + 0.4))
        d = span(t, MITTEN + 0.5, MITTEN + 1.4)
        tipx = 900 + 80 * math.sin(d * TAU) if d > 0 else 900
        tipy = GY - 760 - 80 * math.cos(d * TAU) if d > 0 else GY - 700
        mx, my = lerp(WR + 300, tipx, u), lerp(GY + 200, tipy, u)
        press = ease(span(t, HUG - 0.3, HUG + 0.2))
        mx, my = lerp(mx, 880, press), lerp(my, GY - 300, press)
        c.save()
        c.translate(mx, my)
        c.rotate(0.35 * (1 - press))
        s_ = 0.8 + 0.2 * press
        c.scale(s_, s_)
        cv.rrect(-80, 140, 160, 900, 40)                 # cuff and sleeve
        cv.fill("#C8324A")
        for q in range(4):
            cv.rrect(-80, 170 + q * 28, 160, 12, 6)
            cv.fill("#FFFFFF", 0.7)
        cv.ellipse(0, 40, 110, 140)                      # mitten
        c.set_source(cv.rgrad(-30, 0, 180, "#FF6A80", "#D93550", 1, 1))
        c.fill()
        cv.ellipse(-105, 80, 40, 66)                     # thumb
        cv.fill("#D93550")
        for q in range(5):                               # knit dots
            cv.ellipse(-50 + q * 25, 60 + (q % 2) * 20, 6, 6)
            cv.fill("#FFFFFF", 0.5)
        c.restore()
    c.restore()
    # the glass: fog patch and the drawings
    fog = ease(span(t, BREATH, BREATH + 0.5)) * (1 - 0.3 * span(t, HUG + 1.0, END))
    if fog > 0:
        c.save()
        c.translate(760, GY - 640)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 380)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.55 * fog)
        g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        c.set_source(g)
        c.arc(0, 0, 380, 0, TAU)
        c.fill()
        c.restore()
    def smiley(x, y, r, prog, col, w):
        if prog <= 0:
            return
        c.new_path()
        c.arc(x, y, r, -math.pi / 2, -math.pi / 2 + TAU * clamp(prog / 0.6))
        cv.stroke(col, w, 0.9)
        if prog > 0.65:
            for sd in (-1, 1):
                cv.ellipse(x + sd * r * 0.35, y - r * 0.2, w * 0.7, w * 0.9)
                cv.fill(col, 0.9)
        if prog > 0.8:
            c.new_path()
            c.arc(x, y + r * 0.05, r * 0.5, 0.2, math.pi - 0.2)
            cv.stroke(col, w, 0.9)
    smiley(690, GY - 620, 105, span(t, DRAW, DRAW + 1.2), "#FFFFFF", 15)
    # the mitten's answer from outside (mirrored, a little wobbly)
    smiley(900, GY - 760, 80, span(t, MITTEN + 0.5, MITTEN + 1.4), "#FFE6F0", 12)
    # frame, cross bars, the sill
    for x0, y0, w0, h0 in ((WL - 60, WT - 60, WR - WL + 120, 60), (WL - 60, WT, 60, GY - WT),
                           (WR, WT, 60, GY - WT), ((WL + WR) / 2 - 18, WT, 36, GY - WT - 380)):
        cv.rrect(x0, y0, w0, h0, 8)
        cv.fill("#FFFFFF")
    cv.rrect(WL - 120, GY, WR - WL + 240, 90, 20)
    c.set_source(cv.rgrad(500, GY + 20, 900, "#FFFFFF", "#E3D3C3", 1, 1))
    c.fill()
    cv.rrect(WL - 160, GY + 90, WR - WL + 320, 800, 0)
    cv.fill("#B87A52")
    # a mug and a little plant on the sill
    cv.rrect(900, GY - 150, 120, 150, 24)
    cv.fill("#5FA8D3")
    c.arc(1030, GY - 80, 36, -1.4, 1.4)
    cv.stroke("#5FA8D3", 16)
    for q in range(3):
        c.move_to(930 + q * 30, GY - 170)
        c.curve_to(920 + q * 30, GY - 220, 950 + q * 30, GY - 240, 940 + q * 30, GY - 290)
        cv.stroke("#FFFFFF", 7, 0.5 * (0.5 + 0.5 * math.sin(t * 2 + q)))
    # the jelly
    x, y = HX, GY
    face = dict(mouth="smile", look=(1, -0.3))
    sq, rot = 1.0, 0.0
    if FLAKE <= t < FLAKE + 2.0:                     # a snowflake lands on the glass in front of him
        face = dict(mouth="grin", look=(0.2, -1))
        rot = 0.15 * math.sin(t * 12)                # waves
        if t > FLAKE + 1.4:
            face = dict(mouth="o", wide=0.6, open_=0.3, look=(0.2, -1), brows=-0.4)
    if BIRD <= t < BIRD + 2.2:
        face = dict(mouth="grin", wide=0.5, look=(1, -0.2), squint=0.3)
        x = lerp(HX, HX + 150, ease(span(t, BIRD, BIRD + 0.6)))
        sq = 1 + 0.12 * math.sin(t * 14)
        if t > BIRD + 1.3:
            face = dict(mouth="o", wide=0.8, open_=0.5, look=(1, -1), brows=-0.5)
    if t >= BIRD + 2.2:
        x = lerp(HX + 150, HX, ease(span(t, BIRD + 2.2, SAD)))
    if t >= SAD:
        face = dict(mouth="sad", look=(0.2, 0.6), brows=-0.7, tear=ease(span(t, SAD + 0.3, SAD + 0.9)))
        sq = 0.88
    if t >= BREATH:
        face = dict(mouth="o", wide=0.2, open_=0.7, look=(1, -0.5))
        sq = 1.05
        x = lerp(HX, HX + 60, ease(span(t, BREATH, BREATH + 0.4)))
    if t >= DRAW:
        face = dict(mouth="smile", look=(1, -0.8), brows=-0.2)
        rot = 0.25 * math.sin(t * 6)
    if t >= MITTEN:
        face = dict(mouth="o", wide=1.0, open_=0.5, look=(1, -1))
        rot = 0.0
    if t >= MITTEN + 1.4:
        face = dict(mouth="grin", squint=1.0)
        sq = 1 + 0.1 * math.sin(t * 16) * math.exp(-(t - MITTEN - 1.4) * 2)
    if t >= HUG:
        x = lerp(HX + 60, 700, ease(span(t, HUG, HUG + 0.5)))
        face = dict(mouth="smile", squint=1.0)
        rot = 0.2 * ease(span(t, HUG, HUG + 0.5))
    jelly2(cv, x, y, 125, ICE, t, squash=sq, rot=rot, wob=0.3, face=face, ground=GY, alpha=0.9)
    # breath puffs
    if BREATH <= t < BREATH + 0.7:
        for q in range(5):
            a = span(t, BREATH + q * 0.08, BREATH + 0.6)
            cv.ellipse(x + 160 + 120 * a, GY - 200 - 60 * a + q * 10, 30 + 50 * a, 24 + 40 * a)
            cv.fill("#FFFFFF", 0.5 * (1 - a))
    # the snowflake on the glass, melting into a drop
    if FLAKE <= t < FLAKE + 2.0:
        u = span(t, FLAKE, FLAKE + 0.5)
        fx, fy = 520, lerp(WT + 300, GY - 480, ease(u))
        melt = span(t, FLAKE + 1.1, FLAKE + 1.6)
        c.save()
        c.translate(fx, fy + 200 * span(t, FLAKE + 1.6, FLAKE + 2.0))
        for q in range(6):
            c.save()
            c.rotate(q * TAU / 6 + t * 0.5)
            c.move_to(0, 0)
            c.line_to(0, -44 * (1 - melt))
            cv.stroke("#FFFFFF", 7)
            c.move_to(0, -26 * (1 - melt))
            c.line_to(-12 * (1 - melt), -36 * (1 - melt))
            cv.stroke("#FFFFFF", 5)
            c.restore()
        if melt > 0:
            cv.ellipse(0, 0, 14 * melt, 18 * melt)
            cv.fill("#DFF2FF", 0.8)
        c.restore()
    if t >= HUG + 0.5:                                   # a small heart between the two smileys
        a = ease(span(t, HUG + 0.5, HUG + 0.9))
        c.save()
        c.translate(800, GY - 520)
        c.scale(0.9 * a, 0.9 * a)
        c.move_to(0, 40)
        c.curve_to(-80, -10, -40, -80, 0, -40)
        c.curve_to(40, -80, 80, -10, 0, 40)
        cv.fill("#FF6F9A", 0.9)
        c.restore()
    c.restore()
    vignette(cv, 0.35)
    tries = (1 if t >= FLAKE + 1.6 else 0) + (1 if t >= BIRD + 1.6 else 0) + (1 if t >= MITTEN + 1.4 else 0)
    if t < SAD:
        head_t, col = "HE WANTS ONE FRIEND", "#FFFFFF"
    elif t < DRAW:
        head_t, col = "...NOBODY?", "#9FDCFF"
    elif t < MITTEN + 1.4:
        head_t, col = "ONE LAST TRY", "#FFFFFF"
    else:
        head_t, col = "FRIEND FOUND", "#FFD23F"
    pop_ = 1.0
    for tt in (SAD, DRAW, MITTEN + 1.4):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(80 * pop_) + 1, fill=col)
    cv.text("TRY " + "●" * tries + "○" * (3 - tries), W / 2, 280, 60, fill="#FFD23F" if tries == 3 else "#FFFFFF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=600, seed=41) * 0.025                           # soft wind
    mel = [76, 79, 81, 79, 76, 74, 72, 74]
    e = 0.36
    for q in range(int(SAD / e)):
        place(buf, tone(note(mel[q % 8]), 0.5, "bell", 0.08), 0.2 + q * e)
    place(buf, tone(1800, 0.2, "sine", 0.06, f_end=2400), FLAKE + 0.5)
    place(buf, tone(700, 0.5, "sine", 0.06, f_end=400), FLAKE + 1.2)      # melt
    for q in range(4):                                                     # bird chirps
        place(buf, tone(2600 + q * 200, 0.07, "sine", 0.07, f_end=3400), BIRD + 0.2 + q * 0.18)
    place(buf, whoosh(0.4, 0.2), BIRD + 1.3)
    sadmel = [69, 67, 64, 62]
    for q in range(4):
        place(buf, tone(note(sadmel[q]), 0.55, "bell", 0.08), SAD + q * 0.35)
    place(buf, noise(int(0.6 * SR), smooth=4, seed=3) * 0.1, BREATH)      # haaa
    for q in range(8):
        place(buf, tone(900 + q * 60, 0.12, "sine", 0.04), DRAW + q * 0.15)  # squeaky finger on glass
    place(buf, tone(400, 0.2, "sine", 0.1, f_end=800), MITTEN)
    for q in range(6):
        place(buf, tone(700 + q * 40, 0.12, "sine", 0.04), MITTEN + 0.5 + q * 0.15)
    place(buf, chord([note(72), note(76), note(79), note(84)], 1.8, "bell", 0.12), MITTEN + 1.4)
    warm = [72, 76, 79, 84, 83, 79, 81, 84]
    for q in range(8):
        place(buf, tone(note(warm[q]), 0.35, "mallet", 0.09), MITTEN + 1.6 + q * 0.22)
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
