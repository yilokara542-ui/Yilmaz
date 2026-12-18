"""THE LAST NIGHT · Labor v4 ([FB] 18.12.2026 „COMPLETE HORROR SURVIVAL VIDEO OVERHAUL“)

Ersetzt das Kuppel-Labor (domelab.hall) im Videoanfang:
  hook()     – farbiges Labor: Kammern mit eigenem Licht (Violett, Giftgrün, Blutrot, Türkis, Eisblau, Orange, Gelb),
               Rohre, Kabel, Kameras, Monitore, Warnlichter, Nebel, Staub, Bodenspiegelung; langsame Kamerafahrt mit
               Parallax; dann flackern die Kammern, das Warnsystem springt an, Rotlicht, „letzte Sicherheitskammer geöffnet“.
  scanner()  – großer Monitor mit allen 26 Kammer-Feeds (+005 gesperrt, + Systemfeld). Ein Scanner springt
               schnell -> langsam über die Feeds (Pfad aus reel_seed, endet IMMER auf dem gespeicherten Ergebnis aus
               draw.py), Lichtwechsel in der Farbe des Feeds, zwei Systemfehler (Glitch, Rückwärtssprünge),
               Beinahe-Treffer, Bestätigung „KAMMER 011 · VERRIEGELUNG OFFEN“, Kamera fährt in den Feed.
Jede Kammer hat eine Farbe (CHAMBER_COL) und eine eigene Bewegungsart (LIFE): langsamer Kopf, Ruck, unabhängige
Augen, Umpositionieren, Stillstand. Monster ohne eigene Zeichnung bleiben ehrlich Silhouetten (glyphs.py), aber in
der Farbe ihrer Kammer ausgeleuchtet.
"""
import math
import random

import kit as K
import cast as C
import glyphs as G
import database as D
import roulette as R
import domelab as DL
import containment as CT

W, H, RED, INK, GREEN = K.W, K.H, K.RED, K.INK, K.GREEN
at, tween, loop, flicker, shake = K.at, K.tween, K.loop, K.flicker, K.shake

PALETTE = {"violett": "#a35bff", "giftgruen": "#46ff6e", "blutrot": "#ff2a3a", "tuerkis": "#2ef0d8",
           "eisblau": "#8fd4ff", "orange": "#ff8a1e", "gelb": "#ffd23a"}
ORDER = ["violett", "giftgruen", "blutrot", "tuerkis", "orange", "eisblau", "gelb"]
LIFE_KINDS = ["kopf", "ruck", "augen", "umsetzen", "still"]
WARN = "#ff8a1e"
VIOLET = PALETTE["violett"]

DEFS = "".join(f'<radialGradient id="cg_{n}"><stop offset="0" stop-color="{c}" stop-opacity=".95"/><stop offset=".5" stop-color="{c}" stop-opacity=".35"/>'
               f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
               f'<linearGradient id="cl_{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity=".75"/>'
               f'<stop offset=".6" stop-color="{c}" stop-opacity=".22"/><stop offset="1" stop-color="{c}" stop-opacity=".5"/></linearGradient>'
               for n, c in PALETTE.items())


def chamber_col(key):
    """feste Lichtfarbe der Kammer eines Monsters (gleich in jeder Folge). THE UNDERNEATH = Violett."""
    if key == "underneath":
        return "violett"
    ids = sorted(D.MONSTERS, key=lambda k: D.MONSTERS[k]["id"])
    return ORDER[(ids.index(key) * 3) % len(ORDER)]


def life_kind(key):
    if key == "underneath":
        return "augen"
    ids = sorted(D.MONSTERS, key=lambda k: D.MONSTERS[k]["id"])
    return LIFE_KINDS[(ids.index(key) * 2 + 1) % len(LIFE_KINDS)]


