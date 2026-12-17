"""SERIEN-CAST: die festen Monster und Gegenstände der Horrorserie (für alle Folgen gleich).

Nichts hier pro Video ändern. Neue Folgen importieren diese Datei (sys.path auf videos/_serie).
Alle Figuren teilen den Stil der Serie: dicke schwarze Kontur (INK), flache Farbflächen mit
einer Schattenfläche rechts, leuchtende Augen (Klasse "glow").

Monster: Ursprung an den Füßen (0,0), nach oben negativ y. Ids aus einem Präfix p:
  {p} Bewegung, {p}bd Körper (Atmen), {p}hd Kopf, {p}ey Augen (Blinzeln/Glühen),
  {p}al/{p}ar Arme, {p}ll/{p}lr Beine (falls vorhanden), dazu je Monster eigene Teile.
  Drehpunkte in PIVOT[kind].
Gegenstände: Mittelpunkt (0,0), ca. 360x420 groß. Ids je Gegenstand siehe Funktion.
"""
import math

INK = "#0b0b0e"
RED = "#ff2a2a"

# ------------------------------------------------------------------ steckbriefe (Texte für Auswahl und Bibel)
MONSTERS = {
    "hollow": dict(name="THE HOLLOW", tag="LAUTLOS", ability="BEWEGT SICH NUR IM DUNKELN", accent="#ff2a2a", height=1330),
    "wraith": dict(name="THE WRAITH", tag="FORMLOS", ability="WIRD ZU RAUCH. KEINE TÜR HÄLT IHN.", accent="#4fd8ff", height=1210),
    "puppet": dict(name="THE PUPPET", tag="AN FÄDEN", ability="LÄCHELT IMMER. FOLGT DEINER STIMME.", accent="#e8b4c0", height=1280),
    "watcher": dict(name="THE WATCHER", tag="ALLSEHEND", ability="SECHS AUGEN. SIEHT DICH ÜBERALL.", accent="#ffd23a", height=1260),
}
ITEMS = {
    "mirror": dict(name="THE BROKEN MIRROR", de="DER ZERBROCHENE SPIEGEL", ability="ZEIGT, WAS HINTER DIR STEHT", accent="#9fd8ee"),
    "lantern": dict(name="THE BLOOD LANTERN", de="DIE BLUTLATERNE", ability="SCHÜTZT DICH, SOLANGE SIE BRENNT", accent="#ff4a2a"),
    "timekeeper": dict(name="THE TIMEKEEPER", de="DER ZEITWÄCHTER", ability="HÄLT DIE ZEIT AN. DREIMAL.", accent="#e8be55"),
    "mask": dict(name="THE FORGOTTEN MASK", de="DIE VERGESSENE MASKE", ability="MACHT DICH UNSICHTBAR. FAST.", accent="#b07cf0"),
}

PIVOT = {
    "hollow": {"hd": (0, -1125), "al": (-52, -1062), "ar": (52, -1062), "ll": (-18, -620), "lr": (18, -620), "bd": (0, -620)},
    "wraith": {"hd": (0, -860), "al": (-170, -720), "ar": (170, -720), "bd": (0, -300)},
    "puppet": {"hd": (0, -680), "al": (-80, -645), "ar": (80, -645), "ll": (-30, -400), "lr": (30, -400), "bd": (0, -400), "jw": (0, -735)},
    "watcher": {"hd": (0, -800), "al": (-260, -720), "ar": (260, -720), "ll": (-120, -230), "lr": (120, -230), "bd": (0, -200)},
}
WATCHER_EYES = [(-330, -1030, 38), (-150, -1190, 30), (70, -1245, 40), (265, -1130, 32), (390, -920, 36), (-430, -820, 28)]


