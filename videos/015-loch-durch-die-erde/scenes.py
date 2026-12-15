import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from waswenn import *
from waswenn_props import *
from waswenn_props import _face, _mix
from sceneutil import Timing, bump
from scenekit import *

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; END = TM.end
KEYS = {"LOCH", "ERDE", "REINSPRINGST", "RAUS", "BOHRLOCH", "ZWÖLF", "HUNDERTACHTZIG", "ZWÖLFTAUSEND", "FÜNFTAUSEND", "GRAD", "SONNE",
        "ZAUBERTUNNEL", "HITZEFEST", "LUFT", "SCHNELLER", "ACHT", "KILOMETERN", "SEKUNDE", "VERRÜCKTES", "BREMST", "SCHWERKRAFT",
        "ACHTUNDDREISSIG", "ACHTUNDDREIßIG", "MINUTEN", "ZURÜCK", "PENDEL", "JAHR", "GEFÄHRLICH", "UNMÖGLICH", "WAS-WENN"}
HOOK_COL = MINT
K = Kit(TM, HOOK_COL); rel = K.rel; stage = K.stage
EX, EY, ER = W / 2, 830, 320


def mini(c, x, y, s, t, mood, flip=0.0, look=(0, 0)):
    c.save(); c.translate(x, y); c.rotate(flip); wenni(c, 0, 0, s, t, mood=mood, look=look); c.restore()


def hook(c, u, d, t):
    tr = rel("reinspringst", "hook"); ts = rel("raus", "hook")
    earth_cut(c, W / 2, 1010, 250, t, 120)
    p = prog(u, tr, 2.6)
    y = 690 - abs(math.sin(u * 4)) * 25 if p <= 0 else 690 + 490 * (p ** 1.6)
    c.save(); c.rectangle(0, 0, W, 1262 if p > 0 else H); c.clip(); mini(c, W / 2, y, .26, t, "schock" if p > 0 else "neugierig", look=(0, 1)); c.restore()
    hook_card(c, ["WAS WENN DU EIN", "LOCH DURCH DIE ERDE", "BOHRST UND SPRINGST?"], u, HOOK_COL, y=390, keyline=1)
    tag(c, "KOMMST DU DA WIEDER RAUS?", W / 2, 1290, pop(u, ts - .9), RED, size=52, ang=-3)


def bohren(c, u, d, t):
    tz = rel("zwölf", "bohren"); th = rel("hundertachtzig", "bohren"); tf = rel("zwölftausend", "bohren")
    if u < tf - .7:
        y = 560 + 480 * ease_out(prog(u, .4, tz + .2))
        soil_layer(c, 560, t, tunnels=False)
        for k, col in enumerate(("#7A4C33", "#6B3F2E", "#B5553A")):
            c.rectangle(0, 790 + k * 180, W, 180); fill_keep(c, col); stroke(c, NAVY, 6)
        c.rectangle(W / 2 - 60, 552, 120, y - 552); fill_keep(c, "#2A2260"); stroke(c, NAVY, 8)
        drill(c, W / 2, y + 40, .85, t)
        arrow(c, 215, 590, 215, max(640, y), WHITE, 18)
        tag(c, "12 KM TIEF", 235, 500, pop(u, tz - .3), NAVY, size=64, ang=-4)
        q = pop(u, th - .3)
        if q > .01:
            thermometer(c, 850, 960, .75 * q, level=.3 + .6 * prog(u, th, .7)); tag(c, "RUND 180 °C", 835, 1130, q, RED, size=58, ang=3)
        tag(c, "TIEFSTES BOHRLOCH DER WELT", W / 2, 330, pop(u, .7), BLUE, size=54, ang=-2)
    else:
        earth_cut(c, EX, EY, ER, t)
        c.rectangle(EX - 5, EY - ER - 4, 10, 12); fill_keep(c, RED); stroke(c, NAVY, 4)
        tag(c, "SO WEIT SIND WIR", 300, 420, pop(u, tf - .6), RED, size=50, ang=-4); arrow(c, 430, 455, EX - 18, EY - ER - 22, RED, 12)
        arrow(c, EX, EY - ER + 50, EX, EY - ER + 50 + (2 * ER - 90) * ease_out(prog(u, tf - .3, .8)), WHITE, 24)
        big_number(c, "NOCH ÜBER 12.000 KM", W / 2, 1240, 96, SUN, scale=pop(u, tf - .1), ang=-2)
    stage(c, .18 * prog(u, 0, d), "SCHRITT 1: BOHREN")


