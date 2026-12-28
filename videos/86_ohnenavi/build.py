#!/usr/bin/env python3
"""Video 86 „Dein Vater kennt den Weg, ohne Navi“ – Look & Schnitt wie Referenz „Fahr rechts rüber“."""
import json, os, re, math, html, random
from kit import *
import kit
H = os.path.dirname(os.path.abspath(__file__)); WA = json.load(open(os.path.join(H, "assets/words.json")))
VO = WA[-1]["e"]; TOTAL = round(VO + 1.7, 2)
s = lambda t: next(w["s"] for w in WA if w["t"].startswith(t)); e = lambda t: next(w["e"] for w in WA if w["t"].startswith(t))
SC, TW, Q = [], [], []
def tw(sel, vars, t, dur=None, frm=None, ease="power2.out"):
    v = dict(vars); v["duration"] = dur if dur else .001; v["ease"] = ease
    if frm is not None: v["immediateRender"] = False; TW.append(f'tl.fromTo("{sel}",{json.dumps(frm)},{json.dumps(v)},{t:.3f});')
    else: TW.append(f'tl.to("{sel}",{json.dumps(v)},{t:.3f});')
def loop(sel, vars, t0, t1, d=.3, ease="sine.inOut"):
    n = max(1, int((t1 - t0) / d)); tw(sel, {**vars, "yoyo": True, "repeat": n}, t0, d, ease=ease)
def q(name, t, **k): Q.append(dict(n=name, t=round(t, 3), **k))
def pop(i, t, x, y, snd="pop"):
    tw(i, {"opacity": 1, "scale": 1, "svgOrigin": f"{x} {y}"}, t, .22, {"opacity": 0, "scale": .3, "svgOrigin": f"{x} {y}"}, "back.out(2.2)")
    if snd: q(snd, t)
def hide(i, t): tw(i, {"opacity": 0}, t)
def show(i, t): tw(i, {"opacity": 1}, t)
def face_to(f, a, b, t): hide(f"#{f}-f-{a}", t); show(f"#{f}-f-{b}", t)
def armrot(i, side, deg, t0, t1, d=.16, sx=52): loop(f"#{i}-a{side}", {"rotation": deg, "svgOrigin": f"{-sx if side == 'L' else sx} -396"}, t0, t1, d)
def bob(i, t0, t1, a=-14, d=.24): loop("#" + i, {"y": a}, t0, t1, d)
def nod(i, t0, t1, a=7, d=.24): loop(f"#{i}-h", {"rotation": a, "svgOrigin": "0 -450"}, t0, t1, d)
def beat(p, t0, t1, d=.21, cx=0):
    loop(f"#{p}-a", {"scale": 1.14, "svgOrigin": "0 -330"}, t0, t1, d); loop(f"#{p}-b", {"scale": 1.12, "svgOrigin": "0 -140"}, t0, t1, d)
def bulbs(p, t0, t1):
    for k in range(7): loop(f"#{p}-b{k}", {"opacity": .25}, t0 + (k % 2) * .2, t1, .2, "none")
def sc(i, t0, t1, inner, z0=1.0, z1=1.05, org="50% 48%", punch=True):
    SC.append((i, t0, t1, inner)); d = t1 - t0
    if punch: tw(f"#c-{i}", {"scale": z0}, t0, .16, {"scale": z0 * 1.07, "transformOrigin": org}); tw(f"#c-{i}", {"scale": z1}, t0 + .16, max(.1, d - .16), ease="none")
    else: tw(f"#c-{i}", {"scale": z1}, t0, d, {"scale": z0, "transformOrigin": org}, "none")
def shake(i, t, a=14, n=7): TW.append(f'tl.fromTo("#h-{i}",{{x:{-a},y:{a * .5}}},{{x:{a},y:{-a * .5},duration:.045,repeat:{n},yoyo:true,ease:"none",immediateRender:false}},{t:.3f});tl.set("#h-{i}",{{x:0,y:0}},{t + .045 * (n + 1) + .01:.3f});')
L = .06   # Schnitt etwas vor dem Wort

def nstreet(pid):
    o = R(-200, -200, 1480, 1300, grad("fsky", (0, "#10163A"), (1, "#33437E"))) + stars_bg() + moon(860, 230, 70) + clouds(230, 300, 1.2, "#4A5A9A", .8)
    r = random.Random(5); x = -60
    for k in range(6):
        w = 200; h = r.randint(380, 620); o += R(x, 1010 - h, w, h, r.choice(("#4A5288", "#5A4E86", "#3F4A78")), 0, 9) + "".join(R(x + 26 + c * 58, 1040 - h + q_ * 76, 34, 44, r.choice(("#FFDB7A", "#2A3158", "#FFDB7A")), 2, 5) for c in range(3) for q_ in range(int(h / 76) - 1)); x += w
    return o + R(-200, 1010, 1480, 60, "#8D95AA", 0, 8) + R(-200, 1070, 1480, 1200, grad("nrd", (0, "#4C5266"), (1, "#383D4E"))) + "".join(R(x, 1390, 150, 20, "#E9ECF5", 4) for x in range(-100, 1200, 260))
micro = P("M 0 0 V 470", sw=16) + E(0, 478, 90, 18, K) + R(-26, -60, 52, 90, "#5B6276", 14, 9) + C(0, -84, 48, "#C9D0DC", 10) + P("M -40 -100 H 40 M -46 -78 H 46 M -20 -126 V -42 M 20 -126 V -42", sw=4)

# ---------- Helfer ----------

def zwei(a_, b_): return s(a_) - L, s(b_) - L
def tafel(i, a, b, c1, c2, inner, lab, y=290, size=104, dt=.12, z1=1.05, snd="pop"):
    """Strahlen-Hintergrund + Schild"""
    sc(i, a, b, rays(c1, c2) + inner + G(f"{i}-lb", label(540, y, lab, size, YEL), 0), 1.0, z1); pop(f"#{i}-lb", a + dt, 540, y, snd)
def titel(pid, rows, ts, sc_):
    o = "".join(G(f"{pid}-t{k}", T(TX(0, 0, t, z, c, out=34), 540, y, 1, -3), 0) for k, (t, y, z, c) in enumerate(rows))
    for k, x in enumerate(ts): tw(f"#{pid}-t{k}", {"opacity": 1, "scale": 1}, x, .2, {"opacity": 0, "scale": 1.9, "transformOrigin": "50% 50%"}, "back.out(1.6)"); q("boom", x); shake(sc_, x + .05, 12, 5)
    return o
def tafel(i, a, b, c1, c2, inner, lab, y=290, size=104, dt=.12, z1=1.05, snd="pop"):
    """Strahlen-Hintergrund + Schild"""
    sc(i, a, b, rays(c1, c2) + inner + G(f"{i}-lb", label(540, y, lab, size, YEL), 0), 1.0, z1); pop(f"#{i}-lb", a + dt, 540, y, snd)
def titel(pid, rows, ts, sc_):
    o = "".join(G(f"{pid}-t{k}", T(TX(0, 0, t, z, c, out=34), 540, y, 1, -3), 0) for k, (t, y, z, c) in enumerate(rows))
    for k, x in enumerate(ts): tw(f"#{pid}-t{k}", {"opacity": 1, "scale": 1}, x, .2, {"opacity": 0, "scale": 1.9, "transformOrigin": "50% 50%"}, "back.out(1.6)"); q("boom", x); shake(sc_, x + .05, 12, 5)
    return o
N5 = [w["s"] for w in WA if w["t"].startswith("Nur 5 Minuten")]   # 3x derselbe Satz: Anfang, Mitte, Schluss

