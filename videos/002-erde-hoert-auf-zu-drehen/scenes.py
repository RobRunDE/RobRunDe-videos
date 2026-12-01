import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"ERDE", "DREHEN", "ÄQUATOR", "TAUSENDSECHSHUNDERTSIEBZIG", "KILOMETERN", "LUFT", "VIERMAL", "STURM", "ANFANG",
        "OZEANE", "POLEN", "KONTINENT", "JAHR", "SONNE", "NACHT", "MOND", "MILLISEKUNDEN", "JAHRHUNDERT",
        "GEFÄHRLICH", "THEORIE", "TESTEN"}
HOOK_COL = BLUE


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stars(c, t, n=40, seed=3):
    import random
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.random() * W, rnd.random() * H; r = 2 + rnd.random() * 4
        a = 0.4 + 0.6 * abs(math.sin(t * 2 + i))
        c.arc(x, y, r, 0, 2 * math.pi); fill(c, (1, 1, 1, a * 0.8))


# ---------- Szenen ----------
def hook(c, u, d, t):
    stars(c, t)
    hook_card(c, ["WAS WENN DIE ERDE", "AUFHÖRT, SICH", "ZU DREHEN?"], u, HOOK_COL, y=420, keyline=1)
    tf = rel("festhalten", "hook", 4.0)
    globe(c, W / 2, 1120, 330, rot=t * 0.35, face="schock" if u > tf - .3 else None, t=t)
    # Wenni klammert sich oben an die Erde
    wob = math.sin(t * 9) * 4 * (u > tf - .3)
    wenni(c, W / 2 + wob, 760, 0.55, t, mood="schock" if u > tf - .3 else "neugierig", look=(0, 1))


def speed(c, u, d, t):
    stars(c, t, seed=5)
    globe(c, W / 2, 900, 360, rot=t * 0.9, t=t)
    # Äquator-Pfeil
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(W / 2 - 300, 900); c.curve_to(W / 2 - 100, 960, W / 2 + 100, 960, W / 2 + 320, 900); stroke(c, NAVY, 22)
    c.move_to(W / 2 - 300, 900); c.curve_to(W / 2 - 100, 960, W / 2 + 100, 960, W / 2 + 320, 900); stroke(c, SUN, 12)
    c.move_to(W / 2 + 290, 870); c.line_to(W / 2 + 340, 898); c.line_to(W / 2 + 296, 935); stroke(c, SUN, 12)
    tn = rel("tausendsechshundertsiebzig", "speed", 1.5)
    big_number(c, "1.670 KM/H", W / 2, 340, 130, SUN, scale=pop(u, tn - 0.3) * (1 + .02 * math.sin(t * 9)))
    tag(c, "AM ÄQUATOR", W / 2, 470, pop(u, rel("äquator", "speed", .4) - .1), RED, size=54)
    tm = rel("mitfliegt", "speed", 6.0)
    wenni(c, W / 2 + 230 * math.cos(t * 0.9 + 2), 1290, 0.5, t, mood="froh" if u > tm - 1.2 else "neugierig")
    tag(c, "DU MERKST NICHTS", 300, 1230, pop(u, tm - 1.4), MINT, size=44, ang=4)


def stop(c, u, d, t):
    ts = rel("stoppt", "stop", .2)
    br = ease_out(prog(u, ts, 0.5))
    shake = math.sin(t * 60) * 10 * bump(u, ts, ts + .2, ts + .8)
    globe(c, W / 2 + shake, 980, 330, rot=1.2, face="schock", t=t)
    tag(c, "STOPP!", W / 2, 230, pop(u, ts), RED, size=96, ang=-6)
    tl = rel("luft", "stop", 1.5)
    if u > tl - .3:
        wind_lines(c, -100, W + 200, [620, 700, 1180, 1270, 1330, 560], t, speed=1.6)
        wenni(c, 180 + 900 * clamp((u - tl) / 3.0), 1240 - 120 * math.sin(clamp((u - tl) / 3.0) * math.pi), 0.55, t,
              mood="schock", look=(1, 0), squish=0.08)
    tv = rel("viermal", "stop", 3.5)
    big_number(c, "4× SO SCHNELL", W / 2, 400, 104, SUN, scale=pop(u, tv - .2))
    tag(c, "WIE DER STÄRKSTE STURM", W / 2, 1640, pop(u, rel("sturm", "stop", 5.5) - .6), BLUE, size=46)


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 600); c.rotate(math.radians(4)); c.scale(s, s)
    burst(c, 10, 14, 360, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 360, 18, 0.82, t * 0.3); fill_keep(c, SUN); stroke(c, NAVY, 12)
    ctext(c, "DAS IST ERST", 0, -55, 78, WHITE, comic=True)
    ctext(c, "DER ANFANG…", 0, 50, 96, RED, comic=True)
    c.restore()
    wenni(c, W / 2, 1160, 1.0, t, mood="denkt", look=(0, -1))


