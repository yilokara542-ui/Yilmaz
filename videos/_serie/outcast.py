"""THE OUTCAST (v2, Redesign 17.12.2026: erwachsener, kantiger, tiefe dunkle Augen, abgenutzte Kleidung, angespannte Haltung) – fester Protagonist von THE LAST NIGHT – 03:17 AM (ersetzt THE SLEEPWALKER ab 17.12.2026).

Zentrale Charakterdefinition: Diese Datei ist die EINZIGE Zeichnung der Figur. Jede Szene, jedes Blatt und jede
Nahaufnahme ruft outcast()/outcast_side() auf. Farben, Proportionen, Frisur, Narbe und Kleidung stehen hier und
nirgends sonst; der Kanon-Text steht in lastnight/universe.py (HERO), der Test in lastnight/test_hero.py.

Rig (gleiche Ids wie das alte hero(), daher in allen Szenen austauschbar):
  {p} Bewegung, {p}bd Körper, {p}hd Kopf, {p}fc Gesicht, {p}al/{p}ar Arme, {p}ll/{p}lr Beine
  Ausdrucks-Gruppen: siehe GROUPS / EXPRS
  Zweitbewegung: {p}hr Haarsträhnen, {p}hood Kapuzenrand, {p}ds Kordeln
  Rückansicht im selben Rig: {p}bkh (Kopf) + {p}bkt (Rumpf), Deckkraft 0 = vorn, 1 = von hinten (zum Umdrehen)
Ursprung an den Füßen, Höhe ca. 760 (Kapuzenspitze). Natürliche, schlanke Proportionen: Kopf ca. 1/7 der Höhe.
Stil: dunkle 2D-Illustration, feine schwarze Kontur, Zellschatten (Licht von links oben), dunkelrote Jacke als Farbakzent.
"""

INK = "#0b0b0e"
SKIN, SKIN_S, SKIN_D = "#e6dcd3", "#c4b3a9", "#9c8880"
HAIR, HAIR_H = "#101015", "#2e3040"
HOOD, HOOD_S, HOOD_H, HOOD_IN = "#7c1820", "#4f0f17", "#a3303a", "#1a0508"
SHIRT = "#121216"
PANTS, PANTS_S = "#1e2028", "#121319"
SHOE, SOLE = "#0d0d11", "#3a3c46"
SCAR = "#c9837f"
EYE_W, IRIS = "#cdc6c0", "#0c0a10"
SOCKET, WORN, TEAR = "#8c7672", "#5e141b", "#150407"   # v2: tiefe Augenhöhlen, abgewetzter Stoff, Risse
STRING = "#3a3a44"

COLORS = {"Haut": SKIN, "Haut-Schatten": SKIN_S, "Haare": HAIR, "Jacke": HOOD, "Jacke-Schatten": HOOD_S,
          "Jacke-Licht": HOOD_H, "Kapuzen-Innen": HOOD_IN, "Shirt": SHIRT, "Hose": PANTS, "Schuhe": SHOE,
          "Narbe": SCAR, "Iris": IRIS}

PIVOT = {"hd": (0, -600), "al": (-60, -566), "ar": (60, -566), "ll": (-22, -362), "lr": (22, -362), "bd": (0, -362)}
HAND = (60, -364)          # rechte Hand (Bildschirm rechts) – hier hängt der Gegenstand
HEIGHT = 760

GROUPS = ("e_n", "e_w", "e_c", "e_h", "e_x", "b_n", "b_u", "b_a", "b_s", "b_d",
          "m_n", "m_w", "m_o", "m_s", "m_k", "m_t", "m_g", "m_b", "sw")
# Die 8 Serien-Ausdrücke (Nutzer-Liste) + 3 technische (unsure, closed, relief) für vorhandene Szenen
EXPRS = {
    "neutral":    ("e_n", "b_n", "m_n"),           # neutral und ruhig
    "suspicious": ("e_h", "b_s", "m_k"),           # misstrauisch: Augen schmal, eine Braue hoch, Mundwinkel schief
    "focused":    ("e_h", "b_d", "m_t"),           # konzentriert: schmale Augen, Brauen tief, Lippen zusammen
    "shock":      ("e_w", "b_u", "m_o", "sw"),     # erschrocken: Augen weit, kleine Pupillen, Mund offen
    "fear":       ("e_n", "b_u", "m_w", "sw"),     # verängstigt: Brauen innen hoch, Mund angespannt offen
    "angry":      ("e_h", "b_a", "m_g"),           # wütend: Brauen innen tief, Zähne zusammen
    "determined": ("e_n", "b_d", "m_t"),           # entschlossen: fester Blick, Brauen tief und gerade
    "exhausted":  ("e_x", "b_n", "m_b", "sw"),     # erschöpft: schwere Lider, Augenringe, atmet durch den Mund
    "unsure":     ("e_n", "b_u", "m_k"),
    "closed":     ("e_c", "b_n", "m_n"),
    "relief":     ("e_c", "b_n", "m_s"),
}
EXPR_DE = {"neutral": "NEUTRAL / RUHIG", "suspicious": "MISSTRAUISCH", "focused": "KONZENTRIERT", "shock": "ERSCHROCKEN",
           "fear": "VERÄNGSTIGT", "angry": "WÜTEND", "determined": "ENTSCHLOSSEN", "exhausted": "ERSCHÖPFT"}
