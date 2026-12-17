"""Wiederverwendbare Objekte im „Was wenn?“-Look (Navy-Konturen, flache Comic-Farben)."""
import math, cairo
from anim import hexc, clamp, ease_out, back, prog, pop, rrect, fill, fill_keep, stroke
from waswenn import NAVY, WHITE, SUN, RED, BLUE, GRN, ORA, LILA, MINT, SICK, ctext, panel, burst, font

SKIN = "#FFC9A3"; SKIN_D = "#E8A57E"


def _lj(c): c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)


def germ(c, x, y, r, t, col=SICK, ph=0.0, mood="grins", scale=1.0):
    """Fieser Keim mit Stacheln. mood: grins | boese"""
    if scale <= 0.01: return
    c.save(); c.translate(x, y + math.sin(t * 4 + ph) * r * 0.15); c.rotate(math.sin(t * 2 + ph) * .3); c.scale(scale, scale); _lj(c)
    for k in range(8):
        a = k * math.pi / 4; c.move_to(r * .8 * math.cos(a), r * .8 * math.sin(a)); c.line_to(r * 1.35 * math.cos(a), r * 1.35 * math.sin(a))
    stroke(c, NAVY, max(4, r * .2))
    for k in range(8):
        a = k * math.pi / 4; c.arc(r * 1.4 * math.cos(a), r * 1.4 * math.sin(a), max(3, r * .2), 0, 2 * math.pi); fill(c, NAVY)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, max(4, r * .22))
    for sx in (-1, 1):
        c.arc(sx * r * .32, -r * .15, r * .2, 0, 2 * math.pi); fill(c, WHITE)
        c.arc(sx * r * .32, -r * .1, r * .09, 0, 2 * math.pi); fill(c, NAVY)
        if mood == "boese":
            c.move_to(sx * r * .55, -r * .45); c.line_to(sx * r * .12, -r * .3); stroke(c, NAVY, max(3, r * .1))
    c.arc(0, r * .25, r * .25, 0.1 * math.pi, .9 * math.pi); stroke(c, NAVY, max(3, r * .16))
    c.restore()


def good_bug(c, x, y, r, t, ph=0.0, scale=1.0):
    """Nützliches Haut-Bakterium (rund, blau, mit Herz-Lächeln)."""
    if scale <= 0.01: return
    c.save(); c.translate(x, y + math.sin(t * 3 + ph) * r * .12); c.scale(scale * 1.25, scale); _lj(c)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, "#7EC8FF"); stroke(c, NAVY, max(4, r * .2))
    for sx in (-1, 1):
        c.arc(sx * r * .32, -r * .1, r * .12, 0, 2 * math.pi); fill(c, NAVY)
    c.arc(0, r * .15, r * .3, 0.15 * math.pi, .85 * math.pi); stroke(c, NAVY, max(3, r * .14))
    c.restore()


def hand(c, x, y, s, dirt=0.0, ang=0.0, col=SKIN):
    """Offene Hand (Handfläche), Ursprung = Handgelenk-Mitte unten. dirt 0..1 = Schmutzflecken."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    c.move_to(-90, 160); c.line_to(-95, 10)
    for i, (fx, fl) in enumerate(((-70, 150), (-22, 185), (26, 175), (70, 140))):
        c.line_to(fx - 22, -fl + 30); c.arc(fx, -fl + 30, 22, math.pi, 0); c.line_to(fx + 22, 0 if i < 3 else 20)
    c.curve_to(120, -20, 150, -60, 165, -50); c.curve_to(185, -35, 150, 40, 110, 110); c.line_to(100, 160); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 11)
    # Fingernägel
    for fx, fl in ((-70, 150), (-22, 185), (26, 175), (70, 140)):
        rrect(c, fx - 13, -fl + 14, 26, 24, 9); fill_keep(c, "#FFE4D2"); stroke(c, NAVY, 5)
        if dirt > 0.3:
            c.rectangle(fx - 12, -fl + 32, 24, 5); fill(c, hexc("#6B5A2E", clamp((dirt - .3) * 1.6)))
    n = int(dirt * 9)
    for gx, gy, gr in ((-60, 40, 16), (10, 70, 13), (60, 20, 15), (-20, -60, 12), (40, 110, 14), (-55, 110, 12),
                       (90, -5, 11), (-10, 15, 17), (25, -100, 10))[:n]:
        c.arc(gx, gy, gr, 0, 6.3); fill(c, hexc("#6B8E23", .5))
    c.restore()


def toilet(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -70, -170, 140, 90, 16); fill_keep(c, WHITE); stroke(c, NAVY, 10)              # Spülkasten
    c.move_to(-110, -70); c.curve_to(-110, 60, 110, 60, 110, -70); c.close_path(); fill_keep(c, WHITE); stroke(c, NAVY, 10)
    c.save(); c.scale(1, .28); c.arc(0, -250, 105, 0, 2 * math.pi); c.restore(); fill_keep(c, "#DCE9FF"); stroke(c, NAVY, 8)
    c.move_to(-50, 30); c.line_to(-40, 110); c.line_to(40, 110); c.line_to(50, 30); fill_keep(c, WHITE); stroke(c, NAVY, 10)
    c.restore()


def door_handle(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -40, -110, 80, 220, 30); fill_keep(c, "#C9D3E6"); stroke(c, NAVY, 10)
    c.arc(0, 60, 16, 0, 2 * math.pi); fill(c, NAVY)
    rrect(c, -20, -50, 170, 46, 22); fill_keep(c, "#E6ECF7"); stroke(c, NAVY, 10)
    c.restore()


def phone(c, x, y, s, glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -70, -130, 140, 260, 26); fill_keep(c, NAVY); stroke(c, NAVY, 8)
    rrect(c, -58, -112, 116, 214, 14); fill(c, BLUE if glow <= 0 else "#6FB0FF")
    for i in range(3):
        rrect(c, -40, -88 + i * 54, 80, 34, 8); fill(c, (1, 1, 1, .55))
    rrect(c, -22, 110, 44, 8, 4); fill(c, (1, 1, 1, .5))
    c.restore()


def soap(c, x, y, s, t=0.0, bubbles=True):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -110, -55, 220, 110, 48); fill_keep(c, "#FF9EC2"); stroke(c, NAVY, 10)
    c.move_to(-70, -25); c.curve_to(-50, -38, -20, -40, 10, -38); stroke(c, (1, 1, 1, .8), 10)
    if bubbles:
        for i in range(6):
            ph = (t * .6 + i / 6) % 1
            bx = -80 + i * 32 + math.sin(t * 2 + i) * 12; by = -70 - ph * 220; br = 12 + i % 3 * 7
            c.arc(bx, by, br * (1 - ph * .3), 0, 2 * math.pi); fill_keep(c, (1, 1, 1, .35 * (1 - ph) + .2)); stroke(c, hexc(NAVY, .7 * (1 - ph)), 4)
    c.restore()


def stopwatch(c, x, y, r, frac, label, t=0.0, col=RED):
    c.save(); c.translate(x, y); _lj(c)
    rrect(c, -r * .18, -r * 1.32, r * .36, r * .25, 6); fill_keep(c, col); stroke(c, NAVY, 8)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 12)
    if frac > 0:
        c.move_to(0, 0); c.arc(0, 0, r * .82, -math.pi / 2, -math.pi / 2 + 2 * math.pi * clamp(frac)); c.close_path(); fill(c, hexc(col, .85))
    ctext(c, label, 0, 0, r * .55, WHITE, out=NAVY, ow=r * .08, comic=True)
    c.restore()


def magnifier(c, x, y, r, ang=-0.7):
    c.save(); c.translate(x, y); _lj(c)
    c.save(); c.rotate(ang); rrect(c, r * .9, -r * .16, r * 1.1, r * .32, r * .14); fill_keep(c, RED); stroke(c, NAVY, 10); c.restore()
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, NAVY, r * .2)
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, "#E6ECF7", r * .1)
    c.restore()


def big_number(c, s, x, y, size, col=SUN, scale=1.0, ang=-4, comic=True):
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(scale, scale)
    ctext(c, s, 0, 0, size, col, out=NAVY, ow=size * .12, comic=comic)
    c.restore()


def warn_panel(c, s, x, y, scale=1.0, t=0.0):
    """Hinweis-Schild „BITTE NICHT AUSPROBIEREN“ (rot-weiß gestreift)."""
    if scale <= 0.01: return
    c.save(); c.translate(x, y + math.sin(t * 5) * 3); c.rotate(math.radians(3)); c.scale(scale, scale)
    font(c, 52, True); w = c.text_extents(s).x_advance + 150; h = 110
    panel(c, -w / 2, -h / 2, w, h, WHITE, r=20, ow=10, dy=10)
    c.save(); rrect(c, -w / 2 + 10, -h / 2 + 10, 60, h - 20, 12); c.clip()
    for k in range(-3, 6): c.move_to(-w / 2 + k * 26, h / 2); c.line_to(-w / 2 + k * 26 + 60, -h / 2);
    stroke(c, RED, 12); c.restore()
    ctext(c, s, 35, 0, 52, RED, out=None, comic=True, drop=False)
    c.restore()


def comment_icon(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.move_to(-90, -60); c.line_to(90, -60); c.line_to(90, 50); c.line_to(-10, 50); c.line_to(-55, 95); c.line_to(-50, 50); c.line_to(-90, 50); c.close_path()
    fill_keep(c, WHITE); stroke(c, NAVY, 10)
    for i in range(3):
        c.arc(-40 + i * 40, -5 + math.sin(t * 6 + i) * 6, 11, 0, 2 * math.pi); fill(c, NAVY)
    c.restore()


# ---------- Weltall / Erde (ab Video 002) ----------
OCEAN = "#3FA7F5"; LAND = "#5CCB6B"; LAND_D = "#3FA552"; DESERT = "#E8C46A"
_CONTS = [(-0.55, -0.35, 0.32, 0.22), (-0.2, 0.15, 0.25, 0.38), (0.35, -0.3, 0.38, 0.2), (0.5, 0.25, 0.2, 0.18),
          (0.95, -0.1, 0.3, 0.3), (1.35, 0.3, 0.22, 0.16), (1.7, -0.35, 0.28, 0.18)]


def globe(c, x, y, r, rot=0.0, water=0.0, night=0.0, face=None, t=0.0):
    """Erdkugel. rot = Drehwinkel (Kontinente wandern seitlich), water 0..1 = Ozeane zu den Polen
    (Äquator wird trocken), night 0..1 = rechte Hälfte dunkel, face = Wenni-artiges Gesicht ('froh'|'schock')."""
    c.save(); c.translate(x, y); _lj(c)
    c.arc(r * .06, r * .08, r, 0, 2 * math.pi); fill(c, NAVY)
    c.save(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip()
    c.rectangle(-r, -r, 2 * r, 2 * r); fill(c, OCEAN if water < 1 else OCEAN)
    if water > 0:  # Land-Gürtel am Äquator wächst
        bw = r * (0.25 + 1.05 * ease_out(clamp(water)))
        c.rectangle(-r, -bw / 2, 2 * r, bw); fill(c, DESERT)
        c.rectangle(-r, -bw / 2, 2 * r, bw * 0.18); fill(c, LAND_D)
    for (cx, cy, w, h) in _CONTS:
        px = ((cx + rot) % 2.4) - 1.2
        c.save(); c.translate(px * r, cy * r); c.scale(w * r, h * r); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        fill_keep(c, LAND); stroke(c, NAVY, max(3, r * .025))
    c.save(); c.translate(0, -r * .92); c.scale(r * .7, r * .16); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill(c, WHITE)
    c.save(); c.translate(0, r * .92); c.scale(r * .7, r * .16); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill(c, WHITE)
    if night > 0:
        c.rectangle(0, -r, r, 2 * r); fill(c, (0.07, 0.05, 0.2, 0.62 * clamp(night)))
    c.restore()
    # Glanz + Kontur
    c.arc(-r * .35, -r * .35, r * .25, math.pi * 1.0, math.pi * 1.5); stroke(c, (1, 1, 1, .6), r * .06)
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, NAVY, max(8, r * .05))
    if face:
        for sx in (-1, 1):
            if face == "froh":
                c.arc(sx * r * .28, -r * .05, r * .09, math.pi * 1.1, math.pi * 1.9); stroke(c, NAVY, r * .04)
            else:
                c.arc(sx * r * .28, -r * .08, r * .12, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, r * .03)
                c.arc(sx * r * .28, -r * .05, r * .055, 0, 2 * math.pi); fill(c, NAVY)
        if face == "froh":
            c.arc(0, r * .15, r * .18, 0.1 * math.pi, .9 * math.pi); stroke(c, NAVY, r * .04)
        else:
            c.save(); c.translate(0, r * .28); c.scale(.8, 1.1); c.arc(0, 0, r * .1, 0, 2 * math.pi); c.restore(); fill(c, NAVY)
    c.restore()


def moon(c, x, y, r, t=0.0):
    c.save(); c.translate(x, y); _lj(c)
    c.arc(r * .08, r * .1, r, 0, 2 * math.pi); fill(c, NAVY)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, "#E9E6F5"); stroke(c, NAVY, max(6, r * .07))
    for cx, cy, cr in ((-.35, -.2, .22), (.3, .25, .17), (.15, -.45, .12), (-.2, .45, .1)):
        c.arc(cx * r, cy * r, cr * r, 0, 2 * math.pi); fill_keep(c, "#C9C3E0"); stroke(c, NAVY, max(3, r * .03))
    c.restore()


def sun(c, x, y, r, t=0.0):
    c.save(); c.translate(x, y); c.rotate(t * .4); _lj(c)
    burst(c, 0, 0, r * 1.45, 12, 0.72); fill_keep(c, ORA); stroke(c, NAVY, max(6, r * .06))
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, SUN); stroke(c, NAVY, max(6, r * .07))
    c.restore()


def wind_lines(c, x0, x1, ys, t, speed=1.0, col=WHITE, w=14):
    """Fliegende Wind-Streifen von links nach rechts."""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, y in enumerate(ys):
        ph = (t * speed * 1.4 + i * 0.37) % 1
        xa = x0 + (x1 - x0) * ph; L = 160 + 60 * (i % 3)
        c.move_to(xa - L, y); c.curve_to(xa - L * .5, y - 12, xa - L * .2, y + 12, xa, y)
        stroke(c, NAVY, w + 8); c.move_to(xa - L, y); c.curve_to(xa - L * .5, y - 12, xa - L * .2, y + 12, xa, y); stroke(c, col, w)


def calendar(c, x, y, s, top="1 TAG", big="365", sub="TAGE LANG"):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -170, -190, 340, 380, WHITE, r=30, ow=10, dy=12)
    rrect(c, -170, -190, 340, 100, 30); fill_keep(c, RED); stroke(c, NAVY, 10)
    for sx in (-1, 1):
        rrect(c, sx * 90 - 12, -220, 24, 60, 12); fill_keep(c, WHITE); stroke(c, NAVY, 8)
    ctext(c, top, 0, -140, 56, WHITE, out=None, comic=True, drop=False)
    ctext(c, big, 0, 10, 140, NAVY, out=None, comic=True, drop=False)
    ctext(c, sub, 0, 120, 44, BLUE, out=None, drop=False)
    c.restore()


# ---------- Zähne (ab Video 003) ----------
ENAMEL = "#FFFDF4"; GUM = "#FF8FA8"; GUM_D = "#E85A7E"; PLAQUE = "#E9D36A"; TARTAR = "#C9A24A"


def tooth(c, x, y, s, t=0.0, plaque=0.0, tartar=0.0, gum=0.0, face="froh", shine=0.0):
    """Backenzahn mit Zahnfleisch. Ursprung = Mitte Zahnkrone. plaque 0..1 gelber Film,
    tartar 0..1 harte braune Kruste am Zahnfleischrand, gum 0..1 entzündet (rot, geschwollen),
    face: froh | eklig | schock | traurig | None; shine 0..1 Glitzer."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    def crown():
        c.new_sub_path()
        c.move_to(-150, -40)
        c.curve_to(-170, -160, -90, -190, -50, -150); c.curve_to(-20, -125, 20, -125, 50, -150)
        c.curve_to(90, -190, 170, -160, 150, -40)
        c.curve_to(140, 60, 120, 140, 95, 230); c.curve_to(80, 270, 45, 260, 35, 220)
        c.curve_to(25, 170, -25, 170, -35, 220); c.curve_to(-45, 260, -80, 270, -95, 230)
        c.curve_to(-120, 140, -140, 60, -150, -40); c.close_path()
    c.save(); c.translate(12, 16); crown(); fill(c, NAVY); c.restore()
    crown(); fill_keep(c, ENAMEL); stroke(c, NAVY, 12)
    if plaque > 0:
        c.save(); crown(); c.clip()
        c.rectangle(-200, -220, 400, 520); fill(c, hexc(PLAQUE, 0.75 * clamp(plaque)))
        for k, (px, py, pr) in enumerate(((-90, -60, 26), (40, -20, 22), (80, 60, 18), (-40, 70, 24), (0, -100, 16), (-110, 20, 15))):
            if plaque > k / 7: c.arc(px, py + math.sin(t * 2 + k) * 3, pr, 0, 2 * math.pi); fill(c, hexc("#D7B743", 0.8))
        c.restore()
    # Zahnfleisch (unten, verdeckt die Wurzeln teilweise)
    gc = GUM if gum < 0.5 else GUM_D
    sw = 1 + 0.12 * gum
    c.save(); c.translate(0, 150); c.scale(1, sw)
    c.new_sub_path(); c.move_to(-230, 30); c.curve_to(-170, -30, -120, -20, -60, 10); c.curve_to(-20, -15, 20, -15, 60, 10)
    c.curve_to(120, -20, 170, -30, 230, 30); c.line_to(230, 150); c.line_to(-230, 150); c.close_path()
    fill_keep(c, gc); stroke(c, NAVY, 12)
    c.restore()
    if gum > 0.6:
        for k, dx in enumerate((-80, 70)):
            dy = 175 + ((t * 40 + k * 30) % 60)
            c.move_to(dx, dy - 22); c.curve_to(dx + 14, dy, dx + 10, dy + 14, dx, dy + 14); c.curve_to(dx - 10, dy + 14, dx - 14, dy, dx, dy - 22)
            fill_keep(c, "#E8243C"); stroke(c, NAVY, 4)
    if tartar > 0:
        for k in range(9):
            if tartar > k / 9:
                tx = -120 + k * 30; ty = 132 - 8 * math.sin(k)
                c.arc(tx, ty, 17 + (k % 3) * 3, 0, 2 * math.pi); fill_keep(c, TARTAR); stroke(c, NAVY, 5)
    if face:
        for sx in (-1, 1):
            ex, ey = sx * 52, -40
            if face == "froh":
                c.arc(ex, ey + 6, 20, math.pi * 1.1, math.pi * 1.9); stroke(c, NAVY, 10)
            else:
                c.arc(ex, ey, 22 if face != "schock" else 27, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 7)
                c.arc(ex, ey + 4, 10, 0, 2 * math.pi); fill(c, NAVY)
                if face in ("eklig", "traurig"):
                    c.move_to(ex - 22 * sx, ey - 36); c.line_to(ex + 20 * sx, ey - 28 - 10 * (face == "eklig")); stroke(c, NAVY, 8)
        if face == "froh":
            c.move_to(-34, 20); c.curve_to(-20, 56, 20, 56, 34, 20); c.close_path(); fill_keep(c, NAVY); stroke(c, NAVY, 6)
        elif face == "schock":
            c.save(); c.translate(0, 40); c.scale(0.8, 1.1); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); fill(c, NAVY)
        elif face == "eklig":
            c.move_to(-30, 34)
            for k in range(1, 7): c.line_to(-30 + k * 10, 34 + (7 if k % 2 else -4))
            stroke(c, NAVY, 8)
        else:
            c.move_to(-28, 46); c.curve_to(-12, 28, 12, 28, 28, 46); stroke(c, NAVY, 8)
        for sx in (-1, 1):
            c.save(); c.translate(sx * 95, 5); c.scale(1.4, 1); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore(); fill(c, hexc(RED, 0.3))
    if shine > 0:
        from anim import sparkle
        for k, (px, py) in enumerate(((-150, -170), (170, -120), (140, 40))):
            a = 0.5 + 0.5 * math.sin(t * 6 + k * 2)
            c.save(); c.translate(px, py); c.scale(shine * a + .01, shine * a + .01)
            burst(c, 0, 0, 34, 4, 0.3); fill_keep(c, SUN); stroke(c, NAVY, 5); c.restore()
    c.restore()


