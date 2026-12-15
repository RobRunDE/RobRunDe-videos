"""Wiederkehrende Szenen-Helfer für scenes.py (ab Video 014): rel(), stage(), Haken/X, Open-Loop-Explosion, CTA-Blase, Haupt-Einstieg."""
import os, sys, math, cairo
from waswenn import *
from waswenn_props import *


def s_(v): return max(v, 1e-3)


class Kit:
    def __init__(self, tm, col):
        self.tm, self.col = tm, col

    def rel(self, word, scene, fb=0.3):
        try: return self.tm.rel(word, scene)
        except KeyError:
            print("WARNUNG: Wort fehlt:", word, scene, file=sys.stderr); return fb

    def at(self, word, scene): return self.tm.st[scene][0] + self.rel(word, scene)

    def stage(self, c, frac, label):
        progress_bar(c, frac, y=1640, col=self.col); ctext(c, label, W / 2, 1598, 42, WHITE, comic=True)

    def cta(self, c, u, t, l1, l2, l3, y=470):
        s = s_(pop(u, 0.0)); c.save(); c.translate(W / 2, y); c.scale(s, s)
        bubble_path(c, -460, -174, 940, 380, (0.3, 1)); fill(c, NAVY)
        bubble_path(c, -470, -190, 940, 380, (0.3, 1)); fill_keep(c, WHITE); stroke(c, NAVY, 14)
        ctext(c, l1, 0, -85, fit_size(c, l1, 66, 820), NAVY, out=None, drop=False)
        ctext(c, l2, 0, 10, fit_size(c, l2, 82, 820), self.col, out=NAVY, ow=8, drop=False)
        ctext(c, l3, 0, 105, fit_size(c, l3, 54, 800), RED if self.col != RED else BLUE, out=None, drop=False); c.restore()

    def main(self, here, fn, words, keys):
        tm = self.tm; out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "video_noaudio.mp4")
        if len(sys.argv) > 2 and sys.argv[2] == "--sheet":   # Kontaktabzug: 3 Bilder je Szene
            fr = [(s["scene"], f) for s in tm.segs for f in (0.0 if s is tm.segs[0] else .2, .55, .93)]
            cols = 6; rows = math.ceil(len(fr) / cols); k = .3; sw, sh = int(W * k), int(H * k)
            sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw * cols, sh * rows); sc = cairo.Context(sheet)
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            for i, (n, f) in enumerate(fr):
                a, b = tm.st[n]; tt = a + (b - a) * f; c = cairo.Context(surf); g, bg = fn[n]
                background(c, bg, tt); c.save(); g(c, tt - a, b - a, tt); c.restore(); captions(c, words, tt, keys)
                sc.save(); sc.translate(i % cols * sw, i // cols * sh); sc.scale(k, k); sc.set_source_surface(surf, 0, 0); sc.paint(); sc.restore()
            sheet.write_to_png(out)
        else: raise SystemExit(render(tm.scene_list(fn), words, keys, tm.end, out, xfade=0.2))


def boom(c, l1, l2, l3, t, u, col, y=560, r=390):
    """Open-Loop-Explosion mit drei Zeilen."""
    s = s_(pop(u, 0.0)); c.save(); c.translate(W / 2, y); c.rotate(math.radians(-3)); c.scale(s, s)
    burst(c, 10, 14, r, 18, 0.82, t * 0.3); fill(c, NAVY)
    burst(c, 0, 0, r, 18, 0.82, t * 0.3); fill_keep(c, col); stroke(c, NAVY, 12)
    ctext(c, l1, 0, -85, fit_size(c, l1, 66, 500, True), WHITE, comic=True)
    ctext(c, l2, 0, 10, fit_size(c, l2, 100, 580, True), SUN, comic=True)
    ctext(c, l3, 0, 105, fit_size(c, l3, 60, 500, True), WHITE, comic=True); c.restore()


def big_x(c, x, y, r, p):
    if p <= 0: return
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in ((NAVY, 38), (RED, 20)):
        c.move_to(x - r * p, y - r * p); c.line_to(x + r * p, y + r * p); c.move_to(x + r * p, y - r * p); c.line_to(x - r * p, y + r * p)
        stroke(c, col, w)


def arrow(c, x0, y0, x1, y1, col=WHITE, w=26):
    a = math.atan2(y1 - y0, x1 - x0); h = w * 2.1
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for cc, ww in ((NAVY, w + 16), (col, w)):
        c.move_to(x0, y0); c.line_to(x1, y1)
        for d in (2.5, -2.5): c.move_to(x1, y1); c.line_to(x1 + h * math.cos(a + d), y1 + h * math.sin(a + d))
        stroke(c, cc, ww)
