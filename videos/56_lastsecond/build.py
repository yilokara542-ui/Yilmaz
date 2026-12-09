#!/usr/bin/env python3
"""Video 56 „Letzte-Sekunde-Eisberg (Teil 1)“ – Format F (Eisberg-Zweiteiler), Stimme Holden – Start mit „Du Bastard.“, Untertitel höher – Format E Eisberg, aufgebaut wie das virale Schlaf-Eisberg-Video (Viral-Learnings 11d, DiMario) – Format D „Strichmännchen-Mythos“ (Skill 11c).

Zeiten aus assets/words.json (wortgenau, inkl. eingefügter Gag-Pausen). Aufruf: python3 build.py
"""
import json, re, html, os, sys, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../branding/strich"))
from strich import *  # noqa

W = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
VO_END = W[-1]["e"]
TOTAL = round(max(VO_END + 1.0, 61.0), 2)   # Nachlauf, mind. > 60 s (Skill 11c)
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
TAG = "Hacker #40 · Teil 1"
TITLE = "Passwort sicher?"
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


# ================= BAUSTEINE (37) =================
BELT = {"w": "#ffffff", "y": YEL, "b": "#1E1B1A"}


def gi(fid, x, y, s=1.0, belt="w", mood="smile", pose="down", moods=(), extra=""):
    """Strichmännchen im Kampfsportanzug mit Gürtel."""
    jacket = (f'<path d="M -52 -346 L 52 -346 L 46 -186 L -46 -186 Z" fill="#ffffff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
              f'<path d="M -30 -346 L 10 -250 M 30 -346 L -10 -250" stroke="{INK}" stroke-width="5" fill="none"/>'
              f'<rect x="-50" y="-222" width="100" height="22" rx="6" fill="{BELT[belt]}" stroke="{INK}" stroke-width="5"/>'
              f'<path d="M 10 -202 L 0 -160 M 22 -202 L 30 -162" stroke="{BELT[belt] if belt != "w" else "#DDD"}" stroke-width="10" stroke-linecap="round"/>'
              f'<path d="M 10 -202 L 0 -160 M 22 -202 L 30 -162" stroke="{INK}" stroke-width="2" fill="none" opacity=".5"/>')
    return stick(fid, x, y, s, mood, pose, moods, extra=jacket + extra)


def knife(x, y, s=1.0, rot=0, blade="#C9CED6", handle="#5A3A28", label=""):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M 0 -22 L 230 -22 Q 290 -20 320 10 L 0 22 Z" fill="{blade}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M 20 -10 L 220 -10" stroke="#ffffff" stroke-width="5" opacity=".7"/>'
            f'<rect x="-24" y="-40" width="24" height="80" rx="8" fill="#3A3A44" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-150" y="-24" width="128" height="48" rx="20" fill="{handle}" stroke="{INK}" stroke-width="6"/>'
            + (text(150, 12, label, 30, "#ffffff", 900) if label else "") + '</g>')


def pad(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="70" ry="90" fill="{RED}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="0" cy="0" r="34" fill="#ffffff" stroke="{INK}" stroke-width="5"/></g>')


def shadow_guy(fid, x, y, s=1.0):
    """Unheimlicher Angreifer: dunkle Silhouette mit Glutaugen (kein Blut, keine Details)."""
    return (f'<g id="{fid}"><g transform="translate({x},{y}) scale({s})">'
            f'<path d="M -34 0 L -16 -100 L 0 -200 L 16 -100 L 34 0" stroke="#0E0D12" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<line x1="0" y1="-200" x2="0" y2="-358" stroke="#0E0D12" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M -56 -170 L -36 -262 L 0 -340 L 60 -290 L 120 -300" stroke="#0E0D12" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M -70 -390 Q -70 -490 0 -492 Q 70 -490 70 -390 L 60 -350 L -60 -350 Z" fill="#0E0D12"/>'
            f'<path d="M -30 -424 L -10 -418 M 30 -424 L 10 -418" stroke="#FF5A4F" stroke-width="7" stroke-linecap="round"/></g></g>')


def snail(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -90 40 L 90 40 Q 110 40 110 20 L 110 -10" stroke="{INK}" stroke-width="6" fill="#E9C9A0"/>'
            f'<circle cx="0" cy="-10" r="56" fill="#C89A5E" stroke="{INK}" stroke-width="6"/><path d="M 0 -10 m -8 0 a 8 8 0 1 1 16 0 a 20 20 0 1 1 -36 0 a 32 32 0 1 1 58 0" stroke="{INK}" stroke-width="5" fill="none"/>'
            f'<line x1="100" y1="-10" x2="90" y2="-50" stroke="{INK}" stroke-width="5"/><line x1="110" y1="-10" x2="124" y2="-48" stroke="{INK}" stroke-width="5"/><circle cx="90" cy="-54" r="7" fill="{INK}"/><circle cx="124" cy="-52" r="7" fill="{INK}"/></g>')


def stopwatch(x, y, r=110, label="1,5 s"):
    return (f'<rect x="{x - 22}" y="{y - r - 40}" width="44" height="34" rx="8" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M {x} {y} L {x} {y - r * .8} A {r * .8} {r * .8} 0 0 1 {x + r * .8 * .866} {y - r * .8 * .5} Z" fill="{RED_BG}" stroke="{RED}" stroke-width="4"/>'
            + text(x, y + r * .55, label, r * .36, RED, 900))


def progress_belt(cur):
    """Fortschritts-Symbol oben links: drei Gürtel, roter Punkt = aktuelle Stufe (11d.4)."""
    out = f'<rect x="44" y="110" width="170" height="230" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(129, 156, "GÜRTEL", 24, INK, 900)
    for k, b in enumerate(("w", "y", "b")):
        y = 190 + k * 50
        if k == cur:
            out += f'<rect x="56" y="{y - 6}" width="146" height="44" rx="12" fill="{RED_BG}" stroke="{RED}" stroke-width="3"/><circle cx="186" cy="{y + 16}" r="9" fill="{RED}"/>'
        out += f'<rect x="70" y="{y + 6}" width="92" height="20" rx="6" fill="{BELT[b]}" stroke="{INK}" stroke-width="4" opacity="{1 if k <= cur else .35}"/>'
    return out


def belt_badge(gid, t, col):
    return pill(gid, 610, 200, t, col, 46, 1)


def lamp(x, y):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 700}" stroke="#3A3A44" stroke-width="16"/><path d="M {x} {y - 700} Q {x + 60} {y - 740} {x + 120} {y - 700}" stroke="#3A3A44" stroke-width="12" fill="none"/>'
            f'<polygon points="{x + 90},{y - 696} {x + 150},{y - 696} {x + 330},{y} {x - 90},{y}" fill="#F7E7A8" opacity=".22"/><ellipse cx="{x + 120}" cy="{y - 690}" rx="30" ry="12" fill="#F7E7A8"/>')


def mat(y=1290):
    return f'<rect x="60" y="{y - 10}" width="960" height="40" rx="10" fill="#7BA7D9" stroke="{INK}" stroke-width="5"/>'


def fighter(fid, x, y, s=1.0, kind="box", mood="smile", pose="both", moods=(), extra=""):
    """Kämpfer: Shorts + Boxhandschuhe (box) bzw. offene MMA-Handschuhe (mma)."""
    lh, le, re_, rh = ARMS[pose]
    col = RED if kind == "box" else "#2B2B33"
    shorts = (f'<path d="M -40 -214 L 40 -214 L 46 -120 L 6 -120 L 0 -160 L -6 -120 L -46 -120 Z" fill="{col if kind == "box" else "#3B82F6"}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
              f'<rect x="-42" y="-220" width="84" height="16" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="4"/>')
    r = 30 if kind == "box" else 20
    gloves = "".join(f'<circle cx="{px}" cy="{py}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="5"/>' + (f'<path d="M {px - r + 6} {py + 8} L {px + r - 6} {py + 8}" stroke="#ffffff" stroke-width="4"/>' if kind == "box" else f'<rect x="{px - 14}" y="{py - 4}" width="28" height="8" fill="#ffffff"/>') for px, py in (lh, rh))
    return stick(fid, x, y, s, mood, pose, moods, extra=shorts + gloves + extra)


def sandbag(x, y):
    return (f'<line x1="{x}" y1="{y - 380}" x2="{x}" y2="{y - 300}" stroke="#3A3A44" stroke-width="8"/>'
            f'<rect x="{x - 70}" y="{y - 300}" width="140" height="300" rx="40" fill="#8E2F34" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{x - 70}" y="{y - 250}" width="140" height="18" fill="#2B2B33"/><rect x="{x - 70}" y="{y - 60}" width="140" height="18" fill="#2B2B33"/>')


def octagon_bg():
    import math
    pts = " ".join(f"{540 + 520 * math.cos(math.radians(22.5 + k * 45)):.0f},{900 + 420 * math.sin(math.radians(22.5 + k * 45)):.0f}" for k in range(8))
    return (f'<polygon points="{pts}" fill="#EEF1F5" stroke="#9AA3B5" stroke-width="10"/>'
            + "".join(f'<line x1="{60 + k * 60}" y1="560" x2="{60 + k * 60}" y2="1300" stroke="#9AA3B5" stroke-width="2" opacity=".5"/>' for k in range(17)))


def progress_stage(cur):
    """Fortschritts-Symbol oben links: Boxen → MMA → Straße, roter Punkt = aktuelle Stufe (11d.4)."""
    out = f'<rect x="44" y="110" width="190" height="240" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(139, 156, "STUFE", 24, INK, 900)
    for k, t in enumerate(("Boxen", "MMA", "Straße")):
        y = 196 + k * 50
        if k == cur:
            out += f'<rect x="56" y="{y - 26}" width="166" height="40" rx="12" fill="{RED_BG}" stroke="{RED}" stroke-width="3"/><circle cx="206" cy="{y - 6}" r="9" fill="{RED}"/>'
        out += text(72, y + 4, t, 26, RED if k == cur else (INK if k < cur else "#9A9088"), 900, "start")
    return out


def pistol(x, y, s=1.0, flip=True):
    """Cartoon-Pistole (flach, grau) – zeigt nur, schießt nie."""
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})">'
            f'<rect x="0" y="-30" width="150" height="40" rx="8" fill="#5A5F6B" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M 10 10 L 60 10 L 48 90 L 0 90 Z" fill="#3A3A44" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M 60 10 Q 80 40 58 46" stroke="{INK}" stroke-width="5" fill="none"/>'
            f'<line x1="20" y1="-18" x2="130" y2="-18" stroke="#ffffff" stroke-width="4" opacity=".5"/></g>')


def robber(fid, x, y, s=1.0):
    """Schattengestalt mit Pistole in der vorgestreckten Hand (zeigt nach links)."""
    return shadow_guy(fid, x, y, s).replace('</g></g>', f'{pistol(118, -300, .6)}</g></g>', 1)


def police_badge(x, y, s=1.0):
    import math
    pts = " ".join(f"{x + (90 if i % 2 == 0 else 50) * s * math.cos(math.radians(-90 + i * 36)):.0f},{y + (90 if i % 2 == 0 else 50) * s * math.sin(math.radians(-90 + i * 36)):.0f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{YEL}" stroke="{INK}" stroke-width="6"/>' + f'<circle cx="{x}" cy="{y}" r="{30 * s}" fill="#3B82F6" stroke="{INK}" stroke-width="5"/>'


def wallet(x, y):
    return (f'<rect x="{x - 80}" y="{y - 55}" width="160" height="110" rx="14" fill="#8B5E34" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - 20}" y="{y - 25}" width="100" height="50" rx="10" fill="#A9774A" stroke="{INK}" stroke-width="5"/><circle cx="{x + 50}" cy="{y}" r="8" fill="{YEL}"/>')


def oldphone(x, y, s=1.0, tc=INK):
    return (f'<g transform="translate({x},{y}) scale({s})">{phone(0, 0, 200, 360, "#BFE3F5")}'
            f'<path d="M -60 -120 L -10 -40 L -50 20 L 10 100" stroke="#ffffff" stroke-width="5" fill="none"/><path d="M -10 -40 L 50 -60" stroke="#ffffff" stroke-width="4" fill="none"/>'
            + text(0, 220, "Modell 2025", 34, tc, 900) + '</g>')


def progress4(cur):
    """Fortschritts-Symbol oben links: 4 Stufen, roter Punkt = aktuelle (11d.4)."""
    out = f'<rect x="44" y="110" width="200" height="290" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(144, 156, "STUFE", 24, INK, 900)
    for k, t in enumerate(("Regeln", "Freunde", "Beton", "Gesetz")):
        y = 196 + k * 50
        if k == cur:
            out += f'<rect x="56" y="{y - 26}" width="176" height="40" rx="12" fill="{RED_BG}" stroke="{RED}" stroke-width="3"/><circle cx="216" cy="{y - 6}" r="9" fill="{RED}"/>'
        out += text(72, y + 4, f"{k + 1}. {t}", 24, RED if k == cur else (INK if k < cur else "#9A9088"), 900, "start")
    return out


def ring(y=1290):
    return ("".join(f'<line x1="60" y1="{y - 160 - k * 110}" x2="1020" y2="{y - 160 - k * 110}" stroke="{RED}" stroke-width="10"/>' for k in range(3))
            + f'<rect x="40" y="{y - 520}" width="30" height="520" fill="#3A3A44"/><rect x="1010" y="{y - 520}" width="30" height="520" fill="#3A3A44"/>'
            + f'<rect x="40" y="{y - 10}" width="1000" height="40" fill="#7BA7D9" stroke="{INK}" stroke-width="5"/>')


def referee(fid, x, y, s=1.0):
    stripes = "".join(f'<rect x="{-48 + k * 24}" y="-346" width="12" height="150" fill="{INK}"/>' for k in range(5))
    shirt = f'<path d="M -50 -346 L 50 -346 L 46 -196 L -46 -196 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>' + stripes
    return stick(fid, x, y, s, "neutral", "up", extra=shirt)


def concrete(y=1290):
    return (f'<rect x="40" y="{y - 10}" width="1000" height="120" fill="#A7A39C" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<circle cx="{80 + (k * 97) % 940}" cy="{y + 20 + (k * 37) % 70}" r="{3 + k % 4}" fill="#8A867F"/>' for k in range(30)))


