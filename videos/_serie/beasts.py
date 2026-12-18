"""THE LAST NIGHT – die 20 Monster der festen Datenbank (db20/monsters.json), EINE Zeichnung pro Monster.

Stil: dunkle 2D-Spiel-Illustration, flache Farben, dicke Kontur (OL), Zellschatten (SH) und Kantenlicht (HL),
leuchtende Augen/Kerne. Jede Kreatur hat ihre eigene Silhouette, Palette und eigene Teile für die Bewegung.

draw(key, p) -> SVG-Gruppe mit id=p. Ursprung (0,0) = Boden Mitte; y nach oben negativ. 1 m ~ 500 Einheiten.
Teile (für beast_motion.py): {p}bd Körper, {p}hd Kopf, {p}al/{p}ar Arme, {p}fx Extra, je nach Monster mehr.
PIVOT[key][teil] = Drehpunkt. SIZE[key] = (Breite, Höhe) der Zeichnung für das Einpassen in Kammern.
"""
import math

INK = "#0b0b0e"
OL = 5


def P(d, fill, ol=OL, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{ol}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def SH(d, op=0.28, col=INK):
    return f'<path d="{d}" fill="{col}" opacity="{op}"/>'


def HL(d, col="#ffffff", op=0.22):
    return f'<path d="{d}" fill="{col}" opacity="{op}"/>'


def L(d, col, w, ol=OL, op=1):
    """Glied/Linie mit Kontur"""
    return (f'<path d="{d}" stroke="{INK}" stroke-width="{w + 2 * ol}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')


def ST(d, col, w, op=1):
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'


def eye(cx, cy, r, col, core="#ffffff"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * 3}" fill="{col}" opacity=".18"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 1.8}" fill="{col}" opacity=".35"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{max(1.5, r * 0.4)}" fill="{core}"/>')


def shadow(rx, ry=None):
    return f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry or rx * 0.16}" fill="#000" opacity=".45"/>'


# =================================================================== 01 THE LAUGHING MAN
LM = dict(bone="#e9e2d0", mint="#7fb8a4", mint_d="#5d927f", blk="#14161a", red="#a3242c", tooth="#d9c46a")


def laughing_man(p):
    c = LM
    chk = (f'<pattern id="{p}chk" width="56" height="56" patternUnits="userSpaceOnUse">'
           f'<rect width="56" height="56" fill="{c["mint"]}"/><rect width="28" height="28" fill="{c["bone"]}"/>'
           f'<rect x="28" y="28" width="28" height="28" fill="{c["bone"]}"/></pattern>')
    g = [f'<g id="{p}">', f'<defs>{chk}</defs>', shadow(150)]
    for side, sx in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">'
                 + P(f"M{sx * 22},-540 L{sx * 70},-540 L{sx * 62},-60 L{sx * 30},-60z", f"url(#{p}chk)")
                 + SH(f"M{sx * 22},-540 L{sx * 38},-540 L{sx * 36},-60 L{sx * 30},-60z", .3)
                 # Riesenschuh
                 + P(f"M{sx * 20},-70 Q{sx * 30},-118 {sx * 80},-96 Q{sx * 190},-80 {sx * 200},-30 Q{sx * 200},0 {sx * 150},0 L{sx * 20},0z", c["red"])
                 + HL(f"M{sx * 60},-86 Q{sx * 130},-80 {sx * 170},-50 Q{sx * 120},-66 {sx * 60},-76z", "#fff", .25)
                 + '</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, s):
        return (f'<g id="{p}{side}">' + L(f"M{s * 96},-840 Q{s * 150},-640 {s * 140},-430", c["bone"], 40)
                + L(f"M{s * 96},-840 Q{s * 150},-640 {s * 140},-430", f"url(#{p}chk)", 34)
                + P(f"M{s * 108},-440 Q{s * 150},-460 {s * 176},-420 Q{s * 196},-360 {s * 160},-330 L{s * 150},-300 L{s * 136},-330 L{s * 118},-305 L{s * 112},-340 Q{s * 100},-380 {s * 108},-440z", "#f4f1ea")
                + SH(f"M{s * 112},-340 Q{s * 100},-380 {s * 108},-440 Q{s * 124},-400 {s * 124},-350z", .2) + '</g>')
    g.append(arm("al", -1))
    torso = "M-100,-850 Q0,-880 100,-850 L80,-560 Q0,-530 -80,-560z"
    g.append(P(torso, f"url(#{p}chk)") + SH("M-100,-850 L-80,-560 Q-40,-548 -20,-552 L-30,-850z", .3)
             + P("M-14,-830 L14,-830 L8,-560 L-8,-560z", c["blk"], 3)
             + "".join(f'<circle cx="0" cy="{-790 + k * 70}" r="13" fill="{c["red"]}" stroke="{INK}" stroke-width="4"/>' for k in range(3)))
    g.append(arm("ar", 1))
    # Halskrause (Zickzack)
    ruff = "M-130,-860 " + " ".join(f"L{-130 + k * 26},{-900 if k % 2 else -846}" for k in range(1, 11)) + " L130,-860 Q0,-830 -130,-860z"
    g.append(P(ruff, c["blk"]) + HL("M-110,-870 L110,-870 L100,-880 L-100,-880z", "#fff", .12))
    g.append('</g>')
    # Kopf
    hd = [f'<g id="{p}hd">',
          P("M0,-1090 C92,-1090 104,-1000 98,-950 C90,-880 40,-860 0,-860 C-40,-860 -90,-880 -98,-950 C-104,-1000 -92,-1090 0,-1090z", c["bone"]),
          SH("M-98,-950 C-90,-880 -40,-860 0,-860 C-50,-880 -80,-920 -84,-990 C-90,-1040 -70,-1070 -50,-1080 C-90,-1060 -104,-1000 -98,-950z", .22),
          # Riss in der Schminke
          ST("M40,-1080 L28,-1040 L46,-1010 L30,-970", INK, 3),
          # schwarze Rauten um die Augen (senkrecht)
          P("M-38,-1040 L-22,-1000 L-38,-950 L-54,-1000z", c["blk"], 2),
          P("M38,-1040 L54,-1000 L38,-950 L22,-1000z", c["blk"], 2),
          f'<g id="{p}ey">{eye(-38, -1000, 7, "#ffe27a")}{eye(38, -1000, 7, "#ffe27a")}</g>',
          f'<circle cx="0" cy="-962" r="15" fill="{c["red"]}" stroke="{INK}" stroke-width="4"/>',
          # Grinsen
          f'<g id="{p}mo">' + P("M-70,-930 Q0,-870 70,-930 Q60,-900 0,-890 Q-60,-900 -70,-930z", "#3a0c10", 4)
          + "".join(P(f"M{-56 + k * 14},{-924 + abs(k - 4) * 1.5} l12,0 l-2,14 l-8,0z", c["tooth"], 2) for k in range(9)) + '</g>',
          # Melonenhut, schief
          f'<g transform="rotate(-12 0 -1080)">' + P("M-70,-1080 Q0,-1100 70,-1080 L64,-1086 Q60,-1160 0,-1166 Q-60,-1160 -64,-1086z", c["blk"])
          + P("M-96,-1082 Q0,-1104 96,-1082 Q100,-1070 90,-1068 Q0,-1086 -90,-1068 Q-100,-1070 -96,-1082z", c["blk"])
          + f'<rect x="-62" y="-1098" width="124" height="10" fill="{c["red"]}"/>' + HL("M-40,-1150 Q0,-1160 30,-1150 L20,-1140 Q0,-1146 -36,-1140z", "#fff", .2) + '</g>',
          '</g>']
    g += hd
    g.append('</g>')
    return "".join(g)


# =================================================================== 02 THE TALL ONE
TO = dict(suit="#0f1014", suit_l="#262a33", skin="#9aa0a8", skin_d="#6d737c", tie="#3c4250", glow="#cfe3ff")


