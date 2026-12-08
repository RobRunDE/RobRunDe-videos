import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"HAI", "SCHWIMMEN", "KIEMEN", "WASSER", "WEIẞE", "WEISSE", "MAKOHAI", "WALHAI", "MAUL", "SAUERSTOFF", "ERSTICKEN",
        "PROBLEM", "SCHWIMMBLASE", "LEBER", "ÖLIGE", "SCHWERER", "SINKEN", "WENDUNG", "MEISTEN", "AMMENHAI",
        "WANGENMUSKELN", "MEERESGRUND", "GEFÄHRLICH", "WENIGE", "TESTEN", "WAS-WENN"}
HOOK_COL = ORA


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def o2(c, frac, col=MINT):
    progress_bar(c, frac, x=60, y=1640, w=900, col=col if frac > .3 else RED, label=None)
    ctext(c, "O2", 1018, 1663, 42, WHITE, comic=True)


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN EIN HAI", "AUFHÖRT ZU", "SCHWIMMEN?"], u, HOOK_COL, y=400, keyline=1)
    bubbles(c, 200, 1500, t, n=7, spread=90)
    bubbles(c, 900, 1550, t + 1, n=6, spread=80)
    shark(c, W / 2 + 40 * math.sin(t * 1.3), 1030, 1.05, t, mouth=0.25, mood="froh" if u < 2.6 else "schock", tail_speed=1.0)
    wenni(c, 240, 1250, 0.5, t, mood="neugierig", look=(1, -1))
    tag(c, "KOMMT DRAUF AN!", 760, 1260, pop(u, rel("antwort", "hook", 3.0)), SUN, fg=NAVY, size=52, ang=4)


def kiemen(c, u, d, t):
    shark(c, 560, 900, 1.25, t, mouth=0.6, mood="froh", tail_speed=0.8)
    tk = rel("kiemen", "kiemen", 1.2)
    a = pop(u, tk - .2)
    if a > 0.01:
        c.save(); c.translate(720, 860); c.scale(a, a)
        c.arc(0, 0, 120, 0, 2 * math.pi); stroke(c, NAVY, 22); c.arc(0, 0, 120, 0, 2 * math.pi); stroke(c, SUN, 10); c.restore()
        tag(c, "KIEMEN", 720, 680, a, SUN, fg=NAVY, size=56)
    water_arrows(c, 0, 980, 1180, t, n=2, gap=60)
    tag(c, "WASSER MUSS STRÖMEN", W / 2, 260, pop(u, rel("ständig", "kiemen", 3.0) - .2), BLUE, size=58)
    o2(c, 1.0)


def weiss(c, u, d, t):
    names = [("weiße", "WEISSER HAI", SHARK, False), ("makohai", "MAKOHAI", "#4F6F9A", False), ("walhai", "WALHAI", "#5A6F8C", True)]
    for k, (w, lab, col, spots) in enumerate(names):
        tw_ = rel(w, "weiss", 0.5 + k)
        sc = s_(pop(u, tw_ - .15))
        y = 430 + k * 330
        x = 520 + 120 * math.sin(t * 1.5 + k)
        if sc > 0.01:
            shark(c, x, y, 0.62 * sc, t + k, mouth=0.9, mood="froh", tail_speed=1.5, col=col, spots=spots)
            tag(c, lab, 200 if k != 1 else 880, y - 140, sc, (RED, ORA, LILA)[k], size=44, ang=(-4, 4, -3)[k])
    tm = rel("maul", "weiss", 4.5)
    tag(c, "MAUL AUF!", W / 2, 1560, pop(u, tm - .3), SUN, fg=NAVY, size=58, ang=3)
    if u > rel("gedrückt", "weiss", 6.5) - .8:
        water_arrows(c, 0, W, 1240, t, n=1)
    o2(c, 1.0)


def stopp(c, u, d, t):
    th = rel("hören", "stopp", .2)
    stop = ease_out(prog(u, th, 0.6))
    shake = math.sin(t * 40) * 8 * bump(u, th, th + .1, th + .5)
    sink = 60 * ease_in_out(prog(u, th + .5, 3.0))
    shark(c, W / 2 + shake, 900 + sink, 1.2, t, mouth=0.05, mood="schock", tail_speed=max(0.05, 1 - stop))
    tag(c, "STOPP!", W / 2, 260, pop(u, th), RED, size=96, ang=-6)
    tag(c, "KEIN SAUERSTOFF", W / 2, 1240, pop(u, rel("sauerstoff", "stopp", 1.5) - .2), NAVY, size=56, ang=3)
    o2(c, 1 - 0.85 * prog(u, th + .3, d - th - .3))
    if u > rel("ersticken", "stopp", 3.0) - .3:
        wenni(c, 900, 560, 0.45, t, mood="schock", look=(-1, 1))


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 620); c.rotate(math.radians(3)); c.scale(s, s)
    burst(c, 10, 14, 360, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 360, 18, 0.82, t * 0.3); fill_keep(c, ORA); stroke(c, NAVY, 12)
    ctext(c, "PROBLEM", 0, -55, 80, WHITE, comic=True)
    ctext(c, "NUMMER 2…", 0, 50, 96, SUN, comic=True)
    c.restore()
    wenni(c, W / 2, 1180, 1.0, t, mood="denkt", look=(0, -1))


