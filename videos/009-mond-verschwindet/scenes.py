import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"MOND", "PLÖTZLICH", "VERSCHWINDET", "WEG", "SOFORT", "NÄCHTE", "DUNKLER", "VOLLMOND", "HELLSTE",
        "NACHTHIMMEL", "MEER", "GROSSTEIL", "GROßTEIL", "EBBE", "FLUT", "SONNE", "HALB", "GEZEITEN", "DRITTEL",
        "KREBSE", "MUSCHELN", "SEESTERNE", "PROBLEM", "ANGEWIESEN", "KORALLEN", "TAKT", "MONDES", "GRÖSSTE",
        "GRÖßTE", "LANGSAM", "ERDACHSE", "STABIL", "HUNDERTTAUSENDE", "SCHWANKEN", "FORSCHER", "SONNENFINSTERNISSE",
        "NIE", "SORGE", "VIER", "ZENTIMETER", "UNANGENEHM", "LEBEN", "SPEICHER", "VOLLMONDNACHT"}
HOOK_COL = ORA


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stage(c, frac, label):
    progress_bar(c, frac, y=1640, col=ORA)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


def moon_face(c, x, y, r, t, mood="froh", a=1.0, look=(0, 0)):
    if a <= .01: return
    c.push_group()
    moon_char(c, x, y + math.sin(t * 2.4) * 6, r, t, mood, look)
    c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


def poof(c, x, y, p, t):
    """Comic-‚Puff‘-Wolke beim Verschwinden."""
    if p <= 0 or p >= 1: return
    a = 1 - p; r = 120 + 200 * ease_out(p)
    for k in range(8):
        ang = k * math.pi / 4 + t
        c.arc(x + r * .6 * math.cos(ang), y + r * .6 * math.sin(ang), 60 * a + 10, 0, 2 * math.pi)
        fill_keep(c, hexc(WHITE, a)); stroke(c, hexc(NAVY, a), 6)


def hills(c, dark=0.0):
    c.new_path(); c.move_to(0, 1320)
    c.curve_to(250, 1150, 450, 1180, 600, 1250); c.curve_to(760, 1160, 950, 1140, W, 1220)
    c.line_to(W, H); c.line_to(0, H); c.close_path()
    fill_keep(c, _mix("#2DBE6C", "#0E2A1E", .25 + .7 * dark)); stroke(c, NAVY, 10)
    # Häuschen
    rrect(c, 160, 1180, 130, 110, 8); fill_keep(c, _mix("#FF8A1F", "#3A2A20", dark)); stroke(c, NAVY, 8)
    c.move_to(140, 1190); c.line_to(225, 1110); c.line_to(310, 1190); c.close_path(); fill_keep(c, _mix(RED, "#3A1A2A", dark)); stroke(c, NAVY, 8)
    rrect(c, 205, 1215, 40, 40, 4); fill_keep(c, SUN); stroke(c, NAVY, 5)


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN DER", "MOND", "VERSCHWINDET?"], u, HOOK_COL, y=360, keyline=1)
    tw_ = rel("weg", "hook", 4.2)
    pg = prog(u, tw_ - .25, .5)
    globe(c, 330, 1060, 170, rot=t * .15, face="froh" if u < tw_ else "schock", t=t)
    sc = 1 - ease_in_out(pg)
    if sc > .01:
        c.save(); c.translate(780, 840); c.scale(sc, sc)
        moon_face(c, 0, 0, 120, t, mood="froh" if u < tw_ - .5 else "schock")
        c.restore()
    poof(c, 780, 840, prog(u, tw_ - .1, .7), t)
    tag(c, "PUFF! WEG.", 780, 1080, pop(u, tw_ - .1), NAVY, size=58, ang=5)
    wenni(c, 880, 1230, 0.36, t, mood="schock" if u > tw_ else "neugierig", look=(-1, -1))
    tag(c, "FOLGE 1 SIEHST DU SOFORT", W / 2, 1250, pop(u, rel("sofort", "hook", 6.5) - .3), RED, size=44, ang=-3) if u > tw_ + 1.2 else None


