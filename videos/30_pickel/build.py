#!/usr/bin/env python3
"""Video 30 „Pickel ausdrücken?“ – Format D „Strichmännchen-Mythos“ (Skill 11c).

Zeiten aus assets/words.json (wortgenau, inkl. eingefügter Gag-Pausen). Aufruf: python3 build.py
"""
import json, re, html, os, sys, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../branding/strich"))
from strich import *  # noqa

W = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
VO_END = W[-1]["e"]
TOTAL = round(max(VO_END + 2.8, 61.5), 2)   # Nachlauf, mind. > 60 s (Skill 11c)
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


# ================= CUES =================
t_pickel = ws("Pickel"); t_versch = ws("verschwinden"); t_wie_i = ws("Wie", t_versch); t_ekel = ws("ekelhaft", t_wie_i); t_bastard = ws("Bastard")
t_ha = [w for w in W if w["s"] == t_versch][0]["e"] + 0.15; t_gag = t_wie_i - 0.3
t_digga1 = ws("Digga"); t_sack = ws("Sack"); t_talg = ws("Talg"); t_bakt = ws("Bakterien"); t_eiter = ws("Eiter")
t_wenn = ws("Wenn"); t_oben = ws("oben", t_wenn); t_aber = ws("Aber", t_oben); t_platzt = ws("platzt")
t_wie = ws("Wie", t_platzt); t_tube = ws("Zahnpastatube"); t_vorne = ws("vorne"); t_quillt = ws("quillt")
t_und_h = ws("Und", t_quillt); t_tiefer = ws("tiefer"); t_entz = ws("entzündet")
t_genau = ws("Genau"); t_licht = ws("Licht"); t_nase = ws("Nase")
t_1898 = ws("Achtzehnhundertachtundneunzig"); t_hautarzt = ws("Hautarzt"); t_gedrueckt = ws("gedrückt")
t_ergebnis = ws("Ergebnis"); t_digga2 = ws("Digga", t_ergebnis); t_rote = ws("rote", t_digga2); t_narben1 = ws("Narben", t_digga2); t_immer = ws("immer")
t_was = ws("Was", t_immer); t_schneller = ws("Schneller", t_was); t_weniger = ws("Weniger"); t_schoener = ws("Schönere"); t_gar = ws("Gar"); t_nur = ws("Nur", t_gar)
t_was2 = ws("Was", t_nur); t_finger = ws("Finger", t_was2); t_waschen = ws("waschen"); t_pflaster = ws("Pickelpflaster")
t_digga3 = ws("Digga", t_pflaster); t_geht = ws("geht", t_digga3); t_narbe = ws("Narbe", t_geht)

PUS = "#F7E7A8"; SKINR = "#F6B9A6"


def zits(k=1.0):
    """Rote Pickel mit weißem Kopf im Gesicht (Figur-Koordinaten, Kopf bei 0,-418)."""
    return "".join(f'<circle cx="{x}" cy="{y}" r="{9 * k}" fill="{RED}"/><circle cx="{x}" cy="{y - 2 * k}" r="{4 * k}" fill="#FFF7D6"/>'
                   for x, y in ((-32, -396), (30, -432), (14, -378), (-10, -448)))


def section(x=540, y=900, burst=False, deep=False, gid=""):
    """Haut-Querschnitt mit Pickel-Sack, (x,y) = Mitte des Sacks."""
    out = (f'<rect x="80" y="{y - 260}" width="920" height="110" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="80" y="{y - 150}" width="920" height="420" fill="{UNDER}" stroke="{INK}" stroke-width="6"/>'
           + text(120, y - 190, "Haut", 38, INK, 900, "start") + text(120, y + 230, "tiefer", 34, "#9A6A6A", 800, "start")
           + f'<path d="M {x - 40} {y - 260} Q {x} {y - 320} {x + 40} {y - 260}" fill="{SKINR}" stroke="{INK}" stroke-width="6"/>')
    if deep:
        out += "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="{RED}" opacity="{o}"/>' for dx, dy, r, o in ((0, 60, 230, .18), (-60, 120, 150, .22), (70, 100, 130, .22)))
    out += (f'<ellipse cx="{x}" cy="{y}" rx="140" ry="170" fill="{PUS}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M {x - 30} {y - 165} L {x - 20} {y - 260} L {x + 20} {y - 260} L {x + 30} {y - 165}" fill="{PUS}" stroke="{INK}" stroke-width="6"/>')
    if burst:
        out += (f'<path d="M {x - 70} {y + 150} L {x - 120} {y + 230} L {x - 60} {y + 205} L {x - 40} {y + 270} L {x} {y + 210} L {x + 50} {y + 275} L {x + 70} {y + 200} L {x + 130} {y + 230} L {x + 80} {y + 150}" fill="{PUS}" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/>')
    return out