PA = dict(hair="papa", top="hm"); MA = dict(hair="mama", top="kmama")
def fam(i, pm, mm, dm, pex="", **k):
    """Familienauto von vorn mit Baba (rechts), Mama (links), Du hinten"""
    return auto_v(i, insasse(i + "p", 165, pm, L="hold", Rr="hold", head_ex=pex, **PA), insasse(i + "m", -165, mm, L="down", Rr="down", **MA), insasse(i + "d", 0, dm, s_=.72, y=-395), **k)
def fahrt(i, t0, t1, bg=-900, wo=True):
    """Seitenfahrt: Landschaft scrollt, Räder drehen, Auto wippt. IDs: i-bg, i-ln, i-a (Auto-Gruppe), i-c (auto_s)"""
    d = t1 - t0; tw(f"#{i}-bg", {"x": bg}, t0, d, ease="none") if wo else None; tw(f"#{i}-ln", {"x": bg * 1.5}, t0, d, ease="none")
    for k in (1, 2): tw(f"#{i}-c-w{k}", {"rotation": 420 * d, "svgOrigin": "0 0"}, t0, d, ease="none")
    loop(f"#{i}-a", {"y": -10}, t0, t1, .11)
def seite(i, x=540, y=1370, s_=1.0, **k): return G(f"{i}-a", T(auto_s(f"{i}-c", **k), x, y, s_))

