import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"AMEISEN", "WAAGE", "RIESIGE", "FÜNFHUNDERT", "STUDIEN", "ZWANZIG", "BILLIARDEN", "SECHZEHN", "NULLEN",
        "ZWEIEINHALB", "MILLIONEN", "ZWÖLF", "TONNEN", "KOHLENSTOFF", "VÖGEL", "SÄUGETIERE", "MENSCHEN", "FÜNFTEL",
        "SAMEN", "AAS", "BODEN", "NATUR", "NIEDRIG", "BAUMKRONEN", "KAUM", "HARMLOS", "GLÜCK", "FOLG", "WAS-WENN"}
HOOK_COL = MINT


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def stage(c, frac, label):
    progress_bar(c, frac, y=1640, col=MINT)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


def ant_pile(c, x, y, n, t, s=0.32):
    for k in range(n):
        row = k // 4; col = k % 4; per = 4 - min(row, 2)
        ant(c, x - 90 + col * 190 * s + row * 28 * s / .24 * .24, y - 10 - row * 110 * s, s, t, ph=k * 1.3, flip=k % 2 == 1)


def tree(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -40, -40, 80, 320, 20); fill_keep(c, "#8B5A3C"); stroke(c, NAVY, 10)
    for (dx, dy, r) in ((-110, -120, 120), (100, -130, 120), (0, -230, 140), (0, -80, 110)):
        c.arc(dx, dy + math.sin(t * 1.5 + dx) * 4, r, 0, 2 * math.pi); fill_keep(c, "#2DBE6C"); stroke(c, NAVY, 10)
    c.restore()


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN ALLE", "AMEISEN", "AUF EINE WAAGE?"], u, HOOK_COL, y=360, keyline=1)
    pans = balance(c, 560, 880, 0.62, tilt=-0.15 + 0.1 * math.sin(t * 1.5), t=t, col=SUN)
    lx, ly = pans[0]
    n = int(clamp(u / 4.0) * 8)
    ant_pile(c, lx + 10, ly + 30, n, t, s=0.22)
    ant_trail(c, -60, 400, 1250, t, n=6, s=0.32, speed=70)
    tag(c, "WIE VIELE?", 790, 700, pop(u, rel("viele", "hook", 6.9) - .3), RED, size=60, ang=6)
    wenni(c, 900, 1170, 0.34, t, mood="neugierig" if u < 6 else "denkt", look=(-1, -1))


def zahl(c, u, d, t):
    t5 = rel("fünfhundert", "zahl", 1.8); t20 = rel("zwanzig", "zahl", 5.2); tz = rel("zwei", "zahl", 8.2)
    a = pop(u, t5 - .4)
    if a > .01:
        c.save(); c.translate(300, 330); c.scale(a, a); c.rotate(math.radians(-5))
        for k in range(4):
            panel(c, -110 + k * 14, -70 - k * 12, 220, 150, WHITE, r=14, ow=7, dy=6)
        for k in range(4): c.move_to(-60 + 42, -90 + k * 26 - 20); c.line_to(120, -90 + k * 26 - 20)
        stroke(c, hexc(NAVY, .4), 7)
        c.restore()
        tag(c, "~500 STUDIEN", 300, 470, a, BLUE, size=50, ang=-3)
    magnifier(c, 780, 360, 90 * pop(u, t5 - .2) + 1, ang=-.7 + math.sin(t * 2) * .1)
    big_number(c, "20 BILLIARDEN", W / 2, 720, 120, SUN, scale=pop(u, t20 - .3), ang=-3)
    b = pop(u, tz - .3)
    if b > .01:
        c.save(); c.translate(W / 2, 900); c.scale(b, b); c.rotate(math.radians(2))
        panel(c, -470, -70, 940, 140, WHITE, r=26, ow=10, dy=10)
        s = "20.000.000.000.000.000"; size = fit_size(c, s, 80, 880, True)
        ctext(c, s, 0, 0, size, RED, out=None, comic=True, drop=False)
        c.restore()
        tag(c, "16 NULLEN!", 820, 1040, pop(u, rel("nullen", "zahl", 9.4) - .3), LILA, size=50, ang=6)
    ant_trail(c, -60, 1140, 1230, t, n=10, s=0.3, speed=90)
    stage(c, 0.15 * prog(u, 0, d), "SCHRITT 1: ZÄHLEN")


