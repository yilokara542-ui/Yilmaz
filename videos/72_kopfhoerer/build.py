#!/usr/bin/env python3
"""Video 72 „Kopfhörer-Eisberg“ (Viral-Rezept 11i: Eisberg + echte Fakten + wenige Roasts, Bastard im Hook) – basiert auf 71.

Zeiten aus assets/words.json (wortgenau, inkl. eingefügter Gag-Pausen). Aufruf: python3 build.py
"""
import json, re, html, os, sys, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../branding/strich"))
from strich import *  # noqa
import strich as _st
_st.LW = 19  # Feedback Video 59: dickere Striche bei den Figuren
_stick_orig = _st.stick


def stick(*a, **k):
    return re.sub(r'(<circle cx="0" cy="-418" r="58"[^>]*?)stroke-width="7"', r'\1stroke-width="11"', _stick_orig(*a, **k))



W = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
VO_END = W[-1]["e"]
TOTAL = round(max(VO_END + 0.6, 62.0), 2)   # kurzer Nachlauf, mind. 62 s (Leitfaden 6/10)
T = []
SCENES = []


def tw(c):
    T.append(c)


def ws(prefix, after=0.0):
    for w in W:
        if w["s"] >= after - 1e-6 and re.sub(r"[^\wäöüÄÖÜß]", "", w["t"]).lower().startswith(prefix.lower()):
            return w["s"]
    raise KeyError(prefix)


KEY_POPS = {"#a2-h", "#p3-r", "#k4-bb"}   # nur diese Selektoren bekommen den Pop-Effekt (Leitfaden: Pop nur bei Schlüsselmomenten)


def pop(sel, t, frm=0.8, dur=0.16, key=False):
    if key or sel in KEY_POPS:
        tw(f'tl.fromTo("{sel}",{{opacity:0,scale:{frm},transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:{dur},ease:"back.out(2)"}},{t:.3f});')
    else:
        tw(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:.22,ease:"power1.out"}},{t:.3f});')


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