# 1 HOOK
a, b = 0, s("Freu dich") - L
sc("hook", a, b, baum_str(T(G("h1", fam("h1", ("cool",), ("grim",), ("shock",))), 540, 1420, 1.06)) + titel("h1", (("OHNE", 270, 170, W_), ("NAVI!!", 450, 200, YEL)), (.02, .35), "hook"), 1.0, 1.08, "50% 55%")
loop("#h1", {"y": -9}, a, b, .1); nod("h1p", a, b, 5, .3); nod("h1m", a, b, 4, .2); q("engine", .05, d=b)
# 2 Freu dich
a, b = zwei("Freu dich", "Ihr wollt")
kof = R(-120, -190, 240, 190, "#5B8DEF", 16, 11) + R(-50, -224, 100, 36, "none", 10, 11) + P("M -70 -190 V 0 M 70 -190 V 0", sw=9) + heart(0, -96, .8, YEL)
tafel("aus", a, b, "#FFE9C7", "#FFDDA6", fig("d2", 480, 1340, 1.4, ("happy",), L="up", Rr="up") + T(kof, 820, 1340, 1.15), "FAMILIENAUSFLUG", 290, 84, .06); bob("d2", a, b, -24, .16); q("tada", a)
# 3 Köln
a, b = zwei("Ihr wollt", "2 Stunden")
karte = R(-460, -560, 920, 1120, "#F4EBD3", 14, 13) + P("M -150 -560 V 560 M 150 -560 V 560", sw=5, st="#D6C8A2") + "".join(E(x, y, a_, b_, "#BFDDA8") for x, y, a_, b_ in ((-300, -300, 120, 70), (260, 330, 130, 80), (-240, 380, 110, 60))) + P("M -460 60 Q -100 -40 60 120 T 460 60", sw=26, st="#8CD0F5") + P("M -290 420 Q -260 160 -60 120 T 210 -210", sw=16, st=RED, ex='stroke-dasharray="4 34"') + T(P("M -60 0 V -70 L 0 -120 L 60 -70 V 0 Z", "#F7C59F", 9) + R(-16, -44, 32, 44, "#8E5A3A", 0, 6), -290, 480) + T(dom(0, 0), 230, -180, .42) + TX(210, -90, "KÖLN", 84)
sc("koeln", a, b, R(-200, -200, 1480, 2400, grad("hol", (0, "#B98155"), (1, "#8E5D3B"))) + G("ka", T(karte, 540, 780, .98, -3)) + G("pin", P("M 0 0 Q -60 -80 -60 -130 A 60 60 0 1 1 60 -130 Q 60 -80 0 0 Z", RED, 11, ex='transform="translate(760,640)"') + C(760, 512, 24, W_, 7), 0), 1.0, 1.07, "62% 42%"); tw("#ka", {"y": 0}, a, .2, {"y": 500}); pop("#pin", s("Ihr wollt") + .45, 760, 640, "boom")
# 4 zwei Stunden
a, b = zwei("2 Stunden", "Das Navi")
sc("zwei", a, b, baum_str(T(G("h4", fam("h4", ("smug",), ("flat",), ("smile",))), 540, 1420, 1.06)) + G("b4", bubble(560, 250, "2 STUNDEN!", 128, 130), 0), 1.0, 1.06); pop("#b4", a + .1, 690, 330); loop("#h4", {"y": -8}, a, b, .1); nod("h4p", a, b, 6, .2); q("engine", a, d=b - a)
# 5 Navi links / 6 rechts
a, z, z2, b = s("Das Navi") - L, s("Baba fährt") - L, s("Der Satellit") - L, s("Mama will") - L
arm_ = R(-200, -200, 1480, 1300, grad("ls1", (0, "#7FC4F5"), (1, "#D5EEFB"))) + clouds(220, 240, 1.3) + clouds(860, 180, 1.0) + P("M -200 1000 Q 540 860 1280 1000 V 2200 H -200 Z", grad("arb", (0, "#4A5064"), (1, "#23262F")), 13) + "".join(R(x, 1240, 120, 70, "#15161B", 14, 8) + "".join(P(f"M {x + 18} {1258 + k * 17} h 84", sw=5, st="#5B6276") for k in range(3)) for x in (90, 870))
sc("links", a, z, arm_ + G("nv", T(navi(), 540, 760, 1.55)) + G("pl", P("M 0 0", sw=0)), 1.0, 1.07, "50% 40%"); q("ding", a + .1); q("ding", s("Das Navi") + .55); loop("#nv", {"rotation": 1.5, "svgOrigin": "540 1100"}, a, z, .12)
gab = R(-200, -200, 1480, 2400, "#7FBF6A") + "".join(C(x, y, 60, "#4FAF63", 9) for x, y in ((90, 1150), (160, 860), (960, 1180), (940, 1360), (540, 300), (470, 200), (640, 210), (60, 1420))) + P("M 540 2100 V 1000 Q 540 760 180 560 L -200 380 M 540 1000 Q 540 760 900 560 L 1280 380", sw=230) + P("M 540 2100 V 1000 Q 540 760 180 560 L -200 380 M 540 1000 Q 540 760 900 560 L 1280 380", sw=210, st="#5B6276") + P("M 540 2100 V 1040", sw=12, st=W_, ex='stroke-dasharray="60 40"')
schild = lambda x, t, c: P(f"M {x} 560 V 430", sw=20) + R(x - 170, 290, 340, 150, c, 12, 11) + TX(x, 392, t, 84, W_)
draufs = lambda i, c="#F0665C": G(i, R(-62, -120, 124, 240, c, 34, 11) + P("M -46 -50 Q 0 -80 46 -50 L 40 -8 H -40 Z", "#C9E6F2", 8) + R(-40, 54, 80, 34, "#C9E6F2", 8, 7) + R(-30, 0, 60, 44, "#5B8DEF", 6, 6))
sc("rechts", z, z2, gab + schild(215, "KÖLN", "#2459B8") + schild(865, "NICHTS", "#8E5A3A") + G("cm", draufs("cr")), 1.0, 1.05)
d = z2 - z; tw("#cm", {"x": 540, "y": 1000}, z, d * .4, {"x": 540, "y": 1500}, "none"); tw("#cm", {"x": 640, "y": 740}, z + d * .4, d * .22, ease="none"); tw("#cm", {"x": 960, "y": 520}, z + d * .62, d * .3, ease="none"); tw("#cr", {"rotation": 62, "svgOrigin": "0 0"}, z + d * .34, d * .3, {"rotation": 0, "svgOrigin": "0 0"}, "power1.inOut"); q("tires", z + d * .35)
# 7 Satellit
sat = R(-90, -80, 180, 160, "#C9D0DC", 16, 11) + "".join(R(x, -60, 210, 120, "#2F6BD0", 6, 10) + P(f"M {x + 70} -60 v 120 M {x + 140} -60 v 120 M {x} 0 h 210", sw=6) for x in (-330, 120)) + P("M 0 80 V 130", sw=14) + P("M -70 190 Q 0 90 70 190 Z", "#E9EDF5", 10) + C(0, 0, 32, YEL, 8)
sc("sat", z2, b, R(-200, -200, 1480, 2400, grad("lo1", (0, "#0B0E22"), (1, "#232A52"))) + stars_bg(90, 1500) + C(540, 1900, 820, "#4FA0E8", 14) + P("M 200 1240 Q 380 1140 520 1240 Q 560 1380 380 1420 Q 220 1380 200 1240 Z M 700 1300 Q 860 1220 960 1360 Q 900 1500 760 1440 Z", "#6CC08B", 9) + G("sa", T(sat, 540, 760, 1.25, -10)) + "".join(G(f"fq{k}", TX(x, y, "?", z_, YEL, out=22), 0) for k, (x, y, z_) in enumerate(((270, 500, 170), (800, 470, 210), (560, 420, 150)))) + G("ls", label(540, 230, "HÄ?", 150, W_), 0), 1.0, 1.06); loop("#sa", {"rotation": 14, "svgOrigin": "540 760"}, z2, b, .4); [pop(f"#fq{k}", z2 + .3 + k * .22, x, y - 50) for k, (x, y) in enumerate(((270, 500), (800, 470), (560, 420)))]; pop("#ls", z2 + .95, 540, 230); q("beep", z2 + .1); q("beep", z2 + .3)
# 8 Mama / 9 Radio
a, z, z2, z3, b = s("Mama will") - L, s("Baba macht") - L, s("Er kennt") - L, s("Ein Feldweg") - L, s("Der Bastard von Tr") - L
sc("mfrag", a, z, land("m8", "strasse") + fig("bau", 880, 1180, 1.0, ("smile",), "cap", "opa", "wave", "down") + seite("m8", 420, 1390, 1.0, hinten=("mama", "angry")) + G("b8", bubble(430, 480, "FRAG IHN!!", 112, -120), 0), 1.0, 1.06); fahrt("m8", a, z, -140); pop("#b8", a + .12, 300, 560); armrot("bau", "L", 24, a, z, .18); loop("#m8-c-k1", {"rotation": 10, "svgOrigin": "0 0"}, a, z, .1)
rad9 = R(-420, -260, 840, 520, "#23262F", 40, 14) + R(-370, -210, 740, 170, "#0C1512", 16, 7) + "".join(G(f"rb{k}", R(-340 + k * 70, -60 - 22 - k * 11, 48, 22 + k * 11, "#6BE585" if k < 6 else "#FF5A4D", 6), 0) for k in range(10)) + C(-250, 120, 86, "#5B6276", 11) + G("kn", C(150, 110, 118, "#C9D0DC", 13) + P("M 150 100 V 20", sw=18)) + "".join(R(x, 84, 60, 60, "#5B6276", 8, 7) for x in (-120, -40))
sc("radio", z, z2, R(-200, -200, 1480, 2400, grad("arb", (0, "#4A5064"), (1, "#23262F"))) + T(rad9, 540, 780, 1.1) + G("fg", P("M 1240 1500 L 900 1150 L 730 1010", sw=120) + P("M 1240 1500 L 900 1150", sw=96, st="#4E7D8B") + C(726, 1004, 74, K)) + G("nr", note(180, 380, 2.2, YEL) + note(560, 320, 1.8, "#FF8AD8") + note(840, 400, 2.4, "#6BE585")), 1.0, 1.06); tw("#kn", {"rotation": 210, "svgOrigin": "150 110"}, z + .1, z2 - z - .2, {"rotation": -60, "svgOrigin": "150 110"}, "none"); loop("#nr", {"y": -46}, z, z2, .13); loop("#fg", {"x": 16, "y": -12}, z, z2, .12)
for k in range(10): t = z + .08 + k * .085; show(f"#rb{k}", t); q("tick", t)
shake("radio", z + .55, 9, 12)
sc("abk", z2, z3, baum_str(T(G("h10", fam("h10", ("smug",), ("grim",), ("shock",))), 540, 1420, 1.06)) + G("b10", bubble(560, 250, "ABKÜRZUNG!", 118, 130), 0), 1.0, 1.08, "62% 55%"); pop("#b10", z2 + .2, 690, 330, "boom"); loop("#h10", {"y": -8}, z2, z3, .1); nod("h10p", z2, z3, 7, .16)
sc("feld", z3, b, land("f11", "feld") + seite("f11", dreck=True), 1.0, 1.05); fahrt("f11", z3, b, -500); loop("#f11-a", {"rotation": 5, "transformOrigin": "50% 100%"}, z3, b, .09); shake("feld", z3, 12, 13); q("rumble", z3, d=b - z3)
# 12 Traktor / 13 Kreisverkehr / 14 Kuh
a, z, z2, b = s("Der Bastard von Tr") - L, s("Kreisverkehr") - L, s("Die Kuh") - L, s("Die Tank") - L
trak = P("M 90 -300 V -430 H 130", sw=22) + R(-10, -300, 330, 180, "#4FAF63", 20, 12) + P("M -240 -160 V -480 H 10 V -160 Z", "#4FAF63", 12) + R(-206, -446, 180, 170, "#C9E6F2", 6, 9) + T(face("happy") + HAIR["cap"], -120, -340, .74) + R(-270, -510, 310, 40, "#3A8A4C", 10, 10) + R(300, -260, 34, 60, "#FFF3C4", 6, 8) + T(G("tr-w1", C(0, 0, 150, "#1B1D24", 12) + C(0, 0, 78, YEL, 10) + "".join(P(f"M {118 * math.cos(v):.0f} {118 * math.sin(v):.0f} L {146 * math.cos(v):.0f} {146 * math.sin(v):.0f}", sw=16, st="#5B6276") for v in [k * .785 for k in range(8)])), -140, -150) + T(G("tr-w2", C(0, 0, 90, "#1B1D24", 11) + C(0, 0, 44, YEL, 8) + "".join(P(f"M 0 0 L {40 * math.cos(v):.0f} {40 * math.sin(v):.0f}", sw=8) for v in (0, 2.1, 4.2))), 250, -90)
sc("trak", a, z, land("f12", "feld") + G("trg", T(trak, 540, 1260, .95)) + seite("f12", 420, 1500, .82, dreck=True) + G("sch", label(540, 330, "6 KM/H", 130, YEL), 0), 1.0, 1.05); fahrt("f12", a, z, -300); tw("#trg", {"x": 420}, a, z - a, {"x": -760}, "none"); [tw(f"#tr-w{k}", {"rotation": 420, "svgOrigin": "0 0"}, a, z - a, ease="none") for k in (1, 2)]; pop("#sch", a + .9, 540, 330); q("tractor", a, d=z - a); q("honk", a + .9)
kreis = R(-200, -200, 1480, 2400, "#7FBF6A") + P("M 540 -200 V 300 M 540 1320 V 2200 M -200 810 H 100 M 980 810 H 1300", sw=230) + P("M 540 -200 V 300 M 540 1320 V 2200 M -200 810 H 100 M 980 810 H 1300", sw=208, st="#5B6276") + C(540, 810, 440, "#5B6276", 13) + C(540, 810, 330, "none", 10, W_, 'stroke-dasharray="50 36"') + C(540, 810, 200, "#4FAF63", 13) + C(540, 810, 160, "#7FD494") + "".join(C(540 + 90 * math.cos(v), 810 + 90 * math.sin(v), 24, c, 7) for v, c in zip((0, 1.05, 2.1, 3.14, 4.2, 5.2), ("#FF8AD8", YEL, W_, "#FF8AD8", YEL, W_)))
sc("kreis", z, z2, kreis + G("kc", T(draufs("kcc"), 860, 810, .86, 0)) + G("rz", T(R(-210, -140, 420, 280, W_, 10, 12) + TX(0, -56, "RUNDE", 74) + "".join(G(f"rn{k}", TX(0, 104, v, 170, RED), 1 if k == 0 else 0) for k, v in enumerate((3, 5, 7, 9))), 540, 810, 1.0, -3)), 1.0, 1.06); tw("#kc", {"rotation": -900, "svgOrigin": "540 810"}, z, z2 - z, {"rotation": 0, "svgOrigin": "540 810"}, "none")
for k in range(1, 4): t = z + .15 + k * .27; hide(f"#rn{k - 1}", t); show(f"#rn{k}", t); q("tick", t)
q("tires", z + .1)
sc("kuh", z2, b, land("k14", "feld") + kuh("ku", 520, 1370, 1.35) + G("b14", bubble(560, 330, "NA, WIEDER DA?", 90, 130), 0), 1.0, 1.06); pop("#b14", z2 + .12, 700, 420); loop("#ku-a", {"rotation": 22, "svgOrigin": "120 -180"}, z2, b, .14); nod2 = loop("#ku-h", {"rotation": 6, "svgOrigin": "150 -340"}, z2, b, .2); q("moo", z2)
# 15 Tank / 16 Deko
a, z, b = s("Die Tank") - L, s("Baba nennt") - L, s("Du musst") - L
zapf = R(-60, -90, 90, 180, "#FFB13C", 12, 0) + R(-40, -66, 50, 50, "#15161B", 6) + P("M 40 -40 q 40 0 40 40 v 50 q 0 24 -22 24 q -20 0 -20 -24 v -40", sw=15, st="#FFB13C")
cx, cy = 540, 980
sc("tank", a, z, R(-200, -200, 1480, 2400, grad("dk", (0, "#1B1F2B"), (1, "#12151D"))) + P(f"M 130 {cy} A 410 410 0 0 1 950 {cy}", sw=70, st="#2A3042") + P(f"M 130 {cy} A 410 410 0 0 1 220 {cy - 262}", sw=70, st=RED) + TX(170, cy + 110, "LEER", 76, RED) + TX(910, cy + 110, "VOLL", 76, W_) + G("tn", P(f"M {cx} {cy} L 210 {cy - 60}", sw=22, st=RED)) + C(cx, cy, 46, "#5A6180", 9) + G("zf", T(zapf, 540, 740, 1.25)), 1.0, 1.07); tw("#tn", {"rotation": -7, "svgOrigin": f"{cx} {cy}"}, a, .4, {"rotation": 60, "svgOrigin": f"{cx} {cy}"}); loop("#zf", {"opacity": .1}, a, z, .16, "none"); [q("beep", a + .1 + k * .32) for k in range(4)]
tafel("deko", z, b, "#DDF3E4", "#BFE6CE", fig("p16", 540, 1340, 1.35, ("happy",), "papa", "hm", "up", "up") + G("lk", P("M 40 560 Q 300 760 540 640 T 1040 560", sw=9) + "".join(C(x, y, 24, c, 7) for x, y, c in ((90, 592, "#FF6B6B"), (210, 660, YEL), (340, 694, "#6BE585"), (740, 610, "#FF8AD8"), (870, 590, YEL), (990, 572, "#5BC0FF")))) + T(zapf, 880, 1230, 1.15), "FESTBELEUCHTUNG", 290, 82, .1); loop("#lk", {"opacity": .4}, z, b, .18); nod("p16", z, b, 7, .2); q("tada", z)
# 17 Klo / 18 Raststätte
a, z, b = s("Du musst") - L, s("Nächste") - L, s("Die Straße") - L
rueck = R(-200, -200, 1480, 2400, grad("rs", (0, "#6E7A94"), (1, "#4A5268"))) + R(60, 260, 960, 460, "#C9E6F2", 40, 14) + "".join(T(C(0, -190, 96, "#4FAF63", 9) + P("M 0 0 V -110", sw=26), x, 720, .9) for x in (190, 860)) + R(110, 640, 860, 1500, "#8E5A5A", 70, 14) + P("M 540 700 V 1300", sw=9, ex='opacity=".5"') + R(60, 1240, 960, 900, "#A56A6A", 60, 14)
sc("klo", a, z, rueck + G("d17g", fig("d17", 540, 1510, 1.7, ("shock",), "", "", "down", "down", "tip", shadow=False)) + P("M 480 760 L 640 1250", sw=44, st="#23262F") + "".join(G(f"sw{k}", P(f"M {x} {y} q 16 26 0 38 q -16 -12 0 -38 Z", "#8CD0F5", 5, "#3B86D8")) for k, (x, y) in enumerate(((370, 560), (720, 590), (350, 680), (740, 690)))) + G("l17", label(540, 250, "DRINGEND!", 124, YEL), 0), 1.0, 1.08, "50% 42%"); pop("#l17", a + .12, 540, 250); loop("#d17g", {"x": 16}, a, z, .06, "none")
wc = P("M 300 760 V 1500 M 780 760 V 1500", sw=40) + P("M 300 760 V 1500 M 780 760 V 1500", sw=20, st="#C9D0DC") + R(110, 220, 860, 600, "#1E5FD0", 34, 14) + R(136, 246, 808, 548, "none", 22, 10, W_) + TX(540, 430, "RASTSTÄTTE", 118, W_) + TX(540, 690, "900 km", 195, W_)
sc("rast", z, b, land("r18", "strasse") + G("wcg", wc), 1.0, 1.05); tw("#wcg", {"scale": 1, "svgOrigin": "540 1000"}, z, .5, {"scale": .3, "svgOrigin": "540 1000"}, "power2.out"); tw("#r18-bg", {"x": -300}, z, b - z, ease="none"); tw("#r18-ln", {"x": -500}, z, b - z, ease="none"); q("whoosh", z); q("sad", s("900 Kilo") + .1)
# 19 Straße hört auf / 20 Papa nicht
a, z, b = s("Die Straße") - L, s("Baba nicht") - L, s("Ihr fahrt durch die") - L
klip = lambda i, x1: land(i, "strasse")[:0] + R(-200, -200, 1480, 2400, grad("ls1", (0, "#7FC4F5"), (1, "#D5EEFB"))) + clouds(760, 260, 1.4) + clouds(250, 170, 1.0) + E(900, 1700, 700, 260, "#A9D8A0") + R(-200, 1500, 1480, 800, "#8FCB8A", ex='opacity=".6"') + P(f"M -200 1160 H {x1} L {x1 + 30} 1250 L {x1 - 20} 1360 L {x1 + 24} 1480 L {x1 - 40} 1660 L {x1 - 10} 2200 H -200 Z", "#A67C52", 13) + P(f"M -200 1160 H {x1} L {x1 + 22} 1220 H -200 Z", "#5B6276", 9) + P(f"M -200 1188 H {x1 - 40}", sw=9, st=W_, ex='stroke-dasharray="70 50"')
endsch = P("M 0 0 V -210", sw=22) + R(-150, -350, 300, 160, YEL, 12, 12) + TX(0, -240, "ENDE", 96)
sc("ende1", a, z, klip("e19", 760) + T(endsch, 650, 1160, 1.1) + G("e19g", G("e19-a", T(auto_s("e19-c", ("papa", "smug"), ("", "shock"), dreck=True), 60, 1160, .72))), 1.0, 1.08, "58% 50%"); tw("#e19g", {"x": 170}, a, z - a, {"x": -420}, "none"); [tw(f"#e19-c-w{k}", {"rotation": 500, "svgOrigin": "0 0"}, a, z - a, ease="none") for k in (1, 2)]; q("engine", a, d=z - a)
sc("sprung", z, b, klip("e20", 230) + G("e20g", T(auto_s("e20-c", ("papa", "cool"), ("", "shock"), dreck=True), 600, 1000, .95, -12)) + G("jh", TX(540, 330, "JIPPIEEE!", 165, YEL, out=32), 0), 1.0, 1.05); tw("#e20g", {"x": 60, "y": 40}, z, b - z, {"x": -330, "y": 60}, "power1.out"); pop("#jh", z + .06, 540, 330, None); [tw(f"#e20-c-w{k}", {"rotation": 900, "svgOrigin": "0 0"}, z, b - z, ease="none") for k in (1, 2)]; q("whoosh", z); q("scream", z + .05)
# 21/22 Wüste
a, z, b = s("Ihr fahrt durch die") - L, s("Ein Kamel") - L, s("Baba liest") - L
sc("wueste", a, z, land("w21", "wueste") + seite("w21", dreck=True) + G("st", "".join(C(x, y, r_, "#E9C67E", 7) for x, y, r_ in ((60, 1300, 50), (-10, 1330, 70), (110, 1340, 34)))), 1.0, 1.05); fahrt("w21", a, z, -800); loop("#st", {"x": -40, "opacity": .4}, a, z, .16); q("engine", a, d=z - a)
sc("kamel", z, b, land("w22", "wueste") + kamel("km", 370, 1360, 1.4) + G("ne", TX(380, 330, "NEIN.", 180, W_, out=34), 0), 1.0, 1.07, "72% 45%"); loop("#km-h", {"rotation": 16, "svgOrigin": "270 -470"}, z, b, .13); pop("#ne", z + .35, 380, 330, None)
# 23/24 Sonne / Nacht
a, z, b = s("Baba liest") - L, s("Es ist Nacht") - L - .1, s("Ihr fahrt durch den") - L
son = C(540, 330, 250, rad("sng2", (0, "#FFF3B0", 1), (1, "#FFF3B0", 0))) + C(540, 330, 96, "#FFE27A", 0)
sc("sonne", a, z, R(-200, -200, 1480, 2400, grad("so1", (0, "#FFE9A8"), (1, "#FBC76B"))) + son + fig("p23", 540, 1990, 1.95, ("smug",), "papa", "hm", "hip", "up", shadow=False), 1.0, 1.05); nod("p23", a, z, 5, .3); q("choir", a)
latg = P("M 0 0 V -1000 Q 0 -1080 90 -1080 H 130", sw=30) + P("M 80 -1090 H 250 L 214 -1030 H 116 Z", "#3A4056", 9) + '<polygon points="110,-1030 220,-1030 470,0 -140,0" fill="#FFE9A8" opacity=".32"/>' + C(165, -1024, 40, "#FFE27A")
sc("nacht", z, b, nstreet("n24") + T(latg, 400, 1340, 1.0) + fig("p24", 565, 1350, 1.05, ("smug",), "papa", "hm", "hip", "up") + E(880, 1100, 170, 330, rad("glw", (0, "#DDE6FF", .8), (1, "#DDE6FF", 0))) + fig("m24", 830, 1350, 1.0, ("grim",), "mama", "kmama", "hip", "hip") + fig("d24", 1000, 1350, .8, ("flat",)) + G("l24", label(640, 120, "EINE LATERNE", 84, YEL), 0), 1.12, 1.0, "50% 30%", punch=False); pop("#l24", z + .35, 640, 120); q("cricket", z + .1); nod("m24", z, b, 6, .16)
# 25/26 Dschungel
a, z, b = s("Ihr fahrt durch den") - L, s("Ein Affe") - L, s("Das Meer") - L
sc("dsch", a, z, land("d25", "dschungel") + seite("d25", dreck=True, extra=T(P("M 0 0 Q -60 -60 -30 -130 M 20 0 Q 60 -70 110 -80", sw=24, st="#3F9A57"), -100, -590)), 1.0, 1.05); fahrt("d25", a, z, -800); q("jungle", a); q("engine", a, d=z - a)
af = T(R(-80, 60, 160, 260, "#7A5236", 60, 11) + G("afh", affe()), -165, -690, 1.05)
sc("affe", z, b, land("d26", "dschungel") + T(G("h26", auto_v("h26", insasse("h26p", 165, ("smug",), L="hold", Rr="hold", **PA), af, insasse("h26m", -40, ("grim",), hair="mama", top="kmama", s_=.66, y=-430) + insasse("h26d", 60, ("shock",), s_=.6, y=-440))), 540, 1420, 1.06) + G("l26", label(540, 250, "NEUER BEIFAHRER", 82, YEL), 0), 1.0, 1.06); pop("#l26", z + .2, 540, 250); loop("#h26", {"y": -9}, z, b, .1); loop("#afh", {"rotation": 12, "svgOrigin": "0 0"}, z, b, .16); q("monkey", z + .05)
# 27-30 Meer
a, z, z2, z3, b = s("Das Meer") - L, s("Baba kennt eine") - L, s("Die gibt") - L, s("Ein Wal") - L, s("Am Südpol") - L
strand = P("M -200 1180 Q 200 1120 520 1230 Q 660 1290 700 1500 L 760 2200 H -200 Z", grad("snd", (0, "#FBE3AE"), (1, "#E9C67E")), 12)
sc("meer", a, z, land("m27", "meer") + strand + G("m27g", G("m27-a", T(auto_s("m27-c", ("papa", "smug"), ("", "shock"), dreck=True), 300, 1330, .8))), 1.0, 1.06); tw("#m27g", {"x": 40}, a, .5, {"x": -500}); loop("#m27-ln", {"x": 70}, a, z, .5); q("wave", a); q("tires", a + .25)
bru = P("M 60 980 Q 540 520 1020 980", sw=16, st=W_, ex='stroke-dasharray="34 26"') + P("M 60 980 H 1020 M 220 980 V 850 M 380 980 V 770 M 540 980 V 748 M 700 980 V 770 M 860 980 V 850 M 60 980 V 1200 M 1020 980 V 1200", sw=12, st=W_, ex='stroke-dasharray="26 22"')
sc("brueck", z, z2, land("m28", "meer") + bru + G("fr", TX(540, 720, "?", 260, YEL, out=32)) + fig("p28", 280, 1480, 1.15, ("smug",), "papa", "hm", "hip", "point") + G("l28", label(540, 330, "GLEICH DAHINTEN", 84, YEL), 0), 1.0, 1.05); pop("#l28", z + .2, 540, 330); loop("#fr", {"y": -26}, z, z2, .25); loop("#m28-ln", {"x": 70}, z, z2, .5); nod("p28", z, z2, 6, .2)
sc("blubb", z2, z3, R(-200, -200, 1480, 760, grad("lm1", (0, "#5BB8F5"), (1, "#C9ECFB"))) + G("sk29", T(auto_s("sk29-c", ("papa", "cool"), ("", "shock"), dreck=True), 540, 900, .95, 16)) + R(-200, 520, 1480, 1700, "#2F8FD0", ex='opacity=".62"') + P("M -200 520 q 60 -30 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0", sw=13, st="#E3F5FC") + G("bl29", "".join(C(x, y, r_, "#FFFFFF", 6, "#CFEBFA", 'fill-opacity=".35"') for x, y, r_ in ((300, 900, 30), (380, 760, 20), (700, 820, 34), (780, 700, 18), (520, 700, 26), (240, 720, 16)))) + G("bb", TX(540, 330, "BLUBB.", 190, W_, out=34), 0), 1.0, 1.05); tw("#sk29", {"y": 330}, z2, z3 - z2, {"y": -20}, "power1.in"); loop("#bl29", {"y": -90}, z2, z3, .4); pop("#bb", z2 + .15, 540, 330, None); q("plopp", z2 + .05)
sc("wal", z3, b, land("m30", "meer") + G("wg", wal("wa", 540, 1330, .98) + T(auto_s("wa-c", ("papa", "smug"), ("", "happy"), dreck=True), 430, 1024, .72)) + R(-200, 1360, 1480, 900, "#2378B8", ex='opacity=".75"') + G("ws", P("M -200 1360 q 60 -34 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0", sw=13, st="#E3F5FC")) + G("l30", label(540, 300, "FÄHRE: GRATIS", 100, YEL), 0), 1.0, 1.05); loop("#wg", {"y": -34, "rotation": 2, "svgOrigin": "540 1300"}, z3, b, .4); loop("#wa-s", {"scaleY": .7, "svgOrigin": "150 -360"}, z3, b, .15); loop("#ws", {"x": 70}, z3, b, .3); pop("#l30", z3 + .3, 540, 300); q("whale", z3 + .05)
# 31/32 Pinguin
a, z, b = s("Am Südpol") - L, s("Der Wichser") - L, s("Baba sagt") - L
sc("eis", a, z, land("e31", "eis") + seite("e31", 330, 1420, .82, dreck=True, extra=P("M -260 -610 Q -200 -640 -150 -606 Q -60 -640 70 -606 Q 90 -570 50 -580 L 30 -540 L 10 -580 L -120 -578 L -140 -536 L -160 -580 Q -240 -570 -260 -610 Z", W_, 9)) + G("pig", pinguin("pg", 870, 1400, 1.05)), 1.0, 1.07, "72% 55%"); tw("#e31-a", {"x": 0}, a, .45, {"x": -700}); loop("#e31-sn", {"y": 60, "x": -30}, a, z, .4); loop("#pg-fR", {"rotation": -26, "svgOrigin": "96 -300"}, a, z, .15); q("wind", a); q("tires", a + .2)
sc("lacht", z, b, land("e32", "eis") + pinguin("ph", 540, 1560, 2.05, True) + G("hh", TX(540, 300, "HAHAHAHA!", 158, YEL, out=32), 0), 1.0, 1.06); loop("#ph", {"y": -14}, z, b, .08); loop("#ph-h", {"rotation": 9, "svgOrigin": "0 -330"}, z, b, .1); loop("#ph-fL", {"rotation": 34, "svgOrigin": "-96 -300"}, z, b, .1); loop("#ph-fR", {"rotation": -34, "svgOrigin": "96 -300"}, z, b, .1); pop("#hh", z + .1, 540, 300, None); loop("#hh", {"rotation": 3, "svgOrigin": "540 300"}, z + .35, b, .08); q("laugh", z); q("laugh", z + .65)
# 33-35 Köln? / Mama
a, z, z2, b = s("Baba sagt") - L, s("Mama sagt") - L, s("Gefährlicher") - L, s("Das Auto hebt") - L
iglu = P("M -210 0 Q -210 -230 0 -230 Q 210 -230 210 0 Z", "#EAF5FC", 11) + P("M -60 0 V -70 Q 0 -130 60 -70 V 0 Z", "#7FA8C4", 9) + P("M -196 -80 H -70 M 70 -80 H 196 M -160 -150 H 160 M -90 -230 V -150 M 90 -224 V -150 M -130 -150 V -80 M 130 -150 V -80", sw=6, st="#9CC4DE")
sc("anders", a, z, land("e33", "eis") + T(iglu, 830, 1180, 1.1) + T(P("M 0 0 V -160", sw=20) + R(-120, -290, 240, 140, YEL, 10, 10) + TX(0, -196, "KÖLN", 88), 830, 930, .8) + fig("p33", 360, 1420, 1.5, ("smile", "smug"), "papa", "hm", "hip", "point") + G("b33", bubble(520, 290, "SCHICK HIER!", 104, -120), 0), 1.0, 1.06); pop("#b33", s("Köln hat") - .02, 400, 380, "boom"); face_to("p33", "smile", "smug", s("Köln hat")); loop("#e33-sn", {"y": 60, "x": -30}, a, z, .4); nod("p33", a, z, 5, .25)
sc("mama", z, z2, R(-200, -200, 1480, 2400, grad("mam", (0, "#3A1F2B"), (1, "#8A2F3A"))) + C(540, 820, 620, rad("redg", (0, "#FF6B5E", .55), (1, "#FF6B5E", 0))) + fig("m34", 540, 1990, 2.1, ("grim",), "mama", "kmama", "hip", "hip", shadow=False) + G("pt", TX(540, 330, ". . .", 230, W_)), 1.0, 1.14, "50% 45%", punch=False); q("sting", z + .05); q("cricket", z + .5)
bal = lambda y, t, i, w_, c: TX(120, y - 30, t, 74, K, "start") + R(110, y, 860, 110, W_, 16, 11) + G(i, R(118, y + 8, w_, 94, c, 10))
sc("gefahr", z2, b, rays("#FFE1DA", "#FFC9BE") + label(540, 330, "GEFAHR", 130, RED, W_) + bal(620, "EISSTURM", "g1b", 250, "#5BC0FF") + bal(860, "HAI", "g2b", 380, "#8D95AA") + bal(1100, "MAMA", "g3b", 844, RED) + G("bum", impact(930, 1150, 130), 0), 1.0, 1.05); [tw(f"#g{k}b", {"scaleX": 1, "svgOrigin": f"118 0"}, z2 + .1 + k * .2, .3 if k < 3 else .4, {"scaleX": 0, "svgOrigin": "118 0"}) for k in (1, 2, 3)]; show("#bum", z2 + 1.1); shake("gefahr", z2 + 1.1, 16, 7); [q("pop", z2 + .1 + k * .2) for k in (1, 2)]; q("boom", z2 + 1.08)
# 36-40 Mond
a, z, z2, z3, z4, b = s("Das Auto hebt") - L, s("Ihr parkt") - L, s("Fast da") - L, s("Ein Alien") - L, s("Baba fragt") - L, s("3 Wochen") - L
wirb = "".join(P(f"M {540 - w_} {y} Q 540 {y + 60} {540 + w_} {y} Q 540 {y - 60} {540 - w_} {y} Z", "#B9CDE0", 9, ex='opacity=".8"') for w_, y in ((90, 1420), (150, 1320), (220, 1210), (300, 1090), (390, 960)))
sc("hebt", a, z, land("e36", "eis") + G("wi", wirb) + G("e36g", T(auto_s("e36-c", ("papa", "cool"), ("", "shock"), dreck=True), 540, 900, .85, -10)), 1.0, 1.05); tw("#e36g", {"y": -760, "rotation": 24, "transformOrigin": "50% 50%"}, a + .12, z - a - .12, {"y": 360, "rotation": -8, "transformOrigin": "50% 50%"}, "power1.in"); loop("#wi", {"x": 40}, a, z, .08); loop("#e36-sn", {"x": -90, "y": 90}, a, z, .2); q("wind", a); q("whoosh", a + .4)
parks = P("M 0 0 V -230", sw=20) + R(-90, -410, 180, 190, "#1E5FD0", 16, 12) + TX(0, -262, "P", 170, W_)
sc("mond", z, z2, land("o37", "mond") + T(auto_s("o37-c", ("papa", "smug"), ("", "shock"), dreck=True), 430, 1330, .92) + T(parks, 950, 1290, 1.0) + G("kra", E(430, 1340, 420, 30, "#8D93A8", 7, ex='opacity=".6"')) + G("zet", T(R(-36, -26, 72, 52, W_, 4, 6) + TX(0, 14, "25 €", 28, RED), 610, 1010, 1.2, -12), 0), 1.0, 1.06); tw("#o37-c-w1", {"y": 0}, z, .1); pop("#zet", z + .6, 610, 1010, "tick"); q("thud", z + .02, g=.7); shake("mond", z + .02, 16, 6)
helm = C(0, -10, 122, "#DDF2FF", 12, ex='fill-opacity=".28"') + P("M -78 -70 Q -40 -112 10 -112", sw=13, st=W_) + R(-70, 98, 140, 34, "#C9D0DC", 12, 9)
sc("fast", z2, z3, land("o38", "mond") + fig("p38", 540, 1990, 1.95, ("happy",), "papa", "hm", "wave", "hip", head_ex=helm, shadow=False) + G("b38", bubble(540, 290, "FAST DA!", 150), 0), 1.0, 1.06); pop("#b38", z2 + .1, 540, 380, "boom"); armrot("p38", "L", 24, z2, z3, .17); nod("p38", z2, z3, 6, .2)
ufo = E(0, 0, 330, 84, "#9AA6C0", 13) + P("M -170 -40 Q -160 -230 0 -230 Q 160 -230 170 -40 Q 0 10 -170 -40 Z", "#C9F2E0", 12, ex='fill-opacity=".55"') + "".join(C(x, 22, 21, c, 7) for x, c in ((-230, YEL), (-116, "#FF8AD8"), (0, YEL), (116, "#FF8AD8"), (230, YEL)))
sc("alien", z3, z4, land("o39", "mond") + G("uf", T(ufo, 540, 420, 1.0)) + alien("al", 600, 1390, 1.25, T(navi("KÖLN", "M 0 -70 V 60 M -46 14 L 0 62 L 46 14"), 0, 0, .62)), 1.0, 1.07, "42% 55%"); loop("#uf", {"y": -26, "rotation": 4, "svgOrigin": "540 420"}, z3, z4, .3); loop("#al-h", {"rotation": 7, "svgOrigin": "0 -330"}, z3, z4, .2); q("ufo", z3); q("ding", z3 + .7)
tafel("noe", z4, b, "#E4E0FA", "#CFC8F3", fig("p40", 540, 1340, 1.25, ("grim",), "papa", "hm", "hip", "hip", head_ex=T(helm, 0, 0, 1)), "NIEMALS.", 290, 140, .1, snd="boom"); nod("p40", z4, b, 9, .12)
# 41-45 Köln
a, z, z2, z3, z4, b = s("3 Wochen") - L, s("Köln.") - L, s("Siehst") - L, s("Ohne Navi") - L, s("Omas") - L, s("20 Jahre") - L
sc("woch", a, z, R(-200, -200, 1480, 2400, "#15161B") + TX(540, 740, "3 WOCHEN", 158, W_) + TX(540, 910, "SPÄTER", 170, YEL), 1.0, 1.07); q("sting", a + .05)
wrack = lambda i: auto_s(i, ("papa", "smug"), ("", "flat"), dreck=True, extra=pinguin(i + "pq", -300, -476, .42) + T(affe(), 30, -640, .6) + P("M -430 -380 L -520 -420 L -470 -330 L -540 -300 L -430 -290", "#E5484D", 9) + P("M 360 -300 l 50 -50 l 30 40 l 44 -24", "none", 9))
kst = R(-200, -200, 1480, 1500, grad("ls1", (0, "#7FC4F5"), (1, "#D5EEFB"))) + clouds(180, 260, 1.2) + clouds(900, 200, 1.0) + dom(520, 1130, .95) + "".join(R(x, 1130 - h_, 170, h_, c, 0, 9) + "".join(R(x + 26 + xx, 1160 - h_ + yy, 42, 50, "#FFF3C4", 2, 5) for xx in (0, 74) for yy in range(0, h_ - 90, 84)) for x, h_, c in ((-60, 380, "#F7C59F"), (110, 300, "#A8D8EA"), (880, 340, "#F6E3A1"), (1040, 420, "#F7C59F"))) + R(-200, 1130, 1480, 60, "#C9CDD6", 0, 9) + R(-200, 1190, 1480, 1000, "#5B6276", 0, 9) + "".join(R(x, 1470, 150, 18, W_, 4) for x in range(-100, 1200, 260))
sc("koe2", z, z2, kst + T(P("M 0 0 V -160", sw=20) + R(-190, -330, 380, 180, YEL, 12, 12) + TX(0, -204, "KÖLN", 128), 860, 1230, .9) + G("kw", T(wrack("kw-c"), 440, 1400, .86)), 1.0, 1.05); q("tada", z); loop("#kw", {"y": -8}, z, z2, .1)
sc("siehst", z2, z3, kst + G("rch", "".join(C(x, y, r_, "#8D95AA", 7, ex='opacity=".8"') for x, y, r_ in ((900, 1040, 44), (960, 950, 34), (920, 870, 26)))) + T(wrack("sw-c"), 700, 1420, .8) + fig("p43", 300, 1480, 1.55, ("smug",), "papa", "hm", "hip", "wave", head_ex=T(bart(110, 56, "#7A5236"), 0, 0)) + G("b43", bubble(480, 250, "SIEHST DU?", 128, -100), 0), 1.0, 1.06); pop("#b43", z2 + .08, 380, 330, "boom"); nod("p43", z2, z3, 6, .2); loop("#rch", {"y": -30}, z2, z3, .3)
pok = P("M -70 -120 H 70 Q 66 0 0 10 Q -66 0 -70 -120 Z", YEL, 10) + P("M -70 -100 q -60 0 -50 44 q 10 34 60 30 M 70 -100 q 60 0 50 44 q -10 34 -60 30", sw=12) + P("M 0 10 V 50", sw=22) + R(-50, 46, 100, 34, "#8E5A3A", 6, 9)
tafel("stolz", z3, z4, "#FFF1C9", "#FFE39A", fig("p44", 540, 1340, 1.22, ("happy",), "papa", "hm", "up", "up", head_ex=T(bart(110, 56, "#7A5236"), 0, 0), tl=T(pok, 0, -70, 1.1)), "OHNE NAVI!", 230, 112, .05, snd="tada"); bob("p44", z3, z4, -18, .15)
kuch = R(-190, -120, 380, 120, "#F6C6D5", 14, 11) + P("M -190 -96 q 32 46 64 0 q 32 46 64 0 q 32 46 62 0 q 32 46 64 0 q 32 46 64 0 q 32 46 62 0", W_, 8) + R(-120, -210, 240, 92, "#FBE3AE", 12, 10) + TX(0, -140, "80", 74, RED) + "".join(P(f"M {x} -210 v -46", sw=14, st="#5BC0FF") for x in (-70, 0, 70)) + E(0, 6, 240, 26, "#DDE3EE", 9)
sc("oma", z4, b, wohnz("w45", sofa_=False) + netz(-60, -60, 1.6) + fig("o45", 380, 1400, 1.45, ("angry",), "oma", "oma", "hip", "hold") + R(640, 1180, 400, 40, "#8E5A3A", 8, 10) + P("M 690 1220 V 1420 M 990 1220 V 1420", sw=24) + T(kuch, 840, 1172, .95) + netz(690, 960, .9) + G("kd", T(R(-150, -170, 300, 340, W_, 10, 11) + R(-150, -170, 300, 90, RED, 10, 11) + "".join(G(f"mo{k}", TX(0, -102, v, 62, W_), 1 if k == 0 else 0) for k, v in enumerate(("MAI", "JULI", "DEZ"))) + TX(0, 90, "12", 170), 840, 600, 1.0, 3)), 1.0, 1.07); nod("o45", z4, b, 7, .13); [(hide(f"#mo{k - 1}", z4 + .35 * k), show(f"#mo{k}", z4 + .35 * k), q("tick", z4 + .35 * k)) for k in (1, 2)]; q("grumble", z4 + .1, d=1.0)
# 46-50 20 Jahre später
a, z, z2, z3, z4 = s("20 Jahre") - L, s("Du sitzt") - L, s("Dein Kind") - L, s("Der Bastard von Navi") - L, s("Du kennst") - L - .25
sc("jahr20", a, z, R(-200, -200, 1480, 2400, "#15161B") + TX(540, 740, "20 JAHRE", 190, W_) + TX(540, 910, "SPÄTER", 170, YEL), 1.0, 1.07); q("sting", a + .05)
schn = P("M -46 24 q 22 -20 46 0 q 24 -20 46 0 q -4 20 -46 12 q -42 8 -46 -12 Z", "#7A5236", 6)
BL = ("#5BA8F0", "#2F6BC0")
def neu(i, dm, km, ex=""): return auto_v(i, insasse(i + "d", 165, dm, head_ex=schn, top="hm", L="hold", Rr="hold"), insasse(i + "k", -165, km, hair="kid", top="kid", s_=.86, y=-250, L="down", Rr="hold") + ex, "", BL, "DU DU 1")
sc("steuer", z, z2, baum_str(T(G("h47", neu("h47", ("smug",), ("smile",))), 540, 1420, 1.06)), 1.0, 1.07, "60% 55%"); loop("#h47", {"y": -8}, z, z2, .1); nod("h47d", z, z2, 6, .2); q("engine", z, d=z2 - z)
sc("kindn", z2, z3, baum_str(T(G("h48", neu("h48", ("smug", "grim"), ("happy",), T(navi("KÖLN"), 0, -640, .5))), 540, 1420, 1.06)) + G("b48", bubble(470, 260, "BABA, NAVI?", 112, -120), 0), 1.0, 1.08, "40% 52%"); pop("#b48", z2 + .3, 380, 340); loop("#h48", {"y": -8}, z2, z3, .1); face_to("h48d", "smug", "grim", z2 + .75)
sc("wurf", z3, z4, land("s49", "strasse") + seite("s49", 420, 1400, .95, fahrer=("", "grim"), hinten=("kid", "shock"), col=BL, koffer=False) + G("nf", G("nfr", T(navi("KÖLN"), 0, 0, .55))) + G("ti", TX(560, 330, "TSCHÜSS!", 150, YEL, out=30), 0) + G("im", impact(930, 1300, 130), 0), 1.0, 1.05); fahrt("s49", z3, z4, -900)
t = s("fliegt aus") + .1; hide("#nf", z3); show("#nf", t - .12); tw("#nf", {"x": 520, "y": 960}, z3, .01); tw("#nf", {"x": 760, "y": 560}, t, .3, ease="power2.out"); tw("#nf", {"x": 930, "y": 1290}, t + .3, .34, ease="power2.in"); tw("#nfr", {"rotation": 540, "svgOrigin": "0 0"}, t, .64, {"rotation": 0, "svgOrigin": "0 0"}, "none"); pop("#ti", t + .05, 560, 330, None); show("#im", t + .64); shake("wurf", t + .64, 14, 5); q("whoosh", t); q("crash", t + .62)
sc("ende", z4, TOTAL, baum_str(T(G("h50", neu("h50", ("smug", "cool"), ("shock",))), 540, 1420, 1.06)) + titel("h50", (("OHNE", 270, 170, W_), ("NAVI!!", 450, 200, YEL)), (VO + .08, VO + .42), "ende"), 1.0, 1.09, "55% 55%"); loop("#h50", {"y": -9}, z4, TOTAL, .1); face_to("h50d", "smug", "cool", VO + .05); nod("h50d", z4, TOTAL, 6, .25); nod("h50k", VO, TOTAL, 6, .12); q("engine", z4, d=TOTAL - z4 - .05)

