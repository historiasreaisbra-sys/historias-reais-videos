"""Dia 14 (velório falso) no estilo REALISTA escolhido pelo Rafael (05/12/2026):
imagens realistas do Flow (+ clipe Veo no gancho) com movimento, e as animações do canal por cima.
uso: python3 render14r.py stills t1 t2 ... | chunk k N
"""
import os, sys, math, random, subprocess, glob
sys.path.insert(0, "/home/claude/v1/scripts")
import render14m as M
R = M.R
from PIL import Image, ImageDraw, ImageFilter

Wd, Ht, FPS = 1080, 1920, 30
W = M.W; NARR_END = M.NARR_END; TOTAL_OUT = M.TOTAL_OUT
DIR = "/home/claude/v1/d14"; IMG = f"{DIR}/imgr"; OUT = f"{DIR}/buildr"; os.makedirs(OUT, exist_ok=True)
F, ANTON, MONT, YEL, RED, WHITE = R.F, R.ANTON, R.MONT, R.YEL, R.RED, R.WHITE
ease, pop, headline, stamp = R.ease, R.pop, R.headline, R.stamp
card, slide, overlay, shake = M.card, M.slide, M.overlay, M.shake

_cache = {}
def base(name, zoom=1.16):
    if name not in _cache:
        im = Image.open(f"{IMG}/{name}.jpg").convert("RGB")
        s = max(Wd * zoom / im.width, Ht * zoom / im.height)
        _cache[name] = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return _cache[name]

def kb(name, u, z0=1.0, z1=1.14, dx=0.0, dy=0.0):
    src = base(name); u = max(0.0, min(1.0, u)); e = u * u * (3 - 2 * u)
    z = z0 + (z1 - z0) * e; cw, ch = Wd / z, Ht / z
    cx = src.width / 2 + dx * (src.width - cw) / 2 * (2 * e - 1)
    cy = src.height / 2 + dy * (src.height - ch) / 2 * (2 * e - 1)
    return src.resize((Wd, Ht), Image.BICUBIC, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))

GRAD = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); _g = ImageDraw.Draw(GRAD)
for y in range(Ht):
    a = 0
    if y < 520: a = int(170 * (1 - y / 520) ** 1.4)
    if y > 1080: a = max(a, int(200 * ((y - 1080) / 840) ** 1.2))
    _g.line([(0, y), (Wd, y)], fill=(0, 0, 0, min(a, 220)))
DIM = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 60))

# clipe Veo do gancho (frames extraídos em imgr/veo/f_0001.jpg ...)
VEO = sorted(glob.glob(f"{IMG}/veo/f_*.jpg"))
def veo_frame(t):
    if not VEO: return None
    i = min(len(VEO) - 1, int(t * 24))
    im = Image.open(VEO[i]).convert("RGB")
    s = max(Wd / im.width, Ht / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x, y = (im.width - Wd) // 2, (im.height - Ht) // 2
    return im.crop((x, y, x + Wd, y + Ht))

def bg(name, t, t0, t1, z0=1.0, z1=1.14, dx=0.0, dy=0.0):
    im = kb(name, (t - t0) / min(t1 - t0, 8.0), z0, z1, dx, dy).convert("RGBA")
    im.alpha_composite(DIM); im.alpha_composite(GRAD); return im

def ia_tag(im):
    d = ImageDraw.Draw(im); f = F(MONT, 26, 700); s = "RECONSTITUIÇÃO COM IA"
    w = d.textlength(s, font=f); x0, y0 = (Wd - w) / 2 - 18, 196
    d.rounded_rectangle((x0, y0, x0 + w + 36, y0 + 44), radius=22, fill=(0, 0, 0, 150), outline=(255, 255, 255, 90), width=2)
    d.text((x0 + 18, y0 + 8), s, font=f, fill=(235, 235, 235))

def pop_card(im, c, t, t0, cx, cy, ang=0):
    if t < t0: return
    k = pop((t - t0) / 0.3)
    c = c.resize((max(1, int(c.width * k)), max(1, int(c.height * k))), Image.LANCZOS)
    if ang: c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))

