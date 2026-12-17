"""Roulette-Grafiken für THE LAST NIGHT: jedes Monster und jeder Gegenstand der Datenbank bekommt ein Bild für die Karte.

- Monster MIT fertiger Zeichnung (cast.py) erscheinen als echte Figur.
- Alle anderen erscheinen als SILHOUETTE (schwarz, Akzent-Augen) nach dem Silhouetten-Text aus designs.json.
  Das sind Roulette-Symbole, keine fertigen Charakter-Designs: vor einem Auftritt in der Geschichte braucht das
  Monster eine Zeichnung in cast.py (siehe SKILL.md).
- Gegenstände ohne Zeichnung bekommen ein flaches Icon im Serien-Stil.
- Neue Einträge ohne Grafik bekommen automatisch einen Platzhalter (Nebel-Silhouette / Kiste mit '?'), damit sie
  sofort im Roulette erscheinen.
Koordinaten: Monster = Füße bei (0,0), nach oben negativ, Höhe ca. 1000. Gegenstände = Mitte (0,0), ca. 300x300.
glyph_boxes.json enthält die gemessenen Rahmen (measure_glyphs.js), damit jede Grafik in ihre Karte passt.
"""
import json
from pathlib import Path

import cast as C

INK = C.INK
S = "#0b0b10"           # Silhouette
BOX = json.loads((Path(__file__).with_name("glyph_boxes.json")).read_text()) if Path(__file__).with_name("glyph_boxes.json").exists() else {}


def _eyes(xs, y, col, r=9):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r * 2.4}" fill="{col}" opacity=".25"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' for x in xs)


# ------------------------------------------------------------------ Monster-Silhouetten
def m_elder(p, a):
    roots = "".join(f'<path d="M{x},-20 Q{x * 1.6},-5 {x * 2.2},0" stroke="{S}" stroke-width="26" fill="none" stroke-linecap="round"/>' for x in (-90, -40, 40, 90))
    br = "".join(f'<path d="M{x0},{y0} Q{x1},{y1} {x2},{y2}" stroke="{S}" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for x0, y0, x1, y1, x2, y2, w in
                 ((-60, -620, -200, -760, -330, -800, 40), (60, -640, 210, -720, 340, -860, 40), (-20, -760, -60, -900, -150, -1000, 30),
                  (30, -760, 90, -900, 190, -980, 30), (-200, -760, -260, -880, -300, -960, 18), (210, -720, 300, -760, 360, -700, 18)))
    return (f'{roots}<path d="M-140,0 Q-110,-300 -80,-640 Q0,-700 80,-640 Q110,-300 140,0z" fill="{S}"/>{br}'
            f'<path d="M-50,-470 q20,-30 40,0 M10,-470 q20,-30 40,0" stroke="{a}" stroke-width="6" fill="none"/>' + _eyes((-30, 30), -455, a, 8)
            + f'<ellipse cx="0" cy="-360" rx="34" ry="50" fill="#000"/>')


def m_hounds(p, a):
    def dog(x, s, collar=False):
        spikes = "".join(f'<path d="M{x + s * k},{-150 * s} l{-10 * s},{-60 * s}" stroke="{S}" stroke-width="{8 * s}"/>' for k in range(-70, 80, 30))
        c = f'<rect x="{x + 75 * s}" y="{-205 * s}" width="{30 * s}" height="{14 * s}" fill="#a57a4a"/>' if collar else ""
        return (f'<path d="M{x - 110 * s},{-150 * s} Q{x},{-190 * s} {x + 90 * s},{-160 * s} L{x + 140 * s},{-230 * s} L{x + 170 * s},{-200 * s} '
                f'L{x + 120 * s},{-140 * s} L{x + 80 * s},{-120 * s} L{x - 100 * s},{-110 * s}z" fill="{S}"/>'
                f'<path d="M{x - 90 * s},{-115 * s} L{x - 100 * s},0 M{x + 70 * s},{-120 * s} L{x + 80 * s},0 M{x - 20 * s},{-115 * s} L{x - 30 * s},0" '
                f'stroke="{S}" stroke-width="{16 * s}" stroke-linecap="round"/>{spikes}{c}' + _eyes((x + 145 * s,), -205 * s, a, 6 * s))
    return dog(-160, 1.0) + dog(160, 1.0) + dog(0, 1.35, True)


