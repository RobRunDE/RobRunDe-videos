"""„Was wenn?“ – eigener Look (Comic/Pop) auf Basis der cairo-Engine.

Farben aus dem Profilbild: Sonnengelb, Pink-Rot, Blau, Tinten-Navy, Weiß.
Schriften: Fredoka Bold (rund, fett – wie im Logo) und Bangers (Comic-Akzente),
beide liegen unter assets/fonts (OFL) und werden bei Bedarf installiert.
Maskottchen: „Wenni“ – eine lebendige Sprechblase mit Fragezeichen-Antenne.
"""
import math, os, random, shutil, subprocess, cairo
from anim import W, H, FPS, hexc, clamp, ease_out, ease_in_out, back, prog, pop, rrect, fill, fill_keep, stroke

# ---------- Farben ----------
SUN = "#FFD43B"; SUN_L = "#FFE47E"; RED = "#FF3D6E"; BLUE = "#2F7FE0"; NAVY = "#1C1640"
WHITE = "#FFFFFF"; GRN = "#2DBE6C"; ORA = "#FF8A1F"; LILA = "#7B4DFF"; MINT = "#19C2B0"
SICK = "#B7E04A"
# Szenen-Hintergründe: (Grund, Strahlen)
BG_SUN = (SUN, SUN_L); BG_BLUE = ("#2F7FE0", "#4C95EC"); BG_RED = ("#FF3D6E", "#FF628A")
BG_NAVY = ("#1C1640", "#2A2260"); BG_MINT = ("#19C2B0", "#3BD3C3"); BG_LILA = ("#7B4DFF", "#9370FF")
HOOK_COLS = [RED, BLUE, LILA, ORA, MINT]          # rotiert pro Video (Hook-Farbe)
VERDICT = {"HARMLOS": GRN, "UNANGENEHM": ORA, "GEFÄHRLICH": "#E8243C"}
OUT = 12                                           # Standard-Konturstärke

FONT_MAIN, FONT_COMIC = "Fredoka", "Bangers"

def ensure_fonts():
    src = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts")
    dst = os.path.expanduser("~/.fonts"); os.makedirs(dst, exist_ok=True)
    new = False
    for f in os.listdir(src):
        if f.endswith(".ttf") and not os.path.exists(os.path.join(dst, f)):
            shutil.copy(os.path.join(src, f), dst); new = True
    if new: subprocess.run(["fc-cache", "-f"], check=False)
ensure_fonts()

# ---------- Text ----------
def font(c, size, comic=False):
    c.select_font_face(FONT_COMIC if comic else FONT_MAIN, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def tw(c, s, size, comic=False): font(c, size, comic); return c.text_extents(s).x_advance

def ctext(c, s, x, y, size, col=WHITE, out=NAVY, ow=None, align="c", comic=False, drop=True):
    """Comic-Text: dicke Navy-Kontur + harter Versatz-Schatten."""
    font(c, size, comic); e = c.text_extents(s)
    tx = x - (e.x_advance / 2 if align == "c" else (e.x_advance if align == "r" else 0))
    ty = y + size * 0.36
    ow = ow or max(6, size * 0.16)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    if drop and out:
        c.move_to(tx + size * .06, ty + size * .08); c.text_path(s); fill_keep(c, out); stroke(c, out, ow)
    if out:
        c.move_to(tx, ty); c.text_path(s); stroke(c, out, ow)
    c.move_to(tx, ty); c.text_path(s); fill(c, col)
    return e.x_advance

def fit_size(c, s, size, maxw, comic=False):
    w = tw(c, s, size, comic)
    return size if w <= maxw else size * maxw / w

# ---------- Hintergrund: Sonnenstrahlen + Halbton-Punkte ----------
def background(c, bg, t, seed=1):
    base, ray = bg
    c.set_source_rgba(*hexc(base)); c.paint()
    cx, cy = W / 2, H * 0.46; n = 18; rot = t * 0.06 + seed
    for k in range(n):
        a0 = rot + k * 2 * math.pi / n; a1 = a0 + math.pi / n
        c.move_to(cx, cy); c.line_to(cx + 2600 * math.cos(a0), cy + 2600 * math.sin(a0))
        c.line_to(cx + 2600 * math.cos(a1), cy + 2600 * math.sin(a1)); c.close_path()
    fill(c, ray)
    # Halbton-Ecken (Comic-Raster)
    for (ox, oy) in ((0, 0), (W, H)):
        for i in range(14):
            for j in range(14):
                x = ox + (i * 46 if ox == 0 else -i * 46); y = oy + (j * 46 if oy == 0 else -j * 46)
                d = math.hypot(i, j)
                r = 11 - d * 1.0
                if r > 1: c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi)
        fill(c, (0.11, 0.09, 0.25, 0.12))
    # Vignette
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.06, 0.04, 0.15, 0.28)
    c.set_source(g); c.paint()

