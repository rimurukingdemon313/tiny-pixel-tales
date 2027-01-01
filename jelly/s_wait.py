"""HE WAITED ALL DAY: Mint sits on a park bench holding two lollipops, one for his best friend. The clock on the
lamp post races through the day: morning, a rain shower (he opens a tiny umbrella), the sunset, night. Still
nobody. He looks at the second lollipop and sighs. Then something tiny arrives at the end of the bench: a snail,
out of breath, with a little flower. His best friend. They share the lollipops under the stars. Shape: heart,
a time-lapse wait, a slow-friend twist."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from kit2 import *

END = 11.8
GY = 1500                  # ground
SEAT = GY - 330            # bench seat height
MINT = "#5FE36A"
T_NIGHT = 6.8              # day has passed
SIGH = 7.2
SNAIL = 8.6
MEET = 10.0
LX, CY = 860, GY - 880        # lamp post and its clock
META = dict(
    title="He waited all day for his best friend 🐌",
    description="Two lollipops. One bench. Morning, rain, sunset, night. He keeps waiting. His best friend is on the way... slowly.",
    tags=["jelly", "friendship", "waiting", "snail", "wholesome", "cute", "park", "animation", "shorts"])


def hour(t):
    return 9 + 12 * clamp(t / T_NIGHT)      # 9:00 to 21:00


def sky(h):
    stops = [(9, "#8FD3FF", "#DDF3FF"), (13, "#6FB8F2", "#CFEAFF"), (15, "#7E8FA8", "#B8C6D8"),
             (18, "#FF9A6A", "#FFD39A"), (19.5, "#6A4A9A", "#E8799A"), (21, "#15183A", "#2E2A5A")]
    for (h0, a0, b0), (h1, a1, b1) in zip(stops, stops[1:]):
        if h0 <= h <= h1:
            u = (h - h0) / (h1 - h0)
            return mix(a0, a1, u), mix(b0, b1, u)
    return stops[-1][1], stops[-1][2]


def lolly(cv, c, x, y, col, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.move_to(0, 0)
    c.line_to(0, 140)
    cv.stroke("#FFFFFF", 10)
    cv.ellipse(0, 0, 56, 56)
    cv.fill(col)
    for q in range(3):
        c.new_path()
        c.arc(0, 0, 14 + q * 14, q, q + 3.5)
        cv.stroke("#FFFFFF", 6, 0.8)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    h = hour(t)
    top, bot = sky(h)
    rain = span(t, 2.6, 3.0) * (1 - span(t, 4.0, 4.4))
    night = span(t, 5.6, T_NIGHT)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    cam = (560, GY - 520, 1.15)
    if t >= SIGH - 0.3:
        cam = blend(cam, (430, SEAT - 180, 1.7), (t - SIGH + 0.3) / 0.5)
    if t >= SNAIL:
        cam = blend((430, SEAT - 180, 1.7), (620, SEAT - 160, 1.45), (t - SNAIL) / 0.6)
    cm = Cam(cam[0], cam[1], cam[2], 0.0, 0.0, t)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc(top))
    g.add_color_stop_rgba(1, *hexc(bot))
    c.set_source(g)
    c.paint()
    c.save()
    cm.apply(c, 0.4)
    # sun / moon arc
    a = clamp((h - 9) / 11)
    sx, sy = lerp(-300, 1400, a), GY - 1700 - 700 * math.sin(a * math.pi)
    if h < 20:
        cv.ellipse(sx, sy, 110, 110)
        cv.fill("#FFE27A" if h < 17 else "#FFB46A", 1 - 0.7 * rain)
    if night > 0:
        cv.ellipse(1150, GY - 2100, 90, 90)
        cv.fill("#FFF6D0", night)
        cv.ellipse(1185, GY - 2120, 80, 80)
        cv.fill(top, night)
        for k in range(40):
            cv.ellipse((k * 137) % 2200 - 500, GY - 2600 + (k * 211) % 1100, 5, 5)
            cv.fill("#FFFFFF", night * (0.5 + 0.5 * math.sin(t * 3 + k)))
    for k in range(-3, 10):                          # trees far away
        tx = -600 + k * 260
        cv.ellipse(tx, GY - 700 - (k % 3) * 60, 150, 190)
        cv.fill(mix("#5FBF6A", "#1E3A3A", night), 0.9)
    c.restore()
    c.save()
    cm.apply(c, 1.0)
    cv.rrect(-2000, GY, 6000, 1400, 0)               # grass
    cv.fill(mix("#7BD36F", "#1E4030", night))
    cv.rrect(-2000, GY + 60, 6000, 140, 0)           # path
    cv.fill(mix("#E8D3A8", "#4A4260", night))
    # lamp post with a clock
    c.move_to(LX, GY)
    c.line_to(LX, CY + 100)
    cv.stroke("#2A2D3E", 24)
    cv.ellipse(LX, CY, 110, 110)
    cv.fill("#FFFFFF")
    cv.stroke("#2A2D3E", 12)
    hh = (h % 12) / 12 * TAU
    mm = (h % 1) * TAU
    c.move_to(LX, CY)
    c.line_to(LX + 55 * math.sin(hh), CY - 55 * math.cos(hh))
    cv.stroke("#1C1326", 12)
    c.move_to(LX, CY)
    c.line_to(LX + 85 * math.sin(mm), CY - 85 * math.cos(mm))
    cv.stroke("#1C1326", 7)
    if night > 0:                                    # the lamp lights up
        c.save()
        c.translate(LX, CY + 140)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 700)
        g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.45 * night)
        g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0.0)
        c.set_source(g)
        c.arc(0, 0, 700, 0, TAU)
        c.fill()
        c.restore()
    # the bench
    cv.rrect(140, SEAT - 30, 820, 50, 20)
    cv.fill("#B97A4E")
    for q in range(3):
        cv.rrect(140, SEAT - 260 + q * 70, 820, 40, 16)
        cv.fill("#C98456")
    for lx in (200, 900):
        cv.rrect(lx - 15, SEAT, 30, GY - SEAT, 10)
        cv.fill("#2A2D3E")
    # Mint on the bench with two lollipops (his and one for the friend)
    mx, my = 430, SEAT - 30
    face = dict(mouth="smile", look=(1, 0), squint=0.2)
    sq = 1.0
    look = math.sin(t * 1.5)
    if t < SIGH:
        face = dict(mouth="smile" if h < 17 else "flat", look=(1 if look > 0 else -0.3, 0), brows=-0.3 * night)
    if 2.6 <= t < 4.4:
        face = dict(mouth="flat", look=(0, -1), squint=0.3)
    if t >= SIGH:
        face = dict(mouth="sad", look=(0.6, 0.6), brows=-0.7, tear=ease(span(t, SIGH + 0.4, SIGH + 1.0)))
        sq = 0.9 - 0.05 * math.sin(span(t, SIGH, SIGH + 0.8) * math.pi)
    if t >= SNAIL + 0.6:
        face = dict(mouth="o", wide=0.8, open_=0.4, look=(1, 0.2), brows=0.0)
    if t >= MEET:
        face = dict(mouth="grin", squint=1.0)
        sq = 1 + 0.08 * math.sin(t * 16) * math.exp(-(t - MEET) * 2)
    jelly2(cv, mx, my, 120, MINT, t, squash=sq, wob=0.3, face=face, ground=SEAT - 30)
    lolly(cv, c, mx - 150, my - 190, "#FF6F8A", -0.2)
    give = ease(span(t, MEET, MEET + 0.5))
    lolly(cv, c, lerp(mx + 150, 690, give), lerp(my - 190, my - 140, give), "#5FD3E8", lerp(0.2, 0.5, give))
    if 2.6 <= t < 4.4:                               # tiny umbrella
        c.save()
        c.translate(mx, my - 320)
        c.move_to(0, 0)
        c.line_to(0, 180)
        cv.stroke("#2A2D3E", 8)
        c.move_to(-180, 0)
        c.curve_to(-180, -150, 180, -150, 180, 0)
        c.close_path()
        cv.fill("#FFD23F")
        c.restore()
    # the snail: crawls in along the bench, out of breath, with a flower
    if t >= SNAIL - 0.2:
        u = span(t, SNAIL - 0.2, MEET)
        nx = lerp(1050, 690, ease(u))
        ny = SEAT - 30
        c.save()
        c.translate(nx, ny)
        c.move_to(-70, 0)                            # body
        c.curve_to(-70, -40, 40, -40, 90, -60)
        c.line_to(100, -120)
        c.curve_to(110, -140, 130, -130, 120, -100)
        c.line_to(110, 0)
        c.close_path()
        cv.fill("#F2C29A")
        for sd in (-1, 1):                           # eye stalks
            c.move_to(105 + sd * 6, -115)
            c.line_to(105 + sd * 22, -170)
            cv.stroke("#F2C29A", 7)
            cv.ellipse(105 + sd * 22, -175, 12, 12)
            cv.fill("#FFFFFF")
            cv.ellipse(105 + sd * 22 - 3, -175, 6, 6)
            cv.fill("#1C1326")
        cv.ellipse(0, -70, 75, 70)                   # shell
        c.set_source(cv.rgrad(-20, -90, 100, "#E8A86A", "#A8683E", 1, 1))
        c.fill()
        c.new_path()
        c.arc(0, -70, 45, 0, TAU * 0.8)
        cv.stroke("#8A4F2A", 8)
        c.move_to(90, -60)                           # the flower it carries
        c.line_to(150, -160)
        cv.stroke("#3FBF5A", 6)
        for q in range(5):
            cv.ellipse(150 + 20 * math.cos(q * TAU / 5), -170 + 20 * math.sin(q * TAU / 5), 14, 14)
            cv.fill("#FF86D1")
        cv.ellipse(150, -170, 10, 10)
        cv.fill("#FFD23F")
        if t < MEET:                                 # sweat drops: it has been crawling all day
            for q in range(2):
                a = (t * 2 + q * 0.5) % 1
                cv.ellipse(130 + 20 * q, -150 - 40 * a, 8, 10)
                cv.fill("#9FD8FF", 1 - a)
        c.restore()
    if t >= MEET + 0.4:                              # hearts
        for q in range(4):
            a = t - MEET - 0.4 - q * 0.3
            if a > 0:
                c.save()
                c.translate(560 + 30 * math.sin(a * 3 + q), SEAT - 380 - a * 200)
                c.scale(0.5, 0.5)
                c.move_to(0, 30)
                c.curve_to(-60, -10, -30, -60, 0, -30)
                c.curve_to(30, -60, 60, -10, 0, 30)
                cv.fill("#FF6F9A", max(0, 1 - a / 1.6))
                c.restore()
    # rain
    if rain > 0:
        for k in range(80):
            rx = (k * 97 + t * 200) % 1600 - 300
            ry = (k * 211 + t * 2400) % 2200 + GY - 2200
            c.move_to(rx, ry)
            c.line_to(rx - 10, ry + 60)
            cv.stroke("#CFE6FF", 4, 0.7 * rain)
    c.restore()
    vignette(cv, 0.3 + 0.2 * night)
    hh_ = int(h)
    mm_ = int((h % 1) * 60) // 10 * 10
    if t < SIGH:
        head_t, col = "WAITING FOR HIS FRIEND", "#FFFFFF"
    elif t < MEET:
        head_t, col = "...STILL WAITING", "#9FD0FF"
    else:
        head_t, col = "WORTH THE WAIT", "#FFD23F"
    pop_ = 1.0
    for tt in (SIGH, MEET):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head_t, W / 2, 170, int(78 * pop_) + 1, fill=col)
    cv.text(f"{hh_ if hh_ <= 12 else hh_ - 12}:{mm_:02d} {'AM' if hh_ < 12 else 'PM'}", W / 2, 280, 70,
            fill="#FFFFFF" if t < SIGH else "#9FD0FF")
    return cv


def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    birds = [(0.3, 2600), (0.7, 2900), (1.4, 2700), (1.9, 3100), (4.8, 2800), (5.1, 3000)]
    for tt, f in birds:
        place(buf, tone(f, 0.08, "sine", 0.05, f_end=f + 600), tt)
        place(buf, tone(f + 300, 0.06, "sine", 0.04, f_end=f), tt + 0.1)
    # a gentle ticking time-lapse melody that slows into the evening
    mel = [72, 76, 79, 76, 74, 77, 76, 72]
    tt, gap = 0.2, 0.3
    q = 0
    while tt < SIGH:
        place(buf, tone(note(mel[q % 8] - (0 if tt < 5.6 else 5)), 0.35, "bell", 0.07), tt)
        place(buf, tone(2000, 0.02, "square", 0.02), tt)
        tt += gap
        gap = min(0.5, gap * 1.02)
        q += 1
    rain_ = noise(int(1.8 * SR), smooth=2, seed=21) * 0.08
    place(buf, rain_, 2.6)
    place(buf, pop(0.3), 2.6)                                             # umbrella opens
    for q in range(40):                                                   # crickets at night
        place(buf, tone(4200, 0.03, "sine", 0.02), 5.8 + q * 0.16)
    sad = [69, 67, 64, 62, 60]
    for q in range(5):
        place(buf, tone(note(sad[q]), 0.5, "bell", 0.07), SIGH + q * 0.3)
    for q in range(8):                                                    # tiny slow squelches of the snail
        place(buf, tone(300 + q * 10, 0.08, "sine", 0.04, f_end=200), SNAIL + q * 0.18)
    place(buf, chord([note(72), note(76), note(79), note(84)], 1.8, "bell", 0.12), MEET)
    warm = [76, 79, 84, 83, 81, 79, 84]
    for q in range(7):
        place(buf, tone(note(warm[q]), 0.3, "mallet", 0.09), MEET + 0.3 + q * 0.24)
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