def m_shadow(p, a):
    return (f'<path d="M-40,-900 Q0,-960 40,-900 L44,-860 L90,-850 L-90,-850 L-44,-860z" fill="{S}"/>'
            f'<ellipse cx="0" cy="-800" rx="56" ry="70" fill="{S}"/>'
            f'<path d="M-90,-720 Q0,-760 90,-720 L130,-300 L80,0 L30,0 L0,-300 L-30,0 L-80,0 L-130,-300z" fill="{S}"/>'
            f'<path d="M-90,-700 L-180,-380 M90,-700 L180,-380" stroke="{S}" stroke-width="40" stroke-linecap="round"/>'
            + _eyes((-20, 20), -810, "#ffffff", 7))


def m_wick(p, a):
    return (f'<path d="M-120,0 L-80,-640 Q0,-680 80,-640 L120,0z" fill="{S}"/>'
            f'<path d="M-80,-620 L-170,-260 M80,-620 L170,-260" stroke="{S}" stroke-width="30" stroke-linecap="round"/>'
            f'<rect x="-50" y="-860" width="100" height="220" rx="12" fill="#f2ead2"/><path d="M-50,-800 q20,30 0,60" stroke="#d8ceb4" stroke-width="10" fill="none"/>'
            f'<path d="M0,-860 L0,-890" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M0,-895 C30,-940 -30,-980 10,-1030 C40,-1060 -10,-1090 20,-1120" stroke="#8a90a0" stroke-width="10" fill="none" opacity=".7"/>'
            + _eyes((-18, 18), -780, "#2a2119", 7))


def m_underneath(p, a):
    def arm(sx):
        return (f'<path d="M{sx * 40},-40 L{sx * 120},-260 L{sx * 70},-430 L{sx * 150},-560" stroke="#6a7186" stroke-width="26" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
                + "".join(f'<path d="M{sx * 150},-560 l{sx * (k * 14 - 20)},-60" stroke="#f6f6f2" stroke-width="8" stroke-linecap="round"/>' for k in range(4)))
    return (f'<rect x="-330" y="-40" width="660" height="40" fill="#3a3024"/><rect x="-70" y="-44" width="140" height="48" fill="#000"/>'
            + arm(-1) + arm(1) + _eyes((-22, 22), -20, a, 6))


def m_static(p, a):
    stripes = "".join(f'<rect x="-70" y="{-600 + k * 40}" width="140" height="16" fill="#8a909e" opacity=".55"/>' for k in range(14))
    return (f'<path d="M-70,-620 L70,-620 L80,-60 L30,0 L-30,0 L-80,-60z" fill="{S}"/>{stripes}'
            f'<path d="M-70,-600 L-170,-300 M70,-600 L170,-300" stroke="{S}" stroke-width="28" stroke-linecap="round"/>'
            f'<rect x="-120" y="-840" width="240" height="200" rx="20" fill="#1a1d24" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-96" y="-816" width="192" height="150" rx="10" fill="#c9ced8"/>'
            + "".join(f'<rect x="-96" y="{-816 + k * 15}" width="192" height="6" fill="#6a7186" opacity=".6"/>' for k in range(10))
            + f'<path d="M-40,-840 L-90,-920 M40,-840 L90,-920" stroke="{INK}" stroke-width="6"/>' + _eyes((-40, 40), -745, a, 9))


def m_swarm(p, a):
    import math
    pts = []
    for k in range(150):
        t = k * 2.399
        r = (k / 150) ** 0.5
        if k < 40:
            x, y = 70 * r * math.cos(t), -780 + 80 * r * math.sin(t)
        else:
            x, y = 130 * r * math.cos(t) * (1 - 0.3 * (k % 3 == 0)), -380 + 360 * r * math.sin(t)
        pts.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="13" ry="7" fill="#d8d28a" opacity=".85" transform="rotate({k * 37 % 180} {x:.0f} {y:.0f})"/>')
    return "".join(pts) + _eyes((-24, 24), -790, a, 8)