def counter(d, x, y, s, size, col):
    d.text((x, y), s, font=F(ANTON, size), fill=col, anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))

# ---------------- cenas ----------------
def s_hook(t):
    v = veo_frame(t)
    if v is not None:
        im = v.convert("RGBA"); im.alpha_composite(DIM); im.alpha_composite(GRAD)
    else:
        im = bg("hook", t, 0, 5.67, 1.0, 1.16, 0, 0.1)
    im = im.convert("RGB")
    headline(im, "UM VELÓRIO...", t, 2.0, y=360, color=YEL, size=120)
    stamp(im, "O MORTO NÃO EXISTIA", t, 4.9, 840, color=RED, angle=-6, size=96)
    return im

def s_set(t):  # 5.67 - 9.93
    im = bg("coffin", t, 5.67, 9.93, 1.0, 1.16, 0, 0.1)
    for t0, txt, cx, cy, a in [(6.1, "CAIXÃO", 540, 900, 4), (7.0, "FLORES", 240, 620, -6), (7.7, "FALECIDO", 830, 640, 6)]:
        pop_card(im, M.tag_card(txt, "FALSO"), t, t0, cx, cy, a)
    im = im.convert("RGB")
    headline(im, "TUDO ERA CENÁRIO", t, 8.7, y=290, color=YEL, size=110)
    return im

def s_yt(t):  # 9.93 - 13.2
    im = bg("van", t, 9.93, 13.2, 1.0, 1.14, 0.2, 0)
    if t >= 11.9: overlay(im, lambda d: M.rec_dot(d, 270, 470, t, "CÂMERA ESCONDIDA"))
    im = im.convert("RGB")
    headline(im, "2 YOUTUBERS", t, 10.3, y=290, color=WHITE, size=130)
    return im

def s_job(t):  # 13.2 - 17.4
    im = bg("hands", t, 13.2, 17.4, 1.0, 1.15, 0, 0)
    c, d = card(820, 190)
    d.rounded_rectangle((24, 30, 154, 160), radius=24, fill=(214, 170, 80)); d.text((89, 95), "$", font=F(ANTON, 90), fill=(40, 26, 14), anchor="mm")
    d.text((180, 40), "Retirada de pacote", font=F(MONT, 32, 700), fill=(175, 172, 168)); d.text((180, 96), "Dinheiro de uma idosa", font=F(MONT, 46, 800), fill=WHITE)
    slide(im, c, t, 13.6, 130, 300, dur=0.35, dy=-600)
    im = im.convert("RGB")
    stamp(im, "ERA O TRABALHO DELE", t, 16.3, 900, color=RED, angle=-6, size=90)
    return im

def s_how(t):  # 17.4 - 26.4
    im = bg("phone", t, 17.4, 21.3, 1.0, 1.14, 0, 0.1) if t < 21.3 else bg("door", t, 21.3, 26.4, 1.0, 1.14, -0.1, 0)
    for i, (t0, c) in enumerate(M.STEPS): slide(im, c, t, t0, 110, 330 + i * 210, dur=0.35, dx=1000)
    im = im.convert("RGB")
    return im

