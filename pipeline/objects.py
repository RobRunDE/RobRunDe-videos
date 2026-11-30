"""Weitere wiederverwendbare Objekte: Jeans + Mini-Tasche, Taschenuhr, Münze, Ohrhörer, Mütze, Schneeflocke,
Wärmebild-Körper, Karotte, Nachtjäger-Flugzeug, Radarschirm, Auge, Mond/Sterne, Prozent-Torte.
Alle Funktionen: Ursprung = Mitte des Objekts, s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
ICE = ("#bfe9ff", "#2f6fae"); NIGHT = ("#23305e", "#05081a"); CARROT = ("#ffb067", "#c4501a")
DENIM2 = ("#6f93dd", "#18295a"); WARM = ("#ffcf8a", "#c25a2c"); FOREST = ("#2f6b4f", "#0d2a1f")


def _stitch(c, path_fn, col="#f2b544", w=4, dash=(14, 9)):
    c.save(); path_fn(); c.set_dash(list(dash)); c.set_line_width(w); c.set_source_rgba(*hexc(col)); c.stroke(); c.restore()


# ---------- Jeans ----------
def jeans_front(c, x, y, s, t=0, glow=0.0, open_=0.0, watch=0.0, zoom_hint=0.0):
    """Jeans-Oberteil (Bund + rechte Fronttasche + Mini-Tasche). Lokal: Breite ±420, Bund oben bei y=-300.
    glow: Mini-Tasche leuchtet; open_: Mini-Tasche klappt auf; watch: Taschenuhr ragt heraus (0..1)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # Hosenkörper
    c.move_to(-420, -300); c.line_to(420, -300); c.line_to(440, 520); c.line_to(40, 520); c.line_to(0, 120)
    c.line_to(-40, 520); c.line_to(-440, 520); c.close_path()
    g = cairo.LinearGradient(-420, -300, 420, 520)
    g.add_color_stop_rgba(0, *hexc("#4f78c9")); g.add_color_stop_rgba(1, *hexc("#203f86"))
    c.set_source(g); c.fill_preserve(); stroke(c, OUT, 9)
    # Stoff-Textur
    c.save(); c.move_to(-420, -300); c.line_to(420, -300); c.line_to(440, 520); c.line_to(-440, 520); c.close_path(); c.clip()
    for k in range(-60, 60):
        c.move_to(k * 16, -320); c.line_to(k * 16 + 260, 540)
    c.set_line_width(2); c.set_source_rgba(1, 1, 1, 0.05); c.stroke(); c.restore()
    # Bund
    rrect(c, -425, -310, 850, 90, 12); fill_keep(c, "#3a62b4"); stroke(c, OUT, 8)
    _stitch(c, lambda: (c.move_to(-410, -235), c.line_to(410, -235)))
    for bx in (-300, 0, 300):  # Gürtelschlaufen
        rrect(c, bx - 22, -325, 44, 120, 8); fill_keep(c, "#4570c2"); stroke(c, OUT, 6)
    c.arc(0, -265, 26, 0, 2 * math.pi); fill_keep(c, "#d9a441"); stroke(c, "#8a5a12", 6)  # Knopf
    # Hosenschlitz-Naht
    _stitch(c, lambda: (c.move_to(30, -220), c.curve_to(40, 0, 40, 60, 0, 110)))
    # rechte Fronttasche (Bildschirm-rechts)
    c.move_to(140, -220); c.curve_to(170, -60, 260, 20, 420, 40); _stitch(c, lambda: (c.move_to(150, -200), c.curve_to(180, -60, 260, 0, 420, 20)))
    c.move_to(140, -220); c.curve_to(170, -60, 260, 20, 420, 40); stroke(c, OUT, 7)
    c.move_to(-140, -220); c.curve_to(-170, -60, -260, 20, -420, 40); stroke(c, OUT, 7)
    _stitch(c, lambda: (c.move_to(-150, -200), c.curve_to(-180, -60, -260, 0, -420, 20)))
    # Mini-Tasche (Watch Pocket)
    px, py, pw, ph = 230, -190, 150, 130
    if watch > 0.01:
        pocket_watch(c, px + pw / 2, py + 60 - 150 * watch, 0.62, t, chain=watch)
    c.save()
    c.translate(px + pw / 2, py)
    c.rotate(-0.18 * open_)
    rrect(c, -pw / 2, 0, pw, ph, 10)
    fill_keep(c, "#3f69bd"); stroke(c, OUT, 7)
    _stitch(c, lambda: (c.move_to(-pw / 2 + 12, 14), c.line_to(pw / 2 - 12, 14)))
    _stitch(c, lambda: (c.move_to(-pw / 2 + 12, 14), c.line_to(-pw / 2 + 12, ph - 12), c.line_to(pw / 2 - 12, ph - 12), c.line_to(pw / 2 - 12, 14)))
    for nx in (-pw / 2 + 10, pw / 2 - 10):  # Nieten
        c.arc(nx, 6, 9, 0, 2 * math.pi); fill_keep(c, "#e0b24f"); stroke(c, "#8a5a12", 3)
    c.restore()
    if glow > 0.01:
        a = glow * (0.55 + 0.25 * math.sin(t * 6))
        rrect(c, px - 18, py - 18, pw + 36, ph + 36, 22); c.set_line_width(14); c.set_source_rgba(*hexc(YEL, a)); c.stroke()
    c.restore()
    return (x + (px + pw / 2) * s, y + (py + ph / 2) * s)


