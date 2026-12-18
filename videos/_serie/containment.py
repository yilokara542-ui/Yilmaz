"""Signatur-Zufallssystem THE LAST NIGHT (ab Folge 2 v2): EINDÄMMUNGS-SCAN und NOTFALL-SPINDE.

Statt einer Kartenreihe, von der man nur 3–5 Karten sieht, steht die GANZE Datenbank gleichzeitig im Bild:
  - Monster: Zellenwand, 4 x 7 = 28 Felder = alle 26 Subjekte nach ID + Zelle 005 (GESPERRT, Serien-Geheimnis)
    + ein Kontrollfeld mit Ziehungsnummer und Seed (nachprüfbar).
    Erzählerisch: Das Labor sucht nach dem Ausbruch die LEERE Zelle. Der Scanner springt über alle Zellen,
    wird langsamer, streift Nachbarn – und schlägt bei genau einer Alarm: LEER. Das ist das Monster der Nacht.
  - Gegenstände: Spindwand im Notfallraum, 4 x 7 = 28 Spinde = alle 28 Gegenstände. Der Scanner entriegelt
    genau einen Spind, die Tür schwingt auf, der Gegenstand leuchtet.
Der Scan-Weg ist deterministisch aus dem gespeicherten reel_seed und endet IMMER auf dem gespeicherten
Ergebnis aus draw.py. Die Animation zeigt den Zufall nur, sie entscheidet nichts.
"""
import math
import random

import kit as K
import glyphs as G
import database as D
import roulette as R

W, H, RED, INK, GREEN = K.W, K.H, K.RED, K.INK, K.GREEN
COLS, ROWS = 4, 7
CW, CH, GAP = 238, 112, 12
X0 = (W - (COLS * CW + (COLS - 1) * GAP)) / 2
Y0 = 360


def cell_xy(i):
    c, r = i % COLS, i // COLS
    return X0 + c * (CW + GAP), Y0 + r * (CH + GAP)


def layout(kind):
    """Liste der 28 Felder: ('m', key) Monster / ('lock', '005') / ('panel', None) bzw. ('i', key)"""
    if kind == "monster":
        ms = sorted(D.MONSTERS, key=lambda k: D.MONSTERS[k]["id"])
        out = []
        for k in ms:
            if int(D.MONSTERS[k]["id"]) > 5 and not any(t == "lock" for t, _ in out):
                out.append(("lock", "005"))
            out.append(("m", k))
        if not any(t == "lock" for t, _ in out):
            out.append(("lock", "005"))
        out.append(("panel", None))
    else:
        out = [("i", k) for k in sorted(D.ITEMS, key=lambda k: D.ITEMS[k]["id"])]
    assert len(out) <= COLS * ROWS, (kind, len(out))
    return out


