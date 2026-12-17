import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"MONAT", "HAARE", "NICHT", "WÄSCHST", "VOLL", "TALG", "SCHUTZFILM", "IMMER", "MEHR", "HAUTSCHÜPPCHEN", "DRECK", "RIECHT", "MITBEWOHNER", "HEFEPILZE", "FETTIG", "RASANT",
        "SECHZEHN", "ANTARKTIS", "DREI", "MONATE", "HUNDERT", "NEUNHUNDERT", "JUCKREIZ", "SCHUPPEN", "GEWÖHNEN", "MYTHOS", "TALGDRÜSEN", "WASCHEN", "SCHNELLER", "UNANGENEHM", "AUSPROBIEREN", "NÄCHSTES", "TESTEN"}
K = Kit(TM, RED); rel = K.rel; stage = K.stage
YC = ["#C58BFF", "#7BE0C8", "#FF9EC4", "#9ECBFF"]


def hook(c, u, d, t):
    ts = rel("spoiler", "hook"); tv = rel("voll", "hook"); g = ease_in_out(prog(u, .6, 2.4))
    head(c, W / 2, 985, 1.08, t, g, "froh" if g < .35 else ("neutral" if u < ts else "schock"), shine=1 - clamp(g * 2), look=(0, 0) if u < ts else (0, -1), shirt=SUN)
    if u > ts:
        for k in range(8):
            q = pop(u, tv - .5 + k * .07); a = math.radians(-165 + k * 21.5)
            if q > .02: yeast(c, W / 2 + 330 * math.cos(a), 920 + 250 * math.sin(a), 46 * q, t, k, YC[k % 4])
    hook_card(c, ["WAS WENN DU", "1 MONAT DEINE HAARE", "NICHT WÄSCHST?"], u, RED, y=385, keyline=1)
    tag(c, "BITTE NICHT AUSPROBIEREN", W / 2, 1530, pop(u, .0), NAVY, size=44, ang=0)


def talg(c, u, d, t):
    tt = rel("talg", "talg"); ts = rel("schutzfilm", "talg")
    if u < rel("deine", "talg"):
        head(c, W / 2, 850, 1.35, t, 0, "froh", shine=1, shirt=SUN)
    else:
        scalp_cut(c, 960, t, .32 * ease_out(prog(u, tt - .2, 1.2)), 0)
        tag(c, "TALGDRÜSE", 800, 1235, pop(u, tt), ORA, size=44, ang=-3); tag(c, "KOPFHAUT", 240, 1235, pop(u, tt - .5), NAVY, size=44, ang=3)
    tag(c, "AM ANFANG", W / 2, 345, pop(u, .05) * (1 if u < ts - .2 else 0), BLUE, size=84, ang=-3)
    big_number(c, "SCHUTZFILM!", W / 2, 345, 145, SUN, scale=pop(u, ts - .1), ang=-3)
    stage(c, .12 * prog(u, 0, d), "NOCH ALLES GUT")


def fettig(c, u, d, t):
    th = rel("hautschüppchen", "fettig"); td = rel("dreck", "fettig"); ta = rel("alles", "fettig")
    scalp_cut(c, 960, t, .32 + .68 * ease_in_out(prog(u, .1, 2)), prog(u, th - .2, 1.6))
    for k in range(9):   # Schuppen und Staub fallen
        ph = u - th + .1 - k * .16
        if 0 < ph < .8:
            x = 90 + (k * .618 % 1) * 900; y = 480 + 430 * ph / .8; c.save(); c.translate(x, y); c.rotate(ph * 5 + k)
            if k % 2: c.rectangle(-26, -17, 52, 34); fill_keep(c, WHITE)
            else: c.arc(0, 0, 20, 0, 2 * math.pi); fill_keep(c, "#6B5A52")
            stroke(c, NAVY, 8); c.restore()
    tag(c, "ES WIRD IMMER MEHR", W / 2, 345, pop(u, .05) * (1 if u < ta - .1 else 0), ORA, size=78, ang=-3)
    tag(c, "HAUTSCHÜPPCHEN", 320, 520, pop(u, th - .1), BLUE, size=54, ang=-4); tag(c, "DRECK", 820, 590, pop(u, td - .1), "#6B5A52", size=62, ang=5)
    big_number(c, "BLEIBT LIEGEN!", W / 2, 345, 135, RED, scale=pop(u, ta), ang=-3)
    stage(c, .12 + .14 * prog(u, 0, d), "TAG FÜR TAG")


def geruch(c, u, d, t):
    head(c, W / 2, 890, 1.25, t, .85, "eklig", shirt=SUN)
    for x, y, s, p in ((190, 640, .75, 0), (890, 660, .75, 1), (180, 1080, .6, 2), (910, 1080, .6, 3)): stink_cloud(c, x, y, s * s_(pop(u, .1 + p * .1)), t + p)
    big_number(c, "PUUUH!", W / 2, 345, 170, SICK, scale=pop(u, rel("riecht", "geruch") - .15), ang=-4)
    stage(c, .26 + .05 * prog(u, 0, d), "FETTIG")


