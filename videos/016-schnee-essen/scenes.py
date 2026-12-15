import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"SCHNEE", "GRATIS-EIS", "HIMMEL", "DRIN", "FRISCH", "FEINSTAUB", "ABGASE", "FORSCHER", "KÄLTEKAMMER", "AUTOABGASEN", "STUNDE",
        "SCHADSTOFFE", "KLEINE", "UMWELTBUNDESAMT", "UNBEDENKLICH", "EKLIG", "DRECK", "STREUSALZ", "HUNDE-PIPI", "GELBER", "NIEMALS",
        "BAUCHWEH", "DURCHFALL", "DURST", "MINERALSTOFFE", "KÜHLEN", "SCHNEEMANN", "NICHT", "AUSPROBIEREN", "STRASSE", "STRAßE",
        "UNANGENEHM", "FLOCKE", "OKAY", "TESTEN", "KOMMENTARE"}
HOOK_COL = RED
K = Kit(TM, HOOK_COL); rel = K.rel; stage = K.stage


def hook(c, u, d, t):
    tg = rel("gratis-eis", "hook"); td = rel("steckt", "hook")
    snowfall(c, t); snow_ground(c, 1180, t)
    snow_bowl(c, W / 2 + 130, 1070, 1.15, t, dirt=ease_out(prog(u, td - .2, .5)), face="froh" if u < td else "schock")
    wenni(c, 220, 1080, .62, t, mood="froh" if u < td else "denkt", look=(1, 0))
    hook_card(c, ["WAS WENN DU", "SCHNEE", "ISST?"], u, HOOK_COL, y=420, keyline=1)
    tag(c, "GRATIS-EIS!", 800, 770, pop(u, tg - .3) * (1 if u < td - .2 else 0), MINT, size=62, ang=5)
    if u > td - .2: big_number(c, "WAS IST DA DRIN?", 660, 770, 84, SUN, scale=pop(u, td - .2), ang=4)


def luft(c, u, d, t):
    tf = rel("feinstaub", "luft"); ta = rel("abgase", "luft"); tw = rel("weg", "luft")
    dirty = ease_in_out(prog(u, tf - .4, 1.4)); snowfall(c, t, dirty=dirty * .8)
    y = 560 + 240 * prog(u, 0, d)
    snowflake(c, W / 2, y, 175, math.sin(t) * .25, col=_mix("#FFFFFF", "#A9A5BD", dirty), face="froh" if u < tf - .1 else "schock", look=(0, 1))
    for k in range(16):
        p = ease_out(prog(u, tf - .3 + k * .07, .6)); a = k * 2.4; r = 420 - (420 - 95 - (k % 4) * 22) * p
        if p > 0: c.new_sub_path(); c.arc(W / 2 + r * math.cos(a), y + r * math.sin(a), 9 + k % 3 * 4, 0, 2 * math.pi); fill_keep(c, "#5B5570"); stroke(c, NAVY, 4)
    tag(c, "STUFE 1: FRISCH GEFALLEN", W / 2, 320, pop(u, .1), BLUE, size=58, ang=-2)
    tag(c, "FEINSTAUB", 230, 960, pop(u, tf - .2), NAVY, size=58, ang=-5); tag(c, "ABGASE", 850, 1000, pop(u, ta - .2), NAVY, size=58, ang=5)
    wenni(c, 190, 1190, .42, t, mood="neugierig" if u < tf else "eklig", look=(1, -1))
    stage(c, .18 * prog(u, 0, d), "STUFE 1")


def labor(c, u, d, t):
    tk = rel("kältekammer", "labor"); ta = rel("autoabgasen", "labor"); ts = rel("stunde", "labor"); tm = rel("schadstoffe", "labor")
    q = s_(pop(u, tk - 1.0)); dirt = ease_in_out(prog(u, ts - .5, 1.4))
    c.save(); c.translate(W / 2, 760); c.scale(q, q)
    panel(c, -420, -280, 840, 560, "#CFEBFF", r=50, ow=16); rrect(c, -380, -240, 760, 480, 34); fill_keep(c, _mix("#EAF7FF", "#B9B5C9", dirt)); stroke(c, NAVY, 8)
    snow_bowl(c, 90, 40, 1.05, t, dirt=dirt, face="froh" if dirt < .3 else "eklig")
    if u > ta - .3:
        rrect(c, -440, -20, 190, 56, 16); fill_keep(c, "#9C96C2"); stroke(c, NAVY, 10)
        for k in range(7):
            ph = (t * .6 + k / 7) % 1; c.new_sub_path(); c.arc(-230 + ph * 440, -ph * 120 + math.sin(k * 3 + t * 2) * 34, 24 + 40 * ph, 0, 2 * math.pi)
            fill_keep(c, hexc("#8E8AA6", .8 * (1 - ph))); stroke(c, hexc(NAVY, .6 * (1 - ph)), 5)
    for k in range(3): snowflake(c, -330 + k * 330, -190, 30, t * .5 + k, col="#BFE6FF")
    c.restore()
    tag(c, "KÄLTEKAMMER-TEST", W / 2, 340, pop(u, tk - .4), BLUE, size=66, ang=-3)
    tag(c, "SCHNEE + AUTOABGASE", W / 2, 1120, pop(u, ta - .3) * (1 if u < ts - .4 else 0), NAVY, size=58, ang=2)
    if u > ts - .4:
        stopwatch(c, 190, 1180, 85, clamp((u - ts + .4) / 1.0), "1 STD", t); tag(c, "DEUTLICH MEHR SCHADSTOFFE", 660, 1170, pop(u, tm - .6), RED, size=48, ang=-2)
    stage(c, .18 + .22 * prog(u, 0, d), "DAS EXPERIMENT")


