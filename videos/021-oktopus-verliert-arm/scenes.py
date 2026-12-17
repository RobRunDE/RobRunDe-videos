import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"OKTOPUS", "ARM", "VERLIERT", "WEITER", "SELTEN", "HÄLFTE", "VERLETZT", "SELBST", "AB", "ZAPPELT", "RÄUBER", "ABLENKEN", "KOPF", "NERVENZELLEN", "ARMEN", "LABOR", "STUNDE", "REAGIERT",
        "VERRÜCKT", "WÄCHST", "NACH", "KNUBBEL", "SAUGNÄPFE", "HUNDERTDREISSIG", "HUNDERTDREIßIG", "ARMSPITZE", "KOMPLETT", "SCHIEF", "IBIZA", "NEUN", "ARME", "HARMLOS", "TEIL", "HÄNDE"}
K = Kit(TM, MINT); rel = K.rel; stage = K.stage


def sea_bg(c, t, y=1250):
    bubbles(c, 120, 1150, t, n=5, spread=70); bubbles(c, 970, 1000, t + 1, n=5, spread=70); seabed(c, y, t)


def hook(c, u, d, t):
    tv = rel("verliert", "hook"); ts = rel("spoiler", "hook"); tw_ = rel("weiter", "hook"); seabed(c, 1270, t); bubbles(c, 980, 1150, t)
    off = prog(u, tv - .1, .3)
    octopus(c, 410, 940, .98, t, mood="froh" if off <= 0 else "schock", look=(1, .6) if off > 0 else (math.sin(t * 2), 0), cut={6: 1 - .78 * min(1, off * 3)} if off > 0 else None, knob=1 if off > 0 else 0)
    if off > 0:
        if off < 1: burst(c, 620, 1050, 150 * (1 - off) + 40, 10, .6); fill(c, hexc(WHITE, 1 - off))
        e = ease_out(prog(u, tv - .1, .7)); octo_arm(c, 620 + 160 * e, 1050 + 90 * e - 150 * math.sin(math.pi * e), .66, t, ang=-.25, speed=1.6 if u > ts else 1, face="froh" if u > ts + .5 else None, L=430)
    hook_card(c, ["WAS WENN EIN", "OKTOPUS EINEN", "ARM VERLIERT?"], u, MINT, y=400, keyline=2)
    tag(c, "ICH MACH WEITER!", 790, 890, pop(u, tw_ - .35), RED, size=52, ang=5)


