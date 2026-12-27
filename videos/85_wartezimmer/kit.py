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
 "mama": P("M -88 30 Q -108 -88 0 -98 Q 108 -88 88 30 L 66 30 Q 70 -34 44 -42 Q 0 -58 -44 -42 Q -70 -34 -66 30 Z", "#8A4B32", 9) + "".join(R(x, y, 44, 30, "#FF8FC0", 13, 7) + P(f"M {x + 12} {y + 4} v 22 M {x + 30} {y + 4} v 22", sw=4) for x, y in ((-88, -84), (-46, -116), (4, -116), (46, -84))),
 "papa": P("M -88 10 Q -104 -34 -74 -50 M 88 10 Q 104 -34 74 -50", sw=30) + P("M -88 10 Q -104 -34 -74 -50 M 88 10 Q 104 -34 74 -50", sw=15, st="#7A5236") + P("M -46 24 q 22 -20 46 0 q 24 -20 46 0 q -4 20 -46 12 q -42 8 -46 -12 Z", "#7A5236", 6) + P("M -30 -58 q 20 -10 38 -4", sw=7, st="#FFFFFF"),
 "bro": P("M -82 -14 L -98 -62 L -64 -66 L -62 -112 L -26 -88 L 0 -128 L 24 -88 L 64 -110 L 62 -66 L 98 -58 L 82 -14 Q 40 -54 0 -50 Q -40 -54 -82 -14 Z", "#F2C94C", 9),
 "kmama": P("M -90 40 Q -110 -90 0 -100 Q 110 -90 90 40 L 64 34 Q 74 -40 20 -50 Q -40 -48 -64 34 Z", "#D9574B", 9),
 "opa": P("M -84 14 Q -112 -20 -84 -46 M 84 14 Q 112 -20 84 -46", sw=32) + P("M -84 14 Q -112 -20 -84 -46 M 84 14 Q 112 -20 84 -46", sw=17, st="#EEF1F6") + P("M -52 -34 q 22 -18 40 -4 M 52 -34 q -22 -18 -40 -4", sw=15) + P("M -52 -34 q 22 -18 40 -4 M 52 -34 q -22 -18 -40 -4", sw=6, st="#EEF1F6"),
 "kid": P("M -82 -20 Q -70 -108 0 -110 Q 70 -108 82 -20 Z", "#E5484D", 9) + P("M 0 -110 V -20", sw=6) + P("M -10 -22 H 116 Q 118 0 96 0 H 4 Z", "#B5333F", 8) + C(0, -112, 12, YEL, 6),
 "teen": P("M -82 -6 L -92 -60 Q -30 -140 60 -100 Q 110 -60 84 -6 Q 60 -40 10 -36 Q -20 -10 -60 -30 Z", "#3A261C", 9),
 "ritter": P("M -92 60 V -20 Q -92 -112 0 -116 Q 92 -112 92 -20 V 60 Q 60 92 34 70 V 22 H 76 V -38 H -76 V 22 H -34 V 70 Q -60 92 -92 60 Z", "#B9C2D0", 10) + P("M 0 -114 V -40", sw=7) + P("M 0 -114 Q 10 -190 100 -176 Q 150 -160 140 -96 Q 104 -138 44 -122 Z", "#E5484D", 9) + "".join(C(x, y, 5, K) for x, y in ((-78, 44), (78, 44), (-78, -52), (78, -52))),
 "mfa": C(0, -104, 36, "#F2C94C", 9) + P("M -86 6 Q -98 -88 0 -94 Q 98 -88 86 6 Q 70 -46 10 -48 Q -50 -46 -86 6 Z", "#F2C94C", 9),
 "doc": P("M -84 -6 L -90 -50 Q -60 -112 0 -110 Q 64 -112 90 -50 L 84 -6 Q 60 -52 0 -54 Q -60 -52 -84 -6 Z", "#4A3A32", 9) + P("M -86 -40 Q 0 -72 86 -40", sw=13, st="#3A4056") + C(0, -72, 27, "#DDE6F2", 8) + C(0, -72, 9, K),
 "privat": R(-62, -190, 124, 120, "#23262F", 8, 9) + R(-62, -104, 124, 24, "#8E54A8", 0, 6) + E(0, -70, 104, 17, "#23262F", 9) + C(29, -8, 27, "none", 7, "#D9AE3F") + P("M 54 4 Q 72 40 60 84", sw=5, st="#D9AE3F"),
 "braut": P("M -92 60 Q -112 -92 0 -104 Q 112 -92 92 60 L 116 210 H 70 L 62 0 Q 40 -54 0 -54 Q -40 -54 -62 0 L -70 210 H -116 Z", "#FFFFFF", 9, ex='fill-opacity=".9"') + "".join(C(x, -92 + abs(x) * .3, 15, "#FF9FC0", 6) for x in (-52, -26, 0, 26, 52)),
 "cap": P("M -80 -28 Q -72 -112 20 -120 Q 92 -126 112 -40 L 84 -52 Q 74 -78 60 -84 L 82 -24 Q 0 -52 -80 -28 Z", "#6E8FE0", 9) + C(112, -32, 18, W_, 7),
}
def shirt(k):
    b = "M -30 -428 L 30 -428 L 64 -408 L 58 -232 L -58 -232 L -64 -408 Z"
    if k == "pj":
        return P(b, "#BFD4F7", 9) + "".join(P(f"M {x} -418 L {x * .95} -238", sw=7, st="#7F9FE0") for x in (-42, -21, 21, 42)) + "".join(C(0, y, 6, W_, 4) for y in (-380, -330, -280)) + P("M -28 -426 L 0 -394 L 28 -426", W_, 7) + P(b, "none", 9)
    if k == "cop": return P(b, "#2459B8", 9) + P("M -30 -428 L 0 -388 L 30 -428", "#9CC1F5", 7) + P("M 0 -388 l -9 22 l 9 60 l 9 -60 Z", K, 4) + P("M 26 -374 l 18 0 l 0 14 l -9 10 l -9 -10 Z", YEL, 4) + R(-60, -254, 120, 22, K, 4)
    if k == "hm": return P(b, "#4E7D8B", 9) + P("M -40 -426 V -330 H 40 V -426", sw=7) + R(-36, -320, 72, 66, "#5F93A3", 6, 6) + R(-60, -254, 120, 20, K, 4)
    if k == "robe": return P("M -30 -428 L 30 -428 L 64 -408 L 92 -160 L -92 -160 L -64 -408 Z", "#C98BE0", 9) + P("M -26 -426 L 8 -300 L 2 -162 M 26 -426 L -4 -320", sw=8) + P("M -76 -304 L 76 -304 L 78 -276 L -78 -276 Z", "#8E54A8", 7) + P("M -14 -278 l -16 60 M 0 -278 l 10 56", sw=11, st="#8E54A8")
    if k == "unter": return P("M -24 -428 Q 0 -390 24 -428 L 44 -424 L 56 -234 L -56 -234 L -44 -424 Z", W_, 9) + P("M -58 -254 H 58 L 72 -160 H 12 L 0 -200 L -12 -160 H -72 Z", "#FFE3EC", 9) + "".join(heart(x, y, .3) for x, y in ((-40, -186), (38, -190), (-14, -226), (22, -232)))
    if k == "hood": return P(b, "#5FB878", 9) + P("M -44 -424 Q 0 -380 44 -424", "#4A9862", 8) + P("M -10 -398 v 44 M 10 -398 v 44", W_, 6) + P("M -34 -300 H 34 L 42 -250 H -42 Z", "#4A9862", 6)
    if k == "kmama": return P("M -30 -428 L 30 -428 L 64 -408 L 84 -170 L -84 -170 L -64 -408 Z", "#5FB8B0", 9)
    if k == "opa": return P(b, "#A9764F", 9) + P("M -30 -428 L 0 -330 L 30 -428 M 0 -330 V -234", W_, 7) + "".join(C(12, y, 6, YEL, 4) for y in (-310, -275))
    if k == "kid": return P(b, "#5BC0FF", 9) + "".join(P(f"M {-61 + n} {-380 + n * 46} H {61 - n}", sw=12, st="#FFFFFF") for n in range(3)) + P(b, "none", 9)
    if k == "ritter": return P(b, "#B9C2D0", 9) + P("M 0 -426 V -234 M -60 -330 Q 0 -300 60 -330", sw=7) + P("M -26 -400 H 26 V -360 Q 20 -330 0 -322 Q -20 -330 -26 -360 Z", "#2F7DF6", 7) + P("M 0 -398 V -328 M -22 -372 H 22", sw=7, st=W_) + R(-62, -254, 124, 22, "#7A828F", 4, 7)
    if k == "mfa": return P(b, "#8ED1C4", 9) + P("M -28 -426 L 0 -384 L 28 -426", W_, 7) + R(14, -360, 34, 22, W_, 3, 5)
    if k == "doc": return P("M -30 -428 L 30 -428 L 64 -408 L 78 -170 L -78 -170 L -64 -408 Z", W_, 9) + P("M -26 -426 L 0 -350 L 26 -426", "#9CC1F5", 7) + P("M 0 -350 V -172", sw=7) + P("M -34 -420 Q -44 -330 -6 -318 M 34 -420 Q 44 -340 30 -316", sw=9, st="#3A4056") + C(28, -304, 14, "#C9D0DC", 6) + R(-60, -262, 40, 44, "none", 4, 6)
    if k == "privat": return P(b, "#2B2F45", 9) + P("M -28 -426 L 0 -350 L 28 -426", W_, 7) + P("M -26 -408 L 0 -394 L 26 -408 V -380 L 0 -394 L -26 -380 Z", "#E5484D", 6) + P("M -40 -330 Q 0 -280 44 -330", sw=8, st="#D9AE3F")
    if k == "braut": return P("M -30 -428 L 30 -428 L 60 -408 L 56 -300 L 128 -60 H -128 L -56 -300 L -60 -408 Z", W_, 9) + P("M -56 -300 H 56", sw=12, st="#FF9FC0")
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
    col = {"pj": "#BFD4F7", "cop": "#2459B8", "oma": "#E58BB8", "hm": "#4E7D8B", "robe": "#C98BE0", "unter": "#FFFFFF", "hood": "#5FB878", "kmama": "#5FB8B0", "opa": "#A9764F", "kid": "#5BC0FF", "ritter": "#B9C2D0", "mfa": "#8ED1C4", "doc": "#FFFFFF", "privat": "#2B2F45", "braut": "#FFFFFF"}.get(top)
    lc = {"pj": "#BFD4F7", "cop": "#1B2B4D", "hm": "#4E7D8B", "hood": "#3D5A8A", "ritter": "#B9C2D0", "mfa": "#8ED1C4", "opa": "#6E5B4A", "privat": "#2B2F45", "doc": "#5B7DB1"}.get(top)
    kx = {"stand": (34, 26), "wide": (70, 40), "walk": (74, 10), "sit": (56, 60), "tip": (20, 44)}[legs]
    lg = "".join((P(f"M {a * 8} -236 L {a * kx[1]} -120 L {a * kx[0]} -10", sw=24) + (P(f"M {a * 8} -236 L {a * kx[1]} -120 L {a * kx[0]} -34", sw=36) + P(f"M {a * 8} -236 L {a * kx[1]} -120 L {a * kx[0]} -36", sw=20, st=lc) if lc else "") + P(f"M {a * kx[0]} -8 h {a * 26}", sw=22, st="#C58AE0" if top in ("pj", "robe", "unter") else K)) for a in (-1, 1))
    if legs == "sit": lg = "".join(P(f"M {a * 8} -240 L {a * 62} -214 L {a * 58} -92", sw=36 if lc else 24) + (P(f"M {a * 8} -240 L {a * 62} -214 L {a * 58} -94", sw=20, st=lc) if lc else "") + P(f"M {a * 58} -90 h {a * 26}", sw=22, st="#C58AE0" if top == "robe" else K) for a in (-1, 1))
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

