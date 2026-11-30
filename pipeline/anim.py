"""Stimmt das? – Vektor-Animations-Engine (cairo).
Zeichnet 1080x1920-Frames und streamt sie an ffmpeg.
Szenen sind Funktionen draw(ctx, u, d) mit u = Sekunden seit Szenenstart, d = Szenendauer.
"""
import math, random, subprocess, cairo

W, H, FPS = 1080, 1920, 30
FONT = "Poppins"

# ---------- Farben ----------
def hexc(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

NAVY = ("#34449a", "#121a3f"); PINK = ("#ff9cc0", "#d23f78"); PLUM = ("#4a1f45", "#1c0b1d")
YEL = "#FFD43B"; GUM = "#ff6fa3"; GUM_D = "#c2185b"; WHITE = "#ffffff"; INK = "#141414"
RED = "#ff3b47"; GREEN = "#2fd27a"

# ---------- Easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back(x, s=1.9):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
def prog(u, start, dur=0.35): return clamp((u - start) / dur)
def pop(u, start, dur=0.4): return back(prog(u, start, dur))

# ---------- Grundformen ----------
def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

def fill(c, col): c.set_source_rgba(*hexc(col) if isinstance(col, str) else col); c.fill()
def fill_keep(c, col): c.set_source_rgba(*hexc(col) if isinstance(col, str) else col); c.fill_preserve()
def stroke(c, col, w): c.set_line_width(w); c.set_source_rgba(*hexc(col) if isinstance(col, str) else col); c.stroke()

def shadow(c, draw_path, dy=18, blur_steps=6, alpha=0.10):
    for i in range(blur_steps, 0, -1):
        c.save(); c.translate(0, dy); draw_path(); c.set_line_width(i * 7)
        c.set_source_rgba(0, 0, 0, alpha / 2); c.stroke_preserve(); c.set_source_rgba(0, 0, 0, alpha / 3); c.fill(); c.restore()

def background(c, cols, t, dots=True, seed=1):
    g = cairo.RadialGradient(W / 2, H * 0.42, 50, W / 2, H * 0.42, H * 0.85)
    g.add_color_stop_rgba(0, *hexc(cols[0])); g.add_color_stop_rgba(1, *hexc(cols[1]))
    c.set_source(g); c.paint()
    if dots:
        rnd = random.Random(seed)
        for _ in range(55):
            x0, y0, s, r = rnd.random() * W, rnd.random() * H, 25 + rnd.random() * 50, 2 + rnd.random() * 4
            y = (y0 + t * s) % H; x = x0 + math.sin(t * 0.8 + y0) * 12
            c.arc(x, y, r, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.25 + 0.3 * rnd.random()))

def sparkle(c, x, y, r, col=YEL, a=1.0):
    c.move_to(x, y - r)
    for k in range(4):
        ang = -math.pi / 2 + k * math.pi / 2
        c.curve_to(x + 0.12 * r * math.cos(ang + 0.8), y + 0.12 * r * math.sin(ang + 0.8),
                   x + 0.12 * r * math.cos(ang + 0.8), y + 0.12 * r * math.sin(ang + 0.8),
                   x + r * math.cos(ang + math.pi / 2), y + r * math.sin(ang + math.pi / 2))
    c.close_path(); fill(c, hexc(col, a))

# ---------- Text ----------
def font(c, size, bold=True):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def text_w(c, s): return c.text_extents(s).x_advance

def text(c, s, x, y, size, col=WHITE, align="c", outline=None, ow=10, bold=True):
    font(c, size, bold)
    e = c.text_extents(s); tx = x - (e.x_advance / 2 if align == "c" else (e.x_advance if align == "r" else 0))
    ty = y + size * 0.35
    if outline:
        c.move_to(tx, ty); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, outline, ow)
    c.move_to(tx, ty); c.show_text(s) if False else c.text_path(s); fill(c, col)
    return e.x_advance

def chip(c, s, x, y, size=46, bg=YEL, fg=INK, scale=1.0, icon=None, alpha=1.0):
    """Pille mit Text, (x,y) = Mitte."""
    if scale <= 0.01 or alpha <= 0: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    font(c, size); tw = text_w(c, s); pad = size * 0.55; iw = size * 1.1 if icon else 0
    w, h = tw + 2 * pad + iw, size * 1.55
    c.push_group()
    rrect(c, -w / 2, -h / 2 + 8, w, h, h * 0.32); fill(c, (0, 0, 0, 0.28))
    rrect(c, -w / 2, -h / 2, w, h, h * 0.32); fill(c, bg)
    if icon: icon(c, -w / 2 + pad + iw * 0.4, 0, size * 0.48)
    text(c, s, -w / 2 + pad + iw, 0, size, fg, align="l")
    c.pop_group_to_source(); c.paint_with_alpha(alpha); c.restore()

