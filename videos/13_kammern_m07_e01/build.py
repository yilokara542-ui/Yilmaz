#!/usr/bin/env python3
"""THE LAST NIGHT · 20 KAMMERN · Serie „m07“ Folge 1 „DREH DICH NICHT UM“  (gebaut nach DREHBUCH.md)

Monster vom Nutzer festgelegt: THE WEEPING GIRL (K-07). Gegenstand echt gezogen (draw20.py --series m07,
secrets.SystemRandom, db20/draws20.json): TASCHENLAMPE (ITEM 02). Keine Sonder-Kombination: die Lampe hilft nur mit ihrer
Grundfunktion (Licht im Dunkeln) – sie zeigt die Tränenspur und die eingeritzte Warnung. Die Lösung (Wiegenlied) kommt aus der Umgebung.
Die Auswahl im Bild scrollt über alle 20 Kammern und endet auf K-07 (gespeicherter Folgen-Zustand).

Run:  python3 build.py [episode.json|episode_B.json] [--mix]   ->  index.html (+ assets/mix.m4a)
Alle Zeiten sind FILMZEIT (eine Sprachaufnahme vo_m07.mp3, Stücke in VO_R / VO platziert).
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
WGC = KM.ACC["weeping_girl"]      # Geisterblau
LAMP = "#fff1b8"                  # Licht der Taschenlampe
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
if (MON, ITEM) != ("weeping_girl", "flashlight"):
    raise SystemExit("Dieser Build gehört zu Serie m07 Folge 1 (weeping_girl + flashlight).")
PATH = STATE["path"]                       # sing = weitergehen und singen (SUCCESS), turn = umdrehen und leuchten (FAILED)
M, IT = D.MONSTERS[MON], D.ITEMS[ITEM]
TI = KM.ORDER.index(MON)                    # 6 = K-07
assert D.combo(MON, ITEM) is None          # keine Sonder-Kombination: nur die Grundfunktion (Licht)

# ----------------------------------------------------------------- Sprachplatzierung (Take von, Take bis, Filmstart, Filter)
RAW = json.load(open(HERE / "assets" / "words_m07.json"))["words"]
VO_R = [(0.15, 5.62, 0.20, ""), (5.80, 7.98, 6.00, ""), (8.10, 9.30, 8.55, ""), (9.45, 10.48, 10.53, ""),
        (10.56, 12.30, 12.62, ""), (12.40, 16.22, 14.55, ""), (16.22, 18.36, 18.90, "")]
_COMMON = [(18.36, 23.38, 21.70, ""), (23.38, 27.80, 27.20, ""), (27.80, 31.80, 32.00, ""),
           (31.80, 34.76, 36.80, ""), (34.76, 38.82, 40.40, ""), (38.82, 45.62, 45.00, "")]
DEC_END = 51.85                            # Ende der Entscheidungsfrage; danach 3-2-1
D1 = round(DEC_END + 2.75, 2)              # 54.6: Folge der Entscheidung beginnt
if PATH == "sing":
    VO = _COMMON + [(45.62, 59.80, D1 + 0.1, "")]
    END0 = round(D1 + 0.1 + 59.80 - 45.62 + 0.25, 2)
else:
    VO = _COMMON + [(59.78, 67.94, D1 + 0.1, "")]
    END0 = round(D1 + 0.1 + 67.94 - 59.78 + 0.3, 2)
CTA0 = round(END0 + 4.0, 2)
VO.append((67.94, 70.90, CTA0 + 0.25, ""))
TOTAL = round(CTA0 + 0.25 + 2.96 + 1.3, 2)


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
    '<radialGradient id="orangeg"><stop offset="0" stop-color="#ff8a2a" stop-opacity=".7"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>'
    '</defs>'), 1) if 'id="wgg"' not in K.DEFS else K.DEFS

WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


beat_f = beat


def hero(x, y, s, expr="neutral", item=True, back=False):
    return K.hero_at(x, y, s, expr, item=ITEM if item else None, back=back)


def girl(p, x, y, s, op=1.0):
    """THE WEEPING GIRL (beasts.py), Füße bei (x, y); äußere Gruppe {p}w"""
    return (f'<g id="{p}w" opacity="{op}"><g transform="translate({x},{y}) scale({s})" style="filter:drop-shadow(0 0 14px {WGC}88)">'
            f'{B.draw(MON, p)}</g></g>')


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


# ================================================================= 1–6  LABOR: Kammerwand -> schneller Scroll -> Stopp -> Ausbruch -> Nahaufnahme
# [FB 18.12.] Kein Durchzählen, keine 20 Einzelvorstellungen: die Kamera scrollt schnell über alle 20 Kammern (Schlangenlinie),
# wird langsamer, zögert, und bleibt plötzlich auf der gespeicherten Ziehung stehen. Danach sofort Rotlicht, Alarm, Risse, Ausbruch.
# Alles hier in FILMZEIT (with raw()).
TICKS_RAW, SFX_RAW = [], []
HOPS = {}
SC0 = 5.60                                   # Scroll beginnt (Ende von „…öffnet sich eine.“)
STOP = round(wr("kammer", 9.0) - 0.05, 3)    # „Kammer sieben.“ – hier bleibt die Kamera stehen
LAB_END = round(STOP + 0.62, 3)              # Schnitt in die Ausbruch-Kammer
TSH = round(wr("glas", 11.0) - 0.05, 3)      # „Dann springt das Glas.“
BO_END = 21.40                                # Ende Nahaufnahme / Verschwinden -> Notfallschrank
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
            BM.life(key, f"{p}m{i}_", 0.0, LAB_END, seed=10 + i)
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
        # Uhr springt bei „Heute Nacht“ auf 03:17
        tz = wr("nacht", 3.0) - 0.05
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
                at(ta - d * 0.5, f"#{p}led{prev}", attr={"fill": "#2bd46a"})
            at(ta - d * 0.5, f"#{p}mk{c}", opacity=1)
            at(ta - d * 0.5, f"#{p}dk{c}", opacity=0)
            at(ta - d * 0.5, f"#{p}led{c}", attr={"fill": "#ffd23a"})
            TICKS_RAW.append((round(ta - d * 0.5, 3), "tick"))
            if d >= 0.16 and k < len(path) - 1:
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
    """Spannung -> Rotlicht + Alarm -> Risse -> Glas springt -> sie schwebt heraus, groß -> Nahaufnahme: Haare öffnen sich,
    Augen -> „Danach nur noch ihre Tränen“: sie wird unsichtbar, nur Tropfen fallen und bleiben am Boden"""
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
            f'<text id="{p}n1" x="540" y="276" font-size="84" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">THE <tspan fill="{WGC}">WEEPING GIRL</tspan></text></g>')
    info = (f'<g id="{p}if" opacity="0" font-family="Montserrat" font-weight="900">'
            f'<rect x="80" y="1290" width="920" height="180" rx="14" fill="#07080c" fill-opacity=".92" stroke="{WGC}" stroke-width="4"/>'
            f'<text x="110" y="1342" font-size="28" letter-spacing="3" fill="#9aa0b0">FÄHIGKEIT</text>'
            f'<text x="970" y="1342" text-anchor="end" font-size="28" letter-spacing="3" fill="#9aa0b0">SCHWÄCHE <tspan fill="{RED}" font-size="40">???</tspan></text>'
            f'<text x="110" y="1394" font-size="34" fill="#fff">UNSICHTBAR · NUR IHRE <tspan fill="{WGC}">TRÄNEN</tspan></text>'
            f'<text x="110" y="1442" font-size="34" fill="#fff">WER SICH UMDREHT, WIRD <tspan fill="{RED}">MARKIERT.</tspan></text></g>')
    warn = (f'<g id="{p}wn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<rect x="110" y="150" width="860" height="140" rx="12" fill="#1a0a02" stroke="{WARN}" stroke-width="8"/>'
            f'<text x="540" y="206" font-size="30" letter-spacing="5" fill="{WARN}">WARNUNG · KAMMER {M["kammer"]}</text>'
            f'<text x="540" y="264" font-size="50" fill="#fff">EINDÄMMUNG <tspan fill="{RED}">VERLETZT</tspan></text></g>')
    big = KM.defs(p) + KM.chamber(p, TI, cx0, cy0, cw, ch, lit=True, glass=True)
    mx = f"{p}x_"                                   # dieselbe Zeichnung AUSSERHALB der Kuppel (sonst schneidet die Glasform ab)
    # Tränen: drei fallen aus dem Gesicht, wenn sie verschwindet; Pfützen bleiben auf dem Boden
    hx2, hy2 = 540 + (hx - 540) * 1.3, base + (hy - base) * 1.3 + 110   # Kopf nach dem Austritt
    fy0 = [round(hy2 + 90 + 30 * k) for k in range(3)]
    fx_ = [(500, round(base - 30)), (575, round(base - 8)), (630, round(base - 40))]
    falls = "".join(fall_drop(f"{p}f{k}", x, fy0[k], y, 16) for k, (x, y) in enumerate(fx_))
    pud = f'<g id="{p}pd" opacity="0">' + drops(p + "p", fx_ + [(430, round(base - 12)), (690, round(base - 18)), (540, round(base - 55))], 20, op=0) + '</g>'
    inner = (f'<rect width="{W}" height="{H}" fill="#07080c"/>'
             + "".join(f'<rect x="{x}" y="0" width="26" height="{H}" fill="#101219"/>' for x in range(-20, 1100, 140))
             + f'<circle cx="540" cy="900" r="700" fill="url(#wgg)" opacity=".22"/>' + big
             + f'<g id="{p}cr">' + "".join(f'<path id="{p}k{k}" d="{d}" stroke="#e8fff0" stroke-width="7" fill="none" stroke-dasharray="500" stroke-dashoffset="500" style="filter:drop-shadow(0 0 6px {WGC})"/>' for k, d in enumerate(cracks)) + '</g>'
             + shards + pud
             + f'<g id="{p}ox" opacity="0"><g id="{p}oi" style="filter:drop-shadow(0 0 16px {WGC}aa)">{B.fitted(MON, mx, 540, base, gw * 0.86, gh * 0.86)[0]}</g></g>'
             + falls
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
        # Spannung: sie hebt den Kopf, die Augen blitzen zwischen den Haaren, dann Rotlicht + Alarm
        BM.react(MON, mp, t0 + 0.15)
        TICKS_RAW.append((round(t0 + 0.15, 3), "breath"))
        tween(tal, f"#{p}wn", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 220"}, opacity=1, scale=1)
        loop(tal, t1, f"#{p}rl", 0.5, {"opacity": 0.0}, {"opacity": 0.3})
        loop(tal, TSH + 0.5, f"#{sid} .bcn", 0.5, {"opacity": 0.2}, {"opacity": 1})
        at(tal, f"#{p}led{TI}", attr={"fill": RED})
        at(tal, f"#{p}lt{TI}", opacity=0.55)
        TICKS_RAW.append((tal, "alarm"))
        SFX_RAW.append(("sfx_alarm.mp3", 0, TSH - tal + 1.2, tal, -4, f",afade=t=out:st={TSH - tal + 0.6:.2f}:d=0.6"))
        SFX_RAW.append(("sfx_child.mp3", 0.5, 2.6, tal + 0.1, -10, ",lowpass=f=2400,aecho=0.8:0.6:60:0.3,afade=t=in:d=0.3,afade=t=out:st=2.0:d=0.6"))
        # sie drückt gegen das Glas: Risse in drei Stößen
        hits = [round(tal + 0.45, 3), round(tal + 0.85, 3), round(wr("springt", 12.0) - 0.05, 3)]
        for n, th in enumerate(hits):
            tween(th - 0.12, f"#{mp}", 0.12, ease="power2.in", y=-18, scale=1.03, svgOrigin=org, late=True)
            tween(th, f"#{mp}", 0.25, ease="power2.out", y=0, scale=1.0, svgOrigin=org, late=True)
            for k in (2 * n, 2 * n + 1):
                tween(th, f"#{p}k{k}", 0.15, ease="power2.out", attr={"stroke-dashoffset": 0})
            shake(cam, th, 10 + 4 * n, 4)
            TICKS_RAW.append((th, "crack"))
        SFX_RAW.append(("sfx_crack.mp3", 0, None, hits[0], -2, ""))
        SFX_RAW.append(("sfx_crack.mp3", 0, None, hits[2], 0, ""))
        # Glas springt
        at(TSH, f"#{p}gl{TI}", opacity=0)
        at(TSH, f"#{p}cr", opacity=0)
        at(TSH, f"#{p}sh", opacity=1)
        for k in range(26):
            rng = random.Random(k)
            tween(TSH, f"#{p}s{k}", 0.9, ease="power2.out", x=rng.uniform(-520, 520), y=rng.uniform(-300, 520), rotation=rng.uniform(-200, 200), opacity=0)
        flash(TSH, "#e8f6ff", 0.7, 0.2)
        shake(cam, TSH, 26, 8)
        TICKS_RAW.append((TSH, "shatter"))
        SFX_RAW.append(("sfx_shatter.mp3", 0, None, TSH - 0.05, 3, ""))
        tween(TSH + 0.5, f"#{p}wn", 0.3, opacity=0, late=True)
        tween(TSH, cam, 0.5, ease="power2.out", scale=1.0, late=True)
        # sie schwebt heraus: Kopie ohne Glas-Beschnitt, größer, nach vorn
        at(TSH, f"#{p}mw{TI}", opacity=0)
        at(TSH, f"#{p}ox", opacity=1)
        to = TSH + 0.1
        tween(to, f"#{p}ox", 1.0, ease="power2.inOut", y=110, scale=1.3, svgOrigin=org, late=True)
        BM.life(MON, mx, TSH, t1, seed=33)
        TICKS_RAW.append((round(to, 3), "whoosh"))
        # Name
        tw_ = wr("the", 14.0) - 0.1
        tween(tw_, f"#{p}n0", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
        pop(f"#{p}n1", tw_ + 0.1, "540 250")
        TICKS_RAW.append((round(tw_ + 0.1, 3), "stamp"))
        # Nahaufnahme bei „siehst“: Haare öffnen sich einen Spalt, die Augen leuchten
        tsk = wr("siehst", tw_)
        ox, oy = round(100 * hx2 / W, 1), round(100 * (hy2 + 60) / H, 1)
        tween(tsk - 0.3, cam, 0.8, ease="power2.inOut", scale=1.9, transformOrigin=f"{ox}% {oy}%", late=True)
        tween(tsk - 0.3, f"#{p}cd", 0.3, opacity=0, late=True)
        tween(tsk + 0.25, f"#{mx}ey", 0.2, ease="power2.out", opacity=1, late=True)
        tween(tsk + 0.25, f"#{mx}hr", 0.4, ease="power2.out", scaleX=1.12, svgOrigin=BM._o(MON, "hr"), late=True)
        TICKS_RAW.append((round(tsk + 0.25, 3), "boom"))
        SFX_RAW.append(("sfx_sting4.mp3", 0, None, tsk + 0.2, -6, ""))
        # „Danach nur noch ihre Tränen.“ – sie flackert und ist weg; drei Tränen fallen, Pfützen bleiben
        tdn = wr("danach", tsk)
        tween(tdn - 0.6, cam, 0.7, ease="power2.inOut", scale=1.0, late=True)
        tween(tdn - 0.6, f"#{mx}ey", 0.3, opacity=0, late=True)
        tween(tdn - 0.6, f"#{p}cd", 0.3, opacity=1, late=True)
        flicker(f"#{p}oi", tdn, [(0, 0.2), (0.08, 1), (0.16, 0.1), (0.24, 0.7), (0.32, 0.0)])
        TICKS_RAW.append((round(tdn, 3), "static"))
        for k, (x, y) in enumerate(fx_):
            drop_anim(f"{p}f{k}", tdn + 0.35 + k * 0.32, fy0[k], y, 0.5)
            at(tdn + 0.85 + k * 0.32, f"#{p}pd", opacity=1)
            at(tdn + 0.85 + k * 0.32, f"#{p}pd{k}", opacity=1)
        for k in range(3, 6):
            tween(tdn + 1.5 + (k - 3) * 0.25, f"#{p}pd{k}", 0.2, opacity=1, late=True)
        ttr = wr("tränen", tdn)
        tween(ttr, f"#{p}if", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
        tween(ttr, cam, t1 - ttr, ease="sine.inOut", scale=1.06, transformOrigin="50% 62%", late=True)


# ================================================================= 7  GEGENSTAND: Notfallschrank -> TASCHENLAMPE
def b_item():
    t0 = WIN["breakout"][1]
    tf = wt("taschenlampe", t0) - 0.12
    t1 = wt("du", 26.9) - 0.12
    beat("item_cabinet", t0, tf)
    beat("item", tf, t1)
    p = uid("NS")
    inner = (f'<rect width="{W}" height="{H}" fill="#101219"/>'
             + "".join(f'<rect x="0" y="{y}" width="{W}" height="6" fill="#0b0c12"/>' for y in range(120, 1900, 160))
             + f'<circle cx="540" cy="760" r="800" fill="url(#alarmg)" opacity=".5"/>'
             f'<rect x="220" y="420" width="640" height="980" rx="20" fill="#2a2f3a" stroke="{INK}" stroke-width="10"/>'
             f'<rect x="250" y="450" width="580" height="920" rx="10" fill="#07080c"/>'
             f'<circle cx="540" cy="900" r="320" fill="url(#lampg)" opacity=".5"/>'
             f'<rect x="300" y="1130" width="480" height="20" fill="#3a3f4c"/>'
             f'<g transform="translate(540,960) scale(1.25)">{R.draw(ITEM, p + "r")}</g>'
             f'<g id="{p}dr"><rect x="220" y="420" width="640" height="980" rx="20" fill="#b8231e" stroke="{INK}" stroke-width="10"/>'
             f'<rect x="270" y="520" width="540" height="120" rx="10" fill="#fff"/>'
             f'<text x="540" y="602" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="#b8231e">NOTFALL</text>'
             f'<path d="M540,760 v200 M440,860 h200" stroke="#fff" stroke-width="56"/>'
             f'<rect x="790" y="880" width="30" height="120" rx="8" fill="#e8ebf2"/></g>'
             + K.beacon(540, 300, 30) + VIGN)
    sid = scene(t0, tf, inner, cam=(1.0, 1.12), origin="50% 50%", bg="#101219")
    loop(t0, tf, f"#{sid} .bcn", 0.5, {"opacity": 0.2}, {"opacity": 1})
    to = wt("notfallschrank", t0) + 0.3
    tween(to, f"#{p}dr", 0.45, ease="back.out(1.4)", scaleX=0.06, svgOrigin="220 900", late=True)
    tween(to, f"#{sid}c", tf - to, ease="power2.inOut", scale=1.5, transformOrigin="50% 50%", late=True)
    TICKS.extend([(to, "click"), (to + 0.1, "door")])
    # Item-Karte: groß, Name, Fähigkeit, Grenze; Lampe klickt an, Akkubalken leuchten nacheinander
    q = uid("IT")
    qr = q + "r"
    inner2 = (f'<rect width="{W}" height="{H}" fill="#06080a"/><circle cx="540" cy="900" r="760" fill="url(#lampg)" opacity=".3"/>'
              + "".join(f'<circle cx="540" cy="900" r="{r}" fill="none" stroke="{LAMP}" stroke-opacity=".07" stroke-width="3"/>' for r in (260, 400, 540, 680))
              + f'<g id="{q}it"><g transform="translate(540,880) scale(2.3)">{R.draw(ITEM, qr)}</g></g>'
              f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
              f'<text id="{q}t0" x="540" y="196" font-size="30" letter-spacing="8" fill="#9aa0b0" opacity="0">ITEM {IT["nr"]:02d} · {IT["kategorie"].upper()}</text>'
              f'<text id="{q}t1" x="540" y="290" font-size="100" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">TASCHEN<tspan fill="{WARN}">LAMPE</tspan></text>'
              f'<g id="{q}t2" opacity="0"><rect x="90" y="1210" width="900" height="200" rx="14" fill="#07080c" fill-opacity=".92" stroke="{LAMP}" stroke-width="4"/>'
              f'<text x="540" y="1268" font-size="26" letter-spacing="4" fill="#9aa0b0">FÄHIGKEIT</text>'
              f'<text x="540" y="1320" font-size="40" fill="#fff">MACHT <tspan fill="{WARN}">LICHT</tspan> IM DUNKELN</text>'
              f'<text x="540" y="1378" font-size="28" fill="{WARN}">GRENZE: 3 AKKUBALKEN · FLACKERT</text></g></g>'
              + VIGN)
    scene(tf, t1, inner2, cam=(1.0, 1.06), bg="#06080a")
    tween(tf, f"#{q}it", 0.35, ease="back.out(1.8)", frm={"scale": 0.4, "opacity": 0, "svgOrigin": "540 880"}, scale=1, opacity=1)
    loop(tf + 0.4, t1, f"#{q}it", 1.6, {"y": -10}, {"y": 10})
    tween(tf + 0.05, f"#{q}t0", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    pop(f"#{q}t1", tf + 0.15, "540 260")
    for k in range(3):
        at(tf, f"#{qr}b{k}", opacity=0.15)
    tk = tf + 0.55
    at(tk, f"#{qr}fx", opacity=1)
    flicker(f"#{qr}fx", tk, [(0, 1), (0.06, 0.2), (0.12, 1)])
    tween(tk - 0.05, f"#{q}t2", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
    td = wt("drei", tf)
    for k in range(3):
        at(td + k * 0.22, f"#{qr}b{2 - k}", opacity=1)
        TICKS.append((round(td + k * 0.22, 3), "beep"))
    TICKS.extend([(tf, "whoosh"), (tf + 0.15, "stamp"), (tk, "click")])


# ================================================================= 8  FLUCHT, DUNKELHEIT, LICHTKEGEL, TROPFEN
BEAM_POV = "M515,1420 L605,1420 L1090,620 L-10,620 Z"


def pov_lamp(p, x=560, y=1600):
    """POV: Hand von unten hält die Lampe (aufrecht). Lampe {p}r, Hand {p}hn"""
    return (f'<g id="{p}lh"><g transform="translate({x},{y}) rotate(30) scale(1.5)">{R.draw(ITEM, p + "r")}</g>'
            + K.hand_from_bottom(x, y + 360, 1.4, 0, hid=p + "hn") + '</g>')


def lamp_bars(p, t, n):
    """Akkubalken an der POV-Lampe passend zum HUD: oben verschwinden zuerst, der letzte wird rot."""
    for k in range(3):
        at(t, f"#{p}rb{k}", opacity=1 if k >= 3 - n else 0.12)
    if n == 1:
        at(t, f"#{p}rb2", fill=RED)


def b_escape():
    t0 = WIN["item"][1]
    tw_ = wt("stockdunkel", t0) - 0.15
    t1 = wt("dann", 36.0) - 0.15
    beat("escape", t0, tw_)
    beat("forest_dark", tw_, t1)
    p = uid("NA")
    hp, hh = hero(540, 1700, 0.9, "determined", back=True)
    inner = (K.corridor(p, door_open=True, sign="NOTAUSGANG")
             + f'<rect width="{W}" height="{H}" fill="{RED}" opacity=".12"/>' + f'<g id="w{hp}">{hh}</g>' + VIGN)
    scene(t0, tw_, inner, cam=(1.0, 1.1), origin="50% 42%", bg="#0c0e14")
    K.walk(hp, t0, tw_, 0, step=0.24, run=True)
    tween(t0, f"#w{hp}", tw_ - t0, ease="power1.in", scale=0.45, y=-420, svgOrigin="540 1700")
    TICKS.extend([(t0 + 0.1, "run")])
    # Wald, POV: stockdunkel – Klick – Lichtkegel – schwarze Tropfen auf dem Laub – einer fällt frisch hinein
    q = uid("WD")
    pts = [(470, 1250), (630, 1190), (540, 1080), (700, 1320), (390, 1160), (580, 960)]
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * 0.35:.0f}" fill="{c}" transform="rotate({r},{x},{y})"/>'
                     for x, y, rx, c, r in [(random.Random(k).randint(80, 1000), random.Random(k + 50).randint(900, 1500),
                                            random.Random(k + 90).randint(14, 28), ("#3a2c1c", "#4a3820", "#2c2418")[k % 3],
                                            random.Random(k + 7).randint(-40, 40)) for k in range(70)])
    inner2 = (Fo.forest_bg(q, seed=21, horizon=900, ground=1300, path=False, bushes=False)
              + f'<g>{leaves}</g>' + drops(q + "t", pts, 19, op=0)
              + fall_drop(q + "fd", 610, 640, 1200, 16)
              + beam_mask(q, BEAM_POV) + pov_lamp(q) + VIGN)
    sid2 = scene(tw_, t1, inner2, cam=None, bg="#010204")
    cam = f"#{sid2}c"
    at(tw_, f"#{q}dk", opacity=0.97)
    loop(tw_, t1, f"#{q}lh", 1.4, {"x": -6, "y": 0}, {"x": 6, "y": -6})
    tc = wt("ein", tw_) - 0.05
    tween(tc, f"#{q}bm", 0.25, ease="power2.out", frm={"opacity": 0, "scaleY": 0.15, "svgOrigin": "560 1420"}, opacity=1, scaleY=1)
    tween(tc, f"#{q}bg", 0.25, ease="power2.out", frm={"opacity": 0}, opacity=0.6)
    flicker(f"#{q}bg", tc + 0.3, [(0, 0.2), (0.05, 0.55), (0.12, 0.3), (0.18, 0.55)])
    TICKS.extend([(tc, "click"), (tw_ + 0.3, "breath")])
    ttp = wt("tropfen", tc)
    for k in range(len(pts)):
        tween(ttp - 0.6 + k * 0.08, f"#{q}td{k}", 0.25, opacity=1)
    tween(ttp - 0.4, cam, 1.6, ease="sine.inOut", scale=1.18, transformOrigin="52% 64%", late=True)
    tfr = wt("frisch", ttp) - 0.35
    drop_anim(q + "fd", tfr, 640, 1200, 0.38)
    tween(tfr + 0.38, cam, 0.25, ease="power3.out", scale=1.26, late=True)
    flicker(f"#{q}bg", tfr + 0.7, [(0, 0.1), (0.06, 0.55), (0.12, 0.05), (0.2, 0.55)])
    at(tfr + 0.7, f"#{q}dk", opacity=0.99)
    at(tfr + 0.95, f"#{q}dk", opacity=0.97)
    TICKS.append((round(tfr + 0.7, 3), "static"))


# ================================================================= 9  „Dann, direkt hinter dir: Jemand weint.“
def hero_cone(hx, hy, s, op=0.35):
    """Lichtkegel aus der Lampe in seiner rechten Hand (nach vorn unten)"""
    x, y = hx + 78 * s, hy - 322 * s
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{260 * s:.0f}" fill="url(#lampg)" opacity=".7"/>'
            f'<path d="M{x - 18 * s:.0f},{y:.0f} L{x + 18 * s:.0f},{y:.0f} L{x + 380 * s:.0f},{H + 40} L{x - 300 * s:.0f},{H + 40} Z" fill="url(#beamg)" opacity="{op}" style="mix-blend-mode:screen"/>')


def dark_forest(p, seed, horizon=1150, ground=1520, gap=None):
    return (Fo.forest_bg(p, seed=seed, horizon=horizon, ground=ground, path=False, gap=gap)
            + f'<rect width="{W}" height="{H}" fill="#010204" opacity=".72"/>')


def b_cry():
    t0 = WIN["forest_dark"][1]
    t1 = wt("in", 40.0) - 0.15
    beat("crying", t0, t1)
    p = uid("CY")
    hx, hy, hs = 520, 2000, 1.45
    hp, hh = hero(hx, hy, hs, "focused")
    hair = (f'<g id="{p}gw" opacity="0"><circle cx="840" cy="760" r="260" fill="url(#wgg)" opacity=".5"/></g>')
    inner = (dark_forest(p, 31) + hair + fall_drop(p + "fd", 860, 520, 1420, 12)
             + f'<g id="w{hp}">{hh}</g>' + hero_cone(hx, hy, hs) + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.08), origin="50% 40%", bg="#010204")
    th = wt("hinter", t0)
    drop_anim(p + "fd", th - 0.1, 520, 1420, 0.5)
    tween(th, f"#{p}gw", 0.8, opacity=1)
    loop(th + 0.8, t1, f"#{p}gw", 0.9, {"opacity": 0.5}, {"opacity": 1})
    K.expr(hp, th, "fear")
    tj = wt("weint", th)
    K.expr(hp, tj - 0.1, "shock")
    K.look(hp, tj, 14)                       # nur die Augen gehen zur Seite – er dreht sich NICHT um
    K.tremble(hp, tj, t1, 3)
    shake(f"#{sid}c", tj, 8, 4)
    TICKS.extend([(th - 0.05, "breath"), (tj, "boom")])


# ================================================================= 10  Eingeritzte Warnung (Lösung aus der Umgebung)
BEAM_TREE = "M700,1520 L790,1520 L1000,300 L120,300 Z"


def b_carving():
    t0 = WIN["crying"][1]
    t1 = wt("nur", 44.8) - 0.15
    beat("carving", t0, t1)
    p = uid("CV")
    bark = (f'<rect x="230" y="-40" width="620" height="2000" fill="#3b2b1d"/>'
            + "".join(f'<path d="M{x},-40 Q{x + 14},{600} {x - 8},{1200} T{x + 6},1960" stroke="#24190f" stroke-width="{w}" fill="none"/>'
                      for x, w in ((270, 10), (330, 6), (420, 12), (520, 7), (610, 11), (700, 6), (790, 10)))
            + f'<rect x="230" y="-40" width="60" height="2000" fill="#000" opacity=".35"/><rect x="790" y="-40" width="60" height="2000" fill="#000" opacity=".35"/>')
    lines = [("NICHT", 640, "nicht"), ("UMDREHEN.", 760, "umdrehen"), ("SING IHR", 920, "sing"), ("ETWAS VOR.", 1040, "etwas")]
    txt = []
    for k, (s_, y, _) in enumerate(lines):
        txt.append(f'<clipPath id="{p}cl{k}"><rect id="{p}cr{k}" x="130" y="{y - 100}" width="0" height="130"/></clipPath>'
                   f'<text clip-path="url(#{p}cl{k})" x="540" y="{y}" text-anchor="middle" font-family="\'Special Elite\'" font-size="{96 if k != 1 else 80}" '
                   f'fill="#e0cba5" stroke="#120c06" stroke-width="5" paint-order="stroke">{s_}</text>')
    tear = f'<path id="{p}tr" d="M600,1080 Q596,1200 606,1320 T600,1560" stroke="{TEAR}" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"/>'
    inner = (f'<rect width="{W}" height="{H}" fill="#07080a"/>' + bark + "".join(txt) + tear
             + beam_mask(p, BEAM_TREE) + pov_lamp(p, 760, 1720) + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#010204")
    cam = f"#{sid}c"
    at(t0, f"#{p}bm", opacity=1)
    at(t0, f"#{p}bg", opacity=0.5)
    # der Kegel schwenkt auf den Stamm
    tween(t0, f"#{p}bm,#{p}bg", 0.6, ease="power2.out", frm={"x": -520}, x=0)
    tween(t0, cam, t1 - t0, ease="sine.inOut", frm={"scale": 1.0}, scale=1.12, transformOrigin="50% 45%", late=True)
    for k, (_, y, w) in enumerate(lines):
        ts = wt(w, t0)
        tween(ts - 0.08, f"#{p}cr{k}", 0.5, ease="none", attr={"width": 820})
        TICKS.append((round(ts, 3), "write"))
    tween(wt("sing", t0) - 0.2, f"#{p}tr", 1.6, ease="power1.in", attr={"stroke-dashoffset": 0})
    TICKS.append((round(wt("sing", t0) + 1.2, 3), "drip"))
    tfl = t1 - 0.45                           # Lampe flackert: Akku sinkt
    flicker(f"#{p}bg", tfl, [(0, 0.05), (0.06, 0.45), (0.12, 0.0), (0.22, 0.45)])
    at(tfl, f"#{p}dk", opacity=0.995)
    at(tfl + 0.06, f"#{p}dk", opacity=0.94)
    at(tfl + 0.12, f"#{p}dk", opacity=0.995)
    at(tfl + 0.22, f"#{p}dk", opacity=0.94)
    TICKS.append((round(tfl, 3), "static"))
    lamp_bars(p, tfl + 0.12, 2)


# ================================================================= 11  ENTSCHEIDUNG: umdrehen und leuchten – oder weitergehen und singen
def b_decision():
    t0 = WIN["carving"][1]
    t1 = D1
    beat("decision", t0, t1)
    p = uid("DC")
    hx, hy, hs = 540, 1760, 1.05
    hp, hh = hero(hx, hy, hs, "fear")
    hair = (f'<g id="{p}hs" opacity="0">'
            + "".join(f'<path d="M{x},-40 Q{x + 30},{500} {x - 14},{1000 + 40 * k}" stroke="{WGC}" stroke-opacity=".55" stroke-width="{30 - 2 * k}" fill="none" stroke-linecap="round"/>'
                      f'<path d="M{x},-40 Q{x + 30},{500} {x - 14},{1000 + 40 * k}" stroke="#05060a" stroke-width="{20 - 2 * k}" fill="none" stroke-linecap="round"/>'
                      for k, x in enumerate((690, 720, 750, 780, 810, 840)))
            + f'<path d="M680,-40 L860,-40 L860,1000 L680,1000z" fill="url(#wgg)" opacity=".18"/>'
            + '</g>')
    inner = (dark_forest(p, 61) + f'<g id="w{hp}">{hh}</g>' + hero_cone(hx, hy, hs, 0.3) + hair
             + fall_drop(p + "fd", 690, 700, 1330, 11)
             + f'<rect id="{p}fl" width="{W}" height="{H}" fill="#000" opacity="0"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#010204")
    cam = f"#{sid}c"
    tween(t0, cam, 1.2, ease="sine.out", frm={"scale": 1.2, "transformOrigin": "50% 60%"}, scale=1.0)
    K.tremble(hp, t0, DEC_END, 2)
    tb = wt("balken", t0)
    flicker(f"#{p}fl", tb - 0.1, [(0, 0.8), (0.08, 0), (0.16, 0.7), (0.26, 0)])
    TICKS.extend([(round(tb - 0.1, 3), "static")])
    tw_ = wt("weinen", tb)
    tween(tw_ - 0.2, cam, 0.9, ease="power2.inOut", scale=1.7, transformOrigin="58% 42%", late=True)
    tween(tw_, f"#{p}hs", 0.9, ease="power1.in", opacity=0.95)
    loop(tw_ + 0.9, DEC_END, f"#{p}hs", 1.2, {"skewX": -2, "svgOrigin": "860 0"}, {"skewX": 3})
    drop_anim(p + "fd", wt("ohr", tw_) - 0.45, 700, 1330, 0.45)
    K.expr(hp, wt("ohr", tw_), "shock")
    K.look(hp, wt("ohr", tw_), 16)
    tu = wt("umdrehen", tw_)
    tween(tu - 0.2, cam, 0.7, ease="power2.inOut", scale=1.0, late=True)
    tween(tu - 0.2, f"#{p}hs", 0.4, opacity=0.5, late=True)
    K.look(hp, tu, 0)
    K.expr(hp, tu, "fear")
    cards = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="dca" opacity="0"><rect x="60" y="300" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{LAMP}" stroke-width="8"/>'
             f'<text x="290" y="390" font-size="80" fill="#fff">A</text><text x="290" y="456" font-size="36" fill="#fff">UMDREHEN</text>'
             f'<text x="290" y="502" font-size="28" fill="#9aa0b0">UND LEUCHTEN</text></g>'
             f'<g id="dcb" opacity="0"><rect x="560" y="300" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="{WGC}" stroke-width="8"/>'
             f'<text x="790" y="390" font-size="80" fill="#fff">B</text><text x="790" y="456" font-size="36" fill="#fff">WEITERGEHEN</text>'
             f'<text x="790" y="502" font-size="28" fill="#9aa0b0">UND SINGEN</text></g>'
             + "".join(f'<text id="dcn{k}" x="540" y="820" font-size="200" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">{3 - k}</text>' for k in range(3))
             + '</g>')
    overlay(tu - 0.1, t1, svg(cards), z=5)
    tween(tu - 0.1, "#dca", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    tween(wt("weitergehen", tu) - 0.1, "#dcb", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 60}, opacity=1, x=0)
    for k in range(3):
        tc = DEC_END + 0.05 + k * 0.9
        pop(f"#dcn{k}", tc, "540 760", 1.8)
        if k < 2:
            at(tc + 0.85, f"#dcn{k}", opacity=0)
        TICKS.append((round(tc, 3), "beep"))
        drop_t = tc + 0.3
    TICKS.extend([(tu, "sting")])


# ================================================================= 12A  WEITERGEHEN + SINGEN -> SUCCESS
def b_hum():
    t0 = D1
    t1 = wt("über", t0 + 8.0) - 0.12
    beat("hum", t0, t1)
    p = uid("HM")
    hx, hy, hs = 330, 1660, 0.62
    hp, hh = hero(hx, hy, hs, "focused")
    gp = p + "G"
    ny = round(hy - 640 * hs)

    def note(k):                             # Notensymbol als Zeichnung (kein Text)
        x = hx + 40
        if k % 2:
            return (f'<g id="{p}n{k}" opacity="0"><ellipse cx="{x}" cy="{ny}" rx="15" ry="11" fill="{WGC}" transform="rotate(-20,{x},{ny})"/>'
                    f'<ellipse cx="{x + 44}" cy="{ny - 10}" rx="15" ry="11" fill="{WGC}" transform="rotate(-20,{x + 44},{ny - 10})"/>'
                    f'<path d="M{x + 13},{ny - 4} V{ny - 70} L{x + 57},{ny - 80} V{ny - 14}" stroke="{WGC}" stroke-width="6" fill="none"/>'
                    f'<path d="M{x + 13},{ny - 70} L{x + 57},{ny - 80}" stroke="{WGC}" stroke-width="12"/></g>')
        return (f'<g id="{p}n{k}" opacity="0"><ellipse cx="{x}" cy="{ny}" rx="16" ry="12" fill="{WGC}" transform="rotate(-20,{x},{ny})"/>'
                f'<path d="M{x + 14},{ny - 4} V{ny - 76} q20,10 26,34" stroke="{WGC}" stroke-width="6" fill="none"/></g>')
    notes = "".join(note(k) for k in range(9))
    trail = drops(p + "t", [(420 + k * 90, 1600 + (k % 2) * 30) for k in range(7)], 10)
    inner = (Fo.forest_bg(p, seed=71, horizon=1150, ground=1520, path=True)
             + f'<rect width="{W}" height="{H}" fill="#010204" opacity=".55"/>'
             + f'<g id="{p}tl">{trail}</g>'
             + girl(gp, 760, 1600, 0.62, op=0)
             + f'<g id="w{hp}">{hh}</g>' + hero_cone(hx, hy, hs, 0.25) + notes + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.05), bg="#05070c")
    BM.life(MON, gp, t0, t1, seed=72)
    K.walk(hp, t0, wt("still", t0) - 0.1, 140, step=0.42)
    tween(t0, f"#{p}mid", t1 - t0, ease="none", x=-260)
    tween(t0, f"#{p}fg", t1 - t0, ease="none", x=-520)
    tween(t0, f"#{p}far", t1 - t0, ease="none", x=-60)
    ts = wt("summst", t0)
    tst = wt("still", ts)
    k, t = 0, ts
    while t < tst - 0.6 and k < 9:
        tween(t, f"#{p}n{k}", 1.6, ease="sine.out", frm={"opacity": 1, "x": 0, "y": 0}, opacity=0, x=60 + 20 * (k % 3), y=-260)
        k += 1
        t += 0.75
    TICKS.append((round(ts, 3), "lullaby"))
    K.expr(hp, wt("kennst", ts), "unsure")
    # „Das Weinen wird leiser.“ – sie wird kurz sichtbar, ruhig, schwebt davon; die Tropfen ziehen mit
    tl_ = wt("weinen", ts)
    tween(tl_, f"#{gp}w", 0.8, opacity=0.55)
    tween(tl_ + 0.8, f"#{gp}w", tst - tl_ - 0.8, ease="sine.in", x=260, y=-80, scale=0.7, opacity=0, svgOrigin="760 1600")
    tween(wt("tropfen", tl_), f"#{p}tl", tst - wt("tropfen", tl_), ease="sine.in", x=420, opacity=0)
    K.expr(hp, tst, "relief")
    TICKS.append((round(tl_, 3), "breath"))


def b_cliff_a():
    """„Über dir, in den Ästen, kratzt etwas. Kammer acht ist offen.“ – Blick nach oben, im Lichtkegel: K-08 THE CRAWLER"""
    t0 = WIN["hum"][1]
    t1 = END0
    beat("cliffhanger", t0, t1)
    p = uid("CF")
    cp = p + "C"
    branches = "".join(f'<path d="M{x0},{y0} Q{(x0 + x1) / 2},{(y0 + y1) / 2 - 80} {x1},{y1}" stroke="#05060a" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
                       for x0, y0, x1, y1, w in ((-40, 300, 700, 520, 46), (1120, 200, 380, 640, 40), (-40, 900, 520, 760, 36),
                                                 (1120, 1000, 640, 820, 30), (200, -40, 420, 600, 34), (900, -40, 760, 700, 28)))
    crawler = (f'<g id="{cp}g" opacity="0"><circle cx="620" cy="560" r="220" fill="url(#orangeg)" opacity=".6"/>'
               f'<g transform="translate(620,380) rotate(180) scale(0.36)">{B.draw("crawler", cp)}</g></g>')
    plate = (f'<g id="{p}pl" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="150" y="1180" width="780" height="150" rx="14" fill="#1a0505" fill-opacity=".92" stroke="{RED}" stroke-width="6"/>'
             f'<text x="540" y="1250" font-size="56" fill="{RED}">KAMMER 8 IST OFFEN</text>'
             f'<text x="540" y="1302" font-size="28" fill="#e8ebf2" letter-spacing="3">K-08 · THE CRAWLER</text></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#0b1020"/>' + Fo.fog_bands(5, 200, 1400, 5, 0.08) + crawler + branches
             + beam_mask(p, "M500,1920 L620,1920 L1000,-40 L120,-40 Z") + plate + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.08), origin="55% 35%", bg="#010204")
    at(t0, f"#{p}bm", opacity=1)
    at(t0, f"#{p}bg", opacity=0.35)
    tween(t0, f"#{p}bm,#{p}bg", 0.6, ease="power2.out", frm={"x": 260}, x=0)
    BM.life("crawler", cp, t0, t1, seed=81)
    tk = wt("kratzt", t0)
    tween(tk - 0.2, f"#{cp}g", 0.15, opacity=1)
    flicker(f"#{p}bg", tk, [(0, 0.05), (0.06, 0.4), (0.14, 0.1), (0.22, 0.35)])
    shake(f"#{sid}c", tk, 10, 5)
    tka = wt("kammer", tk)
    tween(tka - 0.05, f"#{p}pl", 0.25, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 1255"}, opacity=1, scale=1)
    loop(tka + 0.4, t1, f"#{p}pl", 0.5, {"opacity": 1}, {"opacity": 0.55}, ease="steps(1)")
    TICKS.extend([(tk - 0.2, "boom"), (tka, "alarm")])


# ================================================================= 12B  UMDREHEN + LEUCHTEN -> FAILED
def b_turn():
    t0 = D1
    tl_ = wt("leuchtest", t0) - 0.1
    tdn = wt("dann", tl_) - 0.1
    t1 = END0
    beat("turn", t0, tl_)
    beat("empty", tl_, tdn)
    beat("caught", tdn, t1)
    p = uid("TU")
    hx, hy, hs = 540, 1760, 1.05
    hp, hh = hero(hx, hy, hs, "fear")
    inner = dark_forest(p, 61) + f'<g id="w{hp}">{hh}</g>' + hero_cone(hx, hy, hs, 0.3) + VIGN
    scene(t0, tl_, inner, cam=(1.0, 1.06), origin="50% 55%", bg="#010204")
    K.turn_around(hp, wt("drehst", t0), to_back=True)
    TICKS.append((round(wt("drehst", t0), 3), "whoosh"))
    # Der Kegel schwenkt über den leeren Wald: nur Tropfen
    q = uid("LE")
    pts = [(300, 1300), (460, 1220), (620, 1290), (780, 1210), (540, 1120)]
    inner2 = (Fo.forest_bg(q, seed=33, horizon=950, ground=1350, path=False, bushes=False)
              + drops(q + "t", pts, 19) + beam_mask(q, BEAM_POV) + pov_lamp(q) + VIGN)
    sid2 = scene(tl_, tdn, inner2, cam=None, bg="#010204")
    lamp_bars(q, tl_, 1)
    at(tl_, f"#{q}bm", opacity=1)
    at(tl_, f"#{q}bg", opacity=0.5)
    tween(tl_, f"#{q}bm,#{q}bg", wt("leer", tl_) - tl_, ease="sine.inOut", frm={"x": -560}, x=300)
    tween(wt("leer", tl_), f"#{q}bm,#{q}bg", 0.6, ease="sine.inOut", x=0, late=True)
    tween(wt("tropfen", tl_) - 0.2, f"#{sid2}c", 0.8, ease="power2.inOut", frm={"scale": 1.0}, scale=1.2, transformOrigin="50% 66%", late=True)
    # „Dann teilen sich direkt vor dir lange schwarze Haare.“ – sie ist im Kegel, ganz nah
    r_ = uid("HA")
    gp = r_ + "G"
    inner3 = (f'<rect width="{W}" height="{H}" fill="#06070a"/>'
              + f'<circle cx="540" cy="760" r="520" fill="url(#wgg)" opacity=".25"/>'
              + girl(gp, 540, 3000, 2.8) + beam_mask(r_, BEAM_POV) + pov_lamp(r_) + VIGN)
    sid3 = scene(tdn, t1, inner3, cam=None, bg="#010204")
    lamp_bars(r_, tdn, 1)
    at(tdn, f"#{r_}bm", opacity=1)
    at(tdn, f"#{r_}bg", opacity=0.35)
    BM.life(MON, gp, tdn, t1, seed=91)
    tween(tdn, f"#{sid3}c", t1 - tdn, ease="power1.in", frm={"scale": 1.0}, scale=1.25, transformOrigin="50% 35%", late=True)
    th = wt("haare", tdn)
    tween(th - 0.3, f"#{gp}hr", 0.5, ease="power2.out", scaleX=1.25, svgOrigin=BM._o(MON, "hr"), late=True)
    tween(th - 0.1, f"#{gp}ey", 0.15, opacity=1, late=True)
    flash(th, "#cfe6ff", 0.4, 0.2)
    shake(f"#{sid3}c", th, 16, 5)
    blackout(t1 - 0.3, t1, fade_in=0.1)
    TICKS.extend([(tdn + 0.1, "breath"), (th, "boom")])


# ================================================================= Ende + Abstimmung
def b_ending():
    t0, t1 = END0, CTA0
    beat("ending", t0, t1)
    success = PATH == "sing"
    col = GREEN if success else RED
    word = "SUCCESS." if success else "FAILED."
    sub = "DU HAST DIESE NACHT ÜBERLEBT." if success else "DU HAST DIESE NACHT NICHT ÜBERLEBT."
    why = (["DU HAST DICH NICHT UMGEDREHT.", "DAS WIEGENLIED HAT SIE BERUHIGT."] if success
           else ["WARUM? DU HAST DICH UMGEDREHT.", "WER SICH NACH IHREM WEINEN", "UMDREHT, WIRD MARKIERT."])
    rows = ([("FÄHIGKEIT", "MARKIERT, WER SICH UMDREHT", "#fff", True), ("SCHWÄCHE", "EIN WIEGENLIED", GREEN, True)] if success
            else [("FÄHIGKEIT", "MARKIERT, WER SICH UMDREHT", "#fff", True), ("SCHWÄCHE", "GELESEN – NICHT GENUTZT", RED, False)])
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
             f'<text x="96" y="{y0 + 56}" font-family="Montserrat" font-weight="900" font-size="32" letter-spacing="2" fill="#fff">AKTE {M["kammer"]} · <tspan fill="{WGC}">WEEPING GIRL</tspan></text>')
    for k, (lab, val, c, ok) in enumerate(rows):
        y = y0 + 128 + k * 70
        icon = (f'<path d="M100,{y - 14} l12,14 l24,-30" stroke="{GREEN}" stroke-width="8" fill="none" stroke-linecap="round"/>' if ok
                else f'<path d="M102,{y - 30} l28,28 m0,-28 l-28,28" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<g id="esr{k}" opacity="0">{icon}<text x="156" y="{y}" font-family="\'Special Elite\'" font-size="28" fill="#9aa0b0">{lab}</text>'
                 f'<text x="980" y="{y}" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="28" fill="{c}">{val}</text></g>')
    o.append('</g>')
    if success:
        o.append(f'<g id="esx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
                 f'<text x="540" y="1290" font-size="40" fill="{RED}">KAMMER 8 IST OFFEN.</text>'
                 f'<text x="540" y="1340" font-size="28" fill="#9aa0b0">THE CRAWLER KLETTERT ÜBER DIR.</text></g>')
    o.append(VIGN)
    sid = scene(t0, t1, "".join(o), cam=(1.0, 1.04), bg="#020303")
    tween(t0 + 0.1, "#es0", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(t0 + 0.45, "#es1", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.8, "svgOrigin": "540 480"}, opacity=1, scale=1)
    shake(f"#{sid}c", t0 + 0.47, 18)
    tween(t0 + 0.9, "#es2", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    for k in range(len(why)):
        tween(t0 + 1.2 + k * 0.18, f"#es{3 + k}", 0.3, frm={"opacity": 0}, opacity=1)
    tween(t0 + 1.7, "#esd", 0.25, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    for k in range(len(rows)):
        at(t0 + 2.0 + k * 0.2, f"#esr{k}", opacity=1)
        TICKS.append((round(t0 + 2.0 + k * 0.2, 3), "type"))
    if success:
        tween(t0 + 2.6, "#esx", 0.3, frm={"opacity": 0}, opacity=1)
        loop(t0 + 2.9, t1, "#esx", 0.5, {"opacity": 1}, {"opacity": 0.4}, ease="steps(1)")
    TICKS.append((t0 + 0.45, "land" if success else "boom"))


def b_vote():
    t0, t1 = CTA0, TOTAL
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06),
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="vq0" x="540" y="300" font-size="76" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">HÄTTEST DU DICH</text>'
         f'<text id="vq1" x="540" y="385" font-size="76" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0"><tspan fill="{RED}">UMGEDREHT?</tspan></text></g>']
    arts = [f'<path d="M290,760 L230,960 L350,960 Z" fill="{LAMP}" opacity=".35"/><g transform="translate(290,880) rotate(180) scale(0.55)">{R.draw(ITEM, "vfl")}</g>',
            "".join(f'<text x="{x}" y="{y}" font-size="{fs}" fill="{WGC}" font-family="serif" text-anchor="middle">{c}</text>'
                    for x, y, fs, c in ((720, 900, 120, "♪"), (830, 830, 100, "♫"), (920, 920, 90, "♪")))]
    for k, (letter, txt) in enumerate((("A", "UMDREHEN UND LEUCHTEN"), ("B", "WEITERGEHEN UND SINGEN"))):
        x = 70 + k * 500
        lines = K.wrap_words(txt, 12)
        o.append(f'<g id="vc{k}" opacity="0"><rect id="vc{k}r" x="{x}" y="480" width="440" height="760" rx="24" fill="#0c0d12" stroke="#3a3f4c" stroke-width="8"/>'
                 f'<text x="{x + 220}" y="610" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="110" fill="{RED if k else "#fff"}">{letter}</text>{arts[k]}'
                 + "".join(f'<text x="{x + 220}" y="{1090 + j * 50}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
                 + '</g>')
    o.append(f'<g id="vct" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="70" y="1290" width="940" height="140" rx="22" fill="{RED}"/>'
             f'<text x="540" y="1356" font-size="46" fill="#fff">SCHREIB A ODER B IN DIE</text>'
             f'<text x="540" y="1408" font-size="46" fill="#fff">KOMMENTARE</text></g>'
             f'<g id="vnx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="1520" font-size="30" fill="#9aa0b0" letter-spacing="3">NÄCHSTE NACHT</text>'
             f'<text x="540" y="1580" font-size="48" fill="{RED}">19 KAMMERN SIND NOCH ZU</text></g>' + VIGN)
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


ORDER_SING = [b_lab, b_reveal, b_item, b_escape, b_cry, b_carving, b_decision, b_hum, b_cliff_a, b_ending, b_vote]
ORDER_TURN = [b_lab, b_reveal, b_item, b_escape, b_cry, b_carving, b_decision, b_turn, b_ending, b_vote]


# ================================================================= HUD: Kombination, 03:17, Ort, Akku
def hud():
    t0, t1 = WIN["escape"][0], END0
    locs = [("LABOR · NOTAUSGANG", t0), ("WALD · STOCKDUNKEL", WIN["forest_dark"][0])]
    if PATH == "sing":
        locs.append(("WALD · WEITER", WIN["hum"][0]))
    spans = "".join(f'<span id="loc{k}">{n}</span>' for k, (n, _) in enumerate(locs))
    html = (f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="b">WEEPING GIRL</span> + <span class="o">TASCHENLAMPE</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div><div class="loc">{spans}</div>'
            f'<div id="sta" class="sta">AKKU ' + "".join(f'<i id="st{k}"></i>' for k in range(3)) + '</div></div>')
    loop(t0, t1, "#clkc", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")
    for k, (_, ts) in enumerate(locs):
        at(t0, f"#loc{k}", opacity=0)
        at(max(ts, t0), f"#loc{k}", opacity=1)
        if k:
            at(max(ts, t0), f"#loc{k - 1}", opacity=0)
    for k in range(3):
        at(t0, f"#st{k}", opacity=0.15)
    tc = wt("ein", WIN["forest_dark"][0]) - 0.05
    for k in range(3):
        at(tc + 0.1 * k, f"#st{k}", opacity=1)
    at(WIN["carving"][1] - 0.45, "#st2", opacity=0.15)
    tb = wt("balken", WIN["carving"][1])
    at(tb, "#st1", opacity=0.15)
    at(tb, "#st0", backgroundColor=RED)
    loop(tb, t1, "#st0", 0.4, {"opacity": 1}, {"opacity": 0.2}, ease="steps(1)")
    tu = wt("umdrehen", tb)
    tween(tu - 0.15, "#hud", 0.2, opacity=0, late=True)
    tween(D1, "#hud", 0.3, opacity=1, late=True)
    return html


# ================================================================= Untertitel (Sinneinheiten, wortgenau)
CAP_COL = {}
for cls, words in (("r", "monster weint. weinen markiert umdrehen umdrehen. leuchten? haare. offen. acht sieben."),
                   ("b", "weeping girl. tränen. tropfen schlaflied. singen? sing"),
                   ("o", "kammern. notfallschrank taschenlampe. lampe lichtkegel wald. balken. stockdunkel.")):
    for w_ in words.split():
        CAP_COL[w_.strip(".")] = cls


def captions(mute, src=None, tmap=None, pfx="cap_", last=None):
    tmap = tmap or TM
    words = [w for w in (WORDS if src is None else src) if not any(a <= w["fs"] < b for a, b in mute)]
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
.cap .b{color:#9fd8ee}.cap .o{color:#ffb020}
#hud .hl .b{color:#9fd8ee}#hud .hl .o{color:#ffb020}
#hud .loc{position:absolute;top:278px;left:36px;height:46px;min-width:360px;font-weight:900;font-size:24px;letter-spacing:2px;color:#fff;
 background:rgba(10,10,14,.88);border:2px solid #9fd8ee;border-radius:10px}
#hud .loc span{position:absolute;left:14px;top:8px;white-space:nowrap}
#hud .sta{position:absolute;top:338px;left:36px;height:46px;padding:0 14px;display:flex;align-items:center;gap:8px;font-weight:900;font-size:22px;
 letter-spacing:2px;color:#e8ebf2;background:rgba(10,10,14,.88);border:2px solid #e8ebf2;border-radius:10px}
#hud .sta i{display:block;width:26px;height:22px;background:#5dff9a;border-radius:3px}
"""


