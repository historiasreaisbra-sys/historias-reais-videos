"""Cenas do Dia 17 (Torre Eiffel) desenhadas em código, no estilo A (Dias 1-3)."""
import sys, os, math, random
sys.path.insert(0, "/home/claude/v1/scripts")
import cairosvg
from PIL import Image
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
NAVY1, NAVY2 = "#1d3557", "#070b14"
YEL, RED, GOLD, CREAM = "#F5C518", "#E62434", "#d9a441", "#f4ead2"

def svg(body, bg=(NAVY1, NAVY2), cy=0.42):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<radialGradient id="bg" cx="0.5" cy="{cy}" r="0.75"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a1c"/><stop offset="0.5" stop-color="#e2ad4a"/><stop offset="1" stop-color="#8a5a1c"/></linearGradient>
<linearGradient id="rust" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a2a14"/><stop offset="0.5" stop-color="#a5522a"/><stop offset="1" stop-color="#5a2a14"/></linearGradient>
<linearGradient id="suit" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0c0d12"/><stop offset="0.5" stop-color="#262a36"/><stop offset="1" stop-color="#0c0d12"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe7a0" stop-opacity="0.9"/><stop offset="1" stop-color="#ffe7a0" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{body}</svg>'''

def save(name, s):
    cairosvg.svg2png(bytestring=s.encode(), write_to=f"/tmp/_{name}.png", output_width=W, output_height=H)
    Image.open(f"/tmp/_{name}.png").convert("RGB").save(f"{OUT}/{name}.jpg", quality=93)

random.seed(17)
def stars(n=60, ymax=900):
    return "".join(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(0,ymax)}" r="{random.choice([2,2,3,4])}" fill="#fff" opacity="{random.choice([0.4,0.6,0.9])}"/>' for _ in range(n))

def skyline(y=1250, col="#0d1526"):
    s = ""; x = 0; random.seed(5)
    while x < W:
        w = random.randint(70, 150); h = random.randint(120, 300)
        s += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h+800}" fill="{col}"/>'
        s += f'<polygon points="{x},{y-h} {x+w/2},{y-h-50} {x+w},{y-h}" fill="{col}"/>'
        for wy in range(y-h+30, y, 55):
            for wx in range(x+15, x+w-25, 38):
                if random.random() < 0.35: s += f'<rect x="{wx}" y="{wy}" width="16" height="24" fill="#ffd27a" opacity="0.8"/>'
        x += w + 6
    return s

def _tower(cx=540, base=1500, h=1250, fill="url(#gold)", stroke="#2a1a0a", cracks=False):
    top = base - h; s = ""
    # legs (two curved halves)
    wb = 330
    s += f'<path d="M{cx-wb} {base} Q{cx-150} {base-380} {cx-40} {top+260} L{cx+40} {top+260} Q{cx+150} {base-380} {cx+wb} {base} L{cx+wb-90} {base} Q{cx+70} {base-260} {cx} {base-300} Q{cx-70} {base-260} {cx-wb+90} {base} Z" fill="{fill}" stroke="{stroke}" stroke-width="6"/>'
    # arch
    s += f'<path d="M{cx-200} {base-250} Q{cx} {base-430} {cx+200} {base-250}" fill="none" stroke="{stroke}" stroke-width="16"/>'
    # platforms
    for (yy, ww) in [(base-420, 260), (base-760, 150), (top+260, 70)]:
        s += f'<rect x="{cx-ww}" y="{yy-22}" width="{2*ww}" height="38" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="6"/>'
    # lattice lines
    for i in range(14):
        y1 = base - 40 - i * 70
        if y1 < top + 280: break
        frac = (base - y1) / (base - top)
        half = wb * (1 - frac) ** 1.6 + 40
        s += f'<line x1="{cx-half}" y1="{y1}" x2="{cx+half*0.6}" y2="{y1-70}" stroke="{stroke}" stroke-width="4" opacity="0.7"/>'
        s += f'<line x1="{cx+half}" y1="{y1}" x2="{cx-half*0.6}" y2="{y1-70}" stroke="{stroke}" stroke-width="4" opacity="0.7"/>'
    # spire
    s += f'<polygon points="{cx-40},{top+262} {cx},{top} {cx+40},{top+262}" fill="{fill}" stroke="{stroke}" stroke-width="6"/>'
    s += f'<line x1="{cx}" y1="{top}" x2="{cx}" y2="{top-70}" stroke="{stroke}" stroke-width="8"/>'
    if cracks:
        for (x, y) in [(cx-120, base-520), (cx+90, base-900), (cx-30, base-300), (cx+150, base-200)]:
            s += f'<path d="M{x} {y} l25 40 l-20 30 l30 45" fill="none" stroke="#111" stroke-width="7"/>'
    return s