def toothbrush(c, x, y, s, ang=0.0, col=BLUE, scrub=0.0, t=0.0):
    """Zahnbürste (markenlos). Ursprung = Bürstenkopf-Mitte; scrub 0..1 schrubbt hin und her."""
    c.save(); c.translate(x + math.sin(t * 22) * 22 * scrub, y); c.rotate(ang); c.scale(s, s); _lj(c)
    rrect(c, 60 + 8, -26 + 10, 420, 52, 26); fill(c, NAVY)
    rrect(c, 60, -26, 420, 52, 26); fill_keep(c, col); stroke(c, NAVY, 10)
    rrect(c, -90 + 8, -22 + 10, 170, 44, 18); fill(c, NAVY)
    rrect(c, -90, -22, 170, 44, 18); fill_keep(c, col); stroke(c, NAVY, 10)
    for k in range(7):
        bx = -78 + k * 22
        rrect(c, bx, -95, 16, 75, 6); fill_keep(c, WHITE if k % 2 else "#BDE7FF"); stroke(c, NAVY, 5)
    c.restore()


def toothpaste(c, x, y, s, ang=0.0):
    """Zahnpasta-Tube (markenlos) mit Aufschrift FLUORID."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    def tube():
        c.new_sub_path(); c.move_to(-150, -70); c.line_to(150, -55); c.line_to(150, 55); c.line_to(-150, 70); c.close_path()
    c.save(); c.translate(10, 12); tube(); fill(c, NAVY); c.restore()
    tube(); fill_keep(c, WHITE); stroke(c, NAVY, 10)
    c.rectangle(-150, -18, 300, 36); fill(c, RED)
    ctext(c, "FLUORID", 0, 0, 40, WHITE, out=None, comic=True, drop=False)
    rrect(c, 150, -30, 50, 60, 10); fill_keep(c, BLUE); stroke(c, NAVY, 8)
    c.restore()


def stink_cloud(c, x, y, s, t=0.0, a=1.0):
    """Grüne Mundgeruch-Wolke mit Kringeln."""
    if a <= 0.01: return
    c.save(); c.translate(x + math.sin(t * 2) * 10, y - (t * 20 % 30)); c.scale(s, s); _lj(c)
    c.push_group()
    for k, (cx, cy, r) in enumerate(((-60, 0, 55), (0, -30, 65), (65, 0, 55), (0, 30, 50))):
        c.arc(cx, cy, r, 0, 2 * math.pi); c.close_path()
    fill_keep(c, SICK); stroke(c, NAVY, 9)
    for k in range(3):
        ox = -50 + k * 50
        c.move_to(ox - 14, -10); c.curve_to(ox, -40, ox + 14, 20, ox + 14, -10); stroke(c, "#6B8E23", 7)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


# ---------- Meer / Hai (ab Video 004) ----------
SHARK = "#7D93AE"; SHARK_L = "#E8EEF5"; SEA = "#2B6CC4"; SAND = "#F2D27A"


def shark(c, x, y, s, t=0.0, mouth=0.3, mood="froh", tail_speed=1.0, flip=False, col=SHARK, spots=False, tilt=0.0):
    """Comic-Hai im Profil (schaut nach rechts, flip=True nach links). Ursprung = Körpermitte.
    mouth 0..1 offen; mood: froh | schock | schlaf | ernst; spots=True Walhai-Punkte."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(-s if flip else s, s); _lj(c)
    wag = math.sin(t * 7 * tail_speed) * 0.22 * min(1.0, tail_speed)
    def body():
        c.new_sub_path()
        c.move_to(330, 10)
        c.curve_to(300, -90, 120, -130, -60, -100)
        c.curve_to(-180, -80, -260, -40, -300, -10)
        c.line_to(-300, 20)
        c.curve_to(-240, 50, -150, 95, -40, 100)
        c.curve_to(120, 110, 290, 90, 330, 10); c.close_path()
    # Schwanzflosse (wedelt)
    c.save(); c.translate(-290, 5); c.rotate(wag)
    c.new_sub_path(); c.move_to(20, -10); c.line_to(-120, -150); c.curve_to(-110, -60, -95, -20, -80, 0)
    c.curve_to(-95, 30, -110, 70, -115, 110); c.line_to(20, 20); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 11); c.restore()
    # Rückenflosse
    c.new_sub_path(); c.move_to(-40, -100); c.curve_to(-20, -190, 20, -230, 40, -235); c.curve_to(30, -170, 50, -125, 80, -105); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 11)
    c.save(); c.translate(12, 14); body(); fill(c, NAVY); c.restore()
    body(); fill_keep(c, col); stroke(c, NAVY, 12)
    # heller Bauch
    c.save(); body(); c.clip()
    c.new_sub_path(); c.move_to(330, 30); c.curve_to(200, 40, 0, 50, -300, 10); c.line_to(-300, 200); c.line_to(340, 200); c.close_path(); fill(c, SHARK_L)
    if spots:
        for i in range(14):
            sx, sy = -230 + (i * 37) % 480, -70 + (i * 53) % 110
            c.arc(sx, sy, 9, 0, 2 * math.pi); fill(c, WHITE)
    c.restore()
    body(); stroke(c, NAVY, 12)
    # Brustflosse
    c.new_sub_path(); c.move_to(80, 70); c.curve_to(40, 150, 0, 190, -30, 200); c.curve_to(10, 140, 20, 100, 20, 80); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 10)
    # Kiemenschlitze
    for k in range(3):
        gx = 140 - k * 26
        c.move_to(gx, -35); c.curve_to(gx - 10, 0, gx - 10, 20, gx, 50); stroke(c, NAVY, 7)
    # Auge
    ex, ey = 235, -30
    if mood == "schlaf":
        c.arc(ex, ey, 20, 0.1 * math.pi, 0.9 * math.pi); stroke(c, NAVY, 8)
    else:
        r = 30 if mood == "schock" else 24
        c.arc(ex, ey, r, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 7)
        c.arc(ex + 5, ey + 3, 11 if mood != "schock" else 8, 0, 2 * math.pi); fill(c, NAVY)
        if mood == "ernst": c.move_to(ex - 30, ey - 34); c.line_to(ex + 25, ey - 22); stroke(c, NAVY, 8)
    # Maul
    m = clamp(mouth)
    c.new_sub_path(); c.move_to(320, 25); c.curve_to(260, 30, 200, 35, 170, 40)
    c.curve_to(200, 45 + 70 * m, 270, 45 + 75 * m, 320, 25 + 45 * m); c.close_path()
    fill_keep(c, NAVY if m > 0.15 else col); stroke(c, NAVY, 8)
    if m > 0.15:
        for k in range(5):
            tx = 190 + k * 25
            c.move_to(tx, 36); c.line_to(tx + 9, 52); c.line_to(tx + 18, 36); c.close_path(); fill(c, WHITE)
    else:
        c.move_to(175, 40); c.curve_to(230, 50, 280, 48, 315, 28); stroke(c, NAVY, 8)
    c.restore()


def bubbles(c, x, y, t, n=6, spread=60, col=(1, 1, 1, 0.85), size=1.0, rise=1.0):
    """Aufsteigende Luft-/Wasserblasen."""
    for k in range(n):
        ph = (t * 0.6 * rise + k / n) % 1.0
        bx = x + math.sin(k * 2.3 + t * 2) * spread * 0.5
        by = y - ph * 320 * size
        r = (8 + (k % 3) * 6) * size
        c.arc(bx, by, r, 0, 2 * math.pi); c.set_source_rgba(*col); c.set_line_width(5 * size); c.stroke()


def water_arrows(c, x0, x1, y, t, col=WHITE, n=3, gap=50):
    """Wasserstrom-Pfeile von x0 nach x1 (gerade, animiert)."""
    for k in range(n):
        yy = y + (k - (n - 1) / 2) * gap
        off = (t * 300 + k * 80) % 160
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for xx in range(int(x0 - 160 + off), int(x1), 160):
            if xx < x0: continue
            c.move_to(xx, yy); c.line_to(min(xx + 90, x1), yy); stroke(c, NAVY, 16)
            c.move_to(xx, yy); c.line_to(min(xx + 90, x1), yy); stroke(c, col, 8)


def seabed(c, y, t=0.0):
    """Sandiger Meeresgrund mit Seegras."""
    from anim import W
    _lj(c)
    c.new_sub_path(); c.move_to(-20, y); c.line_to(0, y)
    for k in range(9): c.curve_to(k * 135 + 40, y - 30, k * 135 + 95, y + 20, (k + 1) * 135, y)
    c.line_to(W + 20, 2000); c.line_to(-20, 2000); c.close_path(); fill_keep(c, SAND); stroke(c, NAVY, 10)
    for k, sx in enumerate((90, 160, 870, 950, 1010)):
        sway = math.sin(t * 2 + k) * 25
        c.move_to(sx, y + 10); c.curve_to(sx + sway, y - 80, sx - sway, y - 140, sx + sway * 1.4, y - 200)
        stroke(c, NAVY, 20); c.move_to(sx, y + 10); c.curve_to(sx + sway, y - 80, sx - sway, y - 140, sx + sway * 1.4, y - 200); stroke(c, "#2DBE6C", 11)


def oil_liver(c, x, y, s, t=0.0, label=True):
    """Große ölige Leber (Comic) mit Öltropfen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    def lv():
        c.new_sub_path(); c.move_to(-160, -20); c.curve_to(-150, -110, 60, -120, 170, -60)
        c.curve_to(200, -30, 160, 40, 60, 70); c.curve_to(-40, 100, -170, 70, -160, -20); c.close_path()
    c.save(); c.translate(10, 12); lv(); fill(c, NAVY); c.restore()
    lv(); fill_keep(c, "#C2566B"); stroke(c, NAVY, 11)
    for k, (dx, dy) in enumerate(((-60, -20), (30, -40), (90, 10), (-10, 30))):
        bob = math.sin(t * 3 + k) * 6
        c.move_to(dx, dy - 26 + bob); c.curve_to(dx + 18, dy + bob, dx + 14, dy + 18 + bob, dx, dy + 18 + bob)
        c.curve_to(dx - 14, dy + 18 + bob, dx - 18, dy + bob, dx, dy - 26 + bob); fill_keep(c, SUN); stroke(c, NAVY, 5)
    if label: ctext(c, "ÖL", 0, 125, 54, SUN, comic=True)
    c.restore()


# ---------- Auge (ab Video 005) ----------
IRIS = "#2F7FE0"; SCLERA = "#FFFFFF"; LIDSKIN = "#FFC9A3"; VEIN = "#E8243C"


def _mix(a, b, k):
    a, b = hexc(a), hexc(b); k = clamp(k)
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3)) + (1,)


def eye(c, x, y, s, t=0.0, lid=0.0, dry=0.0, look=(0, 0), wet=1.0, lashes=True, iris=IRIS):
    """Großes Comic-Auge (Mandelform). lid 0..1 = Lid geschlossen, dry 0..1 = rote Äderchen + trockene Flecken,
    wet 0..1 = Glanz des Tränenfilms, look = Blickrichtung. Ursprung = Augenmitte, Breite ≈ 520*s."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    def shape():
        c.new_sub_path(); c.move_to(-260, 0); c.curve_to(-150, -190, 150, -190, 260, 0); c.curve_to(150, 190, -150, 190, -260, 0); c.close_path()
    c.save(); c.translate(14, 18); shape(); fill(c, NAVY); c.restore()
    shape(); fill_keep(c, _mix(SCLERA, "#FFE1E1", dry * .8)); c.save(); c.clip()
    # Äderchen
    if dry > 0.05:
        for k in range(8):
            a = k * 0.8 + 0.3; sx = -1 if k % 2 else 1
            x0 = sx * 250; y0 = (k - 4) * 30
            c.move_to(x0, y0); c.curve_to(x0 * .8, y0 + 20, x0 * .65, y0 - 25, x0 * (0.75 - 0.25 * dry), y0 * .4)
            stroke(c, hexc(VEIN, clamp(dry * 1.3)), 5)
    # Iris + Pupille
    lx, ly = look[0] * 60, look[1] * 30
    c.arc(lx, ly, 112, 0, 2 * math.pi); fill_keep(c, iris); stroke(c, NAVY, 10)
    for k in range(12):
        a = k * math.pi / 6; c.move_to(lx + 55 * math.cos(a), ly + 55 * math.sin(a)); c.line_to(lx + 100 * math.cos(a), ly + 100 * math.sin(a))
    stroke(c, (1, 1, 1, .25), 6)
    c.arc(lx, ly, 48, 0, 2 * math.pi); fill(c, NAVY)
    # trockene Flecken (Tränenfilm reißt auf)
    if dry > 0.1:
        for k, (dx, dy, r) in enumerate(((-150, -40, 34), (120, 50, 28), (-40, 85, 24), (170, -60, 22), (30, -95, 20))):
            a = clamp(dry * 2.2 - k * .3)
            if a > 0:
                c.save(); c.translate(dx, dy); c.scale(1.4, 1); c.arc(0, 0, r * a, 0, 2 * math.pi); c.restore()
                fill(c, (0.93, 0.83, 0.6, .75))
    # Glanz (Tränenfilm)
    if wet > 0:
        c.arc(lx - 38, ly - 42, 26, 0, 2 * math.pi); fill(c, (1, 1, 1, .95 * wet))
        c.arc(lx + 40, ly + 30, 11, 0, 2 * math.pi); fill(c, (1, 1, 1, .8 * wet))
        c.move_to(-190, -60); c.curve_to(-120, -130, -20, -140, 60, -128); stroke(c, (1, 1, 1, .55 * wet), 12)
    # Oberlid (schließt sich von oben)
    if lid > 0:
        yl = -170 + 345 * clamp(lid)
        c.move_to(-280, -260); c.line_to(280, -260); c.line_to(280, 0); c.curve_to(150, yl, -150, yl, -280, 0); c.close_path()
        fill_keep(c, LIDSKIN); stroke(c, NAVY, 12)
    c.restore()
    shape(); stroke(c, NAVY, 14)
    # Wimpern (an der Lidkante)
    if lashes:
        yl = -142.5 + 285 * clamp(lid) if lid > 0 else -142.5
        for k in range(1, 6):
            u = k / 6.0
            bx = 3 * (1 - u) ** 2 * u * -150 + 3 * (1 - u) * u * u * 150 + u ** 3 * 260 + (1 - u) ** 3 * -260
            by = (3 * (1 - u) ** 2 * u + 3 * (1 - u) * u * u) * (yl * 190 / 142.5 if lid <= 0 else -170 + 345 * clamp(lid))
            c.move_to(bx, by); c.line_to(bx * 1.15, by - 55); stroke(c, NAVY, 11)
    c.restore()


def wiper(c, x, y, s, ang=0.0):
    """Scheibenwischer-Arm (dreht um Fußpunkt x,y)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    rrect(c, -14, -380, 28, 380, 14); fill_keep(c, NAVY); stroke(c, NAVY, 6)
    rrect(c, -22, -470, 44, 190, 12); fill_keep(c, "#3C3566"); stroke(c, NAVY, 8)
    c.arc(0, 0, 34, 0, 2 * math.pi); fill_keep(c, "#3C3566"); stroke(c, NAVY, 8)
    c.restore()


def dust(c, x, y, r, t, n=10, a=1.0, seed=0):
    """Staubkörnchen, die um einen Punkt treiben."""
    if a <= 0.01: return
    for k in range(n):
        ph = seed + k * 2.39
        px = x + r * math.cos(ph + t * .6) * (0.4 + 0.6 * ((k * 37) % 10) / 10)
        py = y + r * .6 * math.sin(ph * 1.3 + t * .5)
        c.arc(px, py, 7 + (k % 3) * 4, 0, 2 * math.pi); fill_keep(c, hexc("#B89A72", a)); stroke(c, hexc(NAVY, a), 3)


def eye_drops(c, x, y, s, t=0.0, drip=0.0):
    """Tropfflasche (künstliche Tränen, markenlos); drip 0..1 lässt einen Tropfen fallen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -70, -60, 140, 200, WHITE, r=30, ow=10, dy=10)
    rrect(c, -70, -10, 140, 80, 10); fill_keep(c, MINT); stroke(c, NAVY, 8)
    ctext(c, "+", 0, 30, 70, WHITE, out=None, drop=False)
    c.move_to(-40, -60); c.line_to(-14, -150); c.line_to(14, -150); c.line_to(40, -60); c.close_path(); fill_keep(c, WHITE); stroke(c, NAVY, 10)
    c.restore()
    if drip > 0: tear_drop(c, x, y - 170 * s - 10 + 260 * s * clamp(drip), 22 * s, 1 - clamp(drip - .8) * 5)


def tear_drop(c, x, y, r, a=1.0):
    if a <= 0.01: return
    c.save(); c.translate(x, y); _lj(c)
    c.move_to(0, -r * 1.6); c.curve_to(r * .9, -r * .3, r, r * .4, 0, r); c.curve_to(-r, r * .4, -r * .9, -r * .3, 0, -r * 1.6); c.close_path()
    fill_keep(c, hexc("#7FC8FF", a)); stroke(c, hexc(NAVY, a), max(4, r * .15))
    c.arc(-r * .3, 0, r * .22, 0, 2 * math.pi); fill(c, (1, 1, 1, .8 * a))
    c.restore()


