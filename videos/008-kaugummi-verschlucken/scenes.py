import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"KAUGUMMI", "VERSCHLUCKST", "SIEBEN", "JAHRE", "MAGEN", "MYTHOS", "VERKLEBEN", "ZUCKER", "AROMA",
        "FARBSTOFFE", "VERDAUT", "KAUMASSE", "KUNSTSTOFF", "ABBAUEN", "REST", "DARM", "ZWEI", "TAGEN", "DRAUSSEN",
        "DRAUßEN", "UNVERÄNDERT", "SEHR", "VIELE", "STÄNDIG", "KLUMPEN", "VERSTOPFEN", "SELTEN", "KINDER",
        "KLEINKINDER", "FÜNFTAUSENDSIEBENHUNDERT", "DÄNEMARK", "BIRKENPECH", "HARMLOS", "AUSPROBIEREN", "FOLG",
        "WAS-WENN"}
HOOK_COL = RED


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stage(c, frac, label):
    progress_bar(c, frac, y=1640, col=RED)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


def mouth(c, x, y, s, open_=1.0):
    """Großer Comic-Mund (schluckt)."""
    c.save(); c.translate(x, y); c.scale(s, s * (0.35 + 0.65 * open_))
    c.save(); c.scale(1.5, 1); c.arc(8, 12, 110, 0, 2 * math.pi); c.restore(); fill(c, NAVY)
    c.save(); c.scale(1.5, 1); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore(); fill_keep(c, "#8B1E3F"); stroke(c, NAVY, 12)
    c.save(); c.scale(1.5, 1); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore(); c.save(); c.clip()
    c.save(); c.scale(1.2, .6); c.arc(0, 150, 90, 0, 2 * math.pi); c.restore(); fill(c, "#FF6F91")
    rrect(c, -120, -120, 240, 40, 10); fill(c, WHITE)
    c.restore(); c.restore()


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN DU EINEN", "KAUGUMMI", "VERSCHLUCKST?"], u, HOOK_COL, y=360, keyline=1)
    t7 = rel("sieben", "hook", 3.9)
    gum_stick(c, 560, 860, 1.25, t, ang=-.15 + math.sin(t * 2) * .05, face="schock" if u > t7 - .3 else "froh",
              look=(1, 0), wrapped=1.0 - prog(u, 1.2, .6))
    wenni(c, 210, 1170, 0.5, t, mood="schock" if u > t7 - .3 else "neugierig", look=(1, -0.5))
    a = pop(u, t7 - .3)
    if a > .01:
        c.save(); c.translate(780, 1150); c.scale(a, a); c.rotate(math.radians(5))
        burst(c, 8, 10, 190, 14, 0.78, t * .4); fill(c, NAVY)
        burst(c, 0, 0, 190, 14, 0.78, t * .4); fill_keep(c, SUN); stroke(c, NAVY, 10)
        ctext(c, "7 JAHRE", 0, -28, 66, RED, out=NAVY, ow=7, comic=True)
        ctext(c, "IM MAGEN?", 0, 40, 46, NAVY, out=None, comic=True, drop=False)
        c.restore()


def mythos(c, u, d, t):
    tm = rel("mythos", "mythos", 3.0); tv = rel("verkleben", "mythos", 4.7)
    calendar(c, W / 2, 760, 1.15, top="IM MAGEN", big="7", sub="JAHRE?")
    p = prog(u, tm - .2, .25)
    if p > 0:
        sc = 1.8 - .8 * ease_out(p)
        c.save(); c.translate(W / 2, 760); c.rotate(math.radians(-12)); c.scale(sc, sc)
        rrect(c, -250, -75, 500, 150, 20); fill_keep(c, hexc(WHITE, .92)); stroke(c, RED, 14)
        ctext(c, "MYTHOS!", 0, 0, 100, RED, out=None, comic=True, drop=False)
        c.restore()
    a = pop(u, tv - .3)
    if a > .01:
        tag(c, "VERKLEBT DEN MAGEN? NEIN!", W / 2, 1200, a, BLUE, size=46, ang=2)
    tag(c, "ERSTMAL:", 260, 330, pop(u, 0.05), NAVY, size=58, ang=-5)
    wenni(c, 900, 420, 0.38, t, mood="stolz" if u > tm else "denkt", look=(-1, 0))