def tower(cx=540, base=1500, h=1250, fill="url(#gold)", stroke="#2a1a0a", cracks=False):
    k = h / 1250
    return f'<g transform="translate({cx},{base}) scale({k})">' + _tower(0, 0, 1250, fill, stroke, cracks) + '</g>'

def gent(cx, base, scale=1.0, monocle=True, flip=False):
    """Vigarista em silhueta: cartola, sobretudo, bengala (sem rosto)."""
    k = scale; f = -1 if flip else 1
    s = f'<g transform="translate({cx},{base}) scale({f*k},{k})">'
    s += '<path d="M-95 0 L-80 -360 Q-70 -430 0 -440 Q70 -430 80 -360 L95 0 Z" fill="url(#suit)" stroke="#000" stroke-width="5"/>'
    s += '<rect x="-60" y="-10" width="45" height="18" rx="8" fill="#000"/><rect x="15" y="-10" width="45" height="18" rx="8" fill="#000"/>'
    s += '<path d="M-12 -440 L0 -380 L12 -440 Z" fill="#f4f4f4"/>'
    s += '<ellipse cx="0" cy="-500" rx="58" ry="66" fill="#11131a"/>'
    s += '<rect x="-70" y="-560" width="140" height="18" rx="6" fill="#000"/><rect x="-46" y="-680" width="92" height="125" rx="8" fill="#000"/><rect x="-46" y="-590" width="92" height="20" fill="#7a1018"/>'
    if monocle: s += f'<circle cx="24" cy="-505" r="16" fill="none" stroke="{YEL}" stroke-width="5"/><line x1="24" y1="-489" x2="40" y2="-420" stroke="{YEL}" stroke-width="3"/>'
    s += f'<line x1="95" y1="-200" x2="130" y2="0" stroke="#3a2a1a" stroke-width="12"/><circle cx="95" cy="-205" r="12" fill="{GOLD}"/>'
    s += '</g>'; return s

def merchant(cx, base, scale=1.0, shirt="#7a5230", flip=False):
    k = scale; f = -1 if flip else 1
    s = f'<g transform="translate({cx},{base}) scale({f*k},{k})">'
    s += f'<path d="M-120 0 Q-130 -300 -60 -330 L60 -330 Q130 -300 120 0 Z" fill="{shirt}" stroke="#2a1a0a" stroke-width="5"/>'
    s += '<rect x="-30" y="-370" width="60" height="50" fill="#c98d66"/>'
    s += '<ellipse cx="0" cy="-440" rx="85" ry="90" fill="#eec29c" stroke="#2a1a0a" stroke-width="4"/>'
    s += '<path d="M-90 -470 Q-80 -560 0 -560 Q80 -560 90 -470 Z" fill="#4a3b2a"/><path d="M40 -480 L130 -470 L125 -455 L40 -462 Z" fill="#4a3b2a"/>'
    s += '<circle cx="-30" cy="-440" r="9" fill="#1d1d1f"/><circle cx="30" cy="-440" r="9" fill="#1d1d1f"/>'
    s += '<path d="M-40 -470 Q-28 -478 -16 -470 M16 -470 Q28 -478 40 -470" stroke="#2a1a0a" stroke-width="6" fill="none"/>'
    s += '<path d="M-48 -395 Q-30 -405 0 -398 Q30 -405 48 -395" stroke="#5a3a22" stroke-width="12" fill="none" stroke-linecap="round"/>'
    s += '<path d="M-28 -375 Q0 -355 28 -375" stroke="#8a4f3a" stroke-width="6" fill="none"/>'
    s += '</g>'; return s

def bill(x, y, a=0, w=150):
    h = w * 0.45
    return (f'<g transform="translate({x},{y}) rotate({a})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="8" fill="#5fae4f" stroke="#1f4a1a" stroke-width="5"/>'
            f'<circle cx="0" cy="0" r="{h*0.32}" fill="none" stroke="#1f4a1a" stroke-width="5"/><text x="0" y="{h*0.18}" text-anchor="middle" font-family="Anton" font-size="{h*0.5}" fill="#1f4a1a">$</text></g>')

