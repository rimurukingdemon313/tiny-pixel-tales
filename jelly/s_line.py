"""THE LINE: Mint joins a long line. What is it for? He asks the one in front: shrug. He asks the next: shrug. It moves a
step. More join behind him. He gets angry, walks to the front to see... and the camera pulls up: the line is a circle round
a fountain. There is no front. Somebody new comes and asks Mint. He shrugs. Shape: a mystery loop, ends where it began."""
from kit3 import *

END = 10.9
GY = 1430
ASK1, ASK2, STEP, FED, UP, NEW = 1.1, 2.5, 3.7, 4.6, 6.0, 8.5
COLS = [PINK, BLUE, ORANGE, PURPLE, YELLOW, "#5FD3E8", "#FF6F6F", "#D9A878"]
META = dict(
    title="Nobody knows what this line is for 🤔",
    description="Mint joins a very long line. Everyone is waiting. Nobody can say for what. So he goes to look at the front.",
    tags=["jelly", "waiting in line", "mystery", "plot twist", "relatable", "funny animation", "loop", "comedy", "shorts"])


def hatted(cv, x, y, r, k, t, face, sq=1.0, flip=1):
    """A jelly with its own small thing on top, so the crowd reads as different people."""
    c = cv.c
    jelly2(cv, x, y, r, COLS[k % 8], t + k * 1.7, squash=sq, wob=0.25, face=face, ground=GY + 20)
    ty = y - r * 1.95 * sq
    m = k % 5
    if m == 0:
        cv.rrect(x - r * 0.38, ty - r * 0.42, r * 0.76, r * 0.55, 8)
        cv.fill("#2A2D3E")
        cv.rrect(x - r * 0.62, ty + r * 0.06, r * 1.24, r * 0.13, 6)
        cv.fill("#2A2D3E")
    elif m == 1:
        for sd in (-1, 1):
            c.move_to(x, ty + r * 0.1)
            c.line_to(x + sd * r * 0.42, ty - r * 0.16)
            c.line_to(x + sd * r * 0.42, ty + r * 0.34)
            c.close_path()
            cv.fill("#FFFFFF")
        cv.ellipse(x, ty + r * 0.1, r * 0.1, r * 0.1)
        cv.fill("#FF5F6D")
    elif m == 2:
        cv.ellipse(x, ty + r * 0.14, r * 0.5, r * 0.26)
        cv.fill("#E2574C")
        cv.ellipse(x, ty - r * 0.12, r * 0.13, r * 0.13)
        cv.fill("#FFFFFF")
    elif m == 3:
        c.move_to(x, ty + r * 0.2)
        c.line_to(x, ty - r * 0.2)
        cv.stroke("#3F9A4E", 8)
        for q in range(5):
            b = q * TAU / 5 + t
            cv.ellipse(x + math.cos(b) * r * 0.17, ty - r * 0.25 + math.sin(b) * r * 0.17, r * 0.12, r * 0.12)
            cv.fill("#FFFFFF")
        cv.ellipse(x, ty - r * 0.25, r * 0.1, r * 0.1)
        cv.fill("#FFD23F")


def bubble(cv, x, y, s, txt, col="#1C1326"):
    if s < 0.05:
        return
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(-20, 60)
    c.line_to(-36, 112)
    c.line_to(30, 64)
    c.close_path()
    cv.fill("#FFFFFF")
    w = max(150, 46 * len(txt) + 60)
    cv.rrect(-w / 2, -66, w, 134, 60)
    cv.fill("#FFFFFF")
    words(cv, txt, 0, 2, 72, col)
    c.restore()