def pocket_watch(c, x, y, s, t=0, chain=1.0, hands=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    if chain > 0.01:
        c.move_to(0, -120); c.curve_to(-60 * chain, -200, -160 * chain, -180, -220 * chain, -110)
        c.set_dash([10, 8]); c.set_line_width(12); c.set_source_rgba(*hexc("#e8bf54")); c.stroke(); c.set_dash([])
    rrect(c, -22, -140, 44, 40, 10); fill_keep(c, "#e8bf54"); stroke(c, "#7a4f0e", 6)
    c.arc(0, -150, 22, 0, 2 * math.pi); c.set_line_width(10); c.set_source_rgba(*hexc("#e8bf54")); c.stroke()
    c.arc(0, 8, 112, 0, 2 * math.pi); fill(c, (0, 0, 0, .25))
    c.arc(0, 0, 112, 0, 2 * math.pi)
    g = cairo.RadialGradient(-30, -40, 10, 0, 0, 115); g.add_color_stop_rgba(0, *hexc("#fff1b8")); g.add_color_stop_rgba(1, *hexc("#c98d1c"))
    c.set_source(g); c.fill_preserve(); stroke(c, "#7a4f0e", 8)
    c.arc(0, 0, 88, 0, 2 * math.pi); fill_keep(c, "#fffaf0"); stroke(c, "#7a4f0e", 5)
    for k in range(12):
        a = k * math.pi / 6; r0 = 72 if k % 3 else 64
        c.move_to(math.cos(a) * r0, math.sin(a) * r0); c.line_to(math.cos(a) * 82, math.sin(a) * 82)
        c.set_line_width(6 if k % 3 == 0 else 3); c.set_source_rgba(*hexc(INK)); c.stroke()
    if hands:
        am = t * 1.2; ah = t * 0.1
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(0, 0); c.line_to(math.sin(ah) * 42, -math.cos(ah) * 42); stroke(c, INK, 9)
        c.move_to(0, 0); c.line_to(math.sin(am) * 66, -math.cos(am) * 66); stroke(c, INK, 5)
        c.arc(0, 0, 8, 0, 2 * math.pi); fill(c, RED)
    c.save(); c.translate(-40, -50); c.rotate(-0.6); c.scale(1, .45); c.arc(0, 0, 30, 0, 2 * math.pi); c.restore(); fill(c, (1, 1, 1, .45))
    c.restore()


def coin(c, x, y, r, t=0, label="1"):
    c.save(); c.translate(x, y); sq = abs(math.cos(t * 3)) * 0.8 + 0.2; c.scale(sq, 1)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, "#f0c441"); stroke(c, "#8f6410", r * .1)
    c.arc(0, 0, r * .72, 0, 2 * math.pi); stroke(c, "#c99419", r * .06)
    text(c, label, 0, 0, r * .9, "#8f6410")
    c.restore()


