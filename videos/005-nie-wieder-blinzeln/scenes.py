import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"BLINZELN", "HARMLOS", "FÜNFZEHN", "ZWANZIG", "MINUTE", "VIERZEHNTAUSEND", "AUGENLID", "SCHEIBENWISCHER",
        "TRÄNENFILM", "STAUB", "SCHMUTZ", "REIẞT", "REISST", "ZEHN", "DREIẞIG", "DREISSIG", "SEKUNDEN", "TROCKENEN", "ANFANG",
        "HORNHAUT", "BRENNT", "WUNDEN", "KEIME", "NARBEN", "SCHLECHTER", "ECHT", "GESICHTSLÄHMUNGEN", "TRÄNEN", "SALBE",
        "PFLASTER", "BILDSCHIRM", "DRITTEL", "BEWUSST", "GEFÄHRLICH", "AUSPROBIEREN", "HANDY"}
HOOK_COL = RED


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def blinker(t, period=1.6, ph=0.0):
    """Lid-Stellung für regelmäßiges Blinzeln (kurz zu, sonst offen)."""
    q = (t + ph) % period
    return bump(q, 0.0, 0.08, 0.2)


def timeline(c, frac, col=RED):
    progress_bar(c, frac, y=1640, col=col)
    ctext(c, "OHNE BLINZELN", W / 2, 1600, 40, WHITE, comic=True)


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN DU NIE", "WIEDER BLINZELN", "WÜRDEST?"], u, HOOK_COL, y=390, keyline=1)
    eye(c, 640, 1010, 0.82, t, lid=blinker(u, 1.3), look=(-0.6 + 0.4 * math.sin(t), 0.2))
    wenni(c, 190, 1190, 0.5, t, mood="neugierig" if u < rel("harmlos", "hook", 4) else "schock", look=(1, 0))
    tag(c, "HARMLOS?", 820, 1260, pop(u, rel("harmlos", "hook", 4.0) - .2), SUN, fg=NAVY, size=58, ang=5)


def zahl(c, u, d, t):
    tf = rel("fünfzehn", "zahl", 1.3)
    big_number(c, "15–20×", W / 2, 290, 190, SUN, scale=pop(u, tf - .2))
    tag(c, "PRO MINUTE", W / 2, 470, pop(u, rel("minute", "zahl", 3.2) - .2), BLUE, size=60, ang=3)
    eye(c, W / 2, 800, 0.95, t, lid=blinker(u, 0.9, .3) if u > tf else 0.0, look=(0.2 * math.sin(t * 2), 0))
    tv = rel("vierzehntausend", "zahl", 4.6)
    a = pop(u, tv - .3)
    if a > 0.01:
        c.save(); c.translate(W / 2, 1150); c.rotate(math.radians(-3)); c.scale(a * .82, a * .82)
        burst(c, 8, 10, 230, 16, 0.78, t * .3); fill(c, NAVY)
        burst(c, 0, 0, 230, 16, 0.78, t * .3); fill_keep(c, RED); stroke(c, NAVY, 10)
        ctext(c, "14.000+", 0, -30, 96, WHITE, comic=True)
        ctext(c, "MAL AM TAG", 0, 55, 50, SUN, comic=True)
        c.restore()


def wischer(c, u, d, t):
    tw_ = rel("scheibenwischer", "wischer", 1.6)
    sweep = (u - tw_) * 2.2
    lid = 0.0
    if u > tw_ - .2:
        lid = 0.5 - 0.5 * math.cos(max(0, sweep) * math.pi) if u < tw_ + 1.0 else blinker(u, 1.4)
    eye(c, W / 2, 860, 1.05, t, lid=lid, wet=0.6 + 0.4 * clamp(prog(u, rel("tränenfilm", "wischer", 3.5), .6)))
    tag(c, "AUGENLID = SCHEIBENWISCHER", W / 2, 300, pop(u, tw_ - .4), BLUE, size=52, ang=-3)
    ts = rel("staub", "wischer", 4.6)
    dust(c, W / 2, 860, 230, t, n=12, a=1 - prog(u, ts + .3, .9), seed=1)
    tag(c, "TRÄNENFILM", 270, 1180, pop(u, rel("tränenfilm", "wischer", 3.5) - .2), MINT, size=54, ang=-4)
    tag(c, "STAUB WEG!", 820, 1200, pop(u, ts), SUN, fg=NAVY, size=54, ang=4)
    for k in range(3):
        tear_drop(c, 300 + k * 240, 560 + 20 * math.sin(t * 3 + k), 26, pop(u, rel("tränenfilm", "wischer", 3.5) + k * .15))


