"""DON'T LOOK DOWN. Night city. Mint walks a wire between two rooftops to reach Pinky and her heart balloon.
10 steps. A pigeon bounces the wire, the wind spins him under it, a neon sign blinds him, the pigeon pecks...
SNAP at step 9. He falls... the camera pulls all the way back: the city is a cardboard model on a desk.
He drops 20 centimetres onto a pencil. Then a cat's giant eye looks in the window."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 12.6
MINT, PINK = "#5FE36A", "#FF6FA8"
ROOF_L, ROOF_R = (-260, 700), (1340, 700)   # rooftop corners (x, y) where the wire is tied
WIRE_Y = 640
DESK = 2350                                  # the desk top (the model stands on it)
STEP_T = [1.0 + k * 0.78 for k in range(10)]  # when each step lands
SNAP = 8.35
META = dict(
    title="Don't look down... wait for it 🏙️",
    description="Ten steps on a wire to reach her. What could go wrong? Watch the ending twice.",
    tags=["jelly", "tightrope", "city", "twist ending", "funny animation", "cat", "shorts"])


def wire_pos(t):
    """Mint's x on the wire and how far he has got (0..10 steps)."""
    done = sum(1 for s in STEP_T if t >= s)
    x0 = ROOF_L[0] + 180
    x1 = ROOF_R[0] - 180
    if done >= 10:
        return x1, 10
    prev = STEP_T[done - 1] if done else 0.4
    u = ease(span(t, prev, STEP_T[done])) if done < 10 else 1.0
    x = lerp(x0, x1, (done + u) / 10.0)
    return x, done


def sag(x, load_x, load):
    """Wire height at x with a weight at load_x."""
    L, R = ROOF_L[0], ROOF_R[0]
    u = (x - L) / (R - L)
    base = WIRE_Y + 30 * math.sin(u * math.pi)
    lu = (load_x - L) / (R - L)
    k = u / lu if u < lu else (1 - u) / max(1e-3, 1 - lu)
    return base + load * k


