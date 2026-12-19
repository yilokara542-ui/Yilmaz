#!/usr/bin/env python3
"""KAMMERWELT · Serie m07 · Folge 2 „GEH LEISE“ – v3 nach dem MASTER-PRODUCTION-PROMPT (siehe KONZEPT-KAMMERWELT.md, DREHBUCH.md)

Ein animierter Horror-Kurzfilm statt Spielmenü:
  Hook (Monster schlägt gegen das Glas, Rotalarm) -> Titel „19 MONSTER. EIN AUSBRUCH. KEINER IST SICHER.“ ->
  weite Kammerwand, das Licht springt zufällig (gespeicherte Ziehung) -> Stopp K-08 -> Zoom durchs Glas ->
  er reagiert auf ein GERÄUSCH (Bolzen fällt), nicht auf dich -> Wald (Blau) -> Laborkiste (Orange) -> Kugel in 8 Stufen (Violett) ->
  Monster-Sicht unter der Erde -> „Bleib stehen“ -> Zapfen-Beweis -> Entscheidung -> Ende -> Cliffhanger Kammer 01 -> Abstimmung.
Kein Mini-HUD mehr. Farbsystem: ROT Gefahr/Monster · ORANGE Warnung/Labor · VIOLETT Vision/Kugel · BLAU Nacht/sicher · GRÜN Erfolg.

Run:  python3 build.py [episode.json|episode_B.json] [--mix]   ->  index.html (+ assets/mix.m4a)
Alle Zeiten sind FILMZEIT. Eine Sprachaufnahme (assets/vo_kw2.mp3), Stücke in VO platziert.
"""
import json
import math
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

at, tween, flicker, shake, scene, overlay, flash, blackout, uid = (K.at, K.tween, K.flicker, K.shake, K.scene,
                                                                  K.overlay, K.flash, K.blackout, K.uid)
svg, TICKS = K.svg, K.TICKS


def loop(*a, **kw):
    kw.setdefault("late", True)
    K.loop(*a, **kw)


W, H, INK, VIGN = K.W, K.H, K.INK, K.VIGN
# ---- Farbsystem (verbindlich, siehe KONZEPT)
RED = "#ff2a2a"        # Gefahr, Monster
ORANGE = "#ff8a2a"     # Warnung, Labor
VIOLET = "#b07cff"     # Visionen, Kugel
BLUE = "#5a8cff"       # Nacht, sichere Bereiche
GREEN = "#5dff9a"      # Erfolg
CRC = KM.ACC["crawler"]
ORB = VIOLET

_ITEM0 = C.item
C.item = lambda kind, p: R.draw(kind, p) if kind in R.FUNCS else _ITEM0(kind, p)

# ----------------------------------------------------------------- Folgen-Zustand (fest)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STATE = json.loads((HERE / (ARGS[0] if ARGS else "episode.json")).read_text())
SER = DR.load()["series"][STATE["series"]]["episodes"]
DRAW = SER[str(STATE["episode"])]
if (STATE["monster"], STATE["item"]) != (DRAW["monster"], DRAW["item"]):
    raise SystemExit("episode.json passt nicht zur gespeicherten Ziehung. Gezeigt = erzählt.")
MON, ITEM = STATE["monster"], STATE["item"]
if (MON, ITEM) != ("crawler", "seer_orb"):  # Ziehung unverändert (m07 Folge 2)
    raise SystemExit("Dieser Build gehört zu Serie m07 Folge 2 (crawler + seer_orb).")
PATH = STATE["path"]                       # quiet = SUCCESS, run = FAILED
M, IT = D.MONSTERS[MON], D.ITEMS[ITEM]
TI = KM.ORDER.index(MON)                   # 7 = K-08
TE = KM.ORDER.index("weeping_girl")        # 6 = K-07, seit Folge 1 leer
NX = SER["3"]["monster"]                   # echt gezogen: Monster der nächsten Folge
NXM = D.MONSTERS[NX]
NXI = KM.ORDER.index(NX)
NXK = NXM["kammer"].split("-")[1]          # "01"

# ----------------------------------------------------------------- Sprachplatzierung (Take von, Take bis, Filmstart)
# v5 (Neuproduktion 19.12.): EIN Take assets/vo_kw2n.mp3 (Viktor, eleven_v4). Schnittpunkte = Mitte gemessener Atempausen
# (10-ms-Fenster, < -42 dB, >= 60 ms; Liste in PRODUKTION.md). Wortanfänge der Transkription sind genau, Wortenden ~0,3 s zu spät.
RAW = json.load(open(HERE / "assets" / "words_kw2n.json"))["words"]
VOF = "vo_kw2n.mp3"
# [FB 19.12.] Cliffhanger = letzte Ladung der Seherkugel: eigene kurze Zeile (Viktor, eleven_v4, 1 Take), Wortzeiten aus dem Alignment
VOK = "vo_kw2n_kugel.mp3"
RAWS = {VOF: RAW, VOK: json.load(open(HERE / "assets" / "words_kw2n_kugel.json"))["words"]}


def _ws(text, after=0.0, f=VOF):
    """Startzeit eines Worts im TAKE"""
    for w in RAWS[f]:
        if w["start"] >= after - 1e-6 and w["text"].lower().strip('".,?!:…„“[]').rstrip(".") == text:
            return w["start"]
    raise KeyError(text)


VO, SIL = [], []


def place(a, b, word, film, f=VOF):
    """Take-Stück a..b so legen, dass `word` (erstes Wort im Stück) bei `film` beginnt; gibt den Versatz zurück"""
    off = round(film - _ws(word, a, f), 3)
    VO.append((a, b, round(a + off, 3), f))
    return off


# 1 Hook (Wald) + 2 Labor: „Eine Nacht ist vorbei …“ bis „… wählt die nächste.“ – ein Stück, natürliche Pausen
o = place(0.0, 19.48, "eine", 0.10)
SEL0 = round(_ws("das", 17.5) + o - 0.55, 3)     # das Licht beginnt zu springen
STOP = round(19.21 + o + 1.45, 3)               # nach „nächste.“ läuft die Auswahl aus (Ticks), harter Stopp auf K-08
# 3 Ausbruch … 6 Kugel: „Kammer acht …“ bis „Und dann …“
o = place(19.48, 42.70, "kammer", STOP + 0.45)
_DANN = 42.49 + o
SIL.append((round(_DANN + 0.05, 2), round(_DANN + 0.55, 2)))      # Stille vor dem Biss in der Kugel
ORB_END = round(SIL[-1][1] + 0.62, 2)
# 7 „Unter dir: ein Klicken. Bleib stehen.“
o = place(42.70, 45.52, "unter", ORB_END + 0.12)
_ST = 45.30 + o
SIL.append((round(_ST + 0.05, 2), round(_ST + 0.85, 2)))          # erstarren: Stille
# 8 Zapfen … 9 zwei Monster … 10 Entscheidung
o = place(45.52, 69.95, "ein", SIL[-1][1] + 0.10)
DEC_END = round(69.69 + o + 0.25, 2)
D1 = round(DEC_END + 2.35, 2)                   # nach 3-2-1 (0,75 s je Zahl)
BLK0 = None
if PATH == "quiet":
    o = place(69.95, 80.44, "du", D1 + 0.05)     # Schuhe aus … summen … Tropfen ziehen weg … „Vor der Tür: wieder das Klicken.“
    _KL = 80.28 + o
    SIL.append((round(_KL + 0.05, 2), round(_KL + 0.65, 2)))      # Stille vor dem Schuhwurf / Hochschnellen
    o = place(80.44, 84.21, "du", SIL[-1][1] + 0.08)
    END0 = round(83.98 + o + 0.45, 2)
    o = place(84.21, 88.03, "nacht", END0 + 0.15)   # Nacht zwei: überlebt. Zwei Monster sind jetzt frei.
    CLF = round(87.88 + o + 1.0, 2)
    SIL.append((round(87.88 + o + 0.1, 2), round(CLF - 0.05, 2)))
else:
    o = place(88.03, 92.25, "du", D1 + 0.05)     # Du rennst. … Genau wie in der Kugel.
    _KU = 92.05 + o
    END0 = round(_KU + 1.0, 2)
    SIL.append((round(END0 - 0.75, 2), round(END0 - 0.05, 2)))   # Blackout nach dem Biss
    BLK0 = SIL[-1][0]                                   # Beginn des Blackouts (FAILED)
    o = place(92.25, 96.22, "nacht", END0 + 0.15)   # Nacht zwei: nicht überlebt. Jeder Schritt war ein Signal.
    CLF = round(96.07 + o + 0.9, 2)
# Cliffhanger: „Die Kugel glüht ein letztes Mal. Sie zeigt das Labor. Kammer eins. Das Glas bricht. Dann ist sie leer.“
# (zweiter Take; gemessene Pausen: 2,07–2,75 · 3,79–4,42 · 5,20–5,73 · 6,68–7,25 · Ende 8,22)
o = place(0.0, 8.30, "die", CLF + 0.15, VOK)
SIL.append((round(5.24 + o, 2), round(5.68 + o, 2)))           # Stille zwischen „Kammer eins.“ und „Das Glas bricht.“
CTA0 = round(8.22 + o + 0.45, 2)
o = place(98.67, 101.95, "rennen", CTA0 + 0.15)  # [flüsternd] Rennen oder leise? Schreib A oder B.
TOTAL = round(101.95 + o + 0.9, 2)


def _words(vo):
    out = []
    for src, raw in RAWS.items():
        tag = False
        for w in raw:
            if w["text"].startswith("["):
                tag = True
            if tag:
                tag = not w["text"].endswith("]")
                continue
            for a, b, f, ff in vo:
                if ff == src and a <= w["start"] < b:
                    out.append(dict(w, fs=round(f + w["start"] - a, 3), fe=round(f + min(w["end"], b) - a, 3), fx=""))
    return sorted(out, key=lambda w: w["fs"])


WORDS = _words(VO)
FOREST0 = None   # gesetzt nach wt()


def _key(w):
    return w["text"].lower().strip('".,?!:…„“').rstrip(".")


def wt(text, after=0.0):
    for w in WORDS:
        if w["fs"] >= after - 1e-6 and _key(w) == text.lower():
            return w["fs"]
    raise KeyError(text)


def we(text, after=0.0):
    for w in WORDS:
        if w["fs"] >= after - 1e-6 and _key(w) == text.lower():
            return w["fe"]
    raise KeyError(text)


FOREST0 = round(wt("im", STOP) - 0.15, 3)   # „Im Wald hebt sich der Boden.“
LAB0 = round(wt("unter") - 0.12, 3)          # „Unter dem Wald, im Labor …“
K.DEFS = K.DEFS.replace("</defs>", Fo.DEFS + "</defs>") if "fsky" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", (
    f'<radialGradient id="orbg"><stop offset="0" stop-color="{ORB}" stop-opacity=".75"/><stop offset="1" stop-color="{ORB}" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="orangeg"><stop offset="0" stop-color="#ff8a2a" stop-opacity=".7"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="alarmg"><stop offset="0" stop-color="#ff2a2a" stop-opacity=".65"/><stop offset="1" stop-color="#ff2a2a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="blueg"><stop offset="0" stop-color="#7aa6ff" stop-opacity=".45"/><stop offset="1" stop-color="#7aa6ff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="warmg"><stop offset="0" stop-color="#ffd27a" stop-opacity=".75"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="moonray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fbcff" stop-opacity=".22"/><stop offset="1" stop-color="#9fbcff" stop-opacity="0"/></linearGradient>'
    '</defs>'), 1) if 'id="orangeg"' not in K.DEFS else K.DEFS

WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


def hero(x, y, s, expr="neutral", item=True, back=False):
    return K.hero_at(x, y, s, expr, item=ITEM if item else None, back=back)