def sbubble_c(x, y, txt, w=320, size=44, col=INK):
    return (f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="120" rx="40" fill="#ffffff" stroke="{INK}" stroke-width="6"/><path d="M {x - 20} {y + 58} L {x} {y + 110} L {x + 25} {y + 58} Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>' + text(x, y + 16, txt, size, col, 900))


def badhair(x, y, s=1.0, col="#5A3A22", hy=None):
    """Verkackter Haarschnitt (realistischer): Haarkappe, schiefer Pony (links lang, rechts zu kurz),
    abstehende Büschel, Stufe an der Seite. Füße bei (x,y) – oder Kopfmitte direkt über hy."""
    hx = x
    hy = y - 418 * s if hy is None else hy
    P = lambda px, py: f"{hx + px * s:.1f} {hy + py * s:.1f}"
    cap = (f"M {P(-64, 14)} Q {P(-74, -70)} {P(0, -78)} Q {P(72, -74)} {P(64, -2)} "
           f"L {P(54, -30)} L {P(44, -18)} L {P(36, -36)} L {P(24, -22)} L {P(14, -40)} L {P(2, -18)} "
           f"L {P(-10, -34)} L {P(-20, -8)} L {P(-30, -26)} L {P(-40, 2)} L {P(-50, -16)} L {P(-58, 22)} Z")
    o = f'<path d="M {cap[2:]}" fill="{col}" stroke="{INK}" stroke-width="{5 * s:.1f}" stroke-linejoin="round"/>'
    o += "".join(f'<path d="M {P(a, b)} L {P(a + c, b + d)} L {P(a + e, b + 4)} Z" fill="{col}" stroke="{INK}" stroke-width="{4 * s:.1f}" stroke-linejoin="round"/>'
                 for a, b, c, d, e in ((-30, -70, -6, -22, 12), (-6, -76, 4, -24, 16), (18, -72, 14, -18, 18)))
    o += "".join(f'<path d="M {P(a, -60)} q {6 * s:.1f} {18 * s:.1f} {2 * s:.1f} {34 * s:.1f}" stroke="#2E1E12" stroke-width="{2.5 * s:.1f}" fill="none" opacity=".6"/>' for a in (-40, -22, -4, 16, 34))
    o += f'<path d="M {P(56, -26)} L {P(66, -24)} L {P(66, 8)}" stroke="#8A6A50" stroke-width="{6 * s:.1f}" fill="none" stroke-linecap="round" opacity=".8"/>'
    return o


def backhair(cx, cy, r, col="#5A3A22"):
    """Hinterkopf von hinten mit ungleichmäßig geschnittenem Nacken."""
    P = lambda px, py: f"{cx + px * r:.1f} {cy + py * r:.1f}"
    return (f'<path d="M {P(-1.05, .15)} Q {P(-1.12, -1.15)} {P(0, -1.15)} Q {P(1.12, -1.15)} {P(1.05, .1)} L {P(.85, .55)} L {P(.6, .35)} L {P(.35, .7)} L {P(.1, .45)} '
            f'L {P(-.15, .78)} L {P(-.4, .5)} L {P(-.62, .72)} L {P(-.85, .42)} Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            + "".join(f'<path d="M {P(a, -.9)} q {r * .08:.1f} {r * .6:.1f} {r * .02:.1f} {r * 1.2:.1f}" stroke="#2E1E12" stroke-width="3" fill="none" opacity=".5"/>' for a in (-.6, -.3, 0, .3, .6)))


def nicehair(x, y, s=1.0, col="#5A3A22"):
    hx, hy = x, y - 418 * s
    return f'<path d="M {hx - 60 * s} {hy - 5 * s} Q {hx - 55 * s} {hy - 75 * s} {hx} {hy - 72 * s} Q {hx + 62 * s} {hy - 70 * s} {hx + 60 * s} {hy - 5 * s} Q {hx + 20 * s} {hy - 45 * s} {hx - 60 * s} {hy - 5 * s} Z" fill="{col}" stroke="{INK}" stroke-width="{5 * s}"/>'


def beanie(x, y, s=1.0):
    hx, hy = x, y - 418 * s
    return (f'<path d="M {hx - 64 * s} {hy - 5 * s} Q {hx - 60 * s} {hy - 95 * s} {hx} {hy - 95 * s} Q {hx + 60 * s} {hy - 95 * s} {hx + 64 * s} {hy - 5 * s} Z" fill="{RED}" stroke="{INK}" stroke-width="{5 * s}"/>'
            f'<rect x="{hx - 68 * s}" y="{hy - 25 * s}" width="{136 * s}" height="{28 * s}" rx="{10 * s}" fill="#E8E2D8" stroke="{INK}" stroke-width="{5 * s}"/><circle cx="{hx}" cy="{hy - 100 * s}" r="{16 * s}" fill="#E8E2D8" stroke="{INK}" stroke-width="{4 * s}"/>')


def chair(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-20" y="-120" width="40" height="120" fill="#9AA3B5" stroke="{INK}" stroke-width="6"/><rect x="-110" y="-20" width="220" height="20" rx="8" fill="#9AA3B5" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-110" y="-200" width="220" height="80" rx="20" fill="#2B2B35" stroke="{INK}" stroke-width="6"/><rect x="-100" y="-430" width="40" height="240" rx="16" fill="#2B2B35" stroke="{INK}" stroke-width="6"/></g>')


def mirror(x, y, w=300, h=420, inner=""):
    return (f'<rect x="{x - w / 2 - 14}" y="{y - h / 2 - 14}" width="{w + 28}" height="{h + 28}" rx="30" fill="#C9A86A" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="20" fill="#DCEEF7" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M {x - w / 2 + 30} {y - h / 2 + 60} l 60 -40 M {x - w / 2 + 30} {y - h / 2 + 110} l 100 -70" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>' + inner)


def scissors(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M 0 0 L 150 -40 M 0 0 L 150 40" stroke="#9AA3B5" stroke-width="18" stroke-linecap="round"/>'
            f'<circle cx="-40" cy="-30" r="28" fill="none" stroke="{RED}" stroke-width="12"/><circle cx="-40" cy="30" r="28" fill="none" stroke="{RED}" stroke-width="12"/><circle cx="0" cy="0" r="8" fill="{INK}"/></g>')


def steps_card(n):
    """Fortschritt oben links (ersetzt Mini-Eisberg): drei Punkte 1–3."""
    o = f'<rect x="44" y="100" width="210" height="110" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(149, 140, "TIPPS", 26, "#7A8090", 900)
    for k in range(3):
        on = k + 1 <= n
        o += f'<circle cx="{94 + k * 55}" cy="178" r="20" fill="{RED if k + 1 == n else ("#2E9E55" if on else "#E4E0D8")}" stroke="{INK}" stroke-width="4"/>' + text(94 + k * 55, 187, str(k + 1), 22, "#ffffff" if on else "#9AA3B5", 900)
    return o


def photo(x, y, label, face_kind, gid=None):
    inner = (f'<g transform="translate({x},{y})"><rect x="-110" y="-140" width="220" height="280" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="6"/><rect x="-90" y="-120" width="180" height="200" rx="8" fill="#DCEEF7"/>'
             + (f'<circle cx="0" cy="-20" r="55" fill="#ffffff" stroke="{INK}" stroke-width="7"/>' if face_kind != "side" else f'<ellipse cx="0" cy="-20" rx="50" ry="55" fill="#ffffff" stroke="{INK}" stroke-width="7"/><path d="M 48 -25 l 16 10 l -14 6" fill="none" stroke="{INK}" stroke-width="5"/>')
             + (f'<path d="M -55 -35 Q 0 -100 55 -35 Q 0 -60 -55 -35 Z" fill="#5A3A22" stroke="{INK}" stroke-width="5"/>' if face_kind != "back" else f'<path d="M -55 -20 Q -60 -90 0 -80 Q 60 -90 55 -20 Q 0 20 -55 -20 Z" fill="#5A3A22" stroke="{INK}" stroke-width="5"/>')
             + text(0, 120, label, 32, INK, 900) + '</g>')
    return g(gid, inner, 0) if gid else inner


# ---- Feedback 09.12.: Hintergründe nicht leer – Raum-Deko für alle hellen Szenen ----
BGRECT = f'<rect width="1080" height="1920" fill="{BG}"/>'


def plant(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    for ang, ln, col in ((-38, 190, "#4F9D69"), (-14, 240, "#5FB07A"), (12, 225, "#4F9D69"), (36, 180, "#5FB07A"), (-60, 140, "#6FBF88"), (58, 130, "#6FBF88")):
        o += f'<ellipse cx="0" cy="{-ln / 2 - 80}" rx="26" ry="{ln / 2}" fill="{col}" stroke="{INK}" stroke-width="4" transform="rotate({ang} 0 -90)"/>'
    o += f'<path d="M -60 -100 L 60 -100 L 46 0 L -46 0 Z" fill="#C8734B" stroke="{INK}" stroke-width="5"/><rect x="-68" y="-112" width="136" height="22" rx="6" fill="#B5633D" stroke="{INK}" stroke-width="5"/></g>'
    return o


def deco_bg():
    o = "".join(f'<rect x="{x}" y="0" width="44" height="1000" fill="#EAE0D4"/>' for x in range(30, 1080, 130))   # Tapete
    o += "".join(f'<circle cx="{x + 52 + 65}" cy="{y}" r="5" fill="#E2D5C6"/>' for x in range(30, 1000, 130) for y in range(80, 1000, 120))
    o += f'<rect x="0" y="1000" width="1080" height="240" fill="#E4D6C5"/>' + "".join(f'<rect x="{x}" y="1030" width="150" height="180" rx="8" fill="none" stroke="#D3C2AE" stroke-width="4"/>' for x in range(20, 1080, 180))
    o += f'<rect x="-20" y="988" width="1120" height="16" rx="4" fill="#D3C0AA" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="0" y="1240" width="1080" height="700" fill="#DCCBB6"/>' + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#CDB9A2" stroke-width="4"/>' for y in range(1300, 1920, 70))
    o += "".join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 70}" stroke="#CDB9A2" stroke-width="4"/>' for i, y in enumerate(range(1240, 1920, 70)) for x in range(90 + (i % 2) * 140, 1080, 280))
    # Regal oben rechts mit Haar-Kram
    o += f'<rect x="820" y="250" width="220" height="16" rx="6" fill="#B08A5A" stroke="{INK}" stroke-width="4"/>'
    o += (f'<rect x="840" y="170" width="34" height="80" rx="9" fill="#7FB3E0" stroke="{INK}" stroke-width="4"/><rect x="848" y="156" width="18" height="16" fill="#ffffff" stroke="{INK}" stroke-width="3"/>'
          f'<rect x="888" y="190" width="40" height="60" rx="10" fill="#F1A1A4" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M 950 250 L 950 200 Q 975 175 1000 200 L 1000 250 Z" fill="#A9DDB6" stroke="{INK}" stroke-width="4"/>'
          f'<g transform="translate(1012,214) rotate(90)"><rect x="-30" y="-6" width="60" height="12" rx="6" fill="#2B2B35"/></g>')
    # Stehlampe rechts + Pflanze links
    o += (f'<line x1="1030" y1="1240" x2="1030" y2="930" stroke="{INK}" stroke-width="8"/><ellipse cx="1030" cy="1240" rx="40" ry="10" fill="{INK}"/>'
          f'<path d="M 985 930 L 1075 930 L 1055 860 L 1005 860 Z" fill="#F4E6A8" stroke="{INK}" stroke-width="5"/>')
    o += plant(95, 1240, .9)
    return o


def deco_all(inner):
    return inner.replace(BGRECT, BGRECT + deco_bg())


def mini_head(x, y, kind, r=62, col="#5A3A22", mood="smile"):
    o = ""
    if kind == "lang":
        o += f'<path d="M {x - r - 14} {y + r + 34} L {x - r - 14} {y - 6} Q {x} {y - r - 44} {x + r + 14} {y - 6} L {x + r + 14} {y + r + 34} L {x + r - 18} {y + r + 34} L {x + r - 18} {y} L {x - r + 18} {y} L {x - r + 18} {y + r + 34} Z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="7"/>' + face(mood, x, y + 6, INK, r / 58)
    if kind == "kurz":
        o += f'<path d="M {x - r + 2} {y - 14} Q {x} {y - r - 16} {x + r - 2} {y - 14} Q {x} {y - r + 6} {x - r + 2} {y - 14} Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    elif kind == "lang":
        o += f'<path d="M {x - r - 4} {y - 4} Q {x - r} {y - r - 14} {x} {y - r - 10} Q {x + r} {y - r - 14} {x + r + 4} {y - 4} Q {x + 10} {y - r + 6} {x - r - 4} {y - 4} Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    else:  # Locken
        for k in range(9):
            a = math.radians(195 + k * 18.7)
            o += f'<circle cx="{x + (r + 2) * math.cos(a):.1f}" cy="{y + (r + 2) * math.sin(a):.1f}" r="{r * .3:.1f}" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    return o


def facade():
    o = f'<rect x="0" y="0" width="1080" height="1240" fill="#E8D7C5"/>'
    o += "".join(f'<rect x="{x + (i % 2) * 45}" y="{y}" width="86" height="40" rx="3" fill="#D9BFA6" stroke="#C9AA8E" stroke-width="3"/>' for i, y in enumerate(range(0, 440, 48)) for x in range(-40, 1080, 180))
    for wx in (40, 760):   # Schaufenster mit Frisuren-Postern + Markise
        o += (f'<rect x="{wx}" y="610" width="280" height="420" rx="10" fill="#CFE6F2" stroke="{INK}" stroke-width="7"/>'
              f'<path d="M {wx + 30} 640 l 70 -0 M {wx + 30} 665 l 40 0" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
              f'<rect x="{wx + 50}" y="700" width="180" height="230" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
              + mini_head(wx + 140, 790, "lang" if wx < 500 else "locken", 48, "#5A3A22", "smug") + text(wx + 140, 905, "NEU", 30, RED, 900)
              + "".join(f'<path d="M {wx - 20 + k * 64} 540 L {wx + 44 + k * 64} 540 L {wx + 44 + k * 64} 600 Q {wx + 12 + k * 64} 625 {wx - 20 + k * 64} 600 Z" fill="{RED if k % 2 == 0 else "#ffffff"}" stroke="{INK}" stroke-width="4"/>' for k in range(5))
              + f'<rect x="{wx - 30}" y="1030" width="340" height="24" fill="#BFA38A" stroke="{INK}" stroke-width="4"/>')
    o += "".join(f'<rect x="346" y="{620 + k * 40}" width="22" height="20" fill="{RED if k % 2 else "#ffffff"}"/>' for k in range(7)) + f'<rect x="346" y="620" width="22" height="280" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="357" cy="608" r="14" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
    o += f'<rect x="0" y="1240" width="1080" height="700" fill="#C9C6C2"/>' + "".join(f'<line x1="{x}" y1="1240" x2="{x - 60}" y2="1400" stroke="#B5B1AC" stroke-width="4"/>' for x in range(60, 1140, 160)) + f'<rect x="0" y="1400" width="1080" height="20" fill="#A9A49E"/>'
    return o


# ================= BAUSTEINE (72) =================
def stamp(gid, x, y, txt, size=64, rot=-12, op=0):
    w = len(txt) * size * .66 + 60
    return g(gid, f'<g transform="rotate({rot} {x} {y})"><rect x="{x - w / 2:.0f}" y="{y - size * .9:.0f}" width="{w:.0f}" height="{size * 1.6:.0f}" rx="14" fill="none" stroke="{RED}" stroke-width="10"/>' + text(x, y + size * .3, txt, size, RED, 900) + '</g>', op)


_st.ARMS["reachL"] = ((-250, -330), (-130, -320), (36, -262), (56, -170))   # linke Hand weit zur Seite (Hand auf Schulter)
_st.ARMS["mouth"] = ((-30, -380), (-70, -300), (70, -300), (30, -380))      # beide Hände vor dem Mund
NAVY = "#1B2236"; GREYBG = "#6F6E72"; DESK_Y = 1240


def sbox(x, y, lines, size=36, tail="down", w=None, gid=None, op=1):
    """Sprechblase mit 1–2 Zeilen."""
    w = w or max(len(l) for l in lines) * size * .56 + 60
    h = len(lines) * size * 1.25 + 34
    o = f'<rect x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
    if tail == "down":
        o += f'<path d="M {x - 16} {y + h / 2 - 3:.0f} L {x + 4} {y + h / 2 + 46:.0f} L {x + 22} {y + h / 2 - 3:.0f} Z" fill="#ffffff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><rect x="{x - 14}" y="{y + h / 2 - 10:.0f}" width="34" height="10" fill="#ffffff"/>'
    o += "".join(text(x, y - h / 2 + 17 + size * (k + .95) * 1.18, l, size, INK, 900) for k, l in enumerate(lines))
    return g(gid, o, op) if gid else o


def heft(x, y, s=1.0, lines=True, red=False, gid=None, op=1):
    o = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-150" width="220" height="300" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
         f'<rect x="-110" y="-150" width="26" height="300" fill="#5BA8F5" stroke="{INK}" stroke-width="5"/>'
         + ("".join(f'<path d="M -66 {-110 + k * 34} q 40 -8 80 0 t 70 0" stroke="#3A3A44" stroke-width="5" fill="none"/>' for k in range(8)) if lines else "")
         + ("".join(f'<line x1="-66" y1="{-98 + k * 68}" x2="84" y2="{-98 + k * 68}" stroke="{RED}" stroke-width="5"/>' for k in range(4)) if red else "") + '</g>')
    return g(gid, o, op) if gid else o


def chalk(lines, y=330):
    return board(540, y, 760, 300) + "".join(text(540, y - 60 + k * 90, t, 62 if k == 0 else 54, "#EDEDE2", 800) for k, t in enumerate(lines))


def classroom(pfx, du_mood="smile", fr_mood="smug", lines=("HAUSAUFGABEN", "S. 47 · Nr. 1–5"), du_x=330, fr_x=750, fr_pose="down", moods=()):
    """Klassenzimmer: Tafel oben, du (links) + Kumpel (rechts) hinter einem Pult."""
    return (chalk(lines) + ground(DESK_Y)
            + stick(f"{pfx}d", du_x, DESK_Y, 1.0, du_mood, "down", moods=moods)
            + stick(f"{pfx}f", fr_x, DESK_Y, 1.0, fr_mood, fr_pose, moods=moods)
            + desk(540, DESK_Y + 60, 900)
            + g(f"{pfx}-tg", text(du_x, DESK_Y - 10, "du", 36, "#F3E3CC", 900) + text(fr_x, DESK_Y - 10, "dein Kumpel", 36, "#F3E3CC", 900), 1))


def teacher(fid, x, y, s=1.0, mood="smile", moods=()):
    tie = f'<circle cx="0" cy="-488" r="30" fill="#8B5A2B" stroke="{INK}" stroke-width="5"/><path d="M -58 -430 Q -60 -480 0 -478 Q 60 -480 58 -430" stroke="#8B5A2B" stroke-width="14" fill="none"/>'
    glasses = f'<g><circle cx="-20" cy="-426" r="17" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="20" cy="-426" r="17" fill="none" stroke="{INK}" stroke-width="5"/><line x1="-3" y1="-426" x2="3" y2="-426" stroke="{INK}" stroke-width="5"/></g>'
    return stick(fid, x, y, s, mood, "down", moods=moods, extra=tie + glasses) + text(x, y - 418 * s - 110, "Lehrerin", 34, "#9A9088", 900)


def lockers():
    return "".join(f'<rect x="{60 + k * 200}" y="560" width="180" height="680" fill="#D9D2C5" stroke="{INK}" stroke-width="5"/>'
                   + "".join(f'<line x1="{90 + k * 200}" y1="{600 + j * 16}" x2="{150 + k * 200}" y2="{600 + j * 16}" stroke="#A89F90" stroke-width="5"/>' for j in range(3))
                   + f'<rect x="{200 + k * 200}" y="880" width="14" height="50" rx="6" fill="#A89F90"/>' for k in range(5))


def klassenbuch(x, y, gid=None, op=1):
    o = (f'<g transform="translate({x},{y}) rotate(-6)"><rect x="-200" y="-140" width="400" height="280" rx="14" fill="#8C2F39" stroke="{INK}" stroke-width="8"/>'
         f'<rect x="-170" y="-110" width="340" height="220" rx="8" fill="#F7F1E6"/>' + text(0, -60, "KLASSENBUCH", 40, INK, 900)
         + f'<line x1="-140" y1="0" x2="140" y2="0" stroke="#BDB4A6" stroke-width="4"/><line x1="-140" y1="50" x2="140" y2="50" stroke="#BDB4A6" stroke-width="4"/>'
         + text(0, 40, "keine Hausaufgaben ✗", 30, RED, 900) + '</g>')
    return g(gid, o, op) if gid else o


def hs_toggle(x, y, on=True, gid=None, op=1, s=1.0):
    """iOS-artiger Schalter mit Label „Hotspot“."""
    col = "#22C55E" if on else "#9AA3B5"
    o = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-34" width="120" height="68" rx="34" fill="{col}" stroke="{INK}" stroke-width="5"/>'
         f'<circle cx="{26 if on else -26}" cy="0" r="27" fill="#ffffff" stroke="{INK}" stroke-width="4"/></g>')
    return g(gid, o, op) if gid else o


def battery(x, y, pct=3, s=1.0, gid=None, op=1):
    col = RED if pct < 20 else "#22C55E"
    o = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-36" width="150" height="72" rx="12" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="70" y="-14" width="14" height="28" rx="4" fill="{INK}"/><rect x="-72" y="-28" width="{max(8, 134 * pct / 100):.0f}" height="56" rx="6" fill="{col}"/>'
         + text(0, 92, f"{pct} %", 50, col, 900) + '</g>')
    return g(gid, o, op) if gid else o