def m_twins(p, a):
    def kid(x):
        return (f'<ellipse cx="{x}" cy="-470" rx="60" ry="70" fill="{S}"/>'
                f'<path d="M{x - 70},-400 L{x + 70},-400 L{x + 90},-120 L{x - 90},-120z" fill="{S}"/>'
                f'<path d="M{x - 40},-120 L{x - 40},0 M{x + 40},-120 L{x + 40},0" stroke="{S}" stroke-width="26"/>' + _eyes((x - 20, x + 20), -480, "#e8ebf2", 6))
    return kid(-170) + kid(170) + f'<path d="M-140,-520 Q0,-720 140,-520" stroke="{a}" stroke-width="10" fill="none"/>'


def m_deer(p, a):
    ant = "".join(f'<path d="M{s * 30},-760 Q{s * 80},-860 {s * 70},-940 M{s * 55},-830 l{s * 50},-30" stroke="{S}" stroke-width="14" fill="none" stroke-linecap="round"/>' for s in (-1, 1))
    return (f'<path d="M-260,-420 Q-40,-500 170,-460 L210,-560 Q230,-700 200,-760 L250,-740 L250,-640 L240,-430 Q200,-360 -230,-350z" fill="{S}"/>'
            f'<g transform="translate(225,0)">{ant}</g>'
            f'<path d="M-230,-370 Q-250,-200 -210,0 M-160,-360 Q-120,-180 -170,0 M150,-400 Q170,-200 130,0 M200,-410 Q240,-220 220,0" '
            f'stroke="{S}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<circle cx="215" cy="-610" r="18" fill="#c8a050" stroke="{INK}" stroke-width="5"/>' + _eyes((235,), -730, "#ffffff", 6))


def m_guest(p, a):
    return (f'<rect x="-90" y="-940" width="180" height="20" fill="{S}"/><rect x="-60" y="-1040" width="120" height="110" fill="{S}"/>'
            f'<ellipse cx="0" cy="-860" rx="58" ry="70" fill="{S}"/>'
            f'<path d="M-100,-780 L100,-780 L130,0 L-130,0z" fill="{S}"/>'
            f'<rect x="60" y="-560" width="120" height="100" fill="{a}" stroke="{INK}" stroke-width="6"/><path d="M120,-560 L120,-460 M60,-510 L180,-510" stroke="#ffe28a" stroke-width="10"/>'
            f'<path d="M100,-760 L120,-530" stroke="{S}" stroke-width="30" stroke-linecap="round"/>' + _eyes((-20, 20), -870, "#ffffff", 5))


def m_echo(p, a):
    rings = "".join(f'<path d="M{s * 90},-640 q{s * (40 + k * 30)},{-60 - k * 20} 0,{-140 - k * 40}" stroke="{a}" stroke-width="7" fill="none" opacity="{.8 - k * .2}"/>' for s in (-1, 1) for k in range(3))
    return (f'<path d="M-60,-430 Q0,-480 60,-430 Q160,-250 120,0 L-120,0 Q-160,-250 -60,-430z" fill="{S}"/>'
            f'<ellipse cx="0" cy="-560" rx="70" ry="90" fill="{S}"/><ellipse cx="-110" cy="-650" rx="40" ry="110" fill="{S}" transform="rotate(-25 -110 -650)"/>'
            f'<ellipse cx="110" cy="-650" rx="40" ry="110" fill="{S}" transform="rotate(25 110 -650)"/>{rings}' + _eyes((-24, 24), -570, a, 7))


