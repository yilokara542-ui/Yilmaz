#!/usr/bin/env python3
"""Video 28 „Nasse Haare machen krank?“ – Format D „Strichmännchen-Mythos“ (Skill 11c).

Zeiten aus assets/words.json (wortgenau, inkl. eingefügter Gag-Pausen). Aufruf: python3 build.py
"""
import json, re, html, os, sys, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../branding/strich"))
from strich import *  # noqa

W = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
VO_END = W[-1]["e"]
TOTAL = round(VO_END + 2.8, 2)   # kurzer stummer Nachlauf der Schluss-Szene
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


# ================= CUES =================
t_nassen = ws("nassen"); t_krank = ws("krank"); t_du_f = ws("Du", t_krank + 0.1); t_dummer = ws("dummer"); t_huren = ws("Hurensohn")
t_ha = [w for w in W if w["s"] == t_krank][0]["e"] + 0.15; t_gag = t_du_f - 0.3
t_digga1 = ws("Digga"); t_viren = ws("Viren"); t_kaelte = ws("Kälte")
t_ohne = ws("Ohne"); t_schnee = ws("Schnee"); t_nichts = ws("Nichts", t_schnee)
t_wie = ws("Wie", t_nichts); t_holz = ws("Holz"); t_brauchst = ws("brauchst"); t_streich1 = ws("Streichholz"); t_das_v = ws("Das", t_streich1); t_streich2 = ws("Streichholz", t_das_v)
t_warum = ws("Warum"); t_winter = ws("Winter"); t_weil = ws("Weil"); t_fenster = ws("Fenster"); t_einer = ws("Einer"); t_alle2 = ws("alle", t_einer)
t_genau = ws("Genau"); t_null = ws("null")
t_1968 = ws("Neunzehnhundertachtundsechzig"); t_nase = ws("Nase")
t_haelfte = ws("Hälfte"); t_frieren = ws("frieren"); t_ergebnis = ws("Ergebnis"); t_digga2 = ws("Digga", t_ergebnis); t_gleich = ws("gleich")
t_was = ws("Was", t_gleich); t_erk = ws("Erkältung", t_was); t_grippe = ws("Grippe"); t_lunge = ws("Lungenentzündung"); t_gar = ws("Gar"); t_nur = ws("Nur", t_gar)
t_was2 = ws("Was", t_nur); t_haende = ws("Hände"); t_gesicht = ws("Gesicht"); t_schlafen = ws("schlafen")
t_digga3 = ws("Digga", t_schlafen); t_mama = ws("Mama"); t_nicht_r = ws("nicht", t_mama); t_aber = ws("Aber", t_mama)

GREEN = "#7BC67E"; ICE = "#CFE8F7"


def wet_hair():
    """Nasse Haarsträhnen + Tropfen (Figur-Koordinaten, Kopf bei 0,-418)."""
    strands = "".join(f'<path d="M {x} -455 Q {x + sx * 14} -420 {x + sx * 8} -380" stroke="{HAIR}" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, sx in ((-56, -1), (-46, -1), (46, 1), (56, 1)))
    strands += "".join(f'<path d="M {x} -470 L {x + 3} -452" stroke="{HAIR}" stroke-width="8" stroke-linecap="round"/>' for x in (-24, -8, 8, 24))
    cap = f'<path d="M -56 -440 Q -50 -484 0 -480 Q 50 -484 56 -440 Q 30 -468 0 -466 Q -30 -468 -56 -440 Z" fill="{HAIR}"/>'
    return cap + strands + drop(-70, -380, .3) + drop(72, -360, .3) + drop(60, -470, .25)


def flake(x, y, r=26, col="#ffffff", sw=6):
    out = "".join(f'<line x1="{x - r * __import__("math").cos(a):.0f}" y1="{y - r * __import__("math").sin(a):.0f}" x2="{x + r * __import__("math").cos(a):.0f}" y2="{y + r * __import__("math").sin(a):.0f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>' for a in (0, 1.047, 2.094))
    return out


def virus(x, y, r=70, mood="angry"):
    import math
    spikes = "".join(f'<line x1="{x + r * math.cos(a):.0f}" y1="{y + r * math.sin(a):.0f}" x2="{x + (r + 26) * math.cos(a):.0f}" y2="{y + (r + 26) * math.sin(a):.0f}" stroke="{INK}" stroke-width="6"/>'
                     f'<circle cx="{x + (r + 30) * math.cos(a):.0f}" cy="{y + (r + 30) * math.sin(a):.0f}" r="{r * .14:.0f}" fill="{GREEN}" stroke="{INK}" stroke-width="4"/>' for a in [k * math.pi / 4 for k in range(8)])
    k = r / 70
    eyes = (f'<path d="M {x - 34 * k} {y - 26 * k} L {x - 10 * k} {y - 16 * k} M {x + 34 * k} {y - 26 * k} L {x + 10 * k} {y - 16 * k}" stroke="{INK}" stroke-width="{6 * k:.1f}" stroke-linecap="round"/>'
            f'<circle cx="{x - 20 * k}" cy="{y - 4 * k}" r="{7 * k}" fill="{INK}"/><circle cx="{x + 20 * k}" cy="{y - 4 * k}" r="{7 * k}" fill="{INK}"/>'
            f'<path d="M {x - 22 * k} {y + 30 * k} Q {x} {y + 14 * k} {x + 22 * k} {y + 30 * k}" stroke="{INK}" stroke-width="{6 * k:.1f}" fill="none" stroke-linecap="round"/>')
    return spikes + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN}" stroke="{INK}" stroke-width="6"/>' + eyes


