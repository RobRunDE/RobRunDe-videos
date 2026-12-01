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