def m_burrow(p, a):
    return (f'<path d="M-300,0 Q-150,-80 0,-60 Q150,-80 300,0z" fill="#5a4a36"/>'
            f'<path d="M-110,-30 Q-140,-500 0,-600 Q140,-500 110,-30z" fill="#e8d8c8" stroke="{INK}" stroke-width="8"/>'
            + "".join(f'<path d="M-115,{-120 - k * 90} Q0,{-90 - k * 90} 115,{-120 - k * 90}" stroke="#b8a898" stroke-width="6" fill="none"/>' for k in range(5))
            + f'<ellipse cx="0" cy="-560" rx="70" ry="40" fill="#2a1a14"/>'
            + "".join(f'<path d="M{-60 + k * 20},-575 l6,22" stroke="#f6f6f2" stroke-width="6"/>' for k in range(7)))


def m_miner(p, a):
    cone = f'<path d="M60,-760 L360,-560 L360,-900z" fill="#ffd35a" opacity=".25"/>'
    return (cone + f'<path d="M-120,0 L-100,-420 Q-60,-620 60,-640 Q140,-560 120,-420 L130,0z" fill="{S}"/>'
            f'<ellipse cx="40" cy="-720" rx="72" ry="78" fill="{S}"/><path d="M-40,-760 Q40,-860 120,-760z" fill="#4a4a3a" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="80" cy="-780" r="18" fill="#ffd35a"/><path d="M-90,-460 L-60,-150 M110,-460 L190,-250" stroke="{S}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M190,-250 l60,-40 l-20,80z" fill="#8a5a30"/>')


def m_drowned(p, a):
    drips = "".join(f'<path d="M{x},-560 L{x - 6},{-240 + (k % 3) * 40}" stroke="#1d2a22" stroke-width="18" stroke-linecap="round"/>' for k, x in enumerate(range(-80, 90, 32)))
    drops = "".join(f'<ellipse cx="{x}" cy="{-150 + k * 30}" rx="6" ry="10" fill="{a}" opacity=".8"/>' for k, x in enumerate((-70, -10, 50)))
    return (f'<path d="M-120,0 Q-140,-300 -90,-520 Q0,-580 90,-520 Q140,-300 120,0z" fill="#2f4a5a"/>'
            f'<ellipse cx="0" cy="-640" rx="90" ry="100" fill="#2f4a5a"/><path d="M-100,-680 Q0,-780 100,-680 L100,-560 L-100,-560z" fill="#1d2a22"/>'
            f'{drips}{drops}' + _eyes((-30, 30), -620, "#e8ebf2", 7))


def m_ferryman(p, a):
    return (f'<path d="M-330,-60 L330,-60 L270,0 L-270,0z" fill="#1a1a1a"/>'
            f'<path d="M-80,-60 L-60,-860 Q0,-960 60,-860 L80,-60z" fill="#6a7080" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-830" rx="40" ry="50" fill="#000"/>'
            f'<path d="M60,-560 L260,-860 M260,-860 L260,-60" stroke="#3a3024" stroke-width="12"/>'
            f'<circle cx="-150" cy="-560" r="70" fill="{a}" opacity=".25"/><rect x="-175" y="-600" width="50" height="70" rx="8" fill="{a}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-150,-600 L-150,-640 L-60,-640" stroke="{INK}" stroke-width="6" fill="none"/>' + _eyes((-14, 14), -835, a, 5))


def m_wisp(p, a):
    out = f'<path d="M-300,0 Q0,-60 300,0z" fill="#2a3020"/>'
    for k, (x, y) in enumerate(((-180, -380), (-40, -560), (130, -440), (230, -680), (-230, -720), (40, -820))):
        out += f'<path d="M{x},{y} L{x},{y - 220}" stroke="#6a7186" stroke-width="2" opacity=".5"/>'
        out += f'<circle cx="{x}" cy="{y}" r="60" fill="{a}" opacity=".18"/><circle cx="{x}" cy="{y}" r="22" fill="{a}"/>'
    return out


