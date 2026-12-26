#!/usr/bin/env python3
"""Video 83 „Wenn dein Nachbar nachts gegen die Wand klopft“ – Look & Schnitt wie Referenz „Fahr rechts rüber“."""
import json, os, re, math, html, random
from kit import *
import kit
H = os.path.dirname(os.path.abspath(__file__)); WA = json.load(open(os.path.join(H, "assets/words.json")))
VO = WA[-1]["e"]; TOTAL = round(VO + 1.3, 2)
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

def knocker(pid, t0, t1, title, tt, day=False):
    """Hook/Schluss: Nachbar frontal, roter Kopf, hämmert abwechselnd gegen die Wand"""
    o = room_nb(day=day) + T(wecker(0, 0, "7:01" if day else "3:00"), 150, 1190, 1.0) + G(pid + "-gl", E(540, 900, 520, 620, rad("redg", (0, "#FF6B5E", .55), (1, "#FF6B5E", 0))))
    o += G(pid + "-i1", impact(150, 1075, 115), 0) + G(pid + "-i2", impact(930, 1075, 115), 0)
    o += fig(pid, 540, 1990, 2.05, ("angry",), "nb", "pj", "knock", "knock", shadow=False)
    for k, (c, x, y) in enumerate((("#", 175, 830), ("!", 905, 800), ("@", 130, 1000), ("%", 955, 985))): o += G(f"{pid}-s{k}", TX(x, y, c, 110, RED, out=20, oc=W_), 0)
    for k, (t, y, sz, c) in enumerate(title): o += G(f"{pid}-t{k}", T(TX(0, 0, t, sz, c, out=34), 540, y, 1, -3), 0)
    n = 0; t = t0 + .12
    while t < t1 - .15:
        sd = "LR"[n % 2]; tw(f"#{pid}-a{sd}", {"rotation": 0, "svgOrigin": f"{-52 if sd == 'L' else 52} -396"}, t - .1, .1, {"rotation": 26 if sd == "L" else -26, "svgOrigin": f"{-52 if sd == 'L' else 52} -396"}, "power3.in")
        tw(f"#{pid}-a{sd}", {"rotation": 26 if sd == "L" else -26}, t + .14, .16); show(f"#{pid}-i{1 + n % 2}", t); hide(f"#{pid}-i{1 + n % 2}", t + .16)
        q("knock", t, g=.5); tw("#" + pid, {"y": 0}, t, .12, {"y": 9}); t += .34; n += 1
    nod(pid, t0, t1, 5, .17)
    for k, x in enumerate(tt): tw(f"#{pid}-t{k}", {"opacity": 1, "scale": 1}, x, .2, {"opacity": 0, "scale": 1.9, "transformOrigin": "50% 50%"}, "back.out(1.6)"); q("boom", x)
    for k in range(4): pop(f"#{pid}-s{k}", tt[-1] + .15 + k * .12, *((175, 800), (905, 770), (130, 970), (955, 955))[k], snd=None)
    return o

# 1 HOOK
h1 = s("Freu dich"); sc("hook", 0, h1 - L, knocker("n1", 0, h1 - L, (("MACH DIE MUSIK", 300, 108, W_), ("LEISER!!", 450, 178, YEL)), (.02, .55)), 1.0, 1.07); shake("hook", .55)
# 2 DU freust dich
sc("freu", h1 - L, s("Der klatscht") - L, room_du(pid="r2") + fig("d2", 600, 1420, 1.45, ("happy",), L="up", Rr="up") + hearts("d2x", ((400, 520, 1.5), (850, 620, 1.2))), 1.05, 1.1)
bob("d2", h1 - L, s("Der klatscht")); beat("r2-sp", h1 - L, s("Der klatscht")); q("pop", h1)
# 3 Querschnitt: Wand in der Mitte
def cut(pid, moodL="happy"):
    o = R(-200, -200, 1480, 2400, grad("cutsky", (0, "#141B40"), (1, "#36467F"))) + stars_bg() + moon(880, 200, 60)
    o += P("M -80 420 L 540 250 L 1160 420 Z", "#A3483F", 10) + "".join(P(f"M {-60 + k * 28} {410 - k * 7.6:.0f} H {1140 - k * 28}", sw=4, st="#7C322B") for k in range(3, 20, 4))
    o += R(-80, 420, 1240, 1500, "#C98F6B", 0, 10) + "".join(R(-70 + (k % 2) * 40 + c * 80, 1300 + k * 34, 76, 30, "#B87E5C", 3) for k in range(18) for c in range(-1, 16))
    o += R(20, 470, 500, 800, grad("wdu", (0, "#6C6FC0"), (1, "#9A8FD8")), 0, 10) + R(560, 470, 500, 800, grad("wnb", (0, "#4F8F86"), (1, "#7DB8A4")), 0, 10) + R(20, 1190, 500, 80, "#B98155", 0, 8) + R(560, 1190, 500, 80, "#A8784F", 0, 8)
    o += T(window(0, 0, 300, 360), 70, 560, .42) + T(window(0, 0, 301, 360), 880, 560, .42) + T(lamp(0, 0), 985, 1225, .7) + T(plant(0, 0), 462, 1225, .5) + T(bed(0, 0), 880, 1240, .42)
    o += R(520, 440, 40, 850, "#EDE3D3", 0, 9) + speaker(pid + "-sp", 130, 1232, .72)
    return o + R(-80, 1270, 1240, 24, "#EDE3D3", 0, 8)
a, b = s("Der klatscht") - L, s("Der Bastard") - L
sc("wand", a, b, cut("w1") + fig("d3", 330, 1232, .82, ("happy",), L="up", Rr="up") + fig("n3", 735, 1232, .82, ("angry",), "nb", "pj", "point", "down") + G("k3a", impact(556, 905, 62)) + G("k3b", label(700, 420, "KLATSCH!", 74, YEL), 0), 1.0, 1.05)
bob("d3", a, b); beat("w1-sp", a, b); armrot("n3", "L", -22, a, b, .13); loop("#k3a", {"opacity": 0}, a, b, .13, "none"); pop("#k3b", a + .35, 700, 420)
for k in range(4): q("knock", a + .1 + k * .26, g=.4)
# 4 Rhythmus
a, b = s("Der Bastard") - L, s("Dem gefällt") - L
met = P("M -90 0 L -46 -260 H 46 L 90 0 Z", "#A66E47", 9) + R(-104, -10, 208, 34, "#8E5A3A", 6, 9) + R(-10, -230, 20, 190, "#F2ECE0", 4, 4) + G("m4", P("M 0 -30 V -250", sw=11) + R(-22, -210, 44, 34, YEL, 4, 7))
sc("takt", a, b, rays("#FFE9C7", "#FFDDA6") + fig("n4", 440, 1330, 1.35, ("cool",), "nb", "pj", "knock", "hip") + T(met, 850, 1325, 1.35) + G("t4", label(540, 330, "IM TAKT", 104, YEL), 0) + G("t4b", T(C(0, 0, 74, "#7FD494", 10) + P("M -32 2 L -8 28 L 36 -26", sw=17, st=W_), 890, 330), 0) + G("nn4", note(180, 620, 1.7) + note(700, 640, 1.3)), 1.0, 1.05)
loop("#m4", {"rotation": 28, "svgOrigin": "0 -10"}, a, b, .28); tw("#m4", {"rotation": -28, "svgOrigin": "0 -10"}, a); nod("n4", a, b, 9, .28); armrot("n4", "L", 24, a, b, .28); pop("#t4", a + .25, 540, 330); pop("#t4b", a + .8, 890, 330, "ding"); loop("#nn4", {"y": -30}, a, b, .28)
for k in range(5): q("tick", a + .1 + k * .28)
# 5 gefällt
a, b = s("Dem gefällt") - L, s("Er hört") - L
sc("gef", a, b, room_du(pid="r5", box=False) + fig("d5", 540, 1960, 2.3, ("touched",), L="hold", Rr="hold", shadow=False) + hearts("h5", ((190, 700, 2.0), (890, 640, 2.4), (270, 420, 1.4), (820, 380, 1.5))), 1.0, 1.06)
nod("d5", a, b, 6)
for k in range(4): tw(f"#h5{k}", {"y": -170, "opacity": 0}, a + .15 + k * .12, 1.2, {"y": 40, "opacity": 1}, "power1.in")
bulbs("r5", a, b)
# 6 Gedankenblase
a, b = s("Er hört") - L, s("Mach lauter") - L
tb = T(fig("n6", 0, 0, .62, ("smile",), "nb", "pj", "down", "wave", shadow=False), -60, 215) + TX(140, 20, "?", 170, RED)
sc("denk", a, b, room_du(pid="r6") + fig("d6", 720, 1440, 1.08, ("smile",), L="hold", Rr="down") + G("tb6", think(540, 420, tb, 1.0, 130, 320), 0), 1.0, 1.04)
pop("#tb6", a + .05, 690, 740); beat("r6-sp", a, b); bulbs("r6", a, b); nod("d6", a, b, 5, .4)