def hund(i, x, y, s_=1, mic=False):
    f = "#C98F5B"; sh = "#A66E47"
    head = P("M -30 -20 Q -64 40 -40 92 Q -14 70 4 20 Z", sh, 9) + P("M -40 10 Q -46 -60 20 -72 L 128 -150 Q 160 -150 150 -112 L 104 -56 L 156 -84 Q 176 -70 156 -50 L 84 6 Q 30 60 -40 10 Z", f, 10) + C(146, -138, 17, K) + P("M 14 -30 q 18 -20 36 -10", sw=9) + P("M 106 -58 L 88 -20", sw=7) + P("M -34 8 Q -86 50 -66 116 Q -20 100 -4 34 Z", sh, 9)
    return T(E(0, 2, 170, 20, "#000", ex='opacity=".25"') + G(i + "-t", P("M -120 -40 Q -210 -60 -190 -150", sw=30) + P("M -120 -40 Q -210 -60 -190 -150", sw=14, st=f)) + P("M -150 -10 Q -160 -190 -20 -250 L 70 -250 Q 110 -140 90 -10 Z", f, 10) + E(-70, -70, 88, 66, f, 10) + P("M 40 -170 V -12 h 44 M -90 -8 h 70", sw=11) + P("M -26 -246 L 84 -246", sw=30) + P("M -26 -246 L 84 -246", sw=14, st=RED) + C(40, -218, 15, YEL, 6) + G(i + "-h", f'<g transform="translate(26,-300)">{head}</g>'), x, y, s_)
