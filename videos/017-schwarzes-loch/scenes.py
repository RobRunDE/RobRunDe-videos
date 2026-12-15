import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"SCHWARZES", "SCHWARZE", "LOCH", "LÖCHER", "NUDEL", "STAUBSAUGER", "SONNE", "ERDE", "KREISEN", "EISKALT", "DUNKEL", "NAH", "FÜSSEN", "FÜßEN",
        "STÄRKER", "KOPF", "LANG", "ZUSAMMENGEDRÜCKT", "SPAGHETTISIERUNG", "FREUNDE", "VERRÜCKTES", "LANGSAMER", "RAND", "EINZUFRIEREN",
        "EREIGNISHORIZONT", "NICHTS", "LICHT", "ZERREISSEN", "ZERREIßEN", "RIESIGEN", "NASA", "DREIZEHN", "SEKUNDEN", "PANIK",
        "SECHSHUNDERTFÜNFZIG", "LICHTJAHRE", "GEFÄHRLICH", "WEIT", "SPEICHER", "FALSCH"}
HOOK_COL = LILA
K = Kit(TM, HOOK_COL); rel = K.rel; stage = K.stage


def hook(c, u, d, t):
    tn = rel("nudel", "hook"); ts = rel("spoiler", "hook")
    starfield(c, t, a=.8)
    black_hole(c, W / 2, 1080, 165, t)
    st = ease_in_out(prog(u, tn - .5, .8)) * .55; p = prog(u, 0, tn)
    astro(c, 800 - 200 * p, 740 + 10 * math.sin(t * 2), .72 - .1 * p, t, stretch=st, mood="schock" if u > ts else "froh", ang=.45 + .12 * math.sin(t * 2), look=(-1, 1))
    hook_card(c, ["WAS WENN DU IN EIN", "SCHWARZES LOCH", "FÄLLST?"], u, HOOK_COL, y=400, keyline=1)
    wenni(c, 160, 1200, .42, t, mood="schock" if u > ts else "neugierig", look=(1, -1))
    tag(c, "SPOILER: NUDEL!", 330, 780, pop(u, tn - .4), RED, size=64, ang=-5)


def mythos(c, u, d, t):
    ts = rel("staubsauger", "mythos"); tso = rel("sonne", "mythos"); tl = rel("loch", "mythos"); te = rel("erde", "mythos"); tk = rel("eiskalt", "mythos")
    tp = rel("plötzlich", "mythos")
    if u < tso - .5:
        q = s_(pop(u, .05)); tag(c, "SCHWARZES LOCH =", W / 2, 360, pop(u, .25) * (1 if u < ts - .3 else 0), NAVY, size=66, ang=-3); c.save(); c.translate(460, 840); c.scale(q, q); vacuum_cleaner(c, 0, 0, 1.25, t); c.restore()
        big_x(c, 480, 800, 260, ease_out(prog(u, ts + .1, .35)))
        tag(c, "KEIN STAUBSAUGER!", W / 2, 360, pop(u, ts - .3), RED, size=76, ang=-3)
    else:
        sw = ease_in_out(prog(u, tp, .7)); starfield(c, t, a=.6)
        c.save(); c.translate(W / 2, 780); c.scale(1, .55); c.set_dash([26, 20]); c.new_sub_path(); c.arc(0, 0, 400, 0, 2 * math.pi); c.restore(); stroke(c, hexc(WHITE, .7), 7); c.set_dash([])
        a = t * 1.1; ex, ey = W / 2 + 400 * math.cos(a), 780 + 220 * math.sin(a); cold = prog(u, tk - .2, .6)
        def erd(): globe(c, ex, ey, 78, rot=t * .3, t=t, face="froh" if cold < .5 else "schock")
        if math.sin(a) < 0: erd()
        if sw < 1: sun(c, W / 2, 780, 130 * (1 - sw) + .1, t)
        if sw > 0: black_hole(c, W / 2, 780, 88 * sw, t)
        if math.sin(a) >= 0: erd()
        if cold > 0: c.rectangle(0, 0, W, H); fill(c, (.04, .05, .25, .42 * cold))
        tag(c, "GLEICH SCHWER WIE DIE SONNE", W / 2, 340, pop(u, tp), NAVY, size=54, ang=-3)
        tag(c, "ERDE KREIST EINFACH WEITER", W / 2, 1180, pop(u, te) * (1 if u < tk - .2 else 0), GRN, size=56, ang=2)
        big_number(c, "EISKALT + DUNKEL", W / 2, 1180, 92, "#BFE6FF", scale=pop(u, tk - .2), ang=-3)
    stage(c, .2 * prog(u, 0, d), "DER MYTHOS")


