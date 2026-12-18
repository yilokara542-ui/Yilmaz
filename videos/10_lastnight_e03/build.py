#!/usr/bin/env python3
"""THE LAST NIGHT – 03:17 AM · Folge 3: DIE SPUR  (gebaut nach DREHBUCH.md, MASTER FEEDBACK 18.12.2026)

Gezogen (draw.py, secrets.SystemRandom, save/draws.json): THE BRANCH HOUNDS (008) + UV-LAMPE (ITM-018).
Startort: in der Tankstelle (story.VOTES[2] = A; Kommentar-Ergebnis lag nicht vor -> per Zufall, ehrlich markiert).

Das Bild folgt dem Skript (DREHBUCH.md), nicht umgekehrt. Die Beat-IDs aus story.plan_episode() werden auf die
Drehbuch-Szenen abgebildet (WIN); Abweichung: der Gegenstand wird IN der Geschichte gezogen (Notfallkiste in der
Tankstelle), nicht vor dem Ausbruch – Vorgabe des Feedbacks („Items in die Story integrieren“).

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
_o = K._o
VIO, VIO_L = C.UV_VIO, C.UV_VIO_L
WARN = SL.WARN

# ----------------------------------------------------------------- episode state (fixed, never asked again)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STATE_FILE = HERE / (ARGS[0] if ARGS else "episode.json")
STATE = ST.EpisodeState.load(STATE_FILE)
BEATS = ST.plan_episode(STATE)
ENDING, REASON = ST.resolve_ending(STATE)
MON, ITEM = STATE.monster, STATE.item
if (STATE.episode, MON, ITEM) != (3, "hounds", "uv_lamp"):
    raise SystemExit(f"Dieser Build gehört zu Folge 3 (hounds + uv_lamp), nicht zu {STATE.episode}: {MON} + {ITEM}.")
DRAW = DR.check_state(STATE)                      # episode.json MUSS zur gespeicherten Ziehung passen
M, DI = D.MONSTERS[MON], D.ITEMS[ITEM]
PATH = STATE.decisions[ST.lure_id(3)]            # B = See (überlebt), A = Waschanlage (Köder)
MEM_BEFORE = MM.Memory.load().before(STATE.episode)
MEM_AFTER = MM.apply_episode(MEM_BEFORE, STATE, ENDING)
MEM_CARD = MM.card(MON, MEM_BEFORE, STATE.episode)
MEM_NEW, MEM_LOCKED = MM.update_lines(MON, MEM_BEFORE, MEM_AFTER)
TRAIT = MM.TRAITS[MON]
PAST = U.HERO["past_clues"][3]

# ----------------------------------------------------------------- voice placement
# assets/vo_e03f.mp3 = EINE Aufnahme (vo_e03.mp3, 1 Generierung) mit atempo 1.07 gestrafft; Wortzeiten words_e03f.json.
RAW = json.load(open(HERE / "assets" / "words_e03f.json"))["words"]


def tw(text, after=0.0):
    """Take-Zeit (gestrafft) des ersten Worts `text` ab `after`"""
    for w in RAW:
        if w["start"] >= after - 1e-6 and w["text"].lower().strip('".,?!:') == text.lower():
            return w["start"]
    raise KeyError(text)


def tend(text, after=0.0):
    for w in RAW:
        if w["start"] >= after - 1e-6 and w["text"].lower().strip('".,?!:') == text.lower():
            return w["end"]
    raise KeyError(text)


# (erstes Wort des Blocks, Take-Suchstart, letztes Wort, Filmstart)
_COMMON = [("drei", 0, "dich", 0.45),            # Hook + Regel
           ("kammer", 10.8, "längst", 17.5),     # Enthüllung + Grund
           ("und", 21.5, "draußen", 34.0),       # Ausbruch
           ("du", 23.9, "wald", 36.3),           # Tankstelle
           ("dann", 27.5, "überall", 40.9),      # Geräusch, Tür, keine Chance
           ("hinter", 39.3, "zufall", 53.0),     # Notfallkiste
           ("eine", 45.7, "ein", 62.4),          # UV-Lampe + Grenze + einschalten
           ("auf", 53.0, "füßen", 70.0),         # Spuren-Regel
           ("an", 62.9, "spur", 81.4),           # Hinweis
           ("zwei", 67.0, "du", 85.9)]           # Entscheidung (… Was tust du?)
_B = [("du", 80.2, "überlebt", 101.8), ("aber", 91.3, "b", 115.2)]
_A = [("du", 102.0, "dir", 101.8), ("du", 110.8, "kommentare", 111.6)]


def _segs(blocks):
    out = []
    for first, after, last, f in blocks:
        a = tw(first, after)
        b = tend(last, a)
        out.append((round(a - 0.02, 3), round(b + 0.06, 3), f))
    # kein Block darf in den Take des nächsten hineinlaufen (sonst doppeltes Wort/Silbe)
    starts = sorted(a for a, _, _ in out)
    return [(a, min([b] + [x for x in starts if a < x < b]), f) for a, b, f in out]


VO = _segs(_COMMON + (_B if PATH == "B" else _A))
DEC_END = 98.7                                   # Entscheidung: Countdown danach
TOTAL = 128.0 if PATH == "B" else 119.6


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
        if w["fs"] >= after - 1e-6 and w["text"].lower().strip('".,?!:') == text.lower():
            return w["fs"]
    raise KeyError(text)


K.DEFS = K.DEFS.replace("</defs>", Fo.DEFS + "</defs>") if "fsky" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", SL.DEFS + "</defs>") if "cg_violett" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", (
    f'<radialGradient id="uvg"><stop offset="0" stop-color="{VIO_L}" stop-opacity=".75"/><stop offset=".45" stop-color="{VIO}" stop-opacity=".35"/>'
    f'<stop offset="1" stop-color="{VIO}" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="neon"><stop offset="0" stop-color="#eaf6ff" stop-opacity=".55"/><stop offset="1" stop-color="#eaf6ff" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14345a"/><stop offset="1" stop-color="#030a16"/></linearGradient>'
    '<linearGradient id="nightout" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#08101f"/><stop offset="1" stop-color="#16233a"/></linearGradient>'
    '</defs>'), 1) if 'id="uvg"' not in K.DEFS else K.DEFS

WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


def hero(x, y, s, expr="neutral", item=True, back=False):
    return K.hero_at(x, y, s, expr, item="uv_lamp" if item else None, back=back)


def big_text(gid, lines, y0=240, fs=84, gap=None, col=RED):
    gap = gap or int(fs * 1.12)
    o = [f'<g id="{gid}" font-family="Montserrat" font-weight="900" text-anchor="middle">']
    for k, (txt, red) in enumerate(lines):
        body = txt.replace(red, f'<tspan fill="{col}">{red}</tspan>') if red else txt
        o.append(f'<text id="{gid}{k}" x="540" y="{y0 + k*gap}" font-size="{fs}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">{body}</text>')
    return "".join(o) + "</g>"


def pop(sel, t, origin="540 300", s0=1.7):
    tween(t, sel, 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": s0, "svgOrigin": origin}, opacity=1, scale=1)


def paw(x, y, s=1.0, rot=0, pid=None, col=VIO_L, glow=True):
    """leuchtender Pfotenabdruck (Asthund: Ballen + drei Zehen, kantig wie Holz)"""
    idp = f' id="{pid}"' if pid else ""
    g = f'<circle cx="0" cy="0" r="46" fill="url(#uvg)"/>' if glow else ""
    return (f'<g{idp} transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({s:.3f})">{g}'
            f'<path d="M-16,6 L0,-6 L16,6 L12,22 L-12,22z" fill="{col}"/>'
            + "".join(f'<path d="M{dx},{-14} l-5,-16 l10,0z" fill="{col}"/>' for dx in (-14, 0, 14)) + '</g>')


def neon_tube(x0, y0, x1, y1, w, tid=None):
    idp = f' id="{tid}"' if tid else ""
    return (f'<g{idp}><path d="M{x0},{y0} L{x1},{y1}" stroke="#eaf6ff" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x0},{y0} L{x1},{y1}" stroke="#eaf6ff" stroke-width="{w * 5}" stroke-linecap="round" opacity=".12"/></g>')


# ================================================================= LABOR: Hook, Halle, Auswahl
T_FLIP = 0.32
HALL_T0 = 1.25
PAN0, PAN1 = 1.6, 10.6
SEL0, SEL_STOP = 11.2, 17.1
RV1 = 20.0                       # Ende der Hallen-Szene (Enthüllung in der Halle)


def b_hook():
    beat("hook", 0.0, HALL_T0)
    GD.hook(0.0, HALL_T0, T_FLIP)


HALL = {}


def b_monster_roulette():
    beat("monster_roulette", HALL_T0, SEL_STOP)
    h = GD.hall(HALL_T0, RV1, PAN0, PAN1, SEL0, SEL_STOP, DRAW, n_pan=9)
    HALL.update(h)
    # „Dich.“: Alarmpuls über die Halle, alle Kuppel-Lichter zucken
    td = wt("dich")
    tween(td - 0.05, f"#{h['p']}red", 0.5, ease="power2.out", frm={"opacity": 0.45}, opacity=0)
    TICKS.append((td - 0.05, "boom"))
    # Zähler unten: KAMMER 0xx springt mit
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
    """Kammer 008 im Licht: Push-in, Name groß, kurze Akte (Besonderheit ???); dann Nahaufnahme der Schnauze und
    der Grund der Wahl: der Fetzen deiner Jacke in ihrer Kammer."""
    beat("subject_selected", SEL_STOP, 28.4)
    h = HALL
    tween(SEL_STOP + 0.2, f"#{h['sid']}c", RV1 - SEL_STOP - 0.2, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 62%"}, scale=1.2)
    tn = wt("asthunde") - 0.1
    o = (f'<g id="nm" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text x="540" y="196" font-size="30" letter-spacing="8" fill="#8a90a0">KAMMER {M["id"]}</text>'
         f'<text x="540" y="282" font-size="82" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">THE BRANCH <tspan fill="{RED}">HOUNDS</tspan></text>'
         f'<text x="540" y="336" font-size="28" letter-spacing="3" fill="#e8ebf2">RUDEL · JAGT NACH GERUCH · BESONDERHEIT <tspan fill="{SL.PALETTE["violett"]}">???</tspan></text></g>')
    overlay(tn, RV1, svg(o), z=5)
    tween(tn, "#nm", 0.25, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 260"}, opacity=1, scale=1)
    TICKS.append((tn, "stamp"))
    # --- Nahaufnahme: keine Augen, Moos, Schnüffeln
    t0, t1 = RV1, wt("in", RV1) - 0.05
    p = uid("HC")
    inner = (f'<rect width="{W}" height="{H}" fill="#06070a"/><circle cx="560" cy="860" r="760" fill="url(#cg_orange)" opacity=".22"/>'
             f'<g transform="translate(-420,2190) scale(3.1)" style="filter:drop-shadow(0 0 6px #ffb060)">{C.hound(p, leader=True)}</g>'
             f'<path d="M-40,1900 Q200,700 1100,40" fill="none" stroke="#cfe9ff" stroke-opacity=".16" stroke-width="44"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.08), origin="70% 45%", bg="#06070a")
    GD.hound_life(p, t0, t1, "sniff", seed=4)
    TICKS.extend([(t0 + 0.1, "breath"), (t0 + 1.2, "breath")])
    # --- Grund der Wahl: der Fetzen deiner Jacke, das Rudel schnüffelt daran
    t0, t1 = t1, 28.4
    p = uid("HK")
    inner = (f'<rect width="{W}" height="{H}" fill="#06070a"/><rect width="{W}" height="{H}" fill="url(#cl_orange)" opacity=".35"/>'
             f'<path d="M0,1500 H1080 V1920 H0z" fill="#120d08"/>'
             f'<g id="{p}cl">{GD.cloth_svg(560, 560, 1.5)}</g>'
             f'<g transform="translate(600,1520)" style="filter:drop-shadow(0 0 4px #ffb060) drop-shadow(0 0 16px #ff8a1e99)">{GD.pack_svg(p, 0.82)}</g>'
             f'<path d="M-20,1920 V600 A560,560 0 0 1 1100,600 V1920" fill="none" stroke="#cfe9ff" stroke-opacity=".35" stroke-width="16"/>' + VIGN)
    sid2 = scene(t0, t1, inner, cam=(1.04, 1.12), origin="50% 45%", bg="#06070a")
    loop(t0, t1, f"#{p}cl", 1.8, {"rotation": -5, "svgOrigin": "560 260"}, {"rotation": 5})
    for s_, sd in (("a", 1), ("b", 2), ("c", 3)):
        GD.hound_life(p + s_, t0, t1 - 1.1, "sniff", seed=sd)
    tu = wt("längst") + 0.35                      # sie bemerken die Wahl: Köpfe schnellen hoch, Richtung Kamera
    for k, s_ in enumerate("abc"):
        GD.heads_up(p + s_, tu + k * 0.05)
    tween(tu, f"#{sid2}c", 0.25, ease="power3.out", scale=1.2, late=True)
    TICKS.extend([(t0 + 0.2, "breath"), (tu, "boom")])


def b_breakout():
    """EINE durchgehende Einstellung: Licht fällt aus -> Rotlicht + Warnung -> der Anführer rammt das Glas (3x),
    Risse -> das Glas bricht -> die drei springen nacheinander heraus und laufen sichtbar nach rechts aus dem Bild."""
    t0, t1 = 28.4, 36.3
    beat("breakout", t0, t1)
    p = uid("BO")
    cx, base, dw, dh = 470, 1400, 820, 1060
    shape = K.dome_shape(cx, base, dw, dh)
    shards, _ = K.shards(p, cx + 160, base - 320, n=26, seed=9)
    cracks = [f"M{cx + 300},{base - 380} l-60,-90 l30,-70 l-50,-80", f"M{cx + 300},{base - 380} l80,-40 l40,-110",
              f"M{cx + 300},{base - 380} l-110,40 l-60,110 l-80,30", f"M{cx + 300},{base - 380} l30,120 l-40,140",
              f"M{cx + 300},{base - 380} l-150,-160 l-90,-40"]
    inner = [f'<rect width="{W + 900}" height="{H}" fill="#08090e"/>',
             f'<rect x="0" y="{base + 70}" width="{W + 900}" height="{H - base}" fill="#06070b"/>',
             f'<g id="{p}lit"><path d="{shape}" fill="url(#cl_orange)" opacity=".5"/></g>',
             f'<rect id="{p}rl" width="{W + 900}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:screen"/>',
             f'<g id="{p}pk" transform="translate({cx},{base - 6})" style="filter:drop-shadow(0 0 4px #ffb060)">{GD.pack_svg(p, 0.62)}</g>',
             f'<g id="{p}gl"><path d="{shape}" fill="#cfe9ff" fill-opacity=".06" stroke="#cfe9ff" stroke-opacity=".6" stroke-width="10"/>'
             f'<path d="M{cx - dw/2 + 60},{base - 60} V{base - dh + dw/2}" stroke="#fff" stroke-opacity=".22" stroke-width="16" stroke-linecap="round"/>'
             + "".join(f'<path id="{p}k{k}" d="{d}" stroke="#fff" stroke-width="6" fill="none" stroke-dasharray="400" stroke-dashoffset="400"/>' for k, d in enumerate(cracks))
             + '</g>', shards,
             f'<rect x="{cx - 470}" y="{base}" width="940" height="110" rx="12" fill="#1a1d26" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="{cx - 470}" y="{base + 16}" width="940" height="14" fill="{SL.PALETTE["orange"]}"/>'
             f'<text x="{cx}" y="{base + 88}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="#e8ebf2">008</text>',
             K.beacon(120, 520, 26), K.beacon(980, 520, 26),
             f'<g id="{p}wn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="110" y="190" width="860" height="140" rx="12" fill="#1a0a02" stroke="{WARN}" stroke-width="8"/>'
             f'<text x="540" y="246" font-size="30" letter-spacing="5" fill="{WARN}">SICHERHEITSSYSTEM</text>'
             f'<text x="540" y="304" font-size="50" fill="#fff">EINDÄMMUNG 008: <tspan fill="{RED}">FEHLER</tspan></text></g>',
             f'<rect id="{p}bk" width="{W + 900}" height="{H}" fill="#000" opacity="0"/>']
    sid = scene(t0, t1, "".join(inner) + VIGN, cam=None, bg="#08090e")
    cam = f"#{sid}c"
    for s_, sd in (("a", 5), ("b", 6), ("c", 7)):
        GD.hound_life(p + s_, t0, t0 + 1.4, "idle", seed=sd)
    # Strom fällt aus
    at(t0 + 0.15, f"#{p}bk", opacity=0.92)
    at(t0 + 0.45, f"#{p}bk", opacity=0)
    at(t0 + 0.45, f"#{p}lit", opacity=0.25)
    tween(t0 + 0.5, f"#{p}wn", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 260"}, opacity=1, scale=1)
    loop(t0 + 0.5, t1, f"#{p}rl", 0.55, {"opacity": 0.0}, {"opacity": 0.32})
    loop(t0 + 0.5, t1, f"#{sid} .bcn", 0.55, {"opacity": 0.2}, {"opacity": 1})
    TICKS.extend([(t0 + 0.15, "click"), (t0 + 0.5, "alarm")])
    # der Anführer rammt das Glas
    rams = [t0 + 1.4, t0 + 2.2, t0 + 2.9]
    for k, tr in enumerate(rams):
        tween(tr - 0.25, f"#{p}a", 0.25, ease="power3.in", x=150)
        tween(tr, f"#{p}a", 0.3, ease="power2.out", x=0)
        shake(cam, tr, 14 + 4 * k, 5)
        for j in range(k * 2, min(5, k * 2 + 2)):
            tween(tr, f"#{p}k{j}", 0.18, ease="power2.out", attr={"stroke-dashoffset": 0})
        TICKS.append((tr, "boom"))
    for s_ in "bc":
        GD.heads_up(p + s_, rams[0], -14)
    tsh = t0 + 3.6
    at(tsh, f"#{p}gl", opacity=0)
    at(tsh, f"#{p}sh", opacity=1)
    for k in range(26):
        rng = random.Random(k)
        tween(tsh, f"#{p}s{k}", 0.9, ease="power2.out", x=rng.uniform(-200, 520), y=rng.uniform(-260, 520), rotation=rng.uniform(-200, 200), opacity=0)
    flash(tsh, "#fff", 0.7, 0.2)
    shake(cam, tsh, 24, 8)
    TICKS.append((tsh, "shatter"))
    # sie springen heraus (nacheinander) und laufen nach rechts aus dem Bild; die Kamera folgt
    for k, s_ in enumerate("acb"):
        tj = tsh + 0.15 + k * 0.32
        GD.hound_life(p + s_, tj, t1, "gallop", seed=k)
        tween(tj, f"#{p}{s_}", 0.35, ease="power2.out", y=-120, late=True)
        tween(tj + 0.35, f"#{p}{s_}", 0.3, ease="power2.in", y=40, late=True)
        tween(tj, f"#{p}{s_}", t1 - tj, ease="power1.in", x=2600 if s_ != "c" else -2600, late=True)
    tween(tsh + 0.3, cam, 2.4, ease="sine.inOut", frm={"x": 0, "scale": 1.0}, x=-200, scale=1.4)  # Schwenk ohne schwarzen Rand
    TICKS.extend([(tsh + 0.6, "thud"), (tsh + 0.9, "thud")])


# ================================================================= TANKSTELLE (innen, Zentralperspektive)
VP = (540, 800)


def shop(p, outside="", dark=0.0, door_open=False, front=""):
    """großer Tankstellen-Innenraum: Fluchtpunkt hinten Mitte; am anderen Ende die Glasfront mit Tür ({p}out = draußen)"""
    bx0, bx1, by0, by1 = 300, 780, 560, 990            # Rückwand (fern)
    o = [f'<rect width="{W}" height="{H}" fill="#1a1e28"/>',
         f'<path d="M0,0 L{bx0},{by0} L{bx1},{by0} L{W},0z" fill="#11141c"/>',                    # Decke
         f'<path d="M0,0 L{bx0},{by0} L{bx0},{by1} L0,{H}z" fill="#232836"/>',                    # linke Wand
         f'<path d="M{W},0 L{bx1},{by0} L{bx1},{by1} L{W},{H}z" fill="#1f2430"/>',               # rechte Wand
         f'<path d="M0,{H} L{bx0},{by1} L{bx1},{by1} L{W},{H}z" fill="#c9ced8"/>']                # Boden
    for k in range(1, 12):                                                                     # Fliesen
        y = by1 + (H - by1) * (k / 12) ** 1.8
        xl = bx0 * (1 - (y - by1) / (H - by1))
        o.append(f'<path d="M{xl:.0f},{y:.0f} H{W - xl:.0f}" stroke="#a9afbb" stroke-width="{1 + k // 3}"/>')
    for k in range(-6, 7):
        o.append(f'<path d="M{540 + k * 40},{by1} L{540 + k * 260},{H}" stroke="#a9afbb" stroke-width="2"/>')
    # Rückwand = Glasfront, draußen Nacht; Tür in der Mitte
    o.append(f'<rect x="{bx0}" y="{by0}" width="{bx1 - bx0}" height="{by1 - by0}" fill="#2a2f3c"/>')
    o.append(f'<rect x="{bx0 + 16}" y="{by0 + 60}" width="{bx1 - bx0 - 32}" height="{by1 - by0 - 60}" fill="url(#nightout)"/>')
    o.append(f'<g id="{p}out">{outside}</g>')
    o.append(f'<rect x="{bx0 + 16}" y="{by0 + 60}" width="{bx1 - bx0 - 32}" height="{by1 - by0 - 60}" fill="#9fc3ff" opacity=".07"/>')
    for x in (bx0 + 130, bx1 - 130):
        o.append(f'<rect x="{x - 5}" y="{by0 + 60}" width="10" height="{by1 - by0 - 60}" fill="#2a2f3c"/>')
    o.append(f'<rect id="{p}dr" x="{470}" y="{by0 + 110}" width="140" height="{by1 - by0 - 110}" fill="none" stroke="#5a6070" stroke-width="8"/>'
             f'<rect x="590" y="{by0 + 260}" width="8" height="60" fill="#9aa0b0"/>'
             f'<text x="540" y="{by0 + 40}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="28" fill="{RED}">24 H · OFFEN</text>')
    # Regale links (in Perspektive) mit Waren
    for k, (n0, n1) in enumerate(((0.0, 0.42), (0.5, 0.86))):
        def L(t, y0, y1):
            x = 0 + (bx0 - 0) * t
            return x, y0 + (by0 + 140 - y0) * t, y1 + (by1 - y1) * t
        xa, ta, ba = L(n0, 640, 1640)
        xb, tb, bb = L(n1, 640, 1640)
        o.append(f'<path d="M{xa:.0f},{ta:.0f} L{xb:.0f},{tb:.0f} L{xb:.0f},{bb:.0f} L{xa:.0f},{ba:.0f}z" fill="#3a4152" stroke="{INK}" stroke-width="5"/>')
        for j in range(1, 5):
            f_ = j / 5
            o.append(f'<path d="M{xa:.0f},{ta + (ba - ta) * f_:.0f} L{xb:.0f},{tb + (bb - tb) * f_:.0f}" stroke="#1a1e28" stroke-width="6"/>')
            cols = ("#e8be55", "#ff5a4a", "#4fd8ff", "#7fd860", "#f2f2f2")
            for m in range(6):
                u = m / 6 + 0.04
                x = xa + (xb - xa) * u
                yt = ta + (ba - ta) * f_ + (tb + (bb - tb) * f_ - (ta + (ba - ta) * f_)) * u
                hh = (ba - ta) / 5 * 0.55
                o.append(f'<rect x="{x:.0f}" y="{yt - hh:.0f}" width="{(xb - xa) / 9:.0f}" height="{hh:.0f}" fill="{cols[(m + j + k) % 5]}" opacity=".85"/>')
    # Kühlschränke rechts (leuchten)
    for k, (n0, n1) in enumerate(((0.12, 0.45), (0.5, 0.78))):
        xa, xb = W - (W - bx1) * n0, W - (W - bx1) * n1
        ta, tb = 380 + (by0 + 100 - 380) * n0, 380 + (by0 + 100 - 380) * n1
        ba, bb = 1600 + (by1 - 1600) * n0, 1600 + (by1 - 1600) * n1
        o.append(f'<path d="M{xa:.0f},{ta:.0f} L{xb:.0f},{tb:.0f} L{xb:.0f},{bb:.0f} L{xa:.0f},{ba:.0f}z" fill="#bfe6ff" opacity=".55" stroke="{INK}" stroke-width="6"/>')
        o.append(f'<path d="M{(xa + xb) / 2:.0f},{(ta + tb) / 2:.0f} V{(ba + bb) / 2:.0f}" stroke="{INK}" stroke-width="5"/>')
    # Neonröhren an der Decke (eine flackert)
    for k, (yy, w_) in enumerate(((90, 18), (300, 12), (450, 8))):
        f_ = yy / by0
        x0 = 540 - (1 - f_) * 300 - 80
        o.append(neon_tube(x0, yy, 1080 - x0, yy, w_, tid=f"{p}n{k}"))
    o.append(f'<circle cx="540" cy="300" r="700" fill="url(#neon)" opacity=".35"/>')
    if dark:
        o.append(f'<rect id="{p}dk" width="{W}" height="{H}" fill="#000" opacity="{dark}"/>')
    o.append(front)
    return "".join(o)


def outside_pack(p, s=0.29, y=990):
    """die drei Asthunde draußen vor der Glasfront (ferne Größe: Tür = 2,1 m -> Hund bis Brusthöhe ~1,1 m)"""
    return (f'<g transform="translate(410,{y}) scale({s})"><g transform="scale(.9)">{C.hound(p + "b", shade=1)}</g></g>'
            f'<g transform="translate(560,{y + 4}) scale({s})">{C.hound(p + "a", leader=True)}</g>'
            f'<g transform="translate(700,{y}) scale(-{s * 0.9},{s * 0.9})">{C.hound(p + "c", shade=2)}</g>')


def b_arrival():
    """Tankstelle: Held allein im großen Raum -> Ast knackt -> Kamera dreht langsam zur Glastür am anderen Ende ->
    alle drei Hunde VOLL sichtbar hinter dem Glas (ferne, logische Größe) -> Gegenschuss: Angst."""
    t0 = 36.3
    t_door = wt("am", 44.0) - 0.15
    t_rev = wt("du", 47.5) - 0.1                     # „Du hast keine Chance.“ -> Gegenschuss Gesicht
    t_glass = wt("sie", 50.0) - 0.1                  # „Sie riechen dich überall.“ -> Schnauzen am Glas
    t1 = 53.0
    beat("arrival", t0, t1)
    p = uid("SH")
    hp, hh = hero(540, 1560, 0.62, "neutral", item=False)
    outside = f'<g id="{p}pk" opacity="0">{outside_pack(p, 0.29, 975)}</g>'
    inner = shop(p, outside) + f'<g id="w{hp}">{hh}</g>' + VIGN
    sid = scene(t0, t_rev, inner, cam=None, bg="#1a1e28")
    cam = f"#{sid}c"
    # Totale, ganz langsam; dann Kamera zieht an ihm vorbei zur Tür (Push-in auf den Fluchtpunkt)
    tween(t0, cam, t_door - t0, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 50%"}, scale=1.06)
    flicker(f"#{p}n1", t0 + 0.8, [(0, 0.3), (0.1, 1), (0.2, 0.2), (0.3, 1), (1.8, 0.4), (1.9, 1)])
    K.look_around(hp, t0 + 0.4, t0 + 3.0)
    tk = wt("dann", 39.0) - 0.55                      # Ast knackt (vor „Dann hörst du es“)
    K.startle(hp, tk + 0.05)
    K.expr(hp, tk + 0.8, "suspicious")
    at(t_door - 0.6, f"#{p}pk", opacity=1)
    for s_, sd in (("a", 11), ("b", 12), ("c", 13)):
        GD.hound_life(p + s_, t_door - 0.6, t_rev, "sniff", seed=sd)
    tween(t_door, cam, t_rev - t_door - 0.2, ease="power2.inOut", frm={"transformOrigin": "50% 41%"}, scale=2.25, late=True)
    tween(t_door, f"#w{hp}", 1.2, ease="sine.inOut", x=-260)        # Held bleibt vorn links im Bild (Größenbezug)
    TICKS.extend([(tk, "crack"), (t_door + 0.4, "breath")])
    # Gegenschuss: der Held, nah, Angst
    p2 = uid("SR")
    hp2, hh2 = hero(540, 2150, 1.75, "fear", item=False)
    inner2 = (shop(p2, "", dark=0.35) + f'<g style="filter:blur(6px)"><rect width="{W}" height="{H}" fill="#1a1e28" opacity=".55"/></g>'
              + f'<g id="w{hp2}">{hh2}</g>' + VIGN)
    sid2 = scene(t_rev, t_glass, inner2, cam=(1.0, 1.05), origin="50% 40%", bg="#1a1e28")
    K.tremble(hp2, t_rev + 0.2, t_glass, 3)
    K.back_away(hp2, t_rev + 0.6, t_glass - 0.2, -60)
    # Schnauzen am Glas: der Anführer drückt die Schnauze gegen die Tür, Glas beschlägt
    p3 = uid("SG")
    inner3 = (f'<rect width="{W}" height="{H}" fill="url(#nightout)"/>'
              f'<g transform="translate(-120,1250) scale(-1.4,1.4)">{C.hound(p3 + "b", shade=1)}</g>'
              f'<g transform="translate(1260,1290) scale(1.3)">{C.hound(p3 + "c", shade=2)}</g>'
              f'<g id="{p3}ld" transform="translate(-170,1500) scale(1.9)">{C.hound(p3 + "a", leader=True)}</g>'
              f'<ellipse id="{p3}fg" cx="700" cy="640" rx="170" ry="110" fill="#dfe8f2" opacity="0"/>'
              f'<rect x="0" y="0" width="{W}" height="{H}" fill="#9fc3ff" opacity=".10"/>'
              f'<rect x="30" y="0" width="34" height="{H}" fill="#2a2f3c"/><rect x="1016" y="0" width="34" height="{H}" fill="#2a2f3c"/>'
              f'<text x="540" y="300" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="{RED}" opacity=".5" transform="scale(-1,1) translate(-1080,0)">24 H · OFFEN</text>'
              + VIGN)
    sid3 = scene(t_glass, t1, inner3, cam=(1.0, 1.08), origin="60% 40%", bg="#08101f")
    for s_, sd in (("a", 21), ("b", 22), ("c", 23)):
        GD.hound_life(p3 + s_, t_glass, t1, "sniff", seed=sd)
    loop(t_glass, t1, f"#{p3}fg", 0.9, {"opacity": 0.05}, {"opacity": 0.3})
    TICKS.extend([(t_glass + 0.1, "breath"), (t_glass + 1.0, "breath")])


# ================================================================= Notfallkiste + Gegenstand (Zufall in der Geschichte)
def crate_svg(x, y, s=1.0, p="cr", open_=False):
    lid = (f'<g id="{p}lid"><rect x="-200" y="-150" width="400" height="44" rx="6" fill="#5a606e" stroke="{INK}" stroke-width="7"/>'
           f'<rect x="-30" y="-140" width="60" height="22" rx="4" fill="#2a2d38"/></g>')
    haz = "".join(f'<path d="M{-200 + k * 40},40 l40,0 l-40,40 l-40,0z" fill="#ffd23a"/>' for k in range(11))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-200" y="-110" width="400" height="230" rx="8" fill="#7a808e" stroke="{INK}" stroke-width="8"/>'
            f'<clipPath id="{p}hc"><rect x="-200" y="40" width="400" height="40"/></clipPath><rect x="-200" y="40" width="400" height="40" fill="#16171d"/>'
            f'<g clip-path="url(#{p}hc)">{haz}</g>'
            f'<g id="{p}logo"><circle cx="0" cy="-36" r="52" fill="#16171d" stroke="#e8ebf2" stroke-width="5"/>'
            f'<path d="M-30,-14 V-40 A30,30 0 0 1 30,-40 V-14z" fill="none" stroke="{RED}" stroke-width="6"/>'
            f'<path d="M-40,-12 H40" stroke="#e8ebf2" stroke-width="5"/>'
            f'<text x="0" y="12" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="15" fill="#e8ebf2">03:17</text></g>'
            + lid + '</g>')


def b_item_roulette():
    """hinter der Kasse: die Notfallkiste mit dem Zeichen des Labors; Deckel auf -> Trommel mit allen Gegenständen
    der Datenbank dreht sich hinter einem Sichtfenster, wird langsamer, rastet ein (Ergebnis = gespeicherte Ziehung)."""
    t0 = 53.0
    t_open = wt("was", 55.0)
    t_spin = wt("zufall", 57.0) + 0.6
    t_stop = 62.2
    beat("item_roulette", t0, t_stop)
    p = uid("CR")
    hp, hh = hero(250, 1640, 0.95, "focused", item=False)
    counter = (f'<rect x="-40" y="380" width="1160" height="560" fill="#2a2f3c" stroke="{INK}" stroke-width="8"/>'
               f'<rect x="-40" y="380" width="1160" height="40" fill="#3a4152"/>'
               f'<rect x="700" y="260" width="260" height="130" rx="10" fill="#16171d" stroke="{INK}" stroke-width="6"/>'
               f'<rect x="730" y="285" width="200" height="60" fill="#0b2a18"/><text x="830" y="328" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="{GREEN}">0,00</text>')
    inner = (f'<rect width="{W}" height="{H}" fill="#1a1e28"/><circle cx="540" cy="300" r="900" fill="url(#neon)" opacity=".25"/>' + counter
             + f'<rect x="0" y="940" width="{W}" height="980" fill="#8d939f"/>'
             + "".join(f'<path d="M0,{940 + k * 120} H{W}" stroke="#7a808c" stroke-width="3"/>' for k in range(1, 9))
             + f'<rect x="0" y="940" width="{W}" height="980" fill="#000" opacity=".35"/>'
             + f'<g id="{p}c">{crate_svg(640, 1330, 1.25, p)}</g>'
             + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t_spin, inner, cam=None, bg="#1a1e28")
    cam = f"#{sid}c"
    K.hide(hp, t0 + 0.05, 0.4)
    tween(t0, cam, 2.2, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "60% 68%"}, scale=1.35)
    tl = wt("zeichen", 53.0) - 0.1
    tween(tl, f"#{p}logo", 0.3, ease="back.out(3)", frm={"scale": 1.0, "svgOrigin": "0 -36"}, scale=1.15, late=True)
    tween(tl, cam, 1.0, ease="sine.inOut", scale=1.55, late=True)
    tween(t_open, f"#{p}lid", 0.4, ease="back.out(1.6)", rotation=-70, svgOrigin="-200 -128", late=True)
    flash(t_open + 0.1, "#cfe9ff", 0.25, 0.3)
    TICKS.extend([(t0 + 0.1, "thud"), (t_open, "click")])
    # Trommel im Sichtfenster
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
              f'<rect x="{wx - 40}" y="{wy - 60}" width="{ww + 80}" height="{wh + 120}" rx="24" fill="#5a606e" stroke="{INK}" stroke-width="10"/>'
              f'<clipPath id="{p}wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="12"/></clipPath>'
              f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="12" fill="#07080c"/>'
              f'<g clip-path="url(#{p}wc)"><g id="{p}st">{"".join(strip)}</g>'
              f'<rect x="{wx}" y="{wy}" width="{ww}" height="120" fill="#07080c" opacity=".7"/><rect x="{wx}" y="{wy + wh - 120}" width="{ww}" height="120" fill="#07080c" opacity=".7"/></g>'
              f'<rect id="{p}fr" x="{wx - 12}" y="{cy - cell / 2:.0f}" width="{ww + 24}" height="{cell}" rx="10" fill="none" stroke="#e8ebf2" stroke-width="8"/>'
              f'<g font-family="Montserrat" font-weight="900" text-anchor="middle"><text x="540" y="{wy - 100}" font-size="28" letter-spacing="6" fill="#8a90a0">{len(D.ITEMS)} GEGENSTÄNDE · ZUFALL</text></g>'
              + VIGN)
    sid2 = scene(t_spin, t_stop + 0.25, inner2, cam=(1.0, 1.04), bg="#16171d")
    dist = (n - 1) * cell
    T = t_stop - t_spin
    tween(t_spin, f"#{p}st", T, ease="expo.out", frm={"y": 0}, y=-dist)
    for k in range(1, n):             # Tick, wenn ein Fach die Mitte passiert (expo.out invertiert)
        f_ = k / (n - 1)
        if f_ >= 0.999:
            tt = t_stop
        else:
            tt = t_spin + T * (-math.log2(1 - f_ * (1 - 2 ** -10)) / 10)
        TICKS.append((round(tt, 3), "tick"))
    at(t_stop, f"#{p}fr", attr={"stroke": VIO})
    shake(f"#{sid2}c", t_stop, 10, 5)
    TICKS.append((t_stop, "land"))


def b_item_selected():
    """Enthüllung: Silhouette -> violettes Licht -> Name -> Fähigkeit -> GRENZE (gesagt UND gezeigt: der Lichtkegel
    reicht kaum einen Meter) -> „Du schaltest sie ein.“"""
    t0 = 62.45
    t1 = 70.0
    beat("item_selected", t0, t1)
    p = uid("UV")
    tz = wt("zeigt", t0)
    tk = wt("kaum", t0)
    ton = wt("schaltest", t0) + 0.35
    beam = (f'<g id="{p}bm" opacity="0"><path d="M540,1060 L380,1440 L700,1440z" fill="{VIO}" opacity=".35"/>'
            f'<ellipse cx="540" cy="1440" rx="160" ry="34" fill="{VIO_L}" opacity=".35"/>'
            f'<path d="M540,1460 L320,1700 L760,1700z" fill="{VIO}" opacity=".05"/>'
            f'<path d="M800,1060 V1440" stroke="#e8ebf2" stroke-width="5" stroke-dasharray="10 8"/>'
            f'<text x="820" y="1260" font-family="Montserrat" font-weight="900" font-size="34" fill="{WARN}">~1 M</text></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#07070c"/>'
             f'<circle id="{p}gl" cx="540" cy="760" r="700" fill="url(#uvg)" opacity="0"/>' + beam
             + f'<g id="{p}sil" style="filter:brightness(0)"><g transform="translate(540,800) scale(1.55)">{C.uv_lamp(p + "a", on=False)}</g></g>'
             f'<g id="{p}lit" opacity="0"><g transform="translate(540,800) scale(1.55)">{C.uv_lamp(p + "b", on=True)}</g></g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="{p}n" x="540" y="250" font-size="96" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">UV-<tspan fill="{VIO}">LAMPE</tspan></text>'
             f'<text id="{p}f" x="540" y="320" font-size="34" letter-spacing="3" fill="{VIO_L}" opacity="0">ZEIGT UNSICHTBARES</text>'
             f'<g id="{p}lm" opacity="0"><rect x="250" y="356" width="580" height="64" rx="10" fill="#1a0a02" stroke="{WARN}" stroke-width="5"/>'
             f'<text x="540" y="400" font-size="32" fill="{WARN}">GRENZE: LEUCHTET KAUM</text></g></g>'
             f'<rect id="{p}fl" width="{W}" height="{H}" fill="{VIO}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.05), bg="#07070c")
    tween(t0 + 0.15, f"#{p}gl", 0.5, ease="power2.out", opacity=0.6)
    tween(t0 + 0.25, f"#{p}lit", 0.3, opacity=1)
    tween(t0 + 0.25, f"#{p}sil", 0.3, opacity=0)
    pop(f"#{p}n", t0 + 0.45, "540 220")
    tween(tz, f"#{p}f", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    tween(tk - 0.1, f"#{p}lm", 0.22, ease="back.out(3)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 388"}, opacity=1, scale=1)
    tween(tk - 0.1, f"#{p}bm", 0.4, opacity=1)
    tween(tk - 0.1, f"#{p}gl", 0.5, opacity=0.25)
    loop(t0 + 0.6, t1, f"#{p}lit", 1.4, {"y": -6}, {"y": 6})
    at(ton, f"#{p}bsw", attr={"fill": "#fff"})
    tween(ton, f"#{p}fl", 0.6, ease="power2.out", frm={"opacity": 0.55}, opacity=0.0)
    tween(ton, f"#{p}gl", 0.3, opacity=0.9)
    TICKS.extend([(t0 + 0.25, "hum"), (t0 + 0.45, "stamp"), (tk - 0.1, "beep"), (ton, "click"), (ton + 0.05, "hum")])


# ================================================================= Regel: Spuren der Zukunft
def b_item_first_use():
    """UV an: Pfotenabdrücke von der Tür bis unter seine Füße – hier war noch kein Hund. Ein heller Schemen läuft
    die Spur ab (so werden sie laufen). Sie enden unter ihm -> er springt weg -> die Tür birst, ein Hund landet
    GENAU auf den Abdrücken."""
    t0, t1 = 70.0, 81.25
    beat("item_first_use", t0, t1)
    p = uid("RU")
    hx, hy = 540, 1560
    hp, hh = hero(hx, hy, 0.66, "focused", item=True, back=True)
    # Pfad der Abdrücke: Tür (oben) -> Füße
    pts = []
    for k in range(13):
        f_ = k / 12
        y = 560 + (hy - 40 - 560) * f_
        x = 540 + math.sin(f_ * 3.2) * 120 * (1 - f_) + (-26 if k % 2 else 26) * (0.4 + f_)
        pts.append((x, y, 0.55 + 0.75 * f_))
    prints = "".join(paw(x, y, s, 180 + (8 if k % 2 else -8), pid=f"{p}pw{k}") for k, (x, y, s) in enumerate(pts))
    ghost = (f'<g id="{p}gh" opacity="0" style="filter:brightness(3) drop-shadow(0 0 12px {VIO})">'
             f'<g transform="rotate(90 540 560) translate(540,560) scale(.32)">{C.hound(p + "g")}</g></g>')
    door = (f'<g id="{p}door"><rect x="380" y="250" width="320" height="330" fill="url(#nightout)" stroke="#5a6070" stroke-width="10"/>'
            f'<g opacity=".8">{outside_pack(p + "o", 0.2, 560)}</g></g>')
    shards, _ = K.shards(p + "d", 540, 420, n=18, seed=3)
    jumper = f'<g id="{p}j" opacity="0"><g transform="translate(540,560) rotate(80) scale(.62)">{C.hound(p + "j", leader=True)}</g></g>'
    inner = (f'<rect width="{W}" height="{H}" fill="#9aa0ac"/>'
             + "".join(f'<path d="M0,{y} H{W}" stroke="#7d838f" stroke-width="3"/>' for y in range(200, 1920, 110))
             + "".join(f'<path d="M{x},0 V{H}" stroke="#7d838f" stroke-width="3"/>' for x in range(-30, 1100, 110))
             + f'<rect x="0" y="0" width="180" height="{H}" fill="#3a4152"/><rect x="900" y="0" width="180" height="{H}" fill="#3a4152"/>'
             + door + f'<rect id="{p}dk" width="{W}" height="{H}" fill="#04030a" opacity=".86"/>'
             + f'<ellipse id="{p}cone" cx="{hx}" cy="{hy - 420}" rx="420" ry="760" fill="url(#uvg)" opacity=".75" style="mix-blend-mode:screen"/>'
             + f'<g id="{p}pr">{prints}</g>{ghost}{shards}{jumper}<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#04030a")
    cam = f"#{sid}c"
    tween(t0, cam, 6.0, ease="sine.inOut", frm={"scale": 1.0, "transformOrigin": "50% 50%"}, scale=1.08)
    tp = wt("leuchten", t0)
    for k in range(13):
        tween(tp + 0.12 * k, f"#{p}pw{k}", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 0.4, "svgOrigin": f"{pts[k][0]:.0f} {pts[k][1]:.0f}"},
              opacity=1, scale=1)
        TICKS.append((tp + 0.12 * k, "soft"))
    loop(tp + 1.8, t1, f"#{p}pr", 0.8, {"opacity": 0.75}, {"opacity": 1})
    th = wt("hier", t0)
    K.look(hp, th, 0)
    tween(th, f"#{p}dk", 0.4, opacity=0.6)                       # Tür ist zu, draußen stehen sie
    tween(th + 1.2, f"#{p}dk", 0.4, opacity=0.86)
    # Schemen läuft die Spur ab (so werden sie laufen)
    tg = wt("zeigen", t0) - 0.2
    for rep in range(2):
        ts = tg + rep * 1.15
        at(ts, f"#{p}gh", opacity=0.7)
        tween(ts, f"#{p}gh", 0.9, ease="power1.in", frm={"y": 0, "x": 0}, y=hy - 600, late=True)
        at(ts + 0.9, f"#{p}gh", opacity=0)
    TICKS.extend([(tg, "breath")])
    # „unter deinen Füßen“: Push-in, er sieht nach unten (Angst)
    tf = wt("enden", t0)
    tween(tf, cam, 1.6, ease="sine.inOut", frm={"transformOrigin": "50% 80%"}, scale=1.4, late=True)
    K.expr(hp, tf, "fear")
    tween(tf + 0.6, f"#{p}pw12", 0.3, ease="power2.out", scale=1.5, svgOrigin=f"{pts[12][0]:.0f} {pts[12][1]:.0f}", late=True)
    # Sprung zur Seite, Tür birst, Hund landet genau auf den Abdrücken
    tj = wt("füßen", t0) + 0.55
    tween(tj, f"#w{hp}", 0.3, ease="power3.out", x=-330, y=40, rotation=-14, svgOrigin=f"{hx} {hy}")
    K.expr(hp, tj, "shock")
    tween(tj, cam, 0.3, ease="power3.out", scale=1.0, late=True)
    tb = tj + 0.1
    at(tb, f"#{p}door", opacity=0.3)
    at(tb, f"#{p}dsh", opacity=1)
    for k in range(18):
        rng = random.Random(k + 40)
        tween(tb, f"#{p}ds{k}", 0.7, ease="power2.out", x=rng.uniform(-300, 300), y=rng.uniform(100, 700), opacity=0)
    at(tb, f"#{p}j", opacity=1)
    tween(tb, f"#{p}j", 0.55, ease="power2.in", frm={"y": 0}, y=hy - 700)
    GD.hound_life(p + "j", tb, t1, "gallop", seed=3, step=0.2)
    tween(tb + 0.55, f"#{p}j", t1 - tb - 0.55, ease="none", y=hy - 640, late=True)
    flash(tb, "#fff", 0.5, 0.2)
    shake(cam, tb + 0.55, 26, 8)
    TICKS.extend([(tj, "whoosh"), (tb, "shatter"), (tb + 0.55, "thud"), (tb + 0.56, "boom")])


# ================================================================= Hinweis an der Hintertür + Vergangenheit (CAM 2)
def b_weakness_clue():
    t0, t1 = 81.25, 85.85
    beat("weakness_clue", t0, t1)
    beat("secret_0317", t0 + 2.4, t1)
    p = uid("BD")
    hp, hh = hero(250, 1700, 0.8, "focused", item=True)
    door = (f'<rect x="380" y="360" width="560" height="1160" fill="#4a505e" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="420" y="820" width="480" height="40" rx="8" fill="#9aa0b0" stroke="{INK}" stroke-width="6"/>'
            f'<text x="660" y="470" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="#e8ebf2">NOTAUSGANG</text>')
    msg = (f'<clipPath id="{p}mc"><circle id="{p}mcc" cx="400" cy="1100" r="260"/></clipPath>'
           f'<g clip-path="url(#{p}mc)"><circle cx="660" cy="1100" r="900" fill="{VIO}" opacity=".18"/>'
           f'<g font-family="\'Special Elite\'" text-anchor="middle" fill="{VIO_L}" style="filter:drop-shadow(0 0 8px {VIO})">'
           f'<text x="660" y="1060" font-size="74">WASSER</text><text x="660" y="1150" font-size="74">LÖSCHT</text><text x="660" y="1240" font-size="74">DIE SPUR</text></g></g>')
    cctv = (f'<g id="{p}cam" opacity="0" transform="translate(0,420)"><rect x="90" y="180" width="330" height="250" rx="10" fill="#0b0c10" stroke="#3a3f4c" stroke-width="6"/>'
            f'<rect x="108" y="198" width="294" height="214" fill="#202632"/>'
            f'<rect x="108" y="330" width="294" height="82" fill="#3a4050"/>'
            f'<g transform="translate(260,330)"><path d="M-26,0 L-20,-60 Q0,-96 20,-60 L26,0z" fill="#7c1820"/>'
            f'<circle cx="0" cy="-74" r="20" fill="#7c1820"/><circle cx="0" cy="-70" r="12" fill="#d8d4cc"/>'
            f'<path d="M14,-88 l6,6 l-8,2" fill="#202632"/></g>'
            + "".join(f'<rect x="108" y="{198 + k}" width="294" height="2" fill="#000" opacity=".3"/>' for k in range(0, 214, 6))
            + f'<text x="118" y="226" font-family="Montserrat" font-weight="900" font-size="20" fill="#fff">CAM 2 · 2016</text>'
            f'<circle cx="388" cy="218" r="7" fill="{RED}"/></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#14161d"/>' + door + f'<rect width="{W}" height="{H}" fill="#04030a" opacity=".55"/>'
             + msg + cctv + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.06), origin="55% 55%", bg="#14161d")
    tween(t0 + 0.1, f"#{p}mcc", 1.9, ease="sine.inOut", attr={"cx": 660})
    tween(t0 + 2.0, f"#{p}mcc", 0.5, ease="power2.out", attr={"r": 330})
    TICKS.extend([(t0 + 0.2, "hum"), (wt("wasser", t0), "beep")])
    tc = t0 + 2.6                                     # Vergangenheit: CAM 2, 10 Jahre alt – kein Wort dazu
    flicker(f"#{p}cam", tc, [(0, 1), (0.06, 0.3), (0.12, 1)])
    TICKS.append((tc, "glitch"))
    K.look(hp, tc + 0.1, -18)
    K.expr(hp, tc + 0.2, "suspicious")
    # draußen kratzt und schlägt es gegen die Tür
    shake(f"#{sid}c", t0 + 1.4, 8, 4)
    TICKS.append((t0 + 1.4, "thud"))


# ================================================================= Entscheidung
def carwash(x, y, s=1.0, p="cw", lit=True):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-260" y="-360" width="520" height="360" fill="#2f3542" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-200" y="-260" width="400" height="260" fill="#0b0d14" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-170" y="-250" width="70" height="230" rx="30" fill="#2a6fd6" opacity=".9"/>'
            f'<rect x="100" y="-250" width="70" height="230" rx="30" fill="#d63a3a" opacity=".9"/>'
            f'<rect x="-260" y="-430" width="520" height="70" fill="#d9dde6" stroke="{INK}" stroke-width="8"/>'
            f'<text x="0" y="-380" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#1a1d24">WASCHANLAGE</text>'
            + (f'<rect x="-200" y="-260" width="400" height="260" fill="#9fd8ff" opacity=".10"/>' if lit else "") + '</g>')


def b_decision_lure():
    t0 = 85.85
    t1 = DEC_END + 2.9
    beat("lure", wt("hinter", 93.0) - 0.1, wt("verletzt", 93.0) + 0.8)
    beat("decision_lure", t0, t1)
    p = uid("DC")
    hp, hh = hero(540, 1420, 0.42, "unsure", item=True)
    prints = "".join(paw(260 + 130 * math.cos(a / 7 * 6.28), 1010 + 60 * math.sin(a / 7 * 6.28), 0.5, a * 50, pid=f"{p}cp{a}") for a in range(7))
    trees = "".join(Fo.pine(x, y, h, "#0b1410") for x, y, h in ((700, 900, 380), (820, 820, 420), (960, 940, 360), (620, 760, 300),
                                                                (880, 620, 300), (1010, 700, 340), (760, 560, 260)))
    trees = trees.replace("#0b1410", "#18291f")
    inner = (f'<rect width="{W}" height="{H}" fill="#0b1018"/>'
             f'<path d="M0,1100 H1080 V1920 H0z" fill="#262a33"/>'
             f'<circle cx="880" cy="230" r="46" fill="#dfe8f5"/><circle cx="880" cy="230" r="90" fill="#dfe8f5" opacity=".08"/>'
             + trees +
             f'<path d="M560,1100 Q700,1060 1080,1050 V1130 H560z" fill="#1b3350"/>'
             f'<path d="M760,1082 h150 M800,1100 h110 M840,1116 h70" stroke="#cfe2ff" stroke-width="5" opacity=".55"/>'
             f'<path d="M560,1450 Q600,1250 700,1110" stroke="#3a3428" stroke-width="44" fill="none" opacity=".8"/>'
             + carwash(260, 1060, 0.85, p + "w")
             + f'<g id="{p}tail" opacity="0"><path d="M470,760 q30,-40 60,-10 q-20,10 -40,30" stroke="#17110c" stroke-width="14" fill="none"/></g>'
             + f'<g id="{p}pr">{prints}</g>'
             + f'<ellipse cx="540" cy="1425" rx="90" ry="16" fill="#000" opacity=".35"/>'
             f'<g id="w{hp}">{hh}</g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="{p}la" opacity="0"><rect x="150" y="1120" width="220" height="64" rx="10" fill="#000" fill-opacity=".6" stroke="#fff" stroke-width="4"/><text x="260" y="1166" font-size="40" fill="#fff">20 M</text></g>'
             f'<g id="{p}lb" opacity="0"><rect x="780" y="960" width="240" height="64" rx="10" fill="#000" fill-opacity=".6" stroke="#fff" stroke-width="4"/><text x="900" y="1006" font-size="40" fill="#fff">300 M</text></g></g>'
             + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#0b1018")
    cam = f"#{sid}c"
    tween(t0, cam, 3.0, ease="sine.out", frm={"scale": 1.35, "transformOrigin": "50% 70%"}, scale=1.0)
    tw_ = wt("waschanlage", t0)
    tween(tw_, f"#{p}la", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    K.look(hp, tw_, -26)
    tsp = wt("davor", t0)
    for a in range(7):
        tween(tsp + 0.08 * a, f"#{p}cp{a}", 0.2, frm={"opacity": 0}, opacity=1)
    loop(tsp + 0.8, t1, f"#{p}pr", 0.7, {"opacity": 0.6}, {"opacity": 1})
    ts = wt("see", t0)
    tween(ts, f"#{p}lb", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    K.look(hp, ts, 26)
    tj = wt("jault", t0)
    K.look(hp, tj - 0.1, -26)
    K.expr(hp, tj, "fear")
    flicker(f"#{p}tail", tj, [(0, 1), (0.5, 0), (1.0, 1), (1.4, 0)])
    td = wt("was", tj)
    K.look(hp, td, 0)
    K.expr(hp, td, "unsure")
    tween(td, cam, t1 - td, ease="sine.inOut", frm={"transformOrigin": "50% 70%"}, scale=1.12, late=True)
    # Karten A/B + Countdown
    cards = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="dca" opacity="0"><rect x="60" y="180" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{RED}" stroke-width="8"/>'
             f'<text x="290" y="270" font-size="80" fill="#fff">A</text><text x="290" y="340" font-size="38" fill="#fff">WASCHANLAGE</text>'
             f'<text x="290" y="388" font-size="30" fill="#9aa0b0">20 M · SPUREN DAVOR</text></g>'
             f'<g id="dcb" opacity="0"><rect x="560" y="180" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{VIO}" stroke-width="8"/>'
             f'<text x="790" y="270" font-size="80" fill="#fff">B</text><text x="790" y="340" font-size="38" fill="#fff">DER SEE</text>'
             f'<text x="790" y="388" font-size="30" fill="#9aa0b0">300 M · DUNKEL</text></g>'
             + "".join(f'<text id="dcn{k}" x="540" y="640" font-size="200" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">{3 - k}</text>' for k in range(3))
             + '</g>')
    overlay(DEC_END - 0.4, t1, svg(cards), z=5)
    tween(DEC_END - 0.5, f"#{p}la,#{p}lb", 0.25, opacity=0, late=True)   # Schilder weg, Karten übernehmen
    tween(DEC_END - 0.4, "#dca", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    tween(DEC_END - 0.3, "#dcb", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 60}, opacity=1, x=0)
    for k in range(3):
        tc = DEC_END + 0.2 + k * 0.9
        pop(f"#dcn{k}", tc, "540 580", 1.8)
        if k < 2:
            at(tc + 0.85, f"#dcn{k}", opacity=0)
        TICKS.append((tc, "beep"))
    TICKS.append((tj - 0.2, "breath"))


# ================================================================= B: der See
def b_see_through_lure():
    """Lauf zum See: hinter ihm leuchten Spuren auf – schneller als er; die Hunde als Schatten dahinter."""
    t0 = DEC_END + 2.9
    t1 = wt("springst", t0) - 0.05
    beat("see_through_lure", t0, t0 + 0.8)
    beat("hunt", t0 + 0.8, t1)
    beat("travel", t0, t1)
    p = uid("RN")
    hp, hh = hero(620, 1600, 0.6, "determined", item=True)
    bg = Fo.forest_bg(p, seed=8, ground=1560, path=True, moon=(860, 260))
    prints = "".join(paw(560 - k * 95, 1610 + (8 if k % 2 else -8), 0.6, 90, pid=f"{p}pw{k}") for k in range(8))
    shadows = (f'<g id="{p}sh" opacity=".8" style="filter:brightness(.35)"><g transform="translate(-260,1600) scale(.42)">{C.hound(p + "a", leader=True)}</g>'
               f'<g transform="translate(-520,1590) scale(.36)">{C.hound(p + "b", shade=1)}</g></g>')
    inner = bg + f'<g id="{p}pr">{prints}</g>' + shadows + f'<g id="w{hp}">{hh}</g>' + VIGN
    sid = scene(t0, t1, inner, cam=(1.0, 1.04), bg="#05070c")
    K.parallax(p, t0, t1, -700)
    K.walk(hp, t0, t1, 120, step=0.28, run=True)
    n = 8
    for k in range(n):
        tk = t0 + 0.5 + k * (t1 - t0 - 0.8) / n * (1 - k * 0.05)
        tween(tk, f"#{p}pw{n - 1 - k}", 0.15, ease="back.out(3)", frm={"opacity": 0, "scale": 0.4}, opacity=1, scale=1)
        TICKS.append((tk, "soft"))
    tween(t0, f"#{p}sh", t1 - t0, ease="power1.in", frm={"x": 0}, x=420)
    for s_, sd in (("a", 31), ("b", 32)):
        GD.hound_life(p + s_, t0, t1, "gallop", seed=sd, step=0.24)
    K.expr(hp, wt("schneller", t0), "fear")
    TICKS.extend([(t0, "run"), (t0 + 1.5, "breath")])


def b_counter():
    """Sprung vom Steg -> unter Wasser ist es still -> auftauchen: am Ufer schnüffeln sie ins Leere, der Anführer
    dreht ab. (plot.json: Wasser löscht die Spur)"""
    t0 = wt("springst") - 0.05
    tsplash = t0 + 0.55
    tu = tsplash + 0.1
    tshore = wt("am", tu) - 0.15
    t1 = wt("überlebt", tshore) + 0.75
    beat("counter", t0, t1)
    beat("travel_lake", t0, t1)
    # Sprung
    p = uid("JT")
    hp, hh = hero(540, 1540, 0.55, "determined", item=True)
    inner = Fo.lake(p, moon=(800, 300)) + f'<g id="w{hp}">{hh}</g>' + VIGN
    sid = scene(t0, tu, inner, cam=(1.0, 1.1), origin="50% 70%", bg="#05070c")
    tween(t0, f"#w{hp}", 0.3, ease="power2.out", y=-140, scale=0.9, svgOrigin="540 1540")
    tween(t0 + 0.3, f"#w{hp}", 0.25, ease="power2.in", y=-260, scale=0.6, opacity=0, svgOrigin="540 1540")
    flash(tsplash, "#cfe6ff", 0.8, 0.35)
    TICKS.extend([(tsplash, "splash")])
    # unter Wasser
    p2 = uid("UW")
    hp2, hh2 = hero(540, 1320, 0.7, "closed", item=True)
    bub = "".join(f'<circle id="{p2}b{k}" cx="{random.Random(k).randint(420, 680)}" cy="{random.Random(k + 9).randint(900, 1300)}" r="{random.Random(k + 3).randint(6, 16)}" fill="none" stroke="#bfe6ff" stroke-width="3" opacity=".7"/>' for k in range(12))
    inner2 = (f'<rect width="{W}" height="{H}" fill="url(#water)"/>'
              + "".join(f'<path d="M{x},0 L{x + 160},1300 L{x + 220},1300 L{x + 60},0z" fill="#9fd0ff" opacity=".06"/>' for x in (120, 420, 760))
              + f'<g id="w{hp2}" transform="rotate(-8 540 1000)">{hh2}</g>{bub}' + VIGN)
    sid2 = scene(tu, tshore, inner2, cam=(1.0, 1.06), bg="#030a16")
    loop(tu, tshore, f"#w{hp2}", 2.0, {"y": -10}, {"y": 10})
    for k in range(12):
        tween(tu + k * 0.12, f"#{p2}b{k}", 1.6, ease="power1.out", y=-600, opacity=0)
    # Ufer: sie schnüffeln ins Leere
    p3 = uid("SR")
    inner3 = (f'<rect width="{W}" height="{H}" fill="url(#nightout)"/>'
              f'<path d="M0,940 Q300,900 620,960 Q860,1000 1080,970 V1920 H0z" fill="url(#water)"/>'
              f'<path d="M0,940 Q300,900 620,960 Q760,980 820,1000 L0,1060z" fill="#1d2418"/>'
              + "".join(Fo.pine(x, 960, h, "#0b1410") for x, h in ((60, 420), (180, 360), (300, 440), (430, 330)))
              + f'<g transform="translate(250,1010) scale(.42)">{C.hound(p3 + "a", leader=True)}</g>'
              f'<g transform="translate(470,1030) scale(-.38,.38)">{C.hound(p3 + "b", shade=1)}</g>'
              f'<g transform="translate(110,1000) scale(.36)">{C.hound(p3 + "c", shade=2)}</g>'
              + "".join(f'<path d="M{x},{y} q30,-10 60,0" stroke="#9fd0ff" stroke-width="3" fill="none" opacity=".4"/>' for x, y in ((600, 1200), (760, 1320), (300, 1400), (820, 1500)))
              + f'<g transform="translate(800,1540) scale(.9)"><g clip-path="url(#{p3}wc)">{K.hero_at(0, 0, 1, "relief")[1]}</g></g>'
              f'<clipPath id="{p3}wc"><rect x="-400" y="-900" width="800" height="390"/></clipPath>'
              f'<path d="M640,1180 Q800,1150 960,1180" stroke="#bfe6ff" stroke-width="4" fill="none" opacity=".6"/>' + VIGN)
    sid3 = scene(tshore, t1, inner3, cam=(1.0, 1.05), origin="40% 50%", bg="#08101f")
    for s_, sd in (("a", 41), ("b", 42), ("c", 43)):
        GD.hound_life(p3 + s_, tshore, t1, "sniff", seed=sd)
    tw_ = wt("weg", tshore)
    tween(tw_, f"#{p3}a", 0.6, ease="sine.inOut", x=-120, late=True)
    tween(tw_, f"#{p3}b", 0.6, ease="sine.inOut", x=160, late=True)
    tween(tw_ + 0.2, f"#{p3}c", 0.6, ease="sine.inOut", x=-90, late=True)
    TICKS.extend([(tshore + 0.2, "breath")])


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


TAG_DE = {"PAWPRINTS AHEAD": "SPUREN VORAUS", "WATER & SCENT": "WASSER LÖSCHT DEN GERUCH"}   # Bild komplett deutsch [FB]


def memory_update(t0, t1, y0):
    """Endkarte 'MONSTER MEMORY UPDATED': was diese Folge freigeschaltet hat (aus memory.py, nie erfunden)"""
    want = ["BESONDERHEIT", "SCHWÄCHE", "03:17-AM-VERBINDUNG", "ÜBERLEBENSSTRATEGIE"]
    got = dict(MEM_NEW)
    rows = []
    for lab in want:
        if got.get(lab) is True:
            val = TAG_DE.get(TRAIT["trait_tag"], TRAIT["trait_tag"]) if lab == "BESONDERHEIT" else ("FREIGESCHALTET" if lab != "SCHWÄCHE" else TAG_DE.get(TRAIT["tags"]["weakness"], TRAIT["tags"]["weakness"]))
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
                 f'<text x="980" y="{y}" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="32" fill="{col if mark != "✔" else "#fff"}">{val}</text></g>')
    o.append('</g>')
    overlay(t0, t1, svg("".join(o)), z=6)
    tween(t0, "#mu", 0.2, ease="power2.out", frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    for k in range(len(rows)):
        at(t0 + 0.25 + k * 0.14, f"#mu{k}", opacity=1)
        TICKS.append((t0 + 0.25 + k * 0.14, "type"))
    return rows


def b_ending():
    if PATH == "B":
        t0 = WIN["counter"][1]
        t1 = 115.2
        beat("ending", t0, t1)
        ending_screen(t0, t1, True, ["WASSER LÖSCHT DIE SPUR."])
        memory_update(t0 + 1.0, t1, 900)
    else:
        t0 = WIN["caught"][1]
        t1 = wt("hättest", t0) + 0.9
        beat("ending", t0, t1)
        ending_screen(t0, t1, False, ["WARUM? DIE SPUREN ZEIGTEN,", "WO SIE WARTEN: VOR DER WASCHANLAGE."])
        memory_update(t0 + 1.9, t1, 920)


def b_another_subject():
    """Cliffhanger: am anderen Ufer, im UV-Licht: ein Pfeil zum Bootshaus und die Zahl 005 (die zweite Jacke)."""
    t0 = 115.2
    t1 = wt("gehst", t0) - 0.1
    beat("another_subject", t0, t1)
    p = uid("BH")
    hp, hh = hero(820, 1640, 0.7, "suspicious", item=True, back=True)
    inner = (f'<rect width="{W}" height="{H}" fill="url(#nightout)"/>'
             f'<path d="M0,1250 H1080 V1920 H0z" fill="url(#water)"/>'
             f'<rect x="120" y="640" width="640" height="560" fill="#2a2118" stroke="{INK}" stroke-width="10"/>'
             f'<path d="M80,660 L440,400 L800,660z" fill="#1d1712" stroke="{INK}" stroke-width="10"/>'
             + "".join(f'<path d="M{x},660 V1200" stroke="#1d1712" stroke-width="6"/>' for x in range(180, 760, 70))
             + f'<rect x="330" y="900" width="220" height="300" fill="#0b0d12" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="0" y="1200" width="900" height="40" fill="#3a2e24"/>'
             f'<ellipse id="{p}cone" cx="440" cy="820" rx="360" ry="300" fill="url(#uvg)" opacity="0" style="mix-blend-mode:screen"/>'
             f'<g id="{p}ar" opacity="0" style="filter:drop-shadow(0 0 10px {VIO})"><path d="M200,800 H480 V740 L620,840 L480,940 V880 H200z" fill="{VIO_L}"/></g>'
             f'<text id="{p}nr" x="440" y="1080" text-anchor="middle" font-family="\'Special Elite\'" font-size="120" fill="{VIO_L}" opacity="0" style="filter:drop-shadow(0 0 10px {VIO})">005</text>'
             f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.12, 1.0), origin="45% 50%", bg="#08101f", ease="power2.out")
    tween(t0 + 0.3, f"#{p}cone", 0.6, opacity=0.9)
    tween(wt("pfeil", t0) - 0.1, f"#{p}ar", 0.4, ease="power2.out", frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    tween(wt("null", t0) - 0.1, f"#{p}nr", 0.5, ease="power2.out", opacity=1)
    TICKS.extend([(t0 + 0.3, "hum"), (wt("null", t0) - 0.1, "boom")])


def b_vote():
    if PATH == "B":
        t0, t1 = WIN["another_subject"][1], TOTAL
        q = ST.NEXT_QUESTION[3]
        cards = [("A", q["A"], "boat"), ("B", q["B"], "shore")]
        head = [("BOOTSHAUS", "BOOTSHAUS"), ("ODER UFER?", "UFER?")]
    else:
        t0, t1 = WIN["ending"][1], TOTAL
        cards = [("A", "WASCHANLAGE", "wash"), ("B", "DER SEE", "lake")]
        head = [("HÄTTEST DU", None), ("DIE SPUREN GELESEN?", "SPUREN")]
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06), big_text("vq", head, 260, 76 if PATH == "B" else 70)]
    for k, (letter, txt, icon) in enumerate(cards):
        x = 70 + k * 500
        art = {"boat": f'<rect x="{x + 110}" y="760" width="220" height="170" fill="#2a2118" stroke="{INK}" stroke-width="6"/><path d="M{x + 90},770 L{x + 220},680 L{x + 350},770z" fill="#1d1712"/>'
                       f'<text x="{x + 220}" y="900" text-anchor="middle" font-family="\'Special Elite\'" font-size="50" fill="{VIO_L}">005</text>',
               "shore": f'<path d="M{x + 80},900 Q{x + 220},840 {x + 360},900" stroke="#9fd0ff" stroke-width="8" fill="none"/>' + Fo.pine(x + 160, 880, 200, "#1a2a20") + Fo.pine(x + 290, 880, 160, "#1a2a20"),
               "wash": f'<g transform="translate({x + 220},930) scale(.4)">{carwash(0, 0, 1.0)}</g>',
               "lake": f'<ellipse cx="{x + 220}" cy="860" rx="150" ry="60" fill="#1b3350"/><ellipse cx="{x + 220}" cy="850" rx="40" ry="8" fill="#cfe2ff" opacity=".6"/>'}[icon]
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
             f'<text x="540" y="1700" font-size="30" fill="#9aa0b0" letter-spacing="3">{"DIE MEHRHEIT ENTSCHEIDET FOLGE 4" if PATH == "B" else "NÄCHSTE FOLGE"}</text>'
             f'<text x="540" y="1770" font-size="50" fill="{RED}">FOLGE 4: 03:17 AM</text>'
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


# ================================================================= A: der Köder
def b_follow_lure():
    """Waschanlage: Bürsten tropfen, das Jaulen hört auf; von oben: Spuren um ihn herum, ein Kreis, er wird enger."""
    t0 = DEC_END + 2.9
    tc = wt("um", t0) - 0.15
    t1 = wt("dann", tc) - 0.1
    beat("follow_lure", t0, t1)
    p = uid("CW")
    hp, hh = hero(260, 1620, 0.62, "unsure", item=True)
    inner = (f'<rect width="{W}" height="{H}" fill="#0b0d14"/>'
             f'<rect x="0" y="1500" width="{W}" height="420" fill="#2a2e37"/>'
             f'<rect x="0" y="400" width="{W}" height="60" fill="#d9dde6"/><text x="540" y="446" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="#1a1d24">WASCHANLAGE</text>'
             f'<g id="{p}b1"><rect x="80" y="500" width="170" height="940" rx="80" fill="#2a6fd6"/>'
             + "".join(f'<path d="M80,{y} H250" stroke="#1d4f9e" stroke-width="10"/>' for y in range(540, 1440, 60)) + '</g>'
             f'<g id="{p}b2"><rect x="830" y="500" width="170" height="940" rx="80" fill="#d63a3a"/>'
             + "".join(f'<path d="M830,{y} H1000" stroke="#9e2424" stroke-width="10"/>' for y in range(540, 1440, 60)) + '</g>'
             + "".join(f'<circle id="{p}d{k}" cx="{300 + k * 70}" cy="480" r="6" fill="#9fd8ff"/>' for k in range(7))
             + f'<rect width="{W}" height="{H}" fill="#9fd8ff" opacity=".06"/>'
             f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, tc, inner, cam=(1.0, 1.08), origin="40% 70%", bg="#0b0d14")
    K.cautious_walk(hp, t0, t0 + 1.4, 280)
    for k in range(7):
        loop(t0 + k * 0.13, tc, f"#{p}d{k}", 0.9, {"y": 0, "opacity": 1}, {"y": 1250, "opacity": 0.2}, ease="power1.in")
    ts = wt("jaulen", t0)
    K.abrupt_stop(hp, ts, "suspicious")
    K.look_around(hp, ts + 0.4, tc)
    TICKS.extend([(t0, "whine_end"), (ts, "silence")])
    # von oben: Kreis aus Spuren zieht sich zu
    p2 = uid("CI")
    hp2, hh2 = hero(540, 1080, 0.5, "fear", item=True)
    ring = []
    for r_k, r in enumerate((430, 300, 190)):
        n = 12
        for k in range(n):
            a = k / n * 2 * math.pi
            ring.append(paw(540 + r * math.cos(a), 900 + r * 0.8 * math.sin(a), 0.7, math.degrees(a) + 90, pid=f"{p2}r{r_k}_{k}"))
    inner2 = (f'<rect width="{W}" height="{H}" fill="#2a2e37"/>' + "".join(f'<path d="M0,{y} H{W}" stroke="#23272f" stroke-width="4"/>' for y in range(0, 1920, 80))
              + f'<rect width="{W}" height="{H}" fill="#04030a" opacity=".78"/>'
              f'<ellipse cx="540" cy="900" rx="520" ry="460" fill="url(#uvg)" opacity=".7" style="mix-blend-mode:screen"/>'
              + "".join(ring) + f'<g id="w{hp2}">{hh2}</g>' + VIGN)
    sid2 = scene(tc, t1, inner2, cam=(1.0, 1.15), bg="#04030a")
    te = wt("enger", tc)
    for r_k, ta in enumerate((tc + 0.1, wt("kreis", tc) - 0.05, te)):
        for k in range(12):
            sel = f"#{p2}r{r_k}_{k}"
            at(tc, sel, opacity=0)
            tween(ta + k * 0.03, sel, 0.15, frm={"opacity": 0}, opacity=1, late=True)
            if r_k < 2:
                tween(ta + 0.9, sel, 0.3, opacity=0.25, late=True)
        TICKS.append((ta, "soft"))
    K.tremble(hp2, te, t1, 4)


def b_caught():
    """„Dann das Hecheln. Direkt hinter dir.“ Nah am Gesicht: über seiner Schulter schiebt sich die Ast-Schnauze ins
    Bild, er dreht sich um -> Schwarz. Kein Gore."""
    t0 = wt("dann", 103.0) - 0.1
    t1 = wt("dir", t0) + 0.75
    beat("caught", t0, t1)
    p = uid("CG")
    hp, hh = hero(470, 2200, 1.9, "fear", item=False)
    inner = (f'<rect width="{W}" height="{H}" fill="#0b0d14"/><ellipse cx="540" cy="900" rx="600" ry="700" fill="url(#uvg)" opacity=".35"/>'
             f'<g id="{p}sn"><g transform="translate(1500,1700) scale(-2.4,2.4)">{C.hound(p, leader=True).replace('<text x="214" y="-300"', '<text transform="matrix(-1,0,0,1,428,0)" x="214" y="-300"')}</g></g>'
             f'<g id="w{hp}">{hh}</g>' + VIGN)   # Hund HINTER ihm, über der Schulter
    sid = scene(t0, t1, inner, cam=(1.0, 1.1), origin="50% 40%", bg="#0b0d14")
    K.tremble(hp, t0, t1, 3)
    td = wt("direkt", t0)
    tween(td - 0.6, f"#{p}sn", 1.1, ease="power2.out", x=-260, late=True)   # äußere Gruppe, Transform-Attribut innen
    GD.hound_life(p, td - 0.6, t1, "sniff", seed=9)
    K.startle(hp, td + 0.4)
    tween(td + 0.5, f"#w{hp}", 0.2, ease="power3.out", x=-80)
    blackout(t1 - 0.25, t1, fade_in=0.12)
    TICKS.extend([(t0 + 0.05, "breath"), (td, "breath"), (td + 0.5, "boom")])


BUILDERS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_") and callable(v)}
ORDER_A = ["hook", "monster_roulette", "subject_selected", "breakout", "arrival", "item_roulette", "item_selected",
           "item_first_use", "weakness_clue", "decision_lure", "follow_lure", "caught", "ending", "vote"]
ORDER_B = ["hook", "monster_roulette", "subject_selected", "breakout", "arrival", "item_roulette", "item_selected",
           "item_first_use", "weakness_clue", "decision_lure", "see_through_lure", "counter", "ending", "another_subject", "vote"]


# ================================================================= HUD (klein, ab der Tankstelle)
def hud():
    t0, t1 = 36.6, WIN["ending"][0]
    locs = [("TANKSTELLE", 36.6), ("HINTER DER TANKSTELLE", WIN["decision_lure"][0])]
    locs.append(("WALD → SEE", WIN["see_through_lure"][0]) if PATH == "B" else ("WASCHANLAGE", WIN["follow_lure"][0]))
    spans = "".join(f'<span id="loc{k}">{n}</span>' for k, (n, _) in enumerate(locs))
    html = (f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="r">BRANCH HOUNDS</span> + <span class="o">UV-LAMPE</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div><div class="loc">{spans}</div></div>')
    loop(t0, t1, "#clkc", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")
    for k, (_, ts) in enumerate(locs):
        at(t0, f"#loc{k}", opacity=0)
        at(max(ts, t0), f"#loc{k}", opacity=1)
        if k:
            at(max(ts, t0), f"#loc{k - 1}", opacity=0)
    for d0, d1 in ((WIN["item_selected"][0] - 0.1, WIN["item_selected"][1]), (WIN["decision_lure"][0] + 12.5, WIN["decision_lure"][1])):
        tween(d0, "#hud", 0.2, opacity=0); tween(d1, "#hud", 0.3, opacity=1)
    return html


# ================================================================= captions (Sinneinheiten, wortgenau)
CAP_COL = {}
for cls, words in (("r", "dich chance sinnlos überall hecheln drei draußen füßen jault verletzt hinter enger asthunde"),
                   ("g", "überlebt wasser see licht"),
                   ("v", "uv-lampe unsichtbar pfotenabdrücke spuren spur unsichtbar uv-licht fünf jacke geruch"),
                   ("o", "labor kammer zufall notfallkiste kaum waschanlage")):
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
    html = []
    for gi, g in enumerate(groups):
        start = round(g[0]["fs"] - 0.05, 3)
        nxt = round(groups[gi + 1][0]["fs"] - 0.05, 3) if gi + 1 < len(groups) else TOTAL
        end = min(nxt, round(g[-1]["fe"] + 0.45, 3))
        cid = f"cap_{gi}"
        parts, red = [], 0
        for wi, w in enumerate(g):
            key = w["text"].lower().strip('".,?!:\u2026')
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
.cap .g{color:#46ff6e}.cap .v{color:#c79bff}.cap .o{color:#ff8a1e}
#hud .loc{position:absolute;top:278px;left:36px;height:46px;min-width:360px;font-weight:900;font-size:24px;letter-spacing:2px;color:#fff;
 background:rgba(10,10,14,.88);border:2px solid #b07cf0;border-radius:10px}
#hud .loc span{position:absolute;left:14px;top:8px;white-space:nowrap}
"""


