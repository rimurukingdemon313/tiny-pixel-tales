"""SHARK! Mint slips into a fish tank. Under water, quiet. A dark fin cuts through the far water, circling
closer with a heartbeat. He hides behind a castle, a shell, a plant. The fin rises out of the weed... it's a
tiny goldfish wearing a paper fin. Phew, he laughs. Then a huge shadow: its MOM, a goldfish the size of the
tank, opens her mouth. Mint shoots out of the water like a cork. Shape: a suspense build with a double twist."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 11.6
GY = 1650                   # sand floor of the tank
SURF = 420                  # water surface
MINT = "#5FE36A"
REVEAL = 6.6                # the fin rises: a tiny goldfish
MOM = 8.6                   # the huge shadow
CORK = MOM + 1.1            # Mint shoots out of the water
META = dict(
    title="Shark in the fish tank?! Wait for it... 🦈",
    description="A fin is circling. Mint hides. Then the fin comes out of the weeds... and that's not even the twist.",
    tags=["jelly", "shark", "fish tank", "goldfish", "twist ending", "funny animation", "shorts"])


def water(cv, c, t, cx):
    g = cairo.LinearGradient(0, SURF, 0, GY + 200)
    g.add_color_stop_rgba(0, *hexc("#5FD3E8"))
    g.add_color_stop_rgba(0.5, *hexc("#1E8CB0"))
    g.add_color_stop_rgba(1, *hexc("#0F4E78"))
    c.rectangle(cx - 2000, SURF, 4000, 2400)
    c.set_source(g)
    c.fill()
    # light rays from the surface
    for k in range(7):
        x = cx - 900 + k * 300 + 60 * math.sin(t * 0.6 + k)
        c.move_to(x, SURF)
        c.line_to(x + 120, SURF)
        c.line_to(x + 360, GY)
        c.line_to(x + 120, GY)
        c.close_path()
        g = cairo.LinearGradient(0, SURF, 0, GY)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.16)
        g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        c.set_source(g)
        c.fill()
    # caustics on the sand
    c.rectangle(cx - 2000, GY, 4000, 800)
    g = cairo.LinearGradient(0, GY, 0, GY + 500)
    g.add_color_stop_rgba(0, *hexc("#F2D49A"))
    g.add_color_stop_rgba(1, *hexc("#B8935A"))
    c.set_source(g)
    c.fill()
    for k in range(40):
        x = cx - 1000 + (k * 97) % 2000 + 30 * math.sin(t * 1.3 + k)
        y = GY + 20 + (k * 53) % 300
        cv.ellipse(x, y, 40, 10)
        cv.stroke("#FFFFFF", 4, 0.25)
    for k in range(30):
        x = cx - 1000 + (k * 131) % 2000
        cv.ellipse(x, GY + 40 + (k * 29) % 200, 12, 8)
        cv.fill(["#FF8FAB", "#FFFFFF", "#8FD3FF"][k % 3], 0.9)


def weed(cv, c, x, h, t, col="#2FAF6A"):
    for k in range(5):
        sway = 40 * math.sin(t * 1.5 + k + x * 0.01)
        c.move_to(x + k * 24, GY + 10)
        c.curve_to(x + k * 24 + sway, GY - h * 0.4, x + k * 24 - sway, GY - h * 0.7, x + k * 24 + sway * 1.4, GY - h)
        cv.stroke(col, 20)


def castle(cv, c, x):
    cv.rrect(x - 160, GY - 360, 320, 360, 10)
    cv.fill("#C9B8A0", keep=True)
    cv.stroke("#8A7A62", 6)
    for k in range(4):
        c.rectangle(x - 160 + k * 90, GY - 410, 60, 50)
        cv.fill("#C9B8A0", keep=True)
        cv.stroke("#8A7A62", 6)
    cv.rrect(x - 50, GY - 160, 100, 160, 50)
    cv.fill("#3A2E24")
    cv.rrect(x - 110, GY - 300, 50, 70, 25)
    cv.fill("#3A2E24")
    c.rectangle(x + 120, GY - 560, 14, 160)
    cv.fill("#8A7A62")
    c.move_to(x + 134, GY - 560)
    c.line_to(x + 230, GY - 530)
    c.line_to(x + 134, GY - 500)
    c.close_path()
    cv.fill("#FF6F59")


def goldfish(cv, x, y, s, t, face=1, mouth=0.2, eye_look=(0, 0), paper_fin=False):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    wig = math.sin(t * 12)
    c.move_to(-80, 0)
    c.curve_to(-150, -60 + wig * 10, -170, -40, -160, 0)
    c.curve_to(-170, 40, -150, 60 + wig * 10, -80, 0)
    cv.fill("#FF9F1C", keep=True)
    cv.stroke("#C9600E", 4)
    cv.ellipse(0, 0, 110, 80)
    c.set_source(cv.rgrad(20, -30, 140, "#FFD08A", "#FF8C1A", 1, 1))
    c.fill_preserve()
    cv.stroke("#C9600E", 5)
    for k in range(4):                                  # scales
        c.arc(-30 + k * 24, 0, 22, -1.2, 1.2)
        cv.stroke("#FFB347", 3, 0.7)
    cv.ellipse(55, -20, 26, 28)
    cv.fill("#FFFFFF", keep=True)
    cv.stroke("#1C1326", 3)
    cv.ellipse(60 + eye_look[0] * 8, -18 + eye_look[1] * 8, 13, 15)
    cv.fill("#1C1326")
    cv.ellipse(55 + eye_look[0] * 8, -24 + eye_look[1] * 8, 5, 5)
    cv.fill("#FFFFFF")
    cv.ellipse(100, 20, 14, 8 + 30 * mouth)
    cv.fill("#8A1A2A")
    cv.ellipse(40, 30, 14, 8)
    cv.fill("#FF6F8A", 0.5)
    if paper_fin:                                       # a folded paper fin on a string
        c.move_to(-30, -70)
        c.line_to(20, -250)
        c.line_to(60, -70)
        c.close_path()
        cv.fill("#6E7A8A", keep=True)
        cv.stroke("#3D4756", 4)
        c.move_to(-50, -60)
        c.line_to(80, -60)
        cv.stroke("#FFFFFF", 3, 0.8)
    c.restore()


def fin(cv, x, y, s):
    c = cv.c
    c.move_to(x - 60 * s, y)
    c.curve_to(x - 20 * s, y - 120 * s, x + 30 * s, y - 180 * s, x + 50 * s, y - 190 * s)
    c.curve_to(x + 40 * s, y - 100 * s, x + 60 * s, y - 40 * s, x + 80 * s, y)
    c.close_path()
    cv.fill("#1B2A3A", 0.85)


def mom(cv, x, y, s, t, open_=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(-s, s)                                      # she faces left, toward Mint
    cv.ellipse(0, 0, 1100, 800)
    c.set_source(cv.rgrad(200, -300, 1300, "#FFC070", "#E0700E", 1, 1))
    c.fill_preserve()
    cv.stroke("#9A4A0A", 14)
    for k in range(8):
        c.arc(-500 + k * 110, 0, 110, -1.2, 1.2)
        cv.stroke("#FFB347", 10, 0.6)
    cv.ellipse(500, -250, 200, 210)
    cv.fill("#FFFFFF", keep=True)
    cv.stroke("#1C1326", 10)
    cv.ellipse(470, -230, 110, 120)
    cv.fill("#1C1326")
    cv.ellipse(430, -290, 40, 40)
    cv.fill("#FFFFFF")
    c.move_to(350, -480)
    c.line_to(650, -420)
    cv.stroke("#9A4A0A", 30)
    cv.ellipse(900, 150, 160, 60 + 280 * open_)
    cv.fill("#6A0F1F")
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    # Mint's path: falls in, sinks, hides behind castle / shell / weed, laughs, then shoots up like a cork
    splash_t = 0.6
    mx, my = 540, SURF - 300
    face = dict(mouth="grin", look=(0, 1))
    sq, rot, wob = 1.0, 0.0, 0.3
    if t < splash_t:
        my = lerp(SURF - 700, SURF, (t / splash_t) ** 2)
        face = dict(mouth="o", wide=0.8, open_=0.8, look=(0, 1))
    elif t < 1.8:
        u = span(t, splash_t, 1.8)
        my = lerp(SURF, GY - 40, eout(u))
        mx = 540 + 40 * math.sin(t * 3)
        face = dict(mouth="o", wide=0.4, open_=0.3, look=(math.sin(t * 2), 0))
    else:
        my = GY - 20
        mx = 540
        face = dict(mouth="flat", look=(1, 0), squint=0.2)
    hides = [(2.3, 320), (3.7, 760), (5.0, 420)]      # castle, shell, weed (x positions)
    for k, (ht, hx) in enumerate(hides):
        if t >= ht:
            u = span(t, ht, ht + 0.45)
            px = 540 if k == 0 else hides[k - 1][1]
            mx = lerp(px, hx, ease(u))
            my = GY - 20 - 160 * math.sin(u * math.pi)
            face = dict(mouth="o", wide=1.0, open_=0.5, look=(1 if k != 1 else -1, 0), brows=-0.6, sweat=1.0)
            sq = 0.8 if u >= 1 else 1.1
    if t >= REVEAL:
        face = dict(mouth="o", wide=1.0, open_=0.8, look=(1, -0.5), brows=-0.6)
    if t >= REVEAL + 0.5:
        face = dict(mouth="grin", squint=1.0)
        sq = 1 + 0.1 * math.sin(t * 20)
    if t >= MOM:
        face = dict(mouth="o", wide=1.0, open_=1.0, look=(1, -0.3), brows=-0.8, sweat=1.0)
        sq = 1.0
    cork = CORK
    if t >= cork:
        u = span(t, cork, cork + 0.6)
        mx = 420 + 340 * u
        my = lerp(GY - 20, SURF - 1050, eout(u))
        rot = u * TAU * 2
        face = dict(mouth="o", wide=1.0, open_=1.0, look=(0, -1))
        if t >= cork + 0.6:                                 # drops onto the shop shelf between the jars
            v = span(t, cork + 0.6, cork + 0.9)
            my = lerp(SURF - 1050, SURF - 700, v * v)
            rot = 0.0
            if t >= cork + 0.9:
                w_ = t - (cork + 0.9)
                my = SURF - 700
                sq = 1 - 0.35 * math.exp(-w_ * 4) * abs(math.cos(w_ * 9))
                face = dict(mouth="o", wide=0.8, open_=0.4, look=(0.5, 1), sweat=1.0)
                if w_ > 0.6:
                    face = dict(mouth="flat", look=(0.6, 1), squint=0.5, sweat=1.0)
    # the fin path: far, circling closer
    fx = 540 + 900 * math.cos(t * 1.1) * (1 - 0.55 * span(t, 1.5, 6.0))
    fy = lerp(GY - 700, GY - 250, span(t, 1.5, 6.0))
    fs = lerp(0.6, 1.1, span(t, 1.5, 6.0))
    # camera
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    base = (540, GY - 480, 1.15)
    cam = blend((540, SURF, 1.0), base, (t - 0.6) / 1.1)
    if 2.0 < t < REVEAL:                                  # slow push in with the suspense
        cam = (mx * 0.3 + 540 * 0.7, GY - 480 + 120 * span(t, 2.0, REVEAL), 1.15 + 0.35 * span(t, 2.0, REVEAL))
    if t >= REVEAL:
        cam = blend((mx * 0.3 + 540 * 0.7, GY - 360, 1.5), (560, GY - 330, 1.7), (t - REVEAL) / 0.3)
    if t >= MOM:
        cam = blend((560, GY - 330, 1.7), (560, GY - 700, 0.75), (t - MOM) / 0.35)
    if t >= cork:
        cam = blend((560, GY - 700, 0.75), (540, SURF - 420, 0.95), (t - cork) / 0.6)
    shake = 0.0
    for t0, amp in ((splash_t, 16), (MOM, 30), (cork, 26)):
        if t0 <= t < t0 + 0.35:
            shake = max(shake, amp * (1 - (t - t0) / 0.35))
    if 4.5 < t < REVEAL:                                  # a heartbeat thump on the camera
        shake = max(shake, 6 * max(0.0, math.sin(t * 9)) ** 8)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, shake, t)
    # air above the tank: the room (seen at the start and the end)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#FFE9D6"))
    g.add_color_stop_rgba(1, *hexc("#F7C9A8"))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 1.0)
    c.rectangle(-1500, -3000, 3600, SURF + 3000)
    cv.fill("#FFE3CC")
    for k in range(6):                                     # shelves in the pet shop above
        cv.rrect(-900 + k * 500, SURF - 700, 380, 24, 8)
        cv.fill("#C98456")
        for q in range(3):
            cv.rrect(-880 + k * 500 + q * 120, SURF - 840, 100, 140, 24)
            cv.fill(["#8FD3FF", "#FFE08A", "#FFB4C8"][(k + q) % 3], 0.9)
    water(cv, c, t, cm.cx)
    weed(cv, c, 380, 460, t)
    weed(cv, c, 960, 380, t, "#3FCF7A")
    castle(cv, c, 250)
    # the shell
    c.save()
    c.translate(780, GY + 10)
    c.move_to(-150, 0)
    c.curve_to(-160, -200, 160, -200, 150, 0)
    c.close_path()
    c.set_source(cv.rgrad(-40, -120, 220, "#FFE3EC", "#F2A0B8", 1, 1))
    c.fill_preserve()
    cv.stroke("#C9607E", 6)
    for k in range(5):
        c.move_to(0, 0)
        c.line_to(-130 + k * 65, -150 + abs(k - 2) * 30)
        cv.stroke("#C9607E", 4, 0.7)
    c.restore()
    # the shadowy fin before the reveal
    if 1.5 < t < REVEAL:
        fin(cv, fx, fy, fs)
        cv.shadow(fx, GY + 10, 160 * fs, 20, 0.25 * span(t, 1.5, 6.0))
    # the reveal: rises out of the weed next to Mint
    if t >= REVEAL:
        u = eout(span(t, REVEAL, REVEAL + 0.5))
        gx, gy = 560, lerp(GY + 100, GY - 220, u)
        away = span(t, MOM, MOM + 0.6)                      # it swims behind its mother at the end
        goldfish(cv, gx + 500 * away, gy - 100 * away, 0.9 * (1 - 0.6 * away), t, face=-1,
                 mouth=0.3 + 0.2 * math.sin(t * 8), eye_look=(-0.5, 0.2), paper_fin=True)
        if REVEAL + 0.5 < t < MOM:
            cv.ellipse(gx - 150, gy - 160, 10, 10)          # little bubbles
            cv.stroke("#FFFFFF", 3, 0.7)
    # mom: a huge shadow first, then her face fills the frame
    if t >= MOM - 0.2:
        k = eout(span(t, MOM - 0.2, MOM + 0.3)) - 0.25 * ease(span(t, CORK + 1.0, CORK + 1.6))
        mom(cv, lerp(2700, 1560, k), GY - 640, 0.95, t, open_=ease(span(t, MOM + 0.5, MOM + 1.0)))
    # bubbles rising everywhere
    for k in range(18):
        bx = (k * 137) % 1400 - 150
        by = GY - ((t * 220 + k * 90) % (GY - SURF))
        cv.ellipse(bx + 20 * math.sin(t * 2 + k), by, 8 + k % 3 * 4, 8 + k % 3 * 4)
        cv.stroke("#FFFFFF", 3, 0.5)
    # Mint (drawn last when hiding is over; behind the castle while hiding there)
    inwater = my > SURF
    jelly2(cv, mx, my, 125, MINT, t, squash=sq, rot=rot, wob=0.5 if inwater else 0.3, face=face,
           ground=GY - 20 if (inwater and t > 1.8 and t < cork) else None,
           vel=(0, -1600) if cork <= t < cork + 0.6 else (0, 0), trail=1.0 if cork <= t < cork + 0.6 else 0.0)
    if 2.75 < t < 3.7:                                      # peeks from behind the castle wall
        castle(cv, c, 250)
        jelly2(cv, 360, GY - 20, 125, MINT, t, wob=0.4, face=dict(mouth="o", wide=1.0, open_=0.4, look=(1, 0),
               brows=-0.6, sweat=1.0))
    droplets(cv, 540, SURF, "#BFF6FF", splash_t, t, n=10, r=18, seed=51)
    droplets(cv, 470, SURF, "#BFF6FF", cork + 0.25, t, n=10, r=18, seed=53)
    # surface line
    c.move_to(cm.cx - 2000, SURF)
    for k in range(80):
        x = cm.cx - 2000 + k * 50
        c.line_to(x, SURF + 8 * math.sin(k * 0.6 + t * 4))
    cv.stroke("#FFFFFF", 6, 0.8)
    c.restore()
    # a blue underwater tint on the whole frame while below the surface
    vignette(cv, 0.45)
    # HUD
    if t < 1.8:
        head_t, col = "SPLASH!", "#FFFFFF"
    elif t < REVEAL:
        head_t, col = "SHARK?!", "#FF6F59"
    elif t < MOM:
        head_t, col = "...OH. IT'S TINY.", "#FFD23F"
    elif t < cork:
        head_t, col = "MOM?!", "#FF6F59"
    else:
        head_t, col = "NOPE!", "#FFFFFF"
    pop_ = 1.0
    for tt in (1.8, REVEAL, MOM, cork):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 180, int(100 * pop_) + 1, fill=col)
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    buf += noise(n, smooth=1200, seed=14) * 0.06                       # underwater hum
    place(buf, whoosh(0.5, 0.3), 0.3)
    place(buf, pop(0.6), 0.6)                                           # splash
    for q in range(10):
        place(buf, tone(500 + q * 90, 0.06, "sine", 0.05, f_end=900), 0.7 + q * 0.09)   # bubbles
    # suspense: a low two-note pulse that speeds up (original, not any film theme)
    t = 1.6
    gap = 0.7
    while t < REVEAL:
        place(buf, tone(55, 0.35, "bass", 0.35), t)
        place(buf, tone(62, 0.35, "bass", 0.3), t + gap * 0.5)
        t += gap
        gap = max(0.28, gap * 0.9)
    for q in range(int((REVEAL - 4.5) / 0.7) + 1):                      # heartbeat
        place(buf, tone(60, 0.12, "sine", 0.35, f_end=40), 4.5 + q * 0.7)
        place(buf, tone(60, 0.1, "sine", 0.25, f_end=40), 4.5 + q * 0.7 + 0.18)
    for ht in (2.3, 3.7, 5.0):
        place(buf, whoosh(0.35, 0.2), ht)
    place(buf, tone(900, 0.3, "bell", 0.1), REVEAL + 0.1)
    e = 60 / 130 / 2
    mel = [72, 76, 79, 76, 74, 77, 79, 77]
    for q in range(8):
        place(buf, tone(note(mel[q]), 0.2, "mallet", 0.1), REVEAL + 0.5 + q * e)   # silly relief tune
    place(buf, tone(70, 1.2, "square", 0.12, f_end=45), MOM)            # BIG
    place(buf, bonk(0.5), MOM)
    place(buf, pop(0.7), CORK)                                           # cork pop
    place(buf, whoosh(0.7, 0.35), CORK)
    place(buf, tone(400, 0.6, "sine", 0.15, f_end=1600), CORK)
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