def sek10(c, u, d, t):
    tz = rel("zehn", "sek10", 3.0)
    secs = int(clamp((u - 0.3) / (d - 0.6)) * 30)
    stopwatch(c, 830, 470, 150, secs / 30, f"{secs}s", t, col=ORA)
    dry = 0.45 * ease_in_out(prog(u, tz, d - tz))
    eye(c, 470, 900, 0.95, t, dry=dry, wet=1 - dry * 1.6, look=(0.3, -0.2))
    tag(c, "STUFE 1", 250, 330, pop(u, 0.1), RED, size=64, ang=-5)
    tag(c, "TRÄNENFILM REISST AUF", W / 2, 1230, pop(u, rel("reißt", "sek10", 1.0) - .2), NAVY, size=50, ang=2)
    tag(c, "TROCKENE STELLEN", 300, 620, pop(u, rel("trockenen", "sek10", 5.0) - .3), SUN, fg=NAVY, size=46, ang=-3)
    timeline(c, 0.35 * prog(u, 0, d), ORA)


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 600); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, 360, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 360, 18, 0.82, t * 0.3); fill_keep(c, LILA); stroke(c, NAVY, 12)
    ctext(c, "DAS IST ERST", 0, -55, 74, WHITE, comic=True)
    ctext(c, "DER ANFANG…", 0, 50, 92, SUN, comic=True)
    c.restore()
    wenni(c, W / 2, 1160, 0.95, t, mood="schock", look=(0, -1))


def gefahr(c, u, d, t):
    th = rel("hornhaut", "gefahr", 2.8)
    dry = 0.45 + 0.55 * ease_in_out(prog(u, th - .5, 3.5))
    shake = math.sin(t * 30) * 5 * clamp(dry - .7)
    eye(c, W / 2 + shake, 720, 0.95, t, dry=dry, wet=0.0, look=(0, 0.1))
    tag(c, "STUFE 2: DAUERHAFT OFFEN", W / 2, 300, pop(u, 0.1), RED, size=50, ang=-3)
    tag(c, "HORNHAUT TROCKNET AUS", W / 2, 960, pop(u, th - .2), NAVY, size=50, ang=2)
    tb = rel("brennt", "gefahr", 4.0)
    for k in range(5):
        a = pop(u, tb + k * .12)
        if a > 0.01:
            fx = 180 + k * 180; fy = 470 + 30 * math.sin(t * 6 + k)
            c.save(); c.translate(fx, fy); c.scale(a, a)
            c.move_to(0, -50); c.curve_to(40, -10, 30, 40, 0, 45); c.curve_to(-30, 40, -40, -10, 0, -50); c.close_path()
            fill_keep(c, ORA); stroke(c, NAVY, 7); c.restore()
    tk = rel("keime", "gefahr", 5.8)
    for k in range(4):
        germ(c, 160 + k * 250, 1100 + 25 * math.sin(t * 3 + k), 46, t, ph=k, scale=pop(u, tk - .2 + k * .12))
    tn = rel("narben", "gefahr", 8.0)
    tag(c, "NARBEN: SCHLECHTER SEHEN", W / 2, 1255, pop(u, tn - .3), RED, size=46, ang=-2)
    timeline(c, 0.35 + 0.65 * prog(u, 0, d), RED)