def nacht(c, u, d, t):
    tv = rel("vollmond", "nacht", 2.6); td = rel("dunkler", "nacht", 1.5)
    dark = ease_in_out(prog(u, td - .4, .8)) if u < tv - .3 else 1 - ease_out(prog(u, tv - .3, .5)) * .8
    starfield(c, t, a=.6 + .4 * dark, y1=1150)
    moon_a = 1 - dark if u < tv - .3 else 1
    if moon_a > .01:
        c.arc(760, 520, 230, 0, 2 * math.pi); fill(c, hexc("#FFF6C8", .25 * moon_a))
        moon_face(c, 760, 520, 140, t, mood="froh", a=moon_a)
    hills(c, dark)
    c.rectangle(0, 0, W, H); fill(c, (0.03, 0.02, 0.08, 0.35 * dark))
    tag(c, "VIEL DUNKLER", 330, 330, pop(u, td - .3), LILA, size=62, ang=-4)
    if u > tv - .3:
        tag(c, "VOLLMOND =", 330, 760, pop(u, tv - .3), SUN, fg=NAVY, size=54, ang=3)
        tag(c, "HELLSTES LICHT", 330, 870, pop(u, tv + .3), SUN, fg=NAVY, size=54, ang=-2)
        tag(c, "AM NACHTHIMMEL", 330, 980, pop(u, tv + .8), SUN, fg=NAVY, size=46, ang=2)
    stage(c, 0.2 * prog(u, 0, d), "FOLGE 1: DIE NACHT")


def gezeiten(c, u, d, t):
    tm = rel("großteil", "gezeiten", 1.9); ts = rel("sonne", "gezeiten", 4.6); th = rel("halb", "gezeiten", 6.6)
    tdr = rel("drittel", "gezeiten", 9.6); to = rel("ohne", "gezeiten", 7.8)
    # oben: Mond vs. Sonne
    a = pop(u, tm - .4)
    if a > .01:
        c.save(); c.translate(270, 420); c.scale(a, a); moon_face(c, 0, 0, 95, t, "froh"); c.restore()
        tag(c, "GROSSTEIL", 270, 590, a, BLUE, size=50, ang=-3)
    b = pop(u, ts - .3)
    if b > .01 and u < to - .2:
        c.save(); c.translate(800, 420); c.scale(b * .75, b * .75); sun(c, 0, 0, 95, t); c.restore()
        tag(c, "NUR CA. HALB SO STARK", 780, 590, pop(u, th - .3), ORA, size=40, ang=3)
    if u > to - .2:
        p = ease_out(prog(u, to - .2, .5))
        c.save(); c.translate(270, 420)
        c.move_to(-120, -120); c.line_to(120, 120); stroke(c, NAVY, 30 * p); c.move_to(-120, -120); c.line_to(120, 120); stroke(c, RED, 18 * p)
        c.restore()
    # Meer mit Gezeiten
    amp = 1.0 if u < tdr - .3 else 1 - (2 / 3) * ease_in_out(prog(u, tdr - .3, .8))
    lvl = 1010 - 120 * amp * math.sin(t * 1.6)
    # Pegel
    rrect(c, 880, 760, 40, 520, 12); fill_keep(c, WHITE); stroke(c, NAVY, 8)
    for k in range(9):
        c.move_to(880, 800 + k * 55); c.line_to(905, 800 + k * 55); stroke(c, NAVY, 5)
    sea(c, lvl, t, amp=26, x0=0, x1=W, bottom=1330)
    c.move_to(0, 1330); c.line_to(W, 1330); stroke(c, NAVY, 10)
    tag(c, "EBBE + FLUT", 300, 740, pop(u, rel("ebbe", "gezeiten", 2.8) - .3), MINT, fg=NAVY, size=50, ang=-3)
    if u > tdr - .4:
        big_number(c, "NUR 1/3", W / 2, 860, 120, SUN, scale=pop(u, tdr - .4))
    stage(c, 0.2 + 0.2 * prog(u, 0, d), "FOLGE 2: DAS MEER")