micro = P("M 0 0 V 470", sw=16) + E(0, 478, 90, 18, K) + R(-26, -60, 52, 90, "#5B6276", 14, 9) + C(0, -84, 48, "#C9D0DC", 10) + P("M -40 -100 H 40 M -46 -78 H 46 M -20 -126 V -42 M 20 -126 V -42", sw=4)

def sofa(x, y, s=1, col="#D9695F"):
    d = "#B5493F"
    return T(E(0, 6, 380, 24, "#000", ex='opacity=".22"') + R(-300, -330, 600, 250, col, 46, 10) + P("M 0 -320 V -150", sw=7, st=d) + R(-290, -170, 285, 110, "#E57F74", 24, 9) + R(5, -170, 285, 110, "#E57F74", 24, 9) + R(-360, -230, 96, 200, col, 34, 10) + R(264, -230, 96, 200, col, 34, 10) + R(-300, -70, 600, 44, d, 10, 9) + R(-290, -28, 30, 28, K, 4) + R(260, -28, 30, 28, K, 4), x, y, s)
def uhr(i, x, y, r=150, h=4, m=0):
    """Wanduhr; Zeiger-Gruppen i-h / i-m drehen um (0,0)"""
    return T(C(0, 0, r, "#FFFDF6", 13) + C(0, 0, r - 12, "none", 5, "#D9804F") + "".join(P(f"M {(r - 26) * math.sin(math.radians(30 * k)):.1f} {-(r - 26) * math.cos(math.radians(30 * k)):.1f} L {(r - (48 if k % 3 == 0 else 38)) * math.sin(math.radians(30 * k)):.1f} {-(r - (48 if k % 3 == 0 else 38)) * math.cos(math.radians(30 * k)):.1f}", sw=10 if k % 3 == 0 else 6) for k in range(12)) + G(i + "-h", P(f"M 0 0 L {r * .48 * math.sin(math.radians(30 * h + m / 2)):.1f} {-r * .48 * math.cos(math.radians(30 * h + m / 2)):.1f}", sw=15)) + G(i + "-m", P(f"M 0 0 L {r * .7 * math.sin(math.radians(6 * m)):.1f} {-r * .7 * math.cos(math.radians(6 * m)):.1f}", sw=9, st=RED)) + C(0, 0, 13, K), x, y)
