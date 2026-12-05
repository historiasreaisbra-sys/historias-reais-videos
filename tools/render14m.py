"""Dia 14 (velório falso) no estilo A original: motion graphics desenhados em código.
uso: python3 render14m.py stills t1 t2 ... | chunk k N | hook out.jpg
"""
import os, sys, math, random, subprocess, io
sys.path.insert(0, "/home/claude/v1/scripts"); sys.path.insert(0, "/home/claude/v1/art")
from words14 import W
import render1b as R
import cairosvg
import people
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

Wd, Ht, FPS = 1080, 1920, 30
DIA = 14
NARR_END = W[-1][2]
TOTAL_OUT = round(NARR_END + 0.25, 2)
R.W = W; R.CHUNKS = R.build_chunks(); R.TOTAL = TOTAL_OUT
OUT = "/home/claude/v1/d14/build"; os.makedirs(OUT, exist_ok=True)
F, ANTON, MONT = R.F, R.ANTON, R.MONT
YEL, RED, WHITE, BG = R.YEL, R.RED, R.WHITE, R.BG
ease, pop, headline, stamp, radial_bg = R.ease, R.pop, R.headline, R.stamp, R.radial_bg
SP = "/home/claude/v1/sprites"

def L(n, w=None):
    im = Image.open(f"{SP}/{n}.png").convert("RGBA")
    return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS) if w else im
def person_png(w=260, **kw):
    s = people.person(**kw)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=w, output_height=int(w * 760 / 520)))).convert("RGBA")

YT1 = person_png(hair="cap", hair_c="#c1121f", shirt=("#2f6fb0", "#1f4a78"), skin=("#eec29c", "#c98d66"))
YT2 = person_png(hair="curly", hair_c="#1d1d1f", shirt=("#e0a020", "#a87410"), skin=("#8d5a3b", "#6a3f26"), glasses="reg")
OLD = [person_png(220, hair="short", hair_c="#d8d8d8", shirt=("#5d7a6e", "#3e564c"), skin=("#f2d0b5", "#d4a385"), glasses="reg", expr="sad"),
       person_png(220, hair="long", hair_c="#e4e4e4", shirt=("#8a5a7a", "#5e3a54"), skin=("#f0c7a4", "#cf966f"), expr="sad"),
       person_png(220, hair="bald", hair_c="#bbbbbb", shirt=("#6a5a8a", "#463a5e"), skin=("#c98e63", "#9b6440"), glasses="reg", expr="sad"),
       person_png(220, hair="long", hair_c="#cfcfcf", shirt=("#4f6fa8", "#334c7a"), skin=("#8d5a3b", "#6a3f26"), glasses="reg", expr="sad"),
       person_png(220, hair="short", hair_c="#eeeeee", shirt=("#8a6a4a", "#5e4630"), skin=("#e9b994", "#c48661"), expr="sad")]
PHONE = L("phone", 300)
COIN, BILLIMG = R.COIN, R.BILL

def rsvg(body, w, h):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=w, output_height=h))).convert("RGBA")

GRAD = '''<defs><linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b200f"/><stop offset="0.5" stop-color="#7a4520"/><stop offset="1" stop-color="#3b200f"/></linearGradient>
<linearGradient id="dark" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0c0d12"/><stop offset="0.5" stop-color="#2a2e3a"/><stop offset="1" stop-color="#0c0d12"/></linearGradient>
<radialGradient id="flame" cx="0.5" cy="0.6" r="0.5"><stop offset="0" stop-color="#fff3b0"/><stop offset="1" stop-color="#ff9a20" stop-opacity="0"/></radialGradient></defs>'''
COFFIN = rsvg(GRAD + '''
<polygon points="80,140 820,140 880,260 820,380 80,380 20,260" fill="url(#wood)" stroke="#1e0f06" stroke-width="8"/>
<polygon points="110,170 790,170 840,260 790,350 110,350 60,260" fill="none" stroke="#c8913f" stroke-width="6"/>
<rect x="90" y="380" width="720" height="40" fill="#2a1508"/><rect x="140" y="420" width="30" height="120" fill="#2a1508"/><rect x="730" y="420" width="30" height="120" fill="#2a1508"/>
<path d="M120 140 Q450 40 780 140 Z" fill="#5a3218" stroke="#1e0f06" stroke-width="6"/>
<rect x="350" y="230" width="200" height="60" rx="8" fill="#c8913f"/>''', 900, 560)

