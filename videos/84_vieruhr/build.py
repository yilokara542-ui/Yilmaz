#!/usr/bin/env python3
"""Video 84 „Du kommst erst um 4 Uhr nach Hause“ – Look & Schnitt wie Referenz „Fahr rechts rüber“."""
import json, os, re, math, html, random
from kit import *
import kit
H = os.path.dirname(os.path.abspath(__file__)); WA = json.load(open(os.path.join(H, "assets/words.json")))
VO = WA[-1]["e"]; TOTAL = round(VO + 1.9, 2)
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
def fluch(pid, t, pts=((150, 800), (930, 780), (110, 1000), (970, 990))):
    for k in range(4): pop(f"#{pid}-s{k}", t + k * .1, *pts[k], None)
    return "".join(G(f"{pid}-s{k}", TX(x, y + 30, c, 110, RED, out=20, oc=W_), 0) for k, (c, (x, y)) in enumerate(zip("#!@%", pts)))
UHRTIPP = T(R(-26, -20, 52, 40, "#8E54A8", 8, 6) + C(0, 0, 24, W_, 7) + P("M 0 0 V -14 M 0 0 L 9 6", sw=5), 0, 0, 1.0)

# 1 HOOK: Mama frontal
a, b = 0, s("Freu dich") - L
sc("hook", a, b, wohnz("w1", sofa_=False) + G("rg", E(540, 900, 520, 620, rad("redg", (0, "#FF6B5E", .55), (1, "#FF6B5E", 0)))) + fig("m1", 540, 1990, 2.05, ("angry",), "mama", "robe", "hip", "fist", shadow=False) + fluch("m1", .75) + titel("m1", (("WO WARST", 290, 140, W_), ("DU?!", 460, 210, YEL)), (.02, .4), "hook"), 1.0, 1.07)
nod("m1", a, b, 6, .15); armrot("m1", "R", 24, a, b, .13); q("grumble", .1, d=1.2)
# 2 Freu dich: Du tanzt unter der Laterne
a, b = zwei("Freu dich", "Alle Lichter")
lat = P("M 0 0 V -900 Q 0 -960 60 -960 H 130", sw=22) + P("M 90 -966 H 210 L 180 -920 H 120 Z", "#3A4056", 8) + f'<polygon points="110,-920 190,-920 420,0 -120,0" fill="#FFE9A8" opacity=".28"/>' + C(150, -916, 26, "#FFF3C4")
sc("freu", a, b, nstreet("s2") + T(lat, 330, 1330) + E(540, 1000, 260, 420, rad("lgt", (0, "#FFF0C0", .85), (1, "#FFF0C0", 0))) + fig("d2", 540, 1340, 1.35, ("happy",), L="up", Rr="up") + G("nn2", note(300, 640, 1.7) + note(800, 600, 1.5)) , 1.0, 1.05); bob("d2", a, b, -26, .2); nod("d2", a, b, 11, .2); loop("#nn2", {"y": -34}, a, b, .2); q("pop", a)
# 3 Alle Lichter sind aus: Haus dunkel, eines nach dem anderen
a, b = zwei("Alle Lichter", "Romantisch")
hs = R(180, 420, 720, 830, grad("hsn", (0, "#6D6796"), (1, "#4C4A78")), 0, 11) + P("M 130 430 L 540 200 L 950 430 Z", "#3B3560", 11) + R(700, 230, 70, 130, "#4C4A78", 0, 9)
fe = [(270 + c * 205, 500 + r_ * 210) for r_ in range(3) for c in range(3)]
fe.pop(7)
o = nstreet("s3") + hs + R(475, 1010, 130, 240, "#8E5A3A", 6, 9) + C(580, 1135, 9, YEL, 4) + "".join(R(x, y, 130, 130, "#1E2347", 3, 9) + G(f"li{k}", R(x, y, 130, 130, "#FFDB7A", 3, 9)) + P(f"M {x + 65} {y} v 130 M {x} {y + 65} h 130", sw=5) for k, (x, y) in enumerate(fe))
sc("aus", a, b, o + E(960, 1190, 130, 190, rad("glw", (0, "#DDE6FF", .8), (1, "#DDE6FF", 0))) + fig("d3", 960, 1340, .62, ("smile",)), 1.0, 1.06)
for k in range(8): t = a + .06 + k * .07; hide(f"#li{k}", t); q("click", t, g=.5)
# 4 Romantisch
a, b = zwei("Romantisch", "Du schleichst")
ker = R(-16, -110, 32, 110, "#FFF6E8", 6, 7) + P("M 0 -112 v -14", sw=6) + P("M 0 -190 Q 30 -150 0 -124 Q -30 -150 0 -190 Z", "#FFB53C", 6) + C(0, -150, 90, rad("lampg", (0, "#FFE9A8", .75), (1, "#FFE9A8", 0)))
tafel("rom", a, b, "#FBDDE6", "#F6C6D5", fig("d4", 540, 1340, 1.45, ("touched",), L="hold", Rr="hold", tl=T(ker, 0, -12, .9), tr=T(ker, 0, -12, .9)) + hearts("h4", ((190, 560, 1.7), (900, 520, 2.0), (860, 1180, 1.4))), "CANDLE-LIGHT"); nod("d4", a, b, 7, .3)
for k in range(3): loop(f"#h4{k}", {"y": -30}, a, b, .3)
# 5 Treppe
def treppe(n=9): return "".join(R(60 + k * 118, 1330 - k * 82, 1200, 900, ("#A66E47", "#98623D")[k % 2], 0, 9) + R(46 + k * 118, 1316 - k * 82, 134, 26, "#C98B5E", 5, 7) for k in range(n))
a, b = zwei("Du schleichst", "Stufe 1")
tr_bg = R(-200, -200, 1480, 2400, grad("trb", (0, "#5F6BA8"), (1, "#8C94C8"))) + T(window(0, 0, 250, 330), 120, 300) + bild(520, 330, 170, 130) + bild(760, 230, 150, 120)
o = tr_bg + treppe() + P("M 20 1130 L 1120 370", sw=30) + P("M 20 1130 L 1120 370", sw=14, st="#D9A36F") + "".join(P(f"M {100 + k * 118} {1316 - k * 82} v -238", sw=9) for k in range(9))
sc("treppe", a, b, o + G("d5g", fig("d5", 0, 0, 1.0, ("shock",), L="hold", Rr="hold", legs="walk")), 1.0, 1.05)
n = 4; st_ = (b - a) / n
for k in range(n):
    x0, y0 = 120 + k * 118, 1316 - k * 82
    tw("#d5g", {"x": x0 + 118, "y": y0 - 82}, a + k * st_, st_ * .8, {"x": x0, "y": y0}, "power2.inOut"); q("step", a + k * st_ + .1)
