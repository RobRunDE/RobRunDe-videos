import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"BLITZ", "AUTO", "DREISSIGTAUSEND", "DREIßIGTAUSEND", "GRAD", "RIESENKNALL", "GUMMIREIFEN", "FALSCH", "GUMMI",
        "BLECH", "KAROSSERIE", "METALL", "KÄFIG", "FARADAYSCHER", "AUSSEN", "AUßEN", "METALLHAUT", "BODEN", "FOLGEN",
        "REIFEN", "HITZE", "ELEKTRONIK", "SCHRECK", "BLENDEN", "ANHALTEN", "FENSTER", "BLEIBEN", "ACHTUNG", "CABRIO",
        "STOFFDACH", "MOTORRAD", "HARMLOS", "TESTEN", "KOMMENTARE"}
HOOK_COL = LILA


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stage(c, frac, label):
    progress_bar(c, frac, y=1640, col=LILA)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


def flash(c, a):
    if a <= 0.01: return
    c.rectangle(0, 0, W, H); fill(c, hexc(WHITE, clamp(a) * .85))


def big_x(c, x, y, r, p):
    if p <= 0: return
    for col, w in ((NAVY, 34), (RED, 18)):
        for (a, b) in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
            c.move_to(x + a[0] * r * p, y + a[1] * r * p); c.line_to(x + b[0] * r * p, y + b[1] * r * p)
        stroke(c, col, w)


def check_item(c, s, x, y, sc, col=GRN):
    if sc <= 0.01: return
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.arc(-330, 0, 38, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 8)
    c.move_to(-350, 0); c.line_to(-335, 16); c.line_to(-308, -16); stroke(c, WHITE, 10)
    ctext(c, s, -270, 0, 56, WHITE, align="l", comic=True)
    c.restore()


def window_wenni(c, cx, cy, s, t, mood="neugierig", look=(0, 0)):
    """Wenni im vorderen Seitenfenster eines Autos bei (cx, cy) mit Skalierung s."""
    wenni(c, cx - 45 * s, cy - 125 * s, 0.2 * s, t, mood=mood, look=look)


# ---------- Szenen ----------
def hook(c, u, d, t):
    storm_cloud(c, 220, 620, .55, t); storm_cloud(c, 880, 600, .45, t + 2)
    rain(c, t, y0=560, y1=1330, n=26, a=.45)
    tb = rel("blitz", "hook", 1.5); tg = rel("dreißigtausend", "hook", 5.8); tk = rel("riesenknall", "hook", 7.7); td = rel("du", "hook", 9.2)
    strike = bump(u, tk - .15, tk, tk + .5)
    hit = u > tk - .15
    road(c, 1170, t, speed=0 if hit else 1)
    car(c, W / 2, 1030, 0.95, t, face="schock" if hit else "froh", look=(0, -1), glow=strike, drive=0 if hit else 1)
    window_wenni(c, W / 2, 1030, 0.95, t, mood="schock" if hit else "neugierig", look=(0, -1))
    lightning(c, 520, 560, 520, 860, a=strike, seed=3, w=1.2)
    hook_card(c, ["WAS WENN EIN", "BLITZ", "IN DEIN AUTO KNALLT?"], u, HOOK_COL, y=330, keyline=1)
    tag(c, "~30.000 °C", 250, 760, pop(u, tg - .3), RED, size=60, ang=-6)
    big_number(c, "KRAWUMM!", 800, 760, 96, SUN, scale=pop(u, tk - .1), ang=7)
    if u > td - .4:
        tag(c, "UND DU?", W / 2, 1270, pop(u, td - .4), NAVY, size=56, ang=-3)
    flash(c, strike * .9)


def mythos(c, u, d, t):
    tf = rel("falsch", "mythos", 3.9); tg = rel("gummi", "mythos", 4.8)
    tire(c, W / 2, 780, 230, t, spin=.2)
    tag(c, "GUMMIREIFEN RETTEN MICH?", W / 2, 330, pop(u, 0.4), BLUE, size=54, ang=-3)
    wenni(c, 190, 1130, 0.5, t, mood="denkt" if u < tf - .2 else "schock", look=(1, -1))
    big_x(c, W / 2, 780, 210, ease_out(prog(u, tf - .2, .35)))
    big_number(c, "FALSCH!", 800, 520, 110, RED, scale=pop(u, tf - .2), ang=8)
    tag(c, "GUMMI SCHÜTZT NICHT", 640, 1200, pop(u, tg - .2), NAVY, size=52, ang=2)
    stage(c, 0.12 * prog(u, 0, d), "MYTHOS")


