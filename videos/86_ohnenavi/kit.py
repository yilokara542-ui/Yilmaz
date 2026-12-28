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
    w = len(t) * s * .65 + 70 + ex; h = s * 1.9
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
# ---------- Video 86: Autos, Tiere, Landschaften ----------
def auto_v(i, fahrer, beif="", hinten="", col=("#F0665C", "#C93E3A"), kz="BA BA 1"):
    """Familienauto von vorn, (0,0) = Boden Mitte, Breite 900, Höhe 900. fahrer/beif/hinten = fertige fig()-Stücke in Autokoordinaten"""
    g_ = grad("av" + col[0][1:], (0, col[0]), (1, col[1])); sch = "-272,-866 272,-866 350,-486 -350,-486"
    o = E(0, 6, 470, 34, "#000", ex='opacity=".28"') + "".join(R(x, -130, 116, 134, "#1B1D24", 22, 10) for x in (-410, 294)) + P("M -440 -480 L -330 -880 Q -318 -924 -266 -926 H 266 Q 318 -924 330 -880 L 440 -480 Z", g_, 13)
    o += f'<clipPath id="{i}-cp"><polygon points="{sch}"/></clipPath><polygon points="{sch}" fill="#C9E6F2"/><g clip-path="url(#{i}-cp)">' + R(-330, -690, 660, 300, "#7A8296", 40, 8) + hinten + R(-360, -592, 720, 250, "#4A5268", 26, 9) + "".join(R(x - 74, -640, 148, 260, "#5B6276", 34, 8) for x in (-165, 165)) + beif + fahrer + P("M -250 -900 L -330 -480 M -190 -900 L -270 -480", sw=26, st=W_, ex='opacity=".25"') + f'</g><polygon points="{sch}" fill="none" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>'
    o += P("M 74 -486 Q 80 -560 165 -562 Q 250 -560 256 -486", sw=26) + C(0, -850, 15, "#3FAF6B", 5)
    o += "".join(P(f"M {a * 372} -530 l {a * 70} -34 q {a * 60} 0 {a * 60} 50 q 0 40 {a * -60} 36 l {a * -50} -14 Z", g_, 10) for a in (-1, 1))
    o += P("M -440 -486 H 440 Q 470 -430 474 -350 H -474 Q -470 -430 -440 -486 Z", g_, 13) + P("M -250 -480 L -300 -356 M 250 -480 L 300 -356", sw=6, ex='opacity=".5"') + P("M -474 -356 H 474 Q 486 -240 466 -120 Q 460 -90 420 -90 H -420 Q -460 -90 -466 -120 Q -486 -240 -474 -356 Z", g_, 13)
    o += "".join(E(x, -270, 88, 66, "#F4F7FC", 11) + E(x, -270, 48, 44, "#DDE6F2", 7) + E(x - 16, -286, 14, 10, W_) for x in (-350, 350)) + R(-170, -330, 340, 84, "#23262F", 24, 9) + P("M -140 -302 H 140 M -140 -274 H 140", sw=7, st="#8D95AA")
    return o + R(-150, -206, 300, 78, W_, 10, 8) + R(-150, -206, 38, 78, "#1E4FA8", 8, 6) + TX(20, -148, kz, 56) + "".join(C(x, -160, 22, "#FFF3C4", 7) for x in (-330, 330))
