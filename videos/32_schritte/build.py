#!/usr/bin/env python3
"""Video 32 „10.000 Schritte?“ – erstes Video nach Viral-Feedback (Titel ab Sek. 0, Teaser, Quelle, Loop) – Format D „Strichmännchen-Mythos“ (Skill 11c).

Zeiten aus assets/words.json (wortgenau, inkl. eingefügter Gag-Pausen). Aufruf: python3 build.py
"""
import json, re, html, os, sys, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../branding/strich"))
from strich import *  # noqa

W = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
VO_END = W[-1]["e"]
TOTAL = round(max(VO_END + 1.5, 61.0), 2)   # Nachlauf, mind. > 60 s (Skill 11c)
T = []
SCENES = []


def tw(c):
    T.append(c)


def ws(prefix, after=0.0):
    for w in W:
        if w["s"] >= after - 1e-6 and re.sub(r"[^\wäöüÄÖÜß]", "", w["t"]).lower().startswith(prefix.lower()):
            return w["s"]
    raise KeyError(prefix)


def pop(sel, t, frm=0.8, dur=0.16):
    tw(f'tl.fromTo("{sel}",{{opacity:0,scale:{frm},transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:{dur},ease:"back.out(2)"}},{t:.3f});')


def show(sel, t):
    tw(f'tl.set("{sel}",{{opacity:1}},{t:.3f});')


def hide(sel, t):
    tw(f'tl.set("{sel}",{{opacity:0}},{t:.3f});')


def mood(fid, t, frm, to):
    hide(f"#{fid}-f-{frm}", t); show(f"#{fid}-f-{to}", t)


def g(gid, inner, op=0):
    return f'<g id="{gid}" opacity="{op}">{inner}</g>'


DARK_SCENES = []


def scene(sid, t0, t1, inner, dark=False):
    SCENES.append((sid, t0, t1, inner, dark))
    if dark:
        DARK_SCENES.append((t0, t1))



# ================= BAUSTEINE =================
def hair():
    """Lange Haare + Pony für die Ex (in Figur-Koordinaten, Kopf bei 0,-418)."""
    return (f'<path d="M -62 -430 Q -66 -490 0 -484 Q 66 -490 62 -430 Q 50 -468 0 -466 Q -50 -468 -62 -430 Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M -60 -440 Q -86 -380 -70 -300 L -48 -300 Q -60 -380 -52 -430 Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M 60 -440 Q 86 -380 70 -300 L 48 -300 Q 60 -380 52 -430 Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>')


def woman(fid, x, y, s=1.0, mood="smile", pose="down", moods=(), white=False, extra=""):
    return stick(fid, x, y, s, mood, pose, moods, white, extra=hair() + extra)


def tears(col=WATER):
    return drop(-24, -380, .35, col) + drop(26, -370, .35, col)


def calsheet(x, y, top, big, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-120" width="220" height="240" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M -110 -64 L -110 -104 Q -110 -120 -94 -120 L 94 -120 Q 110 -120 110 -104 L 110 -64 Z" fill="{RED}" stroke="{INK}" stroke-width="6"/>'
            + text(0, -78, top, 34, "#ffffff", 900) + text(0, 60, big, 96, INK, 900) + '</g>')


def screen_txt(x, y, t, size=34, col=INK):
    return text(x, y, t, size, col, 900)


# ================= BAUSTEINE =================
def hair():
    """Lange Haare + Pony für die Ex (in Figur-Koordinaten, Kopf bei 0,-418)."""
    return (f'<path d="M -62 -430 Q -66 -490 0 -484 Q 66 -490 62 -430 Q 50 -468 0 -466 Q -50 -468 -62 -430 Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M -60 -440 Q -86 -380 -70 -300 L -48 -300 Q -60 -380 -52 -430 Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M 60 -440 Q 86 -380 70 -300 L 48 -300 Q 60 -380 52 -430 Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>')


