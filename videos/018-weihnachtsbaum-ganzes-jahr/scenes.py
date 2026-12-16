import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"WEIHNACHTSBAUM", "JAHR", "BRENZLIG", "DURST", "ZWEI", "LITER", "WASSER", "GÄSTE", "FÜNFUNDZWANZIGTAUSEND", "INSEKTEN", "HARMLOS", "WENIGER",
        "VIER", "WOCHEN", "SCHLUSS", "TROCKNET", "NADELN", "VIERHUNDERTTAUSEND", "SCHLIMMSTE", "TROCKENER", "SIEBEN", "SEKUNDEN", "FLAMMEN", "MINUTE",
        "VERBRANNT", "GEGOSSENER", "AUS", "GIESSEN", "GIEßEN", "HEIZUNG", "RAUS", "TROCKEN", "GEFÄHRLICH", "NICHT", "AUSPROBIEREN", "OSTERN"}
HOOK_COL = BLUE
K = Kit(TM, HOOK_COL); rel = K.rel; stage = K.stage


def floor(c, y=1200, col="#E9A86B"):
    c.rectangle(-10, y, W + 20, 800); fill_keep(c, col); stroke(c, NAVY, 12)
    for k in range(7): c.move_to(k * 220 - 60, y); c.line_to(k * 220 - 200, y + 800)
    stroke(c, hexc(NAVY, .25), 7)


def hook(c, u, d, t):
    tj = rel("ganze", "hook"); ts = rel("spoiler", "hook"); tb = rel("brenzlig", "hook")
    floor(c, 1230)
    dry = ease_in_out(prog(u, tj - .3, 1.5))
    xmas_tree(c, 620, 1270, .74, t, dry=dry, face="froh" if u < ts else "schock", look=(-1, 0))
    if u > ts: needles(c, 620, 800, 380, 440, t, n=int(26 * prog(u, ts, .6)))
    wenni(c, 190, 1120, .58, t, mood="neugierig" if u < ts else "schock", look=(1, -.4))
    hook_card(c, ["WAS WENN DEIN", "WEIHNACHTSBAUM", "DAS GANZE JAHR STEHT?"], u, HOOK_COL, y=400, keyline=1)
    tag(c, "JANUAR … JULI … DEZEMBER", 330, 800, pop(u, tj - .2) * (1 if u < ts - .1 else 0), RED, size=40, ang=-5)
    tag(c, "BRENZLIG!", 270, 800, pop(u, tb - .2), RED, size=76, ang=-6)


def durst(c, u, d, t):
    tz = rel("zwei", "durst"); tl = rel("liter", "durst"); floor(c, 1190)
    xmas_tree(c, 400, 1230, .92, t, face="froh", water=.35 + .65 * prog(u, tl - .6, 1.2))
    q = s_(pop(u, rel("durst", "durst") - .3)); p = ease_in_out(prog(u, tl - .9, .5))
    c.save(); c.translate(870, 900); c.scale(q, q); watering_can(c, 0, 0, .68, t, pour=p); c.restore()
    if p > .6: tannin_drops(c, 675, 905, 1150, t)
    tag(c, "TAG 1", 190, 330, pop(u, .05), RED, size=74, ang=-5)
    big_number(c, "2 LITER AM TAG", 620, 360, 112, "#BFE6FF", scale=pop(u, tl - .4), ang=-3)
    stage(c, .12 * prog(u, 0, d), "DER BAUM HAT DURST")


def gaeste(c, u, d, t):
    tf = rel("fünfundzwanzigtausend", "gaeste"); th = rel("harmlos", "gaeste"); tk = rel("kurz", "gaeste"); floor(c, 1190)
    xmas_tree(c, W / 2, 1230, .92, t, face="schock" if u < th - .2 else "froh", look=(math.sin(t * 3), 0))
    n = 12
    for k in range(n):
        q = pop(u, .4 + k * (tf - .2) / n)
        if q <= .02: continue
        sx = -1 if k % 2 else 1; y = 560 + (k * 97) % 560; off = 250 + (k * 61) % 130
        x = W / 2 + sx * off; s = (.42 + .08 * (k % 3)) * q
        if k % 3 == 2: mite(c, x, y, s * 1.0, t, ph=k, mood="grins", flip=sx > 0)
        else: ant(c, x, y, s * 1.2, t, ph=k, flip=sx > 0, col=("#FF9F5A", MINT)[k % 2], mood="froh")
    big_number(c, "BIS ZU 25.000", W / 2, 350, 132, SUN, scale=pop(u, tf - .2), ang=-3)
    tag(c, "ES KRABBELT …", W / 2, 350, pop(u, .25) * (1 if u < tf - .3 else 0), LILA, size=70, ang=-3)
    tag(c, "ABER HARMLOS", W / 2, 1290, pop(u, th - .2), GRN, size=64, ang=2)
    stage(c, .12 + .16 * prog(u, 0, d), "BLINDE PASSAGIERE")


