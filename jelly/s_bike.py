"""RIDING LESSON: big Blue holds the seat of little Mint's first bike. "Don't let go!" They roll, wobble, roll. Mint
looks back: Blue is far behind, waving. He let go long ago. Mint is riding alone. Then the last shot: Blue is on the
tiny bike, terrified, and Mint holds the seat. Shape: heart, a distance counter, roles swapped (runs into the start)."""
from kit3 import *

END = 10.7
GY = 1400
LET, LOOK, SWAP = 3.4, 5.9, 8.6
META = dict(
    title="He promised not to let go 🚲 (look back)",
    description="Mint's first bike ride. Blue promised to hold on. Then Mint looks back.",
    tags=["jelly", "first bike", "learning to ride", "friendship", "wholesome", "heartwarming", "cute", "animation", "shorts"])


def wheel(cv, x, y, r, a):
    c = cv.c
    cv.ellipse(x, y, r, r)
    cv.stroke("#2A2D3E", 16)
    for k in range(6):
        b = a + k * TAU / 6
        c.move_to(x, y)
        c.line_to(x + math.cos(b) * r, y + math.sin(b) * r)
        cv.stroke("#C9CED8", 4)
    cv.ellipse(x, y, 10, 10)
    cv.fill("#FF5F6D")


def bike(cv, x, roll, tilt):
    """Bike with its contact point at x. Seat is about 190 up."""
    c = cv.c
    c.save()
    c.translate(x, GY)
    c.rotate(tilt)
    wheel(cv, -120, -70, 70, roll / 70)
    wheel(cv, 130, -70, 70, roll / 70)
    c.move_to(-120, -70)
    c.line_to(-60, -170)
    c.line_to(90, -170)
    c.line_to(0, -70)
    c.line_to(-60, -170)
    c.move_to(0, -70)
    c.line_to(-120, -70)
    c.move_to(130, -70)
    c.line_to(85, -240)
    c.line_to(130, -265)
    cv.stroke("#FF5F6D", 15)
    cv.rrect(-110, -200, 100, 26, 13)
    cv.fill("#2A2D3E")
    c.restore()


def dist(t):
    return key(t, [(0, 0), (1.0, 120), (LET, 1500), (LOOK, 3600), (SWAP, 5600)], lambda u: clamp(u))


