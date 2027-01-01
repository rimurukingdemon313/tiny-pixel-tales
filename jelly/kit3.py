"""Story helpers on top of kit2: keyframes, camera moves, headlines with a pop, hearts, confetti, music beds, a main()."""
import sys, time
from kit2 import *

GREEN, PINK, BLUE, ORANGE, YELLOW, PURPLE = "#5FE36A", "#FF86B8", "#4F9BF0", "#FF9A3C", "#FFD23F", "#B98CFF"


def key(t, pts, fn=ease):
    """Value at time t through [(time, value or tuple), ...], eased between neighbours."""
    if t <= pts[0][0]:
        return pts[0][1]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if t < b:
            u = fn((t - a) / (b - a))
            return tuple(lerp(p, q, u) for p, q in zip(va, vb)) if isinstance(va, tuple) else lerp(va, vb, u)
    return pts[-1][1]


def hopto(t, pts, height=140):
    """(x, y-lift, squash) for a jelly that hops between [(time, x), ...]; it lands at each time that changes x."""
    x, h, sq = pts[0][1], 0.0, 1.0
    for (a, xa), (b, xb) in zip(pts, pts[1:]):
        if t >= b:
            x = xb
            if xa != xb and t < b + 0.22:
                sq = 1 - 0.28 * math.sin(span(t, b, b + 0.22) * math.pi)
        elif t >= a:
            u = (t - a) / (b - a)
            x = lerp(xa, xb, u)
            if xa != xb:
                h = height * math.sin(u * math.pi)
                sq = 1 + 0.14 * math.sin(u * math.pi)
            break
    return x, h, sq


def shake_at(t, hits, amp=16, dur=0.3):
    return max([0.0] + [amp * (1 - (t - h) / dur) for h in hits if h <= t < h + dur])


def headline(cv, t, marks, size=86, y=170):
    """marks: [(time, text, colour), ...]; each new one pops in."""
    cur = [m for m in marks if t >= m[0]][-1]
    p = 0.55 + 0.45 * back(span(t, cur[0], cur[0] + 0.2)) if cur[0] > 0 else 1.0
    cv.text(cur[1], W / 2, y, int(size * p) + 1, fill=cur[2])


def heart(cv, x, y, s, a=1.0, col="#FF6F9A"):
    c = cv.c
    if s <= 0.01 or a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(0, 30)
    c.curve_to(-60, -10, -30, -60, 0, -30)
    c.curve_to(30, -60, 60, -10, 0, 30)
    cv.fill(col, a)
    c.restore()


def hearts(cv, x, y, t0, t, n=5, s=0.7):
    for q in range(n):
        a = t - t0 - q * 0.28
        if 0 < a < 1.6:
            heart(cv, x + 34 * math.sin(a * 3 + q * 2), y - a * 210, s, 1 - a / 1.6)


def confetti(cv, t0, t, n=60, x0=0, x1=W, top=-100):
    if t < t0:
        return
    for k in range(n):
        a = t - t0 - (k % 7) * 0.05
        if a < 0:
            continue
        x = x0 + (k * 137.5) % (x1 - x0) + 30 * math.sin(a * 4 + k)
        y = top + (a * (420 + (k * 53) % 300)) + (k * 71) % 500 - 400
        c = cv.c
        c.save()
        c.translate(x, y)
        c.rotate(a * 5 + k)
        c.rectangle(-12, -6, 24, 12)
        cv.fill(["#FF5F6D", "#FFD23F", "#5FD3E8", "#C79BFF", "#7BE08F"][k % 5], 0.95)
        c.restore()


def words(cv, s, x, y, size, col="#1C1326", a=1.0):
    """Text inside the world, centred."""
    c = cv.c
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    e = c.text_extents(s)
    c.move_to(x - e[2] / 2 - e[0], y - e[1] / 2 - e[3])
    c.set_source_rgba(*hexc(col, a))
    c.move_to(x - e[2] / 2 - e[0], y + e[3] / 2)
    c.show_text(s)
    c.new_path()


def bed(buf, t0, t1, notes, step=0.22, kind="pluck", vol=0.09, bass=None):
    """A loop of notes (None = rest) from t0 to t1, with a bass note every four steps."""
    q = 0
    while t0 + q * step < t1:
        n = notes[q % len(notes)]
        if n is not None:
            place(buf, tone(note(n), step * 1.6, kind, vol), t0 + q * step)
        if bass and q % 4 == 0:
            place(buf, tone(note(bass[(q // 4) % len(bass)]), 0.5, "bass", vol * 1.6), t0 + q * step)
        q += 1


def new_buf(end):
    return np.zeros(int((end + 0.5) * SR))


def run(scene, sound, end):
    out, t0 = sys.argv[1], time.time()
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]:
            scene(float(tt)).image().save(f"{out}_{tt}.png")
        print("stills", round(time.time() - t0, 1))
    else:
        sound(out + ".wav")
        render(scene, end, out + ".mp4", out + ".wav")
        print("render seconds", round(time.time() - t0, 1))
