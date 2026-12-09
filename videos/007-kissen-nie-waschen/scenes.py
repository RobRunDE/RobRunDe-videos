import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"KISSEN", "NIE", "WÄSCHST", "NACHT", "GESICHT", "STUNDENLANG", "EKLIGE", "HAUTSCHUPPEN", "FESTMAHL",
        "HAUSSTAUBMILBEN", "KLEIN", "AUGE", "WARM", "FEUCHT", "BETT", "EKLIGSTE", "MILBEN", "KOT", "ALLERGENE",
        "ALLERGISCH", "NASE", "NIESATTACKEN", "AUGEN", "ASTHMA", "GERÜCHT", "DOPPELT", "SCHWER", "BELEG", "MYTHOS",
        "HARMLOS", "BEISSEN", "BEIßEN", "KRANKHEITEN", "TRICK", "BETTWÄSCHE", "SECHZIG", "GRAD", "JAHR",
        "UNANGENEHM", "ALLERGIKER", "AUSPROBIEREN", "TEIL", "WÄSCHT"}
HOOK_COL = LILA


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stage(c, frac, label):
    progress_bar(c, frac, y=1640, col=LILA)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN DU DEIN", "KISSEN NIE", "WÄSCHST?"], u, HOOK_COL, y=360, keyline=1)
    te = rel("eklige", "hook", 6.5)
    dirt = 0.15 + 0.6 * ease_in_out(prog(u, te - .8, 1.2))
    pillow(c, 600, 930, 1.05, t, dirt=dirt, face="eklig" if u > te - .3 else "froh", squish=math.sin(t * 3) * .5)
    wenni(c, 190, 1180, 0.5, t, mood="eklig" if u > te - .3 else "neugierig", look=(1, -0.5))
    tag(c, "JEDE NACHT", 300, 690, pop(u, rel("nacht", "hook", 3.5) - .3), BLUE, size=48, ang=-4)
    tag(c, "STUNDENLANG", 820, 690, pop(u, rel("stundenlang", "hook", 4.7) - .3), ORA, size=48, ang=4)
    tag(c, "ES WIRD EKLIG…", 800, 1200, pop(u, te - .3), SICK, fg=NAVY, size=50, ang=-3)


def futter(c, u, d, t):
    tf = rel("festmahl", "futter", 4.7)
    pillow(c, W / 2, 1020, 0.95, t, dirt=0.4, face="schock", look=(0, -1))
    skin_flakes(c, W / 2, 760, 300, t, n=16, a=prog(u, 0, .6))
    tag(c, "HAUTSCHUPPEN", W / 2, 330, pop(u, rel("hautschuppen", "futter", 2.6) - .3), SUN, fg=NAVY, size=64, ang=-3)
    a = pop(u, tf - .4)
    if a > .01:
        c.save(); c.translate(W / 2, 520); c.scale(a, a); c.rotate(math.radians(4))
        burst(c, 8, 10, 170, 14, 0.78, t * .4); fill(c, NAVY)
        burst(c, 0, 0, 170, 14, 0.78, t * .4); fill_keep(c, RED); stroke(c, NAVY, 10)
        ctext(c, "FESTMAHL!", 0, 0, 62, WHITE, comic=True)
        c.restore()
    stage(c, 0.25 * prog(u, 0, d), "STUFE 1: FUTTER")


