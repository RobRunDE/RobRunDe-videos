"""Schnelle Vorschau ohne Video: python3 preview.py videos/NNN-slug [n]  -> preview.png (Kontaktabzug n Frames)."""
import sys, os, importlib.util, cairo, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anim import W, H, background, captions, ease_in_out
folder = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
spec = importlib.util.spec_from_file_location("scenes", os.path.join(folder, "scenes.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
scenes = S.TM.scene_list(S.FN); end = S.TM.end
cols = 6; rows = math.ceil(n / cols); sw, sh = W // 4, H // 4
sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw * cols, sh * rows); sc = cairo.Context(sheet)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
for i in range(n):
    t = 0.0 if i == 0 else end * i / n
    c = cairo.Context(surf)
    idx = max(k for k, s in enumerate(scenes) if s[0] <= t or k == 0)
    t0, t1, fn, bg = scenes[idx]; background(c, bg, t, seed=idx + 3); c.save(); fn(c, t - t0, t1 - t0, t); c.restore()
    captions(c, S.WORDS, t, S.KEYS)
    sc.save(); sc.translate((i % cols) * sw, (i // cols) * sh); sc.scale(0.25, 0.25); sc.set_source_surface(surf, 0, 0); sc.paint(); sc.restore()
sheet.write_to_png(os.path.join(folder, "preview.png")); print("ok", end)
