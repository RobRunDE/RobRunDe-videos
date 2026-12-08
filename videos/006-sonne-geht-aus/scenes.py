import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"SONNE", "MINUTE", "AUS", "LAMPE", "NICHTS", "SONNENLICHT", "ACHT", "MINUTEN", "ZWANZIG", "SEKUNDEN", "DUNKEL",
        "SCHLAGARTIG", "MOND", "SPIEGELT", "PLANETEN", "HIMMEL", "STERNE", "SELBST", "STERNENHIMMEL", "KALT", "KAUM",
        "SONNENFINSTERNIS", "GRAD", "TIERE", "NACHT", "GRILLEN", "ZIRPEN", "ERDE", "ANZIEHUNG", "LICHT", "HARMLOS",
        "GRUSELIG", "TESTEN", "KOMMENTARE"}
HOOK_COL = BLUE


def rel(word, scene, fb=0.3):
    try: return TM.rel(word, scene)
    except KeyError: return fb


def s_(v): return max(v, 1e-3)


def clock(c, frac, label):
    progress_bar(c, frac, y=1640, col=SUN)
    ctext(c, label, W / 2, 1600, 40, WHITE, comic=True)


def dark_disc(c, x, y, r, a):
    if a <= 0: return
    c.arc(x, y, r * 1.02, 0, 2 * math.pi); fill(c, (0.11, 0.09, 0.25, 0.78 * clamp(a)))


# ---------- Szenen ----------
def hook(c, u, d, t):
    hook_card(c, ["WAS WENN DIE SONNE", "1 MINUTE", "AUSGEHT?"], u, HOOK_COL, y=380, keyline=1)
    ta = rel("aus", "hook", 4.4)
    off = ease_in_out(prog(u, ta - .3, .5))
    sun_dim(c, 600, 1010, 190, t, off=off, face="froh" if off < .5 else "schlaf")
    switch(c, 880, 1180, 0.55, on=1 - off)
    wenni(c, 190, 1180, 0.5, t, mood="neugierig" if off < .5 else "schock", look=(1, -0.5))
    tag(c, "WIE EINE LAMPE", 600, 700, pop(u, rel("lampe", "hook", 5.2) - .3), SUN, fg=NAVY, size=50, ang=-3)


def nichts(c, u, d, t):
    sx, sy, ex, ey = 230, 560, 820, 1060
    sun_dim(c, sx, sy, 110, t, off=1.0, face="schlaf")
    globe(c, ex, ey, 170, rot=t * .15, night=0.0, face="froh", t=t)
    k = clamp(u / (d - 0.3))
    head = k * 1.0; tail = max(0.0, head - 0.45)
    if head > 0:
        x0, y0 = sx + (ex - sx) * (0.25 + .55 * tail), sy + (ey - sy) * (0.25 + .55 * tail)
        x1, y1 = sx + (ex - sx) * (0.25 + .55 * head), sy + (ey - sy) * (0.25 + .55 * head)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0, y0); c.line_to(x1, y1); stroke(c, NAVY, 54)
        c.move_to(x0, y0); c.line_to(x1, y1); stroke(c, SUN, 38)
    tag(c, "LETZTES LICHT UNTERWEGS", W / 2, 280, pop(u, 0.15), ORA, size=50, ang=-2)
    tag(c, "ERST MAL: NICHTS!", 720, 520, pop(u, rel("nichts", "nichts", 2.5) - .4), GRN, size=50, ang=4)
    tacht = rel("acht", "nichts", 5.0)
    secs = int(500 * clamp((u - tacht + .4) / 1.6))
    a = pop(u, tacht - .5)
    if a > .01:
        c.save(); c.translate(300, 1150); c.scale(a, a); stopwatch(c, 0, 0, 120, secs / 500, f"{secs // 60}:{secs % 60:02d}", t, col=ORA); c.restore()
    clock(c, 0.5 * k, "MINUTE 0 BIS 8")