BLINKABLE = ("neutral", "unsure", "fear", "determined")


def _vis(expr, g):
    return "1" if g in EXPRS[expr] else "0"


# ------------------------------------------------------------------ face parts (front)
EYES = (-17, 17)
EY = -664


def _eye(ex, kind):
    if kind == "n":     # müde, halb bedeckte Iris
        return (f'<path d="M{ex-9},{EY} Q{ex},{EY-7} {ex+9},{EY} Q{ex},{EY+5} {ex-9},{EY}z" fill="{EYE_W}"/>'
                f'<circle cx="{ex}" cy="{EY-0.5}" r="5.2" fill="{IRIS}"/><circle cx="{ex-1.6}" cy="{EY-2.2}" r="1.2" fill="#d6d0e0"/>'
                f'<path d="M{ex-10},{EY} Q{ex},{EY-8} {ex+10},{EY-1} L{ex+10},{EY-8} L{ex-10},{EY-8}z" fill="{SKIN}"/>'
                f'<path d="M{ex-10},{EY} Q{ex},{EY-8} {ex+10},{EY-1}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                f'<path d="M{ex-8},{EY+7} q8,4 16,0" stroke="#7c6660" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    if kind == "w":     # weit offen
        return (f'<path d="M{ex-9},{EY} Q{ex},{EY-11} {ex+9},{EY} Q{ex},{EY+8} {ex-9},{EY}z" fill="{EYE_W}" stroke="{INK}" stroke-width="1.6"/>'
                f'<circle cx="{ex}" cy="{EY-1}" r="2.8" fill="{IRIS}"/>'
                f'<path d="M{ex-10},{EY-1} Q{ex},{EY-12} {ex+10},{EY-1}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if kind == "h":     # schmal (misstrauisch, konzentriert, wütend)
        return (f'<path d="M{ex-9},{EY+1} Q{ex},{EY-3} {ex+9},{EY+1} Q{ex},{EY+4} {ex-9},{EY+1}z" fill="{EYE_W}"/>'
                f'<circle cx="{ex}" cy="{EY+1}" r="4.4" fill="{IRIS}"/>'
                f'<path d="M{ex-10},{EY+1} Q{ex},{EY-4} {ex+10},{EY+1} L{ex+10},{EY-9} L{ex-10},{EY-9}z" fill="{SKIN}"/>'
                f'<path d="M{ex-10},{EY+1} Q{ex},{EY-4} {ex+10},{EY+1}" stroke="{INK}" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
                f'<path d="M{ex-6},{EY+5} q6,2 12,0" stroke="{SKIN_D}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    if kind == "x":     # erschöpft: Lider hängen, dunkle Ringe
        return (f'<path d="M{ex-8},{EY+2} Q{ex},{EY-1} {ex+8},{EY+2} Q{ex},{EY+5} {ex-8},{EY+2}z" fill="{EYE_W}"/>'
                f'<circle cx="{ex}" cy="{EY+2.5}" r="3.4" fill="{IRIS}"/>'
                f'<path d="M{ex-10},{EY+2} Q{ex},{EY-2} {ex+10},{EY+3} L{ex+10},{EY-9} L{ex-10},{EY-9}z" fill="{SKIN}"/>'
                f'<path d="M{ex-10},{EY+2} Q{ex},{EY-2} {ex+10},{EY+3}" stroke="{INK}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
                f'<path d="M{ex-8},{EY+7} q8,5 16,0" stroke="#7c6660" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
                f'<path d="M{ex-6},{EY+11} q6,3 12,0" stroke="{SKIN_D}" stroke-width="1.4" fill="none" stroke-linecap="round"/>')
    # c: geschlossen
    return (f'<path d="M{ex-9},{EY} Q{ex},{EY+5} {ex+9},{EY}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<path d="M{ex-6},{EY+7} q6,3 12,0" stroke="{SKIN_D}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')


BROWS = {   # (links außen, links innen) – rechte Braue gespiegelt; dy relativ zu y=-679
    "n": ((-27, -678), (-7, -680)), "u": ((-27, -678), (-7, -687)), "a": ((-27, -685), (-7, -675)),
    "d": ((-27, -680), (-7, -675)), "s": ((-27, -677), (-7, -675)),
}
BROWS_R = {"s": ((27, -689), (7, -684))}   # misstrauisch: rechte Braue (Bildschirm rechts) hochgezogen
SCAR_X = -14       # Narbe in der Braue auf Bildschirm links = seine RECHTE Braue (in der Seitenansicht nach rechts sichtbar)


def _brow(a, b, split=False):
    st = f'stroke="{INK}" stroke-width="4.4" stroke-linecap="round" fill="none"'
    if not split:
        return f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" {st}/>'
    # Braue durch die Narbe geteilt (Lücke 3 px)
    def p(x):
        k = (x - a[0]) / (b[0] - a[0])
        return x, round(a[1] + (b[1] - a[1]) * k, 1)
    g1, g2 = p(SCAR_X - 2), p(SCAR_X + 2)
    return f'<path d="M{a[0]},{a[1]} L{g1[0]},{g1[1]} M{g2[0]},{g2[1]} L{b[0]},{b[1]}" {st}/>'


def _brows(k):
    a, b = BROWS[k]
    ra, rb = BROWS_R.get(k, ((-a[0], a[1]), (-b[0], b[1])))
    return _brow(a, b, split=True) + _brow(rb, ra)


def scar():
    """kleine, ungewöhnliche Narbe: senkrechter Schnitt durch die rechte Braue mit zwei feinen Querstrichen (genäht)"""
    x = SCAR_X
    return (f'<path d="M{x-1},-690 L{x+1.5},-670" stroke="{SCAR}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M{x-3.5},-684 l5,1 M{x-2.5},-677 l5,1" stroke="{SCAR}" stroke-width="1.3" stroke-linecap="round" opacity=".9"/>')


MOUTHS = {
    "m_n": f'<path d="M-9,-620 Q0,-623 9,-619" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>',
    "m_w": f'<path d="M-9,-621 Q0,-626 9,-621 Q0,-616 -9,-621z" fill="#3a1418" stroke="{INK}" stroke-width="2"/>',
    "m_o": f'<ellipse cx="0" cy="-619" rx="5" ry="7" fill="#2a0c10" stroke="{INK}" stroke-width="2"/>',
    "m_s": f'<path d="M-8,-622 Q0,-618 8,-622" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>',
    "m_k": f'<path d="M-8,-621 Q2,-621 9,-625" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>',
    "m_t": (f'<path d="M-9,-622 H9" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<path d="M-10,-624 v4 M10,-624 v4" stroke="{SKIN_D}" stroke-width="1.4" stroke-linecap="round"/>'),
    "m_g": (f'<path d="M-9,-625 L9,-625 L8,-618 L-8,-618z" fill="#e8e2dc" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-8,-621.5 H8 M-3,-625 v7 M3,-625 v7" stroke="{INK}" stroke-width="1"/>'),
    "m_b": f'<ellipse cx="0" cy="-620" rx="4" ry="3" fill="#2a0c10" stroke="{INK}" stroke-width="1.8"/>',
}


def face(p, expr):
    g = [f'<g id="{p}fc">']
    for k in "nwhxc":
        g.append(f'<g id="{p}e_{k}" opacity="{_vis(expr, "e_" + k)}">{_eye(EYES[0], k)}{_eye(EYES[1], k)}</g>')
    for k in "nuasd":
        g.append(f'<g id="{p}b_{k}" opacity="{_vis(expr, "b_" + k)}">{_brows(k)}</g>')
    g.append(scar())
    g.append(f'<path d="M2,-672 L-1,-648 Q1,-643 6,-646" stroke="{SKIN_D}" stroke-width="2.1" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M-5,-613 q5,2 10,0" stroke="{SKIN_D}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    for k, svg in MOUTHS.items():
        g.append(f'<g id="{p}{k}" opacity="{_vis(expr, k)}">{svg}</g>')
    g.append('</g>')
    g.append(f'<path id="{p}sw" opacity="{_vis(expr, "sw")}" d="M36,-694 q-5,8 0,11 q5,-3 0,-11z" fill="#bfe6ff" stroke="{INK}" stroke-width="1.5"/>')
    return "".join(g)


# ------------------------------------------------------------------ hair + hood
def _strand(x0, y0, x1, y1, w, col=HAIR, bend=0.0, ol=1.4):
    """spitze Haarsträhne: breit an der Wurzel (x0,y0), Bauch in der Mitte, feine Spitze (x1,y1); bend biegt sie seitlich"""
    dx, dy = x1 - x0, y1 - y0
    m1 = (x0 + dx * 0.45 + bend - w * 0.9, y0 + dy * 0.45)
    m2 = (x0 + dx * 0.55 + bend + w * 0.6, y0 + dy * 0.5)
    stroke = f' stroke="{INK}" stroke-width="{ol}" stroke-linejoin="round"' if ol else ""
    return (f'<path d="M{x0 - w},{y0} C{m1[0]:.1f},{m1[1]:.1f} {x1 - bend * 0.3:.1f},{y1 - 8} {x1},{y1} '
            f'C{x1 + bend * 0.2 + 2:.1f},{y1 - 10} {m2[0]:.1f},{m2[1]:.1f} {x0 + w},{y0}z" fill="{col}"{stroke}/>')


# zerzaust: Wurzeln unter dem Kapuzenrand, unterschiedliche Längen, Winkel und Biegungen, zwei Lagen.
# Lange Strähne über seinem LINKEN Auge (Bild rechts) – die Narbe (Bild links) bleibt immer frei.
FRINGE_BACK = [(-44, -716, -52, -664, 9, -5), (-30, -724, -38, -684, 10, 3), (-10, -728, -16, -688, 11, 4), (12, -728, 20, -684, 11, -3),
               (32, -720, 44, -674, 10, 4), (46, -710, 52, -648, 7, 2)]
FRINGE = [(-36, -720, -46, -676, 8, -4), (-22, -726, -27, -690, 9, 4), (-9, -729, -2, -684, 8, -5), (2, -729, 9, -679, 9, 3),
          (13, -727, 17, -669, 8, -4), (22, -724, 27, -654, 8, 5), (32, -718, 35, -674, 8, -3), (42, -710, 48, -662, 6, 2),
          (-46, -706, -49, -652, 5, -3), (-28, -718, -21, -692, 5, 6)]


def hair_front(p):
    mass = (f'<path d="M-48,-690 C-52,-744 52,-746 48,-690 L40,-688 L30,-700 L20,-692 L8,-702 L-4,-694 L-16,-702 L-28,-694 L-38,-700z" fill="{HAIR}"/>')
    back = "".join(_strand(x0, y0, x1, y1, w, "#0a0a0f", b, ol=0) for x0, y0, x1, y1, w, b in FRINGE_BACK)
    strands = "".join(_strand(x0, y0, x1, y1, w, HAIR, b) for x0, y0, x1, y1, w, b in FRINGE)
    shine = (f'<path d="M-25,-716 q-3,7 -4,14 M4,-718 q3,8 3,15 M21,-714 q3,9 3,17" '
             f'stroke="{HAIR_H}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    return f'{mass}{back}<g id="{p}hr">{strands}{shine}</g>'


HOOD_OUT = "M-68,-672 C-74,-770 74,-770 68,-672 C66,-632 56,-600 42,-584 L-42,-584 C-56,-600 -66,-632 -68,-672z"
CAVITY = "M-54,-676 C-58,-752 58,-752 54,-676 C52,-640 44,-612 32,-596 L-32,-596 C-44,-612 -52,-640 -54,-676z"
RIM = "M-32,-596 C-44,-612 -52,-640 -54,-676 C-58,-752 58,-752 54,-676 C52,-640 44,-612 32,-596"
FACE = "M-36,-692 C-38,-662 -35,-636 -24,-618 L-9,-604 Q0,-600 9,-604 L24,-618 C35,-636 38,-662 36,-692 C34,-724 -34,-724 -36,-692z"


def head(p, expr, hood=True):
    cid, fid = f"{p}hk", f"{p}fk"
    g = []
    if hood:
        g.append(f'<clipPath id="{cid}"><path d="{HOOD_OUT}"/></clipPath><path d="{HOOD_OUT}" fill="{HOOD}"/>'
                 f'<g clip-path="url(#{cid})"><path d="M18,-780 C60,-720 70,-640 40,-570 L90,-570 L90,-780z" fill="{HOOD_S}"/></g>'
                 f'<path d="{HOOD_OUT}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="{CAVITY}" fill="{HOOD_IN}"/>')
    # Haare hinter dem Gesicht (seitlich bis unter die Schläfen)
    g.append(f'<path d="M-47,-694 L-50,-640 L-42,-652 L-44,-630 L-36,-660 L36,-660 L44,-630 L42,-652 L50,-640 L47,-694z" fill="{HAIR}" stroke="{INK}" stroke-width="1.6"/>')
    g.append(f'<clipPath id="{fid}"><path d="{FACE}"/></clipPath><path d="{FACE}" fill="{SKIN}"/>'
             f'<g clip-path="url(#{fid})"><path d="M16,-724 C32,-680 32,-630 8,-602 L44,-602 L44,-724z" fill="{SKIN_S}" opacity=".75"/>'
             f'<path d="M-44,-700 L44,-700 L44,-690 Q30,-680 20,-690 Q8,-676 -4,-688 Q-18,-678 -28,-690 Q-38,-682 -44,-688z" fill="{SKIN_S}" opacity=".55"/>'
             f'<path d="M-30,-640 q4,12 14,22" stroke="{SKIN_S}" stroke-width="3" fill="none" opacity=".8"/>'
             f'<path d="M-31,-650 Q-26,-634 -22,-622 L-29,-628z M31,-650 Q26,-634 22,-622 L29,-628z" fill="{SKIN_D}" opacity=".55"/>'
             f'<path d="M{EYES[0]-15},{EY-2} Q{EYES[0]},{EY-14} {EYES[0]+14},{EY-4} Q{EYES[0]},{EY+4} {EYES[0]-15},{EY-2}z" fill="{SOCKET}" opacity=".45"/>'
             f'<path d="M{EYES[1]+15},{EY-2} Q{EYES[1]},{EY-14} {EYES[1]-14},{EY-4} Q{EYES[1]},{EY+4} {EYES[1]+15},{EY-2}z" fill="{SOCKET}" opacity=".45"/>'
             f'<path d="M-44,-730 L44,-730 L44,-688 Q30,-694 18,-686 Q6,-694 -6,-688 Q-20,-695 -30,-687 Q-38,-692 -44,-686z" fill="{HOOD_IN}" opacity=".5"/></g>'
             f'<path d="{FACE}" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>')
    g.append(face(p, expr))
    g.append(hair_front(p))
    if hood:
        cv = f"{p}cv"
        g.append(f'<g id="{p}hood"><clipPath id="{cv}"><path d="{CAVITY}"/></clipPath>'
                 f'<path d="{RIM}" stroke="{INK}" stroke-width="16" fill="none" clip-path="url(#{cv})"/>'
                 f'<path d="{RIM}" stroke="{HOOD}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                 f'<path d="M-48,-652 C-52,-700 -46,-726 -24,-734" stroke="{HOOD_H}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".7"/>'
                 f'<path d="M50,-712 l8,-4 l-3,8 l7,0 l-9,6z" fill="{TEAR}" stroke="{INK}" stroke-width="1.6"/></g>')
    return "".join(g)


# ------------------------------------------------------------------ body
TORSO = "M-56,-590 Q-68,-580 -66,-548 L-61,-382 L61,-382 L66,-548 Q68,-580 56,-590 Q0,-600 -56,-590z"


def _leg(p, side, sx, up):
    s = 1 if sx > 0 else -1
    top = -368 + up
    knee = (top - 40) / 2
    return (f'<g id="{p}{side}">'
            f'<path d="M{sx-19},{top} L{sx+18},{top} L{sx+15},-40 L{sx-15},-40z" fill="{PANTS}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
            f'<path d="M{sx+5},{top} L{sx+17},{top} L{sx+14},-41 L{sx+4},-41z" fill="{PANTS_S}"/>'
            f'<path d="M{sx-8},{knee:.0f} q6,4 12,0" stroke="{PANTS_S}" stroke-width="2.4" fill="none"/>'
            + (f'<path d="M{sx-12},{knee - 6:.0f} L{sx+10},{knee - 10:.0f} L{sx+12},{knee + 24:.0f} L{sx-11},{knee + 26:.0f}z" fill="#282b36" opacity=".9"/>'
               f'<path d="M{sx-9},{knee + 8:.0f} l5,-3 l4,3 l5,-3 l4,3" stroke="{INK}" stroke-width="2" fill="none"/>' if sx < 0 else "")
            + f'<path d="M{sx-15},-44 l4,5 l3,-5 l4,6 l3,-6 l4,5 l3,-5" stroke="{PANTS_S}" stroke-width="2" fill="none"/>'
            f'<path d="M{sx-20},-42 L{sx+20},-42 Q{sx+20 + s*8},-10 {sx+16 + s*4},0 L{sx-16 + s*4},0 Q{sx-20 - s*2},-10 {sx-20},-42z" fill="{SHOE}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{sx-17 + s*4},-5 H{sx+17 + s*4}" stroke="{SOLE}" stroke-width="4" stroke-linecap="round"/></g>')


def _arm(p, side, sx, extra=""):
    s = 1 if sx > 0 else -1
    x = lambda d: sx + d * s
    sleeve = (f"M{x(-10)},-584 L{x(14)},-576 Q{x(21)},-522 {x(17)},-470 L{x(13)},-402 L{x(-14)},-402 "
              f"L{x(-12)},-470 Q{x(-12)},-530 {x(-10)},-584z")
    hx = x(-1)
    hand = (f'<path d="M{hx-11},-390 L{hx+11},-390 Q{hx+14},-368 {hx+6},-353 Q{hx},-347 {hx-6},-353 Q{hx-14},-368 {hx-11},-390z" '
            f'fill="{SKIN}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M{hx+s*3},-376 l{s*2},16" stroke="{SKIN_D}" stroke-width="1.4"/>')
    shade = (f'<path d="M{x(4)},-578 Q{x(12)},-520 {x(10)},-470 L{x(6)},-404 L{x(13)},-402 L{x(17)},-470 Q{x(21)},-522 {x(14)},-576z" '
             f'fill="{HOOD_S}" opacity="{0.95 if s > 0 else 0.6}"/>')
    cuff = (f'<path d="M{x(-15)},-406 L{x(14)},-406 L{x(13)},-388 L{x(8)},-383 L{x(4)},-389 L{x(-2)},-382 L{x(-7)},-389 L{x(-14)},-388z" fill="{HOOD_S}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    if s < 0:   # Riss am linken Ellbogen (Bild links), darunter ein Kratzer
        cuff += (f'<path d="M{x(-9)},-498 l4,-4 l3,4 l4,-5 l4,4" stroke="{TEAR}" stroke-width="3" fill="none" stroke-linejoin="bevel"/>'
                 f'<path d="M{x(-8)},-495 l4,-3 l3,3" stroke="{HOOD_H}" stroke-width="1.1" fill="none" opacity=".8"/>')
    return (f'<g id="{p}{side}">{hand}<path d="{sleeve}" fill="{HOOD}"/>{shade}'
            f'<path d="M{x(-11)},-478 q6,-4 12,2" stroke="{HOOD_S}" stroke-width="2.4" fill="none"/>'
            f'<path d="{sleeve}" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>{cuff}{extra}</g>')


def _torso(p):
    cid = f"{p}tc"
    strings = (f'<g id="{p}ds"><path d="M-12,-590 q-3,30 -2,62" stroke="{STRING}" stroke-width="3" fill="none" stroke-linecap="round"/>'
               f'<path d="M12,-590 q3,28 3,56" stroke="{STRING}" stroke-width="3" fill="none" stroke-linecap="round"/>'
               f'<rect x="-17" y="-530" width="6" height="10" rx="2" fill="#5a5c66"/><rect x="12" y="-536" width="6" height="10" rx="2" fill="#5a5c66"/></g>')
    return (f'<clipPath id="{cid}"><path d="{TORSO}"/></clipPath><path d="{TORSO}" fill="{HOOD}"/>'
            f'<g clip-path="url(#{cid})"><path d="M18,-600 Q52,-480 40,-370 L80,-370 L80,-600z" fill="{HOOD_S}" opacity=".9"/>'
            f'<path d="M-16,-600 L16,-600 L14,-370 L-14,-370z" fill="{SHIRT}"/>'
            f'<path d="M-15,-592 L-13,-382 M15,-592 L13,-382" stroke="{HOOD_S}" stroke-width="3"/>'
            f'<path d="M-54,-566 L-50,-400" stroke="{HOOD_H}" stroke-width="3" opacity=".6"/>'
            f'<path d="M-48,-448 Q-40,-436 -30,-430 M48,-448 Q40,-436 30,-430" stroke="{HOOD_S}" stroke-width="4" stroke-linecap="round"/>'
            f'<ellipse cx="-40" cy="-500" rx="12" ry="20" fill="{WORN}" opacity=".7"/><ellipse cx="44" cy="-420" rx="10" ry="7" fill="{WORN}" opacity=".6"/>'
            f'<path d="M-50,-428 l6,-5 l4,4 l6,-6 l5,5 l5,-4" stroke="{TEAR}" stroke-width="3.2" fill="none" stroke-linejoin="bevel"/>'
            f'<path d="M-49,-425 l6,-4 l4,4 l6,-5" stroke="{HOOD_H}" stroke-width="1.2" fill="none" opacity=".8"/></g>'
            f'<path d="{TORSO}" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linejoin="round"/>'
            f'<path d="M-62,-392 L62,-392 L61,-364 L-61,-364z" fill="{HOOD_S}" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'<path d="M-40,-364 l4,7 l4,-7 M20,-364 l3,9 l3,-9 l3,6 l2,-6" stroke="{INK}" stroke-width="2" fill="{HOOD_S}"/>'
            f'{strings}')


def _back_torso(p, op):
    cid = f"{p}bc"
    return (f'<g id="{p}bkt" opacity="{op}"><clipPath id="{cid}"><path d="{TORSO}"/></clipPath><path d="{TORSO}" fill="{HOOD}"/>'
            f'<g clip-path="url(#{cid})"><path d="M-20,-600 Q-52,-480 -40,-370 L-80,-370 L-80,-600z" fill="{HOOD_S}" opacity=".9"/>'
            f'<path d="M-40,-590 Q0,-540 40,-590" stroke="{HOOD_S}" stroke-width="4" fill="none"/>'
            f'<path d="M0,-560 V-392" stroke="{HOOD_S}" stroke-width="2.5" opacity=".7"/></g>'
            f'<path d="{TORSO}" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linejoin="round"/>'
            f'<path d="M-62,-392 L62,-392 L61,-364 L-61,-364z" fill="{HOOD_S}" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/></g>')


BACK_HOOD = "M-68,-672 C-74,-770 74,-770 68,-672 C66,-632 56,-600 44,-578 L-44,-578 C-56,-600 -66,-632 -68,-672z"


def _back_head(p, op):
    cid = f"{p}bh"
    return (f'<g id="{p}bkh" opacity="{op}"><clipPath id="{cid}"><path d="{BACK_HOOD}"/></clipPath><path d="{BACK_HOOD}" fill="{HOOD}"/>'
            f'<g clip-path="url(#{cid})"><path d="M-18,-780 C-60,-720 -70,-640 -40,-570 L-90,-570 L-90,-780z" fill="{HOOD_S}"/></g>'
            f'<path d="M0,-742 C4,-690 2,-640 0,-582" stroke="{HOOD_S}" stroke-width="3.5" fill="none"/>'
            f'<path d="M30,-734 C50,-712 56,-680 50,-640" stroke="{HOOD_H}" stroke-width="2.5" fill="none" opacity=".7"/>'
            f'<path d="{BACK_HOOD}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>')


def outcast(p, expr="neutral", sitting=False, hold="", back=False, hood=True):
    """Ganzkörper, Ursprung an den Füßen. hold: SVG in der rechten Hand (Ursprung = Hand). back=True: von hinten."""
    up = 150 if sitting else 0
    op = "1" if back else "0"
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="3" rx="78" ry="12" fill="#000" opacity=".45"/>']
    for side, sx in (("ll", -22), ("lr", 22)):
        g.append(_leg(p, side, sx, up))
    g.append(f'<g transform="translate(0,{up})"><g id="{p}bd">')
    g.append(f'<path d="M-12,-618 L12,-618 L11,-584 L-11,-584z" fill="{SKIN_S}" stroke="{INK}" stroke-width="2.6"/>')
    g.append(_torso(p))
    g.append(_back_torso(p, op))
    g.append(_arm(p, "al", -60))
    g.append(_arm(p, "ar", 60, f'<g transform="translate({HAND[0]},{HAND[1]})">{hold}</g>' if hold else ""))
    g.append(f'<g id="{p}hd"><g transform="translate(0,6)">{head(p, expr, hood)}{_back_head(p, op)}</g></g>')
    g.append('</g></g></g>')
    return "".join(g)


# ------------------------------------------------------------------ side view (Profil nach rechts) – Blätter und Schnitte
def outcast_side(p, expr="neutral"):
    """Profil, Blick nach rechts. Zeigt seine RECHTE Gesichtshälfte mit der Narbe."""
    hood = "M-46,-680 C-56,-772 52,-776 54,-690 C56,-660 48,-628 38,-604 L-28,-584 C-48,-612 -48,-652 -46,-680z"
    face_ = ("M6,-718 C28,-718 38,-704 39,-688 L41,-676 L46,-664 L40,-659 L41,-648 C40,-640 38,-632 33,-626 "
             "L35,-616 C30,-608 20,-604 10,-606 L2,-620 C-4,-650 -4,-700 6,-718z")
    eyes = {"neutral": "n", "suspicious": "h", "focused": "h", "shock": "w", "fear": "n", "angry": "h", "determined": "n",
            "exhausted": "x", "unsure": "n", "closed": "c", "relief": "c"}[expr]
    if eyes == "c":
        eye = f'<path d="M25,-664 q5,3 10,0" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    else:
        h = {"n": 5, "w": 8, "h": 3, "x": 2.6}[eyes]
        eye = (f'<path d="M26,-664 L36,-{664 + h/2:.0f} L35,-{664 - h/2:.0f}z" fill="{EYE_W}"/>'
               f'<circle cx="33" cy="-664" r="{2.6 if eyes != "w" else 1.8}" fill="{IRIS}"/>'
               f'<path d="M25,-{664 + h/2 + 1:.0f} Q31,-{664 + h:.0f} 37,-{664 + h/2:.0f}" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    by = {"n": -679, "u": -684, "a": -675, "d": -676, "s": -675}[EXPRS[expr][1][-1]]
    brow = (f'<path d="M22,{by + 1} L28,{by} M31,{by} L38,{by + 2}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M29,{by - 10} L30.5,{by + 9}" stroke="{SCAR}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M27,{by - 5} l4,1 M27.5,{by + 2} l4,1" stroke="{SCAR}" stroke-width="1.2"/>')
    mouth = {"m_o": f'<path d="M33,-630 L38,-628 L37,-622 L33,-623z" fill="#2a0c10"/>',
             "m_g": f'<path d="M33,-629 L38,-629 L38,-624 L33,-624z" fill="#e8e2dc" stroke="{INK}" stroke-width="1.2"/>',
             "m_w": f'<path d="M33,-629 L38,-628 L37,-624 L33,-625z" fill="#3a1418"/>',
             "m_b": f'<path d="M34,-628 L38,-628 L38,-625 L34,-625z" fill="#2a0c10"/>'}.get(EXPRS[expr][2],
             f'<path d="M30,-627 L38,-627" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
    strands = "".join(_strand(x0, y0, x1, y1, w) for x0, y0, x1, y1, w in
                      [(-4, -720, 6, -690, 9), (8, -722, 22, -686, 9), (18, -720, 34, -676, 8), (26, -714, 44, -662, 6), (-10, -706, -8, -656, 8)])
    fid = f"{p}sf"
    body = (f'<path d="M-30,-586 Q-38,-560 -40,-520 L-36,-382 L30,-382 L34,-520 Q36,-566 26,-588z" fill="{HOOD}" stroke="{INK}" stroke-width="3.6" stroke-linejoin="round"/>'
            f'<path d="M26,-588 Q36,-566 34,-520 L30,-382 L22,-382 L24,-560z" fill="{SHIRT}"/>'
            f'<path d="M-34,-560 Q-40,-480 -34,-390 L-24,-390 Q-30,-480 -24,-560z" fill="{HOOD_S}" opacity=".8"/>'
            f'<path d="M-38,-392 L32,-392 L31,-364 L-37,-364z" fill="{HOOD_S}" stroke="{INK}" stroke-width="3.2"/>'
            f'<path d="M24,-588 q4,30 2,64" stroke="{STRING}" stroke-width="3" fill="none"/>')
    legs = "".join(
        f'<path d="M{x-17},-368 L{x+17},-368 L{x+14},-40 L{x-14},-40z" fill="{c}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
        f'<path d="M{x-16},-42 L{x+14},-42 Q{x+34},-30 {x+36},-6 L{x+36},0 L{x-16},0z" fill="{SHOE}" stroke="{INK}" stroke-width="3"/>'
        f'<path d="M{x-14},-5 H{x+34}" stroke="{SOLE}" stroke-width="4" stroke-linecap="round"/>'
        for x, c in ((-10, PANTS_S), (4, PANTS)))
    arm = (f'<path d="M-14,-582 L12,-578 Q18,-520 16,-470 L18,-402 L-6,-402 L-8,-470 Q-12,-530 -14,-582z" fill="{HOOD}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
           f'<path d="M4,-578 Q12,-520 10,-470 L12,-404 L18,-402 L16,-470 Q18,-520 12,-578z" fill="{HOOD_S}" opacity=".7"/>'
           f'<path d="M-8,-406 L19,-406 L19,-388 L-7,-388z" fill="{HOOD_S}" stroke="{INK}" stroke-width="2.6"/>'
           f'<path d="M-4,-390 L16,-390 Q20,-366 12,-352 Q4,-348 0,-356 Q-6,-372 -4,-390z" fill="{SKIN}" stroke="{INK}" stroke-width="2.6"/>')
    return (f'<g id="{p}"><ellipse cx="0" cy="3" rx="70" ry="11" fill="#000" opacity=".45"/>{legs}'
            f'<path d="M8,-612 L22,-612 L22,-584 L4,-584z" fill="{SKIN_S}" stroke="{INK}" stroke-width="2.4"/>{body}'
            f'<path d="{hood}" fill="{HOOD}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-40,-690 C-46,-740 -10,-764 30,-750 C-10,-740 -30,-700 -26,-640 C-28,-620 -20,-600 -10,-590 L-28,-586 C-46,-612 -46,-652 -40,-690z" fill="{HOOD_S}"/>'
            f'<path d="M-2,-724 C-10,-690 -10,-640 4,-604 L-6,-600 C-20,-640 -20,-700 -12,-728z" fill="{HOOD_IN}"/>'
            f'<path d="M-6,-722 L-10,-650 L2,-660 L4,-700z" fill="{HAIR}"/>'
            f'<clipPath id="{fid}"><path d="{face_}"/></clipPath><path d="{face_}" fill="{SKIN}"/>'
            f'<g clip-path="url(#{fid})"><path d="M0,-720 C10,-680 12,-640 4,-600 L-10,-600 L-10,-720z" fill="{SKIN_S}" opacity=".8"/>'
            f'<ellipse cx="20" cy="-694" rx="30" ry="9" fill="{SKIN_S}" opacity=".7"/></g>'
            f'<path d="{face_}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'{eye}{brow}{mouth}{strands}'
            f'<path d="M-4,-730 C-14,-690 -14,-640 2,-602" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M-4,-730 C-14,-690 -14,-640 2,-602" stroke="{HOOD}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'{arm}</g>')


def sleeve_from_bottom(x, y, s=1.0, ang=0, hid="hn", clip_id="slc"):
    """sein Arm von unten ins Bild (POV): dunkelroter Ärmel mit Bündchen, blasse Hand."""
    return (f'<g id="{hid}"><g transform="translate({x},{y}) rotate({ang}) scale({s})">'
            f'<path d="M-50,110 L-46,-60 Q-44,-96 -20,-104 Q12,-112 36,-92 Q50,-62 50,-6 L52,110z" fill="{SKIN}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M10,-100 Q30,-70 34,-30 M-20,-96 Q-10,-70 -8,-40" stroke="{SKIN_S}" stroke-width="7" fill="none"/>'
            f'<clipPath id="{clip_id}"><path d="M-78,110 L78,110 L92,1200 L-92,1200z"/></clipPath>'
            f'<path d="M-78,110 L78,110 L92,1200 L-92,1200z" fill="{HOOD}"/>'
            f'<g clip-path="url(#{clip_id})"><path d="M20,110 L92,110 L100,1200 L40,1200z" fill="{HOOD_S}"/>'
            f'<path d="M-60,300 Q-40,330 -10,320" stroke="{HOOD_S}" stroke-width="10" fill="none"/></g>'
            f'<path d="M-78,110 L78,110 L92,1200 L-92,1200z" fill="none" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-84" y="70" width="168" height="56" rx="12" fill="{HOOD_S}" stroke="{INK}" stroke-width="8"/></g></g>')