def plaster(c, x, y, s, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    rrect(c, -150, -40, 300, 80, 40); fill_keep(c, "#F4C99A"); stroke(c, NAVY, 9)
    rrect(c, -50, -30, 100, 60, 12); fill_keep(c, "#FBE3C6"); stroke(c, NAVY, 6)
    for i in range(-2, 3):
        for j in (-1, 1):
            c.arc(i * 40 + (90 if i > 0 else -90 if i < 0 else 0) * 0, j * 18, 4, 0, 2 * math.pi)
    c.restore()


def screen(c, x, y, s, t=0.0, glow=1.0):
    """Monitor (markenlos) mit leuchtendem Bildschirm."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -260, -170, 520, 330, "#2A2260", r=26, ow=12, dy=12)
    rrect(c, -230, -140, 460, 270, 14); fill(c, _mix("#2A2260", "#9FD3FF", glow))
    for k in range(4):
        rrect(c, -190, -110 + k * 55, 240 + 100 * math.sin(t * 2 + k), 26, 13); fill(c, (1, 1, 1, .6 * glow))
    rrect(c, -30, 160, 60, 70, 6); fill_keep(c, "#3C3566"); stroke(c, NAVY, 8)
    rrect(c, -120, 225, 240, 30, 15); fill_keep(c, "#3C3566"); stroke(c, NAVY, 8)
    c.restore()


# ---------- Sonne aus / Himmel (ab Video 006) ----------
def sun_dim(c, x, y, r, t=0.0, off=0.0, face=None):
    """Sonne, die „ausgeht“: off 0..1 (0 = hell, 1 = dunkle Kugel). face: 'froh' | 'schlaf' | 'schock' | None."""
    c.save(); c.translate(x, y); _lj(c)
    if off < 1:
        g = cairo.RadialGradient(0, 0, r * .8, 0, 0, r * 2.4)
        g.add_color_stop_rgba(0, 1, .85, .25, .55 * (1 - off)); g.add_color_stop_rgba(1, 1, .85, .25, 0)
        c.set_source(g); c.arc(0, 0, r * 2.4, 0, 2 * math.pi); c.fill()
    c.save(); c.rotate(t * .4)
    burst(c, 0, 0, r * (1.45 - .3 * off), 12, 0.72); fill_keep(c, _mix(ORA, "#3C3566", off)); stroke(c, NAVY, max(6, r * .06))
    c.restore()
    c.arc(r * .06, r * .08, r, 0, 2 * math.pi); fill(c, NAVY)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, _mix(SUN, "#2E2858", off)); stroke(c, NAVY, max(6, r * .07))
    if face:
        ec = _mix(NAVY, "#8E86C9", off)
        for sx in (-1, 1):
            if face == "schlaf":
                c.arc(sx * r * .32, -r * .05, r * .13, math.pi * .1, math.pi * .9); stroke(c, ec, r * .06)
            elif face == "schock":
                c.arc(sx * r * .32, -r * .1, r * .15, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, r * .04)
                c.arc(sx * r * .32, -r * .06, r * .07, 0, 2 * math.pi); fill(c, NAVY)
            else:
                c.arc(sx * r * .32, -r * .02, r * .12, math.pi * 1.1, math.pi * 1.9); stroke(c, ec, r * .06)
        if face == "schock":
            c.save(); c.translate(0, r * .35); c.scale(.8, 1.1); c.arc(0, 0, r * .12, 0, 2 * math.pi); c.restore(); fill(c, NAVY)
        elif face == "schlaf":
            c.move_to(-r * .15, r * .35); c.line_to(r * .15, r * .35); stroke(c, ec, r * .05)
        else:
            c.arc(0, r * .2, r * .25, 0.1 * math.pi, .9 * math.pi); stroke(c, ec, r * .06)
    c.restore()


def star(c, x, y, r, t=0.0, ph=0.0, col=SUN, a=1.0):
    """Funkelnder Comic-Stern (5 Zacken)."""
    if a <= 0.01 or r <= 0.5: return
    rr = r * (0.85 + 0.15 * math.sin(t * 4 + ph))
    c.save(); c.translate(x, y); c.rotate(math.sin(t + ph) * .15); _lj(c)
    for k in range(10):
        q = rr if k % 2 == 0 else rr * .45; an = -math.pi / 2 + k * math.pi / 5
        (c.move_to if k == 0 else c.line_to)(q * math.cos(an), q * math.sin(an))
    c.close_path(); fill_keep(c, hexc(col, a)); stroke(c, hexc(NAVY, a), max(3, r * .18))
    c.restore()


def starfield(c, t, a=1.0, n=40, y0=0, y1=1300, seed=3):
    for k in range(n):
        x = (k * 263 + seed * 97) % 1080; y = y0 + ((k * 151 + seed * 41) % max(1, (y1 - y0)))
        r = 8 + (k * 7) % 14
        star(c, x, y, r * clamp(a * 1.5 - (k % 5) * .1), t, ph=k, col=SUN if k % 4 else WHITE, a=clamp(a))


def light_ray(c, x0, y0, x1, y1, frac, col=SUN, w=34):
    """Lichtstrahl, der von (x0,y0) nach (x1,y1) wandert; frac 0..1 = Spitze."""
    if frac <= 0: return
    xe, ye = x0 + (x1 - x0) * clamp(frac), y0 + (y1 - y0) * clamp(frac)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0); c.line_to(xe, ye); stroke(c, NAVY, w + 14)
    c.move_to(x0, y0); c.line_to(xe, ye); stroke(c, col, w)
    c.arc(xe, ye, w * .9, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 8)


def cricket(c, x, y, s, t=0.0, chirp=0.0, flip=False):
    """Comic-Grille; chirp 0..1 lässt die Flügel vibrieren + Noten aufsteigen."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); _lj(c)
    vib = math.sin(t * 60) * 6 * chirp
    for k, sx in enumerate((-60, 0, 60)):
        c.move_to(sx, 30); c.line_to(sx - 25, 95); c.line_to(sx - 45, 100); stroke(c, NAVY, 9)
    c.move_to(80, 10); c.curve_to(10, -120, -140, -60, -190, 70); stroke(c, NAVY, 14)  # Sprungbein
    c.move_to(80, 10); c.curve_to(10, -120, -140, -60, -190, 70); stroke(c, "#4FA84A", 7)
    c.save(); c.scale(1.6, 0.75); c.arc(0, 0, 90, 0, 2 * math.pi); c.restore(); fill_keep(c, "#6DC45A"); stroke(c, NAVY, 10)
    c.save(); c.translate(-20, -18 + vib * .3); c.rotate(-0.08 + vib * .01); c.scale(1.4, .5); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
    fill_keep(c, "#8FD677"); stroke(c, NAVY, 8)
    c.arc(150, -10, 55, 0, 2 * math.pi); fill_keep(c, "#6DC45A"); stroke(c, NAVY, 10)
    c.arc(165, -25, 18, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 5); c.arc(170, -24, 8, 0, 2 * math.pi); fill(c, NAVY)
    c.move_to(180, -55); c.curve_to(230, -160, 300, -170, 330, -130); stroke(c, NAVY, 6)
    c.move_to(170, -60); c.curve_to(190, -170, 250, -200, 290, -190); stroke(c, NAVY, 6)
    c.restore()
    if chirp > 0.05:
        for k in range(3):
            ph = (t * .8 + k / 3) % 1
            ctext(c, "♪" if k % 2 else "♫", x + (60 + 50 * k) * (-1 if flip else 1), y - 120 - 220 * ph, 64, SUN, out=NAVY, ow=7, drop=False)


def thermometer(c, x, y, s, level=0.7, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -38, -300, 76, 330, 38); fill_keep(c, WHITE); stroke(c, NAVY, 10)
    c.arc(0, 60, 70, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 10)
    hh = 300 * clamp(level)
    rrect(c, -18, 20 - hh, 36, hh + 20, 18); fill(c, col)
    for k in range(6):
        c.move_to(38, -260 + k * 50); c.line_to(62, -260 + k * 50); stroke(c, NAVY, 6)
    c.restore()


def switch(c, x, y, s, on=1.0):
    """Lichtschalter (Wippe); on 0..1."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -110, -160, 220, 320, WHITE, r=30, ow=10, dy=12)
    rrect(c, -55, -100, 110, 200, 20); fill_keep(c, "#E6ECF7"); stroke(c, NAVY, 8)
    yy = -50 + 100 * (1 - clamp(on))
    rrect(c, -45, yy - 45, 90, 90, 16); fill_keep(c, SUN if on > .5 else "#9C96C2"); stroke(c, NAVY, 8)
    ctext(c, "AN" if on > .5 else "AUS", 0, yy, 34, NAVY, out=None, comic=True, drop=False)
    c.restore()


# ---------- Bett / Kissen / Milben (ab Video 007) ----------
PILLOW = "#F4F1FF"; PILLOW_D = "#D9D2F5"; MITE = "#E9B98A"; MITE_D = "#C98F5E"; POOP = "#7A5232"


def _face(c, x, y, r, mood="froh", look=(0, 0)):
    """Mini-Comicgesicht (Augen + Mund) für Objekte."""
    lx, ly = look
    for sx in (-1, 1):
        ex = x + sx * r * .55
        c.arc(ex, y, r * .32, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, max(3, r * .09))
        pr = r * (.22 if mood == "schock" else .16)
        c.arc(ex + lx * r * .1, y + ly * r * .1, pr, 0, 2 * math.pi); fill(c, NAVY)
    my = y + r * .62
    if mood == "froh":
        c.arc(x, my - r * .1, r * .35, 0.15 * math.pi, 0.85 * math.pi); stroke(c, NAVY, max(3, r * .1))
    elif mood == "schock":
        c.save(); c.translate(x, my + r * .05); c.scale(1, 1.3); c.arc(0, 0, r * .18, 0, 2 * math.pi); c.restore(); fill_keep(c, "#8B1E3F"); stroke(c, NAVY, max(3, r * .08))
    elif mood == "eklig":
        c.move_to(x - r * .35, my + r * .05)
        for k in range(1, 5): c.line_to(x - r * .35 + k * r * .175, my + (-1) ** k * r * .08)
        stroke(c, NAVY, max(3, r * .09))
    elif mood == "schlaf":
        for sx in (-1, 1):
            c.arc(x + sx * r * .55, y, r * .3, 0.1 * math.pi, 0.9 * math.pi)
        stroke(c, NAVY, max(3, r * .09))
    else:
        c.move_to(x - r * .25, my); c.line_to(x + r * .25, my); stroke(c, NAVY, max(3, r * .09))


def pillow(c, x, y, s, t=0.0, dirt=0.0, face="froh", look=(0, 0), squish=0.0, col=PILLOW):
    """Kopfkissen mit Ecken-Zipfeln. dirt 0..1 gelblich-graue Flecken; face None = ohne Gesicht."""
    c.save(); c.translate(x, y); c.scale(s * (1 + .04 * squish), s * (1 - .06 * squish)); _lj(c)
    breath = 1 + .015 * math.sin(t * 2.2)
    c.scale(breath, 1 / breath)

    def path():
        c.new_sub_path(); c.move_to(-260, -150)
        c.curve_to(-120, -120, 120, -120, 260, -150)
        c.curve_to(225, -50, 225, 50, 260, 150)
        c.curve_to(120, 120, -120, 120, -260, 150)
        c.curve_to(-225, 50, -225, -50, -260, -150); c.close_path()
    c.save(); c.translate(14, 18); path(); fill(c, NAVY); c.restore()
    path(); fill_keep(c, _mix(col, "#C9B77A", .55 * clamp(dirt))); stroke(c, NAVY, 12)
    c.save(); path(); c.clip()
    c.move_to(-200, -95); c.curve_to(-80, -80, 60, -80, 190, -95); stroke(c, hexc(WHITE, .7), 14)
    if dirt > 0:
        for k, (px, py, pr) in enumerate(((-120, 30, 48), (90, -20, 38), (30, 70, 30), (-40, -60, 26), (160, 60, 34), (-180, -20, 22))):
            if dirt > k / 7:
                c.save(); c.translate(px, py); c.scale(1.3, .8); c.arc(0, 0, pr, 0, 2 * math.pi); c.restore()
                fill(c, hexc("#B59A55", .35 + .25 * clamp(dirt)))
    c.restore()
    if face:
        _face(c, 0, -10, 58, face, look)
    c.restore()


def mite(c, x, y, s, t=0.0, ph=0.0, mood="grins", flip=False, col=MITE):
    """Hausstaubmilbe im Comic-Stil: runder Körper, 8 Beinchen, kleiner Kopf vorne."""
    c.save(); c.translate(x, y + math.sin(t * 5 + ph) * 4 * s); c.scale(-s if flip else s, s); _lj(c)
    for side in (-1, 1):
        for k in range(4):
            a0 = -0.9 + k * .55
            wig = math.sin(t * 9 + ph + k * 1.3) * .12
            bx, by = 40 * math.cos(a0), 0
            c.move_to(-10 + k * 22, side * 40)
            c.curve_to(-20 + k * 26, side * 85, -40 + k * 34 + wig * 60, side * 95, -55 + k * 38 + wig * 80, side * 120)
            stroke(c, NAVY, 11)
    c.save(); c.translate(8, 0); c.scale(1.25, 1); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()
    fill_keep(c, col); stroke(c, NAVY, 10)
    for k, (px, py) in enumerate(((-20, -25), (30, 20), (-5, 30), (40, -30))):
        c.move_to(px - 10, py); c.line_to(px + 10, py); stroke(c, hexc(MITE_D), 6)
    c.arc(98, 0, 32, 0, 2 * math.pi); fill_keep(c, MITE_D); stroke(c, NAVY, 9)
    c.move_to(122, -14); c.line_to(150, -22); c.move_to(122, 14); c.line_to(150, 22); stroke(c, NAVY, 7)
    c.restore()
    c.save(); c.translate(x, y + math.sin(t * 5 + ph) * 4 * s); c.scale(s, s)
    _face(c, 10, -8, 34, {"grins": "froh"}.get(mood, mood), (1 if not flip else -1, 0))
    c.restore()


def skin_flakes(c, x, y, r, t, n=12, a=1.0, seed=0, fall=1.0):
    """Hautschuppen: kleine helle Splitter, die langsam herabrieseln."""
    if a <= .01: return
    for k in range(n):
        ph = seed + k * 1.77
        px = x + r * math.sin(ph * 2.1) + math.sin(t * 1.5 + ph) * 12
        py = y - r * .6 + ((t * 40 * fall + k * 53) % (r * 1.3))
        c.save(); c.translate(px, py); c.rotate(ph + t * .8)
        sz = 10 + (k % 4) * 4
        c.move_to(-sz, -sz * .4); c.line_to(sz * .8, -sz * .6); c.line_to(sz, sz * .3); c.line_to(-sz * .6, sz * .5); c.close_path()
        fill_keep(c, hexc("#FFE6D3", a)); stroke(c, hexc(NAVY, a), 3)
        c.restore()


def poop_pellets(c, x, y, r, t, n=9, a=1.0, seed=0):
    """Winzige braune Kot-Kügelchen (Comic, nicht realistisch)."""
    if a <= .01: return
    for k in range(n):
        ph = seed + k * 2.39
        px = x + r * math.cos(ph) * (0.3 + 0.7 * ((k * 37) % 10) / 10)
        py = y + r * .55 * math.sin(ph * 1.3) + math.sin(t * 2 + k) * 4
        c.save(); c.translate(px, py); c.rotate(ph); c.scale(1.4, 1)
        c.arc(0, 0, 9 + (k % 3) * 3, 0, 2 * math.pi); c.restore()
        fill_keep(c, hexc(POOP, a)); stroke(c, hexc(NAVY, a), 3)


def washing_machine(c, x, y, s, t=0.0, spin=0.0, temp="60°"):
    """Waschmaschine mit drehender Trommel und Temperaturanzeige."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -200, -250, 400, 500, WHITE, r=40, ow=12, dy=16)
    rrect(c, -200, -250, 400, 110, 40); fill_keep(c, "#E6ECF7"); stroke(c, NAVY, 10)
    rrect(c, 40, -225, 130, 60, 16); fill_keep(c, NAVY); stroke(c, NAVY, 6)
    ctext(c, temp, 105, -195, 44, SUN, out=None, comic=True, drop=False)
    c.arc(-110, -195, 26, 0, 2 * math.pi); fill_keep(c, RED); stroke(c, NAVY, 7)
    c.arc(0, 50, 150, 0, 2 * math.pi); fill_keep(c, "#B9C6DD"); stroke(c, NAVY, 12)
    c.arc(0, 50, 118, 0, 2 * math.pi); fill_keep(c, "#7FC8FF"); stroke(c, NAVY, 9)
    c.save(); c.arc(0, 50, 115, 0, 2 * math.pi); c.clip()
    ang = spin * t * 8
    for k in range(5):
        a = ang + k * 2 * math.pi / 5
        c.arc(60 * math.cos(a), 50 + 60 * math.sin(a), 30, 0, 2 * math.pi); fill(c, hexc(WHITE, .85))
    c.move_to(-90, -20); c.curve_to(-50, -60, 20, -70, 60, -50); stroke(c, hexc(WHITE, .7), 12)
    c.restore()
    c.restore()


def scale_weight(c, x, y, s, frac=0.0, label="", col=BLUE):
    """Personen-/Küchenwaage mit Zeiger; frac 0..1 Ausschlag."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -220, -60, 440, 170, col, r=40, ow=12, dy=14)
    c.arc(0, 10, 70, math.pi, 2 * math.pi); c.close_path(); fill_keep(c, WHITE); stroke(c, NAVY, 8)
    a = math.pi + math.pi * clamp(frac)
    c.move_to(0, 10); c.line_to(60 * math.cos(a), 10 + 60 * math.sin(a)); stroke(c, RED, 9)
    c.arc(0, 10, 10, 0, 2 * math.pi); fill(c, NAVY)
    if label: ctext(c, label, 0, 75, 40, WHITE, comic=True)
    c.restore()


def bed(c, x, y, s, t=0.0):
    """Einfaches Bett (Seitenansicht) mit Decke; Kissen separat zeichnen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -380, -60, 60, 260, 20); fill_keep(c, "#B07A4A"); stroke(c, NAVY, 10)
    rrect(c, 330, 20, 50, 180, 18); fill_keep(c, "#B07A4A"); stroke(c, NAVY, 10)
    rrect(c, -340, 40, 690, 90, 26); fill_keep(c, WHITE); stroke(c, NAVY, 10)
    c.new_sub_path(); c.move_to(-120, 40); c.curve_to(0, -10 + math.sin(t * 2) * 4, 200, -10, 360, 40)
    c.line_to(360, 140); c.line_to(-120, 140); c.close_path(); fill_keep(c, BLUE); stroke(c, NAVY, 10)
    c.restore()


# ---------- Kaugummi & Verdauung (ab Video 008) ----------
GUMSTICK = "#5FE3C8"; GUMSTICK_D = "#2FB79C"; WRAP = "#FFFFFF"; STOMACH = "#FF8FA0"; STOMACH_D = "#E0607A"
GUT = "#FFB3A6"; GUT_D = "#E88370"; PITCH = "#4A3426"; PITCH_L = "#6E5140"


def gum_stick(c, x, y, s, t=0.0, ang=0.0, face="froh", look=(0, 0), wrapped=0.0, chewed=0.0):
    """Kaugummi-Streifen (Mint) mit Gesicht. wrapped 0..1 = halb im Papier; chewed 0..1 → wird zum
    knautschigen Klumpen. KEIN rundes Kaugummi-Maskottchen (das gehört zu stimmtdas)."""
    c.save(); c.translate(x, y + math.sin(t * 3 + x * .01) * 5 * s); c.rotate(ang); c.scale(s, s); _lj(c)
    k = clamp(chewed)
    w = 300 * (1 - .45 * k); h = 110 * (1 + .9 * k)
    def path(dx=0, dy=0):
        c.new_sub_path()
        if k < .05:
            rrect(c, -w / 2 + dx, -h / 2 + dy, w, h, 22)
        else:
            n = 10
            for i in range(n + 1):
                a = i * 2 * math.pi / n
                rr = 1 + .12 * k * math.sin(i * 2.7 + 1.3) + .03 * math.sin(t * 4 + i)
                px = dx + math.cos(a) * w / 2 * rr; py = dy + math.sin(a) * h / 2 * rr
                if i == 0: c.move_to(px, py)
                else: c.line_to(px, py)
            c.close_path()
    path(12, 14); fill(c, NAVY)
    path(); fill_keep(c, GUMSTICK); stroke(c, NAVY, 10)
    if k < .5:
        for i in range(-2, 3):
            c.move_to(i * w / 6, -h / 2 + 18); c.line_to(i * w / 6, h / 2 - 18); stroke(c, hexc(GUMSTICK_D, .6 * (1 - 2 * k)), 5)
    if wrapped > 0:
        ww = w * .55 * clamp(wrapped)
        rrect(c, w / 2 - ww, -h / 2 - 12, ww + 16, h + 24, 10); fill_keep(c, WRAP); stroke(c, NAVY, 9)
        c.move_to(w / 2 - ww + 20, -h / 2 + 4); c.line_to(w / 2 - ww + 20, h / 2 - 4); stroke(c, RED, 10)
    if face:
        _face(c, -w * .12, -6, 34, face, look)
    c.restore()