def dunkel(c, u, d, t):
    td = rel("dunkel", "dunkel", 2.5); tm = rel("mond", "dunkel", 5.0); tp = rel("planeten", "dunkel", 9.0)
    nd = ease_out(prog(u, td - .6, .5))
    globe(c, 420, 760, 230, rot=t * .1, night=1.0, face="schock" if nd > .5 else "froh", t=t)
    dark_disc(c, 420, 760, 230, nd * .7)
    tag(c, "SCHLAGARTIG DUNKEL!", W / 2, 260, pop(u, td - .3), NAVY, size=58, ang=-3)
    ma = pop(u, tm - .4)
    if ma > .01:
        moon(c, 850, 520, 95 * ma, t); dark_disc(c, 850, 520, 95 * ma, prog(u, tm + .2, .6))
        tag(c, "SPIEGELT NUR", 850, 680, pop(u, rel("spiegelt", "dunkel", 7) - .3), LILA, size=42, ang=4)
    for k, (px, py, pr, col) in enumerate(((680, 1130, 55, "#E07A4F"), (860, 1080, 70, "#E8C46A"), (950, 1230, 42, "#7FC8FF"))):
        a = pop(u, tp - .5 + k * .12)
        if a > .01:
            c.arc(px + 5, py + 6, pr * a, 0, 2 * math.pi); fill(c, NAVY)
            c.arc(px, py, pr * a, 0, 2 * math.pi); fill_keep(c, col); stroke(c, NAVY, 7)
            dark_disc(c, px, py, pr * a, prog(u, tp + .3, .6))
    tag(c, "PLANETEN AUCH", 330, 1180, pop(u, tp - .3), RED, size=48, ang=-3)
    clock(c, 0.5 + 0.2 * prog(u, 0, d), "AB MINUTE 8")


def loop(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 600); c.rotate(math.radians(3)); c.scale(s, s)
    burst(c, 10, 14, 360, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, 360, 18, 0.82, t * 0.3); fill_keep(c, ORA); stroke(c, NAVY, 12)
    ctext(c, "EINS BLEIBT", 0, -55, 80, WHITE, comic=True)
    ctext(c, "AM HIMMEL…", 0, 50, 92, SUN, comic=True)
    c.restore()
    wenni(c, W / 2, 1160, 0.95, t, mood="denkt", look=(0, -1))


def sterne(c, u, d, t):
    ts = rel("sterne", "sterne", .5)
    starfield(c, t, a=prog(u, ts - .4, 1.4), n=34, y0=120, y1=1250)
    big = pop(u, ts - .3)
    star(c, W / 2, 620, 150 * big, t, col=SUN)
    tag(c, "STERNE LEUCHTEN SELBST", W / 2, 880, pop(u, rel("selbst", "sterne", 2.6) - .3), BLUE, size=52, ang=-2)
    tag(c, "MITTEN AM TAG!", W / 2, 1040, pop(u, rel("mitten", "sterne", 3.2) - .3), SUN, fg=NAVY, size=58, ang=3)
    wenni(c, 170, 1230, 0.45, t, mood="froh", look=(1, -1))
    clock(c, 0.7 + 0.1 * prog(u, 0, d), "DIE DUNKLE MINUTE")


def kalt(c, u, d, t):
    tv = rel("vergleich", "kalt", 2.3); ta = rel("aber", "kalt", 7.4)
    if u < ta - .3:
        thermometer(c, 300, 900, 1.15, level=0.72 - 0.06 * ease_in_out(prog(u, rel("grad", "kalt", 6.5) - 1, 1.0)))
        tag(c, "KAUM KÄLTER", 300, 330, pop(u, rel("kaum", "kalt", 1.3) - .2), BLUE, size=60, ang=-4)
        a = pop(u, tv - .3)
        if a > .01:
            c.save(); c.translate(740, 700); c.scale(a, a)
            sun_dim(c, 0, 0, 120, t, off=0.0)
            c.arc(40, 0, 115, 0, 2 * math.pi); fill_keep(c, "#2A2260"); stroke(c, NAVY, 10)
            c.restore()
            tag(c, "TOTALE SONNENFINSTERNIS", 740, 950, a, NAVY, size=40, ang=3)
        tag(c, "MEIST NUR EIN PAAR GRAD", 700, 1100, pop(u, rel("paar", "kalt", 6.2) - .4), ORA, size=44, ang=-2)
    else:
        tg = rel("grillen", "kalt", 9.5)
        cricket(c, 560, 1000, 1.25 * s_(pop(u, tg - .5)), t, chirp=prog(u, tg, .4))
        moon(c, 860, 360, 80, t)
        tag(c, "TIERE: NACHT-MODUS", W / 2, 560, pop(u, ta), LILA, size=56, ang=-3)
        wenni(c, 180, 1230, 0.45, t, mood="schock", look=(1, -1))
    clock(c, 0.8 + 0.2 * prog(u, 0, d), "DIE DUNKLE MINUTE")


