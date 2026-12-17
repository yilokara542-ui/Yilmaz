"""Horror-Survival-Roulette für THE LAST NIGHT (Monster und Gegenstände).

reel(...) baut eine Kartenreihe aus der GESAMTEN Datenbank (Reihenfolge aus draw.reel: gemischt, endet auf dem
gespeicherten Ergebnis) und animiert sie:
  - sehr schneller Start, wird immer langsamer, stoppt ABRUPT auf genau einer Karte (Kurve ohne Ausrollen am Ende)
  - wechselnde Perspektiven (gekippte Reihe, Zoom), im Hintergrund eine große Nahaufnahme der Karte in der Mitte
  - Silhouetten / Figuren / Icons, Name, Klassifizierung (Monster) bzw. Kategorie (Gegenstände)
  - ein Tick-Geräusch je Karte, die über die Mitte läuft (aus der echten Bewegung berechnet)
Das Ergebnis wird hier NIE gewählt: es kommt aus draw.py (gespeichert, einmal pro Folge).
"""
import math

import kit as K
import glyphs as G
import database as D

W, H, RED, INK, GREEN = K.W, K.H, K.RED, K.INK, K.GREEN
CW, CH, SP = 300, 460, 340          # Karte, Abstand
CY = 1000                           # Mitte der Reihe
CUT = 0.9                           # Anteil der Bremskurve: < 1 = Stopp mit Restgeschwindigkeit (abrupt)
N_SEG = 48


def _p(u):
    """Weg (0..1) über Zeit (0..1): kubisch abbremsend, aber vor dem Ausrollen abgeschnitten"""
    return (1 - (1 - CUT * u) ** 3) / (1 - (1 - CUT) ** 3)


def _inv(d):
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if _p(m) < d else (lo, m)
    return (lo + hi) / 2


def _fs(txt, width, fs_max):
    return int(min(fs_max, width / (0.64 * max(4, len(txt)))))


def card_monster(p, key, x):
    m = D.MONSTERS[key]
    a = m.get("accent", RED)
    svg, drawn = G.monster_glyph(key, f"{p}g", m.get("draw"), a)
    s, dx, dy = G.fit("monster", key, 250, 270)
    cat = D.CATEGORIES["monster"][m["category"]]["name"].upper()
    bars = "".join(f'<rect x="{x - 130 + k * 22}" y="{CY + 196}" width="16" height="16" fill="{RED if k < m["danger"] else "#2a2d36"}"/>' for k in range(5))
    glow = "" if drawn else f'<ellipse cx="{x}" cy="{CY - 20}" rx="130" ry="150" fill="{a}" opacity=".16"/>'
    return (f'<g id="{p}"><rect x="{x - CW / 2}" y="{CY - CH / 2}" width="{CW}" height="{CH}" rx="16" fill="#0d0c12" stroke="#3a3f4c" stroke-width="5"/>'
            f'<rect x="{x - CW / 2}" y="{CY - CH / 2}" width="{CW}" height="44" rx="16" fill="#1a1a22"/>'
            f'<text x="{x - 128}" y="{CY - CH / 2 + 31}" font-family="Montserrat" font-weight="900" font-size="22" fill="{RED}">ID {m["id"]}</text>'
            f'<text x="{x}" y="{CY + 132}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="17" letter-spacing="2" fill="#8a90a0">{cat}</text>'
            f'{glow}<g transform="translate({x + dx:.1f},{CY - 30 + dy:.1f}) scale({s:.4f})">{svg}</g>'
            f'<text x="{x}" y="{CY + 170}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{_fs(m["name"], 280, 30)}" fill="#fff">{m["name"]}</text>'
            f'{bars}<text x="{x + 130}" y="{CY + 210}" text-anchor="end" font-family="Montserrat" font-weight="800" font-size="16" fill="#8a90a0">THREAT</text></g>')