# 6-8 Stufen
def stufe(i, a, b, nr, txt, sz, col, bg1, bg2, amp, snd):
    fuss = P("M 0 -1100 V -30", sw=74) + P("M -34 -20 Q -40 -76 10 -76 Q 60 -80 150 -40 Q 176 -20 168 4 H -30 Z", K, 6)
    o = R(-200, -200, 1480, 2400, grad("st" + str(nr), (0, bg1), (1, bg2))) + R(-200, 1010, 1480, 60, "#C98B5E", 0, 11) + R(-200, 1070, 1480, 300, "#A66E47", 0, 11) + R(-200, 1370, 1480, 60, "#C98B5E", 0, 11) + R(-200, 1430, 1480, 700, "#98623D", 0, 11) + P("M 100 1100 h 260 M 520 1160 h 330 M 220 1240 h 380 M 760 1290 h 200", sw=6, st="#7C4E30") + T(R(-130, -70, 260, 140, "#F2ECE0", 10, 9) + TX(0, 30, f"STUFE {nr}", 56), 860, 1220)
    sc(i, a, b, o + G(i + "f", T(fuss, 470, 1010)) + G(i + "c", P("M 430 1010 l -70 34 l 20 40 l -80 50 M 540 1010 l 70 40 l -24 38 l 90 44", sw=9), 0) + G(i + "x", TX(540, 420, txt, sz, col, out=32), 0), 1.0, 1.05)
    t = s(f"Stufe {nr}") + .32; tw(f"#{i}f", {"y": 0}, t - .1, .1, {"y": -130}, "power3.in"); show(f"#{i}c", t); pop(f"#{i}x", t + .02, 540, 400, None); loop(f"#{i}x", {"x": amp}, t + .24, b, .06, "none"); shake(i, t, amp, 5); q("thud", t, g=.3); q(snd, t + .05)
stufe("s1", s("Stufe 1") - L, s("Stufe 2") - L, 1, "knarz", 120, W_, "#5F6BA8", "#8C94C8", 5, "creak")
stufe("s2", s("Stufe 2") - L, s("Stufe 3") - L, 2, "KNARZ!", 190, YEL, "#6A5FA8", "#A08CC8", 10, "creak")
stufe("s3", s("Stufe 3") - L, s("Der Schlüssel") - L, 3, "AAAAAH!!", 165, "#FF5A4D", "#A8484F", "#D9776B", 22, "scream")
# 9 Schlüssel findet Loch nicht / 10 schüchtern
a, z, b = s("Der Schlüssel") - L, s("Der ist sch") - L, s("Die Tür") - L
holz = R(-200, -200, 1480, 2400, grad("dr", (0, "#8E5A3A"), (1, "#6E4329"))) + "".join(P(f"M {x} -100 Q {x + 26} 900 {x} 2000", sw=6, st="#5E3823", ex='opacity=".6"') for x in range(-40, 1200, 95))
schl = P("M 0 0 H 300 M 40 0 V 56 M 90 0 V 44 M 140 0 V 60", sw=48) + P("M 0 0 H 300 M 40 0 V 56 M 90 0 V 44 M 140 0 V 60", sw=26, st="#E3C15A") + C(390, 0, 104, "#E3C15A", 12) + C(410, 0, 40, "#8E5A3A", 9)
schloss = C(360, 760, 190, "#C9D0DC", 13) + C(360, 760, 150, "#E8ECF3", 7) + C(360, 730, 42, K) + P("M 340 740 L 326 850 H 394 L 380 740 Z", K, 4)
sc("schl", a, z, holz + schloss + G("kr", P("M 520 560 l 90 -60 M 560 640 l 110 -30 M 180 960 l -60 70 M 540 900 l 100 60 M 250 540 l -50 -80", sw=9, st="#F2D9B8"), 0) + G("ks", T(schl + P("M 480 40 L 760 200", sw=120) + C(470, 30, 66, K), 560, 740)) + G("vv", TX(760, 330, "VERSUCH", 84, W_, out=20) + "".join(G(f"vz{k}", TX(760, 490, v, 170, YEL, out=26), 1 if k == 0 else 0) for k, v in enumerate((1, 4, 9))), 1), 1.0, 1.06)
for k, (x, y) in enumerate(((-90, -150), (-60, 170), (-100, -60), (20, 200), (-90, 110), (-40, -190))):
    t = a + .08 + k * (z - a - .2) / 6; tw("#ks", {"x": x, "y": y}, t, .12, ease="power3.out"); q("scrape", t + .1)
show("#kr", a + .5)
for k in (1, 2): t = a + (z - a) * k / 3; hide(f"#vz{k - 1}", t); show(f"#vz{k}", t)
sc("schue", z, b, rays("#F6DDF0", "#EFC8E6") + G("sk", T(schl, 330, 820, 1.15, -18)) + "".join(E(x, 700, 44, 28, "#FF9FB8") for x in (690, 840)) + G("sl", label(540, 330, "SCHÜCHTERN", 116, YEL), 0) + hearts("hs", ((220, 560, 1.6), (900, 1080, 1.8))), 1.0, 1.05); pop("#sl", z + .1, 540, 330); loop("#sk", {"rotation": 5, "transformOrigin": "50% 50%"}, z, b, .16)
# 11 Tür quietscht / 12 singt
a, z, b = s("Die Tür") - L, s("Sie singt") - L, s("Der Hund") - L
def flur(dark=True, tuer=True):
    o = R(-200, -200, 1480, 1500, grad("flw", (0, "#7FA8A0"), (1, "#A9CBBF"))) + "".join(R(x, -200, 40, 1400, "#fff", ex='opacity=".08"') for x in range(-150, 1200, 100)) + floor(1200, "#A8784F", "#7E5637") + R(800, 640, 230, 22, "#8E5A3A", 6, 8) + "".join(P(f"M {x} 662 v 34 q 0 18 14 18", sw=9) for x in (840, 910, 980)) + P("M 880 690 L 850 960 H 940 L 914 690 Z", "#5B7DB1", 8) + bild(90, 380, 180, 140)
    return o