def twist(c, u, d, t):
    tl = rel("licht", "twist", 7.8)
    on = ease_out(prog(u, tl - .4, .5))
    cx, cy = W / 2, 820
    c.save(); c.translate(cx, cy); c.scale(1, .42); c.arc(0, 0, 390, 0, 2 * math.pi); c.restore()
    c.set_dash([24, 22]); stroke(c, WHITE, 8); c.set_dash([])
    ang = t * 0.9
    gx, gy = cx + 390 * math.cos(ang), cy + 390 * .42 * math.sin(ang)
    behind = math.sin(ang) < 0
    if behind: globe(c, gx, gy, 85, rot=t * .2, night=1 - on, t=t)
    sun_dim(c, cx, cy, 150, t, off=1 - on, face="froh" if on > .5 else "schlaf")
    if not behind: globe(c, gx, gy, 85, rot=t * .2, night=1 - on, t=t)
    tag(c, "ERDE BLEIBT AUF KURS", W / 2, 280, pop(u, 0.1), GRN, size=58, ang=-3)
    tag(c, "ANZIEHUNG BLEIBT", W / 2, 1180, pop(u, rel("anziehung", "twist", 5) - .3), NAVY, size=56, ang=2)
    if u > tl - .5:
        tag(c, "LICHT WIEDER AN!", W / 2, 470, pop(u, tl - .4), SUN, fg=NAVY, size=58, ang=3)


def urteil(c, u, d, t):
    th = rel("harmlos", "urteil", 1.2)
    verdict(c, "HARMLOS", W / 2, 600, u, th - .1)
    sun_dim(c, 780, 1130, 110, t, off=0.0, face="froh")
    wenni(c, 260, 1160, 0.62, t, mood="schock" if u > rel("gruselig", "urteil", 3) - .3 else "froh", look=(1, 0))
    tag(c, "ABER GRUSELIG!", W / 2, 1600, pop(u, rel("gruselig", "urteil", 3) - .4), LILA, size=56, ang=-2)


def cta(c, u, d, t):
    s = s_(pop(u, 0.0))
    c.save(); c.translate(W / 2, 500); c.scale(s, s)
    bubble_path(c, -440 + 10, -190 + 16, 880, 380, (0.3, 1)); fill(c, NAVY)
    bubble_path(c, -440, -190, 880, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    ctext(c, "WAS SOLL ICH ALS", 0, -80, 72, NAVY, out=None, drop=False)
    ctext(c, "NÄCHSTES TESTEN?", 0, 20, 84, HOOK_COL, out=NAVY, ow=8, drop=False)
    c.restore()
    wenni(c, 300, 1090, 0.9, t, mood="froh", wave=1.0)
    comment_icon(c, 790, 1020, 1.3, t)
    tag(c, "SCHREIB'S IN DIE KOMMENTARE", W / 2, 1620, pop(u, rel("schreib", "cta", 2.5) - .3), RED, size=44)


FN = {"hook": (hook, BG_NAVY), "nichts": (nichts, BG_BLUE), "dunkel": (dunkel, BG_NAVY), "loop": (loop, BG_LILA),
      "sterne": (sterne, BG_NAVY), "kalt": (kalt, BG_MINT), "twist": (twist, BG_BLUE), "urteil": (urteil, BG_RED),
      "cta": (cta, BG_SUN)}


def sfx_events():
    A = lambda w, s, fb: TM.st[s][0] + rel(w, s, fb)
    ev = TM.whooshes()
    ev += [(0.2, "riser"), (A("aus", "hook", 4.4) - .3, "zap"), (A("acht", "nichts", 5) - .4, "tick_tock"),
           (A("dunkel", "dunkel", 2.5) - .5, "impact"), (TM.st["loop"][0] + .05, "drumroll"), (A("sterne", "sterne", .5) - .3, "sparkle"),
           (A("grillen", "kalt", 9.5) - .3, "pop_2"), (A("licht", "twist", 7.8) - .4, "level_up"),
           (A("harmlos", "urteil", 1.2), "stempel"), (A("testen", "cta", 1.5), "notification")]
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
