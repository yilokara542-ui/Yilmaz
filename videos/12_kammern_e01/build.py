#!/usr/bin/env python3
"""THE LAST NIGHT · 20 KAMMERN · Folge 1 „BLEIB NICHT STEHEN“  (gebaut nach DREHBUCH.md)

Gezogen (draw20.py, secrets.SystemRandom, db20/draws20.json): THE HOLLOW DEER (K-11) + FUNKGERÄT (ITEM 05).
Die Auswahl im Bild ist ECHT: der Suchscheinwerfer folgt draw20.path(reel_seed, Ergebnis) und endet auf der gespeicherten
Ziehung; episode.json muss dazu passen, sonst bricht der Build ab.

Run:  python3 build.py [episode.json|episode_B.json] [--mix]   ->  index.html (+ assets/mix.m4a)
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

# ----------------------------------------------------------------- Zeitachse
# Ab dem Gegenstand rechnen die Bausteine in der Zeit der Sprachaufnahme (Take); TM() bildet sie auf die Filmzeit ab.
# Der Anfang (Kammerwand, schneller Scroll, Stopp, Ausbruch, Nahaufnahme) wird direkt in Filmzeit gebaut (with raw()).
ANCH = [(0.0, 0.0), (29.70, 18.90)]      # Take bis 29.70 (Labor/Ausbruch) wird in Filmzeit neu gebaut, danach -10.80
RAWF = [False]


def TM(t):
    if t <= 0:
        return t
    for (a0, b0), (a1, b1) in zip(ANCH, ANCH[1:]):
        if t <= a1:
            return round(b0 + (t - a0) * (b1 - b0) / (a1 - a0), 3)
    a, b = ANCH[-1]
    return round(t + b - a, 3)


def TMinv(f):
    """Filmzeit -> Take-Zeit (für Beat-Fenster, die in Filmzeit gebaut werden)"""
    (a0, b0), (a1, b1) = ANCH
    return round(f * a1 / b1, 3) if f <= b1 else round(f + a1 - b1, 3)


_at0, _tw0, _sc0, _ov0, _fl0, _bo0 = K.at, K.tween, K.scene, K.overlay, K.flash, K.blackout


def _at_m(t, sel, **pr):
    _at0(t if RAWF[0] else TM(t), sel, **pr)


def _tw_m(t, sel, dur, ease="power2.out", frm=None, late=False, **pr):
    if not RAWF[0]:
        t2 = TM(t)
        dur = dur if "repeat" in pr else max(0.001, round(TM(t + dur) - t2, 3))
        t = t2
    _tw0(t, sel, dur, ease, frm, late, **pr)


def _raw(fn, mapped):
    def w(*a, **kw):
        if RAWF[0]:
            return fn(*a, **kw)
        a = list(a)
        for k in mapped:
            if k < len(a):
                a[k] = TM(a[k])
        RAWF[0] = True
        try:
            return fn(*a, **kw)
        finally:
            RAWF[0] = False
    return w


K.at, K.tween = _at_m, _tw_m
BM.at, BM.tween = _at_m, _tw_m          # beast_motion hat at/tween beim Import gebunden
K.scene, K.overlay, K.flash, K.blackout = _raw(_sc0, (0, 1)), _raw(_ov0, (0, 1)), _raw(_fl0, (0,)), _raw(_bo0, (0, 1))


class raw:
    def __enter__(self):
        RAWF[0] = True

    def __exit__(self, *a):
        RAWF[0] = False


at, tween, loop, flicker, shake, scene, overlay, flash, blackout, uid = (K.at, K.tween, K.loop, K.flicker, K.shake, K.scene,
                                                                       K.overlay, K.flash, K.blackout, K.uid)
svg, TICKS = K.svg, K.TICKS


def loop(*a, **kw):
    """Schleifen erst ab ihrem Start rendern (sonst leuchtet z. B. der Ergebnis-Marker schon vor der Auswahl)"""
    kw.setdefault("late", True)
    K.loop(*a, **kw)
W, H, RED, INK, GREEN, VIGN = K.W, K.H, K.RED, K.INK, K.GREEN, K.VIGN
DEERC = KM.ACC["hollow_deer"]     # Glimmgrün des Hirschs
RADC = R.ACCENT["radio"]          # Grün des Funk-Displays
ORANGE = "#e86a1e"
WARN = "#ffb020"

# ----------------------------------------------------------------- Gegenstand in der Hand: neue Items aus relics.py
_ITEM0 = C.item
C.item = lambda kind, p: R.draw(kind, p) if kind in R.FUNCS else _ITEM0(kind, p)
K.HELD["radio"] = 0.24

# ----------------------------------------------------------------- Folgen-Zustand (fest, nie neu gefragt)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STATE_FILE = HERE / (ARGS[0] if ARGS else "episode.json")
STATE = json.loads(STATE_FILE.read_text())
DRAW = DR.load()["episodes"][str(STATE["episode"])]
if (STATE["monster"], STATE["item"]) != (DRAW["monster"], DRAW["item"]):
    raise SystemExit(f"episode.json ({STATE['monster']} + {STATE['item']}) passt nicht zur gespeicherten Ziehung "
                     f"({DRAW['monster']} + {DRAW['item']}). Gezeigt = erzählt.")
MON, ITEM = STATE["monster"], STATE["item"]
if (MON, ITEM) != ("hollow_deer", "radio"):
    raise SystemExit("Dieser Build gehört zu Folge 1 (hollow_deer + radio).")
PATH = STATE["path"]                       # run = weiterlaufen (SUCCESS), hide = verstecken (FAILED)
M, IT = D.MONSTERS[MON], D.ITEMS[ITEM]
TI = KM.ORDER.index(MON)                    # 10 = K-11
assert D.combo(MON, ITEM) is None          # keine Sonder-Kombination: nur die Grundfunktion (Warnungen)

# ----------------------------------------------------------------- Sprachplatzierung
# assets/vo_k01f.mp3 = EINE Aufnahme (vo_k01.mp3, 1 Generierung) mit atempo 1.08; Wortzeiten words_k01f.json
RAW = json.load(open(HERE / "assets" / "words_k01f.json"))["words"]
DEC_END = 60.15                            # Ende der Entscheidungsfrage; danach 3-2-1 (2,75 s)
SHIFT_A = 2.75                             # Ende A: Take 60.15.. -> Film 62.9..
SHIFT_B = 62.9 - 73.98                     # Ende B: Take 73.98.. -> Film 62.9..
# (Take von, Take bis, Filmstart, Funk-Filter)
_COMMON = [(29.75, 47.17, 29.75, ""), (47.19, 52.25, 47.19, "radio"), (52.62, 60.13, 52.62, "")]
_A = [(60.13, 72.44, 60.13 + SHIFT_A, ""), (72.50, 73.95, 72.50 + SHIFT_A, "radio")]
_B = [(73.96, 78.20, 73.96 + SHIFT_B, ""), (78.24, 79.76, 78.24 + SHIFT_B, "whisper"), (79.80, 82.45, 79.80 + SHIFT_B, "")]
if PATH == "run":
    VO = _COMMON + _A
    END0 = 73.95 + SHIFT_A + 0.25          # 76.95: Endkarte
else:
    VO = _COMMON + _B
    END0 = 82.45 + SHIFT_B + 0.2           # 71.57
CTA0 = END0 + 4.7                          # Abstimmung
VO.append((83.00, 85.80, CTA0 + 0.25, ""))
TOTAL = round(CTA0 + 0.25 + 2.8 + 1.4, 2)
# Anfang in FILMZEIT (Take von, Take bis, Filmstart, Filter): Hook-Sätze, „Zufällig.“, Scroll-Sätze, Ausbruch, Nahaufnahme
VO_R = [(0.20, 4.95, 0.20, ""), (17.12, 17.98, 5.10, ""), (18.10, 22.66, 6.00, ""),
        (28.315, 29.66, 11.90, ""), (22.76, 28.315, 13.30, "")]


def _words(vo=None):
    vo = VO if vo is None else vo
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


WORDS = _words()
WORDS_R = _words(VO_R)


def _key(w):
    return w["text"].lower().strip('".,?!:…').rstrip(".")


def wt(text, after=0.0):
    """Filmzeit des ersten gesprochenen Worts `text` ab Filmzeit `after`"""
    for w in WORDS:
        if w["fs"] >= after - 1e-6 and _key(w) == text.lower():
            return w["fs"]
    raise KeyError(text)


def wr(text, after=0.0):
    """wie wt, aber für den Anfang (Filmzeit)"""
    for w in WORDS_R:
        if w["fs"] >= after - 1e-6 and _key(w) == text.lower():
            return w["fs"]
    raise KeyError(text)


K.DEFS = K.DEFS.replace("</defs>", Fo.DEFS + "</defs>") if "fsky" not in K.DEFS else K.DEFS
K.DEFS = K.DEFS.replace("</defs>", (
    f'<radialGradient id="deerg"><stop offset="0" stop-color="{DEERC}" stop-opacity=".75"/><stop offset="1" stop-color="{DEERC}" stop-opacity="0"/></radialGradient>'
    f'<radialGradient id="radg"><stop offset="0" stop-color="{RADC}" stop-opacity=".55"/><stop offset="1" stop-color="{RADC}" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="warmg"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".7"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="alarmg"><stop offset="0" stop-color="#ff2a2a" stop-opacity=".6"/><stop offset="1" stop-color="#ff2a2a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="creek" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d3a5a"/><stop offset="1" stop-color="#06101c"/></linearGradient>'
    '</defs>'), 1) if 'id="deerg"' not in K.DEFS else K.DEFS

WIN = {}


def beat(bid, t0, t1):
    WIN[bid] = (round(t0, 3), round(t1, 3))


def hero(x, y, s, expr="neutral", item=True, back=False):
    return K.hero_at(x, y, s, expr, item=ITEM if item else None, back=back)


def deer(p, x, y, s, flip=False):
    """THE HOLLOW DEER (beasts.py), Füße bei (x, y); äußere Gruppe {p}w für Sprünge zwischen Schnitten"""
    fl = " scale(-1,1)" if flip else ""
    return (f'<g id="{p}w"><g transform="translate({x},{y}) scale({s}){fl}" style="filter:drop-shadow(0 0 10px {DEERC}55)">'
            f'{B.draw(MON, p)}</g></g>')


def pop(sel, t, origin="540 300", s0=1.7):
    tween(t, sel, 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": s0, "svgOrigin": origin}, opacity=1, scale=1)


# ================================================================= 1–6  LABOR: Kammerwand -> schneller Scroll -> Stopp -> Ausbruch -> Nahaufnahme
# [FB 18.12.] Kein Durchzählen, keine 20 Einzelvorstellungen: die Kamera scrollt schnell über alle 20 Kammern (Schlangenlinie),
# wird langsamer, zögert, und bleibt plötzlich auf der gespeicherten Ziehung stehen. Danach sofort Rotlicht, Alarm, Risse, Ausbruch.
# Alles hier in FILMZEIT (with raw()).
TICKS_RAW, SFX_RAW = [], []
HOPS = {}
SC0 = 4.45                                   # Scroll beginnt (Ende von „…öffnet sich eine.“)
STOP = round(wr("kammer", 9.0) - 0.05, 3)    # „Kammer elf.“ – hier bleibt die Kamera stehen
LAB_END = round(STOP + 0.62, 3)              # Schnitt in die Ausbruch-Kammer
TSH = round(wr("glas", 11.0) - 0.05, 3)      # „Dann springt das Glas.“
BO_END = 18.90                                # Ende Nahaufnahme -> Notfallschrank
SCROLL_S = 2.0                                # Kamera-Maßstab beim Scrollen: zwei Kammern im Bild


def beat_f(bid, f0, f1):
    """Beat-Fenster aus Filmzeit (WIN speichert Take-Zeit, TM() bildet zurück)"""
    WIN[bid] = (TMinv(f0), TMinv(f1))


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
        # Uhr springt bei „Zufällig.“ auf 03:17
        tz = wr("zufällig", 4.9) - 0.05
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


def b_reveal():
    """Spannung -> Rotlicht + Alarm -> Risse -> Glas springt -> Hirsch steigt heraus -> Nahaufnahme mit Name und Fähigkeit"""
    t0, t1 = LAB_END, BO_END
    tal = round(t0 + 0.5, 3)
    beat_f("reveal", t0, tal)
    beat_f("breakout", tal, t1)
    p = uid("RV")
    u = 740 / KM.CW
    cx0, cy0, cw, ch = 170, 330, 740, KM.CH * u
    gx, gy, gw, gh = cx0 + 14 * u, cy0 + 30 * u, cw - 28 * u, ch - 82 * u
    hx, hy, base = _head_in(cx0, cy0, cw, ch)
    cracks = [f"M{540},{gy + gh * 0.45} l-80,-120 l40,-90 l-70,-110", f"M{540},{gy + gh * 0.45} l110,-60 l50,-150",
              f"M{540},{gy + gh * 0.45} l-150,50 l-80,150 l-110,40", f"M{540},{gy + gh * 0.45} l40,160 l-50,190",
              f"M{540},{gy + gh * 0.45} l200,-210 l120,-50", f"M{540},{gy + gh * 0.45} l190,120 l60,160"]
    shards, _ = K.shards(p, 540, gy + gh * 0.45, n=26, seed=7)
    card = (f'<g id="{p}cd" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text id="{p}n0" x="540" y="196" font-size="30" letter-spacing="8" fill="#9aa0b0" opacity="0">KAMMER {M["kammer"]} · BEDROHUNG {"●" * M["bedrohung"]}{"○" * (5 - M["bedrohung"])}</text>'
            f'<text id="{p}n1" x="540" y="276" font-size="88" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">THE <tspan fill="{DEERC}">HOLLOW DEER</tspan></text></g>')
    info = (f'<g id="{p}if" opacity="0" font-family="Montserrat" font-weight="900">'
            f'<rect x="80" y="1300" width="920" height="170" rx="14" fill="#07080c" fill-opacity=".9" stroke="{DEERC}" stroke-width="4"/>'
            f'<text x="110" y="1355" font-size="28" letter-spacing="3" fill="#9aa0b0">FÄHIGKEIT</text>'
            f'<text x="110" y="1402" font-size="34" fill="#fff">KOMMT NÄHER, SOLANGE DU</text><text x="110" y="1446" font-size="34" fill="#fff"><tspan fill="{RED}">STILLSTEHST.</tspan></text>'
            f'<text x="970" y="1355" text-anchor="end" font-size="28" letter-spacing="3" fill="#9aa0b0">SCHWÄCHE</text>'
            f'<text x="970" y="1446" text-anchor="end" font-size="60" fill="{RED}">???</text></g>')
    warn = (f'<g id="{p}wn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<rect x="110" y="150" width="860" height="140" rx="12" fill="#1a0a02" stroke="{WARN}" stroke-width="8"/>'
            f'<text x="540" y="206" font-size="30" letter-spacing="5" fill="{WARN}">WARNUNG · KAMMER {M["kammer"]}</text>'
            f'<text x="540" y="264" font-size="50" fill="#fff">EINDÄMMUNG <tspan fill="{RED}">VERLETZT</tspan></text></g>')
    big = KM.defs(p) + KM.chamber(p, TI, cx0, cy0, cw, ch, lit=True, glass=True)
    mx = f"{p}x_"                                   # dieselbe Zeichnung AUSSERHALB der Kuppel (sonst schneidet die Glasform ab)
    inner = (f'<rect width="{W}" height="{H}" fill="#07080c"/>'
             + "".join(f'<rect x="{x}" y="0" width="26" height="{H}" fill="#101219"/>' for x in range(-20, 1100, 140))
             + f'<circle cx="540" cy="900" r="700" fill="url(#deerg)" opacity=".22"/>' + big
             + f'<g id="{p}cr">' + "".join(f'<path id="{p}k{k}" d="{d}" stroke="#e8fff0" stroke-width="7" fill="none" stroke-dasharray="500" stroke-dashoffset="500" style="filter:drop-shadow(0 0 6px {DEERC})"/>' for k, d in enumerate(cracks)) + '</g>'
             + shards
             + f'<g id="{p}ox" opacity="0">{B.fitted(MON, mx, 540, base, gw * 0.86, gh * 0.86)[0]}</g>'
             + f'<rect id="{p}rl" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:screen"/>'
             + K.beacon(70, 360, 24) + K.beacon(1010, 360, 24) + card + info + warn + VIGN)
    mp = f"{p}m{TI}_"
    org = f"540 {base:.0f}"                          # Wachsen aus den Füßen
    with raw():
        sid = scene(t0, t1, inner, cam=None, bg="#07080c")
        cam = f"#{sid}c"
        BM.life(MON, mp, t0, TSH, seed=31)
        at(t0, f"#{p}sp{TI}", opacity=0.6)
        tween(t0, cam, 1.0, ease="power2.out", frm={"scale": 1.3, "transformOrigin": "50% 45%"}, scale=1.0)
        tween(t0 + 1.0, cam, TSH - t0 - 1.0, ease="sine.in", scale=1.08, late=True)
        # Spannung: der Kopf dreht sich zu dir, dann Rotlicht + Alarm
        tween(t0 + 0.15, f"#{mp}hd", 0.45, ease="power3.out", rotation=-16, svgOrigin=BM._o(MON, "hd"), late=True)
        TICKS_RAW.append((round(t0 + 0.15, 3), "breath"))
        tween(tal, f"#{p}wn", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 220"}, opacity=1, scale=1)
        loop(tal, t1, f"#{p}rl", 0.5, {"opacity": 0.0}, {"opacity": 0.3})
        loop(tal, t1, f"#{sid} .bcn", 0.5, {"opacity": 0.2}, {"opacity": 1})
        at(tal, f"#{p}led{TI}", attr={"fill": RED})
        at(tal, f"#{p}lt{TI}", opacity=0.55)
        TICKS_RAW.append((tal, "alarm"))
        SFX_RAW.append(("sfx_alarm.mp3", 0, TSH - tal + 1.2, tal, -4, f",afade=t=out:st={TSH - tal + 0.6:.2f}:d=0.6"))
        # der Hirsch drückt gegen das Glas: Risse in drei Stößen
        hits = [round(tal + 0.55, 3), round(tal + 1.05, 3), round(wr("springt", 11.5) - 0.05, 3)]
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
        flash(TSH, "#e8fff0", 0.7, 0.2)
        shake(cam, TSH, 26, 8)
        TICKS_RAW.append((TSH, "shatter"))
        SFX_RAW.append(("sfx_shatter.mp3", 0, None, TSH - 0.05, 3, ""))
        tween(TSH + 0.5, f"#{p}wn", 0.3, opacity=0, late=True)
        tween(TSH, cam, 0.5, ease="power2.out", scale=1.0, late=True)
        # gestelzt heraus: Kopie ohne Glas-Beschnitt übernimmt, größer, nach vorn, Beine einzeln
        at(TSH, f"#{p}mw{TI}", opacity=0)
        at(TSH, f"#{p}ox", opacity=1)
        at(TSH, f"#{mx}hd", rotation=-16, svgOrigin=BM._o(MON, "hd"))
        mp = mx
        to = TSH + 0.1
        tween(to, f"#{p}ox", 0.9, ease="power2.inOut", y=170, scale=1.3, svgOrigin=org, late=True)   # Hülle in Bildkoordinaten
        for k, leg in enumerate(("lf", "lb", "lf2", "lb2")):
            tl_ = to + 0.05 + k * 0.18
            tween(tl_, f"#{mp}{leg}", 0.14, ease="power2.out", rotation=-14, svgOrigin=BM._o(MON, leg), late=True)
            tween(tl_ + 0.14, f"#{mp}{leg}", 0.14, ease="power2.in", rotation=0, svgOrigin=BM._o(MON, leg), late=True)
            TICKS_RAW.append((round(tl_, 3), "wood"))
        BM.life(MON, mp, to + 1.0, t1, seed=33)
        # Nahaufnahme: Name, Schädel groß, dann Fähigkeit
        hx2, hy2 = 540 + (hx - 540) * 1.3, base + (hy - base) * 1.3 + 170
        tw_ = wr("the", 13.0) - 0.1
        tween(tw_, f"#{p}n0", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
        pop(f"#{p}n1", tw_ + 0.1, "540 250")
        TICKS_RAW.append((round(tw_ + 0.1, 3), "stamp"))
        tsk = wr("schädel", tw_)
        ox, oy = round(100 * hx2 / W, 1), 20.0          # Ursprung oben: Kopf bleibt im Bild, Sockel verlässt es nach unten
        tween(tsk - 0.25, cam, 0.8, ease="power2.inOut", scale=1.8, transformOrigin=f"{ox}% {oy}%", late=True)
        tween(tsk - 0.25, f"#{p}cd", 0.3, opacity=0, late=True)
        TICKS_RAW.append((tsk, "breath"))
        tn = wr("kommt", tsk)
        tween(tn - 0.2, cam, 0.8, ease="power2.inOut", scale=1.0, late=True)
        tween(tn - 0.2, f"#{p}cd", 0.3, opacity=1, late=True)
        tween(tn, f"#{p}if", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
        tst = wr("stillstehst", tn)
        tween(tst, f"#{p}ox", 0.3, ease="power3.out", y=200, scale=1.36, svgOrigin=org, late=True)   # ein gestelzter Schritt
        TICKS_RAW.append((tst, "wood"))
        SFX_RAW.append(("sfx_sting4.mp3", 0, None, tsk - 0.1, -8, ""))


# ================================================================= 7  GEGENSTAND: Notfallschrank -> FUNKGERÄT
def b_item():
    t0 = WIN["breakout"][1]
    tf = wt("funkgerät", t0) - 0.12
    t1 = wt("du", 34.6) - 0.1
    beat("item_cabinet", t0, tf)
    beat("item", tf, t1)
    p = uid("NS")
    # Schrank an der Laborwand, Rotlicht, Tür klappt auf, drinnen das Funkgerät mit grünem Display
    inner = (f'<rect width="{W}" height="{H}" fill="#101219"/>'
             + "".join(f'<rect x="0" y="{y}" width="{W}" height="6" fill="#0b0c12"/>' for y in range(120, 1900, 160))
             + f'<circle cx="540" cy="760" r="800" fill="url(#alarmg)" opacity=".5"/>'
             f'<rect x="220" y="420" width="640" height="980" rx="20" fill="#2a2f3a" stroke="{INK}" stroke-width="10"/>'
             f'<rect x="250" y="450" width="580" height="920" rx="10" fill="#07080c"/>'
             f'<circle cx="540" cy="900" r="320" fill="url(#radg)" opacity=".6"/>'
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
    loop(to, tf, f"#{p}rds", 0.4, {"opacity": 0.4}, {"opacity": 1}, ease="steps(2)")
    TICKS.extend([(to, "click"), (to + 0.1, "door")])
    # Item-Karte: groß, Name, Fähigkeit, Grenze, Animation (Display springt an, Wellen aus der Antenne)
    q = uid("IT")
    inner2 = (f'<rect width="{W}" height="{H}" fill="#06080a"/><circle cx="540" cy="900" r="760" fill="url(#radg)" opacity=".35"/>'
              + "".join(f'<circle cx="540" cy="900" r="{r}" fill="none" stroke="{RADC}" stroke-opacity=".08" stroke-width="3"/>' for r in (260, 400, 540, 680))
              + f'<g id="{q}it"><g transform="translate(540,820) scale(2.1)">{R.draw(ITEM, q + "r")}</g></g>'
              f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
              f'<text id="{q}t0" x="540" y="196" font-size="30" letter-spacing="8" fill="#9aa0b0" opacity="0">ITEM {IT["nr"]:02d} · {IT["kategorie"].upper()}</text>'
              f'<text id="{q}t1" x="540" y="290" font-size="104" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">FUNK<tspan fill="{ORANGE}">GERÄT</tspan></text>'
              f'<g id="{q}t2" opacity="0"><rect x="90" y="1210" width="900" height="200" rx="14" fill="#07080c" fill-opacity=".92" stroke="{RADC}" stroke-width="4"/>'
              f'<text x="540" y="1268" font-size="26" letter-spacing="4" fill="#9aa0b0">FÄHIGKEIT</text>'
              f'<text x="540" y="1320" font-size="40" fill="#fff">EMPFÄNGT <tspan fill="{RADC}">WARNUNGEN</tspan></text>'
              f'<text x="540" y="1378" font-size="28" fill="{WARN}">GRENZE: NUR IN SENDERNÄHE · 2 LADUNGEN</text></g></g>'
              + VIGN)
    sid2 = scene(tf, t1, inner2, cam=(1.0, 1.06), bg="#06080a")
    tween(tf, f"#{q}it", 0.35, ease="back.out(1.8)", frm={"scale": 0.4, "opacity": 0, "svgOrigin": "540 820"}, scale=1, opacity=1)
    loop(tf + 0.4, t1, f"#{q}it", 1.6, {"y": -10}, {"y": 10})
    tween(tf + 0.05, f"#{q}t0", 0.3, frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    pop(f"#{q}t1", tf + 0.15, "540 260")
    te = wt("empfängt", tf)
    tween(te - 0.1, f"#{q}t2", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
    at(te, f"#{q}rfx", opacity=1)
    loop(te, t1, f"#{q}rfx", 0.35, {"opacity": 0.2}, {"opacity": 1}, ease="steps(2)")
    loop(te, t1, f"#{q}rds", 0.25, {"x": -6}, {"x": 6}, ease="steps(2)")
    TICKS.extend([(tf, "whoosh"), (tf + 0.15, "stamp"), (te, "radio"), (te + 0.6, "beep")])


# ================================================================= 8  FLUCHT + ERSTE BEGEGNUNG
def b_escape():
    t0 = WIN["item"][1]
    tw_ = wt("hinaus", t0) - 0.1
    t1 = wt("zwischen", tw_) - 0.12
    beat("escape", t0, tw_)
    beat("forest_stop", tw_, t1)
    p = uid("NA")
    hp, hh = hero(540, 1700, 0.9, "determined", back=True)
    inner = (K.corridor(p, door_open=True, sign="NOTAUSGANG")
             + f'<rect width="{W}" height="{H}" fill="{RED}" opacity=".12"/>' + f'<g id="w{hp}">{hh}</g>' + VIGN)
    sid = scene(t0, tw_, inner, cam=(1.0, 1.1), origin="50% 42%", bg="#0c0e14")
    K.walk(hp, t0, tw_, 0, step=0.24, run=True)
    tween(t0, f"#w{hp}", tw_ - t0, ease="power1.in", scale=0.45, y=-420, svgOrigin="540 1700")
    TICKS.extend([(t0 + 0.1, "run")])
    # Wald: er läuft ins Bild, bleibt stehen, atmet
    q = uid("WD")
    hp2, hh2 = hero(300, 1660, 0.62, "fear")
    inner2 = Fo.forest_bg(q, seed=21, horizon=1150, ground=1520, path=True) + f'<g id="w{hp2}">{hh2}</g>' + VIGN
    sid2 = scene(tw_, t1, inner2, cam=(1.0, 1.04), bg="#05070c")
    tst = wt("stehen", tw_) - 0.1
    K.walk(hp2, tw_, tst, 360, step=0.26, run=True)
    tween(tw_, f"#{q}mid", tst - tw_, ease="power1.out", x=-160)
    tween(tw_, f"#{q}fg", tst - tw_, ease="power1.out", x=-320)
    K.exhausted_stand(hp2, tst, t1)
    K.expr(hp2, tst + 0.3, "exhausted")
    TICKS.extend([(tw_, "run"), (tst + 0.2, "breath"), (tst + 1.8, "breath")])


def b_encounter():
    """„Zwischen den Bäumen steht etwas.“ Über die Schulter: der Hirsch klein zwischen den Stämmen.
    „Du blinzelst.“ – Schwarz (Lidschlag). „Es steht näher.“ Er bewegt sich NUR zwischen den Bildern (Regel)."""
    t0 = WIN["forest_stop"][1]
    t1 = wt("das", 45.3) - 0.1
    beat("first_encounter", t0, t1)
    p = uid("EN")
    hp, hh = hero(820, 2350, 1.55, "fear", back=True)
    dp = p + "D"
    inner = (Fo.forest_bg(p, seed=33, horizon=1120, ground=1500, path=False, gap=(380, 760))
             + f'<circle id="{p}dg" cx="560" cy="1060" r="140" fill="url(#deerg)" opacity=".35"/>'
             + deer(dp, 560, 1190, 0.16) + f'<g id="w{hp}" style="filter:brightness(.6)">{hh}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.06), origin="52% 55%", bg="#05070c")
    BM.life(MON, dp, t0, t1, seed=41)
    TICKS.extend([(t0 + 0.1, "breath")])
    tb = wt("blinzelst", t0) + 0.25
    blackout(tb, tb + 0.18)
    # zwischen den Bildern: näher und größer
    at(tb + 0.09, f"#{dp}w", x=-40, y=260, scale=2.1, svgOrigin="560 1190")
    at(tb + 0.09, f"#{p}dg", x=-40, y=260, scale=2.1, svgOrigin="560 1190")
    at(tb + 0.09, f"#{dp}hd", rotation=-10, svgOrigin=BM._o(MON, "hd"))
    tn = wt("näher", tb)
    shake(f"#{sid}c", tn, 12, 4)
    K.startle(hp, tn + 0.05)
    TICKS.extend([(tb, "click"), (tn, "boom"), (tn + 0.3, "wood")])


# ================================================================= 9  FUNKGERÄT: Warnung (Grundfunktion)
def b_radio():
    t0 = WIN["first_encounter"][1]
    t1 = wt("deine", 52.4) - 0.1
    beat("radio_warning", t0, t1)
    p = uid("RW")
    dp = p + "D"
    lines = [("LEITSTELLE AN ALLE", "#fff", "leitstelle"), (f"KAMMER 11 IST OFFEN", RED, "kammer"),
             ("NICHT STEHEN BLEIBEN", WARN, "nicht"), ("ÜBER FLIESSENDES WASSER", RADC, "über"), ("KOMMT ES NICHT", RADC, "über")]
    disp = [f'<g id="{p}lcd"><rect x="110" y="420" width="860" height="470" rx="18" fill="#03100a" fill-opacity=".94" stroke="{RADC}" stroke-width="5"/>'
            f'<text x="150" y="480" font-family="Montserrat" font-weight="900" font-size="26" letter-spacing="4" fill="{RADC}">EMPFANG · KANAL 3 · 03:17</text>']
    for k, (txt, col, _) in enumerate(lines):
        disp.append(f'<clipPath id="{p}cl{k}"><rect id="{p}cr{k}" x="140" y="{520 + k * 74}" width="0" height="70"/></clipPath>'
                    f'<text clip-path="url(#{p}cl{k})" x="150" y="{575 + k * 74}" font-family="Montserrat" font-weight="900" font-size="50" fill="{col}">{txt}</text>')
    disp.append('</g>')
    hand = K.hand_from_bottom(560, 1920, 1.4, -8, hid=p + "hn")
    inner = (Fo.forest_bg(p, seed=51, horizon=1100, ground=1500, path=False, gap=(300, 820))
             + f'<rect width="{W}" height="{H}" fill="#020306" opacity=".45"/>'
             + deer(dp, 700, 1260, 0.2)
             + f'<circle cx="540" cy="1350" r="420" fill="url(#radg)" opacity=".45"/>'
             + f'<g id="{p}rd"><g transform="translate(560,1450) scale(1.9)">{R.draw(ITEM, p + "r")}</g></g>'
             + hand + "".join(disp)
             + f'<rect id="{p}nz" width="{W}" height="{H}" fill="#cfe6d8" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.06), origin="50% 60%", bg="#05070c")
    BM.life(MON, dp, t0, t1, seed=52)
    tk = wt("knackt", t0) - 0.1
    loop(t0, t1, f"#{p}rds", 0.2, {"x": -5}, {"x": 5}, ease="steps(2)")
    at(tk, f"#{p}rfx", opacity=1)
    loop(tk, t1, f"#{p}rfx", 0.3, {"opacity": 0.2}, {"opacity": 1}, ease="steps(2)")
    flicker(f"#{p}nz", tk, [(0, 0.35), (0.06, 0), (0.12, 0.25), (0.2, 0)])
    TICKS.extend([(tk, "radio"), (tk + 0.6, "radio")])
    tween(t0, f"#{p}lcd", 0.3, frm={"opacity": 0, "y": -30}, opacity=1, y=0)
    # Text läuft mit der Funkstimme mit (Zeilen = Wortzeiten)
    starts = [wt("leitstelle", t0), wt("kammer", t0), wt("nicht", t0), wt("über", t0), wt("kommt", t0)]
    for k, ts in enumerate(starts):
        tween(ts - 0.05, f"#{p}cr{k}", 0.55, ease="none", attr={"width": 820})
        TICKS.append((round(ts, 3), "type"))
    # bei jedem Funk-Knacken ein Bildstörung – dazwischen steht er näher (er hört zu, er steht still)
    for k, (ts, (dx, dy, s)) in enumerate(zip(starts[1:4], ((-60, 120, 1.6), (-120, 260, 2.4), (-160, 420, 3.3)))):
        tg = ts - 0.15
        flicker(f"#{p}nz", tg, [(0, 0.5), (0.08, 0)])
        at(tg + 0.04, f"#{dp}w", x=dx, y=dy, scale=s, svgOrigin="700 1260")
        TICKS.append((round(tg, 3), "static"))
    shake(f"#{sid}c", starts[2], 10, 4)


# ================================================================= 10  ENTSCHEIDUNG: Hütte (links) oder Bach (rechts)
def b_decision():
    t0 = WIN["radio_warning"][1]
    t1 = DEC_END + 2.75
    beat("decision", t0, t1)
    p = uid("DC")
    hp, hh = hero(540, 1720, 0.7, "exhausted", back=True)
    dp = p + "D"
    creek = (f'<g id="{p}ck" opacity="0"><path d="M760,1310 Q900,1280 1100,1300 L1100,1440 Q920,1410 740,1450z" fill="url(#creek)"/><circle cx="930" cy="1360" r="160" fill="#9fd0ff" opacity=".08"/>'
             + "".join(f'<path class="{p}wv" d="M{800 + k * 60},{1350 + k * 8} h40" stroke="#9fd0ff" stroke-width="4" opacity=".5"/>' for k in range(5)) + '</g>')
    inner = (Fo.forest_bg(p, seed=61, horizon=1150, ground=1520, path=True)
             + f'<circle id="{p}hg" cx="250" cy="1250" r="300" fill="url(#warmg)" opacity=".5"/>'
             + Fo.hut(240, 1400, 0.62, pid=p + "ht")
             + f'<rect x="760" y="1100" width="340" height="190" fill="#020306" opacity=".55"/>' + creek
             + deer(dp, 560, 1160, 0.1)
             + f'<g id="w{hp}">{hh}</g>'
             + f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="{p}la" opacity="0"><rect x="100" y="880" width="300" height="66" rx="10" fill="#000" fill-opacity=".65" stroke="#ffcf7a" stroke-width="4"/>'
             f'<text x="250" y="926" font-size="34" fill="#fff">HÜTTE · RIEGEL</text></g>'
             f'<g id="{p}lb" opacity="0"><rect x="700" y="1150" width="320" height="66" rx="10" fill="#000" fill-opacity=".65" stroke="#9fd0ff" stroke-width="4"/>'
             f'<text x="860" y="1196" font-size="34" fill="#fff">BACH · DUNKEL</text></g></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05070c")
    cam = f"#{sid}c"
    BM.life(MON, dp, t0, t1, seed=62)
    at(t0, f"#{dp}w", opacity=0.0)
    tween(t0, cam, 1.4, ease="sine.out", frm={"scale": 1.25, "transformOrigin": "50% 70%"}, scale=1.0)
    K.exhausted_stand(hp, t0, DEC_END)
    tl = wt("links", t0)
    at(t0, cam, transformOrigin="50% 65%")
    tween(tl - 0.2, cam, 0.8, ease="power2.inOut", scale=1.25, x=130, late=True)
    tween(tl, f"#{p}la", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    loop(tl, t1, f"#{p}hg", 1.1, {"opacity": 0.4}, {"opacity": 0.6})
    K.look(hp, tl, -18)
    tr = wt("rechts", tl)
    tween(tr - 0.2, cam, 0.9, ease="power2.inOut", scale=1.25, x=-130, late=True)
    tween(wt("rauscht", tr) - 0.1, f"#{p}ck", 0.8, opacity=1)
    tween(wt("rauscht", tr), f"#{p}lb", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    loop(tr, t1, f".{p}wv", 0.6, {"x": -10}, {"x": 10})
    K.look(hp, tr, 18)
    tv = wt("verstecken", tr)
    tween(tv - 0.2, cam, 0.8, ease="power2.inOut", scale=1.0, x=0, late=True)
    K.look(hp, tv, 0)
    # Hirsch: zwischen den Stämmen hinten, taucht beim Zurückfahren auf – er kommt, weil du stehst
    at(tv - 0.2, f"#{dp}w", opacity=1)
    at(DEC_END + 0.6, f"#{dp}w", scale=1.8, y=60, svgOrigin="560 1160")
    at(DEC_END + 1.5, f"#{dp}w", scale=2.6, y=130, svgOrigin="560 1160")
    TICKS.extend([(tr, "splash_soft"), (DEC_END + 0.6, "wood"), (DEC_END + 1.5, "wood")])
    cards = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<g id="dca" opacity="0"><rect x="60" y="300" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="#ffcf7a" stroke-width="8"/>'
             f'<text x="290" y="390" font-size="80" fill="#fff">A</text><text x="290" y="456" font-size="36" fill="#fff">VERSTECKEN</text>'
             f'<text x="290" y="502" font-size="28" fill="#9aa0b0">HÜTTE · RIEGEL</text></g>'
             f'<g id="dcb" opacity="0"><rect x="560" y="300" width="460" height="230" rx="20" fill="#0c0d12" fill-opacity=".92" stroke="#9fd0ff" stroke-width="8"/>'
             f'<text x="790" y="390" font-size="80" fill="#fff">B</text><text x="790" y="456" font-size="36" fill="#fff">WEITERLAUFEN</text>'
             f'<text x="790" y="502" font-size="28" fill="#9aa0b0">BACH · KEINE KRAFT</text></g>'
             + "".join(f'<text id="dcn{k}" x="540" y="820" font-size="200" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">{3 - k}</text>' for k in range(3))
             + '</g>')
    overlay(tv - 0.1, t1, svg(cards), z=5)
    tween(tv - 0.1, "#dca", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -60}, opacity=1, x=0)
    tween(wt("weiterlaufen", tv) - 0.1, "#dcb", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": 60}, opacity=1, x=0)
    tween(tv - 0.2, f"#{p}la,#{p}lb", 0.2, opacity=0, late=True)
    for k in range(3):
        tc = DEC_END + 0.05 + k * 0.9
        pop(f"#dcn{k}", tc, "540 760", 1.8)
        if k < 2:
            at(tc + 0.85, f"#dcn{k}", opacity=0)
        TICKS.append((round(tc, 3), "beep"))


# ================================================================= 11A  WEITERLAUFEN -> Bach -> SUCCESS
def b_run():
    t0 = DEC_END + 2.75
    tw_ = wt("dann", t0) - 0.12
    beat("run", t0, tw_)
    p = uid("RN")
    hp, hh = hero(620, 1640, 0.6, "determined")
    dp = p + "D"
    inner = (Fo.forest_bg(p, seed=71, horizon=1150, ground=1520, path=True) + deer(dp, 150, 1560, 0.3)
             + f'<g id="w{hp}">{hh}</g>' + f'<rect id="{p}fl" width="{W}" height="{H}" fill="{DEERC}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, tw_, inner, cam=(1.0, 1.05), bg="#05070c")
    BM.life(MON, dp, t0, tw_, seed=72)
    at(t0, f"#{dp}w", opacity=0)
    K.walk(hp, t0, tw_, 120, step=0.26, run=True)
    tween(t0, f"#{p}mid", tw_ - t0, ease="none", x=-500)
    tween(t0, f"#{p}fg", tw_ - t0, ease="none", x=-1000)
    tween(t0, f"#{p}far", tw_ - t0, ease="none", x=-120)
    # „Jedes Mal, wenn du langsamer wirst, knacken hinter dir Äste.“ – er wird langsamer: hinten grünes Glimmen + Hirsch
    for tk in (wt("knacken", t0) - 0.1, wt("äste", t0) + 0.4):
        at(tk, f"#{dp}w", opacity=1)
        at(tk + 0.35, f"#{dp}w", opacity=0)
        flicker(f"#{p}fl", tk, [(0, 0.25), (0.1, 0)])
        K.look_over_shoulder(hp, tk, 0.6)
        TICKS.extend([(round(tk, 3), "wood"), (round(tk + 0.05, 3), "crack")])
    TICKS.append((t0 + 0.1, "run"))
    # Bach: eiskaltes Wasser bis zu den Knien
    t1 = wt("am", tw_) - 0.1
    beat("creek", tw_, t1)
    q = uid("BC")
    hp2, hh2 = hero(540, 1640, 0.95, "shock", back=True)
    water = (f'<path d="M-50,1420 Q540,1380 1130,1420 V1920 H-50z" fill="url(#creek)"/>'
             + "".join(f'<path class="{q}wv" d="M{60 + k * 140},{1460 + (k % 3) * 60} h70" stroke="#9fd0ff" stroke-width="5" opacity=".55"/>' for k in range(8)))
    front = (f'<g id="{q}wf"><path d="M-50,1515 Q540,1490 1130,1515 V1920 H-50z" fill="url(#creek)"/>'
             f'<ellipse cx="540" cy="1512" rx="120" ry="14" fill="none" stroke="#cfe9ff" stroke-width="5" opacity=".6"/></g>')
    inner2 = (Fo.forest_bg(q, seed=81, horizon=1100, ground=1420, path=False) + water + f'<g id="w{hp2}">{hh2}</g>' + front
              + f'<g id="{q}sp" opacity="0">' + "".join(f'<circle cx="{540 + dx}" cy="{1550 + dy}" r="{r}" fill="#cfe9ff"/>' for dx, dy, r in ((-90, -60, 10), (70, -90, 12), (-40, -130, 8), (110, -40, 9), (0, -160, 7))) + '</g>' + VIGN)
    sid2 = scene(tw_, t1, inner2, cam=(1.0, 1.05), origin="50% 70%", bg="#05070c")
    tween(tw_, f"#w{hp2}", 0.5, ease="power2.out", frm={"y": -200}, y=0)
    tween(tw_ + 0.4, f"#{q}sp", 0.6, frm={"opacity": 1, "y": 0}, opacity=0, y=-60)
    loop(tw_, t1, f".{q}wv", 0.7, {"x": -16}, {"x": 16})
    K.tremble(hp2, tw_ + 0.5, t1, 3)
    tdr = wt("drehst", tw_)
    K.turn_around(hp2, tdr, to_back=False)
    TICKS.extend([(tw_ + 0.05, "splash"), (tdr, "splash_soft")])


def b_bank():
    """Vom Wasser aus: am Ufer steht es. Es streckt den Kopf, setzt einen Fuß an – und zieht ihn zurück."""
    t0 = WIN["creek"][1]
    t1 = wt("das", t0 + 1.5) - 0.12
    beat("counter", t0, t1)
    p = uid("UF")
    dp = p + "D"
    inner = (Fo.forest_bg(p, seed=91, horizon=1050, ground=1350, path=False, gap=(260, 820))
             + f'<circle cx="560" cy="1000" r="420" fill="url(#deerg)" opacity=".35"/>'
             + deer(dp, 600, 1400, 0.62)
             + f'<path d="M-50,1430 Q540,1390 1130,1430 V1920 H-50z" fill="url(#creek)"/>'
             + "".join(f'<path class="{p}wv" d="M{40 + k * 150},{1500 + (k % 3) * 90} h90" stroke="#9fd0ff" stroke-width="6" opacity=".5"/>' for k in range(8))
             + f'<g style="filter:brightness(.8)">{K.hand_from_bottom(880, 1920, 1.2, -14, hid=p + "hn")}</g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.08), origin="55% 50%", bg="#05070c")
    BM.life(MON, dp, t0, t1, seed=92)
    loop(t0, t1, f".{p}wv", 0.7, {"x": -16}, {"x": 16})
    tk = wt("kommt", t0)
    tween(tk - 0.3, f"#{dp}lf", 0.25, ease="power2.out", rotation=-18, svgOrigin=BM._o(MON, "lf"), late=True)
    tween(tk + 0.1, f"#{dp}lf", 0.3, ease="power3.in", rotation=6, svgOrigin=BM._o(MON, "lf"), late=True)
    tween(tk + 0.1, f"#{dp}hd", 0.15, ease="power4.out", rotation=14, svgOrigin=BM._o(MON, "hd"), late=True)
    tween(tk + 0.3, f"#{dp}w", 0.4, ease="power2.out", y=-30, scale=0.95, svgOrigin="600 1400", late=True)
    TICKS.extend([(t0 + 0.1, "breath"), (tk - 0.3, "wood"), (tk + 0.1, "boom")])


def b_cliff_a():
    """Funkgerät knackt noch einmal: „Kammer zwölf ist offen.“ – K-12 THE DROWNED reist durch jedes Wasser. Du stehst im Bach."""
    t0 = WIN["counter"][1]
    t1 = END0
    beat("cliffhanger", t0, t1)
    p = uid("CF")
    inner = (f'<rect width="{W}" height="{H}" fill="#05070c"/>'
             + f'<path d="M-50,1200 Q540,1160 1130,1200 V1920 H-50z" fill="url(#creek)"/>'
             + "".join(f'<path class="{p}wv" d="M{40 + k * 150},{1260 + (k % 4) * 120} h90" stroke="#9fd0ff" stroke-width="6" opacity=".45"/>' for k in range(10))
             + f'<g id="{p}hl" opacity="0"><circle cx="300" cy="1500" r="120" fill="#4fe0d0" opacity=".25"/><circle cx="300" cy="1500" r="26" fill="#bffff6"/></g>'
             + f'<circle cx="540" cy="880" r="420" fill="url(#radg)" opacity=".4"/>'
             + f'<g transform="translate(560,1160) scale(1.7)">{R.draw(ITEM, p + "r")}</g>'
             + f'<g id="{p}lcd" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="110" y="420" width="860" height="250" rx="18" fill="#03100a" fill-opacity=".94" stroke="{RADC}" stroke-width="5"/>'
             f'<text x="540" y="480" font-size="26" letter-spacing="4" fill="{RADC}">EMPFANG · KANAL 3</text>'
             f'<clipPath id="{p}cl"><rect id="{p}cr" x="130" y="510" width="0" height="140"/></clipPath>'
             f'<text clip-path="url(#{p}cl)" x="540" y="600" font-size="64" fill="{RED}">KAMMER 12 IST OFFEN</text></g>'
             + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.1), origin="50% 55%", bg="#05070c")
    loop(t0, t1, f".{p}wv", 0.7, {"x": -16}, {"x": 16})
    loop(t0, t1, f"#{p}rds", 0.2, {"x": -5}, {"x": 5}, ease="steps(2)")
    at(t0, f"#{p}rfx", opacity=1)
    loop(t0, t1, f"#{p}rfx", 0.3, {"opacity": 0.2}, {"opacity": 1}, ease="steps(2)")
    tk = wt("kammer", t0)
    tween(tk - 0.05, f"#{p}cr", 0.9, ease="none", attr={"width": 820})
    tz = wt("offen", tk) + 0.25
    tween(tz, f"#{p}hl", 0.5, opacity=1)                         # im Wasser hinter dir: ein Taucherhelm-Licht
    loop(tz + 0.5, t1, f"#{p}hl", 0.6, {"opacity": 0.5}, {"opacity": 1})
    tween(tz, f"#{sid}c", t1 - tz, ease="power2.in", scale=1.1, transformOrigin="28% 90%", late=True)
    TICKS.extend([(t0 + 0.05, "radio"), (tk, "type"), (tz, "boom")])


# ================================================================= 11B  VERSTECKEN -> Hütte -> FAILED
def b_hide():
    t0 = DEC_END + 2.75
    tw_ = wt("zwischen", t0) - 0.1
    t1 = END0
    beat("hide", t0, tw_)
    beat("caught", tw_, t1)
    p = uid("HT")
    hp, hh = hero(560, 1720, 0.95, "fear")
    planks = "".join(f'<rect x="{x}" y="0" width="128" height="{H}" fill="{"#3d3128" if k % 2 else "#352a22"}" stroke="#1a140f" stroke-width="10"/>'
                     for k, x in enumerate(range(0, 1080, 134)))
    gaps = "".join(f'<rect class="{p}gp" x="{x - 6}" y="0" width="12" height="{H}" fill="{DEERC}" opacity="0"/>' for x in range(134, 1080, 134))
    door = (f'<rect x="300" y="520" width="480" height="1180" fill="#2b221b" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="300" y="1020" width="480" height="40" fill="#1a140f"/>'
            f'<g id="{p}bolt"><rect x="560" y="1000" width="200" height="34" rx="8" fill="#9aa0b0" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="600" y="970" width="30" height="40" rx="6" fill="#9aa0b0" stroke="{INK}" stroke-width="5"/></g>'
            f'<rect x="760" y="990" width="60" height="54" fill="#5a5e6e" stroke="{INK}" stroke-width="5"/>')
    inner = (planks + gaps + door + f'<rect width="{W}" height="{H}" fill="#000" opacity=".35"/>'
             + f'<g id="w{hp}" style="filter:brightness(.55)">{hh}</g>'
             + f'<g id="{p}eye" opacity="0"><ellipse cx="134" cy="760" rx="30" ry="46" fill="#000"/><circle cx="134" cy="760" r="9" fill="{DEERC}"/></g>'
             + f'<rect id="{p}gr" width="{W}" height="{H}" fill="{DEERC}" opacity="0" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.1), origin="50% 55%", bg="#0c0a08")
    cam = f"#{sid}c"
    tbo = wt("riegel", t0)
    tween(tbo, f"#{p}bolt", 0.3, ease="power3.out", x=-140, late=True)
    TICKS.extend([(t0 + 0.2, "door"), (tbo + 0.25, "clank")])
    tst = wt("still", tbo)
    K.hide(hp, tst - 0.4, 0.5)
    tfl = wt("flüstert", tst)
    TICKS.extend([(tfl, "radio"), (tfl + 1.2, "silence")])
    # grünes Licht zwischen den Brettern – kommt näher; dann ein Auge im Spalt
    for k in range(7):
        tween(tw_ + k * 0.12, f"#{sid} .{p}gp:nth-of-type({k + 1})", 0.6, frm={"opacity": 0}, opacity=0.8)
    tween(tw_, f".{p}gp", 1.2, ease="power1.in", opacity=0.85, late=True)
    tween(tw_, f"#{p}gr", 1.6, opacity=0.18)
    TICKS.extend([(tw_, "breath"), (tw_ + 0.6, "wood")])
    tda = wt("da", tw_ + 1.0)
    at(tda - 0.3, f"#{p}eye", opacity=1)
    tween(tda - 0.3, cam, 0.5, ease="power3.out", scale=1.6, transformOrigin="14% 40%", late=True)
    K.expr(hp, tda - 0.3, "shock")
    blackout(t1 - 0.3, t1, fade_in=0.1)
    TICKS.extend([(tda - 0.3, "boom")])


# ================================================================= Ende + Abstimmung
def b_ending():
    t0, t1 = END0, CTA0
    beat("ending", t0, t1)
    success = PATH == "run"
    col = GREEN if success else RED
    word = "SUCCESS." if success else "FAILED."
    sub = "DU HAST DIESE NACHT ÜBERLEBT." if success else "DU HAST DIESE NACHT NICHT ÜBERLEBT."
    why = (["ÜBER FLIESSENDES WASSER KOMMT ES NICHT."] if success
           else ["WARUM? DU BIST STEHEN GEBLIEBEN.", "SOLANGE DU STILLSTEHST, KOMMT ES NÄHER."])
    rows = ([("FÄHIGKEIT", "KOMMT NÄHER, WENN DU STEHST", "#fff", True), ("SCHWÄCHE", "FLIESSENDES WASSER", GREEN, True)] if success
            else [("FÄHIGKEIT", "KOMMT NÄHER, WENN DU STEHST", "#fff", True), ("SCHWÄCHE", "GEHÖRT – NICHT GENUTZT", RED, False)])
    o = [f'<rect width="{W}" height="{H}" fill="#020303"/>',
         f'<circle cx="540" cy="860" r="760" fill="url(#{"fgreen" if success else "redglow"})" opacity="{.18 if success else .25}"/>',
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="es0" x="540" y="380" font-size="58" fill="#e8ebf2" letter-spacing="4" opacity="0">SURVIVAL STATUS:</text>'
         f'<text id="es1" x="540" y="530" font-size="150" fill="{col}" opacity="0">{word}</text>'
         f'<text id="es2" x="540" y="640" font-size="44" fill="#fff" opacity="0">{sub}</text>']
    for k, ln in enumerate(why):
        o.append(f'<text id="es{3 + k}" x="540" y="{730 + k * 52}" font-size="34" font-weight="800" fill="#9aa0b0" opacity="0">{ln}</text>')
    o.append('</g>')
    y0 = 900
    o.append(f'<g id="esd" opacity="0"><rect x="60" y="{y0}" width="960" height="250" rx="12" fill="#0b0c10" fill-opacity=".95" stroke="#5a5e6e" stroke-width="4"/>'
             f'<text x="96" y="{y0 + 56}" font-family="Montserrat" font-weight="900" font-size="32" letter-spacing="2" fill="#fff">AKTE {M["kammer"]} · <tspan fill="{DEERC}">HOLLOW DEER</tspan></text>')
    for k, (lab, val, c, ok) in enumerate(rows):
        y = y0 + 128 + k * 70
        icon = (f'<path d="M100,{y - 14} l12,14 l24,-30" stroke="{GREEN}" stroke-width="8" fill="none" stroke-linecap="round"/>' if ok
                else f'<path d="M102,{y - 30} l28,28 m0,-28 l-28,28" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<g id="esr{k}" opacity="0">{icon}<text x="156" y="{y}" font-family="\'Special Elite\'" font-size="28" fill="#9aa0b0">{lab}</text>'
                 f'<text x="980" y="{y}" text-anchor="end" font-family="Montserrat" font-weight="900" font-size="28" fill="{c}">{val}</text></g>')
    o.append('</g>')
    if success:
        o.append(f'<g id="esx" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
                 f'<text x="540" y="1290" font-size="40" fill="{RED}">KAMMER 12 IST OFFEN.</text>'
                 f'<text x="540" y="1340" font-size="28" fill="#9aa0b0">THE DROWNED REIST DURCH JEDES WASSER.</text></g>')
    o.append(VIGN)
    sid = scene(t0, t1, "".join(o), cam=(1.0, 1.04), bg="#020303")
    tween(t0 + 0.1, "#es0", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(t0 + 0.45, "#es1", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.8, "svgOrigin": "540 480"}, opacity=1, scale=1)
    shake(f"#{sid}c", t0 + 0.47, 18)
    tween(t0 + 0.9, "#es2", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    for k in range(len(why)):
        tween(t0 + 1.3 + k * 0.2, f"#es{3 + k}", 0.3, frm={"opacity": 0}, opacity=1)
    tween(t0 + 1.8, "#esd", 0.25, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    for k in range(len(rows)):
        at(t0 + 2.1 + k * 0.2, f"#esr{k}", opacity=1)
        TICKS.append((round(t0 + 2.1 + k * 0.2, 3), "type"))
    if success:
        tween(t0 + 2.8, "#esx", 0.3, frm={"opacity": 0}, opacity=1)
        loop(t0 + 3.1, t1, "#esx", 0.5, {"opacity": 1}, {"opacity": 0.4}, ease="steps(1)")
    TICKS.append((t0 + 0.45, "land" if success else "boom"))


def b_vote():
    t0, t1 = CTA0, TOTAL
    beat("vote", t0, t1)
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>', Fo.fog_bands(12, 300, 1800, 6, 0.06),
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<text id="vq0" x="540" y="300" font-size="76" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">HÄTTEST DU DICH</text>'
         f'<text id="vq1" x="540" y="385" font-size="76" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0"><tspan fill="{RED}">VERSTECKT?</tspan></text></g>']
    arts = [Fo.hut(290, 900, 0.5, pid="vh"),
            f'<path d="M600,860 Q790,800 980,860 V900 Q790,860 600,900z" fill="url(#creek)"/>'
            + "".join(f'<path d="M{640 + k * 70},{878 - k * 4} h40" stroke="#9fd0ff" stroke-width="5" opacity=".6"/>' for k in range(5))]
    for k, (letter, txt) in enumerate((("A", "VERSTECKEN IN DER HÜTTE"), ("B", "WEITERLAUFEN ZUM BACH"))):
        x = 70 + k * 500
        lines = K.wrap_words(txt, 14)
        o.append(f'<g id="vc{k}" opacity="0"><rect id="vc{k}r" x="{x}" y="480" width="440" height="760" rx="24" fill="#0c0d12" stroke="#3a3f4c" stroke-width="8"/>'
                 f'<text x="{x + 220}" y="610" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="110" fill="{RED if k else "#fff"}">{letter}</text>{arts[k]}'
                 + "".join(f'<text x="{x + 220}" y="{1110 + j * 50}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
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


ORDER_RUN = [b_lab, b_reveal, b_item, b_escape, b_encounter, b_radio, b_decision, b_run, b_bank, b_cliff_a, b_ending, b_vote]
ORDER_HIDE = [b_lab, b_reveal, b_item, b_escape, b_encounter, b_radio, b_decision, b_hide, b_ending, b_vote]


# ================================================================= HUD: Kombination, 03:17, Ort, Ausdauer
def hud():
    t0, t1 = WIN["escape"][0], END0
    locs = [("LABOR · NOTAUSGANG", t0), ("WALD", WIN["forest_stop"][0])]
    locs.append(("BACH", WIN["creek"][0]) if PATH == "run" else ("HÜTTE", WIN["hide"][0]))
    spans = "".join(f'<span id="loc{k}">{n}</span>' for k, (n, _) in enumerate(locs))
    html = (f'<div id="hud" class="clip" data-start="{TM(t0)}" data-duration="{round(TM(t1) - TM(t0), 3)}" data-track-index="3">'
            f'<div class="hl"><span class="g">HOLLOW DEER</span> + <span class="o">FUNKGERÄT</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div><div class="loc">{spans}</div>'
            f'<div id="sta" class="sta">AUSDAUER ' + "".join(f'<i id="st{k}"></i>' for k in range(5)) + '</div></div>')
    loop(t0, t1, "#clkc", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")
    for k, (_, ts) in enumerate(locs):
        at(t0, f"#loc{k}", opacity=0)
        at(max(ts, t0), f"#loc{k}", opacity=1)
        if k:
            at(max(ts, t0), f"#loc{k - 1}", opacity=0)
    # Ausdauer: Lauf zehrt, Stehen gibt nichts zurück
    for k, tt in ((4, WIN["forest_stop"][0] + 0.8), (3, WIN["forest_stop"][0] + 1.4), (2, WIN["radio_warning"][1]), (1, wt("brennen", 52.0))):
        at(tt, f"#st{k}", opacity=0.15)
    tb = wt("brennen", 52.0)
    at(tb, "#st0", backgroundColor=RED)
    loop(tb, t1, "#st0", 0.4, {"opacity": 1}, {"opacity": 0.2}, ease="steps(1)")
    d0, d1 = WIN["decision"]
    tween(wt("verstecken", 57.0) - 0.15, "#hud", 0.2, opacity=0, late=True)
    tween(d1, "#hud", 0.3, opacity=1, late=True)
    return html


# ================================================================= Untertitel (Sinneinheiten, wortgenau)
CAP_COL = {}
for cls, words in (("r", "monster offen. bleiben. stillstehst. stehen. riegel grün. da. elf. zwölf"),
                   ("g", "hollow deer. schädel funkgerät. funkgerät warnungen. wasser"),
                   ("o", "kammern. kammer labor system. zufällig. notfallschrank notausgang hütte bach. wald.")):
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
.cap .g{color:#a6ff7a}.cap .o{color:#ff9a3a}.cap.rc span{color:#bfffd0}.cap em{font-style:normal;color:#4dff88}
#hud .hl .g{color:#a6ff7a}#hud .hl .o{color:#ff9a3a}
#hud .loc{position:absolute;top:278px;left:36px;height:46px;min-width:360px;font-weight:900;font-size:24px;letter-spacing:2px;color:#fff;
 background:rgba(10,10,14,.88);border:2px solid #a6ff7a;border-radius:10px}
#hud .loc span{position:absolute;left:14px;top:8px;white-space:nowrap}
#hud .sta{position:absolute;top:338px;left:36px;height:46px;padding:0 14px;display:flex;align-items:center;gap:8px;font-weight:900;font-size:22px;
 letter-spacing:2px;color:#e8ebf2;background:rgba(10,10,14,.88);border:2px solid #e8ebf2;border-radius:10px}
#hud .sta i{display:block;width:26px;height:22px;background:#5dff9a;border-radius:3px}
"""


