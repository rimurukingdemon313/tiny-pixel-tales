"""WHERE IS PINKY? A greedy seagull runs a bucket game on the beach. Pinky hides under the middle bucket, the
seagull shuffles faster and faster, 3-2-1, Mint picks... empty. All three are empty. Where is she?
She was the seagull's hat the whole time (watch again: at the second swap his hat flies off and she hops up).
Mint and Pinky take his fries and run."""
import math, sys, time
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageFilter
from kit2 import *

END = 12.2
GY = 1480
MINT, PINK = "#5FE36A", "#FF6FA8"
XS = (300, 540, 780)
META = dict(
    title="Where is Pinky? Only 1% spot it 🐚",
    description="Pinky hides under a bucket. The seagull shuffles. Keep your eyes on the right one... or don't.",
    tags=["jelly", "shell game", "which cup", "puzzle", "seagull", "funny animation", "beach", "shorts"])

# swaps: (start, duration, bucket slot a, bucket slot b)
SWAPS = [(1.25, 0.55, 1, 0), (1.9, 0.5, 0, 2), (2.5, 0.42, 1, 2), (3.0, 0.36, 0, 1), (3.45, 0.3, 2, 0),
         (3.85, 0.27, 1, 2), (4.2, 0.24, 0, 1), (4.5, 0.22, 2, 1), (4.78, 0.2, 0, 2)]
HAT_OFF = 2.55           # the hat flies off and Pinky zips up to take its place


def bucket_positions(t):
    """Slot of each bucket id (0,1,2) at time t, plus its x and lift."""
    order = [0, 1, 2]                                  # order[slot] = bucket id
    pos = {b: (XS[s], 0.0) for s, b in enumerate(order)}
    for (t0, d, a, b) in SWAPS:
        if t < t0:
            break
        ba, bb = order[a], order[b]
        if t < t0 + d:
            u = ease((t - t0) / d)
            xa = lerp(XS[a], XS[b], u)
            xb = lerp(XS[b], XS[a], u)
            pos[ba] = (xa, -90 * math.sin(u * math.pi))
            pos[bb] = (xb, 60 * math.sin(u * math.pi) * 0.2)
            return pos, order
        order[a], order[b] = bb, ba
        pos = {bid: (XS[s], 0.0) for s, bid in enumerate(order)}
    return pos, order


# ------------------------------------------------------------------ the set
def _sky(cv, c):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    for s_, col in ((0, "#46C6D9"), (0.55, "#9FE3E0"), (0.8, "#FFD9B0"), (1, "#FFC48A")):
        g.add_color_stop_rgba(s_, *hexc(col))
    c.set_source(g)
    c.paint()
    cv.ellipse(1700, 820, 170, 170)
    c.set_source(cv.rgrad(1700, 820, 520, "#FFF6C8", "#FFD08A", 1, 0))
    c.paint()
    cv.ellipse(1700, 820, 150, 150)
    cv.fill("#FFF6D6")
    for cx, cy, s in ((300, 300, 1.2), (1100, 220, 0.9), (2300, 340, 1.1), (2900, 200, 0.8)):
        for dx, r in ((-80, 60), (0, 90), (90, 70), (30, 55)):
            cv.ellipse(cx + dx * s, cy - (r - 50) * s * 0.5, r * s * 1.3, r * s * 0.75)
            cv.fill("#FFFFFF", 0.85)
    # island with palms far away
    c.move_to(2300, 1000)
    c.curve_to(2400, 880, 2700, 860, 2850, 1000)
    c.close_path()
    cv.fill("#5FAE8C")
    for px in (2500, 2620):
        c.move_to(px, 990)
        c.curve_to(px + 10, 930, px - 5, 900, px + 15, 860)
        cv.stroke("#7A5A3C", 10)
        for a in range(5):
            ang = -math.pi / 2 + (a - 2) * 0.6
            c.move_to(px + 15, 860)
            c.curve_to(px + 15 + math.cos(ang) * 40, 860 + math.sin(ang) * 40 - 10, px + 15 + math.cos(ang) * 70,
                       860 + math.sin(ang) * 30 + 10, px + 15 + math.cos(ang) * 80, 870 + math.sin(ang) * 20 + 20)
            cv.stroke("#3C8F5F", 12)