def kaefig(c, u, d, t):
    tb = rel("blech", "kaefig", 1.3); tk = rel("käfig", "kaefig", 4.1); tf = rel("faradayscher", "kaefig", 5.0)
    car(c, W / 2, 860, 1.1, t, col=BLUE, face="froh")
    window_wenni(c, W / 2, 860, 1.1, t, mood="froh")
    cage = ease_out(prog(u, tk - .4, .8))
    if cage > 0:
        c.save(); c.rectangle(W / 2 - 380, 640, 760 * cage, 360); c.clip()
        for k in range(9):
            x = W / 2 - 360 + k * 90
            c.move_to(x, 650); c.line_to(x, 990); stroke(c, hexc(NAVY, .9), 12); c.move_to(x, 650); c.line_to(x, 990); stroke(c, hexc(SUN, .95), 6)
        for k in range(4):
            y = 660 + k * 105
            c.move_to(W / 2 - 370, y); c.line_to(W / 2 + 380, y); stroke(c, hexc(NAVY, .9), 12); c.move_to(W / 2 - 370, y); c.line_to(W / 2 + 380, y); stroke(c, hexc(SUN, .95), 6)
        c.restore()
    tag(c, "DAS BLECH RETTET DICH", W / 2, 330, pop(u, tb - .3), GRN, size=56, ang=-3)
    tag(c, "METALL = KÄFIG", 300, 480, pop(u, tk - .3), NAVY, size=50, ang=-5)
    tag(c, "FARADAYSCHER KÄFIG", W / 2, 1200, pop(u, tf - .3), SUN, fg=NAVY, size=58, ang=2)
    stage(c, 0.12 + 0.15 * prog(u, 0, d), "DER SCHUTZ")


def strom(c, u, d, t):
    tb = rel("blitz", "strom", .3); ta = rel("außen", "strom", 1.4); tv = rel("vorbei", "strom", 3.3); tbo = rel("boden", "strom", 4.4)
    storm_cloud(c, W / 2, 300, .8, t)
    road(c, 1160, t)
    strike = 1.0 if u > tb - .1 else 0.0
    gl = ease_out(prog(u, ta - .3, .6))
    car(c, W / 2, 970, 1.0, t, col=BLUE, face="froh", glow=gl)
    window_wenni(c, W / 2, 970, 1.0, t, mood="froh", look=(0, -1))
    lightning(c, 560, 380, 580, 780, a=strike * (0.7 + .3 * math.sin(t * 30)), seed=7, w=1.1)
    if u > tbo - .5:
        g = ease_out(prog(u, tbo - .5, .5))
        for k, xx in enumerate((W / 2 - 190, W / 2 + 200)):
            lightning(c, xx, 1080, xx + (k * 2 - 1) * 60, 1080 + 90 * g, a=g, seed=11 + k, w=.6)
    tag(c, "AUSSEN HERUM", 260, 600, pop(u, ta - .3), SUN, fg=NAVY, size=52, ang=-5)
    tag(c, "AN DIR VORBEI", 830, 560, pop(u, tv - .3), GRN, size=50, ang=5)
    tag(c, "AB IN DEN BODEN", W / 2, 1270, pop(u, tbo - .3), RED, size=50, ang=-2)
    stage(c, 0.27 + 0.15 * prog(u, 0, d), "DER STROMWEG")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    storm_cloud(c, 200, 1080, .5, t); storm_cloud(c, 880, 1120, .45, t + 1)
    c.save(); c.translate(W / 2, 560); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, 390, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 390, 18, 0.82, t * 0.3); fill_keep(c, LILA); stroke(c, NAVY, 12)
    ctext(c, "ABER GANZ OHNE", 0, -70, 66, WHITE, comic=True)
    ctext(c, "FOLGEN …", 0, 20, 90, SUN, comic=True)
    ctext(c, "BLEIBT DAS NICHT", 0, 105, 56, WHITE, comic=True)
    c.restore()
    wenni(c, W / 2, 1150, 0.6, t, mood="denkt", look=(0, -1))