tb = R(300, 250, 480, 980, "#171C3C", 0, 12) + C(660, 400, 46, "#FFF0B8", 6) + "".join(C(x, y, 4, W_) for x, y in ((360, 330), (450, 420), (540, 340), (720, 560), (380, 560)))
blatt = R(300, 250, 470, 980, "#A9714A", 6, 12) + R(360, 320, 350, 360, "#94603C", 6, 7) + R(360, 760, 350, 390, "#94603C", 6, 7) + C(710, 730, 22, YEL, 7)
sc("tuer", a, z, flur() + tb + fig("d11", 560, 1230, 1.0, ("shock",), L="down", Rr="hold") + G("tb", blatt) + dunkel(.35) + G("qu", TX(560, 190, "QUIIIETSCH!", 140, YEL, out=28), 0), 1.0, 1.05); tw("#tb", {"scaleX": .28, "svgOrigin": "300 700"}, a + .1, z - a - .15, {"scaleX": 1, "svgOrigin": "300 700"}, "power1.inOut"); pop("#qu", a + .22, 560, 190, None); loop("#qu", {"x": 10}, a + .45, z, .06, "none"); q("squeak", a + .15)
sing = R(-150, -640, 300, 640, "#A9714A", 6, 12) + R(-112, -590, 224, 230, "#94603C", 6, 7) + R(-112, -310, 224, 250, "#94603C", 6, 7) + C(112, -330, 20, YEL, 7)
tafel("singt", z, b, "#D9F2E4", "#BFE6D0", G("sgd", T(sing, 400, 1320, 1.15)) + T(micro, 770, 850, 1.0) + G("ns", note(170, 520, 1.8) + note(650, 560, 1.6) + note(920, 640, 1.5)), "OPERNSTAR", 330, 112); loop("#sgd", {"rotation": 6, "svgOrigin": "400 1320"}, z, b, .2); loop("#ns", {"y": -36}, z, b, .2)
# 13 Hund bellt / 14 kündigt an
a, z, b = s("Der Hund") - L, s("Der kleine") - L, s("Du trittst") - L
sc("bellt", a, z, flur() + glow(500, 1040, 420, 420) + dunkel(.35) + hund("hb", 470, 1380, 1.4) + G("wau", TX(540, 360, "WAU! WAU!", 145, W_, out=30), 0), 1.0, 1.06); loop("#hb-h", {"rotation": 14, "svgOrigin": "20 -260"}, a, z, .1); loop("#hb-t", {"rotation": 20, "svgOrigin": "-120 -40"}, a, z, .09); pop("#wau", a + .1, 540, 360, None); shake("bellt", a + .12, 9, 9)
for k in range(3): q("bark", a + .08 + k * .27)
buehne = R(-200, -200, 1480, 2400, grad("stg", (0, "#1A1030"), (1, "#4A2566"))) + "".join(P(f"M {x} -80 Q {x + 30} 600 {x} 1250 H {x + 90} Q {x + 60} 600 {x + 90} -80 Z", "#B5333F", 9) for x in (-60, 30, 960, 1050)) + R(-200, 1240, 1480, 900, grad("stf", (0, "#6B4A8F"), (1, "#2A1A40")), 0, 10) + "".join(C(x, 1262, 14, "#FFE9A8", 5) for x in range(20, 1100, 80))
spot = f'<polygon points="470,-100 610,-100 860,1340 220,1340" fill="#FFF3C4" opacity=".5"/>' + E(540, 1340, 320, 50, "#FFF3C4", ex='opacity=".6"')
sc("ansage", z, b, buehne + spot + T(micro, 820, 880, .95) + hund("hc", 440, 1360, 1.35) + G("an", T(R(-440, -110, 880, 220, W_, 8, 10) + TX(0, -22, "MEINE DAMEN & HERREN:", 50, RED) + TX(0, 70, "ER IST DA!", 104), 540, 330, 1, -3), 0), 1.0, 1.06); pop("#an", z + .3, 540, 330, "boom"); loop("#hc-h", {"rotation": 12, "svgOrigin": "20 -260"}, z, b, .13); loop("#hc-t", {"rotation": 18, "svgOrigin": "-120 -40"}, z, b, .1); q("bark", z + .1); q("bark", z + .75)
# 15 Spielstein / 16 Fußmassage
a, z, b = s("Du trittst") - L, s("Gratis") - L, s("Das Licht") - L - .3
stein = "".join(R(x, -96, 74, 40, "#E5484D", 8, 9) for x in (-118, -37, 44)) + R(-150, -60, 300, 130, "#E5484D", 10, 11) + R(-132, -44, 264, 18, "#FF8A8E", 8)
fussu = P("M 60 -1200 V -120", sw=150) + P("M -190 -10 Q -230 -120 -90 -140 L 130 -170 Q 190 -160 180 -60 Q 176 0 120 0 Z", K, 8)
sc("stein", a, z, R(-200, -200, 1480, 2400, grad("bod", (0, "#6E5B8F"), (1, "#8C79AD"))) + floor(1060, "#A8784F", "#7E5637") + T(stein, 560, 1290, 1.1) + G("fu", T(fussu, 560, 1215)) + G("fi", impact(560, 1200, 230), 0) + G("au", TX(540, 420, "AUAAA!!", 200, "#FF5A4D", out=34), 0), 1.0, 1.06)
t = e("Du trittst"); tw("#fu", {"y": -120}, a, t - a, {"y": -420}, "sine.inOut"); tw("#fu", {"y": 0}, t + .25, .1, ease="power3.in"); show("#fi", t + .35); hide("#fi", t + .5); tw("#fu", {"y": -260}, t + .5, .2); pop("#au", t + .38, 540, 400, None); shake("stein", t + .35, 22, 11); q("thud", t + .33, g=.6); q("scream", t + .4)
tafel("mass", z, b, "#DDF3F6", "#BFE4EA", fig("d16", 540, 1330, 1.45, ("touched",), L="up", Rr="up", legs="tip") + T(stein, 540, 1375, .75) + G("st16", "".join(P(f"M {x} 1180 q 26 -36 0 -70 q -26 -36 0 -70", sw=11, st="#7FC4D6") for x in (250, 330, 760, 840))), "WELLNESS"); bob("d16", z, b, -18, .13); loop("#st16", {"y": -26}, z, b, .25)
# 17 Licht geht an / 18 Auftritt
a, z, b = s("Das Licht") - L - .3, s("Dein großer Auf") - L, s("Mama sitzt") - L
sc("licht", a, z, wohnz("w17", sofa_=False) + fig("d17", 560, 1370, 1.35, ("smile", "shock"), L="hold", Rr="hold", legs="walk") + G("nk", dunkel(.78)) + G("kk", TX(560, 230, "KLICK!", 170, YEL, out=32), 0), 1.0, 1.05, punch=False)
t = e("Das Licht") - .25; hide("#nk", t); show("#d17-f-shock", t); hide("#d17-f-smile", t); pop("#kk", t + .02, 560, 230, None); shake("licht", t, 8, 4); q("click", t); q("sting", t)
sc("auftr", z, b, buehne + spot + fig("d18", 540, 1340, 1.4, ("happy",), L="wide", Rr="up") + G("ta", TX(540, 330, "TADAAA!", 190, YEL, out=32), 0), 1.0, 1.06); pop("#ta", z + .15, 540, 330, None); nod("d18", z, b, 8, .2); q("tada", z + .1)
# 19-21 Mama auf dem Sofa
a, z, z2, b = s("Mama sitzt") - L, s("Seit 11") - L, s("So treue") - L, s("40 verp") - L
sc("mama", a, z, wohnz("w19") + fig("m19", 540, 1290, 1.25, ("grim",), "mama", "robe", "hip", "hip", "sit", shadow=False), 1.0, 1.1, "50% 45%"); nod("m19", a, z, 3, .5); q("sting", a + .1)
sc("elf", z, z2, R(-200, -200, 1480, 2400, grad("dk", (0, "#1B1F2B"), (1, "#12151D"))) + "".join(C(540, 760, r_, "none", 4, "#2A3042") for r_ in (460, 540, 620)) + uhr("u20", 540, 760, 390, 0, 0) + G("t20", "".join(G(f"tz{k}", TX(540, 1290, v, 110, W_), 1 if k == 0 else 0) for k, v in enumerate(("23:00", "1:00", "3:00", "4:00")))), 1.0, 1.06)
tw("#u20-h", {"rotation": 480, "svgOrigin": "0 0"}, z, .75, {"rotation": 330, "svgOrigin": "0 0"}, "power2.inOut"); tw("#u20-m", {"rotation": 1800, "svgOrigin": "0 0"}, z, .75, {"rotation": 0, "svgOrigin": "0 0"}, "power2.inOut")
for k in range(1, 4): t = z + .2 * k; hide(f"#tz{k - 1}", t); show(f"#tz{k}", t)
for k in range(9): q("tick", z + k * .085)
plak = R(-190, -130, 380, 260, W_, 8, 10) + TX(0, -30, "FAN", 100, RED) + TX(0, 70, "NR. 1", 100) + P("M 0 130 V 330", sw=18)
tafel("fan", z2, b, "#FFE9C7", "#FFDDA6", fig("m21", 540, 1340, 1.35, ("grim",), "mama", "robe", "up", "hip", tl=T(plak, 0, -300, .9)), "SEIT 5 STUNDEN", 1130, 92, .3); armrot("m21", "L", 9, z2, b, .25)
# 22/23 Anrufe
a, z, b = s("40 verp") - L, s("Sie vermisst") - L, s("Sie sagt") - L
zeile = lambda y: R(-216, y, 432, 92, "#FFFFFF", 18, 0, ex='opacity=".12"') + C(-160, y + 46, 30, W_) + f'<g transform="translate(-160,{y + 46}) scale(.36)">{face("angry")}</g>' + TX(-110, y + 42, "Mama", 38, W_, "start") + TX(-110, y + 76, "Verpasster Anruf", 25, "#FF9A94", "start")
sc("anr", a, z, rays("#E4E0FA", "#CFC8F3") + G("p22", T(telefon(TX(0, -345, "3:59", 90, W_) + G("li22", "".join(zeile(-300 + k * 106) for k in range(7)))), 500, 780, 1.12)) + G("c22", T(C(0, 0, 160, RED, 13) + "".join(G(f"an{k}", TX(0, 60, v, 175, W_), 1 if k == 0 else 0) for k, v in enumerate((1, 9, 22, 40))), 850, 330), 0), 1.0, 1.06)
loop("#p22", {"rotation": 2.5, "svgOrigin": "500 780"}, a, z, .06, "none"); pop("#c22", a + .12, 850, 330); q("ring", a + .05)
for k in range(1, 4): t = a + .3 + k * .13; hide(f"#an{k - 1}", t); show(f"#an{k}", t); q("tick", t)
tafel("verm", z, b, "#FBDDE6", "#F6C6D5", fig("d23", 300, 1340, 1.2, ("touched",), L="down", Rr="hold") + fig("m23", 780, 1340, 1.25, ("angry",), "mama", "robe", "fist", "hip") + hearts("h23", ((540, 640, 1.8), (180, 560, 1.4))), "SEHNSUCHT", 290, 116); armrot("m23", "L", 22, z, b, .13); nod("m23", z, b, 7, .13); loop("#h230", {"y": -40}, z, b, .25); loop("#h231", {"y": -40}, z, b, .3)
# 24/25 voller Name
a, z, b = s("Sie sagt") - L, s("Ganz feier") - L, s("Papa kommt") - L
sc("name", a, z, wohnz("w24", sofa_=False) + G("rg2", E(540, 1000, 520, 560, rad("redg", (0, "#FF6B5E", .55), (1, "#FF6B5E", 0)))) + fig("m24", 540, 2040, 1.95, ("angry",), "mama", "robe", "hip", "point", shadow=False) + "".join(G(f"nm{k}", T(R(-w_ / 2, -72, w_, 144, W_, 8, 9) + TX(0, 38, n_, 108, RED if k == 2 else K), 540, 215 + k * 165, 1, (-3, 2, -2)[k]), 0) for k, (n_, w_) in enumerate((("MAXIMILIAN", 780), ("ALEXANDER", 720), ("DIETER!!", 600)))), 1.0, 1.07)
for k in range(3): t = a + .15 + k * .32; pop(f"#nm{k}", t, 540, 215 + k * 165, "boom"); shake("name", t + .05, 8 + 5 * k, 3)
nod("m24", a, z, 6, .14)
orden = P("M -34 -120 L 0 -20 L 34 -120", "#2F7DF6", 9) + C(0, 20, 56, YEL, 9) + TX(0, 44, "1", 66)
tafel("feier", z, b, "#FFF1C9", "#FFE39A", R(330, 1225, 420, 125, "#F2ECE0", 6, 10) + TX(540, 1312, "MAXI", 74) + fig("d25", 540, 1225, 1.15, ("happy",), L="up", Rr="up") + T(orden, 540, 862, .95) + G("kon", "".join(R(random.Random(k).randint(40, 1040), random.Random(k + 99).randint(420, 1200), 26, 16, ("#FF6B6B", "#5BC0FF", "#6BE585", "#FF8AD8")[k % 4], 3, 4) for k in range(26))), "EHRENBÜRGER", 290, 112); tw("#kon", {"y": 90}, z, b - z, {"y": -160}, "none"); bob("d25", z, b, -14, .2); q("tada", z + .08)
# 26-28 Papa
a, z, z2, b = s("Papa kommt") - L, s("In Unter") - L, s("Extra") - L, s("Sein Haus") - L
o = flur() + R(290, 240, 500, 1000, "#FFE9A8", 0, 12) + R(330, 280, 420, 960, grad("tl", (0, "#FFF3C4"), (1, "#FFD98A")))
sc("papa", a, z, o + fig("p26", 540, 1240, 1.3, ("grim",), "papa", "unter", "hip", "hip") + G("p26d", R(330, 280, 420, 960, "#2A1A14", ex='opacity=".86"')) , 1.0, 1.05); hide("#p26d", a + .38); q("door", a); q("sting", a + .38); shake("papa", a + .38, 8, 4)
sc("unterh", z, z2, o + G("p27g", T(fig("p27", 0, 0, 2.1, ("grim",), "papa", "unter", "hip", "hip", shadow=False), 540, 1560)) + G("ul", P("M 900 800 Q 800 860 700 1090", sw=14, st=RED) + P("M 700 1090 l 6 -56 M 700 1090 l 50 -26", sw=14, st=RED) + label(790, 720, "HERZCHEN", 66, YEL, rot=4, pad=24), 0), 1.0, 1.08, "50% 58%"); pop("#ul", z + .25, 800, 800)
flg = P("M 0 0 L -56 -30 V 30 Z M 0 0 L 56 -30 V 30 Z", "#E5484D", 8) + C(0, 0, 14, "#B5333F", 6)
tafel("schick", z2, b, "#E9EFFB", "#D7E4F5", fig("p28", 540, 1340, 1.5, ("cool",), "papa", "unter", "hip", "wave") + T(flg, 540, 1340 - 1.5 * 428, 1.4) + G("gl28", "".join(P(f"M {x} {y - 40} L {x + 9} {y - 9} L {x + 40} {y} L {x + 9} {y + 9} L {x} {y + 40} L {x - 9} {y + 9} L {x - 40} {y} L {x - 9} {y - 9} Z", YEL, 7) for x, y in ((190, 620), (900, 560), (180, 1080), (920, 1120)))), "ABENDGARDEROBE", 290, 92); loop("#gl28", {"opacity": .2}, z2, b, .15); nod("p28", z2, b, 7, .25)
# 29/30 Hausschuh
a, z, b = s("Sein Haus") - L, s("Lieferservice") - L, s("Dein großer Bruder") - L
sc("schuh", a, z, wohnz("w29", sofa_=False) + fig("p29", 850, 1340, 1.15, ("angry",), "papa", "unter", "fist", "hip") + fig("d29", 230, 1390, 1.1, ("shock",), L="up", Rr="up") + G("fl", "".join(P(f"M {620 + k * 30} {700 + k * 60} h 180", sw=10, st=W_) for k in range(3)), 1) + G("sf", G("sfr", schlappen(0, 0, 1.0))), 1.0, 1.05)
tw("#sf", {"x": 330, "y": 760, "scale": 2.2}, a + .1, z - a - .15, {"x": 760, "y": 560, "scale": .7}, "power1.in"); tw("#sfr", {"rotation": -900, "svgOrigin": "0 0"}, a + .1, z - a - .15, {"rotation": 0, "svgOrigin": "0 0"}, "none"); q("whoosh", a + .1); q("whoosh", a + .45); armrot("p29", "L", -60, a, a + .3, .2)
karton = R(-150, -190, 300, 190, "#D9A36F", 6, 10) + R(-30, -190, 60, 190, "#EBC79B", 0, 6) + TX(0, -70, "PAPA", 56)
tafel("lief", z, b, "#FFE3C2", "#FFD09A", fig("d30", 430, 1340, 1.35, ("happy",), L="down", Rr="wave", head_ex=T(schlappen(0, 0, 1.0), 0, -96, .95, -8)) + T(karton, 800, 1340, 1.05), "ZUGESTELLT", 270, 108); q("thud", z + .02, g=.6); nod("d30", z, b, 7, .2)
# 31/32 Bruder
a, z, b = s("Dein großer Bruder") - L, s("Der Wichser") - L, s("Mama riecht") - L
hdy = T(R(-46, -84, 92, 168, K, 14) + R(-36, -72, 72, 144, "#8CCBFF", 6) + C(24, -60, 7, RED), 0, -50)
sc("bruder", a, z, wohnz("w31") + fig("b31", 540, 1390, 1.45, ("smug", "happy"), "bro", "hood", "hold", "hip", tl=T(hdy, 0, -10, 1.15)) + G("rec", R(690, 270, 300, 110, "#15161B", 16, 0) + C(750, 325, 24, RED) + TX(870, 348, "REC", 70, W_)), 1.0, 1.08); loop("#rec", {"opacity": .25}, a, z, .28, "none"); face_to("b31", "smug", "happy", a + .7); nod("b31", a, z, 6, .2); q("shutter", a + .1)
scr = f'<clipPath id="lvc"><rect x="-246" y="-456" width="492" height="912" rx="42"/></clipPath><g clip-path="url(#lvc)">' + R(-246, -456, 492, 912, "#F6CB92") + R(-246, 210, 492, 300, "#8E5D3B") + fig("d32", -70, 300, .82, ("shock",), L="up", Rr="up", shadow=False) + fig("m32", 130, 300, .86, ("angry",), "mama", "robe", "fist", "hip", shadow=False) + "</g>" + R(-220, -390, 130, 60, RED, 12) + TX(-155, -345, "LIVE", 44, W_) + R(-76, -390, 230, 60, K, 12, ex='opacity=".6"') + "".join(G(f"vw{k}", TX(39, -345, v, 40, W_), 1 if k == 0 else 0) for k, v in enumerate(("12", "3.480", "98.204", "1,2 MIO")))
sc("live", z, b, rays("#E4E0FA", "#CFC8F3") + G("p32", T(telefon(scr), 540, 790, 1.12)) + hearts("h32", ((880, 1180, 1.6), (930, 1080, 1.2), (850, 980, 1.8), (920, 1220, 1.4))), 1.0, 1.06); armrot("m32", "L", 24, z, b, .13); nod("m32", z, b, 8, .13)
for k in range(1, 4): t = z + .15 + k * .24; hide(f"#vw{k - 1}", t); show(f"#vw{k}", t); q("pop", t)
for k in range(4): tw(f"#h32{k}", {"y": -620, "opacity": 0}, z + .1 + k * .2, 1.0, {"y": 40, "opacity": 1}, "power1.in")
# 33/34 Döner
a, z, b = s("Mama riecht") - L, s("Duftnote") - L, s("Du sagst") - L
sc("riech", a, z, wohnz("w33", sofa_=False) + fig("d33", 330, 1390, 1.4, ("smile", "shock"), L="down", Rr="down") + G("m33g", T(fig("m33", 0, 0, 1.4, ("grim",), "mama", "robe", "hip", "hip"), 780, 1390, 1, -9)) + G("wl", "".join(P(f"M {470 + k * 16} {760 + k * 90} q 34 -34 66 0 q 34 34 66 0", sw=12, st="#9CCB5E") for k in range(3))) + G("sn", TX(650, 300, "SCHNÜFF", 130, W_, out=26), 0), 1.0, 1.08, "50% 42%"); loop("#m33g", {"x": -46}, a, z, .17); loop("#wl", {"x": 26}, a, z, .15); pop("#sn", a + .15, 650, 300, None); face_to("d33", "smile", "shock", a + .4); q("sniff", a + .1); q("sniff", a + .5)
doen = P("M -112 -6 Q -120 -60 -80 -64 Q -70 -104 -30 -84 Q -6 -122 28 -86 Q 66 -108 78 -66 Q 122 -56 112 -6 Z", "#7FBF5A", 8) + "".join(P(f"M {x} -8 L {x + 12} -62", sw=26) + P(f"M {x} -8 L {x + 12} -62", sw=14, st="#A65A3A") for x in (-72, -28, 16, 58)) + C(-50, -66, 15, "#E5484D", 6) + C(44, -76, 15, "#E5484D", 6) + P("M -90 -30 q 24 -24 44 0 q 24 24 46 0 q 24 -24 44 0 q 20 18 42 -4", sw=9, st=W_) + P("M -128 -10 H 128 Q 124 104 0 108 Q -124 104 -128 -10 Z", "#E8B878", 9) + P("M -84 30 l 20 26 M -34 40 l 20 26 M 20 40 l 20 26 M 66 26 l 16 24", sw=6, st="#B98147")
flak = R(-60, -560, 120, 90, "#D9AE3F", 12, 10) + R(-40, -474, 80, 40, "#F4E3B0", 4, 8) + R(-230, -436, 460, 436, grad("fla", (0, "#FFF6DE"), (1, "#FFD98A")), 46, 12) + R(-200, -170, 400, 140, "#F0B94A", 30, ex='opacity=".55"') + T(doen, 0, -270, 1.05) + R(-150, -150, 300, 104, W_, 6, 8) + TX(0, -78, "DÖNER N°4", 52)
tafel("duft", z, b, "#EAF3D2", "#D8E8B4", G("fk", T(flak, 540, 1330, 1.25)) + G("sp", "".join(C(700 + k * 46, 640 - (k % 3) * 44, 13 + k % 3 * 5, "#FFFFFF", 5) for k in range(6)), 0), "EAU DE KNOBLAUCH", 330, 74); pop("#sp", z + .2, 640, 640, None); q("spray", z + .2); loop("#fk", {"rotation": 3, "svgOrigin": "540 1330"}, z, b, .2)
# 35-37 Kevin
a, z, z2, b = s("Du sagst") - L, s("Kevins") - L, s("Gruppen") - L, s("Dein Handy") - L
sc("kevin", a, z, wohnz("w35") + fig("d35", 540, 1400, 1.45, ("smile", "smug"), L="hold", Rr="hold") + G("bk", bubble(560, 290, "BEI KEVIN.", 120), 0), 1.0, 1.05); pop("#bk", s("du warst") + .1, 560, 330); face_to("d35", "smile", "smug", s("du warst") + .1)
hoerer = T(R(-24, -80, 48, 150, K, 12) + R(-16, -66, 32, 110, "#8CCBFF", 4), 0, -30)
split = R(-200, -200, 740, 2400, grad("wwz", (0, "#E8A06B"), (1, "#F6CB92"))) + R(540, -200, 740, 2400, grad("spb", (0, "#6FB3C9"), (1, "#A6D6E0"))) + P("M 540 -200 V 2200", sw=14)
sc("mutter", z, z2, split + fig("m36", 270, 1620, 1.7, ("smug",), "mama", "robe", "hip", "wave", tr=hoerer, shadow=False) + fig("k36", 810, 1620, 1.7, ("smug",), "kmama", "kmama", "wave", "hip", tl=hoerer, shadow=False) + label(270, 330, "MAMA", 74, W_) + label(800, 330, "KEVINS MUTTER", 44, W_, rot=3, pad=18), 1.0, 1.06); nod("m36", z, z2, 5, .25); nod("k36", z, z2, -5, .25); q("sting", z + .05)
def kachel(x, y, c, inner, n_): return f'<clipPath id="kc{x}{y}"><rect x="{x}" y="{y}" width="440" height="500" rx="26"/></clipPath><g clip-path="url(#kc{x}{y})">' + R(x, y, 440, 500, c) + inner + "</g>" + R(x, y, 440, 500, "none", 26, 11) + R(x + 18, y + 426, 50 + len(n_) * 21, 56, K, 12) + TX(x + 32, y + 466, n_, 34, W_, "start")
o = R(-200, -200, 1480, 2400, grad("dk", (0, "#1B1F2B"), (1, "#12151D"))) + kachel(80, 200, "#F6CB92", fig("g1", 300, 1010, .98, ("grim",), "mama", "robe", shadow=False), "Mama") + kachel(560, 200, "#A6D6E0", fig("g2", 780, 1010, .98, ("grim",), "kmama", "kmama", shadow=False), "Kevins Mutter") + kachel(80, 740, "#C9E8B8", fig("g3", 300, 1550, .98, ("shock",), "nb", "hood", shadow=False), "Kevin") + kachel(560, 740, "#D6CCF3", fig("g4", 780, 1550, .98, ("shock",), shadow=False), "Du")
sc("grp", z2, b, o + C(540, 1300, 48, RED, 9) + P("M 508 1311 Q 540 1281 572 1311", sw=15, st=W_), 1.0, 1.05); [nod(g_, z2, b, 6, .15 + .03 * k) for k, g_ in enumerate(("g1", "g2", "g3", "g4"))]; q("dingdong", z2)
# 38/39 Handy
a, z, b = s("Dein Handy") - L, s("Es braucht") - L, s("4 Wochen") - L
sc("weg", a, z, wohnz("w38", sofa_=False) + fig("d38", 330, 1400, 1.2, ("shock",), L="up", Rr="up") + G("m38g", fig("m38", 780, 1400, 1.4, ("grim",), "mama", "robe", "up", "hip", tl=T(hdy, 0, -20, 1.0))) + G("zk", label(540, 270, "ZACK!", 130, YEL), 0), 1.0, 1.05); tw("#m38g", {"x": 0}, a, .2, {"x": 260}, "power3.out"); pop("#zk", a + .15, 540, 270); bob("d38", a, z, -50, .16); q("whoosh", a)
hb = R(-330, 60, 660, 190, "#A66E47", 20, 11) + R(-360, -150, 60, 420, "#8E5A3A", 14, 10) + R(300, -30, 60, 300, "#8E5A3A", 14, 10) + R(-300, -40, 600, 130, W_, 30, 10) + T(R(-84, -150, 168, 300, K, 24) + R(-70, -128, 140, 256, "#23294A", 12) + P("M -36 -20 q 12 14 24 0 M 12 -20 q 12 14 24 0", sw=8, st=W_) + E(0, 30, 10, 8, W_), -150, 0, 1, -90) + P("M -80 -70 Q 120 -120 300 -50 V 130 H -80 Q -110 20 -80 -70 Z", "#6C8FD6", 10)
tafel("hschl", z, b, "#D8DDFA", "#C3CAF5", T(hb, 540, 1000, 1.15) + "".join(G(f"z3{k}", TX(330 + k * 80, 720 - k * 90, "z", 110 + k * 26, "#6E8FE0", out=14, oc=W_), 0) for k in range(3)), "GUTE NACHT", 270, 116); [pop(f"#z3{k}", z + .2 + k * .14, 330 + k * 80, 720 - k * 90, None) for k in range(3)]
# 40/41 Hausarrest
a, z, b = s("4 Wochen") - L, s("Urlaub mit") - L, s("Endlich Bett") - L
kal = R(-400, -430, 800, 900, W_, 16, 12) + R(-400, -430, 800, 150, RED, 16, 12) + TX(0, -325, "JANUAR", 100, W_) + "".join(R(-364 + (k % 7) * 106, -240 + (k // 7) * 160, 92, 140, "#EEF1F6", 8, 5) + TX(-318 + (k % 7) * 106, -150 + (k // 7) * 160, k + 1, 44, "#9AA3B5") for k in range(28)) + "".join(G(f"kx{k}", P(f"M {-350 + (k % 7) * 106} {-220 + (k // 7) * 160} l 64 100 m 0 -100 l -64 100", sw=12, st=RED), 0) for k in range(28))
sc("arrest", a, z, R(-200, -200, 1480, 2400, grad("bars", (0, "#AEB8C9"), (1, "#8F9BB0"))) + T(kal, 540, 790, 1.08) + G("gitt", "".join(R(x, -200, 34, 2300, "#4A5268", 6, 9) for x in range(30, 1100, 200)), 0), 1.0, 1.05)
for k in range(28): show(f"#kx{k}", a + .08 + k * .027)
for k in range(10): q("tick", a + .08 + k * .075)
t = z - .3; tw("#gitt", {"y": 0, "opacity": 1}, t, .16, {"y": -1400, "opacity": 1}, "power3.in"); shake("arrest", t + .15, 14, 3); q("thud", t + .15, g=.7)
liege = P("M -360 120 L -200 -20 L -330 -260", sw=30) + P("M -200 -20 H 380 V 120", sw=30) + P("M -330 -260 L -200 -20 H 380", sw=46) + P("M -330 -260 L -200 -20 H 380", sw=26, st="#5BC0FF")
lieg = T(P("M 0 0 L 100 130 L 460 130", sw=26) + P("M 270 130 L 370 40 L 470 130 h 40", sw=24) + P("M 24 30 L -60 120 L 10 170 M 40 50 L 170 20 L 200 -70", sw=20) + C(200, -78, 19, K) + T(P("M -40 -70 H 40 L 0 0 Z", "#FF9F43", 8) + P("M 0 0 V 50 M -28 52 H 28 M 14 -70 L 34 -116", sw=8) + C(34, -72, 16, "#7FD494", 5), 214, -120) + T(face("cool"), -46, -74), 330, 860, 1.0)
tafel("vollp", z, b, "#CDEFFB", "#A9E0F5", E(540, 1260, 470, 60, "#F0DDB8") + T(liege, 540, 1130, 1.1) + T(lieg, -20, 40, 1.05) + C(900, 520, 80, "#FFD65C", 9), "ALL INCLUSIVE", 290, 94); nod("d41x", z, b) if False else None
# 42-46 Bett / Staubsauger
a, z, z2, z3, z4, b = s("Endlich Bett") - L, s("6 Uhr") - L - .2, s("Mama saugt") - L, s("Neben deinem") - L, s("Dein persönl") - L, s("Eine Woche") - L - .15
def bett(i, day=False, moods=("sleep",)):
    o = R(-200, -200, 1480, 2400, grad("bed_d", (0, "#CFE3F7"), (1, "#E9F1FA")) if day else grad("bed_n", (0, "#4B568F"), (1, "#7380B8"))) + window(90, 300, 290, 340, day) + bild(720, 330, 220, 170) + R(-60, 830, 1200, 330, "#A66E47", 40, 12) + R(-20, 870, 1120, 250, "#8E5A3A", 26, 8) + R(200, 880, 680, 330, W_, 90, 11) + P("M 260 930 Q 540 1000 820 930", sw=6, st="#C9CFDB")
    return o + T(G(i + "-h", "".join(G(f"{i}-f-{m}", face(m), 1 if k == 0 else 0) for k, m in enumerate(moods))), 540, 985, 1.75) + P("M -80 1150 Q 540 1050 1160 1150 V 2100 H -80 Z", grad("blk", (0, "#7FA3E8"), (1, "#5B7DC4")), 12) + P("M -80 1200 Q 540 1100 1160 1200", sw=40, st="#EAF0FF") + P("M -80 1222 Q 540 1122 1160 1222 M 200 1300 Q 260 1600 180 1900 M 860 1290 Q 800 1600 900 1900", sw=7)
sc("bett", a, z, bett("d42") + "".join(G(f"z4{k}", TX(690 + k * 76, 850 - k * 90, "z", 100 + k * 28, W_, out=14, oc="#4B568F"), 0) for k in range(3)) + label(540, 210, "4:58 UHR", 90, W_), 1.0, 1.06); loop("#d42-h", {"y": -5}, a, z, .4); [pop(f"#z4{k}", a + .15 + k * .15, 690 + k * 76, 850 - k * 90, None) for k in range(3)]
o = R(-200, -200, 1480, 2400, grad("mrg", (0, "#7FC4F5"), (.55, "#FFE3B5"), (1, "#FFC98A"))) + G("sun43", C(540, 1080, 430, rad("sng", (0, "#FFF3B0", .9), (1, "#FFF3B0", 0))) + C(540, 1080, 190, "#FFD65C", 0)) + clouds(200, 330, 1.3) + clouds(880, 400, 1.0) + "".join(R(-60 + k * 170, 1130 - h_, 170, h_ + 900, c, 0, 9) + "".join(R(-30 + k * 170 + x_, 1160 - h_ + y_, 36, 46, "#FFF3C4", 2, 5) for x_ in (0, 70) for y_ in range(0, 700, 90)) for k, (h_, c) in enumerate(((220, "#C98F6B"), (340, "#D9A07A"), (180, "#B9786A"), (290, "#E0B088"), (380, "#C98F6B"), (230, "#D9A07A"), (300, "#B9786A"))))
sc("sechs", z, z2, o + G("k43", T(wecker(0, 0, "6:00"), 540, 800, 2.9)), 1.0, 1.06); tw("#sun43", {"y": 0}, z, z2 - z, {"y": 200}); q("bird", z + .05); q("beep", s("6 Uhr")); q("beep", s("6 Uhr") + .2)
saug = lambda: P("M 0 0 L -250 360", sw=30) + P("M 0 0 L -250 360", sw=14, st="#C9D0DC") + P("M -340 350 H -200 L -180 400 H -370 Z", "#23262F", 9) + P("M 20 -10 Q 190 40 180 250", sw=30) + P("M 20 -10 Q 190 40 180 250", sw=14, st="#5B6276") + P("M 60 390 Q 50 250 190 246 Q 330 250 320 390 Z", "#E5484D", 11) + C(120, 392, 40, "#23262F", 9) + C(270, 392, 40, "#23262F", 9) + R(150, 276, 90, 34, "#FF9A9E", 10, 6)
sc("saugt", z2, z3, R(-200, -200, 1480, 1500, grad("bed_d", (0, "#CFE3F7"), (1, "#E9F1FA"))) + window(110, 330, 300, 360, True) + bild(720, 360, 220, 170) + floor(1130) + G("m44g", fig("m44", 700, 1340, 1.35, ("happy",), "mama", "robe", "hold", "hip") + T(saug(), 422, 856, 1.15)) + G("wr", TX(560, 230, "WRUMMMM!", 130, YEL, out=30), 0), 1.0, 1.05); loop("#m44g", {"x": -60}, z2, z3, .22); pop("#wr", z2 + .1, 560, 230, None); loop("#wr", {"x": 9}, z2 + .32, z3, .05, "none"); q("vacuum", z2, d=z4 - z2)
sc("neben", z3, z4, bett("d45", True, ("shock",)) + G("dz", T(P("M 420 -640 L 0 0", sw=70) + P("M 420 -640 L 0 0", sw=40, st="#C9D0DC") + P("M -150 -30 H 130 L 170 70 H -190 Z", "#23262F", 11) + R(-150, 60, 280, 22, "#E5484D", 6, 6), 800, 960)) + G("li45", "".join(P(f"M {620 + k * 24} {880 + k * 56} h 60", sw=10, st=RED) for k in range(3))), 1.0, 1.08, "50% 52%"); loop("#dz", {"x": -70}, z3, z4, .11); loop("#d45-h", {"x": 9}, z3, z4, .04, "none"); shake("neben", z3 + .05, 7, 14)
stern = lambda x, y: P("M 0 -40 L 12 -13 L 41 -11 L 18 7 L 26 36 L 0 19 L -26 36 L -18 7 L -41 -11 L -12 -13 Z", YEL, 7, ex=f'transform="translate({x},{y})"')
tafel("weck", z4, b, "#FFE9C7", "#FFD9A0", fig("m46", 680, 1340, 1.3, ("happy",), "mama", "robe", "hold", "hip") + T(saug(), 412, 875, 1.05) + "".join(G(f"sr{k}", stern(300 + k * 120, 450), 0) for k in range(5)), "HOTEL MAMA", 290, 116); [pop(f"#sr{k}", z4 + .3 + k * .1, 300 + k * 120, 470, "tick") for k in range(5)]; nod("m46", z4, b, 7, .2)
# 47/48 Eine Woche später, 4 Uhr
a, z, z2, z3, b = s("Eine Woche") - L - .15, s("4 Uhr nachts") - L, s("Es klingelt") - L - .1, s("Papa steht") - L - .2, s("Der Bastard hat") - L - .08
sc("woche", a, z, R(-200, -200, 1480, 2400, "#15161B") + G("wo", TX(540, 760, "EINE WOCHE", 140, W_) + TX(540, 910, "SPÄTER", 140, YEL)), 1.0, 1.06); q("sting", a + .05)
sc("vier", z, z2, nstreet("s48") + hs + R(475, 1010, 130, 240, "#8E5A3A", 6, 9) + C(580, 1135, 9, YEL, 4) + "".join(R(x, y, 130, 130, "#1E2347", 3, 9) + P(f"M {x + 65} {y} v 130 M {x} {y + 65} h 130", sw=5) for x, y in fe) + G("w48", T(wecker(0, 0, "4:00"), 540, 800, 2.3), 0), 1.0, 1.06); pop("#w48", z + .1, 540, 700, "tick"); q("cricket", z + .2)
fing = P("M 1240 900 L 960 720", sw=130) + P("M 985 735 L 775 628", sw=66) + C(965, 722, 62, K)
o = R(-200, -200, 1480, 2400, grad("kl", (0, "#CFD6E2"), (1, "#AEB8C9"))) + "".join(R(-100 + (r_ % 2) * 90 + c * 180, r_ * 90 - 40, 172, 82, "#C2CAD8", 4) for r_ in range(24) for c in range(-1, 8)) + dunkel(.28) + R(210, 330, 660, 700, grad("klp", (0, "#F5F7FB"), (1, "#C9D0DC")), 36, 11) + "".join(P(f"M {360 + k * 45} 400 V 480", sw=11) for k in range(9)) + R(270, 550, 330, 120, W_, 10, 8) + TX(435, 628, "FAMILIE", 52) + G("bt49", C(730, 610, 62, "#FFD977", 10) + C(730, 610, 42, YEL)) + R(270, 760, 540, 190, W_, 10, 8) + TX(540, 838, "RUHE!", 74, RED) + TX(540, 912, "gez. Mama", 44)
sc("kling", z2, z3, o + G("w49", P("M 640 520 q -40 90 0 180 M 820 520 q 40 90 0 180", sw=13, st=RED), 0) + G("f49", fing) + G("l49", label(540, 250, "DING DONG!", 116, YEL), 0), 1.0, 1.06, "66% 34%")
t = s("Es klingelt") + .02; tw("#f49", {"x": 0, "y": 0}, t - .1, .12, {"x": 200, "y": 130}, "power3.in"); show("#w49", t); loop("#w49", {"opacity": .1}, t + .1, z3, .1, "none"); pop("#l49", t + .05, 540, 250, None); q("dingdong", t)
hut = P("M -54 0 L 0 -150 L 54 0 Z", "#5BC0FF", 9) + P("M -34 -54 L 40 -34 M -16 -104 L 20 -92", sw=9, st=YEL) + C(0, -156, 18, "#FF8AD8", 6)
sc("papat", z3, b, flur() + tb + G("p50g", fig("p50", 540, 1230, 1.3, ("shock", "smile"), "papa", "unter", "down", "wave", head_ex=T(hut, 0, -70, .95, 8)) + T(flg, 540, 1230 - 1.3 * 424, 1.0)) + G("ld", label(540, 190, "PAPA?!", 130, YEL), 0), 1.0, 1.08, "50% 42%"); pop("#ld", z3 + .3, 540, 190, "boom"); armrot("p50", "R", 20, z3, b, .2); face_to("p50", "shock", "smile", z3 + .8); q("door", z3)
# 51 Schluss: Hook-Bild noch einmal, jetzt kriegt Papa den Ärger, Du schaust mit Popcorn zu
a = b
popc = P("M -58 -60 H 58 L 42 64 H -42 Z", W_, 9) + "".join(P(f"M {x} -56 L {x * .74:.0f} 60", sw=13, st=RED) for x in (-36, 0, 36)) + P("M -58 -60 H 58 L 42 64 H -42 Z", "none", 9) + "".join(C(x, y, 19, "#FFF1C2", 6) for x, y in ((-42, -72), (-10, -84), (24, -78), (48, -66), (6, -104), (-26, -100)))
sc("ende", a, TOTAL, wohnz("w51", sofa_=False) + G("rg3", E(620, 900, 520, 620, rad("redg", (0, "#FF6B5E", .55), (1, "#FF6B5E", 0)))) + fig("d52", 190, 1370, 1.12, ("happy",), L="down", Rr="hold", tr=T(popc, 0, -40, 1.0)) + fig("m51", 660, 1990, 1.95, ("grim", "angry"), "mama", "robe", "hip", "fist", shadow=False) + fluch("m51", VO + .75, ((90, 700), (980, 760), (410, 690), (1000, 960))) + titel("m51", (("WO WARST", 290, 140, W_), ("DU?!", 460, 210, YEL)), (VO + .12, VO + .5), "ende"), 1.0, 1.06)
face_to("m51", "grim", "angry", VO + .1); nod("m51", VO + .1, TOTAL, 6, .15); armrot("m51", "R", 24, VO + .1, TOTAL, .13); nod("d52", a, TOTAL, 7, .22); q("grumble", VO + .15, d=1.3)

# ---------- Ausgabe ----------
cen = lambda t: html.escape(re.sub(r"\bW(?=ichser)", "W", t).replace("Bastard", "B*stard").replace("Wichser", "W*chser"))
sub = []
for k, w in enumerate(WA):
    n = WA[k + 1]["s"] if k + 1 < len(WA) else TOTAL; en = n if n - w["e"] < .4 else w["e"] + .25
    sub.append(f'<div id="u{k}" class="clip sub" data-start="{w["s"]:.3f}" data-duration="{en - w["s"]:.3f}" data-track-index="9">{cen(w["t"])}</div>')
sch = "".join(f'<div id="sc-{i}" class="clip scene" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="1"><div class="cam" id="c-{i}"><div class="cam" id="h-{i}"><svg viewBox="-60 -60 1200 2040" width="1200" height="2040"><g transform="translate(0,{SH})">{o}</g></svg></div></div></div>' for SH in (100,) for i, a, b, o in SC)
doc = f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>4 Uhr nach Hause</title><script src="assets/gsap.min.js"></script><style>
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