def meer(c, u, d, t):
    tw = rel("ozeane", "meer", .4)
    wtr = ease_in_out(prog(u, tw, 2.6))
    globe(c, W / 2, 900, 380, rot=0.6, water=wtr, t=t)
    # Pfeile zu den Polen
    for sgn in (-1, 1):
        a = pop(u, tw + .3)
        if a > 0.01:
            c.save(); c.translate(W / 2 + 470, 900 + sgn * 160); c.scale(a, a * sgn)
            c.move_to(0, 60); c.line_to(0, -60); c.move_to(-34, -26); c.line_to(0, -64); c.line_to(34, -26)
            c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, NAVY, 26);
            c.move_to(0, 60); c.line_to(0, -60); c.move_to(-34, -26); c.line_to(0, -64); c.line_to(34, -26); stroke(c, OCEAN, 14)
            c.restore()
    tag(c, "OZEANE ZU DEN POLEN", W / 2, 330, pop(u, tw), BLUE, size=60)
    tk = rel("kontinent", "meer", 3.5)
    tag(c, "MEGA-KONTINENT", W / 2, 1360 - 90, pop(u, tk - .3), ORA, size=56, ang=3)
    wenni(c, 150, 1180, 0.45, t, mood="schock", look=(1, -1))


def tag_(c, u, d, t):
    tj = rel("jahr", "tag", 2.0)
    sun(c, 180, 360, 90, t)
    moon(c, 900, 360, 70, t)
    globe(c, W / 2, 760, 250, rot=0.3, night=1.0, t=t)
    calendar(c, W / 2, 1180, s_(pop(u, tj - .4)) * 0.9)
    ts = rel("sonne", "tag", 3.5); tn = rel("nacht", "tag", 4.5)
    tag(c, "½ JAHR HELL", 250, 1640, pop(u, ts - .2), SUN, fg=NAVY, size=46, ang=-4)
    tag(c, "½ JAHR DUNKEL", 830, 1640, pop(u, tn - .2), NAVY, size=46, ang=3)


def twist(c, u, d, t):
    stars(c, t, seed=8)
    tag(c, "ENTWARNUNG!", W / 2, 230, pop(u, 0.0), GRN, size=80, ang=-3)
    globe(c, 360, 820, 230, rot=t * 0.7, face="froh", t=t)
    tm = rel("mond", "twist", 2.5)
    mx = 820 + 20 * math.sin(t); moon(c, mx, 700, 110 * s_(pop(u, tm - .3)) + 1, t)
    # „Bremse“: Gummiband zwischen Mond und Erde
    if u > tm:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(560, 800); c.curve_to(650, 760 + 20 * math.sin(t * 6), 700, 740, mx - 100, 710); stroke(c, NAVY, 14)
        c.move_to(560, 800); c.curve_to(650, 760 + 20 * math.sin(t * 6), 700, 740, mx - 100, 710); stroke(c, RED, 7)
    tz = rel("millisekunden", "twist", 5.5)
    big_number(c, "+2 MILLISEKUNDEN", W / 2, 1110, 92, SUN, scale=pop(u, tz - .4))
    tag(c, "PRO JAHRHUNDERT", W / 2, 1230, pop(u, rel("jahrhundert", "twist", 6.5) - .3), BLUE, size=52)
    wenni(c, 880, 1640, 0.5, t, mood="froh", wave=1.0)


def urteil(c, u, d, t):
    tg = rel("gefährlich", "urteil", .5)
    verdict(c, "GEFÄHRLICH", W / 2, 600, u, tg - .1)
    globe(c, 760, 1180, 190, rot=1.0, face="schock", t=t)
    wenni(c, 290, 1150, 0.75, t, mood="schock", look=(1, 0))
    tag(c, "NUR IN DER THEORIE", W / 2, 1650, pop(u, rel("theorie", "urteil", 2.5) - .4), GRN, size=50, ang=-2)


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 520); c.scale(s, s)
    bubble_path(c, -430 + 10, -190 + 16, 860, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -430, -190, 860, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "WAS SOLL ICH ALS", 0, -80, 72, NAVY, out=None, drop=False)
    ctext(c, "NÄCHSTES TESTEN?", 0, 20, 84, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 380, 1080, 1.0, t, mood="froh", wave=1.0)
    globe(c, 800, 1060, 150, rot=t * .5, face="froh", t=t)
    tag(c, "TEIL DAS MIT EINEM BESSERWISSER", W / 2, 1650, pop(u, 0.6), RED, size=42)


FN = {"hook": (hook, BG_LILA), "speed": (speed, BG_NAVY), "stop": (stop, BG_BLUE), "loop": (loop, BG_RED),
      "meer": (meer, BG_MINT), "tag": (tag_, BG_SUN), "twist": (twist, BG_NAVY), "urteil": (urteil, BG_LILA), "cta": (cta, BG_BLUE)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(A("festhalten", "hook", 4) - .1, "boing"), (A("tausendsechshundertsiebzig", "speed", 1.5) - .2, "impact"),
           (A("stoppt", "stop", .2) - .05, "scratch"), (A("luft", "stop", 1.5), "wind"),
           (TM.st["loop"][0] + .05, "drumroll"), (A("ozeane", "meer", .4), "bubbles"),
           (A("jahr", "tag", 2) - .2, "pop_1"), (A("mond", "twist", 2.5) - .1, "zap"),
           (A("gefährlich", "urteil", .5), "stempel"), (A("testen", "cta", 3), "notification")]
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