def germs(x, y, n=6, seed=2):
    import random as _r
    rr = _r.Random(seed)
    return "".join(f'<g transform="translate({x + rr.randint(-80, 80)},{y + rr.randint(-90, 90)})"><ellipse rx="16" ry="10" fill="#7BC67E" stroke="{INK}" stroke-width="3" transform="rotate({rr.randint(0, 180)})"/></g>' for _ in range(n))


def tube(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -300 -70 L 220 -90 L 260 -40 L 260 40 L 220 90 L -300 70 Z" fill="#ffffff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="258" y="-34" width="70" height="68" rx="10" fill="{BLUE}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-310" y="-80" width="30" height="160" rx="6" fill="#C9CED6" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-180" y="-30" width="300" height="60" rx="12" fill="{RED_BG}" stroke="{RED}" stroke-width="4"/></g>')


def lightbulb(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="50" fill="{YEL}" stroke="#ffffff" stroke-width="5"/>'
            f'<rect x="{x - 24}" y="{y + 44}" width="48" height="34" rx="6" fill="#9AA3B5" stroke="#ffffff" stroke-width="4"/>'
            + "".join(f'<line x1="{x + 80 * __import__("math").cos(a):.0f}" y1="{y + 80 * __import__("math").sin(a):.0f}" x2="{x + 110 * __import__("math").cos(a):.0f}" y2="{y + 110 * __import__("math").sin(a):.0f}" stroke="{YEL}" stroke-width="7" stroke-linecap="round"/>' for a in (3.14, 3.93, 4.71, 5.5, 0)))


def scars(k=1.0):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{10 * k}" ry="{6 * k}" fill="#C98B7A" opacity=".85"/>' for x, y in ((-30, -398), (28, -430), (12, -380)))


# ================= SZENEN =================
# A1 Hook: Standard-Figur mit Pickeln drückt im Gesicht – Gedankenblase: glatte Haut – HA HA
A1 = (ground(1290) + stick("a1", 330, 1290, 1.2, "neutral", "ear", extra=zits())
      + g("a1-c", cloud(720, 560, 1.1, f'<circle cx="730" cy="560" r="62" fill="#ffffff" stroke="{INK}" stroke-width="6"/>' + face("smile", 730, 560, INK)
), 0)
      + g("a1-ha", text(800, 1020, "HA", 120, RED, 900) + text(920, 930, "HA", 80, RED, 900)))
scene("a1", 0, t_gag, A1)
pop("#a1-c", t_versch - 0.4); pop("#a1-ha", t_ha, .5, .2)

# A2 Gag – „Wie kann man so ekelhaft sein, du Bastard?“ (ohne Untertitel; Zoom/Wackeln/roter Blitz/Sting = Standard)
A2 = (f'<g id="a2-cam">' + ground(1290) + stick("a2", 330, 1290, 1.25, "shock", "down", stubble=True, extra=zits()) + g("a2-fg", finger(470, 760, 1.0), 1) + '</g>'
      + f'<rect id="a2-red" x="0" y="0" width="1080" height="1920" fill="none" stroke="{RED}" stroke-width="60" opacity="0"/>')
scene("a2", t_gag, t_digga1, A2)
tw(f'tl.fromTo("#a2-fg",{{x:700}},{{x:0,duration:.35,ease:"power3.out"}},{t_gag + 0.05:.3f});')
tw(f'tl.to("#a2-fg",{{x:-24,duration:.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_gag + 0.5:.3f});')
tw(f'tl.fromTo("#a2-cam",{{scale:1,svgOrigin:"330 760"}},{{scale:1.45,svgOrigin:"330 760",duration:.25,ease:"power4.out"}},{t_ekel - 0.05:.3f});')
for k in range(6):
    tw(f'tl.to("#a2-cam",{{x:{(-1)**k * 10},duration:.05}},{t_ekel + 0.25 + k*0.05:.3f});')
tw(f'tl.to("#a2-cam",{{x:0,duration:.05}},{t_ekel + 0.55:.3f});')
tw(f'tl.fromTo("#a2-red",{{opacity:0}},{{opacity:.8,duration:.15,yoyo:true,repeat:1}},{t_bastard:.3f});')
tw(f'tl.to("#a2-cam",{{scale:1.75,svgOrigin:"330 760",duration:.35,ease:"power2.in"}},{t_bastard:.3f});')

# B Pickel = kleiner Sack: Talg, Bakterien, Eiter
B = (section(540, 980) + g("b-g", germs(540, 990, 7), 0)
     + pill("b-p0", 540, 420, "Pickel = kleiner Sack", "lila", 50) + pill("b-p1", 220, 1330, "Talg", "white", 40) + pill("b-p2", 540, 1330, "Bakterien", "white", 40) + pill("b-p3", 860, 1330, "Eiter", "white", 40))
scene("b", t_digga1, t_wenn, B)
pop("#b-p0", t_sack - 0.1); pop("#b-p1", t_talg); pop("#b-g", t_bakt); pop("#b-p2", t_bakt); pop("#b-p3", t_eiter)

# C Drücken: oben bisschen raus – unten platzt der Sack
fl = lambda x, rot: f'<g transform="translate({x},640) rotate({rot})"><rect x="-38" y="-200" width="76" height="220" rx="38" fill="{SKIN}" stroke="{INK}" stroke-width="6"/><path d="M -24 -10 Q 0 6 24 -10" stroke="#D8B494" stroke-width="4" fill="none"/></g>'
C = (section(540, 980) + g("c-b", section(540, 980, burst=True), 0) + g("c-fl", fl(400, -25), 1) + g("c-fr", fl(680, 25), 1)
     + g("c-o", f'<circle cx="540" cy="640" r="18" fill="{PUS}" stroke="{INK}" stroke-width="4"/>' + pill("c-p1", 820, 470, "oben: bisschen", "white", 40, 1), 0)
     + g("c-u", pill("c-p2", 540, 1330, "unten: platzt auf!", "red", 46, 1), 0))
scene("c", t_wenn, t_wie, C)
tw(f'tl.to("#c-fl",{{x:30,duration:.25,yoyo:true,repeat:3}},{t_wenn + 0.2:.3f});')
tw(f'tl.to("#c-fr",{{x:-30,duration:.25,yoyo:true,repeat:3}},{t_wenn + 0.2:.3f});')
pop("#c-o", t_oben); show("#c-b", t_platzt); pop("#c-u", t_platzt)

# D Vergleich: Zahnpastatube mit Loch hinten
squeeze = f'<g transform="translate(700,820)"><rect x="-60" y="-150" width="120" height="110" rx="40" fill="{SKIN}" stroke="{INK}" stroke-width="6"/></g>'
blob = f'<path d="M 230 840 Q 120 800 140 900 Q 60 960 170 990 Q 220 1060 250 960 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/><path d="M 170 900 Q 190 930 220 910" stroke="{BLUE}" stroke-width="10" fill="none"/>'
D = (tube(560, 840, 1.0) + g("d-h", squeeze, 0) + g("d-b", blob, 0)
     + pill("d-p1", 760, 600, "vorne drücken", "white", 42, 0) + pill("d-p2", 270, 1130, "hinten raus", "red", 44, 0) + text(540, 420, "Zahnpasta-Tube mit Loch hinten", 48, INK, 900))
scene("d", t_wie, t_und_h, D)
pop("#d-h", t_vorne - 0.1); pop("#d-p1", t_vorne); pop("#d-b", t_quillt, .3, .3); pop("#d-p2", t_quillt + 0.2)

# E Tiefer in die Haut – mehr Entzündung
E = section(540, 980, burst=True) + g("e-d", section(540, 980, burst=True, deep=True), 0) + g("e-g", germs(520, 1160, 8, 5), 0) + pill("e-p", 540, 420, "tiefer = mehr Entzündung", "red", 48, 0)
scene("e", t_und_h, t_genau, E)
show("#e-d", t_tiefer); pop("#e-g", t_tiefer + 0.2); pop("#e-p", t_entz)

# F (dunkel) Roast: jeden Abend vor dem Badspiegel, Licht an, Nase am Glas
mir = (f'<rect x="560" y="420" width="360" height="560" rx="20" fill="#2E3440" stroke="#ffffff" stroke-width="8"/>'
       f'<line x1="600" y1="470" x2="660" y2="530" stroke="#ffffff" stroke-width="6" opacity=".6"/>')
sink = f'<path d="M 520 1060 L 960 1060 L 920 1140 L 560 1140 Z" fill="#ffffff" stroke="#ffffff" stroke-width="4" opacity=".9"/>'
F = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + mir + sink + g("f-l", lightbulb(740, 300), 0)
     + stick("f", 470, 1290, 1.2, "shock", "ear", white=True, extra=zits())
     + text(270, 330, "23:47", 80, "#ffffff", 900) + g("f-n", pill("f-p", 270, 450, "Nase am Glas", "red", 42, 1), 0))