def my_phone(x, y, inner="", s=1.0, hot=False, gid=None, op=1):
    """Großes Handy (dein Handy). inner wird im Koordinatensystem des Bildschirms gezeichnet (0,0 = Mitte)."""
    glow = (f'<ellipse cx="0" cy="0" rx="260" ry="400" fill="#F97316" opacity=".25"/>' if hot else "")
    o = (f'<g transform="translate({x},{y}) scale({s})">{glow}<rect x="-190" y="-340" width="380" height="680" rx="54" fill="#1F2937" stroke="{INK}" stroke-width="8"/>'
         f'<rect x="-170" y="-318" width="340" height="636" rx="40" fill="#F8FAFC"/><rect x="-50" y="-312" width="100" height="22" rx="11" fill="#1F2937"/>{inner}</g>')
    return g(gid, o, op) if gid else o


def data_bar(x, y, w=520, gid_fill=None, label="Datenvolumen"):
    return (text(x - w / 2, y - 30, label, 40, INK, 900, "start")
            + f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="70" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
            + g(gid_fill, f'<rect x="{x - w / 2 + 8}" y="{y + 8}" width="{w - 16}" height="54" rx="14" fill="#22C55E"/>', 1))


def busstop(x=860, y=1240):
    return (f'<rect x="{x - 8}" y="{y - 560}" width="16" height="560" fill="#9AA3B5" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{x}" cy="{y - 600}" r="62" fill="#F4C23E" stroke="{INK}" stroke-width="6"/>' + text(x, y - 578, "H", 66, "#166534", 900)
            + f'<rect x="{x - 90}" y="{y - 500}" width="180" height="110" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<line x1="{x - 70}" y1="{y - 470 + k * 26}" x2="{x + 70}" y2="{y - 470 + k * 26}" stroke="#9AA3B5" stroke-width="6"/>' for k in range(3)))


def street(pfx, du_mood="smile", fr_mood="smug", du_x=300, fr_x=620, moods=(), stop=True):
    """Straße/Bushaltestelle: du (links) + Kumpel (rechts), beide mit Handy."""
    return ((busstop() if stop else "") + ground(1240)
            + stick(f"{pfx}d", du_x, 1240, 1.0, du_mood, "hold", moods=moods)
            + phone(*hand_pos(du_x, 1240, 1.0, "hold"), 64, 112, "#BFE3F5")
            + stick(f"{pfx}f", fr_x, 1240, 1.0, fr_mood, "hold", moods=moods)
            + phone(*hand_pos(fr_x, 1240, 1.0, "hold"), 64, 112, "#BFE3F5")
            + text(du_x, 1240 - 418 - 90, "du", 34, "#9A9088", 900) + text(fr_x, 1240 - 418 - 90, "dein Kumpel", 34, "#9A9088", 900))


def house_wifi(x, y, gid=None, op=1):
    o = (f'<g transform="translate({x},{y})"><polygon points="-150,-60 0,-190 150,-60" fill="#E3454C" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="-120" y="-60" width="240" height="200" fill="#F7F1E6" stroke="{INK}" stroke-width="7"/><rect x="-30" y="40" width="60" height="100" fill="#C89A5E" stroke="{INK}" stroke-width="5"/>'
         + wifi(0, -230, .55, 3, "#38BDF8") + text(0, 10, "WLAN", 40, "#0284C7", 900) + '</g>')
    return g(gid, o, op) if gid else o


