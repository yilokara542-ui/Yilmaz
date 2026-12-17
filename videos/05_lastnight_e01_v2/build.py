#!/usr/bin/env python3
"""THE LAST NIGHT – 03:17 AM · Folge 1: THE ESCAPE (v2, Wald-Überarbeitung)

Gesteuert vom Episoden-Zustand (episode.json): Monster und Gegenstand sind EINMAL gewählt und fest gespeichert,
die Entscheidung e1_lure (A/B) bestimmt den Weg. Die Szenenfolge kommt aus story.plan_episode(), nicht aus diesem
Skript: jede Beat-ID braucht hier einen Baustein (BUILDERS), sonst bricht der Build ab.

Ablauf: Labor-Gang 03:17 -> EIN MONSTER BRICHT AUS -> DU KANNST JETZT SCHON AUFGEBEN -> CHOOSE YOUR MONSTER (Swipe +
Roulette, einmal) -> Ausbruch des gewählten Monsters -> Flucht zum Notausgang -> CHOOSE YOUR ITEM (einmal) -> Wald
(Hauptwelt) -> Köder + Entscheidung -> B: Rangerhaus, Logbuch, Karte, Jagd, Hütte, Baum, See-Falle, SUCCESS, neuer Punkt
                                    -> A: der Stimme folgen, kein Gesicht, FAILED.

Run:  python3 build.py [episode.json] [--mix]   ->  index.html (+ assets/mix.m4a)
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
import film as F         # noqa: E402
import forest as Fo      # noqa: E402
import universe as U     # noqa: E402
import story as ST       # noqa: E402
import memory as MM      # noqa: E402  Monster Memory (Serien-Speicher, nie zufällig)

at, tween, loop, flicker, shake, scene, overlay, flash, blackout, uid = (K.at, K.tween, K.loop, K.flicker, K.shake, K.scene,
                                                                       K.overlay, K.flash, K.blackout, K.uid)
svg, TICKS = K.svg, K.TICKS
W, H, RED, INK, GREEN, COLD, VIGN = K.W, K.H, K.RED, K.INK, K.GREEN, K.COLD, K.VIGN
HP = K.HP
_o = K._o

# ----------------------------------------------------------------- episode state (fixed, never asked again)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STATE_FILE = HERE / (ARGS[0] if ARGS else "episode.json")
STATE = ST.EpisodeState.load(STATE_FILE)
BEATS = ST.plan_episode(STATE)
ENDING, REASON = ST.resolve_ending(STATE)
MON, ITEM = STATE.monster, STATE.item
if (MON, ITEM) != ("faceless", "tracker"):
    raise SystemExit(f"Für {MON} + {ITEM} sind Sprachaufnahme und Szenen noch nicht produziert "
                     "(Logik + Gegenmittel stehen in universe.COUNTER). Siehe PRODUKTION.md, Abschnitt 'Andere Kombinationen'.")
M = U.MONSTERS[MON]
I = U.ITEMS[ITEM]
PATH = STATE.decisions["e1_lure"]
MPV = C.PIVOT["faceless"]
# Monster Memory: Stand VOR dieser Folge (aus dem Serien-Speicher) und danach (aus genau diesem Verlauf)
MEM_BEFORE = MM.Memory.load().before(STATE.episode)
MEM_AFTER = MM.apply_episode(MEM_BEFORE, STATE, ENDING)
MEM_CARD = MM.card(MON, MEM_BEFORE, STATE.episode)
MEM_NEW, MEM_LOCKED = MM.update_lines(MON, MEM_BEFORE, MEM_AFTER)
TRAIT = MM.TRAITS[MON]

# ----------------------------------------------------------------- voice placement (take time -> film time)
# story take assets/vo_story.mp3 (word times assets/words_story.json), old take assets/vo_take1.mp3 (words_take1.json)
TAKE1 = [(0.0, 2.1, 5.75), (2.1, 5.0, 8.3), (5.0, 6.6, 14.1), (6.6, 8.7, 23.8)]
COMMON = [(0.0, 1.35, 0.9), (1.5, 2.7, 16.85), (2.9, 4.0, 18.15), (4.2, 4.85, 19.4), (5.1, 8.3, 20.3), (8.4, 11.4, 28.4),
          (11.6, 23.4, 33.2), (23.4, 26.2, 48.6)]
if PATH == "B":
    STORY = COMMON + [(26.2, 52.85, 53.8), (52.85, 71.6, 83.1), (71.6, 81.85, 103.85), (81.85, 91.7, 115.7)]
    MOTHER = [(0.0, 3.6, 45.0, "call"), (4.25, 6.7, 80.6, "door")]
    TAPE = [102.0, 102.95]
    TOTAL = 126.0
else:
    STORY = COMMON + [(92.0, 96.25, 53.8), (96.4, 99.35, 59.5), (99.4, 104.35, 63.5), (104.4, 107.3, 68.6)]
    MOTHER = [(0.0, 3.6, 45.0, "call"), (0.2, 1.05, 58.25, "whisper")]
    TAPE = []
    TOTAL = 72.2
HOOK_VO = 3.25


def _map(segs, t):
    for a, b, f in segs:
        if a <= t < b:
            return round(f + t - a, 3)
    raise KeyError(t)


def T(t):
    """story take time -> film time"""
    return _map(STORY, t)


def T1(t):
    return _map(TAKE1, t)


def _words(file, segs, cap_from=0.0):
    out = []
    for w in json.load(open(HERE / "assets" / file))["words"]:
        if w["text"].startswith("["):
            continue
        for a, b, f in segs:
            if a <= w["start"] < b:
                out.append(dict(w, fs=round(f + w["start"] - a, 3), fe=round(f + min(w["end"], b) - a, 3)))
    return [w for w in out if w["fs"] >= cap_from]


WORDS = _words("words_story.json", STORY)


def wt(text, after=0.0):
    """film time of the first spoken word `text` after film time `after`"""
    for w in WORDS:
        if w["fs"] >= after and w["text"].lower().strip('".,?!:') == text.lower():
            return w["fs"]
    raise KeyError(text)


# ----------------------------------------------------------------- defs: kit + forest
K.DEFS = K.DEFS.replace("</defs>", Fo.DEFS + "</defs>") if "fsky" not in K.DEFS else K.DEFS

# beat windows (film time) – filled by the builders, used by HUD (phase, map) and the tests
WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


# ================================================================= common pieces
def faceless_at(x, y, s, extra="", eyes=True):
    p = uid("H")
    return p, f'<g transform="translate({x},{y}) scale({s})" {extra}>{C.monster("faceless", p, eyes=eyes)}</g>'


def hero(x, y, s, expr="neutral", sitting=False, item=True):
    return K.hero_at(x, y, s, expr, sitting, item=ITEM if item else None)


def fog_drift(sid, t0, t1, amp=70):
    tween(t0, f"#{sid} .fog", round(t1 - t0, 3), ease="none", frm={"x": -amp}, x=amp)


def rustle(sel, t, n=6):
    for k in range(n):
        at(t + k * 0.06, sel, rotation=(3 if k % 2 else -3), svgOrigin="540 1700")
    at(t + n * 0.06, sel, rotation=0, svgOrigin="540 1700")


def forest_scene(t0, t1, content, seed=1, cam=(1.0, 1.05), origin="50% 50%", ground=1500, path=True, gap=None, dark=0.0, fog_amp=60,
                 bushes=True, moon=(800, 300), front=""):
    p = uid("fw")
    bg = Fo.forest_bg(p, seed=seed, ground=ground, path=path, gap=gap, bushes=bushes, moon=moon)
    dk = f'<rect width="{W}" height="{H}" fill="#000" opacity="{dark}"/>' if dark else ""
    sid = scene(t0, t1, bg + content + dk + front + VIGN, cam=cam, origin=origin, bg="#05070c")
    fog_drift(sid, t0, t1, fog_amp)
    loop(t0, t1, f"#{sid} .twig", 1.6, {"rotation": -1.5, "svgOrigin": "70 260"}, {"rotation": 1.5})
    return sid, p


def tracker_close(t0, t1, dots, bg="", cam=(1.0, 1.06), label=None, ping=None, lbl_col=RED):
    """the Ortungsgerät big in your hand. dots: [(name, x, y)] (radar local coords, centre 0 -60, radius 96;
    up = in front of you, down = behind you). ping: list of beep times. Returns (sid, p)."""
    p = uid("tk")
    dev = C.tracker(p, dots=tuple(dots))
    lab = ""
    if label:
        lab = (f'<g id="{p}lb" opacity="0"><rect x="290" y="300" width="520" height="96" rx="16" fill="#0b0c10" opacity=".9" stroke="{lbl_col}" stroke-width="5"/>'
               f'<text x="550" y="364" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="{lbl_col}">{label}</text></g>')
    inner = ((bg or f'<rect width="{W}" height="{H}" fill="#070a10"/>' + Fo.fog_bands(3, 300, 1700, 6, 0.08))
             + '<rect width="1080" height="1920" fill="#000" opacity=".35"/>'
             + f'<circle cx="540" cy="820" r="520" fill="url(#redglow)" opacity=".18"/>'
             + f'<g id="{p}all"><g transform="translate(540,1000) scale(3)">{dev}</g>{K.hand_from_bottom(540, 1720, 1.0)}</g>'
             + lab + VIGN)
    sid = scene(t0, t1, inner, cam=cam, origin="50% 45%", bg="#070a10")
    n = max(0, int((t1 - t0) / 1.1) - 1)
    tween(t0, f"#{p}sw", 1.1, ease="none", frm={"rotation": 0, "svgOrigin": "0 -60"}, rotation=360, repeat=n)
    loop(t0, t1, f"#{p}all", 1.8, {"rotation": -1.2, "svgOrigin": "540 1900"}, {"rotation": 1.2})
    for name, _, _ in dots:
        at(t0, f"#{p}{name}", opacity=0)
    for tb in (ping or []):
        at(tb, f"#{p}led", attr={"fill": "#ffd0d0"}); at(tb + 0.12, f"#{p}led", attr={"fill": RED})
        TICKS.append((tb, "beep"))
    return sid, p


def dot_on(p, name, t, pulse_until=None):
    tween(t, f"#{p}{name}", 0.25, ease="back.out(3)", frm={"opacity": 0, "scale": 2.2, "transformOrigin": "50% 50%"}, opacity=1, scale=1)
    if pulse_until:
        loop(t + 0.3, pulse_until, f"#{p}{name}", 0.45, {"opacity": 1}, {"opacity": 0.45})


def big_text(gid, lines, y0=240, fs=84, gap=None):
    """headline in the series look: white, one red word, black stroke. lines: [(text, red_word or None)]"""
    gap = gap or int(fs * 1.12)
    o = [f'<g id="{gid}" font-family="Montserrat" font-weight="900" text-anchor="middle">']
    for k, (txt, red) in enumerate(lines):
        body = txt.replace(red, f'<tspan fill="{RED}">{red}</tspan>') if red else txt
        o.append(f'<text id="{gid}{k}" x="540" y="{y0 + k*gap}" font-size="{fs}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">{body}</text>')
    return "".join(o) + "</g>"


def pop(sel, t, origin="540 300", s0=1.7):
    tween(t, sel, 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": s0, "svgOrigin": origin}, opacity=1, scale=1)


def stamp(gid, txt, cy, col=RED, fs=74, w=None, rot=-7):
    w = w or int(len(txt) * fs * 0.66 + 60)
    return (f'<g id="{gid}" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<rect x="{540 - w/2:.0f}" y="{cy - fs*0.75:.0f}" width="{w}" height="{fs*1.45:.0f}" rx="12" fill="#000" fill-opacity=".55" stroke="{col}" stroke-width="10" transform="rotate({rot} 540 {cy})"/>'
            f'<text x="540" y="{cy + fs*0.36:.0f}" font-size="{fs}" fill="{col}" transform="rotate({rot} 540 {cy})">{txt}</text></g>')


def stamp_in(gid, t, cy, sid=None):
    tween(t, f"#{gid}", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 2.2, "svgOrigin": f"540 {cy}"}, opacity=1, scale=1)
    if sid:
        shake(f"#{sid}c", t + 0.02, 16)
    TICKS.append((t, "stamp"))


# ================================================================= 1  corridor, 03:17
def b_corridor_317():
    t0, t1 = 0.0, 3.0
    beat("corridor_317", t0, t1)
    clk = (f'<g id="ck0" opacity="0">{K.monitor(240, 330, 600, 330, "", "ckm")}'
           f'<text id="ckt" x="540" y="575" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="190" fill="{GREEN}">03:17</text>'
           f'<text x="790" y="420" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="{GREEN}">AM</text>'
           f'<text x="540" y="640" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" letter-spacing="3" fill="{GREEN}" opacity=".8">LABOR B-7 · SEKTOR 03</text></g>')
    sid = scene(t0, t1, K.corridor("c0", dark=0.35) + clk + VIGN, cam=(1.0, 1.12), origin="50% 45%", ease="sine.inOut")
    tween(0.2, "#ck0", 0.6, ease="power2.out", frm={"opacity": 0}, opacity=1)
    flicker(f"#{sid} .clt", 1.5, [(0, 0.15), (0.06, 0.85), (0.12, 0.1), (0.2, 0.85)])
    for tg in (1.05, 2.2):
        at(tg, "#ckt", x=-10, skewX=-10); at(tg + 0.06, "#ckt", x=8, skewX=6); at(tg + 0.12, "#ckt", x=0, skewX=0)
        TICKS.append((tg, "glitch"))
    loop(t0, t1, f"#{sid} .camled", 0.5, {"opacity": 0.2}, {"opacity": 1}, ease="steps(1)")


# ================================================================= 2  alarm: EIN MONSTER BRICHT AUS.
def b_alarm_hook():
    t0, t1 = 3.0, 5.6
    beat("alarm_hook", t0, t1)
    inner = (K.corridor("c1") + f'<rect id="alr" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
             + big_text("ah", [("EIN MONSTER", "MONSTER"), ("BRICHT AUS.", "AUS.")], y0=860, fs=104) + VIGN)
    sid = scene(t0, t1, inner, cam=(1.06, 1.0), ease="power2.out")
    t = t0
    while t < t1 - 0.1:
        at(t, "#alr", opacity=0.6); at(t, f"#{sid} .bcn", opacity=1)
        at(t + 0.3, "#alr", opacity=0.12); at(t + 0.3, f"#{sid} .bcn", opacity=0.3)
        t += 0.6
    pop("#ah0", 3.32, "540 860"); pop("#ah1", 3.95, "540 976", 1.9)
    shake(f"#{sid}c", 3.32, 14); shake(f"#{sid}c", 3.95, 20)
    TICKS.extend([(3.32, "boom"), (3.95, "boom")])


# ================================================================= 3  DU KANNST JETZT SCHON AUFGEBEN.
def b_give_up():
    t0, t1 = 5.6, 8.1
    beat("give_up", t0, t1)
    l1, l2 = T1(0.081), T1(0.841)

    def gtext(gid, y, fs, txt, red_word=None):
        body = txt.replace(red_word, f'<tspan fill="{RED}">{red_word}</tspan>') if red_word else txt
        return (f'<g id="{gid}" data-layout-allow-overlap opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
                f'<text id="{gid}c" x="540" y="{y}" font-size="{fs}" fill="#2ef0ff" opacity=".75">{txt}</text>'
                f'<text id="{gid}r" x="540" y="{y}" font-size="{fs}" fill="#ff1030" opacity=".8">{txt}</text>'
                f'<text id="{gid}m" x="540" y="{y}" font-size="{fs}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">{body}</text></g>')
    domes = "".join(f'<path d="{K.dome_shape(180 + i*240, 1160, 200, 360)}" fill="#000" opacity=".75" stroke="{RED}" stroke-width="5"/>' for i in range(4))
    inner = (f'<rect width="{W}" height="{H}" fill="#07060a"/><circle cx="540" cy="900" r="980" fill="url(#redglow)" opacity=".35"/>'
             + domes + f'<g transform="translate(540,1300)">{K.beacon(0, 0, 34)}</g>'
             + f'<g>{gtext("gu1", 640, 76, "DU KANNST JETZT")}{gtext("gu2", 740, 86, "SCHON AUFGEBEN.", "AUFGEBEN.")}</g>'
             + f'<g id="gubar" opacity="0"><rect x="0" y="600" width="1080" height="18" fill="#2ef0ff" opacity=".35"/><rect x="0" y="760" width="1080" height="10" fill="{RED}" opacity=".5"/></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.15), origin="50% 40%", bg="#07060a", ease="power1.in")
    loop(t0, t1, f"#{sid} .bcn", 0.5, {"opacity": 0.3}, {"opacity": 1})
    for gid, tt in (("gu1", l1), ("gu2", l2)):
        at(tt, f"#{gid}", opacity=1)
        tween(tt, f"#{gid}", 0.18, ease="back.out(3)", frm={"scale": 1.5, "svgOrigin": "540 700"}, scale=1)
        shake(f"#{sid}c", tt, 18, 8)
        TICKS.extend([(tt, "boom"), (tt, "glitch")])
    rng = random.Random(21)
    t = l1
    while t < t1 - 0.1:
        for gid in ("gu1", "gu2"):
            dx = rng.choice((4, 7, 10, 14))
            at(t, f"#{gid}c", x=-dx, y=rng.randint(-3, 3)); at(t, f"#{gid}r", x=dx, y=rng.randint(-3, 3))
            at(t, f"#{gid}m", x=rng.choice((0, 0, 0, -5, 5)), skewX=rng.choice((0, 0, 0, -8, 8)))
        if rng.random() < 0.3:
            at(t, "#gubar", opacity=1, y=rng.randint(-150, 150)); TICKS.append((t, "glitch"))
        else:
            at(t, "#gubar", opacity=0)
        t = round(t + 0.07, 3)
    tween(t1 - 0.2, f"#{sid}", 0.2, ease="power2.in", opacity=0)


# ================================================================= 4  CHOOSE YOUR MONSTER (swipe through the 4 domes, then roulette)
SW_GAP, SW_W, SW_H, SW_BASE = 760, 560, 900, 1300
SWIPES = [(8.95, 1), (9.75, 2), (10.55, 3)]
SEL_W0, SEL_LAND, SEL_W1 = 11.45, 13.75, 14.05
M_PICK = U.LAB_ORDER.index(MON)


def b_select_monster():
    t0 = 8.1
    beat("select_monster", t0, 15.9)
    # --- swipe
    strip = [K.lab_wall(-800, SW_GAP * 4 + 800, SW_BASE + 40, seed=3)]
    for i, k in enumerate(U.LAB_ORDER):
        cx = 540 + i * SW_GAP
        d = U.MONSTERS[k]
        strip.append(K.plate(cx, 330, f"KUPPEL {d['id']}", "#e8ebf2", 30))
        strip.append(K.dome(f"sd{i}", k, f"sm{i}", cx, SW_BASE, SW_W, SW_H, eyes=True))
        strip.append(f'<text x="{cx}" y="{SW_BASE + 150}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="{d["accent"]}" stroke="#000" stroke-width="6" paint-order="stroke">{d["name"]}</text>'
                     + "".join(f'<text x="{cx}" y="{SW_BASE + 215 + j*48}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="36" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">{ln}</text>'
                               for j, ln in enumerate(K.wrap_words(d["ability"].rstrip("."), 26) if hasattr(K, "wrap_words") else [d["ability"]])))
    dots = "".join(f'<circle id="dt{i}" cx="{540 + (i - 1.5) * 36}" cy="1790" r="10" fill="#5a5e6e"/>' for i in range(4))
    inner = (f'<rect width="{W}" height="{H}" fill="{K.LAB_WALL}"/><g id="strip">{"".join(strip)}</g>'
             + f'<g font-family="Montserrat" font-weight="900" text-anchor="middle" id="cym">'
             f'<text x="540" y="170" font-size="66" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">CHOOSE YOUR <tspan fill="{RED}">MONSTER</tspan></text>'
             f'<text x="540" y="226" font-size="30" font-weight="800" letter-spacing="3" fill="#9aa0b0">WÄHLE DEIN MONSTER · NUR EINMAL</text></g>'
             + dots + f'<g id="fing" opacity="0"><circle r="46" fill="#fff" opacity=".25"/><circle r="26" fill="#fff" opacity=".75"/></g>'
             + f'<text x="90" y="900" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="80" fill="#fff" opacity=".5">‹</text>'
             f'<text x="990" y="900" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="80" fill="#fff" opacity=".5">›</text>' + VIGN)
    sid = scene(t0, SEL_W0, inner, cam=None, bg="#07070b")
    tween(t0, "#cym", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": -60}, opacity=1, y=0)
    tween(t0, "#strip", 0.5, ease="power3.out", frm={"x": 500}, x=0)
    at(t0, "#dt0", attr={"fill": RED, "r": 13})
    TICKS.append((t0, "whoosh"))
    for i, k in enumerate(U.LAB_ORDER):
        K.monster_life(k, f"sm{i}", t0, SEL_W0, seed=11 + i)
    for ts, i in SWIPES:
        tween(ts, "#strip", 0.42, ease="power3.inOut", x=-i * SW_GAP)
        tween(ts - 0.05, "#fing", 0.47, ease="power2.inOut", frm={"opacity": 0.9, "x": 840, "y": 1000}, x=240, y=980)
        at(ts + 0.47, "#fing", opacity=0)
        at(ts + 0.1, f"#dt{i-1}", attr={"fill": "#5a5e6e", "r": 10}); at(ts + 0.36, f"#dt{i}", attr={"fill": RED, "r": 13})
        TICKS.extend([(ts, "whoosh"), (ts + 0.38, "soft")])
    tween(SEL_W0 - 0.35, "#strip", 0.35, ease="power2.in", scale=0.45, x=-1.5 * SW_GAP * 0.45 + 300, svgOrigin="540 960", opacity=0)
    # --- wide: all four, roulette
    prefix, ip = "mc", "mi"
    domes, entries, pids, centers = [], [], [], []
    LX = [140, 407, 673, 940]
    for i, k in enumerate(U.LAB_ORDER):
        d = U.MONSTERS[k]
        domes.append(K.dome(f"{prefix}{i}", k, f"{prefix}a{i}", LX[i], 1060, 228, 560, eyes=True, name=d["name"].replace("THE ", ""), sel=True))
        domes.append(f'<text x="{LX[i]}" y="{1060 + 118}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="22" letter-spacing="2" fill="#9aa0b0">ID {d["id"]}</text>')
        entries.append((d["name"], f"ID {d['id']} · STATUS: EINGESCHLOSSEN", d["ability"], d["accent"]))
        pids.append((k, f"{prefix}a{i}"))
        centers.append(f"{LX[i]} {1060 - 280}")
    K.CENTERS[prefix] = centers
    inner = (K.lab_wall(0, 1080, 1200, seed=5) + '<rect width="1080" height="1920" fill="#000" opacity=".45"/>'
             + f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="200" font-size="66" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">CHOOSE YOUR <tspan fill="{RED}">MONSTER</tspan></text>'
             f'<text x="540" y="256" font-size="30" font-weight="800" letter-spacing="3" fill="#9aa0b0">ES JAGT DICH DIE GANZE NACHT</text></g>'
             + "".join(domes) + K.info_panel(ip, entries, y0=1290) + VIGN)
    sid = scene(SEL_W0, SEL_W1, inner, cam=(1.0, 1.03), bg="#07070b")
    for i in range(4):
        at(SEL_W0, f"#{prefix}{i}dm", opacity=K.DIM[prefix] * 0.6)
        tween(SEL_W0 + i * 0.05, f"#{prefix}{i}", 0.35, ease="back.out(1.4)", frm={"y": 500, "opacity": 0}, y=0, opacity=1)
    for k, p in pids:
        K.monster_life(k, p, SEL_W0, SEL_W1, seed=len(k))
    land = K.run_selection(prefix, ip, SEL_W0 + 0.4, SEL_LAND, M_PICK, steps=12)
    flash(land, RED, 0.35, 0.3); shake(f"#{sid}c", land, 14)
    for i in range(4):
        if i != M_PICK:
            tween(land + 0.08, f"#{prefix}{i}", 0.2, ease="power2.in", opacity=0.15)
    TICKS.append((land, "land"))
    # --- confirm: chosen once, stored
    t0c, t1c = SEL_W1, 15.9
    tn = T1(5.2)
    rays = "".join(f'<path d="M540,900 L{540 + 1600*math.cos(a):.0f},{900 + 1600*math.sin(a):.0f} L{540 + 1600*math.cos(a + 0.12):.0f},{900 + 1600*math.sin(a + 0.12):.0f}z" fill="{RED}" opacity=".07"/>'
                   for a in [k * math.pi / 9 for k in range(18)])
    # Monster Memory: kurze Forschungsakte (Stand vor der Folge – bei der ersten Begegnung fast alles gesperrt)
    rows = MEM_CARD[1:]
    fy = 300
    card = [f'<g id="mcard" opacity="0"><rect x="70" y="{fy}" width="940" height="{86 + len(rows)*50}" rx="10" fill="#0b0c10" fill-opacity=".93" stroke="{RED}" stroke-width="5"/>'
            f'<rect x="70" y="{fy}" width="940" height="62" rx="10" fill="{RED}"/>'
            f'<text x="98" y="{fy + 44}" font-family="Montserrat" font-weight="900" font-size="34" letter-spacing="4" fill="#000">{MEM_CARD[0][0]}</text>'
            f'<text x="982" y="{fy + 44}" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="26" fill="#000">FILE {M["id"]}</text>']
    for k, (lab, val) in enumerate(rows):
        y = fy + 112 + k * 50
        unk = val in ("UNKNOWN", "???")
        col = RED if unk else ("#fff" if lab != "SUBJECT" else RED)
        card.append(f'<g id="mr{k}" opacity="0"><text x="102" y="{y}" font-family="\'Special Elite\'" font-size="30" fill="#8a90a0">{lab}:</text>'
                    f'<text x="420" y="{y}" font-family="Montserrat" font-weight="900" font-size="34" fill="{col}">{val}</text></g>')
    card.append('</g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#060508"/><circle cx="540" cy="1100" r="950" fill="url(#redglow)" opacity=".55"/><g id="cfr">{rays}</g>'
             f'<g id="cfm"><g transform="translate(540,1830) scale(0.72)">{C.monster(MON, "cfH", eyes=True)}</g></g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="cfn" x="540" y="228" font-size="96" fill="{RED}" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">{M["name"]}</text></g>'
             + "".join(card) + stamp("cfs", "GEWÄHLT", 1420) + VIGN)
    sid = scene(t0c, t1c, inner, cam=(1.0, 1.05), origin="50% 30%", bg="#060508")
    tween(t0c, "#cfm", 0.45, ease="back.out(1.6)", frm={"scale": 0.42, "y": -260, "opacity": 0.3, "svgOrigin": "540 1830"}, scale=1, y=0, opacity=1)
    tween(t0c, "#cfr", t1c - t0c, ease="none", frm={"rotation": 0, "svgOrigin": "540 1100"}, rotation=25)
    pop("#cfn", tn, "540 200", 1.8)
    tc = tn + 0.15
    tween(tc, "#mcard", 0.15, ease="power2.out", frm={"opacity": 0, "scaleY": 0.05, "svgOrigin": "540 300"}, opacity=1, scaleY=1)
    for k in range(len(rows)):
        tc_k = tc + 0.15 + k * 0.06
        at(tc_k, f"#mr{k}", opacity=1)
        if k % 2 == 0:
            TICKS.append((tc_k, "type"))
    tl = tc + 0.15 + len(rows) * 0.06
    loop(tl, t1c - 0.2, "#mr5 text:last-child", 0.25, {"opacity": 1}, {"opacity": 0.35}, ease="steps(1)")   # ??? blinkt
    stamp_in("cfs", tl + 0.05, 1420, sid)
    # Akte schließt sich glitchend, dann beginnt die Geschichte
    for k, dx in enumerate((14, -18, 10, 0)):
        at(t1c - 0.24 + k * 0.05, "#mcard", x=dx)
    tween(t1c - 0.12, "#mcard", 0.1, ease="power2.in", scaleY=0.02, opacity=0, svgOrigin="540 520")
    K.monster_life(MON, "cfH", t0c, t1c, seed=4)
    TICKS.extend([(t0c, "whoosh"), (tn, "boom")])


# ================================================================= 5  breakout of the chosen dome
BRK_CRACK, BRK_SHATTER = 16.15, 16.95


def b_breakout():
    t0, t1 = 15.9, 20.0
    beat("breakout", t0, t1)
    cx, base, w, h = 540, 1400, 640, 1040
    d = U.MONSTERS[MON]
    hall = [K.lab_wall(-400, 1480, base, seed=8)]
    for side, k in ((-1, U.LAB_ORDER[M_PICK - 1]), (1, U.LAB_ORDER[(M_PICK + 1) % 4])):
        hall.append(K.dome(f"bx{side + 1}", k, f"bxm{side + 1}", cx + side * 760, base, w, h, eyes=True))
    hall.append(K.plate(cx, 290, f"KUPPEL {d['id']} · {d['name']}", RED, 32))
    hall.append(K.dome("bd", MON, "bdm", cx, base, w, h, eyes=True))
    shd, _ = K.shards("bd", cx, base - h * 0.55)
    smoke = "".join(f'<circle cx="{cx + dx}" cy="{base - dy}" r="{r}" fill="#8f95a3"/>' for dx, dy, r in
                    ((-200, 60, 70), (190, 70, 76), (-60, 40, 64), (80, 50, 70), (-250, 220, 52), (250, 250, 52)))
    inner = (f'<g id="bzg">{"".join(hall)}{shd}<g id="bdsm" opacity="0">{smoke}</g></g>'
             f'<rect id="balr" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
             + f'<g id="bwarn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="40" y="380" width="1000" height="150" rx="16" fill="#120406" stroke="{RED}" stroke-width="8"/>'
             f'<text x="540" y="450" font-size="56" fill="{RED}">WARNUNG</text>'
             f'<text x="540" y="504" font-size="30" fill="#fff" letter-spacing="2">KUPPEL {d["id"]} · EINDÄMMUNG VERLETZT</text></g>' + VIGN)
    sid = scene(t0, 18.1, inner, cam=None, bg="#060609")
    for k in ("bxm0", "bxm2"):
        at(t0, f"#{k.replace('m', '')}dm", opacity=0.55)
    K.monster_life(U.LAB_ORDER[M_PICK - 1], "bxm0", t0, 18.1, seed=2)
    K.monster_life(U.LAB_ORDER[(M_PICK + 1) % 4], "bxm2", t0, 18.1, seed=3)
    K.monster_life(MON, "bdm", t0, BRK_CRACK, seed=5)
    tween(t0, "#bzg", 0.5, ease="power2.out", frm={"scale": 0.8, "svgOrigin": "540 1000"}, scale=1)
    tween(BRK_CRACK, "#bdck", 0.12, ease="power3.out", attr={"stroke-dashoffset": h * 1.6 * 0.6})
    tween(BRK_CRACK + 0.4, "#bdck", 0.12, ease="power3.out", attr={"stroke-dashoffset": 0})
    shake("#bdin", BRK_CRACK, 14, 8)
    tween(BRK_CRACK, f"#bdmhd", 0.3, ease="power3.out", rotation=6, svgOrigin=_o(MPV["hd"]))
    tween(BRK_CRACK + 0.1, f"#bdmal", 0.3, ease="power2.out", rotation=25, svgOrigin=_o(MPV["al"]))
    tween(BRK_CRACK + 0.1, f"#bdmar", 0.3, ease="power2.out", rotation=-25, svgOrigin=_o(MPV["ar"]))
    TICKS.extend([(BRK_CRACK, "glass"), (BRK_CRACK + 0.4, "glass")])
    at(BRK_SHATTER, "#bdgl", opacity=0); at(BRK_SHATTER, "#bdck", opacity=0); at(BRK_SHATTER, "#bdsh", opacity=1)
    rng = random.Random(8)
    for k in range(18):
        a = 2 * math.pi * k / 18
        dd = rng.uniform(500, 900)
        tween(BRK_SHATTER, f"#bds{k}", 0.8, ease="power2.out", x=round(math.cos(a) * dd), y=round(math.sin(a) * dd * 0.9 + 200),
              rotation=rng.randint(-300, 300), svgOrigin=f"{cx} {base - h*0.55:.0f}", opacity=0)
    tween(BRK_SHATTER, "#bdsm", 0.15, ease="power2.out", frm={"opacity": 0, "scale": 0.6, "svgOrigin": f"{cx} {base - 400}"}, opacity=0.6, scale=1)
    tween(BRK_SHATTER + 0.35, "#bdsm", 0.7, ease="power1.in", scale=1.5, opacity=0, svgOrigin=f"{cx} {base - 400}")
    flash(BRK_SHATTER, "#fff", 0.95, 0.35); flash(BRK_SHATTER + 0.05, RED, 0.5, 0.5)
    shake(f"#{sid}c", BRK_SHATTER, 30, 12)
    tween(BRK_SHATTER + 0.2, "#bdm", 0.9, ease="power2.out", frm={"scale": 1, "svgOrigin": f"{cx} {base}"}, scale=1.25, y=120)
    tween(BRK_SHATTER + 0.3, "#bdmll", 0.35, ease="steps(3)", rotation=-14, svgOrigin=_o(MPV["ll"]), yoyo=True, repeat=1)
    tween(BRK_SHATTER + 0.6, "#bdmlr", 0.35, ease="steps(3)", rotation=14, svgOrigin=_o(MPV["lr"]), yoyo=True, repeat=1)
    t = BRK_SHATTER + 0.1
    while t < 18.1:
        at(t, "#balr", opacity=0.55); at(t, "#bwarn", opacity=1)
        at(t + 0.28, "#balr", opacity=0.1); at(t + 0.28, "#bwarn", opacity=0.3)
        t += 0.56
    TICKS.extend([(BRK_SHATTER, "land")])
    # he has seen you: your face, he stands far back in the corridor and turns his head
    hp, hh = hero(880, 2300, 1.9, "fear", item=False)
    fp, fw = faceless_at(540, K.BW_Y1 + 10, K.depth_scale(K.BW_Y1 + 10, 1330, 0.8))
    sid = scene(18.1, 19.4, K.corridor("c18", dark=0.25, extra_back=fw) + hh + VIGN, cam=(1.0, 1.08), origin="50% 60%")
    tween(18.1, f"#{fp}hd", 0.6, ease="power3.out", rotation=-12, svgOrigin=_o(MPV["hd"]))
    loop(18.1, 19.4, f"#{fp}ey .glow", 0.4, {"opacity": 0.2}, {"opacity": 0.8})
    K.expr(hp, wt("gesehen", 18.0), "shock")
    K.tremble(hp, 18.6, 19.35, 3)
    TICKS.append((wt("gesehen", 18.0), "beat"))
    # LAUF!
    hp, hh = hero(540, 1980, 1.55, "shock", item=False)
    lines = "".join(f'<rect class="spd" x="{x}" y="{y}" width="6" height="{l}" fill="#fff" opacity=".25"/>' for x, y, l in
                    ((60, 300, 260), (180, 900, 340), (920, 420, 300), (1010, 1100, 280), (120, 1400, 240), (980, 1500, 300)))
    sid = scene(19.4, t1, K.corridor("c19", dark=0.15) + lines + hh + big_text("lf", [("LAUF!", "LAUF!")], 760, 150) + VIGN, cam=(1.06, 1.12))
    K.walk(hp, 19.4, t1, 0, step=0.18, run=True)
    loop(19.4, t1, f"#{sid} .spd", 0.12, {"y": -200}, {"y": 300}, ease="none")
    pop("#lf0", wt("lauf", 19.0), "540 720", 2.2)
    shake(f"#{sid}c", wt("lauf", 19.0), 20, 10)
    TICKS.append((wt("lauf", 19.0), "boom"))


# ================================================================= 6  run to the emergency exit, emergency locker
def locker(lid, cx, top, open_=False):
    o = [f'<g id="{lid}"><rect x="{cx - 170}" y="{top}" width="340" height="560" rx="10" fill="#8a1c22" stroke="{INK}" stroke-width="8"/>'
         f'<rect x="{cx - 150}" y="{top + 30}" width="300" height="500" fill="#1a0c0e"/>']
    for k, it in enumerate(U.ITEM_ORDER):
        x, y = cx - 70 + (k % 2) * 140, top + 140 + (k // 2) * 230
        o.append(f'<g transform="translate({x},{y}) scale(.28)">{C.item(it, f"{lid}i{k}")}</g>')
    o.append(f'<g id="{lid}dr"><rect x="{cx - 150}" y="{top + 30}" width="300" height="500" fill="#a5232b" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{cx - 120}" y="{top + 70}" width="240" height="60" rx="6" fill="#fff"/>'
             f'<text x="{cx}" y="{top + 112}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="#a5232b">NOTFALLSCHRANK</text>'
             f'<rect x="{cx + 100}" y="{top + 260}" width="20" height="80" rx="6" fill="#d9d2c0" stroke="{INK}" stroke-width="4"/>'
             + "".join(f'<path d="M{cx - 120},{top + 400 + j*30} H{cx + 80}" stroke="#7a1a20" stroke-width="8"/>' for j in range(3)) + '</g></g>')
    return "".join(o)


def b_run_to_exit():
    t0, t1 = 20.0, 23.6
    beat("run_to_exit", t0, t1)
    hp, hh = hero(540, 1560, K.depth_scale(1560), "shock", item=False)
    sid = scene(t0, 21.4, K.corridor("c20", sign="NOTAUSGANG →") + f'<g id="w{hp}">{hh}</g>' + VIGN, cam=(1.0, 1.08))
    K.walk(hp, t0, 21.4, 0, step=0.2, run=True)
    tween(t0, f"#w{hp}", 1.4, ease="none", frm={"scale": 1, "svgOrigin": "540 1560"}, scale=1.3, y=120)
    loop(t0, 21.4, f"#{sid} .bcn", 0.4, {"opacity": 0.3}, {"opacity": 1})
    # exit door + locker
    wall = (K.lab_wall(0, 1080, 1480, seed=21)
            + f'<rect x="80" y="560" width="420" height="920" fill="#3a3f4c" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="80" y="1000" width="420" height="40" fill="#8a909e" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="110" y="440" width="360" height="80" rx="8" fill="#0b2a18" stroke="{INK}" stroke-width="6"/>'
            f'<text x="290" y="494" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="42" fill="{GREEN}">NOTAUSGANG</text>'
            f'<circle cx="290" cy="480" r="220" fill="url(#fgreen)" opacity=".35"/>'
            + locker("lk", 800, 760) + f'<g transform="translate(800,620)">{K.beacon(0, 0, 26)}</g>')
    hp2, hh2 = hero(-120, 1740, 0.95, "fear", item=False)
    sid = scene(21.4, t1, wall + f'<g id="w{hp2}">{hh2}</g>' + VIGN, cam=(1.0, 1.06))
    loop(21.4, t1, f"#{sid} .bcn", 0.4, {"opacity": 0.3}, {"opacity": 1})
    K.walk(hp2, 21.4, 22.4, 600, step=0.2, run=True)
    K.look(hp2, 22.5, 26)
    tlk = wt("zeit", 21.0)
    tween(tlk, "#lkdr", 0.3, ease="power2.out", scaleX=0.08, svgOrigin="650 1050")
    TICKS.extend([(21.5, "beat"), (tlk, "stamp")])
    for k in range(4):
        tween(tlk + 0.2 + k * 0.08, f"#lki{k}", 0.25, ease="back.out(3)", frm={"scale": 0.6, "transformOrigin": "50% 50%"}, scale=1)


# ================================================================= 7  CHOOSE YOUR ITEM (one time)
CAR_GAP, CW2, CH2, CAR_Y = 700, 600, 840, 430
I_PICK = U.ITEM_ORDER.index(ITEM)
ITEM_SWIPES = [(25.85, 1), (26.6, 2), (27.35, 3)][:I_PICK] if I_PICK else []
ITEM_LAND = 28.15


def item_card(i, k):
    cx = 540 + i * CAR_GAP
    x, y = cx - CW2 / 2, CAR_Y
    d = U.ITEMS[k]
    cid = f"ic{i}"
    return (f'<g id="{cid}"><rect id="{cid}gw" x="{x-30}" y="{y-30}" width="{CW2+60}" height="{CH2+60}" rx="34" fill="url(#cardglow)" opacity="0"/>'
            f'<clipPath id="{cid}cp"><rect x="{x}" y="{y}" width="{CW2}" height="{CH2}" rx="22"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{CW2}" height="{CH2}" rx="22" fill="url(#cardbg)"/>'
            f'<g clip-path="url(#{cid}cp)"><rect x="{x}" y="{y + 330}" width="{CW2}" height="300" fill="{d["accent"]}" opacity=".08"/>'
            f'<g transform="translate({cx},{y + 330}) scale(1.05)">{C.item(k, f"ica{i}")}</g>'
            f'<rect x="{x}" y="{y + 620}" width="{CW2}" height="220" fill="#07070b" opacity=".93"/></g>'
            f'<text x="{cx}" y="{y + 690}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{52 if len(d["name"]) <= 14 else 44}" fill="{d["accent"]}">{d["name"]}</text>'
            + "".join(f'<text x="{cx}" y="{y + 752 + j * 44}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#fff">{ln}</text>'
                      for j, ln in enumerate(K.wrap_words(d["tag"], 24) if hasattr(K, "wrap_words") else [d["tag"]]))
            + f'<rect x="{x}" y="{y}" width="{CW2}" height="{CH2}" rx="22" fill="none" stroke="#2d2f3c" stroke-width="5"/>'
            f'<g id="{cid}hl" opacity="0"><rect x="{x-8}" y="{y-8}" width="{CW2+16}" height="{CH2+16}" rx="28" fill="none" stroke="{RED}" stroke-width="26" opacity=".25"/>'
            f'<rect x="{x-6}" y="{y-6}" width="{CW2+12}" height="{CH2+12}" rx="27" fill="none" stroke="{RED}" stroke-width="10"/></g></g>')


def b_select_item():
    t0, t1 = 23.6, 31.4
    beat("select_item", t0, t1)
    cards = "".join(item_card(i, k) for i, k in enumerate(U.ITEM_ORDER))
    dots = "".join(f'<circle id="idt{i}" cx="{540 + (i - 1.5) * 36}" cy="1330" r="10" fill="#5a5e6e"/>' for i in range(4))
    fp, fw = faceless_at(980, 1650, 0.55)
    inner = (K.lab_wall(0, 1080, 1480, seed=9) + '<rect width="1080" height="1920" fill="#000" opacity=".55"/>'
             + f'<circle cx="540" cy="900" r="900" fill="url(#redglow)" opacity=".22"/><g id="icbk" opacity=".35">{fw}</g>'
             + f'<g id="icti" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="200" font-size="66" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">CHOOSE YOUR <tspan fill="{RED}">ITEM</tspan></text>'
             f'<text x="540" y="256" font-size="30" font-weight="800" letter-spacing="3" fill="#9aa0b0">NUR EINS · KEIN ZURÜCK</text></g>'
             f'<g id="icrow"><g id="icstrip">{cards}</g></g><g id="icui" opacity="0">{dots}'
             f'<g id="ifing" opacity="0"><circle r="46" fill="#fff" opacity=".25"/><circle r="26" fill="#fff" opacity=".75"/></g></g>'
             + stamp("icst", "GEWÄHLT", 1450) + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#07070b")
    K.monster_life(MON, fp, t0, t1, seed=9)
    tween(t0 + 0.1, "#icti", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": -60}, opacity=1, y=0)
    tween(t0 + 0.15, "#icrow", 0.55, ease="back.out(1.3)", frm={"y": 1500}, y=0)
    tween(t0 + 0.5, "#icui", 0.3, frm={"opacity": 0}, opacity=1)
    TICKS.extend([(t0 + 0.05, "whoosh"), (t0 + 0.15, "rise")])
    at(t0, "#idt0", attr={"fill": RED, "r": 13}); at(t0 + 0.7, "#ic0hl", opacity=0.5)
    for i, k in enumerate(U.ITEM_ORDER):
        if k == "tracker":
            tween(t0, f"#ica{i}sw", 1.1, ease="none", frm={"rotation": 0, "svgOrigin": "0 -60"}, rotation=360, repeat=int((t1 - t0) / 1.1) - 1)
        elif k == "mirror":
            K.item_life("mirror", f"ica{i}", t0, t1)
        elif k == "flashlight":
            loop(t0, t1, f"#ica{i}bm", 0.9, {"opacity": 0.7}, {"opacity": 1})
        elif k == "keycard":
            loop(t0, t1, f"#ica{i}led", 0.5, {"opacity": 0.3}, {"opacity": 1}, ease="steps(1)")
    for ts, i in ITEM_SWIPES:
        tween(ts, "#icstrip", 0.42, ease="power3.inOut", x=-i * CAR_GAP)
        tween(ts - 0.05, "#ifing", 0.47, ease="power2.inOut", frm={"opacity": 0.9, "x": 860, "y": 1100}, x=240, y=1080)
        at(ts + 0.47, "#ifing", opacity=0)
        at(ts + 0.1, f"#ic{i-1}hl", opacity=0); at(ts + 0.36, f"#ic{i}hl", opacity=0.5)
        at(ts + 0.1, f"#idt{i-1}", attr={"fill": "#5a5e6e", "r": 10}); at(ts + 0.36, f"#idt{i}", attr={"fill": RED, "r": 13})
        TICKS.extend([(ts, "whoosh"), (ts + 0.38, "tick")])
    at(ITEM_LAND, f"#ic{I_PICK}hl", opacity=1); at(ITEM_LAND, f"#ic{I_PICK}gw", opacity=1)
    tween(ITEM_LAND, f"#ic{I_PICK}", 0.25, ease="back.out(3)", frm={"scale": 1.0, "svgOrigin": f"{540 + I_PICK*CAR_GAP} {CAR_Y + CH2/2}"}, scale=1.05)
    flash(ITEM_LAND, RED, 0.35, 0.3); shake(f"#{sid}c", ITEM_LAND, 14)
    TICKS.append((ITEM_LAND, "land"))
    stamp_in("icst", wt("ortungsgerät", 28.0) + 0.5, 1450, sid)
    TICKS.append((wt("zeigt", 28.0), "beep"))
    # the monster is closer behind the cards: no time
    tween(29.6, "#icbk", 1.5, ease="power2.in", opacity=0.75, x=-260, scale=1.4, svgOrigin="980 1650")
    flash(t1 - 0.15, COLD, 0.85, 0.4)


# ================================================================= 8  forest arrival (main world begins)
def b_forest_arrival():
    t0, t1 = 31.4, 37.8
    beat("forest_arrival", t0, t1)
    # the exit door from outside: bursts open, you stumble out
    hp, hh = hero(540, 1520, 0.62, "shock")
    sid, p = forest_scene(t0, 33.3, Fo.bunker(540, 1480, 0.95, open_=True, did="bk1") + f'<g id="w{hp}" opacity="0">{hh}</g>', seed=2, cam=(1.0, 1.05))
    tween(t0 + 0.05, "#bk1dr", 0.25, ease="power3.out", frm={"scaleX": 1, "svgOrigin": "-90 0"}, scaleX=-0.15)
    flash(t0 + 0.05, COLD, 0.5, 0.4)
    at(t0 + 0.2, f"#w{hp}", opacity=1)
    tween(t0 + 0.2, f"#w{hp}", 1.6, ease="power1.out", frm={"scale": 1, "svgOrigin": "540 1520"}, scale=1.9, y=260)
    K.walk(hp, t0 + 0.2, 33.2, 0, step=0.2, run=True)
    loop(t0, 33.3, "#bk1lt", 0.5, {"opacity": 0.2}, {"opacity": 1})
    shake(f"#{sid}c", t0 + 0.05, 14)
    TICKS.extend([(t0 + 0.05, "boom")])
    # Wald. Nebel. Stille. – you walk down the forest path, slow; relief
    hp, hh = hero(540, 1720, 0.95, "fear")
    sid, p = forest_scene(33.3, t1, f'<g id="w{hp}">{hh}</g>', seed=3, cam=(1.12, 1.0), origin="50% 70%", fog_amp=90)
    K.walk(hp, 33.6, 35.6, 0, step=0.6)
    K.look(hp, wt("nebel", 33.0), -30); K.look(hp, wt("stille", 33.0), 30); K.look(hp, wt("stille", 33.0) + 0.5, 0)
    K.expr(hp, wt("geschafft", 35.0) - 0.3, "relief")
    rustle(f"#{p}b0", 35.0)
    TICKS.append((35.0, "rustle"))


# ================================================================= 9  the tracker beeps: he followed you
def b_item_ping():
    t0, t1 = 37.8, 41.9
    beat("item_ping", t0, t1)
    tp = wt("piept", 37.0)
    tdot = wt("punkt", 38.0)
    sid, p = tracker_close(t0, 40.7, [("d", 0, 10)], ping=[tp, tp + 0.5, tdot, tdot + 0.55, tdot + 1.0], label="HINTER DIR")
    dot_on(p, "d", tdot, 40.7)
    tween(tdot + 0.6, f"#{p}lb", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(tp, f"#{sid}c", 0.15, ease="power2.out", frm={"scale": 1.0}, scale=1.04, late=True)
    # wide: the bunker far behind, he steps out of the fog
    hp, hh = hero(540, 1980, 1.6, "shock")
    fp, fw = faceless_at(540, 1260, 0.34, extra='opacity=".85"')
    sid, p = forest_scene(40.7, t1, Fo.bunker(540, 1290, 0.38, did="bk2") + fw + f'<g id="w{hp}">{hh}</g>', seed=4, cam=(1.0, 1.1), origin="50% 55%")
    loop(40.7, t1, f"#{fp}ey .glow", 0.4, {"opacity": 0.2}, {"opacity": 0.9})
    tween(40.7, f"#{fp}hd", 1.0, ease="sine.inOut", rotation=-10, svgOrigin=_o(MPV["hd"]))
    K.look(hp, 40.75, -40)
    TICKS.append((40.75, "sting"))


# ================================================================= 10 the lure: someone calls your name
def b_lure():
    t0, t1 = 41.9, 48.5
    beat("lure", t0, t1)
    hp, hh = hero(620, 1760, 1.0, "fear")
    ghost = f'<g id="lrv" opacity="0"><g transform="translate(150,1380) scale(.45)">{Fo.mother_figure("lrm")}</g></g>'
    waves = "".join(f'<path class="lw" d="M{260 + k*50},{1000 - k*30} q30,{60 + k*30} 0,{120 + k*60}" stroke="#ffd0d0" stroke-width="6" fill="none" opacity="0"/>' for k in range(3))
    sid, p = forest_scene(t0, t1, ghost + waves + f'<g id="w{hp}">{hh}</g>', seed=6, cam=(1.0, 1.08), origin="40% 60%", fog_amp=120)
    tn = wt("namen", 41.0)
    K.look(hp, tn - 0.3, -40)
    K.expr(hp, tn, "shock")
    K.expr(hp, wt("mutter", 42.0), "unsure")
    for k, (a, b, f, kind) in enumerate(MOTHER):
        if kind == "call":
            for tt in (f + 0.24, f + 1.2, f + 2.5):
                tween(tt, f"#{sid} .lw", 0.8, ease="power1.out", frm={"opacity": 0.8, "x": 0}, opacity=0, x=-60, stagger=0.1)
    # BESONDERHEIT (Monster Memory), sichtbar statt nur Text: während SIE ruft, drückt sich ihr Gesicht
    # von innen gegen seinen leeren Kopf – eine Sekunde, dann wieder glatt.
    ti0, ti1 = 45.15, 45.98
    fi = (f'<rect width="{W}" height="{H}" fill="#07080b"/><circle cx="540" cy="760" r="900" fill="url(#redglow)" opacity=".18"/>'
          f'<g id="lfiz"><g transform="translate(540,900) scale(1.12)">{C.hollow_face("lfi", crack=False, imprint=True)}</g></g>'
          + Fo.fog_bands(31, 1200, 1900, 3, 0.25) + VIGN)
    overlay(ti0, ti1, svg(fi), z=5)
    at(ti0, "#lfipu", opacity=0); at(ti0, "#lfigw", opacity=0)
    tween(ti0, "#lfiz", ti1 - ti0, ease="none", frm={"scale": 1.0, "svgOrigin": "540 800"}, scale=1.08)
    tween(ti0 + 0.12, "#lfiim", 0.28, ease="power2.out", frm={"opacity": 0, "scale": 0.9, "svgOrigin": "0 0"}, opacity=1, scale=1.0)
    tween(ti1 - 0.3, "#lfiim", 0.26, ease="power2.in", opacity=0, scale=0.94, svgOrigin="0 0")
    shake("#lfiz", ti0 + 0.14, 6, 4)
    TICKS.extend([(ti0, "whoosh"), (ti0 + 0.12, "sting")])
    flicker("#lrv", 46.0, [(0, 0.35), (0.15, 0), (0.3, 0.25), (0.5, 0)])
    K.tremble(hp, 46.2, 48.4, 2)


# ================================================================= 11 the decision (A / B) – comes from episode.json, never random
def b_decision_lure():
    t0, t1 = 48.5, 53.8
    beat("decision_lure", t0, t1)
    tcd = 51.4
    pick = PATH
    res = ST.LURES[MON]["follow"] if pick == "A" else ST.TRUST[ITEM]
    card = (f'<rect width="{W}" height="{H}" fill="#000" opacity=".55"/>'
            f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text id="dq" x="540" y="430" font-size="88" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">WAS TUST DU?</text>'
            f'<g id="dA" opacity="0"><rect id="dAr" x="70" y="560" width="440" height="560" rx="24" fill="#120a0c" stroke="#5a5e6e" stroke-width="8"/>'
            f'<text x="290" y="680" font-size="110" fill="#ffd0d0">A</text>'
            f'<path d="M210,790 q40,60 0,120 M250,770 q60,80 0,160 M290,750 q80,100 0,200" stroke="#ffd0d0" stroke-width="10" fill="none"/>'
            f'<text x="290" y="1030" font-size="40" fill="#fff">DER STIMME</text><text x="290" y="1078" font-size="40" fill="#fff">FOLGEN</text></g>'
            f'<g id="dB" opacity="0"><rect id="dBr" x="570" y="560" width="440" height="560" rx="24" fill="#0a0c12" stroke="#5a5e6e" stroke-width="8"/>'
            f'<text x="790" y="680" font-size="110" fill="{I["accent"]}">B</text>'
            f'<g transform="translate(790,870) scale(.48)">{C.tracker("dbt")}</g>'
            f'<text x="790" y="1030" font-size="40" fill="#fff">DEM GERÄT</text><text x="790" y="1078" font-size="40" fill="#fff">VERTRAUEN</text></g>'
            + "".join(f'<text id="dc{k}" x="540" y="1290" font-size="120" fill="{RED}" opacity="0">{3 - k}</text>' for k in range(3))
            + '</g>' + stamp("dres", res, 1290, fs=56, rot=-4))
    hp, hh = hero(540, 1880, 0.9, "unsure")
    sid, p = forest_scene(t0, t1, f'<g opacity=".7">{hh}</g>' + card, seed=6, cam=(1.0, 1.04), fog_amp=40)
    pop("#dq", t0 + 0.1, "540 400")
    tween(wt("stimme", 48.6) - 0.1, "#dA", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -200}, opacity=1, x=0)
    tween(wt("gerät", 49.5) - 0.1, "#dB", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 200}, opacity=1, x=0)
    TICKS.extend([(t0 + 0.1, "boom"), (wt("stimme", 48.6), "whoosh"), (wt("gerät", 49.5), "whoosh")])
    for k in range(3):
        tt = tcd + k * 0.45
        at(tt, f"#dc{k}", opacity=1); at(tt + 0.42, f"#dc{k}", opacity=0)
        tween(tt, f"#dc{k}", 0.2, ease="back.out(3)", frm={"scale": 1.6, "svgOrigin": "540 1250"}, scale=1)
        TICKS.append((tt, "count"))
    tl = tcd + 1.4
    win, lose = ("dA", "dB") if pick == "A" else ("dB", "dA")
    at(tl, f"#{win}r", attr={"stroke": RED}); tween(tl, f"#{win}", 0.25, ease="back.out(3)", frm={"scale": 1, "svgOrigin": f"{290 if pick == 'A' else 790} 840"}, scale=1.08)
    tween(tl, f"#{lose}", 0.25, opacity=0.2)
    TICKS.append((tl, "count_hi"))
    stamp_in("dres", tl + 0.35, 1290, sid)


# ================================================================= B 12  see through the lure
def b_see_through_lure():
    t0, t1 = 53.8, 58.0
    beat("see_through_lure", t0, t1)
    ts = wt("links", 53.0)
    voice = (f'<g id="stv" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<path d="M130,700 q40,60 0,120 M170,680 q60,80 0,160 M210,660 q80,100 0,200" stroke="#ffd0d0" stroke-width="10" fill="none"/>'
             f'<text x="170" y="920" font-size="34" fill="#ffd0d0">STIMME</text></g>')
    sid, p = tracker_close(t0, 56.9, [("d", -62, -50)], ping=[wt("punkt", 54.5), wt("auch", 55.0)], label="SELBE RICHTUNG", bg=f'<rect width="{W}" height="{H}" fill="#070a10"/>{voice}')
    tween(ts - 0.1, "#stv", 0.3, frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    dot_on(p, "d", wt("punkt", 54.5), 56.9)
    tween(wt("auch", 55.0) + 0.2, f"#{p}lb", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    hp, hh = hero(-100, 1760, 0.95, "fear")
    sid, p = forest_scene(56.9, t1, f'<g id="w{hp}">{hh}</g>', seed=7, cam=(1.0, 1.04), path=False)
    K.walk(hp, 56.9, t1, 1300, step=0.18, run=True)


# ================================================================= B 13  the old ranger house
def b_ranger_house():
    t0, t1 = 58.0, 60.5
    beat("ranger_house", t0, t1)
    hp, hh = hero(-80, 1720, 0.62, "fear")
    sid, p = forest_scene(t0, t1, Fo.ranger_ext(540, 1580, 0.95, pid="rg1") + f'<g id="w{hp}">{hh}</g>', seed=8, path=False, gap=(250, 850), cam=(1.0, 1.08))
    K.walk(hp, t0, 59.8, 1100, step=0.2, run=True)
    tween(59.4, "#rg1dr", 0.3, ease="power2.out", scaleX=0.15, svgOrigin="40 0")
    TICKS.extend([(wt("piept", 59.0), "beep"), (wt("piept", 59.0) + 0.4, "beep")])


# ================================================================= B 14  something under the floor: the hidden box
def b_hidden_box():
    t0, t1 = 60.5, 66.9
    beat("hidden_box", t0, t1)
    hp, hh = hero(700, 1600, 0.95, "unsure")
    sid = scene(t0, 62.0, Fo.ranger_int("ri1") + hh + VIGN, cam=(1.0, 1.08), origin="45% 80%")
    K.look(hp, t0 + 0.2, -30)
    tb = wt("boden", 60.0)
    for k in range(3):
        TICKS.append((t0 + 0.1 + k * 0.3, "beep"))
    tween(tb - 0.4, "#ri1hl", 0.3, ease="power2.out", y=-40, rotation=-8, svgOrigin="320 1530")
    TICKS.append((tb - 0.4, "wood"))
    # top view into the box: Kiste, Karte, Tonband, Logbuch appear on the words
    box = (f'<rect width="{W}" height="{H}" fill="#1d1712"/>' + "".join(f'<path d="M0,{y} H1080" stroke="#140f0b" stroke-width="6"/>' for y in range(60, 1920, 90))
           + f'<g id="bx"><rect x="120" y="420" width="840" height="1100" rx="10" fill="#3a2e24" stroke="{INK}" stroke-width="12"/>'
           f'<rect x="170" y="470" width="740" height="1000" fill="#140f0b"/></g>'
           f'<g id="bxm" opacity="0"><g transform="translate(540,760) rotate(-4) scale(.62)">'
           f'<rect x="-380" y="-260" width="760" height="520" fill="#cfc4a4" stroke="{INK}" stroke-width="10"/>'
           f'<path d="M-300,-100 q120,80 240,0 t240,40 M-260,120 q100,-60 220,10" stroke="#6a6250" stroke-width="8" fill="none"/>'
           f'<circle cx="160" cy="-150" r="50" fill="none" stroke="{RED}" stroke-width="10"/></g></g>'
           f'<g id="bxt" opacity="0"><g transform="translate(360,1170) rotate(6)">{Fo.tape_recorder("bxtp", 0.62)}</g></g>'
           f'<g id="bxl" opacity="0"><g transform="translate(730,1180) rotate(-8)"><rect x="-150" y="-200" width="300" height="400" rx="10" fill="#5a3a24" stroke="{INK}" stroke-width="10"/>'
           f'<rect x="-120" y="-140" width="240" height="70" fill="#cfc4a4"/><text x="0" y="-92" text-anchor="middle" font-family="\'Special Elite\'" font-size="34" fill="#2a2119">LOGBUCH</text></g></g>'
           + VIGN)
    sid = scene(62.0, t1, box, cam=(1.0, 1.08), origin="50% 50%")
    for gid, word in (("bxm", "karte"), ("bxt", "tonband"), ("bxl", "logbuch")):
        tt = wt(word, 61.0)
        tween(tt - 0.05, f"#{gid}", 0.3, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "transformOrigin": "50% 50%"}, opacity=1, scale=1)
        TICKS.append((tt, "soft"))
    tween(65.6, f"#{sid}c", 1.3, ease="power2.in", scale=1.6, x=-300, y=-350, late=True)


# ================================================================= B 15  the logbook: the weakness
def b_logbook():
    t0, t1 = 66.9, 74.0
    beat("logbook", t0, t1)
    lines = [("LETZTER EINTRAG · 03:17", RED), ("ER RUFT MIT STIMMEN,", "#2a2119"), ("DIE DU LIEBST.", "#2a2119"),
             ("ER FOLGT JEDER STIMME,", "#2a2119"), ("DIE ER HÖRT.", RED)]
    inner = (f'<rect width="{W}" height="{H}" fill="#0b0906"/><circle cx="540" cy="900" r="800" fill="url(#fwarm)" opacity=".35"/>'
             + Fo.logbook("lg", lines)
             + f'<path id="lgu" d="M150,1210 H640" stroke="{RED}" stroke-width="8" stroke-dasharray="500" stroke-dashoffset="500" transform="rotate(-3 540 960)"/>'
             + stamp("lgs", "SCHWÄCHE GEFUNDEN", 1560, col=I["accent"], fs=60, rot=-5) + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.1), origin="40% 50%")
    for k, word, after in ((0, "letzter", 66.0), (1, "ruft", 68.0), (2, "liebst", 69.0), (3, "folgt", 70.0), (4, "hört", 71.0)):
        tt = wt(word, after) - (0.3 if k in (1, 3) else 0.1)
        tween(tt, f"#lgl{k}", 0.35, ease="steps(6)", frm={"opacity": 0}, opacity=1)
        TICKS.extend([(tt + j * 0.06, "type") for j in range(5)])
    tween(wt("hört", 71.0) + 0.3, "#lgu", 0.4, ease="power2.out", attr={"stroke-dashoffset": 0})
    stamp_in("lgs", wt("hört", 71.0) + 0.25, 1560, sid)


# ================================================================= B 16  the map: ZONE 03:17 (secret) + hidden note
def b_map_zone():
    t0, t1 = 74.0, 78.9
    beat("map_zone", t0, t1)
    inner = (f'<rect width="{W}" height="{H}" fill="#0b0906"/><circle cx="540" cy="900" r="800" fill="url(#fwarm)" opacity=".3"/>'
             f'<g transform="rotate(2 540 960)">{Fo.world_map("mz", U)}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.06), origin="50% 40%")
    tz = wt("zone", 74.0)
    at(t0, "#mzzn", opacity=0); at(t0, "#mznt", opacity=0)
    tween(tz, "#mzzn", 0.3, ease="back.out(3)", frm={"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, opacity=1, scale=1)
    loop(tz + 0.4, t1, "#mzzn", 0.5, {"opacity": 1}, {"opacity": 0.5})
    TICKS.append((tz, "boom"))
    tl = wt("labor", 75.0)
    tween(tl - 0.2, "#mznt", 0.35, ease="back.out(2)", frm={"opacity": 0, "y": 80}, opacity=1, y=0)
    # camera pushes to the note: the breakout was planned
    tween(tl, f"#{sid}c", 1.2, ease="power2.inOut", scale=1.9, x=420, y=-640, late=True)
    TICKS.append((tl + 0.6, "beat"))


# ================================================================= B 17  the dot is at the door; the mother voice behind it
def b_at_the_door():
    t0, t1 = 78.9, 83.1
    beat("at_the_door", t0, t1)
    tp = wt("punkt", 78.8)
    sid, p = tracker_close(t0, 80.4, [("d", 0, -138)], ping=[tp, tp + 0.3, tp + 0.6, tp + 0.9], label="AN DER TÜR")
    dot_on(p, "d", tp, 80.4)
    tween(tp + 0.3, f"#{p}lb", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    hp, hh = hero(330, 1700, 0.92, "fear", sitting=True)
    sid = scene(80.4, t1, Fo.ranger_int("ri2", hatch_open=True) + hh + '<rect width="1080" height="1920" fill="#000" opacity=".3"/>' + VIGN,
                cam=(1.0, 1.1), origin="80% 55%")
    md = [m for m in MOTHER if m[3] == "door"][0]
    for k in range(7):
        tt = 80.5 + k * 0.33
        at(tt, "#ri2door", x=(5 if k % 2 else -5)); at(tt, "#ri2knob", rotation=(-25 if k % 2 else 10), svgOrigin="890 980")
    at(80.5 + 7 * 0.33, "#ri2door", x=0); at(80.5 + 7 * 0.33, "#ri2knob", rotation=0, svgOrigin="890 980")
    K.look(hp, 80.5, 36)
    K.tremble(hp, 80.6, 83.0, 2)
    K.expr(hp, md[2] + 0.4, "shock")


# ================================================================= B 18  THE HUNT: back exit through the fog
def b_chase():
    t0, t1 = 83.1, 85.25
    beat("chase", t0, t1)
    hp, hh = hero(1180, 1780, 1.0, "shock")
    fp, fw = faceless_at(980, 1380, 0.4, extra='id="chf" opacity="0"')
    sid, p = forest_scene(t0, t1, fw + f'<g id="w{hp}">{hh}</g>', seed=10, path=False, cam=(1.05, 1.0), fog_amp=150)
    K.walk(hp, t0, t1, -1450, step=0.18, run=True)
    tween(84.2, "#chf", 0.5, ease="power2.out", opacity=0.85)
    loop(84.2, t1, f"#{fp}ey .glow", 0.4, {"opacity": 0.3}, {"opacity": 0.9})
    rustle(f"#{p}b1", 83.6)
    TICKS.extend([(83.6, "rustle"), (84.3, "beat")])


# ================================================================= B 19  the hut: locked; the dot comes closer
def b_hut_locked():
    t0, t1 = 85.25, 88.35
    beat("hut_locked", t0, t1)
    hp, hh = hero(620, 1720, 0.82, "shock")
    mini = (f'<g id="hmi" opacity="0"><rect x="760" y="300" width="270" height="300" rx="20" fill="#0b0c10" opacity=".9" stroke="{RED}" stroke-width="5"/>'
            f'<g transform="translate(895,500) scale(.85)">{C.tracker("hmt", dots=(("d", 0, 60),))}</g></g>')
    sid, p = forest_scene(t0, t1, Fo.hut(560, 1600, 1.15, pid="ht1") + hh + mini, seed=11, cam=(1.0, 1.08), origin="55% 70%")
    tv = wt("verschlossen", 85.0)
    for k in range(6):
        tt = tv - 0.3 + k * 0.1
        at(tt, "#ht1lk", rotation=(14 if k % 2 else -14), svgOrigin="100 -150")
        at(tt, "#ht1dr", x=(4 if k % 2 else -4))
    at(tv + 0.3, "#ht1lk", rotation=0, svgOrigin="100 -150"); at(tv + 0.3, "#ht1dr", x=0)
    TICKS.extend([(tv - 0.3, "rattle")])
    tn = wt("näher", 86.0) - 0.6
    tween(tn, "#hmi", 0.25, ease="back.out(2)", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "895 450"}, opacity=1, scale=1)
    tween(tn, "#hmtd", 1.4, ease="power1.in", y=-50)
    loop(tn, t1, "#hmtd", 0.3, {"opacity": 1}, {"opacity": 0.4})
    for k in range(5):
        TICKS.append((tn + k * 0.28, "beep"))
    K.look(hp, tn, -40)


# ================================================================= B 20  the shortcut under the fallen tree
def b_shortcut():
    t0, t1 = 88.35, 92.25
    beat("shortcut", t0, t1)
    hp, hh = hero(-60, 1760, 0.7, "fear")
    fp, fw = faceless_at(-120, 1700, 0.62, extra='id="scf"')
    sid, p = forest_scene(t0, t1, f'<g id="w{hp}">{hh}</g>' + Fo.fallen_tree(540, 1640, 1.0) + fw, seed=12, cam=(1.0, 1.05))
    tk = wt("kriechst", 89.0)
    K.walk(hp, t0, tk - 0.2, 600, step=0.2, run=True)
    tween(tk - 0.2, f"#{hp}", 0.3, ease="power2.out", rotation=60, svgOrigin="0 0")
    tween(tk + 0.1, f"#w{hp}", 1.0, ease="none", x=700)
    at(t0, "#scf", x=0)
    tween(90.6, "#scf", 1.6, ease="none", x=460)
    K.monster_life(MON, fp, t0, t1, seed=2)
    TICKS.extend([(tk, "rustle"), (91.2, "sting")])


# ================================================================= B 21  the lake: a plan
def b_lake_plan():
    t0, t1 = 92.25, 95.85
    beat("lake_plan", t0, t1)
    hp, hh = hero(840, 1860, 0.7, "fear")
    sid = scene(t0, t1, Fo.lake("lk1") + hh + VIGN, cam=(1.0, 1.12), origin="55% 55%")
    fog_drift(sid, t0, t1, 60)
    K.look(hp, wt("steg", 92.0), -30)
    K.expr(hp, wt("plan", 93.0) - 0.4, "neutral")
    loop(wt("steg", 92.0), t1, "#lk1j5", 0.25, {"opacity": 1}, {"opacity": 0.6}, ease="steps(1)")


# ================================================================= B 22  the trap: record "Hier bin ich", end of the jetty, play, hide
def b_trap():
    t0, t1 = 95.85, 108.25
    beat("trap", t0, t1)
    # recording
    inner = (f'<rect width="{W}" height="{H}" fill="#0b0d12"/>' + Fo.fog_bands(4, 300, 1700, 5, 0.08)
             + f'<g transform="translate(540,900) scale(1.5)">{Fo.tape_recorder("tp1")}</g>'
             + K.hand_from_bottom(390, 1300, 0.8, ang=-15) + VIGN)
    sid = scene(t0, 98.2, inner, cam=(1.0, 1.08))
    tr = wt("band", 95.0)
    at(tr, "#tp1rec", attr={"fill": RED}); loop(tr, 98.2, "#tp1rec", 0.4, {"opacity": 1}, {"opacity": 0.3}, ease="steps(1)")
    tween(tr - 0.1, "#tp1rb", 0.12, ease="power2.out", y=10)
    for k in (0, 1):
        tween(tr, f"#tp1r{k}", 0.8, ease="none", frm={"rotation": 0, "svgOrigin": f"{-70 + 140*k} -20"}, rotation=360, repeat=1)
    TICKS.append((tr - 0.1, "click"))
    # put it at the end of the jetty
    sid = scene(98.2, 99.6, Fo.lake("lk2") + f'<g id="tpj" opacity="0"><g transform="translate(560,1095) scale(.12)">{Fo.tape_recorder("tp2")}</g></g>' + VIGN,
                cam=(1.25, 1.35), origin="52% 58%")
    tween(98.4, "#tpj", 0.3, ease="power2.out", frm={"opacity": 0, "y": -30}, opacity=1, y=0)
    # PLAY
    inner = (f'<rect width="{W}" height="{H}" fill="#0b0d12"/><g transform="translate(540,900) scale(1.5)">{Fo.tape_recorder("tp3")}</g>'
             + K.hand_from_bottom(475, 1260, 0.8, ang=-10, hid="tph") + VIGN)
    sid = scene(99.6, 100.3, inner, cam=(1.0, 1.04))
    tpl = wt("play", 99.0)
    tween(tpl - 0.05, "#tp3pl", 0.1, ease="power2.out", y=12)
    tween(tpl - 0.15, "#tph", 0.12, ease="power2.out", y=-30)
    TICKS.append((tpl, "click"))
    # hide behind the boathouse; the tape speaks
    hp, hh = hero(330, 1540, 0.55, "fear")
    shed = (f'<path d="M-40,1180 L180,1040 L400,1180z" fill="#1d1713" stroke="{INK}" stroke-width="8"/>'
            + Fo.planks(0, 1180, 360, 340, "#2b221b", 40, "#1d1713", horiz=False))
    sid = scene(100.3, 103.85, Fo.lake("lk3") + f'<g transform="translate(560,1095) scale(.12)">{Fo.tape_recorder("tp4")}</g>'
                + f'<circle id="tpg" cx="560" cy="1095" r="60" fill="#5dff9a" opacity="0"/><g id="w{hp}">{hh}</g>' + shed + VIGN,
                cam=(1.0, 1.06), origin="40% 60%")
    tween(100.4, f"#w{hp}", 0.6, ease="power2.out", x=-170)
    K.walk(hp, 100.4, 101.0, 0, step=0.15, run=True)
    tween(101.2, f"#w{hp}", 0.4, ease="power2.out", x=-110)
    for tt in TAPE:
        tween(tt, "#tpg", 0.8, ease="power2.out", frm={"opacity": 0.7, "scale": 0.5, "transformOrigin": "50% 50%"}, opacity=0, scale=3)
    # the dot follows the voice
    tdp = wt("punkt", 103.5)
    sid, p = tracker_close(103.85, 105.3, [("v", 0, -128), ("d", 0, 20)], ping=[tdp, tdp + 0.4, tdp + 0.8])
    at(103.85, f"#{p}v", opacity=1)
    loop(103.9, 105.3, f"#{p}v", 0.3, {"opacity": 1}, {"opacity": 0.3})
    at(103.85, f"#{p}v", attr={"fill": GREEN})
    dot_on(p, "d", 103.95)
    tween(104.2, f"#{p}d", 1.1, ease="power1.inOut", y=-90)
    # wide: he walks onto the jetty, further, further
    fp, fw = faceless_at(600, 1740, 0.62)
    hp, hh = hero(180, 1480, 0.5, "fear")
    sid = scene(105.3, t1, Fo.lake("lk4") + f'<g transform="translate(560,1095) scale(.12)">{Fo.tape_recorder("tp5")}</g>'
                + f'<g id="w{hp}">{hh}</g>' + f'<path d="M-40,1180 L180,1040 L400,1180z" fill="#1d1713" stroke="{INK}" stroke-width="8"/>'
                + Fo.planks(0, 1180, 360, 340, "#2b221b", 40, "#1d1713", horiz=False)
                + f'<g id="fwk">{fw}</g>' + VIGN, cam=(1.0, 1.08), origin="55% 60%")
    tween(105.3, "#fwk", round(t1 - 105.3, 3), ease="none", frm={"x": 0, "y": 0, "scale": 1, "svgOrigin": "600 1740"}, x=-30, y=-560, scale=0.42)
    K.monster_life(MON, fp, 105.3, t1, seed=6)
    for tt in (106.0, 107.0):
        TICKS.append((tt, "wood"))
    WIN["_lake_wide"] = (105.3, t1)


# ================================================================= B 23  the wood breaks
def b_jetty_breaks():
    t0, t1 = 108.25, 112.15
    beat("jetty_breaks", t0, t1)
    tb = wt("bricht", 108.0)
    fp, fw = faceless_at(570, 1180, 0.26)
    inner = (Fo.lake("lk5") + f'<g id="fjb">{fw}</g>'
             + "".join(f'<ellipse id="rp{k}" cx="566" cy="1150" rx="40" ry="10" fill="none" stroke="#cfd8ee" stroke-width="4" opacity="0"/>' for k in range(4))
             + f'<g id="spl" opacity="0">' + "".join(f'<path d="M{566 + dx},1150 q{dx/3:.0f},-{h} {dx*0.8:.0f},-{h*0.6:.0f}" stroke="#cfd8ee" stroke-width="6" fill="none"/>'
                                                     for dx, h in ((-60, 120), (-20, 180), (20, 170), (60, 110))) + '</g>' + VIGN)
    sid = scene(t0, 110.6, inner, cam=(1.3, 1.45), origin="52% 60%")
    K.monster_life(MON, fp, t0, tb, seed=1)
    for k in (5, 6):
        tween(tb, f"#lk5j{k}", 0.4, ease="power2.in", rotation=(25 if k == 5 else -30), y=40, opacity=0.2, svgOrigin="566 1160")
    tween(tb + 0.05, "#fjb", 0.9, ease="power2.in", y=180, opacity=0)
    tween(tb + 0.05, f"#{fp}al", 0.3, ease="power2.out", rotation=120, svgOrigin=_o(MPV["al"]))
    tween(tb + 0.05, f"#{fp}ar", 0.3, ease="power2.out", rotation=-120, svgOrigin=_o(MPV["ar"]))
    tween(tb + 0.35, "#spl", 0.6, ease="power2.out", frm={"opacity": 1, "scale": 0.4, "svgOrigin": "566 1150"}, scale=1.2, opacity=0)
    for k in range(4):
        tween(tb + 0.5 + k * 0.35, f"#rp{k}", 1.6, ease="power1.out", frm={"opacity": 0.8, "scale": 0.5, "svgOrigin": "566 1150"}, opacity=0, scale=4.5)
    shake(f"#{sid}c", tb, 18)
    TICKS.extend([(tb, "wood")])
    # the dot fades
    tw = wt("weg", 110.0)
    sid, p = tracker_close(110.6, t1, [("d", 0, -110)], ping=[110.7])
    at(110.6, f"#{p}d", opacity=1)
    tween(tw - 0.2, f"#{p}d", 0.6, ease="power2.in", opacity=0, scale=0.2, transformOrigin="50% 50%")


# ================================================================= endings
def ending_screen(t0, t1, success, reason_lines):
    col = GREEN if success else RED
    word = "SUCCESS." if success else "FAILED."
    sub = "DU HAST DIESE NACHT ÜBERLEBT." if success else "DU HAST DIESE NACHT NICHT ÜBERLEBT."
    o = [f'<rect width="{W}" height="{H}" fill="#020303"/>',
         f'<circle cx="540" cy="860" r="760" fill="url(#{"fgreen" if success else "redglow"})" opacity="{.18 if success else .25}"/>',
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="es0" x="540" y="700" font-size="58" fill="#e8ebf2" letter-spacing="4" opacity="0">SURVIVAL STATUS:</text>'
         f'<text id="es1" x="540" y="850" font-size="150" fill="{col}" opacity="0">{word}</text>'
         f'<text id="es2" x="540" y="980" font-size="46" fill="#fff" opacity="0">{sub}</text>']
    for k, ln in enumerate(reason_lines):
        o.append(f'<text id="es{3 + k}" x="540" y="{1160 + k*54}" font-size="34" font-weight="800" fill="#9aa0b0" opacity="0">{ln}</text>')
    o.append('</g>' + VIGN)
    sid = scene(t0, t1, "".join(o), cam=(1.0, 1.04), bg="#020303")
    tween(t0 + 0.1, "#es0", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(t0 + 0.45, "#es1", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.8, "svgOrigin": "540 800"}, opacity=1, scale=1)
    shake(f"#{sid}c", t0 + 0.47, 18)
    tween(t0 + 0.9, "#es2", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    for k in range(len(reason_lines)):
        tween(t0 + 1.4 + k * 0.2, f"#es{3 + k}", 0.3, frm={"opacity": 0}, opacity=1)
    TICKS.extend([(t0 + 0.45, "boom" if not success else "land")])
    return sid


def memory_update(t0, t1, y0):
    """Endkarte 'MONSTER MEMORY UPDATED': was diese Folge freigeschaltet hat (aus memory.py, nie erfunden).
    SUCCESS: Felder mit Haken, Geheimnis bleibt gesperrt. FAILED: Überlebensstrategie NICHT GEBORGEN."""
    want = ["BESONDERHEIT", "SCHWÄCHE", "03:17-AM-VERBINDUNG", "ÜBERLEBENSSTRATEGIE"]
    got = dict(MEM_NEW)
    rows = []
    for lab in want:
        if got.get(lab) is True:
            val = TRAIT["trait_tag"] if lab == "BESONDERHEIT" else ("FREIGESCHALTET" if lab != "SCHWÄCHE" else TRAIT["tags"]["weakness"])
            rows.append((lab, val, GREEN, "✔"))
        elif lab == "ÜBERLEBENSSTRATEGIE" and got.get(lab, 0) is None:
            rows.append((lab, MM.NOT_RECOVERED, RED, "✖"))
        else:
            rows.append((lab, MM.LOCKED, RED, "✖"))
    if "GEHEIMNIS" in MEM_LOCKED:
        rows.append(("GEHEIMNIS", "???", "#8a90a0", "?"))
    h = 96 + len(rows) * 62
    o = [f'<g id="mu" opacity="0"><rect x="60" y="{y0}" width="960" height="{h}" rx="12" fill="#0b0c10" fill-opacity=".95" stroke="#5a5e6e" stroke-width="4"/>'
         f'<text x="96" y="{y0 + 56}" font-family="Montserrat" font-weight="900" font-size="34" letter-spacing="2" fill="#fff">MONSTER MEMORY <tspan fill="{RED}">UPDATED</tspan></text>'
         f'<text x="984" y="{y0 + 56}" text-anchor="end" font-family="\'Special Elite\'" font-size="26" fill="#8a90a0">FILE {M["id"]}</text>']
    for k, (lab, val, col, mark) in enumerate(rows):
        y = y0 + 118 + k * 62
        icon = {"✔": f'<path d="M100,{y - 14} l12,14 l24,-30" stroke="{col}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
                "✖": f'<path d="M102,{y - 30} l28,28 m0,-28 l-28,28" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'}.get(
            mark, f'<text x="104" y="{y}" font-family="Montserrat" font-weight="900" font-size="40" fill="{col}">?</text>')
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
        t0, t1 = 112.15, 115.7
        beat("ending", t0, t1)
        ending_screen(t0, t1, True, ["DU HAST SEINE SCHWÄCHE GENUTZT:", "ER FOLGT JEDER STIMME."])
        memory_update(t0 + 1.55, t1, 1300)
    else:
        t0, t1 = 63.5, 68.6
        beat("ending", t0, t1)
        sid = ending_screen(t0, t1, False, ["WARUM? DER ROTE PUNKT WAR", "DIE GANZE ZEIT BEI DER STIMME."])
        # the tracker lies in the moss; the dot sits exactly where the voice was
        o = f'<g id="eftk" opacity="0"><g transform="translate(540,1560) rotate(-12) scale(.9)">{C.tracker("eft", dots=(("d", 0, -60),))}</g></g>'
        tm = t0 + 2.3                       # danach: Monster Memory – was du erfahren hast, was mit dir verloren ging
        oid = overlay(t0 + 1.8, tm + 0.25, svg(o), z=5)
        tween(t0 + 1.9, "#eftk", 0.4, frm={"opacity": 0, "y": 40}, opacity=1, y=0)
        loop(t0 + 2.0, tm, "#eftd", 0.4, {"opacity": 1}, {"opacity": 0.3})
        tween(tm, "#eftk", 0.25, ease="power2.in", opacity=0, y=40)
        memory_update(tm + 0.1, t1, 1300)


# ================================================================= B 24  ANOTHER SUBJECT IS AWAKE
def b_another_subject():
    t0, t1 = 115.7, 120.55
    beat("another_subject", t0, t1)
    tp = wt("piept", 115.0)
    tn = wt("neuer", 116.0)
    bg = (Fo.sky((820, 280), 30, seed=8) + f'<rect y="1000" width="1080" height="920" fill="url(#flake)"/>'
          + Fo.tower(240, 1010, 0.55, lamp=True) + Fo.fog_bands(9, 900, 1300, 4, 0.12))
    sid, p = tracker_close(t0, t1, [("d", -58, -112)], ping=[tp, tp + 0.5, tn, tn + 0.5, tn + 1.0], bg=bg, label="TURM", lbl_col="#ffb3b3")
    dot_on(p, "d", tn, t1)
    tween(tn + 0.5, f"#{p}lb", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    loop(t0, t1, f"#{sid} .tlamp", 0.5, {"opacity": 0.3}, {"opacity": 1}, ease="steps(1)")
    ta = tn + 0.6
    g = (f'<g id="asw" data-layout-allow-overlap opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
         + "".join(f'<text id="as{k}" x="540" y="{500 + k*0}" font-size="76" fill="{c}" {s}>ANOTHER SUBJECT</text>' for k, (c, s) in enumerate(
             (("#2ef0ff", 'opacity=".7"'), ("#ff1030", 'opacity=".8"'), ("#fff", 'stroke="#000" stroke-width="6" paint-order="stroke"'))))
         + f'<text x="540" y="600" font-size="88" fill="{RED}" stroke="#000" stroke-width="6" paint-order="stroke">IS AWAKE.</text></g>')
    oid = overlay(ta, t1, svg(g), z=5)
    at(ta, "#asw", opacity=1)
    tween(ta, "#asw", 0.2, ease="back.out(3)", frm={"scale": 1.5, "svgOrigin": "540 550"}, scale=1)
    rng = random.Random(5)
    t = ta
    while t < t1 - 0.05:
        d = rng.choice((4, 8, 12))
        at(t, "#as0", x=-d); at(t, "#as1", x=d)
        t = round(t + 0.08, 3)
    TICKS.extend([(ta, "glitch"), (ta, "boom")])


# ================================================================= vote (comments decide episode 2)
def b_vote():
    if PATH == "B":
        t0, t1 = 120.55, TOTAL
        q = ST.NEXT_QUESTION[1]
        cards = [("A", q["A"], "tower"), ("B", q["B"], "zone")]
        head = [("GEHST DU ZUM TURM", "TURM"), ("ODER IN ZONE 03:17?", "03:17?")]
    else:
        t0, t1 = 68.6, TOTAL
        cards = [("A", "DER STIMME FOLGEN", "voice"), ("B", "DEM GERÄT VERTRAUEN", "tracker")]
        head = [("WAS HÄTTEST", None), ("DU GETAN?", "GETAN?")]
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06), big_text("vq", head, 260, 80)]
    for k, (letter, txt, icon) in enumerate(cards):
        x = 70 + k * 500
        art = {"tower": Fo.tower(x + 220, 1010, 0.42, col="#3a4256", lamp=True),
               "zone": f'<circle cx="{x + 220}" cy="820" r="120" fill="{RED}" opacity=".15" stroke="{RED}" stroke-width="10"/><path d="M{x + 140},740 L{x + 300},900 M{x + 300},740 L{x + 140},900" stroke="{RED}" stroke-width="12"/>',
               "voice": f'<path d="M{x + 170},720 q40,60 0,120 M{x + 210},700 q60,80 0,160 M{x + 250},680 q80,100 0,200" stroke="#ffd0d0" stroke-width="12" fill="none"/>',
               "tracker": f'<g transform="translate({x + 220},860) scale(.55)">{C.tracker("vt")}</g>'}[icon]
        lines = K.wrap_words(txt, 14) if hasattr(K, "wrap_words") else [txt]
        o.append(f'<g id="vc{k}" opacity="0"><rect id="vc{k}r" x="{x}" y="480" width="440" height="760" rx="24" fill="#0c0d12" stroke="#3a3f4c" stroke-width="8"/>'
                 f'<text x="{x + 220}" y="610" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="110" fill="{RED if k else "#fff"}">{letter}</text>{art}'
                 + "".join(f'<text x="{x + 220}" y="{1110 + j*50}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{min(42, int(400 / (0.7 * max(len(l) for l in lines))))}" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
                 + '</g>')
    o.append(f'<g id="vct" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="70" y="1300" width="940" height="140" rx="22" fill="{RED}"/>'
             f'<text x="540" y="1366" font-size="46" fill="#fff">{"SCHREIB A ODER B IN DIE" if PATH == "B" else "SCHREIB ES IN DIE"}</text>'
             f'<text x="540" y="1418" font-size="46" fill="#fff">KOMMENTARE</text></g>'
             f'<g id="vnx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="1560" font-size="32" fill="#9aa0b0" letter-spacing="3">{"DIE MEHRHEIT ENTSCHEIDET FOLGE 2" if PATH == "B" else "NÄCHSTE FOLGE"}</text>'
             f'<text x="540" y="1630" font-size="54" fill="{RED}">FOLGE 2: THE MISSING ROOM</text>'
             f'<text x="540" y="1720" font-size="40" fill="#e8ebf2" letter-spacing="2">THE NIGHT HAS JUST BEGUN.</text>'
             f'<text x="540" y="1780" font-size="26" fill="#5a5e6e" letter-spacing="3">THE LAST NIGHT · 03:17 AM</text></g>' + VIGN)
    sid = scene(t0, t1, "".join(o), cam=None, bg="#05060a")
    for k in range(len(head)):
        pop(f"#vq{k}", t0 + 0.1 + k * 0.15, "540 300")
    for k in range(2):
        tween(t0 + 0.4 + k * 0.12, f"#vc{k}", 0.35, ease="back.out(1.8)", frm={"opacity": 0, "y": 80}, opacity=1, y=0)
    tween(t0 + 1.0, "#vct", 0.35, ease="back.out(2)", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "540 1370"}, opacity=1, scale=1)
    tween(t0 + 1.4, "#vnx", 0.35, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    t, i = t0 + 1.6, 0
    while t < t1 - 0.4:
        at(t, f"#vc{i}r", attr={"stroke": RED}); at(t, f"#vc{1 - i}r", attr={"stroke": "#3a3f4c"})
        TICKS.append((t, "soft"))
        i = 1 - i
        t += 0.6
    if PATH == "B":   # only the B card shows the tower lamp
        loop(t0, t1, f"#{sid} .tlamp", 0.5, {"opacity": 0.3}, {"opacity": 1}, ease="steps(1)")
    tween(t1 - 0.6, f"#{sid}", 0.6, ease="power1.in", opacity=0, late=True)
    TICKS.append((t0 + 0.1, "boom"))


# ================================================================= A  follow the voice
def b_follow_lure():
    t0, t1 = 53.8, 57.9
    beat("follow_lure", t0, t1)
    hp, hh = hero(760, 1760, 0.95, "unsure")
    mf = f'<g id="fmf" opacity="0"><g transform="translate(300,1500) scale(.5)">{Fo.mother_figure("fm1")}</g></g>'
    sid, p = forest_scene(t0, t1, mf + f'<g id="w{hp}">{hh}</g>', seed=14, cam=(1.0, 1.15), origin="35% 65%", fog_amp=130, dark=0.15)
    K.walk(hp, t0, 56.6, -260, step=0.6)
    tj = wt("jemand", 53.0)
    tween(tj - 0.3, "#fmf", 0.8, ease="power1.out", opacity=0.9)
    K.expr(hp, wt("mama", 56.0) - 0.1, "unsure")
    for k in range(10):
        TICKS.append((t0 + 0.4 + k * 0.32, "beep"))     # the tracker beeps faster and faster – you ignore it


def b_caught():
    t0, t1 = 57.9, 63.5
    beat("caught", t0, t1)
    sid, p = forest_scene(t0, 59.95, f'<g transform="translate(540,1900) scale(1.25)">{Fo.mother_figure("fm2")}</g>', seed=14, cam=(1.0, 1.08),
                          dark=0.25, fog_amp=60, bushes=False)
    td = wt("dreht", 59.0)
    # she turns: no face
    inner = (f'<rect width="{W}" height="{H}" fill="#06050a"/><circle cx="540" cy="800" r="980" fill="url(#redglow)" opacity=".35"/>'
             f'<g transform="translate(540,860) scale(1.05)">{C.hollow_face("cf", crack=False, imprint=True)}</g>' + VIGN)
    sid = scene(59.95, 62.4, inner, cam=(1.15, 1.35), origin="50% 40%", ease="power2.in", bg="#06050a")
    tg = wt("gesicht", 60.0)
    at(59.95, "#cfgw", opacity=0); at(59.95, "#cfpu", opacity=0)
    # Besonderheit: beim Umdrehen trägt der Kopf noch IHR Gesicht (der Abdruck von innen) – es sinkt weg, dann die Augen
    at(59.95, "#cfim", opacity=1)
    tween(tg - 0.45, "#cfim", 0.4, ease="power2.in", opacity=0, scale=0.92, svgOrigin="0 0")
    at(tg, "#cfpu", opacity=1); tween(tg, "#cfgw", 0.2, ease="power2.out", opacity=1)
    tween(59.95, "#cfhd", 0.5, ease="power3.out", frm={"rotation": 14, "svgOrigin": "0 300"}, rotation=0)
    shake(f"#{sid}c", tg, 28, 12)
    flash(tg, RED, 0.6, 0.4)
    TICKS.extend([(59.95, "whoosh"), (tg, "boom"), (tg, "sting")])
    blackout(62.4, t1)


BUILDERS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_") and callable(v)}


# ================================================================= HUD: chosen pair, clock, phase, mini map (world continuity)
PHASE_DE = {"ESCAPE": "ESCAPE", "SURVIVAL": "SURVIVAL", "SECRET": "THE SECRET", "HUNT": "THE HUNT", "FINAL": "FINAL SURVIVAL"}


def hud():
    t0 = WIN["forest_arrival"][0] + 1.9
    t1 = WIN["ending"][0]
    S = 0.2
    pts = {k: (v["xy"][0] * S, v["xy"][1] * S) for k, v in U.LOCATIONS.items()}
    lines = "".join(f'<path d="M{pts[a][0]:.0f},{pts[a][1]:.0f} L{pts[b][0]:.0f},{pts[b][1]:.0f}" stroke="#4a5266" stroke-width="2.5" stroke-dasharray="5 4"/>' for a, b in U.PATHS)
    marks = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{"#3a3f4c" if U.LOCATIONS[k]["lab"] else "#6a7186"}"/>' for k, (x, y) in pts.items() if k != "zone")
    zx, zy = pts["zone"]
    mm = (f'<svg width="200" height="280" viewBox="0 0 200 280"><rect width="200" height="280" rx="12" fill="#0b0c10" opacity=".9"/>'
          f'<ellipse cx="{pts["lake"][0] + 4:.0f}" cy="{pts["lake"][1]:.0f}" rx="22" ry="14" fill="#223040"/>{lines}{marks}'
          f'<g id="mmz" opacity="0"><circle cx="{zx:.0f}" cy="{zy:.0f}" r="13" fill="none" stroke="{RED}" stroke-width="3"/>'
          f'<path d="M{zx - 7:.0f},{zy - 7:.0f} l14,14 m0,-14 l-14,14" stroke="{RED}" stroke-width="3"/></g>'
          f'<circle id="mmd" cx="0" cy="0" r="8" fill="{RED}" stroke="#fff" stroke-width="2"/></svg>')
    labels = "".join(f'<span id="mml_{k}">{U.SHORT[k]}</span>' for k in U.LOCATIONS)
    phases = "".join(f'<span id="ph_{k}">PHASE · {v}</span>' for k, v in PHASE_DE.items())
    html = (f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="r">{M["name"].replace("THE ", "")}</span> + <span class="o">{I["name"]}</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div><div class="ph">{phases}</div>'
            f'<div class="mm">{mm}<div class="mml">{labels}</div></div></div>')
    loop(t0, t1, "#clkc", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")
    for k in U.LOCATIONS:
        at(t0, f"#mml_{k}", opacity=0)
    for k in PHASE_DE:
        at(t0, f"#ph_{k}", opacity=0)
    cur_loc, cur_ph = None, None
    for b in BEATS:
        if b["id"] not in WIN:
            continue
        bt = max(WIN[b["id"]][0], t0)
        if bt >= t1:
            continue
        if b["loc"] != cur_loc:
            x, y = pts[b["loc"]]
            if cur_loc is None:
                at(bt, "#mmd", x=round(x), y=round(y))
            else:
                tween(bt, "#mmd", 0.6, ease="power2.inOut", x=round(x), y=round(y))
                at(bt, f"#mml_{cur_loc}", opacity=0)
            at(bt, f"#mml_{b['loc']}", opacity=1)
            cur_loc = b["loc"]
        if b["phase"] in PHASE_DE and b["phase"] != cur_ph:
            if cur_ph:
                at(bt, f"#ph_{cur_ph}", opacity=0)
            at(bt, f"#ph_{b['phase']}", opacity=1)
            tween(bt, ".ph", 0.5, frm={"scale": 1.25, "backgroundColor": "#ff2a2a"}, late=True, scale=1, backgroundColor="rgba(10,10,14,0.88)")
            cur_ph = b["phase"]
        if b.get("clue") and "ZONE" in b["clue"]:
            tween(bt + 1.2, "#mmz", 0.4, opacity=1)
    loop(t0, t1, "#mmd", 0.5, {"opacity": 1}, {"opacity": 0.4}, ease="steps(1)")
    d0, d1 = WIN["decision_lure"]          # the decision card needs the whole screen: HUD steps aside
    tween(d0, "#hud", 0.2, opacity=0); tween(d1, "#hud", 0.3, opacity=1)
    return html


# ================================================================= captions (story words, synced) + mother voice captions
HIGHLIGHT = set("""siebzehn lauf notausgang ortungsgerät wirklich wald gefolgt roter punkt mutter stimme gerät rechts rangerhaus boden
logbuch liebst hört zone labor tür nebel verschlossen näher lücke see steg plan band versteckst bricht still weg überlebt neuer
beobachtungsturm mama gesicht geglaubt nicht""".split())


def captions(mute):
    words = [w for w in WORDS if w["fs"] >= 16.8 and not any(a <= w["fs"] < b for a, b in mute)]
    sents, cur = [], []
    for w in words:
        if cur and w["fs"] - cur[-1]["fe"] > 1.2:
            sents.append(cur); cur = []
        cur.append(w)
        if w["text"].endswith((".", "?", "!", '."', '"')):
            sents.append(cur); cur = []
    if cur:
        sents.append(cur)
    groups = []
    for sn in sents:
        while len(sn) > 4:
            h = min(4, (len(sn) + 1) // 2)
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
            if key in HIGHLIGHT and red < 2:
                cls = ' class="r"'; red += 1
            parts.append(f'<b id="{cid}w{wi}"{cls}>{w["text"].upper().replace(chr(34), "")}</b>')
            tween(max(start, w["fs"] - 0.02), f"#{cid}w{wi}", 0.16, ease="back.out(3)", frm={"scale": 1.16}, late=True, scale=1)
        html.append(f'<div id="{cid}" class="clip cap" data-start="{start}" data-duration="{round(end - start, 3)}" data-track-index="4"><span>{" ".join(parts)}</span></div>')
        tween(start, f"#{cid} span", 0.14, ease="power2.out", frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    # the voice that is not your mother: italic, pale red
    mw = json.load(open(HERE / "assets" / "words_mother.json"))["words"]
    for k, (a, b, f, kind) in enumerate(MOTHER):
        ws = [w for w in mw if a <= w["start"] < b and not w["text"].startswith("[") and not w["text"].endswith("]")]
        if not ws:
            continue
        s, e = round(f + ws[0]["start"] - a - 0.05, 3), round(f + ws[-1]["end"] - a + 0.5, 3)
        txt = " ".join(w["text"] for w in ws)
        html.append(f'<div id="mcap{k}" class="clip cap m" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="5"><span>»{txt.upper()}«</span></div>')
        tween(s, f"#mcap{k} span", 0.3, ease="power2.out", frm={"opacity": 0}, opacity=1)
    for k, tt in enumerate(TAPE):
        html.append(f'<div id="tcap{k}" class="clip cap m t" data-start="{tt}" data-duration="0.85" data-track-index="5"><span>»HIER BIN ICH.«</span></div>')
    return "".join(html)


CSS_EXTRA = """
#hud .ph{position:absolute;top:278px;left:36px;font-weight:900;font-size:24px;letter-spacing:2px;color:#fff;background:rgba(10,10,14,.88);
 border:2px solid #ff2a2a;border-radius:10px;padding:6px 14px;transform-origin:0 50%;min-width:290px;height:46px}
