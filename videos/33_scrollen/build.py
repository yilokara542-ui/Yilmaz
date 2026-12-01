#!/usr/bin/env python3
"""Video 33 „Fett, hässlich, broke & single – und TikTok?“ (Viral-Regeln, DiMario) – Format D „Strichmännchen-Mythos“ (Skill 11c).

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


# ================= CUES =================
t_fett = ws("fett"); t_haesslich = ws("hässlich"); t_broke = ws("broke"); t_single = ws("single"); t_bist = ws("bist", t_single)
t_du_f = ws("Du", t_bist); t_bastard = ws("Bastard", t_du_f)
t_ha = [w for w in W if w["s"] == t_bist][0]["e"] + 0.15; t_gag = t_du_f - 0.3
t_digga1 = ws("Digga"); t_stunde = ws("Stunde", t_digga1); t_teaser = ws("Punkt"); t_vier1 = ws("vier", t_teaser)
t_p1 = ws("Punkt", t_vier1 + 0.1); t_liegen = ws("liegen"); t_daumen = ws("Daumen"); t_muskel = ws("Muskel", t_daumen)
t_p2 = ws("Punkt", t_muskel); t_365 = ws("dreihundertfünfundsechzig"); t_mindest = ws("Mindestlohn"); t_5000 = ws("fünftausend")
t_p3 = ws("Punkt", t_5000); t_zwei = ws("zwei", t_p3); t_augen = ws("Augenringe")
t_genau = ws("Genau"); t_acht = ws("acht", t_genau); t_panda = ws("Panda"); t_wlan = ws("WLAN")
t_p4 = ws("Punkt", t_wlan); t_2018 = ws("Zweitausendachtzehn"); t_30a = ws("dreißig", t_2018)
t_ergebnis = ws("Ergebnis"); t_digga2 = ws("Digga", t_ergebnis); t_einsam = ws("einsam"); t_depressiv = ws("depressiv")
t_was = ws("Was", t_depressiv); t_muskeln = ws("Muskeln"); t_geld = ws("Geld", t_muskeln); t_freundin = ws("Freundin"); t_gar = ws("Gar", t_freundin)
t_so = ws("So", t_gar); t_limit = ws("Zeitlimit"); t_schlafz = ws("Schlafzimmer"); t_menschen = ws("Menschen", t_schlafz)
t_digga3 = ws("Digga", t_menschen); t_weiter = ws("weiter", t_digga3); t_wie2 = ws("Wie", t_weiter)

TAG = "Roast #33"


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


# ================= SZENEN =================
# A1 Hook: Titel ab Sek. 0, Figur liegt schon im Bett und scrollt – vier rote Labels – HA HA
labels = [("a1-l0", "fett", t_fett, 230, 500), ("a1-l1", "hässlich", t_haesslich, 850, 500), ("a1-l2", "broke", t_broke, 230, 640), ("a1-l3", "single", t_single, 850, 640)]
A1 = (title_bar("Fett, broke & single?", TAG) + ground(1290) + stick("a1", 380, 1290, 1.2, "smug", "hold") + feed_phone("a1p", 640, 930, .85)
      + "".join(pill(lid, x, y, t, "red", 46) for lid, t, tt, x, y in labels)
      + g("a1-ha", text(860, 1220, "HA", 100, RED, 900) + text(960, 1150, "HA", 66, RED, 900)))
scene("a1", 0, t_gag, A1)
scroll("a1p", 0, t_gag)
for lid, t, tt, x, y in labels:
    pop(f"#{lid}", tt - 0.05, .7)
pop("#a1-ha", t_ha, .5, .2)

# A2 Gag – Beleidigung (ohne Untertitel; kein Zoom/Wackeln; roter Blitz + Sting bei „Bastard“)
A2 = (ground(1290) + stick("a2", 330, 1290, 1.25, "shock", "hold") + g("a2-fg", finger(470, 760, 1.0), 1)
      + f'<rect id="a2-red" x="0" y="0" width="1080" height="1920" fill="none" stroke="{RED}" stroke-width="60" opacity="0"/>')
scene("a2", t_gag, t_digga1, A2)
tw(f'tl.fromTo("#a2-fg",{{x:700}},{{x:0,duration:.35,ease:"power3.out"}},{t_gag + 0.05:.3f});')
tw(f'tl.to("#a2-fg",{{x:-24,duration:.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_gag + 0.5:.3f});')
tw(f'tl.fromTo("#a2-red",{{opacity:0}},{{opacity:.8,duration:.15,yoyo:true,repeat:1}},{t_bastard:.3f});')

# B Über 1 Stunde am Tag – Teaser „Punkt 4 tut am meisten weh“
B = (feed_phone("bp", 330, 900, 1.1) + clock(780, 860, 160, 1, 0) + pill("b-p1", 780, 1110, "> 1 Std. / Tag", "lila", 46, 0)
     + g("b-t", pill("b-tp", 540, 470, "Punkt 4 tut am meisten weh …", "red", 46, 1), 0))
scene("b", t_digga1, t_p1, B)
scroll("bp", t_digga1, t_p1)
pop("#b-p1", t_stunde); pop("#b-t", t_teaser - 0.1)

def head(n, label, col="red"):
    return pill(f"h{n}", 540, 330, f"Punkt {n}: {label}", col, 56, 1)

# C1 Punkt 1: fett – 1 Stunde liegen, nur der Daumen trainiert
C1 = (head(1, "fett") + bed(540, 1130) + lying("c1", 760, 1110, 1.0, "neutral", extra=f'<ellipse cx="0" cy="-260" rx="70" ry="60" fill="#ffffff" stroke="{INK}" stroke-width="10"/>')
      + feed_phone("c1p", 300, 850, .7) + g("c1-t", thumb(780, 760, .9) + dumbbell(780, 560, .8) + pill("c1-pt", 780, 470, "einziger Muskel", "lila", 38, 1), 0)
      + pill("c1-pl", 300, 560, "1 Std. liegen", "white", 40, 0))
scene("c1", t_p1, t_p2, C1)
scroll("c1p", t_p1, t_p2); pop("#c1-pl", t_liegen - 0.1); pop("#c1-t", t_daumen - 0.1)
tw(f'tl.to("#c1-t",{{y:-30,duration:.25,yoyo:true,repeat:5,ease:"sine.inOut"}},{t_muskel:.3f});')

# C2 Punkt 2: broke – 365 Std./Jahr × Mindestlohn = über 5.000 €
coins = "".join(g(f"c2-c{k}", coin(300 + (k % 4) * 160, 760, 46), 0) for k in range(8))
C2 = (head(2, "broke") + text(540, 520, "1 Std. × 365 Tage", 64, INK, 900)
      + g("c2-a", text(540, 640, "= 365 Std. / Jahr", 64, LILA, 900), 0)
      + coins + g("c2-b", text(540, 1080, "× Mindestlohn = über 5.000 €", 54, RED, 900), 0)
      + f'<g transform="translate(540,1250)"><rect x="-150" y="-60" width="300" height="120" rx="20" fill="#8E6B4A" stroke="{INK}" stroke-width="6"/>' + text(0, 18, "0,00 €", 44, "#ffffff", 900) + '</g>')
scene("c2", t_p2, t_p3, C2)
pop("#c2-a", t_365); pop("#c2-b", t_mindest)
for k in range(8):
    tw(f'tl.fromTo("#c2-c{k}",{{opacity:1,y:-500}},{{y:{(k // 4) * 120},duration:.45,ease:"bounce.out"}},{t_5000 + k * 0.09:.3f});')

# C3 Punkt 3: hässlich – bis 2 Uhr scrollen, Augenringe
C3 = (head(3, "hässlich") + clock(800, 680, 140, 2, 0) + text(800, 880, "02:00", 54, INK, 900)
      + stick("c3", 330, 1290, 1.2, "neutral", "hold", extra=g("c3-eb", eyebags(), 0)) + feed_phone("c3p", 530, 900, .55)
      + g("c3-p", pill("c3-pb", 330, 560, "Augenringe", "red", 46, 1), 0) + ground(1290))
scene("c3", t_p3, t_genau, C3)
scroll("c3p", t_p3, t_genau); pop("#c3-eb", t_augen - 0.2); pop("#c3-p", t_augen)

# D (dunkel) Roast: Spiegelbild um 8 Uhr – ein Panda mit WLAN
D = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + f'<rect x="240" y="420" width="600" height="760" rx="30" fill="#2E3440" stroke="#ffffff" stroke-width="8"/>'
     + text(540, 360, "08:00", 70, "#ffffff", 900) + g("d-pa", panda_face(540, 820, 170), 0)
     + g("d-w", f'<g transform="translate(0,0)">{wifi(540, 560, .8, 3, "#7BD88F")}</g>', 0) + g("d-n", pill("d-p", 540, 1260, "Panda mit WLAN", "red", 46, 1), 0))
scene("d", t_genau, t_p4, D, dark=True)
pop("#d-pa", t_acht + 0.2); pop("#d-w", t_wlan - 0.1); pop("#d-n", t_wlan)

# E Punkt 4: single – Studie 2018, 30 Min. Limit, Quelle im Bild
crowd = "".join(f'<g transform="translate({250 + c * 82},{820 + r * 170}) scale(.24)">{(woman if (r + c) % 2 else stick)(f"es{r}{c}", 0, 0, 1.0, "neutral")}</g>' for r in range(2) for c in range(8))
E = (head(4, "single") + polaroid(150, 470, 780, 700, -3, crowd + f'<g transform="translate(700,1040)">' + clock(0, 0, 50, 0, 30) + '</g>', "2018")
     + pill("e-p1", 540, 1260, "Limit: 30 Min. / Tag", "lila", 44, 0) + pill("e-src", 540, 1360, "Quelle: Hunt et al., J. Soc. Clin. Psychol. 2018", "white", 28, 1))
scene("e", t_p4, t_ergebnis, E)
pop("#e-p1", t_30a)

# F1 Ergebnis?
scene("f1", t_ergebnis, t_digga2, qmark(540, 860, 300))

# F2 Weniger einsam, weniger depressiv
F2 = (ground(1290) + raincloud(260, 640, .9) + stick("f2a", 260, 1290, 1.0, "sad", "down")
      + f'<path d="M 420 980 L 600 980" stroke="{LILA}" stroke-width="12" stroke-linecap="round"/><path d="M 590 950 L 640 980 L 590 1010 Z" fill="{LILA}"/>' + text(530, 940, "3 Wochen", 34, LILA, 900)
      + g("f2-b", stick("f2b", 820, 1290, .85, "laugh", "both") + stick("f2c", 700, 1290, .7, "smile", "down") + woman("f2d", 950, 1290, .7, "smile"), 0)
      + pill("f2-p1", 820, 520, "weniger einsam", "lila", 40, 0) + pill("f2-p2", 820, 620, "weniger depressiv", "lila", 40, 0) + pill("f2-src", 540, 1360, "Hunt et al., 2018", "white", 28, 1))
scene("f2", t_digga2, t_was, F2)
pop("#f2-b", t_digga2 + 0.6); pop("#f2-p1", t_einsam); pop("#f2-p2", t_depressiv)

# G Was Scrollen bringt – ✕-Liste – gar nichts
rows = [("g-r0", "Muskeln", t_muskeln), ("g-r1", "Geld", t_geld), ("g-r2", "Eine Freundin", t_freundin)]
G = text(540, 400, "Was dir das Scrollen bringt:", 54, INK, 900)
for k, (rid, t, tt) in enumerate(rows):
    G += listrow(rid, 110, 570 + k * 150, 860, t, "x", 44)
G += g("g-gn", text(540, 1150, "gar nichts", 120, RED, 900), 0)
scene("g", t_was, t_so, G)
for rid, t, tt in rows:
    pop(f"#{rid}", tt - 0.1, .85)
pop("#g-gn", t_gar, .5, .2)

# H So geht's – Checkliste
rows2 = [("h-r0", "Zeitlimit: 30 Minuten", t_limit), ("h-r1", "Handy raus aus dem Schlafzimmer", t_schlafz), ("h-r2", "Raus unter Menschen", t_menschen)]
H = text(540, 420, "So geht's:", 64, INK, 900)
for k, (rid, t, tt) in enumerate(rows2):
    H += listrow(rid, 80, 600 + k * 160, 920, t, "check", 38)
scene("h", t_so, t_digga3, H)
for rid, t, tt in rows2:
    pop(f"#{rid}", tt - 0.2, .85)

# I Loop: er scrollt weiter – Titel wieder da
I_ = (title_bar("Fett, broke & single?", TAG) + ground(1290) + stick("i", 380, 1290, 1.2, "smug", "hold") + feed_phone("ip", 640, 930, .85)
      + g("i-q", pill("i-qp", 540, 520, "… und scrollt weiter", "red", 44, 1), 0))
scene("i", t_digga3, TOTAL, I_)
scroll("ip", t_digga3, TOTAL); pop("#i-q", t_weiter)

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
    txt = txt0.replace("Wie kannst du Bastard TikTok", "Wie kannst du TikTok").replace("dreihundertfünfundsechzig", "365").replace("fünftausend", "5.000").replace("Zweitausendachtzehn", "2018").replace("dreißig Minuten", "30 Minuten").replace("zwei Uhr", "2 Uhr").replace("acht Uhr", "8 Uhr")  # „Bastard“ im Hook nur hörbar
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
    <title>Scrollen</title>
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