# ================================================================= Ton-Plan
CHILD = ",lowpass=f=2600,aecho=0.8:0.6:70:0.3"


def sound_plan():
    S = []

    def add(f, t, g=0, a=0, b=None, fx=""):
        S.append((f, a, b, round(t, 3), g, fx))
    add("sfx_door.mp3", wt("notfallschrank", 21.0) + 0.3, -6, 0, 1.5)
    add("sfx_sting2.mp3", WIN["item"][0], -6)
    e0, e1 = WIN["escape"]
    add("sfx_run.mp3", e0, -2, 0, e1 - e0 + 0.6, ",afade=t=out:st=%.2f:d=0.5" % (e1 - e0 + 0.1))
    add("sfx_sting4.mp3", wt("frisch", 34.0) - 0.3, -6)
    tj = wt("weint", 37.0)
    add("sfx_child.mp3", tj - 0.25, -2, 0.4, 5.6, CHILD + ",afade=t=in:d=0.2,afade=t=out:st=4.4:d=1.0")
    tw_ = wt("weinen", 46.0)
    add("sfx_child.mp3", tw_ - 0.2, 0, 5.0, 5.0 + DEC_END - tw_ + 2.4, ",lowpass=f=3200,afade=t=in:d=0.4,afade=t=out:st=%.2f:d=0.6" % (DEC_END - tw_ + 1.6))
    add("sfx_sting3.mp3", wt("umdrehen", 48.0) - 0.2, -10)
    if PATH == "sing":
        ts, tl_, tst = wt("summst", D1), wt("leiser", D1), wt("still", D1)
        add("sfx_child.mp3", D1, -6, 9.0, 9.0 + tst - D1, CHILD + ",afade=t=out:st=%.2f:d=%.2f" % (tl_ - D1 - 0.5, tst - tl_ + 0.3))
        add("sfx_scratch.mp3", wt("kratzt", tst) - 0.3, -4, 0, 2.0, ",afade=t=out:st=1.5:d=0.5")
        add("sfx_sting1.mp3", wt("offen", tst) + 0.2, -4)
    else:
        add("sfx_child.mp3", D1, -1, 9.0, 9.0 + wt("teilen", D1) - D1, ",lowpass=f=3200,afade=t=out:st=%.2f:d=0.15" % (wt("teilen", D1) - D1 - 0.15))
        add("sfx_sting4.mp3", wt("haare", D1) - 0.1, 3)
    add("sfx_sting3.mp3", END0 + 0.1, -4)
    return S + [(f, a, b, round(t, 3), g, fx) for f, a, b, t, g, fx in SFX_RAW]


