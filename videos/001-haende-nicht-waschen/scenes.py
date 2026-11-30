import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"HÄNDE", "FÜNF", "EKLIG", "KLO", "TÜRKLINKE", "HANDY", "GRAMM", "KOT", "BILLION", "KEIME", "SEIFE",
        "DREIUNDZWANZIG", "GESICHT", "MUND", "NASE", "AUGEN", "NÄGELN", "GEMEINSTE", "ACHTZIG", "PROZENT",
        "EINUNDZWANZIG", "WENDUNG", "NÜTZLICHE", "FREMDE", "ZWANZIG", "SEKUNDEN", "AUSPROBIEREN", "UNANGENEHM", "TESTEN"}
HOOK_COL = RED


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def header(c, u, day, frac_from, frac_to, col=RED, label=None):
    """Tag-Etikett oben + 5-Tage-Zeitleiste."""
    tag(c, label or f"TAG {day}", 230, 190, pop(u, 0.0), col, size=62)
    f = frac_from + (frac_to - frac_from) * ease_out(prog(u, 0.2, 0.8))
    progress_bar(c, f, x=420, y=165, w=580, h=50, col=col)
    for k in range(1, 5):
        c.arc(420 + 580 * k / 5, 190, 6, 0, 2 * math.pi); fill(c, NAVY)


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN DU", "5 TAGE DEINE HÄNDE", "NICHT WÄSCHST?"], u, HOOK_COL, y=430, keyline=1)
    te = rel("eklig", "hook", 3.5)
    dirt = ease_out(prog(u, te - 0.6, 0.8))
    hand(c, 760, 1060 + math.sin(t * 2) * 8, 1.2, dirt=0.2 + 0.8 * dirt, ang=math.sin(t * 1.5) * 0.04)
    for i, (gx, gy, r) in enumerate(((640, 850, 34), (880, 820, 28), (930, 1010, 38), (700, 1180, 30), (820, 680, 24))):
        germ(c, gx, gy, r, t, [SICK, MINT, SICK, "#9BD13A", SICK][i], i, scale=pop(u, 0.3 + i * 0.25 + (dirt > 0) * 0))
    wenni(c, 300, 1080, 1.0, t, mood="eklig" if u > te - 0.2 else "neugierig", look=(1, 0), squish=0.06 * bump(u, te - .2, te, te + .3))


def tag1(c, u, d, t):
    header(c, u, 1, 0.0, 0.2, BLUE)
    tg = rel("gramm", "tag1", 4.0); ts = rel("seife", "tag1", 8.0)
    if u < tg - 0.3:      # Beat A: Klo, Türklinke, Handy
        for i, (w, x) in enumerate((("klo", 230), ("türklinke", 540), ("handy", 850))):
            sc = pop(u, rel(w, "tag1", 0.5 + i * .6) - 0.1)
            c.save(); c.translate(x, 620 + math.sin(t * 3 + i) * 10); c.scale(max(sc, 1e-3), max(sc, 1e-3))
            [lambda: toilet(c, 0, 0, 1.0), lambda: door_handle(c, -60, 0, 1.0), lambda: phone(c, 0, 0, 1.0)][i]()
            c.restore()
            germ(c, x + 80, 470, 26, t, SICK, i, scale=pop(u, rel(w, "tag1", 0.5 + i * .6) + .2))
        hand(c, 540, 1160, 0.85, dirt=0.35 * prog(u, 0.5, 2.5))
    elif u < ts - 0.3:    # Beat B: 1 Gramm Kot = bis zu 1 Billion Keime
        a = pop(u, tg - 0.25)
        c.save(); c.translate(W / 2, 620); c.scale(max(a, 1e-3), max(a, 1e-3))
        panel(c, -360, -210, 720, 420, WHITE, r=40)
        ctext(c, "1 GRAMM KOT", 0, -120, 76, NAVY, out=None, drop=False)
        ctext(c, "WIEGT SO VIEL WIE EINE BÜROKLAMMER", 0, -40, 36, BLUE, out=None, drop=False)
        c.save(); c.translate(0, 85); c.rotate(math.sin(t * 2) * 0.08); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-150, 25); c.line_to(130, 25); c.arc(130, 0, 25, math.pi / 2, -math.pi / 2); c.line_to(-130, -25)
        c.arc_negative(-130, 0, 25, -math.pi / 2, math.pi / 2); c.line_to(100, 25 - 12); c.arc(100, 0, 13, math.pi / 2, -math.pi / 2)
        c.line_to(-100, -13); stroke(c, NAVY, 20); c.restore()
        c.save(); c.translate(0, 85); c.rotate(math.sin(t * 2) * 0.08)
        c.move_to(-150, 25); c.line_to(130, 25); c.arc(130, 0, 25, math.pi / 2, -math.pi / 2); c.line_to(-130, -25)
        c.arc_negative(-130, 0, 25, -math.pi / 2, math.pi / 2); c.line_to(100, 25 - 12); c.arc(100, 0, 13, math.pi / 2, -math.pi / 2)
        c.line_to(-100, -13); stroke(c, "#B8C4DA", 9); c.restore()
        c.restore()
        tb = rel("billion", "tag1", tg + 1.5)
        big_number(c, "BIS ZU", W / 2, 760, 62, WHITE, scale=pop(u, tb - 0.5))
        big_number(c, "1 BILLION KEIME", W / 2, 880, 110, SUN, scale=pop(u, tb - 0.1) * (1 + 0.03 * math.sin(t * 8)))
        for i in range(10):
            ang = i * 0.63 + t * 0.4
            germ(c, W / 2 + 430 * math.cos(ang), 1080 + 120 * math.sin(ang), 22 + i % 3 * 6, t, [SICK, MINT, "#9BD13A"][i % 3], i,
                 scale=pop(u, tb + i * 0.06))
    else:                 # Beat C: ohne Seife bleibt es hängen
        hand(c, 700, 1100, 1.05, dirt=0.55)
        for i, (gx, gy) in enumerate(((600, 820), (790, 760), (850, 960), (640, 1020))):
            germ(c, gx, gy, 28, t, SICK, i, "boese", scale=pop(u, ts - .2 + i * .1))
        soap(c, 280, 820, 0.9, t, bubbles=False)
        p = prog(u, ts - 0.1, 0.3)
        if p > 0:
            c.move_to(160, 700); c.line_to(160 + 240 * p, 700 + 240 * p); c.move_to(400, 700); c.line_to(400 - 240 * p, 700 + 240 * p)
            c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, NAVY, 34);
            c.move_to(160, 700); c.line_to(160 + 240 * p, 700 + 240 * p); c.move_to(400, 700); c.line_to(400 - 240 * p, 700 + 240 * p)
            stroke(c, RED, 22)
        wenni(c, 280, 1110, 0.75, t, mood="eklig", look=(1, 0))