def insasse(i, x, moods, hair="", top="", s_=.95, y=-190, **k): return fig(i, x, y, s_, moods, hair, top, shadow=False, **k)
def auto_s(i, fahrer=("papa", "smug"), hinten=("", "smile"), col=("#F0665C", "#C93E3A"), koffer=True, extra="", dreck=False):
    """Familienauto von der Seite, fährt nach rechts. Räder: i-w1/i-w2"""
    g_ = grad("as" + col[0][1:], (0, col[0]), (1, col[1])); w1 = "-282,-318 -238,-446 -62,-446 -62,-318"; w2 = "-30,-318 -30,-446 112,-446 206,-318"
    kopf = lambda j, x, h, m: T(G(f"{i}-k{j}", face(m) + HAIR.get(h, "")), x, -366, .62)
    rad_ = lambda x, k_: T(G(f"{i}-w{k_}", C(0, 0, 80, "#1B1D24", 10) + C(0, 0, 42, "#D9DEE8", 7) + "".join(P(f"M 0 0 L {36 * math.cos(v):.1f} {36 * math.sin(v):.1f}", sw=7) for v in (0, 1.257, 2.513, 3.77, 5.027))), x, -80)
    o = E(0, 4, 460, 26, "#000", ex='opacity=".26"')
    if koffer: o += R(-230, -560, 150, 84, "#5B8DEF", 12, 9) + R(-186, -580, 62, 22, "none", 6, 8) + R(-66, -590, 130, 114, "#F4C23E", 12, 9) + R(-30, -612, 58, 24, "none", 6, 8) + P("M -260 -476 H 110", sw=12)
    o += P("M -430 -110 V -262 Q -424 -304 -366 -310 L -304 -450 Q -286 -484 -236 -484 H 116 Q 158 -484 184 -450 L 286 -316 L 392 -294 Q 438 -282 438 -230 V -110 Z", g_, 13)
    o += f'<clipPath id="{i}-c1"><polygon points="{w1}"/><polygon points="{w2}"/></clipPath><polygon points="{w1}" fill="#C9E6F2"/><polygon points="{w2}" fill="#C9E6F2"/><g clip-path="url(#{i}-c1)">' + kopf(1, -160, *hinten) + kopf(2, 70, *fahrer) + "</g>" + "".join(f'<polygon points="{w}" fill="none" stroke="{K}" stroke-width="10" stroke-linejoin="round"/>' for w in (w1, w2))
    o += P("M -46 -316 V -120 M -46 -230 h -40 M 180 -230 h -40", sw=7) + P("M -430 -190 H 438", sw=5, ex='opacity=".4"') + P("M 392 -270 Q 436 -262 434 -214 H 388 Z", "#FFF3C4", 8) + R(-436, -262, 30, 62, "#C8344A", 6, 7)
    if dreck: o += "".join(E(x, y, a, b, "#6E4E32") for x, y, a, b in ((-340, -140, 70, 26), (-120, -130, 90, 22), (120, -150, 60, 30), (340, -130, 74, 24), (-20, -210, 34, 16), (300, -240, 30, 18))) + P("M 210 -420 l 40 -30 l -10 44 Z", "#7FBF5A", 6)
    return o + extra + rad_(-262, 1) + rad_(278, 2)
def navi(txt="LINKS", pf="M 60 70 V 0 Q 60 -40 20 -40 H -50 M -10 -80 L -56 -40 L -10 0"):
    return P("M 0 170 V 230", sw=30) + E(0, 240, 90, 20, "#23262F", 7) + R(-260, -180, 520, 360, "#23262F", 34, 12) + R(-228, -148, 456, 296, grad("nav", (0, "#2F6B4A"), (1, "#3F8F5F")), 14, 6) + P("M -228 60 L 40 20 L 228 90 M 40 20 L 90 -148 M -90 148 L -40 34", sw=26, st="#DDE6D8") + T(P(pf, sw=52) + P(pf, sw=28, st="#5BC0FF"), 0, -10, 1.0) + R(-228, 88, 456, 60, "#15161B", 0) + TX(0, 134, txt, 50, W_)
def pinguin(i, x, y, s=1, lacht=False):
    kopf = C(0, 0, 92, "#23262F", 11) + P("M 0 -8 Q -30 -56 -62 -14 Q -70 50 0 66 Q 70 50 62 -14 Q 30 -56 0 -8 Z", W_, 0) + ((P("M -46 -4 Q -32 -24 -18 -4 M 18 -4 Q 32 -24 46 -4", sw=8) + P("M -26 16 H 26 L 0 34 Z", "#FF9F43", 7) + P("M -22 38 Q 0 74 22 38 Z", K, 6)) if lacht else (C(-28, -4, 9, K) + C(28, -4, 9, K) + P("M -26 18 H 26 L 0 44 Z", "#FF9F43", 7)))
    fl = lambda a: G(f"{i}-f{'L' if a < 0 else 'R'}", P(f"M {a * 96} -300 Q {a * 190} -220 {a * 150} -110 Q {a * 100} -150 {a * 96} -300 Z", "#23262F", 10))
    return T(E(0, 4, 130, 18, "#000", ex='opacity=".2"') + G(i, "".join(E(a * 50, -8, 52, 18, "#FF9F43", 8) for a in (-1, 1)) + fl(-1) + fl(1) + P("M -110 -40 Q -130 -330 0 -340 Q 130 -330 110 -40 Q 60 0 0 0 Q -60 0 -110 -40 Z", "#23262F", 11) + E(0, -146, 80, 138, W_) + G(i + "-h", f'<g transform="translate(0,-390)">{kopf}</g>')), x, y, s)
