"""Dia 17 (Torre Eiffel) no estilo REALISTA (padrão de 05/12/2026): imagens realistas do Flow + clipe Veo no gancho,
com as animações do canal por cima. uso: python3 render17r.py stills t1 ... | chunk k N
"""
import os, sys, math, random, subprocess, glob
sys.path.insert(0, "/home/claude/v1/scripts")
import render17m as M
import render14r as B          # reaproveita kb/GRAD/DIM/ia_tag (troca as pastas abaixo)
R = M.R
R.W = M.W; R.CHUNKS = R.build_chunks(); R.TOTAL = M.TOTAL_OUT   # render14r sobrescreve as legendas; restaura as do Dia 17
from PIL import Image, ImageDraw, ImageFilter

Wd, Ht, FPS = 1080, 1920, 30
W = M.W; NARR_END = M.NARR_END; TOTAL_OUT = M.TOTAL_OUT
DIR = "/home/claude/v1/d17"; IMG = f"{DIR}/imgr"; OUT = f"{DIR}/buildr"; os.makedirs(OUT, exist_ok=True)
B.IMG = IMG; B._cache.clear()
B.VEO = sorted(glob.glob(f"{IMG}/veo/f_*.jpg"))
F, ANTON, MONT, YEL, RED, WHITE = R.F, R.ANTON, R.MONT, R.YEL, R.RED, R.WHITE
ease, pop, headline, stamp = R.ease, R.pop, R.headline, R.stamp
bg, card, slide = B.bg, M.card, M.slide

def overlay(im, fn):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(ov)); im.alpha_composite(ov)

def shake(im, t, t0, amp=22, dur=0.35):
    if t0 <= t < t0 + dur:
        import numpy as np
        a = amp * (1 - (t - t0) / dur); dx, dy = int(random.uniform(-a, a)), int(random.uniform(-a, a))
        return Image.fromarray(np.roll(np.array(im), (dy, dx), (0, 1)))
    return im

def tag_at(im, t, t0, cx, top, a0):
    if t < t0: return
    k = pop((t - t0) / 0.3); tg = M.TAG.resize((max(1, int(M.TAG.width * k)), max(1, int(M.TAG.height * k))))
    M.rot_paste(im, tg, cx, top, a0 + 6 * math.sin(t * 2.4))

def s_hook(t):
    v = B.veo_frame(t)
    if v is not None:
        im = v.convert("RGBA"); im.alpha_composite(B.DIM); im.alpha_composite(B.GRAD)
    else:
        im = bg("hook", t, 0, 6.1, 1.0, 1.16, 0, 0.1)
    tag_at(im, t, 2.6, 830, 470, 8)
    im = im.convert("RGB")
    headline(im, "A TORRE EIFFEL", t, 2.0, y=360, color=YEL, size=110)
    stamp(im, "NUNCA FOI DELE", t, 4.3, 900, color=RED, angle=-7, size=110)
    return im

def s_press(t):  # 6.1 - 9.4
    im = bg("press", t, 6.1, 9.4, 1.0, 1.15, 0, 0.1)
    if t >= 7.7:
        k = (t - 7.7) / 0.22; sc = 1.8 - 0.8 * ease(k)
        s = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
        sd.ellipse((10, 10, 250, 250), fill=(190, 28, 40), outline=(120, 14, 20), width=10)
        sd.ellipse((55, 55, 205, 205), outline=(240, 120, 120), width=6)
        sd.text((130, 130), "RF", font=F(ANTON, 100), fill=(250, 210, 210), anchor="mm")
        s = s.resize((int(260 * sc), int(260 * sc)), Image.LANCZOS)
        im.alpha_composite(s, (int(540 - s.width / 2), int(820 - s.height / 2)))
    im = im.convert("RGB")
    headline(im, "PAPEL OFICIAL", t, 6.3, y=300, color=WHITE, size=120)
    headline(im, "SELO DO GOVERNO FRANCÊS", t, 7.8, y=440, color=YEL, size=72)
    return shake(im, t, 7.92)

def s_hotel(t):  # 9.4 - 12.6
    im = bg("lobby", t, 9.4, 12.6, 1.0, 1.15, 0, -0.1)
    def stars(d):
        for i in range(5):
            t0 = 10.4 + i * 0.22
            if t >= t0: M.star(d, 230 + i * 155, 520, 62 * pop((t - t0) / 0.3), (245, 197, 24, 255))
    overlay(im, stars)
    im = im.convert("RGB")
    headline(im, "HOTEL DE LUXO", t, 9.6, y=300, color=WHITE, size=120)
    return im

def s_meet(t):  # 12.6 - 17.6
    im = bg("meeting", t, 12.6, 17.6, 1.0, 1.15, 0, 0)
    for i in range(5): slide(im, M.INV[i], t, 13.3 + i * 0.4, 130, 380 + i * 140, dur=0.3, dx=1000)
    im = im.convert("RGB")
    headline(im, "CONVITE", t, 12.8, y=290, color=YEL, size=120)
    stamp(im, "CONFIDENCIAL", t, 16.6, 1170, color=RED, angle=-6, size=88)
    return im

def s_plan(t):  # 17.6 - 25.0
    im = bg("rusty", t, 17.6, 25.0, 1.0, 1.18, 0, -0.1)
    for i, (t0, s) in enumerate(M.ROWS): slide(im, M.check_row(s), t, t0, 50, 470 + i * 140, dur=0.3, dx=-900)
    im = im.convert("RGB")
    headline(im, "A \"NOTÍCIA\"", t, 17.8, y=300, color=YEL, size=124)
    return im

