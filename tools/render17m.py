"""Dia 17 (Torre Eiffel) no estilo A original (Dias 1-3): motion graphics desenhados em código.
uso: python3 render17m.py stills t1 t2 ... | chunk k N
"""
import os, sys, math, random, subprocess, io
sys.path.insert(0, "/home/claude/v1/scripts"); sys.path.insert(0, "/home/claude/v1/art")
from words17 import W
import render1b as R
import cairosvg
import pieces17 as P
import people
from PIL import Image, ImageDraw, ImageFilter

Wd, Ht, FPS = 1080, 1920, 30
DIA = 17
NARR_END = W[-1][2]
TOTAL_OUT = round(NARR_END + 0.25, 2)
R.W = W; R.CHUNKS = R.build_chunks(); R.TOTAL = TOTAL_OUT
OUT = "/home/claude/v1/d17/build"; os.makedirs(OUT, exist_ok=True)
F, ANTON, MONT = R.F, R.ANTON, R.MONT
YEL, RED, WHITE, BG = R.YEL, R.RED, R.WHITE, R.BG
ease, pop, headline, stamp, radial_bg = R.ease, R.pop, R.headline, R.stamp, R.radial_bg

# ---------------- sprites (SVG -> PNG) ----------------
def rsvg(body, w, h, vb=None, ow=None, oh=None):
    vb = vb or f"0 0 {w} {h}"
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{P.DEFS}{body}</svg>'
    png = cairosvg.svg2png(bytestring=s.encode(), output_width=ow or w, output_height=oh or h)
    return Image.open(io.BytesIO(png)).convert("RGBA")

TOWER = rsvg(P.tower(400, 1290, 1250), 800, 1340)            # base em y=1290
TOWER_RUST = rsvg(P.tower(400, 1290, 1250, fill="url(#rust)", cracks=True), 800, 1340)
GENT = rsvg(P.gent(200, 760, 1.0), 400, 780)                   # silhueta, sem rosto
def person_png(**kw):
    s = people.person(**kw)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=260, output_height=380))).convert("RGBA")
MERCH = [person_png(hair="cap", hair_c=c, shirt=sh, collar=True, skin=sk) for c, sh, sk in [
    ("#4a3b2a", ("#7a5230", "#553820"), ("#eec29c", "#c98d66")),
    ("#2b2b33", ("#3b4f6b", "#26354a"), ("#e2b089", "#b97e58")),
    ("#5a2a14", ("#6b3b3b", "#4a2626"), ("#f0c7a4", "#cf966f")),
    ("#3a3a3a", ("#4a5a3a", "#323e27"), ("#c98e63", "#9b6440"))]]
COIN, BILLIMG = R.COIN, R.BILL