def kuh(i, x, y, s=1):
    return T(E(0, 4, 210, 20, "#000", ex='opacity=".2"') + "".join(P(f"M {q_} -150 V -8", sw=46) + P(f"M {q_} -150 V -14", sw=28, st=W_) for q_ in (-130, -60, 70)) + E(-20, -230, 210, 116, W_, 11) + P("M -160 -290 q 60 -50 100 0 q 10 60 -50 60 q -60 0 -50 -60 Z M 20 -200 q 50 -30 90 10 q 0 60 -50 50 q -50 -10 -40 -60 Z", K, 0) + P("M -228 -250 Q -290 -200 -262 -120", sw=12) + C(-262, -112, 16, K) + G(i + "-a", P("M 120 -180 L 210 -250 L 220 -350", sw=46) + P("M 120 -180 L 210 -250 L 220 -346", sw=28, st=W_) + E(220, -362, 24, 18, "#5B4636", 8)) + G(i + "-h", f'<g transform="translate(150,-390)">' + P("M -56 -66 L -76 -116 M 56 -66 L 76 -116", sw=22) + P("M -56 -66 L -76 -116 M 56 -66 L 76 -116", sw=9, st="#F2ECE0") + E(-96, -28, 40, 20, K) + E(96, -28, 40, 20, K) + P("M -72 -70 H 72 L 58 30 Q 0 60 -58 30 Z", W_, 10) + E(0, 42, 74, 44, "#FFB3C1", 10) + C(-24, 40, 8, K) + C(24, 40, 8, K) + C(-30, -24, 17, W_, 6) + C(30, -24, 17, W_, 6) + C(-28, -24, 6, K) + C(32, -24, 6, K) + "</g>"), x, y, s)
def kamel(i, x, y, s=1):
    f = "#D9A85F"; return T(E(0, 4, 250, 22, "#000", ex='opacity=".2"') + "".join(P(f"M {q_} -220 V -10", sw=40) + P(f"M {q_} -220 V -14", sw=22, st=f) for q_ in (-150, -90, 60, 120)) + P("M -200 -230 Q -210 -340 -130 -350 Q -100 -470 -40 -360 Q 0 -350 20 -360 Q 70 -470 120 -350 Q 190 -330 190 -230 Q 0 -160 -200 -230 Z", f, 11) + P("M 160 -290 Q 290 -260 270 -470", sw=86) + P("M 160 -290 Q 290 -260 270 -470", sw=64, st=f) + G(i + "-h", f'<g transform="translate(290,-520)">' + E(-36, -54, 18, 28, f, 8) + P("M -60 -50 Q 0 -90 60 -40 L 150 0 Q 170 50 110 60 L -20 60 Q -70 40 -60 -50 Z", f, 11) + P("M 10 -26 h 44", sw=9) + C(34, -12, 8, K) + C(142, 10, 6, K) + P("M 96 42 Q 124 28 148 40", sw=8) + "</g>"), x, y, s)
def affe(m=0): # Kopf, Mitte 0/0
    return E(-88, 0, 32, 36, "#7A5236", 10) + E(88, 0, 32, 36, "#7A5236", 10) + E(-88, 0, 15, 18, "#E8B878") + E(88, 0, 15, 18, "#E8B878") + C(0, 0, 84, "#7A5236", 11) + P("M 0 -40 Q -30 -64 -56 -30 Q -66 0 -48 16 Q -70 62 0 66 Q 70 62 48 16 Q 66 0 56 -30 Q 30 -64 0 -40 Z", "#E8B878", 0) + R(-56, -30, 50, 30, K, 8) + R(6, -30, 50, 30, K, 8) + P("M -8 -20 H 8", sw=8) + P("M -30 32 Q 0 54 30 32", sw=9) + C(-8, 16, 4, K) + C(8, 16, 4, K)
