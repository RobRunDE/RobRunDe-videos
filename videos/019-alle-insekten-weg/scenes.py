import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"INSEKTEN", "VERSCHWINDEN", "MÜCKENSTICHE", "SUPER", "BROT", "REIS", "MAIS", "BLEIBEN", "KIRSCHEN", "MANDELN", "MELONEN", "ERNTE", "SCHOKOLADE", "KAKAOFRÜCHTE",
        "STINKEN", "KOT", "TOTE", "TIERE", "AUSTRALIEN", "KUHFLADEN", "MONATELANG", "MISTKÄFER", "VÖGELN", "FRÖSCHEN", "EIDECHSEN", "FUTTER", "DREI", "VIERTEL",
        "BLÜTENPFLANZEN", "GEDANKENSPIEL", "SCHUTZGEBIETEN", "SIEBENUNDZWANZIG", "GESCHRUMPFT", "SELTENER", "MÄHEN", "WILDE", "ECKE", "GEFÄHRLICH", "FOLG", "WAS-WENN"}
HOOK_COL = ORA
K = Kit(TM, HOOK_COL); rel = K.rel; stage = K.stage


def meadow(c, y=1180, col="#4FD487"):
    c.new_path(); c.move_to(-20, 1960); c.line_to(-20, y + 20); c.curve_to(250, y - 50, 450, y + 40, 620, y); c.curve_to(820, y - 50, 950, y + 30, 1100, y); c.line_to(1100, 1960); c.close_path()
    fill_keep(c, col); stroke(c, NAVY, 12)


def hook(c, u, d, t):
    tv = rel("verschwinden", "hook"); tm = rel("mückenstiche", "hook"); ts = rel("super", "hook"); to = rel("oder", "hook")
    meadow(c, 1230)
    for k, (x, y, s, kind) in enumerate(((270, 830, 1.0, "b"), (800, 800, .9, "s"), (560, 960, .95, "m"), (860, 1080, .75, "b"), (200, 1080, .7, "s"), (590, 740, .55, "m"))):
        a = 1 - prog(u, tv + .05 * k, .25)
        if a < 1 and a > 0: burst(c, x, y, 150 * (1 - a) + 30, 10, .6); fill(c, hexc(WHITE, a))
        if kind == "b": bee(c, x, y, s, t, ph=k, a=a, flip=k == 3)
        elif kind == "s": butterfly(c, x, y, s, t, ph=k, a=a, col=LILA if k == 1 else RED)
        else: mosquito(c, x, y, s, t, ph=k, a=a)
    if u > tv + .3: wenni(c, W / 2, 1060, .8 * s_(pop(u, tv + .3)), t, mood="froh" if u < to - .1 else "denkt", wave=1.0 if u < to - .1 else 0)
    hook_card(c, ["WAS WENN ALLE", "INSEKTEN", "VERSCHWINDEN?"], u, HOOK_COL, y=410, keyline=1)
    tag(c, "NIE WIEDER MÜCKENSTICHE!", W / 2, 790, pop(u, tm - .3) * (1 if u < to - .1 else 0), GRN, size=56, ang=-3)
    tag(c, "… ODER?", 800, 800, pop(u, to - .05), RED, size=80, ang=6)


def shelf(c, y):
    rrect(c, 60, y, 960, 46, 14); fill_keep(c, "#C98F5E"); stroke(c, NAVY, 12)


def markt(c, u, d, t):
    tb, tr, tm, tl = (rel(w, "markt") for w in ("brot", "reis", "mais", "bleiben")); tk = rel("keine", "markt")
    panel(c, 60, 480, 960, 720, hexc("#FFF6DC"), r=36); shelf(c, 1010)
    fc = "froh"
    if u < tb: wenni(c, W / 2, 820, .85 * s_(pop(u, .05)) * (1 - ease_in_out(prog(u, tb - .35, .35))) + .001, t, mood="neugierig", look=(math.sin(t * 4), 0))
    for x, s0, fn, y, s in ((225, tb, bread, 915, .78), (540, tr, rice_bowl, 890, .95), (860, tm, corn, 850, .92)):
        q = pop(u, s0 - .15)
        if q > .02: fn(c, x, y - 14 * abs(math.sin(t * 4 + x)) * (u > tl), s * q, t, fc)
    for x, w, s0 in ((225, "BROT", tb), (540, "REIS", tr), (860, "MAIS", tm)): tag(c, w, x, 1115, pop(u, s0), BLUE, size=56, ang=-2)
    tag(c, "IM SUPERMARKT", W / 2, 345, pop(u, .1) * (1 if u < tl - .2 else 0), NAVY, size=72, ang=-3)
    big_number(c, "BLEIBT ALLES DA!", W / 2, 345, 120, GRN, scale=pop(u, tl - .1), ang=-3)
    if u > tk:
        p = ease_out(prog(u, tk, .35)); bee(c, 540, 600, .7, t); big_x(c, 540, 590, 95, p)
    stage(c, .12 * prog(u, 0, d), "ERST MAL: ALLES GUT")