def kern(c, u, d, t):
    tf = rel("fünftausend", "kern"); ts = rel("sonne", "kern")
    z = 1 + .9 * ease_in_out(prog(u, 0, 1.2))
    c.save(); c.translate(W / 2, 800); c.scale(z, z); earth_cut(c, 0, 0, 230, t); c.restore()
    big_number(c, "ÜBER 5.000 °C", W / 2, 800, 130, RED, scale=pop(u, tf - .2), ang=-4)
    q = pop(u, ts - .5)
    if q > .01:
        sun(c, 850, 420, 95 * q, t); tag(c, "SO HEISS WIE DIE SONNE", 370, 400, q, NAVY, size=54, ang=-3)
    wenni(c, 180, 1190, .42, t, mood="schock", look=(1, -1), tint="#FFC2C2")
    stage(c, .18 + .08 * prog(u, 0, d), "DIE ERDMITTE")


def magie(c, u, d, t):
    th = rel("hitzefest", "magie"); tl = rel("luft", "magie"); tz = rel("zaubertunnel", "magie")
    earth_cut(c, EX, EY, ER, t, 120, depth=ease_in_out(prog(u, tz - .4, .8)))
    if u > tz:
        for k in range(10):
            a = k * .63 + t; star(c, EX + 120 * math.sin(a * 2.1), EY - 320 + k * 70, 26, t, ph=k)
    tag(c, "ZAUBERTUNNEL", W / 2, 340, pop(u, tz - .3), LILA, size=76, ang=-3)
    tag(c, "HITZEFEST", 230, 1240, pop(u, th - .2), RED, size=60, ang=-4)
    tag(c, "OHNE LUFT", 830, 1240, pop(u, tl - .4), BLUE, size=60, ang=4)
    stage(c, .26 + .08 * prog(u, 0, d), "SCHRITT 2: ZAUBERN")


def fall(c, u, d, t):
    ts = rel("springst", "fall"); ta = rel("acht", "fall"); tm = rel("erdmitte", "fall")
    v = clamp((u - ts) / (tm - ts + .3))
    c.rectangle(250, 0, 580, 1335); fill_keep(c, "#2A2260"); stroke(c, NAVY, 14)
    cols = ("#B5653A", "#F0803C", "#FFB02E", "#FFF1A8"); k = min(3, int(v * 3.99))
    for x0 in (0, 830): c.rectangle(x0, 0, 250, 1335); fill_keep(c, cols[k]); stroke(c, NAVY, 14)
    for i in range(16):
        L = 60 + 260 * v; yy = 1400 - ((i * 211 + u * u * 520 + u * 300) % 1700); x = 290 + (i * 137) % 500
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x, yy); c.line_to(x, yy + L); stroke(c, hexc(WHITE, .55), 9)
    mini(c, W / 2 + math.sin(t * 9) * 14 * v, 800, .62, t, "schock", flip=math.sin(t * 3) * .35, look=(0, 1))
    big_number(c, "8 KM PRO SEKUNDE", W / 2, 440, 104, SUN, scale=pop(u, ta - .2), ang=-3)
    tag(c, "FAST", 270, 340, pop(u, ta - .4), RED, size=60, ang=-6)
    tag(c, "IMMER SCHNELLER!", W / 2, 1200, pop(u, rel("schneller", "fall") - .4), BLUE, size=60, ang=3)
    stage(c, .34 + .14 * prog(u, 0, d), "SCHRITT 3: SPRINGEN")


def loop(c, u, d, t):
    boom(c, "UND DANN PASSIERT", "ETWAS", "VERRÜCKTES …", t, u, LILA)
    mini(c, W / 2, 1120, .6, t, "denkt", flip=math.sin(t * 2) * .25)


def tunnel_pos(q):
    """q 0..1 = Weg durch die Erde (Sinus-Fall: langsam-schnell-langsam)."""
    return EY - (ER + 45) * math.cos(math.pi * q)


def bremse(c, u, d, t):
    tb = rel("bremst", "bremse"); tk = rel("kurz", "bremse"); ta = rel("achtunddreißig", "bremse")
    q = .5 + .5 * prog(u, 0.1, tk - .1)
    earth_cut(c, EX, EY, ER, t, 120)
    y = tunnel_pos(q); mini(c, EX, y, .25, t, "froh" if q > .97 else "schock", flip=math.pi * ease_in_out(prog(u, tk - 1.2, .8)), look=(0, -1))
    if tb - .3 < u < tk - .4:
        for x in (EX - 150, EX + 150): arrow(c, x, EY + 190, x, EY + 60, SUN, 22)
        tag(c, "SCHWERKRAFT ZIEHT ZURÜCK", W / 2, 350, pop(u, tb - .3), RED, size=54, ang=-3)
    tag(c, "KURZER STOPP!", 840, 1180, pop(u, tk - .2), GRN, size=54, ang=5)
    if u > ta - .5:
        stopwatch(c, 880, 500, 95, clamp((u - ta + .4) / .9) * .63, "", t); big_number(c, "NUR 38 MINUTEN!", 430, 370, 104, SUN, scale=pop(u, ta - .3), ang=-3)
    stage(c, .50 + .18 * prog(u, 0, d), "DIE ANDERE SEITE")


