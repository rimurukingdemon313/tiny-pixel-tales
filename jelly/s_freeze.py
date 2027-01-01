"""FREEZER ESCAPE: the freezer door opens and light pours in. Mint is frozen inside an ice cube. The door closes
in 6 seconds. He wiggles, the ice cracks, he breaks free, slips on the frost, gets buried by frozen peas, digs
out and dives through the last gap as the door slams. He made it! ...straight into a glass of iced lemonade.
Shape: a countdown timer escape, twist landing."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 10.6
GY = 1400                  # freezer shelf
MINT = "#5FE36A"
OPEN, C0, SHUT = 0.2, 1.0, 7.0            # door opens, countdown starts, door shut
CRACK = 2.5
SLIP = 3.2
PEAS = 4.1
DIVE = 6.3
OUT = 7.2
SPLASH = 8.4
GLASS_X = 2350
META = dict(
    title="6 seconds to escape the freezer 🧊",
    description="The freezer door is open. Mint is frozen in an ice cube. Six seconds. He makes it... somewhere.",
    tags=["jelly", "freezer", "ice", "escape", "countdown", "lemonade", "twist ending", "funny animation", "shorts"])


def door_gap(t):
    """how far the freezer door is open: 0 shut .. 1 open"""
    g = 0.85 + 0.15 * ease(span(t, OPEN, OPEN + 0.4))
    g *= 1 - ease(span(t, SHUT - 1.2, SHUT))
    return g


def mint(t):
    x, y, sq, rot = 540, GY, 1.0, 0.0
    face = dict(mouth="flat", look=(1, 0), squint=0.6, brows=-0.3)
    col = "#A6E8C0"                                  # frosty pale before the crack
    if t < CRACK:
        rot = 0.08 * math.sin(t * 30) * span(t, 1.0, CRACK)
        face = dict(mouth="o", wide=0.6, open_=0.2, look=(1, 0), brows=-0.6, sweat=0.0)
    else:
        col = MINT if t > CRACK + 0.6 else "#A6E8C0"
        face = dict(mouth="o", wide=0.8, open_=0.5, look=(1, 0), brows=-0.6)
        x = lerp(540, 700, ease(span(t, CRACK, SLIP)))
    if SLIP <= t < PEAS:
        u = span(t, SLIP, PEAS)
        x = 700 + 120 * u
        rot = u * TAU * 2
        face = dict(mouth="o", wide=1.0, open_=0.6, look=(0, 1), brows=-0.6)
    if PEAS <= t < DIVE - 0.6:
        x = 820
        face = dict(mouth="flat", squint=1.0, brows=-0.6)
        sq = 0.75 + 0.25 * span(t, PEAS + 0.8, DIVE - 0.6)
    if t >= DIVE - 0.6:
        u = span(t, DIVE - 0.6, DIVE)
        x = lerp(820, 1050, ease(u))
        face = dict(mouth="o", wide=1.0, open_=0.6, look=(1, 0), brows=-0.8, sweat=1.0)
    if t >= DIVE:
        u = span(t, DIVE, SPLASH)
        x = lerp(1050, GLASS_X, u)
        y = GY - 620 * math.sin(u * math.pi) + 300 * u
        rot = u * TAU * 1.5
        face = dict(mouth="grin", squint=0.6, look=(1, 0)) if t < SPLASH - 0.4 else dict(mouth="o", wide=1.0, open_=0.8, look=(0, 1))
        sq = 1.0
    if t >= SPLASH:
        w = t - SPLASH
        x = GLASS_X
        y = GY + 300 + 40 * math.sin(w * 3)
        rot = 0.15 * math.sin(w * 2)
        face = dict(mouth="o", wide=0.6, open_=0.4, look=(0.5, -0.5), brows=-0.6, sweat=0.0)
        if w > 1.0:
            face = dict(mouth="flat", squint=0.6, brows=-0.7, look=(1, -0.3))
        col = lerp_col(MINT, "#A6E8C0", span(t, SPLASH + 0.6, SPLASH + 2.0))
    return x, y, sq, rot, face, col


def lerp_col(a, b, u):
    return mix(a, b, clamp(u))


def ice_block(cv, c, x, y, crack):
    c.save()
    c.translate(x, y)
    cv.rrect(-170, -320, 340, 330, 40)
    c.set_source(cv.rgrad(-60, -200, 360, "#FFFFFF", "#BFE8FF", 0.55, 0.35))
    c.fill()
    cv.rrect(-170, -320, 340, 330, 40)
    cv.stroke("#FFFFFF", 6, 0.8)
    cv.rrect(-140, -300, 60, 200, 30)
    cv.fill("#FFFFFF", 0.35)
    for q in range(int(crack * 8)):                  # cracks spread
        a = q * 0.9 + 0.4
        c.move_to(0, -150)
        c.line_to(120 * math.cos(a), -150 + 120 * math.sin(a))
        c.line_to(170 * math.cos(a + 0.2), -150 + 170 * math.sin(a + 0.2))
        cv.stroke("#FFFFFF", 5, 0.9)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    x, y, sq, rot, face, col = mint(t)
    gap = door_gap(t)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (x * 0.5 + 330, GY - 260, 1.6)
    if t >= DIVE - 0.2:
        cam = blend(cam, (x, GY - 420, 0.9), (t - DIVE + 0.2) / 0.6)
    if t >= OUT:
        cam = (lerp(x, GLASS_X, span(t, OUT, SPLASH)), GY - 250, lerp(0.9, 1.35, ease(span(t, OUT, SPLASH + 0.4))))
    if t >= SPLASH:
        cam = (GLASS_X, GY + 100, 1.35 + 0.15 * ease(span(t, SPLASH, SPLASH + 1.0)))
    shake = 0.0
    for th, amp in ((CRACK, 14), (PEAS, 18), (SHUT, 30), (SPLASH, 22)):
        if th <= t < th + 0.3:
            shake = max(shake, amp * (1 - (t - th) / 0.3))
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # freezer inside: icy blue, dark until the door opens
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#CBEFFF"))
    g.add_color_stop_rgba(1, *hexc("#7FC3E8"))
    c.set_source(g)
    c.paint()
    c.save()                                         # back of the freezer: a wire rack and frozen boxes
    cm.apply(c, 0.7)
    for k in range(8):
        bx0 = -300 + k * 240
        cv.rrect(bx0, GY - 1150, 200, 260, 20)
        cv.fill(["#FFB0C8", "#9FD3FF", "#FFE08A", "#B8F0A8"][k % 4], 0.75)
        cv.rrect(bx0 + 30, GY - 1100, 140, 60, 12)
        cv.fill("#FFFFFF", 0.6)
    c.move_to(-600, GY - 880)
    c.line_to(2000, GY - 880)
    cv.stroke("#FFFFFF", 14, 0.9)
    for k in range(30):
        c.move_to(-600 + k * 80, GY - 880)
        c.line_to(-600 + k * 80, GY - 820)
        cv.stroke("#FFFFFF", 6, 0.7)
    for k in range(40):                              # frost crystals on the back wall
        fx = (k * 173) % 1800 - 400
        fy = GY - 1700 + (k * 97) % 700
        cv.ellipse(fx, fy, 30 + k % 3 * 20, 12)
        cv.fill("#FFFFFF", 0.5)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    FR = 1180                                        # freezer right wall / door line
    # the kitchen outside (right of the door line): warm
    c.rectangle(FR, -3000, 4000, 6000)
    g = cairo.LinearGradient(0, GY - 1500, 0, GY + 800)
    g.add_color_stop_rgba(0, *hexc("#FFE3B8"))
    g.add_color_stop_rgba(1, *hexc("#F2B27A"))
    c.set_source(g)
    c.fill()
    for k in range(5):                               # kitchen tiles
        for q in range(6):
            cv.rrect(FR + 120 + k * 260, GY - 1300 + q * 200, 240, 180, 16)
            cv.fill("#FFFFFF", 0.35)
    cv.rrect(FR + 60, GY + 380, 3000, 900, 0)        # kitchen counter
    cv.fill("#C98456")
    # the lemonade glass on the counter
    gx, gy = GLASS_X, GY + 380
    cv.rrect(gx - 230, gy - 560, 460, 560, 40)
    cv.fill("#FFE86A", 0.55)
    for q in range(5):                               # ice cubes in the lemonade
        ix = gx - 150 + q * 75
        iy = gy - 460 + (q % 2) * 90 + 20 * math.sin(t * 2 + q)
        cv.rrect(ix - 55, iy - 55, 110, 110, 20)
        cv.fill("#FFFFFF", 0.5)
    c.save()                                         # lemon slice
    c.translate(gx + 180, gy - 560)
    cv.ellipse(0, 0, 100, 100)
    cv.fill("#FFD23F")
    for q in range(8):
        c.move_to(0, 0)
        c.line_to(80 * math.cos(q * TAU / 8), 80 * math.sin(q * TAU / 8))
        cv.stroke("#FFF3B0", 6)
    c.restore()
    c.move_to(gx + 60, gy - 900)                     # straw
    c.line_to(gx + 130, gy - 100)
    cv.stroke("#FF6F8A", 30)
    # freezer: frost on the walls, shelf, frozen food
    cv.rrect(-400, GY, FR + 400, 900, 0)
    cv.fill("#EAF8FF")
    for k in range(30):
        fx = (k * 97) % (FR + 300) - 300
        cv.ellipse(fx, GY + 10, 50 + k % 4 * 20, 14)
        cv.fill("#FFFFFF", 0.8)
    cv.rrect(-300, GY - 700, 360, 700, 30)           # box of ice cream
    cv.fill("#FF9FC0")
    cv.rrect(-260, GY - 600, 280, 120, 20)
    cv.fill("#FFFFFF", 0.7)
    # the peas bag: falls at PEAS
    pb = ease(span(t, PEAS - 0.3, PEAS))
    bx, by = 820, lerp(GY - 1300, GY - 180, pb)
    c.save()
    c.translate(bx, by)
    c.rotate(0.3 * (1 - pb))
    cv.rrect(-160, -160, 320, 220, 50)
    cv.fill("#5FBF5A")
    cv.rrect(-100, -120, 200, 80, 20)
    cv.fill("#FFFFFF", 0.8)
    c.restore()
    if PEAS <= t < PEAS + 1.6:                       # peas bounce everywhere
        for q in range(16):
            a = t - PEAS
            px = 820 + (q - 8) * 50 * (1 + a)
            py = GY - 40 - abs(math.sin(a * 6 + q)) * 160 * math.exp(-a)
            cv.ellipse(px, py, 20, 20)
            cv.fill("#7BE08F")
    # the ice tray and the block
    cv.rrect(300, GY - 60, 520, 60, 14)
    cv.fill("#DFF3FF")
    crack = span(t, 1.0, CRACK)
    if t < CRACK:
        jelly2(cv, x, y - 40, 110, col, t, squash=sq, rot=rot, wob=0.0, face=face, alpha=0.85)
        ice_block(cv, c, 540, GY - 30, crack)
    else:
        for q in range(6):                           # shards fly
            a = t - CRACK
            if a < 1.0:
                sx = 540 + (q - 3) * 90 * (1 + 3 * a)
                sy = GY - 200 - 400 * a + 900 * a * a
                c.save()
                c.translate(sx, sy)
                c.rotate(q + a * 8)
                cv.rrect(-40, -40, 80, 80, 14)
                cv.fill("#DFF3FF", 0.8)
                c.restore()
        if t < OUT + 0.2 or t >= SPLASH:
            pass
        jelly2(cv, x, y if t < SPLASH else y, 110, col, t, squash=sq, rot=rot, wob=0.3, face=face,
               ground=GY if t < DIVE else None, alpha=0.9)
        if t >= SPLASH:                              # front of the glass over him, lemonade surface
            cv.rrect(gx - 230, gy - 470, 460, 470, 40)
            cv.fill("#FFE86A", 0.35)
            c.move_to(gx - 230, gy - 470)
            for q in range(24):
                c.line_to(gx - 230 + q * 20, gy - 470 + 8 * math.sin(q + t * 5))
            cv.stroke("#FFF6B0", 6, 0.9)
            for q in range(3):
                ix = gx - 120 + q * 120
                cv.rrect(ix - 50, gy - 520 + 20 * math.sin(t * 2 + q), 100, 100, 20)
                cv.fill("#FFFFFF", 0.55)
    droplets(cv, GLASS_X, GY - 90, "#FFE86A", SPLASH, t, n=12, r=20, seed=71)
    # the door: swings from the right, its edge sweeps across the door line
    dx = FR + (1 - gap) * 0 - 20
    door_w = 1400 * (1 - gap)
    cv.rrect(FR - door_w, GY - 2200, door_w + 40, 3200, 30)
    cv.fill("#F4F7FB")
    if door_w > 10:
        cv.rrect(FR - door_w, GY - 2200, 50, 3200, 20)
        cv.fill("#C9D3DE")
    # light from the opening
    if gap > 0:
        c.move_to(FR, GY - 1500)
        c.line_to(FR, GY + 400)
        c.line_to(FR - 900 * gap, GY + 400)
        c.line_to(FR - 400 * gap, GY - 1500)
        c.close_path()
        cv.fill("#FFF3D0", 0.22 * gap)
    c.restore()
    vignette(cv, 0.35)
    left = max(0, math.ceil(6 - (t - C0))) if t >= C0 else 6
    if t < DIVE:
        head_t, col_ = "DOOR CLOSES IN", "#FFFFFF"
    elif t < OUT + 0.3:
        head_t, col_ = "MADE IT!", "#FFD23F"
    elif t < SPLASH:
        head_t, col_ = "MADE IT!", "#FFD23F"
    else:
        head_t, col_ = "...STILL COLD.", "#9FDCFF"
    pop_ = 1.0
    for tt in (DIVE, SPLASH):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(88 * pop_) + 1, fill=col_)
    if t < DIVE:
        bump = 1.25 if (t >= C0 and (t - C0) % 1.0 < 0.15) else 1.0
        cv.text(str(left), W / 2, 310, int(130 * bump), fill="#FF6F59" if left <= 2 else "#FFFFFF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=400, seed=12) * 0.03                           # freezer hum
    place(buf, tone(200, 0.5, "sine", 0.1, f_end=260), OPEN)               # door seal pops
    for s_ in range(6):                                                    # countdown ticks, getting tense
        place(buf, tone(note(84 - s_), 0.12, "square", 0.08), C0 + s_)
        place(buf, tone(note(48), 0.2, "bass", 0.14), C0 + s_)
        place(buf, tone(note(55), 0.2, "bass", 0.1), C0 + s_ + 0.5)
    for q in range(5):
        place(buf, tone(1600 + q * 300, 0.05, "sine", 0.05), 1.2 + q * 0.25)   # ice creaks
    place(buf, pop(0.6), CRACK)
    place(buf, noise(int(0.3 * SR), smooth=1, seed=4) * 0.2, CRACK)       # shatter
    place(buf, whoosh(0.5, 0.2), SLIP)
    place(buf, tone(500, 0.6, "sine", 0.1, f_end=1200), SLIP)
    place(buf, bonk(0.4), PEAS)
    for q in range(12):
        place(buf, tone(900 + q * 70, 0.04, "sine", 0.05), PEAS + 0.1 + q * 0.07)   # peas
    place(buf, whoosh(0.6, 0.3), DIVE)
    place(buf, tone(70, 0.5, "square", 0.2, f_end=40), SHUT)              # door thud
    place(buf, chord([note(72), note(76), note(79)], 0.8, "bell", 0.12), OUT - 0.3)
    place(buf, pop(0.7), SPLASH)
    for q in range(10):
        place(buf, tone(400 + q * 70, 0.07, "sine", 0.06, f_end=700), SPLASH + 0.1 + q * 0.08)
    for q in range(5):                                                     # clinking ice
        place(buf, tone(3000 + q * 200, 0.08, "bell", 0.04), SPLASH + 0.8 + q * 0.5)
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