def thermo(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-18" y="-150" width="36" height="170" rx="18" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-8" y="-110" width="16" height="130" fill="{RED}"/><circle cx="0" cy="40" r="34" fill="{RED}" stroke="{INK}" stroke-width="5"/></g>')


def logs(x, y):
    return "".join(f'<g transform="rotate({r} {x} {y})"><rect x="{x - 160}" y="{y - 30 + dy}" width="320" height="60" rx="30" fill="#A0703E" stroke="{INK}" stroke-width="6"/>'
                   f'<ellipse cx="{x + 140}" cy="{y + dy}" rx="22" ry="28" fill="#D9A55B" stroke="{INK}" stroke-width="5"/></g>' for r, dy in ((-12, 0), (12, 0), (0, -50)))


def flame(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M 0 0 C -120 -40 -90 -200 0 -300 C 20 -220 110 -180 90 -80 C 80 -30 50 0 0 0 Z" fill="#F4A23E" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M 0 -10 C -50 -40 -40 -120 0 -170 C 10 -120 55 -100 45 -50 C 40 -20 20 -10 0 -10 Z" fill="{YEL}"/></g>')


def match(x, y, rot=-30, head=RED):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 10}" y="{y}" width="20" height="230" rx="6" fill="#E9C48A" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="22" ry="30" fill="{head}" stroke="{INK}" stroke-width="5"/></g>')


def speech(x, y, w, h, t, size=40):
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="34" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M {x - w / 2 + 60} {y + h / 2 - 3} L {x - w / 2 + 40} {y + h / 2 + 50} L {x - w / 2 + 110} {y + h / 2 - 3} Z" fill="#ffffff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x - w / 2 + 50}" y="{y + h / 2 - 8}" width="70" height="10" fill="#ffffff"/>' + text(x, y + size * .36, t, size, INK, 900))


def snow(prefix, n=14, seed=3, y0=200, y1=1200):
    rr = random.Random(seed)
    return "".join(f'<g id="{prefix}{i}">{flake(rr.randint(80, 1000), rr.randint(y0, y1), rr.randint(14, 24), "#B8D4E8", 5)}</g>' for i in range(n))


# ================= SZENEN =================
# A1 Hook: nasse Haare draußen im Schnee – Gedankenblase: krank (Thermometer) – HA HA
A1 = (snow("a1s", 12, 1, 150, 1150) + ground(1290) + stick("a1", 300, 1290, 1.2, "neutral", "down", extra=wet_hair())
      + g("a1-c", cloud(680, 520, 1.1, thermo(690, 540, .9)), 0)
      + g("a1-ha", text(780, 980, "HA", 120, RED, 900) + text(900, 890, "HA", 80, RED, 900)))
scene("a1", 0, t_gag, A1)
for i in range(12):
    tw(f'tl.to("#a1s{i}",{{y:"+=160",duration:{t_gag:.2f},ease:"none"}},0);')
pop("#a1-c", t_nassen + 0.3); pop("#a1-ha", t_ha, .5, .2)

# A2 Gag – „Du dummer Hurensohn.“ (ohne Untertitel; ernst & herablassend, Zoom/Wackeln/roter Blitz)
A2 = (f'<g id="a2-cam">' + ground(1290) + stick("a2", 330, 1290, 1.25, "shock", "down", stubble=True, extra=wet_hair()) + g("a2-fg", finger(470, 760, 1.0), 1) + '</g>'
      + f'<rect id="a2-red" x="0" y="0" width="1080" height="1920" fill="none" stroke="{RED}" stroke-width="60" opacity="0"/>')
scene("a2", t_gag, t_digga1, A2)
tw(f'tl.fromTo("#a2-fg",{{x:700}},{{x:0,duration:.35,ease:"power3.out"}},{t_gag + 0.05:.3f});')
tw(f'tl.to("#a2-fg",{{x:-24,duration:.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_gag + 0.5:.3f});')
tw(f'tl.fromTo("#a2-cam",{{scale:1,svgOrigin:"330 760"}},{{scale:1.45,svgOrigin:"330 760",duration:.25,ease:"power4.out"}},{t_dummer - 0.05:.3f});')
for k in range(6):
    tw(f'tl.to("#a2-cam",{{x:{(-1)**k * 10},duration:.05}},{t_dummer + 0.25 + k*0.05:.3f});')
tw(f'tl.to("#a2-cam",{{x:0,duration:.05}},{t_dummer + 0.55:.3f});')
tw(f'tl.fromTo("#a2-red",{{opacity:0}},{{opacity:.8,duration:.15,yoyo:true,repeat:1}},{t_huren:.3f});')
tw(f'tl.to("#a2-cam",{{scale:1.75,svgOrigin:"330 760",duration:.35,ease:"power2.in"}},{t_huren:.3f});')

# B Viren ✓ – Kälte ✕
B = (g("b-v", virus(300, 760, 110) + pill("b-p1", 300, 1010, "Virus", "lila", 48, 1) + checkcircle(300, 1110, 38), 0)
     + g("b-k", flake(780, 760, 110, "#7FB2D9", 14) + pill("b-p2", 780, 1010, "Kälte", "red", 48, 1) + xcircle(780, 1110, 38), 0))
scene("b", t_digga1, t_ohne, B)
pop("#b-v", ws("Erkältung") - 0.05); pop("#b-k", t_kaelte - 0.05)

# C Ohne Virus durch den Schnee – nichts passiert
C = (snow("cs", 16, 5, 150, 1250) + ground(1290) + stick("c", 540, 1290, 1.2, "smile", "down", extra=wet_hair())
     + pill("c-p0", 540, 420, "kein Virus", "lila", 46) + pill("c-p", 540, 560, "Nichts passiert", "lila", 50))
scene("c", t_ohne, t_wie, C)
for i in range(16):
    tw(f'tl.to("#cs{i}",{{y:"+=180",duration:{t_wie - t_ohne:.2f},ease:"none"}},{t_ohne:.3f});')
tw(f'tl.fromTo("#c",{{x:-300}},{{x:0,duration:{t_nichts - t_ohne:.2f},ease:"none"}},{t_ohne:.3f});')
pop("#c-p0", t_ohne + 0.1); pop("#c-p", t_nichts)

# D Vergleich: Holz + Streichholz = Feuer – Virus = Streichholz
D = (logs(420, 1150) + pill("d-p1", 420, 880, "Holz allein: nichts", "white", 42, 0)
     + g("d-m", match(820, 760, -25), 0) + g("d-f", flame(420, 1110, 1.1), 0)
     + g("d-v", virus(810, 650, 60) + pill("d-p2", 760, 460, "Virus = Streichholz", "lila", 46, 1), 0))
scene("d", t_wie, t_warum, D)
pop("#d-p1", t_holz); pop("#d-m", t_streich1 - 0.1); hide("#d-p1", t_streich1 + 0.3); pop("#d-f", t_streich1 + 0.3, .3, .3); pop("#d-v", t_das_v)

# E Winter: alle drinnen, Fenster zu, einer hustet – alle krank
room = (f'<rect x="90" y="420" width="900" height="870" rx="10" fill="#FFF8F0" stroke="{INK}" stroke-width="7"/>'
        f'<rect x="380" y="480" width="320" height="230" fill="#BFE3F5" stroke="{INK}" stroke-width="6"/><line x1="540" y1="480" x2="540" y2="710" stroke="{INK}" stroke-width="6"/>'
        + flake(450, 560, 20, "#ffffff", 5) + flake(620, 640, 16, "#ffffff", 5))
figs = "".join(stick(f"e{k}", 200 + k * 225, 1280, .82, "smile", "down", moods=("sad",)) for k in range(4))
vir = "".join(g(f"e-v{k}", virus(200 + k * 225 + 70, 820, 26), 0) for k in range(4))
cough = g("e-c", "".join(f'<path d="M {268 + i * 22} {880 - i * 8} q 18 -14 36 0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>' for i in range(3)), 0)
E = text(540, 360, "Winter", 64, INK, 900) + room + figs + vir + cough + g("e-z", pill("e-p", 540, 595, "zu", "red", 46, 1), 0)
scene("e", t_warum, t_genau, E)
pop("#e-z", t_fenster); pop("#e-c", t_einer); pop("#e-v0", t_einer + 0.1)
for k in range(1, 4):
    pop(f"#e-v{k}", t_alle2 + k * 0.12)
for k in range(4):
    mood(f"e{k}", t_alle2 + 0.1 + k * 0.1, "smile", "sad")

# F (dunkel) Roast: drei Monate im Zimmer, null frische Luft
cone = '<polygon points="760,700 420,1200 1000,1200" fill="#6FB6FF" opacity=".16"/>'
pc = (f'<rect x="640" y="600" width="260" height="180" rx="12" fill="#3A3A44" stroke="#ffffff" stroke-width="5"/><rect x="656" y="616" width="228" height="148" fill="#6FB6FF"/>'
      f'<rect x="740" y="780" width="60" height="40" fill="#3A3A44"/><rect x="560" y="820" width="420" height="24" fill="#5A4A3A" stroke="#ffffff" stroke-width="3"/>')
F = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + cone
     + f'<rect x="0" y="180" width="140" height="1110" fill="{CURTAIN}"/><rect x="940" y="180" width="140" height="1110" fill="{CURTAIN}"/>'
     + pc + stick("f", 380, 1290, 1.2, "neutral", "both", white=True)
     + text(540, 340, "Tag 90 drinnen", 72, "#ffffff", 900) + g("f-n", pill("f-p", 540, 470, "frische Luft: 0", "red", 46, 1), 0))