def schaden(c, u, d, t):
    tr = rel("reifen", "schaden", .2); th = rel("hitze", "schaden", 1.0); te = rel("elektronik", "schaden", 2.2); tm = rel("manchmal", "schaden", 3.8)
    tire(c, 280, 650, 150, t, dmg=ease_out(prog(u, th - .2, .5)))
    if u > th:
        for k in range(4):
            ph = (t * .7 + k / 4) % 1
            c.arc(280 + math.sin(k * 2 + t) * 40, 480 - ph * 160, 30 + ph * 30, 0, 2 * math.pi); fill(c, hexc("#8C88B0", .6 * (1 - ph)))
    tag(c, "REIFEN KAPUTT", 280, 870, pop(u, th - .3), ORA, size=50, ang=-4)
    a = pop(u, te - .3)
    if a > .01:
        c.save(); c.translate(800, 640); c.scale(a, a)
        panel(c, -170, -120, 340, 240, NAVY, r=26, ow=10, dy=12)
        flick = 1 if math.sin(t * 25) > .3 else .25
        for k in range(3):
            c.arc(-90 + k * 90, -20, 34, 0, 2 * math.pi); fill_keep(c, hexc(RED if k == 1 else SUN, flick if k == 1 else .3)); stroke(c, WHITE, 5)
        ctext(c, "ERROR", 0, 70, 50, RED, out=None, comic=True, drop=False)
        c.restore()
        bolt_icon(c, 960, 500, .5, ang=.3)
    tag(c, "ELEKTRONIK AUS", 790, 870, pop(u, te), RED, size=50, ang=3)
    if u > tm - .4:
        car(c, W / 2, 1120, .55, t, col=CAR, face="schock", bounce=False)
        tag(c, "SPRINGT NICHT AN", W / 2, 960, pop(u, tm), NAVY, size=46, ang=-2)
    stage(c, 0.42 + 0.15 * prog(u, 0, d), "FÜRS AUTO")


def schreck(c, u, d, t):
    ts = rel("schreck", "schreck", 1.8); tb = rel("blenden", "schreck", 3.6); tda = rel("darum", "schreck", 4.3)
    ta = rel("anhalten", "schreck", 6.0); tf = rel("fenster", "schreck", 6.7); tbl = rel("bleiben", "schreck", 8.0); tm = rel("metall", "schreck", 9.0)
    if u < tda - .2:
        wenni(c, W / 2, 820, 1.05, t, mood="schock", look=(0, -1))
        tag(c, "GRÖSSTES RISIKO:", W / 2, 300, pop(u, 0.1), NAVY, size=54, ang=-3)
        big_number(c, "DER SCHRECK!", W / 2, 430, 100, SUN, scale=pop(u, ts - .3), ang=3)
        tag(c, "BLENDUNG!", 820, 1180, pop(u, tb - .3), RED, size=60, ang=4)
        flash(c, bump(u, tb - .3, tb - .2, tb + .3) * .8)
    else:
        a = pop(u, tda - .2)
        c.save(); c.translate(W / 2, 760); c.scale(s_(a), s_(a))
        panel(c, -460, -440, 920, 880, BLUE, r=40, ow=12, dy=16)
        ctext(c, "BEI HEFTIGEM GEWITTER:", 0, -360, 58, SUN, comic=True)
        c.restore()
        for k, (s, tt) in enumerate((("ANHALTEN", ta), ("FENSTER ZU", tf), ("IM AUTO BLEIBEN", tbl), ("KEIN METALL ANFASSEN", tm))):
            check_item(c, s, W / 2 + 40, 560 + k * 165, pop(u, tt - .3))
    stage(c, 0.57 + 0.18 * prog(u, 0, d), "FÜR DICH")


