import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"MENSCHEN", "SPRINGEN", "MILLIARDEN", "KAPUTT", "NICHTS", "ORT", "LOS", "ANGELES", "DREI", "ZWEI", "EINS", "BEWEGT",
        "ATOMS", "ZURÜCK", "BILLIONEN", "SCHWERER", "BEBEN", "FÜNFZIGTAUSEND", "FESTIVALBESUCHER", "MINI-BEBEN", "SECHS",
        "PROBLEM", "STAU", "HARMLOS", "EGAL", "TEIL", "MITSPRINGEN"}
HOOK_COL = BLUE
K = Kit(TM, HOOK_COL); rel = K.rel; stage = K.stage


def hop(u, start, h=130, dur=.8):
    q = (u - start) / dur
    return h * 4 * q * (1 - q) if 0 < q < 1 else 0.0


def hook(c, u, d, t):
    ta = rel("acht", "hook"); td = rel("drei", "hook"); tk = rel("kaputt", "hook")
    j = hop(u % 1.5, .2, 80, .9) if u < td else hop(u, td + .15, 190, .9)
    sh = math.sin(t * 60) * 10 * bump(u, td + 1.0, td + 1.05, td + 1.5)
    globe(c, W / 2 + sh, 1010, 190, rot=t * .12, face="schock" if u > td else "froh", t=t)
    globe_people(c, W / 2 + sh, 1010, 196, t, 12, j, .5)
    hook_card(c, ["WAS WENN ALLE", "MENSCHEN", "GLEICHZEITIG SPRINGEN?"], u, HOOK_COL, y=420, keyline=1)
    wenni(c, 130, 1230, .38, t, mood="schock" if u > td else "neugierig", look=(1, -1))
    tag(c, "ÜBER 8 MILLIARDEN!", 280, 690, pop(u, ta - .3), RED, size=56, ang=-5)
    tag(c, "ERDE KAPUTT?", 800, 1290, pop(u, tk - .4), NAVY, size=58, ang=4)


def verteilt(c, u, d, t):
    ts = rel("springt", "verteilt"); tn = rel("nichts", "verteilt"); th = rel("heben", "verteilt")
    j = hop(u, ts - .1, 110) + hop(u, th - .1, 110)
    globe(c, W / 2, 830, 235, rot=t * .1, face="froh", t=t); globe_people(c, W / 2, 830, 241, t, 12, j, .58)
    if u > th - .2:
        g = ease_out(prog(u, th - .2, .5))
        for a in range(4):
            q = a * math.pi / 2 + math.pi / 4; r0, r1 = 225, 225 - 130 * g
            arrow(c, W / 2 + r0 * math.cos(q), 830 + r0 * math.sin(q), W / 2 + r1 * math.cos(q), 830 + r1 * math.sin(q), SUN, 18)
    tag(c, "VERSUCH 1: JEDER DA, WO ER STEHT", W / 2, 320, pop(u, .1), LILA, size=52, ang=-2)
    big_number(c, "FAST NICHTS!", W / 2, 450, 110, SUN, scale=pop(u, tn - .4), ang=3)
    tag(c, "HEBT SICH AUF", W / 2, 1270, pop(u, th - .1), NAVY, size=58, ang=-3)
    stage(c, .18 * prog(u, 0, d), "VERSUCH 1")


def ort(c, u, d, t):
    tl = rel("los", "ort"); t3 = rel("drei", "ort"); t2 = rel("zwei", "ort"); t1 = rel("eins", "ort")
    p = ease_in_out(prog(u, 0, 1.6))
    skyline(c, 960, t, col=MINT)
    c.rectangle(0, 960, W, 375); fill_keep(c, "#4CC38A"); stroke(c, NAVY, 10)
    crowd(c, -700 * (1 - p), W + 700 * (1 - p), 1010, t, 10, .8, rows=4, jump=hop(u, t1 + .2, 120, .9))
    tag(c, "VERSUCH 2: ALLE AN EINEN ORT!", W / 2, 320, pop(u, .1), LILA, size=52, ang=-2)
    tag(c, "FLÄCHE ≈ LOS ANGELES", W / 2, 440, pop(u, tl - .4) * (1 if u < t3 - .1 else 0), BLUE, size=54, ang=2)
    for s, a, b in (("3", t3, t2), ("2", t2, t1), ("1", t1, 99)):
        if a - .1 <= u < b - .1: big_number(c, s, W / 2, 660, 330, RED, scale=pop(u, a - .1, .25), ang=-5)
    stage(c, .18 + .17 * prog(u, 0, d), "VERSUCH 2")


