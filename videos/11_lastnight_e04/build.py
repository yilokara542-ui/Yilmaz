#!/usr/bin/env python3
"""THE LAST NIGHT – 03:17 AM · Folge 4: DAS SIGNAL  (gebaut nach DREHBUCH.md)

Gezogen (draw.py, secrets.SystemRandom, save/draws.json): THE STATIC (012) + TASCHENLAMPE (ITM-001).
Startort: Bootshaus am See (story.VOTES[3] = A; Kommentar-Ergebnis lag nicht vor -> per Zufall, ehrlich markiert).

Das Bild folgt dem Skript (DREHBUCH.md). Die Beat-IDs aus story.plan_episode() werden auf die Drehbuch-Szenen
abgebildet (WIN). Wie in Folge 3 wird der Gegenstand IN der Geschichte gezogen (Spind 005 im Bootshaus).

Run:  python3 build.py [episode.json|episode_A.json] [--mix]   ->  index.html (+ assets/mix.m4a)
"""
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
SERIE = HERE.parent / "_serie"
sys.path.insert(0, str(SERIE))
sys.path.insert(0, str(SERIE / "lastnight"))
import kit as K          # noqa: E402
import cast as C         # noqa: E402
import forest as Fo      # noqa: E402
import universe as U     # noqa: E402
import story as ST       # noqa: E402
import memory as MM      # noqa: E402
import draw as DR        # noqa: E402
import database as D     # noqa: E402
import scanlab as SL     # noqa: E402
import glyphs as G       # noqa: E402
import greatdome as GD   # noqa: E402

at, tween, loop, flicker, shake, scene, overlay, flash, blackout, uid = (K.at, K.tween, K.loop, K.flicker, K.shake, K.scene,
                                                                       K.overlay, K.flash, K.blackout, K.uid)
svg, TICKS = K.svg, K.TICKS
W, H, RED, INK, GREEN, VIGN = K.W, K.H, K.RED, K.INK, K.GREEN, K.VIGN
WARN = SL.WARN
BLUE = C.ST_GLOW                 # Farbe des Monsters (Bildschirm-Licht)
LAMP = "#ffe28a"                 # Farbe der Taschenlampe

# ----------------------------------------------------------------- episode state (fixed, never asked again)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STATE_FILE = HERE / (ARGS[0] if ARGS else "episode.json")
STATE = ST.EpisodeState.load(STATE_FILE)
BEATS = ST.plan_episode(STATE)
ENDING, REASON = ST.resolve_ending(STATE)
MON, ITEM = STATE.monster, STATE.item
if (STATE.episode, MON, ITEM) != (4, "static", "flashlight"):
    raise SystemExit(f"Dieser Build gehört zu Folge 4 (static + flashlight), nicht zu {STATE.episode}: {MON} + {ITEM}.")
DRAW = DR.check_state(STATE)                      # episode.json MUSS zur gespeicherten Ziehung passen
M, DI = D.MONSTERS[MON], D.ITEMS[ITEM]
PATH = STATE.decisions[ST.lure_id(4)]            # B = mit Licht zum Turm (überlebt), A = im Boot verstecken (Köder)
MEM_BEFORE = MM.Memory.load().before(STATE.episode)
MEM_AFTER = MM.apply_episode(MEM_BEFORE, STATE, ENDING)
MEM_CARD = MM.card(MON, MEM_BEFORE, STATE.episode)
MEM_NEW, MEM_LOCKED = MM.update_lines(MON, MEM_BEFORE, MEM_AFTER)
TRAIT = MM.TRAITS[MON]
PAST = U.HERO["past_clues"][4]

# ----------------------------------------------------------------- voice placement
# assets/vo_e04f.mp3 = EINE Aufnahme (vo_e04.mp3, 1 Generierung) mit atempo 1.08 gestrafft; Wortzeiten words_e04f.json.
RAW = json.load(open(HERE / "assets" / "words_e04f.json"))["words"]


def _key(w):
    return w["text"].lower().strip('".,?!:')


def tw(text, after=0.0):
    for w in RAW:
        if w["start"] >= after - 1e-6 and _key(w) == text.lower():
            return w["start"]
    raise KeyError(text)


def tend(text, after=0.0):
    for w in RAW:
        if w["start"] >= after - 1e-6 and _key(w) == text.lower():
            return w["end"]
    raise KeyError(text)


# (erstes Wort des Blocks, Take-Suchstart, letztes Wort, Filmstart)
_COMMON = [("drei", 0, "du", 0.45),               # Uhr + Regel
           ("kammer", 7.9, "jetzt", 12.3),        # Enthüllung + Grund der Wahl
           ("das", 15.8, "draußen", 20.7),        # Ausbruch
           ("am", 19.9, "du", 25.6),              # Bootshaus: er steht am Steg
           ("du", 18.3, "chance", 29.1),          # Gegenschuss: keine Chance
           ("der", 23.5, "zufall", 30.9),         # Pfeil -> Spind 005
           ("eine", 28.9, "ein@35", 38.8),        # Taschenlampe + Grenze + einschalten
           ("sofort", 36.7, "allein", 46.6),      # Regel 1 + 2
           ("licht", 40.9, "hängen", 50.6),       # Licht aus + Plan (Regel 3)
           ("dann", 48.7, "turm", 58.4)]          # Funkgerät + Entscheidung
_B = [("licht", 56.7, "laternen", 69.3), ("am", 61.3, "hängen", 74.0), ("deine", 65.8, "stehst", 81.8), ("zone", 73.0, "kommentare", 89.0)]
_A = [("du", 78.3, "auge", 69.3), ("hättest", 88.2, "kommentare", 83.3)]


def _segs(blocks):
    out = []
    for first, after, last, f in blocks:
        a = tw(first, after)
        last, _, la = last.partition("@")
        b = tend(last, float(la) if la else a)
        out.append((round(a - 0.02, 3), round(b + 0.06, 3), f))
    starts = sorted(a for a, _, _ in out)
    return [(a, min([b] + [x for x in starts if a < x < b]), f) for a, b, f in out]


VO = _segs(_COMMON + (_B if PATH == "B" else _A))
DEC_END = 66.3                                    # Entscheidung: Countdown danach (3 s)
TOTAL = 95.0 if PATH == "B" else 87.6


def _words(segs):
    out, tag = [], False
    for w in RAW:
        if w["text"].startswith("["):      # Regie-Tag nie in die Untertitel ([FB])
            tag = True
        if tag:
            tag = not w["text"].endswith("]")
            continue
        for a, b, f in segs:
            if a <= w["start"] < b:
                out.append(dict(w, fs=round(f + w["start"] - a, 3), fe=round(f + min(w["end"], b) - a, 3)))
    return out


WORDS = sorted(_words(VO), key=lambda w: w["fs"])


def wt(text, after=0.0):
    """Filmzeit des ersten gesprochenen Worts `text` ab Filmzeit `after`"""
    for w in WORDS:
        if w["fs"] >= after - 1e-6 and _key(w) == text.lower():
            return w["fs"]
    raise KeyError(text)


K.DEFS = K.DEFS.replace("</defs>", Fo.DEFS + "</defs>") if "fsky" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", SL.DEFS + "</defs>") if "cg_violett" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", (
    f'<radialGradient id="lampg"><stop offset="0" stop-color="#fff6cc" stop-opacity=".8"/><stop offset=".5" stop-color="{LAMP}" stop-opacity=".3"/>'
    f'<stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>'
    f'<radialGradient id="tvg"><stop offset="0" stop-color="{BLUE}" stop-opacity=".7"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>'
    f'<linearGradient id="beamg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6cc" stop-opacity=".05"/><stop offset="1" stop-color="#fff6cc" stop-opacity=".55"/></linearGradient>'
    '<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14345a"/><stop offset="1" stop-color="#030a16"/></linearGradient>'
    '<linearGradient id="nightout" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#08101f"/><stop offset="1" stop-color="#16233a"/></linearGradient>'
    '</defs>'), 1) if 'id="lampg"' not in K.DEFS else K.DEFS

WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


def hero(x, y, s, expr="neutral", item=True, back=False):
    """Held; der kleine Kegel der gezeichneten Lampe ist aus (die Szenen zeichnen ihren eigenen Lichtkegel)"""
    hp, hh = K.hero_at(x, y, s, expr, item="flashlight" if item else None, back=back)
    return hp, hh.replace(f'<g id="{hp}Mbm">', f'<g id="{hp}Mbm" opacity="0">')


def big_text(gid, lines, y0=240, fs=84, gap=None, col=RED):
    gap = gap or int(fs * 1.12)
    o = [f'<g id="{gid}" font-family="Montserrat" font-weight="900" text-anchor="middle">']
    for k, (txt, red) in enumerate(lines):
        body = txt.replace(red, f'<tspan fill="{col}">{red}</tspan>') if red else txt
        o.append(f'<text id="{gid}{k}" x="540" y="{y0 + k*gap}" font-size="{fs}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">{body}</text>')
    return "".join(o) + "</g>"


def pop(sel, t, origin="540 300", s0=1.7):
    tween(t, sel, 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": s0, "svgOrigin": origin}, opacity=1, scale=1)


# ================================================================= THE STATIC: Figur, Leben, Bildfehler-Sprünge, Bildschirm
SCR = {"eye": "se", "room": "sr", "live": "sl", "signal": "sg"}
PV = C.PIVOT["static"]


def static_fig(p, x, y, s, screen="eye", glow=1.0):
    """äußere Gruppe {p}w (für x/y-Sprünge; das Transform-Attribut sitzt INNEN – GSAP-Lehre aus Folge 3)"""
    f = f' style="filter:drop-shadow(0 0 4px {BLUE}) drop-shadow(0 0 16px {BLUE}88)"' if glow else ""
    return f'<g id="{p}w"><g transform="translate({x},{y}) scale({s})"{f}>{C.static_m(p, screen)}</g></g>'


def static_life(p, t0, t1, seed=1, arms=True, head=True):
    """nie still: Rauschen flimmert, Körperstreifen springen, Kopf neigt sich, Funken an den Kabeln"""
    r = random.Random(seed)
    loop(t0, t1, f"#{p}nz", 0.18, {"opacity": 0.35}, {"opacity": 0.75}, ease="steps(2)")
    t = t0 + r.uniform(0, 0.1)
    while t < t1:
        at(t, f"#{p}st", x=r.choice((-14, -6, 0, 8, 16)), y=r.choice((-10, 0, 12)))
        t += r.uniform(0.1, 0.22)
    if head:
        loop(t0, t1, f"#{p}hd", 2.6 + r.uniform(0, 0.6), {"rotation": -3, "svgOrigin": "0 -1160"}, {"rotation": 4})
    if arms:
        loop(t0 + 0.2, t1, f"#{p}al", 2.1, {"rotation": -3, "svgOrigin": "-140 -1100"}, {"rotation": 3})
        loop(t0, t1, f"#{p}ar", 2.4, {"rotation": 3, "svgOrigin": "140 -1100"}, {"rotation": -3})
    t = t0 + r.uniform(0.3, 0.9)
    while t < t1 - 0.2:
        sp = f"#{p}sp{r.choice((1, 2))}"
        flicker(sp, t, [(0, 1), (0.05, 0.2), (0.1, 1), (0.18, 0)])
        t += r.uniform(0.6, 1.4)


def glitch_to(p, t, x, y=0, tick=True):
    """springt in Bildfehlern: kurz zerrissen und durchsichtig, dann am neuen Ort"""
    at(t, f"#{p}w", opacity=0.2, skewX=28, x=x - 40 if x else 40, y=y)
    at(t + 0.05, f"#{p}w", opacity=0.75, skewX=-14, x=x + 20, y=y)
    at(t + 0.1, f"#{p}w", opacity=1, skewX=0, x=x, y=y)
    if tick:
        TICKS.append((round(t, 3), "static"))


def screen(p, t, which):
    for k, v in SCR.items():
        at(t, f"#{p}{v}", opacity=1 if k == which else 0)
    at(t, f"#{p}nz", opacity=1)
    at(t + 0.12, f"#{p}nz", opacity=0.55)


def noise_rect(rid, x, y, w, h, op=0.6, seed=1, step=14):
    r = random.Random(seed)
    rows = "".join(f'<rect x="{x}" y="{y + k * step}" width="{w}" height="{step * r.uniform(.3, .7):.0f}" fill="{r.choice(("#cfd6e4", "#6b7385", "#a4acbd", "#2a2f3a"))}" opacity="{r.uniform(.2, .7):.2f}"/>'
                   for k in range(int(h / step) + 1))
    return f'<g id="{rid}" opacity="{op}">{rows}</g>'


# ================================================================= Requisiten: Fernseher, Funkgerät, Plan, Spinde, Lampe
def tv_svg(p, x, y, s=1.0):
    """alter Röhrenfernseher (aus) – Bildschirm-Inhalte wie beim Static ({p}sr Kinderzimmer 1987), {p}off schwarz"""
    scr = C.static_screen(p, -130, -170, 260, 200).replace(f'<g id="{p}se">', f'<g id="{p}se" opacity="0">')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle id="{p}tg" cx="0" cy="-70" r="420" fill="url(#tvg)" opacity="0"/>'
            f'<path d="M-40,-250 L-120,-340 M40,-250 L130,-350" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-190" y="-250" width="380" height="290" rx="34" fill="#4a3a2a" stroke="{INK}" stroke-width="9"/>'
            f'<rect x="138" y="-200" width="36" height="200" rx="6" fill="#3a2c20" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="156" cy="-160" r="12" fill="#8a7a62" stroke="{INK}" stroke-width="4"/><circle cx="156" cy="-115" r="12" fill="#8a7a62" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-144" y="-184" width="288" height="228" rx="30" fill="{INK}"/>' + scr
            + f'<rect id="{p}off" x="-130" y="-170" width="260" height="200" rx="30" fill="#0c0f14"/>'
            f'<path d="M-110,-150 Q-60,-168 -10,-150" stroke="#fff" stroke-opacity=".12" stroke-width="10" fill="none"/>'
            f'<rect x="-150" y="40" width="40" height="30" fill="{INK}"/><rect x="110" y="40" width="40" height="30" fill="{INK}"/></g>')