def _sea(cv, c):
    g = cairo.LinearGradient(0, 1000, 0, 1320)
    g.add_color_stop_rgba(0, *hexc("#2FB2C9"))
    g.add_color_stop_rgba(1, *hexc("#7FE0D6"))
    c.rectangle(0, 1000, 3400, 900)
    c.set_source(g)
    c.fill()
    for k in range(60):
        x = (k * 173) % 3400
        y = 1020 + (k * 71) % 280
        c.move_to(x, y)
        c.line_to(x + 40 + (k % 3) * 20, y)
        cv.stroke("#FFFFFF", 5, 0.55)
    cv.ellipse(1700, 1040, 260, 26)
    cv.fill("#FFF6C8", 0.5)


FAR = {}


def far():
    if not FAR:
        def draw(cv, c):
            _sky(cv, c)
            _sea(cv, c)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 3400, 1900)
        c = cairo.Context(surf)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        cv = Canvas.__new__(Canvas)
        cv.surf, cv.c, cv.texts = surf, c, []
        draw(cv, c)
        surf.flush()
        buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(1900, surf.get_stride())[:, :3400 * 4]
        img = Image.fromarray(buf.reshape(1900, 3400, 4).copy(), "RGBA").filter(ImageFilter.GaussianBlur(4))
        arr = np.ascontiguousarray(np.asarray(img))
        out = cairo.ImageSurface(cairo.FORMAT_ARGB32, 3400, 1900)
        d = np.frombuffer(out.get_data(), dtype=np.uint8).reshape(1900, out.get_stride())
        d[:, :3400 * 4] = arr.reshape(1900, 3400 * 4)
        out.mark_dirty()
        FAR["s"] = out
    return FAR["s"]


def sand(cv, c, cx):
    c.rectangle(cx - 2000, 1290, 4000, 1600)
    g = cairo.LinearGradient(0, 1300, 0, 2000)
    g.add_color_stop_rgba(0, *hexc("#FFE3B0"))
    g.add_color_stop_rgba(1, *hexc("#E9B777"))
    c.set_source(g)
    c.fill()
    # wet edge and foam
    c.move_to(cx - 2000, 1300)
    for k in range(41):
        x = cx - 2000 + k * 100
        c.line_to(x, 1312 + 10 * math.sin(k * 1.3))
    c.line_to(cx + 2000, 1290)
    c.close_path()
    cv.fill("#FFFFFF", 0.8)
    for k in range(70):
        h = (k * 2654435761) % 1000
        x, y = cx - 1000 + (k * 37 + h) % 2000, 1360 + (h * 7) % 600
        if h % 4 == 0:
            c.save()
            c.translate(x, y)
            c.rotate(h)
            c.move_to(-16, 8)
            for q in range(5):
                a = math.pi + q * math.pi / 4
                c.line_to(math.cos(a) * 16, 8 + math.sin(a) * 16)
            c.close_path()
            cv.fill(["#FFB4A2", "#FFFFFF", "#FFD6E0"][h % 3], keep=True)
            cv.stroke("#E0906E", 3)
            c.restore()
        else:
            cv.ellipse(x, y, 3 + h % 4, 2 + h % 3)
            cv.fill("#D9A25F", 0.6)
    # striped towel under the game, lying flat
    c.save()
    c.move_to(80, GY + 120)
    c.line_to(1000, GY + 120)
    c.line_to(920, GY - 40)
    c.line_to(160, GY - 40)
    c.close_path()
    c.clip()
    for k in range(12):
        c.move_to(160 + k * 63.3, GY - 40)
        c.line_to(160 + (k + 1) * 63.3, GY - 40)
        c.line_to(80 + (k + 1) * 76.7, GY + 120)
        c.line_to(80 + k * 76.7, GY + 120)
        c.close_path()
        cv.fill("#FF6F59" if k % 2 == 0 else "#FFF6E0")
    c.restore()
    c.move_to(80, GY + 120)
    c.line_to(1000, GY + 120)
    cv.stroke("#C9503E", 6, 0.6)


