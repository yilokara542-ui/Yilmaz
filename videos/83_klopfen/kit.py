"""Zeichen-Baukasten im Look der Referenz „Fahr rechts rüber“: Verläufe, Schatten, Strichmenschen mit Kugelhänden, Kleidung."""
import math, random
K = "#15161B"; W_ = "#FFFFFF"; RED = "#E5484D"; YEL = "#F4C23E"; SKIN = "#FFFFFF"; ANG = "#FF5F52"
DEFS = {}
def grad(i, *stops, x2=0, y2=1):
    DEFS[i] = f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>"
    return f"url(#{i})"
def rad(i, *stops):
    DEFS[i] = f'<radialGradient id="{i}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>"
    return f"url(#{i})"
def R(x, y, w, h, f, r=0, sw=0, st=K, ex=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"' + (f' stroke="{st}" stroke-width="{sw}"' if sw else "") + f' {ex}/>'
def C(x, y, r, f, sw=0, st=K, ex=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"' + (f' stroke="{st}" stroke-width="{sw}"' if sw else "") + f' {ex}/>'
def E(x, y, a, b, f, sw=0, st=K, ex=""): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"' + (f' stroke="{st}" stroke-width="{sw}"' if sw else "") + f' {ex}/>'
def P(d, f="none", sw=8, st=K, ex=""): return f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def TX(x, y, t, s, f=K, a="middle", out=0, oc=K, ex=""):
    o = f'stroke="{oc}" stroke-width="{out}" paint-order="stroke" stroke-linejoin="round"' if out else ""
    return f'<text x="{x}" y="{y}" font-size="{s}" fill="{f}" text-anchor="{a}" font-weight="900" {o} {ex}>{t}</text>'
def G(i, inner, op=1, tf=""): return f'<g id="{i}"' + ("" if op == 1 else f' opacity="{op}"') + (f' transform="{tf}"' if tf else "") + f'>{inner}</g>'
def T(inner, x=0, y=0, s=1, r=0, flip=False): return f'<g transform="translate({x},{y}) rotate({r}) scale({-s if flip else s},{s})">{inner}</g>'

# ---------- Gesichter (r=78, Mitte 0/0) ----------
def face(m):
    e = lambda y=-8, r=10: C(-27, y, r, K) + C(27, y, r, K)
    arcs = P("M -42 -4 Q -28 -26 -14 -4 M 14 -4 Q 28 -26 42 -4", sw=9)
    blush = E(-48, 20, 15, 10, "#FFB3C1") + E(48, 20, 15, 10, "#FFB3C1")
    laugh = P("M -30 18 L 30 18 Q 24 50 0 50 Q -24 50 -30 18 Z", K, 6) + E(0, 41, 14, 7, "#F2727F")
    if m == "angry": b = P("M -50 -34 L -12 -14 M 50 -34 L 12 -14", sw=11) + e(-2, 9) + E(0, 38, 24, 27, K) + E(0, 52, 15, 10, "#F2727F")
    elif m == "grim": b = P("M -50 -34 L -12 -14 M 50 -34 L 12 -14", sw=11) + e(-2, 9) + P("M -24 42 Q 0 24 24 42", sw=9)
    elif m == "happy": b = arcs + blush + laugh
    elif m == "touched": b = arcs + blush + P("M -26 20 Q 0 44 26 20", sw=9) + "".join(P(f"M {x} 6 q 11 18 0 26 q -11 -8 0 -26 Z", "#6FB8FF", 3, "#3B86D8") for x in (-40, 40))
    elif m == "cool": b = R(-54, -24, 48, 30, K, 7) + R(6, -24, 48, 30, K, 7) + P("M -8 -14 H 8", sw=8) + P("M -46 -15 l 14 0 M 14 -15 l 14 0", sw=5, st="#6B7280") + P("M -20 32 Q 6 42 24 26", sw=9)
    elif m == "coolflat": b = R(-54, -24, 48, 30, K, 7) + R(6, -24, 48, 30, K, 7) + P("M -8 -14 H 8", sw=8) + P("M -16 34 H 18", sw=9)
    elif m == "smug": b = P("M -44 -20 H -12 M 12 -20 H 44", sw=9) + e(-6, 8) + P("M -22 30 Q 8 42 28 20", sw=9)
    elif m == "flat": b = e() + P("M -18 30 H 18", sw=9)
    elif m == "sleep": b = P("M -42 -8 Q -28 6 -14 -8 M 14 -8 Q 28 6 42 -8", sw=9) + E(0, 32, 11, 9, K)
    elif m == "shock": b = C(-27, -8, 21, W_, 6) + C(27, -8, 21, W_, 6) + C(-27, -8, 7, K) + C(27, -8, 7, K) + E(0, 38, 13, 17, K)
    else: b = e() + P("M -28 20 Q 0 48 28 20", sw=9)
    return C(0, 0, 78, ANG if m in ("angry", "grim") else SKIN, 11) + b

HAIR = {
 "": "",
 "nb": P("M -82 -8 L -90 -52 L -66 -92 L -16 -108 L 40 -102 L 84 -66 L 88 -16 L 70 -30 L 58 -48 L 14 -56 L -20 -46 L -54 -50 L -68 -28 Z", "#3A261C", 9),
 "oma": C(0, -98, 34, "#D8DCE4", 9) + P("M -84 4 Q -96 -84 0 -88 Q 96 -84 84 4 Q 62 -44 0 -46 Q -62 -44 -84 4 Z", "#D8DCE4", 9) + C(-28, -8, 24, "none", 6, "#7A4FB5") + C(28, -8, 24, "none", 6, "#7A4FB5") + P("M -5 -10 H 5", sw=6, st="#7A4FB5"),
 "cop": P("M -84 -34 Q -88 -98 0 -108 Q 88 -98 84 -34 Z", "#1E4FA8", 9) + P("M -86 -30 Q 0 -54 86 -30 Q 70 -10 0 -16 Q -70 -10 -86 -30 Z", K, 6) + C(0, -70, 14, YEL, 5),
 "hm": P("M -84 -30 Q -80 -100 0 -104 Q 80 -100 84 -30 Z", "#7A828F", 9) + P("M -20 -34 H 112 Q 116 -14 92 -14 H -10 Z", "#5B6270", 8) + P("M -44 34 q 22 -20 44 0 q 22 -20 44 0 q -4 20 -44 12 q -40 8 -44 -12 Z", "#6B4F3A", 6),
 "cap": P("M -80 -28 Q -72 -112 20 -120 Q 92 -126 112 -40 L 84 -52 Q 74 -78 60 -84 L 82 -24 Q 0 -52 -80 -28 Z", "#6E8FE0", 9) + C(112, -32, 18, W_, 7),
}
def shirt(k):
    b = "M -30 -428 L 30 -428 L 64 -408 L 58 -232 L -58 -232 L -64 -408 Z"
    if k == "pj":
        return P(b, "#BFD4F7", 9) + "".join(P(f"M {x} -418 L {x * .95} -238", sw=7, st="#7F9FE0") for x in (-42, -21, 21, 42)) + "".join(C(0, y, 6, W_, 4) for y in (-380, -330, -280)) + P("M -28 -426 L 0 -394 L 28 -426", W_, 7) + P(b, "none", 9)
    if k == "cop": return P(b, "#2459B8", 9) + P("M -30 -428 L 0 -388 L 30 -428", "#9CC1F5", 7) + P("M 0 -388 l -9 22 l 9 60 l 9 -60 Z", K, 4) + P("M 26 -374 l 18 0 l 0 14 l -9 10 l -9 -10 Z", YEL, 4) + R(-60, -254, 120, 22, K, 4)
    if k == "hm": return P(b, "#4E7D8B", 9) + P("M -40 -426 V -330 H 40 V -426", sw=7) + R(-36, -320, 72, 66, "#5F93A3", 6, 6) + R(-60, -254, 120, 20, K, 4)
    if k == "oma": return P("M -30 -428 L 30 -428 L 62 -408 L 92 -170 L -92 -170 L -62 -408 Z", "#E58BB8", 9) + "".join(C(x, y, 8, "#FFE3F0") for x, y in ((-30, -370), (26, -340), (-44, -290), (10, -275), (50, -240), (-20, -215), (-62, -200), (46, -195)))
    return ""
def limb(d, w): return P(d, sw=w)
def arm(i, side, a1, a2, col=None, tool="", L=98):
    """Arm mit Ellbogen: a1/a2 = Winkel (0=runter, 90=außen, 180=hoch). Pivot = Schulter."""
    sx = side * (52 if col else 6); sy = -396
    p = lambda x, y, a: (x + side * L * math.sin(math.radians(a)), y + L * math.cos(math.radians(a)))
    ex, ey = p(sx, sy, a1); hx, hy = p(ex, ey, a2)
    o = limb(f"M {sx} {sy} L {ex:.1f} {ey:.1f} L {hx:.1f} {hy:.1f}", 20)
    if col: o += P(f"M {sx} {sy} L {ex:.1f} {ey:.1f}", sw=34) + P(f"M {sx} {sy} L {ex:.1f} {ey:.1f}", sw=19, st=col)
    o += C(round(hx, 1), round(hy, 1), 19, K)
    return G(i, (T(tool, round(hx, 1), round(hy, 1)) if tool else "") + o)
ARM = {"down": (14, 4), "hip": (52, -46), "up": (118, 168), "wide": (84, 96), "knock": (62, 150), "wave": (112, 168), "hold": (40, 112), "shrug": (40, 120), "point": (90, 90), "cross": (24, -70), "fist": (128, 172)}
def fig(i, x, y, s=1, moods=("smile",), hair="", top="", L="down", Rr="down", legs="stand", tl="", tr="", flip=False, head_ex="", shadow=True):
    """Figur: Füße bei (x,y), Höhe ca. 610*s. Gruppen: i (Körper), i-aL/-aR, i-h (Kopf), i-f-<mood>"""
    col = {"pj": "#BFD4F7", "cop": "#2459B8", "oma": "#E58BB8", "hm": "#4E7D8B"}.get(top)
    lc = {"pj": "#BFD4F7", "cop": "#1B2B4D", "hm": "#4E7D8B"}.get(top)
    kx = {"stand": (34, 26), "wide": (70, 40), "walk": (74, 10)}[legs]
    lg = "".join((P(f"M {a * 8} -236 L {a * kx[1]} -120 L {a * kx[0]} -10", sw=24) + (P(f"M {a * 8} -236 L {a * kx[1]} -120 L {a * kx[0]} -34", sw=36) + P(f"M {a * 8} -236 L {a * kx[1]} -120 L {a * kx[0]} -36", sw=20, st=lc) if lc else "") + P(f"M {a * kx[0]} -8 h {a * 26}", sw=22, st="#C58AE0" if top == "pj" else K)) for a in (-1, 1))
    heads = "".join(G(f"{i}-f-{m}", face(m), 1 if k == 0 else 0) for k, m in enumerate(moods))
    body = P("M 0 -452 L 0 -236", sw=26) + lg + shirt(top) + arm(f"{i}-aL", -1, *ARM[L], col, tl) + arm(f"{i}-aR", 1, *ARM[Rr], col, tr) + G(f"{i}-h", f'<g transform="translate(0,-526)">{heads}{HAIR[hair]}{head_ex}</g>')
    return T((E(0, 2, 118, 17, "#000", ex='opacity=".22"') if shadow else "") + G(i, body), x, y, s, 0, flip)

# ---------- Requisiten ----------
def heart(x, y, s=1, f=RED): return T(P("M 0 30 C -52 -6 -34 -42 -12 -36 Q 0 -32 0 -18 Q 0 -32 12 -36 C 34 -42 52 -6 0 30 Z", f, 7), x, y, s)
def note(x, y, s=1, f=K): return T(P("M 14 20 V -44 L 54 -56 V 8", sw=8, st=f) + P("M 14 -30 L 54 -42", sw=8, st=f) + E(2, 22, 15, 11, f, ex='transform="rotate(-18 2 22)"') + E(42, 10, 15, 11, f, ex='transform="rotate(-18 42 10)"'), x, y, s)
def impact(x, y, r=90, f=YEL, n=9):
    p = " ".join(f"{(r if k % 2 == 0 else r * .48) * math.cos(math.pi * k / n):.1f},{(r if k % 2 == 0 else r * .48) * math.sin(math.pi * k / n):.1f}" for k in range(2 * n))
    return f'<g transform="translate({x},{y}) rotate(8)"><polygon points="{p}" fill="{f}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/><polygon points="{p}" fill="#FFF3C4" transform="scale(.55)"/></g>'
def label(x, y, t, s=60, f=YEL, c=K, rot=-3, pad=34):
    w = len(t) * s * .69 + 2 * pad; h = s * 1.55
    return T(R(-w / 2, -h / 2, w, h, f, 6, 8) + TX(0, s * .35, t, s, c), x, y, 1, rot)
def bubble(x, y, t, s=60, tail=0, ex=0, c=K):
    w = len(t) * s * .58 + 80 + ex; h = s * 1.9
    return T(P(f"M {-w / 2} {-h / 2} H {w / 2} V {h / 2} H {tail + 30} L {tail - 4} {h / 2 + 70} L {tail - 30} {h / 2} H {-w / 2} Z", W_, 8) + TX(-ex / 2, s * .35, t, s, c), x, y)
def think(x, y, inner, w=1.0, tx=0, ty=330):
    cs = [(-260, 10, 120), (-190, -110, 130), (-40, -160, 145), (130, -140, 140), (250, -40, 130), (240, 90, 120), (90, 150, 130), (-90, 150, 130), (-220, 110, 110)]
    a = "".join(C(p, q, r, W_, 14) for p, q, r in cs) + "".join(C(p, q, r - 5, W_) for p, q, r in cs) + E(0, 0, 270, 170, W_)
    return T(C(tx, ty - 60, 30, W_, 8) + C(tx * 1.25, ty, 18, W_, 7) + a + inner, x, y, w)
def speaker(i, x, y, s=1, col="#2A2E3A"):
    g_ = grad("spk", (0, "#474D60"), (1, "#23262F"))
    cone = lambda n, cy, r: G(f"{i}-{n}", C(0, cy, r, "#14161C", 8) + C(0, cy, r * .74, "#5B6276", 5) + C(0, cy, r * .32, "#14161C") + E(-r * .22, cy - r * .5, r * .3, r * .12, "#8E96AD", ex='opacity=".7"'))
    return T(E(0, 4, 160, 18, "#000", ex='opacity=".25"') + R(-130, -430, 260, 430, g_, 18, 10) + R(-114, -414, 14, 398, "#FFF", 7, ex='opacity=".12"') + cone("a", -330, 58) + cone("b", -140, 98) + C(96, -400, 8, "#6BE585"), x, y, s)
def rays(a="#E9EFFB", b="#D7E4F5", cx=540, cy=860):
    n = 16; o = R(-200, -200, 1480, 2320, a)
    for k in range(n):
        t0 = 2 * math.pi * k / n; t1 = t0 + math.pi / n
        o += f'<polygon points="{cx},{cy} {cx + 2000 * math.cos(t0):.0f},{cy + 2000 * math.sin(t0):.0f} {cx + 2000 * math.cos(t1):.0f},{cy + 2000 * math.sin(t1):.0f}" fill="{b}"/>'
    return o
def stars_bg(n=60, h=900, seed=4):
    r = random.Random(seed); return "".join(C(r.randint(-60, 1140), r.randint(-60, h), r.choice((2, 3, 3, 5)), W_, ex=f'opacity="{r.choice((.4, .7, .9))}"') for _ in range(n))
def moon(x, y, r=70): return C(x, y, r * 1.9, rad("moong", (0, "#FFF3C4", .55), (1, "#FFF3C4", 0))) + C(x, y, r, "#FFF0B8", 7) + C(x - r * .3, y - r * .2, r * .2, "#EBD68C") + C(x + r * .32, y + r * .28, r * .15, "#EBD68C") + C(x + r * .2, y - r * .45, r * .1, "#EBD68C")
def clouds(x, y, s=1, f="#FFFFFF", o=1): return T(f'<g opacity="{o}">' + C(-60, 0, 44, f) + C(0, -28, 60, f) + C(64, -4, 48, f) + R(-100, -4, 210, 46, f, 23) + "</g>", x, y, s)
def plant(x, y, s=1):
    lf = "".join(P(f"M 0 -90 Q {dx * .3} {dy - 40} {dx} {dy} Q {dx * .7} {dy + 60} 0 -90 Z", c, 6) for dx, dy, c in ((-110, -210, "#3F9A57"), (110, -220, "#3F9A57"), (-60, -290, "#57B86E"), (64, -300, "#57B86E"), (0, -330, "#48A861")))
    return T(E(0, 2, 80, 12, "#000", ex='opacity=".22"') + lf + P("M -56 -96 H 56 L 42 0 H -42 Z", "#D9804F", 8) + R(-64, -110, 128, 26, "#E89766", 6, 8), x, y, s)
def lamp(x, y, s=1): return T(C(0, -470, 260, rad("lampg", (0, "#FFE9A8", .75), (1, "#FFE9A8", 0))) + P("M 0 0 V -420", sw=12) + E(0, 0, 60, 14, K) + P("M -56 -520 H 56 L 90 -410 H -90 Z", "#FFD977", 8), x, y, s)
def window(x, y, w, h, day=False):
    sky = grad("wday", (0, "#7FC4F5"), (1, "#FFE3B5")) if day else grad("wnight", (0, "#17204A"), (1, "#3D4F96"))
    r = random.Random(int(x)); bl = ""; cx = x
    while cx < x + w:
        bw = r.randint(44, 74); bh = r.randint(int(h * .2), int(h * .5)); bw = min(bw, x + w - cx)
        bl += R(cx, y + h - bh, bw, bh, "#8FA6CC" if day else "#10173A")
        if not day: bl += "".join(R(cx + 9 + a * 20, y + h - bh + 12 + b * 26, 9, 12, r.choice(("#FFD977", "#2A3568", "#2A3568"))) for a in range(int(bw // 24)) for b in range(int(bh // 30)))
        cx += bw
    inner = R(x, y, w, h, sky) + ((C(x + w * .7, y + h * .52, 52, "#FFD65C")) if day else (moon(x + w * .72, y + h * .25, 40) + "".join(C(x + r.randint(8, int(w) - 8), y + r.randint(8, int(h * .45)), 3, W_) for _ in range(12)))) + bl
    return inner + R(x, y, w, h, "none", 4, 16, "#F2ECE0") + R(x - 8, y - 8, w + 16, h + 16, "none", 6, 7) + R(x + 8, y + 8, w - 16, h - 16, "none", 2, 5) + P(f"M {x + w / 2} {y + 8} V {y + h - 8}", sw=14, st="#F2ECE0") + P(f"M {x + w / 2 - 8} {y + 8} V {y + h - 8} M {x + w / 2 + 8} {y + 8} V {y + h - 8}", sw=4) + R(x - 28, y + h + 8, w + 56, 24, "#F2ECE0", 6, 7)
def floor(y, a="#B98155", b="#8E5D3B"):
    o = R(-200, y, 1480, 2200 - y, grad("fl" + a[1:], (0, b), (1, a)))
    o += "".join(P(f"M {540 + (k * 90)} {y} L {540 + k * 330} 2100", sw=5, st="#1E1410", ex='opacity=".3"') for k in range(-9, 10))
    r = random.Random(3); o += "".join(P(f"M {540 + k * (90 + 240 * f)} {y + (2100 - y) * f} L {540 + (k + 1) * (90 + 240 * f)} {y + (2100 - y) * f}", sw=5, st="#1E1410", ex='opacity=".3"') for k in range(-7, 7) for f in (r.choice((.1, .2)), r.choice((.35, .5, .6))))
    return o + R(-200, y - 26, 1480, 30, "#F2ECE0", 0, 6)
def shelf(x, y, s=1):
    r = random.Random(8); o = ""
    for row in range(3):
        yy = -130 - row * 150; bx = -118
        o += R(-130, yy - 6, 260, 136, "#6E4630", 0, 7)
        while bx < 78:
            bw = r.randint(16, 30); bh = r.randint(76, 112); o += R(bx, yy + 124 - bh, bw, bh, r.choice(("#E5695E", "#5B8DEF", "#F4C23E", "#6CC08B", "#B486E0", "#F2ECE0")), 2, 4); bx += bw
    return T(R(-146, -452, 292, 452, "#A66E47", 8, 9) + o, x, y, s)
def room_du(day=False, party=True, box=True, pid="r"):
    """Dein Wohnzimmer: Fenster mit Skyline, Regal, Pflanze, Stehlampe, Box, Dielen, Lichterkette"""
    wall = grad("wdu_d", (0, "#FFE2BE"), (1, "#FFCFA0")) if day else grad("wdu", (0, "#6C6FC0"), (1, "#9A8FD8"))
    o = R(-200, -200, 1480, 1500, wall) + "".join(R(x, -200, 60, 1400, "#fff", ex='opacity=".05"') for x in range(-150, 1200, 120))
    o += window(110, 330, 330, 400, day) + floor(1130)
    o += R(690, 400, 190, 240, "#20243A", 4, 8) + TX(785, 500, "LIVE", 54, YEL) + note(765, 575, .8, "#FF7AA8") + shelf(935, 1140, .95)
    o += plant(70, 1185, .95)
    o += E(540, 1330, 520, 105, "#D9576B", 8) + E(540, 1330, 440, 80, "none", 6, "#FFD9A0")
    if party:
        o += P("M -60 180 Q 240 300 540 200 T 1140 190", sw=6) + "".join(G(f"{pid}-b{k}", C(x, y, 17, c, 5)) for k, (x, y, c) in enumerate(((40, 222, "#FF6B6B"), (190, 250, "#FFD93D"), (340, 242, "#6BE585"), (500, 212, "#5BC0FF"), (660, 190, "#FF8AD8"), (820, 208, "#FFD93D"), (980, 214, "#6BE585"))))
    return o + (speaker(pid + "-sp", 230, 1330, 1.0) if box else "")
def bed(x, y, s=1, col="#6C8FD6"): return T(E(0, 4, 330, 18, "#000", ex='opacity=".22"') + R(-320, -300, 40, 300, "#8E5A3A", 10, 9) + R(280, -190, 36, 190, "#8E5A3A", 10, 9) + R(-290, -120, 580, 70, "#A66E47", 6, 9) + R(-286, -190, 572, 84, W_, 22, 8) + E(-210, -206, 80, 36, "#F4F1FF", 8) + P("M -110 -210 Q 60 -250 284 -196 V -84 H -110 Q -130 -150 -110 -210 Z", col, 9) + P("M -110 -210 Q -80 -190 -76 -84", sw=6), x, y, s)
def room_nb(extra="", day=False):
    """Schlafzimmer des Nachbarn: grüne Tapete mit Muster, Bett, Nachttisch mit Wecker 3:00"""
    o = R(-200, -200, 1480, 1500, grad("wnb", (0, "#4F8F86"), (1, "#7DB8A4")))
    o += "".join(P(f"M {x + (row % 2) * 65} {y} q 16 -26 0 -44 q -16 18 0 44 Z", "#A8D6C0", 0, ex='opacity=".35"') for row, y in enumerate(range(-100, 1130, 120)) for x in range(-100, 1200, 130))
    return o + window(700, 340, 270, 340, day) + floor(1130, "#A8784F", "#7E5637") + R(150, 420, 200, 160, "#F2ECE0", 4, 9) + P("M 164 566 L 220 480 L 262 530 L 292 500 L 336 566 Z", "#79B98A", 5) + C(300, 458, 14, YEL) + bed(800, 1240, 1.0, "#D98C5F") + extra
def wecker(x, y, t="3:00", s=1): return T(R(-120, -120, 240, 120, "#23262F", 22, 9) + R(-98, -100, 196, 78, "#0C1512", 10, 5) + TX(0, -42, t, 62, "#FF5A4D"), x, y, s)
def hearts(i, pts): return "".join(G(f"{i}{k}", heart(x, y, s)) for k, (x, y, s) in enumerate(pts))