def s_auction(t):  # 25.0 - 27.6
    im = bg("auction", t, 25.0, 27.6, 1.0, 1.14, 0, 0).convert("RGB")
    headline(im, "QUEM DÁ MAIS?", t, 25.2, y=300, color=WHITE, size=130)
    stamp(im, "MAIOR LANCE", t, 26.4, 860, color=YEL, angle=-6, size=130)
    return im

def s_year(t):  # 27.6 - 29.9
    im = bg("street", t, 27.6, 29.9, 1.0, 1.12, 0, 0).convert("RGB"); d = ImageDraw.Draw(im)
    u = ease((t - 27.75) / 0.8); year = int(round(2026 - (2026 - 1925) * u)) if t >= 27.75 else 2026
    d.text((540, 760), str(year), font=F(ANTON, 330), fill=YEL if t >= 28.55 else WHITE, anchor="mm", stroke_width=12, stroke_fill=(0, 0, 0))
    headline(im, "PARIS", t, 27.7, y=330, color=WHITE, size=130)
    return im

def s_twice(t):  # 29.9 - 32.2
    im = bg("hook", t, 29.9, 32.2, 1.08, 1.22, 0, -0.2)
    tag_at(im, t, 30.5, 300, 520, -10); tag_at(im, t, 31.1, 780, 640, 10)
    im = im.convert("RGB")
    stamp(im, "MAIS DE UMA VEZ", t, 31.2, 1100, color=RED, angle=-6, size=100)
    return im

def s_conde(t):  # 32.2 - 35.7
    im = bg("conman", t, 32.2, 35.7, 1.0, 1.15, 0, 0).convert("RGB")
    headline(im, "\"CONDE\"", t, 33.0, y=300, color=WHITE, size=130)
    headline(im, "VICTOR LUSTIG", t, 34.5, y=450, color=YEL, size=110)
    return im

def s_box(t):  # 35.7 - 41.8
    im = bg("box", t, 35.7, 41.8, 1.0, 1.18, 0, 0.1).convert("RGB")
    headline(im, "ESTADOS UNIDOS", t, 36.0, y=300, color=WHITE, size=110)
    if t >= 38.3: headline(im, "A CAIXA QUE", t, 38.3, y=430, color=WHITE, size=80)
    if t >= 39.9: headline(im, "\"COPIAVA\" DINHEIRO", t, 39.9, y=540, color=YEL, size=96)
    return im

def s_jail(t):  # 41.8 - 45.1
    im = bg("fakebills", t, 41.8, 45.1, 1.0, 1.15, 0, 0).convert("RGB")
    if t >= 42.3: M.bars(im, ease((t - 42.3) / 0.35))
    im = shake(im, t, 42.6)
    headline(im, "NOTAS FALSAS", t, 43.0, y=300, color=YEL, size=120)
    stamp(im, "PRESO", t, 42.4, 1060, color=RED, angle=-7, size=170)
    return im

def s_escape(t):  # 45.1 - 49.0
    im = bg("escape", t, 45.1, 49.0, 1.0, 1.15, 0, -0.1)
    if t >= 46.8:
        n = min(27, 1 + int(26 * ease((t - 47.6) / 0.9))) if t >= 47.6 else 1
        c, cd = card(560, 220); cd.text((280, 70), "RECAPTURADO EM", font=F(MONT, 36, 800), fill=(200, 198, 194), anchor="mm")
        cd.text((280, 150), f"{n} DIA{'S' if n > 1 else ''}", font=F(ANTON, 100), fill=YEL, anchor="mm")
        slide(im, c, t, 46.8, 260, 900, dur=0.3, dy=300)
    im = im.convert("RGB")
    headline(im, "FUGIU", t, 45.3, y=300, color=WHITE, size=150)
    return im

def s_alc(t):  # 49.0 - 50.9
    im = bg("alcatraz", t, 49.0, 50.9, 1.0, 1.12, 0, 0).convert("RGB")
    headline(im, "ALCATRAZ", t, 49.9, y=320, color=WHITE, size=150)
    return im

def s_end(t):
    v = B.veo_frame(5.0)
    im = (v if v is not None else B.kb("hook", 0.5)).filter(ImageFilter.GaussianBlur(10))
    im = Image.eval(im, lambda p: int(p * 0.5))
    headline(im, "VOCÊ TERIA", t, 51.0, y=440, color=WHITE, size=150)
    headline(im, "COMPRADO?", t, 51.8, y=640, color=YEL, size=200)
    return im

SCENES = [(0, 6.1, s_hook), (6.1, 9.4, s_press), (9.4, 12.6, s_hotel), (12.6, 17.6, s_meet), (17.6, 25.0, s_plan),
          (25.0, 27.6, s_auction), (27.6, 29.9, s_year), (29.9, 32.2, s_twice), (32.2, 35.7, s_conde),
          (35.7, 41.8, s_box), (41.8, 45.1, s_jail), (45.1, 49.0, s_escape), (49.0, 50.9, s_alc), (50.9, 999, s_end)]

def frame_out(t, fi):
    for a, b, fn in SCENES:
        if a <= t < b: im = fn(t); break
    im = im.convert("RGBA"); B.ia_tag(im); M.dia_tag(im, t)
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
