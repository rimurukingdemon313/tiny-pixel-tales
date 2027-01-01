"""TEN DOMINOES: Mint sets up ten dominoes across the playroom floor to ring a little bell at the end. Counted at
the top. He tips the first one: click, click, click... one wobbles and nearly stops, the gap at number 7 is too
wide so he throws himself in as a domino, and it keeps going to number 10... which falls on the cat's tail. The cat
jumps, lands on a toy piano and the bell rings anyway. Shape: a chain reaction with a counter."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 9.2
GY = 1450
MINT = "#5FE36A"
N = 10
DX0, DSP = 300, 260            # domino positions
T0, DT = 1.3, 0.42             # domino k starts falling at T0 + k*DT (after a wobble at 4)
WOB = 4                        # index of the one that wobbles
GAP = 6                        # index where he fills the gap (he IS domino 6)
CAT = T0 + N * DT + 0.9
BELL = CAT + 1.0
COLS = ["#FF5F6D", "#FFD23F", "#5FD3E8", "#C79BFF", "#FF9A3C", "#7BE08F"]
META = dict(
    title="10 dominoes to ring the bell 🔔 (he becomes one)",
    description="Ten dominoes, one bell. The gap at seven is too wide. So Mint does what any jelly would do.",
    tags=["jelly", "dominoes", "chain reaction", "satisfying", "cat", "playroom", "twist ending", "funny animation", "shorts"])


def fall_t(k):
    t = T0 + k * DT
    if k > WOB:
        t += 0.6                                  # the wobble delays the rest
    return t


def angle(k, t):
    tk = fall_t(k)
    if k == WOB and tk - 0.6 <= t < tk:          # wobbles back and forth first
        return 0.35 * math.sin((t - tk + 0.6) * 12) * (1 - span(t, tk - 0.6, tk))
    u = span(t, tk, tk + 0.3)
    return 1.35 * ease(u)


def domino(cv, c, x, a, col):
    c.save()
    c.translate(x + 40, GY)
    c.rotate(a)
    cv.rrect(-80, -300, 80, 300, 16)
    c.set_source(cv.rgrad(-50, -200, 280, mix(col, "#FFFFFF", 0.4), col, 1, 1))
    c.fill()
    for q in range(2):
        cv.ellipse(-40, -220 + q * 140, 14, 14)
        cv.fill("#FFFFFF", 0.9)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    gx = DX0 + GAP * DSP
    # Mint: pushes the first one, runs along, and dives in as domino GAP
    mx, my, sq, rot = DX0 - 180, GY, 1.0, 0.0
    face = dict(mouth="grin", look=(1, 0), squint=0.4)
    if t < T0:
        mx = DX0 - 180 + 60 * ease(span(t, 0.6, T0))
        face = dict(mouth="o", wide=0.3, open_=0.3, look=(1, 0))
    if t >= T0:
        u = span(t, T0, fall_t(GAP) - 0.35)
        mx = lerp(DX0 - 120, gx - 20, u)
        my = GY - abs(math.sin(u * 14)) * 60
        face = dict(mouth="grin", look=(1, 0))
        if fall_t(WOB) - 0.6 <= t < fall_t(WOB):
            face = dict(mouth="o", wide=1.0, open_=0.5, look=(-1, -0.5), brows=-0.6, sweat=1.0)
    td = fall_t(GAP)
    if t >= td - 0.35:                             # stretches tall like a domino, then tips
        u = span(t, td - 0.35, td)
        mx = gx + 40
        my = GY
        sq = 1 + 1.3 * ease(u)
        face = dict(mouth="flat", look=(-1, 0), brows=-0.5, squint=0.4)
        if t >= td:
            rot = 1.35 * ease(span(t, td, td + 0.3))
            face = dict(mouth="o", wide=1.0, open_=0.6, look=(1, 0))
    if t >= td + 0.6:
        w = t - td - 0.6
        sq = 1 + 1.3 * math.exp(-w * 5)
        rot = 1.35 * math.exp(-w * 4)
        face = dict(mouth="grin", squint=0.6, look=(1, -0.3))
    if t >= CAT:                                   # he bounces in to see it
        face = dict(mouth="o", wide=1.0, open_=0.6, look=(1, -1))
        u = span(t, CAT, BELL + 0.1)
        mx = lerp(gx + 40, DX0 + DSP * (N - 1) + 300, u)
        my = GY - 30 - abs(math.sin(u * math.pi * 3)) * 170
        sq, rot = 1.0, 0.0
    if t >= BELL + 0.2:
        face = dict(mouth="grin", squint=1.0)
        my = GY - abs(math.sin((t - BELL) * 8)) * 70
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    lead = float(np.interp(t, [fall_t(k) for k in range(N)], [DX0 + k * DSP for k in range(N)]))
    if t < CAT - 0.3:                              # never leave Mint behind
        lead = min(lead, mx + 180) if t < td + 0.25 else lead
    cam = (lead + 120, GY - 250, 1.35)
    if t < T0:
        cam = blend((DX0 + 420, GY - 420, 0.72), (DX0 + 120, GY - 250, 1.35), t / T0)
    if t >= CAT - 0.3:
        last = DX0 + DSP * (N - 1)
        cam = blend((last + 120, GY - 250, 1.35), (last + 560, GY - 500, 0.95), (t - CAT + 0.3) / 0.5)
    shake = 0.0
    for th, amp in ((CAT, 16), (BELL, 12)):
        if th <= t < th + 0.3:
            shake = max(shake, amp * (1 - (t - th) / 0.3))
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # playroom: pastel wall, shelves with toys, a big window
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#FFE0EC"))
    g.add_color_stop_rgba(1, *hexc("#F7C0D6"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.55)
    for k in range(-2, 16):
        sx = -400 + k * 340
        cv.rrect(sx, GY - 1100, 280, 20, 6)
        cv.fill("#C98456")
        cv.rrect(sx + 30, GY - 1240, 80, 140, 20)   # toy blocks and a ball
        cv.fill(COLS[k % 6], 0.8)
        cv.ellipse(sx + 190, GY - 1170, 60, 60)
        cv.fill(COLS[(k + 2) % 6], 0.8)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    cv.rrect(-1000, GY, 6000, 1400, 0)             # floor: a rug with a road drawn on it
    cv.fill("#9FD3E8")
    c.move_to(-1000, GY + 140)
    c.line_to(5000, GY + 140)
    cv.stroke("#FFFFFF", 10, 0.6)
    # dominoes (number GAP is missing: Mint fills it)
    for k in range(N):
        if k == GAP:
            continue
        domino(cv, c, DX0 + k * DSP, angle(k, t), COLS[k % 6])
    # the finger-flick on the first one
    if 0.9 <= t < T0 + 0.2:
        cv.ellipse(DX0 - 20, GY - 250, 40, 40)
        cv.stroke("#FFFFFF", 6, 1 - span(t, 0.9, T0 + 0.2))
    jelly2(cv, mx, my, 100, MINT, t, squash=sq, rot=rot, wob=0.3, face=face, ground=GY)
    # the cat asleep at the end, tail across the floor; jumps when the last domino lands
    last = DX0 + DSP * (N - 1)
    cxp = last + 520
    jump = span(t, CAT, CAT + 0.9)
    cy = GY - 900 * math.sin(jump * math.pi) if 0 < jump < 1 else GY
    cxx = lerp(cxp, cxp + 350, jump)
    c.save()
    c.translate(cxx, cy)
    cv.ellipse(0, -110, 190, 120)                  # body
    cv.fill("#F2A65A")
    cv.ellipse(150, -200, 90, 80)                  # head
    cv.fill("#F2A65A")
    for sd in (-1, 1):
        c.move_to(150 + sd * 40, -260)
        c.line_to(150 + sd * 70, -330)
        c.line_to(150 + sd * 90, -250)
        c.close_path()
        cv.fill("#F2A65A")
    eyes = t >= CAT
    for sd in (-1, 1):
        if eyes:
            cv.ellipse(150 + sd * 30, -210, 14, 18)
            cv.fill("#1C1326")
        else:
            c.move_to(150 + sd * 30 - 14, -210)
            c.line_to(150 + sd * 30 + 14, -210)
            cv.stroke("#1C1326", 6)
    for q in range(3):
        cv.rrect(-120 + q * 80, -200, 30, 90, 10)
        cv.fill("#D98A3A", 0.6)
    c.move_to(-180, -80)                           # tail along the floor
    c.curve_to(-300, -20, -360, 0, -420 + (140 if eyes else 0), 0)
    cv.stroke("#F2A65A", 34)
    c.restore()
    # toy piano and the bell on top
    px = cxp + 350
    cv.rrect(px - 160, GY - 260, 320, 260, 30)
    cv.fill("#5FA8D3")
    for q in range(6):
        cv.rrect(px - 140 + q * 48, GY - 130, 40, 110, 8)
        cv.fill("#FFFFFF")
    ring = 0.4 * math.sin((t - BELL) * 30) * math.exp(-(t - BELL) * 2) if t >= BELL else 0
    c.save()
    c.translate(px, GY - 260)
    c.rotate(ring)
    c.move_to(-70, 0)
    c.curve_to(-70, -160, 70, -160, 70, 0)
    c.close_path()
    c.set_source(cv.rgrad(-20, -100, 160, "#FFF1A6", "#E0A82A", 1, 1))
    c.fill()
    cv.ellipse(0, -150, 18, 18)
    cv.fill("#E0A82A")
    c.restore()
    if t >= BELL:
        for q in range(3):
            a = span(t, BELL + q * 0.2, BELL + q * 0.2 + 0.6)
            if 0 < a < 1:
                c.new_path()
                c.arc(px, GY - 340, 80 + 180 * a, -2.6, -0.5)
                cv.stroke("#FFD23F", 10, 1 - a)
    c.restore()
    vignette(cv, 0.25)
    fallen = sum(1 for k in range(N) if t >= fall_t(k) + 0.25)
    if t < CAT:
        head_t, col = "10 DOMINOES. 1 BELL.", "#FFFFFF"
    elif t < BELL:
        head_t, col = "...THE CAT?!", "#FF9A3C"
    else:
        head_t, col = "DING!", "#FFD23F"
    pop_ = 1.0
    for tt in (CAT, BELL):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(86 * pop_) + 1, fill=col)
    if t < CAT:
        cv.text(f"{fallen}/10", W / 2, 290, 96, fill="#FFD23F" if fallen == N else "#FFFFFF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    for q in range(int(CAT / 0.21)):                                       # tiptoe bed from the first frame
        place(buf, tone(note([48, 55, 52, 55][q % 4]), 0.16, "pluck", 0.09), q * 0.21)
    for q in range(8):                                                     # happy end
        place(buf, tone(note([72, 76, 79, 84, 79, 84, 88, 91][q]), 0.2, "mallet", 0.1), BELL + 0.2 + q * 0.17)
    for k in range(N):
        tk = fall_t(k) + 0.28
        place(buf, tone(2200 - k * 80, 0.03, "square", 0.08), tk)          # click
        place(buf, tone(note(60 + [0, 2, 4, 5, 7, 9, 11, 12, 14, 16][k]), 0.15, "mallet", 0.1), tk)
    for q in range(6):                                                     # wobble creaks
        place(buf, tone(400 + (q % 2) * 80, 0.08, "sine", 0.06), fall_t(WOB) - 0.6 + q * 0.1)
    place(buf, tone(300, 0.3, "sine", 0.1, f_end=700), fall_t(GAP) - 0.35)  # stretch
    place(buf, tone(900, 0.3, "square", 0.08, f_end=1400), CAT)            # cat yowl-ish squeak
    place(buf, whoosh(0.6, 0.3), CAT)
    for q in range(4):
        place(buf, tone(note([60, 64, 67, 72][q]), 0.2, "square", 0.07), CAT + 0.8 + q * 0.05)   # lands on piano
    place(buf, tone(note(96), 1.5, "bell", 0.2), BELL)
    place(buf, tone(note(91), 1.3, "bell", 0.12), BELL + 0.05)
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