# 7 Lautstärke-Anzeige (dunkel, wie Tacho)
def dial(pid, col="#5BA8F5", mx=100):
    cx, cy, r = 540, 800, 400; pt = lambda v, q_: (cx + q_ * math.cos(math.radians(140 + 260 * v / mx)), cy + q_ * math.sin(math.radians(140 + 260 * v / mx)))
    o = R(-200, -200, 1480, 2400, grad("dk", (0, "#1B1F2B"), (1, "#12151D"))) + C(cx, cy, r + 60, "#5A6180") + C(cx, cy, r + 42, "#1D2130") + C(cx, cy, r + 20, rad("dkc", (0, "#0B0E15", 1), (1, "#141824", 1)))
    x0, y0 = pt(0, r - 34); x1, y1 = pt(mx, r - 34); LEN = math.radians(260) * (r - 34)
    o += f'<path d="M {x0:.1f} {y0:.1f} A {r - 34} {r - 34} 0 1 1 {x1:.1f} {y1:.1f}" fill="none" stroke="#2A3042" stroke-width="30"/><path id="{pid}-arc" d="M {x0:.1f} {y0:.1f} A {r - 34} {r - 34} 0 1 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="30" stroke-dasharray="{LEN:.1f}" stroke-dashoffset="{LEN:.1f}"/>'
    for v in range(0, 101, 10):
        p1, p2 = pt(v, r - 60), pt(v, r - 24); o += P(f"M {p1[0]:.1f} {p1[1]:.1f} L {p2[0]:.1f} {p2[1]:.1f}", sw=9 if v % 20 == 0 else 5, st=W_)
        if v % 20 == 0: p3 = pt(v, r - 112); o += TX(f"{p3[0]:.1f}", f"{p3[1] + 16:.1f}", v, 46, "#D5DAE8")
    o += G(pid + "-n", P(f"M {cx} {cy} L {cx + (r - 80) * math.cos(math.radians(140)):.1f} {cy + (r - 80) * math.sin(math.radians(140)):.1f}", sw=14, st=RED)) + C(cx, cy, 30, "#5A6180", 6)
    o += "".join(G(f"{pid}-v{k}", TX(cx, cy + 230, v, 170, W_), 1 if k == 0 else 0) for k, v in enumerate(VALS[pid])) + TX(cx, cy + 300, "LAUTSTÄRKE", 44, "#AEB6CC")
    return o, LEN
VALS = {"v7": (20, 40, 60, 80), "v8": (80, 90, 100)}
def setv(pid, k, frm, to, t, LEN, d=.28):
    tw(f"#{pid}-n", {"rotation": 2.6 * to, "svgOrigin": "540 800"}, t, d, {"rotation": 2.6 * frm, "svgOrigin": "540 800"}, "back.out(1.8)"); tw(f"#{pid}-arc", {"strokeDashoffset": LEN * (1 - to / 100)}, t, d, {"strokeDashoffset": LEN * (1 - frm / 100)}); q("click", t)
    if k: hide(f"#{pid}-v{k - 1}", t + .05); show(f"#{pid}-v{k}", t + .05)
a, b = s("Mach lauter") - L, s("Oma klopft") - L
o, LN = dial("v7"); sc("dial", a, b, o, 1.0, 1.06)
setv("v7", 0, 0, 20, a, LN)
for k, v in enumerate((40, 60, 80)): setv("v7", k + 1, v - 20, v, s(f"{v}.") - .05, LN); shake("dial", s(f"{v}."), 4 + 4 * k, 4)
# 8 Oma: Querschnitt oben/unten
a, b = s("Oma klopft") - L, s("Mit dem Besen") - L
def oma_room(): return grad("wom", (0, "#F2B8A0"), (1, "#F7D3B5"))
broom = P("M 0 330 V -240", sw=22) + P("M 0 330 V -240", sw=9, st="#C98F5B") + P("M -50 -240 H 50 L 74 -340 H -74 Z", "#E8B64C", 9) + "".join(P(f"M {x} -250 L {x * 1.4} -332", sw=4) for x in (-30, -10, 10, 30))
o = R(-200, -200, 1480, 2400, "#C98F6B") + R(-20, 130, 1120, 560, grad("wdu", (0, "#6C6FC0"), (1, "#9A8FD8")), 0, 10) + T(window(0, 0, 300, 360), 470, 230, .7) + speaker("o8-sp", 190, 680, .85) + T(plant(0, 0), 960, 690, .8) + R(-20, 690, 1120, 60, "#B98155", 0, 9) + R(-20, 750, 1120, 34, "#EDE3D3", 0, 8)
o += R(-20, 784, 1120, 620, oma_room(), 0, 10) + "".join(P(f"M {x} 800 V 1390", sw=5, st="#E9A38C") for x in range(40, 1100, 70)) + R(90, 900, 190, 230, "#8E5A3A", 6, 9) + R(108, 918, 154, 194, "#F7E9CC", 0, 5) + heart(185, 1015, 1.5) + T(lamp(0, 0), 930, 1400, .85) + P("M 690 1400 V 1250 Q 700 1180 790 1180 H 850 Q 900 1190 900 1250 V 1400 Z", "#B25E7E", 9) + R(-20, 1400, 1120, 700, "#A8784F", 0, 10)
o += fig("d8", 760, 686, .72, ("happy",), L="up", Rr="up") + G("b8", T(broom, 610, 1130, 1.0)) + fig("o8", 500, 1400, .86, ("grim",), "oma", "oma", "hip", "wide") + G("i8", impact(610, 792, 92))
sc("oma", a, b, o, 1.0, 1.05); bob("d8", a, b); beat("o8-sp", a, b); loop("#b8", {"y": 60}, a, b, .16); loop("#i8", {"opacity": 0}, a, b, .16, "none"); shake("oma", a + .3, 7, 5)
for k in range(6): q("thud", a + .16 + k * .32, g=.35)
# 9 Besen groß an der Decke
a, b = s("Mit dem Besen") - L, s("Die macht den Bass") - L
o = R(-200, -200, 1480, 2400, oma_room()) + "".join(P(f"M {x} 0 V 2000", sw=6, st="#E9A38C") for x in range(-40, 1200, 110)) + R(-200, -200, 1480, 560, "#EDE3D3", 0, 12) + G("c9", P("M 540 360 l -90 -70 l 30 -40 l -100 -60 M 540 360 l 80 -90 l -20 -50 l 110 -50 M 540 360 l 10 -120 l 40 -60", sw=9), 0) + G("b9", T(broom, 540, 1180, 2.35)) + G("i9", impact(540, 380, 210), 0) + G("l9", label(540, 1010, "BUMM!", 120, YEL, rot=-5), 0)
sc("besen", a, b, o, 1.0, 1.04); tw("#b9", {"y": 0}, a, .16, {"y": 200}, "power3.in"); show("#i9", a + .16); show("#c9", a + .16); pop("#l9", a + .2, 540, 1010, None); shake("besen", a + .16, 18, 6); q("thud", a + .16, g=.8); loop("#b9", {"y": 90}, a + .35, b, .2)
# 10 Bass
a, b = s("Die macht den Bass") - L, s("Der Hund") - L
bass = P("M 0 330 V -240", sw=26) + P("M 0 330 V -240", sw=11, st="#C98F5B") + P("M -50 330 H 50 L 74 430 H -74 Z", "#E8B64C", 9) + P("M -36 -240 h 72 l 10 -70 h -92 Z", "#8E5A3A", 8)
sc("bass", a, b, rays("#F6DDF0", "#EFC8E6") + fig("o10", 540, 1340, 1.45, ("coolflat",), "", "oma", "hold", "hip", head_ex=C(0, -98, 34, "#D8DCE4", 9) + P("M -84 4 Q -96 -84 0 -88 Q 96 -84 84 4 Q 62 -44 0 -46 Q -62 -44 -84 4 Z", "#D8DCE4", 9)) + G("g10", T(bass, 520, 960, 1.05, 62)) + G("l10", label(540, 300, "AM BASS: OMA", 88, YEL), 0) + G("nn10", note(180, 640, 1.8) + note(880, 600, 1.5)), 1.0, 1.06)
nod("o10", a, b, 9, .22); loop("#g10", {"rotation": -7, "svgOrigin": "520 960"}, a, b, .22); pop("#l10", a + .15, 540, 300); loop("#nn10", {"y": -34}, a, b, .22)
for k in range(3): q("thud", a + .1 + k * .4, g=.5)
# 10b Hund + Baby (neu in v3)
def hund(i, x, y, s_=1, mic=False):
    f = "#C98F5B"; sh = "#A66E47"
    head = P("M -30 -20 Q -64 40 -40 92 Q -14 70 4 20 Z", sh, 9) + P("M -40 10 Q -46 -60 20 -72 L 128 -150 Q 160 -150 150 -112 L 104 -56 L 156 -84 Q 176 -70 156 -50 L 84 6 Q 30 60 -40 10 Z", f, 10) + C(146, -138, 17, K) + P("M 14 -30 q 18 -20 36 -10", sw=9) + P("M 106 -58 L 88 -20", sw=7) + P("M -34 8 Q -86 50 -66 116 Q -20 100 -4 34 Z", sh, 9)
    return T(E(0, 2, 170, 20, "#000", ex='opacity=".25"') + G(i + "-t", P("M -120 -40 Q -210 -60 -190 -150", sw=30) + P("M -120 -40 Q -210 -60 -190 -150", sw=14, st=f)) + P("M -150 -10 Q -160 -190 -20 -250 L 70 -250 Q 110 -140 90 -10 Z", f, 10) + E(-70, -70, 88, 66, f, 10) + P("M 40 -170 V -12 h 44 M -90 -8 h 70", sw=11) + P("M -26 -246 L 84 -246", sw=30) + P("M -26 -246 L 84 -246", sw=14, st=RED) + C(40, -218, 15, YEL, 6) + G(i + "-h", f'<g transform="translate(26,-300)">{head}</g>'), x, y, s_)