def _glow_eye(cx, cy, r, col, cls="glow"):
    return (f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="{r*2.6:.0f}" fill="{col}" opacity=".28"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><circle cx="{cx - r*0.3:.1f}" cy="{cy - r*0.3:.1f}" r="{max(1.5, r*0.35):.1f}" fill="#fff" opacity=".9"/>')


# ================================================================== 1. THE HOLLOW
HOL_BODY, HOL_BODY_D = "#20253a", "#12151f"
HOL_POR, HOL_POR_D, HOL_CRACK = "#f1ede4", "#cfc8b9", "#6b6458"


def hollow(p):
    """extrem groß und dünn, sehr lange Arme, glatter Porzellankopf ohne Haare, rote Augen in schwarzen Mandel-Höhlen"""
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="140" ry="16" fill="#000" opacity=".5"/>']
    for side, sx in (("ll", -18), ("lr", 18)):
        s = -1 if sx < 0 else 1
        g.append(f'<g id="{p}{side}"><path d="M{sx},-640 L{sx + s*16},-330 L{sx + s*6},-30" stroke="{INK}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                 f'<path d="M{sx},-640 L{sx + s*16},-330 L{sx + s*6},-30" stroke="{HOL_BODY}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                 f'<path d="M{sx + s*6 - 16},-30 Q{sx + s*6 + s*40},-34 {sx + s*6 + s*58},-6 L{sx + s*6 - 18},-4z" fill="{HOL_BODY_D}" stroke="{INK}" stroke-width="5"/></g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        hx, hy = sx + s * 34, -400
        fingers = "".join(
            f'<path d="M{hx + s*(k*7 - 10)},{hy + 8} Q{hx + s*(k*9 - 6)},{hy + 70} {hx + s*(k*12 - 14)},{hy + 140}" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M{hx + s*(k*7 - 10)},{hy + 8} Q{hx + s*(k*9 - 6)},{hy + 70} {hx + s*(k*12 - 14)},{hy + 140}" stroke="{HOL_POR_D}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
            for k in range(4))
        return (f'<g id="{p}{side}"><path d="M{sx},-1062 L{sx + s*24},-730 L{hx},{hy}" stroke="{INK}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                f'<path d="M{sx},-1062 L{sx + s*24},-730 L{hx},{hy}" stroke="{HOL_BODY}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                f'<g id="{p}f{side}">{fingers}<ellipse cx="{hx}" cy="{hy}" rx="17" ry="22" fill="{HOL_POR_D}" stroke="{INK}" stroke-width="5"/></g></g>')
    g.append(arm("al", -52))
    torso = "M-58,-1090 Q0,-1112 58,-1090 L40,-700 L52,-600 L22,-622 L8,-596 L-10,-624 L-30,-598 L-52,-610 L-40,-700z"
    g.append(f'<path d="{torso}" fill="{HOL_BODY}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M14,-1100 Q50,-900 40,-700 L52,-600 L22,-622z" fill="{HOL_BODY_D}" opacity=".9"/>'
             f'<path d="M-30,-1000 Q0,-990 30,-1000 M-28,-960 Q0,-950 28,-960 M-26,-920 Q0,-910 26,-920" stroke="{HOL_BODY_D}" stroke-width="5" fill="none"/>')
    g.append(arm("ar", 52))
    # head: smooth tall porcelain egg, no hair, no hat
    hc = f"{p}hc"
    g.append(f'<g id="{p}hd" class="hd"><path d="M-10,-1132 L-12,-1080 L12,-1080 L10,-1132z" fill="{HOL_BODY_D}" stroke="{INK}" stroke-width="4"/>'
             f'<clipPath id="{hc}"><ellipse cx="0" cy="-1205" rx="52" ry="76"/></clipPath>'
             f'<ellipse cx="0" cy="-1205" rx="52" ry="76" fill="{HOL_POR}"/>'
             f'<g clip-path="url(#{hc})"><ellipse cx="34" cy="-1190" rx="40" ry="90" fill="{HOL_POR_D}" opacity=".75"/></g>'
             f'<ellipse cx="0" cy="-1205" rx="52" ry="76" fill="none" stroke="{INK}" stroke-width="6"/>'
             f'<path id="{p}ck" d="M30,-1270 L20,-1244 L30,-1230 L14,-1206" stroke="{HOL_CRACK}" stroke-width="2.5" fill="none"/>'
             f'<path d="M-36,-1212 Q-21,-1232 -6,-1210 Q-21,-1200 -36,-1212z M36,-1212 Q21,-1232 6,-1210 Q21,-1200 36,-1212z" fill="#050507"/>'
             f'<g id="{p}ey">{_glow_eye(-20, -1213, 7, RED)}{_glow_eye(20, -1213, 7, RED)}</g>'
             f'<path d="M-14,-1150 Q0,-1146 14,-1150" stroke="#8a8478" stroke-width="3" fill="none" stroke-linecap="round"/></g>')
    g.append('</g></g>')
    return "".join(g)


def hollow_face(p, crack=True):
    """große Nahaufnahme des Hollow-Gesichts, Mitte (0,0), ca. 700x1000.
    ids: {p}br Atmen, {p}hd Kopf, {p}pu rote Pupillen (verschieben = Blick folgt), {p}gw Augenglühen, {p}ck Riss (stroke-dasharray)"""
    hc = f"{p}fc"
    g = [f'<g id="{p}br"><path d="M-260,420 Q0,360 260,420 L420,1100 L-420,1100z" fill="{HOL_BODY}" stroke="{INK}" stroke-width="12"/>'
         f'<path d="M-40,300 L-46,450 L46,450 L40,300z" fill="{HOL_BODY_D}" stroke="{INK}" stroke-width="10"/>'
         f'<g id="{p}hd">']
    g.append(f'<clipPath id="{hc}"><ellipse cx="0" cy="0" rx="300" ry="420"/></clipPath>'
             f'<ellipse cx="0" cy="0" rx="300" ry="420" fill="{HOL_POR}"/>'
             f'<g clip-path="url(#{hc})"><ellipse cx="200" cy="60" rx="220" ry="480" fill="{HOL_POR_D}" opacity=".7"/>'
             f'<ellipse cx="-120" cy="-220" rx="90" ry="60" fill="#fff" opacity=".5"/></g>'
             f'<ellipse cx="0" cy="0" rx="300" ry="420" fill="none" stroke="{INK}" stroke-width="14"/>')
    # small old cracks
    g.append(f'<path d="M180,-360 L150,-300 L176,-260 L130,-200" stroke="{HOL_CRACK}" stroke-width="5" fill="none"/>')
    # eye holes + glowing red pupils
    g.append('<path d="M-210,-40 Q-120,-150 -30,-30 Q-120,10 -210,-40z M210,-40 Q120,-150 30,-30 Q120,10 210,-40z" fill="#040406"/>')
    g.append(f'<g id="{p}gw" opacity="0"><circle cx="-115" cy="-48" r="90" fill="{RED}" opacity=".25"/><circle cx="115" cy="-48" r="90" fill="{RED}" opacity=".25"/></g>'
             f'<g id="{p}pu"><circle cx="-115" cy="-48" r="22" fill="{RED}"/><circle cx="115" cy="-48" r="22" fill="{RED}"/>'
             '<circle cx="-122" cy="-55" r="7" fill="#fff" opacity=".9"/><circle cx="108" cy="-55" r="7" fill="#fff" opacity=".9"/></g>')
    g.append('<path d="M-70,200 Q0,214 70,200" stroke="#8a8478" stroke-width="8" fill="none" stroke-linecap="round"/>')
    if crack:
        g.append(f'<path id="{p}ck" d="M-40,-420 L-10,-330 L-60,-250 L-20,-160 L-70,-60 L-30,40 L-80,140 L-40,240 L-90,330 L-60,420" '
                 f'stroke="#1a1714" stroke-width="9" fill="none" stroke-linejoin="bevel" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
                 f'<path id="{p}ck2" d="M-60,-250 L-160,-230 L-220,-280 M-30,40 L60,90 L150,70 L220,130" stroke="#1a1714" stroke-width="6" fill="none" '
                 f'stroke-dasharray="600" stroke-dashoffset="600"/>')
    g.append('</g></g>')
    return "".join(g)


# ================================================================== 2. THE WRAITH
WR_S0, WR_S1, WR_S2 = "#1a1427", "#2a2040", "#3e2f5e"
WR_HORN, WR_HORN_D, WR_BLUE = "#a8afc4", "#5b6177", "#4fd8ff"


def wraith(p):
    """dunkle Rauchgestalt ohne Beine, schwebt; zwei verdrehte asymmetrische Hörner + Dornenkranz; leuchtend blaue Augen.
    Formwandel-Teile: {p}s0 {p}s1 {p}s2 (Rauchschichten), {p}t0..t3 (Schwaden), {p}core (blaues Herz)"""
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="130" ry="16" fill="#000" opacity=".35"/>', f'<g id="{p}bd">']
    # tail wisps
    for k, (x, c) in enumerate(((-60, WR_S1), (40, WR_S0), (-10, WR_S2), (80, WR_S1))):
        g.append(f'<path id="{p}t{k}" d="M{x - 30},-260 C{x - 70},-180 {x + 40},-120 {x - 10},-40 C{x + 50},-100 {x + 40},-200 {x + 30},-260z" fill="{c}" stroke="{INK}" stroke-width="5"/>')
    # smoke mass (three layers that change shape independently)
    g.append(f'<path id="{p}s0" d="M0,-900 C-170,-890 -280,-760 -260,-580 C-250,-430 -170,-330 -120,-230 C-90,-160 -40,-110 0,-90 C40,-130 90,-170 120,-240 C180,-340 260,-440 262,-600 C262,-780 170,-900 0,-900z" fill="{WR_S0}" stroke="{INK}" stroke-width="7"/>')
    g.append(f'<path id="{p}s1" d="M0,-840 C-120,-830 -200,-730 -190,-600 C-180,-480 -120,-380 -70,-300 C-40,-250 30,-250 70,-310 C130,-400 190,-480 190,-610 C190,-740 120,-840 0,-840z" fill="{WR_S1}"/>')
    g.append(f'<g id="{p}s2" opacity=".85"><circle cx="-160" cy="-760" r="70" fill="{WR_S2}"/><circle cx="150" cy="-770" r="66" fill="{WR_S2}"/>'
             f'<circle cx="-90" cy="-520" r="50" fill="{WR_S2}" opacity=".6"/><circle cx="110" cy="-470" r="44" fill="{WR_S2}" opacity=".6"/></g>')
    g.append(f'<g id="{p}core" class="glow"><circle cx="0" cy="-600" r="90" fill="{WR_BLUE}" opacity=".14"/><circle cx="0" cy="-600" r="34" fill="{WR_BLUE}" opacity=".35"/></g>')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        claws = "".join(f'<path d="M{sx + s*150},{-430 + k*18} q{s*40},{10 + k*10} {s*70},{40 + k*16}" stroke="{WR_HORN}" stroke-width="7" fill="none" stroke-linecap="round"/>' for k in range(3))
        return (f'<g id="{p}{side}"><path d="M{sx},-760 C{sx + s*90},-700 {sx + s*120},-560 {sx + s*160},-440 C{sx + s*120},-450 {sx + s*80},-520 {sx - s*10},-620z" '
                f'fill="{WR_S1}" stroke="{INK}" stroke-width="6"/>{claws}</g>')
    g.append(arm("al", -170) + arm("ar", 170))
    # head: void hood, two twisted horns + crown of thorns
    hp = PIVOT["wraith"]["hd"]
    g.append(f'<g id="{p}hd" class="hd">')
    g.append(f'<path d="M-60,-1000 C-150,-1050 -190,-1140 -140,-1190 C-100,-1225 -60,-1185 -92,-1158" stroke="{INK}" stroke-width="34" fill="none" stroke-linecap="round"/>'
             f'<path d="M-60,-1000 C-150,-1050 -190,-1140 -140,-1190 C-100,-1225 -60,-1185 -92,-1158" stroke="{WR_HORN}" stroke-width="22" fill="none" stroke-linecap="round"/>'
             f'<path d="M58,-1004 C120,-1080 100,-1150 170,-1210 C205,-1240 230,-1200 200,-1186" stroke="{INK}" stroke-width="32" fill="none" stroke-linecap="round"/>'
             f'<path d="M58,-1004 C120,-1080 100,-1150 170,-1210 C205,-1240 230,-1200 200,-1186" stroke="{WR_HORN}" stroke-width="20" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M{a},{b} l{c},{d}" stroke="{WR_HORN_D}" stroke-width="4"/>' for a, b, c, d in
                       ((-118, -1060, 14, -14), (-150, -1110, 18, -4), (-148, -1160, 18, 8), (100, -1070, -16, -10), (118, -1130, -16, -6), (150, -1185, -10, 12))))
    for k, x in enumerate((-30, 0, 30)):
        g.append(f'<path d="M{x - 14},-1030 L{x + (k - 1)*12},{-1092 - (k == 1)*20} L{x + 14},-1030z" fill="{WR_HORN_D}" stroke="{INK}" stroke-width="4"/>')
    g.append(f'<path d="M-100,-870 C-110,-990 -60,-1050 0,-1050 C60,-1050 110,-990 100,-870 C60,-850 -60,-850 -100,-870z" fill="#07050d" stroke="{INK}" stroke-width="6"/>')
    g.append(f'<g id="{p}ey">{_glow_eye(-34, -950, 13, WR_BLUE)}{_glow_eye(34, -950, 13, WR_BLUE)}'
             f'<path d="M-56,-950 Q-34,-970 -12,-950 M12,-950 Q34,-970 56,-950" stroke="{WR_BLUE}" stroke-width="5" fill="none"/></g>')
    g.append('</g></g></g>')
    return "".join(g)


# ================================================================== 3. THE PUPPET
PU_SUIT, PU_SUIT_D, PU_LAPEL = "#1a1820", "#0d0c11", "#2a2732"
PU_SHIRT, PU_BOW, PU_POR, PU_POR_D, PU_WOOD, PU_ROUGE = "#ece5d6", "#8a1218", "#f2eadc", "#d7cab3", "#c9b28c", "#d96a78"


def puppet(p):
    """menschenähnliche Marionette: alter schwarzer Anzug, rote Fliege, beschädigtes Porzellangesicht (Sprung + ausgebrochenes Loch),
    zu breites gemaltes Lächeln mit Marionetten-Kieferlinien, Kugelgelenke, Fäden nach oben zum Spielkreuz.
    Extra ids: {p}jw Unterkiefer (klappt), {p}cr Spielkreuz"""
    top = -1280
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="110" ry="14" fill="#000" opacity=".5"/>']
    g.append(f'<g id="{p}cr"><rect x="-150" y="{top - 8}" width="300" height="18" rx="6" fill="#4a3826" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="-9" y="{top - 70}" width="18" height="120" rx="6" fill="#4a3826" stroke="{INK}" stroke-width="5"/></g>')
    for side, sx in (("ll", -30), ("lr", 30)):
        s = 1 if sx > 0 else -1
        g.append(f'<g id="{p}{side}"><path d="M{sx - 24},-410 L{sx + 24},-410 L{sx + 20},-232 L{sx - 20},-232z" fill="{PU_SUIT}" stroke="{INK}" stroke-width="6"/>'
                 f'<circle cx="{sx}" cy="-222" r="17" fill="{PU_WOOD}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{sx - 20},-212 L{sx + 20},-212 L{sx + 18},-40 L{sx - 18},-40z" fill="{PU_SUIT}" stroke="{INK}" stroke-width="6"/>'
                 f'<path d="M{sx - 22},-44 L{sx + 20},-44 Q{sx + s*60 + 10},-30 {sx + s*64},-6 L{sx - 24},-4z" fill="#050507" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{sx},-230 L{sx},{top}" stroke="#d7deee" stroke-width="2" opacity=".55"/></g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        ex, ey_, hx, hy = sx + s * 26, -500, sx + s * 32, -360
        return (f'<g id="{p}{side}"><path d="M{sx - 20},-650 L{sx + 20},-650 L{ex + 16},{ey_} L{ex - 16},{ey_}z" fill="{PU_SUIT}" stroke="{INK}" stroke-width="6"/>'
                f'<circle cx="{ex}" cy="{ey_}" r="15" fill="{PU_WOOD}" stroke="{INK}" stroke-width="5"/>'
                f'<path d="M{ex - 15},{ey_ + 8} L{ex + 15},{ey_ + 8} L{hx + 13},{hy - 30} L{hx - 13},{hy - 30}z" fill="{PU_SUIT}" stroke="{INK}" stroke-width="6"/>'
                f'<path d="M{hx - 16},{hy - 34} h32 v10 h-32z" fill="{PU_SHIRT}" stroke="{INK}" stroke-width="4"/>'
                f'<path d="M{hx - 16},{hy - 22} h32 l4,34 l-8,22 h-6 l-2,-20 l-4,22 h-6 l-2,-22 l-4,20 h-6 l-6,-22z" fill="{PU_POR}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                f'<path d="M{hx},{hy} L{hx},{top}" stroke="#d7deee" stroke-width="2" opacity=".55"/></g>')
    g.append(arm("al", -80))
    torso = "M-86,-660 Q0,-676 86,-660 L94,-392 L-94,-392z"
    g.append(f'<path d="{torso}" fill="{PU_SUIT}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M30,-668 Q80,-560 94,-392 L40,-392z" fill="{PU_SUIT_D}"/>'
             f'<path d="M-40,-666 L0,-560 L40,-666z" fill="{PU_SHIRT}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-40,-666 L-62,-600 L-14,-560 L0,-560z M40,-666 L62,-600 L14,-560 L0,-560z" fill="{PU_LAPEL}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-30,-648 L0,-636 L30,-648 L30,-618 L0,-630 L-30,-618z" fill="{PU_BOW}" stroke="{INK}" stroke-width="4"/>'
             + "".join(f'<circle cx="0" cy="{y}" r="7" fill="#6e5a3a" stroke="{INK}" stroke-width="3"/>' for y in (-530, -480, -430))
             + f'<path d="M-56,-470 h30" stroke="{PU_LAPEL}" stroke-width="5"/>'
             f'<path d="M-60,-430 L-40,-410 M50,-560 L66,-540" stroke="#2c2934" stroke-width="3"/>')
    g.append(arm("ar", 80))
    # head: cracked porcelain, painted hair, chipped hole, too-wide smile, jaw lines
    hc = f"{p}hc"
    g.append(f'<g id="{p}hd" class="hd"><rect x="-12" y="-700" width="24" height="40" fill="{PU_WOOD}" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M0,-700 L0,{top}" stroke="#d7deee" stroke-width="2" opacity=".55"/>'
             f'<clipPath id="{hc}"><circle cx="0" cy="-790" r="92"/></clipPath>'
             f'<circle cx="0" cy="-790" r="92" fill="{PU_POR}"/>'
             f'<g clip-path="url(#{hc})"><ellipse cx="60" cy="-770" rx="60" ry="110" fill="{PU_POR_D}" opacity=".7"/>'
             f'<path d="M-100,-830 C-70,-900 60,-910 100,-840 C70,-870 20,-872 -10,-860 L-20,-874 L-40,-856 C-70,-850 -90,-842 -100,-830z" fill="#0d0c10"/>'
             f'<path d="M44,-860 L78,-842 L70,-806 L92,-790 L100,-860z" fill="#050507"/></g>'
             f'<circle cx="0" cy="-790" r="92" fill="none" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M52,-858 L30,-820 L44,-800 L22,-770" stroke="#4a3f33" stroke-width="3" fill="none"/>'
             f'<circle cx="-50" cy="-760" r="18" fill="{PU_ROUGE}" opacity=".6"/><circle cx="52" cy="-760" r="18" fill="{PU_ROUGE}" opacity=".6"/>'
             f'<g id="{p}ey"><circle cx="-34" cy="-800" r="17" fill="#050507"/><circle cx="34" cy="-800" r="13" fill="#050507"/>'
             f'<circle cx="-39" cy="-806" r="5" fill="#fff"/><circle cx="30" cy="-805" r="4" fill="#fff"/></g>'
             f'<path d="M-52,-824 l-10,-8 M-44,-826 l-6,-10 M48,-822 l8,-8" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M-66,-752 Q0,-712 66,-752 Q72,-764 80,-770" stroke="#6a0c12" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<path d="M-66,-752 Q-76,-764 -82,-772" stroke="#6a0c12" stroke-width="6" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M{x},{-746 + abs(x)*0.25:.0f} v10" stroke="#6a0c12" stroke-width="3"/>' for x in (-40, -20, 0, 20, 40))
             + f'<g id="{p}jw"><path d="M-46,-734 L-46,-706 Q0,-690 46,-706 L46,-734 Q0,-718 -46,-734z" fill="{PU_POR_D}" stroke="{INK}" stroke-width="4"/></g></g>')
    g.append('</g></g>')
    return "".join(g)


# ================================================================== 4. THE WATCHER
WA_FL, WA_FL_D, WA_FL_DD, WA_IRIS = "#cdd1ba", "#a7ac93", "#7c8169", "#ffd23a"


def watcher_eye(p, k, x, y, r):
    """ein schwebendes Auge mit Sehnerv. ids: {p}fe{k} Schweben, {p}fy{k} Lid (scaleY), {p}fp{k} Iris (Blick)"""
    return (f'<g transform="translate({x},{y})"><g id="{p}fe{k}">'
            f'<path d="M0,{r} C{r*0.4:.0f},{r*2.2:.0f} {-r*0.6:.0f},{r*3:.0f} {r*0.2:.0f},{r*4.2:.0f}" stroke="{WA_FL_DD}" stroke-width="{max(4, r*0.18):.0f}" fill="none" stroke-linecap="round"/>'
            f'<circle r="{r*2.2:.0f}" fill="{WA_IRIS}" opacity=".10" class="glow"/>'
            f'<g id="{p}fy{k}"><circle r="{r}" fill="#f4f0e2" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{-r*0.7:.0f},{r*0.3:.0f} q{r*0.4:.0f},{-r*0.1:.0f} {r*0.5:.0f},{r*0.35:.0f} M{r*0.3:.0f},{r*0.6:.0f} l{r*0.3:.0f},{-r*0.2:.0f}" stroke="#d65a4a" stroke-width="2" fill="none" opacity=".7"/>'
            f'<g id="{p}fp{k}"><circle r="{r*0.5:.1f}" fill="{WA_IRIS}"/><ellipse rx="{r*0.13:.1f}" ry="{r*0.4:.1f}" fill="#050507"/>'
            f'<circle cx="{-r*0.18:.1f}" cy="{-r*0.2:.1f}" r="{r*0.12:.1f}" fill="#fff"/></g></g></g></g>')


def watcher(p):
    """riesige blasse gebückte Masse, schleifende Arme, Kopf ohne Augen (zugenäht); sechs schwebende Augen umkreisen ihn"""
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="6" rx="360" ry="26" fill="#000" opacity=".5"/>']
    for side, sx in (("ll", -120), ("lr", 120)):
        s = 1 if sx > 0 else -1
        g.append(f'<g id="{p}{side}"><path d="M{sx - 60},-250 L{sx + 60},-250 L{sx + 54},-30 Q{sx + s*30},-4 {sx + s*80},-6 L{sx - s*80},-6 Q{sx - 60},-20 {sx - 54},-30z" '
                 f'fill="{WA_FL_D}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M{sx - 20},-10 v-14 M{sx + 10},-10 v-16 M{sx + 40},-10 v-14" stroke="{INK}" stroke-width="4"/></g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        return (f'<g id="{p}{side}"><path d="M{sx - s*30},-720 C{sx + s*110},-660 {sx + s*150},-340 {sx + s*130},-60 L{sx + s*66},-60 '
                f'C{sx + s*70},-300 {sx + s*40},-500 {sx - s*60},-600z" fill="{WA_FL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
                f'<path d="M{sx + s*100},-560 C{sx + s*120},-420 {sx + s*120},-280 {sx + s*112},-90" stroke="{WA_FL_D}" stroke-width="16" fill="none"/>'
                + "".join(f'<ellipse cx="{sx + s*(56 + k*26)}" cy="-44" rx="18" ry="26" fill="{WA_FL}" stroke="{INK}" stroke-width="5"/>' for k in range(3))
                + '</g>')
    g.append(arm("al", -230))
    g.append(arm("ar", 230))
    body = "M-250,-230 C-350,-430 -320,-800 -130,-920 C-20,-990 170,-960 260,-840 C350,-700 330,-420 250,-230 C140,-150 -140,-150 -250,-230z"
    bc = f"{p}bc"
    g.append(f'<clipPath id="{bc}"><path d="{body}"/></clipPath><path d="{body}" fill="{WA_FL}"/>'
             f'<g clip-path="url(#{bc})"><ellipse cx="230" cy="-520" rx="170" ry="460" fill="{WA_FL_D}"/>'
             f'<path d="M-200,-380 Q0,-330 200,-380 M-210,-310 Q0,-260 210,-310" stroke="{WA_FL_DD}" stroke-width="6" fill="none"/></g>'
             f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="7"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="18" fill="{WA_FL_D}" stroke="{INK}" stroke-width="4" transform="rotate({r} {x} {y})"/>'
                       for x, y, r in ((-120, -918, -20), (-40, -950, -6), (50, -950, 8), (140, -918, 22))))
    # head: low, sunk forward, eyes stitched shut, mouth seam with tiny teeth
    g.append(f'<g id="{p}hd" class="hd"><ellipse cx="0" cy="-760" rx="104" ry="86" fill="{WA_FL}" stroke="{INK}" stroke-width="7"/>'
             f'<ellipse cx="40" cy="-740" rx="60" ry="70" fill="{WA_FL_D}" opacity=".6"/>'
             f'<path d="M-62,-790 Q-40,-776 -18,-790 M18,-790 Q40,-776 62,-790" stroke="{INK}" stroke-width="6" fill="none"/>'
             + "".join(f'<path d="M{x},-798 l6,16" stroke="{INK}" stroke-width="4"/>' for x in (-56, -42, -28, 24, 38, 52))
             + '<path d="M-50,-728 Q0,-712 50,-728" stroke="#2a1d16" stroke-width="8" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M{x},-726 l4,9 l4,-9" fill="#f4f0e2"/>' for x in (-30, -14, 2, 18))
             + '</g>')
    g.append('</g>')
    g.append(f'<g id="{p}ey">' + "".join(watcher_eye(p, k, x, y, r) for k, (x, y, r) in enumerate(WATCHER_EYES)) + '</g>')
    g.append('</g>')
    return "".join(g)


def monster(kind, p):
    return {"hollow": hollow, "wraith": wraith, "puppet": puppet, "watcher": watcher}[kind](p)


# ================================================================== items
def lantern(p, top_origin=False):
    """THE BLOOD LANTERN: alte Eisenlaterne, rotes Blutlicht. ids: {p}fl Flamme, {p}gl Lichthof, {p}sw Pendel.
    top_origin=True: Ursprung am Griff (zum Tragen), sonst Mitte."""
    oy = 190 if top_origin else 0
    g = [f'<g transform="translate(0,{oy})"><g id="{p}sw">']
    g.append(f'<g id="{p}gl" class="glow"><circle cx="0" cy="10" r="230" fill="#ff2a1a" opacity=".16"/><circle cx="0" cy="10" r="130" fill="#ff3a1a" opacity=".22"/></g>')
    g.append(f'<path d="M-34,-150 C-34,-205 34,-205 34,-150" stroke="{INK}" stroke-width="16" fill="none"/>'
             f'<path d="M-34,-150 C-34,-205 34,-205 34,-150" stroke="#3a3a42" stroke-width="8" fill="none"/>')
    g.append(f'<path d="M-62,-152 L62,-152 L94,-108 L-94,-108z" fill="#2c2c33" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M20,-152 L62,-152 L94,-108 L50,-108z" fill="#1c1c21"/>')
    g.append(f'<rect x="-80" y="-108" width="160" height="214" fill="#3d0c0e" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-80" y="-108" width="160" height="214" fill="#ff3a1a" opacity=".22"/>')
    g.append(f'<g id="{p}fl" class="glow"><path d="M0,-44 C30,-4 34,30 0,62 C-34,30 -30,-4 0,-44z" fill="#ff3a24"/>'
             '<path d="M0,-6 C14,14 16,30 0,48 C-16,30 -14,14 0,-6z" fill="#ffd2a0"/></g>')
    g.append(f'<path d="M-30,-108 V106 M30,-108 V106" stroke="#2c2c33" stroke-width="9"/>'
             f'<path d="M-60,-100 L-40,-60" stroke="#fff" stroke-width="6" opacity=".25"/>')
    g.append(f'<path d="M-100,106 L100,106 L88,150 L-88,150z" fill="#5a4630" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-70,124 H70" stroke="#3a2c1c" stroke-width="4" stroke-dasharray="10 7"/>'
             f'<rect x="-92" y="150" width="30" height="16" fill="#2c2c33" stroke="{INK}" stroke-width="4"/><rect x="62" y="150" width="30" height="16" fill="#2c2c33" stroke="{INK}" stroke-width="4"/>')
    g.append('</g></g>')
    return "".join(g)


def mirror(p):
    """THE BROKEN MIRROR: ovaler Handspiegel, Silberrahmen, gesprungenes Glas; im Glas öffnet sich ein Auge.
    ids: {p}sh Glanz, {p}ey Spiegelauge (scaleY), {p}sd Splitter"""
    gc = f"{p}gc"
    g = [f'<g id="{p}">', f'<circle cx="0" cy="-30" r="210" fill="#9fd8ee" opacity=".08" class="glow"/>']
    g.append(f'<path d="M-22,120 L22,120 L30,250 Q0,268 -30,250z" fill="#7d8597" stroke="{INK}" stroke-width="6"/>'
             f'<circle cx="0" cy="190" r="10" fill="#4d5363"/>')
    g.append(f'<ellipse cx="0" cy="-40" rx="138" ry="176" fill="#8f97a8" stroke="{INK}" stroke-width="7"/>'
             + "".join(f'<circle cx="{138*math.cos(a)*0.97:.0f}" cy="{-40 + 176*math.sin(a)*0.97:.0f}" r="9" fill="#b8bfcc" stroke="{INK}" stroke-width="3"/>'
                       for a in [k * math.pi / 6 for k in range(12)]))
    g.append(f'<clipPath id="{gc}"><ellipse cx="0" cy="-40" rx="112" ry="150"/></clipPath>'
             f'<ellipse cx="0" cy="-40" rx="112" ry="150" fill="#24323f"/>'
             f'<g clip-path="url(#{gc})"><ellipse cx="-30" cy="-80" rx="120" ry="160" fill="#3e5568" opacity=".8"/>'
             f'<g id="{p}ey"><path d="M-62,-30 Q-10,-80 42,-30 Q-10,6 -62,-30z" fill="#0a0a0d"/>'
             f'<circle cx="-10" cy="-32" r="15" fill="{RED}"/><circle cx="-14" cy="-36" r="5" fill="#fff"/></g>'
             f'<path id="{p}sh" d="M-160,-260 L-110,-260 L60,200 L10,200z" fill="#fff" opacity=".18"/>'
             f'<path d="M40,-110 L-30,-190 M40,-110 L110,-150 M40,-110 L90,-10 L130,20 M40,-110 L-40,-40 L-110,-20 M90,-10 L60,110" stroke="#e6eef6" stroke-width="4" fill="none"/>'
             f'<path d="M40,-110 L110,-150 L112,-60 L90,-10z" fill="#0a0d12" opacity=".75"/></g>'
             f'<ellipse cx="0" cy="-40" rx="112" ry="150" fill="none" stroke="{INK}" stroke-width="5"/>')
    g.append(f'<g id="{p}sd"><path d="M150,-140 L186,-120 L160,-96z" fill="#3e5568" stroke="#e6eef6" stroke-width="3"/>'
             f'<path d="M160,-60 L178,-40 L152,-34z" fill="#3e5568" stroke="#e6eef6" stroke-width="3"/></g>')
    g.append('</g>')
    return "".join(g)


def timekeeper(p):
    """THE TIMEKEEPER: goldene Taschenuhr an Kette, Glas gesprungen, Zahnrad im Fenster, Zeiger laufen rückwärts.
    ids: {p}hh Stundenzeiger, {p}mh Minutenzeiger, {p}gr Zahnrad (Drehpunkt 40,40), {p}gl Lichthof, {p}sw Pendel"""
    g = [f'<g id="{p}sw">', f'<g id="{p}gl" class="glow"><circle cx="0" cy="20" r="220" fill="#bff2d0" opacity=".10"/></g>']
    g.append('<path d="M0,-250 ' + " ".join(f"Q{(-1)**k*16},{-250 + k*20 + 10} 0,{-250 + (k+1)*20}" for k in range(4)) + '" stroke="#c9a24a" stroke-width="8" fill="none"/>')
    g.append(f'<rect x="-20" y="-170" width="40" height="34" rx="8" fill="#b28a36" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="0" cy="20" r="150" fill="#c9a24a" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M60,-110 A150,150 0 0 1 150,20 L120,20 A122,122 0 0 0 50,-90z" fill="#8a6a28"/>'
             f'<circle cx="0" cy="20" r="122" fill="#efe6cf" stroke="{INK}" stroke-width="5"/>')
    for k in range(12):
        a = k * math.pi / 6
        r0, r1 = (96, 116) if k % 3 else (86, 116)
        g.append(f'<path d="M{r0*math.sin(a):.0f},{20 - r0*math.cos(a):.0f} L{r1*math.sin(a):.0f},{20 - r1*math.cos(a):.0f}" stroke="{INK}" stroke-width="{7 if k % 3 == 0 else 4}"/>')
    teeth = "".join(f'<rect x="-6" y="-44" width="12" height="14" fill="#a8823a" transform="rotate({k*45})"/>' for k in range(8))
    g.append(f'<g transform="translate(40,60)"><circle r="40" fill="#2a2620" stroke="{INK}" stroke-width="4"/>'
             f'<g id="{p}gr">{teeth}<circle r="32" fill="#a8823a" stroke="{INK}" stroke-width="3"/><circle r="10" fill="#2a2620"/></g></g>')
    g.append(f'<g id="{p}hh"><path d="M-7,20 L0,-40 L7,20z" fill="{INK}"/></g>'
             f'<g id="{p}mh"><path d="M-5,20 L0,-88 L5,20z" fill="#8a1218" stroke="{INK}" stroke-width="2"/></g>'
             f'<circle cx="0" cy="20" r="11" fill="#c9a24a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-90,-50 L-40,0 L-60,40 L-10,90" stroke="#9aa4b4" stroke-width="3" fill="none"/>'
             f'<path d="M-100,-40 A122,122 0 0 1 -40,-90" stroke="#fff" stroke-width="10" opacity=".45" fill="none"/>')
    g.append('</g>')
    return "".join(g)


def mask(p):
    """THE FORGOTTEN MASK: blasse Zeremonienmaske mit lila glühenden Augenlöchern, schwarze Tränenspuren, Bänder.
    ids: {p}fl Schweben, {p}ey Augenglühen, {p}tr Tränen (scaleY), {p}rb Bänder"""
    mc = f"{p}mc"
    shape = "M0,-210 C120,-210 170,-120 165,-10 C160,100 90,200 0,230 C-90,200 -160,100 -165,-10 C-170,-120 -120,-210 0,-210z"
    g = [f'<g id="{p}fl">', f'<circle cx="0" cy="0" r="240" fill="#b07cf0" opacity=".08" class="glow"/>']
    g.append(f'<g id="{p}rb"><path d="M-160,-40 C-240,-20 -260,80 -300,140 C-250,120 -220,40 -158,10z" fill="#3a2550" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M160,-40 C240,-30 250,60 300,110 C246,100 216,30 158,10z" fill="#3a2550" stroke="{INK}" stroke-width="5"/></g>')
    g.append(f'<clipPath id="{mc}"><path d="{shape}"/></clipPath><path d="{shape}" fill="#e6e0d2"/>'
             f'<g clip-path="url(#{mc})"><ellipse cx="110" cy="20" rx="110" ry="260" fill="#c9c1ae" opacity=".8"/></g>'
             f'<path d="{shape}" fill="none" stroke="{INK}" stroke-width="7"/>')
    g.append('<path d="M0,-180 C30,-176 34,-140 6,-136 C-20,-132 -22,-160 0,-160 C14,-160 14,-146 4,-146" stroke="#7a6a8a" stroke-width="5" fill="none"/>')
    g.append('<path d="M-120,-30 Q-70,-80 -24,-30 Q-70,-6 -120,-30z M120,-30 Q70,-80 24,-30 Q70,-6 120,-30z" fill="#06050a"/>')
    g.append(f'<g id="{p}ey" class="glow"><circle cx="-72" cy="-36" r="34" fill="#b07cf0" opacity=".35"/><circle cx="72" cy="-36" r="34" fill="#b07cf0" opacity=".35"/>'
             '<circle cx="-72" cy="-36" r="9" fill="#e9d8ff"/><circle cx="72" cy="-36" r="9" fill="#e9d8ff"/></g>')
    g.append(f'<g id="{p}tr"><path d="M-80,-14 C-84,40 -76,80 -84,130 L-74,130 C-70,80 -70,40 -68,-14z M78,-14 C80,30 74,60 80,96 L90,96 C86,60 88,30 90,-14z" fill="#16121c"/></g>')
    g.append('<path d="M-40,120 Q0,104 40,120" stroke="#5a4e48" stroke-width="6" fill="none" stroke-linecap="round"/>'
             '<path d="M100,-170 L80,-120 L104,-90 L84,-40" stroke="#6b6458" stroke-width="3" fill="none"/>')
    g.append('</g>')
    return "".join(g)


def item(kind, p):
    return {"lantern": lantern, "mirror": mirror, "timekeeper": timekeeper, "mask": mask}[kind](p)