def tinted(key, mp, cx, base, w, h, colname):
    """Kreatur in ihrer Kammerfarbe: echte Zeichnung (cast.py) oder Silhouette mit farbigem Randlicht + Augen"""
    col = PALETTE[colname]
    dk = DL.draw_kind(key)
    if dk == "underneath":
        s = 0.42 * w / 340
        body = f'<g transform="translate({cx},{base - 30}) scale({s:.4f})">{C.underneath(mp, slit=True, slipper=True)}</g>'
        eyes = (cx, base - 30)
    elif dk:
        s = K.monster_scale(dk, h * 0.92, w)
        kw = {"eyes": True} if C.ALIAS.get(dk, dk) == "hollow" else {}
        body = (f'<g transform="translate({cx},{base - 6}) scale({s:.4f})" style="filter:drop-shadow(0 0 3px {col}) drop-shadow(0 0 14px {col}aa)">'
                f'{C.monster(dk, mp, **kw)}</g>')
        eyes = (cx, base - h * 0.8)
    else:
        svg, _ = G.monster_glyph(key, mp, None, col)
        s, dx, dy = G.fit("monster", key, w * 0.82, h * 0.8)
        bh = G.BOX.get(f"monster:{key}", [0, 0, 0, 1000])[3] * s
        y = base - 8 - bh / 2
        body = (f'<g transform="translate({cx + dx:.1f},{y + dy:.1f}) scale({s:.4f})" '
                f'style="filter:drop-shadow(0 0 3px {col}) drop-shadow(0 0 16px {col}cc)">{svg}</g>')
        eyes = (cx, base - bh * 0.82)
    return f'<g id="{mp}w">{body}</g>', eyes


def creature_life(key, mp, cx, base, t0, t1, seed=1, eyes=None):
    """eigene Bewegungsart pro Kammer: kopf / ruck / augen / umsetzen / still"""
    kind = life_kind(key)
    rng = random.Random(seed)
    sel = f"#{mp}w"
    o = f"{cx:.0f} {base:.0f}"
    loop(t0, t1, sel, 1.6 + rng.random(), {"scaleY": 1.0, "svgOrigin": o}, {"scaleY": 1.025})      # alle atmen
    if kind == "kopf":
        loop(t0, t1, sel, 2.6, {"rotation": -5, "svgOrigin": o}, {"rotation": 5})
    elif kind == "ruck":
        t = t0 + rng.uniform(0.2, 0.8)
        while t < t1 - 0.2:
            r = rng.choice((-9, -6, 7, 10))
            at(t, sel, rotation=r, svgOrigin=o)
            at(t + 0.08, sel, rotation=0, svgOrigin=o)
            t += rng.uniform(0.7, 1.4)
    elif kind == "umsetzen":
        t, x = t0 + rng.uniform(0.3, 0.9), 0
        while t < t1 - 0.2:
            x = -x if x else rng.choice((-16, 16))
            tween(t, sel, 0.14, ease="power3.out", x=x)
            t += rng.uniform(0.9, 1.6)
    elif kind == "still":
        t = t0 + rng.uniform(1.2, 2.2)
        if t < t1 - 0.2:
            at(t, sel, rotation=14, svgOrigin=o)
            at(t + 0.06, sel, rotation=0, svgOrigin=o)


def _eyes_svg(eid, x, y, col, r=7, gap=14):
    return (f'<g id="{eid}" opacity="0"><circle cx="{x - gap}" cy="{y}" r="{r * 3}" fill="{col}" opacity=".3"/><circle cx="{x + gap}" cy="{y}" r="{r * 3}" fill="{col}" opacity=".3"/>'
            f'<circle cx="{x - gap}" cy="{y}" r="{r}" fill="#fff"/><circle cx="{x + gap}" cy="{y}" r="{r}" fill="#fff"/></g>')


# ------------------------------------------------------------------ Umgebung
def pipes(x0, x1, y, seed=1, col="#2a3140"):
    r = random.Random(seed)
    o = []
    for k in range(3):
        yy = y + k * 34
        o.append(f'<rect x="{x0}" y="{yy}" width="{x1 - x0}" height="22" fill="{col}" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{x0}" y="{yy + 4}" width="{x1 - x0}" height="4" fill="#8a96b0" opacity=".25"/>')
        for x in range(x0 + r.randint(40, 140), x1, r.randint(260, 420)):
            o.append(f'<rect x="{x}" y="{yy - 5}" width="22" height="32" fill="#3c4558" stroke="{INK}" stroke-width="3"/>')
    return "".join(o)


def cables(x0, x1, y, seed=2, n=6):
    r = random.Random(seed)
    o = []
    for _ in range(n):
        a = r.randint(x0, x1 - 200)
        b = a + r.randint(180, 420)
        sag = r.randint(60, 170)
        o.append(f'<path d="M{a},{y} Q{(a + b) / 2},{y + sag} {b},{y}" stroke="#07080b" stroke-width="{r.choice((6, 8, 11))}" fill="none"/>')
    return "".join(o)


def screen(x, y, w, h, col, sid, lines=4):
    bars = "".join(f'<rect class="{sid}b" x="{x + 14}" y="{y + 18 + k * (h - 30) / lines:.0f}" width="{(w - 28) * (0.4 + 0.15 * (k % 3)):.0f}" height="8" fill="{col}" opacity=".7"/>' for k in range(lines))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#06080c" stroke="#2a2f3c" stroke-width="5"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" opacity=".08"/>{bars}')