def card_item(p, key, x):
    it = D.ITEMS[key]
    svg, drawn = G.item_glyph(key, f"{p}g", it.get("draw"))
    s, dx, dy = G.fit("item", key, 230, 230)
    cat = D.CATEGORIES["item"][it["category"]]["name"].upper() if isinstance(D.CATEGORIES["item"].get(it["category"]), dict) else it["category"].upper()
    return (f'<g id="{p}"><rect x="{x - CW / 2}" y="{CY - CH / 2}" width="{CW}" height="{CH}" rx="16" fill="#08110c" stroke="#1f5a35" stroke-width="5"/>'
            f'<rect x="{x - CW / 2}" y="{CY - CH / 2}" width="{CW}" height="44" rx="16" fill="#0e2216"/>'
            f'<text x="{x - 128}" y="{CY - CH / 2 + 31}" font-family="Montserrat" font-weight="900" font-size="20" fill="{GREEN}">{it["id"]}</text>'
            f'<text x="{x}" y="{CY + 132}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="16" letter-spacing="2" fill="#8a90a0">{cat}</text>'
            f'<circle cx="{x}" cy="{CY - 30}" r="130" fill="{GREEN}" opacity=".07"/>'
            f'<g transform="translate({x + dx:.1f},{CY - 30 + dy:.1f}) scale({s:.4f})">{svg}</g>'
            f'<text x="{x}" y="{CY + 170}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{_fs(it["name_en"], 280, 30)}" fill="#fff">{it["name_en"]}</text>'
            f'<text x="{x}" y="{CY + 206}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{_fs(it["ability_tag"], 270, 17)}" fill="{GREEN}">{it["ability_tag"]}</text></g>')


