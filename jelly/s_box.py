"""WHAT'S IN THE BOX? Birthday party. Pinky hands Mint a huge gift. He opens it: a smaller box. And a smaller one.
And smaller, faster and faster, the pile of wrapping grows, the boxes shrink to a tiny one the size of a grape.
He opens the tiniest box... and a HUGE balloon inflates out of it, filling the room, lifting him up to the
ceiling. Pinky waves from below with the cake. Shape: a shrinking stack (no counter, no countdown)."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 11.6
GY = 1500
MINT, PINK = "#5FE36A", "#FF6FA8"
BOX_T = [0.9, 2.0, 3.1, 4.1, 5.0, 5.8, 6.5]      # each box opens here (faster and faster)
SIZES = [420, 330, 255, 190, 140, 100, 66, 40]    # box sizes, the last is the grape-sized one
PAPERS = [("#FF5E8E", "#FFD23F"), ("#4FC3F7", "#FFFFFF"), ("#8BE36A", "#FF6FA8"), ("#B388FF", "#FFE066"),
          ("#FFB347", "#4FC3F7"), ("#FF6F59", "#FFFFFF"), ("#5BC0BE", "#FFD23F"), ("#FFD23F", "#FF5E8E")]
POP = 7.4                                          # the last tiny box opens: the balloon
META = dict(
    title="What's in the box? The last one is tiny... 🎁",
    description="A gift inside a gift inside a gift. Keep opening. The smallest box has the biggest surprise.",
    tags=["jelly", "gift box", "birthday", "surprise", "funny animation", "party", "shorts"])


def room(cv, c, t):
    g = cairo.LinearGradient(0, -400, 0, GY)
    g.add_color_stop_rgba(0, *hexc("#FFE1EC"))
    g.add_color_stop_rgba(1, *hexc("#FFF4E0"))
    c.rectangle(-900, -1600, 2900, GY + 1600)
    c.set_source(g)
    c.fill()
    for i in range(-9, 22):                            # striped wallpaper
        c.rectangle(-900 + i * 140, -1600, 60, GY + 1600)
        cv.fill("#FFFFFF", 0.35)
    # bunting across the top
    for row, y0 in enumerate((180, -500)):
        c.move_to(-900, y0)
        c.curve_to(0, y0 + 120, 1100, y0 + 120, 2000, y0)
        cv.stroke("#C98456", 5)
        for k in range(16):
            x = -850 + k * 180
            u = (x + 900) / 2900
            y = y0 + 120 * 4 * u * (1 - u) * 0.9
            c.move_to(x - 50, y)
            c.line_to(x + 50, y)
            c.line_to(x, y + 110)
            c.close_path()
            cv.fill(["#FF5E8E", "#FFD23F", "#4FC3F7", "#8BE36A", "#B388FF"][(k + row) % 5])
    # a window with a night sky and a lamp glow
    cv.rrect(1250, 400, 420, 520, 30)
    cv.fill("#2B2A6E", keep=True)
    cv.stroke("#E9C9AE", 16)
    for k in range(12):
        cv.ellipse(1290 + (k * 71) % 340, 440 + (k * 53) % 440, 4, 4)
        cv.fill("#FFFFFF", 0.8)
    # floor
    c.rectangle(-900, GY, 2900, 900)
    g = cairo.LinearGradient(0, GY, 0, GY + 700)
    g.add_color_stop_rgba(0, *hexc("#E8B27E"))
    g.add_color_stop_rgba(1, *hexc("#A8683C"))
    c.set_source(g)
    c.fill()
    for k in range(16):
        c.move_to(-900 + k * 200, GY)
        c.line_to(-1200 + k * 280, GY + 900)
        cv.stroke("#9A5A30", 4, 0.5)
    # a table with the cake on the right
    cv.rrect(900, GY - 330, 420, 40, 14)
    cv.fill("#FFFFFF", keep=True)
    cv.stroke("#E8C9D6", 5)
    for sx in (930, 1270):
        c.rectangle(sx, GY - 290, 24, 290)
        cv.fill("#C98456")


def cake(cv, x, y, t, lit=True):
    c = cv.c
    cv.rrect(x - 130, y - 150, 260, 150, 30)
    cv.fill("#FFE3EC", keep=True)
    cv.stroke("#E88AAE", 6)
    c.move_to(x - 130, y - 110)
    for k in range(14):
        c.curve_to(x - 130 + k * 20 + 5, y - 80, x - 130 + k * 20 + 15, y - 80, x - 130 + (k + 1) * 20, y - 110)
    cv.stroke("#FF8FB8", 12)
    for k in range(3):
        cx = x - 60 + k * 60
        c.rectangle(cx - 8, y - 230, 16, 80)
        cv.fill(["#4FC3F7", "#FFD23F", "#8BE36A"][k])
        if lit:
            cv.ellipse(cx, y - 250 + 3 * math.sin(t * 20 + k), 10, 20)
            cv.fill("#FFB020")
            cv.ellipse(cx, y - 244, 5, 10)
            cv.fill("#FFFFFF")


def giftbox(cv, x, y, s, papers, t, lid=0.0, shake=0.0):
    """A wrapped box standing at (x, y) of size s. lid: 0 closed .. 1 flown off."""
    c = cv.c
    p1, p2 = papers
    c.save()
    c.translate(x + shake * math.sin(t * 50), y)
    cv.shadow(0, 6, s * 0.6, s * 0.08, 0.3)
    cv.rrect(-s / 2, -s * 0.8, s, s * 0.8, s * 0.06)
    c.set_source(cv.rgrad(-s * 0.2, -s * 0.6, s, mix(p1, "#FFFFFF", 0.35), p1, 1, 1))
    c.fill_preserve()
    cv.stroke(mix(p1, "#1C1326", 0.45), max(2, s * 0.014))
    c.save()
    cv.rrect(-s / 2, -s * 0.8, s, s * 0.8, s * 0.06)
    c.clip()
    for k in range(-6, 8):                              # dotted paper
        for j in range(0, 6):
            cv.ellipse(-s / 2 + k * s * 0.16 + (j % 2) * s * 0.08, -s * 0.8 + j * s * 0.16, s * 0.025, s * 0.025)
            cv.fill("#FFFFFF", 0.45)
    c.rectangle(-s * 0.07, -s * 0.8, s * 0.14, s * 0.8)
    cv.fill(p2)
    c.restore()
    # lid and bow
    ly = -s * 0.8 - lid * s * 3.0
    lx = lid * s * 1.5
    c.save()
    c.translate(lx, ly)
    c.rotate(lid * 2.5)
    cv.rrect(-s * 0.56, -s * 0.2, s * 1.12, s * 0.22, s * 0.05)
    c.set_source(cv.rgrad(-s * 0.2, -s * 0.15, s, mix(p1, "#FFFFFF", 0.35), p1, 1, 1))
    c.fill_preserve()
    cv.stroke(mix(p1, "#1C1326", 0.45), max(2, s * 0.014))
    c.rectangle(-s * 0.07, -s * 0.2, s * 0.14, s * 0.22)
    cv.fill(p2)
    for sd in (-1, 1):
        cv.ellipse(sd * s * 0.16, -s * 0.3, s * 0.18, s * 0.11)
        cv.fill(p2, keep=True)
        cv.stroke(mix(p2, "#1C1326", 0.35), max(2, s * 0.012))
    cv.ellipse(0, -s * 0.26, s * 0.07, s * 0.07)
    cv.fill(mix(p2, "#1C1326", 0.15))
    c.restore()
    c.restore()


def balloon(cv, x, y, r, t):
    """A giant red balloon with a string; y is its bottom."""
    c = cv.c
    c.save()
    c.translate(x, y - r)
    c.move_to(0, r)
    c.curve_to(-r * 1.1, r * 0.4, -r * 1.05, -r, 0, -r)
    c.curve_to(r * 1.05, -r, r * 1.1, r * 0.4, 0, r)
    c.set_source(cv.rgrad(-r * 0.3, -r * 0.4, r * 1.4, "#FF8A8A", "#C81E3A", 1, 1))
    c.fill_preserve()
    cv.stroke("#8A0F24", max(3, r * 0.01))
    cv.ellipse(-r * 0.4, -r * 0.45, r * 0.16, r * 0.28)
    cv.fill("#FFFFFF", 0.6)
    c.move_to(-r * 0.06, r)
    c.line_to(r * 0.06, r)
    c.line_to(0, r * 1.06)
    c.close_path()
    cv.fill("#8A0F24")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    opened = sum(1 for bt in BOX_T if t >= bt)        # boxes opened so far
    # the box on the floor in front of Mint is box #opened (it sat inside the previous one)
    bx, by = 560, GY + 40
    s = SIZES[min(opened, len(SIZES) - 1)]
    # an opened box pops its lid; the next box jumps out of it
    lid = 0.0
    if opened < len(BOX_T):
        nt = BOX_T[opened]
        lid = 0.0
        shake_k = 1.0 if (nt - 0.35 < t < nt) else 0.0
    else:
        shake_k = 1.0 if POP - 0.5 < t < POP else 0.0
    # camera: follows the box size down (pushes in as boxes shrink), then whips up with the balloon
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    size_zoom = lerp(1.15, 2.2, clamp(opened / 7.0))
    cam = (bx - 40 - 70 * clamp(opened / 7.0), GY - 260 + 80 * clamp(opened / 7.0), size_zoom)
    if t < 1.0:
        cam = blend((bx + 80, GY - 420, 1.0), (bx - 40, GY - 260, 1.15), t / 1.0)
    prev_zoom = lerp(1.15, 2.2, clamp((opened - 1) / 7.0))
    if opened >= 1 and opened <= 7:
        k = ease(span(t, BOX_T[opened - 1], BOX_T[opened - 1] + 0.35))
        cam = (cam[0], cam[1], lerp(prev_zoom, size_zoom, k))
    rise = 0.0
    if t >= POP:
        rise = ease(span(t, POP + 0.5, POP + 2.0))
        inflate = eout(span(t, POP, POP + 0.6))
        bb_ = by - 40 - 660 * eout(span(t, POP, POP + 0.6)) - 700 * rise
        m_y = min(GY + 40, bb_ + 540)
        cam = blend((bx - 40, GY - 180, 2.2), (bx + 100, lerp(m_y - 80, (m_y + GY) / 2 - 60, rise), lerp(0.85, 0.7, rise)), (t - POP) / 0.7)
    shake = 0.0
    for bt in BOX_T:
        if bt <= t < bt + 0.25:
            shake = max(shake, 10 * (1 - (t - bt) / 0.25))
    if POP <= t < POP + 0.4:
        shake = 30 * (1 - (t - POP) / 0.4)
    cm = Cam(cam[0], cam[1], cam[2], 0.02 * math.sin(t * 1.4), shake, t)
    c.save()
    cm.apply(c, 1.0)
    room(cv, c, t)
    cake(cv, 1110, GY - 330, t)
    # the wrapping paper pile grows beside him
    for k in range(opened):
        p1, p2 = PAPERS[k]
        for q in range(4):
            px = 260 + ((k * 7 + q * 13) % 9) * 22 - 100 * (q % 2)
            py = GY + 80 - k * 18 - q * 10
            c.save()
            c.translate(px, py)
            c.rotate((k * 1.7 + q) % 3 - 1.5)
            cv.rrect(-70, -30, 140, 60, 14)
            cv.fill(p1, keep=True)
            cv.stroke(mix(p1, "#1C1326", 0.4), 3)
            c.restore()
    # flying lids of the boxes just opened
    for k, bt in enumerate(BOX_T):
        if bt <= t < bt + 1.0:
            u = span(t, bt, bt + 1.0)
            giftbox(cv, bx, by, SIZES[k], PAPERS[k], t, lid=0.0 + u * 1.2) if False else None
            sk = SIZES[k]
            c.save()
            c.translate(bx + u * sk * 2.2, by - sk * 0.8 - math.sin(u * math.pi) * sk * 2.5 + u * u * sk * 2)
            c.rotate(u * 6)
            cv.rrect(-sk * 0.56, -sk * 0.2, sk * 1.12, sk * 0.22, sk * 0.05)
            cv.fill(PAPERS[k][0], keep=True)
            cv.stroke(mix(PAPERS[k][0], "#1C1326", 0.45), 3)
            c.restore()
    # the current box (jumps out of the last one with a little hop)
    if t < POP + 0.05:
        hop = 0.0
        if opened >= 1:
            u = span(t, BOX_T[opened - 1], BOX_T[opened - 1] + 0.3)
            hop = math.sin(u * math.pi) * s * 0.8 if u < 1 else 0.0
        giftbox(cv, bx, by - hop, s, PAPERS[min(opened, len(PAPERS) - 1)], t, shake=6 * shake_k)
    # the balloon
    if t >= POP:
        r = lerp(20, 700, eout(span(t, POP, POP + 0.6)))
        inflate = eout(span(t, POP, POP + 0.6))
        bb = by - 40 - 660 * inflate - 700 * rise
        balloon(cv, bx, bb, r, t)
        c.move_to(bx, bb + r * 0.12)
        c.curve_to(bx + 40, bb + 200, bx - 40, bb + 300, bx, bb + 420)
        cv.stroke("#FFFFFF", 5)
    # Pinky: hands over the gift, cheers, then waves from below with the cake
    pface = dict(mouth="grin", look=(-1, 0))
    if 1.0 < t < POP:
        pface = dict(mouth="smile", look=(-0.6, 0.6))
    if t >= POP:
        pface = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -1))
    if t >= POP + 2.4:
        pface = dict(mouth="grin", look=(-0.4, -1))
    jelly2(cv, 820, GY + 30, 110, PINK, t, wob=0.3, face=pface, ground=GY + 30)
    # Mint: opens, face goes from excited to tired to stunned; then hangs from the string to the ceiling
    mface = dict(mouth="grin", wide=0.5, look=(0.2, 0.7))
    if opened >= 3:
        mface = dict(mouth="flat", look=(0.2, 0.8), squint=0.3)
    if opened >= 5:
        mface = dict(mouth="flat", look=(0.3, 0.9), squint=0.6, brows=-0.2)
    if opened >= 7:
        mface = dict(mouth="o", wide=0.3, open_=0.2, look=(0.3, 0.9))
    mx, my = bx - 210, GY + 40
    msq, mrot = 1.0, 0.0
    for bt in BOX_T:                                       # a tug on each box
        if bt - 0.3 < t < bt:
            msq = 0.85
    if t >= POP:
        mface = dict(mouth="o", wide=1.0, open_=1.0, look=(0.4, -1), brows=-0.6)
        bb = by - 40 - 660 * eout(span(t, POP, POP + 0.6)) - 700 * rise
        if t >= POP + 0.35:                                # holding the string, lifted up
            mx = bx + 20
            my = min(GY + 40, bb + 540)
            mrot = 0.15 * math.sin(t * 3)
            if t >= POP + 1.8:
                mface = dict(mouth="grin", look=(-0.4, 0.8), wide=0.3)
    jelly2(cv, mx, my, 120, MINT, t, squash=msq, rot=mrot, wob=0.3, face=mface,
           ground=GY + 40 if t < POP + 0.35 else None)
    if t >= POP + 2.0:                                     # confetti from the ceiling
        for k in range(30):
            a = k * 2.399
            u = t - (POP + 2.0)
            px = bx - 600 + (k * 83) % 1200
            py = GY - 2200 + 700 * u + 60 * math.sin(a + u * 4)
            c.save()
            c.translate(px, py)
            c.rotate(a + u * 7)
            c.rectangle(-16, -8, 32, 16)
            cv.fill(["#FFD23F", "#FF5E8E", "#4FC3F7", "#8BE36A", "#FFFFFF"][k % 5])
            c.restore()
    c.restore()
    vignette(cv, 0.3)
    # HUD: no counter, only the question and the reaction
    if t < 2.0:
        head_t, col = "WHAT'S IN THE BOX?", "#FFFFFF"
    elif t < 4.1:
        head_t, col = "ANOTHER BOX?", "#FFD23F"
    elif t < 6.5:
        head_t, col = "SERIOUSLY?!", "#FF6F59"
    elif t < POP:
        head_t, col = "THE TINIEST ONE...", "#FFFFFF"
    elif t < POP + 2.0:
        head_t, col = "WHAT?!", "#FF5E5E"
    else:
        head_t, col = "HAPPY BIRTHDAY!", "#FFD23F"
    pop_ = 1.0
    for tt in (2.0, 4.1, 6.5, POP, POP + 2.0):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 180, int(96 * pop_) + 1, fill=col)
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    e = 60 / 120 / 2
    mel = [67, 67, 69, 67, 72, 71, 67, 67, 69, 67, 74, 72, 67, 67, 79, 76]   # a jaunty party tune (original)
    t, k = 0.0, 0
    while t < END:
        quiet = POP - 0.4 <= t < POP + 0.3
        tempo = 1.0 - 0.3 * span(t, 2.0, 6.8) if t < POP else 1.0
        if not quiet:
            place(buf, tone(note(mel[k % 16] + (5 if t >= POP + 2.0 else 0)), 0.2, "mallet", 0.1), t)
            if k % 2 == 0:
                place(buf, tone(note([43, 48, 43, 50][(k // 4) % 4] - 12), 0.3, "bass", 0.2), t)
                place(buf, tick(0.07), t + e / 2)
        t += e * tempo
        k += 1
    for i, bt in enumerate(BOX_T):
        place(buf, noise(int(0.12 * SR), seed=i) * 0.18 * np.linspace(1, 0, int(0.12 * SR)), bt - 0.15)  # rip
        place(buf, pop(0.3 + 0.03 * i), bt)
        place(buf, tone(500 + 90 * i, 0.12, "bell", 0.08), bt + 0.05)
    for q in range(8):
        place(buf, tone(300 + q * 100, 0.1, "square", 0.04), POP - 0.5 + q * 0.06)   # rattle
    place(buf, whoosh(0.7, 0.35), POP)
    place(buf, tone(200, 0.8, "sine", 0.2, f_end=900), POP)                          # inflating
    place(buf, boing(0.4), POP + 0.6)
    place(buf, chord([note(72), note(76), note(79), note(84)], 1.4, "bell", 0.1), POP + 2.0)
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