def tiere(c, u, d, t):
    tko = rel("korallen", "tiere", 6.6); tpr = rel("problem", "tiere", 3.4)
    if u < tko - .4:
        sea(c, 470, t, amp=30, bottom=700)
        c.new_path(); c.move_to(0, 690); c.curve_to(300, 640, 700, 700, W, 650); c.line_to(W, 1330); c.line_to(0, 1330); c.close_path()
        fill_keep(c, SAND); stroke(c, NAVY, 10)
        crab(c, 300, 960, 0.9, t, mood="schock" if u > tpr - .3 else "froh")
        shell(c, 720, 880, 0.8, t, ang=.2)
        starfish(c, 780, 1150, 0.95, t, mood="schock" if u > tpr - .3 else "froh")
        names = (("KREBSE", "krebse", 300, 760, CRAB), ("MUSCHELN", "muscheln", 720, 760, LILA), ("SEESTERNE", "seesterne", 520, 1250, ORA))
        for k, (s, w, x, y, col) in enumerate(names):
            tag(c, s, x, y, pop(u, rel(w, "tiere", .5 + k * .6) - .3), col, size=48, ang=(-1) ** k * 4)
        tag(c, "BRAUCHEN DIE GEZEITEN", W / 2, 330, pop(u, rel("angewiesen", "tiere", 5.2) - .6), RED, size=52, ang=-3)
    else:
        c.rectangle(0, 0, W, 1330); fill(c, hexc(WATER_D, .55))
        bubbles(c, 300, 900, t, n=6, spread=80)
        c.new_path(); c.move_to(0, 1180); c.curve_to(400, 1130, 700, 1190, W, 1150); c.line_to(W, 1330); c.line_to(0, 1330); c.close_path()
        fill_keep(c, SAND); stroke(c, NAVY, 10)
        coral(c, 330, 1190, 1.2, t, col=CORAL, spawn=prog(u, tko + .4, 1.0))
        coral(c, 760, 1200, 0.95, t + 1, col=LILA, spawn=prog(u, tko + .6, 1.0))
        moon_face(c, 820, 330, 90, t, "froh")
        tag(c, "KORALLEN LAICHEN", 380, 330, pop(u, tko - .3), CORAL, size=50, ang=-4)
        tag(c, "IM MOND-TAKT", 380, 450, pop(u, rel("takt", "tiere", 8.0) - .3), NAVY, size=50, ang=3)
    stage(c, 0.4 + 0.2 * prog(u, 0, d), "FOLGE 3: TIERE AM MEER")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    starfield(c, t, a=.7, y1=1300)
    c.save(); c.translate(W / 2, 620); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, 380, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 380, 18, 0.82, t * 0.3); fill_keep(c, ORA); stroke(c, NAVY, 12)
    ctext(c, "DIE GRÖSSTE FOLGE", 0, -55, 68, WHITE, comic=True)
    ctext(c, "KOMMT LANGSAM…", 0, 50, 82, NAVY, out=WHITE, ow=8, comic=True)
    c.restore()
    wenni(c, W / 2, 1170, 0.8, t, mood="denkt", look=(0, -1))


def achse(c, u, d, t):
    ts = rel("stabil", "achse", 1.7); to = rel("ohne", "achse", 2.4); tf = rel("forscher", "achse", 7.2)
    th = rel("hunderttausende", "achse", 3.9)
    wob = 0.0 if u < to else math.sin((u - to) * 3.2) * 18 * ease_out(prog(u, to, 1.0))
    tilted_globe(c, W / 2, 860, 230, 23.4 + wob, t, rot=t * .2, face="froh" if u < to else "schock")
    if u < to:
        moon_face(c, 880, 560, 80, t, "stolz")
        c.save(); c.set_dash([18, 14]); c.arc(W / 2, 860, 380, -1.2, .2); stroke(c, hexc(WHITE, .7), 6); c.restore()
    tag(c, "HÄLT DIE ERDACHSE STABIL", W / 2, 330, pop(u, ts - .6), BLUE, size=48, ang=-3)
    if u > to:
        tag(c, "OHNE MOND: SCHWANKEN?", W / 2, 460, pop(u, to), RED, size=50, ang=3)
        tag(c, "ÜBER HUNDERTTAUSENDE JAHRE", W / 2, 1210, pop(u, th - .3), LILA, size=42, ang=-2)
    a = pop(u, tf - .4)
    if a > .01:
        c.save(); c.translate(820, 1060); c.scale(a, a); c.rotate(math.radians(6))
        panel(c, -170, -70, 340, 140, SUN, r=26, ow=9, dy=10)
        ctext(c, "WIE STARK?", 0, -22, 46, NAVY, out=None, comic=True, drop=False)
        ctext(c, "UMSTRITTEN", 0, 30, 40, RED, out=None, comic=True, drop=False)
        c.restore()
    stage(c, 0.6 + 0.2 * prog(u, 0, d), "FOLGE 4: DIE ERDACHSE")