def milben(c, u, d, t):
    tw_ = rel("warm", "milben", 6.9); tb = rel("bett", "milben", 9.5)
    if u < tw_ - .4:
        pillow(c, 420, 1050, 0.7, t, dirt=0.45, face=None)
        mx, my = 700, 700
        a = pop(u, 0.1)
        c.save(); c.arc(mx, my, 230 * s_(a), 0, 2 * math.pi); c.clip()
        c.arc(mx, my, 230, 0, 2 * math.pi); fill(c, "#FFF4D6")
        skin_flakes(c, mx, my, 200, t, n=10, a=1, seed=4, fall=.4)
        mite(c, mx - 60, my + 30, 0.95, t, mood="froh")
        mite(c, mx + 120, my - 110, 0.5, t, ph=2, flip=True)
        c.restore()
        if a > .01: c.save(); c.translate(mx, my); c.scale(a, a); magnifier(c, 0, 0, 230, ang=2.3); c.restore()
        tag(c, "HAUSSTAUBMILBEN!", W / 2, 300, pop(u, rel("hausstaubmilben", "milben", 1.5) - .3), RED, size=62, ang=-3)
        tag(c, "MIT BLOSSEM AUGE UNSICHTBAR", W / 2, 1230, pop(u, rel("auge", "milben", 4.9) - .4), NAVY, size=42, ang=2)
    else:
        bed(c, 560, 1080, 1.05, t)
        pillow(c, 290, 960, 0.45, t, dirt=0.5, face="schlaf")
        for k in range(3):
            mite(c, 470 + k * 160, 1010 + (k % 2) * 20, 0.33, t, ph=k * 1.7, mood="froh", flip=k == 1)
        thermometer(c, 860, 600, 0.9, level=0.55 + .2 * prog(u, tw_ - .3, .8))
        for k in range(3):
            tear_drop(c, 620 + k * 70, 520 + 30 * math.sin(t * 2 + k), 26, a=prog(u, tw_, .5))
        tag(c, "WARM + FEUCHT", 380, 420, pop(u, tw_ - .3), ORA, size=60, ang=-4)
        tag(c, "= DEIN BETT", 380, 560, pop(u, tb - .4), BLUE, size=56, ang=3)
    stage(c, 0.25 + 0.25 * prog(u, 0, d), "STUFE 2: MILBEN ZIEHEN EIN")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 600); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, 380, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 380, 18, 0.82, t * 0.3); fill_keep(c, SICK); stroke(c, NAVY, 12)
    ctext(c, "DAS EKLIGSTE", 0, -55, 80, NAVY, out=WHITE, ow=8, comic=True)
    ctext(c, "KOMMT JETZT…", 0, 50, 88, WHITE, comic=True)
    c.restore()
    wenni(c, W / 2, 1160, 0.95, t, mood="eklig", look=(0, -1))


def kot(c, u, d, t):
    tk = rel("kot", "kot", 1.0); ta = rel("allergene", "kot", 2.3)
    mite(c, 330, 700, 0.9, t, mood="froh")
    poop_pellets(c, 640, 760, 150, t, n=11, a=prog(u, tk - .3, .4))
    tag(c, "MILBEN-KOT", 640, 560, pop(u, tk - .3), "#7A5232", size=60, ang=4)
    tag(c, "ALLERGENE!", 330, 940, pop(u, ta - .3), RED, size=60, ang=-4)
    if u < ta + .3:
        wenni(c, 860, 1080, 0.55, t, mood="eklig", look=(-1, -.5))
    syms = (("VERSTOPFTE NASE", "nase", 230, 1060, BLUE), ("NIESEN!", "niesattacken", 820, 1000, ORA),
            ("JUCKENDE AUGEN", "augen", 250, 1210, LILA), ("ASTHMA", "asthma", 820, 1190, RED))
    for k, (s, w, x, y, col) in enumerate(syms):
        tag(c, s, x, y, pop(u, rel(w, "kot", 6 + k) - .35), col, size=44, ang=(-1) ** k * 3)
    stage(c, 0.5 + 0.25 * prog(u, 0, d), "STUFE 3: KOT & ALLERGENE")


def mythos(c, u, d, t):
    tdop = rel("doppelt", "mythos", 2.4); tm = rel("mythos", "mythos", 5.7); tbel = rel("beleg", "mythos", 4.8)
    shake = math.sin(t * 40) * 6 * bump(u, tdop - .2, tdop + .3, tdop + 1.2)
    fr = 0.3 + 0.6 * bump(u, tdop - .3, tdop + .4, tbel)
    scale_weight(c, W / 2 + shake, 1150, 1.3, frac=fr, label="WAAGE")
    pillow(c, W / 2, 930, 0.62, t, dirt=0.5, face="schock" if u < tbel else "froh", squish=bump(u, tdop - .3, tdop, tdop + .6))
    tag(c, "DOPPELT SO SCHWER?", W / 2, 320, pop(u, tdop - .4), ORA, size=60, ang=-3)
    tag(c, "KEIN BELEG", W / 2, 470, pop(u, tbel - .4), NAVY, size=56, ang=3)
    p = prog(u, tm - .2, .25)
    if p > 0:
        sc = 1.8 - .8 * ease_out(p)
        c.save(); c.translate(W / 2, 650); c.rotate(math.radians(-10)); c.scale(sc, sc)
        rrect(c, -230, -70, 460, 140, 20); fill_keep(c, hexc(WHITE, .9)); stroke(c, RED, 14)
        ctext(c, "MYTHOS!", 0, 0, 96, RED, out=None, comic=True, drop=False)
        c.restore()
    wenni(c, 170, 1240, 0.42, t, mood="denkt" if u < tm else "stolz", look=(1, -1))