def wal(i, x, y, s=1):
    return T(G(i + "-s", P("M 150 -360 Q 150 -480 80 -500 M 150 -360 Q 150 -480 220 -500 M 150 -360 V -520", sw=22, st="#8CD0F5")) + P("M -520 -60 Q -480 -320 0 -330 Q 420 -330 500 -60 Q 520 60 400 90 H -340 Q -560 60 -520 -60 Z", grad("wal", (0, "#5B8DBF"), (1, "#3A6494")), 13) + P("M 490 -20 Q 460 90 400 90 H -340 Q -440 84 -490 30 Q 0 90 490 -20 Z", "#DDE9F5", 9) + P("M -500 -120 Q -640 -160 -660 -300 Q -580 -280 -540 -220 Q -540 -300 -480 -350 Q -420 -260 -440 -190", "#4A7AAD", 12) + C(350, -120, 17, K) + P("M 300 0 Q 380 20 450 -40", sw=10) + P("M 60 -20 Q 40 110 -80 140 Q -60 40 -40 -10 Z", "#4A7AAD", 11), x, y, s)
def alien(i, x, y, s=1, tool=""):
    f = "#8FD97F"; return T(E(0, 4, 90, 14, "#000", ex='opacity=".25"') + G(i, P("M 0 -200 L -46 -10 h -26 M 0 -200 L 46 -10 h 26", sw=36) + P("M 0 -200 L -46 -10 h -26 M 0 -200 L 46 -10 h 26", sw=18, st=f) + P("M 0 -330 V -180", sw=70) + P("M 0 -330 V -180", sw=50, st=f) + P("M -20 -300 L -120 -240 L -170 -330", sw=34) + P("M -20 -300 L -120 -240 L -170 -330", sw=17, st=f) + P("M 20 -300 L 130 -240 L 180 -300", sw=34) + P("M 20 -300 L 130 -240 L 180 -300", sw=17, st=f) + (T(tool, -180, -400) if tool else "") + G(i + "-h", P("M 0 -330 Q -130 -400 -130 -500 Q -120 -620 0 -620 Q 120 -620 130 -500 Q 130 -400 0 -330 Z", f, 11) + E(-54, -486, 34, 50, K, ex='transform="rotate(18 -54 -486)"') + E(54, -486, 34, 50, K, ex='transform="rotate(-18 54 -486)"') + C(-62, -506, 10, W_) + C(46, -506, 10, W_) + P("M -26 -392 Q 0 -374 26 -392", sw=8) + P("M -60 -606 L -90 -690 M 60 -606 L 90 -690", sw=13, st=f) + C(-92, -698, 17, YEL, 7) + C(92, -698, 17, YEL, 7))), x, y, s)
