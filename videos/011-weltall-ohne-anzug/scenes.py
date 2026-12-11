import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"WELTALL", "RAUMANZUG", "EXPLODIERST", "GEFRIERST", "NEIN", "SCHRÄGER", "SEKUNDE", "NULL", "AUSATMEN",
        "LUNGE", "REISSEN", "REIßEN", "SPUCKE", "ZUNGE", "BLUBBERN", "LUFTDRUCK", "SIEDET", "SCHWILLT", "HAUT",
        "PLATZEN", "PROBLEM", "SAUERSTOFF", "BLUT", "ZEHN", "FÜNFZEHN", "BEWUSSTLOS", "KÄLTE", "LANGSAM", "VAKUUM",
        "SONNE", "HUNDE", "NEUNZIG", "ZWEI", "MINUTEN", "TÖDLICH", "GEFÄHRLICH", "AUSPROBIEREN", "EXPLODIERT"}
HOOK_COL = BLUE


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stage(c, frac, label):
    progress_bar(c, frac, y=1640, col=BLUE)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


def space(c, t, rim=True):
    starfield(c, t, a=.8, y1=1300)
    if rim:
        c.save(); c.rectangle(0, 0, W, 1330); c.clip(); planet_rim(c, t, y=1240); c.restore()
        c.move_to(0, 1330); c.line_to(W, 1330); stroke(c, NAVY, 10)


def floater(c, x, y, s, t, mood="neugierig", tint=WHITE, squish=0.0, look=(0, 0)):
    c.save(); c.translate(x, y); c.rotate(math.sin(t * .8) * .25); wenni(c, 0, 0, s, t, mood=mood, look=look, squish=squish, tint=tint); c.restore()


def no_x(c, x, y, r, p):
    if p <= 0: return
    for (a, b) in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
        c.move_to(x + a[0] * r * p, y + a[1] * r * p); c.line_to(x + b[0] * r * p, y + b[1] * r * p)
    stroke(c, NAVY, 30);
    for (a, b) in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
        c.move_to(x + a[0] * r * p, y + a[1] * r * p); c.line_to(x + b[0] * r * p, y + b[1] * r * p)
    stroke(c, RED, 16)


# ---------- Szenen ----------
def hook(c, u, d, t):
    space(c, t)
    hook_card(c, ["WAS WENN DU IM", "WELTALL", "OHNE ANZUG WÄRST?"], u, HOOK_COL, y=340, keyline=1)
    te = rel("explodierst", "hook", 3.5); tg = rel("gefrierst", "hook", 4.7); tb = rel("beides", "hook", 6.2)
    space_helmet(c, 820 + u * 12, 820 - u * 6, 110, t)
    floater(c, 380, 900, 0.62, t, mood="schock" if u > te - .2 else "neugierig", look=(1, -1))
    tag(c, "EXPLODIEREN?", 330, 660, pop(u, te - .3), RED, size=52, ang=-5)
    tag(c, "SOFORT GEFRIEREN?", 720, 1080, pop(u, tg - .3), BLUE, size=48, ang=4)
    if u > tb - .2:
        no_x(c, 330, 660, 70, ease_out(prog(u, tb - .2, .3)))
        no_x(c, 720, 1080, 70, ease_out(prog(u, tb, .3)))
        tag(c, "BEIDES NEIN!", W / 2, 1230, pop(u, tb), SUN, fg=NAVY, size=60, ang=-3)


def ausatmen(c, u, d, t):
    ta = rel("ausatmen", "ausatmen", 2.4); tl = rel("anhält", "ausatmen", 4.2); tr = rel("reißen", "ausatmen", 5.5)
    infl = 0.0 if u < tl - .3 else ease_out(prog(u, tl - .3, 1.0))
    lungs(c, W / 2, 800, 1.5, t, inflate=infl, burst_=pop(u, tr - .3))
    tag(c, "SEKUNDE 0", W / 2, 320, pop(u, 0.1), NAVY, size=64, ang=-3)
    tag(c, "SOFORT AUSATMEN!", W / 2, 450, pop(u, ta - .4), GRN, size=58, ang=3)
    if u > tl - .3:
        tag(c, "LUFT ANHALTEN = GEFAHR", W / 2, 1180, pop(u, tl - .3), RED, size=48, ang=-2)
    stage(c, 0.1 * prog(u, 0, d), "SEKUNDE 0")


