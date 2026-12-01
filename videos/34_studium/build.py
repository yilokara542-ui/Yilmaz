#!/usr/bin/env python3
"""Video 34 „Studium garantiert guten Job?“ (Viral-Regeln, DiMario) – Format D „Strichmännchen-Mythos“ (Skill 11c).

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


def feed_phone(fid, x, y, s=1.0):
    """Handy mit scrollendem Feed (Karten laufen nach oben)."""
    w, h = 220, 390
    cards = "".join(f'<rect x="{-w * .38}" y="{-h * .42 + k * 120}" width="{w * .76}" height="100" rx="14" fill="{c}"/>'
                    f'<circle cx="{w * .25}" cy="{-h * .42 + k * 120 + 50}" r="10" fill="#ffffff"/>' for k, c in enumerate(("#F1A1A4", "#BFE3F5", "#F4C23E", "#C9B8F0", "#7BD88F", "#F1A1A4", "#BFE3F5", "#F4C23E")))
    return (f'<g transform="translate({x},{y}) scale({s})"><defs><clipPath id="{fid}-clip"><rect x="{-w * .42}" y="{-h * .44}" width="{w * .84}" height="{h * .88}" rx="20"/></clipPath></defs>'
            f'{phone(0, 0, w, h, "#ffffff")}<g clip-path="url(#{fid}-clip)"><g id="{fid}-feed">{cards}</g></g></g>')


def scroll(fid, t0, t1, step=120):
    n = max(1, int((t1 - t0) / 0.7))
    tw(f'tl.fromTo("#{fid}-feed",{{y:0}},{{y:-{step * 3},duration:{(t1 - t0):.2f},ease:"steps({n})"}},{t0:.3f});')


def lying(fid, x, y, s=1.0, mood="neutral", extra=""):
    """Liegende Standard-Figur (Kopf links)."""
    return f'<g transform="translate({x},{y}) rotate(-90) scale({s})">{stick(fid, 0, 0, 1.0, mood, "hold", extra=extra)}</g>'


def bed(x, y, w=700):
    return (f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="70" rx="16" fill="#C9B8F0" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - w / 2}" y="{y + 70}" width="24" height="90" fill="#8E6BC9" stroke="{INK}" stroke-width="5"/><rect x="{x + w / 2 - 24}" y="{y + 70}" width="24" height="90" fill="#8E6BC9" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - w / 2 + 10}" y="{y - 40}" width="140" height="50" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>')


def thumb(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-40" width="140" height="190" rx="50" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-45" y="-170" width="90" height="160" rx="45" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M -30 -150 Q 0 -165 30 -150" stroke="#D8B494" stroke-width="5" fill="none"/></g>')


def dumbbell(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-12" width="180" height="24" rx="10" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<rect x="{sx * 90 - 22}" y="-55" width="44" height="110" rx="12" fill="#3A3A44" stroke="{INK}" stroke-width="5"/>' for sx in (-1, 1)) + '</g>')


def coin(x, y, r=40):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL}" stroke="{INK}" stroke-width="5"/>' + text(x, y + r * .35, "€", r, "#B8860B", 900)


def clock(x, y, r=150, hh=2, mm=0, col="#ffffff", ink=INK):
    import math
    ah = math.radians((hh % 12) * 30 + mm * .5 - 90); am = math.radians(mm * 6 - 90)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{ink}" stroke-width="8"/>'
            + "".join(f'<line x1="{x + (r - 22) * math.cos(math.radians(k * 30)):.0f}" y1="{y + (r - 22) * math.sin(math.radians(k * 30)):.0f}" x2="{x + (r - 8) * math.cos(math.radians(k * 30)):.0f}" y2="{y + (r - 8) * math.sin(math.radians(k * 30)):.0f}" stroke="{ink}" stroke-width="6"/>' for k in range(12))
            + f'<line x1="{x}" y1="{y}" x2="{x + r * .5 * math.cos(ah):.0f}" y2="{y + r * .5 * math.sin(ah):.0f}" stroke="{ink}" stroke-width="12" stroke-linecap="round"/>'
            + f'<line x1="{x}" y1="{y}" x2="{x + r * .75 * math.cos(am):.0f}" y2="{y + r * .75 * math.sin(am):.0f}" stroke="{ink}" stroke-width="7" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="10" fill="{ink}"/>')


def eyebags(k=1.0, col="#6E5A8A"):
    return "".join(f'<path d="M {sx * 19 - 11} -418 Q {sx * 19} -411 {sx * 19 + 11} -418" stroke="{col}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M {sx * 19 - 12} -414 Q {sx * 19} -405 {sx * 19 + 12} -414" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))


def panda_face(x, y, r=150):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<circle cx="{x + sx * r * .62}" cy="{y - r * .78}" r="{r * .28}" fill="{INK}"/>' for sx in (-1, 1))
            + "".join(f'<ellipse cx="{x + sx * r * .36}" cy="{y - r * .08}" rx="{r * .24}" ry="{r * .3}" fill="{INK}" transform="rotate({sx * 20} {x + sx * r * .36} {y - r * .08})"/><circle cx="{x + sx * r * .36}" cy="{y - r * .1}" r="{r * .07}" fill="#ffffff"/>' for sx in (-1, 1))
            + f'<ellipse cx="{x}" cy="{y + r * .25}" rx="{r * .12}" ry="{r * .08}" fill="{INK}"/><path d="M {x - r * .2} {y + r * .45} Q {x} {y + r * .35} {x + r * .2} {y + r * .45}" stroke="{INK}" stroke-width="6" fill="none"/>')


def raincloud(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' + "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/>' for a, b, r in ((-60, 0, 50), (0, -30, 60), (60, 0, 50)))
            + f'<rect x="-100" y="0" width="200" height="40" fill="#9AA3B5"/>' + "".join(f'<line x1="{a}" y1="60" x2="{a - 12}" y2="100" stroke="{WATER}" stroke-width="7" stroke-linecap="round"/>' for a in (-50, 0, 50)) + '</g>')


# ================= CUES =================
t_studium = ws("Studium"); t_job0 = ws("Job"); t_du_f = ws("Du", t_job0); t_bastard = ws("Bastard")
t_ha = [w for w in W if w["s"] == t_job0][0]["e"] + 0.15; t_gag = t_du_f - 0.3
t_digga1 = ws("Digga"); t_vertrag = ws("Arbeitsvertrag"); t_ticket = ws("Eintrittskarte")
t_und_b = ws("Und", t_ticket); t_teaser = ws("Bitterste")
t_wie = ws("Wie", t_teaser); t_fahren = ws("fahren"); t_auto = ws("Auto")
t_genau = ws("Genau"); t_medien = ws("Medienwissenschaft"); t_tuete = ws("Tüte")
t_2022 = ws("Zweitausendzweiundzwanzig"); t_dzhw = ws("Hochschulforschung")
t_ergebnis = ws("Ergebnis"); t_digga2 = ws("Digga", t_ergebnis); t_dritte = ws("Dritte"); t_bricht = ws("bricht")
t_und_f = ws("Und", t_bricht); t_fuenfte = ws("Fünfte"); t_studieren = ws("studieren", t_fuenfte)
t_fair = ws("Fair"); t_arbeitslos = ws("arbeitslos"); t_garantiert = ws("garantiert", t_arbeitslos); t_nein1 = ws("Nein", t_garantiert)
t_was = ws("Was", t_nein1); t_job = ws("Job", t_was); t_gehalt = ws("Gehalt"); t_gar = ws("Gar", t_gehalt); t_schulden = ws("Schulden")
t_so = ws("So", t_schulden); t_praktika = ws("Praktika"); t_leute = ws("Leute", t_praktika); t_zeigen = ws("zeigen", t_leute)
t_und_j = ws("Und", ws("Noten")); t_bitter2 = ws("Bitterste", t_und_j); t_typ = ws("Typ"); t_erfahrung = ws("Berufserfahrung"); t_chef = ws("Chef")
t_digga3 = ws("Digga", t_chef); t_trotzdem = ws("trotzdem")

TAG = "Mythos #34"


def gradcap():
    """Doktorhut (Figur-Koordinaten, Kopf bei 0,-418)."""
    return (f'<rect x="-42" y="-482" width="84" height="26" rx="4" fill="{INK}"/>'
            f'<polygon points="-92,-482 0,-512 92,-482 0,-452" fill="{INK}"/>'
            f'<path d="M 0 -482 L 74 -476 L 74 -440" stroke="{YEL}" stroke-width="6" fill="none"/><circle cx="74" cy="-436" r="8" fill="{YEL}"/>')


def tie():
    return f'<polygon points="0,-344 -12,-330 0,-250 12,-330" fill="{RED}" stroke="{INK}" stroke-width="3"/>'


def diploma(x, y, s=1.0, rot=-12):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-110" y="-28" width="220" height="56" rx="26" fill="#FFF8E6" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="-110" cy="0" rx="14" ry="28" fill="#F2E6C6" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-14" y="-30" width="28" height="60" fill="{RED}" stroke="{INK}" stroke-width="3"/></g>')


def doc(x, y, title, col="#ffffff", lines=4, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-160" width="240" height="320" rx="12" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            + text(0, -110, title, 30, INK, 900) + "".join(f'<rect x="-90" y="{-70 + k * 40}" width="{180 - (k % 2) * 50}" height="12" rx="6" fill="#CFC7BC"/>' for k in range(lines)) + '</g>')


def ticket(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -170 -80 L 170 -80 L 170 -24 A 24 24 0 0 0 170 24 L 170 80 L -170 80 L -170 24 A 24 24 0 0 0 -170 -24 Z" fill="{YEL}" stroke="{INK}" stroke-width="6"/>'
            f'<line x1="80" y1="-70" x2="80" y2="70" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + text(-45, 15, "EINTRITT", 40, INK, 900) + '</g>')


def license(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-170" y="-105" width="340" height="210" rx="20" fill="#F4C9D6" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-145" y="-75" width="100" height="130" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' + face("smug", -95, -12, INK, .8)
            + text(60, -40, "Führerschein", 28, INK, 900) + "".join(f'<rect x="-20" y="{-10 + k * 30}" width="{150 - k * 30}" height="12" rx="6" fill="#ffffff"/>' for k in range(3)) + '</g>')


def register(x, y):
    return (f'<rect x="{x - 280}" y="{y - 200}" width="560" height="200" fill="#5A4A3A" stroke="#ffffff" stroke-width="5"/>'
            f'<rect x="{x + 40}" y="{y - 340}" width="200" height="140" rx="14" fill="#9AA3B5" stroke="#ffffff" stroke-width="5"/>'
            f'<rect x="{x + 70}" y="{y - 320}" width="140" height="44" rx="6" fill="#7BD88F"/>' + text(x + 140, y - 286, "4,99 €", 30, INK, 900)
            + f'<path d="M {x - 220} {y - 200} L {x - 200} {y - 330} L {x - 90} {y - 330} L {x - 70} {y - 200} Z" fill="#E9C48A" stroke="#ffffff" stroke-width="4"/>')


def door(x, y):
    return (f'<rect x="{x - 70}" y="{y - 260}" width="140" height="260" rx="8" fill="#C89A5E" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="{x + 40}" cy="{y - 130}" r="9" fill="{INK}"/>' + text(x, y - 280, "EXIT", 30, RED, 900))


def chair(x, y):
    return (f'<rect x="{x - 70}" y="{y - 330}" width="140" height="200" rx="30" fill="#3A3A44" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - 90}" y="{y - 150}" width="180" height="40" rx="14" fill="#3A3A44" stroke="{INK}" stroke-width="6"/>'
            f'<line x1="{x}" y1="{y - 110}" x2="{x}" y2="{y - 20}" stroke="{INK}" stroke-width="10"/><line x1="{x - 60}" y1="{y}" x2="{x + 60}" y2="{y}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')


# ================= SZENEN =================
# A1 Hook: Titel ab Sek. 0, Figur mit Doktorhut wirft Diplom hoch (mitten in der Aktion), Gedankenblase Traumjob – HA HA
A1 = (title_bar("Studium = guter Job?", TAG) + ground(1290) + stick("a1", 360, 1290, 1.2, "laugh", "up", extra=gradcap())
      + g("a1-d", diploma(430, 560, .9), 1)
      + g("a1-c", cloud(760, 560, 1.1, f'<g transform="translate(760,560)"><rect x="-70" y="-40" width="140" height="90" rx="12" fill="#8E6B4A" stroke="{INK}" stroke-width="5"/><rect x="-26" y="-60" width="52" height="24" rx="8" fill="none" stroke="{INK}" stroke-width="5"/>' + text(0, 22, "€€€", 34, YEL, 900) + '</g>'), 0)
      + g("a1-ha", text(820, 1200, "HA", 100, RED, 900) + text(920, 1130, "HA", 66, RED, 900)))
scene("a1", 0, t_gag, A1)
tw(f'tl.fromTo("#a1-d",{{y:0,rotation:0,svgOrigin:"430 560"}},{{y:-120,rotation:200,svgOrigin:"430 560",duration:.6,yoyo:true,repeat:1,ease:"power1.out"}},0);')
pop("#a1-c", t_studium + 0.2); pop("#a1-ha", t_ha, .5, .2)

# A2 Gag – Beleidigung (ohne Untertitel; kein Zoom/Wackeln; roter Blitz + Sting bei „Bastard“)
A2 = (ground(1290) + stick("a2", 330, 1290, 1.25, "shock", "down", extra=gradcap()) + g("a2-fg", finger(470, 760, 1.0), 1)
      + f'<rect id="a2-red" x="0" y="0" width="1080" height="1920" fill="none" stroke="{RED}" stroke-width="60" opacity="0"/>')
scene("a2", t_gag, t_digga1, A2)
tw(f'tl.fromTo("#a2-fg",{{x:700}},{{x:0,duration:.35,ease:"power3.out"}},{t_gag + 0.05:.3f});')
tw(f'tl.to("#a2-fg",{{x:-24,duration:.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_gag + 0.5:.3f});')
tw(f'tl.fromTo("#a2-red",{{opacity:0}},{{opacity:.8,duration:.15,yoyo:true,repeat:1}},{t_bastard:.3f});')

# B Bachelor = kein Arbeitsvertrag, sondern Eintrittskarte
B = (g("b-c", doc(290, 820, "Arbeitsvertrag") + xcircle(290, 1030, 40), 0) + g("b-t", ticket(740, 820, 1.0) + checkcircle(740, 1030, 40), 0)
     + text(540, 430, "Bachelor =", 64, INK, 900) + g("b-p", pill("b-pp", 540, 1200, "Mehr nicht.", "red", 50, 1), 0))
scene("b", t_digga1, t_und_b, B)
pop("#b-c", t_vertrag - 0.1); pop("#b-t", t_ticket - 0.1); pop("#b-p", t_ticket + 0.9)

# C Teaser
hour = (f'<g transform="translate(540,900)"><path d="M -90 -150 L 90 -150 L 10 0 L 90 150 L -90 150 L -10 0 Z" fill="#ffffff" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M -50 -110 L 50 -110 L 0 -20 Z" fill="{YEL}"/><path d="M -60 140 L 60 140 L 0 80 Z" fill="{YEL}"/></g>')
C = hour + pill("c-p", 540, 520, "Das Bitterste kommt am Ende …", "red", 46, 0)
scene("c", t_und_b, t_wie, C)
pop("#c-p", t_teaser - 0.1)

# D Vergleich: Führerschein – darfst fahren, aber kein Auto geschenkt
D = (license(540, 640, 1.2) + pill("d-p1", 540, 420, "Du darfst fahren", "lila", 46, 0)
     + g("d-a", car(540, 1080, "#5C7FBF", 2.6) + xcircle(780, 980, 46) + pill("d-p2", 540, 1250, "kein Auto geschenkt", "red", 44, 1), 0))
scene("d", t_wie, t_genau, D)
pop("#d-p1", t_fahren - 0.1); pop("#d-a", t_auto - 0.2)

# E (dunkel) Roast: 5 Jahre Medienwissenschaft – „Mit Tüte?“
bub = (f'<rect x="440" y="440" width="380" height="130" rx="40" fill="#ffffff"/><path d="M 500 568 L 470 620 L 560 568 Z" fill="#ffffff"/>' + text(630, 525, "Mit Tüte?", 52, INK, 900))
E = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + register(560, 1290) + stick("e", 300, 1290, 1.15, "neutral", "both", white=True, extra=gradcap().replace(INK, "#ffffff"))
     + g("e-p", pill("e-pp", 540, 330, "5 Jahre Medienwissenschaft", "lila", 42, 1), 0) + g("e-b", bub, 0))
scene("e", t_genau, t_2022, E, dark=True)
pop("#e-p", t_medien - 0.2); pop("#e-b", t_tuete - 0.4)

# F Beweis 2022 – DZHW, Quelle im Bild
F = (polaroid(150, 480, 780, 700, 3, "".join(stick(f"fs{k}", 300 + k * 170, 1080, .55, "neutral", "down", extra=gradcap()) for k in range(3)), "2022")
     + pill("f-p", 540, 390, "Zentrum für Hochschulforschung", "lila", 40, 0) + pill("f-src", 540, 1300, "Quelle: DZHW, Studienabbruch-Studie 2022", "white", 30, 1))
scene("f", t_2022, t_ergebnis, F)
pop("#f-p", t_dzhw - 0.3)

# G1 Ergebnis?
scene("g1", t_ergebnis, t_digga2, qmark(540, 860, 300))

# G2 Fast jeder Dritte bricht ab – jeder Fünfte im Job ohne Studium
row3 = "".join(stick(f"g2a{k}", 200 + k * 140, 900, .55, "smile" if k < 2 else "sad", "down", extra=gradcap()) for k in range(3))
row5 = "".join(stick(f"g2b{k}", 140 + k * 110, 1290, .45, "smile" if k < 4 else "neutral", "down", extra=(gradcap() if k < 4 else f'<rect x="-40" y="-330" width="80" height="120" rx="10" fill="{RED}" opacity=".85"/>')) for k in range(5))
G2 = (row3 + door(720, 900) + g("g2-p1", pill("g2-p1b", 540, 420, "fast jeder Dritte bricht ab", "red", 44, 1), 0)
      + ground(900, 120, 860) + ground(1290, 80, 700)
      + g("g2-r5", row5 + pill("g2-p2", 860, 1130, "jeder Fünfte:", "red", 34, 1) + pill("g2-p3", 860, 1210, "Job ohne Studium", "red", 34, 1), 0))
scene("g2", t_digga2, t_fair, G2)
pop("#g2-p1", t_dritte); tw(f'tl.to("#g2a2",{{x:470,duration:.9,ease:"power1.inOut"}},{t_bricht:.3f});')
pop("#g2-r5", t_fuenfte - 0.2)

# H Fair bleibt fair: seltener arbeitslos – aber garantiert? Nein
H = (f'<line x1="200" y1="1100" x2="880" y2="1100" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
     + g("h-b1", f'<rect x="280" y="980" width="180" height="120" rx="10" fill="#7BD88F" stroke="{INK}" stroke-width="5"/>', 0)
     + g("h-b2", f'<rect x="620" y="760" width="180" height="340" rx="10" fill="#F1A1A4" stroke="{INK}" stroke-width="5"/>', 0)
     + text(370, 1160, "mit Abschluss", 34, INK, 900) + text(710, 1160, "ohne", 34, INK, 900) + text(540, 680, "arbeitslos", 44, INK, 900)
     + pill("h-p1", 540, 420, "Fair bleibt fair", "lila", 50, 1) + g("h-p2", pill("h-p2b", 540, 540, "garantiert? Nein.", "red", 50, 1), 0))
scene("h", t_fair, t_was, H)
tw(f'tl.fromTo("#h-b1",{{opacity:1,scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.5}},{t_arbeitslos - 0.3:.3f});')
tw(f'tl.fromTo("#h-b2",{{opacity:1,scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.5}},{t_arbeitslos - 0.1:.3f});')
pop("#h-p2", t_nein1 - 0.3)

# I Was der Abschluss allein garantiert – ✕-Liste – gar nichts – nur Schulden
rows = [("i-r0", "Einen Job", t_job), ("i-r1", "Ein gutes Gehalt", t_gehalt)]
I_ = text(540, 400, "Was der Abschluss garantiert:", 52, INK, 900)
for k, (rid, t, tt) in enumerate(rows):
    I_ += listrow(rid, 110, 570 + k * 150, 860, t, "x", 44)
I_ += g("i-gn", text(540, 1000, "gar nichts", 120, RED, 900), 0) + g("i-s", pill("i-sp", 540, 1180, "nur Schulden", "red", 48, 1), 0)
scene("i", t_was, t_so, I_)
for rid, t, tt in rows:
    pop(f"#{rid}", tt - 0.15, .85)
pop("#i-gn", t_gar, .5, .2); pop("#i-s", t_schulden - 0.1)

# J So geht's – Checkliste
rows2 = [("j-r0", "Praktika machen", t_praktika), ("j-r1", "Leute kennenlernen", t_leute), ("j-r2", "Zeigen, was du kannst", t_zeigen)]
J = text(540, 420, "So geht's:", 64, INK, 900)
for k, (rid, t, tt) in enumerate(rows2):
    J += listrow(rid, 110, 600 + k * 160, 860, t, "check", 42)
scene("j", t_so, t_und_j, J)
for rid, t, tt in rows2:
    pop(f"#{rid}", tt - 0.15, .85)

# K Auflösung Teaser: der Typ ohne Studium ist dein Chef
K = (ground(1290) + chair(250, 1290) + stick("kb", 360, 1290, 1.05, "smug", "both", extra=tie())
     + stick("ky", 780, 1290, 1.05, "neutral", "hold", moods=("sad",), extra=gradcap())
     + pill("k-p0", 540, 420, "Das Bitterste:", "red", 50, 1) + g("k-p1", pill("k-p1b", 360, 600, "3 Jahre Erfahrung", "lila", 40, 1), 0)
     + g("k-p2", pill("k-p2b", 360, 720, "Chef", "red", 50, 1), 0))
scene("k", t_und_j, t_digga3, K)
pop("#k-p1", t_erfahrung - 0.2); pop("#k-p2", t_chef - 0.1); mood("ky", t_chef, "neutral", "sad")

# L Loop: Titel wieder da, Figur mit Doktorhut
L = (title_bar("Studium = guter Job?", TAG) + ground(1290) + stick("l", 360, 1290, 1.2, "smile", "up", extra=gradcap()) + g("l-d", diploma(430, 560, .9), 1)
     + g("l-c", cloud(760, 560, 1.1, text(760, 580, "Traumjob?", 40, INK, 900)), 0))
scene("l", t_digga3, TOTAL, L)
pop("#l-c", t_trotzdem)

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
    txt = txt0.replace("Du Opfer denkst", "Du denkst").replace("Zweitausendzweiundzwanzig", "2022").replace("fünf Jahre", "5 Jahre").replace("drei Jahre", "3 Jahre")  # „Opfer“ nur hörbar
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
    <title>Studium</title>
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
