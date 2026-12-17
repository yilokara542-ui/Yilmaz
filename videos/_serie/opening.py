"""Signatur-Anfang THE LAST NIGHT (ab Folge 2 v2): Alarm im Laborgang -> etwas Unbekanntes am Ende des Gangs ->
Zellentür: eine Hand schlägt von innen gegen das Glas -> "DU HAST KEINE CHANCE." -> Glas zerspringt.

Das Monster bleibt UNBEKANNT (die Ziehung kommt erst danach): nur Silhouette, Augenpunkte, Hand, Bewegung.
Jede Bewegung hat einen Zweck: der Gang zieht hinein, das Wesen zeigt Präsenz, die Hand ist die Drohung.

hook(t0, t1, tw) – tw: Wort -> Filmzeit der Serien-Hook-Sätze ("Ein", "ausgebrochen.", "Du", "Chance.")
"""
import kit as K

W, H, RED, INK = K.W, K.H, K.RED, K.INK
tween, at, loop, scene, flash, shake, TICKS = K.tween, K.at, K.loop, K.scene, K.flash, K.shake, K.TICKS

VP = (540, 700)                     # Fluchtpunkt
FAR = (392, 548, 688, 868)          # Gangende (x0, y0, x1, y1)
NEAR = (-140, -160, 1220, 2080)


def _lerp(a, b, u):
    return a + (b - a) * u


def _depth(u):
    """Tiefe u (0 nah .. 1 fern) -> Rahmen (x0, y0, x1, y1); perspektivisch gestaucht"""
    f = 1 - 1 / (1 + 4 * u) if u < 1 else 1
    f = f / (1 - 1 / 5)
    return tuple(_lerp(NEAR[i], FAR[i], f) for i in range(4))


def _corridor(p):
    x0, y0, x1, y1 = FAR
    n0, m0, n1, m1 = NEAR
    o = [f'<rect width="{W}" height="{H}" fill="#07070b"/>',
         # Decke, Wände, Boden
         f'<path d="M{n0},{m0} L{n1},{m0} L{x1},{y0} L{x0},{y0}z" fill="#101118"/>',
         f'<path d="M{n0},{m0} L{x0},{y0} L{x0},{y1} L{n0},{m1}z" fill="#16171f"/>',
         f'<path d="M{n1},{m0} L{x1},{y0} L{x1},{y1} L{n1},{m1}z" fill="#14151c"/>',
         f'<path d="M{n0},{m1} L{x0},{y1} L{x1},{y1} L{n1},{m1}z" fill="#1b1a20"/>',
         f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#3a1a1e"/>'
         f'<ellipse cx="540" cy="{y1 - 40}" rx="170" ry="120" fill="#c0301f" opacity=".35"/>'
         f'<rect x="{x0}" y="{y1 - 6}" width="{x1 - x0}" height="6" fill="#5a2a2c"/>']
    # Bodenfugen zum Fluchtpunkt + Querfugen
    for k in range(-4, 5):
        bx = 540 + k * 300
        o.append(f'<path d="M{_lerp(x0, x1, (k + 4) / 8):.0f},{y1} L{bx},{m1}" stroke="#25242b" stroke-width="3"/>')
    for u in (0.08, 0.2, 0.36, 0.56, 0.78):
        a, b, c, d = _depth(u)
        o.append(f'<path d="M{a:.0f},{d:.0f} L{c:.0f},{d:.0f}" stroke="#25242b" stroke-width="{max(1.5, 6 * (1 - u)):.1f}"/>')
    # Deckenlampen (flackern einzeln) + Zellentüren mit roten Nummern
    for j, u in enumerate((0.12, 0.3, 0.5, 0.72)):
        a, b, c, d = _depth(u)
        a2, b2, c2, d2 = _depth(u + 0.07)
        w = (c - a) * 0.18
        o.append(f'<path id="{p}l{j}" d="M{540 - w:.0f},{b:.0f} L{540 + w:.0f},{b:.0f} L{540 + w * 0.8:.0f},{b2:.0f} L{540 - w * 0.8:.0f},{b2:.0f}z" fill="#cfd6e6" opacity=".55"/>')
        for side in (0, 1):
            xa = a if side == 0 else c
            xb = a2 if side == 0 else c2
            top, bot = _lerp(b, d, 0.32), d
            top2, bot2 = _lerp(b2, d2, 0.32), d2
            o.append(f'<path d="M{xa:.0f},{top:.0f} L{xb:.0f},{top2:.0f} L{xb:.0f},{bot2:.0f} L{xa:.0f},{bot:.0f}z" fill="#0c0c11" stroke="#2c2d36" stroke-width="{max(1.5, 5 * (1 - u)):.1f}"/>')
            o.append(f'<circle cx="{_lerp(xa, xb, .5):.0f}" cy="{_lerp(top, top2, .5) - 26 * (1 - u):.0f}" r="{max(3, 11 * (1 - u)):.0f}" fill="{RED}" opacity=".85"/>')
    # Warnschrift an der Wand
    o.append(f'<text data-layout-allow-overlap transform="skewY(24)" font-family="Montserrat" font-weight="900" font-size="46" letter-spacing="4" fill="{RED}" opacity=".7">'
             f'<tspan x="150" y="520">EINDÄMMUNG</tspan><tspan x="150" y="580">VERLETZT</tspan></text>')
    return "".join(o)