def tag2(c, u, d, t):
    header(c, u, 2, 0.2, 0.4, RED)
    th = rel("hälfte", "tag2", 4.5)
    # Wenni fasst sich immer wieder ins Gesicht
    touch = (math.sin(t * 5) + 1) / 2
    wenni(c, 540, 820, 1.25, t, mood="denkt" if u < th else "schock", look=(0, 0))
    hx, hy = 540 + 150 - 120 * touch, 990 - 220 * touch
    hand(c, hx, hy, 0.42, dirt=0.6, ang=-0.4)
    if u < th - 0.3:
        n = int(clamp((u - rel("dreiundzwanzig", "tag2", 2.0) + 0.6) / 1.6) * 23)
        if n > 0:
            big_number(c, f"{n}×", 270, 420, 130, SUN, scale=1.0)
            tag(c, "PRO STUNDE", 270, 540, pop(u, rel("dreiundzwanzig", "tag2", 2.0)), BLUE, size=46)
        tag(c, "STUDIE", 820, 430, pop(u, rel("studie", "tag2", 1.4)), LILA, size=48, ang=5)
    else:
        big_number(c, "44 %", W / 2, 440, 140, SUN, scale=pop(u, th - 0.2))
        for i, (w, x) in enumerate((("mund", 230), ("nase", 540), ("augen", 850))):
            tag(c, w.upper(), x, 1190, pop(u, rel(w, "tag2", th + 0.5 + i * .3) - .1), [RED, BLUE, LILA][i], size=58, ang=[-5, 3, -2][i])


def tag3(c, u, d, t):
    header(c, u, 3, 0.4, 0.6, ORA)
    tn = rel("nägeln", "tag3", 1.5)
    z = ease_out(prog(u, tn - 0.5, 0.8))
    c.save(); c.translate(W / 2, 720); s = 1.0 + 1.3 * z; c.scale(s, s); c.translate(22, 155 - 60 * z)
    hand(c, 0, 0, 1.0, dirt=0.9)
    c.restore()
    magnifier(c, 600 + 20 * math.sin(t * 2), 640, 190 * ease_out(prog(u, tn - .3, .5)) + 0.01)
    for i in range(7):
        a = i * 0.9 + t * 0.7
        germ(c, 600 + 120 * math.cos(a), 640 + 90 * math.sin(a), 20 + i % 2 * 8, t, [SICK, "#9BD13A", MINT][i % 3], i, "boese",
             scale=pop(u, tn + i * 0.08))
    tag(c, "KEIM-HOTSPOT", 330, 1150, pop(u, rel("genau", "tag3", 3.0) - 0.2), RED, size=56)
    wenni(c, 860, 1200, 0.6, t, mood="eklig", look=(-1, -1))