def spucke(c, u, d, t):
    tb = rel("blubbern", "spucke", 2.0); tl = rel("luftdruck", "spucke", 3.0)
    tongue_bubbles(c, W / 2, 780, 1.8, t, amt=clamp(prog(u, tb - 1.0, 1.2)))
    tag(c, "SPUCKE AUF DER ZUNGE", W / 2, 320, pop(u, 0.3), NAVY, size=54, ang=-3)
    big_number(c, "BLUBB!", 840, 520, 110, SUN, scale=pop(u, tb - .3), ang=8)
    tag(c, "KEIN LUFTDRUCK", 300, 1110, pop(u, tl - .3), BLUE, size=48, ang=-4)
    tag(c, "= WASSER SIEDET", 720, 1220, pop(u, tl + .3), RED, size=48, ang=3)
    stage(c, 0.1 + 0.15 * prog(u, 0, d), "DIE ERSTEN SEKUNDEN")


def schwellen(c, u, d, t):
    ts = rel("schwillt", "schwellen", .8); th = rel("haut", "schwellen", 2.0); tp = rel("platzen", "schwellen", 3.3)
    sw = ease_out(prog(u, ts - .2, 1.2)) * (1 - .3 * ease_in_out(prog(u, th, .6)))
    space(c, t, rim=False)
    floater(c, W / 2, 760, 0.95 + 0.35 * sw, t, mood="schock", squish=-0.05 * sw, look=(0, -1))
    tag(c, "SCHWILLT AN", 300, 330, pop(u, ts - .3), ORA, size=60, ang=-4)
    tag(c, "HAUT HÄLT DICH ZUSAMMEN", W / 2, 1120, pop(u, th - .3), GRN, size=48, ang=2)
    a = pop(u, tp - .2)
    if a > .01:
        c.save(); c.translate(830, 400); c.scale(a, a); c.rotate(math.radians(8))
        burst(c, 6, 8, 160, 12, .72, t * .4); fill(c, NAVY)
        burst(c, 0, 0, 160, 12, .72, t * .4); fill_keep(c, RED); stroke(c, NAVY, 8)
        ctext(c, "PLATZEN?", 0, -22, 44, WHITE, comic=True)
        ctext(c, "NEIN!", 0, 34, 56, SUN, comic=True)
        c.restore()
    stage(c, 0.25 + 0.15 * prog(u, 0, d), "DER KÖRPER")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    space(c, t, rim=False)
    c.save(); c.translate(W / 2, 540); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, 390, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 390, 18, 0.82, t * 0.3); fill_keep(c, BLUE); stroke(c, NAVY, 12)
    ctext(c, "DAS GRÖSSTE PROBLEM", 0, -55, 62, WHITE, comic=True)
    ctext(c, "SPÜRST DU KAUM …", 0, 50, 78, SUN, comic=True)
    c.restore()
    wenni(c, W / 2, 1160, 0.7, t, mood="denkt", look=(0, -1))


def sauerstoff(c, u, d, t):
    ts = rel("sauerstoff", "sauerstoff", .5); tz = rel("zehn", "sauerstoff", 2.3); tb = rel("bewusstlos", "sauerstoff", 3.9)
    space(c, t, rim=False)
    gone = prog(u, ts, 3.5)
    grey = ease_in_out(prog(u, tb - .4, .8))
    floater(c, 330, 830, 0.7, t, mood="denkt" if grey > .5 else "schock", tint=_mix(WHITE, "#AEB7C9", grey))
    for k in range(9):
        ph = (t * .5 + k * .11) % 1.0
        if ph > gone + .2: continue
        x = 330 + math.cos(k * 2.4) * (120 + 380 * ph); y = 820 + math.sin(k * 2.4) * (100 + 300 * ph)
        c.arc(x, y, 34, 0, 2 * math.pi); fill_keep(c, hexc("#9FD8FF", 1 - ph * .6)); stroke(c, NAVY, 6)
        ctext(c, "O2", x, y, 30, NAVY, out=None, comic=True, drop=False)
    tag(c, "SAUERSTOFF ENTWEICHT", W / 2, 320, pop(u, ts - .3), LILA, size=52, ang=-3)
    sec = clamp((u - tz + .3) / 2.0) * 15
    if u > tz - .3:
        stopwatch(c, 800, 760, 140, sec / 15, f"{int(sec)} S", t, col=RED)
        tag(c, "10–15 SEKUNDEN", 800, 1000, pop(u, tz - .3), RED, size=50, ang=3)
    tag(c, "BEWUSSTLOS", 330, 1150, pop(u, tb - .3), NAVY, size=58, ang=-3)
    stage(c, 0.4 + 0.2 * prog(u, 0, d), "DER SAUERSTOFF")


