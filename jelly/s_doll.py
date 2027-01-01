"""SOMETHING IS WRONG WITH THIS ROOM: Mint relaxes in a cosy living room, just his size. Three clues appear one
by one: the clock's hands are painted on, the door handle is a button, the window shows a giant blinking eye.
He turns to the window. The camera pulls back: the whole room is a dollhouse on a kid's table, and a huge hand
offers him a cookie bigger than he is. Shape: an optical trick, count the clues."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.0
GY = 1400
MINT = "#5FE36A"
CLUES = [1.6, 3.4, 5.2]      # clock, door button, eye
REVEAL = 7.2
COOKIE = 8.8
S = 0.22                     # dollhouse scale in the big room
HOUSE_X, HOUSE_Y = 540, 1500 # where the dollhouse floor sits in the big room
META = dict(
    title="Something is wrong with this room... 🏠 (3 clues)",
    description="A cosy room, just his size. But the clock, the door and the window don't add up. Can you spot all three before he does?",
    tags=["jelly", "illusion", "dollhouse", "spot the difference", "twist ending", "funny animation", "shorts"])


def room(cv, c, t):
    """the small room, drawn in its own coordinates (floor at GY)"""
    cv.rrect(-40, GY - 1500, 1160, 1540, 0)          # wallpaper
    c.set_source(cv.rgrad(540, GY - 900, 1200, "#FFE6C7", "#F2B994", 1, 1))
    c.fill()
    for k in range(12):
        for q in range(14):
            cv.ellipse(20 + k * 95, GY - 1460 + q * 105, 8, 8)
            cv.fill("#E9A27A", 0.5)
    cv.rrect(-40, GY, 1160, 200, 0)                  # floor
    cv.fill("#B97A4E")
    for k in range(8):
        c.move_to(-40 + k * 150, GY)
        c.line_to(-40 + k * 150, GY + 200)
        cv.stroke("#8A5A36", 4, 0.5)
    # window (top right) with the outside: sky, or a giant eye
    wx, wy, ww, wh = 640, GY - 1250, 380, 420
    cv.rrect(wx, wy, ww, wh, 20)
    cv.fill("#9FD8FF")
    eye = ease(span(t, CLUES[2], CLUES[2] + 0.4))
    if eye > 0:
        blink = 1.0 - 0.9 * max(0.0, math.sin((t - CLUES[2]) * 3.0)) ** 30
        c.save()
        c.rectangle(wx, wy, ww, wh)
        c.clip()
        cv.rrect(wx, wy, ww, wh, 0)
        cv.fill("#F5C6A5", eye)                      # skin
        cv.ellipse(wx + ww / 2, wy + wh / 2, 170, 110 * blink)
        cv.fill("#FFFFFF", eye)
        cv.ellipse(wx + ww / 2 - 20, wy + wh / 2, 80, 80 * blink)
        cv.fill("#5A3A20", eye)
        cv.ellipse(wx + ww / 2 - 20, wy + wh / 2, 36, 36 * blink)
        cv.fill("#1C1326", eye)
        cv.ellipse(wx + ww / 2 - 44, wy + wh / 2 - 26, 16, 16 * blink)
        cv.fill("#FFFFFF", eye)
        c.restore()
    cv.rrect(wx - 20, wy - 20, ww + 40, 30, 10)
    cv.fill("#FFFFFF")
    c.move_to(wx + ww / 2, wy)
    c.line_to(wx + ww / 2, wy + wh)
    c.move_to(wx, wy + wh / 2)
    c.line_to(wx + ww, wy + wh / 2)
    cv.stroke("#FFFFFF", 14)
    # clock on the wall (left), hands painted on
    cx_, cy_ = 240, GY - 1100
    cv.ellipse(cx_, cy_, 120, 120)
    cv.fill("#FFFFFF")
    cv.stroke("#8A5A36", 12)
    c.move_to(cx_, cy_)
    c.line_to(cx_, cy_ - 80)
    c.move_to(cx_, cy_)
    c.line_to(cx_ + 55, cy_ + 20)
    cv.stroke("#1C1326", 10)
    # door (left) with a button for a handle
    cv.rrect(40, GY - 700, 300, 700, 20)
    cv.fill("#C98456")
    cv.rrect(80, GY - 650, 220, 260, 14)
    cv.stroke("#A8683E", 8)
    cv.rrect(80, GY - 340, 220, 260, 14)
    cv.stroke("#A8683E", 8)
    cv.ellipse(300, GY - 360, 28, 28)
    cv.fill("#E8484A")
    for q in range(4):                               # button holes
        cv.ellipse(300 + (q % 2 - 0.5) * 18, GY - 360 + (q // 2 - 0.5) * 18, 5, 5)
        cv.fill("#8A1F2A")
    # sofa (right) and a lamp
    cv.rrect(560, GY - 380, 500, 300, 70)
    cv.fill("#5FA8D3")
    cv.rrect(540, GY - 200, 540, 200, 60)
    cv.fill("#4C92BE")
    c.move_to(480, GY)
    c.line_to(480, GY - 620)
    cv.stroke("#2A2D3E", 10)
    c.move_to(400, GY - 620)
    c.line_to(560, GY - 620)
    c.line_to(520, GY - 760)
    c.line_to(440, GY - 760)
    c.close_path()
    cv.fill("#FFD68A")


def circle_clue(cv, c, x, y, r, a):
    if a <= 0:
        return
    c.new_path()
    c.arc(x, y, r, -math.pi / 2, -math.pi / 2 + TAU * a)
    cv.stroke("#FF3B4E", 14, 0.95)


def scene(t):
    cv = Canvas()
    c = cv.c
    # Mint inside the room
    mx, my = 820, GY - 160                           # sitting on the sofa
    face = dict(mouth="smile", squint=0.8, look=(0, 0))
    sq = 1.0
    if t >= CLUES[0]:
        face = dict(mouth="flat", look=(-1, -1), brows=-0.3)
    if t >= CLUES[1]:
        face = dict(mouth="o", wide=0.4, open_=0.3, look=(-1, 0.2), brows=-0.5)
    if t >= CLUES[2]:
        face = dict(mouth="o", wide=1.0, open_=0.6, look=(-0.3, -1), brows=-0.7, sweat=1.0)
    if t >= REVEAL - 0.6:
        u = span(t, REVEAL - 0.6, REVEAL)
        my = GY - 160 - 200 * math.sin(u * math.pi)   # jumps up in fright
        face = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -1), brows=-0.8, sweat=1.0)
    if t >= COOKIE + 0.5:
        face = dict(mouth="grin", squint=0.4, look=(1, -0.6))
        sq = 1 + 0.08 * math.sin(t * 16)
    # camera: inside the room, then out to the kid's table
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    inner = (560, GY - 600, 1.05)
    if t < REVEAL:
        focus = inner
        for k, tc in enumerate(CLUES):
            tgt = [(300, GY - 900, 1.3), (300, GY - 500, 1.3), (800, GY - 900, 1.3)][k]
            if tc - 0.3 <= t < tc + 1.2:
                focus = blend(inner, tgt, (t - tc + 0.3) / 0.3) if t < tc + 0.9 else blend(tgt, inner, (t - tc - 0.9) / 0.3)
        cam_world = None
        cam = focus
        z_out = 0.0
    else:
        z_out = ease(span(t, REVEAL, REVEAL + 1.0))
        cam = focus = inner
    # everything is drawn in big-room coordinates; the small room maps in with scale S
    # inside view: camera looks at the small room directly (zoom / S)
    small_cam = (HOUSE_X + (cam[0] - 540) * S, HOUSE_Y + (cam[1] - GY) * S, cam[2] / S)
    big_cam = (HOUSE_X + 230, HOUSE_Y - 380, 1.3)
    if t >= REVEAL:
        # move from the small-room close view to the big-room view, with a zoom that is linear in log space
        lz = lerp(math.log(small_cam[2]), math.log(big_cam[2]), z_out)
        final = (lerp(small_cam[0], big_cam[0], z_out), lerp(small_cam[1], big_cam[1], z_out), math.exp(lz))
    else:
        final = small_cam
    shake = 0.0
    if REVEAL - 0.1 <= t < REVEAL + 0.3:
        shake = 14 * (1 - (t - REVEAL + 0.1) / 0.4)
    cm = Cam(final[0], final[1], final[2], 0.0, shake, t)
    # the big room: a kid's bedroom
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#B9A6F2"))
    g.add_color_stop_rgba(1, *hexc("#8C78D6"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 1.0)
    for k in range(-2, 10):                          # stars on the bedroom wall
        for q in range(6):
            sx = -400 + k * 260 + (q % 2) * 130
            sy = HOUSE_Y - 2200 + q * 300
            cv.ellipse(sx, sy, 20, 20)
            cv.fill("#FFE27A", 0.7)
    cv.rrect(-1200, HOUSE_Y + 40, 4000, 2000, 0)     # the table
    g = cairo.LinearGradient(0, HOUSE_Y + 40, 0, HOUSE_Y + 900)
    g.add_color_stop_rgba(0, *hexc("#F2C29A"))
    g.add_color_stop_rgba(1, *hexc("#C9865A"))
    c.set_source(g)
    c.fill()
    # dollhouse shell around the small room: roof and walls
    c.save()
    c.translate(HOUSE_X, HOUSE_Y)
    c.scale(S, S)
    c.translate(-540, -GY)
    cv.rrect(-120, GY - 1580, 1320, 1700, 20)
    cv.fill("#FF8FB1")
    c.move_to(-220, GY - 1560)
    c.line_to(540, GY - 2300)
    c.line_to(1300, GY - 1560)
    c.close_path()
    cv.fill("#E8484A")
    room(cv, c, t)
    jelly2(cv, mx, my, 120, MINT, t, squash=sq, wob=0.3, face=face, ground=GY - 160 if t < REVEAL - 0.6 else None)
    # clue circles
    circle_clue(cv, c, 240, GY - 1100, 160, span(t, CLUES[0], CLUES[0] + 0.4))
    circle_clue(cv, c, 300, GY - 360, 80, span(t, CLUES[1], CLUES[1] + 0.4))
    circle_clue(cv, c, 830, GY - 1040, 250, span(t, CLUES[2], CLUES[2] + 0.4))
    c.restore()
    # in the big room: the kid's eye at the dollhouse window became a whole kid face looking in, and a hand with a cookie
    a = ease(span(t, REVEAL + 0.2, REVEAL + 0.8))
    if a > 0.02:
        fx, fy = HOUSE_X + 700, HOUSE_Y - 650
        cv.ellipse(fx, fy, 360 * a, 380 * a)
        cv.fill("#F5C6A5")
        if a > 0.05:
            for sd in (-1, 1):
                cv.ellipse(fx + sd * 130 * a, fy - 60 * a, 46 * a, 56 * a)
                cv.fill("#1C1326")
                cv.ellipse(fx + sd * 130 * a - 14 * a, fy - 80 * a, 14 * a, 16 * a)
                cv.fill("#FFFFFF")
            c.new_path()
            c.arc(fx, fy + 60 * a, 150 * a, 0.3, math.pi - 0.3)
            cv.stroke("#C0504A", 18 * a)
            cv.ellipse(fx, fy - 330 * a, 360 * a, 140 * a)
            cv.fill("#6B3F26")                        # hair
    if t >= COOKIE:
        u = ease(span(t, COOKIE, COOKIE + 0.6))
        hx_ = lerp(HOUSE_X + 900, HOUSE_X + 240, u)
        hy_ = HOUSE_Y - 160
        cv.rrect(hx_, hy_ - 90, 520, 180, 90)        # fingers
        cv.fill("#F5C6A5")
        cv.ellipse(hx_ - 10, hy_ + 10, 90, 80)       # the cookie
        cv.fill("#D9A35E")
        for q in range(6):
            cv.ellipse(hx_ - 50 + (q * 37) % 90, hy_ - 30 + (q * 29) % 70, 10, 10)
            cv.fill("#5A3A20")
    c.restore()
    vignette(cv, 0.3)
    found = sum(1 for tc in CLUES if t >= tc + 0.4)
    if t < REVEAL:
        head_t, col = "SOMETHING IS WRONG", "#FFFFFF"
    elif t < COOKIE + 0.5:
        head_t, col = "IT'S A DOLLHOUSE!", "#FFD23F"
    else:
        head_t, col = "...FREE COOKIE.", "#FFFFFF"
    pop_ = 1.0
    for tt in CLUES + [REVEAL, COOKIE + 0.5]:
        if tt + 0.4 <= t < tt + 0.6:
            pop_ = 0.55 + 0.45 * back(span(t, tt + 0.4, tt + 0.6))
    cv.text(head_t, W / 2, 170, int(86 * pop_) + 1, fill=col)
    if t < REVEAL:
        cv.text(f"CLUES {found}/3", W / 2, 285, 70, fill="#FFD23F" if found == 3 else "#FFFFFF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    e = 60 / 100 / 2
    lull = [72, 76, 79, 76, 74, 77, 79, 77]
    for q in range(int(CLUES[2] / e)):
        place(buf, tone(note(lull[q % 8]), 0.3, "bell", 0.07), 0.2 + q * e)
    for tc in CLUES:
        place(buf, tone(note(84), 0.15, "square", 0.07), tc)
        place(buf, tone(note(88), 0.2, "square", 0.07), tc + 0.12)
    for q in range(int((REVEAL - CLUES[2]) / 0.3)):                      # tension pulse
        place(buf, tone(note(40), 0.2, "bass", 0.15), CLUES[2] + q * 0.3)
    place(buf, tone(300, 1.2, "sine", 0.12, f_end=80), REVEAL - 0.2)      # zoom whoosh down
    place(buf, whoosh(1.0, 0.35), REVEAL)
    place(buf, chord([note(60), note(64), note(67), note(72)], 1.4, "bell", 0.14), REVEAL + 0.9)
    place(buf, tone(500, 0.3, "sine", 0.1, f_end=700), COOKIE + 0.4)
    yum = [72, 76, 79, 84, 79, 84]
    for q in range(6):
        place(buf, tone(note(yum[q]), 0.18, "mallet", 0.1), COOKIE + 0.6 + q * 0.2)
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