def ernte(c, u, d, t):
    tb = rel("bricht", "ernte"); p = ease_in_out(prog(u, tb, .7))
    panel(c, 60, 480, 960, 720, hexc("#FFF6DC"), r=36); shelf(c, 1010)
    for k, (x, w, fn, y, s) in enumerate(((225, "kirschen", cherries, 880, .85), (540, "mandeln", almond, 885, .85), (850, "melonen", melon, 945, .85))):
        s0 = rel(w, "ernte"); q = pop(u, s0 - .15)
        if q <= .02: continue
        c.push_group(); c.save(); c.translate(x, y + 40 * p); c.rotate((k - 1) * .35 * p); fn(c, 0, 0, s * q * (1 - .42 * p), t, "froh" if u < tb else "schock"); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(1 - .25 * p)
        tag(c, w.upper(), x, 1115, pop(u, s0), RED, size=46, ang=-2)
        if p > 0: arrow(c, x, 560, x, 560 + 130 * p, RED, 34)
    big_number(c, "ERNTE BRICHT EIN", W / 2, 345, 118, RED, scale=pop(u, tb - .1), ang=-3)
    tag(c, "ABER HIER …", W / 2, 345, pop(u, .05) * (1 if u < tb - .2 else 0), ORA, size=70, ang=-3)
    stage(c, .12 + .09 * prog(u, 0, d), "OHNE BESTÄUBER")


def schoko(c, u, d, t):
    tk = rel("kakaofrüchte", "schoko"); ta = rel("also", "schoko")
    q = s_(pop(u, rel("schokolade", "schoko") - .3)); p = ease_in_out(prog(u, ta, .8))
    choc_bar(c, W / 2, 800 + 12 * math.sin(t * 3), 1.15 * q, t, "froh" if u < tk - .3 else "schock", a=1 - .8 * p)
    if p > 0:
        for k in range(10):
            a = k * .63 + .3; r = 200 + 220 * p; rrect(c, W / 2 + r * math.cos(a) - 22, 800 + r * 1.2 * math.sin(a) - 22, 44, 44, 8); fill_keep(c, hexc("#935632", 1 - p * .6)); stroke(c, hexc(NAVY, 1 - p * .6), 8)
    tag(c, "KAKAO BRAUCHT INSEKTEN", W / 2, 340, pop(u, rel("ohne", "schoko")) * (1 if u < ta - .1 else 0), BLUE, size=62, ang=-3)
    big_number(c, "KEINE SCHOKOLADE!", W / 2, 345, 116, SUN, scale=pop(u, ta + .1), ang=-3)
    big_x(c, W / 2, 800, 270, ease_out(prog(u, ta + .3, .4)))
    wenni(c, 180, 1150, .48, t, mood="neugierig" if u < tk - .3 else "schock", look=(1, -1))
    stage(c, .21 + .13 * prog(u, 0, d), "JETZT WIRD'S ERNST")


def loop(c, u, d, t):
    boom(c, "UND DANN FÄNGT", "ES AN ZU", "STINKEN …", t, u, "#7A9A1E")
    stink_cloud(c, 230, 1130, .8, t); stink_cloud(c, 850, 1130, .8, t + 1); wenni(c, W / 2, 1140, .55, t, mood="eklig")