def radio_svg(p, x, y, s=1.0):
    """altes Funkgerät: Lautsprecher, Antenne, Anzeige ({p}dp aus, {p}dr Kinderzimmer, {p}de Auge), Wellen {p}wv"""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle id="{p}rg" cx="0" cy="-120" r="380" fill="url(#tvg)" opacity="0"/>'
            f'<path d="M150,-210 L230,-520" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="230" cy="-520" r="12" fill="{RED}"/>'
            f'<rect x="-240" y="-230" width="480" height="300" rx="26" fill="#3d4a3a" stroke="{INK}" stroke-width="9"/>'
            f'<rect x="-240" y="-230" width="480" height="44" rx="20" fill="#4f5e4a"/>'
            + "".join(f'<circle cx="{-170 + (k % 5) * 30}" cy="{-140 + (k // 5) * 30}" r="9" fill="{INK}"/>' for k in range(25))
            + f'<rect x="10" y="-170" width="200" height="120" rx="10" fill="{INK}"/>'
            f'<g id="{p}dr" opacity="0"><rect x="18" y="-162" width="184" height="104" rx="6" fill="#3a4c6a"/>'
            f'<rect x="30" y="-110" width="90" height="36" rx="4" fill="#d9e2f2"/><circle cx="140" cy="-104" r="12" fill="#b08a5a"/>'
            f'<text x="170" y="-140" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="18" fill="#f2f5fb">1987</text></g>'
            f'<g id="{p}de" opacity="0"><rect x="18" y="-162" width="184" height="104" rx="6" fill="#1b2230"/>'
            f'<ellipse cx="110" cy="-110" rx="60" ry="30" fill="#eef3ff"/><circle cx="110" cy="-110" r="24" fill="{BLUE}"/><circle cx="110" cy="-110" r="11" fill="{INK}"/></g>'
            f'<rect id="{p}dp" x="18" y="-162" width="184" height="104" rx="6" fill="#0c120c"/>'
            f'<circle cx="60" cy="10" r="22" fill="#6a7a62" stroke="{INK}" stroke-width="5"/><circle cx="160" cy="10" r="22" fill="#6a7a62" stroke="{INK}" stroke-width="5"/>'
            f'<circle id="{p}led" cx="-200" cy="40" r="10" fill="#2a1010"/>'
            f'<g id="{p}wv" opacity="0" stroke="{BLUE}" stroke-width="8" fill="none" stroke-linecap="round">'
            + "".join(f'<path d="M{-270 - k * 40},{-150 + k * 4} q-{30 + k * 10},70 0,{140 - k * 8}"/><path d="M{270 + k * 40},{-150 + k * 4} q{30 + k * 10},70 0,{140 - k * 8}"/>' for k in range(3))
            + '</g></g>')


def plan_svg(p):
    """Schaltplan an der Bootshaus-Wand: Turm, Stahlmast, Erdung; Handschrift; Stromzähler 0317"""
    return (f'<g id="{p}pl"><rect x="130" y="420" width="820" height="980" fill="#d8d2bf" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="130" y="420" width="820" height="980" fill="#3a2e24" opacity=".25"/>'
            f'<text x="540" y="500" text-anchor="middle" font-family="\'Special Elite\'" font-size="40" fill="#2a2d38">SCHALTPLAN · SEE / TURM</text>'
            f'<path d="M160,520 H920" stroke="#2a2d38" stroke-width="4"/>'
            # Turm (Holzgerüst) + Stahlmast daneben
            f'<g stroke="#2a2d38" stroke-width="6" fill="none"><path d="M260,1220 L330,700 L410,700 L480,1220 M290,1000 H450 M310,850 H430 M260,1220 L450,1000 M480,1220 L290,1000"/>'
            f'<path d="M300,700 H440 V640 H300z"/></g>'
            f'<g id="{p}mast"><path d="M650,1220 V600" stroke="#2a2d38" stroke-width="14"/><path d="M620,620 H680" stroke="#2a2d38" stroke-width="8"/>'
            f'<text x="700" y="700" font-family="\'Special Elite\'" font-size="34" fill="#2a2d38">STAHLMAST</text></g>'
            f'<g id="{p}gnd"><path d="M650,1220 V1270 M600,1270 H700 M615,1295 H685 M632,1318 H668" stroke="#1d5fd6" stroke-width="8"/>'
            f'<text x="720" y="1300" font-family="\'Special Elite\'" font-size="34" fill="#1d5fd6">GEERDET</text></g>'
            f'<path d="M480,900 Q560,880 650,900" stroke="#2a2d38" stroke-width="4" stroke-dasharray="10 8" fill="none"/>'
            f'<clipPath id="{p}hc"><rect id="{p}hcr" x="560" y="760" width="0" height="200"/></clipPath>'
            f'<g clip-path="url(#{p}hc)"><g font-family="\'Special Elite\'" fill="{RED}" transform="rotate(-6 760 860)">'
            f'<text x="600" y="820" font-size="44">ER BLEIBT</text><text x="600" y="880" font-size="44">DARAN</text><text x="600" y="940" font-size="44">HÄNGEN!</text></g></g>'
            f'<path id="{p}arr" d="M690,960 Q690,1040 662,1080" stroke="{RED}" stroke-width="6" fill="none" stroke-dasharray="200" stroke-dashoffset="200"/></g>'
            # Stromzähler (03:17-Geheimnis)
            f'<g id="{p}mt"><rect x="780" y="210" width="250" height="150" rx="10" fill="#2a2d38" stroke="{INK}" stroke-width="6"/>'
            f'<text x="905" y="250" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="20" fill="#9aa0b0">kWh</text>'
            f'<rect x="805" y="265" width="200" height="70" fill="#0c0f14"/>'
            f'<text id="{p}mtn" x="905" y="320" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="{WARN}">0317</text></g>')


def flashlight_big(p, x, y, s=1.0):
    """große Taschenlampe (cast.flashlight), Kegel {p}bm aus"""
    return f'<g transform="translate({x},{y}) scale({s})">' + C.flashlight(p).replace(f'<g id="{p}bm">', f'<g id="{p}bm" opacity="0">') + '</g>'


# ================================================================= LABOR: Hook, Halle, Auswahl
T_FLIP = 0.62
HALL_T0 = 1.25
PAN0, PAN1 = 1.5, 6.9
SEL0, SEL_STOP = 7.3, 11.9
RV1 = 15.0


def b_hook():
    """erstes Bild: Rauschen, darin ein Auge – reißt zusammen wie ein ausgeschalteter Fernseher -> Uhr 03:16:59 -> 03:17"""
    beat("hook", 0.0, HALL_T0)
    GD.hook(0.0, HALL_T0, T_FLIP)
    o = (f'<g id="hkn"><rect width="{W}" height="{H}" fill="#1b2230"/>' + noise_rect("hknz", 0, 0, W, H, 0.9, 3, 18)
         + f'<ellipse cx="540" cy="900" rx="330" ry="190" fill="#eef3ff" stroke="{INK}" stroke-width="14"/>'
         f'<circle id="hkp" cx="540" cy="900" r="160" fill="{BLUE}" stroke="{INK}" stroke-width="10"/><circle cx="540" cy="900" r="74" fill="{INK}"/>'
         f'<circle cx="580" cy="860" r="22" fill="#fff"/></g>')
    overlay(0.0, 0.62, svg(o), z=5)
    loop(0.0, 0.45, "#hknz", 0.06, {"y": 0}, {"y": 9}, ease="steps(1)")
    tween(0.0, "#hkn", 0.4, ease="power1.in", frm={"scale": 1.0, "svgOrigin": "540 900"}, scale=1.12)
    tween(0.4, "#hkn", 0.14, ease="power3.in", scaleY=0.01, svgOrigin="540 900")
    tween(0.52, "#hkn", 0.08, opacity=0)
    TICKS.extend([(0.0, "static"), (0.4, "click")])


HALL = {}