def stomach_organ(c, x, y, s, t=0.0, face=None, glow=0.0):
    """Comic-Magen (Bohnenform) mit Speiseröhre oben links und Ausgang unten rechts."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    wob = math.sin(t * 2.4) * 4
    def path(dx=0, dy=0):
        c.new_sub_path(); c.move_to(-120 + dx, -260 + dy)
        c.line_to(-60 + dx, -260 + dy)
        c.curve_to(-40 + dx, -170 + dy, 40 + dx, -190 + dy, 140 + dx, -150 + dy)
        c.curve_to(270 + dx + wob, -90 + dy, 260 + dx, 130 + dy, 120 + dx, 190 + dy)
        c.curve_to(40 + dx, 220 + dy, 0 + dx, 200 + dy, -20 + dx, 240 + dy)
        c.line_to(-80 + dx, 240 + dy)
        c.curve_to(-60 + dx, 150 + dy, -230 + dx - wob, 160 + dy, -230 + dx, 20 + dy)
        c.curve_to(-230 + dx, -100 + dy, -130 + dx, -130 + dy, -120 + dx, -260 + dy); c.close_path()
    path(14, 16); fill(c, NAVY)
    path(); fill_keep(c, STOMACH); stroke(c, NAVY, 12)
    c.save(); path(); c.clip()
    c.move_to(-170, -40); c.curve_to(-120, -110, 60, -130, 150, -80); stroke(c, hexc(WHITE, .5), 16)
    for k in range(3):
        c.move_to(-150 + k * 20, 40 + k * 45); c.curve_to(-60, 20 + k * 45, 60, 60 + k * 40, 160 - k * 30, 20 + k * 50)
        stroke(c, hexc(STOMACH_D, .55), 7)
    if glow > 0:
        c.arc(0, 0, 260, 0, 2 * math.pi); fill(c, hexc(SUN, .25 * clamp(glow)))
    c.restore()
    if face: _face(c, 20, -40, 46, face)
    c.restore()


def intestine(c, x, y, s, t=0.0):
    """Gewundener Comic-Darm (4 Schlaufen) als dicker Schlauch."""
    c.save(); _lj(c)
    def tube(dx, dy):
        c.new_path(); c.move_to(x + (-260) * s + dx, y - 240 * s + dy)
        for r in range(4):
            yy = y + (-240 + r * 160) * s + dy
            x0 = x + (-260 if r % 2 == 0 else 260) * s + dx; x1 = x + (260 if r % 2 == 0 else -260) * s + dx
            c.line_to(x1, yy)
            if r < 3:
                side = 1 if r % 2 == 0 else -1
                c.curve_to(x1 + side * 110 * s, yy, x1 + side * 110 * s, yy + 160 * s, x1, yy + 160 * s)
    tube(10, 14); stroke(c, NAVY, 120 * s + 24)
    tube(0, 0); stroke(c, NAVY, 120 * s + 24)
    tube(0, 0); stroke(c, GUT, 120 * s)
    tube(0, -18 * s); stroke(c, hexc(WHITE, .35), 22 * s)
    c.restore()


def intestine_point(x, y, s, u):
    """Position entlang des Darms (u 0..1), passend zu intestine()."""
    segs = []
    for r in range(4):
        yy = (-240 + r * 160)
        a = (-260 if r % 2 == 0 else 260); b = -a
        segs.append(("L", a, yy, b, yy))
        if r < 3:
            segs.append(("C", b, yy, (1 if r % 2 == 0 else -1)))
    L = len(segs); k = min(L - 1, int(u * L)); f = u * L - k
    sg = segs[k]
    if sg[0] == "L":
        px = sg[1] + (sg[3] - sg[1]) * f; py = sg[2]
    else:
        _, bx, yy, side = sg
        ang = -math.pi / 2 + math.pi * f
        px = bx + side * 80 * math.cos(ang); py = yy + 80 + 80 * math.sin(ang)
    return x + px * s, y + py * s


def birch_pitch(c, x, y, s, t=0.0, bite=True):
    """Steinzeit-‚Kaugummi‘: dunkler Klumpen Birkenpech mit Zahnabdrücken."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    def path(dx=0, dy=0):
        c.new_sub_path(); c.move_to(-130 + dx, 10 + dy)
        c.curve_to(-140 + dx, -70 + dy, -40 + dx, -100 + dy, 30 + dx, -80 + dy)
        c.curve_to(120 + dx, -70 + dy, 150 + dx, 10 + dy, 120 + dx, 60 + dy)
        c.curve_to(80 + dx, 110 + dy, -100 + dx, 100 + dy, -130 + dx, 10 + dy); c.close_path()
    path(12, 14); fill(c, NAVY)
    path(); fill_keep(c, PITCH); stroke(c, NAVY, 10)
    c.move_to(-80, -50); c.curve_to(-40, -70, 20, -70, 60, -55); stroke(c, hexc(PITCH_L), 10)
    if bite:
        for i in range(5):
            c.arc(-70 + i * 35, 70, 12, math.pi, 2 * math.pi); stroke(c, hexc("#2A1C14"), 6)
    c.restore()


# ---------- Mond & Meer (ab Video 009) ----------
CRAB = "#FF6A3D"; SHELL = "#B9A6FF"; STARFISH = "#FFB02E"; CORAL = "#FF7FA8"; WATER = "#3FA7F5"; WATER_D = "#2B79C9"


def sea(c, y, t, amp=30.0, col=WATER, x0=0, x1=1080, bottom=1920):
    """Meeresoberfläche (Wellen) ab Höhe y bis bottom."""
    c.save(); _lj(c)
    def path(dy=0):
        c.new_path(); c.move_to(x0, bottom)
        for i in range(0, 41):
            xx = x0 + (x1 - x0) * i / 40
            c.line_to(xx, y + dy + amp * .35 * math.sin(xx * .012 + t * 2.2))
        c.line_to(x1, bottom); c.close_path()
    path(); fill_keep(c, col); stroke(c, NAVY, 10)
    c.new_path()
    for i in range(0, 41):
        xx = x0 + (x1 - x0) * i / 40
        yy = y + 28 + amp * .35 * math.sin(xx * .012 + t * 2.2 + .8)
        if i == 0: c.move_to(xx, yy)
        else: c.line_to(xx, yy)
    stroke(c, hexc(WHITE, .45), 8)
    c.restore()


def crab(c, x, y, s, t=0.0, mood="froh", ph=0.0):
    c.save(); c.translate(x + math.sin(t * 3 + ph) * 10 * s, y); c.scale(s, s); _lj(c)
    for sd in (-1, 1):
        for k in range(3):
            c.move_to(sd * 60, 20 + k * 16); c.line_to(sd * (110 + k * 8), 50 + k * 22 + math.sin(t * 9 + k + ph) * 6); stroke(c, NAVY, 12)
            c.move_to(sd * 60, 20 + k * 16); c.line_to(sd * (110 + k * 8), 50 + k * 22 + math.sin(t * 9 + k + ph) * 6); stroke(c, CRAB, 6)
        ang = math.sin(t * 4 + ph + sd) * .25
        c.save(); c.translate(sd * 80, -40); c.rotate(sd * (.5 + ang))
        c.move_to(0, 0); c.line_to(sd * 40, -40); stroke(c, NAVY, 14)
        c.arc(sd * 55, -60, 34, 0, 2 * math.pi); fill_keep(c, CRAB); stroke(c, NAVY, 9)
        c.move_to(sd * 55, -60); c.line_to(sd * 92, -78); stroke(c, NAVY, 8)
        c.restore()
    c.save(); c.scale(1.35, 1); c.arc(0, 20, 72, 0, 2 * math.pi); c.restore(); fill_keep(c, CRAB); stroke(c, NAVY, 10)
    for sd in (-1, 1):
        c.move_to(sd * 22, -30); c.line_to(sd * 30, -70); stroke(c, NAVY, 8)
    _face(c, 0, 0, 30, mood); c.restore()


def shell(c, x, y, s, t=0.0, ang=0.0, col=SHELL):
    c.save(); c.translate(x, y); c.rotate(ang + math.sin(t * 2) * .05); c.scale(s, s); _lj(c)
    def path(dx=0, dy=0):
        c.new_sub_path(); c.move_to(-20 + dx, 70 + dy); c.line_to(-90 + dx, 0 + dy)
        c.curve_to(-90 + dx, -70 + dy, 90 + dx, -70 + dy, 90 + dx, 0 + dy); c.line_to(20 + dx, 70 + dy); c.close_path()
    path(10, 12); fill(c, NAVY); path(); fill_keep(c, col); stroke(c, NAVY, 9)
    for k in range(-2, 3):
        c.move_to(0, 66); c.line_to(k * 34, -48 + abs(k) * 8); stroke(c, NAVY, 5)
    rrect(c, -30, 60, 60, 26, 10); fill_keep(c, col); stroke(c, NAVY, 8)
    c.restore()


def starfish(c, x, y, s, t=0.0, mood="froh", col=STARFISH):
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 1.5) * .12); c.scale(s, s); _lj(c)
    def path(dx=0, dy=0):
        c.new_sub_path()
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5; r = 110 if i % 2 == 0 else 48
            px, py = dx + r * math.cos(a), dy + r * math.sin(a)
            if i == 0: c.move_to(px, py)
            else: c.line_to(px, py)
        c.close_path()
    path(10, 12); fill(c, NAVY); path(); fill_keep(c, col); stroke(c, NAVY, 10)
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        for k in (1, 2):
            c.arc(math.cos(a) * 30 * k + 6, math.sin(a) * 30 * k, 5, 0, 2 * math.pi); fill(c, hexc(WHITE, .7))
    _face(c, 0, -6, 24, mood); c.restore()


def coral(c, x, y, s, t=0.0, col=CORAL, spawn=0.0):
    """Verzweigte Koralle; spawn 0..1 lässt kleine Laich-Kügelchen aufsteigen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    br = [((0, 0), (0, -160)), ((0, -80), (-70, -170)), ((0, -110), (80, -200)), ((-70, -170), (-110, -230)),
          ((-70, -170), (-40, -250)), ((80, -200), (120, -260)), ((0, -160), (10, -260))]
    for w, col_ in ((44, NAVY), (28, col)):
        for (a, b) in br:
            sw = math.sin(t * 1.6 + b[0] * .02) * 6
            c.move_to(*a); c.line_to(b[0] + sw, b[1]); stroke(c, col_, w)
    if spawn > 0:
        for k in range(14):
            ph = k * 1.37
            py = -260 - ((t * 60 + k * 37) % 420) * clamp(spawn)
            px = math.sin(ph * 3) * 120 + math.sin(t * 2 + ph) * 12
            c.arc(px, py, 9 + k % 3 * 2, 0, 2 * math.pi); fill_keep(c, hexc("#FFE5F0", .9 * clamp(spawn))); stroke(c, hexc(NAVY, clamp(spawn)), 3)
    c.restore()


def tilted_globe(c, x, y, r, tilt_deg=23.4, t=0.0, rot=0.0, face=None):
    """Erdkugel mit sichtbarer Achse, um tilt_deg geneigt."""
    c.save(); c.translate(x, y); c.rotate(math.radians(tilt_deg))
    c.move_to(0, -r * 1.45); c.line_to(0, r * 1.45); stroke(c, NAVY, 16)
    c.move_to(0, -r * 1.45); c.line_to(0, r * 1.45); stroke(c, RED, 7)
    globe(c, 0, 0, r, rot=rot, face=face, t=t)
    c.restore()


def eclipse(c, x, y, r, frac, t=0.0):
    """Sonnenfinsternis: Mond-Scheibe schiebt sich (frac 0..1) vor die Sonne."""
    sun(c, x, y, r, t)
    mx = x + r * 2.4 * (1 - clamp(frac))
    c.save(); c.arc(mx + 8, y + 10, r * 1.02, 0, 2 * math.pi); fill(c, NAVY); c.restore()
    c.arc(mx, y, r * 1.02, 0, 2 * math.pi); fill_keep(c, "#2A2260"); stroke(c, NAVY, 8)


def moon_char(c, x, y, r, t=0.0, mood="froh", look=(0, 0)):
    """Mond als Figur: helle Scheibe, Krater nur am Rand, großes Gesicht in der Mitte."""
    c.save(); c.translate(x, y); _lj(c)
    c.arc(r * .08, r * .1, r, 0, 2 * math.pi); fill(c, NAVY)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, "#F1EEFB"); stroke(c, NAVY, max(6, r * .07))
    for cx, cy, cr in ((-.62, -.45, .16), (.6, .5, .13), (.55, -.6, .09)):
        c.arc(cx * r, cy * r, cr * r, 0, 2 * math.pi); fill_keep(c, "#D3CCEB"); stroke(c, NAVY, max(3, r * .03))
    c.arc(-r * .3, -r * .3, r * .55, math.pi * 1.05, math.pi * 1.45); stroke(c, (1, 1, 1, .8), r * .07)
    c.restore()
    _face(c, x, y - r * .05, r * .45, mood, look)


# ---------- Ameisen & Waage (ab Video 010) ----------
ANT = "#B8432E"; ANT_D = "#7E2A1C"; PAN = "#E9EEF7"; BEAM = "#8A93A8"


def ant(c, x, y, s, t=0.0, ph=0.0, mood="froh", flip=False, col=ANT, carry=None):
    """Comic-Ameise (Seitenansicht), läuft mit wackelnden Beinen. carry: Farbe eines getragenen Krümels."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); _lj(c)
    step = t * 14 + ph
    for k, lx in enumerate((-34, 0, 34)):
        sw = math.sin(step + k * 2.1) * 14
        c.move_to(lx * .6, 12); c.line_to(lx + sw, 42); c.line_to(lx + sw * 1.2 + (8 if k else -8), 70); stroke(c, NAVY, 7)
    bob = math.sin(step * 2) * 2
    c.save(); c.translate(-62, 4 + bob); c.scale(1.25, 1); c.arc(0, 0, 30, 0, 2 * math.pi); c.restore(); fill_keep(c, col); stroke(c, NAVY, 7)
    c.save(); c.translate(-8, 4 + bob); c.scale(1.1, .9); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore(); fill_keep(c, col); stroke(c, NAVY, 7)
    c.arc(42, -6 + bob, 28, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 7)
    for sx in (1, -1):  # Fühler
        c.move_to(52 + sx * 4, -30 + bob); c.curve_to(62, -64, 80 + sx * 8, -70, 92 + sx * 6, -58 + math.sin(t * 5 + sx) * 6); stroke(c, NAVY, 6)
    c.arc(50, -12 + bob, 9, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 4)
    c.arc(52 + (2 if mood != "schock" else 0), -11 + bob, 4.5 if mood != "schock" else 3, 0, 2 * math.pi); fill(c, NAVY)
    if mood == "froh":
        c.arc(56, 2 + bob, 10, 0.15 * math.pi, 0.8 * math.pi); stroke(c, NAVY, 4)
    elif mood == "schock":
        c.arc(58, 6 + bob, 5, 0, 2 * math.pi); fill(c, NAVY)
    if carry:
        c.save(); c.translate(30, -48 + bob); c.rotate(.3); rrect(c, -22, -16, 44, 32, 10); fill_keep(c, carry); stroke(c, NAVY, 6); c.restore()
    c.restore()


def ant_trail(c, x0, x1, y, t, n=8, s=0.4, speed=60, mood="froh", carry_every=3):
    """Ameisenstraße von x0 nach x1 (läuft endlos)."""
    span = x1 - x0; gap = span / n
    for k in range(n):
        x = x0 + ((k * gap + t * speed) % span)
        ant(c, x, y + math.sin(k * 1.7) * 6, s, t, ph=k, mood=mood, flip=span < 0,
            carry=(GRN if k % 2 else SUN) if carry_every and k % carry_every == 0 else None)


def balance(c, x, y, s, tilt=0.0, t=0.0, col=SUN):
    """Große Balkenwaage. tilt -1..1 (positiv = rechte Schale tiefer). Gibt Mittelpunkte der Schalen zurück."""
    a = math.radians(14 * clamp(tilt, -1, 1)); L = 300
    lx, ly = -L * math.cos(a), -L * math.sin(a); rx, ry = L * math.cos(a), L * math.sin(a)
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    # Sockel + Säule
    rrect(c, -150, 420, 300, 60, 20); fill_keep(c, col); stroke(c, NAVY, 10)
    rrect(c, -24, -10, 48, 440, 14); fill_keep(c, col); stroke(c, NAVY, 10)
    # Balken
    c.move_to(lx, ly); c.line_to(rx, ry); stroke(c, NAVY, 30); c.move_to(lx, ly); c.line_to(rx, ry); stroke(c, BEAM, 16)
    c.arc(0, 0, 30, 0, 2 * math.pi); fill_keep(c, RED); stroke(c, NAVY, 8)
    pans = []
    for (px, py) in ((lx, ly), (rx, ry)):
        c.move_to(px, py); c.line_to(px - 110, py + 190); c.move_to(px, py); c.line_to(px + 110, py + 190); stroke(c, NAVY, 7)
        c.new_path(); c.move_to(px - 150, py + 190); c.curve_to(px - 120, py + 260, px + 120, py + 260, px + 150, py + 190); c.close_path()
        fill_keep(c, PAN); stroke(c, NAVY, 10)
        pans.append((x + px * s, y + (py + 190) * s))
    c.restore()
    return pans


def bird_icon(c, x, y, s, t=0.0, col="#4FC3F7"):
    """Kleiner Comic-Vogel (wild)."""
    c.save(); c.translate(x, y + math.sin(t * 5 + x) * 3); c.scale(s, s); _lj(c)
    c.save(); c.scale(1.2, 1); c.arc(0, 0, 30, 0, 2 * math.pi); c.restore(); fill_keep(c, col); stroke(c, NAVY, 6)
    c.arc(30, -18, 18, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 6)
    c.move_to(46, -20); c.line_to(64, -14); c.line_to(46, -10); c.close_path(); fill_keep(c, SUN); stroke(c, NAVY, 4)
    c.arc(34, -22, 4, 0, 2 * math.pi); fill(c, NAVY)
    c.move_to(-10, -6); c.curve_to(-20, -40 + math.sin(t * 9) * 10, 10, -30, 6, -4); fill_keep(c, hexc(WHITE, .7)); stroke(c, NAVY, 5)
    c.restore()


def deer_icon(c, x, y, s, t=0.0, col="#C9864E"):
    """Einfaches Wildtier (Reh-artig), Seitenansicht."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for lx in (-40, -20, 25, 45):
        c.move_to(lx, 10); c.line_to(lx + math.sin(t * 3 + lx) * 3, 70); stroke(c, NAVY, 8)
    c.save(); c.scale(1.6, 1); c.arc(0, 0, 38, 0, 2 * math.pi); c.restore(); fill_keep(c, col); stroke(c, NAVY, 7)
    c.move_to(48, -12); c.line_to(70, -60); stroke(c, NAVY, 22); c.move_to(48, -12); c.line_to(70, -60); stroke(c, col, 12)
    c.save(); c.translate(82, -70); c.scale(1.3, 1); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); fill_keep(c, col); stroke(c, NAVY, 7)
    c.move_to(72, -88); c.line_to(66, -112); stroke(c, NAVY, 7)
    c.arc(88, -74, 4, 0, 2 * math.pi); fill(c, NAVY)
    c.restore()


def person_icon(c, x, y, s, col=BLUE):
    """Neutrales Personen-Piktogramm (keine echte Person)."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.arc(0, -70, 30, 0, 2 * math.pi); fill_keep(c, SKIN); stroke(c, NAVY, 7)
    rrect(c, -38, -36, 76, 90, 26); fill_keep(c, col); stroke(c, NAVY, 7)
    for sx in (-1, 1):
        rrect(c, sx * 18 - 12, 46, 24, 50, 10); fill_keep(c, NAVY); stroke(c, NAVY, 4)
    c.restore()


def seed(c, x, y, s, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    c.save(); c.scale(1, 1.4); c.arc(0, 0, 16, 0, 2 * math.pi); c.restore(); fill_keep(c, "#C98F3E"); stroke(c, NAVY, 5)
    c.move_to(0, -18); c.curve_to(14, -40, 30, -36, 34, -30); stroke(c, GRN, 6)
    c.restore()


def soil_layer(c, y, t=0.0, x0=0, x1=1080, bottom=1330, tunnels=True):
    """Erdreich mit Ameisengängen."""
    c.new_path(); c.move_to(x0, y)
    for k in range(9): c.line_to(x0 + (x1 - x0) * k / 8, y + math.sin(k * 1.9) * 10)
    c.line_to(x1, bottom); c.line_to(x0, bottom); c.close_path(); fill_keep(c, "#8B5A3C"); stroke(c, NAVY, 10)
    c.new_path(); c.move_to(x0, y); c.line_to(x1, y); stroke(c, GRN, 16)
    if tunnels:
        c.move_to(300, y + 10); c.curve_to(260, y + 120, 420, y + 160, 380, y + 260); c.curve_to(350, y + 320, 600, y + 300, 700, y + 220)
        stroke(c, "#5A3A26", 38)
        for (cx, cy) in ((380, y + 260), (700, y + 220)):
            c.save(); c.translate(cx, cy); c.scale(1.6, 1); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); fill(c, "#5A3A26")


# ---------- Weltall ohne Anzug (ab Video 011) ----------
VISOR = "#9FD8FF"


def space_helmet(c, x, y, r, t=0.0, empty=True, crack=0.0, col=WHITE):
    """Leerer Raumhelm mit Visier (schwebt)."""
    c.save(); c.translate(x, y + math.sin(t * 1.8) * 8); c.rotate(math.sin(t * .9) * .08); _lj(c)
    rrect(c, -r * .8, r * .72, r * 1.6, r * .35, r * .14); fill_keep(c, "#C7CFDC"); stroke(c, NAVY, 10)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 12)
    c.save(); c.translate(0, r * .05); c.scale(1, .78); c.arc(0, 0, r * .74, 0, 2 * math.pi); c.restore()
    fill_keep(c, VISOR if empty else "#2A3B66"); stroke(c, NAVY, 9)
    c.move_to(-r * .45, -r * .3); c.curve_to(-r * .35, -r * .5, -r * .1, -r * .55, r * .05, -r * .52); stroke(c, hexc(WHITE, .9), r * .08)
    if crack > 0:
        c.move_to(r * .2, -r * .1)
        for k, (dx, dy) in enumerate(((.15, .1), (.05, .18), (.18, .12), (.08, .2))):
            if k / 4 < crack: c.rel_line_to(r * dx, r * dy)
        stroke(c, NAVY, 6)
    c.restore()


