"""THE OUTCAST v3 (18.12.2026): minimalistischer 2D-Cartoon-Stil.
Ersetzt die halbrealistische v2-Zeichnung vollständig. Die Rolle in der Serie bleibt gleich.

Designphilosophie (Vorgabe des Nutzers): einfaches Aussehen, starke Ausdruckskraft. Die Figur bleibt schlicht,
damit Monster, Umgebung und Handlung im Mittelpunkt stehen.
- Kopf: nahezu kreisrund, blassgrau (#d8d7dc), dicke gleichmäßige schwarze Kontur.
- Gesicht: zwei schwarze ovale Augen mit kleinem weißem Glanzpunkt, kleiner Mund, kurze dicke Brauen.
  Keine Nase, keine realistische Anatomie.
- Kapuze: dunkelrote/weinrote Kapuze (#7c1820) rahmt den Kopf. Das Gesicht bleibt ganz sichtbar.
  Eigenes Erkennungszeichen:
  - kleine Spitze hinten oben an der Kapuze
  - Kerbe im linken Kapuzenrand
  - zwei ungleich lange Kordeln
- Körper: kleiner kompakter Kapuzenpulli mit dezenter Abnutzung, rote Ärmel bis zum Ellbogen, dünne schwarze
  Unterarme und Beine, schwarze Kugelhände, schlichte schwarze Schuhe.
- Stil: saubere schwarze Konturen (LW), flache Farbflächen, eine Schattenfläche pro Teil (Licht von links oben).

Zentrale Definition: Diese Datei ist die EINZIGE Zeichnung der Figur. Jede Szene ruft outcast() bzw. outcast_side()
über kit.hero_at() auf. Kanon-Text: lastnight/universe.py (HERO), Test: lastnight/test_hero.py,
Design-Bogen: outcast_sheet.py.

Rig (gleiche Ids wie bisher, daher in allen Szenen austauschbar):
  {p} Bewegung, {p}bd Körper, {p}hd Kopf, {p}fc Gesicht (verschiebt sich beim Blick zur Seite), {p}ey Augen (Blicksprünge)
  {p}al/{p}ar Arme, {p}ll/{p}lr Beine, Ausdrucks-Gruppen: GROUPS / EXPRS
  Zweitbewegung: {p}hr Stirnfransen, {p}hood Kapuzenrand, {p}ds Kordeln
  Rückansicht im selben Rig: {p}bkh (Kopf) + {p}bkt (Rumpf); Deckkraft 0 = vorn, 1 = von hinten
Ursprung an den Füßen, Höhe 760.
"""

INK = "#0b0b0e"
LW = 6                      # einheitliche Konturstärke
SKIN, SKIN_S = "#d8d7dc", "#bdbbc4"
HOOD, HOOD_S, HOOD_H, HOOD_IN = "#7c1820", "#55111a", "#a1323d", "#24080d"
LIMB = "#0d0d10"
WORN = "#651620"
MOUTH_IN = "#2a0e12"
HILITE = "#ffffff"
HAIR = "#141419"            # nur die drei kurzen Stirnfransen unter dem Kapuzenrand

COLORS = {"Gesicht": SKIN, "Gesicht-Schatten": SKIN_S, "Kapuze/Pulli": HOOD, "Pulli-Schatten": HOOD_S,
          "Pulli-Licht": HOOD_H, "Kapuze innen": HOOD_IN, "Arme/Beine/Hände": LIMB, "Kontur": INK}

HEIGHT = 760
HC = (0, -598)              # Kopfmitte
FR = 98                     # Gesichtsradius
PIVOT = {"hd": (0, -488), "al": (-54, -470), "ar": (54, -470), "ll": (-20, -298), "lr": (20, -298), "bd": (0, -298)}
HAND = (78, -322)           # rechte Hand (Bildschirm rechts): hier hängt der Gegenstand

# Ausdrucks-Gruppen: Augen e_*, Brauen b_*, Münder m_*, Schweißtropfen sw
EYE_KINDS = "nbwpshxcrk"
BROW_KINDS = "nuHdaxs"
MOUTH_KINDS = "nkwortsbg"
GROUPS = tuple([f"e_{k}" for k in EYE_KINDS] + [f"b_{k}" for k in BROW_KINDS] + [f"m_{k}" for k in MOUTH_KINDS] + ["sw"])