def paper(x, y, a=0, w=170):
    h = w * 1.3
    return (f'<g transform="translate({x},{y}) rotate({a})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{CREAM}" stroke="#6b5a3a" stroke-width="5"/>'
            + "".join(f'<line x1="{-w/2+20}" y1="{-h/2+30+i*24}" x2="{w/2-20}" y2="{-h/2+30+i*24}" stroke="#a8977a" stroke-width="6"/>' for i in range(6))
            + f'<circle cx="{w/4}" cy="{h/2-40}" r="26" fill="{RED}" stroke="#7a1018" stroke-width="5"/><path d="M{w/4-12} {h/2-14} l-10 40 l18 -14 l14 18 l-4 -42" fill="{RED}"/></g>')

def ground(y=1500, col="#0b1020"):
    return f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="{col}"/>'

# 1 hook: torre com etiqueta VENDIDA + aperto de mão
b = stars() + skyline(1250) + tower(540, 1300, 1100)
b += f'<line x1="700" y1="560" x2="760" y2="660" stroke="#ddd" stroke-width="5"/><g transform="rotate(-12 820 760)"><rect x="700" y="660" width="250" height="140" rx="16" fill="{CREAM}" stroke="#6b5a3a" stroke-width="6"/><circle cx="730" cy="690" r="12" fill="#6b5a3a"/><text x="835" y="755" text-anchor="middle" font-family="Anton" font-size="62" fill="{RED}">VENDIDA</text></g>'
b += ground(1300) + '<ellipse cx="540" cy="1420" rx="380" ry="34" fill="#000" opacity="0.5"/>'
b += gent(380, 1420, 0.8) + merchant(730, 1420, 0.8, flip=True)
b += '<line x1="452" y1="1170" x2="545" y2="1250" stroke="#262a36" stroke-width="36" stroke-linecap="round"/><line x1="668" y1="1185" x2="568" y2="1250" stroke="#7a5230" stroke-width="36" stroke-linecap="round"/>'
b += '<ellipse cx="557" cy="1252" rx="34" ry="24" fill="#eec29c" stroke="#2a1a0a" stroke-width="4"/>'
save("hook", svg(b))

# 2 prensa com papéis oficiais
b = '<rect x="0" y="1300" width="1080" height="620" fill="#2a1d14"/>'
b += '<rect x="300" y="700" width="480" height="560" rx="20" fill="#3b4250" stroke="#11131a" stroke-width="8"/><rect x="340" y="760" width="400" height="120" fill="#232833"/>'
b += '<circle cx="540" cy="1120" r="120" fill="none" stroke="#11131a" stroke-width="20"/>' + "".join(f'<line x1="540" y1="1120" x2="{540+110*math.cos(a)}" y2="{1120+110*math.sin(a)}" stroke="#11131a" stroke-width="14"/>' for a in [0,1.05,2.1,3.14,4.2,5.25])
b += '<rect x="250" y="1250" width="580" height="60" fill="#11131a"/><rect x="760" y="900" width="160" height="30" fill="#11131a"/><circle cx="930" cy="915" r="30" fill="#d9a441"/>'
for (x,y,a) in [(200,520,-20),(470,420,12),(760,560,-8),(880,330,25),(330,300,-30),(640,250,5)]: b += paper(x,y,a)
b += paper(540, 1000, 0, 220)
save("press", svg(b, ("#3a2a20","#0d0907")))

# 3 hotel de luxo em Paris
b = stars(40, 600) + '<rect x="160" y="420" width="760" height="1100" fill="#e9dcc0" stroke="#5a4a30" stroke-width="8"/>'
b += '<path d="M140 430 Q540 300 940 430 Z" fill="#3a5068"/>'
for r in range(5):
    for c in range(5):
        b += f'<rect x="{210+c*140}" y="{520+r*170}" width="80" height="120" rx="40" fill="#ffd27a" stroke="#5a4a30" stroke-width="5"/>'
b += f'<rect x="420" y="1320" width="240" height="200" rx="110" fill="#ffd27a" stroke="#5a4a30" stroke-width="6"/>'
b += f'<rect x="300" y="1240" width="480" height="70" fill="{RED}"/><text x="540" y="1295" text-anchor="middle" font-family="Anton" font-size="56" fill="{YEL}">HÔTEL DE LUXE</text>'
b += f'<polygon points="420,1520 660,1520 760,1920 320,1920" fill="{RED}"/>' + ground(1520, "#1a1410").replace(f'width="{W}"', 'width="320"') 
b += '<rect x="760" y="1520" width="320" height="400" fill="#1a1410"/>'
b += tower(990, 1240, 560) 
save("lobby", svg(b))