def loop(c, u, d, t):
    s = pop(u, 0.0)
    c.save(); c.translate(W / 2, 560); c.rotate(math.radians(-3)); c.scale(max(s, 1e-3), max(s, 1e-3))
    burst(c, 10, 14, 360, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 360, 18, 0.82, t * 0.3); fill_keep(c, RED); stroke(c, NAVY, 12)
    ctext(c, "ABER DAS", 0, -60, 84, WHITE, comic=True)
    ctext(c, "GEMEINSTE…", 0, 50, 104, SUN, comic=True)
    c.restore()
    wenni(c, W / 2, 1130, 1.1, t, mood="schock", squish=0.08 * math.sin(t * 20) * bump(u, 0.2, 0.4, 1.0))


def tag5(c, u, d, t):
    header(c, u, 5, 0.6, 1.0, RED, label="TAG 4+5")
    tw_ = rel("wer", "tag5", 5.0)
    if u < tw_ - 0.2:     # Beat A: bis zu 80 %
        ta = rel("achtzig", "tag5", 2.5)
        big_number(c, "BIS ZU 80 %", W / 2, 470, 120, SUN, scale=pop(u, max(0.4, ta - 1.5)))
        tag(c, "SCHÄTZUNG", W / 2, 590, pop(u, ta + 0.3), BLUE, size=44, ang=3)
        f = ease_out(prog(u, max(0.6, ta - 1.2), 1.4))
        panel(c, 140, 700, 800, 90, WHITE, r=45, ow=10)
        rrect(c, 152, 712, 776 * 0.8 * f + 1, 66, 33); fill(c, RED)
        ctext(c, "DER INFEKTIONEN ÜBER DIE HÄNDE", W / 2, 860, 46, WHITE)
        hand(c, 400, 1170, 0.6, dirt=0.7); hand(c, 680, 1170, 0.6, dirt=0.7, ang=0.0)
        for i in range(4): germ(c, 420 + i * 90, 990 + (i % 2) * 40, 20, t, SICK, i, scale=pop(u, ta + i * .1))
    else:                 # Beat B: Waschen → bis zu 21 % weniger Erkältungen
        te = rel("einundzwanzig", "tag5", tw_ + 2)
        wenni(c, 290, 900, 0.95, t, mood="froh")
        soap(c, 290, 1180, 0.6, t)
        wenni(c, 790, 900, 0.95, t + 1.1, mood="eklig", tint="#E8F5C8")
        for i in range(3): germ(c, 700 + i * 90, 640 + (i % 2) * 30, 20, t, SICK, i, "boese", scale=pop(u, tw_ + i * .1))
        tag(c, "WÄSCHT", 290, 600, pop(u, tw_), GRN, size=50); tag(c, "WÄSCHT NICHT", 790, 1180, pop(u, tw_ + .2), RED, size=46)
        big_number(c, "−21 % ERKÄLTUNGEN", W / 2, 470, 82, SUN, scale=pop(u, te - 0.2))
        tag(c, "BIS ZU", 210, 380, pop(u, te), BLUE, size=40, ang=-8)


def twist(c, u, d, t):
    tn = rel("nützliche", "twist", 3.0); tf = rel("fremde", "twist", 5.5)
    tag(c, "WENDUNG!", W / 2, 230, pop(u, 0.0), RED, size=84, ang=-3)
    if u < tf - 0.3:
        hand(c, W / 2, 1000, 1.15, dirt=0.0)
        tv = rel("verfaulen", "twist", 1.2)
        if u < tn - 0.3:
            big_number(c, "VERFAULEN? NÖ!", W / 2, 480, 80, WHITE, scale=pop(u, tv - 0.1))
        for i, (gx, gy) in enumerate(((430, 780), (640, 740), (540, 940), (680, 1000), (400, 1010))):
            good_bug(c, gx, gy, 30, t, i, scale=pop(u, tn + i * 0.1))
        tag(c, "NÜTZLICHE HAUTBAKTERIEN", W / 2, 1220, pop(u, tn + 0.3), BLUE, size=48)
        wenni(c, 880, 1180, 0.55, t, mood="froh", wave=1.0 if u > tn else 0.0)
    else:  # fremde Keime wandern von Hand zu Hand
        for i, x in enumerate((220, 540, 860)):
            hand(c, x, 1060, 0.62, dirt=0.4 + 0.2 * i, ang=(i - 1) * 0.12)
        for i in range(6):
            ph = ((u - tf) * 0.7 + i / 6) % 1
            x = 220 + 640 * ph; y = 820 - math.sin(ph * math.pi * 2) * 60
            germ(c, x, y, 24, t, SICK, i, "boese", scale=pop(u, tf + i * .05))
        big_number(c, "FREMDE KEIME", W / 2, 480, 96, SUN, scale=pop(u, tf - 0.1))
        tag(c, "→ ÜBERALL VERTEILT", W / 2, 600, pop(u, rel("verteilst", "twist", tf + 1.5) - .2), RED, size=50)