def m_bellman(p, a):
    return (f'<path d="M-160,0 L-110,-640 Q0,-700 110,-640 L160,0z" fill="#6a4a30"/>'
            f'<path d="M-110,-600 L-200,-260 M110,-600 L200,-260" stroke="#6a4a30" stroke-width="44" stroke-linecap="round"/>'
            f'<path d="M-110,-660 Q-110,-900 0,-920 Q110,-900 110,-660z" fill="#c8a050" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-130,-660 L130,-660" stroke="#8aa080" stroke-width="14"/><circle cx="0" cy="-640" r="26" fill="#8aa080" stroke="{INK}" stroke-width="5"/>'
            + _eyes((-30, 30), -780, "#000", 9))


def m_minute(p, a):
    return (f'<rect x="-110" y="-980" width="220" height="980" rx="20" fill="#111" stroke="#2a2a30" stroke-width="8"/>'
            f'<circle cx="0" cy="-820" r="80" fill="#e8be55" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M0,-820 L0,-880 M0,-820 L40,-800" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M0,-700 L0,-300" stroke="#e8be55" stroke-width="6"/><circle cx="0" cy="-300" r="40" fill="#e8be55"/>'
            f'<path d="M-110,-640 L-220,-360 M110,-640 L220,-360" stroke="#111" stroke-width="26" stroke-linecap="round"/>'
            f'<rect x="-60" y="-160" width="120" height="50" fill="#000"/><text x="0" y="-122" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="{a}">03:17</text>')


def m_other(p, a):
    """THE OTHER: grauer Doppelgänger des Outcast – Kapuzen-Silhouette, lidlose Augen, Narbe gespiegelt"""
    return (f'<path d="M-150,-540 C-160,-800 160,-800 150,-540 C146,-470 120,-420 90,-400 L-90,-400 C-120,-420 -146,-470 -150,-540z" fill="#7a7a7a"/>'
            f'<path d="M-96,-560 C-100,-700 100,-700 96,-560 C92,-490 70,-440 0,-430 C-70,-440 -92,-490 -96,-560z" fill="#b8b8b4"/>'
            f'<path d="M-100,-600 L-80,-660 L-50,-610 L-20,-670 L10,-612 L40,-668 L70,-608 L100,-640 L96,-700 L-96,-700z" fill="#2a2a2e"/>'
            f'<path d="M-120,-400 L120,-400 L136,-120 L-136,-120z" fill="#7a7a7a"/>'
            f'<path d="M-46,-120 L-46,0 M46,-120 L46,0" stroke="#5a5a5e" stroke-width="44"/>'
            f'<ellipse cx="-42" cy="-560" rx="20" ry="20" fill="#f0f0ec"/><ellipse cx="42" cy="-560" rx="20" ry="20" fill="#f0f0ec"/>'
            f'<circle cx="-42" cy="-560" r="8" fill="#000"/><circle cx="42" cy="-560" r="8" fill="#000"/>'
            f'<path d="M46,-612 L52,-582" stroke="{a}" stroke-width="7"/>')


def m_unknown(p, a):
    """Platzhalter für neue Monster ohne Grafik"""
    return (f'<path d="M-130,0 Q-160,-400 -80,-700 Q0,-800 80,-700 Q160,-400 130,0z" fill="{S}" opacity=".9"/>'
            f'<text x="0" y="-380" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="200" fill="{a}" opacity=".5">?</text>'
            + _eyes((-30, 30), -640, a, 8))


MONSTER_GLYPHS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("m_") and k != "m_unknown"}


# ------------------------------------------------------------------ Gegenstands-Icons
def _o(w=6):
    return f'stroke="{INK}" stroke-width="{w}"'


