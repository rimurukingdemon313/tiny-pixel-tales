"""SHH... DON'T WAKE HIM. A dark kids' bedroom at night, a huge sleeping dog guards the last cookie on a rug.
Mint sneaks. Every squishy step fills a NOISE meter; he freezes when the dog stirs. A creaky floorboard, a
squeaky toy, a sneeze he holds in... the meter hits the top as he grabs the cookie: the dog's eyes snap open...
and it's a plush toy. A music box was making the snoring. Then the REAL dog's shadow looms behind him.
Shape: a stealth meter that rises and falls (not a count)."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.2
GY = 1500
MINT = "#5FE36A"
DOGX = 820
GRAB = 8.2
REAL = 10.0
META = dict(
    title="Shh... don't wake him 🐶",
    description="One cookie. One giant sleeping dog. Every step is a little too squishy.",
    tags=["jelly", "sneaking", "sleeping dog", "stealth", "funny animation", "twist ending", "shorts"])

STEPS = [0.8, 1.3, 1.8, 2.9, 3.4, 4.6, 5.1, 6.5, 7.0, 7.5]      # squish steps
FREEZES = [(2.2, 2.8, "stir"), (3.9, 4.5, "board"), (5.6, 6.4, "sneeze")]


def noise_level(t):
    lvl = 0.0
    for s in STEPS:
        if t >= s:
            lvl += 0.075
    for (a, b, kind) in FREEZES:
        if t >= a:
            lvl += {"stir": 0.0, "board": 0.18, "sneeze": 0.12}[kind]
        if t >= b:
            lvl -= 0.1                                    # holding still lets it fall a little
    lvl -= 0.05 * max(0.0, t - 0.5) * 0.2
    if t >= GRAB - 0.3:
        lvl = lerp(lvl, 1.0, ease(span(t, GRAB - 0.3, GRAB)))
    return clamp(lvl)


def room(cv, c, t):
    g = cairo.LinearGradient(0, -400, 0, GY)
    g.add_color_stop_rgba(0, *hexc("#1B1E4A"))
    g.add_color_stop_rgba(1, *hexc("#2E2A66"))
    c.rectangle(-900, -1200, 2900, GY + 1200)
    c.set_source(g)
    c.fill()
    # wallpaper with stars and moons
    for i in range(-6, 20):
        for j in range(-8, 14):
            x, y = i * 150 + (75 if j % 2 else 0), j * 140
            if (i + j) % 3 == 0:
                cv.ellipse(x, y, 10, 10)
                cv.fill("#FFE8A0", 0.25)
            else:
                cv.ellipse(x, y, 5, 5)
                cv.fill("#FFFFFF", 0.15)
    # the window with moonlight falling across the floor
    cv.rrect(-300, 200, 520, 640, 30)
    cv.fill("#0E1030", keep=True)
    cv.stroke("#5A4E8A", 16)
    cv.ellipse(-60, 420, 90, 90)
    cv.fill("#FFF3C0")
    c.move_to(-300, 840)
    c.line_to(220, 840)
    c.line_to(900, GY + 500)
    c.line_to(-100, GY + 500)
    c.close_path()
    cv.fill("#BFD4FF", 0.08)
    # a night light glowing
    cv.ellipse(1250, 1100, 40, 50)
    cv.fill("#FFD98A")
    c.set_source(cv.rgrad(1250, 1100, 500, "#FFD98A", "#FFD98A", 0.25, 0))
    c.rectangle(600, 500, 1300, 1400)
    c.fill()
    # floorboards and a round rug
    c.rectangle(-900, GY - 40, 2900, 1000)
    g = cairo.LinearGradient(0, GY - 40, 0, GY + 600)
    g.add_color_stop_rgba(0, *hexc("#5E3F2E"))
    g.add_color_stop_rgba(1, *hexc("#2E1E16"))
    c.set_source(g)
    c.fill()
    for k in range(16):
        c.move_to(-900 + k * 200, GY - 40)
        c.line_to(-1300 + k * 300, GY + 900)
        cv.stroke("#24160F", 5, 0.6)
    c.save()
    c.translate(DOGX - 100, GY + 60)
    c.scale(1, 0.25)
    for k, col in enumerate(("#8A4F8A", "#C27BA0", "#8A4F8A", "#E0A8C0")):
        cv.ellipse(0, 0, 720 - k * 150, 720 - k * 150)
        cv.fill(col)
    c.restore()
    # a music box on the shelf (the real source of the snoring)
    cv.rrect(1180, 700, 240, 24, 8)
    cv.fill("#8A5A3A")
    cv.rrect(1230, 600, 140, 100, 14)
    cv.fill("#E0A8C0", keep=True)
    cv.stroke("#8A4F8A", 5)
    c.save()
    c.translate(1300, 600)
    c.rotate(t * 2)
    c.rectangle(-4, -60, 8, 60)
    cv.fill("#FFD23F")
    c.restore()


def dog(cv, x, y, s, t, awake=0.0, plush=0.0, breathe=True):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    br = 1 + 0.04 * math.sin(t * 2.4) if breathe and plush < 0.5 else 1.0
    fur = "#C9905A"
    dark = "#8A5A30"
    cv.shadow(0, 10, 420, 50, 0.4)
    c.save()
    c.scale(1, br)
    cv.ellipse(0, -180, 420, 190)                           # body lying down
    c.set_source(cv.rgrad(-80, -260, 480, "#E8B27E", fur, 1, 1))
    c.fill_preserve()
    cv.stroke(dark, 8)
    c.restore()
    cv.ellipse(300, -40, 110, 50)                           # paws
    cv.ellipse(120, -30, 110, 50)
    cv.fill("#E8C49A", keep=True)
    cv.stroke(dark, 6)
    c.move_to(-400, -200)                                   # tail
    c.curve_to(-520, -260, -560, -140, -600, -200 + 30 * math.sin(t * 6) * awake)
    cv.stroke(fur, 46)
    cv.ellipse(330, -330, 200, 170)                         # head
    c.set_source(cv.rgrad(280, -400, 260, "#EEC08E", fur, 1, 1))
    c.fill_preserve()
    cv.stroke(dark, 8)
    for sd in (-1, 1):                                      # floppy ears
        c.save()
        c.translate(330 + sd * 170, -400)
        c.rotate(sd * 0.3)
        cv.ellipse(0, 60, 60, 120)
        cv.fill(dark, keep=True)
        cv.stroke("#5A3A1E", 5)
        c.restore()
    cv.ellipse(420, -280, 90, 60)                           # muzzle
    cv.fill("#F2D2A8", keep=True)
    cv.stroke(dark, 5)
    cv.ellipse(480, -300, 32, 24)
    cv.fill("#2A1E18")
    for sd in (-1, 1):
        ex, ey = 330 + sd * 80, -370
        if awake > 0.5 or plush > 0.5:
            if plush > 0.5:                                 # button eyes with a stitch
                cv.ellipse(ex, ey, 30, 30)
                cv.fill("#1C1326")
                for q in range(4):
                    a = q * math.pi / 2 + 0.6
                    c.move_to(ex + 8 * math.cos(a), ey + 8 * math.sin(a))
                    c.line_to(ex + 18 * math.cos(a), ey + 18 * math.sin(a))
                    cv.stroke("#FFFFFF", 3, 0.6)
            else:
                cv.ellipse(ex, ey, 36, 40)
                cv.fill("#FFFFFF", keep=True)
                cv.stroke("#1C1326", 4)
                cv.ellipse(ex - 10, ey + 4, 18, 20)
                cv.fill("#1C1326")
        else:
            c.move_to(ex - 34, ey)
            c.curve_to(ex - 10, ey + 18, ex + 10, ey + 18, ex + 34, ey)
            cv.stroke("#2A1E18", 7)
    if plush > 0.5:                                         # stitches and a tag
        for q in range(8):
            c.move_to(-300 + q * 80, -40)
            c.line_to(-280 + q * 80, -20)
            cv.stroke("#5A3A1E", 4)
        c.move_to(-200, -60)
        c.line_to(-220, 20)
        cv.stroke("#FFFFFF", 4)
        cv.rrect(-300, 20, 160, 80, 10)
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#BBBBBB", 3)
    c.restore()


def cookie(cv, x, y, s):
    c = cv.c
    cv.ellipse(x, y, 60 * s, 56 * s)
    c.set_source(cv.rgrad(x - 20 * s, y - 20 * s, 80 * s, "#F2C27A", "#C98A3A", 1, 1))
    c.fill_preserve()
    cv.stroke("#8A5A22", 4 * s)
    for k in range(6):
        cv.ellipse(x - 30 * s + (k * 23 % 60) * s, y - 25 * s + (k * 17 % 50) * s, 8 * s, 7 * s)
        cv.fill("#4A2A14")


def scene(t):
    cv = Canvas()
    c = cv.c
    lvl = noise_level(t)
    # Mint's sneaking path: left to the cookie at the dog's paws
    start, goal = -80, DOGX + 200
    progress = 0.0
    for s in STEPS:
        if t >= s:
            progress += 1.0 / len(STEPS)
    prev = max([s for s in STEPS if s <= t], default=None)
    if prev is not None and t - prev < 0.3:
        progress -= (1.0 / len(STEPS)) * (1 - ease((t - prev) / 0.3))
    mx = lerp(start, goal, clamp(progress))
    my = GY + 210
    sq, rot = 1.0, 0.0
    face = dict(mouth="flat", look=(1, 0), squint=0.3, brows=0.2)
    for s in STEPS:
        if s <= t < s + 0.25:                              # squish
            sq = 0.78 + 0.22 * ease((t - s) / 0.25)
            face = dict(mouth="o", wide=0.6, open_=0.3, look=(1, -0.2), brows=-0.4)
    for (a, b, kind) in FREEZES:
        if a <= t < b:
            sq = 1.0
            face = dict(mouth="flat", wide=1.0, look=(1, -0.3), brows=-0.6, sweat=span(t, a, b))
            if kind == "sneeze":
                k = span(t, a, b)
                sq = 1.0 + 0.25 * math.sin(k * math.pi)                # holding it in, swelling
                face = dict(mouth="flat", squint=1.0, brows=-0.7)
    grab = t >= GRAB
    if grab:
        mx = goal
        face = dict(mouth="o", wide=1.0, open_=0.8, look=(1, -0.5), brows=-0.8)
        if t >= GRAB + 0.9:
            face = dict(mouth="grin", look=(1, -0.2))
        if t >= REAL:
            face = dict(mouth="o", wide=1.0, open_=1.0, look=(-1, -0.6), brows=-0.8, sweat=1.0)
    # camera: low and close, drifting with Mint; push on the dog's eye; pull back for the real dog
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    follow = (mx * 0.55 + 360, GY - 220, 1.3)
    cam = follow
    if t < 0.8:
        cam = blend((DOGX, GY - 450, 1.1), follow, t / 0.8)
    for (a, b, kind) in FREEZES:
        if a <= t < b:
            focus = (DOGX + 330, GY - 330, 1.7) if kind != "sneeze" else (mx, GY + 20, 1.9)
            cam = blend(follow, focus, (t - a) / 0.15)
    if grab:
        cam = blend(follow, (DOGX + 360, GY - 380, 1.6), (t - GRAB) / 0.2)
        if t >= GRAB + 0.9:
            cam = blend((DOGX + 360, GY - 380, 1.6), (DOGX + 160, GY - 360, 1.15), (t - GRAB - 0.9) / 0.3)
        if t >= REAL:
            cam = blend((DOGX + 160, GY - 360, 1.15), (DOGX + 60, GY - 600, 0.8), (t - REAL) / 0.3)
    shake = 0.0
    if GRAB <= t < GRAB + 0.3:
        shake = 20 * (1 - (t - GRAB) / 0.3)
    if REAL <= t < REAL + 0.3:
        shake = 26 * (1 - (t - REAL) / 0.3)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    c.save()
    cm.apply(c, 1.0)
    room(cv, c, t)
    # a squeaky toy and the creaky board on the path
    cv.ellipse(DOGX - 520, GY + 70, 60, 30)
    cv.fill("#FFD23F", keep=True)
    cv.stroke("#B8890F", 4)
    if 3.9 <= t < 4.5:
        c.rectangle(DOGX - 300, GY + 30, 200, 20)
        cv.fill("#8A5A3A")
    # the dog and the cookie
    plush = 1.0 if t >= GRAB + 0.9 else 0.0
    awake = 1.0 if GRAB <= t < GRAB + 0.9 else 0.0
    stir = 0.0
    if 2.2 <= t < 2.8:
        stir = math.sin(span(t, 2.2, 2.8) * math.pi)
    c.save()
    c.translate(DOGX, GY + 60)
    c.rotate(-0.04 * stir)
    c.translate(-DOGX, -(GY + 60))
    dog(cv, DOGX, GY + 60, 1.0, t, awake=awake, plush=plush)
    c.restore()
    if plush:                                              # the tag reads PLUSH
        pass
    if not grab:
        cookie(cv, goal + 40, GY + 200, 1.0)
    jelly2(cv, mx, my, 120, MINT, t, squash=sq, rot=rot, wob=0.3, face=face, ground=my)
    if grab:
        cookie(cv, mx + 30, my - 250 - 20 * math.sin(t * 6), 0.9)
    # the real dog's shadow and head rising behind
    if t >= REAL - 0.3:
        k = eout(span(t, REAL - 0.3, REAL + 0.4))
        c.save()
        c.translate(DOGX - 150, GY - 200)
        c.scale(1.6, 1.6)
        cv.ellipse(0, -300 * k, 340, 300)
        cv.fill("#0A0818", 0.85 * k)
        for sd in (-1, 1):                                 # floppy ears: it's a dog
            cv.ellipse(sd * 330, -260 * k, 90, 190)
            cv.fill("#0A0818", 0.85 * k)
        cv.ellipse(0, -150 * k, 150, 110)                  # snout
        cv.fill("#151028", 0.9 * k)
        cv.ellipse(0, -200 * k, 50, 36)
        cv.fill("#000000", k)
        for sd in (-1, 1):
            cv.ellipse(sd * 110, -360 * k, 44, 50)
            cv.fill("#FFE066", k)
            cv.ellipse(sd * 110, -350 * k, 18, 24)
            cv.fill("#1C1326", k)
        tg = ease(span(t, REAL + 0.6, REAL + 0.9))
        if tg > 0.02:                                      # a big friendly tongue
            cv.ellipse(0, -100 * k, 90, 70 * tg)
            cv.fill("#FF6F8A")
        c.restore()
    c.restore()
    vignette(cv, 0.5)
    # Zzz letters over the dog's head (screen space via the camera)
    if t < GRAB:
        for k in range(3):
            u = (t * 0.6 + k / 3) % 1
            zx = W / 2 + (DOGX + 480 + 120 * u - cm.cx) * cm.z + cm.sx
            zy = H * 0.55 + (GY - 600 - 300 * u - cm.cy) * cm.z + cm.sy
            if zy > 420:
                cv.text("Z", zx, zy, int((40 + 40 * u) * cm.z), fill="#BFD4FF", alpha=1 - u)
    # HUD: a noise meter (fills and drains)
    if t < GRAB:
        head_t, col = "SHH... DON'T WAKE HIM", "#FFFFFF"
    elif t < GRAB + 0.9:
        head_t, col = "UH-OH", "#FF6F59"
    elif t < REAL:
        head_t, col = "...IT'S A PLUSH TOY?", "#FFD23F"
    else:
        head_t, col = "THEN WHO'S THAT?!", "#FF6F59"
    pop_ = 1.0
    for tt in (GRAB, GRAB + 0.9, REAL):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(84 * pop_) + 1, fill=col)
    if t < GRAB + 0.9:
        bx, by, bw = 140, 290, 800
        cv.rrect(bx - 6, by - 26, bw + 12, 52, 26)
        cv.fill("#0A0818", 0.6)
        cv.rrect(bx, by - 20, bw, 40, 20)
        cv.fill("#FFFFFF", 0.9)
        col_ = mix("#8BE36A", "#FF4F4F", lvl)
        cv.rrect(bx, by - 20, max(40, bw * lvl), 40, 20)
        cv.fill(col_)
        cv.text("NOISE", bx + 70, by, 30, fill="#1C1326", stroke="#FFFFFF", sw=3)
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    # music box lullaby (original) = the "snore" source; it plays until the grab
    mel = [76, 72, 74, 76, 79, 76, 74, 72, 74, 76, 74, 71, 72, 71, 69, 67]
    for k in range(int(GRAB / 0.45)):
        place(buf, tone(note(mel[k % 16] + 12), 0.5, "bell", 0.05), k * 0.45)
    for k in range(int(GRAB / 2.6) + 1):                              # snores
        place(buf, tone(90, 1.0, "square", 0.05, f_end=70), 0.3 + k * 2.6)
        place(buf, noise(int(0.6 * SR), smooth=30, seed=k) * 0.08 * np.hanning(int(0.6 * SR)), 1.4 + k * 2.6)
    for s in STEPS:
        place(buf, tone(700, 0.12, "sine", 0.1, f_end=300), s)        # squish
    place(buf, tone(120, 0.4, "sine", 0.15, f_end=90), 2.2)           # dog stirs
    place(buf, tone(180, 0.5, "square", 0.08, f_end=140), 3.9)        # creak
    place(buf, tone(1500, 0.15, "square", 0.06, f_end=1000), 4.05)    # toy squeak
    place(buf, tone(900, 0.4, "sine", 0.06, f_end=1400), 5.6)         # sneeze building
    place(buf, pop(0.5), GRAB)
    place(buf, tone(600, 0.4, "sine", 0.15, f_end=200), GRAB)
    e = 60 / 120 / 2
    for q in range(6):
        place(buf, tone(note([72, 76, 79, 84, 79, 76][q]), 0.2, "mallet", 0.1), GRAB + 0.9 + q * e)
    place(buf, tone(70, 1.0, "square", 0.12, f_end=50), REAL)          # big growl-ish
    place(buf, bonk(0.5), REAL)
    place(buf, tone(500, 0.5, "sine", 0.1, f_end=900), REAL + 0.7)     # happy whine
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