def tube(p, i, key, cx, base, colname, tw=250, th=430):
    """Sicherheitskammer: Glas-Röhre mit Lichtring oben, farbigem Innenlicht, Kreatur, Schild, Bodenspiegelung"""
    col = PALETTE[colname]
    mp = f"{p}m{i}"
    cr, ey = tinted(key, mp, cx, base - 18, tw * 0.9, th * 0.86, colname)
    x0, top = cx - tw / 2, base - th
    lid = (f'<rect x="{x0 - 16}" y="{top - 46}" width="{tw + 32}" height="52" rx="10" fill="#1b1f29" stroke="{INK}" stroke-width="6"/>'
           f'<rect class="{p}lt{i} {p}lt" x="{x0 + 10}" y="{top - 6}" width="{tw - 20}" height="12" rx="6" fill="{col}"/>')
    base_ = (f'<rect x="{x0 - 22}" y="{base}" width="{tw + 44}" height="62" rx="8" fill="#171a22" stroke="{INK}" stroke-width="6"/>'
             f'<rect class="{p}lt{i} {p}lt" x="{x0}" y="{base + 14}" width="{tw}" height="8" fill="{col}" opacity=".9"/>')
    m = D.MONSTERS[key]
    lab = (f'<rect x="{cx - 96}" y="{base + 28}" width="192" height="30" rx="5" fill="#07080b"/>'
           f'<text x="{cx}" y="{base + 52}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" letter-spacing="2" fill="{col}">KAMMER {m["id"]}</text>')
    glass = (f'<g id="{p}in{i}"><rect x="{x0}" y="{top}" width="{tw}" height="{th}" fill="url(#cl_{colname})"/>'
             f'<ellipse cx="{cx}" cy="{base - 10}" rx="{tw * 0.55}" ry="40" fill="url(#cg_{colname})" opacity=".9"/>{cr}</g>'
             f'<rect x="{x0}" y="{top}" width="{tw}" height="{th}" rx="18" fill="none" stroke="#dff3ff" stroke-width="6" opacity=".75"/>'
             f'<path d="M{x0 + 26},{top + 30} V{base - 40}" stroke="#fff" stroke-width="9" opacity=".35" stroke-linecap="round"/>'
             f'<path d="M{x0 + tw - 30},{top + 50} V{top + 150}" stroke="#fff" stroke-width="5" opacity=".3" stroke-linecap="round"/>')
    refl = (f'<g opacity=".22" transform="translate(0,{2 * base + 124}) scale(1,-1)"><rect x="{x0}" y="{top}" width="{tw}" height="{th}" fill="url(#cl_{colname})"/></g>'
            f'<ellipse cx="{cx}" cy="{base + 120}" rx="{tw * 0.8}" ry="60" fill="url(#cg_{colname})" opacity=".35"/>')
    return f'<g id="{p}t{i}">{refl}{glass}{lid}{base_}{lab}</g>', (mp, ey, col)


