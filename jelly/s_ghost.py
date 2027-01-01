"""WHICH DOOR IS SAFE? A haunted hallway, three doors, a 3-2-1 for the viewer. Round 1: Mint opens a door,
a spider drops (he dodges). Round 2: a door full of bats (he ducks). Round 3: the last door... a huge ghost: BOO!
Twist: the lights go out, Mint glows in the dark like a lime night-light, and the GHOST screams and runs.
Mint, pleased, walks on to the next door (loop)."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.4
GY = 1500
MINT = "#5FE36A"
DX = (240, 540, 840)
ROUNDS = [  # (start, chosen door, what is behind it)
    (0.0, 0, "spider"),
    (3.2, 2, "bats"),
    (6.3, 1, "ghost"),
]
META = dict(
    title="Which door is safe? The last one is a shock 👻",
    description="Three doors. One ghost. Pick one before he does... and watch what happens when the lights go out.",
    tags=["jelly", "which door", "ghost", "puzzle", "haunted house", "funny animation", "shorts"])


def round_at(t):
    r = 0
    for i, (t0, _, _) in enumerate(ROUNDS):
        if t >= t0:
            r = i
    return r


def hallway(cv, c, t, dark):
    # wall: deep purple wallpaper with a damask pattern, wainscot, floorboards
    g = cairo.LinearGradient(0, 0, 0, GY)
    g.add_color_stop_rgba(0, *hexc("#2B1A4A"))
    g.add_color_stop_rgba(1, *hexc("#4C2C6E"))
    c.rectangle(-600, -400, 2300, GY + 400)
    c.set_source(g)
    c.fill()
    for i in range(-4, 16):                          # diamond lattice wallpaper with small dots
        c.move_to(-600 + i * 160, -400)
        c.line_to(-600 + i * 160 + GY, GY)
        c.move_to(-600 + i * 160, -400)
        c.line_to(-600 + i * 160 - GY, GY)
    cv.stroke("#6A4696", 4, 0.3)
    for i in range(-4, 16):
        for j in range(-3, 12):
            cv.ellipse(-600 + i * 160 + (80 if j % 2 else 0), -400 + j * 80 + 40, 9, 9)
            cv.fill("#8A63B8", 0.35)
    c.rectangle(-600, GY - 300, 2300, 300)
    cv.fill("#3A2257")
    c.rectangle(-600, GY - 310, 2300, 18)
    cv.fill("#7A55A6")
    c.rectangle(-600, GY, 2300, 900)
    g = cairo.LinearGradient(0, GY, 0, GY + 700)
    g.add_color_stop_rgba(0, *hexc("#6B4226"))
    g.add_color_stop_rgba(1, *hexc("#2E1A10"))
    c.set_source(g)
    c.fill()
    for k in range(14):
        c.move_to(-600 + k * 180, GY)
        c.line_to(-900 + k * 260, GY + 900)
        cv.stroke("#3A2314", 5, 0.6)
    # candles in sconces between the doors: warm flickering light
    for x in (90, 390, 690, 990):
        fl = 0.85 + 0.15 * math.sin(t * 17 + x) * math.sin(t * 7 + x * 0.3)
        if not dark:
            c.set_source(cv.rgrad(x, 560, 360 * fl, "#FFB86B", "#FFB86B", 0.32, 0))
            c.rectangle(x - 400, 160, 800, 800)
            c.fill()
        cv.rrect(x - 16, 600, 32, 90, 8)
        cv.fill("#F2E6D0")
        if not dark:
            cv.ellipse(x, 585 + 3 * math.sin(t * 23 + x), 12, 24 * fl)
            cv.fill("#FFD23F")
            cv.ellipse(x, 592, 6, 12)
            cv.fill("#FFFFFF")
        cv.rrect(x - 36, 690, 72, 16, 8)
        cv.fill("#B08D57")
    # a crooked portrait with eyes that follow Mint
    c.save()
    c.translate(540, 360)
    c.rotate(0.06)
    cv.rrect(-150, -130, 300, 260, 12)
    cv.fill("#8A6A3A", keep=True)
    cv.stroke("#5A3F1C", 12)
    cv.rrect(-120, -100, 240, 200, 8)
    cv.fill("#2A3A4A")
    cv.ellipse(0, 20, 70, 80)
    cv.fill("#5A6A7A")
    c.restore()


def door(cv, x, open_k, col, t, label=None):
    c = cv.c
    w, h = 230, 520
    y0 = GY - h
    # the dark room behind
    cv.rrect(x - w / 2, y0, w, h, 100)
    cv.fill("#0C0716")
    # the door swings open (squashes toward its hinge)
    k = 1 - open_k
    if k > 0.02:
        c.save()
        c.translate(x - w / 2, 0)
        c.scale(k, 1)
        cv.rrect(0, y0, w, h, 100)
        c.set_source(cv.rgrad(w * 0.3, y0 + 150, 420, mix(col, "#FFFFFF", 0.25), mix(col, "#000000", 0.35), 1, 1))
        c.fill_preserve()
        cv.stroke("#1C1326", 7)
        for (py, ph) in ((y0 + 90, 160), (y0 + 290, 180)):
            cv.rrect(30, py, w - 60, ph, 30)
            cv.stroke(mix(col, "#000000", 0.45), 6)
        cv.ellipse(w - 40, y0 + h * 0.55, 14, 14)
        cv.fill("#FFD23F", keep=True)
        cv.stroke("#8A6A12", 3)
        c.restore()
    c.rectangle(x - w / 2 - 14, y0 - 10, 14, h + 10)
    c.rectangle(x + w / 2, y0 - 10, 14, h + 10)
    cv.fill("#1C1326", 0.6)


def spider(cv, x, y, t):
    c = cv.c
    c.move_to(x, GY - 520)
    c.line_to(x, y - 40)
    cv.stroke("#FFFFFF", 3, 0.7)
    for s in (-1, 1):
        for k in range(4):
            a = 0.5 + k * 0.35 + 0.15 * math.sin(t * 20 + k)
            c.move_to(x, y)
            c.line_to(x + s * 80 * math.cos(a - 0.6), y - 20 + 60 * math.sin(a - 0.6))
            c.line_to(x + s * 110 * math.cos(a), y + 40 * math.sin(a) + 20)
            cv.stroke("#1C1326", 8)
    cv.ellipse(x, y, 55, 48)
    cv.fill("#2A1E3A", keep=True)
    cv.stroke("#000000", 4)
    for s in (-1, 1):
        cv.ellipse(x + s * 20, y - 6, 14, 16)
        cv.fill("#FFFFFF")
        cv.ellipse(x + s * 20, y - 2, 6, 8)
        cv.fill("#1C1326")


def bat(cv, x, y, s, t, seed):
    c = cv.c
    f = math.sin(t * 30 + seed)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sd in (-1, 1):
        c.move_to(0, 0)
        c.curve_to(sd * 30, -40 * f, sd * 80, -30 * f, sd * 100, 10 * f)
        c.curve_to(sd * 70, 0, sd * 60, 20, sd * 40, 10)
        c.curve_to(sd * 30, 25, sd * 15, 15, 0, 10)
        cv.fill("#2A1E3A", keep=True)
        cv.stroke("#000000", 3)
    cv.ellipse(0, 5, 24, 22)
    cv.fill("#3A2A4E")
    for sd in (-1, 1):
        cv.ellipse(sd * 9, 0, 6, 6)
        cv.fill("#FFD23F")
    c.restore()


def ghost(cv, x, y, s, t, boo=0.0, scared=0.0, alpha=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(-180, 0)
    c.curve_to(-200, -300, -140, -520, 0, -520)
    c.curve_to(140, -520, 200, -300, 180, 0)
    for k in range(6):
        xx = 180 - (k + 1) * 60
        c.curve_to(xx + 40, 40 + 20 * math.sin(t * 9 + k), xx + 20, 50, xx, 0 + 30 * (k % 2))
    c.close_path()
    c.set_source(cv.rgrad(-50, -380, 520, "#FFFFFF", "#C9D6F2", alpha, alpha * 0.9))
    c.fill_preserve()
    cv.stroke("#7F8FC2", 6, alpha)
    for sd in (-1, 1):
        ex, ey = sd * 70, -330
        if scared > 0.5:
            cv.ellipse(ex, ey, 46, 56)
            cv.fill("#FFFFFF", alpha, keep=True)
            cv.stroke("#1C1326", 5, alpha)
            cv.ellipse(ex, ey + 6, 12, 14)
            cv.fill("#1C1326", alpha)
        else:
            cv.ellipse(ex, ey, 40, 52 + 10 * boo)
            cv.fill("#1C1326", alpha)
            c.move_to(ex - 44, ey - 70 + sd * 22 * boo)
            c.line_to(ex + 44, ey - 70 - sd * 22 * boo)
            cv.stroke("#1C1326", 12, alpha)
    if scared > 0.5:
        cv.ellipse(0, -190, 60, 90)
        cv.fill("#1C1326", alpha)
        for sd in (-1, 1):
            cv.ellipse(sd * 120, -250, 14, 24)
            cv.fill("#9FD8FF", alpha)
    else:
        mh = 40 + 110 * boo
        c.move_to(-90, -210)
        c.curve_to(-80, -210 + mh, 80, -210 + mh, 90, -210)
        c.close_path()
        cv.fill("#1C1326", alpha)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    r = round_at(t)
    t0, pick, what = ROUNDS[r]
    rt = t - t0
    dark = 9.45 <= t < 10.9
    # timeline inside a round: 0-1.2 count 3-2-1, 1.2-1.6 walk and open, 1.6-2.6 reveal, then reset
    count = 3 - int(rt / 0.4) if rt < 1.2 else 0
    open_k = ease(span(rt, 1.35, 1.6)) * (1 - ease(span(rt, 2.6, 2.95))) if r < 2 else ease(span(rt, 1.35, 1.55))
    # camera
    base = (540, GY - 420, 1.12)
    doorcam = (DX[pick], GY - 330, 1.55)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    if r < 2:
        cam = blend(base, doorcam, (rt - 1.2) / 0.3) if rt < 2.5 else blend(doorcam, base, (rt - 2.5) / 0.4)
    else:
        cam = blend(base, doorcam, (rt - 1.2) / 0.3)
        if t >= 7.9:                                  # BOO: punch in on the ghost
            cam = blend(doorcam, (DX[pick] - 80, GY - 380, 1.12), (t - 7.9) / 0.15)
        if t >= 10.9:
            cam = blend((DX[pick] - 80, GY - 380, 1.12), (DX[pick] + 150, GY - 380, 1.2), (t - 10.9) / 0.5)
    shake = 0.0
    for tt, amp in ((1.6, 14), (4.8, 16), (7.9, 40), (10.0, 24)):
        if tt <= t < tt + 0.35:
            shake = max(shake, amp * (1 - (t - tt) / 0.35))
    cm = Cam(cam[0], cam[1], cam[2], 0.02 * math.sin(t * 1.5), shake, t)
    c.save()
    cm.apply(c, 1.0)
    hallway(cv, c, t, dark)
    cols = ("#7A3FB0", "#2F8F86", "#B0413F")
    for i, x in enumerate(DX):
        ok = open_k if i == pick else 0.0
        door(cv, x, ok, cols[i], t)
    # what is behind the chosen door
    ox = DX[pick]
    if what == "spider" and open_k > 0.1:
        drop = ease(span(rt, 1.5, 1.75))
        spider(cv, ox, lerp(GY - 520, GY - 250, drop) + 20 * math.sin(t * 6), t)
    if what == "bats" and open_k > 0.1:
        u = span(rt, 1.5, 2.6)
        for k in range(9):
            a = k * 0.7
            bx = ox + (k - 4) * 40 * u * 6 + 30 * math.sin(t * 8 + k)
            by = GY - 300 - 600 * u * (0.5 + (k % 3) * 0.3) + 40 * math.sin(t * 11 + a)
            bat(cv, bx, by, 0.9 + (k % 3) * 0.3, t, k)
    if what == "ghost" and t >= 7.75:
        rise = eout(span(t, 7.75, 8.0))
        scared = 1.0 if t >= 10.0 else 0.0
        gx = ox
        gy = GY + 40 - 0 * rise
        gs = lerp(0.4, 1.35, rise)
        alpha = 1.0
        if t >= 10.0:                                  # runs (floats) away screaming
            gx = ox + 1400 * ease(span(t, 10.25, 10.9))
            gy = GY + 40 - 300 * ease(span(t, 10.25, 10.9))
        boo = 1.0 if 7.85 < t < 9.4 else 0.2
        if dark and t < 10.0:
            alpha = 0.25
        ghost(cv, gx, gy, gs, t, boo=boo, scared=scared, alpha=alpha)
    # Mint: stands mid hall, hops to the door, reacts
    mx = lerp(540, DX[pick], ease(span(rt, 1.2, 1.45)))
    if r < 2 and rt >= 2.6:
        mx = lerp(DX[pick], 540, ease(span(rt, 2.6, 3.0)))
    my = GY + 150
    hop = abs(math.sin(span(rt, 1.2, 1.45) * math.pi)) * 80
    face = dict(mouth="flat", look=(math.sin(t * 3) * 0.8, -0.4), brows=0.3)
    sq, rot = 1.0, 0.0
    if rt < 1.2:
        face = dict(mouth="o", wide=0.3, open_=0.2, look=(((rt * 2.5) % 3) - 1, -0.5), brows=0.2)
    if what == "spider" and 1.6 <= rt < 2.6:
        face = dict(mouth="o", wide=1.0, open_=0.8, look=(0, -1), brows=-0.6)
        mx += 160 * ease(span(rt, 1.65, 1.85))               # dodges sideways
        rot = -0.3 * math.sin(span(rt, 1.65, 2.3) * math.pi)
    if what == "bats" and 1.6 <= rt < 2.6:
        face = dict(mouth="o", wide=1.0, open_=0.7, look=(0, -1), brows=-0.6)
        sq = 0.55 + 0.1 * math.sin(t * 20)                  # ducks flat
    if what == "ghost":
        if 7.85 <= t < 9.45:
            face = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -1), brows=-0.8, sweat=span(t, 7.9, 9.4))
            sq = 0.8 + 0.08 * math.sin(t * 40)
            mx -= 300 * ease(span(t, 7.9, 8.1))
        if 9.45 <= t < 10.9:
            mx -= 300
            face = dict(mouth="o", wide=0.6, open_=0.3, look=(0.3, -0.8), brows=-0.2)
            if t >= 10.0:
                face = dict(mouth="grin", wide=0.3, look=(1, -0.5), brows=0.4)
        if t >= 10.9:
            face = dict(mouth="grin", look=(1, 0), brows=0.5)
            mx = DX[pick] - 300 + 520 * ease(span(t, 11.2, 12.2))
            hop = abs(math.sin(t * 8)) * 50
    if dark:
        # everything goes black except Mint's glow
        c.restore()
        c.save()
        c.set_source_rgba(0.02, 0.0, 0.05, 0.93 * ease(span(t, 9.45, 9.55)))
        c.paint()
        cm.apply(c, 1.0)
        c.set_source(cv.rgrad(mx, my - 120, 700, "#B7FF7A", "#5FE36A", 0.55, 0.0))
        c.rectangle(mx - 900, my - 1000, 1800, 1400)
        c.fill()
        if t >= 10.0:                                      # the ghost flees through the glow
            ghost(cv, ox + 1400 * ease(span(t, 10.25, 10.9)), GY + 40 - 300 * ease(span(t, 10.25, 10.9)), 1.35, t,
                  scared=1.0, alpha=0.9)
        elif t >= 9.6:
            ghost(cv, ox, GY + 40, 1.35, t, boo=0.0, scared=0.0, alpha=0.35)
    jelly2(cv, mx, my - hop, 125, MINT if not dark else "#8CFF7A", t, squash=sq, rot=rot, wob=0.3, face=face,
           ground=my if not dark else None, alpha=0.95)
    if dark:
        for k in range(8):
            a = k * TAU / 8 + t * 0.8
            cv.ellipse(mx + math.cos(a) * 210, my - 120 + math.sin(a) * 180, 8, 8)
            cv.fill("#D8FFB0", 0.6)
    c.restore()
    vignette(cv, 0.5)
    # HUD
    if t < 7.75:
        head_t, col = "WHICH DOOR IS SAFE?", "#FFFFFF"
    elif t < 9.45:
        head_t, col = "BOO!", "#FFFFFF"
    elif t < 10.0:
        head_t, col = "LIGHTS OUT...", "#B7FF7A"
    elif t < 10.9:
        head_t, col = "HE GLOWS!", "#B7FF7A"
    else:
        head_t, col = "NEXT DOOR!", "#FFD23F"
    pop_ = 1.0
    for tt in (7.75, 9.45, 10.0, 10.9):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(92 * pop_) + 1, fill=col)
    if t < 7.75:
        cv.text(f"ROUND {r + 1}/3", W / 2, 285, 58, fill="#FFD23F")
        if rt < 1.2:
            k = back(span(rt % 0.4, 0, 0.15))
            cv.text(str(max(1, count)), W / 2, 430, int(130 * k) + 1, fill="#FFFFFF")
        for i, x in enumerate(DX):                         # door letters, above the doors on the wall
            zx = W / 2 + (x - cm.cx) * cm.z + cm.sx
            zy = H * 0.55 + (GY - 600 - cm.cy) * cm.z + cm.sy
            if zy > 520:
                cv.text("ABC"[i], zx, zy, int(64 * cm.z), fill="#FFD23F")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=900, seed=9) * 0.05
    e = 60 / 108 / 2
    mel = [62, 65, 69, 68, 65, 62, 61, 62, 65, 69, 72, 71, 69, 65, 64, 62]
    t, k = 0.0, 0
    while t < END:
        quiet = 7.8 <= t < 8.3 or 9.45 <= t < 10.0
        if not quiet:
            up = 7 if t >= 10.0 else 0
            place(buf, tone(note(mel[k % 16] + up), 0.28, "pluck" if t < 10 else "mallet", 0.09), t)
            if k % 2 == 0:
                place(buf, tone(note([38, 38, 41, 37][(k // 4) % 4] - 12), 0.4, "bass", 0.2), t)
        t += e
        k += 1
    for (t0, _, what) in ROUNDS:
        for q in range(3):
            place(buf, tick(0.25), t0 + q * 0.4)
        place(buf, tone(220, 0.5, "sine", 0.1, f_end=320), t0 + 1.35)       # door creak
    place(buf, tone(1200, 0.3, "sine", 0.08, f_end=300), 1.55)              # spider drop
    place(buf, whoosh(0.3, 0.3), 1.65)
    for q in range(8):
        place(buf, tone(2400 + q * 80, 0.04, "square", 0.03), 4.7 + q * 0.09)   # bats
    place(buf, whoosh(0.7, 0.3), 4.7)
    place(buf, tone(160, 1.0, "square", 0.14, f_end=90), 7.85)              # BOO
    place(buf, bonk(0.6), 7.85)
    place(buf, tone(100, 0.2, "sine", 0.2, f_end=50), 9.45)                 # lights out
    place(buf, chord([note(76), note(79), note(83)], 0.6, "bell", 0.08), 9.7)    # glow
    place(buf, tone(900, 0.7, "square", 0.06, f_end=1800), 10.0)            # ghost scream
    place(buf, whoosh(0.6, 0.3), 10.25)
    place(buf, boing(0.3), 11.2)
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
