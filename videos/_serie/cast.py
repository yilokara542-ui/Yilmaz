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
    "timekeeper": dict(name="THE TIMEKEEPER", de="DER ZEITWÄCHTER", ability="HÄLT DIE ZEIT AN. DREIMAL.", accent="#e8be55"),
    "mask": dict(name="THE FORGOTTEN MASK", de="DIE VERGESSENE MASKE", ability="MACHT DICH UNSICHTBAR. FAST.", accent="#b07cf0"),
}

PIVOT = {
    "hollow": {"hd": (0, -1125), "al": (-52, -1062), "ar": (52, -1062), "ll": (-18, -620), "lr": (18, -620), "bd": (0, -620)},
    "whisper": {"hd": (0, -690), "bd": (0, -690), "hr": (0, -760)},
    "wraith": {"hd": (0, -1000), "al": (-50, -960), "ar": (50, -960), "ll": (-20, -570), "lr": (20, -570), "bd": (0, -570)},
    "strawman": {"hd": (0, -890), "al": (-60, -860), "ar": (60, -860), "ll": (-22, -570), "lr": (22, -570), "bd": (0, -570), "ht": (0, -1010)},
    "girl": {"hd": (0, -590), "al": (-44, -555), "ar": (44, -555), "ll": (-24, -280), "lr": (24, -280), "bd": (0, -280), "hr": (0, -760)},
    "grin": {"hd": (0, -1050), "al": (-44, -1020), "ar": (44, -1020), "ll": (-18, -610), "lr": (18, -610), "bd": (0, -610), "sm": (0, -1110)},
}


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


def hollow_face(p, crack=True):
    """Nahaufnahme: glatter weißer Kopf ohne Gesicht, Mitte (0,0), ca. 600x840; darunter Anzug + Krawatte.
    ids: {p}br Atmen, {p}hd Kopf, {p}pu rote Augen (verschieben = Blick folgt), {p}gw Augenglühen, {p}ck/{p}ck2 Risse (stroke-dasharray)"""
    g = [f'<g id="{p}br"><path d="M-260,420 Q0,370 260,420 L420,1100 L-420,1100z" fill="{HOL_SUIT}" stroke="{INK}" stroke-width="10"/>'
         f'<path d="M-90,400 L0,700 L90,400z" fill="{HOL_SHIRT}" stroke="{INK}" stroke-width="8"/>'
         f'<path d="M-22,420 L22,420 L32,640 L0,700 L-32,640z" fill="{INK}"/>'
         f'<rect x="-42" y="300" width="84" height="140" fill="{HOL_HEAD}" stroke="{INK}" stroke-width="10"/>'
         f'<g id="{p}hd"><ellipse cx="0" cy="0" rx="300" ry="420" fill="{HOL_HEAD}" stroke="{INK}" stroke-width="12"/>']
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


def monster(kind, p, **kw):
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