def planet_rim(c, t=0.0, y=1250, col="#3FA7F5"):
    """Großer Erdrand unten (Blick aus dem Orbit)."""
    c.save(); c.arc(W_ / 2, y + 1600, 1700, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 12)
    c.arc(W_ / 2, y + 1600, 1700, 0, 2 * math.pi); c.clip()
    for k in range(5):
        cx = (k * 260 + t * 20) % 1400 - 160
        c.save(); c.translate(cx, y + 60 + (k % 2) * 50); c.scale(1.8, .6); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); fill(c, "#5CCB6B")
    c.restore()
    c.arc(W_ / 2, y + 1600, 1712, math.pi * 1.2, math.pi * 1.8); stroke(c, hexc("#BFE6FF", .6), 14)


W_ = 1080


def lungs(c, x, y, s, t=0.0, inflate=0.0, burst_=0.0):
    """Comic-Lungen; inflate 0..1 aufgebläht, burst_ 0..1 Riss-Blitz."""
    c.save(); c.translate(x, y); sc = 1 + .25 * inflate + .02 * math.sin(t * 3); c.scale(s * sc, s * sc); _lj(c)
    c.move_to(0, -150); c.line_to(0, -60); stroke(c, NAVY, 26); c.move_to(0, -150); c.line_to(0, -60); stroke(c, "#FFC2CF", 14)
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 15, -70)
        c.curve_to(sx * 150, -120, sx * 170, 60, sx * 120, 130); c.curve_to(sx * 80, 150, sx * 30, 120, sx * 20, 40); c.close_path()
        fill_keep(c, "#FF8FA8"); stroke(c, NAVY, 10)
    if burst_ > 0:
        c.save(); c.scale(burst_, burst_); burst(c, 110, -20, 80, 10, .55, t); fill_keep(c, SUN); stroke(c, NAVY, 7); c.restore()
    c.restore()


def tongue_bubbles(c, x, y, s, t=0.0, amt=1.0):
    """Zunge (im offenen Mund) mit aufsteigenden Bläschen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.save(); c.scale(1.5, 1); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore(); fill_keep(c, "#5A1A2E"); stroke(c, NAVY, 12)
    c.new_path(); c.move_to(-120, 40); c.curve_to(-100, -40, 100, -40, 120, 40); c.curve_to(80, 100, -80, 100, -120, 40); c.close_path()
    fill_keep(c, "#FF7A93"); stroke(c, NAVY, 9)
    c.move_to(0, -5); c.line_to(0, 50); stroke(c, hexc("#C94A66", .8), 6)
    for k in range(int(14 * amt)):
        ph = (t * .9 + k * .137) % 1.0
        bx = -90 + (k * 53) % 180 + math.sin(t * 4 + k) * 6; by = 20 - ph * 170
        r = 6 + (k % 4) * 4
        c.arc(bx, by, r * (0.6 + ph * .6), 0, 2 * math.pi); fill_keep(c, hexc(WHITE, .85 * (1 - ph * .5))); stroke(c, NAVY, 3)
    c.restore()


# ---------- Auto / Blitz (ab Video 012) ----------
CAR = "#FF8A1F"; GLASS = "#BFE6FF"; TIRE = "#2B2550"; METAL = "#C9D3E6"


def bolt_path(c, x0, y0, x1, y1, seed=1, n=7, jag=60):
    """Zickzack-Pfad eines Blitzes von (x0,y0) nach (x1,y1)."""
    import random
    rnd = random.Random(seed)
    c.move_to(x0, y0)
    for k in range(1, n):
        f = k / n
        c.line_to(x0 + (x1 - x0) * f + rnd.uniform(-jag, jag), y0 + (y1 - y0) * f)
    c.line_to(x1, y1)


def lightning(c, x0, y0, x1, y1, a=1.0, seed=1, w=1.0, col=SUN):
    """Comic-Blitzstrahl (Navy-Kontur, gelb, weißer Kern); a 0..1 Deckkraft."""
    if a <= 0.01: return
    _lj(c)
    bolt_path(c, x0, y0, x1, y1, seed); stroke(c, hexc(NAVY, a), 34 * w)
    bolt_path(c, x0, y0, x1, y1, seed); stroke(c, hexc(col, a), 20 * w)
    bolt_path(c, x0, y0, x1, y1, seed); stroke(c, hexc(WHITE, a), 7 * w)


def bolt_icon(c, x, y, s, ang=0.0, col=SUN):
    """Einzelnes Blitz-Symbol (Zickzack-Fläche)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    pts = [(-20, -110), (50, -110), (15, -20), (60, -20), (-35, 120), (-5, 15), (-50, 15)]
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); fill_keep(c, col); stroke(c, NAVY, 10)
    c.restore()


def tire(c, x, y, r, t=0.0, spin=0.0, dmg=0.0):
    """Reifen mit Felge; dmg 0..1 Brandfleck/Riss."""
    c.save(); c.translate(x, y); c.rotate(spin * t * 4); _lj(c)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, TIRE); stroke(c, NAVY, max(6, r * .1))
    c.arc(0, 0, r * .55, 0, 2 * math.pi); fill_keep(c, METAL); stroke(c, NAVY, max(5, r * .08))
    for k in range(5):
        a = k * 2 * math.pi / 5
        c.move_to(0, 0); c.line_to(r * .45 * math.cos(a), r * .45 * math.sin(a)); stroke(c, NAVY, max(4, r * .07))
    c.arc(0, 0, r * .12, 0, 2 * math.pi); fill(c, NAVY)
    if dmg > 0:
        c.save(); c.scale(dmg, dmg); c.move_to(r * .55, -r * .5)
        for (dx, dy) in ((.1, .2), (-.12, .15), (.14, .18), (-.1, .2)): c.rel_line_to(r * dx, r * dy)
        stroke(c, ORA, max(4, r * .08)); c.restore()
    c.restore()


def car(c, x, y, s, t=0.0, col=CAR, cabrio=False, face="froh", look=(0, 0), glow=0.0, drive=0.0, bounce=True):
    """Markenloses Comic-Auto (Seitenansicht). cabrio=True: Stoffdach ohne Metallbügel.
    glow 0..1 = Blitzstrom läuft als gelbe Linie über die Außenhaut."""
    by = math.sin(t * 6) * 4 if bounce else 0
    c.save(); c.translate(x, y + by); c.scale(s, s); _lj(c)
    # Karosserie
    c.new_path(); c.move_to(-330, 40); c.line_to(-330, -40); c.curve_to(-320, -80, -280, -90, -220, -95)
    c.line_to(-150, -100); c.line_to(-90, -190); c.line_to(120, -190); c.line_to(200, -100)
    c.line_to(290, -90); c.curve_to(330, -80, 340, -40, 340, 0); c.line_to(340, 40); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 12)
    # Dach/Fenster
    if cabrio:
        c.new_path(); c.move_to(-120, -100); c.curve_to(-100, -200, 140, -205, 190, -100); c.close_path()
        fill_keep(c, "#9C96C2"); stroke(c, NAVY, 10)
        for k in range(3):
            c.move_to(-60 + k * 80, -110); c.line_to(-50 + k * 80, -175); stroke(c, hexc(NAVY, .35), 6)
    else:
        c.new_path(); c.move_to(-130, -105); c.line_to(-80, -172); c.line_to(5, -172); c.line_to(5, -105); c.close_path()
        fill_keep(c, GLASS); stroke(c, NAVY, 9)
        c.new_path(); c.move_to(25, -105); c.line_to(25, -172); c.line_to(110, -172); c.line_to(170, -105); c.close_path()
        fill_keep(c, GLASS); stroke(c, NAVY, 9)
        c.move_to(-95, -150); c.line_to(-70, -165); stroke(c, hexc(WHITE, .9), 8)
    # Tür, Griff, Licht
    c.move_to(15, -100); c.line_to(15, 30); stroke(c, hexc(NAVY, .5), 6)
    rrect(c, 40, -60, 50, 14, 7); fill(c, NAVY)
    c.arc(325, -40, 16, 0, 2 * math.pi); fill_keep(c, SUN); stroke(c, NAVY, 6)
    rrect(c, -338, -45, 22, 30, 6); fill_keep(c, RED); stroke(c, NAVY, 6)
    if face:
        _face(c, 250, -40, 34, face, look)
    if glow > 0:
        c.new_path(); c.move_to(-330, 40); c.line_to(-330, -40); c.curve_to(-320, -80, -280, -90, -220, -95)
        c.line_to(-150, -100); c.line_to(-90, -190); c.line_to(120, -190); c.line_to(200, -100)
        c.line_to(290, -90); c.curve_to(330, -80, 340, -40, 340, 0); c.line_to(340, 40)
        c.set_dash([40, 30], -t * 300); stroke(c, hexc(SUN, glow), 14); c.set_dash([])
    c.restore()
    tire(c, x - 190 * s, y + by + 45 * s, 70 * s, t, spin=drive)
    tire(c, x + 200 * s, y + by + 45 * s, 70 * s, t, spin=drive)


def storm_cloud(c, x, y, s, t=0.0, col="#5B5F8A"):
    """Dunkle Gewitterwolke."""
    c.save(); c.translate(x + math.sin(t * .7) * 10, y); c.scale(s, s); _lj(c)
    blobs = [(-140, 20, 80), (-60, -30, 100), (50, -45, 110), (150, 5, 85), (0, 30, 95)]
    for (bx, by_, r) in blobs:
        c.new_sub_path(); c.arc(bx, by_, r, 0, 2 * math.pi)
    fill_keep(c, col); stroke(c, NAVY, 12)
    for (bx, by_, r) in blobs:
        c.new_sub_path(); c.arc(bx, by_, r - 6, 0, 2 * math.pi)
    fill(c, col)
    c.move_to(-120, -40); c.curve_to(-90, -80, -30, -95, 10, -85); stroke(c, hexc(WHITE, .25), 12)
    c.restore()


def rain(c, t, x0=0, x1=1080, y0=0, y1=1330, n=40, a=.6, seed=5):
    import random
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1); sp = rnd.uniform(900, 1300); ph = rnd.random()
        y = y0 + ((t * sp / (y1 - y0) + ph) % 1.0) * (y1 - y0)
        c.move_to(x, y); c.line_to(x - 12, y + 40); stroke(c, hexc("#BFE6FF", a), 6)


def motorbike(c, x, y, s, t=0.0, col=RED):
    """Einfaches Comic-Motorrad (Seitenansicht)."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.new_path(); c.move_to(-150, 0); c.line_to(-60, -70); c.line_to(80, -70); c.line_to(140, 0); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 10)
    rrect(c, -110, -105, 120, 40, 18); fill_keep(c, NAVY); stroke(c, NAVY, 6)
    c.move_to(90, -70); c.line_to(120, -140); c.line_to(160, -140); stroke(c, NAVY, 12)
    c.restore()
    tire(c, x - 150 * s, y + 20 * s, 60 * s, t); tire(c, x + 160 * s, y + 20 * s, 60 * s, t)


def road(c, y, t=0.0, speed=0.0):
    """Straße mit Mittelstreifen am unteren Bildrand (bis y+120)."""
    c.rectangle(0, y, 1080, 120); fill(c, "#3B3566")
    c.move_to(0, y); c.line_to(1080, y); stroke(c, NAVY, 10)
    off = (t * speed * 400) % 200
    for k in range(-1, 7):
        rrect(c, k * 200 - off, y + 52, 110, 16, 8); fill(c, SUN)


# ---------- Stromausfall (ab Video 013) ----------
def bulb(c, x, y, s, t=0.0, on=1.0, face=None, look=(0, 0)):
    """Glühbirne; on 0..1 leuchtet (Strahlen + gelb)."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    if on > 0.05:
        for k in range(10):
            a = k * 2 * math.pi / 10 + t * .4
            r0, r1 = 150, 150 + 50 * on
            c.move_to(r0 * math.cos(a), -30 + r0 * math.sin(a)); c.line_to(r1 * math.cos(a), -30 + r1 * math.sin(a))
            stroke(c, hexc(SUN, on), 14)
    glass = _mix("#9C96C2", SUN, on)
    c.new_path(); c.arc(0, -40, 110, math.radians(140), math.radians(40))
    c.curve_to(70, 30, 50, 60, 50, 90); c.line_to(-50, 90); c.curve_to(-50, 60, -70, 30, -84, 31); c.close_path()
    fill_keep(c, glass); stroke(c, NAVY, 11)
    c.move_to(-30, 60); c.line_to(-15, 0); c.line_to(0, 40); c.line_to(15, 0); c.line_to(30, 60); stroke(c, hexc(NAVY, .6), 6)
    for k in range(3):
        rrect(c, -55, 95 + k * 30, 110, 26, 10); fill_keep(c, METAL); stroke(c, NAVY, 7)
    c.move_to(-60, -80); c.curve_to(-50, -110, -20, -125, 10, -125); stroke(c, hexc(WHITE, .8), 12)
    if face: _face(c, 0, -40, 40, face, look)
    c.restore()


def fridge(c, x, y, s, t=0.0, open_=0.0, drip=0.0, face=None):
    """Kühlschrank; drip 0..1 Tauwasser-Tropfen/Pfütze."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -150, -300, 300, 600, WHITE, r=36, ow=12, dy=14)
    c.move_to(-150, -90); c.line_to(150, -90); stroke(c, NAVY, 10)
    rrect(c, 105, -250, 18, 110, 9); fill(c, NAVY); rrect(c, 105, -40, 18, 160, 9); fill(c, NAVY)
    if face: _face(c, -10, 60, 55, face)
    if drip > 0:
        for k in range(3):
            ph = (t * .8 + k / 3) % 1
            c.arc(-90 + k * 60, 300 + ph * 40 * drip, 10 + 4 * drip, 0, 2 * math.pi); fill_keep(c, hexc("#7FC8FF", 1 - ph)); stroke(c, hexc(NAVY, 1 - ph), 4)
        c.save(); c.translate(0, 345); c.scale(1, .18); c.arc(0, 0, 210 * drip, 0, 2 * math.pi); c.restore(); fill_keep(c, hexc("#7FC8FF", .8)); stroke(c, NAVY, 6)
    c.restore()


def faucet(c, x, y, s, t=0.0, flow=1.0):
    """Wasserhahn; flow 0..1 Wasserstrahl, 0 = nur ein letzter Tropfen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -200, -60, 70, 120, 14); fill_keep(c, METAL); stroke(c, NAVY, 10)
    c.new_path(); c.move_to(-130, -30); c.line_to(60, -30); c.curve_to(110, -30, 120, 0, 120, 40); c.line_to(80, 40)
    c.curve_to(80, 15, 70, 10, 55, 10); c.line_to(-130, 10); c.close_path(); fill_keep(c, METAL); stroke(c, NAVY, 10)
    rrect(c, -40, -80, 40, 50, 8); fill_keep(c, METAL); stroke(c, NAVY, 8)
    rrect(c, -90, -100, 140, 30, 14); fill_keep(c, RED); stroke(c, NAVY, 8)
    if flow > 0.02:
        rrect(c, 85, 40, 30 * flow, 360, 12); fill_keep(c, hexc("#7FC8FF", .9)); stroke(c, NAVY, 6)
    else:
        ph = (t * .7) % 1
        c.arc(100, 60 + ph * 300, 14, 0, 2 * math.pi); fill_keep(c, "#7FC8FF"); stroke(c, NAVY, 5)
    c.restore()


def cell_tower(c, x, y, s, t=0.0, signal=1.0, overload=0.0):
    """Funkmast mit Signal-Bögen; overload 0..1 rote Warnblitze."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.move_to(-90, 200); c.line_to(0, -180); c.line_to(90, 200); stroke(c, NAVY, 14)
    for k in range(4):
        yy = 150 - k * 85; w = 70 - k * 15
        c.move_to(-w, yy); c.line_to(w, yy - 60); stroke(c, NAVY, 8)
    rrect(c, -30, -220, 60, 60, 12); fill_keep(c, RED if overload > .5 else SUN); stroke(c, NAVY, 8)
    for k in range(3):
        rr = 70 + k * 45
        a = signal * (0.6 + .4 * math.sin(t * 5 - k))
        if a <= 0.05: continue
        for sx in (-1, 1):
            c.new_path(); c.arc(0, -190, rr, (-0.25 + (0 if sx > 0 else 1)) * math.pi - .5, (-0.25 + (0 if sx > 0 else 1)) * math.pi + .5)
            stroke(c, hexc(WHITE, a), 12)
    c.restore()


def atm(c, x, y, s, t=0.0, empty=True):
    """Geldautomat (markenlos) mit leerem Ausgabeschacht."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -170, -260, 340, 520, "#7FA7D9", r=30, ow=12, dy=14)
    rrect(c, -120, -210, 240, 160, 16); fill_keep(c, NAVY if empty else "#6FB0FF"); stroke(c, NAVY, 8)
    ctext(c, "€", 0, -130, 90, "#5B5F8A" if empty else WHITE, out=None, comic=True, drop=False)
    for i in range(3):
        for j in range(3):
            rrect(c, -100 + j * 60, -20 + i * 50, 44, 36, 8); fill_keep(c, WHITE); stroke(c, NAVY, 5)
    rrect(c, -110, 170, 220, 30, 12); fill_keep(c, NAVY); stroke(c, NAVY, 6)
    c.restore()


def fuel_pump(c, x, y, s, t=0.0, col=GRN, off=1.0):
    """Zapfsäule mit Schlauch; off 1 = Anzeige dunkel."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -130, -260, 260, 520, col, r=26, ow=12, dy=14)
    rrect(c, -90, -210, 180, 110, 12); fill_keep(c, NAVY if off > .5 else "#BFE6FF"); stroke(c, NAVY, 8)
    ctext(c, "– – –" if off > .5 else "0,00", 0, -155, 54, "#5B5F8A" if off > .5 else NAVY, out=None, comic=True, drop=False)
    c.move_to(130, -40); c.curve_to(230, -40, 230, 200, 160, 230); stroke(c, NAVY, 22); c.move_to(130, -40); c.curve_to(230, -40, 230, 200, 160, 230); stroke(c, "#3B3566", 12)
    rrect(c, 120, -90, 50, 110, 12); fill_keep(c, "#3B3566"); stroke(c, NAVY, 8)
    c.restore()


def radio(c, x, y, s, t=0.0, on=1.0):
    """Batterie-/Kurbelradio mit Antenne und Schallwellen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.move_to(90, -90); c.line_to(170, -230); stroke(c, NAVY, 10)
    panel(c, -170, -100, 340, 200, ORA, r=30, ow=12, dy=12)
    c.arc(-75, 5, 60, 0, 2 * math.pi); fill_keep(c, NAVY); stroke(c, NAVY, 6)
    for k in range(3):
        c.arc(-75, 5, 15 + k * 15, 0, 2 * math.pi); stroke(c, hexc(WHITE, .35), 4)
    rrect(c, 20, -60, 120, 50, 10); fill_keep(c, "#BFE6FF"); stroke(c, NAVY, 7)
    c.arc(80, 50, 26, 0, 2 * math.pi); fill_keep(c, SUN); stroke(c, NAVY, 7)
    c.move_to(170, 30); c.line_to(220, 30); c.line_to(220, 80); stroke(c, NAVY, 10)    # Kurbel
    if on > 0:
        for k in range(3):
            a = (math.sin(t * 6 - k) + 1) / 2 * on
            c.new_path(); c.arc(-75, 5, 90 + k * 35, math.pi * .75, math.pi * 1.25); stroke(c, hexc(WHITE, a), 10)
    c.restore()


def flashlight(c, x, y, s, t=0.0, on=1.0, ang=0.0):
    """Taschenlampe mit Lichtkegel."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    if on > 0:
        c.move_to(120, -45); c.line_to(560, -200); c.line_to(560, 200); c.line_to(120, 45); c.close_path(); fill(c, hexc(SUN, .35 * on))
    rrect(c, -160, -40, 220, 80, 20); fill_keep(c, BLUE); stroke(c, NAVY, 10)
    c.new_path(); c.move_to(60, -40); c.line_to(130, -60); c.line_to(130, 60); c.line_to(60, 40); c.close_path(); fill_keep(c, METAL); stroke(c, NAVY, 10)
    rrect(c, -60, -55, 40, 20, 6); fill_keep(c, RED); stroke(c, NAVY, 6)
    c.restore()


def house(c, x, y, s, t=0.0, lit=1.0, col="#FF8FA8"):
    """Wohnhaus mit Fenstern; lit 0..1 Fensterlicht."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.new_path(); c.move_to(-170, -60); c.line_to(0, -200); c.line_to(170, -60); c.close_path(); fill_keep(c, RED); stroke(c, NAVY, 11)
    panel(c, -140, -60, 280, 260, col, r=10, ow=11, dy=10)
    for i in range(2):
        for j in range(2):
            rrect(c, -105 + j * 130, -30 + i * 110, 80, 70, 8); fill_keep(c, _mix("#3B3566", SUN, lit)); stroke(c, NAVY, 7)
    c.restore()