def mensch1(c, u, d, t):
    tm = rel("menschen", "mensch1", .7); tz = rel("zweieinhalb", "mensch1", 2.2)
    a = pop(u, tm - .3)
    if a > .01:
        c.save(); c.translate(300, 720); c.scale(a * 2.2, a * 2.2); person_icon(c, 0, 0, 1.0, BLUE); c.restore()
        tag(c, "1 MENSCH", 300, 1030, a, BLUE, size=52, ang=-3)
    ctext(c, "=", 560, 720, 140, WHITE, comic=True) if a > .5 else None
    p = prog(u, tz - .3, 1.6)
    for k in range(int(30 * p)):
        ax = 650 + (k % 5) * 75 + (k // 5 % 2) * 30; ay = 470 + (k // 5) * 85
        ant(c, ax, ay, 0.24, t, ph=k, flip=k % 2 == 0)
    big_number(c, "2,5 MIO. AMEISEN", W / 2, 330, 96, SUN, scale=pop(u, tz - .3), ang=-3)
    wenni(c, 160, 1200, 0.3, t, mood="schock" if u > tz else "neugierig", look=(1, -1))
    stage(c, 0.15 + 0.1 * prog(u, 0, d), "PRO MENSCH")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 560); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, 390, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 390, 18, 0.82, t * 0.3); fill_keep(c, MINT); stroke(c, NAVY, 12)
    ctext(c, "JETZT AB AUF", 0, -60, 74, WHITE, comic=True)
    ctext(c, "DIE WAAGE!", 0, 50, 96, NAVY, out=WHITE, ow=8, comic=True)
    c.restore()
    ant_trail(c, -60, 1140, 1000, t, n=9, s=0.34, speed=180)
    wenni(c, W / 2, 1180, 0.62, t, mood="schock", look=(0, -1))


def waage(c, u, d, t):
    t12 = rel("zwölf", "waage", 4.4); tm = rel("mehr", "waage", 7.1); tv = rel("vögel", "waage", 8.5)
    tilt = 0.0 if u < tm - .2 else -0.85 * ease_out(prog(u, tm - .2, .9)) + 0.04 * math.sin(t * 2)
    pans = balance(c, W / 2, 700, 0.82, tilt=tilt, t=t, col=SUN)
    (lx, ly), (rx, ry) = pans
    ant_pile(c, lx + 10, ly + 30, 12, t, s=0.24)
    if u > tv - .4:
        deer_icon(c, rx - 30, ry - 55, 0.6, t)
        for k in range(3): bird_icon(c, rx - 80 + k * 80, ry - 15 - (k % 2) * 12, 0.7, t, col=("#4FC3F7", "#FF8A1F", "#FF3D6E")[k])
    big_number(c, "12 MIO. TONNEN", W / 2, 300, 100, SUN, scale=pop(u, t12 - .3), ang=-3)
    tag(c, "KOHLENSTOFF", W / 2, 420, pop(u, rel("kohlenstoff", "waage", 5.6) - .3), NAVY, size=50, ang=2)
    tag(c, "WILDE VÖGEL + SÄUGETIERE", W / 2, 1230, pop(u, tv - .3), BLUE, size=46, ang=-2)
    tag(c, "AMEISEN GEWINNEN!", 260, 560, pop(u, tm + .6), GRN, size=44, ang=-6)
    stage(c, 0.25 + 0.2 * prog(u, 0, d), "SCHRITT 2: WIEGEN")


def vergleich(c, u, d, t):
    tm = rel("menschen", "vergleich", .9); tf = rel("fünftel", "vergleich", 4.4)
    tilt = 0.85 * ease_out(prog(u, tm - .2, .9)) + 0.04 * math.sin(t * 2) if u > tm - .2 else -0.6
    pans = balance(c, W / 2, 700, 0.82, tilt=tilt, t=t, col=SUN)
    (lx, ly), (rx, ry) = pans
    ant_pile(c, lx + 10, ly + 30, 12, t, s=0.24)
    if u > tm - .3:
        for k in range(5): person_icon(c, rx - 110 + k * 55, ry - 50 - (k % 2) * 14, 0.62, (BLUE, RED, LILA, ORA, MINT)[k])
    tag(c, "GEGEN UNS MENSCHEN …", W / 2, 300, pop(u, tm - .3), RED, size=54, ang=-3)
    a = pop(u, tf - .4)
    if a > .01:
        c.save(); c.translate(W / 2, 1150); c.scale(a, a); c.rotate(math.radians(4))
        panel(c, -330, -80, 660, 160, WHITE, r=26, ow=10, dy=10)
        ctext(c, "NUR CA. 1/5", 0, -18, 70, RED, out=None, comic=True, drop=False)
        ctext(c, "UNSERER MASSE", 0, 46, 40, NAVY, out=None, comic=True, drop=False)
        c.restore()
    wenni(c, 940, 470, 0.24, t, mood="stolz" if u > tf else "denkt", look=(-1, 0))
    stage(c, 0.45 + 0.15 * prog(u, 0, d), "SCHRITT 3: VERGLEICH")