def gut(c, u, d, t):
    th = rel("harmlos", "gut", 2.6); tbs = rel("beißen", "gut", 3.4); tk = rel("krankheiten", "gut", 4.6)
    mite(c, W / 2, 800, 1.5, t, mood="froh")
    tag(c, "GUTE NACHRICHT", W / 2, 300, pop(u, 0.1), GRN, size=62, ang=-3)
    tag(c, "MILBEN SELBST: HARMLOS", W / 2, 480, pop(u, th - .4), BLUE, size=50, ang=2)
    tag(c, "BEISSEN NICHT", 300, 1120, pop(u, tbs - .3), ORA, size=48, ang=-4)
    tag(c, "KEINE KRANKHEITEN", 760, 1210, pop(u, tk - .5), LILA, size=46, ang=3)
    wenni(c, 900, 1000, 0.42, t, mood="froh", look=(-1, 0))


def tipp(c, u, d, t):
    tg = rel("sechzig", "tipp", 2.8); tj = rel("kissen", "tipp", 4.1)
    washing_machine(c, 330, 880, 1.0, t, spin=1.0 if u > tg - .3 else .2, temp="60°")
    tag(c, "DER TRICK", W / 2, 280, pop(u, 0.05), GRN, size=64, ang=-3)
    tag(c, "BETTWÄSCHE OFT WECHSELN", W / 2, 430, pop(u, rel("bettwäsche", "tipp", 1.0) - .3), BLUE, size=44, ang=2)
    big_number(c, "60 °C", 800, 700, 130, SUN, scale=pop(u, tg - .3))
    a = pop(u, tj - .3)
    if a > .01:
        pillow(c, 790, 1000, 0.42 * a, t, dirt=0.0, face="froh")
        tag(c, "KISSEN: PAAR MAL IM JAHR", W / 2, 1240, a, ORA, size=42, ang=-2)
    wenni(c, 120, 1250, 0.35, t, mood="stolz", look=(1, -1))


def urteil(c, u, d, t):
    tu = rel("unangenehm", "urteil", 1.0)
    verdict(c, "UNANGENEHM", W / 2, 560, u, tu - .1)
    tag(c, "VOR ALLEM FÜR ALLERGIKER", W / 2, 960, pop(u, rel("allergiker", "urteil", 3.0) - .4), LILA, size=46, ang=3)
    pillow(c, 760, 1170, 0.5, t, dirt=0.6, face="eklig")
    wenni(c, 260, 1160, 0.55, t, mood="eklig", look=(1, 0))
    warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2, 1620, pop(u, rel("bitte", "urteil", 3.8) - .5), t)


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 480); c.scale(s, s)
    bubble_path(c, -460 + 10, -200 + 16, 920, 400, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -460, -200, 920, 400, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "TEIL DAS MIT", 0, -95, 72, NAVY, out=None, drop=False)
    ctext(c, "JEMANDEM, DER SEIN", 0, -5, 68, NAVY, out=None, drop=False)
    ctext(c, "KISSEN NIE WÄSCHT!", 0, 90, 80, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    pillow(c, 780, 1060, 0.55, t, dirt=0.7, face="schock")


FN = {"hook": (hook, BG_MINT), "futter": (futter, BG_BLUE), "milben": (milben, BG_LILA), "loop": (loop, BG_NAVY),
      "kot": (kot, BG_SUN), "mythos": (mythos, BG_MINT), "gut": (gut, BG_BLUE), "tipp": (tipp, BG_MINT),
      "urteil": (urteil, BG_RED), "cta": (cta, BG_SUN)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("eklige", "hook", 6.5) - .3, "pop_2"), (A("festmahl", "futter", 4.7) - .4, "impact"),
           (A("hausstaubmilben", "milben", 1.5) - .3, "sparkle"), (TM.st["loop"][0] + .05, "drumroll"),
           (A("kot", "kot", 1.0) - .3, "zap"), (A("niesattacken", "kot", 7) - .1, "sneeze"), (A("doppelt", "mythos", 2.4) - .3, "tick_tock"),
           (A("mythos", "mythos", 5.7) - .2, "stempel"), (A("sechzig", "tipp", 2.8) - .3, "level_up"),
           (A("unangenehm", "urteil", 1.0), "stempel"), (A("teil", "cta", .3), "notification")]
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