# ---------- Ausgabe ----------
cen = lambda t: html.escape(re.sub(r"\bW(?=ichser)", "W", t).replace("Bastard", "B*stard").replace("Wichser", "W*chser"))
sub = []
for k, w in enumerate(WA):
    n = WA[k + 1]["s"] if k + 1 < len(WA) else TOTAL; en = n if n - w["e"] < .4 else w["e"] + .25
    sub.append(f'<div id="u{k}" class="clip sub" data-start="{w["s"]:.3f}" data-duration="{en - w["s"]:.3f}" data-track-index="9">{cen(w["t"])}</div>')
sch = "".join(f'<div id="sc-{i}" class="clip scene" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="1"><div class="cam" id="c-{i}"><div class="cam" id="h-{i}"><svg viewBox="-60 -60 1200 2040" width="1200" height="2040"><g transform="translate(0,{SH})">{o}</g></svg></div></div></div>' for SH in (100,) for i, a, b, o in SC)
doc = f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>Ohne Navi</title><script src="assets/gsap.min.js"></script><style>
@font-face {{ font-family:"TikTok Sans"; src:url("assets/TikTokSans.ttf") format("truetype"); font-weight:300 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }} html,body {{ width:1080px; height:1920px; overflow:hidden; background:#15161B; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"TikTok Sans",sans-serif; }} text {{ font-family:"TikTok Sans",sans-serif; }}
.scene {{ position:absolute; inset:0; overflow:hidden; }} .cam {{ position:absolute; inset:0; }} .scene svg {{ display:block; }} .cam > svg {{ margin:-60px 0 0 -60px; }}
.sub {{ position:absolute; left:90px; width:900px; top:1480px; text-align:center; z-index:20; font-weight:800; font-size:62px; line-height:1.2; color:#fff; text-shadow:{", ".join(f"{7.5 * math.cos(math.pi * k / 12):.1f}px {7.5 * math.sin(math.pi * k / 12):.1f}px 0 #0D0E12" for k in range(24))}; text-wrap:balance; }}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<svg width="0" height="0" style="position:absolute"><defs>{"".join(kit.DEFS.values())}</defs></svg>
<audio id="vo" class="clip" data-start="0" data-duration="{VO:.2f}" data-volume="1" src="assets/voiceover.mp3"></audio><audio id="sfx" class="clip" data-start="0" data-duration="{TOTAL}" data-volume="0.5" src="assets/sfx_bed.wav"></audio>
{sch}{"".join(sub)}</div><script>const tl=gsap.timeline({{paused:true}});
{chr(10).join(TW)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
open(os.path.join(H, "index.html"), "w").write(doc); json.dump(dict(TOTAL=TOTAL, q=Q), open(os.path.join(H, "assets/cues.json"), "w"))
json.dump([(i, round(a, 2), round(b, 2)) for i, a, b, _ in SC], open(os.path.join(H, "assets/scenes.json"), "w"))
ids = re.findall(r' id="([^"]+)"', doc); d = {x for x in ids if ids.count(x) > 1}; print(len(SC), "Szenen", TOTAL, "s, Tweens", len(TW), "doppelte IDs:", sorted(d)[:20])
miss = {m for m in re.findall(r'tl\.\w+\("#([^"]+)"', doc) if m not in set(ids)}; print("fehlende Ziele:", miss)