def atom_(c, u, d, t):
    ta = rel("weniger", "atom"); tz = rel("rückt", "atom"); tb = rel("bewegt", "atom")
    off = 34 * ease_out(prog(u, tb - .2, .3)) * (1 - ease_in_out(prog(u, tz, .5)))
    c.save(); c.set_dash([22, 18]); c.arc(330, 780, 200, 0, 2 * math.pi); stroke(c, WHITE, 8); c.restore()
    globe(c, 330, 780 + off, 190, rot=t * .1, face="schock" if u < ta else "froh", t=t)
    globe_people(c, 330, 780 + off, 196, t, 7, 0 if u > .5 else 60, .5, spread=0)
    big_number(c, "SIE BEWEGT SICH!", W / 2, 350, 110, SUN, scale=pop(u, tb - .3), ang=-3)
    q = pop(u, ta - .1)
    if q > .01:
        atom(c, 800, 740, 1.05 * q, t); tag(c, "WENIGER ALS", 800, 960, q, RED, size=54, ang=-3); tag(c, "1 ATOM-BREITE", 800, 1060, pop(u, ta + .4), RED, size=58, ang=2)
    tag(c, "… UND WIEDER ZURÜCK", W / 2, 1250, pop(u, tz - .2), NAVY, size=58, ang=-2)
    stage(c, .35 + .15 * prog(u, 0, d), "DAS ERGEBNIS")


def warum(c, u, d, t):
    tz = rel("zehn", "warum"); p = ease_in_out(prog(u, .3, .8))
    L, R = balance(c, W / 2, 830, 1.0, -1.0 * p, t, SUN) or ((300, 900), (780, 900))
    globe(c, L[0], L[1] - 125, 115, rot=t * .1, face="froh", t=t)
    crowd(c, R[0] - 100, R[0] + 80, R[1] - 45, t, 4, .42)
    big_number(c, "> 10 BILLIONEN ×", W / 2, 370, 120, WHITE, scale=pop(u, tz - .3), ang=-3)
    tag(c, "SCHWERER ALS WIR ALLE", W / 2, 510, pop(u, rel("schwerer", "warum") - .3), RED, size=56, ang=2)
    stage(c, .50 + .12 * prog(u, 0, d), "DER GRUND")


def loop(c, u, d, t):
    sh = math.sin(t * 50) * 7
    c.save(); c.translate(sh, 0); boom(c, "ABER GANZ OHNE", "BEBEN", "GEHT'S NICHT …", t, u, RED); c.restore()
    wenni(c, W / 2 + sh, 1120, .62, t, mood="schock", look=(0, -1))


def beben(c, u, d, t):
    tf = rel("fünfzigtausend", "beben"); tg = rel("messgeräte", "beben"); ts = rel("stärke", "beben")
    a = clamp((u - tf) / .6) * (.45 + .55 * clamp((u - tg) / .5))
    seismograph(c, W / 2, 700, 1.15, t, amp=a)
    crowd(c, 0, W, 1110, t, 9, .85, rows=2, jump=max(0, hop(u % .95, 0, 75, .85)) if u > tf - .3 else 0)
    big_number(c, "50.000 SPRINGEN", W / 2, 340, 105, WHITE, scale=pop(u, tf - .2) * (1 if u < ts - .2 else 0), ang=-3)
    big_number(c, "STÄRKE 0,6", W / 2, 340, 140, SUN, scale=pop(u, ts - .2), ang=-3)
    tag(c, "MINI-BEBEN", 800, 930, pop(u, rel("mini-beben", "beben") - .2), RED, size=56, ang=4)
    stage(c, .62 + .16 * prog(u, 0, d), "DAS EXPERIMENT")


