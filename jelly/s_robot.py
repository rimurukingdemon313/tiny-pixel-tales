"""TEN SECONDS: in the scrapyard Mint finds a small tin robot with a key in its back. Winds it: it lives, dances, stops. Again. Again.
He winds all day until he falls down himself. The robot's last turn of the key: it does not dance. It picks the key out of its back,
puts it to Mint's back and turns. Shape: care that runs out, and comes back."""
from kit3 import *

END = 11.9
GY = 1460
W1, S1, W2, S2, W3, S3, TIRED, LAST, GIVE, UPP = 1.0, 2.7, 3.2, 4.5, 4.9, 5.9, 6.3, 7.5, 8.8, 9.9
META = dict(
    title="His best friend only works for 10 seconds 🤖 (so he...)",
    description="He found a little robot that stops every ten seconds. So he winds it up again. And again. Until he can't.",
    tags=["jelly", "robot", "friendship", "wind up toy", "heartwarming", "wholesome", "emotional", "best friend", "animation", "shorts"])


def robot(cv, x, y, s, t, on, keyrot, face, arm=0.0, tilt=0.0, haskey=True):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    if haskey:                                               # the key, behind on the left
        c.save()
        c.translate(-88, -130)
        k = math.cos(keyrot)
        c.rectangle(-34, -6, 40, 12)
        cv.fill("#E8B23F")
        for q in (-1, 1):
            cv.ellipse(-44, q * 24 * k, 17, 5 + 20 * abs(k))
            cv.fill("#FFD23F", keep=True)
            cv.stroke("#C98A1E", 5)
        c.restore()
    for q in (-1, 1):
        st = 12 * math.sin(t * 12 + (0 if q > 0 else math.pi)) * on
        cv.rrect(q * 40 - 24, -34 - max(0, st), 48, 34, 12)
        cv.fill("#5B6F9E")
    cv.rrect(-82, -190, 164, 165, 30)
    c.set_source(cv.rgrad(-30, -160, 220, "#D9E6F7", "#9DB4D8", 1, 1))
    c.fill()
    cv.ellipse(0, -100, 30, 30)
    cv.fill("#FF6F7D" if on > 0.1 else "#6B7690")
    heart(cv, 0, -98, 0.42 + 0.08 * math.sin(t * 9) * on, 1, "#FFFFFF")
    for q in (-1, 1):
        c.save()
        c.translate(q * 84, -160)
        c.rotate(q * (-0.25 - arm * (1.9 + 0.35 * math.sin(t * 12))) * 1.0)
        cv.rrect(-15, 0, 30, 92, 14)
        cv.fill("#8AA2CB")
        cv.ellipse(0, 98, 21, 21)
        cv.fill("#FFD23F")
        c.restore()
    c.move_to(0, -330)
    c.line_to(0, -372)
    cv.stroke("#5B6F9E", 9)
    cv.ellipse(0, -384, 16, 16)
    cv.fill("#7BE08F" if on > 0.1 else "#6B7690")
    cv.rrect(-102, -336, 204, 140, 42)
    c.set_source(cv.rgrad(-40, -310, 240, "#E9F2FF", "#A9BFE0", 1, 1))
    c.fill()
    cv.rrect(-80, -314, 160, 96, 30)
    cv.fill("#1B2444")
    for q in (-1, 1):
        ex = q * 36 + face.get("lx", 0) * 10
        if on < 0.1:
            c.rectangle(ex - 17, -272, 34, 7)
            cv.fill("#4A5A86")
        elif face.get("happy"):
            c.move_to(ex - 17, -258)
            c.curve_to(ex - 8, -286, ex + 8, -286, ex + 17, -258)
            cv.stroke("#7CF5E6", 9)
        else:
            cv.ellipse(ex, -270 + face.get("ly", 0) * 8, 15, 19 * (0.4 + 0.6 * on))
            cv.fill("#7CF5E6")
    if on > 0.1:
        c.move_to(-16, -238)
        c.curve_to(-7, -228 if not face.get("sad") else -246, 7, -228 if not face.get("sad") else -246, 16, -238)
        cv.stroke("#7CF5E6", 7)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    # one day passes: morning, noon, evening
    d = key(t, [(0, 0.0), (S1, 0.25), (S3, 0.75), (LAST, 1.0), (UPP, 1.0), (END, 1.0)])
    cv.vgrad(mix(mix("#8FD6F5", "#FFB36B", clamp(d * 1.6)), "#3A2F7A", clamp(d * 2 - 1.0)), mix(mix("#FFF0CC", "#FF8F6B", clamp(d * 1.6)), "#E0728F", clamp(d * 2 - 1.0)))
    cam = key(t, [(0, (540, 1180, 1.1)), (W1, (540, 1200, 1.2)), (S1, (540, 1180, 1.1)), (S3, (540, 1190, 1.15)), (TIRED, (540, 1230, 1.25)), (LAST, (540, 1230, 1.3)), (GIVE, (500, 1260, 1.45)), (UPP - 0.1, (480, 1260, 1.5)),
                  (UPP + 0.3, (540, 1170, 1.08)), (END, (540, 1170, 1.14))])
    cm = Cam(cam[0], cam[1], cam[2], 0, shake_at(t, [TIRED + 0.5, UPP], 12), t)
    c.save()
    cm.apply(c, 0.4)
    sy = 420 + 900 * d
    cv.ellipse(820 - 300 * d, sy, 100, 100)
    cv.fill(mix("#FFF3A8", "#FF6B5E", d))
    for k in range(-2, 9):                                   # heaps far away
        hh = 200 + (k * 97) % 190
        c.move_to(k * 210 - 170, 1400)
        c.curve_to(k * 210 - 90, 1400 - hh, k * 210 + 60, 1380 - hh, k * 210 + 190, 1400)
        cv.fill(mix("#9A8FB0", "#4A3A78", d))
    c.restore()
    c.save()
    cm.apply(c)
    c.rectangle(-900, GY, 2900, 1400)
    cv.fill(mix("#C9A37E", "#6A4A70", d * 0.7))
    dk = d * 0.45
    for k, (x, y, r) in enumerate(((40, GY - 46, 74), (950, GY - 60, 84), (1040, GY - 170, 64))):      # tyres, gears
        cv.ellipse(x, y, r, r)
        cv.fill(mix("#3C4058", "#241A3A", dk))
        cv.ellipse(x, y, r * 0.5, r * 0.5)
        cv.fill(mix("#7F89A8", "#3A2F60", dk))
    cv.rrect(-60, GY - 250, 150, 160, 12)
    cv.fill(mix("#D9574A", "#5A2A50", dk))
    c.move_to(990, GY - 230)
    c.line_to(1010, GY - 420)
    cv.stroke(mix("#8A93AE", "#42386A", dk), 20)
    for k in range(12):
        cv.ellipse(30 + (k * 197) % 1040, GY + 60 + (k * 89) % 330, 22 + 8 * (k % 3), 9)
        cv.fill(mix("#A9825F", "#553A60", d * 0.7))
    # robot state
    on, kr, arm, tilt = 0.0, 0.0, 0.0, 0.14
    rx, ry = 690, GY + 20
    rf = dict(lx=-1)
    for a, s in ((W1, S1), (W2, S2), (W3, S3)):
        if a + 0.45 <= t < s + 0.15:
            on = 1 - ease(span(t, s - 0.3, s + 0.1))
            kr = -(t - a) * 10 * on
            arm = on
            tilt = 0.12 * math.sin(t * 12) * on + 0.14 * (1 - on)
            ry -= 46 * abs(math.sin(t * 12)) * on
            rf = dict(happy=True)
        elif a - 0.1 <= t < a + 0.45:
            kr = (t - a) * 20
    giving = t >= LAST + 0.25
    haskey = True
    if giving:
        on = 1.0
        tilt = 0
        rf = dict(lx=-1, ly=0.6, sad=True)
        kr = -(t - LAST) * 3
        arm = 0.0
        rx = key(t, [(LAST + 0.7, 690), (GIVE, 590), (UPP + 0.3, 590), (UPP + 0.8, 690)])
        if t > LAST + 0.95:
            haskey = False
        if t >= UPP:
            on = 1.0
            rf = dict(happy=True)
            arm = 1.0
            ry -= 60 * abs(math.sin((t - UPP) * 9 + 0.5))
            tilt = 0.12 * math.sin(t * 9)
    # Mint
    x = key(t, [(0, 130), (0.55, 440), (W1 - 0.1, 500), (W1 + 0.5, 500), (W1 + 0.7, 400), (S1 + 0.1, 400), (W2, 500), (W2 + 0.5, 500), (W2 + 0.65, 400), (S2 + 0.1, 400), (W3, 500), (W3 + 0.5, 490), (W3 + 0.65, 410),
                (S3 + 0.1, 410), (TIRED, 450), (TIRED + 0.5, 430), (UPP + 0.3, 400)])
    y, sq, rot = GY + 20, 1.0, 0.0
    f = dict(mouth="o", wide=0.7, open_=0.3, look=(1, -0.3))
    hop = 0
    if t < 0.55:
        hop = 40 * abs(math.sin(t * 12))
        f = dict(mouth="smile", look=(1, 0))
    for k, (a, s) in enumerate(((W1, S1), (W2, S2), (W3, S3))):
        if a - 0.1 <= t < a + 0.5:
            f = dict(mouth="flat", look=(1, -0.3), brows=0.5, sweat=0.45 * k)
            sq = 1 + 0.06 * math.sin(t * 34)
        elif a + 0.5 <= t < s - 0.15:
            f = dict(mouth="grin", look=(1, -0.3), squint=[0.0, 0.3, 0.5][k], sweat=0.5 * k)
            hop = [60, 46, 24][k] * abs(math.sin(t * 12))
        elif s - 0.15 <= t < s + 0.4:
            f = dict(mouth="sad", look=(1, -0.3), brows=-0.6)
    if t >= TIRED:                                           # he reaches once more and sinks
        u = ease(span(t, TIRED + 0.05, TIRED + 0.55))
        sq = 1 - 0.42 * u
        f = dict(mouth="o", open_=0.3, squint=0.55, look=(1, -0.4), sweat=1.0, brows=-0.6) if t < TIRED + 0.45 else dict(mouth="flat", blink=True)
    if t >= GIVE:
        k = span(t, GIVE, UPP)
        sq = 0.58 + 0.1 * k + 0.02 * math.sin(t * 30)
        f = dict(mouth="flat", blink=True) if t < GIVE + 0.8 else dict(mouth="flat", squint=0.5, look=(1, 0))
    if t >= UPP:
        sq = 1 + 0.2 * math.sin(span(t, UPP, UPP + 0.3) * math.pi)
        hop = 60 * abs(math.sin((t - UPP) * 9))
        f = dict(mouth="o", wide=1.0, open_=0.8, look=(1, -0.2)) if t < UPP + 0.45 else dict(mouth="grin", squint=1.0)
    if t >= LAST - 0.0 and t < LAST + 0.3:                   # the last bit of spring: eyes flicker on
        on = 1.0 if int(t * 22) % 2 else 0.0
        rf = dict(lx=-1)
    robot(cv, rx, ry, 1.0, t, on, kr, rf, arm, tilt, haskey)
    if GIVE - 0.0 <= t < UPP + 0.9:                          # the key at his back (left side), turning
        k = math.cos((t - GIVE) * 12)
        kx, ky = x - 112, y - 74 - hop
        c.rectangle(kx - 30, ky - 6, 44, 12)
        cv.fill("#E8B23F")
        for q in (-1, 1):
            cv.ellipse(kx - 42, ky + q * 24 * k, 17, 5 + 20 * abs(k))
            cv.fill("#FFD23F", keep=True)
            cv.stroke("#C98A1E", 5)
    elif LAST + 0.95 <= t < GIVE:                            # it carries the key over
        u = ease(span(t, LAST + 0.95, GIVE))
        kx, ky = lerp(rx - 96, x - 112, u), lerp(ry - 130, y - 74, u) - 210 * math.sin(u * math.pi)
        cv.ellipse(kx - 42, ky - 24, 17, 24)
        cv.ellipse(kx - 42, ky + 24, 17, 24)
        cv.fill("#FFD23F")
        c.rectangle(kx - 30, ky - 6, 44, 12)
        cv.fill("#E8B23F")
    jelly2(cv, x, y - hop, 112, GREEN, t, squash=sq, rot=rot, wob=0.3, face=f, ground=GY + 22)
    for a, s in ((W1, S1), (W2, S2), (W3, S3)):              # seconds left over its head
        if a + 0.45 <= t < s + 0.3:
            v = 10 * (1 - span(t, a + 0.45, s))
            cv.rrect(rx - 62, GY - 560, 124, 84, 30)
            cv.fill("#1B2444", 0.9)
            words(cv, f"{math.ceil(v)}", rx, GY - 518, 64, "#7CF5E6" if v > 3 else "#FF6F7D")
    if t > UPP + 0.3:
        hearts(cv, 560, GY - 330, UPP + 0.3, t, 7, 1.15)
    for a in (W1, W2):
        if a + 0.55 < t < a + 1.3:
            for k in range(3):
                v = (t - a - 0.55) / 0.75
                nx, ny = 540 + k * 110 + 20 * math.sin(v * 8 + k), GY - 420 - 130 * v
                cv.ellipse(nx, ny, 14, 11)
                cv.fill("#FFFFFF", 1 - v)
                c.move_to(nx + 12, ny)
                c.line_to(nx + 12, ny - 46)
                cv.stroke("#FFFFFF", 6, 1 - v)
    c.restore()
    vignette(cv, 0.3)
    headline(cv, t, [(0, "A BROKEN ROBOT?", "#FFFFFF"), (W1 + 0.45, "IT'S ALIVE!", "#7CF5E6"), (S1, "ONLY 10 SECONDS", "#FF9CA6"), (W2 + 0.45, "AGAIN!", "#FFFFFF"), (S2, "AGAIN...", "#FFD8A8"), (W3 + 0.45, "AGAIN...", "#FFC08A"),
                     (TIRED, "HE CAN'T ANYMORE", "#C9C3FF"), (LAST, "...", "#7CF5E6"), (GIVE, "MY TURN", "#7CF5E6"), (UPP + 0.1, "BEST FRIENDS", "#FFD23F")], 84)
    return cv


