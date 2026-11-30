"""Wiederverwendbare Requisiten: Tastatur, Hand (auch Röntgen), Gelenk-Nahaufnahme, Pool, Schwimmer,
Teller, Papierstapel, Lupe, Flasche, Seitenstechen-Blitz."""
import math, random, cairo
from anim import *

TEAL = ("#36d1c4", "#0b5a6b"); OCEAN = ("#3a8dde", "#0d2d63"); ORANGE = ("#ffb347", "#d1531f")
SKY = ("#7fd3ff", "#2a6fd6"); DENIM = ("#5b7fc9", "#1b2c5c"); MINT = ("#7be3b0", "#167a5a")


# ---------- Tastatur ----------
ROWS = ["QWERTZUIOPÜ", "ASDFGHJKLÖÄ", "YXCVBNM,.-"]

def key_pos(x, y, s, label):
    """Mittelpunkt einer Taste (für Finger/Highlights)."""
    for r, row in enumerate(ROWS):
        if label in row:
            i = row.index(label); off = (0, 0.35, 0.8)[r]
            return x + (-5.5 + off + i + 0.5) * 92 * s, y + (r - 1) * 92 * s
    return x, y

def keyboard(c, x, y, s, t, hi=(), glow=0.0, bars=1.0, press=None):
    """Tastatur (3 Buchstabenreihen + Leertaste). hi: Tasten mit Leuchten; bars: Sichtbarkeit der Tast-Striche."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -560, -200 + 16, 1120, 420, 46); fill(c, (0, 0, 0, .3))
    rrect(c, -560, -200, 1120, 420, 46); fill(c, "#2b2f3a")
    rrect(c, -548, -190, 1096, 400, 40); fill(c, "#353a47")
    font(c, 34)
    for r, row in enumerate(ROWS):
        off = (0, 0.35, 0.8)[r]
        for i, ch in enumerate(row):
            kx = (-5.5 + off + i) * 92 + 4; ky = (r - 1) * 92 - 42
            down = 6 if press == ch else 0
            rrect(c, kx, ky + 8, 84, 80, 14); fill(c, "#1b1e26")
            lit = ch in hi
            rrect(c, kx, ky + down, 84, 76, 14); fill(c, hexc(YEL) if lit and glow > 0 else "#f3f4f8")
            if lit and glow > 0:
                c.save(); c.set_operator(cairo.OPERATOR_ADD)
                rrect(c, kx - 10, ky - 10, 104, 96, 20); stroke(c, (1, .85, .2, .35 * glow), 10); c.restore()
            text(c, ch, kx + 42, ky + 34 + down, 36, INK)
            if ch in "FJ" and bars > 0:
                rrect(c, kx + 26, ky + 60 + down, 32, 7, 3.5); fill(c, (0.1, 0.1, 0.1, bars))
    rrect(c, -230, 148, 460, 54, 14); fill(c, "#1b1e26"); rrect(c, -230, 142, 460, 54, 14); fill(c, "#f3f4f8")
    c.restore()


# ---------- Hand ----------
SKIN = ("#f6c7a4", "#d9946a")

def hand(c, x, y, s, t, xray=0.0, mirror=False, pull=0.0, glow=None, point=False, col=SKIN):
    """Offene Hand von vorne, Finger nach oben (Index 0 = Zeigefinger neben dem Daumen). pull: Mittelfinger wird gezogen (0..1).
    glow: (farbe, stärke) für die Fingergelenke (z. B. grün = gesund). point: nur Zeigefinger (Index 0) ausgestreckt – nie Index 1 (Mittelfinger)!"""
    c.save(); c.translate(x, y); c.scale(-s if mirror else s, s)
    fingers = [(-78, -150, 34, 150, -8), (-28, -175, 36, 175, -2), (24, -168, 35, 168, 3), (72, -140, 32, 140, 9)]
    # Handfläche
    def palm():
        c.move_to(-110, -60); c.curve_to(-115, 40, -90, 140, -40, 175); c.line_to(60, 175)
        c.curve_to(110, 140, 120, 40, 112, -60); c.close_path()
    def finger(i, fx, fy, w, L, ang):
        c.save(); c.translate(fx, -60); c.rotate(math.radians(ang))
        ln = L * (0.45 if point and i != 0 else 1) + (24 * pull if i == 1 else 0)
        rrect(c, -w / 2, -ln, w, ln + 20, w / 2); c.restore()
    def thumb():
        c.save(); c.translate(-105, 40); c.rotate(math.radians(-40 - (20 if point else 0)))
        rrect(c, -20, -120, 40, 135, 20); c.restore()
    for draw in ([lambda: palm()] + [lambda i=i, f=f: finger(i, *f) for i, f in enumerate(fingers)] + [thumb]):
        draw(); fill(c, col[0])
    for i, f in enumerate(fingers):
        finger(i, *f); stroke(c, col[1], 4)
    palm(); stroke(c, col[1], 4); thumb(); stroke(c, col[1], 4)
    if xray > 0:  # Röntgen-Fenster: Knochen sichtbar
        c.push_group()
        palm(); fill(c, (0.08, 0.15, 0.3, 0.92))
        for i, f in enumerate(fingers): finger(i, *f); fill(c, (0.08, 0.15, 0.3, 0.92))
        thumb(); fill(c, (0.08, 0.15, 0.3, 0.92))
        for i, (fx, fy, w, L, ang) in enumerate(fingers):
            c.save(); c.translate(fx, -60); c.rotate(math.radians(ang))
            ln = L * (0.45 if point and i != 0 else 1) + (24 * pull if i == 1 else 0)
            segs = [0.0, 0.42, 0.72, 0.95]
            for a, b in zip(segs, segs[1:]):
                gap = (18 * pull if i == 1 and a == 0.0 else 0)
                rrect(c, -w * .22, -ln * b + 6, w * .44, ln * (b - a) - 12 - (gap if a > 0 else 0), w * .2)
                fill(c, (0.92, 0.96, 1, 0.95))
            for k, b in enumerate(segs[1:3] + [0.02]):  # Gelenke
                jy = -ln * b
                c.arc(0, jy, w * .3, 0, 2 * math.pi)
                if glow: fill(c, hexc(glow[0], 0.35 + 0.65 * glow[1]))
                else: fill(c, (0.6, 0.85, 1, 0.5))
            c.restore()
        for k in range(4):
            fx = (-78, -28, 24, 72)[k]
            rrect(c, fx - 8, -50, 16, 150, 8); fill(c, (0.92, 0.96, 1, 0.9))
        c.pop_group_to_source(); c.paint_with_alpha(xray)
    c.restore()


def joint_closeup(c, x, y, s, t, gap=0.0, bubble=0.0, pop_=0.0):
    """Fingergelenk im Querschnitt: zwei Knochenenden, Gelenkflüssigkeit, Gasblase."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # Kapsel
    c.save(); c.scale(1, 1 + 0.1 * gap)
    c.arc(0, 0, 230, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.08))
    c.arc(0, 0, 230, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.5), 6)
    c.restore()
    # Flüssigkeit
    c.arc(0, 0, 170 + 20 * gap, 0, 2 * math.pi); fill(c, (0.45, 0.8, 1, 0.35))
    off = 30 + 50 * gap
    for sgn in (-1, 1):
        c.save(); c.translate(0, sgn * off)
        c.move_to(-110, sgn * 400); c.line_to(-110, sgn * 60)
        c.curve_to(-110, sgn * -10, 110, sgn * -10, 110, sgn * 60); c.line_to(110, sgn * 400); c.close_path()
        fill(c, "#f4f1e6")
        c.move_to(-110, sgn * 400); c.line_to(-110, sgn * 60)
        c.curve_to(-110, sgn * -10, 110, sgn * -10, 110, sgn * 60); c.line_to(110, sgn * 400)
        stroke(c, "#c9c2a6", 6)
        c.restore()
    if bubble > 0:
        r = 70 * bubble * (1 - 0.6 * pop_)
        c.arc(0, 0, r, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.75 * (1 - pop_)))
        c.arc(-r * .35, -r * .35, r * .25, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.9 * (1 - pop_)))
        c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, (0.2, 0.6, 0.9, 0.9 * (1 - pop_)), 5)
    if pop_ > 0:
        for i in range(10):
            a = i / 10 * 2 * math.pi; r1 = 90 + 160 * pop_; r2 = r1 + 50
            c.move_to(math.cos(a) * r1, math.sin(a) * r1); c.line_to(math.cos(a) * r2, math.sin(a) * r2)
            stroke(c, hexc(YEL, 1 - pop_), 12)
    c.restore()


