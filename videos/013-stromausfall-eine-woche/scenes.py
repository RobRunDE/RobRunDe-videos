import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"WOCHE", "STROM", "REGION", "SOFORT", "LICHT", "HEIZUNG", "KÜHLSCHRANK", "GEFRIERTRUHE", "HANDYNETZ", "ÜBERLASTET",
        "STUNDEN", "FESTNETZ", "GELDAUTOMATEN", "BARGELD", "ERNST", "PUMPEN", "WASSERVERSORGUNG", "WASSER", "KLOSPÜLUNG",
        "ÜBERALL", "TANKSTELLEN", "SPRIT", "BUNDESTAG", "KATASTROPHE", "NACHRICHT", "ZWÖLF", "MINUTEN", "ESSEN",
        "TASCHENLAMPE", "BATTERIERADIO", "GEFÄHRLICH", "UNWAHRSCHEINLICH", "SPEICHER", "ERNSTFALL"}
HOOK_COL = ORA


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stage(c, frac, label):
    progress_bar(c, frac, y=1640, col=ORA)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


def dark(c, a):
    if a <= 0.01: return
    c.rectangle(0, 0, W, H); fill(c, hexc(NAVY, clamp(a) * .55))


def big_x(c, x, y, r, p):
    if p <= 0: return
    for col, w in ((NAVY, 30), (RED, 16)):
        for (a, b) in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
            c.move_to(x + a[0] * r * p, y + a[1] * r * p); c.line_to(x + b[0] * r * p, y + b[1] * r * p)
        stroke(c, col, w)


def bookmark(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y + math.sin(t * 3) * 6); c.scale(s, s)
    c.new_path(); c.move_to(-70, -110); c.line_to(70, -110); c.line_to(70, 110); c.line_to(0, 60); c.line_to(-70, 110); c.close_path()
    fill_keep(c, SUN); stroke(c, NAVY, 10)
    c.restore()