def earbud(c, x, y, s, ang=0.0):
    """Neutraler Ohrhörer (ohne Marke)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -18, 0, 36, 120, 18); fill_keep(c, WHITE); stroke(c, OUT, 6)
    c.arc(0, -10, 46, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, OUT, 6)
    c.arc(-8, -18, 18, 0, 2 * math.pi); fill(c, "#c8d0e0")
    c.restore()


def big_x(c, x, y, r, a=1.0, col=RED):
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (1, -1):
        c.move_to(-r * sx, -r); c.line_to(r * sx, r)
    c.set_line_width(r * .32); c.set_source_rgba(*hexc(col, a)); c.stroke(); c.restore()


# ---------- Winter ----------
def snowflakes(c, t, n=40, seed=4, a=0.9):
    rnd = random.Random(seed)
    for _ in range(n):
        x0, sp, r = rnd.random() * W, 60 + rnd.random() * 90, 5 + rnd.random() * 9
        y = (rnd.random() * H + t * sp) % H; x = x0 + math.sin(t + x0) * 25
        c.save(); c.translate(x, y); c.rotate(t * .5 + x0)
        for k in range(3):
            c.rotate(math.pi / 3); c.move_to(-r, 0); c.line_to(r, 0)
        c.set_line_width(2.5); c.set_source_rgba(1, 1, 1, a * (0.5 + 0.5 * rnd.random())); c.stroke(); c.restore()


def beanie(c, x, y, s, col=("#ff5a6e", "#b8233a"), pom=True):
    """Strickmütze; (x,y) = Unterkante Mitte, Breite ≈ 330*s."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-160, 0); c.curve_to(-170, -230, 170, -230, 160, 0); c.close_path()
    g = cairo.LinearGradient(0, -220, 0, 0); g.add_color_stop_rgba(0, *hexc(col[0])); g.add_color_stop_rgba(1, *hexc(col[1]))
    c.set_source(g); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(-3, 4):
        c.move_to(k * 40, -10); c.curve_to(k * 38, -80, k * 30, -150, k * 22, -185); c.set_line_width(4); c.set_source_rgba(0, 0, 0, .15); c.stroke()
    rrect(c, -175, -40, 350, 70, 30); fill_keep(c, col[1]); stroke(c, OUT, 8)
    for k in range(-8, 9):
        c.move_to(k * 20, -34); c.line_to(k * 20, 24); c.set_line_width(4); c.set_source_rgba(1, 1, 1, .18); c.stroke()
    if pom:
        c.arc(0, -205, 48, 0, 2 * math.pi); fill_keep(c, "#fff3f5"); stroke(c, OUT, 7)
    c.restore()


def heat_colour(v):
    """0 = kalt (blau) … 1 = heiß (gelb-weiß) – Wärmebild-Palette."""
    stops = [(0, (0.10, 0.15, 0.55)), (0.35, (0.55, 0.15, 0.75)), (0.6, (0.95, 0.25, 0.25)), (0.8, (1, 0.62, 0.1)), (1, (1, 0.97, 0.6))]
    v = max(0, min(1, v))
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if v <= b:
            k = (v - a) / (b - a); return tuple(ca[i] + (cb[i] - ca[i]) * k for i in range(3))
    return stops[-1][1]