def side(cv, t):
    c = cv.c
    mx = key(t, [(0, 380), (STEP, 380), (STEP + 0.3, 460), (FED + 0.5, 460), (UP, 2400)], lambda u: u * u if t > FED else ease(u))
    if t < 0.6:
        mx = lerp(40, 380, ease(t / 0.6))
    shift = 80 * ease(span(t, STEP, STEP + 0.3))
    cam = key(t, [(0, (560, GY - 260, 1.1)), (ASK1, (540, GY - 250, 1.18)), (ASK2, (640, GY - 250, 1.12)), (FED, (540, GY - 250, 1.15)), (FED + 0.45, (560, GY - 240, 1.3)),
                  (UP, (mx - 60, GY - 300, 1.05))])
    cm = Cam(cam[0], cam[1], cam[2], 0, 4 if t > FED + 0.5 else 0, t)
    cv.vgrad("#A8E2F7", "#FFF2DC")
    c.save()
    cm.apply(c, 0.5)
    for k in range(-3, 14):                                  # the square: old houses
        hh = 620 + (k * 97) % 260
        x = k * 250
        c.rectangle(x, GY - hh, 240, hh)
        cv.fill(["#F6B8A0", "#F9DE9F", "#B8D8E8", "#D9C3EC", "#BFE3B4"][k % 5])
        c.move_to(x - 14, GY - hh)
        c.line_to(x + 120, GY - hh - 130)
        c.line_to(x + 254, GY - hh)
        c.close_path()
        cv.fill("#C8654F")
        for i in range(2):
            for j in range(3):
                cv.rrect(x + 36 + i * 100, GY - hh + 60 + j * 170, 66, 96, 10)
                cv.fill("#FFFFFF", 0.75)
    c.restore()
    c.save()
    cm.apply(c)
    c.rectangle(-1500, GY, 6000, 1400)
    cv.fill("#D9CDBE")
    for j in range(7):
        for i in range(-10, 36):
            cv.rrect(i * 150 + (75 if j % 2 else 0), GY + 8 + j * 92, 142, 84, 14)
            cv.fill(["#E6DCCF", "#DED2C2", "#EAE2D6"][(i + j * 2) % 3])
    for k in range(9):                                       # those in front
        x = 660 + k * 240 + shift
        f = dict(mouth="flat", look=(1, 0), blink=((t + k * 0.7) % 2.3) < 0.12)
        sq = 1.0
        for q, who in ((ASK1, 0), (ASK2, 1)):
            if who == k and q + 0.35 <= t < q + 1.2:         # turns round and shrugs
                u = t - q - 0.35
                f = dict(mouth="flat", look=(-1, 0), brows=-0.5)
                sq = 1 + 0.16 * math.sin(clamp(u / 0.35) * math.pi)
        hop = 30 * math.sin(span(t, STEP + k * 0.02, STEP + 0.3 + k * 0.02) * math.pi)
        hatted(cv, x, GY + 20 - hop, 100, k, t, f, sq)
    for k in range(3):                                       # those who join behind
        q = 2.0 + k * 0.7
        if t >= q:
            x = lerp(-700, 130 - k * 230, ease(span(t, q, q + 0.5))) + shift
            hatted(cv, x, GY + 20 - 30 * abs(math.sin(t * 12)) * (t < q + 0.5), 100, 4 + k, t, dict(mouth="smile", look=(1, 0)))
    f = dict(mouth="smile", look=(1, 0))
    if ASK1 <= t < ASK2 - 0.3 or ASK2 <= t < STEP:
        f = dict(mouth="o", open_=0.2 if int(t * 7) % 2 else 0.6, look=(1, -0.2))
    if STEP - 0.4 <= t < STEP + 0.4:
        f = dict(mouth="grin", look=(1, 0))
    if t >= STEP + 0.5:
        f = dict(mouth="flat", look=(0, 0), brows=0.5, squint=0.3)
    if t >= FED:
        f = dict(mouth="sour", brows=1.0, look=(1, 0))
    hop = 40 * abs(math.sin(t * 13)) if t < 0.6 or t > FED + 0.5 else 30 * math.sin(span(t, STEP + 0.1, STEP + 0.4) * math.pi)
    jelly2(cv, mx, GY + 60 - hop, 108, GREEN, t, wob=0.3, face=f, ground=GY + 60, rot=0.15 if t > FED + 0.5 else 0)
    bubble(cv, mx - 20, GY - 320, back(span(t, ASK1, ASK1 + 0.15)) * (1 - span(t, ASK1 + 0.85, ASK1 + 0.95)), "WHAT FOR?")
    bubble(cv, mx + 60, GY - 320, back(span(t, ASK2, ASK2 + 0.15)) * (1 - span(t, ASK2 + 0.75, ASK2 + 0.85)), "AND YOU?")
    bubble(cv, 722, GY - 330, back(span(t, ASK1 + 0.5, ASK1 + 0.65)) * (1 - span(t, ASK2 - 0.15, ASK2)), "?", "#FF5F6D")
    bubble(cv, 930, GY - 330, back(span(t, ASK2 + 0.5, ASK2 + 0.65)) * (1 - span(t, STEP - 0.1, STEP)), "??", "#FF5F6D")
    c.restore()