def music_plan():
    d0, d1 = WIN["decision"]
    m = [(0, SC0, 1.2, 1.3), (SC0, STOP, 1.2, 2.0), (STOP, LAB_END, 1.8, 1.6), (LAB_END, TSH, 1.4, 1.9), (TSH, BO_END, 1.6, 0.9),
         (BO_END, WIN["escape"][0], 0.8, 0.9), (WIN["escape"][0], WIN["forest_dark"][0], 1.4, 0.4), (WIN["forest_dark"][0], WIN["crying"][0], 0.4, 0.6),
         (WIN["crying"][0], WIN["carving"][0], 0.2, 0.3), (WIN["carving"][0], d0, 0.5, 0.6), (d0, DEC_END, 0.6, 1.0), (DEC_END, d1, 1.2, 1.5),
         (d1, END0, 0.5, 1.2), (END0, TOTAL, 1.2, 1.4)]
    return [(round(a, 3), round(b, 3), la, lb) for a, b, la, lb in m if b > a]


def beds():
    return {"lab": [(0, WIN["forest_dark"][0])], "forest": [(WIN["forest_dark"][0], END0)], "station": []}


def main():
    for b in (ORDER_SING if PATH == "sing" else ORDER_TURN):
        b()
    K.finish_blinks()
    mute = [WIN["ending"], WIN["vote"]]
    grain = K.film_grain(HERE, TOTAL)
    caps_r = captions([], WORDS_R, lambda t: t, "capr_", last=BO_END + 0.05)
    extra = hud() + grain + caps_r + captions(mute, tmap=lambda t: t)
    html = K.page(TOTAL, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted([(round(t, 3), k) for t, k in TICKS] + TICKS_RAW), open(HERE / "assets" / "ticks.json", "w"))
    vo = [(a, b, f, fx, "vo_m07.mp3") for a, b, f, fx in VO_R + VO]
    beats = [dict(id=k, t=[v[0], v[1]]) for k, v in WIN.items()]
    plan = dict(state=STATE, draw=DRAW, total=TOTAL, beats=sorted(beats, key=lambda b: b["t"][0]),
                vo=vo, sfx=sound_plan(), beds=beds(), music=music_plan(),
                selection=dict(seq=[KM.ORDER[i] for i in HOPS["seq"]], times=HOPS["times"],
                               system="Schlangenlinie über alle 20 Kammern, endet auf K-07 (Monster vom Nutzer festgelegt, draws20.json Serie m07)"),
                combo=D.combo(MON, ITEM), item_role="Grundfunktion: Licht im Dunkeln – zeigt Tränenspur und eingeritzte Warnung")
    json.dump(plan, open(HERE / "assets" / "plan.json", "w"), ensure_ascii=False, indent=1)
    print("path", PATH, "scenes", len(K.scenes), "tweens", len(K.tl), "bytes", len(html), "total", TOTAL)


if __name__ == "__main__":
    main()
    if "--mix" in sys.argv:
        import mix
        mix.run()
