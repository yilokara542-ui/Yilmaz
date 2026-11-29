#!/usr/bin/env python3
"""Video 29 „Flugmodus ist egal?“ – Format D „Strichmännchen-Mythos“ (Skill 11c).

Zeiten aus assets/words.json (wortgenau, inkl. eingefügter Gag-Pausen). Aufruf: python3 build.py
"""
import json, re, html, os, sys, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../branding/strich"))
from strich import *  # noqa

W = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
VO_END = W[-1]["e"]
TOTAL = round(max(VO_END + 2.8, 61.5), 2)   # Nachlauf so verlängern, dass > 60 s (User-Wunsch 29.11.)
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
t_flug = ws("Flugmodus"); t_egal = ws("egal"); t_du_f = ws("Wie", t_egal)
t_ha = [w for w in W if w["s"] == t_egal][0]["e"] + 0.15; t_gag = t_du_f - 0.3
t_digga1 = ws("Digga"); t_absturz = ws("abstürzen"); t_aber = ws("Aber", t_absturz); t_netz = ws("Netz")
t_und_f = ws("Und", t_netz); t_kraft = ws("Kraft")
t_das_k = ws("Das", t_kraft); t_pilot = ws("Pilot"); t_brummen = ws("Brummen")
t_wie = ws("Wie", t_brummen); t_musikbox = ws("Musikbox"); t_knattert = ws("knattert")
t_und_t = ws("Und", t_knattert); t_tower = ws("Tower"); t_landen = ws("Landen")
t_genau = ws("Genau", t_landen); t_rauschen = ws("Rauschen")
t_von = ws("Von", t_rauschen); t_2003 = ws("Zweitausenddrei"); t_75 = ws("fünfundsiebzig"); t_verdacht = ws("Verdacht")
t_ergebnis = ws("Ergebnis"); t_kein = ws("Kein", t_ergebnis); t_anzeigen = ws("Anzeigen")
t_und_w = ws("Und", t_anzeigen); t_geld = ws("Geld"); t_musik = ws("Musik", t_geld); t_wlan = ws("WLAN"); t_digga2 = ws("Digga", t_wlan); t_gar = ws("gar", t_digga2)
t_bonus = ws("Bonus"); t_akku = ws("Akku")
t_digga3 = ws("Digga", t_akku); t_mach = ws("mach", t_digga3); t_dir = ws("Dir", t_mach); t_keiner = ws("keiner")

SKY = "#DDEFFA"