def _beacon(p, x, y, r):
    """rote Rundumleuchte mit drehendem Lichtkegel"""
    return (f'<g><g id="{p}" style="mix-blend-mode:screen"><path d="M{x},{y} L{x - 900},{y - 260} L{x - 900},{y + 260}z" fill="url(#beam)" opacity=".55"/>'
            f'<path d="M{x},{y} L{x + 900},{y - 260} L{x + 900},{y + 260}z" fill="url(#beamr)" opacity=".55"/></g>'
            f'<path d="M{x - r},{y + r * .5} A{r},{r} 0 0 1 {x + r},{y + r * .5}z" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x - r * 1.2}" y="{y + r * .5}" width="{r * 2.4}" height="{r * .6}" fill="#2a2d38" stroke="{INK}" stroke-width="4"/></g>')


def _stalker(p):
    """das Unbekannte am Gangende: sehr groß, dünn, gebeugt, Arme bis zum Boden. Nur Schwarz + zwei Augenpunkte."""
    return (f'<g id="{p}"><g id="{p}b"><path d="M-14,-250 C-40,-200 -34,-120 -24,-60 L-30,0 L-18,0 L-6,-60 L6,-60 L18,0 L30,0 L24,-60 C34,-120 40,-200 14,-250z" fill="#000"/>'
            f'<path d="M-16,-226 C-60,-170 -66,-90 -70,-6 L-62,-4 C-52,-90 -40,-160 -10,-200z" fill="#000"/>'
            f'<path d="M16,-226 C60,-170 66,-90 74,-2 L66,0 C52,-90 40,-160 10,-200z" fill="#000"/></g>'
            f'<g id="{p}h"><ellipse cx="4" cy="-268" rx="22" ry="28" fill="#000"/>'
            f'<circle id="{p}e1" cx="-4" cy="-270" r="3.2" fill="#f4f1e8" opacity="0"/><circle id="{p}e2" cx="12" cy="-270" r="3.2" fill="#f4f1e8" opacity="0"/></g></g>')


def _hand(p):
    """lange Hand, flach gegen Glas gedrückt (Innenseite): Handfläche + 5 überlange Finger mit spitzen Nägeln"""
    fing = []
    for k, (ang, ln) in enumerate(((-38, 230), (-16, 300), (0, 330), (16, 300), (40, 200))):
        fing.append(f'<g transform="rotate({ang})"><path d="M-15,-60 C-18,{-60 - ln * .5:.0f} -12,{-60 - ln:.0f} 0,{-74 - ln:.0f} C12,{-60 - ln:.0f} 18,{-60 - ln * .5:.0f} 15,-60z" fill="#1c1b22" stroke="#000" stroke-width="5"/>'
                    f'<path d="M-6,{-64 - ln:.0f} L0,{-96 - ln:.0f} L6,{-64 - ln:.0f}z" fill="#d9d4c6"/>'
                    f'<path d="M-9,{-60 - ln * .45:.0f} h18 M-9,{-60 - ln * .75:.0f} h18" stroke="#000" stroke-width="3"/></g>')
    return (f'<g id="{p}"><ellipse cx="0" cy="10" rx="120" ry="140" fill="#000" opacity=".35"/>'
            f'<path d="M-90,-40 C-100,60 -60,150 0,160 C60,150 100,60 90,-40 C60,-80 -60,-80 -90,-40z" fill="#1c1b22" stroke="#000" stroke-width="6"/>'
            + "".join(fing) + '</g>')


