#!/usr/bin/env python3
"""Video 37 „Kampfsport vs. Messer“ (Viral-Learnings 11d, DiMario) – Format D „Strichmännchen-Mythos“ (Skill 11c).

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
TAG = "Kampfsport #37"
TITLE = "Boxen & MMA?"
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


# ================= CUES =================
t_verteidigen = ws("verteidigen"); t_boxen0 = ws("Boxen"); t_mma0 = ws("MMA"); t_bastard = ws("Bastard")
t_ha = [w for w in W if w["s"] == t_bastard][0]["e"] + 0.2
t_digga1 = ws("Digga"); t_messer1 = ws("Messer"); t_chance = ws("Chance")
t_schick = ws("Schick"); t_probe = ws("Probetrainings"); t_held = ws("Actionheld")
t_teaser = ws("Und", t_held); t_move1 = ws("Move")
t_boxen = ws("Boxen", t_move1); t_pratzen = ws("Pratzen"); t_sand = ws("Sandsäcke"); t_aber1 = ws("Aber", t_sand); t_zurueck = ws("zurück"); t_clown = ws("Clown")
t_hs = ws("Und", t_clown); t_boxhs = ws("Boxhandschuhe"); t_dabei = ws("dabei")
t_mma = ws("MMA", t_dabei); t_ringen = ws("ringen"); t_wuergen = ws("würgen"); t_gummi = ws("Gummi"); t_langsam = ws("langsam", t_gummi)
t_strasse = ws("Auf", t_langsam); t_schnell = ws("schnell", t_strasse); t_nah = ws("nah", t_schnell); t_siehst = ws("siehst")
t_1983 = ws("Neunzehnhundert"); t_angreifer = ws("Angreifer"); t_meter = ws("sechs"); t_sek = ws("anderthalb")
t_trainer = ws("Und", t_sek); t_kaempft = ws("kämpft"); t_getroffen = ws("getroffen")
t_ehrlich = ws("Ehrlich"); t_fitness = ws("Fitness"); t_reflexe = ws("Reflexe"); t_selbst = ws("Selbstvertrauen"); t_unbesiegbar = ws("unbesiegbar")
t_und_move = ws("Und", t_unbesiegbar); t_weg = ws("Wegrennen"); t_schaffst = ws("Und", t_weg); t_km = ws("Kilometer")
t_digga4 = ws("Digga", t_km); t_kommentare = ws("Kommentare"); t_rennen = ws("rennen", t_kommentare)

# ================= SZENEN =================
BGA, BGB, BGC, BGD = BG, "#E1E7EE", "#C7D1DE", "#3A3F5C"

# A1 Hook: Titel ab Sek. 0, er boxt schon (Action-Start)
A1 = (title_bar(TITLE, TAG) + mat(1290)
      + g("a1-fig", fighter("a1", 400, 1290, 1.05, "box", "smug", "both", moods=("shock",)), 1)
      + g("a1-k", text(660, 820, "BAM!", 60, LILA, 900), 0)
      + pill("a1-p1", 760, 560, "Boxen ✓", "lila", 42, 0) + pill("a1-p2", 760, 660, "MMA ✓", "lila", 42, 0)
      + g("a1-ha", text(170, 640, "HA", 100, RED, 900) + text(270, 560, "HA", 66, RED, 900), 0))
scene("a1", 0, t_digga1, A1)
tw(f'tl.to("#a1-fig",{{x:40,duration:.18,yoyo:true,repeat:{int(t_ha / .36) * 2 - 1},ease:"power2.inOut"}},0.2);')
pop("#a1-k", 0.3, .5); hide("#a1-k", 1.4); pop("#a1-p1", t_boxen0); pop("#a1-p2", t_mma0)
hide("#a1-p1", t_ha); hide("#a1-p2", t_ha); mood("a1", t_ha - .1, "smug", "shock"); pop("#a1-ha", t_ha, .5, .2)

# B Gegen ein Messer keine Chance
B = (ground(1290) + fighter("b", 330, 1290, 1.1, "mma", "smile", "both", moods=("shock",), extra=g("b-sw", drop(48, -470, .4, WATER), 0))
     + g("b-k", knife(840, 1010, .9, 180), 1)
     + pill("b-p", 540, 480, "keine Chance", "red", 60, 0))
scene("b", t_digga1, t_schick, B)
tw(f'tl.fromTo("#b-k",{{x:600}},{{x:0,duration:.35,ease:"power3.out"}},{t_messer1 - .2:.3f});')
mood("b", t_messer1, "smile", "shock"); show("#b-sw", t_messer1 + .2); pop("#b-p", t_chance - .1, .5, .2)

# C Teilen-Aufruf mit Chat-Animation
vid = (f'<rect x="560" y="700" width="200" height="300" rx="20" fill="{BLUEB}"/>' + text(660, 790, "BAM!", 30, "#ffffff", 900)
       + f'<polygon points="640,830 640,910 710,870" fill="#ffffff"/>' + text(660, 975, "Das bist du", 24, "#ffffff", 900))
C = (big_phone(540, 860, 560, 860, "Kumpel", bubble(320, 640, "Bro ich mach jetzt MMA", False, 28) + g("c-v", vid, 0))
     + g("c-a", f'<path d="M 800 520 L 930 420" stroke="{YEL}" stroke-width="22" stroke-linecap="round"/><polygon points="960,395 900,410 940,460" fill="{YEL}"/>', 0)
     + pill("c-p", 540, 330, "Schick das einem Freund", "lila", 46, 1))
scene("c", t_schick, t_teaser, C)
pop("#c-v", t_probe, .5, .25); pop("#c-a", t_held)

# D Teaser: verschlossene Kiste „der einzige Move“
D = (f'<rect x="300" y="620" width="480" height="440" rx="30" fill="#C89A5E" stroke="{INK}" stroke-width="8"/>'
     f'<rect x="300" y="620" width="480" height="110" rx="30" fill="#B5844A" stroke="{INK}" stroke-width="8"/>'
     f'<rect x="490" y="700" width="100" height="90" rx="16" fill="{YEL}" stroke="{INK}" stroke-width="6"/><path d="M 510 700 L 510 670 Q 540 630 570 670 L 570 700" stroke="{INK}" stroke-width="8" fill="none"/>'
     + text(540, 960, "?", 180, "#ffffff", 900) + pill("d-p", 540, 450, "Am Ende: der einzige Move, der hilft", "red", 36, 1))
scene("d", t_teaser, t_boxen, D)

# E1 Boxen: Pratzen + Sandsack – schlagen nicht zurück – Clownsnase
E1 = (progress_stage(0) + pill("e1-b", 640, 200, "Stufe 1 · Boxen", "white", 46, 1) + mat(1290)
      + stick("e1t", 780, 1290, 1.0, "neutral", "both") + pad(680, 1000, .8)
      + g("e1-sb", sandbag(950, 1100), 0)
      + g("e1-f", fighter("e1", 330, 1290, 1.05, "box", "smug", "both", extra=g("e1-n", f'<circle cx="0" cy="-406" r="16" fill="{RED}" stroke="{INK}" stroke-width="4"/>', 0)), 1)
      + g("e1-pow", text(560, 900, "POW!", 64, RED, 900), 0)
      + pill("e1-p", 540, 500, "Die schlagen nicht zurück", "red", 42, 0))
scene("e1", t_boxen, t_hs, E1, bg=BGA)
tw(f'tl.to("#e1-f",{{x:60,duration:.12,yoyo:true,repeat:9,ease:"power2.out"}},{t_pratzen:.3f});')
pop("#e1-pow", t_pratzen + .1, .5); hide("#e1-pow", t_aber1); pop("#e1-sb", t_sand - .2, .9, .2)
tw(f'tl.to("#e1-sb",{{rotation:6,svgOrigin:"950 720",duration:.4,yoyo:true,repeat:5,ease:"sine.inOut"}},{t_sand:.3f});')
pop("#e1-p", t_zurueck - .4); pop("#e1-n", t_clown, .3, .2)

# E1b Auf der Straße hast du keine Boxhandschuhe dabei
E1b = (progress_stage(0) + pill("e1b-b", 640, 200, "Stufe 1 · Boxen", "white", 46, 1) + lamp(140, 1290) + ground(1290)
       + stick("e1b", 460, 1290, 1.05, "smile", "both", moods=("shock",))
       + g("e1b-g", f'<circle cx="780" cy="760" r="60" fill="{RED}" stroke="{INK}" stroke-width="6"/><circle cx="860" cy="790" r="60" fill="{RED}" stroke="{INK}" stroke-width="6"/>' + xcircle(900, 700, 44), 0)
       + pill("e1b-p", 540, 520, "Handschuhe? Nicht dabei.", "red", 42, 0))
scene("e1b", t_hs, t_mma, E1b, bg=BGB)
pop("#e1b-g", t_boxhs, .6, .2); pop("#e1b-p", t_dabei - .3); mood("e1b", t_dabei, "smile", "shock")

# E2 MMA: ringen & würgen – Gummimesser, langsam (Schnecke)
E2 = (octagon_bg() + progress_stage(1) + pill("e2-b", 640, 200, "Stufe 2 · MMA", "white", 46, 1)
      + fighter("e2", 330, 1290, 1.05, "mma", "smug", "both") + stick("e2p", 800, 1290, 1.0, "smile", "hold")
      + pill("e2-p1", 300, 520, "ringen ✓", "lila", 42, 0) + pill("e2-p2", 620, 520, "würgen ✓", "lila", 42, 0)
      + g("e2-k", knife(780, 1000, .55, 180, "#4F7FD9", "#2E4F99", "GUMMI"), 0)
      + g("e2-s", snail(560, 1180, .9), 0))
scene("e2", t_mma, t_strasse, E2, bg=BGC)
pop("#e2-p1", t_ringen); pop("#e2-p2", t_wuergen); pop("#e2-k", t_gummi - .3)
tw(f'tl.to("#e2-k",{{x:-80,duration:{t_strasse - t_langsam:.2f},ease:"none"}},{t_langsam - .3:.3f});'); pop("#e2-s", t_langsam - .2)

# E3 Straße: schnell, von nah, oft unsichtbar
E3 = (lamp(140, 1290) + ground(1290) + progress_stage(2) + pill("e3-b", 640, 200, "Stufe 3 · Straße", "red", 46, 1)
      + fighter("e3", 420, 1290, 1.05, "mma", "smug", "both", moods=("shock",))
      + shadow_guy("e3s", 860, 1290, 1.05)
      + g("e3-k", knife(760, 1000, .55, 180), 0)
      + pill("e3-p1", 230, 500, "schnell", "red", 40, 0) + pill("e3-p2", 520, 500, "von nah", "red", 40, 0) + pill("e3-p3", 820, 500, "unsichtbar", "red", 40, 0))
scene("e3", t_strasse, t_1983, E3, bg=BGD)
pop("#e3-p1", t_schnell); pop("#e3-k", t_schnell, .6, .1)
tw(f'tl.fromTo("#e3-k",{{x:200}},{{x:0,duration:.15,ease:"power4.out"}},{t_schnell:.3f});')
tw(f'tl.to("#e3s",{{x:-30,duration:.2,ease:"power3.out"}},{t_nah:.3f});'); tw(f'tl.to("#e3-k",{{x:-30,duration:.2,ease:"power3.out"}},{t_nah:.3f});')
pop("#e3-p2", t_nah); pop("#e3-p3", t_siehst - .2); mood("e3", t_nah + .1, "smug", "shock")

# F Beweis 1983: 6 Meter in 1,5 Sekunden (Quelle im Bild)
F = (polaroid(80, 430, 920, 780, -2,
              f'<line x1="180" y1="1030" x2="800" y2="1030" stroke="{INK}" stroke-width="6"/>'
              + f'<path d="M 190 960 L 790 960" stroke="{RED}" stroke-width="8"/><polygon points="800,960 770,944 770,976" fill="{RED}"/><polygon points="180,960 210,944 210,976" fill="{RED}"/>'
              + g("f-m", text(490, 1095, "6 Meter", 50, RED, 900), 0)
              + g("f-r", f'<g transform="translate(240,1030) scale(.42)"><path d="M -34 0 L -10 -110 L 0 -200 L 40 -110 L 70 -10" stroke="#0E0D12" stroke-width="20" fill="none" stroke-linecap="round"/><line x1="0" y1="-200" x2="20" y2="-358" stroke="#0E0D12" stroke-width="20" stroke-linecap="round"/><path d="M -60 -230 L -20 -300 L 20 -340 L 80 -290 L 120 -320" stroke="#0E0D12" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="30" cy="-420" r="60" fill="#0E0D12"/></g>', 1)
              + g("f-w", stopwatch(800, 680, 100), 0), "1983")
      + pill("f-src", 540, 1330, "Quelle: D. Tueller, „How Close Is Too Close?“, 1983", "white", 28, 1))
scene("f", t_1983, t_trainer, F)
pop("#f-m", t_meter - .1); pop("#f-w", t_sek - .3, .6, .2)
tw(f'tl.to("#f-r",{{x:520,duration:1.5,ease:"none"}},{t_meter:.3f});')

# G Trainer sagen: fast sicher getroffen
board_ = (f'<rect x="560" y="560" width="380" height="480" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="7"/><rect x="690" y="530" width="120" height="50" rx="12" fill="#9AA3B5" stroke="{INK}" stroke-width="5"/>'
          + text(750, 650, "Messer?", 46, INK, 900) + g("g-l1", text(600, 750, "→ Abstand!", 42, LILA, 900, "start"), 0) + g("g-l2", text(600, 840, "→ Weg hier!", 42, LILA, 900, "start"), 0)
          + g("g-l3", text(600, 930, "→ nicht kämpfen", 36, RED, 900, "start"), 0))
G = (ground(1290) + stick("gt", 300, 1290, 1.05, "neutral", "hold", extra=f'<path d="M -40 -360 Q 0 -300 40 -360" stroke="{RED}" stroke-width="5" fill="none"/><circle cx="0" cy="-310" r="12" fill="{YEL}" stroke="{INK}" stroke-width="4"/>')
     + board_ + pill("g-p", 540, 430, "„fast sicher getroffen“", "red", 46, 0))
scene("g", t_trainer, t_ehrlich, G)
pop("#g-l1", t_trainer + .4); pop("#g-l2", t_kaempft - .2); pop("#g-l3", t_kaempft + .3); pop("#g-p", t_getroffen - .3)

# H Ehrlicher Zusatz: Kampfsport ist trotzdem gut
H = (pill("h-p0", 540, 420, "Ehrlich gesagt:", "lila", 50, 1) + text(540, 560, "Boxen & MMA bringen dir …", 52, INK, 900)
     + listrow("h-r0", 120, 700, 840, "Fitness", "check", 44) + listrow("h-r1", 120, 860, 840, "Reflexe", "check", 44)
     + listrow("h-r2", 120, 1020, 840, "Selbstvertrauen", "check", 44) + listrow("h-r3", 120, 1180, 840, "unbesiegbar", "x", 44))
scene("h", t_ehrlich, t_und_move, H)
pop("#h-r0", t_fitness - .1, .85); pop("#h-r1", t_reflexe - .1, .85); pop("#h-r2", t_selbst - .1, .85); pop("#h-r3", t_unbesiegbar - .2, .85)

# K1 Der einzige Move? – Box geht auf
K1 = (f'<rect x="300" y="700" width="480" height="360" rx="30" fill="#C89A5E" stroke="{INK}" stroke-width="8"/>'
      + g("k1-lid", f'<rect x="300" y="620" width="480" height="110" rx="30" fill="#B5844A" stroke="{INK}" stroke-width="8"/>', 1)
      + text(540, 960, "?", 180, "#ffffff", 900) + pill("k1-p", 540, 450, "Der einzige Move …", "red", 46, 1))
scene("k1", t_und_move, t_weg, K1)
tw(f'tl.to("#k1-lid",{{y:-160,rotation:-20,svgOrigin:"300 700",duration:.4,ease:"back.out(1.5)"}},{t_weg - .5:.3f});')

# K2 Flüster-Twist: „Wegrennen, du Bastard.“ – Lippen + rennende Figur klein
K2 = (f'<rect width="1080" height="1920" fill="#E9E3DA"/>' + text(540, 420, "*flüster*", 46, "#9A9088", 800) + lips(540, 760, 1.6)
      + text(540, 1120, "WEGRENNEN", 100, LILA, 900))
scene("k2", t_weg, t_schaffst, K2)

# K3 Spotlight-Roast: „Und du schaffst nicht mal zwei Kilometer!“ – keucht, Schild 2 km
K3 = (f'<rect width="1080" height="1920" fill="{DARK}"/>' + spotlight(470)
      + fighter("k3", 470, 1290, 1.2, "mma", "sad", "down", extra=f'<circle cx="0" cy="-418" r="54" fill="{PINK}" opacity=".85"/>' + face("sad", 0, -418, INK) + drop(52, -470, .4, WATER) + drop(-56, -450, .35, WATER))
      + g("k3-km", f'<rect x="760" y="560" width="220" height="140" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="6"/><line x1="870" y1="700" x2="870" y2="1290" stroke="#9AA3B5" stroke-width="14"/>' + text(870, 655, "2 km", 64, INK, 900), 0)
      + g("k3-x", xcircle(975, 565, 34), 0))
scene("k3", t_schaffst, t_digga4, K3, dark=True)
pop("#k3-km", t_schaffst + .1); pop("#k3-x", t_km, .4, .2)
tw(f'tl.to("#k3",{{y:-8,duration:.25,yoyo:true,repeat:{int((t_digga4 - t_schaffst) / .25)},ease:"sine.inOut"}},{t_schaffst:.3f});')

# L Kommentar-Aufruf + Loop: Titel wieder da, er macht wieder Moves
cm = (f'<rect x="120" y="1020" width="840" height="190" rx="30" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
      + f'<circle cx="200" cy="1080" r="34" fill="{PINK}" stroke="{INK}" stroke-width="4"/>' + text(260, 1094, "Boxer oder MMA?", 44, INK, 900, "start")
      + text(260, 1170, "Antworten", 30, "#9A9088", 800, "start"))
L = (title_bar(TITLE, TAG) + mat(1000)
     + g("l-fig", fighter("l", 400, 990, .95, "box", "smug", "both"), 1)
     + g("l-c", cm, 0) + g("l-ar", f'<path d="M 540 1240 L 540 1340" stroke="{YEL}" stroke-width="20" stroke-linecap="round"/><polygon points="500,1320 580,1320 540,1380" fill="{YEL}"/>', 0))
scene("l", t_digga4, TOTAL, L)
pop("#l-c", t_kommentare - .2, .8, .2); pop("#l-ar", t_kommentare + .2)
tw(f'tl.to("#l-fig",{{x:40,duration:.18,yoyo:true,repeat:{int((TOTAL - t_digga4) / .36) * 2 - 1},ease:"power2.inOut"}},{t_digga4:.3f});')

# ================= UNTERTITEL =================
REPL = [("Neunzehnhundertdreiundachtzig", "1983"), ("sechs Meter", "6 Meter"), ("anderthalb Sekunden", "1,5 Sekunden"),
        ("zwei Kilometer", "2\u00a0Kilometer"), ("6 Meter", "6\u00a0Meter"), ("1,5 Sekunden", "1,5\u00a0Sekunden"), ("drei Probetrainings", "3 Probetrainings")]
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
NOSPLIT = {("sechs", "Meter"), ("anderthalb", "Sekunden"), ("zwei", "Kilometer!"), ("drei", "Probetrainings"), ("ein", "Messer"), ("ein", "Messer."), ("null", "Komma"), ("Komma", "fünf"), ("fünf", "Promille."), ("vierzig", "Prozent"), ("sechzig", "Prozent"), ("zwei", "Stunden"), ("siebzehn", "Stunden"), ("bis", "vier."), ("die", "Schule"), ("in", "die")}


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
    <title>Kampfsport gegen Messer</title>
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