def wreath(col):
    s = GRAD
    for i in range(18):
        a = i / 18 * 2 * math.pi; x = 160 + 110 * math.cos(a); y = 160 + 110 * math.sin(a)
        c = [col, "#ffffff", col, "#f3c4d2"][i % 4]
        s += f'<circle cx="{x}" cy="{y}" r="40" fill="#2f5a2a"/><circle cx="{x}" cy="{y}" r="26" fill="{c}"/><circle cx="{x}" cy="{y}" r="8" fill="#ffd34d"/>'
    s += '<path d="M120 270 L160 230 L200 270 L190 420 L160 380 L130 420 Z" fill="#7a1018"/>'
    s += '<line x1="160" y1="280" x2="80" y2="560" stroke="#3a2a1a" stroke-width="10"/><line x1="160" y1="280" x2="240" y2="560" stroke="#3a2a1a" stroke-width="10"/>'
    return rsvg(s, 320, 560)
WREATH_R, WREATH_W = wreath("#c1121f"), wreath("#ffffff")
CANDLE = rsvg(GRAD + '<rect x="40" y="90" width="40" height="200" fill="#f4ead2" stroke="#b9ab8a" stroke-width="4"/><ellipse cx="60" cy="60" rx="30" ry="50" fill="url(#flame)"/><ellipse cx="60" cy="70" rx="9" ry="18" fill="#ffd34d"/><rect x="25" y="290" width="70" height="20" fill="#c8913f"/>', 120, 320)
ENVELOPE = rsvg('<rect x="10" y="10" width="300" height="190" rx="10" fill="#c9a36b" stroke="#6b4e24" stroke-width="6"/><path d="M10 10 L160 120 L310 10" fill="none" stroke="#6b4e24" stroke-width="6"/>'
                '<rect x="200" y="-30" width="120" height="56" rx="6" fill="#5fae4f" stroke="#1f4a1a" stroke-width="4" transform="rotate(12 260 0)"/><rect x="180" y="-20" width="120" height="56" rx="6" fill="#6cc05a" stroke="#1f4a1a" stroke-width="4" transform="rotate(-8 240 8)"/>', 340, 220)
SIL = rsvg(GRAD + '<path d="M60 760 Q60 480 160 450 L240 450 Q340 480 340 760 Z" fill="url(#dark)" stroke="#000" stroke-width="5"/>'
           '<ellipse cx="200" cy="330" rx="95" ry="110" fill="#14161d"/><path d="M100 300 Q110 190 200 185 Q300 190 305 300 Q250 250 200 252 Q150 250 100 300 Z" fill="#0a0b0f"/>'
           '<path d="M95 290 L330 290 L330 270 L240 262 Z" fill="#0a0b0f"/>', 400, 780)
GAVEL = rsvg('<rect x="40" y="300" width="360" height="60" rx="14" fill="#6b3a18" stroke="#2a1508" stroke-width="6"/>'
             '<g transform="rotate(-30 220 170)"><rect x="200" y="140" width="250" height="34" rx="12" fill="#8a4f22" stroke="#2a1508" stroke-width="6"/><rect x="110" y="80" width="110" height="160" rx="22" fill="#8a4f22" stroke="#2a1508" stroke-width="6"/><rect x="104" y="110" width="122" height="20" fill="#c8913f"/><rect x="104" y="190" width="122" height="20" fill="#c8913f"/></g>', 460, 400)

def put(im, spr, cx, bottom, scale=1.0):
    s = spr if scale == 1.0 else spr.resize((max(1, int(spr.width * scale)), max(1, int(spr.height * scale))), Image.LANCZOS)
    im.alpha_composite(s, (int(cx - s.width / 2), int(bottom - s.height)))

def put_pop(im, spr, cx, bottom, t, t0, dur=0.3):
    if t < t0: return
    put(im, spr, cx, bottom, max(0.01, pop((t - t0) / dur)))

def card(w, h, fill=(26, 26, 30, 240), outline=(80, 80, 88), r=34):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=fill, outline=outline, width=3)
    return c, d

def slide(im, c, t, t0, x, y, dur=0.35, dx=0, dy=0):
    if t < t0: return
    k = ease((t - t0) / dur)
    im.alpha_composite(c, (int(x + (1 - k) * dx), int(y + (1 - k) * dy)))

def shake(im, t, t0, amp=22, dur=0.35):
    if t0 <= t < t0 + dur:
        a = amp * (1 - (t - t0) / dur); dx, dy = int(random.uniform(-a, a)), int(random.uniform(-a, a))
        return Image.fromarray(np.roll(np.array(im), (dy, dx), (0, 1)))
    return im

def overlay(im, fn):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(ov)); im.alpha_composite(ov)