def thermal_body(c, x, y, s, t, head=1.0, arms=1.0, legs=1.0, torso=1.0, glow_waves=0.0):
    """Wärmebild-Silhouette von vorne. Werte = wie viel Wärme ein Körperteil abstrahlt (0..1).
    Lokal: Kopf (0,-520) r 110, Füße bei y≈620."""
    c.save(); c.translate(x, y); c.scale(s, s)
    parts = [
        ("legs", lambda: (rrect(c, -150, 160, 130, 470, 60), rrect(c, 20, 160, 130, 470, 60)), legs),
        ("arms", lambda: (c.save(), c.translate(-215, -300), c.rotate(0.16), rrect(c, -60, 0, 120, 480, 60), c.restore(),
                          c.save(), c.translate(215, -300), c.rotate(-0.16), rrect(c, -60, 0, 120, 480, 60), c.restore()), arms),
        ("torso", lambda: rrect(c, -190, -340, 380, 560, 90), torso),
        ("neck", lambda: rrect(c, -50, -430, 100, 110, 30), torso),
        ("head", lambda: c.arc(0, -520, 110, 0, 2 * math.pi), head),
    ]
    for name, path, v in parts:
        c.new_path(); path()
        col = heat_colour(v)
        c.set_source_rgba(*col, 1); c.fill_preserve(); c.set_line_width(6); c.set_source_rgba(1, 1, 1, .35); c.stroke()
    if glow_waves > 0.01:
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            c.arc(0, -520, 120 + ph * 120, math.pi * 1.1, math.pi * 1.9)
            c.set_line_width(10); c.set_source_rgba(1, .6, .2, glow_waves * (1 - ph)); c.stroke()
    c.restore()


def cold_suit(c, x, y, s, t):
    """Dicker Kälteanzug (ohne Kopf): Lokal wie thermal_body, Kopf frei bei (0,-520)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    col = ("#9aa7b8", "#55627a")
    for path in (lambda: (rrect(c, -170, 140, 160, 500, 70), rrect(c, 10, 140, 160, 500, 70)),
                 lambda: (c.save(), c.translate(-235, -310), c.rotate(0.18), rrect(c, -75, 0, 150, 500, 75), c.restore(),
                          c.save(), c.translate(235, -310), c.rotate(-0.18), rrect(c, -75, 0, 150, 500, 75), c.restore()),
                 lambda: rrect(c, -220, -360, 440, 600, 110)):
        c.new_path(); path()
        g = cairo.LinearGradient(-200, -360, 200, 640); g.add_color_stop_rgba(0, *hexc(col[0])); g.add_color_stop_rgba(1, *hexc(col[1]))
        c.set_source(g); c.fill_preserve(); stroke(c, OUT, 9)
    for yy in (-250, -120, 10, 140):
        c.move_to(-200, yy); c.curve_to(-60, yy + 25, 60, yy + 25, 200, yy); c.set_line_width(5); c.set_source_rgba(0, 0, 0, .18); c.stroke()
    rrect(c, -130, -420, 260, 90, 40); fill_keep(c, "#7b879b"); stroke(c, OUT, 8)  # Kragen
    c.move_to(0, -330); c.line_to(0, 200); c.set_line_width(6); c.set_source_rgba(*hexc("#d8dde6")); c.stroke()
    c.restore()


def pie_percent(c, x, y, r, frac, col=YEL, bg="#ffffff", label=None, scale=1.0):
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    c.arc(0, 10, r, 0, 2 * math.pi); fill(c, (0, 0, 0, .25))
    c.arc(0, 0, r, 0, 2 * math.pi); fill(c, bg)
    if frac > 0:
        c.move_to(0, 0); c.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); c.close_path(); fill_keep(c, col); stroke(c, OUT, 5)
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, OUT, 7)
    if label: text(c, label, 0, r + 70, 70, WHITE, outline=INK, ow=12)
    c.restore()


# ---------- Karotte / Nacht ----------
def carrot(c, x, y, s, ang=0.0, t=0, face=None):
    """Karotte, Spitze unten. (x,y) = Mitte. face: None | 'happy' | 'wink' | 'cool'."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for k, a in enumerate((-0.45, 0, 0.45)):  # Grün
        c.save(); c.translate(0, -150); c.rotate(a + 0.06 * math.sin(t * 3 + k))
        c.move_to(0, 0); c.curve_to(-40, -60, -25, -150, 0, -170); c.curve_to(25, -150, 40, -60, 0, 0); c.close_path()
        fill_keep(c, "#3fbf5a" if k != 1 else "#2fa64a"); stroke(c, OUT, 6); c.restore()
    c.move_to(-80, -150); c.curve_to(-85, -80, -40, 120, 0, 210); c.curve_to(40, 120, 85, -80, 80, -150)
    c.curve_to(40, -170, -40, -170, -80, -150); c.close_path()
    g = cairo.LinearGradient(-80, 0, 80, 0); g.add_color_stop_rgba(0, *hexc("#ffa149")); g.add_color_stop_rgba(.5, *hexc("#ff8a1f")); g.add_color_stop_rgba(1, *hexc("#e0620e"))
    c.set_source(g); c.fill_preserve(); stroke(c, OUT, 7)
    for yy, w in ((-60, 40), (10, 30), (80, 20), (140, 12)):
        c.move_to(-w, yy); c.line_to(-w + 22, yy + 6); c.set_line_width(5); c.set_source_rgba(.6, .25, 0, .5); c.stroke()
    if face:
        bl = 0.12 if (t % 2.9) < 0.12 else 1.0
        for sx in (-1, 1):
            c.save(); c.translate(sx * 26, -70)
            if face == "cool":
                rrect(c, -30, -16, 60, 32, 10); fill(c, INK)
            elif face == "wink" and sx == 1:
                c.move_to(-12, 0); c.line_to(12, 0); stroke(c, INK, 6)
            else:
                c.scale(1, bl); c.arc(0, 0, 11, 0, 2 * math.pi); fill(c, INK); c.arc(4, -4, 4, 0, 2 * math.pi); fill(c, WHITE)
            c.restore()
        if face == "cool":
            c.move_to(-4, -70); c.line_to(4, -70); stroke(c, INK, 6)
        c.arc(0, -40, 22, 0.15 * math.pi, 0.85 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, INK, 6)
    c.restore()