# 4 reunião secreta
b = '<rect x="0" y="0" width="1080" height="1920" fill="#2a1a12" opacity="0.5"/>'
b += '<circle cx="540" cy="330" r="260" fill="url(#glow)"/><line x1="540" y1="0" x2="540" y2="240" stroke="#111" stroke-width="6"/><path d="M470 240 L610 240 L570 300 L510 300 Z" fill="#d9a441"/>'
for i,(x,s) in enumerate([(200,"#5a3a22"),(420,"#3b4f6b"),(660,"#6b3b3b"),(880,"#4a5a3a")]): b += merchant(x, 1180, 0.8, shirt=s, flip=i>1)
b += '<rect x="40" y="1100" width="1000" height="140" rx="20" fill="#5a3a1c" stroke="#2a1a0a" stroke-width="8"/><rect x="40" y="1230" width="1000" height="30" fill="#2a1a0a"/>'
for (x,y,a) in [(330,1150,-10),(760,1150,8)]: b += paper(x,y,a,120)
for i in range(6): b += f'<circle cx="{300+i*90}" cy="{700-i*60}" r="{30+i*12}" fill="#ccc" opacity="{0.25-i*0.03}"/>'
b += gent(540, 2050, 1.4, monocle=False)
save("meeting", svg(b, ("#4a2e1c","#0d0907")))

# 5 torre enferrujada, perdendo dinheiro
b = stars(40, 500) + tower(540, 1500, 1250, fill="url(#rust)", cracks=True)
for (x,y,a) in [(220,700,-20),(860,560,25),(160,1100,10),(900,1000,-15),(300,420,30),(780,1300,-25)]: b += bill(x,y,a,130)
for (x,y) in [(420,1560),(640,1600),(520,1640)]: b += f'<rect x="{x}" y="{y}" width="40" height="40" rx="6" fill="#5a2a14" transform="rotate(30 {x} {y})"/>'
b += f'<g opacity="0.95"><line x1="200" y1="420" x2="880" y2="1500" stroke="{RED}" stroke-width="40" stroke-linecap="round"/><line x1="880" y1="420" x2="200" y2="1500" stroke="{RED}" stroke-width="40" stroke-linecap="round"/></g>'
b += ground(1500)
save("rusty", svg(b, ("#3a2418","#0a0705")))

# 6 leilão: pilha de ferro + mãos com dinheiro
b = ""
for i in range(18):
    random.seed(i+40); x = 540 + random.randint(-330, 330); y = 900 + random.randint(-150, 260)
    b += f'<rect x="{x-160}" y="{y-24}" width="320" height="48" fill="url(#rust)" stroke="#2a140a" stroke-width="5" transform="rotate({random.randint(-35,35)} {x} {y})"/>'
for i in range(7):
    x = 90 + i * 150; y = 1500 + (i % 2) * 60
    b += f'<path d="M{x-40} 1920 L{x-35} {y} Q{x} {y-50} {x+35} {y} L{x+40} 1920 Z" fill="#eec29c" stroke="#2a1a0a" stroke-width="5"/>'
    b += f'<rect x="{x-60}" y="{y+120}" width="120" height="400" fill="#2a2f3d"/>' + bill(x, y-60, (i%3-1)*15, 140)
save("auction", svg(b, ("#2d2a3a","#0a0910")))

# 7 Paris 1925 (rua, carro antigo)
b = tower(820, 1150, 700, fill="#d9a441") + skyline(1250, "#2b2236")
b += ground(1250, "#3a3040") + '<rect x="0" y="1420" width="1080" height="500" fill="#24202c"/>'
for x in [120, 960]: b += f'<rect x="{x-8}" y="1050" width="16" height="400" fill="#111"/><circle cx="{x}" cy="1040" r="34" fill="#ffd27a"/><circle cx="{x}" cy="1040" r="110" fill="url(#glow)"/>'
b += '<g transform="translate(540,1560)"><rect x="-300" y="-120" width="600" height="110" rx="30" fill="#7a1018" stroke="#111" stroke-width="6"/><path d="M-170 -120 L-130 -240 L130 -240 L170 -120 Z" fill="#5a0c12" stroke="#111" stroke-width="6"/><rect x="-110" y="-220" width="90" height="80" fill="#9fc3e6"/><rect x="10" y="-220" width="90" height="80" fill="#9fc3e6"/>'
b += '<circle cx="-190" cy="0" r="62" fill="#111"/><circle cx="-190" cy="0" r="26" fill="#888"/><circle cx="190" cy="0" r="62" fill="#111"/><circle cx="190" cy="0" r="26" fill="#888"/><circle cx="290" cy="-70" r="20" fill="#ffd27a"/></g>'
save("street", svg(b, ("#c27a3a","#2a1420"), cy=0.3))