# ---------- Wasser / Pool ----------
def pool(c, y, t, col=("#4fd6f0", "#1386b5"), tiles=True):
    """Pool-Wasser ab Höhe y bis unten, mit Wellen und Lichtkringeln."""
    c.move_to(0, y)
    for i in range(0, 55):
        x = i * 20; c.line_to(x, y + 10 * math.sin(x * 0.02 + t * 2.4))
    c.line_to(W, H); c.line_to(0, H); c.close_path()
    g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgba(0, *hexc(col[0], .92)); g.add_color_stop_rgba(1, *hexc(col[1], .97))
    c.set_source(g); c.fill()
    rnd = random.Random(7)
    for i in range(14):
        cx = rnd.random() * W; cy = y + 60 + rnd.random() * (H - y - 60)
        w = 60 + rnd.random() * 80
        c.move_to(cx - w / 2, cy); c.curve_to(cx - w / 4, cy - 12 + 8 * math.sin(t * 2 + i), cx + w / 4, cy + 12, cx + w / 2, cy)
        stroke(c, (1, 1, 1, 0.35), 5)
    c.move_to(0, y)
    for i in range(0, 55):
        x = i * 20; c.line_to(x, y + 10 * math.sin(x * 0.02 + t * 2.4))
    stroke(c, (1, 1, 1, 0.8), 6)