scene("f", t_genau, t_1968, F, dark=True)
pop("#f-n", t_null)

# G Beweis 1968: Viren in die Nase getropft
dropper = (f'<g transform="translate(560,640) rotate(25)"><rect x="-14" y="-120" width="28" height="140" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
           f'<ellipse cx="0" cy="-130" rx="24" ry="30" fill="{RED}" stroke="{INK}" stroke-width="5"/><path d="M -14 20 L 0 50 L 14 20 Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/></g>')
G = (polaroid(150, 480, 780, 700, 3, stick("g", 400, 1060, .95, "shock", "down") + dropper + g("g-v", virus(520, 760, 26), 0), "1968")
     + pill("g-p", 540, 390, "Viren in die Nase", "lila", 46))
scene("g", t_1968, t_haelfte, G)
pop("#g-p", t_nase - 0.2); pop("#g-v", t_nase)

# H1 Hälfte friert stundenlang
tub = (f'<path d="M 600 1050 L 640 1290 L 960 1290 L 1000 1050 Z" fill="{ICE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
       + "".join(f'<rect x="{x}" y="{y}" width="46" height="46" rx="8" fill="#ffffff" stroke="#7FB2D9" stroke-width="4" transform="rotate({r} {x + 23} {y + 23})"/>' for x, y, r in ((640, 1062, 12), (880, 1070, -18), (760, 1080, 30))))