def night_sky(c, t, seed=7, n=70, moon=(860, 620), moon_r=90):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y, r = rnd.random() * W, rnd.random() * H * 0.75, 1.5 + rnd.random() * 3
        tw = 0.5 + 0.5 * math.sin(t * (1 + rnd.random() * 3) + x)
        c.arc(x, y, r, 0, 2 * math.pi); fill(c, (1, 1, .9, 0.3 + 0.6 * tw))
    if moon:
        mx, my = moon
        for k in range(4):
            c.arc(mx, my, moon_r * (1.3 + k * .25), 0, 2 * math.pi); fill(c, (1, 1, .85, .04))
        c.arc(mx, my, moon_r, 0, 2 * math.pi); fill(c, "#fff6cf")
        for dx, dy, r in ((-25, -20, 18), (30, 25, 12), (10, -45, 9)):
            c.arc(mx + dx, my + dy, r, 0, 2 * math.pi); fill(c, (0.85, 0.8, 0.6, .5))


def night_fighter(c, x, y, s, ang=0.0, col=("#5b6b80", "#2c3646"), lights=True, t=0):
    """Generisches zweimotoriges Propeller-Flugzeug von oben/schräg (keine Hoheitszeichen)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    # Flügel vertikal (von oben gesehen)
    c.move_to(20, -330); c.line_to(80, -330); c.line_to(100, 330); c.line_to(40, 330); c.close_path(); fill_keep(c, col[0]); stroke(c, OUT, 6)
    c.move_to(-230, -110); c.line_to(-200, -110); c.line_to(-190, 110); c.line_to(-220, 110); c.close_path(); fill_keep(c, col[0]); stroke(c, OUT, 5)
    for sy in (-150, 150):  # Motoren + Propeller
        rrect(c, 40, sy - 26, 130, 52, 24); fill_keep(c, col[1]); stroke(c, OUT, 5)
        c.save(); c.translate(178, sy); c.rotate(t * 30)
        c.move_to(0, -60); c.line_to(0, 60); c.set_line_width(8); c.set_source_rgba(.8, .85, .9, .45); c.stroke(); c.restore()
    # Rumpf (horizontal, Nase rechts)
    c.move_to(-260, 0); c.curve_to(-200, -34, 200, -40, 260, 0); c.curve_to(200, 40, -200, 34, -260, 0); c.close_path()
    fill_keep(c, col[1]); stroke(c, OUT, 6)
    rrect(c, 120, -18, 70, 36, 16); fill(c, (0.6, 0.85, 1, 0.7))  # Kanzel
    if lights:
        bl = 1 if (t % 1.2) < 0.15 else 0.2
        c.arc(60, -330, 10, 0, 2 * math.pi); fill(c, (1, .2, .2, bl)); c.arc(60, 330, 10, 0, 2 * math.pi); fill(c, (.2, 1, .4, bl))
    c.restore()


def radar_screen(c, x, y, r, t, blips=((0.4, 0.6), (0.7, 2.2), (0.55, 4.0)), scale=1.0):
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    rrect(c, -r - 40, -r - 40 + 12, 2 * r + 80, 2 * r + 80, 40); fill(c, (0, 0, 0, .35))
    rrect(c, -r - 40, -r - 40, 2 * r + 80, 2 * r + 80, 40); fill_keep(c, "#3b4450"); stroke(c, OUT, 8)
    c.arc(0, 0, r, 0, 2 * math.pi); fill(c, "#062b16")
    for k in (0.33, 0.66, 1.0):
        c.arc(0, 0, r * k, 0, 2 * math.pi); c.set_line_width(3); c.set_source_rgba(.3, 1, .5, .35); c.stroke()
    c.move_to(-r, 0); c.line_to(r, 0); c.move_to(0, -r); c.line_to(0, r); c.set_source_rgba(.3, 1, .5, .25); c.stroke()
    sw = (t * 2.2) % (2 * math.pi)
    for k in range(18):
        a0 = sw - k * 0.05
        c.move_to(0, 0); c.arc(0, 0, r, a0 - 0.05, a0); c.close_path(); fill(c, (.3, 1, .5, .32 * (1 - k / 18)))
    for rr, ang in blips:
        d = (sw - ang) % (2 * math.pi); a = max(0, 1 - d / 3)
        c.arc(math.cos(ang) * r * rr, math.sin(ang) * r * rr, 13, 0, 2 * math.pi); fill(c, (.6, 1, .6, a))
    c.restore()


def eye(c, x, y, s, t, open_=1.0, pupil=0.45, glow=0.0, look=(0, 0), iris="#3f8f4f"):
    """Großes Auge. pupil 0.3 (hell) … 0.75 (dunkel/weit). glow: leuchtender Rand (z. B. Nachtsicht)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0.01:
        for k in range(4):
            c.save(); c.scale(1, 0.62); c.arc(0, 0, 260 + k * 25, 0, 2 * math.pi); c.restore(); fill(c, (1, .85, .2, glow * 0.12))
    c.save(); c.scale(1, 0.6 * open_ + 0.02); c.arc(0, 0, 240, 0, 2 * math.pi); c.restore()
    c.save(); c.clip_preserve(); fill_keep(c, "#fbfbff")
    ix, iy = look[0] * 50, look[1] * 30
    c.arc(ix, iy, 120, 0, 2 * math.pi)
    g = cairo.RadialGradient(ix, iy, 20, ix, iy, 120); g.add_color_stop_rgba(0, *hexc("#a8e07a")); g.add_color_stop_rgba(1, *hexc(iris))
    c.set_source(g); c.fill()
    c.arc(ix, iy, 120 * pupil, 0, 2 * math.pi); fill(c, INK)
    c.arc(ix - 35, iy - 40, 22, 0, 2 * math.pi); fill(c, (1, 1, 1, .85))
    c.restore()
    c.save(); c.scale(1, 0.6 * open_ + 0.02); c.arc(0, 0, 240, 0, 2 * math.pi); c.restore(); stroke(c, OUT, 10)
    c.restore()