def handcuffs(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="-60" cy="0" r="46" fill="none" stroke="#F3F4F6" stroke-width="16"/><circle cx="60" cy="0" r="46" fill="none" stroke="#F3F4F6" stroke-width="16"/>'
            f'<circle cx="-60" cy="0" r="46" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="60" cy="0" r="46" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M -14 0 L 14 0" stroke="#F3F4F6" stroke-width="12"/><circle cx="-60" cy="0" r="54" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="60" cy="0" r="54" fill="none" stroke="{INK}" stroke-width="3"/></g>')


def balloon(x, y, r=120, label="EGO"):
    return (f'<path d="M {x} {y + r} Q {x - 40} {y + r + 120} {x - 160} {y + r + 260}" stroke="{INK}" stroke-width="4" fill="none"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.15}" fill="{RED}" stroke="{INK}" stroke-width="7"/><polygon points="{x - 16},{y + r * 1.15 + 18} {x + 16},{y + r * 1.15 + 18} {x},{y + r * 1.15}" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{x - r * .4}" cy="{y - r * .5}" rx="{r * .18}" ry="{r * .3}" fill="#ffffff" opacity=".6"/>' + text(x, y + 24, label, r * .55, "#ffffff", 900))


def progress3(cur, labels=("123456", "Name+Jahr", "Überall gleich")):
    out = f'<rect x="44" y="110" width="260" height="240" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(174, 156, "STUFE", 24, INK, 900)
    for k, t in enumerate(labels):
        y = 196 + k * 50
        if k == cur:
            out += f'<rect x="56" y="{y - 26}" width="236" height="40" rx="12" fill="{RED_BG}" stroke="{RED}" stroke-width="3"/><circle cx="276" cy="{y - 6}" r="9" fill="{RED}"/>'
        out += text(70, y + 4, f"{k + 1}. {t}", 24, RED if k == cur else (INK if k < cur else "#9A9088"), 900, "start")
    return out


def lockphone(x, y, w=440, h=820, screen="", scr="#1F2433"):
    """Handy (Sperrbildschirm), (x,y) = Mitte."""
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="60" fill="#3A3A44" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{x - w / 2 + 20}" y="{y - h / 2 + 20}" width="{w - 40}" height="{h - 40}" rx="44" fill="{scr}"/>'
            f'<rect x="{x - 50}" y="{y - h / 2 + 34}" width="100" height="22" rx="11" fill="#0E0D12"/>' + screen)


def laptop(x, y, w=520, screen=""):
    h = w * .62
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="22" fill="#3A3A44" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{x - w / 2 + 20}" y="{y - h + 20}" width="{w - 40}" height="{h - 40}" rx="10" fill="#ffffff"/>'
            f'<path d="M {x - w / 2 - 50} {y} L {x + w / 2 + 50} {y} L {x + w / 2 + 20} {y + 36} L {x - w / 2 - 20} {y + 36} Z" fill="#9AA3B5" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>' + screen)


def pwfield(x, y, w, val, gid=None, col=INK, size=48, op=1):
    inner = (f'<rect x="{x - w / 2}" y="{y - 46}" width="{w}" height="92" rx="16" fill="#F3F1EE" stroke="{INK}" stroke-width="5"/>'
             + text(x, y + size * .36, val, size, col, 900))
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def padlock(x, y, s=1.0, col="#C89A5E"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -60 0 L -60 -70 Q -60 -140 0 -140 Q 60 -140 60 -70 L 60 0" stroke="#B5844A" stroke-width="26" fill="none"/>'
            f'<path d="M -60 0 L -60 -70 Q -60 -140 0 -140 Q 60 -140 60 -70 L 60 0" stroke="{INK}" stroke-width="4" fill="none"/>'
            f'<rect x="-100" y="-10" width="200" height="170" rx="20" fill="{col}" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<path d="M {-80 + k * 40} 10 L {-70 + k * 40} 140" stroke="#A9774A" stroke-width="4"/>' for k in range(5))
            + text(0, 100, "PAPPE", 40, INK, 900) + '</g>')


def tile(x, y, label, col):
    return (f'<rect x="{x - 90}" y="{y - 90}" width="180" height="180" rx="36" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            + text(x, y - 8, label, 36, "#ffffff", 900))


def trophy(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -80 -120 L 80 -120 L 70 -20 Q 0 40 -70 -20 Z" fill="{YEL}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M -80 -100 Q -140 -100 -120 -50 Q -100 -20 -66 -30 M 80 -100 Q 140 -100 120 -50 Q 100 -20 66 -30" stroke="{INK}" stroke-width="7" fill="none"/>'
            f'<rect x="-14" y="10" width="28" height="50" fill="{YEL}" stroke="{INK}" stroke-width="6"/><rect x="-60" y="60" width="120" height="30" rx="8" fill="#8B5E34" stroke="{INK}" stroke-width="6"/>'
            + text(0, -50, "1", 70, INK, 900) + '</g>')


LV = {1: 760, 2: 1320, 3: 1900, 4: 2480}   # Tiefe der Ebenen im Eisberg


def ice(gid, shift=0, badges=(), title=""):
    """Eisberg-Ansicht (Himmel, Wasser, Spitze, großer Unterwasser-Teil). shift = wie weit die Kamera nach unten fährt."""
    defs = (f'<defs><linearGradient id="{gid}-sea" x1="0" y1="520" x2="0" y2="3300" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="#5FA8D8"/><stop offset=".35" stop-color="#2C6B9E"/><stop offset=".7" stop-color="#13324F"/><stop offset="1" stop-color="#050B14"/></linearGradient></defs>')
    tip = "540,250 600,320 640,360 700,440 760,520 320,520 370,460 430,380 480,320"
    under = "300,520 780,520 860,820 900,1250 850,1750 770,2300 650,2900 540,3250 430,2900 310,2300 230,1750 180,1250 220,820"
    facets = "".join(f'<path d="M {a} L {b_}" stroke="#ffffff" stroke-width="3" opacity=".25"/>' for a, b_ in
                     (("540 520", "620 900"), ("620 900", "540 1400"), ("540 1400", "700 1900"), ("700 1900", "540 2500"), ("400 800", "300 1300"), ("300 1300", "420 1900"), ("420 1900", "540 2500")))
    bd = ""
    for k, val in badges:
        y = LV[k]
        bd += (f'<g id="{gid}-b{k}"><rect x="330" y="{y - 70}" width="420" height="140" rx="18" fill="#ffffff" stroke="{INK if k < 3 else RED}" stroke-width="6"/>'
               + text(540, y - 22, f"EBENE {k}", 28, "#7A8090" if k < 3 else RED, 900) + text(540, y + 40, val, 52 if len(val) < 13 else 40, INK if k < 3 else RED, 900) + '</g>')
    inner = (f'<rect x="0" y="0" width="1080" height="520" fill="#DCEBF5"/><rect x="0" y="520" width="1080" height="2900" fill="url(#{gid}-sea)"/>'
             f'<polygon points="{under}" fill="#BFE0F5" opacity=".45" stroke="#8FC3E6" stroke-width="5"/>' + facets
             + f'<polygon points="{tip}" fill="#F4F8FB" stroke="#9DB4C8" stroke-width="5"/><path d="M 540 250 L 560 520 M 480 320 L 450 520" stroke="#C9D8E4" stroke-width="4"/>'
             + f'<path d="M 0 520 Q 135 505 270 520 T 540 520 T 810 520 T 1080 520" stroke="#ffffff" stroke-width="6" fill="none"/>' + bd)
    return defs + f'<rect width="1080" height="1920" fill="#050B14"/><g id="{gid}" transform="translate(0,{-shift})">{inner}</g>' + (text(540, 170, title, 72, INK, 900) if title else "")


def mini_ice(level):
    """Fortschritts-Symbol oben links: Mini-Eisberg mit rotem Punkt = aktuelle Tiefe (11d.4)."""
    y = {1: 210, 2: 250, 3: 290, 4: 325}[level]
    return (f'<rect x="44" y="100" width="130" height="250" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="54" y="160" width="110" height="180" rx="8" fill="#5FA8D8"/><polygon points="109,120 130,160 88,160" fill="#F4F8FB" stroke="#9DB4C8" stroke-width="3"/>'
            f'<polygon points="88,160 130,160 142,230 128,300 109,335 90,300 76,230" fill="#BFE0F5" opacity=".7"/>'
            f'<circle cx="109" cy="{y}" r="11" fill="{RED}" stroke="#ffffff" stroke-width="3"/>')


def mug(x, y, s=1.0, fill=1.0, col="#7A4A2A", steam=True):
    h = 120
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-{h}" width="120" height="{h}" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-52" y="{-h + 8 + (h - 16) * (1 - fill)}" width="104" height="{(h - 16) * fill}" rx="10" fill="{col}"/>'
            f'<path d="M 60 -95 Q 105 -95 100 -60 Q 96 -30 60 -32" stroke="{INK}" stroke-width="8" fill="none"/>'
            + ("".join(f'<path d="M {dx} -135 q -14 -20 0 -40 q 14 -20 0 -40" stroke="#C9CED6" stroke-width="6" fill="none" stroke-linecap="round"/>' for dx in (-25, 10)) if steam else "") + '</g>')


def tired(gid=None, op=1):
    inner = (f'<circle cx="0" cy="-418" r="52" fill="#ffffff"/>'
             + "".join(f'<path d="M {sx * 19 - 12} -424 L {sx * 19 + 12} -424" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M {sx * 19 - 12} -414 Q {sx * 19} -406 {sx * 19 + 12} -414" stroke="#6E5A8A" stroke-width="4" fill="none"/>' for sx in (-1, 1))
             + f'<path d="M -14 -390 L 14 -390" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def brain(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -150 20 Q -170 -90 -80 -120 Q -40 -170 20 -140 Q 90 -170 130 -100 Q 190 -60 160 20 Q 170 90 90 100 Q 30 130 -30 105 Q -110 120 -140 70 Q -170 50 -150 20 Z" fill="#F1A1B4" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M -90 -60 Q -40 -30 -80 20 M 0 -120 Q 20 -60 -10 0 Q -30 50 10 90 M 80 -80 Q 60 -20 110 20" stroke="#C9708A" stroke-width="6" fill="none"/></g>')


def bed2(x, y, w=620):
    return (f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="70" rx="16" fill="#C9B8F0" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - w / 2}" y="{y + 10}" width="24" height="80" fill="#8E6BC9" stroke="{INK}" stroke-width="5"/><rect x="{x + w / 2 - 24}" y="{y + 10}" width="24" height="80" fill="#8E6BC9" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - w / 2 - 20}" y="{y - 180}" width="30" height="270" rx="8" fill="#8E6BC9" stroke="{INK}" stroke-width="5"/>')


