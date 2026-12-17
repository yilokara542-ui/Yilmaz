"""Signatur-Anfang THE LAST NIGHT ab Folge 2 v3: DAS KUPPEL-LABOR (ersetzt die Zellenwand aus containment.py).

Eine dunkle Labor-Halle mit vier Galerien übereinander, je 7 Glaskuppeln = 28 Plätze:
  alle 26 Monster der Datenbank nach ID + Kuppel 005 (GESPERRT, Serien-Geheimnis) + Ziehungs-Terminal.
Jede Kreatur steht GANZ in ihrer Kuppel und bewegt sich (gezeichnete Figuren aus cast.py mit eigener Bewegung,
alle anderen als Silhouette mit Akzent-Augen und kaltem Randlicht aus glyphs.py – ehrlich gekennzeichnet).

Bausteine (alle Zeiten in Filmsekunden):
  hall(t0, t1, ...)       eine Szene: Hook-Nahaufnahme -> Rückfahrt in die Totale -> Kamerafahrt entlang der Kuppeln
                          -> Auswahl: ein Suchlicht springt von Kuppel zu Kuppel (alle 26 im Bild, Lampenleiste mit
                          allen 26 IDs oben), bremst ab und bleibt auf der gezogenen Kuppel stehen.
  reveal(t0, t1, ...)     Nahaufnahme der gezogenen Kuppel: das Monster reagiert und sieht dich an.
  breakout(t0, t1, ...)   Licht kippt auf Rot, Sicherheitssystem meldet FEHLER, Schläge gegen das Glas, Risse,
                          die Kuppel zerspringt, Untersicht: wie groß es wirklich ist.
Der Sprungweg ist deterministisch aus dem gespeicherten reel_seed (draw.py) und endet IMMER auf dem gespeicherten
Ergebnis. Die Animation zeigt den Zufall nur, sie entscheidet nichts.
"""
import math
import random

import kit as K
import cast as C
import glyphs as G
import database as D
import roulette as R
import containment as CT

W, H, RED, INK, GREEN = K.W, K.H, K.RED, K.INK, K.GREEN
at, tween, loop = K.at, K.tween, K.loop

COLS, ROWS = 7, 4
PX, PY = 340, 600            # Abstand der Kuppeln (Welt-Pixel)
DW, DH = 268, 400            # Kuppel
WX0, WY0 = 300, 560          # linker/oberer Rand der Galerien in der Welt
WORLD_W = 2 * WX0 + COLS * PX
WORLD_H = WY0 + ROWS * PY + 520
PH = 40                      # Sockel
_EP, _SEED = 0, 0
DRAWN_IN_DOME = {"underneath"}   # in cast.py gezeichnet, aber (bewusst) ohne 'draw' in monsters.json


def slot_xy(i):
    """Mitte unten (Sockeloberkante) der Kuppel i"""
    c, r = i % COLS, i // COLS
    return WX0 + c * PX + PX / 2, WY0 + r * PY + DH + 40


def layout():
    return CT.layout("monster")            # 001-004, 005 gesperrt, 006-027, Terminal = 28 Plätze


def draw_kind(key):
    m = D.MONSTERS[key]
    if m.get("draw"):
        return m["draw"]
    return key if key in DRAWN_IN_DOME else None