def tall_one(p):
    c = TO
    g = [f'<g id="{p}">', f'<defs><linearGradient id="{p}fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["suit"]}"/>'
         f'<stop offset="1" stop-color="{c["suit"]}" stop-opacity="0"/></linearGradient></defs>',
         f'<ellipse cx="0" cy="-20" rx="220" ry="46" fill="#cfd6e2" opacity=".12"/>']
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}"><path d="M{s * 12},-760 L{s * 62},-760 L{s * 56},-40 L{s * 18},-40z" fill="url(#{p}fog)"/>'
                 f'<path d="M{s * 12},-760 L{s * 62},-760 L{s * 60},-300" stroke="{INK}" stroke-width="{OL}" fill="none"/></g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, s):
        hx, hy = s * 150, -470
        fingers = "".join(L(f"M{hx + s * (k * 9 - 12)},{hy + 20} Q{hx + s * (k * 10 - 6)},{hy + 100} {hx + s * (k * 13 - 18)},{hy + 175}", c["skin"], 9, 3)
                          for k in range(4))
        return (f'<g id="{p}{side}">' + L(f"M{s * 74},-1230 Q{s * 120},-1000 {s * 118},-830 L{hx},{hy}", c["suit"], 40)
                + ST(f"M{s * 82},-1200 Q{s * 120},-1000 {s * 112},-840", c["suit_l"], 8)
                + f'<rect x="{hx - 28}" y="{hy - 24}" width="56" height="20" fill="#d8dce2" stroke="{INK}" stroke-width="4" transform="rotate({s * 4} {hx} {hy})"/>'
                + f'<g id="{p}f{side}">{fingers}' + P(f"M{hx - 24},{hy - 6} Q{hx},{hy - 14} {hx + 24},{hy - 6} L{hx + 20},{hy + 40} Q{hx},{hy + 50} {hx - 20},{hy + 40}z", c["skin"], 4) + '</g></g>')
    g.append(arm("al", -1))
    g.append(P("M-80,-1250 Q0,-1272 80,-1250 L62,-830 L70,-740 L-70,-740 L-62,-830z", c["suit"])
             + HL("M40,-1248 L76,-1246 L58,-840 L44,-840z", c["suit_l"], .8)
             + P("M-30,-1262 L0,-1150 L30,-1262z", "#c8ccd2", 4)
             + P("M-8,-1250 L8,-1250 L12,-1160 L0,-1140 L-12,-1160z", c["tie"], 3)
             + ST("M-30,-1262 L-46,-1180 L0,-1140 M30,-1262 L46,-1180 L0,-1140 M0,-1140 L0,-760", INK, 4))
    g.append(arm("ar", 1))
    g.append('</g>')
    g.append(f'<g id="{p}hd">' + P("M-12,-1300 L12,-1300 L14,-1250 L-14,-1250z", c["skin"], 4)
             + P("M0,-1460 C56,-1460 66,-1400 62,-1360 C58,-1316 30,-1296 0,-1296 C-30,-1296 -58,-1316 -62,-1360 C-66,-1400 -56,-1460 0,-1460z", c["skin"])
             + SH("M-62,-1360 C-58,-1316 -30,-1296 0,-1296 C-30,-1310 -44,-1340 -46,-1380 C-48,-1420 -36,-1450 -20,-1456 C-50,-1446 -66,-1400 -62,-1360z", .25)
             + ST("M0,-1458 L0,-1300", c["skin_d"], 3) + HL("M18,-1444 Q44,-1430 48,-1396 Q40,-1420 18,-1436z", "#fff", .3)
             + f'<g id="{p}ey" opacity="0">{eye(-20, -1380, 6, c["glow"])}{eye(20, -1380, 6, c["glow"])}</g></g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 03 THE HOLLOW SISTER
HS = dict(ash="#6c6a72", ash_d="#4d4b53", vio="#3a2a4a", white="#ece6da", candle="#f2c96a")


def hollow_sister(p):
    c = HS
    g = [f'<g id="{p}">', shadow(110, 18), f'<g id="{p}bd" transform="translate(0,-110)">']
    # Rauch am Saum
    g.append(f'<g id="{p}fx">' + "".join(
        f'<path d="M{x},-60 q{dx},40 {dx * 2},90" stroke="{c["ash"]}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".5"/>'
        for x, dx, w in ((-120, -14, 22), (-60, 10, 18), (0, -8, 24), (60, 12, 18), (116, 14, 20))) + '</g>')
    g.append(P("M-70,-820 Q-150,-500 -150,-60 Q0,-20 150,-60 Q150,-500 70,-820z", c["ash"])
             + P("M-20,-700 L-40,-50 Q0,-40 40,-50 L20,-700z", c["vio"], 4)
             + SH("M-70,-820 Q-150,-500 -150,-60 Q-110,-50 -96,-48 Q-120,-500 -50,-800z", .3)
             + HL("M70,-820 Q150,-500 150,-60 Q136,-56 126,-56 Q130,-500 56,-800z", "#fff", .1))
    # Arme gefaltet + Schlüsselkette
    g.append(f'<g id="{p}al">' + P("M-70,-760 Q-110,-600 -40,-560 L-10,-580 Q-60,-610 -40,-740z", c["ash_d"]) + '</g>'
             + f'<g id="{p}ar">' + P("M70,-760 Q110,-600 40,-560 L10,-580 Q60,-610 40,-740z", c["ash_d"])
             + P("M-34,-600 Q0,-620 34,-600 Q30,-560 0,-556 Q-30,-560 -34,-600z", "#a8a4a0", 4) + '</g>'
             + f'<g id="{p}keys">' + ST("M-10,-560 Q-30,-430 0,-380 Q30,-430 10,-560", "#8a8478", 5)
             + "".join(P(f"M{x},{y} l0,34 l8,0 l0,-6 l6,0 l0,-8 l-6,0 l0,-20z", "#b89a50", 2) + f'<circle cx="{x + 4}" cy="{y - 6}" r="8" fill="none" stroke="#b89a50" stroke-width="4"/>'
                       for x, y in ((-22, -470), (-4, -420), (16, -460))) + '</g>')
    g.append('</g>')
    g.append(f'<g id="{p}hd" transform="translate(0,-110)">'
             + P("M-58,-830 Q-90,-930 -60,-1000 Q0,-1040 60,-1000 Q90,-930 58,-830 Q0,-800 -58,-830z", c["white"])     # Kragen/Haube
             + ST("M-30,-820 L-18,-846 L-26,-870", INK, 3)
             + P("M-80,-780 Q-120,-940 -76,-1020 Q0,-1076 76,-1020 Q120,-940 80,-780 Q60,-820 50,-900 Q0,-930 -50,-900 Q-60,-820 -80,-780z", c["ash"])
             # Schleier vor dem Gesicht, darunter Schwärze
             + P("M-48,-990 Q0,-1010 48,-990 L54,-860 Q0,-844 -54,-860z", "#050506", 4)
             + f'<path d="M-50,-992 Q0,-1012 50,-992 L46,-900 Q20,-880 0,-904 Q-24,-882 -46,-900z" fill="#8c8994" opacity=".85" stroke="{INK}" stroke-width="3"/>'
             + ST("M-30,-990 L-28,-910 M0,-1002 L0,-906 M30,-990 L28,-910", "#6c6a72", 3)
             + SH("M-80,-780 Q-120,-940 -76,-1020 Q-60,-1030 -54,-1030 Q-100,-940 -66,-790z", .3)
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 04 THE BROKEN MASCOT (PEPPO)
BM = dict(blue="#8fb3c9", blue_d="#6a8ea5", belly="#e7d9b8", red="#c84f3c", yel="#f2d26b", metal="#5a5f66", metal_l="#9aa0a8")


def broken_mascot(p):
    c = BM
    g = [f'<g id="{p}">', shadow(190)]
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">' + P(f"M{s * 30},-330 L{s * 120},-330 L{s * 116},-60 L{s * 34},-60z", c["blue"])
                 + P(f"M{s * 14},-64 Q{s * 76},-96 {s * 150},-60 Q{s * 166},0 {s * 76},0 Q{s * 10},0 {s * 14},-64z", c["blue_d"])
                 + SH(f"M{s * 30},-330 L{s * 54},-330 L{s * 52},-60 L{s * 34},-60z", .2) + '</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, s):
        return (f'<g id="{p}{side}">' + L(f"M{s * 150},-640 Q{s * 220},-520 {s * 210},-400", c["blue"], 70)
                + P(f"M{s * 176},-420 Q{s * 214},-430 {s * 250},-400 L{s * 262},-340 L{s * 236},-352 L{s * 230},-318 L{s * 206},-336 L{s * 194},-310 L{s * 176},-350z", c["belly"]) + '</g>')
    g.append(arm("al", -1))
    g.append(P("M-170,-700 Q0,-760 170,-700 Q210,-500 150,-330 Q0,-290 -150,-330 Q-210,-500 -170,-700z", c["blue"])
             + P("M-110,-640 Q0,-670 110,-640 Q130,-480 90,-350 Q0,-330 -90,-350 Q-130,-480 -110,-640z", c["belly"])
             # Weste
             + P("M-170,-700 Q-120,-720 -80,-700 L-60,-380 Q-110,-360 -150,-330 Q-210,-500 -170,-700z", c["red"])
             + P("M170,-700 Q120,-720 80,-700 L60,-380 Q110,-360 150,-330 Q210,-500 170,-700z", c["red"])
             + "".join(ST(f"M{s * 100},{y} L{s * 180},{y + 10}", c["yel"], 14) for s in (-1, 1) for y in (-640, -560, -480, -400))
             + P("M60,-640 L140,-640 L140,-600 L60,-600z", "#f4f0e4", 4)
             + f'<text x="100" y="-612" font-family="Montserrat,Arial" font-weight="900" font-size="24" text-anchor="middle" fill="{c["red"]}">PEPPO</text>'
             # Lautsprecher
             + P("M-50,-520 Q0,-540 50,-520 Q60,-470 50,-430 Q0,-414 -50,-430 Q-60,-470 -50,-520z", "#2a2d33", 4)
             + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#555"/>' for x in (-30, -10, 10, 30) for y in (-500, -476, -452))
             + SH("M-170,-700 Q-210,-500 -150,-330 Q-120,-320 -110,-322 Q-170,-500 -140,-700z", .25))
    g.append(arm("ar", 1))
    g.append('</g>')
    hd = [f'<g id="{p}hd">',
          # rechtes Ohr (heil, Bild rechts)
          f'<g id="{p}er">' + P("M110,-900 Q260,-960 270,-820 Q260,-700 130,-730z", c["blue"]) + P("M136,-880 Q230,-910 236,-820 Q226,-750 140,-760z", "#d9a3a8", 3) + '</g>',
          # linkes Ohr abgerissen: Metallgestänge
          L("M-110,-880 L-190,-930 L-230,-860", c["metal"], 12) + L("M-120,-830 L-200,-820", c["metal"], 10)
          + P("M-130,-900 Q-160,-930 -170,-880 Q-150,-850 -126,-860z", c["blue_d"], 4) + f'<circle cx="-230" cy="-860" r="10" fill="{c["metal_l"]}" stroke="{INK}" stroke-width="4"/>',
          f'<g id="{p}sp" opacity="0">' + "".join(ST(f"M-230,-860 l{dx},{dy}", "#ffe27a", 5) for dx, dy in ((-30, -20), (-34, 10), (-10, -34))) + '</g>',
          P("M0,-1020 C130,-1020 150,-900 140,-830 C130,-740 70,-700 0,-700 C-70,-700 -130,-740 -140,-830 C-150,-900 -130,-1020 0,-1020z", c["blue"]),
          SH("M-140,-830 C-130,-740 -70,-700 0,-700 C-80,-720 -116,-780 -120,-860 C-124,-940 -100,-1000 -60,-1014 C-120,-1000 -150,-900 -140,-830z", .22),
          HL("M50,-1000 Q110,-980 124,-920 Q100,-970 50,-990z", "#fff", .3),
          # gutes Auge (Bild rechts)
          f'<circle cx="54" cy="-880" r="30" fill="#f6f2ea" stroke="{INK}" stroke-width="5"/><circle id="{p}pu" cx="58" cy="-876" r="14" fill="{INK}"/><circle cx="64" cy="-884" r="5" fill="#fff"/>',
          # leere Augenhöhle + Auge am Kabel
          f'<ellipse cx="-54" cy="-880" rx="28" ry="30" fill="#0a0a0c" stroke="{INK}" stroke-width="5"/>',
          f'<g id="{p}ey2">' + ST("M-54,-870 Q-70,-800 -60,-740", "#c84f3c", 4) + f'<circle cx="-60" cy="-728" r="22" fill="#f6f2ea" stroke="{INK}" stroke-width="4"/><circle cx="-54" cy="-722" r="10" fill="{INK}"/></g>',
          # Rüssel schlaff
          f'<g id="{p}tr">' + P("M-26,-830 Q-30,-700 -10,-640 Q10,-600 30,-620 Q20,-660 24,-700 Q30,-780 26,-830z", c["blue"])
          + "".join(ST(f"M{-18 + k},{-780 + k * 40} q20,6 40,0", c["blue_d"], 4) for k in range(4)) + '</g>',
          # Maul mit Metallzähnen
          P("M-80,-790 Q-40,-740 -30,-740 L30,-740 Q40,-740 80,-790 Q40,-770 0,-772 Q-40,-770 -80,-790z", "#2a1416", 4),
          "".join(P(f"M{x},-778 l10,0 l-5,16z", c["metal_l"], 2) for x in (-60, -44, 34, 50)),
          '</g>']
    g += hd
    g.append('</g>')
    return "".join(g)


# =================================================================== 05 THE ABOMINATION
AB = dict(skin="#b4a29a", skin_d="#8a7870", bile="#c6e85a", rust="#6b3b2a", bone="#f1ead8")


def abomination(p):
    c = AB
    g = [f'<g id="{p}">', shadow(260)]
    for side, x0, w in (("ll", -150, 90), ("lr", 60, 120)):
        g.append(f'<g id="{p}{side}">' + P(f"M{x0},-420 L{x0 + w},-420 L{x0 + w + 10},-40 L{x0 - 10},-40z", c["skin_d"])
                 + P(f"M{x0 - 30},-60 Q{x0 + w / 2},-90 {x0 + w + 40},-60 L{x0 + w + 50},0 L{x0 - 40},0z", "#6a5852") + '</g>')
    g.append(f'<g id="{p}bd">')
    # kleiner linker Arm (Bild links)
    g.append(f'<g id="{p}al">' + L("M-170,-830 Q-250,-680 -220,-560", c["skin"], 34)
             + P("M-240,-570 L-200,-570 L-196,-520 L-214,-500 L-234,-520z", c["skin_d"], 4) + '</g>')
    # Rumpf, Buckel
    g.append(P("M-190,-820 Q-210,-1040 -40,-1100 Q160,-1140 250,-960 Q300,-800 210,-420 Q0,-380 -160,-420 Q-220,-600 -190,-820z", c["skin"])
             + SH("M-190,-820 Q-220,-600 -160,-420 Q-120,-410 -100,-410 Q-170,-620 -150,-860 Q-140,-1000 -40,-1080 Q-200,-1020 -190,-820z", .28)
             + HL("M60,-1110 Q200,-1080 250,-960 Q200,-1040 80,-1090z", "#fff", .2)
             # Nähte und Fessel am Hals
             + ST("M-60,-700 L60,-660 M-50,-640 l0,-20 M-20,-630 l0,-22 M10,-620 l0,-22 M40,-612 l0,-22", "#5a3f3a", 4)
             + P("M-120,-930 Q0,-980 130,-940 L130,-900 Q0,-940 -120,-890z", c["rust"], 4)
             # leuchtendes Herz
             + f'<g id="{p}hz"><circle cx="-10" cy="-800" r="70" fill="{c["bile"]}" opacity=".22"/>'
             + P("M-50,-830 Q-10,-880 40,-830 Q60,-780 -10,-740 Q-70,-780 -50,-830z", c["bile"], 4)
             + f'<circle cx="-14" cy="-806" r="14" fill="#f4ffd0"/></g>')
    # riesiger rechter Arm (Bild rechts) mit Knochenplatten
    g.append(f'<g id="{p}ar">' + P("M160,-980 Q330,-960 360,-700 Q380,-400 330,-160 Q300,-90 240,-110 Q200,-300 210,-560 Q170,-760 160,-980z", c["skin"])
             + "".join(P(f"M{x},{y} q30,-30 60,-10 q10,40 -20,60 q-36,-10 -40,-50z", c["bone"], 4) for x, y in ((230, -900), (260, -760), (280, -620), (280, -480), (270, -340)))
             + P("M230,-140 L250,-40 L280,-120 L300,-30 L320,-130 L344,-50 L340,-170 Q300,-200 240,-170z", c["bone"], 4)
             + SH("M210,-560 Q200,-300 240,-110 Q220,-100 214,-104 Q180,-300 190,-560z", .3)
             + P("M200,-400 L330,-380 L326,-340 L196,-360z", c["rust"], 4)
             + f'<rect x="250" y="-350" width="60" height="40" fill="#e9e0c8" stroke="{INK}" stroke-width="3" transform="rotate(8 280 -330)"/>'
             + f'<text x="280" y="-324" font-family="Montserrat,Arial" font-weight="900" font-size="15" text-anchor="middle" fill="{INK}" transform="rotate(8 280 -330)">TEST 05</text>'
             + '</g>')
    g.append('</g>')
    # kleiner Kopf, tief und vorn
    g.append(f'<g id="{p}hd">' + P("M-60,-1000 Q-80,-1100 0,-1120 Q90,-1110 80,-1010 Q60,-940 0,-940 Q-50,-950 -60,-1000z", c["skin"])
             + SH("M-60,-1000 Q-50,-950 0,-940 Q-40,-960 -44,-1020 Q-44,-1080 -10,-1116 Q-80,-1100 -60,-1000z", .25)
             + f'{eye(-24, -1040, 9, c["bile"])}'
             # zugewachsenes linkes Auge (Bild rechts)
             + ST("M20,-1048 Q40,-1036 60,-1046", INK, 5) + P("M14,-1060 Q40,-1080 66,-1056 Q56,-1030 30,-1034z", c["skin_d"], 3)
             + P("M-40,-980 Q0,-960 44,-982 Q20,-960 0,-956 Q-24,-960 -40,-980z", "#3a1612", 3)
             + "".join(P(f"M{x},-976 l8,0 l-4,12z", c["bone"], 2) for x in (-30, -12, 6, 24))
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 06 THE NIGHTMARE
NM = dict(blk="#0a0a12", vio="#2b2440", eye="#b07cff", smoke="#3b3550")


def nightmare(p):
    c = NM
    g = [f'<g id="{p}">', f'<defs><radialGradient id="{p}rim" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="{c["vio"]}"/><stop offset="1" stop-color="{c["blk"]}"/></radialGradient></defs>']
    g.append(f'<g id="{p}fx">' + "".join(
        f'<path d="M{x},-40 q{dx},30 {dx * 2.4},{60 + k * 8}" stroke="{c["smoke"]}" stroke-width="{16 - k}" fill="none" stroke-linecap="round" opacity=".7"/>'
        for k, (x, dx) in enumerate(((-170, -20), (-110, 12), (-40, -10), (30, 14), (100, -12), (160, 20)))) + '</g>')
    g.append(f'<g id="{p}bd">')
    g.append(P("M-70,-900 Q-140,-880 -160,-760 Q-190,-400 -220,-40 Q0,-10 220,-40 Q190,-400 160,-760 Q140,-880 70,-900z", f"url(#{p}rim)")
             + ST("M-90,-880 Q-30,-600 -40,-40 M80,-880 Q30,-600 40,-40", "#000", 6, .6)
             + HL("M120,-860 Q170,-700 200,-60 L180,-60 Q150,-700 100,-850z", c["eye"], .14)
             + f'<g id="{p}al">' + L("M-130,-820 Q-200,-600 -170,-440", c["blk"], 44) + L("M-170,-440 l-14,60 M-170,-440 l6,64 M-170,-440 l24,54", c["blk"], 6, 3) + '</g>'
             + f'<g id="{p}ar">' + L("M130,-820 Q200,-600 170,-440", c["blk"], 44) + L("M170,-440 l14,60 M170,-440 l-6,64 M170,-440 l-24,54", c["blk"], 6, 3) + '</g>')
    g.append('</g>')
    g.append(f'<g id="{p}hd">' + P("M-56,-890 Q-70,-1010 0,-1020 Q70,-1010 56,-890 Q0,-870 -56,-890z", c["blk"])
             + f'<g id="{p}hat">' + P("M-180,-990 Q-40,-1030 180,-990 Q200,-970 170,-962 Q0,-996 -170,-962 Q-200,-970 -180,-990z", "#11111a")
             + P("M-80,-1000 Q-96,-1110 -40,-1140 Q-10,-1120 0,-1130 Q40,-1146 80,-1110 Q96,-1060 84,-1000z", "#11111a")
             + HL("M30,-1130 Q76,-1110 80,-1010 L70,-1010 Q66,-1100 30,-1124z", c["eye"], .18)
             + P("M-84,-1010 Q0,-1026 84,-1010 L84,-994 Q0,-1010 -84,-994z", c["vio"], 3) + '</g>'
             + f'<g id="{p}ey">{eye(-20, -940, 5, c["eye"])}{eye(20, -940, 5, c["eye"])}</g>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 07 THE WEEPING GIRL
WG = dict(gown="#d9dde0", gown_d="#aab0b6", hair="#08090c", tear="#20242c", ghost="#9fc4d8")


def weeping_girl(p):
    c = WG
    g = [f'<g id="{p}">', shadow(80, 14), f'<g id="{p}bd" transform="translate(0,-220)">']
    # Füße hängen
    g.append(f'<g id="{p}ft">' + P("M-34,-40 Q-44,0 -30,20 Q-16,16 -16,-40z", "#e6e0da", 4) + P("M34,-40 Q44,0 30,22 Q16,18 16,-40z", "#e6e0da", 4) + '</g>')
    g.append(P("M-60,-560 Q-130,-300 -120,-40 Q-60,-20 -40,-46 Q0,-20 40,-46 Q60,-20 120,-40 Q130,-300 60,-560z", c["gown"])
             + SH("M-60,-560 Q-130,-300 -120,-40 Q-100,-34 -88,-36 Q-104,-300 -40,-550z", .25)
             + ST("M-40,-400 Q-50,-200 -44,-60 M20,-380 Q26,-200 20,-60", c["gown_d"], 4)
             + f'<g id="{p}al">' + L("M-60,-520 Q-96,-400 -90,-280", "#e6e0da", 22) + '</g>'
             + f'<g id="{p}ar">' + L("M60,-520 Q96,-400 90,-280", "#e6e0da", 22) + '</g>')
    g.append('</g>')
    g.append(f'<g id="{p}hd" transform="translate(0,-220)">'
             + P("M-56,-560 Q-60,-680 0,-690 Q60,-680 56,-560z", "#e6e0da", 4)
             # Haare bis zu den Knien, vor dem Gesicht
             + f'<g id="{p}hr">' + P("M-70,-610 Q-84,-720 0,-730 Q84,-720 70,-610 Q96,-400 80,-180 Q60,-160 50,-190 Q40,-160 20,-180 Q0,-150 -20,-180 Q-40,-160 -50,-190 Q-62,-160 -80,-180 Q-96,-400 -70,-610z", c["hair"])
             + "".join(ST(f"M{x},-700 Q{x + 6},-450 {x - 4},-200", "#2a2d36", 3) for x in (-50, -24, 4, 30, 54))
             + HL("M10,-724 Q60,-712 66,-640 Q50,-700 10,-716z", c["ghost"], .25) + '</g>'
             # Spalt mit Tränen
             + f'<g id="{p}tr">' + ST("M-14,-620 L-16,-560 L-12,-500", c["tear"], 6) + ST("M10,-620 L12,-540", c["tear"], 6)
             + f'<circle cx="-12" cy="-470" r="7" fill="{c["tear"]}"/>' + '</g>'
             + f'<g id="{p}ey" opacity="0">{eye(-14, -630, 4, c["ghost"])}{eye(12, -630, 4, c["ghost"])}</g>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 08 THE CRAWLER (aufgerichtet)
CR = dict(plate="#2a2116", ochre="#a8762a", glow="#ff8a2a", mand="#d8c9a0")
CR_SEG = [(-40, -60, 150), (-60, -190, 150), (-50, -330, 145), (-10, -470, 135), (40, -600, 125), (80, -720, 115), (100, -840, 105), (90, -950, 95)]


def crawler(p):
    c = CR
    g = [f'<g id="{p}">', shadow(300, 40)]
    # hinterer Körper liegt am Boden
    g.append(f'<g id="{p}tl">' + "".join(
        P(f"M{x - 70},-10 Q{x},-90 {x + 70},-10z", c["plate"]) + ST(f"M{x - 40},-40 Q{x},-64 {x + 40},-40", c["ochre"], 6)
        for x in (180, 290, 380)) + '</g>')
    legs = []
    for k, (x, y, w) in enumerate(CR_SEG[:-1]):
        for s in (-1, 1):
            lx, ly = x + s * w * 0.55, y
            legs.append(f'<g id="{p}lg{k}{"a" if s < 0 else "b"}">' + L(f"M{lx},{ly} L{lx + s * 110},{ly - 40} L{lx + s * 150},{ly + 90}", c["ochre"], 12, 4) + '</g>')
    g.append(f'<g id="{p}bd">' + "".join(legs))
    for k, (x, y, w) in enumerate(CR_SEG[:-1]):
        g.append(P(f"M{x - w * 0.6},{y + 20} Q{x - w * 0.7},{y - 60} {x},{y - 80} Q{x + w * 0.7},{y - 60} {x + w * 0.6},{y + 20} Q{x},{y + 40} {x - w * 0.6},{y + 20}z", c["plate"])
                 + ST(f"M{x - w * 0.45},{y - 20} Q{x},{y - 54} {x + w * 0.45},{y - 20}", c["ochre"], 7)
                 + HL(f"M{x - w * 0.2},{y - 70} Q{x + w * 0.4},{y - 60} {x + w * 0.5},{y - 10} Q{x + w * 0.3},{y - 44} {x - w * 0.2},{y - 64}z", "#fff", .15)
                 + f'<g class="{p}spr"><circle cx="{x - w * 0.42}" cy="{y - 4}" r="10" fill="{c["glow"]}"/><circle cx="{x - w * 0.42}" cy="{y - 4}" r="20" fill="{c["glow"]}" opacity=".3"/>'
                 f'<circle cx="{x + w * 0.42}" cy="{y - 4}" r="10" fill="{c["glow"]}"/><circle cx="{x + w * 0.42}" cy="{y - 4}" r="20" fill="{c["glow"]}" opacity=".3"/></g>')
    g.append('</g>')
    x, y, w = CR_SEG[-1]
    g.append(f'<g id="{p}hd">' + P(f"M{x - 70},{y + 30} Q{x - 80},{y - 70} {x},{y - 90} Q{x + 80},{y - 70} {x + 70},{y + 30} Q{x},{y + 50} {x - 70},{y + 30}z", c["plate"])
             + f'<g id="{p}ml">' + P(f"M{x - 40},{y + 30} Q{x - 90},{y + 80} {x - 40},{y + 130} Q{x - 50},{y + 80} {x - 14},{y + 40}z", c["mand"], 4) + '</g>'
             + f'<g id="{p}mr">' + P(f"M{x + 40},{y + 30} Q{x + 90},{y + 80} {x + 40},{y + 130} Q{x + 50},{y + 80} {x + 14},{y + 40}z", c["mand"], 4) + '</g>'
             + f'<g id="{p}fu">' + L(f"M{x - 30},{y - 80} Q{x - 120},{y - 220} {x - 200},{y - 200}", c["ochre"], 6, 3)
             + L(f"M{x + 30},{y - 80} Q{x + 120},{y - 230} {x + 210},{y - 190}", c["ochre"], 6, 3) + '</g>'
             + HL(f"M{x - 20},{y - 84} Q{x + 50},{y - 70} {x + 60},{y - 20} Q{x + 30},{y - 60} {x - 20},{y - 78}z", "#fff", .15)
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 09 THE PORCELAIN DOLL
PD = dict(porc="#f4efe8", porc_d="#d8d0c6", cheek="#e8a0a0", eye="#5fa0d8", hair="#b8532e", hair_d="#8a3a1e", dress="#c99aa4", dress_d="#a8788a", lace="#f6f0e6")


def porcelain_doll(p):
    c = PD
    g = [f'<g id="{p}">', shadow(140)]
    g.append(f'<g id="{p}ll">' + L("M-40,-260 L-44,-60", c["porc"], 30) + f'<circle cx="-42" cy="-160" r="18" fill="{c["porc_d"]}" stroke="{INK}" stroke-width="4"/>'
             + P("M-70,-60 Q-44,-80 -16,-60 L-14,-6 Q-44,6 -74,-6z", "#3a2626") + '</g>')
    g.append(f'<g id="{p}lr">' + L("M40,-260 L44,-60", c["porc"], 30) + f'<circle cx="42" cy="-160" r="18" fill="{c["porc_d"]}" stroke="{INK}" stroke-width="4"/>'
             + P("M70,-60 Q44,-80 16,-60 L14,-6 Q44,6 74,-6z", "#3a2626") + '</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, s):
        return (f'<g id="{p}{side}">' + L(f"M{s * 80},-540 L{s * 110},-420 L{s * 100},-320", c["porc"], 26)
                + f'<circle cx="{s * 110}" cy="-420" r="17" fill="{c["porc_d"]}" stroke="{INK}" stroke-width="4"/>'
                + P(f"M{s * 86},-330 Q{s * 120},-334 {s * 116},-290 Q{s * 100},-270 {s * 86},-290z", c["porc"], 4) + '</g>')
    g.append(arm("al", -1))
    g.append(P("M-70,-580 Q0,-600 70,-580 L90,-420 Q200,-300 190,-240 Q0,-200 -190,-240 Q-200,-300 -90,-420z", c["dress"])
             + "".join(P(f"M{x},-246 q20,26 40,0", c["lace"], 3) for x in range(-190, 190, 40))
             + SH("M-90,-420 Q-200,-300 -190,-240 Q-150,-232 -130,-230 Q-150,-320 -60,-420z", .25)
             + ST("M-60,-400 Q-80,-320 -100,-240 M0,-400 L0,-230 M60,-400 Q80,-320 100,-240", c["dress_d"], 4)
             + P("M-80,-590 Q0,-540 80,-590 Q60,-540 0,-530 Q-60,-540 -80,-590z", c["lace"], 4)
             + f'<circle cx="0" cy="-560" r="10" fill="{c["eye"]}" stroke="{INK}" stroke-width="3"/>')
    g.append(arm("ar", 1))
    g.append('</g>')
    curls = "".join(P(f"M{s * x},{y} q{s * 30},20 0,50 q{s * -30},20 0,50", c["hair"], 4) + ST(f"M{s * x},{y + 10} q{s * 16},12 0,30", c["hair_d"], 4)
                    for s in (-1, 1) for x, y in ((100, -760), (116, -680), (96, -620)))
    g.append(f'<g id="{p}hd">' + curls
             + P("M0,-860 C96,-860 112,-790 104,-730 C96,-660 50,-620 0,-620 C-50,-620 -96,-660 -104,-730 C-112,-790 -96,-860 0,-860z", c["porc"])
             + HL("M30,-850 Q90,-830 96,-760 Q80,-820 30,-840z", "#fff", .7)
             + P("M-110,-760 Q-120,-880 0,-890 Q120,-880 110,-760 Q90,-830 40,-844 Q0,-820 -40,-844 Q-90,-830 -110,-760z", c["hair"])
             + P("M60,-880 Q100,-910 120,-870 Q100,-850 70,-856z", "#3a5a8a", 4)
             + f'<ellipse cx="-56" cy="-690" rx="20" ry="12" fill="{c["cheek"]}" opacity=".8"/>'
             # Loch in der linken Wange (Bild rechts)
             + P("M40,-716 L74,-704 L80,-670 L56,-654 L34,-680z", "#050506", 3) + ST("M74,-704 L94,-716 M80,-670 L100,-664 M34,-680 L20,-664", INK, 2)
             + f'<g id="{p}ey"><ellipse cx="-38" cy="-750" rx="22" ry="24" fill="#fff" stroke="{INK}" stroke-width="4"/><circle id="{p}pl" cx="-36" cy="-748" r="13" fill="{c["eye"]}"/>'
             f'<circle cx="-36" cy="-748" r="6" fill="{INK}"/><circle cx="-32" cy="-754" r="3" fill="#fff"/>'
             f'<ellipse cx="38" cy="-750" rx="22" ry="24" fill="#fff" stroke="{INK}" stroke-width="4"/><circle id="{p}pr" cx="40" cy="-748" r="13" fill="{c["eye"]}"/>'
             f'<circle cx="40" cy="-748" r="6" fill="{INK}"/><circle cx="44" cy="-754" r="3" fill="#fff"/></g>'
             + ST("M-60,-784 l10,-8 l10,4 l10,-8 M60,-784 l-10,-8 l-10,4 l-10,-8", INK, 3)
             + P("M-16,-668 Q0,-656 16,-668 Q0,-660 -16,-668z", "#b23a4a", 3)
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 10 THE MIMIC
MI = dict(skin="#cbbfae", skin_d="#8c8478", sac="#ff8fa8", mouth="#1a1716")


def mimic(p):
    c = MI
    g = [f'<g id="{p}">', shadow(110)]
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">' + L(f"M{s * 26},-470 L{s * 44},-260 L{s * 30},-30", c["skin"], 26) + L(f"M{s * 30},-30 l{s * 40},10", c["skin"], 16) + '</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, s):
        return (f'<g id="{p}{side}">' + L(f"M{s * 66},-760 L{s * 110},-640 L{s * 96},-530 L{s * 130},-420", c["skin"], 18)
                + f'<circle cx="{s * 110}" cy="-640" r="9" fill="{c["skin_d"]}"/><circle cx="{s * 96}" cy="-530" r="9" fill="{c["skin_d"]}"/>'
                + "".join(L(f"M{s * 130},-420 l{s * (k * 10 - 10)},{80 + k * 10} l{s * 6},40", c["skin"], 6, 3) for k in range(4)) + '</g>')
    g.append(arm("al", -1))
    g.append(P("M-70,-780 Q0,-800 70,-780 L50,-560 L36,-460 L-36,-460 L-50,-560z", c["skin"])
             + "".join(ST(f"M-40,{y} Q0,{y + 14} 40,{y}", c["skin_d"], 4) for y in (-720, -680, -640, -600))
             + SH("M-70,-780 L-50,-560 L-36,-460 L-20,-460 L-34,-560 L-46,-780z", .25))
    g.append(arm("ar", 1))
    g.append('</g>')
    g.append(f'<g id="{p}hd">' + P("M-18,-800 L18,-800 L22,-760 L-22,-760z", c["skin"], 4)
             + f'<g id="{p}sac"><ellipse cx="0" cy="-796" rx="40" ry="26" fill="{c["sac"]}" opacity=".35"/>'
             + P("M-26,-810 Q0,-776 26,-810 Q20,-786 0,-780 Q-20,-786 -26,-810z", c["sac"], 3) + '</g>'
             + P("M0,-990 C60,-990 70,-930 66,-890 C60,-840 30,-818 0,-818 C-30,-818 -60,-840 -66,-890 C-70,-930 -60,-990 0,-990z", c["skin"])
             + SH("M-66,-890 C-60,-840 -30,-818 0,-818 C-34,-834 -50,-870 -50,-910 C-50,-950 -40,-978 -20,-986 C-60,-976 -70,-930 -66,-890z", .22)
             + f'<g id="{p}mo">' + P("M-26,-870 Q0,-860 26,-870 Q0,-850 -26,-870z", c["mouth"], 3) + '</g>'
             + f'<g id="{p}fc" opacity="0"><circle cx="-20" cy="-920" r="8" fill="#3a3a3a"/><circle cx="20" cy="-920" r="8" fill="#3a3a3a"/>'
             + ST("M-30,-944 l20,-4 M30,-944 l-20,-4", "#3a3a3a", 4) + '</g>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 11 THE HOLLOW DEER (Seitenansicht, Kopf zur Kamera)
HD = dict(fur="#6a5b4a", fur_d="#4a3e32", skull="#e6dcc6", moss="#5f7d3a", glow="#a6ff7a", cloth="#8a3a2a")


def hollow_deer(p):
    c = HD
    g = [f'<g id="{p}">', shadow(320, 36)]
    # Beine (vier, zu lang): hinten-links, hinten-rechts, vorn-links, vorn-rechts
    LEG = {"lb": (220, -520), "lb2": (170, -520), "lf": (-200, -540), "lf2": (-150, -540)}
    for k, (x, y) in LEG.items():
        dark = k.endswith("2")
        col = c["fur_d"] if dark else c["fur"]
        knee = 1 if k.startswith("lb") else -1
        g.append(f'<g id="{p}{k}">' + L(f"M{x},{y} L{x + knee * 30},{y + 260} L{x - knee * 10},-30", col, 22)
                 + P(f"M{x - knee * 10 - 14},-36 L{x - knee * 10 + 14},-36 L{x - knee * 10 + 10},0 L{x - knee * 10 - 12},0z", "#1a1612", 3) + '</g>')
    g.append(f'<g id="{p}bd">')
    g.append(P("M-260,-600 Q-280,-700 -160,-720 Q60,-740 230,-690 Q310,-650 290,-560 Q260,-490 120,-500 Q-60,-480 -200,-500 Q-270,-520 -260,-600z", c["fur"])
             + SH("M-260,-600 Q-270,-520 -200,-500 Q-60,-480 120,-500 Q260,-490 290,-560 Q200,-530 100,-534 Q-80,-520 -220,-540z", .3)
             # offener Brustkorb mit Licht
             + f'<g id="{p}rb"><ellipse cx="-80" cy="-610" rx="120" ry="70" fill="#0a0d06"/>'
             + f'<ellipse id="{p}lt" cx="-80" cy="-610" rx="70" ry="40" fill="{c["glow"]}" opacity=".55"/><circle cx="-80" cy="-610" r="16" fill="#eaffd8"/>'
             + "".join(ST(f"M{x},-676 Q{x + 14},-610 {x},-546", c["skull"], 10) for x in (-170, -130, -90, -50, -10))
             + '</g>'
             + P("M280,-640 Q330,-660 340,-620 Q320,-600 290,-610z", c["fur_d"], 4))
    g.append('</g>')
    # Hals + Schädel (zur Kamera gedreht)
    ant = []
    for s in (-1, 1):
        ant.append(L(f"M{s * 30},-1000 Q{s * 80},-1080 {s * 90},-1190 M{s * 70},-1070 L{s * 150},-1110 M{s * 86},-1140 L{s * 160},-1190 M{s * 88},-1170 L{s * 60},-1240",
                     "#d8ccb0", 12, 4))
        ant.append(P(f"M{s * 72},-1080 q{s * 20},40 {s * 6},90 q{s * -10},-30 {s * -20},-50z", c["moss"], 3))
    ant.append(P("M140,-1110 l10,80 l14,-6 l-8,-76z", c["cloth"], 3))
    g.append(f'<g id="{p}hd">' + L("M-200,-660 Q-230,-800 -180,-900", c["fur"], 90) + '<g transform="translate(-180,0)">'
             + "".join(ant)
             + f'<g id="{p}el">' + P("M-40,-980 Q-110,-1000 -130,-960 Q-90,-940 -44,-956z", c["fur"], 4) + '</g>'
             + f'<g id="{p}er">' + P("M40,-980 Q110,-1000 130,-960 Q90,-940 44,-956z", c["fur"], 4) + '</g>'
             + P("M-50,-1010 Q0,-1040 50,-1010 Q60,-940 30,-880 Q20,-830 0,-820 Q-20,-830 -30,-880 Q-60,-940 -50,-1010z", c["skull"])
             + SH("M-50,-1010 Q-60,-940 -30,-880 Q-20,-830 0,-820 Q-30,-860 -36,-930 Q-40,-990 -24,-1022z", .2)
             + P("M-36,-960 Q-20,-976 -10,-950 Q-20,-930 -34,-940z", "#0a0d06", 3) + P("M36,-960 Q20,-976 10,-950 Q20,-930 34,-940z", "#0a0d06", 3)
             + f'<g id="{p}ey">{eye(-22, -952, 5, c["glow"])}{eye(22, -952, 5, c["glow"])}</g>'
             + P("M-10,-850 L-4,-836 M10,-850 L4,-836", "none", 3)
             + '</g></g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 12 THE DROWNED
DR = dict(brass="#b0843a", brass_d="#7a5a26", kelp="#1d3a34", kelp_l="#2e5a4e", teal="#4fe0d0", chain="#5a5a5a")


def drowned(p):
    c = DR
    g = [f'<g id="{p}">', f'<ellipse id="{p}pd" cx="0" cy="0" rx="200" ry="30" fill="{c["teal"]}" opacity=".18"/>', shadow(130)]
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">' + "".join(L(f"M{s * (30 + k * 12)},-420 Q{s * (50 + k * 6)},-200 {s * (30 + k * 16)},-10", c["kelp"] if k % 2 else c["kelp_l"], 16, 3) for k in range(3)) + '</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, s):
        return (f'<g id="{p}{side}">' + "".join(L(f"M{s * 110},-720 Q{s * (170 + k * 10)},-540 {s * (140 + k * 14)},-380", c["kelp"] if k % 2 else c["kelp_l"], 18, 3) for k in range(3))
                + f'<g class="{p}drip"><circle cx="{s * 150}" cy="-360" r="8" fill="{c["teal"]}" opacity=".8"/></g>' + '</g>')
    g.append(arm("al", -1))
    g.append(P("M-120,-740 Q0,-770 120,-740 Q140,-560 100,-420 Q0,-400 -100,-420 Q-140,-560 -120,-740z", c["kelp"])
             + "".join(ST(f"M{x},-740 Q{x + 14},-580 {x - 6},-420", c["kelp_l"], 8) for x in (-80, -40, 0, 40, 80))
             + ST("M-110,-700 Q0,-640 110,-560 M-100,-520 Q0,-560 110,-680", c["chain"], 10)
             + ST("M-110,-700 Q0,-640 110,-560 M-100,-520 Q0,-560 110,-680", "#8a8a8a", 3))
    g.append(arm("ar", 1))
    g.append('</g>')
    g.append(f'<g id="{p}hd">' + P("M-110,-740 Q0,-770 110,-740 L120,-710 Q0,-690 -120,-710z", c["brass_d"])
             + P("M0,-980 C110,-980 130,-890 124,-830 C118,-760 60,-730 0,-730 C-60,-730 -118,-760 -124,-830 C-130,-890 -110,-980 0,-980z", c["brass"])
             + SH("M-124,-830 C-118,-760 -60,-730 0,-730 C-70,-750 -100,-800 -104,-860 C-108,-920 -90,-960 -60,-976 C-110,-960 -130,-890 -124,-830z", .3)
             + HL("M40,-966 Q100,-946 112,-880 Q90,-940 40,-956z", "#fff", .35)
             # Fenster mit Wasser
             + f'<circle cx="0" cy="-856" r="70" fill="#0b1a1a" stroke="{c["brass_d"]}" stroke-width="16"/>'
             + f'<circle cx="0" cy="-856" r="70" fill="none" stroke="{INK}" stroke-width="4"/>'
             + f'<g id="{p}wt"><path d="M-66,-846 Q-30,-866 0,-846 Q30,-826 66,-846 L60,-806 Q0,-780 -60,-806z" fill="{c["teal"]}" opacity=".5"/></g>'
             + f'<g id="{p}ey">{eye(0, -870, 10, c["teal"])}</g>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{c["brass_d"]}" stroke="{INK}" stroke-width="3"/>' for x, y in ((-96, -900), (96, -900), (-100, -800), (100, -800)))
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 13 THE WIDOW
WI = dict(blk="#0c0b0e", gl="#2c2a33", red="#c41e2e", mask="#efe8e0")


def widow(p):
    c = WI
    g = [f'<g id="{p}">', shadow(360, 40)]
    # Hinterleib hinten oben mit Sanduhr
    g.append(f'<g id="{p}ab">' + P("M-170,-620 Q-200,-820 0,-860 Q200,-820 170,-620 Q120,-500 0,-500 Q-120,-500 -170,-620z", c["blk"])
             + HL("M40,-850 Q160,-820 170,-700 Q140,-800 40,-836z", c["gl"], 1)
             + f'<g id="{p}hg"><path d="M-40,-760 L40,-760 L6,-690 L40,-620 L-40,-620 L-6,-690z" fill="{c["red"]}" stroke="{INK}" stroke-width="4"/>'
             + f'<path d="M-40,-760 L40,-760 L6,-690 L40,-620 L-40,-620 L-6,-690z" fill="{c["red"]}" opacity=".4" transform="translate(0,-690) scale(1.4) translate(0,690)"/></g>'
             + '</g>')
    legs = []
    for k, (ang, ln) in enumerate(((-150, 1), (-120, 1.1), (-60, 1.1), (-30, 1))):
        for s in (-1, 1):
            kx, ky = s * (220 + k * 60), -560 - (1.5 - abs(k - 1.5)) * 90
            fx = s * (300 + k * 50)
            legs.append(f'<g id="{p}g{k}{"a" if s < 0 else "b"}">' + L(f"M{s * 40},-420 L{kx},{ky} L{fx},0", c["blk"], 16, 4)
                        + ST(f"M{s * 40},-420 L{kx},{ky}", c["gl"], 4) + '</g>')
    g.append(f'<g id="{p}bd">' + "".join(legs)
             + P("M-90,-470 Q0,-520 90,-470 Q100,-380 0,-350 Q-100,-380 -90,-470z", c["blk"]) + '</g>')
    g.append(f'<g id="{p}hd">' + P("M-60,-470 Q-66,-560 0,-570 Q66,-560 60,-470 Q50,-400 0,-390 Q-50,-400 -60,-470z", c["mask"])
             + ST("M-36,-490 Q-24,-500 -12,-490 M12,-490 Q24,-500 36,-490", INK, 4)
             + f'<g id="{p}ey">{eye(-24, -486, 4, c["red"])}{eye(24, -486, 4, c["red"])}</g>'
             + ST("M-14,-420 Q0,-428 14,-420", "#7a1a22", 4)
             + f'<g id="{p}vl"><path d="M-80,-580 Q0,-600 80,-580 L96,-380 Q0,-360 -96,-380z" fill="{c["blk"]}" opacity=".55" stroke="{INK}" stroke-width="3"/>'
             + "".join(ST(f"M{x},-590 L{x * 1.2},-370", "#3a3842", 2) for x in (-60, -30, 0, 30, 60))
             + ST("M-90,-520 Q0,-540 90,-520 M-94,-460 Q0,-480 94,-460", "#3a3842", 2) + '</g>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 14 THE SCARECROW
SC = dict(burlap="#b59a6a", burlap_d="#8a7448", straw="#e3c45a", patch="#8a2f26", ember="#ff7a1a", coat="#3b3a2e", coat_l="#545243", pole="#5a4630")


def scarecrow(p):
    c = SC
    g = [f'<g id="{p}">', shadow(120)]
    g.append(f'<g id="{p}pl">' + P("M-14,-1120 L14,-1120 L18,-80 L-18,-80z", c["pole"]) + P("M-200,-830 L200,-830 L200,-800 L-200,-800z", c["pole"]) + '</g>')
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">' + L(f"M{s * 30},-450 L{s * 50},-230 L{s * 36},-20", c["pole"], 14)
                 + "".join(ST(f"M{s * 36},-30 l{s * dx},{dy}", c["straw"], 6) for dx, dy in ((20, 26), (-8, 30), (34, 10))) + '</g>')
    g.append(f'<g id="{p}bd">')

    def arm(side, s):
        return (f'<g id="{p}{side}">' + P(f"M{s * 60},-840 L{s * 230},-830 L{s * 240},-780 L{s * 60},-770z", c["coat"])
                + P(f"M{s * 140},-836 l{s * 40},0 l0,40 l{s * -40},0z", c["patch"], 3)
                + "".join(ST(f"M{s * 236},-806 l{s * dx},{dy}", c["straw"], 6) for dx, dy in ((40, -14), (46, 8), (34, 30), (20, 44))) + '</g>')
    g.append(arm("al", -1))
    g.append(P("M-90,-850 Q0,-870 90,-850 L120,-430 Q0,-410 -120,-430z", c["coat"])
             + P("M-90,-850 L-20,-850 L-6,-420 L-120,-430z", c["coat_l"])
             + P("M30,-640 l60,6 l-4,56 l-60,-6z", c["patch"], 3) + P("M-80,-560 l40,-4 l4,40 l-40,4z", "#6a6a2a", 3)
             + ST("M30,-640 l60,6 l-4,56 l-60,-6z", "#f0d090", 2, .6)
             + "".join(ST(f"M{x},-430 l{dx},40", c["straw"], 6) for x, dx in ((-100, -10), (-60, 6), (-20, -8), (20, 10), (60, -6), (100, 12)))
             + ST("M-118,-470 L118,-470", "#2a2a20", 12))
    g.append(arm("ar", 1))
    g.append('</g>')
    g.append(f'<g id="{p}hd">' + "".join(ST(f"M{x},-860 l{dx},20", c["straw"], 6) for x, dx in ((-50, -16), (-20, 0), (20, 4), (50, 16)))
             + P("M0,-1060 C80,-1060 96,-1000 90,-950 C84,-890 40,-860 0,-860 C-40,-860 -84,-890 -90,-950 C-96,-1000 -80,-1060 0,-1060z", c["burlap"])
             + SH("M-90,-950 C-84,-890 -40,-860 0,-860 C-50,-880 -70,-920 -72,-980 C-72,-1030 -56,-1050 -40,-1056 C-84,-1040 -96,-1000 -90,-950z", .25)
             + ST("M-60,-1020 L60,-1000 M-70,-960 L70,-970 M-40,-900 L50,-910", c["burlap_d"], 3, .7)
             + ST("M-50,-990 l24,24 M-26,-990 l-24,24", INK, 6)                     # X-Naht-Auge
             + f'<g id="{p}ey">{eye(36, -978, 12, c["ember"], "#fff3c0")}</g>'
             + ST("M-56,-920 Q0,-890 56,-920", INK, 5) + "".join(ST(f"M{x},-918 l0,{-16 if k % 2 else 16}", INK, 4) for k, x in enumerate(range(-44, 50, 14)))
             # Strohhut
             + P("M-170,-1040 Q0,-1090 170,-1040 Q180,-1024 160,-1020 Q0,-1060 -160,-1020 Q-180,-1024 -170,-1040z", c["straw"])
             + P("M-80,-1056 Q-90,-1140 -10,-1150 Q80,-1146 84,-1060z", c["straw"])
             + ST("M-160,-1022 l-14,20 M-120,-1030 l-6,22 M140,-1026 l10,22 M100,-1034 l6,22", c["straw"], 5)
             + P("M-84,-1070 Q0,-1086 84,-1070 L84,-1056 Q0,-1072 -84,-1056z", c["patch"], 3)
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 15 THE HORNED KING
HK = dict(iron="#1b1b1f", edge="#4a4a52", glow="#ff8c2a", cape="#5c1a1a", gold="#c9a24a")


def horned_king(p):
    c = HK
    g = [f'<g id="{p}">', shadow(200)]
    g.append(f'<g id="{p}cp">' + P("M-150,-1000 Q-260,-500 -230,-40 L-160,-70 L-120,-20 L-60,-60 L0,-10 L70,-60 L130,-20 L170,-70 L230,-40 Q260,-500 150,-1000z", c["cape"])
             + SH("M-150,-1000 Q-260,-500 -230,-40 L-190,-56 Q-220,-500 -110,-990z", .35) + '</g>')
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">' + P(f"M{s * 20},-500 L{s * 110},-500 L{s * 104},-60 L{s * 28},-60z", c["iron"])
                 + P(f"M{s * 14},-290 L{s * 116},-290 L{s * 110},-220 L{s * 20},-220z", c["edge"], 4)
                 + P(f"M{s * 10},-70 L{s * 130},-70 L{s * 140},0 L{s * 4},0z", c["iron"]) + '</g>')
    g.append(f'<g id="{p}bd">')
    g.append(f'<g id="{p}al">' + P("M-150,-960 L-230,-930 L-250,-600 L-180,-590 L-150,-900z", c["iron"])
             + P("M-250,-1010 Q-180,-1060 -120,-1000 L-140,-900 L-250,-930z", c["edge"]) + '</g>')
    g.append(P("M-150,-990 Q0,-1030 150,-990 L130,-520 Q0,-490 -130,-520z", c["iron"])
             + ST("M0,-1000 L0,-520 M-130,-760 Q0,-720 130,-760 M-136,-640 Q0,-600 136,-640", c["edge"], 6)
             + HL("M70,-1000 L148,-990 L128,-530 L100,-524z", "#fff", .08)
             + ST("M-60,-900 l20,30 l-30,20", "#000", 4, .7))
    # Schwert senkrecht, Spitze am Boden, rechte Hand am Knauf
    g.append(f'<g id="{p}ar"><g id="{p}sw">' + P("M196,-640 L224,-640 L218,-20 L210,0 L202,-20z", "#8a8e98") + ST("M210,-620 L210,-40", "#c8ccd4", 3)
             + P("M150,-660 L270,-660 L266,-640 L154,-640z", c["gold"], 4) + P("M200,-740 L220,-740 L220,-660 L200,-660z", c["iron"], 4)
             + f'<circle cx="210" cy="-752" r="14" fill="{c["gold"]}" stroke="{INK}" stroke-width="4"/></g>'
             + P("M150,-960 L230,-930 L240,-690 L180,-690 L150,-900z", c["iron"]) + P("M250,-1010 Q180,-1060 120,-1000 L140,-900 L250,-930z", c["edge"])
             + P("M176,-720 L246,-720 L246,-670 L176,-670z", c["edge"], 4) + '</g>')
    g.append('</g>')
    horns = "".join(P(f"M{s * 60},-1150 Q{s * 190},-1220 {s * 200},-1110 Q{s * 196},-1040 {s * 130},-1060 Q{s * 170},-1090 {s * 150},-1130 Q{s * 120},-1160 {s * 70},-1110z",
                      "#d8ccb0") + ST(f"M{s * 110},-1180 l{s * 10},20 M{s * 150},-1190 l{s * 4},22 M{s * 180},-1160 l{s * -6},20", "#8a7e60", 4) for s in (-1, 1))
    g.append(f'<g id="{p}hd">' + horns
             + P("M-70,-1000 L-80,-1150 Q0,-1190 80,-1150 L70,-1000 Q0,-980 -70,-1000z", c["iron"])
             + P("M-60,-1180 L-40,-1230 L-20,-1190 L0,-1240 L20,-1190 L40,-1230 L60,-1180z", c["gold"], 4)
             + f'<g id="{p}ey"><rect x="-56" y="-1092" width="112" height="16" fill="{c["glow"]}"/><rect x="-66" y="-1100" width="132" height="32" fill="{c["glow"]}" opacity=".3"/></g>'
             + P("M-60,-1094 L60,-1094 L60,-1090 L-60,-1090z", "none", 3)
             + ST("M0,-1070 L0,-1004 M-30,-1050 L-30,-1010 M30,-1050 L30,-1010", c["edge"], 4)
             + HL("M30,-1176 Q70,-1160 76,-1010 L64,-1010 Q60,-1150 30,-1168z", "#fff", .1)
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 16 THE DOCTOR
DC = dict(leather="#3a2a1e", leather_l="#5a4430", brass="#b8873a", lens="#b6ffc8", apron="#d8d0c0", apron_d="#b0a894")


def doctor(p):
    c = DC
    g = [f'<g id="{p}">', shadow(130)]
    g.append(P("M-110,-720 Q-160,-380 -150,-20 Q0,0 150,-20 Q160,-380 110,-720z", c["leather"])
             + SH("M-110,-720 Q-160,-380 -150,-20 Q-120,-16 -110,-16 Q-130,-380 -80,-710z", .3)
             + P("M-30,-20 L-30,-80 L30,-80 L30,-20z", "#1a120c", 3))
    g.append(f'<g id="{p}bd">')
    g.append(P("M-80,-700 Q0,-720 80,-700 L90,-160 Q0,-140 -90,-160z", c["apron"])
             + ST("M-60,-620 Q-70,-400 -60,-180 M60,-620 Q70,-400 60,-180", c["apron_d"], 4)
             + ST("M-90,-560 L90,-560", c["leather_l"], 10))
    g.append(f'<g id="{p}al">' + L("M-110,-700 Q-170,-520 -150,-380", c["leather"], 50) + P("M-174,-400 Q-150,-420 -126,-400 L-124,-350 Q-150,-336 -176,-350z", "#1a120c", 4) + '</g>')
    g.append(f'<g id="{p}ar">' + L("M110,-700 Q170,-520 160,-400", c["leather"], 50) + P("M134,-420 Q160,-440 186,-420 L186,-370 Q160,-356 134,-370z", "#1a120c", 4)
             + f'<g id="{p}bag">' + P("M90,-370 L240,-370 Q250,-250 230,-230 L100,-230 Q80,-250 90,-370z", "#2a1a10")
             + P("M130,-370 Q160,-420 200,-370", "none", 8) + f'<rect x="150" y="-330" width="30" height="20" fill="{c["brass"]}" stroke="{INK}" stroke-width="3"/>'
             + HL("M200,-366 L236,-366 Q244,-280 230,-240 L220,-240 Q230,-300 200,-366z", "#fff", .12) + '</g></g>')
    g.append('</g>')
    g.append(f'<g id="{p}hd">'
             + P("M-110,-700 Q-130,-880 0,-920 Q130,-880 110,-700 Q60,-720 0,-720 Q-60,-720 -110,-700z", c["leather"])
             + P("M-70,-860 Q0,-900 70,-860 Q80,-780 50,-740 Q0,-726 -50,-740 Q-80,-780 -70,-860z", "#2a1e14")
             # Schnabel (nach unten rechts)
             + f'<g id="{p}bk">' + P("M-30,-790 Q40,-800 60,-770 Q150,-640 160,-600 Q100,-640 20,-730 Q-20,-750 -30,-790z", "#2a1e14")
             + HL("M40,-790 Q120,-680 150,-610 Q110,-660 50,-760z", "#fff", .1) + '</g>'
             + f'<g id="{p}ey"><circle cx="-36" cy="-820" r="26" fill="{c["brass"]}" stroke="{INK}" stroke-width="5"/><circle cx="36" cy="-820" r="26" fill="{c["brass"]}" stroke="{INK}" stroke-width="5"/>'
             + f'{eye(-36, -820, 14, c["lens"])}{eye(36, -820, 14, c["lens"])}</g>'
             # Stethoskop
             + ST("M-60,-720 Q-80,-600 -20,-560 Q30,-540 40,-600 M-20,-560 L-20,-500", "#20201e", 6)
             + f'<circle cx="-20" cy="-490" r="14" fill="#c8ccd4" stroke="{INK}" stroke-width="4"/>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 17 THE MACHINE (Seitenansicht)
MA = dict(grey="#6b7078", grey_d="#474b52", grey_l="#9aa0a8", yel="#f2c230", red="#ff2a2a", cable="#202328")


def machine(p):
    c = MA
    g = [f'<g id="{p}">', shadow(380, 34)]
    for k, x in (("lb", 260), ("lf", -260), ("lb2", 200), ("lf2", -200)):
        dark = k.endswith("2")
        col = c["grey_d"] if dark else c["grey"]
        g.append(f'<g id="{p}{k}">' + L(f"M{x},-480 L{x + 70},-250 L{x - 10},-30", col, 30)
                 + f'<circle cx="{x + 70}" cy="-250" r="22" fill="{c["grey_l"] if not dark else c["grey"]}" stroke="{INK}" stroke-width="4"/>'
                 + P(f"M{x - 50},-30 L{x + 40},-30 L{x + 30},0 L{x - 46},0z", c["cable"]) + '</g>')
    g.append(f'<g id="{p}bd">')
    g.append(P("M-340,-600 L320,-600 Q360,-560 350,-440 L-330,-420 Q-370,-480 -340,-600z", c["grey"])
             + SH("M-330,-420 L350,-440 L350,-470 L-340,-450z", .35) + HL("M-330,-600 L320,-600 L330,-584 L-326,-584z", "#fff", .25)
             + "".join(f'<path d="M{x},-560 l40,0 l-40,90 l-40,0z" fill="{c["yel"]}" opacity=".95"/>' for x in range(-220, 120, 80))
             + P("M-230,-560 L110,-560 L110,-470 L-230,-470z", "none", 4)
             + f'<text x="230" y="-500" font-family="Montserrat,Arial" font-weight="900" font-size="64" text-anchor="middle" fill="{c["grey_l"]}">17</text>'
             + ST("M-300,-440 Q-260,-380 -200,-430 M120,-440 Q170,-380 220,-430", c["cable"], 10)
             + L("M260,-600 L280,-720", c["grey_d"], 8, 3) + f'<circle id="{p}an" cx="280" cy="-726" r="10" fill="{c["red"]}"/>')
    g.append('</g>')
    g.append(f'<g id="{p}hd">' + L("M-300,-560 L-380,-640", c["grey_d"], 40)
             + P("M-560,-720 L-360,-720 Q-330,-680 -340,-600 L-560,-590 Q-590,-650 -560,-720z", c["grey"])
             + HL("M-556,-716 L-364,-716 L-360,-704 L-552,-704z", "#fff", .3)
             + P("M-550,-680 L-370,-680 L-370,-640 L-550,-640z", "#120608", 4)
             + f'<g id="{p}sc"><rect x="-540" y="-672" width="60" height="24" fill="{c["red"]}"/><rect x="-550" y="-680" width="80" height="40" fill="{c["red"]}" opacity=".35"/></g>'
             + f'<g id="{p}cone" opacity="0"><path d="M-550,-660 L-1100,-900 L-1100,-420z" fill="{c["red"]}" opacity=".18"/></g>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 18 THE GRINNER
GR = dict(skin="#e8e4dc", skin_d="#b8b4ac", gown="#7c8590", gown_d="#5c6470", eye="#14161a")


def grinner(p):
    c = GR
    g = [f'<g id="{p}">', shadow(120)]
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">' + L(f"M{s * 34},-380 L{s * 50},-200 L{s * 40},-20", c["skin"], 26) + L(f"M{s * 40},-20 l{s * 36},6", c["skin"], 18) + '</g>')
    g.append(f'<g id="{p}bd" transform="rotate(8 0 -380)">')

    def arm(side, s):
        return (f'<g id="{p}{side}">' + L(f"M{s * 80},-700 Q{s * 140},-450 {s * 120},-200", c["skin"], 22)
                + "".join(L(f"M{s * 120},-200 l{s * (k * 8 - 12)},{70 + k * 6}", c["skin"], 6, 3) for k in range(4)) + '</g>')
    g.append(arm("al", -1))
    g.append(P("M-90,-720 Q0,-750 90,-720 L110,-360 Q0,-340 -110,-360z", c["gown"])
             + SH("M-90,-720 L-110,-360 L-80,-356 L-60,-716z", .3) + ST("M-40,-700 L-50,-370 M30,-700 L40,-370", c["gown_d"], 4)
             + P("M90,-450 l30,0 l0,26 l-30,0z", "#e0f0ff", 3))
    g.append(arm("ar", 1))
    g.append('</g>')
    g.append(f'<g id="{p}hd" transform="translate(40,10)">' + L("M0,-740 L0,-790", c["skin"], 30)
             + P("M0,-990 C90,-990 104,-910 98,-860 C92,-800 50,-770 0,-770 C-50,-770 -92,-800 -98,-860 C-104,-910 -90,-990 0,-990z", c["skin"])
             + SH("M-98,-860 C-92,-800 -50,-770 0,-770 C-60,-790 -80,-830 -82,-890 C-84,-940 -66,-976 -40,-986 C-90,-970 -104,-910 -98,-860z", .2)
             + HL("M30,-980 Q84,-960 90,-900 Q70,-950 30,-970z", "#fff", .5)
             + f'<g id="{p}ey"><circle cx="-38" cy="-890" r="26" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="38" cy="-890" r="26" fill="#fff" stroke="{INK}" stroke-width="4"/>'
             + f'<circle cx="-36" cy="-888" r="9" fill="{c["eye"]}"/><circle cx="36" cy="-888" r="9" fill="{c["eye"]}"/></g>'
             + f'<g id="{p}mo">' + P("M-96,-850 Q0,-760 96,-850 Q80,-810 0,-800 Q-80,-810 -96,-850z", "#2a0c0e", 4)
             + "".join(P(f"M{x},{-846 + (x / 96) ** 2 * 6 + 14} l9,0 l-4,-14z", "#f4f0e0", 2) for x in range(-84, 84, 11))
             + "".join(P(f"M{x},{-814 + (x / 96) ** 2 * 6} l9,0 l-4,12z", "#f4f0e0", 2) for x in range(-70, 70, 11)) + '</g>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 19 THE RAVEN
RV = dict(blk="#0e1220", sheen="#2b3a5c", bone="#e8dcc0", gold="#f2c230")


def raven(p):
    c = RV
    g = [f'<g id="{p}">', shadow(160)]
    for side, s in (("ll", -1), ("lr", 1)):
        g.append(f'<g id="{p}{side}">' + L(f"M{s * 30},-360 L{s * 40},-60", "#3a3020", 14)
                 + "".join(L(f"M{s * 40},-60 l{s * dx},50", "#3a3020", 8, 3) for dx in (-30, 0, 34)) + '</g>')
    g.append(f'<g id="{p}bd">')

    def wing(side, s):
        feathers = "".join(P(f"M{s * (110 + k * 28)},{-860 + k * 40} L{s * (150 + k * 30)},{-200 + k * 26} L{s * (126 + k * 28)},{-230 + k * 26}z", c["blk"] if k % 2 else "#121830", 3) for k in range(6))
        return (f'<g id="{p}{side}">' + P(f"M{s * 60},-900 Q{s * 300},-900 {s * 320},-500 Q{s * 300},-200 {s * 220},-160 Q{s * 150},-400 {s * 80},-480z", c["blk"])
                + feathers + HL(f"M{s * 100},-890 Q{s * 260},-880 {s * 300},-560 Q{s * 240},-820 {s * 100},-870z", c["sheen"], .8)
                + L(f"M{s * 200},-300 l{s * 20},80 M{s * 200},-300 l{s * -6},86 M{s * 200},-300 l{s * 40},60", c["bone"], 6, 3) + '</g>')
    g.append(wing("al", -1))
    g.append(P("M-110,-880 Q0,-920 110,-880 Q130,-600 90,-360 Q0,-340 -90,-360 Q-130,-600 -110,-880z", c["blk"])
             + "".join(P(f"M{x},{y} q14,40 28,0", "#121830", 3) for x in (-60, -30, 0, 30) for y in (-780, -700, -620)))
    g.append(wing("ar", 1))
    g.append('</g>')
    g.append(f'<g id="{p}hd">' + P("M-90,-880 Q-110,-1000 -30,-1040 Q40,-1060 80,-1000 Q100,-940 70,-880z", c["blk"])
             + HL("M10,-1040 Q70,-1030 84,-980 Q60,-1020 10,-1030z", c["sheen"], 1)
             # Schädelschnabel
             + f'<g id="{p}bk">' + P("M-60,-980 Q0,-1010 50,-980 Q40,-900 10,-760 Q0,-740 -6,-760 Q-30,-900 -60,-980z", c["bone"])
             + ST("M-20,-930 Q0,-880 6,-780", "#b8ac90", 4) + '</g>'
             + f'<g id="{p}ey">{eye(-40, -970, 9, c["gold"])}{eye(40, -970, 9, c["gold"])}{eye(0, -1010, 8, c["gold"])}</g>'
             + '</g>')
    g.append('</g>')
    return "".join(g)


# =================================================================== 20 THE FORGOTTEN
FG = dict(blk="#050507", smoke="#1a1a22", smoke_l="#2a2a36", eye="#eef2f6", core="#7a1a1a", mask="#e8e4dc")
FG_EYES = [(-290, -1100, 16), (260, -1150, 15), (-360, -760, 18), (340, -820, 16), (-200, -1320, 13), (180, -1340, 13),
           (-380, -420, 14), (380, -480, 14), (-170, -600, 12), (190, -620, 13), (40, -1240, 11), (-60, -1400, 10)]


def forgotten(p):
    c = FG
    g = [f'<g id="{p}">', f'<defs><radialGradient id="{p}g" cx=".5" cy=".55" r=".55"><stop offset="0" stop-color="{c["smoke_l"]}"/>'
         f'<stop offset=".7" stop-color="{c["smoke"]}"/><stop offset="1" stop-color="{c["blk"]}"/></radialGradient></defs>']
    g.append(f'<g id="{p}rt">' + "".join(L(f"M{x},-60 Q{x + dx},-20 {x + dx * 2},0", c["smoke"], 22, 4) for x, dx in ((-420, -60), (-260, -40), (-80, -20), (100, 30), (280, 50), (430, 70))) + '</g>')
    g.append(f'<g id="{p}bd">' + P("M0,-1500 C380,-1500 520,-1200 500,-800 C490,-400 460,-120 380,-40 Q0,0 -380,-40 C-460,-120 -490,-400 -500,-800 C-520,-1200 -380,-1500 0,-1500z", f"url(#{p}g)")
             + "".join(ST(f"M{x},{y} q{dx},60 {dx * 2},140", c["blk"], 18, .6) for x, y, dx in ((-380, -1200, -30), (380, -1100, 30), (-300, -500, -20), (320, -440, 20), (0, -300, 0)))
             + f'<g id="{p}co"><circle cx="0" cy="-520" r="120" fill="{c["core"]}" opacity=".35"/><circle cx="0" cy="-520" r="40" fill="{c["core"]}" opacity=".7"/></g>'
             + '</g>')
    eyes = []
    for k, (x, y, r) in enumerate(FG_EYES):
        eyes.append(f'<g id="{p}e{k}"><ellipse cx="{x}" cy="{y}" rx="{r * 2.6}" ry="{r * 1.4}" fill="{c["eye"]}" stroke="{INK}" stroke-width="3"/>'
                    f'<circle cx="{x}" cy="{y}" r="{r * 0.8}" fill="{INK}"/></g>')
    g.append(f'<g id="{p}eyes">' + "".join(eyes) + '</g>')
    g.append(f'<g id="{p}hd">' + P("M0,-1060 C120,-1060 140,-960 130,-890 C120,-800 60,-760 0,-760 C-60,-760 -120,-800 -130,-890 C-140,-960 -120,-1060 0,-1060z", c["mask"])
             + SH("M-130,-890 C-120,-800 -60,-760 0,-760 C-70,-790 -100,-840 -104,-910 C-108,-980 -90,-1040 -60,-1054 C-120,-1040 -140,-960 -130,-890z", .25)
             + ST("M20,-1060 L4,-990 L30,-930 L10,-860 L24,-780", INK, 5)
             + P("M-80,-940 Q-50,-966 -20,-940 Q-50,-920 -80,-940z", INK, 3) + P("M80,-940 Q50,-966 20,-940 Q50,-920 80,-940z", INK, 3)
             + f'<g id="{p}ey">{eye(-50, -940, 6, "#ffffff")}{eye(50, -940, 6, "#ffffff")}</g>'
             + P("M-40,-830 Q0,-850 40,-830 Q0,-820 -40,-830z", INK, 3)
             + '</g>')
    g.append('</g>')
    return "".join(g)


FUNCS = dict(laughing_man=laughing_man, tall_one=tall_one, hollow_sister=hollow_sister, broken_mascot=broken_mascot,
             abomination=abomination, nightmare=nightmare, weeping_girl=weeping_girl, crawler=crawler,
             porcelain_doll=porcelain_doll, mimic=mimic, hollow_deer=hollow_deer, drowned=drowned, widow=widow,
             scarecrow=scarecrow, horned_king=horned_king, doctor=doctor, machine=machine, grinner=grinner,
             raven=raven, forgotten=forgotten)

# (Breite, Höhe) der Zeichnung inkl. Hut/Geweih, für das Einpassen
SIZE = dict(laughing_man=(420, 1170), tall_one=(380, 1470), hollow_sister=(320, 1190), broken_mascot=(540, 1030),
            abomination=(680, 1130), nightmare=(460, 1150), weeping_girl=(220, 960), crawler=(640, 1080),
            porcelain_doll=(400, 900), mimic=(300, 1000), hollow_deer=(760, 1250), drowned=(420, 990),
            widow=(1000, 900), scarecrow=(480, 1160), horned_king=(520, 1250), doctor=(420, 930),
            machine=(1200, 760), grinner=(320, 1000), raven=(660, 1060), forgotten=(1040, 1510))

# Drehpunkte der Teile
PIVOT = dict(
    laughing_man=dict(hd=(0, -880), al=(-96, -840), ar=(96, -840), bd=(0, -540), ll=(-46, -540), lr=(46, -540)),
    tall_one=dict(hd=(0, -1290), al=(-74, -1230), ar=(74, -1230), bd=(0, -760)),
    hollow_sister=dict(hd=(0, -930), bd=(0, -130), al=(-70, -870), ar=(70, -870)),
    broken_mascot=dict(hd=(0, -720), al=(-150, -640), ar=(150, -640), bd=(0, -330), tr=(0, -830), er=(130, -840), ll=(-75, -330), lr=(75, -330)),
    abomination=dict(hd=(0, -960), al=(-170, -830), ar=(170, -940), bd=(0, -420)),
    nightmare=dict(hd=(0, -900), al=(-130, -820), ar=(130, -820), bd=(0, -40)),
    weeping_girl=dict(hd=(0, -780), bd=(0, -260), hr=(0, -920)),
    crawler=dict(hd=(90, -900), bd=(0, -40), ml=(50, -920), mr=(130, -920)),
    porcelain_doll=dict(hd=(0, -620), al=(-80, -540), ar=(80, -540), bd=(0, -260)),
    mimic=dict(hd=(0, -800), al=(-66, -760), ar=(66, -760), bd=(0, -470), ll=(-26, -470), lr=(26, -470)),
    hollow_deer=dict(hd=(-200, -660), bd=(0, -560), lb=(220, -520), lf=(-200, -540), lb2=(170, -520), lf2=(-150, -540)),
    drowned=dict(hd=(0, -740), al=(-110, -720), ar=(110, -720), bd=(0, -420)),
    widow=dict(hd=(0, -420), bd=(0, -420), ab=(0, -560)),
    scarecrow=dict(hd=(0, -860), al=(-60, -810), ar=(60, -810), bd=(0, -430)),
    horned_king=dict(hd=(0, -1000), al=(-150, -960), ar=(150, -960), bd=(0, -500), cp=(0, -1000)),
    doctor=dict(hd=(0, -720), al=(-110, -700), ar=(110, -700), bd=(0, -160)),
    machine=dict(hd=(-340, -600), bd=(0, -420), lb=(260, -480), lf=(-260, -480), lb2=(200, -480), lf2=(-200, -480)),
    grinner=dict(hd=(40, -760), al=(-80, -700), ar=(80, -700), bd=(0, -380)),
    raven=dict(hd=(0, -880), al=(-60, -900), ar=(60, -900), bd=(0, -360)),
    forgotten=dict(hd=(0, -900), bd=(0, -40)),
)


# horizontale Mitte der Zeichnung (für das Einpassen), wenn sie nicht bei x=0 liegt
CX = dict(machine=-170, hollow_deer=-20, crawler=40)


def draw(key, p):
    return FUNCS[key](p)


def fitted(key, p, cx, base, w, h):
    """Zeichnung so skaliert, dass sie in (w, h) passt, Füße bei (cx, base), Mitte bei cx. Gibt (svg, scale)."""
    bw, bh = SIZE[key]
    s = min(w / bw, h / bh)
    return (f'<g transform="translate({cx - CX.get(key, 0) * s:.1f},{base}) scale({s:.4f})">{draw(key, p)}</g>', s)