H1 = (ground(1290) + stick("h1a", 260, 1290, 1.0, "smile", "down") + pill("h1-p1", 260, 620, "normal", "white", 44)
      + f'<line x1="540" y1="560" x2="540" y2="1290" stroke="{GROUND}" stroke-width="6" stroke-dasharray="20 18"/>'
      + g("h1-b", stick("h1b", 800, 1180, 1.0, "shock", "both", extra=flake(-90, -470, 22, "#7FB2D9", 5) + flake(90, -440, 18, "#7FB2D9", 5)), 1) + tub
      + pill("h1-p2", 800, 620, "frieren", "red", 44))
scene("h1", t_haelfte, t_ergebnis, H1)
pop("#h1-p1", t_haelfte + 0.2); pop("#h1-p2", t_frieren)
tw(f'tl.to("#h1-b",{{x:6,duration:.05,yoyo:true,repeat:{int((t_ergebnis - t_haelfte) / 0.05) - 1}}},{t_haelfte:.3f});')

# H2 Ergebnis?
scene("h2", t_ergebnis, t_digga2, qmark(540, 860, 300))

# H3 Beide gleich oft krank
H3 = (f'<line x1="160" y1="1150" x2="920" y2="1150" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
      + g("h3-l", f'<rect x="250" y="700" width="200" height="450" rx="10" fill="{GREEN}" stroke="{INK}" stroke-width="6"/>', 0)
      + g("h3-r", f'<rect x="630" y="700" width="200" height="450" rx="10" fill="{GREEN}" stroke="{INK}" stroke-width="6"/>', 0)
      + text(350, 1220, "normal", 44, INK, 900) + text(730, 1220, "gefroren", 44, INK, 900) + text(540, 950, "=", 140, INK, 900)
      + text(540, 460, "Wie oft krank?", 60, INK, 900) + pill("h3-p", 540, 600, "gleich oft", "lila", 52))