def wochen(c, u, d, t):
    tw_ = rel("weniger", "wochen"); tv = rel("vier", "wochen"); ts = rel("schluss", "wochen"); floor(c, 1190)
    dry = .55 * ease_in_out(prog(u, tw_ - .5, d - tw_))
    xmas_tree(c, 400, 1230, .92, t, dry=dry, face="neutral" if u < ts else "eklig", water=1 - .8 * prog(u, .3, d - .5))
    q = s_(pop(u, .1)); wk = 2 if u < tv - .3 else 4
    b = 1 + .14 * bump(u, tv - .3, tv - .1, tv + .3)
    c.save(); c.translate(850, 790); c.scale(q * b, q * b); calendar(c, 0, 0, .88, top="WOCHE", big=str(wk), sub="IM ZIMMER"); c.restore()
    tag(c, "ER TRINKT WENIGER", W / 2, 350, pop(u, tw_ - .5) * (1 if u < ts - .2 else 0), BLUE, size=68, ang=-3)
    big_number(c, "SCHLUSS!", W / 2, 360, 150, RED, scale=pop(u, ts - .1), ang=-4)
    stage(c, .28 + .14 * prog(u, 0, d), "WOCHE FÜR WOCHE")


def nadeln(c, u, d, t):
    tn = rel("nadeln", "nadeln"); tv = rel("vierhunderttausend", "nadeln"); floor(c, 1190)
    p = prog(u, tn - .3, d - tn)
    xmas_tree(c, W / 2, 1230, .92, t, dry=.55 + .45 * prog(u, 0, 1.2), bare=.72 * ease_in_out(p), deco=1.0, face="schock")
    needle_pile(c, W / 2, 1262, 760, 120 * ease_out(p))
    if u > tn - .4: needles(c, W / 2, 620, 500, 560, t, n=46)
    tag(c, "ES RIESELT …", W / 2, 350, pop(u, tn - .3) * (1 if u < tv - .3 else 0), ORA, size=74, ang=-3)
    big_number(c, "400.000 NADELN", W / 2, 350, 124, SUN, scale=pop(u, tv - .1), ang=-3)
    stage(c, .42 + .13 * prog(u, 0, d), "JETZT WIRD ER BRAUN")


def loop(c, u, d, t):
    boom(c, "ABER DAS IST", "NICHT DAS", "SCHLIMMSTE …", t, u, RED)
    for k, x in enumerate((230, 850)): flame(c, x, 1290, .8 * s_(pop(u, .3 + k * .2)), t, ph=k * 2, face="froh")
    wenni(c, W / 2, 1140, .55, t, mood="schock", look=(math.sin(t * 5), 0))


def feuer(c, u, d, t):
    ts = rel("sieben", "feuer"); tf = rel("flammen", "feuer"); tm = rel("minute", "feuer"); tv = rel("verbrannt", "feuer")
    c.rectangle(-10, 1190, W + 20, 800); fill_keep(c, "#8E8AA6"); stroke(c, NAVY, 12)
    f = prog(u, ts - .6, tf - ts + .9); b = ease_in_out(prog(u, tm - .6, 1.2))
    if f > 0: 
        for k, (x, y, s) in enumerate(((300, 1150, 1.5), (780, 1150, 1.5), (540, 1000, 2.0), (400, 800, 1.3), (690, 800, 1.3))):
            flame(c, x, y, s * ease_out(clamp(f * 1.8 - k * .15)) * (1 - .75 * b), t, ph=k * 1.4)
    xmas_tree(c, W / 2, 1230, .88, t, dry=1, bare=.95 * b, deco=1 - b, face="schock", water=0)
    if f > 0:
        for k, (x, y, s) in enumerate(((430, 1180, .9), (650, 1180, .9), (540, 1010, .7))):
            flame(c, x, y, s * ease_out(clamp(f * 1.8 - .4 - k * .2)) * (1 - .6 * b), t, ph=3 + k * 1.1)
    tag(c, "LABORTEST (USA)", W / 2, 330, pop(u, .15) * (1 if u < ts - .4 else 0), BLUE, size=62, ang=-3)
    q = pop(u, ts - .3)
    if q > .01 and u < tm - .4: big_number(c, "UNTER 7 SEKUNDEN", W / 2, 340, 118, SUN, scale=q, ang=-3)
    big_number(c, "NACH GUT 1 MINUTE: WEG", W / 2, 340, 96, SUN, scale=pop(u, tm - .3), ang=-3)
    tag(c, "BITTE NICHT AUSPROBIEREN!", W / 2, 1300, pop(u, .5), RED, size=48, ang=-1)
    stage(c, .57 + .17 * prog(u, 0, d), "TROCKENER BAUM + FLAMME")


