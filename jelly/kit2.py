"""Richer pieces on top of kit.py: a translucent wobbly jelly with our own silhouette, a camera, soft layers."""
import math
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageFilter
from kit import *


def _smooth_path(c, pts):
    """Closed Catmull-Rom curve through pts."""
    n = len(pts)
    c.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        c.curve_to(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    c.close_path()


def jelly_shape(r, t, wob=0.0, peak=1.0, n=56):
    """Our gumdrop: flat soft bottom, round shoulders, a pointed top that leans. wob = wobble strength (0..1)."""
    pts = []
    for i in range(n):
        a = i / n * TAU
        ca, sa = math.cos(a), math.sin(a)
        rr = r
        if sa > 0:                                   # lower half: flatten into a soft base
            rr *= 1 - 0.18 * sa ** 3
        top = max(0.0, -sa)
        rr *= 1 + 0.22 * peak * top ** 7             # the drop tip
        rr *= 1 + wob * (0.06 * math.sin(3 * a + t * 17) + 0.04 * math.sin(5 * a - t * 23) + 0.05 * math.sin(2 * a + t * 11))
        x = rr * ca * 1.08
        y = rr * sa * (0.92 if sa > 0 else 1.0)
        x += r * 0.22 * peak * top ** 10 * math.sin(t * 3)   # the tip leans
        pts.append((x, y))
    base = max(p[1] for p in pts)
    return [(px, py - base) for px, py in pts]


def jelly2(cv, x, y, r, col, t, squash=1.0, rot=0.0, wob=0.0, face=None, vel=(0.0, 0.0), ground=None, trail=0.0,
           peak=1.0, alpha=0.9):
    """A see-through glossy jelly. (x, y) is its base point on the ground. face: dict for draw_face."""
    c = cv.c
    noface = face is False                                   # False: seen from behind
    face = face or {}
    if ground is not None:                           # coloured light through the jelly, and a contact shadow
        h = max(0.0, ground - y)
        s = 1 / (1 + h / 320)
        c.save()
        c.translate(x + r * 0.25, ground + 6)
        c.scale(1, 0.2)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, r * 1.5 * s)
        g.add_color_stop_rgba(0, *hexc(col, 0.45 * s))
        g.add_color_stop_rgba(1, *hexc(col, 0.0))
        c.set_source(g)
        c.arc(0, 0, r * 1.5 * s, 0, TAU)
        c.fill()
        c.restore()
        cv.shadow(x, ground + 4, r * 0.95 * s, r * 0.2 * s, 0.35 * s)
    sp = math.hypot(*vel)
    if trail > 0 and sp > 1:                          # motion ghosts
        for k in (3, 2, 1):
            gx, gy = x - vel[0] * 0.018 * k, y - vel[1] * 0.018 * k
            c.save()
            c.translate(gx, gy)
            c.rotate(rot)
            c.scale(1 / math.sqrt(squash), squash)
            _smooth_path(c, jelly_shape(r, t, 0.2, peak, 32))
            c.restore()
            cv.fill(col, 0.08 * trail * (4 - k))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sx, sy = 1 / math.sqrt(squash), squash
    c.scale(sx, sy)
    pts = jelly_shape(r, t, wob, peak)
    cyo = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    c.translate(0, cyo)
    pts = [(px, py - cyo) for px, py in pts]
    # body: translucent, deeper colour at the edge
    _smooth_path(c, pts)
    g = cairo.RadialGradient(-r * 0.15, r * 0.25, r * 0.1, 0, 0, r * 1.25)
    g.add_color_stop_rgba(0, *hexc(mix(col, "#FFFFFF", 0.55), alpha))
    g.add_color_stop_rgba(0.5, *hexc(col, alpha))
    g.add_color_stop_rgba(1, *hexc(mix(col, "#1C1326", 0.35), alpha))
    c.set_source(g)
    c.fill_preserve()
    c.save()
    c.clip()
    # inner glow at the bottom (light passing through), bubbles, a soft inner rim
    c.set_source(cv.rgrad(r * 0.1, r * 0.75, r * 0.9, mix(col, "#FFFFA0", 0.55), col, 0.75, 0.0))
    c.paint()
    for k in range(4):
        bx = r * (-0.5 + 0.33 * k) + r * 0.05 * math.sin(t * 2 + k)
        by = r * (0.45 - 0.2 * ((t * 0.3 + k * 0.37) % 1.0))
        cv.ellipse(bx, by, r * (0.05 + 0.02 * (k % 2)), r * (0.05 + 0.02 * (k % 2)))
        cv.fill("#FFFFFF", 0.35)
    _smooth_path(c, [(px * 0.93, py * 0.93 - r * 0.02) for px, py in pts])
    cv.stroke("#FFFFFF", r * 0.06, 0.28)
    # the big highlight slides with rotation and speed
    hx = -r * 0.38 - vel[0] * 0.02 * r / 100 - rot * r * 0.4
    hy = -r * 0.5 - vel[1] * 0.02 * r / 100
    c.save()
    c.translate(hx, hy)
    c.rotate(-0.5)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, r * 0.42)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.85)
    g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
    c.scale(1.0, 0.55)
    c.set_source(g)
    c.arc(0, 0, r * 0.42, 0, TAU)
    c.fill()
    c.restore()
    cv.ellipse(hx + r * 0.08, hy - r * 0.02, r * 0.09, r * 0.05)
    cv.fill("#FFFFFF", 0.95)
    cv.ellipse(r * 0.55, r * 0.15, r * 0.05, r * 0.11)
    cv.fill("#FFFFFF", 0.4)
    c.restore()
    _smooth_path(c, pts)
    cv.stroke(mix(col, "#1C1326", 0.5), r * 0.035, 0.75)
    if not noface:
        draw_face(cv, r, t, **face)
    c.restore()