def dung(c, u, d, t):
    ta = rel("australien", "dung"); tk = rel("kuhfladen", "dung"); tm = rel("monatelang", "dung"); tf = rel("mistkäfer", "dung")
    meadow(c, 1080, "#4FD487" if u < ta else "#E5B25B")
    if u < ta - .25:
        tkot = rel("kot", "dung"); dung_beetle(c, 180 + 130 * u, 1120, 1.15, t); ant(c, 820, 1150, .9, t, carry="#8B5A2B", flip=True); ant(c, 960, 1110, .7, t, ph=2, carry=ORA, flip=True)
        tag(c, "DIE MÜLLABFUHR DER NATUR", W / 2, 345, pop(u, .15), GRN, size=58, ang=-3)
        tag(c, "KOT WEG", 290, 700, pop(u, tkot - .15), BLUE, size=64, ang=-5); tag(c, "TOTE TIERE WEG", 720, 830, pop(u, rel("tote", "dung") - .1), LILA, size=58, ang=4)
    else:
        n = int(clamp((u - tk + .5) / 1.8) * 11) if u > tk - .5 else 0
        sun(c, 900, 560, 70, t)
        cow(c, 360, 890, 1.05, t, mood="froh" if u < tm else "eklig")
        for k in range(n):
            x = 130 + (k * 271) % 860; y = 1110 + (k * 67) % 150; gone = prog(u, tf + .1 + k * .05, .3); cow_pat(c, x, y, .62 * (1 - gone) + .001, t, face="froh" if k % 4 == 0 else None)
        if u > tm - .2 and u < tf: stink_cloud(c, 800, 900, .6, t)
        if u > tf - .4: dung_beetle(c, -150 + 560 * prog(u, tf - .4, d - tf + .4), 1180, 1.1, t)
        tag(c, "AUSTRALIEN", W / 2, 340, pop(u, ta - .1) * (1 if u < tm - .2 else 0), ORA, size=84, ang=-3)
        big_number(c, "MONATELANG!", W / 2, 345, 135, SUN, scale=pop(u, tm - .1) * (1 if u < tf - .3 else 0), ang=-3)
        tag(c, "NEUE MISTKÄFER!", W / 2, 345, pop(u, tf - .2), GRN, size=78, ang=-3)
    stage(c, .37 + .2 * prog(u, 0, d), "WER RÄUMT JETZT AUF?")


