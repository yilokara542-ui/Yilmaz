"""GROSSKUPPEL-HALLE (THE LAST NIGHT ab Folge 3, MASTER FEEDBACK 18.12.2026).

Eine große dunkle Laborhalle mit einer Reihe GROSSER Glaskuppeln (alle 26 Monster der Datenbank, nach ID).
Im Bild sind immer nur 2–3 Kuppeln: jede Kreatur ist groß, in ihrem eigenen Licht und bewegt sich auf ihre Art.
Dahinter eine Galerie mit kleinen fernen Kuppeln (Parallax), Rohre, Kabel, Nebel am Boden, Spiegelungen.

Bausteine (Zeiten in Filmsekunden):
  hook(t0, t1, t_flip)                  Nahaufnahme: Glas, Atemhauch, Augen; Uhr springt 03:16:59 -> 03:17:00
  hall(t0, t1, t_pan1, t_sel, t_stop, entry, ...)
                                        Totale (Lichter klacken an) -> Kamerafahrt an den Kuppeln entlang ->
                                        Auswahl: Suchscheinwerfer springt von Kuppel zu Kuppel, die Kamera reißt
                                        hinterher (Whip-Pans), wird langsamer, Fehlstopp, Stopp auf dem Ergebnis.
  hound_life(p, t0, t1, mode)           Bewegung der Asthunde: idle / sniff / gallop
Der Sprungweg kommt aus domelab.path(reel_seed) und endet IMMER auf dem gespeicherten Ergebnis (draw.py).
"""
import random

import kit as K
import cast as C
import database as D
import domelab as DL
import scanlab as SL
import containment as CT

W, H, RED, INK, GREEN = K.W, K.H, K.RED, K.INK, K.GREEN
at, tween, loop, shake = K.at, K.tween, K.loop, K.shake
TICKS = K.TICKS
_o = K._o

PX = 560                     # Abstand der Kuppeln in der Welt
DW, DH = 470, 640            # Kuppel
BASE = 1090                  # Boden in der Kuppel
X0 = 540                     # Kuppel 0 in der Bildmitte
ORDER = sorted(D.MONSTERS, key=lambda k: D.MONSTERS[k]["id"])        # 26 Monster nach ID
HP = C.PIVOT["hounds"]


def cx_of(i):
    return X0 + i * PX


def cam_x(i):
    """Welt-Verschiebung, damit Kuppel i in der Bildmitte steht"""
    return -(i * PX)


# ------------------------------------------------------------------ Asthunde
def pack_svg(p, s=1.0, cloth=False):
    """Rudel in Kuppel/Szene: Anführer {p}a vorn (mit Halsband), {p}b links hinten, {p}c rechts hinten.
    Ursprung = Boden Mitte; Breite ca. 900*s."""
    o = [f'<g transform="scale({s})">',
         f'<g transform="translate(-250,-70) scale(.78)">{C.hound(p + "b", shade=1)}</g>',
         f'<g transform="translate(300,-56) scale(-.74,.74)">{C.hound(p + "c", shade=2)}</g>',
         f'<g transform="translate(-60,0)">{C.hound(p + "a", leader=True)}</g>', '</g>']
    return "".join(o)