def can(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-50" y="-150" width="100" height="200" rx="16" fill="#2B2B33" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M -30 -100 L 10 -60 L -10 -60 L 30 -10" stroke="#7BD88F" stroke-width="10" fill="none" stroke-linejoin="round"/><rect x="-46" y="-150" width="92" height="16" fill="#9AA3B5"/></g>')


def pills_ic(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-30" width="160" height="60" rx="30" fill="#ffffff" stroke="{INK}" stroke-width="6" transform="rotate(-25)"/>'
            f'<path d="M 0 -30 L 0 30" stroke="{INK}" stroke-width="5" transform="rotate(-25)"/><rect x="-80" y="-30" width="80" height="60" rx="30" fill="{RED}" stroke="{INK}" stroke-width="6" transform="rotate(-25)"/></g>')


def ecan(x, y, s=1.0, zero=False, gid=None, op=1):
    """Eigene, neutrale Energydrink-Dose (keine Marke)."""
    inner = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-55" y="-190" width="110" height="200" rx="16" fill="#C9CED6" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-55" y="-150" width="110" height="120" fill="{"#E8F3E0" if zero else "#2E4F99"}"/>'
             f'<path d="M -10 -140 L -30 -85 L 0 -85 L -15 -40 L 30 -100 L 2 -100 L 18 -140 Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="-46" y="-190" width="92" height="14" rx="5" fill="#9AA3B5"/>'
             + text(0, -8, "ZERO" if zero else "ENERGY", 22, "#2E8B57" if zero else INK, 900) + '</g>')
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def cube(x, y, gid=None, op=0):
    inner = f'<rect x="{x - 22}" y="{y - 22}" width="44" height="44" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def shower(x, y, s=1.0, hot=True, gid_steam=None, gid_drops=None):
    """Duschkabine mit Brausekopf, (x,y) = Bodenmitte."""
    out = (f'<g transform="translate({x},{y}) scale({s})">'
           f'<rect x="-230" y="-760" width="460" height="760" rx="16" fill="#E6F2F8" opacity=".55" stroke="#9DB4C8" stroke-width="6"/>'
           f'<path d="M 150 -760 L 150 -700 Q 150 -660 110 -660 L 60 -660" stroke="#9AA3B5" stroke-width="12" fill="none"/>'
           f'<path d="M 10 -665 L 110 -665 L 90 -630 L 30 -630 Z" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/>')
    drops = "".join(f'<line x1="{30 + k * 15}" y1="{-610 + (k % 3) * 40}" x2="{24 + k * 15}" y2="{-570 + (k % 3) * 40}" stroke="{WATER}" stroke-width="5" stroke-linecap="round"/>' for k in range(5))
    out += f'<g id="{gid_drops}">{drops}</g>' if gid_drops else drops
    if hot:
        steam = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" opacity=".75"/>' for cx, cy, r in ((-120, -560, 70), (-40, -640, 60), (80, -560, 80), (-150, -420, 60), (140, -440, 55)))
        out += f'<g id="{gid_steam}" opacity="0">{steam}</g>' if gid_steam else steam
    return out + '</g>'


def thermo(x, y, val, col=RED, s=1.0, gid=None):
    h = {"heiß": 220, "lau": 120, "kalt": 40}[val]
    inner = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-26" y="-300" width="52" height="300" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
             f'<circle cx="0" cy="20" r="44" fill="{col}" stroke="{INK}" stroke-width="6"/><rect x="-12" y="{-h}" width="24" height="{h + 10}" rx="10" fill="{col}"/></g>')
    return f'<g id="{gid}">{inner}</g>' if gid else inner


def skin(x, y, gid_fat):
    """Hautschnitt: Hautschicht mit Fett-Tröpfchen."""
    fat = "".join(f'<ellipse cx="{x - 300 + k * 75}" cy="{y - 18}" rx="26" ry="14" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' for k in range(9))
    return (f'<rect x="{x - 340}" y="{y - 40}" width="680" height="200" rx="16" fill="#F4C8A8" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - 340}" y="{y + 60}" width="680" height="100" fill="#E8A98A" opacity=".6"/>' + f'<g id="{gid_fat}">{fat}</g>')