# ================================================================= Ton-Plan
def sound_plan():
    S = []

    def add(f, t, g=0, a=0, b=None, fx=""):
        S.append((f, a, b, round(t, 3), g, fx))
    add("sfx_door.mp3", wt("notfallschrank", 29.0) + 0.3, -6, 0, 1.5)
    add("sfx_sting2.mp3", WIN["item"][0], -6)
    add("sfx_run.mp3", WIN["escape"][0], -2, 0, WIN["forest_stop"][0] - WIN["escape"][0] + 1.8, ",afade=t=out:st=%.2f:d=0.6" % (WIN["forest_stop"][0] - WIN["escape"][0] + 1.2))
    add("sfx_sting4.mp3", wt("näher", 44.0), -2)
    add("sfx_sting3.mp3", wt("kammer", 47.0) - 0.15, -8)
    add("sfx_sting3.mp3", wt("verstecken", 57.0) - 0.2, -10)
    if PATH == "run":
        r0 = WIN["run"][0]
        add("sfx_run.mp3", r0 + 0.1, -2, 0, WIN["run"][1] - r0, ",afade=t=out:st=%.2f:d=0.5" % (WIN["run"][1] - r0 - 0.5))
        add("sfx_splash.mp3", WIN["creek"][0] + 0.05, -2)
        add("sfx_sting4.mp3", wt("kommt", WIN["counter"][0]) + 0.1, -2)
        add("sfx_sting1.mp3", wt("offen", WIN["cliffhanger"][0]) + 0.25, -4)
    else:
        add("sfx_door.mp3", WIN["hide"][0] + 0.2, -4, 0, 1.4)
        add("sfx_scratch.mp3", WIN["caught"][0] + 0.4, -6, 0, 2.0, ",afade=t=out:st=1.5:d=0.5")
        add("sfx_sting4.mp3", wt("da", WIN["caught"][0] + 1.0) - 0.3, 3)
    add("sfx_sting3.mp3", END0 + 0.1, -4)
    S = [(f, a, b, TM(t), g, fx) for f, a, b, t, g, fx in S] + [(f, a, b, round(t, 3), g, fx) for f, a, b, t, g, fx in SFX_RAW]
    return S


