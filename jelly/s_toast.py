"""THE TOAST WANTS HIS JELLY. Mint (a lime jelly) runs 100 across the kitchen counter, a hungry slice of toast
chasing him. Knife jump, spatula limbo (the toast bonks), a near-miss chomp, a marshmallow trampoline the toast eats,
a butter slip at 95... CHOMP. The toast chews, smiles, turns green: lime is SOUR. PTOO, Mint flies over the line.
The toast gets back up, grins, and the chase starts again (loops)."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageFilter
from kit2 import *

END = 12.4
GY = 1400                      # counter top in world units
SPEED = 560.0
T95 = 7.6
FIN = SPEED * T95 / 0.95       # finish line world x
MINT = "#5FE36A"               # lime
META = dict(
    title="The toast wants his jelly 🍞",
    description="Mint is a lime jelly. The toast is very hungry. 100 to go.\n\nA short work of fiction. Made with AI help.",
    tags=["jelly", "toast", "chase", "funny animation", "cute animation", "kitchen", "shorts"])


# ------------------------------------------------------------------ pre-rendered layers
def _to_surface(img):
    """PIL RGBA (premultiplied channels, cairo BGRA order already) -> cairo surface."""
    arr = np.ascontiguousarray(np.asarray(img))
    h, w = arr.shape[:2]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    stride = surf.get_stride()
    data = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(h, stride)
    data[:, :w * 4] = arr.reshape(h, w * 4)
    surf.mark_dirty()
    return surf


def _layer(w, h, draw, blur=0):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(surf)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    cv = Canvas.__new__(Canvas)
    cv.surf, cv.c, cv.texts = surf, c, []
    draw(cv, c)
    surf.flush()
    buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(h, surf.get_stride())[:, :w * 4].reshape(h, w, 4)
    img = Image.fromarray(buf.copy(), "RGBA")            # raw premultiplied BGRA: a linear blur stays correct
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    return _to_surface(img)


FAR_W, MID_W = 5200, 7600


def _far(cv, c):
    """The wall: mint tiles, a big sunset window, a clock, a plant, open shelves. Seen through a soft focus."""
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgba(0, *hexc("#CFEFE4"))
    g.add_color_stop_rgba(1, *hexc("#F4D9C4"))
    c.set_source(g)
    c.paint()
    for i in range(FAR_W // 110 + 1):
        for j in range(18):
            cv.rrect(i * 110 + 5, j * 110 + 5, 100, 100, 12)
            cv.fill("#FFFFFF", 0.22, keep=True)
            cv.stroke("#9FCFC0", 3, 0.35)
    for k, wx in enumerate((700, 2700, 4500)):
        # window
        cv.rrect(wx - 40, 250, 880, 900, 50)
        cv.fill("#F7EDE2", keep=True)
        cv.stroke("#D9B79E", 14)
        cv.rrect(wx, 290, 800, 820, 30)
        g = cairo.LinearGradient(0, 290, 0, 1110)
        for stop, col in ((0, "#6A8DFF"), (0.45, "#FF9FB2"), (0.75, "#FFC46B"), (1, "#FFE6A3")):
            g.add_color_stop_rgba(stop, *hexc(col))
        c.set_source(g)
        c.fill()
        c.save()
        cv.rrect(wx, 290, 800, 820, 30)
        c.clip()
        c.set_source(cv.rgrad(wx + 420, 900, 380, "#FFF6C8", "#FFC46B", 1, 0))
        c.paint()
        cv.ellipse(wx + 420, 930, 120, 120)
        cv.fill("#FFF3C0")
        for cx, cy, s in ((wx + 160, 470, 1.0), (wx + 600, 400, 0.8), (wx + 350, 620, 0.6)):
            for dx, r in ((-60, 50), (0, 75), (70, 55), (20, 45)):
                cv.ellipse(cx + dx * s, cy - (r - 45) * s * 0.5, r * s * 1.2, r * s * 0.7)
                cv.fill("#FFFFFF", 0.75)
        for h_ in range(14):                              # rooftops far away
            hx = wx - 20 + h_ * 62
            hh = 80 + (h_ * 53) % 110
            c.rectangle(hx, 1110 - hh, 56, hh)
            cv.fill("#8A5C8F", 0.55)
        c.restore()
        c.move_to(wx + 400, 290)
        c.line_to(wx + 400, 1110)
        c.move_to(wx, 700)
        c.line_to(wx + 800, 700)
        cv.stroke("#F7EDE2", 18)
        cv.rrect(wx - 70, 1120, 940, 50, 20)          # sill
        cv.fill("#E9C9AE")
        # potted plant on the sill
        px = wx + 120 + k * 200
        for a in range(7):
            ang = -math.pi / 2 + (a - 3) * 0.33
            c.move_to(px, 1090)
            c.curve_to(px + math.cos(ang) * 80, 1090 + math.sin(ang) * 80, px + math.cos(ang) * 150,
                       1060 + math.sin(ang) * 170, px + math.cos(ang) * 175, 1040 + math.sin(ang) * 200)
            cv.stroke("#3C9A5F", 26)
        cv.rrect(px - 60, 1050, 120, 80, 18)
        cv.fill("#E07A5F")
    for k, sx in enumerate((1900, 3900)):
        # open shelf with jars and a clock above
        cv.ellipse(sx + 250, 420, 110, 110)
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#E07A5F", 16)
        c.move_to(sx + 250, 420)
        c.line_to(sx + 250, 350)
        c.move_to(sx + 250, 420)
        c.line_to(sx + 300, 440)
        cv.stroke("#3D2C4A", 10)
        for row, y in enumerate((760, 1060)):
            cv.rrect(sx - 20, y, 540, 28, 10)
            cv.fill("#C98456")
            for j in range(4):
                jx = sx + 20 + j * 125
                hh = 150 + 40 * ((j + row + k) % 2)
                cv.rrect(jx, y - hh, 100, hh, 24)
                cv.fill(["#FFB4C8", "#FFE08A", "#B8E8FF", "#C9F2A8"][(j + row) % 4], 0.9, keep=True)
                cv.stroke("#FFFFFF", 6, 0.8)
                cv.rrect(jx - 6, y - hh - 24, 112, 30, 10)
                cv.fill("#E07A5F")


def _mid(cv, c):
    """The back of the counter: a chrome toaster, a fruit bowl, a cereal box, jars, a kettle. Light blur."""
    items = []
    x = 350
    k = 0
    while x < MID_W - 300:
        items.append((x, k % 5))
        x += 900 + (k * 173) % 400
        k += 1
    for x, kind in items:
        base = 1330
        cv.shadow(x, base + 10, 260, 30, 0.3)
        if kind == 0:     # toaster (a nod: the toast came from here)
            cv.rrect(x - 230, base - 330, 460, 330, 90)
            c.set_source(cv.rgrad(x - 80, base - 260, 420, "#FFFFFF", "#9AA6B6", 1, 1))
            c.fill_preserve()
            cv.stroke("#6B7688", 8)
            for s in (-1, 1):
                cv.rrect(x + s * 90 - 70, base - 340, 140, 30, 14)
                cv.fill("#3D2C4A")
            cv.rrect(x + 200, base - 200, 60, 30, 14)
            cv.fill("#E07A5F")
            cv.ellipse(x - 120, base - 250, 60, 26)
            cv.fill("#FFFFFF", 0.7)
        elif kind == 1:   # fruit bowl
            for j, (col, r) in enumerate((("#FFB347", 90), ("#FF5E6C", 80), ("#FFE066", 85), ("#9BE15D", 70))):
                cv.ellipse(x - 150 + j * 100, base - 190 - (j % 2) * 40, r, r)
                cv.fill(col, keep=True)
                cv.stroke(mix(col, "#3D2C4A", 0.4), 6)
                cv.ellipse(x - 170 + j * 100, base - 220 - (j % 2) * 40, r * 0.3, r * 0.2)
                cv.fill("#FFFFFF", 0.6)
            c.move_to(x - 280, base - 160)
            c.curve_to(x - 250, base + 20, x + 250, base + 20, x + 280, base - 160)
            c.close_path()
            cv.fill("#5BC0BE", keep=True)
            cv.stroke("#2E7F7D", 8)
        elif kind == 2:   # cereal box
            cv.rrect(x - 170, base - 560, 340, 560, 16)
            c.set_source(cv.rgrad(x - 60, base - 400, 420, "#FFE36E", "#F2B705", 1, 1))
            c.fill_preserve()
            cv.stroke("#B8890F", 8)
            for q in range(7):                                # sunburst behind the mascot
                a = q * TAU / 7
                c.move_to(x, base - 300)
                c.line_to(x + 200 * math.cos(a - 0.2), base - 300 + 200 * math.sin(a - 0.2))
                c.line_to(x + 200 * math.cos(a + 0.2), base - 300 + 200 * math.sin(a + 0.2))
                c.close_path()
                cv.fill("#FFF3B0", 0.7)
            c.save()
            cv.rrect(x - 170, base - 560, 340, 560, 16)
            c.clip()
            cv.ellipse(x + 20, base - 70, 190, 60)            # a bowl of rings
            cv.fill("#FFFFFF", keep=True)
            cv.stroke("#4D7CFE", 6)
            for q in range(9):
                cv.ellipse(x - 120 + q * 30, base - 110 - (q % 3) * 14, 20, 14)
                cv.stroke(["#FF6F59", "#8BE36A", "#FF5E8E"][q % 3], 9)
            c.restore()
            cv.ellipse(x, base - 300, 80, 80)                   # grinning ring mascot
            cv.stroke("#FF6F59", 34)
            for s_ in (-1, 1):
                cv.ellipse(x + s_ * 30, base - 315, 12, 16)
                cv.fill("#1C1326")
            c.arc(x, base - 300, 36, 0.4, math.pi - 0.4)
            cv.stroke("#1C1326", 8)
            cv.rrect(x - 140, base - 530, 280, 100, 24)
            cv.fill("#3D5AFE", keep=True)
            cv.stroke("#FFFFFF", 6)
            for q, col in enumerate(("#FFFFFF", "#FFD23F", "#FFFFFF", "#FF8FAB", "#FFFFFF")):
                cv.ellipse(x - 90 + q * 45, base - 480 + 8 * math.sin(q), 17, 22)   # a playful word of blobs
                cv.fill(col)
        elif kind == 3:   # tall jars of sprinkles
            for j in range(3):
                jx = x - 180 + j * 180
                hh = 300 + 60 * (j % 2)
                cv.rrect(jx - 70, base - hh, 140, hh, 34)
                cv.fill("#EAF9FF", 0.6, keep=True)
                cv.stroke("#FFFFFF", 7)
                for q in range(40):
                    qx = jx - 50 + (q * 37) % 100
                    qy = base - 30 - (q * 53) % (hh - 80)
                    c.move_to(qx, qy)
                    c.line_to(qx + 14, qy + 6)
                    cv.stroke(["#FF5E8E", "#FFD23F", "#4FC3F7", "#8BE36A"][q % 4], 7)
                cv.rrect(jx - 76, base - hh - 30, 152, 40, 14)
                cv.fill("#FF8FAB")
        else:             # kettle
            cv.ellipse(x, base - 180, 220, 200)
            c.set_source(cv.rgrad(x - 80, base - 260, 320, "#FFB4A2", "#E5484D", 1, 1))
            c.fill_preserve()
            cv.stroke("#9E2A2F", 8)
            c.move_to(x + 200, base - 200)
            c.curve_to(x + 320, base - 260, x + 330, base - 320, x + 380, base - 330)
            cv.stroke("#E5484D", 40)
            c.arc(x, base - 360, 140, math.pi, 0)
            cv.stroke("#3D2C4A", 22)
            cv.ellipse(x - 80, base - 250, 70, 40)
            cv.fill("#FFFFFF", 0.6)


def _fg_sprite(kind):
    """Big things right in front of the lens, drawn heavily out of focus."""
    def draw(cv, c):
        if kind == 0:     # salt shaker
            cv.rrect(150, 200, 300, 700, 90)
            cv.fill("#EAF6FF", 0.85, keep=True)
            cv.stroke("#FFFFFF", 14)
            cv.rrect(140, 120, 320, 140, 60)
            cv.fill("#B0BCCB")
        elif kind == 1:   # a glass of orange juice
            cv.rrect(120, 160, 360, 740, 40)
            cv.fill("#FFB347", 0.75, keep=True)
            cv.stroke("#FFFFFF", 16, 0.9)
        else:             # a lemon
            cv.ellipse(300, 600, 260, 200)
            cv.fill("#FFE066", keep=True)
            cv.stroke("#C9A80C", 12)
    return _layer(600, 1000, draw, blur=22)


LAYERS = {}


def layers():
    if not LAYERS:
        LAYERS["far"] = _layer(FAR_W, 1920, _far, blur=7)
        LAYERS["mid"] = _layer(MID_W, 1500, _mid, blur=2.5)
        LAYERS["fg"] = [_fg_sprite(k) for k in range(3)]
    return LAYERS


# ------------------------------------------------------------------ the toast
def toast(cv, x, y, s, t, mouth=0.0, chew=0.0, sour=0.0, rot=0.0, look=(1, 0), squash=1.0, drool=0.0, brows=0.0,
          cheeks_full=0.0, tongue=0.0, dizzy=0.0, smile=0.0):
    """Slice of toast standing on its bottom edge at (x, y). s = height. mouth 0..1 open."""
    c = cv.c
    cv.shadow(x, y + 6, s * 0.5, s * 0.07, 0.35)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(1 / math.sqrt(squash), squash)
    w = s * 0.86
    def outline(inset=0.0):
        k = inset
        c.move_to(-w / 2 + k, -k)
        c.line_to(-w / 2 + k, -s * 0.62)
        c.curve_to(-w / 2 - s * 0.14 + k * 1.3, -s * 0.78, -w * 0.3, -s * 1.02 + k, 0, -s * 0.92 + k)
        c.curve_to(w * 0.3, -s * 1.02 + k, w / 2 + s * 0.14 - k * 1.3, -s * 0.78, w / 2 - k, -s * 0.62)
        c.line_to(w / 2 - k, -k)
        c.close_path()
    outline()
    c.set_source(cv.rgrad(-w * 0.1, -s * 0.5, s * 0.8, "#D9822B", "#8C4A16", 1, 1))
    c.fill_preserve()
    cv.stroke("#5C2E0E", s * 0.02)
    outline(s * 0.065)
    c.set_source(cv.rgrad(-w * 0.15, -s * 0.55, s * 0.6, "#FFE7B0", "#F2B565", 1, 1))
    c.fill_preserve()
    c.save()
    c.clip()
    for q in range(26):                                   # bread pores
        qx = -w * 0.4 + ((q * 97) % 100) / 100 * w * 0.8
        qy = -s * 0.1 - ((q * 61) % 100) / 100 * s * 0.75
        cv.ellipse(qx, qy, s * 0.012 + (q % 3) * s * 0.004, s * 0.009)
        cv.fill("#D79A4E", 0.6)
    c.set_source(cv.rgrad(0, -s * 0.45, s * 0.55, "#FFFFFF", "#FFFFFF", 0.0, 0.0))
    if sour > 0:                                          # going green
        c.set_source(cv.rgrad(0, -s * 0.5, s * 0.7, "#B7F26A", "#6FCB3A", 0.85 * sour, 0.5 * sour))
        c.paint()
    c.restore()
    fy = -s * 0.52
    # cheeks
    for sx_ in (-1, 1):
        cv.ellipse(sx_ * w * 0.3, fy + s * 0.13, s * (0.07 + 0.06 * cheeks_full), s * (0.04 + 0.05 * cheeks_full))
        cv.fill(MINT if cheeks_full > 0.2 else "#FF6F59", 0.55 + 0.3 * cheeks_full)
    # eyes
    for sx_ in (-1, 1):
        ex, ey = sx_ * w * 0.19, fy - s * 0.04
        er = s * 0.085
        if dizzy > 0:
            for k in range(3):
                c.arc(ex, ey, er * (0.3 + 0.3 * k), t * 8 + k, t * 8 + k + 4.5)
                cv.stroke("#3D2C4A", s * 0.014)
            continue
        if sour > 0.5:
            c.move_to(ex - er, ey - er * 0.3 * sx_)
            c.line_to(ex + er * 0.2, ey)
            c.line_to(ex - er, ey + er * 0.4 * -sx_ * -1)
            cv.stroke("#3D2C4A", s * 0.022)
            cv.ellipse(ex + sx_ * er * 0.2, ey + er * 1.4 + (t * 3 % 1) * s * 0.1, s * 0.02, s * 0.03)
            cv.fill("#7FD3FF", 0.9)
            continue
        cv.ellipse(ex, ey, er * 0.85, er)
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#3D2C4A", s * 0.01)
        cv.ellipse(ex + look[0] * er * 0.35, ey + look[1] * er * 0.3, er * 0.52, er * 0.58)
        cv.fill("#1C1326")
        cv.ellipse(ex + look[0] * er * 0.35 - er * 0.18, ey + look[1] * er * 0.3 - er * 0.22, er * 0.17, er * 0.17)
        cv.fill("#FFFFFF")
        bb = brows if brows else 0.55                      # greedy brows by default
        c.move_to(ex - er, ey - er * 1.35 + sx_ * bb * er * 0.5)
        c.line_to(ex + er, ey - er * 1.35 - sx_ * bb * er * 0.5)
        cv.stroke("#5C2E0E", s * 0.025)
    # mouth
    my = fy + s * 0.2
    if chew > 0:
        k = abs(math.sin(t * 18))
        cv.ellipse(0, my, s * 0.12, s * (0.02 + 0.03 * k))
        cv.fill("#5C1A1A")
    elif smile > 0:
        c.move_to(-s * 0.14, my - s * 0.02)
        c.curve_to(-s * 0.06, my + s * 0.08, s * 0.06, my + s * 0.08, s * 0.14, my - s * 0.02)
        cv.stroke("#5C1A1A", s * 0.025)
    elif sour > 0.5:
        c.move_to(-s * 0.13, my)
        for k in range(1, 7):
            c.line_to(-s * 0.13 + k * s * 0.043, my + (s * 0.03 if k % 2 else -s * 0.01))
        cv.stroke("#5C1A1A", s * 0.02)
    else:
        mh = s * (0.03 + 0.24 * mouth)
        mw = s * (0.16 + 0.06 * mouth)
        c.move_to(-mw, my - s * 0.02)
        c.curve_to(-mw, my + mh, mw, my + mh, mw, my - s * 0.02)
        c.close_path()
        cv.fill("#5C1A1A", keep=True)
        c.save()
        c.clip()
        for k in range(5):                               # teeth
            cv.rrect(-mw + k * mw * 0.4 + mw * 0.05, my - s * 0.03, mw * 0.3, s * 0.05, s * 0.012)
            cv.fill("#FFFFFF")
        cv.ellipse(0, my + mh * 0.85, mw * 0.6, mh * 0.35)
        cv.fill("#FF6F7A")
        c.restore()
        if tongue:
            c.move_to(-s * 0.05, my + mh * 0.6)
            c.curve_to(-s * 0.06, my + mh + s * 0.12 * tongue, s * 0.06, my + mh + s * 0.12 * tongue, s * 0.05,
                       my + mh * 0.6)
            cv.fill("#FF6F7A")
        if drool:
            cv.ellipse(mw * 0.6, my + mh * 0.7 + s * 0.06 * drool, s * 0.016, s * 0.03 * (0.5 + drool))
            cv.fill("#DFF4FF", 0.9, keep=True)
            cv.stroke("#9ACDE8", s * 0.006)
    c.restore()


# ------------------------------------------------------------------ story timing
def gap_at(t):
    g = 430 - 120 * ease(span(t, 0.5, 3.3))             # closing in
    g += 240 * eout(span(t, 3.75, 4.3))                   # BONK on the spatula
    g -= 390 * ease(span(t, 4.3, 5.25))                   # furious, lunges
    g += 260 * eout(span(t, 5.35, 5.8))                   # Mint sprints off after the near miss
    g -= 150 * ease(span(t, 6.6, 7.0))                    # it ate the marshmallow: faster
    g -= 80 * ease(span(t, 7.0, T95))
    return g


def mint_state(t):
    """World position, squash, rotation, face and velocity of Mint."""
    x = SPEED * min(t, T95)
    y = GY
    hop = abs(math.sin(t * 9.0))
    sq = 1 + 0.16 * (hop - 0.5)
    y -= 36 * hop
    rot = 0.14 + 0.05 * math.sin(t * 9)
    face = dict(mouth="o", wide=0.7, look=(-0.9, 0), brows=-0.5, open_=0.4, sweat=0.0)
    vel = (SPEED, 0)
    # G1 knife jump
    u = span(t, 2.15, 2.9)
    if 0 < u < 1:
        y = GY - 360 * math.sin(u * math.pi)
        sq = 1.25 if u < 0.3 else (0.9 if u < 0.75 else 1.15)
        rot = -0.3 + u * 0.6
        face = dict(mouth="grin", wide=0.4, look=(1, 0.3), brows=0.3)
        vel = (SPEED, -900 * math.cos(u * math.pi))
    if 2.9 <= t < 3.05:
        sq = 0.65
        y = GY
    # G2 spatula limbo: flatten and slide
    u = span(t, 3.45, 3.95)
    if 0 < u < 1:
        y = GY
        sq = 1 - 0.58 * math.sin(u * math.pi) ** 0.5
        rot = 0.0
        face = dict(mouth="flat", squint=0.6, look=(1, 0))
    if 3.95 <= t < 4.2:
        sq = 1 + 0.35 * math.sin(span(t, 3.95, 4.2) * math.pi)
        y = GY
    # G3 near miss
    if 5.15 < t < 5.6:
        face = dict(mouth="o", wide=1.0, open_=1.0, look=(-1, -0.2), brows=-0.8, sweat=span(t, 5.15, 5.6))
        rot = 0.35
        sq = 1.1
    # G4 marshmallow trampoline
    u = span(t, 6.05, 6.95)
    if 0 < u < 1:
        y = GY - 160 - 520 * math.sin(u * math.pi)
        sq = 1.3 if u < 0.2 else 1.0
        rot = u * TAU                                        # a full flip
        face = dict(mouth="grin", wide=0.6, look=(0, -1))
        vel = (SPEED, -1200 * math.cos(u * math.pi))
    if 5.92 <= t < 6.05:
        y = GY - 160
        sq = 0.6
    # G5 butter slip at 95
    if t >= 7.25:
        u = span(t, 7.25, T95)
        y = GY
        rot = -0.45 * math.sin(u * math.pi) + 0.2 * u
        sq = 1.0
        face = dict(mouth="o", wide=1.0, open_=0.8, look=(-1, 0), brows=-0.6, sweat=1.0)
    return x, y, sq, rot, face, vel


def scene(t):
    L = layers()
    cv = Canvas()
    c = cv.c
    mx, my, msq, mrot, mface, mvel = mint_state(t)
    gap = gap_at(t)
    tx = mx - gap                                          # toast x
    ts = 470
    # after the chomp, where things are
    chomp_t = T95 + 0.22
    caught = t >= chomp_t
    if caught:
        tx = SPEED * T95 - gap_at(T95)
    mr = 128
    if T95 <= t < chomp_t:                                 # sucked into the open mouth
        u = ease(span(t, T95, chomp_t))
        mx = lerp(mx, tx + 20, u)
        my = lerp(GY, GY - ts * 0.3, u)
        mr = lerp(128, 46, u)
        mrot = u * 2.5
    spit_t0, spit_t1 = 9.25, 10.05
    flying = spit_t0 <= t < spit_t1
    landed = t >= spit_t1
    if flying:
        u = span(t, spit_t0, spit_t1)
        mx = lerp(tx + 120, FIN + 90, u)
        my = lerp(GY - 360, GY, u) - 520 * math.sin(u * math.pi)
        mrot = u * TAU * 1.5
        msq = 1.0
        mface = dict(mouth="o", wide=1.0, open_=1.0, look=(1, 0))
        mvel = (1100, -1400 * math.cos(u * math.pi))
    if landed:
        mx = FIN + 90
        w_ = t - spit_t1
        my = GY
        msq = 1 - 0.35 * math.sin(w_ * 18) * math.exp(-w_ * 4)
        mrot = 0.0
        mface = dict(mouth="grin", look=(0, -0.6), wide=0.3)
        mvel = (0, 0)
        if t > 11.35:                                      # the toast is up again: uh-oh, run
            mface = dict(mouth="o", wide=1.0, open_=0.7, look=(-1, 0), brows=-0.5)
            u = t - 11.35
            mx = FIN + 90 + SPEED * 1.1 * max(0.0, u - 0.15)
            hop = abs(math.sin(t * 9.0))
            my = GY - 36 * hop
            msq = 1 + 0.16 * (hop - 0.5)
            mrot = 0.14
            mvel = (SPEED, 0)
    # ---- camera
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    chase = (mx - gap * 0.42 + 40, GY - 400, 1.12)
    close_m = (mx - 40, GY - 190, 1.9)
    if t < 0.85:
        cam = close_m
    elif t < 1.8:
        cam = blend(close_m, chase, (t - 0.85) / 0.95)
    elif t < 5.05:
        cam = chase
    elif t < 5.7:                                          # punch in on the near miss
        k = math.sin(span(t, 5.05, 5.7) * math.pi)
        cam = blend(chase, (mx - 60, GY - 200, 1.6), k * 1.3)
    elif t < T95:
        cam = chase
        if 6.0 < t < 7.0:
            cam = (cam[0], cam[1] - 180 * math.sin(span(t, 6.0, 7.0) * math.pi), cam[2])
    elif t < spit_t0:
        tgt = (tx, GY - 300, 1.75)
        cam = blend((SPEED * T95 - gap_at(T95) * 0.42 + 40, GY - 400, 1.12), tgt, (t - T95) / 0.5)
    elif t < spit_t1:
        cam = blend((tx, GY - 300, 1.75), (mx, my - 120, 0.95), (t - spit_t0) / 0.3)
    elif t < 11.2:
        cam = blend((FIN + 90, GY - 260, 0.95), (FIN + 60, GY - 170, 1.45), (t - spit_t1) / 0.5)
    else:                                                  # swing back to the close-up: the loop
        cam = blend((FIN + 60, GY - 170, 1.45), (mx - 40, GY - 190, 1.9), (t - 11.75) / 0.6)
    shake = 0.0
    for t0, amp in ((2.9, 14), (4.0, 30), (5.3, 34), (chomp_t, 46), (9.27, 30), (spit_t1, 26)):
        if t0 <= t < t0 + 0.35:
            shake = max(shake, amp * (1 - (t - t0) / 0.35))
    roll = 0.03 * math.sin(t * 2.1) + (0.05 * math.sin(span(t, 5.1, 5.6) * math.pi))
    cm = Cam(cam[0], cam[1], cam[2], roll, shake, t)
    # ---- far wall (soft, slow)
    c.save()
    cm.apply(c, 0.25)
    c.set_source_surface(L["far"], -300 + (cm.cx * 0.25) * 0 - 400, -220)
    c.paint()
    c.restore()
    sunbeams(cv, 80, -120, t=t, a=0.2, n=6, spread=0.9)
    # ---- mid counter-back items
    c.save()
    cm.apply(c, 0.6)
    c.set_source_surface(L["mid"], -900, 60)
    c.paint()
    c.restore()
    # ---- the action plane
    c.save()
    cm.apply(c, 1.0)
    # counter: butcher block with a warm sheen
    c.rectangle(cm.cx - 2400, GY, 4800, 1400)
    g = cairo.LinearGradient(0, GY, 0, GY + 700)
    g.add_color_stop_rgba(0, *hexc("#F0B47A"))
    g.add_color_stop_rgba(1, *hexc("#B8683C"))
    c.set_source(g)
    c.fill()
    x0 = math.floor((cm.cx - 2400) / 230) * 230
    for k in range(0, 24):
        bx = x0 + k * 230
        c.move_to(bx, GY)
        c.line_to(bx - 160, GY + 900)
        cv.stroke("#A65A30", 5, 0.45)
        for q in range(3):
            c.move_to(bx + 40 + q * 50, GY + 30 + q * 90)
            c.curve_to(bx + 70 + q * 50, GY + 60 + q * 90, bx + 20 + q * 50, GY + 120 + q * 90, bx + 50 + q * 50,
                       GY + 160 + q * 90)
            cv.stroke("#C97B47", 4, 0.5)
    q0 = int((cm.cx - 2400) // 90)
    for q in range(q0, q0 + 54):
        hsh = (q * 2654435761) % 1000
        sx_, sy_ = q * 90 + hsh % 60, GY + 40 + (hsh * 7) % 420
        if hsh % 3 == 0:
            c.save()
            c.translate(sx_, sy_)
            c.rotate(hsh)
            cv.rrect(-14, -5, 28, 10, 5)
            cv.fill(["#FF5E8E", "#FFD23F", "#4FC3F7", "#8BE36A", "#FFFFFF"][hsh % 5], 0.9)
            c.restore()
        elif hsh % 3 == 1:
            cv.ellipse(sx_, sy_, 9 + hsh % 7, 6 + hsh % 5)
            cv.fill("#E0A060", 0.8)
    c.rectangle(cm.cx - 2400, GY - 4, 4800, 16)
    cv.fill("#FFD6AA")
    c.set_source(cv.rgrad(cm.cx - 300, GY + 80, 900, "#FFF3C4", "#FFF3C4", 0.28, 0.0))
    c.rectangle(cm.cx - 2400, GY, 4800, 600)
    c.fill()
    # props along the track
    def knife(x):
        cv.shadow(x, GY + 4, 230, 14, 0.3)
        cv.rrect(x - 240, GY - 40, 250, 40, 18)
        cv.fill("#3D2C4A")
        c.move_to(x + 10, GY - 40)
        c.line_to(x + 240, GY - 30)
        c.curve_to(x + 270, GY - 22, x + 260, GY, x + 230, GY)
        c.line_to(x + 10, GY)
        c.close_path()
        c.set_source(cv.rgrad(x + 120, GY - 30, 220, "#FFFFFF", "#AEB7C4", 1, 1))
        c.fill_preserve()
        cv.stroke("#6B7688", 4)
        cv.rrect(x + 40, GY - 34, 160, 14, 7)
        cv.fill("#FFE8A8", 0.6)                             # a smear of butter, for the joke later
    def sugar(x):
        cv.shadow(x, GY + 4, 80, 10, 0.25)
        cv.rrect(x - 60, GY - 120, 120, 120, 14)
        c.set_source(cv.rgrad(x - 20, GY - 90, 120, "#FFFFFF", "#DCD6EA", 1, 1))
        c.fill_preserve()
        cv.stroke("#BFB6D6", 5)
    def spatula(x, wob=0.0):
        sugar(x - 200)
        sugar(x + 200)
        c.save()
        c.translate(x, GY - 136)
        c.rotate(wob)
        cv.rrect(-330, -18, 480, 36, 18)
        cv.fill("#FF6F59", keep=True)
        cv.stroke("#B3402F", 5)
        cv.rrect(140, -34, 230, 68, 20)
        cv.fill("#FF8A75", keep=True)
        cv.stroke("#B3402F", 5)
        for q in range(3):
            cv.rrect(170 + q * 64, -18, 34, 36, 12)
            cv.fill("#B3402F", 0.6)
        c.restore()
    def marshmallow(x, bite=0.0):
        if bite >= 1:
            return
        cv.shadow(x, GY + 6, 130, 18, 0.3)
        squ = 1 - 0.35 * math.sin(span(t, 5.92, 6.2) * math.pi)
        c.save()
        c.translate(x, GY)
        c.scale(1, squ)
        cv.rrect(-120, -160, 240, 160, 60)
        c.set_source(cv.rgrad(-30, -120, 200, "#FFFFFF", "#FFD3E2", 1, 1))
        c.fill_preserve()
        cv.stroke("#E8A3BC", 6)
        if bite > 0:
            for q in range(3):
                cv.ellipse(-120 + q * 60, -160, 50, 50 * bite * 2)
                cv.fill("#F0B47A")
        c.restore()
    def butter(x):
        cv.shadow(x, GY + 3, 110, 10, 0.2)
        cv.rrect(x - 100, GY - 26, 200, 30, 10)
        cv.fill("#FFE27A", keep=True)
        cv.stroke("#D9B23A", 4)
        c.move_to(x - 70, GY - 10)
        c.line_to(x + 160, GY - 4)
        cv.stroke("#FFE27A", 10, 0.7)
    knife(SPEED * 2.52)
    spatula(SPEED * 3.7, wob=0.18 * math.sin((t - 4.0) * 30) * math.exp(-max(0, t - 4.0) * 6) if t > 4.0 else 0)
    bite = span(t, 6.15, 6.6)
    marshmallow(SPEED * 5.98, bite)
    butter(SPEED * 7.35)
    # finish: toothpick flag with a paper banner
    fx = FIN
    cv.shadow(fx, GY + 4, 40, 8, 0.3)
    c.rectangle(fx - 8, GY - 620, 16, 620)
    cv.fill("#E8C08A", keep=True)
    cv.stroke("#A07A46", 3)
    wave = math.sin(t * 7)
    for q in range(5):
        for r_ in range(3):
            c.rectangle(fx + 8 + q * 56, GY - 620 + r_ * 56 + wave * q * 4, 56, 56)
            cv.fill("#1C1326" if (q + r_) % 2 == 0 else "#FFFFFF")
    cv.text_world = None
    # the toast
    tmouth = 0.25 + 0.2 * abs(math.sin(t * 7))
    ty = GY - abs(math.sin(t * 8.0)) * 60
    trot = -0.12 + 0.08 * math.sin(t * 8)
    tsq = 1 + 0.08 * math.sin(t * 16)
    tkw = dict(drool=(t * 2) % 1, look=(1, 0.1))
    if 3.95 < t < 4.5:                                     # bonked on the spatula
        tkw = dict(dizzy=1.0)
        trot = -0.5 * eout(span(t, 3.95, 4.15)) + 0.5 * ease(span(t, 4.15, 4.5))
        tmouth = 0.1
    if 4.9 < t < 5.35:                                     # lunge and chomp on air
        u = span(t, 4.9, 5.35)
        tmouth = 1.0 if u < 0.7 else 0.0
        trot = 0.35 * math.sin(u * math.pi)
        ty = GY - 120 * math.sin(u * math.pi)
    if 6.1 < t < 6.65:                                     # eats the marshmallow
        tmouth = 0.9 * abs(math.sin(t * 20))
        tkw = dict(look=(1, 0.2), cheeks_full=0.0)
    if T95 - 0.3 < t < chomp_t:
        u = span(t, T95 - 0.3, chomp_t)
        tmouth = 1.0
        ty = GY - 120 * math.sin(u * math.pi)
        trot = 0.25 * math.sin(u * math.pi)
    toast_kw = dict(mouth=tmouth, rot=trot, squash=tsq, **tkw)
    if caught:
        ty = GY
        u = t - chomp_t
        toast_kw = dict(mouth=0.0, chew=1.0 if u < 0.7 else 0.0, smile=1.0 if 0.7 <= u < 0.95 else 0.0,
                        cheeks_full=1.0 if u < 1.5 else 0.0, sour=ease(span(t, chomp_t + 0.95, chomp_t + 1.3)),
                        rot=0.04 * math.sin(t * 40) if u > 1.0 else 0.0, squash=1 - 0.06 * math.sin(t * 18) if u < 0.7 else 1.0)
        if t >= spit_t0 - 0.12:                            # PTOO
            k = span(t, spit_t0 - 0.12, spit_t0 + 0.25)
            toast_kw = dict(mouth=1.0 - k * 0.6, sour=1.0 - k * 0.3, cheeks_full=0.0, rot=-0.25 * math.sin(k * math.pi),
                            tongue=1.0, squash=1.1)
        if t >= spit_t0 + 0.25:
            lie = ease(span(t, spit_t0 + 0.3, spit_t0 + 0.7)) * (1 - ease(span(t, 10.9, 11.35)))
            toast_kw = dict(mouth=0.3, sour=max(0, 0.7 - (t - spit_t0)), tongue=1.0, rot=-1.45 * lie, dizzy=1.0 if lie > 0.5 else 0.0)
            if t > 11.0:
                toast_kw = dict(mouth=0.35 + 0.3 * abs(math.sin(t * 7)), rot=-1.45 * lie, drool=(t * 2) % 1,
                                look=(1, 0), brows=0.8)
            if t > 11.35:                                  # and it comes for him again
                tx = lerp(tx, mx - 430, ease(span(t, 11.35, 11.8)))
                ty = GY - abs(math.sin(t * 8.0)) * 60
    draw_toast = lambda: toast(cv, tx, ty, ts, t, **toast_kw)
    draw_mint = lambda: jelly2(cv, mx, my, mr, MINT, t, squash=msq, rot=mrot, wob=0.25 + 0.5 * (msq != 1),
                               face=mface, vel=mvel, ground=GY, trail=1.0 if abs(mvel[0]) > 0 else 0.0)
    if not caught or flying or landed:
        if flying:
            draw_toast()
            draw_mint()
        else:
            draw_toast()
            draw_mint()
    else:
        draw_toast()                                       # Mint is inside the toast's cheeks
    # impact bits
    droplets(cv, SPEED * 2.9 + 60, GY, MINT, 2.9, t, n=7, r=16, seed=4)
    droplets(cv, tx + 160, GY - 260, "#F2B565", 4.0, t, n=9, r=14, seed=7)      # crumbs on the bonk
    droplets(cv, tx + 190, GY - 250, "#F2B565", 5.28, t, n=10, r=13, seed=9)    # crumbs on the chomp
    droplets(cv, tx + 150, GY - 250, "#F2B565", chomp_t, t, n=12, r=15, seed=11)
    droplets(cv, tx + 200, GY - 250, MINT, spit_t0, t, n=8, r=15, seed=13)
    droplets(cv, FIN + 90, GY, MINT, spit_t1, t, n=9, r=16, seed=15)
    if landed and t < 11.3:                                # confetti
        for k in range(26):
            a = k * 2.399
            u = t - spit_t1
            px = FIN + 90 + math.cos(a) * (140 + 420 * eout(clamp(u / 0.6)))
            py = GY - 200 + math.sin(a) * 300 * eout(clamp(u / 0.6)) + 260 * u * u
            c.save()
            c.translate(px, py)
            c.rotate(a + u * 9)
            c.rectangle(-14, -7, 28, 14)
            cv.fill(["#FFD23F", "#FF5E8E", "#4FC3F7", "#8BE36A", "#FFFFFF"][k % 5], clamp(1.3 - u))
            c.restore()
    c.restore()
    # ---- foreground, out of focus, fast
    for k, (fx0, kind, yy) in enumerate(((1250, 2, 1520), (3150, 0, 1560), (4880, 1, 1500))):
        sx = (fx0 - cm.cx) * 1.6 + 540 - 300
        if -700 < sx < W + 100:
            c.set_source_surface(L["fg"][kind], sx, yy)
            c.paint_with_alpha(0.92)
    # speed lines on the near miss and the lunge
    if 5.05 < t < 5.6 or 6.0 < t < 6.9 or flying:
        for k in range(14):
            yy = 420 + (k * 137 + int(t * 900)) % 1300
            xx = (k * 311 + int(t * 2400)) % (W + 400) - 200
            c.move_to(xx, yy)
            c.line_to(xx - 260, yy)
            cv.stroke("#FFFFFF", 6, 0.45)
    # warm grade and vignette
    c.set_source(cv.rgrad(200, 300, 1500, "#FFB86B", "#FF7AA2", 0.12, 0.06))
    c.paint()
    vignette(cv, 0.42)
    # ---- HUD (top band only, above every character)
    if t < spit_t1:
        prog = min(95.0, mx / FIN * 100) if t < T95 else 95.0
        if flying:
            prog = 95 + 5 * span(t, spit_t0, spit_t1)
    else:
        prog = 100.0
    bx, by, bw = 120, 300, 840
    cv.rrect(bx - 6, by - 24, bw + 12, 48, 24)
    cv.fill("#1C1326", 0.55)
    cv.rrect(bx, by - 18, bw, 36, 18)
    cv.fill("#FFFFFF", 0.95)
    cv.rrect(bx, by - 18, max(36, bw * prog / 100), 36, 18)
    cv.fill(MINT)
    tp = clamp((mx - gap) / FIN) if not caught else 0.95 - 0.02
    if t > 11.35:
        tp = 0.9
    cv.ellipse(bx + bw * max(0.0, tp if t < T95 else 0.93), by, 26, 26)
    cv.fill("#E8A35A", keep=True)
    cv.stroke("#5C2E0E", 5)
    cv.ellipse(bx + bw * prog / 100, by, 28, 28)
    cv.fill(MINT, keep=True)
    cv.stroke("#1C1326", 5)
    cv.text(f"{int(prog)}", bx + bw + 0, by + 66, 54, anchor="rm")
    if t < T95:
        head, col = "RUN, JELLY, RUN!", "#FFFFFF"
    elif t < chomp_t + 0.9:
        head, col = "CHOMP.", "#FF6F59"
    elif t < spit_t0 - 0.1:
        head, col = "WAIT...", "#FFFFFF"
    elif t < spit_t1:
        head, col = "TOO SOUR!", "#B7F26A"
    elif t < 11.35:
        head, col = "100!", "#FFD23F"
    else:
        head, col = "RUN, JELLY, RUN!", "#FFFFFF"
    pop_ = 1.0
    for tt in (T95, chomp_t + 0.9, spit_t0 - 0.1, spit_t1, 11.35):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    cv.text(head, W / 2, 170, int(104 * pop_) + 1, fill=col)
    if T95 <= t < T95 + 0.5:
        cv.text("95", W / 2, 390, 60, fill="#FF6F59")
    return cv


# ------------------------------------------------------------------ sound
def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    beat = 60 / 160
    mel = [79, 76, 79, 81, 83, 81, 79, 76, 74, 76, 79, 76, 72, 74, 76, 79]
    bass = [43, 43, 48, 48, 45, 45, 50, 47]
    t, k = 0.0, 0
    while t < END:
        quiet = (T95 + 0.1 <= t < 10.05)
        if not quiet:
            up = 2 if (t > 11.35) else 0
            place(buf, tone(note(mel[k % 16] + up), 0.18, "pluck", 0.11), t)
            if k % 2 == 0:
                place(buf, tone(note(bass[(k // 2) % 8] - 12), 0.3, "bass", 0.22), t)
                place(buf, tick(0.09), t + beat / 4)
            if k % 4 == 0:
                place(buf, tone(70, 0.18, "sine", 0.35, f_end=40), t)         # kick
        t += beat / 2
        k += 1
    # Mint's squishy steps and the toast's thuds
    for q in range(int(T95 * 9 / math.pi) + 1):
        place(buf, tone(620, 0.05, "sine", 0.05, f_end=380), q * math.pi / 9)
    for q in range(int(T95 * 8 / math.pi) + 1):
        place(buf, tone(140, 0.08, "sine", 0.12, f_end=90), q * math.pi / 8)
    place(buf, boing(0.32), 2.15)
    place(buf, bonk(0.4), 2.9)
    place(buf, whoosh(0.45, 0.25), 3.4)
    place(buf, bonk(0.7), 3.97)
    for q in range(3):
        place(buf, tone(1600 + q * 300, 0.12, "bell", 0.06), 4.05 + q * 0.12)   # dizzy birds
    place(buf, tone(300, 0.12, "square", 0.08, f_end=120), 5.26)             # chomp on air
    place(buf, whoosh(0.5, 0.3), 5.1)
    place(buf, boing(0.45), 5.95)
    for q in range(4):
        place(buf, tone(500, 0.06, "square", 0.05, f_end=260), 6.15 + q * 0.11)  # munch
    place(buf, whoosh(0.35, 0.3), 7.25)                                      # slip
    place(buf, tone(900, 0.4, "sine", 0.15, f_end=300), 7.3)
    place(buf, whoosh(0.25, 0.3), T95)                                       # slurp
    place(buf, tone(220, 0.2, "square", 0.12, f_end=90), T95 + 0.2)          # CHOMP
    place(buf, bonk(0.6), T95 + 0.22)
    for q in range(6):
        place(buf, tone(420 + 40 * (q % 2), 0.08, "square", 0.05, f_end=300), T95 + 0.3 + q * 0.12)
    place(buf, chord([note(72), note(76), note(79)], 0.35, "bell", 0.05), T95 + 0.85)  # mmm
    place(buf, tone(500, 0.9, "sine", 0.12, f_end=180), T95 + 1.1)           # uh-oh: sour
    place(buf, tone(180, 0.5, "square", 0.05, f_end=200), T95 + 1.3)
    place(buf, pop(0.6), 9.25)                                               # PTOO
    place(buf, whoosh(0.8, 0.3), 9.26)
    place(buf, boing(0.4), 10.02)
    place(buf, chord([note(72), note(76), note(79), note(84)], 1.2, "bell", 0.1), 10.05)
    place(buf, tone(300, 0.3, "sine", 0.15, f_end=600), 11.3)
    save_wav(path, buf)


if __name__ == "__main__":
    out = sys.argv[1]
    t0 = time.time()
    layers()
    print("layers", round(time.time() - t0, 1))
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]:
            scene(float(tt)).image().save(f"{out}_{tt}.png")
        print("stills", round(time.time() - t0, 1))
    else:
        sound(out + ".wav")
        render(scene, END, out + ".mp4", out + ".wav")
        print("render seconds", round(time.time() - t0, 1))