def tag_img(text="VENDIDA", w=300, h=160):
    t = Image.new("RGBA", (w + 40, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.line((w // 2 + 20, 0, w // 2 + 20, 40), fill=(220, 220, 220), width=5)
    d.rounded_rectangle((20, 40, w + 20, h + 40), radius=18, fill=(244, 234, 210), outline=(107, 90, 58), width=6)
    d.ellipse((w // 2 + 8, 52, w // 2 + 32, 76), fill=(107, 90, 58))
    f = F(ANTON, int(h * 0.48)); tw = d.textlength(text, font=f)
    d.text(((w + 40 - tw) / 2, 40 + h * 0.3), text, font=f, fill=RED)
    return t
TAG = tag_img()

def rot_paste(im, spr, cx, top, ang):
    r = spr.rotate(ang, resample=Image.BICUBIC, expand=True, center=(spr.width // 2, 0))
    im.alpha_composite(r, (int(cx - r.width / 2), int(top)))

def put(im, spr, cx, bottom, scale=1.0):
    s = spr if scale == 1.0 else spr.resize((max(1, int(spr.width * scale)), max(1, int(spr.height * scale))), Image.LANCZOS)
    im.alpha_composite(s, (int(cx - s.width / 2), int(bottom - s.height)))
    return s

_scaled = {}
def scaled(key, spr, sc):
    k = (key, round(sc, 3))
    if k not in _scaled: _scaled[k] = spr.resize((max(1, int(spr.width * sc)), max(1, int(spr.height * sc))), Image.LANCZOS)
    return _scaled[k]

def wine():  # fundo vinho dos Dias 1-2
    return radial_bg((92, 14, 22), (22, 6, 8), cy=0.42, r=1000)
WINE = wine(); GRAY = radial_bg((40, 40, 46), (11, 11, 12), cy=0.38, r=1000)
NIGHTB = radial_bg((30, 52, 86), (6, 10, 18), cy=0.4, r=1000)

def card(w, h, fill=(26, 26, 30, 240), outline=(80, 80, 88), r=34):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=fill, outline=outline, width=3)
    return c, d

def slide(im, c, t, t0, x, y, dur=0.35, dx=0, dy=0):
    if t < t0: return
    k = ease((t - t0) / dur)
    im.alpha_composite(c, (int(x + (1 - k) * dx), int(y + (1 - k) * dy)))

def check_row(text):
    c, d = card(700, 116)
    d.ellipse((22, 20, 98, 96), fill=RED)
    d.line((42, 40, 78, 76), fill=WHITE, width=9); d.line((78, 40, 42, 76), fill=WHITE, width=9)
    d.text((124, 30), text, font=F(MONT, 44, 800), fill=WHITE)
    return c

def shake_xy(t, t0, amp=22, dur=0.35):
    if t0 <= t < t0 + dur:
        a = amp * (1 - (t - t0) / dur); return int(random.uniform(-a, a)), int(random.uniform(-a, a))
    return 0, 0

def tape(im, text, y, angle=-6):
    R.tape(im, text, y, angle=angle)

def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)

random.seed(7)
STARS = [(random.uniform(0, Wd), random.uniform(0, 900), random.choice([2, 3, 3, 4])) for _ in range(70)]
def night_sky(im, t):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i, (x, y, r) in enumerate(STARS):
        a = 140 + int(100 * (0.5 + 0.5 * math.sin(t * 2 + i)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, a))
    im.alpha_composite(ov)

# ---------------- cenas ----------------
def s_hook(t, blur=False):
    im = NIGHTB.copy().convert("RGBA"); night_sky(im, t)
    d = ImageDraw.Draw(im)
    # skyline simples
    random.seed(3); x = -20
    while x < Wd:
        w = random.randint(90, 150); h = random.randint(140, 300)
        d.rectangle((x, 1230 - h, x + w, 1300), fill=(13, 21, 38))
        for wy in range(1230 - h + 30, 1210, 52):
            for wx in range(x + 16, x + w - 24, 36):
                if random.random() < 0.3: d.rectangle((wx, wy, wx + 14, wy + 22), fill=(255, 210, 122))
        x += w + 6
    zoom = 0.78 + 0.03 * ease(min(t, 6) / 6)
    tw = scaled("tower", TOWER, zoom)
    im.alpha_composite(tw, (int(540 - tw.width / 2), int(1250 - 1290 * zoom)))
    rot_paste(im, TAG, 720, 620, 8 * math.sin(t * 2.2))
    d = ImageDraw.Draw(im); d.rectangle((0, 1240, Wd, Ht), fill=(9, 12, 22))
    put(im, GENT, 360, 1250, 0.62)
    put(im, MERCH[0].transpose(Image.FLIP_LEFT_RIGHT), 740, 1250, 1.0)
    d = ImageDraw.Draw(im)
    d.line((410, 1030, 530, 1090), fill=(38, 42, 54), width=30); d.line((660, 1060, 560, 1092), fill=(122, 82, 48), width=30)
    d.ellipse((520, 1074, 572, 1112), fill=(238, 194, 156), outline=(42, 26, 10), width=3)
    im = im.convert("RGB")
    if blur: return Image.eval(im.filter(ImageFilter.GaussianBlur(10)), lambda p: int(p * 0.5))
    tape(im, "CASO REAL", 1560)
    return im

def scene_hook(t):
    im = s_hook(t)
    headline(im, "A TORRE EIFFEL", t, 2.0, y=360, color=YEL, size=110)
    stamp(im, "NUNCA FOI DELE", t, 4.3, 1090, color=RED, angle=-7, size=110)
    return im

def scene_doc(t):  # 6.1 - 9.4
    im = GRAY.copy().convert("RGBA")
    c = Image.new("RGBA", (640, 820), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, 639, 819), fill=(244, 234, 210), outline=(107, 90, 58), width=6)
    d.text((320, 70), "RÉPUBLIQUE FRANÇAISE", font=F(ANTON, 52), fill=(40, 40, 60), anchor="mm")
    d.text((320, 130), "Ministère des Postes et Télégraphes", font=F(MONT, 28, 700), fill=(90, 80, 70), anchor="mm")
    d.line((60, 170, 580, 170), fill=(107, 90, 58), width=4)
    d.text((320, 225), "CONFIDENTIEL", font=F(ANTON, 46), fill=RED, anchor="mm")
    for i in range(11): d.line((70, 290 + i * 38, 570 - (i % 3) * 60, 290 + i * 38), fill=(168, 151, 122), width=8)
    slide(im, c, t, 6.1, 220, 380, dur=0.45, dy=900)
    if t >= 7.7:  # selo de cera carimbando
        k = (t - 7.7) / 0.22; sc = 1.8 - 0.8 * ease(k)
        s = Image.new("RGBA", (240, 240), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
        sd.ellipse((10, 10, 230, 230), fill=(190, 28, 40), outline=(120, 14, 20), width=10)
        sd.ellipse((50, 50, 190, 190), outline=(240, 120, 120), width=6)
        sd.text((120, 120), "RF", font=F(ANTON, 90), fill=(250, 210, 210), anchor="mm")
        s = s.resize((int(240 * sc), int(240 * sc)), Image.LANCZOS)
        im.alpha_composite(s, (int(700 - s.width / 2), int(1050 - s.height / 2)))
    dx, dy = shake_xy(t, 7.92)
    im = im.convert("RGB")
    if dx or dy: im = Image.fromarray(__import__("numpy").roll(__import__("numpy").array(im), (dy, dx), (0, 1)))
    headline(im, "PAPEL OFICIAL", t, 6.3, y=250, color=WHITE, size=120)
    return im

def scene_hotel(t):  # 9.4 - 12.6
    im = WINE.copy().convert("RGBA")
    c, d = card(860, 560, fill=(250, 246, 236, 250), outline=(214, 170, 80), r=40)
    d.rounded_rectangle((20, 20, 839, 539), radius=30, outline=(214, 170, 80), width=4)
    d.text((430, 150), "HÔTEL DE CRILLON", font=F(ANTON, 96), fill=(40, 26, 14), anchor="mm")
    d.text((430, 240), "Place de la Concorde · Paris", font=F(MONT, 38, 700), fill=(120, 96, 60), anchor="mm")
    slide(im, c, t, 9.4, 110, 480, dur=0.4, dx=-1000)
    d = ImageDraw.Draw(im)
    for i in range(5):
        t0 = 10.4 + i * 0.22
        if t >= t0:
            k = pop((t - t0) / 0.3)
            star(d, 230 + i * 155, 860, 58 * k, (245, 197, 24))
    im = im.convert("RGB")
    headline(im, "HOTEL DE LUXO", t, 9.6, y=250, color=WHITE, size=120)
    return im

def invite(i):
    c, d = card(820, 150)
    d.ellipse((24, 30, 114, 120), fill=(214, 170, 80))
    d.rectangle((48, 58, 90, 92), outline=(40, 26, 14), width=5); d.line((48, 58, 69, 78, 90, 58), fill=(40, 26, 14), width=5)
    d.text((140, 26), f"Para: sucateiro nº {i + 1}", font=F(MONT, 32, 700), fill=(175, 172, 168))
    d.text((140, 74), "Reunião secreta no hotel", font=F(MONT, 44, 800), fill=WHITE)
    return c
INV = [invite(i) for i in range(5)]
def scene_invite(t):  # 12.6 - 17.6
    im = GRAY.copy().convert("RGBA")
    for i in range(5): slide(im, INV[i], t, 13.3 + i * 0.4, 130, 380 + i * 140, dur=0.3, dx=1000)
    im = im.convert("RGB")
    headline(im, "CONVITE", t, 12.8, y=250, color=YEL, size=130)
    stamp(im, "CONFIDENCIAL", t, 16.6, 1170, color=RED, angle=-6, size=88)
    return im

ROWS = [(20.4, "Cara demais de manter"), (21.8, "Cheia de defeitos"), (24.1, "Vai ser desmontada")]
def scene_plan(t):  # 17.6 - 25.0
    im = GRAY.copy().convert("RGBA")
    k = ease((t - 17.6) / 0.5)
    tw = scaled("rust", TOWER_RUST, 0.5)
    im.alpha_composite(tw, (int(760 + (1 - k) * 400), 1240 - int(1290 * 0.5)))
    for i, (t0, s) in enumerate(ROWS): slide(im, check_row(s), t, t0, 50, 470 + i * 140, dur=0.3, dx=-900)
    im = im.convert("RGB")
    headline(im, "A \"NOTÍCIA\"", t, 17.8, y=250, color=YEL, size=124)
    return im

def scene_money(t):  # 25.0 - 27.6
    im = R.money_bg(t - 25.0) if hasattr(R, "money_bg") else WINE.copy()
    im = im.convert("RGBA")
    tw = scaled("tower", TOWER, 0.55)
    im.alpha_composite(tw, (int(540 - tw.width / 2), 1240 - int(1290 * 0.55)))
    im = im.convert("RGB")
    headline(im, "QUEM DÁ MAIS?", t, 25.2, y=250, color=WHITE, size=130)
    stamp(im, "MAIOR LANCE", t, 26.4, 820, color=YEL, angle=-6, size=130)
    return im

def scene_year(t):  # 27.6 - 29.9
    im = WINE.copy().convert("RGBA")
    tw = scaled("tower", TOWER, 0.7).copy(); a = tw.getchannel("A").point(lambda p: p * 0.18); tw.putalpha(a)
    im.alpha_composite(tw, (int(540 - tw.width / 2), 1250 - int(1290 * 0.7)))
    im = im.convert("RGB"); d = ImageDraw.Draw(im)
    u = ease((t - 27.75) / 0.8); year = int(round(2026 - (2026 - 1925) * u)) if t >= 27.75 else 2026
    f = F(ANTON, 330); s = str(year)
    d.text((540, 760), s, font=f, fill=YEL if t >= 28.55 else WHITE, anchor="mm", stroke_width=12, stroke_fill=(0, 0, 0))
    headline(im, "PARIS", t, 27.7, y=330, color=WHITE, size=130)
    return im

TAG2 = tag_img("VENDIDA")
def scene_twice(t):  # 29.9 - 32.2
    im = NIGHTB.copy().convert("RGBA"); night_sky(im, t)
    tw = scaled("tower", TOWER, 0.78)
    im.alpha_composite(tw, (int(540 - tw.width / 2), 1240 - int(1290 * 0.78)))
    for t0, cx, top, a in [(30.5, 330, 560, -10), (31.1, 760, 700, 10)]:
        if t >= t0:
            k = pop((t - t0) / 0.3); tg = TAG2.resize((max(1, int(TAG2.width * k)), max(1, int(TAG2.height * k))))
            rot_paste(im, tg, cx, top, a + 5 * math.sin(t * 3))
    im = im.convert("RGB")
    stamp(im, "MAIS DE UMA VEZ", t, 31.2, 1130, color=RED, angle=-6, size=100)
    return im

def scene_profile(t):  # 32.2 - 35.7
    im = WINE.copy().convert("RGBA")
    k = ease((t - 32.2) / 0.6); top = 330 + int((1 - k) * 200)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((110, top, Wd - 110, top + 860), radius=40, fill=(22, 22, 26, 240), outline=R.PURPLE, width=4)
    put(im, GENT, 540, top + 560, 0.66)
    d = ImageDraw.Draw(im)
    name = "VICTOR LUSTIG" if t >= 34.5 else "\"CONDE\""
    d.text((540, top + 640), name, font=F(ANTON, 96), fill=WHITE if t < 34.5 else YEL, anchor="mm")
    d.text((540, top + 740), "Golpista · se dizia conde", font=F(MONT, 40, 600), fill=(222, 220, 216), anchor="mm")
    d.text((540, top + 805), "ILUSTRAÇÃO: SILHUETA, SEM FOTO REAL", font=F(MONT, 28, 700), fill=(150, 148, 144), anchor="mm")
    return im.convert("RGB")

def money_box(im, cx, cy, sc=1.0):
    d = ImageDraw.Draw(im)
    w, h = 560 * sc, 440 * sc
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=int(24 * sc), fill=(138, 90, 44), outline=(58, 36, 18), width=10)
    d.rounded_rectangle((cx - w / 2 + 34, cy - h / 2 + 34, cx + w / 2 - 34, cy + h / 2 - 34), radius=14, outline=(90, 58, 28), width=8)
    for x in (cx - w / 3, cx + w / 3):
        d.ellipse((x - 40 * sc, cy - h / 2 + 60 * sc - 40 * sc, x + 40 * sc, cy - h / 2 + 60 * sc + 40 * sc), fill=(217, 164, 65), outline=(58, 36, 18), width=6)
    d.rectangle((cx - 120 * sc, cy + h / 2 - 70 * sc, cx + 120 * sc, cy + h / 2 - 40 * sc), fill=(17, 17, 17))
    d.line((cx + w / 2, cy, cx + w / 2 + 90 * sc, cy), fill=(217, 164, 65), width=int(18 * sc))
    d.line((cx + w / 2 + 90 * sc, cy, cx + w / 2 + 90 * sc, cy - 90 * sc), fill=(217, 164, 65), width=int(18 * sc))
    d.text((cx, cy - 10), "?", font=F(ANTON, int(150 * sc)), fill=YEL, anchor="mm")

random.seed(21)
OUTB = [(random.uniform(-260, 260), random.uniform(0.7, 1.3), random.uniform(-40, 40), random.uniform(0, 1)) for _ in range(16)]
def scene_box(t):  # 35.7 - 41.8
    im = NIGHTB.copy().convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i in range(13): d.rectangle((0, i * 150, Wd, i * 150 + 75), fill=(230, 36, 52, 26))
    im.alpha_composite(ov)
    if t >= 38.3:
        k = pop((t - 38.3) / 0.35)
        money_box(im, 540, 770, 0.3 + 0.7 * k)
    if t >= 39.9:  # notas saindo pela fenda
        for dx, sp, a, ph in OUTB:
            u = ((t - 39.9) * 0.7 * sp + ph) % 1.0
            x = 540 + dx * u; y = 960 + 330 * u
            b = BILLIMG.rotate(a * u * 2, expand=True)
            im.alpha_composite(b, (int(x - b.width / 2), int(y - b.height / 2)))
    im = im.convert("RGB")
    headline(im, "ESTADOS UNIDOS", t, 36.0, y=250, color=WHITE, size=110)
    if t >= 39.9: headline(im, "\"COPIAVA\" DINHEIRO", t, 39.9, y=380, color=YEL, size=90)
    return im

def bars(im, k):
    d = ImageDraw.Draw(im)
    y1 = max(0, int(-80 + (Ht + 80) * k))
    for i in range(7):
        x = 60 + i * 160
        d.rectangle((x, -10, x + 34, y1), fill=(70, 72, 80)); d.rectangle((x + 6, -10, x + 14, y1), fill=(130, 132, 140))
    d.rectangle((0, y1 - 40, Wd, y1), fill=(70, 72, 80))

def scene_jail(t):  # 41.8 - 45.1
    im = WINE.copy().convert("RGBA")
    for i, (x, y, a) in enumerate([(300, 700, -12), (540, 650, 4), (780, 720, 15), (420, 900, 8), (680, 920, -6)]):
        c, d = card(300, 140, fill=(95, 174, 79, 255), outline=(31, 74, 26), r=14)
        d.text((150, 70), "US$ 100", font=F(ANTON, 60), fill=(31, 74, 26), anchor="mm")
        c = c.rotate(a, expand=True); im.alpha_composite(c, (int(x - c.width / 2), int(y - c.height / 2)))
    im = im.convert("RGB")
    if t >= 42.3: bars(im, ease((t - 42.3) / 0.35))
    dx, dy = shake_xy(t, 42.6)
    if dx or dy: im = Image.fromarray(__import__("numpy").roll(__import__("numpy").array(im), (dy, dx), (0, 1)))
    headline(im, "NOTAS FALSAS", t, 43.0, y=250, color=YEL, size=120)
    stamp(im, "PRESO", t, 42.4, 1120, color=RED, angle=-7, size=170)
    return im

def scene_escape(t):  # 45.1 - 49.0
    im = GRAY.copy().convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    for r in range(15):
        for c in range(8):
            x = c * 180 + (90 if r % 2 else 0) - 90
            d.rectangle((x, 300 + r * 70, x + 172, 300 + r * 70 + 64), fill=(42, 51, 70), outline=(26, 32, 48), width=3)
    d.rectangle((390, 330, 690, 560), fill=(5, 7, 12), outline=(17, 17, 17), width=10)
    for i in range(5): d.rectangle((416 + i * 60, 330, 430 + i * 60, 560), fill=(90, 90, 96))
    L = int(ease((t - 45.3) / 1.0) * 640) if t >= 45.3 else 0
    for y in range(560, 560 + L, 64):
        d.line((540, y, 552, y + 32), fill=(244, 244, 244), width=40); d.line((552, y + 32, 540, y + 64), fill=(244, 244, 244), width=40)
        d.ellipse((520, y + 52, 572, y + 76), fill=(220, 220, 220))
    sweep = 0.5 + 0.5 * math.sin((t - 45.1) * 1.4)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).polygon([(0, 200 + sweep * 300), (Wd, 600 + sweep * 300), (Wd, 760 + sweep * 300), (0, 380 + sweep * 300)], fill=(245, 197, 24, 50))
    im.alpha_composite(ov)
    im = im.convert("RGB")
    headline(im, "FUGIU", t, 45.3, y=250, color=WHITE, size=150)
    if t >= 46.8:
        dd = ImageDraw.Draw(im); n = min(27, 1 + int(26 * ease((t - 47.6) / 0.9))) if t >= 47.6 else 1
        c, cd = card(560, 220); cd.text((280, 70), "RECAPTURADO EM", font=F(MONT, 36, 800), fill=(200, 198, 194), anchor="mm")
        cd.text((280, 150), f"{n} DIA{'S' if n > 1 else ''}", font=F(ANTON, 100), fill=YEL, anchor="mm")
        im = im.convert("RGBA"); slide(im, c, t, 46.8, 260, 960, dur=0.3, dy=300); im = im.convert("RGB")
    return im

def alcatraz_card():
    im = Image.new("RGBA", (860, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 859, 639), radius=36, fill=(14, 35, 64), outline=RED, width=8)
    d.ellipse((620, 60, 720, 160), fill=(244, 234, 210)); d.ellipse((650, 50, 750, 150), fill=(14, 35, 64))
    d.polygon([(60, 470), (180, 330), (420, 300), (660, 310), (800, 470)], fill=(58, 58, 64))
    d.rectangle((250, 230, 640, 330), fill=(201, 194, 176), outline=(17, 17, 17), width=5)
    for i in range(9): d.rectangle((272 + i * 40, 255, 290 + i * 40, 300), fill=(17, 17, 17))
    d.rectangle((170, 170, 200, 330), fill=(224, 220, 207))
    d.rectangle((0, 470, 859, 610), fill=(14, 35, 64))
    for x in range(20, 860, 120):
        for y in (500, 560): d.arc((x, y, x + 60, y + 30), 180, 360, fill=(61, 106, 154), width=5)
    return im
ALC = alcatraz_card()
def scene_alcatraz(t):  # 49.0 - 50.9
    im = NIGHTB.copy().convert("RGBA"); night_sky(im, t)
    slide(im, ALC, t, 49.0, 110, 470, dur=0.4, dy=900)
    im = im.convert("RGB")
    headline(im, "ALCATRAZ", t, 49.9, y=280, color=WHITE, size=150)
    return im

def scene_end(t):
    im = s_hook(t, blur=True)
    headline(im, "VOCÊ TERIA", t, 51.0, y=440, color=WHITE, size=150)
    headline(im, "COMPRADO?", t, 51.8, y=640, color=YEL, size=200)
    return im

SCENES = [(0, 6.1, scene_hook), (6.1, 9.4, scene_doc), (9.4, 12.6, scene_hotel), (12.6, 17.6, scene_invite),
          (17.6, 25.0, scene_plan), (25.0, 27.6, scene_money), (27.6, 29.9, scene_year), (29.9, 32.2, scene_twice),
          (32.2, 35.7, scene_profile), (35.7, 41.8, scene_box), (41.8, 45.1, scene_jail), (45.1, 49.0, scene_escape),
          (49.0, 50.9, scene_alcatraz), (50.9, 999, scene_end)]

def dia_tag(im, t):
    if t >= 3.0: return
    d = ImageDraw.Draw(im); f = F(ANTON, 44); s = f"DIA {DIA}/30"
    w = d.textlength(s, font=f); x0 = (Wd - w) / 2 - 22; y0 = 256
    d.rectangle((x0, y0, x0 + w + 44, y0 + 62), fill=YEL); d.text((x0 + 22, y0 + 4), s, font=f, fill=(11, 11, 12))

def comenta_band(im, t):
    t0 = NARR_END - 2.0
    if t < t0: return
    k = ease((t - t0) / 0.3); f = F(ANTON, 92); d0 = ImageDraw.Draw(im)
    a, b = "COMENTA ", "▼"; wa, wb = d0.textlength(a, font=f), d0.textlength(b, font=f)
    h = 140; band = Image.new("RGBA", (int(wa + wb + 80), h), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    bd.rectangle((0, 0, band.width - 1, h - 1), fill=YEL + (255,), outline=(0, 0, 0, 255), width=8)
    bd.text((40, 12), a, font=f, fill=(11, 11, 12)); bd.text((40 + wa, 12), b, font=f, fill=(215, 25, 42))
    sc = 0.6 + 0.4 * k; nw, nh = int(band.width * sc), int(h * sc)
    band = band.resize((nw, nh), Image.LANCZOS); im.paste(band, ((Wd - nw) // 2, 1160 - nh // 2), band)

def frame_out(t, fi):
    for a, b, fn in SCENES:
        if a <= t < b: im = fn(t); break
    im = im.convert("RGBA"); dia_tag(im, t)
    im = R.finish(im, t, fi).convert("RGB")
    R.chrome(im, min(t, TOTAL_OUT)); R.captions(im, t)
    im = im.convert("RGBA"); comenta_band(im, t)
    return im.convert("RGB")

def render_chunk(k, N):
    nf = round(TOTAL_OUT * FPS); per = -(-nf // N); f0, f1 = k * per, min(nf, (k + 1) * per)
    tmp, dst = f"{OUT}/c{k}.tmp.mp4", f"{OUT}/c{k}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{Wd}x{Ht}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for fi in range(f0, f1): p.stdin.write(frame_out(fi / FPS, fi).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, dst)
    else: raise SystemExit("chunk failed")

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for T in map(float, sys.argv[2:]): frame_out(T, int(T * FPS)).save(f"{OUT}/m_{T:05.2f}.jpg", quality=85)
    else:
        render_chunk(int(sys.argv[2]), int(sys.argv[3]))