ITEM_GLYPHS = {
    "night_camera": lambda: (f'<rect x="-130" y="-80" width="200" height="140" rx="18" fill="#2a2d36" {_o()}/>'
                             f'<rect x="-110" y="-60" width="110" height="90" rx="8" fill="#5dff9a" opacity=".85"/>'
                             f'<path d="M70,-50 L140,-90 L140,70 L70,30z" fill="#1a1d24" {_o()}/><circle cx="-90" cy="-40" r="8" fill="#ff2a2a"/>'),
    "thermal": lambda: (f'<path d="M-40,40 L-20,140 L30,140 L20,40z" fill="#f2c200" {_o()}/>'
                        f'<rect x="-130" y="-100" width="260" height="150" rx="20" fill="#f2c200" {_o()}/>'
                        f'<rect x="-100" y="-75" width="200" height="100" rx="8" fill="#2a4aff"/><circle cx="0" cy="-25" r="38" fill="#ff3a1a"/><circle cx="0" cy="-25" r="18" fill="#ffe28a"/>'),
    "polaroid": lambda: (f'<rect x="-130" y="-110" width="260" height="190" rx="22" fill="#f4f3ee" {_o()}/>'
                         + "".join(f'<rect x="{-130 + k * 18}" y="-30" width="18" height="40" fill="{c}"/>' for k, c in enumerate(("#ff3a3a", "#ffb02a", "#ffe28a", "#5dff9a", "#4f9fd8")))
                         + f'<circle cx="40" cy="-20" r="54" fill="#2a2d36" {_o()}/><circle cx="40" cy="-20" r="24" fill="#4f9fd8"/>'
                         f'<rect x="-90" y="80" width="180" height="60" fill="#fff" {_o(4)}/>'),
    "binoculars": lambda: (f'<rect x="-130" y="-90" width="110" height="180" rx="40" fill="#1a1d24" {_o()}/><rect x="20" y="-90" width="110" height="180" rx="40" fill="#1a1d24" {_o()}/>'
                           f'<rect x="-30" y="-40" width="60" height="60" fill="#2a2d36" {_o()}/>'
                           f'<circle cx="-75" cy="60" r="34" fill="#4f9fd8"/><circle cx="75" cy="60" r="34" fill="#4f9fd8"/><path d="M50,40 L95,80 M70,30 L60,70" stroke="#fff" stroke-width="4"/>'),
    "compass": lambda: (f'<circle cx="0" cy="0" r="130" fill="#c8a050" {_o()}/><circle cx="0" cy="0" r="100" fill="#f4f3ee" {_o(4)}/>'
                        f'<path d="M0,-80 L20,0 L0,80 L-20,0z" fill="#ff2a2a" {_o(3)}/><path d="M-60,-70 L-20,-20 L-40,30" stroke="#8a90a0" stroke-width="4" fill="none"/>'
                        f'<circle cx="0" cy="-140" r="18" fill="#c8a050" {_o()}/>'),
    "chalk": lambda: (f'<rect x="-120" y="-30" width="240" height="120" rx="8" fill="#4f9fd8" {_o()}/>'
                      + "".join(f'<rect x="{-90 + k * 60}" y="{-110 + (k == 2) * 40}" width="40" height="{140 - (k == 2) * 40}" rx="8" fill="#f4f3ee" {_o(5)}/>' for k in range(3))),
    "rope": lambda: ("".join(f'<ellipse cx="0" cy="20" rx="{120 - k * 22}" ry="{80 - k * 14}" fill="none" stroke="#ff8a2a" stroke-width="18"/>' for k in range(4))
                     + f'<path d="M100,0 L160,-110 M160,-110 l-40,-10 M160,-110 l10,-40 M160,-110 l30,10" stroke="#8a90a0" stroke-width="12" stroke-linecap="round"/>'),
    "radio": lambda: (f'<path d="M50,-80 L70,-200" stroke="{INK}" stroke-width="12"/><rect x="-80" y="-90" width="160" height="230" rx="22" fill="#1a1d24" {_o()}/>'
                      f'<rect x="-55" y="-60" width="110" height="60" rx="6" fill="#5dff9a" opacity=".8"/>'
                      + "".join(f'<rect x="-50" y="{30 + k * 22}" width="100" height="8" fill="#5a5e6e"/>' for k in range(4))
                      + f'<circle cx="60" cy="-120" r="8" fill="#ff2a2a"/>'),
    "recorder": lambda: (f'<rect x="-90" y="-130" width="180" height="260" rx="18" fill="#c9ced8" {_o()}/>'
                         f'<rect x="-65" y="-105" width="130" height="80" rx="6" fill="#2a2d36"/><circle cx="-30" cy="-65" r="20" fill="#8a90a0"/><circle cx="30" cy="-65" r="20" fill="#8a90a0"/>'
                         + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#5a5e6e"/>' for x in (-40, -15, 10, 35) for y in (20, 45, 70))
                         + f'<circle cx="55" cy="100" r="14" fill="#ff2a2a" {_o(3)}/>'),
    "whistle": lambda: (f'<path d="M-130,-40 L40,-40 Q120,-40 120,30 Q120,100 40,100 Q-10,100 -20,40 L-130,40z" fill="#f2c200" {_o()}/>'
                        f'<rect x="-60" y="-40" width="30" height="24" fill="#000"/><path d="M110,20 Q160,-60 200,-120" stroke="#ff2a2a" stroke-width="10" fill="none"/>'),
    "first_aid": lambda: (f'<rect x="-130" y="-100" width="260" height="190" rx="18" fill="#f4f3ee" {_o()}/><rect x="-40" y="-130" width="80" height="34" rx="8" fill="#8a90a0" {_o(5)}/>'
                          f'<path d="M-20,-60 h40 v40 h40 v40 h-40 v40 h-40 v-40 h-40 v-40 h40z" fill="#ff2a2a"/>'),
    "smelling_salts": lambda: (f'<rect x="-30" y="-150" width="60" height="50" rx="8" fill="#a57a4a" {_o()}/>'
                               f'<path d="M-40,-100 L40,-100 L80,-40 L80,120 Q0,150 -80,120 L-80,-40z" fill="#6a3a1a" {_o()}/>'
                               f'<rect x="-60" y="-10" width="120" height="80" fill="#f4f3ee" {_o(4)}/><path d="M-40,15 h80 M-40,40 h60" stroke="#5a5e6e" stroke-width="6"/>'),
    "stay_awake": lambda: (f'<rect x="-140" y="-80" width="280" height="160" rx="14" fill="#c9ced8" {_o()}/>'
                           + "".join(f'<ellipse cx="{x}" cy="0" rx="34" ry="24" fill="#ff2a2a" {_o(4)}/>' for x in (-80, 0, 80))
                           + f'<text x="0" y="62" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" fill="#5a5e6e">0317</text>'),
    "uv_lamp": lambda: (f'<circle cx="110" cy="-20" r="90" fill="#b45aff" opacity=".25"/><rect x="-140" y="-40" width="220" height="60" rx="18" fill="#2a2d36" {_o()}/>'
                        f'<rect x="60" y="-55" width="60" height="90" rx="10" fill="#b45aff" {_o()}/><rect x="-100" y="-30" width="70" height="20" fill="#f4f3ee"/>'),
    "time_watch": lambda: (f'<circle cx="0" cy="-140" r="22" fill="none" {_o(10)}/><circle cx="0" cy="0" r="125" fill="#c8a050" {_o()}/>'
                           f'<circle cx="0" cy="0" r="100" fill="#f4f3ee" {_o(4)}/><circle cx="0" cy="45" r="32" fill="#e8ebf2" {_o(3)}/>'
                           f'<path d="M0,0 L0,-70" stroke="{INK}" stroke-width="8"/><path d="M0,0 L55,-35" stroke="#ff2a2a" stroke-width="8"/>'),
    "canary": lambda: (f'<path d="M-110,120 L-110,-40 Q0,-170 110,-40 L110,120" fill="none" stroke="#c8a050" stroke-width="8"/>'
                       + "".join(f'<path d="M{x},120 L{x},{-40 - (60 - abs(x) // 2) * (abs(x) < 110)}" stroke="#c8a050" stroke-width="5"/>' for x in (-70, -35, 0, 35, 70))
                       + f'<rect x="-120" y="110" width="240" height="20" fill="#c8a050" {_o(4)}/><circle cx="0" cy="-150" r="16" fill="none" stroke="#c8a050" stroke-width="7"/>'
                       f'<ellipse cx="0" cy="40" rx="45" ry="35" fill="#f2c200" {_o(4)}/><circle cx="30" cy="5" r="24" fill="#f2c200" {_o(4)}/><path d="M52,5 l20,6 l-20,6z" fill="#ff8a2a"/>'),
    "coin": lambda: (f'<circle cx="0" cy="0" r="130" fill="#8a5a30" {_o()}/><circle cx="0" cy="0" r="100" fill="none" stroke="#c8a050" stroke-width="6"/>'
                     f'<circle cx="0" cy="0" r="24" fill="#000"/><text x="0" y="78" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="#c8a050">1987</text>'
                     f'<path d="M-30,-40 Q0,-110 30,-40z" fill="#c8a050"/>'),
    "tuning_fork": lambda: (f'<rect x="-150" y="-110" width="300" height="220" rx="20" fill="#3a1a2a" {_o()}/>'
                            f'<path d="M-30,-80 L-30,20 Q0,50 30,20 L30,-80 M0,40 L0,90" stroke="#c9ced8" stroke-width="16" fill="none" stroke-linecap="round"/>'
                            f'<text x="80" y="20" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="#5dff9a">0317</text>'),
    "glow_sticks": lambda: ("".join(f'<rect x="{-90 + k * 50}" y="-130" width="34" height="260" rx="16" fill="#5dff9a" {_o(5)} transform="rotate({(k - 1.5) * 8} 0 0)"/>' for k in range(4))
                            + f'<rect x="-110" y="-10" width="220" height="26" fill="#2a2d36"/>'),
    "flare": lambda: (f'<circle cx="0" cy="-130" r="70" fill="#ff3a1a" opacity=".3"/><rect x="-35" y="-110" width="70" height="240" rx="12" fill="#ff2a2a" {_o()}/>'
                      f'<rect x="-40" y="-130" width="80" height="40" rx="8" fill="#2a2d36" {_o()}/><rect x="-35" y="0" width="70" height="40" fill="#f4f3ee"/>'),
    "camphor": lambda: (f'<rect x="-40" y="-150" width="80" height="60" rx="10" fill="#2a2d36" {_o()}/>'
                        f'<path d="M-70,-90 L70,-90 L90,-40 L90,130 L-90,130 L-90,-40z" fill="#4f7f42" {_o()}/>'
                        f'<rect x="-65" y="-10" width="130" height="90" fill="#e8dcb8" {_o(4)}/><path d="M-45,15 h90 M-45,40 h70" stroke="#5a5e6e" stroke-width="6"/>'),
}