scene("f", t_genau, t_1898, F, dark=True)
pop("#f-l", t_licht); pop("#f-n", t_nase)
tw(f'tl.to("#f",{{x:70,duration:.4,ease:"power2.out"}},{t_nase - 0.1:.3f});')

# G Beweis 1898 – französischer Hautarzt
lens = f'<g transform="translate(640,760)"><circle r="70" fill="#DDEFFA" stroke="{INK}" stroke-width="8" opacity=".9"/><rect x="50" y="50" width="26" height="120" rx="10" fill="#5A4A3A" transform="rotate(-45 50 50)"/></g>'
G = (polaroid(150, 480, 780, 700, 3, stick("g1", 400, 1080, .95, "sad", "ear", extra=zits(1.1)) + lens, "1898")
     + pill("g-p1", 540, 300, "Hautarzt, Frankreich", "lila", 40) + pill("g-p2", 540, 400, "ständig gedrückt", "red", 40))
scene("g", t_1898, t_ergebnis, G)
pop("#g-p1", t_hautarzt); pop("#g-p2", t_gedrueckt)

# H1 Ergebnis?
scene("h1", t_ergebnis, t_digga2, qmark(540, 860, 300))

# H2 Rote Flecken und Narben – teilweise für immer
H2 = (f'<circle cx="540" cy="820" r="260" fill="#ffffff" stroke="{INK}" stroke-width="14"/>' + f'<g transform="translate(540,820) scale(3.6)">{face("sad", 0, 0, INK)}</g>'
      + g("h2-r", "".join(f'<circle cx="{x}" cy="{y}" r="26" fill="{RED}" opacity=".55"/>' for x, y in ((420, 900), (660, 880), (600, 970), (470, 700))), 0)
      + g("h2-n", "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="16" fill="#C98B7A"/>' for x, y in ((380, 820), (700, 760), (540, 1000))), 0)
      + pill("h2-p1", 280, 470, "rote Flecken", "red", 42, 0) + pill("h2-p2", 800, 470, "Narben", "red", 42, 0) + pill("h2-p3", 540, 1180, "teilweise für immer", "lila", 44, 0))
scene("h2", t_digga2, t_was, H2)
pop("#h2-r", t_rote); pop("#h2-p1", t_rote); pop("#h2-n", t_narben1); pop("#h2-p2", t_narben1); pop("#h2-p3", t_immer - 0.2)

# I Was Drücken bringt – ✕-Liste – gar nichts – nur Narben
rows = [("i-r0", "Schneller weg", t_schneller), ("i-r1", "Weniger rot", t_weniger), ("i-r2", "Schönere Haut", t_schoener)]
I_ = text(540, 400, "Was Drücken bringt:", 58, INK, 900)
for k, (rid, t, tt) in enumerate(rows):
    I_ += listrow(rid, 110, 560 + k * 150, 860, t, "x", 44)
I_ += g("i-gn", text(540, 1100, "gar nichts", 120, RED, 900), 0) + pill("i-p", 540, 1250, "nur Narben", "red", 42, 0)
scene("i", t_was, t_was2, I_)
for rid, t, tt in rows:
    pop(f"#{rid}", tt - 0.05, .85)
pop("#i-gn", t_gar, .5, .2); pop("#i-p", t_nur)

# J Was wirklich hilft – Checkliste
rows2 = [("j-r0", "Finger weg", t_finger), ("j-r1", "Gesicht sanft waschen", t_waschen), ("j-r2", "Pickelpflaster drauf", t_pflaster)]
J = text(540, 420, "Was wirklich hilft:", 58, INK, 900)
for k, (rid, t, tt) in enumerate(rows2):
    J += listrow(rid, 110, 600 + k * 160, 860, t, "check", 44)
scene("j", t_was2, t_digga3, J)
for rid, t, tt in rows2:
    pop(f"#{rid}", tt - 0.05, .85)

# K Schluss: Finger weg – Pickel geht, Narbe bleibt (+ Nachlauf)
K = (ground(1290) + stick("k", 540, 1290, 1.3, "neutral", "shrug", moods=("smile", "sad"), extra=g("k-z", zits(1.1), 1) + g("k-s", scars(1.2), 0))
     + g("k-p1", pill("k-p1b", 540, 420, "Pickel: weg von allein", "lila", 46, 1), 0) + g("k-p2", pill("k-p2b", 540, 560, "Narbe: bleibt", "red", 50, 1), 0))
scene("k", t_digga3, TOTAL, K)
tw(f'tl.to("#k-z",{{opacity:0,duration:.6}},{t_geht:.3f});'); pop("#k-p1", t_geht); mood("k", t_geht, "neutral", "smile")
show("#k-s", t_narbe); pop("#k-p2", t_narbe); mood("k", t_narbe + 0.2, "smile", "sad")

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
    txt = txt0.replace("Achtzehnhundertachtundneunzig", "1898").replace("Du Ekelhafter drückst", "Du drückst")  # „Ekelhafter“ nur hörbar  # „Opfer“ nur hörbar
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
    <title>Pickel</title>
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
