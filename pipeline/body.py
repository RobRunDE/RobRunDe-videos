"""Figuren für 'Stimmt das?': Mensch mit Röntgen-Ansicht und Verdauungsweg.
Lokale Koordinaten: Kopfmitte (0,-560), Schultern y=-330, Bauch bis y=700. Skalierung s über person(..., s=)."""
import math, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, clamp, ease_in_out, text, INK, WHITE, GUM, GUM_D

SKIN = {"a": ("#f6c9a4", "#e3a882"), "b": ("#d9a074", "#b97f55"), "c": ("#8d5a3b", "#6e4129")}
OUT = "#1b1f3a"

def _chaikin(pts, it=3):
    for _ in range(it):
        q = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            q += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        q.append(pts[-1]); pts = q
    return pts

# ---------- Verdauungsweg ----------
ESO = _chaikin([(0, -505), (0, -470), (0, -300), (0, -170), (30, -95), (75, -55)])
STOM_C = (105, 15)
DUO = _chaikin([(5, 80), (-40, 120), (-110, 150), (-150, 190)])
SI = []
for r, y in enumerate((190, 252, 314, 376)):
    xs = (-150, 150) if r % 2 == 0 else (150, -150)
    SI += [(xs[0], y), (xs[1], y)]
SI = _chaikin(SI, 4)
COLON = _chaikin([(-150, 376), (-200, 420), (-205, 300), (-205, 150), (0, 140), (205, 150), (205, 330), (200, 470),
                  (110, 520), (20, 545), (0, 600), (0, 660)], 3)

def _route():
    pts = ESO + [(75, -55), (110, -10), STOM_C, (60, 60), (5, 80)] + DUO + SI + COLON
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    return pts, cum
ROUTE, CUM = _route()
def _len_at(pt):
    best = min(range(len(ROUTE)), key=lambda i: (ROUTE[i][0] - pt[0]) ** 2 + (ROUTE[i][1] - pt[1]) ** 2)
    return CUM[best] / CUM[-1]
K_STOMACH = _len_at(STOM_C)        # Anteil des Wegs bis Magenmitte
K_SI = _len_at(SI[0])
K_COLON = _len_at(COLON[0])

def route_pos(k):
    k = clamp(k); L = k * CUM[-1]
    for i in range(1, len(CUM)):
        if CUM[i] >= L:
            f = (L - CUM[i - 1]) / max(1e-6, CUM[i] - CUM[i - 1])
            (x0, y0), (x1, y1) = ROUTE[i - 1], ROUTE[i]
            return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
    return ROUTE[-1]

def _tube(c, pts, w, col, edge, hi=None):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; stroke(c, edge, w + 10)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; stroke(c, col, w)
    if hi:
        c.save(); c.translate(-w * 0.18, -w * 0.18)
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; stroke(c, hi, w * 0.28); c.restore()

def stomach_shape(c):
    c.save(); c.translate(*STOM_C); c.rotate(-0.38); c.scale(1, 0.66); c.arc(0, 0, 135, 0, 2 * math.pi); c.restore()

def organs(c, t, glow_colon=0.0, stomach_hi=0.0, gut_hi=0.0):
    # Dickdarm
    _tube(c, COLON, 54, "#f19c86", "#a8453a", (1, 1, 1, .25))
    for i in range(8, len(COLON) - 10, 9):  # Haustren-Ringe
        (x0, y0), (x1, y1) = COLON[i - 1], COLON[i + 1]
        a = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
        x, y = COLON[i]
        c.move_to(x - 24 * math.cos(a), y - 24 * math.sin(a)); c.line_to(x + 24 * math.cos(a), y + 24 * math.sin(a))
        stroke(c, (0.66, 0.27, 0.23, .55), 4)
    if glow_colon > 0:
        c.move_to(*COLON[0]); [c.line_to(*p) for p in COLON[1:]]; stroke(c, (1, .2, .2, .35 * glow_colon), 90)
    # Dünndarm
    _tube(c, DUO, 34, "#ffb8a6", "#c8665a")
    _tube(c, SI, 38, "#ffc2b0", "#c8665a", (1, 1, 1, .35))
    if gut_hi > 0:
        c.move_to(*SI[0]); [c.line_to(*p) for p in SI[1:]]; stroke(c, (1, 1, .6, .28 * gut_hi), 60)
    # Speiseröhre
    _tube(c, ESO, 30, "#ffadc4", "#c2185b", (1, 1, 1, .35))
    # Magen
    stomach_shape(c)
    g = cairo.RadialGradient(STOM_C[0] - 40, STOM_C[1] - 40, 10, STOM_C[0], STOM_C[1], 150)
    g.add_color_stop_rgba(0, *hexc("#ffd3e0")); g.add_color_stop_rgba(1, *hexc("#ff7fa6"))
    c.set_source(g); c.fill_preserve(); stroke(c, "#c2185b", 8)
    c.save(); c.translate(STOM_C[0] - 10, STOM_C[1] + 5); c.rotate(-0.38)
    for k in range(3):
        c.move_to(-80 + k * 15, -18 + k * 22); c.curve_to(-30, -35 + k * 22, 30, -5 + k * 22, 80 - k * 15, -20 + k * 22)
        stroke(c, (0.76, 0.1, 0.36, .25), 5)
    c.restore()
    if stomach_hi > 0:
        stomach_shape(c); fill(c, (1, 1, .7, .25 * stomach_hi))