#hud .ph span{position:absolute;left:14px;top:8px;white-space:nowrap}
#hud .mm{position:absolute;top:150px;right:36px;width:200px;border:2px solid #3a3f4c;border-radius:12px;overflow:hidden;background:#0b0c10}
#hud .mm svg{display:block}
#hud .mml{position:relative;height:38px;border-top:2px solid #3a3f4c}
#hud .mml span{position:absolute;inset:0;text-align:center;line-height:38px;font-weight:900;font-size:19px;color:#e8ebf2;letter-spacing:1px}
.cap.m span{color:#ffd0d0;font-style:italic;font-size:64px;-webkit-text-stroke:3px #2a0508}
.cap.m{padding-top:1320px}
.cap.t span{color:#9fffc4;-webkit-text-stroke:3px #04210f}
"""


# ================================================================= sound plan (placed effects; mix.py only renders it)
def sound_plan():
    """[(file, src_a, src_b, film_t, gain_db, extra_filter)] – every sound has its picture"""
    S = []

    def add(f, t, g=0, a=0, b=None, fx=""):
        S.append((f, a, b, round(t, 3), g, fx))
    W_ = WIN
    add("sfx_alarm.mp3", 3.0, -2, 0, 2.6, ",afade=t=out:st=2.0:d=0.6")
    add("sfx_crack.mp3", BRK_CRACK, 4, 0, 2.0)
    add("sfx_crack.mp3", BRK_CRACK + 0.4, 2, 0, 1.5)
    add("sfx_shatter.mp3", BRK_SHATTER - 0.03, 4, 0, 3.0)
    add("sfx_alarm.mp3", BRK_SHATTER + 0.1, -4, 0, 1.3, ",afade=t=out:st=0.8:d=0.4")
    add("sfx_faceless.mp3", 18.1, 2, 0, 1.3, ",afade=t=out:st=1.0:d=0.3")
    add("sfx_run.mp3", 19.4, -2, 0, 2.0, ",afade=t=out:st=1.6:d=0.4")
    add("sfx_run.mp3", 20.0, -4, 1.0, 3.4, ",afade=t=out:st=2.0:d=0.4")
    add("sfx_light1.mp3", 1.5, -4, 4.08, 5.0)
    add("sfx_exit.mp3", W_["forest_arrival"][0] - 0.05, 2)
    add("sfx_run.mp3", W_["forest_arrival"][0] + 0.2, -4, 0, 1.8, ",afade=t=out:st=1.4:d=0.4")
    add("sfx_faceless.mp3", W_["item_ping"][0] + 2.9, 0)
    if PATH == "B":
        add("sfx_run.mp3", 56.9, -3, 0, 1.2, ",afade=t=out:st=0.9:d=0.3")
        add("sfx_run.mp3", 58.0, -4, 1.2, 3.0, ",afade=t=out:st=1.4:d=0.4")
        add("sfx_door.mp3", 59.4, -2, 0, 1.5)
        add("sfx_rattle.mp3", 80.45, 2, 0, 3.0)
        add("sfx_faceless.mp3", 82.0, -2, 0, 1.2)
        add("sfx_exit.mp3", 83.05, -6, 0, 0.8)
        add("sfx_run.mp3", 83.1, -2, 0, 2.2)
        add("sfx_faceless.mp3", 84.2, 0, 0, 1.2)
        add("sfx_rattle.mp3", wt("verschlossen", 85.0) - 0.35, 0, 0, 1.0)
        add("sfx_run.mp3", 88.35, -3, 0, 2.7)
        add("sfx_faceless.mp3", 91.0, 0, 0, 1.5)
        add("sfx_tape.mp3", wt("band", 95.0) - 0.15, 0, 0, 1.0)
        add("sfx_tape.mp3", wt("play", 99.0) - 0.1, 0, 1.2, 3.0)
        for tt in TAPE:            # the recording plays at the end of the jetty: small, far, tape-like
            add("vo_story.mp3", tt, -1, 67.05, 67.8, ",highpass=f=500,lowpass=f=3200,aecho=0.8:0.5:60:0.35")
        add("sfx_faceless.mp3", 105.4, -2, 0, 2.5)
        add("sfx_jetty.mp3", wt("bricht", 108.0) - 0.25, 4)
        add("sfx_sting1.mp3", W_["ending"][0] + 0.4, -6)
        add("sfx_sting2.mp3", W_["another_subject"][0] + 2.9, -2)
    else:
        add("sfx_bush.mp3", 55.0, 0)
        add("sfx_faceless.mp3", 59.95, 4, 0, 2.5)
        add("sfx_sting4.mp3", wt("gesicht", 60.0) - 0.05, 2)
        add("sfx_sting3.mp3", 63.6, -4)
    for a, b, f, kind in MOTHER:
        fx = {"call": ",lowpass=f=2600,aecho=0.8:0.7:180|320:0.4|0.25",       # far away in the fog
              "door": ",lowpass=f=1800,asetrate=48000*0.94,aresample=48000",    # through the door, a little too low
              "whisper": ",asetrate=48000*0.9,aresample=48000,aecho=0.8:0.6:40:0.4"}[kind]
        add("vo_mother.mp3", f, 3 if kind != "call" else 1, a, b, fx)
    return S


def main():
    for b in BEATS:
        if b["id"] not in BUILDERS:
            raise SystemExit(f"Beat ohne Baustein: {b['id']}")
        BUILDERS[b["id"]]()
    K.finish_blinks()
    mute = [WIN["ending"], WIN["vote"], (19.35, 20.0)]   # LAUF! is shown big, no duplicate caption
    extra = hud() + K.film_grain(HERE, TOTAL) + captions(mute)
    html = K.page(TOTAL, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted(TICKS), open(HERE / "assets" / "ticks.json", "w"))
    plan = dict(state=json.loads(STATE_FILE.read_text()), ending=ENDING, reason=REASON, total=TOTAL,
                beats=[dict(b, t=WIN.get(b["id"])) for b in BEATS],
                vo=dict(story=STORY, take1=TAKE1, hook=HOOK_VO, mother=MOTHER, tape=TAPE), sfx=sound_plan(),
                forest_from=WIN['forest_arrival'][0],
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