def pool_edge(c, y, x0=0, x1=W):
    rrect(c, x0, y - 30, x1 - x0, 60, 10); fill(c, "#e9f1f5")
    for i in range(int((x1 - x0) / 80) + 1):
        c.move_to(x0 + i * 80, y - 30); c.line_to(x0 + i * 80, y + 30); stroke(c, (0.6, 0.7, 0.75, 0.6), 3)

def ring(c, x, y, r, t):
    """Schwimmring rot-weiß."""
    c.save(); c.translate(x, y); c.rotate(0.1 * math.sin(t * 2))
    for i in range(8):
        a0 = i / 8 * 2 * math.pi; a1 = a0 + math.pi / 4
        c.arc(0, 0, r, a0, a1); c.arc_negative(0, 0, r * .55, a1, a0); c.close_path()
        fill(c, RED if i % 2 else WHITE)
    c.restore()


# ---------- Essen ----------
def plate(c, x, y, s, t, full=1.0):
    """Teller mit Pommes und Burger-artigem Essen (ohne Marke)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.35); c.arc(0, 30, 230, 0, 2 * math.pi); fill(c, (0, 0, 0, .25)); c.restore()
    c.save(); c.scale(1, 0.35); c.arc(0, 0, 230, 0, 2 * math.pi); fill(c, WHITE); c.arc(0, 0, 170, 0, 2 * math.pi); fill(c, "#eef2f6"); c.restore()
    if full > 0:
        c.save(); c.scale(full, full)
        # Burger
        c.save(); c.translate(-40, -70)
        c.move_to(-95, 0); c.curve_to(-95, -110, 95, -110, 95, 0); c.close_path(); fill(c, "#e9a23b")
        for k in range(6): c.arc(-50 + k * 20, -55 + (k % 2) * 14, 4, 0, 2 * math.pi); fill(c, "#fff3c4")
        rrect(c, -100, 0, 200, 18, 9); fill(c, "#5ec45a")
        rrect(c, -98, 16, 196, 30, 14); fill(c, "#7a3f1f")
        rrect(c, -100, 44, 200, 14, 7); fill(c, YEL)
        rrect(c, -95, 56, 190, 36, 16); fill(c, "#e9a23b")
        c.restore()
        # Pommes
        c.save(); c.translate(120, -40)
        for k in range(7):
            c.save(); c.rotate(math.radians(-24 + k * 8)); rrect(c, -9, -130, 18, 120, 6); fill(c, "#ffd34d"); c.restore()
        c.move_to(-60, -40); c.line_to(60, -40); c.line_to(45, 40); c.line_to(-45, 40); c.close_path(); fill(c, RED)
        c.restore()
        c.restore()
    c.restore()


# ---------- Recherche ----------
def papers(c, x, y, s, n=6, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(n):
        c.save(); c.translate(0, -i * 22); c.rotate(math.radians(((i * 37) % 9) - 4))
        rrect(c, -150, -100, 300, 200, 10); fill(c, (0, 0, 0, .15) if i == 0 else WHITE)
        rrect(c, -150, -104, 300, 200, 10); fill(c, WHITE)
        for k in range(5):
            rrect(c, -120, -75 + k * 30, 240 - (k % 3) * 40, 10, 5); fill(c, "#c9d3e0")
        c.restore()
    c.restore()

def magnifier(c, x, y, r, ang=-40):
    c.save(); c.translate(x, y)
    c.save(); c.rotate(math.radians(ang)); rrect(c, -r * .14, r * 0.95, r * .28, r * 1.1, r * .12); fill(c, "#5a3e2b"); c.restore()
    c.arc(0, 0, r, 0, 2 * math.pi); fill(c, (0.8, 0.95, 1, 0.35))
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, "#2b2f3a", r * .14)
    c.arc(-r * .35, -r * .35, r * .22, math.pi, 1.5 * math.pi); stroke(c, (1, 1, 1, .8), r * .08)
    c.restore()


# ---------- Getränk ----------
def bottle(c, x, y, s, ang=0.0, col="#3e8e41"):
    """Neutrale Glasflasche ohne Marke."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-50, 150); c.line_to(-50, -30); c.curve_to(-50, -70, -20, -80, -20, -110); c.line_to(-20, -160)
    c.line_to(20, -160); c.line_to(20, -110); c.curve_to(20, -80, 50, -70, 50, -30); c.line_to(50, 150); c.close_path()
    fill(c, col)
    rrect(c, -50, 10, 100, 70, 6); fill(c, "#f3ead2")
    text(c, "%", 0, 46, 46, INK)
    rrect(c, -24, -175, 48, 22, 6); fill(c, "#c9a227")
    rrect(c, -36, -20, 12, 150, 6); fill(c, (1, 1, 1, .25))
    c.restore()