def magen(c, u, d, t):
    stomach_organ(c, W / 2, 870, 1.15, t, face="froh", glow=.5 + .5 * math.sin(t * 3))
    items = (("ZUCKER", "zucker", 260, 420, SUN, NAVY), ("AROMA", "aroma", 820, 420, MINT, NAVY),
             ("FARBSTOFFE", "farbstoffe", W / 2, 300, LILA, WHITE))
    for k, (s, w, x, y, bg, fg) in enumerate(items):
        tw_ = rel(w, "magen", .3 + k * .6)
        a = pop(u, tw_ - .3)
        # fliegt in den Magen
        f = ease_in_out(prog(u, tw_ + .6, .8))
        tag(c, s, x + (W / 2 - x) * f, y + (870 - y) * f, a * (1 - .7 * f), bg, fg=fg, size=50, ang=(-1) ** k * 4)
    tv = rel("verdaut", "magen", 1.8)
    tag(c, "WIRD VERDAUT!", W / 2, 1220, pop(u, tv - .3), GRN, size=54, ang=-2)
    stage(c, 0.25 * prog(u, 0, d), "STUFE 1: DER MAGEN")


def base(c, u, d, t):
    tk = rel("kaumasse", "base", .4); tks = rel("kunststoff", "base", 2.6); tab = rel("abbauen", "base", 4.6)
    stomach_organ(c, 330, 900, 0.75, t, face="denkt" if u < tab - .3 else "schock")
    gum_stick(c, 330, 950, 0.5, t, chewed=1.0, face="froh", look=(1, 0))
    tag(c, "KAUMASSE", 760, 360, pop(u, tk - .3), NAVY, size=64, ang=-4)
    a = pop(u, tks - .3)
    if a > .01:
        c.save(); c.translate(760, 640); c.scale(a, a); c.rotate(math.radians(3))
        panel(c, -230, -110, 460, 220, WHITE, r=30, ow=10, dy=12)
        ctext(c, "KUNSTSTOFF", 0, -32, 70, BLUE, out=NAVY, ow=6, comic=True)
        ctext(c, "(z. B. Polyvinylacetat)", 0, 50, 34, NAVY, out=None, drop=False)
        c.restore()
    b = pop(u, tab - .3)
    if b > .01:
        c.save(); c.translate(760, 1000); c.scale(b, b); c.rotate(math.radians(-5))
        burst(c, 8, 10, 200, 14, 0.75, t * .4); fill(c, NAVY)
        burst(c, 0, 0, 200, 14, 0.75, t * .4); fill_keep(c, RED); stroke(c, NAVY, 10)
        ctext(c, "UNVERDAULICH!", 0, 0, 54, WHITE, comic=True)
        c.restore()
    stage(c, 0.25 + 0.25 * prog(u, 0, d), "STUFE 2: DIE KAUMASSE")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 600); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, 380, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 380, 18, 0.82, t * 0.3); fill_keep(c, LILA); stroke(c, NAVY, 12)
    ctext(c, "UND WAS PASSIERT", 0, -55, 70, WHITE, comic=True)
    ctext(c, "MIT DEM REST?", 0, 50, 88, SUN, comic=True)
    c.restore()
    wenni(c, 300, 1160, 0.8, t, mood="denkt", look=(1, -1))
    gum_stick(c, 790, 1120, 0.6, t, chewed=1.0, face="schock", look=(-1, -1))


def reise(c, u, d, t):
    td = rel("darm", "reise", 1.6); tt = rel("tagen", "reise", 4.0); tu = rel("unverändert", "reise", 6.0)
    intestine(c, W / 2, 900, 1.0, t)
    f = ease_in_out(prog(u, 0.2, max(.5, d - 0.6)))
    gx, gy = intestine_point(W / 2, 900, 1.0, f)
    gum_stick(c, gx, gy - 4, 0.42, t * 2, chewed=1.0, face="froh", look=(1, 0))
    tag(c, "DURCH DEN DARM", W / 2, 330, pop(u, td - .3), RED, size=60, ang=-3)
    a = pop(u, tt - .3)
    if a > .01:
        c.save(); c.translate(860, 470); c.scale(a, a)
        stopwatch(c, 0, 0, 110, ease_out(prog(u, tt, 1.0)), "", t, col=BLUE)
        c.restore()
        tag(c, "CA. 1-2 TAGE", 360, 490, a, BLUE, size=58, ang=3)
    tag(c, "FAST UNVERÄNDERT!", W / 2, 1250, pop(u, tu - .4), GRN, size=58, ang=-2)
    stage(c, 0.5 + 0.25 * prog(u, 0, d), "STUFE 3: DIE REISE")


