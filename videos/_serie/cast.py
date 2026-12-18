"""SERIEN-CAST: die festen Monster und Gegenstände der Horrorserie (für alle Folgen gleich).

Nichts hier pro Video ändern. Neue Folgen importieren diese Datei (sys.path auf videos/_serie).
Alle Figuren teilen den Stil der Serie (Nutzer-Vorgabe 17.12.2026): dünne schwarze Kontur (INK), flache Farben ohne
Schattenflächen, einfache Formen, minimale Gesichter, leuchtende Augen (Klasse "glow").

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
ORDER = ["hollow", "whisper", "wraith", "strawman", "girl", "grin"]
ORDER_SWIPE = ["grin", "strawman", "whisper", "hollow", "girl", "wraith"]   # Reihenfolge in der Kuppel-Halle / Auswahl
MONSTERS = {
    "hollow": dict(name="THE HOLLOW", tag="LAUTLOS", ability="KEIN GESICHT. BEWEGT SICH NUR IM DUNKELN.", accent="#ff2a2a", height=1330),
    "whisper": dict(name="THE WHISPER", tag="SCHWEBT", ability="FLÜSTERT DEINEN NAMEN. DREH DICH NIE UM.", accent="#ff5fa2", height=880),
    "wraith": dict(name="THE WRAITH", tag="JÄGER", ability="JAGT IM NEBEL. SIEHT DICH IM DUNKELN.", accent="#4fd8ff", height=1330),
    "strawman": dict(name="THE STRAWMAN", tag="REGLOS", ability="STEHT NIE DORT, WO DU IHN ZULETZT SAHST.", accent="#ffb02a", height=1130),
    "girl": dict(name="THE PALE GIRL", tag="SPIELT", ability="ZÄHLT BIS ZEHN. DANN SUCHT SIE DICH.", accent="#a8d8ff", height=840),
    "grin": dict(name="THE GRIN", tag="LÄCHELT", ability="SEIN LÄCHELN IST DAS LETZTE, WAS DU SIEHST.", accent="#f2f2f2", height=1240),
}
ITEMS = {
    "mirror": dict(name="THE BROKEN MIRROR", de="DER ZERBROCHENE SPIEGEL", ability="ZEIGT, WAS HINTER DIR STEHT", accent="#9fd8ee"),
    "lantern": dict(name="THE BLOOD LANTERN", de="DIE BLUTLATERNE", ability="SCHÜTZT DICH, SOLANGE SIE BRENNT", accent="#ff4a2a"),
    "timekeeper": dict(name="THE TIMEKEEPER", de="DIE SANDUHR", ability="HÄLT DIE ZEIT AN, SOLANGE DER SAND FÄLLT.", accent="#e8be55"),
    "mask": dict(name="THE FORGOTTEN MASK", de="DIE VERGESSENE MASKE", ability="MACHT DICH UNSICHTBAR. FAST.", accent="#b07cf0"),
    "uv_lamp": dict(name="UV-LAMPE", de="UV-LAMPE", ability="ZEIGT UNSICHTBARES. LEUCHTET KAUM.", accent="#b07cf0"),
}

# ---------------- THE LAST NIGHT – 03:17 AM (ab Folge 1 der Serie): feste Namen, IDs, Akten
ALIAS = {"faceless": "hollow", "antler": "wraith", "smiler": "grin"}       # gleiche Zeichnung, Serienname
MONSTERS.update({
    "faceless": dict(name="THE FACELESS", tag="LAUTLOS", ability="KANN LAUTLOS ERSCHEINEN.", accent="#ff2a2a", height=1330),
    "antler": dict(name="THE ANTLER", tag="SCHATTEN", ability="VERSCHMILZT MIT SCHATTEN.", accent="#4fd8ff", height=1330),
    "smiler": dict(name="THE SMILER", tag="GESTALTLOS", ability="KANN SEINE GESTALT VERÄNDERN.", accent="#f2f2f2", height=1240),
    "crawler": dict(name="THE CRAWLER", tag="KRIECHT", ability="KRIECHT UNGESEHEN DURCH DIE DUNKELHEIT.", accent="#b6f06a", height=900),
    "underneath": dict(name="THE UNDERNEATH", tag="UNTER DIR", ability="WARTET UNTER JEDEM BODEN.", accent="#6a7186", height=1000),
    "hounds": dict(name="THE BRANCH HOUNDS", tag="RUDEL", ability="JAGT IM RUDEL NACH GERUCH.", accent="#a57a4a", height=470),
    "static": dict(name="THE STATIC", tag="STROM", ability="WIRD VON JEDEM EINGESCHALTETEN GERÄT ANGEZOGEN.", accent="#8ad8ff", height=1500),
})
# geheime Akten (werden Folge für Folge veröffentlicht; "?" = noch geheim)
FILES = {
    "smiler":   dict(id="001", status="GESICHERT",  danger="3/5", weakness="?", origin="?", last="KUPPEL 001"),
    "antler":   dict(id="002", status="GESICHERT",  danger="4/5", weakness="?", origin="?", last="KUPPEL 002"),
    "faceless": dict(id="004", status="ENTKOMMEN",  danger="UNBEKANNT", weakness="SPIEGEL?", origin="?", last="SEKTOR 03"),
    "crawler":  dict(id="005", status="GESICHERT",  danger="4/5", weakness="?", origin="?", last="KUPPEL 005"),
}
LAB_ORDER = ["smiler", "antler", "faceless", "crawler"]     # Auswahl Folge 1 (Kuppel 003 ist leer – Geheimnis)

PIVOT = {
    "hollow": {"hd": (0, -1125), "al": (-52, -1062), "ar": (52, -1062), "ll": (-18, -620), "lr": (18, -620), "bd": (0, -620)},
    "whisper": {"hd": (0, -690), "bd": (0, -690), "hr": (0, -760)},
    "wraith": {"hd": (0, -1000), "al": (-50, -960), "ar": (50, -960), "ll": (-20, -570), "lr": (20, -570), "bd": (0, -570)},
    "strawman": {"hd": (0, -890), "al": (-60, -860), "ar": (60, -860), "ll": (-22, -570), "lr": (22, -570), "bd": (0, -570), "ht": (0, -1010)},
    "girl": {"hd": (0, -590), "al": (-44, -555), "ar": (44, -555), "ll": (-24, -280), "lr": (24, -280), "bd": (0, -280), "hr": (0, -760)},
    "crawler": {"hd": (0, -470), "bd": (0, -470)},
    "hounds": {"hd": (190, -370), "sn": (280, -440), "bd": (0, -350), "l0": (150, -340), "l1": (110, -330), "l2": (-200, -350), "tl": (-250, -370)},
    "static": {"hd": (0, -1150), "al": (-140, -1100), "ar": (140, -1100), "ll": (-30, -620), "lr": (30, -620), "bd": (0, -620)},
    "underneath": {"hd": (0, -8), "bd": (0, 0), "al": (-70, -6), "ar": (70, -6)},
    "grin": {"hd": (0, -1050), "al": (-44, -1020), "ar": (44, -1020), "ll": (-18, -610), "lr": (18, -610), "bd": (0, -610), "sm": (0, -1110)},
}

for _a, _b in ALIAS.items():
    PIVOT[_a] = PIVOT[_b]


def _glow_eye(cx, cy, r, col, cls="glow"):
    return (f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="{r*2.6:.0f}" fill="{col}" opacity=".28"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><circle cx="{cx - r*0.3:.1f}" cy="{cy - r*0.3:.1f}" r="{max(1.5, r*0.35):.1f}" fill="#fff" opacity=".9"/>')


# ================================================================== DIE SECHS MONSTER (Designs vom Nutzer, 17.12.2026)
# Stil: dünne schwarze Kontur, flache Farben, KEINE Schattenflächen, einfache Formen, Körper immer ganz sichtbar.
OL = 5          # Konturstärke bei Maßstab 1


def _limb(d, col, w, ol=OL):
    """Arm/Bein als Linie mit schwarzer Kontur"""
    return (f'<path d="{d}" stroke="{INK}" stroke-width="{w + 2*ol}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')


def _shadow(rx):
    return f'<ellipse cx="0" cy="4" rx="{rx}" ry="14" fill="#000" opacity=".45"/>'


# ------------------------------------------------------------------ 1. THE HOLLOW
HOL_SUIT, HOL_HEAD, HOL_SHIRT = "#262630", "#f4f3ee", "#e9e9e4"


def hollow(p, eyes=False):
    """sehr groß, extrem dünn, komplett weißer Kopf OHNE Gesicht, schwarzer Anzug, lange dünne Arme, schwarze Hände.
    Rote Augen {p}ey erscheinen nur, wenn er erwacht (eyes=True oder per Animation opacity 1)."""
    g = [f'<g id="{p}">', _shadow(120)]
    for side, sx in (("ll", -18), ("lr", 18)):
        s = -1 if sx < 0 else 1
        g.append(f'<g id="{p}{side}">{_limb(f"M{sx},-640 L{sx + s*6},-40", HOL_SUIT, 24)}'
                 f'<path d="M{sx + s*6 - 16},-36 Q{sx + s*6 + s*44},-40 {sx + s*6 + s*50},-6 L{sx + s*6 - 18},-6z" fill="{INK}"/></g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        hx, hy = sx + s * 34, -400
        fingers = "".join(f'<path d="M{hx + s*(k*7 - 10)},{hy + 6} Q{hx + s*(k*9 - 6)},{hy + 70} {hx + s*(k*12 - 14)},{hy + 140}" '
                          f'stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>' for k in range(4))
        return (f'<g id="{p}{side}">{_limb(f"M{sx},-1062 L{sx + s*24},-730 L{hx},{hy + 6}", HOL_SUIT, 20)}'
                f'<g id="{p}f{side}">{fingers}<ellipse cx="{hx}" cy="{hy}" rx="17" ry="22" fill="{INK}"/></g></g>')
    g.append(arm("al", -52))
    torso = "M-60,-1090 Q0,-1104 60,-1090 L44,-700 L50,-600 L-50,-600 L-44,-700z"
    g.append(f'<path d="{torso}" fill="{HOL_SUIT}" stroke="{INK}" stroke-width="{OL}" stroke-linejoin="round"/>'
             f'<path d="M-24,-1096 L0,-1000 L24,-1096z" fill="{HOL_SHIRT}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-6,-1080 L6,-1080 L9,-1012 L0,-998 L-9,-1012z" fill="{INK}"/>'
             f'<path d="M-24,-1096 L-34,-1030 L0,-1000 M24,-1096 L34,-1030 L0,-1000 M0,-1000 L0,-610" stroke="{INK}" stroke-width="4" fill="none"/>')
    g.append(arm("ar", 52))
    g.append(f'<g id="{p}hd" class="hd"><rect x="-11" y="-1134" width="22" height="50" fill="{HOL_HEAD}" stroke="{INK}" stroke-width="4"/>'
             f'<ellipse cx="0" cy="-1205" rx="52" ry="76" fill="{HOL_HEAD}" stroke="{INK}" stroke-width="{OL + 1}"/>'
             f'<g id="{p}ey" opacity="{1 if eyes else 0}">{_glow_eye(-20, -1213, 7, RED)}{_glow_eye(20, -1213, 7, RED)}</g></g>')
    g.append('</g></g>')
    return "".join(g)


def hollow_imprint(p, s=1.0):
    """Besonderheit THE FACELESS (Monster Memory): ein geliehenes Gesicht drückt sich von INNEN gegen den glatten Kopf.
    Koordinaten wie hollow_face (Kopf 300x420 um 0,0); s skaliert für andere Köpfe. id {p}im (opacity/scale animieren).
    Nur Licht und Schatten auf Kopffarbe – keine Linien: es ist kein Gesicht, nur dessen Abdruck."""
    sh, hi = "#b9b6ae", "#ffffff"
    return (f'<g id="{p}im" opacity="0" transform="scale({s})"><defs><filter id="{p}bl" x="-50%" y="-50%" width="200%" height="200%">'
            f'<feGaussianBlur stdDeviation="9"/></filter></defs><g filter="url(#{p}bl)">'
            # Augenhöhlen + Brauenbögen (Licht von oben)
            f'<ellipse cx="-110" cy="-50" rx="74" ry="40" fill="{sh}"/><ellipse cx="110" cy="-50" rx="74" ry="40" fill="{sh}"/>'
            f'<path d="M-190,-110 Q-110,-150 -40,-108" stroke="{hi}" stroke-width="26" fill="none"/>'
            f'<path d="M190,-110 Q110,-150 40,-108" stroke="{hi}" stroke-width="26" fill="none"/>'
            f'<ellipse cx="-110" cy="-44" rx="30" ry="22" fill="#d8d5cd"/><ellipse cx="110" cy="-44" rx="30" ry="22" fill="#d8d5cd"/>'
            # Nase: heller Grat, Schatten rechts, Nasenflügel
            f'<path d="M0,-80 L0,80" stroke="{hi}" stroke-width="24"/><path d="M16,-50 Q30,40 28,92" stroke="{sh}" stroke-width="16" fill="none"/>'
            f'<ellipse cx="-24" cy="104" rx="22" ry="12" fill="{sh}"/><ellipse cx="24" cy="104" rx="22" ry="12" fill="{sh}"/>'
            # Wangenknochen
            f'<ellipse cx="-165" cy="60" rx="40" ry="56" fill="{sh}" opacity=".35"/><ellipse cx="165" cy="60" rx="40" ry="56" fill="{sh}" opacity=".35"/>'
            # Mund (leicht geöffnet – er spricht gerade mit ihrer Stimme) + Kinn
            f'<path d="M-80,196 Q0,170 80,196 Q0,232 -80,196z" fill="#a5a299"/><path d="M-70,180 Q0,160 70,180" stroke="{hi}" stroke-width="14" fill="none"/>'
            f'<ellipse cx="0" cy="300" rx="70" ry="34" fill="{hi}"/><path d="M-60,250 Q0,262 60,250" stroke="{sh}" stroke-width="16" fill="none"/>'
            '</g></g>')


def hollow_face(p, crack=True, imprint=False):
    """Nahaufnahme: glatter weißer Kopf ohne Gesicht, Mitte (0,0), ca. 600x840; darunter Anzug + Krawatte.
    ids: {p}br Atmen, {p}hd Kopf, {p}pu rote Augen (verschieben = Blick folgt), {p}gw Augenglühen, {p}ck/{p}ck2 Risse (stroke-dasharray)"""
    g = [f'<g id="{p}br"><path d="M-260,420 Q0,370 260,420 L420,1100 L-420,1100z" fill="{HOL_SUIT}" stroke="{INK}" stroke-width="10"/>'
         f'<path d="M-90,400 L0,700 L90,400z" fill="{HOL_SHIRT}" stroke="{INK}" stroke-width="8"/>'
         f'<path d="M-22,420 L22,420 L32,640 L0,700 L-32,640z" fill="{INK}"/>'
         f'<rect x="-42" y="300" width="84" height="140" fill="{HOL_HEAD}" stroke="{INK}" stroke-width="10"/>'
         f'<g id="{p}hd"><ellipse cx="0" cy="0" rx="300" ry="420" fill="{HOL_HEAD}" stroke="{INK}" stroke-width="12"/>']
    if imprint:                      # Monster Memory: geliehenes Gesicht von innen ({p}im)
        g.append(hollow_imprint(p))
    g.append(f'<g id="{p}gw" opacity="0"><circle cx="-115" cy="-48" r="90" fill="{RED}" opacity=".22"/><circle cx="115" cy="-48" r="90" fill="{RED}" opacity=".22"/></g>'
             f'<g id="{p}pu"><ellipse cx="-115" cy="-48" rx="30" ry="18" fill="{RED}"/><ellipse cx="115" cy="-48" rx="30" ry="18" fill="{RED}"/>'
             '<circle cx="-124" cy="-54" r="6" fill="#fff" opacity=".9"/><circle cx="106" cy="-54" r="6" fill="#fff" opacity=".9"/></g>')
    if crack:
        g.append(f'<path id="{p}ck" d="M-40,-420 L-10,-330 L-60,-250 L-20,-160 L-70,-60 L-30,40 L-80,140 L-40,240 L-90,330 L-60,420" '
                 f'stroke="{INK}" stroke-width="9" fill="none" stroke-linejoin="bevel" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
                 f'<path id="{p}ck2" d="M-60,-250 L-160,-230 L-220,-280 M-30,40 L60,90 L150,70 L220,130" stroke="{INK}" stroke-width="6" fill="none" '
                 f'stroke-dasharray="600" stroke-dashoffset="600"/>')
    g.append('</g></g>')
    return "".join(g)


# ------------------------------------------------------------------ 2. THE WHISPER
WH_SKIN, WH_HAIR, WH_EYE = "#ece8de", "#0d0d12", "#ff2a2a"


def whisper(p):
    """schwebender blasser Kopf ohne Körper, lange glatte schwarze Haare, winzige rote Augen, rätselhafter Blick.
    ids: {p}bd Schweben, {p}hd Kopf, {p}hr Haare, {p}h0..h4 Haarsträhnen, {p}ey Augen"""
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="90" ry="12" fill="#000" opacity=".35"/>', f'<g id="{p}bd"><g id="{p}hd" class="hd">']
    # hair behind the face: straight curtain down to the "chin" and far below
    g.append(f'<g id="{p}hr"><path d="M-128,-760 C-140,-880 140,-880 128,-760 L128,-430 L-128,-430z" fill="{WH_HAIR}" stroke="{INK}" stroke-width="{OL}"/>')
    for k, x in enumerate((-110, -60, 0, 60, 110)):
        g.append(f'<path id="{p}h{k}" d="M{x - 26},-440 L{x + 26},-440 L{x + 4},{-300 - (k % 2) * 50} L{x - 4},{-300 - (k % 2) * 50}z" fill="{WH_HAIR}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    g.append('</g>')
    g.append(f'<ellipse cx="0" cy="-690" rx="96" ry="124" fill="{WH_SKIN}" stroke="{INK}" stroke-width="{OL}"/>')
    # hair parted in the middle, falling straight over the sides of the face
    g.append(f'<path d="M0,-818 C-70,-820 -104,-770 -100,-690 L-104,-520 L-132,-520 L-130,-760 C-126,-840 -40,-858 0,-818z" fill="{WH_HAIR}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<path d="M0,-818 C70,-820 104,-770 100,-690 L104,-520 L132,-520 L130,-760 C126,-840 40,-858 0,-818z" fill="{WH_HAIR}" stroke="{INK}" stroke-width="{OL}"/>')
    g.append(f'<g id="{p}ey">{_glow_eye(-34, -700, 5, WH_EYE)}{_glow_eye(34, -700, 5, WH_EYE)}</g>'
             f'<path d="M-24,-626 Q-4,-618 22,-630" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    g.append('</g></g></g>')
    return "".join(g)


# ------------------------------------------------------------------ 3. THE WRAITH
WR_BODY, WR_BONE, WR_BLUE = "#1c1c25", "#ddd3bb", "#4fd8ff"


def _antler(s):
    main = f"M{s*30},-1100 C{s*90},-1180 {s*190},-1190 {s*250},-1290"
    tines = [f"M{s*110},-1160 C{s*120},-1220 {s*100},-1260 {s*90},-1290",
             f"M{s*175},-1190 C{s*200},-1240 {s*190},-1290 {s*175},-1320",
             f"M{s*160},-1180 C{s*220},-1170 {s*260},-1190 {s*290},-1220",
             f"M{s*70},-1130 C{s*60},-1170 {s*40},-1190 {s*30},-1220"]
    return "".join(_limb(d, WR_BONE, 14 if i == 0 else 9) for i, d in enumerate([main] + tines))


def wraith(p):
    """großer dünner schwarzer Humanoid mit riesigem geschwungenem Geweih, leuchtend blaue Augen, sehr lange Arme"""
    g = [f'<g id="{p}">', _shadow(110)]
    for side, sx in (("ll", -20), ("lr", 20)):
        s = -1 if sx < 0 else 1
        g.append(f'<g id="{p}{side}">{_limb(f"M{sx},-570 L{sx + s*14},-300 L{sx + s*8},-20", WR_BODY, 22)}</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        hx, hy = sx + s * 80, -260
        claws = "".join(_limb(f"M{hx},{hy} L{hx + s*(k*12 - 12)},{hy + 70}", WR_BODY, 5, 3) for k in range(3))
        return f'<g id="{p}{side}">{_limb(f"M{sx},-960 L{sx + s*60},-620 L{hx},{hy}", WR_BODY, 20)}{claws}</g>'
    g.append(arm("al", -50))
    g.append(f'<path d="M-56,-980 Q0,-1000 56,-980 L36,-560 L-36,-560z" fill="{WR_BODY}" stroke="{INK}" stroke-width="{OL}" stroke-linejoin="round"/>')
    g.append(arm("ar", 50))
    g.append(f'<g id="{p}hd" class="hd">{_antler(-1)}{_antler(1)}'
             f'<path d="M-50,-1080 C-50,-1140 50,-1140 50,-1080 L30,-990 Q0,-975 -30,-990z" fill="{WR_BODY}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<g id="{p}ey">{_glow_eye(-20, -1080, 9, WR_BLUE)}{_glow_eye(20, -1080, 9, WR_BLUE)}</g></g>')
    g.append('</g></g>')
    return "".join(g)


# ------------------------------------------------------------------ 4. THE STRAWMAN
ST_SACK, ST_HAT, ST_HAT_B, ST_SHIRT, ST_PATCH, ST_PANTS, ST_STRAW = "#cdb689", "#7a5530", "#4a321b", "#4f5f42", "#8a5a36", "#3e3428", "#e2c565"


def _straw(x, y, s, n=5, down=True):
    return "".join(f'<path d="M{x},{y} l{(k - n//2)*10*s:.0f},{(46 if down else -46) + (k % 2)*12}" stroke="{ST_STRAW}" stroke-width="6" stroke-linecap="round"/>' for k in range(n))


def strawman(p):
    """dünne Vogelscheuche: alter brauner Strohhut, schmaler Körper, lange Arme, rot glühende Augen, einfache Flickenkleidung.
    Extra id: {p}ht Hut"""
    g = [f'<g id="{p}">', _shadow(100)]
    for side, sx in (("ll", -22), ("lr", 22)):
        s = -1 if sx < 0 else 1
        g.append(f'<g id="{p}{side}">{_straw(sx + s*6, -60, s, 4)}{_limb(f"M{sx},-570 L{sx + s*6},-70", ST_PANTS, 26)}</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        hx, hy = sx + s * 110, -420
        return (f'<g id="{p}{side}">{_straw(hx, hy, s)}{_limb(f"M{sx},-860 L{sx + s*70},-640 L{hx},{hy}", ST_SHIRT, 26)}</g>')
    g.append(arm("al", -60))
    g.append(f'<path d="M-64,-880 L64,-880 L52,-560 L-52,-560z" fill="{ST_SHIRT}" stroke="{INK}" stroke-width="{OL}" stroke-linejoin="round"/>'
             f'<rect x="10" y="-760" width="34" height="38" fill="{ST_PATCH}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M14,-756 l8,8 M30,-756 l8,8 M14,-730 l8,-8" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M-56,-600 L56,-600" stroke="{INK}" stroke-width="10"/>'
             + _straw(-30, -890, 1, 4, down=False).replace('stroke-width="6"', 'stroke-width="5"'))
    g.append(arm("ar", 60))
    g.append(f'<g id="{p}hd" class="hd"><circle cx="0" cy="-960" r="78" fill="{ST_SACK}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<path d="M-40,-892 Q0,-880 40,-892" stroke="{INK}" stroke-width="5" fill="none"/>'
             f'<path d="M-36,-918 L-24,-906 L-12,-918 L0,-906 L12,-918 L24,-906 L36,-918" stroke="{INK}" stroke-width="4" fill="none"/>'
             f'<circle cx="-30" cy="-962" r="14" fill="#140a08"/><circle cx="30" cy="-962" r="14" fill="#140a08"/>'
             f'<g id="{p}ey">{_glow_eye(-30, -962, 7, RED)}{_glow_eye(30, -962, 7, RED)}</g>'
             f'<g id="{p}ht"><path d="M-150,-1012 Q0,-1050 150,-1012 Q140,-996 0,-1000 Q-140,-996 -150,-1012z" fill="{ST_HAT}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<path d="M-66,-1018 L-56,-1110 Q0,-1126 56,-1110 L66,-1018z" fill="{ST_HAT}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<path d="M-64,-1040 L64,-1040 L65,-1026 L-65,-1026z" fill="{ST_HAT_B}"/>'
             f'<path d="M30,-1110 l10,-18 M10,-1114 l-6,-16 M112,-1004 l20,10" stroke="{ST_STRAW}" stroke-width="4"/></g></g>')
    g.append('</g></g>')
    return "".join(g)


# ------------------------------------------------------------------ 5. THE PALE GIRL
GI_HEAD, GI_HAIR, GI_DRESS, GI_SKIN = "#f6f6f2", "#0d0d12", "#f0f0ea", "#e4e2da"


def girl(p):
    """blasses Geistermädchen: großer weißer runder Kopf, lange schwarze Haare, kleine schwarze Augen, schlichtes weißes Kleid,
    dünne Arme und Beine. ids: {p}hr Haare"""
    g = [f'<g id="{p}">', _shadow(90)]
    for side, sx in (("ll", -24), ("lr", 24)):
        s = -1 if sx < 0 else 1
        g.append(f'<g id="{p}{side}">{_limb(f"M{sx},-280 L{sx + s*4},-20", GI_SKIN, 12)}</g>')
    g.append(f'<g id="{p}bd">')
    g.append(f'<g id="{p}hr"><path d="M-130,-720 C-140,-860 140,-860 130,-720 L120,-420 Q0,-400 -120,-420z" fill="{GI_HAIR}" stroke="{INK}" stroke-width="{OL}"/></g>')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        return f'<g id="{p}{side}">{_limb(f"M{sx},-555 L{sx + s*26},-440 L{sx + s*30},-330", GI_SKIN, 11)}</g>'
    g.append(arm("al", -44))
    g.append(f'<path d="M-46,-575 Q0,-590 46,-575 L104,-270 Q0,-252 -104,-270z" fill="{GI_DRESS}" stroke="{INK}" stroke-width="{OL}" stroke-linejoin="round"/>')
    g.append(arm("ar", 44))
    g.append(f'<g id="{p}hd" class="hd"><circle cx="0" cy="-700" r="118" fill="{GI_HEAD}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<path d="M-121,-690 C-130,-880 130,-880 121,-690 C104,-740 60,-762 0,-762 C-60,-762 -104,-740 -121,-690z" fill="{GI_HAIR}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<path d="M-118,-708 L-122,-560 L-96,-560 L-100,-700z M118,-708 L122,-560 L96,-560 L100,-700z" fill="{GI_HAIR}" stroke="{INK}" stroke-width="4"/>'
             f'<g id="{p}ey"><circle cx="-38" cy="-690" r="9" fill="{INK}"/><circle cx="38" cy="-690" r="9" fill="{INK}"/></g></g>')
    g.append('</g></g>')
    return "".join(g)


# ------------------------------------------------------------------ 6. THE GRIN
GR_BODY, GR_TEETH = "#121219", "#f6f6f2"


def grin(p):
    """großer schwarzer Schatten-Humanoid mit riesigem weißem unnatürlichem Lächeln und winzigen weißen Augen,
    dünner Körper, lange Arme und Beine. Extra id: {p}sm Lächeln"""
    g = [f'<g id="{p}">', _shadow(110)]
    for side, sx in (("ll", -18), ("lr", 18)):
        s = -1 if sx < 0 else 1
        g.append(f'<g id="{p}{side}">{_limb(f"M{sx},-610 L{sx + s*30},-320 L{sx + s*18},-20", GR_BODY, 20)}</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, sx):
        s = 1 if sx > 0 else -1
        hx, hy = sx + s * 70, -360
        fingers = "".join(_limb(f"M{hx},{hy} L{hx + s*(k*10 - 10)},{hy + 60}", GR_BODY, 5, 3) for k in range(3))
        return f'<g id="{p}{side}">{_limb(f"M{sx},-1020 L{sx + s*90},-700 L{hx},{hy}", GR_BODY, 18)}{fingers}</g>'
    g.append(arm("al", -44))
    g.append(f'<path d="M-50,-1040 Q0,-1056 50,-1040 L30,-600 L-30,-600z" fill="{GR_BODY}" stroke="{INK}" stroke-width="{OL}" stroke-linejoin="round"/>')
    g.append(arm("ar", 44))
    g.append(f'<g id="{p}hd" class="hd"><ellipse cx="0" cy="-1135" rx="74" ry="88" fill="{GR_BODY}" stroke="{INK}" stroke-width="{OL}"/>'
             f'<g id="{p}ey"><circle cx="-26" cy="-1178" r="5" fill="#fff"/><circle cx="26" cy="-1178" r="5" fill="#fff"/></g>'
             f'<g id="{p}sm"><path d="M-80,-1140 Q0,-1030 80,-1140 Q0,-1092 -80,-1140z" fill="{GR_TEETH}" stroke="{INK}" stroke-width="3"/>'
             + "".join(f'<path d="M{x},{-1140 + 18 + (80 - abs(x))*0.18:.0f} L{x},{-1140 + 30 + (80 - abs(x))*0.62:.0f}" stroke="{INK}" stroke-width="3"/>' for x in (-56, -36, -18, 0, 18, 36, 56))
             + '</g></g>')
    g.append('</g></g>')
    return "".join(g)


# ------------------------------------------------------------------ 7. THE CRAWLER (THE LAST NIGHT, ID 005)
CR_HEAD, CR_LEG = "#d9d4c4", "#14141a"
CRAWLER_LEGS = [(-1, 0), (-1, 1), (-1, 2), (1, 0), (1, 1), (1, 2)]


def crawler(p):
    """ungewöhnliche Kreatur: großer runder blasser Kopf, kleine schwarze Augen, sechs sehr lange dünne Spinnenbeine,
    Knie hoch über dem Kopf. ids: {p}bd (Kopf + Beinansatz wippt), {p}hd, {p}ey, {p}g0..g5 Beine (Drehpunkt am Ansatz)"""
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="420" ry="16" fill="#000" opacity=".4"/>']
    for k, (s_, j) in enumerate(CRAWLER_LEGS):
        sx, kx, ky, fx = s_ * (40 + j * 30), s_ * (190 + j * 95), -800 + j * 70, s_ * (230 + j * 120)
        g.append(f'<g id="{p}g{k}">{_limb(f"M{sx},-420 L{kx},{ky} L{fx},-6", CR_LEG, 12, 4)}</g>')
    g.append(f'<g id="{p}bd"><g id="{p}hd" class="hd"><circle cx="0" cy="-470" r="150" fill="{CR_HEAD}" stroke="{INK}" stroke-width="{OL + 1}"/>'
             f'<g id="{p}ey"><ellipse cx="-44" cy="-480" rx="11" ry="16" fill="{INK}"/><ellipse cx="44" cy="-480" rx="11" ry="16" fill="{INK}"/>'
             f'<circle cx="-86" cy="-530" r="6" fill="{INK}"/><circle cx="86" cy="-530" r="6" fill="{INK}"/></g>'
             f'<path d="M-30,-410 L-12,-404 L0,-412 L12,-404 L30,-410" stroke="{INK}" stroke-width="4" fill="none" stroke-linejoin="round"/></g></g>')
    g.append('</g>')
    return "".join(g)


# THE UNDERNEATH (011, Folge 2): man sieht nie den Körper – nur einen schwarzen Spalt im Boden, zwei winzige weiße
# Augen darin und zwei extrem lange graue Arme mit zu vielen Gelenken und weißen Fingerspitzen (designs.json „underneath“).
UN_ARM, UN_ARM_D, UN_TIP = "#6a7186", "#4a5064", "#f6f6f2"
# Gelenke eines Arms (rechte Seite, x wird links gespiegelt): Zickzack, 7 Gelenke, ca. 1000 hoch
UN_JOINTS = [(70, -6), (150, -150), (90, -300), (190, -430), (120, -590), (230, -720), (170, -860), (250, -960)]


def _un_arm(p, side, sx):
    pts = [(sx * x, y) for x, y in UN_JOINTS]
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    o = [f'<g id="{p}{side}">', f'<path d="{d}" stroke="{INK}" stroke-width="34" fill="none" stroke-linejoin="round" stroke-linecap="round"/>',
         f'<path d="{d}" stroke="{UN_ARM}" stroke-width="24" fill="none" stroke-linejoin="round" stroke-linecap="round"/>']
    for x, y in pts[1:-1]:                                   # zu viele Gelenke: dunkle Knoten
        o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{UN_ARM_D}" stroke="{INK}" stroke-width="4"/>')
    hx, hy = pts[-1]
    o.append(f'<g id="{p}f{side}">')                       # Finger: lang, dünn, weiße Spitzen
    for k, ln in enumerate((80, 118, 132, 112, 76)):          # ungleich lang, gekrümmt wie Krallen
        a = math.radians(-128 + k * 19 if sx > 0 else -52 - k * 19)
        fx, fy = hx + math.cos(a) * ln, hy + math.sin(a) * ln
        cx_, cy_ = hx + math.cos(a - 0.5 * sx) * ln * 0.75, hy + math.sin(a - 0.5 * sx) * ln * 0.75
        f = f"M{hx},{hy} Q{cx_:.0f},{cy_:.0f} {fx:.0f},{fy:.0f}"
        o.append(f'<path d="{f}" stroke="{INK}" stroke-width="15" fill="none" stroke-linecap="round"/>'
                 f'<path d="{f}" stroke="{UN_ARM}" stroke-width="8" fill="none" stroke-linecap="round"/>'
                 f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="7" fill="{UN_TIP}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<circle cx="{hx}" cy="{hy}" r="20" fill="{UN_ARM}" stroke="{INK}" stroke-width="5"/></g></g>')
    return "".join(o)


def underneath(p, slit=True, slipper=False):
    """Ursprung = Mitte des Spalts im Boden (0,0). ids: {p}, {p}gap Spalt, {p}ey Augen (Blinzeln), {p}al/{p}ar Arme
    (scaleY 0 am Drehpunkt = ganz im Spalt), {p}fal/{p}far Finger, {p}sl der einzelne Hausschuh (Besonderheit)"""
    g = [f'<g id="{p}">']
    g.append(_un_arm(p, "al", -1) + _un_arm(p, "ar", 1))
    if slit:
        g.append(f'<g id="{p}gap"><path d="M-170,-6 Q0,-40 170,-6 Q0,26 -170,-6z" fill="#000" stroke="{INK}" stroke-width="6"/>'
                 f'<g id="{p}ey"><ellipse cx="-26" cy="-4" rx="9" ry="6" fill="#f6f6f2"/><ellipse cx="26" cy="-4" rx="9" ry="6" fill="#f6f6f2"/></g></g>')
    if slipper:
        g.append(slipper_svg(f"{p}sl", -260, 0))
    g.append('</g>')
    return "".join(g)


def slipper_svg(sid, x, y, s=1.0, wet=True):
    """ein einzelner Kinderhausschuh (Seitenansicht, hellblau, nass) – steht vor jedem Spalt, unter dem er wartet"""
    return (f'<g id="{sid}" transform="translate({x},{y}) scale({s})">'
            f'<path d="M-78,0 L82,0 Q92,-6 84,-14 L-70,-14 Q-84,-8 -78,0z" fill="#e8e2d4" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-72,-14 Q-76,-44 -48,-50 L-10,-52 Q-4,-30 30,-30 L40,-30 Q80,-34 84,-14z" fill="#a9c6e8" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-10,-52 Q14,-34 40,-30" fill="none" stroke="#6f8db3" stroke-width="5"/>'
            f'<circle cx="54" cy="-36" r="9" fill="#f6f6f2" stroke="{INK}" stroke-width="3"/>'
            + (f'<path d="M-90,8 q60,10 190,0" stroke="#7d93ad" stroke-width="6" fill="none" opacity=".7"/>'
               f'<circle cx="-30" cy="-24" r="4" fill="#e8f2ff" opacity=".8"/>' if wet else "") + '</g>')


# THE BRANCH HOUNDS (008, Folge 3): drei magere Hunde aus verflochtenen schwarzen Ästen, je DREI Beine (zwei vorn, eins
# hinten – humpelnder Galopp), KEINE Augen, lange Schnauze mit Moos; der Anführer trägt ein rostiges Halsband mit Marke.
# Seitenansicht, Blick nach rechts (für links: scale(-1,1)). Ursprung = Boden unter der Körpermitte. Schulterhöhe ~400,
# Kopf bis ~470 -> etwa Brusthöhe des Outcast (HEIGHT 760). ids: {p}, {p}bd Rumpf, {p}hd Kopf (Drehpunkt Nacken),
# {p}sn Schnauze (Schnüffeln), {p}l0/{p}l1 Vorderbeine, {p}l2 Hinterbein, {p}tl Schwanz, {p}col Halsband (Anführer).
HD_WOOD, HD_WOOD_L, HD_MOSS, HD_MOSS_L, HD_RUST, HD_TAG = "#17110c", "#5a4129", "#3f6b2c", "#7fa548", "#8a4a22", "#c99a52"
HD_LEGS = {"l0": ((150, -340), [(150, -340), (185, -190), (165, -8)]),
           "l1": ((110, -330), [(110, -330), (90, -180), (122, -8)]),
           "l2": ((-200, -350), [(-200, -350), (-255, -205), (-215, -112), (-232, -8)])}


def _branch(pts, w, twigs=(), col=HD_WOOD, hl=HD_WOOD_L):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    o = (f'<path d="{d}" stroke="{INK}" stroke-width="{w + 8}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{d}" stroke="{hl}" stroke-width="{max(2, w * 0.18):.0f}" fill="none" stroke-linecap="round" opacity=".8" transform="translate(-2,-{w * 0.22:.0f})"/>')
    for x, y, dx, dy in twigs:          # kleine abstehende Zweige
        o += (f'<path d="M{x},{y} l{dx},{dy}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="M{x},{y} l{dx},{dy}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
    return o


def hound(p, leader=False, shade=0):
    """ein Asthund. shade 0..2 macht die Mitläufer leicht heller/dunkler (Rudel bleibt unterscheidbar)."""
    hl = (HD_WOOD_L, "#6b5034", "#4a3522")[shade % 3]
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="300" ry="16" fill="#000" opacity=".45"/>']
    g.append(f'<g id="{p}l2">' + _branch(HD_LEGS["l2"][1], 20, [(-245, -180, -30, 12), (-226, -60, 26, -8)], hl=hl)
             + '<path d="M-232,-8 l-26,6 M-232,-8 l18,6" stroke="#0b0b0e" stroke-width="8" stroke-linecap="round"/></g>')
    g.append(f'<g id="{p}tl">' + _branch([(-250, -370), (-320, -410), (-360, -470)], 10, [(-320, -410, -20, -34), (-345, -446, 22, -24)], hl=hl) + '</g>')
    g.append(f'<g id="{p}bd">')
    # dunkle Körpermasse hinter den Ästen (liest sich als Kreatur, nicht als Strichgerüst)
    g.append('<path d="M-262,-360 Q-130,-418 40,-400 Q150,-392 196,-366 Q176,-312 110,-300 Q-20,-282 -150,-296 Q-236,-312 -262,-360z" fill="#0d0a07" opacity=".82"/>')
    # Rumpf: mehrere verflochtene Äste, dazwischen Lücken (man sieht durch den Körper)
    g.append(_branch([(-250, -360), (-120, -392), (40, -380), (170, -360)], 26, [(-120, -392, -10, -40), (40, -380, 14, -36)], hl=hl))
    g.append(_branch([(-230, -335), (-110, -300), (30, -305), (160, -330)], 18, [(-40, -300, 0, 30)], hl=hl))
    g.append(_branch([(-200, -320), (-60, -360), (90, -310), (180, -350)], 12, hl=hl))
    for x in (-130, -60, 10, 80):                                 # Rippen
        g.append(_branch([(x, -388), (x + 18, -345), (x + 4, -300)], 8, hl=hl))
    g.append('</g>')
    g.append(f'<g id="{p}l1">' + _branch(HD_LEGS["l1"][1], 18, [(92, -190, -26, -12)], hl=hl)
             + '<path d="M122,-8 l24,6 M122,-8 l-14,6" stroke="#0b0b0e" stroke-width="8" stroke-linecap="round"/></g>')
    g.append(f'<g id="{p}l0">' + _branch(HD_LEGS["l0"][1], 20, [(183, -200, 28, -10)], hl=hl)
             + '<path d="M165,-8 l28,6 M165,-8 l-16,6" stroke="#0b0b0e" stroke-width="8" stroke-linecap="round"/></g>')
    # Kopf: Nacken bei (190,-370); lange Schnauze nach rechts, KEINE Augen, Moos auf der Schnauze
    g.append(f'<g id="{p}hd" transform="rotate(14 190 -370)">')                 # Kopf tief (Jagdhaltung)
    g.append('<path d="M176,-352 Q214,-436 292,-454 Q300,-420 268,-402 Q230,-380 206,-340z" fill="#0d0a07" opacity=".85"/>')
    g.append(_branch([(170, -360), (230, -420), (280, -440)], 24, [(250, -436, -6, -40), (268, -440, 10, -34)], hl=hl))
    g.append(f'<g id="{p}sn">' + _branch([(270, -446), (360, -430), (450, -404)], 20, hl=hl)
             + _branch([(275, -420), (360, -405), (440, -396)], 12, hl=hl)
             + f'<path d="M300,-452 q20,-20 44,-6 q24,-14 40,6 q-40,10 -84,0z" fill="{HD_MOSS}" stroke="{INK}" stroke-width="4"/>'
             + f'<path d="M382,-436 q14,-14 30,-2 q-14,8 -30,2z" fill="{HD_MOSS_L}" stroke="{INK}" stroke-width="3"/>'
             + f'<path d="M318,-448 q8,-6 18,-2" stroke="{HD_MOSS_L}" stroke-width="4" fill="none"/>'
             + f'<circle cx="452" cy="-402" r="7" fill="{INK}"/>'
             + ''.join(f'<path d="M{x},-406 l5,12 l5,-12" fill="#d8ccb0" stroke="{INK}" stroke-width="2"/>' for x in (330, 352, 374, 396, 416))
             + f'<path d="M300,-408 l120,6" stroke="{INK}" stroke-width="4"/></g>')     # Maulspalte, keine Augen
    if leader:
        g.append(f'<g id="{p}col"><path d="M196,-410 q-20,40 10,62 q34,-8 44,-58" fill="none" stroke="{INK}" stroke-width="22"/>'
                 f'<path d="M196,-410 q-20,40 10,62 q34,-8 44,-58" fill="none" stroke="{HD_RUST}" stroke-width="13"/>'
                 f'<circle cx="214" cy="-340" r="5" fill="{HD_TAG}" stroke="{INK}" stroke-width="3"/>'
                 f'<g id="{p}tag"><path d="M214,-336 l0,14" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="214" cy="-306" r="17" fill="{HD_TAG}" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="214" y="-300" font-family="Montserrat,Arial" font-weight="900" font-size="15" text-anchor="middle" fill="{INK}">008</text></g></g>')
    g.append('</g></g>')
    return "".join(g)


def hounds(p, eyes=False, pack=False):
    """C.monster("hounds") = der Anführer; pack=True zeichnet das Rudel (Anführer vorn, zwei dahinter versetzt)"""
    if not pack:
        return hound(p, leader=True)
    return (f'<g id="{p}">'
            f'<g transform="translate(-330,-30) scale(.86)">{hound(p + "b", shade=1)}</g>'
            f'<g transform="translate(320,-46) scale(.82)">{hound(p + "c", shade=2)}</g>'
            f'<g>{hound(p + "a", leader=True)}</g></g>')



# ================================================================== THE STATIC (012), Folge 4
ST_GREY = ("#8a909e", "#5c626e", "#b4bac6", "#70768a")
ST_GLOW = "#8ad8ff"
ST_CASE = "#2a2d35"


def _stripes(x0, y0, x1, y1, h=22, seed=1, gap=0.18):
    """Rausch-Streifen in einem Trapez/Rechteck (x0..x1 oben gleich breit), mit Lücken"""
    import random
    r = random.Random(seed)
    o = []
    y = y0
    while y < y1:
        hh = r.choice((h, h * 0.6, h * 1.3))
        if r.random() > gap:
            dx = r.uniform(-14, 14)
            col = r.choice(ST_GREY)
            o.append(f'<rect x="{x0 + dx:.0f}" y="{y:.0f}" width="{x1 - x0:.0f}" height="{hh * .82:.0f}" fill="{col}"/>')
        y += hh
    return "".join(o)


def static_screen(p, x, y, w, h):
    """Bildschirm-Inhalte (übereinander, umschaltbar per Opazität): {p}se Auge, {p}sr Kinderzimmer 1987,
    {p}sl Live-Bild Bootshaus, {p}sg Signal-Radar. {p}nz Rauschen (immer)."""
    cx, cy = x + w / 2, y + h / 2
    o = [f'<clipPath id="{p}scl"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34"/></clipPath><g clip-path="url(#{p}scl)">',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1b2230"/>']
    o.append(f'<g id="{p}nz" opacity=".55">' + "".join(
        f'<rect x="{x}" y="{y + k * 9}" width="{w}" height="4" fill="{("#cfd6e4", "#6b7385", "#a4acbd")[k % 3]}" opacity="{(.5, .25, .4, .15)[k % 4]}"/>'
        for k in range(int(h / 9) + 2)) + '</g>')
    # Auge
    o.append(f'<g id="{p}se"><ellipse cx="{cx}" cy="{cy}" rx="{w*.34:.0f}" ry="{h*.2:.0f}" fill="#eef3ff" stroke="{INK}" stroke-width="7"/>'
             f'<g id="{p}pu"><circle cx="{cx}" cy="{cy}" r="{h*.17:.0f}" fill="{ST_GLOW}" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{h*.08:.0f}" fill="{INK}"/><circle cx="{cx + 12}" cy="{cy - 12}" r="7" fill="#fff"/></g>'
             f'<path id="{p}lid" d="M{cx - w*.36:.0f},{cy} Q{cx},{cy - h*.3:.0f} {cx + w*.36:.0f},{cy}" fill="none" stroke="{INK}" stroke-width="6"/></g>')
    # Kinderzimmer 1987 (blaustichig)
    o.append(f'<g id="{p}sr" opacity="0"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3a4c6a"/>'
             f'<rect x="{x}" y="{y + h*.68:.0f}" width="{w}" height="{h*.32:.0f}" fill="#2a3850"/>'
             f'<rect x="{x + w*.08:.0f}" y="{y + h*.5:.0f}" width="{w*.5:.0f}" height="{h*.22:.0f}" rx="8" fill="#d9e2f2"/>'
             f'<rect x="{x + w*.08:.0f}" y="{y + h*.44:.0f}" width="{w*.14:.0f}" height="{h*.1:.0f}" rx="6" fill="#f2f5fb"/>'
             f'<circle cx="{x + w*.5:.0f}" cy="{y + h*.48:.0f}" r="{h*.06:.0f}" fill="#b08a5a"/><circle cx="{x + w*.5:.0f}" cy="{y + h*.39:.0f}" r="{h*.045:.0f}" fill="#b08a5a"/>'
             f'<rect x="{x + w*.66:.0f}" y="{y + h*.12:.0f}" width="{w*.24:.0f}" height="{h*.28:.0f}" fill="#f2f5fb" stroke="{INK}" stroke-width="3"/>'
             f'<text x="{x + w*.78:.0f}" y="{y + h*.23:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{h*.075:.0f}" fill="#c02a2a">OKT</text>'
             f'<text x="{x + w*.78:.0f}" y="{y + h*.35:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{h*.09:.0f}" fill="{INK}">1987</text>'
             f'<rect x="{x + w*.1:.0f}" y="{y + h*.1:.0f}" width="{w*.3:.0f}" height="{h*.24:.0f}" fill="#9fb8e0" stroke="#2a3850" stroke-width="5"/></g>')
    # Live-Bild: dunkles Bootshaus, kleine Figur mit roter Kapuze, REC
    o.append(f'<g id="{p}sl" opacity="0"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#23303a"/>'
             f'<path d="M{x},{y + h} L{cx - w*.12:.0f},{y + h*.45:.0f} L{cx + w*.12:.0f},{y + h*.45:.0f} L{x + w},{y + h}z" fill="#3a4a52"/>'
             f'<rect x="{cx - w*.12:.0f}" y="{y + h*.25:.0f}" width="{w*.24:.0f}" height="{h*.2:.0f}" fill="#141c22"/>'
             f'<g transform="translate({cx},{y + h*.82:.0f})"><rect x="-8" y="-30" width="16" height="30" fill="#7c1820"/><circle cx="0" cy="-40" r="12" fill="#7c1820"/><circle cx="0" cy="-38" r="7" fill="#e8e8ea"/></g>'
             f'<circle cx="{x + 30}" cy="{y + 30}" r="9" fill="#ff2a2a"/><text x="{x + 46}" y="{y + 38}" font-family="Montserrat" font-weight="900" font-size="22" fill="#fff">REC 03:17</text></g>')
    # Signal-Radar
    o.append(f'<g id="{p}sg" opacity="0"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#06221a"/>'
             + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3aff9a" stroke-opacity=".5" stroke-width="3"/>' for r in (h*.15, h*.3, h*.45))
             + f'<path d="M{cx},{y} V{y + h} M{x},{cy} H{x + w}" stroke="#3aff9a" stroke-opacity=".35" stroke-width="2"/>'
             f'<g id="{p}dot"><circle cx="{cx + w*.12:.0f}" cy="{cy + h*.1:.0f}" r="14" fill="#ff2a2a"/><circle cx="{cx + w*.12:.0f}" cy="{cy + h*.1:.0f}" r="28" fill="none" stroke="#ff2a2a" stroke-width="4"/></g>'
             f'<text x="{cx + w*.12:.0f}" y="{cy + h*.1 + 58:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="#ff5a5a">005</text></g>')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width="14"/></g>')
    return "".join(o)


def static_m(p, screen="eye"):
    """THE STATIC: ca. 1500 hoch (2× Outcast). Ursprung = Füße Mitte.
    ids: {p}ll {p}lr Beine, {p}bd Körper ({p}st Streifen), {p}al {p}ar Arme mit Kabeln, {p}sp1 {p}sp2 Funken,
    {p}hd Kopf (Röhrenfernseher), Bildschirm-Inhalte siehe static_screen, {p}gl Lichthof."""
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="6" rx="230" ry="22" fill="#000" opacity=".5"/>']
    for side, sx in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}"><path d="M{sx*40},-620 L{sx*62},-10 L{sx*112},-10 L{sx*96},10 L{sx*30},10 L{sx*18},-620z" fill="{INK}"/>'
                 + _stripes(sx * 26 - 22 if sx > 0 else -66, -610, sx * 26 + 26 if sx > 0 else -22, -20, 18, seed=3 + sx) + '</g>')
    g.append(f'<g id="{p}bd"><path d="M-150,-1130 L150,-1130 L110,-600 L-110,-600z" fill="{INK}"/>'
             f'<clipPath id="{p}bcl"><path d="M-140,-1122 L140,-1122 L102,-608 L-102,-608z"/></clipPath>'
             f'<g clip-path="url(#{p}bcl)"><g id="{p}st">{_stripes(-160, -1160, 160, -560, 24, seed=7)}</g></g>'
             f'<path d="M-30,-1120 q-20,200 10,520 M40,-1110 q30,240 -6,500" stroke="{INK}" stroke-width="10" fill="none"/></g>')
    for side, sx in (("al", -1), ("ar", 1)):
        sh = sx * 140
        g.append(f'<g id="{p}{side}"><path d="M{sh - sx*16},-1110 L{sh + sx*40},-560 L{sh + sx*76},-560 L{sh + sx*26},-1116z" fill="{INK}"/>'
                 + _stripes(min(sh, sh + sx * 58) - 4, -1090, max(sh, sh + sx * 58) + 4, -580, 16, seed=11 + sx, gap=.3)
                 + f'<path d="M{sh},-1080 q{sx*40},200 {sx*26},420 q{-sx*8},60 {sx*30},150" stroke="{INK}" stroke-width="12" fill="none"/>'
                 f'<path d="M{sh + sx*30},-1060 q{sx*10},260 {sx*44},400" stroke="#1a1d24" stroke-width="8" fill="none"/>'
                 + "".join(f'<g transform="translate({sh + sx*(34 + k*22)},-540) rotate({sx*(k*8 - 8)})"><rect x="-7" y="0" width="14" height="{56 - k*6}" fill="{INK}"/>'
                           f'<rect x="-9" y="{50 - k*6}" width="18" height="16" fill="#c9ccd4" stroke="{INK}" stroke-width="3"/>'
                           f'<path d="M-4,{66 - k*6} v12 M4,{66 - k*6} v12" stroke="#c9ccd4" stroke-width="4"/></g>' for k in range(3))
                 + f'<g id="{p}sp{1 if sx < 0 else 2}" opacity="0"><path d="M{sh + sx*56},-470 l{sx*20},26 l{-sx*14},6 l{sx*26},30" stroke="{ST_GLOW}" stroke-width="6" fill="none"/>'
                 f'<circle cx="{sh + sx*60}" cy="-470" r="18" fill="{ST_GLOW}" opacity=".45"/></g></g>')
    g.append(f'<path d="M-24,-1130 q-6,-20 0,-34 M24,-1130 q6,-20 0,-34 M0,-1130 v-34" stroke="{INK}" stroke-width="12" fill="none"/>')
    g.append(f'<g id="{p}hd"><g id="{p}gl"><circle cx="0" cy="-1330" r="300" fill="{ST_GLOW}" opacity=".12"/></g>'
             f'<path d="M-40,-1500 L-110,-1600 M40,-1500 L120,-1610" stroke="{INK}" stroke-width="9"/><circle cx="-110" cy="-1600" r="9" fill="{INK}"/><circle cx="120" cy="-1610" r="9" fill="{INK}"/>'
             f'<rect x="-200" y="-1505" width="400" height="345" rx="40" fill="{ST_CASE}" stroke="{INK}" stroke-width="10"/>'
             f'<rect x="-200" y="-1505" width="400" height="40" rx="20" fill="#3a3e48"/>'
             f'<rect x="120" y="-1460" width="62" height="270" rx="10" fill="#1e2027" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="151" cy="-1410" r="18" fill="#5a5f6c" stroke="{INK}" stroke-width="5"/><circle cx="151" cy="-1350" r="18" fill="#5a5f6c" stroke="{INK}" stroke-width="5"/>'
             + "".join(f'<rect x="132" y="{-1300 + k*16}" width="38" height="6" fill="{INK}"/>' for k in range(5))
             + f'<rect x="-176" y="-1470" width="282" height="282" rx="38" fill="{INK}"/>'
             + static_screen(p, -168, -1462, 266, 266)
             + f'<rect x="-150" y="-1164" width="40" height="14" fill="{INK}"/><rect x="110" y="-1164" width="40" height="14" fill="{INK}"/></g>')
    g.append('</g>')
    out = "".join(g)
    if screen != "eye":
        out = out.replace(f'<g id="{p}se">', f'<g id="{p}se" opacity="0">').replace(
            f'<g id="{p}s{dict(room="r", live="l", signal="g")[screen]}" opacity="0">', f'<g id="{p}s{dict(room="r", live="l", signal="g")[screen]}">')
    return out

def monster(kind, p, **kw):
    if kind == "crawler":
        return crawler(p)
    if kind == "underneath":
        return underneath(p, **kw)
    if kind == "hounds":
        return hounds(p, **kw)
    if kind == "static":
        return static_m(p, **kw)
    kind = ALIAS.get(kind, kind)
    return {"hollow": hollow, "whisper": whisper, "wraith": wraith, "strawman": strawman, "girl": girl, "grin": grin}[kind](p, **kw)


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
    """THE TIMEKEEPER: geheimnisvolle Sanduhr (Nutzer-Vorgabe), dunkles Holzgestell mit Messing, Glas, rot glühender Sand.
    ids: {p}sw Pendel/Schweben, {p}gl Lichthof, {p}st Sand oben (scaleY, Drehpunkt 0 -20), {p}sb Sand unten (scaleY, Drehpunkt 0 170), {p}ss Sandstrahl"""
    gc = f"{p}gc"
    glass = "M-110,-180 C-110,-90 -20,-50 -14,0 C-20,50 -110,90 -110,180 L110,180 C110,90 20,50 14,0 C20,-50 110,-90 110,-180z"
    g = [f'<g id="{p}sw">', f'<g id="{p}gl" class="glow"><circle cx="0" cy="0" r="230" fill="#ff3a2a" opacity=".10"/></g>']
    g.append(f'<clipPath id="{gc}"><path d="{glass}"/></clipPath><path d="{glass}" fill="#26303f" opacity=".85"/>'
             f'<g clip-path="url(#{gc})"><g id="{p}st"><path d="M-110,-110 L110,-110 L0,-10z" fill="#e0342c"/></g>'
             f'<rect id="{p}ss" x="-4" y="-14" width="8" height="190" fill="#ff5a3a"/>'
             f'<g id="{p}sb"><path d="M-110,180 L110,180 L0,90z" fill="#e0342c"/></g></g>'
             f'<path d="{glass}" fill="none" stroke="#cfe2ff" stroke-width="6" opacity=".9"/>'
             f'<path d="M-80,-160 C-80,-110 -50,-80 -36,-60" stroke="#fff" stroke-width="8" fill="none" opacity=".45" stroke-linecap="round"/>')
    for y in (-206, 182):
        g.append(f'<rect x="-150" y="{y}" width="300" height="26" rx="8" fill="#4a3524" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="-128" y="{y + 9}" width="256" height="8" fill="#c9a24a"/>')
    for x in (-136, 136):
        g.append(f'<rect x="{x - 9}" y="-182" width="18" height="364" fill="#4a3524" stroke="{INK}" stroke-width="5"/>')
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


# ---- THE LAST NIGHT: neue Gegenstände (ab Folge 1 v2). Gleicher Stil: flache Formen, dicke Kontur, Griff unten bei y ~190
def flashlight(p, beam=True):
    """TASCHENLAMPE: schwarzer Griff, gelber Kopf, Lichtkegel nach oben.
    ids: {p}bm Lichtkegel (opacity/scaleY, Drehpunkt 0 -150), {p}lens Linse, {p}bat 3 Akku-Balken {p}b0..b2"""
    g = [f'<g id="{p}">']
    if beam:
        g.append(f'<g id="{p}bm"><path d="M-60,-160 L60,-160 L260,-760 L-260,-760z" fill="#ffe28a" opacity=".22"/>'
                 f'<path d="M-40,-160 L40,-160 L140,-760 L-140,-760z" fill="#fff6cc" opacity=".25"/></g>')
    g.append(f'<rect x="-34" y="-60" width="68" height="290" rx="16" fill="#2a2d38" stroke="{INK}" stroke-width="7"/>'
             + "".join(f'<rect x="-34" y="{y}" width="68" height="10" fill="#151720"/>' for y in (40, 80, 120, 160))
             + f'<path d="M-70,-170 L70,-170 L44,-60 L-44,-60z" fill="#e2b93b" stroke="{INK}" stroke-width="7"/>'
             f'<rect x="-78" y="-186" width="156" height="26" rx="8" fill="#c99d22" stroke="{INK}" stroke-width="6"/>'
             f'<ellipse id="{p}lens" cx="0" cy="-186" rx="66" ry="12" fill="#fff6cc"/>'
             f'<rect x="-16" y="-30" width="32" height="40" rx="6" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
             + "".join(f'<rect id="{p}b{k}" x="-20" y="{196 - k*16}" width="40" height="11" rx="2" fill="#5dff9a"/>' for k in range(3))
             + '</g>')
    return "".join(g)


def keycard(p):
    """SCHLÜSSELMODUL: Labor-Sicherheitskarte am Band, grüner Chip, LED.
    ids: {p}cd Karte (Schwingen, Drehpunkt 0 -230), {p}led grüne LED"""
    return (f'<g id="{p}"><circle cx="0" cy="0" r="220" fill="#5dff9a" opacity=".07" class="glow"/>'
            f'<path d="M-40,-300 Q0,-240 0,-220 Q0,-240 40,-300" stroke="#c0392b" stroke-width="12" fill="none"/>'
            f'<g id="{p}cd"><rect x="-130" y="-200" width="260" height="380" rx="24" fill="#e8ebf2" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-130" y="-200" width="260" height="90" rx="24" fill="#2a2d38"/><rect x="-130" y="-130" width="260" height="20" fill="#2a2d38"/>'
            f'<rect x="-22" y="-232" width="44" height="40" rx="8" fill="#9aa0b0" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="-140" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="#5dff9a">B-7</text>'
            f'<rect x="-90" y="-70" width="90" height="70" rx="10" fill="#d6a92a" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-90,-35 H0 M-45,-70 V0" stroke="{INK}" stroke-width="3"/>'
            f'<circle id="{p}led" cx="70" cy="-40" r="18" fill="#5dff9a" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-90" y="40" width="180" height="14" rx="4" fill="#9aa0b0"/><rect x="-90" y="70" width="120" height="14" rx="4" fill="#9aa0b0"/>'
            f'<path d="M-100,130 H100" stroke="{RED}" stroke-width="10"/>'
            f'<text x="0" y="168" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="17" letter-spacing="1" fill="#2a2d38">ZUGANG ALLE SEKTOREN</text></g></g>')


def tracker(p, dots=(("d", 40, -70),)):
    """ORTUNGSGERÄT: dunkles Handgerät mit Antenne, rundem grünen Radar und rotem Punkt (= wo das Versuchsobjekt WIRKLICH ist).
    ids: {p}sw Radar-Strahl (Rotation um 0 -60), {p}{name} rote Punkte (x/y frei verschiebbar), {p}led Antennen-LED, {p}scr Schirm"""
    rc = f"{p}rc"
    g = [f'<g id="{p}"><circle cx="0" cy="-40" r="230" fill="#ff5a3a" opacity=".06" class="glow"/>',
         f'<path d="M80,-190 L110,-300" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M80,-190 L110,-300" stroke="#4a4f5e" stroke-width="8" stroke-linecap="round"/>'
         f'<circle id="{p}led" cx="112" cy="-306" r="16" fill="{RED}" stroke="{INK}" stroke-width="5"/>',
         f'<rect x="-130" y="-200" width="260" height="440" rx="40" fill="#2a2d38" stroke="{INK}" stroke-width="7"/>'
         f'<rect x="-110" y="-180" width="220" height="250" rx="22" fill="#151720"/>',
         f'<clipPath id="{rc}"><circle cx="0" cy="-60" r="96"/></clipPath>'
         f'<g id="{p}scr"><circle cx="0" cy="-60" r="96" fill="#06140e"/>'
         f'<g clip-path="url(#{rc})"><circle cx="0" cy="-60" r="64" fill="none" stroke="#1f5a3a" stroke-width="3"/>'
         f'<circle cx="0" cy="-60" r="32" fill="none" stroke="#1f5a3a" stroke-width="3"/>'
         f'<path d="M-96,-60 H96 M0,-156 V36" stroke="#1f5a3a" stroke-width="3"/>'
         f'<g id="{p}sw"><path d="M0,-60 L0,-160 A100,100 0 0 1 70,-131z" fill="#5dff9a" opacity=".28"/><path d="M0,-60 L0,-160" stroke="#5dff9a" stroke-width="4"/></g>'
         f'<circle cx="0" cy="-60" r="8" fill="#5dff9a"/>']
    for name, x, y in dots:
        g.append(f'<g id="{p}{name}"><circle cx="{x}" cy="{y}" r="22" fill="{RED}" opacity=".35"/><circle cx="{x}" cy="{y}" r="12" fill="#ff3a2a"/></g>')
    g.append(f'</g><circle cx="0" cy="-60" r="96" fill="none" stroke="{INK}" stroke-width="5"/></g>'
             f'<rect x="-80" y="96" width="60" height="38" rx="10" fill="#4a4f5e" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="20" y="96" width="60" height="38" rx="10" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="-60" y="160" width="120" height="12" rx="4" fill="#151720"/><rect x="-60" y="186" width="120" height="12" rx="4" fill="#151720"/></g>')
    return "".join(g)


UV_VIO, UV_VIO_L = "#b07cf0", "#e6d4ff"


def uv_lamp(p, on=True):
    """UV-LAMPE (ITM-018, Folge 3): kleine Stablampe mit violett leuchtender Röhre, schwarzer Griff mit Laboraufkleber.
    Mittelpunkt (0,0), senkrecht ca. 120x400. ids: {p}gl Lichtschein (schwach!), {p}tb Röhre, {p}sw Schalter, {p}st Aufkleber"""
    g = [f'<g id="{p}">']
    g.append(f'<g id="{p}gl" opacity="{1 if on else 0}"><ellipse cx="0" cy="-110" rx="120" ry="150" fill="{UV_VIO}" opacity=".22"/>'
             f'<ellipse cx="0" cy="-110" rx="62" ry="110" fill="{UV_VIO}" opacity=".35"/></g>')
    g.append(f'<rect x="-34" y="-210" width="68" height="200" rx="30" fill="#2a2140" stroke="{INK}" stroke-width="7"/>')
    g.append(f'<rect id="{p}tb" x="-20" y="-196" width="40" height="172" rx="18" fill="{UV_VIO_L if on else "#4a3f60"}" stroke="{UV_VIO}" stroke-width="5"/>')
    g.append(f'<path d="M-8,-186 V-36" stroke="#fff" stroke-width="5" opacity="{.8 if on else .2}" stroke-linecap="round"/>')
    g.append(f'<rect x="-42" y="-20" width="84" height="26" rx="6" fill="#3a3f4c" stroke="{INK}" stroke-width="6"/>')
    g.append(f'<rect x="-36" y="6" width="72" height="200" rx="14" fill="#16171d" stroke="{INK}" stroke-width="7"/>')
    for y in (150, 172, 194):
        g.append(f'<path d="M-36,{y} H36" stroke="#2a2c36" stroke-width="5"/>')
    g.append(f'<g id="{p}st"><rect x="-30" y="34" width="60" height="70" rx="4" fill="#f1e6b0" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-30,34 h60 v12 h-60z" fill="#ffd23a"/>'
             f'<text x="0" y="74" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="17" fill="{INK}">LAB</text>'
             f'<text x="0" y="96" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="15" fill="#c0140f">03:17</text></g>')
    g.append(f'<rect id="{p}sw" x="24" y="120" width="22" height="34" rx="6" fill="{UV_VIO if on else "#555"}" stroke="{INK}" stroke-width="4"/>')
    g.append('</g>')
    return "".join(g)


def item(kind, p):
    return {"lantern": lantern, "mirror": mirror, "timekeeper": timekeeper, "mask": mask,
            "flashlight": flashlight, "keycard": keycard, "tracker": tracker, "uv_lamp": uv_lamp}[kind](p)