def hound_life(p, t0, t1, mode="idle", seed=1, step=0.34):
    """eigene Bewegung der Asthunde (serie-bibel): humpelnder Dreibein-Galopp, Köpfe tief, ruckartiges Schnüffeln"""
    rng = random.Random(seed)
    if t1 - t0 < 0.1:
        return
    if mode == "gallop":
        n = max(1, int((t1 - t0) / step) - 1)
        for leg, a, off in (("l0", 30, 0), ("l1", -26, step * 0.25), ("l2", -34, step * 0.5)):
            tween(t0 + off, f"#{p}{leg}", step, ease="sine.inOut", frm={"rotation": -a, "svgOrigin": _o(HP[leg])},
                  rotation=a, yoyo=True, repeat=n, late=True)
        tween(t0, f"#{p}bd", step / 2, ease="sine.inOut", frm={"y": 0, "rotation": 0, "svgOrigin": _o(HP["bd"])}, y=-14, rotation=-3,
              yoyo=True, repeat=n * 2 + 1, late=True)
        tween(t0, f"#{p}hd", step, ease="sine.inOut", frm={"rotation": 4, "svgOrigin": _o(HP["hd"])}, rotation=-4, yoyo=True, repeat=n, late=True)
        loop(t0, t1, f"#{p}tl", step, {"rotation": -10, "svgOrigin": _o(HP["tl"])}, {"rotation": 10})
        return
    # idle / sniff: Körper atmet, Kopf tief, Schnauze zuckt in schnellen Stößen, Schwanz steif
    loop(t0, t1, f"#{p}bd", 1.1 + rng.random() * 0.4, {"scaleY": 1, "svgOrigin": _o(HP["bd"])}, {"scaleY": 1.03})
    t = t0 + rng.uniform(0.05, 0.4)
    while t < t1 - 0.3:
        if mode == "sniff" or rng.random() < 0.6:
            for k in range(rng.choice((3, 4, 5))):          # schnelle Schnüffelstöße
                at(t + k * 0.09, f"#{p}sn", rotation=-4 if k % 2 == 0 else 2, svgOrigin=_o(HP["sn"]))
            at(t + 0.5, f"#{p}sn", rotation=0, svgOrigin=_o(HP["sn"]))
        a = rng.choice((-6, 4, 8, -3))                       # Kopf ruckt
        at(t + 0.55, f"#{p}hd", rotation=a, svgOrigin=_o(HP["hd"]))
        t += rng.uniform(0.8, 1.4)
    loop(t0 + 0.2, t1, f"#{p}tl", 0.9, {"rotation": -3, "svgOrigin": _o(HP["tl"])}, {"rotation": 3})


def heads_up(p, t, deg=-22):
    """bemerkt die Wahl: Kopf schnellt hoch, Schnauze erstarrt"""
    tween(t, f"#{p}hd", 0.12, ease="power4.out", rotation=deg, svgOrigin=_o(HP["hd"]), late=True)
    at(t, f"#{p}sn", rotation=0, svgOrigin=_o(HP["sn"]))