# ================================================================= Ton-Plan (Effekte mit Bild)
def sound_plan():
    S = []

    def add(f, t, g=0, a=0, b=None, fx=""):
        S.append((f, a, b, round(t, 3), g, fx))
    add("sfx_sting1.mp3", 0.02, -6)
    add("sfx_sting2.mp3", SEL_STOP, -4)
    add("sfx_pack.mp3", RV1 - 0.1, -2, 0.0, 3.0, ",afade=t=in:d=0.2,afade=t=out:st=2.5:d=0.5")
    add("sfx_pack.mp3", WIN["subject_selected"][1] - 5.2, -4, 3.0, 7.0, ",afade=t=out:st=3.4:d=0.6")
    bo = WIN["breakout"][0]
    add("sfx_alarm.mp3", bo + 0.5, -3, 0, 4.5, ",afade=t=out:st=3.9:d=0.6")
    for tr in (bo + 1.4, bo + 2.2, bo + 2.9):
        add("sfx_crack.mp3", tr - 0.02, -1, 0, 0.6, ",afade=t=out:st=0.4:d=0.2")
    add("sfx_shatter.mp3", bo + 3.6, 3)
    add("sfx_run.mp3", bo + 3.9, -2, 0, 2.6, ",afade=t=out:st=2.0:d=0.6")
    ar = WIN["arrival"][0]
    tk = wt("dann", 39.0) - 0.55
    add("sfx_crack.mp3", tk, -4, 0, 0.5, ",afade=t=out:st=0.3:d=0.2")
    add("sfx_pack.mp3", wt("hecheln", ar) - 0.3, -3, 1.0, 5.0, ",afade=t=in:d=0.3,afade=t=out:st=3.2:d=0.8")
    add("sfx_sting4.mp3", wt("am", 44.0) + 0.4, -3)
    add("sfx_pack.mp3", wt("sie", 50.0) - 0.1, -3, 2.0, 4.2, ",afade=t=out:st=1.7:d=0.5")
    add("sfx_door.mp3", WIN["item_roulette"][0] + 0.1, -8, 0, 0.8)
    add("sfx_sting2.mp3", WIN["item_roulette"][1], -6)
    rb = WIN["item_first_use"][0]
    add("sfx_sting3.mp3", wt("zeigen", rb) - 0.2, -8)
    add("sfx_shatter.mp3", wt("füßen", rb) + 0.65, 1)
    add("sfx_sting4.mp3", wt("füßen", rb) + 0.65, 0)
    add("sfx_scratch.mp3", WIN["weakness_clue"][0] + 1.3, -4, 0, 1.6, ",afade=t=out:st=1.2:d=0.4")
    add("sfx_whine.mp3", wt("jault", 90.0) - 0.4, -4, 0, 4.0, ",aecho=0.8:0.6:80:0.3,afade=t=out:st=3.2:d=0.8")
    if PATH == "B":
        s0 = WIN["see_through_lure"][0]
        add("sfx_run.mp3", s0, -2, 0, 3.6, ",afade=t=out:st=3.0:d=0.6")
        add("sfx_pack.mp3", s0 + 0.8, -6, 0, 3.0, ",afade=t=out:st=2.4:d=0.6")
        add("sfx_splash.mp3", WIN["counter"][0] + 0.5, 2, 0, 4.0, ",afade=t=out:st=3.4:d=0.6")
        add("sfx_pack.mp3", wt("am", WIN["counter"][0] + 1) - 0.2, -10, 3.0, 6.0, ",lowpass=f=1800,afade=t=out:st=2.4:d=0.6")
        add("sfx_sting1.mp3", WIN["ending"][0] + 0.4, -6)
        add("sfx_sting2.mp3", wt("null", 115.0) - 0.1, -4)
    else:
        f0 = WIN["follow_lure"][0]
        add("sfx_whine.mp3", f0 - 0.2, -6, 1.0, 2.6, ",afade=t=out:st=1.0:d=0.6")
        add("sfx_sting3.mp3", wt("kreis", f0) - 0.1, -6)
        add("sfx_pack.mp3", WIN["caught"][0], 0, 0.5, 4.0, ",afade=t=out:st=3.0:d=0.5")
        add("sfx_sting4.mp3", wt("direkt", f0) + 0.5, 3)
        add("sfx_sting3.mp3", WIN["ending"][0] + 0.1, -4)
    return S


