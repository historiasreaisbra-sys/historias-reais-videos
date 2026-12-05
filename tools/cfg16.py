DIA = 16
PALAVRA = ""
BAND_SECS = 2.0
WORDS = "words16"
DIR = "/home/claude/v1/d16"
# Modelo novo (03/12/2026): psicopata, Flow, voz Algenib (AI Studio, ElevenLabs indisponível)
SC = [
 (0.0, 5.0, "hook", 1.0, 1.18, 0, 0.1),
 (5.0, 8.3, "prison", 1.0, 1.14, 0, -0.1),
 (8.3, 11.2, "rider", 1.0, 1.14, 0, 0.1),
 (11.2, 18.7, "camera", 1.0, 1.18, 0.1, 0),
 (18.7, 22.5, "trail", 1.0, 1.16, 0, -0.2),
 (22.5, 25.4, "rider", 1.12, 1.26, 0, -0.1),
 (25.4, 28.3, "police", 1.0, 1.15, 0.2, 0),
 (28.3, 30.7, "roadblock", 1.0, 1.14, 0, 0),
 (30.7, 36.8, "fisher", 1.0, 1.18, -0.1, 0),
 (36.8, 41.0, "cell", 1.0, 1.15, 0, 0),
 (41.0, 44.2, "gavel", 1.0, 1.16, 0.1, 0),
 (44.2, 48.7, "prison", 1.08, 1.22, 0, 0.2),
 (48.7, 51.55, "cell", 1.12, 1.26, 0, -0.1),
 (51.55, 99, "hook", 1.05, 1.2, 0, -0.1),
]
def overlays(im, t, R):
    H, S = R.headline, R.stamp
    if t < 8.3:
        H(im, "MANÍACO DO PARQUE", t, 2.0, y=340, color=R.WHITE, size=100)
        S(im, "SOLTO EM 2028?", t, 6.4, 820, color=R.RED, angle=-6, size=120)
    elif t < 11.2:
        H(im, "SEM ARMA", t, 8.3, y=250, color=R.WHITE, size=130)
    elif t < 18.7:
        H(im, '"CAÇADOR DE TALENTOS"', t, 11.8, y=250, color=R.WHITE, size=86)
        S(im, "SESSÃO DE FOTOS", t, 15.6, 820, color=R.YEL, angle=-6, size=110)
    elif t < 22.5:
        H(im, "ATÉ A MATA", t, 19.1, y=250, color=R.WHITE, size=130)
    elif t < 25.4:
        H(im, "MOTOBOY, SIMPÁTICO", t, 22.9, y=250, color=R.WHITE, size=96)
    elif t < 28.3:
        H(im, "ELE SUMIU", t, 27.5, y=250, color=R.WHITE, size=130)
    elif t < 30.7:
        S(im, "23 DIAS DE CAÇADA", t, 28.8, 820, color=R.RED, angle=-6, size=110)
    elif t < 36.8:
        H(im, "UM PESCADOR", t, 31.1, y=250, color=R.WHITE, size=120)
        S(im, "RECONHECEU NA TV", t, 35.0, 820, color=R.YEL, angle=-6, size=100)
    elif t < 41.0:
        H(im, '"FORÇA DO MAL"', t, 39.5, y=250, color=R.WHITE, size=120)
    elif t < 44.2:
        S(im, "+260 ANOS", t, 42.2, 820, color=R.RED, angle=-7, size=150)
    elif t < 48.7:
        H(im, "LIMITE DA LEI:", t, 44.4, y=250, color=R.WHITE, size=110)
        H(im, "30 ANOS", t, 46.9, y=380, color=R.YEL, size=130)
    elif t < 51.55:
        S(im, "2028", t, 50.2, 820, color=R.RED, angle=-7, size=190)
    else:
        H(im, "ELE DEVERIA SAIR?", t, 51.6, y=250, color=R.YEL, size=104)