def water_bottles(c, x, y, s, n=3):
    """Ein paar Wasserflaschen (markenlos) als Vorrat."""
    for k in range(n):
        c.save(); c.translate(x + (k - (n - 1) / 2) * 90 * s, y); c.scale(s, s); _lj(c)
        rrect(c, -35, -110, 70, 210, 24); fill_keep(c, hexc("#7FC8FF", .9)); stroke(c, NAVY, 9)
        rrect(c, -18, -145, 36, 40, 8); fill_keep(c, BLUE); stroke(c, NAVY, 7)
        rrect(c, -35, -30, 70, 50, 4); fill_keep(c, WHITE); stroke(c, NAVY, 6)
        c.restore()


def food_can(c, x, y, s, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -60, -75, 120, 150, 14); fill_keep(c, col); stroke(c, NAVY, 9)
    rrect(c, -60, -20, 120, 45, 2); fill_keep(c, WHITE); stroke(c, NAVY, 6)
    c.save(); c.translate(0, -75); c.scale(1, .25); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore(); fill_keep(c, METAL); stroke(c, NAVY, 7)
    c.restore()


# ---------- Alle Menschen springen (ab Video 014) ----------
CROWD_COLS = [RED, BLUE, LILA, ORA, MINT, GRN]


def crowd(c, x0, x1, y, t, n=8, s=0.8, jump=0.0, rows=1, seed=0):
    """Menschenmenge (Piktogramme). jump = Sprunghöhe in px (alle gleichzeitig)."""
    for r in range(rows):
        for k in range(n):
            x = x0 + (x1 - x0) * (k + (.5 if r % 2 else 0) + .25) / n
            wob = math.sin(t * 5 + k * 1.7 + r) * 4
            person_icon(c, x, y + r * 70 * s - jump + (wob if jump < 2 else 0), s, CROWD_COLS[(k * 5 + r * 2 + seed) % len(CROWD_COLS)])


def globe_people(c, x, y, r, t, n=10, jump=0.0, s=0.5, spread=1.0):
    """Menschen stehen rundum auf einer Kugel; spread 1 = verteilt, 0 = alle oben."""
    for k in range(n):
        a = (k - (n - 1) / 2) * (2 * math.pi / n) * (spread + (1 - spread) * .28)
        c.save(); c.translate(x, y); c.rotate(a)
        person_icon(c, 0, -r - 96 * s - jump, s, CROWD_COLS[k % len(CROWD_COLS)])
        c.restore()


def atom(c, x, y, s, t=0.0):
    """Comic-Atom: Kern + drei Elektronenbahnen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for k in range(3):
        c.save(); c.rotate(k * math.pi / 3); c.scale(1, .36); c.arc(0, 0, 170, 0, 2 * math.pi); c.restore(); stroke(c, NAVY, 17)
        c.save(); c.rotate(k * math.pi / 3); c.scale(1, .36); c.arc(0, 0, 170, 0, 2 * math.pi); c.restore(); stroke(c, WHITE, 8)
        a = t * 3 + k * 2.1; ex, ey = 170 * math.cos(a), 61 * math.sin(a); q = k * math.pi / 3
        c.arc(ex * math.cos(q) - ey * math.sin(q), ex * math.sin(q) + ey * math.cos(q), 20, 0, 2 * math.pi); fill_keep(c, SUN); stroke(c, NAVY, 7)
    for dx, dy, col in ((-18, -10, RED), (18, -12, BLUE), (0, 18, RED)):
        c.arc(dx, dy, 26, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 7)
    c.restore()


def seismograph(c, x, y, s, t=0.0, amp=0.0):
    """Messgerät mit laufender Kurve; amp 0..1 Ausschlag."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    panel(c, -360, -170, 720, 340, WHITE, r=30, ow=12, dy=14)
    for k in range(1, 8):
        c.move_to(-360 + k * 90, -164); c.line_to(-360 + k * 90, 164)
    for k in range(1, 4): c.move_to(-354, -170 + k * 85); c.line_to(354, -170 + k * 85)
    stroke(c, "#D5DEF2", 4)
    for k in range(141):
        px = -340 + k * 4.4; q = k / 140
        v = math.sin(k * .9 + t * 26) * math.sin(k * .37 + t * 9) * 130 * amp * math.exp(-((q - .62) / .24) ** 2) + math.sin(k * .5 + t * 12) * 5
        (c.move_to if k == 0 else c.line_to)(px, v)
    stroke(c, RED, 9)
    c.arc(280, 0, 16, 0, 2 * math.pi); fill_keep(c, RED); stroke(c, NAVY, 6)
    c.restore()


def skyline(c, y, t=0.0, x0=0, x1=1080, col=LILA):
    """Einfache Comic-Stadt (kein reales Bauwerk)."""
    hs = (190, 300, 230, 380, 260, 340, 210, 290); n = len(hs); w = (x1 - x0) / n
    for k, h in enumerate(hs):
        c.rectangle(x0 + k * w, y - h, w, h); fill_keep(c, _mix(col, NAVY, .12 * (k % 3))); stroke(c, NAVY, 9)
        for i in range(2):
            for j in range(int(h // 75)):
                rrect(c, x0 + k * w + 26 + i * 48, y - h + 24 + j * 70, 30, 36, 5); fill_keep(c, SUN if (k + i + j) % 3 else "#4A4480"); stroke(c, NAVY, 4)


# ---------- Loch durch die Erde (ab Video 015) ----------
def earth_cut(c, x, y, r, t=0.0, tunnel=0.0, depth=1.0, glow=1.0):
    """Erde im Querschnitt mit Schichten. tunnel = Tunnelbreite in px, depth 0..1 Bohrfortschritt von oben."""
    c.save(); c.translate(x, y); _lj(c)
    c.arc(r * .05, r * .06, r, 0, 2 * math.pi); fill(c, NAVY)
    for rr, col in ((1.0, "#4CC38A"), (.955, "#B5653A"), (.86, "#F0803C"), (.55, "#FFB02E"), (.22, "#FFF1A8")):
        k = rr * (1 + (.012 * math.sin(t * 4) * glow if rr < .6 else 0))
        c.arc(0, 0, r * k, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, max(5, r * .022))
    if tunnel > 0 and depth > 0:
        h = 2 * r * clamp(depth)
        c.rectangle(-tunnel / 2, -r - 8, tunnel, h + (16 if depth >= 1 else 8)); fill_keep(c, "#2A2260"); stroke(c, NAVY, 8)
        c.rectangle(-tunnel / 2 + 10, -r - 4, tunnel * .12, h); fill(c, hexc(WHITE, .18))
    c.restore()


def drill(c, x, y, s, t=0.0, spin=1.0):
    """Bohrer, Ursprung = Spitze (zeigt nach unten)."""
    c.save(); c.translate(x + math.sin(t * 50) * 3 * spin, y); c.scale(s, s); _lj(c)
    c.move_to(0, 0); c.line_to(-70, -150); c.line_to(70, -150); c.close_path(); fill_keep(c, "#C9D3E6"); stroke(c, NAVY, 10)
    for k in range(3):
        o = ((t * 2.5 * spin + k / 3) % 1); yy = -150 * o; w = 70 * o
        c.move_to(-w, yy); c.line_to(w, yy - 22 * o); stroke(c, NAVY, 7)
    rrect(c, -85, -190, 170, 50, 12); fill_keep(c, ORA); stroke(c, NAVY, 10)
    rrect(c, -55, -330, 110, 145, 18); fill_keep(c, RED); stroke(c, NAVY, 10)
    c.restore()


# ---------- Schnee (ab Video 016) ----------
def snowflake(c, x, y, r, rot=0.0, col=WHITE, face=None, look=(0, 0)):
    """Sechsarmige Flocke mit Navy-Kontur; face optional."""
    c.save(); c.translate(x, y); c.rotate(rot); _lj(c)
    for cc, w in ((NAVY, r * .30), (col, r * .15)):
        for k in range(6):
            a = k * math.pi / 3; ca, sa = math.cos(a), math.sin(a)
            c.move_to(0, 0); c.line_to(r * ca, r * sa)
            for q, L in ((.5, .3), (.75, .24)):
                for d in (-.9, .9):
                    c.move_to(r * q * ca, r * q * sa); c.line_to(r * q * ca + r * L * math.cos(a + d), r * q * sa + r * L * math.sin(a + d))
        stroke(c, cc, w)
    c.restore()
    if face:
        c.arc(x, y, r * .42, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, max(5, r * .07))
        _face(c, x, y - r * .08, r * .27, face, look)


def snowfall(c, t, n=26, y0=0, y1=1330, a=.9, seed=2, dirty=0.0):
    """Fallende Schneepunkte; dirty 0..1 färbt sie grau."""
    col = _mix("#FFFFFF", "#8E8AA6", dirty)
    for k in range(n):
        sp = 90 + (k * 37) % 120; x = (k * 197 + seed * 71) % 1080 + math.sin(t * 1.3 + k) * 26
        y = y0 + ((k * 263 + seed * 31 + t * sp) % (y1 - y0)); r = 7 + (k * 5) % 10
        c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_keep(c, (*col[:3], a)); stroke(c, hexc(NAVY, a * .55), 3)


def snow_ground(c, y, t=0.0, col="#F6FAFF", bottom=1330):
    c.new_path(); c.move_to(-20, bottom); c.line_to(-20, y + 20)
    c.curve_to(200, y - 60, 380, y + 60, 560, y); c.curve_to(740, y - 60, 900, y + 50, 1100, y - 10)
    c.line_to(1100, bottom); c.close_path(); fill_keep(c, col); stroke(c, NAVY, 11)


def snow_bowl(c, x, y, s, t=0.0, dirt=0.0, face="froh"):
    """Becher mit Schneehaube; dirt 0..1 Schmutzpunkte."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for cx, cy, cr in ((-95, -70, 85), (95, -70, 85), (0, -130, 110)):
        c.arc(cx, cy, cr, 0, 2 * math.pi); fill_keep(c, "#F6FAFF"); stroke(c, NAVY, 11)
    c.rectangle(-150, -90, 300, 80); fill(c, "#F6FAFF")
    for cx, cy, cr in ((-95, -70, 76), (95, -70, 76), (0, -130, 101)): c.arc(cx, cy, cr, 0, 2 * math.pi); fill(c, "#F6FAFF")
    if dirt > 0:
        for k in range(14):
            c.new_sub_path(); c.arc(-130 + (k * 101) % 260, -175 + (k * 61) % 125, (5 + k % 4 * 3) * dirt, 0, 2 * math.pi); fill(c, "#5B5570")
    c.move_to(-200, -30); c.line_to(200, -30); c.line_to(140, 170); c.line_to(-140, 170); c.close_path(); fill_keep(c, BLUE); stroke(c, NAVY, 13)
    if face: _face(c, 0, 45, 62, face)
    c.restore()


def exhaust_car(c, x, y, s, t=0.0, col=RED):
    """Auto mit Abgaswolken hinten (links)."""
    for k in range(5):
        ph = (t * .55 + k / 5) % 1
        c.arc(x - 330 * s - ph * 230 * s, y - 10 * s - ph * 110 * s + math.sin(k * 2 + t) * 12, (26 + 55 * ph) * s, 0, 2 * math.pi)
        fill_keep(c, hexc("#8E8AA6", .9 * (1 - ph))); stroke(c, hexc(NAVY, .8 * (1 - ph)), 6)
    car(c, x, y, s, t, col=col, face="froh", drive=.6)


def snowman(c, x, y, s, t=0.0, mood="froh"):
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 2) * .03); c.scale(s, s); _lj(c)
    for sx in (-1, 1):
        c.move_to(sx * 95, -150); c.line_to(sx * 210, -230 - 15 * math.sin(t * 5)); stroke(c, NAVY, 22)
        c.move_to(sx * 95, -150); c.line_to(sx * 210, -230 - 15 * math.sin(t * 5)); stroke(c, "#A86B3C", 10)
    for cy, r in ((0, 150), (-190, 115), (-345, 88)):
        c.arc(0, cy, r, 0, 2 * math.pi); fill_keep(c, "#F6FAFF"); stroke(c, NAVY, 12)
    for k in range(3): c.arc(0, -225 + k * 42, 11, 0, 2 * math.pi); fill(c, NAVY)
    _face(c, 0, -362, 46, mood)
    c.move_to(-4, -350); c.line_to(72, -334); c.line_to(-4, -324); c.close_path(); fill_keep(c, ORA); stroke(c, NAVY, 6)
    rrect(c, -105, -285, 210, 38, 18); fill_keep(c, RED); stroke(c, NAVY, 8)
    rrect(c, 40, -270, 40, 100, 14); fill_keep(c, RED); stroke(c, NAVY, 8)
    rrect(c, -110, -438, 220, 26, 10); fill_keep(c, LILA); stroke(c, NAVY, 8)
    rrect(c, -68, -545, 136, 112, 12); fill_keep(c, LILA); stroke(c, NAVY, 8)
    c.restore()


def dog(c, x, y, s, t=0.0, flip=False, col="#C98F5E"):
    """Comic-Hund (Seitenansicht), wedelt."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); _lj(c)
    a = math.sin(t * 14) * .35
    c.save(); c.translate(-130, -40); c.rotate(-.9 + a); rrect(c, -90, -13, 100, 26, 13); fill_keep(c, col); stroke(c, NAVY, 9); c.restore()
    for lx in (-105, -60, 55, 95):
        rrect(c, lx - 16, 30, 32, 90, 14); fill_keep(c, col); stroke(c, NAVY, 9)
    rrect(c, -145, -65, 280, 125, 58); fill_keep(c, col); stroke(c, NAVY, 11)
    c.arc(150, -105, 78, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 11)
    rrect(c, 165, -105, 105, 62, 30); fill_keep(c, "#EBC49A"); stroke(c, NAVY, 9)
    c.arc(262, -92, 16, 0, 2 * math.pi); fill(c, NAVY)
    c.arc(165, -130, 11, 0, 2 * math.pi); fill(c, NAVY)
    c.save(); c.translate(105, -150); c.rotate(.35); rrect(c, -26, -10, 50, 105, 24); fill_keep(c, "#8A5A34"); stroke(c, NAVY, 9); c.restore()
    c.restore()


# ---------- Schwarzes Loch (ab Video 017) ----------
def black_hole(c, x, y, r, t=0.0, face=None, look=(0, 0), tilt=-0.22):
    """Schwarzes Loch mit leuchtender Akkretionsscheibe (Comic)."""
    c.save(); c.translate(x, y); c.rotate(tilt); _lj(c)
    def disk(a0, a1):
        for rr, col, w in ((2.0, NAVY, .86), (2.0, "#FF5A1F", .68), (1.86, ORA, .40), (1.74, SUN, .18)):
            c.save(); c.scale(1, .30); c.new_sub_path(); c.arc(0, 0, r * rr, a0, a1); c.restore(); stroke(c, col, r * w * .55)
        for k in range(9):
            a = (t * 1.6 + k * 2 * math.pi / 9) % (2 * math.pi)
            if a0 <= a <= a1:
                c.save(); c.scale(1, .30); c.new_sub_path(); c.arc(0, 0, r * (1.8 + .12 * (k % 3)), a, min(a1, a + .22)); c.restore(); stroke(c, WHITE, r * .05)
    disk(math.pi, 2 * math.pi)
    c.arc(0, 0, r * 1.16, 0, 2 * math.pi); fill_keep(c, SUN); stroke(c, NAVY, r * .07)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, "#05030F"); stroke(c, NAVY, r * .05)
    disk(0, math.pi)
    c.restore()
    if face: _face(c, x, y - r * .42, r * .27, face, look)


def astro(c, x, y, s, t=0.0, stretch=0.0, mood="froh", ang=0.0, col=WHITE, a=1.0, look=(0, 0)):
    """Kleine Astronautenfigur (Füße unten). stretch 0..1 = Spaghettisierung nach unten."""
    if a <= .01: return
    c.push_group()
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    w = 1 - .62 * stretch; L = 1 + 3.4 * stretch
    rrect(c, -70 * w, -20, 140 * w, 130 * L, 40 * w); fill_keep(c, "#B9C4DA"); stroke(c, NAVY, 10)  # Rucksack
    for sx in (-1, 1):
        wa = math.sin(t * 5 + sx) * 14 * (1 - stretch)
        c.move_to(sx * 45 * w, 20); c.curve_to(sx * 110 * w, 30 + 30 * L, sx * 110 * w, 50 * L, sx * 95 * w, 70 * L + wa); stroke(c, NAVY, 44 * w + 8)
        c.move_to(sx * 45 * w, 20); c.curve_to(sx * 110 * w, 30 + 30 * L, sx * 110 * w, 50 * L, sx * 95 * w, 70 * L + wa); stroke(c, col, 44 * w - 8)
        rrect(c, sx * 28 * w - 23 * w, 95 * L, 46 * w, 95 * L, 18 * w); fill_keep(c, col); stroke(c, NAVY, 10)
        rrect(c, sx * 30 * w - 29 * w, 180 * L, 58 * w, 34, 14); fill_keep(c, RED); stroke(c, NAVY, 9)
    rrect(c, -55 * w, -10, 110 * w, 125 * L, 34 * w); fill_keep(c, col); stroke(c, NAVY, 10)
    rrect(c, -26 * w, 35 * L, 52 * w, 34, 8); fill_keep(c, BLUE); stroke(c, NAVY, 6)
    k = 1 - .25 * stretch
    c.save(); c.translate(0, -70); c.scale(k, 1 + .25 * stretch)
    c.arc(0, 0, 88, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 11)
    c.arc(0, 4, 64, 0, 2 * math.pi); fill_keep(c, "#9FD8FF"); stroke(c, NAVY, 8)
    _face(c, 0, -8, 34, mood, look)
    c.restore(); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


def vacuum_cleaner(c, x, y, s, t=0.0):
    """Staubsauger (markenlos)."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for col, w in ((NAVY, 44), ("#9C96C2", 24)):
        c.move_to(60, -60); c.curve_to(140, -300, 260, -230, 300, 90); stroke(c, col, w)
    rrect(c, 215, 80, 190, 50, 16); fill_keep(c, NAVY); stroke(c, NAVY, 8)
    rrect(c, -190, -110, 300, 200, 80); fill_keep(c, RED); stroke(c, NAVY, 13)
    for wx in (-120, 50):
        c.arc(wx, 95, 42, 0, 2 * math.pi); fill_keep(c, "#4A4480"); stroke(c, NAVY, 10)
    _face(c, -40, -30, 42, "froh")
    c.restore()


# ---------- Weihnachtsbaum (ab Video 018) ----------
BAUBLES = [RED, SUN, BLUE, ORA, LILA, WHITE]


def flame(c, x, y, s, t=0.0, ph=0.0, face=None):
    """Comic-Flamme, Ursprung unten Mitte, ca. 260*s hoch."""
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s * (1 + .05 * math.sin(t * 11 + ph)), s * (1 + .10 * math.sin(t * 9 + ph * 2))); _lj(c)
    for k, col in ((1.0, RED), (.70, ORA), (.42, SUN)):
        w = math.sin(t * 8 + ph) * 16 * k
        c.new_path(); c.move_to(0, 0)
        c.curve_to(-130 * k, 0, -120 * k, -120 * k, -70 * k, -165 * k); c.curve_to(-62 * k, -130 * k, -44 * k, -120 * k, -36 * k, -125 * k)
        c.curve_to(-40 * k, -190 * k, -5 * k + w, -230 * k, 14 * k + w, -270 * k); c.curve_to(20 * k, -200 * k, 60 * k, -180 * k, 66 * k, -130 * k)
        c.curve_to(80 * k, -135 * k, 88 * k, -150 * k, 88 * k, -165 * k); c.curve_to(130 * k, -110 * k, 120 * k, 0, 0, 0); c.close_path()
        fill_keep(c, col)
        stroke(c, NAVY, 12) if k == 1.0 else c.new_path()
    if face: _face(c, 0, -70, 40, face)
    c.restore()


def xmas_tree(c, x, y, s, t=0.0, dry=0.0, bare=0.0, deco=1.0, face="froh", look=(0, 0), water=1.0, stand=True):
    """Weihnachtsbaum (Standfuß bei y, ca. 820*s hoch). dry 0..1 grün→braun, bare 0..1 Nadeln weg (Gerippe)."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.rotate(math.sin(t * 1.8) * .012)
    g1 = _mix("#1FA85A", "#B5793A", dry); g2 = _mix("#36CC77", "#D39A55", dry)
    rrect(c, -26, -190 - 520 * bare, 52, 170 + 520 * bare, 10); fill_keep(c, "#8B5A3C"); stroke(c, NAVY, 10)
    if bare > .02:
        for k in range(7):
            yy = -200 - k * 72; L = (250 - k * 30) * clamp(bare * 1.6)
            for sx in (-1, 1):
                for col, w in ((NAVY, 26), ("#8B5A3C", 11)): c.move_to(0, yy); c.line_to(sx * L, yy + 55 - k * 4); stroke(c, col, w)
    al = 1 - bare
    if al > .02:
        c.push_group()
        for (top, bot, w) in ((-430, -140, 290), (-600, -320, 235), (-760, -500, 175)):
            def tri(dx=0, dy=0):
                c.new_path(); c.move_to(dx, top + dy); c.line_to(w + dx, bot + dy)
                n = 5
                for k in range(n):
                    xa = w - (k + .5) * 2 * w / n; xb = w - (k + 1) * 2 * w / n
                    c.curve_to(xa + w / n * .5 + dx, bot + 44 + dy, xa - w / n * .5 + dx, bot + 44 + dy, xb + dx, bot + dy)
                c.close_path()
            tri(10, 12); fill(c, NAVY); tri(); fill_keep(c, g1); stroke(c, NAVY, 13)
            c.move_to(-w * .12, top + 70); c.line_to(-w * .52, bot - 34); stroke(c, g2, 18)
        if deco > 0:
            for k, (bx, by) in enumerate(((-190, -150), (-70, -120), (90, -135), (205, -165), (-120, -330), (130, -335), (-95, -505), (80, -515))):
                r = 30 * deco; sw = math.sin(t * 2.5 + k) * 5
                c.arc(bx + sw, by + 14, r, 0, 2 * math.pi); fill_keep(c, BAUBLES[k % 6]); stroke(c, NAVY, 8)
                c.arc(bx + sw - r * .3, by + 14 - r * .3, r * .2, 0, 2 * math.pi); fill(c, WHITE)
        if face: _face(c, 0, -285, 62, face, look)
        c.pop_group_to_source(); c.paint_with_alpha(clamp(al * 1.4))
    if deco > 0: star(c, 0, -775, 72 * deco, t)
    if stand:
        rrect(c, -130, -58, 260, 100, 26); fill_keep(c, RED); stroke(c, NAVY, 12)
        if water > 0: rrect(c, -108, -40 + 60 * (1 - water), 216, max(8, 62 * water), 12); fill(c, "#7FC8FF")
    c.restore()


def needles(c, x, y, w, h, t, n=40, col="#B5793A", seed=0):
    """Rieselnde Nadeln im Rechteck (x = Mitte, y = oben)."""
    _lj(c)
    for k in range(n):
        ph = (t * (.35 + (k % 5) * .06) + k * .618 + seed) % 1
        nx = x - w / 2 + (k * 137 + seed * 53) % w + math.sin(t * 3 + k) * 12; ny = y + h * ph; a = k * 1.3 + t * 2
        for cc, ww in ((NAVY, 13), (col, 7)): c.move_to(nx, ny); c.line_to(nx + 26 * math.cos(a), ny + 26 * math.sin(a)); stroke(c, cc, ww)


def needle_pile(c, x, y, w, h, col="#B5793A"):
    if h < 3: return
    _lj(c); c.new_path(); c.move_to(x - w / 2, y); c.curve_to(x - w * .3, y - h * .5, x - w * .15, y - h, x, y - h); c.curve_to(x + w * .15, y - h, x + w * .3, y - h * .5, x + w / 2, y); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 11)
    for k in range(26):
        u = (k * .618) % 1; px = x + (u - .5) * w * .8; py = y - 8 - (1 - abs(u - .5) * 2) * h * .75 * ((k * .37) % 1); a = k * 1.9
        c.move_to(px, py); c.line_to(px + 22 * math.cos(a), py - abs(9 * math.sin(a))); stroke(c, "#7A4A20", 6)