def music_plan():
    """dunkel am Anfang, steigt in der Auswahl, Schlag beim Stopp, stark beim Ausbruch, leise in der Tankstelle
    (Stille vor dem Ast), fast weg bei der Entscheidung, stark am Ende. Unter der Stimme immer leiser (mix.py)."""
    ar = WIN["arrival"][0]
    d0, d1 = WIN["decision_lure"]
    e0 = WIN["ending"][0]
    tk = wt("dann", 39.0) - 0.55
    m = [(0, HALL_T0, 0.9, 1.0), (HALL_T0, SEL0, 0.9, 1.1), (SEL0, SEL_STOP, 1.1, 1.9), (SEL_STOP, 28.4, 1.4, 1.1), (28.4, ar, 1.7, 1.7),
         (ar, tk - 0.6, 0.45, 0.3), (tk - 0.6, tk + 0.4, 0.05, 0.05), (tk + 0.4, 53.0, 0.6, 0.9), (53.0, 70.0, 0.7, 0.9),
         (70.0, 81.3, 0.8, 1.2), (81.3, d0, 0.6, 0.6), (d0, d1, 0.3, 0.25), (d1, e0, 1.0, 1.2), (e0, TOTAL, 1.2, 1.5)]
    if PATH == "B":
        c0, c1 = WIN["counter"]
        m = [x for x in m if x[0] < d1] + [(d1, c0, 1.2, 1.4), (c0, c0 + 3.2, 0.1, 0.1), (c0 + 3.2, e0, 0.6, 0.8), (e0, TOTAL, 1.2, 1.5)]
    return [(round(a, 3), round(b, 3), la, lb) for a, b, la, lb in m if b > a]


