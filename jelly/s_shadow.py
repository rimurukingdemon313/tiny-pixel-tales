"""THE SHADOW: night street. Behind Mint, on the wall, a huge shadow with horns. He walks, it walks. He runs, it grows. Dead
end. It fills the wall... and round the corner comes a kitten the size of a bean, in front of a lamp, carrying the scarf
he dropped in the first second. Shape: a growing threat, a tiny reveal, and a kindness."""
from kit3 import *

END = 11.0
GY = 1420
STOP1, RUN, WALL, REVEAL, GIVE = 2.2, 3.9, 5.8, 7.6, 9.1
META = dict(
    title="Something is following him... 🌙 (it gets bigger)",
    description="A dark street, one small jelly, and a shadow that keeps growing. Look at what he drops in the first second.",
    tags=["jelly", "shadow", "night", "suspense", "kitten", "wholesome twist", "cute", "twist ending", "shorts"])


def pos(t):
    return key(t, [(0, 300), (STOP1, 1000), (STOP1 + 0.7, 1000), (RUN, 1420), (WALL, 3000), (END, 3000)], lambda u: u)


def cat_shadow(c, s):
    """Silhouette facing right, drawn up from its feet at the origin, about 400 tall at s = 1."""
    c.save()
    c.scale(s, s)
    c.move_to(-150, 0)
    c.curve_to(-170, -150, -140, -240, -60, -250)
    c.curve_to(-70, -300, -70, -340, -66, -400)           # left ear, like a horn
    c.line_to(-10, -350)
    c.curve_to(20, -356, 50, -356, 76, -350)
    c.line_to(134, -404)
    c.curve_to(140, -340, 140, -300, 126, -262)
    c.curve_to(120, -220, 104, -200, 90, -190)
    c.curve_to(120, -120, 120, -60, 120, 0)
    c.close_path()
    c.restore()


def scarf(cv, x, y, a=1.0, t=0.0):
    c = cv.c
    c.move_to(x - 60, y - 4)
    c.curve_to(x - 20, y - 26 + 6 * math.sin(t * 5), x + 20, y + 12, x + 60, y - 10)
    cv.stroke("#FF4F5E", 26, a, keep=False)
    for q in range(3):
        c.move_to(x - 36 + q * 34, y - 24)
        c.line_to(x - 32 + q * 34, y + 8)
        cv.stroke("#FFFFFF", 8, a)


def kitten(cv, x, y, s, t, happy=False, carry=True):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(-50, -30)
    c.curve_to(-100, -40, -100, -110 + 10 * math.sin(t * 6), -74, -116)
    cv.stroke("#F2A65A", 18)
    cv.ellipse(-10, -42, 56, 42)
    cv.fill("#F2A65A")
    for q in range(3):
        cv.rrect(-44 + q * 24, -82, 10, 26, 5)
        cv.fill("#D9843A")
    for sd in (-1, 1):
        c.move_to(40 + sd * 50, -96)
        c.line_to(40 + sd * 46, -166)
        c.line_to(40 + sd * 8, -130)
        c.close_path()
        cv.fill("#F2A65A")
        cv.ellipse(-10 + sd * 30, -6, 16, 11)
        cv.fill("#FFE1BE")
    cv.ellipse(40, -92, 60, 50)
    cv.fill("#F2A65A")
    c.translate(40, -96)
    draw_face(cv, 70, t, mouth="grin" if happy else "smile", look=(0.7, 0.1), wide=0.6, squint=1.0 if happy else 0.0)
    c.restore()
    if carry:
        scarf(cv, x + 46 * s, y - 42 * s, 1, t)


