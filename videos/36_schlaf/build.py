#!/usr/bin/env python3
"""Video 36 „2 Stunden Schlaf in der Schule“ (Viral-Learnings 11d, DiMario) – Format D „Strichmännchen-Mythos“ (Skill 11c).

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

def heart(x, y, r=40, col=RED):
    return f'<path d="M {x} {y + r * 0.9} C {x - r * 1.6} {y - r * 0.2} {x - r * 0.8} {y - r * 1.3} {x} {y - r * 0.45} C {x + r * 0.8} {y - r * 1.3} {x + r * 1.6} {y - r * 0.2} {x} {y + r * 0.9} Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'



def title_bar(main, tag="Mythos #32"):
    """Großer Titel oben ab Sekunde 0 (Viral-Feedback 01.12.)."""
    return (f'<rect x="60" y="150" width="960" height="170" rx="36" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            + text(540, 270, main, 84, INK, 900) + pill("tb-tag", 540, 150, tag, "red", 34, 1))

def clock(x, y, r=150, hh=2, mm=0, col="#ffffff", ink=INK):
    import math
    ah = math.radians((hh % 12) * 30 + mm * .5 - 90); am = math.radians(mm * 6 - 90)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{ink}" stroke-width="8"/>'
            + "".join(f'<line x1="{x + (r - 22) * math.cos(math.radians(k * 30)):.0f}" y1="{y + (r - 22) * math.sin(math.radians(k * 30)):.0f}" x2="{x + (r - 8) * math.cos(math.radians(k * 30)):.0f}" y2="{y + (r - 8) * math.sin(math.radians(k * 30)):.0f}" stroke="{ink}" stroke-width="6"/>' for k in range(12))
            + f'<line x1="{x}" y1="{y}" x2="{x + r * .5 * math.cos(ah):.0f}" y2="{y + r * .5 * math.sin(ah):.0f}" stroke="{ink}" stroke-width="12" stroke-linecap="round"/>'
            + f'<line x1="{x}" y1="{y}" x2="{x + r * .75 * math.cos(am):.0f}" y2="{y + r * .75 * math.sin(am):.0f}" stroke="{ink}" stroke-width="7" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="10" fill="{ink}"/>')


def eyebags(k=1.0, col="#6E5A8A"):
    return "".join(f'<path d="M {sx * 19 - 11} -418 Q {sx * 19} -411 {sx * 19 + 11} -418" stroke="{col}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M {sx * 19 - 12} -414 Q {sx * 19} -405 {sx * 19 + 12} -414" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))



def bubble(x, y, t, me=True, size=34, gid=None, op=0):
    w = len(t) * size * .58 + 50; h = size * 1.9
    col = BLUEB if me else GREYB; tc = "#ffffff" if me else INK
    x0 = x - w if me else x
    inner = (f'<rect x="{x0}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{col}"/>'
             + text(x0 + w / 2, y + size * .36, t, size, tc, 800))
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def big_phone(x, y, w=560, h=900, title="Sie", extra=""):
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="60" fill="#3A3A44" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{x - w / 2 + 22}" y="{y - h / 2 + 22}" width="{w - 44}" height="{h - 44}" rx="44" fill="#ffffff"/>'
            f'<rect x="{x - w / 2 + 22}" y="{y - h / 2 + 22}" width="{w - 44}" height="96" rx="44" fill="#F3F1EE"/>'
            f'<circle cx="{x - w / 2 + 84}" cy="{y - h / 2 + 70}" r="26" fill="{PINK}" stroke="{INK}" stroke-width="3"/>'
            + text(x - w / 2 + 126, y - h / 2 + 82, title, 34, INK, 900, "start") + extra)


def radio2(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="-240" y="-140" width="480" height="280" rx="30" fill="#C89A5E" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="-110" cy="10" r="90" fill="#3A3A44" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<circle cx="{-150 + i * 26}" cy="{-20 + j * 26}" r="5" fill="#9AA3B5"/>' for i in range(4) for j in range(3))
            + f'<rect x="20" y="-90" width="190" height="70" rx="10" fill="#F7E7A8" stroke="{INK}" stroke-width="4"/>' + text(115, -45, "PLATZ 1", 30, INK, 900)
            + f'<circle cx="70" cy="60" r="26" fill="#ffffff" stroke="{INK}" stroke-width="5"/><circle cx="160" cy="60" r="26" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            + f'<line x1="170" y1="-140" x2="240" y2="-320" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>')


def profile_card(x, y, label, kind, s=1.0):
    col = {"ok": LILA, "q": RED}[kind]
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-130" y="-200" width="260" height="400" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-90" r="62" fill="#ffffff" stroke="{INK}" stroke-width="7"/>' + face("smile", 0, -90, INK, 1.0)
            + f'<rect x="-100" y="10" width="200" height="14" rx="7" fill="#CFC7BC"/><rect x="-80" y="40" width="160" height="14" rx="7" fill="#CFC7BC"/>'
            + f'<rect x="-110" y="100" width="220" height="64" rx="20" fill="{LILA_BG if kind == "ok" else RED_BG}" stroke="{col}" stroke-width="4"/>'
            + text(0, 144, label, 34, col, 900) + '</g>')


def lips(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -220 0 Q -110 -90 0 -50 Q 110 -90 220 0 Q 110 60 0 70 Q -110 60 -220 0 Z" fill="#E77A86" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M -200 0 Q 0 30 200 0 Q 0 10 -200 0 Z" fill="#5A1E24"/><path d="M -120 -46 Q -60 -60 -20 -40" stroke="#ffffff" stroke-width="6" fill="none" opacity=".6"/></g>')


def spotlight(x):
    return (f'<polygon points="{x - 70},0 {x + 70},0 {x + 260},1290 {x - 260},1290" fill="#F7E7A8" opacity=".9"/>'
            f'<ellipse cx="{x}" cy="1290" rx="260" ry="40" fill="#F7E7A8"/>')



BLUEB = "#3B82F6"; GREYB = "#E4E1DC"
TAG = "Schlaf #36"
TITLE = "2 Std. Schlaf?"
BG1, BG3, BG5, BG6 = BG, "#E1E7EE", "#C7D1DE", "#A7B4C7"   # je später, desto dunkler (11d.5)
BGS = {}


def scene(sid, t0, t1, inner, dark=False, bg=None):  # noqa: F811 – mit eigener Hintergrundfarbe
    SCENES.append((sid, t0, t1, inner, dark))
    BGS[sid] = bg or (DARK if dark else BG)
    if dark:
        DARK_SCENES.append((t0, t1))


# ================= BAUSTEINE =================
def school(x, y):
    win = "".join(f'<rect x="{x - 170 + i * 92}" y="{y - 430 + j * 120}" width="62" height="74" rx="8" fill="#BFE3F5" stroke="{INK}" stroke-width="5"/>' for i in range(4) for j in range(2) if not (j == 1 and i in (1, 2)))
    return (f'<rect x="{x - 200}" y="{y - 480}" width="400" height="480" fill="#E9C9A0" stroke="{INK}" stroke-width="7"/>'
            f'<polygon points="{x - 230},{y - 480} {x},{y - 610} {x + 230},{y - 480}" fill="{RED}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            + clock(x, y - 530, 38) + win
            + f'<rect x="{x - 60}" y="{y - 160}" width="120" height="160" rx="10" fill="#8E6BC9" stroke="{INK}" stroke-width="6"/>'
            + f'<rect x="{x - 120}" y="{y - 250}" width="240" height="64" rx="12" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(x, y - 204, "SCHULE", 40, INK, 900))


def backpack(col="#4F9D69"):
    return f'<rect x="-78" y="-350" width="156" height="190" rx="34" fill="{col}" stroke="{INK}" stroke-width="7"/>'


def straps():
    return "".join(f'<path d="M {sx * 28} -340 Q {sx * 40} -290 {sx * 30} -230" stroke="#2F6B45" stroke-width="10" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))


def zombie(fid, x, y, s=1.0):
    head = (f'<circle cx="0" cy="-418" r="58" fill="#BFDDA8" stroke="{INK}" stroke-width="7"/>' + face("dumb", 0, -418, INK) + eyebags()
            + f'<path d="M -30 -470 l 10 -14 l 8 12 l 10 -16 l 8 14" stroke="{INK}" stroke-width="4" fill="none"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{backpack()}{stick(fid, 0, 0, 1.0, "neutral", "both", extra=head + straps())}</g>'


def sleepface(gid, op=0):
    return g(gid, f'<circle cx="0" cy="-418" r="52" fill="#ffffff"/>'
             + "".join(f'<path d="M {sx * 19 - 11} -424 Q {sx * 19} -416 {sx * 19 + 11} -424" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))
             + f'<ellipse cx="0" cy="-394" rx="7" ry="5" fill="{INK}"/>' + eyebags(), op)


def desk(x, y, w=460):
    return (f'<rect x="{x - w / 2}" y="{y - 210}" width="{w}" height="30" rx="8" fill="#C89A5E" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - w / 2 + 20}" y="{y - 180}" width="{w - 40}" height="180" fill="#B5844A" stroke="{INK}" stroke-width="6"/>')


def progress(cur, dark=False):
    """Kleines Fortschritts-Symbol oben links: Stundenplan mit rotem Punkt (11d.4)."""
    rows = ""
    for k in range(1, 7):
        y = 150 + k * 38
        if k == cur:
            rows += f'<rect x="56" y="{y - 26}" width="138" height="34" rx="10" fill="{RED_BG}" stroke="{RED}" stroke-width="3"/><circle cx="176" cy="{y - 9}" r="9" fill="{RED}"/>'
        rows += text(70, y, f"{k}.", 24, RED if k == cur else ("#9A9088" if k > cur else INK), 900, "start")
        rows += f'<rect x="104" y="{y - 15}" width="{50 if k != cur else 50}" height="10" rx="5" fill="{"#CFC7BC" if k > cur else "#9A9088"}"/>'
    return (f'<rect x="44" y="110" width="162" height="290" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            + text(125, 156, "STUNDE", 24, INK, 900) + rows)


def badge(k, time):
    return pill(f"bd{k}", 610, 200, f"{k}. STUNDE · {time}", "red", 46, 1)


def board(x, y, w=760, h=380, lines=()):
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="14" fill="#2F4A3A" stroke="#8B5E34" stroke-width="16"/>'
            + "".join(text(x - w / 2 + 40, y - h / 2 + 70 + k * 64, t, 46, "#EDEDE2", 700, "start") for k, t in enumerate(lines)))


def beer(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -70 -120 L 70 -120 L 60 120 L -60 120 Z" fill="{YEL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M -80 -120 Q -60 -170 -20 -150 Q 0 -185 30 -150 Q 70 -170 80 -120 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M 70 -70 Q 130 -60 120 10 Q 112 60 64 50" stroke="{INK}" stroke-width="10" fill="none"/></g>')


def bar(gid, x, y, w, frac, col, label, val):
    return (text(x, y - 26, label, 38, INK, 900, "start")
            + f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="18" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            + f'<g id="{gid}"><rect x="{x + 8}" y="{y + 8}" width="{(w - 16) * frac}" height="54" rx="12" fill="{col}"/></g>'
            + text(x + w + 20, y + 50, val, 40, INK, 900, "start"))


def candy(x, y, col=PINK):
    return (f'<polygon points="{x - 90},{y - 34} {x - 50},{y} {x - 90},{y + 34}" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<polygon points="{x + 90},{y - 34} {x + 50},{y} {x + 90},{y + 34}" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="56" ry="40" fill="{col}" stroke="{INK}" stroke-width="6"/><path d="M {x - 24} {y - 30} Q {x} {y} {x - 20} {y + 30}" stroke="#ffffff" stroke-width="6" fill="none"/>')


def lolli(x, y, r=52):
    return (f'<line x1="{x}" y1="{y + r}" x2="{x}" y2="{y + r + 70}" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/><line x1="{x}" y1="{y + r}" x2="{x}" y2="{y + r + 70}" stroke="{INK}" stroke-width="3" opacity=".4"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PINK}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M {x} {y} m -6 0 a 6 6 0 1 1 12 0 a 14 14 0 1 1 -26 0 a 24 24 0 1 1 44 0 a 34 34 0 1 1 -62 0" stroke="#ffffff" stroke-width="6" fill="none"/>')


def donut(x, y, r=70):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#C89A5E" stroke="{INK}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="{r * .8}" fill="{PINK}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .3}" fill="#E1E7EE" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<rect x="{x + dx}" y="{y + dy}" width="14" height="5" rx="2" fill="{c}" transform="rotate({rot} {x + dx} {y + dy})"/>' for dx, dy, c, rot in ((-30, -40, YEL, 20), (25, -35, LILA, -30), (-45, 10, "#7BD88F", 60), (35, 20, BLUEB, 10), (0, 40, "#ffffff", -20))))


def angry(gid, op=0):
    return g(gid, f'<circle cx="0" cy="-418" r="52" fill="#F28A8A"/>'
             + f'<path d="M -34 -446 L -8 -432 M 34 -446 L 8 -432" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
             + f'<circle cx="-19" cy="-424" r="6" fill="{INK}"/><circle cx="19" cy="-424" r="6" fill="{INK}"/>'
             + f'<path d="M -20 -388 Q 0 -402 20 -388" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
             + "".join(f'<path d="M {dx} -490 q -14 -20 0 -40 q 14 -20 0 -40" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx in (-40, 0, 40)), op)


def paper6(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-6)"><rect x="-170" y="-220" width="340" height="440" rx="12" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            + text(-140, -160, "Mathe-Test", 34, INK, 900, "start") + "".join(f'<rect x="-140" y="{-110 + k * 44}" width="{200 + (k % 2) * 60}" height="12" rx="6" fill="#CFC7BC"/>' for k in range(5))
            + f'<circle cx="60" cy="140" r="78" fill="none" stroke="{RED}" stroke-width="9"/>' + text(60, 180, "6", 120, RED, 900) + '</g>')


def monitor(x, y):
    return (f'<rect x="{x - 210}" y="{y - 300}" width="420" height="270" rx="16" fill="#3A3A44" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{x - 190}" y="{y - 280}" width="380" height="230" rx="8" fill="#5BA8F5"/>'
            f'<polygon points="{x - 60},{y - 120} {x},{y - 220} {x + 60},{y - 120}" fill="#7BD88F"/><circle cx="{x + 110}" cy="{y - 220}" r="20" fill="{YEL}"/>'
            f'<rect x="{x - 20}" y="{y - 30}" width="40" height="60" fill="#3A3A44"/>')


def controller(x, y):
    return (f'<path d="M {x - 80} {y - 30} Q {x} {y - 50} {x + 80} {y - 30} Q {x + 110} {y + 40} {x + 70} {y + 40} Q {x} {y + 10} {x - 70} {y + 40} Q {x - 110} {y + 40} {x - 80} {y - 30} Z" fill="#3A3A44" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x + 40}" cy="{y - 10}" r="8" fill="{RED}"/><circle cx="{x - 40}" cy="{y - 10}" r="8" fill="#9AA3B5"/>')


def zzz(gid, x, y, op=0, col=LILA):
    return g(gid, text(x, y, "z", 46, col, 900) + text(x + 40, y - 46, "z", 60, col, 900) + text(x + 90, y - 104, "Z", 78, col, 900), op)


# ================= CUES =================
t_schule = ws("Schule"); t_denkst = ws("denkst"); t_merkt = ws("merkt"); t_bastard = ws("Bastard")
t_ha = [w for w in W if w["s"] == t_bastard][0]["e"] + 0.2
t_digga1 = ws("Digga"); t_schueler = ws("Schüler"); t_zombie = ws("Zombie"); t_rucksack = ws("Rucksack")
t_schick = ws("Schick"); t_unterricht = ws("Unterricht"); t_pennt = ws("pennt")
t_teaser = ws("Und", t_pennt); t_sechste0 = ws("sechste"); t_schlimmste = ws("schlimmste")
t_erste = ws("Erste"); t_gehirn1 = ws("Gehirn"); t_ab = ws("ab", t_gehirn1); t_sekunden = ws("Sekundenschlaf"); t_merkst = ws("merkst")
t_forscher = ws("Forscher"); t_siebzehn = ws("siebzehn"); t_langsam = ws("langsam"); t_promille = ws("Promille")
t_dritte = ws("Dritte"); t_mathe = ws("Mathe"); t_tafel = ws("Tafel"); t_kopf = ws("Kopf"); t_leer = ws("leer"); t_clown = ws("Clown")
t_ohne = ws("Ohne", t_clown); t_vierzig = ws("vierzig"); t_weniger = ws("weniger")
t_fuenfte = ws("Fünfte"); t_heiss = ws("Heißhunger"); t_hormone = ws("HungerHormone"); t_verrueckt = ws("verrückt"); t_zucker = ws("Zucker")
t_sechste = ws("Sechste", t_zucker); t_nervt = ws("nervt"); t_gefuehl = ws("Gefühlszentrum"); t_sechzig = ws("sechzig")
t_ehrlich = ws("Ehrlich"); t_kaputt = ws("kaputt"); t_woche = ws("Woche"); t_noten = ws("Noten")
t_und_aus = ws("Und", t_noten); t_ausgeschlafen = ws("ausgeschlafen"); t_sechs = ws("Sechs", t_ausgeschlafen)
t_dann1 = ws("Dann", t_sechs); t_andir = ws("Dann", t_dann1 + 0.1)
t_digga4 = ws("Digga", t_andir); t_zockst = ws("zockst"); t_vier = ws("vier", t_zockst)

# ================= SZENEN =================
# A1 Hook: Titel ab Sek. 0, er schlurft schon zur Schule (Action-Start), Augenringe, Wecker „2 Std.“
A1 = (title_bar(TITLE, TAG) + ground(1290) + school(790, 1290)
      + g("a1-fig", stick("a1", 260, 1290, 1.0, "dumb", "down", moods=("smug", "shock"), extra=eyebags()) , 1)
      + g("a1-c", clock(250, 540, 92, 2, 0) + pill("a1-cp", 250, 680, "2 Std. geschlafen", "red", 34, 1), 0)
      + pill("a1-p", 430, 760, "merkt keiner", "lila", 40, 0)
      + g("a1-ha", text(170, 640, "HA", 100, RED, 900) + text(270, 560, "HA", 66, RED, 900), 0))
scene("a1", 0, t_digga1, A1)
tw(f'tl.fromTo("#a1-fig",{{x:-120}},{{x:40,duration:{t_merkt:.2f},ease:"none"}},0);')
tw(f'tl.to("#a1",{{y:-12,duration:.3,yoyo:true,repeat:{int(t_merkt / .3)},ease:"sine.inOut"}},0);')
pop("#a1-c", 0.4, .6, .2); mood("a1", t_denkst, "dumb", "smug"); pop("#a1-p", t_merkt)
hide("#a1-c", t_ha); hide("#a1-p", t_ha); mood("a1", t_ha - .1, "smug", "shock"); pop("#a1-ha", t_ha, .5, .2)

# B Kein Schüler – Zombie mit Rucksack (wörtlich)
B = (ground(1290) + school(860, 1290)
     + g("b-s", stick("bs", 420, 1290, 1.05, "neutral", "down", extra=eyebags()) + g("b-x", xcircle(560, 760, 40)) + pill("b-p1", 420, 600, "Schüler", "white", 44, 1), 1)
     + g("b-z", zombie("bz", 420, 1290, 1.05) + pill("b-p2", 420, 560, "Zombie mit Rucksack", "red", 44, 1), 0))
scene("b", t_digga1, t_schick, B)
pop("#b-x", t_schueler + .2, .5)
hide("#b-s", t_zombie - .1); pop("#b-z", t_zombie - .1, .85, .2)
tw(f'tl.to("#bz",{{rotation:4,svgOrigin:"420 1290",duration:.35,yoyo:true,repeat:5,ease:"sine.inOut"}},{t_zombie:.3f});')

# C Teilen-Aufruf mit Chat-Animation
vid = (f'<rect x="560" y="700" width="200" height="300" rx="20" fill="{BLUEB}"/>' + text(660, 780, "z z z", 34, "#ffffff", 900)
       + f'<polygon points="640,830 640,910 710,870" fill="#ffffff"/>' + text(660, 975, "Das bist du", 24, "#ffffff", 900))
C = (big_phone(540, 860, 560, 860, "Kumpel", bubble(320, 640, "bist du wach??", False, 32) + g("c-v", vid, 0))
     + g("c-a", f'<path d="M 800 520 L 930 420" stroke="{YEL}" stroke-width="22" stroke-linecap="round"/><polygon points="960,395 900,410 940,460" fill="{YEL}"/>', 0)
     + pill("c-p", 540, 330, "Schick das einem Freund", "lila", 46, 1))
scene("c", t_schick, t_teaser, C)
pop("#c-v", t_unterricht - .3, .5, .25); pop("#c-a", t_pennt)

# D Teaser: Stundenplan, 6. Stunde rot
plan = f'<rect x="240" y="440" width="600" height="760" rx="30" fill="#ffffff" stroke="{INK}" stroke-width="7"/>' + text(540, 530, "STUNDENPLAN", 50, INK, 900)
for k, f_ in enumerate(("Deutsch", "Englisch", "Mathe", "Bio", "Sport", "Chemie")):
    y = 600 + k * 96
    plan += (f'<rect x="280" y="{y}" width="520" height="78" rx="16" fill="{RED_BG if k == 5 else "#F3ECE5"}" stroke="{RED if k == 5 else INK}" stroke-width="{5 if k == 5 else 3}"/>'
             + text(310, y + 52, f"{k + 1}.", 38, RED if k == 5 else INK, 900, "start") + text(380, y + 52, f_, 38, RED if k == 5 else INK, 800, "start"))
D = plan + g("d-x", f'<circle cx="770" cy="1119" r="30" fill="{RED}"/>' + text(770, 1133, "!", 40, "#ffffff", 900), 0) + pill("d-p", 540, 330, "Die 6. Stunde ist die schlimmste …", "red", 40, 1)
scene("d", t_teaser, t_erste, D)
pop("#d-x", t_schlimmste, .4, .25)

# E1 1. Stunde: Gehirn schaltet ab, Sekundenschlaf (Kopf kippt), merkt es nicht
E1 = (progress(1) + badge(1, "08:00") + ground(1290) + board(540, 560, 700, 300, ("Gedichtanalyse", "Goethe, 1774")) 
      + stick("e1", 540, 1290, 1.05, "neutral", "down", extra=eyebags() + sleepface("e1-z"))
      + desk(540, 1290) + zzz("e1-zz", 650, 830)
      + g("e1-off", f'<rect x="770" y="780" width="200" height="90" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(870, 840, "AUS", 46, RED, 900), 0)
      + pill("e1-p1", 830, 960, "Sekundenschlaf", "lila", 40, 0) + pill("e1-p2", 250, 830, "merkst du nicht", "red", 34, 0))
scene("e1", t_erste, t_forscher, E1, bg=BG1)
pop("#e1-off", t_ab - .2); show("#e1-z", t_ab); pop("#e1-zz", t_sekunden - .1)
tw(f'tl.to("#e1",{{rotation:9,svgOrigin:"540 1290",duration:.25,ease:"power2.in"}},{t_sekunden:.3f});')
tw(f'tl.to("#e1",{{rotation:0,duration:.12,ease:"power2.out"}},{t_merkst - .25:.3f});'); hide("#e1-z", t_merkst - .2); hide("#e1-zz", t_merkst - .2)
pop("#e1-p1", t_sekunden + .1); pop("#e1-p2", t_merkst)

# E2 Beweis: 17 Std. wach = 0,5 Promille (Quelle im Bild)
E2 = (progress(1) + badge(1, "08:00")
      + polaroid(110, 440, 860, 780, -2, clock(330, 820, 150, 5, 0) + text(330, 1040, "17 Std. wach", 46, INK, 900)
                 + g("e2-eq", text(540, 850, "=", 110, RED, 900), 0)
                 + g("e2-b", beer(760, 820, 1.0) + text(760, 1040, "0,5 ‰", 56, RED, 900), 0), "Reaktion")
      + pill("e2-src", 540, 1330, "Quelle: Dawson & Reid, Nature 1997", "white", 30, 1))
scene("e2", t_forscher, t_dritte, E2, bg=BG1)
pop("#e2-eq", t_langsam - .1); pop("#e2-b", t_promille - .9, .7, .2)

# F1 3. Stunde Mathe: Tafel voll, Kopf leer – Clownsnase (Mini-Roast nur hörbar)
F1 = (progress(3) + badge(3, "09:50") + ground(1290)
      + g("f1-b", board(540, 560, 860, 360, ("a² + b² = c²", "f(x) = 3x² − 7x + 2", "∫ x dx = ?")), 0)
      + stick("f1", 540, 1290, 1.05, "dumb", "down", extra=eyebags() + g("f1-n", f'<circle cx="0" cy="-406" r="16" fill="{RED}" stroke="{INK}" stroke-width="4"/>', 0))
      + desk(540, 1290)
      + g("f1-c", cloud(820, 860, .7, text(820, 874, "…", 60, "#9A9088", 900)), 0)
      + pill("f1-p", 820, 990 - 20, "Kopf: leer", "red", 36, 0))
scene("f1", t_dritte, t_ohne, F1, bg=BG3)
pop("#f1-b", t_mathe - .2, .9, .2); pop("#f1-c", t_kopf); pop("#f1-p", t_leer); pop("#f1-n", t_clown, .3, .2)

# F2 40 % weniger speichern (Quelle)
F2 = (progress(3) + badge(3, "09:50") + text(540, 520, "Gehirn speichert Neues:", 54, INK, 900)
      + bar("f2-a", 150, 700, 640, 1.0, LILA, "mit Schlaf", "100 %") + bar("f2-b", 150, 920, 640, .6, RED, "ohne Schlaf", "60 %")
      + pill("f2-p", 540, 1140, "− 40 %", "red", 72, 0)
      + pill("f2-src", 540, 1330, "Quelle: Yoo, Walker u. a., Nature Neuroscience 2007", "white", 26, 1))
scene("f2", t_ohne, t_fuenfte, F2, bg=BG3)
tw(f'tl.fromTo("#f2-a",{{scaleX:0,transformOrigin:"0% 50%"}},{{scaleX:1,duration:.5,ease:"power2.out"}},{t_ohne + .1:.3f});')
tw(f'tl.fromTo("#f2-b",{{scaleX:0,transformOrigin:"0% 50%"}},{{scaleX:1,duration:.5,ease:"power2.out"}},{t_vierzig - .4:.3f});')
pop("#f2-p", t_weniger, .6, .2)

# G 5. Stunde: Heißhunger, Hormone, Zucker
G = (progress(5) + badge(5, "11:40") + ground(1290)
     + stick("gf", 300, 1290, 1.05, "shock", "down", extra=eyebags() + g("g-d", drop(14, -370, .3, WATER), 0))
     + g("g-gr", text(420, 1060, "GRRR", 44, RED, 900), 0)
     + g("g-c", cloud(720, 620, 1.4, donut(640, 610, 52) + lolli(800, 600)), 0)
     + pill("g-h1", 720, 930, "Hunger-Hormon ↑", "red", 38, 0) + pill("g-h2", 720, 1020, "Satt-Hormon ↓", "lila", 38, 0)
     + g("g-z", text(720, 1200, "ZUCKER!", 96, RED, 900), 0))
scene("g", t_fuenfte, t_sechste, G, bg=BG5)
pop("#g-gr", t_heiss - .1); pop("#g-c", t_heiss + .3, .7, .2); show("#g-d", t_heiss + .2)
pop("#g-h1", t_hormone); pop("#g-h2", t_hormone + .4); pop("#g-z", t_zucker - .1, .5, .2)

# H 6. Stunde: jeder nervt – Wut, Gefühlszentrum +60 % (Quelle)
H = (progress(6) + badge(6, "12:30") + ground(1290)
     + stick("hf", 330, 1290, 1.05, "neutral", "down", extra=eyebags() + angry("h-a"))
     + stick("hk", 780, 1290, 1.0, "smile", "hold")
     + g("h-b", bubble(560, 700, "Hast du nen Stift?", False, 34), 0)
     + g("h-m", text(540, 440, "Gefühlszentrum", 44, INK, 900) + f'<rect x="200" y="470" width="680" height="60" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
         + f'<g id="h-mf"><rect x="208" y="478" width="664" height="44" rx="10" fill="{RED}"/></g>' + text(540, 600, "bis zu +60 %", 50, RED, 900), 0)
     + pill("h-src", 540, 1330, "Quelle: Yoo, Walker u. a., Current Biology 2007", "white", 28, 1))
scene("h", t_sechste, t_ehrlich, H, bg=BG6)
pop("#h-b", t_nervt - .5); show("#h-a", t_nervt + .1)
tw(f'tl.to("#hf",{{x:6,duration:.05,yoyo:true,repeat:7}},{t_nervt + .1:.3f});')
pop("#h-m", t_gefuehl - .1); tw(f'tl.fromTo("#h-mf",{{scaleX:.3,transformOrigin:"0% 50%"}},{{scaleX:1,duration:.6,ease:"power2.out"}},{t_sechzig - .2:.3f});')

# I Ehrlicher Zusatz: eine Nacht okay, jede Woche → Noten fallen
days = "".join(g(f"i-d{k}", f'<rect x="{110 + k * 176}" y="760" width="150" height="160" rx="18" fill="#3A3F5C" stroke="{INK}" stroke-width="5"/>'
                 + text(185 + k * 176, 815, d, 36, "#ffffff", 900) + text(185 + k * 176, 890, "2 Std.", 32, YEL, 900), 0) for k, d in enumerate(("Mo", "Di", "Mi", "Do", "Fr")))
I_ = (pill("i-p0", 540, 420, "Ehrlich gesagt:", "lila", 50, 1) + pill("i-p1", 540, 560, "1 Nacht = kein Drama", "lila", 44, 0) + days
      + g("i-n", f'<polyline points="250,1030 420,1060 600,1140 800,1260" fill="none" stroke="{RED}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
          + f'<polygon points="830,1290 770,1270 815,1225" fill="{RED}"/>' + text(250, 1010, "Noten", 40, RED, 900), 0))
scene("i", t_ehrlich, t_und_aus, I_, bg=BG1)
pop("#i-p1", t_kaputt - .4)
for k in range(5):
    pop(f"#i-d{k}", t_woche - .3 + k * .12, .7)
pop("#i-n", t_noten - .1, .9, .3)

# K1 Ausgeschlafen und trotzdem eine Sechs?
K1 = (ground(1290) + stick("k1", 760, 1290, 1.05, "smile", "down", moods=("shock",)) + pill("k1-p", 760, 680, "ausgeschlafen ✓", "lila", 38, 0)
      + g("k1-t", paper6(320, 880, 1.0), 0))
scene("k1", t_und_aus, t_dann1, K1)
pop("#k1-p", t_ausgeschlafen); pop("#k1-t", t_sechs - .3, .6, .25); mood("k1", t_sechs, "smile", "shock")

# K2 Flüster-Twist
K2 = f'<rect width="1080" height="1920" fill="#E9E3DA"/>' + text(540, 420, "*flüster*", 46, "#9A9088", 800) + lips(540, 820, 1.6)
scene("k2", t_dann1, t_andir, K2)

# K3 Spotlight-Roast
K3 = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + spotlight(470)
      + stick("k3", 470, 1290, 1.2, "shock", "shrug", extra=f'<circle cx="0" cy="-418" r="54" fill="{PINK}" opacity=".85"/>' + face("shock", 0, -418, INK))
      + g("k3-f", finger(620, 788, 1.0), 1))
scene("k3", t_andir, t_digga4, K3, dark=True)
tw(f'tl.fromTo("#k3-f",{{x:600}},{{x:0,duration:.3,ease:"power3.out"}},{t_andir + 0.05:.3f});')

# L Loop: nachts zocken bis 4 – Titel wieder da (führt zurück zum Hook)
glow = f'<ellipse cx="500" cy="880" rx="330" ry="260" fill="#5BA8F5" opacity=".10"/><ellipse cx="520" cy="880" rx="200" ry="160" fill="#5BA8F5" opacity=".10"/>'
L = (title_bar(TITLE, TAG) + glow + monitor(720, 1000) + f'<rect x="440" y="1000" width="560" height="26" rx="8" fill="#6B5A4A" stroke="{INK}" stroke-width="5"/>'
     + stick("l", 330, 1290, 1.05, "smug", "both", white=True, extra=f'<circle cx="0" cy="-418" r="52" fill="#CFE6FF"/>' + face("smug", 0, -418, INK) + eyebags())
     + controller(434, 1032)
     + g("l-c", clock(860, 520, 90, 4, 0, "#ffffff") + text(860, 670, "04:00", 44, YEL, 900), 0))
scene("l", t_digga4, TOTAL, L, dark=True)
pop("#l-c", t_vier - .2, .6, .2)

# ================= UNTERTITEL =================
REPL = [("zwei Stunden", "2 Stunden"),
        ("siebzehn", "17"), ("null Komma fünf Promille", "0,5 Promille"), ("vierzig Prozent", "40 %"), ("sechzig Prozent", "60 %")]
SW = []   # Schimpfwörter nur hörbar: auf Wortebene entfernen
for i, w in enumerate(W):
    c = re.sub(r"\W", "", w["t"])
    if c in ("Opfer", "Bastard", "Clown"):
        if c != "Opfer":
            SW.pop()   # „du“ davor
            SW[-1] = dict(SW[-1], t=re.sub(r"[,]$", "", SW[-1]["t"]) + w["t"][-1])
        continue
    SW.append(dict(w))
sents = []; cur = []
for w in SW:
    cur.append(w)
    if re.search(r"[.?!]$", w["t"]):
        sents.append(cur); cur = []
if cur:
    sents.append(cur)
NOSPLIT = {("null", "Komma"), ("Komma", "fünf"), ("fünf", "Promille."), ("vierzig", "Prozent"), ("sechzig", "Prozent"), ("zwei", "Stunden"), ("siebzehn", "Stunden"), ("bis", "vier."), ("die", "Schule"), ("in", "die")}


def split(ws_):
    L = lambda a: len(" ".join(x["t"] for x in a))
    if L(ws_) <= 46:
        return [ws_]
    best = None
    for i in range(2, len(ws_) - 1):
        if (ws_[i - 1]["t"], ws_[i]["t"]) in NOSPLIT:
            continue
        sc = abs(L(ws_[:i]) - L(ws_[i:])) - (20 if re.search(r"[:,]$", ws_[i - 1]["t"]) else 0) - (6 if ws_[i]["t"] in ("und", "so", "der", "dein", "Und") else 0)
        if best is None or sc < best[0]:
            best = (sc, i)
    i = best[1]
    return split(ws_[:i]) + split(ws_[i:])


sents = [p_ for s_ in sents for p_ in split(s_)]
blocks = []
for s_ in sents:
    txt = " ".join(w["t"] for w in s_)
    for a, b in REPL:
        txt = txt.replace(a, b)
    if False:
        blocks[-1]["txt"] += " " + txt; blocks[-1]["e"] = s_[-1]["e"]
    else:
        blocks.append({"txt": txt, "s": s_[0]["s"], "e": s_[-1]["e"]})
subs = []
for k, b in enumerate(blocks):
    assert not re.search(r"Opfer|Bastard|Clown", b["txt"]), b
    nxt = blocks[k + 1]["s"] if k + 1 < len(blocks) else TOTAL
    end = nxt if (nxt - b["e"] < 0.8 or k + 1 == len(blocks)) else b["e"] + 0.25
    subs.append(f'<div id="sub{k}" class="clip sub" data-start="{b["s"]:.3f}" data-duration="{end-b["s"]:.3f}" data-track-index="9">{html.escape(b["txt"])}</div>')
# ================= HTML =================
scene_html = []
for sid, t0, t1, inner, dark in SCENES:
    scene_html.append(f'<div id="sc-{sid}" class="clip scene" data-start="{t0:.3f}" data-duration="{max(0.05, min(t1, TOTAL)-t0):.3f}" data-track-index="1">'
                      f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><rect width="1080" height="1920" fill="{BGS[sid]}"/>{inner}</svg></div>')
doc_ = f'''<!doctype html>
<html lang="de" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Zwei Stunden Schlaf</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {BG}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: Nunito, sans-serif; }}
      .scene {{ position: absolute; inset: 0; }}
      .scene svg {{ display: block; }}
      .sub {{ position: absolute; left: 100px; width: 880px; top: 1440px; text-align: center; z-index: 20; font-family: Nunito, sans-serif;
        font-weight: 900; font-size: 60px; line-height: 1.22; color: #ffffff; text-shadow: 4px 0px 0 #140F0C, -4px 0px 0 #140F0C, 0px 4px 0 #140F0C, 0px -4px 0 #140F0C, 3px 3px 0 #140F0C, -3px 3px 0 #140F0C, 3px -3px 0 #140F0C, -3px -3px 0 #140F0C, 0 6px 10px rgba(0,0,0,.35); }}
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