# ------------------------------------------------------------------ eine Kuppel
def _dome(i, key, p):
    cx = cx_of(i)
    colname = SL.chamber_col(key)
    col = SL.PALETTE[colname]
    mid = D.MONSTERS[key]["id"]
    shape = K.dome_shape(cx, BASE, DW, DH)
    o = [f'<g id="{p}d{i}">']
    # Spiegelung am Boden + Lichtsäule
    o.append(f'<rect x="{cx - 200}" y="{BASE + 80}" width="400" height="520" fill="url(#cl_{colname})" opacity=".22"/>')
    o.append(f'<ellipse cx="{cx}" cy="{BASE + 90}" rx="330" ry="40" fill="{col}" opacity=".18"/>')
    o.append(f'<path d="{shape}" fill="#07080c"/>')
    o.append(f'<g id="{p}lt{i}"><path d="{shape}" fill="url(#cl_{colname})" opacity=".55"/>'
             f'<circle cx="{cx}" cy="{BASE - 120}" r="300" fill="url(#cg_{colname})" opacity=".35"/></g>')
    mp = f"{p}m{i}"
    if key == "hounds":
        body = (f'<g id="{mp}w"><g transform="translate({cx},{BASE - 8})" style="filter:drop-shadow(0 0 3px #ffb060) drop-shadow(0 0 12px #ff8a1ecc)">{pack_svg(mp, 0.5)}</g>'
                f'<g id="{p}cl">{cloth_svg(cx + 10, BASE - DH + 150, 0.7)}</g></g>')
        eyes = None
    elif key == "static":                     # Folge 4: echte Zeichnung (cast.static_m), blaues Leuchten
        sc = DH * 0.8 / 1500
        body = (f'<g id="{mp}w"><g transform="translate({cx},{BASE - 8}) scale({sc:.4f})" '
                f'style="filter:drop-shadow(0 0 4px #8ad8ff) drop-shadow(0 0 16px #8ad8ffaa)">{C.static_m(mp)}</g></g>')
        eyes = None
    else:
        body, eyes = SL.tinted(key, mp, cx, BASE, DW * 0.86, DH * 0.84, colname)
    o.append(f'<clipPath id="{p}cp{i}"><path d="{shape}"/></clipPath><g clip-path="url(#{p}cp{i})">{body}</g>')
    # Glas: Rand, Reflexe
    o.append(f'<path d="{shape}" fill="#cfe9ff" fill-opacity=".05" stroke="#cfe9ff" stroke-opacity=".55" stroke-width="7"/>'
             f'<path d="M{cx - DW/2 + 40},{BASE - 40} V{BASE - DH + DW/2} A{DW/2 - 40},{DW/2 - 40} 0 0 1 {cx - 40},{BASE - DH + 44}" '
             f'fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M{cx + DW/2 - 60},{BASE - DH + 260} V{BASE - 120}" stroke="#fff" stroke-opacity=".14" stroke-width="18" stroke-linecap="round"/>')
    # Sockel mit Nummer und Farblicht
    o.append(f'<rect x="{cx - 270}" y="{BASE}" width="540" height="88" rx="10" fill="#1a1d26" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{cx - 270}" y="{BASE + 12}" width="540" height="10" fill="{col}" opacity=".9"/>'
             f'<rect x="{cx - 92}" y="{BASE + 32}" width="184" height="46" rx="6" fill="#07080c" stroke="#3a3f4c" stroke-width="3"/>'
             f'<text x="{cx}" y="{BASE + 68}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="#e8ebf2">{mid}</text>')
    o.append('</g>')
    return "".join(o), mp, eyes