micro = P("M 0 0 V 470", sw=16) + E(0, 478, 90, 18, K) + R(-26, -60, 52, 90, "#5B6276", 14, 9) + C(0, -84, 48, "#C9D0DC", 10) + P("M -40 -100 H 40 M -46 -78 H 46 M -20 -126 V -42 M 20 -126 V -42", sw=4)
a, z, b = s("Der Hund") - L, s("Der singt") - L, s("Das Baby") - L
yard = R(-200, -200, 1480, 1500, grad("fsky", (0, "#10163A"), (1, "#33437E"))) + stars_bg() + C(700, 520, 250, "#FFF0B8", 10) + C(620, 450, 44, "#EBD68C") + C(790, 600, 34, "#EBD68C") + C(740, 420, 22, "#EBD68C") + "".join(R(x, 900, 84, 330, "#8E5A3A", 0, 8) + P(f"M {x} 900 l 42 -46 l 42 46 Z", "#8E5A3A", 8) for x in range(-40, 1120, 92)) + R(-200, 1210, 1480, 1000, grad("grs", (0, "#4F9A57"), (1, "#2F6B3D")), 0, 9)
hut = P("M -170 0 V -230 L 0 -350 L 170 -230 V 0 Z", "#D9574B", 10) + P("M -200 -214 L 0 -360 L 200 -214", sw=34) + P("M -200 -214 L 0 -360 L 200 -214", sw=16, st="#7C322B") + P("M -80 0 V -120 Q 0 -210 80 -120 V 0 Z", "#2A1A14", 9) + label(0, -232, "BELLO", 40, W_, rot=0, pad=18)
sc("hund", a, z, yard + T(hut, 210, 1330, 1.05) + hund("hd", 640, 1370, 1.35) + G("au", TX(560, 300, "AUUUUH!", 150, W_, out=26), 0), 1.0, 1.06)
loop("#hd-h", {"rotation": -10, "svgOrigin": "20 -260"}, a, z, .25); loop("#hd-t", {"rotation": 14, "svgOrigin": "-120 -40"}, a, z, .12); pop("#au", a + .2, 560, 300, None); loop("#au", {"x": 14}, a + .45, z, .08); q("howl", a + .15)
sc("backg", z, b, rays("#D9F2E4", "#BFE6D0") + T(micro, 830, 860, 1.05) + hund("hs", 420, 1360, 1.45) + G("nb", note(200, 560, 1.7) + note(860, 560, 1.5)) + G("lb", label(540, 330, "BACKGROUND", 110, YEL), 0), 1.0, 1.05)
loop("#hs-h", {"rotation": 12, "svgOrigin": "20 -260"}, z, b, .2); loop("#hs-t", {"rotation": 18, "svgOrigin": "-120 -40"}, z, b, .1); pop("#lb", z + .15, 540, 330); loop("#nb", {"y": -34}, z, b, .2)
a, z, b = s("Das Baby") - L, s("Vor Rührung") - L, s("Glückwunsch") - L
kopf = C(0, 0, 210, W_, 14) + P("M -10 -206 q -30 -70 30 -86 q 50 0 30 44 q -20 26 -40 6", sw=13) + P("M -104 -34 l 58 22 l -58 24 M 104 -34 l -58 22 l 58 24", sw=14) + E(0, 92, 74, 66, K) + E(0, 126, 46, 28, "#F2727F") + R(-16, 30, 32, 24, W_, 5, 5) + E(-130, 60, 36, 24, "#FFB3C1") + E(130, 60, 36, 24, "#FFB3C1")
trn = lambda i: G(i, "".join(P(f"M {sx * 118} 6 Q {sx * 230} -40 {sx * 290} 90", sw=34, st="#3B86D8") + P(f"M {sx * 118} 6 Q {sx * 230} -40 {sx * 290} 90", sw=20, st="#8CCBFF") + "".join(P(f"M {sx * (300 + 16 * k)} {120 + 70 * k} q 14 26 0 38 q -14 -12 0 -38 Z", "#8CCBFF", 6, "#3B86D8") for k in range(3)) for sx in (-1, 1)))
o = R(-200, -200, 1480, 1500, grad("bab", (0, "#F9D5E5"), (1, "#FBE7D0"))) + "".join(T(P("M 0 -26 L 8 -8 L 27 -8 L 12 5 L 18 24 L 0 12 L -18 24 L -12 5 L -27 -8 L -8 -8 Z", "#FFFFFF", 0, ex='opacity=".7"'), x + (r_ % 2) * 90, 120 + r_ * 150) for r_ in range(8) for x in range(-60, 1200, 180)) + window(90, 330, 230, 290) + P("M 640 60 V 260 M 480 290 H 800", sw=9) + "".join(P(f"M {x} 290 V {y}", sw=6) + C(x, y + 26, 30, c, 7) for x, y, c in ((480, 380, YEL), (590, 420, "#8CCBFF"), (690, 390, "#FF8FA8"), (800, 430, "#7FD494"))) + floor(1240, "#C9A27C", "#A47C58")
bett = lambda: R(110, 1020, 860, 330, "#FFF6E8", 10, 0) + "".join(R(x, 940, 34, 420, "#F2ECE0", 10, 8) for x in range(150, 930, 104)) + R(80, 910, 920, 56, "#D9804F", 20, 10) + R(80, 1330, 920, 56, "#D9804F", 20, 10) + R(70, 880, 60, 560, "#B9663A", 14, 10) + R(950, 880, 60, 560, "#B9663A", 14, 10)
sc("baby", a, b, o + T(G("bk", kopf + trn("btr")), 540, 730, 1.05) + bett() + G("lr", label(540, 260, "GERÜHRT", 130, YEL), 0) + hearts("hb", ((200, 800, 2.0), (890, 760, 2.2))), 1.0, 1.07)
loop("#bk", {"rotation": 6, "transformOrigin": "50% 60%"}, a, b, .14); loop("#btr", {"y": 26}, a, b, .1); pop("#lr", z + .05, 540, 260); q("cry", a + .05); [hide(f"#hb{k}", 0) for k in (0, 1)]; [pop(f"#hb{k}", z + .1 + .15 * k, x, y, None) for k, (x, y) in enumerate(((200, 800), (890, 760)))]
# 11 Band
a, b = s("Glückwunsch") - L, s("Es klingelt") - L
o = R(-200, -200, 1480, 2400, grad("stg", (0, "#1A1030"), (1, "#4A2566"))) + "".join(G(f"l11{k}", f'<polygon points="{x},-60 {x2 - 190},1300 {x2 + 190},1300" fill="{c}" opacity=".3"/>') for k, (x, x2, c) in enumerate(((120, 230, "#5BC0FF"), (540, 540, "#FFD93D"), (960, 850, "#FF7AA8"))))
o += R(-200, 1240, 1480, 800, grad("stf", (0, "#6B4A8F"), (1, "#2A1A40")), 0, 10) + "".join(C(x, 1262, 14, "#FFE9A8", 5) for x in range(20, 1100, 80)) + speaker("s11", 60, 1250, 1.0) + speaker("s12", 1030, 1250, 1.0) + E(540, 1000, 250, 400, rad("glb", (0, "#F3DCFF", .95), (.7, "#E3B8FF", .6), (1, "#E3B8FF", 0)))
o += "".join(E(230 + 310 * k, 1340, 150, 24, "#FFF", ex='opacity=".22"') for k in range(3))
o += fig("n11", 230, 1335, 1.05, ("cool",), "nb", "pj", "knock", "hip") + fig("d11", 540, 1375, 1.15, ("happy",), L="up", Rr="up") + G("b11", T(broom, 745, 1070, .8)) + fig("o11", 890, 1335, 1.0, ("coolflat",), "", "oma", "wide", "hip", head_ex=C(0, -98, 34, "#D8DCE4", 9) + P("M -84 4 Q -96 -84 0 -88 Q 96 -84 84 4 Q 62 -44 0 -46 Q -62 -44 -84 4 Z", "#D8DCE4", 9))
o += G("l11", T(R(-440, -110, 880, 220, "#FFF", 8, 10) + TX(0, -22, "LIVE HEUTE NACHT:", 52, RED) + TX(0, 70, "DIE RUHESTÖRER", 92), 540, 330, 1, -3), 0)
# Körper der Figuren ist schwarz -> helle Bühnenwand dahinter
o = o.replace('id="n11"', 'id="n11"'); sc("band", a, b, o, 1.0, 1.06)
for f, d in (("n11", .21), ("d11", .21), ("o11", .21)): bob(f, a, b, -18, d)
beat("s11", a, b); beat("s12", a, b); pop("#l11", a + .15, 540, 330, "boom")
for k in range(3): loop(f"#l11{k}", {"opacity": .4, "x": (k - 1) * 60 + 30}, a, b, .3)
# 12 Klingel
a, b = s("Es klingelt") - L, s("Dein Nachbar steht") - L
names = ("DU", "NACHBAR", "OMA"); o = R(-200, -200, 1480, 2400, grad("kl", (0, "#CFD6E2"), (1, "#AEB8C9"))) + "".join(R(-100 + (r_ % 2) * 90 + c * 180, r_ * 90 - 40, 172, 82, "#C2CAD8", 4) for r_ in range(24) for c in range(-1, 8))
o += R(210, 330, 660, 900, "#000", 36, ex='opacity=".18" transform="translate(16,20)"') + R(210, 330, 660, 900, grad("klp", (0, "#F5F7FB"), (1, "#C9D0DC")), 36, 11) + "".join(P(f"M {360 + k * 45} 400 V 480", sw=11) for k in range(9))
for k, n in enumerate(names): y = 610 + k * 200; o += R(270, y - 60, 330, 120, W_, 10, 8) + TX(435, y + 18, n, 52) + (G("bt12", C(730, y, 62, "#FFD977", 10) + C(730, y, 42, "#F4C23E")) if k == 0 else C(730, y, 62, "#E3E7EF", 10) + C(730, y, 42, "#B9C1CF"))
o += G("w12", P("M 640 520 q -40 90 0 180 M 820 520 q 40 90 0 180", sw=13, st=RED), 0) + G("f12", P("M 1240 900 L 960 720", sw=150) + P("M 1240 900 L 960 720", sw=126, st="#BFD4F7") + P("M 985 735 L 775 628", sw=84) + P("M 985 735 L 775 628", sw=62, st=W_) + C(965, 722, 62, W_, 11)) + G("l12", label(540, 270, "DING DONG!", 116, YEL), 0)
sc("kling", a, b, o, 1.0, 1.06, "66% 32%"); tw("#f12", {"x": 0, "y": 0}, s("Es klingelt") - .06, .12, {"x": 200, "y": 130}, "power3.in"); tw("#bt12", {"scale": .88, "svgOrigin": "730 610"}, s("Es klingelt"), .1); show("#w12", s("Es klingelt")); loop("#w12", {"opacity": .1}, s("Es klingelt") + .1, b, .1, "none"); pop("#l12", s("Es klingelt") + .05, 540, 270, None); q("dingdong", s("Es klingelt"))
# 13 Tür
def hall():
    o = R(-200, -200, 1480, 2400, grad("hl", (0, "#F0DDB8"), (1, "#E2C592"))) + R(-200, 860, 1480, 400, "#C9A56B") + P("M -200 860 H 1300", sw=9) + floor(1240, "#9AA3B5", "#737C90")
    o += R(200, 190, 680, 1060, "#8E5A3A", 6, 12) + R(240, 230, 600, 1020, grad("hin", (0, "#7D9BC4"), (1, "#B9CCE4")), 0, 9) + R(240, 1130, 600, 120, "#9AA3B5", 0, 7) + R(680, 400, 140, 190, W_, 4, 7) + TX(750, 485, "RUHE", 42, RED) + TX(750, 540, "ab 22 Uhr", 26) + C(320, 420, 90, rad("lampg", (0, "#FFE9A8", .75), (1, "#FFE9A8", 0))) + C(320, 420, 34, "#FFF3C4", 7)
    return o + R(-30, 210, 230, 1050, "#A9714A", 6, 12) + R(10, 280, 150, 360, "#94603C", 6, 7) + R(10, 720, 150, 400, "#94603C", 6, 7) + C(165, 740, 20, YEL, 7) + R(290, 1262, 500, 90, "#5C8A63", 10, 9) + TX(540, 1324, "HALLO", 54, "#E8F5E0")