def icon_check(c, x, y, r):
    c.arc(x, y, r, 0, 2 * math.pi); fill(c, GREEN)
    c.move_to(x - r * .45, y); c.line_to(x - r * .1, y + r * .38); c.line_to(x + r * .5, y - r * .35)
    c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, WHITE, r * .28)

def icon_x(c, x, y, r):
    c.arc(x, y, r, 0, 2 * math.pi); fill(c, RED)
    for a, b in ((1, 1), (1, -1)):
        c.move_to(x - r * .38 * a, y - r * .38 * b); c.line_to(x + r * .38 * a, y + r * .38 * b)
    c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, WHITE, r * .28)

def icon_warn(c, x, y, r):
    c.move_to(x, y - r); c.line_to(x + r * 1.05, y + r * .85); c.line_to(x - r * 1.05, y + r * .85); c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); fill_keep(c, "#ff9f1a"); stroke(c, "#ff9f1a", r * .25)
    text(c, "!", x, y + r * .15, r * 1.3, INK)

def stamp(c, s, x, y, u, start, col=RED, size=150, ang=-12):
    p = prog(u, start, 0.28)
    if p <= 0: return
    sc = 2.4 - 1.4 * ease_out(p); a = clamp(p * 2)
    shake = math.sin((u - start) * 60) * 10 * (1 - clamp((u - start) / 0.5)) if p >= 1 else 0
    c.save(); c.translate(x + shake, y); c.rotate(math.radians(ang)); c.scale(sc, sc)
    font(c, size); tw = text_w(c, s); w, h = tw + size * 0.8, size * 1.35
    c.push_group()
    rrect(c, -w / 2, -h / 2, w, h, 26); c.set_line_width(16); c.set_source_rgba(*hexc(col)); c.stroke()
    rrect(c, -w / 2 + 22, -h / 2 + 22, w - 44, h - 44, 14); c.set_line_width(5); c.stroke()
    text(c, s, 0, 0, size, col)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

# ---------- Figuren / Objekte ----------
def gum_ball(c, x, y, r, t=0, face="happy", squish=0.0, col=GUM, col_d=GUM_D):
    """Kaugummi-Kugel mit Gesicht – das Maskottchen."""
    c.save(); c.translate(x, y); c.scale(1 + squish, 1 - squish)
    c.save(); c.translate(0, r * 0.95); c.scale(1, 0.22); c.arc(0, 0, r * 0.85, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0, 0.22))
    g = cairo.RadialGradient(-r * .35, -r * .4, r * .1, 0, 0, r * 1.05)
    g.add_color_stop_rgba(0, *hexc("#ffc1d8")); g.add_color_stop_rgba(.55, *hexc(col)); g.add_color_stop_rgba(1, *hexc(col_d))
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.save(); c.translate(-r * .38, -r * .45); c.rotate(-0.6); c.scale(1, .55); c.arc(0, 0, r * .22, 0, 2 * math.pi); c.restore(); fill(c, (1, 1, 1, .55))
    blink = 0.12 if (t % 3.1) < 0.12 else 1.0
    for sx in (-1, 1):
        c.save(); c.translate(sx * r * .32, -r * .02); c.scale(1, blink)
        if face == "shock":
            c.arc(0, 0, r * .17, 0, 2 * math.pi); fill(c, WHITE); c.arc(0, 0, r * .08, 0, 2 * math.pi); fill(c, INK)
        else:
            c.arc(0, 0, r * .11, 0, 2 * math.pi); fill(c, INK); c.arc(r * .035, -r * .04, r * .035, 0, 2 * math.pi); fill(c, WHITE)
        c.restore()
    c.arc(-r * .55, r * .22, r * .12, 0, 2 * math.pi); fill(c, (1, .35, .5, .5)); c.arc(r * .55, r * .22, r * .12, 0, 2 * math.pi); fill(c, (1, .35, .5, .5))
    if face == "shock":
        c.save(); c.translate(0, r * .38); c.scale(1, 1.3); c.arc(0, 0, r * .12, 0, 2 * math.pi); c.restore(); fill(c, "#5a0f2c")
    elif face == "sad":
        c.arc(0, r * .48, r * .2, 1.15 * math.pi, 1.85 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, INK, r * .07)
    else:
        c.arc(0, r * .2, r * .2, 0.15 * math.pi, 0.85 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, INK, r * .07)
    c.restore()