def arbeit(c, u, d, t):
    ts = rel("samen", "arbeit", 2.3); ta = rel("aas", "arbeit", 3.2); tb = rel("boden", "arbeit", 4.4)
    tn = rel("natur", "arbeit", 6.8)
    soil_layer(c, 900, t)
    for k in range(6):
        x = (k * 180 + t * 70) % 1240 - 80
        ant(c, x, 860, 0.36, t, ph=k, carry=None)
        if k % 2 == 0: seed(c, x + 14, 805, 0.8, ang=math.sin(t * 3 + k) * .2)
    ant(c, 380 + 40 * math.sin(t), 1140, 0.32, t, ph=2)
    ant(c, 690, 1100, 0.3, t, ph=4, flip=True)
    tag(c, "SAMEN VERBREITEN", 300, 330, pop(u, ts - .3), GRN, size=50, ang=-4)
    tag(c, "AAS WEGRÄUMEN", 720, 460, pop(u, ta - .3), ORA, size=50, ang=4)
    tag(c, "BODEN UMWÜHLEN", 330, 590, pop(u, tb - .3), "#8B5A3C", size=50, ang=-3)
    a = pop(u, tn - .4)
    if a > .01:
        c.save(); c.translate(760, 680); c.scale(a, a); c.rotate(math.radians(6))
        burst(c, 6, 8, 150, 12, .75, t * .4); fill(c, NAVY)
        burst(c, 0, 0, 150, 12, .75, t * .4); fill_keep(c, SUN); stroke(c, NAVY, 8)
        ctext(c, "WICHTIG!", 0, 0, 50, NAVY, out=None, comic=True, drop=False)
        c.restore()
    stage(c, 0.6 + 0.15 * prog(u, 0, d), "SCHRITT 4: DER JOB")


def mehr(c, u, d, t):
    tn = rel("niedrig", "mehr", 2.4); tk = rel("baumkronen", "mehr", 3.6); tb = rel("boden", "mehr", 4.6)
    soil_layer(c, 1120, t, tunnels=False)
    tree(c, 300, 840, 1.0, t)
    for k in range(5):
        ant(c, 200 + k * 50, 600 + math.sin(t * 2 + k) * 20 + k * 10, 0.2, t, ph=k)
    for k in range(4):
        ant(c, 650 + k * 90, 1230 + (k % 2) * 30, 0.24, t, ph=k, flip=k % 2 == 0)
    big_number(c, "NOCH MEHR?!", W / 2, 300, 110, SUN, scale=pop(u, tn - .5), ang=-4)
    tag(c, "BAUMKRONEN", 300, 470, pop(u, tk - .3), GRN, size=48, ang=-3)
    tag(c, "IM BODEN", 760, 1050, pop(u, tb - .3), "#8B5A3C", size=48, ang=3)
    if u > tb + .3:
        tag(c, "KAUM GEZÄHLT", 760, 700, pop(u, tb + .3), RED, size=54, ang=-4)
    magnifier(c, 800, 560, 80, ang=-.6 + math.sin(t * 2) * .15)
    stage(c, 0.75 + 0.25 * prog(u, 0, d), "SCHRITT 5: DUNKELZIFFER")


def urteil(c, u, d, t):
    th = rel("harmlos", "urteil", 1.1)
    verdict(c, "HARMLOS", W / 2, 560, u, th - .1)
    tag(c, "FÜR DIE NATUR: EIN GLÜCK", W / 2, 960, pop(u, rel("glück", "urteil", 3.3) - .5), GRN, size=46, ang=3)
    ant_trail(c, -60, 1140, 1210, t, n=8, s=0.32, speed=80)
    wenni(c, 860, 1120, 0.42, t, mood="froh", look=(-1, 0))


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 470); c.scale(s, s)
    bubble_path(c, -460 + 10, -170 + 16, 920, 340, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -460, -170, 920, 340, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "FOLG MIR", 0, -60, 90, HOOK_COL, out=NAVY, ow=9, drop=False)
    ctext(c, "FÜR MEHR WAS-WENN!", 0, 50, 66, NAVY, out=None, drop=False)
    c.restore()
    wenni(c, 300, 1050, 0.9, t, mood="froh", wave=1.0)
    ant_pile(c, 800, 1240, 8, t, s=0.3)


FN = {"hook": (hook, BG_BLUE), "zahl": (zahl, BG_SUN), "mensch1": (mensch1, BG_MINT), "loop": (loop, BG_NAVY),
      "waage": (waage, BG_LILA), "vergleich": (vergleich, BG_RED), "arbeit": (arbeit, BG_MINT), "mehr": (mehr, BG_BLUE),
      "urteil": (urteil, BG_SUN), "cta": (cta, BG_NAVY)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("viele", "hook", 6.9) - .3, "boing"), (A("zwanzig", "zahl", 5.2) - .3, "impact"),
           (A("zweieinhalb", "mensch1", 2.2) - .3, "pop_1"), (TM.st["loop"][0] + .05, "drumroll"),
           (A("mehr", "waage", 7.1) - .2, "slide_whistle"), (A("fünftel", "vergleich", 4.4) - .3, "fail_trombone"),
           (A("samen", "arbeit", 2.3) - .3, "pop_2"), (A("niedrig", "mehr", 2.4) - .3, "crowd_gasp"),
           (A("harmlos", "urteil", 1.1), "stempel"), (A("folg", "cta", .3), "notification")]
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
