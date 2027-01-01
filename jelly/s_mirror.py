"""COPY ME. A bathroom mirror at night. Mint makes faces; his reflection copies... a little late. He tests it:
wave, jump, spin. On the spin the reflection doesn't turn back. It smiles when he doesn't. It waves first.
Then it steps OUT of the mirror and Mint is pulled IN, knocking on the glass from inside.
The new "Mint" winks at us and turns off the light. Shape: a slow build of wrongness, no counter."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.0
GY = 1500
MINT = "#5FE36A"
MX, MY, MW, MH = 740, 620, 520, 760            # the mirror (centre x, top y, width, height), on the right
RX = 330                                        # where the real Mint stands, facing the mirror
SWAP = 8.4
META = dict(
    title="His reflection is 0.5 seconds late... 🪞",
    description="He makes faces at the mirror. The mirror makes faces back. Then it stops copying him.",
    tags=["jelly", "mirror", "reflection", "creepy cute", "funny animation", "twist ending", "shorts"])


def moves(t):
    """What the real Mint does: (x offset, hop, squash, rot, face). He faces the mirror on his right."""
    face = dict(mouth="smile", look=(1, -0.2))
    x, hop, sq, rot = 0.0, 0.0, 1.0, 0.0
    if 0.8 < t < 1.8:                              # wave: wobble side to side
        rot = 0.25 * math.sin((t - 0.8) * 12)
        face = dict(mouth="grin", look=(1, -0.2))
    if 2.2 < t < 3.0:                              # jump
        hop = 280 * math.sin(span(t, 2.2, 3.0) * math.pi)
        sq = 1.2 if t < 2.6 else 0.9
        face = dict(mouth="o", wide=0.4, open_=0.4, look=(1, -0.6))
    if 3.4 < t < 4.2:                              # a spin in the air
        rot = ease(span(t, 3.4, 4.2)) * TAU
        hop = 300 * math.sin(span(t, 3.4, 4.2) * math.pi)
        face = dict(mouth="grin", look=(1, 0))
    if 4.3 <= t < 6.2:                             # he notices
        face = dict(mouth="flat", look=(1, -0.3), squint=0.4, brows=0.3)
    if 6.2 <= t < SWAP:
        face = dict(mouth="o", wide=1.0, open_=0.5, look=(1, -0.3), brows=-0.6, sweat=span(t, 6.2, SWAP))
        x = -60 * ease(span(t, 6.3, 6.8))
    return x, hop, sq, rot, face


def scene(t):
    cv = Canvas()
    c = cv.c
    dark = t >= 11.2
    # camera: over Mint's shoulder to the mirror, slow push in as it gets weirder, hard cut close at the swap
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    far = (545, 1020, 1.0)
    near = (545, 1000, 1.25)
    cam = blend(far, near, t / 8.0)
    if 5.0 < t < 5.9:                               # snap zoom on the reflection's wrong smile
        cam = blend(near, (MX, 1180, 1.9), (t - 5.0) / 0.12) if t < 5.6 else blend((MX, 1180, 1.9), near, (t - 5.6) / 0.3)
    if t >= SWAP:
        cam = blend(near, (520, 1050, 1.15), (t - SWAP) / 0.4)
    if t >= 10.2:
        cam = blend((520, 1050, 1.15), (RX + 60, 1150, 1.6), (t - 10.2) / 0.5)
    shake = 24 * (1 - (t - SWAP) / 0.4) if SWAP <= t < SWAP + 0.4 else 0.0
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    c.save()
    cm.apply(c, 1.0)
    # bathroom: teal tiles, warm bulb lights around the mirror, a sink counter
    g = cairo.LinearGradient(0, -200, 0, GY)
    g.add_color_stop_rgba(0, *hexc("#1E5C63"))
    g.add_color_stop_rgba(1, *hexc("#2F8A8F"))
    c.rectangle(-800, -800, 2700, GY + 1400)
    c.set_source(g)
    c.fill()
    for i in range(-8, 26):
        for j in range(-8, 24):
            cv.rrect(i * 100 + 4, j * 100 + 4, 92, 92, 10)
            cv.fill("#FFFFFF", 0.07, keep=True)
            cv.stroke("#174A50", 3, 0.6)
    # the light of the bulbs
    c.set_source(cv.rgrad(MX, MY + MH / 2, 900, "#FFE7B0", "#FFE7B0", 0.3, 0))
    c.rectangle(-800, -800, 2700, 3000)
    c.fill()
    # mirror frame and bulbs
    cv.rrect(MX - MW / 2 - 40, MY - 40, MW + 80, MH + 80, 60)
    cv.fill("#E9D8B4", keep=True)
    cv.stroke("#A88A5A", 10)
    for k in range(7):
        bx = MX - MW / 2 + k * MW / 6
        cv.ellipse(bx, MY - 40, 28, 28)
        cv.fill("#FFF6D0")
        c.set_source(cv.rgrad(bx, MY - 40, 90, "#FFF6D0", "#FFF6D0", 0.6, 0))
        c.rectangle(bx - 90, MY - 130, 180, 180)
        c.fill()
    # inside the mirror: the reflected bathroom (slightly darker, blue tint)
    c.save()
    cv.rrect(MX - MW / 2, MY, MW, MH, 40)
    c.clip()
    g = cairo.LinearGradient(0, MY, 0, MY + MH)
    g.add_color_stop_rgba(0, *hexc("#17464C"))
    g.add_color_stop_rgba(1, *hexc("#23686D"))
    c.set_source(g)
    c.paint()
    for i in range(-4, 12):
        for j in range(0, 10):
            cv.rrect(MX - MW / 2 + i * 80 + 3, MY + j * 80 + 3, 74, 74, 8)
            cv.stroke("#123A3F", 3, 0.6)
    # the reflection: copies Mint with a delay that grows, then stops copying
    lag = 0.0 if t < 1.6 else (0.18 if t < 2.2 else 0.45)
    rx, rhop, rsq, rrot, rface = moves(t - lag)
    rface = dict(rface)
    if 3.4 <= t < 4.9:                               # the spin: it just doesn't do it, and stares
        rrot, rhop, rsq = 0.0, 0.0, 1.0
        rface = dict(mouth="flat", look=(0, 0), brows=0.2)
    if 4.3 <= t < SWAP:                              # the wrongness: it smiles, then waves first
        rface = dict(mouth="grin", look=(0.6 * math.sin(t * 1.3), -0.2), brows=0.6, squint=0.3)
        rrot = 0.0 if t > 4.9 else rrot
        rx = 0.0
        if 6.2 <= t < SWAP:
            rrot = 0.25 * math.sin((t - 6.2) * 10)
            rface = dict(mouth="grin", look=(0, -0.1), brows=0.8)
    ref_y = MY + MH - 60
    lk = rface.get("look", (0, 0))
    rface["look"] = (-lk[0], lk[1])
    if t < SWAP:
        jelly2(cv, MX - rx, ref_y - rhop, 150, mix(MINT, "#2F8A8F", 0.2), t, squash=rsq, rot=-rrot, wob=0.3,
               face=rface, alpha=0.92)
    else:                                            # after the swap the real Mint is trapped in the glass
        u = t - SWAP
        knock = abs(math.sin(u * 14)) if u > 0.6 else 0.0
        jelly2(cv, MX + 10 * math.sin(u * 30) * (1 - clamp(u / 0.6)), ref_y, 150, mix(MINT, "#2F8A8F", 0.2), t,
               squash=1 - 0.08 * knock, wob=0.5,
               face=dict(mouth="o", wide=1.0, open_=1.0, look=(-1, -0.2), brows=-0.7, sweat=1.0), alpha=0.92)
    # glass shine
    c.move_to(MX - MW / 2 + 60, MY + MH)
    c.line_to(MX - MW / 2 + 260, MY)
    c.line_to(MX - MW / 2 + 360, MY)
    c.line_to(MX - MW / 2 + 160, MY + MH)
    c.close_path()
    cv.fill("#FFFFFF", 0.08)
    if t >= SWAP:                                    # ripples where it stepped out
        u = t - SWAP
        for k in range(3):
            rr = (u * 400 + k * 120) % 500
            if rr < 2:
                continue
            cv.ellipse(MX, MY + MH / 2, rr, rr * 1.2)
            cv.stroke("#BFF6FF", 6, max(0.0, 0.6 - rr / 800))
    c.restore()
    # sink counter in front
    cv.rrect(-200, GY - 80, 1480, 110, 20)
    cv.fill("#F4EEE4", keep=True)
    cv.stroke("#C9BFAE", 6)
    cv.ellipse(1060, GY - 90, 90, 22)
    cv.fill("#DCE4EA", keep=True)
    cv.stroke("#9AA6B6", 5)
    c.rectangle(1050, GY - 190, 20, 100)
    cv.fill("#B8C2CE")
    cv.rrect(40, GY - 230, 70, 150, 20)              # a toothbrush cup
    cv.fill("#FF8FAB", keep=True)
    cv.stroke("#C9506E", 5)
    c.move_to(65, GY - 230)
    c.line_to(50, GY - 330)
    c.move_to(90, GY - 230)
    c.line_to(105, GY - 320)
    cv.stroke("#4FC3F7", 12)
    # the real Mint, seen from behind-ish (in front of the mirror, on the counter)
    mx_, hop, sq, rot, face = moves(t)
    mx = RX + mx_
    if t < SWAP:
        jelly2(cv, mx, GY - 80 - hop, 150, MINT, t, squash=sq, rot=rot, wob=0.3, face=face, ground=GY - 80)
    else:                                            # the reflection stepped out: it stands where Mint was
        u = t - SWAP
        step = eout(clamp(u / 0.4))
        face = dict(mouth="grin", look=(1, 0.2), brows=0.8)
        if 10.2 <= t < 10.7:                          # winks at us
            face = dict(mouth="grin", squint=1.0, brows=0.6)
        if t >= 10.7:
            face = dict(mouth="smile", look=(-1, 0.2), brows=0.7)
        sx_ = lerp(MX, RX, step)                      # it steps out of the glass to where he stood
        jelly2(cv, sx_, GY - 80 - 90 * math.sin(step * math.pi), 150, MINT, t, squash=1.0, wob=0.4, face=face,
               ground=GY - 80)
    droplets(cv, MX, GY - 250, "#BFF6FF", SWAP, t, n=10, r=14, seed=41)
    c.restore()
    vignette(cv, 0.45)
    if dark:                                         # he turns the light off
        c.set_source_rgba(0, 0, 0.02, 0.9 * ease(span(t, 11.2, 11.35)))
        c.paint()
        # only the glow of the trapped one's eyes in the mirror
        c.set_source(cv.rgrad(W * 0.72, 1100, 200, "#BFF6FF", "#BFF6FF", 0.25, 0))
        c.paint()
    # HUD
    if t < 4.3:
        head_t, col = "COPY ME", "#FFFFFF"
    elif t < 6.2:
        head_t, col = "...WAIT.", "#FFD23F"
    elif t < SWAP:
        head_t, col = "THAT'S NOT ME", "#FF6F59"
    elif t < 11.2:
        head_t, col = "WHICH ONE IS REAL?", "#BFF6FF"
    else:
        head_t, col = "", "#FFFFFF"
    pop_ = 1.0
    for tt in (4.3, 6.2, SWAP):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    if head_t:
        cv.text(head_t, W / 2, 180, int(100 * pop_) + 1, fill=col)
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=500, seed=12) * 0.03                         # tap drip room tone
    for q in range(12):
        place(buf, tone(1800, 0.05, "sine", 0.05, f_end=900), 0.5 + q * 0.95)   # drip
    e = 60 / 100 / 2
    mel = [72, 76, 79, 76, 72, 76, 79, 84, 83, 79, 76, 79, 72, 76, 79, 76]
    t, k = 0.0, 0
    while t < END - 0.8:
        detune = 0.0 if t < 4.3 else (0.5 if t < 6.2 else 1.0)         # the tune goes wrong
        quiet = SWAP - 0.2 <= t < SWAP + 0.3
        if not quiet:
            f = note(mel[k % 16]) * (2 ** (-detune * ((k % 3) == 1) / 12))
            place(buf, tone(f, 0.25, "bell", 0.08), t)
            if k % 2 == 0:
                place(buf, tone(note([48, 45, 41, 43][(k // 4) % 4] - 12), 0.4, "bass", 0.15), t)
        t += e
        k += 1
    place(buf, boing(0.3), 2.2)
    place(buf, boing(0.25), 2.2 + 0.45)                                 # the echo jump, late
    place(buf, whoosh(0.6, 0.25), 3.4)
    place(buf, tone(220, 1.2, "sine", 0.12, f_end=180), 5.0)            # uh-oh drone
    place(buf, whoosh(0.5, 0.4), SWAP)
    place(buf, tone(900, 0.5, "sine", 0.15, f_end=200), SWAP)
    for q in range(6):
        place(buf, bonk(0.25), SWAP + 0.7 + q * 0.22)                   # knock knock on glass
    place(buf, tone(1600, 0.12, "bell", 0.1), 10.25)                    # wink
    place(buf, tick(0.5), 11.2)                                          # light switch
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
