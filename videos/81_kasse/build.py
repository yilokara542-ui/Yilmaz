#!/usr/bin/env python3
"""Video 81 „Er drängelt vor“ (Kevin drängelt an der Kasse, Mama ist Kassiererin) – Story-Format mit Strichmännchen (Master-Prompt 26.12.): Kettenreaktion, 4 Stimmen, Querschnitt Bad|Flur.

Ton: python3 assemble.py <Roh-Takes>; dann python3 build.py
"""
import json, re, html, os, sys, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../branding/strich"))
from strich import *  # noqa
import strich as _st
_st.LW = 28  # Feedback Video 59 + 78: dickere SCHWARZE Striche (weiße Figuren s. stick())
_stick_orig = _st.stick


HEAD_CY, HEAD_R, FACE_K = -432, 72, 1.25   # v5: Kopf etwas kleiner + dünnere Kontur   # Feedback 17.12. (Referenzbild Klo-Figur): großer Kopf, dicke Kontur, Punkt-Augen


def stick(fid, x, y, s=1.0, mood="smile", pose="down", moods=(), white=False, stubble=False, extra=""):
    """Strichmännchen wie im Referenzbild des Users (17.12.): großer runder Kopf mit dicker schwarzer Kontur,
    schwarze Punkt-Augen + einfacher Mund, Körper/Arme/Beine gleich dicke Linien ohne Gelenk-Punkte.
    Weiße Figuren (dunkle Szenen) behalten dünnere Linien (Feedback 78 v2)."""
    col = "#ffffff" if white else INK
    lw = 19 if white else 26
    (lh, le, re_, rh) = _st.ARMS[pose]
    body = (f'<path d="M -34 0 L -16 -100 L 0 -200 L 16 -100 L 34 0" stroke="{col}" stroke-width="{lw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<line x1="0" y1="-200" x2="0" y2="-362" stroke="{col}" stroke-width="{lw}" stroke-linecap="round"/>'
            f'<path d="M {lh[0]} {lh[1]} L {le[0]} {le[1]} L 0 -330 L {re_[0]} {re_[1]} L {rh[0]} {rh[1]}" stroke="{col}" stroke-width="{lw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    head = f'<circle cx="0" cy="{HEAD_CY}" r="{HEAD_R}" fill="#ffffff" stroke="{col}" stroke-width="{lw if white else 17}"/>'
    if stubble:
        head += "".join(f'<circle cx="{_st._R.uniform(-55,55):.0f}" cy="{_st._R.uniform(HEAD_CY + 30, HEAD_CY + 60):.0f}" r="3" fill="{INK}"/>' for _ in range(14))
    allm = [mood] + [m for m in moods if m != mood]
    faces = "".join(f'<g id="{fid}-f-{m}" opacity="{1 if m == mood else 0}">{face(m, 0, HEAD_CY, INK, FACE_K)}</g>' for m in allm)
    return f'<g id="{fid}"><g transform="translate({x},{y}) scale({s})"><g id="{fid}-b">{body}{head}{faces}{extra}</g></g></g>'


_st.stick = stick



W = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
VO_END = W[-1]["e"]
TOTAL = round(VO_END + 1.8, 2)   # Video 80: 2,6 s Nachlauf für die Schluss-Pointe   # kurzer Nachlauf, mind. 62 s (Leitfaden 6/10)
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
    inner = (f'<rect x="-60" y="-400" width="1200" height="920" fill="#DCEBF5"/><rect x="0" y="520" width="1080" height="2900" fill="url(#{gid}-sea)"/>'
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
    inner = (f'<rect x="-60" y="-400" width="1200" height="920" fill="#DCEBF5"/><rect x="0" y="520" width="1080" height="2900" fill="url(#{gid}-sea)"/>'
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


# ================= BAUSTEINE (73 Wasser) =================
WAT = "#5BA8F5"
PEE = ("#EEF6FB", "#FFF6A8", "#FDE047", "#F4B740", "#C27C1E")   # klar → Apfelsaft


def bottle(x, y, h=300, lvl=.8, label="", gid=None, wid=None, op=1):
    """PET-Flasche, (x,y) = Boden-Mitte. Wasserstand als eigenes Rechteck (wid) – per scaleY animierbar."""
    w = h * .36
    body = (f'M {x - w / 2} {y - 14} L {x - w / 2} {y - h * .62} Q {x - w / 2} {y - h * .75} {x - w * .2} {y - h * .82} L {x - w * .2} {y - h * .92} '
            f'L {x + w * .2} {y - h * .92} L {x + w * .2} {y - h * .82} Q {x + w / 2} {y - h * .75} {x + w / 2} {y - h * .62} L {x + w / 2} {y - 14} Q {x + w / 2} {y} {x + w / 2 - 14} {y} L {x - w / 2 + 14} {y} Q {x - w / 2} {y} {x - w / 2} {y - 14} Z')
    water = f'<rect id="{wid}" x="{x - w / 2 + 6}" y="{y - h * .7 * lvl - 6}" width="{w - 12}" height="{h * .7 * lvl}" rx="10" fill="{WAT}" opacity=".8"/>' if wid else f'<rect x="{x - w / 2 + 6}" y="{y - h * .7 * lvl - 6}" width="{w - 12}" height="{h * .7 * lvl}" rx="10" fill="{WAT}" opacity=".8"/>'
    o = (f'<path d="{body}" fill="#E8F4FC" stroke="{INK}" stroke-width="6"/>' + water
         + f'<rect x="{x - w * .26}" y="{y - h * 1.0}" width="{w * .52}" height="{h * .1}" rx="6" fill="#3B82F6" stroke="{INK}" stroke-width="5"/>'
         + (f'<rect x="{x - w / 2 - 6}" y="{y - h * .5}" width="{w + 12}" height="{h * .2}" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(x, y - h * .36, label, max(22, h * .1), INK, 900) if label else ""))
    return g(gid, o, op) if gid else o


def glass(x, y, s=1.0, col=WAT, lvl=.75):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -45 -120 L 45 -120 L 36 0 L -36 0 Z" fill="#F4FAFE" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M {-45 + 9 * (1 - lvl)} {-120 * lvl} L {45 - 9 * (1 - lvl)} {-120 * lvl} L 36 -4 L -36 -4 Z" fill="{col}" opacity=".85"/></g>')


def pee_scale(gid, x, y, w=640, mark=1):
    sw = w / 5
    o = text(x, y - 70, "PIPI-FARBE", 34, INK, 900)
    for k, c in enumerate(PEE):
        o += f'<rect x="{x - w / 2 + k * sw}" y="{y - 40}" width="{sw}" height="80" fill="{c}" stroke="{INK}" stroke-width="5"/>'
    o += (text(x - w / 2 + sw / 2, y + 80, "zu viel", 26, "#7A8090", 800) + text(x - w / 2 + sw * 1.5, y + 80, "passt", 26, "#16A34A", 900)
          + text(x + w / 2 - sw / 2, y + 80, "zu wenig", 26, RED, 900))
    o += g(f"{gid}-m", f'<polygon points="{x - w / 2 + sw * (mark + .5) - 22},{y - 92} {x - w / 2 + sw * (mark + .5) + 22},{y - 92} {x - w / 2 + sw * (mark + .5)},{y - 50}" fill="{RED}" stroke="{INK}" stroke-width="4"/>', 1)
    return g(gid, o, 1)


def move_mark(gid, frm, to, t, w=640):
    tw(f'tl.fromTo("#{gid}-m",{{x:0}},{{x:{(to - frm) * w / 5:.0f},duration:.5,ease:"back.out(1.6)"}},{t:.3f});')


def kidneys(x, y, s=1.0):
    k = lambda dx, fl: (f'<path transform="translate({x + dx * s},{y}) scale({fl * s},{s})" d="M 0 -110 C 90 -120 120 -30 100 40 C 85 100 20 120 -10 90 C -30 70 -5 30 -30 0 C -55 -30 -60 -100 0 -110 Z" fill="#C2566A" stroke="{INK}" stroke-width="7"/>')
    return k(-120, -1) + k(120, 1) + f'<path d="M {x - 70 * s} {y + 40 * s} Q {x} {y + 160 * s} {x + 70 * s} {y + 40 * s}" stroke="{INK}" stroke-width="7" fill="none"/>'


def gravestone(x, y, s=1.0, txt="RIP"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -120 0 L -120 -200 Q -120 -290 0 -290 Q 120 -290 120 -200 L 120 0 Z" fill="#9AA3B5" stroke="{INK}" stroke-width="7"/>'
            + text(0, -170, txt, 70, INK, 900) + f'<rect x="-170" y="-6" width="340" height="24" rx="10" fill="#6B8F4E"/>'
            + "".join(f'<circle cx="{dx}" cy="-14" r="14" fill="{c}" stroke="{INK}" stroke-width="3"/>' for dx, c in ((-90, "#F1A1A4"), (-60, "#F4C23E"), (80, "#F1A1A4")))
            + '</g>')


def runner(fid, x, y, s=.62, mood="smile", red=False):
    o = stick(fid, x, y, s, mood, "both", moods=("shock",))
    return o.replace('stroke="#140F0C"', f'stroke="{RED}"', 2) if red else o


# ================= Bausteine aus VIDEO 80 „NUR KURZ AUFS KLO“ – Story-Format (Master-Prompt 26.12.) =================
# Kettenreaktion: Klo + Handy → 40 Min → Kevin klopft → Lena drängelt → Schlange inkl. Katze → Beine Pudding →
# Handy ins Klo → Ellbogen drückt Spülung → Tür auf, du fällst raus → alle steigen über dich → 40 Min später: du klopfst.
WA = json.load(open(os.path.join(HERE, "assets/words.json"), encoding="utf-8"))
OLDTXT = ["Du stehst an der Kasse.", "Mit einer Milch.", "Und dann drängelt sich so ein Bastard vor.", "Sorry, Bro.", "Ich hab's eilig!", "Er hat's eilig.", "Mit zweihundert Teilen im Wagen.", "Hinter dir stehen inzwischen fünfzehn Leute.", "Ach, warte!", "Ich hab die Eier vergessen!", "Und weg ist der Wichser.", "Alle warten.", "Auf seine Eier.", "Ich mach Kasse zwei auf!", "Kasse zwei geht auf.", "Alle rennen los.", "Du auch.", "Du bist Erster.", "Endlich.", "Bro! Ich war vor dir!", "Er ist schon wieder vor dir.", "Mit Eiern.", "Kevin?!", "Drängelst du dich schon wieder vor?!", "Mama?!", "Die Kassiererin ist seine Mama.", "Ab nach hinten!", "Und die Milch vom jungen Mann zahlst du!", "Und so bekommst du deine Milch umsonst.", "Kevin stellt sich hinten an.", "Ganz hinten.", "Und probiert's bei der Oma.", "Aua!", "Schlechte Idee, du Wichser."]   # Satz-Reihenfolge von v3 (Szenen-Indizes bleiben gültig, auch wenn neue Sätze dazukommen)
_IDX = [next(k for k, w in enumerate(WA) if w["t"] == t) for t in OLDTXT]
def S(i): return WA[_IDX[i]]["s"]
def E(i): return WA[_IDX[i]]["e"]
def ST(t): return next(w["s"] for w in WA if w["t"].startswith(t))
def ET(t): return next(w["e"] for w in WA if w["t"].startswith(t))
SHIFT_Y = 100
KEY_POPS.clear()
LWF = 24; HEADR = 70
COL = {"du": "#2F7DF6", "kev": "#E5484D", "lena": "#F06CB0"}
FLOOR = 1150; WALLX = 540
BATH = "#DCEFF8"; TILE = "#BFE1F1"; HALL = "#F7E9CC"; WOOD = "#D8AE84"


def face2(mood, cx=0, cy=0, col=INK, k=1.0):
    """Gesichter der Story-Figuren: Punkt-Augen (Vorlage 17.12.) + zusätzliche Stimmungen angry/panic/focus/happy."""
    ex = 19 * k; ey = cy - 8 * k
    dots = lambda r=5.5: f'<circle cx="{cx-ex:.1f}" cy="{ey:.1f}" r="{r*k:.1f}" fill="{col}"/><circle cx="{cx+ex:.1f}" cy="{ey:.1f}" r="{r*k:.1f}" fill="{col}"/>'
    sw = 4.5 * k
    if mood == "angry":
        return (dots() + f'<path d="M {cx-ex-12*k:.1f} {ey-18*k:.1f} L {cx-ex+10*k:.1f} {ey-10*k:.1f} M {cx+ex+12*k:.1f} {ey-18*k:.1f} L {cx+ex-10*k:.1f} {ey-10*k:.1f}" stroke="{col}" stroke-width="{sw:.1f}" stroke-linecap="round"/>'
                f'<path d="M {cx-16*k:.1f} {cy+24*k:.1f} Q {cx:.1f} {cy+12*k:.1f} {cx+16*k:.1f} {cy+24*k:.1f}" stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round"/>')
    if mood == "panic":
        return (f'<circle cx="{cx-ex:.1f}" cy="{ey:.1f}" r="{10*k:.1f}" fill="#fff" stroke="{col}" stroke-width="{3.5*k:.1f}"/><circle cx="{cx-ex:.1f}" cy="{ey:.1f}" r="{3.5*k:.1f}" fill="{col}"/>'
                f'<circle cx="{cx+ex:.1f}" cy="{ey:.1f}" r="{10*k:.1f}" fill="#fff" stroke="{col}" stroke-width="{3.5*k:.1f}"/><circle cx="{cx+ex:.1f}" cy="{ey:.1f}" r="{3.5*k:.1f}" fill="{col}"/>'
                f'<ellipse cx="{cx:.1f}" cy="{cy+26*k:.1f}" rx="{13*k:.1f}" ry="{16*k:.1f}" fill="{col}"/>'
                f'<path d="M {cx+44*k:.1f} {cy-30*k:.1f} q {8*k:.1f} {14*k:.1f} 0 {20*k:.1f} q {-8*k:.1f} {-6*k:.1f} 0 {-20*k:.1f} Z" fill="#7CC4FF" stroke="{col}" stroke-width="{2.5*k:.1f}"/>')
    if mood == "focus":
        return (dots() + f'<path d="M {cx-ex-12*k:.1f} {ey-14*k:.1f} L {cx-ex+10*k:.1f} {ey-14*k:.1f} M {cx+ex+12*k:.1f} {ey-14*k:.1f} L {cx+ex-10*k:.1f} {ey-14*k:.1f}" stroke="{col}" stroke-width="{sw:.1f}" stroke-linecap="round"/>'
                f'<line x1="{cx-12*k:.1f}" y1="{cy+20*k:.1f}" x2="{cx+14*k:.1f}" y2="{cy+18*k:.1f}" stroke="{col}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
    if mood == "happy":
        return _st.face("laugh", cx, cy, col, k)
    return _st.face(mood, cx, cy, col, k)


face = face2


def acc(who, cy):
    """Accessoires je Figur (Kopf-Mitte bei (0,cy), r = HEADR)."""
    r = HEADR
    if who == "du":   # blaue Kappe
        return (f'<path d="M {-r-4} {cy-14} A {r+4} {r+4} 0 0 1 {r+4} {cy-14} Z" fill="{COL["du"]}" stroke="{INK}" stroke-width="9"/>'
                f'<rect x="{r-30}" y="{cy-24}" width="92" height="18" rx="9" fill="#1E5FD0" stroke="{INK}" stroke-width="7"/>')
    if who == "kev":  # rotes Stirnband + Bartstoppeln
        return (f'<rect x="{-r-2}" y="{cy-50}" width="{2*r+4}" height="22" rx="8" fill="{COL["kev"]}" stroke="{INK}" stroke-width="6"/>'
                f'<path d="M {-r} {cy-40} l -34 -10 l 6 22 Z M {-r} {cy-38} l -30 18 l 18 8 Z" fill="{COL["kev"]}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                + "".join(f'<circle cx="{x}" cy="{cy + y}" r="3" fill="{INK}"/>' for x, y in ((-30, 38), (-18, 46), (-4, 50), (12, 48), (26, 42), (36, 32), (-38, 28))))
    if who == "lena":  # Haare mit Dutt + pinke Schleife
        return (f'<path d="M {-r-6} {cy+6} A {r+6} {r+6} 0 0 1 {r+6} {cy+6} Q {r-10} {cy-34} 0 {cy-30} Q {-r+10} {cy-34} {-r-6} {cy+6} Z" fill="#5A3A22" stroke="{INK}" stroke-width="8"/>'
                f'<circle cx="0" cy="{cy-r-24}" r="30" fill="#5A3A22" stroke="{INK}" stroke-width="8"/>'
                f'<path d="M 22 {cy-r-14} l 34 -18 l 0 36 Z M 22 {cy-r-14} l -10 -30 l 30 6 Z" fill="{COL["lena"]}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    return ""


ARMS2 = dict(_st.ARMS)
ARMS2.update({"knock": ((-56, -170), (-36, -262), (80, -330), (120, -400)),
              "point": ((-56, -170), (-36, -262), (100, -320), (190, -330)),
              "cheer": ((-120, -470), (-70, -340), (70, -340), (120, -470)),
              "phone": ((-56, -170), (-36, -262), (60, -300), (70, -400)),
              "bag": ((-56, -170), (-36, -262), (40, -250), (70, -170))})
LEGS = {"stand": "M -34 0 L -16 -100 L 0 -200 L 16 -100 L 34 0",
        "walk": "M -60 0 L -26 -100 L 0 -200 L 30 -100 L 64 0",
        "noodle": "M -70 0 Q 10 -40 -50 -100 Q -110 -160 0 -200 Q 100 -150 40 -100 Q -20 -40 70 0"}


def fig(fid, x, y, s=1.0, who="du", mood="smile", moods=(), arms="down", legs="stand", extra="", flip=False):
    """Story-Figur stehend, Füße bei (x,y). Gruppen: -lg Beine, -ar Arme, -hd Kopf (mit Gesichtern -f-<mood>)."""
    lh, le, re_, rh = ARMS2[arms]
    lg = f'<g id="{fid}-lg"><path d="{LEGS[legs]}" stroke="{INK}" stroke-width="{LWF}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    body = f'<line x1="0" y1="-200" x2="0" y2="-362" stroke="{INK}" stroke-width="{LWF}" stroke-linecap="round"/>'
    ar = f'<g id="{fid}-ar"><path d="M {lh[0]} {lh[1]} L {le[0]} {le[1]} L 0 -330 L {re_[0]} {re_[1]} L {rh[0]} {rh[1]}" stroke="{INK}" stroke-width="{LWF}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    cy = -432
    allm = [mood] + [m for m in moods if m != mood]
    faces = "".join(f'<g id="{fid}-f-{m}" opacity="{1 if m == mood else 0}">{face(m, 0, cy, INK, 1.25)}</g>' for m in allm)
    hd = f'<g id="{fid}-hd"><circle cx="0" cy="{cy}" r="{HEADR}" fill="#ffffff" stroke="{INK}" stroke-width="16"/>{faces}{acc(who, cy)}</g>'
    return f'<g id="{fid}"><g transform="translate({x},{y}) scale({-s if flip else s},{s})"><g id="{fid}-b">{lg}{body}{ar}{hd}{extra}</g></g></g>'


def phone_in(fid, x, y, rot=-12, w=52, h=92):
    """Handy mit leuchtendem Bildschirm (Reels wechseln über -sc)."""
    return (f'<g id="{fid}" transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="#1F2937" stroke="{INK}" stroke-width="6"/>'
            f'<rect id="{fid}-sc" x="{-w/2+6}" y="{-h/2+8}" width="{w-12}" height="{h-16}" rx="5" fill="#45D6C8"/>'
            f'<rect x="{-w/2+6}" y="{-h/2+8}" width="{w-12}" height="14" rx="4" fill="#FF6B81"/><rect x="{-w/2+6}" y="{h/2-22}" width="{w-12}" height="14" rx="4" fill="#FFD166"/></g>')


def sit_fig(fid, x, y, s=1.0, who="du", mood="smile", moods=(), phone=True):
    """Figur sitzt auf dem Klo (Vorlage 17.12.): Hüfte bei (x,y), Oberschenkel waagerecht, Handy vor dem Gesicht."""
    cy = -242
    allm = [mood] + [m for m in moods if m != mood]
    faces = "".join(f'<g id="{fid}-f-{m}" opacity="{1 if m == mood else 0}">{face(m, 0, cy, INK, 1.25)}</g>' for m in allm)
    lg = (f'<g id="{fid}-lg"><path d="M 0 0 L 122 0 L 122 215 M 0 6 L 104 8 L 98 215" stroke="{INK}" stroke-width="{LWF}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M 122 215 L 150 215 M 98 215 L 126 215" stroke="{INK}" stroke-width="{LWF}" stroke-linecap="round"/></g>')
    body = f'<line x1="0" y1="0" x2="0" y2="-170" stroke="{INK}" stroke-width="{LWF}" stroke-linecap="round"/>'
    ar = (f'<g id="{fid}-ar"><path d="M 0 -150 L 60 -80 L 108 -150" stroke="{INK}" stroke-width="{LWF}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          + (phone_in(f"{fid}-ph", 118, -190, 14) if phone else "") + '</g>')
    hd = f'<g id="{fid}-hd"><circle cx="0" cy="{cy}" r="{HEADR}" fill="#ffffff" stroke="{INK}" stroke-width="16"/>{faces}{acc(who, cy)}</g>'
    return f'<g id="{fid}"><g transform="translate({x},{y}) scale({s})"><g id="{fid}-b">{lg}{body}{ar}{hd}</g></g></g>'


def lying_fig(fid, x, y, s=1.0, who="du", mood="panic"):
    """Figur liegt flach auf dem Boden (Kopf rechts), Füße bei (x,y)."""
    return (f'<g id="{fid}"><g transform="translate({x},{y}) scale({s}) rotate(90)"><path d="{LEGS["noodle"]}" stroke="{INK}" stroke-width="{LWF}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<line x1="0" y1="-200" x2="0" y2="-362" stroke="{INK}" stroke-width="{LWF}" stroke-linecap="round"/>'
            f'<path d="M -110 -330 L -60 -300 L 0 -330 L 60 -300 L 110 -330" stroke="{INK}" stroke-width="{LWF}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-432" r="{HEADR}" fill="#ffffff" stroke="{INK}" stroke-width="16"/>{face(mood, 0, -432, INK, 1.25)}{acc(who, -432)}</g></g>')


def cat(gid, x, y, s=1.0, phone=False, op=1):
    """Orange Katze, sitzend, Seitenansicht; (x,y) = Boden."""
    o = (f'<g transform="translate({x},{y}) scale({s})"><path d="M 60 -20 Q 130 -40 120 -110 Q 115 -150 90 -140" stroke="#E8913A" stroke-width="20" fill="none" stroke-linecap="round"/>'
         f'<path d="M 90 -140 Q 115 -150 120 -110" stroke="{INK}" stroke-width="5" fill="none" opacity="0"/>'
         f'<ellipse cx="20" cy="-60" rx="70" ry="62" fill="#F4A24C" stroke="{INK}" stroke-width="7"/>'
         f'<circle cx="-30" cy="-140" r="52" fill="#F4A24C" stroke="{INK}" stroke-width="7"/>'
         f'<path d="M -72 -168 L -70 -215 L -40 -186 Z M -12 -186 L 10 -214 L 14 -170 Z" fill="#F4A24C" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<circle cx="-48" cy="-146" r="6" fill="{INK}"/><circle cx="-14" cy="-146" r="6" fill="{INK}"/><path d="M -36 -128 q 6 6 12 0" stroke="{INK}" stroke-width="4" fill="none"/>'
         f'<path d="M -60 -126 l -40 -6 M -60 -120 l -38 6 M 0 -126 l 40 -6 M 0 -120 l 38 6" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M -10 -4 l 0 -30 M 30 -4 l 0 -30" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         + (phone_in(gid + "-ph", -30, -70, -8, 40, 70) if phone else "") + '</g>')
    return g(gid, o, op)


def toilet2(x, y, s=1.0, bid=None):
    """Klo seitlich (wie Vorlage): Spülkasten links an der Wand bei x, Boden y. bid = Spültaste."""
    o = (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="-440" width="100" height="215" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
         f'<rect x="-6" y="-458" width="112" height="26" rx="10" fill="#F1F4F7" stroke="{INK}" stroke-width="6"/>'
         + (f'<g id="{bid}"><rect x="38" y="-478" width="34" height="22" rx="6" fill="#C9D3DD" stroke="{INK}" stroke-width="5"/></g>' if bid else "")
         + f'<path d="M 70 -215 L 300 -215 Q 300 -120 220 -95 L 200 0 L 110 0 L 120 -95 Q 70 -120 70 -215 Z" fill="#ffffff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="60" y="-232" width="250" height="26" rx="12" fill="#E9EEF3" stroke="{INK}" stroke-width="6"/></g>')
    return o


def clock2(gid, x, y, r=80, hh=0, mm=10):
    """Wanduhr; Zeiger einzeln animierbar (-h, -m)."""
    import math
    ticks = "".join(f'<line x1="{x + (r - 16) * math.cos(math.radians(k * 30)):.0f}" y1="{y + (r - 16) * math.sin(math.radians(k * 30)):.0f}" x2="{x + (r - 6) * math.cos(math.radians(k * 30)):.0f}" y2="{y + (r - 6) * math.sin(math.radians(k * 30)):.0f}" stroke="{INK}" stroke-width="5"/>' for k in range(12))
    return (f'<g id="{gid}"><circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="8"/>{ticks}'
            f'<g id="{gid}-h" transform="rotate({hh * 30 + mm * .5} {x} {y})"><line x1="{x}" y1="{y}" x2="{x}" y2="{y - r * .5}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/></g>'
            f'<g id="{gid}-m" transform="rotate({mm * 6} {x} {y})"><line x1="{x}" y1="{y}" x2="{x}" y2="{y - r * .78}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g>'
            f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/></g>')


def spin_hand(sel, cx, cy, t0, dur, turns):
    tw(f'tl.to("{sel}",{{rotation:"+={turns * 360}",svgOrigin:"{cx} {cy}",duration:{dur:.2f},ease:"power1.inOut"}},{t0:.3f});')


def bath_bg(x0=-60, x1=WALLX):
    return (f'<rect x="{x0}" y="-300" width="{x1 - x0}" height="2400" fill="{BATH}"/>'
            f'<rect x="{x0}" y="{FLOOR - 330}" width="{x1 - x0}" height="330" fill="{TILE}"/>'
            + "".join(f'<line x1="{x0}" y1="{FLOOR - 330 + k * 66}" x2="{x1}" y2="{FLOOR - 330 + k * 66}" stroke="#A9D3E8" stroke-width="3"/>' for k in range(1, 5))
            + "".join(f'<line x1="{xx}" y1="{FLOOR - 330}" x2="{xx}" y2="{FLOOR}" stroke="#A9D3E8" stroke-width="3"/>' for xx in range(x0 + 66, x1, 66))
            + f'<rect x="{x0}" y="{FLOOR}" width="{x1 - x0}" height="900" fill="#9FC6DA"/>')


def hall_bg(x0=WALLX, x1=1140, frame=True):
    o = (f'<rect x="{x0}" y="-300" width="{x1 - x0}" height="2400" fill="{HALL}"/>'
         f'<rect x="{x0}" y="{FLOOR}" width="{x1 - x0}" height="900" fill="{WOOD}"/>'
         + "".join(f'<line x1="{x0}" y1="{FLOOR + k * 40}" x2="{x1}" y2="{FLOOR + k * 40}" stroke="#C4966B" stroke-width="3"/>' for k in range(1, 4)))
    if frame:
        o += (f'<rect x="{x1 - 330}" y="380" width="170" height="130" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
              f'<polygon points="{x1 - 310},490 {x1 - 260},430 {x1 - 230},460 {x1 - 200},420 {x1 - 180},490" fill="#9BD08A" stroke="{INK}" stroke-width="4"/>'
              f'<circle cx="{x1 - 200}" cy="415" r="14" fill="{YEL}" stroke="{INK}" stroke-width="4"/>')
    return o


def wall_door(gid="dr", x=WALLX, op=1):
    """Trennwand Bad | Flur mit WC-Tür (Tür auf der Flurseite, Scharnier links)."""
    return (f'<rect x="{x - 16}" y="-300" width="32" height="{FLOOR + 300}" fill="#B9A58C" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x + 16}" y="{FLOOR - 440}" width="150" height="440" fill="#3B3B46"/>'
            + g(gid, f'<rect x="{x + 16}" y="{FLOOR - 440}" width="150" height="440" fill="#C98B55" stroke="{INK}" stroke-width="7"/>'
                     f'<rect x="{x + 50}" y="{FLOOR - 400}" width="82" height="52" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="5"/>' + text(x + 91, FLOOR - 362, "WC", 32, INK, 900)
                     + f'<circle cx="{x + 140}" cy="{FLOOR - 210}" r="11" fill="{YEL}" stroke="{INK}" stroke-width="5"/>', op))


def bubble3(gid, x, y, txt, size=40, col=INK, w=None, op=0, tail="down"):
    w = w or len(txt) * size * .62 + 50
    t_ = f'<path d="M {x - 14} {y + 36} L {x - 30} {y + 80} L {x + 18} {y + 38} Z" fill="#ffffff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>' if tail == "down" else ""
    return g(gid, f'<rect x="{x - w / 2:.0f}" y="{y - 44}" width="{w:.0f}" height="88" rx="30" fill="#ffffff" stroke="{INK}" stroke-width="6"/>' + t_
             + f'<rect x="{x - 26}" y="{y + 30}" width="52" height="12" fill="#ffffff"/>' + text(x, y + size * .36, txt, size, col, 900), op)


def boom(gid, x, y, txt, size=64, col=RED, rot=-8, op=0):
    """Comic-Lautwort (KLOPF, PLOPP …) mit gezacktem Hintergrund."""
    import math
    pts = " ".join(f"{x + (1 if k % 2 == 0 else .72) * (len(txt) * size * .42 + 40) * math.cos(math.radians(k * 22.5)):.0f},{y + (1 if k % 2 == 0 else .72) * (size * 1.2) * math.sin(math.radians(k * 22.5)):.0f}" for k in range(16))
    return g(gid, f'<g transform="rotate({rot} {x} {y})"><polygon points="{pts}" fill="{YEL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>' + text(x, y + size * .36, txt, size, col, 900) + '</g>', op)


def face_set(fid, frm, to, t):
    tw(f'tl.set("#{fid}-f-{frm}",{{opacity:0}},{t:.3f}); tl.set("#{fid}-f-{to}",{{opacity:1}},{t:.3f});')


def reels(sel, t0, t1, step=.45):
    cols = ("#45D6C8", "#FF9F43", "#A29BFE", "#55EFC4", "#FF7675", "#74B9FF", "#FDCB6E")
    k = 0; t = t0
    while t < t1:
        tw(f'tl.set("{sel}",{{attr:{{fill:"{cols[k % len(cols)]}"}}}},{t:.3f});'); t += step; k += 1


def nod(sel, t0, t1, amp=4, per=.6):
    n = max(1, int((t1 - t0) / per))
    tw(f'tl.to("{sel}",{{rotation:{amp},transformOrigin:"50% 100%",duration:{per / 2:.2f},yoyo:true,repeat:{2 * n - 1},ease:"sine.inOut"}},{t0:.3f});')


def walk_in(sel, frm, t0, dur=.7, bob=12):
    tw(f'tl.fromTo("{sel}",{{x:{frm}}},{{x:0,duration:{dur:.2f},ease:"power1.out"}},{t0:.3f});')
    n = max(1, int(dur / .18))
    tw(f'tl.to("{sel}",{{y:-{bob},duration:.09,yoyo:true,repeat:{2 * n - 1},ease:"sine.inOut"}},{t0:.3f});')


# ================= VIDEO 81 „ER DRÄNGELT VOR“ – Bausteine Supermarkt =================
_acc80 = acc


def acc(who, cy):
    r = HEADR
    if who == "mama":   # graubrauner Dutt + rote Brille
        return (f'<path d="M {-r-6} {cy+4} A {r+6} {r+6} 0 0 1 {r+6} {cy+4} Q {r-12} {cy-36} 0 {cy-32} Q {-r+12} {cy-36} {-r-6} {cy+4} Z" fill="#8C7B6B" stroke="{INK}" stroke-width="8"/>'
                f'<circle cx="0" cy="{cy-r-22}" r="28" fill="#8C7B6B" stroke="{INK}" stroke-width="8"/>'
                f'<circle cx="-24" cy="{cy-8}" r="17" fill="none" stroke="{RED}" stroke-width="6"/><circle cx="24" cy="{cy-8}" r="17" fill="none" stroke="{RED}" stroke-width="6"/><line x1="-7" y1="{cy-8}" x2="7" y2="{cy-8}" stroke="{RED}" stroke-width="6"/>')
    if who == "oma":    # weiße Löckchen + Brille
        return ("".join(f'<circle cx="{x}" cy="{cy + y}" r="22" fill="#F4F4F4" stroke="{INK}" stroke-width="6"/>' for x, y in ((-62, -30), (-40, -62), (-6, -76), (30, -70), (58, -44)))
                + f'<circle cx="-24" cy="{cy-8}" r="16" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="24" cy="{cy-8}" r="16" fill="none" stroke="{INK}" stroke-width="5"/><line x1="-8" y1="{cy-8}" x2="8" y2="{cy-8}" stroke="{INK}" stroke-width="5"/>')
    if who == "p1":     # grüne Mütze
        return f'<path d="M {-r-2} {cy-10} A {r+2} {r+2} 0 0 1 {r+2} {cy-10} Z" fill="#4CAF7A" stroke="{INK}" stroke-width="8"/><circle cx="0" cy="{cy-r-14}" r="14" fill="#4CAF7A" stroke="{INK}" stroke-width="6"/>'
    if who == "p2":     # blonde Haare
        return f'<path d="M {-r-4} {cy+10} A {r+4} {r+4} 0 0 1 {r+4} {cy+10} Q 30 {cy-40} {-r-4} {cy+10} Z" fill="#F2C94C" stroke="{INK}" stroke-width="7"/>'
    if who == "p3":     # Schnurrbart + Glatze-Glanz
        return f'<path d="M -30 {cy+14} q 15 -12 30 0 q 15 -12 30 0" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M -30 {cy-50} q 20 -14 40 -6" stroke="#ffffff" stroke-width="0"/>'
    if who == "p4":     # roter Pferdeschwanz
        return (f'<path d="M {-r-4} {cy} A {r+4} {r+4} 0 0 1 {r+4} {cy} Q 0 {cy-30} {-r-4} {cy} Z" fill="#D9534F" stroke="{INK}" stroke-width="7"/>'
                f'<path d="M {-r} {cy-20} q -50 20 -40 80" stroke="#D9534F" stroke-width="22" fill="none" stroke-linecap="round"/>')
    return _acc80(who, cy)


ARMS2.update({"swing": ((-56, -170), (-36, -262), (60, -380), (130, -470)),
              "egg": ((-56, -170), (-36, -262), (50, -360), (90, -470)),
              "push": ((-56, -170), (-36, -262), (70, -290), (130, -300))})
_fig80 = fig


def fig(fid, x, y, s=1.0, who="du", mood="smile", moods=(), arms="down", legs="stand", extra="", flip=False, red=False):
    """wie fig() aus Video 80, plus roter Wut-Kopf (-red, wie im Referenzvideo) und Schürze für Mama."""
    if who == "mama":
        extra = (f'<path d="M -46 -330 L 46 -330 L 56 -170 L -56 -170 Z" fill="{RED}" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="-34" y="-310" width="68" height="34" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' + text(0, -286, "GABI", 20, INK, 900)) + extra
    o = _fig80(fid, x, y, s, who, mood, moods, arms, legs, extra, flip)
    if red:
        o = o.replace(f'<g id="{fid}-hd"><circle cx="0" cy="-432" r="{HEADR}" fill="#ffffff" stroke="{INK}" stroke-width="16"/>',
                      f'<g id="{fid}-hd"><circle cx="0" cy="-432" r="{HEADR}" fill="#ffffff" stroke="{INK}" stroke-width="16"/><circle id="{fid}-red" cx="0" cy="-432" r="{HEADR - 8}" fill="#F27272" opacity="0"/>', 1)
    return o


def market_bg(sign="KASSE 1", sid=None):
    """Supermarkt: Regale mit bunten Produkten, Fliesenboden, hängendes Kassenschild."""
    o = f'<rect x="-60" y="-300" width="1200" height="2400" fill="#F5F1E8"/>'
    for sx in (-40, 560):
        o += f'<rect x="{sx}" y="300" width="560" height="560" fill="#E3D6C3" stroke="{INK}" stroke-width="6"/>'
        for row in range(4):
            yy = 300 + 40 + row * 135
            o += f'<rect x="{sx}" y="{yy + 85}" width="560" height="14" fill="#B79F82" stroke="{INK}" stroke-width="4"/>'
            for k in range(7):
                c = ("#E5484D", "#3B82F6", "#F4C23E", "#4CAF7A", "#F06CB0", "#FF9F43", "#A29BFE")[(k + row * 2 + sx // 100) % 7]
                o += f'<rect x="{sx + 18 + k * 76}" y="{yy + 10 + (k % 2) * 12}" width="56" height="{75 - (k % 2) * 12}" rx="6" fill="{c}" stroke="{INK}" stroke-width="4"/>'
    o += (f'<rect x="-60" y="{FLOOR}" width="1200" height="900" fill="#D9DEE3"/>'
          + "".join(f'<line x1="{x}" y1="{FLOOR}" x2="{x - 120}" y2="{FLOOR + 400}" stroke="#C3CAD1" stroke-width="3"/>' for x in range(0, 1300, 140))
          + f'<line x1="-60" y1="{FLOOR + 70}" x2="1140" y2="{FLOOR + 70}" stroke="#C3CAD1" stroke-width="3"/>')
    if sign:
        o += (f'<line x1="760" y1="-100" x2="760" y2="120" stroke="{INK}" stroke-width="5"/><line x1="960" y1="-100" x2="960" y2="120" stroke="{INK}" stroke-width="5"/>'
              + g(sid or "sg", f'<rect x="700" y="120" width="320" height="100" rx="16" fill="#2F7DF6" stroke="{INK}" stroke-width="7"/>' + text(860, 190, sign, 54, "#ffffff", 900), 1))
    return o


def checkout(x0=520, x1=1040, kid="co", price=""):
    """Kasse seitlich: Tresen, Laufband (Streifen -bl bewegen sich), Kassenbildschirm (-pr)."""
    stripes = "".join(f'<line x1="{x}" y1="{FLOOR - 318}" x2="{x}" y2="{FLOOR - 292}" stroke="#5B616B" stroke-width="5"/>' for x in range(x0, x1 + 400, 40))
    return (f'<rect x="{x0}" y="{FLOOR - 300}" width="{x1 - x0}" height="300" rx="10" fill="#7FA7C9" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{x0}" y="{FLOOR - 322}" width="{x1 - x0 - 140}" height="34" rx="8" fill="#3A3F47" stroke="{INK}" stroke-width="6"/>'
            f'<clipPath id="{kid}-clip"><rect x="{x0}" y="{FLOOR - 322}" width="{x1 - x0 - 140}" height="34"/></clipPath>'
            f'<g clip-path="url(#{kid}-clip)"><g id="{kid}-bl">{stripes}</g></g>'
            f'<rect x="{x1 - 130}" y="{FLOOR - 380}" width="110" height="80" rx="10" fill="#E9EEF3" stroke="{INK}" stroke-width="6"/>'
            f'<line x1="{x1 - 75}" y1="{FLOOR - 380}" x2="{x1 - 75}" y2="{FLOOR - 470}" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{x1 - 150}" y="{FLOOR - 560}" width="150" height="90" rx="10" fill="#1F2937" stroke="{INK}" stroke-width="6"/>'
            + g(f"{kid}-pr", text(x1 - 75, FLOOR - 502, price, 34, "#7CF29A", 900), 1))


def milk(x, y, s=1.0, gid=None, op=1):
    o = (f'<g transform="translate({x},{y}) scale({s})"><path d="M -30 0 L -30 -110 L -18 -140 L 18 -140 L 30 -110 L 30 0 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="-30" y="-80" width="60" height="44" fill="#2F7DF6"/><path d="M -30 -80 L 30 -80" stroke="{INK}" stroke-width="5"/>' + text(0, -50, "MILCH", 14, "#ffffff", 900) + '</g>')
    return g(gid, o, op) if gid else o


def eggs(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-30" width="120" height="40" rx="8" fill="#C9B89A" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<ellipse cx="{-40 + k * 27}" cy="-36" rx="13" ry="17" fill="#FFF7E6" stroke="{INK}" stroke-width="4"/>' for k in range(4)) + '</g>')


def cart2(gid, x, y, s=1.0, n=14, op=1):
    """Einkaufswagen (Gitter) mit Produktberg (-it). (x,y) = Boden unter den Rädern, Griff links."""
    cols = ("#E5484D", "#3B82F6", "#F4C23E", "#4CAF7A", "#F06CB0", "#FF9F43", "#A29BFE", "#55EFC4")
    items = "".join(f'<rect class="{gid}-i" x="{30 + (k % 5) * 44}" y="{-250 - (k // 5) * 46 - (k % 2) * 8}" width="40" height="44" rx="6" fill="{cols[k % 8]}" stroke="{INK}" stroke-width="4"/>' for k in range(n))
    grid = "".join(f'<line x1="{x0}" y1="-200" x2="{x0 + 10}" y2="-70" stroke="#8A96A3" stroke-width="4"/>' for x0 in range(40, 260, 30))
    o = (f'<g transform="translate({x},{y}) scale({s})"><g id="{gid}-it">{items}</g>'
         f'<path d="M 20 -210 L 280 -210 L 250 -70 L 50 -70 Z" fill="#DDE6EE" fill-opacity=".55" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>{grid}'
         f'<path d="M 20 -210 L -20 -260 L -50 -260" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
         f'<path d="M 50 -70 L 60 -30 L 240 -30" stroke="{INK}" stroke-width="7" fill="none"/>'
         f'<circle cx="80" cy="-14" r="16" fill="{INK}"/><circle cx="220" cy="-14" r="16" fill="{INK}"/></g>')
    return g(gid, o, op)


def counter_box(gid, x, y, label, gids_vals, w=330, col=INK, op=1):
    """Zähler-Kasten (wie Referenz „25 Autos“): Zahlen als einzeln umschaltbare Gruppen."""
    o = f'<rect x="{x - w / 2}" y="{y - 95}" width="{w}" height="190" rx="22" fill="#ffffff" stroke="{INK}" stroke-width="7"/>' + text(x, y + 70, label, 40, INK, 900)
    o += "".join(g(f"{gid}-{k}", text(x, y + 10, str(v), 96, col, 900), 1 if k == 0 else 0) for k, v in enumerate(gids_vals))
    return g(gid, o, op)


def count_up(gid, n, t0, t1):
    step = (t1 - t0) / max(1, n - 1)
    for k in range(1, n):
        tt = t0 + k * step
        hide(f"#{gid}-{k - 1}", tt); show(f"#{gid}-{k}", tt)


def thought(gid, x, y, inner, s=1.0, op=0):
    return g(gid, _st.cloud(x, y, s, inner), op)


def stars(gid, x, y, op=0):
    return g(gid, "".join(f'<path d="M {x + dx} {y + dy - 18} l 6 12 l 13 2 l -10 9 l 3 13 l -12 -7 l -12 7 l 3 -13 l -10 -9 l 13 -2 Z" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
                          for dx, dy in ((-60, 0), (0, -30), (60, 0))), op)


def bighead(gid, x, y, s, who, moods, mood, red=False):
    faces = "".join(f'<g id="{gid}-f-{m}" opacity="{1 if m == mood else 0}">{face(m, 0, 0, INK, 1.25)}</g>' for m in moods)
    rr = f'<circle id="{gid}-red" cx="0" cy="0" r="{HEADR - 6}" fill="#F27272" opacity="0"/>' if red else ""
    return f'<g id="{gid}"><g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="0" r="{HEADR}" fill="#ffffff" stroke="{INK}" stroke-width="{16 / s * 1.6:.1f}"/>{rr}{faces}{acc(who, 0)}</g></g>'


def red_on(fid, t, d=.3):
    tw(f'tl.to("#{fid}-red",{{opacity:1,duration:{d}}},{t:.3f});')


def run_legs(fid, t0, t1, per=.16):
    n = max(1, int((t1 - t0) / per))
    tw(f'tl.to("#{fid}-lg",{{skewX:22,transformOrigin:"50% 100%",duration:{per / 2:.2f},yoyo:true,repeat:{2 * n - 1},ease:"none"}},{t0:.3f});')


# ================= SZENEN =================
t_vor = S(2); t_k1 = S(3); t_eil = S(5); t_200 = S(6); t_scan = E(6) + .05; t_15 = S(7)
t_k2 = S(8); t_weg = S(10); t_wait = S(11) - .1; t_m1 = S(13) - .3; t_kasse2 = S(14); t_run = S(15) - .15
t_first = S(17) - .4; t_endl = S(18); t_slide = S(19) - .5; t_mit = S(21); t_mama = S(22) - .2; t_kmama = S(24) - .15
t_rev = S(25) - .15; t_back = S(26) - .2; t_milch = S(27); t_free = S(28) - .25; t_oma = S(29) - .25; t_ganz = S(30); t_probier = S(31)
t_whack = S(32) - .35; t_aua = S(32); t_idee = S(33)

# H – Hook: Frame 0 = Titel „ER DRÄNGELT VOR!!“ + Du mit Milch an der Kasse, Kevin rast schon mit vollem Wagen ins Bild
H = (market_bg(None) + checkout(560, 1060, "h1", "0,99 €") + milk(640, FLOOR - 322, .8)
     + g("h-t", f'<g transform="rotate(-4 540 170)">{text(540, 150, "ER DRÄNGELT", 92, "#ffffff", 900, extra=f"stroke=\"{INK}\" stroke-width=\"14\" paint-order=\"stroke\"")}'
               f'{text(540, 260, "VOR!!", 120, YEL, 900, extra=f"stroke=\"{INK}\" stroke-width=\"14\" paint-order=\"stroke\"")}</g>', 1)
     + fig("hd", 440, FLOOR, .82, "du", "smile", ("shock", "angry"), red=True)
     + g("h-kv", cart2("h-ct", 300, FLOOR, .8, 15) + fig("hk", 250, FLOOR, .8, "kev", "smug", ("happy",), arms="push"), 1)
     + bubble3("h-bb", 260, 560, "Sorry, Bro!", 40, COL["kev"]))
scene("h", 0, t_eil - .1, H, bg="#F5F1E8")
tw(f'tl.fromTo("#h-kv",{{x:-420}},{{x:-170,duration:{t_vor - .2:.2f},ease:"none"}},0);')
tw(f'tl.to("#hk",{{y:-10,duration:.1,yoyo:true,repeat:{int(t_vor / .2) * 2 + 1},ease:"sine.inOut"}},0);')
tw(f'tl.to("#h-kv",{{x:110,duration:.45,ease:"power2.out"}},{t_vor + .1:.3f});')
tw(f'tl.to("#hd",{{x:-330,duration:.4,ease:"power2.out"}},{t_vor + .2:.3f});')
face_set("hd", "smile", "shock", t_vor + .2); face_set("hd", "shock", "angry", t_k1 + .6); red_on("hd", t_k1 + .6)
pop("#h-bb", t_k1 - .05, key=True); face_set("hk", "smug", "happy", t_k1)
tw(f'tl.to("#h1-bl",{{x:-40,duration:.5,repeat:{int(t_eil / .5)},ease:"none"}},0);')

# CA – Detail Wagen: Produktberg, Zähler 0 → 200
CA = (market_bg(None) + cart2("ca-ct", 230, FLOOR + 120, 2.1, 30)
      + counter_box("ca-n", 820, 420, "TEILE", [0, 12, 37, 64, 99, 128, 151, 177, 200], 330, RED))
scene("ca", t_eil - .1, t_scan, CA, bg="#F5F1E8")
tw(f'tl.from(".ca-ct-i",{{y:-300,opacity:0,duration:.25,stagger:.05,ease:"back.out(1.6)"}},{t_eil:.3f});')
count_up("ca-n", 9, t_200 - .1, t_200 + 1.6)

# SC – Vogelperspektive: Kevin scannt, Schlange wächst auf 15 Leute (wie „25 Autos“ in der Referenz)
_qcols = ("#2F7DF6", "#E5484D", "#4CAF7A", "#F2C94C", "#D9534F", "#8C7B6B", "#A29BFE", "#FF9F43")
SC = (f'<rect x="-60" y="-300" width="1200" height="2400" fill="#D9DEE3"/>'
      + "".join(f'<line x1="{x}" y1="-300" x2="{x}" y2="2100" stroke="#C3CAD1" stroke-width="3"/>' for x in range(0, 1100, 120))
      + "".join(f'<line x1="-60" y1="{y}" x2="1140" y2="{y}" stroke="#C3CAD1" stroke-width="3"/>' for y in range(0, 1800, 120))
      + f'<rect x="560" y="80" width="200" height="1150" rx="12" fill="#7FA7C9" stroke="{INK}" stroke-width="7"/><rect x="590" y="80" width="140" height="900" fill="#3A3F47"/>'
      + f'<rect x="300" y="120" width="230" height="300" rx="20" fill="#DDE6EE" stroke="{INK}" stroke-width="7"/>'
      + "".join(f'<rect x="{320 + (k % 4) * 50}" y="{140 + (k // 4) * 50}" width="40" height="40" rx="6" fill="{_qcols[k % 8]}" stroke="{INK}" stroke-width="3"/>' for k in range(20))
      + f'<circle cx="420" cy="500" r="52" fill="#ffffff" stroke="{INK}" stroke-width="9"/><rect x="368" y="474" width="104" height="22" rx="8" fill="{COL["kev"]}" stroke="{INK}" stroke-width="5"/>'
      + f'<circle cx="420" cy="640" r="46" fill="#ffffff" stroke="{INK}" stroke-width="9"/><path d="M 376 630 A 46 46 0 0 1 464 630 Z" fill="{COL["du"]}" stroke="{INK}" stroke-width="6"/>'
      + "".join(g(f"sc-p{k}", f'<circle cx="{420 + (k % 2) * 24 - 12}" cy="{760 + k * 64}" r="34" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
                  f'<path d="M {420 + (k % 2) * 24 - 46} {752 + k * 64} A 34 34 0 0 1 {420 + (k % 2) * 24 + 22} {752 + k * 64} Z" fill="{_qcols[k % 8]}" stroke="{INK}" stroke-width="4"/>', 0) for k in range(9))
      + counter_box("sc-n", 860, 520, "LEUTE", list(range(1, 16)), 300, INK)
      + "".join(g(f"sc-b{k}", text(660 + (k % 2) * 60, 300 + k * 70, "PIEP!", 40, RED, 900), 0) for k in range(6)))
scene("sc", t_scan, ST("Dann will") - .1, SC, bg="#D9DEE3")
for k in range(9):
    pop(f"#sc-p{k}", t_scan + .15 + k * .25, key=True)
count_up("sc-n", 15, t_scan + .15, min(t_15 + 1.0, t_k2 - .4))
for k in range(6):
    tw(f'tl.fromTo("#sc-b{k}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.15,yoyo:true,repeat:1}},{t_scan + .1 + k * .4:.3f});')

# EG – Kevin: „Ach warte! Eier vergessen!“ (Gedankenblase Eier) → rennt weg (Staubwolke)
EG = (market_bg("KASSE 1") + checkout(560, 1060, "eg1", "187,40 €")
      + cart2("eg-ct", 600, FLOOR, .8, 3)
      + g("eg-kv", fig("ek", 470, FLOOR, .82, "kev", "shock", ("smug",), arms="egg"), 1)
      + fig("ed", 200, FLOOR, .82, "du", "angry", ("dumb",), red=True)
      + thought("eg-th", 640, 520, eggs(640, 530, 1.1), 1.2)
      + g("eg-dust", "".join(f'<circle cx="{470 + dx}" cy="{FLOOR - 40 + dy}" r="{r}" fill="#E7E2D8" stroke="{INK}" stroke-width="5"/>' for dx, dy, r in ((-40, 0, 50), (20, -30, 60), (70, 10, 45), (-10, -70, 40))), 0)
      + g("eg-sl", "".join(f'<line x1="{560 + k * 10}" y1="{FLOOR - 380 + k * 60}" x2="{760 + k * 10}" y2="{FLOOR - 380 + k * 60}" stroke="#9AA4B2" stroke-width="9" stroke-linecap="round"/>' for k in range(5)), 0))
scene("eg", t_k2 - .2, t_wait, EG, bg="#F5F1E8")
tw('tl.set("#ed-red",{opacity:1},0);')
pop("#eg-th", t_k2 + .3, key=True)
hide("#eg-th", t_weg - .1); tw(f'tl.to("#eg-kv",{{x:900,duration:.35,ease:"power2.in"}},{t_weg:.3f});')
pop("#eg-dust", t_weg + .05); pop("#eg-sl", t_weg); tw(f'tl.to("#eg-dust",{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.8}},{t_weg + .4:.3f});')
face_set("ed", "angry", "dumb", t_weg + .3)

# WT – alle warten: Reihe wütender Köpfe, jeder denkt an Eier, Uhr tickt
WT = (market_bg(None) + clock2("wtc", 880, 300, 80, 4, 10)
      + bighead("wt0", 180, 900, 1.35, "du", ("angry",), "angry", red=True) + bighead("wt1", 420, 920, 1.2, "p1", ("angry",), "angry", red=True)
      + bighead("wt2", 640, 940, 1.1, "p2", ("angry",), "angry", red=True) + bighead("wt3", 860, 960, 1.0, "p3", ("angry",), "angry", red=True)
      + "".join(thought(f"wt-t{k}", x, 640 + k * 20, f'<ellipse cx="{x}" cy="{634 + k * 20}" rx="26" ry="34" fill="#FFF7E6" stroke="{INK}" stroke-width="5"/>', .6) for k, x in enumerate((210, 450, 670, 880))))
scene("wt", t_wait, ST("Die Oma") - .1, WT, bg="#F5F1E8")
for k in range(4):
    tw(f'tl.set("#wt{k}-red",{{opacity:1}},{t_wait:.3f});')
    pop(f"#wt-t{k}", S(12) - .1 + k * .12, key=True)
spin_hand("#wtc-m", 880, 300, t_wait + .1, t_m1 - t_wait - .2, 2)
tw(f'tl.to("#wt0,#wt1,#wt2,#wt3",{{x:4,duration:.06,yoyo:true,repeat:{int((t_m1 - t_wait) / .12)},stagger:.03}},{t_wait + .2:.3f});')

# K2 – Mama macht Kasse 2 auf (Schild leuchtet)
K2 = (market_bg("KASSE 2", "k2-sg") + fig("km", 870, FLOOR - 120, .8, "mama", "smile", ("happy",), arms="up") + checkout(300, 1060, "k2c", "")
      + g("k2-gl", "".join(f'<line x1="{860 + 190 * __import__("math").cos(a)}" y1="{170 + 120 * __import__("math").sin(a)}" x2="{860 + 240 * __import__("math").cos(a)}" y2="{170 + 150 * __import__("math").sin(a)}" stroke="{YEL}" stroke-width="10" stroke-linecap="round"/>' for a in (3.4, 3.9, 4.7, 5.5, 6.0, .3)), 0))
scene("k2", t_m1, t_run, K2, bg="#F5F1E8")
tw(f'tl.fromTo("#k2-sg",{{opacity:.25}},{{opacity:1,duration:.08,yoyo:true,repeat:5}},{t_m1 + .2:.3f});'); pop("#k2-gl", t_m1 + .7, key=True)
face_set("km", "smile", "happy", t_m1 + .2)

# RC – alle rennen los (Seitenansicht, Speedlines), Du vorne
RC = (market_bg("KASSE 2") + "".join(f'<line x1="-60" y1="{FLOOR - 60 - k * 90}" x2="1140" y2="{FLOOR - 60 - k * 90}" stroke="#ffffff" stroke-width="6" opacity=".6"/>' for k in range(4))
      + g("rc-g", fig("rd", 620, FLOOR, .78, "du", "focus", (), arms="point", legs="walk") + fig("r1", 380, FLOOR, .72, "p1", "angry", (), arms="point", legs="walk")
          + fig("r2", 180, FLOOR, .7, "p2", "angry", (), arms="point", legs="walk") + fig("r3", 0, FLOOR, .68, "p4", "angry", (), arms="point", legs="walk"), 1))
scene("rc", t_run, t_first, RC, bg="#F5F1E8")
tw(f'tl.fromTo("#rc-g",{{x:-500}},{{x:200,duration:{t_first - t_run:.2f},ease:"none"}},{t_run:.3f});')
for f_ in ("rd", "r1", "r2", "r3"):
    run_legs(f_, t_run, t_first); tw(f'tl.to("#{f_}",{{y:-16,duration:.08,yoyo:true,repeat:{int((t_first - t_run) / .16) * 2 - 1}}},{t_run:.3f});')

# FS – Du ist Erster an Kasse 2 („Endlich“, Herzchen) → Kevin rutscht mit Eiern davor → Wut-Kopf
FS = (market_bg("KASSE 2") + fig("fm", 900, FLOOR - 120, .74, "mama", "smile", ("angry", "shock")) + checkout(560, 1060, "fs", "")
      + milk(660, FLOOR - 322, .8, "fs-mk")
      + fig("fd", 440, FLOOR, .82, "du", "happy", ("shock", "angry"), red=True)
      + g("fs-h", "".join(f'<path d="M {x} {y} c -20 -26 -50 -4 0 30 c 50 -34 20 -56 0 -30 Z" fill="{RED}" stroke="{INK}" stroke-width="4"/>' for x, y in ((360, 420), (520, 380), (450, 300))), 0)
      + g("fs-kv", fig("fk", 520, FLOOR, .8, "kev", "smug", (), arms="egg", extra=f'<g transform="translate(90,-500)">{eggs(0, 0, 1.0)}</g>'), 1)
      + g("fs-sk", "".join(f'<line x1="{100 + k * 70}" y1="{FLOOR - 6}" x2="{160 + k * 70}" y2="{FLOOR - 6}" stroke="#9AA4B2" stroke-width="10" stroke-linecap="round"/>' for k in range(5)), 0))
scene("fs", t_first, t_mama, FS, bg="#F5F1E8")
tw(f'tl.set("#fs-kv",{{x:-900}},0);'); pop("#fs-h", t_endl - .1, key=True)
tw(f'tl.to("#fs-h",{{y:-30,duration:.5,yoyo:true,repeat:1}},{t_endl:.3f});')
tw(f'tl.to("#fs-kv",{{x:0,duration:.45,ease:"power3.out"}},{t_slide:.3f});'); pop("#fs-sk", t_slide + .1); tw(f'tl.to("#fs-sk",{{opacity:0,duration:.4}},{t_slide + .7:.3f});')
tw(f'tl.to("#fd",{{x:-240,duration:.35,ease:"power2.out"}},{t_slide + .3:.3f});'); hide("#fs-h", t_slide)
face_set("fd", "happy", "shock", t_slide + .3); face_set("fd", "shock", "angry", t_mit - .3); red_on("fd", t_mit - .3)
face_set("fm", "smile", "shock", t_mit)

# MM – Nahaufnahme Mama: „Kevin?! Drängelst du dich schon wieder vor?!“
MM = (f'<rect x="-60" y="-300" width="1200" height="2400" fill="#FDE3E2"/>' + bighead("mmh", 540, 700, 4.0, "mama", ("angry",), "angry", red=False)
      + g("mm-gl", f'<path d="M 440 640 l 30 -30 M 660 640 l 30 -30" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>', 0))
scene("mm", t_mama, t_kmama, MM, bg="#FDE3E2")
pop("#mm-gl", t_mama + .3, key=True); tw(f'tl.fromTo("#mmh",{{scale:.9,transformOrigin:"540px 700px"}},{{scale:1,duration:.3,ease:"back.out(2)"}},{t_mama:.3f});')

# KV – Nahaufnahme Kevin schrumpft: „Mama?!“
KV = (f'<rect x="-60" y="-300" width="1200" height="2400" fill="#E3F0FA"/>' + bighead("kvh", 540, 720, 3.6, "kev", ("panic",), "panic"))
scene("kv", t_kmama, t_rev, KV, bg="#E3F0FA")
tw(f'tl.to("#kvh",{{scale:.7,transformOrigin:"540px 720px",duration:.5,ease:"power2.in"}},{t_kmama + .2:.3f});')

# RV – „Die Kassiererin ist seine Mama.“: Familienfoto an der Kasse (Hintergrund-Gag), Zoom
RV = (market_bg("KASSE 2") + fig("rm", 940, FLOOR - 120, .74, "mama", "angry", ()) + checkout(560, 1060, "rv", "")
      + f'<g transform="rotate(-6 760 640)"><rect x="660" y="560" width="200" height="160" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
      + f'<rect x="676" y="576" width="168" height="110" fill="#F7E9CC"/>'
      + f'<g transform="translate(720,684) scale(.22)">{fig("pv1", 0, 0, 1, "mama", "happy", ())}</g><g transform="translate(800,684) scale(.17)">{fig("pv2", 0, 0, 1, "kev", "happy", ())}</g>'
      + text(760, 708, "MEIN KEVIN", 18, INK, 900) + '</g>'
      + fig("rk", 460, FLOOR, .8, "kev", "sad", (), arms="down")
      + fig("rd2", 220, FLOOR, .82, "du", "dumb", ("laugh",)))
scene("rv", t_rev, t_back, RV, bg="#F5F1E8")
face_set("rd2", "dumb", "laugh", S(25) + 1.0)

# BK – „Ab nach hinten! Und die Milch zahlst du!“: Mama zeigt, Kevin zahlt die Milch, schleicht weg
BK = (market_bg("KASSE 2") + fig("bm", 900, FLOOR - 120, .74, "mama", "angry", (), arms="point", flip=True) + checkout(560, 1060, "bk", "0,99 €")
      + g("bk-kv", fig("bkk", 520, FLOOR, .8, "kev", "sad", (), arms="push"), 1)
      + g("bk-co", "".join(f'<circle cx="{620 + k * 26}" cy="{FLOOR - 340}" r="14" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' for k in range(3)), 0)
      + fig("bd", 260, FLOOR, .82, "du", "smug", ()))
scene("bk", t_back, t_free, BK, bg="#F5F1E8")
pop("#bk-co", t_milch + .5, key=True)
tw(f'tl.to("#bk-kv",{{x:-700,duration:1.6,ease:"none"}},{t_milch + 1.0:.3f});')
tw(f'tl.to("#bkk",{{y:-8,duration:.12,yoyo:true,repeat:11}},{t_milch + 1.0:.3f});')

# FR – Milch umsonst: Du tanzt mit der Milch, „GRATIS“-Stempel, Herzen
FR = (market_bg(None) + g("fr-du", fig("frd", 540, FLOOR, 1.15, "du", "happy", (), arms="cheer", extra=f'<g transform="translate(120,-560)">{milk(0, 0, 1.0)}</g>'), 1)
      + stamp("fr-st", 540, 420, "GRATIS", 96, -8).replace('fill="none"', 'fill="#ffffff"', 1)
      + "".join(f'<path d="M {x} {y} c -20 -26 -50 -4 0 30 c 50 -34 20 -56 0 -30 Z" fill="{RED}" stroke="{INK}" stroke-width="4"/>' for x, y in ((200, 640), (880, 600), (820, 820), (260, 860))))
scene("fr", t_free, t_oma, FR, bg="#F5F1E8")
pop("#fr-st", S(28) + 1.4, key=True)
tw(f'tl.to("#fr-du",{{y:-40,rotation:4,transformOrigin:"50% 100%",duration:.25,yoyo:true,repeat:{int((t_oma - t_free) / .25)},ease:"sine.inOut"}},{t_free + .1:.3f});')

# OM – Schlange seitlich: Kevin läuft nach ganz hinten, drängelt bei der Oma → Handtasche → BAMM, Sterne
OM = (market_bg(None)
      + fig("q1", 1000, FLOOR, .72, "p1", "neutral", ()) + fig("q2", 860, FLOOR, .72, "p2", "neutral", ()) + fig("q3", 720, FLOOR, .72, "p3", "neutral", ())
      + fig("q4", 580, FLOOR, .72, "p4", "neutral", ())
      + g("om-oma", fig("oo", 340, FLOOR, .7, "oma", "smile", ("angry", "smug"), arms="swing" if False else "down"), 1)
      + g("om-sw", f'<g transform="translate(340,{FLOOR})"><g id="om-arm"><path d="M 0 -231 L 44 -175 L 80 -120" stroke="{INK}" stroke-width="{LWF * .7:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               f'<path d="M 60 -130 L 120 -130 L 130 -60 L 50 -60 Z" fill="#8E44AD" stroke="{INK}" stroke-width="6"/><path d="M 70 -130 Q 90 -160 110 -130" stroke="{INK}" stroke-width="6" fill="none"/></g></g>', 1)
      + f'<line x1="290" y1="{FLOOR}" x2="270" y2="{FLOOR - 160}" stroke="#8A5A3A" stroke-width="10" stroke-linecap="round"/>'
      + g("om-kv", fig("ok2", 1180, FLOOR + 30, .8, "kev", "smug", ("panic",), arms="down", legs="walk", flip=True), 1)
      + boom("om-bm", 520, 520, "BAMM!", 72, RED, -8) + stars("om-st", 120, FLOOR - 150))
scene("om", t_oma, ST("Am nächsten") - .1, OM, bg="#F5F1E8")
tw(f'tl.to("#om-kv",{{x:-700,duration:{t_probier - t_oma - .3:.2f},ease:"none"}},{t_oma + .2:.3f});')
run_legs("ok2", t_oma + .2, t_probier - .1, .2)
tw(f'tl.to("#om-kv",{{x:-760,duration:.35,ease:"power2.out"}},{t_probier + .2:.3f});')
face_set("oo", "smile", "angry", t_probier + .7); tw(f'tl.to("#oo-hd",{{rotation:8,transformOrigin:"50% 100%",duration:.2}},{t_probier + .7:.3f});')
tw(f'tl.to("#om-arm",{{rotation:-150,svgOrigin:"0 -231",duration:.25,ease:"power2.in"}},{t_whack - .25:.3f});')
tw(f'tl.to("#om-arm",{{rotation:0,svgOrigin:"0 -231",duration:.5}},{t_whack + .4:.3f});')
pop("#om-bm", t_whack, key=True); hide("#om-bm", t_whack + 1.1)
face_set("ok2", "smug", "panic", t_whack - .1)
tw(f'tl.to("#om-kv",{{x:-730,y:-180,rotation:-35,transformOrigin:"50% 100%",duration:.45,ease:"power2.out"}},{t_whack:.3f});')
tw(f'tl.to("#om-kv",{{y:-20,rotation:-90,transformOrigin:"50% 100%",duration:.45,ease:"bounce.out"}},{t_whack + .45:.3f});')
pop("#om-st", t_whack + .7, key=True); tw(f'tl.to("#om-st",{{rotation:360,svgOrigin:"120 {FLOOR - 150}",duration:2.5,ease:"none"}},{t_whack + .7:.3f});')
face_set("oo", "angry", "smug", t_idee)




# ===== Video 81 v4 (über 1 Minute, mehr Story): Kleingeld, Gutscheine, Testament, Loop-Ende =====
t_pay = ST("Dann will") - .1; t_abg = ST("Karte abgelehnt"); t_klein = ST("Also zahlt"); t_c87 = ST("Bei Cent"); t_vorne = ST("Von vorne")
t_cp = ST("Moment, Bro") - .1; t_ts = ST("Die Oma") - .1; t_nx = ST("Am nächsten") - .1; t_k1b = WA[-2]["s"]

# PAY – Kartenterminal „ABGELEHNT“ → Kleingeld, Cent-Zähler bis 87 → „VON VORNE“
_coins = "".join(f'<circle class="pay-c" cx="{560 + (k % 7) * 52}" cy="{FLOOR - 340 - (k // 7) * 30}" r="22" fill="{YEL if k % 3 else "#C9A227"}" stroke="{INK}" stroke-width="5"/>' for k in range(21))
PAY = (market_bg(None) + checkout(520, 1060, "pay", "187,40 €") + _coins
       + g("pay-t", f'<g transform="translate(300,620) rotate(-8)"><rect x="-120" y="-170" width="240" height="340" rx="30" fill="#2B2F36" stroke="{INK}" stroke-width="8"/>'
                    f'<rect x="-90" y="-140" width="180" height="110" rx="12" fill="#BFE3F5" stroke="{INK}" stroke-width="5"/>'
                    + g("pay-ok", text(0, -72, "Karte?", 34, INK, 900), 1) + g("pay-no", text(0, -72, "ABGELEHNT", 28, RED, 900), 0)
                    + "".join(f'<rect x="{-80 + (k % 3) * 60}" y="{-10 + (k // 3) * 50}" width="40" height="34" rx="8" fill="#5B616B"/>' for k in range(9))
                    + f'<rect id="pay-card" x="-60" y="-300" width="120" height="76" rx="10" fill="#2F7DF6" stroke="{INK}" stroke-width="6"/></g>', 1)
       + g("pay-x", f'<path d="M 230 520 L 370 660 M 370 520 L 230 660" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>', 0)
       + counter_box("pay-n", 790, 360, "CENT", [1, 9, 23, 41, 58, 72, 87], 300, INK, 0)
       + stamp("pay-st", 790, 620, "VON VORNE", 70, -8).replace('fill="none"', 'fill="#ffffff"', 1)
       + bighead("pay-du", 150, 1080, 1.0, "du", ("angry",), "angry", red=True))
scene("pay", t_pay, t_cp, PAY, bg="#F5F1E8")
tw(f'tl.set("#pay-du-red",{{opacity:1}},{t_pay:.3f});')
tw(f'tl.fromTo("#pay-card",{{y:0}},{{y:120,duration:.4,ease:"power2.in"}},{t_pay + .2:.3f});'); tw(f'tl.to("#pay-card",{{opacity:0,y:-60,duration:.25}},{t_abg - .3:.3f});')
hide("#pay-ok", t_abg); show("#pay-no", t_abg); pop("#pay-x", t_abg + .1, key=True)
tw(f'tl.to("#pay-t",{{x:-420,duration:.35,ease:"power2.in"}},{t_klein - .2:.3f});'); hide("#pay-x", t_klein - .2)
tw(f'tl.from(".pay-c",{{y:-260,opacity:0,duration:.25,stagger:.06,ease:"bounce.out"}},{t_klein:.3f});')
pop("#pay-n", t_klein + .6, key=True); count_up("pay-n", 7, t_klein + .7, t_c87 + .9)
pop("#pay-st", t_vorne, key=True); hide("#pay-n-6", t_vorne + .3); show("#pay-n-0", t_vorne + .3)
tw(f'tl.to("#pay-du",{{x:6,duration:.05,yoyo:true,repeat:11}},{t_vorne:.3f});')

# CP – „Moment, Bro! Ich hab noch Gutscheine!“: Kevin hält Gutscheinrolle hoch, sie rollt bis zum Boden aus
CP = (market_bg(None) + fig("cpk", 380, FLOOR, 1.0, "kev", "happy", (), arms="up")
      + g("cp-r", f'<rect x="420" y="{FLOOR - 640}" width="110" height="60" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="6"/>', 1)
      + g("cp-strip", f'<rect id="cp-s" x="440" y="{FLOOR - 590}" width="70" height="700" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
          + "".join(f'<line x1="440" y1="{FLOOR - 560 + k * 70}" x2="510" y2="{FLOOR - 560 + k * 70}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>' + text(475, FLOOR - 575 + k * 70, "-10%", 18, RED, 900) for k in range(10)), 1)
      + bighead("cp-du", 830, 760, 1.6, "du", ("angry",), "angry", red=True)
      + g("cp-w", text(830, 520, "…", 90, INK, 900), 1))
scene("cp", t_cp, t_k2 - .2, CP, bg="#F5F1E8")
tw(f'tl.set("#cp-du-red",{{opacity:1}},{t_cp:.3f});')
tw(f'tl.fromTo("#cp-s",{{scaleY:0,transformOrigin:"50% 0%"}},{{scaleY:1,duration:1.0,ease:"bounce.out"}},{t_cp + .5:.3f});')
tw(f'tl.fromTo("#cp-strip line,#cp-strip text",{{opacity:0}},{{opacity:1,duration:.1,stagger:.08}},{t_cp + .6:.3f});')

# TS – Oma schreibt ihr Testament (Warten eskaliert)
TS = (market_bg(None) + fig("tso", 420, FLOOR, 1.0, "oma", "sad", (), arms="both")
      + f'<g transform="rotate(-6 650 700)"><rect x="520" y="520" width="260" height="340" rx="8" fill="#FFF7E6" stroke="{INK}" stroke-width="7"/>'
      + text(650, 580, "TESTAMENT", 34, INK, 900) + "".join(f'<path d="M 545 {620 + k * 36} q 30 -10 60 0 t 60 0 t 60 0" stroke="#7A8090" stroke-width="4" fill="none"/>' for k in range(6))
      + '</g>' + f'<line x1="560" y1="760" x2="640" y2="680" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
      + clock2("tsc", 880, 330, 80, 9, 0) + g("ts-sw", "".join(f'<path d="M {x} {y} q 8 14 0 20 q -8 -6 0 -20 Z" fill="#7CC4FF" stroke="{INK}" stroke-width="3"/>' for x, y in ((330, 480), (510, 470))), 0))
scene("ts", t_ts, t_m1, TS, bg="#F5F1E8")
spin_hand("#tsc-m", 880, 330, t_ts, t_m1 - t_ts, 3); pop("#ts-sw", t_ts + .6, key=True)

# NX – Loop: „Am nächsten Tag. Gleiche Kasse. Gleiche Milch.“ → Kevin rollt wieder an: „Sorry, Bro. Ich hab's eilig!“
NX = (market_bg(None) + checkout(560, 1060, "nx1", "0,99 €") + milk(640, FLOOR - 322, .8)
      + g("nx-l", f'<rect x="180" y="110" width="720" height="130" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="8"/>' + text(540, 200, "AM NÄCHSTEN TAG", 64, INK, 900), 1)
      + fig("nxd", 440, FLOOR, .82, "du", "smile", ("shock", "angry"), red=True)
      + g("nx-kv", cart2("nx-ct", 300, FLOOR, .8, 15) + fig("nxk", 250, FLOOR, .8, "kev", "happy", (), arms="push"), 1)
      + bubble3("nx-bb", 260, 560, "Sorry, Bro!", 40, COL["kev"]))
scene("nx", t_nx, TOTAL, NX, bg="#F5F1E8")
tw(f'tl.set("#nx-kv",{{x:-700}},0);')
tw(f'tl.to("#nx-kv",{{x:110,duration:.5,ease:"power2.out"}},{t_k1b - .55:.3f});'); tw(f'tl.to("#nxd",{{x:-330,duration:.4,ease:"power2.out"}},{t_k1b - .45:.3f});')
face_set("nxd", "smile", "shock", t_k1b - .45); face_set("nxd", "shock", "angry", t_k1b + .5); red_on("nxd", t_k1b + .5)
pop("#nx-bb", t_k1b - .05, key=True)

# ================= KAMERA / EFFEKTE =================
FX = {"hit": [], "whoosh": [], "riser": []}


def sc_at(t):
    for sid, t0, t1, *_ in SCENES:
        if t0 - 1e-6 <= t < t1:
            return sid
    return SCENES[-1][0]


def punch(t, s=1.15, origin="50% 45%", hold=.6, sid=None):
    sid = sid or sc_at(t)
    tw(f'tl.to("#pz-{sid}",{{scale:{s},transformOrigin:"{origin}",duration:.28,ease:"power2.out"}},{t:.3f});')
    if hold:
        tw(f'tl.to("#pz-{sid}",{{scale:1,duration:.6,ease:"sine.inOut"}},{t + hold:.3f});')


def pan(t, dur, s, origin, sid=None):
    sid = sid or sc_at(t)
    tw(f'tl.to("#pz-{sid}",{{scale:{s},transformOrigin:"{origin}",duration:{dur:.2f},ease:"power2.inOut"}},{t:.3f});')


def shake(t, a=18, sid=None):
    sid = sid or sc_at(t)
    seq = ((-a, a * .5), (a * .9, -a * .6), (-a * .6, a * .4), (a * .35, -a * .2), (0, 0))
    for k, (x, y) in enumerate(seq):
        tw(f'tl.to("#sh-{sid}",{{x:{x:.0f},y:{y:.0f},duration:.05,ease:"none"}},{t + k * .05:.3f});')


def flash(t, col="#ffffff", a=.75):
    tw(f'tl.set("#flash",{{backgroundColor:"{col}"}},{t:.3f});tl.fromTo("#flash",{{opacity:{a}}},{{opacity:0,duration:.28,ease:"power2.out",immediateRender:false}},{t:.3f});')


tw('tl.set("#flash",{opacity:0},0);')
_orig = ("50% 40%", "50% 60%", "40% 50%", "60% 45%")
for k, (sid, t0, t1, *_r) in enumerate(SCENES):
    d = max(.3, min(t1, TOTAL) - t0)
    tw(f'tl.fromTo("#cam-{sid}",{{scale:1}},{{scale:1.05,transformOrigin:"{_orig[k % 4]}",duration:{d:.2f},ease:"none"}},{t0:.3f});')
    if k:
        tw(f'tl.fromTo("#pz-{sid}",{{scale:{1.08 if k % 2 else .94},transformOrigin:"50% 50%"}},{{scale:1,duration:.45,ease:"power2.out"}},{t0:.3f});')
        FX["whoosh"].append(round(t0 - .06, 3))
# Kameraführung Video 81: Punch auf Sprecher, Detail-Zooms, Wackler bei Aufprall
punch(t_vor + .2, 1.18, "40% 70%", .8); punch(t_k1, 1.3, "28% 55%", 1.0)
punch(t_k2 + .1, 1.25, "45% 60%", .9); shake(t_weg + .05, 8)
punch(S(13) + .2, 1.15, "80% 30%", .9)
punch(t_slide + .4, 1.25, "45% 65%", .9); shake(t_slide + .45, 8)
punch(S(26) + .1, 1.2, "80% 55%", .8)
punch(t_probier + .5, 1.3, "30% 65%", 1.4); shake(t_whack, 18)
punch(t_abg + .1, 1.2, "28% 40%", .7); shake(t_vorne, 8); punch(t_cp + .3, 1.15, "40% 55%", .8); punch(t_k1b, 1.25, "28% 55%", 1.0)
json.dump(FX, open(os.path.join(HERE, "assets/fx.json"), "w"))

# ================= UNTERTITEL (Satz für Satz, Farbe je Sprecher) =================
SUBCOL = {"N": "#ffffff", "K": "#FF8C8C", "L": "#FFB0DC", "D": "#8CCBFF", "M": "#FFC46B"}
subs = []
for k, w in enumerate(WA):
    nxt = WA[k + 1]["s"] if k + 1 < len(WA) else TOTAL
    end = nxt if (nxt - w["e"] < .6 or k + 1 == len(WA)) else w["e"] + .3
    subs.append(f'<div id="sub{k}" class="clip sub" style="color:{SUBCOL[w["spk"]]}" data-start="{w["s"]:.3f}" data-duration="{end - w["s"]:.3f}" data-track-index="9">{html.escape(re.sub(r"\b(B)astard", r"\1*stard", re.sub(r"\b(W)ichser", r"\1*chser", w["t"])))}</div>')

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
    <title>Er drängelt vor</title>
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