def tag_card(text, sub="CENÁRIO", col=YEL):
    c, d = card(330, 120, fill=col + (255,), outline=(0, 0, 0), r=20)
    d.text((165, 34), sub, font=F(MONT, 26, 800), fill=(60, 50, 10), anchor="mm")
    d.text((165, 80), text, font=F(ANTON, 54), fill=(11, 11, 12), anchor="mm")
    return c

WINE = radial_bg((92, 14, 22), (22, 6, 8), cy=0.42, r=1000)
GRAY = radial_bg((40, 40, 46), (11, 11, 12), cy=0.38, r=1000)
ROOM = radial_bg((70, 52, 46), (14, 10, 9), cy=0.45, r=1000)

def rec_dot(d, x, y, t, label="REC"):
    if int(t * 2) % 2 == 0: d.ellipse((x, y, x + 26, y + 26), fill=(230, 40, 50, 255))
    d.text((x + 42, y - 12), label, font=F(MONT, 44, 800), fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))

def camera_icon(d, cx, cy, t, s=1.0):
    d.rounded_rectangle((cx - 50 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s), radius=10, fill=(20, 20, 24, 255), outline=(200, 200, 210, 255), width=3)
    d.polygon([(cx + 30 * s, cy - 12 * s), (cx + 60 * s, cy - 28 * s), (cx + 60 * s, cy + 28 * s), (cx + 30 * s, cy + 12 * s)], fill=(20, 20, 24, 255))
    d.ellipse((cx - 30 * s, cy - 18 * s, cx + 6 * s, cy + 18 * s), fill=(60, 120, 200, 255))
    if int(t * 2) % 2 == 0: d.ellipse((cx - 44 * s, cy - 24 * s, cx - 32 * s, cy - 12 * s), fill=(230, 40, 50, 255))

def room(t, cams=False, envelope=True, man=True):
    im = ROOM.copy().convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1150, Wd, Ht), fill=(30, 20, 16))
    for x in (130, 950):  # cortinas
        d.rectangle((x - 110, 300, x + 110, 1150), fill=(70, 14, 22)); d.line((x, 300, x, 1150), fill=(50, 8, 14), width=8)
    put(im, CANDLE, 300, 830, 0.8); put(im, CANDLE, 780, 830, 0.8)
    put(im, WREATH_R, 170, 1160, 0.85); put(im, WREATH_W, 910, 1160, 0.85)
    put(im, COFFIN, 540, 1150, 0.9)
    if envelope:
        glow = 0.6 + 0.4 * math.sin(t * 4)
        overlay(im, lambda dd: dd.ellipse((420, 640, 660, 820), fill=(255, 220, 120, int(70 * glow))))
        put(im, ENVELOPE, 540, 790, 0.6)
    if man:
        put(im, SIL, 880 - 120 * ease(min(t, 5) / 5), 1240, 0.62)
    if cams:
        overlay(im, lambda dd: [camera_icon(dd, x, y, t + i * 0.3, 0.9) for i, (x, y) in enumerate([(120, 760), (960, 760), (540, 560)])])
    return im

# --------- cenas ---------
def scene_hook(t):  # 0 - 5.67
    im = room(t).convert("RGB")
    R.tape(im, "CASO REAL", 1560, angle=-6)
    headline(im, "UM VELÓRIO...", t, 2.0, y=360, color=YEL, size=120)
    stamp(im, "O MORTO NÃO EXISTIA", t, 4.9, 1060, color=RED, angle=-6, size=96)
    return im

FALSE_TAGS = [(6.1, "CAIXÃO", 540, 880), (7.0, "FLORES", 190, 560), (7.7, "FALECIDO", 840, 560)]
def scene_set(t):  # 5.67 - 9.93
    im = room(t, man=False)
    for t0, txt, cx, cy in FALSE_TAGS:
        if t >= t0:
            c = tag_card(txt, "FALSO"); k = pop((t - t0) / 0.3)
            c = c.resize((max(1, int(c.width * k)), max(1, int(c.height * k))), Image.LANCZOS).rotate(-6 if cx < 540 else 6, expand=True)
            im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
    im = im.convert("RGB")
    headline(im, "TUDO ERA CENÁRIO", t, 8.7, y=250, color=YEL, size=110)
    return im

def scene_youtubers(t):  # 9.93 - 13.2
    im = room(t, cams=t >= 11.9, man=False)
    overlay(im, lambda d: d.rectangle((0, 0, Wd, Ht), fill=(0, 0, 0, 110)))
    put_pop(im, YT1, 300, 1180, t, 10.3); put_pop(im, YT2, 780, 1180, t, 10.6)
    if t >= 11.9:
        overlay(im, lambda d: rec_dot(d, 270, 450, t, "CÂMERA ESCONDIDA"))
    im = im.convert("RGB")
    headline(im, "2 YOUTUBERS", t, 10.3, y=250, color=WHITE, size=130)
    return im