def draw_face(cv, r, t, look=(0.0, 0.0), mouth="smile", wide=0.0, blink=False, brows=0.0, tear=0.0, sweat=0.0,
              cheeks=True, squint=0.0, open_=0.0):
    c = cv.c
    fy = r * 0.08
    if cheeks:
        for s in (-1, 1):
            cv.ellipse(s * r * 0.5, fy + r * 0.22, r * 0.15, r * 0.08)
            cv.fill("#FF4F86", 0.55)
    er = r * (0.24 + 0.07 * wide)
    for s in (-1, 1):
        ex, ey = s * r * 0.29, fy - r * 0.06
        if blink or squint > 0.8:
            c.move_to(ex - er * 0.8, ey)
            c.curve_to(ex - er * 0.3, ey - er * 0.5 * (1 if squint > 0.8 else -1), ex + er * 0.3,
                       ey - er * 0.5 * (1 if squint > 0.8 else -1), ex + er * 0.8, ey)
            cv.stroke("#1C1326", r * 0.065)
            continue
        cv.ellipse(ex, ey, er * 0.88, er * (1 - 0.35 * squint))
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#1C1326", r * 0.025, 0.6)
        px, py = ex + look[0] * er * 0.34, ey + look[1] * er * 0.3
        pr = er * (0.64 - 0.14 * wide)
        g = cairo.RadialGradient(px, py - pr * 0.3, pr * 0.1, px, py, pr)
        g.add_color_stop_rgba(0, *hexc("#3A2A4A"))
        g.add_color_stop_rgba(1, *hexc("#120A1A"))
        c.set_source(g)
        cv.ellipse(px, py, pr, pr * 1.06)
        c.fill()
        cv.ellipse(px - pr * 0.34, py - pr * 0.38, pr * 0.34, pr * 0.34)
        cv.fill("#FFFFFF")
        cv.ellipse(px + pr * 0.36, py + pr * 0.34, pr * 0.14, pr * 0.14)
        cv.fill("#FFFFFF", 0.85)
        if brows:
            by = ey - er * 1.3
            c.move_to(ex - er * 0.8, by + s * brows * er * 0.35)
            c.line_to(ex + er * 0.8, by - s * brows * er * 0.35)
            cv.stroke("#1C1326", r * 0.065)
    my = fy + r * 0.3
    if mouth == "smile":
        c.move_to(-r * 0.15, my)
        c.curve_to(-r * 0.07, my + r * 0.12, r * 0.07, my + r * 0.12, r * 0.15, my)
        cv.stroke("#1C1326", r * 0.06)
    elif mouth == "o":
        cv.ellipse(0, my + r * 0.05, r * (0.09 + 0.04 * open_), r * (0.11 + 0.08 * open_))
        cv.fill("#4A1426")
        cv.ellipse(0, my + r * 0.11 + r * 0.04 * open_, r * 0.05, r * 0.03)
        cv.fill("#FF7A8A")
    elif mouth == "grin":
        c.move_to(-r * 0.24, my - r * 0.02)
        c.curve_to(-r * 0.15, my + r * 0.26, r * 0.15, my + r * 0.26, r * 0.24, my - r * 0.02)
        c.close_path()
        cv.fill("#4A1426")
        cv.ellipse(0, my + r * 0.14, r * 0.1, r * 0.05)
        cv.fill("#FF7A8A")
        c.rectangle(-r * 0.14, my - r * 0.01, r * 0.28, r * 0.05)
        cv.fill("#FFFFFF")
    elif mouth == "sad":
        c.move_to(-r * 0.15, my + r * 0.1)
        c.curve_to(-r * 0.07, my - r * 0.01, r * 0.07, my - r * 0.01, r * 0.15, my + r * 0.1)
        cv.stroke("#1C1326", r * 0.06)
    elif mouth == "sour":
        c.move_to(-r * 0.2, my + r * 0.06)
        for k in range(1, 7):
            c.line_to(-r * 0.2 + k * r * 0.066, my + r * (0.0 if k % 2 else 0.1))
        cv.stroke("#1C1326", r * 0.05)
    elif mouth == "flat":
        c.move_to(-r * 0.12, my + r * 0.04)
        c.line_to(r * 0.12, my + r * 0.04)
        cv.stroke("#1C1326", r * 0.055)
    if tear:
        for s in (-1, 1):
            cv.ellipse(s * r * 0.33, fy + r * 0.12 + tear * r * 0.35, r * 0.05, r * 0.08)
            cv.fill("#7FD3FF", 0.9)
    if sweat:
        cv.ellipse(r * 0.55, fy - r * 0.35 + sweat * r * 0.2, r * 0.06, r * 0.1)
        cv.fill("#BDEBFF", 0.9, keep=True)
        cv.stroke("#4FA9D9", r * 0.015)