def beds():
    ar = WIN["arrival"][0]
    d0 = WIN["decision_lure"][0]
    out = {"lab": [(0, ar)], "station": [(ar, d0)], "forest": [(d0, WIN["ending"][0])]}
    return out


def main():
    order = ORDER_B if PATH == "B" else ORDER_A
    for bid in order:
        BUILDERS[bid]()
    # Prüfen: jeder Beat aus story.plan_episode ist einer Drehbuch-Szene zugeordnet
    plan_ids = {b["id"] for b in BEATS} - {"run_to_exit"}       # Laborflur entfällt: Schnitt Ausbruch -> Tankstelle
    missing = sorted(i for i in plan_ids if i not in WIN)
    if missing:
        raise SystemExit(f"Beats ohne Szene: {missing}")
    K.finish_blinks()
    mute = [WIN["ending"], WIN["vote"], (WIN["decision_lure"][1] - 3.3, WIN["decision_lure"][1])]
    extra = hud() + K.film_grain(HERE, TOTAL) + captions(mute)
    html = K.page(TOTAL, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted(TICKS), open(HERE / "assets" / "ticks.json", "w"))
    plan = dict(state=json.loads(STATE_FILE.read_text()), ending=ENDING, reason=REASON, total=TOTAL,
                beats=[dict(b, t=WIN.get(b["id"])) for b in BEATS], vote_before=ST.VOTES[2],
                vo=dict(e03=VO), sfx=sound_plan(), beds=beds(), music=music_plan(), draw=DRAW,
                reel=dict(monster=[GD.ORDER[i] for i in HALL["seq"]], item=DR.reel("item", DRAW, loops=1),
                          system="greatdome.py (Großkuppel-Halle, Pfad domelab.path) + Notfallkiste (draw.reel)"),
                past_clue=PAST,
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