def scene_job(t):  # 13.2 - 17.4
    im = WINE.copy().convert("RGBA")
    put(im, SIL, 540, 1220, 0.85)
    c, d = card(820, 190)
    d.rounded_rectangle((24, 30, 154, 160), radius=24, fill=(214, 170, 80))
    d.text((89, 95), "$", font=F(ANTON, 90), fill=(40, 26, 14), anchor="mm")
    d.text((180, 40), "Retirada de pacote", font=F(MONT, 32, 700), fill=(175, 172, 168))
    d.text((180, 96), "Dinheiro de uma idosa", font=F(MONT, 46, 800), fill=WHITE)
    slide(im, c, t, 13.6, 130, 380, dur=0.35, dy=-600)
    im = im.convert("RGB")
    stamp(im, "ERA O TRABALHO DELE", t, 16.3, 1080, color=RED, angle=-6, size=90)
    return im

def step(n, title, body):
    c, d = card(860, 190)
    d.ellipse((24, 40, 134, 150), fill=RED); d.text((79, 95), str(n), font=F(ANTON, 80), fill=WHITE, anchor="mm")
    d.text((165, 40), title, font=F(MONT, 34, 700), fill=(175, 172, 168))
    d.text((165, 96), body, font=F(MONT, 44, 800), fill=WHITE)
    return c
STEPS = [(17.8, step(1, "A quadrilha liga", "\"Aqui é do banco\"")), (21.3, step(2, "O idoso acredita", "Manda dinheiro vivo")),
         (24.0, step(3, "Ele busca o pacote", "Com documento falso"))]
def scene_how(t):  # 17.4 - 26.4
    im = GRAY.copy().convert("RGBA")
    for i, (t0, c) in enumerate(STEPS): slide(im, c, t, t0, 110, 400 + i * 230, dur=0.35, dx=1000)
    if 18.3 <= t < 21.3:  # telefone tocando
        a = 6 * math.sin(t * 40)
        ph = PHONE.rotate(a, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(ph, (int(760 - ph.width / 2), 640))
    im = im.convert("RGB")
    headline(im, "COMO FUNCIONAVA", t, 17.6, y=250, color=YEL, size=110)
    return im

def counter_text(d, x, y, s, size, col):
    d.text((x, y), s, font=F(ANTON, size), fill=col, anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))