def woman(fid, x, y, s=1.0, mood="smile", pose="down", moods=(), white=False, extra=""):
    return stick(fid, x, y, s, mood, pose, moods, white, extra=hair() + extra)


def tears(col=WATER):
    return drop(-24, -380, .35, col) + drop(26, -370, .35, col)


def calsheet(x, y, top, big, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-120" width="220" height="240" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M -110 -64 L -110 -104 Q -110 -120 -94 -120 L 94 -120 Q 110 -120 110 -104 L 110 -64 Z" fill="{RED}" stroke="{INK}" stroke-width="6"/>'
            + text(0, -78, top, 34, "#ffffff", 900) + text(0, 60, big, 96, INK, 900) + '</g>')


def screen_txt(x, y, t, size=34, col=INK):
    return text(x, y, t, size, col, 900)



def heart(x, y, r=40, col=RED):
    return f'<path d="M {x} {y + r * 0.9} C {x - r * 1.6} {y - r * 0.2} {x - r * 0.8} {y - r * 1.3} {x} {y - r * 0.45} C {x + r * 0.8} {y - r * 1.3} {x + r * 1.6} {y - r * 0.2} {x} {y + r * 0.9} Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'



# ================= CUES =================
t_zehn = ws("zehntausend"); t_ungesund = ws("ungesund"); t_du_f = ws("Du", t_ungesund); t_bastard = ws("Bastard")
t_ha = [w for w in W if w["s"] == t_ungesund][0]["e"] + 0.15; t_gag = t_du_f - 0.3
t_digga1 = ws("Digga"); t_arzt = ws("Arzt"); t_werbung = ws("Werbeabteilung")
t_und_p = ws("Und", t_werbung); t_peinlich1 = ws("Peinlichste")
t_1965 = ws("Neunzehnhundertfünfundsechzig"); t_japan = ws("Japan"); t_zaehler = ws("Schrittzähler"); t_name = ws("Name", t_zaehler); t_messer = ws("ZehntausendSchritte"); t_klang = ws("Klang")
t_wie = ws("Wie", t_klang); t_chips = ws("Chipstüte"); t_verkaufen = ws("verkaufen", t_chips)
t_genau = ws("Genau"); t_185 = ws("eins", t_genau); t_echt = ws("echt", t_185); t_172 = ws("zweiundsiebzig")
t_2019 = ws("Zweitausendneunzehn"); t_harvard = ws("Harvard"); t_17000 = ws("siebzehntausend")
t_ergebnis = ws("Ergebnis"); t_digga2 = ws("Digga", t_ergebnis); t_4400 = ws("viertausendvierhundert"); t_laenger = ws("länger"); t_7500 = ws("siebentausendfünfhundert"); t_kaum = ws("kaum")
t_was = ws("Was", t_kaum); t_sixpack = ws("Sixpack"); t_abnehmen = ws("Abnehmen"); t_gar = ws("Gar", t_abnehmen); t_akku = ws("Akku")
t_so = ws("So", t_akku); t_mehr = ws("mehr", t_so); t_treppe = ws("Treppe"); t_kraft = ws("Krafttraining")
t_und_j = ws("Und", t_kraft); t_peinlich2 = ws("Peinlichste", t_und_j); t_schuettel = ws("schüttelst"); t_springt = ws("springt")
t_digga3 = ws("Digga", t_springt); t_morgen = ws("morgen")