def land(i, art):
    """Landschaft mit scrollender Ebene i-bg. Bodenlinie der Straße: y≈1330"""
    r = random.Random(len(art) * 7 + 3); xs = range(-100, 3000, 1)
    if art == "strasse" or art == "feld":
        o = R(-200, -200, 1480, 1300, grad("ls1", (0, "#7FC4F5"), (1, "#D5EEFB"))) + clouds(200, 260, 1.4) + clouds(850, 180, 1.1) + E(200, 1010, 620, 240, "#A9D8A0") + E(950, 1010, 620, 280, "#8FCB8A") + R(-200, 960, 1480, 1200, "#7FBF6A", 0, 8)
        bg = "".join(T(P("M 0 0 V -110", sw=30) + P("M 0 0 V -110", sw=16, st="#7A5236") + C(0, -190, 96, "#4FAF63", 9) + C(-30, -216, 26, "#7FD494", ex='opacity=".6"'), x, 1090 + (x % 3) * 14, .9 + (x % 4) * .1) for x in range(-60, 3000, 330)) + "".join(R(x, 1050, 18, 90, "#F2ECE0", 4, 6) for x in range(-150, 3000, 120)) + P("M -200 1080 H 3000", sw=8)
        if art == "strasse": return o + G(i + "-bg", bg) + R(-200, 1160, 1480, 330, "#5B6276", 0, 9) + G(i + "-ln", "".join(R(x, 1400, 150, 18, W_, 4) for x in range(-200, 3000, 260))) + R(-200, 1490, 1480, 700, "#7FBF6A", 0, 8)
        return o + G(i + "-bg", bg + "".join(T(P("M 0 0 Q -14 -60 -6 -110 M 0 0 Q 6 -70 16 -120 M 0 0 Q 20 -40 36 -90", sw=9, st="#D9B23F"), x, 1240) for x in range(-150, 3000, 70))) + R(-200, 1230, 1480, 330, "#A67C52", 0, 9) + G(i + "-ln", "".join(E(x, 1360 + (x % 5) * 34, 60, 13, "#7E5B3A") for x in range(-200, 3000, 170))) + R(-200, 1550, 1480, 700, "#7FBF6A", 0, 8)
    if art == "wueste":
        kak = lambda x, y, s_: T(P("M 0 0 V -260 M 0 -110 H -74 V -190 M 0 -80 H 74 V -170", sw=62) + P("M 0 0 V -260 M 0 -110 H -74 V -190 M 0 -80 H 74 V -170", sw=42, st="#5FA85A"), x, y, s_)
        return R(-200, -200, 1480, 1400, grad("lw1", (0, "#F9A95B"), (1, "#FDE3A8"))) + C(820, 330, 110, "#FFE27A", 9) + C(820, 330, 250, rad("sng", (0, "#FFF3B0", .9), (1, "#FFF3B0", 0))) + P("M -200 1000 Q 100 820 420 980 T 1000 940 T 1400 980 V 1300 H -200 Z", "#EFBE6E", 8) + G(i + "-bg", "".join(kak(x, 1180, .8 + (x % 3) * .15) for x in range(60, 3000, 430)) + "".join(E(x, 1190, 60, 18, "#C98F4A", 6) for x in range(250, 3000, 520))) + R(-200, 1180, 1480, 1000, grad("lw2", (0, "#F2C878"), (1, "#DDA552")), 0, 8) + G(i + "-ln", "".join(P(f"M {x} {1280 + (x % 4) * 50} q 50 -18 100 0", sw=7, st="#C98F4A") for x in range(-200, 3000, 190)))
    if art == "dschungel":
        blatt = lambda x, y, s_, c: T("".join(P(f"M 0 0 Q {dx * .4} {dy - 60} {dx} {dy} Q {dx * .6} {dy + 60} 0 0 Z", c, 8) for dx, dy in ((-190, -60), (190, -60), (-130, -190), (130, -190), (0, -250))), x, y, s_)
        return R(-200, -200, 1480, 1500, grad("ld1", (0, "#2F7D4F"), (1, "#8FCB7A"))) + G(i + "-bg", "".join(P(f"M {x} 1220 Q {x + 40} 700 {x - 10} -100", sw=80) + P(f"M {x} 1220 Q {x + 40} 700 {x - 10} -100", sw=58, st="#7A5236") + P(f"M {x + 150} -100 Q {x + 210} 260 {x + 150} 520", sw=15, st="#1F5C38") for x in range(40, 3000, 360)) + "".join(blatt(x, 1200, .9 + (x % 3) * .2, ("#3F9A57", "#57B86E", "#2F8A4C")[(x // 90) % 3]) for x in range(-80, 3000, 210)) + "".join(blatt(x, -60, 1.3, "#1F6B3E").replace("<g transform", "<g transform") for x in range(-60, 3000, 300))) + R(-200, 1190, 1480, 1000, grad("ld2", (0, "#6E8F3F"), (1, "#3E5C2A")), 0, 9) + G(i + "-ln", "".join(E(x, 1290 + (x % 5) * 40, 50, 12, "#4A6B2E") for x in range(-200, 3000, 160)))
    if art == "meer":
        return R(-200, -200, 1480, 1300, grad("lm1", (0, "#5BB8F5"), (1, "#C9ECFB"))) + C(880, 260, 84, "#FFD65C", 9) + clouds(230, 300, 1.3) + clouds(620, 180, .9) + R(-200, 880, 1480, 1400, grad("lm2", (0, "#2F9BD9"), (1, "#1C5E9A")), 0, 9) + G(i + "-ln", "".join(P(f"M {x} {960 + (x % 7) * 70} q 40 -26 80 0 t 80 0", sw=10, st="#CFEBFA") for x in range(-200, 3000, 150)))
    if art == "eis":
        return R(-200, -200, 1480, 1400, grad("le1", (0, "#8FC4E8"), (1, "#E3F3FB"))) + G(i + "-bg", "".join(P(f"M {x} 1090 L {x + 120} {700 + (x % 3) * 60} L {x + 210} {820 + (x % 2) * 40} L {x + 320} {640 + (x % 5) * 30} L {x + 460} 1090 Z", "#CFE6F5", 10) + P(f"M {x + 120} {700 + (x % 3) * 60} l 20 180 M {x + 320} {640 + (x % 5) * 30} l 30 220", sw=6, st="#9CC4DE") for x in range(-160, 3000, 480))) + R(-200, 1080, 1480, 1100, grad("le2", (0, "#F4FAFE"), (1, "#C9E1F0")), 0, 9) + G(i + "-ln", "".join(P(f"M {x} {1180 + (x % 6) * 60} h 110", sw=8, st="#A9CDE3") for x in range(-200, 3000, 190))) + G(i + "-sn", "".join(C(r.randint(-60, 1140), r.randint(-60, 1700), r.choice((6, 8, 11)), W_) for _ in range(60)))
    if art == "mond":
        return R(-200, -200, 1480, 2400, grad("lo1", (0, "#0B0E22"), (1, "#232A52"))) + stars_bg(90, 1100) + T(C(0, 0, 130, "#4FA0E8", 11) + P("M -90 -60 Q -30 -110 10 -60 Q -20 -10 -70 -10 Z M 20 20 Q 80 0 90 50 Q 60 100 20 80 Z M -60 50 q 40 -10 40 30 q -20 20 -40 -30 Z", "#6CC08B", 6), 230, 330) + P("M -200 1080 Q 540 960 1280 1080 V 2200 H -200 Z", grad("lo2", (0, "#D9DCE6"), (1, "#9AA0B4")), 12) + "".join(E(x, y, a, b, "#B4B9C9", 7) for x, y, a, b in ((120, 1180, 90, 26), (900, 1160, 120, 30), (480, 1500, 150, 36), (980, 1420, 90, 24), (60, 1450, 80, 22)))
def dom(x, y, s=1):
    tur = lambda dx: R(dx - 70, -420, 140, 420, "#7A8292", 0, 10) + P(f"M {dx - 76} -416 L {dx} -760 L {dx + 76} -416 Z", "#8D95AA", 10) + P(f"M {dx} -760 V -810 M {dx - 16} -792 H {dx + 16}", sw=9) + "".join(P(f"M {dx - 22} {yy} V {yy - 60} Q {dx} {yy - 96} {dx + 22} {yy - 60} V {yy} Z", "#FFDB7A", 6) for yy in (-60, -200, -330))
    return T(R(-60, -330, 420, 330, "#8D95AA", 0, 10) + P("M -60 -330 L 150 -460 L 360 -330 Z", "#6E7686", 10) + "".join(P(f"M {a} -40 V -190 Q {a + 26} -236 {a + 52} -190 V -40 Z", "#FFDB7A", 6) for a in (130, 220, 300)) + tur(-150) + tur(0), x, y, s)
def baum_str(o="", hor=560):
    """Fahrt auf den Zuschauer zu: Straße in Perspektive hinter dem Auto"""
    r = random.Random(6)
    return R(-200, -200, 1480, 900, grad("ls1", (0, "#7FC4F5"), (1, "#D5EEFB"))) + clouds(180, 200, 1.3) + clouds(880, 140, 1.0) + R(-200, hor, 1480, 1700, "#7FBF6A", 0, 8) + f'<polygon points="470,{hor} 610,{hor} 1500,2100 -420,2100" fill="#5B6276" stroke="{K}" stroke-width="9"/><polygon points="534,{hor} 546,{hor} 590,2100 490,2100" fill="#FFFFFF" opacity=".85"/>' + "".join(T(P("M 0 0 V -110", sw=30) + P("M 0 0 V -110", sw=16, st="#7A5236") + C(0, -190, 96, "#4FAF63", 9), x, y, s_) for x, y, s_ in ((400, 600, .3), (680, 600, .3), (300, 680, .55), (790, 680, .55), (110, 830, 1.0), (980, 830, 1.0))) + o