def vergleich(c, u, d, t):
    ta = rel("aus", "vergleich"); tf = rel("flamme", "vergleich"); floor(c, 1190)
    xmas_tree(c, 400, 1230, .92, t, face="schock" if u < ta - .2 else "froh", look=(1, 0))
    k = 1 - ease_in_out(prog(u, tf - .1, ta - tf + .3)); flame(c, 770, 1180, 1.1 * k, t, face="froh" if u < tf else "schock")
    if k < .3:
        for i in range(4):
            ph = (t * .5 + i / 4) % 1; c.arc(770 + math.sin(i * 2 + t) * 26, 1120 - 260 * ph, 24 + 34 * ph, 0, 2 * math.pi); fill(c, hexc("#C9C3E0", .7 * (1 - ph)))
    tag(c, "GUT GEGOSSEN", W / 2, 340, pop(u, .25), GRN, size=78, ang=-3)
    big_number(c, "FLAMME AUS!", 740, 640, 96, WHITE, scale=pop(u, ta - .1), ang=4)
    stage(c, .74 + .08 * prog(u, 0, d), "FRISCHER BAUM + FLAMME")


def tipp(c, u, d, t):
    tg = rel("gießen", "tipp"); th = rel("heizung", "tipp"); tr = rel("raus", "tipp")
    rows = ((tg - .5, 480, "JEDEN TAG GIESSEN", BLUE), (th - .6, 780, "WEG VON DER HEIZUNG", ORA), (tr - .2, 1080, "TROCKEN? DANN RAUS!", RED))
    for i, (s0, y, txt, col) in enumerate(rows):
        q = pop(u, s0)
        if q <= .02: continue
        c.save(); c.translate(W / 2, y); c.scale(q, q); panel(c, -470, -125, 940, 250, WHITE, r=44)
        sz = fit_size(c, txt, 66, 560, True); ctext(c, txt, 150, 0, sz, col, comic=True)
        if i == 0: watering_can(c, -275, 10, .5, t, pour=.15)
        elif i == 1: radiator(c, -300, 48, .52, t)
        else: xmas_tree(c, -300, 100, .25, t, dry=1, deco=0, face="schock", water=0)
        c.restore()
    tag(c, "SO GEHT'S SICHER", W / 2, 300, pop(u, .05), GRN, size=66, ang=-3)
    stage(c, .82 + .11 * prog(u, 0, d), "SO BLEIBT ER FRISCH")


def urteil(c, u, d, t):
    th = rel("gefährlich", "urteil"); tb = rel("bitte", "urteil")
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), RED, size=60, ang=-3)
    verdict(c, "GEFÄHRLICH", W / 2, 540, u, th - .1)
    wenni(c, 280, 1080, .62, t, mood="schock", look=(1, 0)); xmas_tree(c, 790, 1230, .42, t, dry=1, face="schock", water=0); flame(c, 960, 1235, .5, t)
    tag(c, "BITTE NICHT AUSPROBIEREN!", W / 2, 1300, pop(u, tb - .1), RED, size=54, ang=-2)
    stage(c, .93 + .07 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    K.cta(c, u, t, "BAUM STEHT NOCH AN OSTERN?", "TEIL DAS!", "#WASWENN")
    wenni(c, 290, 1080, .88, t, mood="froh", wave=1.0); xmas_tree(c, 790, 1290, .66, t, dry=.8, face="froh", look=(-1, 0))


FN = {"hook": (hook, BG_SUN), "durst": (durst, BG_MINT), "gaeste": (gaeste, BG_LILA), "wochen": (wochen, BG_SUN), "nadeln": (nadeln, BG_BLUE),
      "loop": (loop, BG_NAVY), "feuer": (feuer, BG_NAVY), "vergleich": (vergleich, BG_LILA), "tipp": (tipp, BG_MINT), "urteil": (urteil, BG_BLUE), "cta": (cta, BG_RED)}


def sfx_events():
    A = K.at
    return TM.whooshes() + [(0.2, "sparkle"), (A("brenzlig", "hook") - .15, "impact"), (A("liter", "durst") - .6, "splash"), (A("fünfundzwanzigtausend", "gaeste") - .2, "crowd_gasp"),
        (A("harmlos", "gaeste") - .2, "ding_richtig"), (A("schluss", "wochen") - .1, "fail_trombone"), (A("nadeln", "nadeln") - .2, "rain"), (TM.st["loop"][0] + .05, "heartbeat"),
        (A("sieben", "feuer") - .5, "riser"), (A("flammen", "feuer") - .1, "impact"), (A("aus", "vergleich") - .1, "slide_whistle"), (A("raus", "tipp") - .1, "pop_2"),
        (A("gefährlich", "urteil"), "stempel"), (TM.st["cta"][0] + .3, "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