def sinken(c, u, d, t):
    tb = rel("schwimmblase", "sinken", 1.5)
    tl = rel("leber", "sinken", 3.5)
    ts = rel("sinken", "sinken", 8.0)
    fall = ease_in_out(prog(u, ts - .9, 1.6))
    seabed(c, 1520, t)
    shark(c, 560, 640 + 520 * fall, 0.95, t, mouth=0.1, mood="schock" if fall > 0.2 else "ernst", tail_speed=0.15, tilt=0.12 * fall)
    a = pop(u, tb - .2)
    if a > 0.01 and u < tl - .3:
        c.save(); c.translate(560, 640); c.scale(a, a)
        c.move_to(-70, -70); c.line_to(70, 70); c.move_to(70, -70); c.line_to(-70, 70); stroke(c, NAVY, 30)
        c.move_to(-70, -70); c.line_to(70, 70); c.move_to(70, -70); c.line_to(-70, 70); stroke(c, RED, 16); c.restore()
    tag(c, "KEINE SCHWIMMBLASE", W / 2, 230, pop(u, tb - .2), RED, size=58)
    if u > tl - .3 and u < ts - .6:
        oil_liver(c, 800, 1060, 0.75 * s_(pop(u, tl - .3)), t)
    tag(c, "SCHWERER ALS WASSER", W / 2, 360, pop(u, rel("schwerer", "sinken", 6.0) - .3), NAVY, size=48, ang=3)
    bubbles(c, 560, 600 + 520 * fall, t, n=5, spread=50)


def twist(c, u, d, t):
    seabed(c, 1290, t)
    tag(c, "DIE WENDUNG!", W / 2, 230, pop(u, 0.05), GRN, size=80, ang=-3)
    ta = rel("ammenhai", "twist", 4.0)
    tw_ = rel("wangenmuskeln", "twist", 5.5)
    pump = 0.15 + 0.25 * (0.5 + 0.5 * math.sin(t * 5)) if u > tw_ - .3 else 0.15
    shark(c, 520, 1150, 0.95 * s_(pop(u, ta - .5)), t, mouth=pump, mood="schlaf" if u > rel("entspannt", "twist", 8) - .3 else "froh",
          tail_speed=0.1, col="#C9A06A")
    tag(c, "AMMENHAI", 300, 900, pop(u, ta - .2), ORA, size=56, ang=-4)
    tag(c, "MEISTE HAIE: KEIN PROBLEM", W / 2, 420, pop(u, rel("meisten", "twist", 2.0) - .2), BLUE, size=50, ang=2)
    if u > tw_ - .3:
        tag(c, "PUMPT MIT DEN WANGEN", W / 2, 600, pop(u, tw_ - .3), SUN, fg=NAVY, size=50, ang=-2)
        bubbles(c, 820, 1080, t, n=6, spread=40, size=0.8)
    wenni(c, 880, 1640, 0.42, t, mood="froh", wave=1.0)


def urteil(c, u, d, t):
    tg = rel("gefährlich", "urteil", .8)
    verdict(c, "GEFÄHRLICH", W / 2, 600, u, tg - .1)
    shark(c, 720, 1180, 0.55, t, mouth=0.9, mood="schock", tail_speed=1.5)
    wenni(c, 230, 1180, 0.65, t, mood="schock", look=(1, 0))
    tag(c, "NUR FÜR WENIGE ARTEN", W / 2, 1600, pop(u, rel("wenige", "urteil", 2.5) - .4), GRN, size=50, ang=-2)


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 520); c.scale(s, s)
    bubble_path(c, -430 + 10, -190 + 16, 860, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -430, -190, 860, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "WAS SOLL ICH ALS", 0, -80, 72, NAVY, out=None, drop=False)
    ctext(c, "NÄCHSTES TESTEN?", 0, 20, 84, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 300, 1080, 0.95, t, mood="froh", wave=1.0)
    shark(c, 800, 1060, 0.45, t, mouth=0.4, mood="froh", flip=True)
    tag(c, "FOLG MIR FÜR MEHR WAS-WENN", W / 2, 1620, pop(u, 0.3), RED, size=46)


FN = {"hook": (hook, BG_BLUE), "kiemen": (kiemen, BG_MINT), "weiss": (weiss, BG_NAVY), "stopp": (stopp, BG_RED),
      "loop": (loop, BG_LILA), "sinken": (sinken, BG_BLUE), "twist": (twist, BG_MINT), "urteil": (urteil, BG_NAVY),
      "cta": (cta, BG_SUN)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.3, "bubbles"), (A("kiemen", "kiemen", 1.2) - .2, "pop_1"), (A("weiße", "weiss", .5) - .1, "splash"),
           (A("hören", "stopp", .2), "scratch"), (A("ersticken", "stopp", 3) - .2, "heartbeat"),
           (TM.st["loop"][0] + .05, "drumroll"), (A("sinken", "sinken", 8) - .3, "slide_whistle"),
           (A("ammenhai", "twist", 4) - .3, "sparkle"), (A("gefährlich", "urteil", .8), "stempel"), (A("testen", "cta", 3), "notification")]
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