def menge(c, u, d, t):
    tk = rel("kleine", "menge"); tu = rel("unbedenklich", "menge")
    snowfall(c, t, n=18)
    hand(c, W / 2, 1180, 1.15, ang=0)
    c.new_sub_path(); c.arc(W / 2, 1010, 80, 0, 2 * math.pi); fill_keep(c, "#F6FAFF"); stroke(c, NAVY, 11)
    _face(c, W / 2, 995, 30, "froh")
    tag(c, "KLEINE MENGE:", W / 2, 330, pop(u, tk - .3), BLUE, size=64, ang=-3)
    big_number(c, "MEIST OKAY", W / 2, 480, 130, WHITE, scale=pop(u, tu - .3), ang=3)
    tag(c, "SAGT DAS UMWELTBUNDESAMT", W / 2, 1270, pop(u, rel("umweltbundesamt", "menge") - .2), NAVY, size=48, ang=-2)
    wenni(c, 170, 1060, .42, t, mood="froh", look=(1, -1))
    stage(c, .40 + .1 * prog(u, 0, d), "ENTWARNUNG?")


def loop(c, u, d, t):
    boom(c, "ABER JETZT", "WIRD'S", "EKLIG …", t, u, ORA); wenni(c, W / 2, 1120, .62, t, mood="eklig", look=(0, -1), tint="#DDF2B0")


def boden(c, u, d, t):
    td = rel("dreck", "boden"); ts = rel("streusalz", "boden"); th = rel("hunde-pipi", "boden"); tg = rel("gelber", "boden"); tn = rel("niemals", "boden")
    snow_ground(c, 1000, t, col=_mix("#F6FAFF", "#CFCBDA", prog(u, td, 1)))
    if u > td - .2:
        for k in range(22):
            p = pop(u, td - .2 + k * .03); c.new_sub_path(); c.arc(60 + (k * 173) % 980, 1080 + (k * 67) % 220, (7 + k % 4 * 4) * max(p, .01), 0, 2 * math.pi); fill(c, "#6B5140")
    if u > ts - .2:
        for k in range(26):
            p = ease_out(prog(u, ts - .2 + k * .02, .4)); x = 90 + (k * 211) % 920; yy = 1060 + (k * 83) % 230
            c.rectangle(x - 8, yy - (1 - p) * 400 - 8, 16, 16); fill_keep(c, WHITE); stroke(c, NAVY, 4)
    q = ease_out(prog(u, th - .4, .5))
    if q > 0:
        s = pop(u, th, .6)
        c.save(); c.translate(560, 1150); c.scale(1.8 * max(s, .01), .55 * max(s, .01)); c.arc(0, 0, 130, 0, 2 * math.pi); c.restore(); fill_keep(c, SUN); stroke(c, "#D9A400", 9)
        dog(c, 1400 - 620 * q, 930, 1.05, t, flip=True)
    tag(c, "STUFE 2: LIEGT SCHON LÄNGER", W / 2, 320, pop(u, .1), BLUE, size=56, ang=-2)
    for s, w, x, y, col, a in (("DRECK", td, 190, 480, "#8A5A34", -4), ("STREUSALZ", ts, 500, 560, NAVY, 3), ("HUNDE-PIPI", th, 830, 480, ORA, -3)):
        if u < tg - .3: tag(c, s, x, y, pop(u, w - .2), col, size=54, ang=a)
    if u > tg - .3:
        tag(c, "GELBER SCHNEE?", W / 2, 460, pop(u, tg - .3), SUN, fg=NAVY, size=70, ang=-3)
        big_number(c, "NIEMALS!", W / 2, 630, 150, RED, scale=pop(u, tn - .15), ang=4)
    wenni(c, 180, 880, .5, t, mood="eklig", look=(1, .5))
    stage(c, .50 + .2 * prog(u, 0, d), "STUFE 2")


def bauch(c, u, d, t):
    tb = rel("bauchweh", "bauch"); td = rel("durchfall", "bauch")
    stomach_organ(c, 370, 780, 1.0, t, face="eklig", glow=.6)
    for k in range(3): bolt_icon(c, 170 + k * 190, 520 + 30 * math.sin(t * 8 + k), .5, ang=-.3 + k * .3, col=RED)
    q = pop(u, td - .3)
    if q > .01: toilet(c, 830, 850, 1.05 * q)
    tag(c, "BAUCHWEH", 350, 1130, pop(u, tb - .3), RED, size=66, ang=-4); tag(c, "DURCHFALL", 800, 1180, pop(u, td - .3), ORA, size=62, ang=4)
    tag(c, "KANN PASSIEREN:", W / 2, 340, pop(u, .1), NAVY, size=58, ang=-2)
    stage(c, .70 + .06 * prog(u, 0, d), "DIE FOLGEN")