def bild(x, y, w=200, h=150): return R(x, y, w, h, "#F2ECE0", 4, 9) + P(f"M {x + 14} {y + h - 14} L {x + w * .35} {y + h * .4} L {x + w * .55} {y + h * .68} L {x + w * .7} {y + h * .5} L {x + w - 14} {y + h - 14} Z", "#79B98A", 5) + C(x + w * .78, y + h * .28, 13, YEL)
def wohnz(pid="w", h=4, licht=True, sofa_=True):
    """Wohnzimmer der Eltern: warme Tapete, Fenster, Uhr, Bild, Stehlampe, Sofa, Dielen"""
    o = R(-200, -200, 1480, 1500, grad("wwz", (0, "#E8A06B"), (1, "#F6CB92"))) + "".join(R(x, -200, 46, 1400, "#fff", ex='opacity=".1"') for x in range(-150, 1200, 110)) + window(90, 330, 250, 320) + uhr(pid + "-u", 560, 420, 100, h) + bild(740, 340, 220, 170) + floor(1130)
    o += E(540, 1350, 500, 90, "#5B8FA8", 8) + E(540, 1350, 420, 66, "none", 6, "#CFE6F0") + lamp(985, 1180, 1.05)
    return o + (sofa(540, 1240, 1.15) if sofa_ else "") + ("" if licht else R(-200, -200, 1480, 2400, "#0A0E28", ex='opacity=".66"'))