def i_unknown():
    return (f'<rect x="-120" y="-100" width="240" height="200" rx="16" fill="#3a3024" {_o()}/>'
            f'<text x="0" y="60" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="170" fill="#ffe28a">?</text>')


# ------------------------------------------------------------------ öffentliche Funktionen
def monster_glyph(key, p, draw=None, accent="#ff2a2a"):
    """(svg, gezeichnet?) – fertige Figur aus cast.py oder Silhouette/Platzhalter"""
    if draw:
        return C.monster(draw, p, **({"eyes": True} if draw in ("hollow", "faceless") else {})), True
    fn = MONSTER_GLYPHS.get(key, m_unknown)
    return f'<g id="{p}">{fn(p, accent)}</g>', False


def item_glyph(key, p, draw=None):
    if draw:
        return C.item(draw, p), True
    return f'<g id="{p}">{ITEM_GLYPHS.get(key, i_unknown)()}</g>', False


def fit(kind, key, w, h):
    """Skalierung + Verschiebung, damit die Grafik mittig in eine w×h-Box passt (gemessene Rahmen)"""
    b = BOX.get(f"{kind}:{key}")
    if b is None:
        b = [-300, -1000, 600, 1000] if kind == "monster" else [-150, -150, 300, 300]
    x, y, bw, bh = b
    s = min(w / bw, h / bh)
    return s, -(x + bw / 2) * s, -(y + bh / 2) * s