def zigzag(c, x, y, s, a=1.0, col=YEL):
    """Schmerz-/Stich-Blitz."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-20, -60); c.line_to(15, -10); c.line_to(-8, -5); c.line_to(22, 60); c.line_to(-18, 5); c.line_to(5, 0); c.close_path()
    fill(c, hexc(col, a)); c.restore()


# ---------- Brille ----------
def glasses(c, x, y, s, t, fog=0.0, frame="#2b2f3a", seed=3):
    """Brille von vorne. fog 0..1 = beschlagen (milchig + Tröpfchen)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        cx = sx * 170
        rrect(c, cx - 140, -100, 280, 200, 70); fill(c, (0.93, 0.97, 1, 0.25 + 0.72 * fog))
        if fog > 0:
            rnd = random.Random(seed + sx)
            for i in range(int(110 * fog)):
                px = cx + rnd.uniform(-120, 120); py = rnd.uniform(-85, 85)
                c.arc(px, py, rnd.uniform(2, 7), 0, 2 * math.pi); fill(c, (1, 1, 1, 0.75 * fog))
        else:
            c.move_to(cx - 90, -60); c.line_to(cx - 40, -80); stroke(c, (1, 1, 1, 0.7), 10)
        rrect(c, cx - 140, -100, 280, 200, 70); stroke(c, frame, 22)
    c.move_to(-30, -30); c.curve_to(-10, -60, 10, -60, 30, -30); stroke(c, frame, 18)
    for sx in (-1, 1):
        c.move_to(sx * 310, -60); c.line_to(sx * 360, -80); stroke(c, frame, 18)
    c.restore()


def clock(c, x, y, r, t, label="30", sweep=1.0, scale=1.0, unit="MIN"):
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    c.arc(0, 10, r, 0, 2 * math.pi); fill(c, (0, 0, 0, .25))
    c.arc(0, 0, r, 0, 2 * math.pi); fill(c, WHITE)
    c.move_to(0, 0); c.arc(0, 0, r * .86, -math.pi / 2, -math.pi / 2 + 2 * math.pi * sweep); c.close_path(); fill(c, hexc(YEL, .9))
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, INK, r * .1)
    text(c, label, 0, 0, r * .62, INK)
    if unit: text(c, unit, 0, r * .5, r * .26, INK)
    c.restore()


def steam_dots(c, x, y, w, h, t, n=40, seed=5, a=0.6):
    """Unsichtbarer Wasserdampf als schwebende Pünktchen."""
    rnd = random.Random(seed)
    for i in range(n):
        px = x + (rnd.random() * w + 20 * math.sin(t * 0.8 + i)) % w
        py = y + (rnd.random() * h - t * 30 * (0.5 + rnd.random())) % h
        c.arc(px, py, 8 + 6 * rnd.random(), 0, 2 * math.pi); fill(c, (1, 1, 1, a))