def stomach_path(c, x, y, s):
    """Magen als J-Form, Ursprung Mitte, s = Skalierung (≈ halbe Breite)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-0.32, -1.05); c.line_to(-0.12, -1.05)
    c.curve_to(-0.10, -0.75, 0.05, -0.62, 0.35, -0.62)
    c.curve_to(0.85, -0.62, 1.05, -0.15, 0.95, 0.25)
    c.curve_to(0.85, 0.75, 0.35, 0.95, -0.05, 0.85)
    c.curve_to(-0.35, 0.78, -0.55, 0.65, -0.62, 0.62)
    c.line_to(-0.75, 0.95); c.line_to(-0.98, 0.82); c.line_to(-0.80, 0.45)
    c.curve_to(-0.70, 0.30, -0.55, 0.40, -0.40, 0.45)
    c.curve_to(-0.15, 0.52, 0.20, 0.45, 0.25, 0.10)
    c.curve_to(0.28, -0.20, -0.05, -0.30, -0.25, -0.45)
    c.curve_to(-0.36, -0.60, -0.34, -0.85, -0.32, -1.05)
    c.close_path(); c.restore()

def stomach(c, x, y, s, glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    # einfacher, freundlicher Magen: große Bohne + Speiseröhre + Ausgang
    c.move_to(-0.30, -1.15); c.curve_to(-0.30, -0.8, -0.32, -0.6, -0.42, -0.42); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, "#e06d93", 0.22)
    c.move_to(-0.30, -1.15); c.curve_to(-0.30, -0.8, -0.32, -0.6, -0.42, -0.42); stroke(c, "#ffa6c2", 0.13)
    c.move_to(0.55, 0.55); c.curve_to(0.75, 0.75, 0.6, 1.05, 0.35, 1.15); stroke(c, "#e06d93", 0.22)
    c.move_to(0.55, 0.55); c.curve_to(0.75, 0.75, 0.6, 1.05, 0.35, 1.15); stroke(c, "#ffa6c2", 0.13)
    c.save(); c.rotate(-0.45); c.scale(1.0, 0.68); c.arc(0.05, 0, 0.85, 0, 2 * math.pi); c.restore()
    g = cairo.RadialGradient(-0.2, -0.3, 0.05, 0, 0, 1.0)
    g.add_color_stop_rgba(0, *hexc("#ffd0de")); g.add_color_stop_rgba(1, *hexc("#ff7fa6"))
    c.set_source(g); c.fill_preserve(); c.set_line_width(0.06); c.set_source_rgba(*hexc("#d14a77")); c.stroke()
    if glow > 0:
        c.save(); c.rotate(-0.45); c.scale(1.0, 0.68); c.arc(0.05, 0, 0.6, 0, 2 * math.pi); c.restore(); fill(c, (1, 1, 1, 0.18 * glow))
    c.restore()

def calendar(c, x, y, s, big, small, top_col=RED, scale=1.0):
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s * scale, s * scale)
    rrect(c, -1, -0.9 + 0.08, 2, 1.9, 0.22); fill(c, (0, 0, 0, .3))
    rrect(c, -1, -0.9, 2, 1.9, 0.22); fill(c, WHITE)
    c.save(); rrect(c, -1, -0.9, 2, 1.9, 0.22); c.clip(); c.rectangle(-1, -0.9, 2, 0.5); fill(c, top_col); c.restore()
    for sx in (-0.5, 0.5):
        rrect(c, sx - 0.07, -1.05, 0.14, 0.35, 0.07); fill(c, "#555555")
    text(c, small, 0, -0.65, 0.26, WHITE)
    text(c, big, 0, 0.3, 0.95 if len(big) <= 2 else 0.6, INK)
    c.restore()

def kid(c, x, y, s, t, mood="worried"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.translate(0, 1.45); c.scale(1, 0.75); c.arc(0, 0, 0.95, math.pi, 2 * math.pi); c.restore(); fill(c, "#3b82f6")
    c.arc(0, 0, 0.8, 0, 2 * math.pi); fill(c, "#f6c9a4")
    c.arc(0, -0.05, 0.82, math.pi * 1.05, math.pi * 1.95); c.line_to(0.6, -0.3); c.curve_to(0.2, -0.55, -0.3, -0.5, -0.7, -0.25); c.close_path(); fill(c, "#6b3f1f")
    bl = 0.1 if (t % 2.7) < 0.12 else 1
    for sx in (-0.3, 0.3):
        c.save(); c.translate(sx, 0.05); c.scale(1, bl); c.arc(0, 0, 0.09, 0, 2 * math.pi); c.restore(); fill(c, INK)
    c.arc(-0.5, 0.3, 0.12, 0, 2 * math.pi); fill(c, (1, .5, .5, .45)); c.arc(0.5, 0.3, 0.12, 0, 2 * math.pi); fill(c, (1, .5, .5, .45))
    if mood == "worried":
        c.save(); c.translate(0, 0.42); c.scale(1, 1.2); c.arc(0, 0, 0.11, 0, 2 * math.pi); c.restore(); fill(c, "#7a2b2b")
        for sx in (-1, 1):
            c.move_to(sx * 0.44, -0.16); c.line_to(sx * 0.18, -0.26); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, "#6b3f1f", 0.06)
    else:
        c.arc(0, 0.28, 0.2, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 0.06)
    c.restore()

def speech_bubble(c, x, y, w, h, s_text, size, scale=1.0, tail=(-1, 1)):
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    rrect(c, -w / 2, -h / 2 + 10, w, h, 40); fill(c, (0, 0, 0, .25))
    rrect(c, -w / 2, -h / 2, w, h, 40); fill(c, WHITE)
    if tail[1] > 0:
        c.move_to(tail[0] * w * 0.15, h / 2 - 2); c.line_to(tail[0] * w * 0.32, h / 2 + 70); c.line_to(tail[0] * w * 0.02, h / 2 - 2)
    else:
        c.move_to(w / 2 - 2, -h * 0.25); c.line_to(w / 2 + 90, -h / 2 - 60); c.line_to(w / 2 - 2, h * 0.05)
    c.close_path(); fill(c, WHITE)
    lines = s_text.split("\n")
    for i, ln in enumerate(lines):
        text(c, ln, 0, (i - (len(lines) - 1) / 2) * size * 1.2, size, INK)
    c.restore()

def drop(c, x, y, r, col="#9be15d"):
    c.move_to(x, y - r * 1.6); c.curve_to(x + r * 1.1, y - r * 0.2, x + r, y + r, x, y + r)
    c.curve_to(x - r, y + r, x - r * 1.1, y - r * 0.2, x, y - r * 1.6); c.close_path(); fill(c, col)
    c.arc(x - r * .35, y - r * .1, r * .22, 0, 2 * math.pi); fill(c, (1, 1, 1, .6))

# ---------- Untertitel ----------
def captions(c, words, t, keys, y=330):
    cur = None
    for i, w in enumerate(words):
        nxt = words[i + 1]["t0"] if i + 1 < len(words) else w["t1"] + 0.6
        if w["t0"] - 0.03 <= t < nxt: cur = w; break
    if not cur: return
    s = cur["w"].upper().strip(".,!?:;\"'„“")
    if not s: return
    sc = back(clamp((t - cur["t0"] + 0.03) / 0.16), 2.4)
    sc = 0.6 + 0.4 * sc
    key = s.replace("’", "'") in keys
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    size = 84
    font(c, size); fit = 960 / max(1, text_w(c, s) + 60)  # lange Wörter (z. B. Jahreszahlen) passend verkleinern
    if fit < 1: size = int(size * fit)
    if key:
        font(c, size); tw = text_w(c, s); w, h = tw + 60, size * 1.45
        rrect(c, -w / 2, -h / 2 + 9, w, h, 22); fill(c, (0, 0, 0, .35))
        rrect(c, -w / 2, -h / 2, w, h, 22); fill(c, YEL)
        text(c, s, 0, 0, size, INK)
    else:
        text(c, s, 0, 0, size, WHITE, outline=INK, ow=16)
    c.restore()

# ---------- Rendering ----------
def render(scenes, words, keys, duration, out_path, audio=None, xfade=0.22):
    """scenes: Liste von (t0, t1, draw, bg_tuple)."""
    n = int(math.ceil(duration * FPS))
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if audio: cmd += ["-i", audio, "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)

    def draw_scene(ctx, idx, t):
        t0, t1, fn, bg = scenes[idx]
        background(ctx, bg, t, seed=idx + 3)
        ctx.save(); fn(ctx, t - t0, t1 - t0, t); ctx.restore()

    for f in range(n):
        t = f / FPS
        idx = max(i for i, s in enumerate(scenes) if s[0] <= t or i == 0)
        draw_scene(c, idx, t)
        if idx > 0 and t - scenes[idx][0] < xfade:
            a = 1 - ease_in_out((t - scenes[idx][0]) / xfade)
            c2 = cairo.Context(tmp); draw_scene(c2, idx - 1, t)
            c.set_source_surface(tmp, 0, 0); c.paint_with_alpha(a)
        captions(c, words, t, keys)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