# 8 o "conde" sob o poste
b = stars(30, 700) + '<rect x="250" y="500" width="22" height="1100" fill="#111"/><path d="M200 500 L322 500 L300 430 L222 430 Z" fill="#111"/><circle cx="261" cy="520" r="34" fill="#ffd27a"/>'
b += '<polygon points="261,520 -100,1700 640,1700" fill="#ffe7a0" opacity="0.12"/>'
b += ground(1580) + '<ellipse cx="760" cy="1600" rx="320" ry="40" fill="#000" opacity="0.6"/>'
b += gent(560, 1600, 1.6)
save("conman", svg(b))

# 9 caixa que "copiava" dinheiro (EUA)
b = "".join(f'<rect x="0" y="{i*150}" width="1080" height="75" fill="{RED}" opacity="0.08"/>' for i in range(13))
b += '<rect x="230" y="760" width="620" height="520" rx="24" fill="#8a5a2c" stroke="#3a2412" stroke-width="10"/><rect x="270" y="800" width="540" height="440" rx="14" fill="none" stroke="#5a3a1c" stroke-width="8"/>'
b += '<rect x="420" y="1180" width="240" height="40" rx="8" fill="#111"/>'
for (x,y) in [(330,880),(750,880)]: b += f'<circle cx="{x}" cy="{y}" r="44" fill="#d9a441" stroke="#3a2412" stroke-width="6"/><line x1="{x}" y1="{y}" x2="{x+30}" y2="{y-28}" stroke="#3a2412" stroke-width="8"/>'
b += '<path d="M850 1000 L960 1000 L960 900" fill="none" stroke="#d9a441" stroke-width="20" stroke-linecap="round"/><circle cx="960" cy="890" r="26" fill="#d9a441"/>'
for (x,y,a) in [(540,1300,0),(420,1400,-15),(660,1420,18),(540,1520,5),(330,1560,-25),(760,1580,22),(470,1660,-8),(640,1700,12)]: b += bill(x,y,a,170)
b += f'<text x="540" y="1060" text-anchor="middle" font-family="Anton" font-size="120" fill="{YEL}">?</text>'
save("box", svg(b, ("#24354f","#070b14")))

# 10 fuga: lençóis pela janela
b = "".join(f'<rect x="{(c*180)+(90 if r%2 else 0)-90}" y="{r*90}" width="174" height="84" fill="#2a3346" stroke="#1a2030" stroke-width="4"/>' for r in range(22) for c in range(8))
b += '<rect x="390" y="300" width="300" height="300" fill="#05070c" stroke="#111" stroke-width="12"/>' + "".join(f'<rect x="{420+i*60}" y="300" width="16" height="300" fill="#555"/>' for i in range(5))
b += f'<polygon points="0,200 1080,700 1080,900 0,400" fill="{YEL}" opacity="0.18"/>'
for i in range(9): b += f'<path d="M{540+(i%2)*14-14} {600+i*140} q20 70 0 140" stroke="#f4f4f4" stroke-width="44" fill="none"/><circle cx="540" cy="{600+i*140+140}" r="30" fill="#ddd"/>'
save("escape", svg(b, ("#2a3346","#0a0d14")))

# 11 Alcatraz
b = stars(70, 800) + '<circle cx="820" cy="380" r="90" fill="#f4ead2"/><circle cx="855" cy="360" r="90" fill="#16233b"/>'
b += '<path d="M60 1300 Q200 1060 420 1040 L800 1020 Q960 1080 1040 1300 Z" fill="#3a3a40" stroke="#111" stroke-width="6"/>'
b += '<rect x="300" y="880" width="520" height="170" fill="#c9c2b0" stroke="#111" stroke-width="6"/>' + "".join(f'<rect x="{325+i*50}" y="920" width="24" height="60" fill="#111"/>' for i in range(10))
b += '<rect x="230" y="760" width="50" height="300" fill="#e0dccf" stroke="#111" stroke-width="5"/><rect x="222" y="740" width="66" height="40" fill="#111"/><circle cx="255" cy="760" r="140" fill="url(#glow)"/>'
b += '<rect x="0" y="1300" width="1080" height="620" fill="#0e2340"/>' + "".join(f'<path d="M{x} {y} q30 -20 60 0 q30 20 60 0" stroke="#3d6a9a" stroke-width="6" fill="none"/>' for x in range(-40, 1080, 160) for y in range(1360, 1900, 120))
b += '<rect x="0" y="1180" width="1080" height="160" fill="#c9d4e0" opacity="0.18"/>'
save("alcatraz", svg(b))
print("ok")