def finsternis(c, u, d, t):
    tn = rel("nie", "finsternis", 2.4)
    eclipse(c, W / 2, 760, 210, ease_in_out(prog(u, 0.2, 1.4)) * (1 - ease_in_out(prog(u, tn - .3, .6))), t)
    tag(c, "SONNENFINSTERNIS", W / 2, 330, pop(u, 0.4), NAVY, size=58, ang=-3)
    a = pop(u, tn - .3)
    if a > .01:
        c.save(); c.translate(W / 2, 1150); c.scale(a, a); c.rotate(math.radians(-6))
        burst(c, 8, 10, 230, 14, 0.78, t * .4); fill(c, NAVY)
        burst(c, 0, 0, 230, 14, 0.78, t * .4); fill_keep(c, RED); stroke(c, NAVY, 10)
        ctext(c, "NIE WIEDER!", 0, 0, 72, WHITE, comic=True)
        c.restore()
    stage(c, 0.8 + 0.2 * prog(u, 0, d), "FOLGE 5: KEINE FINSTERNIS")


def beruhigung(c, u, d, t):
    tz = rel("zentimeter", "beruhigung", 4.0); tv = rel("verschwindet", "beruhigung", 1.6)
    globe(c, 230, 860, 150, rot=t * .15, face="froh", t=t)
    mx = 780 + 40 * ease_out(prog(u, tz - .3, 1.5))
    moon_face(c, mx, 860, 85, t, "froh", look=(1, 0))
    tag(c, "KEINE SORGE!", W / 2, 330, pop(u, 0.05), GRN, size=64, ang=-3)
    tag(c, "DER MOND BLEIBT", W / 2, 470, pop(u, tv - .3), BLUE, size=52, ang=2)
    a = pop(u, tz - .4)
    if a > .01:
        c.save(); c.set_line_width(10)
        c.move_to(420, 1060); c.line_to(mx + 60, 1060); stroke(c, NAVY, 14)
        c.move_to(mx + 60, 1060); c.line_to(mx + 30, 1035); c.move_to(mx + 60, 1060); c.line_to(mx + 30, 1085); stroke(c, NAVY, 14)
        c.restore()
        tag(c, "+ KNAPP 4 CM PRO JAHR", W / 2, 1200, a, ORA, size=50, ang=-2)
    wenni(c, 520, 700, 0.3, t, mood="froh", look=(1, 0))


def urteil(c, u, d, t):
    tu = rel("unangenehm", "urteil", 1.0)
    verdict(c, "UNANGENEHM", W / 2, 560, u, tu - .1)
    tag(c, "VOR ALLEM FÜRS LEBEN AM MEER", W / 2, 960, pop(u, rel("leben", "urteil", 2.6) - .4), BLUE, size=44, ang=3)
    crab(c, 760, 1180, 0.7, t, mood="schock")
    wenni(c, 260, 1160, 0.55, t, mood="denkt", look=(1, 0))


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    starfield(c, t, a=.8, y1=1300)
    c.save(); c.translate(W / 2, 470); c.scale(s, s)
    bubble_path(c, -460 + 10, -190 + 16, 920, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -460, -190, 920, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "SPEICHER DIR DAS", 0, -80, 76, HOOK_COL, out=NAVY, ow=8, drop=False)
    ctext(c, "FÜR DIE NÄCHSTE", 0, 10, 62, NAVY, out=None, drop=False)
    ctext(c, "VOLLMONDNACHT!", 0, 90, 70, NAVY, out=None, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    moon_face(c, 790, 1040, 120, t, "froh")


FN = {"hook": (hook, BG_LILA), "nacht": (nacht, BG_NAVY), "gezeiten": (gezeiten, BG_BLUE), "tiere": (tiere, BG_MINT),
      "loop": (loop, BG_NAVY), "achse": (achse, BG_LILA), "finsternis": (finsternis, BG_RED), "beruhigung": (beruhigung, BG_SUN),
      "urteil": (urteil, BG_BLUE), "cta": (cta, BG_NAVY)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("weg", "hook", 4.2) - .2, "pop_1"), (A("dunkler", "nacht", 1.5) - .3, "wind"),
           (A("meer", "gezeiten", .6) - .2, "ocean"), (A("drittel", "gezeiten", 9.6) - .3, "slide_whistle"),
           (A("korallen", "tiere", 6.6) - .3, "bubbles"), (TM.st["loop"][0] + .05, "drumroll"),
           (A("ohne", "achse", 2.4), "tick_tock"), (A("nie", "finsternis", 2.4) - .3, "impact"),
           (A("zentimeter", "beruhigung", 4.0) - .3, "ding_richtig"), (A("unangenehm", "urteil", 1.0), "stempel"),
           (A("speicher", "cta", .3), "notification")]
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