def music_plan():
    d0, d1 = WIN["decision"]
    raw_ = [(0, SC0, 1.2, 1.3), (SC0, STOP, 1.2, 2.0), (STOP, LAB_END, 1.8, 1.6), (LAB_END, TSH, 1.4, 1.9), (TSH, BO_END, 1.6, 0.9)]
    m = [(WIN["breakout"][1], WIN["escape"][0], 0.8, 0.9),
         (WIN["escape"][0], WIN["first_encounter"][0], 1.4, 0.6), (WIN["first_encounter"][0], d0, 0.5, 0.4), (d0, d1, 0.5, 0.9),
         (d1, END0, 1.3, 1.6), (END0, TOTAL, 1.2, 1.4)]
    return [(round(a, 3), round(b, 3), la, lb) for a, b, la, lb in raw_] + [(TM(a), TM(b), la, lb) for a, b, la, lb in m if b > a]


def beds():
    return {"lab": [(0, TM(WIN["forest_stop"][0]))], "forest": [(TM(WIN["forest_stop"][0]), TM(END0))], "station": []}


def main():
    for b in (ORDER_RUN if PATH == "run" else ORDER_HIDE):
        b()
    for pid in K.EXPR:                    # Mimik-Zeiten in Filmzeit (HERO_WIN ist schon Filmzeit), dann Blinzeln roh setzen
        K.EXPR[pid] = [(TM(t) if t >= 0 else t, n) for t, n in K.EXPR[pid]]
    with raw():
        K.finish_blinks()
    mute = [WIN["ending"], WIN["vote"]]
    total = TM(TOTAL)
    with raw():
        grain = K.film_grain(HERE, total)
    with raw():
        caps_r = captions([], WORDS_R, lambda t: t, "capr_", last=BO_END + 0.05)
    extra = hud() + grain + caps_r + captions(mute)
    html = K.page(total, extra, CSS_EXTRA)
    (HERE / "index.html").write_text(html)
    json.dump(sorted([(TM(t), k) for t, k in TICKS] + TICKS_RAW), open(HERE / "assets" / "ticks.json", "w"))
    vo = [(a, b, f, fx, "vo_k01f.mp3") for a, b, f, fx in VO_R] + [(a, b, TM(f), fx, "vo_k01f.mp3") for a, b, f, fx in VO]
    beats = [dict(id=k, t=[TM(v[0]), TM(v[1])]) for k, v in WIN.items()]
    plan = dict(state=STATE, draw=DRAW, total=total, beats=sorted(beats, key=lambda b: b["t"][0]),
                vo=vo, sfx=sound_plan(), beds=beds(), music=music_plan(),
                selection=dict(seq=[KM.ORDER[i] for i in HOPS["seq"]], times=HOPS["times"], system="Schlangenlinie über alle 20 Kammern, endet auf der gespeicherten Ziehung (draws20.json)"),
                combo=D.combo(MON, ITEM), item_role="Grundfunktion: empfängt Warnungen (keine Sonder-Kombination)")
    json.dump(plan, open(HERE / "assets" / "plan.json", "w"), ensure_ascii=False, indent=1)
    print("path", PATH, "scenes", len(K.scenes), "tweens", len(K.tl), "bytes", len(html), "total", total)


if __name__ == "__main__":
    main()
    if "--mix" in sys.argv:
        import mix
        mix.run()