def b_monster_roulette():
    beat("monster_roulette", HALL_T0, SEL_STOP)
    h = GD.hall(HALL_T0, RV1, PAN0, PAN1, SEL0, SEL_STOP, DRAW, n_pan=9)
    HALL.update(h)
    td = wt("du", 6.0)                            # „Gejagt wirst immer du.“: Alarmpuls
    tween(td - 0.05, f"#{h['p']}red", 0.5, ease="power2.out", frm={"opacity": 0.45}, opacity=0)
    TICKS.append((td - 0.05, "boom"))
    seq, times = h["seq"], h["times"]
    o = ['<g id="selc" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
         '<rect x="290" y="1690" width="500" height="96" rx="14" fill="#07080c" fill-opacity=".9" stroke="#3a3f4c" stroke-width="5"/>'
         '<text x="540" y="1728" font-size="22" letter-spacing="5" fill="#8a90a0">ZUFALL WÄHLT</text>']
    for i, key in enumerate(GD.ORDER):
        o.append(f'<text id="selt{i}" x="540" y="1772" font-size="38" fill="#fff" opacity="0">KAMMER {D.MONSTERS[key]["id"]}</text>')
    o.append('</g>')
    overlay(SEL0 - 0.1, RV1, svg("".join(o)), z=5)
    tween(SEL0 - 0.1, "#selc", 0.2, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    prev = None
    for i, t in zip(seq, times):
        if prev is not None:
            at(t, f"#selt{prev}", opacity=0)
        at(t, f"#selt{i}", opacity=1)
        prev = i
    at(SEL_STOP, f"#selt{h['res_i']}", attr={"fill": RED})
    tween(SEL_STOP + 0.6, "#selc", 0.3, opacity=0)


def b_subject_selected():
    """Kammer 012 im Licht: Push-in, Name; dann der Bildschirmkopf groß: das Auge -> Live-Bild: DU im Bootshaus, REC 03:17
    -> „Jetzt.“: zurück aufs Auge, Pupille springt zur Kamera (er hat die Wahl bemerkt)."""
    beat("subject_selected", SEL_STOP, 19.9)
    h = HALL
    tween(SEL_STOP + 0.2, f"#{h['sid']}c", RV1 - SEL_STOP - 0.2, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 62%"}, scale=1.22)
    mp = f"{h['p']}m{h['res_i']}"
    static_life(mp, HALL_T0, RV1, seed=2)
    tn = wt("the", 12.0) - 0.1
    o = (f'<g id="nm" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text x="540" y="196" font-size="30" letter-spacing="8" fill="#8a90a0">KAMMER {M["id"]}</text>'
         f'<text x="540" y="282" font-size="92" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">THE <tspan fill="{BLUE}">STATIC</tspan></text>'
         f'<text x="540" y="336" font-size="28" letter-spacing="3" fill="#e8ebf2">SPRINGT IN BILDFEHLERN · BESONDERHEIT <tspan fill="{RED}">???</tspan></text></g>')
    overlay(tn, RV1, svg(o), z=5)
    tween(tn, "#nm", 0.25, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 260"}, opacity=1, scale=1)
    TICKS.append((tn, "stamp"))
    # --- Bildschirmkopf groß
    t0, t1 = RV1, 19.9
    p = uid("SC")
    sc = 2.7
    inner = (f'<rect width="{W}" height="{H}" fill="#06070a"/><circle cx="540" cy="860" r="760" fill="url(#tvg)" opacity=".35"/>'
             + static_fig(p, 540 + 35 * sc, 880 + 1330 * sc, sc)
             + f'<path d="M-40,1900 Q200,700 1100,40" fill="none" stroke="#cfe9ff" stroke-opacity=".14" stroke-width="44"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.1), origin="50% 46%", bg="#06070a")
    static_life(p, t0, t1, seed=5, arms=False)
    tb = wt("bild", t0) - 0.05
    screen(p, tb, "live")
    tween(tb, f"#{sid}c", 0.4, ease="power2.out", scale=1.2, late=True)
    tdu = wt("du", tb)
    tween(tdu, f"#{sid}c", 0.3, ease="power3.out", scale=1.42, transformOrigin="50% 52%", late=True)
    tj = wt("jetzt", tdu)
    screen(p, tj, "eye")
    tween(tj, f"#{p}pu", 0.12, ease="power4.out", frm={"x": 60, "y": -30}, x=0, y=0, late=True)
    tween(tj, f"#{p}pu", 0.25, ease="back.out(3)", scale=1.25, svgOrigin="-35 -1329", late=True)
    shake(f"#{sid}c", tj, 14, 5)
    TICKS.extend([(t0 + 0.05, "static"), (tb, "static"), (tj, "boom")])


def b_breakout():
    """EINE Einstellung: die Lampen der Halle flackern zu ihm hin -> Strom aus -> Rotlicht + Warnung -> Risse mit
    blauen Funken -> das Glas bricht -> er springt in Bildfehlern aus der Kuppel und durch die Halle aus dem Bild."""
    t0, t1 = 19.9, 23.4
    beat("breakout", t0, t1)
    beat("run_to_exit", t1 - 0.6, t1)
    p = uid("BO")
    cx, base, dw, dh = 540, 1380, 760, 960
    shape = K.dome_shape(cx, base, dw, dh)
    shards, _ = K.shards(p, cx, base - 520, n=26, seed=12)
    cracks = [f"M{cx},{base - 560} l-60,-90 l30,-70 l-50,-80", f"M{cx},{base - 560} l80,-40 l40,-110",
              f"M{cx},{base - 560} l-110,40 l-60,110 l-80,30", f"M{cx},{base - 560} l30,120 l-40,140", f"M{cx},{base - 560} l150,-160 l90,-40"]
    lamps = "".join(f'<g id="{p}lp{k}"><circle cx="{90 + k * 180}" cy="150" r="70" fill="#eaf6ff" opacity=".18"/><rect x="{60 + k * 180}" y="130" width="60" height="22" rx="8" fill="#eaf6ff"/></g>' for k in range(6))
    ms = 0.55
    inner = [f'<rect width="{W}" height="{H}" fill="#08090e"/>', lamps,
             f'<rect x="0" y="{base + 70}" width="{W}" height="{H - base}" fill="#06070b"/>',
             f'<g id="{p}lit"><path d="{shape}" fill="url(#cl_{SL.chamber_col(MON)})" opacity=".55"/></g>',
             f'<rect id="{p}rl" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:screen"/>',
             static_fig(p + "s", cx, base - 6, ms),
             f'<g id="{p}gl"><path d="{shape}" fill="#cfe9ff" fill-opacity=".06" stroke="#cfe9ff" stroke-opacity=".6" stroke-width="10"/>'
             f'<path d="M{cx - dw/2 + 60},{base - 60} V{base - dh + dw/2}" stroke="#fff" stroke-opacity=".22" stroke-width="16" stroke-linecap="round"/>'
             + "".join(f'<path id="{p}k{k}" d="{d}" stroke="{BLUE}" stroke-width="7" fill="none" stroke-dasharray="400" stroke-dashoffset="400" style="filter:drop-shadow(0 0 8px {BLUE})"/>' for k, d in enumerate(cracks))
             + '</g>', shards,
             f'<rect x="{cx - 430}" y="{base}" width="860" height="110" rx="12" fill="#1a1d26" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="{cx - 430}" y="{base + 16}" width="860" height="14" fill="{BLUE}"/>',
             K.beacon(90, 560, 26), K.beacon(990, 560, 26),
             f'<g id="{p}wn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="110" y="250" width="860" height="140" rx="12" fill="#1a0a02" stroke="{WARN}" stroke-width="8"/>'
             f'<text x="540" y="306" font-size="30" letter-spacing="5" fill="{WARN}">SICHERHEITSSYSTEM</text>'
             f'<text x="540" y="364" font-size="50" fill="#fff">EINDÄMMUNG {M["id"]}: <tspan fill="{RED}">FEHLER</tspan></text></g>',
             f'<rect id="{p}bk" width="{W}" height="{H}" fill="#000" opacity="0"/>']
    sid = scene(t0, t1, "".join(inner) + VIGN, cam=None, bg="#08090e")
    cam = f"#{sid}c"
    s = p + "s"
    static_life(s, t0, t1, seed=8)
    # die Lampen flackern zu ihm hin (er zieht den Strom)
    for k in range(6):
        flicker(f"#{p}lp{k}", t0 + 0.05 + abs(k - 2.5) * 0.06, [(0, 0.2), (0.05, 1), (0.1, 0.3), (0.16, 1)])
    tout = wt("aus", t0) - 0.1                    # „Das Licht geht aus.“
    at(tout, f"#{p}bk", opacity=0.94)
    for k in range(6):
        at(tout, f"#{p}lp{k}", opacity=0)
    at(tout + 0.3, f"#{p}bk", opacity=0)
    at(tout + 0.3, f"#{p}lit", opacity=0.2)
    tween(tout + 0.35, f"#{p}wn", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 320"}, opacity=1, scale=1)
    loop(tout + 0.35, t1, f"#{p}rl", 0.55, {"opacity": 0.0}, {"opacity": 0.3})
    loop(tout + 0.35, t1, f"#{sid} .bcn", 0.55, {"opacity": 0.2}, {"opacity": 1})
    TICKS.extend([(t0 + 0.05, "static"), (tout, "click"), (tout + 0.35, "alarm")])
    # Risse mit Funken
    for k in range(5):
        tc = tout + 0.4 + k * 0.08
        tween(tc, f"#{p}k{k}", 0.15, ease="power2.out", attr={"stroke-dashoffset": 0})
    TICKS.extend([(tout + 0.4, "spark"), (tout + 0.6, "spark")])
    tsh = tout + 0.85
    at(tsh, f"#{p}gl", opacity=0)
    at(tsh, f"#{p}sh", opacity=1)
    for k in range(26):
        rng = random.Random(k)
        tween(tsh, f"#{p}s{k}", 0.9, ease="power2.out", x=rng.uniform(-520, 520), y=rng.uniform(-300, 520), rotation=rng.uniform(-200, 200), opacity=0)
    flash(tsh, "#cfe9ff", 0.7, 0.2)
    shake(cam, tsh, 24, 8)
    TICKS.append((tsh, "shatter"))
    # Sprünge in Bildfehlern: aus der Kuppel nach rechts aus dem Bild
    for k, (tj, x) in enumerate(((tsh + 0.2, 150), (tsh + 0.5, 320), (tsh + 0.85, 520), (tsh + 1.15, 1100))):
        glitch_to(s, tj, x, -20 * k)
    tween(tsh + 0.2, cam, t1 - tsh - 0.2, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 55%"}, scale=1.15)


# ================================================================= BOOTSHAUS (innen, Zentralperspektive)
BX0, BX1, BY0, BY1 = 330, 750, 520, 940          # Rückwand
DX0, DX1, DY0 = 400, 680, 600                     # offenes Seetor


def lake_view(p, static="", tower=False):
    """Blick durch das Seetor: Nachthimmel, Mond, See, Steg bis zum Ende ({p}st Platz für den Static)"""
    o = [f'<rect x="{DX0}" y="{DY0}" width="{DX1 - DX0}" height="{BY1 - DY0}" fill="url(#nightout)"/>',
         f'<circle cx="{DX1 - 70}" cy="{DY0 + 70}" r="22" fill="#dfe8f5"/><circle cx="{DX1 - 70}" cy="{DY0 + 70}" r="50" fill="#dfe8f5" opacity=".1"/>',
         f'<path d="M{DX0},{DY0 + 180} Q{DX0 + 90},{DY0 + 150} {DX0 + 150},{DY0 + 178} Q{DX0 + 220},{DY0 + 160} {DX1},{DY0 + 175} V{DY0 + 200} H{DX0}z" fill="#0a1510"/>',
         f'<rect x="{DX0}" y="{DY0 + 195}" width="{DX1 - DX0}" height="{BY1 - DY0 - 195}" fill="url(#water)"/>',
         f'<path d="M{DX0 + 160},{DY0 + 230} h60 M{DX0 + 140},{DY0 + 260} h80" stroke="#cfe2ff" stroke-width="3" opacity=".5"/>']
    if tower:
        o.append(f'<g stroke="#0a1510" stroke-width="5" fill="none"><path d="M{DX1 - 70},{DY0 + 185} L{DX1 - 58},{DY0 + 110} L{DX1 - 42},{DY0 + 110} L{DX1 - 30},{DY0 + 185}"/></g>'
                 f'<path d="M{DX1 - 20},{DY0 + 185} V{DY0 + 70}" stroke="#2a2f3a" stroke-width="4"/>'
                 f'<circle id="{p}twl" cx="{DX1 - 20}" cy="{DY0 + 68}" r="5" fill="{RED}"/>')
    o.append(f'<path d="M{540 - 36},{BY1} L{540 - 14},{DY0 + 200} L{540 + 14},{DY0 + 200} L{540 + 36},{BY1}z" fill="#4a3a2a"/>'
             f'<path d="M{540 - 30},{BY1 - 40} H{540 + 30} M{540 - 24},{BY1 - 100} H{540 + 24} M{540 - 19},{BY1 - 150} H{540 + 19}" stroke="#2a2118" stroke-width="3"/>')
    o.append(f'<g id="{p}st">{static}</g>')
    return "".join(o)


def boathouse(p, outside="", dark=0.0, boat=True, tv=True, bulb=True, front=""):
    """großes Bootshaus: Wasserkanal in der Mitte, Stege links/rechts, hinten das offene Seetor ({p}out),
    Glühbirne vorn ({p}bl), alter Fernseher im Regal rechts ({p}tv...), Boot im Kanal mit Funkgerät"""
    o = [f'<rect width="{W}" height="{H}" fill="#1d1712"/>',
         f'<path d="M0,0 L{BX0},{BY0} L{BX1},{BY0} L{W},0z" fill="#120e0a"/>',
         f'<path d="M0,0 L{BX0},{BY0} L{BX0},{BY1} L0,{H}z" fill="#2a2119"/>',
         f'<path d="M{W},0 L{BX1},{BY0} L{BX1},{BY1} L{W},{H}z" fill="#251d16"/>']
    for k in range(1, 8):                                           # Bretter an den Wänden
        f_ = k / 8
        xl = BX0 * f_
        o.append(f'<path d="M{xl:.0f},{BY0 * f_:.0f} L{xl:.0f},{H - (H - BY1) * f_:.0f}" stroke="#1a140f" stroke-width="5"/>'
                 f'<path d="M{W - xl:.0f},{BY0 * f_:.0f} L{W - xl:.0f},{H - (H - BY1) * f_:.0f}" stroke="#17120d" stroke-width="5"/>')
    for k in range(1, 6):                                           # Deckenbalken
        f_ = (k / 6) ** 1.4
        y = BY0 * f_
        xl = BX0 * f_
        o.append(f'<path d="M{xl:.0f},{y:.0f} H{W - xl:.0f}" stroke="#2c2219" stroke-width="{16 - k * 2}"/>')
    # Rückwand mit Tor
    o.append(f'<rect x="{BX0}" y="{BY0}" width="{BX1 - BX0}" height="{BY1 - BY0}" fill="#2e241b"/>')
    o.append(f'<g id="{p}out">{outside or lake_view(p)}</g>')
    o.append(f'<rect x="{DX0 - 14}" y="{DY0 - 14}" width="{DX1 - DX0 + 28}" height="14" fill="#3a2e24"/>'
             f'<rect x="{DX0 - 14}" y="{DY0}" width="14" height="{BY1 - DY0}" fill="#3a2e24"/><rect x="{DX1}" y="{DY0}" width="14" height="{BY1 - DY0}" fill="#3a2e24"/>')
    # Boden: Stege + Kanal
    o.append(f'<path d="M0,{H} L{BX0},{BY1} L{BX1},{BY1} L{W},{H}z" fill="#3e3024"/>')
    o.append(f'<path d="M430,{BY1} L650,{BY1} L870,{H} L210,{H}z" fill="url(#water)"/>')
    for k in range(1, 14):                                          # Querbretter der Stege
        y = BY1 + (H - BY1) * (k / 14) ** 1.7
        f_ = (y - BY1) / (H - BY1)
        xl, xc = BX0 * (1 - f_), 430 - (430 - 210) * f_
        o.append(f'<path d="M{xl:.0f},{y:.0f} H{xc:.0f} M{W - xc:.0f},{y:.0f} H{W - xl:.0f}" stroke="#2a2018" stroke-width="{2 + k // 3}"/>')
    for k in range(3):                                              # Lichtreflexe im Wasser
        y = BY1 + 120 + k * 260
        o.append(f'<path id="{p}wr{k}" d="M{500 - k * 30},{y} h{80 + k * 40}" stroke="#9fd0ff" stroke-width="{3 + k}" opacity=".35"/>')
    o.append(f'<path d="M430,{BY1} L210,{H} M650,{BY1} L870,{H}" stroke="#1a140f" stroke-width="10"/>')
    if boat:                                                        # Ruderboot im Kanal (mittlere Tiefe)
        o.append(f'<g id="{p}boat"><path d="M410,1290 Q540,1270 670,1290 L640,1370 Q540,1390 440,1370z" fill="#5a3a24" stroke="{INK}" stroke-width="7"/>'
                 f'<path d="M420,1300 Q540,1284 660,1300" stroke="#7a5236" stroke-width="8" fill="none"/>'
                 f'<g transform="translate(600,1300) scale(.16)">{radio_svg(p + "rd", 0, 0)}</g></g>')
    if tv:                                                          # Regal mit altem Fernseher, rechte Wand
        o.append(f'<path d="M820,1010 L1000,1050 L1000,1070 L820,1030z" fill="#4a3a2a" stroke="{INK}" stroke-width="5"/>'
                 f'<g transform="translate(905,1020) scale(.42) skewY(12)">{tv_svg(p + "tv", 0, 0)}</g>')
    if bulb:
        o.append(f'<path d="M540,0 V230" stroke="{INK}" stroke-width="5"/><g id="{p}bl"><circle cx="540" cy="262" r="320" fill="url(#lampg)" opacity=".45"/>'
                 f'<circle cx="540" cy="258" r="26" fill="#ffe9a8"/></g><rect x="526" y="222" width="28" height="18" fill="#3a3e48"/>')
    if dark:
        o.append(f'<rect id="{p}dk" width="{W}" height="{H}" fill="#000" opacity="{dark}"/>')
    o.append(front)
    return "".join(o)


def b_arrival():
    """Bootshaus: Held allein, Glühbirne summt -> Knistern -> Kamera zieht zum Seetor -> am Ende des Stegs steht er,
    ganz, doppelt so groß -> Gegenschuss: „Du hast keine Chance.“ (Glitch-Text)"""
    t0 = 23.4
    t_rev = 29.0
    t1 = 30.9
    beat("arrival", t0, t1)
    p = uid("BH")
    hp, hh = hero(310, 1640, 0.6, "neutral", item=False)
    sp = p + "S"
    outside = lake_view(p, static_fig(sp, 540, DY0 + 236, 0.15))
    inner = boathouse(p, outside) + f'<g id="w{hp}">{hh}</g>' + VIGN
    sid = scene(t0, t_rev, inner, cam=None, bg="#1d1712")
    cam = f"#{sid}c"
    at(t0, f"#{sp}w", opacity=0)
    loop(t0, t_rev, f"#{p}bl", 0.9, {"opacity": 1}, {"opacity": 0.75})
    flicker(f"#{p}bl", t0 + 1.1, [(0, 0.2), (0.08, 1), (0.16, 0.3), (0.26, 1)])
    for k in range(3):
        loop(t0 + k * 0.3, t_rev, f"#{p}wr{k}", 1.6 + k * 0.3, {"x": -14}, {"x": 14})
    tween(t0, cam, 2.2, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 50%"}, scale=1.05)
    K.look_around(hp, t0 + 0.3, t0 + 1.6)
    tk = t0 + 1.4                                     # Knistern im Dunkeln
    K.startle(hp, tk + 0.05)
    K.expr(hp, tk + 0.4, "suspicious")
    TICKS.extend([(t0 + 0.1, "hum"), (tk, "spark"), (tk + 0.35, "static")])
    ta = wt("am", 25.0) - 0.25                        # „Am Ende des Stegs steht er.“
    glitch_to(sp, ta, 0)
    static_life(sp, ta, t_rev, seed=11)
    tween(ta - 0.6, cam, 1.4, ease="power2.inOut", frm={"transformOrigin": "50% 39%"}, scale=2.3, late=True)
    td = wt("doppelt", ta)
    tween(td - 0.1, cam, 1.0, ease="sine.inOut", scale=1.25, late=True)      # zurück: Größenvergleich mit dem Helden
    K.look(hp, td, 10)
    K.expr(hp, td, "fear")
    TICKS.extend([(ta, "boom"), (td, "breath")])
    # Gegenschuss: nah, Angst; „DU HAST KEINE CHANCE.“ als Glitch
    p2 = uid("BR")
    hp2, hh2 = hero(540, 2150, 1.75, "fear", item=False)
    inner2 = (boathouse(p2, dark=0.45, boat=False, tv=False) + f'<rect width="{W}" height="{H}" fill="#1d1712" opacity=".4"/>'
              + f'<g id="w{hp2}">{hh2}</g>'
              + f'<g font-family="Montserrat" font-weight="900" text-anchor="middle" font-size="96" data-layout-allow-overlap>'
              f'<text id="{p2}g1" x="548" y="560" fill="{BLUE}" opacity="0">DU HAST KEINE</text><text id="{p2}g2" x="532" y="560" fill="{RED}" opacity="0">DU HAST KEINE</text>'
              f'<text id="{p2}g0" x="540" y="560" fill="#fff" opacity="0">DU HAST KEINE</text>'
              f'<text id="{p2}c0" x="540" y="690" fill="{RED}" font-size="120" opacity="0">CHANCE.</text></g>' + VIGN)
    sid2 = scene(t_rev, t1, inner2, cam=(1.0, 1.06), origin="50% 40%", bg="#1d1712")
    K.tremble(hp2, t_rev + 0.2, t1, 3)
    K.back_away(hp2, t_rev + 0.4, t1 - 0.2, -50)
    tdu = wt("du", t_rev - 0.2)
    for k, gid in enumerate(("g1", "g2", "g0")):
        tween(tdu + k * 0.03, f"#{p2}{gid}", 0.12, frm={"opacity": 0}, opacity=1)
    loop(tdu + 0.15, t1, f"#{p2}g1", 0.12, {"x": -8}, {"x": 10}, ease="steps(1)")
    loop(tdu + 0.15, t1, f"#{p2}g2", 0.14, {"x": 8}, {"x": -10}, ease="steps(1)")
    pop(f"#{p2}c0", wt("chance", tdu) - 0.05, "540 650", 2.0)
    shake(f"#{sid2}c", wt("chance", tdu), 18, 6)
    TICKS.extend([(tdu, "glitch"), (wt("chance", tdu), "boom")])


# ================================================================= Spind 005 + Gegenstand (Zufall in der Geschichte)
def locker_row(p, open_k=4):
    o = []
    for k in range(6):
        x = 70 + k * 160
        o.append(f'<g><rect x="{x}" y="420" width="150" height="1060" fill="#5a6270" stroke="{INK}" stroke-width="7"/>'
                 + "".join(f'<rect x="{x + 30}" y="{470 + j * 22}" width="90" height="8" rx="4" fill="#2a2f3a"/>' for j in range(5))
                 + f'<rect x="{x + 112}" y="900" width="14" height="70" rx="5" fill="#2a2f3a"/>'
                 + (f'<rect x="{x + 35}" y="620" width="80" height="44" rx="6" fill="#d8d2bf"/>'
                    f'<text x="{x + 75}" y="654" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="28" fill="#2a2d38">00{k + 1}</text>' if k != open_k else "")
                 + '</g>')
        if k == open_k:
            o.append(f'<rect x="{x + 6}" y="426" width="138" height="1048" fill="#07080c"/>'
                     f'<g id="{p}door"><rect x="{x}" y="420" width="150" height="1060" fill="#6a7280" stroke="{INK}" stroke-width="7"/>'
                     + "".join(f'<rect x="{x + 30}" y="{470 + j * 22}" width="90" height="8" rx="4" fill="#2a2f3a"/>' for j in range(5))
                     + f'<rect x="{x + 35}" y="620" width="80" height="44" rx="6" fill="#d8d2bf"/>'
                     f'<text x="{x + 75}" y="654" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="28" fill="{RED}">005</text></g>')
    return "".join(o)


def b_item_roulette():
    """die Spindwand; der Pfeil von letzter Nacht (Folge 3, violett) zeigt auf Spind 005 -> Tür auf -> im Spind dreht
    eine Trommel mit allen Gegenständen der Datenbank, wird langsamer, rastet ein (Ergebnis = gespeicherte Ziehung)."""
    t0 = 30.9
    t_spin = wt("zufall", 33.0) + 0.55
    t_stop = 38.45
    beat("item_roulette", t0, t_stop)
    p = uid("LK")
    hp, hh = hero(170, 1700, 0.62, "focused", item=False)
    vio = C.UV_VIO_L
    arrow = (f'<g id="{p}ar" opacity="0" style="filter:drop-shadow(0 0 10px {C.UV_VIO})">'
             f'<path d="M150,330 H620 V280 L740,360 L620,440 V390 H150z" fill="{vio}" opacity=".85"/>'
             f'<text x="380" y="370" text-anchor="middle" font-family="\'Special Elite\'" font-size="56" fill="#1d1712">005</text></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#2a2119"/>'
             + "".join(f'<path d="M0,{y} H{W}" stroke="#1d1712" stroke-width="6"/>' for y in range(100, 1920, 120))
             + f'<g transform="translate(0,150)">{arrow}{locker_row(p)}</g>'
             + f'<rect x="0" y="1630" width="{W}" height="290" fill="#3e3024"/>'
             + "".join(f'<path d="M0,{1630 + k * 60} H{W}" stroke="#2a2018" stroke-width="4"/>' for k in range(1, 5))
             + f'<circle cx="540" cy="200" r="600" fill="url(#lampg)" opacity=".25"/>'
             + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t_spin, inner, cam=None, bg="#2a2119")
    cam = f"#{sid}c"
    tpf = wt("pfeil", t0) - 0.1
    tween(tpf, f"#{p}ar", 0.5, ease="power2.out", frm={"opacity": 0, "x": -80}, opacity=1, x=0)
    tween(t0, cam, t_spin - t0, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 50%"}, scale=1.08)
    ts = wt("spind", t0) - 0.1
    tween(ts, cam, 0.9, ease="power2.inOut", frm={"transformOrigin": "73% 53%"}, scale=1.9, late=True)
    K.look(hp, tpf, 18)
    to = wt("was", ts)
    tween(to, f"#{p}door", 0.45, ease="back.out(1.4)", scaleX=0.08, svgOrigin="710 1100", late=True)
    TICKS.extend([(tpf, "soft"), (to, "click")])
    # Trommel im Spind
    reel = DR.reel("item", DRAW, loops=1)
    assert reel[-1] == ITEM
    cell, wx, wy, ww, wh = 230, 290, 620, 500, 560
    cy = wy + wh / 2
    strip = []
    for k, key in enumerate(reel):
        it = D.ITEMS[key]
        art, _ = G.item_glyph(key, f"{p}i{k}", it.get("draw"))
        s, dx, dy = G.fit("item", key, 170, 170)
        y = cy + k * cell
        strip.append(f'<g transform="translate({270 + dx + wx - 30:.0f},{y + dy:.0f}) scale({s:.4f})">{art}</g>'
                     f'<text x="{wx + 330}" y="{y + 14:.0f}" font-family="Montserrat" font-weight="900" font-size="30" fill="#e8ebf2">{it["id"]}</text>')
    n = len(reel)
    inner2 = (f'<rect width="{W}" height="{H}" fill="#16171d"/>'
              f'<rect x="{wx - 40}" y="{wy - 60}" width="{ww + 80}" height="{wh + 120}" rx="24" fill="#5a6270" stroke="{INK}" stroke-width="10"/>'
              f'<clipPath id="{p}wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="12"/></clipPath>'
              f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="12" fill="#07080c"/>'
              f'<g clip-path="url(#{p}wc)"><g id="{p}st">{"".join(strip)}</g>'
              f'<rect x="{wx}" y="{wy}" width="{ww}" height="120" fill="#07080c" opacity=".7"/><rect x="{wx}" y="{wy + wh - 120}" width="{ww}" height="120" fill="#07080c" opacity=".7"/></g>'
              f'<rect id="{p}fr" x="{wx - 12}" y="{cy - cell / 2:.0f}" width="{ww + 24}" height="{cell}" rx="10" fill="none" stroke="#e8ebf2" stroke-width="8"/>'
              f'<g font-family="Montserrat" font-weight="900" text-anchor="middle"><text x="540" y="{wy - 100}" font-size="28" letter-spacing="6" fill="#8a90a0">{len(D.ITEMS)} GEGENSTÄNDE · ZUFALL</text>'
              f'<text x="540" y="{wy + wh + 130}" font-size="30" letter-spacing="4" fill="{RED}">SPIND 005</text></g>'
              + VIGN)
    sid2 = scene(t_spin, t_stop + 0.25, inner2, cam=(1.0, 1.04), bg="#16171d")
    dist = (n - 1) * cell
    T = t_stop - t_spin
    tween(t_spin, f"#{p}st", T, ease="expo.out", frm={"y": 0}, y=-dist)
    for k in range(1, n):
        f_ = k / (n - 1)
        tt = t_stop if f_ >= 0.999 else t_spin + T * (-math.log2(1 - f_ * (1 - 2 ** -10)) / 10)
        TICKS.append((round(tt, 3), "tick"))
    at(t_stop, f"#{p}fr", attr={"stroke": LAMP})
    shake(f"#{sid2}c", t_stop, 10, 5)
    TICKS.append((t_stop, "land"))


def b_item_selected():
    """Enthüllung: Silhouette -> Licht -> TASCHENLAMPE -> BLENDET -> GRENZE (gesagt UND gezeigt): 3 Akku-Balken und:
    sie ist ein Gerät – Funkwellen um die Lampe -> „Du schaltest sie ein.“: Kegel an"""
    t0 = 38.7
    t1 = 46.5
    beat("item_selected", t0, t1)
    p = uid("FL")
    tb = wt("blendet", t0)
    tg = wt("gerät", t0)
    tsp = wt("spürt", t0)
    ton = wt("ein", wt("schaltest", t0)) + 0.05
    waves = (f'<g id="{p}wvw" opacity="0"><g id="{p}wv" stroke="{BLUE}" stroke-width="10" fill="none" stroke-linecap="round">'
             + "".join(f'<path d="M{540 - 210 - k * 70},{820 - k * 10} q-{50 + k * 16},140 0,{280 + k * 20}"/>'
                       f'<path d="M{540 + 210 + k * 70},{820 - k * 10} q{50 + k * 16},140 0,{280 + k * 20}"/>' for k in range(3)) + '</g></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#07070c"/>'
             f'<circle id="{p}gl" cx="540" cy="900" r="700" fill="url(#lampg)" opacity="0"/>' + waves
             + f'<g id="{p}sil" style="filter:brightness(0)">{flashlight_big(p + "a", 540, 1080, 1.75)}</g>'
             f'<g id="{p}lit" opacity="0">{flashlight_big(p + "b", 540, 1080, 1.75)}</g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="{p}n" x="540" y="250" font-size="96" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">TASCHEN<tspan fill="{LAMP}">LAMPE</tspan></text>'
             f'<text id="{p}f" x="540" y="320" font-size="36" letter-spacing="3" fill="{LAMP}" opacity="0">BLENDET</text>'
             f'<g id="{p}lm" opacity="0"><rect x="170" y="360" width="740" height="140" rx="12" fill="#1a0a02" stroke="{WARN}" stroke-width="5"/>'
             f'<text x="540" y="418" font-size="34" fill="{WARN}">GRENZE: 3 AKKU-BALKEN</text>'
             f'<text x="540" y="472" font-size="34" fill="#fff">UND: SIE IST EIN <tspan fill="{BLUE}">GERÄT</tspan></text></g></g>'
             f'<rect id="{p}fl" width="{W}" height="{H}" fill="#fff6cc" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.05), bg="#07070c")
    tween(t0 + 0.15, f"#{p}gl", 0.5, ease="power2.out", opacity=0.1)
    tween(t0 + 0.25, f"#{p}lit", 0.3, opacity=1)
    tween(t0 + 0.25, f"#{p}sil", 0.3, opacity=0)
    pop(f"#{p}n", t0 + 0.4, "540 220")
    tween(tb - 0.05, f"#{p}f", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    tween(tg - 0.3, f"#{p}lm", 0.22, ease="back.out(3)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 430"}, opacity=1, scale=1)
    for k in range(3):
        flicker(f"#{p}bb{k}", tg - 0.25 + k * 0.12, [(0, 0.2), (0.06, 1)])
    at(tsp - 0.1, f"#{p}wvw", opacity=1)
    loop(tsp - 0.1, t1, f"#{p}wv", 0.5, {"opacity": 0.15}, {"opacity": 0.9})
    loop(t0 + 0.6, t1, f"#{p}lit", 1.4, {"y": -6}, {"y": 6})
    at(ton, f"#{p}bbm", opacity=1)
    at(ton, f"#{p}blens", attr={"fill": "#ffffff"})
    tween(ton, f"#{p}fl", 0.6, ease="power2.out", frm={"opacity": 0.6}, opacity=0.0)
    tween(ton, f"#{p}gl", 0.3, opacity=0.35)
    TICKS.extend([(t0 + 0.25, "hum"), (t0 + 0.4, "stamp"), (tg - 0.3, "beep"), (tsp, "radio"), (ton, "click")])


def b_item_first_use():
    """Lampe an: Kegel über den Kanal bis zum Seetor -> er dreht den Kopf sofort (nah), ein Akku-Balken erlischt,
    Funken -> der alte Fernseher im Regal springt an: das Kinderzimmer, OKT 1987 – von allein."""
    t0, t1 = 46.5, 50.55
    tk = wt("der", 47.5) - 0.12                   # „Der alte Fernseher …“
    beat("item_first_use", t0, t1)
    p = uid("FU")
    hp, hh = hero(260, 1720, 0.66, "focused", item=True, back=True)
    sp = p + "S"
    outside = lake_view(p, static_fig(sp, 540, DY0 + 236, 0.15))
    cone = (f'<path id="{p}cone" d="M300,1530 L470,{DY0 + 40} L640,{DY0 + 40}z" fill="url(#beamg)" opacity=".9" style="mix-blend-mode:screen" transform="rotate(0)"/>'
            f'<ellipse id="{p}spot" cx="540" cy="{DY0 + 140}" rx="110" ry="140" fill="url(#lampg)" opacity=".8"/>')
    inner = boathouse(p, outside, dark=0.55, bulb=False) + cone + f'<g id="w{hp}">{hh}</g>' + VIGN
    sid = scene(t0, t0 + 0.8, inner, cam=(1.06, 1.12), origin="50% 42%", bg="#1d1712")
    static_life(sp, t0, t0 + 0.8, seed=14)
    tween(t0, f"#{p}cone", 0.12, frm={"opacity": 0}, opacity=0.9)
    TICKS.append((t0, "click"))
    # nah: der Kopf dreht sich sofort, Funken, Akku -1
    tsf = t0 + 0.8
    p2 = uid("FH")
    sc = 2.3
    inner2 = (f'<rect width="{W}" height="{H}" fill="#0c0f14"/><circle cx="540" cy="760" r="900" fill="url(#lampg)" opacity=".5"/>'
              + static_fig(p2, 600 + 35 * sc, 900 + 1330 * sc, sc) + VIGN)
    sid2 = scene(tsf, tk, inner2, cam=(1.0, 1.08), origin="50% 45%", bg="#0c0f14")
    static_life(p2, tsf, tk, seed=15, arms=False, head=False)
    tween(tsf, f"#{p2}hd", 0.18, ease="power4.out", frm={"rotation": -28, "svgOrigin": "0 -1160"}, rotation=0, late=True)
    tween(tsf, f"#{p2}pu", 0.16, ease="power4.out", frm={"x": -70}, x=0, late=True)
    flicker(f"#{p2}sp1", tsf + 0.15, [(0, 1), (0.06, 0.3), (0.12, 1), (0.3, 0)])
    flicker(f"#{p2}sp2", tsf + 0.22, [(0, 1), (0.06, 0.3), (0.12, 1), (0.3, 0)])
    at(tsf + 0.3, "#bt2", opacity=0.15)
    shake(f"#{sid2}c", tsf + 0.05, 12, 4)
    TICKS.extend([(tsf, "whoosh"), (tsf + 0.15, "spark"), (tsf + 0.3, "beep")])
    # der alte Fernseher springt an – von allein
    p3 = uid("TV")
    hp3, hh3 = hero(150, 2300, 1.6, "shock", item=True, back=True)
    inner3 = (f'<rect width="{W}" height="{H}" fill="#1d1712"/>'
              + "".join(f'<path d="M{x},0 V{H}" stroke="#17120d" stroke-width="8"/>' for x in range(60, 1080, 150))
              + f'<rect x="200" y="1160" width="780" height="50" fill="#4a3a2a" stroke="{INK}" stroke-width="7"/>'
              + tv_svg(p3, 600, 1120, 1.55) + f'<g id="w{hp3}" style="filter:brightness(.45)">{hh3}</g>' + VIGN)
    sid3 = scene(tk, t1, inner3, cam=(1.0, 1.12), origin="58% 45%", bg="#1d1712")
    ton = wt("springt", tk) + 0.05
    at(ton, f"#{p3}off", opacity=0)
    at(ton, f"#{p3}sr", opacity=0)
    at(ton + 0.25, f"#{p3}sr", opacity=1)
    loop(ton, t1, f"#{p3}nz", 0.16, {"opacity": 0.35}, {"opacity": 0.8}, ease="steps(2)")
    tween(ton, f"#{p3}tg", 0.3, frm={"opacity": 0}, opacity=0.9)
    flash(ton, BLUE, 0.35, 0.2)
    K.startle(hp3, ton + 0.05)
    TICKS.extend([(ton, "static"), (ton + 0.25, "hum")])


def b_weakness_clue():
    """„Licht aus.“: Dunkel, nur sein Bildschirm-Licht am Tor; er springt suchend näher -> im letzten Lichtstrahl
    (Mondlicht durch eine Ritze) der Schaltplan: Turm, Stahlmast GEERDET, Handschrift „ER BLEIBT DARAN HÄNGEN“;
    daneben der Stromzähler 0317 (Geheimnis)."""
    t0 = 50.55
    tpl = wt("im", 51.0) - 0.15
    t1 = 58.35
    beat("weakness_clue", tpl, t1)
    beat("secret_0317", tpl + 0.5, tpl + 2.2)
    p = uid("LA")
    hp, hh = hero(240, 1720, 0.66, "fear", item=True, back=True)
    sp = p + "S"
    outside = lake_view(p, static_fig(sp, 540, DY0 + 236, 0.15))
    inner = boathouse(p, outside, dark=0.82, bulb=False) + f'<g id="w{hp}" style="filter:brightness(.4)">{hh}</g>' + VIGN
    sid = scene(t0, tpl, inner, cam=(1.0, 1.06), origin="50% 40%", bg="#000")
    static_life(sp, t0, tpl, seed=21)
    glitch_to(sp, tpl - 0.7, -40, 30)
    K.hide(hp, t0 + 0.1, 0.35)
    TICKS.extend([(t0 + 0.02, "click"), (tpl - 0.7, "static")])
    # der Plan
    p2 = uid("PL")
    inner2 = (f'<rect width="{W}" height="{H}" fill="#14100c"/>'
              + "".join(f'<path d="M{x},0 V{H}" stroke="#0e0b08" stroke-width="8"/>' for x in range(40, 1080, 140))
              + plan_svg(p2)
              + f'<clipPath id="{p2}mc"><path id="{p2}band" d="M-300,0 L-60,0 L340,1920 L100,1920z"/></clipPath>'
              f'<rect width="{W}" height="{H}" fill="#000" opacity=".74"/>'
              f'<g clip-path="url(#{p2}mc)" data-layout-ignore><g style="filter:brightness(1.15)">{plan_svg(p2 + "L")}</g><rect width="{W}" height="{H}" fill="#cfe2ff" opacity=".12"/></g>' + VIGN)
    sid2 = scene(tpl, t1, inner2, cam=(1.0, 1.1), origin="55% 55%", bg="#14100c")
    tween(tpl, f"#{p2}band", t1 - tpl, ease="sine.inOut", frm={"x": 120}, x=760)
    tm = wt("mast", tpl)
    tween(tm, f"#{sid2}c", 0.9, ease="power2.inOut", scale=1.35, transformOrigin="62% 55%", late=True)
    tg = wt("geerdet", tpl)
    for q in (p2, p2 + "L"):
        loop(tg, t1, f"#{q}gnd", 0.5, {"opacity": 0.4}, {"opacity": 1})
    th = wt("daneben", tpl)
    for q in (p2, p2 + "L"):
        tween(th + 0.2, f"#{q}hcr", 1.6, ease="none", attr={"width": 460})
        tween(wt("hängen", th) - 0.2, f"#{q}arr", 0.4, attr={"stroke-dashoffset": 0})
    tween(th, f"#{sid2}c", 1.2, ease="power2.inOut", scale=1.55, transformOrigin="70% 45%", late=True)
    # Zähler 0317 flackert einmal (kein Wort dazu)
    tsec = tpl + 0.6
    for q in (p2, p2 + "L"):
        flicker(f"#{q}mtn", tsec, [(0, 0.2), (0.08, 1), (0.16, 0.2), (0.3, 1)])
    TICKS.extend([(tpl + 0.1, "breath"), (tsec, "beep"), (th + 0.2, "write")])


def b_decision_lure():
    """Funkgerät im Boot knistert an (von allein!), Anzeige: Kinderzimmer, dann kurz sein AUGE (fairer Hinweis);
    die Stimme sagt „Bleib hier. Licht aus.“ -> Totale: Boot (A) oder Tor mit Ufer-Laternen und Turm (B), Countdown."""
    t0 = 58.35
    tdc = wt("verstecken", t0) - 0.2
    t1 = DEC_END + 2.9
    beat("lure", t0, tdc)
    beat("decision_lure", tdc, t1)
    p = uid("RD")
    inner = (f'<rect width="{W}" height="{H}" fill="#0c0d10"/>'
             f'<path d="M-60,1180 Q540,1080 1140,1180 L1040,1600 Q540,1700 40,1600z" fill="#5a3a24" stroke="{INK}" stroke-width="12"/>'
             f'<path d="M-40,1210 Q540,1120 1120,1210" stroke="#7a5236" stroke-width="20" fill="none"/>'
             + radio_svg(p, 520, 1130, 1.35) + VIGN)
    sid = scene(t0, tdc, inner, cam=(1.0, 1.15), origin="50% 50%", bg="#0c0d10")
    tk = wt("knistert", t0) - 0.1
    at(tk, f"#{p}dp", opacity=0)
    at(tk, f"#{p}dr", opacity=1)
    at(tk, f"#{p}led", attr={"fill": "#ff3a3a"})
    tween(tk, f"#{p}rg", 0.3, frm={"opacity": 0}, opacity=0.7)
    ts = wt("stimme", tk)
    loop(ts - 0.4, tdc, f"#{p}wv", 0.22, {"opacity": 0.2}, {"opacity": 1}, ease="steps(2)")
    tl = wt("licht", ts)                            # „… Licht aus.“: die Anzeige zeigt kurz sein Auge
    flicker(f"#{p}de", tl - 0.05, [(0, 1), (0.08, 0), (0.14, 1), (0.5, 0)])
    TICKS.extend([(tk, "radio"), (ts, "radio"), (tl - 0.05, "static")])
    # Totale: Entscheidung
    p2 = uid("DC")
    hp, hh = hero(250, 1640, 0.6, "unsure", item=True)
    outside = lake_view(p2, "", tower=True) + "".join(
        f'<g><path d="M{DX1 - 20 - k * 40},{DY0 + 195} v-26" stroke="#2a2f3a" stroke-width="3"/><circle id="{p2}lt{k}" cx="{DX1 - 20 - k * 40}" cy="{DY0 + 166}" r="5" fill="{LAMP}"/></g>'
        for k in range(5))
    inner2 = (boathouse(p2, outside, dark=0.45, tv=True, bulb=False) + f'<circle cx="610" cy="1240" r="150" fill="url(#tvg)" opacity=".6"/>'
              f'<g id="w{hp}">{hh}</g>'
              f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
              f'<g id="{p2}la" opacity="0"><rect x="430" y="1160" width="220" height="64" rx="10" fill="#000" fill-opacity=".6" stroke="#fff" stroke-width="4"/><text x="540" y="1206" font-size="40" fill="#fff">BOOT</text></g>'
              f'<g id="{p2}lb" opacity="0"><rect x="420" y="430" width="240" height="64" rx="10" fill="#000" fill-opacity=".6" stroke="#fff" stroke-width="4"/><text x="540" y="476" font-size="40" fill="#fff">TURM</text></g></g>'
              + VIGN)
    sid2 = scene(tdc, t1, inner2, cam=None, bg="#1d1712")
    cam = f"#{sid2}c"
    tween(tdc, cam, 2.2, ease="sine.out", frm={"scale": 1.3, "transformOrigin": "50% 60%"}, scale=1.0)
    tween(tdc + 0.1, f"#{p2}la", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    K.look(hp, tdc + 0.1, 18)
    tt = wt("turm", tdc)
    tween(tt - 0.4, f"#{p2}lb", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    K.look(hp, tt - 0.4, 6)
    for k in range(5):
        loop(tdc + k * 0.1, t1, f"#{p2}lt{k}", 0.8 + k * 0.1, {"opacity": 0.5}, {"opacity": 1})
    loop(tdc, t1, f"#{p2}twl", 1.0, {"opacity": 0.2}, {"opacity": 1}, ease="steps(1)")
    tween(DEC_END - 0.4, cam, t1 - DEC_END + 0.4, ease="sine.inOut", frm={"transformOrigin": "50% 60%"}, scale=1.1, late=True)
    cards = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="dca" opacity="0"><rect x="60" y="180" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{RED}" stroke-width="8"/>'
             f'<text x="290" y="270" font-size="80" fill="#fff">A</text><text x="290" y="336" font-size="34" fill="#fff">IM BOOT VERSTECKEN</text>'
             f'<text x="290" y="386" font-size="28" fill="#9aa0b0">DUNKEL · LAMPE AUS</text></g>'
             f'<g id="dcb" opacity="0"><rect x="560" y="180" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{LAMP}" stroke-width="8"/>'
             f'<text x="790" y="270" font-size="80" fill="#fff">B</text><text x="790" y="336" font-size="34" fill="#fff">MIT LICHT ZUM TURM</text>'
             f'<text x="790" y="386" font-size="28" fill="#9aa0b0">200 M · LAMPE AN</text></g>'
             + "".join(f'<text id="dcn{k}" x="540" y="720" font-size="200" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">{3 - k}</text>' for k in range(3))
             + '</g>')
    overlay(DEC_END - 0.4, t1, svg(cards), z=5)
    tween(DEC_END - 0.5, f"#{p2}la,#{p2}lb", 0.25, opacity=0, late=True)
    tween(DEC_END - 0.4, "#dca", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    tween(DEC_END - 0.3, "#dcb", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 60}, opacity=1, x=0)
    for k in range(3):
        tc = DEC_END + 0.2 + k * 0.9
        pop(f"#dcn{k}", tc, "540 660", 1.8)
        if k < 2:
            at(tc + 0.85, f"#dcn{k}", opacity=0)
        TICKS.append((tc, "beep"))


# ================================================================= B: mit Licht zum Turm
def b_see_through_lure():
    """Lauf am Ufer: Lampe an, Kegel nach vorn; hinter ihm springt er in Bildfehlern näher, die Laternen platzen
    nacheinander (er zieht ihren Strom); Akku: 1 Balken."""
    t0 = DEC_END + 2.9
    t1 = 74.0
    beat("see_through_lure", t0, t0 + 1.0)
    beat("hunt", t0 + 1.0, t1)
    beat("travel", t0, t1)
    p = uid("RN")
    hp, hh = hero(700, 1600, 0.58, "determined", item=True)
    lanterns = "".join(
        f'<g transform="translate({-900 + k * 420},1560)"><path d="M0,0 V-300" stroke="#1a1d24" stroke-width="12"/>'
        f'<rect x="-22" y="-360" width="44" height="60" rx="6" fill="#1a1d24"/>'
        f'<g id="{p}ln{k}"><circle cx="0" cy="-330" r="110" fill="url(#lampg)" opacity=".7"/><rect x="-14" y="-350" width="28" height="40" fill="#ffe9a8"/></g>'
        f'<g id="{p}lx{k}" opacity="0">' + "".join(f'<path d="M0,-330 l{math.cos(a) * 60:.0f},{math.sin(a) * 60:.0f}" stroke="#fff6cc" stroke-width="6"/>' for a in (0.3, 1.4, 2.5, 3.6, 4.7, 5.8)) + '</g></g>'
        for k in range(9))
    sky = (f'<rect width="{W}" height="{H}" fill="url(#nightout)"/><circle cx="860" cy="260" r="46" fill="#dfe8f5"/><circle cx="860" cy="260" r="110" fill="#dfe8f5" opacity=".07"/>')
    lake_ = (f'<path d="M-200,1180 H1300 V1420 H-200z" fill="url(#water)"/>'
             + "".join(f'<path d="M{x},{y} h{w}" stroke="#cfe2ff" stroke-width="3" opacity=".4"/>' for x, y, w in ((100, 1250, 90), (600, 1300, 120), (300, 1380, 70), (820, 1220, 80))))
    far = "".join(Fo.pine(x, 1185, h, "#0b1410") for x, h in ((40, 300), (150, 360), (330, 280), (980, 320), (1060, 280)))
    inner = (sky + far + lake_ + f'<path d="M-200,1420 H1300 V1920 H-200z" fill="#1d2418"/>'
             f'<path d="M-200,1600 H1300" stroke="#3a3428" stroke-width="70" opacity=".8"/>'
             f'<g id="{p}sc">{lanterns}</g>'
             + static_fig(p + "S", 180, 1600, 0.4)
             + f'<path id="{p}cone" d="M780,1450 L1180,1300 L1180,1640z" fill="url(#beamg)" opacity=".8" style="mix-blend-mode:screen"/>'
             f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.05), bg="#05070c")
    tween(t0, f"#{p}sc", t1 - t0, ease="none", frm={"x": 0}, x=-1500)
    K.walk(hp, t0, t1, 60, step=0.28, run=True)
    s = p + "S"
    static_life(s, t0, t1, seed=31)
    at(t0, f"#{s}w", opacity=0)
    glitch_to(s, t0 + 0.9, -60)
    for k, (tj, x) in enumerate(((t0 + 1.8, 40), (t0 + 2.6, 140), (t0 + 3.3, 220), (t0 + 4.1, 300))):
        glitch_to(s, tj, x)
    # die Laternen platzen hinter ihm, wenn er an ihnen vorbeispringt
    tp = wt("platzen", t0) - 0.5
    for j, k in enumerate((3, 4, 5)):
        tt = tp + j * 0.35
        at(tt, f"#{p}ln{k}", opacity=0)
        flicker(f"#{p}lx{k}", tt, [(0, 1), (0.12, 0)])
        TICKS.append((round(tt, 3), "pop"))
    at(tp + 0.3, "#bt1", opacity=0.15)
    loop(t0, t1, f"#{p}cone", 0.28, {"y": -10}, {"y": 10})
    K.expr(hp, wt("folgt", t0), "fear")
    TICKS.extend([(t0, "click"), (t0 + 0.3, "run")])


def b_counter():
    """am Turm: Wurf an den Stahlmast -> er springt hinterher, greift zu -> Blitz, der Strom läuft durch das
    Erdungsseil in den Boden -> er hängt fest, zerfällt in Streifen, kommt nicht los."""
    t0, t1 = 74.0, 78.45
    beat("counter", t0, t1)
    p = uid("TW")
    hp, hh = hero(880, 1640, 0.5, "determined", item=True)
    tower = (f'<g stroke="#1a140f" stroke-width="16" fill="none"><path d="M60,1640 L170,560 L330,560 L440,1640 M110,1150 H390 M140,860 H360 M60,1640 L390,1150 L110,1150 L360,860"/></g>'
             f'<rect x="120" y="460" width="260" height="110" fill="#2a2119" stroke="{INK}" stroke-width="8"/><path d="M100,470 L250,380 L400,470z" fill="#1d1712" stroke="{INK}" stroke-width="8"/>')
    mast = (f'<rect x="572" y="300" width="36" height="1340" fill="#8a909e" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M560,320 H620" stroke="{INK}" stroke-width="10"/><circle cx="590" cy="290" r="12" fill="{RED}"/>'
            f'<path d="M590,1500 Q640,1600 700,1640" stroke="#c98a3a" stroke-width="10" fill="none"/>'
            f'<path id="{p}arc" d="M590,700 L600,900 L585,1100 L598,1300 L590,1500 Q640,1600 700,1640 L700,1720" stroke="{BLUE}" stroke-width="12" fill="none" stroke-dasharray="1400" stroke-dashoffset="1400" style="filter:drop-shadow(0 0 10px {BLUE})"/>'
            f'<path d="M700,1640 V1700 M660,1700 H740 M672,1720 H728 M686,1740 H714" stroke="#c98a3a" stroke-width="8"/>')
    fl_svg = C.flashlight(p + "F")
    lamp = f'<g id="{p}lp" opacity="0"><g transform="translate(850,1440) rotate(-30) scale(.22)">{fl_svg}</g></g>'
    inner = (f'<rect width="{W}" height="{H}" fill="url(#nightout)"/><circle cx="900" cy="250" r="44" fill="#dfe8f5"/>'
             f'<path d="M0,1640 H1080 V1920 H0z" fill="#1d2418"/>' + tower + mast
             + static_fig(p + "S", 360, 1660, 0.5)
             + lamp + f'<rect id="{p}fx" width="{W}" height="{H}" fill="{BLUE}" opacity="0" style="mix-blend-mode:screen"/>'
             f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#08101f")
    cam = f"#{sid}c"
    s = p + "S"
    static_life(s, t0, t1, seed=41)
    at(t0, f"#{s}w", opacity=0)
    glitch_to(s, t0 + 0.3, -260)
    tween(t0, cam, t1 - t0, ease="sine.inOut", frm={"scale": 1.12, "transformOrigin": "60% 60%"}, scale=1.0)
    # Wurf
    tth = wt("wirfst", t0) + 0.1
    tween(tth, f"#w{hp}", 0.2, ease="power2.out", rotation=-8, svgOrigin="880 1640")
    tween(tth + 0.2, f"#w{hp}", 0.3, ease="power2.out", rotation=0, late=True)
    at(tth + 0.1, f"#{hp}hm", opacity=0)
    at(tth + 0.1, f"#{p}lp", opacity=1)
    tween(tth + 0.1, f"#{p}lp", 0.55, ease="power1.in", frm={"x": 0, "y": 0, "rotation": 0}, x=-250, y=120, rotation=-200, svgOrigin="850 1440")
    TICKS.extend([(tth, "whoosh"), (tth + 0.65, "clank")])
    # er springt hinterher und greift zu
    tg = wt("greift", tth)
    glitch_to(s, tg - 0.55, 20)
    glitch_to(s, tg - 0.15, 140)
    tween(tg, f"#{s}ar", 0.15, ease="power3.out", rotation=-6, svgOrigin="140 -1100", late=True)
    flash(tg + 0.1, BLUE, 0.85, 0.3)
    tween(tg + 0.1, f"#{p}arc", 0.5, ease="power1.in", attr={"stroke-dashoffset": 0})
    loop(tg + 0.6, t1, f"#{p}arc", 0.12, {"opacity": 0.4}, {"opacity": 1}, ease="steps(1)")
    loop(tg + 0.1, t1, f"#{p}fx", 0.2, {"opacity": 0.0}, {"opacity": 0.25}, ease="steps(1)")
    shake(cam, tg + 0.1, 22, 10)
    # er hängt fest: zittert, zerfällt in Streifen
    loop(tg + 0.2, t1, f"#{s}w", 0.06, {"x": 136}, {"x": 144}, ease="steps(1)")
    loop(tg + 0.2, t1, f"#{s}bd", 0.1, {"skewX": -6, "svgOrigin": "0 -620"}, {"skewX": 6}, ease="steps(1)")
    K.back_away(hp, tg + 0.2, t1 - 0.3, 60)
    K.expr(hp, tg + 0.3, "shock")
    at(tth + 0.65, "#bt0", opacity=0.15)
    TICKS.extend([(tg, "static"), (tg + 0.1, "hv"), (tg + 0.1, "boom"), (tg + 1.0, "spark"), (tg + 1.6, "spark")])


# ================================================================= Enden, Memory, Abstimmung
def ending_screen(t0, t1, success, reason_lines):
    col = GREEN if success else RED
    word = "SUCCESS." if success else "FAILED."
    sub = "DU HAST DIESE NACHT ÜBERLEBT." if success else "DU HAST DIESE NACHT NICHT ÜBERLEBT."
    o = [f'<rect width="{W}" height="{H}" fill="#020303"/>',
         f'<circle cx="540" cy="860" r="760" fill="url(#{"fgreen" if success else "redglow"})" opacity="{.18 if success else .25}"/>',
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="es0" x="540" y="420" font-size="58" fill="#e8ebf2" letter-spacing="4" opacity="0">SURVIVAL STATUS:</text>'
         f'<text id="es1" x="540" y="570" font-size="150" fill="{col}" opacity="0">{word}</text>'
         f'<text id="es2" x="540" y="680" font-size="44" fill="#fff" opacity="0">{sub}</text>']
    for k, ln in enumerate(reason_lines):
        o.append(f'<text id="es{3 + k}" x="540" y="{780 + k*52}" font-size="34" font-weight="800" fill="#9aa0b0" opacity="0">{ln}</text>')
    o.append('</g>' + VIGN)
    sid = scene(t0, t1, "".join(o), cam=(1.0, 1.04), bg="#020303")
    tween(t0 + 0.1, "#es0", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(t0 + 0.45, "#es1", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.8, "svgOrigin": "540 520"}, opacity=1, scale=1)
    shake(f"#{sid}c", t0 + 0.47, 18)
    tween(t0 + 0.9, "#es2", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    for k in range(len(reason_lines)):
        tween(t0 + 1.3 + k * 0.2, f"#es{3 + k}", 0.3, frm={"opacity": 0}, opacity=1)
    TICKS.append((t0 + 0.45, "boom" if not success else "land"))
    return sid


TAG_DE = {"1987 BEDROOM": "KINDERZIMMER 1987", "GROUNDED METAL": "GEERDETES METALL", "DRAWN TO DEVICES": "FOLGT GERÄTEN"}


def memory_update(t0, t1, y0):
    """Endkarte 'MONSTER MEMORY UPDATED': was diese Folge freigeschaltet hat (aus memory.py, nie erfunden)"""
    want = ["BESONDERHEIT", "FÄHIGKEITEN", "SCHWÄCHE", "03:17-AM-VERBINDUNG", "ÜBERLEBENSSTRATEGIE"]
    got = dict(MEM_NEW)
    rows = []
    for lab in want:
        if got.get(lab) is True:
            val = {"BESONDERHEIT": TAG_DE.get(TRAIT["trait_tag"], TRAIT["trait_tag"]),
                   "FÄHIGKEITEN": TAG_DE.get(TRAIT["tags"]["ability"], TRAIT["tags"]["ability"]),
                   "SCHWÄCHE": TAG_DE.get(TRAIT["tags"]["weakness"], TRAIT["tags"]["weakness"])}.get(lab, "FREIGESCHALTET")
            rows.append((lab, val, GREEN, "✔"))
        elif lab == "ÜBERLEBENSSTRATEGIE" and got.get(lab, 0) is None:
            rows.append((lab, MM.NOT_RECOVERED, RED, "✖"))
        else:
            rows.append((lab, MM.LOCKED, RED, "✖"))
    h = 96 + len(rows) * 62
    o = [f'<g id="mu" opacity="0"><rect x="60" y="{y0}" width="960" height="{h}" rx="12" fill="#0b0c10" fill-opacity=".95" stroke="#5a5e6e" stroke-width="4"/>'
         f'<text x="96" y="{y0 + 56}" font-family="Montserrat" font-weight="900" font-size="34" letter-spacing="2" fill="#fff">MONSTER MEMORY <tspan fill="{RED}">UPDATED</tspan></text>'
         f'<text x="984" y="{y0 + 56}" text-anchor="end" font-family="\'Special Elite\'" font-size="26" fill="#8a90a0">FILE {M["id"]}</text>']
    for k, (lab, val, col, mark) in enumerate(rows):
        y = y0 + 118 + k * 62
        icon = {"✔": f'<path d="M100,{y - 14} l12,14 l24,-30" stroke="{col}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
                "✖": f'<path d="M102,{y - 30} l28,28 m0,-28 l-28,28" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'}[mark]
        o.append(f'<g id="mu{k}" opacity="0">{icon}'
                 f'<text x="156" y="{y}" font-family="\'Special Elite\'" font-size="30" fill="#9aa0b0">{lab}</text>'
                 f'<text x="980" y="{y}" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="30" fill="{col if mark != "✔" else "#fff"}">{val}</text></g>')
    o.append('</g>')
    overlay(t0, t1, svg("".join(o)), z=6)
    tween(t0, "#mu", 0.2, ease="power2.out", frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    for k in range(len(rows)):
        at(t0 + 0.25 + k * 0.14, f"#mu{k}", opacity=1)
        TICKS.append((t0 + 0.25 + k * 0.14, "type"))
    return rows


def b_ending():
    if PATH == "B":
        t0, t1 = WIN["counter"][1], 81.8
        beat("ending", t0, t1)
        ending_screen(t0, t1, True, ["DER GEERDETE MAST HÄLT IHN FEST."])
        memory_update(t0 + 1.0, t1, 880)
    else:
        t0, t1 = WIN["caught"][1], 83.3
        beat("ending", t0, t1)
        ending_screen(t0, t1, False, ["WARUM? GERÄTE IN SEINER NÄHE GEHEN", "VON ALLEIN AN. DIE STIMME IM FUNK WAR ER."])
        memory_update(t0 + 1.9, t1, 920)


def b_another_subject():
    """Cliffhanger: Lampe aus, er hängt am Mast – trotzdem dreht sich der Bildschirm zu dir; das Bild springt auf einen
    Radar: ein Signal 005 genau da, wo du stehst -> Gegenschuss: unter deiner Jacke blinkt etwas rot."""
    t0 = 81.8
    t1 = TOTAL - 6.0
    beat("another_subject", t0, t1)
    p = uid("CL")
    sc = 2.4
    inner = (f'<rect width="{W}" height="{H}" fill="#08101f"/><rect x="980" y="0" width="70" height="{H}" fill="#8a909e" stroke="{INK}" stroke-width="6"/>'
             + static_fig(p, 500 + 35 * sc, 900 + 1330 * sc, sc)
             + f'<rect id="{p}fx" width="{W}" height="{H}" fill="{BLUE}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    tg = wt("genau", t0) - 0.1
    sid = scene(t0, tg, inner, cam=(1.0, 1.1), origin="45% 45%", bg="#08101f")
    static_life(p, t0, tg, seed=51, arms=False, head=False)
    loop(t0, tg, f"#{p}fx", 0.25, {"opacity": 0.0}, {"opacity": 0.15}, ease="steps(1)")
    at(t0, f"#{p}hd", rotation=-25, svgOrigin="0 -1160")
    tdr = wt("dreht", t0)
    tween(tdr, f"#{p}hd", 0.7, ease="power2.inOut", rotation=0, svgOrigin="0 -1160", late=True)
    tsg = wt("signal", tdr) - 0.4
    screen(p, tsg, "signal")
    loop(tsg + 0.2, tg, f"#{p}dot", 0.5, {"opacity": 1}, {"opacity": 0.2}, ease="steps(1)")
    tween(tsg, f"#{sid}c", 0.8, ease="power2.out", scale=1.35, transformOrigin="45% 45%", late=True)
    TICKS.extend([(t0 + 0.1, "static"), (tdr, "static"), (tsg, "beep"), (tsg + 0.5, "beep"), (tsg + 1.0, "beep")])
    # Gegenschuss: der Held, und an ihm blinkt etwas
    p2 = uid("CH")
    hp, hh = hero(540, 2100, 1.6, "suspicious", item=False)
    inner2 = (f'<rect width="{W}" height="{H}" fill="#08101f"/><circle cx="540" cy="900" r="700" fill="url(#tvg)" opacity=".25"/>'
              f'<g id="w{hp}">{hh}</g>'
              f'<g id="{p2}dot"><circle cx="600" cy="1330" r="60" fill="{RED}" opacity=".35" style="filter:blur(10px)"/><circle cx="600" cy="1330" r="12" fill="#ff5a5a"/></g>' + VIGN)
    sid2 = scene(tg, t1, inner2, cam=(1.0, 1.12), origin="45% 75%", bg="#08101f")
    loop(tg + 0.2, t1, f"#{p2}dot", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")
    K.look(hp, tg + 0.6, -8)
    K.expr(hp, tg + 0.8, "shock")
    TICKS.extend([(tg + 0.2, "beep"), (tg + 0.7, "beep"), (tg + 1.2, "beep"), (tg + 1.7, "beep")])


def b_vote():
    if PATH == "B":
        t0, t1 = WIN["another_subject"][1], TOTAL
        q = ST.NEXT_QUESTION[4]
        cards = [("A", q["A"], "zone"), ("B", q["B"], "gas")]
        head = [("ZONE 03:17", "03:17"), ("ODER TANKSTELLE?", "TANKSTELLE?")]
    else:
        t0, t1 = WIN["ending"][1], TOTAL
        cards = [("A", "IM BOOT VERSTECKEN", "boat"), ("B", "MIT LICHT ZUM TURM", "tower")]
        head = [("HÄTTEST DU DIE", None), ("LAMPE ANGELASSEN?", "LAMPE")]
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06), big_text("vq", head, 260, 76)]
    for k, (letter, txt, icon) in enumerate(cards):
        x = 70 + k * 500
        art = {"zone": f'<rect x="{x + 100}" y="700" width="240" height="190" rx="10" fill="#1a0a0a" stroke="{RED}" stroke-width="6"/>'
                       f'<text x="{x + 220}" y="790" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="{RED}">ZONE</text>'
                       f'<text x="{x + 220}" y="850" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="#fff">03:17</text>',
               "gas": f'<rect x="{x + 150}" y="700" width="140" height="210" rx="12" fill="#2f3542" stroke="{INK}" stroke-width="6"/>'
                      f'<rect x="{x + 172}" y="724" width="96" height="60" fill="#0b2a18"/><path d="M{x + 290},760 q40,0 40,60 v60" stroke="{INK}" stroke-width="8" fill="none"/>'
                      f'<text x="{x + 220}" y="880" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="{RED}">24 H</text>',
               "boat": f'<path d="M{x + 80},820 Q{x + 220},800 {x + 360},820 L{x + 330},890 Q{x + 220},910 {x + 110},890z" fill="#5a3a24" stroke="{INK}" stroke-width="6"/>',
               "tower": f'<path d="M{x + 150},910 L{x + 190},700 L{x + 250},700 L{x + 290},910" stroke="#9aa0b0" stroke-width="8" fill="none"/>'
                        f'<path d="M{x + 330},910 V660" stroke="#8a909e" stroke-width="12"/><circle cx="{x + 330}" cy="650" r="9" fill="{RED}"/>'}[icon]
        lines = K.wrap_words(txt, 14)
        o.append(f'<g id="vc{k}" opacity="0"><rect id="vc{k}r" x="{x}" y="480" width="440" height="760" rx="24" fill="#0c0d12" stroke="#3a3f4c" stroke-width="8"/>'
                 f'<text x="{x + 220}" y="610" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="110" fill="{RED if k else "#fff"}">{letter}</text>{art}'
                 + "".join(f'<text x="{x + 220}" y="{1110 + j*50}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{min(42, int(400 / (0.7 * max(len(l) for l in lines))))}" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
                 + '</g>')
    o.append(f'<g id="vct" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="70" y="1290" width="940" height="140" rx="22" fill="{RED}"/>'
             f'<text x="540" y="1356" font-size="46" fill="#fff">{"SCHREIB A ODER B IN DIE" if PATH == "B" else "SCHREIB ES IN DIE"}</text>'
             f'<text x="540" y="1408" font-size="46" fill="#fff">KOMMENTARE</text></g>'
             f'<g id="vnx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="1700" font-size="30" fill="#9aa0b0" letter-spacing="3">{"DIE MEHRHEIT ENTSCHEIDET FOLGE 5" if PATH == "B" else "NÄCHSTE FOLGE"}</text>'
             f'<text x="540" y="1770" font-size="50" fill="{RED}">FOLGE 5: 03:17 AM</text>'
             f'<text x="540" y="1830" font-size="24" fill="#5a5e6e" letter-spacing="3">THE LAST NIGHT · 03:17 AM</text></g>' + VIGN)
    sid = scene(t0, t1, "".join(o), cam=None, bg="#05060a")
    for k in range(len(head)):
        pop(f"#vq{k}", t0 + 0.1 + k * 0.15, "540 300")
    for k in range(2):
        tween(t0 + 0.4 + k * 0.12, f"#vc{k}", 0.35, ease="back.out(1.8)", frm={"opacity": 0, "y": 80}, opacity=1, y=0)
    tween(t0 + 1.0, "#vct", 0.35, ease="back.out(2)", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "540 1360"}, opacity=1, scale=1)
    tween(t0 + 1.4, "#vnx", 0.35, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    t, i = t0 + 1.6, 0
    while t < t1 - 0.4:
        at(t, f"#vc{i}r", attr={"stroke": RED}); at(t, f"#vc{1 - i}r", attr={"stroke": "#3a3f4c"})
        TICKS.append((t, "soft"))
        i = 1 - i
        t += 0.6
    tween(t1 - 0.6, f"#{sid}", 0.6, ease="power1.in", opacity=0, late=True)
    TICKS.append((t0 + 0.1, "boom"))


# ================================================================= A: im Boot verstecken (Köder)
def b_follow_lure():
    """er kriecht ins Boot, Lampe aus; das Funkgerät neben ihm verstummt – Stille."""
    t0 = DEC_END + 2.9
    t1 = wt("dann", t0 + 2.0) - 0.1
    beat("follow_lure", t0, t1)
    p = uid("BT")
    hp, hh = hero(540, 1500, 0.72, "fear", item=True)
    inner = (boathouse(p, dark=0.35, bulb=False, boat=False)
             + f'<g id="{p}bt"><path d="M150,1380 Q540,1330 930,1380 L880,1560 Q540,1600 200,1560z" fill="#5a3a24" stroke="{INK}" stroke-width="10"/></g>'
             + f'<g id="w{hp}">{hh}</g>'
             + f'<path d="M150,1380 Q540,1430 930,1380 L880,1560 Q540,1600 200,1560z" fill="#5a3a24" stroke="{INK}" stroke-width="10"/>'
             + f'<g transform="translate(780,1430) scale(.32)">{radio_svg(p + "r", 0, 0)}</g>'
             + f'<rect id="{p}dk2" width="{W}" height="{H}" fill="#000" opacity="0"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.1), origin="50% 70%", bg="#1d1712")
    at(t0, f"#{p}rdp", opacity=0)
    at(t0, f"#{p}rdr", opacity=1)
    tween(t0 + 0.2, f"#w{hp}", 0.9, ease="power2.inOut", y=240, late=True)     # duckt sich ins Boot
    tl = wt("licht", t0)
    tween(tl, f"#{p}dk2", 0.15, opacity=0.6)
    tv = wt("funkgerät", tl)
    at(tv + 0.3, f"#{p}rdr", opacity=0)
    at(tv + 0.3, f"#{p}rdp", opacity=1)
    TICKS.extend([(t0 + 0.3, "wood"), (tl, "click"), (tv + 0.3, "silence")])


def b_caught():
    """„Dann geht die Lampe in deiner Hand an. Von allein.“ – Kegel nach oben; „Über dir: ein Bildschirm. Und ein Auge.“
    Der Fernsehkopf beugt sich über das Boot, Rauschen füllt das Bild -> Schwarz. Kein Gore."""
    t0 = wt("dann", WIN["follow_lure"][0] + 2.0) - 0.1
    t1 = wt("auge", t0) + 0.9
    beat("caught", t0, t1)
    p = uid("CG")
    hp, hh = hero(540, 2050, 1.45, "fear", item=True)
    sc = 1.9
    inner = (f'<rect width="{W}" height="{H}" fill="#050608"/>'
             f'<g id="{p}cone" opacity="0"><path d="M700,1520 L260,0 L1140,0z" fill="#fff6cc" opacity=".22"/></g>'
             f'<g id="{p}top" opacity="0">' + static_fig(p, 560 + 35 * sc, 700 + 1330 * sc, sc) + '</g>'
             f'<g id="w{hp}">{hh}</g>'
             + noise_rect(f"{p}nz2", 0, 0, W, H, 0, 9, 16) + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.08), origin="50% 40%", bg="#050608")
    K.tremble(hp, t0, t1, 3)
    tl = wt("an", wt("lampe", t0)) - 0.05
    at(tl, f"#{p}cone", opacity=1)
    flash(tl, "#fff6cc", 0.5, 0.2)
    K.startle(hp, tl + 0.05)
    tu = wt("über", tl) - 0.1
    tween(tu, f"#{p}top", 0.4, ease="power2.out", opacity=1)
    static_life(p, tu, t1, seed=61, arms=False, head=False)
    tween(tu, f"#{p}hd", 1.2, ease="sine.inOut", frm={"rotation": 10, "svgOrigin": "0 -1160"}, rotation=-6, late=True)
    K.look(hp, tu, 0)
    ta = wt("auge", tu)
    tween(ta, f"#{p}pu", 0.3, ease="back.out(3)", scale=1.3, svgOrigin="-35 -1329", late=True)
    tween(ta + 0.3, f"#{p}nz2", 0.4, opacity=0.9)
    loop(ta + 0.3, t1, f"#{p}nz2", 0.06, {"y": 0}, {"y": 9}, ease="steps(1)")
    blackout(t1 - 0.2, t1, fade_in=0.1)
    TICKS.extend([(t0 + 0.05, "breath"), (tl, "click"), (tu, "static"), (ta + 0.3, "static"), (ta + 0.3, "boom")])


BUILDERS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_") and callable(v)}
ORDER_A = ["hook", "monster_roulette", "subject_selected", "breakout", "arrival", "item_roulette", "item_selected",
           "item_first_use", "weakness_clue", "decision_lure", "follow_lure", "caught", "ending", "vote"]
ORDER_B = ["hook", "monster_roulette", "subject_selected", "breakout", "arrival", "item_roulette", "item_selected",
           "item_first_use", "weakness_clue", "decision_lure", "see_through_lure", "counter", "ending", "another_subject", "vote"]


# ================================================================= HUD (klein, ab dem Bootshaus) mit Akku-Anzeige
def hud():
    t0, t1 = 23.6, WIN["ending"][0]
    locs = [("BOOTSHAUS", 23.6)]
    locs.append(("UFER → TURM", WIN["see_through_lure"][0]) if PATH == "B" else ("IM BOOT", WIN["follow_lure"][0]))
    spans = "".join(f'<span id="loc{k}">{n}</span>' for k, (n, _) in enumerate(locs))
    html = (f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="b">THE STATIC</span> + <span class="y">TASCHENLAMPE</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div><div class="loc">{spans}</div>'
            f'<div id="bat" class="bat">AKKU <i id="bt0"></i><i id="bt1"></i><i id="bt2"></i></div></div>')
    loop(t0, t1, "#clkc", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")
    for k, (_, ts) in enumerate(locs):
        at(t0, f"#loc{k}", opacity=0)
        at(max(ts, t0), f"#loc{k}", opacity=1)
        if k:
            at(max(ts, t0), f"#loc{k - 1}", opacity=0)
    at(t0, "#bat", opacity=0)
    tween(WIN["item_selected"][1], "#bat", 0.3, frm={"opacity": 0}, opacity=1, late=True)
    for d0, d1 in ((WIN["item_selected"][0] - 0.1, WIN["item_selected"][1]), (DEC_END - 0.5, WIN["decision_lure"][1])):
        tween(d0, "#hud", 0.2, opacity=0); tween(d1, "#hud", 0.3, opacity=1)
    return html


# ================================================================= captions (Sinneinheiten, wortgenau)
CAP_COL = {}
for cls, words in (("r", "chance draußen auge funkgerät stimme jetzt du. hängen platzen laternen"),
                   ("g", "überlebt"),
                   ("bl", "static bildschirm gerät fernseher signal geerdet mast kopf"),
                   ("y", "taschenlampe licht lampe blendet"),
                   ("o", "labor kammer zufall spind turm bootshaus")):
    for w_ in words.split():
        CAP_COL[w_] = cls


def captions(mute):
    words = [w for w in WORDS if not any(a <= w["fs"] < b for a, b in mute)]
    sents, cur = [], []
    for w in words:
        if cur and w["fs"] - cur[-1]["fe"] > 1.2:
            sents.append(cur); cur = []
        cur.append(w)
        if w["text"].endswith((".", "?", "!", ":")):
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
    # zwei Ein-Wort-Sätze zusammen („DU. IM BOOTSHAUS.“ bleibt getrennt, weil eigener Takt)
    html = []
    for gi, g in enumerate(groups):
        start = round(g[0]["fs"] - 0.05, 3)
        nxt = round(groups[gi + 1][0]["fs"] - 0.05, 3) if gi + 1 < len(groups) else TOTAL
        end = min(nxt, round(g[-1]["fe"] + 0.45, 3))
        cid = f"cap_{gi}"
        parts, red = [], 0
        for wi, w in enumerate(g):
            key = w["text"].lower().strip('",?!:\u2026')
            key = key if key in CAP_COL else key.strip(".")
            cls = ""
            if key in CAP_COL and red < 2:
                cls = f' class="{CAP_COL[key]}"'; red += 1
            txt = w["text"].upper().replace(chr(34), "").replace("...", "…")
            parts.append(f'<b id="{cid}w{wi}"{cls}>{txt}</b>')
            tween(max(start, w["fs"] - 0.02), f"#{cid}w{wi}", 0.16, ease="back.out(3)", frm={"scale": 1.16}, late=True, scale=1)
        html.append(f'<div id="{cid}" class="clip cap" data-start="{start}" data-duration="{round(end - start, 3)}" data-track-index="4"><span>{" ".join(parts)}</span></div>')
        tween(start, f"#{cid} span", 0.14, ease="power2.out", frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    return "".join(html)


CSS_EXTRA = """
.cap .g{color:#46ff6e}.cap .bl{color:#8ad8ff}.cap .y{color:#ffe28a}.cap .o{color:#ff8a1e}
#hud .hl .b{color:#8ad8ff}#hud .hl .y{color:#ffe28a}
#hud .loc{position:absolute;top:278px;left:36px;height:46px;min-width:360px;font-weight:900;font-size:24px;letter-spacing:2px;color:#fff;
 background:rgba(10,10,14,.88);border:2px solid #8ad8ff;border-radius:10px}
#hud .loc span{position:absolute;left:14px;top:8px;white-space:nowrap}
#hud .bat{position:absolute;top:338px;left:36px;height:46px;padding:0 14px;display:flex;align-items:center;gap:8px;font-weight:900;font-size:22px;
 letter-spacing:2px;color:#ffe28a;background:rgba(10,10,14,.88);border:2px solid #ffe28a;border-radius:10px}
#hud .bat i{display:block;width:26px;height:22px;background:#5dff9a;border-radius:3px}
"""


# ================================================================= Ton-Plan (Effekte mit Bild)
def sound_plan():
    S = []

    def add(f, t, g=0, a=0, b=None, fx=""):
        S.append((f, a, b, round(t, 3), g, fx))
    add("sfx_sting1.mp3", 0.02, -6)
    add("sfx_sting2.mp3", SEL_STOP, -4)
    add("sfx_sting3.mp3", wt("jetzt", 18.0) - 0.05, -6)
    bo = WIN["breakout"][0]
    tout = wt("aus", bo) - 0.1
    add("sfx_alarm.mp3", tout + 0.35, -3, 0, 2.8, ",afade=t=out:st=2.2:d=0.6")
    add("sfx_shatter.mp3", tout + 1.15, 3)
    ar = WIN["arrival"][0]
    add("sfx_bulb.mp3", ar, -8, 0, 5.0, ",afade=t=in:d=0.3,afade=t=out:st=4.4:d=0.6")
    add("sfx_sting4.mp3", wt("am", 25.0) - 0.2, -3)
    add("sfx_sting2.mp3", WIN["item_roulette"][1], -6)
    add("sfx_sting3.mp3", WIN["item_first_use"][0] + 0.8, -6)
    add("sfx_sting4.mp3", wt("springt", 47.0), -6)
    add("sfx_child.mp3", wt("springt", 47.0) + 0.3, -16, 0, 2.0, ",lowpass=f=2400,aecho=0.8:0.6:60:0.3,afade=t=out:st=1.4:d=0.6")
    add("sfx_sting3.mp3", WIN["decision_lure"][0] - 0.3, -10)
    if PATH == "B":
        s0 = WIN["see_through_lure"][0]
        add("sfx_run.mp3", s0 + 0.3, -2, 0, 4.4, ",afade=t=out:st=3.8:d=0.6")
        add("sfx_shatter.mp3", wt("platzen", s0) - 0.5, -8, 0, 1.2, ",afade=t=out:st=0.8:d=0.4")
        c0 = WIN["counter"][0]
        add("sfx_sting4.mp3", wt("greift", c0) + 0.1, 0)
        add("sfx_sting1.mp3", WIN["ending"][0] + 0.4, -6)
        add("sfx_sting2.mp3", wt("signal", 82.0) - 0.4, -6)
    else:
        add("sfx_sting3.mp3", WIN["caught"][0] + 0.6, -6)
        add("sfx_sting4.mp3", wt("auge", WIN["caught"][0]) + 0.3, 3)
        add("sfx_sting3.mp3", WIN["ending"][0] + 0.1, -4)
    return S


def music_plan():
    """dunkel am Anfang, steigt in der Auswahl, Schlag beim Stopp, stark beim Ausbruch, leise im Bootshaus,
    fast weg bei Plan und Funkgerät, stark auf der Flucht. Unter der Stimme immer leiser (mix.py)."""
    ar = WIN["arrival"][0]
    d0, d1 = WIN["decision_lure"]
    e0 = WIN["ending"][0]
    m = [(0, HALL_T0, 0.9, 1.0), (HALL_T0, SEL0, 0.9, 1.1), (SEL0, SEL_STOP, 1.1, 1.9), (SEL_STOP, 19.9, 1.4, 1.1), (19.9, ar, 1.7, 1.7),
         (ar, ar + 2.0, 0.4, 0.2), (ar + 2.0, 30.9, 0.8, 1.0), (30.9, 46.5, 0.7, 0.9), (46.5, 50.6, 1.0, 1.1),
         (50.6, WIN["lure"][0], 0.35, 0.35), (WIN["lure"][0], d0, 0.3, 0.3), (d0, d1, 0.4, 0.3), (d1, e0, 1.2, 1.4), (e0, TOTAL, 1.2, 1.5)]
    return [(round(a, 3), round(b, 3), la, lb) for a, b, la, lb in m if b > a]


def beds():
    ar = WIN["arrival"][0]
    return {"lab": [(0, ar)], "station": [], "forest": [(ar, WIN["ending"][0])]}


def main():
    order = ORDER_B if PATH == "B" else ORDER_A
    for bid in order:
        BUILDERS[bid]()
    plan_ids = {b["id"] for b in BEATS}
    missing = sorted(i for i in plan_ids if i not in WIN)
    if missing:
        raise SystemExit(f"Beats ohne Szene: {missing}")
    K.finish_blinks()
    mute = [WIN["ending"], WIN["vote"], (DEC_END - 0.4, WIN["decision_lure"][1]), (29.0, 30.9)]
    extra = hud() + K.film_grain(HERE, TOTAL) + captions(mute)
    html = K.page(TOTAL, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted(TICKS), open(HERE / "assets" / "ticks.json", "w"))
    plan = dict(state=json.loads(STATE_FILE.read_text()), ending=ENDING, reason=REASON, total=TOTAL,
                beats=[dict(b, t=WIN.get(b["id"])) for b in BEATS], vote_before=ST.VOTES[3],
                vo=dict(e04=VO), sfx=sound_plan(), beds=beds(), music=music_plan(), draw=DRAW,
                reel=dict(monster=[GD.ORDER[i] for i in HALL["seq"]], item=DR.reel("item", DRAW, loops=1),
                          system="greatdome.py (Großkuppel-Halle) + Spind 005 (draw.reel)"),
                past_clue=PAST, past_clue_shown="angepasst: nicht das Ortungsgerät, sondern der Bildschirm des Static zeigt "
                                                "ein Signal 005 genau dort, wo der Held steht; an seiner Jacke blinkt etwas rot",
                memory=dict(card=MEM_CARD, trait=TRAIT["trait_tag"], trait_show=TRAIT["trait_show"],
                            unlocked=[f for f in MM.KEYS if f in MEM_AFTER.known(MON) - MEM_BEFORE.known(MON)],
                            locked=MEM_LOCKED, survival_lost=bool(MEM_AFTER.data["monsters"][MON].get("lost"))))
    json.dump(plan, open(HERE / "assets" / "plan.json", "w"), ensure_ascii=False, indent=1)
    print("path", PATH, "ending", ENDING, "scenes", len(K.scenes), "tweens", len(K.tl), "bytes", len(html), "total", TOTAL)


if __name__ == "__main__":
    main()
    if "--mix" in sys.argv:
        import mix
        mix.run()
