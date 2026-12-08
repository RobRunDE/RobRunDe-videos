import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"ZÄHNE", "DREI", "HART", "WORTWÖRTLICH", "STUNDEN", "BAKTERIEN", "PLAQUE", "BELAG", "MUNDGERUCH", "KOMISCH",
        "GEMEINSTE", "ZAHNSTEIN", "ZAHNARZTPRAXIS", "ZAHNFLEISCH", "ENTZÜNDEN", "BLUTET", "ROT", "ZURÜCK",
        "ZWEIMAL", "ZWEI", "MINUTEN", "FLUORID-ZAHNPASTA", "UNANGENEHM", "TESTEN", "AUSPROBIEREN"}
HOOK_COL = LILA


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def timeline(c, frac, label):
    progress_bar(c, frac, y=1640, col=LILA, label=None)


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN DU 3 TAGE", "DEINE ZÄHNE", "NICHT PUTZT?"], u, HOOK_COL, y=400, keyline=1)
    tooth(c, 700, 1050, 1.05, t, face="froh" if u < 2.5 else "schock")
    toothbrush(c, 230 - 400 * ease_out(prog(u, 1.0, 0.8)), 1200, 0.7, ang=-0.4, t=t)
    wenni(c, 260, 1130, 0.6, t, mood="neugierig" if u < 2.5 else "schock", look=(1, 0))
    tw_ = rel("ausprobieren", "hook", 4.0)
    warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2, 1640, pop(u, tw_ - .8), t)


def belag(c, u, d, t):
    ts = rel("stunden", "belag", .8)
    p = ease_in_out(prog(u, ts, 2.5))
    tooth(c, W / 2, 900, 1.35, t, plaque=p, face="froh" if p < .5 else "traurig")
    for k in range(7):
        a = k * 0.9 + t * 0.7; r = 380 + 30 * math.sin(t * 2 + k)
        germ(c, W / 2 + r * math.cos(a), 900 + r * 0.8 * math.sin(a), 34, t, ph=k, scale=pop(u, ts + k * .15))
    tag(c, "NACH WENIGEN STUNDEN", W / 2, 300, pop(u, ts - .2), RED, size=58)
    tag(c, "PLAQUE!", 820, 1240, pop(u, rel("das", "belag", 4.0) - .3), SUN, fg=NAVY, size=70, ang=5)
    timeline(c, 0.15 * prog(u, 0, d), "ZEITLEISTE")


def geruch(c, u, d, t):
    tooth(c, 380, 950, 1.0, t, plaque=1.0, face="eklig")
    tm = rel("mundgeruch", "geruch", 3.0)
    for k in range(3):
        stink_cloud(c, 700 + k * 90, 760 - k * 170, 0.9 - k * .15, t + k, a=prog(u, tm - .3 + k * .25, .4))
    wenni(c, 820, 1250, 0.6, t, mood="eklig", look=(-1, 0), tint="#E8FFD0")
    tag(c, "TAG 1–2", W / 2, 260, pop(u, 0.1), BLUE, size=72)
    tag(c, "MUNDGERUCH", 760, 480, pop(u, tm - .2), SICK, fg=NAVY, size=58, ang=4)
    tag(c, "SCHMECKT KOMISCH", W / 2, 1560, pop(u, rel("komisch", "geruch", 5.5) - .4), ORA, size=48, ang=-3)
    timeline(c, 0.15 + 0.25 * prog(u, 0, d), "ZEITLEISTE")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 620); c.rotate(math.radians(-4)); c.scale(s, s)
    burst(c, 10, 14, 360, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 360, 18, 0.82, t * 0.3); fill_keep(c, RED); stroke(c, NAVY, 12)
    ctext(c, "DAS GEMEINSTE", 0, -55, 74, WHITE, comic=True)
    ctext(c, "KOMMT NOCH…", 0, 50, 92, SUN, comic=True)
    c.restore()
    wenni(c, W / 2, 1180, 1.0, t, mood="denkt", look=(0, -1))


def stein(c, u, d, t):
    tg = rel("hart", "stein", 1.5)
    tt = ease_in_out(prog(u, tg - .3, 2.0))
    shake = math.sin(t * 50) * 6 * bump(u, tg, tg + .1, tg + .6)
    tooth(c, W / 2 + shake, 860, 1.3, t, plaque=1.0, tartar=tt, face="schock")
    tag(c, "TAG 3", W / 2, 230, pop(u, 0.05), RED, size=96, ang=-5)
    tz = rel("zahnstein", "stein", 3.0)
    tag(c, "ZAHNSTEIN!", 820, 1260, pop(u, tz - .2), "#8A6A2A", size=62, ang=6)
    tb = rel("zahnbürste", "stein", 5.5)
    if u > tb - .4:
        toothbrush(c, 300, 1330, 0.75, ang=-0.25, col=MINT, scrub=1.0 if u < tb + 1.4 else 0.0, t=t)
        if u > tb + .4:
            c.save(); c.translate(300, 1250); c.scale(pop(u, tb + .4), pop(u, tb + .4) + .01)
            c.move_to(-60, -60); c.line_to(60, 60); c.move_to(60, -60); c.line_to(-60, 60); stroke(c, NAVY, 30)
            c.move_to(-60, -60); c.line_to(60, 60); c.move_to(60, -60); c.line_to(-60, 60); stroke(c, RED, 16); c.restore()
    tag(c, "NUR DIE ZAHNARZTPRAXIS", W / 2, 1540, pop(u, rel("zahnarztpraxis", "stein", 7.5) - .5), BLUE, size=48)
    timeline(c, 0.4 + 0.25 * prog(u, 0, d), "ZEITLEISTE")