def pop(sel, t, origin="540 300", s0=1.7):
    tween(t, sel, 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": s0, "svgOrigin": origin}, opacity=1, scale=1)


# ----------------------------------------------------------------- Bausteine
def night(p=""):
    """BLAU = Nacht: Mondlicht-Schicht (kalt, aufgehellt) + Lichtstrahlen; dunkel, aber lesbar"""
    return (f'<rect width="{W}" height="{H}" fill="#3a5cff" opacity=".10" style="mix-blend-mode:screen"/>'
            f'<path d="M640,0 L900,0 L620,1920 L260,1920z" fill="url(#moonray)" opacity=".6" style="mix-blend-mode:screen"/>'
            f'<path d="M940,0 L1080,0 L1080,700 L780,1920 L640,1920z" fill="url(#moonray)" opacity=".35" style="mix-blend-mode:screen"/>')


def motes(p, n=16, seed=1, col="#cfe0ff", y0=200, y1=1700, r=(2, 5)):
    rng = random.Random(seed)
    return "".join(f'<circle id="{p}mt{k}" cx="{rng.randint(20, 1060)}" cy="{rng.randint(y0, y1)}" r="{rng.uniform(*r):.1f}" fill="{col}" '
                   f'opacity="{rng.uniform(.25, .7):.2f}"/>' for k in range(n))


def motes_anim(p, t0, t1, n=16, seed=1, rise=-70):
    rng = random.Random(seed + 7)
    for k in range(n):
        per = rng.uniform(1.6, 2.8)
        loop(t0, t1, f"#{p}mt{k}", per, {"x": 0, "y": 0}, {"x": rng.uniform(-40, 40), "y": rise * rng.uniform(.5, 1.2)})


def crawler_rise(p, x, ground, s, rot=0):
    """THE CRAWLER bricht aus dem Boden. Gruppe {p}cr (startet versenkt), Rig {p}C, Riss {p}ck, Brocken {p}e0..7, Glühen {p}gw"""
    sink = round(1200 * s)
    dirt = "".join(f'<path id="{p}e{k}" d="M{x + dx},{ground} l14,-10 l12,8 l-6,14 l-16,2z" fill="#3a2c1c" stroke="{INK}" stroke-width="3" opacity="0"/>'
                   for k, dx in enumerate((-160, -110, -60, -10, 40, 90, 140, 180)))
    return (f'<g id="{p}gw" opacity="0"><ellipse cx="{x}" cy="{ground - 60}" rx="{520 * s + 160:.0f}" ry="{420 * s + 120:.0f}" fill="url(#orangeg)"/></g>'
            f'<clipPath id="{p}cc"><rect x="-400" y="-2400" width="1880" height="{ground + 2400}"/></clipPath>'
            f'<g clip-path="url(#{p}cc)"><g id="{p}cr" transform="translate(0,{sink})"><g transform="translate({x},{ground}) rotate({rot}) scale({s})">{B.draw(MON, p + "C")}</g></g></g>'
            f'<path id="{p}ck" d="M{x - 230},{ground} l60,-8 l40,12 l50,-14 l46,10 l40,-12 l60,10 l50,-8" stroke="#000" stroke-width="12" fill="none" opacity="0"/>'
            + dirt)


def rise_anim(p, t, dur=0.35, glow=True):
    at(t - 0.15, f"#{p}ck", opacity=1)
    tween(t, f"#{p}cr", dur, ease="power3.out", y=0, late=True)
    if glow:
        tween(t, f"#{p}gw", 0.3, opacity=0.9, late=True)
    for k in range(8):
        rng = random.Random(k + 40)
        tween(t, f"#{p}e{k}", 0.8, ease="power2.out", frm={"opacity": 1, "x": 0, "y": 0},
              x=rng.uniform(-200, 200), y=rng.uniform(-460, -160), rotation=rng.uniform(-200, 200), opacity=0)


def sink_anim(p, t, s, dur=0.45):
    tween(t, f"#{p}cr", dur, ease="power2.in", y=round(1200 * s), late=True)
    tween(t, f"#{p}gw", dur, opacity=0, late=True)


def ripple(p, k, x, y, r=60, col=None, sw=5):
    return f'<ellipse id="{p}r{k}" cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.28:.0f}" fill="none" stroke="{col or ORANGE}" stroke-width="{sw}" opacity="0"/>'


def ripple_anim(sel, t, s1=4.0, dur=0.9, op=0.9):
    tween(t, sel, dur, ease="power2.out", frm={"opacity": op, "scale": 0.3, "transformOrigin": "50% 50%"}, opacity=0, scale=s1)


def big_orb(p, cx, cy, s, inside=""):
    """Seherkugel groß (Rig {p}o). Inhalt liegt IN der Glaskugel (Gruppe {p}vs). Risse {p}gk0..3, Schein {p}ha."""
    ox, oy, r = cx, cy - 30 * s, 120 * s
    segs = (f"l{-r * 0.5:.0f},{-r * 0.3:.0f} l{-r * 0.3:.0f},{-r * 0.5:.0f}", f"l{r * 0.6:.0f},{-r * 0.1:.0f} l{r * 0.3:.0f},{-r * 0.5:.0f}",
            f"l{-r * 0.2:.0f},{r * 0.6:.0f} l{-r * 0.5:.0f},{r * 0.3:.0f}", f"l{r * 0.4:.0f},{r * 0.5:.0f} l{r * 0.1:.0f},{r * 0.4:.0f}")
    cracks = "".join(f'<path id="{p}gk{k}" d="M{ox:.0f},{oy:.0f} {d}" stroke="#f4eaff" stroke-width="{3 + s:.0f}" fill="none" '
                     f'stroke-dasharray="900" stroke-dashoffset="900"/>' for k, d in enumerate(segs))
    return ((f'<circle id="{p}ha" cx="{ox:.0f}" cy="{oy:.0f}" r="{r * 2.2:.0f}" fill="url(#orbg)" opacity=".2"/>'
             f'<g transform="translate({cx},{cy}) scale({s})">{R.draw(ITEM, p + "o")}</g>'
             f'<clipPath id="{p}oc"><circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r - 3 * s:.0f}"/></clipPath>'
             f'<g clip-path="url(#{p}oc)"><g id="{p}vs" opacity="0">{inside}</g></g>'
             f'<path d="M{ox + r * 0.25:.0f},{oy - r * 0.88:.0f} Q{ox + r * 0.85:.0f},{oy - r * 0.7:.0f} {ox + r * 0.88:.0f},{oy - r * 0.1:.0f} '
             f'Q{ox + r * 0.6:.0f},{oy - r * 0.6:.0f} {ox + r * 0.25:.0f},{oy - r * 0.78:.0f}z" fill="#fff" opacity=".3"/>' + cracks),
            (ox, oy, r))


def shoe1(X, y, s=1.0):
    return (f'<path d="M{X - 60 * s:.0f},{y} Q{X - 64 * s:.0f},{y - 36 * s:.0f} {X - 30 * s:.0f},{y - 42 * s:.0f} L{X + 6 * s:.0f},{y - 46 * s:.0f} '
            f'Q{X + 26 * s:.0f},{y - 26 * s:.0f} {X + 58 * s:.0f},{y - 18 * s:.0f} Q{X + 72 * s:.0f},{y - 8 * s:.0f} {X + 66 * s:.0f},{y} Z" '
            f'fill="#1d1f26" stroke="{INK}" stroke-width="{4 * s:.1f}" stroke-linejoin="round"/>'
            f'<rect x="{X - 62 * s:.0f}" y="{y - 8 * s:.0f}" width="{130 * s:.0f}" height="{10 * s:.0f}" rx="{4 * s:.0f}" fill="#d8d7dc" stroke="{INK}" stroke-width="{2 * s:.1f}"/>'
            + "".join(f'<path d="M{X - 18 * s + k * 10 * s:.0f},{y - 42 * s + k * 4 * s:.0f} l{12 * s:.0f},{6 * s:.0f}" stroke="#9aa0b0" stroke-width="{3 * s:.1f}"/>' for k in range(3)))


def shoes(p, x, y, s=1.0, op=1.0):
    return f'<g id="{p}" opacity="{op}">{shoe1(x - 40 * s, y, s)}{shoe1(x + 80 * s, y, s)}</g>'


def soil(p, y0, seed=3, warm=False):
    rng = random.Random(seed)
    roots = "".join(f'<path d="M{x},{y0} q{rng.randint(-60, 60)},{rng.randint(80, 160)} {rng.randint(-40, 40)},{rng.randint(200, 360)}" stroke="#3a2a1a" stroke-width="{rng.randint(6, 14)}" fill="none" stroke-linecap="round"/>'
                    for x in (140, 330, 610, 820, 980))
    stones = "".join(f'<ellipse cx="{rng.randint(40, 1040)}" cy="{rng.randint(y0 + 80, 1880)}" rx="{rng.randint(14, 40)}" ry="{rng.randint(10, 24)}" fill="#2a2620" stroke="{INK}" stroke-width="3"/>'
                     for _ in range(16))
    return (f'<rect x="-100" y="{y0}" width="1280" height="{H - y0 + 100}" fill="{"#24140a" if warm else "#17110b"}"/>'
            f'<rect x="-100" y="{y0 + 220}" width="1280" height="{H - y0}" fill="#120d08"/>'
            f'<path d="M-100,{y0} H1180" stroke="#3a2c1c" stroke-width="12"/>' + roots + stones)


def face_cu(x, cy, s, expr, item=False):
    """Gesichts-Nahaufnahme: Gesichtsmitte bei (x, cy) (Kopf liegt ca. 610 Einheiten über den Füßen)"""
    return hero(x, round(cy + 610 * s), s, expr, item=item)


def barefoot(h):
    sig = f'fill="{O.LIMB}" stroke="{O.INK}" stroke-width="2" stroke-linejoin="round"'
    assert h.count(sig) >= 2, "Schuh-Signatur nicht gefunden"
    return (h.replace(sig, f'fill="{O.SKIN}" stroke="{O.INK}" stroke-width="2" stroke-linejoin="round"')
            .replace('stroke="#2c2d36" stroke-width="3"', 'stroke="none" stroke-width="3"'))


def shoe_class(pid, h):
    sig = f'fill="{O.LIMB}" stroke="{O.INK}" stroke-width="2" stroke-linejoin="round"'
    assert h.count(sig) >= 2
    return h.replace(sig, f'class="sh{pid}" ' + sig)


def forest(p, seed, horizon=1150, ground=1500, path=True, bushes=True, gap=None, dark=0.35):
    return (Fo.forest_bg(p, seed=seed, horizon=horizon, ground=ground, path=path, bushes=bushes, gap=gap)
            + f'<rect width="{W}" height="{H}" fill="#010204" opacity="{dark}"/>' + night(p))


TICKS_RAW, SFX = [], []


def sfx(f, t, g=0, a=0, b=None, fx=""):
    SFX.append((f, a, b, round(t, 3), g, fx))


def tick(t, kind):
    TICKS.append((round(t, 3), kind))


# ================================================================= Weeping Girl (bekannt aus Folge 1): unsichtbar, nur ihre schwarzen Tränen
WG = "weeping_girl"
WGC = KM.ACC[WG]
TEAR = "#0a0b10"


def girl(p, x, y, s, op=0.0):
    """THE WEEPING GIRL, Füße bei (x, y); äußere Gruppe {p}w. Fast unsichtbar: nur ein Flimmer-Umriss (Kanon F1)."""
    return (f'<g id="{p}w" opacity="{op}"><g transform="translate({x},{y}) scale({s})" style="filter:drop-shadow(0 0 18px {WGC})">'
            f'{B.draw(WG, p)}</g></g>')


def fall_drop(i, x, y0, y1, r=10):
    """fallender schwarzer Tropfen {i} + Aufschlag-Ring {i}s (dunkel, mit hellem Rand)"""
    return (f'<g id="{i}" opacity="0"><path d="M{x},{y0 - r * 2.4} Q{x + r},{y0 - r * 0.2} {x},{y0 + r} Q{x - r},{y0 - r * 0.2} {x},{y0 - r * 2.4}z" '
            f'fill="{TEAR}" stroke="#bfe0f0" stroke-width="3" style="filter:drop-shadow(0 0 6px #9fc4d8)"/></g>'
            f'<ellipse id="{i}s" cx="{x}" cy="{y1}" rx="{r * 1.8:.0f}" ry="{r * 0.6:.0f}" fill="none" stroke="#9fc4d8" stroke-width="3" opacity="0"/>'
            f'<ellipse id="{i}p" cx="{x}" cy="{y1}" rx="{r * 1.5:.0f}" ry="{r * 0.5:.0f}" fill="{TEAR}" opacity="0"/>')


def drop_anim(i, t, y0, y1, dur=0.45, sound=True):
    at(t, f"#{i}", opacity=1, y=0)
    tween(t, f"#{i}", dur, ease="power2.in", y=y1 - y0, late=True)
    at(t + dur, f"#{i}", opacity=0)
    at(t + dur, f"#{i}p", opacity=0.9)
    tween(t + dur, f"#{i}s", 0.5, ease="power2.out", frm={"opacity": 0.9, "scale": 0.3, "transformOrigin": "50% 50%"}, opacity=0, scale=1.6)
    if sound:
        tick(t + dur, "drip")
    return t + dur


def inv_bar(t0, t1, rows, change=None):
    """[FB 19.12.] Inventar-Leiste, kurz, wenn sich etwas ändert. rows = [(Name, Ladungen, Max)], change = (Zeile, Zeit, neu)"""
    q = uid("IV")
    h = 64 + 54 * len(rows)
    g = [f'<g id="{q}" opacity="0" font-family="Montserrat" font-weight="900">'
         f'<rect x="36" y="236" width="430" height="{h}" rx="14" fill="#0b0c10" fill-opacity=".9" stroke="#9aa0b0" stroke-width="3"/>'
         f'<text x="58" y="282" font-size="26" letter-spacing="4" fill="#9aa0b0">INVENTAR</text>']
    for k, (name, n, mx) in enumerate(rows):
        y = 330 + 54 * k
        g.append(f'<text x="58" y="{y}" font-size="34" fill="#fff">{name}</text>')
        for j in range(mx):
            col = VIOLET if "KUGEL" in name else "#ffd27a"
            g.append(f'<rect id="{q}b{k}_{j}" x="{300 + 42 * j}" y="{y - 28}" width="30" height="30" rx="5" '
                     f'fill="{col if j < n else "none"}" stroke="{col}" stroke-width="4"/>')
    g.append('</g>')
    overlay(t0, t1, svg("".join(g)), z=5)
    tween(t0, f"#{q}", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    tick(t0, "beep")
    if change:
        k, tc, n = change
        for j in range(rows[k][2]):
            if j >= n:
                tween(tc, f"#{q}b{k}_{j}", 0.25, attr={"fill-opacity": 0}, late=True)
                flicker(f"#{q}b{k}_{j}", tc, [(0, 1), (0.08, 0.2), (0.16, 1), (0.24, 0.3)])
        tick(tc, "click")
    tween(t1 - 0.3, f"#{q}", 0.3, opacity=0, x=-40, late=True)


# ================================================================= 1  HOOK (Bild 1): Wald direkt nach Folge 1 – hinter ihm fallen ihre Tränen
def b_hook_forest():
    t0, t1 = 0.0, LAB0
    beat("hook", t0, t1)
    p = uid("HF")
    G = 1300
    hp, hh = K.hero_at(540, G, 0.78, "fear", item="flashlight", back=True)
    xs = [(300, 1380), (760, 1400), (420, 1420), (650, 1360), (560, 1350), (230, 1430), (840, 1390), (480, 1400), (610, 1420)]
    dr = "".join(fall_drop(f"{p}d{k}", x, -40, y - 30, 17) for k, (x, y) in enumerate(xs))
    inner = (forest(p, seed=5, horizon=1060, ground=G - 40, path=True, dark=0.4) + motes(p, 18, 2)
             + f'<ellipse cx="540" cy="{G - 380}" rx="260" ry="190" fill="url(#warmg)" opacity=".55"/>'     # Lampe leuchtet nach vorn (1 Balken)
             + f'<g id="w{hp}">{hh}</g>' + dr + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    tween(t0, cam, t1 - t0 - 0.4, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 62%"}, scale=1.14)
    motes_anim(p, t0, t1, 18, 2)
    # er geht von uns weg (Rückansicht, wird kleiner), dreht sich NICHT um (Regel aus Folge 1)
    tween(t0, f"#w{hp}", t1 - t0, ease="none", scale=0.82, y=-70, svgOrigin=f"540 {G}")
    times = [0.35, 1.2, 2.3, 3.1, 4.6, 5.5, 6.6, 9.3, 10.2]
    tw_ = wt("weg") - 0.35
    times[4] = tw_                                  # „… nicht weg.“: ein Tropfen direkt hinter seiner Ferse
    for k, ((x, y), tt) in enumerate(zip(xs, times)):
        if tt < t1 - 0.6:
            drop_anim(f"{p}d{k}", tt, -40, y - 30, 0.5)
    K.walk(hp, t0 + 0.05, tw_ + 0.4, 0, step=0.55)
    K.tremble(hp, tw_ + 0.5, tw_ + 1.5, 3)                      # zuckt zusammen – dreht sich aber nicht um
    K.walk(hp, tw_ + 1.6, t1 - 0.5, 0, step=0.55)
    tick(tw_ + 0.5, "breath")
    # Übergang: die Kamera fällt durch den Waldboden nach unten ins Labor
    tween(t1 - 0.4, cam, 0.4, ease="power3.in", y=-900, scale=1.5, late=True)
    tick(t1 - 0.4, "whoosh")
    sfx("sfx_child.mp3", 0.3, -15, 0.4, 0.4 + t1, ",lowpass=f=1600,aecho=0.8:0.6:60:0.3,afade=t=in:d=0.8,afade=t=out:st=%.2f:d=0.8" % (t1 - 1.0))
    sfx("sfx_sting1.mp3", 0.0, -8)
    inv_bar(wt("ihr") - 0.1, wt("hinter") + 0.3, [("LAMPE", 1, 3)])


# ================================================================= 2  LABOR 03:17 + AUSWAHL (LAB0 – STOP+0,62)
SEL_END = round(STOP + 0.62, 3)
HOPS = {}


def hop_plan():
    """Echte Zufallsfolge aus der gespeicherten Ziehung (draw20.path mit reel_seed) – endet auf K-08.
    Schnell -> immer langsamer -> fast Stopp auf der Nachbarkammer -> Sprung auf das Ergebnis."""
    seq = DR.path(DRAW["reel_seed"], TI, n=20, hops=(19, 23))
    n = len(seq)
    span = (STOP - 0.62) - SEL0
    r = 1.13
    base = span * (r - 1) / (r ** (n - 1) - 1)
    t, times = SEL0, []
    for j in range(n - 1):
        times.append(round(t, 3))
        t += base * r ** j
    times.append(STOP)
    return seq, times


def b_lab_select():
    p = "LW"
    seq, times = hop_plan()
    HOPS.update(seq=seq, times=times)
    beat("lab", LAB0, SEL0)
    beat("selection", SEL0, SEL_END)
    wall = KM.wall(p, lit=True, dark=0.0)
    ex, ey = KM.cell_xy(TE)
    gx, gy, gw, gh = ex + 14, ey + 30, KM.CW - 28, KM.CH - 82
    mx_, my_ = gx + gw / 2, gy + gh * 0.5
    broken = (f'<g>' + "".join(f'<path d="M{mx_:.0f},{my_:.0f} {d}" stroke="#e8fff0" stroke-width="4" fill="none" opacity=".85"/>'
                               for d in ("l-40,-50 l20,-46 l-30,-40", "l50,-24 l24,-60", "l-60,20 l-30,60", "l20,70 l-24,60"))
              + f'<text x="{mx_:.0f}" y="{gy + gh - 18:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="{RED}" letter-spacing="3">LEER</text></g>')
    wall = wall[:wall.rindex("</g>")] + broken + "</g>"
    tick_card = (f'<g id="{p}tc" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
                 f'<rect x="170" y="1290" width="740" height="120" rx="18" fill="#0b0c10" fill-opacity=".94" stroke="#ffd23a" stroke-width="6"/>'
                 + "".join(f'<text id="{p}tn{i}" x="540" y="1370" font-size="54" fill="#fff" opacity="0">'
                           f'<tspan fill="{RED}">{D.MONSTERS[k]["kammer"]}</tspan> {D.MONSTERS[k]["name"].replace("THE ", "")}</text>'
                           for i, k in enumerate(KM.ORDER)) + '</g>')
    clock = (f'<g id="{p}ck" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="300" y="250" width="480" height="190" rx="20" fill="#0b0c10" fill-opacity=".92" stroke="{ORANGE}" stroke-width="6"/>'
             f'<text x="540" y="395" font-size="150" fill="{ORANGE}" letter-spacing="6">03:17</text></g>')
    inner = (wall + f'<rect id="{p}rl" x="-600" y="-600" width="{W+1200}" height="{H+1200}" fill="{ORANGE}" opacity="0" style="mix-blend-mode:screen"/>'
             + K.beacon(60, 300, 22) + K.beacon(1020, 300, 22) + VIGN)
    sid = scene(LAB0, SEL_END, inner, cam=None, bg="#05060a")
    overlay(LAB0, SEL_END, svg(clock + tick_card), z=5)
    at(LAB0, f"#{p}hdr", opacity=0)
    cam, wd = f"#{sid}c", f"#{p}wd"
    at(LAB0, wd, svgOrigin="0 0", smoothOrigin=False)
    for i, key in enumerate(KM.ORDER):
        if i != TE:
            BM.life(key, f"{p}m{i}_", LAB0, SEL_END, seed=10 + i)
    at(LAB0, f"#{p}mw{TE}", opacity=0)
    at(LAB0, f"#{p}led{TE}", attr={"fill": RED})
    BS, BX, BY = 0.9, 540 - 0.9 * 540, 330 - 0.9 * 200
    # Ankunft von oben (aus dem Waldboden), dann langsamer Push auf die ganze Wand
    tween(LAB0, cam, 0.5, ease="power3.out", frm={"y": 700, "scale": 1.3, "transformOrigin": "50% 40%"}, y=0, scale=1.0)
    tween(LAB0, wd, SEL0 - LAB0, ease="sine.inOut", frm={"x": BX, "y": BY, "scale": BS}, x=BX + 10, y=BY - 20, scale=BS * 1.02)
    for i in range(20):
        at(LAB0, f"#{p}dk{i}", opacity=0.3)
    loop(LAB0, SEL_END, f"#{sid} .bcn", 0.5, {"opacity": 0.2}, {"opacity": 1})
    tc_ = wt("drei", LAB0) - 0.05
    pop(f"#{p}ck", tc_, "540 345", 1.8)
    tick(tc_, "stamp")
    sfx("sfx_lab.mp3", LAB0, -6, 0, 1.0, ",afade=t=out:st=0.6:d=0.4")
    loop(tc_, SEL0 + 0.4, f"#{p}rl", 0.6, {"opacity": 0.0}, {"opacity": 0.16})
    # „Neunzehn Kammern sind noch zu.“ – Reihe für Reihe flackern die geschlossenen Kammern auf
    tn = wt("neunzehn", LAB0)
    for i in range(20):
        if i != TE:
            r_ = i // 4
            flicker(f"#{p}dk{i}", tn + 0.12 * r_, [(0, 0.3), (0.06, 0.0), (0.12, 0.3), (0.2, 0.0)])
    tick(tn, "click")
    tween(SEL0 - 0.3, f"#{p}ck", 0.3, ease="power2.in", opacity=0, y=-40, late=True)
    # Auswahl: das Licht springt zufällig, wird langsamer, Zögern, Stopp
    for i in range(20):
        at(SEL0, f"#{p}dk{i}", opacity=0.45)
    tween(SEL0 - 0.1, f"#{p}tc", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
    prev = None
    for j, (c, ta) in enumerate(zip(seq, times)):
        x0, y0 = KM.cell_xy(c)
        cxw, cyw = x0 + KM.CW / 2, y0 + KM.CH / 2
        z = BS * (1.0 + 0.25 * (j / len(seq)) ** 2)
        fx = BX + (540 - (BX + BS * cxw)) * 0.18
        fy = BY + (900 - (BY + BS * cyw)) * 0.18
        d = min(0.5, max(0.08, (times[j + 1] - ta) if j + 1 < len(times) else 0.2))
        if j < len(seq) - 1:
            tween(ta, wd, d, ease="sine.out", x=round(fx - (z - BS) * 540, 1), y=round(fy - (z - BS) * 900, 1), scale=round(z, 3), late=True)
        if prev is not None:
            at(ta, f"#{p}mk{prev}", opacity=0)
            at(ta, f"#{p}dk{prev}", opacity=0.45)
            at(ta, f"#{p}sp{prev}", opacity=0)
            at(ta, f"#{p}tn{prev}", opacity=0)
        at(ta, f"#{p}mk{c}", opacity=1)
        at(ta, f"#{p}dk{c}", opacity=0)
        at(ta, f"#{p}sp{c}", opacity=0.7)
        at(ta, f"#{p}tn{c}", opacity=1)
        tick(ta, "tick")
        if c != TE and j + 1 < len(times) and times[j + 1] - ta > 0.2:
            BM.react(KM.ORDER[c], f"{p}m{c}_", ta + 0.02)
        prev = c
    at(STOP, f"#{p}mk{TI}", attr={"stroke": RED})
    at(STOP, f"#{p}led{TI}", attr={"fill": RED})
    at(STOP, f"#{p}tc rect", attr={"stroke": RED})
    for i in range(20):
        if i != TI:
            tween(STOP, f"#{p}dk{i}", 0.2, opacity=0.9, late=True)
    flash(STOP, "#ffffff", 0.5, 0.18)
    shake(cam, STOP, 20, 6)
    BM.react(MON, f"{p}m{TI}_", STOP + 0.03)
    tick(STOP, "land")
    sfx("sfx_alarm.mp3", STOP, -8, 0, 1.6, ",afade=t=out:st=1.0:d=0.6")
    sfx("sfx_sting2.mp3", STOP, -2)
    x, y, s = KM.cam_cell(TI, 5.2, fy=760)
    tween(STOP + 0.28, wd, SEL_END - STOP - 0.28, ease="power3.in", x=x, y=y, scale=s, late=True)
    tween(STOP + 0.28, f"#{p}tc", 0.15, opacity=0, late=True)
    tick(STOP + 0.28, "whoosh")


# ================================================================= 3  VORSTELLUNG – gezeigt, nicht erklärt: ein Bolzen fällt, er reagiert auf das GERÄUSCH
def b_intro():
    t0 = SEL_END
    t1 = FOREST0
    beat("intro", t0, t1)
    p = uid("IN")
    u = 760 / KM.CW
    cx0, cy0, cw, ch = 160, 300, 760, KM.CH * u
    floor_y = round(cy0 + ch + 30)
    big = KM.defs(p) + KM.chamber(p, TI, cx0, cy0, cw, ch, lit=True, glass=True)
    gy_ = cy0 + 30 * u + (ch - 82 * u) * 0.45
    shards_, _ = K.shards(p, 620, gy_, n=24, seed=7)
    name = (f'<g id="{p}nm" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text x="540" y="250" font-size="36" letter-spacing="10" fill="{ORANGE}">KAMMER 08</text>'
            f'<text x="540" y="350" font-size="112" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">THE <tspan fill="{RED}">CRAWLER</tspan></text></g>')
    bolt = (f'<g id="{p}bt"><g transform="translate(860,40)"><path d="M-22,-12 L22,-12 L30,0 L22,12 L-22,12 L-30,0z" fill="#8a8f9c" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-8" y="12" width="16" height="44" fill="#6a6f7c" stroke="{INK}" stroke-width="4"/></g></g>')
    rings = "".join(ripple(p, k, 860, floor_y + 60, 70) for k in range(3))
    hole = (f'<g id="{p}ho" opacity="0"><ellipse cx="560" cy="{floor_y + 50}" rx="300" ry="62" fill="#000"/>'
            f'<path d="M260,{floor_y + 50} l40,-24 l50,18 l60,-26 l70,20 l60,-22 l60,18 l60,-20 l40,26" stroke="#3a3f4c" stroke-width="10" fill="none"/></g>')
    ox_ = f"{p}x_"
    bx, base = 540, cy0 + ch - 60 * u
    inner = (f'<rect width="{W}" height="{H}" fill="#0a0806"/>'
             + "".join(f'<rect x="{x}" y="0" width="26" height="{H}" fill="#141016"/>' for x in range(-20, 1100, 140))
             + f'<rect x="0" y="{floor_y}" width="{W}" height="{H - floor_y}" fill="#100c0a"/>'
             + "".join(f'<path d="M{x},{floor_y} L{x * 1.6 - 324:.0f},{H}" stroke="#1c1612" stroke-width="4"/>' for x in range(0, 1100, 120))
             + f'<circle cx="540" cy="900" r="760" fill="url(#orangeg)" opacity=".22"/>'     # ORANGE = Labor
             + big + hole + rings + bolt + shards_
             + f'<g id="{p}ox" opacity="0">{B.fitted(MON, ox_, bx, base, 640, 800)[0]}</g>'
             + f'<rect id="{p}rl" x="-600" y="-600" width="{W+1200}" height="{H+1200}" fill="{RED}" opacity="0" style="mix-blend-mode:screen"/>'
             + name + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#0a0806")
    cam = f"#{sid}c"
    mp = f"{p}m{TI}_"
    BM.life(MON, mp, t0, t1, seed=31)
    # Ankunft durch das Glas
    tween(t0, cam, 0.7, ease="power3.out", frm={"scale": 1.9, "transformOrigin": "54% 40%"}, scale=1.0)
    at(t0, f"#{p}sp{TI}", opacity=0.5)
    pop(f"#{p}nm", wt("the", t0) - 0.08, "540 320", 1.6)
    tick(wt("the", t0) - 0.08, "stamp")
    # „Er sieht nichts.“ – Nahaufnahme Kopf: keine Augen, nur Mandibeln und Fühler
    tse = wt("sieht", t0) - 0.3
    tween(tse - 0.2, f"#{p}nm", 0.25, opacity=0, late=True)
    hx, hy, _ = _head_in(cx0, cy0, cw, ch)
    tween(tse, cam, 0.7, ease="power2.inOut", scale=2.4, transformOrigin=f"{100 * hx / W:.1f}% {100 * (hy + 30) / H:.1f}%", late=True)
    tween(tse + 0.6, f"#{mp}ml", 0.12, ease="power3.out", rotation=-24, svgOrigin=BM._o(MON, "ml"), late=True)
    tween(tse + 0.6, f"#{mp}mr", 0.12, ease="power3.out", rotation=24, svgOrigin=BM._o(MON, "mr"), late=True)
    tick(tse + 0.6, "skitter")
    # „Aber er spürt …“ – Kamera zurück; oben löst sich ein Bolzen und fällt neben die Kammer
    tab = wt("aber", tse)
    tween(tab - 0.35, cam, 0.55, ease="power2.inOut", scale=1.0, late=True)
    tf = tab + 0.15
    tween(tf, f"#{p}bt", 0.5, ease="power2.in", y=floor_y + 40 - 40, rotation=200, svgOrigin="860 40", late=True)
    tl_ = tf + 0.5
    tick(tl_, "thud")
    tick(tl_ + 0.05, "click")
    for k in range(3):
        ripple_anim(f"#{p}r{k}", tl_ + k * 0.12, 3.2, 0.8)
    # Reaktion -> Richtung: Kopf ruckt zum Geräusch, Fühler zittern, er drückt sich an das Glas auf der Seite des Aufpralls
    tween(tl_ + 0.12, f"#{mp}hd", 0.1, ease="power3.out", rotation=18, svgOrigin=BM._o(MON, "hd"), late=True)
    tween(tl_ + 0.12, f"#{p}mw{TI}", 0.35, ease="power2.out", x=70, late=True)
    tick(tl_ + 0.12, "skitter")
    loop(tl_, t1, f"#{p}rl", 0.45, {"opacity": 0.0}, {"opacity": 0.25})
    tsc = wt("schritt", tab) - 0.15
    tween(tsc - 0.15, f"#{p}mw{TI}", 0.15, ease="power2.in", scale=1.08, svgOrigin="620 900", late=True)
    # Glas springt, er schießt heraus und taucht in den Hallenboden ab
    at(tsc, f"#{p}gl{TI}", opacity=0)
    at(tsc, f"#{p}mw{TI}", opacity=0)
    at(tsc, f"#{p}sh", opacity=1)
    for k in range(24):
        rng = random.Random(k)
        tween(tsc, f"#{p}s{k}", 0.9, ease="power2.out", x=rng.uniform(-520, 520), y=rng.uniform(-300, 520), rotation=rng.uniform(-200, 200), opacity=0)
    flash(tsc, "#fff3e0", 0.7, 0.2)
    shake(cam, tsc, 26, 8)
    tick(tsc, "shatter")
    sfx("sfx_shatter.mp3", tsc - 0.05, 2)
    at(tsc, f"#{p}ox", opacity=1, x=70)
    tween(tsc, f"#{p}ox", 0.35, ease="power2.out", y=120, scale=1.25, svgOrigin=f"{bx} {base:.0f}", late=True)
    BM.life(MON, ox_, tsc, t1, seed=33)
    at(tsc + 0.25, f"#{p}ho", opacity=1)
    tween(tsc + 0.4, f"#{p}ox", 0.4, ease="power3.in", y=1500, late=True)
    shake(cam, tsc + 0.75, 18, 6)
    tick(tsc + 0.75, "thud")
    sfx("sfx_crack.mp3", tsc + 0.7, -4, fx=",lowpass=f=900")
    tween(t1 - 0.25, cam, 0.25, ease="power2.in", scale=1.3, late=True)


def _head_in(x0, y0, w, h):
    u = w / KM.CW
    gx, gy, gw, gh = x0 + 14 * u, y0 + 30 * u, w - 28 * u, h - 82 * u
    base = y0 + h - 52 * u - 8 * u
    bw, bh = B.SIZE[MON]
    s = min(gw * 0.86 / bw, gh * 0.86 / bh)
    hx, hy = B.PIVOT[MON]["hd"]
    cx = gx + gw / 2 - B.CX.get(MON, 0) * s
    return cx + hx * s, base + hy * s, base


# ================================================================= 4  DIE WELT REAGIERT: der Waldboden hebt sich, etwas gräbt sich unter ihm durch
def ridge(p, y, x0=-200):
    """Erdwulst des Crawlers (Gruppe {p}rg bei x0): aufgewölbter Boden, Risse, Brocken; bewegt sich mit x"""
    return (f'<g id="{p}rg" transform="translate({x0},0)"><g id="{p}rgi">'
            f'<ellipse cx="0" cy="{y + 6}" rx="150" ry="16" fill="#000" opacity=".45"/>'
            f'<path d="M-150,{y} Q-80,{y - 54} 0,{y - 62} Q80,{y - 54} 150,{y} z" fill="#2e2216" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-60,{y - 40} l20,-12 l14,10 l22,-16 M30,{y - 46} l16,10 l18,-8" stroke="#000" stroke-width="5" fill="none"/>'
            + "".join(f'<ellipse cx="{dx}" cy="{y - 58 - (k % 2) * 10}" rx="9" ry="6" fill="#3a2c1c" stroke="{INK}" stroke-width="2"/>' for k, dx in enumerate((-70, -20, 40, 90)))
            + '</g></g>')


def b_ground():
    t0 = FOREST0
    t1 = wt("auf", t0) - 0.1
    beat("ground", t0, t1)
    p = uid("GR")
    G = 1400
    hp, hh = K.hero_at(560, G, 0.95, "suspicious", item="flashlight")
    dr = "".join(fall_drop(f"{p}d{k}", x, -40, G + 30 + 10 * k, 10) for k, x in enumerate((160, 290)))
    inner = (forest(p, seed=9, horizon=1120, ground=G - 50, path=False) + motes(p, 14, 6)
             + f'<rect x="0" y="{G}" width="{W}" height="{H - G}" fill="#10151d"/>'
             + ridge(p, G + 40, -220) + f'<g id="w{hp}">{hh}</g>' + dr + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    tween(t0, cam, t1 - t0, ease="sine.inOut", frm={"scale": 1.05, "transformOrigin": "50% 72%"}, scale=1.18)
    motes_anim(p, t0, t1, 14, 6)
    K.walk(hp, t0, t0 + 0.9, 60, step=0.45)
    th = wt("hebt", t0) - 0.1
    # der Wulst kommt von links, läuft UNTER ihm durch und verschwindet rechts
    tween(th, f"#{p}rg", t1 - th + 0.4, ease="sine.inOut", x=1320, late=True)
    loop(th, t1, f"#{p}rgi", 0.18, {"y": 0}, {"y": -8})
    for k in range(5):
        tick(th + 0.15 + k * 0.4, "thud_soft")
    sfx("sfx_scratch.mp3", th, -6, 0.0, t1 - th, ",lowpass=f=700,afade=t=in:d=0.3,afade=t=out:st=%.2f:d=0.4" % max(0.1, t1 - th - 0.5))
    tu = wt("unter", th)
    K.expr(hp, th + 0.3, "shock")
    K.tremble(hp, tu - 0.4, t1, 3)
    shake(cam, tu - 0.2, 10, 8)
    tween(tu - 0.2, f"#w{hp}", 0.3, ease="power2.out", y=-14, late=True)
    tween(tu + 0.2, f"#w{hp}", 0.3, ease="power2.in", y=0, late=True)
    drop_anim(f"{p}d0", t0 + 0.4, -40, G + 30, 0.5)
    drop_anim(f"{p}d1", wt("nach", th) - 0.2, -40, G + 40, 0.5)


# ================================================================= 4b  LICHTUNG: aufgerissene Laborkisten, „FÜR 005“ (nur im Bild), in einer leuchtet etwas
def crate(x, y, s, txt, glow=False, rot=0, pid=""):
    lid = (f'<g transform="translate(-40,-196) rotate(-24)"><rect x="-150" y="-20" width="300" height="34" rx="6" fill="#6a4622" stroke="{INK}" stroke-width="7"/></g>')
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            + (f'<g id="{pid}gl" opacity="0"><ellipse cx="0" cy="-190" rx="240" ry="140" fill="url(#orbg)"/></g>' if glow else "")
            + f'<rect x="-150" y="-160" width="300" height="160" rx="8" fill="#5a3a1c" stroke="{INK}" stroke-width="8"/>'
            + "".join(f'<path d="M{xx},-160 l-24,30" stroke="{ORANGE}" stroke-width="10"/>' for xx in range(-120, 160, 40))
            + f'<text x="0" y="-48" text-anchor="middle" font-family="Special Elite, Montserrat" font-weight="900" font-size="40" fill="#e8d8b8">{txt}</text>'
            + f'<path d="M-150,-160 L-110,-120 M150,-160 L120,-110" stroke="#000" stroke-width="6"/>' + lid + '</g>')


def b_clearing_crate():
    t0 = WIN["ground"][1]
    td = wt("in", t0) - 0.2
    t1 = wt("eine", td) - 0.08
    beat("clearing", t0, td)
    beat("crate", td, t1)
    p = uid("FW")
    hp, hh = K.hero_at(130, 1420, 0.6, "suspicious", item="flashlight")
    crates = (crate(900, 1300, 0.62, "LABOR", rot=-8) + crate(480, 1360, 0.8, "FÜR 005", rot=4)
              + f'<g data-layout-allow-overlap>{crate(770, 1420, 0.85, "LABOR", glow=True, pid=p)}</g>')
    inner = (forest(p, seed=12, horizon=980, ground=1360, path=True, gap=(330, 760)) + motes(p, 18, 3)
             + crates + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, td, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    tween(t0, cam, td - t0, ease="sine.inOut", frm={"scale": 1.12, "x": 60, "transformOrigin": "50% 74%"}, scale=1.3, x=-30)
    tween(t0, f"#{p}far", td - t0, ease="none", x=-20)
    tween(t0, f"#{p}mid", td - t0, ease="none", x=-60)
    tween(t0, f"#{p}fg", td - t0, ease="none", x=-120)
    motes_anim(p, t0, td, 18, 3)
    K.walk(hp, t0 + 0.1, td, 250, step=0.55)
    tk = wt("kisten", t0)
    K.expr(hp, tk, "focused")
    K.look(hp, tk, 18)
    loop(tk - 0.2, td, f"#{p}gl", 0.5, {"opacity": 0.2}, {"opacity": 0.8})
    tick(tk, "orb")
    for tt in (t0 + 0.4, t0 + 1.0, t0 + 1.6):
        tick(tt, "thud_soft")
    # Nahaufnahme: Deckel auf, violettes Licht im Gesicht
    q = uid("FC")
    hp2, hh2 = face_cu(560, 860, 2.5, "focused", item=False)
    lid = (f'<g id="{q}ld"><rect x="40" y="1420" width="1000" height="90" rx="10" fill="#5a3a1c" stroke="{INK}" stroke-width="10"/>'
           + "".join(f'<path d="M{x},1420 l-40,90" stroke="{ORANGE}" stroke-width="16"/>' for x in range(100, 1060, 90)) + '</g>')
    inner2 = (forest(q, seed=14, horizon=700, ground=1300, path=False, bushes=False, dark=0.55)
              + f'<g id="w{hp2}">{hh2}</g>'
              + f'<rect id="{q}vl" width="{W}" height="{H}" fill="{VIOLET}" opacity="0" style="mix-blend-mode:screen"/>'
              + f'<ellipse id="{q}gw" cx="540" cy="1560" rx="700" ry="420" fill="url(#orbg)" opacity="0"/>'
              + f'<rect x="0" y="1480" width="{W}" height="440" fill="#1a1008"/>' + lid + VIGN)
    sid2 = scene(td, t1, inner2, cam=None, bg="#05070c")
    tween(td, f"#{sid2}c", t1 - td, ease="sine.out", frm={"scale": 1.0, "transformOrigin": "50% 45%"}, scale=1.1)
    tween(td + 0.1, f"#{q}ld", 0.4, ease="back.out(1.4)", y=260, rotation=8, svgOrigin="40 1460", late=True)
    tween(td + 0.15, f"#{q}gw", 0.4, opacity=1, late=True)
    tween(td + 0.15, f"#{q}vl", 0.4, opacity=0.22, late=True)
    K.expr(hp2, td + 0.3, "surprise")
    K.look(hp2, td + 0.3, 0)
    tick(td + 0.1, "click")
    tick(td + 0.2, "orb")
    sfx("sfx_door.mp3", td + 0.05, -10, 0, 1.0, ",highpass=f=300")


# ================================================================= 5  DIE KUGEL IN 8 STUFEN (VIOLETT)
def b_orb():
    t0 = WIN["crate"][1]
    t1 = ORB_END                            # nach dem Überraschungsbild
    beat("orb", t0, t1)
    p = uid("OB")
    S = 2.9
    vg = 980
    hp, hh = hero(420, vg, 0.36, "fear", item=False)
    # Vision: Waldweg, er rennt, unter jedem Schritt ein Ring – dann bricht der Boden auf
    vis = (f'<rect x="80" y="380" width="920" height="1060" fill="#1a1030"/>'
           + "".join(f'<path d="M{x},{vg} l46,-{h_} l46,{h_}z" fill="#0e0820"/>' for x, h_ in ((150, 260), (260, 360), (380, 220), (620, 320), (760, 390), (860, 250)))
           + f'<rect x="80" y="{vg}" width="920" height="460" fill="#0d0718"/>'
           + "".join(ripple(p + "v", k, 420 + 40 * k, vg + 6, 40, ORANGE, 4) for k in range(6))
           + crawler_rise(p + "v", 620, vg + 4, 0.34)
           + f'<g id="w{hp}">{hh}</g>'
           + f'<g id="{p}jw" opacity="0"><g transform="translate(540,{vg + 1000}) scale(1.35) translate(-90,0)">{B.draw(MON, p + "J")}</g></g>'
           + f'<rect width="{W}" height="{H}" fill="{ORB}" opacity=".16" style="mix-blend-mode:screen"/>')
    blur = (f'<filter id="{p}bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur id="{p}bs" stdDeviation="16"/></filter>')
    parts = "".join(f'<circle id="{p}pt{k}" cx="{540 + 120 * math.cos(k * 0.9)}" cy="{900 + 120 * math.sin(k * 1.3)}" r="{4 + k % 4}" fill="#e8d8ff" opacity="0"/>' for k in range(16))
    orb, (ox, oy, r) = big_orb(p, 540, 960, S, f'<g filter="url(#{p}bl)">{vis}</g>' + parts)
    inner = (f'<defs>{blur}</defs><rect width="{W}" height="{H}" fill="#06030c"/>'
             + f'<circle cx="540" cy="900" r="900" fill="url(#orbg)" opacity=".12"/>'
             + orb + K.hand_from_bottom(860, 1340, 1.7, -22, hid=p + "hl") + K.hand_from_bottom(230, 1360, 1.7, 22, hid=p + "hr")
             + f'<rect id="{p}vl" width="{W}" height="{H}" fill="{VIOLET}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#06030c")
    cam = f"#{sid}c"
    org = f"{100 * ox / W:.1f}% {100 * oy / H:.1f}%"
    at(t0, cam, scale=1.0, transformOrigin=org)
    tween(t0, f"#{p}hl", 0.5, ease="power2.out", frm={"y": 400}, y=0)
    tween(t0, f"#{p}hr", 0.5, ease="power2.out", frm={"y": 400}, y=0)
    loop(t0, t1, f"#{p}onb", 2.2, {"rotation": -25, "svgOrigin": "0 -30"}, {"rotation": 25}, ease="sine.inOut")
    # 1) Leuchten
    s1 = wt("seherkugel", t0)
    at(s1, f"#{p}ofx", opacity=1)
    inv_bar(wt("zwei", s1) - 0.1, wt("die", s1) + 0.2, [("LAMPE", 1, 3), ("KUGEL", 2, 2)])
    tween(s1, f"#{p}ha", 0.5, opacity=0.9, late=True)
    tick(s1, "orb")
    # 2) Partikel im Inneren
    s2 = s1 + 0.35
    for k in range(16):
        tween(s2 + k * 0.03, f"#{p}pt{k}", 0.3, frm={"opacity": 0}, opacity=0.9)
        loop(s2, t1, f"#{p}pt{k}", 0.9 + (k % 5) * 0.2, {"x": 0, "y": 0}, {"x": 60 * math.cos(k), "y": 60 * math.sin(k * 2)})
    # 3) unscharfe Vision
    s3 = wt("was", wt("die", s1)) - 0.1
    tween(s3, f"#{p}vs", 0.5, opacity=1, late=True)
    tween(s3, f"#{p}onb", 0.5, opacity=0.2, late=True)
    # 4) Kamera fährt näher   5) Vision wird klarer
    tween(s3, cam, 1.6, ease="power2.inOut", scale=1.55, late=True)
    s5 = wt("passiert", s3)
    tween(s5 - 0.2, f"#{p}bs", 0.8, ease="power2.out", attr={"stdDeviation": 0})
    for k in range(16):
        tween(s5, f"#{p}pt{k}", 0.6, opacity=0, late=True)
    # 6) neuer Ort: er rennt über den Waldweg   7) Information: jeder Schritt schickt einen Ring durch den Boden
    s6 = wt("rennst", s5) - 0.25
    K.walk(hp, s6, t1, 230, step=0.2, run=True)
    for k in range(6):
        tr = s6 + 0.15 + k * 0.3
        at(tr, f"#{p}vr{k}", attr={"cx": round(420 + 230 * (tr - s6) / (t1 - s6) + 20)})
        ripple_anim(f"#{p}vr{k}", tr, 4.0, 0.8)
        tick(tr, "thud_soft")
    tween(wt("und", s6) - 0.1, cam, 1.0, ease="power2.in", scale=1.9, late=True)
    # 8) Stille – dann das Überraschungsbild: der Boden bricht, die Kiefer füllen die ganze Kugel
    ts = SIL[0][1]
    rise_anim(p + "v", ts - 0.05, 0.25)
    K.expr(hp, ts - 0.05, "shock")
    at(ts, f"#{p}jw", opacity=1)
    tween(ts, f"#{p}jw", 0.25, ease="power4.out", frm={"scale": 0.4, "svgOrigin": f"540 {vg}"}, scale=1.0, y=-250)
    tween(ts + 0.12, f"#{p}Jml", 0.12, ease="power3.out", rotation=-34, svgOrigin=BM._o(MON, "ml"), late=True)
    tween(ts + 0.12, f"#{p}Jmr", 0.12, ease="power3.out", rotation=34, svgOrigin=BM._o(MON, "mr"), late=True)
    BM.life(MON, p + "J", ts, t1, seed=55)
    flash(ts, "#e9d8ff", 0.8, 0.22)
    shake(cam, ts, 30, 9)
    tween(ts, f"#{p}vl", 0.1, opacity=0.5, late=True)
    tween(ts + 0.1, f"#{p}vl", 0.5, opacity=0, late=True)
    tick(ts, "boom")
    tick(ts + 0.02, "skitter")
    sfx("sfx_sting4.mp3", ts - 0.02, 2)
    sfx("sfx_crack.mp3", ts, 0, fx=",lowpass=f=1500")
    for k in range(4):
        tween(ts + 0.35 + k * 0.04, f"#{p}gk{k}", 0.15, ease="power2.out", attr={"stroke-dashoffset": 0})
    tick(ts + 0.35, "glass")
    tween(ts + 0.5, f"#{p}vs", 0.3, opacity=0, late=True)
    tween(ts + 0.5, f"#{p}ha", 0.3, opacity=0.2, late=True)


# ================================================================= 6  „Unter dir: ein Klicken.“ – Reaktion (Gesicht) -> Richtung (nach unten) -> Gefahr (Monster-Sicht)
def b_under():
    t0 = WIN["orb"][1]
    t1 = wt("bleib", t0) - 0.08
    tpov = wt("ein", t0) - 0.12
    beat("react", t0, tpov)
    beat("pov", tpov, t1)
    p = uid("RF")
    hp, hh = face_cu(540, 820, 2.6, "neutral")
    inner = (forest(p, seed=21, horizon=600, ground=1200, path=False, bushes=False, dark=0.5) + motes(p, 12, 5)
             + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, tpov, inner, cam=None, bg="#05070c")
    tween(t0, f"#{sid}c", tpov - t0, ease="sine.out", frm={"scale": 1.05, "transformOrigin": "50% 42%"}, scale=1.15)
    motes_anim(p, t0, tpov, 12, 5)
    K.expr(hp, t0 + 0.25, "fear")
    tween(t0 + 0.25, f"#{hp}fc", 0.2, ease="power2.out", y=14)          # Blick nach unten
    tween(t0 + 0.25, f"#{hp}ey", 0.2, ease="power2.out", y=8)
    tick(t0 + 0.1, "skitter_soft")
    inv_bar(t0 + 0.05, wt("bleib", t0) - 0.1, [("LAMPE", 1, 3), ("KUGEL", 2, 2)], change=(1, t0 + 0.5, 1))
    # Monster-Sicht: unter der Erde, Wärme-Sicht in Rot/Orange; oben die Füße, jeder Schritt ein Ring
    q = uid("PV")
    G = 640
    feet = shoes(q + "ft", 540, G - 4, 1.2)
    rings = "".join(ripple(q, k, 540, G + 10, 90, "#ffd27a", 8) for k in range(4))
    cr = f'<g id="{q}cw"><g transform="translate(450,2250) scale(1.45)">{B.draw(MON, q + "C")}</g></g>'
    inner2 = (f'<rect width="{W}" height="{G}" fill="#0a0a14"/>' + f'<g opacity=".55">{feet}</g>'
              + soil(q, G, 5, warm=True) + rings + cr
              + f'<rect width="{W}" height="{H}" fill="#ff3a1a" opacity=".2" style="mix-blend-mode:screen"/>'
              + f'<rect width="{W}" height="{H}" fill="url(#redglow)" opacity=".35"/>'
              + "".join(f'<rect x="0" y="{y}" width="{W}" height="3" fill="#000" opacity=".25"/>' for y in range(0, H, 9)) + VIGN)
    sid2 = scene(tpov, t1, inner2, cam=None, bg="#0a0505")
    tween(tpov, f"#{sid2}c", t1 - tpov, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 40%"}, scale=1.12)
    BM.life(MON, q + "C", tpov, t1, seed=61)
    tween(tpov, f"#{q}cw", t1 - tpov, ease="power1.inOut", y=-160, late=True)
    tk = wt("klicken", tpov)
    for k in range(4):
        tr = tpov + 0.15 + k * 0.45
        ripple_anim(f"#{q}r{k}", tr, 4.5, 0.9, 1.0)
        tick(tr, "thud_soft")
    tick(tk, "skitter")
    sfx("sfx_scratch.mp3", tk - 0.1, -6, 0, 1.4, ",highpass=f=900,afade=t=out:st=1.0:d=0.4")


# ================================================================= 7  „Bleib stehen.“ (Füße, Fühler) -> Stille -> Zapfen-Beweis
def b_freeze_cone():
    t0 = WIN["pov"][1]
    tw = wt("ein", t0) - 0.12          # „Ein Zapfen fällt.“
    t1 = wt("dann", tw) - 0.1
    beat("freeze", t0, tw)
    beat("cone", tw, t1)
    p = uid("BS")
    G = 1420
    hp, hh = hero(430, G, 1.85, "fear")
    inner = (forest(p, seed=31, horizon=500, ground=G - 60, path=False, bushes=False, dark=0.45) + motes(p, 10, 8)
             + f'<rect x="0" y="{G}" width="{W}" height="{H - G}" fill="#0f141c"/>'
             + crawler_rise(p, 700, G + 6, 0.62)
             + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, tw, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    at(t0, cam, scale=1.0, transformOrigin="50% 70%")
    motes_anim(p, t0, tw, 10, 8)
    # mitten im Schritt erstarrt
    K.walk(hp, t0, t0 + 0.35, 30, step=0.35)
    K.expr(hp, t0 + 0.3, "shock")
    # Fühler tasten aus dem Boden neben dem Fuß
    ta = t0 + 0.5
    tween(ta, f"#{p}cr", 0.6, ease="power2.out", y=round(1200 * 0.62 - 330 * 0.62), late=True)
    BM.life(MON, p + "C", ta, tw, seed=64)
    tick(ta, "skitter_soft")
    tick(ta + 0.6, "skitter_soft")
    tween(ta + 0.3, cam, 1.4, ease="power2.inOut", scale=1.3, transformOrigin="58% 82%", late=True)
    # Stille: er hält den Atem an – die Fühler ziehen sich langsam zurück
    s0, s1 = SIL[1]
    K.expr(hp, s0, "closed")
    K.tremble(hp, s0, tw, 2)
    tween(s0 + 0.2, f"#{p}cr", 0.7, ease="power1.in", y=round(1200 * 0.62), late=True)
    tick(s0 + 0.1, "breath")
    # Zapfen fällt: weite Einstellung, er links erstarrt; der Zapfen schlägt rechts auf -> der Crawler schießt dort hoch
    q = uid("ZP")
    G2 = 1380
    hp2, hh2 = hero(250, G2, 0.85, "closed")
    cone = (f'<g id="{q}zp"><g transform="translate(830,300)"><ellipse rx="22" ry="34" fill="#5a3a1c" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M-20,{y} q20,12 40,0" stroke="#3a2412" stroke-width="5" fill="none"/>' for y in (-18, -4, 10, 24)) + '</g></g>')
    branch = f'<path d="M1080,250 Q940,270 820,290" stroke="#0b0f18" stroke-width="26" fill="none" stroke-linecap="round"/>'
    inner2 = (forest(q, seed=33, horizon=1140, ground=G2, path=True) + motes(q, 14, 9) + branch
              + crawler_rise(q, 830, G2 + 30, 0.7)
              + ripple(q, 0, 830, G2 + 30, 80, ORANGE, 7) + ripple(q, 1, 830, G2 + 30, 80, ORANGE, 5)
              + cone + f'<g id="w{hp2}">{hh2}</g>' + VIGN)
    sid2 = scene(tw, t1, inner2, cam=None, bg="#05070c")
    cam2 = f"#{sid2}c"
    tween(tw, cam2, t1 - tw, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 60%"}, scale=1.08)
    motes_anim(q, tw, t1, 14, 9)
    K.tremble(hp2, tw, t1, 2)
    tc = we("fällt", tw) - 0.45
    tween(tc, f"#{q}zp", 0.5, ease="power2.in", y=G2 + 30 - 300 - 20, rotation=160, svgOrigin="830 300", late=True)
    tl_ = tc + 0.5
    tick(tl_, "thud")
    ripple_anim(f"#{q}r0", tl_, 4.0, 0.8)
    ripple_anim(f"#{q}r1", tl_ + 0.15, 3.0, 0.8)
    rise_anim(q, tl_ + 0.25, 0.3)
    at(tl_ + 0.5, f"#{q}zp", opacity=0)
    tween(tl_ + 0.45, f"#{q}Cml", 0.1, ease="power3.out", rotation=-30, svgOrigin=BM._o(MON, "ml"), late=True)
    tween(tl_ + 0.45, f"#{q}Cmr", 0.1, ease="power3.out", rotation=30, svgOrigin=BM._o(MON, "mr"), late=True)
    tween(tl_ + 0.62, f"#{q}Cml", 0.1, rotation=0, svgOrigin=BM._o(MON, "ml"), late=True)
    tween(tl_ + 0.62, f"#{q}Cmr", 0.1, rotation=0, svgOrigin=BM._o(MON, "mr"), late=True)
    shake(cam2, tl_ + 0.25, 16, 5)
    tick(tl_ + 0.25, "skitter")
    tick(tl_ + 0.47, "click")
    sfx("sfx_crack.mp3", tl_ + 0.2, -3, fx=",lowpass=f=1200")
    BM.life(MON, q + "C", tl_ + 0.25, t1, seed=66)
    # „Er hat dich nicht gesehen.“ – der Kopf sucht in die falsche Richtung
    tg = wt("er", tw)
    tween(tg, f"#{q}Chd", 0.5, ease="sine.inOut", rotation=24, svgOrigin=BM._o(MON, "hd"), late=True)
    tween(tg + 0.7, f"#{q}Chd", 0.5, ease="sine.inOut", rotation=-6, svgOrigin=BM._o(MON, "hd"), late=True)
    sink_anim(q, wt("gespürt", tw) + 0.1, 0.7, 0.5)
    K.expr(hp2, wt("gespürt", tw) + 0.6, "fear")


# ================================================================= 7b  ZWEI MONSTER: ihre Tränen fallen – er jagt jeden Aufprall – und die Tränen folgen dir
def tears_wide(p, t0, t1, mode):
    """Totale: Held geht nach rechts; links hinter ihm (nur für den Zuschauer sichtbar) ihr Flimmer-Umriss.
    mode 'hunt': Tropfen fallen zwischen ihr und ihm, der Erdwulst springt von Aufprall zu Aufprall auf ihn zu.
    mode 'calm': er summt, sie zieht mit ihren Tropfen nach links davon, der Wulst folgt ihnen."""
    G = 1420
    hx = 640 if mode == "hunt" else 560
    hp, hh = hero(hx, G, 0.78, "fear" if mode == "hunt" else "closed", item=False)
    if mode == "calm":
        hh = barefoot(hh)
    gp = p + "G"
    gs = 0.62
    gx = 250 if mode == "hunt" else 300
    xs = [330, 400, 470, 540, 600, 580] if mode == "hunt" else [260, 200, 140, 80, 20, -40]
    dr = "".join(fall_drop(f"{p}d{k}", x, G - 560 + 30, G + 24, 16) for k, x in enumerate(xs))
    notes = ""
    if mode == "calm":
        ny = G - 560
        notes = "".join(f'<g id="{p}n{k}" opacity="0"><ellipse cx="{hx + 40}" cy="{ny}" rx="16" ry="12" fill="{BLUE}" transform="rotate(-20,{hx + 40},{ny})"/>'
                        f'<path d="M{hx + 54},{ny - 4} V{ny - 76} q20,10 26,34" stroke="{BLUE}" stroke-width="6" fill="none"/></g>' for k in range(8))
    inner = (forest(p, seed=41 if mode == "hunt" else 43, horizon=1130, ground=G - 50, path=True) + motes(p, 14, 21)
             + f'<rect x="0" y="{G}" width="{W}" height="{H - G}" fill="#10151d"/>'
             + girl(gp, gx, G + 10, gs, op=0)
             + ridge(p, G + 40, -260) + dr + f'<g id="w{hp}">{hh}</g>' + notes + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    tween(t0, cam, t1 - t0, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "40% 68%"}, scale=1.1)
    motes_anim(p, t0, t1, 14, 21)
    BM.life(WG, gp, t0, t1, seed=45)
    # sie ist fast unsichtbar: nur ein flimmernder Umriss (der Zuschauer sieht sie, er nicht – er dreht sich nicht um)
    tween(t0 + 0.2, f"#{gp}w", 0.6, opacity=0.2)
    loop(t0 + 0.8, t1, f"#{gp}w", 0.23, {"opacity": 0.12}, {"opacity": 0.28})
    K.walk(hp, t0 + 0.1, t1, 120 if mode == "hunt" else 160, step=0.6 if mode == "hunt" else 0.75)
    n = len(xs)
    dt = (t1 - t0 - 0.6) / n
    rx_prev = -260
    for k, x in enumerate(xs):
        tt = t0 + 0.3 + k * dt
        tl_ = drop_anim(f"{p}d{k}", tt, G - 530, G + 24, 0.5)
        # der Wulst springt zum Aufprall (er jagt den Tropfen, nicht den Helden)
        tween(tl_ + 0.05, f"#{p}rg", min(0.5, dt - 0.1), ease="power2.out", x=x, late=True)
        tick(tl_ + 0.1, "skitter_soft")
        rx_prev = x
    if mode == "hunt":
        tween(t1 - 1.2, f"#{gp}w", 1.1, ease="sine.inOut", x=180, late=True)        # „… und ihre Tränen folgen dir.“
        K.tremble(hp, t1 - 1.4, t1, 2)
    else:
        tween(t0 + 0.5, f"#{gp}w", t1 - t0 - 0.5, ease="sine.in", x=-420, late=True)
        for k in range(8):
            tween(t0 + 0.2 + k * 0.6, f"#{p}n{k}", 1.6, ease="sine.out", frm={"opacity": 1, "x": 0, "y": 0}, opacity=0, x=-60 - 20 * (k % 3), y=-240)
    loop(t0, t1, f"#{p}rgi", 0.18, {"y": 0}, {"y": -6})
    return hp


def b_tears():
    t0 = WIN["cone"][1]
    tu = wt("unter", t0) - 0.12
    te = wt("er", tu) - 0.1
    t1 = wt("bis", te) - 0.1
    beat("drop", t0, tu)
    beat("turn", tu, te)
    beat("tears", te, t1)
    # a) Detail: schwarzer Tropfen fällt ins Laub neben seinen Schuh
    p = uid("TD")
    G = 1400
    hp, hh = hero(500, G, 3.4, "fear")
    leaves = "".join(f'<ellipse cx="{x}" cy="{G + 10 + (k % 3) * 8}" rx="26" ry="9" fill="#2a2416" stroke="{INK}" stroke-width="2" transform="rotate({(k * 37) % 50 - 25},{x},{G + 10})"/>'
                     for k, x in enumerate(range(20, 1080, 70)))
    d0 = fall_drop(f"{p}a", 930, 200, G + 16, 36)
    d1 = fall_drop(f"{p}b", 840, 200, G + 20, 36)
    inner = (forest(p, seed=47, horizon=500, ground=G - 60, path=False, bushes=False, dark=0.5)
             + f'<rect x="0" y="{G}" width="{W}" height="{H - G}" fill="#141a24"/>' + leaves
             + f'<g id="w{hp}">{hh}</g>' + d0 + d1 + VIGN)
    sid = scene(t0, tu, inner, cam=None, bg="#05070c")
    tween(t0, f"#{sid}c", tu - t0, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "62% 74%"}, scale=1.16)
    drop_anim(f"{p}a", wt("laub", t0) - 0.5, 200, G + 16, 0.5)
    drop_anim(f"{p}b", wt("direkt", t0) - 0.45, 200, G + 20, 0.5)
    K.tremble(hp, wt("direkt", t0), tu, 2)
    # b) unter der Erde: der Kopf dreht sich zum Aufprall
    q = uid("TU")
    G2 = 640
    rings = "".join(ripple(q, k, 780, G2 + 10, 70, "#9fc4d8", 6) for k in range(3))
    cr = f'<g id="{q}cw"><g transform="translate(420,2050) scale(1.3)">{B.draw(MON, q + "C")}</g></g>'
    inner2 = (f'<rect width="{W}" height="{G2}" fill="#0a0a14"/>'
              + f'<ellipse cx="780" cy="{G2 - 4}" rx="30" ry="10" fill="{TEAR}"/>'
              + soil(q, G2, 7, warm=True) + rings + cr
              + f'<rect width="{W}" height="{H}" fill="#ff3a1a" opacity=".2" style="mix-blend-mode:screen"/>'
              + f'<rect width="{W}" height="{H}" fill="url(#redglow)" opacity=".35"/>'
              + "".join(f'<rect x="0" y="{y}" width="{W}" height="3" fill="#000" opacity=".25"/>' for y in range(0, H, 9)) + VIGN)
    sid2 = scene(tu, te, inner2, cam=None, bg="#0a0505")
    tween(tu, f"#{sid2}c", te - tu, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "60% 40%"}, scale=1.12)
    BM.life(MON, q + "C", tu, te, seed=81)
    for k in range(3):
        ripple_anim(f"#{q}r{k}", tu + 0.1 + k * 0.5, 4.0, 0.9, 1.0)
        tick(tu + 0.1 + k * 0.5, "drip")
    tdr = wt("dreht", tu)
    tween(tdr, f"#{q}Chd", 0.35, ease="power3.out", rotation=26, svgOrigin=BM._o(MON, "hd"), late=True)
    tween(tdr, f"#{q}cw", te - tdr, ease="power1.inOut", x=180, y=-140, late=True)
    tick(tdr, "skitter")
    sfx("sfx_scratch.mp3", tdr - 0.1, -6, 0, 1.4, ",highpass=f=900,afade=t=out:st=1.0:d=0.4")
    # c) Totale: sie (nur für uns sichtbar) – ihre Tropfen – der Wulst springt von Aufprall zu Aufprall
    tears_wide(uid("TW"), te, t1, "hunt")
    sfx("sfx_child.mp3", te, -12, 0.4, 0.4 + t1 - te, ",lowpass=f=2200,aecho=0.8:0.6:60:0.3,afade=t=in:d=0.4,afade=t=out:st=%.2f:d=0.5" % (t1 - te - 0.5))


# ================================================================= 8  ENTSCHEIDUNG: 50 Meter bis zur Hütte – das Klicken kommt zurück
def b_decision():
    t0 = WIN["tears"][1]
    tr_ = wt("rennst", t0) - 0.1
    tsh = wt("oder", tr_) - 0.08
    t1 = D1
    beat("hut", t0, tr_)
    beat("face", tr_, tsh)
    beat("shoes", tsh, DEC_END)
    beat("decide", DEC_END, t1)
    p = uid("HT")
    hp, hh = hero(220, 1600, 0.78, "fear", back=False)
    rings = "".join(ripple(p, k, 120 - 20 * k, 1620, 80) for k in range(6))
    dist = (f'<g id="{p}ds" opacity="0"><path d="M300,1560 Q560,1380 800,1240" stroke="#ffd27a" stroke-width="6" stroke-dasharray="14 18" fill="none"/>'
            f'<g font-family="Montserrat" font-weight="900"><rect x="470" y="1330" width="200" height="80" rx="14" fill="#0b0c10" fill-opacity=".9" stroke="#ffd27a" stroke-width="4"/>'
            f'<text x="570" y="1388" text-anchor="middle" font-size="50" fill="#ffd27a">50 M</text></g></g>')
    inner = (forest(p, seed=63, horizon=1150, ground=1500, path=True) + motes(p, 16, 11)
             + f'<circle cx="840" cy="1110" r="170" fill="url(#warmg)"/>'
             + f'<g transform="translate(840,1250) scale(0.42)">{Fo.hut(0, 0, 1.0, pid=p + "hu")}</g>'
             + f'<rect x="760" y="1130" width="34" height="30" fill="#ffd27a"/>'
             + dist + rings + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, tr_, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    tween(t0, cam, tr_ - t0, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 65%"}, scale=1.18)
    motes_anim(p, t0, tr_, 16, 11)
    th = wt("hütte", t0)
    K.look(hp, th, 24)
    tween(th, f"#{p}ds", 0.4, opacity=1)
    tick(th, "beep")
    tk = wt("meter", th)
    for k in range(6):
        tr = tk + k * 0.32
        ripple_anim(f"#{p}r{k}", tr, 3.0 + 0.4 * k, 0.8)
        tick(tr, "skitter_soft")
    K.tremble(hp, tk + 0.1, tr_, 2)       # er dreht sich NICHT um (Regel aus Folge 1)
    sfx("sfx_scratch.mp3", tk, -5, 0.3, 2.6, ",highpass=f=700,afade=t=in:d=0.4,afade=t=out:st=2.0:d=0.6")
    # Gesicht: „Rennst du los?“ – er schaut zur Hütte
    q = uid("DF")
    hp2, hh2 = face_cu(560, 1060, 2.6, "fear")
    inner2 = (forest(q, seed=65, horizon=620, ground=1250, path=False, bushes=False, dark=0.5)
              + f'<circle cx="1000" cy="700" r="380" fill="url(#warmg)" opacity=".7"/>' + f'<g id="w{hp2}">{hh2}</g>' + VIGN)
    sid2 = scene(tr_, tsh, inner2, cam=None, bg="#05070c")
    tween(tr_, f"#{sid2}c", tsh - tr_, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 44%"}, scale=1.1)
    K.look(hp2, tr_ + 0.1, 28)
    K.tremble(hp2, tr_, tsh, 2)
    # Schuhe: „Oder ziehst du die Schuhe aus …?“
    r_ = uid("DS")
    hp3, hh3 = hero(540, 1420, 3.4, "fear")      # nur Beine + Schuhe, Kopf außerhalb (Karten oben verdecken nichts)
    inner3 = (forest(r_, seed=66, horizon=500, ground=1300, path=False, bushes=False, dark=0.5)
              + f'<rect x="0" y="1400" width="{W}" height="520" fill="#141a24"/>'
              + f'<g id="w{hp3}">{hh3}</g>' + VIGN)
    sid3 = scene(tsh, DEC_END, inner3, cam=None, bg="#05070c")
    tween(tsh, f"#{sid3}c", DEC_END - tsh, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 74%"}, scale=1.12)
    tick(wt("schuhe", tsh), "rustle_soft")
    # Entscheidung: Held in der Mitte, A links (rot), B rechts (blau), großer Countdown
    d = uid("DC")
    hp4, hh4 = hero(540, 1560, 0.95, "fear")
    rings4 = "".join(ripple(d, k, 540, 1580, 80) for k in range(6))
    inner4 = (forest(d, seed=67, horizon=1150, ground=1500, path=True) + motes(d, 14, 13) + rings4 + f'<g id="w{hp4}">{hh4}</g>' + VIGN)
    sid4 = scene(DEC_END, t1, inner4, cam=None, bg="#05070c")
    tween(DEC_END, f"#{sid4}c", t1 - DEC_END, ease="power1.in", frm={"scale": 1.0, "transformOrigin": "50% 70%"}, scale=1.15)
    motes_anim(d, DEC_END, t1, 14, 13)
    K.tremble(hp4, DEC_END, t1, 2)
    for k in range(6):
        tr = DEC_END + 0.3 + k * 0.42
        ripple_anim(f"#{d}r{k}", tr, 2.5 + 0.5 * k, 0.8)
        tick(tr, "skitter_soft")
    cards = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="dca" opacity="0"><rect x="50" y="250" width="470" height="300" rx="22" fill="#0c0d12" fill-opacity=".94" stroke="{RED}" stroke-width="9"/>'
             f'<text x="285" y="345" font-size="90" fill="{RED}">A</text><text x="285" y="420" font-size="50" fill="#fff">LOSRENNEN</text>'
             f'<text x="285" y="505" font-size="30" fill="#ffb0b0">SCHNELL, ABER LAUT</text></g>'
             f'<g id="dcb" opacity="0"><rect x="560" y="250" width="470" height="300" rx="22" fill="#0c0d12" fill-opacity=".94" stroke="{BLUE}" stroke-width="9"/>'
             f'<text x="795" y="345" font-size="90" fill="{BLUE}">B</text><text x="795" y="415" font-size="42" fill="#fff">SCHUHE AUS</text>'
             f'<text x="795" y="460" font-size="34" fill="#fff">+ IHR LIED SUMMEN</text>'
             f'<text x="795" y="515" font-size="30" fill="#b8ccff">LEISE, ABER LANGSAM</text></g>'
             + "".join(f'<text id="dcn{k}" x="540" y="760" font-size="240" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" opacity="0">{3 - k}</text>' for k in range(3))
             + '</g>')
    overlay(tr_ - 0.05, t1, svg(cards), z=5)
    tween(tr_ - 0.05, "#dca", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -80}, opacity=1, x=0)
    tween(tsh, "#dcb", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 80}, opacity=1, x=0)
    tick(tr_, "stamp")
    tick(tsh, "stamp")
    for k in range(3):
        tc = DEC_END + 0.1 + k * 0.75
        pop(f"#dcn{k}", tc, "540 680", 1.8)
        if k < 2:
            at(tc + 0.7, f"#dcn{k}", opacity=0)
        tick(tc, "beep")
    # die Wahl leuchtet auf
    ch = "#dcb" if PATH == "quiet" else "#dca"
    oth = "#dca" if PATH == "quiet" else "#dcb"
    tween(t1 - 0.25, ch, 0.2, ease="back.out(2)", scale=1.08, svgOrigin="795 400" if PATH == "quiet" else "285 400", late=True)
    tween(t1 - 0.25, oth, 0.2, opacity=0.25, late=True)
    tick(t1 - 0.25, "land")


# ================================================================= 9A  KANON (SUCCESS): Schuhe aus – summen – ihre Tropfen ziehen weg, er hinterher – Tür – Schuh – drin
def b_quiet():
    t0 = D1
    tw = wt("das", t0) - 0.1
    tv = wt("vor", tw) - 0.1
    t1 = END0
    beat("barefoot", t0, tw)
    beat("calm", tw, tv)
    beat("door", tv, t1)
    p = uid("BF")
    hx, G = 330, 1440
    hp, hh = hero(hx, G, 0.9, "focused")
    hh = shoe_class(hp, hh)
    ny = round(G - 600 * 0.9)
    notes = "".join(f'<g id="{p}n{k}" opacity="0"><ellipse cx="{hx + 40}" cy="{ny}" rx="16" ry="12" fill="{BLUE}" transform="rotate(-20,{hx + 40},{ny})"/>'
                    f'<path d="M{hx + 54},{ny - 4} V{ny - 76} q20,10 26,34" stroke="{BLUE}" stroke-width="6" fill="none"/></g>' for k in range(4))
    inner = (forest(p, seed=71, horizon=1050, ground=1380, path=True) + motes(p, 16, 15)
             + shoes(p + "s2", hx, G + 6, 0.62, op=0) + f'<g id="w{hp}">{hh}</g>' + notes + VIGN)
    sid = scene(t0, tw, inner, cam=None, bg="#05070c")
    tween(t0, f"#{sid}c", tw - t0, ease="sine.inOut", frm={"scale": 1.25, "transformOrigin": "32% 72%"}, scale=1.05)
    motes_anim(p, t0, tw, 16, 15)
    tz = wt("ziehst", t0)
    K.inspect(hp, tz, tz + 0.9)
    at(tz + 0.7, f".sh{hp}", attr={"fill": O.SKIN})
    at(tz + 0.7, f"#{p}s2", opacity=1)
    tick(tz + 0.55, "rustle_soft")
    ts = wt("summst", tz)
    K.expr(hp, ts, "closed")
    K.walk(hp, ts, tw, 120, step=0.75)
    for k in range(4):
        tween(ts + k * 0.45, f"#{p}n{k}", 1.4, ease="sine.out", frm={"opacity": 1, "x": 0, "y": 0}, opacity=0, x=60 + 20 * (k % 3), y=-220)
    tick(ts, "lullaby")
    # Totale: das Weinen wird leiser, die Tropfen ziehen nach links weg, der Wulst folgt ihnen – weg von ihm
    tears_wide(uid("TC"), tw, tv, "calm")
    tick(wt("die", tw), "lullaby")
    # Tür: das Klicken kommt wieder – er wirft einen Schuh – der Crawler jagt dem Aufprall hinterher – drin
    d = uid("TR")
    G4 = 1450
    hp4, hh4 = hero(420, G4, 1.0, "fear")
    hh4 = barefoot(hh4)
    door = (f'<g transform="translate(250,{G4})">'
            f'<rect x="-260" y="-900" width="520" height="900" fill="#2e241b" stroke="{INK}" stroke-width="10"/>'
            + Fo.planks(-260, -900, 520, 900, "#3d3128", 44, "#261e18", horiz=False)
            + f'<rect x="-120" y="-640" width="240" height="640" fill="#0a0806" stroke="{INK}" stroke-width="8"/>'
            f'<rect id="{d}in" x="-120" y="-640" width="240" height="640" fill="#ffd27a" opacity="0"/>'
            f'<g id="{d}dr"><rect x="-120" y="-640" width="240" height="640" fill="#4a3a2c" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="80" cy="-320" r="14" fill="#c9a23a" stroke="{INK}" stroke-width="4"/></g></g>')
    thrown = f'<g id="{d}sh" opacity="0">{shoe1(0, 0, 0.9)}</g>'
    inner4 = (forest(d, seed=77, horizon=1150, ground=G4 - 40, path=False, bushes=False) + door
              + f'<rect x="0" y="{G4}" width="{W}" height="{H - G4}" fill="#10151d"/>'
              + "".join(ripple(d, k, 1000 - 90 * k, G4 + 20, 70) for k in range(5))
              + ripple(d, 9, 900, G4 + 20, 90, ORANGE, 8)
              + crawler_rise(d, 900, G4 + 20, 0.55)
              + f'<g id="w{hp4}">{hh4}</g>' + thrown
              + f'<rect id="{d}gr" width="{W}" height="{H}" fill="{GREEN}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid4 = scene(tv, t1, inner4, cam=None, bg="#05070c")
    cam4 = f"#{sid4}c"
    tween(tv, cam4, 1.2, ease="power2.out", frm={"scale": 1.2, "transformOrigin": "40% 70%"}, scale=1.0)
    tk = wt("klicken", tv)
    for k in range(5):
        ripple_anim(f"#{d}r{k}", tk - 0.6 + k * 0.3, 3.0, 0.8)
        tick(tk - 0.6 + k * 0.3, "skitter_soft")
    K.look(hp4, tk - 0.4, 30)
    tw_ = wt("wirfst", tk)
    tween(tw_, f"#{hp4}ar", 0.18, ease="power2.in", rotation=-150, svgOrigin=K._o(K.HP["ar"]), late=True)
    tween(tw_ + 0.25, f"#{hp4}ar", 0.3, rotation=0, svgOrigin=K._o(K.HP["ar"]), late=True)
    at(tw_ + 0.12, f"#{d}sh", opacity=1, x=470, y=G4 - 520)
    tween(tw_ + 0.12, f"#{d}sh", 0.75, ease="none", x=900, late=True)
    tween(tw_ + 0.12, f"#{d}sh", 0.35, ease="power2.out", y=G4 - 820, late=True)
    tween(tw_ + 0.47, f"#{d}sh", 0.4, ease="power2.in", y=G4 + 10, rotation=320, late=True)
    tick(tw_ + 0.1, "whoosh")
    tl_ = tw_ + 0.87
    tick(tl_, "thud")
    ripple_anim(f"#{d}r9", tl_, 3.5, 0.8)
    tj = max(tl_ + 0.25, wt("jagt", tl_) - 0.05)
    rise_anim(d, tj, 0.3)
    at(tj + 0.25, f"#{d}sh", opacity=0)
    BM.life(MON, d + "C", tj, t1, seed=79)
    shake(cam4, tj, 16, 5)
    tick(tj, "skitter")
    sfx("sfx_crack.mp3", tj - 0.05, -3, fx=",lowpass=f=1200")
    sink_anim(d, tj + 1.1, 0.55)
    # „Du bist drin.“ – Tür auf, warmes Licht, er schlüpft hinein, Tür zu (GRÜN = Erfolg)
    tdr = wt("drin", tj) - 0.75
    tween(tdr - 0.6, f"#{d}dr", 0.35, ease="power2.out", scaleX=0.1, svgOrigin=f"130 {G4 - 320}", late=True)
    tween(tdr - 0.6, f"#{d}in", 0.35, opacity=1, late=True)
    K.walk(hp4, tdr - 0.6, tdr, -170, step=0.25)
    tween(tdr - 0.1, f"#w{hp4}", 0.2, opacity=0, late=True)
    tween(tdr + 0.15, f"#{d}dr", 0.25, ease="power2.in", scaleX=1, svgOrigin=f"130 {G4 - 320}", late=True)
    tick(tdr + 0.4, "thud")
    sfx("sfx_door.mp3", tdr - 0.6, -8, 0, 1.2)
    tween(tdr + 0.45, f"#{d}gr", 0.4, opacity=0.12, late=True)


# ================================================================= 9B  FAILED: er rennt – jeder Schritt ein Ring – genau wie in der Kugel
def b_run():
    t0 = D1
    tg = wt("genau", t0) - 0.1
    t1 = END0
    beat("run", t0, tg)
    beat("caught", tg, t1)
    stamp = (f'<g id="wwn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="250" y="250" width="580" height="96" rx="14" fill="#0b0c10" fill-opacity=".9" stroke="{VIOLET}" stroke-width="5"/>'
             f'<text x="540" y="316" font-size="46" fill="{VIOLET}" letter-spacing="4">WAS WÄRE WENN …</text></g>')
    overlay(t0, END0, svg(stamp), z=5)
    tween(t0 + 0.05, "#wwn", 0.3, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 298"}, opacity=1, scale=1)
    p = uid("RN")
    hx, hy, hs = 220, 1430, 0.88
    hp, hh = hero(hx, hy, hs, "fear")
    rings = "".join(ripple(p, k, 0, hy + 10, 70, ORANGE, 7) for k in range(14))
    inner = (forest(p, seed=81, horizon=1050, ground=1360, path=True) + motes(p, 16, 17)
             + f'<g id="{p}rg">{rings}</g><g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, tg, inner, cam=None, bg="#05070c")
    tween(t0, f"#{sid}c", tg - t0, ease="power1.in", frm={"scale": 1.0, "transformOrigin": "30% 80%"}, scale=1.15)
    K.walk(hp, t0 + 0.1, tg, 330, step=0.24, run=True)
    tween(t0, f"#{p}mid", tg - t0, ease="none", x=-260)
    tween(t0, f"#{p}fg", tg - t0, ease="none", x=-520)
    motes_anim(p, t0, tg, 16, 17)
    k, t = 0, t0 + 0.2
    while t < tg - 0.1 and k < 14:
        xk = hx + 330 * (t - t0 - 0.1) / (tg - t0 - 0.1)
        at(t, f"#{p}r{k}", attr={"cx": round(xk)})
        ripple_anim(f"#{p}r{k}", t, 3.6 + 0.15 * k, 0.9, op=1.0)
        tick(t, "thud_soft")
        k += 1
        t += 0.24
    sfx("sfx_run.mp3", t0, -2, 0, tg - t0 + 0.6, ",afade=t=out:st=%.2f:d=0.4" % (tg - t0 + 0.2))
    # „Genau wie in der Kugel.“ – violetter Erinnerungsblitz, dann dasselbe Bild in echt: Kiefer füllen das Bild
    q = uid("CG")
    G = 1450
    hp2, hh2 = hero(540, G, 1.1, "shock")
    inner2 = (forest(q, seed=83, horizon=1220, ground=G, path=False, dark=0.55)
              + f'<g id="w{hp2}">{hh2}</g>' + crawler_rise(q, 520, G + 40, 1.05)
              + f'<rect id="{q}vf" width="{W}" height="{H}" fill="{ORB}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid2 = scene(tg, t1, inner2, cam=None, bg="#05070c")
    cam2 = f"#{sid2}c"
    tween(tg, f"#{q}vf", 0.5, frm={"opacity": 0.45}, opacity=0)
    tick(tg, "orb")
    K.walk(hp2, tg, tg + 0.6, 0, step=0.2, run=True)
    tb = we("kugel", tg) + 0.2
    K.startle(hp2, tb - 0.1)
    rise_anim(q, tb, 0.3)
    tween(tb, f"#w{hp2}", 0.4, ease="power2.out", y=-160, rotation=-12, svgOrigin=f"540 {G}", late=True)
    BM.life(MON, q + "C", tb, t1, seed=73)
    tween(tb + 0.3, f"#{q}Cml", 0.12, ease="power3.out", rotation=-30, svgOrigin=BM._o(MON, "ml"), late=True)
    tween(tb + 0.3, f"#{q}Cmr", 0.12, ease="power3.out", rotation=30, svgOrigin=BM._o(MON, "mr"), late=True)
    tween(tb + 0.25, cam2, 0.5, ease="power3.in", scale=1.9, transformOrigin="50% 30%", late=True)
    flash(tb + 0.05, "#ffb070", 0.5, 0.2)
    shake(cam2, tb, 30, 9)
    blackout(BLK0, t1, fade_in=0.05)
    tick(tb, "thud")
    tick(tb + 0.05, "skitter")
    tick(tb + 0.3, "boom")
    sfx("sfx_crack.mp3", tb - 0.05, 2)
    sfx("sfx_sting4.mp3", tb, 2)
    sfx("sfx_scratch.mp3", tb + 0.05, -2, 0, 0.9, ",afade=t=out:st=0.6:d=0.3")


# ================================================================= 10  ENDE: „KAMMER 08 ÜBERLEBT.“ / „NICHT ÜBERLEBT.“
def unlocked_hut(pid):
    """Hütte am SUCCESS-Ende: er ist drin – keine Kette, kein Schloss, Tür einen Spalt offen (Licht)"""
    import re
    h = Fo.hut(0, 0, 1.0, pid=pid)
    h2 = re.sub(r'<path d="M40,-170[^>]*/>', "", h)
    h2 = re.sub(r'<g id="%slk">.*?</g>' % re.escape(pid), "", h2, count=1, flags=re.S)
    assert h2 != h and "lk" not in h2
    return h2


def b_ending():
    """[FB 19.12.] Ergebnis-Karte „NACHT 2 … · 2 MONSTER FREI“ (nicht mehr „KAMMER 08 ÜBERLEBT“) – wortgleich zur Stimme"""
    t0, t1 = END0, CLF
    beat("ending", t0, t1)
    ok = PATH == "quiet"
    p = uid("EN")
    if ok:
        bg = (forest(p, seed=85, horizon=1150, ground=1500, path=False) + motes(p, 18, 19)
              + f'<circle cx="540" cy="1250" r="380" fill="url(#warmg)"/>'
              + f'<g transform="translate(540,1500) scale(0.9)">{unlocked_hut(p + "hu")}</g>'
              + f'<rect x="372" y="1200" width="126" height="108" fill="#ffd27a"/>'
              + f'<rect x="684" y="1268" width="18" height="230" fill="#ffd27a"/>'
              + f'<circle cx="540" cy="700" r="600" fill="url(#fgreen)" opacity=".25"/>')
    else:
        bg = (f'<rect width="{W}" height="{H}" fill="#0a0203"/><circle cx="540" cy="900" r="800" fill="url(#redglow)" opacity=".35"/>'
              + "".join(f'<ellipse id="{p}r{k}" cx="540" cy="1500" rx="{120 + 120 * k}" ry="{34 + 34 * k}" fill="none" stroke="{ORANGE}" stroke-width="6" opacity="{0.6 - 0.12 * k:.2f}"/>' for k in range(5)))
    col = GREEN if ok else RED
    txt = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
           f'<text id="{p}a" x="540" y="470" font-size="140" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" opacity="0">NACHT 2:</text>'
           f'<text id="{p}b" x="540" y="{630 if ok else 610}" font-size="{150 if ok else 100}" fill="{col}" stroke="#000" stroke-width="10" paint-order="stroke" opacity="0">{"ÜBERLEBT." if ok else "NICHT ÜBERLEBT."}</text>')
    if ok:
        icons = "".join(f'<g transform="translate({330 + 420 * k},770)"><rect x="-70" y="0" width="140" height="150" rx="12" fill="#0c0d12" stroke="{RED}" stroke-width="5"/>'
                        f'<path d="M-40,30 l30,40 l-20,30 M20,20 l20,50 l-10,40" stroke="#e8fff0" stroke-width="4" fill="none"/>'
                        f'<text x="0" y="138" font-size="26" fill="{RED}">{c}</text></g>' for k, c in enumerate(("K-07", "K-08")))
        txt += (f'<g id="{p}w0" opacity="0">{icons}</g>'
                f'<text id="{p}w1" x="540" y="1000" font-size="66" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">'
                f'<tspan fill="{RED}">2 MONSTER</tspan> SIND JETZT FREI.</text>')
    else:
        txt += (f'<text x="540" y="1060" font-size="32" fill="{VIOLET}" letter-spacing="1">WAS WÄRE WENN · ZÄHLT NICHT ZUR GESCHICHTE</text>'
                f'<text id="{p}w0" x="540" y="760" font-size="58" fill="#e8ebf2" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">JEDER SCHRITT</text>'
                f'<text id="{p}w1" x="540" y="830" font-size="58" fill="{ORANGE}" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">WAR EIN SIGNAL.</text>')
    txt += '</g>'
    sid = scene(t0, t1, bg + VIGN, cam=(1.0, 1.06), bg="#05070c")
    overlay(t0, t1, svg(txt), z=5)
    if ok:
        motes_anim(p, t0, t1, 18, 19)
    else:
        for k in range(5):
            loop(t0, t1, f"#{p}r{k}", 0.9, {"scale": 1, "transformOrigin": "50% 50%"}, {"scale": 1.15})
    ta = wt("nacht", t0) - 0.05
    pop(f"#{p}a", ta, "540 420", 1.6)
    tb = wt("überlebt", ta) - 0.05
    pop(f"#{p}b", tb, "540 580", 1.8)
    shake(f"#{sid}c", tb + 0.05, 14, 5)
    tw_ = wt("zwei" if ok else "jeder", tb) - 0.05
    tween(tw_, f"#{p}w0", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(tw_ + (0.25 if ok else 0.55), f"#{p}w1", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tick(ta, "stamp")
    tick(tb, "land" if ok else "boom")
    tick(tw_, "stamp")
    sfx("sfx_sting3.mp3", tb, -4)


# ================================================================= 11  CLIFFHANGER: „Aber in Kammer eins hat sich etwas bewegt.“ (+ kurzer Blick auf das nächste Monster)
def b_cliff():
    """[FB 19.12.] Cliffhanger = LETZTE Ladung der Seherkugel. Die Vision zeigt das Labor: Kammer 01 bricht auf.
    Kanon (quiet): in der Hütte, in seinen Händen. Was-wäre-wenn (run): die Kugel liegt im Laub und glüht von selbst."""
    t0, t1 = CLF, CTA0
    beat("cliff", t0, t1)
    p = uid("KV")
    S = 2.9
    succ = PATH == "quiet"
    ox, oy = 540, 960 - 30 * S
    # --- Vision: Kammer 01 im Labor (ORANGE = Labor), groß in der Kugel
    u = 700 / KM.CH
    cw, ch = KM.CW * u, KM.CH * u
    cx0, cy0 = ox - cw / 2, oy - ch / 2 + 40
    gy_ = cy0 + 30 * u + (ch - 82 * u) * 0.45
    base = cy0 + ch - 60 * u
    sh_, _ = K.shards(p, ox, gy_, n=22, seed=11)
    ck = "".join(f'<path id="{p}ck{k}" d="M{ox + dx},{gy_ + dy} {d}" stroke="#eaf4ff" stroke-width="5" fill="none" stroke-dasharray="600" stroke-dashoffset="600"/>'
                 for k, (dx, dy, d) in enumerate(((-20, -10, "l-60,-40 l-30,-70 m90,110 l70,-30"), (10, 20, "l50,60 l20,80 m-70,-140 l-80,50"),
                                                  (0, 0, "l-90,30 l-40,90 m130,-120 l90,-60 l40,-60"))))
    vis = (f'<rect x="{ox - 420}" y="{oy - 420}" width="840" height="840" fill="#140c08"/>'
           + "".join(f'<rect x="{x}" y="{oy - 420}" width="22" height="840" fill="#1c1410"/>' for x in range(ox - 400, ox + 420, 120))
           + f'<circle cx="{ox}" cy="{oy}" r="420" fill="url(#orangeg)" opacity=".4"/>'
           + KM.defs(p) + KM.chamber(p, NXI, cx0, cy0, cw, ch, lit=True, glass=True) + ck + sh_
           + f'<g id="{p}ox" opacity="0">{B.fitted(NX, p + "x_", ox, base, 520, 640)[0]}</g>'
           + f'<rect id="{p}rl" x="{ox - 420}" y="{oy - 420}" width="840" height="840" fill="{RED}" opacity="0" style="mix-blend-mode:screen"/>'
           + f'<rect x="{ox - 420}" y="{oy - 420}" width="840" height="840" fill="{ORB}" opacity=".18" style="mix-blend-mode:screen"/>')
    blur = f'<filter id="{p}bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur id="{p}bs" stdDeviation="18"/></filter>'
    orb, (ox, oy, r) = big_orb(p, 540, 960, S, f'<g filter="url(#{p}bl)">{vis}</g>')
    dead = f'<circle id="{p}dd" cx="{ox:.0f}" cy="{oy:.0f}" r="{r - 6:.0f}" fill="#05050a" opacity="0"/>'
    if succ:   # Hütte innen: warmes Licht, Bretterwand, Fenster in die Nacht
        bg = (f'<rect width="{W}" height="{H}" fill="#24160c"/>'
              + "".join(f'<rect x="{x}" y="0" width="118" height="{H}" fill="{"#2c1b0f" if (x // 120) % 2 else "#281809"}" stroke="#140b05" stroke-width="6"/>' for x in range(0, W, 120))
              + f'<rect x="700" y="230" width="260" height="300" fill="#0c1430" stroke="#140b05" stroke-width="18"/><path d="M830,230 V530 M700,380 H960" stroke="#140b05" stroke-width="12"/>'
              + f'<circle cx="300" cy="700" r="700" fill="url(#warmg)" opacity=".35"/>')
        hands = K.hand_from_bottom(860, 1340, 1.7, -22, hid=p + "hl") + K.hand_from_bottom(230, 1360, 1.7, 22, hid=p + "hr")
    else:      # Was wäre wenn: die Kugel liegt allein im Laub
        bg = (forest(p, seed=47, horizon=520, ground=1180, path=False, bushes=False, dark=0.6) + night()
              + f'<rect x="0" y="1180" width="{W}" height="{H - 1180}" fill="#0c1016"/>'
              + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="9" fill="#2a2016" transform="rotate({x % 50 - 25} {x} {y})"/>'
                        for x, y in ((180, 1250), (330, 1300), (760, 1270), (900, 1330), (470, 1360), (640, 1240), (260, 1400), (820, 1420))))
        hands = ""
    inner = (f'<defs>{blur}</defs>' + bg + f'<circle cx="540" cy="900" r="760" fill="url(#orbg)" opacity=".14"/>' + orb + dead + hands
             + f'<rect id="{p}vl" width="{W}" height="{H}" fill="{VIOLET}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#06030c")
    cam = f"#{sid}c"
    at(t0, cam, scale=1.0, transformOrigin=f"{100 * ox / W:.1f}% {100 * oy / H:.1f}%")
    if succ:
        tween(t0, f"#{p}hl", 0.5, ease="power2.out", frm={"y": 400}, y=0)
        tween(t0, f"#{p}hr", 0.5, ease="power2.out", frm={"y": 400}, y=0)
    # Name/Stempel NICHT in der Kamera-Gruppe, sondern als feste Ebene
    nm_ = NXM["name"].replace("THE ", "")
    nm_ = f'THE <tspan fill="{RED}">{nm_}'
    ttl = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
           f'<g id="{p}nm" opacity="0"><text x="540" y="250" font-size="36" letter-spacing="10" fill="{ORANGE}">LABOR · KAMMER {NXK}</text>'
           f'<text x="540" y="345" font-size="88" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">{nm_}</tspan></text></g>'
           f'<g id="{p}st" opacity="0"><g transform="rotate(-6 540 1335)"><rect x="250" y="1290" width="580" height="92" rx="10" fill="none" stroke="{RED}" stroke-width="8"/>'
           f'<text x="540" y="1360" font-size="62" fill="{RED}" stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="4">AUSGEBROCHEN</text></g></g></g>')
    overlay(t0, t1, svg(ttl), z=5)
    # 1) Glühen – letzte Ladung (Inventar zeigt: KUGEL 1 von 2)
    tg = wt("glüht", t0) - 0.1
    at(tg, f"#{p}ofx", opacity=1)
    tween(tg, f"#{p}ha", 0.6, opacity=0.95, late=True)
    loop(tg, t1, f"#{p}onb", 2.2, {"rotation": -25, "svgOrigin": "0 -30"}, {"rotation": 25}, ease="sine.inOut")
    tween(tg, f"#{p}vl", 0.15, opacity=0.35, late=True)
    tween(tg + 0.15, f"#{p}vl", 0.5, opacity=0, late=True)
    tick(tg, "orb")
    inv_bar(t0 + 0.2, wt("sie", tg) - 0.05, [("LAMPE", 1, 3), ("KUGEL", 1, 2)])
    # 2) Vision: unscharf -> scharf, Kamera fährt in die Kugel
    tv = wt("sie", tg) - 0.15
    tween(tv, f"#{p}vs", 0.5, opacity=1, late=True)
    tween(tv, f"#{p}onb", 0.5, opacity=0.2, late=True)
    tween(tv + 0.1, f"#{p}bs", 0.9, ease="power2.out", attr={"stdDeviation": 0})
    tween(tv, cam, 1.4, ease="power2.inOut", scale=1.45, late=True)
    mp = f"{p}m{NXI}_"
    BM.life(NX, mp, tv, t1, seed=93)
    # 3) „Kammer eins.“ – Name, Licht flackert, Kopf ruckt zu uns
    tk = wt("kammer", tv)
    pop(f"#{p}nm", tk - 0.08, "540 300", 1.6)
    tick(tk - 0.08, "stamp")
    flicker(f"#{p}dk{NXI}", tk, [(0, 0.0), (0.08, 0.7), (0.16, 0.0), (0.4, 0.6), (0.5, 0.0)])
    at(tk, f"#{p}lt{NXI}", opacity=1)
    te = wt("eins", tk)
    tween(te + 0.1, f"#{mp}hd", 0.12, ease="power3.out", rotation=-28, svgOrigin=BM._o(NX, "hd"), late=True)
    tick(te + 0.1, "click")
    # 4) Schläge gegen das Glas: Riss 1 nach „eins“, Riss 2 auf „Das“ – dazwischen Stille
    for k, tt in enumerate((te + 0.32, wt("das", te) + 0.02)):
        tween(tt - 0.1, f"#{p}mw{NXI}", 0.1, ease="power2.in", scale=1.06, svgOrigin=f"{ox:.0f} {gy_:.0f}", late=True)
        tween(tt, f"#{p}mw{NXI}", 0.2, ease="power2.out", scale=1.0, late=True)
        tween(tt, f"#{p}ck{k}", 0.15, ease="power2.out", attr={"stroke-dashoffset": 0})
        shake(cam, tt, 14, 5)
        tick(tt, "glass")
        tick(tt, "thud")
    loop(te + 0.32, t1, f"#{p}rl", 0.4, {"opacity": 0}, {"opacity": 0.3})
    # 5) „Das Glas bricht.“ – Kammer zerspringt, er kommt auf die Kugel zu
    tb = wt("bricht", te)
    tween(tb - 0.1, f"#{p}ck2", 0.1, attr={"stroke-dashoffset": 0})
    for el in (f"#{p}gl{NXI}", f"#{p}mw{NXI}"):
        at(tb, el, opacity=0)
    for k in range(3):
        at(tb, f"#{p}ck{k}", opacity=0)
    at(tb, f"#{p}sh", opacity=1)
    for k in range(22):
        rng = random.Random(100 + k)
        tween(tb, f"#{p}s{k}", 0.8, ease="power2.out", x=rng.uniform(-420, 420), y=rng.uniform(-300, 420), rotation=rng.uniform(-200, 200), opacity=0)
    at(tb, f"#{p}ox", opacity=1)
    tween(tb, f"#{p}ox", 0.7, ease="power2.in", scale=1.45, y=210, svgOrigin=f"{ox:.0f} {base:.0f}", late=True)
    BM.life(NX, p + "x_", tb, t1, seed=95)
    flash(tb, "#fff3e0", 0.75, 0.2)
    shake(cam, tb, 26, 8)
    tick(tb, "shatter")
    tick(tb + 0.02, "boom")
    sfx("sfx_shatter.mp3", tb - 0.05, 2)
    sfx("sfx_sting1.mp3", tb - 0.05, -3)
    pop(f"#{p}st", tb + 0.15, "540 1335", 1.8)
    tick(tb + 0.15, "stamp")
    # 6) „Dann ist sie leer.“ – Vision reißt ab, die Kugel springt und wird schwarz
    td = wt("dann", tb) - 0.05
    tween(td, f"#{p}vs", 0.25, opacity=0, late=True)
    tween(td, f"#{p}nm", 0.25, opacity=0, late=True)
    tween(td, f"#{p}st", 0.25, opacity=0, late=True)
    tween(td, cam, 0.6, ease="power2.out", scale=1.1, late=True)
    for k in range(4):
        tween(td + 0.05 + k * 0.04, f"#{p}gk{k}", 0.15, ease="power2.out", attr={"stroke-dashoffset": 0})
    tick(td + 0.05, "glass")
    tween(td + 0.2, f"#{p}ofx", 0.4, opacity=0, late=True)
    tween(td + 0.2, f"#{p}ha", 0.4, opacity=0, late=True)
    tween(td + 0.2, f"#{p}dd", 0.5, opacity=0.6, late=True)
    inv_bar(td + 0.05, t1 - 0.02, [("LAMPE", 1, 3), ("KUGEL", 1, 2)], change=(1, td + 0.45, 0))
    tween(t1 - 0.3, f"#{sid}", 0.3, opacity=0, late=True)


# ================================================================= 12  ABSTIMMUNG
def b_vote():
    t0, t1 = CTA0, TOTAL
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06), night(),
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="vq0" x="540" y="330" font-size="96" fill="{RED}" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">RENNEN</text>'
         f'<text id="vq1" x="540" y="440" font-size="96" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">ODER <tspan fill="{BLUE}">LEISE?</tspan></text></g>']
    arts = ["".join(f'<ellipse cx="290" cy="{930 - 60 * k}" rx="{150 - 30 * k}" ry="{40 - 8 * k}" fill="none" stroke="{ORANGE}" stroke-width="6" opacity="{0.9 - 0.25 * k:.2f}"/>' for k in range(3)),
            shoes("vsh", 790, 930, 1.1)]
    for k, (letter, l1, l2, c) in enumerate((("A", "RENNEN", "", RED), ("B", "LEISE", "", BLUE))):
        x = 70 + k * 500
        o.append(f'<g id="vc{k}" opacity="0"><rect id="vc{k}r" x="{x}" y="500" width="440" height="700" rx="24" fill="#0c0d12" stroke="{c}" stroke-width="8"/>'
                 f'<text x="{x + 220}" y="640" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="130" fill="{c}">{letter}</text>{arts[k]}'
                 f'<text x="{x + 220}" y="1080" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="#fff">{l1}</text>'
                 f'<text x="{x + 220}" y="1136" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="#fff">{l2}</text></g>')
    o.append(f'<g id="vct" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="70" y="1250" width="940" height="130" rx="22" fill="{RED}"/>'
             f'<text x="540" y="1336" font-size="58" fill="#fff">SCHREIB A ODER B</text></g>'
             f'<g id="vnx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="1470" font-size="34" fill="#9aa0b0" letter-spacing="4">FOLGE 3</text>'
             f'<text x="540" y="1530" font-size="50" fill="{RED}">KAMMER {NXK} · {NXM["name"].replace("THE ", "")}</text></g>' + VIGN)
    sid = scene(t0, t1, "".join(o), cam=None, bg="#05060a")
    for k in range(2):
        pop(f"#vq{k}", t0 + 0.1 + k * 0.15, "540 380")
        tween(t0 + 0.4 + k * 0.12, f"#vc{k}", 0.35, ease="back.out(1.8)", frm={"opacity": 0, "y": 80}, opacity=1, y=0)
    tween(wt("schreib", t0) - 0.1, "#vct", 0.35, ease="back.out(2)", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "540 1315"}, opacity=1, scale=1)
    tween(t0 + 1.4, "#vnx", 0.35, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    t, i = t0 + 1.6, 0
    while t < t1 - 0.4:
        tween(t, f"#vc{i}", 0.15, scale=1.04, svgOrigin=f"{290 + 500 * i} 850")
        tween(t, f"#vc{1 - i}", 0.15, scale=1.0, svgOrigin=f"{290 + 500 * (1 - i)} 850")
        tick(t, "soft")
        i = 1 - i
        t += 0.6
    tween(t1 - 0.6, f"#{sid}", 0.6, ease="power1.in", opacity=0, late=True)
    tick(t0 + 0.1, "boom")


# ================================================================= Marke: KAMMERWELT · FOLGE 2
def ep_badge():
    """[FB] Folgen-Nummer groß am Anfang (im Titel), danach klein oben links; ausgeblendet über großen Titeln"""
    n = STATE["episode"]
    g = (f'<g id="epb" opacity="0" font-family="Montserrat" font-weight="900">'
         f'<rect x="36" y="150" width="474" height="64" rx="12" fill="#0b0c10" fill-opacity=".88" stroke="{RED}" stroke-width="4"/>'
         f'<text x="58" y="194" font-size="30" fill="#fff" letter-spacing="2">KAMMERWELT · <tspan fill="{RED}">FOLGE {n}</tspan></text></g>'
         f'<g id="epB" data-layout-allow-overlap opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text x="540" y="300" font-size="40" letter-spacing="12" fill="#e8ebf2">KAMMERWELT</text>'
         f'<text x="540" y="440" font-size="150" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke">FOLGE <tspan fill="{RED}">{n}</tspan></text></g>')
    K.overlay(0, TOTAL, K.svg(g), z=6)
    tween(0.0, "#epB", 0.3, ease="back.out(2)", frm={"opacity": 1, "scale": 1.18, "svgOrigin": "540 380"}, opacity=1, scale=1)
    tick(0.02, "stamp")
    tf = wt("frei") + 0.35
    tween(tf, "#epB", 0.3, ease="power2.in", opacity=0, late=True)
    tween(tf + 0.3, "#epb", 0.3, frm={"opacity": 0}, opacity=1)
    for h0, h1 in ((END0 - 0.1, TOTAL + 1),):
        tween(h0, "#epb", 0.2, opacity=0, late=True)
        if h1 < TOTAL:
            tween(h1, "#epb", 0.3, opacity=1, late=True)


ORDER = [b_hook_forest, b_lab_select, b_intro, b_ground, b_clearing_crate, b_orb, b_under, b_freeze_cone, b_tears, b_decision,
         b_quiet if PATH == "quiet" else b_run, b_ending, b_cliff, b_vote]

# ================================================================= Untertitel (Sinneinheiten, wortgenau)
CAP_COL = {}
for cls, words in (("r", "crawler. monster. klicken. tränen tropfen schwarz. aufprall boden. schritt. signal."),
                   ("b", "seherkugel. kugel zukunft. leer."),
                   ("o", "labor. siebzehn. kammern kisten kammer"),
                   ("c", "lied leise summst. hütte drin. weinen")):
    for w_ in words.split():
        CAP_COL[w_.strip(".:?")] = cls


def captions(mute, last):
    words = [w for w in WORDS if not any(a <= w["fs"] < b for a, b in mute)]
    sents, cur = [], []
    for w in words:
        if cur and w["fs"] - cur[-1]["fe"] > 1.0:
            sents.append(cur); cur = []
        cur.append(w)
        if w["text"].rstrip('“"').endswith((".", "?", "!", ":")) or w["text"].endswith("..."):
            sents.append(cur); cur = []
    if cur:
        sents.append(cur)
    groups = []
    for sn in sents:
        while len(sn) > 4:
            cuts = [i + 1 for i, w in enumerate(sn[:-1]) if w["text"].endswith(",") and 2 <= i + 1 and len(sn) - i - 1 >= 2]
            h = min(cuts, key=lambda c: abs(c - len(sn) / 2)) if cuts else (len(sn) + 1) // 2
            groups.append(sn[:h]); sn = sn[h:]
        if sn:
            groups.append(sn)
    html = []
    for gi, g in enumerate(groups):
        start = round(g[0]["fs"] - 0.05, 3)
        nxt = round(groups[gi + 1][0]["fs"] - 0.05, 3) if gi + 1 < len(groups) else last
        ds, de = start, min(nxt, round(g[-1]["fe"] + 0.45, 3))
        cid = f"cap_{gi}"
        parts, red = [], 0
        for wi, w in enumerate(g):
            key = _key(w)
            cls = ""
            if key in CAP_COL and red < 2:
                cls = f' class="{CAP_COL[key]}"'; red += 1
            txt = w["text"].upper().replace(chr(34), "").replace("...", "…")
            parts.append(f'<b id="{cid}w{wi}"{cls}>{txt}</b>')
            tween(max(start, w["fs"] - 0.02), f"#{cid}w{wi}", 0.16, ease="back.out(3)", frm={"scale": 1.08}, late=True, scale=1)
        html.append(f'<div id="{cid}" class="clip cap" data-start="{ds}" data-duration="{round(de - ds, 3)}" data-track-index="4"><span>{" ".join(parts)}</span></div>')
        tween(start, f"#{cid} span", 0.14, ease="power2.out", frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    return "".join(html)


CSS_EXTRA = """
.cam svg{overflow:visible}
.cap b{margin:0 .04em}
.cap .b{color:#c9a6ff}.cap .o{color:#ff8a2a}.cap .c{color:#8fb4ff}
"""


# ================================================================= Ton
def music_plan():
    m = [(0.0, LAB0, 0.9, 1.1), (LAB0, SEL0, 1.0, 1.3), (SEL0, STOP, 1.3, 2.0), (STOP, WIN["intro"][1], 1.6, 1.0),
         (FOREST0, WIN["orb"][0], 0.6, 0.8), (WIN["orb"][0], SIL[0][0], 0.7, 1.4), (SIL[0][1], WIN["orb"][1], 1.6, 0.8),
         (WIN["react"][0], SIL[1][0], 0.6, 0.9), (SIL[1][1], WIN["drop"][0], 0.6, 0.7), (WIN["drop"][0], WIN["tears"][1], 0.7, 1.2),
         (WIN["tears"][1], DEC_END, 0.6, 1.0), (DEC_END, D1, 1.2, 1.6), (D1, END0, 0.4 if PATH == "quiet" else 1.1, 0.9), (END0, CLF, 1.2, 1.0),
         (CLF, CTA0, 1.0, 1.4), (CTA0, TOTAL, 1.2, 1.2)]
    m = [(round(a, 3), round(b, 3), la, lb) for a, b, la, lb in m if b > a]
    out = []
    for a, b, la, lb in m:          # bewusste Stille: Musik weg
        segs = [(a, b)]
        for s0, s1 in SIL:
            segs = [x for sg in segs for x in ((sg[0], min(sg[1], s0)), (max(sg[0], s1), sg[1])) if x[1] - x[0] > 0.01]
        for x0, x1 in segs:
            f = lambda t: la + (lb - la) * (t - a) / max(0.01, b - a)  # noqa: E731
            out.append((round(x0, 3), round(x1, 3), round(f(x0), 3), round(f(x1), 3)))
    return out


def beds():
    lab = [(LAB0, WIN["intro"][1]), (CLF, CTA0)]
    forest_ = [(0.0, LAB0), (FOREST0, CLF if PATH == "quiet" else BLK0)]
    return {"lab": lab, "forest": forest_, "station": []}


def main():
    for b in ORDER:
        b()
    ep_badge()
    K.finish_blinks()
    # Untertitel stumm, wo der Text schon groß im Bild steht (Titel, Ende, Cliffhanger, Abstimmung) und während der Kammer-Namenskarte
    mute = [(END0, CLF), (CTA0, TOTAL)]   # Untertitel ab Bild 1; stumm nur, wo genau dieser Satz groß im Bild steht (Ergebnis, Cliffhanger, Abstimmung)
    grain = K.film_grain(HERE, TOTAL)
    extra = grain + captions(mute, CTA0)
    html = K.page(TOTAL, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted([(round(t, 3), k) for t, k in TICKS] + TICKS_RAW), open(HERE / "assets" / "ticks.json", "w"))
    vo = [(a, b, f, "", ff) for a, b, f, ff in VO]
    plan = dict(state=STATE, draw=DRAW, total=TOTAL, beats=sorted([dict(id=k, t=list(v)) for k, v in WIN.items()], key=lambda b: b["t"][0]),
                vo=vo, sfx=SFX, beds=beds(), music=music_plan(), silence=SIL,
                selection=dict(seq=[KM.ORDER[i] for i in HOPS["seq"]], times=HOPS["times"],
                               system=f"draw20.path(reel_seed={DRAW['reel_seed']}) – zufällige Sprünge über alle 20 Kammern, endet auf der gespeicherten Ziehung K-08"),
                next_monster=NX)
    json.dump(plan, open(HERE / "assets" / "plan.json", "w"), ensure_ascii=False, indent=1)
    print("path", PATH, "scenes", len(K.scenes), "tweens", len(K.tl), "bytes", len(html), "total", TOTAL)


if __name__ == "__main__":
    main()
    if "--mix" in sys.argv:
        import mix
        mix.run()