def nah(c, u, d, t):
    tf = rel("füßen", "nah"); tk = rel("kopf", "nah"); starfield(c, t, a=.6, y1=900)
    black_hole(c, W / 2, 1205, 92, t, tilt=-.08)
    st = .25 * ease_in_out(prog(u, tf, 2)); astro(c, W / 2, 540 + 30 * ease_out(prog(u, 0, 1)), 1.05, t, stretch=st, mood="schock", look=(0, 1))
    if u > tf - .3:
        g = 170 * ease_out(prog(u, tf - .3, .5))
        for x in (330, 750): arrow(c, x, 830, x, 830 + g, RED, 46)
        tag(c, "FÜSSE: STARKER ZUG", 250, 740, pop(u, tf - .3), RED, size=44, ang=-4)
    if u > tk - .5:
        for x in (340, 740): arrow(c, x, 470, x, 525, SUN, 16)
        tag(c, "KOPF: SCHWÄCHER", 815, 400, pop(u, tk - .5), BLUE, size=44, ang=4)
    tag(c, "FÜSSE VORAN …", W / 2, 320, pop(u, rel("füße", "nah") - .2) * (1 if u < tk - .6 else 0), NAVY, size=60, ang=-3)
    stage(c, .2 + .13 * prog(u, 0, d), "ZU NAH DRAN")


def nudel(c, u, d, t):
    tz = rel("zusammengedrückt", "nudel"); ts = rel("spaghettisierung", "nudel")
    st = .15 + .65 * ease_in_out(prog(u, 0, 1.6)); w = math.sin(t * 6) * 12
    astro(c, W / 2 + w, 600, .9, t, stretch=st, mood="schock", look=(0, 1))
    if u > tz - .3 and u < ts - .2:
        k = 14 * math.sin(t * 10)
        for y in (800, 1000): arrow(c, 190 + k, y, 340 + k, y, SUN, 30); arrow(c, 890 - k, y, 740 - k, y, SUN, 30)
    if u > ts - .3:
        for k, x in enumerate((150, 235, 845, 930)):
            for col, ww in ((NAVY, 36), (SUN, 20)):
                c.move_to(x, 560)
                for i in range(1, 40): c.line_to(x + math.sin(i * .5 + t * 5 + k) * 24, 560 + i * 18 * ease_out(prog(u, ts - .3, .6)))
                stroke(c, col, ww)
        big_number(c, "SPAGHETTISIERUNG", W / 2, 390, 124, SUN, scale=pop(u, ts - .2), ang=-3)
    else: tag(c, "LANG GEZOGEN …", W / 2, 350, pop(u, .2), RED, size=66, ang=-3)
    stage(c, .33 + .1 * prog(u, 0, d), "DU WIRST ZUR NUDEL")


def loop(c, u, d, t):
    boom(c, "UND DEINE FREUNDE", "SEHEN ETWAS", "VERRÜCKTES …", t, u, BLUE)
    for k, x in enumerate((270, 540, 810)): astro(c, x, 1130 + 12 * math.sin(t * 3 + k), .62, t, mood="schock", look=(0, -1), col=("#FFD9E3", WHITE, "#DDEBFF")[k])