# ---------- Kopf ----------
def head(c, t, kind="man", mood="happy", mouth=0.0, skin="a", look=(0, 0)):
    sk, skd = SKIN[skin]
    r = 150
    hair = {"man": "#3a2414", "woman": "#7a3b1d", "kid": "#5a3518"}[kind]
    if kind == "woman":  # Dutt
        c.arc(0, -r * 1.05, r * 0.42, 0, 2 * math.pi); fill_keep(c, hair); stroke(c, OUT, 8)
    for sx in (-1, 1):  # Ohren
        c.arc(sx * r * 0.98, 10, r * 0.2, 0, 2 * math.pi); fill_keep(c, sk); stroke(c, OUT, 8)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, sk); stroke(c, OUT, 9)
    # Haare
    c.save(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip()
    if kind == "woman":
        c.move_to(-r * 1.1, -r * 0.05); c.curve_to(-r * 0.9, -r * 1.3, r * 0.9, -r * 1.3, r * 1.1, -r * 0.05)
        c.curve_to(r * 0.6, -r * 0.55, -r * 0.1, -r * 0.65, -r * 1.1, -r * 0.05)
    else:
        c.move_to(-r * 1.1, -r * 0.1); c.curve_to(-r * 1.0, -r * 1.35, r * 1.0, -r * 1.35, r * 1.1, -r * 0.1)
        c.line_to(r * 0.9, -r * 0.35); c.curve_to(r * 0.4, -r * 0.62, -r * 0.2, -r * 0.4, -r * 0.55, -r * 0.62)
        c.curve_to(-r * 0.7, -r * 0.4, -r * 0.9, -r * 0.35, -r * 1.1, -r * 0.1)
    fill(c, hair); c.restore()
    c.arc(0, 0, r, math.pi * 1.0, math.pi * 2.0); stroke(c, OUT, 9)
    # Augen
    bl = 0.12 if (t % 3.3) < 0.12 else 1.0
    big = 1.25 if mood == "shock" else 1.0
    for sx in (-1, 1):
        c.save(); c.translate(sx * r * 0.36, -r * 0.02); c.scale(1, bl)
        c.arc(0, 0, r * 0.2 * big, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, OUT, 6)
        c.arc(look[0] * r * .07, look[1] * r * .07, r * 0.1, 0, 2 * math.pi); fill(c, INK)
        c.arc(look[0] * r * .07 + r * .04, look[1] * r * .07 - r * .04, r * 0.035, 0, 2 * math.pi); fill(c, WHITE)
        c.restore()
        # Brauen
        lift = {"shock": -0.14, "worried": -0.06, "serious": 0.04}.get(mood, 0)
        inner = {"worried": -0.1, "serious": 0.06}.get(mood, 0)
        c.move_to(sx * r * 0.55, -r * (0.33 - lift)); c.line_to(sx * r * 0.18, -r * (0.33 - lift - inner))
        c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, hair, 12)
    c.arc(-r * .6, r * .32, r * .14, 0, 2 * math.pi); fill(c, (1, .45, .45, .35))
    c.arc(r * .6, r * .32, r * .14, 0, 2 * math.pi); fill(c, (1, .45, .45, .35))
    c.move_to(-r * .05, r * .12); c.curve_to(-r * .02, r * .22, r * .08, r * .22, r * .1, r * .16); stroke(c, skd, 6)
    # Mund
    my = r * 0.5
    if mouth > 0.05 or mood == "shock":
        m = max(mouth, 0.55 if mood == "shock" else 0)
        c.save(); c.translate(0, my); c.scale(1, 0.4 + 0.9 * m)
        c.arc(0, 0, r * 0.2, 0, 2 * math.pi); c.restore(); fill_keep(c, "#6b1222"); stroke(c, OUT, 6)
        c.save(); c.translate(0, my + r * 0.12 * m); c.scale(1, 0.5); c.arc(0, 0, r * 0.12, 0, 2 * math.pi); c.restore(); fill(c, "#ff6b81")
    elif mood in ("worried", "serious"):
        c.move_to(-r * .18, my + r * .06); c.curve_to(-r * .05, my - r * .04, r * .05, my - r * .04, r * .18, my + r * .06); stroke(c, OUT, 7)
    else:
        c.arc(0, my - r * .14, r * .26, 0.2 * math.pi, 0.8 * math.pi); stroke(c, OUT, 7)

