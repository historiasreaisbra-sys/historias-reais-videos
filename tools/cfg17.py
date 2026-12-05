DIA = 17
PALAVRA = ""
BAND_SECS = 2.0
IA_TAG = None  # desenhos em código (estilo A dos Dias 1-3), não são imagens de IA
WORDS = "words17"
DIR = "/home/claude/v1/d17"
# Modelo novo: golpe no estilo A desenhado em código (art/art17.py), sem Flow. Voz Riko (AI Studio).
SC = [
 (0.0, 6.1, "hook", 1.0, 1.16, 0, 0.1),
 (6.1, 9.4, "press", 1.0, 1.14, 0, 0),
 (9.4, 12.6, "lobby", 1.0, 1.16, 0, -0.2),
 (12.6, 17.6, "meeting", 1.0, 1.16, 0, 0.1),
 (17.6, 25.0, "rusty", 1.0, 1.2, 0, -0.2),
 (25.0, 27.6, "auction", 1.0, 1.12, 0, 0),
 (27.6, 29.9, "street", 1.0, 1.14, 0, 0.1),
 (29.9, 32.2, "hook", 1.12, 1.26, -0.2, 0),
 (32.2, 35.7, "conman", 1.0, 1.16, 0, 0),
 (35.7, 41.8, "box", 1.0, 1.18, 0, 0.1),
 (41.8, 45.1, "box", 1.18, 1.3, 0.2, 0.2),
 (45.1, 49.0, "escape", 1.0, 1.16, 0, -0.2),
 (49.0, 50.9, "alcatraz", 1.0, 1.12, 0, 0),
 (50.9, 99, "hook", 1.05, 1.2, 0, -0.1),
]
def overlays(im, t, R):
    H, S = R.headline, R.stamp
    if t < 6.1:
        H(im, "A TORRE EIFFEL", t, 2.0, y=340, color=R.YEL, size=110)
        S(im, "NUNCA FOI DELE", t, 4.3, 820, color=R.RED, angle=-7, size=120)
    elif t < 9.4:
        H(im, "SELO DO GOVERNO", t, 6.4, y=250, color=R.WHITE, size=110)
    elif t < 12.6:
        H(im, "HOTEL DE LUXO", t, 9.6, y=250, color=R.WHITE, size=120)
    elif t < 17.6:
        H(im, "REUNIÃO SECRETA", t, 16.2, y=250, color=R.WHITE, size=110)
    elif t < 25.0:
        H(im, '"CARA DEMAIS"', t, 19.7, y=250, color=R.WHITE, size=120)
        S(im, "VAI SER DESMONTADA", t, 23.4, 820, color=R.RED, angle=-6, size=96)
    elif t < 27.6:
        S(im, "MAIOR LANCE", t, 26.1, 820, color=R.YEL, angle=-6, size=120)
    elif t < 29.9:
        H(im, "PARIS, 1925", t, 27.8, y=250, color=R.WHITE, size=120)
    elif t < 32.2:
        S(im, "MAIS DE UMA VEZ", t, 30.6, 820, color=R.RED, angle=-6, size=110)
    elif t < 35.7:
        H(im, '"CONDE"', t, 33.0, y=250, color=R.WHITE, size=120)
        H(im, "VICTOR LUSTIG", t, 34.5, y=380, color=R.YEL, size=110)
    elif t < 41.8:
        H(im, "ESTADOS UNIDOS", t, 36.8, y=250, color=R.WHITE, size=110)
        S(im, "MÁQUINA DE DINHEIRO", t, 39.9, 820, color=R.YEL, angle=-6, size=96)
    elif t < 45.1:
        H(im, "NOTAS FALSAS", t, 43.0, y=250, color=R.WHITE, size=120)
        S(im, "PRESO", t, 42.3, 820, color=R.RED, angle=-7, size=170)
    elif t < 49.0:
        H(im, "FUGIU", t, 45.3, y=250, color=R.WHITE, size=140)
        S(im, "27 DIAS", t, 47.8, 820, color=R.YEL, angle=-6, size=140)
    elif t < 50.9:
        H(im, "ALCATRAZ", t, 49.9, y=250, color=R.WHITE, size=150)
    else:
        H(im, "VOCÊ TERIA COMPRADO?", t, 51.0, y=250, color=R.YEL, size=92)