# Die 8 Pflicht-Ausdrücke des Nutzers + technische/ältere Namen, die vorhandene Szenen benutzen
EXPRS = {
    "neutral":    ("e_n", "b_n", "m_n"),           # entspannt, natürlicher Blick, kleiner neutraler Mund
    "unsure":     ("e_b", "b_u", "m_k"),           # Brauen innen leicht hoch, Augen etwas größer, unsicherer Wellenmund
    "fear":       ("e_w", "b_u", "m_w", "sw"),     # Augen deutlich offen, Brauen hoch, Mund leicht offen, angespannt
    "panic":      ("e_p", "b_H", "m_o", "sw"),     # weit aufgerissen (Weiß um kleine Pupillen), Mund weit offen
    "surprise":   ("e_s", "b_H", "m_r"),           # plötzlich runde Augen, kleiner runder Mund, Brauen kurz hoch
    "exhausted":  ("e_x", "b_x", "m_b"),           # halb geschlossene Lider, gesenkte Brauen, müder Mund
    "relief":     ("e_r", "b_n", "m_s"),           # entspannte geschlossene Augen, leichtes Lächeln
    "determined": ("e_h", "b_d", "m_t"),           # Brauen zusammengezogen, konzentrierter Blick, Mund geschlossen
    # technisch / ältere Szenen
    "suspicious": ("e_k", "b_s", "m_n"),           # ein Auge schmal, eine Braue hoch
    "focused":    ("e_h", "b_n", "m_t"),
    "shock":      ("e_s", "b_H", "m_o", "sw"),
    "angry":      ("e_h", "b_a", "m_g"),
    "closed":     ("e_c", "b_n", "m_n"),           # Blinzeln
}
EXPR_DE = {"neutral": "NEUTRAL", "unsure": "UNSICHER", "fear": "ÄNGSTLICH", "panic": "PANISCH",
           "surprise": "ÜBERRASCHT", "exhausted": "ERSCHÖPFT", "relief": "ERLEICHTERT", "determined": "ENTSCHLOSSEN"}
BLINKABLE = ("neutral", "unsure", "fear", "determined", "focused", "exhausted", "suspicious", "angry")


def _vis(expr, g):
    return "1" if g in EXPRS[expr] else "0"


def eye_group(expr):
    return next(g for g in EXPRS[expr] if g.startswith("e_"))


# ------------------------------------------------------------------ Gesicht
EX = 32          # Augen bei x = ±32
EY = -604
BY = -640        # Brauen
MY = -553        # Mund


def _oval(ex, rx, ry, hl=3.6):
    return (f'<ellipse cx="{ex}" cy="{EY}" rx="{rx}" ry="{ry}" fill="{INK}"/>'
            f'<circle cx="{ex - rx * 0.32:.1f}" cy="{EY - ry * 0.42:.1f}" r="{hl}" fill="{HILITE}"/>')


def _lid(ex, inner_drop, cover):
    """Lid in Hautfarbe über dem oberen Teil des Auges; inner_drop > 0 senkt die Innenseite (entschlossen/wütend)"""
    s = 1 if ex < 0 else -1          # Innenseite zeigt zur Gesichtsmitte
    xo, xi = ex - 15 * s, ex + 15 * s
    yo, yi = EY - cover, EY - cover + inner_drop
    return (f'<path d="M{xo},{EY - 24} L{xi},{EY - 24} L{xi},{yi} L{xo},{yo}z" fill="{SKIN}"/>'
            f'<path d="M{xo + 2 * s},{yo} L{xi - 2 * s},{yi}" stroke="{INK}" stroke-width="{LW - 1}" stroke-linecap="round"/>')