# ---------- Goldfisch ----------
def goldfish(c, x, y, s, t, face="happy", flip=False, swim=1.0, col=("#ff9a2e", "#e0561b")):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    wag = math.sin(t * 9) * 0.35 * swim
    c.save(); c.translate(-120, 0); c.rotate(wag)
    c.move_to(0, 0); c.curve_to(-60, -90, -120, -110, -130, -60); c.curve_to(-100, -10, -100, 10, -130, 60)
    c.curve_to(-120, 110, -60, 90, 0, 0); fill(c, col[1]); c.restore()
    c.move_to(-10, -40); c.curve_to(10, -130, 60, -110, 70, -70); c.close_path(); fill(c, col[1])
    c.save(); c.scale(1.45, 1); c.arc(0, 0, 100, 0, 2 * math.pi); c.restore(); fill(c, col[0])
    c.save(); c.scale(1.45, 1); c.arc(0, 0, 100, 0, 2 * math.pi); c.restore(); stroke(c, col[1], 6)
    for k in range(3):
        c.arc(-20 + k * 36, 10, 26, math.pi * 0.2, math.pi * 0.8); stroke(c, hexc(col[1], .5), 5)
    c.arc(85, -25, 26, 0, 2 * math.pi); fill(c, WHITE)
    px = 92 if face != "think" else 88; py = -28 if face != "think" else -40
    c.arc(px, py, 13, 0, 2 * math.pi); fill(c, INK); c.arc(px + 4, py - 5, 4, 0, 2 * math.pi); fill(c, WHITE)
    if face == "happy": c.arc(115, 25, 18, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
    elif face == "shock": c.arc(120, 30, 12, 0, 2 * math.pi); fill(c, INK)
    else: c.move_to(105, 30); c.line_to(130, 26); stroke(c, INK, 6)
    c.restore()


def fishbowl(c, x, y, r, t, water=0.62):
    c.save(); c.translate(x, y)
    c.arc(0, 0, r, 0, 2 * math.pi); fill(c, (0.85, 0.95, 1, 0.18))
    c.save(); c.arc(0, 0, r - 8, 0, 2 * math.pi); c.clip()
    wy = -r + 2 * r * (1 - water)
    c.move_to(-r, wy)
    for i in range(0, 41): xx = -r + i * r / 20; c.line_to(xx, wy + 8 * math.sin(xx * 0.03 + t * 2))
    c.line_to(r, r); c.line_to(-r, r); c.close_path(); fill(c, (0.35, 0.75, 1, 0.45))
    rrect(c, -r, r - 60, 2 * r, 60, 0); fill(c, "#e8c48a")
    c.restore()
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.8), 10)
    c.arc(-r * .5, -r * .3, r * .25, math.pi * 1.1, math.pi * 1.45); stroke(c, (1, 1, 1, 0.8), 12)
    c.restore()


def lever(c, x, y, s, down=0.0, lit=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, 0, 180, 70, 16); fill(c, "#5b6474")
    c.save(); c.rotate(math.radians(-35 + 50 * down))
    rrect(c, -14, -200, 28, 210, 14); fill(c, "#c9ced8")
    c.arc(0, -200, 40, 0, 2 * math.pi); fill(c, RED if lit < 0.5 else GREEN)
    c.restore(); c.restore()


def pellets(c, x, y, t, n=8, start=0.0, seed=2):
    rnd = random.Random(seed)
    for i in range(n):
        p = t - start - i * 0.08
        if p <= 0: continue
        px = x + rnd.uniform(-60, 60) + 10 * math.sin(p * 4 + i); py = y + min(p, 1.6) * 260
        c.arc(px, py, 11, 0, 2 * math.pi); fill(c, "#b5651d")


# ---------- Gehirn (008) ----------
BRAIN = ("#ffb3c7", "#d9628a")
BRAIN_REGIONS = [(-0.55, -0.25), (-0.15, -0.5), (0.3, -0.45), (0.62, -0.1), (0.45, 0.3), (0.0, 0.15), (-0.45, 0.25), (-0.1, -0.1)]