def top(cv, t):
    """From above: a ring of jellies round a fountain, all looking at the next one's back."""
    c = cv.c
    u = ease(span(t, UP, UP + 1.3))
    z = lerp(2.5, 0.96, u)
    N = 18
    spin = (t - UP) * 0.10
    R = 410
    a0 = math.pi / 2
    focus = (540 + R * math.cos(a0), 1060 + R * math.sin(a0))
    cx, cy = lerp(focus[0], 540, u), lerp(focus[1], 1060, u)
    if t > NEW:
        w = ease(span(t, NEW, NEW + 0.5))
        z, cx, cy = lerp(z, 1.7, w), lerp(cx, 500, w), lerp(cy, 1540, w)
    c.save()
    c.translate(W / 2, 1060)
    c.scale(z, z)
    c.translate(-cx, -cy)
    c.rectangle(-1500, -1500, 4500, 5000)
    cv.fill("#E2D7C8")
    for r in range(18, 0, -1):
        cv.ellipse(540, 1060, r * 84, r * 84)
        cv.fill(["#E9DFD2", "#DCCFBD"][r % 2])
    for k in range(6):
        b = k * TAU / 6 + TAU / 12 + math.pi / 2
        cv.ellipse(540 + math.cos(b) * 800, 1060 + math.sin(b) * 800, 130, 130)
        cv.fill("#7CC06E")
        cv.ellipse(540 + math.cos(b) * 800 - 20, 1060 + math.sin(b) * 800 - 24, 90, 90)
        cv.fill("#94D385")
    cv.ellipse(540, 1060, 220, 220)
    cv.fill("#B9AFA2")
    cv.ellipse(540, 1060, 190, 190)
    cv.fill("#5FC4EE")
    for k in range(3):
        q = (t * 0.8 + k / 3) % 1
        cv.ellipse(540, 1060, 40 + 140 * q, 40 + 140 * q)
        cv.stroke("#FFFFFF", 8, 1 - q)
    cv.ellipse(540, 1060, 42, 42)
    cv.fill("#FFFFFF")
    order = []
    for k in range(N):
        b = a0 - k * TAU / N - spin * (t < NEW) - (NEW - UP) * 0.10 * (t >= NEW)
        order.append((1060 + R * math.sin(b), 540 + R * math.cos(b), k, b))
    for y, x, k, b in sorted(order):
        lk = (clamp(math.sin(b) * 1.0, -1, 1), clamp(-math.cos(b) * 1.0, -1, 1))
        hop = 12 * abs(math.sin(t * 6 + k))
        f = dict(mouth="flat", look=lk)
        if k == 0:
            f = dict(mouth="o", wide=1.0, open_=0.6, look=lk, brows=-0.5) if t < NEW else dict(mouth="flat", look=(-0.9, 0.5), brows=-0.5, squint=0.2)
            sq = 1 + (0.18 * math.sin(span(t, NEW + 1.15, NEW + 1.55) * math.pi) if t > NEW else 0)
            jelly2(cv, x, y + 50 - hop, 66, GREEN, t, wob=0.3, face=f, squash=sq, ground=y + 52)
            gx, gy = x, y
        else:
            jelly2(cv, x, y + 50 - hop, 58, COLS[k % 8], t + k, wob=0.25, face=f, ground=y + 52)
    if t > NEW:
        u2 = ease(span(t, NEW, NEW + 0.45))
        nx, ny = lerp(-200, gx - 215, u2), gy + 340
        jelly2(cv, nx, ny - 20 * abs(math.sin(t * 12)) * (u2 < 1), 64, "#FFFFFF", t, wob=0.3, face=dict(mouth="o", open_=0.5 if int(t * 7) % 2 else 0.1, look=(1, -0.4)), ground=ny)
        bubble(cv, nx + 20, ny - 190, 0.62 * back(span(t, NEW + 0.5, NEW + 0.65)), "WHAT FOR?")
        bubble(cv, gx + 80, gy - 150, 0.7 * back(span(t, NEW + 1.2, NEW + 1.35)), "?", "#FF5F6D")
    c.restore()


def scene(t):
    cv = Canvas()
    (side if t < UP else top)(cv, t)
    vignette(cv, 0.22)
    headline(cv, t, [(0, "WHAT'S THIS LINE FOR?", "#FFFFFF"), (FED, "I'M GOING TO LOOK", "#FF8A95"), (UP, "...WAIT.", "#FFFFFF"), (UP + 1.1, "THERE'S NO FRONT", "#FFD23F"),
                     (NEW + 0.5, "HERE WE GO AGAIN", "#9FD0FF")], 80)
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, FED, [60, None, 64, 67, None, 64, 65, None, 62, 59, None, 62], 0.17, "pluck", 0.1, [36, 43, 41])
    for q, f0 in ((ASK1, 420), (ASK2, 450)):
        for k in range(3):
            place(b, tone(f0 + k * 50, 0.12, "sine", 0.17, f0 + 80 + k * 70), q + k * 0.13)
        place(b, tone(300, 0.14, "sine", 0.17, 380), q + 0.55)
        place(b, tone(380, 0.2, "sine", 0.17, 270), q + 0.72)
    for k in range(6):
        place(b, tone(240 + k * 20, 0.08, "sine", 0.12, 300), STEP + k * 0.03)
    for k in range(3):
        place(b, boing(0.12), 2.0 + k * 0.7)
    place(b, tone(150, 0.35, "square", 0.08, 120), FED)
    bed(b, FED + 0.45, UP, [48, 55, 60, 55], 0.08, "pluck", 0.16, [36])
    place(b, whoosh(1.2, 0.5), UP)
    place(b, tone(200, 1.2, "sine", 0.16, 900), UP)
    place(b, chord([note(60), note(66), note(69), note(75)], 1.5, "bell", 0.1), UP + 1.15)
    bed(b, UP + 1.3, NEW, [72, 74, 76, 77, 76, 74], 0.18, "bell", 0.07, [36, 37])
    place(b, boing(0.2), NEW + 0.05)
    for k in range(3):
        place(b, tone(520 + k * 50, 0.12, "sine", 0.17, 600 + k * 70), NEW + 0.5 + k * 0.13)
    place(b, tone(300, 0.14, "sine", 0.18, 380), NEW + 1.2)
    place(b, tone(380, 0.22, "sine", 0.18, 260), NEW + 1.37)
    bed(b, NEW + 0.3, END, [60, None, 64, 67, None, 64], 0.17, "pluck", 0.1, [36])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