def cabrio(c, u, d, t):
    tc = rel("cabrio", "cabrio", 1.3); tm = rel("motorrad", "cabrio", 4.1); tn = rel("nicht", "cabrio", 5.0)
    tag(c, "ACHTUNG!", W / 2, 300, pop(u, 0.1), RED, size=66, ang=-3)
    a = pop(u, tc - .4)
    if a > .01:
        c.save(); c.translate(W / 2, 620); c.scale(a, a); c.translate(-W / 2, -620)
        car(c, W / 2, 620, .75, t, col=MINT, cabrio=True, face="schock")
        c.restore()
        tag(c, "STOFFDACH OHNE METALLBÜGEL", W / 2, 800, pop(u, tc), NAVY, size=44, ang=2)
    b = pop(u, tm - .4)
    if b > .01:
        c.save(); c.translate(W / 2, 1080); c.scale(b, b); c.translate(-W / 2, -1080)
        motorbike(c, W / 2, 1060, .9, t)
        c.restore()
    if u > tn - .3:
        big_x(c, W / 2, 600, 200, ease_out(prog(u, tn - .3, .3)))
        big_x(c, W / 2, 1050, 170, ease_out(prog(u, tn - .15, .3)))
        tag(c, "KEIN SCHUTZ!", 840, 1250, pop(u, tn), RED, size=54, ang=4)
    stage(c, 0.75 + 0.15 * prog(u, 0, d), "OHNE BLECH")


def urteil(c, u, d, t):
    th = rel("harmlos", "urteil", 1.6); tz = rel("zumindest", "urteil", 2.4)
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0.0), NAVY, size=60, ang=-3)
    verdict(c, "HARMLOS", W / 2, 520, u, th - .1)
    tag(c, "ZUMINDEST FÜR DICH", W / 2, 840, pop(u, tz - .3), NAVY, size=54, ang=-2)
    car(c, 620, 1120, .6, t, col=BLUE, face="froh")
    window_wenni(c, 620, 1120, .6, t, mood="froh")
    wenni(c, 180, 1130, 0.42, t, mood="stolz", look=(1, 0))
    stage(c, 0.9 + 0.1 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 470); c.scale(s, s)
    bubble_path(c, -470 + 10, -190 + 16, 940, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -470, -190, 940, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "WAS SOLL ICH ALS", 0, -70, 64, NAVY, out=None, drop=False)
    ctext(c, "NÄCHSTES TESTEN?", 0, 20, 70, HOOK_COL, out=NAVY, ow=7, drop=False)
    ctext(c, "SCHREIB'S IN DIE KOMMENTARE!", 0, 105, 44, RED, out=None, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    comment_icon(c, 780, 1020, 1.3, t)


FN = {"hook": (hook, BG_RED), "mythos": (mythos, BG_BLUE), "kaefig": (kaefig, BG_MINT), "strom": (strom, BG_NAVY),
      "loop": (loop, BG_LILA), "schaden": (schaden, BG_SUN), "schreck": (schreck, BG_RED), "cabrio": (cabrio, BG_LILA),
      "urteil": (urteil, BG_BLUE), "cta": (cta, BG_RED)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("riesenknall", "hook", 7.7) - .15, "zap"), (A("riesenknall", "hook", 7.7), "impact"),
           (A("falsch", "mythos", 3.9) - .2, "buzzer_falsch"), (A("faradayscher", "kaefig", 5.0) - .2, "ding_richtig"),
           (A("blitz", "strom", .3) - .1, "zap"), (TM.st["loop"][0] + .05, "heartbeat"),
           (A("hitze", "schaden", 1.0) - .2, "scratch"), (A("blenden", "schreck", 3.6) - .3, "camera"),
           (A("nicht", "cabrio", 5.0) - .3, "fail_trombone"),
           (A("harmlos", "urteil", 1.6), "stempel"), (A("testen", "cta", 1.2), "notification")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "--stills":
        for s in TM.segs:
            a, b = TM.st[s["scene"]]; fn, bg = FN[s["scene"]]
            for k, f in enumerate((0.35, 0.85)):
                tt = a + (b - a) * f
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
                background(c, bg, tt); c.save(); fn(c, tt - a, b - a, tt); c.restore(); captions(c, WORDS, tt, KEYS)
                surf.write_to_png(os.path.join(out, f"{s['scene']}_{k}.png"))
    else:
        raise SystemExit(render(TM.scene_list(FN), WORDS, KEYS, END, out, xfade=0.2))