def scene(t):
    cv = Canvas()
    c = cv.c
    x = pos(t)
    cam = key(t, [(0, (x + 60, GY - 300, 1.12)), (STOP1, (x - 60, GY - 320, 1.08)), (RUN, (x - 80, GY - 330, 1.08)), (WALL - 0.1, (x - 80, GY - 380, 0.98)),
                  (WALL + 0.3, (2760, GY - 400, 0.95)), (REVEAL - 0.1, (2760, GY - 400, 1.0)), (REVEAL + 0.35, (2660, GY - 200, 1.5)),
                  (GIVE, (2790, GY - 200, 1.5)), (END, (2850, GY - 210, 1.6))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [WALL], 18) + (5 if RUN < t < WALL else 0), t)
    warm = ease(span(t, REVEAL, REVEAL + 0.5))
    cv.vgrad(mix("#101433", "#2A2450", warm), mix("#2C2F5E", "#5A4070", warm))
    c.save()
    cm.apply(c, 0.15)
    cv.ellipse(760, 480, 90, 90)
    cv.fill("#FFF3C9")
    for q in range(30):
        cv.ellipse((q * 173) % 1400 - 100, 250 + (q * 91) % 500, 4, 4)
        cv.fill("#FFFFFF", 0.4 + 0.5 * abs(math.sin(t * 2 + q)))
    c.restore()
    c.save()
    cm.apply(c)
    # a long brick wall with lamps
    c.rectangle(-1500, GY - 900, 5600, 900)
    cv.fill(mix("#4A4674", "#7A5E7E", warm))
    for j in range(11):
        for i in range(int((cam[0] - 1100) // 170), int((cam[0] + 1100) // 170) + 1):
            cv.rrect(i * 170 + (85 if j % 2 else 0), GY - 892 + j * 82, 160, 72, 8)
            cv.fill(mix(["#565285", "#514D7E", "#5C588C"][(i * 7 + j) % 3], "#96708A", warm * 0.8))
    c.rectangle(-1500, GY - 930, 5600, 44)
    cv.fill("#35325C")
    for wx in (160, 860, 1560, 2260):                      # dark windows
        cv.rrect(wx, GY - 760, 170, 210, 16)
        cv.fill("#2A2850")
        cv.stroke("#35325C", 12)
    c.rectangle(-1500, GY, 5600, 1400)
    cv.fill(mix("#33335A", "#4A3A5E", warm))
    c.rectangle(-1500, GY, 5600, 26)
    cv.fill("#6A689A")
    # the end of the street: a tall fence
    c.rectangle(3180, GY - 1300, 900, 1300)
    cv.fill("#2E2344")
    for q in range(8):
        c.rectangle(3190 + q * 110, GY - 1290, 98, 1290)
        cv.fill("#4A3558")
    # the shadow on the wall
    s = key(t, [(0.6, 0.55), (STOP1, 0.85), (RUN, 1.15), (WALL, 1.9), (REVEAL - 0.5, 2.5), (REVEAL, 2.5), (REVEAL + 0.5, 0.9), (GIVE, 0.75)])
    sx = key(t, [(0.6, -180), (STOP1, 560), (STOP1 + 0.7, 590), (RUN, 920), (WALL, 2350), (REVEAL - 0.5, 2640), (REVEAL, 2640), (REVEAL + 0.5, 2440), (GIVE, 2500)], lambda u: u)
    bob = 0 if STOP1 < t < STOP1 + 0.7 or t > REVEAL else abs(math.sin(t * (6 if t < RUN else 12))) * 26
    a = 0.72 * ease(span(t, 0.5, 1.0)) * (1 - 0.5 * warm)
    c.save()
    c.rectangle(-1500, GY - 1300, 4680, 1300)
    c.clip()
    c.translate(sx, GY - bob)
    for g_, al in ((1.06, 0.25), (1.03, 0.35), (1.0, 1.0)):
        cat_shadow(c, s * g_)
        cv.fill("#0A0820", a * al)
    if t < REVEAL:                                         # two gaps of light where eyes would be
        for sd in (-1, 1):
            cv.ellipse(s * (40 + sd * 44), -s * 290, s * 15, s * (18 if (t * 1.3) % 1 > 0.1 else 3))
            cv.fill("#FFE27A", a * 0.95)
    c.restore()
    # the lamp on the ground the kitten walks in front of: seen at the reveal
    if t > REVEAL - 0.4:
        lx = 2230
        c.set_source(cv.rgrad(lx, GY - 60, 900, "#FFD98A", "#FFD98A", 0.6 * warm, 0))
        c.arc(lx, GY - 60, 900, 0, TAU)
        c.fill()
        cv.rrect(lx - 50, GY - 110, 100, 110, 20)
        cv.fill("#FFF0BE")
        cv.stroke("#3A3050", 12)
        c.move_to(lx - 34, GY - 116)
        c.curve_to(lx - 30, GY - 170, lx + 30, GY - 170, lx + 34, GY - 116)
        cv.stroke("#3A3050", 10)
    # the scarf on the ground, dropped in the first second
    if 0.45 <= t < 2.0:
        u = span(t, 0.45, 0.8)
        scarf(cv, 420, lerp(GY - 60, GY + 20, u), 1, t)
    if t >= REVEAL:
        kx = key(t, [(REVEAL, 2380), (GIVE, 2790), (END, 2790)], lambda u: u)
        hop = 22 * abs(math.sin(t * 11)) if t < GIVE else (30 * abs(math.sin(t * 7)) if t > GIVE + 0.5 else 0)
        cv.shadow(kx, GY + 32, 80, 14, 0.35)
        kitten(cv, kx, GY + 30 - hop, 0.85, t, happy=t > GIVE + 0.3, carry=t < GIVE)
    # Mint
    hop, sq, rot, r = 30 * abs(math.sin(t * 7)), 1.0, 0.0, 115
    f = dict(mouth="smile", look=(1, 0))
    if STOP1 - 0.3 <= t < STOP1 + 0.7:
        hop, f = 0, dict(mouth="o", wide=0.7, open_=0.1, look=(-1, -0.3), brows=-0.4)
    if STOP1 + 0.7 <= t < RUN:
        hop, f = 24 * abs(math.sin(t * 11)), dict(mouth="flat", wide=0.5, look=(-0.9, 0), brows=-0.6, sweat=0.8)
    if RUN <= t < WALL:
        hop, rot = 60 * abs(math.sin(t * 15)), 0.18
        f = dict(mouth="o", wide=1.0, open_=1.0, look=(1 if t % 0.8 < 0.5 else -1, 0), brows=-0.9, sweat=1.0)
    if WALL <= t < REVEAL:
        hop = 0
        sq = lerp(0.7, 1.0, span(t, WALL, WALL + 0.25)) - 0.14 * span(t, WALL + 0.4, REVEAL)
        f = dict(mouth="sad", wide=1.0, look=(-1, -0.6), brows=-1.0, sweat=1.0) if t < REVEAL - 0.7 else dict(mouth="sad", squint=1.0, brows=-1.0)
    if t >= REVEAL:
        hop, f = 0, dict(mouth="sad", squint=1.0) if t < REVEAL + 0.5 else dict(mouth="o", wide=0.9, open_=0.3, look=(-1, 0.3))
    if t >= GIVE:
        f = dict(mouth="grin", squint=1.0)
        hop = 40 * abs(math.sin((t - GIVE) * 7))
    xx = x + (6 * math.sin(t * 50) if WALL + 0.3 < t < REVEAL + 0.3 else 0)
    jelly2(cv, xx, GY + 30 - hop, r, GREEN, t, squash=sq, rot=rot, wob=0.3, face=f, ground=GY + 30)
    if t < 0.45 or t >= GIVE:                              # the scarf round his neck
        ny = GY - 8 - hop
        c.move_to(xx - 104, ny)
        c.curve_to(xx - 50, ny + 30, xx + 50, ny + 30, xx + 104, ny)
        cv.stroke("#FF4F5E", 30)
        c.move_to(xx - 76, ny + 14)
        c.line_to(xx - 96, ny + 56 if t > 1 else ny + 40)
        cv.stroke("#FF4F5E", 26)
        for q in (-50, 0, 50):
            c.move_to(xx + q, ny + 6)
            c.line_to(xx + q + 2, ny + 34)
            cv.stroke("#FFFFFF", 8)
    if t >= GIVE:
        hearts(cv, 2890, GY - 200, GIVE + 0.2, t, 6)
    c.restore()
    vignette(cv, lerp(0.6, 0.3, warm))
    headline(cv, t, [(0, "WALKING HOME", "#FFFFFF"), (1.1, "SOMETHING FOLLOWS", "#9FD0FF"), (STOP1, "...HELLO?", "#FFFFFF"), (RUN, "RUN!!", "#FF8A95"),
                     (WALL, "DEAD END", "#FF8A95"), (REVEAL, "...OH.", "#FFD98A"), (GIVE, "YOU DROPPED THIS", "#FFD23F")])
    return cv


def sound(path):
    b = new_buf(END)
    for q in range(int(STOP1 / 0.45)):
        place(b, tone(210, 0.1, "sine", 0.18, 150), q * 0.45)
        place(b, tone(75, 0.14, "sine", 0.3, 55), 0.7 + q * 0.45)
    place(b, noise(int(0.3 * SR), 30, 2) * np.hanning(int(0.3 * SR)) * 0.25, 0.45)         # the scarf slips off
    bed(b, 0, STOP1, [57, None, 60, None, 56, None, 59, None], 0.24, "bell", 0.06)
    place(b, tone(note(45), 1.0, "bell", 0.14), STOP1)
    place(b, tone(note(46), 1.0, "bell", 0.1), STOP1 + 0.02)
    bed(b, STOP1 + 0.7, RUN, [45, 46], 0.2, "bass", 0.26)
    bed(b, RUN, WALL, [45, 57, 46, 58, 47, 59, 48, 60], 0.095, "pluck", 0.15, [33])
    place(b, bonk(0.8), WALL)
    for q in range(5):
        place(b, tone(62, 0.16, "sine", 0.5, 44), WALL + 0.35 + q * 0.27)
    nn = int((REVEAL - WALL) * SR)
    place(b, np.sin(2 * np.pi * np.cumsum(np.linspace(140, 330, nn)) / SR) * np.linspace(0, 0.1, nn), WALL)
    for q, f0 in enumerate((820, 940)):
        place(b, tone(f0, 0.28, "sine", 0.24, f0 * 1.35), REVEAL + 0.15 + q * 0.5)          # mew
    bed(b, REVEAL + 0.3, GIVE, [76, None, 79, None, 84, None, 79, None], 0.16, "bell", 0.08)
    place(b, chord([note(72), note(76), note(79), note(84)], 1.8, "bell", 0.11), GIVE)
    bed(b, GIVE + 0.15, END, [72, 76, 79, 84, 81, 79, 76, 74], 0.17, "mallet", 0.1, [48, 53])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
