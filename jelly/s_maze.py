"""THE MAZE: a real maze seen from above and ten seconds. Can you find the way before he does? He takes a wrong turn, a dead end,
another... at 2 seconds he stops, looks at the hedge, and hops on top of it: straight to the exit. The gate says LEVEL 2, and the camera
shows the size of it. Shape: a puzzle with a clock."""
from kit3 import *
import random

END = 11.4
NX, NY, CS = 9, 11, 104
OX, OY = (W - NX * CS) / 2, 430
GO, STOP, HOP, OUT = 0.9, 7.1, 7.9, 9.2
META = dict(
    title="Can you find the way out before him? 🌀 (10 seconds)",
    description="A real maze. Ten seconds. Pause if you need to. He has his own way of solving it.",
    tags=["jelly", "maze", "puzzle", "can you solve it", "10 seconds", "brain game", "challenge", "labyrinth", "funny animation", "shorts"])


def make(seed=230):
    rnd = random.Random(seed)
    open_ = set()
    seen, stack = {(0, 0)}, [(0, 0)]
    while stack:
        x, y = stack[-1]
        nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < NX and 0 <= y + dy < NY and (x + dx, y + dy) not in seen]
        if not nb:
            stack.pop()
            continue
        n = rnd.choice(nb)
        open_.add(frozenset(((x, y), n)))
        seen.add(n)
        stack.append(n)
    return open_


def solve(op, a, b):
    prev, q = {a: None}, [a]
    for cur in q:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cur[0] + dx, cur[1] + dy)
            if n not in prev and frozenset((cur, n)) in op:
                prev[n] = cur
                q.append(n)
    out = [b]
    while prev[out[-1]] is not None:
        out.append(prev[out[-1]])
    return out[::-1]


OP = make()
START, EXIT = (0, 0), (NX - 1, NY - 1)
SOL = solve(OP, START, EXIT)