def watering_can(c, x, y, s, t=0.0, pour=0.0, col=BLUE):
    """Gießkanne, Tülle nach links; pour 0..1 gießt."""
    c.save(); c.translate(x, y); c.rotate(-.5 * pour); c.scale(s, s); _lj(c)
    c.new_sub_path(); c.arc(110, -20, 80, -1.4, 1.4); stroke(c, NAVY, 40); c.new_sub_path(); c.arc(110, -20, 80, -1.4, 1.4); stroke(c, col, 18)
    for cc, w in ((NAVY, 52), (col, 28)): c.move_to(-80, 60); c.line_to(-240, -80); stroke(c, cc, w)
    c.save(); c.translate(-250, -92); c.rotate(-.85); rrect(c, -52, -22, 104, 44, 14); fill_keep(c, SUN); stroke(c, NAVY, 10); c.restore()
    rrect(c, -110, -110, 220, 220, 34); fill_keep(c, col); stroke(c, NAVY, 13)
    _face(c, 0, -20, 44, "froh")
    c.restore()


def tannin_drops(c, x, y0, y1, t, n=6):
    """Wassertropfen-Strahl von y0 nach y1."""
    for k in range(n):
        ph = (t * 1.6 + k / n) % 1; tear_drop(c, x + math.sin(k * 2.4) * 22, y0 + (y1 - y0) * ph, 17)


def radiator(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for k in range(5): rrect(c, -190 + k * 78, -130, 64, 260, 28); fill_keep(c, WHITE); stroke(c, NAVY, 11)
    for k in range(3):
        xx = -110 + k * 110
        for cc, w in ((NAVY, 24), (ORA, 12)):
            c.move_to(xx, -165)
            for i in range(1, 14): c.line_to(xx + math.sin(i * .7 + t * 6) * 16, -165 - i * 9)
            stroke(c, cc, w)
    c.restore()


# ---------- Insekten (ab Video 019) ----------
def bee(c, x, y, s, t=0.0, ph=0.0, mood="froh", flip=False, a=1.0):
    """Biene (Seitenansicht), schwirrt."""
    if a <= .01 or s <= .01: return
    c.push_group()
    c.save(); c.translate(x, y + math.sin(t * 6 + ph) * 10 * s); c.scale(-s if flip else s, s); c.rotate(math.sin(t * 3 + ph) * .08); _lj(c)
    f = .55 + .45 * abs(math.sin(t * 26 + ph))
    for dx, r in ((-30, -.35), (25, .15)):
        c.save(); c.translate(dx, -62); c.rotate(r); c.scale(.55, f); c.arc(0, -62, 68, 0, 2 * math.pi); c.restore(); fill_keep(c, hexc("#DDF3FF", .9)); stroke(c, NAVY, 8)
    c.move_to(-105, 5); c.line_to(-142, 12); stroke(c, NAVY, 13)
    def body(): c.save(); c.scale(1.45, 1); c.new_sub_path(); c.arc(0, 0, 75, 0, 2 * math.pi); c.restore()
    body(); fill(c, SUN); c.save(); body(); c.clip()
    for bx in (-70, -18): c.rectangle(bx - 14, -90, 28, 180); fill(c, NAVY)
    c.restore(); body(); stroke(c, NAVY, 12)
    for sx in (0, 26):
        c.move_to(60 + sx, -62); c.curve_to(70 + sx, -100, 92 + sx, -108, 104 + sx, -100); stroke(c, NAVY, 8); c.arc(106 + sx, -100, 9, 0, 2 * math.pi); fill(c, NAVY)
    _face(c, 58, -12, 32, mood, (1, 0))
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


def mosquito(c, x, y, s, t=0.0, ph=0.0, flip=False, a=1.0):
    if a <= .01 or s <= .01: return
    c.push_group()
    c.save(); c.translate(x + math.sin(t * 5 + ph) * 10, y + math.cos(t * 7 + ph) * 8); c.scale(-s if flip else s, s); _lj(c)
    for k in range(3): c.move_to(-10 + k * 16, 20); c.line_to(-30 + k * 26, 62); c.line_to(-44 + k * 34, 100); stroke(c, NAVY, 7)
    f = .5 + .5 * abs(math.sin(t * 30 + ph))
    c.save(); c.translate(-12, -30); c.rotate(-.5); c.scale(.4, f); c.arc(0, -62, 64, 0, 2 * math.pi); c.restore(); fill_keep(c, hexc("#DDF3FF", .9)); stroke(c, NAVY, 7)
    c.save(); c.rotate(.2); c.scale(2.1, .75); c.arc(-14, 0, 34, 0, 2 * math.pi); c.restore(); fill_keep(c, "#9C96C2"); stroke(c, NAVY, 9)
    c.move_to(78, 6); c.line_to(138, 46); stroke(c, NAVY, 8)
    c.arc(52, -8, 36, 0, 2 * math.pi); fill_keep(c, "#9C96C2"); stroke(c, NAVY, 9)
    c.arc(60, -14, 13, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 5); c.arc(63, -13, 6, 0, 2 * math.pi); fill(c, NAVY)
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


def butterfly(c, x, y, s, t=0.0, ph=0.0, col=LILA, a=1.0):
    if a <= .01 or s <= .01: return
    c.push_group()
    c.save(); c.translate(x, y + math.sin(t * 4 + ph) * 12); c.scale(s, s); _lj(c); f = .35 + .65 * abs(math.sin(t * 7 + ph))
    for sx in (-1, 1):
        c.save(); c.scale(sx * f, 1)
        c.arc(62, -38, 56, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 10); c.arc(48, 42, 40, 0, 2 * math.pi); fill_keep(c, ORA); stroke(c, NAVY, 10)
        c.arc(64, -40, 18, 0, 2 * math.pi); fill(c, SUN); c.restore()
        c.move_to(0, -62); c.curve_to(sx * 8, -90, sx * 24, -100, sx * 34, -98); stroke(c, NAVY, 7)
    rrect(c, -14, -66, 28, 136, 14); fill_keep(c, "#4A4480"); stroke(c, NAVY, 8)
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


def flower(c, x, y, s, t=0.0, col=RED, wilt=0.0, stem=240, face="froh", ph=0.0):
    """Blume, Stielfuß bei y. wilt 0..1 lässt sie hängen und ausbleichen."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    b = math.sin(t * 2 + ph) * 8 + wilt * 55; hy = -stem + wilt * 90
    for cc, w in ((NAVY, 26), (_mix(GRN, "#9A8A4A", wilt), 12)): c.move_to(0, 0); c.curve_to(0, -stem * .5, 0, -stem * 1.05, b, hy); stroke(c, cc, w)
    c.save(); c.translate(30, -stem * .4); c.rotate(-.5 + wilt); c.scale(1.6, .7); c.arc(10, 0, 26, 0, 2 * math.pi); c.restore(); fill_keep(c, _mix(GRN, "#9A8A4A", wilt)); stroke(c, NAVY, 8)
    c.translate(b, hy); c.rotate(wilt * 1.1 + math.sin(t * 2 + ph) * .05)
    for k in range(7):
        a = k * 2 * math.pi / 7; c.arc(62 * math.cos(a), 62 * math.sin(a), 38, 0, 2 * math.pi); fill_keep(c, _mix(col, "#B9AFA0", wilt)); stroke(c, NAVY, 9)
    c.arc(0, 0, 52, 0, 2 * math.pi); fill_keep(c, SUN); stroke(c, NAVY, 9); _face(c, 0, -8, 27, face if wilt < .5 else "schock")
    c.restore()


def bread(c, x, y, s, t=0.0, face="froh"):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -150, -80, 300, 170, 75); fill_keep(c, "#D9934A"); stroke(c, NAVY, 13)
    for k in (-1, 0, 1): c.move_to(k * 78 - 18, -62); c.line_to(k * 78 + 18, -22); stroke(c, "#FFE2AE", 16)
    _face(c, 0, 22, 40, face); c.restore()


def corn(c, x, y, s, t=0.0, face="froh"):
    c.save(); c.translate(x, y); c.rotate(.15); c.scale(s, s); _lj(c)
    rrect(c, -62, -165, 124, 290, 60); fill_keep(c, SUN); stroke(c, NAVY, 12)
    for i in range(3):
        for j in range(6): c.arc(-34 + i * 34, -125 + j * 36, 11, 0, 2 * math.pi); fill(c, "#F0AE1B")
    for sx in (-1, 1):
        c.new_path(); c.move_to(0, 150); c.curve_to(sx * 130, 110, sx * 120, -10, sx * 84, -70); c.curve_to(sx * 60, 20, sx * 30, 70, 0, 150); c.close_path(); fill_keep(c, GRN); stroke(c, NAVY, 11)
    _face(c, 0, -60, 34, face); c.restore()


def rice_bowl(c, x, y, s, t=0.0, face="froh"):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.new_path(); c.arc(0, -10, 128, math.pi, 2 * math.pi); c.close_path(); fill_keep(c, WHITE); stroke(c, NAVY, 12)
    for k in range(14): q = k * 1.7; c.move_to(-90 + (k * 53) % 180, -24 - (k * 29) % 62); c.rel_line_to(12 * math.cos(q), 8 * math.sin(q)); stroke(c, "#C9D2E6", 8)
    c.new_path(); c.move_to(-150, -14); c.line_to(150, -14); c.curve_to(140, 80, 80, 120, 0, 120); c.curve_to(-80, 120, -140, 80, -150, -14); c.close_path(); fill_keep(c, BLUE); stroke(c, NAVY, 13)
    _face(c, 0, 34, 38, face); c.restore()


def cherries(c, x, y, s, t=0.0, face="froh"):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for sx in (-1, 1): c.move_to(20, -170); c.curve_to(sx * 40, -120, sx * 70, -80, sx * 72, -20); stroke(c, NAVY, 13)
    c.save(); c.translate(70, -170); c.rotate(.2); c.scale(1.8, .8); c.arc(0, 0, 34, 0, 2 * math.pi); c.restore(); fill_keep(c, GRN); stroke(c, NAVY, 10)
    for sx in (-1, 1): c.arc(sx * 74, 40, 74, 0, 2 * math.pi); fill_keep(c, RED); stroke(c, NAVY, 12); _face(c, sx * 74, 34, 32, face)
    c.restore()


def almond(c, x, y, s, t=0.0, face="froh"):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    c.new_path(); c.move_to(0, -135); c.curve_to(120, -50, 115, 110, 0, 125); c.curve_to(-115, 110, -120, -50, 0, -135); c.close_path(); fill_keep(c, "#B8703A"); stroke(c, NAVY, 12)
    for k in (-1, 0, 1): c.move_to(k * 14, -92); c.curve_to(k * 62, -30, k * 62, 60, k * 24, 102); stroke(c, hexc("#8A4B20", .8), 7)
    _face(c, 0, 10, 40, face); c.restore()


def melon(c, x, y, s, t=0.0, face="froh"):
    """Wassermelonen-Scheibe."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for r, col in ((165, GRN), (138, "#E9FFD9"), (120, RED)):
        c.new_path(); c.arc(0, -60, r, 0, math.pi); c.close_path(); fill(c, col)
    c.new_path(); c.arc(0, -60, 165, 0, math.pi); c.close_path(); stroke(c, NAVY, 13)
    for sx, sy in ((-80, -30), (80, -30), (-62, 22), (62, 22), (0, 42)): c.save(); c.translate(sx, sy); c.scale(.6, 1); c.arc(0, 0, 11, 0, 2 * math.pi); c.restore(); fill(c, NAVY)
    _face(c, 0, -22, 36, face); c.restore()


def choc_bar(c, x, y, s, t=0.0, face="froh", a=1.0):
    """Schokoladentafel (markenlos)."""
    if a <= .01: return
    c.push_group(); c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    rrect(c, -138, -188, 300, 400, 22); fill(c, NAVY); rrect(c, -150, -200, 300, 400, 22); fill_keep(c, "#7A4526"); stroke(c, NAVY, 13)
    for i in range(3):
        for j in range(4): rrect(c, -136 + i * 93, -186 + j * 94, 85, 86, 12); fill_keep(c, "#935632"); stroke(c, "#5A2F17", 6)
    _face(c, 0, -20, 62, face); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


def cow(c, x, y, s, t=0.0, flip=False, mood="froh"):
    """Comic-Kuh (Seitenansicht)."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); _lj(c)
    c.move_to(-170, -70); c.curve_to(-215, -40, -205, 20, -198 + math.sin(t * 4) * 16, 50); stroke(c, NAVY, 13)
    for lx in (-130, -85, 70, 115): rrect(c, lx - 19, 30, 38, 115, 12); fill_keep(c, WHITE); stroke(c, NAVY, 10); rrect(c, lx - 19, 122, 38, 26, 8); fill(c, NAVY)
    def b(): rrect(c, -175, -110, 340, 180, 70)
    b(); fill(c, WHITE); c.save(); b(); c.clip()
    for px, py, r in ((-110, -70, 58), (20, 20, 50), (80, -95, 48)): c.arc(px, py, r, 0, 2 * math.pi); fill(c, "#4A4480")
    c.restore(); b(); stroke(c, NAVY, 13)
    for sx in (-1, 1): c.move_to(195 + sx * 48, -195); c.curve_to(195 + sx * 66, -220, 195 + sx * 62, -240, 195 + sx * 50, -250); stroke(c, NAVY, 18)
    rrect(c, 115, -215, 160, 150, 60); fill_keep(c, WHITE); stroke(c, NAVY, 12)
    _face(c, 195, -165, 42, "neutral" if mood == "froh" else mood)
    rrect(c, 125, -125, 140, 74, 34); fill_keep(c, "#FFB3C4"); stroke(c, NAVY, 10)
    for sx in (-1, 1): c.arc(195 + sx * 28, -90, 8, 0, 2 * math.pi); fill(c, NAVY)
    c.restore()


def cow_pat(c, x, y, s, t=0.0, face=None):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for yy, w, h in ((0, 130, 46), (-32, 92, 40), (-60, 52, 34)):
        c.save(); c.translate(0, yy); c.scale(w / h, 1); c.arc(0, 0, h, 0, 2 * math.pi); c.restore(); fill_keep(c, "#8B5A2B"); stroke(c, NAVY, 10)
    if face: _face(c, 0, -14, 30, face)
    c.restore()


def dung_beetle(c, x, y, s, t=0.0, flip=False):
    """Mistkäfer rollt eine Kugel (nach rechts)."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); _lj(c)
    c.save(); c.translate(120, -20); c.rotate(t * 2.4); c.arc(0, 0, 88, 0, 2 * math.pi); fill_keep(c, "#8B5A2B"); stroke(c, NAVY, 12)
    for k in range(5): c.arc(48 * math.cos(k * 1.3), 48 * math.sin(k * 1.3), 10, 0, 2 * math.pi); fill(c, "#6A411C")
    c.restore()
    for k in range(3): c.move_to(-60 + k * 34, 30); c.line_to(-78 + k * 44 + math.sin(t * 12 + k * 2) * 10, 68); stroke(c, NAVY, 9)
    c.save(); c.translate(-40, 0); c.rotate(-.12); c.scale(1.35, .9); c.arc(0, 0, 58, 0, 2 * math.pi); c.restore(); fill_keep(c, "#3D57B8"); stroke(c, NAVY, 11)
    c.move_to(-100, -24); c.curve_to(-60, -46, -20, -44, 10, -30); stroke(c, "#7F97EE", 9)
    c.arc(38, -8, 32, 0, 2 * math.pi); fill_keep(c, "#2E4391"); stroke(c, NAVY, 9); _face(c, 36, -14, 18, "froh", (1, 0))
    c.restore()


def frog(c, x, y, s, t=0.0, mood="schock"):
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for sx in (-1, 1): c.save(); c.translate(sx * 92, 62); c.scale(1.5, .8); c.arc(0, 0, 36, 0, 2 * math.pi); c.restore(); fill_keep(c, GRN); stroke(c, NAVY, 10)
    c.save(); c.scale(1.2, 1); c.arc(0, 0, 92, 0, 2 * math.pi); c.restore(); fill_keep(c, "#4FD487"); stroke(c, NAVY, 12)
    for sx in (-1, 1):
        c.arc(sx * 54, -82, 38, 0, 2 * math.pi); fill_keep(c, "#4FD487"); stroke(c, NAVY, 11); c.arc(sx * 54, -84, 22, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 6); c.arc(sx * 54, -82, 9, 0, 2 * math.pi); fill(c, NAVY)
    if mood == "schock": c.save(); c.translate(0, 18); c.scale(1.2, 1); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore(); fill_keep(c, "#8B1E3F"); stroke(c, NAVY, 8)
    else: c.arc(0, -6, 52, .15 * math.pi, .85 * math.pi); stroke(c, NAVY, 10)
    c.restore()


def lizard(c, x, y, s, t=0.0, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); _lj(c); w = math.sin(t * 4) * 18
    for cc, ww in ((NAVY, 54), (ORA, 32)): c.move_to(-90, 10); c.curve_to(-170, 30, -190, -40 + w, -260, -20 + w); stroke(c, cc, ww)
    for lx in (-70, 60):
        for cc, ww in ((NAVY, 32), (ORA, 14)): c.move_to(lx, 25); c.line_to(lx + 22, 78); stroke(c, cc, ww)
    rrect(c, -120, -38, 230, 80, 38); fill_keep(c, ORA); stroke(c, NAVY, 11)
    for k in range(4): c.arc(-80 + k * 42, -14, 9, 0, 2 * math.pi); fill(c, RED)
    c.save(); c.translate(135, -28); c.scale(1.25, 1); c.arc(0, 0, 54, 0, 2 * math.pi); c.restore(); fill_keep(c, ORA); stroke(c, NAVY, 11); _face(c, 142, -42, 28, "schock", (1, 0))
    c.restore()


def mower(c, x, y, s, t=0.0, col=RED):
    """Rasenmäher (markenlos)."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c)
    for cc, w in ((NAVY, 34), ("#9C96C2", 15)): c.move_to(-90, -30); c.line_to(-250, -230); c.line_to(-300, -230); stroke(c, cc, w)
    rrect(c, -70, -120, 140, 90, 22); fill_keep(c, "#4A4480"); stroke(c, NAVY, 11); rrect(c, -150, -60, 300, 100, 34); fill_keep(c, col); stroke(c, NAVY, 13)
    for wx in (-100, 100): c.arc(wx, 46, 42, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 15); c.arc(wx, 46, 10, 0, 2 * math.pi); fill(c, NAVY)
    c.restore()


# ---------- 020 Haare nicht waschen ----------
HAIR = "#8A4B2A"; SCALP = "#FFC9A3"

def _tube(c, pts, r0, r1, col, ow=11):
    """Verjüngter Schlauch entlang pts (Radius r0 → r1) mit Navy-Kontur."""
    _lj(c); n = len(pts)
    for cc, extra in ((NAVY, ow), (col, 0)):
        for i in range(n - 1):
            r = r0 + (r1 - r0) * i / max(1, n - 1)
            c.move_to(*pts[i]); c.line_to(*pts[i + 1]); stroke(c, cc, 2 * (r + extra))


def oil_drop(c, x, y, r, a=1.0, col="#FFC21A"):
    """Talg-/Öltropfen."""
    if a <= .01 or r < 1: return
    c.save(); _lj(c); c.new_path(); c.move_to(x, y - 1.7 * r); c.curve_to(x + .5 * r, y - .8 * r, x + r, y - .4 * r, x + r, y + .1 * r)
    c.arc(x, y + .1 * r, r, 0, math.pi); c.curve_to(x - r, y - .4 * r, x - .5 * r, y - .8 * r, x, y - 1.7 * r); c.close_path()
    fill_keep(c, hexc(col, a)); stroke(c, hexc(NAVY, a), max(4, r * .2)); c.arc(x - r * .35, y + .1 * r, r * .2, 0, 2 * math.pi); fill(c, hexc(WHITE, a)); c.restore()


def head(c, x, y, s, t=0.0, grease=0.0, mood="froh", hair=HAIR, look=(0, 0), shine=0.0, shirt=BLUE, flakes=0.0):
    """Anonyme Comic-Person (Kopf + Schultern), Ursprung = Gesichtsmitte. grease 0..1: volle Haare → fettige, platte Strähnen."""
    g = clamp(grease); col = _mix(hair, "#4E3118", g * .75)
    c.save(); c.translate(x, y + math.sin(t * 2.6) * 5 * s); c.scale(s, s); _lj(c)
    rrect(c, -185, 235, 370, 190, 90); fill_keep(c, shirt); stroke(c, NAVY, 13); rrect(c, -48, 150, 96, 125, 34); fill_keep(c, SCALP); stroke(c, NAVY, 11)
    vol = 1 - .22 * g; w = 205 * vol
    c.new_path(); c.move_to(-w, 225); c.curve_to(-w - 45 * (1 - g), 60, -w - 25 * (1 - g), -215 * vol, 0, -222 * vol); c.curve_to(w + 25 * (1 - g), -215 * vol, w + 45 * (1 - g), 60, w, 225)
    n = 8
    for k in range(n): xx = w - 2 * w * (k + .5) / n; c.line_to(xx, 225 + (14 + 34 * g) + 5 * math.sin(t * 3 + k)); c.line_to(w - 2 * w * (k + 1) / n, 222 - 44 * g)
    c.close_path(); fill_keep(c, col); stroke(c, NAVY, 13)
    c.save(); c.scale(1, 1.12); c.arc(0, 5, 142, 0, 2 * math.pi); c.restore(); fill_keep(c, SCALP); stroke(c, NAVY, 12)
    # Pony
    c.new_path(); c.move_to(-148 * (1 - .04 * g), 10); c.curve_to(-165, -120, -90, -196 * vol, 0, -200 * vol); c.curve_to(90, -196 * vol, 165, -120, 148 * (1 - .04 * g), 10)
    m = 7
    for k in range(1, m): xx = 148 - 296 * k / m; c.line_to(xx + 18, -66 + (k % 2) * 8 + 40 * g * (k % 2)); c.line_to(xx, -92 - 22 * g)
    c.close_path(); fill_keep(c, col); stroke(c, NAVY, 11)
    for k in range(3): c.arc(0, -40 * vol, 150 * vol - k * 2, -2.2 + k * .55, -1.95 + k * .55); stroke(c, hexc("#FFE9A8" if g > .4 else WHITE, .35 + .5 * max(g, shine)), 15)
    if g > .3:
        for k in range(5):
            ph = (t * .35 + k * .23) % 1; xx = -w + 2 * w * k / 4; oil_drop(c, xx * .98, -60 + 270 * ph, 13 * g, a=clamp(3 * ph) * clamp(4 * (1 - ph)))
    if shine > 0:
        for k, (sx, sy) in enumerate(((-210, -130), (215, -90), (150, -225))):
            from anim import sparkle
            sparkle(c, sx, sy, 34 * shine * (.7 + .3 * math.sin(t * 6 + k * 2)), WHITE)
    if flakes > 0:
        for k in range(int(22 * flakes)):
            ph = (t * .4 + k * .137) % 1; xx = -210 + (k * 97) % 420; c.save(); c.translate(xx + 12 * math.sin(t * 3 + k), -140 + 440 * ph); c.rotate(k + t); c.rectangle(-9, -6, 18, 12); fill_keep(c, WHITE); stroke(c, NAVY, 4); c.restore()
    for sx in (-1, 1): c.save(); c.translate(sx * 88, 62); c.scale(1.4, 1); c.arc(0, 0, 17, 0, 2 * math.pi); c.restore(); fill(c, hexc(RED, .35))
    _face(c, 0, 22, 78, mood, look)
    c.restore()


def scalp_cut(c, y, t=0.0, oil=0.0, dirt=0.0, n=5, bottom=1330, hair=HAIR):
    """Kopfhaut-Querschnitt: Haut ab y, n Haare mit Talgdrüsen, Talgfilm (oil 0..1), Schuppen/Dreck (dirt 0..1)."""
    c.save(); _lj(c); gap = 1080 / n; xs = [gap * (k + .5) for k in range(n)]
    c.rectangle(-20, y, 1120, bottom - y); fill_keep(c, SCALP); stroke(c, NAVY, 13)
    c.rectangle(-14, y + 190, 1108, bottom - y - 190); fill(c, "#FF9E8A")
    for k, x in enumerate(xs):
        sw = math.sin(t * 1.6 + k) * 22
        for cc, ww in ((NAVY, 46), (_mix(hair, "#4E3118", oil * .6), 24)): c.move_to(x, y + 230); c.curve_to(x, y - 100, x + 10, y - 500, x + 60 + sw, y - 1150); stroke(c, cc, ww)
        c.arc(x, y + 236, 34, 0, 2 * math.pi); fill_keep(c, "#E86A5C"); stroke(c, NAVY, 10)
        for i, (dx, dy, r) in enumerate(((44, 92, 30), (74, 116, 26), (48, 136, 28))): c.arc(x + dx, y + dy + 2 * math.sin(t * 4 + i), r, 0, 2 * math.pi); fill_keep(c, "#FFD45A"); stroke(c, NAVY, 8)
        for j in range(2):
            ph = (t * .5 + j * .5 + k * .2) % 1
            if oil > .02: oil_drop(c, x + 26 - 14 * ph, y + 70 - 85 * ph, 15, a=clamp(4 * ph) * clamp(4 * (1 - ph)))
    if oil > .02:
        h = 16 + 62 * oil; c.new_path(); c.move_to(-20, y + 6)
        for i in range(28): xx = -20 + i * 41.5; c.line_to(xx, y - h + 9 * math.sin(xx * .014 + t * 2) - 26 * oil * sum(math.exp(-((xx - q) / 40) ** 2) for q in xs))
        c.line_to(1101, y + 6); c.close_path(); fill_keep(c, hexc("#FFC21A", .9)); stroke(c, NAVY, 10)
    m = int(26 * dirt)
    for k in range(m):
        xx = 30 + (k * .618034 % 1) * 1020; yy = y - 28 - 60 * oil * ((k * 37) % 10) / 10
        c.save(); c.translate(xx, yy); c.rotate(k)
        if k % 3: c.rectangle(-17, -11, 34, 22); fill_keep(c, WHITE)
        else: c.arc(0, 0, 13, 0, 2 * math.pi); fill_keep(c, "#6B5A52")
        stroke(c, NAVY, 6); c.restore()
    c.restore()


def yeast(c, x, y, r, t=0.0, ph=0.0, col="#C58BFF", mood="froh", a=1.0):
    """Hefepilz: runde Zelle mit Knospe und Gesicht."""
    if r < 2: return
    c.save(); c.translate(x, y + math.sin(t * 5 + ph) * r * .12); c.rotate(math.sin(t * 2.5 + ph) * .18); _lj(c)
    c.arc(r * .78, -r * .72, r * .46, 0, 2 * math.pi); fill_keep(c, _mix(col, WHITE, .25)); stroke(c, NAVY, max(4, r * .15))
    c.save(); c.scale(1, 1.14); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill_keep(c, col); stroke(c, NAVY, max(4, r * .16))
    c.arc(-r * .4, -r * .55, r * .16, 0, 2 * math.pi); fill(c, hexc(WHITE, .8))
    _face(c, 0, 0, r * .62, mood); c.restore()


def shampoo(c, x, y, s, t=0.0, ang=0.0, col=MINT):
    """Shampooflasche (markenlos) mit Gesicht."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); _lj(c)
    rrect(c, -36, -235, 72, 70, 14); fill_keep(c, WHITE); stroke(c, NAVY, 11); rrect(c, -105, -175, 210, 350, 56); fill_keep(c, col); stroke(c, NAVY, 13)
    rrect(c, -74, -60, 148, 150, 26); fill_keep(c, WHITE); stroke(c, NAVY, 8); _face(c, 0, 2, 46, "froh")
    c.move_to(-76, -120); c.line_to(-76, -95); stroke(c, hexc(WHITE, .8), 13); c.restore()


def foam(c, x, y, w, t=0.0, n=14, a=1.0):
    """Schaumhaube aus Blasen."""
    for k in range(n):
        q = k / max(1, n - 1) - .5; r = w * (.11 + .035 * math.sin(k * 2.1)) * (1 + .06 * math.sin(t * 4 + k))
        c.new_sub_path(); c.arc(x + w * q, y - w * .16 * math.cos(q * 3) + 10 * math.sin(k * 3), r, 0, 2 * math.pi); fill_keep(c, hexc(WHITE, a)); stroke(c, hexc(NAVY, a), 8)
    for k in range(n): q = k / max(1, n - 1) - .5; c.new_sub_path(); c.arc(x + w * q, y - w * .16 * math.cos(q * 3) + 12, w * .085, 0, 2 * math.pi); fill(c, hexc(WHITE, a))


def penguin(c, x, y, s, t=0.0, ph=0.0, mood="froh"):
    c.save(); c.translate(x, y); c.rotate(.07 * math.sin(t * 5 + ph)); c.scale(s, s); _lj(c)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 40, 128); c.scale(1.5, .7); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore(); fill_keep(c, ORA); stroke(c, NAVY, 9)
        c.save(); c.translate(sx * 92, 12); c.rotate(-sx * (.35 + .15 * math.sin(t * 8 + ph))); c.scale(.4, 1); c.arc(0, 0, 66, 0, 2 * math.pi); c.restore(); fill_keep(c, "#3A3470"); stroke(c, NAVY, 10)
    c.save(); c.scale(.8, 1.12); c.arc(0, 0, 118, 0, 2 * math.pi); c.restore(); fill_keep(c, "#3A3470"); stroke(c, NAVY, 12)
    c.save(); c.translate(0, 26); c.scale(.72, 1); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); fill(c, WHITE)
    c.save(); c.translate(0, -52); c.scale(1.25, .9); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore(); fill(c, WHITE)
    _face(c, 0, -58, 44, "neutral" if mood == "froh" else mood); c.move_to(-17, -40); c.line_to(17, -40); c.line_to(0, -14); c.close_path(); fill_keep(c, ORA); stroke(c, NAVY, 7); c.restore()