def zahnfleisch(c, u, d, t):
    te = rel("entzünden", "zahnfleisch", 2.0)
    g = ease_in_out(prog(u, te - .2, 2.0))
    tooth(c, W / 2, 820, 1.3, t, plaque=1.0, tartar=1.0, gum=g, face="traurig")
    tag(c, "NACH EIN PAAR TAGEN", W / 2, 230, pop(u, 0.05), ORA, size=60)
    for k, (wd, x, y, col) in enumerate((("ROT", 200, 1250, RED), ("GESCHWOLLEN", W / 2, 1560, ORA), ("BLUTET", 880, 1250, "#E8243C"))):
        tag(c, wd, x, y, pop(u, rel(["rot", "schwillt", "blutet"][k], "zahnfleisch", 3 + k) - .2), col, size=50, ang=(-5, 2, 5)[k])
    wenni(c, 900, 520, 0.45, t, mood="schock", look=(-1, 1))
    timeline(c, 0.65 + 0.2 * prog(u, 0, d), "ZEITLEISTE")


def twist(c, u, d, t):
    tg = rel("gute", "twist", .3)
    tz = rel("zweimal", "twist", 3.5)
    clean = ease_in_out(prog(u, rel("zurück", "twist", 2.5) - 1.0, 1.2))
    tooth(c, 330, 860, 1.0, t, plaque=1 - clean, tartar=0, gum=1 - clean, face="froh" if clean > .5 else "traurig", shine=clean)
    tag(c, "GUTE NACHRICHT!", W / 2, 230, pop(u, tg), GRN, size=78, ang=-3)
    toothbrush(c, 760, 760, 0.6, ang=0.5, col=BLUE, scrub=0.6 if u < tz else 0.0, t=t)
    toothpaste(c, 760, 1060, 0.85 * s_(pop(u, rel("fluorid-zahnpasta", "twist", 6.0) - .5)), ang=-0.1)
    big_number(c, "2× TÄGLICH", W / 2, 1240, 96, SUN, scale=pop(u, tz - .2))
    stopwatch(c, 880, 1560, 70, prog(u, rel("minuten", "twist", 5) - .5, 1.5), "2 MIN", t, col=LILA) if u > rel("minuten", "twist", 5) - .5 else None


def urteil(c, u, d, t):
    tg = rel("unangenehm", "urteil", .6)
    verdict(c, "UNANGENEHM", W / 2, 600, u, tg - .1)
    tooth(c, 760, 1200, 0.65, t, plaque=1.0, face="eklig")
    stink_cloud(c, 560, 1050, 0.6, t, a=prog(u, tg + .5))
    wenni(c, 280, 1180, 0.75, t, mood="eklig", look=(1, 0))
    tag(c, "AUCH FÜR DEINE NACHBARN", W / 2, 1640, pop(u, rel("neben", "urteil", 2.5) - .5), ORA, size=46, ang=-2)


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 520); c.scale(s, s)
    bubble_path(c, -430 + 10, -190 + 16, 860, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -430, -190, 860, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "WAS SOLL ICH ALS", 0, -80, 72, NAVY, out=None, drop=False)
    ctext(c, "NÄCHSTES TESTEN?", 0, 20, 84, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 340, 1080, 1.0, t, mood="froh", wave=1.0)
    tooth(c, 800, 1080, 0.6, t, face="froh", shine=1.0)
    tag(c, "SPEICHER DIR DAS!", W / 2, 1650, pop(u, 0.3), RED, size=56)


FN = {"hook": (hook, BG_MINT), "belag": (belag, BG_SUN), "geruch": (geruch, BG_LILA), "loop": (loop, BG_NAVY),
      "stein": (stein, BG_BLUE), "zahnfleisch": (zahnfleisch, BG_RED), "twist": (twist, BG_MINT), "urteil": (urteil, BG_LILA),
      "cta": (cta, BG_SUN)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(A("ausprobieren", "hook", 4) - .8, "buzzer_falsch"), (A("stunden", "belag", .8), "bubbles"),
           (A("plaque", "belag", 4.5) - .2, "pop_1"), (A("mundgeruch", "geruch", 3) - .2, "crowd_gasp"),
           (TM.st["loop"][0] + .05, "drumroll"), (A("hart", "stein", 1.5), "impact"),
           (A("zahnbürste", "stein", 5.5) - .3, "scratch"), (A("blutet", "zahnfleisch", 5) - .2, "boing"),
           (A("gute", "twist", .3), "sparkle"), (A("unangenehm", "urteil", .6), "stempel"), (A("testen", "cta", 3), "notification")]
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
