"""RED OR BLUE? A lab, two big buttons, three rounds. Round 1 he presses red: a boxing glove pops out and bonks
him. Round 2 he presses blue: a trapdoor drops him into a ball pit and he climbs back, annoyed. Round 3 he looks
at both... and slams them both at once. Confetti, a trophy, a cake. Shape: an impossible choice in rounds, the
twist is refusing to choose."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 10.9
GY = 1450
MINT = "#5FE36A"
RX, BX = 390, 690           # button x
R1, R2, R3 = 1.6, 4.6, 8.2  # presses
META = dict(
    title="Red or blue? Both are a trap... 🔴🔵",
    description="Two buttons. Three rounds. Every choice goes wrong. So in round three, Mint has a new idea.",
    tags=["jelly", "buttons", "choice", "lab", "trap", "twist ending", "funny animation", "shorts"])


def button(cv, c, x, col, down, t):
    c.save()
    c.translate(x, GY)
    cv.rrect(-150, -120, 300, 120, 30)               # base
    c.set_source(cv.rgrad(-40, -100, 300, "#E6EAF2", "#9AA3B8", 1, 1))
    c.fill()
    h = 90 - 60 * down
    cv.ellipse(0, -120 - h + 20, 120, 40)            # side of the cap
    cv.fill(mix(col, "#000000", 0.35))
    cv.rrect(-120, -120 - h + 20, 240, h, 0)
    cv.fill(mix(col, "#000000", 0.35))
    cv.ellipse(0, -120 - h, 120, 40)                 # top
    c.set_source(cv.rgrad(-30, -140 - h, 160, mix(col, "#FFFFFF", 0.5), col, 1, 1))
    c.fill()
    cv.ellipse(-40, -128 - h, 30, 10)
    cv.fill("#FFFFFF", 0.6)
    c.restore()


def mint(t):
    x, y, sq, rot = 540, GY, 1.0, 0.0
    face = dict(mouth="flat", look=(0, 0), brows=0.0)
    look = math.sin(t * 2.5)                         # eyes go left right, deciding
    face = dict(mouth="flat", look=(look, 0), squint=0.3)
    # round 1: hops onto red
    if R1 - 0.5 <= t < R2 - 0.6:
        u = span(t, R1 - 0.5, R1)
        x = lerp(540, RX, ease(u))
        y = GY - 120 - 280 * math.sin(u * math.pi) if u < 1 else GY - 120
        face = dict(mouth="grin", look=(-1, 0.5))
        if t >= R1 + 0.3:                            # glove bonk: flies and lands back in the middle
            v = span(t, R1 + 0.3, R1 + 1.2)
            x = lerp(RX, 540, v)
            y = lerp(GY - 120, GY, v) - 420 * math.sin(v * math.pi)
            rot = v * TAU
            face = dict(mouth="o", wide=1.0, open_=0.6, brows=-0.6, look=(0, 0))
            if v >= 1:
                rot = 0
                face = dict(mouth="flat", squint=0.6, brows=-0.6, look=(1, 0))
                sq = 1 - 0.3 * math.exp(-(t - R1 - 1.2) * 5)
    # round 2: blue, trapdoor
    if R2 - 0.5 <= t < R3 - 0.6:
        u = span(t, R2 - 0.5, R2)
        x = lerp(540, BX, ease(u))
        y = GY - 120 - 280 * math.sin(u * math.pi) if u < 1 else GY - 120
        face = dict(mouth="grin", look=(1, 0.5))
        if t >= R2 + 0.3:
            v = span(t, R2 + 0.3, R2 + 0.7)
            y = lerp(GY - 120, GY + 700, v * v)      # drops through the floor
            face = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -1), brows=-0.8)
        if t >= R2 + 1.6:                            # climbs back out of the hole, balls stuck on him
            v = span(t, R2 + 1.6, R2 + 2.4)
            x = lerp(BX, 540, v)
            y = lerp(GY + 250, GY, ease(v)) - 200 * math.sin(v * math.pi)
            face = dict(mouth="flat", squint=0.7, brows=-0.7, look=(-1, 0))
    # round 3: looks at both... and stretches to slam both
    if t >= R3 - 1.4:
        face = dict(mouth="flat", look=(math.sin(t * 8), 0), squint=0.4, brows=-0.4)
    if t >= R3 - 0.6:
        face = dict(mouth="grin", wide=0.4, squint=0.5, look=(0, 0.3))
        u = span(t, R3 - 0.6, R3)
        y = GY - 520 * math.sin(clamp(u * 1.2) * math.pi / 2) + 400 * max(0, u - 0.7) / 0.3
    if t >= R3:
        y = GY - 150
        w = t - R3
        sq = 0.32 + 0.3 * (1 - math.exp(-w * 2.5))    # flat and wide over both buttons
        face = dict(mouth="grin", squint=1.0)
    return x, y, sq, rot, face


def scene(t):
    cv = Canvas()
    c = cv.c
    x, y, sq, rot, face = mint(t)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (540, GY - 380, 1.2)
    if R2 + 0.3 <= t < R2 + 1.6:
        cam = blend(cam, (BX, GY + 200, 1.3), (t - R2 - 0.3) / 0.3)
    if R2 + 1.6 <= t < R3 - 1.4:
        cam = blend((BX, GY + 200, 1.3), (540, GY - 380, 1.2), (t - R2 - 1.6) / 0.5)
    if R3 - 1.4 <= t < R3:
        cam = (540, GY - 380, 1.2 + 0.3 * span(t, R3 - 1.4, R3 - 0.6))
    if t >= R3:
        cam = blend((540, GY - 380, 1.5), (640, GY - 440, 1.15), (t - R3) / 0.5)
    shake = 0.0
    for th, amp in ((R1 + 0.3, 20), (R2 + 0.7, 16), (R3, 26)):
        if th <= t < th + 0.35:
            shake = max(shake, amp * (1 - (t - th) / 0.35))
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # lab: a clean white room with stripes, pipes and blinking panels behind
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#EAF0FA"))
    g.add_color_stop_rgba(1, *hexc("#BCC8DE"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.55)
    for k in range(-3, 8):
        px = -500 + k * 260
        cv.rrect(px, GY - 1500, 200, 700, 30)
        cv.fill("#D7DFEE")
        for q in range(6):
            on = (math.sin(t * 3 + k * 1.7 + q) > 0.3)
            cv.ellipse(px + 40 + (q % 3) * 60, GY - 1400 + (q // 3) * 80, 14, 14)
            cv.fill(["#FF6F8A", "#5FD3E8", "#FFD23F"][q % 3], 0.9 if on else 0.25)
    c.move_to(-1200, GY - 1650)
    c.line_to(2400, GY - 1650)
    cv.stroke("#9AA3B8", 40)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    # floor, hazard stripes, and the trapdoor in front of blue
    cv.rrect(-2000, GY, 6000, 1600, 0)
    cv.fill("#8A93AC")
    for k in range(-20, 40):
        c.move_to(k * 80, GY)
        c.line_to(k * 80 + 40, GY)
        c.line_to(k * 80 + 10, GY + 40)
        c.line_to(k * 80 - 30, GY + 40)
        c.close_path()
        cv.fill("#FFD23F" if k % 2 == 0 else "#2A2D3E", 0.85)
    trap = ease(span(t, R2 + 0.25, R2 + 0.4)) * (1 - ease(span(t, R2 + 2.4, R2 + 2.7)))
    if trap > 0:
        cv.rrect(BX - 180, GY - 20 * 0, 360, 900, 20)   # the hole: a ball pit below
        cv.fill("#2A2D3E")
        for q in range(24):
            bx_ = BX - 150 + (q * 53) % 300
            by_ = GY + 260 + (q * 37) % 400
            cv.ellipse(bx_, by_, 40, 40)
            cv.fill(["#FF6F8A", "#5FD3E8", "#FFD23F", "#7BE08F"][q % 4])
    # buttons
    def down(px, tp):
        return 1.0 if (tp <= t < tp + 0.5) or (t >= R3 and True) else 0.0
    rdown = 1.0 if (R1 <= t < R1 + 0.6) or t >= R3 else 0.0
    bdown = 1.0 if (R2 <= t < R2 + 0.6) or t >= R3 else 0.0
    button(cv, c, RX, "#FF3B4E", rdown, t)
    button(cv, c, BX, "#3B7BFF", bdown, t)
    # the boxing glove on a spring out of the wall at the left
    glove = ease(span(t, R1 + 0.1, R1 + 0.3)) * (1 - ease(span(t, R1 + 0.9, R1 + 1.3)))
    if glove > 0:
        gx = -200 + 480 * glove
        for q in range(8):
            c.move_to(-400 + q * (gx + 400) / 8, GY - 330 + (30 if q % 2 else -30))
            c.line_to(-400 + (q + 1) * (gx + 400) / 8, GY - 330 + (-30 if q % 2 else 30))
            cv.stroke("#9AA3B8", 10)
        cv.ellipse(gx + 60, GY - 330, 110, 90)
        c.set_source(cv.rgrad(gx + 30, GY - 360, 150, "#FF8A8A", "#D9283E", 1, 1))
        c.fill()
        cv.ellipse(gx + 30, GY - 400, 44, 30)
        cv.fill("#D9283E")
    # Mint
    jelly2(cv, x, y, 110, MINT, t, squash=sq, rot=rot, wob=0.3, face=face,
           ground=GY if not (R2 + 0.3 <= t < R2 + 2.4) else None)
    if R2 + 1.6 <= t < R3:                           # a couple of balls stuck on his head
        for q, (ox, oy, col) in enumerate(((-40, -230, "#FF6F8A"), (50, -220, "#FFD23F"))):
            fall = span(t, R2 + 3.0 + q * 0.3, R2 + 3.4 + q * 0.3)
            cv.ellipse(x + ox + 80 * fall, y + oy + 300 * fall * fall, 34, 34)
            cv.fill(col, 1 - fall)
    if trap > 0:                                     # front lip of the hole
        cv.rrect(BX - 190, GY - 10, 380, 30, 10)
        cv.fill("#5A6278")
    # round 3 reward: confetti, a trophy and a cake roll in
    if t >= R3:
        a = t - R3
        for q in range(40):
            cx_ = 540 + (q - 20) * 45 + 40 * math.sin(a * 3 + q)
            cy_ = GY - 1500 + ((q * 97 + a * 700) % 1500)
            c.save()
            c.translate(cx_, cy_)
            c.rotate(a * 6 + q)
            cv.rrect(-14, -8, 28, 16, 4)
            cv.fill(["#FFD23F", "#FF6F8A", "#5FD3E8", "#7BE08F", "#C79BFF"][q % 5])
            c.restore()
        u = eout(span(t, R3 + 0.3, R3 + 0.9))
        tx = lerp(1500, 930, u)                      # a trophy slides in
        cv.rrect(tx - 60, GY - 120, 120, 120, 14)
        cv.fill("#8C6A2A")
        c.move_to(tx - 110, GY - 420)
        c.curve_to(tx - 110, GY - 180, tx + 110, GY - 180, tx + 110, GY - 420)
        c.close_path()
        c.set_source(cv.rgrad(tx - 30, GY - 360, 200, "#FFF1A6", "#E0A82A", 1, 1))
        c.fill()
        cv.rrect(tx - 20, GY - 200, 40, 80, 8)
        cv.fill("#E0A82A")
    c.restore()
    vignette(cv, 0.3)
    rnd = 1 if t < R2 - 0.6 else (2 if t < R3 - 1.4 else 3)
    if t < R3:
        head_t, col = "RED OR BLUE?", "#FFFFFF"
    else:
        head_t, col = "WHY NOT BOTH?", "#FFD23F"
    pop_ = 1.0
    for tt in (R3,):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(96 * pop_) + 1, fill=col)
    if t < R3:
        cv.text(f"ROUND {rnd}/3", W / 2, 285, 70, fill="#FFD23F" if rnd == 3 else "#FFFFFF")
    if R1 + 0.3 <= t < R1 + 1.4 or R2 + 0.3 <= t < R2 + 1.8:
        cv.text("WRONG!", W / 2, 400, 90, fill="#FF3B4E")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    e = 60 / 120 / 2
    think = [60, 63, 60, 65, 60, 63, 67, 63]
    for q in range(int((R3 - 0.2) / e)):                                   # a thinking tick tock
        place(buf, tone(note(think[q % 8]), 0.12, "pluck", 0.1), q * e)
        place(buf, tone(2200 if q % 2 else 1700, 0.02, "square", 0.03), q * e)
    for tp in (R1, R2):
        place(buf, boing(0.2), tp - 0.5)
        place(buf, tone(250, 0.1, "square", 0.15, f_end=180), tp)          # button clunk
        place(buf, tone(300, 0.5, "square", 0.08, f_end=150), tp + 0.3)    # WRONG buzzer
    place(buf, boing(0.45), R1 + 0.2)                                      # spring glove
    place(buf, bonk(0.5), R1 + 0.3)
    place(buf, tone(900, 0.5, "sine", 0.12, f_end=200), R2 + 0.3)          # falling
    for q in range(10):
        place(buf, tone(500 + (q * 97) % 600, 0.06, "sine", 0.05), R2 + 0.7 + q * 0.05)   # ball pit
    for q in range(6):                                                     # drum roll
        place(buf, tone(160, 0.05, "square", 0.08), R3 - 0.8 + q * 0.12)
    place(buf, tone(200, 0.15, "square", 0.2, f_end=120), R3)
    place(buf, chord([note(72), note(76), note(79), note(84)], 1.6, "bell", 0.16), R3 + 0.05)
    fan = [72, 72, 72, 76, 79, 76, 79, 84]
    for q in range(8):
        place(buf, tone(note(fan[q]), 0.2, "square", 0.08), R3 + 0.4 + q * 0.18)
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