def s_victims(t):  # 26.4 - 31.2
    im = bg("elderly", t, 26.4, 31.2, 1.0, 1.14, 0, 0).convert("RGB"); d = ImageDraw.Draw(im)
    n = int(2000 * ease((t - 26.6) / 1.2)) if t >= 26.6 else 0
    counter(d, 540, 480, f"{n:,}".replace(",", ".") + ("+" if n >= 2000 else ""), 230, YEL)
    d.text((540, 650), "VÍTIMAS", font=F(ANTON, 100), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    if t >= 29.3:
        c, cd = card(520, 110, fill=(245, 197, 24, 255), outline=(0, 0, 0), r=24)
        cd.text((260, 55), "70 A 80 ANOS", font=F(ANTON, 70), fill=(11, 11, 12), anchor="mm")
        im = im.convert("RGBA"); slide(im, c, t, 29.3, 280, 740, dur=0.3, dx=-900); im = im.convert("RGB")
    return im

def s_money(t):  # 31.2 - 34.1
    im = bg("cash", t, 31.2, 34.1, 1.0, 1.18, 0, 0)
    for kind, x, y, sp, a0, va, sc in M.R.__dict__.get("FALL", [])[:0]: pass
    im = im.convert("RGB"); d = ImageDraw.Draw(im)
    n = int(27 * ease((t - 31.4) / 1.4)) if t >= 31.4 else 0
    counter(d, 540, 700, f"US$ {n} MILHÕES", 150, YEL)
    return im

def s_again(t):  # 34.1 - 38.5
    im = bg("cuffs", t, 34.1, 38.5, 1.0, 1.15, 0, 0).convert("RGB")
    headline(im, "JÁ TINHA SIDO PRESO", t, 34.2, y=300, color=WHITE, size=96)
    stamp(im, "E VOLTOU", t, 36.6, 860, color=YEL, angle=-6, size=130)
    return shake(im, t, 36.65)

def s_viral(t):  # 38.5 - 41.19
    im = bg("viral", t, 38.5, 41.19, 1.0, 1.14, 0, 0)
    def hearts(dd):
        for i in range(10):
            ph = (t * 0.8 + i * 0.13) % 1.0; x = 840 + 80 * math.sin(i * 2 + t * 3); y = 1150 - 700 * ph
            c = (230, 36, 52, int(255 * (1 - ph)))
            dd.ellipse((x - 30, y - 22, x + 2, y + 10), fill=c); dd.ellipse((x - 2, y - 22, x + 30, y + 10), fill=c)
            dd.polygon([(x - 29, y), (x + 29, y), (x, y + 34)], fill=c)
    if t >= 38.8: overlay(im, hearts)
    im = im.convert("RGB")
    headline(im, "VIRALIZOU", t, 38.6, y=300, color=YEL, size=130)
    stamp(im, "VIROU PROVA", t, 39.9, 860, color=RED, angle=-6, size=120)
    return im

def s_court(t):  # 41.19 - 47.1
    im = bg("court", t, 41.19, 47.1, 1.0, 1.16, 0, 0.1).convert("RGB")
    headline(im, "CONDENADO", t, 41.4, y=300, color=WHITE, size=130)
    if t < 43.7: stamp(im, "6 ANOS E MEIO", t, 42.3, 820, color=RED, angle=-6, size=130)
    else: headline(im, "E OS YOUTUBERS ASSISTIRAM", t, 43.8, y=440, color=YEL, size=78)
    return shake(im, t, 42.35)

def s_end(t):
    v = veo_frame(4.0)
    im = (v if v is not None else kb("hook", 0.5)).filter(ImageFilter.GaussianBlur(10))
    im = Image.eval(im, lambda p: int(p * 0.5))
    headline(im, "VOCÊ TERIA", t, 47.3, y=440, color=WHITE, size=150)
    headline(im, "CORAGEM?", t, 47.9, y=640, color=YEL, size=200)
    return im

SCENES = [(0, 5.67, s_hook), (5.67, 9.93, s_set), (9.93, 13.2, s_yt), (13.2, 17.4, s_job), (17.4, 26.4, s_how),
          (26.4, 31.2, s_victims), (31.2, 34.1, s_money), (34.1, 38.5, s_again), (38.5, 41.19, s_viral),
          (41.19, 47.1, s_court), (47.1, 999, s_end)]

def frame_out(t, fi):
    for a, b, fn in SCENES:
        if a <= t < b: im = fn(t); break
    im = im.convert("RGBA"); ia_tag(im); M.dia_tag(im, t)
    im = R.finish(im, t, fi).convert("RGB")
    R.chrome(im, min(t, TOTAL_OUT)); R.captions(im, t)
    im = im.convert("RGBA"); M.comenta_band(im, t)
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
        for T in map(float, sys.argv[2:]): frame_out(T, int(T * FPS)).save(f"{OUT}/r_{T:05.2f}.jpg", quality=85)
    else:
        render_chunk(int(sys.argv[2]), int(sys.argv[3]))
