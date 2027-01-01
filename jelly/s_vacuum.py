"""HIDE FROM THE ROBOT: a robot vacuum patrols the living room, its red eye scanning. Mint hides: behind a cushion
(the robot bumps it), in a slipper (it sniffs it), under the rug (a lump gives him away). Nowhere left. It corners
him, its lid opens... and he ends up riding on top of it around the room, grinning. Shape: hide and seek rounds,
a villain that turns into a ride."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.0
GY = 1500
MINT = "#5FE36A"
SPOTS = [(1.2, 250, "cushion"), (3.6, 800, "slipper"), (6.0, 470, "rug")]   # (time he hides, x, kind)
CAUGHT = 8.3
RIDE = 9.2
META = dict(
    title="Hide from the robot vacuum! 🤖 (3 hiding spots)",
    description="It beeps. It bumps. It never stops looking. Mint has three places to hide and one very bad idea.",
    tags=["jelly", "robot vacuum", "hide and seek", "living room", "twist ending", "funny animation", "shorts"])


def robot_x(t):
    keys = [(0, -300), (1.0, 100), (2.4, 250), (3.2, 420), (4.6, 800), (5.6, 1000), (7.0, 760), (CAUGHT, 760)]
    for (t0, x0), (t1, x1) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            return lerp(x0, x1, ease((t - t0) / (t1 - t0)))
    if t >= RIDE:                                    # circles the room with Mint on top
        return 540 + 330 * math.sin((t - RIDE) * 2.2)
    return keys[-1][1]


def mint(t):
    x, y, sq, rot, hidden = 540, GY, 1.0, 0.0, False
    face = dict(mouth="o", wide=0.8, open_=0.4, look=(-1, 0), brows=-0.5)
    prev = (540, 0.0)
    for k, (th, hx, kind) in enumerate(SPOTS):
        if t >= th - 0.5:
            u = span(t, th - 0.5, th)
            x = lerp(prev[0], hx, ease(u))
            y = GY - 160 * math.sin(u * math.pi)
            sq = 1.1 if u < 1 else 1.0
            hidden = u >= 1
            face = dict(mouth="o", wide=1.0, open_=0.5, look=(1 if hx > prev[0] else -1, 0), brows=-0.6, sweat=1.0)
            if u >= 1:
                face = dict(mouth="flat", squint=0.7, brows=-0.5, sweat=1.0, look=(-1, 0))
        prev = (hx, th)
    if t >= SPOTS[2][0] + 1.6:                       # out from the rug, cornered
        u = span(t, SPOTS[2][0] + 1.6, SPOTS[2][0] + 2.0)
        x = lerp(470, 560, ease(u))
        y = GY - 220 * math.sin(u * math.pi)
        hidden = False
        face = dict(mouth="o", wide=1.0, open_=0.9, look=(-1, 0), brows=-0.8, sweat=1.0)
    if t >= CAUGHT:
        u = span(t, CAUGHT, RIDE)
        rx = robot_x(t)
        x = lerp(560, rx, ease(u))
        y = lerp(GY, GY - 150, ease(u)) - 260 * math.sin(u * math.pi)
        rot = u * TAU
        face = dict(mouth="o", wide=1.0, open_=0.8, look=(0, -1))
    if t >= RIDE:
        x = robot_x(t)
        y = GY - 150
        rot = -0.25 * math.cos((t - RIDE) * 2.2)
        face = dict(mouth="grin", squint=0.8, look=(1 if math.cos((t - RIDE) * 2.2) > 0 else -1, 0))
        sq = 1 + 0.06 * math.sin(t * 20)
    return x, y, sq, rot, face, hidden


def robot(cv, c, x, t, lid=0.0, scan=True):
    c.save()
    c.translate(x, GY)
    cv.shadow(0, 6, 240, 30, 0.35)
    cv.ellipse(0, -60, 230, 70)
    c.set_source(cv.rgrad(-60, -90, 300, "#5A5F72", "#1E2030", 1, 1))
    c.fill()
    cv.rrect(-230, -70, 460, 60, 30)
    cv.fill("#2A2D3E")
    cv.ellipse(0, -120, 200, 52)                     # top
    c.set_source(cv.rgrad(-40, -140, 260, "#7A8098", "#3A3E52", 1, 1))
    c.fill()
    if lid > 0:                                      # the top hatch opens like a smile
        c.save()
        c.translate(0, -120)
        c.rotate(-0.6 * lid)
        cv.ellipse(60, -20 * lid, 110, 30)
        cv.fill("#8A90A8")
        c.restore()
    # the eye: a red scanning light, later happy blue
    ex = 90 * math.sin(t * 3) if scan else 0
    col = "#FF3048" if scan else "#5FD3FF"
    cv.ellipse(ex, -132, 46, 20)
    cv.fill(col)
    cv.ellipse(ex, -132, 80, 34)
    cv.fill(col, 0.25)
    for sd in (-1, 1):                               # side brushes spin
        c.save()
        c.translate(sd * 190, -20)
        c.rotate(t * 14 * sd)
        for q in range(3):
            c.move_to(0, 0)
            c.line_to(70 * math.cos(q * TAU / 3), 20 * math.sin(q * TAU / 3))
            cv.stroke("#C9D3DE", 6)
        c.restore()
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    x, y, sq, rot, face, hidden = mint(t)
    rx = robot_x(t)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = ((x + rx) / 2, GY - 330, 1.25)
    if t >= CAUGHT - 0.6:
        cam = blend(cam, (660, GY - 380, 1.5), (t - CAUGHT + 0.6) / 0.4)
    if t >= RIDE:
        cam = blend((660, GY - 380, 1.5), (540, GY - 460, 1.05), (t - RIDE) / 0.6)
    shake = 0.0
    for th, amp in ((SPOTS[0][0] + 1.5, 14), (CAUGHT, 18)):
        if th <= t < th + 0.3:
            shake = max(shake, amp * (1 - (t - th) / 0.3))
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # living room: warm wallpaper, a sofa and a lamp far behind
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#8FD0C4"))
    g.add_color_stop_rgba(1, *hexc("#5FA89C"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.55)
    for k in range(-4, 12):                          # wallpaper stripes
        cv.rrect(-800 + k * 160, -2000, 60, 4000, 0)
        cv.fill("#FFFFFF", 0.12)
    cv.rrect(-200, GY - 900, 1500, 420, 120)         # sofa
    cv.fill("#E8705A")
    cv.rrect(-260, GY - 700, 1620, 260, 100)
    cv.fill("#D85E48")
    c.move_to(1500, GY - 500)                        # lamp
    c.line_to(1500, GY - 1400)
    cv.stroke("#2A2D3E", 14)
    c.move_to(1380, GY - 1400)
    c.line_to(1620, GY - 1400)
    c.line_to(1560, GY - 1600)
    c.line_to(1440, GY - 1600)
    c.close_path()
    cv.fill("#FFD68A")
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    # floor
    cv.rrect(-2000, GY, 6000, 1400, 0)
    g = cairo.LinearGradient(0, GY, 0, GY + 700)
    g.add_color_stop_rgba(0, *hexc("#C98E5E"))
    g.add_color_stop_rgba(1, *hexc("#8A5A36"))
    c.set_source(g)
    c.fill()
    for k in range(12):
        c.move_to(-2000, GY + 80 + k * 90)
        c.line_to(4000, GY + 80 + k * 90)
        cv.stroke("#7A4A2A", 3, 0.3)
    # the rug with a lump when he's under it
    lump = 1.0 if (SPOTS[2][0] <= t < SPOTS[2][0] + 1.6) else 0.0
    c.save()
    c.translate(470, GY + 10)
    c.move_to(-330, 0)
    c.curve_to(-140, 0, -140, -160 * lump, 0, -170 * lump)
    c.curve_to(140, -160 * lump, 140, 0, 330, 0)
    c.line_to(330, 30)
    c.line_to(-330, 30)
    c.close_path()
    cv.fill("#6F5BD6")
    for q in range(5):
        c.move_to(-300 + q * 150, 30)
        c.line_to(-300 + q * 150, 60)
        cv.stroke("#E9E2F7", 8)
    c.restore()
    # the cushion on the floor at the left
    cush_push = 60 * math.exp(-((t - SPOTS[0][0] - 1.5) * 6) ** 2) if t > SPOTS[0][0] else 0
    c.save()
    c.translate(250 + cush_push, GY)
    cv.rrect(-170, -260, 340, 260, 80)
    c.set_source(cv.rgrad(-50, -180, 300, "#FFD68A", "#F2A93D", 1, 1))
    c.fill()
    c.restore()
    # Mint (behind the cushion / inside the slipper / under the rug when hiding)
    vis = not hidden
    if hidden and SPOTS[0][0] <= t < SPOTS[1][0] - 0.5:   # peeks over the cushion
        jelly2(cv, 250 + cush_push, GY - 190 + 40 * math.sin(t * 3) ** 8, 90, MINT, t, wob=0.3,
               face=dict(mouth="flat", squint=0.5, brows=-0.5, look=(-1, 0)))
    if vis:
        jelly2(cv, x, y, 110, MINT, t, squash=sq, rot=rot, wob=0.3, face=face, ground=GY if t < CAUGHT else None)
    # the slipper: drawn over him
    c.save()
    c.translate(800, GY)
    sniff = 0.06 * math.sin(t * 20) if SPOTS[1][0] + 1.0 < t < SPOTS[1][0] + 2.0 else 0
    c.rotate(sniff)
    cv.rrect(-200, -120, 400, 120, 60)
    cv.fill("#FF86B8")
    cv.rrect(-40, -170, 240, 110, 50)
    cv.fill("#FFB0D2")
    for q in range(3):
        cv.ellipse(60 + q * 40, -150, 16, 16)
        cv.fill("#FFFFFF", 0.8)
    if hidden and SPOTS[1][0] <= t < SPOTS[2][0] - 0.5:     # eyes peeking from the slipper
        for sd in (-1, 1):
            cv.ellipse(120 + sd * 26, -135, 12, 14)
            cv.fill("#FFFFFF")
            cv.ellipse(120 + sd * 26 - 4, -135, 6, 8)
            cv.fill("#1C1326")
    c.restore()
    lid = ease(span(t, CAUGHT - 0.3, CAUGHT + 0.2)) * (1 - ease(span(t, RIDE, RIDE + 0.3)))
    robot(cv, c, rx, t, lid=lid, scan=t < RIDE)
    if t >= RIDE:                                    # redraw him on top, riding
        jelly2(cv, x, y, 110, MINT, t, squash=sq, rot=rot, wob=0.3, face=face)
        for q in range(6):                           # dust trail
            a = ((t - RIDE) * 2 + q * 0.3) % 1.8
            cv.ellipse(robot_x(t - a * 0.3) - 40, GY - 20, 40 + 40 * a, 20 + 14 * a)
            cv.fill("#FFFFFF", 0.35 * (1 - a / 1.8))
    # "?" over the robot when it loses him, "!" when it finds him
    if t < CAUGHT:
        for th, _, _ in SPOTS:
            a = span(t, th + 0.6, th + 1.4)
            if 0 < a < 1:
                cv.text("", 0, 0, 1)
                c.save()
                c.translate(rx, GY - 330 - 30 * a)
                c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
                c.set_font_size(120)
                c.move_to(-34, 0)
                c.set_source_rgba(1, 1, 1, 1 - a)
                c.show_text("?")
                c.restore()
    if CAUGHT - 0.6 <= t < CAUGHT + 0.2:
        c.save()
        c.translate(rx, GY - 340)
        c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(150)
        c.move_to(-24, 0)
        c.set_source_rgba(1, 0.3, 0.3, 1)
        c.show_text("!")
        c.restore()
    c.restore()
    vignette(cv, 0.3)
    left = 3 - sum(1 for th, _, _ in SPOTS if t >= th + 1.6)
    if t < CAUGHT - 0.6:
        head_t, col = "HIDE FROM THE ROBOT", "#FFFFFF"
    elif t < RIDE:
        head_t, col = "FOUND YOU!", "#FF6F59"
    else:
        head_t, col = "...NEW CAR!", "#FFD23F"
    pop_ = 1.0
    for tt in (CAUGHT - 0.6, RIDE):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(86 * pop_) + 1, fill=col)
    if t < CAUGHT - 0.6:
        cv.text(f"SPOTS LEFT: {left}", W / 2, 285, 66, fill="#FFD23F" if left > 1 else "#FF6F59")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    hum = np.sin(np.arange(n) / SR * TAU * 95) * 0.03 + noise(n, smooth=2, seed=5) * 0.02
    hum[int(RIDE * SR):] *= 0.6
    buf += hum                                                            # vacuum hum
    e = 60 / 118 / 2
    walk = [48, 51, 53, 55, 53, 51, 48, 46]
    for q in range(int((CAUGHT - 0.3) / e)):
        place(buf, tone(note(walk[q % 8]), 0.14, "pluck", 0.14), q * e)
    for q in range(int(CAUGHT / 0.9)):                                    # scanner beeps
        place(buf, tone(1500, 0.05, "square", 0.04), 0.4 + q * 0.9)
    for th, _, kind in SPOTS:
        place(buf, boing(0.15), th - 0.5)
        place(buf, tone(700, 0.25, "sine", 0.08, f_end=400), th + 0.7)     # "huh?"
    place(buf, bonk(0.35), SPOTS[0][0] + 1.5)
    for q in range(6):
        place(buf, tone(300, 0.05, "sine", 0.06, f_end=500), SPOTS[1][0] + 1.0 + q * 0.16)   # sniff
    place(buf, tone(1200, 0.4, "square", 0.08, f_end=1800), CAUGHT - 0.6)     # ALERT
    place(buf, pop(0.5), CAUGHT + 0.2)
    place(buf, whoosh(0.6, 0.25), CAUGHT + 0.2)
    place(buf, chord([note(72), note(76), note(79)], 0.8, "bell", 0.12), RIDE)
    e2 = 60 / 150 / 2
    tune = [72, 76, 79, 76, 74, 77, 81, 77]
    for q in range(int((END - RIDE) / e2)):
        place(buf, tone(note(tune[q % 8]), 0.12, "mallet", 0.09), RIDE + 0.2 + q * e2)
        if q % 2 == 0:
            place(buf, tone(note(tune[q % 8] - 24), 0.14, "bass", 0.12), RIDE + 0.2 + q * e2)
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
