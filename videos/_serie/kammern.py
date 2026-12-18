"""DIE KAMMERWAND (THE LAST NIGHT · 20 KAMMERN): 20 Sicherheitskammern in einem Raster 4 x 5 an der Wand einer
Forschungshalle. Einheitliche Architektur (Stahlrahmen, gewölbtes Glas, Lampe oben, Sockel mit Nummer, Name und LED),
jede Kreatur in ihrem eigenen Licht (Farbe aus ACC).

wall(p) -> (svg, info)        Welt-Koordinaten: Wand von x 19..1061, y 200..1860 (Bild 1080 x 1920 bei Maßstab 1).
chamber(p, i, x, y, w, h)     eine Kammer (dieselbe Zeichnung, beliebig groß) – für Nahaufnahmen/Ausbruch.
Teile pro Kammer i: {p}lt{i} Licht, {p}dk{i} Dunkel-Schleier, {p}sp{i} Suchscheinwerfer, {p}mk{i} Marker-Rahmen,
{p}led{i} Status-LED, {p}gl{i} Glas, Monster-Präfix {p}m{i}_ (Teile siehe beasts.py).
cam(i_cols, row) -> (x, y, s) Kamera-Werte für die Weltgruppe {p}wd (svgOrigin 0 0), Mitte der Ansicht bei (540, 900).
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "db20"))
import beasts as B   # noqa: E402
import db20 as D     # noqa: E402

INK = "#0b0b0e"
ORDER = D.M_ORDER                     # K-01 .. K-20
COLS, ROWS = 4, 5
CW, CH, GAP = 250, 318, 14
X0, Y0 = 19, 200

# Licht jeder Kammer (passend zur Kreatur)
ACC = dict(laughing_man="#9fe0c8", tall_one="#cfe3ff", hollow_sister="#b49ae0", broken_mascot="#ffd27a", abomination="#c6e85a",
           nightmare="#b07cff", weeping_girl="#9fc4d8", crawler="#ff8a2a", porcelain_doll="#ffb0c0", mimic="#ff8fa8",
           hollow_deer="#a6ff7a", drowned="#4fe0d0", widow="#ff3a4a", scarecrow="#ff9a3a", horned_king="#ff8c2a",
           doctor="#b6ffc8", machine="#ff4a4a", grinner="#e8e4dc", raven="#f2c230", forgotten="#c8d0e0")


def cell_xy(i):
    return X0 + (i % COLS) * (CW + GAP), Y0 + (i // COLS) * (CH + GAP)


def defs(p):
    o = []
    for i, k in enumerate(ORDER):
        a = ACC[k]
        o.append(f'<radialGradient id="{p}rg{i}" cx=".5" cy=".18" r=".9"><stop offset="0" stop-color="{a}" stop-opacity=".75"/>'
                 f'<stop offset=".55" stop-color="{a}" stop-opacity=".16"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>')
    o.append(f'<linearGradient id="{p}cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/>'
             f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
             f'<radialGradient id="{p}spot"><stop offset="0" stop-color="#fffbe6" stop-opacity=".75"/><stop offset=".6" stop-color="#ffe9a0" stop-opacity=".22"/>'
             f'<stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>')
    return "<defs>" + "".join(o) + "</defs>"


def chamber(p, i, x, y, w, h, lit=True, dark=0.0, glass=True):
    """eine Sicherheitskammer; Maßstab aller Details = w / CW"""
    k = ORDER[i]
    m = D.MONSTERS[k]
    u = w / CW
    r = 20 * u
    gx, gy, gw, gh = x + 14 * u, y + 30 * u, w - 28 * u, h - 82 * u
    arch = (f"M{gx},{gy + gh} V{gy + gw * 0.42} A{gw / 2},{gw * 0.42} 0 0 1 {gx + gw},{gy + gw * 0.42} V{gy + gh}z")
    base_y = y + h - 52 * u
    o = [f'<g id="{p}c{i}" data-layout-allow-overlap>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#14161c" stroke="{INK}" stroke-width="{6 * u}"/>',
         f'<path d="{arch}" fill="#07080b"/>',
         f'<clipPath id="{p}cp{i}"><path d="{arch}"/></clipPath>',
         f'<g clip-path="url(#{p}cp{i})">',
         f'<g id="{p}lt{i}" opacity="{1 if lit else 0}"><rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="url(#{p}rg{i})"/>'
         f'<path d="M{gx + gw * 0.3},{gy} L{gx + gw * 0.7},{gy} L{gx + gw},{gy + gh} L{gx},{gy + gh}z" fill="url(#{p}cone)" opacity=".5"/>'
         f'<ellipse cx="{gx + gw / 2}" cy="{base_y - 6 * u}" rx="{gw * 0.42}" ry="{10 * u}" fill="{ACC[k]}" opacity=".35"/></g>',
         f'<g id="{p}mw{i}">{B.fitted(k, f"{p}m{i}_", gx + gw / 2, base_y - 8 * u, gw * 0.86, gh * 0.86)[0]}</g>',
         f'<rect id="{p}sp{i}" x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="url(#{p}spot)" opacity="0"/>',
         f'<rect id="{p}dk{i}" x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#020204" opacity="{dark}"/>',
         '</g>']
    if glass:
        o.append(f'<g id="{p}gl{i}"><path d="{arch}" fill="#cfe9ff" fill-opacity=".05" stroke="#cfe9ff" stroke-opacity=".45" stroke-width="{4 * u}"/>'
                 f'<path d="M{gx + 16 * u},{gy + gh - 20 * u} V{gy + gw * 0.5}" stroke="#fff" stroke-opacity=".18" stroke-width="{8 * u}" stroke-linecap="round"/>'
                 f'<path d="M{gx + 32 * u},{gy + gh * 0.55} V{gy + gw * 0.62}" stroke="#fff" stroke-opacity=".1" stroke-width="{4 * u}" stroke-linecap="round"/></g>')
    # Lampe oben
    o.append(f'<rect x="{x + w * 0.3}" y="{y + 8 * u}" width="{w * 0.4}" height="{12 * u}" rx="{5 * u}" fill="{ACC[k]}" stroke="{INK}" stroke-width="{3 * u}"/>')
    # Sockel: Nummer, Name, LED, Lichtstreifen
    o.append(f'<rect x="{x + 8 * u}" y="{base_y}" width="{w - 16 * u}" height="{44 * u}" rx="{8 * u}" fill="#0b0c10" stroke="#2a2e38" stroke-width="{3 * u}"/>'
             f'<rect x="{x + 8 * u}" y="{base_y}" width="{w - 16 * u}" height="{4 * u}" fill="{ACC[k]}" opacity=".8"/>'
             f'<text x="{x + 18 * u}" y="{base_y + 30 * u}" font-family="Montserrat" font-weight="900" font-size="{20 * u}" fill="#ff3a3a">{m["kammer"]}</text>'
             f'<text x="{x + 70 * u}" y="{base_y + 28 * u}" font-family="Montserrat" font-weight="800" font-size="{min(13, 150 / max(8, len(m["name"]) - 4) * 1.3) * u:.1f}" fill="#e8ebf2">{m["name"].replace("THE ", "")}</text>'
             f'<circle id="{p}led{i}" cx="{x + w - 22 * u}" cy="{base_y + 22 * u}" r="{8 * u}" fill="#2bd46a" stroke="{INK}" stroke-width="{2 * u}"/>')
    o.append(f'<rect id="{p}mk{i}" x="{x - 5 * u}" y="{y - 5 * u}" width="{w + 10 * u}" height="{h + 10 * u}" rx="{r + 4 * u}" fill="none" stroke="#ffd23a" stroke-width="{9 * u}" opacity="0"/>')
    o.append('</g>')
    return "".join(o)


def wall(p, lit=True, dark=0.0):
    """die ganze Kammerwand in der Halle (Weltgruppe {p}wd)"""
    o = [defs(p), f'<g id="{p}wd">',
         # Halle: Rückwand, Träger, Rohre, Laufstege zwischen den Reihen
         f'<rect x="-400" y="-300" width="1880" height="2600" fill="#0a0b10"/>',
         "".join(f'<rect x="{x}" y="-300" width="26" height="2600" fill="#12141a"/>' for x in range(-380, 1480, 132)),
         f'<path d="M-400,120 H1480 M-400,150 H1480" stroke="#1c1f28" stroke-width="10"/>',
         f'<path d="M-400,96 H1480" stroke="#2a3040" stroke-width="16"/>',
         f'<text id="{p}hdr" x="1040" y="160" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="30" letter-spacing="6" fill="#8a91a3">KAMMERWAND · 20 SUBJEKTE</text>']
    for r in range(ROWS + 1):
        yb = Y0 + r * (CH + GAP) - GAP / 2
        o.append(f'<rect x="-400" y="{yb - 4}" width="1880" height="10" fill="#1b1e27"/>'
                 f'<path d="M-400,{yb + 12} H1480" stroke="#ffcf3a" stroke-opacity=".18" stroke-width="3" stroke-dasharray="26 18"/>')
    for i in range(len(ORDER)):
        x, y = cell_xy(i)
        o.append(chamber(p, i, x, y, CW, CH, lit=lit, dark=dark))
    o.append(f'<rect x="-400" y="{Y0 + ROWS * (CH + GAP)}" width="1880" height="500" fill="#06070a"/>')
    o.append('</g>')
    return "".join(o)


def head_pt(i):
    """ungefährer Kopfpunkt der Kreatur i in Weltkoordinaten (für Nahaufnahmen)"""
    k = ORDER[i]
    x, y = cell_xy(i)
    u = 1
    gx, gy, gw, gh = x + 14, y + 30, CW - 28, CH - 82
    base_y = y + CH - 52 - 8
    bw, bh = B.SIZE[k]
    s = min(gw * 0.86 / bw, gh * 0.86 / bh)
    hx, hy = B.PIVOT[k]["hd"]
    cx = gx + gw / 2 - B.CX.get(k, 0) * s
    top = -bh
    return cx + hx * s, base_y + (hy + (top - hy) * 0.45) * s


def cam_for(cx, cy, s, fx=540, fy=900):
    """Weltgruppe so verschieben/skalieren, dass Weltpunkt (cx, cy) bei (fx, fy) im Bild liegt"""
    return round(fx - s * cx, 1), round(fy - s * cy, 1), s


def cam_pair(row, left, s=2.05):
    """zwei Kammern einer Reihe (left=True: Spalten 0+1, sonst 2+3)"""
    c0 = 0 if left else 2
    x0, y0 = cell_xy(row * COLS + c0)
    return cam_for(x0 + CW + GAP / 2, y0 + CH / 2, s)


def cam_cell(i, s=3.0, fy=900):
    x, y = cell_xy(i)
    return cam_for(x + CW / 2, y + CH / 2, s, fy=fy)