def scan_path(kind, entry, n=34):
    """Sprünge des Scanners: zufällig über alle wählbaren Felder (aus reel_seed), am Ende Beinahe-Treffer
    in der Nachbarschaft, letzter Sprung = gespeichertes Ergebnis."""
    lay = layout(kind)
    res_key = entry[kind]
    pick = [i for i, (t, k) in enumerate(lay) if t in ("m", "i")]
    res = next(i for i, (t, k) in enumerate(lay) if k == res_key)
    r = random.Random(entry["reel_seed"] * 3 + (0 if kind == "monster" else 1))
    seq, last = [], None
    while len(seq) < n - 4:
        i = r.choice(pick)
        if i != last and i != res:
            seq.append(i)
            last = i
    rc, rr = res % COLS, res // COLS
    near = [j for j in pick if j != res and abs(j % COLS - rc) <= 1 and abs(j // COLS - rr) <= 1]
    r.shuffle(near)
    tail = (near * 3)[:3]
    seq += tail + [res]
    return seq, res


def _cell_monster(p, i, key):
    x, y = cell_xy(i)
    m = D.MONSTERS[key]
    a = m.get("accent", RED)
    svg, _ = G.monster_glyph(key, f"{p}g{i}", m.get("draw"), a)
    s, dx, dy = G.fit("monster", key, 96, 92)
    nm = m["name"].replace("THE ", "")
    return (f'<g id="{p}c{i}"><rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="8" fill="#0e1016" stroke="#2b2f3a" stroke-width="3"/>'
            f'<rect x="{x + 120}" y="{y + 8}" width="110" height="{CH - 16}" rx="6" fill="#151a24"/>'
            f'<ellipse cx="{x + 175}" cy="{y + CH / 2}" rx="50" ry="44" fill="{a}" opacity=".13"/>'
            f'<g transform="translate({x + 175 + dx:.1f},{y + CH / 2 + dy:.1f}) scale({s:.4f})" opacity=".92">{svg}</g>'
            f'<path d="M{x + 120},{y + 8} l110,0 l-110,60z" fill="#fff" opacity=".05"/>'
            f'<text x="{x + 12}" y="{y + 34}" font-family="Montserrat" font-weight="900" font-size="26" fill="{RED}">{m["id"]}</text>'
            f'<text x="{x + 12}" y="{y + 66}" font-family="Montserrat" font-weight="900" font-size="{min(19, int(112 / (0.62 * max(4, len(nm)))))}" fill="#e8eaf0">{nm}</text>'
            + "".join(f'<rect x="{x + 12 + k * 15}" y="{y + 84}" width="11" height="11" fill="{RED if k < m["danger"] else "#2a2d36"}"/>' for k in range(5))
            + f'<circle id="{p}led{i}" cx="{x + CW - 14}" cy="{y + 14}" r="5" fill="#3fe08a"/>'
            f'<rect id="{p}hl{i}" x="{x}" y="{y}" width="{CW}" height="{CH}" rx="8" fill="{RED}" opacity="0"/></g>')


def _cell_lock(p, i):
    x, y = cell_xy(i)
    hatch = "".join(f'<path d="M{x + k * 26},{y + CH} l{40},-{CH}" stroke="#1d1f27" stroke-width="10"/>' for k in range(-2, 10))
    return (f'<g id="{p}c{i}"><clipPath id="{p}lk"><rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="8"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="8" fill="#0a0a0d" stroke="#5a1418" stroke-width="3"/>'
            f'<g clip-path="url(#{p}lk)">{hatch}</g>'
            f'<text x="{x + CW / 2}" y="{y + 50}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="{RED}">005</text>'
            f'<text x="{x + CW / 2}" y="{y + 84}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="18" letter-spacing="3" fill="#8a2a2e">GESPERRT</text></g>')


def _cell_panel(p, i, ep, seed):
    x, y = cell_xy(i)
    return (f'<g id="{p}c{i}"><rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="8" fill="#07120c" stroke="#1f5a35" stroke-width="3"/>'
            f'<text x="{x + 12}" y="{y + 30}" font-family="\'Special Elite\'" font-size="19" fill="{GREEN}">ZIEHUNG #{ep:03d}</text>'
            f'<text x="{x + 12}" y="{y + 58}" font-family="\'Special Elite\'" font-size="17" fill="#6fae86">SEED {seed}</text>'
            f'<text id="{p}pst" x="{x + 12}" y="{y + 90}" font-family="\'Special Elite\'" font-size="17" fill="#6fae86">SCAN LÄUFT …</text>'
            f'<text id="{p}pok" x="{x + 12}" y="{y + 90}" font-family="\'Special Elite\'" font-size="17" fill="{RED}" opacity="0">TREFFER</text></g>')


SILHOUETTES = False          # v4 ([FB] 18.12.): Tresorfächer zeigen die Silhouette des Gegenstands im Licht seiner Kategorie
CAT_COL = ["#a35bff", "#46ff6e", "#ff2a3a", "#2ef0d8", "#ff8a1e", "#8fd4ff", "#ffd23a"]


def _sil(key, pid, x, y):
    if not SILHOUETTES:
        return ""
    it = D.ITEMS[key]
    cats = sorted(D.CATEGORIES["item"])
    col = CAT_COL[cats.index(it["category"]) % len(CAT_COL)] if it["category"] in cats else GREEN
    svg, _ = G.item_glyph(key, pid, it.get("draw"))
    s, dx, dy = G.fit("item", key, 46, 46)
    cx, cy = x + CW - 62, y + 38
    return (f'<circle cx="{cx}" cy="{cy}" r="30" fill="{col}" opacity=".28"/>'
            f'<g transform="translate({cx + dx:.1f},{cy + dy:.1f}) scale({s:.4f})" style="filter:brightness(0) drop-shadow(0 0 3px {col}) drop-shadow(0 0 8px {col})">{svg}</g>')


def _locker(p, i, key):
    x, y = cell_xy(i)
    it = D.ITEMS[key]
    svg, _ = G.item_glyph(key, f"{p}g{i}", it.get("draw"))
    s, dx, dy = G.fit("item", key, 84, 84)
    slots = "".join(f'<rect x="{x + 30 + k * 16}" y="{y + 16}" width="10" height="4" rx="2" fill="#0a0f0c"/>' for k in range(6))
    return (f'<g id="{p}c{i}"><rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="6" fill="#050806" stroke="#1d3a27" stroke-width="3"/>'
            f'<g id="{p}in{i}" opacity="0"><ellipse cx="{x + CW / 2}" cy="{y + CH / 2}" rx="100" ry="50" fill="{GREEN}" opacity=".22"/>'
            f'<g transform="translate({x + CW / 2 + dx:.1f},{y + CH / 2 + dy:.1f}) scale({s:.4f})">{svg}</g></g>'
            f'<g id="{p}dr{i}"><rect x="{x + 4}" y="{y + 4}" width="{CW - 8}" height="{CH - 8}" rx="5" fill="#1c2620" stroke="#2d4636" stroke-width="3"/>{slots}'
            f'<text x="{x + 14}" y="{y + 58}" font-family="Montserrat" font-weight="900" font-size="20" fill="{GREEN}">{it["id"]}</text>'
            f'<text x="{x + 14}" y="{y + 88}" font-family="Montserrat" font-weight="900" font-size="{min(18, int(200 / (0.62 * max(4, len(it["name_en"])))))}" fill="#dfe6e0">{it["name_en"]}</text>'
            + _sil(key, f"{p}sg{i}", x, y)
            + f'<circle id="{p}led{i}" cx="{x + CW - 20}" cy="{y + CH / 2}" r="6" fill="{RED}"/></g>'
            f'<rect id="{p}hl{i}" x="{x}" y="{y}" width="{CW}" height="{CH}" rx="6" fill="{GREEN}" opacity="0"/></g>')


def wall(kind, entry, ep, t0, t_stop, t1, title, sub):
    """eine Szene [t0, t1]: Scan läuft t0 .. t_stop, Treffer, Kamera fährt in das Feld. Gibt (sid, cx, cy) zurück."""
    p = K.uid("cw" if kind == "monster" else "lk")
    col = RED if kind == "monster" else GREEN
    lay = layout(kind)
    path, res = scan_path(kind, entry)
    cells = []
    for i, (t, k) in enumerate(lay):
        if t == "m":
            cells.append(_cell_monster(p, i, k))
        elif t == "i":
            cells.append(_locker(p, i, k))
        elif t == "lock":
            cells.append(_cell_lock(p, i))
        else:
            cells.append(_cell_panel(p, i, ep, entry["reel_seed"]))
    fx, fy = cell_xy(path[0])
    frame = (f'<g id="{p}fr" transform="translate({fx},{fy})"><g id="{p}frs"><rect x="-10" y="-10" width="{CW + 20}" height="{CH + 20}" rx="12" fill="none" stroke="{col}" stroke-width="8"/>'
             f'<path d="M-22,-22 h40 M-22,-22 v40 M{CW + 22},-22 h-40 M{CW + 22},-22 v40 M-22,{CH + 22} h40 M-22,{CH + 22} v-40 M{CW + 22},{CH + 22} h-40 M{CW + 22},{CH + 22} v-40" stroke="#fff" stroke-width="5"/></g></g>')
    rx, ry = cell_xy(res)
    if kind == "monster":
        hit = (f'<g id="{p}hit" opacity="0"><rect x="{rx}" y="{ry}" width="{CW}" height="{CH}" rx="8" fill="#000" opacity=".82"/>'
               f'<path d="M{rx + 40},{ry + 20} l40,30 l-10,30 M{rx + 190},{ry + 14} l-30,40 l20,30 M{rx + 120},{ry + CH - 10} l10,-34" stroke="#dfe8f5" stroke-width="3" fill="none" opacity=".8"/>'
               f'<text x="{rx + CW / 2}" y="{ry + 78}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" letter-spacing="6" fill="{RED}">LEER</text></g>')
    else:
        hit = ""
    head = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text x="540" y="200" font-size="{R._fs(title, 980, 70)}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">{title}</text>'
            f'<text x="540" y="258" font-size="28" font-weight="800" letter-spacing="4" fill="{col}">{sub}</text>'
            f'<g id="{p}res" opacity="0"><rect x="250" y="{Y0 + ROWS * (CH + GAP) + 2}" width="580" height="56" rx="10" fill="#000" opacity=".85"/>'
            f'<text x="540" y="{Y0 + ROWS * (CH + GAP) + 40}" font-size="30" font-weight="900" letter-spacing="3" fill="{col}">'
            f'{"ZELLE " + D.MONSTERS[entry["monster"]]["id"] + " IST LEER" if kind == "monster" else "SPIND " + D.ITEMS[entry["item"]]["id"] + " ENTRIEGELT"}</text></g></g>')
    bgfill = "#06070b" if kind == "monster" else "#040806"
    wallbg = (f'<rect width="{W}" height="{H}" fill="{bgfill}"/>'
              f'<rect x="{X0 - 26}" y="{Y0 - 26}" width="{COLS * CW + (COLS - 1) * GAP + 52}" height="{ROWS * (CH + GAP) + 40}" rx="14" fill="#101219" stroke="#22252f" stroke-width="6"/>'
              f'<circle cx="540" cy="900" r="900" fill="url(#{"redglow" if kind == "monster" else "fgreen"})" opacity=".14"/>'
              f'<rect id="{p}sl" x="{X0 - 26}" y="{Y0 - 26}" width="{COLS * CW + (COLS - 1) * GAP + 52}" height="16" fill="{col}" opacity=".16"/>')
    inner = (f'<g id="{p}cam">{wallbg}<g id="{p}cells">{"".join(cells)}</g>{hit}{frame}</g>{head}'
             f'<rect id="{p}red" width="{W}" height="{H}" fill="{col}" opacity="0" style="mix-blend-mode:screen"/>' + K.VIGN)
    sid = K.scene(t0, t1, inner, cam=None, bg=bgfill)
    # leichte Perspektive / Lebendigkeit während des Scans
    K.tween(t0, f"#{p}cam", t_stop - t0, ease="sine.inOut", frm={"rotation": -2.2, "scale": 1.06, "svgOrigin": "540 800"}, rotation=0, scale=1.0)
    K.tween(t0, f"#{p}sl", t_stop - t0, ease="none", frm={"y": 0}, y=ROWS * (CH + GAP))
    # Sprünge (Bremskurve wie das alte Roulette: schnell -> langsam -> abrupt)
    n = len(path)
    dur = t_stop - t0
    last = -1
    for j, i in enumerate(path):
        t = round(t0 + R._inv(j / (n - 1)) * dur, 3) if j else t0
        x, y = cell_xy(i)
        K.at(t, f"#{p}fr", x=round(x, 1), y=round(y, 1))
        K.at(t, f"#{p}hl{i}", opacity=0.35)
        K.tween(t + 0.03, f"#{p}hl{i}", 0.3, ease="power1.out", opacity=0)
        if t - last >= 0.06 or j == n - 1:
            K.TICKS.append((t, "tick"))
            last = t
    # Treffer
    ts = t_stop
    K.tween(ts, f"#{p}frs", 0.18, ease="back.out(3)", frm={"scale": 1.25, "transformOrigin": "50% 50%"}, scale=1)
    for i, (t, k) in enumerate(lay):
        if i != res and t in ("m", "i"):
            K.tween(ts + 0.05, f"#{p}c{i}", 0.3, opacity=0.28)
    K.at(ts, f"#{p}red", opacity=0.35)
    K.tween(ts + 0.04, f"#{p}red", 0.4, opacity=0)
    K.tween(ts + 0.1, f"#{p}res", 0.2, ease="back.out(2)", frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    if kind == "monster":
        K.at(ts, f"#{p}led{res}", attr={"fill": RED})
        K.flicker(f"#{p}hit", ts, [(0, 1), (0.06, 0.3), (0.12, 1)])
        K.at(ts + 0.02, f"#{p}pst", opacity=0); K.at(ts + 0.02, f"#{p}pok", opacity=1)
        K.TICKS.extend([(ts, "boom"), (ts, "stamp")])
    else:
        K.at(ts, f"#{p}led{res}", attr={"fill": GREEN})
        K.at(ts, f"#{p}in{res}", opacity=1)
        K.tween(ts + 0.05, f"#{p}dr{res}", 0.35, ease="power2.out", scaleX=0.06, svgOrigin=f"{rx + 4} {ry}")
        K.TICKS.extend([(ts, "boom"), (ts + 0.05, "stamp")])
    # Kamera fährt in das Feld
    cx, cy = rx + CW / 2, ry + CH / 2
    tz = ts + 0.35
    if t1 - tz > 0.15:
        K.tween(tz, f"#{p}cam", t1 - tz, ease="power2.in", x=round(540 - cx), y=round(820 - cy), scale=2.6, svgOrigin=f"{cx:.0f} {cy:.0f}")
    return sid, cx, cy