# ---------- 021 Oktopus ----------
OCTO = "#FF7A3D"; OCTO_L = "#FFD0B0"

def _octo_curve(x, y, a0, L, curl, t, ph, amp=.35, n=26):
    pts = [(x, y)]; st = L / n
    for i in range(1, n + 1):
        u = i / n; a = a0 + curl * u ** 1.6 + amp * u * math.sin(t * 2.6 - u * 4 + ph); x += st * math.cos(a); y += st * math.sin(a); pts.append((x, y))
    return pts

def _suckers(c, pts, r0, r1, side=1):
    n = len(pts)
    for i in range(2, n - 2, 3):
        r = r0 + (r1 - r0) * i / n; dx, dy = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]; d = math.hypot(dx, dy) or 1
        c.new_sub_path(); c.arc(pts[i][0] - side * dy / d * r * .45, pts[i][1] + side * dx / d * r * .45, max(2.5, r * .34), 0, 2 * math.pi); fill(c, OCTO_L)

# Arme 0–3 links (außen → innen), 4–7 rechts (innen → außen)
_OARM = [(-92, 70, 168, 330, 1.7), (-70, 92, 142, 340, 1.5), (-44, 106, 116, 320, 1.2), (-16, 112, 98, 300, .8),
         (16, 112, 82, 300, -.8), (44, 106, 64, 320, -1.2), (70, 92, 38, 340, -1.5), (92, 70, 12, 330, -1.7)]

def octopus(c, x, y, s, t=0.0, mood="froh", look=(0, 0), cut=None, fork=None, col=OCTO, knob=0.0, highlight=None, glow=0.0):
    """Comic-Oktopus, Ursprung = Kopfmitte. cut = {Arm: Anteil 0..1 der Armlänge}, knob = Knubbel am Stumpf,
    fork = Arm-Index, der sich gabelt (Neun-Arm-Tier), highlight = {Arm: Farbe}, glow = Nerven in den Armen leuchten."""
    cut = cut or {}; highlight = highlight or {}
    c.save(); c.translate(x, y + math.sin(t * 2.2) * 8 * s); c.scale(s, s); _lj(c)
    for k in (3, 4, 2, 5, 1, 6, 0, 7):
        ax, ay, a, L, curl = _OARM[k]; side = 1 if k < 4 else -1; f = cut.get(k, 1.0); pts = _octo_curve(ax, ay, math.radians(a), L, curl, t, k * .9)
        cc = highlight.get(k, col); m = max(2, int(len(pts) * f)); r1 = 34 + (8 - 34) * f
        if fork == k:
            i = 11; q = pts[i]; p2 = _octo_curve(q[0], q[1], math.radians(a) + (.9 if side > 0 else -.9), L * .72, -curl * .25, t, k + 2); _tube(c, p2, 21, 8, highlight.get("fork", cc)); _suckers(c, p2, 21, 8, side)
        _tube(c, pts[:m], 34, r1, cc); _suckers(c, pts[:m], 34, r1, side)
        if f < .98 and knob > 0: e = pts[m - 1]; c.arc(e[0], e[1], r1 * (1.0 + .35 * knob), 0, 2 * math.pi); fill_keep(c, "#FF9EB8"); stroke(c, NAVY, 9)
        if glow > 0:
            for i in range(1, m, 3): c.new_sub_path(); c.arc(pts[i][0], pts[i][1], 9 + 5 * math.sin(t * 9 - i * .8 + k), 0, 2 * math.pi); fill(c, hexc("#FFF27A", glow))
    c.new_path(); c.move_to(-118, 70); c.curve_to(-120, 20, -160, -30, -150, -110); c.curve_to(-135, -250, 135, -250, 150, -110); c.curve_to(160, -30, 120, 20, 118, 70); c.curve_to(90, 140, -90, 140, -118, 70); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 13)
    for px, py, r in ((-80, -150, 17), (-45, -182, 11), (92, -140, 14)): c.arc(px, py, r, 0, 2 * math.pi); fill(c, hexc(WHITE, .38))
    _face(c, 0, -18, 86, mood, look)
    for sx in (-1, 1): c.save(); c.translate(sx * 92, 30); c.scale(1.3, 1); c.arc(0, 0, 14, 0, 2 * math.pi); c.restore(); fill(c, hexc(RED, .45))
    c.restore()


def octo_arm(c, x, y, s, t=0.0, ang=0.0, L=520, speed=1.0, face=None, col=OCTO, amp=.9, glow=0.0, curl=.6):
    """Einzelner Arm, zappelt allein weiter. Ursprung = dickes Ende."""
    c.save(); c.translate(x, y); c.scale(s, s); _lj(c); pts = _octo_curve(0, 0, ang, L, curl * math.sin(t * 1.7 * speed), t * 2.2 * speed, 0, amp, 34)
    _tube(c, pts, 46, 9, col, 12); _suckers(c, pts, 46, 9)
    c.arc(0, 0, 38, 0, 2 * math.pi); fill(c, "#FF9EB8")
    if glow > 0:
        for i in range(2, len(pts), 3): c.new_sub_path(); c.arc(*pts[i], 10 + 5 * math.sin(t * 9 - i * .7), 0, 2 * math.pi); fill(c, hexc("#FFF27A", glow))
    if face: p = pts[5]; _face(c, p[0], p[1] - 4, 36, face)
    c.restore()


def tank(c, x, y, w, h, t=0.0):
    """Labor-Wasserbecken (x,y = oben links)."""
    c.save(); _lj(c); rrect(c, x, y, w, h, 26); fill(c, hexc("#BDE8FF", .85)); c.rectangle(x + 8, y + 70, w - 16, h - 78); fill(c, hexc("#5CC3FF", .85))
    c.move_to(x, y); c.line_to(x, y + h - 26); c.arc_negative(x + 26, y + h - 26, 26, math.pi, math.pi / 2); c.line_to(x + w - 26, y + h); c.arc_negative(x + w - 26, y + h - 26, 26, math.pi / 2, 0); c.line_to(x + w, y); stroke(c, NAVY, 16)
    c.move_to(x + 40, y + 110); c.line_to(x + 40, y + h * .5); stroke(c, hexc(WHITE, .8), 14); c.restore()