def hook(t0, t1, tw):
    """Szene 1: Gang (t0 .. tcut), Szene 2: Zellentür (tcut .. t1)."""
    tcut = round(tw["Du"] - 0.62, 3)
    p = K.uid("op")
    defs = (f'<defs><linearGradient id="beam" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#ff2a1a" stop-opacity=".9"/><stop offset="1" stop-color="#ff2a1a" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="beamr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff2a1a" stop-opacity=".9"/><stop offset="1" stop-color="#ff2a1a" stop-opacity="0"/></linearGradient>'
            f'<filter id="{p}bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"/></filter>'
            f'<filter id="{p}fr"><feGaussianBlur stdDeviation="9"/></filter></defs>')
    txt = (f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
           f'<text id="{p}t1" x="540" y="250" font-size="84" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">EIN MONSTER</text>'
           f'<text id="{p}t2" x="540" y="340" font-size="72" fill="{RED}" stroke="#000" stroke-width="8" paint-order="stroke" opacity="0">IST AUSGEBROCHEN.</text></g>')
    st = _stalker(f"{p}s")
    fog = (f'<g filter="url(#{p}bl)" opacity=".5"><ellipse id="{p}f1" cx="300" cy="1500" rx="520" ry="120" fill="#5a5f6e"/>'
           f'<ellipse id="{p}f2" cx="820" cy="1700" rx="560" ry="130" fill="#4a4f5e"/><ellipse id="{p}f3" cx="540" cy="900" rx="260" ry="50" fill="#5a5f6e"/></g>')
    inner = (defs + f'<g id="{p}cor">{_corridor(p)}<g id="{p}sw" transform="translate(600,868)">{st}</g>'
             f'<ellipse id="{p}ss" cx="600" cy="870" rx="60" ry="8" fill="#000" opacity=".8"/>'
             + _beacon(f"{p}b1", 150, 300, 34) + _beacon(f"{p}b2", 930, 420, 26) + fog + '</g>'
             f'<rect id="{p}red" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>'
             f'<rect id="{p}dark" width="{W}" height="{H}" fill="#000" opacity="0"/>' + txt + K.VIGN)
    sid = scene(t0, tcut, inner, cam=None, bg="#07070b")
    # Kamera fährt den Gang hinunter (Handkamera), auf den Fluchtpunkt zu
    tween(t0, f"#{p}cor", tcut - t0, ease="power1.in", frm={"scale": 1.0, "svgOrigin": f"{VP[0]} {VP[1]}"}, scale=1.55)
    for k, (dx, dy) in enumerate(((6, -4), (-5, 3), (4, 5), (-6, -2), (3, 4), (-4, -3), (5, 2), (-3, 4))):
        tween(t0 + k * 0.2, f"#{p}cor", 0.2, ease="sine.inOut", x=dx, y=dy)
    # Alarm: Rotlicht pulsiert, Leuchten drehen sich, Lampen flackern
    for k in range(int((tcut - t0) / 0.45) + 1):
        tt = t0 + k * 0.45
        at(tt, f"#{p}red", opacity=0.42)
        tween(tt + 0.05, f"#{p}red", 0.35, ease="power1.out", opacity=0.08)
    for b, o in ((f"{p}b1", "150 300"), (f"{p}b2", "930 420")):
        tween(t0, f"#{b}", tcut - t0, ease="none", frm={"rotation": 0, "svgOrigin": o}, rotation=540)
    for j, offs in enumerate(((0.3, 0.05), (0.55, 0.9), (0.15, 1.2), (0.7, 1.45))):
        K.flicker(f"#{p}l{j}", t0 + offs[0], [(0, 0.05), (0.06, 0.55), (0.12, 0.1), (0.2, 0.55)])
    loop(t0, tcut, f"#{p}f1", 1.6, {"x": -40}, {"x": 40})
    loop(t0, tcut, f"#{p}f2", 1.9, {"x": 50}, {"x": -50})
    # das Wesen: steht still am Gangende, dreht ruckartig den Kopf, Augen glimmen auf, dann ist es weg
    tween(t0, f"#{p}s", 0.4, ease="power2.out", frm={"scale": 0.94, "svgOrigin": "0 0"}, scale=1)
    loop(t0, tcut, f"#{p}b", 0.8, {"scaleY": 1, "svgOrigin": "0 0"}, {"scaleY": 1.03})
    th = t0 + 0.55
    for k, r in enumerate((0, -14, -10, -26, -22)):
        at(th + k * 0.07, f"#{p}h", rotation=r, svgOrigin="4 -244")
    at(th + 0.2, f"#{p}e1", opacity=1); at(th + 0.2, f"#{p}e2", opacity=1)
    tgo = round(tw["ausgebrochen."] + 0.25, 3)
    tween(tgo - 0.12, f"#{p}s", 0.12, ease="power3.in", x=-170, scaleX=0.6, svgOrigin="0 0")
    at(tgo, f"#{p}sw", opacity=0); at(tgo, f"#{p}ss", opacity=0)
    K.flicker(f"#{p}dark", tgo - 0.12, [(0, 0.85), (0.06, 0.2), (0.12, 0)])
    TICKS.extend([(th, "glitch"), (tgo - 0.1, "whoosh")])
    # Text
    tween(tw["Ein"] - 0.03, f"#{p}t1", 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.6, "svgOrigin": "540 220"}, opacity=1, scale=1)
    tween(tw["ausgebrochen."] - 0.03, f"#{p}t2", 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.6, "svgOrigin": "540 320"}, opacity=1, scale=1)
    TICKS.extend([(tw["Ein"], "stamp"), (tw["ausgebrochen."], "stamp")])
    tween(tcut - 0.25, f"#{p}dark", 0.25, ease="power2.in", opacity=0.9)

    # ---------- Szene 2: Zellentür. Hinter dem Milchglas atmet etwas. Eine Hand schlägt dagegen.
    q = K.uid("od")
    gx0, gy0, gx1, gy1 = 200, 420, 880, 1180
    clip = f'<clipPath id="{q}cl"><rect x="{gx0}" y="{gy0}" width="{gx1 - gx0}" height="{gy1 - gy0}"/></clipPath>'
    behind = (f'<g clip-path="url(#{q}cl)"><rect x="{gx0}" y="{gy0}" width="{gx1 - gx0}" height="{gy1 - gy0}" fill="#1a1d26"/>'
              f'<circle cx="540" cy="760" r="420" fill="url(#redglow)" opacity=".35"/>'
              f'<g id="{q}sh" filter="url(#{p}fr)"><g transform="translate(540,1420) scale(3.1)">{_stalker(q + "x")}</g></g>'
              f'<rect x="{gx0}" y="{gy0}" width="{gx1 - gx0}" height="{gy1 - gy0}" fill="#c9d3e0" opacity=".16"/>'
              f'<path d="M{gx0},{gy0 + 140} L{gx0 + 260},{gy0} M{gx0},{gy0 + 330} L{gx0 + 440},{gy0}" stroke="#fff" stroke-width="10" opacity=".09"/></g>')
    cracks = (f'<g id="{q}ck" opacity="0" stroke="#e8eef8" stroke-width="5" fill="none" stroke-linecap="round">'
              f'<path d="M540,760 L420,600 L380,470 M540,760 L700,640 L860,560 M540,760 L560,960 L520,1160 M540,760 L330,820 L210,900 M540,760 L760,860 L870,1010"/>'
              f'<path d="M470,690 L520,660 M620,700 L640,650 M548,880 L600,900 M430,790 L450,840" stroke-width="3"/></g>')
    shards = []
    for k in range(14):
        ang = k * 25.7
        shards.append(f'<path id="{q}sd{k}" d="M540,760 l{30 + (k * 13) % 40},{-20 - (k * 7) % 30} l{-10 - (k * 5) % 20},{40 + (k * 11) % 30}z" fill="#dfe8f5" opacity="0" '
                      f'data-a="{ang}"/>')
    door = (f'<rect x="120" y="200" width="840" height="1500" rx="10" fill="#22242d" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="{gx0 - 16}" y="{gy0 - 16}" width="{gx1 - gx0 + 32}" height="{gy1 - gy0 + 32}" fill="none" stroke="#3a3d48" stroke-width="16"/>'
            f'<rect x="330" y="250" width="420" height="96" rx="6" fill="#0b0c10" stroke="{RED}" stroke-width="4"/>'
            f'<text x="540" y="314" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" letter-spacing="6" fill="{RED}">ZELLE ▮▮▮</text>'
            f'<rect x="250" y="1260" width="580" height="60" fill="#e8be55"/>'
            + "".join(f'<path d="M{250 + k * 70},{1320} l40,-60 h30 l-40,60z" fill="#111"/>' for k in range(9)))
    txt2 = (f'<g id="{q}t" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text id="{q}ta" x="540" y="1560" font-size="100" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke">DU HAST</text>'
            f'<text id="{q}tb" x="540" y="1690" font-size="100" fill="{RED}" stroke="#000" stroke-width="10" paint-order="stroke">KEINE CHANCE.</text></g>')
    inner2 = (f'<defs>{clip}</defs><rect width="{W}" height="{H}" fill="#0a0a0e"/><g id="{q}all">{door}{behind}'
              f'<g id="{q}hd" opacity="0" transform="translate(540,800)"><g id="{q}hds">{_hand(q + "hn")}</g></g>{cracks}{"".join(shards)}</g>'
              f'<rect id="{q}red" width="{W}" height="{H}" fill="{RED}" opacity=".12" style="mix-blend-mode:multiply"/>'
              f'<rect id="{q}dark" width="{W}" height="{H}" fill="#000" opacity="0"/>' + txt2 + K.VIGN)
    sid2 = scene(tcut, t1, inner2, cam=(1.0, 1.12), origin="50% 42%", bg="#0a0a0e")
    tween(tcut, f"#{q}dark", 0.18, frm={"opacity": 0.9}, opacity=0)
    loop(tcut, t1, f"#{q}sh", 0.7, {"scale": 1.0, "svgOrigin": "540 1300"}, {"scale": 1.04})
    for k in range(int((t1 - tcut) / 0.45) + 1):
        tt = tcut + k * 0.45
        at(tt, f"#{q}red", opacity=0.4); tween(tt + 0.05, f"#{q}red", 0.35, opacity=0.1)
    # erster Schlag: die Hand klatscht flach ans Glas
    ts = round(tw["Du"] - 0.08, 3)
    at(ts, f"#{q}hd", opacity=1)
    tween(ts, f"#{q}hds", 0.09, ease="power4.in", frm={"scale": 0.55, "svgOrigin": "0 0"}, scale=1)
    at(ts + 0.09, f"#{q}ck", opacity=0.55)
    shake(f"#{sid2}c", ts + 0.09, 22, 7)
    flash(ts + 0.09, "#fff", 0.35, 0.15)
    TICKS.extend([(ts + 0.09, "boom")])
    # Finger krallen sich ins Glas, ziehen langsam nach unten
    tween(ts + 0.2, f"#{q}hds", 0.9, ease="sine.inOut", scaleY=0.92, y=40, svgOrigin="0 0")
    # das Wesen dahinter neigt den Kopf ruckartig
    for k, r in enumerate((0, 18, 12, 30)):
        at(ts + 0.45 + k * 0.08, f"#{q}xh", rotation=r, svgOrigin="4 -244")
    at(ts + 0.5, f"#{q}xe1", opacity=1); at(ts + 0.5, f"#{q}xe2", opacity=1)
    # Text
    tween(tw["Du"] - 0.02, f"#{q}t", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 1.5, "svgOrigin": "540 1620"}, opacity=1, scale=1)
    for k, dx in enumerate((14, -18, 8, 0)):
        at(tw["Du"] + 0.2 + k * 0.05, f"#{q}ta", x=dx)
    TICKS.append((tw["Du"], "glitch"))
    # zweiter Schlag bei "Chance.": Glas zerspringt, Splitter fliegen zur Kamera
    tc = round(tw["Chance."] - 0.05, 3)
    tween(tc - 0.12, f"#{q}hds", 0.12, ease="power4.in", scale=1.3, y=0, svgOrigin="0 0")
    at(tc, f"#{q}ck", opacity=1)
    for k in range(14):
        import math
        a = math.radians(k * 25.7)
        at(tc, f"#{q}sd{k}", opacity=0.95)
        tween(tc, f"#{q}sd{k}", 0.45, ease="power2.out", x=round(math.cos(a) * (520 + k * 23)), y=round(math.sin(a) * (520 + k * 19)),
              rotation=90 + k * 37, scale=2.4, svgOrigin="540 760", opacity=0)
    tween(tc, f"#{q}all", 0.35, ease="power3.in", scale=1.35, svgOrigin="540 800")
    flash(tc, "#fff", 0.85, 0.22)
    shake(f"#{sid2}c", tc, 30, 9)
    TICKS.extend([(tc, "boom"), (tc, "glitch")])
    tween(t1 - 0.28, f"#{q}dark", 0.26, ease="power2.in", opacity=1)
    return sid, sid2, tc