def cloth_svg(x, y, s=1.0):
    """der Fetzen der roten Kapuzenjacke (zweite Jacke '005' aus Folge 2) an einem Haken. Ursprung = Haken."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0,-200 V-12" stroke="#5a5e6e" stroke-width="8"/><path d="M0,-14 q-22,0 -22,22 q0,20 20,20" stroke="#8a90a0" stroke-width="9" fill="none"/>'
            f'<path d="M-70,20 L70,14 L84,120 L60,150 L66,210 L30,180 L6,232 L-18,176 L-56,214 L-48,150 L-82,118z" fill="#7c1820" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-62,40 L62,36" stroke="#5a0f15" stroke-width="6" stroke-dasharray="10 8"/>'
            f'<rect x="-24" y="70" width="52" height="30" rx="3" fill="#f6f6f2" stroke="{INK}" stroke-width="4"/>'
            f'<text x="2" y="93" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="20" fill="{INK}">005</text></g>')


def _backwall(n, p):
    """Rückwand + Galerie mit fernen kleinen Kuppeln (Parallax-Ebene {p}bk) über die ganze Welt"""
    w = cx_of(n - 1) + 900
    o = [f'<g id="{p}bk">', f'<rect x="-900" y="0" width="{w + 1800}" height="{BASE + 40}" fill="#0b0d14"/>']
    r = random.Random(7)
    for k in range(int((w + 1800) / 300)):
        x = -900 + k * 300
        o.append(f'<rect x="{x}" y="0" width="292" height="{BASE}" fill="#0e1119" stroke="#151926" stroke-width="4"/>')
    # Galerie (Laufsteg) mit kleinen fernen Kuppeln
    o.append(f'<rect x="-900" y="560" width="{w + 1800}" height="22" fill="#1d2230"/>'
             + "".join(f'<path d="M{x},560 v-60" stroke="#1d2230" stroke-width="6"/>' for x in range(-900, w + 900, 60))
             + f'<path d="M-900,500 H{w + 900}" stroke="#1d2230" stroke-width="6"/>')
    for k in range(int((w + 1800) / 240)):
        x = -800 + k * 240
        col = SL.PALETTE[SL.ORDER[(k * 2) % len(SL.ORDER)]]
        o.append(f'<path d="{K.dome_shape(x, 540, 130, 180)}" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-opacity=".45" stroke-width="4"/>'
                 f'<circle cx="{x}" cy="{470 + r.randint(-20, 20)}" r="5" fill="{col}" opacity=".9"/>')
    o.append(SL.pipes(-900, w + 900, 120, seed=3) + SL.cables(-900, w + 900, 220, seed=4, n=8))
    o.append('</g>')
    return "".join(o)


def _floor(n):
    w = cx_of(n - 1) + 900
    o = [f'<rect x="-900" y="{BASE + 80}" width="{w + 1800}" height="{H - BASE}" fill="#07080d"/>']
    for k in range(10):                       # Fluchtlinien im Boden
        y = BASE + 100 + k * k * 9
        o.append(f'<path d="M-900,{y} H{w + 900}" stroke="#141826" stroke-width="{2 + k // 3}"/>')
    return "".join(o)


def _fog(p, n):
    w = cx_of(n - 1) + 900
    r = random.Random(5)
    return (f'<g id="{p}fog">' + "".join(
        f'<ellipse cx="{r.randint(-800, w + 800)}" cy="{BASE + r.randint(60, 300)}" rx="{r.randint(300, 600)}" ry="{r.randint(40, 90)}" fill="#9fb3d8" opacity=".06"/>'
        for _ in range(int(w / 140))) + '</g>')


def _hook_eyes(cx, cy, col="#ffd23a"):
    return (f'<g id="hkey"><circle cx="{cx - 70}" cy="{cy}" r="70" fill="{col}" opacity=".18"/><circle cx="{cx + 70}" cy="{cy}" r="70" fill="{col}" opacity=".18"/>'
            f'<ellipse cx="{cx - 70}" cy="{cy}" rx="22" ry="30" fill="{col}"/><ellipse cx="{cx + 70}" cy="{cy}" rx="22" ry="30" fill="{col}"/>'
            f'<ellipse cx="{cx - 70}" cy="{cy}" rx="5" ry="22" fill="#000"/><ellipse cx="{cx + 70}" cy="{cy}" rx="5" ry="22" fill="#000"/></g>')


def hook(t0, t1, t_flip):
    """extreme Nahaufnahme durch das Glas einer Kuppel: Atem beschlägt das Glas, zwei Augen im Dunkeln (UNBEKANNT,
    verrät das gezogene Monster nicht). Darüber die Uhr: 03:16:59 -> 03:17:00 (Klick, roter Blitz)."""
    o = [f'<rect width="{W}" height="{H}" fill="#020306"/>',
         f'<circle cx="540" cy="900" r="620" fill="url(#cg_giftgruen)" opacity=".10"/>',
         _hook_eyes(540, 900),
         f'<ellipse id="hkbr" cx="540" cy="1010" rx="210" ry="90" fill="#dfe8f2" opacity="0" style="filter:blur(18px)"/>',
         f'<path d="M-40,1900 Q120,600 900,-40" fill="none" stroke="#cfe9ff" stroke-opacity=".22" stroke-width="40"/>'
         f'<path d="M80,1920 Q260,760 1080,120" fill="none" stroke="#cfe9ff" stroke-opacity=".10" stroke-width="16"/>',
         f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         f'<rect x="250" y="330" width="580" height="170" rx="18" fill="#07080c" stroke="#262a36" stroke-width="6"/>'
         f'<text id="hkc0" x="540" y="450" font-size="120" fill="#8a90a0">03:16:59</text>'
         f'<text id="hkc1" x="540" y="450" font-size="120" fill="{RED}" opacity="0">03:17:00</text></g>', K.VIGN]
    sid = K.scene(t0, t1, "".join(o), cam=(1.12, 1.0), origin="50% 47%", bg="#020306", ease="power2.out")
    tween(t0 + 0.05, "#hkbr", 0.5, ease="sine.out", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "540 1060"}, opacity=0.16, scale=1)
    tween(t0 + 0.6, "#hkbr", 0.5, ease="sine.in", opacity=0.05)
    at(t0, "#hkey", scaleY=1, svgOrigin="540 900")
    at(t0 + 0.32, "#hkey", scaleY=0.1, svgOrigin="540 900")
    at(t0 + 0.42, "#hkey", scaleY=1, svgOrigin="540 900")
    at(t_flip, "#hkc0", opacity=0)
    at(t_flip, "#hkc1", opacity=1)
    tween(t_flip, "#hkc1", 0.25, ease="back.out(3)", frm={"scale": 1.25, "svgOrigin": "540 410"}, scale=1)
    shake(f"#{sid}c", t_flip, 10, 5)
    TICKS.extend([(t0 + 0.02, "breath"), (t_flip, "beep"), (t_flip + 0.02, "boom")])
    return sid


def hall(t0, t1, t_pan0, t_pan1, t_sel, t_stop, entry, n_pan=9, name_t=None, mon=None):
    """die ganze Hallen-Szene: Lichter an -> Fahrt -> Auswahl -> Stopp. Gibt dict mit ids und Zeiten zurück."""
    p = K.uid("GH")
    n = len(ORDER)
    res_i = ORDER.index(entry["monster"])
    # Sprungweg (domelab.path: Indizes im 28er-Layout) -> Index in ORDER
    lay = CT.layout("monster")
    seq_l, _ = DL.path(entry, n=26)
    seq = [ORDER.index(lay[j][1]) for j in seq_l]
    assert seq[-1] == res_i
    world = [_floor(n), _fog(p, n)]
    mps = []
    for i, key in enumerate(ORDER):
        d, mp, eyes = _dome(i, key, p)
        world.append(d)
        mps.append((key, mp, eyes))
    spots = []
    for i in range(n):
        cx = cx_of(i)
        spots.append(f'<g id="{p}sp{i}" opacity="0"><path d="M{cx - 70},0 L{cx + 70},0 L{cx + 330},{BASE + 90} L{cx - 330},{BASE + 90}z" fill="#fff" opacity=".13"/>'
                     f'<ellipse cx="{cx}" cy="{BASE + 90}" rx="330" ry="44" fill="#fff" opacity=".22"/>'
                     f'<rect x="{cx - DW/2 - 14}" y="{BASE - DH - 14}" width="{DW + 28}" height="{DH + 104}" rx="{DW/2}" fill="none" stroke="#fff" stroke-width="8" opacity=".85"/></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#07080d"/>'
             f'<g id="{p}bkw">{_backwall(n, p)}</g>'
             f'<g id="{p}w">{"".join(world)}'
             f'<rect id="{p}dim" x="-900" y="0" width="{cx_of(n - 1) + 1800}" height="{H}" fill="#000" opacity="0"/>'
             f'{"".join(spots)}</g>'
             f'<rect id="{p}red" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
             f'<g id="{p}rail"><rect x="0" y="1650" width="{W}" height="16" fill="#1d2230" opacity=".9"/>'
             + "".join(f'<rect x="{x}" y="1660" width="12" height="260" fill="#1d2230" opacity=".9"/>' for x in range(0, W + 1, 180))
             + '</g>' + K.VIGN)
    sid = K.scene(t0, t1, inner, cam=None, bg="#07080d")
    cam = f"#{sid}c"
    # Lichter klacken nacheinander an (Totale -> Rückfahrt)
    tween(t0, cam, 1.0, ease="power3.out", frm={"scale": 1.7, "transformOrigin": "50% 55%"}, scale=1.0)
    for i in range(0, 4):
        at(t0, f"#{p}lt{i}", opacity=0)
        at(t0 + 0.12 + i * 0.16, f"#{p}lt{i}", opacity=1)
        TICKS.append((t0 + 0.12 + i * 0.16, "boom" if i == 0 else "click"))
    # Leben in jeder Kuppel (nur dort, wo die Kamera vorbeikommt, voll; sonst ruhiger)
    for i, (key, mp, eyes) in enumerate(mps):
        if key == "hounds":
            for s_ in "abc":
                hound_life(mp + s_, t0, t1, "sniff" if s_ == "a" else "idle", seed=i * 3 + ord(s_))
            loop(t0, t1, f"#{p}cl", 2.2, {"rotation": -4, "svgOrigin": f"{cx_of(i) + 10} {BASE - DH - 50}"}, {"rotation": 4})
        else:
            SL.creature_life(key, mp, cx_of(i), BASE, t0, t1, seed=i + 1, eyes=eyes)
    # Kamerafahrt: Welt nach links, Rückwand langsamer (Parallax), Geländer schneller
    tween(t_pan0, f"#{p}w", t_pan1 - t_pan0, ease="sine.inOut", frm={"x": 0}, x=cam_x(n_pan))
    tween(t_pan0, f"#{p}bkw", t_pan1 - t_pan0, ease="sine.inOut", frm={"x": 0}, x=cam_x(n_pan) * 0.55)
    tween(t_pan0, f"#{p}rail", t_pan1 - t_pan0, ease="sine.inOut", frm={"x": 0}, x=-170 * 1.0, late=True)
    tween(t_pan0, f"#{p}fog", t_pan1 - t_pan0, ease="none", frm={"x": 0}, x=300)
    # Auswahl: Halle wird dunkel, Suchscheinwerfer springt, Kamera reißt hinterher
    tween(t_sel - 0.3, f"#{p}dim", 0.3, opacity=0.5)
    span = t_stop - t_sel - 0.7                    # 0,7 s Fehlstopp vor dem letzten Sprung
    m = len(seq)
    raw = [0.07 * (1.105 ** k) for k in range(m - 1)]
    sc = span / sum(raw)
    times, t = [], t_sel
    for k in range(m):
        times.append(round(t, 3))
        if k < m - 1:
            t += raw[k] * sc + (0.7 if k == m - 2 else 0)
    times[-1] = t_stop
    cur_x = cam_x(n_pan)
    prev = None
    lab = []
    for k, (i, tk) in enumerate(zip(seq, times)):
        d = (times[k + 1] - tk) if k + 1 < m else 0.5
        tx = cam_x(i)
        wd = min(0.18, max(0.06, d * 0.6))
        tween(tk, f"#{p}w", wd, ease="power3.out", x=tx, late=True)
        tween(tk, f"#{p}bkw", wd, ease="power3.out", x=tx * 0.55, late=True)
        if abs(tx - cur_x) > 1200 and wd < 0.15:
            K.flash(tk, "#cfe9ff", 0.12, 0.12, z=3)          # Reißschwenk: kurzer Wisch
        cur_x = tx
        if prev is not None:
            at(tk, f"#{p}sp{prev}", opacity=0)
        at(tk, f"#{p}sp{i}", opacity=1)
        TICKS.append((tk, "tick"))
        prev = i
        if k == m - 2:                                        # Fehlstopp: Licht zittert, springt dann weiter
            K.flicker(f"#{p}sp{i}", tk + 0.3, [(0, 0.3), (0.08, 1), (0.16, 0.2), (0.26, 1), (0.36, 0.4)])
            TICKS.append((tk + 0.35, "soft"))
    # Stopp: Licht wird rot, Schlag, dann bleibt es weiß, Halle hellt die Kuppel auf
    at(t_stop + 0.05, f"#{p}sp{res_i} rect", attr={"stroke": RED})
    tween(t_stop, f"#{p}red", 0.4, ease="power2.out", frm={"opacity": 0.5}, opacity=0)
    shake(cam, t_stop, 14, 6)
    K.flash(t_stop, "#fff", 0.6, 0.25)
    TICKS.extend([(t_stop, "land"), (t_stop + 0.02, "boom")])
    return dict(sid=sid, p=p, res_i=res_i, seq=seq, times=times, mp=mps[res_i][1])