def wander():
    """Two dead ends off the true path, there and back, then one more: cells he visits in order."""
    path, used, i = [START], set(SOL), 0
    ends = []
    for i, cell in enumerate(SOL[:-3]):
        best = []
        stack = [(cell, [cell])]
        while stack:
            cur, p = stack.pop()
            if len(p) > len(best):
                best = p
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (cur[0] + dx, cur[1] + dy)
                if frozenset((cur, n)) in OP and n not in p and n not in used:
                    stack.append((n, p + [n]))
        ends.append((len(best) - 1, i, best))
    good = sorted([e for e in ends if 3 <= e[0] <= 7], key=lambda e: e[1])[:3]
    last = 0
    for _, i, br in good:
        path += SOL[last + 1:i + 1] + br[1:] + br[-2::-1]
        last = i
    # he gives up in the middle of the last way back
    return path[:len(path) - max(1, (len(good[-1][2]) - 1) // 2)]


WALK = wander()


def pos(cell):
    return OX + (cell[0] + 0.5) * CS, OY + (cell[1] + 0.5) * CS


def hedge(cv, x0, y0, x1, y1):
    cv.c.move_to(x0, y0)
    cv.c.line_to(x1, y1)


def maze(cv, op, nx, ny, ox, oy, cs, w=30):
    c = cv.c
    def walls():
        for x in range(nx):
            for y in range(ny):
                if x + 1 < nx and frozenset(((x, y), (x + 1, y))) not in op:
                    hedge(cv, ox + (x + 1) * cs, oy + y * cs, ox + (x + 1) * cs, oy + (y + 1) * cs)
                if y + 1 < ny and frozenset(((x, y), (x, y + 1))) not in op:
                    hedge(cv, ox + x * cs, oy + (y + 1) * cs, ox + (x + 1) * cs, oy + (y + 1) * cs)
        hedge(cv, ox + cs, oy, ox + nx * cs, oy)
        hedge(cv, ox, oy, ox, oy + ny * cs)
        hedge(cv, ox + nx * cs, oy, ox + nx * cs, oy + ny * cs)
        hedge(cv, ox, oy + ny * cs, ox + (nx - 1) * cs, oy + ny * cs)
    c.save()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.translate(0, w * 0.45)
    walls()
    cv.stroke("#17533A", w)
    c.restore()
    c.save()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    walls()
    cv.stroke("#2F8F5B", w)
    c.translate(-w * 0.1, -w * 0.14)
    walls()
    cv.stroke("#4FB877", w * 0.36)
    c.restore()


def scene(t):
    cv = Canvas()
    c = cv.c
    cv.vgrad("#F6DFAE", "#EBCB8E")
    big = ease(span(t, OUT + 0.65, OUT + 1.6))               # at the end: how big level 2 is
    c.save()
    z = lerp(1.0, 0.27, big)
    c.translate(W / 2, lerp(H / 2, 500, big))
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)
    c.translate(-big * 260, 0)
    c.rectangle(-4000, -2500, 12000, 14000)
    cv.fill("#F3DBA6")
    for k in range(60):
        cv.ellipse(OX + 30 + (k * 197) % 900, OY + 40 + (k * 311) % 1100, 9, 5)
        cv.fill("#D9B878")
    maze(cv, OP, NX, NY, OX, OY, CS)
    sx, sy = pos(START)
    ex, ey = pos(EXIT)
    # gate
    c.rectangle(ex - 52, ey + 52, 104, 90)
    cv.fill("#FFD23F")
    words(cv, "EXIT" if t < OUT + 0.25 else "LEVEL 2", ex - (0 if t < OUT + 0.25 else 40), ey + 100, 40 if t < OUT + 0.25 else 44, "#1C1326")
    cv.ellipse(ex, ey, 30 + 6 * math.sin(t * 7), 30 + 6 * math.sin(t * 7))
    cv.stroke("#FF5F6D", 9, 0.9)
    if big > 0:                                              # a maze five times as large, under the first
        maze(cv, OP2, 30, 52, -760, OY + NY * CS + 260, CS, 30)
    # his footprints
    n = len(WALK)
    def at(tt):
        u = span(tt, GO, STOP - 0.1) * (n - 1)
        i = min(int(u), n - 2)
        a, b = pos(WALK[i]), pos(WALK[i + 1])
        v = u - i
        return lerp(a[0], b[0], v), lerp(a[1], b[1], v), b[0] - a[0], b[1] - a[1]
    for k in range(int(span(t, GO, STOP - 0.1) * (n - 1) * 2)):
        px, py, _, _ = at(GO + k / 2 / (n - 1) * (STOP - 0.1 - GO))
        cv.ellipse(px, py + 8, 9, 8)
        cv.fill("#FF8A5C", 0.7)
    x, y, dx, dy = at(t)
    sz, lift, sq = 42, 0.0, 1.0
    f = dict(mouth="smile", look=(clamp(dx / 60, -1, 1), clamp(dy / 60, -1, 1)))
    if t < GO:
        f = dict(mouth="grin", look=(0.5, 1))
    elif t > 4.6:
        f = dict(mouth="o", open_=0.4, wide=0.6, look=(clamp(dx / 60, -1, 1), clamp(dy / 60, -1, 1)), sweat=0.9, brows=-0.6)
    if t >= STOP:
        f = dict(mouth="flat", look=(math.sin(t * 9), 0)) if t < STOP + 0.35 else dict(mouth="grin", look=(1, 1), brows=0.7)
        sq = 1 - 0.3 * span(t, HOP - 0.2, HOP) if t < HOP else 1.0
    if t >= HOP:                                             # five hops on the hedges, straight line
        u = span(t, HOP, OUT)
        x0, y0 = x, y
        x, y = lerp(x0, ex, u), lerp(y0, ey + 10, u)
        lift = 110 * abs(math.sin(u * math.pi * 5))
        sz = 42 + 18 * abs(math.sin(u * math.pi * 5))
        f = dict(mouth="grin", squint=1.0)
        if t >= OUT:
            lift = 40 * abs(math.sin(t * 9)) * (t < OUT + 0.3)
            f = dict(mouth="grin", squint=1.0) if t < OUT + 0.35 else dict(mouth="o", wide=1.0, open_=0.8, look=(0, 1), brows=-0.8)
            x, y, sz = ex, ey + 10, 44
    cv.ellipse(x, y + 24, sz * 0.9, sz * 0.3)
    cv.fill("#1C1326", 0.25)
    cv.ellipse(x, y - 6 - lift, sz * 1.22, sz * 1.22)
    cv.fill("#FFFFFF", 0.8)
    jelly2(cv, x, y + 30 - lift, sz, GREEN, t, squash=sq, wob=0.4, face=f)
    if t < GO + 0.3:
        cv.ellipse(sx, sy, 62 + 8 * math.sin(t * 10), 62 + 8 * math.sin(t * 10))
        cv.stroke("#FF5F6D", 9)
    if OUT <= t < OUT + 0.6:
        v = (t - OUT) / 0.6
        for k in range(14):
            a = k * TAU / 14
            cv.ellipse(ex + math.cos(a) * 230 * v, ey + math.sin(a) * 230 * v, 14 * (1 - v) + 1, 14 * (1 - v) + 1)
            cv.fill([PINK, YELLOW, BLUE, GREEN][k % 4])
    c.restore()
    vignette(cv, 0.15)
    headline(cv, t, [(0, "FIND THE WAY OUT", "#FFFFFF"), (STOP, "WAIT...", "#FFD23F"), (HOP, "THAT'S CHEATING!", "#FF8A95"), (OUT, "HE'S OUT!", "#8CF0A8"), (OUT + 0.75, "LEVEL 2...", "#FF8A95")], 88, 150)
    if GO - 0.3 < t < HOP:
        left = clamp(10 - (t - GO), 0, 10)
        r = 1 + 0.15 * (1 - (left % 1)) * (left < 5)
        cv.text(f"{math.ceil(left)}", W / 2, 300, int(104 * r), fill="#FFFFFF" if left > 5 else "#FF5F6D")
    return cv


def _big():
    global NX, NY
    a, b = NX, NY
    NX, NY = 30, 52
    m = make(5)
    NX, NY = a, b
    return m


OP2 = _big()


def sound(path):
    b = new_buf(END)
    place(b, chord([note(67), note(72)], 0.4, "bell", 0.12), 0.05)
    for k, q in enumerate((GO - 0.6, GO - 0.3, GO)):
        place(b, tone(660 if k < 2 else 990, 0.14, "square", 0.06), q)
    bed(b, GO, 4.6, [57, 60, 64, 60, 59, 62, 65, 62], 0.13, "pluck", 0.12, [33, 35])
    bed(b, 4.6, STOP, [57, 60, 64, 67, 69, 67, 64, 60], 0.1, "pluck", 0.14, [33, 35, 36])
    n = len(WALK)
    for k in range(n):
        place(b, tone(240 + 30 * (k % 2), 0.04, "sine", 0.17, 150), GO + k * (STOP - 0.1 - GO) / (n - 1))
    k = 0
    while GO + k < STOP:
        place(b, tick(0.5 if k < 5 else 0.8), GO + k)
        k += 1
    place(b, tone(440, 0.3, "sine", 0.14, 330), STOP)
    place(b, tone(note(79), 0.5, "bell", 0.2), STOP + 0.4)
    for k in range(5):
        place(b, boing(0.34), HOP + k * (OUT - HOP) / 5)
        place(b, tone(note([60, 64, 67, 72, 76][k]), 0.25, "mallet", 0.2), HOP + k * (OUT - HOP) / 5)
    place(b, chord([note(72), note(76), note(79), note(84)], 0.9, "bell", 0.13), OUT)
    place(b, tone(600, 1.1, "sine", 0.2, 90), OUT + 0.7)
    place(b, chord([note(48), note(54), note(57)], 1.2, "pluck", 0.16), OUT + 1.5)
    place(b, tone(50, 0.6, "sine", 0.5, 36), OUT + 1.5)
    save_wav(path, b)


if __name__ == "__main__":
    run(scene, sound, END)
