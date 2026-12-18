#!/usr/bin/env python3
"""THE LAST NIGHT · 20 KAMMERN · Serie „m07“ Folge 2 „GEH LEISE“  (gebaut nach DREHBUCH.md)

Monster aus der Kontinuität: THE CRAWLER (K-08) – Cliffhanger von Folge 1 („KAMMER 8 IST OFFEN“).
Gegenstand echt gezogen (draw20.py --series m07 --episode 2, secrets.SystemRandom, db20/draws20.json): SEHERKUGEL (ITEM 17).
Keine Sonder-Kombination: die Kugel wirkt mit ihrer Grundfunktion – sie zeigt zweimal einen möglichen nächsten Verlauf.
Die Lösung (er ist blind: leise gehen) kommt aus der Umgebung (Schuhe + Zettel am Weg).
Die Auswahl scrollt über alle 20 Kammern (K-07 ist leer und zerbrochen) und endet auf K-08.

Run:  python3 build.py [episode.json|episode_B.json] [--mix]   ->  index.html (+ assets/mix.m4a)
Alle Zeiten sind FILMZEIT (eine Sprachaufnahme vo_m07e2.mp3, Stücke in VO_R / VO platziert).
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
SERIE = HERE.parent / "_serie"
sys.path.insert(0, str(SERIE))
sys.path.insert(0, str(SERIE / "db20"))
import kit as K            # noqa: E402
import cast as C           # noqa: E402
import forest as Fo        # noqa: E402
import beasts as B         # noqa: E402
import beast_motion as BM  # noqa: E402
import relics as R         # noqa: E402
import kammern as KM       # noqa: E402
import db20 as D           # noqa: E402
import draw20 as DR        # noqa: E402
import outcast as O        # noqa: E402


def TM(t):                 # Filmzeit = Bauzeit (keine Verschiebung in dieser Folge)
    return round(t, 3)


class raw:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


at, tween, flicker, shake, scene, overlay, flash, blackout, uid = (K.at, K.tween, K.flicker, K.shake, K.scene,
                                                                  K.overlay, K.flash, K.blackout, K.uid)
svg, TICKS = K.svg, K.TICKS


def loop(*a, **kw):
    """Schleifen erst ab ihrem Start rendern"""
    kw.setdefault("late", True)
    K.loop(*a, **kw)


W, H, RED, INK, GREEN, VIGN = K.W, K.H, K.RED, K.INK, K.GREEN, K.VIGN
WGC = KM.ACC["weeping_girl"]      # Geisterblau (K-07, Folge 1)
CRC = KM.ACC["crawler"]           # Glühorange des Crawlers
ORB = "#b07cff"                   # Violett der Seherkugel
LAMP = "#fff1b8"
# [FB 18.12.] Monster nicht in Zahlenreihenfolge: Das Monster der nächsten Folge ist echt gezogen (draws20.json, Folge 3)
_NX = json.load(open(HERE.parent / "_serie" / "db20" / "draws20.json"))["series"]["m07"]["episodes"]["3"]["monster"]
NXM = D.MONSTERS[_NX]
NXK = int(NXM["kammer"].split("-")[1])
NXC = KM.ACC[_NX]
ORANGE = "#e86a1e"
WARN = "#ffb020"
TEAR = "#0a0b10"

# ----------------------------------------------------------------- Gegenstand in der Hand
_ITEM0 = C.item
C.item = lambda kind, p: R.draw(kind, p) if kind in R.FUNCS else _ITEM0(kind, p)

# ----------------------------------------------------------------- Folgen-Zustand (fest, nie neu gefragt)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STATE_FILE = HERE / (ARGS[0] if ARGS else "episode.json")
STATE = json.loads(STATE_FILE.read_text())
DRAW = DR.load()["series"][STATE["series"]]["episodes"][str(STATE["episode"])]
if (STATE["monster"], STATE["item"]) != (DRAW["monster"], DRAW["item"]):
    raise SystemExit(f"episode.json ({STATE['monster']} + {STATE['item']}) passt nicht zum gespeicherten Zustand "
                     f"({DRAW['monster']} + {DRAW['item']}). Gezeigt = erzählt.")
MON, ITEM = STATE["monster"], STATE["item"]
if (MON, ITEM) != ("crawler", "seer_orb"):
    raise SystemExit("Dieser Build gehört zu Serie m07 Folge 2 (crawler + seer_orb).")
PATH = STATE["path"]                       # quiet = Schuhe aus und leise gehen (SUCCESS), run = rennen (FAILED)
M, IT = D.MONSTERS[MON], D.ITEMS[ITEM]
TI = KM.ORDER.index(MON)                    # 7 = K-08
TE = KM.ORDER.index("weeping_girl")         # 6 = K-07, seit Folge 1 leer
assert D.combo(MON, ITEM) is None          # keine Sonder-Kombination: nur die Grundfunktion (Blick in den nächsten Moment)

# ----------------------------------------------------------------- Sprachplatzierung (Take von, Take bis, Filmstart, Filter)
RAW = json.load(open(HERE / "assets" / "words_m07e2.json"))["words"]
# [FB 18.12.] Pause nach „Neunzehn sind noch zu.“ war zu lang (2,2 s): alles danach SH Sekunden früher (jetzt ca. 0,75 s Pause)
SH = 1.6
VO_R = [(0.05, 3.75, 0.20, ""), (3.80, 6.60, 6.00 - SH, ""), (6.65, 7.90, 9.90 - SH, ""), (7.95, 10.0, 12.55 - SH, ""),
        (10.10, 15.30, 14.60 - SH, "")]
_COMMON = [(a, b, round(f - SH, 2), x) for a, b, f, x in
           [(15.30, 22.62, 20.55, ""), (22.62, 27.70, 28.05, ""), (27.70, 30.20, 33.45, ""),
            (30.20, 35.72, 36.15, ""), (35.72, 40.00, 41.85, "")]]
DEC_END = 46.2 - SH                            # Ende der Entscheidungsfrage; danach 3-2-1
D1 = round(DEC_END + 2.7, 2)               # Folge der Entscheidung beginnt
if PATH == "quiet":
    VO = _COMMON + [(40.00, 51.45, D1 + 0.1, "")]     # endet nach „ein letztes Mal.“
    END0 = round(D1 + 0.1 + 52.95 - 40.00 + 0.25, 2)
else:
    VO = _COMMON + [(52.95, 57.30, D1 + 0.1, "")]
    END0 = round(D1 + 0.1 + 57.30 - 52.95 + 2.2, 2)
CTA0 = round(END0 + (4.4 if PATH == "quiet" else 3.4), 2)   # SUCCESS: 1 s länger, damit die Zeile zur nächsten Kammer lesbar ist
VO.append((57.40, 60.55, CTA0 + 0.25, ""))
TOTAL = round(CTA0 + 0.25 + 3.15 + 0.9, 2)


def _words(vo):
    out, tag = [], False
    for w in RAW:
        if w["text"].startswith("["):        # Regie-Tag nie in die Untertitel ([FB])
            tag = True
        if tag:
            tag = not w["text"].endswith("]")
            continue
        for a, b, f, fx in vo:
            if a <= w["start"] < b:
                out.append(dict(w, fs=round(f + w["start"] - a, 3), fe=round(f + min(w["end"], b) - a, 3), fx=fx))
    return sorted(out, key=lambda w: w["fs"])


WORDS = _words(VO)
WORDS_R = _words(VO_R)


def _key(w):
    return w["text"].lower().strip('".,?!:…„“').rstrip(".")


def wt(text, after=0.0):
    """Filmzeit des ersten gesprochenen Worts `text` ab Filmzeit `after` (Geschichte)"""
    for w in WORDS:
        if w["fs"] >= after - 1e-6 and _key(w) == text.lower():
            return w["fs"]
    raise KeyError(text)


def wr(text, after=0.0):
    """wie wt, aber für den Anfang"""
    for w in WORDS_R:
        if w["fs"] >= after - 1e-6 and _key(w) == text.lower():
            return w["fs"]
    raise KeyError(text)


K.DEFS = K.DEFS.replace("</defs>", Fo.DEFS + "</defs>") if "fsky" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", (
    f'<radialGradient id="wgg"><stop offset="0" stop-color="{WGC}" stop-opacity=".75"/><stop offset="1" stop-color="{WGC}" stop-opacity="0"/></radialGradient>'
    f'<radialGradient id="lampg"><stop offset="0" stop-color="{LAMP}" stop-opacity=".6"/><stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>'
    f'<linearGradient id="beamg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{LAMP}" stop-opacity=".55"/><stop offset="1" stop-color="{LAMP}" stop-opacity=".08"/></linearGradient>'
    '<radialGradient id="alarmg"><stop offset="0" stop-color="#ff2a2a" stop-opacity=".6"/><stop offset="1" stop-color="#ff2a2a" stop-opacity="0"/></radialGradient>'
    f'<radialGradient id="orbg"><stop offset="0" stop-color="{ORB}" stop-opacity=".75"/><stop offset="1" stop-color="{ORB}" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="orangeg"><stop offset="0" stop-color="#ff8a2a" stop-opacity=".7"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>'
    '</defs>'), 1) if 'id="wgg"' not in K.DEFS else K.DEFS

WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


beat_f = beat


def hero(x, y, s, expr="neutral", item=True, back=False):
    return K.hero_at(x, y, s, expr, item=ITEM if item else None, back=back)


def pop(sel, t, origin="540 300", s0=1.7):
    tween(t, sel, 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": s0, "svgOrigin": origin}, opacity=1, scale=1)


def drops(p, pts, r=11, op=1.0):
    """schwarze Tränen-Tropfen am Boden mit kleinem Glanz (nur im Licht sichtbar); ids {p}d{k}"""
    return "".join(f'<g id="{p}d{k}" opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{r * 1.6:.0f}" ry="{r * 0.55:.0f}" fill="{TEAR}"/>'
                   f'<ellipse cx="{x - r * 0.4:.0f}" cy="{y - r * 0.15:.0f}" rx="{r * 0.4:.0f}" ry="{r * 0.15:.0f}" fill="#9fc4d8" opacity=".7"/></g>'
                   for k, (x, y) in enumerate(pts))


def fall_drop(sel_id, x, y0, y1, r=10):
    """ein fallender Tropfen (Gruppe id) – Animation mit drop_anim()"""
    return (f'<g id="{sel_id}" opacity="0"><path d="M{x},{y0 - r * 2.4} Q{x + r},{y0 - r * 0.2} {x},{y0 + r} Q{x - r},{y0 - r * 0.2} {x},{y0 - r * 2.4}z" fill="{TEAR}" stroke="#9fc4d8" stroke-width="2"/></g>'
            f'<ellipse id="{sel_id}s" cx="{x}" cy="{y1}" rx="{r * 1.8}" ry="{r * 0.6}" fill="none" stroke="#9fc4d8" stroke-width="3" opacity="0"/>')


def drop_anim(sel_id, t, y0, y1, dur=0.45):
    at(t, f"#{sel_id}", opacity=1, y=0)
    tween(t, f"#{sel_id}", dur, ease="power2.in", y=y1 - y0, late=True)
    at(t + dur, f"#{sel_id}", opacity=0)
    tween(t + dur, f"#{sel_id}s", 0.4, ease="power2.out", frm={"opacity": 0.9, "scale": 0.3, "transformOrigin": "50% 50%"}, opacity=0, scale=1.4)
    TICKS.append((round(t + dur, 3), "drip"))


def beam_mask(p, path_d, extra=""):
    """Dunkelheit mit ausgeschnittenem Lichtkegel: Gruppe {p}bm im Mask (Lichtkegel, startet unsichtbar), dunkle Fläche {p}dk"""
    return (f'<mask id="{p}mk" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
            f'<rect width="{W}" height="{H}" fill="#fff"/>'
            f'<g id="{p}bm" opacity="0"><path d="{path_d}" fill="#000" style="filter:blur(18px)"/>{extra}</g></mask>'
            f'<rect id="{p}dk" width="{W}" height="{H}" fill="#010204" opacity=".94" mask="url(#{p}mk)"/>'
            f'<path id="{p}bg" d="{path_d}" fill="url(#beamg)" opacity="0" style="mix-blend-mode:screen"/>')


def barefoot(svg_):
    """Held ohne Schuhe: die Schuhe der Figur werden hautfarben (Füße), die Sohlenlinie fällt weg"""
    sig = f'fill="{O.LIMB}" stroke="{O.INK}" stroke-width="2" stroke-linejoin="round"'
    assert svg_.count(sig) >= 2, "Schuh-Signatur nicht gefunden"
    return (svg_.replace(sig, f'fill="{O.SKIN}" stroke="{O.INK}" stroke-width="2" stroke-linejoin="round"')
            .replace('stroke="#2c2d36" stroke-width="3"', 'stroke="none" stroke-width="3"'))


def crawler_rise(p, x, ground, s, rot=0):
    """THE CRAWLER bricht aus dem Boden: Zeichnung in einer Klammer, die unter der Bodenlinie abschneidet.
    Bewegliche Gruppe {p}cr (startet versenkt), Rig-Präfix {p}C, Riss {p}ck, Erdbrocken {p}e0..7, Glühen {p}gw"""
    sink = round(1150 * s)
    dirt = "".join(f'<path id="{p}e{k}" d="M{x + dx},{ground} l14,-10 l12,8 l-6,14 l-16,2z" fill="#3a2c1c" stroke="{INK}" stroke-width="3" opacity="0"/>'
                   for k, dx in enumerate((-160, -110, -60, -10, 40, 90, 140, 180)))
    return (f'<g id="{p}gw" opacity="0"><ellipse cx="{x}" cy="{ground - 60}" rx="{520 * s + 160:.0f}" ry="{420 * s + 120:.0f}" fill="url(#orangeg)"/></g>'
            f'<clipPath id="{p}cc"><rect x="-400" y="-2400" width="1880" height="{ground + 2400}"/></clipPath>'
            f'<g clip-path="url(#{p}cc)"><g id="{p}cr" transform="translate(0,{sink})"><g transform="translate({x},{ground}) rotate({rot}) scale({s})">{B.draw(MON, p + "C")}</g></g></g>'
            f'<path id="{p}ck" d="M{x - 230},{ground} l60,-8 l40,12 l50,-14 l46,10 l40,-12 l60,10 l50,-8" stroke="#000" stroke-width="12" fill="none" opacity="0"/>'
            + dirt)


def rise_anim(p, t, dur=0.35, glow=True):
    """Boden bricht auf: Riss, Erdbrocken fliegen, der Crawler schießt hoch"""
    at(t - 0.15, f"#{p}ck", opacity=1)
    tween(t, f"#{p}cr", dur, ease="power3.out", y=0, late=True)
    if glow:
        tween(t, f"#{p}gw", 0.3, opacity=0.9, late=True)
    for k in range(8):
        rng = random.Random(k + 40)
        tween(t, f"#{p}e{k}", 0.8, ease="power2.out", frm={"opacity": 1, "x": 0, "y": 0},
              x=rng.uniform(-200, 200), y=rng.uniform(-460, -160), rotation=rng.uniform(-200, 200), opacity=0)


def sink_anim(p, t, s, dur=0.45):
    tween(t, f"#{p}cr", dur, ease="power2.in", y=round(1150 * s), late=True)
    tween(t, f"#{p}gw", dur, opacity=0, late=True)


def ripple(p, k, x, y, r=60, col=None):
    """Erschütterung im Boden: flacher Ring, id {p}r{k}"""
    return f'<ellipse id="{p}r{k}" cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.28:.0f}" fill="none" stroke="{col or CRC}" stroke-width="5" opacity="0"/>'


def ripple_anim(sel, t, s1=4.0, dur=0.9, op=0.85):
    tween(t, sel, dur, ease="power2.out", frm={"opacity": op, "scale": 0.3, "transformOrigin": "50% 50%"}, opacity=0, scale=s1)


def big_orb(p, cx, cy, s, inside=""):
    """Seherkugel groß (relics.seer_orb, Rig {p}o). Inhalt `inside` liegt IN der Glaskugel (Klammer, Gruppe {p}vs, startet unsichtbar).
    Gibt (svg, (Glasmitte x, y, Radius)). Glasrisse {p}gk0..3, Schein {p}ha."""
    ox, oy, r = cx, cy - 30 * s, 120 * s
    segs = (f"l{-r * 0.5:.0f},{-r * 0.3:.0f} l{-r * 0.3:.0f},{-r * 0.5:.0f}", f"l{r * 0.6:.0f},{-r * 0.1:.0f} l{r * 0.3:.0f},{-r * 0.5:.0f}",
            f"l{-r * 0.2:.0f},{r * 0.6:.0f} l{-r * 0.5:.0f},{r * 0.3:.0f}", f"l{r * 0.4:.0f},{r * 0.5:.0f} l{r * 0.1:.0f},{r * 0.4:.0f}")
    cracks = "".join(f'<path id="{p}gk{k}" d="M{ox:.0f},{oy:.0f} {d}" stroke="#f4eaff" stroke-width="{3 + s:.0f}" fill="none" '
                     f'stroke-dasharray="900" stroke-dashoffset="900"/>' for k, d in enumerate(segs))
    return ((f'<circle id="{p}ha" cx="{ox:.0f}" cy="{oy:.0f}" r="{r * 2.2:.0f}" fill="url(#orbg)" opacity=".35"/>'
             f'<g transform="translate({cx},{cy}) scale({s})">{R.draw(ITEM, p + "o")}</g>'
             f'<clipPath id="{p}oc"><circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r - 3 * s:.0f}"/></clipPath>'
             f'<g clip-path="url(#{p}oc)"><g id="{p}vs" opacity="0">{inside}</g></g>'
             f'<path d="M{ox + r * 0.25:.0f},{oy - r * 0.88:.0f} Q{ox + r * 0.85:.0f},{oy - r * 0.7:.0f} {ox + r * 0.88:.0f},{oy - r * 0.1:.0f} '
             f'Q{ox + r * 0.6:.0f},{oy - r * 0.6:.0f} {ox + r * 0.25:.0f},{oy - r * 0.78:.0f}z" fill="#fff" opacity=".3"/>' + cracks),
            (ox, oy, r))


def shoes(p, x, y, s=1.0, op=1.0):
    """ein ordentlich abgestelltes Paar schwarzer Turnschuhe, Gruppe {p}"""
    def one(X):
        return (f'<path d="M{X - 60 * s:.0f},{y} Q{X - 64 * s:.0f},{y - 36 * s:.0f} {X - 30 * s:.0f},{y - 42 * s:.0f} L{X + 6 * s:.0f},{y - 46 * s:.0f} '
                f'Q{X + 26 * s:.0f},{y - 26 * s:.0f} {X + 58 * s:.0f},{y - 18 * s:.0f} Q{X + 72 * s:.0f},{y - 8 * s:.0f} {X + 66 * s:.0f},{y} Z" '
                f'fill="#1d1f26" stroke="{INK}" stroke-width="{4 * s:.1f}" stroke-linejoin="round"/>'
                f'<rect x="{X - 62 * s:.0f}" y="{y - 8 * s:.0f}" width="{130 * s:.0f}" height="{10 * s:.0f}" rx="{4 * s:.0f}" fill="#d8d7dc" stroke="{INK}" stroke-width="{2 * s:.1f}"/>'
                + "".join(f'<path d="M{X - 18 * s + k * 10 * s:.0f},{y - 42 * s + k * 4 * s:.0f} l{12 * s:.0f},{6 * s:.0f}" stroke="#9aa0b0" stroke-width="{3 * s:.1f}"/>' for k in range(3)))
    return f'<g id="{p}" opacity="{op}">{one(x - 40 * s)}{one(x + 80 * s)}</g>'


def soil(p, y0, seed=3):
    """Erdreich unter der Bodenlinie: Schichten, Wurzeln, Steine"""
    rng = random.Random(seed)
    roots = "".join(f'<path d="M{x},{y0} q{rng.randint(-60, 60)},{rng.randint(80, 160)} {rng.randint(-40, 40)},{rng.randint(200, 360)}" stroke="#3a2a1a" stroke-width="{rng.randint(6, 14)}" fill="none" stroke-linecap="round"/>'
                    for x in (140, 330, 610, 820, 980))
    stones = "".join(f'<ellipse cx="{rng.randint(40, 1040)}" cy="{rng.randint(y0 + 80, 1880)}" rx="{rng.randint(14, 40)}" ry="{rng.randint(10, 24)}" fill="#2a2620" stroke="{INK}" stroke-width="3"/>'
                     for _ in range(16))
    return (f'<rect x="-100" y="{y0}" width="1280" height="{H - y0 + 100}" fill="#17110b"/>'
            f'<rect x="-100" y="{y0 + 220}" width="1280" height="{H - y0}" fill="#120d08"/>'
            f'<path d="M-100,{y0} H1180" stroke="#3a2c1c" stroke-width="12"/>' + roots + stones)


# ================================================================= 1–6  LABOR: Kammerwand -> schneller Scroll -> Stopp -> Ausbruch -> Nahaufnahme
# [FB 18.12.] Kein Durchzählen, keine 20 Einzelvorstellungen: die Kamera scrollt schnell über alle 20 Kammern (Schlangenlinie),
# wird langsamer, zögert, und bleibt plötzlich auf der gespeicherten Ziehung stehen. Danach sofort Rotlicht, Alarm, Risse, Ausbruch.
# Alles hier in FILMZEIT (with raw()).
TICKS_RAW, SFX_RAW = [], []
HOPS = {}
SC0 = 5.60 - SH                                   # Scroll beginnt („Das Licht springt.“)
STOP = round(wr("kammer", 9.0 - SH) - 0.05, 3)    # „Kammer acht.“ – hier bleibt die Kamera stehen
LAB_END = round(STOP + 0.62, 3)              # Schnitt in die Ausbruch-Kammer
TSH = round(wr("glas", 11.0 - SH) - 0.05, 3)      # „Dann springt das Glas.“
BO_END = 20.45 - SH                                # Ende Nahaufnahme / Abtauchen in den Boden -> Wald
SCROLL_S = 2.0                                # Kamera-Maßstab beim Scrollen: zwei Kammern im Bild


def wcam(t, sel, x, y, s, dur=0.0, ease="power2.inOut"):
    if dur <= 0:
        at(t, sel, x=x, y=y, scale=s)
    else:
        tween(t, sel, dur, ease=ease, x=x, y=y, scale=s, late=True)


def scroll_plan():
    """Weg der Kamera: einmal alle 20 Kammern (Schlangenlinie), dann von vorn bis zur gezogenen Kammer, immer langsamer;
    kurzes Zögern auf der Kammer davor, dann der Sprung auf das Ergebnis. Endpunkt = gespeicherte Ziehung (draws20.json)."""
    snake = [r * KM.COLS + (c if r % 2 == 0 else KM.COLS - 1 - c) for r in range(KM.ROWS) for c in range(KM.COLS)]
    pos = snake.index(TI)
    path = snake + snake[:pos + 1]
    t = SC0 + 0.4
    times, durs = [t], [0.4]
    for k in range(1, 20):                    # Durchgang 1: schnell, gleichmäßig
        t += 0.15; times.append(round(t, 3)); durs.append(0.15)
    t += 0.2; times.append(round(t, 3)); durs.append(0.2)   # zurück nach oben links
    n_slow = len(path) - 1 - 21               # Hops bis zur Kammer VOR dem Ergebnis
    span = (STOP - 0.42) - t
    r = 1.16
    base = span * (r - 1) / (r ** n_slow - 1)
    for j in range(n_slow):
        d = base * r ** j
        t += d; times.append(round(t, 3)); durs.append(round(d, 3))
    times.append(STOP); durs.append(0.14)     # plötzlicher Sprung auf das Ergebnis
    assert path[-1] == TI and len(times) == len(path)
    return path, times, durs


def b_lab():
    p = "LW"
    path, times, durs = scroll_plan()
    beat_f("lab", 0.0, SC0)
    beat_f("selection", SC0, LAB_END)
    wall = KM.wall(p, lit=True, dark=0.0)
    # Kontinuität Folge 1: K-07 ist leer, das Glas zerbrochen (Risse + Loch), LED rot
    ex, ey = KM.cell_xy(TE)
    gx, gy, gw, gh = ex + 14, ey + 30, KM.CW - 28, KM.CH - 82
    mx_, my_ = gx + gw / 2, gy + gh * 0.5
    broken = (f'<g id="{p}brk">'
              + "".join(f'<path d="M{mx_:.0f},{my_:.0f} {d}" stroke="#e8fff0" stroke-width="4" fill="none" opacity=".85"/>'
                        for d in ("l-40,-50 l20,-46 l-30,-40", "l50,-24 l24,-60", "l-60,20 l-30,60", "l20,70 l-24,60", "l70,40 l20,50"))
              + f'<path d="M{mx_ - 46:.0f},{my_ - 30:.0f} l30,-34 l40,10 l26,40 l-20,44 l-44,10 l-34,-30z" fill="#000" opacity=".7" stroke="#e8fff0" stroke-width="3"/>'
              f'<text x="{mx_:.0f}" y="{gy + gh - 18:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="{RED}" letter-spacing="3">LEER</text></g>')
    wall = wall[:wall.rindex("</g>")] + broken + "</g>"
    hud = (f'<g id="{p}hd" font-family="Montserrat" font-weight="900">'
           f'<rect x="36" y="150" width="250" height="56" rx="10" fill="#07080c" fill-opacity=".85" stroke="{RED}" stroke-width="3"/>'
           f'<circle id="{p}rec" cx="64" cy="178" r="10" fill="{RED}"/><text id="{p}clk6" x="86" y="190" font-size="30" fill="#fff">03:16 AM</text>'
           f'<text id="{p}clk7" x="86" y="190" font-size="30" fill="{RED}" opacity="0">03:17 AM</text></g>')
    inner = wall + f'<rect id="{p}bk" width="{W}" height="{H}" fill="#000" opacity="0"/>' + hud + VIGN
    with raw():
        sid = scene(0.0, LAB_END, inner, cam=None, bg="#05060a")
        cam, wd = f"#{sid}c", f"#{p}wd"
        at(0.0, wd, svgOrigin="0 0", smoothOrigin=False)      # Ursprung EINMAL setzen
        loop(0, LAB_END, f"#{p}rec", 0.5, {"opacity": 1}, {"opacity": 0.15}, ease="steps(1)")
        for i, key in enumerate(KM.ORDER):
            if i != TE:
                BM.life(key, f"{p}m{i}_", 0.0, LAB_END, seed=10 + i)
        at(0.0, f"#{p}mw{TE}", opacity=0)
        at(0.0, f"#{p}led{TE}", attr={"fill": RED})
        # „Kammer sieben ist leer.“ – roter Rahmen blitzt auf der leeren Kammer
        tle = wr("leer", 0.0)
        at(tle - 0.1, f"#{p}mk{TE}", opacity=1, attr={"stroke": RED})
        loop(tle - 0.1, tle + 1.2, f"#{p}mk{TE}", 0.2, {"opacity": 1}, {"opacity": 0.3}, ease="steps(1)")
        at(tle + 1.2, f"#{p}mk{TE}", opacity=0, attr={"stroke": "#ffd23a"})
        TICKS_RAW.append((round(tle - 0.1, 3), "beep"))
        # --- Bild 1: die ganze Wand, Lichter klacken Reihe für Reihe an
        at(0.0, f"#{p}bk", opacity=1)
        at(0.1, f"#{p}bk", opacity=0)
        for i in range(20):
            at(0.0, f"#{p}dk{i}", opacity=0.9)
        for r in range(KM.ROWS):
            tr = 0.12 + r * 0.13
            for c in range(KM.COLS):
                i = r * KM.COLS + c
                at(tr + c * 0.025, f"#{p}dk{i}", opacity=0.0)
                flicker(f"#{p}lt{i}", tr + c * 0.025, [(0, 0.2), (0.05, 1), (0.1, 0.5), (0.15, 1)])
            TICKS_RAW.append((round(tr, 3), "click"))
        SFX_RAW.append(("sfx_sting1.mp3", 0, None, 0.02, -4, ""))
        SFX_RAW.append(("sfx_bulb.mp3", 0, 2.0, 0.12, -10, ",afade=t=out:st=1.5:d=0.5"))
        tween(0.0, wd, SC0, ease="sine.inOut", frm={"x": 27, "y": 48, "scale": 0.95}, x=-16, y=-29, scale=1.03, late=False)
        # Uhr springt bei „Das Licht springt“ auf 03:17
        tz = wr("licht", 3.0) - 0.05
        at(tz, f"#{p}clk6", opacity=0)
        at(tz, f"#{p}clk7", opacity=1)
        SFX_RAW.append(("sfx_timestop.mp3", 0, None, tz, -8, ""))
        # --- Scroll: alle Kammern abgedunkelt, die Kammer unter der Kamera hell + gelber Rahmen
        for i in range(20):
            at(SC0, f"#{p}dk{i}", opacity=0.38)
        prev = None
        for k, (c, ta, d) in enumerate(zip(path, times, durs)):
            x, y, sc = KM.cam_cell(c, SCROLL_S, fy=880)
            ease = "power2.in" if k == 0 else ("none" if d < 0.17 else "power2.out")
            if k == len(path) - 1:
                ease = "power4.out"
            tween(ta - d, wd, d, ease=ease, x=x, y=y, scale=sc, late=True)
            if prev is not None and prev != c:
                at(ta - d * 0.5, f"#{p}mk{prev}", opacity=0)
                at(ta - d * 0.5, f"#{p}dk{prev}", opacity=0.38)
                at(ta - d * 0.5, f"#{p}led{prev}", attr={"fill": RED if prev == TE else "#2bd46a"})
            at(ta - d * 0.5, f"#{p}mk{c}", opacity=1)
            at(ta - d * 0.5, f"#{p}dk{c}", opacity=0)
            at(ta - d * 0.5, f"#{p}led{c}", attr={"fill": RED if c == TE else "#ffd23a"})
            TICKS_RAW.append((round(ta - d * 0.5, 3), "tick"))
            if d >= 0.16 and k < len(path) - 1 and c != TE:
                BM.react(KM.ORDER[c], f"{p}m{c}_", ta)
            prev = c
        # Zögern auf der Kammer davor: Kamera kriecht noch ein Stück weiter, als ob sie hier stehen bliebe
        c9 = path[-2]
        x9, y9, _ = KM.cam_cell(c9, SCROLL_S, fy=880)
        tween(times[-2], wd, STOP - 0.14 - times[-2], ease="sine.out", x=x9 - 70, late=True)
        # --- Stopp: Ergebnis rot, alle anderen dunkel, Suchlicht, Schlag
        at(STOP, f"#{p}mk{TI}", attr={"stroke": RED})
        at(STOP, f"#{p}led{TI}", attr={"fill": RED})
        at(STOP, f"#{p}sp{TI}", opacity=1)
        for i in range(20):
            if i != TI:
                tween(STOP, f"#{p}dk{i}", 0.25, ease="power2.out", opacity=0.86, late=True)
        loop(STOP, LAB_END, f"#{p}mk{TI}", 0.2, {"opacity": 1}, {"opacity": 0.45}, ease="steps(1)")
        flash(STOP, "#ffffff", 0.45, 0.16)
        shake(cam, STOP, 18, 6)
        BM.react(MON, f"{p}m{TI}_", STOP + 0.05)
        TICKS_RAW.append((STOP, "land"))
        SFX_RAW.append(("sfx_sting2.mp3", 0, None, STOP, -2, ""))
        x, y, s = KM.cam_cell(TI, 3.3, fy=980)
        wcam(STOP + 0.3, wd, x, y, s, LAB_END - STOP - 0.3, ease="power3.in")
        TICKS_RAW.append((round(STOP + 0.3, 3), "whoosh"))
    HOPS.update(seq=path, times=times)



def _head_in(x0, y0, w, h):
    """Kopfpunkt der gezogenen Kreatur in einer Kammer (x0, y0, w, h) – wie kammern.head_pt, für jede Größe"""
    u = w / KM.CW
    gx, gy, gw, gh = x0 + 14 * u, y0 + 30 * u, w - 28 * u, h - 82 * u
    base = y0 + h - 52 * u - 8 * u
    bw, bh = B.SIZE[MON]
    s = min(gw * 0.86 / bw, gh * 0.86 / bh)
    hx, hy = B.PIVOT[MON]["hd"]
    cx = gx + gw / 2 - B.CX.get(MON, 0) * s
    return cx + hx * s, base + (hy + (-bh - hy) * 0.45) * s, base


def b_reveal():
    """Spannung -> Rotlicht + Alarm -> Risse -> Glas springt -> er kriecht heraus, groß -> Nahaufnahme: keine Augen, Mandibeln, Fühler ->
    „Er spürt jeden Schritt im Boden“: er taucht in den Boden ab, Ringe laufen über den Hallenboden"""
    t0, t1 = LAB_END, BO_END
    tal = round(t0 + 0.5, 3)
    beat("reveal", t0, tal)
    beat("breakout", tal, t1)
    p = uid("RV")
    u = 740 / KM.CW
    cx0, cy0, cw, ch = 170, 330, 740, KM.CH * u
    gx, gy, gw, gh = cx0 + 14 * u, cy0 + 30 * u, cw - 28 * u, ch - 82 * u
    hx, hy, base = _head_in(cx0, cy0, cw, ch)
    cy_ = gy + gh * 0.45
    cracks = [f"M540,{cy_} l-80,-120 l40,-90 l-70,-110", f"M540,{cy_} l110,-60 l50,-150",
              f"M540,{cy_} l-150,50 l-80,150 l-110,40", f"M540,{cy_} l40,160 l-50,190",
              f"M540,{cy_} l200,-210 l120,-50", f"M540,{cy_} l190,120 l60,160"]
    shards, _ = K.shards(p, 540, cy_, n=26, seed=7)
    card = (f'<g id="{p}cd" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text id="{p}n0" x="540" y="196" font-size="30" letter-spacing="8" fill="#9aa0b0" opacity="0">KAMMER {M["kammer"]} · BEDROHUNG {"●" * M["bedrohung"]}{"○" * (5 - M["bedrohung"])}</text>'
            f'<text id="{p}n1" x="540" y="276" font-size="96" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">THE <tspan fill="{CRC}">CRAWLER</tspan></text></g>')
    info = (f'<g id="{p}if" opacity="0" font-family="Montserrat" font-weight="900">'
            f'<rect x="80" y="1290" width="920" height="180" rx="14" fill="#07080c" fill-opacity=".92" stroke="{CRC}" stroke-width="4"/>'
            f'<text x="110" y="1342" font-size="28" letter-spacing="3" fill="#9aa0b0">FÄHIGKEIT</text>'
            f'<text x="970" y="1342" text-anchor="end" font-size="28" letter-spacing="3" fill="#9aa0b0">SCHWÄCHE <tspan fill="{RED}" font-size="40">???</tspan></text>'
            f'<text x="110" y="1394" font-size="34" fill="#fff">SPÜRT JEDEN <tspan fill="{CRC}">SCHRITT</tspan> IM BODEN</text>'
            f'<text x="110" y="1442" font-size="34" fill="#fff">KOMMT DURCH <tspan fill="{RED}">SCHÄCHTE + DECKEN</tspan></text></g>')
    warn = (f'<g id="{p}wn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<rect x="110" y="150" width="860" height="140" rx="12" fill="#1a0a02" stroke="{WARN}" stroke-width="8"/>'
            f'<text x="540" y="206" font-size="30" letter-spacing="5" fill="{WARN}">WARNUNG · KAMMER {M["kammer"]}</text>'
            f'<text x="540" y="264" font-size="50" fill="#fff">EINDÄMMUNG <tspan fill="{RED}">VERLETZT</tspan></text></g>')
    big = KM.defs(p) + KM.chamber(p, TI, cx0, cy0, cw, ch, lit=True, glass=True)
    mx = f"{p}x_"
    floor_y = round(cy0 + ch + 40)
    hole = (f'<g id="{p}ho" opacity="0"><ellipse cx="540" cy="{floor_y + 30}" rx="300" ry="60" fill="#000"/>'
            f'<path d="M240,{floor_y + 30} l40,-24 l50,18 l60,-26 l70,20 l60,-22 l60,18 l60,-20 l40,26" stroke="#3a3f4c" stroke-width="10" fill="none"/></g>')
    rings = "".join(ripple(p, k, 540, floor_y + 160 + 40 * (k % 3), 90) for k in range(6))
    inner = (f'<rect width="{W}" height="{H}" fill="#07080c"/>'
             + "".join(f'<rect x="{x}" y="0" width="26" height="{H}" fill="#101219"/>' for x in range(-20, 1100, 140))
             + f'<rect x="0" y="{floor_y}" width="{W}" height="{H - floor_y}" fill="#0c0d12"/>'
             + "".join(f'<path d="M{x},{floor_y} L{x * 1.6 - 324:.0f},{H}" stroke="#151822" stroke-width="4"/>' for x in range(0, 1100, 120))
             + f'<circle cx="540" cy="900" r="700" fill="url(#orangeg)" opacity=".18"/>' + big + hole + rings
             + f'<g id="{p}cr">' + "".join(f'<path id="{p}k{k}" d="{d}" stroke="#e8fff0" stroke-width="7" fill="none" stroke-dasharray="500" stroke-dashoffset="500" style="filter:drop-shadow(0 0 6px {CRC})"/>' for k, d in enumerate(cracks)) + '</g>'
             + shards
             + f'<g id="{p}ox" opacity="0"><g id="{p}oi" style="filter:drop-shadow(0 0 16px {CRC}aa)">{B.fitted(MON, mx, 540, base, gw * 0.86, gh * 0.86)[0]}</g></g>'
             + f'<rect id="{p}rl" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:screen"/>'
             + K.beacon(70, 360, 24) + K.beacon(1010, 360, 24) + card + info + warn + VIGN)
    mp = f"{p}m{TI}_"
    org = f"540 {base:.0f}"
    with raw():
        sid = scene(t0, t1, inner, cam=None, bg="#07080c")
        cam = f"#{sid}c"
        BM.life(MON, mp, t0, TSH, seed=31)
        at(t0, f"#{p}sp{TI}", opacity=0.6)
        tween(t0, cam, 1.0, ease="power2.out", frm={"scale": 1.3, "transformOrigin": "50% 45%"}, scale=1.0)
        tween(t0 + 1.0, cam, TSH - t0 - 1.0, ease="sine.in", scale=1.08, late=True)
        BM.react(MON, mp, t0 + 0.15)
        TICKS_RAW.append((round(t0 + 0.15, 3), "skitter"))
        tween(tal, f"#{p}wn", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 220"}, opacity=1, scale=1)
        loop(tal, t1, f"#{p}rl", 0.5, {"opacity": 0.0}, {"opacity": 0.3})
        loop(tal, TSH + 0.5, f"#{sid} .bcn", 0.5, {"opacity": 0.2}, {"opacity": 1})
        at(tal, f"#{p}led{TI}", attr={"fill": RED})
        at(tal, f"#{p}lt{TI}", opacity=0.55)
        TICKS_RAW.append((tal, "alarm"))
        SFX_RAW.append(("sfx_alarm.mp3", 0, TSH - tal + 1.2, tal, -4, f",afade=t=out:st={TSH - tal + 0.6:.2f}:d=0.6"))
        SFX_RAW.append(("sfx_scratch.mp3", 0, 2.4, tal + 0.1, -6, ",afade=t=in:d=0.2,afade=t=out:st=1.8:d=0.6"))
        # er rammt das Glas mit dem Kopf: Risse in drei Stößen
        hits = [round(tal + 0.45, 3), round(tal + 0.85, 3), round(wr("springt", 12.0 - SH) - 0.05, 3)]
        for n, th in enumerate(hits):
            tween(th - 0.12, f"#{mp}", 0.12, ease="power2.in", y=-24, scale=1.04, svgOrigin=org, late=True)
            tween(th, f"#{mp}", 0.25, ease="power2.out", y=0, scale=1.0, svgOrigin=org, late=True)
            for k in (2 * n, 2 * n + 1):
                tween(th, f"#{p}k{k}", 0.15, ease="power2.out", attr={"stroke-dashoffset": 0})
            shake(cam, th, 10 + 4 * n, 4)
            TICKS_RAW.append((th, "crack"))
        SFX_RAW.append(("sfx_crack.mp3", 0, None, hits[0], -2, ""))
        SFX_RAW.append(("sfx_crack.mp3", 0, None, hits[2], 0, ""))
        at(TSH, f"#{p}gl{TI}", opacity=0)
        at(TSH, f"#{p}cr", opacity=0)
        at(TSH, f"#{p}sh", opacity=1)
        for k in range(26):
            rng = random.Random(k)
            tween(TSH, f"#{p}s{k}", 0.9, ease="power2.out", x=rng.uniform(-520, 520), y=rng.uniform(-300, 520), rotation=rng.uniform(-200, 200), opacity=0)
        flash(TSH, "#fff3e0", 0.7, 0.2)
        shake(cam, TSH, 26, 8)
        TICKS_RAW.append((TSH, "shatter"))
        SFX_RAW.append(("sfx_shatter.mp3", 0, None, TSH - 0.05, 3, ""))
        tween(TSH + 0.5, f"#{p}wn", 0.3, opacity=0, late=True)
        tween(TSH, cam, 0.5, ease="power2.out", scale=1.0, late=True)
        # er kriecht heraus: Kopie ohne Glas-Beschnitt, größer, nach vorn
        at(TSH, f"#{p}mw{TI}", opacity=0)
        at(TSH, f"#{p}ox", opacity=1)
        tween(TSH + 0.1, f"#{p}ox", 0.8, ease="power2.out", y=120, scale=1.3, svgOrigin=org, late=True)
        BM.life(MON, mx, TSH, t1, seed=33)
        TICKS_RAW.append((round(TSH + 0.1, 3), "skitter"))
        # Name
        tw_ = wr("the", 14.0 - SH) - 0.1
        tween(tw_, f"#{p}n0", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
        pop(f"#{p}n1", tw_ + 0.1, "540 250")
        TICKS_RAW.append((round(tw_ + 0.1, 3), "stamp"))
        # Nahaufnahme bei „keine Augen“: glatter Kopf ohne Augen, Mandibeln klappen weit auf, Fühler zucken
        tke = wr("keine", tw_)
        hx2, hy2 = 540 + (hx - 540) * 1.3, base + (hy - base) * 1.3 + 120
        ox, oy = round(100 * hx2 / W, 1), round(100 * (hy2 - 20) / H, 1)
        tween(tke - 0.3, cam, 0.8, ease="power2.inOut", scale=2.0, transformOrigin=f"{ox}% {oy}%", late=True)
        tween(tke - 0.3, f"#{p}cd", 0.3, opacity=0, late=True)
        tween(tke + 0.3, f"#{mx}ml", 0.15, ease="power3.out", rotation=-26, svgOrigin=BM._o(MON, "ml"), late=True)
        tween(tke + 0.3, f"#{mx}mr", 0.15, ease="power3.out", rotation=26, svgOrigin=BM._o(MON, "mr"), late=True)
        TICKS_RAW.append((round(tke + 0.3, 3), "boom"))
        SFX_RAW.append(("sfx_sting4.mp3", 0, None, tke + 0.25, -6, ""))
        # „Er spürt jeden Schritt im Boden.“ – er taucht kopfüber in den Hallenboden ab, Ringe laufen über den Boden
        tsp = wr("spürt", tke)
        tween(tsp - 0.4, cam, 0.6, ease="power2.inOut", scale=1.0, late=True)
        tween(tsp - 0.4, f"#{p}cd", 0.3, opacity=1, late=True)
        tdv = wr("boden", tsp) - 0.45
        at(tdv - 0.1, f"#{p}ho", opacity=1)
        tween(tdv, f"#{p}ox", 0.5, ease="power3.in", y=1500, scale=1.2, svgOrigin=org, late=True)
        tween(tdv + 0.3, f"#{p}ox", 0.2, opacity=0, late=True)
        shake(cam, tdv + 0.45, 18, 6)
        TICKS_RAW.append((round(tdv + 0.45, 3), "thud"))
        SFX_RAW.append(("sfx_crack.mp3", 0, None, tdv + 0.4, -4, ",lowpass=f=900"))
        for k in range(6):
            ripple_anim(f"#{p}r{k}", tdv + 0.5 + k * 0.28, 5.0, 1.0)
        ttr = wr("boden", tsp)
        tween(ttr, f"#{p}if", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)


# ================================================================= 7  GEGENSTAND: Laborkiste im Wald -> SEHERKUGEL
def b_item():
    t0 = WIN["breakout"][1]
    tf = wt("seherkugel", t0) - 0.12
    t1 = wt("du", 27.9 - SH) - 0.12
    beat("item_crate", t0, tf)
    beat("item", tf, t1)
    p = uid("KI")
    crate = (f'<g id="{p}bx"><rect x="290" y="1180" width="500" height="300" rx="10" fill="#4a5060" stroke="{INK}" stroke-width="10"/>'
             + "".join(f'<path d="M{x},1180 l-40,60" stroke="#ffcf3a" stroke-width="16"/>' for x in range(330, 790, 60))
             + f'<rect x="290" y="1180" width="500" height="60" fill="#0b0c10" opacity=".35"/>'
             f'<text x="540" y="1370" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="48" fill="#e8ebf2">LABOR · 03:17</text>'
             f'<text x="540" y="1430" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="28" fill="{RED}" letter-spacing="4">NOTFALL-AUSRÜSTUNG</text></g>'
             f'<g id="{p}gl" opacity="0"><ellipse cx="540" cy="1170" rx="320" ry="160" fill="url(#orbg)"/></g>'
             f'<g id="{p}ld"><rect x="280" y="1130" width="520" height="60" rx="10" fill="#5a6070" stroke="{INK}" stroke-width="10"/></g>')
    inner = (Fo.forest_bg(p, seed=12, horizon=1000, ground=1420, path=False)
             + f'<rect width="{W}" height="{H}" fill="#010204" opacity=".45"/>' + crate + VIGN)
    sid = scene(t0, tf, inner, cam=(1.0, 1.1), origin="50% 66%", bg="#05070c")
    to = wt("darin", t0) - 0.25
    tween(to, f"#{p}ld", 0.4, ease="back.out(1.4)", y=-120, rotation=-14, svgOrigin="280 1160", late=True)
    tween(to + 0.1, f"#{p}gl", 0.4, opacity=1)
    tween(to, f"#{sid}c", tf - to, ease="power2.inOut", scale=1.5, transformOrigin="50% 62%", late=True)
    TICKS.extend([(to, "click"), (to + 0.15, "orb")])
    # Item-Karte: groß, Name, Fähigkeit, Grenze; zwei Ladungen leuchten bei „Zweimal“ auf
    q = uid("IT")
    qr = q + "r"
    pips = "".join(f'<circle id="{q}p{k}" cx="{480 + k * 120}" cy="1490" r="30" fill="{ORB}" stroke="#fff" stroke-width="4" opacity=".15"/>' for k in range(2))
    inner2 = (f'<rect width="{W}" height="{H}" fill="#07050c"/><circle cx="540" cy="880" r="760" fill="url(#orbg)" opacity=".3"/>'
              + "".join(f'<circle cx="540" cy="880" r="{r}" fill="none" stroke="{ORB}" stroke-opacity=".08" stroke-width="3"/>' for r in (260, 400, 540, 680))
              + f'<g id="{q}it"><g transform="translate(540,900) scale(2.3)">{R.draw(ITEM, qr)}</g></g>'
              f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
              f'<text id="{q}t0" x="540" y="196" font-size="30" letter-spacing="8" fill="#9aa0b0" opacity="0">ITEM {IT["nr"]:02d} · {IT["kategorie"].upper()}</text>'
              f'<text id="{q}t1" x="540" y="290" font-size="100" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">SEHER<tspan fill="{ORB}">KUGEL</tspan></text>'
              f'<g id="{q}t2" opacity="0"><rect x="90" y="1210" width="900" height="220" rx="14" fill="#07080c" fill-opacity=".92" stroke="{ORB}" stroke-width="4"/>'
              f'<text x="540" y="1268" font-size="26" letter-spacing="4" fill="#9aa0b0">FÄHIGKEIT</text>'
              f'<text x="540" y="1322" font-size="40" fill="#fff">ZEIGT, WAS <tspan fill="{ORB}">GLEICH</tspan> PASSIERT</text>'
              f'<text x="540" y="1384" font-size="28" fill="{WARN}">2 LADUNGEN · DIE ZUKUNFT KANN SICH ÄNDERN</text></g></g>'
              + pips + VIGN)
    scene(tf, t1, inner2, cam=(1.0, 1.06), bg="#07050c")
    tween(tf, f"#{q}it", 0.35, ease="back.out(1.8)", frm={"scale": 0.4, "opacity": 0, "svgOrigin": "540 880"}, scale=1, opacity=1)
    loop(tf + 0.4, t1, f"#{q}it", 1.6, {"y": -10}, {"y": 10})
    loop(tf, t1, f"#{qr}nb", 2.4, {"rotation": -20, "svgOrigin": "0 -30"}, {"rotation": 20}, ease="sine.inOut")
    tween(tf + 0.05, f"#{q}t0", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    pop(f"#{q}t1", tf + 0.15, "540 260")
    tk = tf + 0.55
    at(tk, f"#{qr}fx", opacity=1)
    flicker(f"#{qr}fx", tk, [(0, 1), (0.06, 0.2), (0.12, 1)])
    tween(tk - 0.05, f"#{q}t2", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
    tz = wt("zweimal", tf)
    for k in range(2):
        at(tz + k * 0.25, f"#{q}p{k}", opacity=1)
        TICKS.append((round(tz + k * 0.25, 3), "beep"))
    TICKS.extend([(tf, "whoosh"), (tf + 0.15, "stamp"), (tk, "orb")])


# ================================================================= 8  ERSTE LADUNG: die Vision (du rennst – der Boden bricht auf)
def b_vision():
    t0 = WIN["item"][1]
    t1 = wt("unter", t0) - 0.12
    beat("vision", t0, t1)
    p = uid("VI")
    S = 2.8
    # Inhalt der Kugel: Mini-Wald, er rennt, der Boden bricht auf, der Crawler schießt heraus
    gx_ = 540
    vg = 950
    hp, hh = hero(gx_ - 40, vg, 0.32, "fear")
    vis = (f'<rect x="100" y="400" width="880" height="1000" fill="#160c2a"/>'
           + "".join(f'<path d="M{x},{vg} l40,-{h_} l40,{h_}z" fill="#0c0618"/>' for x, h_ in ((150, 260), (260, 340), (380, 220), (620, 300), (760, 380), (860, 240)))
           + f'<rect x="100" y="{vg}" width="880" height="400" fill="#0b0614"/>'
           + crawler_rise(p + "v", gx_ - 40, vg + 4, 0.34)
           + f'<g id="w{hp}">{hh}</g>'
           + f'<rect width="{W}" height="{H}" fill="{ORB}" opacity=".18" style="mix-blend-mode:screen"/>')
    orb, (ox, oy, r) = big_orb(p, 540, 960, S, vis)
    inner = (f'<rect width="{W}" height="{H}" fill="#05030a"/>' + orb
             + K.hand_from_bottom(850, 1318, 1.6, -20, hid=p + "hn") + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05030a")
    cam = f"#{sid}c"
    tween(t0, cam, t1 - t0, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 45%"}, scale=1.12, late=True)
    loop(t0, t1, f"#{p}onb", 2.0, {"rotation": -25, "svgOrigin": "0 -30"}, {"rotation": 25}, ease="sine.inOut")
    # „Du legst die Hand auf die Kugel.“ – die Hand kommt hoch, die Kugel glüht
    th = wt("hand", t0)
    tween(t0, f"#{p}hn", th - t0 + 0.3, ease="power2.out", frm={"x": 300, "y": 520}, x=0, y=0, late=True)
    tk = wt("kugel", th)
    at(tk, f"#{p}ofx", opacity=1)
    tween(tk, f"#{p}ha", 0.4, opacity=0.9, late=True)
    TICKS.append((round(tk, 3), "orb"))
    # „Du siehst dich rennen.“ – der Nebel öffnet sich: er rennt
    ts = wt("siehst", tk)
    tween(ts - 0.2, f"#{p}onb", 0.4, opacity=0.15, late=True)
    tween(ts - 0.2, f"#{p}vs", 0.4, opacity=1, late=True)
    K.walk(hp, ts - 0.2, t1, 0, step=0.22, run=True)
    for k in range(4):
        TICKS.append((round(ts + 0.1 + k * 0.22, 3), "thud_soft"))
    # „Dann bricht der Boden auf.“
    tb = wt("bricht", ts)
    rise_anim(p + "v", tb, 0.3)
    K.expr(hp, tb, "shock")
    shake(cam, tb, 14, 5)
    BM.life(MON, p + "vC", tb, t1, seed=55)
    TICKS.extend([(round(tb, 3), "thud"), (round(tb + 0.05, 3), "skitter")])
    # das Bild zerspringt: Risse im Glas, Blitz, Nebel kehrt zurück
    tz = wt("auf", tb) + 0.3
    for k in range(4):
        tween(tz + k * 0.05, f"#{p}gk{k}", 0.15, ease="power2.out", attr={"stroke-dashoffset": 0})
    flash(tz, "#e9d8ff", 0.6, 0.18)
    tween(tz + 0.15, f"#{p}vs", 0.2, opacity=0, late=True)
    tween(tz + 0.15, f"#{p}onb", 0.3, opacity=0.55, late=True)
    tween(tz + 0.2, f"#{p}ha", 0.4, opacity=0.3, late=True)
    TICKS.append((round(tz, 3), "glass"))


# ================================================================= 9  „Unter deinen Füßen: ein Klicken.“ – Querschnitt durch den Boden
def b_click():
    t0 = WIN["vision"][1]
    t1 = wt("am", t0) - 0.12
    beat("click", t0, t1)
    p = uid("QS")
    G = 1060
    hp, hh = hero(540, G, 0.62, "suspicious")
    leaves = "".join(f'<ellipse id="{p}lf{k}" cx="{x}" cy="{G - 4}" rx="16" ry="5" fill="{("#3a2c1c", "#4a3820", "#2c2418")[k % 3]}"/>'
                     for k, x in enumerate(range(60, 1060, 70)))
    cr = f'<g id="{p}cw"><g transform="translate(-380,1460) rotate(90) scale(0.5)">{B.draw(MON, p + "C")}</g></g>'
    inner = (Fo.forest_bg(p, seed=44, horizon=820, ground=G, path=False, bushes=False)
             + f'<rect width="{W}" height="{G}" fill="#010204" opacity=".35"/>'
             + soil(p, G) + f'<circle id="{p}gw" cx="200" cy="1460" r="300" fill="url(#orangeg)" opacity=".5"/>' + cr
             + leaves + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    # erst nur er (oben), dann fährt die Kamera nach unten in den Boden
    at(t0, cam, scale=1.5, transformOrigin="50% 40%")
    tf_ = wt("füßen", t0)
    tween(tf_ - 0.4, cam, 0.9, ease="power2.inOut", scale=1.0, transformOrigin="50% 50%", late=True)
    BM.life(MON, p + "C", t0, t1, seed=61)
    tween(t0, f"#{p}cw", t1 - t0, ease="none", x=760, late=True)
    tween(t0, f"#{p}gw", t1 - t0, ease="none", attr={"cx": 960}, late=True)
    tk = wt("klicken", tf_)
    for k in range(14):
        loop(tk + 0.03 * k, t1, f"#{p}lf{k}", 0.07, {"y": 0}, {"y": -4}, ease="steps(1)")
    K.expr(hp, tk, "fear")
    K.look(hp, tk, -10)
    K.tremble(hp, tk, t1, 2)
    TICKS.extend([(round(tk - 0.1, 3), "skitter"), (round(tk + 0.5, 3), "skitter")])


# ================================================================= 10  Schuhe + Zettel am Weg (Lösung aus der Umgebung)
def b_clue():
    t0 = WIN["click"][1]
    t1 = wt("das", 41.5 - SH) - 0.12
    beat("clue", t0, t1)
    p = uid("ZT")
    G = 1260
    note_lines = [("ER IST", 400, "er"), ("BLIND.", 510, "blind"), ("GEH", 650, "geh"), ("LEISE.", 760, "leise")]
    txt = []
    for k, (s_, y, _) in enumerate(note_lines):
        txt.append(f'<clipPath id="{p}cl{k}"><rect id="{p}cr{k}" x="330" y="{y - 90}" width="0" height="120"/></clipPath>'
                   f'<text clip-path="url(#{p}cl{k})" x="560" y="{y}" text-anchor="middle" font-family="\'Special Elite\'" font-size="92" fill="#2a1a10">{s_}</text>')
    note = (f'<g id="{p}nt"><path d="M340,280 L780,260 L790,830 L350,840z" fill="#e6dcc2" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="560" cy="300" r="14" fill="#8a8f9c" stroke="{INK}" stroke-width="4"/>' + "".join(txt) + '</g>')
    trunk = (f'<rect x="250" y="-40" width="640" height="{G + 60}" fill="#2a1f15"/>'
             + "".join(f'<path d="M{x},-40 Q{x + 14},{600} {x - 8},{1200} T{x + 6},{G}" stroke="#1a130c" stroke-width="{w}" fill="none"/>' for x, w in ((280, 10), (400, 8), (520, 12), (700, 9), (860, 10))))
    inner = (f'<rect width="{W}" height="{H}" fill="#0b1020"/>' + Fo.fog_bands(9, 200, 1400, 4, 0.06) + trunk + note
             + f'<rect x="0" y="{G}" width="{W}" height="{H - G}" fill="#14110c"/>'
             + shoes(p + "sh", 520, G + 80, 1.5)
             + f'<rect width="{W}" height="{H}" fill="#cfe0ff" opacity=".05" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    # Bild 1: die Schuhe (nah), dann Schwenk hoch zum Zettel
    at(t0, cam, scale=1.5, transformOrigin="50% 64%")
    tz = wt("zettel", t0)
    tween(tz - 0.8, cam, 0.9, ease="power2.inOut", scale=1.15, transformOrigin="50% 22%", late=True)
    for k, (_, y, w) in enumerate(note_lines):
        ts = wt(w, tz)
        tween(ts - 0.08, f"#{p}cr{k}", 0.45, ease="none", attr={"width": 480})
        TICKS.append((round(ts, 3), "write"))
    TICKS.append((round(t0 + 0.2, 3), "breath"))


# ================================================================= 11  ENTSCHEIDUNG: rennen – oder Schuhe aus und leise gehen
def b_decision():
    t0 = WIN["clue"][1]
    t1 = D1
    beat("decision", t0, t1)
    p = uid("DC")
    hx, hy, hs = 540, 1640, 0.95
    hp, hh = hero(hx, hy, hs, "fear")
    rings = "".join(ripple(p, k, 540, 1520 - 40 * (k % 4), 70) for k in range(10))
    inner = (Fo.forest_bg(p, seed=63, horizon=1150, ground=1500, path=True)
             + f'<g transform="translate(830,1180) scale(0.5)">{Fo.hut(0, 0, 1.0, pid=p + "ht")}</g>'
             + f'<circle cx="830" cy="1120" r="40" fill="#ffd27a" opacity=".5"/>'
             + f'<rect width="{W}" height="{H}" fill="#010204" opacity=".45"/>' + rings
             + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    tween(t0, cam, 1.2, ease="sine.out", frm={"scale": 1.2, "transformOrigin": "50% 70%"}, scale=1.0)
    K.tremble(hp, t0, DEC_END, 2)
    # „Das Klicken kommt näher.“ – Ringe laufen von hinten auf ihn zu, immer schneller
    tn = wt("klicken", t0)
    for k in range(10):
        tr = tn + k * (0.42 - k * 0.02)
        ripple_anim(f"#{p}r{k}", tr, 3.0 + 0.3 * k, 0.8)
        TICKS.append((round(tr, 3), "skitter_soft"))
    K.expr(hp, wt("näher", tn), "shock")
    K.look(hp, wt("näher", tn), -14)
    tr_ = wt("rennen", tn)
    tween(tr_ - 0.2, cam, 0.7, ease="power2.inOut", scale=1.35, transformOrigin="50% 62%", late=True)
    K.look(hp, tr_, 0)
    K.expr(hp, tr_, "fear")
    cards = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="dca" opacity="0"><rect x="60" y="300" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{RED}" stroke-width="8"/>'
             f'<text x="290" y="390" font-size="80" fill="#fff">A</text><text x="290" y="456" font-size="40" fill="#fff">RENNEN</text>'
             f'<text x="290" y="502" font-size="28" fill="#9aa0b0">ZUR HÜTTE</text></g>'
             f'<g id="dcb" opacity="0"><rect x="560" y="300" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{ORB}" stroke-width="8"/>'
             f'<text x="790" y="390" font-size="80" fill="#fff">B</text><text x="790" y="456" font-size="36" fill="#fff">SCHUHE AUS</text>'
             f'<text x="790" y="502" font-size="28" fill="#9aa0b0">UND LEISE GEHEN</text></g>'
             + "".join(f'<text id="dcn{k}" x="540" y="820" font-size="200" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">{3 - k}</text>' for k in range(3))
             + '</g>')
    overlay(tr_ - 0.1, t1, svg(cards), z=5)
    tween(tr_ - 0.1, "#dca", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    tween(wt("oder", tr_) - 0.1, "#dcb", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 60}, opacity=1, x=0)
    for k in range(3):
        tc = DEC_END + 0.05 + k * 0.88
        pop(f"#dcn{k}", tc, "540 760", 1.8)
        if k < 2:
            at(tc + 0.83, f"#dcn{k}", opacity=0)
        TICKS.append((round(tc, 3), "beep"))
    TICKS.extend([(tr_, "sting")])


# ================================================================= 12A  SCHUHE AUS + LEISE -> SUCCESS
def b_quiet():
    t0 = D1
    tn = wt("neben", t0) - 0.15
    tk = wt("die", wt("weg", tn)) - 0.12
    t1 = END0
    beat("barefoot", t0, tn)
    beat("beside", tn, tk)
    beat("orb_last", tk, t1)
    # 1) er zieht die Schuhe aus, geht barfuß, Schritt für Schritt – keine Ringe im Boden
    p = uid("BF")
    hx, hy, hs = 360, 1600, 0.85
    hp, hh = hero(hx, hy, hs, "focused")
    sig = f'fill="{O.LIMB}" stroke="{O.INK}" stroke-width="2" stroke-linejoin="round"'
    assert hh.count(sig) >= 2
    hh = hh.replace(sig, f'class="sh{hp}" ' + sig)     # Schuhe werden in derselben Figur zu nackten Füßen
    inner = (Fo.forest_bg(p, seed=63, horizon=1150, ground=1500, path=True)
             + f'<rect width="{W}" height="{H}" fill="#010204" opacity=".45"/>'
             + shoes(p + "s1", 200, 1640, 0.7) + shoes(p + "s2", 360, 1620, 0.62, op=0)
             + hh + VIGN)
    sid = scene(t0, tn, inner, cam=(1.0, 1.05), origin="40% 70%", bg="#05070c")
    tz = wt("ziehst", t0)
    K.inspect(hp, tz, tz + 0.9)
    at(tz + 0.7, f".sh{hp}", attr={"fill": O.SKIN})
    at(tz + 0.7, f"#{p}s2", opacity=1)
    TICKS.append((round(tz + 0.6, 3), "rustle_soft"))
    ts = wt("schritt", tz)
    K.walk(hp, ts - 0.2, tn, 260, step=0.85)
    K.expr(hp, ts, "closed")
    # 2) „Neben dir bricht der Boden auf. Fühler tasten an deinem Gesicht vorbei. Dann ist er weg.“
    q = uid("NB")
    G = 1640
    hp2, hh2 = hero(700, G, 1.25, "closed")
    inner2 = (dark_forest(q, 65, horizon=1200, ground=G)
              + crawler_rise(q, 250, G, 0.72, rot=12)
              + f'<g id="w{hp2}">{barefoot(hh2)}</g>' + VIGN)
    sid2 = scene(tn, tk, inner2, cam=None, bg="#05070c")
    cam2 = f"#{sid2}c"
    tb = wt("bricht", tn)
    rise_anim(q, tb, 0.35)
    BM.life(MON, q + "C", tn, tk, seed=71)
    shake(cam2, tb, 16, 5)
    K.tremble(hp2, tb, tk, 2)
    TICKS.extend([(round(tb, 3), "thud"), (round(tb + 0.05, 3), "skitter")])
    tf_ = wt("fühler", tb)
    tween(tf_ - 0.2, f"#{q}cr", 0.9, ease="sine.inOut", x=140, y=-40, late=True)
    tween(tf_ - 0.2, cam2, 0.9, ease="power2.inOut", scale=1.5, transformOrigin="58% 42%", late=True)
    loop(tf_, tk, f"#{q}Cfu", 0.3, {"rotation": -8, "svgOrigin": "90 -1030"}, {"rotation": 10})
    TICKS.extend([(round(tf_, 3), "skitter_soft"), (round(tf_ + 0.6, 3), "skitter_soft"), (round(tf_ + 0.2, 3), "breath")])
    tw_ = wt("weg", tf_) - 0.35
    tween(tw_ - 0.3, cam2, 0.6, ease="power2.inOut", scale=1.0, late=True)
    tween(tw_, f"#{q}cr", 0.45, ease="power2.in", x=140, y=round(1150 * 0.72), late=True)
    tween(tw_, f"#{q}gw", 0.45, opacity=0, late=True)
    K.expr(hp2, tw_ + 0.6, "relief")
    TICKS.append((round(tw_, 3), "whoosh"))
    # 3) „Die Kugel leuchtet ein letztes Mal.“ – in der Kugel: das gezogene Monster der nächsten Folge
    r_ = uid("LM")
    dp = r_ + "D"
    doll = (f'<rect x="0" y="0" width="{W}" height="{H}" fill="#1a0f22"/>'
            f'<circle cx="540" cy="760" r="300" fill="url(#orbg)" opacity=".5"/>'
            + B.fitted(_NX, dp, 540, 1150, 280, 470)[0])
    orb, _ = big_orb(r_, 540, 1080, 3.0, doll)
    plate = (f'<g id="{r_}pl" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="150" y="420" width="780" height="150" rx="14" fill="#1a0505" fill-opacity=".92" stroke="{RED}" stroke-width="6"/>'
             f'<text x="540" y="490" font-size="56" fill="{RED}">KAMMER {NXK} IST OFFEN</text>'
             f'<text x="540" y="542" font-size="28" fill="#e8ebf2" letter-spacing="3">{NXM["kammer"]} · {NXM["name"]}</text></g>')
    inner3 = f'<rect width="{W}" height="{H}" fill="#05030a"/>' + orb + plate + VIGN
    sid3 = scene(tk, t1, inner3, cam=None, bg="#05030a")
    tween(tk, f"#{sid3}c", t1 - tk, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 42%"}, scale=1.15, late=True)
    tl_ = wt("leuchtet", tk)
    at(tl_, f"#{r_}ofx", opacity=1)
    tween(tl_, f"#{r_}ha", 0.4, opacity=0.9, late=True)
    tween(tl_ + 0.1, f"#{r_}onb", 0.4, opacity=0.1, late=True)
    tween(tl_ + 0.1, f"#{r_}vs", 0.5, opacity=1, late=True)
    BM.life(_NX, dp, tl_, t1, seed=93)
    TICKS.append((round(tl_, 3), "orb"))
    tka = round(tl_ + 1.75, 3)                    # Tafel kurz nach „ein letztes Mal.“ (der Satz zur Kammer entfällt)
    tween(tka - 0.05, f"#{r_}pl", 0.25, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 495"}, opacity=1, scale=1)
    loop(tka + 0.4, t1, f"#{r_}pl", 0.5, {"opacity": 1}, {"opacity": 0.55}, ease="steps(1)")
    # Kopf kippt ruckartig zur Seite (THE LAUGHING MAN: „Kopf kippt bis 40°“)
    at(tka + 0.5, f"#{dp}hd", rotation=-24, svgOrigin=BM._o(_NX, "hd"))
    TICKS.extend([(round(tka, 3), "alarm"), (round(tka + 0.5, 3), "boom")])


# ================================================================= 12B  RENNEN -> FAILED
def b_run():
    t0 = D1
    tg = wt("genau", t0) - 0.1
    t1 = END0
    beat("run", t0, tg)
    beat("caught", tg, t1)
    p = uid("RN")
    hx, hy, hs = 240, 1600, 0.85
    hp, hh = hero(hx, hy, hs, "fear")
    rings = "".join(ripple(p, k, 0, hy, 70) for k in range(12))
    inner = (Fo.forest_bg(p, seed=67, horizon=1150, ground=1500, path=True)
             + f'<rect width="{W}" height="{H}" fill="#010204" opacity=".45"/>'
             + f'<g id="{p}rg">{rings}</g><g id="w{hp}">{hh}</g>' + VIGN)
    scene(t0, tg, inner, cam=(1.0, 1.06), bg="#05070c")
    K.walk(hp, t0 + 0.1, tg, 300, step=0.24, run=True)
    tween(t0, f"#{p}mid", tg - t0, ease="none", x=-260)
    tween(t0, f"#{p}fg", tg - t0, ease="none", x=-520)
    k, t = 0, t0 + 0.2
    while t < tg - 0.1 and k < 12:
        xk = hx + 300 * (t - t0 - 0.1) / (tg - t0 - 0.1)
        at(t, f"#{p}r{k}", attr={"cx": round(xk)})
        ripple_anim(f"#{p}r{k}", t, 3.6, 0.9, op=1.0)
        TICKS.append((round(t, 3), "thud_soft"))
        k += 1
        t += 0.24
    TICKS.append((t0 + 0.1, "skitter"))
    # „Genau wie in der Kugel.“ – derselbe Riss, derselbe Moment: er schießt unter dir hoch
    q = uid("CG")
    G = 1680
    hp2, hh2 = hero(540, G, 1.1, "shock")
    inner2 = (dark_forest(q, 69, horizon=1220, ground=G)
              + f'<g id="w{hp2}">{hh2}</g>' + crawler_rise(q, 520, G + 40, 1.05)
              + f'<rect id="{q}vf" width="{W}" height="{H}" fill="{ORB}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid2 = scene(tg, t1, inner2, cam=None, bg="#05070c")
    cam2 = f"#{sid2}c"
    # kurzer violetter Schimmer: Erinnerung an die Vision
    tween(tg, f"#{q}vf", 0.3, frm={"opacity": 0.35}, opacity=0)
    K.walk(hp2, tg, tg + 0.6, 0, step=0.2, run=True)
    tb = wt("kugel", tg) + 0.3
    at(tb - 0.15, f"#{q}ck", opacity=1)
    K.startle(hp2, tb - 0.1)
    rise_anim(q, tb, 0.3)
    tween(tb, f"#w{hp2}", 0.4, ease="power2.out", y=-160, rotation=-12, svgOrigin=f"540 {G}", late=True)
    BM.life(MON, q + "C", tb, t1, seed=73)
    tween(tb + 0.3, f"#{q}Cml", 0.12, ease="power3.out", rotation=-30, svgOrigin=BM._o(MON, "ml"), late=True)
    tween(tb + 0.3, f"#{q}Cmr", 0.12, ease="power3.out", rotation=30, svgOrigin=BM._o(MON, "mr"), late=True)
    tween(tb + 0.25, cam2, 0.5, ease="power3.in", scale=1.8, transformOrigin="50% 30%", late=True)
    flash(tb + 0.05, "#ffb070", 0.5, 0.2)
    shake(cam2, tb, 28, 8)
    blackout(t1 - 0.35, t1, fade_in=0.1)
    TICKS.extend([(round(tb, 3), "thud"), (round(tb + 0.05, 3), "skitter"), (round(tb + 0.3, 3), "boom")])


# ================================================================= Ende + Abstimmung
def b_ending():
    t0, t1 = END0, CTA0
    beat("ending", t0, t1)
    success = PATH == "quiet"
    col = GREEN if success else RED
    word = "SUCCESS." if success else "FAILED."
    sub = "DU HAST DIESE NACHT ÜBERLEBT." if success else "DU HAST DIESE NACHT NICHT ÜBERLEBT."
    why = (["DU BIST BARFUSS UND LEISE GEGANGEN.", "ER HAT DICH NICHT GESPÜRT."] if success
           else ["WARUM? DU BIST GERANNT.", "ER SPÜRT JEDEN SCHRITT IM BODEN.", "DIE KUGEL HATTE ES DIR GEZEIGT."])
    rows = ([("FÄHIGKEIT", "SPÜRT JEDEN SCHRITT", "#fff", True), ("SCHWÄCHE", "BLIND – LEISE GEHEN", GREEN, True)] if success
            else [("FÄHIGKEIT", "SPÜRT JEDEN SCHRITT", "#fff", True), ("SCHWÄCHE", "GELESEN – NICHT GENUTZT", RED, False)])
    o = [f'<rect width="{W}" height="{H}" fill="#020303"/>',
         f'<circle cx="540" cy="860" r="760" fill="url(#{"fgreen" if success else "redglow"})" opacity="{.18 if success else .25}"/>',
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="es0" x="540" y="380" font-size="58" fill="#e8ebf2" letter-spacing="4" opacity="0">SURVIVAL STATUS:</text>'
         f'<text id="es1" x="540" y="530" font-size="150" fill="{col}" opacity="0">{word}</text>'
         f'<text id="es2" x="540" y="640" font-size="44" fill="#fff" opacity="0">{sub}</text>']
    for k, ln in enumerate(why):
        o.append(f'<text id="es{3 + k}" x="540" y="{722 + k * 48}" font-size="32" font-weight="800" fill="#9aa0b0" opacity="0">{ln}</text>')
    o.append('</g>')
    y0 = 900
    o.append(f'<g id="esd" opacity="0"><rect x="60" y="{y0}" width="960" height="250" rx="12" fill="#0b0c10" fill-opacity=".95" stroke="#5a5e6e" stroke-width="4"/>'
             f'<text x="96" y="{y0 + 56}" font-family="Montserrat" font-weight="900" font-size="32" letter-spacing="2" fill="#fff">AKTE {M["kammer"]} · <tspan fill="{CRC}">CRAWLER</tspan></text>')
    for k, (lab, val, c, ok) in enumerate(rows):
        y = y0 + 128 + k * 70
        icon = (f'<path d="M100,{y - 14} l12,14 l24,-30" stroke="{GREEN}" stroke-width="8" fill="none" stroke-linecap="round"/>' if ok
                else f'<path d="M102,{y - 30} l28,28 m0,-28 l-28,28" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<g id="esr{k}" opacity="0">{icon}<text x="156" y="{y}" font-family="\'Special Elite\'" font-size="28" fill="#9aa0b0">{lab}</text>'
                 f'<text x="980" y="{y}" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="28" fill="{c}">{val}</text></g>')
    o.append('</g>')
    if success:
        o.append(f'<g id="esx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
                 f'<text x="540" y="1290" font-size="40" fill="{RED}">KAMMER {NXK} IST OFFEN.</text>'
                 f'<text x="540" y="1340" font-size="28" fill="#9aa0b0">{NXM["name"]} SIEHT AUS WIE JEMAND, DEN DU KENNST.</text></g>')
    o.append(VIGN)
    sid = scene(t0, t1, "".join(o), cam=(1.0, 1.04), bg="#020303")
    tween(t0 + 0.1, "#es0", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(t0 + 0.45, "#es1", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.8, "svgOrigin": "540 480"}, opacity=1, scale=1)
    shake(f"#{sid}c", t0 + 0.47, 18)
    tween(t0 + 0.9, "#es2", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    for k in range(len(why)):
        tween(t0 + 1.2 + k * 0.18, f"#es{3 + k}", 0.3, frm={"opacity": 0}, opacity=1)
    tween(t0 + 1.6, "#esd", 0.25, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    for k in range(len(rows)):
        at(t0 + 1.9 + k * 0.2, f"#esr{k}", opacity=1)
        TICKS.append((round(t0 + 1.9 + k * 0.2, 3), "type"))
    if success:
        tween(t0 + 2.4, "#esx", 0.3, frm={"opacity": 0}, opacity=1)
        loop(t0 + 2.7, t1, "#esx", 0.5, {"opacity": 1}, {"opacity": 0.4}, ease="steps(1)")
    TICKS.append((t0 + 0.45, "land" if success else "boom"))


def b_vote():
    t0, t1 = CTA0, TOTAL
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06),
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="vq0" x="540" y="300" font-size="80" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">WÄRST DU</text>'
         f'<text id="vq1" x="540" y="390" font-size="80" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0"><tspan fill="{RED}">GERANNT?</tspan></text></g>']
    arts = ["".join(f'<ellipse cx="290" cy="{900 - 60 * k}" rx="{150 - 30 * k}" ry="{40 - 8 * k}" fill="none" stroke="{CRC}" stroke-width="6" opacity="{0.9 - 0.25 * k:.2f}"/>' for k in range(3)),
            shoes("vsh", 790, 920, 1.1)]
    for k, (letter, txt) in enumerate((("A", "RENNEN"), ("B", "SCHUHE AUS UND LEISE GEHEN"))):
        x = 70 + k * 500
        lines = K.wrap_words(txt, 12)
        o.append(f'<g id="vc{k}" opacity="0"><rect id="vc{k}r" x="{x}" y="480" width="440" height="760" rx="24" fill="#0c0d12" stroke="#3a3f4c" stroke-width="8"/>'
                 f'<text x="{x + 220}" y="610" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="110" fill="{RED if k else "#fff"}">{letter}</text>{arts[k]}'
                 + "".join(f'<text x="{x + 220}" y="{1060 + j * 50}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
                 + '</g>')
    o.append(f'<g id="vct" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="70" y="1290" width="940" height="140" rx="22" fill="{RED}"/>'
             f'<text x="540" y="1356" font-size="46" fill="#fff">SCHREIB A ODER B IN DIE</text>'
             f'<text x="540" y="1408" font-size="46" fill="#fff">KOMMENTARE</text></g>'
             f'<g id="vnx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="1520" font-size="30" fill="#9aa0b0" letter-spacing="3">NÄCHSTE NACHT</text>'
             f'<text x="540" y="1580" font-size="48" fill="{RED}">18 KAMMERN SIND NOCH ZU</text></g>' + VIGN)
    sid = scene(t0, t1, "".join(o), cam=None, bg="#05060a")
    for k in range(2):
        pop(f"#vq{k}", t0 + 0.1 + k * 0.15, "540 340")
    for k in range(2):
        tween(t0 + 0.4 + k * 0.12, f"#vc{k}", 0.35, ease="back.out(1.8)", frm={"opacity": 0, "y": 80}, opacity=1, y=0)
    tween(t0 + 1.0, "#vct", 0.35, ease="back.out(2)", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "540 1360"}, opacity=1, scale=1)
    tween(t0 + 1.4, "#vnx", 0.35, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    t, i = t0 + 1.6, 0
    while t < t1 - 0.4:
        at(t, f"#vc{i}r", attr={"stroke": RED}); at(t, f"#vc{1 - i}r", attr={"stroke": "#3a3f4c"})
        TICKS.append((round(t, 3), "soft"))
        i = 1 - i
        t += 0.6
    tween(t1 - 0.6, f"#{sid}", 0.6, ease="power1.in", opacity=0, late=True)
    TICKS.append((t0 + 0.1, "boom"))


def dark_forest(p, seed, horizon=1150, ground=1520, gap=None):
    return (Fo.forest_bg(p, seed=seed, horizon=horizon, ground=ground, path=False, gap=gap)
            + f'<rect width="{W}" height="{H}" fill="#010204" opacity=".6"/>')


ORDER_QUIET = [b_lab, b_reveal, b_item, b_vision, b_click, b_clue, b_decision, b_quiet, b_ending, b_vote]
ORDER_RUN = [b_lab, b_reveal, b_item, b_vision, b_click, b_clue, b_decision, b_run, b_ending, b_vote]


# ================================================================= HUD: Kombination, 03:17, Ort, Ladungen
def hud():
    t0, t1 = WIN["vision"][0], END0           # HUD erst nach der Gegenstandskarte
    locs = [("WALD · LABORKISTE", t0), ("WALD · UNTER DIR", WIN["click"][0]), ("WALD · ZUR HÜTTE", WIN["clue"][0])]
    spans = "".join(f'<span id="loc{k}">{n}</span>' for k, (n, _) in enumerate(locs))
    html = (f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="o">CRAWLER</span> + <span class="b">SEHERKUGEL</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div><div class="loc">{spans}</div>'
            f'<div id="sta" class="sta">LADUNG ' + "".join(f'<i id="st{k}"></i>' for k in range(2)) + '</div></div>')
    loop(t0, t1, "#clkc", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")
    for k, (_, ts) in enumerate(locs):
        at(t0, f"#loc{k}", opacity=0)
        at(max(ts, t0), f"#loc{k}", opacity=1)
        if k:
            at(max(ts, t0), f"#loc{k - 1}", opacity=0)
    for k in range(2):
        at(t0, f"#st{k}", opacity=1)
    tk = wt("kugel", WIN["vision"][0])
    at(tk, "#st1", opacity=0.15)                      # erste Ladung verbraucht
    if PATH == "quiet":
        tl_ = wt("leuchtet", D1)
        at(tl_, "#st0", opacity=0.15)                 # zweite Ladung: die Puppe
    tr_ = wt("rennen", WIN["decision"][0])
    tween(tr_ - 0.15, "#hud", 0.2, opacity=0, late=True)
    tween(D1, "#hud", 0.3, opacity=1, late=True)
    if PATH == "quiet":                               # Platz für die Tafel „KAMMER N IST OFFEN“
        tween(tl_ + 1.55, "#hud", 0.2, opacity=0, late=True)
    return html


# ================================================================= Untertitel (Sinneinheiten, wortgenau)
CAP_COL = {}
for cls, words in (("r", "crawler. augen. boden. boden rennen. rennen? rennst. dröhnt gerannt? offen. acht. neun"),
                   ("b", "seherkugel. kugel. kugel zweimal leise. leise gehen? blind. leuchtet"),
                   ("o", "kiste labor. klicken. klicken schuhe. schuhe zettel: sieben leer.")):
    for w_ in words.split():
        CAP_COL[w_.strip(".:?")] = cls


def captions(mute, src=None, tmap=None, pfx="cap_", last=None):
    tmap = tmap or TM
    words = [w for w in (WORDS if src is None else src) if not any(a <= w["fs"] < b for a, b in mute)]
    sents, cur = [], []
    for w in words:
        if cur and w["fs"] - cur[-1]["fe"] > 1.2:
            sents.append(cur); cur = []
        cur.append(w)
        if w["text"].rstrip('“"').endswith((".", "?", "!", ":")):
            sents.append(cur); cur = []
    if cur:
        sents.append(cur)
    groups = []
    for sn in sents:
        while len(sn) > 4:
            cuts = [i + 1 for i, w in enumerate(sn[:-1]) if w["text"].endswith(",") and 2 <= i + 1 <= 6 and len(sn) - i - 1 >= 2]
            if not cuts and len(sn) <= 7 and any(w["text"].endswith(",") for w in sn):
                break
            h = min(cuts, key=lambda c: abs(c - len(sn) / 2)) if cuts else min(4, (len(sn) + 1) // 2)
            groups.append(sn[:h]); sn = sn[h:]
        if sn:
            groups.append(sn)
    html = []
    for gi, g in enumerate(groups):
        start = round(g[0]["fs"] - 0.05, 3)
        nxt = round(groups[gi + 1][0]["fs"] - 0.05, 3) if gi + 1 < len(groups) else (last or TOTAL)
        ds, de = tmap(start), min(tmap(nxt), round(tmap(g[-1]["fe"]) + 0.45, 3))      # Filmzeit
        cid = f"{pfx}{gi}"
        radio = g[0]["fx"] in ("radio", "whisper")
        parts, red = [], 0
        for wi, w in enumerate(g):
            key = _key(w)
            cls = ""
            if key in CAP_COL and red < 2:
                cls = f' class="{CAP_COL[key]}"'; red += 1
            txt = w["text"].upper().replace(chr(34), "").replace("...", "…")
            parts.append(f'<b id="{cid}w{wi}"{cls}>{txt}</b>')
            tween(max(start, w["fs"] - 0.02), f"#{cid}w{wi}", 0.16, ease="back.out(3)", frm={"scale": 1.16}, late=True, scale=1)
        body = " ".join(parts)
        if radio:
            body = f'<em>»</em>{body}<em>«</em>'
        html.append(f'<div id="{cid}" class="clip cap{" rc" if radio else ""}" data-start="{ds}" data-duration="{round(de - ds, 3)}" data-track-index="4"><span>{body}</span></div>')
        tween(start, f"#{cid} span", 0.14, ease="power2.out", frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    return "".join(html)


CSS_EXTRA = """
.cap .b{color:#c9a6ff}.cap .o{color:#ffb020}
#hud .hl .b{color:#c9a6ff}#hud .hl .o{color:#ff8a2a}
#hud .loc{position:absolute;top:278px;left:36px;height:46px;min-width:360px;font-weight:900;font-size:24px;letter-spacing:2px;color:#fff;
 background:rgba(10,10,14,.88);border:2px solid #ff8a2a;border-radius:10px}
#hud .loc span{position:absolute;left:14px;top:8px;white-space:nowrap}
#hud .sta{position:absolute;top:338px;left:36px;height:46px;padding:0 14px;display:flex;align-items:center;gap:10px;font-weight:900;font-size:22px;
 letter-spacing:2px;color:#e8ebf2;background:rgba(10,10,14,.88);border:2px solid #e8ebf2;border-radius:10px}
#hud .sta i{display:block;width:24px;height:24px;background:#b07cff;border-radius:50%;box-shadow:0 0 8px #b07cff}
"""


# ================================================================= Ton-Plan
def sound_plan():
    S = []

    def add(f, t, g=0, a=0, b=None, fx=""):
        S.append((f, a, b, round(t, 3), g, fx))
    add("sfx_door.mp3", wt("darin", 20.0 - SH) - 0.25, -8, 0, 1.2, ",highpass=f=200")
    add("sfx_sting2.mp3", WIN["item"][0], -6)
    v0 = WIN["vision"][0]
    add("sfx_run.mp3", wt("rennen", v0) - 0.3, -12, 0, 1.6, ",lowpass=f=1400,afade=t=out:st=1.1:d=0.5")
    add("sfx_crack.mp3", wt("bricht", v0) - 0.05, -4, 0, None, ",lowpass=f=1200")
    add("sfx_shatter.mp3", wt("auf", wt("bricht", v0)) + 0.28, -10)
    add("sfx_scratch.mp3", wt("klicken", 33.0 - SH) - 0.2, -6, 0, 2.2, ",highpass=f=900,afade=t=out:st=1.6:d=0.6")
    add("sfx_scratch.mp3", wt("klicken", 41.0 - SH), -4, 0.5, 4.8, ",highpass=f=700,afade=t=in:d=0.6,afade=t=out:st=3.6:d=0.7")
    add("sfx_sting3.mp3", wt("rennen", 42.0 - SH) - 0.2, -10)
    if PATH == "quiet":
        tb = wt("bricht", D1)
        add("sfx_crack.mp3", tb - 0.05, -2, 0, None, ",lowpass=f=1400")
        add("sfx_sting4.mp3", tb, -6)
        add("sfx_scratch.mp3", wt("fühler", tb) - 0.2, -4, 0.2, 2.4, ",highpass=f=1200,afade=t=out:st=1.8:d=0.5")
        add("sfx_sting1.mp3", wt("leuchtet", tb) + 1.75, -4)          # Tafel „KAMMER N IST OFFEN“
    else:
        e0 = D1
        add("sfx_run.mp3", e0, -2, 0, wt("genau", e0) - e0 + 0.6, ",afade=t=out:st=%.2f:d=0.4" % (wt("genau", e0) - e0 + 0.2))
        tb = wt("kugel", wt("genau", e0)) + 0.3
        add("sfx_crack.mp3", tb - 0.05, 2)
        add("sfx_sting4.mp3", tb, 2)
        add("sfx_scratch.mp3", tb + 0.05, -2, 0, 1.6, ",afade=t=out:st=1.1:d=0.5")
    add("sfx_sting3.mp3", END0 + 0.1, -4)
    return S + [(f, a, b, round(t, 3), g, fx) for f, a, b, t, g, fx in SFX_RAW]


def music_plan():
    d0, d1 = WIN["decision"]
    m = [(0, SC0, 1.2, 1.3), (SC0, STOP, 1.2, 2.0), (STOP, LAB_END, 1.8, 1.6), (LAB_END, TSH, 1.4, 1.9), (TSH, BO_END, 1.6, 0.9),
         (BO_END, WIN["vision"][0], 0.7, 0.8), (WIN["vision"][0], WIN["click"][0], 0.9, 1.3), (WIN["click"][0], WIN["clue"][0], 0.3, 0.4),
         (WIN["clue"][0], d0, 0.4, 0.5), (d0, DEC_END, 0.6, 1.0), (DEC_END, d1, 1.2, 1.5),
         (d1, END0, 0.3 if PATH == "quiet" else 1.0, 1.2), (END0, TOTAL, 1.2, 1.4)]
    return [(round(a, 3), round(b, 3), la, lb) for a, b, la, lb in m if b > a]


def beds():
    return {"lab": [(0, BO_END)], "forest": [(BO_END, END0)], "station": []}


def ep_badge():
    """[FB 18.12.] „Schreibe am Anfang Folge 2 drauf“: großer Stempel FOLGE N am Anfang, danach klein oben rechts bis zum Schluss"""
    n = STATE["episode"]
    g = (f'<g id="epb" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<rect x="260" y="250" width="560" height="160" rx="18" fill="#0b0c10" fill-opacity=".94" stroke="{RED}" stroke-width="7"/>'
         f'<text x="540" y="348" font-size="92" fill="#ffffff" letter-spacing="4">FOLGE <tspan fill="{RED}">{n}</tspan></text>'
         f'<text x="540" y="392" font-size="24" fill="#9aa0b0" letter-spacing="5">20 KAMMERN · SERIE</text></g>')
    K.overlay(0, TOTAL, K.svg(g), z=6)
    tween(0.15, "#epb", 0.3, ease="back.out(2)", frm={"opacity": 0, "scale": 1.5, "svgOrigin": "540 330"}, opacity=1, scale=1)
    tween(3.45, "#epb", 0.5, ease="power3.inOut", svgOrigin="540 330", scale=0.4, x=392, y=-160)   # -> oben rechts
    # über Monster-Name/Info-Karte und Gegenstandskarte kurz ausblenden (die Karten brauchen die obere Bildhälfte)
    for h0, h1 in ((wr("the", 14.0 - SH) - 0.35, BO_END), (WIN["item"][0] - 0.2, WIN["vision"][0])):
        tween(h0, "#epb", 0.2, opacity=0, late=True)
        tween(h1, "#epb", 0.3, opacity=1, late=True)


def main():
    for b in (ORDER_QUIET if PATH == "quiet" else ORDER_RUN):
        b()
    ep_badge()
    K.finish_blinks()
    mute = [WIN["ending"], WIN["vote"]]
    grain = K.film_grain(HERE, TOTAL)
    caps_r = captions([], WORDS_R, lambda t: t, "capr_", last=BO_END + 0.05)
    extra = hud() + grain + caps_r + captions(mute, tmap=lambda t: t)
    html = K.page(TOTAL, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted([(round(t, 3), k) for t, k in TICKS] + TICKS_RAW), open(HERE / "assets" / "ticks.json", "w"))
    vo = [(a, b, f, fx, "vo_m07e2.mp3") for a, b, f, fx in VO_R + VO]
    beats = [dict(id=k, t=[v[0], v[1]]) for k, v in WIN.items()]
    plan = dict(state=STATE, draw=DRAW, total=TOTAL, beats=sorted(beats, key=lambda b: b["t"][0]),
                vo=vo, sfx=sound_plan(), beds=beds(), music=music_plan(),
                selection=dict(seq=[KM.ORDER[i] for i in HOPS["seq"]], times=HOPS["times"],
                               system="Schlangenlinie über alle 20 Kammern (K-07 leer seit Folge 1), endet auf K-08 (Kontinuität: Cliffhanger Folge 1)"),
                combo=D.combo(MON, ITEM), item_role="Grundfunktion: zeigt zweimal einen möglichen nächsten Moment (Vision rennen -> Boden bricht auf; zuletzt das gezogene Monster der nächsten Folge)")
    json.dump(plan, open(HERE / "assets" / "plan.json", "w"), ensure_ascii=False, indent=1)
    print("path", PATH, "scenes", len(K.scenes), "tweens", len(K.tl), "bytes", len(html), "total", TOTAL)


if __name__ == "__main__":
    main()
    if "--mix" in sys.argv:
        import mix
        mix.run()