def haeufig(c, u, d, t):
    th = rel("hälfte", "haeufig"); tv = rel("verletzt", "haeufig"); sea_bg(c, t)
    for k in range(6):
        x = 210 + (k % 3) * 330; y = 700 + (k // 3) * 330; q = pop(u, .1 + k * .08); hit = k in (0, 2, 3, 4)
        if q > .02: octopus(c, x, y, .4 * q, t + k * .7, mood="schock" if hit and u > th else "froh", cut={(6, 1, 2, 5)[k % 4]: .35} if hit and u > th - .1 else None, knob=1, col=OCTO if not hit or u < th else "#FF5C7A")
    tag(c, "GAR NICHT SELTEN", W / 2, 345, pop(u, .1) * (1 if u < th - .2 else 0), BLUE, size=80, ang=-3)
    big_number(c, "MEHR ALS DIE HÄLFTE!", W / 2, 330, 108, SUN, scale=pop(u, th - .1), ang=-3)
    tag(c, "ARM VERLETZT ODER AB", W / 2, 465, pop(u, tv - .1), RED, size=58, ang=-2)
    stage(c, .13 * prog(u, 0, d), "STUDIEN MIT WILDEN TIEREN")


def trick(c, u, d, t):
    ts = rel("selbst", "trick"); tz = rel("zappelt", "trick"); tr = rel("räuber", "trick"); sea_bg(c, t)
    flee = ease_in_out(prog(u, tr - .1, 1.0)); off = u > ts
    octopus(c, 320 - 150 * flee, 760 - 60 * flee, .72, t, mood="froh" if flee > .3 else "neutral", look=(1, 0), cut={6: .2} if off else None, knob=1)
    if off:
        e = ease_out(prog(u, ts, .6)); octo_arm(c, 470 + 60 * e, 850 + 250 * e, .78, t, ang=-.1, speed=1.9, L=470)
    shark(c, 1330 - 480 * ease_out(prog(u, .1, 1.2)) , 720 + 170 * ease_in_out(prog(u, tz, 1)), .62, t, mouth=.25 + .4 * abs(math.sin(t * 5)), flip=True, mood="ernst", tilt=-.28 * prog(u, tz, .8))
    big_number(c, "ARM AB – ABSICHTLICH!", W / 2, 345, 100, RED, scale=pop(u, ts - .1) * (1 if u < tz - .1 else 0), ang=-3)
    tag(c, "ABLENKUNG!", W / 2, 345, pop(u, rel("ablenken", "trick") - .3), GRN, size=96, ang=-3); tag(c, "ZAPPEL, ZAPPEL", 330, 1235, pop(u, tz), ORA, size=52, ang=-4)
    stage(c, .13 + .13 * prog(u, 0, d), "DER FLUCHT-TRICK")


def nerven(c, u, d, t):
    tn = rel("nervenzellen", "nerven"); tg = rel("gehirn", "nerven"); ta = rel("armen", "nerven")
    g = ease_in_out(prog(u, tn - .3, .8)); octopus(c, W / 2, 800, 1.22, t, mood="neutral" if u < tn - .4 else "froh", look=(0, -1 if u < tg + .4 else 1), glow=g)
    if u < tn - .4: wenni(c, 190, 1180, .5, t, mood="denkt", look=(1, -1))
    tag(c, "WIE GEHT DAS OHNE KOPF?", W / 2, 345, pop(u, .25) * (1 if u < tn - .5 else 0), BLUE, size=70, ang=-3)
    big_number(c, "ÜBER 50 % DER NERVEN", W / 2, 330, 105, SUN, scale=pop(u, tn - .2), ang=-3)
    tag(c, "… IN DEN ARMEN!", W / 2, 455, pop(u, ta - .2), RED, size=76, ang=-2)
    stage(c, .26 + .17 * prog(u, 0, d), "DENKENDE ARME?")


def labor(c, u, d, t):
    ts = rel("stunde", "labor"); tr = rel("reagiert", "labor")
    tank(c, 110, 620, 860, 600, t); octo_arm(c, 260, 930, .95, t, ang=-.15, speed=1 if u < tr else 2.4, amp=.6 if u < tr else .85, L=520, glow=.9 * prog(u, tr - .1, .3)); bubbles(c, 800, 1180, t, n=5, size=.9)
    stopwatch(c, 850, 590, 115, clamp(u / max(.1, ts)), "60 MIN", t)
    tag(c, "IM LABOR", 300, 345, pop(u, .05), BLUE, size=80, ang=-5); big_number(c, "NACH 1 STUNDE!", 500, 480, 112, SUN, scale=pop(u, ts - .1), ang=-3)
    stage(c, .43 + .1 * prog(u, 0, d), "ER ZUCKT NOCH")


def loop(c, u, d, t):
    boom(c, "UND JETZT WIRD'S", "RICHTIG", "VERRÜCKT …", t, u, LILA)
    octopus(c, 800, 1080, .46, t, mood="schock", cut={6: .25}, knob=1); wenni(c, 270, 1130, .6, t, mood="schock", look=(1, 0))


def wachsen(c, u, d, t):
    w = lambda x, a=0: TM.wt(x, TM.st["wachsen"][0] + a) - TM.st["wachsen"][0]
    tk = w("knubbel"); t3 = w("tagen") - .35; tw_ = w("wochen") - .3; ts = w("saugnäpfe"); th = rel("rund", "wachsen"); tf = rel("armspitze", "wachsen"); sea_bg(c, t, 1270)
    f = .34 + .1 * ease_in_out(prog(u, t3, .8)) + .2 * ease_in_out(prog(u, tw_, 1.2)) + .36 * ease_in_out(prog(u, th, tf - th + .4))
    octopus(c, 380, 850, 1.0, t, mood="froh" if u > tk else "neutral", look=(1, .5), cut={6: f}, knob=clamp(prog(u, t3 - .1, .4) * 1.4) * (1 - prog(u, tw_, .5)), highlight={6: "#FF5CA8"})
    # Lupe: Armspitze im Detail
    q = s_(pop(u, t3)); x, y = 800, 690; c.save(); c.translate(x, y); c.scale(q, q)
    c.arc(8, 12, 190, 0, 2 * math.pi); fill(c, NAVY); c.arc(0, 0, 185, 0, 2 * math.pi); fill(c, "#BDE8FF"); c.save(); c.arc(0, 0, 178, 0, 2 * math.pi); c.clip()
    L = 170 + 150 * prog(u, tw_, 1.2) * .6 + 130 * prog(u, th, 1.6); pts = [(-200 + L * i / 20, 30 - 40 * math.sin(i / 20 * 2 + t * 1.5) * i / 20) for i in range(21)]
    from waswenn_props import _tube, _suckers
    r1 = 66 - 42 * prog(u, tw_, 1.2); _tube(c, pts, 78, r1, "#FF5CA8" if u > t3 else OCTO, 12)
    if u < tw_ + .4: c.arc(pts[-1][0] + 18, pts[-1][1], 48 * (1 - prog(u, tw_, .4)) * pop(u, tk - .4) + .1, 0, 2 * math.pi); fill_keep(c, "#FFB3C9"); stroke(c, NAVY, 11)
    n = int(6 * prog(u, ts - .4, .9))
    for k in range(n): p = pts[4 + k * 3]; r = 24 - 2.6 * k; c.new_sub_path(); c.arc(p[0], p[1] + 22 - 2 * k, r, 0, 2 * math.pi); fill_keep(c, OCTO_L); stroke(c, NAVY, 6); c.new_sub_path(); c.arc(p[0], p[1] + 22 - 2 * k, r * .4, 0, 2 * math.pi); fill(c, hexc(NAVY, .5))
    c.restore(); c.arc(0, 0, 185, 0, 2 * math.pi); stroke(c, NAVY, 18); c.arc(0, 0, 185, 0, 2 * math.pi); stroke(c, WHITE, 7); c.restore()
    big_number(c, "ER WÄCHST NACH!", W / 2, 345, 125, SUN, scale=pop(u, rel("wächst", "wachsen") - .1) * (1 if u < t3 - .1 else 0), ang=-3)
    for a, b, s, col in ((t3, tw_ - .1, "TAG 3: KNUBBEL", RED), (tw_, th - .1, "WOCHE 3: SAUGNÄPFE", BLUE), (th, 99, "TAG 130: WIEDER DA!", GRN)): tag(c, s, W / 2, 360, pop(u, a) * (1 if u < b else 0), col, size=82, ang=-3)
    stage(c, .58 + .22 * prog(u, 0, d), "SO WÄCHST EIN ARM NACH")


def neun(c, u, d, t):
    ti = rel("ibiza", "neun"); tn = rel("neun", "neun"); sea_bg(c, t)
    octopus(c, W / 2, 800, 1.15, t, mood="froh" if u < tn - .2 else "schock", look=(1, .4), fork=7, highlight={"fork": RED})
    if u > ti - .3 and u < tn - .3:   # Kamera-Rahmen
        for sx in (-1, 1):
            for sy in (-1, 1): x, y = W / 2 + sx * 440, 870 + sy * 350; c.move_to(x, y - sy * 90); c.line_to(x, y); c.line_to(x - sx * 90, y)
        stroke(c, WHITE, 14)
        if (t * 2) % 1 < .6: c.arc(160, 575, 18, 0, 2 * math.pi); fill(c, RED)
        ctext(c, "REC", 240, 575, 48, WHITE, comic=True)
    tag(c, "MANCHMAL GEHT WAS SCHIEF", W / 2, 345, pop(u, .25) * (1 if u < ti - .3 else 0), ORA, size=68, ang=-3); tag(c, "VOR IBIZA", W / 2, 345, pop(u, ti - .2) * (1 if u < tn - .3 else 0), BLUE, size=90, ang=-3)
    big_number(c, "9 ARME!", W / 2, 350, 190, RED, scale=pop(u, tn - .15), ang=-4)
    stage(c, .8 + .12 * prog(u, 0, d), "ECHT PASSIERT")


def urteil(c, u, d, t):
    th = rel("harmlos", "urteil")
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), RED, size=60, ang=-3)
    verdict(c, "HARMLOS", W / 2, 560, u, th - .1); octopus(c, 700, 1060, .58, t, mood="froh", cut={6: .5}); wenni(c, 240, 1110, .62, t, mood="stolz", look=(1, 0))
    tag(c, "FÜR DEN OKTOPUS", W / 2, 1275, pop(u, rel("zumindest", "urteil")), GRN, size=56, ang=-2)
    stage(c, .92 + .08 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    K.cta(c, u, t, "TEIL DAS MIT JEMANDEM,", "DER MEHR HÄNDE", "BRAUCHT!"); octopus(c, 700, 1010, .72, t, mood="froh", look=(-1, 0)); wenni(c, 230, 1110, .68, t, mood="froh", wave=1.0)


FN = {"hook": (hook, BG_BLUE), "haeufig": (haeufig, BG_MINT), "trick": (trick, BG_BLUE), "nerven": (nerven, BG_NAVY), "labor": (labor, BG_LILA), "loop": (loop, BG_NAVY), "wachsen": (wachsen, BG_BLUE),
      "neun": (neun, BG_MINT), "urteil": (urteil, BG_LILA), "cta": (cta, BG_BLUE)}


def sfx_events():
    A = K.at; W3 = TM.st["wachsen"][0]
    return TM.whooshes() + [(A("verliert", "hook") - .1, "pop_1"), (A("weiter", "hook") - .3, "boing"), (A("hälfte", "haeufig") - .1, "impact"), (A("selbst", "trick"), "pop_2"), (A("zappelt", "trick"), "bubbles"),
        (A("nervenzellen", "nerven") - .3, "zap"), (A("stunde", "labor") - .6, "tick_tock"), (TM.st["loop"][0] + .05, "heartbeat"), (A("knubbel", "wachsen") - .1, "pop_1"), (A("saugnäpfe", "wachsen") - .1, "slide_whistle"),
        (A("armspitze", "wachsen"), "level_up"), (A("ibiza", "neun") - .1, "camera"), (A("neun", "neun") - .1, "crowd_gasp"), (A("harmlos", "urteil"), "stempel"), (A("hände", "cta") - .2, "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