def _eye(ex, kind):
    if kind == "n":
        return _oval(ex, 10, 15)
    if kind == "b":
        return _oval(ex, 11.5, 17.5, 4)
    if kind == "w":
        return _oval(ex, 13, 20.5, 3.6) + f'<path d="M{ex - 10},{EY + 26} q10,3 20,0" stroke="{SKIN_S}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if kind == "p":
        return (f'<circle cx="{ex}" cy="{EY}" r="19" fill="{HILITE}" stroke="{INK}" stroke-width="{LW - 1}"/>'
                f'<circle cx="{ex}" cy="{EY + 1}" r="5.5" fill="{INK}"/>')
    if kind == "s":
        return (f'<circle cx="{ex}" cy="{EY - 2}" r="14.5" fill="{INK}"/>'
                f'<circle cx="{ex - 4.5}" cy="{EY - 8}" r="4.6" fill="{HILITE}"/>')
    if kind == "h":
        return _oval(ex, 10, 15) + _lid(ex, 7, 7)
    if kind == "x":
        return (_oval(ex, 10, 14, 2.6) + _lid(ex, -2, 1)
                + f'<path d="M{ex - 9},{EY + 21} q9,4 18,0" stroke="{SKIN_S}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if kind == "c":      # geschlossen (Blinzeln)
        return f'<path d="M{ex - 11},{EY + 2} Q{ex},{EY + 6} {ex + 11},{EY + 2}" stroke="{INK}" stroke-width="{LW - 0.5}" fill="none" stroke-linecap="round"/>'
    if kind == "r":      # entspannt geschlossen (Erleichterung)
        return f'<path d="M{ex - 11},{EY + 3} Q{ex},{EY - 7} {ex + 11},{EY + 3}" stroke="{INK}" stroke-width="{LW - 0.5}" fill="none" stroke-linecap="round"/>'
    # k: misstrauisch – Auge Bildschirm links schmal, rechts normal
    return _oval(ex, 10, 15) + (_lid(ex, 1, 4) if ex < 0 else "")


def _brow_pair(outer, inner, arch=0, right=None):
    """outer/inner = y der linken Braue (Bildschirm links); die rechte wird gespiegelt, außer right=(outer, inner)"""
    def one(ex, o, i):
        s = 1 if ex < 0 else -1
        xo, xi = ex - 13 * s, ex + 13 * s
        if arch:
            return f'<path d="M{xo},{o} Q{ex},{min(o, i) - arch} {xi},{i}" stroke="{INK}" stroke-width="{LW + 0.5}" fill="none" stroke-linecap="round"/>'
        return f'<path d="M{xo},{o} L{xi},{i}" stroke="{INK}" stroke-width="{LW + 0.5}" stroke-linecap="round"/>'
    ro, ri = right or (outer, inner)
    return one(-EX, outer, inner) + one(EX, ro, ri)


BROWS = {
    "n": lambda: _brow_pair(BY, BY - 1),
    "u": lambda: _brow_pair(BY + 1, BY - 9),                  # innen hoch: besorgt
    "H": lambda: _brow_pair(BY - 12, BY - 12, arch=8),        # beide hoch, gewölbt
    "d": lambda: _brow_pair(BY - 6, BY + 5),                  # innen tief: entschlossen
    "a": lambda: _brow_pair(BY - 10, BY + 9),                 # stark innen tief: wütend
    "x": lambda: _brow_pair(BY + 7, BY + 3),                  # gesenkt, müde
    "s": lambda: _brow_pair(BY + 4, BY + 5, right=(BY - 11, BY - 7)),   # eine Braue hoch
}

MOUTHS = {
    "n": f'<path d="M-8,{MY} Q0,{MY + 2} 8,{MY - 1}" stroke="{INK}" stroke-width="{LW - 1}" fill="none" stroke-linecap="round"/>',
    "k": f'<path d="M-10,{MY} Q-5,{MY - 4} 0,{MY} Q5,{MY + 4} 10,{MY}" stroke="{INK}" stroke-width="{LW - 1}" fill="none" stroke-linecap="round"/>',
    "w": f'<path d="M-9,{MY + 1} Q0,{MY - 7} 9,{MY + 1} Q0,{MY + 7} -9,{MY + 1}z" fill="{MOUTH_IN}" stroke="{INK}" stroke-width="{LW - 2}" stroke-linejoin="round"/>',
    "o": f'<ellipse cx="0" cy="{MY + 3}" rx="12" ry="16" fill="{MOUTH_IN}" stroke="{INK}" stroke-width="{LW - 1}"/>',
    "r": f'<circle cx="0" cy="{MY + 1}" r="6.5" fill="{MOUTH_IN}" stroke="{INK}" stroke-width="{LW - 1.5}"/>',
    "t": f'<path d="M-10,{MY} H10" stroke="{INK}" stroke-width="{LW}" stroke-linecap="round"/>',
    "s": f'<path d="M-11,{MY - 3} Q0,{MY + 7} 11,{MY - 3}" stroke="{INK}" stroke-width="{LW - 1}" fill="none" stroke-linecap="round"/>',
    "b": f'<ellipse cx="2" cy="{MY + 2}" rx="7" ry="4.5" fill="{MOUTH_IN}" stroke="{INK}" stroke-width="{LW - 2}" transform="rotate(-6 2 {MY + 2})"/>',
    "g": f'<path d="M-10,{MY + 4} Q0,{MY - 5} 10,{MY + 4}" stroke="{INK}" stroke-width="{LW - 1}" fill="none" stroke-linecap="round"/>',
}


def face(p, expr, shift=0.0):
    g = [f'<g id="{p}fc"><g transform="translate({shift:.1f},0)"><g id="{p}ey">']
    for k in EYE_KINDS:
        g.append(f'<g id="{p}e_{k}" opacity="{_vis(expr, "e_" + k)}">{_eye(-EX, k)}{_eye(EX, k)}</g>')
    g.append('</g>')
    for k in BROW_KINDS:
        g.append(f'<g id="{p}b_{k}" opacity="{_vis(expr, "b_" + k)}">{BROWS[k]()}</g>')
    for k in MOUTH_KINDS:
        g.append(f'<g id="{p}m_{k}" opacity="{_vis(expr, "m_" + k)}">{MOUTHS[k]}</g>')
    g.append('</g></g>')
    return "".join(g)


# ------------------------------------------------------------------ Kopf + Kapuze
HOOD_OUT = ("M-118,-566 C-136,-690 -70,-752 -2,-754 L12,-764 L22,-750 C86,-742 140,-690 120,-566 "
            "C112,-524 86,-496 50,-484 L-50,-484 C-86,-496 -112,-524 -118,-566z")
BACK_HOOD = ("M-118,-566 C-136,-690 -70,-752 -2,-754 L12,-764 L22,-750 C86,-742 140,-690 120,-566 "
             "C114,-520 90,-490 54,-478 L-54,-478 C-90,-490 -114,-520 -118,-566z")


def head(p, expr, hood=True, turn=0.0):
    cx, cy = HC[0] + 14 * turn, HC[1]
    fid = f"{p}fk"
    g = []
    if hood:
        cid = f"{p}hk"
        g.append(f'<clipPath id="{cid}"><path d="{HOOD_OUT}"/></clipPath><path d="{HOOD_OUT}" fill="{HOOD}"/>'
                 f'<g clip-path="url(#{cid})"><path d="M40,-770 C120,-700 130,-600 92,-470 L160,-470 L160,-770z" fill="{HOOD_S}"/></g>'
                 f'<path d="{HOOD_OUT}" fill="none" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="{FR + 9}" fill="{HOOD_IN}"/>')
    g.append(f'<clipPath id="{fid}"><circle cx="{cx}" cy="{cy}" r="{FR}"/></clipPath>'
             f'<circle cx="{cx}" cy="{cy}" r="{FR}" fill="{SKIN}"/>'
             f'<g clip-path="url(#{fid})">'
             f'<path d="M{cx + 40},{cy - 110} C{cx + 92},{cy - 50} {cx + 92},{cy + 50} {cx + 30},{cy + 104} L{cx + 120},{cy + 120} L{cx + 120},{cy - 120}z" fill="{SKIN_S}"/>'
             f'<path d="M{cx - 110},{cy - 112} L{cx + 110},{cy - 112} L{cx + 110},{cy - 70} Q{cx},{cy - 52} {cx - 110},{cy - 72}z" fill="{HOOD_IN}" opacity=".14"/>'
             f'{face(p, expr, 22 * turn)}</g>'
             f'<circle cx="{cx}" cy="{cy}" r="{FR}" fill="none" stroke="{INK}" stroke-width="{LW}"/>')
    # drei kurze Stirnfransen unter dem Kapuzenrand (Zweitbewegung {p}hr)
    g.append(f'<g id="{p}hr"><path d="M{cx - 34},{cy - 96} L{cx - 22},{cy - 72} L{cx - 14},{cy - 97} L{cx - 2},{cy - 76} L{cx + 8},{cy - 98} L{cx + 22},{cy - 80} L{cx + 30},{cy - 97}z" '
             f'fill="{HAIR}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/></g>')
    if hood:
        rim = (f"M{cx - 98},{cy + 22} C{cx - 112},{cy - 60} {cx - 60},{cy - 112} {cx},{cy - 112} "
               f"C{cx + 60},{cy - 112} {cx + 112},{cy - 60} {cx + 98},{cy + 22}")
        g.append(f'<g id="{p}hood">'
                 f'<path d="{rim}" stroke="{INK}" stroke-width="{LW + 12}" fill="none" stroke-linecap="round"/>'
                 f'<path d="{rim}" stroke="{HOOD}" stroke-width="{LW + 2}" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{cx - 84},{cy - 70} C{cx - 60},{cy - 102} {cx - 30},{cy - 110} {cx - 4},{cy - 110}" stroke="{HOOD_H}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                 # Kerbe im linken Kapuzenrand (Erkennungszeichen, dezente Abnutzung)
                 f'<path d="M{cx - 106},{cy - 30} l-9,4 l9,5" stroke="{INK}" stroke-width="3" fill="{HOOD_IN}" stroke-linejoin="round"/></g>')
    g.append(f'<path id="{p}sw" opacity="{_vis(expr, "sw")}" d="M{cx + 78},{cy - 70} q-8,13 0,18 q8,-5 0,-18z" fill="#bfe6ff" stroke="{INK}" stroke-width="3"/>')
    return "".join(g)


def _back_head(p, op):
    cid = f"{p}bh"
    return (f'<g id="{p}bkh" opacity="{op}"><clipPath id="{cid}"><path d="{BACK_HOOD}"/></clipPath><path d="{BACK_HOOD}" fill="{HOOD}"/>'
            f'<g clip-path="url(#{cid})"><path d="M-40,-770 C-120,-700 -130,-600 -92,-470 L-160,-470 L-160,-770z" fill="{HOOD_S}"/></g>'
            f'<path d="M6,-756 C14,-690 10,-560 2,-482" stroke="{HOOD_S}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<path d="M60,-726 C96,-700 116,-650 112,-600" stroke="{HOOD_H}" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<path d="{BACK_HOOD}" fill="none" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/></g>')


# ------------------------------------------------------------------ Körper
TORSO = ("M-52,-490 Q-68,-486 -70,-460 L-66,-306 Q-66,-290 -52,-290 L52,-290 Q66,-290 66,-306 "
         "L70,-460 Q68,-486 52,-490 Q0,-498 -52,-490z")


def _shoe(sx, s):
    """schwarzer Schuh, Spitze nach außen (s = +1 rechts, -1 links)"""
    toe = sx + 30 * s
    heel = sx - 14 * s
    return (f'<path d="M{sx - 12 * s},-24 Q{sx - 14 * s},-32 {sx - 4 * s},-32 L{sx + 8 * s},-32 Q{sx + 28 * s},-28 {toe},-6 '
            f'L{toe},0 L{heel},0 Q{heel - 2 * s},-12 {sx - 12 * s},-24z" fill="{LIMB}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M{heel + 2 * s},-4 H{toe - 4 * s}" stroke="#2c2d36" stroke-width="3" stroke-linecap="round"/>')


def _leg(p, side, sx, rot=0):
    s = 1 if sx > 0 else -1
    tr = f' transform="rotate({rot} {sx} -298)"' if rot else ""
    return (f'<g id="{p}{side}"><g{tr}>'
            f'<path d="M{sx},-300 L{sx},-24" stroke="{LIMB}" stroke-width="13" stroke-linecap="round"/>'
            f'{_shoe(sx, s)}</g></g>')


def _arm(p, side, sx, extra="", rot=0):
    s = 1 if sx > 0 else -1
    x = lambda d: sx + d * s
    px, py = PIVOT[side]
    tr = f' transform="rotate({rot} {px} {py})"' if rot else ""
    sleeve = f"M{x(-12)},-484 Q{x(10)},-492 {x(16)},-474 L{x(22)},-398 Q{x(12)},-388 {x(-2)},-396 L{x(-12)},-470z"
    worn = (f'<ellipse cx="{x(6)}" cy="-440" rx="6" ry="10" fill="{WORN}"/>' if s < 0 else "")
    fray = f'<path d="M{x(-2)},-396 l{4 * s},6 l{4 * s},-5 l{4 * s},6 l{4 * s},-6 l{3 * s},4" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linejoin="round"/>'
    return (f'<g id="{p}{side}"><g{tr}>'
            f'<path d="M{x(10)},-396 L{HAND[0] * s},{HAND[1] - 12}" stroke="{LIMB}" stroke-width="11" stroke-linecap="round"/>'
            f'<circle cx="{HAND[0] * s}" cy="{HAND[1]}" r="13" fill="{LIMB}"/>'
            f'<path d="{sleeve}" fill="{HOOD}"/>'
            f'<path d="M{x(6)},-486 Q{x(14)},-480 {x(18)},-470 L{x(22)},-398 Q{x(16)},-392 {x(10)},-393z" fill="{HOOD_S}" opacity="{0.9 if s > 0 else 0.55}"/>'
            f'{worn}<path d="{sleeve}" fill="none" stroke="{INK}" stroke-width="{LW - 1}" stroke-linejoin="round"/>{fray}{extra}</g></g>')


def _torso(p, turn=0.0):
    cid = f"{p}tc"
    dx = 10 * turn
    strings = (f'<g id="{p}ds"><path d="M{-14 + dx},-486 q-3,26 -2,50" stroke="#c9c6cc" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
               f'<path d="M{14 + dx},-486 q3,36 2,74" stroke="#c9c6cc" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
               f'<circle cx="{-16 + dx}" cy="-434" r="3.5" fill="#c9c6cc"/><circle cx="{16 + dx}" cy="-410" r="3.5" fill="#c9c6cc"/></g>')
    return (f'<clipPath id="{cid}"><path d="{TORSO}"/></clipPath><path d="{TORSO}" fill="{HOOD}"/>'
            f'<g clip-path="url(#{cid})"><path d="M26,-500 Q62,-420 46,-280 L90,-280 L90,-500z" fill="{HOOD_S}"/>'
            f'<path d="M{-40 + dx},-372 L{40 + dx},-372 L{46 + dx},-318 L{-46 + dx},-318z" fill="{HOOD_S}" opacity=".55"/>'
            f'<path d="M{-46 + dx},-318 L{-40 + dx},-372 L{40 + dx},-372 L{46 + dx},-318" stroke="{INK}" stroke-width="3" fill="none" stroke-linejoin="round"/>'
            f'<ellipse cx="-44" cy="-430" rx="10" ry="14" fill="{WORN}" opacity=".8"/>'
            f'<path d="M30,-324 l5,-6 l4,5 l5,-6" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linejoin="bevel"/></g>'
            f'<path d="{TORSO}" fill="none" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
            f'<path d="M-66,-312 L66,-312" stroke="{INK}" stroke-width="3"/>'
            f'{strings}')


def _back_torso(p, op):
    cid = f"{p}bc"
    return (f'<g id="{p}bkt" opacity="{op}"><clipPath id="{cid}"><path d="{TORSO}"/></clipPath><path d="{TORSO}" fill="{HOOD}"/>'
            f'<g clip-path="url(#{cid})"><path d="M-26,-500 Q-62,-420 -46,-280 L-90,-280 L-90,-500z" fill="{HOOD_S}"/>'
            f'<path d="M-36,-488 Q0,-456 36,-488" stroke="{HOOD_S}" stroke-width="5" fill="none"/></g>'
            f'<path d="{TORSO}" fill="none" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
            f'<path d="M-66,-312 L66,-312" stroke="{INK}" stroke-width="3"/></g>')


def outcast(p, expr="neutral", sitting=False, hold="", back=False, hood=True, turn=0.0, pose=None):
    """Ganzkörper, Ursprung an den Füßen.
    hold: SVG in der rechten Hand (Ursprung = Hand). back=True: von hinten. turn 0..1: Drei-Viertel-Ansicht nach rechts.
    pose: feste Winkel für Design-Blätter, z. B. {"ll": 18, "lr": -18, "al": -20, "ar": 20, "bd": 6, "hd": -8}."""
    pose = pose or {}
    k = 1 - 0.36 * pose.get("crouch", 0)          # Ducken: nur die Beine knicken ein, Kopf/Körper bleiben unverzerrt
    up = (120 if sitting else 0) + round(298 * (1 - k))
    op = "1" if back else "0"
    sx = 1 - 0.14 * turn
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="3" rx="70" ry="11" fill="#000" opacity=".45"/>']
    for side, lx in (("ll", -20), ("lr", 20)):
        leg = _leg(p, side, lx, pose.get(side, 0))
        g.append(f'<g transform="scale(1,{k:.3f})">{leg}</g>' if k < 1 else leg)
    bdr = pose.get("bd", 0)
    g.append(f'<g transform="translate(0,{up})"><g id="{p}bd"><g transform="rotate({bdr} 0 -298) scale({sx:.3f},1)">')
    g.append(_torso(p, turn))
    g.append(_back_torso(p, op))
    g.append(_arm(p, "al", -54, rot=pose.get("al", 0)))
    g.append(_arm(p, "ar", 54, f'<g transform="translate({HAND[0]},{HAND[1]})">{hold}</g>' if hold else "", rot=pose.get("ar", 0)))
    hdr = pose.get("hd", 0)
    g.append(f'<g id="{p}hd"><g transform="rotate({hdr} {PIVOT["hd"][0]} {PIVOT["hd"][1]}) scale({1 / sx:.3f},1)">{head(p, expr, hood, turn)}{_back_head(p, op)}</g></g>')
    g.append('</g></g></g></g>')
    return "".join(g)


def outcast_side(p, expr="neutral"):
    """Profil, Blick nach rechts (für Design-Blatt und Schnitte)."""
    eye = {"e_n": (8, 14), "e_b": (9, 16), "e_w": (11, 19), "e_s": (12, 13), "e_h": (8, 14), "e_x": (8, 12), "e_k": (8, 14)}
    eg = eye_group(expr)
    ex, ey = 66, EY
    if eg == "e_p":
        e = (f'<circle cx="{ex}" cy="{ey}" r="15" fill="{HILITE}" stroke="{INK}" stroke-width="{LW - 1}"/>'
             f'<circle cx="{ex + 4}" cy="{ey}" r="4.5" fill="{INK}"/>')
    elif eg in ("e_c", "e_r"):
        e = (f'<path d="M{ex - 9},{ey + 2} Q{ex},{ey + (6 if eg == "e_c" else -6)} {ex + 9},{ey + 2}" '
             f'stroke="{INK}" stroke-width="{LW - 0.5}" fill="none" stroke-linecap="round"/>')
    else:
        rx, ry = eye[eg]
        e = (f'<ellipse cx="{ex}" cy="{ey}" rx="{rx}" ry="{ry}" fill="{INK}"/>'
             f'<circle cx="{ex - 2}" cy="{ey - ry * 0.45:.1f}" r="3.2" fill="{HILITE}"/>')
        if eg in ("e_h", "e_x", "e_k"):
            cut = {"e_h": 7, "e_x": 13, "e_k": 5}[eg]
            e += (f'<path d="M{ex - 13},{ey - ry - 2} L{ex + 13},{ey - ry - 2} L{ex + 13},{ey - ry + cut} L{ex - 13},{ey - ry + cut}z" fill="{SKIN}"/>'
                  f'<path d="M{ex - 12},{ey - ry + cut} L{ex + 12},{ey - ry + cut}" stroke="{INK}" stroke-width="{LW - 1}" stroke-linecap="round"/>')
    bg = next(g for g in EXPRS[expr] if g.startswith("b_"))[-1]
    by = {"n": BY, "u": BY - 6, "H": BY - 14, "d": BY + 4, "a": BY + 6, "x": BY + 6, "s": BY - 8}[bg]
    brow = f'<path d="M{ex - 12},{by} L{ex + 12},{by + (4 if bg in "da" else 0)}" stroke="{INK}" stroke-width="{LW + 0.5}" stroke-linecap="round"/>'
    mg = next(g for g in EXPRS[expr] if g.startswith("m_"))[-1]
    mouth = {"o": f'<ellipse cx="80" cy="{MY + 3}" rx="7" ry="13" fill="{MOUTH_IN}" stroke="{INK}" stroke-width="{LW - 2}"/>',
             "w": f'<path d="M74,{MY} L88,{MY - 3} L86,{MY + 5}z" fill="{MOUTH_IN}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
             "r": f'<circle cx="84" cy="{MY + 1}" r="5.5" fill="{MOUTH_IN}" stroke="{INK}" stroke-width="3.5"/>',
             "s": f'<path d="M72,{MY - 2} Q82,{MY + 5} 90,{MY - 4}" stroke="{INK}" stroke-width="{LW - 1}" fill="none" stroke-linecap="round"/>'}.get(
        mg, f'<path d="M74,{MY} L90,{MY - 1}" stroke="{INK}" stroke-width="{LW - 1}" stroke-linecap="round"/>')
    hood = ("M-110,-560 C-128,-690 -60,-756 6,-760 L18,-770 L26,-752 C70,-744 104,-708 108,-650 "
            "L30,-640 C10,-600 10,-530 26,-484 L-54,-478 C-90,-494 -106,-522 -110,-560z")
    fid = f"{p}sf"
    face_ = "M10,-694 C76,-700 114,-650 110,-590 C108,-540 76,-498 26,-500 C4,-556 0,-650 10,-694z"
    body = (f'<path d="M-40,-488 Q-52,-470 -52,-440 L-48,-300 Q-48,-290 -38,-290 L34,-290 Q44,-290 44,-300 L46,-440 Q46,-480 32,-490z" '
            f'fill="{HOOD}" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
            f'<path d="M-44,-470 Q-50,-400 -44,-300 L-30,-300 Q-36,-400 -30,-470z" fill="{HOOD_S}"/>'
            f'<path d="M-48,-312 L44,-312" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M30,-486 q6,40 6,76" stroke="#c9c6cc" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    legs = "".join(
        f'<path d="M{x},-300 L{x},-24" stroke="{LIMB}" stroke-width="13" stroke-linecap="round"/>'
        f'<path d="M{x - 12},-24 Q{x - 14},-32 {x - 4},-32 L{x + 10},-32 Q{x + 34},-28 {x + 36},-6 L{x + 36},0 L{x - 14},0 Q{x - 16},-12 {x - 12},-24z" fill="{LIMB}"/>'
        for x in (-12, 6))
    arm = (f'<path d="M6,-396 L12,-334" stroke="{LIMB}" stroke-width="11" stroke-linecap="round"/><circle cx="14" cy="-322" r="13" fill="{LIMB}"/>'
           f'<path d="M-14,-484 Q8,-494 16,-476 L20,-398 Q8,-388 -4,-396 L-14,-470z" fill="{HOOD}" stroke="{INK}" stroke-width="{LW - 1}" stroke-linejoin="round"/>'
           f'<path d="M-4,-396 l4,6 l4,-5 l4,6 l4,-6" stroke="{INK}" stroke-width="2.5" fill="none"/>')
    return (f'<g id="{p}"><ellipse cx="0" cy="3" rx="64" ry="10" fill="#000" opacity=".45"/>{legs}{body}'
            f'<path d="{hood}" fill="{HOOD}" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
            f'<path d="M-90,-600 C-96,-680 -50,-730 0,-736 C-40,-700 -56,-640 -40,-560 L-70,-520 C-90,-540 -94,-570 -90,-600z" fill="{HOOD_S}"/>'
            f'<clipPath id="{fid}"><path d="{face_}"/></clipPath><path d="{face_}" fill="{SKIN}"/>'
            f'<g clip-path="url(#{fid})"><path d="M0,-700 C34,-640 34,-560 16,-496 L-20,-496 L-20,-700z" fill="{SKIN_S}"/></g>'
            f'<path d="{face_}" fill="none" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
            f'<path d="M10,-694 C-2,-640 2,-556 26,-500" stroke="{INK}" stroke-width="{LW + 10}" fill="none" stroke-linecap="round"/>'
            f'<path d="M10,-694 C-2,-640 2,-556 26,-500" stroke="{HOOD}" stroke-width="{LW + 2}" fill="none" stroke-linecap="round"/>'
            f'<path d="M20,-698 L32,-676 L40,-699 L52,-680 L60,-697z" fill="{HAIR}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'{e}{brow}{mouth}{arm}</g>')


def sleeve_from_bottom(x, y, s=1.0, ang=0, hid="hn", clip_id="slc"):
    """sein Arm von unten ins Bild (POV): dunkelroter Ärmel mit ausgefranstem Bündchen, dünner schwarzer Unterarm, schwarze Hand."""
    return (f'<g id="{hid}"><g transform="translate({x},{y}) rotate({ang}) scale({s})">'
            f'<path d="M0,260 L0,-60" stroke="{LIMB}" stroke-width="44" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-92" r="54" fill="{LIMB}"/><circle cx="-16" cy="-112" r="10" fill="#3a3b46"/>'
            f'<clipPath id="{clip_id}"><path d="M-90,240 L90,240 L110,1200 L-110,1200z"/></clipPath>'
            f'<path d="M-90,240 L90,240 L110,1200 L-110,1200z" fill="{HOOD}"/>'
            f'<g clip-path="url(#{clip_id})"><path d="M24,240 L110,240 L120,1200 L50,1200z" fill="{HOOD_S}"/></g>'
            f'<path d="M-90,240 L90,240 L110,1200 L-110,1200z" fill="none" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M-90,244 l14,22 l14,-18 l14,22 l14,-20 l14,22 l14,-20 l14,22 l14,-20 l14,22 l14,-20 l12,18" '
            f'stroke="{INK}" stroke-width="8" fill="{HOOD_S}" stroke-linejoin="round"/></g></g>')