def plane(x, y, s=1.0, rot=0):
    """Flugzeug von der Seite (Nase rechts), (x,y) = Mitte."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M -230 -20 L -270 -110 L -215 -110 L -160 -30 Z" fill="{RED}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M -250 -40 Q -250 -50 -230 -50 L 170 -50 Q 260 -50 270 0 Q 260 40 170 40 L -230 40 Q -250 40 -250 30 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M 210 -36 Q 245 -30 252 -8 L 210 -8 Z" fill="#BFE3F5" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<circle cx="{-150 + i * 50}" cy="-12" r="11" fill="#BFE3F5" stroke="{INK}" stroke-width="3"/>' for i in range(7))
            + f'<path d="M -40 10 L 60 10 L -20 110 L -80 110 Z" fill="#C9CED6" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>')


def headset():
    """Kopfhörer für Figur (Kopf bei 0,-418)."""
    return (f'<path d="M -62 -420 Q -66 -500 0 -500 Q 66 -500 62 -420" stroke="{INK}" stroke-width="10" fill="none"/>'
            f'<rect x="-78" y="-440" width="26" height="56" rx="10" fill="#3A3A44" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="52" y="-440" width="26" height="56" rx="10" fill="#3A3A44" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M -60 -392 Q -60 -350 -20 -356" stroke="{INK}" stroke-width="5" fill="none"/><circle cx="-18" cy="-356" r="8" fill="{INK}"/>')


def zigzag(x, y, w=300, h=50, col=RED, n=12, sw=8):
    pts = " ".join(f"{x + i * w / n:.0f},{y + (h if i % 2 else -h) * (0.4 + 0.6 * ((i * 7) % 5) / 4):.0f}" for i in range(n + 1))
    return f'<polyline points="{pts}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'


def speaker(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-180" width="220" height="360" rx="24" fill="#3A3A44" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-90" r="50" fill="#22212A" stroke="#9AA3B5" stroke-width="6"/><circle cx="0" cy="70" r="78" fill="#22212A" stroke="#9AA3B5" stroke-width="6"/>'
            f'<circle cx="0" cy="70" r="24" fill="#9AA3B5"/></g>')


def tower(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -30 0 L -20 -420 L 20 -420 L 30 0 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M -90 -420 L 90 -420 L 70 -520 L -70 -520 Z" fill="#BFE3F5" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-100" y="-545" width="200" height="30" rx="8" fill="{INK}"/><line x1="0" y1="-545" x2="0" y2="-610" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-615" r="10" fill="{RED}"/></g>')


def battery(x, y, level=1.0, col="#7BD88F", s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-80" width="280" height="160" rx="24" fill="#ffffff" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="130" y="-34" width="30" height="68" rx="8" fill="{INK}"/>'
            f'<rect x="-132" y="-62" width="{244 * level:.0f}" height="124" rx="14" fill="{col}"/></g>')


def toggle(x, y, on=True, s=1.0):
    bg = "#7BD88F" if on else "#C9CED6"; kx = 40 if on else -40
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-44" width="160" height="88" rx="44" fill="{bg}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{kx}" cy="0" r="34" fill="#ffffff" stroke="{INK}" stroke-width="4"/></g>')


def plane_icon(x, y, s=1.0, col=INK):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-45)"><path d="M -6 -50 Q 0 -60 6 -50 L 6 -10 L 46 12 L 46 22 L 6 10 L 6 34 L 18 44 L 18 52 L 0 46 L -18 52 L -18 44 L -6 34 L -6 10 L -46 22 L -46 12 L -6 -10 Z" fill="{col}"/></g>')


# ================= SZENEN =================
# A1 Hook: Figur im Flugzeugsitz, Handy ohne Flugmodus, zuckt mit den Schultern – HA HA
seat = (f'<rect x="120" y="760" width="90" height="420" rx="30" fill="#5C7FBF" stroke="{INK}" stroke-width="6"/>'
        f'<rect x="120" y="1060" width="330" height="80" rx="24" fill="#5C7FBF" stroke="{INK}" stroke-width="6"/>')
win = f'<rect x="640" y="380" width="260" height="340" rx="120" fill="{SKY}" stroke="{INK}" stroke-width="8"/>' + cloud(770, 560, .55)
A1 = (ground(1290) + win + seat + stick("a1", 330, 1290, 1.15, "smug", "shrug")
      + g("a1-ph", f'<g transform="translate(720,960)">{phone(0, 0, 180, 330, "#BFE3F5")}' + text(0, -70, "Flugmodus", 26, INK, 900) + toggle(0, 0, False, .8) + '</g>', 0)
      + g("a1-ha", text(790, 1240, "HA", 110, RED, 900) + text(900, 1160, "HA", 74, RED, 900)))
scene("a1", 0, t_gag, A1)
pop("#a1-ph", t_flug); pop("#a1-ha", t_ha, .5, .2)

# A2 Gag – Roast „Wie konnten deine Eltern …“ (statt Beleidigung, Feedback 29.11.; ohne Untertitel) – diesmal OHNE Zoom/Wackeln/roten Blitz (User-Wunsch 29.11.)
A2 = ground(1290) + stick("a2", 330, 1290, 1.25, "shock", "down", stubble=True) + g("a2-fg", finger(470, 760, 1.0), 1)
scene("a2", t_gag, t_digga1, A2)
tw(f'tl.fromTo("#a2-fg",{{x:700}},{{x:0,duration:.35,ease:"power3.out"}},{t_gag + 0.05:.3f});')
tw(f'tl.to("#a2-fg",{{x:-24,duration:.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_gag + 0.5:.3f});')

# B Flugzeug stürzt nicht ab – aber Handy sucht Netz
B = (f'<rect x="0" y="0" width="1080" height="1400" fill="{SKY}"/>' + cloud(240, 420, .8) + cloud(860, 1150, .7)
     + g("b-pl", plane(540, 700, 1.3, -4), 1) + pill("b-p1", 540, 450, "Absturz: nein", "lila", 48)
     + g("b-ph", f'<g transform="translate(540,1080)">{phone(0, 0, 210, 300, "#BFE3F5")}{spinner(0, -20, 40)}' + text(0, 80, "Suche Netz…", 24, INK, 900) + '</g>', 0))
scene("b", t_digga1, t_und_f, B)
pop("#b-p1", t_absturz); pop("#b-ph", t_aber + 0.1)
tw(f'tl.to("#b-pl",{{y:-20,duration:1,yoyo:true,repeat:5,ease:"sine.inOut"}},{t_digga1:.3f});')

# C Funkt mit voller Kraft
waves = "".join(f'<path d="M {540 - r} {760 - r * .3} Q 540 {760 - r * 1.25} {540 + r} {760 - r * .3}" stroke="{RED}" stroke-width="14" fill="none" stroke-linecap="round" id="c-w{k}" opacity="0"/>' for k, r in enumerate((120, 200, 280)))
C = f'<g transform="translate(540,1050)">{phone(0, 0, 220, 400, "#BFE3F5")}</g>' + waves + pill("c-p", 540, 380, "volle Kraft", "red", 54)
scene("c", t_und_f, t_das_k, C)
for k in range(3):
    tw(f'tl.fromTo("#c-w{k}",{{opacity:0}},{{opacity:1,duration:.15,yoyo:true,repeat:6}},{t_und_f + k * 0.12:.3f});')
pop("#c-p", t_kraft)

# D Pilot hört Brummen im Kopfhörer
cockpit = f'<rect x="120" y="1080" width="840" height="60" rx="14" fill="#3A3A44" stroke="{INK}" stroke-width="6"/>' + "".join(f'<circle cx="{220 + i * 160}" cy="1110" r="16" fill="#7BD88F"/>' for i in range(5))
D = (ground(1290) + cockpit + stick("d", 400, 1290, 1.15, "neutral", "down", moods=("shock",), extra=headset())
     + g("d-z", zigzag(560, 650, 360, 50, RED, 14) + text(760, 560, "bzzzz", 64, RED, 900, extra='font-style="italic"'), 0)
     + pill("d-p", 540, 380, "Brummen im Kopfhörer", "red", 46, 0))
scene("d", t_das_k, t_wie, D)
pop("#d-z", t_brummen - 0.2); pop("#d-p", t_brummen); mood("d", t_brummen, "neutral", "shock")
tw(f'tl.to("#d-z",{{x:6,duration:.05,yoyo:true,repeat:20}},{t_brummen:.3f});')

# E Vergleich: Handy neben Musikbox – knattert
E = (speaker(330, 840, 1.1) + f'<g transform="translate(720,960)">{phone(0, 0, 160, 290, "#BFE3F5")}</g>' + text(720, 760, "♪", 80, LILA, 900)
     + g("e-z", zigzag(180, 470, 360, 40, RED, 14) + text(760, 500, "KNATTER", 64, RED, 900), 0) + pill("e-p", 540, 1290, "= Brummen beim Piloten", "lila", 42, 0))
scene("e", t_wie, t_und_t, E)
pop("#e-z", t_knattert - 0.1); pop("#e-p", t_knattert + 0.6)
tw(f'tl.to("#e-z",{{x:6,duration:.05,yoyo:true,repeat:16}},{t_knattert:.3f});')

# F Tower beim Landen – Funkspruch mit Rauschen
bubble = (f'<rect x="420" y="330" width="560" height="200" rx="40" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
          + text(700, 410, "Landebahn 2…", 44, INK, 900))
F = (f'<rect x="0" y="0" width="1080" height="1290" fill="{SKY}"/>' + ground(1290) + f'<rect x="0" y="1270" width="1080" height="40" fill="#9AA3B5"/>'
     + tower(240, 1290, 1.0) + g("f-pl", plane(760, 900, .9, 8), 1) + bubble + g("f-z", zigzag(480, 480, 440, 22, RED, 16, 6), 0))
scene("f", t_und_t, t_genau, F)
tw(f'tl.fromTo("#f-pl",{{x:200,y:-200}},{{x:0,y:0,duration:{t_genau - t_und_t:.2f},ease:"none"}},{t_und_t:.3f});')
pop("#f-z", t_landen)

# G (dunkel) Roast: Matheunterricht – nur Rauschen
board = f'<rect x="160" y="300" width="760" height="380" rx="12" fill="#2F4A3A" stroke="#ffffff" stroke-width="6"/>' + text(540, 520, "a² + b² = c²", 80, "#ffffff", 900)
G = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + board + stick("gx", 540, 1300, 1.2, "dumb", "down", white=True)
     + g("g-z", zigzag(380, 780, 320, 26, "#ffffff", 14, 6), 0) + text(540, 240, "Mathe", 44, "#ffffff", 800)
     + g("g-n", pill("g-p", 540, 1360, "Empfang: Rauschen", "red", 42, 1), 0))
scene("g", t_genau, t_von, G, dark=True)
pop("#g-z", t_rauschen - 0.2); pop("#g-n", t_rauschen)

# H Beweis 2003–2009: 75 Vorfälle
ph = "".join(f'<g transform="translate({300 + i * 160},{1010}) rotate({(-1)**i * 10})">{phone(0, 0, 80, 140, "#BFE3F5")}</g>' for i in range(4))
H = polaroid(150, 480, 780, 700, -3, plane(540, 760, .85, 0) + ph, "2003–2009") + pill("h-p1", 330, 390, "75 Vorfälle", "lila", 44) + pill("h-p2", 790, 390, "Verdacht", "red", 44)
scene("h", t_von, t_ergebnis, H)
pop("#h-p1", t_75); pop("#h-p2", t_verdacht)

# I1 Ergebnis?
scene("i1", t_ergebnis, t_kein, qmark(540, 860, 300))

# I2 Kein Absturz – aber Anzeigen spinnen
disp = (f'<rect x="240" y="640" width="600" height="420" rx="24" fill="#22212A" stroke="{INK}" stroke-width="8"/>'
        f'<circle cx="420" cy="850" r="120" fill="none" stroke="#7BD88F" stroke-width="8"/><line id="i2-n" x1="420" y1="850" x2="420" y2="750" stroke="#7BD88F" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="600" y="740" width="160" height="220" rx="10" fill="none" stroke="#7BD88F" stroke-width="6"/>' + text(680, 870, "???", 50, "#7BD88F", 900))
I2 = pill("i2-p1", 540, 420, "Kein Absturz", "lila", 54) + disp + g("i2-p2", pill("i2-p2b", 540, 1210, "Anzeigen spinnen kurz", "red", 46, 1), 0)
scene("i2", t_kein, t_und_w, I2)
pop("#i2-p1", t_kein); pop("#i2-p2", t_anzeigen)
tw(f'tl.to("#i2-n",{{rotation:120,svgOrigin:"420 850",duration:.12,yoyo:true,repeat:9,ease:"none"}},{t_anzeigen:.3f});')

# J Was kostet dich der Flugmodus? – ✕-Liste – gar nichts
rows = [("j-r0", "Geld", t_geld), ("j-r1", "Musik", t_musik), ("j-r2", "WLAN (darfst du anmachen)", t_wlan)]
J = text(540, 400, "Was kostet dich der Flugmodus?", 52, INK, 900)
for k, (rid, t, tt) in enumerate(rows):
    J += listrow(rid, 110, 570 + k * 150, 860, t, "x", 42)
J += g("j-gn", text(540, 1150, "gar nichts", 120, RED, 900), 0)
scene("j", t_und_w, t_bonus, J)
for rid, t, tt in rows:
    pop(f"#{rid}", tt - 0.05, .85)
pop("#j-gn", t_gar, .5, .2)

# K Bonus: Akku voll nach der Landung
K = text(540, 420, "Bonus:", 64, LILA, 900) + g("k-b0", battery(540, 820, .12, RED, 1.6), 1) + g("k-b1", battery(540, 820, 1.0, "#7BD88F", 1.6), 0) + pill("k-p", 540, 1100, "nach der Landung: voll", "lila", 46, 0)
scene("k", t_bonus, t_digga3, K)
show("#k-b1", t_akku); hide("#k-b0", t_akku); pop("#k-p", t_akku + 0.3)

# L Schluss: Flugmodus an – 0 neue Nachrichten (+ Nachlauf)
L = (ground(1290) + seat + stick("l", 330, 1290, 1.15, "smile", "hold", moods=("neutral", "sad"))
     + f'<g transform="translate(720,960)">{phone(0, 0, 180, 330, "#BFE3F5")}' + plane_icon(0, -70, .7) + g("l-t0", toggle(0, 40, False, .8), 1) + g("l-t1", toggle(0, 40, True, .8), 0) + '</g>'
     + g("l-p", pill("l-pb", 720, 700, "0 neue Nachrichten", "red", 40, 1), 0))
scene("l", t_digga3, TOTAL, L)
show("#l-t1", t_mach + 0.3); hide("#l-t0", t_mach + 0.3)
pop("#l-p", t_keiner - 0.2); mood("l", t_dir, "smile", "neutral"); mood("l", t_keiner + 0.3, "neutral", "sad")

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
    txt = txt0.replace("Zweitausenddrei", "2003").replace("Zweitausendneun", "2009").replace("fünfundsiebzig", "75").replace("Du Opfer denkst", "Du denkst")  # „Opfer“ nur hörbar
    if blocks and "Eltern" not in txt and "Eltern" not in blocks[-1]["txt"] and len(blocks[-1]["txt"]) + len(txt) + 1 <= 36 and s_[0]["s"] - blocks[-1]["e"] < 0.6:
        blocks[-1]["txt"] += " " + txt; blocks[-1]["e"] = s_[-1]["e"]
    else:
        blocks.append({"txt": txt, "s": s_[0]["s"], "e": s_[-1]["e"]})
subs = []
for k, b in enumerate(blocks):
    if "Eltern" in b["txt"]:   # Beleidigung nur hörbar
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
    <title>Flugmodus</title>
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