def scene(t):
    cv = Canvas()
    c = cv.c
    swap = t >= SWAP
    d = dist(t) if not swap else 5600 + (t - SWAP) * 330
    wob = 0.10 * math.sin(t * 7) * (1 if t < LOOK else 0.25)
    if swap:
        wob = 0.16 * math.sin(t * 13)
    bx = d
    blue = key(t, [(0, -285), (LET, -285), (LET + 0.5, -420), (LOOK, -1020), (LOOK + 1.5, -1130), (SWAP, -2500)], lambda u: clamp(u))
    cam = (bx - 90, GY - 250, 1.2)
    if t >= LET - 0.4:
        cam = key(t, [(LET - 0.4, (bx - 90, GY - 250, 1.2)), (LET + 0.3, (bx + 60, GY - 260, 1.55)),
                      (LOOK - 0.1, (bx + 60, GY - 260, 1.55)), (LOOK + 0.5, (bx - 560, GY - 420, 0.66)),
                      (LOOK + 1.4, (bx - 560, GY - 420, 0.66)), (LOOK + 1.9, (bx + 40, GY - 270, 1.35))])
    if swap:
        cam = key(t, [(SWAP, (bx - 60, GY - 280, 1.15)), (END, (bx - 60, GY - 290, 1.3))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [SWAP], 12), t)
    cv.vgrad("#8AD0F7", "#FFF0CF")
    sunbeams(cv, 900, -100, a=0.2, t=t)
    for par, col, r, sp in ((0.25, "#B7E3A8", 330, 420), (0.5, "#8CCF7E", 240, 380)):
        c.save()
        cm.apply(c, par)
        for k in range(-5, 22):
            cv.ellipse(k * sp, GY - 40, r, r * (1.0 + 0.25 * (k % 3)))
            cv.fill(col)
        c.restore()
    c.save()
    cm.apply(c)
    cv.rrect(-3000, GY - 60, 14000, 2000, 0)
    cv.fill("#6CC06A")
    cv.rrect(-3000, GY - 14, 14000, 150, 0)
    cv.fill("#EBD3A4")
    for k in range(-8, 34):                                  # flowers, fence posts: speed
        fx = k * 260
        cv.rrect(fx, GY - 190, 26, 150, 8)
        cv.fill("#FFFFFF")
        cv.rrect(fx - 130, GY - 160, 262, 18, 6)
        cv.fill("#FFFFFF")
        cv.ellipse(fx + 90, GY + 210 + 50 * (k % 3), 20, 20)
        cv.fill([PINK, YELLOW, "#FFFFFF"][k % 3])
    # who rides, who holds
    if not swap:
        if t < LET:
            bf = dict(mouth="grin", look=(1, -0.2))
        else:
            bf = dict(mouth="grin", squint=1.0) if t >= LOOK else dict(mouth="smile", look=(1, 0), tear=0.5)
        bhop = abs(math.sin(t * 8)) * 36 if t < LET + 0.3 else (abs(math.sin(t * 7)) * 90 if t > LOOK else 0)
        jelly2(cv, bx + blue, GY + 20 - bhop, 165, BLUE, t, wob=0.3, face=bf, ground=GY + 20)
        if t < LET:                                          # his hand on the seat
            c.move_to(bx - 200, GY - 100 - bhop)
            c.line_to(bx - 70, GY - 185)
            cv.stroke("#3A7FD0", 34)
        bike(cv, bx, d, wob)
        mf = dict(mouth="o", wide=0.9, open_=0.5, look=(1, 0), brows=-0.7, sweat=1.0)
        if 1.7 < t < LET:
            mf = dict(mouth="sad", wide=0.6, look=(-0.6, 0), brows=-0.7, sweat=0.6)
        if LET <= t < LOOK:
            mf = dict(mouth="grin", look=(1, 0), wide=0.3)
        if LOOK - 0.3 <= t < LOOK + 1.3:
            mf = dict(mouth="o", wide=1.0, open_=0.8, look=(-1, 0))
        if t >= LOOK + 1.3:
            mf = dict(mouth="grin", squint=1.0)
        lift = abs(math.sin(t * 9)) * (26 if t > LOOK + 1.3 else 8)
        jelly2(cv, bx - 60 - 190 * wob * -1, GY - 190 - lift, 100, GREEN, t, rot=wob, wob=0.25, face=mf)
        if t > LOOK + 1.5:
            confetti(cv, LOOK + 1.5, t, 50, bx - 700, bx + 700, GY - 1300)
    else:
        bike(cv, bx, d, wob)
        jelly2(cv, bx - 60 + 190 * wob, GY - 190, 165, BLUE, t, squash=0.94 + 0.06 * math.sin(t * 20), rot=wob, wob=0.5,
               face=dict(mouth="o", wide=1.0, open_=1.0, look=(0.6, 0.4), brows=-0.9, sweat=1.0))
        hh = abs(math.sin(t * 9)) * 40
        jelly2(cv, bx - 290, GY + 20 - hh, 100, GREEN, t, wob=0.3, face=dict(mouth="grin", look=(1, -0.5)), ground=GY + 20)
        c.move_to(bx - 215, GY - 70 - hh)
        c.line_to(bx - 110, GY - 180)
        cv.stroke("#45C352", 26)
        hearts(cv, bx - 290, GY - 260, SWAP + 0.9, t, 5)
    c.restore()
    vignette(cv, 0.22)
    headline(cv, t, [(0, "DON'T LET GO!", "#FFFFFF"), (LOOK, "...HE LET GO?!", "#FFD23F"),
                     (LOOK + 1.5, "I'M RIDING!", "#7BE08F"), (SWAP, "HIS TURN", "#9FD0FF")])
    if LET - 0.1 <= t < LOOK:
        cv.text("HOLDING ON?", W / 2, 285, 56, fill="#FFD23F")
    if t < LOOK + 1.5:
        cv.text(f"{int(d / 100)} m", W / 2, 1720, 90)
    return cv


def sound(path):
    b = new_buf(END)
    bed(b, 0, LET, [60, None, 64, None, 62, None, 65, None], 0.2, bass=[36, 41])
    bed(b, LET, LOOK, [64, 67, 72, 67, 65, 69, 72, 69], 0.2, bass=[36, 41])
    for q in range(int(LOOK / 0.16)):
        place(b, tick(0.07), q * 0.16)                       # the wheel clicks
    place(b, tone(520, 0.3, "sine", 0.14, 330), LET)
    place(b, tone(300, 0.5, "sine", 0.2, 900), LOOK - 0.1)
    place(b, chord([note(67), note(71), note(74)], 1.2, "bell", 0.09), LOOK + 0.5)
    bed(b, LOOK + 1.4, SWAP, [72, 76, 79, 84, 81, 79, 76, 79], 0.15, "mallet", 0.11, [48, 53])
    place(b, chord([note(72), note(76), note(79), note(84)], 1.5, "bell", 0.1), LOOK + 1.4)
    place(b, bonk(0.4), SWAP)
    for q in range(5):
        place(b, tone(420 + 60 * (q % 2), 0.16, "sine", 0.1, 560), SWAP + 0.2 + q * 0.5)
    bed(b, SWAP + 0.1, END, [60, None, 64, None, 62, None, 65, None], 0.2, bass=[36, 41])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