a, b = s("Dein Nachbar steht") - L, s("Keine Zeit") - L
slip = "".join(E(dx, -8, 42, 18, "#C58AE0", 8) + E(dx, -24, 12, 14, W_, 5) for dx in (-60, 60))
sc("tuer", a, b, hall() + fig("n13", 520, 1240, 1.25, ("angry",), "nb", "pj", "fist", "down") + T(slip, 520, 1240, 1.25) + G("s13", TX(170, 640, "#", 120, RED, out=20, oc=W_) + TX(860, 700, "!", 130, RED, out=20, oc=W_)) + G("l13", label(770, 1060, "3:04 UHR", 70, W_, rot=4), 0) + G("p13", label(540, 260, "SCHLAFANZUG", 104, YEL), 0), 1.0, 1.07)
armrot("n13", "L", 22, a, b, .13); nod("n13", a, b, 5, .13); loop("#s13", {"y": -20}, a, b, .15); pop("#l13", a + .5, 770, 1060); pop("#p13", s("Im Schlaf"), 540, 300); q("door", a)
# 14 so schnell: Treppenhaus-Sprint
a, m, b = s("Keine Zeit") - L, s("so sehr") - L, s("Er schreit") - L
o = R(-200, -200, 1480, 2400, grad("hl", (0, "#F0DDB8"), (1, "#E2C592"))) + G("bg14", "".join(R(x, 420, 210, 560, "#A9714A", 6, 10) + C(x + 180, 720, 14, YEL, 5) + TX(x + 105, 520, str(k + 1), 60, "#F0DDB8") for k, x in enumerate(range(-100, 3400, 380)))) + R(-200, 980, 1480, 60, "#C9A56B", 0, 8) + floor(1040, "#9AA3B5", "#737C90")
o += G("ln14", "".join(P(f"M {x} {y} h {w_}", sw=12, st=W_) for x, y, w_ in ((40, 640, 190), (-20, 800, 260), (60, 960, 170), (10, 1110, 230)))) + G("n14g", T(fig("n14", 0, 0, 1.25, ("angry",), "nb", "pj", "fist", "point", "walk"), 600, 1260, 1, 9)) + G("l14", label(540, 300, "12 SEKUNDEN", 100, YEL), 0)
sc("lauf", a, m, o, 1.0, 1.03); tw("#bg14", {"x": -1500}, a, m - a, ease="none"); loop("#n14g", {"y": -46}, a, m, .1); loop("#ln14", {"x": -60}, a, m, .08, "none"); pop("#l14", a + .3, 540, 300)
for k in range(9): q("step", a + k * .16)
sc("herz", m, b, rays("#E9EFFB", "#D7E4F5") + fig("n15", 640, 1330, 1.42, ("grim",), "nb", "pj", "hip", "hip") + T(slip, 640, 1330, 1.42) + fig("d15", 250, 1330, 1.0, ("touched",), L="down", Rr="hold") + G("h15", heart(250, 640, 1.9), 0) + G("l15", label(560, 270, "NUR FÜR DICH", 100, YEL), 0), 1.0, 1.05)
pop("#h15", m + .3, 250, 640); loop("#h15", {"y": -24}, m + .6, b, .25); pop("#l15", m + .7, 560, 290); nod("n15", m, b, 4, .15)
# 15 Türspion
def spy(pid, bub):
    o = R(-200, -200, 1480, 2400, grad("dr", (0, "#8E5A3A"), (1, "#6E4329"))) + "".join(P(f"M {x} -100 Q {x + 26} 900 {x} 2000", sw=6, st="#5E3823", ex='opacity=".6"') for x in range(-40, 1200, 95))
    o += C(540, 800, 452, "#C9A24A", 14) + C(540, 800, 414, "#8F7030", 9)
    cl = f'<clipPath id="{pid}-cp"><circle cx="540" cy="800" r="400"/></clipPath>'
    inn = R(100, 380, 900, 900, "#F0DDB8") + P("M 140 1200 Q 540 1000 940 1200 V 1300 H 140 Z", "#9AA3B5", 8) + P("M 220 420 Q 160 800 240 1140 M 860 420 Q 920 800 840 1140", sw=9) + R(420, 470, 240, 120, W_, 4, 6) + TX(540, 548, "AUSGANG", 44, "#3F9A57") + fig(pid, 540, 1650, 1.5, ("angry",), "nb", "pj", "fist", "fist", shadow=False)
    return o + cl + f'<g clip-path="url(#{pid}-cp)">{inn}</g>' + P("M 250 620 Q 330 480 470 440", sw=22, st=W_, ex='opacity=".55"') + C(540, 800, 400, "none", 10) + G(pid + "-b", bubble(540, 300, *bub), 0)