# ---------- Comic-Formen ----------
def burst(c, x, y, r, n=14, inner=0.72, rot=0.0):
    for k in range(2 * n):
        rr = r if k % 2 == 0 else r * inner
        a = rot + k * math.pi / n
        (c.move_to if k == 0 else c.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    c.close_path()

def panel(c, x, y, w, h, col=WHITE, r=34, ow=OUT, dy=14):
    rrect(c, x + dy * .6, y + dy, w, h, r); fill(c, NAVY)
    rrect(c, x, y, w, h, r); fill_keep(c, col); stroke(c, NAVY, ow)

def bubble_path(c, x, y, w, h, tail=(0.25, 1)):
    """Sprechblase mit Comic-Schwanz. tail=(Position 0..1 entlang Unterkante, Richtung -1/1)."""
    r = min(w, h) * 0.42
    c.new_sub_path()
    tx = x + w * tail[0]
    c.move_to(x + r, y)
    c.line_to(x + w - r, y); c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.line_to(x + w, y + h - r); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.line_to(tx + 70, y + h); c.line_to(tx - 40 * tail[1], y + h + 90); c.line_to(tx - 5, y + h)
    c.line_to(x + r, y + h); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.line_to(x, y + r); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def hook_card(c, lines, u, col, y=520, keyline=None):
    """Hook-Text ab Frame 0 in einer großen Sprechblase. lines: Liste von Zeilen.
    keyline: Index der Zeile, die in Hook-Farbe statt Navy gesetzt wird."""
    s = 0.82 + 0.18 * back(clamp(u / 0.35 + 0.35), 2.2)
    wob = math.sin(u * 3.1) * 1.2
    c.save(); c.translate(W / 2, y); c.rotate(math.radians(-2 + wob)); c.scale(s, s)
    size = 104; maxw = 0
    for ln in lines: size = min(size, fit_size(c, ln, 104, 820))
    h = len(lines) * size * 1.08 + 120; w = 940
    bubble_path(c, -w / 2 + 10, -h / 2 + 16, w, h); fill(c, NAVY)
    bubble_path(c, -w / 2, -h / 2, w, h); fill_keep(c, WHITE); stroke(c, NAVY, 14)
    for i, ln in enumerate(lines):
        yy = -h / 2 + 60 + size * 0.5 + i * size * 1.08
        cl = col if (keyline is None or i == keyline) else NAVY
        ctext(c, ln, 0, yy, size, cl, out=NAVY if cl != NAVY else None, ow=size * .1, drop=False)
    c.restore()

def tag(c, s, x, y, scale=1.0, bg=RED, fg=WHITE, size=54, ang=-4):
    """Comic-Etikett (schräge Karte) – z. B. „TAG 3“."""
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(scale, scale)
    w = tw(c, s, size, True) + size * 1.0; h = size * 1.45
    panel(c, -w / 2, -h / 2, w, h, bg, r=18, ow=9, dy=9)
    ctext(c, s, 0, 0, size, fg, out=None, comic=True, drop=False)
    c.restore()

def verdict(c, word, x, y, u, start):
    """Urteils-Stempel als Comic-Explosion. word: HARMLOS / UNANGENEHM / GEFÄHRLICH."""
    p = prog(u, start, 0.3)
    if p <= 0: return
    col = VERDICT[word]; sc = 2.2 - 1.2 * ease_out(p)
    shake = math.sin((u - start) * 55) * 9 * (1 - clamp((u - start) / 0.5)) if p >= 1 else 0
    c.save(); c.translate(x + shake, y); c.rotate(math.radians(-8)); c.scale(sc, sc)
    c.push_group()
    burst(c, 12, 16, 330, 16, 0.8, u * 0.2); fill(c, NAVY)
    burst(c, 0, 0, 330, 16, 0.8, u * 0.2); fill_keep(c, SUN); stroke(c, NAVY, 12)
    size = fit_size(c, word, 96, 470, True)
    ctext(c, "URTEIL:", 0, -78, 52, NAVY, out=None, comic=True, drop=False)
    ctext(c, word, 0, 26, size, col, out=NAVY, ow=14, comic=True)
    c.pop_group_to_source(); c.paint_with_alpha(clamp(p * 2)); c.restore()

def progress_bar(c, frac, x=90, y=1640, w=900, h=46, col=RED, label=None):
    panel(c, x, y, w, h, WHITE, r=h / 2, ow=8, dy=7)
    if frac > 0:
        rrect(c, x + 7, y + 7, max(h - 14, (w - 14) * clamp(frac)), h - 14, (h - 14) / 2); fill(c, col)
    if label: ctext(c, label, x + w / 2, y - 50, 50, WHITE, comic=True)

# ---------- Maskottchen „Wenni“ ----------
def wenni(c, x, y, s, t, mood="neugierig", look=(0, 0), wave=0.0, squish=0.0, tint=WHITE):
    """Lebendige Sprechblase mit ?-Antenne.
    mood: neugierig | schock | eklig | froh | denkt | stolz
    look: Blickrichtung (-1..1, -1..1); wave: 0..1 winkt mit rechter Hand; s≈Höhe/400."""
    c.save(); c.translate(x, y + math.sin(t * 3.2) * 6 * s); c.scale(s * (1 + squish), s * (1 - squish))
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    # Schatten am Boden
    c.save(); c.translate(0, 210); c.scale(1, 0.18); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill(c, (0.11, 0.09, 0.25, 0.3))
    # Beine
    for sx in (-1, 1):
        step = math.sin(t * 6 + (sx > 0) * math.pi) * 4
        c.move_to(sx * 55, 120); c.line_to(sx * 62, 192 + step); stroke(c, NAVY, 20)
        c.save(); c.translate(sx * 72, 200 + step); c.scale(1.5, 1); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore()
        fill_keep(c, RED); stroke(c, NAVY, 9)
    # Arme
    sway = math.sin(t * 2.4) * 0.12
    c.move_to(-150, 20); c.curve_to(-210, 50, -225, 90, -215, 130 + sway * 60); stroke(c, NAVY, 18)
    c.arc(-215, 136 + sway * 60, 22, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 8)
    def right_arm():
        if wave > 0:
            wa = math.sin(t * 12) * 0.25 * wave
            hx, hy = 150 + 95 * math.cos(-1.0 * wave + wa), 20 - 150 * wave + 40 * math.sin(wa)
            c.move_to(150, 10); c.curve_to(200, 0, hx - 10, hy + 40, hx, hy)
        else:
            hx, hy = 215, 130 - sway * 60
            c.move_to(150, 20); c.curve_to(210, 50, 225, 90, hx, hy)
        stroke(c, NAVY, 18); c.arc(hx, hy, 22, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, NAVY, 8)
    if wave <= 0: right_arm()
    # Körper = Sprechblase (Schwanz unten links)
    def body():
        c.new_sub_path()
        c.move_to(-60, 130)
        c.curve_to(-190, 125, -195, -110, -40, -140); c.curve_to(110, -165, 205, -90, 185, 10)
        c.curve_to(170, 120, 60, 140, -10, 132)
        c.line_to(-75, 175); c.line_to(-60, 130); c.close_path()
    c.save(); c.translate(10, 14); body(); fill(c, NAVY); c.restore()
    body(); fill_keep(c, tint); stroke(c, NAVY, 13)
    if wave > 0: right_arm()
    # Glanz
    c.move_to(-130, -60); c.curve_to(-120, -100, -90, -118, -55, -124); stroke(c, (1, 1, 1, 0.9) if tint != WHITE else "#DCE6FF", 12)
    # ?-Antenne (wippt)
    c.save(); c.translate(15, -150); c.rotate(math.sin(t * 4) * 0.18)
    c.move_to(0, 0); c.line_to(0, -40); stroke(c, NAVY, 12)
    c.translate(0, -95); c.rotate(0.12)
    font(c, 120, True); e = c.text_extents("?")
    c.move_to(-e.x_advance / 2, 45); c.text_path("?"); fill_keep(c, RED); stroke(c, NAVY, 9)
    c.move_to(-e.x_advance / 2, 45); c.text_path("?"); fill(c, RED)
    c.restore()
    # Gesicht
    lx, ly = look[0] * 9, look[1] * 9
    blink = (t % 3.7) < 0.12
    eye_r = {"schock": 40, "neugierig": 34}.get(mood, 32)
    for sx in (-1, 1):
        ex, ey = sx * 52, -30
        if blink or mood == "froh":
            c.arc(ex, ey + 6, 24, math.pi * 1.1, math.pi * 1.9); stroke(c, NAVY, 11)
        else:
            c.save(); c.translate(ex, ey); c.scale(0.85, 1.05); c.arc(0, 0, eye_r, 0, 2 * math.pi); c.restore()
            fill_keep(c, WHITE); stroke(c, NAVY, 8)
            pr = 15 if mood != "schock" else 11
            c.arc(ex + lx, ey + 4 + ly, pr, 0, 2 * math.pi); fill(c, NAVY)
            c.arc(ex + lx - 5, ey - 2 + ly, 5, 0, 2 * math.pi); fill(c, WHITE)
        # Augenbrauen
        if mood in ("neugierig", "denkt"):
            lift = -18 if (sx == 1) else 0
            c.move_to(ex - 22, ey - 48 + lift); c.line_to(ex + 22, ey - 52 + lift); stroke(c, NAVY, 10)
        elif mood == "eklig":
            c.move_to(ex - 22 * sx, ey - 44); c.line_to(ex + 22 * sx, ey - 56); stroke(c, NAVY, 10)
        elif mood == "schock":
            c.move_to(ex - 20, ey - 62); c.curve_to(ex - 5, ey - 74, ex + 5, ey - 74, ex + 20, ey - 62); stroke(c, NAVY, 10)
    # Wangen
    for sx in (-1, 1):
        c.save(); c.translate(sx * 98, 20); c.scale(1.4, 1); c.arc(0, 0, 14, 0, 2 * math.pi); c.restore(); fill(c, hexc(RED, 0.35))
    # Mund
    if mood == "schock":
        c.save(); c.translate(0, 45); c.scale(0.8, 1.1); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore(); fill_keep(c, NAVY); stroke(c, NAVY, 6)
        c.save(); c.translate(0, 58); c.scale(1, 0.5); c.arc(0, 0, 14, 0, 2 * math.pi); c.restore(); fill(c, RED)
    elif mood == "eklig":
        c.move_to(-34, 52)
        for k in range(1, 7): c.line_to(-34 + k * 11.3, 52 + (8 if k % 2 else -4))
        stroke(c, NAVY, 9)
        c.save(); c.translate(18, 62); c.scale(1, 1.2); c.arc(0, 0, 10, 0, math.pi); c.restore(); fill(c, RED)
    elif mood == "denkt":
        c.move_to(-20, 50); c.curve_to(-5, 44, 10, 56, 26, 46); stroke(c, NAVY, 9)
    else:  # neugierig / froh / stolz
        c.move_to(-34, 36); c.curve_to(-20, 72, 20, 72, 34, 36); c.close_path(); fill_keep(c, NAVY); stroke(c, NAVY, 7)
        c.save(); c.translate(0, 56); c.scale(1.3, 0.6); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore(); fill(c, RED)
    c.restore()

# ---------- Untertitel (Wort für Wort) ----------
def captions(c, words, t, keys, y=1420):
    cur = None
    for i, w in enumerate(words):
        nxt = words[i + 1]["t0"] if i + 1 < len(words) else w["t1"] + 0.6
        if w["t0"] - 0.03 <= t < nxt: cur = w; break
    if not cur: return
    s = cur["w"].upper().strip(".,!?:;\"'„“…")
    if not s: return
    sc = 0.65 + 0.35 * back(clamp((t - cur["t0"] + 0.03) / 0.15), 2.4)
    key = s.replace("’", "'") in keys
    c.save(); c.translate(W / 2, y); c.rotate(math.radians(-2)); c.scale(sc, sc)
    size = fit_size(c, s, 92, 880)
    w = tw(c, s, size) + 70; h = size * 1.5
    rrect(c, -w / 2 + 8, -h / 2 + 10, w, h, 24); fill(c, (0.11, 0.09, 0.25, 0.55))
    rrect(c, -w / 2, -h / 2, w, h, 24); fill_keep(c, NAVY); stroke(c, WHITE, 6)
    ctext(c, s, 0, 0, size, SUN if key else WHITE, out=None, drop=False)
    c.restore()

# ---------- Rendering ----------
def render(scenes, words, keys, duration, out_path, xfade=0.2, cap_y=1420):
    """scenes: Liste von (t0, t1, draw, bg). draw(c, u, d, t)."""
    n = int(math.ceil(duration * FPS))
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)

    def draw_scene(ctx, idx, t):
        t0, t1, fn, bg = scenes[idx]
        background(ctx, bg, t, seed=idx * 0.7)
        ctx.save(); fn(ctx, t - t0, t1 - t0, t); ctx.restore()

    for f in range(n):
        t = f / FPS
        idx = max(i for i, s in enumerate(scenes) if s[0] <= t or i == 0)
        draw_scene(c, idx, t)
        if idx > 0 and t - scenes[idx][0] < xfade:
            a = 1 - ease_in_out((t - scenes[idx][0]) / xfade)
            c2 = cairo.Context(tmp); draw_scene(c2, idx - 1, t)
            c.set_source_surface(tmp, 0, 0); c.paint_with_alpha(a)
        captions(c, words, t, keys, cap_y)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    return p.returncode

def still(draw, bg, t, out_png, words=None, keys=(), cap_y=1420):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    background(c, bg, t); c.save(); draw(c, t, 4.0, t); c.restore()
    if words: captions(c, words, t, keys, cap_y)
    surf.write_to_png(out_png)