def kaelte(c, u, d, t):
    tl = rel("langsam", "kaelte", 1.2); ts = rel("sonne", "kaelte", 6.3); tv = rel("vakuum", "kaelte", 2.3)
    space(c, t, rim=False)
    thermometer(c, 230, 760, 1.4, level=0.7 - 0.12 * prog(u, 0, d), col=RED)
    tag(c, "KÄLTE?", 260, 330, pop(u, 0.2), BLUE, size=60, ang=-4)
    tag(c, "KOMMT LANGSAM", 280, 1120, pop(u, tl - .3), BLUE, size=50, ang=3)
    if u > tv - .3:
        tag(c, "VAKUUM ISOLIERT", 720, 460, pop(u, tv - .3), MINT, fg=NAVY, size=46, ang=3)
    a = pop(u, ts - .6)
    if a > .01:
        c.save(); c.translate(860, 260); c.scale(a, a); sun(c, 0, 0, 100, t); c.restore()
        for k in range(3):
            light_ray(c, 820, 330, 640 - k * 40, 760 + k * 40, prog(u, ts - .3 + k * .1, .5), col=SUN, w=20)
    sun_p = ease_in_out(prog(u, ts, 1.0))
    floater(c, 640, 860, 0.55, t, mood="schock" if sun_p > .3 else "denkt", tint=_mix(WHITE, "#FF9AA8", sun_p))
    if sun_p > 0: tag(c, "SONNENBRAND!", 680, 1150, pop(u, ts + .3), RED, size=52, ang=-3)
    stage(c, 0.6 + 0.2 * prog(u, 0, d), "KÄLTE & SONNE")


def rettung(c, u, d, t):
    tn = rel("neunzig", "rettung", 2.8); tz = rel("zwei", "rettung", 4.4); tt = rel("tödlich", "rettung", 5.5)
    tag(c, "TIERVERSUCHE 1960ER", W / 2, 320, pop(u, 0.2), NAVY, size=54, ang=-3)
    sec = clamp((u - tn + .3) / 1.5) * 90 if u < tz - .3 else 90 + clamp((u - tz + .3) / 1.0) * 30
    stopwatch(c, W / 2, 760, 220, sec / 120, f"{int(sec)} S", t, col=GRN if sec <= 90 else RED)
    tag(c, "BIS 90 S ÜBERLEBT", 300, 1110, pop(u, tn - .3), GRN, size=48, ang=-4)
    tag(c, "~2 MIN: TÖDLICH", 780, 1210, pop(u, tt - .4), RED, size=50, ang=3)
    stage(c, 0.8 + 0.2 * prog(u, 0, d), "WIE LANGE?")


def urteil(c, u, d, t):
    tg = rel("gefährlich", "urteil", 1.0); tb = rel("ausprobieren", "urteil", 2.3)
    verdict(c, "GEFÄHRLICH", W / 2, 540, u, tg - .1)
    warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2, 960, pop(u, rel("bitte", "urteil", 1.8) - .3), t)
    space_helmet(c, 820, 1180, 90, t)
    wenni(c, 270, 1160, 0.45, t, mood="schock", look=(1, -1))


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    starfield(c, t, a=.8, y1=1300)
    c.save(); c.translate(W / 2, 470); c.scale(s, s)
    bubble_path(c, -470 + 10, -190 + 16, 940, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -470, -190, 940, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "TEIL DAS MIT JEMANDEM,", 0, -80, 58, HOOK_COL, out=NAVY, ow=7, drop=False)
    ctext(c, "DER GLAUBT, MAN", 0, 5, 60, NAVY, out=None, drop=False)
    ctext(c, "EXPLODIERT IM ALL!", 0, 85, 64, RED, out=None, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    space_helmet(c, 790, 1040, 120, t)


FN = {"hook": (hook, BG_NAVY), "ausatmen": (ausatmen, BG_BLUE), "spucke": (spucke, BG_RED), "schwellen": (schwellen, BG_LILA),
      "loop": (loop, BG_NAVY), "sauerstoff": (sauerstoff, BG_LILA), "kaelte": (kaelte, BG_NAVY), "rettung": (rettung, BG_SUN),
      "urteil": (urteil, BG_RED), "cta": (cta, BG_NAVY)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("beides", "hook", 6.2) - .2, "buzzer_falsch"), (A("reißen", "ausatmen", 5.5) - .3, "impact"),
           (A("blubbern", "spucke", 2.0) - .3, "bubbles"), (A("platzen", "schwellen", 3.3) - .2, "boing"),
           (TM.st["loop"][0] + .05, "heartbeat"), (A("zehn", "sauerstoff", 2.3) - .3, "tick_tock"),
           (A("sonne", "kaelte", 6.3) - .3, "zap"), (A("tödlich", "rettung", 5.5) - .3, "impact"),
           (A("gefährlich", "urteil", 1.0), "stempel"), (A("teil", "cta", .3), "notification")]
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
