#!/usr/bin/env python3
"""Video 85 „Arzt-Wartezimmer“ – Look & Schnitt wie Referenz „Fahr rechts rüber“."""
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
N5 = [w["s"] for w in WA if w["t"].startswith("Nur 5 Minuten")]   # 3x derselbe Satz: Anfang, Mitte, Schluss
OPAB = lambda l=560, w=74: bart(l, w)

# 1 HOOK: Du zwischen Opa und Skelett
a, b = 0, s("Freu dich") - L
o = praxis(tuer=False, plakat=False) + netz(-60, -60, 1.5) + netz(1140, -60, 1.5, True)
o += skelett("sk1", 175, 1330 + 110, 1.4) .replace("translate(175,1440)", "translate(175,1440)")
sc("hook", a, b, o.replace('<g transform="translate(175,1440)', stuhl(175, 1330, 1.4) + '<g transform="translate(175,1440)') + sitz("d1", 540, 1330, 1.4, moods=("happy", "shock"), L="hold", Rr="hold") + sitz("o1", 905, 1330, 1.4, moods=("flat",), hair="opa", top="opa", head_ex=OPAB(520)) + netz(20, 700, .7) + titel("h1", (("NUR 5", 290, 170, W_), ("MINUTEN!!", 450, 160, YEL)), (.02, .35), "hook"), 1.0, 1.08, "50% 55%")
face_to("d1", "happy", "shock", .75); q("cricket", .5); nod("o1", a, b, 4, .4)
# 2 Freu dich: Praxis von außen
a, b = zwei("Freu dich", "Dein Termin")
o = R(-200, -200, 1480, 1300, grad("tag", (0, "#7FC4F5"), (1, "#D5EEFB"))) + clouds(180, 200, 1.3) + clouds(880, 150, 1.0) + R(130, 330, 820, 890, grad("prh", (0, "#F6E3C3"), (1, "#E9CB9C")), 0, 12) + R(100, 300, 880, 60, "#D9695F", 6, 10) + R(200, 420, 680, 130, W_, 10, 9) + TX(540, 508, "PRAXIS DR. LAHM", 72, RED) + R(430, 700, 220, 520, "#8E5A3A", 6, 11) + R(460, 740, 160, 200, "#BFE3F5", 4, 7) + C(625, 990, 13, YEL, 5) + "".join(R(x, 680, 160, 220, "#BFE3F5", 4, 9) + P(f"M {x + 80} 680 v 220", sw=7) for x in (190, 730)) + R(-200, 1210, 1480, 1000, grad("geh", (0, "#C9CDD6"), (1, "#A5ABB8")), 0, 10) + plant(110, 1290, 1.0) + plant(970, 1290, 1.0)
sc("praxis", a, b, o + G("d2g", fig("d2", 420, 1370, 1.3, ("happy",), L="wave", Rr="down", legs="walk")), 1.0, 1.06); tw("#d2g", {"x": 130}, a, b - a, {"x": -90}, "none"); bob("d2", a, b, -20, .15); q("bird", a); [q("step", a + k * .2) for k in range(3)]
# 3/4 Termin / Süß
a, z, b = s("Dein Termin") - L, s("Süß") - L, N5[0] - L
karte = R(-330, -250, 660, 500, "#000", 14, ex='opacity=".18" transform="translate(16,20)"') + R(-330, -250, 660, 500, W_, 14, 11) + R(-330, -250, 660, 120, "#5FB8A5", 14, 11) + TX(0, -166, "IHR TERMIN", 78, W_) + TX(0, 60, "9:00", 210) + TX(0, 160, "pünktlich, versprochen", 44, "#8D95AA")
sc("termin", a, z, rays("#E3F5EF", "#C8EADF") + G("kt", T(karte, 540, 780, 1.12, -4)), 1.0, 1.07); tw("#kt", {"y": 0}, a, .25, {"y": -1200}, "back.out(1.3)"); q("whoosh", a)
sc("suess", z, b, rays("#FBDDE6", "#F6C6D5") + fig("mf4", 540, 1870, 2.0, ("happy",), "mfa", "mfa", "hip", "point", shadow=False) + G("ha", TX(540, 370, "HAHAHA!", 190, YEL, out=32), 0), 1.0, 1.06); pop("#ha", z + .05, 540, 350, None); loop("#ha", {"rotation": 4, "svgOrigin": "540 350"}, z + .28, b, .08); nod("mf4", z, b, 10, .09); q("laugh", z)
# 5/6 Empfang / Humor
def empfang(i, mood, arms=("hip", "wave"), ex=""):
    return R(-200, -200, 1480, 1500, grad("emp", (0, "#A8D8CC"), (1, "#D3EDE4"))) + plant(120, 1100, 1.1) + "".join(R(620 + (k % 3) * 130, 330 + (k // 3) * 150, 112, 130, ("#F4C23E", "#5B8DEF", "#E5695E", "#6CC08B", "#B486E0", "#FF9F43")[k], 4, 7) for k in range(6)) + ex + fig(i, 540, 1480, 1.6, (mood,), "mfa", "mfa", *arms, shadow=False) + R(-60, 1090, 1200, 60, "#F2ECE0", 8, 11) + R(-30, 1150, 1140, 700, grad("thr", (0, "#5FB8A5"), (1, "#3F8F7E")), 0, 11) + TX(540, 1300, "ANMELDUNG", 96, W_) + R(800, 990, 190, 100, "#23262F", 8, 8) + T(R(-20, -50, 40, 60, "#8CCBFF", 4, 6) + P("M -6 -50 v -36 M 8 -50 v -28", sw=7, st=RED), 170, 1085)
a, z, b = N5[0] - L, s("Die Frau") - L, s("Das Warte") - L
sc("emp", a, z, empfang("mf5", "happy") + G("b5", bubble(540, 250, "5 MINUTEN!", 128), 0), 1.0, 1.06); pop("#b5", a + .12, 540, 330); armrot("mf5", "R", 24, a, z, .18); nod("mf5", a, z, 7, .2)
ziegel = R(-200, -200, 1480, 2400, "#8E4A3E") + "".join(R(-120 + (r_ % 2) * 70 + c_ * 140, r_ * 62 - 60, 130, 52, "#A65A4A", 4) for r_ in range(34) for c_ in range(10))
spot = f'<polygon points="470,-100 610,-100 860,1340 220,1340" fill="#FFF3C4" opacity=".42"/>' + E(540, 1340, 320, 50, "#FFF3C4", ex='opacity=".6"')
sc("humor", z, b, ziegel + R(-200, 1250, 1480, 900, "#4A2E28", 0, 10) + spot + T(micro, 330, 880, .95) + fig("mf6", 580, 1340, 1.35, ("happy",), "mfa", "mfa", "hold", "wave") + G("cm", label(540, 290, "COMEDY-NACHT", 104, YEL), 0), 1.0, 1.05); pop("#cm", z + .12, 540, 290); nod("mf6", z, b, 8, .18); q("rim", b - .55); q("laugh", z + .2)
# 7/8 voll
LEUTE = (("nb", "hood"), ("mama", "robe"), ("bro", "hood"), ("oma", "oma"), ("papa", "hm"), ("kmama", "kmama"), ("cap", "pj"), ("hm", "hm"), ("teen", "hood"), ("", ""))
def reihe(p, y, s_, n, off, xs=None, moods=("flat", "sleep", "flat", "shock", "flat", "grim")):
    return "".join(sitz(f"{p}{k}", (xs[k] if xs else off + k * 1080 / n), y, s_, moods=(moods[(k * 7 + n) % len(moods)],), hair=LEUTE[(k * 3 + n) % 10][0], top=LEUTE[(k * 3 + n) % 10][1], L=("down", "hip", "hold")[k % 3], Rr=("hold", "down")[k % 2], col=("#4F9BD9", "#5FB8A5", "#F0A04B")[n % 3]) for k in range(n))
a, z, b = s("Das Warte") - L, s("30 neue") - L, s("Der Bastard links") - L
crowd = lambda p: praxis(tuer=False, plakat=False) + R(290, 130, 500, 120, W_, 8, 9) + TX(540, 212, "WARTEZIMMER", 58) + reihe(p + "a", 760, .74, 8, 66) + R(-200, 740, 1480, 60, "#B4AE9E", ex='opacity=".0"') + reihe(p + "b", 1040, .92, 7, 76) + reihe(p + "c", 1360, 1.12, 5, 108)
sc("voll", a, z, crowd("v"), 1.12, 1.0, "50% 60%", punch=False)
for k in range(5): nod(f"vc{k}", a, z, 6 if k % 2 else -6, .22 + k * .03)
sc("freunde", z, b, rays("#FFE9C7", "#FFDDA6") + fig("d8", 540, 1340, 1.4, ("happy",), L="wide", Rr="wide") + "".join(T(fig(f"fr{k}", 0, 0, .95, ("flat",), h_, t_), x, 1340) for k, (x, h_, t_) in enumerate(((150, "nb", "hood"), (930, "oma", "oma")))) + G("c8", T(R(-190, -130, 380, 260, W_, 8, 11) + "".join(G(f"fz{k}", TX(0, 36, v, 180, RED), 1 if k == 0 else 0) for k, v in enumerate((4, 12, 21, 30))) + TX(0, 104, "FREUNDE", 56), 540, 340, 1.0, -3), 0), 1.0, 1.05); pop("#c8", z + .08, 540, 340); bob("d8", z, b, -14, .2)
for k in range(1, 4): t = z + .18 + k * .14; hide(f"#fz{k - 1}", t); show(f"#fz{k}", t); q("tick", t)
# 9/10 Niesen / Dusche
a, z, b = s("Der Bastard links") - L, s("Gratis") - L, s("Rechts") - L
tropf = lambda x, y, r_=20: P(f"M {x} {y - r_ * 1.4} q {r_ * 1.2} {r_ * 1.5} 0 {r_ * 2.4} q {-r_ * 1.2} {-r_ * .9} 0 {-r_ * 2.4} Z", "#8CD0F5", 6, "#3B86D8")
nieser = G("nf-a", face("grim")) + G("nf-b", C(0, 0, 78, W_, 11) + P("M -46 -16 L -14 -4 L -46 8 M 46 -16 L 14 -4 L 46 8", sw=10) + E(6, 40, 34, 30, K) + E(6, 54, 20, 12, "#F2727F") + E(0, 14, 15, 11, "#FF8FA8", 5), 0)
rd = random.Random(7)
sc("niest", a, z, praxis(tuer=False) + T(G("n9h", nieser + HAIR["nb"]) + "", 300, 800, 2.3) + T(P("M -26 -240 V 60 M 26 -240 V 60", sw=40) + P("M -26 -240 V 60 M 26 -240 V 60", sw=24, st="#3D5A8A") + P("M 0 -450 V -400", sw=26) + shirt("hood") + P("M -52 -396 L -84 -300 L -70 -210 M 52 -396 L 84 -300 L 70 -210", sw=36) + P("M -52 -396 L -84 -300 L -70 -210 M 52 -396 L 84 -300 L 70 -210", sw=20, st="#5FB878") + C(-70, -204, 19, K) + C(70, -204, 19, K), 300, 1990, 2.3) + T(G("d9h", G("d9a", face("smile")) + G("d9b", face("shock"), 0)), 830, 860, 1.75) + T(P("M 0 -452 V 200", sw=26) + P("M 0 -396 L -56 -310 L -40 -214 M 0 -396 L 56 -310 L 40 -214", sw=20) + C(-40, -210, 19, K) + C(40, -210, 19, K), 830, 1780, 1.75) + G("tr9", "".join(tropf(x, y, r_) for x, y, r_ in ((520, 830, 24), (590, 900, 18), (640, 800, 28), (700, 880, 22), (560, 980, 20), (660, 960, 16), (730, 990, 26), (610, 720, 18), (690, 700, 20))), 0) + G("hs", TX(540, 330, "HATSCHIII!!", 165, YEL, out=32), 0), 1.0, 1.06)
t = s("niest dich") + .1; tw("#n9h", {"rotation": -14, "transformOrigin": "50% 60%"}, a, t - a - .05, {"rotation": 0, "transformOrigin": "50% 60%"}); tw("#n9h", {"rotation": 16, "transformOrigin": "50% 60%"}, t, .1, ease="power3.in"); show("#nf-b", t); hide("#nf-a", t); tw("#tr9", {"opacity": 1, "x": 90}, t + .05, .22, {"opacity": 0, "x": -140}); show("#d9b", t + .15); hide("#d9a", t + .15); pop("#hs", t, 540, 320, None); shake("niest", t + .05, 20, 9); q("sneeze", t - .35)
kab = R(-200, -200, 1480, 2400, grad("fli", (0, "#BFE4EA"), (1, "#E3F5F7"))) + "".join(R(x, y, 118, 118, "#FFFFFF", 6, ex='opacity=".45"') for x in range(-60, 1150, 130) for y in range(-60, 2000, 130)) + P("M 760 -100 V 330 H 600", sw=34) + P("M 760 -100 V 330 H 600", sw=18, st="#C9D0DC") + P("M 500 400 Q 510 340 590 326 Q 670 340 680 400 Z", "#C9D0DC", 10)
haube = P("M -86 -30 Q -90 -124 0 -128 Q 90 -124 86 -30 Q 0 -56 -86 -30 Z", "#FF9FC0", 9) + "".join(C(x, y, 9, W_) for x, y in ((-40, -84), (6, -104), (44, -76), (4, -66)))
sc("dusche", z, b, kab + E(590, 1350, 330, 46, "#8CD0F5", 8) + fig("d10", 590, 1340, 1.35, ("happy",), L="up", Rr="hold", head_ex=haube, shadow=False) + G("wa", "".join(P(f"M {520 + k * 24} {420 + (k % 3) * 40} v 60 M {500 + k * 30} {620 + (k % 4) * 50} v 60 M {480 + k * 34} {900 + (k % 3) * 60} v 60", sw=9, st="#5BB8F5") for k in range(7))) + G("l10", label(400, 250, "0,00 €", 130, YEL), 0), 1.0, 1.05); loop("#wa", {"y": 90}, z, b, .12, "none"); pop("#l10", z + .1, 400, 250); q("shower", z, d=b - z); nod("d10", z, b, 8, .2)
# 11 Opa
a, b = zwei("Rechts sitzt", "Der kam als")
sc("opa", a, b, praxis(plakat=True) + sitz("d11", 280, 1340, 1.25, moods=("smile",), L="down", Rr="hold", nr="7") + sitz("o11", 700, 1340, 1.35, moods=("flat",), hair="opa", top="opa", nr="8", head_ex=OPAB(700, 80)) + netz(560, 830, .8), 1.0, 1.1, "66% 55%"); nod("o11", a, b, 4, .4); q("cricket", a + .1)
# 12/13 Er wird alt
a, z, b = s("Der kam als") - L, s("Wegen") - L, s("Sein Bart") - L
alter = (("kid", "kid", .74, "1946", "happy", ""), ("teen", "hood", 1.05, "1961", "smile", ""), ("papa", "hm", 1.25, "1988", "flat", bart(120, 60, "#7A5236")), ("opa", "opa", 1.3, "2026", "flat", OPAB(560, 78)))
st12 = (z - a) / 4
sc("alt", a, z, praxis(tuer=False, plakat=False) + "".join(G(f"al{k}", stuhl(540, 1340, 1.35, nr="8") + fig(f"am{k}", 540, (1340 + 76 * 1.35) if k else 1300, s_, (m,), h_, t_, "hold" if k == 0 else "down", "down", "sit", shadow=False, head_ex=x_), 1 if k == 0 else 0) for k, (h_, t_, s_, _, m, x_) in enumerate(alter)) + "".join(G(f"jz{k}", label(540, 330, v[3], 190, YEL if k < 3 else W_), 1 if k == 0 else 0) for k, v in enumerate(alter)), 1.0, 1.06)
for k in range(1, 4): t = a + k * st12; hide(f"#al{k - 1}", t); show(f"#al{k}", t); hide(f"#jz{k - 1}", t); show(f"#jz{k}", t); q("boom", t); shake("alt", t, 6, 3)
akte = R(-300, -380, 600, 780, "#D9B27A", 14, 11) + P("M -300 -340 V -430 H -60 L -20 -380", "#D9B27A", 11) + R(-240, -300, 480, 640, "#FBF3DF", 4, 8) + TX(0, -200, "AKTE 1946", 88) + "".join(R(-190, y, w_, 18, "#D8CBA8", 6) for y, w_ in ((-150, 380), (-110, 300))) + TX(0, 50, "SCHNUPFEN", 78, RED) + TX(0, 130, "in Bearbeitung", 46, "#8D7A5A")
sc("akte", z, b, rays("#F3E6CC", "#E6D2AC") + G("ak13", T(akte, 540, 790, 1.1, 3)) + G("st13", "".join(C(200 + k * 97, 620 + (k * 137) % 500, 14 + k % 3 * 8, "#C9B58A", ex='opacity=".6"') for k in range(8))), 1.0, 1.06); tw("#ak13", {"y": 0}, z, .14, {"y": -260}, "power3.in"); shake("akte", z + .13, 12, 4); q("thud", z + .12, g=.6); tw("#st13", {"y": -120, "opacity": 0}, z + .15, b - z - .15, {"y": 0, "opacity": 1})
# 14 Bart mit Postleitzahl
a, b = zwei("Sein Bart", "Er hat hier")
tal = P("M 300 520 Q 260 900 120 1120 Q -60 1400 -160 1500 V 1900 H 1240 V 1500 Q 1120 1400 960 1120 Q 820 900 780 520 Q 540 640 300 520 Z", "#F4F6FA", 12) + "".join(P(f"M {540 + dx * .35:.0f} 640 Q {540 + dx * .7:.0f} 980 {540 + dx} 1560", sw=6, st="#B9C0CE") for dx in (-560, -380, -200, -60, 90, 240, 420, 600))
haus_ = lambda x, y, s_, c: T(R(-60, -90, 120, 90, c, 0, 8) + P("M -76 -88 L 0 -160 L 76 -88 Z", "#D9574B", 8) + R(-16, -52, 32, 52, "#8E5A3A", 0, 6) + R(-48, -72, 24, 26, "#FFDB7A", 0, 5) + R(24, -72, 24, 26, "#FFDB7A", 0, 5), x, y, s_)
ort = P("M -90 130 V 60 M 90 130 V 60", sw=17) + R(-280, -120, 560, 190, YEL, 10, 11) + TX(0, -34, "BARTHAUSEN", 74) + TX(0, 40, "99999", 62)
sc("plz", a, b, praxis(tuer=False, plakat=False) + tal + T(face("smile") + HAIR["opa"] + bart(60, 60), 540, 430, 2.0) + haus_(200, 1230, 1.0, "#F7C59F") + haus_(360, 1130, .7, "#A8D8EA") + haus_(900, 1250, 1.1, "#F6E3A1") + G("bus", T(R(-90, -80, 180, 66, "#E5484D", 10, 8) + "".join(R(-76 + k * 40, -70, 30, 28, "#BFE3F5", 3, 5) for k in range(4)) + C(-48, -12, 17, K) + C(48, -12, 17, K), 260, 1350)) + G("ort", T(ort, 600, 1060, 1.0, -3), 0), 1.12, 1.0, "50% 25%", punch=False); pop("#ort", s("eigene Post") - .1, 600, 1060, "boom"); tw("#bus", {"x": 560}, a, b - a, {"x": -200}, "none")
# 15-17 Hochzeit / Braut / Enkel
a, z, z2, b = s("Er hat hier") - L, s("Seine Braut") - L, s("Seine Enkel") - L, s("In der Ecke") - L
bogen = P("M 150 1190 V 640 Q 150 280 540 280 Q 930 280 930 640 V 1190", sw=40) + P("M 150 1190 V 640 Q 150 280 540 280 Q 930 280 930 640 V 1190", sw=20, st="#7FBF5A") + "".join(C(540 + 390 * math.cos(math.radians(v)), 640 + 360 * math.sin(math.radians(v)), 32, c, 7) for v, c in zip(range(180, 361, 22), ("#FF9FC0", "#FFFFFF", "#FF7A9E") * 4)) + C(150, 820, 28, "#FF9FC0", 7) + C(930, 820, 28, "#FFFFFF", 7) + C(150, 1010, 28, "#FFFFFF", 7) + C(930, 1010, 28, "#FF9FC0", 7)
sc("hochz", a, z, praxis(tuer=False, plakat=False) + bogen + fig("o15", 390, 1360, 1.15, ("happy",), "opa", "opa", "down", "hold", head_ex=OPAB(300, 66)) + fig("br15", 700, 1360, 1.1, ("happy",), "braut", "braut", "hold", "down") + hearts("h15", ((540, 640, 2.4), (300, 520, 1.4), (800, 540, 1.4))) + G("l15", label(540, 170, "JA, ICH WARTE!", 84, YEL), 0), 1.0, 1.05); pop("#l15", a + .2, 540, 170); [loop(f"#h15{k}", {"y": -34}, a, z, .25) for k in range(3)]; q("tada", a + .1); nod("o15", a, z, 5, .25); nod("br15", a, z, -5, .25)
sc("braut", z, z2, praxis(tuer=False) + sitz("d16", 210, 1340, 1.1, moods=("shock",), L="down", Rr="down", nr="7") + stuhl(690, 1340, 1.5, "#F0A04B") + fig("br16", 690, 1340 + 114, 1.5, ("touched",), "braut", "braut", "hold", "hold", "sit", shadow=False) + G("p16", P("M 960 520 Q 900 600 800 690", sw=16, st=RED) + P("M 800 690 l 12 -58 M 800 690 l 58 -12", sw=16, st=RED) + label(850, 440, "STUHL 4", 66, W_, rot=4, pad=22), 0), 1.0, 1.07, "62% 50%"); pop("#p16", s("auf Stuhl 4") - .05, 880, 500); nod("br16", z, z2, 5, .3)
sc("enkel", z2, b, praxis(tuer=False, plakat=False) + stuhl(540, 1340, 1.7, "#5FB8A5", "10") + "".join(G(f"en{k}", fig(f"ek{k}", x, y, .82, (m,), h_, "kid", *ar, "sit", shadow=False), 0) for k, (x, y, m, h_, ar) in enumerate(((390, 1170, "happy", "kid", ("wave", "down")), (690, 1170, "smile", "teen", ("down", "wave")), (540, 900, "happy", "", ("up", "up"))))) + G("l17", label(540, 250, "3. GENERATION", 88, YEL), 0), 1.0, 1.05); [pop(f"#en{k}", z2 + .1 + k * .28, x, y - 300) for k, (x, y) in enumerate(((390, 1170), (690, 1170), (540, 900)))]; pop("#l17", z2 + 1.0, 540, 250); [bob(f"ek{k}", z2 + .4 + k * .28, b, -16, .14 + k * .02) for k in range(3)]
# 18-20 Ritter
a, z, z2, b = s("In der Ecke") - L, s("Pfeil") - L, s("Seit 800") - L, s("Daneben") - L
schwert = P("M 0 0 V -420", sw=34) + P("M 0 0 V -420", sw=17, st="#DDE3EE") + P("M -60 0 H 60", sw=30) + P("M -60 0 H 60", sw=14, st="#D9AE3F") + P("M 0 0 V 80", sw=26) + C(0, 92, 20, "#D9AE3F", 8)
sc("ritter", a, z, praxis(tuer=False, plakat=False) + netz(-60, -60, 1.8) + stuhl(540, 1340, 1.5, "#8D95AA", "11") + fig("r18", 540, 1454, 1.5, ("flat",), "ritter", "ritter", "hold", "down", "sit", shadow=False) + T(schwert, 215, 1290, 1.3) + netz(640, 760, .7), 1.0, 1.08); nod("r18", a, z, 4, .35); q("clang", a + .1)
bein = P("M 1200 380 L 560 560 L 520 1500", sw=230) + P("M 1200 380 L 560 560 L 520 1500", sw=200, st="#B9C2D0") + C(570, 590, 150, "#DDE3EE", 13) + C(570, 590, 96, "none", 7, "#8D95AA") + "".join(C(x, y, 11, K) for x, y in ((470, 520), (670, 520), (470, 670), (670, 670))) + P("M 440 900 H 640 M 430 1150 H 630", sw=9)
pfeil = P("M 0 0 L -430 -190", sw=34) + P("M 0 0 L -430 -190", sw=16, st="#A66E47") + P("M -430 -190 L -520 -290 L -470 -170 L -540 -170 L -400 -130 Z", "#E5484D", 9)
sc("pfeil", z, z2, R(-200, -200, 1480, 2400, grad("prx", (0, "#A8D8CC"), (1, "#D3EDE4"))) + bein + G("pf", T(pfeil, 520, 580)) + G("boi", TX(540, 330, "BOINGGG", 150, YEL, out=30), 0), 1.0, 1.05); loop("#pf", {"rotation": 5, "svgOrigin": "520 580"}, z, z2, .05, "none"); pop("#boi", z + .08, 540, 330, None); shake("pfeil", z + .05, 12, 5); q("boing", z + .03)
tafel("acht", z2, b, "#E4E0FA", "#CFC8F3", fig("r20", 540, 1340, 1.35, ("flat",), "ritter", "ritter", "hip", "hold") + G("kr", T(R(-250, -110, 500, 220, W_, 8, 11) + "".join(G(f"kz{k}", TX(0, 50, v, 160, RED), 1 if k == 0 else 0) for k, v in enumerate((2026, 1800, 1500, 1226))), 540, 1150, 1.0, -3)), "SEIT 1226", 290, 130, .75)
for k in range(1, 4): t = z2 + .1 + k * .17; hide(f"#kz{k - 1}", t); show(f"#kz{k}", t); q("tick", t)
# 21/22 Skelett
a, z, b = s("Daneben") - L, s("Das ist als") - L, s("Die Zeitschrift") - L
sc("skel", a, z, praxis(tuer=False) + netz(1140, -60, 1.5, True) + stuhl(560, 1340, 1.5, "#F0A04B", "12") + skelett("sk21", 560, 1454, 1.5) + netz(450, 760, .8) + netz(690, 1010, .5), 1.0, 1.1, "52% 45%"); nod("sk21", a, z, 7, .16); q("rattle", a, d=z - a); q("sting", a + .05)
sc("dran", z, b, praxis(tuer=False, plakat=False) + stuhl(540, 1340, 1.35, "#F0A04B", "12") + skelett("sk22", 540, 1442, 1.35, (118, 168), (118, 168)) + R(190, 180, 700, 300, "#15161B", 22, 12) + TX(540, 270, "NÄCHSTER", 70, "#FF9A94") + G("nz", TX(540, 430, "NR. 12", 150, "#6BE585"), 0), 1.0, 1.06); pop("#nz", z + .15, 540, 400, "ding"); bob("sk22", z, b, -20, .13); nod("sk22", z, b, 10, .13)
# 23/24 Stein
a, z, b = s("Die Zeitschrift") - L, s("Titelseite") - L, s("Die Tür") - L
stein = P("M -210 -270 L 180 -286 L 224 -200 L 212 250 L 120 284 L -190 270 L -230 180 Z", "#A5ABB8", 12) + P("M -190 -250 L 170 -264 M -150 230 l 60 -30 l 20 34 M 150 -120 l 40 26", sw=7, st="#7A8292")
sc("stein", a, z, praxis(tuer=False) + sitz("d23", 540, 1340, 1.35, moods=("shock",), L="hold", Rr="hold", nr="7") + G("sg", T(stein + TX(0, -140, "HÖHLEN-", 72, "#4A5268") + TX(0, -64, "WOCHE", 86, "#4A5268"), 540, 1010, .95)) + G("rm", TX(540, 270, "RUMMS!", 160, YEL, out=30), 0), 1.0, 1.06); tw("#sg", {"y": 0}, a, .2, {"y": -900}, "power3.in"); pop("#rm", a + .2, 540, 270, None); shake("stein", a + .2, 18, 7); q("thud", a + .18, g=.8); nod("d23", a, z, 4, .1)
rad_ = C(0, 0, 150, "none", 34) + C(0, 0, 150, "none", 14, "#7A8292") + C(0, 0, 26, "#7A8292", 10) + "".join(P(f"M 0 0 L {132 * math.cos(math.radians(v)):.0f} {132 * math.sin(math.radians(v)):.0f}", sw=16) for v in range(0, 360, 60))
sc("titel", z, b, R(-200, -200, 1480, 2400, grad("hoe", (0, "#6E5B4A"), (1, "#3E3128"))) + T(stein, 540, 770, 2.15) + TX(540, 400, "HÖHLENWOCHE", 104, "#4A5268") + G("rdg", T(rad_, 540, 720, 1.25)) + G("rd", TX(540, 1070, "DAS RAD", 130, RED, out=18, oc=W_) + TX(540, 1190, "IST DA!", 130, RED, out=18, oc=W_), 0), 1.0, 1.07); loop("#rdg", {"rotation": 300, "transformOrigin": "50% 50%"}, z, b, 1.5, "none"); pop("#rd", s("Das Rad") - .03, 540, 1100, "boom")
# 25-27 Tür
a, z, z2, b = s("Die Tür") - L, s("Alle spr") - L, s("Falscher") - L, s("Ein Privat") - L
gr = R(-200, -200, 1480, 1500, grad("prx", (0, "#A8D8CC"), (1, "#D3EDE4"))) + floor(1240, "#D9D4C6", "#B4AE9E") + R(260, 180, 560, 1070, "#F2ECE0", 4, 13) + R(300, 220, 480, 1030, "#FFF9DC")
sc("tauf", a, z, gr + G("li25", f'<polygon points="300,220 780,220 1300,1900 -220,1900" fill="#FFF3C4" opacity=".6"/>' + C(540, 700, 420, rad("sng", (0, "#FFF3B0", .9), (1, "#FFF3B0", 0))), 0) + G("tu25", R(300, 220, 480, 1030, "#C98B5E", 4, 11) + R(400, 320, 280, 120, W_, 8, 8) + TX(540, 410, "ARZT", 84) + C(350, 760, 22, YEL, 8)) , 1.0, 1.12, "50% 45%"); tw("#tu25", {"scaleX": .12, "svgOrigin": "780 700"}, a + .2, .5, {"scaleX": 1, "svgOrigin": "780 700"}, "power1.inOut"); tw("#li25", {"opacity": 1}, a + .25, .4); q("squeak", a + .1); q("choir", a + .3)
sp = ((130, "nb", "hood", .95), (330, "opa", "opa", 1.05), (540, "", "", 1.15), (760, "ritter", "ritter", 1.05), (960, "mama", "robe", .95))
sc("spring", z, z2, praxis(tuer=False, plakat=False) + "".join(stuhl(x, 1240, .95) for x, *_ in sp) + "".join(fig(f"sp{k}", x, 1330, s_, ("happy",), h_, t_, "up", "up", head_ex=OPAB(260, 62) if h_ == "opa" else "") for k, (x, h_, t_, s_) in enumerate(sp)) + G("ju", TX(540, 330, "JAAAAA!!", 185, YEL, out=32), 0), 1.0, 1.05); [bob(f"sp{k}", z, z2, -90, .15 + .012 * k) for k in range(5)]; pop("#ju", z + .1, 540, 320, None); shake("spring", z + .1, 9, 9); q("cheer", z)
tasse = R(-34, -50, 68, 62, W_, 8, 8) + P("M 34 -38 q 34 0 30 22 q -4 18 -30 14", sw=8) + E(0, -48, 32, 8, "#7A4A2A", 5)
sc("alarm", z2, b, gr + R(300, 220, 480, 1030, "#CFE8F5") + fig("dc27", 540, 1245, 1.35, ("smile",), "doc", "doc", "hold", "hip", tl=T(tasse, 0, -20, 1.2)) + G("l27", label(540, 235, "NUR KAFFEE", 112, YEL), 0), 1.0, 1.08, "50% 45%"); pop("#l27", z2 + .2, 540, 300); nod("dc27", z2, b, 5, .25); q("sad", z2 + .05)
# 28-30 Privatpatient
a, z, z2, b = s("Ein Privat") - L, s("Zack") - L, s("Der Wichser") - L, s("Dein Handy") - L
tepp = f'<polygon points="420,1190 700,1190 1000,1900 120,1900" fill="#C8344A" stroke="{K}" stroke-width="9"/><polygon points="446,1190 674,1190 940,1900 180,1900" fill="none" stroke="#F4C23E" stroke-width="9"/>'
sc("privat", a, z, praxis(tuer=False, plakat=False) + tepp + G("pv", fig("p28", 560, 1360, 1.45, ("smug",), "privat", "privat", "hip", "wave")) + "".join(R(x - 9, 1040, 18, 250, "#D9AE3F", 6, 7) + C(x, 1030, 21, YEL, 7) for x in (170, 910)) + G("gl", "".join(T(P("M 0 -40 L 9 -9 L 40 0 L 9 9 L 0 40 L -9 9 L -40 0 L -9 -9 Z", YEL, 7), x, y) for x, y in ((220, 640), (880, 560), (250, 900), (900, 860)))), 1.0, 1.07); tw("#pv", {"x": 0}, a, .5, {"x": -700}); loop("#gl", {"opacity": .15}, a, z, .15); q("tada", a + .15); [q("step", a + k * .14) for k in range(4)]
sc("zack", z, z2, praxis(plakat=False) + sitz("d29", 200, 1340, 1.15, moods=("shock",), L="down", Rr="down", nr="7") + G("zl", "".join(P(f"M {330 + k * 26} {760 + k * 90} h {420 - k * 20}", sw=16, st=W_) for k in range(6))) + G("wk", "".join(C(x, 1210 - k * 16, 44 - k * 5, W_, 7) for k, x in enumerate((640, 720, 790)))) + G("za", TX(560, 330, "ZACK!", 230, YEL, out=36), 0), 1.0, 1.06); tw("#zl", {"x": 260, "opacity": 0}, z, .5, {"x": -120, "opacity": 1}); tw("#wk", {"x": -60, "opacity": 0}, z + .1, .5, {"x": 0, "opacity": 1}); pop("#za", z + .05, 560, 330, None); shake("zack", z + .05, 14, 5); q("whoosh", z); q("thud", z + .25, g=.6)
gk = R(-190, -120, 380, 240, grad("gold", (0, "#FFE58A"), (1, "#D9A62E")), 20, 11) + R(-160, -84, 66, 52, "#FFF3C4", 8, 6) + TX(0, 40, "PRIVAT", 88) + TX(0, 90, "0 Min. Wartezeit", 36)
tafel("nie", z2, b, "#FFF1C9", "#FFE39A", fig("p30", 560, 1340, 1.22, ("smug",), "privat", "privat", "up", "hip") + G("gk", T(gk, 270, 745, 1.0, -8)), "WARTEZEIT: 0", 290, 108); nod("p30", z2, b, 6, .2); loop("#gk", {"rotation": 5, "svgOrigin": "270 745"}, z2, b, .2); q("coins", z2 + .2)
# 31-33 Handy / Feuerlöscher
a, z, z2, b = s("Dein Handy") - L, s("Du liest") - L, s("Spannendes") - L, s("Draußen") - L
sc("leer", a, z, rays("#DCE0EA", "#C6CCDA") + G("h31", T(telefon(R(-120, -120, 220, 120, "none", 18, 12, W_) + R(106, -84, 20, 48, W_, 5) + R(-104, -104, 26, 88, RED, 5) + TX(0, 130, "0 %", 150, RED) + TX(0, 220, "Tschüss.", 60, W_), "#0B0D14"), 540, 780, 1.1)), 1.0, 1.06); loop("#h31", {"rotation": 2, "svgOrigin": "540 780"}, a, a + .4, .05, "none"); q("down", a + .1)
lo = P("M -40 -330 H 60 L 130 -290 M 20 -330 V -280", sw=26) + P("M -70 -300 Q -190 -240 -170 0", sw=24) + R(-110, -280, 240, 620, grad("fl_", (0, "#F0555A"), (1, "#B8303A")), 60, 12) + R(-74, -130, 168, 300, W_, 8, 7) + TX(10, -78, "ANLEITUNG", 27, RED) + "".join(R(-56, -56 + k * 30, (130, 110, 132, 90, 124, 100)[k], 11, "#B9C0CE", 4) for k in range(6)) + C(10, -226, 26, W_, 7)
brille = C(-30, -8, 27, "none", 8) + C(30, -8, 27, "none", 8) + P("M -4 -10 H 4", sw=8)
sc("lese", z, z2, praxis(tuer=False, plakat=False) + sitz("d32", 330, 1340, 1.35, moods=("smile",), L="down", Rr="point", nr="7", head_ex=brille) + G("lo", T(lo, 790, 860, 1.15)), 1.0, 1.07, "60% 45%"); nod("d32", z, z2, 7, .17)
tafel("spann", z2, b, "#D9E6FB", "#BED3F6", fig("d33", 330, 1340, 1.3, ("touched",), L="hold", Rr="point", head_ex=brille) + T(lo, 790, 1000, .95) + "".join(G(f"sr{k}", T(P("M 0 -40 L 12 -13 L 41 -11 L 18 7 L 26 36 L 0 19 L -26 36 L -18 7 L -41 -11 L -12 -13 Z", YEL, 7), 300 + k * 120, 470), 0) for k in range(5)), "BESTSELLER", 290, 120); [pop(f"#sr{k}", z2 + .25 + k * .09, 300 + k * 120, 470, "tick") for k in range(5)]; nod("d33", z2, b, 6, .2)
# 34 Winter / Sommer / Winter
a, z, z2, b = s("Draußen") - L, s("Sommer") - L, s("Wieder") - L, s("Du kriegst") - L
fw = lambda k, zt: G(f"ws{k}", jahreszeit(330, 230, 620, 480 + k, zt), 1 if k == 0 else 0)
jz = praxis(tuer=False, plakat=False) + fw(0, "winter") + fw(1, "sommer") + fw(2, "winter")
sc("jahr", a, b, jz + stuhl(400, 1340, 1.35, nr="7") + "".join(G(f"db{k}", fig(f"dj{k}", 400, 1443, 1.35, (m,), "", "", "down", "down", "sit", shadow=False, head_ex=x_), 1 if k == 0 else 0) for k, (m, x_) in enumerate((("smile", ""), ("flat", bart(30, 50, "#7A5236")), ("flat", bart(190, 62, "#9A8472"))))) + netz(860, 1000, .0001) + G("jt", "".join(G(f"jt{k}", label(780, 900, v, 92, YEL if k == 1 else W_, rot=4), 0) for k, v in enumerate(("WINTER", "SOMMER", "WINTER")))), 1.0, 1.05)
pop("#jt0", a + .3, 780, 900, None)
for k, t in ((1, z), (2, z2)): hide(f"#ws{k - 1}", t); show(f"#ws{k}", t); hide(f"#db{k - 1}", t); show(f"#db{k}", t); hide(f"#jt{k - 1}", t); pop(f"#jt{k}", t, 780, 900, None); q("boom", t); shake("jahr", t, 6, 3)
q("wind", a + .1); q("bird", z)
# 35/36 Post
a, z, b = s("Du kriegst") - L, s("An Stuhl 7") - L, s("Endlich") - L
brief = R(-150, -100, 300, 200, W_, 8, 10) + P("M -150 -96 L 0 20 L 150 -96", sw=9)
sc("post", a, z, praxis(tuer=False, plakat=False) + sitz("d35", 330, 1340, 1.25, moods=("happy",), L="down", Rr="hold", nr="7", head_ex=bart(190, 62, "#9A8472")) + R(500, 1000, 130, 90, YEL, 12, 9) + P("M 565 1090 V 1340", sw=18) + P("M 520 1040 h 90", sw=9) + G("pb", fig("po", 830, 1340, 1.3, ("smile",), "cap", "hm", "hold", "down", tl=T(brief, -10, -30, .6))), 1.0, 1.06); tw("#pb", {"x": 0}, a, .3, {"x": 400}); q("dingdong", a)
sc("adr", z, b, rays("#FFE9C7", "#FFDDA6") + G("br", T(R(-440, -290, 880, 580, "#000", 14, ex='opacity=".18" transform="translate(16,20)"') + R(-440, -290, 880, 580, "#FFFDF6", 14, 12) + R(270, -250, 130, 150, "#E5695E", 6, 8) + heart(335, -172, 1.1, W_) + P("M 210 -210 q 40 -20 80 0 t 80 0 M 210 -180 q 40 -20 80 0 t 80 0", sw=6, st="#5B6276") + TX(-60, -10, "AN:", 80, "#8D95AA") + TX(0, 110, "STUHL 7", 150) + TX(0, 200, "Wartezimmer, hinten links", 50, "#8D95AA"), 540, 760, 1.05, -4)), 1.0, 1.06); tw("#br", {"y": 0}, z, .2, {"y": 700}, "back.out(1.4)"); q("pop", z)
# 37/38 Endlich
a, z, b = s("Endlich") - L, s("Du rennst") - L, s("Der Arzt") - L
laut = R(-190, -120, 380, 240, "#3A4056", 20, 11) + "".join(P(f"M -140 {-70 + k * 35} H 140", sw=10, st="#8D95AA") for k in range(5))
sc("name", a, z, praxis(tuer=False, plakat=False) + T(laut, 540, 200, .9) + G("wv", P("M 300 160 q -40 50 0 100 M 780 160 q 40 50 0 100 M 250 130 q -60 80 0 160 M 830 130 q 60 80 0 160", sw=13, st=RED)) + sitz("d37", 540, 1340, 1.45, moods=("flat", "shock", "happy"), L="hold", Rr="hold", nr="7", head_ex=bart(260, 66, "#9A8472")) + G("b37", bubble(540, 440, "MAX, BITTE!", 120, -80), 0), 1.0, 1.1, "50% 55%"); loop("#wv", {"opacity": .2}, a, z, .12, "none"); q("dingdong", a); pop("#b37", s("Endlich") + .55, 540, 480); face_to("d37", "flat", "shock", a + .35); face_to("d37", "shock", "happy", a + .95)
o = R(-200, -200, 1480, 2400, grad("prx", (0, "#A8D8CC"), (1, "#D3EDE4"))) + G("bg38", "".join(stuhl(x, 1100, 1.0, ("#4F9BD9", "#5FB8A5", "#F0A04B")[k % 3], str(k + 6)) + (skelett(f"sq{k}", x, 1176, 1.0) if k == 3 else fig(f"sq{k}", x, 1176, 1.0, ("shock",), LEUTE[k][0], LEUTE[k][1], "down", "down", "sit", shadow=False)) for k, x in enumerate(range(100, 2300, 280)))) + R(-200, 1120, 1480, 900, grad("lin", (0, "#B4AE9E"), (1, "#D9D4C6")), 0, 9)
sc("renn", z, b, o + G("ln", "".join(P(f"M {x} {y} h {w_}", sw=13, st=W_) for x, y, w_ in ((40, 760, 200), (-20, 900, 260), (60, 1040, 170), (10, 1200, 230)))) + G("d38g", T(fig("d38", 0, 0, 1.35, ("happy",), "", "", "up", "point", "walk", head_ex=T(bart(300, 60, "#9A8472"), 0, 0, 1, 52)), 640, 1370, 1, 10)), 1.0, 1.04); tw("#bg38", {"x": -1100}, z, b - z, ease="none"); loop("#d38g", {"y": -50}, z, b, .09); loop("#ln", {"x": -60}, z, b, .07, "none"); [q("step", z + k * .12) for k in range(7)]
# 39/40 Arzt
a, z, b = s("Der Arzt") - L, s("Trinken") - L, s("Rezept") - L
lupe = C(0, 0, 120, "#DDF2FF", 20, ex='fill-opacity=".55"') + C(0, 0, 120, "none", 9, "#D9AE3F") + P("M 86 86 L 200 210", sw=44) + P("M 86 86 L 200 210", sw=24, st="#8E5A3A")
sc("guckt", a, z, R(-200, -200, 1480, 2400, grad("arz", (0, "#CFE3F7"), (1, "#EAF3FB"))) + R(80, 260, 200, 260, W_, 4, 8) + TX(180, 350, "E", 90) + TX(180, 420, "F P", 54) + TX(180, 470, "T O Z", 34) + fig("dc39", 540, 1990, 2.05, ("flat", "smile"), "doc", "doc", "hip", "down", shadow=False) + G("lu", T(C(0, 0, 60, W_, 9) + C(6, 4, 26, K) + lupe, 485, 900, 1.0)) + G("su", T(C(0, 0, 150, W_, 13) + R(-24, -196, 48, 44, "#5B6276", 6, 9) + "".join(G(f"sx{k}", TX(0, 54, v, 160, RED), 1 if k == 0 else 0) for k, v in enumerate((0, 1, 2))), 850, 420)), 1.0, 1.07); loop("#lu", {"x": 90}, a, z, .3)
for k in (1, 2): t = s("2 Sekunden") - .1 + (k - 1) * .4; hide(f"#sx{k - 1}", t); show(f"#sx{k}", t); q("tick", t)
glas = P("M -46 -90 H 46 L 34 60 H -34 Z", "#FFFFFF", 9) + P("M -41 -40 H 41 L 34 56 H -34 Z", "#8CD0F5", 0) + P("M -46 -90 H 46 L 34 60 H -34 Z", "none", 9)
tafel("durst", z, b, "#DDF3F6", "#BFE4EA", fig("dc40", 700, 1340, 1.35, ("happy",), "doc", "doc", "hold", "hip", tl=T(glas, -10, -56, 1.3)) + fig("d40", 260, 1340, 1.2, ("shock",), "", "", "down", "down", head_ex=bart(260, 62, "#9A8472")), "DIAGNOSE: DURST", 290, 80); nod("dc40", z, b, 6, .2); q("plopp", z + .1)
# 41-43 Rezept
a, z, z2, b = s("Rezept") - L, s("Setzen") - L, N5[1] - L, s("50 Jahre") - L
sc("rez", a, z, empfang("mf41", "smile", ("hold", "down")) + G("pfl", label(540, 250, "REZEPT HIER", 116, YEL), 0), 1.0, 1.05); pop("#pfl", a + .1, 540, 250); nod("mf41", a, z, 6, .2)
sc("setz", z, z2, empfang("mf42", "angry", ("hip", "point"), G("rg4", E(540, 800, 520, 520, rad("redg", (0, "#FF6B5E", .55), (1, "#FF6B5E", 0))))) + G("sz", TX(540, 290, "SETZEN!!", 205, "#FF5A4D", out=36), 0), 1.0, 1.08); pop("#sz", z + .06, 540, 290, "boom"); shake("setz", z + .06, 18, 8); nod("mf42", z, z2, 7, .1)
sc("emp2", z2, b, empfang("mf43", "happy") + G("b43", bubble(540, 250, "5 MINUTEN!", 128), 0), 1.0, 1.06); pop("#b43", z2 + .1, 540, 330); armrot("mf43", "R", 24, z2, b, .18); nod("mf43", z2, b, 7, .2); q("ding", z2 + .1)
# 44-46
a, z, z2, b = s("50 Jahre") - L, s("Dein Bart hat") - L, s("Der Bastard von") - L, s("Ein Kind") - L
sc("fuenfzig", a, z, R(-200, -200, 1480, 2400, "#15161B") + netz(-60, -60, 2.0) + netz(1140, -60, 2.0, True) + TX(540, 740, "50 JAHRE", 190, W_) + TX(540, 910, "SPÄTER", 170, YEL), 1.0, 1.07); q("sting", a + .05)
nrs = R(-110, -84, 220, 168, "#2F7DF6", 14, 11) + R(-94, -68, 188, 136, "none", 8, 6, W_) + TX(0, 52, "7", 150, W_)
sc("hausnr", z, z2, praxis(tuer=False) + netz(1140, -60, 1.6, True) + stuhl(540, 1340, 1.5, nr="7") + fig("d45", 540, 1454, 1.5, ("flat",), "opa", "", "down", "down", "sit", shadow=False, head_ex=OPAB(620, 96)) + G("hn", T(nrs, 540, 1150, .95, -4), 0) + G("kl45", T(C(0, 0, 26, YEL, 7) + C(0, 0, 9, K), 700, 1060), 0), 1.0, 1.08, "50% 58%"); pop("#hn", s("eine Hausn") - .05, 540, 1150, "boom"); show("#kl45", s("eine Hausn") + .2); nod("d45", z, z2, 4, .35)
liege = P("M -360 120 L -200 -20 L -330 -260", sw=30) + P("M -200 -20 H 380 V 120", sw=30) + P("M -330 -260 L -200 -20 H 380", sw=46) + P("M -330 -260 L -200 -20 H 380", sw=26, st="#FF9F43")
lieg = T(P("M 0 0 L 100 130 L 460 130", sw=26) + P("M 270 130 L 370 40 L 470 130 h 40", sw=24) + P("M 24 30 L -60 120 L 10 170 M 40 50 L 170 20 L 200 -70", sw=20) + C(200, -78, 19, K) + T(P("M -40 -70 H 40 L 0 0 Z", "#FF8AD8", 8) + P("M 0 0 V 50 M -28 52 H 28 M 14 -70 L 34 -116", sw=8) + C(34, -72, 16, "#7FD494", 5), 214, -120) + T(face("cool") + HAIR["doc"], -46, -74), 330, 860, 1.0)
palme = P("M 0 0 Q -30 -300 40 -560", sw=50) + P("M 0 0 Q -30 -300 40 -560", sw=30, st="#A66E47") + "".join(P(f"M 40 -560 Q {40 + dx * .5} {-560 + dy - 60} {40 + dx} {-560 + dy} Q {40 + dx * .5} {-560 + dy + 10} 40 -560 Z", "#4FAF63", 8) for dx, dy in ((-260, 60), (260, 60), (-200, -90), (210, -90), (-90, 180), (120, 190)))
sc("urlaub", z2, b, R(-200, -200, 1480, 1200, grad("str", (0, "#5BB8F5"), (1, "#C9ECFB"))) + C(190, 260, 84, "#FFD65C", 9) + R(-200, 900, 1480, 200, grad("mee", (0, "#2F9BD9"), (1, "#7FD0EE")), 0, 8) + G("we", P("M -100 960 q 60 -30 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0 t 120 0", sw=9, st=W_)) + R(-200, 1080, 1480, 1200, grad("snd", (0, "#FBE3AE"), (1, "#E9C67E")), 0, 9) + T(palme, 930, 1170, 1.05) + T(liege, 500, 1230, 1.1) + T(lieg, -62, 140, 1.05) + G("l46", label(540, 330, "DR. LAHM: WEG", 88, YEL), 0), 1.0, 1.05); pop("#l46", s("macht Urlaub") - .05, 540, 330); loop("#we", {"x": 60}, z2, b, .5); q("wave", z2)
# 47-49 Kind
a, z, z2 = s("Ein Kind") - L, s("Es fragt") - L, N5[2] - L - .25
raum = lambda p, m, km: praxis(tuer=False) + netz(1140, -60, 1.6, True) + stuhl(330, 1340, 1.35, nr="7") + fig(p + "o", 330, 1443, 1.35, m, "opa", "", "down", "down", "sit", shadow=False, head_ex=OPAB(620, 90)) + stuhl(770, 1340, 1.35, "#F0A04B", "8") + G(p + "kg", fig(p + "k", 770, 1290, .85, km, "kid", "kid", "down", "hold", "sit", shadow=False))
sc("kind", a, z, raum("a", ("flat",), ("happy",)), 1.0, 1.06, "60% 55%"); tw("#akg", {"y": 0}, a + .15, .3, {"y": -900}, "bounce.out"); q("boing2", a + .2); nod("ak", a + .5, z, 9, .15); nod("ao", a, z, 3, .4)
sc("frage", z, z2, raum("b", ("flat",), ("smile",)) + G("b48", bubble(560, 330, "DAUERT DAS LANGE?", 80, 170), 0), 1.0, 1.08, "62% 50%"); pop("#b48", s("Dauert") - .05, 700, 420); nod("bk", z, z2, 7, .2); nod("bo", z, z2, 3, .4)
sc("ende", z2, TOTAL, praxis(tuer=False, plakat=False) + netz(-60, -60, 1.8) + netz(1140, -60, 1.8, True) + fig("oe", 540, 1990, 2.05, ("flat", "smug", "happy"), "opa", "", "down", "hold", shadow=False, head_ex=OPAB(620, 92)) + titel("oe", (("NUR 5", 290, 170, W_), ("MINUTEN!!", 450, 160, YEL)), (N5[2] + .05, N5[2] + .4), "ende"), 1.0, 1.09, "50% 45%"); face_to("oe", "flat", "smug", N5[2] - .02); face_to("oe", "smug", "happy", VO + .25); nod("oe", VO + .25, TOTAL, 8, .13); q("cricket", z2); q("laugh", VO + .25)

# ---------- Ausgabe ----------
cen = lambda t: html.escape(re.sub(r"\bW(?=ichser)", "W", t).replace("Bastard", "B*stard").replace("Wichser", "W*chser"))
sub = []
for k, w in enumerate(WA):
    n = WA[k + 1]["s"] if k + 1 < len(WA) else TOTAL; en = n if n - w["e"] < .4 else w["e"] + .25
    sub.append(f'<div id="u{k}" class="clip sub" data-start="{w["s"]:.3f}" data-duration="{en - w["s"]:.3f}" data-track-index="9">{cen(w["t"])}</div>')
sch = "".join(f'<div id="sc-{i}" class="clip scene" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="1"><div class="cam" id="c-{i}"><div class="cam" id="h-{i}"><svg viewBox="-60 -60 1200 2040" width="1200" height="2040"><g transform="translate(0,{SH})">{o}</g></svg></div></div></div>' for SH in (100,) for i, a, b, o in SC)
doc = f'''<!doctype html><html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>Wartezimmer</title><script src="assets/gsap.min.js"></script><style>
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
