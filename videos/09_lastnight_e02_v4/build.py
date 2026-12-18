#!/usr/bin/env python3
"""THE LAST NIGHT – 03:17 AM · Folge 2: THE MISSING ROOM

Gezogen (draw.py, secrets.SystemRandom, save/draws.json): THE UNDERNEATH (011) + SANDUHR (ITM-023).
Startort aus der Abstimmung von Folge 1 (story.VOTES[1] = A -> Beobachtungsturm; Ergebnis per Zufall, ehrlich markiert).
Die Szenenfolge kommt aus story.plan_episode() (story._plan_from_vote): jede Beat-ID braucht hier einen Baustein.

Ablauf: Hook -> Monster-Roulette -> SUBJECT SELECTED (Besonderheit: der einzelne Hausschuh) -> Item-Roulette ->
ITEM SELECTED -> Labor: die Kuppel bleibt ganz, unter dem Boden kratzt es -> Finger gleiten unter dem Notausgang durch
-> SCHNITT: der Outcast am Turm (Sanduhr in der Hand) -> Keller: Bauplan, Sektor 03 fehlt -> Tür hinter dem Regal ->
der fehlende Raum: zweite dunkelrote Kapuzenjacke, Etikett 005, Uhr 03:17 -> Kreide: ER GREIFT NIE INS LICHT ->
unter den Dielen weint ein Kind -> Entscheidung
   B: einzelner Hausschuh = kein Kind -> Glühbirne platzt, Arme -> Sanduhr: Zeit steht -> Tankstelle -> Lichtrand -> SUCCESS
   A: du bückst dich -> weiße Finger am Knöchel -> FAILED (du warst im Dunkeln)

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
import forest as Fo      # noqa: E402
import universe as U     # noqa: E402
import story as ST       # noqa: E402
import memory as MM      # noqa: E402
import draw as DR        # noqa: E402
import database as D     # noqa: E402
import roulette as R     # noqa: E402
import opening as OP     # noqa: E402
import containment as CT  # noqa: E402
import domelab as DL      # noqa: E402
import scanlab as SL      # noqa: E402
import glyphs as G        # noqa: E402

at, tween, loop, flicker, shake, scene, overlay, flash, blackout, uid = (K.at, K.tween, K.loop, K.flicker, K.shake, K.scene,
                                                                       K.overlay, K.flash, K.blackout, K.uid)
svg, TICKS = K.svg, K.TICKS
W, H, RED, INK, GREEN, COLD, VIGN = K.W, K.H, K.RED, K.INK, K.GREEN, K.COLD, K.VIGN
_o = K._o
GOLD = "#e8be55"

# ----------------------------------------------------------------- episode state (fixed, never asked again)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STATE_FILE = HERE / (ARGS[0] if ARGS else "episode.json")
STATE = ST.EpisodeState.load(STATE_FILE)
BEATS = ST.plan_episode(STATE)
ENDING, REASON = ST.resolve_ending(STATE)
MON, ITEM = STATE.monster, STATE.item
if (STATE.episode, MON, ITEM) != (2, "underneath", "hourglass"):
    raise SystemExit(f"Dieser Build gehört zu Folge 2 (underneath + hourglass), nicht zu {STATE.episode}: {MON} + {ITEM}.")
DRAW = DR.check_state(STATE)                      # episode.json MUSS zur gespeicherten Ziehung passen
REEL_M, REEL_I = DR.reel("monster", DRAW, loops=2), DR.reel("item", DRAW, loops=2)
M, DI = D.MONSTERS[MON], D.ITEMS[ITEM]
HELD = DI["draw"]                                 # Zeichnung der Sanduhr: cast.timekeeper
PATH = STATE.decisions[ST.lure_id(2)]
PL = ST.PLOT[MON]
MEM_BEFORE = MM.Memory.load().before(STATE.episode)
MEM_AFTER = MM.apply_episode(MEM_BEFORE, STATE, ENDING)
MEM_CARD = MM.card(MON, MEM_BEFORE, STATE.episode)
MEM_NEW, MEM_LOCKED = MM.update_lines(MON, MEM_BEFORE, MEM_AFTER)
TRAIT = MM.TRAITS[MON]
PAST = U.HERO["past_clues"][2]

# ----------------------------------------------------------------- voice placement (take time -> film time)
# assets/vo_v3.mp3 = EINE neue Aufnahme für die ganze Folge (words_v3.json). Pausen zwischen den Blöcken gehören dem Bild:
# Auswahl (Licht springt), Stille vor dem Ausbruch, Spind-Scan, Countdown, Endkarten.
VO_COMMON = [(0.0, 4.95, 0.1),                     # Du bist in einem Labor gefangen … geöffnet (Hook)
             (4.95, 8.70, 5.4),                     # Sechsundzwanzig Kammern. Das System sucht die offene. (Scanner)
             (8.70, 10.36, 11.55),                  # Kammer null elf. (Bestätigung)
             (10.36, 11.70, 12.6),                  # The Underneath.
             (11.70, 13.30, 14.0),                  # Du hast wirklich Pech.
             (13.30, 15.70, 15.5),                  # Dieses Ding verfolgt dich die ganze Nacht. (Alarm, Schläge)
             (15.70, 19.62, 20.1),                  # Du hast keine Chance. Aber … überleben.
             (19.62, 22.22, 24.2),                  # Dein einziger Gegenstand? Auch Zufall. (Tresor-Scan)
             (22.22, 23.29, 27.3),                  # Eine Sanduhr.
             (23.29, 25.72, 28.35),                 # Sie hält die Zeit an. Drei Mal.
             (25.72, 26.50, 30.75),                 # Raus.
             (26.50, 28.68, 32.35),                 # Zum alten Beobachtungsturm im Wald.
             (28.68, 30.98, 35.36), (30.98, 32.92, 37.92), (32.92, 35.06, 41.12), (35.06, 36.70, 43.44),
             (36.70, 38.60, 45.28), (38.60, 39.96, 47.28), (39.96, 41.94, 48.72), (41.94, 42.90, 50.84),
             (42.90, 45.52, 51.84)]                 # … solange es noch brennt?  (Satzanfänge wie v3: die Story-Bilder bleiben synchron)
DEC_END = 56.4
SB = 1.0 if PATH == "B" else 0.0                    # B: „Es war nie ein Kind.“ ist neu -> alles danach 1 s später
if PATH == "B":
    VO = VO_COMMON + [(45.60, 46.66, 55.3), (46.66, 48.45, 56.42), (48.45, 49.70, 58.05), (49.70, 51.26, 59.1),
                      (51.26, 52.54, 60.66), (52.54, 53.95, 62.06), (53.95, 55.20, 63.58), (55.20, 56.26, 65.02),
                      (56.26, 57.86, 66.14), (57.86, 60.00, 67.9), (60.00, 60.95, 69.98), (60.95, 62.25, 71.76),
                      (62.25, 65.75, 75.0), (65.75, 69.50, 78.0)]
    TOTAL = 83.0
else:
    VO = VO_COMMON + [(69.50, 74.26, 56.4), (74.26, 77.48, 62.0), (77.48, 80.30, 66.5)]
    TOTAL = 70.8


def _words(file, segs):
    out = []
    tag = False
    for w in json.load(open(HERE / "assets" / file))["words"]:
        if w["text"].startswith("["):      # Regie-Tag "[ruhig, leise, ...]" komplett überspringen ([FB])
            tag = True
        if tag:
            tag = not w["text"].endswith("]")
            continue
        for a, b, f in segs:
            if a <= w["start"] < b:
                out.append(dict(w, fs=round(f + w["start"] - a, 3), fe=round(f + min(w["end"], b) - a, 3)))
    return out


WORDS = sorted(_words("words_v4.json", VO), key=lambda w: w["fs"])


def wt(text, after=0.0):
    """film time of the first spoken word `text` after film time `after`"""
    for w in WORDS:
        if w["fs"] >= after and w["text"].lower().strip('".,?!:') == text.lower():
            return w["fs"]
    raise KeyError(text)


K.DEFS = K.DEFS.replace("</defs>", Fo.DEFS + "</defs>") if "fsky" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", SL.DEFS + "</defs>") if "cg_violett" not in K.DEFS else K.DEFS
WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


# ================================================================= common pieces
def under_at(x, y, s, extra="", **kw):
    p = uid("U")
    return p, f'<g transform="translate({x},{y}) scale({s})" {extra}>{C.underneath(p, **kw)}</g>'


def arms_out(p, t, dur=0.25, frm=0.0, to=1.0, ease="power4.out"):
    for side in ("al", "ar"):
        tween(t, f"#{p}{side}", dur, ease=ease, frm={"scaleY": frm, "svgOrigin": _o(C.PIVOT["underneath"][side])}, scaleY=to)


def arms_set(p, t, v):
    for side in ("al", "ar"):
        at(t, f"#{p}{side}", scaleY=v, svgOrigin=_o(C.PIVOT["underneath"][side]))


def hero(x, y, s, expr="neutral", sitting=False, item=True, back=False):
    return K.hero_at(x, y, s, expr, sitting, item=HELD if item else None, back=back)


def fog_drift(sid, t0, t1, amp=70):
    tween(t0, f"#{sid} .fog", round(t1 - t0, 3), ease="none", frm={"x": -amp}, x=amp)


def forest_scene(t0, t1, content, seed=1, cam=(1.0, 1.05), origin="50% 50%", ground=1500, path=True, dark=0.0, fog_amp=60, moon=(800, 300), front=""):
    p = uid("fw")
    bg = Fo.forest_bg(p, seed=seed, ground=ground, path=path, moon=moon)
    dk = f'<rect width="{W}" height="{H}" fill="#000" opacity="{dark}"/>' if dark else ""
    sid = scene(t0, t1, bg + content + dk + front + VIGN, cam=cam, origin=origin, bg="#05070c")
    fog_drift(sid, t0, t1, fog_amp)
    loop(t0, t1, f"#{sid} .twig", 1.6, {"rotation": -1.5, "svgOrigin": "70 260"}, {"rotation": 1.5})
    return sid, p


def big_text(gid, lines, y0=240, fs=84, gap=None):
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


def hourglass_close(t0, t1, cam=(1.0, 1.06), bg=None, tint=None, label=None):
    """die Sanduhr groß in seiner Hand (POV). ids {p}... aus cast.timekeeper; {p}rot = Drehgruppe"""
    p = uid("hg")
    lab = ""
    if label:
        lab = (f'<g id="{p}lb" opacity="0"><rect x="300" y="420" width="480" height="96" rx="16" fill="#0b0c10" opacity=".9" stroke="{GOLD}" stroke-width="5"/>'
               f'<text x="540" y="484" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="{GOLD}">{label}</text></g>')
    inner = ((bg or f'<rect width="{W}" height="{H}" fill="#0c0b0a"/><circle cx="540" cy="900" r="700" fill="url(#fwarm)" opacity=".5"/>')
             + f'<g id="{p}all"><g id="{p}rot"><g transform="translate(540,960) scale(1.7)">{C.timekeeper(p)}</g></g>{K.hand_from_bottom(540, 1760, 1.0)}</g>'
             + (f'<rect width="{W}" height="{H}" fill="{tint}" opacity=".35" style="mix-blend-mode:color"/>' if tint else "") + lab + VIGN)
    sid = scene(t0, t1, inner, cam=cam, origin="50% 45%", bg="#0c0b0a")
    loop(t0, t1, f"#{p}all", 1.8, {"rotation": -1.2, "svgOrigin": "540 1900"}, {"rotation": 1.2})
    return sid, p


# ================================================================= INTRO v3: das Kuppel-Labor ([FB] 17.12.: ersetzt Zellenwand + Spinde-Monster)
HOOK_T0, HOOK_ALARM, HOOK_T1 = 0.0, 1.85, 5.3     # v4: farbiges Labor, Alarm, „letzte Sicherheitskammer geöffnet“
SC_T0, SC_STOP, SC_T1 = 5.3, 11.45, 12.2           # v4: Scanner am großen Monitor
RV_T0, RV_T1 = 12.2, 16.2                  # Nahaufnahme: Kammer 011, „Du hast wirklich Pech.“
BO_D = 2.0                                 # Ausbruch gegenüber v3 um 2 s verschoben
BO_T0, BO_SH, BO_LOW, BO_HERO, BO_T1 = 16.2, 17.95, 18.05, 19.9, 24.1
IR_T0, IR_STOP, IR_T1 = 24.1, 26.75, 27.15
IS_T0, IS_T1 = 27.15, 30.7
HOOK = {}


def _rows(prefix, rows, x0, y0, step, lab_w, fs=34, col_hi=RED):
    out = []
    for k, (lab, val) in enumerate(rows):
        y = y0 + k * step
        unk = val in ("UNKNOWN", "???")
        col = col_hi if unk or lab in ("SUBJECT", "SPECIAL TRAIT") else "#fff"
        f = min(fs, int(540 / (0.66 * max(6, len(str(val))))))
        out.append(f'<g id="{prefix}{k}" opacity="0"><text x="{x0}" y="{y}" font-family="\'Special Elite\'" font-size="28" fill="#8a90a0">{lab}:</text>'
                   f'<text x="{x0 + lab_w}" y="{y}" font-family="Montserrat" font-weight="900" font-size="{f}" fill="{col}">{val}</text></g>')
    return "".join(out)


def b_item_selected():
    """v4-Enthüllung in fester Reihenfolge: SILHOUETTE -> LICHT -> NAME -> FÄHIGKEIT -> KURZE ERKLÄRUNG.
    Die Sanduhr ist eine eigene Illustration (cast.timekeeper): Holz + Messing, Glas mit Reflex, rot glühender Sand, der läuft."""
    t0, t1 = IS_T0, IS_T1
    beat("item_selected", t0, t1)
    nm, ab = DI["name_en"], DI["ability_tag"]
    ts_ = wt("sanduhr", t0)                       # Name fällt mit dem gesprochenen Wort
    tl_ = t0 + 0.55                               # Licht geht an
    ta_ = wt("hält", t0)                          # Fähigkeit
    te_ = wt("drei", t0)                          # Erklärung
    rays = "".join(f'<path d="M540,1120 L{540 + 900 * math.cos(a / 10 * math.pi):.0f},{1120 + 900 * math.sin(a / 10 * math.pi):.0f}" stroke="{GOLD}" stroke-width="26" opacity=".10"/>' for a in range(20))
    head = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text id="isa" x="540" y="250" font-size="44" letter-spacing="6" fill="{GREEN}" opacity="0">GEGENSTAND GEFUNDEN</text>'
            f'<text id="isb" x="540" y="370" font-size="{min(120, int(980 / (0.68 * len(nm))))}" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">{nm}</text>'
            f'<text id="isb2" x="540" y="430" font-size="40" fill="{GOLD}" opacity="0">DIE SANDUHR</text>'
            f'<g id="isc" opacity="0"><rect x="70" y="1580" width="940" height="130" rx="14" fill="#100c04" stroke="{GOLD}" stroke-width="5"/>'
            f'<text x="540" y="1630" font-size="26" font-weight="800" letter-spacing="4" fill="#8a90a0">FÄHIGKEIT</text>'
            f'<text x="540" y="1686" font-size="{min(46, int(900 / (0.66 * len(ab))))}" fill="{GOLD}">{ab}</text></g>'
            f'<g id="isd" opacity="0"><text x="540" y="1790" font-size="34" fill="#fff">DREHEN = ALLES STEHT STILL</text>'
            f'<text x="540" y="1840" font-size="30" fill="{RED}" letter-spacing="3">NUR 3 MAL · {DI["id"]}</text></g></g>')
    dev = (f'<g id="isil" style="filter:brightness(0) drop-shadow(0 0 4px #e8be55) drop-shadow(0 0 22px #e8be55)"><g transform="translate(540,1120) scale(1.5)">{C.timekeeper("isx")}</g></g>'
           f'<g id="isdev" opacity="0"><g transform="translate(540,1120) scale(1.5)">{C.timekeeper("ist")}</g></g>')
    ped = (f'<path d="M300,1500 L780,1500 L840,1560 L240,1560z" fill="#1b1f29" stroke="{INK}" stroke-width="6"/>'
           f'<rect id="isring" x="300" y="1496" width="480" height="10" fill="{GOLD}" opacity="0"/>')
    inner = (f'<rect width="{W}" height="{H}" fill="#050506"/>' + SL.pipes(-40, 1120, 40, 21)
             + f'<g id="isray" opacity="0">{rays}<circle cx="540" cy="1120" r="640" fill="url(#cg_gelb)" opacity=".35"/></g>'
             + ped + dev + head
             + "".join(f'<circle class="isdu" cx="{(k * 173) % 1080}" cy="{700 + (k * 97) % 900}" r="{2 + k % 3}" fill="{GOLD}" opacity=".5"/>' for k in range(26))
             + VIGN)
    sid = scene(t0, t1, inner, cam=(1.04, 1.0), origin="50% 58%", bg="#050506")
    # 1) Silhouette
    tween(t0, "#isil", 0.35, ease="back.out(1.6)", frm={"scale": 0.6, "opacity": 0, "svgOrigin": "540 1120"}, scale=1, opacity=1)
    tween(t0 + 0.05, "#isa", 0.2, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    # 2) Licht
    flash(tl_, GOLD, 0.55, 0.3)
    at(tl_, "#isdev", opacity=1); at(tl_, "#isil", opacity=0)
    tween(tl_, "#isray", 0.4, frm={"opacity": 0}, opacity=1)
    loop(tl_, t1, "#isray", 6.0, {"rotation": 0, "svgOrigin": "540 1120"}, {"rotation": 18}, ease="none")
    at(tl_, "#isring", opacity=1)
    loop(t0, t1, f"#{sid} .isdu", 1.6, {"y": 10}, {"y": -24})
    K.item_life("timekeeper", "ist", tl_, t1)
    # 3) Name  4) Fähigkeit  5) Erklärung
    pop("#isb", ts_ - 0.05, "540 340", 1.8)
    tween(ts_ + 0.15, "#isb2", 0.25, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    tween(ta_ - 0.1, "#isc", 0.25, ease="power2.out", frm={"opacity": 0, "scaleY": 0.1, "svgOrigin": "540 1645"}, opacity=1, scaleY=1)
    tween(te_ - 0.1, "#isd", 0.25, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    TICKS.extend([(t0, "soft"), (tl_, "boom"), (tl_ + 0.02, "glass"), (ts_, "stamp"), (ta_, "type"), (te_, "beep")])


# ================================================================= Labor-Übergang: die Kuppel bleibt ganz, unter dem Boden kratzt es


def b_hook():
    """0–5,15 s: extreme Nahaufnahme einer Kreatur, die dich ansieht -> Rückfahrt in die Totale der Halle (alle Kuppeln)
    -> langsame Kamerafahrt an den Kuppeln vorbei. Läuft in derselben Szene wie die Auswahl (monster_roulette)."""
    beat("hook", HOOK_T0, HOOK_T1)
    keys = ["static", "twins", "underneath", "wick", "echo", "drowned", "wisp", "bellman", "minute", "hounds"]
    SL.hook(HOOK_T0, HOOK_T1, HOOK_ALARM, wt("geöffnet", 1.0), keys)


def b_monster_roulette():
    """5,15–10,85 s: ein Suchlicht springt von Kuppel zu Kuppel (alle 26 im Bild, Lampenleiste mit allen IDs),
    wird langsamer, die Kamera folgt, es bleibt auf der gezogenen Kuppel stehen (draw.py: underneath)."""
    beat("monster_roulette", SC_T0, SC_T1)
    sid, res = SL.scanner(SC_T0, SC_STOP, SC_T1, DRAW, 2)
    HOOK.update(sel=res, stop=SC_STOP)


def b_subject_selected():
    """Nahaufnahme der gezogenen Kuppel 011: Forschungsakte, Besonderheit (Hausschuh) – dann öffnet es die Augen
    und presst die Hände an das Glas: 'Er hat dich gesehen.'"""
    t0, t1 = RV_T0, RV_T1
    beat("subject_selected", t0, t1)
    up = uid("U")
    inside = (f'<path d="M150,1380 Q540,1320 930,1380z" fill="#11131a"/>'
              f'<g transform="translate(540,1325) scale(1.15)">{C.underneath(up, slit=True, slipper=False)}</g>'
              + C.slipper_svg("rvsl", 250, 1352, 1.25)
              + f'<g id="rveg" opacity="0"><ellipse cx="511" cy="1321" rx="45" ry="29" fill="#fff" opacity=".35"/><ellipse cx="569" cy="1321" rx="45" ry="29" fill="#fff" opacity=".35"/></g>')
    inside = f'<rect x="60" y="250" width="960" height="1140" fill="url(#cl_violett)" opacity=".55"/>' + inside
    dome = DL.big_dome(540, 1380, 940, 1110, inside, "rvd")
    rows = MEM_CARD[1:]
    fy = 230
    card = (f'<g id="ssc" opacity="0"><rect x="60" y="{fy}" width="960" height="{86 + len(rows) * 44}" rx="12" fill="#0b0c10" fill-opacity=".93" stroke="{RED}" stroke-width="5"/>'
            f'<rect x="60" y="{fy}" width="960" height="60" rx="12" fill="{RED}"/>'
            f'<text x="90" y="{fy + 43}" font-family="Montserrat" font-weight="900" font-size="34" letter-spacing="4" fill="#000">{MEM_CARD[0][0]}</text>'
            f'<text x="990" y="{fy + 43}" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="24" fill="#000">KAMMER {M["id"]}</text>'
            + _rows("ssr", rows, 92, fy + 104, 44, 300, fs=30) + '</g>')
    trait = (f'<g id="sstl" opacity="0"><path d="M250,1290 L250,1220 L330,1220" stroke="{RED}" stroke-width="4" fill="none"/>'
             f'<text x="340" y="1230" font-family="Montserrat" font-weight="900" font-size="30" letter-spacing="2" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke">'
             f'BESONDERHEIT: {TRAIT["trait_tag"]}</text></g>')
    hall = (f'<rect width="{W}" height="{H}" fill="#0a0c13"/>' + SL.pipes(-40, 1120, 60, 3) + SL.cables(-40, 1120, 170, 5, 5)
            + "".join(f'<rect x="{x}" y="0" width="40" height="1920" fill="#11141d"/>' for x in (40, 1000))
            + f'<rect y="1570" width="1080" height="350" fill="#0d0f15"/><circle cx="540" cy="1150" r="760" fill="url(#cg_violett)" opacity=".55"/>'
            + f'<ellipse cx="540" cy="1600" rx="520" ry="80" fill="url(#cg_violett)" opacity=".7"/>')
    inner = hall + dome + trait + card + f'<rect id="rvred" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>' + VIGN
    sid = scene(t0, t1, inner, cam=(1.0, 1.16), origin="50% 76%", bg="#0a0c13", ease="power1.in")
    arms_set(up, t0, 0)
    at(t0, f"#{up}ey", scaleY=0.1, svgOrigin="0 -4")
    flash(t0, "#fff3c8", 0.5, 0.3)
    # „The Underneath.“ – die Akte öffnet sich, Fingerspitzen tasten aus dem Spalt, der Hausschuh davor
    tn = wt("underneath", t0)
    tween(tn - 0.15, "#ssc", 0.2, ease="power2.out", frm={"opacity": 0, "scaleY": 0.05, "svgOrigin": f"540 {fy}"}, opacity=1, scaleY=1)
    for k in range(len(rows)):
        at(tn + k * 0.06, f"#ssr{k}", opacity=1)
        if k % 2 == 0:
            TICKS.append((tn + k * 0.06, "type"))
    arms_out(up, tn + 0.2, 0.6, 0, 0.18, ease="power1.out")
    K.monster_life(MON, up, tn + 0.8, t1, seed=3)
    tween(tn + 0.7, "#sstl", 0.25, frm={"opacity": 0, "x": -20}, opacity=1, x=0)
    tween(tn + 0.6, "#rvsl", 0.3, ease="back.out(2)", frm={"scale": 0.7, "svgOrigin": "250 1352"}, scale=1)
    # „Er hat dich gesehen.“ – Karte weg, die Augen gehen auf, beide Arme steigen und pressen gegen das Glas
    tg = wt("pech", t0)
    tween(tg - 0.6, "#ssc", 0.15, ease="power2.in", scaleY=0.02, opacity=0, svgOrigin="540 400")
    tween(tg - 0.5, "#sstl", 0.2, opacity=0)
    at(tg - 0.05, f"#{up}ey", scaleY=1.6, svgOrigin="0 -4")
    tween(tg - 0.05, "#rveg", 0.15, opacity=1)
    loop(tg + 0.2, t1, "#rveg", 0.5, {"opacity": 1}, {"opacity": 0.5})
    arms_out(up, tg + 0.05, 0.35, 0.18, 0.92, ease="power3.out")
    tween(tg + 0.05, f"#{up}al", 0.35, ease="power3.out", rotation=-14, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    tween(tg + 0.05, f"#{up}ar", 0.35, ease="power3.out", rotation=14, svgOrigin=_o(C.PIVOT["underneath"]["ar"]))
    shake(f"#{sid}c", tg + 0.35, 10, 6)
    t = tg + 0.3
    while t < t1:
        at(t, "#rvred", opacity=0.4); at(t + 0.3, "#rvred", opacity=0.1)
        t += 0.6
    TICKS.extend([(tn, "beat"), (t0 + 0.2, "breath"), (tn + 1.1, "breath"), (tg - 0.05, "sting"), (tg + 0.35, "boom")])


def b_breakout():
    """14,2–22,4 s: Licht kippt auf Rot, das Sicherheitssystem meldet FEHLER, drei Schläge gegen das Glas, Risse,
    die Kuppel zerspringt -> Untersicht: die Arme wachsen aus dem Boden bis über die Kamera -> du, mit dem Rücken
    zur Wand: „Du hast keine Chance. Aber du kannst versuchen, zu überleben.“ – du rennst."""
    t0, t1 = BO_T0, BO_T1
    beat("breakout", t0, t1)
    # a) Totale auf 011 mit den Nachbarn 010 / 012, Alarm, Schläge, Zerspringen
    up = uid("U")
    inside = (f'<rect x="200" y="560" width="680" height="900" fill="url(#cl_violett)" opacity=".6"/><path d="M160,1460 Q540,1410 920,1460z" fill="#11131a"/>'
              f'<g transform="translate(540,1415) scale(0.8)">{C.underneath(up, slit=True, slipper=True)}</g>')
    dome = DL.big_dome(540, 1460, 640, 860, inside, "bod")
    nb, nbs = "", []
    for key, cx in (("wick", -60), ("static", 1140)):
        mp = uid("N")
        nbs.append((mp, cx))
        cr, _ = SL.tinted(key, mp, cx, 1460, 420, 620, SL.chamber_col(key))
        nb += (f'<path d="{K.dome_shape(cx, 1460, 420, 620)}" fill="url(#cl_{SL.chamber_col(key)})"/>{cr}'
               f'<path d="{K.dome_shape(cx, 1460, 420, 620)}" fill="none" stroke="#d8ecff" stroke-width="6" opacity=".7"/>'
               f'<rect x="{cx - 230}" y="1460" width="460" height="50" fill="#1c1e27" stroke="{INK}" stroke-width="5"/>')
    lamps = "".join(f'<g class="bolamp"><path d="M{x - 90},300 L{x + 90},300 L{x + 260},1460 L{x - 260},1460z" fill="#cfe6ff" opacity=".07"/>'
                    f'<rect x="{x - 50}" y="290" width="100" height="14" fill="#e8f2ff"/></g>' for x in (180, 540, 900))
    bcn = K.beacon(200, 230, 26) + K.beacon(880, 230, 26)
    warn = (f'<g id="bow" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle" data-layout-allow-overlap>'
            f'<rect x="60" y="330" width="960" height="170" rx="16" fill="#120406" fill-opacity=".92" stroke="{RED}" stroke-width="8"/>'
            + "".join(f'<text id="bow{k}" x="540" y="410" font-size="58" fill="{c}" {o}>EINDÄMMUNG {M["id"]}: FEHLER</text>'
                      for k, (c, o) in enumerate((("#2ef0ff", 'opacity=".6"'), ("#ff1030", 'opacity=".7"'), (RED, ""))))
            + f'<text x="540" y="468" font-size="30" fill="#fff" letter-spacing="3">SICHERHEITSSYSTEM AUSGEFALLEN</text></g>')
    shards, _ = K.shards("bos", 560, 1000, n=22, seed=11)
    inner = (f'<rect width="{W}" height="{H}" fill="#0a0c13"/>' + lamps + f'<rect y="1510" width="1080" height="410" fill="#0d0f15"/>'
             + nb + dome + shards + bcn
             + f'<rect id="bodk" width="{W}" height="{H}" fill="#000" opacity="0"/>'
             + f'<rect id="bored" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>' + warn + VIGN)
    sid = scene(t0, BO_LOW, inner, cam=(1.0, 1.1), origin="50% 60%", bg="#0a0c13")
    for mp, cx in nbs:                               # die Nachbarn leben weiter (Atmen, Wiegen)
        loop(t0, BO_LOW, f"#{mp}w", 1.5, {"scaleY": 1.0, "rotation": -2, "svgOrigin": f"{cx} 1460"}, {"scaleY": 1.03, "rotation": 2})
    arms_set(up, t0, 0.35)
    K.monster_life(MON, up, t0, t0 + 0.4, seed=12)
    tl = t0 + 0.12                                   # Licht stirbt, Rot an
    flicker(f"#{sid} .bolamp", tl, [(0, 0.2), (0.06, 1), (0.12, 0.1), (0.2, 0.8), (0.28, 0)])
    at(tl + 0.3, "#bodk", opacity=0.45)
    t = tl + 0.3
    while t < BO_LOW:
        at(t, "#bored", opacity=0.55); at(t + 0.3, "#bored", opacity=0.15)
        at(t, f"#{sid} .bcn", opacity=1); at(t + 0.3, f"#{sid} .bcn", opacity=0.3)
        t += 0.6
    at(tl + 0.35, "#bow", opacity=1)
    tween(tl + 0.35, "#bow", 0.2, ease="back.out(3)", frm={"scale": 1.4, "svgOrigin": "540 415"}, scale=1)
    rng = random.Random(8)
    t = tl + 0.35
    while t < BO_LOW:
        d = rng.choice((0, 6, 12))
        at(t, "#bow0", x=-d); at(t, "#bow1", x=d)
        t = round(t + 0.09, 3)
    # drei Schläge gegen das Glas, Risse wachsen
    for k, ts in enumerate((14.8 + BO_D, 15.25 + BO_D, 15.62 + BO_D)):
        arms_out(up, ts - 0.12, 0.12, 0.35, 1.0, ease="power4.out")
        tween(ts - 0.12, f"#{up}al", 0.12, ease="power4.out", rotation=-8, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
        tween(ts - 0.12, f"#{up}ar", 0.12, ease="power4.out", rotation=8, svgOrigin=_o(C.PIVOT["underneath"]["ar"]))
        arms_out(up, ts + 0.05, 0.2, 1.0, 0.55, ease="power2.in")
        tween(ts, f"#{sid} .bodck", 0.18, ease="power2.out", attr={"stroke-dashoffset": 700 - 260 * (k + 1)})
        shake(f"#{sid}c", ts, 14 + 8 * k, 6)
        TICKS.append((ts, "boom"))
    # die Kuppel zerspringt
    ts = BO_SH
    arms_out(up, ts - 0.1, 0.12, 0.55, 1.0, ease="power4.out")
    at(ts, "#bodglass", opacity=0)
    at(ts, "#bossh", opacity=1)
    for k in range(22):
        a = 2 * math.pi * k / 22
        tween(ts, f"#boss{k}", 0.55, ease="power2.out", x=round(math.cos(a) * 520), y=round(math.sin(a) * 420 + 260), rotation=(k * 47) % 360 - 180, opacity=0)
    flash(ts, "#fff", 0.9, 0.25)
    shake(f"#{sid}c", ts, 30, 10)
    TICKS.extend([(tl, "glitch"), (ts, "boom")])
    # b) Untersicht: wie groß es wirklich ist
    up2 = uid("U")
    ceil = "".join(f'<rect x="{x}" y="{y}" width="160" height="16" fill="#3a1015" transform="rotate({r} {x} {y})"/>' for x, y, r in ((80, 180, 8), (820, 140, -10), (460, 90, 2)))
    inner = (f'<rect width="{W}" height="{H}" fill="#120608"/>{ceil}<circle cx="540" cy="300" r="700" fill="url(#redglow)" opacity=".45"/>'
             f'<path d="M0,1680 L1080,1680 L1080,1920 L0,1920z" fill="#0d0f15"/>'
             + "".join(f'<path d="M540,1680 L{x},1920" stroke="#1d2130" stroke-width="5"/>' for x in range(-600, 1700, 160))
             + f'<g id="bolw">{"".join(f"<path d=\'M{540 + dx},{1690 + dy} l{sz},{sz//3} l{-sz//2},{sz}z\' fill=\'#d8ecff\' opacity=\'.7\'/>" for dx, dy, sz in ((-300, 20, 30), (220, 60, 24), (90, -10, 18), (-120, 90, 34), (360, 120, 28)))}</g>'
             + f'<g transform="translate(540,1700) scale(2.3)">{C.underneath(up2, slit=True, slipper=False)}</g>' + VIGN)
    sid = scene(BO_LOW, BO_HERO, inner, cam=(1.12, 1.0), origin="50% 85%", bg="#120608", ease="power2.out")
    arms_set(up2, BO_LOW, 0.25)
    arms_out(up2, BO_LOW + 0.05, 0.7, 0.25, 1.0, ease="power2.out")
    tween(BO_LOW + 0.05, f"#{up2}al", 0.9, ease="power2.out", rotation=-12, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    tween(BO_LOW + 0.05, f"#{up2}ar", 0.9, ease="power2.out", rotation=10, svgOrigin=_o(C.PIVOT["underneath"]["ar"]))
    K.monster_life(MON, up2, BO_LOW + 0.9, BO_HERO, seed=13)
    shake(f"#{sid}c", BO_LOW + 0.1, 20, 10)
    TICKS.extend([(BO_LOW + 0.05, "sting")])
    # c) du: Rücken zur Wand, rotes Licht, graue Finger tasten über den Boden – dann rennst du
    t2 = BO_HERO
    hp, hh = hero(430, 1640, 1.05, "fear", item=False)
    up3 = uid("U")
    txt = big_text("bkc", [("DU HAST", None), ("KEINE CHANCE.", "KEINE CHANCE.")], 330, 96)
    txt2 = big_text("bkv", [("ABER DU KANNST VERSUCHEN,", None), ("ZU ÜBERLEBEN.", "ÜBERLEBEN.")], 330, 54, 70)
    inner = (K.lab_wall(-200, 1400, 1640, seed=31)
             + f'<g transform="translate(980,1660) scale(0.5)">{C.underneath(up3, slit=True, slipper=False)}</g>'
             + f'<g id="w{hp}">{hh}</g>'
             + f'<rect id="bhred" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
             + K.beacon(160, 420, 24) + txt + txt2 + VIGN)
    sid = scene(t2, t1, inner, cam=(1.0, 1.0), pan=(40, 0, -40, 0), bg="#0a0c13")
    arms_set(up3, t2, 0)
    arms_out(up3, t2 + 0.3, 0.8, 0, 0.45, ease="power1.inOut")
    tween(t2 + 0.3, f"#{up3}al", 1.4, ease="sine.inOut", rotation=-55, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    K.monster_life(MON, up3, t2 + 1.2, t1, seed=14)
    K.tremble(hp, t2, t2 + 2.2, 3)
    t = t2
    while t < t1:
        at(t, "#bhred", opacity=0.55); at(t + 0.3, "#bhred", opacity=0.2)
        at(t, f"#{sid} .bcn", opacity=1); at(t + 0.3, f"#{sid} .bcn", opacity=0.3)
        t += 0.6
    tch = wt("chance", t2)
    pop("#bkc0", wt("du", t2) - 0.05, "540 330")
    pop("#bkc1", tch - 0.1, "540 430", 1.9)
    shake(f"#{sid}c", tch, 12, 6)
    K.look(hp, tch + 0.3, 40)
    ta = wt("aber", t2)
    tween(ta - 0.25, "#bkc", 0.2, opacity=0)
    pop("#bkv0", ta, "540 330", 1.3)
    tu = wt("überleben", t2)
    pop("#bkv1", tu - 0.1, "540 404", 1.5)
    K.expr(hp, ta + 0.2, "determined")
    K.walk(hp, tu + 0.1, t1, -760, step=0.22, run=True)
    TICKS.extend([(tch - 0.1, "boom"), (tu, "whoosh")])


def b_item_roulette():
    beat("item_roulette", IR_T0, IR_T1)
    CT.SILHOUETTES = True
    CT.wall("item", DRAW, 2, IR_T0, IR_STOP, IR_T1, "DEIN EINZIGER GEGENSTAND?", "INVENTAR-TRESOR · 28 GEGENSTÄNDE · ZUFALL")


def b_run_to_exit():
    """„Raus, in den Wald.“ – du rennst durch den grünen Notausgang, dahinter Nacht und Bäume"""
    t0, t1 = 30.7, 32.1
    beat("run_to_exit", t0, t1)
    hp, hh = hero(1000, 1640, 0.95, "determined")
    trees = "".join(f'<path d="M{x},1470 L{x + 18},560 L{x + 36},1470z" fill="#0b1220"/>' for x in (360, 450, 560, 640))
    wall = (K.lab_wall(-200, 1400, 1640, seed=21)
            + f'<rect x="330" y="560" width="420" height="920" fill="#16203a"/>{trees}<circle cx="600" cy="700" r="60" fill="#cfd6ea" opacity=".5"/>'
            f'<g id="rxd"><rect x="330" y="560" width="420" height="920" fill="#4a505e" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="330" y="1000" width="420" height="40" fill="#8a909e" stroke="{INK}" stroke-width="5"/></g>'
            f'<rect x="360" y="440" width="360" height="80" rx="8" fill="#0b2a18" stroke="{INK}" stroke-width="6"/>'
            f'<text x="540" y="494" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="42" fill="{GREEN}">NOTAUSGANG</text>'
            f'<circle cx="540" cy="480" r="220" fill="url(#fgreen)" opacity=".35"/>')
    inner = wall + f'<g id="w{hp}">{hh}</g><rect id="rxr" width="{W}" height="{H}" fill="{RED}" opacity=".25" style="mix-blend-mode:multiply"/>' + VIGN
    sid = scene(t0, t1, inner, cam=(1.0, 1.08), origin="50% 60%")
    K.walk(hp, t0, t1, -520, step=0.2, run=True)
    tr = wt("raus", t0)
    tween(tr + 0.1, "#rxd", 0.25, ease="power3.out", scaleX=0.08, svgOrigin="330 560")
    tween(tr + 0.2, f"#w{hp}", t1 - tr - 0.2, ease="power1.in", scale=0.75, svgOrigin="540 1480")
    TICKS.extend([(tr + 0.1, "boom")])


def b_arrival():
    t0, t1 = 32.1, 34.2
    beat("arrival", t0, t1)
    hp, hh = hero(-120, 1760, 0.82, "suspicious")
    sid, p = forest_scene(t0, t1, Fo.watchtower(700, 1600, 0.95, pid="wt1") + f'<g id="w{hp}">{hh}</g>', seed=11, cam=(1.0, 1.06),
                          origin="60% 60%", path=False)
    loop(t0, t1, "#wt1lp", 0.5, {"opacity": 0.3}, {"opacity": 1}, ease="steps(1)")
    K.walk(hp, t0, t0 + 1.4, 380, step=0.5)
    K.look(hp, t0 + 1.4, 30)
    K.expr(hp, t0 + 1.5, "focused")
    flash(t0, "#000", 1.0, 0.25)                   # harter Schnitt aus dem Labor
    TICKS.append((t0 + 0.05, "whoosh"))


def b_item_first_use():
    """die Sanduhr in seiner Hand: roter Sand fällt – 3 STOPPS"""
    t0, t1 = 34.2, 35.25
    beat("item_first_use", t0, t1)
    sid, p = hourglass_close(t0, t1, label="3 STOPPS")
    K.item_life("timekeeper", p, t0, t1 + 4)
    tween(t0 + 0.2, f"#{p}lb", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    TICKS.append((t0 + 0.2, "soft"))


def b_missing_room():
    t0, t1 = 35.2, 43.45
    beat("missing_room", t0, t1)
    # a) Bauplan: Sektor 03 fehlt
    ta = 37.85
    hp, hh = hero(170, 1820, 0.62, "focused", back=True)
    inner = (Fo.cellar_wall("cw1") + Fo.blueprint("bp1") + Fo.bulb(860, 340, "bl1") + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, ta, inner, cam=(1.0, 1.1), origin="50% 55%", bg="#2a2e37")
    loop(t0, ta, "#bl1", 2.2, {"rotation": -4, "svgOrigin": "860 180"}, {"rotation": 4})
    tf = wt("fehlt", t0)
    tween(tf - 0.1, "#bp1ring", 0.3, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "320 860"}, opacity=1, scale=1)
    tween(wt("raum", t0) - 0.1, f"#{sid}c", 0.6, ease="power2.out", frm={"scale": 1.0}, scale=1.12, svgOrigin="330 850", late=True)
    TICKS.extend([(tf - 0.1, "sting")])
    tb = ta
    # c) der fehlende Raum: eine Kapuzenjacke. Dunkelrot. Wie deine. Die Uhr steht auf 03:17.
    tc = 41.0
    hp, hh = hero(260, 1760, 0.8, "suspicious")
    inner = (f'<rect width="{W}" height="{H}" fill="#1b1a1f"/>' + Fo.floorboards("fb1", 1500, gap_x=2000)
             + f'<path d="M0,1500 H1080" stroke="{INK}" stroke-width="8"/>'
             + K.clock_screen(140, 440, 260, 100) + Fo.hoodie_hung("hj1", 720, 820, 1.0)
             + Fo.bulb(560, 330, "bl3") + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(tb, tc, inner, cam=(1.0, 1.07), origin="60% 55%", bg="#1b1a1f")
    loop(tb, tc, "#bl3", 2.6, {"rotation": -3, "svgOrigin": "560 170"}, {"rotation": 3})
    loop(tb, tc, ".clk317", 0.5, {"opacity": 1}, {"opacity": 0.3}, ease="steps(1)")
    loop(tb, tc, "#hj1", 2.0, {"rotation": -1.5, "svgOrigin": "720 800"}, {"rotation": 1.5})
    tk = wt("jacke", tb)
    K.startle(hp, tk - 0.4)
    K.expr(hp, tk - 0.3, "shock")
    tdn = wt("deine", tb)
    K.look(hp, wt("wie", tb), -20)
    K.expr(hp, tdn, "unsure")
    tween(tk - 0.3, f"#{sid}c", 0.4, ease="power2.out", frm={"scale": 1.0}, scale=1.06, late=True)
    TICKS.extend([(tk - 0.4, "sting")])
    # d) das Etikett: 005
    inner = (f'<rect width="{W}" height="{H}" fill="#140f12"/><circle cx="540" cy="760" r="700" fill="url(#fwarm)" opacity=".35"/>'
             + Fo.hoodie_hung("hj2", 540, 640, 2.6) + K.hand_from_bottom(760, 1900, 1.1, ang=-14, hid="tgh") + VIGN)
    sid = scene(tc, t1, inner, cam=(1.0, 1.1), origin="50% 38%", bg="#140f12")
    tween(wt("etikett", tc) - 0.2, "#tgh", 0.5, ease="power2.out", frm={"y": 260}, y=0)
    for k, w_ in enumerate(("null", "null", "fünf.")):
        pass
    tz = wt("fünf", tc)
    tween(tz, "#hj2tag", 0.25, ease="back.out(3)", frm={"scale": 1.0, "svgOrigin": "540 690"}, scale=1.15, yoyo=True, repeat=1)
    TICKS.extend([(tz, "beat")])


def b_weakness_clue():
    """mit Kreide an der Wand: ER GREIFT NIE INS LICHT. (Text aus plot.json: 'Er greift nie ins Licht.')"""
    t0, t1 = 43.45, 47.2
    beat("weakness_clue", t0, t1)
    words = ["ER", "GREIFT", "NIE", "INS", "LICHT."]
    pos = [(330, 700), (660, 700), (540, 880), (330, 1060), (680, 1060)]
    chalk = "".join(f'<text id="ck{k}" x="{x}" y="{y}" text-anchor="middle" font-family="\'Special Elite\'" font-size="{150 if k == 4 else 120}" '
                    f'fill="#eef0f4" opacity="0" transform="rotate({(-3, 2, -2, 3, -4)[k]} {x} {y})">{w}</text>' for k, (w, (x, y)) in enumerate(zip(words, pos)))
    scrib = "".join(f'<path d="M{x},{y} l{dx},{dy}" stroke="#c9ccd6" stroke-width="5" opacity=".5"/>'
                    for x, y, dx, dy in ((160, 1150, 80, -30), (220, 1180, 60, 20), (860, 1150, -40, 60), (900, 1180, 50, -10)))
    inner = (Fo.cellar_wall("cw3", seed=7) + chalk + scrib
             + f'<path d="M140,1150 q400,40 800,-10" stroke="#eef0f4" stroke-width="7" fill="none" opacity=".75"/>'
             + Fo.bulb(540, 300, "bl4") + VIGN)
    sid = scene(t0, t1, inner, cam=(1.06, 1.0), origin="50% 50%", pan=(-30, 0, 30, 0), bg="#2a2e37")
    loop(t0, t1, "#bl4", 1.7, {"rotation": -6, "svgOrigin": "540 140"}, {"rotation": 6})
    for k, w_ in enumerate(("er", "greift", "nie", "ins", "licht")):
        tt = wt(w_, t0)
        tween(tt - 0.05, f"#ck{k}", 0.2, ease="power2.out", frm={"opacity": 0, "scale": 1.2, "transformOrigin": "50% 50%"}, opacity=0.92, scale=1)
        TICKS.append((tt, "type"))


def b_lure():
    """unter den Dielen weint ein Kind – die Lücke liegt im Dunkeln, außerhalb des Lichtkreises"""
    t0, t1 = 47.2, 50.85
    beat("lure", t0, t1)
    hp, hh = hero(330, 1600, 0.85, "suspicious")
    inner = (f'<rect width="{W}" height="{H}" fill="#121116"/>' + Fo.floorboards("fb2", 1380, gap_x=820, gap_w=200)
             + f'<ellipse id="lcirc" cx="330" cy="1600" rx="330" ry="90" fill="#fff1c4" opacity=".22"/>'
             + f'<rect x="620" y="0" width="460" height="1920" fill="#000" opacity=".45"/>'
             + "".join(f'<path class="sob" d="M{760 + k*40},{1480 - k*30} q30,-40 60,0" stroke="#a9c6e8" stroke-width="6" fill="none" opacity="0"/>' for k in range(3))
             + Fo.bulb(330, 320, "bl5") + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.08), origin="70% 75%", bg="#121116")
    loop(t0, t1, "#bl5", 2.0, {"rotation": -2, "svgOrigin": "330 160"}, {"rotation": 2})
    tfl = wt("flackert", t0)
    flicker("#bl5g", tfl - 0.05, [(0, 0.2), (0.08, 1), (0.16, 0.3), (0.3, 1), (0.42, 0.4), (0.5, 1)])
    TICKS.append((tfl, "glitch"))
    tw_ = wt("weint", t0)
    for tt in (tw_, tw_ + 0.8, tw_ + 1.6):
        tween(tt, f"#{sid} .sob", 0.7, ease="power1.out", frm={"opacity": 0.8, "y": 0}, opacity=0, y=-50, stagger=0.1)
    K.look(hp, tw_ + 0.1, 40)
    K.startle(hp, wt("kind", t0))
    K.expr(hp, wt("kind", t0) + 0.2, "fear")
    TICKS.append((wt("kind", t0), "sting"))


def b_decision_lure():
    t0, t1 = 50.85, DEC_END
    beat("decision_lure", t0, t1)
    tcd = 54.55
    res = "DU HILFST IHM." if PATH == "A" else "DU BLEIBST IM LICHT."
    card = (f'<rect width="{W}" height="{H}" fill="#000" opacity=".55"/>'
            f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text id="dq" x="540" y="430" font-size="88" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">WAS TUST DU?</text>'
            f'<g id="dA" opacity="0"><rect id="dAr" x="70" y="560" width="440" height="560" rx="24" fill="#120a0c" stroke="#5a5e6e" stroke-width="8"/>'
            f'<text x="290" y="680" font-size="110" fill="#ffd0d0">A</text>'
            f'<path d="M200,880 Q290,850 380,880 Q290,910 200,880z" fill="#000" stroke="#a9c6e8" stroke-width="5"/>'
            f'<path d="M290,750 V840 M260,810 L290,845 L320,810" stroke="#fff" stroke-width="10" fill="none"/>'
            f'<text x="290" y="1030" font-size="40" fill="#fff">IHM</text><text x="290" y="1078" font-size="40" fill="#fff">HELFEN</text></g>'
            f'<g id="dB" opacity="0"><rect id="dBr" x="570" y="560" width="440" height="560" rx="24" fill="#0a0c12" stroke="#5a5e6e" stroke-width="8"/>'
            f'<text x="790" y="680" font-size="110" fill="{GOLD}">B</text>{Fo.bulb(790, 860, "dbb", cord=110)}'
            f'<text x="790" y="1030" font-size="40" fill="#fff">IM LICHT</text><text x="790" y="1078" font-size="40" fill="#fff">BLEIBEN</text></g>'
            + "".join(f'<text id="dc{k}" x="540" y="1290" font-size="120" fill="{RED}" opacity="0">{3 - k}</text>' for k in range(3))
            + '</g>' + stamp("dres", res, 1290, fs=56, rot=-4))
    inner = (f'<rect width="{W}" height="{H}" fill="#121116"/>' + Fo.floorboards("fb3", 1380, gap_x=820, gap_w=200) + card + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.04), bg="#121116")
    pop("#dq", t0 + 0.1, "540 400")
    tween(wt("hilfst", 50.8) - 0.1, "#dA", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -200}, opacity=1, x=0)
    tween(wt("bleibst", 50.8) - 0.1, "#dB", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 200}, opacity=1, x=0)
    TICKS.extend([(t0 + 0.1, "boom"), (wt("hilfst", 50.8), "whoosh"), (wt("bleibst", 50.8), "whoosh")])
    for k in range(3):
        tt = tcd + k * 0.45
        at(tt, f"#dc{k}", opacity=1); at(tt + 0.42, f"#dc{k}", opacity=0)
        tween(tt, f"#dc{k}", 0.2, ease="back.out(3)", frm={"scale": 1.6, "svgOrigin": "540 1250"}, scale=1)
        TICKS.append((tt, "count"))
    tl = tcd + 1.4
    win, lose = ("dA", "dB") if PATH == "A" else ("dB", "dA")
    at(tl, f"#{win}r", attr={"stroke": RED}); tween(tl, f"#{win}", 0.25, ease="back.out(3)", frm={"scale": 1, "svgOrigin": f"{290 if PATH == 'A' else 790} 840"}, scale=1.08)
    tween(tl, f"#{lose}", 0.25, opacity=0.2)
    TICKS.append((tl, "count_hi"))
    stamp_in("dres", tl + 0.3, 1290, sid)


# ================================================================= B: der einzelne Hausschuh – kein Kind
def b_see_through_lure():
    """B: vor der Lücke steht ein einzelner Hausschuh – derselbe, der in seiner Kuppel stand. Kein Kind."""
    t0, t1 = DEC_END, 59.65 + SB
    beat("see_through_lure", t0, t1)
    ts = wt("aus", t0) - 0.1
    up, uw = under_at(620, 1260, 0.9, slipper=False)
    inner = (f'<rect width="{W}" height="{H}" fill="#0d0c10"/>' + Fo.planks(0, 1000, 1080, 920, "#2e251d", 80, "#1c1611")
             + f'<g>{uw}</g>' + C.slipper_svg("stsl", 300, 1275, 1.9) + VIGN)
    sid = scene(t0, ts, inner, cam=(1.0, 1.1), origin="40% 65%", bg="#0d0c10")
    arms_set(up, t0, 0)
    K.monster_life(MON, up, t0, ts, seed=7)
    th = wt("hausschuh", t0)
    tween(th - 0.15, "#stsl", 0.3, ease="back.out(2.5)", frm={"scale": 0.9, "svgOrigin": "300 1275"}, scale=1)
    tween(th, f"#{sid}c", 0.5, ease="power2.out", frm={"scale": 1.0}, scale=1.1, late=True)
    TICKS.extend([(th, "sting")])
    # Rückblende: derselbe Hausschuh stand in Kuppel 011 (Nahaufnahme am Anfang)
    up2 = uid("U")
    inside = (f'<path d="M150,1380 Q540,1320 930,1380z" fill="#11131a"/>'
              f'<g transform="translate(540,1325) scale(1.15)">{C.underneath(up2, slit=True, slipper=False)}</g>' + C.slipper_svg("stsl2", 250, 1352, 1.25))
    inner = (f'<rect width="{W}" height="{H}" fill="#0a0c13"/>' + DL.big_dome(540, 1380, 940, 1110, inside, "std")
             + f'<rect width="{W}" height="{H}" fill="#7d93ad" opacity=".3" style="mix-blend-mode:color"/>'
             + f'<circle cx="250" cy="1330" r="130" fill="none" stroke="{RED}" stroke-width="8"/>'
             + VIGN)
    sid = scene(ts, t1, inner, cam=(1.25, 1.35), origin="24% 69%", bg="#0a0c13")
    overlay(ts, t1, svg(f'<text x="540" y="420" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">KAMMER {M["id"]}</text>'), z=7)
    arms_set(up2, ts, 0.2)
    flash(ts, "#fff", 0.6, 0.2)
    TICKS.extend([(ts, "glitch")])


def b_hunt():
    t0, t1 = 59.65 + SB, 65.1 + SB
    beat("hunt", t0, t1)
    # die Glühbirne platzt
    tb = 60.55 + SB
    inner = f'<rect width="{W}" height="{H}" fill="#121116"/>' + f'<g transform="translate(540,900) scale(2.6) translate(-540,-900)">{Fo.bulb(540, 900, "bl6", cord=600)}</g>' + VIGN
    sid = scene(t0, tb, inner, cam=(1.0, 1.08), bg="#121116")
    tp = wt("platzt", t0)
    flicker("#bl6g", tp - 0.5, [(0, 0.3), (0.1, 1), (0.2, 0.2), (0.3, 1)])
    at(tp, "#bl6g", opacity=0); at(tp, "#bl6gl", opacity=0.2)
    flash(tp, "#fff", 0.9, 0.2)
    blackout(tp + 0.15, tb)
    TICKS.extend([(tp, "glass")])
    # im Dunkeln schießen die Arme aus dem Boden
    ts = 61.15 + SB
    hp, hh = hero(250, 1650, 0.85, "fear")
    up, uw = under_at(760, 1580, 0.95, slipper=True)
    inner = (f'<rect width="{W}" height="{H}" fill="#08080b"/>' + Fo.floorboards("fb4", 1380, gap_x=2000)
             + f'<rect width="{W}" height="{H}" fill="#000" opacity=".45"/><g id="hgu">{uw}</g><g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(tb, ts, inner, cam=(1.0, 1.08), origin="60% 60%", bg="#08080b")
    arms_set(up, tb, 0)
    ta = tb + 0.05
    arms_out(up, ta, 0.25, 0, 0.95)
    tween(ta, f"#{up}al", 0.25, ease="power3.out", rotation=-28, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    K.startle(hp, ta + 0.1)
    shake(f"#{sid}c", ta + 0.1, 22, 9)
    flash(ta + 0.1, RED, 0.45, 0.3)
    TICKS.extend([(ta + 0.1, "boom")])
    # du drehst die Sanduhr: Zeit steht
    tf = 62.5 + SB
    sid, p = hourglass_close(ts, tf, bg=f'<rect width="{W}" height="{H}" fill="#08080b"/>')
    K.item_life("timekeeper", p, ts, tf)
    td = wt("drehst", ts - 0.2)
    tween(td, f"#{p}rot", 0.4, ease="power2.inOut", rotation=180, svgOrigin="540 960")
    flash(td + 0.42, "#b9c6ff", 0.6, 0.5)
    at(td + 0.42, "#sp0", opacity=0.15)
    TICKS.extend([(td, "whoosh")])
    WIN["_timestop"] = (round(td + 0.42, 3),)
    # alles steht still – nur du nicht
    hp, hh = hero(160, 1660, 0.85, "determined")
    up, uw = under_at(760, 1580, 0.95, slipper=True)
    dust = "".join(f'<circle cx="{(k * 137) % 1080}" cy="{500 + (k * 211) % 1100}" r="{3 + k % 4}" fill="#cfd6ea" opacity=".5"/>' for k in range(36))
    inner = (f'<rect width="{W}" height="{H}" fill="#08080b"/>' + Fo.floorboards("fb5", 1380, gap_x=2000)
             + f'<g>{uw}</g>{dust}'
             + f'<rect width="{W}" height="{H}" fill="#5a6c9a" opacity=".35" style="mix-blend-mode:color"/>'
             + f'<g id="w{hp}">{hh}</g>'
             + f'<text id="frz" x="540" y="430" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="#cfd6ea" letter-spacing="10" opacity="0">ZEIT STEHT</text>' + VIGN)
    sid = scene(tf, t1, inner, cam=(1.0, 1.04), origin="40% 60%", bg="#08080b")
    arms_set(up, tf, 0.95)
    at(tf, f"#{up}al", rotation=-28, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    at(tf, f"#{up}ar", rotation=-18, svgOrigin=_o(C.PIVOT["underneath"]["ar"]))
    tween(tf + 0.1, "#frz", 0.4, frm={"opacity": 0}, opacity=0.9)
    tn = wt("nur", tf)
    K.walk(hp, tn - 0.2, t1, 950, step=0.22, run=True)


def b_travel():
    """raus, zur Tankstelle – die Welt steht still, nur du rennst; am Lichtrand läuft die Zeit wieder"""
    t0, t1 = 65.1 + SB, 67.0 + SB
    beat("travel", t0, t1)
    hp, hh = hero(-100, 1780, 0.8, "determined")
    sid, p = forest_scene(t0, t1, Fo.gas_station(780, 1430, 0.5, pid="gs1") + f'<g id="w{hp}">{hh}</g>', seed=13, cam=(1.0, 1.1),
                          origin="70% 60%", fog_amp=0,
                          front=f'<rect id="trt" width="{W}" height="{H}" fill="#5a6c9a" opacity=".38" style="mix-blend-mode:color"/>')
    K.walk(hp, t0, t1, 820, step=0.2, run=True)
    tl = wt("tankstelle", t0) + 0.5
    tween(tl - 0.1, "#trt", 0.3, opacity=0)
    flash(tl, "#fff6d8", 0.8, 0.4)
    TICKS.extend([(tl, "land")])


def b_counter():
    """auf erhelltem Boden bist du sicher: die Arme greifen aus dem Gully bis an den Lichtrand – und zucken zurück wie verbrannt"""
    t0, t1 = 67.0 + SB, 70.4 + SB
    beat("counter", t0, t1)
    hp, hh = hero(400, 1640, 0.85, "fear")
    up, uw = under_at(900, 1700, 0.55, slipper=False)
    inner = (f'<rect width="{W}" height="{H}" fill="#07080c"/><rect y="1350" width="1080" height="570" fill="#15171c"/>'
             + Fo.gas_station(330, 1500, 0.9, pid="gs2")
             + f'<rect x="830" y="1660" width="140" height="44" rx="6" fill="#000" stroke="#3a3f4c" stroke-width="5"/>'
             + "".join(f'<path d="M{846 + k*22},1664 V1700" stroke="#3a3f4c" stroke-width="4"/>' for k in range(6))
             + f'<g id="cu">{uw}</g><g id="w{hp}">{hh}</g>'
             + f'<path d="M790,1380 L830,1920" stroke="#fff6d8" stroke-width="5" opacity=".35" stroke-dasharray="14 10"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.06), origin="60% 70%", bg="#07080c")
    at(t0, f"#{up}gap", opacity=0)
    arms_set(up, t0, 0)
    ta = wt("finger", t0)
    arms_out(up, ta, 0.4, 0, 0.75)
    tween(ta, f"#{up}al", 0.4, ease="power3.out", rotation=-48, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    tween(ta, f"#{up}ar", 0.4, ease="power3.out", rotation=-30, svgOrigin=_o(C.PIVOT["underneath"]["ar"]))
    K.look(hp, ta + 0.1, 40)
    tr = wt("licht", t0)
    tw_ = wt("verbrennen", t0)
    for side in ("fal", "far"):
        loop(ta + 0.4, tw_ - 0.2, f"#{up}{side}", 0.15, {"scaleY": 1, "svgOrigin": "0 -960"}, {"scaleY": 0.8})
    tween(tw_ - 0.3, f"#{up}al", 0.15, ease="power4.out", rotation=-20, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    tween(tw_ - 0.3, f"#{up}ar", 0.15, ease="power4.out", rotation=-5, svgOrigin=_o(C.PIVOT["underneath"]["ar"]))
    arms_out(up, tw_, 0.35, 0.75, 0, ease="power3.in")
    shake("#cu", tw_ - 0.3, 10, 5)
    K.relief(hp, tw_ + 0.4)
    # verbrennen: Glut an den Fingerspitzen, Rauch steigt
    for k, (x, y) in enumerate(((690, 1300), (740, 1250), (800, 1290))):
        inner_burn = (f'<g id="brn{k}" opacity="0"><circle cx="{x}" cy="{y}" r="26" fill="#ff8a2a" opacity=".7"/>'
                      f'<circle cx="{x}" cy="{y}" r="12" fill="#ffe28a"/></g>'
                      f'<circle id="smk{k}" cx="{x}" cy="{y}" r="22" fill="#9aa0b0" opacity="0"/>')
        overlay(tw_ - 0.35, t1, svg(inner_burn), z=3)
        at(tw_ - 0.35, f"#brn{k}", opacity=1); tween(tw_ - 0.1, f"#brn{k}", 0.3, opacity=0)
        tween(tw_ - 0.2 + k * 0.05, f"#smk{k}", 1.2, ease="power1.out", frm={"opacity": 0.6, "y": 0, "scale": 0.6, "transformOrigin": "50% 50%"}, opacity=0, y=-260, scale=2.2)
    TICKS.extend([(ta, "boom"), (tr, "beat"), (tw_ - 0.3, "glitch")])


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
    """Endkarte 'MONSTER MEMORY UPDATED': was diese Folge freigeschaltet hat (aus memory.py, nie erfunden)"""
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
        t0, t1 = 70.4 + SB, 74.0 + SB
        beat("ending", t0, t1)
        ending_screen(t0, t1, True, ["DU HAST SEINE SCHWÄCHE GENUTZT:", "ER GREIFT NIE INS LICHT."])
        memory_update(t0 + 1.55, t1, 1300)
    else:
        t0, t1 = 61.6, 66.4
        beat("ending", t0, t1)
        ending_screen(t0, t1, False, ["WARUM? ER GREIFT NIE INS LICHT –", "UND DU WARST IM DUNKELN."])
        o = f'<g id="efsl" opacity="0">{C.slipper_svg("efs", 400, 1620, 1.4)}{C.slipper_svg("efs2", 680, 1620, 1.4)}</g>'
        tm = t0 + 2.6
        overlay(t0 + 1.9, tm + 0.25, svg(o), z=5)
        tween(t0 + 2.0, "#efsl", 0.4, frm={"opacity": 0, "y": 40}, opacity=1, y=0)   # jetzt stehen ZWEI Schuhe vor dem Spalt
        tween(tm, "#efsl", 0.25, ease="power2.in", opacity=0, y=40)
        memory_update(tm + 0.1, t1, 1300)


def b_another_subject():
    """Cliffhanger v4: „Aber das System hat gerade eine zweite offene Kammer gemeldet.“ – Monitor an der Tankstelle
    springt auf den Labor-Alarm, ein zweiter Feed (orange, Silhouette ???) wird rot – ANOTHER SUBJECT IS AWAKE."""
    t0, t1 = 74.0 + SB, 76.9 + SB + 0.4
    beat("another_subject", t0, t1)
    tz = wt("zweite", t0)
    feed = (f'<g id="asf"><rect x="250" y="720" width="580" height="420" fill="#05060a"/>'
            f'<rect x="250" y="720" width="580" height="420" fill="url(#cl_orange)" opacity=".8"/>'
            f'<g transform="translate(540,1130) scale(0.38)" style="filter:drop-shadow(0 0 10px #ff8a1e)">{G.monster_glyph("unknown_x", "asg", None, "#ff8a1e")[0]}</g>'
            + "".join(f'<rect x="250" y="{720 + k}" width="580" height="2" fill="#000" opacity=".35"/>' for k in range(0, 420, 6))
            + f'<text x="270" y="760" font-family="Montserrat" font-weight="900" font-size="30" fill="#fff">KAMMER ???</text>'
            f'<circle id="asled" cx="800" cy="750" r="12" fill="{GREEN}"/></g>')
    mon = (f'<rect x="200" y="660" width="680" height="530" rx="20" fill="#12151d" stroke="{INK}" stroke-width="10"/>{feed}'
           f'<rect x="500" y="1190" width="80" height="140" fill="#12151d" stroke="{INK}" stroke-width="6"/>')
    box = (f'<g id="asbx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
           f'<rect x="120" y="470" width="840" height="150" rx="14" fill="#1a0a02" stroke="{SL.WARN}" stroke-width="7"/>'
           f'<text x="540" y="530" font-size="34" letter-spacing="4" fill="{SL.WARN}">SYSTEM-MELDUNG</text>'
           f'<text x="540" y="590" font-size="46" fill="#fff">ZWEITE KAMMER: OFFEN</text></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#07080c"/><circle cx="540" cy="930" r="700" fill="url(#cg_orange)" opacity=".25"/>'
             + mon + box + f'<rect id="asred" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.12), origin="50% 50%", bg="#07080c")
    flicker("#asf", t0, [(0, 0.2), (0.08, 1), (0.16, 0.4), (0.24, 1)])
    at(tz, "#asled", attr={"fill": RED})
    tween(tz, "#asbx", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 1.4, "svgOrigin": "540 545"}, opacity=1, scale=1)
    t = tz
    while t < t1:
        at(t, "#asred", opacity=0.45); at(t + 0.3, "#asred", opacity=0.1)
        t += 0.6
    ta = tz + 0.7
    g = (f'<g id="asw" data-layout-allow-overlap opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
         + "".join(f'<text id="as{k}" x="540" y="290" font-size="76" fill="{c}" {s_}>ANOTHER SUBJECT</text>' for k, (c, s_) in enumerate(
             (("#2ef0ff", 'opacity=".7"'), ("#ff1030", 'opacity=".8"'), ("#fff", 'stroke="#000" stroke-width="6" paint-order="stroke"'))))
         + f'<text x="540" y="385" font-size="88" fill="{RED}" stroke="#000" stroke-width="6" paint-order="stroke">IS AWAKE.</text></g>')
    overlay(ta, t1, svg(g), z=5)
    at(ta, "#asw", opacity=1)
    tween(ta, "#asw", 0.2, ease="back.out(3)", frm={"scale": 1.5, "svgOrigin": "540 340"}, scale=1)
    rng = random.Random(5)
    t = ta
    while t < t1 - 0.05:
        d = rng.choice((4, 8, 12))
        at(t, "#as0", x=-d); at(t, "#as1", x=d)
        t = round(t + 0.08, 3)
    shake(f"#{sid}c", tz, 14, 6)
    TICKS.extend([(t0, "glitch"), (tz, "beep"), (tz + 0.05, "boom"), (ta, "glitch"), (ta, "boom")])


def b_vote():
    if PATH == "B":
        t0, t1 = 77.3 + SB, TOTAL
        q = ST.NEXT_QUESTION[2]
        cards = [("A", q["A"], "gas"), ("B", q["B"], "road")]
        head = [("TANKSTELLE", "TANKSTELLE"), ("ODER STRASSE?", "STRASSE?")]
    else:
        t0, t1 = 66.4, TOTAL
        cards = [("A", "IHM HELFEN", "gap"), ("B", "IM LICHT BLEIBEN", "bulb")]
        head = [("WAS HÄTTEST", None), ("DU GETAN?", "GETAN?")]
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06), big_text("vq", head, 260, 80)]
    for k, (letter, txt, icon) in enumerate(cards):
        x = 70 + k * 500
        art = {"gas": f'<g transform="translate({x + 220},900) scale(.3)">{Fo.gas_station(-100, 0, 1.0, pid="vg")}</g>',
               "road": f'<path d="M{x + 120},960 L{x + 200},720 L{x + 240},720 L{x + 320},960z" fill="#2a2e37"/>'
                       f'<path d="M{x + 220},950 V900 M{x + 220},860 V820 M{x + 220},780 V750" stroke="#e8ebf2" stroke-width="8"/>',
               "gap": f'<path d="M{x + 110},860 Q{x + 220},830 {x + 330},860 Q{x + 220},890 {x + 110},860z" fill="#000" stroke="#a9c6e8" stroke-width="5"/>',
               "bulb": Fo.bulb(x + 220, 860, "vbb", cord=110)}[icon]
        lines = K.wrap_words(txt, 14)
        o.append(f'<g id="vc{k}" opacity="0"><rect id="vc{k}r" x="{x}" y="480" width="440" height="760" rx="24" fill="#0c0d12" stroke="#3a3f4c" stroke-width="8"/>'
                 f'<text x="{x + 220}" y="610" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="110" fill="{RED if k else "#fff"}">{letter}</text>{art}'
                 + "".join(f'<text x="{x + 220}" y="{1110 + j*50}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{min(42, int(400 / (0.7 * max(len(l) for l in lines))))}" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
                 + '</g>')
    o.append(f'<g id="vct" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="70" y="1300" width="940" height="140" rx="22" fill="{RED}"/>'
             f'<text x="540" y="1366" font-size="46" fill="#fff">{"SCHREIB A ODER B IN DIE" if PATH == "B" else "SCHREIB ES IN DIE"}</text>'
             f'<text x="540" y="1418" font-size="46" fill="#fff">KOMMENTARE</text></g>'
             f'<g id="vnx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="1560" font-size="32" fill="#9aa0b0" letter-spacing="3">{"DIE MEHRHEIT ENTSCHEIDET FOLGE 3" if PATH == "B" else "NÄCHSTE FOLGE"}</text>'
             f'<text x="540" y="1630" font-size="54" fill="{RED}">FOLGE 3: 03:17 AM</text>'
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
    tween(t1 - 0.6, f"#{sid}", 0.6, ease="power1.in", opacity=0, late=True)
    TICKS.append((t0 + 0.1, "boom"))


# ================================================================= A: du bückst dich
def b_follow_lure():
    t0, t1 = DEC_END, 58.9
    beat("follow_lure", t0, t1)
    hp, hh = hero(330, 1600, 0.85, "unsure")
    inner = (f'<rect width="{W}" height="{H}" fill="#121116"/>' + Fo.floorboards("fb6", 1380, gap_x=820, gap_w=200)
             + f'<ellipse cx="330" cy="1600" rx="330" ry="90" fill="#fff1c4" opacity=".22"/>'
             + f'<rect x="620" y="0" width="460" height="1920" fill="#000" opacity=".45"/>'
             + Fo.bulb(330, 320, "bl7") + f'<g id="w{hp}">{hh}</g>' + VIGN)
    scene(t0, t1, inner, cam=(1.0, 1.1), origin="70% 75%", bg="#121116")
    loop(t0, t1, "#bl7", 2.0, {"rotation": -2, "svgOrigin": "330 160"}, {"rotation": 2})
    K.walk(hp, t0, t0 + 1.0, 380, step=0.5)
    K.hide(hp, wt("kniest", t0) - 0.1, 0.5)
    K.expr(hp, wt("weinen", t0), "fear")
    TICKS.append((wt("auf", t0), "beat"))


def b_caught():
    t0, t1 = 58.9, 61.6
    beat("caught", t0, t1)
    up, uw = under_at(560, 1500, 0.9, slipper=False)
    shoe = (f'<g transform="translate(300,1490)"><rect x="-40" y="-420" width="90" height="380" fill="#1e2028" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-60,-40 L120,-40 Q170,-30 170,0 L-60,0z" fill="#0d0d11" stroke="{INK}" stroke-width="6"/></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#060508"/>' + Fo.planks(0, 1500, 1080, 420, "#241c16", 70, "#150f0b")
             + shoe + f'<g>{uw}</g><circle cx="540" cy="1500" r="700" fill="url(#redglow)" opacity=".15"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.2), origin="40% 75%", ease="power2.in", bg="#060508")
    arms_set(up, t0, 0)
    tf = wt("flüstert", t0)
    arms_out(up, tf - 0.2, 0.4, 0, 0.12)
    K.monster_life(MON, up, tf + 0.2, t1, seed=9)
    tk = wt("namen", t0)
    arms_out(up, tk - 0.1, 0.15, 0.12, 0.6)
    tween(tk - 0.1, f"#{up}al", 0.15, ease="power4.out", rotation=-40, svgOrigin=_o(C.PIVOT["underneath"]["al"]))
    shake(f"#{sid}c", tk, 28, 12)
    flash(tk, RED, 0.6, 0.4)
    blackout(tk + 0.3, t1)
    TICKS.extend([(tf, "sting"), (tk, "boom")])


BUILDERS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_") and callable(v)}


# ================================================================= HUD: Paar, Uhr, Phase, Minikarte, Sand-Stopps
PHASE_DE = {"ESCAPE": "ESCAPE", "SURVIVAL": "SURVIVAL", "SECRET": "THE SECRET", "HUNT": "THE HUNT", "FINAL": "FINAL SURVIVAL"}


def hud():
    t0 = WIN["arrival"][0] + 0.3
    t1 = WIN["ending"][0]
    S = 0.2
    pts = {k: (v["xy"][0] * S, v["xy"][1] * S) for k, v in U.LOCATIONS.items()}
    lines = "".join(f'<path d="M{pts[a][0]:.0f},{pts[a][1]:.0f} L{pts[b][0]:.0f},{pts[b][1]:.0f}" stroke="#4a5266" stroke-width="2.5" stroke-dasharray="5 4"/>' for a, b in U.PATHS)
    marks = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{"#3a3f4c" if U.LOCATIONS[k]["lab"] else "#6a7186"}"/>' for k, (x, y) in pts.items() if k != "zone")
    zx, zy = pts["zone"]
    mm = (f'<svg width="200" height="280" viewBox="0 0 200 280"><rect width="200" height="280" rx="12" fill="#0b0c10" opacity=".9"/>'
          f'<ellipse cx="{pts["lake"][0] + 4:.0f}" cy="{pts["lake"][1]:.0f}" rx="22" ry="14" fill="#223040"/>{lines}{marks}'
          f'<g><circle cx="{zx:.0f}" cy="{zy:.0f}" r="13" fill="none" stroke="{RED}" stroke-width="3"/>'
          f'<path d="M{zx - 7:.0f},{zy - 7:.0f} l14,14 m0,-14 l-14,14" stroke="{RED}" stroke-width="3"/></g>'
          f'<circle id="mmd" cx="0" cy="0" r="8" fill="{RED}" stroke="#fff" stroke-width="2"/></svg>')
    labels = "".join(f'<span id="mml_{k}">{U.SHORT[k]}</span>' for k in U.LOCATIONS)
    phases = "".join(f'<span id="ph_{k}">PHASE · {v}</span>' for k, v in PHASE_DE.items())
    pips = "".join(f'<i id="sp{k}"></i>' for k in range(3))
    html = (f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="r">{M["name"].replace("THE ", "")}</span> + <span class="o">{DI["name"]}</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div><div class="ph">{phases}</div>'
            f'<div class="mm">{mm}<div class="mml">{labels}</div></div>'
            f'<div class="sand"><span>STOPPS</span>{pips}</div></div>')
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
    loop(t0, t1, "#mmd", 0.5, {"opacity": 1}, {"opacity": 0.4}, ease="steps(1)")
    if "_timestop" in WIN:                       # der erste Stopp ist verbraucht: 3 -> 2
        ts = WIN["_timestop"][0]
        tween(ts, ".sand", 0.5, frm={"scale": 1.3, "borderColor": "#ffffff"}, late=True, scale=1, borderColor=GOLD)
    d0, d1 = WIN["decision_lure"]
    tween(d0, "#hud", 0.2, opacity=0); tween(d1, "#hud", 0.3, opacity=1)
    return html


# ================================================================= captions (story words, synced)
# [FB] 18.12.: Schlüsselwörter nach Bedeutung gefärbt – GEFAHR rot, ÜBERLEBEN grün, UNBEKANNT violett, WARNUNG orange
CAP_COL = {}
for cls, words in (("r", "underneath pech ding verfolgt nacht chance kind weint hausschuh finger namen dunkeln platzt verbrennen nie greift"),
                   ("g", "überleben überlebt licht sanduhr zeit still tankstelle raus beobachtungsturm wald"),
                   ("v", "kammer kammern raum fehlt bauplan jacke deine etikett fünf zweite offene sechsundzwanzig dielen"),
                   ("o", "labor gefangen sicherheitskammer geöffnet system zufall kreide flackert birne gemeldet")):
    for w_ in words.split():
        CAP_COL[w_] = cls


def captions(mute):
    words, tag = [], False
    for w in WORDS:                       # Regie-Tags wie "[ruhig, leise, ...]" nie in die Untertitel ([FB])
        if w["text"].startswith("["):
            tag = True
        if not tag and not any(a <= w["fs"] < b for a, b in mute):
            words.append(w)
        if w["text"].endswith("]"):
            tag = False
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
            # an einem Komma trennen (Sinneinheit), sonst in der Mitte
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
            parts.append(f'<b id="{cid}w{wi}"{cls}>{w["text"].upper().replace(chr(34), "")}</b>')
            tween(max(start, w["fs"] - 0.02), f"#{cid}w{wi}", 0.16, ease="back.out(3)", frm={"scale": 1.16}, late=True, scale=1)
        html.append(f'<div id="{cid}" class="clip cap" data-start="{start}" data-duration="{round(end - start, 3)}" data-track-index="4"><span>{" ".join(parts)}</span></div>')
        tween(start, f"#{cid} span", 0.14, ease="power2.out", frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    return "".join(html)


CSS_EXTRA = """
.cap .g{color:#46ff6e}.cap .v{color:#b77bff}.cap .o{color:#ff8a1e}
#hud .ph{position:absolute;top:278px;left:36px;font-weight:900;font-size:24px;letter-spacing:2px;color:#fff;background:rgba(10,10,14,.88);
 border:2px solid #ff2a2a;border-radius:10px;padding:6px 14px;transform-origin:0 50%;min-width:330px;height:46px}
#hud .ph span{position:absolute;left:14px;top:8px;white-space:nowrap}
#hud .mm{position:absolute;top:150px;right:36px;width:200px;border:2px solid #3a3f4c;border-radius:12px;overflow:hidden;background:#0b0c10}
#hud .mm svg{display:block}
#hud .mml{position:relative;height:38px;border-top:2px solid #3a3f4c}
#hud .mml span{position:absolute;inset:0;text-align:center;line-height:38px;font-weight:900;font-size:19px;color:#e8ebf2;letter-spacing:1px}
#hud .sand{position:absolute;top:490px;right:36px;width:200px;display:flex;align-items:center;gap:8px;justify-content:center;font-weight:900;font-size:19px;
 color:#e8be55;background:rgba(10,10,14,.88);border:2px solid #e8be55;border-radius:10px;padding:8px 10px;transform-origin:100% 50%;letter-spacing:1px}
#hud .sand i{display:inline-block;width:16px;height:26px;border-radius:3px;background:#e8be55;border:2px solid #0b0c10}
"""


# ================================================================= sound plan (placed effects; mix.py only renders it)
def sound_plan():
    """[(file, src_a, src_b, film_t, gain_db, extra_filter)] – every sound has its picture"""
    S = []

    def add(f, t, g=0, a=0, b=None, fx=""):
        S.append((f, a, b, round(t, 3), g, fx))
    # Kuppel-Labor: Brummen (Bett), Signaltöne pro Sprung (ticks.json), Stille vor dem Ausbruch
    add("sfx_sting1.mp3", 0.05, -8)
    add("sfx_alarm.mp3", HOOK_ALARM, -6, 0, 3.4, ",afade=t=out:st=2.8:d=0.6")
    add("sfx_sting2.mp3", SC_STOP, -6)
    add("sfx_scratch.mp3", wt("underneath", RV_T0) + 0.2, -6, 0, 1.6, ",afade=t=out:st=1.2:d=0.4")
    add("sfx_sting1.mp3", wt("pech", RV_T0) - 0.05, -3)
    # Ausbruch: Alarm, drei Schläge, Zerspringen, Untersicht
    add("sfx_alarm.mp3", BO_T0 + 0.35, -2, 0, 3.6, ",afade=t=out:st=3.0:d=0.6")
    for ts in (14.8 + BO_D, 15.25 + BO_D, 15.62 + BO_D):
        add("sfx_crack.mp3", ts - 0.02, -2 if ts < 15.6 + BO_D else 1, 0, 0.6, ",afade=t=out:st=0.4:d=0.2")
    add("sfx_shatter.mp3", BO_SH, 3)
    add("sfx_sting4.mp3", BO_LOW, 1)
    add("sfx_scratch.mp3", BO_LOW + 0.1, 2, 0, 1.8, ",afade=t=out:st=1.4:d=0.4")
    add("sfx_alarm.mp3", BO_HERO, -9, 0, 4.5, ",afade=t=out:st=3.9:d=0.6")
    add("sfx_run.mp3", wt("überleben", BO_HERO), -5, 0, 1.4, ",afade=t=out:st=1.0:d=0.4")
    add("sfx_door.mp3", IR_STOP, -4, 0, 1.0)
    add("sfx_door.mp3", wt("raus", 30.0), -3, 0, 1.0)
    add("sfx_run.mp3", 30.7, -6, 0, 1.7, ",afade=t=out:st=1.3:d=0.4")
    add("sfx_sting2.mp3", wt("jacke", 37.5) - 0.4, -4)
    add("sfx_bulb.mp3", wt("flackert", 47.0) - 0.05, -8, 0, 0.6, ",afade=t=out:st=0.4:d=0.2")
    add("sfx_child.mp3", wt("weint", 47.0) - 0.4, -3, 0.5, 6.5, ",lowpass=f=2400,aecho=0.8:0.6:60:0.3,afade=t=in:d=0.3,afade=t=out:st=5.2:d=0.8")
    if PATH == "B":
        add("sfx_sting1.mp3", wt("hausschuh", DEC_END) - 0.05, -6)
        add("sfx_sting4.mp3", wt("nie", 58.9) - 0.1, -4)
        add("sfx_bulb.mp3", wt("platzt", 59.5 + SB) - 0.08, 2, 0, 2.5)
        add("sfx_sting4.mp3", 60.6 + SB, -2)
        add("sfx_scratch.mp3", 60.6 + SB, 3, 1.0, 2.0, ",afade=t=out:st=0.8:d=0.2")
        add("sfx_timestop.mp3", wt("drehst", 60.9 + SB), 2, 0, 3.6, ",afade=t=out:st=3.0:d=0.6")
        add("sfx_run.mp3", 64.0 + SB, -4, 0, 3.0, ",afade=t=out:st=2.4:d=0.6")
        add("sfx_scratch.mp3", wt("finger", 67.0 + SB) - 0.1, 2, 4.0, 6.4, ",afade=t=out:st=1.9:d=0.4")
        add("sfx_sting3.mp3", wt("verbrennen", 67.0 + SB) - 0.2, -6)
        add("sfx_sting1.mp3", WIN["ending"][0] + 0.4, -6)
        add("sfx_alarm.mp3", wt("zweite", 74.0) - 0.1, -6, 0, 2.6, ",afade=t=out:st=2.0:d=0.6")
        add("sfx_sting2.mp3", wt("gemeldet", 74.0), -2)
    else:
        add("sfx_scratch.mp3", wt("flüstert", 58.9) - 0.2, 3, 0, 2.2, ",afade=t=out:st=1.7:d=0.4")
        add("sfx_sting4.mp3", wt("namen", 58.9) - 0.05, 3)
        add("sfx_sting3.mp3", WIN["ending"][0] + 0.1, -4)
    return S


def music_plan():
    """dynamische Musik ([FB] 18.12.): dunkel am Anfang, steigt während der Auswahl, Schlag bei der Enthüllung,
    stärker in Gefahr, zurück bei Entscheidungen, stark beim Cliffhanger. Unter der Stimme immer leiser (Ducking in mix.py)."""
    d0, d1 = WIN["decision_lure"]
    e0 = WIN["ending"][0]
    m = [(0, HOOK_T1, 0.9, 1.1), (SC_T0, SC_STOP, 1.0, 1.9), (SC_STOP, RV_T1, 1.6, 1.2), (BO_T0, BO_T1, 1.5, 1.6),
         (IR_T0, IS_T1, 1.0, 1.3), (IS_T1, d0, 0.55, 0.65), (d0, d1, 0.3, 0.3), (d1, e0, 0.8, 1.0), (e0, TOTAL, 1.2, 1.5)]
    return [(round(a, 3), round(b, 3), la, lb) for a, b, la, lb in m]


def beds():
    """Atmo-Betten: Labor bis zum Schnitt, Wald am Turm draußen + auf der Straße, Neonbrummen an der Tankstelle"""
    arr = WIN["arrival"][0]
    out = {"lab": [(0, arr)], "forest": [(arr, WIN["missing_room"][0])], "station": []}
    if PATH == "B":
        out["forest"].append(WIN["travel"])
        out["station"].append((WIN["travel"][0] + 1.6, WIN["another_subject"][1]))
    return out


def main():
    for b in BEATS:
        if b["id"] not in BUILDERS:
            raise SystemExit(f"Beat ohne Baustein: {b['id']}")
        BUILDERS[b["id"]]()
    K.finish_blinks()
    mute = [WIN["ending"], WIN["vote"], WIN["item_selected"], (BO_HERO, BO_T1), (HOOK_T0, HOOK_T1), (SC_T0, SC_T1), (IR_T0, wt("auch", IR_T0) - 0.1)]   # dort steht der Satz groß im Bild
    extra = hud() + K.film_grain(HERE, TOTAL) + captions(mute)
    html = K.page(TOTAL, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted(TICKS), open(HERE / "assets" / "ticks.json", "w"))
    plan = dict(state=json.loads(STATE_FILE.read_text()), ending=ENDING, reason=REASON, total=TOTAL,
                beats=[dict(b, t=WIN.get(b["id"])) for b in BEATS], vote_before=ST.VOTES[1],
                vo=dict(v4=VO), sfx=sound_plan(), beds=beds(), music=music_plan(),
                draw=DRAW, reel=dict(monster=DL.path(DRAW)[0], item=CT.scan_path("item", DRAW)[0], system="scanlab.py (Monitor-Scanner, Pfad domelab.path) + containment.py (Tresor)"), past_clue=PAST,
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