def droplets(cv, x, y, col, t0, t, n=6, r=14, spread=220, seed=3):
    """Jelly drops flying off on an impact at t0."""
    u = t - t0
    if u < 0 or u >= 0.7:
        return
    rng = np.random.default_rng(seed)
    for k in range(n):
        a = -math.pi * (0.15 + 0.7 * rng.random())
        v = spread * (0.6 + 0.6 * rng.random())
        dx = math.cos(a) * v * u * 2
        dy = math.sin(a) * v * u * 2 + 900 * u * u
        rr = r * (0.6 + 0.6 * rng.random()) * (1 - u / 0.7)
        if rr < 0.5:
            continue
        cv.ellipse(x + dx, y + dy, rr, rr * 1.15)
        cv.fill(col, 0.85)
        cv.ellipse(x + dx - rr * 0.3, y + dy - rr * 0.35, rr * 0.3, rr * 0.3)
        cv.fill("#FFFFFF", 0.8)


class Cam:
    """World -> screen: look at (cx, cy) with zoom z and roll; shake adds a kick."""
    def __init__(self, cx, cy, z=1.0, roll=0.0, shake=0.0, t=0.0):
        self.cx, self.cy, self.z, self.roll = cx, cy, z, roll
        self.sx = shake * math.sin(t * 93)
        self.sy = shake * math.cos(t * 71) * 0.7

    def apply(self, c, par=1.0):
        """par: parallax factor for a layer (1 = the action plane)."""
        z = 1 + (self.z - 1) * par
        c.translate(W / 2 + self.sx * par, H * 0.55 + self.sy * par)
        c.rotate(self.roll * par)
        c.scale(z, z)
        c.translate(-self.cx * par - W / 2 * (1 - par), -self.cy * par - H * 0.55 * (1 - par))


def vignette(cv, strength=0.45):
    c = cv.c
    g = cairo.RadialGradient(W / 2, H * 0.5, H * 0.25, W / 2, H * 0.5, H * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0.08, 0.02, 0.1, strength)
    c.set_source(g)
    c.paint()


def sunbeams(cv, x, y, col="#FFF1C4", a=0.16, n=5, spread=0.5, length=2200, t=0.0):
    c = cv.c
    for k in range(n):
        ang = math.pi / 2 + 0.35 + (k - n / 2) * spread / n + 0.02 * math.sin(t * 0.7 + k)
        w = 0.04 + 0.02 * (k % 2)
        c.move_to(x, y)
        c.line_to(x + math.cos(ang - w) * length, y + math.sin(ang - w) * length)
        c.line_to(x + math.cos(ang + w) * length, y + math.sin(ang + w) * length)
        c.close_path()
        g = cairo.LinearGradient(x, y, x + math.cos(ang) * length, y + math.sin(ang) * length)
        g.add_color_stop_rgba(0, *hexc(col, a))
        g.add_color_stop_rgba(1, *hexc(col, 0))
        c.set_source(g)
        c.fill()


def blurred_layer(draw_fn, radius=14):
    """Draw into a transparent layer, blur it (at half size for speed), return a PIL RGBA image."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 2, H // 2)
    c = cairo.Context(surf)
    c.scale(0.5, 0.5)
    class _C:
        pass
    cv = Canvas.__new__(Canvas)
    cv.surf, cv.c, cv.texts = surf, c, []
    draw_fn(cv)
    surf.flush()
    buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(H // 2, W // 2, 4)
    img = Image.fromarray(buf[..., [2, 1, 0, 3]].copy(), "RGBA").filter(ImageFilter.GaussianBlur(radius / 2))
    return img.resize((W, H), Image.BILINEAR)