def soap(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-50" width="180" height="100" rx="40" fill="#BFE3F5" stroke="{INK}" stroke-width="6"/>'
            + text(0, 12, "SEIFE", 30, INK, 900) + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="#9DB4C8" stroke-width="3"/>' for cx, cy, r in ((-70, -70, 16), (-30, -90, 12), (20, -76, 18), (70, -95, 10))) + '</g>')


def bug(x, y, gid=None, good=True):
    col = "#7BD88F" if good else "#B07ACF"
    inner = (f'<ellipse cx="{x}" cy="{y}" rx="26" ry="18" fill="{col}" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{x - 8}" cy="{y - 4}" r="3" fill="{INK}"/><circle cx="{x + 8}" cy="{y - 4}" r="3" fill="{INK}"/><path d="M {x - 7} {y + 5} Q {x} {y + 10} {x + 7} {y + 5}" stroke="{INK}" stroke-width="3" fill="none"/>')
    return f'<g id="{gid}">{inner}</g>' if gid else inner


def lotion(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -50 -120 L 50 -120 L 60 60 Q 60 80 40 80 L -40 80 Q -60 80 -60 60 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-22" y="-160" width="44" height="40" rx="6" fill="{PINK}" stroke="{INK}" stroke-width="5"/>' + text(0, -10, "CREME", 24, INK, 900) + '</g>')


def runner(fid, x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">{stick(fid, 0, 0, 1.0, "smile", "both", extra=f"<rect x='-46' y='-220' width='92' height='60' rx='8' fill='{BLUEB}' stroke='{INK}' stroke-width='5'/>")}</g>'


def app_phone(x, y, w=440, h=800, inner="", gid=None):
    """Handy mit hellem App-Screen; inner in absoluten Koordinaten."""
    out = (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="56" fill="#3A3A44" stroke="{INK}" stroke-width="8"/>'
           f'<rect x="{x - w / 2 + 18}" y="{y - h / 2 + 18}" width="{w - 36}" height="{h - 36}" rx="42" fill="#ffffff"/>'
           f'<rect x="{x - 45}" y="{y - h / 2 + 28}" width="90" height="20" rx="10" fill="#0E0D12"/>' + inner)
    return f'<g id="{gid}">{out}</g>' if gid else out


def avatar(x, y, r=46, col=PINK, mood="smile"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="5"/>' + face(mood, x, y, INK, r / 58)


def toggle(x, y, on=True, gid=None):
    inner = (f'<rect x="{x - 50}" y="{y - 28}" width="100" height="56" rx="28" fill="{"#7BD88F" if on else "#CFC7BC"}" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{x + (22 if on else -22)}" cy="{y}" r="22" fill="#ffffff" stroke="{INK}" stroke-width="3"/>')
    return f'<g id="{gid}">{inner}</g>' if gid else inner


def visit_row(x, y, w, name, when, col=PINK, hl=False, gid=None, op=1):
    inner = ((f'<rect x="{x}" y="{y - 46}" width="{w}" height="92" rx="16" fill="{RED_BG}" stroke="{RED}" stroke-width="4"/>' if hl else "")
             + avatar(x + 50, y, 30, col) + text(x + 100, y - 4, name, 32, INK, 900, "start") + text(x + 100, y + 30, when, 22, "#7A8090", 800, "start"))
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def calendar30(x, y, gid_fill=None):
    cells = "".join(f'<rect x="{x - 210 + (k % 6) * 72}" y="{y - 150 + (k // 6) * 62}" width="60" height="50" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="3"/>' for k in range(30))
    fill = "".join(f'<rect id="{gid_fill}{k}" x="{x - 210 + (k % 6) * 72}" y="{y - 150 + (k // 6) * 62}" width="60" height="50" rx="8" fill="{RED}" opacity="0"/>' for k in range(30)) if gid_fill else ""
    return cells + fill + text(x, y - 175, "30 TAGE", 40, INK, 900)



def lockscreen(x, y, w=440, h=820, inner="", gid=None):
    """Sperrbildschirm (dunkel, Uhrzeit). inner in absoluten Koordinaten."""
    out = (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="56" fill="#3A3A44" stroke="{INK}" stroke-width="8"/>'
           f'<rect x="{x - w / 2 + 18}" y="{y - h / 2 + 18}" width="{w - 36}" height="{h - 36}" rx="42" fill="#2B2F45"/>'
           f'<rect x="{x - 45}" y="{y - h / 2 + 28}" width="90" height="20" rx="10" fill="#0E0D12"/>'
           + text(x, y - h / 2 + 170, "23:47", int(w / 4.2), "#ffffff", 800) + inner)
    return f'<g id="{gid}">{out}</g>' if gid else out


def notif(x, y, w, body, gid=None, op=0, hl=True):
    inner = (f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="120" rx="24" fill="#ffffff" stroke="{RED if hl else INK}" stroke-width="{5 if hl else 3}"/>'
             + heart(x - w / 2 + 52, y - 4, 22) + text(x - w / 2 + 96, y - 14, "Neue Aktivität", 24, "#7A8090", 800, "start")
             + text(x - w / 2 + 96, y + 26, body, 28, INK, 900, "start"))
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def video_screen(x, y, w, h, gid_heart_on=None, date="vor 3 Jahren"):
    """Video-Ansicht im Handy: buntes Video mit tanzendem Strichmännchen, Herz rechts, Datum."""
    vx, vy = x - w / 2, y - h / 2
    out = (f'<rect x="{vx}" y="{vy}" width="{w}" height="{h}" rx="20" fill="#C9B8F0"/>'
           f'<circle cx="{x - 60}" cy="{vy + 120}" r="46" fill="{YEL}" opacity=".9"/>'
           + f'<g transform="translate({x - 40},{vy + h - 90}) scale(.5)">' + stick("vs", 0, 0, 1.0, "laugh", "both") + '</g>'
           + heart(x + w / 2 - 54, y - 40, 30, "#ffffff")
           + (g(gid_heart_on, heart(x + w / 2 - 54, y - 40, 30, RED), 0) if gid_heart_on else "")
           + text(vx + 24, vy + h - 30, date, 26, "#ffffff", 900, "start"))
    return out


YEL = "#F4C23E"

NAIL = "#FBE9DF"; NAIL_S = "#C9907A"; TIP = "#F2B2A6"; KNUCK = "#D9A983"


def jag(x0, x1, y, n=6, amp=7):
    pts = []
    for k in range(n + 1):
        pts.append(f"{x0 + (x1 - x0) * k / n:.1f},{y + (amp if k % 2 else -amp * .3):.1f}")
    return " ".join(pts)


def finger_big(x, y, s=1.0, nail=.35, grime=False, inflamed=False, gid=None, extra="", length=560):
    """Großer Finger (Nahaufnahme), Spitze oben. nail = Länge der Nagelplatte (0..1, 1 = normal lang). Koordinaten lokal: Spitze bei y-360."""
    o = f'<g transform="translate({x},{y}) scale({s})">'
    o += f'<rect x="-115" y="-360" width="230" height="{length}" rx="115" fill="{SKIN}" stroke="{INK}" stroke-width="8"/>'
    o += f'<path d="M -60 120 Q 0 140 60 120 M -50 150 Q 0 165 50 150" stroke="{KNUCK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if inflamed:
        o += g(f"{gid}-inf", f'<ellipse cx="0" cy="-150" rx="140" ry="150" fill="{RED}" opacity=".35"/><ellipse cx="-104" cy="-150" rx="40" ry="90" fill="#E86A6A" stroke="{INK}" stroke-width="6"/>', 0)
    top = -110 - 220 * nail          # obere Kante der Nagelplatte
    o += f'<path d="M -80 -60 L -80 {top + 30} Q -80 {top} -50 {top} L 50 {top} Q 80 {top} 80 {top + 30} L 80 -60 Q 0 -30 -80 -60 Z" fill="{NAIL}" stroke="{NAIL_S}" stroke-width="6"/>'
    o += f'<path d="M -56 -66 Q 0 -110 56 -66 Q 0 -46 -56 -66 Z" fill="#ffffff" opacity=".85"/>'   # Lunula
    o += f'<path d="M -84 -58 Q 0 -24 84 -58" stroke="{KNUCK}" stroke-width="6" fill="none"/>'      # Nagelhaut
    if nail < .6:
        o += f'<polyline points="{jag(-78, 78, top + 2, 8, 9)}" stroke="{INK}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
        o += f'<path d="M -86 {top - 4} Q 0 {top - 60} 86 {top - 4}" fill="{TIP}" opacity=".9"/>'
        o += "".join(f'<line x1="{dx}" y1="{top - 14}" x2="{dx + 6}" y2="{top - 30}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>' for dx in (-40, 6, 44))
    else:
        o += f'<path d="M -80 {top + 30} Q -80 {top} -50 {top} L 50 {top} Q 80 {top} 80 {top + 30}" fill="#ffffff" stroke="{NAIL_S}" stroke-width="6"/>'
    if grime:
        o += f'<path d="M -74 {top + 14} Q 0 {top + 30} 74 {top + 14}" stroke="#7A6A4A" stroke-width="10" fill="none" opacity=".75" stroke-linecap="round"/>'
    o += extra + '</g>'
    return f'<g id="{gid}">{o}</g>' if gid else o


def bac(x, y, col="#7BD88F", gid=None, op=0, r=1.0):
    legs = "".join(f'<line x1="{x + 30 * r * math.cos(a)}" y1="{y + 20 * r * math.sin(a)}" x2="{x + 40 * r * math.cos(a)}" y2="{y + 30 * r * math.sin(a)}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    inner = (legs + f'<ellipse cx="{x}" cy="{y}" rx="{30 * r}" ry="{21 * r}" fill="{col}" stroke="{INK}" stroke-width="4"/>'
             + f'<circle cx="{x - 9 * r}" cy="{y - 4 * r}" r="{4 * r}" fill="{INK}"/><circle cx="{x + 9 * r}" cy="{y - 4 * r}" r="{4 * r}" fill="{INK}"/>'
             + f'<path d="M {x - 9 * r} {y + 7 * r} Q {x} {y + 2 * r} {x + 9 * r} {y + 7 * r}" stroke="{INK}" stroke-width="3" fill="none"/>')
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def wiggle(sel, t0, n=14):
    tw(f'tl.fromTo("{sel}",{{rotation:-8,transformOrigin:"50% 50%"}},{{rotation:8,duration:.25,yoyo:true,repeat:{n},ease:"sine.inOut"}},{t0:.3f});')


def hand2(x, y, s=1.0, rot=0, bitten=True):
    """Handrücken, Finger nach oben, mit Knöcheln, Nagelhaut und (abgekauten) Nägeln."""
    o = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
    o += f'<rect x="-70" y="120" width="140" height="110" rx="30" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>'
    o += f'<g transform="rotate(-38 -95 70)"><rect x="-120" y="-60" width="58" height="150" rx="29" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>'
    o += f'<rect x="-108" y="-46" width="34" height="{24 if bitten else 40}" rx="12" fill="{NAIL}" stroke="{NAIL_S}" stroke-width="3"/></g>'
    o += f'<rect x="-105" y="-40" width="210" height="190" rx="60" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>'
    for fx, fh in ((-72, 150), (-24, 185), (24, 175), (72, 135)):
        ty = -30 - fh
        o += f'<rect x="{fx - 23}" y="{ty}" width="46" height="{fh + 40}" rx="23" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>'
        o += "".join(f'<path d="M {fx - 12} {ty + fh * f_} Q {fx} {ty + fh * f_ + 6} {fx + 12} {ty + fh * f_}" stroke="{KNUCK}" stroke-width="4" fill="none" stroke-linecap="round"/>' for f_ in (.48, .78))
        if bitten:
            o += f'<path d="M {fx - 15} {ty + 48} L {fx - 15} {ty + 26} L {fx + 15} {ty + 26} L {fx + 15} {ty + 48} Q {fx} {ty + 54} {fx - 15} {ty + 48} Z" fill="{NAIL}" stroke="{NAIL_S}" stroke-width="3"/>'
            o += f'<polyline points="{jag(fx - 15, fx + 15, ty + 26, 4, 4)}" stroke="{INK}" stroke-width="3" fill="none"/>'
            o += f'<path d="M {fx - 16} {ty + 22} Q {fx} {ty + 8} {fx + 16} {ty + 22}" fill="{TIP}"/>'
        else:
            o += f'<rect x="{fx - 15}" y="{ty + 6}" width="30" height="44" rx="13" fill="{NAIL}" stroke="{NAIL_S}" stroke-width="3"/>'
    o += '</g>'
    return o


def mouth_bite(x, y, gid):
    """Großer Mund von vorn mit Ober-/Unterzähnen (getrennt animierbar)."""
    up = "".join(f'<rect x="{x - 150 + k * 50}" y="{y - 70}" width="46" height="56" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' for k in range(6))
    lo = "".join(f'<rect x="{x - 150 + k * 50}" y="{y + 14}" width="46" height="52" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' for k in range(6))
    return (f'<path d="M {x - 230} {y} Q {x} {y - 190} {x + 230} {y} Q {x} {y + 190} {x - 230} {y} Z" fill="#5A1E24" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M {x - 230} {y} Q {x} {y - 190} {x + 230} {y} Q {x} {y - 120} {x - 230} {y} Z" fill="#E77A86" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M {x - 230} {y} Q {x} {y + 190} {x + 230} {y} Q {x} {y + 120} {x - 230} {y} Z" fill="#E77A86" stroke="{INK}" stroke-width="6"/>'
            + g(f"{gid}-up", up, 1) + g(f"{gid}-lo", lo, 1))


def bits(x, y, gid, n=3):
    return "".join(g(f"{gid}{k}", f'<path d="M {x - 14} {y} Q {x} {y - 12} {x + 14} {y}" stroke="{NAIL_S}" stroke-width="7" fill="none" stroke-linecap="round"/>', 0) for k in range(n))


def fly_bits(gid, t0, n=3, dirs=((-120, -90), (110, -110), (-40, -150))):
    for k in range(n):
        dx, dy = dirs[k % len(dirs)]
        tw(f'tl.fromTo("#{gid}{k}",{{opacity:1,x:0,y:0,rotation:0}},{{opacity:0,x:{dx},y:{dy},rotation:{180 + k * 60},duration:.6,ease:"power2.out"}},{t0 + k * .05:.3f});')


def door_handle(x, y):
    return (f'<rect x="{x - 30}" y="{y - 70}" width="60" height="140" rx="12" fill="#C9CED6" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - 10}" y="{y - 20}" width="120" height="34" rx="17" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/>')


def cart(x, y):
    return (f'<path d="M {x - 90} {y - 70} L {x - 60} {y - 70} L {x - 40} {y + 30} L {x + 80} {y + 30} L {x + 100} {y - 50} L {x - 50} {y - 50}" stroke="{INK}" stroke-width="7" fill="none" stroke-linejoin="round"/>'
            + "".join(f'<line x1="{x - 46 + k * 30}" y1="{y - 50}" x2="{x - 34 + k * 26}" y2="{y + 30}" stroke="{INK}" stroke-width="3"/>' for k in range(5))
            + f'<circle cx="{x - 20}" cy="{y + 58}" r="14" fill="{INK}"/><circle cx="{x + 64}" cy="{y + 58}" r="14" fill="{INK}"/>')


def mini_phone(x, y):
    return (f'<rect x="{x - 50}" y="{y - 90}" width="100" height="180" rx="18" fill="#3A3A44" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - 40}" y="{y - 78}" width="80" height="156" rx="10" fill="#BFE3F5"/>')


def tooth(x, y, s=1.0, crack=True):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -70 -80 Q -90 -10 -60 40 Q -50 110 -30 120 Q -10 120 -5 60 Q 0 40 5 60 Q 10 120 30 120 Q 50 110 60 40 Q 90 -10 70 -80 Q 0 -110 -70 -80 Z" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            + (f'<path d="M 30 -92 L 10 -50 L 28 -30 L 5 10" stroke="{RED}" stroke-width="6" fill="none"/>' if crack else "") + '</g>')


import math

def sink(x, y, gid_x=None):
    """Waschbecken auf Säule, (x,y) = Boden-Mitte."""
    o = (f'<rect x="{x - 26}" y="{y - 330}" width="52" height="330" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
         f'<path d="M {x - 150} {y - 360} L {x + 150} {y - 360} Q {x + 140} {y - 270} {x} {y - 260} Q {x - 140} {y - 270} {x - 150} {y - 360} Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="{x - 160}" y="{y - 378}" width="320" height="26" rx="12" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
         f'<path d="M {x - 10} {y - 378} L {x - 10} {y - 430} Q {x - 10} {y - 450} {x + 20} {y - 450} L {x + 50} {y - 450} L {x + 50} {y - 425}" stroke="#9AA3B5" stroke-width="16" fill="none" stroke-linecap="round"/>'
         f'<rect x="{x + 90}" y="{y - 450}" width="44" height="72" rx="10" fill="#F1A1A4" stroke="{INK}" stroke-width="5"/><rect x="{x + 104}" y="{y - 472}" width="16" height="24" fill="#ffffff" stroke="{INK}" stroke-width="4"/>')
    if gid_x:
        o += g(gid_x, f'<path d="M {x - 120} {y - 480} L {x + 120} {y - 260} M {x + 120} {y - 480} L {x - 120} {y - 260}" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>', 0)
    return o


def door(x, y):
    return (f'<rect x="{x - 100}" y="{y - 540}" width="200" height="540" rx="6" fill="#C89A5E" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - 76}" y="{y - 510}" width="152" height="200" rx="6" fill="none" stroke="#9C7140" stroke-width="5"/>'
            f'<circle cx="{x + 66}" cy="{y - 270}" r="12" fill="{YEL}" stroke="{INK}" stroke-width="4"/>')


def toilet_side(x, y, s=1.0):
    """Klo in echter Seitenansicht (Spülkasten links, Sitz als Balken, kein Wasser sichtbar). (x,y) = Boden-Mitte Schüssel."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-175" y="-400" width="95" height="200" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-160" y="-418" width="65" height="22" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M -95 -195 L 125 -195 Q 125 -110 50 -80 L 40 0 L -55 0 L -60 -80 Q -95 -110 -95 -195 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-105" y="-222" width="245" height="30" rx="15" fill="#F3F1EE" stroke="{INK}" stroke-width="6"/></g>')


def sitter(fid, x, y, s=1.0, mood="smile", phone=True):
    """Figur sitzt AUF dem Klo (Seitenansicht, Spülkasten links), Blick nach rechts. (x,y) = Boden-Mitte vom Klo."""
    o = toilet_side(x, y, s)
    hx, hy = x - 15 * s, y - 232 * s
    nx, ny = x - 5 * s, y - 425 * s
    o += (f'<ellipse cx="{hx}" cy="{hy + 4 * s}" rx="{34 * s}" ry="{16 * s}" fill="{INK}"/>'
          f'<path d="M {hx} {hy} L {nx} {ny} M {hx} {hy} L {x + 165 * s} {hy - 4 * s} L {x + 175 * s} {y - 8 * s} L {x + 212 * s} {y - 8 * s}" stroke="{INK}" stroke-width="{11 * s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M {nx} {ny + 30 * s} L {x + 80 * s} {y - 315 * s} L {x + 115 * s} {y - 390 * s}" stroke="{INK}" stroke-width="{11 * s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<circle cx="{x + 5 * s}" cy="{y - 485 * s}" r="{58 * s}" fill="#ffffff" stroke="{INK}" stroke-width="{8 * s}"/>' + face(mood, x + 5 * s, y - 485 * s, INK, s))
    if phone:
        o += f'<rect x="{x + 98 * s}" y="{y - 470 * s}" width="{62 * s}" height="{110 * s}" rx="{10 * s}" fill="#F1A1A4" stroke="{INK}" stroke-width="{6 * s}" transform="rotate(15 {x + 129 * s} {y - 415 * s})"/>'
    return o

def confetti(x, y, gid, n=14):
    cols = ("#F1A1A4", "#7BD88F", "#6A4BD0", "#F4C23E", "#3B82F6")
    return "".join(g(f"{gid}{k}", f'<rect x="{x + (k * 73) % 420 - 210}" y="{y + (k * 47) % 260 - 130}" width="12" height="26" rx="3" fill="{cols[k % 5]}" transform="rotate({k * 37} {x + (k * 73) % 420 - 210} {y + (k * 47) % 260 - 130})"/>', 0) for k in range(n))


def poke(gid):
    return g(gid, f'<g transform="translate(1180,700)"><rect x="-420" y="-34" width="360" height="68" rx="34" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>'
                  f'<rect x="-80" y="-70" width="200" height="140" rx="40" fill="{SKIN}" stroke="{INK}" stroke-width="6"/></g>', 1)


def raccoon(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    o += "".join(f'<path d="M {-170 + k * 22} {-60 - k * 10} q 12 -14 24 0" stroke="#3A3A44" stroke-width="16" fill="none"/>' for k in range(0))
    o += (f'<path d="M -150 -40 Q -260 -120 -230 -230 Q -210 -150 -130 -100 Z" fill="#9AA3B5" stroke="{INK}" stroke-width="6"/>'
          + "".join(f'<path d="M {-238 + k * 18} {-200 + k * 30} l 30 -8" stroke="#3A3A44" stroke-width="12" stroke-linecap="round"/>' for k in range(4))
          + f'<ellipse cx="0" cy="-60" rx="170" ry="100" fill="#B8BEC9" stroke="{INK}" stroke-width="7"/>'
          + "".join(f'<rect x="{dx}" y="10" width="34" height="60" rx="14" fill="#7A8090" stroke="{INK}" stroke-width="5"/>' for dx in (-120, -60, 50, 100))
          + f'<circle cx="150" cy="-160" r="90" fill="#B8BEC9" stroke="{INK}" stroke-width="7"/>'
          + f'<path d="M 90 -240 L 110 -300 L 140 -245 Z M 170 -245 L 200 -300 L 215 -235 Z" fill="#9AA3B5" stroke="{INK}" stroke-width="6"/>'
          + f'<path d="M 70 -180 Q 150 -215 235 -180 L 230 -140 Q 150 -165 75 -140 Z" fill="#3A3A44"/>'
          + f'<circle cx="120" cy="-165" r="12" fill="#ffffff"/><circle cx="190" cy="-165" r="12" fill="#ffffff"/>'
          + f'<circle cx="122" cy="-165" r="6" fill="{INK}"/><circle cx="192" cy="-165" r="6" fill="{INK}"/>'
          + f'<ellipse cx="160" cy="-110" rx="20" ry="14" fill="{INK}"/></g>')
    return o


def chat_squad(x, y, inner=""):
    w, h = 440, 760
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="56" fill="#1F1F27" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{x - w / 2 + 18}" y="{y - h / 2 + 18}" width="{w - 36}" height="{h - 36}" rx="42" fill="#F3F1EE"/>'
            f'<rect x="{x - w / 2 + 18}" y="{y - h / 2 + 18}" width="{w - 36}" height="100" rx="42" fill="#2B2B35"/>'
            f'<circle cx="{x - w / 2 + 70}" cy="{y - h / 2 + 70}" r="22" fill="{LILA}"/>'
            + text(x - w / 2 + 106, y - h / 2 + 66, "Squad", 32, "#ffffff", 900, "start") + text(x - w / 2 + 106, y - h / 2 + 96, "4 online", 20, "#9AA3B5", 800, "start") + inner)


def bubble2(x, y, t, me=False, size=26, gid=None, name=""):
    w = len(t + name) * size * .56 + 40; h = size * 1.9
    x0 = x - w if me else x
    fill = "#4CC46A" if me else "#ffffff"; tc = "#ffffff" if me else INK
    inner = (f'<rect x="{x0}" y="{y - h / 2}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
             + (f'<text x="{x0 + 18}" y="{y + size * .36}" font-family="Nunito" font-weight="900" font-size="{size}"><tspan fill="{LILA}">{name}</tspan><tspan fill="{tc}">{t}</tspan></text>'))
    return g(gid, inner, 0) if gid else inner


def doctor(fid, x, y, s=1.0):
    return (stick(fid, x, y, s, "smile", "up")
            + f'<rect x="{x - 48 * s}" y="{y - 360 * s}" width="{96 * s}" height="{200 * s}" rx="{14 * s}" fill="#ffffff" stroke="{INK}" stroke-width="{5 * s}"/>'
            + f'<rect x="{x + 6 * s}" y="{y - 320 * s}" width="{28 * s}" height="{28 * s}" fill="#ffffff" stroke="{RED}" stroke-width="{4 * s}"/><path d="M {x + 20 * s} {y - 314 * s} v {16 * s} M {x + 12 * s} {y - 306 * s} h {16 * s}" stroke="{RED}" stroke-width="{4 * s}"/>')


def flat_hand(x, y, s=1.0, n_bac=0, wet=False, gid_prefix="fh"):
    o = hand2(x, y, s, 0, False)
    o += "".join(bac(x - 70 * s + (k % 4) * 46 * s, y - 120 * s + (k // 4) * 70 * s, ("#7BD88F", "#B07ACF", "#F4C23E")[k % 3], f"{gid_prefix}-b{k}", 1, .55 * s) for k in range(n_bac))
    if wet:
        o += "".join(f'<path d="M {x - 60 * s + k * 40 * s} {y + 240 * s} q -10 18 0 28 q 10 -10 0 -28" fill="#7FC4F0" stroke="{INK}" stroke-width="3"/>' for k in range(4))
    return o


def poop(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -50 30 Q -60 0 -30 -5 Q -40 -30 -10 -35 Q -15 -60 10 -65 Q 15 -45 35 -35 Q 55 -20 45 0 Q 70 10 55 30 Z" fill="#7A4A2A" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="-12" cy="0" r="5" fill="#ffffff"/><circle cx="14" cy="0" r="5" fill="#ffffff"/></g>')


def phone_germs(x, y, w, h, n=10, gid="pg", op=0, with_poop=True):
    inner = "".join(bac(x - w / 2 + 40 + (k * 53) % (w - 70), y - h / 2 + 60 + (k * 97) % (h - 110), ("#7BD88F", "#B07ACF", "#F4C23E")[k % 3], None, 1, .6) for k in range(n))
    if with_poop:
        inner += poop(x, y + h * .25, .9)
    return g(gid, inner, op)


def snout():
    return (f'<ellipse cx="0" cy="-405" rx="26" ry="18" fill="#F1A1B4" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="-9" cy="-405" r="4" fill="{INK}"/><circle cx="9" cy="-405" r="4" fill="{INK}"/>'
            f'<path d="M -50 -470 L -40 -505 L -20 -478 Z M 50 -470 L 40 -505 L 20 -478 Z" fill="#F1A1B4" stroke="{INK}" stroke-width="4"/>')


def cobweb(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    o = f'<g transform="translate({x},{y}) scale({sx},{s})" opacity=".85">'
    for a in range(0, 91, 15):
        r = math.radians(a)
        o += f'<line x1="0" y1="0" x2="{230 * math.cos(r):.1f}" y2="{230 * math.sin(r):.1f}" stroke="#9A9088" stroke-width="3"/>'
    for rr in (60, 110, 160, 210):
        pts = " ".join(f"{rr * math.cos(math.radians(a)):.1f},{rr * math.sin(math.radians(a)):.1f}" for a in range(0, 91, 15))
        o += f'<polyline points="{pts}" fill="none" stroke="#9A9088" stroke-width="3"/>'
    o += f'<line x1="150" y1="150" x2="150" y2="250" stroke="#9A9088" stroke-width="2"/><ellipse cx="150" cy="262" rx="14" ry="12" fill="{INK}"/>'
    o += "".join(f'<path d="M 150 262 l {dx} {dy}" stroke="{INK}" stroke-width="3"/>' for dx, dy in ((-24, -10), (-26, 4), (-22, 16), (24, -10), (26, 4), (22, 16)))
    return o + '</g>'


def chipbag(x, y, s=1.0, gid=None, op=1, inner=""):
    o = (f'<g transform="translate({x},{y}) scale({s})">'
         f'<path d="M -150 -220 L 150 -220 L 170 200 Q 0 230 -170 200 Z" fill="#F4C23E" stroke="{INK}" stroke-width="8"/>'
         f'<path d="M -150 -220 l 20 -22 l 20 22 l 20 -22 l 20 22 l 20 -22 l 20 22 l 20 -22 l 20 22 l 20 -22 l 20 22 l 20 -22 l 20 22 l 20 -22 l 20 22" fill="none" stroke="{INK}" stroke-width="6"/>'
         f'<ellipse cx="0" cy="10" rx="110" ry="80" fill="#E3454C" stroke="{INK}" stroke-width="6"/>'
         + text(0, 30, "CHIPS", 54, "#ffffff", 900)
         + "".join(f'<path d="M {cx - 30} {-235} q 30 -28 60 0 q -30 14 -60 0 Z" fill="#F7D774" stroke="{INK}" stroke-width="4"/>' for cx in (-70, 0, 70))
         + inner + '</g>')
    return f'<g id="{gid}" opacity="{op}">{o}</g>' if gid else o


def virus(x, y, r=22, gid=None, op=1):
    spikes = "".join(f'<line x1="{x + r * math.cos(a):.1f}" y1="{y + r * math.sin(a):.1f}" x2="{x + (r + 12) * math.cos(a):.1f}" y2="{y + (r + 12) * math.sin(a):.1f}" stroke="{INK}" stroke-width="4"/><circle cx="{x + (r + 14) * math.cos(a):.1f}" cy="{y + (r + 14) * math.sin(a):.1f}" r="5" fill="{RED}"/>' for a in [k * math.pi / 4 for k in range(8)])
    inner = spikes + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E86A6A" stroke="{INK}" stroke-width="4"/><circle cx="{x - 7}" cy="{y - 4}" r="3" fill="{INK}"/><circle cx="{x + 7}" cy="{y - 4}" r="3" fill="{INK}"/>'
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def censor(x, y, w=420, gid="cz", op=1):
    return g(gid, f'<rect x="{x - w / 2}" y="{y - 75}" width="{w}" height="150" rx="16" fill="#141218" stroke="{INK}" stroke-width="4"/>'
             + text(x, y - 5, "ZENSIERT", 58, "#ffffff", 900) + text(x, y + 45, "Auflösung am Ende", 28, "#9AA3B5", 800), op)


def tiles(y0=300, y1=1240):
    o = f'<rect x="0" y="{y0}" width="1080" height="{y1 - y0}" fill="#E4E8EC"/>'
    o += "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#CDD3DA" stroke-width="3"/>' for y in range(y0, y1, 80))
    o += "".join(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="#CDD3DA" stroke-width="3"/>' for x in range(0, 1080, 80))
    return o


def stall(x0=60, x1=1020):
    return (f'<rect x="{x0}" y="380" width="26" height="820" fill="#9AA3B5" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x1 - 26}" y="380" width="26" height="820" fill="#9AA3B5" stroke="{INK}" stroke-width="4"/>')


def roll(x, y, s=1.0, dots=False, gid_dots=None):
    o = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-20" width="140" height="16" rx="6" fill="#9AA3B5" stroke="{INK}" stroke-width="4"/>'
         f'<rect x="-60" y="-4" width="120" height="110" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
         f'<ellipse cx="60" cy="51" rx="14" ry="55" fill="#F3F1EE" stroke="{INK}" stroke-width="4"/><ellipse cx="60" cy="51" rx="5" ry="18" fill="#C89A5E"/>'
         f'<path d="M -60 90 L -60 200 L 40 200 L 40 106" fill="#ffffff" stroke="{INK}" stroke-width="4"/>')
    if dots:
        d = "".join(f'<circle cx="{-50 + (k * 37) % 100}" cy="{10 + (k * 53) % 180}" r="6" fill="#B5C96A" stroke="#6E7F2E" stroke-width="2"/>' for k in range(10))
        o += g(gid_dots, d, 0) if gid_dots else d
    return o + '</g>'


def seat_top(x, y, s=1.0, paper=0, gid_paper=None):
    """Klobrille von oben (Ring) mit optionalen Klopapier-Streifen."""
    o = (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="230" ry="280" fill="#ffffff" stroke="{INK}" stroke-width="8"/>'
         f'<ellipse cx="0" cy="20" rx="140" ry="190" fill="#9FD3F0" stroke="{INK}" stroke-width="6"/>')
    strips = ""
    for k in range(paper):
        a = -150 + k * 60
        strips += f'<g transform="rotate({a})"><rect x="-55" y="-275" width="110" height="105" rx="6" fill="#FDFDFB" stroke="#B8B0A4" stroke-width="3"/></g>'
    if gid_paper:
        o += "".join(g(f"{gid_paper}{k}", f'<g transform="rotate({-150 + k * 60})"><rect x="-55" y="-275" width="110" height="105" rx="6" fill="#FDFDFB" stroke="#B8B0A4" stroke-width="3"/></g>', 0) for k in range(6))
    return o + strips + '</g>'


def chicken(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="120" ry="95" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="100" cy="-90" r="55" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M 80 -150 q 10 -30 25 -5 q 12 -30 25 0 q 10 -20 15 10 Z" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
            f'<polygon points="150,-90 190,-80 150,-70" fill="{YEL}" stroke="{INK}" stroke-width="4"/><circle cx="115" cy="-100" r="7" fill="{INK}"/>'
            f'<path d="M 140 -60 q 10 20 -5 30" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M -40 90 L -50 170 M -50 170 l -25 10 M -50 170 l 15 15 M 40 90 L 30 170 M 30 170 l -25 10 M 30 170 l 15 15" stroke="#E07A2E" stroke-width="8" stroke-linecap="round" fill="none"/>'
            f'<path d="M -120 -10 q -50 -40 -30 -90 q 10 40 40 50" fill="#ffffff" stroke="{INK}" stroke-width="6"/></g>')


def hover_fig(x, y, s=1.0):
    """Figur schwebt über dem Klo: Hintern über dem Sitz, Füße vor dem Klo, Knie gebeugt."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M -60 -260 L 60 -190 L 110 0 L 140 0 M -60 -260 L 90 -210 L 150 0 L 180 0" stroke="{INK}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M -60 -260 L -15 -445" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M -20 -420 L 80 -360 L 150 -400 M -20 -420 L 70 -330 L 140 -345" stroke="{INK}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-500" r="58" fill="#ffffff" stroke="{INK}" stroke-width="8"/>' + face("shock", 0, -500, INK, 1.0)
            + "".join(f'<path d="M {-110 + k * 6} {-250 + k * 22} l -24 -4" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for k in range(3)) + '</g>')

def bladder(x, y, fill=.4):
    h = 220
    return (f'<g transform="translate({x},{y})"><path d="M -110 -20 Q -120 -130 0 -140 Q 120 -130 110 -20 Q 100 80 20 100 L 20 140 L -20 140 L -20 100 Q -100 80 -110 -20 Z" fill="#F7DDE0" stroke="{INK}" stroke-width="7"/>'
            f'<clipPath id="bl-c"><path d="M -110 -20 Q -120 -130 0 -140 Q 120 -130 110 -20 Q 100 80 20 100 L -20 100 Q -100 80 -110 -20 Z"/></clipPath>'
            f'<rect x="-120" y="{100 - h * fill}" width="240" height="{h * fill}" fill="#F4D35E" clip-path="url(#bl-c)" opacity=".9"/></g>')


def plume(x, y, gid, n=26):
    return "".join(g(f"{gid}{k}", f'<circle cx="{x - 120 + (k * 47) % 240}" cy="{y}" r="{7 + k % 3 * 3}" fill="#B5C96A" stroke="#6E7F2E" stroke-width="2" opacity=".85"/>', 0) for k in range(n))


def toilet_open(x, y, s=1.0):
    """Klo von vorne-seitlich ohne Deckel (öffentlich)."""
    return toilet(x, y, s)


def sofa(x, y, s=1.0, col="#6A8FC7"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-260" y="-330" width="520" height="190" rx="40" fill="{col}" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-280" y="-170" width="560" height="120" rx="30" fill="{col}" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-310" y="-250" width="80" height="200" rx="34" fill="{col}" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="230" y="-250" width="80" height="200" rx="34" fill="{col}" stroke="{INK}" stroke-width="7"/>'
            f'<line x1="0" y1="-170" x2="0" y2="-60" stroke="{INK}" stroke-width="4" opacity=".5"/>'
            f'<rect x="-270" y="-50" width="24" height="50" fill="{INK}"/><rect x="246" y="-50" width="24" height="50" fill="{INK}"/></g>')


def sofa_fig(fid, x, y, s=1.0, mood="smug", phone=True, lying=False):
    o = sofa(x, y, s)
    hy = y - 165 * s
    o += (f'<path d="M {x} {hy} L {x} {hy - 190 * s} M {x} {hy} L {x - 70 * s} {hy + 15 * s} L {x - 75 * s} {y - 5 * s} M {x} {hy} L {x + 70 * s} {hy + 15 * s} L {x + 75 * s} {y - 5 * s}" stroke="{INK}" stroke-width="{11 * s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M {x} {hy - 160 * s} L {x - 70 * s} {hy - 80 * s} L {x - 20 * s} {hy - 60 * s} M {x} {hy - 160 * s} L {x + 70 * s} {hy - 90 * s} L {x + 60 * s} {hy - 150 * s}" stroke="{INK}" stroke-width="{11 * s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<circle cx="{x}" cy="{hy - 250 * s}" r="{58 * s}" fill="#ffffff" stroke="{INK}" stroke-width="{8 * s}"/>' + face(mood, x, hy - 250 * s, INK, s))
    if phone:
        o += f'<rect x="{x + 35 * s}" y="{hy - 215 * s}" width="{56 * s}" height="{96 * s}" rx="{10 * s}" fill="#F1A1A4" stroke="{INK}" stroke-width="{5 * s}"/>'
    return o


def calpage(x, y, top, big, gid=None, op=1, s=1.0, cross=False, col=None):
    inner = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-170" width="300" height="340" rx="22" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M -150 -110 L -150 -148 Q -150 -170 -128 -170 L 128 -170 Q 150 -170 150 -148 L 150 -110 Z" fill="{col or RED}" stroke="{INK}" stroke-width="7"/>'
             + text(0, -125, top, 34, "#ffffff", 900) + text(0, 40, big, min(64, int(470 / max(len(big), 1))), INK, 900)
             + (f'<path d="M -110 -80 L 110 140 M 110 -80 L -110 140" stroke="{RED}" stroke-width="12" stroke-linecap="round" opacity=".85"/>' if cross else "") + '</g>')
    return f'<g id="{gid}" opacity="{op}">{inner}</g>' if gid else inner


def medal(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -30 -90 L 0 -20 L 30 -90" stroke="{RED}" stroke-width="14" fill="none"/>'
            f'<circle cx="0" cy="10" r="38" fill="{YEL}" stroke="{INK}" stroke-width="6"/>' + text(0, 24, "1", 40, INK, 900) + '</g>')


def flagpost(x, y, s=1.0):
    chk = "".join(f'<rect x="{x + (i % 4) * 30 * s}" y="{y - 360 * s + (i // 4) * 30 * s}" width="{30 * s}" height="{30 * s}" fill="{INK if (i + i // 4) % 2 else "#ffffff"}"/>' for i in range(12))
    return f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 360 * s}" stroke="{INK}" stroke-width="{10 * s}"/>' + chk + f'<rect x="{x}" y="{y - 360 * s}" width="{120 * s}" height="{90 * s}" fill="none" stroke="{INK}" stroke-width="5"/>'


def cloud(x, y, s=1.0, col="#4A4F63", label=""):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -150 40 Q -200 40 -190 -10 Q -190 -70 -120 -60 Q -100 -130 -20 -110 Q 40 -160 100 -100 Q 180 -110 180 -30 Q 220 40 150 40 Z" fill="{col}" stroke="{INK}" stroke-width="7"/>'
            + (text(0, -20, label, 36, "#ffffff", 900) if label else "") + '</g>')


def bucket(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -60 -120 L 60 -120 L 46 0 L -46 0 Z" fill="#7FB3E0" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M -60 -120 Q 0 -200 60 -120" stroke="{INK}" stroke-width="6" fill="none"/></g>')


def dog(x, y, s=1.0, ball=True):
    o = (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-110" rx="120" ry="55" fill="#D9A066" stroke="{INK}" stroke-width="6"/>'
         + "".join(f'<rect x="{dx}" y="-75" width="22" height="75" rx="10" fill="#D9A066" stroke="{INK}" stroke-width="5"/>' for dx in (-95, -55, 40, 80))
         + f'<path d="M -120 -130 q -50 -40 -40 -80" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
         f'<circle cx="130" cy="-170" r="55" fill="#D9A066" stroke="{INK}" stroke-width="6"/><ellipse cx="110" cy="-215" rx="20" ry="38" fill="#9C6A3A" stroke="{INK}" stroke-width="5" transform="rotate(-20 110 -215)"/>'
         f'<circle cx="145" cy="-182" r="7" fill="{INK}"/><ellipse cx="185" cy="-160" rx="12" ry="9" fill="{INK}"/>')
    if ball:
        o += f'<circle cx="195" cy="-135" r="28" fill="#C6E048" stroke="{INK}" stroke-width="5"/>'
    return o + '</g>'


def gears(x, y, s=1.0, gid=None):
    def gear(cx, cy, r):
        teeth = "".join(f'<rect x="{cx - 9}" y="{cy - r - 16}" width="18" height="24" fill="#9AA3B5" stroke="{INK}" stroke-width="3" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 45))
        return teeth + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{r * .35}" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
    inner = f'<g transform="translate({x},{y}) scale({s})"><g class="gA">{gear(-40, 0, 46)}</g><g class="gB">{gear(52, 40, 32)}</g></g>'
    return g(gid, inner, 1) if gid else inner


def deadline(x, y, txt, gid=None, op=1, s=1.0):
    inner = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-90" width="400" height="180" rx="24" fill="#141218" stroke="{INK}" stroke-width="6"/>'
             + text(0, -40, "ABGABE IN", 30, "#9AA3B5", 900) + text(0, 50, txt, 84, RED, 900) + '</g>')
    return g(gid, inner, op) if gid else inner


# ================= CUES =================
t_sekunde = ws("Sekunde"); t_bastard = ws("Bastard"); t_glueck = ws("Glückwunsch"); t_schlauer = ws("schlauer"); t_streber0 = ws("Streber"); t_aber0 = ws("Aber", t_streber0); t_verk = ws("verkackst")
t_knapper = ws("knapper"); t_gefaehrlich = ws("gefährlicher"); t_ganz = ws("ganz"); t_unten0 = ws("unten"); t_aber1 = ws("Aber", t_unten0); t_gehirn0 = ws("Gehirn", t_aber1); t_sofa0 = ws("Sofa", t_aber1)
t_e1 = ws("Ebene"); t_forscher = ws("Forscher"); t_eimer = ws("Eimer"); t_meisten = ws("meisten"); t_geschleppt = ws("geschleppt"); t_abzuhaken = ws("abzuhaken"); t_hund = ws("Hund"); t_ball = ws("Ball"); t_hund2 = ws("Hund", t_ball)
t_schick = ws("Schick"); t_hausaufgaben = ws("Hausaufgaben"); t_fragt = ws("fragt"); t_fertig = ws("fertig", t_fragt)
t_e2 = ws("Ebene", t_fertig); t_psych = ws("Psychologen"); t_unerledigt = ws("unerledigte"); t_hintergrund = ws("Hintergrund"); t_experiment = ws("Experiment"); t_gezockt = ws("gezockt"); t_kreativer = ws("kreativere")
t_teil = ws("Teil", t_kreativer); t_dieselbe = ws("Dieselbe"); t_letzten2 = ws("letzten", t_dieselbe); t_weniger = ws("weniger"); t_panik = ws("Panik"); t_penner = ws("Penner")
t_ehrlich = ws("Ehrlich"); t_bisschen = ws("bisschen"); t_zuviel = ws("Zu", t_bisschen); t_duemmer = ws("dümmer")
t_hey = ws("hey"); t_druck3 = ws("Druck", t_hey); t_weisst = ws("Weißt"); t_es = ws("Es", t_weisst); t_ohne = ws("Ohne", t_es); t_und_l = ws("Und", t_ohne); t_lappen = ws("Lappen")
t_wie = ws("Wie", t_lappen); t_abgabe = ws("Abgabe"); t_videos = ws("Videos")
t_dunkel = ws("Und", t_videos); t_e3 = ws("Ebene", t_videos); t_stunde3 = ws("Stunde", t_e3); t_e4 = ws("Ebene", t_stunde3); t_minute4 = ws("Minute", t_e4)
t_unten3 = ws("unten", t_minute4); t_teil2 = ws("Teil", t_minute4)
BADGES = ((1, "−1 Woche"), (2, "−1 Tag"), (3, "−1 Std."), (4, "−1 Min."))

# ================= SZENEN =================
# A1 Hook: Sofa, Abgabe-Countdown läuft runter
A1 = (ground(1240) + sofa_fig("a1", 330, 1240, .85, "smug")
      + "".join(deadline(790, 560, tt, f"a1-d{k}", 1 if k == 0 else 0, .9) for k, tt in enumerate(("00:10", "00:03", "00:01"))))
scene("a1", 0, t_glueck - .1, A1)
show("#a1-d1", t_sekunde - .3); hide("#a1-d0", t_sekunde - .3); show("#a1-d2", t_bastard - .2); hide("#a1-d1", t_bastard - .2)

# A2 Glückwunsch: schlauer als Streber – wenn du's nicht verkackst
nerd = lambda x, y, s: stick("a2n", x, y, s, "smile", "down") + f'<g transform="translate({x},{y}) scale({s})"><circle cx="-19" cy="-426" r="16" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="19" cy="-426" r="16" fill="none" stroke="{INK}" stroke-width="5"/><line x1="-3" y1="-426" x2="3" y2="-426" stroke="{INK}" stroke-width="5"/></g>'
A2 = (ground(1240) + confetti(540, 480, "a2-c")
      + stick("a2m", 360, 1240, 1.05, "laugh", "up") + g("a2-b", brain(360, 600, .45) + text(360, 500, "schlau", 40, LILA, 900), 0)
      + g("a2-n", nerd(780, 1240, .8) + pill("a2-np", 780, 760, "Streber", "white", 34, 1), 0)
      + g("a2-v", f'<rect width="1080" height="1920" fill="{BG}"/>' + ground(1240) + stick("a2s", 540, 1240, 1.15, "shock", "down") + pill("a2-vp", 540, 420, "nur wenn du's nicht verk*ckst", "red", 40, 1) + poke("a2-fi"), 0))
scene("a2", t_glueck - .1, t_knapper - .2, A2)
for k in range(14):
    tw(f'tl.fromTo("#a2-c{k}",{{opacity:1,y:-60}},{{y:{220 + k * 12},rotation:{90 + k * 20},duration:1.4,ease:"power1.in"}},{t_glueck + k * .02:.3f});')
pop("#a2-b", t_schlauer - .1, .5, .2); pop("#a2-n", t_streber0 - .2, .7, .2)
show("#a2-v", t_aber0 - .05); tw(f'tl.fromTo("#a2-fi",{{x:400}},{{x:-60,duration:.18,ease:"power2.out"}},{t_verk - .3:.3f});')

# C Eisberg
C = ice("c-i", 0, BADGES, "") + g("c-t", text(540, 170, "LETZTE-SEKUNDE-EISBERG", 58, INK, 900), 1) + g("c-e", f'<ellipse cx="490" cy="1150" rx="26" ry="12" fill="#F4C23E"/><ellipse cx="590" cy="1150" rx="26" ry="12" fill="#F4C23E"/><ellipse cx="490" cy="1150" rx="6" ry="11" fill="#020407"/><ellipse cx="590" cy="1150" rx="6" ry="11" fill="#020407"/>', 0)
scene("c", t_knapper - .2, t_aber1 - .1, C, dark=True)
tw(f'tl.to("#c-i",{{y:{-(LV[4] - 700)},duration:{max(1.0, t_unten0 - t_gefaehrlich):.2f},ease:"power1.inOut"}},{t_gefaehrlich - .3:.3f});'); hide("#c-t", t_gefaehrlich)
tw(f'tl.fromTo("#c-e",{{opacity:0}},{{opacity:1,duration:.6}},{t_unten0:.3f});')

# T1 offene Schleife: Gehirn über dem Sofa mit „?“
T1 = (ground(1240) + sofa_fig("t1", 540, 1240, .85, "smug") + g("t1-b", brain(540, 560, .7) + qmark(540, 560, 120, "#ffffff"), 0) + g("t1-l", text(540, 330, "am Ende", 52, LILA, 900), 0))
scene("t1", t_aber1 - .1, t_e1, T1, bg="#EAE3D9")
pop("#t1-b", t_gehirn0 - .2, .5, .2); pop("#t1-l", t_sofa0)

# D Ebene 1
D = ice("d-i", 0, BADGES[:1])
scene("d", t_e1, t_forscher - .1, D, dark=True)
pop("#d-i-b1", t_e1 + .1, .8, .2)

# E1a Eimer-Studie (Pre-Crastination)
E1a = (mini_ice(1) + pill("e1a-l", 540, 380, "STUDIE", "white", 46, 1) + ground(1240)
       + f'<rect x="120" y="1180" width="840" height="20" fill="#CFC7BC"/>' + flagpost(960, 1240, .8)
       + g("e1a-b2", bucket(800, 1240, .8), 1) + g("e1a-fig", stick("e1af", 180, 1240, 1.0, "smile", "hold") + g("e1a-b1", bucket(250, 1150, .7), 0), 1)
       + g("e1a-w", pill("e1a-wp", 540, 520, "extra weit geschleppt", "red", 40, 1), 0)
       + g("e1a-h", pill("e1a-hp", 540, 620, "Hauptsache abgehakt ✓", "lila", 40, 1), 0)
       + text(540, 1290, "Quelle: Rosenbaum u. a., 2014", 26, "#7A8090", 800))
scene("e1a", t_forscher - .1, t_hund - .4, E1a, bg=BG)
show("#e1a-b1", t_meisten - .1)
tw(f'tl.to("#e1a-fig",{{x:560,duration:{max(1.0, t_abzuhaken - t_meisten):.2f},ease:"none"}},{t_meisten + .2:.3f});')
pop("#e1a-w", t_geschleppt - .3); pop("#e1a-h", t_abzuhaken - .1)

# E1b Hund bringt Ball, bevor du wirfst → „Ein Hund!“ größer
E1b = (mini_ice(1) + ground(1240) + stick("e1b", 260, 1240, 1.0, "shock", "hold") + f'<circle cx="330" cy="900" r="26" fill="#C6E048" stroke="{INK}" stroke-width="5"/>'
       + g("e1b-d", dog(740, 1240, 1.2), 1) + g("e1b-q", text(540, 620, "noch nicht geworfen!", 46, RED, 900), 0))
scene("e1b", t_hund - .4, t_schick - .1, E1b, bg=BG)
tw(f'tl.fromTo("#e1b-d",{{x:300}},{{x:0,duration:.7,ease:"power2.out"}},{t_hund - .3:.3f});'); pop("#e1b-q", t_ball + .2)
tw(f'tl.set("#e1b-d",{{scale:1.35,transformOrigin:"68% 64%"}},{t_hund2 - .1:.3f});')

# S Teilen: Streber-Chat
S_ = (chat_squad(540, 820, g("s-t", f'<rect x="440" y="575" width="200" height="40" rx="20" fill="#2B2B35"/>' + text(540, 603, "Montag 14:05", 22, "#ffffff", 900), 0)
                 + bubble2(355, 650, "Hausaufgaben fertig ✓", False, 26, "s-m0", "Max: ")
                 + bubble2(355, 740, "und, bist du schon fertig?", False, 24, "s-m1", "Max: ")
                 + bubble2(725, 830, "halt die Klappe", True, 26, "s-m2"))
      + g("s-ar", f'<path d="M 800 470 L 900 430" stroke="{YEL}" stroke-width="26" stroke-linecap="round"/><polygon points="935,415 880,400 905,465" fill="{YEL}" stroke="{INK}" stroke-width="4"/>', 1))
scene("s", t_schick - .1, t_e2, S_, bg=BG)
pop("#s-t", t_hausaufgaben - .3); pop("#s-m0", t_hausaufgaben + .3); pop("#s-m1", t_fragt - .1); pop("#s-m2", t_fertig + .3)
tw(f'tl.to("#s-ar",{{x:10,y:-6,duration:.3,yoyo:true,repeat:9,ease:"sine.inOut"}},{t_schick:.3f});')

# D2 Ebene 2
D2 = ice("d2-i", LV[2] - 900, BADGES[:2])
scene("d2", t_e2, t_psych - .1, D2, dark=True)
pop("#d2-i-b2", t_e2 + .1, .8, .2)

# E2a Unerledigtes bleibt im Kopf – Gehirn arbeitet im Hintergrund
E2a = (mini_ice(2) + g("e2a-z", pill("e2a-zp", 540, 380, "Zeigarnik-Effekt", "lila", 48, 1), 0)
       + ground(1240) + sofa_fig("e2a", 540, 1240, .85, "sleep", False)
       + g("e2a-b", brain(540, 600, .8) + f'<rect x="420" y="470" width="240" height="56" rx="12" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' + text(540, 510, "Aufgabe offen", 26, RED, 900), 0)
       + g("e2a-g", gears(770, 560, 1.0), 0) + g("e2a-h", pill("e2a-hp", 540, 790, "arbeitet im Hintergrund", "white", 34, 1), 0))
scene("e2a", t_psych - .1, t_experiment - .2, E2a, bg=BG)
pop("#e2a-z", t_psych); pop("#e2a-b", t_unerledigt - .1, .6, .2); pop("#e2a-g", t_hintergrund - .4, .5, .2); pop("#e2a-h", t_hintergrund)
tw(f'tl.to("#e2a-g .gA",{{rotation:360,transformOrigin:"50% 50%",duration:3,ease:"none"}},{t_hintergrund - .4:.3f});')
tw(f'tl.to("#e2a-g .gB",{{rotation:-360,transformOrigin:"50% 50%",duration:3,ease:"none"}},{t_hintergrund - .4:.3f});')

# E2b Experiment: erst zocken → kreativere Ideen
pad = f'<g transform="translate(300,800)"><rect x="-150" y="-70" width="300" height="140" rx="70" fill="#3A3A44" stroke="{INK}" stroke-width="6"/><path d="M -95 0 h 50 M -70 -25 v 50" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="-15" r="14" fill="{RED}"/><circle cx="100" cy="15" r="14" fill="#7BD88F"/></g>'
bulb = lambda x, y: f'<g transform="translate({x},{y})"><circle cx="0" cy="0" r="60" fill="{YEL}" stroke="{INK}" stroke-width="6"/><rect x="-26" y="52" width="52" height="40" rx="8" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/></g>'
E2b = (mini_ice(2) + pill("e2b-l", 540, 380, "EXPERIMENT", "white", 46, 1)
       + g("e2b-p", pad + text(300, 940, "ein paar Min. zocken", 34, INK, 900), 0)
       + g("e2b-a", text(540, 820, "→", 90, INK, 900), 0)
       + g("e2b-i", bulb(780, 760) + bulb(880, 860) + bulb(700, 900), 0)
       + g("e2b-x", f'<g transform="rotate(-8 780 1060)"><rect x="590" y="1000" width="380" height="110" rx="14" fill="#E3F6E8" stroke="#2E9E55" stroke-width="8"/>' + text(780, 1078, "+28 % kreativer", 50, "#2E9E55", 900) + '</g>', 0)
       + text(540, 1240, "Quelle: Shin, zitiert in Grant 2016", 26, "#7A8090", 800))
scene("e2b", t_experiment - .2, t_teil - .3, E2b, bg=BG)
pop("#e2b-p", t_gezockt - .4, .6, .2); pop("#e2b-a", t_gezockt + .1); pop("#e2b-i", t_kreativer - .2, .4, .2); pop("#e2b-x", t_kreativer + .2, .7, .2)

# G Übergang dunkel
G_ = (g("g-bg", f'<rect width="1080" height="1920" fill="#3A3A44"/>', 0) + ground(1240) + stick("g", 540, 1240, 1.1, "sad", "down"))
scene("g", t_teil - .3, t_dieselbe - .2, G_, bg="#D2CDC6")
tw(f'tl.to("#g-bg",{{opacity:.85,duration:{max(.6, t_dieselbe - t_teil):.2f}}},{t_teil:.3f});')

# ST umgedrehtes U: früh / mittel / letzte Sekunde
curve = '<path d="M 200 1000 Q 540 380 880 1000" stroke="#2E9E55" stroke-width="12" fill="none" stroke-linecap="round"/>'
ST = (mini_ice(2) + pill("st-l", 540, 380, "STUDIE", "white", 46, 1) + text(540, 470, "Kreativität", 40, "#7A8090", 900)
      + f'<line x1="170" y1="1040" x2="910" y2="1040" stroke="{INK}" stroke-width="6"/>' + curve
      + text(230, 1090, "sofort", 30, INK, 900) + text(540, 1090, "etwas später", 30, INK, 900) + text(850, 1090, "letzte Sek.", 30, RED, 900)
      + g("st-top", f'<circle cx="540" cy="690" r="22" fill="#2E9E55" stroke="{INK}" stroke-width="5"/>' + pill("st-tp", 540, 620, "am besten", "white", 32, 1), 0)
      + g("st-low", f'<circle cx="850" cy="950" r="26" fill="{RED}" stroke="{INK}" stroke-width="5"/>', 0)
      + g("st-pk", f'<g transform="rotate(-12 820 820)"><rect x="680" y="770" width="280" height="100" rx="14" fill="{RED_BG}" stroke="{RED}" stroke-width="8"/>' + text(820, 842, "PANIK", 62, RED, 900) + '</g>', 0)
      + g("st-z", f'<rect x="170" y="1110" width="370" height="70" rx="16" fill="#E3F6E8" stroke="#2E9E55" stroke-width="4"/>' + text(355, 1158, "bisschen Druck ✓", 32, "#2E9E55", 900)
          + f'<rect x="560" y="1110" width="350" height="70" rx="16" fill="{RED_BG}" stroke="{RED}" stroke-width="4"/>' + text(735, 1158, "zu viel Druck ✗", 32, RED, 900), 0)
      + text(540, 1240, "Quellen: Shin / Grant 2016 · Yerkes & Dodson 1908", 24, "#7A8090", 800)
      + g("st-y", f'<rect width="1080" height="1920" fill="{BG}"/>' + ground(1240) + stick("sty", 540, 1240, 1.1, "shock", "both") + poke("st-fi")
          + "".join(f'<path d="M {x} {y} q 10 20 0 30 q -10 -10 0 -30" fill="#7FB3E0"/>' for x, y in ((470, 800), (620, 780), (600, 860))), 0))
scene("st", t_dieselbe - .2, t_hey - .3, ST, bg=BG)
tw(f'tl.fromTo("#st path[stroke=\\"#2E9E55\\"]",{{strokeDasharray:1200,strokeDashoffset:1200}},{{strokeDashoffset:0,duration:.9}},{t_dieselbe:.3f});')
pop("#st-top", t_dieselbe + .6); pop("#st-low", t_letzten2 - .1, .4, .2); tw(f'tl.fromTo("#st-pk",{{opacity:0,scale:2,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.2,ease:"power4.in"}},{t_panik - .1:.3f});')
show("#st-y", t_penner - .5); tw(f'tl.fromTo("#st-fi",{{x:400}},{{x:-60,duration:.18}},{t_penner - .4:.3f});')
hide("#st-y", t_ehrlich - .1); pop("#st-z", t_bisschen - .1)

# Q „du arbeitest ja am besten unter Druck“ → „Weißt du …?“
Q = (ground(1240) + stick("qf", 330, 1240, 1.05, "smug", "both") + g("q-t", text(720, 600, "„Ich arbeite am", 44, INK, 900) + text(720, 660, "besten unter Druck“", 44, INK, 900), 0)
     + g("q-b", brain(760, 760, .7) + qmark(760, 760, 120, "#ffffff"), 0))
scene("q", t_hey - .3, t_es - .1, Q, bg="#EAE3D9")
pop("#q-t", t_hey + .2); tw(f'tl.set("#q-t",{{opacity:0}},{t_weisst - .1:.3f});'); pop("#q-b", t_weisst, .5, .2)

# K2 Flüstern
K2 = f'<rect width="1080" height="1920" fill="#E9E3DA"/>' + text(540, 420, "*flüster*", 46, "#9A9088", 800) + lips(540, 820, 1.6)
scene("k2", t_es - .1, t_und_l - .05, K2)

# K3 Spotlight: Gehirn arbeitet, du scrollst
K3 = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + spotlight(420) + sofa_fig("k3", 420, 1240, .85, "smug", True)
      + g("k3-b", brain(820, 520, .6) + gears(820, 700, .7), 1)
      + g("k3-s", f'<g transform="rotate(-12 420 560)"><rect x="210" y="500" width="420" height="120" rx="14" fill="none" stroke="{RED}" stroke-width="10"/>' + text(420, 585, "SCROLLT", 72, RED, 900) + '</g>', 0))
scene("k3", t_und_l - .05, t_wie - .05, K3, dark=True)
tw(f'tl.to("#k3-b .gA",{{rotation:360,transformOrigin:"50% 50%",duration:3,ease:"none"}},{t_und_l:.3f});')
tw(f'tl.fromTo("#k3-s",{{opacity:0,scale:2.2,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.2,ease:"power4.in"}},{t_lappen - .5:.3f});')

# K4 „Wie jetzt gerade: Abgabe morgen früh, du guckst Videos“
feed = "".join(f'<rect x="340" y="{330 + k * 260}" width="400" height="230" rx="20" fill="{c}" stroke="{INK}" stroke-width="4"/>' for k, c in enumerate(("#F1A1A4", "#BFE0F5", "#F4E6A8", "#CDB6EF", "#A9DDB6", "#F1A1A4", "#BFE0F5")))
K4 = (f'<rect width="1080" height="1920" fill="#1B2240"/>' + app_phone(540, 820, 480, 860)
      + f'<clipPath id="k4clip"><rect x="318" y="408" width="444" height="824" rx="42"/></clipPath><g clip-path="url(#k4clip)"><g id="k4-f">{feed}</g></g>'
      + g("k4-j", pill("k4-jp", 540, 240, "JETZT GERADE", "red", 54, 1), 0)
      + g("k4-d", deadline(540, 1110, "08:00", None, 1, .8), 0))
scene("k4", t_wie - .05, t_dunkel - .05, K4, dark=True)
pop("#k4-j", t_wie, .6, .2); pop("#k4-d", t_abgabe - .1, .6, .2)
tw(f'tl.to("#k4-f",{{y:-900,duration:{max(.8, t_dunkel - t_abgabe):.2f},ease:"none"}},{t_abgabe:.3f});')

# I Ebene 3/4
I3 = ice("i3-i", LV[2] - 900, BADGES[:3])
scene("i3", t_dunkel - .05, t_e4, I3, dark=True)
tw(f'tl.to("#i3-i",{{y:{-(LV[3] - 900)},duration:{max(.5, t_e3 - t_dunkel):.2f},ease:"power1.inOut"}},{t_dunkel:.3f});')
pop("#i3-i-b3", t_e3 + .1, .8, .2)
I4 = ice("i4-i", LV[4] - 900, BADGES[2:]) + f'<rect width="1080" height="1920" fill="#000000" opacity=".2"/>'
scene("i4", t_e4, t_unten3 - .8, I4, dark=True)
pop("#i4-i-b4", t_e4 + .1, .8, .2)

# L Teil 2
L = (f'<rect width="1080" height="1920" fill="#020407"/>'
     + g("l-e", f'<ellipse cx="470" cy="820" rx="34" ry="16" fill="#F4C23E"/><ellipse cx="610" cy="820" rx="34" ry="16" fill="#F4C23E"/><ellipse cx="470" cy="820" rx="8" ry="14" fill="#020407"/><ellipse cx="610" cy="820" rx="8" ry="14" fill="#020407"/>', 0)
     + g("l-t2", text(540, 1120, "TEIL 2", 140, RED, 900), 0))
scene("l", t_unten3 - .8, TOTAL, L, dark=True)
tw(f'tl.fromTo("#l-e",{{opacity:0}},{{opacity:1,duration:.8}},{t_unten3 - .6:.3f});')
pop("#l-t2", t_teil2, .5, .25)

# ================= KAMERA / EFFEKTE (Feedback Video 54: Zooms + Effekte) =================
FX = {"hit": [], "whoosh": [], "riser": []}
ORIGIN = {}


def sc_at(t):
    for sid, t0, t1, *_ in SCENES:
        if t0 - 1e-6 <= t < t1:
            return sid
    return SCENES[-1][0]


def punch(t, s=1.15, origin="50% 45%", hold=.6, sid=None, sound=True):
    """Schneller Zoom auf eine Stelle (Punch-in), danach zurück."""
    sid = sid or sc_at(t)
    tw(f'tl.to("#pz-{sid}",{{scale:{s},transformOrigin:"{origin}",duration:.14,ease:"power3.out"}},{t:.3f});')
    if hold:
        tw(f'tl.to("#pz-{sid}",{{scale:1,duration:.4,ease:"power2.inOut"}},{t + hold:.3f});')
    if sound: FX["hit"].append(round(t, 3))


def creep(t0, t1, s=1.25, origin="50% 50%", sid=None):
    """Langsamer Spannungs-Zoom."""
    sid = sid or sc_at(t0)
    tw(f'tl.to("#pz-{sid}",{{scale:{s},transformOrigin:"{origin}",duration:{max(.3, t1 - t0):.2f},ease:"power1.in"}},{t0:.3f});')
    FX["riser"].append((round(t0, 3), round(t1 - t0, 3)))


def shake(t, a=18, sid=None):
    sid = sid or sc_at(t)
    seq = ((-a, a * .5), (a * .9, -a * .6), (-a * .6, a * .4), (a * .35, -a * .2), (0, 0))
    for k, (x, y) in enumerate(seq):
        tw(f'tl.to("#sh-{sid}",{{x:{x:.0f},y:{y:.0f},duration:.05,ease:"none"}},{t + k * .05:.3f});')
    FX["hit"].append(round(t, 3))


def flash(t, col="#ffffff", a=.75):
    tw(f'tl.set("#flash",{{backgroundColor:"{col}"}},{t:.3f});tl.fromTo("#flash",{{opacity:{a}}},{{opacity:0,duration:.28,ease:"power2.out",immediateRender:false}},{t:.3f});')


tw('tl.set("#flash",{opacity:0},0);')
# Grundbewegung: jede Szene leichter Ken-Burns-Push + Zoom-Übergang beim Szenenwechsel
_orig = ("50% 40%", "50% 60%", "40% 50%", "60% 45%")
for k, (sid, t0, t1, *_r) in enumerate(SCENES):
    d = max(.3, min(t1, TOTAL) - t0)
    tw(f'tl.fromTo("#cam-{sid}",{{scale:1}},{{scale:1.07,transformOrigin:"{_orig[k % 4]}",duration:{d:.2f},ease:"none"}},{t0:.3f});')
    if k:
        frm = 1.12 if k % 2 else .93
        tw(f'tl.fromTo("#pz-{sid}",{{scale:{frm},transformOrigin:"50% 50%"}},{{scale:1,duration:.32,ease:"power3.out"}},{t0:.3f});')
        FX["whoosh"].append(round(t0 - .08, 3))

# Hook
punch(t_sekunde - .2, 1.15, "73% 29%", .8, sound=False)
punch(t_bastard - .1, 1.2, "30% 50%", .7, sound=False); shake(t_bastard + .05, 10)
# Glückwunsch
flash(t_glueck - .05); shake(t_glueck, 14)
punch(t_streber0 - .2, 1.15, "70% 50%", .8, sound=False)
flash(t_aber0 - .05, a=.4); punch(t_verk - .2, 1.22, "50% 30%", .8, sound=False); shake(t_verk, 16)
# Eisberg → Augen
creep(t_unten0 - .2, t_aber1 - .1, 1.35, "50% 60%")
creep(t_aber1, t_e1 - .1, 1.2, "50% 35%")
# Ebenen
punch(t_e1 + .1, 1.25, "50% 40%", .9, sound=False)
punch(t_e2 + .1, 1.2, "50% 50%", .9, sound=False)
punch(t_e3 + .1, 1.2, "50% 55%", .9, sound=False)
punch(t_e4 + .1, 1.25, "50% 55%", 0, sound=False)
# Ebene 1
punch(t_geschleppt - .3, 1.12, "50% 30%", .8, sound=False)
flash(t_hund2 - .1); shake(t_hund2 - .05, 16)
# Teilen
punch(t_fragt - .1, 1.15, "40% 40%", 1.0, sound=False)
# Ebene 2
punch(t_unerledigt - .1, 1.15, "50% 30%", .8, sound=False)
punch(t_kreativer + .2, 1.12, "60% 45%", .9, sound=False)
creep(t_teil, t_dieselbe - .25, 1.3, "50% 52%")
# Studie
punch(t_letzten2 - .1, 1.2, "78% 48%", .8, sound=False)
flash(t_panik - .1, "#E04646", .35); shake(t_panik, 16)
punch(t_penner - .5, 1.2, "50% 35%", .8, sound=False); shake(t_penner, 14)
punch(t_zuviel - .1, 1.15, "68% 59%", .8, sound=False)
# Frage → Flüstern → laut
punch(t_weisst, 1.15, "60% 42%", 0, sound=False)
creep(t_es - .1, t_und_l - .1, 1.35, "50% 43%")
flash(t_und_l - .05, "#E04646", .55); shake(t_und_l, 20)
punch(t_lappen - .5, 1.2, "40% 40%", 0, sound=False); shake(t_lappen - .4, 22)
# Jetzt gerade
punch(t_wie, 1.15, "50% 12%", .7, sound=False)
punch(t_abgabe - .1, 1.15, "50% 58%", .9, sound=False)
# Ende
creep(t_unten3 - .6, t_teil2, 1.3, "50% 43%")
flash(t_teil2, "#E04646", .45); shake(t_teil2, 20)
json.dump(FX, open(os.path.join(HERE, "assets/fx.json"), "w"))

# ================= UNTERTITEL =================
REPL = [("Ebene eins", "Ebene 1"), ("Ebene zwei", "Ebene 2"), ("Ebene drei", "Ebene 3"), ("Ebene vier", "Ebene 4"),
        ("jeder Fünfte", "jeder 5."), ("jeder Dritte", "jeder 3."), ("Teil zwei", "Teil 2")]
INSULTS = ("verkackt", "verkackst", "sack", "pisse", "bastard", "penner", "lappen", "ferkel", "gefickt", "vollidiot", "idiot", "opfer", "hurensohn", "wichser", "clown", "ekelhafter", "dreckiger")


def censor_word(t):
    m = re.match(r"^(\W*)(\w+)(\W*)$", t)
    if not m or m.group(2).lower() not in INSULTS:
        return t
    w = m.group(2)
    for i in range(1, len(w)):
        if w[i].lower() in "aeiouäöü":
            w = w[:i] + "*" + w[i + 1:]
            break
    return m.group(1) + w + m.group(3)


SW = [dict(w, t=censor_word(w["t"])) for w in W]   # Format F: Beleidigungen im Untertitel, mit * zensiert (Feedback 07.12.)
sents = []; cur = []
for w in SW:
    cur.append(w)
    if re.search(r"[.?!]$", w["t"]):
        sents.append(cur); cur = []
if cur:
    sents.append(cur)
NOSPLIT = {("heiß,", "lang"), ("ab", "und"), ("und", "zu"), *[(p.split()[k], p.split()[k + 1]) for p, _ in REPL for k in range(len(p.split()) - 1)], ("Teil", "zwei."), ("drei", "Freunde"), ("drei", "Bier"), ("zwanzig", "Meter,"), ("dreihundert", "Meter"), ("Teil", "zwei."), ("Teil", "eins"), ("eine", "Waffe."), ("sechs", "Meter"), ("anderthalb", "Sekunden"), ("zwei", "Kilometer!"), ("drei", "Probetrainings"), ("ein", "Messer"), ("ein", "Messer."), ("null", "Komma"), ("Komma", "fünf"), ("fünf", "Promille."), ("vierzig", "Prozent"), ("sechzig", "Prozent"), ("zwei", "Stunden"), ("siebzehn", "Stunden"), ("bis", "vier."), ("die", "Schule"), ("in", "die")}


def split(ws_):
    def L(a):
        tx = " ".join(x["t"] for x in a)
        for r1, r2 in REPL:
            tx = tx.replace(r1, r2)
        return len(tx)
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
    pass  # Format F: Beleidigungen dürfen im Untertitel stehen
    nxt = blocks[k + 1]["s"] if k + 1 < len(blocks) else TOTAL
    end = nxt if (nxt - b["e"] < 0.8 or k + 1 == len(blocks)) else b["e"] + 0.25
    subs.append(f'<div id="sub{k}" class="clip sub" data-start="{b["s"]:.3f}" data-duration="{end-b["s"]:.3f}" data-track-index="9">{html.escape(b["txt"])}</div>')
# ================= HTML =================
scene_html = []
for sid, t0, t1, inner, dark in SCENES:
    scene_html.append(f'<div id="sc-{sid}" class="clip scene" data-start="{t0:.3f}" data-duration="{max(0.05, min(t1, TOTAL)-t0):.3f}" data-track-index="1">'
                      f'<div class="cam" id="cam-{sid}"><div class="cam" id="pz-{sid}"><div class="cam" id="sh-{sid}"><svg viewBox="-60 -60 1200 2040" width="1200" height="2040" style="margin:-60px 0 0 -60px"><rect x="-60" y="-60" width="1200" height="2040" fill="{BGS[sid]}"/>{inner}</svg></div></div></div></div>')
doc_ = f'''<!doctype html>
<html lang="de" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Letzte-Sekunde-Eisberg</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {BG}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: Nunito, sans-serif; }}
      .scene {{ position: absolute; inset: 0; }}
      .scene {{ overflow: hidden; }}
      .scene svg {{ display: block; }}
      .cam {{ position: absolute; inset: 0; will-change: transform; }}
      #flash {{ position: absolute; inset: 0; z-index: 15; opacity: 0; pointer-events: none; background: #fff; }}
      .sub {{ position: absolute; left: 130px; width: 820px; top: 1330px; text-align: center; z-index: 20; font-family: Nunito, sans-serif;
        font-weight: 900; font-size: 60px; line-height: 1.22; color: #ffffff; text-shadow: 4px 0px 0 #140F0C, -4px 0px 0 #140F0C, 0px 4px 0 #140F0C, 0px -4px 0 #140F0C, 3px 3px 0 #140F0C, -3px 3px 0 #140F0C, 3px -3px 0 #140F0C, -3px -3px 0 #140F0C, 0 6px 10px rgba(0,0,0,.35); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <audio id="vo" class="clip" data-start="0" data-duration="{VO_END:.2f}" data-volume="1" src="assets/voiceover.mp3"></audio>
      <audio id="sfx" class="clip" data-start="0" data-duration="{TOTAL}" data-volume="0.5" src="assets/sfx_bed.wav"></audio>
      {"".join(scene_html)}
      <div id="flash"></div>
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
