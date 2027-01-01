"""PIANO HOP: Mint plays a little song by jumping from key to key, eight notes, counted on screen. Key 3 is
sticky, key 5 is a black key that flings him up, key 7 is slippery. He nails the big last note. Then the piano
lid pops open: a choir of tiny mice in bow ties stands up and sings the final chord. Shape: music, a counted
performance with a surprise audience."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.0
GY = 1380                 # key tops
MINT = "#5FE36A"
KW = 180                  # white key width
K0 = 100                  # first key left edge
HITS = [0.8, 1.6, 2.4, 3.6, 4.4, 5.4, 6.2, 7.6]       # when he lands on key k
MICE = 8.6
META = dict(
    title="He plays the piano by jumping 🎹 (8 notes)",
    description="Eight keys, eight jumps, one little song. One key is sticky, one is bouncy, one is slippery. And somebody is listening.",
    tags=["jelly", "piano", "music", "mice", "choir", "twist ending", "funny animation", "shorts"])
NOTES = [60, 62, 64, 65, 67, 69, 71, 72]


def key_x(k):
    return K0 + k * KW + KW / 2


def mint_pos(t):
    x, y, sq, rot = key_x(0), GY, 1.0, 0.0
    face = dict(mouth="grin", look=(1, 0), squint=0.3)
    prev_t, prev_x = 0.0, key_x(0) - KW
    for k, th in enumerate(HITS):
        if t < th:
            u = span(t, prev_t + 0.12, th)
            high = 520 if k == 5 else (760 if k == 7 else 260)
            if k == 4:                                  # pulling free from the sticky key
                high = 200
            x = lerp(prev_x, key_x(k), ease(u))
            y = GY - high * math.sin(u * math.pi)
            rot = (u * TAU) if k == 7 else 0.0
            if k == 7:
                face = dict(mouth="o", wide=0.6, open_=0.6, look=(0, 1))
            return x, y, 1.1 if u < 0.5 else 0.9, rot, face, k - 1
        prev_t, prev_x = th, key_x(k)
    # after the last note
    x = key_x(7)
    y = GY
    w = t - HITS[7]
    sq = 1 - 0.4 * math.exp(-w * 4) * abs(math.cos(w * 9))
    face = dict(mouth="grin", squint=1.0)
    if t >= MICE:
        face = dict(mouth="o", wide=1.0, open_=0.6, look=(-1, -0.6))
    if t >= MICE + 1.2:
        face = dict(mouth="grin", squint=0.8, look=(-1, -0.4))
    return x, y, sq, rot, face, 7


def scene(t):
    cv = Canvas()
    c = cv.c
    x, y, sq, rot, face, last = mint_pos(t)
    # tweaks per gag
    if HITS[2] <= t < HITS[3] - 0.5:                     # stuck on key 3
        x, y = key_x(2), GY
        pull = span(t, HITS[2] + 0.2, HITS[3] - 0.5)
        sq = 1 + 0.6 * pull
        face = dict(mouth="o", wide=0.6, open_=0.3, brows=-0.6, sweat=1.0, look=(1, 0))
    if HITS[6] <= t < HITS[7] - 0.8:                     # slippery key 7: slides and spins on the spot
        x = key_x(6) + 40 * math.sin((t - HITS[6]) * 14)
        y = GY
        rot = 0.3 * math.sin((t - HITS[6]) * 14)
        face = dict(mouth="o", wide=0.8, open_=0.4, brows=-0.5, look=(0, 1))
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (x + 60, GY - 260, 1.35)
    if t >= HITS[7] - 0.9:
        cam = blend(cam, (key_x(7) - 200, GY - 560, 0.95), (t - HITS[7] + 0.9) / 0.5)
    if t >= MICE:
        cam = blend((key_x(7) - 200, GY - 560, 0.95), (key_x(5) - 40, GY - 480, 0.85), (t - MICE) / 0.5)
    shake = 0.0
    for th, amp in ((HITS[7], 22), (MICE, 14)):
        if th <= t < th + 0.3:
            shake = max(shake, amp * (1 - (t - th) / 0.3))
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # concert hall: deep red curtains and spotlights
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#3A0F2A"))
    g.add_color_stop_rgba(1, *hexc("#160616"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.4)
    for k in range(-4, 14):
        cx_ = -600 + k * 180
        c.move_to(cx_, GY - 2600)
        c.curve_to(cx_ + 60, GY - 1400, cx_ - 40, GY - 800, cx_ + 20, GY)
        cv.stroke("#7A1838" if k % 2 else "#5E1230", 160)
    c.restore()
    sunbeams(cv, W * 0.5, -200, "#FFE7B0", 0.13, n=4, spread=0.35, t=t)
    c.save()
    cm.apply(c, 1.0)
    # piano body behind the keys, with the lid
    lid = ease(span(t, MICE - 0.2, MICE + 0.3))
    cv.rrect(K0 - 120, GY - 700, 8 * KW + 240, 740, 40)
    c.set_source(cv.rgrad(K0 + 500, GY - 500, 1400, "#3A2A3C", "#0E0A12", 1, 1))
    c.fill()
    cv.rrect(K0 - 60, GY - 640, 8 * KW + 120, 60, 20)    # music stand with a sheet
    cv.fill("#1C141E")
    c.save()
    c.translate(key_x(3), GY - 700)
    cv.rrect(-160, -200, 320, 220, 10)
    cv.fill("#FFF6E0")
    for q in range(4):
        c.move_to(-130, -160 + q * 40)
        c.line_to(130, -160 + q * 40)
        cv.stroke("#8C7B6A", 3)
    for q in range(8):
        lit = t >= HITS[q]
        cv.ellipse(-110 + q * 32, -40 - NOTES[q] % 12 * 9, 11, 9)
        cv.fill("#E8484A" if lit else "#1C1326")
    c.restore()
    # the mice choir pops up behind the keys
    if t >= MICE - 0.1:
        for q in range(5):
            u = eout(span(t, MICE + q * 0.08, MICE + 0.4 + q * 0.08))
            mx = K0 + 200 + q * 230
            my = lerp(GY - 20, GY - 330, u)
            sing = 0.5 + 0.5 * math.sin(t * 6 + q) if t >= MICE + 0.6 else 0.2
            cv.ellipse(mx, my - 80, 80, 95)              # body
            cv.fill("#B9AFC6")
            cv.ellipse(mx, my - 200, 64, 58)             # head
            cv.fill("#C9C0D6")
            for sd in (-1, 1):
                cv.ellipse(mx + sd * 56, my - 250, 34, 34)
                cv.fill("#C9C0D6")
                cv.ellipse(mx + sd * 56, my - 250, 20, 20)
                cv.fill("#FFB0C8")
                cv.ellipse(mx + sd * 22, my - 210, 8, 10)
                cv.fill("#1C1326")
            cv.ellipse(mx, my - 180, 14, 10)
            cv.fill("#FF8FAF")
            cv.ellipse(mx, my - 160, 14, 14 * sing + 3)  # singing mouth
            cv.fill("#5A1030")
            c.move_to(mx - 34, my - 122)                 # bow tie
            c.line_to(mx, my - 108)
            c.line_to(mx - 34, my - 94)
            c.close_path()
            c.move_to(mx + 34, my - 122)
            c.line_to(mx, my - 108)
            c.line_to(mx + 34, my - 94)
            c.close_path()
            cv.fill("#E8484A")
        for q in range(8):                               # floating notes
            a = (t - MICE - 0.5 - q * 0.2)
            if a > 0:
                nx = K0 + 250 + (q * 197) % 1100
                ny = GY - 500 - a * 260
                cv.ellipse(nx, ny, 22, 16)
                cv.fill("#FFE27A", max(0, 1 - a / 1.6))
                c.move_to(nx + 20, ny)
                c.line_to(nx + 20, ny - 70)
                cv.stroke("#FFE27A", 6, max(0, 1 - a / 1.6))
    # lid front edge lifts up
    c.save()
    c.translate(K0 - 120, GY - 40)
    c.rotate(-0.9 * lid)
    cv.rrect(0, -30, 8 * KW + 240, 40, 16)
    cv.fill("#241A28")
    c.restore()
    # keys: white keys pressed when he lands, black keys between
    for k in range(8):
        down = 0.0
        if HITS[k] <= t < HITS[k] + 0.35:
            down = 22 * (1 - span(t, HITS[k], HITS[k] + 0.35))
        if k == 2 and HITS[2] <= t < HITS[3] - 0.5:
            down = 22
        kx = K0 + k * KW
        cv.rrect(kx + 4, GY + down, KW - 8, 520, 14)
        c.set_source(cv.rgrad(kx + KW * 0.4, GY + 60, 500, "#FFFFFF", "#DCD6E6", 1, 1))
        c.fill()
        if k == 2:                                       # the sticky key: a drip of honey
            cv.ellipse(kx + KW / 2, GY + down + 10, 50, 12)
            cv.fill("#F2B33D", 0.85)
        if k == 6:                                       # the slippery key: a shine
            cv.rrect(kx + 30, GY + down + 20, KW - 60, 12, 6)
            cv.fill("#9FE0FF", 0.8)
    for k in (0, 1, 3, 4, 5):
        bx = K0 + (k + 1) * KW - 50
        bd = 0.0
        if k == 4 and HITS[4] + 0.3 <= t < HITS[5]:
            bd = 20 * (1 - span(t, HITS[4] + 0.3, HITS[4] + 0.6))
        cv.rrect(bx, GY - 60 + bd, 100, 300, 12)
        c.set_source(cv.rgrad(bx + 30, GY, 260, "#4A4456", "#0E0A12", 1, 1))
        c.fill()
    jelly2(cv, x, y, 110, MINT, t, squash=sq, rot=rot, wob=0.3, face=face, ground=GY)
    # a ring where each note lands
    for k, th in enumerate(HITS):
        a = span(t, th, th + 0.4)
        if 0 < a < 1:
            cv.ellipse(key_x(k), GY + 10, 90 + 120 * a, 26 + 30 * a)
            cv.stroke("#FFE27A", 8, 1 - a)
    c.restore()
    vignette(cv, 0.45)
    played = sum(1 for th in HITS if t >= th)
    if t < HITS[7]:
        head_t, col = "8 NOTES. NO HANDS.", "#FFFFFF"
    elif t < MICE:
        head_t, col = "BRAVO!", "#FFD23F"
    else:
        head_t, col = "...WHO ARE YOU?!", "#FFB0C8"
    pop_ = 1.0
    for tt in (HITS[7], MICE):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(88 * pop_) + 1, fill=col)
    if t < MICE:
        cv.text(f"NOTE {played}/8", W / 2, 285, 72, fill="#FFD23F" if played == 8 else "#FFFFFF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=800, seed=7) * 0.02                            # hall air
    for k, th in enumerate(HITS):
        place(buf, tone(note(NOTES[k]), 0.9 if k < 7 else 1.8, "bell", 0.18 if k < 7 else 0.24), th)
        place(buf, tone(note(NOTES[k] - 12), 0.6, "pluck", 0.08), th)
    place(buf, tone(300, 0.6, "sine", 0.1, f_end=500), HITS[2] + 0.3)      # sticky stretch
    place(buf, pop(0.4), HITS[3] - 0.55)
    place(buf, boing(0.3), HITS[4] + 0.3)                                  # black key fling
    for q in range(6):
        place(buf, tone(800 + q * 50, 0.06, "sine", 0.05), HITS[6] + q * 0.1)  # squeaky slip
    place(buf, whoosh(0.5, 0.25), HITS[7] - 0.6)
    place(buf, tone(note(36), 1.5, "bass", 0.2), HITS[7])
    place(buf, tone(500, 0.3, "square", 0.05, f_end=300), MICE - 0.2)      # lid creak
    # the mice choir: a soft 'aah' chord (sine voices with vibrato)
    dur = END - MICE - 0.5
    tt = np.arange(int(dur * SR)) / SR
    for f in (note(72), note(76), note(79), note(84)):
        v = np.sin(TAU * f * tt + 0.02 * np.sin(TAU * 5.5 * tt) * f / 5.5) * 0.05
        v *= np.minimum(1, tt / 0.3) * np.minimum(1, (dur - tt) / 0.5)
        place(buf, v, MICE + 0.5)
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