def danach(c, u, d, t):
    tm = rel("milliarden", "danach"); ts = rel("stau", "danach")
    tag(c, "DAS ECHTE PROBLEM:", W / 2, 320, pop(u, .2), NAVY, size=60, ang=-3)
    cols = (RED, BLUE, LILA, MINT, ORA, "#FFD43B")
    for r in range(4):
        y = 660 + r * 185; c.rectangle(0, y + 45, W, 66); fill_keep(c, "#4A4480"); stroke(c, NAVY, 8)
        for k in range(4):
            x = (k * 345 + (r % 2) * 170 + ((-1) ** r) * max(0, 1.6 - u) * 300) - 40
            c.save(); c.translate(x, y); c.scale((-1) ** r, 1); car(c, 0, 0, .46, t + k * .3, col=cols[(k * 2 + r) % 6], face="schock"); c.restore()
    tag(c, "ALLE WOLLEN HEIM!", W / 2, 445, pop(u, tm) * (1 if u < ts - .3 else 0), BLUE, size=58, ang=2)
    big_number(c, "MEGA-STAU!", W / 2, 460, 140, RED, scale=pop(u, ts - .3), ang=-4)
    stage(c, .78 + .14 * prog(u, 0, d), "DANACH")


def urteil(c, u, d, t):
    th = rel("harmlos", "urteil"); te = rel("egal", "urteil")
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), NAVY, size=60, ang=-3)
    verdict(c, "HARMLOS", W / 2, 520, u, th - .1)
    globe(c, 720, 1110, 150, rot=t * .1, face="froh", t=t); person_icon(c, 720, 1110 - 150 - 62 - abs(math.sin(t * 5)) * 70, .62, RED)
    wenni(c, 260, 1110, .55, t, mood="stolz", look=(1, 0))
    tag(c, "DER ERDE VÖLLIG EGAL", W / 2, 1300, pop(u, te - .6), BLUE, size=52, ang=-2)
    stage(c, .92 + .08 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    K.cta(c, u, t, "TEIL DAS MIT JEMANDEM,", "DER SOFORT", "MITSPRINGEN WÜRDE!")
    j = abs(math.sin(t * 4.5)) * 90
    wenni(c, 300, 1100 - j, .85, t, mood="froh", wave=1.0)
    for k, x in enumerate((640, 790, 940)): person_icon(c, x, 1200 - j, 1.35, CROWD_COLS[k])


FN = {"hook": (hook, BG_SUN), "verteilt": (verteilt, BG_BLUE), "ort": (ort, BG_SUN), "atom": (atom_, BG_LILA), "warum": (warum, BG_MINT),
      "loop": (loop, BG_NAVY), "beben": (beben, BG_BLUE), "danach": (danach, BG_SUN), "urteil": (urteil, BG_LILA), "cta": (cta, BG_RED)}


def sfx_events():
    A = K.at
    return TM.whooshes() + [(0.2, "riser"), (A("drei", "hook") + 1.0, "impact"), (A("nichts", "verteilt") - .3, "fail_trombone"),
        (A("drei", "ort") - .1, "pop_1"), (A("zwei", "ort") - .1, "pop_1"), (A("eins", "ort") - .1, "pop_2"), (A("eins", "ort") + .2, "boing"),
        (A("weniger", "atom") - .1, "sparkle"), (TM.st["loop"][0] + .05, "heartbeat"), (A("stärke", "beben") - .2, "ding_richtig"),
        (A("stau", "danach") - .3, "crowd_gasp"), (A("harmlos", "urteil"), "stempel"), (A("teil", "cta"), "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