# ---------- Ganzer Mensch ----------
def person(c, x, y, s, t, kind="man", mood="happy", mouth=0.0, xray=0.0, shirt=("#2bb3a3", "#1d7f74"), skin="a",
           look=(0, 0), organ_kw=None, gums=(), hand_up=0.0, arms=True):
    """gums: Liste (k, face, r) – Kaugummi-Positionen auf dem Verdauungsweg (k 0..1)."""
    from anim import gum_ball
    c.save(); c.translate(x, y); c.scale(s, s)
    breathe = 1 + 0.012 * math.sin(t * 2.2)
    sk, skd = SKIN[skin]
    # Körper
    c.save(); c.translate(0, -330); c.scale(breathe, 1); c.translate(0, 330)
    c.move_to(-300, 760); c.line_to(-305, -200); c.curve_to(-305, -300, -230, -340, -120, -345)
    c.line_to(120, -345); c.curve_to(230, -340, 305, -300, 305, -200); c.line_to(300, 760); c.close_path()
    g = cairo.LinearGradient(0, -345, 0, 700); g.add_color_stop_rgba(0, *hexc(shirt[0])); g.add_color_stop_rgba(1, *hexc(shirt[1]))
    c.set_source(g); c.fill_preserve(); stroke(c, OUT, 10)
    if arms:
        for sx in (-1, 1):
            up = hand_up if sx == 1 else 0
            c.save(); c.translate(sx * 300, -260); c.rotate(-sx * (0.12 + 2.3 * up))
            rrect(c, -62, -10, 124, 560, 62); fill_keep(c, shirt[1]); stroke(c, OUT, 10)
            c.arc(0, 560, 62, 0, 2 * math.pi); fill_keep(c, sk); stroke(c, OUT, 9)
            c.restore()
    c.restore()
    # Hals
    rrect(c, -62, -460, 124, 150, 30); fill_keep(c, sk); stroke(c, OUT, 9)
    c.move_to(-110, -345); c.curve_to(-60, -280, 60, -280, 110, -345); fill_keep(c, sk); stroke(c, OUT, 8)
    # Röntgenfenster
    if xray > 0.01:
        c.push_group()
        rrect(c, -250, -370, 500, 1100, 70); rrect(c, -48, -500, 96, 160, 30)
        c.set_fill_rule(cairo.FILL_RULE_WINDING); fill(c, (0.04, 0.08, 0.2, 0.86))
        c.save(); rrect(c, -250, -370, 500, 1100, 70); rrect(c, -48, -500, 96, 160, 30); c.clip()
        for yy in range(-500, 740, 14):
            c.rectangle(-260, yy, 520, 2); fill(c, (0.5, 0.85, 1, 0.05))
        organs(c, t, **(organ_kw or {}))
        for k, face, r in gums:
            gx, gy = route_pos(k); gum_ball(c, gx, gy, r, t, face=face)
        c.restore()
        rrect(c, -250, -370, 500, 1100, 70); stroke(c, (0.5, 0.85, 1, 0.55), 6)
        c.pop_group_to_source(); c.paint_with_alpha(xray)
    # Kopf
    c.save(); c.translate(0, -560 + 4 * math.sin(t * 2.2 + 1)); head(c, t, kind, mood, mouth, skin, look); c.restore()
    c.restore()

def to_screen(x, y, s, lx, ly): return x + lx * s, y + ly * s

# ---------- Requisiten ----------
def toilet(c, x, y, s, lid=0.0, splash=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -120, -330, 240, 170, 26); fill_keep(c, "#eef3ff"); stroke(c, OUT, 9)           # Spülkasten
    rrect(c, -40, -360, 80, 26, 10); fill_keep(c, "#cfd8ee"); stroke(c, OUT, 7)
    c.move_to(-150, -150); c.line_to(150, -150); c.curve_to(150, 40, 80, 90, 60, 140); c.line_to(-60, 140)
    c.curve_to(-80, 90, -150, 40, -150, -150); c.close_path(); fill_keep(c, WHITE); stroke(c, OUT, 9)  # Schüssel
    c.save(); c.translate(0, -150); c.scale(1, 0.28); c.arc(0, 0, 165, 0, 2 * math.pi); c.restore(); fill_keep(c, "#f4f7ff"); stroke(c, OUT, 9)
    c.save(); c.translate(0, -150); c.scale(1, 0.2); c.arc(0, 0, 118, 0, 2 * math.pi); c.restore(); fill(c, "#7fc8ff")
    rrect(c, -80, 140, 160, 40, 10); fill_keep(c, "#dfe6f7"); stroke(c, OUT, 8)
    if splash > 0:
        for i in range(7):
            a = math.pi * (1.1 + 0.8 * i / 6); d = 60 + 110 * splash
            c.arc(math.cos(a) * d * 1.3, -160 + math.sin(a) * d, 12 * (1 - splash * 0.6), 0, 2 * math.pi)
            fill(c, (0.5, 0.8, 1, 1 - splash))
    c.restore()