def sound(path):
    b = new_buf(END)
    def wind(q, d=0.5, v=0.5):
        k = 0
        while k * 0.055 < d:
            place(b, tick(v), q + k * 0.055)
            place(b, tone(420 + 22 * k, 0.03, "square", 0.04), q + k * 0.055)
            k += 1
    for k in range(3):
        place(b, boing(0.12), 0.05 + k * 0.22)
    place(b, chord([note(67), note(71)], 0.6, "bell", 0.08), 0.6)
    tune = [72, 76, 79, 76, 77, 81, 79, 76, 74, 77, 76, 72]
    for k, (a, s) in enumerate(((W1, S1), (W2, S2), (W3, S3))):
        wind(a - 0.05, 0.5)
        q, j = a + 0.48, 0
        while q < s:
            slow = 1 + 1.6 * clamp((q - (s - 0.5)) / 0.5)
            place(b, tone(note(tune[j % 12]) * (1 - 0.06 * (slow - 1)), 0.22, "bell", 0.17), q)
            if j % 2 == 0:
                place(b, tone(note(48 if j % 4 else 43), 0.2, "pluck", 0.16), q)
            q += 0.13 * slow
            j += 1
        place(b, tone(260, 0.4, "sine", 0.2, 90), s - 0.05)
    for k, m in enumerate([64, 62, 60]):
        place(b, tone(note(m), 0.6, "pluck", 0.18), TIRED + k * 0.2)
    place(b, tone(110, 0.3, "sine", 0.3, 60), TIRED + 0.55)
    place(b, tone(note(76), 1.1, "bell", 0.1), TIRED + 0.75)
    for k in range(4):
        place(b, tone(1300, 0.04, "sine", 0.14), LAST + k * 0.08)
    for k, m in enumerate([67, 71, 74, 79, 78]):
        place(b, tone(note(m), 0.9, "bell", 0.12), LAST + 0.35 + k * 0.24)
    wind(GIVE, UPP - GIVE - 0.05, 0.55)
    place(b, tone(200, UPP - GIVE, "sine", 0.1, 700), GIVE)
    place(b, chord([note(60), note(64), note(67), note(72), note(76)], 1.4, "bell", 0.12), UPP)
    place(b, boing(0.3), UPP)
    bed(b, UPP + 0.2, END, tune, 0.13, "bell", 0.13, [48, 53, 55, 48])
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