def scene_victims(t):  # 26.4 - 31.2
    im = WINE.copy().convert("RGBA")
    for i, sp in enumerate(OLD):
        put_pop(im, sp, 150 + i * 195, 1220 - (i % 2) * 40, t, 26.8 + i * 0.25)
    im = im.convert("RGB"); d = ImageDraw.Draw(im)
    n = int(2000 * ease((t - 26.6) / 1.2)) if t >= 26.6 else 0
    counter_text(d, 540, 470, f"{n:,}".replace(",", ".") + ("+" if n >= 2000 else ""), 230, YEL)
    d.text((540, 640), "VÍTIMAS", font=F(ANTON, 100), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    if t >= 29.3:
        c, cd = card(520, 110, fill=(245, 197, 24, 255), outline=(0, 0, 0), r=24)
        cd.text((260, 55), "70 A 80 ANOS", font=F(ANTON, 70), fill=(11, 11, 12), anchor="mm")
        im = im.convert("RGBA"); slide(im, c, t, 29.3, 280, 720, dur=0.3, dx=-900); im = im.convert("RGB")
    return im

def scene_money(t):  # 31.2 - 34.1
    im = R.money_bg(t - 31.2)
    d = ImageDraw.Draw(im)
    n = int(27 * ease((t - 31.4) / 1.4)) if t >= 31.4 else 0
    counter_text(d, 540, 650, f"US$ {n} MILHÕES", 150 if n >= 10 else 160, YEL)
    return im

def scene_again(t):  # 34.1 - 38.5
    im = GRAY.copy().convert("RGBA")
    put(im, SIL, 540, 1220, 0.8)
    if t >= 36.4:  # seta circular
        def arrow(d):
            k = ease((t - 36.4) / 0.6); ang = 300 * k
            d.arc((240, 330, 840, 930), -90, -90 + ang, fill=(245, 197, 24, 255), width=26)
            a = math.radians(-90 + ang); x, y = 540 + 300 * math.cos(a), 630 + 300 * math.sin(a)
            d.polygon([(x + 40 * math.cos(a + 1.6), y + 40 * math.sin(a + 1.6)), (x - 40 * math.cos(a + 1.6), y - 40 * math.sin(a + 1.6)),
                       (x + 50 * math.cos(a + 3.14 / 2 + 1.57), y + 50 * math.sin(a + 3.14 / 2 + 1.57))], fill=(245, 197, 24, 255))
        overlay(im, arrow)
    im = im.convert("RGB")
    headline(im, "JÁ TINHA SIDO PRESO", t, 34.2, y=250, color=WHITE, size=96)
    stamp(im, "E VOLTOU", t, 36.6, 1080, color=YEL, angle=-6, size=120)
    return im

def scene_viral(t):  # 38.5 - 41.19
    im = WINE.copy().convert("RGBA")
    c, d = card(560, 880, fill=(14, 14, 18, 255), outline=(90, 90, 98), r=60)
    thumb = room(5.0).convert("RGB").resize((500, 889), Image.LANCZOS).crop((0, 150, 500, 750))
    c.paste(thumb, (30, 120)); d = ImageDraw.Draw(c)
    d.ellipse((230, 370, 330, 470), fill=(255, 255, 255, 220)); d.polygon([(265, 395), (265, 445), (305, 420)], fill=(30, 30, 30))
    v = int(9_800_000 * ease((t - 38.6) / 1.6)) if t >= 38.6 else 0
    d.text((280, 800), "VIRALIZOU", font=F(ANTON, 70), fill=YEL, anchor="mm")
    slide(im, c, t, 38.5, 260, 300, dur=0.35, dy=900)
    random.seed(4)
    def hearts(dd):
        for i in range(10):
            ph = (t * 0.8 + i * 0.13) % 1.0; x = 820 + 80 * math.sin(i * 2 + t * 3); y = 1150 - 700 * ph
            a = int(255 * (1 - ph)); c = (230, 36, 52, a)
            dd.ellipse((x - 30, y - 22, x + 2, y + 10), fill=c); dd.ellipse((x - 2, y - 22, x + 30, y + 10), fill=c)
            dd.polygon([(x - 29, y), (x + 29, y), (x, y + 34)], fill=c)
    if t >= 39.0: overlay(im, hearts)
    im = im.convert("RGB")
    stamp(im, "VIROU PROVA", t, 39.9, 620, color=RED, angle=-6, size=110)
    return im

def scene_court(t):  # 41.19 - 47.1
    im = GRAY.copy().convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((140, 860, 940, 1160), fill=(90, 50, 22)); d.rectangle((140, 860, 940, 890), fill=(130, 76, 34))
    if t < 43.6:
        hit = 0 if t < 42.2 else min(1, (t - 42.2) / 0.12)
        g = GAVEL.rotate(-25 * (1 - hit) + 0, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(g, (int(540 - g.width / 2), 520))
    else:
        put_pop(im, YT1, 360, 1180, t, 43.7); put_pop(im, YT2, 720, 1180, t, 43.95)
    im = im.convert("RGB")
    im = shake(im, t, 42.3)
    headline(im, "CONDENADO", t, 41.4, y=250, color=WHITE, size=130)
    if t < 43.6: stamp(im, "6 ANOS E MEIO", t, 42.3, 760, color=RED, angle=-6, size=130)
    else: headline(im, "NO TRIBUNAL, ASSISTINDO", t, 43.8, y=400, color=YEL, size=80)
    return im

def scene_end(t):
    im = room(5.0).convert("RGB")
    im = Image.eval(im.filter(ImageFilter.GaussianBlur(10)), lambda p: int(p * 0.5))
    headline(im, "VOCÊ TERIA", t, 47.3, y=440, color=WHITE, size=150)
    headline(im, "CORAGEM?", t, 47.9, y=640, color=YEL, size=200)
    return im

SCENES = [(0, 5.67, scene_hook), (5.67, 9.93, scene_set), (9.93, 13.2, scene_youtubers), (13.2, 17.4, scene_job),
          (17.4, 26.4, scene_how), (26.4, 31.2, scene_victims), (31.2, 34.1, scene_money), (34.1, 38.5, scene_again),
          (38.5, 41.19, scene_viral), (41.19, 47.1, scene_court), (47.1, 999, scene_end)]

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
    elif sys.argv[1] == "hook":
        room(3.0).convert("RGB").save(sys.argv[2], quality=93)
    else:
        render_chunk(int(sys.argv[2]), int(sys.argv[3]))