def dunkel(o=.6): return R(-200, -200, 1480, 2400, "#0A0E28", ex=f'opacity="{o}"')
def glow(x, y, a=250, b=400): return E(x, y, a, b, rad("glw", (0, "#DDE6FF", .8), (1, "#DDE6FF", 0)))
def telefon(inner, col="#23294A"): return R(-270, -480, 540, 960, K, 60) + R(-246, -456, 492, 912, col, 42) + R(-60, -440, 120, 26, K, 13) + inner
def schlappen(x, y, s=1, r=0): return T(P("M -90 20 Q -110 -30 -40 -44 Q 60 -60 100 -10 Q 116 24 80 30 H -70 Q -88 30 -90 20 Z", "#C58AE0", 9) + P("M -6 -50 Q 60 -96 104 -10 Q 60 -26 6 -14 Z", "#A566C4", 9) + C(54, -52, 20, W_, 6), x, y, s, r)

def bart(l=300, w=70, col="#F4F6FA"):
    """Gewellter, spitz zulaufender Bart mit Schnauzer (Kopfmitte 0/0, r=78); l = Länge unter dem Kinn"""
    dk = {"#7A5236": "#5A3A24", "#9A8472": "#74604F"}.get(col, "#B9C0CE"); n = max(2, round(l / 85)); y0, y1 = 70, 90 + l
    hw = lambda t: w * (1 - t) ** .75 + 9 * (1 - t); cx = lambda t: 16 * math.sin(t * 5.2) * min(1, l / 300) * t
    P_ = [(k_ / n, y0 + (y1 - y0) * k_ / n) for k_ in range(n + 1)]
    d = f"M -77 2 Q -86 46 {-hw(0) - 6:.0f} {y0}"
    for (t0, a), (t1, b) in zip(P_, P_[1:]): m = (t0 + t1) / 2; d += f" Q {cx(m) - hw(m) - 20 * (1 - m):.0f} {(a + b) / 2:.0f} {cx(t1) - hw(t1):.0f} {b:.0f}"
    for (t1, b), (t0, a) in zip(P_[::-1], P_[::-1][1:]): m = (t0 + t1) / 2; d += f" Q {cx(m) + hw(m) + 20 * (1 - m):.0f} {(a + b) / 2:.0f} {(cx(t0) + hw(t0)) if t0 else hw(0) + 6:.0f} {a:.0f}"
    d += " Q 86 46 77 2 Q 60 26 30 20 L -30 20 Q -60 26 -77 2 Z"
    st = "".join(f'<path d="M {x} 96 ' + " ".join(f"Q {x * (1 - (t0 + t1) / 2) + cx((t0 + t1) / 2) + (9 if q_ % 2 else -9):.0f} {(a + b) / 2:.0f} {x * (1 - t1) + cx(t1):.0f} {b - 14:.0f}" for q_, ((t0, a), (t1, b)) in enumerate(zip(P_, P_[1:-1]))) + f'" fill="none" stroke="{dk}" stroke-width="5" stroke-linecap="round"/>' for x in (-34, 0, 34))
    return P(d, col, 10) + st + E(0, 44, 17, 11, K) + P("M 0 24 Q -26 8 -46 22 Q -60 32 -72 22 Q -62 56 -30 48 Q -8 44 0 32 Q 8 44 30 48 Q 62 56 72 22 Q 60 32 46 22 Q 26 8 0 24 Z", col, 8)