def dumbbell(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-70" y="-10" width="140" height="20" rx="8" fill="#9AA3B5" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-110" y="-38" width="40" height="76" rx="10" fill="#1F2937" stroke="{INK}" stroke-width="4"/><rect x="70" y="-38" width="40" height="76" rx="10" fill="#1F2937" stroke="{INK}" stroke-width="4"/></g>')


def gym_bg():
    """Realistisches Gym innen: dunkle Wand, LED-Streifen, Spiegelwand, Squat-Rack mit Scheiben, Kurzhantel-Ablage, Laufband, Gummiboden mit Fugen."""
    o = (f'<rect x="-60" y="-60" width="1200" height="1400" fill="#2B2F3A"/><rect x="-60" y="300" width="1200" height="12" fill="#38BDF8"/>'
         + text(540, 250, "FITNESS 24/7", 64, "#ffffff", 900)
         + f'<rect x="40" y="380" width="1000" height="560" fill="#3B4252" stroke="#1F2430" stroke-width="6"/>' + "".join(f'<line x1="{40 + k * 250}" y1="380" x2="{40 + k * 250}" y2="940" stroke="#1F2430" stroke-width="5"/>' for k in range(1, 4))
         + f'<path d="M 80 420 l 80 -30 M 330 420 l 120 -40" stroke="#5B6477" stroke-width="8" stroke-linecap="round"/>'
         + f'<rect x="-60" y="1240" width="1200" height="800" fill="#30343F"/>' + "".join(f'<line x1="{-60 + k * 180}" y1="1240" x2="{-60 + k * 180}" y2="1960" stroke="#262A33" stroke-width="4"/>' for k in range(8))
         # Squat-Rack rechts hinten
         + f'<rect x="830" y="640" width="22" height="600" fill="#111827"/><rect x="990" y="640" width="22" height="600" fill="#111827"/><rect x="820" y="630" width="200" height="18" fill="#111827"/>'
         + f'<rect x="770" y="830" width="300" height="14" rx="6" fill="#D1D5DB" stroke="{INK}" stroke-width="3"/>'
         + "".join(f'<rect x="{cx}" y="790" width="22" height="94" rx="4" fill="{c}" stroke="{INK}" stroke-width="3"/>' for cx, c in ((790, "#E3454C"), (814, "#1F2937"), (1026, "#1F2937"), (1050, "#E3454C")))
         # Kurzhantel-Ablage links
         + f'<rect x="60" y="1130" width="360" height="18" rx="6" fill="#9AA3B5" stroke="{INK}" stroke-width="4"/><rect x="80" y="1148" width="16" height="92" fill="#6B7280"/><rect x="384" y="1148" width="16" height="92" fill="#6B7280"/>'
         + "".join(dumbbell(105 + k * 82, 1110, .32) for k in range(4)))
    return o


def bench(x, y):
    """Hantelbank mit Langhantel (Seitenansicht)."""
    return (f'<rect x="{x - 200}" y="{y - 110}" width="400" height="34" rx="12" fill="#1F2937" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - 150}" y="{y - 76}" width="20" height="76" fill="#9AA3B5"/><rect x="{x + 130}" y="{y - 76}" width="20" height="76" fill="#9AA3B5"/>'
            f'<rect x="{x - 190}" y="{y - 330}" width="18" height="220" fill="#9AA3B5" stroke="{INK}" stroke-width="3"/><rect x="{x - 300}" y="{y - 345}" width="360" height="16" rx="6" fill="#D1D5DB" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x - 330}" y="{y - 395}" width="40" height="116" rx="8" fill="#E3454C" stroke="{INK}" stroke-width="4"/><rect x="{x + 50}" y="{y - 395}" width="40" height="116" rx="8" fill="#E3454C" stroke="{INK}" stroke-width="4"/>')


def contract_card(x, y, lines, gid=None, op=1, w=600, h=330, title="MITGLIEDSVERTRAG"):
    o = (f'<g transform="translate({x},{y}) rotate(-3)"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
         + text(0, -h / 2 + 60, title, 40, INK, 900) + f'<line x1="{-w / 2 + 40}" y1="{-h / 2 + 86}" x2="{w / 2 - 40}" y2="{-h / 2 + 86}" stroke="#BDB4A6" stroke-width="4"/>'
         + "".join(text(0, -h / 2 + 140 + k * 56, t, 34, c, 800) for k, (t, c) in enumerate(lines)) + '</g>')
    return g(gid, o, op) if gid else o


def idle(sels, t0, t1, amp=5, per=.8):
    """Leichtes Atmen/Wippen, endet wieder auf y=0."""
    n = max(1, int((t1 - t0) / per))
    tw(f'tl.to("{sels}",{{y:-{amp},duration:{per / 2:.2f},yoyo:true,repeat:{2 * n - 1},ease:"sine.inOut"}},{t0:.3f});')


def bench_press(pfx, x, y, up=True):
    """Du liegst auf der Hantelbank (Seitenansicht), Langhantel über der Brust: up = Arme gestreckt."""
    hy = y - 132
    by = y - 360 if up else y - 230
    elx, ely = (x - 60, (hy + by) / 2) if up else (x - 140, hy - 50)
    o = (f'<path d="M {x + 60} {hy} L {x + 170} {hy - 70} L {x + 200} {y} M {x + 60} {hy} L {x + 150} {hy - 60} L {x + 230} {y}" stroke="{INK}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<line x1="{x - 140}" y1="{hy}" x2="{x + 60}" y2="{hy}" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>'
         f'<circle cx="{x - 200}" cy="{hy - 8}" r="58" fill="#ffffff" stroke="{INK}" stroke-width="11"/>' + face("sad", x - 200, hy - 8, INK, 1)
         + f'<path d="M {x - 110} {hy} L {elx} {ely} L {x - 30} {by}" stroke="{INK}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         + f'<circle cx="{x - 30}" cy="{by}" r="66" fill="#E3454C" stroke="{INK}" stroke-width="6"/><circle cx="{x - 30}" cy="{by}" r="38" fill="#1F2937"/><circle cx="{x - 30}" cy="{by}" r="12" fill="#D1D5DB"/>')
    return g(pfx, o, 1 if up else 0)


def pushup(pfx, x, y, up=True):
    """Liegestütz (Seitenansicht): up = Arme gestreckt, sonst unten mit gebeugten Armen."""
    sh = (x + 150, y - 160) if up else (x + 150, y - 75)
    o = (f'<line x1="{x - 220}" y1="{y - 20}" x2="{sh[0]}" y2="{sh[1]}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
         f'<circle cx="{sh[0] + 70}" cy="{sh[1] - 40}" r="56" fill="#ffffff" stroke="{INK}" stroke-width="11"/>' + face("shock", sh[0] + 70, sh[1] - 40, INK, .95)
         + (f'<line x1="{sh[0] - 20}" y1="{sh[1] + 6}" x2="{sh[0] - 20}" y2="{y}" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>' if up else
            f'<path d="M {sh[0] - 20} {sh[1] + 6} L {sh[0] - 90} {y - 50} L {sh[0] - 20} {y}" stroke="{INK}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
         + f'<line x1="{x - 220}" y1="{y - 20}" x2="{x - 240}" y2="{y}" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>')
    return g(pfx, o, 1 if up else 0)


MOODS = ("laugh", "neutral", "smug", "shock", "sad", "smile")
TIE = f'<path d="M -12 -350 L 12 -350 L 8 -250 L 0 -232 L -8 -250 Z" fill="#1D4ED8" stroke="{INK}" stroke-width="4"/>'


def face_to(fid, old, new, t):
    tw(f'tl.set("#{fid}-f-{old}",{{opacity:0}},{t:.3f}); tl.set("#{fid}-f-{new}",{{opacity:1}},{t:.3f});')


def klasse(pfx, du_mood="neutral", fr_mood="neutral", board=("DEUTSCH", "")):
    """Klassenzimmer: Tafel, Lehrerin links, du + Kumpel am Pult."""
    return (chalk(board) + ground(DESK_Y)
            + teacher(f"{pfx}l", 150, DESK_Y, .85, "sad", moods=MOODS)
            + stick(f"{pfx}d", 470, DESK_Y, .9, du_mood, "down", moods=MOODS) + stick(f"{pfx}f", 830, DESK_Y, .9, fr_mood, "down", moods=MOODS)
            + desk(650, DESK_Y + 60, 700)
            + text(470, DESK_Y - 10, "du", 34, "#F3E3CC", 900) + text(830, DESK_Y - 10, "dein Kumpel", 34, "#F3E3CC", 900))


def tears(gid, x, y):
    return g(gid, "".join(f'<path id="{gid}-{k}" d="M {x + dx} {y} q 9 18 0 28 q -9 -10 0 -28 Z" fill="#7FB3E0" stroke="{INK}" stroke-width="3"/>' for k, dx in enumerate((-38, 38))), 0)


def money_rain(gid, n=14):
    import random as _r
    _r.seed(7)
    return g(gid, "".join(f'<g id="{gid}-{k}"><rect x="{_r.randint(40, 980)}" y="{_r.randint(-400, -60)}" width="90" height="46" rx="6" fill="#22C55E" stroke="{INK}" stroke-width="3" transform="rotate({_r.randint(-30, 30)})"/></g>' for k in range(n)), 0)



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


def headphones(x, y, s=1.0, col="#111827"):
    """Over-Ear-Kopfhörer über dem Kopf (Kopfmitte x,y)."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -78 10 Q -82 -95 0 -100 Q 82 -95 78 10" stroke="{col}" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<rect x="-100" y="-20" width="40" height="78" rx="16" fill="{col}" stroke="{INK}" stroke-width="4"/><rect x="60" y="-20" width="40" height="78" rx="16" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="-80" cy="19" r="10" fill="#38BDF8"/><circle cx="80" cy="19" r="10" fill="#38BDF8"/></g>')


def earbuds(hx, hy, s, px, py):
    """Weiße Kabel-Kopfhörer (In-Ear): Stöpsel in beiden Ohren, Kabel als Y zum Handy (Feedback Video 72)."""
    r = 58 * s; jx, jy = hx, hy + r + 90 * s
    o = ""
    for sd in (-1, 1):
        bx = hx + sd * (r + 2)
        o += (f'<path d="M {bx} {hy + 30 * s} Q {bx + sd * 6} {hy + r + 40 * s} {jx} {jy}" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
              f'<path d="M {bx} {hy + 30 * s} Q {bx + sd * 6} {hy + r + 40 * s} {jx} {jy}" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o += (f'<path d="M {jx} {jy} Q {jx + 20} {py + 120} {px} {py + 72}" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
          f'<path d="M {jx} {jy} Q {jx + 20} {py + 120} {px} {py + 72}" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round"/>'
          f'<circle cx="{jx}" cy="{jy}" r="7" fill="#ffffff" stroke="{INK}" stroke-width="3"/>')
    for sd in (-1, 1):
        bx = hx + sd * (r + 2)
        o += (f'<rect x="{bx - 7}" y="{hy}" width="14" height="{34 * s}" rx="7" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
              f'<ellipse cx="{bx}" cy="{hy - 2}" rx="{17 * s}" ry="{15 * s}" fill="#ffffff" stroke="{INK}" stroke-width="5"/>')
    return o


def bud_icon(x, y, s=1.0):
    """Kleines Symbol: zwei weiße Stöpsel mit Kabel."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -24 6 Q -20 40 0 52 Q 20 40 24 6 M 0 52 L 0 80" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M -24 6 Q -20 40 0 52 Q 20 40 24 6 M 0 52 L 0 80" stroke="#ffffff" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-24" cy="-4" rx="17" ry="15" fill="#ffffff" stroke="{INK}" stroke-width="5"/><ellipse cx="24" cy="-4" rx="17" ry="15" fill="#ffffff" stroke="{INK}" stroke-width="5"/></g>')


def waves(gid, x, y, n=3, col="#38BDF8", side=1):
    return g(gid, "".join(f'<path id="{gid}-{k}" d="M {x + side * (30 + k * 40)} {y - 40 - k * 25} Q {x + side * (60 + k * 45)} {y} {x + side * (30 + k * 40)} {y + 40 + k * 25}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>' for k in range(n)), 1)


def vol_bar(x, y, frac, gid_fill, w=520, label="🔊"):
    return (text(x - w / 2 - 50, y + 24, label, 50, INK, 900)
            + f'<rect x="{x - w / 2}" y="{y - 10}" width="{w}" height="40" rx="20" fill="#E5E7EB" stroke="{INK}" stroke-width="5"/>'
            + g(gid_fill, f'<rect x="{x - w / 2 + 5}" y="{y - 5}" width="{(w - 10) * frac}" height="30" rx="15" fill="{RED}"/>', 1))


def db_meter(x, y, frac, col, val, gid=None, op=1, pct=""):
    """Senkrechter Dezibel-Messer mit Skala, Füllstand frac (0..1)."""
    h = 560
    o = (f'<rect x="{x - 60}" y="{y - h}" width="120" height="{h}" rx="30" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
         + "".join(f'<rect x="{x - 48}" y="{y - 14 - (k + 1) * 52}" width="96" height="44" rx="10" fill="{c if k < round(frac * 10) else "#EEF0F3"}"/>'
                   for k, c in enumerate(("#22C55E", "#22C55E", "#22C55E", "#84CC16", "#EAB308", "#EAB308", "#F97316", "#F97316", RED, RED)))
         + text(x, y + 70, val, 52, col, 900) + (text(x, y + 120, f"≈ {pct}", 42, INK, 900) + text(x, y + 152, "Lautstärke", 24, "#7A8090", 800) if pct else ""))
    return g(gid, o, op) if gid else o


def cells(gid, x0, y, n=11, bent=0, dead=False, faces=False, op=1):
    """Haarzellen wie ein Rasen: Stiel + Härchen-Büschel; bent = Neigung in Grad, dead = grau umgeknickt."""
    o = ""
    for k in range(n):
        cx = x0 + k * 74
        col = "#9AA3B5" if dead else "#F9A8D4"
        rot = (70 if k % 2 else -65) if dead else bent
        o += (f'<g id="{gid}-{k}" transform="rotate({rot} {cx} {y})"><rect x="{cx - 18}" y="{y - 170}" width="36" height="170" rx="18" fill="{col}" stroke="{INK}" stroke-width="5"/>'
              + "".join(f'<line x1="{cx + d}" y1="{y - 168}" x2="{cx + d * 1.6}" y2="{y - 215}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for d in (-12, 0, 12))
              + (face("shock", cx, y - 110, INK, .42) if faces else "") + '</g>')
    return g(gid, o, op)


def oldman(fid, x, y, s=1.0):
    hair = f'<path d="M -50 -455 Q -20 -490 0 -470 Q 25 -495 52 -452" stroke="#D1D5DB" stroke-width="16" fill="none" stroke-linecap="round"/>'
    cane = f'<path d="M 104 -258 L 120 0 M 104 -258 Q 104 -290 80 -290" stroke="#8B5A2B" stroke-width="12" fill="none" stroke-linecap="round"/>'
    return stick(fid, x, y, s, "smug", "hold", moods=("laugh",), extra=hair + cane)


# ================= CUES =================
t_musik = ws("Musik"); t_voller = ws("voller"); t_denkst = ws("denkst"); t_nein = ws("Nein"); t_bastard1 = ws("Bastard"); t_sterben = ws("sterben")
t_eisberg = ws("Kopfhörer", t_sterben); t_oben = ws("Oben"); t_ganz = ws("Ganz", t_oben); t_rueck = ws("rückgängig"); t_schick = ws("Schick")
t_e1 = ws("Ebene"); t_gespraech = ws("Gespräch"); t_easy = ws("Easy")
t_e2 = ws("Ebene", t_easy); t_strasse = ws("Straße"); t_who = ws("WHO"); t_aber = ws("Aber", t_who); t_halb = ws("halbieren")
t_e3 = ws("Ebene", t_halb); t_nur = ws("Nur", t_e3); t_hohe = ws("Hohe"); t_bug = ws("Bug")
t_e4 = ws("Ebene", t_bug); t_volle = ws("Volle", t_e4); t_zwanzig = ws("zwanzig", t_e4); t_konto = ws("Wochenkonto"); t_club = ws("Club")
t_ohr = ws("In", t_club); t_haar = ws("Haarzellen"); t_rasen = ws("Rasen"); t_trampelt = ws("trampelt"); t_fiepen = ws("Fiepen"); t_hilfe = ws("Hilfe")
t_unten = ws("Und", t_hilfe); t_nie = ws("nie", t_unten); t_weg = ws("Was", t_nie); t_forscher = ws("Laut", t_weg); t_milliarde = ws("Milliarde")
t_also = ws("Und", t_milliarde); t_shout = ws("Also", t_also); t_faust = ws("Faustregel"); t_prozent = ws("Prozent", t_faust); t_minuten = ws("Minuten", t_prozent)
t_achtzig = ws("achtzig", t_faust); t_bastard2 = ws("Bastard", t_faust); t_end = t_faust
SHIFT_Y = 100   # Feedback Video 72: ganzes Bild tiefer (TikTok-Oberfläche oben verdeckt sonst Inhalt)
KEY_POPS.update({"#h-st", "#u4-0", "#b-st", "#k4-bb", "#m-n", "#e-rg"})

# ================= SZENEN =================
_hx, _hy = 540, 1240 - 418 * 1.3
# H Hook: Musik voll aufgedreht – Kopf wippt, Wellen pulsieren, Regler auf MAX – „Nein, du B*stard.“ – „Die sterben leise.“
H = (ground(1240) + g("h-fig", stick("hf", 540, 1240, 1.3, "laugh", "hold", moods=("shock",)) + phone(*hand_pos(540, 1240, 1.3, "hold"), 80, 140, "#1F2937") + earbuds(_hx, _hy, 1.3, *hand_pos(540, 1240, 1.3, "hold")), 1)
     + waves("h-wl", _hx - 110, _hy, 3, "#38BDF8", -1) + waves("h-wr", _hx + 110, _hy, 3, "#38BDF8", 1)
     + g("h-nt", "".join(text(200 + k * 170, 380 + (k % 2) * 60, "♪" if k % 2 else "♫", 80, LILA, 900) for k in range(5)), 1)
     + g("h-vol", vol_bar(560, 180, 1.0, "h-vf", 560) + text(560, 150, "MAX", 40, RED, 900), 1)
     + sbox(560, 400, ["Meine Ohren gewöhnen", "sich dran 😎"], 32, gid="h-th", op=0)
     + stamp("h-st", 540, 420, "NEIN", 110, -10).replace('fill="none"', 'fill="#ffffff"', 1) + poke("h-fi")
     + g("h-rip", f'<g transform="translate(830,760)"><path d="M -60 60 L -60 -30 Q -60 -80 0 -80 Q 60 -80 60 -30 L 60 60 Z" fill="#9AA3B5" stroke="{INK}" stroke-width="6"/>' + text(0, -10, "RIP", 40, INK, 900) + text(0, 35, "Ohr", 28, INK, 900) + '</g>', 0))
scene("h", 0, t_eisberg - .1, H, bg=BG)
tw(f'tl.fromTo("#h-vf",{{scaleX:.3,transformOrigin:"0% 50%"}},{{scaleX:1,duration:.6,ease:"power2.out"}},{t_voller - .2:.3f});')
tw(f'tl.to("#h-fig",{{rotation:4,transformOrigin:"50% 100%",duration:.25,yoyo:true,repeat:{int((t_nein - .3) / .25)},ease:"sine.inOut"}},0);')
for sd in ("l", "r"):
    tw(f'tl.fromTo("#h-w{sd}",{{scale:.7,opacity:.4,transformOrigin:"50% 50%"}},{{scale:1.15,opacity:1,duration:.3,yoyo:true,repeat:{int(t_nein / .3)}}},0);')
tw(f'tl.to("#h-nt",{{y:-30,duration:.5,yoyo:true,repeat:{int(t_nein / .5)},ease:"sine.inOut"}},0);')
pop("#h-th", t_denkst - .1); hide("#h-th", t_nein - .1); hide("#h-nt", t_nein - .1); hide("#h-wl", t_nein - .1); hide("#h-wr", t_nein - .1)
pop("#h-st", t_nein - .1); tw(f'tl.fromTo("#h-fi",{{x:400}},{{x:-150,duration:.3}},{t_bastard1 - .3:.3f});'); face_to("hf", "laugh", "shock", t_nein)
tw(f'tl.to("#h-fi",{{x:400,duration:.3}},{t_bastard1 + .7:.3f});'); hide("#h-st", t_sterben - .4); pop("#h-rip", t_sterben - .2)

# ================= HOOK-VARIANTEN (Feedback Video 72: „erstes Bild gefällt mir nicht – andere Beispiele“) =================
def big_ear(x, y, s=1.0, gid=None):
    o = (f'<g transform="translate({x},{y}) scale({s})">'
         f'<path d="M -70 -200 C 80 -260 200 -130 160 10 C 135 95 75 115 62 175 C 52 232 -15 250 -50 205 L -70 -200 Z" fill="{SKIN}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
         f'<path d="M -20 -140 C 70 -175 125 -95 100 -10 C 85 40 40 55 32 100" stroke="#D9A983" stroke-width="12" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="0" cy="20" rx="26" ry="34" fill="#7A4A3A"/></g>')
    return g(gid, o, 1) if gid else o


def ear_cells(gid, cx, cy, r=170):
    """Kreis-Ausschnitt „im Ohr“: Haarzellen-Rasen, die nacheinander leise umfallen."""
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="8"/><rect x="{cx - r + 30}" y="{cy + 40}" width="{2 * r - 60}" height="30" rx="12" fill="#FBCFE8" stroke="{INK}" stroke-width="4"/>'
    for k in range(6):
        x = cx - 110 + k * 44
        o += (f'<g id="{gid}-c{k}"><rect x="{x - 11}" y="{cy - 60}" width="22" height="104" rx="11" fill="#F9A8D4" stroke="{INK}" stroke-width="4"/>'
              + "".join(f'<line x1="{x + d}" y1="{cy - 58}" x2="{x + d * 1.6}" y2="{cy - 86}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for d in (-7, 0, 7)) + '</g>')
    return g(gid, o + text(cx, cy + 128, "im Ohr", 30, INK, 900), 0)


def fall_cells(gid, cx, cy, t0, t1):
    pop(f"#{gid}", t0 - .3)
    for k in range(6):
        x = cx - 110 + k * 44
        tw(f'tl.to("#{gid}-c{k}",{{rotation:{80 if k % 2 else -80},svgOrigin:"{x} {cy + 44}",duration:.35,ease:"bounce.out"}},{t0 + k * (t1 - t0) / 6:.3f});')
        tw(f'tl.to("#{gid}-c{k} rect",{{fill:"#9AA3B5",duration:.3}},{t0 + k * (t1 - t0) / 6:.3f});')


def vol_counter(gid, x, y, steps, times):
    """Lautstärke-Anzeige wie am Handy: Regler + Prozentzahl, springt hoch."""
    o = (f'<rect x="{x - 280}" y="{y - 60}" width="560" height="120" rx="60" fill="#1F2937" stroke="{INK}" stroke-width="6"/>'
         + text(x - 220, y + 18, "♪", 52, "#ffffff", 900)
         + f'<rect x="{x - 170}" y="{y - 12}" width="260" height="24" rx="12" fill="#4B5563"/>'
         + g(f"{gid}-f", f'<rect x="{x - 170}" y="{y - 12}" width="260" height="24" rx="12" fill="#ffffff"/>', 1)
         + "".join(g(f"{gid}-p{k}", text(x + 180, y + 16, f"{p} %", 40, RED if p >= 90 else "#ffffff", 900), 1 if k == 0 else 0) for k, p in enumerate(steps)))
    for k in range(1, len(steps)):
        hide(f"#{gid}-p{k - 1}", times[k]); show(f"#{gid}-p{k}", times[k])
    tw(f'tl.set("#{gid}-f",{{scaleX:{steps[0] / 100},transformOrigin:"0% 50%"}},0);')
    for k in range(1, len(steps)):
        tw(f'tl.to("#{gid}-f",{{scaleX:{steps[k] / 100},transformOrigin:"0% 50%",duration:.25}},{times[k]:.3f});')
    return g(gid, o, 1)


import os as _os
HOOK = _os.environ.get("HOOK", "CB")   # Feedback Video 72: kurz C (ohne Akku), sobald es ums Ohr geht B
if HOOK:
    T[:] = [c for c in T if '"#h-' not in c and '"#hf' not in c]
    SCENES[:] = [sc for sc in SCENES if sc[0] != "h"]
    _vt = [0, t_musik, t_voller, t_voller + .7]
    _nein_common = stamp("hx-st", 540, 470, "NEIN", 110, -10).replace('fill="none"', 'fill="#ffffff"', 1) + poke("hx-fi")

if HOOK == "A":   # U-Bahn: Sound läuft aus den Stöpseln, alle gucken – Prozent klettert auf 100
    _s = 1.2; _hx2, _hy2 = 540, 1240 - 418 * _s; _px, _py = hand_pos(540, 1240, _s, "hold")
    HA = (f'<rect x="0" y="0" width="1080" height="1300" fill="#DCE3EA"/><rect x="40" y="420" width="1000" height="260" rx="30" fill="#1E293B" stroke="{INK}" stroke-width="6"/>'
          + g("ha-li", "".join(f'<rect x="{x}" y="{470 + (k % 3) * 70}" width="160" height="10" rx="5" fill="#FDE68A" opacity=".7"/>' for k, x in enumerate(range(-200, 1400, 230))), 1)
          + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1240" stroke="#EAB308" stroke-width="16"/>' for x in (290, 790))
          + f'<rect x="0" y="1060" width="1080" height="70" fill="#64748B"/>' + ground(1240)
          + stick("ha-l", 150, 1240, .95, "smile", "down", moods=("shock",)) + stick("ha-r", 930, 1240, .95, "smile", "down", moods=("shock",))
          + g("ha-fig", stick("ha-d", 540, 1240, _s, "laugh", "hold", moods=("shock",)) + phone(_px, _py, 80, 140, "#1F2937") + earbuds(_hx2, _hy2, _s, _px, _py), 1)
          + g("ha-nt", "".join(text(_hx2 + sd * (110 + k * 70), _hy2 - 20 - k * 50, "♪" if k % 2 else "♫", 64, RED, 900) for sd in (-1, 1) for k in range(3)), 1)
          + vol_counter("ha-v", 540, 220, (40, 70, 90, 100), _vt)
          + sbox(540, 400, ["Meine Ohren gewöhnen sich dran"], 32, gid="ha-th", op=0)
          + _nein_common + ear_cells("ha-ec", 800, 560))
    scene("h", 0, t_eisberg - .1, HA, bg="#DCE3EA")
    tw(f'tl.to("#ha-li",{{x:-460,duration:{t_eisberg:.2f},ease:"none"}},0);')
    tw(f'tl.to("#ha-fig",{{rotation:3,transformOrigin:"50% 100%",duration:.25,yoyo:true,repeat:{int((t_nein - .3) / .25)},ease:"sine.inOut"}},0);')
    tw(f'tl.fromTo("#ha-nt",{{opacity:.2,y:20}},{{opacity:1,y:-20,duration:.5,repeat:{int(t_nein / .5)},ease:"none"}},0);')
    face_to("ha-l", "smile", "shock", t_voller + .3); face_to("ha-r", "smile", "shock", t_voller + .6)
    pop("#ha-th", t_denkst - .1); hide("#ha-th", t_nein - .1); hide("#ha-nt", t_nein - .1)
    pop("#hx-st", t_nein - .1); tw(f'tl.fromTo("#hx-fi",{{x:400}},{{x:-150,duration:.3}},{t_bastard1 - .3:.3f});'); tw(f'tl.to("#hx-fi",{{x:400,duration:.3}},{t_bastard1 + .7:.3f});')
    face_to("ha-d", "laugh", "shock", t_nein); hide("#hx-st", t_sterben - .9)
    fall_cells("ha-ec", 800, 560, t_sterben - .4, t_eisberg - .5)

if HOOK == "B":   # Ohr-Nahaufnahme: Stöpsel im Ohr, Schall prallt rein, Prozent klettert – Haarzellen fallen leise um
    HB = (big_ear(470, 820, 2.1, "hb-ear") + g("hb-grey", big_ear(470, 820, 2.1).replace(f'fill="{SKIN}"', 'fill="#B8BCC6"'), 0)
          + f'<g id="hb-bud"><path d="M 470 862 Q 560 1100 820 1150" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M 470 862 Q 560 1100 820 1150" stroke="#ffffff" stroke-width="6" fill="none" stroke-linecap="round"/>'
          f'<rect x="452" y="840" width="36" height="80" rx="18" fill="#ffffff" stroke="{INK}" stroke-width="6"/><ellipse cx="470" cy="855" rx="44" ry="40" fill="#ffffff" stroke="{INK}" stroke-width="7"/></g>'
          + g("hb-w", "".join(f'<path d="M {700 + k * 70} {760 - k * 40} Q {650 + k * 70} 860 {700 + k * 70} {960 + k * 40}" stroke="{RED}" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3)), 1)
          + phone(880, 1110, 150, 260, "#1F2937")
          + vol_counter("hb-v", 540, 200, (40, 70, 90, 100), _vt)
          + sbox(540, 400, ["Meine Ohren gewöhnen sich dran"], 32, gid="hb-th", op=0)
          + _nein_common + ear_cells("hb-ec", 790, 600))
    scene("h", 0, t_eisberg - .1, HB, bg=BG)
    tw(f'tl.fromTo("#hb-w",{{x:120,opacity:.3}},{{x:-60,opacity:1,duration:.4,repeat:{int(t_nein / .4)},ease:"power1.in"}},0);')
    tw(f'tl.to("#hb-ear",{{scale:1.03,transformOrigin:"40% 50%",duration:.2,yoyo:true,repeat:{int(t_nein / .2)},ease:"sine.inOut"}},0);')
    pop("#hb-th", t_denkst - .1); hide("#hb-th", t_nein - .1); hide("#hb-w", t_nein - .1)
    pop("#hx-st", t_nein - .1); tw(f'tl.fromTo("#hx-fi",{{x:400}},{{x:-150,duration:.3}},{t_bastard1 - .3:.3f});'); tw(f'tl.to("#hx-fi",{{x:400,duration:.3}},{t_bastard1 + .7:.3f});')
    hide("#hx-st", t_sterben - .9)
    tw(f'tl.to("#hb-grey",{{opacity:1,duration:{max(.5, t_eisberg - t_sterben):.2f}}},{t_sterben - .3:.3f});')
    fall_cells("hb-ec", 790, 600, t_sterben - .4, t_eisberg - .5)

if HOOK == "C":   # Gehör-Akku: du läufst mit Stöpseln durch die Stadt, Prozent klettert – Akku läuft leise leer
    _s = 1.15; _hy3 = 1240 - 418 * _s
    def _walker():
        px, py = hand_pos(0, 1240, _s, "hold")
        return stick("hc-d", 0, 1240, _s, "laugh", "hold", moods=("shock",)) + phone(px, py, 80, 140, "#1F2937") + earbuds(0, _hy3, _s, px, py)
    HC = (f'<rect x="0" y="700" width="1080" height="540" fill="#E5DED5"/>'
          + "".join(f'<rect x="{x}" y="{700 - h}" width="170" height="{h}" fill="#CBD5E1" stroke="{INK}" stroke-width="5"/>' for x, h in ((20, 260), (230, 380), (440, 200), (650, 330), (860, 250)))
          + ground(1240) + g("hc-fig", _walker(), 1)
          + vol_counter("hc-v", 540, 180, (40, 70, 90, 100), _vt)
          + f'<g transform="translate(540,410)"><rect x="-200" y="-70" width="380" height="140" rx="22" fill="#ffffff" stroke="{INK}" stroke-width="8"/><rect x="180" y="-30" width="26" height="60" rx="6" fill="{INK}"/>'
          + g("hc-bf", f'<rect x="-188" y="-58" width="356" height="116" rx="14" fill="#22C55E"/>', 1) + '</g>' + text(540, 535, "GEHÖR-AKKU", 40, INK, 900)
          + g("hc-pc", "".join(g(f"hc-q{k}", text(540, 428, f"{p} %", 54, INK, 900), 1 if k == 0 else 0) for k, p in enumerate((100, 60, 20, 3))), 1)
          + sbox(540, 640, ["Meine Ohren gewöhnen sich dran"], 32, gid="hc-th", op=0)
          + stamp("hx-st", 760, 640, "NEIN", 90, -10).replace('fill="none"', 'fill="#ffffff"', 1) + poke("hx-fi"))
    scene("h", 0, t_eisberg - .1, HC, bg=BG)
    tw(f'tl.fromTo("#hc-fig",{{x:140}},{{x:540,duration:{t_nein - .2:.2f},ease:"none"}},0);')
    tw(f'tl.to("#hc-d-b",{{y:-10,duration:.2,yoyo:true,repeat:{int((t_nein - .2) / .2)},ease:"sine.inOut"}},0);')
    pop("#hc-th", t_denkst - .1); hide("#hc-th", t_nein - .1)
    pop("#hx-st", t_nein - .1); tw(f'tl.fromTo("#hx-fi",{{x:400}},{{x:-150,duration:.3}},{t_bastard1 - .3:.3f});'); tw(f'tl.to("#hx-fi",{{x:400,duration:.3}},{t_bastard1 + .7:.3f});')
    face_to("hc-d", "laugh", "shock", t_nein); hide("#hx-st", t_sterben - .9)
    _ts = (t_bastard1 + .8, t_sterben - .2, t_sterben + .5)
    for k, (tt, fr) in enumerate(zip(_ts, (.6, .2, .03))):
        tw(f'tl.to("#hc-bf",{{scaleX:{fr},transformOrigin:"0% 50%",duration:.4}},{tt:.3f});')
        hide(f"#hc-q{k}", tt); show(f"#hc-q{k + 1}", tt)
    tw(f'tl.to("#hc-bf rect",{{fill:"{RED}",duration:.3}},{_ts[1]:.3f});')



if HOOK == "CB":   # Start: du läufst mit Stöpseln durch die Stadt (C, ohne Akku) → ab „deine Ohren“ Ohr-Nahaufnahme (B)
    t_deine = ws("deine")
    _s = 1.3; _hy3 = 1240 - 418 * _s
    _px, _py = hand_pos(0, 1240, _s, "hold")
    HC = (f'<rect x="0" y="700" width="1080" height="540" fill="#E5DED5"/>'
          + "".join(f'<rect x="{x}" y="{700 - h}" width="170" height="{h}" fill="#CBD5E1" stroke="{INK}" stroke-width="5"/>' for x, h in ((20, 260), (230, 380), (440, 200), (650, 330), (860, 250)))
          + ground(1240)
          + g("hc-fig", stick("hc-d", 0, 1240, _s, "laugh", "hold") + phone(_px, _py, 80, 140, "#1F2937") + earbuds(0, _hy3, _s, _px, _py), 1)
          + g("hc-nt", "".join(text(sd * (120 + k * 70), _hy3 - 30 - k * 50, "♪" if k % 2 else "♫", 64, RED, 900) for sd in (-1, 1) for k in range(3)), 1)
          + vol_counter("hc-v", 540, 200, (40, 70, 90, 100), _vt))
    scene("h", 0, t_deine - .05, HC, bg=BG)
    tw(f'tl.fromTo("#hc-fig",{{x:180}},{{x:600,duration:{t_deine:.2f},ease:"none"}},0);')
    tw(f'tl.fromTo("#hc-nt",{{x:180,opacity:.3}},{{x:600,opacity:1,duration:{t_deine:.2f},ease:"none"}},0);')
    tw(f'tl.to("#hc-d-b",{{y:-12,duration:.2,yoyo:true,repeat:{int(t_deine / .2)},ease:"sine.inOut"}},0);')
    HB = (big_ear(470, 820, 2.1, "hb-ear") + g("hb-grey", big_ear(470, 820, 2.1).replace(f'fill="{SKIN}"', 'fill="#B8BCC6"'), 0)
          + f'<g id="hb-bud"><path d="M 470 862 Q 560 1100 820 1150" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M 470 862 Q 560 1100 820 1150" stroke="#ffffff" stroke-width="6" fill="none" stroke-linecap="round"/>'
          f'<rect x="452" y="840" width="36" height="80" rx="18" fill="#ffffff" stroke="{INK}" stroke-width="6"/><ellipse cx="470" cy="855" rx="44" ry="40" fill="#ffffff" stroke="{INK}" stroke-width="7"/></g>'
          + g("hb-w", "".join(f'<path d="M {700 + k * 70} {760 - k * 40} Q {650 + k * 70} 860 {700 + k * 70} {960 + k * 40}" stroke="{RED}" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3)), 1)
          + phone(880, 1110, 150, 260, "#1F2937")
          + vol_counter("hb-v", 540, 200, (100,), [0])
          + sbox(540, 400, ["Meine Ohren gewöhnen sich dran"], 32, gid="hb-th", op=0)
          + _nein_common + ear_cells("hb-ec", 790, 600))
    scene("h2", t_deine - .05, t_eisberg - .1, HB, bg=BG)
    tw(f'tl.fromTo("#hb-w",{{x:120,opacity:.3}},{{x:-60,opacity:1,duration:.4,repeat:{int((t_nein - t_deine) / .4) + 1},ease:"power1.in"}},{t_deine:.3f});')
    tw(f'tl.to("#hb-ear",{{scale:1.03,transformOrigin:"40% 50%",duration:.2,yoyo:true,repeat:{int((t_nein - t_deine) / .2)},ease:"sine.inOut"}},{t_deine:.3f});')
    pop("#hb-th", t_deine + .1); hide("#hb-th", t_nein - .1); hide("#hb-w", t_nein - .1)
    pop("#hx-st", t_nein - .1); tw(f'tl.fromTo("#hx-fi",{{x:400}},{{x:-150,duration:.3}},{t_bastard1 - .3:.3f});'); tw(f'tl.to("#hx-fi",{{x:400,duration:.3}},{t_bastard1 + .7:.3f});')
    hide("#hx-st", t_sterben - .9)
    tw(f'tl.to("#hb-grey",{{opacity:1,duration:{max(.5, t_eisberg - t_sterben):.2f}}},{t_sterben - .3:.3f});')
    fall_cells("hb-ec", 790, 600, t_sterben - .4, t_eisberg - .5)

# T Eisberg-Titel: Kamera fährt runter – „ganz unten … nie wieder rückgängig“
TT = ice("t-i", 0, ()) + g("t-tt", text(540, 170, "KOPFHÖRER-EISBERG", 72, INK, 900), 1) + g("t-h", pill("t-hp", 780, 440, "oben harmlos", "white", 34, 1), 0) + g("t-u", f'<rect width="1080" height="1920" fill="#050B14" opacity=".55"/>' + text(540, 1000, "🔒 nie wieder", 60, "#ffffff", 900) + text(540, 1080, "rückgängig", 60, RED, 900), 0)
scene("t", t_eisberg - .1, t_schick - .1, TT, bg="#050B14")
pop("#t-h", t_oben - .1); hide("#t-tt", t_ganz); hide("#t-h", t_ganz + .4); tw(f'tl.to("#t-i",{{y:-1900,duration:{max(.8, t_rueck - t_ganz):.2f},ease:"power2.inOut"}},{t_ganz - .1:.3f});'); pop("#t-u", t_rueck - .2)

# S Teilen (kurz)
S_ = big_phone(540, 860, 520, 760, "Gruppe", sbox(560, 700, ["der mit den", "Dauer-Kopfhörern"], 32)) + text(540, 1300, "", 10, INK, 900)
scene("s", t_schick - .1, t_e1 - .1, S_, bg=BG)

def level(pfx, k, val, t0, t1, badges):
    I = g(f"{pfx}-w", ice(f"{pfx}-i", LV[k] - 900, badges), 1)
    scene(f"{pfx}i", t0 - .1, t0 + 1.1, I, bg="#050B14")
    tw(f'tl.fromTo("#{pfx}-w",{{y:420}},{{y:0,duration:.8,ease:"power2.out"}},{t0 - .1:.3f});')
    pop(f"#{pfx}-i-b{k}", t0 + .3)
    return t0 + 1.1

_b = [(1, "60 dB · ≈ 25 %"), (2, "80 dB · ≈ 60 %"), (3, "90 dB · ≈ 80 %"), (4, "100 dB · ≈ 100 %")]
# E1 60 dB – normales Gespräch – den ganzen Tag
_s1 = level("e1", 1, "60 dB", t_e1, t_e2, _b[:1])
E1 = (mini_ice(1) + db_meter(870, 1050, .3, "#16A34A", "60 dB", pct="25 %") + ground(1240)
      + stick("e1a", 280, 1240, .9, "smile", "down") + stick("e1b", 560, 1240, .9, "laugh", "down")
      + sbox(280, 600, ["bla bla 💬"], 34) + sbox(560, 520, ["haha 😄"], 34)
      + text(600, 330, "% = ca., je nach Handy & Kopfhörer", 28, "#7A8090", 800) + g("e1-ok", pill("e1-okp", 600, 240, "✅ den ganzen Tag", "white", 40, 1), 0))
scene("e1", _s1, t_e2 - .1, E1, bg=BG)
pop("#e1-ok", t_easy - .1)

# E2 80 dB – volle Straße – WHO 40 Std./Woche – +3 dB = halbe Zeit
_s2 = level("e2", 2, "80 dB", t_e2, t_e3, _b[:2])
_bars = [(40, "80 dB"), (20, "83 dB"), (10, "86 dB"), (5, "89 dB")]
E2 = (mini_ice(2) + db_meter(870, 1100, .6, "#CA8A04", "80 dB", pct="60 %")
      + f'<rect x="60" y="760" width="700" height="260" fill="#6B7280"/><rect x="60" y="880" width="700" height="12" fill="#ffffff" opacity=".8"/>'
      + "".join(f'<g transform="translate({140 + k * 230},{850 + (k % 2) * 90})"><rect x="-90" y="-40" width="180" height="70" rx="20" fill="{c}" stroke="{INK}" stroke-width="5"/><circle cx="-50" cy="34" r="20" fill="{INK}"/><circle cx="50" cy="34" r="20" fill="{INK}"/></g>' for k, c in enumerate(("#E3454C", "#38BDF8", "#F4C23E")))
      + g("e2-who", pill("e2-wp", 600, 240, "WHO: max. 40 Std. / Woche", "white", 38, 1), 0)
      + g("e2-h", f'<rect width="1080" height="1920" fill="{BG}"/>' + mini_ice(2) + text(540, 300, "+3 dB = halbe Zeit ⏳", 56, RED, 900)
          + "".join(g(f"e2-r{k}", text(140, 520 + k * 150, db, 40, INK, 900, "start") + f'<rect x="330" y="{470 + k * 150}" width="{h * 12}" height="70" rx="14" fill="{["#22C55E", "#84CC16", "#EAB308", "#F97316"][k]}" stroke="{INK}" stroke-width="4"/>'
                      + text(350 + h * 12, 520 + k * 150, f"{h} Std.", 40, INK, 900, "start"), 0) for k, (h, db) in enumerate(_bars)), 0))
scene("e2", _s2, t_e3 - .1, E2, bg=BG)
tw(f'tl.to("#e2 g g",{{x:60,duration:1.2,ease:"none"}},{_s2:.3f});') if False else None
pop("#e2-who", t_who - .1); show("#e2-h", t_aber - .1)
for k in range(4):
    tw(f'tl.fromTo("#e2-r{k}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.25}},{t_aber + .1 + k * max(.25, (t_e3 - t_aber - .4) / 4):.3f});')

# E3 90 dB – nur 4 Std./Woche – Handy-Warnung „Hohe Lautstärke“ – kein Bug, du Hohlbirne
_s3 = level("e3", 3, "90 dB", t_e3, t_e4, _b[:3])
E3 = (mini_ice(3) + db_meter(870, 1100, .8, "#EA580C", "90 dB", pct="80 %")
      + g("e3-4", pill("e3-4p", 600, 240, "⏱ nur 4 Std. / Woche", "red", 44, 1), 0)
      + my_phone(400, 860, text(0, -230, "♪ Musik", 32, INK, 900)
                 + g("e3-wn", f'<rect x="-155" y="-160" width="310" height="230" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' + text(0, -110, "⚠️", 50, INK, 900)
                     + text(0, -50, "Hohe Lautstärke", 30, INK, 900) + text(0, -10, "kann dein Gehör", 22, "#7A8090", 800) + text(0, 18, "schädigen", 22, "#7A8090", 800)
                     + f'<rect x="-120" y="34" width="240" height="26" rx="13" fill="#E5E7EB"/>' + text(0, 54, "OK", 22, "#2563EB", 900), 0), .95)
      + g("e3-bg", text(400, 1330, "", 10, INK, 900) + stamp("e3-st", 720, 520, "KEIN BUG!", 60, -10).replace('fill="none"', 'fill="#ffffff"', 1).replace('opacity="0"', 'opacity="1"'), 0))
scene("e3", _s3, t_e4 - .1, E3, bg=BG)
pop("#e3-4", t_nur - .1); tw(f'tl.fromTo("#e3-wn",{{opacity:0,scale:.6,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{t_hohe - .3:.3f});'); pop("#e3-bg", t_bug - .1)

# E4 100 dB – volle Lautstärke – Wochenkonto nach 20 Min leer – Club 110 dB
_s4 = level("e4", 4, "100 dB", t_e4, t_ohr, _b)
E4 = (mini_ice(4) + db_meter(870, 1100, 1.0, RED, "100 dB", pct="100 %")
      + g("u4-0", pill("u4-0p", 600, 240, "⏱ 20 Min. – Wochenkonto leer", "red", 36, 1), 0)
      + text(400, 560, "WOCHENKONTO", 44, INK, 900) + f'<rect x="120" y="600" width="560" height="140" rx="30" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
      + g("e4-f", f'<rect x="132" y="612" width="536" height="116" rx="22" fill="#22C55E"/>', 1)
      + g("e4-c", f'<rect x="-60" y="-300" width="1200" height="2400" fill="#120A24"/>' + "".join(f'<rect x="{x}" y="0" width="70" height="1300" fill="{c}" opacity=".18" transform="rotate({r} {x + 35} 0)"/>' for x, c, r in ((200, "#F472B6", 18), (500, "#38BDF8", -12), (800, "#A855F7", 8)))
          + "".join(f'<g transform="translate({x},1080)"><rect x="-110" y="-320" width="220" height="320" rx="20" fill="#111827" stroke="#ffffff" stroke-width="5"/><circle cx="0" cy="-210" r="60" fill="#1F2937" stroke="#9AA3B5" stroke-width="6"/><circle cx="0" cy="-70" r="40" fill="#1F2937" stroke="#9AA3B5" stroke-width="6"/></g>' for x in (170, 910))
          + "".join(stick(f"cl{k}", 380 + k * 160, 1240, .7, "laugh", "up", white=True) for k in range(3))
          + pill("e4-cp", 540, 300, "CLUB: oft 110 dB 🔊", "red", 46, 1), 0))
scene("e4", _s4, t_ohr - .1, E4, bg=BG)
pop("#u4-0", t_zwanzig - .1); tw(f'tl.to("#e4-f",{{scaleX:.02,transformOrigin:"0% 50%",duration:{max(.8, t_konto - t_zwanzig + .4):.2f},ease:"power1.in"}},{t_zwanzig:.3f});')
tw(f'tl.to("#e4-f rect",{{fill:"{RED}",duration:.3}},{t_konto:.3f});')
show("#e4-c", t_club - .2)
for k in range(3):
    tw(f'tl.to("#cl{k}",{{y:-30,duration:.18,yoyo:true,repeat:7,ease:"sine.inOut"}},{t_club + k * .06:.3f});')

# M Mechanismus: Haarzellen wie Rasen – Sound trampelt – Fiepen = Rasen schreit um Hilfe
M = (text(540, 260, "IM OHR: HAARZELLEN", 56, INK, 900) + f'<rect x="40" y="1080" width="1000" height="60" rx="20" fill="#FBCFE8" stroke="{INK}" stroke-width="5"/>'
     + cells("m-c", 170, 1090, 11) + g("m-r", pill("m-rp", 540, 420, "🌱 wie ein Rasen", "white", 44, 1), 0)
     + g("m-b", f'<g transform="translate(540,640)"><path d="M -150 -60 L -40 -60 L 60 -140 L 60 140 L -40 60 L -150 60 Z" fill="#1F2937" stroke="{INK}" stroke-width="6"/>' + text(30, 20, "🔊", 0, INK, 900) + '</g>'
         + "".join(f'<path d="M {660 + k * 50} {560 - k * 20} Q {700 + k * 55} 640 {660 + k * 50} {720 + k * 20}" stroke="{RED}" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3)), 0)
     + g("m-n", text(540, 680, "FIIIIIIEP", 100, RED, 900), 0)
     + g("m-h", "".join(text(170 + k * 148, 800, "HILFE!", 34, RED, 900) for k in range(0, 6)), 0))
scene("m", t_ohr - .1, t_unten - .1, M, bg=BG)
pop("#m-r", t_rasen - .2); pop("#m-b", t_trampelt - .4)
for k in range(11):
    tw(f'tl.to("#m-c-{k}",{{rotation:{-38 if k % 2 else 34},svgOrigin:"{170 + k * 74} 1090",duration:.18,ease:"power2.out"}},{t_trampelt + k * .03:.3f});')
    tw(f'tl.to("#m-c-{k}",{{rotation:{-12 if k % 2 else 10},svgOrigin:"{170 + k * 74} 1090",duration:.4}},{t_fiepen:.3f});')
hide("#m-b", t_fiepen - .1); pop("#m-n", t_fiepen); tw(f'tl.to("#m-n",{{x:8,duration:.04,yoyo:true,repeat:25}},{t_fiepen + .1:.3f});')
pop("#m-h", t_hilfe - .3)

# B ganz unten im Eisberg: Haarzellen wachsen nie nach – was weg ist, bleibt weg
B = (g("b-w", ice("b-i", LV[4] + 140, ()), 1) + f'<rect width="1080" height="1920" fill="#050B14" opacity=".3"/>' + g("b-gu", text(540, 300, "☠ GANZ UNTEN", 64, "#ffffff", 900), 0)
     + cells("b-c", 170, 1150, 11, 0, True, op=0) + g("b-t", text(540, 700, "wachsen NIE nach", 70, "#ffffff", 900), 0)
     + stamp("b-st", 540, 480, "WEG = WEG", 90, -8).replace('fill="none"', 'fill="#ffffff"', 1))
scene("b", t_unten - .1, t_forscher - .1, B, bg="#050B14")
tw(f'tl.fromTo("#b-w",{{y:500}},{{y:0,duration:.9,ease:"power2.out"}},{t_unten - .1:.3f});'); pop("#b-gu", t_unten + .4); show("#b-c", t_unten + 1.2)
tw(f'tl.fromTo("#b-c",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4}},{t_unten + 1.2:.3f});'); pop("#b-t", t_nie - .1); pop("#b-st", t_weg - .1)

# W Weltweit: > 1 Milliarde junge Leute hören gefährlich laut
W_ = (f'<circle cx="540" cy="760" r="300" fill="#38BDF8" stroke="{INK}" stroke-width="8"/>'
      + f'<path d="M 360 620 Q 420 560 500 600 Q 540 680 470 720 Q 420 780 380 720 Z M 600 560 Q 700 540 760 620 Q 780 720 700 760 Q 640 700 600 640 Z M 520 840 Q 600 820 640 900 Q 600 980 540 960 Z" fill="#22C55E" stroke="{INK}" stroke-width="5"/>'
      + "".join(bud_icon(540 + 340 * __import__("math").cos(a), 740 + 340 * __import__("math").sin(a), .9) for a in [k * .785 for k in range(8)])
      + g("w-n", text(540, 1205, "> 1 MILLIARDE", 90, RED, 900) + text(540, 1268, "junge Leute (12–34 J.)", 38, INK, 800), 0))
scene("w", t_forscher - .1, t_also - .1, W_, bg=BG)
tw(f'tl.fromTo("#w",{{rotation:0}},{{rotation:0}},0);') if False else None
pop("#w-n", t_milliarde - .2)

# LP Flüstern
LP = text(540, 260, "*flüster*", 40, "#9A9088", 800) + f'<g id="lp-m">{lips(540, 760, 1.6)}</g>'
scene("lp", t_also - .1, t_shout - .05, LP, bg="#EDE3D6")
tw(f'tl.to("#lp-m",{{scaleY:.7,transformOrigin:"50% 50%",duration:.12,yoyo:true,repeat:{max(1, int((t_shout - t_also) / .24) * 2 - 1)},ease:"sine.inOut"}},{t_also:.3f});')

# K4 Schrei: „Also mach endlich leiser!“
_K = 1.45; _kx, _ky = 540, 1240 - 418 * _K
K4 = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + spotlight(540) + ground(1240) + stick("k4", 540, 1240, _K, "shock", "down")
      + g("k4-red", f'<circle cx="{_kx}" cy="{_ky}" r="{58 * _K}" fill="#F07C7C"/>' + face("shock", _kx, _ky, INK, _K), 0)
      + g("k4-sw", "".join(f'<path d="M {dx} {dy} q 10 20 0 32 q -10 -12 0 -32 Z" fill="#7FB3E0" stroke="{INK}" stroke-width="3"/>' for dx, dy in ((_kx - 110, _ky - 50), (_kx + 100, _ky - 70), (_kx + 120, _ky + 5))), 0)
      + g("k4-bb", sbubble_c(540, 300, "LEISER!", 380, 52), 0) + poke("k4-fi"))
scene("k4", t_shout - .05, t_faust - .1, K4, dark=True)
pop("#k4-bb", t_shout + .1, .6, .2); tw(f'tl.fromTo("#k4-red",{{opacity:0}},{{opacity:1,duration:.3}},{t_shout:.3f});')
pop("#k4-sw", t_shout + .2); tw(f'tl.fromTo("#k4-fi",{{x:400}},{{x:-60,duration:.3}},{t_shout + .3:.3f});')

# E Faustregel 60/60 + Callback: mit 80 hörst du noch, wie dich jemand B*stard nennt
E_ = (text(540, 230, "FAUSTREGEL 60/60", 70, INK, 900)
      + g("e-v", vol_bar(560, 420, .6, "e-vf", 560) + text(560, 390, "60 %", 40, "#16A34A", 900), 0)
      + g("e-t", clock(540, 650, 110, 1, 0) + text(540, 810, "max. 60 Min. am Stück", 40, INK, 900), 0)
      + g("e-old", f'<rect width="1080" height="1920" fill="{BG}"/>' + ground(1240) + oldman("eo", 380, 1240, 1.0) + stick("ek", 760, 1240, .95, "smug", "down")
          + pill("e-80", 380, 300, "mit 80", "lila", 44, 1) + sbox(760, 520, ["B*stard!"], 40) + g("e-rg", sbox(360, 560, ["Hab ich gehört!"], 36), 0), 0))
scene("e", t_faust - .1, TOTAL, E_, bg=BG)
pop("#e-v", t_prozent - .4); tw(f'tl.fromTo("#e-vf",{{scaleX:1.6,transformOrigin:"0% 50%"}},{{scaleX:1,duration:.5}},{t_prozent - .3:.3f});')
pop("#e-t", t_minuten - .3); show("#e-old", t_achtzig - .4); pop("#e-rg", t_bastard2 + .3)
face_to("eo", "smug", "laugh", t_bastard2 + .3)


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
    tw(f'tl.to("#pz-{sid}",{{scale:{s},transformOrigin:"{origin}",duration:.28,ease:"power2.out"}},{t:.3f});')
    if hold:
        tw(f'tl.to("#pz-{sid}",{{scale:1,duration:.6,ease:"sine.inOut"}},{t + hold:.3f});')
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
        frm = 1.06 if k % 2 else .96
        tw(f'tl.fromTo("#pz-{sid}",{{scale:{frm},transformOrigin:"50% 50%"}},{{scale:1,duration:.55,ease:"power2.out"}},{t0:.3f});')
        FX["whoosh"].append(round(t0 - .08, 3))

# Viral-Rezept (11i): Punch-ins bei Pointen/Fakten, Spannungs-Zoom beim Flüstern
punch(t_nein - .1, 1.12, "50% 30%", .8, sound=False); shake(t_bastard1, 8)
punch(t_sterben, 1.1, "75% 40%", .7, sound=False)
punch(t_halb - .1, 1.08, "40% 40%", .7, sound=False)
punch(t_hohe - .1, 1.1, "40% 45%", .8, sound=False); shake(t_bug, 8)
punch(t_konto, 1.1, "40% 35%", .7, sound=False); shake(t_club, 10)
shake(t_trampelt + .2, 12); punch(t_fiepen, 1.1, "50% 45%", .7, sound=False)
punch(t_nie - .1, 1.1, "50% 35%", .8, sound=False)
punch(t_milliarde - .2, 1.1, "50% 60%", .8, sound=False)
creep(t_also, t_shout - .1, 1.12, "50% 40%")
flash(t_shout - .05, "#E04646", .45); shake(t_shout, 16); shake(t_bastard2, 10)
punch(t_shout + .3, 1.08, "50% 30%", 0, sound=False)
json.dump(FX, open(os.path.join(HERE, "assets/fx.json"), "w"))

# ================= UNTERTITEL =================
REPL = [("sechzig Dezibel","60 dB"), ("achtzig Dezibel","80 dB"), ("neunzig Dezibel","90 dB"), ("hundert Dezibel","100 dB"), ("vierzig Stunden","40 Stunden"), ("vier Stunden","4 Stunden"), ("zwanzig Minuten","20 Minuten"), ("hundertzehn.","110 dB."), ("drei Dezibel","3 Dezibel"), ("sechzig Prozent","60 Prozent"), ("sechzig Minuten","60 Minuten"), ("mit achtzig","mit 80"), ("B*STARD", "B*stard"), ("OPF*R", "Opf*r"), ("W*XXER", "W*xxer"), ("Zehn Jahre", "10 Jahre"), ("'nen Fuffi", "'nen Fuffi"), ("Zweitausendfünf", "2005"), ("vierzig Meter", "40 Meter"), ("Vierzig Meter", "40 Meter"), ("fünfzehnjähriges", "15-jähriges"), ("Vierzehnte", "14."), ("zweitausendfünfzehn", "2015"), ("fünfzig Jahre", "50 Jahre"), ("Fünfzig Jahre,", "50 Jahre,"), ("zwanzig Minuten,", "20 Minuten,"), ("fünfundvierzig Prozent", "45 Prozent"), ("zwölfhundert", "1.200"), ("Fünf-Punkte-Fragen,", "5-Punkte-Fragen,"), ("hundert Euro.", "100 Euro."), ("drei Monaten", "3 Monaten"), ("zwei Stunden", "2 Stunden"), ("zwei Wochen.", "2 Wochen."), ("drei Fragen", "3 Fragen"), ("zwei Klicks,", "2 Klicks,"), ("Zwei falsche", "2 falsche"), ("dreimal", "3-mal"), ("hundert Dezibel", "100 Dezibel"), ("ab zehn", "ab 22 Uhr"), ("von eins bis drei", "von 13 bis 15 Uhr"), ("bohrt zwölf,", "bohrt 12,"), ("dreißig Zentimetern", "30 Zentimetern"), ("dreißig Prozent", "30 Prozent"), ("einen Zentimeter", "1 Zentimeter"), ("Zwei Zentimeter", "2 Zentimeter"), ("zwei Monate", "2 Monate"), ("fünfzehn Minuten", "15 Minuten"), ("zehn bis zwanzig Minuten", "10 bis 20 Minuten"), ("zwanzig Minuten", "20 Minuten"), ("zehn Minuten", "10 Minuten"), ("drei Uhr", "3 Uhr"), ("drei Stunden", "3 Stunden"), ("Ebene eins", "Ebene 1"), ("Ebene zwei", "Ebene 2"), ("Ebene drei", "Ebene 3"), ("Ebene vier", "Ebene 4"),
        ("jeder Fünfte", "jeder 5."), ("jeder Dritte", "jeder 3."), ("Teil zwei", "Teil 2")]
INSULTS = ("hässlich", "depp", "verarscht", "vollidiot", "junkie", "verkackt", "verkackst", "sack", "pisse", "bastard", "penner", "lappen", "ferkel", "gefickt", "vollidiot", "idiot", "opfer", "hurensohn", "wichser", "clown", "ekelhafter", "dreckiger", "wixxer", "schnorrer", "schmarotzer", "verräter", "bettler", "heuchler", "streber", "schwätzer", "vollpfosten", "hohlbirne")


def censor_word(t):
    if "-" in t:
        return "-".join(censor_word(x) for x in t.split("-"))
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


# Feedback Video 72: Untertitel-Zeilen von Hand gesetzt (Sinn-Einheiten statt Zeichen-Zählung)
SUBLINES = """Du hörst jeden Tag Musik auf voller Lautstärke
und denkst, deine Ohren gewöhnen sich dran?
Nein, du Bastard.
Die gewöhnen sich nicht.
Die sterben leise.
Das ist der Kopfhörer-Eisberg.
Oben harmlos.
Ganz unten wartet etwas,
das du nie wieder rückgängig machen kannst.
Schick's dem mit den Dauer-Kopfhörern.
Ebene eins: sechzig Dezibel.
So laut wie ein normales Gespräch.
Easy, den ganzen Tag.
Ebene zwei: achtzig Dezibel.
So laut wie eine volle Straße.
Laut WHO maximal
vierzig Stunden pro Woche.
Aber: Alle drei Dezibel mehr
halbieren deine Zeit.
Ebene drei: neunzig Dezibel.
Nur noch vier Stunden. Pro Woche.
Deshalb nervt dein Handy
mit „Hohe Lautstärke“.
Das ist kein Bug, du Hohlbirne.
Ebene vier: hundert Dezibel.
Volle Lautstärke.
Nach zwanzig Minuten
ist dein Wochenkonto leer.
Im Club sind's oft hundertzehn.
In deinem Ohr stehen
winzige Haarzellen, wie ein Rasen.
Lauter Sound trampelt drüber.
Das Fiepen nach der Party?
Das ist dein Rasen,
der um Hilfe schreit.
Und ganz unten im Eisberg?
Diese Haarzellen wachsen nie wieder nach.
Was weg ist, bleibt weg.
Laut Forschern hören über
eine Milliarde junge Leute
gefährlich laut.
Und das Fiese:
Du merkst es erst, wenn's zu spät ist.
Also mach endlich leiser!
Faustregel: höchstens sechzig Prozent,
höchstens sechzig Minuten am Stück.
Dann hörst du mit achtzig noch,
wie dich jemand Bastard nennt.""".split("\n")
_n = [len(l.split()) for l in SUBLINES]
assert sum(_n) == len(SW), (sum(_n), len(SW))
sents = []; _k = 0
for n_ in _n:
    sents.append(SW[_k:_k + n_]); _k += n_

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
    # Zimmer-Deko (deco_bg) auf Wunsch des Users wieder entfernt (Feedback 09.12.) – schlichter Hintergrund
    scene_html.append(f'<div id="sc-{sid}" class="clip scene" data-start="{t0:.3f}" data-duration="{max(0.05, min(t1, TOTAL)-t0):.3f}" data-track-index="1">'
                      f'<div class="cam" id="cam-{sid}"><div class="cam" id="pz-{sid}"><div class="cam" id="sh-{sid}"><svg viewBox="-60 -60 1200 2040" width="1200" height="2040" style="margin:-60px 0 0 -60px"><rect x="-60" y="-60" width="1200" height="2040" fill="{BGS[sid]}"/><g transform="translate(0,{SHIFT_Y})">{inner}</g></svg></div></div></div></div>')
doc_ = f'''<!doctype html>
<html lang="de" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Nicht lachen</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "TikTok Sans"; src: url("assets/TikTokSans.ttf") format("truetype"); font-weight: 300 900; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {BG}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: Nunito, sans-serif; }}
      .scene {{ position: absolute; inset: 0; }}
      .scene {{ overflow: hidden; }}
      .scene svg {{ display: block; }}
      .cam {{ position: absolute; inset: 0; will-change: transform; }}
      #flash {{ position: absolute; inset: 0; z-index: 15; opacity: 0; pointer-events: none; background: #fff; }}
      .sub {{ position: absolute; left: 130px; width: 820px; top: {1330 + SHIFT_Y}px; text-align: center; z-index: 20; font-family: "TikTok Sans", Nunito, sans-serif; letter-spacing: 1px;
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