def report(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.rotate(math.radians(-4)); c.scale(s, s)
    panel(c, -200, -260, 400, 520, WHITE, r=18, ow=10, dy=12)
    ctext(c, "BERICHT", 0, -200, 54, NAVY, out=None, comic=True, drop=False)
    for k in range(7):
        rrect(c, -150, -130 + k * 50, 300 - (k % 3) * 60, 18, 9); fill(c, hexc(NAVY, .25))
    c.restore()


# ---------- Szenen ----------
def hook(c, u, d, t):
    ta = rel("ausfällt", "hook", 2.9); tr = rel("region", "hook", 6.0)
    off = 1 - ease_out(prog(u, ta, .4))
    flick = off if off < .99 and off > .01 else off
    if u > ta and u < ta + .4: flick = 1.0 if math.sin(t * 40) > 0 else 0.0
    dark(c, 1 - flick)
    nb = pop(u, tr - .6)
    house(c, W / 2, 1030, 1.05, t, lit=flick)
    if nb > .01:
        house(c, 160, 1090, .7 * nb, t, lit=0, col="#7FC8FF")
        house(c, 920, 1090, .7 * nb, t, lit=0, col="#C6F27A")
    wenni(c, 870, 700, 0.45, t, mood="schock" if u > ta else "neugierig", look=(-1, 1))
    hook_card(c, ["WAS WENN EINE", "WOCHE LANG", "DER STROM AUSFÄLLT?"], u, HOOK_COL, y=330, keyline=1)
    tag(c, "7 TAGE", 220, 690, pop(u, rel("woche", "hook", 1.8) - .2), RED, size=64, ang=-6)
    if u > tr - .3: tag(c, "GANZE REGION!", W / 2, 1275, pop(u, tr - .3), NAVY, size=56, ang=-2)


def sofort(c, u, d, t):
    tl = rel("licht", "sofort", 1.6); th = rel("heizung", "sofort", 2.5); tk = rel("kühlschrank", "sofort", 3.5)
    tag(c, "SOFORT", W / 2, 300, pop(u, 0.0), RED, size=70, ang=-3)
    on = 1 - ease_out(prog(u, tl + .2, .3))
    bulb(c, 230, 620, .95, t, on=on, face="schock" if on < .5 else "froh")
    tag(c, "LICHT AUS", 230, 880, pop(u, tl), NAVY, size=46, ang=-4)
    thermometer(c, 560, 700, .9, level=.75 - .45 * ease_in_out(prog(u, th, 2.5)), col=BLUE)
    tag(c, "HEIZUNG AUS", 560, 930, pop(u, th), BLUE, size=46, ang=3)
    a = pop(u, tk - .3)
    if a > .01:
        c.save(); c.translate(870, 700); c.scale(a, a); fridge(c, 0, 0, .62, t, drip=ease_out(prog(u, tk + .3, 1.2)), face="eklig"); c.restore()
    tag(c, "TAUT AB", 870, 1150, pop(u, tk + .8), MINT, fg=NAVY, size=50, ang=-3)
    stage(c, 0.12 * prog(u, 0, d), "TAG 1")


def stunden(c, u, d, t):
    th = rel("handynetz", "stunden", .5); ts = rel("stunden", "stunden", 2.8); tf = rel("festnetz", "stunden", 3.7); tg = rel("geldautomaten", "stunden", 5.6)
    tag(c, "NACH EIN PAAR STUNDEN", W / 2, 300, pop(u, ts - .4), NAVY, size=54, ang=-3)
    cell_tower(c, 250, 700, 1.0, t, signal=1 - ease_out(prog(u, tf, .6)), overload=1 if u > th else 0)
    tag(c, "NETZ ÜBERLASTET", 250, 980, pop(u, th + .3), RED, size=46, ang=-4)
    if u > tf - .2:
        phone(c, 250, 1160, .55)
        tag(c, "FESTNETZ WEG", 470, 1180, pop(u, tf - .2), BLUE, size=42, ang=3)
    a = pop(u, tg - .4)
    if a > .01:
        c.save(); c.translate(790, 720); c.scale(a * .9, a * .9); atm(c, 0, 0, 1.0, t); c.restore()
        tag(c, "KEIN BARGELD", 790, 1020, pop(u, tg + .3), ORA, size=50, ang=3)
    stage(c, 0.12 + 0.15 * prog(u, 0, d), "STUNDEN SPÄTER")


def wasser(c, u, d, t):
    tp = rel("pumpen", "wasser", 2.6); tw = rel("wasser", "wasser", 4.6); tk = rel("klospülung", "wasser", 6.0)
    tag(c, "JETZT WIRD'S ERNST", W / 2, 300, pop(u, 0.1), RED, size=56, ang=-3)
    flow = 1 - ease_out(prog(u, tp + .2, .8))
    faucet(c, 470, 520, 1.1, t, flow=flow)
    tag(c, "PUMPEN STEHEN", 300, 720, pop(u, tp), NAVY, size=48, ang=-5)
    tag(c, "KEIN WASSER", 650, 1020, pop(u, tw - .2), BLUE, size=56, ang=3)
    a = pop(u, tk - .4)
    if a > .01:
        toilet(c, 220, 1140, .9 * a)
        big_x(c, 220, 1100, 110, ease_out(prog(u, tk, .3)))
        tag(c, "KEINE SPÜLUNG", 560, 1240, pop(u, tk + .1), RED, size=46, ang=-2)
    stage(c, 0.27 + 0.18 * prog(u, 0, d), "DAS WASSER")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    dark(c, .7)
    c.save(); c.translate(W / 2, 560); c.rotate(math.radians(3)); c.scale(s, s)
    burst(c, 10, 14, 390, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 390, 18, 0.82, t * 0.3); fill_keep(c, ORA); stroke(c, NAVY, 12)
    ctext(c, "UND DANN", 0, -60, 64, WHITE, comic=True)
    ctext(c, "MERKST DU ES", 0, 15, 70, WHITE, comic=True)
    ctext(c, "ÜBERALL …", 0, 100, 86, SUN, comic=True)
    c.restore()
    flashlight(c, 230, 1150, .6, t, on=1.0, ang=-.5)
    wenni(c, 760, 1150, 0.6, t, mood="denkt", look=(-1, -1))


def tanken(c, u, d, t):
    tt = rel("tankstellen", "tanken", .1); tb = rel("bericht", "tanken", 2.5); tn = rel("nationalen", "tanken", 6.8)
    if u < tb - .3:
        fuel_pump(c, W / 2, 760, 1.1, t, off=1.0)
        car(c, 300, 1150, .45, t, col=BLUE, face="schock", bounce=False)
        tag(c, "KEIN SPRIT", 760, 400, pop(u, tt + .5), RED, size=60, ang=5)
        tag(c, "TANKSTELLE AUS", W / 2, 1250, pop(u, tt + .9), NAVY, size=46, ang=-2)
    else:
        a = pop(u, tb - .3)
        c.save(); c.translate(W / 2, 760); c.scale(a, a); report(c, 0, 0, 1.15, t); c.restore()
        tag(c, "BERICHT FÜR DEN BUNDESTAG", W / 2, 330, pop(u, tb - .1), BLUE, size=50, ang=-3)
        b = pop(u, tn - .3)
        if b > .01:
            c.save(); c.translate(W / 2, 1180); c.rotate(math.radians(-6)); c.scale(b, b)
            panel(c, -440, -80, 880, 160, RED, r=20, ow=10, dy=10)
            ctext(c, "NAHE AN EINER", 0, -32, 46, WHITE, comic=True)
            ctext(c, "NATIONALEN KATASTROPHE", 0, 30, 56, SUN, comic=True)
            c.restore()
    stage(c, 0.45 + 0.2 * prog(u, 0, d), "DIE TAGE DANACH")


def beruhigung(c, u, d, t):
    tg = rel("gute", "beruhigung", .6); tz = rel("zwölf", "beruhigung", 3.9)
    tag(c, "DIE GUTE NACHRICHT", W / 2, 300, pop(u, tg - .3), GRN, size=60, ang=-3)
    frac = clamp((u - tz + .5) / 1.2) * (12 / 60)
    stopwatch(c, W / 2, 720, 230, frac, "12 MIN" if u > tz - .2 else "?", t, col=GRN)
    tag(c, "PRO JAHR IM SCHNITT", W / 2, 1040, pop(u, tz + .2), NAVY, size=52, ang=2)
    house(c, 900, 1170, .5, t, lit=1)
    wenni(c, 180, 1150, 0.5, t, mood="froh", look=(1, -1))
    stage(c, 0.65 + 0.12 * prog(u, 0, d), "IN DEUTSCHLAND")


def tipp(c, u, d, t):
    tw = rel("wasser", "tipp", 1.6); te = rel("essen", "tipp", 2.1); tl = rel("taschenlampe", "tipp", 3.5)
    tr = rel("batterieradio", "tipp", 4.3); tb = rel("bargeld", "tipp", 5.8)
    tag(c, "TROTZDEM CLEVER:", W / 2, 300, pop(u, 0.1), BLUE, size=60, ang=-3)
    a = pop(u, tw - .3)
    if a > .01: water_bottles(c, 250, 600, .9 * a)
    b = pop(u, te - .3)
    if b > .01:
        food_can(c, 700, 610, .9 * b, RED); food_can(c, 850, 620, .8 * b, GRN)
    tag(c, "VORRAT FÜR EIN PAAR TAGE", W / 2, 810, pop(u, te + .2), NAVY, size=46, ang=2)
    if u > tl - .3: flashlight(c, 200, 1040, .7 * pop(u, tl - .3), t, on=1, ang=-.15)
    r = pop(u, tr - .3)
    if r > .01: radio(c, 640, 1040, .7 * r, t)
    if u > tb - .3: big_number(c, "€", 940, 1050, 130, SUN, scale=pop(u, tb - .3), ang=8)
    stage(c, 0.77 + 0.15 * prog(u, 0, d), "DEIN TIPP")


def urteil(c, u, d, t):
    tg = rel("gefährlich", "urteil", 1.3); tu = rel("unwahrscheinlich", "urteil", 2.6)
    if u < tg - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0.0), NAVY, size=60, ang=-3)
    verdict(c, "GEFÄHRLICH", W / 2, 520, u, tg - .1)
    tag(c, "ABER SEHR UNWAHRSCHEINLICH", W / 2, 860, pop(u, tu - .5), GRN, size=50, ang=2)
    bulb(c, 800, 1110, .6, t, on=.8, face="froh")
    wenni(c, 260, 1130, 0.5, t, mood="froh", look=(1, -1))
    stage(c, 0.92 + 0.08 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 470); c.scale(s, s)
    bubble_path(c, -470 + 10, -190 + 16, 940, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -470, -190, 940, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "SPEICHER DIR DAS", 0, -50, 70, NAVY, out=None, drop=False)
    ctext(c, "FÜR DEN ERNSTFALL!", 0, 50, 70, HOOK_COL, out=NAVY, ow=7, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    bookmark(c, 790, 1040, 1.3, t)


FN = {"hook": (hook, BG_MINT), "sofort": (sofort, BG_NAVY), "stunden": (stunden, BG_BLUE), "wasser": (wasser, BG_LILA),
      "loop": (loop, BG_NAVY), "tanken": (tanken, BG_SUN), "beruhigung": (beruhigung, BG_MINT), "tipp": (tipp, BG_BLUE),
      "urteil": (urteil, BG_RED), "cta": (cta, BG_MINT)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("ausfällt", "hook", 2.9), "zap"), (A("licht", "sofort", 1.6) + .2, "pop_1"),
           (A("handynetz", "stunden", .5) + .2, "phone_buzz"), (A("bargeld", "stunden", 6.3), "buzzer_falsch"),
           (A("klospülung", "wasser", 6.0), "splash"), (TM.st["loop"][0] + .05, "heartbeat"),
           (A("nationalen", "tanken", 6.8) - .3, "impact"), (A("zwölf", "beruhigung", 3.9) - .2, "ding_richtig"),
           (A("bargeld", "tipp", 5.8) - .2, "cash"), (A("gefährlich", "urteil", 1.3), "stempel"), (A("speicher", "cta", .1), "sparkle")]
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