def reel(prefix, kind, seq, t0, t_stop, t1, title, sub, scene_fn=K.scene):
    """eine Szene [t0, t1]: Roulette läuft t0 .. t_stop und bleibt dann auf seq[-1] stehen. Gibt (sid, t_land) zurück."""
    col = RED if kind == "monster" else GREEN
    n = len(seq)
    card = card_monster if kind == "monster" else card_item
    cards = "".join(card(f"{prefix}c{i}", k, 540 + i * SP) for i, k in enumerate(seq))
    # große Nahaufnahme im Hintergrund: je Eintrag der Datenbank einmal, wird umgeschaltet
    keys = sorted(set(seq))
    bg = []
    for j, k in enumerate(keys):
        src = D.MONSTERS[k] if kind == "monster" else D.ITEMS[k]
        g, _ = (G.monster_glyph(k, f"{prefix}b{j}", src.get("draw"), src.get("accent", RED)) if kind == "monster"
                else G.item_glyph(k, f"{prefix}b{j}", src.get("draw")))
        s, dx, dy = G.fit(kind, k, *((1400, 1500) if kind == "monster" else (900, 900)))
        bg.append(f'<g id="{prefix}bg{j}" opacity="0"><g transform="translate({540 + dx:.0f},{960 + dy:.0f}) scale({s:.3f})">{g}</g></g>')
    frame = (f'<g id="{prefix}fr"><rect x="{540 - CW / 2 - 14}" y="{CY - CH / 2 - 14}" width="{CW + 28}" height="{CH + 28}" rx="22" fill="none" stroke="{col}" stroke-width="8"/>'
             f'<path d="M510,{CY - CH / 2 - 60} L570,{CY - CH / 2 - 60} L540,{CY - CH / 2 - 22}z" fill="{col}"/>'
             f'<path d="M510,{CY + CH / 2 + 60} L570,{CY + CH / 2 + 60} L540,{CY + CH / 2 + 22}z" fill="{col}"/></g>')
    dim = (f'<g id="{prefix}dim" opacity="0"><rect x="0" y="{CY - CH / 2 - 40}" width="{540 - CW / 2 - 16}" height="{CH + 80}" fill="#000" opacity=".8"/>'
           f'<rect x="{540 + CW / 2 + 16}" y="{CY - CH / 2 - 40}" width="{W}" height="{CH + 80}" fill="#000" opacity=".8"/></g>')
    scan = f'<rect id="{prefix}scan" x="0" y="0" width="{W}" height="10" fill="{col}" opacity=".18"/>'
    head = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text id="{prefix}t" x="540" y="250" font-size="{_fs(title, 980, 76)}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">{title}</text>'
            f'<text id="{prefix}st" x="540" y="310" font-size="30" font-weight="800" letter-spacing="4" fill="{col}">{sub}</text>'
            f'<text id="{prefix}cnt" x="540" y="{CY + CH / 2 + 120}" font-size="28" font-weight="800" letter-spacing="3" fill="#8a90a0">{len(keys)} {"SUBJECTS" if kind == "monster" else "ITEMS"} IN DATABASE</text></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#050507"/><g id="{prefix}bgz" opacity="{.22 if kind == "monster" else .12}">{"".join(bg)}</g>'
             f'<rect width="{W}" height="{H}" fill="url(#{"redglow" if kind == "monster" else "fgreen"})" opacity=".25"/>'
             f'<g id="{prefix}tilt"><g id="{prefix}strip">{cards}</g>{dim}{frame}</g>{scan}{head}' + K.VIGN)
    sid = scene_fn(t0, t1, inner, cam=(1.0, 1.04), bg="#050507")
    # Bewegung: stückweise linear entlang der Bremskurve
    dist = (n - 1) * SP
    dur = t_stop - t0
    prev = 0.0
    for k in range(1, N_SEG + 1):
        u0, u1 = (k - 1) / N_SEG, k / N_SEG
        x = -dist * _p(u1)
        K.tween(round(t0 + u0 * dur, 3), f"#{prefix}strip", round(dur / N_SEG, 4), ease="none", x=round(x, 1))
        prev = x
    # Tick je Karte über der Mitte + Nahaufnahme im Hintergrund umschalten
    idx = {k: j for j, k in enumerate(keys)}
    last_t, cur = -1, None
    for i in range(n):
        t = t0 + _inv(i / (n - 1)) * dur if i else t0
        if t - last_t >= 0.05 or i == n - 1:
            K.TICKS.append((round(t, 3), "tick"))
            last_t = t
        j = idx[seq[i]]
        if cur is not None and cur != j:
            K.at(round(t, 3), f"#{prefix}bg{cur}", opacity=0)
        K.at(round(t, 3), f"#{prefix}bg{j}", opacity=1)
        cur = j
    # Perspektiven: gekippt + nah -> Gegenrichtung -> gerade, Zoom auf die Mitte
    K.at(t0, f"#{prefix}tilt", rotation=-8, scale=1.15, svgOrigin=f"540 {CY}")
    K.tween(t0 + dur * 0.3, f"#{prefix}tilt", dur * 0.25, ease="power2.inOut", rotation=5, scale=0.92, svgOrigin=f"540 {CY}")
    K.tween(t0 + dur * 0.62, f"#{prefix}tilt", dur * 0.3, ease="power2.inOut", rotation=0, scale=1.05, svgOrigin=f"540 {CY}")
    K.tween(t0, f"#{prefix}bgz", dur, ease="none", frm={"scale": 1.25, "svgOrigin": "540 960"}, scale=1.0)
    K.loop(t0, t_stop, f"#{prefix}scan", 0.5, {"y": 0}, {"y": H - 10}, ease="none")
    K.loop(t0, t_stop, f"#{prefix}fr", 0.24, {"opacity": 1}, {"opacity": 0.45}, ease="steps(1)")
    K.tween(t0, f"#{prefix}t", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.6, "svgOrigin": "540 230"}, opacity=1, scale=1)
    K.tween(t0 + 0.15, f"#{prefix}st", 0.2, frm={"opacity": 0}, opacity=1)
    K.TICKS.extend([(t0, "whoosh"), (t0 + dur * 0.55, "rise")])
    # abrupter Stopp
    land = t_stop
    K.at(land, f"#{prefix}fr", opacity=1)
    K.tween(land, f"#{prefix}dim", 0.12, opacity=1)
    K.tween(land, f"#{prefix}c{n - 1}", 0.22, ease="back.out(3)", scale=1.12, svgOrigin=f"{540 + (n - 1) * SP} {CY}")
    K.shake(f"#{sid}c", land, 22, 8)
    K.flash(land, col, 0.55, 0.3)
    K.TICKS.extend([(land, "land"), (land + 0.02, "boom")])
    return sid, land