def tipp(c, u, d, t):
    tz = rel("zwanzig", "tipp", 0.5); tb = rel("bitte", "tipp", 4.0)
    frac = clamp((u - tz) / max(1.0, tb - tz - 0.3))
    stopwatch(c, 760, 600, 190, frac, f"{int(round(frac * 20))} SEK", t, BLUE)
    soap(c, 320, 700, 1.0, t)
    hand(c, 320, 1110, 0.7, dirt=0.4 * (1 - frac)); hand(c, 560, 1110, 0.7, dirt=0.4 * (1 - frac), ang=0.15)
    tag(c, "AUCH UNTER DEN NÄGELN!", W / 2, 300, pop(u, rel("nägeln", "tipp", 2.5) - .2), GRN, size=54)
    warn_panel(c, "BITTE NICHT AUSPROBIEREN", W / 2, 1650, pop(u, tb - 0.2), t)


def urteil(c, u, d, t):
    tu = rel("unangenehm", "urteil", 0.5)
    verdict(c, "UNANGENEHM", W / 2, 600, u, tu - 0.1)
    wenni(c, 300, 1120, 0.8, t, mood="eklig", look=(1, -1))
    hand(c, 760, 1180, 0.6, dirt=0.6, ang=-0.3)
    tag(c, "FÜR DICH + ALLE, DENEN DU DIE HAND GIBST", W / 2, 1640, pop(u, rel("hand", "urteil", 2.5) - .3), RED, size=40, ang=-2)


def cta(c, u, d, t):
    s = pop(u, 0.0)
    c.save(); c.translate(W / 2, 520); c.scale(max(s, 1e-3), max(s, 1e-3))
    bubble_path(c, -430 + 10, -190 + 16, 860, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -430, -190, 860, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "WAS SOLL ICH ALS", 0, -80, 72, NAVY, out=None, drop=False)
    ctext(c, "NÄCHSTES TESTEN?", 0, 20, 84, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 380, 1080, 1.0, t, mood="froh", wave=1.0)
    comment_icon(c, 790, 1040, 1.1 * pop(u, rel("kommentare", "cta", 1.5) - .2) + 0.001, t)
    tag(c, "FOLGEN FÜR MEHR WAS-WENN", W / 2, 1650, pop(u, 1.2), BLUE, size=48)


FN = {"hook": (hook, BG_SUN), "tag1": (tag1, BG_BLUE), "tag2": (tag2, BG_RED), "tag3": (tag3, BG_MINT), "loop": (loop, BG_NAVY),
      "tag5": (tag5, BG_LILA), "twist": (twist, BG_SUN), "tipp": (tipp, BG_MINT), "urteil": (urteil, BG_NAVY), "cta": (cta, BG_RED)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(A("eklig", "hook", 3.5), "boing"),
           (A("klo", "tag1", .5) - .05, "pop_1"), (A("türklinke", "tag1", 1) - .05, "door_creak"), (A("handy", "tag1", 1.5) - .05, "phone_buzz"),
           (A("billion", "tag1", 5) - .1, "impact"), (A("dreiundzwanzig", "tag2", 2) - .1, "tick_tock"),
           (A("nägeln", "tag3", 1.5) - .2, "zap"), (TM.st["loop"][0] + .05, "drumroll"),
           (A("achtzig", "tag5", 2.5) - .1, "crowd_gasp"), (A("wendung", "twist", .3) - .1, "scratch"),
           (A("zwanzig", "tipp", .5), "bubbles"), (A("unangenehm", "urteil", .5), "stempel"),
           (A("testen", "cta", 1), "notification")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "--stills":   # Kontrollbilder: Mitte jeder Szene
        for s in TM.segs:
            a, b = TM.st[s["scene"]]; fn, bg = FN[s["scene"]]
            for k, f in enumerate((0.35, 0.85)):
                tt = a + (b - a) * f
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
                background(c, bg, tt); c.save(); fn(c, tt - a, b - a, tt); c.restore(); captions(c, WORDS, tt, KEYS)
                surf.write_to_png(os.path.join(out, f"{s['scene']}_{k}.png"))
    else:
        raise SystemExit(render(TM.scene_list(FN), WORDS, KEYS, END, out, xfade=0.2))