def bucket(cv, x, y, col, t, lift=0.0, label=None):
    c = cv.c
    cv.shadow(x, GY + 6, 110 - lift * 0.2, 16, 0.3 * (1 - min(1, lift / 300)))
    c.save()
    c.translate(x, y)
    c.move_to(-95, 0)
    c.line_to(-75, -200)
    c.line_to(75, -200)
    c.line_to(95, 0)
    c.close_path()
    c.set_source(cv.rgrad(-30, -120, 200, mix(col, "#FFFFFF", 0.45), col, 1, 1))
    c.fill_preserve()
    cv.stroke(mix(col, "#1C1326", 0.45), 6)
    cv.ellipse(0, -200, 75, 16)
    cv.fill(mix(col, "#1C1326", 0.25), keep=True)
    cv.stroke(mix(col, "#1C1326", 0.45), 5)
    c.rectangle(-93, -34, 186, 18)
    cv.fill("#FFFFFF", 0.5)
    cv.ellipse(-45, -140, 14, 40)
    cv.fill("#FFFFFF", 0.45)
    c.arc(0, -200, 70, math.pi, 0)
    cv.stroke("#5C4B6A", 6)
    c.restore()
    if label:
        cv.ellipse(x, y - 110, 38, 38)
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#1C1326", 5)