def tiere(c, u, d, t):
    tf = rel("futter", "tiere"); meadow(c, 1130)
    for w, x, y, fn in (("vögeln", 220, 800, lambda q: bird_icon(c, 220, 820, 2.5 * q, t, col="#4FC3F7")), ("fröschen", 540, 1050, lambda q: frog(c, 540, 1060, 1.15 * q, t)), ("eidechsen", 850, 800, lambda q: lizard(c, 825, 810, .8 * q, t, flip=True))):
        q = pop(u, rel(w, "tiere") - .15)
        if q > .02: fn(q)
    if u > tf - .4:
        q = s_(pop(u, tf - .4))
        for x, y in ((250, 600), (540, 840), (840, 600)):
            c.save(); c.translate(x, y); c.scale(q, q); bubble_path(c, -95, -70, 190, 120, (.5, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 9); c.save(); c.translate(0, -10); bee(c, 0, 8, .4, t); c.restore(); big_x(c, 0, -10, 42, 1); c.restore()
    tag(c, "KEIN FUTTER MEHR", W / 2, 345, pop(u, .15), RED, size=76, ang=-3)
    stage(c, .57 + .07 * prog(u, 0, d), "DIE NÄCHSTEN IN DER KETTE")


def blueten(c, u, d, t):
    td = rel("drei", "blueten"); tb = rel("bestäubt", "blueten"); meadow(c, 1140); w = ease_in_out(prog(u, tb - .6, .9))
    for k, col in enumerate((RED, LILA, BLUE, WHITE)):
        q = pop(u, .1 + k * .12)
        if q > .02: flower(c, 165 + k * 250, 1200, 1.15 * q, t, col=col, wilt=w if k < 3 else 0, stem=330, ph=k, face="froh")
    big_number(c, "3 VON 4", W / 2, 350, 170, SUN, scale=pop(u, td - .1), ang=-3)
    tag(c, "BLÜTENPFLANZEN", W / 2, 500, pop(u, rel("blütenpflanzen", "blueten") - .2), RED, size=62, ang=-2)
    stage(c, .64 + .08 * prog(u, 0, d), "WER BESTÄUBT?")


def studie(c, u, d, t):
    ts = rel("schutzgebieten", "studie"); tj = rel("siebenundzwanzig", "studie"); td = rel("drei", "studie"); tg = rel("geschrumpft", "studie")
    if u < ts - .5:
        wenni(c, W / 2, 900, 1.25, t, mood="denkt"); tag(c, "NUR EIN GEDANKENSPIEL?", W / 2, 400, pop(u, .1), LILA, size=70, ang=-3)
    else:
        p = ease_in_out(prog(u, tj, tg - tj + .2)); x0, yb = 150, 1150
        panel(c, 70, 470, 940, 770, WHITE, r=40)
        for k, (x, lab, frac, col) in enumerate(((320, "1989", 1.0, GRN), (760, "2016", 1 - .75 * p, RED))):
            h = 500 * frac * ease_out(prog(u, ts - .4 + k * .2, .5))
            if h > 8: rrect(c, x - 120, yb - h, 240, h, 24); fill_keep(c, col); stroke(c, NAVY, 12)
            ctext(c, lab, x, yb + 42, 58, NAVY, out=None, comic=True, drop=False)
            n = 6
            for i in range(n):
                al = 1 if k == 0 else 1 - prog(p * n, max(0, i - 1), 1) if i else 1
                yy = yb - 55 - (i // 2) * 160
                if u > ts and al > 0: bee(c, x - 52 + (i % 2) * 108, yy, .33, t, ph=i, a=al)
        tag(c, "DEUTSCHE SCHUTZGEBIETE", W / 2, 345, pop(u, ts - .3) * (1 if u < td - .3 else 0), GRN, size=62, ang=-3)
        big_number(c, "−75 % MASSE", W / 2, 345, 135, RED, scale=pop(u, td - .1), ang=-3)
        tag(c, "IN 27 JAHREN", 760, 560, pop(u, tj - .1), NAVY, size=50, ang=3)
    stage(c, .72 + .15 * prog(u, 0, d), "ECHTE STUDIE: KREFELD 2017")


def tipp(c, u, d, t):
    tr = rel("rasen", "tipp"); tw_ = rel("wilde", "tipp"); meadow(c, 1080)
    q = s_(pop(u, tr - .3)); mower(c, 300 + 8 * math.sin(t * 20) * (u < tw_), 1060, .85 * q, t)
    for cc, w in ((NAVY, 20),):
        for k in range(12): x = 60 + k * 42; c.move_to(x, 1150); c.line_to(x + 8, 1120)
        stroke(c, cc, 8)
    if u > tw_ - .4:
        for k, col in enumerate((RED, WHITE, LILA, ORA)): flower(c, 640 + k * 118, 1180 + (k % 2) * 50, .78 * s_(pop(u, tw_ - .3 + k * .12)), t, col=col, stem=250 + 60 * (k % 2), ph=k)
        bee(c, 700, 720, .6, t); butterfly(c, 930, 690, .65, t, col=BLUE)
    tag(c, "SELTENER MÄHEN", 330, 600, pop(u, rel("seltener", "tipp") - .1), BLUE, size=58, ang=-4)
    tag(c, "WILDE ECKE", 800, 545, pop(u, tw_ - .1), RED, size=62, ang=4); tag(c, "DAS HILFT:", W / 2, 345, pop(u, .05), GRN, size=80, ang=-3)
    stage(c, .87 + .07 * prog(u, 0, d), "WAS DU TUN KANNST")


def urteil(c, u, d, t):
    th = rel("gefährlich", "urteil")
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), RED, size=60, ang=-3)
    verdict(c, "GEFÄHRLICH", W / 2, 560, u, th - .1)
    wenni(c, 290, 1100, .68, t, mood="schock", look=(1, 0)); bee(c, 780, 1090, 1.0, t, mood="schock", flip=True)
    stage(c, .94 + .06 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    K.cta(c, u, t, "FOLG MIR FÜR", "MEHR WAS-WENN!", "@WASWENN_DE")
    meadow(c, 1240); wenni(c, 300, 1070, .9, t, mood="froh", wave=1.0); bee(c, 790, 960, 1.15, t, flip=True); butterfly(c, 870, 1180, .7, t, col=LILA)


FN = {"hook": (hook, BG_MINT), "markt": (markt, BG_BLUE), "ernte": (ernte, BG_LILA), "schoko": (schoko, BG_MINT), "loop": (loop, BG_NAVY), "dung": (dung, BG_SUN),
      "tiere": (tiere, BG_LILA), "blueten": (blueten, BG_BLUE), "studie": (studie, BG_MINT), "tipp": (tipp, BG_SUN), "urteil": (urteil, BG_BLUE), "cta": (cta, BG_RED)}


def sfx_events():
    A = K.at
    return TM.whooshes() + [(A("verschwinden", "hook"), "pop_1"), (A("super", "hook") - .2, "ding_richtig"), (A("bleiben", "markt") - .1, "cash"), (A("bricht", "ernte"), "slide_whistle"),
        (A("also", "schoko") + .1, "fail_trombone"), (TM.st["loop"][0] + .05, "heartbeat"), (A("kot", "dung") - .1, "pop_2"), (A("monatelang", "dung") - .1, "buzzer_falsch"), (A("mistkäfer", "dung") - .2, "level_up"),
        (A("futter", "tiere") - .3, "stomach_growl"), (A("bestäubt", "blueten") - .4, "wind"), (A("drei", "studie") - .1, "impact"), (A("wilde", "tipp") - .1, "sparkle"),
        (A("gefährlich", "urteil"), "stempel"), (A("folg", "cta"), "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