def path(entry, n=30):
    """Sprünge des Suchlichts: zufällig (aus reel_seed) über alle 26 wählbaren Kuppeln, am Ende Beinahe-Treffer bei
    den Nachbarn, letzter Sprung = gespeichertes Ergebnis"""
    lay = layout()
    pick = [i for i, (t, k) in enumerate(lay) if t == "m"]
    res = next(i for i, (t, k) in enumerate(lay) if k == entry["monster"])
    r = random.Random(entry["reel_seed"] * 7 + 11)
    seq, last = [], None
    # erste Runde: jede Kuppel einmal (zeigt: jede kann es sein), dann zufällig
    first = pick[:]
    r.shuffle(first)
    for i in first:
        if i != res and len(seq) < n - 5:
            seq.append(i)
    while len(seq) < n - 5:
        i = r.choice(pick)
        if i != last and i != res:
            seq.append(i)
            last = i
    rc, rr_ = res % COLS, res // COLS
    near = [j for j in pick if j != res and abs(j % COLS - rc) <= 1 and abs(j // COLS - rr_) <= 1]
    r.shuffle(near)
    seq += (near * 4)[:4] + [res]
    return seq, res


# ------------------------------------------------------------------ Zeichnung
def _glass(cx, base, w, h, did):
    shape = K.dome_shape(cx, base, w, h)
    r = w / 2
    return (f'<g id="{did}gl"><path d="{shape}" fill="#bfe0ff" opacity=".07"/>'
            f'<path d="M{cx - r*0.72},{base - h*0.18} V{base - h + r*0.9} A{r*0.72},{r*0.72} 0 0 1 {cx - r*0.1},{base - h + r*0.28}" stroke="#fff" stroke-width="{max(5, w*0.022):.0f}" fill="none" opacity=".4" stroke-linecap="round"/>'
            f'<path d="M{cx + r*0.78},{base - h + r*0.75} A{r*0.78},{r*0.78} 0 0 0 {cx + r*0.45},{base - h + r*0.32}" stroke="#fff" stroke-width="{max(3, w*0.012):.0f}" fill="none" opacity=".3" stroke-linecap="round"/>'
            f'<path d="{shape}" fill="none" stroke="#d8ecff" stroke-width="{max(4, w*0.014):.0f}" opacity=".8"/></g>')


def creature(key, mp, cx, base, w, h, watch=False):
    """die Kreatur in einer Kuppel (Füße auf dem Boden der Kuppel). Rückgabe (svg, drawn_kind|None)"""
    m = D.MONSTERS[key]
    acc = m.get("accent", RED)
    dk = draw_kind(key)
    if dk == "underneath":
        s = 0.42 * w / 340
        return (f'<g transform="translate({cx},{base - 30}) scale({s:.4f})">{C.underneath(mp, slit=True, slipper=True)}</g>', dk)
    if dk:
        s = K.monster_scale(dk, h * 0.98, w)
        kw = {"eyes": True} if C.ALIAS.get(dk, dk) == "hollow" else {}
        return (f'<g transform="translate({cx},{base - 6}) scale({s:.4f})">{C.monster(dk, mp, **kw)}</g>', dk)
    svg, _ = G.monster_glyph(key, mp, None, acc)
    s, dx, dy = G.fit("monster", key, w * 0.8, h * 0.78)
    bh = G.BOX.get(f"monster:{key}", [0, 0, 0, 1000])[3] * s
    y = base - 8 - bh / 2
    rim = f"filter:drop-shadow(0 0 2px #b9cff5) drop-shadow(0 0 9px {acc}88)"
    return (f'<g id="{mp}w"><g transform="translate({cx + dx:.1f},{y + dy:.1f}) scale({s:.4f})" style="{rim}">{svg}</g></g>', None)


def pod(p, i, key, kind):
    """eine Kuppel auf der Galerie. ids: {p}k{i} ganze Kuppel, {p}lt{i} Suchlicht-Aufhellung, {p}dm{i} Abdunkeln, {p}m{i} Kreatur"""
    cx, base = slot_xy(i)
    w, h = DW, DH
    shape = K.dome_shape(cx, base, w, h)
    r = w / 2
    o = [f'<g id="{p}k{i}">']
    if kind == "m":
        m = D.MONSTERS[key]
        acc = m.get("accent", RED)
        cr, dk = creature(key, f"{p}m{i}", cx, base, w, h)
        o.append(f'<ellipse cx="{cx}" cy="{base - h*0.45}" rx="{w*0.75}" ry="{h*0.62}" fill="{acc}" opacity=".07"/>'
                 f'<path d="{shape}" fill="#222a3d"/>'
                 f'<path d="M{cx - r*0.22},{base - h} L{cx + r*0.22},{base - h} L{cx + r*0.95},{base} L{cx - r*0.95},{base}z" fill="#e6efff" opacity=".09"/>'
                 f'<ellipse cx="{cx}" cy="{base - 6}" rx="{r*0.8:.0f}" ry="10" fill="{acc}" opacity=".22"/>'
                 f'<g id="{p}m{i}x">{cr}</g>'
                 f'<path id="{p}lt{i}" d="{shape}" fill="#fff6d8" opacity="0" style="mix-blend-mode:screen"/>'
                 + _glass(cx, base, w, h, f"{p}g{i}")
                 + f'<path id="{p}dm{i}" d="{shape}" fill="#000" opacity="0"/>')
        lab = m["name"].replace("THE ", "")
        tag = f'{m["id"]} · {lab}'
    elif kind == "lock":
        o.append(f'<path d="{shape}" fill="#08080b"/>'
                 + "".join(f'<path d="M{cx - r + k*44},{base} l60,{-h}" stroke="#16161c" stroke-width="14" clip-path="url(#{p}lkc)"/>' for k in range(-3, 9))
                 + f'<clipPath id="{p}lkc"><path d="{shape}"/></clipPath>'
                 f'<path d="{shape}" fill="none" stroke="#5a1418" stroke-width="6"/>'
                 f'<text x="{cx}" y="{base - h*0.45}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="{RED}">005</text>'
                 f'<text x="{cx}" y="{base - h*0.45 + 44}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="24" letter-spacing="4" fill="#8a2a2e">GESPERRT</text>')
        tag = "005 · ???"
    else:
        o.append(f'<rect x="{cx - r}" y="{base - h*0.8}" width="{w}" height="{h*0.8}" rx="14" fill="#07120c" stroke="#1f5a35" stroke-width="5"/>'
                 f'<text x="{cx}" y="{base - h*0.62}" text-anchor="middle" font-family="\'Special Elite\'" font-size="30" fill="{GREEN}">ZIEHUNG</text>'
                 f'<text x="{cx}" y="{base - h*0.5}" text-anchor="middle" font-family="\'Special Elite\'" font-size="30" fill="{GREEN}">#{_EP:03d}</text>'
                 f'<text x="{cx}" y="{base - h*0.36}" text-anchor="middle" font-family="\'Special Elite\'" font-size="22" fill="#6fae86">26 KANDIDATEN</text>'
                 f'<text x="{cx}" y="{base - h*0.24}" text-anchor="middle" font-family="\'Special Elite\'" font-size="20" fill="#6fae86">SEED {_SEED}</text>')
        tag = "TERMINAL"
    o.append(f'<rect x="{cx - r - 14}" y="{base}" width="{w + 28}" height="{PH}" rx="8" fill="#1c1e27" stroke="{INK}" stroke-width="5"/>'
             f'<rect id="{p}st{i}" x="{cx - r}" y="{base + 17}" width="{w}" height="6" fill="{RED if kind != "x" else GREEN}" opacity=".85"/>'
             f'<rect x="{cx - 120}" y="{base + PH + 10}" width="240" height="40" rx="6" fill="#0a0b10" stroke="#2b2f3a" stroke-width="3"/>'
             f'<text x="{cx}" y="{base + PH + 39}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{min(24, int(230 / (0.62 * max(6, len(tag)))))}" fill="#e8eaf0">{tag}</text></g>')
    return "".join(o)


def hall_back():
    """Halle: Rückwand, Pfeiler, Galerien mit Geländer, Rohre, Hängelampen, Boden"""
    o = [f'<rect x="-400" y="-400" width="{WORLD_W + 800}" height="{WORLD_H + 800}" fill="#0a0c13"/>',
         f'<rect x="-400" y="-400" width="{WORLD_W + 800}" height="{WY0 + 60}" fill="#07080d"/>']
    for k in range(-1, COLS + 2):          # Pfeiler zwischen den Spalten
        x = WX0 + k * PX
        o.append(f'<rect x="{x - 18}" y="-400" width="36" height="{WORLD_H + 800}" fill="#11141d"/><rect x="{x - 18}" y="-400" width="8" height="{WORLD_H + 800}" fill="#1a1e2a"/>')
    for k in range(5):                    # Rohre an der Decke
        y = 120 + k * 46
        o.append(f'<rect x="-400" y="{y}" width="{WORLD_W + 800}" height="{18 + k % 2 * 10}" fill="#151925" stroke="#05060a" stroke-width="4"/>')
    for r in range(ROWS):
        _, base = slot_xy(r * COLS)
        y = base + PH + 70
        o.append(f'<rect x="-400" y="{y}" width="{WORLD_W + 800}" height="26" fill="#1a1d27" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="-400" y="{y + 26}" width="{WORLD_W + 800}" height="60" fill="#0c0e14"/>'
                 + "".join(f'<path d="M{x},{y + 26} l30,60 M{x + 30},{y + 26} l-30,60" stroke="#161922" stroke-width="5"/>' for x in range(-400, WORLD_W + 400, 60))
                 + f'<rect x="-400" y="{y - 60}" width="{WORLD_W + 800}" height="6" fill="#2a2e3a"/>'
                 + "".join(f'<rect x="{x}" y="{y - 60}" width="6" height="60" fill="#2a2e3a"/>' for x in range(-400, WORLD_W + 400, 90)))
        for c in range(COLS):             # Hängelampe über jeder Kuppel
            cx, b = slot_xy(r * COLS + c)
            ly = b - DH - 70
            o.append(f'<path d="M{cx},{ly - 80} V{ly}" stroke="#05060a" stroke-width="4"/>'
                     f'<path class="dlamp" d="M{cx - 70},{ly + 10} L{cx + 70},{ly + 10} L{cx + 130},{b} L{cx - 130},{b}z" fill="#cfe6ff" opacity=".06"/>'
                     f'<path d="M{cx - 30},{ly + 10} L{cx + 30},{ly + 10} L{cx + 20},{ly - 8} L{cx - 20},{ly - 8}z" fill="#2a2e3a" stroke="{INK}" stroke-width="3"/>'
                     f'<rect class="dbulb" x="{cx - 24}" y="{ly + 8}" width="48" height="6" fill="#e8f2ff"/>')
    y = WORLD_H - 380
    o.append(f'<rect x="-400" y="{y}" width="{WORLD_W + 800}" height="800" fill="#0d0f15"/>'
             + "".join(f'<path d="M{WORLD_W / 2 + k * 180},{y} L{WORLD_W / 2 + k * 520},{WORLD_H + 400}" stroke="#151821" stroke-width="5"/>' for k in range(-9, 10)))
    return "".join(o)


def beam(p):
    """Suchlicht: Kegel von der Decke + Rahmen um die Kuppel (Ursprung = Sockelmitte der Kuppel)"""
    r = DW / 2
    sh = K.dome_shape(0, PH + 6, DW + 40, DH + PH + 30)
    return (f'<g id="{p}sel" opacity="0"><path id="{p}cone" d="M-60,{-DH - 520} L60,{-DH - 520} L{r + 70},{PH} L{-r - 70},{PH}z" fill="#fff3c8" opacity=".22"/>'
            f'<path id="{p}ring" d="{sh}" fill="none" stroke="#fff3c8" stroke-width="12"/>'
            f'<path d="M-26,{-DH - 70} l26,32 l26,-32z" fill="#fff3c8"/></g>')


def lamp_strip(p, lay, y0=300):
    """Lampenleiste mit allen 26 Kandidaten (zwei Reihen à 13) – oben im Bild, außerhalb der Welt"""
    ms = [(i, k) for i, (t, k) in enumerate(lay) if t == "m"]
    o = [f'<g id="{p}strip" opacity="0"><rect x="30" y="{y0}" width="1020" height="196" rx="16" fill="#07080c" fill-opacity=".92" stroke="#2b2f3a" stroke-width="4"/>'
         f'<text x="54" y="{y0 + 40}" font-family="Montserrat" font-weight="900" font-size="28" letter-spacing="3" fill="#fff">WER BRICHT AUS?</text>'
         f'<text x="1026" y="{y0 + 40}" text-anchor="end" font-family="\'Special Elite\'" font-size="22" fill="#6fae86">ZIEHUNG #{_EP:03d} · 26 KANDIDATEN</text>']
    for n, (i, k) in enumerate(ms):
        c, r = n % 13, n // 13
        x, y = 50 + c * 76, y0 + 62 + r * 64
        o.append(f'<rect id="{p}lp{i}" x="{x}" y="{y}" width="66" height="52" rx="8" fill="#151820" stroke="#30343f" stroke-width="3"/>'
                 f'<text x="{x + 33}" y="{y + 36}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="24" fill="#9aa0b0">{D.MONSTERS[k]["id"]}</text>')
    o.append('</g>')
    return "".join(o)


def _cam(p, t, dur, fx, fy, s, ease="sine.inOut"):
    x, y = round(540 - s * fx, 1), round(960 - s * fy, 1)
    if dur <= 0:
        at(t, f"#{p}w", x=x, y=y, scale=s, svgOrigin="0 0")
    else:
        tween(t, f"#{p}w", dur, ease=ease, x=x, y=y, scale=s)   # Ursprung bleibt 0 0 (einmal gesetzt; erneut setzen verschiebt x/y)


def _life(p, lay, t0, t1):
    for i, (t, k) in enumerate(lay):
        if t != "m":
            continue
        dk = draw_kind(k)
        mp = f"{p}m{i}"
        if dk:
            K.monster_life(dk, mp, t0, t1, seed=i + 3)
        else:
            cx, base = slot_xy(i)
            loop(t0 + (i % 5) * 0.13, t1, f"#{mp}w", 1.6 + (i % 4) * 0.25, {"scaleY": 1.0, "rotation": -1.2, "svgOrigin": f"{cx} {base}"},
                 {"scaleY": 1.025, "rotation": 1.2})


GRID_C = (WX0 + COLS * PX / 2, WY0 + ROWS * PY / 2 + 30)


def hall(t0, t1, entry, ep, t_total, t_dolly, t_sel, t_stop, hook_slot=0):
    """Hook -> Totale -> Kamerafahrt -> Auswahl in EINER Szene (gleiche Welt, keine Wiederholung).
    t_total: Rückfahrt ist fertig, t_dolly: Kamerafahrt beginnt, t_sel: Auswahl beginnt, t_stop: Stopp."""
    global _EP, _SEED
    _EP, _SEED = ep, entry["reel_seed"]
    p = K.uid("dl")
    lay = layout()
    pods = "".join(pod(p, i, k, t) for i, (t, k) in enumerate(lay))
    seq, res = path(entry)
    world = f'<g id="{p}w">{hall_back()}{pods}{beam(p)}</g>'
    fog = "".join(f'<ellipse class="dfog" cx="{x}" cy="{y}" rx="420" ry="90" fill="#9fb4d8" opacity=".05"/>' for x, y in ((200, 1500), (800, 1250), (500, 1750), (950, 1600)))
    fg = (f'<g id="{p}fg"><rect x="-60" y="0" width="70" height="1920" fill="#030306"/><rect x="1180" y="0" width="90" height="1920" fill="#030306"/>'
          f'<path d="M0,40 Q500,120 1400,30" stroke="#030306" stroke-width="16" fill="none"/></g>')
    red = f'<rect id="{p}red" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
    inner = world + fog + fg + red + lamp_strip(p, lay) + K.VIGN
    sid = K.scene(t0, t1, inner, cam=None, bg="#0a0c13")
    _life(p, lay, t0, t1)
    loop(t0, t1, f"#{sid} .dfog", 5.0, {"x": -60}, {"x": 60})
    loop(t0, t1, f"#{sid} .dbulb", 0.37, {"opacity": 1}, {"opacity": 0.75}, ease="steps(1)")

    # 1) Hook: extreme Nahaufnahme einer Kreatur, die dich ansieht -> Rückfahrt in die Totale
    hx, hb = slot_xy(hook_slot)
    _cam(p, t0, 0, hx, hb - DH * 0.62, 3.1)
    _cam(p, t0 + 0.45, t_total - t0 - 1.05, GRID_C[0], GRID_C[1] - 120, 0.36, ease="power3.inOut")
    _cam(p, t_total - 0.6, 0.6, GRID_C[0] - 60, GRID_C[1] - 120, 0.375, ease="none")     # Totale hält, treibt leicht
    K.TICKS.extend([(t0, "boom"), (t0 + 0.55, "whoosh")])
    # 2) langsame Kamerafahrt an den Kuppeln vorbei (Galerie 3 von links nach rechts, dann Kran nach unten)
    r2 = 2 * COLS
    ax, ab = slot_xy(r2)
    bx, bb = slot_xy(r2 + 4)
    cx_, cb = slot_xy(3 * COLS + 5)
    tm = t_dolly + (t_sel - t_dolly) * 0.6
    _cam(p, t_dolly, 0.5, ax - 60, ab - DH * 0.45, 1.05, ease="power2.out")
    _cam(p, t_dolly + 0.5, tm - t_dolly - 0.5, bx, bb - DH * 0.45, 1.0, ease="none")
    _cam(p, tm, t_sel - tm - 0.1, cx_, cb - DH * 0.6, 0.9, ease="sine.inOut")
    tween(t_dolly, f"#{p}fg", t_sel - t_dolly, ease="none", frm={"x": 0}, x=-520)
    # 3) Auswahl: zurück in die Gesamtansicht, alle 26 Kuppeln + Lampenleiste
    _cam(p, t_sel - 0.1, 0.45, GRID_C[0], GRID_C[1] - 140, 0.405, ease="power3.out")
    at(t_sel - 0.1, f"#{p}fg", opacity=0)
    tween(t_sel, f"#{p}strip", 0.3, ease="power2.out", frm={"opacity": 0, "y": -30}, opacity=1, y=0)
    at(t_sel + 0.1, f"#{p}sel", opacity=1)
    n = len(seq)
    t_go = t_sel + 0.35
    dur = t_stop - t_go
    times = [round(t_go + R._inv(j / (n - 1)) * dur, 3) if j else t_go for j in range(n)]
    prev = None
    for j, (t, i) in enumerate(zip(times, seq)):
        x, base = slot_xy(i)
        at(t, f"#{p}sel", x=round(x, 1), y=round(base, 1))
        if prev is not None:
            at(t, f"#{p}lt{prev}", opacity=0)
            at(t, f"#{p}lp{prev}", attr={"fill": "#151820", "stroke": "#30343f"})
        at(t, f"#{p}lt{i}", opacity=0.32)
        at(t, f"#{p}lp{i}", attr={"fill": "#5a4a1a", "stroke": "#fff3c8"})
        K.TICKS.append((t, "beep"))
        prev = i
    # Kamera folgt dem Licht, sobald es langsam wird
    k_slow = next(j for j in range(n) if j and times[j] - times[j - 1] > 0.3)
    rx, rb = slot_xy(res)
    _cam(p, times[k_slow], t_stop - times[k_slow] + 0.2, rx, rb - DH * 0.35, 0.92, ease="sine.inOut")
    # Stopp: das Licht rastet ein, wird rot, alle anderen Kuppeln werden dunkel
    ts = t_stop
    at(ts, f"#{p}lp{res}", attr={"fill": RED, "stroke": "#fff"})
    at(ts + 0.02, f"#{p}cone", attr={"fill": "#ff3a3a"}, opacity=0.3)
    at(ts + 0.02, f"#{p}ring", attr={"stroke": RED})
    tween(ts, f"#{p}ring", 0.25, ease="back.out(3)", frm={"scale": 1.12, "transformOrigin": "50% 50%"}, scale=1)
    for i, (t, k) in enumerate(lay):
        if i != res and t == "m":
            tween(ts + 0.05, f"#{p}dm{i}", 0.35, opacity=0.62)
    at(ts, f"#{p}red", opacity=0.45)
    tween(ts + 0.05, f"#{p}red", 0.5, opacity=0.12)
    K.TICKS.extend([(ts, "boom"), (ts, "stamp")])
    if t1 - ts > 0.5:
        _cam(p, ts + 0.3, t1 - ts - 0.3, rx, rb - DH * 0.45, 1.7, ease="power2.in")
    return sid, p, res


# ------------------------------------------------------------------ Nahaufnahme + Ausbruch (THE UNDERNEATH)
def big_dome(cx, base, w, h, inner_svg, did):
    shape = K.dome_shape(cx, base, w, h)
    r = w / 2
    ck = []
    for k, (ang, ln) in enumerate(((-150, 0.55), (-110, 0.6), (-60, 0.5), (-20, 0.62), (30, 0.4), (160, 0.5), (200, 0.45))):
        a = math.radians(ang)
        x0, y0 = cx + 40, base - h * 0.42
        pts = [(x0, y0)]
        for s_ in range(1, 4):
            d = ln * w * 0.5 * s_ / 3
            pts.append((x0 + math.cos(a + 0.25 * (-1) ** s_) * d, y0 + math.sin(a + 0.25 * (-1) ** s_) * d))
        ck.append(f'<path class="{did}ck" d="M' + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + f'" stroke="#fff" stroke-width="6" fill="none" stroke-dasharray="700" stroke-dashoffset="700"/>')
    return (f'<g id="{did}"><path d="{shape}" fill="#1c2232"/>'
            f'<path d="M{cx - r*0.22},{base - h} L{cx + r*0.22},{base - h} L{cx + r*0.95},{base} L{cx - r*0.95},{base}z" fill="#e6efff" opacity=".08"/>'
            f'{inner_svg}<g id="{did}glass">{_glass(cx, base, w, h, did)}{"".join(ck)}</g>'
            f'<rect x="{cx - r - 30}" y="{base}" width="{w + 60}" height="70" rx="12" fill="#1c1e27" stroke="{INK}" stroke-width="7"/>'
            f'<rect id="{did}st" x="{cx - r}" y="{base + 30}" width="{w}" height="12" fill="{RED}"/></g>')