# ------------------------------------------------------------------ 1) HOOK: das farbige Labor + Alarm
def hook(t0, t1, t_alarm, t_open, keys, seed=4):
    """Kamera fährt langsam durch eine Reihe beleuchteter Kammern (zwei Etagen, Parallax), ab t_alarm Warnsystem,
    bei t_open wird eine Kammer außerhalb des Bildes geöffnet (Rotlicht, Meldung). Rückgabe sid"""
    p = K.uid("hk")
    n = len(keys)
    cols = (n + 1) // 2
    PXX = 330
    world_w = 200 + cols * PXX
    tubes, lifes = [], []
    for i, key in enumerate(keys):
        c, r = i % cols, i // cols
        cx = 260 + c * PXX + (PXX / 2 if r else 0)
        base = 1040 if r == 0 else 1640
        cn = chamber_col(key)
        tb, info = tube(p, i, key, cx, base, cn, tw=240 if r == 0 else 280, th=400 if r == 0 else 470)
        tubes.append((r, tb))
        lifes.append((key, info, cx, base))
    back = (f'<rect x="-400" y="0" width="{world_w + 800}" height="{H}" fill="#0b0d14"/>'
            + "".join(f'<rect x="{x}" y="0" width="70" height="{H}" fill="#10131c"/>' for x in range(-300, world_w + 600, 420))
            + pipes(-400, world_w + 400, 360, seed)
            + cables(-400, world_w + 400, 470, seed + 1, 12)
            + "".join(screen(x, 170, 180, 110, PALETTE[ORDER[k % 7]], f"{p}sc{k}") for k, x in enumerate(range(-200, world_w + 400, 520)))
            + "".join(K.cctv(x, 140, 0.9, flip=bool(k % 2)) for k, x in enumerate(range(100, world_w + 300, 900)))
            + f'<rect x="-400" y="1100" width="{world_w + 800}" height="44" fill="#141823" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<rect x="{x}" y="1106" width="40" height="32" fill="#d6a92a" transform="skewX(-30)"/>' for x in range(-400, world_w + 400, 80)))
    floor = (f'<rect x="-400" y="1740" width="{world_w + 800}" height="200" fill="#0a0c11"/>'
             f'<rect x="-400" y="1740" width="{world_w + 800}" height="6" fill="#2a3140"/>')
    warn = "".join(K.beacon(x, 120, 24, cls=f"{p}bc") for x in range(150, world_w, 600))
    fore = (cables(-600, world_w + 800, -40, seed + 7, 7)
            + "".join(f'<rect x="{x}" y="0" width="34" height="{H}" fill="#050609" opacity=".8"/>' for x in range(-200, world_w + 800, 1100)))
    fog = (f'<g id="{p}fog" opacity=".55">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="420" ry="70" fill="#9fb2d8" opacity=".07"/>'
                                                     for x, y in ((0, 1700), (700, 1660), (1400, 1720), (2100, 1680), (2800, 1700), (400, 1120), (1600, 1080)))
           + '</g>')
    dust = "".join(f'<circle class="{p}du" cx="{(k * 137) % world_w}" cy="{(k * 271) % 1700 + 100}" r="{1.5 + (k % 3)}" fill="#dfe8ff" opacity=".35"/>' for k in range(40))
    top_row = "".join(tb for r, tb in tubes if r == 0)
    bot_row = "".join(tb for r, tb in tubes if r == 1)
    texts = (f'<g id="{p}tx1" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text x="540" y="300" font-size="70" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">DU BIST IN EINEM</text>'
             f'<text x="540" y="384" font-size="84" fill="{RED}" stroke="#000" stroke-width="8" paint-order="stroke">LABOR GEFANGEN.</text></g>'
             f'<g id="{p}tx2" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle" data-layout-allow-overlap>'
             f'<rect x="60" y="230" width="960" height="190" rx="14" fill="#1a0a02" fill-opacity=".92" stroke="{WARN}" stroke-width="8"/>'
             f'<text x="540" y="300" font-size="44" letter-spacing="6" fill="{WARN}">⚠ WARNUNG ⚠</text>'
             f'<text id="{p}tx2b" x="540" y="380" font-size="54" fill="#fff">LETZTE SICHERHEITSKAMMER</text></g>'
             f'<g id="{p}tx3" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="230" y="440" width="620" height="96" rx="12" fill="{RED}"/>'
             f'<text x="540" y="510" font-size="66" letter-spacing="8" fill="#000">GEÖFFNET</text></g>')
    hud = (f'<g font-family="Montserrat" font-weight="800" font-size="26" letter-spacing="3" data-layout-allow-overlap>'
           f'<text x="60" y="500" fill="#8a96b0">SEKTOR 03 · 03:17</text>'
           f'<text id="{p}st" x="1020" y="500" text-anchor="end" fill="{GREEN}">EINDÄMMUNG: STABIL</text>'
           f'<text id="{p}st2" x="1020" y="500" text-anchor="end" fill="{RED}" opacity="0">EINDÄMMUNG: FEHLER</text></g>')
    red = f'<rect id="{p}red" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
    dark = f'<rect id="{p}dk" width="{W}" height="{H}" fill="#000" opacity="0"/>'
    inner = (f'<g id="{p}L0">{back}</g><g id="{p}L1">{top_row}</g><g id="{p}L2">{floor}{bot_row}{fog}</g>'
             f'<g id="{p}L3">{dust}{fore}</g>{warn}{dark}{red}' + K.VIGN + hud + texts)
    sid = K.scene(t0, t1, inner, cam=None, bg="#0b0d14")
    # Kamera: harter Start dicht an einer violetten Kammer (Augen), Rückfahrt, dann langsame Fahrt mit Parallax
    travel = world_w - 1080
    for L, f in ((0, 0.35), (1, 0.75), (2, 1.0), (3, 1.5)):
        tween(t0, f"#{p}L{L}", t1 - t0, ease="sine.inOut", frm={"x": round(-80 * f)}, x=round(-travel * 0.55 * f))
    tween(t0, f"#{sid}c", 0.9, ease="power3.out", frm={"scale": 2.4, "x": 260, "y": 520, "transformOrigin": "50% 50%"}, scale=1.0, x=0, y=0)
    for k, (key, (mp, ey, col), cx, base) in enumerate(lifes):
        creature_life(key, mp, cx, base, t0, t1, seed=seed + k)
    loop(t0, t1, f"#{p}fog", 3.0, {"x": -60}, {"x": 60})
    loop(t0, t1, f"#{sid} .{p}du", 2.2, {"y": -10}, {"y": 14})
    # Licht der Kammern pulsiert leicht, jede für sich
    for i in range(n):
        loop(t0 + (i % 5) * 0.13, t_alarm, f"#{sid} .{p}lt{i}", 0.9 + (i % 4) * 0.2, {"opacity": 1}, {"opacity": 0.6})
    tween(t0 + 0.7, f"#{p}tx1", 0.25, ease="back.out(2)", frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 340"}, opacity=1, scale=1)
    # Alarm: Kammern flackern, Warnsystem, Rot
    r = random.Random(seed)
    for i in range(n):
        tt = t_alarm + r.uniform(0, 0.5)
        flicker(f"#{sid} .{p}lt{i}", tt, [(0, 0.1), (0.05, 1), (0.1, 0.2), (0.18, 0.9), (0.3, 0.15), (0.42, 1)])
        flicker(f"#{p}in{i}", tt, [(0, 0.35), (0.06, 1), (0.14, 0.5), (0.22, 1)])
    flicker(f"#{p}dk", t_alarm, [(0, 0.6), (0.06, 0), (0.14, 0.5), (0.2, 0)])
    tween(t_alarm - 0.1, f"#{p}tx1", 0.15, opacity=0)
    at(t_alarm, f"#{p}tx2", opacity=1)
    tween(t_alarm, f"#{p}tx2", 0.22, ease="back.out(3)", frm={"scale": 1.4, "svgOrigin": "540 320"}, scale=1)
    at(t_alarm, f"#{p}st", opacity=0)
    at(t_alarm, f"#{p}st2", opacity=1)
    t = t_alarm
    while t < t1:
        at(t, f"#{p}red", opacity=0.5); at(t + 0.3, f"#{p}red", opacity=0.12)
        at(t, f"#{sid} .{p}bc", opacity=1); at(t + 0.3, f"#{sid} .{p}bc", opacity=0.3)
        t += 0.6
    # „geöffnet“: Glitch, Stempel, Kamera ruckt
    at(t_open, f"#{p}tx3", opacity=1)
    tween(t_open, f"#{p}tx3", 0.2, ease="back.out(3)", frm={"scale": 2.0, "svgOrigin": "540 488"}, scale=1)
    for k, dx in enumerate((14, -18, 10, 0)):
        at(t_open + k * 0.05, f"#{p}tx2b", x=dx)
    shake(f"#{sid}c", t_open, 22, 8)
    K.flash(t_open, "#ff2a2a", 0.45, 0.2)
    K.TICKS.extend([(t0 + 0.3, "breath"), (t0, "boom"), (t_alarm, "glitch"), (t_alarm + 0.05, "sting"), (t_open, "boom"), (t_open + 0.02, "stamp")])
    return sid


# ------------------------------------------------------------------ 2) SCANNER am großen Monitor
SCOLS, SROWS = 4, 7
CW_, CH_, GP = 214, 150, 14
SX0, SY0 = (W - (SCOLS * CW_ + (SCOLS - 1) * GP)) / 2, 470


def feed_xy(i):
    c, r = i % SCOLS, i // SCOLS
    return SX0 + c * (CW_ + GP), SY0 + r * (CH_ + GP)


def _feed(p, i, kind, key, ep):
    x, y = feed_xy(i)
    if kind == "m":
        cn = chamber_col(key)
        col = PALETTE[cn]
        mp = f"{p}f{i}"
        cr, _ = tinted(key, mp, x + CW_ / 2, y + CH_ - 6, CW_ * 0.62, CH_ * 0.92, cn)
        m = D.MONSTERS[key]
        body = (f'<rect x="{x}" y="{y}" width="{CW_}" height="{CH_}" fill="#05060a"/>'
                f'<rect x="{x}" y="{y}" width="{CW_}" height="{CH_}" fill="url(#cl_{cn})" opacity=".7"/>'
                f'<g clip-path="url(#{p}clip{i})">{cr}</g>'
                f'<text x="{x + 10}" y="{y + 26}" font-family="Montserrat" font-weight="900" font-size="20" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">{m["id"]}</text>'
                f'<circle id="{p}led{i}" cx="{x + CW_ - 16}" cy="{y + 18}" r="7" fill="{GREEN}"/>')
    elif kind == "lock":
        body = (f'<rect x="{x}" y="{y}" width="{CW_}" height="{CH_}" fill="#0d0e12"/>'
                + "".join(f'<path d="M{x + k * 30},{y + CH_} L{x + k * 30 + 40},{y}" stroke="#d6a92a" stroke-width="12" opacity=".5"/>' for k in range(-1, 8))
                + f'<text x="{x + CW_ / 2}" y="{y + 92}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="#fff" stroke="#000" stroke-width="5" paint-order="stroke">005 ✕</text>')
    else:
        body = (f'<rect x="{x}" y="{y}" width="{CW_}" height="{CH_}" fill="#081008"/>'
                f'<text x="{x + CW_ / 2}" y="{y + 60}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" fill="{GREEN}">SYSTEM</text>'
                f'<rect x="{x + 20}" y="{y + 88}" width="{CW_ - 40}" height="24" fill="none" stroke="{GREEN}" stroke-width="3"/>'
                f'<rect id="{p}pct" x="{x + 24}" y="{y + 92}" width="{CW_ - 48}" height="16" fill="{GREEN}"/>')
    lines = "".join(f'<rect x="{x}" y="{y + k}" width="{CW_}" height="2" fill="#000" opacity=".35"/>' for k in range(0, CH_, 6))
    clip = f'<clipPath id="{p}clip{i}"><rect x="{x}" y="{y}" width="{CW_}" height="{CH_}"/></clipPath>'
    return (f'<defs>{clip}</defs><g id="{p}c{i}">{body}{lines}'
            f'<rect id="{p}hl{i}" x="{x}" y="{y}" width="{CW_}" height="{CH_}" fill="#fff" opacity="0"/>'
            f'<rect x="{x}" y="{y}" width="{CW_}" height="{CH_}" fill="none" stroke="#2a2f3c" stroke-width="3"/></g>')


def scanner(t0, t_stop, t1, entry, ep, glitches=(0.35, 0.68)):
    """Monitorwand: Scan t0..t_stop, Bestätigung, Kamera fährt in den Feed bis t1. Rückgabe (sid, res_index)"""
    p = K.uid("sc")
    lay = DL.layout()
    seq, res = DL.path(entry, n=30)
    feeds = "".join(_feed(p, i, t, k, ep) for i, (t, k) in enumerate(lay))
    gw = SCOLS * CW_ + (SCOLS - 1) * GP
    gh = SROWS * CH_ + (SROWS - 1) * GP
    bezel = (f'<rect x="{SX0 - 34}" y="{SY0 - 34}" width="{gw + 68}" height="{gh + 68}" rx="18" fill="#12151d" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="{SX0 - 34}" y="{SY0 - 34}" width="{gw + 68}" height="{gh + 68}" rx="18" fill="none" stroke="#3a4152" stroke-width="3"/>')
    room = (f'<rect width="{W}" height="{H}" fill="#07080c"/>' + pipes(-40, 1120, 40, 9) + cables(-40, 1120, 130, 12, 6)
            + f'<rect x="0" y="1720" width="{W}" height="200" fill="#0b0d12"/>'
            + "".join(f'<rect x="{x}" y="1760" width="160" height="70" rx="6" fill="#151923" stroke="{INK}" stroke-width="4"/>'
                      f'<circle class="{p}kb" cx="{x + 30}" cy="1795" r="9" fill="{c}"/><circle class="{p}kb" cx="{x + 64}" cy="1795" r="9" fill="{c2}" opacity=".6"/>'
                      for x, c, c2 in ((80, RED, GREEN), (320, WARN, VIOLET), (560, GREEN, RED), (800, VIOLET, WARN))))
    x0, y0 = feed_xy(seq[0])
    ret = (f'<g id="{p}fr" transform="translate({x0},{y0})"><g id="{p}frs">'
           f'<rect x="-8" y="-8" width="{CW_ + 16}" height="{CH_ + 16}" fill="none" stroke="#fff" stroke-width="7"/>'
           f'<path d="M{CW_ / 2},-30 V18 M{CW_ / 2},{CH_ - 18} V{CH_ + 30} M-30,{CH_ / 2} H18 M{CW_ - 18},{CH_ / 2} H{CW_ + 30}" stroke="#fff" stroke-width="5"/>'
           f'<circle cx="{CW_ / 2}" cy="{CH_ / 2}" r="34" fill="none" stroke="#fff" stroke-width="4"/>'
           f'<rect id="{p}frr" opacity="0" x="-8" y="-8" width="{CW_ + 16}" height="{CH_ + 16}" fill="none" stroke="{RED}" stroke-width="9"/></g></g>')
    beam = f'<rect id="{p}beam" x="{SX0 - 20}" y="{SY0 - 10}" width="{gw + 40}" height="26" fill="#bfe8ff" opacity=".22"/>'
    head = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text x="540" y="250" font-size="58" fill="#fff" stroke="#000" stroke-width="7" paint-order="stroke">26 KAMMERN.</text>'
            f'<text x="540" y="330" font-size="44" fill="{WARN}" stroke="#000" stroke-width="6" paint-order="stroke">WELCHE IST OFFEN?</text>'
            f'<text id="{p}stat" x="540" y="{SY0 + gh + 86}" font-size="30" letter-spacing="4" fill="{GREEN}">SYSTEM-SCAN LÄUFT …</text>'
            f'<text id="{p}stat2" x="540" y="{SY0 + gh + 86}" font-size="30" letter-spacing="4" fill="{WARN}" opacity="0">SYSTEM INSTABIL …</text></g>')
    err = (f'<g id="{p}err" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle" data-layout-allow-overlap>'
           f'<rect x="170" y="860" width="740" height="150" rx="12" fill="#000" fill-opacity=".85" stroke="{WARN}" stroke-width="7"/>'
           f'<text id="{p}err0" x="540" y="958" font-size="68" fill="#2ef0ff" opacity=".6">SCAN-FEHLER</text>'
           f'<text id="{p}err1" x="540" y="958" font-size="68" fill="{RED}" opacity=".7">SCAN-FEHLER</text>'
           f'<text x="540" y="958" font-size="68" fill="{WARN}">SCAN-FEHLER</text></g>')
    noise = (f'<g id="{p}nz" opacity="0">' + "".join(f'<rect x="{SX0 - 34}" y="{SY0 + k * 37}" width="{gw + 68}" height="{8 + (k * 7) % 14}" fill="#fff" opacity="{.08 + (k % 4) * .06:.2f}"/>'
                                                     for k in range(0, 31)) + '</g>')
    rx, ry = feed_xy(res)
    lock = (f'<g id="{p}lock" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<rect x="90" y="{SY0 + gh + 40}" width="900" height="120" rx="14" fill="#120406" stroke="{RED}" stroke-width="7"/>'
            f'<text x="540" y="{SY0 + gh + 98}" font-size="48" fill="#fff">KAMMER {D.MONSTERS[entry["monster"]]["id"]}</text>'
            f'<text x="540" y="{SY0 + gh + 142}" font-size="30" letter-spacing="4" fill="{RED}">VERRIEGELUNG OFFEN</text></g>'
            f'<g id="{p}rstamp" opacity="0"><rect x="{rx + 10}" y="{ry + CH_ / 2 - 28}" width="{CW_ - 20}" height="56" fill="{RED}" transform="rotate(-8 {rx + CW_ / 2} {ry + CH_ / 2})"/>'
            f'<text x="{rx + CW_ / 2}" y="{ry + CH_ / 2 + 14}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="36" fill="#000" transform="rotate(-8 {rx + CW_ / 2} {ry + CH_ / 2})">OFFEN</text></g>')
    amb = "".join(f'<rect id="{p}amb{n}" width="{W}" height="{H}" fill="{c}" opacity="0" style="mix-blend-mode:screen"/>' for n, c in PALETTE.items())
    inner = (f'<g id="{p}cam">{room}{bezel}<g id="{p}feeds">{feeds}</g>{beam}{noise}{ret}</g>' + amb
             + f'<rect id="{p}red" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
             + K.VIGN + head + err + lock)
    sid = K.scene(t0, t1, inner, cam=None, bg="#07080c")
    tween(t0, f"#{p}cam", t_stop - t0, ease="sine.inOut", frm={"rotation": -1.6, "scale": 1.08, "svgOrigin": "540 960"}, rotation=0.6, scale=1.0)
    tween(t0, f"#{p}beam", 1.1, ease="none", frm={"y": 0}, y=gh, repeat=int((t_stop - t0) / 1.1))
    for k in range(int((t_stop - t0) / 1.1) + 1):
        K.TICKS.append((round(t0 + k * 1.1, 3), "scan"))
    at(t0, f"#{p}pct", scaleX=0.02, transformOrigin="0% 50%")
    loop(t0, t1, f"#{sid} .{p}kb", 0.4, {"opacity": 1}, {"opacity": 0.3}, ease="steps(1)")
    # Feeds leben: jede Kreatur auf ihre Art
    for i, (t, k) in enumerate(lay):
        if t == "m":
            x, y = feed_xy(i)
            creature_life(k, f"{p}f{i}", x + CW_ / 2, y + CH_, t0, t1, seed=i)
    # Sprünge: schnell -> langsam; zwei Systemfehler
    n = len(seq)
    dur = t_stop - t0
    times = [round(t0 + R._inv(j / (n - 1)) * dur, 3) if j else t0 for j in range(n)]
    gl_t = [t0 + g * dur for g in glitches]
    last, last_amb = -1, None
    for j, i in enumerate(seq):
        t = times[j]
        x, y = feed_xy(i)
        at(t, f"#{p}fr", x=round(x, 1), y=round(y, 1))
        at(t, f"#{p}hl{i}", opacity=0.4)
        tween(t + 0.03, f"#{p}hl{i}", 0.3, ease="power1.out", opacity=0)
        typ, key = lay[i]
        if typ == "m":
            cn = chamber_col(key)
            if last_amb and last_amb != cn:
                at(t, f"#{p}amb{last_amb}", opacity=0)
            at(t, f"#{p}amb{cn}", opacity=0.13 if j < n - 1 else 0.2)
            last_amb = cn
        if t - last >= 0.06 or j == n - 1:
            K.TICKS.append((t, "tick"))
            last = t
        if j % 2 == 0 and j < n - 1:
            at(t, f"#{p}pct", scaleX=round(min(0.97, (j + 1) / n), 3), transformOrigin="0% 50%")
    for g in gl_t:
        at(g, f"#{p}err", opacity=1); at(g + 0.42, f"#{p}err", opacity=0)
        at(g, f"#{p}nz", opacity=1); at(g + 0.42, f"#{p}nz", opacity=0)
        for k, d in enumerate((0, 10, -14, 8, 0)):
            at(g + k * 0.08, f"#{p}err0", x=-d); at(g + k * 0.08, f"#{p}err1", x=d)
            at(g + k * 0.08, f"#{p}feeds", x=d * 0.6)
        at(g, f"#{p}stat", opacity=0); at(g, f"#{p}stat2", opacity=1)
        at(g + 0.45, f"#{p}stat", opacity=1); at(g + 0.45, f"#{p}stat2", opacity=0)
        shake(f"#{sid}c", g, 10, 5)
        K.TICKS.extend([(g, "glitch")])
    # Bestätigung
    ts = t_stop
    at(ts, f"#{p}pct", scaleX=1, transformOrigin="0% 50%")
    tween(ts, f"#{p}frs", 0.2, ease="back.out(3)", frm={"scale": 1.4, "svgOrigin": f"{CW_ / 2} {CH_ / 2}"}, scale=1)
    at(ts, f"#{p}frr", opacity=1)
    for i, (t, k) in enumerate(lay):
        if i != res:
            tween(ts + 0.05, f"#{p}c{i}", 0.3, opacity=0.25)
    at(ts, f"#{p}led{res}", attr={"fill": RED})
    at(ts, f"#{p}stat", opacity=0); at(ts, f"#{p}stat2", opacity=0)
    at(ts + 0.08, f"#{p}rstamp", opacity=1)
    tween(ts + 0.08, f"#{p}rstamp", 0.2, ease="back.out(3)", frm={"scale": 2.0, "svgOrigin": f"{rx + CW_ / 2} {ry + CH_ / 2}"}, scale=1)
    tween(ts + 0.15, f"#{p}lock", 0.22, ease="back.out(2)", frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    at(ts, f"#{p}red", opacity=0.5)
    tween(ts + 0.05, f"#{p}red", 0.5, opacity=0.1)
    shake(f"#{sid}c", ts, 14, 6)
    K.TICKS.extend([(ts, "boom"), (ts + 0.02, "stamp"), (ts + 0.1, "beep")])
    # Kamera fährt in den Feed (Übergang in die echte Kammer)
    cx, cy = rx + CW_ / 2, ry + CH_ / 2
    tz = t1 - 0.55
    tween(tz, f"#{p}cam", 0.55, ease="power3.in", x=round(540 - cx), y=round(900 - cy), scale=4.2, svgOrigin=f"{cx:.0f} {cy:.0f}")
    tween(tz, f"#{p}lock", 0.25, opacity=0)
    return sid, res
