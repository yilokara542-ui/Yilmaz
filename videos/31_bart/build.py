#!/usr/bin/env python3
"""Video 31 „Mitte 20 und kein Bart?“ – Format D „Strichmännchen-Mythos“ (Skill 11c).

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
t_haar = ws("Haar"); t_gesicht = ws("Gesicht"); t_du_f = ws("Du", t_gesicht); t_bastard = ws("Bastard", t_du_f)
t_ha = [w for w in W if w["s"] == t_gesicht][0]["e"] + 0.15; t_gag = t_du_f - 0.3
t_digga1 = ws("Digga"); t_testo = ws("Testosteron"); t_wurzeln = ws("Haarwurzeln")
t_die_m = ws("Die", t_wurzeln); t_hormon = ws("Hormon"); t_taub = ws("taub")
t_wie = ws("Wie", t_taub); t_antenne = ws("Antenne"); t_kommt = ws("kommt", t_antenne)
t_genau = ws("Genau"); t_gesendet = ws("gesendet"); t_nie = ws("nie", t_gesendet)
t_und_b = ws("Und", t_nie); t_zeit = ws("Zeit"); t_ende = ws("Ende"); t_dreissig = ws("dreißig")
t_2016 = ws("Zweitausendsechzehn"); t_48 = ws("achtundvierzig"); t_haelfte = ws("Hälfte"); t_attrappe = ws("Attrappe")
t_ergebnis = ws("Ergebnis"); t_digga2 = ws("Digga", t_ergebnis); t_mehr = ws("mehr", t_digga2); t_jedem = ws("jedem")
t_was = ws("Was", t_jedem); t_rasieren = ws("rasieren", t_was); t_bartoel = ws("Bartöl"); t_zwiebel = ws("Zwiebelsaft"); t_gar = ws("Gar", t_zwiebel)
t_so = ws("So", t_gar); t_abwarten = ws("Abwarten"); t_schlafen = ws("schlafen"); t_hautarzt = ws("Hautarzt")
t_digga3 = ws("Digga", t_hautarzt); t_babyface = ws("Babyface"); t_oma = ws("Oma")


def beard(level="full"):
    """Bart in Figur-Koordinaten (Kopf bei 0,-418, r=58). level: patchy | full."""
    if level == "patchy":
        return "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{HAIR}"/>' for x, y in ((-38, -380), (-30, -372), (34, -378), (40, -386), (-4, -362), (6, -362)))
    return (f'<path d="M -58 -418 Q -60 -350 0 -330 Q 60 -350 58 -418 Q 46 -370 22 -372 Q 0 -390 -22 -372 Q -46 -370 -58 -418 Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>')


def tmol(x, y, r=34):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LILA_BG}" stroke="{LILA}" stroke-width="5"/>' + text(x, y + r * .38, "T", r * 1.1, LILA, 900)


def root_section(y=900, sad=True):
    out = (f'<rect x="80" y="{y - 260}" width="920" height="110" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="80" y="{y - 150}" width="920" height="380" fill="{UNDER}" stroke="{INK}" stroke-width="6"/>' + text(120, y - 190, "Haut", 38, INK, 900, "start"))
    for x in (300, 540, 780):
        out += (f'<line x1="{x}" y1="{y - 150}" x2="{x}" y2="{y - 20}" stroke="{HAIR}" stroke-width="8"/>'
                f'<ellipse cx="{x}" cy="{y + 20}" rx="44" ry="54" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
                + face("sad" if sad else "smile", x, y + 22, INK, .8))
    return out


def radio(x, y, antenna=False):
    return (f'<g transform="translate({x},{y})"><rect x="-220" y="-130" width="440" height="260" rx="30" fill="#C89A5E" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="-100" cy="0" r="80" fill="#3A3A44" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<circle cx="{-140 + i * 26}" cy="{-30 + j * 26}" r="5" fill="#9AA3B5"/>' for i in range(4) for j in range(3))
            + f'<rect x="40" y="-70" width="140" height="50" rx="8" fill="#F7E7A8" stroke="{INK}" stroke-width="4"/>'
            + f'<circle cx="80" cy="50" r="24" fill="#ffffff" stroke="{INK}" stroke-width="5"/><circle cx="150" cy="50" r="24" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            + (f'<line x1="150" y1="-130" x2="230" y2="-330" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' if antenna else '')
            + '</g>')


def oma(fid, x, y, s=1.0, mood="smile"):
    grey = "#C9CED6"
    hairo = (f'<circle cx="0" cy="-482" r="30" fill="{grey}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M -60 -425 Q -62 -485 0 -480 Q 62 -485 60 -425 Q 40 -462 0 -460 Q -40 -462 -60 -425 Z" fill="{grey}" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="-20" cy="-426" r="14" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="20" cy="-426" r="14" fill="none" stroke="{INK}" stroke-width="4"/><line x1="-6" y1="-426" x2="6" y2="-426" stroke="{INK}" stroke-width="4"/>')
    return stick(fid, x, y, s, mood, "both", extra=hairo)


def heart(x, y, r=40, col=RED):
    return f'<path d="M {x} {y + r * 0.9} C {x - r * 1.6} {y - r * 0.2} {x - r * 0.8} {y - r * 1.3} {x} {y - r * 0.45} C {x + r * 0.8} {y - r * 1.3} {x + r * 1.6} {y - r * 0.2} {x} {y + r * 0.9} Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'


def bottle(x, y, s=1.0, label="Mittel", col=BLUE):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-120" width="80" height="140" rx="16" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-18" y="-150" width="36" height="34" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' + text(0, -40, label, 22, "#ffffff", 900) + '</g>')


# ================= SZENEN =================
# A1 Hook: Standard-Figur mit glattem Gesicht, Kalender „25“, Gedankenblase Vollbart – HA HA
cal = (f'<g transform="translate(880,980)"><rect x="-90" y="-100" width="180" height="200" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
       f'<path d="M -90 -50 L -90 -86 Q -90 -100 -76 -100 L 76 -100 Q 90 -100 90 -86 L 90 -50 Z" fill="{RED}" stroke="{INK}" stroke-width="6"/>' + text(0, -62, "Alter", 28, "#ffffff", 900) + text(0, 60, "25", 84, INK, 900) + '</g>')
A1 = (ground(1290) + stick("a1", 330, 1290, 1.2, "neutral", "down") + cal
      + g("a1-c", cloud(680, 520, 1.15, f'<g transform="translate(690,1000) scale(1.15)"><circle cx="0" cy="-418" r="58" fill="#ffffff" stroke="{INK}" stroke-width="7"/>{face("smug", 0, -418, INK)}{beard("full")}</g>'), 0)
      + g("a1-ha", text(560, 1180, "HA", 110, RED, 900) + text(670, 1100, "HA", 74, RED, 900)))
scene("a1", 0, t_gag, A1)
pop("#a1-c", t_haar - 0.2); pop("#a1-ha", t_ha, .5, .2)

# A2 Gag – Beleidigung (ohne Untertitel; KEIN Zoom/Wackeln – Standard seit 30.11.; roter Blitz + Sting bei „Bastard“)
A2 = (ground(1290) + stick("a2", 330, 1290, 1.25, "shock", "down") + g("a2-fg", finger(470, 760, 1.0), 1)
      + f'<rect id="a2-red" x="0" y="0" width="1080" height="1920" fill="none" stroke="{RED}" stroke-width="60" opacity="0"/>')
scene("a2", t_gag, t_digga1, A2)
tw(f'tl.fromTo("#a2-fg",{{x:700}},{{x:0,duration:.35,ease:"power3.out"}},{t_gag + 0.05:.3f});')
tw(f'tl.to("#a2-fg",{{x:-24,duration:.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_gag + 0.5:.3f});')
tw(f'tl.fromTo("#a2-red",{{opacity:0}},{{opacity:.8,duration:.15,yoyo:true,repeat:1}},{t_bastard:.3f});')

# B Nicht Testosteron – Haarwurzeln entscheiden
B = (g("b-t", tmol(300, 760, 110) + pill("b-p1", 300, 980, "Testosteron", "white", 42, 1) + xcircle(300, 1090, 38), 0)
     + g("b-w", f'<line x1="780" y1="620" x2="780" y2="740" stroke="{HAIR}" stroke-width="12"/><ellipse cx="780" cy="790" rx="80" ry="96" fill="#ffffff" stroke="{INK}" stroke-width="7"/>' + face("neutral", 780, 795, INK, 1.4)
             + pill("b-p2", 780, 980, "Haarwurzeln", "lila", 42, 1) + checkcircle(780, 1090, 38), 0))
scene("b", t_digga1, t_die_m, B)
pop("#b-t", t_testo - 0.05); pop("#b-w", t_wurzeln - 0.05)

# C Wurzeln müssen reagieren – deine sind taub
mols = "".join(g(f"c-m{k}", tmol(300 + k * 240, 470, 34), 1) for k in range(3))
C = root_section(980) + mols + g("c-z", text(860, 1220, "z z z", 54, LILA, 900), 0) + pill("c-p", 540, 1330, "deine Wurzeln: taub", "red", 48, 0)
scene("c", t_die_m, t_wie, C)
for k in range(3):
    tw(f'tl.fromTo("#c-m{k}",{{y:0}},{{y:260,duration:.45,yoyo:true,repeat:1,ease:"power1.in"}},{t_hormon + k * 0.15:.3f});')
pop("#c-z", t_taub - 0.2); pop("#c-p", t_taub)

# D Vergleich: Radio ohne Antenne
tw_ = (f'<g transform="translate(200,520)"><path d="M -30 300 L 0 0 L 30 300 Z" fill="none" stroke="{INK}" stroke-width="6"/><circle cx="0" cy="0" r="14" fill="{RED}"/></g>'
       + "".join(f'<path d="M {200 + r} {520 - r * .6} Q {200 + r * 1.2} 520 {200 + r} {520 + r * .6}" stroke="{LILA}" stroke-width="8" fill="none" stroke-linecap="round"/>' for r in (60, 110, 160)))
D = (tw_ + radio(660, 1020) + pill("d-p1", 230, 900, "Sender läuft", "lila", 40, 0)
     + g("d-x", xcircle(820, 820, 40) + text(820, 740, "keine Antenne", 34, RED, 900), 0) + pill("d-p2", 660, 1260, "kommt nix an", "red", 46, 0))
scene("d", t_wie, t_genau, D)
pop("#d-x", t_antenne); pop("#d-p1", t_antenne + 0.5); pop("#d-p2", t_kommt)

# E (dunkel) Roast: Nachrichten an sie – gesendet, nie angekommen
msgs = "".join(f'<g id="e-m{k}" opacity="0"><rect x="{420 - k * 0}" y="{560 + k * 150}" width="440" height="110" rx="30" fill="#6FB6FF"/>'
               + text(640, 628 + k * 150, t_, 36, "#ffffff", 900) + text(820, 655 + k * 150, "✓", 28, "#ffffff", 900) + '</g>'
               for k, t_ in enumerate(("Hey :)", "Bist du wach?", "Hallo???")))
E = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + f'<rect x="360" y="440" width="560" height="640" rx="50" fill="#2E3440" stroke="#ffffff" stroke-width="6"/>' + msgs
     + stick("e", 220, 1290, 1.1, "sad", "hold", white=True)
     + g("e-n", pill("e-p", 640, 1180, "gesendet – nie angekommen", "red", 40, 1), 0))
scene("e", t_genau, t_und_b, E, dark=True)
for k in range(3):
    pop(f"#e-m{k}", t_genau + 0.2 + k * 0.5, .8)
pop("#e-n", t_nie)

# F Bärte brauchen Zeit: 18 → 25 → 30
F = (ground(1290) + stick("f1", 220, 1290, .9, "neutral", "down") + stick("f2", 540, 1290, .9, "neutral", "down", extra=g("f2-b", beard("patchy"), 0))
     + stick("f3", 860, 1290, .9, "smug", "down", extra=g("f3-b", beard("full"), 0))
     + text(220, 1360, "18", 52, INK, 900) + text(540, 1360, "25", 52, INK, 900) + text(860, 1360, "30", 52, INK, 900)
     + f'<line x1="160" y1="560" x2="900" y2="560" stroke="{LILA}" stroke-width="10" stroke-linecap="round"/><path d="M 900 535 L 940 560 L 900 585 Z" fill="{LILA}"/>'
     + text(540, 520, "Alter", 44, LILA, 900) + pill("f-p", 540, 420, "braucht Zeit", "lila", 48, 0))
scene("f", t_und_b, t_2016, F)
pop("#f-p", t_zeit); pop("#f2-b", t_ende - 0.3); pop("#f3-b", t_dreissig)

# G Beweis 2016, Thailand: 48 Männer, Mittel vs. Attrappe
crowd = "".join(f'<g transform="translate({250 + c * 82},{820 + r * 170}) scale(.24)">{stick(f"gm{r}{c}", 0, 0, 1.0, "neutral")}</g>' for r in range(2) for c in range(8))
G = (polaroid(150, 480, 780, 700, -3, crowd + bottle(330, 1080, .8, "Mittel", BLUE) + bottle(750, 1080, .8, "Attrappe", "#9AA3B5")
              + f'<line x1="540" y1="560" x2="540" y2="1080" stroke="{INK}" stroke-width="4" stroke-dasharray="14 12"/>', "2016")
     + pill("g-p1", 330, 390, "48 Männer", "lila", 44) + pill("g-p2", 790, 390, "Mittel vs. Attrappe", "white", 38))
scene("g", t_2016, t_ergebnis, G)
pop("#g-p1", t_48); pop("#g-p2", t_attrappe - 0.3)

# H1 Ergebnis?
scene("h1", t_ergebnis, t_digga2, qmark(540, 860, 300))

# H2 Mit Mittel mehr Barthaare – aber nicht bei jedem
H2 = (ground(1290) + stick("h2a", 330, 1290, 1.05, "smug", "down", extra=g("h2-b", beard("patchy") + beard("full"), 0)) + bottle(330, 640, .8, "Mittel", BLUE)
      + stick("h2b", 750, 1290, 1.05, "sad", "down") + bottle(750, 640, .8, "Attrappe", "#9AA3B5")
      + pill("h2-p1", 330, 420, "mehr Barthaare", "lila", 40, 0) + pill("h2-p2", 750, 420, "nicht bei jedem", "red", 40, 0))
scene("h2", t_digga2, t_was, H2)
pop("#h2-b", t_mehr); pop("#h2-p1", t_mehr); pop("#h2-p2", t_jedem - 0.2)

# I Was gar nichts bringt – ✕-Liste – gar nichts
rows = [("i-r0", "Ständig rasieren", t_rasieren), ("i-r1", "Bartöl auf nackter Haut", t_bartoel), ("i-r2", "Zwiebelsaft", t_zwiebel)]
I_ = text(540, 400, "Was gar nichts bringt:", 58, INK, 900)
for k, (rid, t, tt) in enumerate(rows):
    I_ += listrow(rid, 110, 570 + k * 150, 860, t, "x", 44)
I_ += g("i-gn", text(540, 1150, "gar nichts", 120, RED, 900), 0)
scene("i", t_was, t_so, I_)
for rid, t, tt in rows:
    pop(f"#{rid}", tt - 0.15, .85)
pop("#i-gn", t_gar, .5, .2)

# J So geht's – Checkliste
rows2 = [("j-r0", "Abwarten", t_abwarten), ("j-r1", "Gut schlafen", t_schlafen), ("j-r2", "Stress? Ab zum Hautarzt", t_hautarzt)]
J = text(540, 420, "So geht's:", 64, INK, 900)
for k, (rid, t, tt) in enumerate(rows2):
    J += listrow(rid, 110, 600 + k * 160, 860, t, "check", 44)
scene("j", t_so, t_digga3, J)
for rid, t, tt in rows2:
    pop(f"#{rid}", tt - 0.1, .85)

# K Schluss: Babyface mit Stolz – Oma liebt es (+ Nachlauf)
K = (ground(1290) + stick("k", 380, 1290, 1.2, "smug", "shrug") + oma("ko", 780, 1290, 1.0, "smile")
     + g("k-h", heart(640, 640, 50) + heart(720, 560, 32), 0) + pill("k-p", 380, 420, "Babyface", "lila", 52, 0))
scene("k", t_digga3, TOTAL, K)
pop("#k-p", t_babyface); pop("#k-h", t_oma, .4, .3)
tw(f'tl.to("#k-h",{{scale:1.12,transformOrigin:"50% 50%",duration:.4,yoyo:true,repeat:5,ease:"sine.inOut"}},{t_oma + 0.4:.3f});')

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
    txt = txt0.replace("Zweitausendsechzehn", "2016").replace("achtundvierzig", "48").replace("Mitte zwanzig", "Mitte 20").replace("Ende zwanzig", "Ende 20").replace("Du Bastard bist", "Du bist")  # Schimpfwort im Hook nur hörbar  # „Opfer“ nur hörbar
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
    <title>Kein Bart</title>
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