def durst(c, u, d, t):
    tn = rel("nicht", "durst"); tm = rel("mineralstoffe", "durst"); tk = rel("kühlen", "durst")
    if u < tk - .7:
        snow_bowl(c, 300, 800, 1.0, t, face=None); water_bottles(c, 790, 800, 1.35, 1)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for col, w in ((NAVY, 44), (RED, 24)):
            for y in (750, 830): c.move_to(535, y); c.line_to(655, y)
            c.move_to(560, 880); c.line_to(630, 700); stroke(c, col, w)
        tag(c, "KAUM MINERALSTOFFE", W / 2, 1150, pop(u, tm - .3), NAVY, size=62, ang=-2)
        tag(c, "KEIN DURSTLÖSCHER", W / 2, 360, pop(u, tn - .6), RED, size=68, ang=-3)
    else:
        snowfall(c, t, n=20); sh = math.sin(t * 45) * 7
        wenni(c, 400 + sh, 850, 1.0, t, mood="schock", tint="#BFE6FF"); thermometer(c, 850, 950, 1.0, level=.9 - .65 * prog(u, tk - .5, 1.0), col=BLUE)
        tag(c, "GROSSE MENGEN KÜHLEN DICH AUS", W / 2, 360, pop(u, tk - .6), BLUE, size=54, ang=-3)
    stage(c, .76 + .1 * prog(u, 0, d), "GEGEN DURST?")


def tipp(c, u, d, t):
    ts = rel("schneemann", "tipp"); tn = rel("ausprobieren", "tipp"); tst = rel("straße", "tipp")
    snowfall(c, t, n=18); snow_ground(c, 1130, t)
    q = s_(pop(u, ts - .5)); c.save(); c.translate(330, 1090); c.scale(q, q); snowman(c, 0, 0, 1.0, t); c.restore()
    if u < tn - .6: wenni(c, 780, 980, .7, t, mood="froh", wave=1.0, look=(-1, 0))
    tag(c, "LIEBER SCHNEEMANN BAUEN!", W / 2, 350, pop(u, ts - .3), GRN, size=60, ang=-3)
    if u > tn - .6: warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2 + 10, 480, pop(u, tn - .6) * 1.2, t)
    if u > tst - .6: exhaust_car(c, 800, 1090, .6, t)
    stage(c, .86 + .08 * prog(u, 0, d), "DER TIPP")


def urteil(c, u, d, t):
    th = rel("unangenehm", "urteil"); tf = rel("flocke", "urteil"); snowfall(c, t, n=20)
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), NAVY, size=60, ang=-3)
    verdict(c, "UNANGENEHM", W / 2, 520, u, th - .1)
    wenni(c, 300, 1090, .6, t, mood="denkt" if u < tf else "froh", look=(1, -1))
    snowflake(c, 760, 1080 + math.sin(t * 2) * 12, 125 * s_(pop(u, tf - .4)), t * .2, face="froh")
    tag(c, "EINE FLOCKE IST OKAY", W / 2, 1290, pop(u, tf - .1), GRN, size=56, ang=-2)
    stage(c, .94 + .06 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    snowfall(c, t, n=20); K.cta(c, u, t, "WAS SOLL ICH ALS", "NÄCHSTES TESTEN?", "SCHREIB'S IN DIE KOMMENTARE!")
    wenni(c, 300, 1090, .9, t, mood="froh", wave=1.0); comment_icon(c, 790, 1030, 1.3, t)


FN = {"hook": (hook, BG_BLUE), "luft": (luft, BG_LILA), "labor": (labor, BG_SUN), "menge": (menge, BG_MINT), "loop": (loop, BG_NAVY),
      "boden": (boden, BG_BLUE), "bauch": (bauch, BG_MINT), "durst": (durst, BG_SUN), "tipp": (tipp, BG_LILA), "urteil": (urteil, BG_BLUE), "cta": (cta, BG_SUN)}


def sfx_events():
    A = K.at
    return TM.whooshes() + [(0.15, "sparkle"), (A("steckt", "hook") - .2, "scratch"), (A("feinstaub", "luft") - .2, "wind"), (A("stunde", "labor") - .3, "tick_tock"),
        (A("unbedenklich", "menge") - .2, "ding_richtig"), (TM.st["loop"][0] + .05, "heartbeat"), (A("hunde-pipi", "boden"), "splash"),
        (A("niemals", "boden") - .1, "buzzer_falsch"), (A("bauchweh", "bauch") - .2, "stomach_growl"), (A("schneemann", "tipp") - .4, "pop_1"),
        (A("unangenehm", "urteil"), "stempel"), (A("testen", "cta"), "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