def spyanim(pid, a, b): nod(pid, a, b, 7, .12); armrot(pid, "L", 18, a, b, .12); armrot(pid, "R", -18, a, b, .14)
a, b = s("Er schreit") - L, s("Du hörst") - L
sc("spion", a, b, spy("n16", ("HRMPF GRMBL!!", 84)), 1.0, 1.06); spyanim("n16", a, b); pop("#n16-b", a + .3, 540, 370); q("grumble", a + .1, d=b - a - .1)
# 16 Du tanzt
a, b = s("Du hörst") - L, s("Bestimmt") - L
sc("tanz", a, b, room_du(pid="r17") + fig("d17", 640, 1420, 1.5, ("happy",), L="up", Rr="wave") + G("nn17", note(420, 560, 1.9) + note(880, 480, 1.6) + note(330, 860, 1.4)), 1.0, 1.05)
bob("d17", a, b, -26, .2); nod("d17", a, b, 12, .2); armrot("d17", "R", 30, a, b, .2, 6); armrot("d17", "L", -30, a, b, .2, 6); beat("r17-sp", a, b); bulbs("r17", a, b); loop("#nn17", {"y": -50, "rotation": 4}, a, b, .3)
# 17 Türspion mit Wunsch
a, b = s("Bestimmt") - L, s("Dreh auf") - L
sc("wunsch", a, b, spy("n18", ("LAUTER BITTE!", 80, 0, 90)) + G("h18", heart(845, 300, 1.7), 0), 1.0, 1.06); spyanim("n18", a, b); pop("#n18-b", s("Bestimmt") + .25, 540, 370); pop("#h18", s("Bestimmt") + .5, 845, 300)
# 18 auf 100
a, b = s("Dreh auf") - L, s("Guck aus") - L
o, LN = dial("v8", "#FF5A4D"); sc("dial2", a, b, o, 1.0, 1.1); setv("v8", 0, 78, 80, a, LN, .1); setv("v8", 1, 80, 90, a + .16, LN, .14); setv("v8", 2, 90, 100, a + .36, LN, .16); shake("dial2", a + .42, 20, 12); q("boom", a + .42)
# 19 Blick aus dem Fenster (du von hinten)
def facade(pid, cols=4, rows=6, x0=150, y0=250, w=170, h=140, gx=205, gy=185):
    o = R(-200, -200, 1480, 2400, grad("fsky", (0, "#10163A"), (1, "#33437E"))) + stars_bg(50, 300) + moon(930, 60, 50) + R(60, 160, 960, 1900, grad("fac", (0, "#B9786A"), (1, "#8F5650")), 0, 12) + R(30, 130, 1020, 50, "#7A443E", 4, 10)
    o += "".join(R(70 + (r_ % 2) * 30 + c * 60, 190 + r_ * 26, 54, 20, "#A3675B", 2, ex='opacity=".55"') for r_ in range(60) for c in range(0, 15))
    for k in range(cols * rows):
        x = x0 + (k % cols) * gx; y = y0 + (k // cols) * gy
        o += R(x, y, w, h, "#232B52", 3, 9) + G(f"{pid}{k}", R(x, y, w, h, "#FFDB7A", 3, 9) + f'<svg x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" viewBox="0 0 {w - 8} {h - 8}">' + T(fig(f"{pid}f{k}", 0, 0, .42, ("angry",), ("nb", "", "oma", "cap")[k % 4], ("pj", "", "oma", "pj")[k % 4], "down", "fist", shadow=False), w / 2 - 14, 318) + "</svg>" + R(x, y, w, h, "none", 3, 9), 0) + R(x - 12, y + h + 2, w + 24, 14, "#EDE3D3", 3, 6)
    return o
a, b = s("Guck aus") - L, s("Das ganze Haus") - L
o = facade("f19") + f'<path d="M -200 -200 H 1300 V 2200 H -200 Z M 130 150 V 1130 H 950 V 150 Z" fill="{grad("wdu", (0, "#6C6FC0"), (1, "#9A8FD8"))}" fill-rule="evenodd"/>' + R(130, 150, 820, 980, "none", 4, 44, "#F2ECE0") + R(108, 128, 864, 1024, "none", 6, 9) + R(152, 172, 776, 936, "none", 2, 7) + R(70, 1140, 940, 50, "#F2ECE0", 8, 9)
o += P("M 40 60 Q 200 500 30 1130 L -100 1130 V 60 Z", "#E5695E", 9) + P("M 1040 60 Q 880 500 1050 1130 L 1180 1130 V 60 Z", "#E5695E", 9) + P("M -100 70 H 1200", sw=20, st="#8E5A3A")
back = P("M 0 -452 L 0 -236", sw=26) + arm("d19-aL", -1, *ARM["hip"]) + arm("d19-aR", 1, *ARM["hip"]) + C(0, -526, 78, W_, 11)
sc("raus", a, b, o + T(G("d19", back), 540, 1990, 1.7), 1.0, 1.12, "50% 35%"); tw("#d19", {"y": 0}, a, .4, {"y": 160}, "back.out(1.5)")
for k in range(3): show(f"#f19{(5, 10, 14)[k]}", a + .4 + k * .2); q("click", a + .4 + k * .2)
# 20-22 Fassade: Lichter an, Zähler, winken
a, z, b = s("Das ganze Haus") - L, e("Das ganze Haus") - .85, s("Mit der Faust") - L
cnt = G("c20", T(R(-190, -130, 380, 260, W_, 8, 11) + "".join(G(f"c20-{k}", TX(0, 36, v, 170, RED), 1 if k == 0 else 0) for k, v in enumerate((3, 8, 15, 20, 24))) + TX(0, 102, "FENSTER", 54), 540, 760, 1.15, -3), 0)
sc("haus", a, b, facade("f20") + cnt + G("w20", bubble(540, 560, "HUHU!", 130), 0), 1.0, 1.06)
od = list(range(24)); random.Random(2).shuffle(od)
for k, i in enumerate(od): t = a + .08 + k * (z - a - .15) / 24; show(f"#f20{i}", t); q("click", t, g=.5); loop(f"#f20f{i}-aR", {"rotation": 26, "svgOrigin": "52 -396"}, t, b, .13 + (i % 3) * .02)
pop("#c20", z, 540, 760, "pop")
for k in range(1, 5): t = z + .1 + k * .11; hide(f"#c20-{k - 1}", t); show(f"#c20-{k}", t); q("tick", t)
hide("#c20", s("Alle winken") - L); pop("#w20", s("Alle winken") - .02, 540, 560)
# 23 Fäuste (eigene Szene: vier Fenster, vier Fäuste)
a, b = s("Mit der Faust") - L, s("So nette") - L
def fist(col): return P("M 0 330 V 60", sw=112) + P("M 0 330 V 60", sw=90, st=col) + R(-82, -90, 164, 150, W_, 40, 11) + "".join(P(f"M {-41 + k * 41} -86 V -14", sw=9) for k in range(3)) + P("M -78 8 Q 0 44 44 6", W_, 11)
o = R(-200, -200, 1480, 2400, "#A3675B") + "".join(R(-120 + (r_ % 2) * 80 + c * 160, r_ * 70 - 60, 150, 60, "#B9786A", 4) for r_ in range(30) for c in range(9))
for k, (x, y, c) in enumerate(((60, 230, "#BFD4F7"), (560, 230, "#E58BB8"), (60, 800, "#9ED8B0"), (560, 800, "#FFC98A"))): o += R(x, y, 460, 500, "#FFDB7A", 6, 14) + f'<svg x="{x + 7}" y="{y + 7}" width="446" height="486" viewBox="0 0 446 486">{G(f"fs{k}", T(fist(c), 223, 230, 1.15))}</svg>' + R(x, y, 460, 500, "none", 6, 26, "#F2ECE0") + R(x - 12, y - 12, 484, 524, "none", 8, 8) + R(x + 13, y + 13, 434, 474, "none", 3, 6)
sc("faust", a, b, o, 1.0, 1.05)
for k in range(4): tw(f"#fs{k}", {"y": 0}, a + k * .07, .16, {"y": 420}, "back.out(2)"); loop(f"#fs{k}", {"rotation": 9, "svgOrigin": "223 480"}, a + .3 + k * .05, b, .1); q("pop", a + k * .07)
# 24 nette Nachbarn
a, b = s("So nette") - L, s("Eier") - L
o = R(-200, -200, 1480, 2400, "#A3675B") + "".join(R(-120 + (r_ % 2) * 80 + c * 160, r_ * 70 - 60, 150, 60, "#B9786A", 4) for r_ in range(30) for c in range(9)) + R(150, 260, 780, 980, grad("wdu", (0, "#6C6FC0"), (1, "#9A8FD8")), 6, 14) + f'<svg x="150" y="260" width="780" height="980" viewBox="150 260 780 980">{T(shelf(0, 0), 800, 1200, 1.0)}{R(210, 330, 170, 200, "#20243A", 4, 8)}{note(280, 440, 1.2, "#FF7AA8")}{fig("d24", 540, 1720, 1.75, ("touched",), L="hold", Rr="wave", shadow=False)}</svg>' + R(150, 260, 780, 980, "none", 6, 40, "#F2ECE0") + R(130, 240, 820, 1020, "none", 8, 9) + R(170, 280, 740, 940, "none", 3, 7) + R(90, 1250, 900, 54, "#F2ECE0", 8, 9)
sc("nett", a, b, o + hearts("h24", ((170, 700, 1.9), (900, 560, 2.2), (240, 380, 1.5), (850, 900, 1.6))), 1.0, 1.06)
armrot("d24", "R", 26, a, b, .18, 6); nod("d24", a, b, 7, .3)
for k in range(4): tw(f"#h24{k}", {"y": -200, "opacity": 0}, a + .1 + k * .3, 1.4, {"y": 30, "opacity": 1}, "power1.in")
# 24b Eier, Vermieter, Hausmeister (neu in v3)
a, z, b = s("Eier fliegen") - L, s("Das Catering") - L, s("Der Vermieter") - L
def splat(i, x, y, s_): return G(i, T(P("M -120 0 Q -150 -80 -70 -90 Q -40 -160 30 -110 Q 110 -140 110 -50 Q 170 0 110 50 Q 130 150 90 230 Q 70 250 66 190 Q 50 110 10 100 Q 0 230 -24 270 Q -50 260 -44 150 Q -120 120 -120 0 Z", W_, 9) + C(4, -18, 56, "#FFC93C", 8) + E(-14, -38, 16, 10, "#FFF3C4") + P("M -130 -120 l -30 -26 l 34 -8 Z M 130 -110 l 38 -20 l -8 34 Z", "#F7E3C8", 6), x, y, s_), 0)
EI = ((330, 480, 1.25), (740, 420, 1.05), (620, 820, 1.35), (290, 900, .95))
sc("eier", a, z, R(-200, -200, 1480, 2400, grad("wdu", (0, "#6C6FC0"), (1, "#9A8FD8"))) + window(110, 220, 860, 960) + "".join(splat(f"ei{k}", *v) for k, v in enumerate(EI)) + P("M 40 60 Q 150 500 20 1230 L -100 1230 V 60 Z", "#E5695E", 9) + P("M 1040 60 Q 930 500 1060 1230 L 1180 1230 V 60 Z", "#E5695E", 9) + P("M -100 70 H 1200", sw=20, st="#8E5A3A"), 1.0, 1.05)
for k, (x, y, _) in enumerate(EI): t = a + .12 + k * .25; tw(f"#ei{k}", {"opacity": 1, "scale": 1, "svgOrigin": f"{x} {y}"}, t, .1, {"opacity": 0, "scale": .2, "svgOrigin": f"{x} {y}"}, "power3.in"); shake("eier", t + .08, 9, 2); q("splat", t + .08)
teller = E(0, 0, 150, 34, "#DDE3EE", 10) + E(0, -8, 108, 20, W_, 6) + P("M -86 -14 Q -90 -50 -30 -46 Q 0 -72 40 -46 Q 96 -46 84 -12 Q 0 10 -86 -14 Z", W_, 8) + P("M -36 -40 Q 0 -84 36 -40 Z", "#FFC93C", 8)
sc("cater", z, b, rays("#FFE9C7", "#FFD9A0") + fig("dc", 540, 1345, 1.4, ("happy",), L="hold", Rr="hold", tl=T(teller, -30, -14, .85), tr=T(teller, 30, -14, .85)) + G("lc", label(540, 320, "GRATIS BUFFET", 104, YEL), 0), 1.0, 1.06); bob("dc", z, b, -18, .2); pop("#lc", z + .15, 540, 320, "ding")
a, z, z2, b = s("Der Vermieter") - L, s("14 Mal") - L, s("Der will dich") - L, s("Der Hausmeister") - L
han = R(-270, -480, 540, 1000, "#15161B", 60, 0) + R(-246, -456, 492, 952, grad("anr", (0, "#3D4F96"), (1, "#1B2350")), 42, 0) + R(-60, -440, 120, 26, "#15161B", 13) + C(0, -190, 118, W_, 10) + f'<g transform="translate(0,-190) scale(1.3)">{face("angry")}</g>' + P("M -108 -236 Q -96 -330 0 -334 Q 96 -330 108 -236 Q 0 -286 -108 -236 Z", "#8D95AA", 9) + TX(0, 30, "VERMIETER", 74, W_) + TX(0, 92, "ruft an …", 46, "#C9D3F5") + C(-120, 330, 72, RED, 8) + C(120, 330, 72, "#4CC26B", 8) + P("M -158 344 Q -120 306 -82 344", sw=20, st=W_) + P("M 92 306 Q 96 356 148 360", sw=20, st=W_)
sc("verm", a, b, rays("#E4E0FA", "#CFC8F3") + G("hy", T(han, 540, 760, 1.0)) + G("wv", P("M 200 420 q -70 100 0 200 M 140 380 q -100 140 0 280 M 880 420 q 70 100 0 200 M 940 380 q 100 140 0 280", sw=15, st=RED)) + G("c14", T(C(0, 0, 130, RED, 12) + "".join(G(f"vn{k}", TX(0, 52, v, 150, W_), 1 if k == 0 else 0) for k, v in enumerate((3, 7, 11, 14))), 850, 330), 0) + G("lv", label(540, 1010, "BOOKING-ANFRAGE", 84, YEL), 0), 1.0, 1.07)
loop("#hy", {"rotation": 3, "svgOrigin": "540 760"}, a, b, .06, "none"); tw("#hy", {"rotation": -3, "svgOrigin": "540 760"}, a); loop("#wv", {"opacity": .15}, a, b, .12, "none"); q("ring", a + .05); q("ring", z + .1); pop("#c14", z, 850, 330)
for k in range(1, 4): t = z + .1 + k * .14; hide(f"#vn{k - 1}", t); show(f"#vn{k}", t); q("tick", t)
pop("#lv", z2 + .1, 540, 1010)
a, m, z, z2, z3, b = s("Der Hausmeister") - L, s("dreht dir"), s("Er will es") - L, s("Pech") - L, s("Deine Box hat") - L, s("Die Polizei") - L
kelb = R(-200, -200, 1480, 1500, grad("kel", (0, "#B7BFCC"), (1, "#8D96A8"))) + "".join(R(-120 + (r_ % 2) * 80 + c_ * 160, r_ * 84 - 60, 150, 74, "#A5AEBE", 4) for r_ in range(16) for c_ in range(9)) + floor(1240, "#7C8494", "#5D6474") + P("M 720 -60 V 330 M 800 -60 V 330", sw=22) + R(560, 330, 400, 640, grad("sik", (0, "#EEF1F6"), (1, "#C6CDD9")), 12, 11) + label(760, 400, "STROM", 60, YEL, rot=0, pad=24) + "".join(R(600 + k * 84, 500, 60, 130, "#23262F", 6, 7) + R(612 + k * 84, 520, 36, 46, "#E3E7EF", 4, 5) for k in range(4)) + R(690, 700, 140, 210, "#23262F", 12, 9) + C(620, 930, 12, "#6BE585", 4)
hebel = G("hbl", P("M 760 805 V 690", sw=40) + P("M 760 805 V 690", sw=22, st=RED) + C(760, 684, 34, RED, 9))
hm = lambda i, x, y, s_: fig(i, x, y, s_, ("cool",), "hm", "hm", "hip", "wave")
sc("hausm", a, z, kelb + hebel + hm("hmm", 340, 1330, 1.35) + G("nacht", R(-200, -200, 1480, 2400, "#070A1C", ex='opacity=".62"'), 0) + G("klk", TX(700, 270, "KLACK!", 150, YEL, out=26), 0), 1.0, 1.05)
t = e("dreht dir") - .5; tw("#hbl", {"rotation": 180, "svgOrigin": "760 805"}, t, .14, ease="power3.in"); q("thud", t + .12, g=.7); show("#nacht", t + .14); pop("#klk", t + .14, 700, 270, None); q("down", t + .14); nod("hmm", a, z, 5, .25)
git = P("M -30 20 Q -150 10 -140 110 Q -150 180 -190 230 Q -210 380 0 380 Q 210 380 190 230 Q 150 180 140 110 Q 150 10 30 20 Z", "#D9944F", 11) + C(0, 170, 52, "#3A261C", 9) + R(-60, 280, 120, 26, "#3A261C", 5, 5) + R(-22, -330, 44, 440, "#6E4329", 4, 9) + P("M -34 -330 H 34 L 44 -430 H -44 Z", "#3A261C", 9) + "".join(P(f"M {x} -400 V 290", sw=3, st="#F4F1E8") for x in (-11, 0, 11)) + "".join(C(sx * 52, y, 11, "#E3E7EF", 5) for sx in (-1, 1) for y in (-410, -370))
sc("unpl", z, z2, rays("#FFE3C2", "#FFD09A") + fig("du", 540, 1345, 1.4, ("happy",), L="hip", Rr="hold") + G("gt", T(git, 520, 900, .8, 62)) + G("lu", label(540, 320, "UNPLUGGED", 116, YEL), 0) + G("nu", note(170, 620, 1.7) + note(880, 560, 1.6)), 1.0, 1.06); pop("#lu", z + .15, 540, 320); nod("du", z, z2, 9, .22); loop("#gt", {"rotation": -4, "svgOrigin": "520 900"}, z, z2, .22); loop("#nu", {"y": -34}, z, z2, .22); q("strum", z + .1); q("strum", z + .5)
akku = G("ak", T(R(-170, -80, 330, 160, "#1B1E27", 22, 11) + R(164, -34, 26, 68, "#1B1E27", 6, 8) + "".join(R(-146 + k * 74, -56, 60, 112, "#6BE585", 8) for k in range(4)), 330, 420, 1.1, -3) + TX(330, 570, "100 %", 90, "#6BE585", out=20), 0)
sc("akku", z2, b, room_du(party=False, box=False, pid="r40") + R(-200, -200, 1480, 2400, "#070A1C", ex='opacity=".62"') + C(330, 1120, 520, rad("akg", (0, "#6BE585", .5), (1, "#6BE585", 0))) + E(760, 1040, 260, 440, rad("glw", (0, "#DDE6FF", .75), (1, "#DDE6FF", 0))) + speaker("r40-sp", 330, 1330, 1.25) + fig("dk4", 760, 1410, 1.3, ("smug", "happy"), L="hip", Rr="hip") + akku, 1.0, 1.06)
pop("#ak", z3 + .05, 330, 420, "ding"); face_to("dk4", "smug", "happy", z3); beat("r40-sp", z3, b); bob("dk4", z3, b, -22, .2)
# 25/26 Polizei
def nstreet(pid):
    o = R(-200, -200, 1480, 1300, grad("fsky", (0, "#10163A"), (1, "#33437E"))) + stars_bg() + moon(860, 230, 70) + clouds(230, 300, 1.2, "#4A5A9A", .8)
    r = random.Random(5); x = -60
    for k in range(6):
        w = 200; h = r.randint(380, 620); o += R(x, 1010 - h, w, h, r.choice(("#4A5288", "#5A4E86", "#3F4A78")), 0, 9) + "".join(R(x + 26 + c * 58, 1040 - h + q_ * 76, 34, 44, r.choice(("#FFDB7A", "#2A3158", "#FFDB7A")), 2, 5) for c in range(3) for q_ in range(int(h / 76) - 1)); x += w
    return o + R(-200, 1010, 1480, 60, "#8D95AA", 0, 8) + R(-200, 1070, 1480, 1200, grad("nrd", (0, "#4C5266"), (1, "#383D4E"))) + "".join(R(x, 1390, 150, 20, "#E9ECF5", 4) for x in range(-100, 1200, 260))
def van(pid):
    wh = lambda x, k: T(G(f"{pid}-w{k}", C(0, 0, 62, "#1B1D24", 9) + C(0, 0, 32, "#D9DEE8", 6) + "".join(P(f"M 0 0 L {28 * math.cos(a_):.1f} {28 * math.sin(a_):.1f}", sw=6) for a_ in (0, 1.257, 2.513, 3.77, 5.027))), x, -62)
    return E(0, 2, 400, 24, "#000", ex='opacity=".3"') + P("M -370 -80 V -330 Q -360 -390 -300 -394 H 130 Q 180 -392 220 -340 L 290 -240 L 350 -220 Q 376 -210 376 -170 V -80 Z", grad("van", (0, "#F4F7FC"), (1, "#C6CFDF")), 11) + P("M -366 -210 H 374 V -130 H -368 Z", "#1E5FD0", 7) + P("M -366 -130 H 374 V -110 H -368 Z", "#D9E84A", 5) + P("M 60 -350 H 130 Q 160 -350 190 -310 L 240 -240 H 60 Z", "#BFE3F5", 8) + R(-320, -350, 160, 110, "#BFE3F5", 10, 8) + R(-140, -350, 170, 110, "#BFE3F5", 10, 8) + TX(-100, -150, "POLIZEI", 70, W_) + R(336, -200, 38, 34, "#FFF3B0", 6, 6) + R(-90, -424, 150, 32, "#23262F", 8, 7) + G(pid + "-la", R(-84, -446, 62, 36, "#3D8BFF", 10, 7)) + G(pid + "-lb", R(-8, -446, 62, 36, "#3D8BFF", 10, 7)) + wh(-230, 1) + wh(230, 2)
def blue(pid, x, y, r): return G(pid + "-ga", C(x - 60, y, r, rad("blg", (0, "#4FA0FF", .85), (1, "#4FA0FF", 0)))) + G(pid + "-gb", C(x + 60, y, r, rad("blg", (0, "#4FA0FF", .85), (1, "#4FA0FF", 0))), 0)
a, z, b = s("Die Polizei") - L, s("Die bringen") - L, s("Zwei Mann") - L
sc("pol", a, z, nstreet("s25") + G("v25", T(van("v25"), 540, 1300, 1.12) + blue("v25", 525, 810, 300)), 1.0, 1.06)
tw("#v25", {"x": 0}, a, .5, {"x": -1200}, "power2.out"); [tw(f"#v25-w{k}", {"rotation": 900, "svgOrigin": "0 0"}, a, .8) for k in (1, 2)]; q("siren", a, d=b - a)
def blink(p, a, b): loop(f"#{p}-ga", {"opacity": 0}, a, b, .16, "none"); loop(f"#{p}-gb", {"opacity": 1}, a, b, .16, "none")
blink("v25", a, z)
ball = P("M 0 -420 V -170", sw=9) + C(0, 0, 170, grad("dsc", (0, "#F4F7FC"), (1, "#8FA0C8")), 11) + "".join(P(f"M {-170 * math.cos(math.radians(v)):.0f} {170 * math.sin(math.radians(v)):.0f} H {170 * math.cos(math.radians(v)):.0f}", sw=5) for v in (-60, -38, -18, 0, 18, 38, 60)) + "".join(f'<ellipse cx="0" cy="0" rx="{r_}" ry="170" fill="none" stroke="{K}" stroke-width="5"/>' for r_ in (40, 88, 132)) + "".join(C(x, y, 11, W_) for x, y in ((-60, -80), (20, -30), (70, 60), (-90, 40)))
o = R(-200, -200, 1480, 2400, grad("dsk", (0, "#141A44"), (1, "#2C2F78"))) + "".join(G(f"dr{k}", f'<polygon points="540,480 {540 + 1700 * math.cos(math.radians(a_)):.0f},{480 + 1700 * math.sin(math.radians(a_)):.0f} {540 + 1700 * math.cos(math.radians(a_ + 12)):.0f},{480 + 1700 * math.sin(math.radians(a_ + 12)):.0f}" fill="{("#4FA0FF", "#A9D0FF")[k % 2]}" opacity=".35"/>') for k, a_ in enumerate(range(0, 360, 30))) + R(-200, 1200, 1480, 1000, "#3B4090", 0, 9)
o += G("bl26", T(ball, 540, 380, .85)) + T(van("v26"), 270, 1290, .66) + blue("v26", 262, 1000, 240) + E(780, 1335, 190, 26, "#8FA6FF", ex='opacity=".5"') + fig("d26", 780, 1335, .92, ("happy",), L="up", Rr="wave", shadow=False) + G("l26", label(540, 640, "DISCOLICHT", 104, YEL), 0)
# heller Lichtkegel hinter der schwarzen Figur
o = o.replace(f'{E(780, 1335, 190, 26, "#8FA6FF", ex=chr(111) + "pacity=" + chr(34) + ".5" + chr(34))}', E(780, 1040, 250, 330, "#B9CCFF", ex='opacity=".75"') + E(780, 1335, 190, 26, "#8FA6FF"))
sc("disco", z, b, o, 1.0, 1.06); blink("v26", z, b); bob("d26", z, b, -24, .2); nod("d26", z, b, 10, .2); pop("#l26", s("Discolicht") - .05, 540, 640)
for k in range(12): loop(f"#dr{k}", {"opacity": .1}, z + (k % 2) * .16, b, .16, "none")
# 27 Zwei Mann
a, b = s("Zwei Mann") - L, s("Die machen bei") - L
sc("zwei", a, b, rays("#DDEBFF", "#C4DBFA") + fig("p27", 330, 1335, 1.35, ("flat",), "cop", "cop", "hip", "hip") + fig("q27", 760, 1335, 1.35, ("coolflat",), "cop", "cop", "hip", "hip") + G("l27", label(540, 330, "2 GÄSTE MEHR", 100, YEL), 0), 1.0, 1.05); tw("#p27", {"y": 0}, a, .22, {"y": 160}, "back.out(1.6)"); tw("#q27", {"y": 0}, a + .1, .22, {"y": 160}, "back.out(1.6)"); pop("#l27", a + .4, 540, 330); q("step", a + .05); q("step", a + .15)
# 28 Türsteher
a, b = s("Die machen bei") - L, s("Deine Box nehmen") - L
rope = "".join(R(x - 10, 1050, 20, 250, "#D9AE3F", 6, 7) + C(x, 1040, 22, "#F4C23E", 7) + E(x, 1304, 46, 14, "#D9AE3F", 7) for x in (330, 750)) + P("M 330 1080 Q 540 1240 750 1080", sw=34) + P("M 330 1080 Q 540 1240 750 1080", sw=20, st="#C8344A")
sc("steher", a, b, hall() + fig("p28", 160, 1330, 1.3, ("coolflat",), "cop", "cop", "down", "hold") + fig("q28", 920, 1330, 1.3, ("coolflat",), "cop", "cop", "hold", "down") + fig("n28", 540, 1235, 1.0, ("grim",), "nb", "pj", "hip", "hip") + rope + G("l28", label(540, 290, "TÜRSTEHER", 110, YEL), 0), 1.0, 1.05); pop("#l28", a + .3, 540, 290); nod("n28", a, b, 5, .15); nod("p28", a, b, 4, .4)
# 29 Box weg
a, b = s("Deine Box nehmen") - L, s("Die wollen zu") - L
sc("box", a, b, room_du(pid="r29", box=False) + G("g29", fig("p29", 330, 1420, 1.2, ("flat",), "cop", "cop", "down", "point", "walk") + fig("q29", 900, 1420, 1.2, ("flat",), "cop", "cop", "point", "down", "walk") + speaker("s29", 615, 1150, 1.0)) + fig("d29", 150, 1450, 1.25, ("smile", "happy"), L="down", Rr="wave"), 1.0, 1.05)
tw("#g29", {"x": 420}, a + .3, b - a - .3, ease="none"); loop("#g29", {"y": -16}, a, b, .16); armrot("d29", "R", 26, a, b, .18, 6); face_to("d29", "smile", "happy", a + .7)
for k in range(7): q("step", a + .1 + k * .3)
# 30 Wache tanzt
a, b = s("Die wollen zu") - L, s("Du kriegst") - L
o = R(-200, -200, 1480, 1500, grad("wch", (0, "#A9C4E8"), (1, "#D3E2F5"))) + floor(1130, "#9AA3B5", "#737C90") + R(330, 260, 420, 130, "#1E5FD0", 10, 10) + TX(540, 352, "WACHE", 92, W_) + R(60, 480, 220, 280, "#F2ECE0", 4, 9) + TX(170, 545, "GESUCHT", 38, RED) + fig("x30", 170, 990, .5, ("smile",), "nb", shadow=False).replace('<g transform="translate(170', '<g opacity="0" transform="translate(170') + C(170, 645, 50, W_, 8) + TX(170, 668, "?", 62) + R(790, 520, 220, 240, "#8E5A3A", 4, 9) + "".join(C(830 + (k % 3) * 70, 580 + (k // 3) * 90, 20, YEL, 6) for k in range(6)) + T(plant(0, 0), 960, 1180, .9)
sc("wache", a, b, o + speaker("s30", 540, 1290, 1.0) + fig("p30", 230, 1390, 1.25, ("happy",), "cop", "cop", "up", "wave") + fig("q30", 850, 1390, 1.25, ("cool",), "cop", "cop", "wave", "up") + G("nn30", note(400, 640, 1.8) + note(690, 600, 1.5)), 1.0, 1.06)
for f in ("p30", "q30"): bob(f, a, b, -28, .2); nod(f, a, b, 11, .2); armrot(f, "L", 24, a, b, .2); armrot(f, "R", -24, a, b, .2)
beat("s30", a, b); loop("#nn30", {"y": -40}, a, b, .2)
# 31-33 Zettel
a, z, z2, b = s("Du kriegst") - L, s("500 Euro") - L, s("Deine Gage") - L, s("Stille") - L - .15
pap = R(-330, -430, 660, 860, "#000", 6, ex='opacity=".2" transform="translate(18,22)"') + R(-330, -430, 660, 860, W_, 6, 11) + R(-330, -430, 660, 130, "#1E5FD0", 6, 11) + TX(0, -340, "RUHESTÖRUNG", 76, W_) + "".join(R(-270, y, w_, 22, "#C9CFDB", 6) for y, w_ in ((-250, 540), (-205, 470), (-160, 510), (290, 400), (335, 300))) + R(-270, -80, 540, 230, "#FFF3C4", 8, 8) + G("eur", TX(0, 85, "500 €", 170, RED), 0) + P("M 150 370 q 30 -50 50 -10 q 20 30 50 -20 q 10 -10 30 10", sw=7, st="#1E4FA8")
sc("zettel", a, b, rays("#FFF1C9", "#FFE39A") + G("p31", T(pap, 540, 780, 1.0, -4)) + G("l31", T(R(-300, -95, 600, 190, "#EAF8EE", 14, 20, "#2E9E57") + TX(0, 52, "GAGE", 150, "#2E9E57"), 590, 1070, 1.0, -10), 0) + G("nt31", note(130, 430, 1.8) + note(930, 1180, 1.8), 0), 1.0, 1.08, punch=True)
tw("#p31", {"y": 0, "rotation": 0, "transformOrigin": "50% 50%"}, a, .3, {"y": -1300, "rotation": 30, "transformOrigin": "50% 50%"}, "back.out(1.2)"); tw("#eur", {"opacity": 1, "scale": 1}, z + .15, .2, {"opacity": 0, "scale": 2.4, "transformOrigin": "50% 50%"}, "power3.in"); q("coins", z + .3); shake("zettel", z + .35, 10, 4)
tw("#l31", {"opacity": 1, "scale": 1}, e("Deine Gage") - .66, .16, {"opacity": 0, "scale": 2.6, "transformOrigin": "50% 50%"}, "power3.in"); q("thud", e("Deine Gage") - .51, g=.8); shake("zettel", e("Deine Gage") - .51, 12, 4); show("#nt31", e("Deine Gage") - .45); q("whoosh", a)
# 34 Stille
a, b = s("Stille") - L - .15, s("7 Uhr") - L
ghost = P("M 100 1330 V 918 Q 100 900 118 900 H 342 Q 360 900 360 918 V 1330 Z", "none", 9, W_, 'stroke-dasharray="26 18"') + TX(230, 1120, "BOX", 64, W_)
sc("still", a, b, room_du(party=False, box=False, pid="r34") + R(-200, -200, 1480, 2400, "#0B1030", ex='opacity=".5"') + C(275, 440, 420, rad("moonr", (0, "#C9D8FF", .4), (1, "#C9D8FF", 0))) + ghost + E(700, 1060, 270, 420, rad("glw", (0, "#DDE6FF", .75), (1, "#DDE6FF", 0))) + fig("d34", 700, 1420, 1.3, ("flat",)) + G("z34", TX(560, 330, ". . .", 150, W_), 0), 1.0, 1.05, punch=False); pop("#z34", a + .3, 560, 330, None); q("cricket", a + .2)
# 35 7 Uhr
a, b = s("7 Uhr") - L, s("Du schläfst") - L
o = R(-200, -200, 1480, 2400, grad("mrg", (0, "#7FC4F5"), (.55, "#FFE3B5"), (1, "#FFC98A"))) + G("sun35", C(540, 1080, 430, rad("sng", (0, "#FFF3B0", .9), (1, "#FFF3B0", 0))) + C(540, 1080, 190, "#FFD65C", 0)) + clouds(200, 360, 1.3) + clouds(880, 480, 1.0) + "".join(R(-60 + k * 170, 1130 - h_, 170, h_ + 900, c, 0, 9) + "".join(R(-30 + k * 170 + x_, 1160 - h_ + y_, 36, 46, "#FFF3C4", 2, 5) for x_ in (0, 70) for y_ in range(0, 700, 90)) for k, (h_, c) in enumerate(((220, "#C98F6B"), (340, "#D9A07A"), (180, "#B9786A"), (290, "#E0B088"), (380, "#C98F6B"), (230, "#D9A07A"), (300, "#B9786A"))))
sc("sieben", a, b, o + G("k35", T(wecker(0, 0, "7:00", 1), 540, 800, 2.9)), 1.0, 1.06); tw("#sun35", {"y": 0}, a, b - a, {"y": 200}); pop("#k35", a + .05, 540, 700, None); q("bird", a + .1)
# 36/37 Schlafen + Klopfen
a, m1, m2, b = s("Du schläfst") - L, s("Er klopft") - .3, s("Er klopft") - L, s("Der Wichser") - L
def bedcl(): # Kopf auf Kissen, Blick zur Kamera
    o = R(-200, -200, 1480, 2400, grad("wdu_d", (0, "#FFE2BE"), (1, "#FFCFA0"))) + "".join(R(x, -200, 60, 1500, "#fff", ex='opacity=".18"') for x in range(-150, 1200, 120)) + T(window(0, 0, 330, 400, True), 90, 260, .95) + G("pic", R(700, 330, 250, 200, "#20243A", 4, 9) + TX(825, 450, "LIVE", 66, YEL)) + R(-60, 830, 1200, 330, "#A66E47", 40, 12) + R(-20, 870, 1120, 250, "#8E5A3A", 26, 8) + R(200, 880, 680, 330, W_, 90, 11) + P("M 260 930 Q 540 1000 820 930", sw=6, st="#C9CFDB")
    o += T(G("d36-h", G("d36-f-sleep", face("sleep")) + G("d36-f-shock", face("shock"), 0)), 540, 985, 1.75) + P("M -80 1150 Q 540 1050 1160 1150 V 2100 H -80 Z", grad("blk", (0, "#7FA3E8"), (1, "#5B7DC4")), 12) + P("M -80 1200 Q 540 1100 1160 1200", sw=40, st="#EAF0FF") + P("M -80 1222 Q 540 1122 1160 1222 M 200 1300 Q 260 1600 180 1900 M 860 1290 Q 800 1600 900 1900", sw=7)
    return o + "".join(G(f"z36{k}", TX(690 + k * 70, 860 - k * 85, "z", 90 + k * 26, "#6E8FE0", out=14, oc=W_), 0) for k in range(3))
sc("schlaf", a, b, bedcl() + G("cr36", P("M 1140 420 L 1010 470 L 1050 540 L 940 600 L 990 650", sw=10) + impact(1010, 560, 120), 0) + G("l36", label(540, 230, "KLOPF KLOPF", 112, YEL), 0), 1.0, 1.1, "50% 52%")
for k in range(3): pop(f"#z36{k}", a + .1 + k * .14, 690 + k * 70, 860 - k * 85, None); hide(f"#z36{k}", max(m1 + .1, a + .34 + k * .14))
loop("#d36-h", {"y": -5}, a, m1, .5); face_to("d36", "sleep", "shock", m1 + .12); q("click", m1 + .12); pop("#l36", m2 + .1, 540, 230, None)
for k in range(5): t = m2 + .1 + k * .24; show("#cr36", t); hide("#cr36", t + .13); q("knock", t, g=.6); shake("schlaf", t, 9, 2); tw("#pic", {"rotation": 0, "svgOrigin": "825 330"}, t, .2, {"rotation": 7 * (-1) ** k, "svgOrigin": "825 330"})
# 38 Schluss = Hook-Bild (Loop)
a = s("Der Wichser") - L
sc("zug", a, TOTAL, knocker("n9", a, TOTAL, (("ZUGABE!!", 390, 190, YEL),), (e("Der Wichser") - .5,), True), 1.0, 1.07); shake("zug", e("Der Wichser") - .5, 14, 7)

# ---------- Ausgabe ----------
cen = lambda t: html.escape(re.sub(r"\bW(?=ichser)", "W", t).replace("Bastard", "B*stard").replace("Wichser", "W*chser"))
sub = []
for k, w in enumerate(WA):
    n = WA[k + 1]["s"] if k + 1 < len(WA) else TOTAL; en = n if n - w["e"] < .4 else w["e"] + .25
    sub.append(f'<div id="u{k}" class="clip sub" data-start="{w["s"]:.3f}" data-duration="{en - w["s"]:.3f}" data-track-index="9">{cen(w["t"])}</div>')
sch = "".join(f'<div id="sc-{i}" class="clip scene" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="1"><div class="cam" id="c-{i}"><div class="cam" id="h-{i}"><svg viewBox="-60 -60 1200 2040" width="1200" height="2040"><g transform="translate(0,{SH})">{o}</g></svg></div></div></div>' for SH in (100,) for i, a, b, o in SC)
doc = f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>Nachbar klopft</title><script src="assets/gsap.min.js"></script><style>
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