def seagull(cv, x, y, s, t, beak=0.0, wing=0.0, look=(0, 0.3), brows=0.6, hat=True, hat_fly=0.0, shock=0.0,
            laugh=0.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    cv.shadow(0, 10, 170, 20, 0.3)
    for sx_ in (-1, 1):                                 # legs
        c.move_to(sx_ * 45, -70)
        c.line_to(sx_ * 50, 0)
        cv.stroke("#FF9F43", 14)
        c.move_to(sx_ * 50 - 30, 4)
        c.line_to(sx_ * 50 + 30, 4)
        cv.stroke("#FF9F43", 12)
    bob = 6 * math.sin(t * 10) + 20 * laugh * abs(math.sin(t * 24))
    c.translate(0, -bob)
    cv.ellipse(0, -200, 150, 160)                         # body
    c.set_source(cv.rgrad(-40, -260, 220, "#FFFFFF", "#DDE4EE", 1, 1))
    c.fill_preserve()
    cv.stroke("#7E8AA0", 6)
    for sx_ in (-1, 1):                                   # wings (shuffle arms)
        c.save()
        c.translate(sx_ * 130, -220)
        c.rotate(sx_ * (0.3 + wing))
        cv.ellipse(sx_ * 40, 40, 60, 120)
        c.set_source(cv.rgrad(0, 0, 140, "#B7C2D3", "#6F7D95", 1, 1))
        c.fill_preserve()
        cv.stroke("#4F5B70", 5)
        for q in range(3):
            c.move_to(sx_ * (20 + q * 14), 120)
            c.line_to(sx_ * (30 + q * 14), 160)
            cv.stroke("#4F5B70", 10)
        c.restore()
    cv.ellipse(0, -390, 120, 110)                         # head
    c.set_source(cv.rgrad(-30, -430, 150, "#FFFFFF", "#E3E8F0", 1, 1))
    c.fill_preserve()
    cv.stroke("#7E8AA0", 6)
    for sx_ in (-1, 1):
        ex, ey = sx_ * 48, -410
        er = 30 + 10 * shock
        cv.ellipse(ex, ey, er, er * 1.1)
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#1C1326", 4)
        cv.ellipse(ex + look[0] * 10, ey + look[1] * 10, er * 0.5, er * 0.55)
        cv.fill("#1C1326")
        cv.ellipse(ex + look[0] * 10 - 6, ey + look[1] * 10 - 8, 6, 6)
        cv.fill("#FFFFFF")
        b = brows - 1.2 * shock
        c.move_to(ex - 32, ey - 48 + sx_ * b * 14)
        c.line_to(ex + 32, ey - 48 - sx_ * b * 14)
        cv.stroke("#3D4A5E", 10)
    # beak: upper and lower, opens
    c.move_to(-50, -350)
    c.curve_to(-20, -375, 60, -370, 110, -340 - 10 * beak)
    c.line_to(-40, -330)
    c.close_path()
    cv.fill("#FFC542", keep=True)
    cv.stroke("#C98F12", 5)
    c.move_to(-40, -328)
    c.line_to(100, -325 + 60 * beak)
    c.curve_to(50, -300 + 40 * beak, -20, -305, -40, -328)
    cv.fill("#FFB020", keep=True)
    cv.stroke("#C98F12", 5)
    cv.ellipse(95, -335 + 25 * beak, 10, 10)
    cv.fill("#FF5E5E")
    if hat or hat_fly > 0:                                # blue sailor hat, flies off at HAT_OFF
        c.save()
        k = hat_fly
        c.translate(-20 + 300 * k, -480 - 500 * k + 900 * k * k)
        c.rotate(-0.15 + 6 * k)
        cv.rrect(-95, -40, 190, 60, 20)
        cv.fill("#FFFFFF", keep=True)
        cv.stroke("#3D5AFE", 6)
        cv.rrect(-80, -90, 160, 60, 24)
        cv.fill("#3D5AFE", keep=True)
        cv.stroke("#1E3AB8", 5)
        c.restore()
    c.restore()


def fries(cv, x, y, s, n_left=1.0):
    c = cv.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for q in range(int(7 * n_left)):
        c.save()
        c.translate(-45 + q * 15, -150)
        c.rotate(-0.25 + q * 0.08)
        cv.rrect(-9, -80, 18, 120, 6)
        cv.fill("#FFD23F", keep=True)
        cv.stroke("#D9A20F", 3)
        c.restore()
    c.move_to(-70, -160)
    c.line_to(70, -160)
    c.line_to(50, 0)
    c.line_to(-50, 0)
    c.close_path()
    cv.fill("#E5484D", keep=True)
    cv.stroke("#9E2A2F", 5)
    for q in range(3):
        c.rectangle(-55 + q * 40, -160, 18, 160)
        cv.fill("#FFFFFF", 0.35)
    c.restore()


# ------------------------------------------------------------------ the story
def scene(t):
    cv = Canvas()
    c = cv.c
    pos, order = bucket_positions(t)
    # camera
    wide = (540, GY - 430, 1.12)
    low = (540, GY - 330, 1.3)
    head = (520, GY - 600, 1.75)
    def blend(a, b, u):
        u = ease(clamp(u))
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    tight = (540, GY + 40, 1.85)                      # the seagull's head is out of frame here
    if t < 1.0:
        cam = (540, GY - 330, 1.3)
    elif t < 1.35:
        cam = blend((540, GY - 330, 1.3), tight, (t - 1.0) / 0.35)
    elif t < 9.05:
        cam = tight
    elif t < 10.3:
        cam = blend(tight, head, (t - 9.05) / 0.3)
    else:
        cam = blend(head, (620 + 330 * max(0.0, t - 11.0), GY - 400, 1.1), (t - 10.3) / 0.5)
    shake = 0.0
    for t0, amp in ((7.55, 18), (8.35, 16), (8.6, 16), (9.1, 26)):
        if t0 <= t < t0 + 0.3:
            shake = max(shake, amp * (1 - (t - t0) / 0.3))
    cm = Cam(cam[0], cam[1], cam[2], 0.02 * math.sin(t * 1.7), shake, t)
    # far: sky and sea
    c.save()
    cm.apply(c, 0.3)
    c.set_source_surface(far(), -1100, 0)
    c.paint()
    c.restore()
    sunbeams(cv, 1000, 300, col="#FFF3D0", a=0.12, n=5, spread=1.2, t=t)
    # action plane
    c.save()
    cm.apply(c, 1.0)
    sand(cv, c, cm.cx)
    # the seagull stands behind the towel
    sgx, sgy = 540, GY - 60
    beak = 0.0
    wing = 0.0
    laugh = 0.0
    shock = 0.0
    look = (0, 0.6)
    if 1.2 < t < 5.0:
        wing = 0.5 + 0.4 * math.sin(t * 22)
        look = (math.sin(t * 9) * 0.8, 0.8)
    if 5.2 < t < 7.4:
        beak = 0.35
        look = (-0.6, 0.5)
    if 8.3 < t < 9.6:
        laugh = 1.0
        beak = 0.7 + 0.3 * math.sin(t * 24)
        wing = 0.9
        look = (0, -0.2)
    if 10.2 < t < 11.0:
        shock = 1.0
        beak = 1.0
        look = (0, -1)
    if t >= 11.0:                                          # fries gone: angry chase
        shock = 0.3
        beak = 0.8 * abs(math.sin(t * 20))
        sgx = 540 + 400 * ease(span(t, 11.1, 12.2))
    hat_on = t < HAT_OFF
    hat_fly = span(t, HAT_OFF, HAT_OFF + 0.6) if HAT_OFF <= t < HAT_OFF + 0.6 else 0.0
    seagull(cv, sgx, sgy - 80, 1.0, t, beak=beak, wing=wing, look=look, hat=hat_on, hat_fly=hat_fly, shock=shock,
            laugh=laugh)
    # Pinky: hides under the middle bucket, zips up to the head at HAT_OFF, sits as a hat
    head_x, head_y = sgx - 20, sgy - 80 - 470 - (6 * math.sin(t * 10) + 20 * laugh * abs(math.sin(t * 24)))
    pk = None
    if t < 1.0:
        u = span(t, 0.35, 0.95)
        pk = dict(x=XS[1], y=GY - 20, r=92, squash=1 + 0.2 * math.sin(t * 14) * (1 - u),
                  face=dict(mouth="grin", look=(0.5, -0.3)), wob=0.4)
    elif HAT_OFF - 0.05 <= t < HAT_OFF + 0.35:             # the sneaky zip (a pink blur)
        u = ease(span(t, HAT_OFF - 0.05, HAT_OFF + 0.35))
        bx = pos[1][0]
        pk = dict(x=lerp(bx, head_x, u), y=lerp(GY - 30, head_y, u) - 200 * math.sin(u * math.pi), r=70,
                  squash=1.2, face=dict(mouth="grin", squint=1.0), wob=0.5, vel=(900, -900), trail=1.0)
    elif t >= HAT_OFF + 0.35 and t < 10.4:                 # sitting as the hat, very still
        wink = 9.5 < t < 9.9
        pk = dict(x=head_x, y=head_y, r=70, squash=0.86,
                  face=dict(mouth="smile" if t < 9.2 else "grin", blink=False, squint=1.0 if wink else 0.0,
                            look=(0.3, 0.6) if t < 9.2 else (0.8, 0.5)), wob=0.1)
    elif t >= 10.4:                                        # jumps down, grabs the fries, runs with Mint
        u = span(t, 10.4, 10.9)
        px = lerp(head_x, 760, ease(u)) + 360 * max(0, t - 11.0)
        py = lerp(head_y, GY, u) - 260 * math.sin(u * math.pi)
        pk = dict(x=px, y=py, r=88, squash=1.0, face=dict(mouth="grin", look=(1, 0)), wob=0.4,
                  rot=u * TAU if u < 1 else 0.0)
    # buckets (Pinky under bucket id 1 for t < 1; the bucket comes down at 0.55)
    for bid in (0, 1, 2):
        bx, lift = pos[bid]
        by = GY + lift
        if bid == 1 and t < 1.0:
            by = GY - 150 * (1 - ease(span(t, 0.55, 0.95)))
        # reveal lifts
        if bid == order[1] and 7.5 <= t:
            by = GY - 1500 * span(t, 7.5, 7.85) ** 1.6
        if bid == order[0] and 8.3 <= t:
            by = GY - 1500 * span(t, 8.3, 8.6) ** 1.6
        if bid == order[2] and 8.55 <= t:
            by = GY - 1500 * span(t, 8.55, 8.85) ** 1.6
        if t >= 10.4:
            by = lerp(GY - 1500, GY, eout(span(t, 10.4, 10.75)))
        col = ("#4FC3F7", "#FFD23F", "#8BE36A")[bid]
        if pk is not None and t < 1.0 and bid == 1:
            jelly2(cv, pk["x"], pk["y"], pk["r"], PINK, t, squash=pk["squash"], wob=pk["wob"], face=pk["face"],
                   ground=GY)
        bucket(cv, bx, by, col, t, lift=GY - by)
    if 5.2 <= t < 7.45:                                    # 1-2-3 labels on the buckets
        for s_, bx in enumerate(XS):
            k = back(span(t, 5.25 + s_ * 0.08, 5.45 + s_ * 0.08))
            if k > 0:
                cv.ellipse(bx, GY - 110, 44 * k, 44 * k)
                cv.fill("#FFFFFF", keep=True)
                cv.stroke("#1C1326", 6)
    # fries cone beside the seagull
    fries_x = 900
    if t < 10.75:
        fries(cv, fries_x, GY - 10, 0.9)
    # Mint: watches from the left, thinks, points at the middle, then runs off with the fries
    mx, my = 150, GY + 150
    mface = dict(mouth="smile", look=(1, -0.2))
    mrot, msq = 0.0, 1.0
    if 1.2 < t < 5.0:
        mface = dict(mouth="o", wide=0.6, open_=0.3, look=(math.sin(t * 9) * 0.9, -0.1))
    if 5.2 < t < 7.45:
        mface = dict(mouth="flat", look=(0.8, -0.6), squint=0.3, brows=0.4)
        msq = 1 + 0.05 * math.sin(t * 6)
    if 7.2 < t < 7.6:
        mx = lerp(150, 330, ease(span(t, 7.2, 7.5)))
        my = lerp(GY + 150, GY + 130, ease(span(t, 7.2, 7.5)))
    if 7.5 <= t:
        mx, my = 330, GY + 130
        mface = dict(mouth="o", wide=1.0, open_=0.6, look=(0.6, -0.5), brows=-0.6)
    if 9.1 <= t < 10.4:
        mface = dict(mouth="o", wide=1.0, open_=1.0, look=(0.5, -1.0), brows=-0.6)
    if t >= 10.75:
        mface = dict(mouth="grin", look=(1, 0))
        mx = 330 + 300 * ease(span(t, 10.75, 11.2)) + 360 * max(0, t - 11.2)
    hop = abs(math.sin(t * 9)) if t >= 10.75 else 0.0
    jelly2(cv, mx, my - 30 * hop, 120, MINT, t, squash=msq, rot=mrot, wob=0.25, face=mface, ground=my)
    if t >= 10.75:                                         # Mint carries the fries
        fries(cv, mx + 30, my - 230 - 30 * hop, 0.55, 1.0)
    if pk is not None and not (t < 1.0):
        jelly2(cv, pk["x"], pk["y"], pk["r"], PINK, t, squash=pk["squash"], wob=pk["wob"], face=pk["face"],
               rot=pk.get("rot", 0.0), vel=pk.get("vel", (0, 0)), trail=pk.get("trail", 0.0),
               ground=GY if t >= 10.4 else None)
    # question marks over the empty buckets
    if 7.75 <= t < 9.05:
        for q, (tt, s_) in enumerate(((7.75, 1), (8.5, 0), (8.75, 2))):
            if t >= tt:
                k = back(span(t, tt, tt + 0.2))
                cv.text("?", XS[s_], GY - 380, int(120 * k) + 1, fill="#FFD23F")
    c.restore()
    # foreground: blurred palm leaves at the top corners and a beach ball low on the right
    for sx_ in (-1, 1):
        c.save()
        c.translate(540 + sx_ * 640, -120)
        c.rotate(sx_ * -0.5 + 0.05 * math.sin(t * 1.3 + sx_))
        for a in range(6):
            c.move_to(0, 0)
            c.curve_to(sx_ * -120, 180 + a * 40, sx_ * -60, 380 + a * 50, sx_ * -(40 + a * 60), 520 + a * 20)
            cv.stroke("#2E8B57", 60, 0.75)
        c.restore()
    vignette(cv, 0.35)
    # HUD
    if t < 5.2:
        head_t, col = "WHERE IS PINKY?", "#FFFFFF"
    elif t < 7.45:
        n = 3 - int((t - 5.2) / 0.75)
        head_t, col = f"PICK ONE... {max(1, n)}", "#FFD23F"
    elif t < 9.1:
        head_t, col = "EMPTY?!", "#FF6F59"
    elif t < 10.4:
        head_t, col = "SHE WAS THE HAT", "#FF8FC0"
    else:
        head_t, col = "RUN!", "#FFFFFF"
    pop_ = 1.0
    for tt in (5.2, 5.95, 6.7, 7.45, 9.1, 10.4):
        if tt <= t < tt + 0.2:
            pop_ = 0.55 + 0.45 * back(span(t, tt, tt + 0.2))
    low_hud = 1.2 < t < 9.05                               # the seagull's face fills the top then
    cv.text(head_t, W / 2, 1690 if low_hud else 190, int(100 * pop_) + 1, fill=col)
    if 1.2 < t < 5.0:                                      # swap counter: it builds up
        done = sum(1 for (t0, d, a, b) in SWAPS if t >= t0 + d)
        cv.text(f"SWAPS: {done}", W / 2, 1805, 56, fill="#FFFFFF")
    # numbers on the buckets, drawn with the text layer (in screen space via the camera)
    if 5.2 <= t < 7.45:
        for s_, bx in enumerate(XS):
            k = back(span(t, 5.25 + s_ * 0.08, 5.45 + s_ * 0.08))
            if k > 0:
                zx = W / 2 + (bx - cm.cx) * cm.z + cm.sx
                zy = H * 0.55 + (GY - 110 - cm.cy) * cm.z + cm.sy
                cv.text(str(s_ + 1), zx, zy, int(70 * k * cm.z) + 1, fill="#1C1326", stroke="#FFFFFF", sw=4)
    return cv


# ------------------------------------------------------------------ sound
def sound(path):
    n = int((END + 0.5) * SR)
    buf = np.zeros(n)
    # waves under everything
    wav = noise(n, smooth=400, seed=3) * (0.5 + 0.5 * np.sin(np.arange(n) / SR * 0.9)) * 0.08
    buf += wav
    bpm = 118
    e = 60 / bpm / 2
    mel = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 83, 79, 76, 74]
    t, k = 0.0, 0
    while t < END:
        quiet = 7.45 <= t < 7.8 or 9.0 <= t < 9.45
        speed = 1.0 if t < 1.2 else (1.0 - 0.35 * span(t, 1.2, 5.0) if t < 5.2 else 1.0)
        if not quiet:
            place(buf, tone(note(mel[k % 16] + (0 if t < 9.45 else 5)), 0.22, "mallet", 0.1), t)
            if k % 2 == 0:
                place(buf, tone(note([48, 53, 55, 48][(k // 4) % 4] - 12), 0.3, "bass", 0.2), t)
                place(buf, tick(0.07), t + e / 2)
        t += e * speed
        k += 1
    place(buf, boing(0.3), 0.4)
    place(buf, bonk(0.35), 0.95)
    for (t0, d, a, b) in SWAPS:
        place(buf, whoosh(d, 0.22), t0)
        place(buf, tone(700, 0.05, "square", 0.04), t0 + d)
    place(buf, tone(1400, 0.2, "sine", 0.08, f_end=2400), HAT_OFF)       # the sneaky zip, easy to miss
    for q in range(3):
        place(buf, tick(0.25), 5.2 + q * 0.75)
        place(buf, tone(880, 0.12, "bell", 0.08), 5.2 + q * 0.75)
    place(buf, pop(0.4), 7.5)
    place(buf, tone(400, 0.4, "sine", 0.15, f_end=250), 7.75)
    place(buf, pop(0.35), 8.3)
    place(buf, pop(0.35), 8.55)
    for q in range(5):                                                   # seagull laugh
        place(buf, tone(900 - q * 60, 0.1, "square", 0.06, f_end=700 - q * 60), 8.5 + q * 0.14)
    place(buf, chord([note(79), note(83), note(86)], 0.5, "bell", 0.1), 9.1)
    place(buf, tone(1800, 0.15, "bell", 0.1), 9.6)                       # wink
    place(buf, tone(500, 0.5, "square", 0.06, f_end=1100), 10.2)         # seagull shriek
    place(buf, boing(0.35), 10.85)
    save_wav(path, buf)


if __name__ == "__main__":
    out = sys.argv[1]
    t0 = time.time()
    far()
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]:
            scene(float(tt)).image().save(f"{out}_{tt}.png")
        print("stills", round(time.time() - t0, 1))
    else:
        sound(out + ".wav")
        render(scene, END, out + ".mp4", out + ".wav")
        print("render seconds", round(time.time() - t0, 1))