def brain(c, x, y, s, t, lit=0.0, n_lit=None, glow_col=YEL, face=None, sleep=0.0, bandage=0.0, scale=1.0):
    """Cartoon-Gehirn, Breite ≈ 2*s. lit 0..1 = Anteil der leuchtenden Bereiche (oder n_lit = Anzahl)."""
    if scale <= 0.01: return
    import math
    from anim import fill, stroke, hexc, text, INK, WHITE
    c.save(); c.translate(x, y); c.scale(s * scale, s * scale)
    def blob():
        c.new_path()
        pts = []
        for i in range(48):
            a = i / 48 * 2 * math.pi
            r = 1 + 0.06 * math.sin(a * 9)
            pts.append((math.cos(a) * r, math.sin(a) * r * 0.78))
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path()
    # Stamm/Kleinhirn
    c.arc(0.45, 0.62, 0.28, 0, 2 * math.pi); fill(c, "#e98aa8")
    c.rectangle(-0.05, 0.6, 0.18, 0.45); fill(c, "#e98aa8")
    c.save(); c.translate(0, 0.04); blob(); c.restore(); fill(c, (0, 0, 0, 0.18))
    blob(); fill(c, BRAIN[0])
    # Regionen leuchten
    k = len(BRAIN_REGIONS) if n_lit is None else n_lit
    if n_lit is None: k = int(round(lit * len(BRAIN_REGIONS) + 0.49)) if lit > 0 else 0
    for i, (rx, ry) in enumerate(BRAIN_REGIONS[:k]):
        p = 0.75 + 0.25 * math.sin(t * 4 + i * 1.7)
        for rr_, a in ((0.36, 0.25), (0.26, 0.45), (0.16, 0.8)):
            c.arc(rx, ry, rr_, 0, 2 * math.pi)
            col = hexc(glow_col); c.set_source_rgba(col[0], col[1], col[2], a * p); c.fill()
    # Windungen
    c.set_line_cap(1)
    for i in range(7):
        yy = -0.55 + i * 0.18
        c.move_to(-0.85, yy)
        for j in range(1, 9):
            xx = -0.85 + j * 0.21
            c.line_to(xx, yy + 0.07 * math.sin(j * 1.9 + i))
    c.save(); blob(); c.clip()
    stroke(c, BRAIN[1], 0.035)
    c.restore()
    c.move_to(0, -0.78); c.curve_to(0.05, -0.4, -0.05, 0.2, 0.02, 0.76); stroke(c, BRAIN[1], 0.05)
    blob(); stroke(c, "#b2405f", 0.06)
    if face:
        ey = 0.05
        if face == "sleep":
            for sx in (-0.3, 0.3):
                c.arc(sx, ey, 0.09, 0.2, math.pi - 0.2); stroke(c, INK, 0.045)
        else:
            for sx in (-0.3, 0.3):
                c.arc(sx, ey, 0.1, 0, 2 * math.pi); fill(c, WHITE)
                c.arc(sx + 0.02, ey + 0.02, 0.055, 0, 2 * math.pi); fill(c, INK)
        if face == "happy":
            c.arc(0, 0.22, 0.14, 0.2, math.pi - 0.2); stroke(c, INK, 0.045)
        elif face == "sweat":
            c.arc(0, 0.3, 0.08, math.pi + 0.3, -0.3); stroke(c, INK, 0.045)
            c.move_to(0.72, -0.3); c.curve_to(0.82, -0.12, 0.62, -0.08, 0.72, -0.3); fill(c, "#7fd3ff")
        elif face != "sleep":
            c.move_to(-0.1, 0.27); c.line_to(0.1, 0.27); stroke(c, INK, 0.045)
    if sleep > 0:
        for i in range(3):
            ph = (t * 0.6 + i / 3) % 1
            c.save(); c.translate(0.7 + ph * 0.5, -0.7 - ph * 0.6)
            text(c, "Z", 0, 0, 0.0001 + (0.18 + i * 0.05), WHITE) if False else None
            c.restore()
    if bandage > 0:
        c.save(); c.translate(-0.45, -0.35); c.rotate(-0.5); c.scale(bandage, bandage)
        c.rectangle(-0.32, -0.1, 0.64, 0.2); fill(c, "#ffe2b8"); c.rectangle(-0.32, -0.1, 0.64, 0.2); stroke(c, "#c99c5c", 0.03)
        c.rectangle(-0.1, -0.1, 0.2, 0.2); fill(c, "#f1c58a")
        c.restore()
    c.restore()
    if sleep > 0:
        for i in range(3):
            ph = (t * 0.6 + i / 3) % 1
            text(c, "Z", x + s * (0.75 + ph * 0.6), y - s * (0.75 + ph * 0.7), int(40 + 30 * ph), (1, 1, 1, sleep * (1 - ph)), outline=INK, ow=6)