def pendel(c, u, d, t):
    tp = rel("hin", "pendel")
    q = .5 - .5 * math.cos(math.pi * (1 + u / 1.15)); earth_cut(c, EX, EY, ER, t, 120)
    for k in range(5, 0, -1):
        qq = .5 - .5 * math.cos(math.pi * (1 + max(0, u - k * .05) / 1.15)); c.arc(EX, EY - (ER + 45) + 2 * (ER + 45) * qq, 34, 0, 2 * math.pi); fill(c, hexc(WHITE, .28 - k * .04))
    mini(c, EX, EY - (ER + 45) + 2 * (ER + 45) * q, .25, t, "schock")
    arrow(c, 130, 720, 130, 560, WHITE, 26); arrow(c, 950, 940, 950, 1100, WHITE, 26)
    tag(c, "HIN UND HER …", W / 2, 320, pop(u, tp - .3), BLUE, size=66, ang=-3)
    stage(c, .68 + .1 * prog(u, 0, d), "DAS ERD-PENDEL")


def luft(c, u, d, t):
    tl = rel("luft", "luft"); tj = rel("jahr", "luft"); tf = rel("forscher", "luft")
    earth_cut(c, 330, EY, 270, t, 120)
    y = EY - 290 + 60 * prog(u, 0, d); mini(c, 330, y, .24, t, "denkt", look=(0, 1))
    for k in range(6):
        ph = (t * .7 + k / 6) % 1; x = 330 + (-38 if k % 2 else 38); yy = EY + 180 - ph * 300
        c.move_to(x, yy); c.line_to(x, yy - 46); stroke(c, hexc("#BFE6FF", 1 - abs(ph - .5) * 2), 12)
    tag(c, "UND MIT LUFT?", W / 2, 340, pop(u, tl - .3), BLUE, size=70, ang=-3)
    q = pop(u, tj - .8)
    if q > .01:
        c.save(); c.translate(820, 800); c.scale(q, q); panel(c, -180, -190, 360, 380, WHITE, r=30, ow=10)
        rrect(c, -180, -190, 360, 96, 30); fill_keep(c, RED); stroke(c, NAVY, 10)
        ctext(c, "BIS ZUR MITTE", 0, -142, 50, WHITE, out=None, comic=True, drop=False); ctext(c, "ÜBER 1", 0, 0, 120, NAVY, out=None, comic=True, drop=False)
        ctext(c, "JAHR", 0, 115, 90, RED, out=None, comic=True, drop=False); c.restore()
    tag(c, "LUFT BREMST!", 330, 1230, pop(u, tf), NAVY, size=56, ang=3)
    stage(c, .78 + .14 * prog(u, 0, d), "DER HAKEN")


def urteil(c, u, d, t):
    th = rel("gefährlich", "urteil"); tz = rel("unmöglich", "urteil")
    if u < th - .1: tag(c, "UND DAS URTEIL …", W / 2, 520, pop(u, 0), NAVY, size=60, ang=-3)
    verdict(c, "GEFÄHRLICH", W / 2, 520, u, th - .1)
    earth_cut(c, 730, 1080, 150, t, 60); wenni(c, 270, 1100, .55, t, mood="schock" if u < tz else "froh", look=(1, 0))
    tag(c, "ZUM GLÜCK UNMÖGLICH", W / 2, 1300, pop(u, tz - .4), BLUE, size=56, ang=-2)
    stage(c, .92 + .08 * prog(u, 0, d), "URTEIL")


def cta(c, u, d, t):
    K.cta(c, u, t, "FOLG MIR FÜR MEHR", "WAS-WENN!", "JEDEN TAG NEU")
    wenni(c, 300, 1090, .9, t, mood="froh", wave=1.0); globe(c, 790, 1090, 165, rot=t * .3, face="froh", t=t)


FN = {"hook": (hook, BG_LILA), "bohren": (bohren, BG_SUN), "kern": (kern, BG_NAVY), "magie": (magie, BG_MINT), "fall": (fall, BG_RED),
      "loop": (loop, BG_SUN), "bremse": (bremse, BG_BLUE), "pendel": (pendel, BG_RED), "luft": (luft, BG_LILA), "urteil": (urteil, BG_NAVY), "cta": (cta, BG_MINT)}


def sfx_events():
    A = K.at
    return TM.whooshes() + [(0.2, "riser"), (A("reinspringst", "hook") + .1, "slide_whistle"), (A("hundertachtzig", "bohren") - .2, "ding_richtig"),
        (A("fünftausend", "kern") - .2, "impact"), (A("zaubertunnel", "magie") - .2, "sparkle"), (A("springst", "fall"), "wind"),
        (TM.st["loop"][0] + .05, "drumroll"), (A("achtunddreißig", "bremse") - .3, "ding_richtig"), (A("hin", "pendel"), "boing"),
        (A("jahr", "luft") - .7, "tick_tock"), (A("gefährlich", "urteil"), "stempel"), (A("folg", "cta"), "notification")]


if __name__ == "__main__": K.main(HERE, FN, WORDS, KEYS)