def stuhl(x, y, s=1, col="#4F9BD9", nr=None):
    return T(E(0, 4, 104, 13, "#000", ex='opacity=".2"') + P("M -62 0 V -150 M 62 0 V -150", sw=15) + P("M -62 0 V -150 M 62 0 V -150", sw=5, st="#AEB8C9") + R(-84, -372, 168, 190, col, 30, 9) + R(-96, -176, 192, 40, col, 16, 9) + (C(0, -278, 40, W_, 7) + TX(0, -262, nr, 46) if nr else ""), x, y, s)
def sitz(i, x, y, s, **k):
    """Figur sitzt auf Stuhl, der auf Boden y steht"""
    nr = k.pop("nr", None); col = k.pop("col", "#4F9BD9"); return stuhl(x, y, s, col, nr) + fig(i, x, y + 76 * s, s, legs="sit", shadow=False, **k)
def knochen(d, w=30): return P(d, sw=w) + P(d, sw=w - 15, st="#FFFDF2")
def skelett(i, x, y, s=1, L=((14, 4)), Rr=(14, 4)):
    """Sitzendes Skelett (freundlich), gleiche Maße wie fig(legs='sit')"""
    def ar(sd, a1, a2):
        p = lambda X, Y, a, l: (X + sd * l * math.sin(math.radians(a)), Y + l * math.cos(math.radians(a)))
        e_ = p(sd * 54, -396, a1, 98); h_ = p(*e_, a2, 98)
        return G(f"{i}-a{'L' if sd < 0 else 'R'}", knochen(f"M {sd * 54} -396 L {e_[0]:.1f} {e_[1]:.1f}") + knochen(f"M {e_[0]:.1f} {e_[1]:.1f} L {h_[0]:.1f} {h_[1]:.1f}") + C(round(h_[0], 1), round(h_[1], 1), 18, "#FFFDF2", 8))
    kopf = C(0, -8, 78, "#FFFDF2", 11) + P("M -44 48 H 44 V 88 Q 0 104 -44 88 Z", "#FFFDF2", 9) + P("M -22 62 V 92 M 0 62 V 96 M 22 62 V 92", sw=6) + E(-29, -8, 22, 25, K) + E(29, -8, 22, 25, K) + P("M 0 22 L -10 40 H 10 Z", K, 4)
    b = knochen("M 0 -440 V -250") + "".join(knochen(f"M -{w} {yy} Q 0 {yy + 26} {w} {yy}", 26) for w, yy in ((56, -404), (52, -364), (44, -324))) + P("M -52 -262 Q 0 -230 52 -262 L 36 -222 H -36 Z", "#FFFDF2", 9) + "".join(knochen(f"M {a * 18} -238 L {a * 62} -214") + knochen(f"M {a * 62} -214 L {a * 58} -96") + P(f"M {a * 58} -88 h {a * 26}", "none", 26) + P(f"M {a * 58} -88 h {a * 26}", "none", 12, "#FFFDF2") for a in (-1, 1))
    return T(G(i, b + ar(-1, *L) + ar(1, *Rr) + G(i + "-h", f'<g transform="translate(0,-526)">{kopf}</g>')), x, y, s)