def building(cv, x, y, w, h, col, t, seed, neon=None, flick=0.0):
    c = cv.c
    c.rectangle(x, y, w, h)
    c.set_source(cv.rgrad(x + w * 0.3, y, h * 1.2, mix(col, "#FFFFFF", 0.12), mix(col, "#000000", 0.3), 1, 1))
    c.fill()
    c.rectangle(x, y, w, 14)
    cv.fill(mix(col, "#FFFFFF", 0.25))
    for i in range(int(w // 70)):
        for j in range(int(h // 90)):
            hsh = (seed * 97 + i * 31 + j * 17) % 100
            wx, wy = x + 20 + i * 70, y + 40 + j * 90
            lit = hsh < 45
            cv.rrect(wx, wy, 38, 52, 6)
            if lit:
                cv.fill("#FFD98A" if hsh % 3 else "#9FE8FF", 0.95 if hsh % 7 else 0.7)
            else:
                cv.fill("#1B1238", 0.9)
    if neon:
        text, nx, ny, ncol = neon
        on = 1.0 - flick
        c.save()
        cv.rrect(x + nx - 10, y + ny - 60, 200, 110, 18)
        cv.fill("#140C2A", 0.9, keep=True)
        cv.stroke(ncol, 6, 0.4 + 0.6 * on)
        c.restore()
        cv.glow_path(lambda: cv.rrect(x + nx + 10, y + ny - 40, 160, 70, 30), ncol, w=7, glow=on)


def pigeon(cv, x, y, s, t, peck=0.0, flap=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sx_ in (-1, 1):
        c.move_to(sx_ * 14, -10)
        c.line_to(sx_ * 16, 18)
        cv.stroke("#FF7A7A", 7)
    c.rotate(0.5 * peck)
    cv.ellipse(0, -55, 62, 48)
    c.set_source(cv.rgrad(-15, -75, 80, "#B9BCD6", "#6E6F93", 1, 1))
    c.fill_preserve()
    cv.stroke("#3E3D5E", 4)
    c.save()
    c.translate(-10, -60)
    c.rotate(-0.4 - 0.9 * flap)
    cv.ellipse(-20, 0, 45, 22)
    cv.fill("#5E5F85", keep=True)
    cv.stroke("#3E3D5E", 4)
    c.restore()
    cv.ellipse(40, -100, 34, 32)
    cv.fill("#8E90B8", keep=True)
    cv.stroke("#3E3D5E", 4)
    cv.ellipse(30, -82, 22, 10)
    cv.fill("#7FD6B0", 0.8)
    cv.ellipse(48, -108, 9, 9)
    cv.fill("#FF9F43", keep=True)
    cv.stroke("#1C1326", 2)
    cv.ellipse(50, -108, 4, 4)
    cv.fill("#1C1326")
    c.move_to(70, -104)
    c.line_to(96, -96)
    c.line_to(70, -92)
    c.close_path()
    cv.fill("#FFB347", keep=True)
    cv.stroke("#1C1326", 2)
    c.restore()


def balloon(cv, x, y, t):
    c = cv.c
    bx, by = x + 20 * math.sin(t * 1.3), y - 330
    c.move_to(x, y - 40)
    c.curve_to(x + 30, y - 120, bx - 20, by + 140, bx, by + 90)
    cv.stroke("#FFFFFF", 4)
    c.save()
    c.translate(bx, by)
    c.move_to(0, 90)
    c.curve_to(-140, -10, -80, -120, 0, -50)
    c.curve_to(80, -120, 140, -10, 0, 90)
    c.set_source(cv.rgrad(-30, -40, 160, "#FF9FC0", "#E5335F", 1, 1))
    c.fill_preserve()
    cv.stroke("#9E1F3F", 5)
    cv.ellipse(-40, -40, 18, 28)
    cv.fill("#FFFFFF", 0.6)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    x, done = wire_pos(t)
    # Mint on the wire
    bounce = 0.0
    wob = 0.3
    flip = 0.0
    if 3.0 <= t < 3.9:                         # pigeon lands: the wire twangs, Mint flies up and lands back
        u = span(t, 3.0, 3.9)
        bounce = -190 * math.sin(u * math.pi)
    if 4.7 <= t < 5.7:                         # wind spins him round the wire
        flip = ease(span(t, 4.7, 5.7)) * TAU
    load = 60 + 40 * math.sin(t * 9) * (1 if t < SNAP else 0)
    wy = sag(x, x, load)
    my = wy + bounce
    falling = t >= SNAP
    fall_u = span(t, SNAP, 10.0)
    if falling:
        my = wy + 2400 * fall_u ** 2 * (DESK - 60 - wy) / 2400
        my = lerp(wy, DESK, fall_u ** 2)
        if t >= 10.0:                           # lands on the pencil and bounces
            w_ = t - 10.0
            my = DESK - 130 * abs(math.sin(w_ * 7)) * math.exp(-w_ * 2.5)
    # ---- camera: close on the walk, then the big pull-back
    walk_cam = (x + 60, WIRE_Y + 160, 1.22)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    if t < 0.9:
        cam = blend((ROOF_L[0] + 120, WIRE_Y + 130, 1.4), walk_cam, t / 0.9)   # the drop below him
    elif t < SNAP:
        cam = walk_cam
        if 6.0 < t < 6.8:
            cam = (cam[0], cam[1], cam[2] + 0.5 * math.sin(span(t, 6.0, 6.8) * math.pi))
    elif t < 9.3:
        cam = blend(walk_cam, (x, my - 100, 1.2), (t - SNAP) / 0.3)
    else:                                       # pull back to see the desk
        k = ease(span(t, 9.3, 10.4))
        z = math.exp(lerp(math.log(1.0), math.log(0.2), k))
        cam = (lerp(x, 560, k), lerp(my - 100, 1500, k), z)
        if t > 11.2:                            # push toward the cat's eye
            k2 = ease(span(t, 11.2, 11.9))
            cam = (lerp(560, 2500, k2), lerp(1500, 700, k2), lerp(0.2, 0.3, k2))
    shake = 0.0
    for t0, amp in ((3.0, 20), (SNAP, 34), (10.0, 24)):
        if t0 <= t < t0 + 0.35:
            shake = max(shake, amp * (1 - (t - t0) / 0.35))
    cm = Cam(cam[0], cam[1], cam[2], 0.025 * math.sin(t * 1.9), shake, t)
    # ---- the room: dark wall, window with the cat, desk, lamp (seen only when zoomed out)
    c.set_source_rgb(*hexc("#20173A")[:3])
    c.paint()
    c.save()
    cm.apply(c, 1.0)
    c.rectangle(-9000, -9000, 18000, 18000)
    cv.fill("#2A1F4A")
    # window on the wall with the cat's eye
    cv.rrect(2200, -1400, 2200, 2300, 60)
    cv.fill("#151028", keep=True)
    cv.stroke("#4B3C7A", 40)
    eye_k = span(t, 10.9, 11.5)
    if eye_k > 0:
        cx_, cy_ = 3300, -200
        cv.ellipse(cx_, cy_, 900, 700 * eye_k)
        c.set_source(cv.rgrad(cx_, cy_, 900, "#FFE066", "#E0A100", 1, 1))
        c.fill()
        cv.ellipse(cx_ + 60 * math.sin(t * 3), cy_, 140, 650 * eye_k)
        cv.fill("#140C1F")
        cv.ellipse(cx_ - 260, cy_ - 260 * eye_k, 120, 90 * eye_k)
        cv.fill("#FFFFFF", 0.85)
        for k in range(5):                      # fur around the window edge
            cv.ellipse(cx_ - 1100 + k * 550, cy_ + 900, 380, 250)
            cv.fill("#F29E4C")
    # painted cardboard backdrop: the "sky"
    cv.rrect(-900, -800, 3000, 2600, 20)
    g = cairo.LinearGradient(0, -800, 0, 1800)
    g.add_color_stop_rgba(0, *hexc("#1A1346"))
    g.add_color_stop_rgba(0.6, *hexc("#4A2C7A"))
    g.add_color_stop_rgba(1, *hexc("#C0508F"))
    c.set_source(g)
    c.fill()
    for k in range(80):
        sx, sy = -880 + (k * 367) % 2960, -780 + (k * 211) % 1500
        cv.ellipse(sx, sy, 5 + k % 3 * 2, 5 + k % 3 * 2)
        cv.fill("#FFFFFF", 0.5 + 0.5 * (math.sin(t * 3 + k) > 0))
    cv.ellipse(1700, -300, 160, 160)
    cv.fill("#FFF3C0")
    cv.ellipse(1760, -330, 150, 150)
    cv.fill("#2A1B55")                          # a crescent moon, painted
    c.rectangle(-900, 1780, 3000, 20)
    cv.fill("#8B6B4A")                          # the edge of the card
    # far buildings (model boxes)
    for k in range(9):
        bx = -880 + k * 330
        bh = 700 + (k * 173) % 500
        building(cv, bx, DESK - bh - 200, 300, bh, "#3B2A6E", t, 100 + k)
    # the street at the foot of the model: it shows how far down it is
    c.rectangle(-900, DESK - 90, 3000, 90)
    cv.fill("#15102A")
    for k in range(22):
        lx = -900 + ((k * 263 + t * (420 if k % 2 else -380)) % 3000)
        cv.ellipse(lx, DESK - 45 + (12 if k % 2 else -12), 14, 6)
        cv.fill("#FFE27A" if k % 2 else "#FF5E5E", 0.95)
    for k in range(12):
        c.move_to(-900 + k * 260, DESK - 45)
        c.line_to(-900 + k * 260 + 120, DESK - 45)
        cv.stroke("#FFFFFF", 4, 0.5)
    # desk
    c.rectangle(-9000, DESK, 18000, 4000)
    g = cairo.LinearGradient(0, DESK, 0, DESK + 2500)
    g.add_color_stop_rgba(0, *hexc("#C98456"))
    g.add_color_stop_rgba(1, *hexc("#6E3B22"))
    c.set_source(g)
    c.fill()
    # lamp light pool
    c.set_source(cv.rgrad(700, DESK + 200, 3200, "#FFE7A8", "#FFE7A8", 0.35, 0))
    c.rectangle(-9000, -9000, 18000, 18000)
    c.fill()
    # pencil on the desk (the landing spot) and a mug
    cv.rrect(ROOF_R[0] - 900, DESK - 60, 1500, 70, 30)
    cv.fill("#FFC93F", keep=True)
    cv.stroke("#B8890F", 8)
    c.move_to(ROOF_R[0] - 900, DESK - 60)
    c.line_to(ROOF_R[0] - 1100, DESK - 25)
    c.line_to(ROOF_R[0] - 900, DESK + 10)
    c.close_path()
    cv.fill("#F2C48D")
    cv.rrect(ROOF_R[0] + 600, DESK - 60, 90, 70, 10)
    cv.fill("#FF8FAB")
    cv.rrect(-2600, DESK - 1400, 1100, 1400, 90)
    cv.fill("#5BC0BE", keep=True)
    cv.stroke("#2E7F7D", 20)
    c.arc(-1500, DESK - 800, 330, -1.2, 1.2)
    cv.stroke("#5BC0BE", 110)
    # the two rooftops (model boxes, cardboard sides)
    for (rx, w, col, neon) in ((ROOF_L[0] - 520, 700, "#4A3A8A", ("", 160, 420, "#FF5EC4")),
                               (ROOF_R[0] - 180, 700, "#3A4A8A", ("", 260, 700, "#4FE3FF"))):
        flick = 1.0 if (6.05 < t < 6.7 and int(t * 30) % 3 == 0) else 0.0
        building(cv, rx, ROOF_L[1], w, DESK - ROOF_L[1], col, t, int(rx) % 50, neon=neon, flick=flick)
    # the wire (snaps at SNAP into two hanging halves)
    if not falling:
        c.move_to(ROOF_L[0] + 60, WIRE_Y)
        for k in range(1, 41):
            wx = ROOF_L[0] + 60 + (ROOF_R[0] - ROOF_L[0] - 120) * k / 40
            twang = (14 * math.sin(k * 0.8 + t * 60) * math.exp(-(t - 3.0) * 4)) if t >= 3.0 else 0.0
            c.line_to(wx, sag(wx, x, load) + twang)
        cv.stroke("#1C1326", 8)
    else:
        sx = x + 40
        for side in (-1, 1):
            anchor = ROOF_L[0] + 60 if side < 0 else ROOF_R[0] - 60
            c.move_to(anchor, WIRE_Y)
            ang = ease(span(t, SNAP, SNAP + 0.6)) * 1.3
            length = abs(sx - anchor)
            c.line_to(anchor + side * -1 * length * math.cos(ang), WIRE_Y + length * math.sin(ang))
            cv.stroke("#1C1326", 8)
    # Pinky and her balloon on the right roof
    px, py = ROOF_R[0] + 120, ROOF_L[1]
    balloon(cv, px + 60, py, t)
    pface = dict(mouth="smile", look=(-1, 0))
    if 3.0 < t < 8.3:
        pface = dict(mouth="o", wide=0.6, open_=0.4, look=(-1, 0.2))
    if t >= SNAP:
        pface = dict(mouth="o", wide=1.0, open_=1.0, look=(-0.5, 1), brows=-0.6)
    if t >= 10.2:
        pface = dict(mouth="grin", look=(-0.6, 0.9))
    jelly2(cv, px, py, 95, PINK, t, wob=0.3, face=pface, ground=py)
    # the pigeon: lands at 3.0, pecks the wire at 7.4
    pg_x = lerp(x + 900, x + 260, ease(span(t, 2.4, 3.0))) if t < 7.2 else x + 160
    if t >= 2.4:
        pgy = sag(pg_x, x, load) if t >= 3.0 else lerp(WIRE_Y - 500, sag(pg_x, x, load), ease(span(t, 2.4, 3.0)))
        peck = abs(math.sin(t * 18)) if 7.2 < t < SNAP else 0.0
        if t < SNAP + 0.1:
            pigeon(cv, pg_x, pgy, 1.1, t, peck=peck, flap=abs(math.sin(t * 20)) if t < 3.0 else 0.0)
        else:                                   # it flies off
            k = span(t, SNAP, SNAP + 0.8)
            pigeon(cv, pg_x + 600 * k, pgy - 700 * k, 1.1, t, flap=abs(math.sin(t * 24)))
    # Mint
    mface = dict(mouth="o", wide=0.4, open_=0.3, look=(0.2, 1.0), brows=-0.4, sweat=0.0)
    if 0.9 <= t < SNAP:
        mface = dict(mouth="flat", look=(1, -0.2), squint=0.2, brows=0.3)
    if 3.0 <= t < 3.9:
        mface = dict(mouth="o", wide=1.0, open_=0.8, look=(0, -1), brows=-0.6)
    if 4.7 <= t < 5.7:
        mface = dict(mouth="o", wide=0.8, open_=0.6, look=(0, 0), brows=-0.4)
    if 6.05 < t < 6.7:
        mface = dict(mouth="flat", squint=1.0)
    if 7.2 <= t < SNAP:
        mface = dict(mouth="o", wide=1.0, open_=0.5, look=(-1, 0), sweat=span(t, 7.2, SNAP), brows=-0.6)
    if t >= SNAP:
        mface = dict(mouth="o", wide=1.0, open_=1.0, look=(0, 1), brows=-0.8)
    if t >= 10.0:
        mface = dict(mouth="o", wide=0.8, open_=0.5, look=(0.3, -0.3))
    if t >= 11.0:
        mface = dict(mouth="o", wide=1.0, open_=1.0, look=(1, -0.6), brows=-0.7, sweat=1.0)
    rot = 0.08 * math.sin(t * 5) if not falling else fall_u * 5
    if flip:
        c.save()
        c.translate(x, wy)
        c.rotate(flip)
        c.translate(-x, -wy)
        jelly2(cv, x, wy, 110, MINT, t, wob=0.5, face=mface, rot=0.0)
        c.restore()
    else:
        sq = 1 + 0.12 * math.sin(t * 9) if not falling else 1.0
        if t >= 10.0:
            sq = 1 - 0.3 * math.exp(-(t - 10.0) * 4) * abs(math.cos((t - 10.0) * 7))
        jelly2(cv, x, my, 110, MINT, t, squash=sq, rot=rot if t < 10.0 else 0.0, wob=wob, face=mface,
               vel=(0, 1800) if (falling and t < 10.0) else (0, 0), trail=1.0 if (falling and t < 10.0) else 0.0,
               ground=DESK if t >= 9.6 else None)
    droplets(cv, x, DESK, MINT, 10.0, t, n=9, r=16, seed=21)
    c.restore()
    # speed lines while falling
    if SNAP + 0.1 < t < 9.6:
        for k in range(16):
            xx = 80 + (k * 137) % 920
            yy = (k * 311 - int(t * 4200)) % (H + 400) - 200
            c.move_to(xx, yy)
            c.line_to(xx, yy + 280)
            cv.stroke("#FFFFFF", 6, 0.4)
    vignette(cv, 0.4)
    # HUD
    if t < SNAP:
        head_t, col = "DON'T LOOK DOWN", "#FFFFFF"
    elif t < 9.4:
        head_t, col = "SNAP!", "#FF6F59"
    elif t < 10.9:
        head_t, col = "...WAIT.", "#FFD23F"
    else:
        head_t, col = "IT WAS A MODEL", "#FFD23F"
    pop_ = 1.0
    for tt in (SNAP, 9.4, 10.9):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 180, int(100 * pop_) + 1, fill=col)
    if t < SNAP:
        for k in range(10):                     # step dots
            on = k < done
            cv.ellipse(W / 2 - 270 + k * 60, 300, 20, 20)
            cv.fill(MINT if on else "#FFFFFF", 1.0 if on else 0.35, keep=True)
            cv.stroke("#1C1326", 4)
        cv.text(f"{done}/10", W / 2, 375, 54)
    elif t < 9.4:
        cv.text("9/10", W / 2, 300, 60, fill="#FF6F59")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=600, seed=5) * 0.05                       # city hum
    e = 60 / 96 / 2
    mel = [69, 72, 76, 74, 72, 69, 67, 69, 72, 76, 79, 77, 76, 72, 74, 76]
    t, k = 0.0, 0
    while t < END:
        quiet = SNAP <= t < 10.0
        if not quiet:
            up = 5 if t >= 10.9 else 0
            place(buf, tone(note(mel[k % 16] + up), 0.35, "bell" if t < SNAP else "mallet", 0.08), t)
            if k % 2 == 0:
                place(buf, tone(note([45, 41, 43, 40][(k // 4) % 4] - 12), 0.5, "bass", 0.18), t)
        t += e
        k += 1
    for s in STEP_T:
        if s < SNAP:
            place(buf, tone(300, 0.2, "sine", 0.12, f_end=180), s)       # wire creak
    place(buf, tone(180, 0.6, "pluck", 0.3, f_end=120), 3.0)             # twang
    place(buf, boing(0.35), 3.05)
    place(buf, whoosh(1.0, 0.35), 4.7)                                  # wind
    for q in range(6):
        place(buf, tone(2200, 0.03, "square", 0.04), 6.05 + q * 0.11)   # neon buzz
    for q in range(5):
        place(buf, tick(0.25), 7.3 + q * 0.2)                           # peck peck
    place(buf, pop(0.7), SNAP)                                           # SNAP
    place(buf, tone(900, 1.5, "sine", 0.2, f_end=120), SNAP + 0.05)      # falling whistle
    place(buf, bonk(0.5), 10.0)
    place(buf, boing(0.3), 10.05)
    place(buf, tone(700, 0.4, "square", 0.05, f_end=1400), 10.9)         # cat meow-ish
    place(buf, tone(1400, 0.5, "square", 0.05, f_end=600), 11.1)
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
