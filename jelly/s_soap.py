"""WHICH ONE IS NOT A JELLY? Five green blobs on a bathroom shelf, one of them is a bar of soap. The viewer gets a
3-2-1 to guess. Then Mint pokes them one by one: jiggle, jiggle, bubbles! The third is the soap. Then the fifth
one opens two big eyes and says ribbit: it's a frog. Two wrong ones. Shape: a guessing game with a double twist."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 10.8
GY = 1350
MINT = "#5FE36A"
XS = [190, 365, 540, 715, 890]
POKE0, PDT = 3.4, 0.9          # poke k at POKE0 + k*PDT (only the first four)
FROG = POKE0 + 4 * PDT + 0.2
META = dict(
    title="Which one is NOT a jelly? 🧼 (3 seconds)",
    description="Five green blobs. One is a bar of soap. Mint pokes them to find out. You have three seconds to guess first.",
    tags=["jelly", "guess", "puzzle", "soap", "frog", "bathroom", "twist ending", "funny animation", "shorts"])


def blob(cv, c, x, t, k, poked, kind):
    if kind == "soap":                                 # same shape, but matte and still: look closely
        jelly2(cv, x, GY, 80, "#7FD996", t, wob=0.0, face=dict(mouth="smile", blink=True, cheeks=False), alpha=1.0)
        if poked > 0:
            for q in range(10):
                a = ((poked * 1.3 + q * 0.13) % 1.2)
                bx = x - 60 + (q * 37) % 120 + 20 * math.sin(a * 6 + q)
                by = GY - 120 - a * 400
                cv.ellipse(bx, by, 14 + q % 3 * 10, 14 + q % 3 * 10)
                cv.stroke("#FFFFFF", 4, max(0, 1 - a / 1.2))
                cv.fill("#DFF6FF", 0.25 * max(0, 1 - a / 1.2))
        return
    wob = 0.3 + (0.8 * math.exp(-poked * 3) if poked > 0 else 0)
    sq = 1 + (0.25 * math.exp(-poked * 4) * math.sin(poked * 30) if poked > 0 else 0)
    face = None
    if kind == "frog":
        face = dict(mouth="smile", blink=True, cheeks=False)
        if t >= FROG:
            face = dict(mouth="o" if (t - FROG) % 0.6 < 0.2 else "smile", wide=1.0, open_=0.6, look=(-1, 0), cheeks=False)
    jelly2(cv, x, GY, 80, "#5FD37A" if kind != "frog" else "#58C86E", t + k, squash=sq, wob=wob, face=face or dict(mouth="smile", blink=True, cheeks=False), alpha=0.9)
    if kind == "frog" and t >= FROG:                  # frog bits: bulging eyes, feet and a throat pouch
        for sd in (-1, 1):
            cv.ellipse(x + sd * 38, GY - 150, 30, 30)
            cv.fill("#58C86E")
            cv.ellipse(x + sd * 38, GY - 152, 20, 20)
            cv.fill("#FFFFFF")
            cv.ellipse(x + sd * 38 - 4, GY - 150, 10, 12)
            cv.fill("#1C1326")
        for sd in (-1, 1):
            cv.ellipse(x + sd * 70, GY - 6, 36, 14)
            cv.fill("#3FA85A")
        pouch = 0.5 + 0.5 * math.sin((t - FROG) * 10)
        cv.ellipse(x, GY - 50, 40 * pouch + 10, 28 * pouch + 8)
        cv.fill("#C9F2A8", 0.9)


def scene(t):
    cv = Canvas()
    c = cv.c
    kinds = ["jelly", "jelly", "soap", "jelly", "frog"]
    # Mint hops from one to the next and pokes
    mx, my, sq, rot = 540, GY - 380, 1.0, 0.0          # waits on the shelf above at first
    face = dict(mouth="grin", look=(0, 1), squint=0.3)
    if t < POKE0 - 0.5:
        face = dict(mouth="flat", look=(math.sin(t * 3), 1), squint=0.3)
    for k in range(4):
        tk = POKE0 + k * PDT
        if t >= tk - 0.45:
            u = span(t, tk - 0.45, tk)
            px = XS[k - 1] if k > 0 else 540
            py = GY - 180 if k > 0 else GY - 380
            mx = lerp(px, XS[k], ease(u))
            my = lerp(py, GY - 180, u) - 160 * math.sin(u * math.pi)
            face = dict(mouth="o", wide=0.4, open_=0.3, look=(0, 1))
            if u >= 1:
                face = dict(mouth="grin", squint=0.6, look=(0, 1)) if kinds[k] != "soap" else dict(mouth="o", wide=1.0, open_=0.6, look=(0, 1), brows=-0.4)
    if t >= POKE0 + 2 * PDT + 0.1 and t < POKE0 + 3 * PDT - 0.45:
        face = dict(mouth="grin", wide=0.5, look=(0, 1))
    if t >= FROG - 0.5:
        u = span(t, FROG - 0.5, FROG - 0.1)
        mx = lerp(XS[3], XS[4] - 60, ease(u))
        my = GY - 180 - 120 * math.sin(u * math.pi)
        face = dict(mouth="grin", look=(1, 1))
    if t >= FROG:
        face = dict(mouth="o", wide=1.0, open_=1.0, look=(1, 0.5), brows=-0.8, sweat=1.0)
        u = span(t, FROG + 0.2, FROG + 0.6)
        mx = lerp(XS[4] - 60, XS[4] - 330, ease(u))
        my = GY - 180 - 260 * math.sin(u * math.pi)
        rot = -0.4 * math.sin(u * math.pi)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (540, GY - 260, 1.3)
    if t >= POKE0 - 0.5:
        cam = blend(cam, (mx * 0.6 + 540 * 0.4, GY - 260, 1.35), (t - POKE0 + 0.5) / 0.5)
    if t >= FROG:
        cam = blend((mx * 0.6 + 540 * 0.4, GY - 260, 1.35), (XS[4] - 120, GY - 240, 1.55), (t - FROG) / 0.4)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, 0.0, t)
    # bathroom: tiles, mirror, a shelf
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#DFF3F2"))
    g.add_color_stop_rgba(1, *hexc("#B8E0DC"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.8)
    for k in range(-4, 14):
        for q in range(14):
            cv.rrect(-500 + k * 160, GY - 1700 + q * 160, 150, 150, 14)
            cv.fill("#FFFFFF", 0.5)
    cv.rrect(160, GY - 1300, 760, 700, 60)            # mirror
    cv.fill("#CFEFFF")
    cv.stroke("#8AB8C8", 14)
    c.move_to(260, GY - 1200)
    c.line_to(400, GY - 1060)
    cv.stroke("#FFFFFF", 16, 0.7)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    cv.rrect(-300, GY, 1700, 60, 20)                  # the shelf
    c.set_source(cv.rgrad(500, GY + 20, 900, "#FFFFFF", "#D8E6EA", 1, 1))
    c.fill()
    cv.rrect(-300, GY + 60, 1700, 1400, 0)
    cv.fill("#9FD3CF")
    # a toothbrush cup for decoration
    cv.rrect(1050, GY - 220, 120, 220, 30)
    cv.fill("#FF9FB8")
    for q in range(2):
        c.move_to(1080 + q * 50, GY - 200)
        c.line_to(1060 + q * 70, GY - 420)
        cv.stroke(["#5FD3E8", "#FFD23F"][q], 14)
    # the five blobs (numbered tags under them for guessing)
    for k, x in enumerate(XS):
        poked = (t - (POKE0 + k * PDT)) if (k < 4 and t >= POKE0 + k * PDT) else 0.0
        blob(cv, c, x, t, k, poked, kinds[k])
        cv.ellipse(x, GY + 50, 30, 30)
        cv.fill("#FFFFFF")
        c.save()
        c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(40)
        c.move_to(x - 12, GY + 64)
        c.set_source_rgba(*hexc("#1C1326"))
        c.show_text(str(k + 1))
        c.restore()
        if k < 4 and t >= POKE0 + k * PDT + 0.1:     # check or cross under each poked one
            ok = kinds[k] != "soap"
            cv.ellipse(x, GY - 250, 36, 36)
            cv.fill("#7BE08F" if ok else "#FF5F6D")
    jelly2(cv, mx, my, 100, MINT, t, squash=sq, rot=rot, wob=0.3, face=face)
    # a pointing finger-like poke
    for k in range(4):
        tk = POKE0 + k * PDT
        a = span(t, tk, tk + 0.25)
        if 0 < a < 1:
            cv.ellipse(XS[k], GY - 160, 60 + 60 * a, 20 + 20 * a)
            cv.stroke("#FFFFFF", 6, 1 - a)
    c.restore()
    vignette(cv, 0.25)
    if t < POKE0 - 0.5:
        head_t, col = "WHICH ONE IS SOAP?", "#FFFFFF"
    elif t < POKE0 + 2 * PDT + 0.1:
        head_t, col = "POKE TEST", "#FFFFFF"
    elif t < FROG:
        head_t, col = "NUMBER 3 IS SOAP!", "#FFD23F"
    else:
        head_t, col = "...AND 5 IS A FROG?!", "#7BE08F"
    pop_ = 1.0
    for tt in (POKE0 - 0.5, POKE0 + 2 * PDT + 0.1, FROG):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(84 * pop_) + 1, fill=col)
    if 0.4 <= t < POKE0 - 0.5:
        left = 3 - int((t - 0.4) / ((POKE0 - 0.9) / 3))
        cv.text(str(max(1, left)), W / 2, 310, 140, fill="#FF6F59" if left <= 1 else "#FFFFFF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    for s_ in range(3):
        place(buf, tone(note(72 - s_ * 2), 0.15, "square", 0.08), 0.4 + s_ * (POKE0 - 0.9) / 3)
    e = 60 / 120 / 2
    walk = [60, 64, 67, 64, 62, 65, 69, 65]
    for q in range(int((FROG - POKE0 + 0.5) / e)):
        place(buf, tone(note(walk[q % 8]), 0.12, "pluck", 0.1), POKE0 - 0.5 + q * e)
    kinds = ["jelly", "jelly", "soap", "jelly"]
    for k in range(4):
        tk = POKE0 + k * PDT
        place(buf, boing(0.12), tk - 0.45)
        if kinds[k] == "soap":
            for q in range(8):
                place(buf, tone(700 + q * 120, 0.06, "sine", 0.06, f_end=1100), tk + q * 0.06)
            place(buf, tone(note(79), 0.2, "square", 0.08), tk + 0.1)
        else:
            place(buf, tone(300, 0.3, "sine", 0.1, f_end=600), tk)        # jiggle
    for q in range(3):                                                    # ribbit
        place(buf, tone(180, 0.09, "square", 0.14, f_end=120), FROG + q * 0.6)
        place(buf, tone(200, 0.09, "square", 0.12, f_end=130), FROG + q * 0.6 + 0.12)
    place(buf, whoosh(0.4, 0.2), FROG + 0.2)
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