def freunde(c, u, d, t):
    tl = rel("langsamer", "freunde"); te = rel("einzufrieren", "freunde"); starfield(c, t, a=.5)
    black_hole(c, 800, 740, 150, t)
    p = 1 - math.exp(-u * 1.1); fr = ease_out(prog(u, te - .2, .5)); tt = t if fr < .1 else 3.0
    x, y = 250 + 300 * p, 520 + 110 * p
    astro(c, x, y, .62, tt, mood="schock", ang=-.5, col=_hex(_mix("#FFFFFF", "#9FD8FF", fr)), look=(1, 0))
    if fr > 0:
        c.save(); c.translate(x + 25, y + 20); c.rotate(-.5); rrect(c, -105, -115, 210, 320, 30); fill_keep(c, hexc("#BFE6FF", .5 * fr)); stroke(c, hexc(WHITE, fr), 9); c.restore()
        for k in range(3): snowflake(c, x - 150 + k * 140, y - 150 + (k % 2) * 30, 34 * fr, t + k, col="#E6F6FF")
    for k, xx in enumerate((170, 340)): astro(c, xx, 1130, .55, t, mood="schock", look=(1, -1), col=("#FFD9E3", "#DDEBFF")[k])
    ctext(c, "DEINE FREUNDE", 660, 1200, 54, WHITE, comic=True)
    tag(c, "IMMER LANGSAMER …", W / 2, 330, pop(u, tl - .4) * (1 if u < te - .3 else 0), BLUE, size=64, ang=-3)
    big_number(c, "EINGEFROREN!", W / 2, 340, 125, "#BFE6FF", scale=pop(u, te - .2), ang=-3)
    stage(c, .50 + .12 * prog(u, 0, d), "VON AUSSEN GESEHEN")


def _hex(tup): return "#%02x%02x%02x" % tuple(int(255 * v) for v in tup[:3])


def rand(c, u, d, t):
    te = rel("ereignishorizont", "rand"); tn = rel("nichts", "rand"); tl = rel("licht", "rand"); starfield(c, t, a=.5)
    black_hole(c, W / 2, 800, 210, t)
    c.save(); c.set_dash([30, 20], -t * 60); c.new_sub_path(); c.arc(W / 2, 800, 285 + 6 * math.sin(t * 5), 0, 2 * math.pi); stroke(c, NAVY, 22); c.set_dash([30, 20], -t * 60)
    c.new_sub_path(); c.arc(W / 2, 800, 285 + 6 * math.sin(t * 5), 0, 2 * math.pi); stroke(c, RED, 12); c.restore()
    if u > tl - .6:
        for k in range(5):
            a = -2.6 + k * .55; p = ease_out(prog(u, tl - .6, .6)); r0 = 400 - 190 * p
            light_ray(c, W / 2 + 470 * math.cos(a), 800 + 470 * math.sin(a), W / 2 + r0 * math.cos(a), 800 + r0 * math.sin(a), 1, w=18)
    tag(c, "EREIGNISHORIZONT", W / 2, 340, pop(u, te - .2), RED, size=80, ang=-3)
    tag(c, "NICHTS KOMMT RAUS", W / 2, 1180, pop(u, tn - .3), NAVY, size=62, ang=2); tag(c, "NICHT MAL LICHT", W / 2, 1290, pop(u, tl - .4), SUN, fg=NAVY, size=58, ang=-2)
    stage(c, .62 + .1 * prog(u, 0, d), "DER PUNKT OHNE WIEDERKEHR")


def gross(c, u, d, t):
    tz = rel("zerreißen", "gross"); tr = rel("riesigen", "gross"); tu = rel("über", "gross"); t13 = rel("dreizehn", "gross"); starfield(c, t, a=.45)
    if u < tr - .6:
        black_hole(c, 720, 860, 105, t); tag(c, "KLEINES SCHWARZES LOCH", W / 2, 340, pop(u, .1), BLUE, size=58, ang=-3)
        astro(c, 280, 720, .85, t, stretch=.7 * ease_in_out(prog(u, .3, tz)), mood="schock", ang=-.75, look=(1, 1))
        big_number(c, "ZERRISSEN – SCHON DAVOR", W / 2, 1240, 78, RED, scale=pop(u, tz - .1), ang=-2)
    else:
        black_hole(c, W / 2 + 130, 840, 250, t); p = ease_in_out(prog(u, tr, tu - tr + .9))
        astro(c, 170 + 400 * p, 560 + 200 * p, .62 - .25 * p, t, mood="schock", ang=-.5, look=(1, 1))
        tag(c, "RIESIGES SCHWARZES LOCH", W / 2, 340, pop(u, tr - .5), RED, size=58, ang=-3)
        q = pop(u, t13 - .5)
        if q > .01:
            stopwatch(c, 190, 1110, 115 * q, 1 - clamp((u - t13) / 1.6) * .8, "", t); big_number(c, "< 13 SEKUNDEN", 660, 1200, 112, SUN, scale=q, ang=-3)
    stage(c, .72 + .16 * prog(u, 0, d), "KLEIN ODER RIESIG?")