def twist(c, u, d, t):
    tg = rel("gesichtslähmungen", "twist", 1.8)
    tb = rel("bildschirm", "twist", 9.5)
    tag(c, "DAS GIBT ES ECHT", W / 2, 260, pop(u, 0.05), GRN, size=72, ang=-3)
    if u < tb - .5:
        half = 0.45 + 0.05 * math.sin(t * 3)
        eye(c, W / 2, 700, 0.85, t, lid=half if u > tg else blinker(u, 1.2), look=(0, 0.2))
        tag(c, "LID SCHLIESST NICHT", W / 2, 470, pop(u, tg + .4), ORA, size=48, ang=2)
        tt = rel("tränen", "twist", 5.0); tsalbe = rel("salbe", "twist", 6.0); tp = rel("pflaster", "twist", 6.6)
        eye_drops(c, 240, 1130, 0.8 * s_(pop(u, tt - .6)), t, drip=prog(u, tt - .2, .9))
        a = pop(u, tsalbe - .2)
        if a > 0.01:
            c.save(); c.translate(W / 2, 1140); c.rotate(-.3); c.scale(a * .9, a * .9)
            rrect(c, -110, -40, 200, 80, 30); fill_keep(c, WHITE); stroke(c, NAVY, 9)
            rrect(c, 90, -25, 50, 50, 10); fill_keep(c, MINT); stroke(c, NAVY, 8)
            ctext(c, "SALBE", -10, 0, 34, NAVY, out=None, comic=True, drop=False); c.restore()
        if u > tp - .2: plaster(c, 840, 1140, 0.85 * s_(pop(u, tp - .2)), ang=0.3)
    else:
        tbw = rel("bewusst", "twist", 12.5)
        screen(c, W / 2, 640, 1.05, t, glow=1.0)
        eye(c, W / 2, 1070, 0.55, t, lid=0.0 if u < tbw - .2 else blinker(u, 0.7), look=(0, -0.8))
        tag(c, "BIS ZU 2/3 SELTENER", W / 2, 420, pop(u, rel("drittel", "twist", 11) - .4), RED, size=58, ang=3)
        tag(c, "BEWUSST BLINZELN!", W / 2, 1580, pop(u, tbw - .3), SUN, fg=NAVY, size=58, ang=-2)


def urteil(c, u, d, t):
    tg = rel("gefährlich", "urteil", .8)
    verdict(c, "GEFÄHRLICH", W / 2, 620, u, tg - .1)
    eye(c, 760, 1150, 0.42, t, dry=0.9, wet=0, look=(-1, 0))
    wenni(c, 250, 1170, 0.6, t, mood="schock", look=(1, 0))
    warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2, 1610, pop(u, rel("ausprobieren", "urteil", 2.5) - .8), t)


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 500); c.scale(s, s)
    bubble_path(c, -440 + 10, -190 + 16, 880, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -440, -190, 880, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "TEIL DAS MIT", 0, -80, 76, NAVY, out=None, drop=False)
    ctext(c, "JEMANDEM!", 0, 25, 92, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    phone(c, 790, 1060, 0.9, glow=0.6 + 0.4 * math.sin(t * 4))
    warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2, 1640, 0.8, t)


FN = {"hook": (hook, BG_SUN), "zahl": (zahl, BG_BLUE), "wischer": (wischer, BG_MINT), "sek10": (sek10, BG_LILA),
      "loop": (loop, BG_NAVY), "gefahr": (gefahr, BG_RED), "twist": (twist, BG_MINT), "urteil": (urteil, BG_NAVY),
      "cta": (cta, BG_SUN)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "pop_1"), (A("harmlos", "hook", 4) - .1, "boing"), (A("fünfzehn", "zahl", 1.3) - .2, "pop_2"),
           (A("vierzehntausend", "zahl", 4.6) - .2, "impact"), (A("scheibenwischer", "wischer", 1.6), "slide_whistle"),
           (TM.st["sek10"][0] + .2, "tick_tock"), (TM.st["loop"][0] + .05, "drumroll"), (A("brennt", "gefahr", 4), "zap"),
           (A("echt", "twist", .5), "sparkle"), (A("gefährlich", "urteil", .8), "stempel"), (A("teil", "cta", .2), "notification")]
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