def loop(c, u, d, t):
    boom(c, "UND JETZT KOMMEN", "DIE MIT-", "BEWOHNER …", t, u, LILA)
    for k, x in enumerate((170, 910)): yeast(c, x, 1150, 78 * s_(pop(u, .5 + .2 * k)), t, k, YC[k], mood="froh")
    wenni(c, W / 2, 1140, .58, t, mood="schock", look=(math.sin(t * 5), 0))


def pilze(c, u, d, t):
    tf = rel("fettig", "pilze"); tr = rel("rasant", "pilze"); th = rel("hefepilze", "pilze")
    scalp_cut(c, 1020, t, .15 + .75 * ease_in_out(prog(u, tf - .4, .7)), .4)
    n = 3 + int(27 * ease_in_out(prog(u, tf, tr - tf + .7)))
    for k in range(n):
        x = 70 + (k * .618034 % 1) * 940 if k >= 3 else 230 + k * 310; y = 920 - (k // 3) * 43 + (k % 3) * 24 if k >= 3 else 900
        q = pop(u, .1 + k * .12 if k < 3 else tf + (k - 3) / 27 * (tr - tf + .3))
        yeast(c, x, y, (62 if k < 3 else 44) * q, t, k, YC[k % 4])
    tag(c, "AUF JEDER KOPFHAUT", W / 2, 345, pop(u, .05) * (1 if u < th - .1 else 0), BLUE, size=74, ang=-3)
    big_number(c, "HEFEPILZE", W / 2, 345, 150, SUN, scale=pop(u, th - .1) * (1 if u < tr - .2 else 0), ang=-3)
    big_number(c, "RASANT MEHR!", W / 2, 345, 145, RED, scale=pop(u, tr - .1), ang=-3)
    stage(c, .31 + .14 * prog(u, 0, d), "SIE LIEBEN FETT")


def antarktis(c, u, d, t):
    td = rel("danach", "antarktis"); th = rel("hundert", "antarktis"); tn = rel("neunhundert", "antarktis"); tj = rel("juckreiz", "antarktis"); ts = rel("schuppen", "antarktis")
    if u < td - .1:
        snow_ground(c, 1080, t, bottom=1960); snowfall(c, t, y1=1300)
        for k in range(16):
            q = pop(u, .05 + k * .05); r = k // 8; x = 120 + (k % 8) * 120 + (r * 40 - 20); y = 900 + r * 130
            if q > .02: person_icon(c, x, y, .62 * q, [RED, BLUE, ORA, GRN, LILA][k % 5])
        penguin(c, 880, 1200, .72, t); penguin(c, 190, 1220, .6, t, 2)
        tag(c, "16 LEUTE", 290, 500, pop(u, .1), RED, size=84, ang=-5); tag(c, "ANTARKTIS", 760, 600, pop(u, rel("antarktis", "antarktis") - .1), LILA, size=70, ang=4)
        big_number(c, "3 MONATE OHNE DUSCHE", W / 2, 345, 100, SUN, scale=pop(u, rel("drei", "antarktis") - .1), ang=-2)
    elif u < tj - .15:
        head(c, W / 2, 1010, 1.0, t, 1, "schock", shirt=RED)
        n = int(6 + 44 * prog(u, th - .4, tn - th + .8))
        for k in range(n):
            a = math.radians(-178 + (k * .618034 % 1) * 176); rr = 250 + (k % 4) * 62
            yeast(c, W / 2 + rr * 1.02 * math.cos(a), 985 + rr * .95 * math.sin(a), 33 * s_(pop(u, td + k * .03)), t, k, YC[k % 4])
        big_number(c, "100- BIS 900-MAL", W / 2, 320, 130, SUN, scale=pop(u, th - .1), ang=-3)
        tag(c, "SO VIELE HEFEPILZE", W / 2, 465, pop(u, tn + .2), RED, size=60, ang=-2)
    else:
        sh = math.sin(t * 28) * 7; head(c, W / 2 + sh, 900, 1.3, t, 1, "eklig", flakes=ease_out(prog(u, ts - .6, .6)), shirt=RED)
        for sx in (-1, 1):
            x = W / 2 + sx * (225 + 14 * math.sin(t * 26)); hand(c, x, 700 + 16 * math.cos(t * 26), .42, ang=-sx * .7)
        tag(c, "JUCKREIZ", 280, 360, pop(u, tj - .1), ORA, size=88, ang=-5); tag(c, "+ SCHUPPEN", 760, 440, pop(u, ts - .1), BLUE, size=78, ang=4)
    stage(c, .45 + .23 * prog(u, 0, d), "ECHTE ANTARKTIS-STUDIE")


def mythos(c, u, d, t):
    tm = rel("mythos", "mythos"); tt = rel("talgdrüsen", "mythos"); tw_ = rel("weiter", "mythos")
    if u < tt - .4:
        head(c, 360, 950, .95, t, .8, "froh" if u < tm - .2 else "schock", shirt=SUN); wenni(c, 800, 1060, .75, t, mood="denkt", look=(-1, 0))
        tag(c, "„DIE GEWÖHNEN SICH DRAN“", W / 2, 400, pop(u, .6), BLUE, size=62, ang=-3)
        if u > tm - .2:
            s = s_(pop(u, tm - .2)); c.save(); c.translate(W / 2, 600); c.rotate(-.12); c.scale(s, s); ctext(c, "MYTHOS!", 0, 0, 170, RED, out=WHITE, ow=34, comic=True, drop=False); ctext(c, "MYTHOS!", 0, 0, 170, RED, ow=12, comic=True, drop=False); c.restore()
    else:
        scalp_cut(c, 900, t * 1.6, .7, .4)
        for k in range(5): _f(c, 108 + 216 * k + 58, 1015, t)
        tag(c, "MACHEN EINFACH WEITER", W / 2, 345, pop(u, tw_ - .4), RED, size=74, ang=-3); tag(c, "DEINE TALGDRÜSEN", W / 2, 345, pop(u, tt - .35) * (1 if u < tw_ - .4 else 0), ORA, size=78, ang=-3)
    stage(c, .68 + .15 * prog(u, 0, d), "MYTHOS-CHECK" if u < tt - .4 else "SAGEN HAUTÄRZTINNEN")


def _f(c, x, y, t):
    from waswenn_props import _face
    _face(c, x - 4, y, 34, "froh", (math.sin(t * 2), 0))


def tipp(c, u, d, t):
    tw_ = rel("waschen", "tipp"); tf = rel("schneller", "tipp"); g = .9 * (1 - ease_in_out(prog(u, tw_ + .2, 1.2)))
    head(c, 440, 940, 1.15, t, g, "neutral" if u < tw_ else "froh", shine=1 - g, shirt=SUN)
    a = prog(u, tw_, .3) * (1 - prog(u, tw_ + 1.6, .4))
    if a > .02: foam(c, 440, 730, 470, t, a=a); bubbles(c, 440, 720, t, n=8, spread=420)
    shampoo(c, 875, 1010 - 18 * abs(math.sin(t * 5)), .95 * s_(pop(u, tw_ - .3)), t, .08 * math.sin(t * 4))
    tag(c, "WENN'S FETTIG IST: WASCHEN", W / 2, 345, pop(u, tw_ - .1) * (1 if u < tf - .9 else 0), GRN, size=62, ang=-3)
    tag(c, "FETTET NICHT SCHNELLER NACH", W / 2, 345, pop(u, tf - .8), BLUE, size=60, ang=-3)
    stage(c, .83 + .1 * prog(u, 0, d), "SO EINFACH IST'S")


def urteil(c, u, d, t):
    th = rel("unangenehm", "urteil"); tb = rel("bitte", "urteil")
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), RED, size=60, ang=-3)
    verdict(c, "UNANGENEHM", W / 2, 560, u, th - .1)
    wenni(c, 260, 1090, .66, t, mood="eklig", look=(1, 0)); head(c, 770, 1060, .62, t, 1, "eklig", flakes=.7, shirt=SUN)
    tag(c, "BITTE NICHT AUSPROBIEREN!", W / 2, 1290, pop(u, tb - .1), NAVY, size=52, ang=0)
    stage(c, .93 + .07 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    K.cta(c, u, t, "WAS SOLL ICH ALS", "NÄCHSTES TESTEN?", "SCHREIB'S IN DIE KOMMENTARE")
    wenni(c, 290, 1060, .9, t, mood="froh", wave=1.0); head(c, 780, 1010, .78, t, 0, "froh", shine=1, shirt=SUN); foam(c, 780, 855, 300, t, n=10)


FN = {"hook": (hook, BG_LILA), "talg": (talg, BG_MINT), "fettig": (fettig, BG_BLUE), "geruch": (geruch, BG_LILA), "loop": (loop, BG_NAVY), "pilze": (pilze, BG_MINT), "antarktis": (antarktis, BG_BLUE),
      "mythos": (mythos, BG_LILA), "tipp": (tipp, BG_MINT), "urteil": (urteil, BG_BLUE), "cta": (cta, BG_RED)}


def sfx_events():
    A = K.at
    return TM.whooshes() + [(A("voll", "hook") - .3, "bubbles"), (A("talg", "talg") - .1, "pop_1"), (A("schutzfilm", "talg") - .1, "sparkle"), (A("alles", "fettig"), "impact"), (A("riecht", "geruch") - .1, "fail_trombone"),
        (TM.st["loop"][0] + .05, "heartbeat"), (A("rasant", "pilze") - .3, "riser"), (A("antarktis", "antarktis") - .1, "wind"), (A("hundert", "antarktis") - .1, "crowd_gasp"), (A("juckreiz", "antarktis") - .1, "scratch"),
        (A("mythos", "mythos") - .15, "buzzer_falsch"), (A("waschen", "tipp"), "bubbles"), (A("unangenehm", "urteil"), "stempel"), (A("testen", "cta") - .2, "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