def gefahr(c, u, d, t):
    tv = rel("viele", "gefahr", 1.8); tkl = rel("klumpen", "gefahr", 4.6); ts = rel("selten", "gefahr", 6.8)
    tkk = rel("kleinkinder", "gefahr", 8.6)
    if u < tkk - .4:
        n = int(1 + 7 * prog(u, tv - .3, 1.2))
        for k in range(n):
            ang = k * 2.4
            r = 150 * (1 - .75 * prog(u, tkl - .3, .6))
            gum_stick(c, 540 + r * math.cos(ang), 820 + r * .7 * math.sin(ang), 0.6, t + k, ang=ang, chewed=1.0,
                      face=None)
        tag(c, "SEHR VIELE / STÄNDIG", W / 2, 330, pop(u, tv - .3), ORA, size=58, ang=-3)
        tag(c, "KLUMPEN: DARM ZU!", W / 2, 1180, pop(u, tkl - .3), RED, size=46, ang=2)
        tag(c, "SELTEN", 220, 520, pop(u, ts - .3), GRN, size=56, ang=-6)
        wenni(c, 880, 560, 0.5, t, mood="schock", look=(-1, 1))
    else:
        a = pop(u, tkk - .3)
        warn_panel(c, "KLEINKINDER: KEIN KAUGUMMI", W / 2, 520, a, t)
        gum_stick(c, W / 2, 880, 0.9, t, face="schock", wrapped=1.0)
        c.save(); c.translate(W / 2, 880); c.scale(s_(a), s_(a))
        c.arc(0, 0, 240, 0, 2 * math.pi); stroke(c, NAVY, 40); c.arc(0, 0, 240, 0, 2 * math.pi); stroke(c, RED, 26)
        c.move_to(-170, 170); c.line_to(170, -170); stroke(c, NAVY, 40); c.move_to(-170, 170); c.line_to(170, -170); stroke(c, RED, 26)
        c.restore()
        tag(c, "ERSTICKUNGSGEFAHR", W / 2, 1210, a, NAVY, size=50, ang=-2)
    stage(c, 0.75 + 0.25 * prog(u, 0, d), "STUFE 4: WANN ES KRITISCH WIRD")


def steinzeit(c, u, d, t):
    tz = rel("fünftausendsiebenhundert", "steinzeit", 1.3); td = rel("dänemark", "steinzeit", 3.6)
    tb = rel("birkenpech", "steinzeit", 4.5)
    tag(c, "ÜBRIGENS …", 280, 300, pop(u, 0.05), NAVY, size=56, ang=-5)
    big_number(c, "5.700", W / 2, 520, 170, SUN, scale=pop(u, tz - .2))
    ctext(c, "JAHRE ALT", W / 2, 650, 56, WHITE, comic=True) if u > tz else None
    a = pop(u, tb - .3)
    if a > .01:
        c.save(); c.translate(W / 2, 950); c.scale(a, a); birch_pitch(c, 0, 0, 1.3, t); c.restore()
        tag(c, "BIRKENPECH", W / 2, 1190, a, "#7A5232", size=56, ang=3)
    tag(c, "DÄNEMARK", 850, 790, pop(u, td - .3), RED, size=48, ang=6)
    wenni(c, 170, 1050, 0.42, t, mood="stolz", look=(1, 0))


def urteil(c, u, d, t):
    th = rel("harmlos", "urteil", 1.8)
    verdict(c, "HARMLOS", W / 2, 560, u, th - .1)
    tag(c, "EIN KAUGUMMI", W / 2, 960, pop(u, rel("ein", "urteil", 0.8) - .2), BLUE, size=50, ang=3)
    gum_stick(c, 760, 1170, 0.6, t, face="froh")
    wenni(c, 260, 1160, 0.55, t, mood="froh", look=(1, 0))
    warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2, 1620, pop(u, rel("bitte", "urteil", 3.8) - .5), t)


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 480); c.scale(s, s)
    bubble_path(c, -460 + 10, -170 + 16, 920, 340, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -460, -170, 920, 340, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "FOLG MIR FÜR MEHR", 0, -50, 70, NAVY, out=None, drop=False)
    ctext(c, "WAS WENN!", 0, 50, 92, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    gum_stick(c, 790, 1060, 0.6, t, face="froh", ang=.2)


FN = {"hook": (hook, BG_SUN), "mythos": (mythos, BG_BLUE), "magen": (magen, BG_MINT), "base": (base, BG_LILA),
      "loop": (loop, BG_NAVY), "reise": (reise, BG_SUN), "gefahr": (gefahr, BG_RED), "steinzeit": (steinzeit, BG_NAVY),
      "urteil": (urteil, BG_BLUE), "cta": (cta, BG_SUN)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("sieben", "hook", 3.9) - .3, "boing"), (A("mythos", "mythos", 3.0) - .2, "stempel"),
           (A("verdaut", "magen", 1.8) - .3, "gulp"), (A("abbauen", "base", 4.6) - .3, "buzzer_falsch"),
           (TM.st["loop"][0] + .05, "drumroll"), (A("darm", "reise", 1.6) - .3, "slide_whistle"),
           (A("klumpen", "gefahr", 4.6) - .3, "stomach_growl"), (A("birkenpech", "steinzeit", 4.5) - .3, "sparkle"),
           (A("harmlos", "urteil", 1.8), "stempel"), (A("folg", "cta", .3), "notification")]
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
