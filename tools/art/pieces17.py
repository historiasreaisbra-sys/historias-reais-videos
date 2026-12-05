"""Peças vetoriais do Dia 17 (sem gerar cenas)."""
import math, random
W, H = 1080, 1920
YEL, RED, GOLD, CREAM = "#F5C518", "#E62434", "#d9a441", "#f4ead2"
DEFS = '''<defs>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a1c"/><stop offset="0.5" stop-color="#e2ad4a"/><stop offset="1" stop-color="#8a5a1c"/></linearGradient>
<linearGradient id="rust" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a2a14"/><stop offset="0.5" stop-color="#a5522a"/><stop offset="1" stop-color="#5a2a14"/></linearGradient>
<linearGradient id="suit" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0c0d12"/><stop offset="0.5" stop-color="#262a36"/><stop offset="1" stop-color="#0c0d12"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe7a0" stop-opacity="0.9"/><stop offset="1" stop-color="#ffe7a0" stop-opacity="0"/></radialGradient>
</defs>'''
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