def title_bar(main, tag="Mythos #32"):
    """Großer Titel oben ab Sekunde 0 (Viral-Feedback 01.12.)."""
    return (f'<rect x="60" y="150" width="960" height="170" rx="36" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            + text(540, 270, main, 84, INK, 900) + pill("tb-tag", 540, 150, tag, "red", 34, 1))


def counter_phone(x, y, val, s=1.0, col=INK):
    return (f'<g transform="translate({x},{y}) scale({s})">{phone(0, 0, 200, 340, "#ffffff")}'
            + text(0, -70, "Schritte", 26, "#7A8090", 800) + text(0, 10, val, 52, col, 900)
            + f'<path d="M -22 70 l 10 -30 l 12 30 l 10 -30 l 12 30" stroke="{LILA}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')


def doctor(fid, x, y, s=1.0, mood="neutral"):
    mirror_ = f'<circle cx="0" cy="-470" r="20" fill="#DDEFFA" stroke="{INK}" stroke-width="5"/><path d="M -56 -450 Q 0 -500 56 -450" stroke="{INK}" stroke-width="5" fill="none"/>'
    cross = f'<rect x="-14" y="-300" width="28" height="70" fill="{RED}"/><rect x="-35" y="-279" width="70" height="28" fill="{RED}"/>'
    return stick(fid, x, y, s, mood, "down", extra=mirror_ + cross)


def megaphone(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M 0 -30 L 120 -80 L 120 80 L 0 30 Z" fill="{RED}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-40" y="-30" width="44" height="60" rx="10" fill="#3A3A44" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M {150 + k * 30} {-50 - k * 10} Q {175 + k * 30} 0 {150 + k * 30} {50 + k * 10}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(2)) + '</g>')


def pedometer(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="120" fill="#F4C23E" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-100" y="-50" width="200" height="80" rx="10" fill="#E8F3E0" stroke="{INK}" stroke-width="5"/>' + text(0, 8, "10.000", 52, INK, 900)
            + f'<rect x="-30" y="-150" width="60" height="40" rx="10" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/></g>')


def chipsbag(x, y):
    star = " ".join(f"{x + 120 + (105 if i % 2 == 0 else 72) * __import__('math').cos(i * 3.14159 / 8)},{y - 170 + (105 if i % 2 == 0 else 72) * __import__('math').sin(i * 3.14159 / 8)}" for i in range(16))
    return (f'<path d="M {x - 170} {y - 260} L {x + 170} {y - 260} L {x + 190} {y + 240} L {x - 190} {y + 240} Z" fill="{RED}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M {x - 170} {y - 260} l 20 -30 l 20 30 l 20 -30 l 20 30 l 20 -30 l 20 30 l 20 -30 l 20 30 l 20 -30 l 20 30 l 20 -30 l 20 30 l 20 -30 l 20 30 l 20 -30 l 20 30 l 10 0" stroke="{INK}" stroke-width="5" fill="none"/>'
            + f'<ellipse cx="{x}" cy="{y + 40}" rx="110" ry="80" fill="{YEL}" stroke="{INK}" stroke-width="5"/>' + text(x, y + 60, "CHIPS", 56, INK, 900)
            + f'<polygon points="{star}" fill="{YEL}" stroke="{INK}" stroke-width="5"/>' + text(x + 120, y - 172, "+30%", 46, RED, 900) + text(x + 120, y - 130, "GRATIS", 26, INK, 900))


def battery_low(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-46" width="170" height="92" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="80" y="-20" width="20" height="40" rx="6" fill="{INK}"/><rect x="-78" y="-34" width="30" height="68" rx="8" fill="{RED}"/></g>')


def sofa(x, y):
    return (f'<rect x="{x - 280}" y="{y - 260}" width="560" height="180" rx="40" fill="#8E6BC9" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{x - 320}" y="{y - 120}" width="640" height="120" rx="30" fill="#A98BDA" stroke="{INK}" stroke-width="7"/>')


def walk(fid):
    """Kleines Wippen beim Gehen (Start mitten in der Aktion)."""
    tw(f'tl.to("#{fid}",{{y:-14,duration:.22,yoyo:true,repeat:{int(t_gag / 0.22)},ease:"sine.inOut"}},0);')


# ================= SZENEN =================
# A1 Hook: Titel ab Sekunde 0, Figur läuft schon (mitten in der Aktion), Zähler 9.874 – HA HA
A1 = (title_bar("10.000 Schritte?") + ground(1290) + g("a1-w", stick("a1", 330, 1290, 1.2, "shock", "hold", extra=""), 1)
      + g("a1-c0", counter_phone(760, 900, "9.874"), 1) + g("a1-c1", counter_phone(760, 900, "9.931", 1.0, RED), 0)
      + g("a1-ha", text(560, 1200, "HA", 110, RED, 900) + text(670, 1120, "HA", 74, RED, 900)))
scene("a1", 0, t_gag, A1)
walk("a1-w"); show("#a1-c1", t_zehn + 0.4); hide("#a1-c0", t_zehn + 0.4); pop("#a1-ha", t_ha, .5, .2)

# A2 Gag – Beleidigung (ohne Untertitel; kein Zoom/Wackeln; roter Blitz + Sting bei „Bastard“)
A2 = (ground(1290) + stick("a2", 330, 1290, 1.25, "shock", "down") + g("a2-fg", finger(470, 760, 1.0), 1)
      + f'<rect id="a2-red" x="0" y="0" width="1080" height="1920" fill="none" stroke="{RED}" stroke-width="60" opacity="0"/>')
scene("a2", t_gag, t_digga1, A2)
tw(f'tl.fromTo("#a2-fg",{{x:700}},{{x:0,duration:.35,ease:"power3.out"}},{t_gag + 0.05:.3f});')
tw(f'tl.to("#a2-fg",{{x:-24,duration:.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_gag + 0.5:.3f});')
tw(f'tl.fromTo("#a2-red",{{opacity:0}},{{opacity:.8,duration:.15,yoyo:true,repeat:1}},{t_bastard:.3f});')

# B Kein Arzt – Werbeabteilung
B = (ground(1290) + g("b-d", doctor("bd", 280, 1290, 1.0) + pill("b-p1", 280, 640, "Arzt", "white", 44, 1) + xcircle(280, 540, 40), 0)
     + g("b-w", stick("bw", 740, 1290, 1.0, "smug", "hold") + megaphone(860, 960, .9) + pill("b-p2", 740, 640, "Werbeabteilung", "red", 44, 1) + checkcircle(740, 540, 40), 0)
     + text(540, 400, "Wer hat die 10.000 erfunden?", 52, INK, 900))
scene("b", t_digga1, t_und_p, B)
pop("#b-d", t_arzt - 0.1); pop("#b-w", t_werbung - 0.1)

# C Teaser: Das Peinlichste kommt am Ende
hour = (f'<g transform="translate(540,900)"><path d="M -90 -150 L 90 -150 L 10 0 L 90 150 L -90 150 L -10 0 Z" fill="#ffffff" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M -50 -110 L 50 -110 L 0 -20 Z" fill="{YEL}"/><path d="M -60 140 L 60 140 L 0 80 Z" fill="{YEL}"/></g>')
C = hour + pill("c-p", 540, 520, "Das Peinlichste kommt am Ende …", "red", 46, 0)
scene("c", t_und_p, t_1965, C)
pop("#c-p", t_peinlich1 - 0.1)

# D 1965 Japan – Schrittzähler „10.000-Schritte-Messer“
D = (polaroid(150, 480, 780, 700, -3, pedometer(540, 820, 1.2) + stick("dj", 300, 1080, .7, "smug", "hold"), "1965 · Japan")
     + pill("d-p1", 540, 1300, "Name: „10.000-Schritte-Messer“", "lila", 40, 0) + pill("d-p2", 540, 390, "klang einfach gut", "red", 44, 0))
scene("d", t_1965, t_wie, D)
pop("#d-p1", t_messer - 0.2); pop("#d-p2", t_klang)

# E Vergleich: +30 % gratis auf der Chipstüte
E = chipsbag(540, 880) + pill("e-p", 540, 1330, "Zahl soll verkaufen, nicht helfen", "red", 42, 0) + text(540, 420, "= wie 10.000 Schritte", 54, LILA, 900)
scene("e", t_wie, t_genau, E)
pop("#e-p", t_verkaufen - 0.2)

# F (dunkel) Roast: Dating-Profil 1,85 m – in echt 1,72 m
card = (f'<rect x="300" y="420" width="480" height="700" rx="40" fill="#2E3440" stroke="#ffffff" stroke-width="6"/>'
        f'<circle cx="540" cy="620" r="110" fill="#ffffff"/>' + face("smug", 540, 620, INK, 1.8))
F = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + card + text(540, 820, "Dein Profil", 40, "#ffffff", 900)
     + g("f-a", text(540, 930, "Größe: 1,85 m", 54, "#7BD88F", 900), 0)
     + g("f-x", f'<line x1="330" y1="912" x2="750" y2="912" stroke="{RED}" stroke-width="10"/>' + text(540, 1040, "in echt: 1,72 m", 54, RED, 900), 0))
scene("f", t_genau, t_2019, F, dark=True)
pop("#f-a", t_185); pop("#f-x", t_172 - 0.2)

# G1 Beweis 2019 – Harvard, 17.000 Frauen, Quelle im Bild
crowd = "".join(f'<g transform="translate({250 + c * 82},{820 + r * 170}) scale(.24)">{woman(f"gw{r}{c}", 0, 0, 1.0, "neutral")}</g>' for r in range(2) for c in range(8))
G1 = (polaroid(150, 480, 780, 700, 3, crowd, "2019") + pill("g-p1", 330, 390, "Harvard-Studie", "lila", 42) + pill("g-p2", 790, 390, "~17.000 Frauen", "lila", 42)
      + pill("g-src", 540, 1290, "Quelle: Lee et al., JAMA Intern. Med. 2019", "white", 30, 1))
scene("g1", t_2019, t_ergebnis, G1)
pop("#g-p1", t_harvard); pop("#g-p2", t_17000)

# G2 Ergebnis?
scene("g2", t_ergebnis, t_digga2, qmark(540, 860, 300))

# G3 Kurve: ab 4.400 länger – ab 7.500 kaum mehr
ax = (f'<path d="M 150 420 L 150 1100 L 960 1100" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
      + text(160, 400, "länger leben", 38, INK, 900, "start") + text(950, 1160, "Schritte", 38, INK, 900, "end"))
curve = '<path id="g3-c" d="M 160 1050 C 300 1040 380 700 520 620 S 760 560 940 556" stroke="#6A4BD0" stroke-width="14" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
G3 = (ax + curve + g("g3-m1", f'<line x1="430" y1="1100" x2="430" y2="700" stroke="{GROUND}" stroke-width="5" stroke-dasharray="14 10"/>' + text(430, 1160, "4.400", 36, LILA, 900) + pill("g3-p1", 430, 560, "schon länger", "lila", 36, 1), 0)
      + g("g3-m2", f'<line x1="700" y1="1100" x2="700" y2="575" stroke="{GROUND}" stroke-width="5" stroke-dasharray="14 10"/>' + text(700, 1160, "7.500", 36, RED, 900) + pill("g3-p2", 760, 480, "danach kaum mehr", "red", 36, 1), 0)
      + text(940, 1160, "", 30, INK, 900) + pill("g3-src", 540, 1290, "Lee et al., JAMA Intern. Med. 2019", "white", 30, 1))
scene("g3", t_digga2, t_was, G3)
tw(f'tl.to("#g3-c",{{strokeDashoffset:0.45,duration:.7,ease:"none"}},{t_4400 - 0.3:.3f});'); pop("#g3-m1", t_4400 + 0.3)
tw(f'tl.to("#g3-c",{{strokeDashoffset:0,duration:.9,ease:"none"}},{t_7500 - 0.2:.3f});'); pop("#g3-m2", t_7500 + 0.3)

# H Was 10.000 Schritte garantieren – ✕-Liste – gar nichts – leerer Akku
rows = [("h-r0", "Sixpack", t_sixpack), ("h-r1", "Abnehmen", t_abnehmen)]
H = text(540, 400, "Was 10.000 Schritte garantieren:", 50, INK, 900)
for k, (rid, t, tt) in enumerate(rows):
    H += listrow(rid, 110, 570 + k * 150, 860, t, "x", 44)
H += g("h-gn", text(540, 1000, "gar nichts", 120, RED, 900), 0) + g("h-ak", battery_low(400, 1180, 1.0) + pill("h-pb", 680, 1180, "leerer Akku", "red", 40, 1), 0)
scene("h", t_was, t_so, H)
for rid, t, tt in rows:
    pop(f"#{rid}", tt - 0.1, .85)
pop("#h-gn", t_gar, .5, .2); pop("#h-ak", t_akku - 0.2)

# I So geht's – Checkliste
rows2 = [("i-r0", "Jeden Tag etwas mehr als gestern", t_mehr), ("i-r1", "Treppe statt Aufzug", t_treppe), ("i-r2", "2× pro Woche Krafttraining", t_kraft)]
I_ = text(540, 420, "So geht's:", 64, INK, 900)
for k, (rid, t, tt) in enumerate(rows2):
    I_ += listrow(rid, 90, 600 + k * 160, 900, t, "check", 40)
scene("i", t_so, t_und_j, I_)
for rid, t, tt in rows2:
    pop(f"#{rid}", tt - 0.15, .85)

# J Auflösung Teaser: abends Handy schütteln, Zähler springt auf 10.000
night = f'<rect width="1080" height="1920" fill="#E9E1F5"/>' + f'<circle cx="880" cy="300" r="70" fill="{YEL}" stroke="{INK}" stroke-width="5"/><circle cx="910" cy="280" r="60" fill="#E9E1F5"/>'
J = (night + sofa(540, 1250) + ground(1290) + stick("j", 420, 1290, 1.05, "smug", "hold") + pill("j-p0", 540, 420, "Das Peinlichste:", "red", 48, 1)
     + g("j-ph", counter_phone(640, 820, "6.212", .8), 1) + g("j-ph2", counter_phone(640, 820, "10.000", .8, "#2E9E5B"), 0)
     + g("j-e", pill("j-p1", 540, 560, "erwischt.", "red", 54, 1), 0))
scene("j", t_und_j, t_digga3, J)
tw(f'tl.to("#j-ph",{{rotation:18,svgOrigin:"640 820",duration:.08,yoyo:true,repeat:13}},{t_schuettel:.3f});')
show("#j-ph2", t_springt); hide("#j-ph", t_springt); pop("#j-e", t_springt + 0.3)

# K Loop: zurück zum Anfang – Titel wieder da, Figur läuft wieder los
K = (title_bar("10.000 Schritte?") + ground(1290) + g("k-w", stick("k", 330, 1290, 1.2, "neutral", "hold"), 1)
     + counter_phone(760, 900, "0") + pill("k-p", 540, 470, "Tag 2 …", "lila", 44, 0))
scene("k", t_digga3, TOTAL, K)
pop("#k-p", t_morgen)
tw(f'tl.to("#k-w",{{y:-14,duration:.22,yoyo:true,repeat:{int((TOTAL - t_digga3) / 0.22)},ease:"sine.inOut"}},{t_digga3:.3f});')

# ================= UNTERTITEL: ganzer Satz (Format D) =================
DISPLAY = {"zweitausendelf": "2011", "Drei-Minuten-YouTube-Workout": "3-Minuten-YouTube-Workout"}
sents = []; cur = []
for w in W:
    cur.append(w)
    if re.search(r"[.?!]$", w["t"]):
        sents.append(cur); cur = []
if cur:
    sents.append(cur)
blocks = []
for s_ in sents:
    txt0 = " ".join(DISPLAY.get(re.sub(r"[^\wäöüß]", "", w["t"]), None) and w["t"].replace(re.sub(r"[^\wäöüß]", "", w["t"]), DISPLAY[re.sub(r"[^\wäöüß]", "", w["t"])]) or w["t"] for w in s_)
    txt = txt0.replace("Du Opfer denkst", "Du denkst").replace("Neunzehnhundertfünfundsechzig", "1965").replace("Zweitausendneunzehn", "2019").replace("siebentausendfünfhundert", "7.500").replace("viertausendvierhundert", "4.400").replace("siebzehntausend", "17.000").replace("Zehntausend", "10.000").replace("zehntausend", "10.000").replace("dreißig Prozent", "30 %").replace("eins fünfundachtzig", "1,85 m").replace("eins zweiundsiebzig", "1,72 m")  # Zahlen als Ziffern, „Opfer“ nur hörbar  # „Opfer“ nur hörbar
    if blocks and "Bastard" not in txt and "Bastard" not in blocks[-1]["txt"] and len(blocks[-1]["txt"]) + len(txt) + 1 <= 36 and s_[0]["s"] - blocks[-1]["e"] < 0.6:
        blocks[-1]["txt"] += " " + txt; blocks[-1]["e"] = s_[-1]["e"]
    else:
        blocks.append({"txt": txt, "s": s_[0]["s"], "e": s_[-1]["e"]})
subs = []
for k, b in enumerate(blocks):
    if "Bastard" in b["txt"]:   # Beleidigung nur hörbar
        continue   # Beleidigung nur hörbar, nicht als Untertitel (Feedback 22.11.)
    nxt = blocks[k + 1]["s"] if k + 1 < len(blocks) else TOTAL
    end = nxt if (nxt - b["e"] < 0.8 or k + 1 == len(blocks)) else b["e"] + 0.25
    dark = any(a <= b["s"] < z for a, z in DARK_SCENES)
    subs.append(f'<div id="sub{k}" class="clip sub" data-start="{b["s"]:.3f}" data-duration="{end-b["s"]:.3f}" data-track-index="9" style="color:{"#ffffff" if dark else INK}">{html.escape(b["txt"])}</div>')

# ================= HTML =================
scene_html = []
for sid, t0, t1, inner, dark in SCENES:
    scene_html.append(f'<div id="{sid}" class="clip scene" data-start="{t0:.3f}" data-duration="{max(0.05, min(t1, TOTAL)-t0):.3f}" data-track-index="1">'
                      f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><rect width="1080" height="1920" fill="{BG}"/>{inner}</svg></div>')
doc_ = f'''<!doctype html>
<html lang="de" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>10000 Schritte</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {BG}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: Nunito, sans-serif; }}
      .scene {{ position: absolute; inset: 0; }}
      .scene svg {{ display: block; }}
      .sub {{ position: absolute; left: 100px; width: 880px; top: 1440px; text-align: center; z-index: 20; font-family: Nunito, sans-serif;
        font-weight: 900; font-size: 58px; line-height: 1.22; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <audio id="vo" class="clip" data-start="0" data-duration="{VO_END:.2f}" data-volume="1" src="assets/voiceover.mp3"></audio>
      <audio id="sfx" class="clip" data-start="0" data-duration="{TOTAL}" data-volume="0.5" src="assets/sfx_bed.wav"></audio>
      {"".join(scene_html)}
      {"".join(subs)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in T)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc_)
cues = {k: v for k, v in globals().items() if k.startswith("t_") and isinstance(v, (int, float))}
cues["TOTAL"] = TOTAL
json.dump(cues, open(os.path.join(HERE, "assets/cues.json"), "w"), indent=1)
print(f"Szenen: {len(SCENES)}, Untertitel: {len(subs)}, Tweens: {len(T)}, Länge: {TOTAL}s")