def netz(x, y, s=1, flip=False): return T("".join(P(f"M 0 0 L {260 * math.cos(math.radians(a)):.0f} {260 * math.sin(math.radians(a)):.0f}", sw=4, st="#F4F6FA") for a in (0, 22, 45, 68, 90)) + "".join(P("M " + " Q ".join([f"{r_} 0"] + [f"{r_ * .86 * math.cos(math.radians(a - 11)):.0f} {r_ * .86 * math.sin(math.radians(a - 11)):.0f} {r_ * math.cos(math.radians(a)):.0f} {r_ * math.sin(math.radians(a)):.0f}" for a in (22, 45, 68, 90)]), sw=4, st="#F4F6FA") for r_ in (70, 130, 190, 245)), x, y, s, 0, flip)
def jahreszeit(x, y, w, h, z):
    """Fenster mit Winter / Sommer"""
    r = random.Random(4); wi = z == "winter"
    o = R(x, y, w, h, grad("jz" + z, (0, "#8FA8CC"), (1, "#D9E4F2")) if wi else grad("jz" + z, (0, "#5BB8F5"), (1, "#C9ECFB")))
    o += E(x + w / 2, y + h * 1.02, w * .75, h * .24, "#F4F8FF" if wi else "#7CC46A", 7)
    o = f'<clipPath id="cp{z}{int(x)}{int(y)}{int(h)}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#cp{z}{int(x)}{int(y)}{int(h)})">' + o + P(f"M {x + w * .3} {y + h} V {y + h * .5}", sw=17, st="#6E4329") + ("".join(P(f"M {x + w * .3} {y + h * .6} L {x + w * .3 + dx} {y + h * .6 - dy}", sw=8, st="#6E4329") for dx, dy in ((-46, 60), (50, 66), (6, 90))) + "".join(C(x + r.randint(5, int(w) - 5), y + r.randint(5, int(h) - 5), r.choice((5, 7, 9)), W_) for _ in range(34)) if wi else C(x + w * .3, y + h * .42, w * .2, "#57B86E", 7) + C(x + w * .78, y + h * .2, 38, "#FFD65C", 6)) + "</g>"
    return o + R(x, y, w, h, "none", 4, 16, "#F2ECE0") + R(x - 8, y - 8, w + 16, h + 16, "none", 6, 7) + R(x + 8, y + 8, w - 16, h - 16, "none", 2, 5) + P(f"M {x + w / 2} {y + 8} V {y + h - 8}", sw=14, st="#F2ECE0") + R(x - 28, y + h + 8, w + 56, 24, "#F2ECE0", 6, 7)
def praxis(fenster="", tuer=True, plakat=True):
    """Wartezimmer: Mint-Wand, Tür ARZT, Plakate, Uhr, Linoleum"""
    o = R(-200, -200, 1480, 1500, grad("prx", (0, "#A8D8CC"), (1, "#D3EDE4"))) + R(-200, 860, 1480, 400, "#8CC5B6") + P("M -200 860 H 1300", sw=8) + floor(1190, "#D9D4C6", "#B4AE9E")
    if tuer: o += R(790, 420, 250, 770, "#F2ECE0", 4, 11) + R(812, 446, 206, 744, "#C98B5E", 4, 8) + R(842, 500, 146, 70, W_, 6, 6) + TX(915, 551, "ARZT", 46) + C(840, 830, 14, YEL, 6)
    if plakat: o += R(70, 330, 210, 270, W_, 4, 8) + TX(175, 392, "HUSTEN?", 42, RED) + C(175, 470, 46, "#FFE3C2", 7) + P("M 150 462 h 14 M 186 462 h 14 M 164 488 q 12 -12 24 0", sw=6) + TX(175, 572, "PECH.", 44)
    return o + fenster