scene("h3", t_digga2, t_was, H3)
tw(f'tl.fromTo("#h3-l",{{opacity:1,scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.5,ease:"power2.out"}},{t_digga2 + 0.2:.3f});')
tw(f'tl.fromTo("#h3-r",{{opacity:1,scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.5,ease:"power2.out"}},{t_digga2 + 0.4:.3f});')
pop("#h3-p", t_gleich)

# I Was nasse Haare machen – ✕-Liste – gar nichts – nur kalte Ohren
rows = [("i-r0", "Erkältung", t_erk), ("i-r1", "Grippe", t_grippe), ("i-r2", "Lungenentzündung", t_lunge)]
I_ = text(540, 400, "Was nasse Haare machen:", 58, INK, 900)
for k, (rid, t, tt) in enumerate(rows):
    I_ += listrow(rid, 110, 560 + k * 150, 860, t, "x", 44)
I_ += g("i-gn", text(540, 1100, "gar nichts", 120, RED, 900), 0) + pill("i-p", 540, 1250, "nur kalte Ohren", "lila", 42, 0)
scene("i", t_was, t_was2, I_)
for rid, t, tt in rows:
    pop(f"#{rid}", tt - 0.05, .85)
pop("#i-gn", t_gar, .5, .2); pop("#i-p", t_nur)

# J Was wirklich hilft – Checkliste
rows2 = [("j-r0", "Hände waschen", t_haende), ("j-r1", "Nicht ins Gesicht fassen", t_gesicht), ("j-r2", "Genug schlafen", t_schlafen)]
J = text(540, 420, "Was wirklich hilft:", 58, INK, 900)
for k, (rid, t, tt) in enumerate(rows2):
    J += listrow(rid, 110, 600 + k * 160, 860, t, "check", 44)
scene("j", t_was2, t_digga3, J)
for rid, t, tt in rows2:
    pop(f"#{rid}", tt - 0.05, .85)

# K Schluss: Mama hatte nicht recht – aber sag's ihr nicht (+ Nachlauf)
K = (ground(1290) + woman("km", 300, 1290, 1.25, "smug", "up", moods=("shock",))
     + stick("k", 780, 1290, 1.1, "smile", "down", moods=("shock",), extra=wet_hair())
     + speech(420, 470, 560, 130, "Föhn deine Haare!", 44)
     + g("k-x", pill("k-p", 540, 690, "hatte nicht recht", "red", 46, 1), 0)
     + g("k-ps", text(840, 640, "psst…", 70, LILA, 900), 0))
scene("k", t_digga3, TOTAL, K)
pop("#k-x", t_nicht_r); mood("km", t_nicht_r + 0.2, "smug", "shock")
pop("#k-ps", t_aber); mood("k", t_aber, "smile", "shock"); hide("#k-x", t_aber)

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
    txt = txt0.replace("Neunzehnhundertachtundsechzig", "1968").replace("Du Opfer denkst", "Du denkst")  # „Opfer“ nur hörbar
    if blocks and "Hurensohn" not in txt and "Hurensohn" not in blocks[-1]["txt"] and len(blocks[-1]["txt"]) + len(txt) + 1 <= 36 and s_[0]["s"] - blocks[-1]["e"] < 0.6:
        blocks[-1]["txt"] += " " + txt; blocks[-1]["e"] = s_[-1]["e"]
    else:
        blocks.append({"txt": txt, "s": s_[0]["s"], "e": s_[-1]["e"]})
subs = []
for k, b in enumerate(blocks):
    if "Hurensohn" in b["txt"]:   # Beleidigung nur hörbar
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
    <title>Nasse Haare</title>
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