def sorge(c, u, d, t):
    te = rel("entdeckt", "sorge"); tl = rel("sechshundertfünfzig", "sorge"); starfield(c, t, a=.7)
    globe(c, 200, 860, 130, rot=t * .2, face="froh", t=t); black_hole(c, 880, 700, 68, t)
    p = ease_in_out(prog(u, tl - .3, 1.1))
    c.save(); c.set_dash([24, 20]); c.move_to(350, 835); c.line_to(350 + 390 * p, 835 - 110 * p); stroke(c, WHITE, 11); c.restore()
    tag(c, "KEINE PANIK!", W / 2, 340, pop(u, .1), GRN, size=80, ang=-3)
    tag(c, "NEU ENTDECKT (DEZ. 2026)", 690, 520, pop(u, te - .6), RED, size=46, ang=3)
    big_number(c, "~650 LICHTJAHRE", W / 2, 1140, 125, SUN, scale=pop(u, tl - .2), ang=-3)
    stage(c, .88 + .06 * prog(u, 0, d), "WIE WEIT WEG?")


def urteil(c, u, d, t):
    th = rel("gefährlich", "urteil"); tw_ = rel("weit", "urteil"); starfield(c, t, a=.6)
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), RED, size=60, ang=-3)
    verdict(c, "GEFÄHRLICH", W / 2, 520, u, th - .1)
    q = 1 - .6 * ease_in_out(prog(u, tw_ - .8, 1.2)); black_hole(c, 770, 1080, 110 * q, t); wenni(c, 270, 1100, .58, t, mood="schock" if u < tw_ - .4 else "froh", look=(1, 0))
    tag(c, "ABER SEHR WEIT WEG", W / 2, 1300, pop(u, tw_ - .2), BLUE, size=58, ang=-2)
    stage(c, .94 + .06 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    K.cta(c, u, t, "FALLS DU MAL FALSCH ABBIEGST:", "SPEICHER DIR DAS!", "#WASWENN")
    wenni(c, 300, 1090, .9, t, mood="froh", wave=1.0); black_hole(c, 800, 1080, 100, t, face="froh")


FN = {"hook": (hook, BG_NAVY), "mythos": (mythos, BG_BLUE), "nah": (nah, BG_LILA), "nudel": (nudel, BG_MINT), "loop": (loop, BG_RED),
      "freunde": (freunde, BG_NAVY), "rand": (rand, BG_LILA), "gross": (gross, BG_BLUE), "sorge": (sorge, BG_NAVY), "urteil": (urteil, BG_LILA), "cta": (cta, BG_SUN)}


def sfx_events():
    A = K.at
    return TM.whooshes() + [(0.2, "riser"), (A("nudel", "hook") - .3, "slide_whistle"), (A("staubsauger", "mythos") + .1, "buzzer_falsch"), (A("eiskalt", "mythos") - .2, "wind"),
        (A("füßen", "nah") - .3, "impact"), (A("spaghettisierung", "nudel") - .2, "boing"), (TM.st["loop"][0] + .05, "heartbeat"),
        (A("einzufrieren", "freunde") - .2, "sparkle"), (A("licht", "rand") - .5, "zap"), (A("dreizehn", "gross") - .5, "tick_tock"),
        (A("sechshundertfünfzig", "sorge") - .2, "ding_richtig"), (A("gefährlich", "urteil"), "stempel"), (A("speicher", "cta"), "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
