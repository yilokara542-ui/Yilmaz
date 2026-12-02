#!/usr/bin/env python3
"""Video 35 „Immer zuerst schreiben?“ (Viral-Learnings 11d, DiMario) – Format D „Strichmännchen-Mythos“ (Skill 11c).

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


BGS = {}


def scene(sid, t0, t1, inner, dark=False):
    SCENES.append((sid, t0, t1, inner, dark))
    BGS[sid] = BG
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
t_zuerst = ws("zuerst"); t_haha = ws("ignoriert"); t_bastard = ws("Bastard")
t_ha = [w for w in W if w["s"] == t_bastard][0]["e"] + 0.15
t_digga1 = ws("Digga"); t_mann = ws("Mann"); t_push = ws("PushBenachrichtigung")
t_schick = ws("Schick"); t_hey1 = ws("Hey", t_schick); t_teaser = ws("Härteste")
t_wenn = ws("Wenn", t_teaser); t_sicher = ws("sicher"); t_laeufst = ws("läufst"); t_langweilig = ws("langweilig")
t_wie = ws("Wie", t_langweilig); t_radio = ws("Radio"); t_umschalten = ws("schaltest"); t_lied = ws("Lied", t_umschalten); t_clown = ws("Clown")
t_2011 = ws("Zweitausendelf"); t_profile = ws("Profile"); t_mag = ws("mag", t_profile); t_unklar = ws("unklar")
t_ergebnis = ws("Ergebnis"); t_digga2 = ws("Digga", t_ergebnis); t_attraktiv = ws("attraktivsten"); t_wussten = ws("wussten")
t_ehrlich = ws("Ehrlich"); t_bisschen = ws("bisschen", t_ehrlich)
t_so = ws("So", t_bisschen); t_dreimal = ws("dreimal"); t_fragen = ws("Fragen"); t_leben = ws("Leben", t_fragen)
t_und_w = ws("Und", t_leben); t_antwortet2 = ws("antwortet", t_und_w); t_dann1 = ws("Dann", t_antwortet2); t_andir = ws("Dann", t_dann1 + 0.1)
t_digga3 = ws("Digga", t_andir); t_hey2 = ws("Hey", t_digga3)

TAG = "Dating #35"
BLUEB = "#3B82F6"; GREYB = "#E4E1DC"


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


# ================= SZENEN =================
# A1 Hook: Titel ab Sek. 0; er schreibt schon (Action-Start) – blaue Blasen stapeln sich, sie liest nur – keine Antwort (ignoriert) – HA HA
mine = [("Hey", 0.0), ("Hey :)", 0.35), ("Wie war dein Tag?", 0.7), ("Heyyy??", 1.05)]
chat = "".join(bubble(930, 640 + k * 100, t, True, 34, f"a1-m{k}") for k, (t, dt) in enumerate(mine))
A1 = (title_bar("Zuerst schreiben?", TAG) + ground(1290) + stick("a1", 210, 1290, 1.05, "smile", "hold", moods=("shock",))
      + big_phone(720, 860, 520, 820, "Sie", chat + g("a1-r", text(930, 1170, "Gelesen ✓✓", 30, "#7A8090", 800, "end") + text(500, 1100, "…", 60, "#CFC7BC", 900)))
      + g("a1-ha", text(240, 640, "HA", 100, RED, 900) + text(340, 570, "HA", 66, RED, 900)))
scene("a1", 0, t_digga1, A1)
for k, (t, dt) in enumerate(mine):
    pop(f"#a1-m{k}", t_zuerst - 0.4 + dt, .7)
pop("#a1-r", t_haha - 0.05, .6); mood("a1", t_haha + 0.3, "smile", "shock"); pop("#a1-ha", t_ha, .5, .2)

# B Du bist kein Mann – du bist eine Push-Benachrichtigung (Sperrbildschirm, sie wischt weg)
lock = (f'<rect x="250" y="360" width="580" height="1000" rx="70" fill="#3A3A44" stroke="{INK}" stroke-width="8"/>'
        f'<rect x="274" y="384" width="532" height="952" rx="54" fill="#C9B8F0"/>' + text(540, 560, "21:47", 120, "#ffffff", 900)
        + g("b-n", f'<rect x="300" y="640" width="480" height="140" rx="30" fill="#ffffff" opacity=".95"/><rect x="326" y="668" width="70" height="70" rx="16" fill="{BLUEB}"/>'
            + text(420, 700, "Du", 32, INK, 900, "start") + text(420, 748, "Hey", 30, "#7A8090", 800, "start"), 1))
B = lock + g("b-th", f'<g transform="translate(860,760)"><rect x="-40" y="-20" width="80" height="170" rx="40" fill="{SKIN}" stroke="{INK}" stroke-width="6"/></g>', 0) + pill("b-p", 540, 1430 - 140, "kein Mann · nur Push", "red", 40, 0)
scene("b", t_digga1, t_schick, B)
pop("#b-th", t_push); tw(f'tl.to("#b-n",{{x:-520,opacity:0,duration:.35,ease:"power2.in"}},{t_push + 0.5:.3f});')
tw(f'tl.to("#b-th",{{x:-420,duration:.35,ease:"power2.in"}},{t_push + 0.5:.3f});'); pop("#b-p", t_mann)

# C Teilen-Aufruf: Chat mit Kumpel, Video wird gesendet, gelber Pfeil
C = (big_phone(540, 860, 560, 860, "Kumpel", bubble(320, 640, "schreibst du ihr schon wieder??", False, 28)
                + g("c-v", f'<rect x="560" y="700" width="200" height="300" rx="20" fill="{BLUEB}"/><polygon points="640,810 640,890 710,850" fill="#ffffff"/>' + text(660, 970, "Das bist du", 24, "#ffffff", 900), 0))
     + g("c-a", f'<path d="M 800 520 L 930 420" stroke="{YEL}" stroke-width="22" stroke-linecap="round"/><polygon points="960,395 900,410 940,460" fill="{YEL}"/>', 0)
     + pill("c-p", 540, 330, "Schick das einem Freund", "lila", 46, 1))
scene("c", t_schick, t_teaser - 0.15, C)
pop("#c-v", t_hey1 - 0.6, .5, .25); pop("#c-a", t_hey1)

# D Teaser: Das Härteste kommt am Ende
hour = (f'<g transform="translate(540,900)"><path d="M -90 -150 L 90 -150 L 10 0 L 90 150 L -90 150 L -10 0 Z" fill="#ffffff" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M -50 -110 L 50 -110 L 0 -20 Z" fill="{YEL}"/><path d="M -60 140 L 60 140 L 0 80 Z" fill="{YEL}"/></g>')
D = hour + pill("d-p", 540, 520, "Das Härteste kommt am Ende …", "red", 46, 1)
scene("d", t_teaser - 0.15, t_wenn, D)

# E Du bist sicher – du läufst nicht weg – langweilig
E = (ground(1290) + stick("e", 300, 1290, 1.05, "smile", "hold") + woman("ew", 780, 1290, 1.05, "neutral", "down", moods=("sad",))
     + pill("e-p1", 300, 640, "sicher", "lila", 46, 0) + pill("e-p2", 300, 740, "läuft nicht weg", "lila", 38, 0)
     + g("e-z", text(880, 700, "z z z", 64, LILA, 900) + pill("e-p3", 780, 600, "langweilig", "red", 46, 1), 0))
scene("e", t_wenn, t_wie, E)
pop("#e-p1", t_sicher); pop("#e-p2", t_laeufst); pop("#e-z", t_langweilig); mood("ew", t_langweilig, "neutral", "sad")

# F Vergleich: Lied in Dauerschleife im Radio – umschalten – du bist dieses Lied
F = (radio2(540, 900) + text(540, 1180, "♪", 90, LILA, 900) + pill("f-p1", 540, 560, "Jeden Tag im Radio", "white", 42, 0)
     + g("f-x", xcircle(760, 720, 40) + pill("f-p2", 540, 1290, "umgeschaltet", "red", 42, 1), 0)
     + g("f-du", pill("f-p3", 655, 855, "= DU", "red", 40, 1), 0))
scene("f", t_wie, t_2011, F)
pop("#f-p1", t_radio - 0.2); pop("#f-x", t_umschalten); pop("#f-du", t_lied - 0.1)

# G Beweis 2011: Profile – „mag dich“ vs. „unklar“, Quelle im Bild
G = (polaroid(130, 470, 820, 760, 2, profile_card(330, 840, "mag dich", "ok", .8) + profile_card(540, 840, "mag dich", "ok", .8)
              + g("g-q", profile_card(750, 840, "unklar ?", "q", .8), 0), "2011")
     + pill("g-src", 540, 1330, "Quelle: Whitchurch, Wilson & Gilbert, Psychological Science 2011", "white", 24, 1))
scene("g", t_2011, t_ergebnis, G)
pop("#g-q", t_unklar - 0.1)

# H1 Ergebnis?
scene("h1", t_ergebnis, t_digga2, qmark(540, 860, 300))

# H2 Am attraktivsten: unklar
H2 = (profile_card(260, 860, "mag dich", "ok", .75) + profile_card(540, 860, "mag dich", "ok", .75)
      + g("h2-w", profile_card(820, 860, "unklar ?", "q", .95) + "".join(heart(820 + dx, 540 + dy, 30) for dx, dy in ((-90, 0), (0, -40), (90, 0))), 0)
      + pill("h2-p", 540, 1230, "am attraktivsten", "red", 48, 0))
scene("h2", t_digga2, t_ehrlich, H2)
pop("#h2-w", t_attraktiv - 0.2, .8, .3); pop("#h2-p", t_wussten - 0.3)

# I Ehrlicher Zusatz: klappt nur, wenn sie dich schon ein bisschen mag
I_ = (ground(1290) + woman("iw", 540, 1290, 1.1, "smile", "down") + g("i-h", heart(700, 640, 46), 0)
      + pill("i-p0", 540, 420, "Ehrlich gesagt:", "lila", 50, 1) + pill("i-p1", 540, 530, "nur wenn sie dich schon mag", "lila", 40, 0))
scene("i", t_ehrlich, t_so, I_)
pop("#i-p1", t_bisschen - 0.5); pop("#i-h", t_bisschen)

# J So geht's – Checkliste
rows2 = [("j-r0", "Nicht 3× hintereinander schreiben", t_dreimal), ("j-r1", "Echte Fragen statt „Hey“", t_fragen), ("j-r2", "Ein eigenes Leben haben", t_leben)]
J = text(540, 420, "So geht's:", 64, INK, 900)
for k, (rid, t, tt) in enumerate(rows2):
    J += listrow(rid, 70, 600 + k * 160, 940, t, "check", 38)
scene("j", t_so, t_und_w, J)
for rid, t, tt in rows2:
    pop(f"#{rid}", tt - 0.2, .85)

# K1 „Und wenn sie trotzdem nicht antwortet?“ – Chat: gelesen, keine Antwort
K1 = big_phone(540, 860, 560, 860, "Sie", bubble(780, 700, "Hey", True, 36) + text(760, 770, "Gelesen 21:48", 24, "#7A8090", 800, "end")
                + g("k1-dots", "".join(f'<circle cx="{330 + i * 40}" cy="900" r="12" fill="#CFC7BC"/>' for i in range(3)), 1))
scene("k1", t_und_w, t_dann1, K1)
tw(f'tl.to("#k1-dots",{{opacity:0,duration:.4}},{t_antwortet2:.3f});')

# K2 Flüster-Twist: Lippen-Nahaufnahme „*flüster*“
K2 = f'<rect width="1080" height="1920" fill="#E9E3DA"/>' + text(540, 420, "*flüster*", 46, "#9A9088", 800) + lips(540, 820, 1.6)
scene("k2", t_dann1, t_andir, K2)

# K3 Spotlight-Roast: „Dann liegt's an dir!“
K3 = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + spotlight(470)
      + stick("k3", 470, 1290, 1.2, "shock", "shrug", extra=f'<circle cx="0" cy="-418" r="54" fill="{PINK}" opacity=".85"/>' + face("shock", 0, -418, INK))
      + g("k3-f", finger(620, 788, 1.0), 1))
scene("k3", t_andir, t_digga3, K3, dark=True)
tw(f'tl.fromTo("#k3-f",{{x:600}},{{x:0,duration:.3,ease:"power3.out"}},{t_andir + 0.05:.3f});')

# L Loop: Titel wieder da – er tippt schon wieder „Hey“
L = (title_bar("Zuerst schreiben?", TAG) + ground(1290) + stick("l", 210, 1290, 1.05, "smile", "hold")
     + big_phone(720, 860, 520, 820, "Sie", g("l-m", bubble(930, 1060, "Hey", True, 36), 0)))
scene("l", t_digga3, TOTAL, L)
pop("#l-m", t_hey2, .7)

# ================= UNTERTITEL =================
REPL = [("Zweitausendelf", "2011")]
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
    <title>Zuerst schreiben</title>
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
