"""Regie: 34 Einstellungen, jede Bewegung ist eine Funktion der Zeit. Aufruf:
blender -b -P film.py -- bilder ORDNER 0,48,96        (Standbilder)   |   -- film ORDNER VON BIS"""
import sys, os, time, json; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from bau import *; import figuren
ARG = sys.argv[sys.argv.index('--') + 1:]; P = json.load(open(D + '/bau/zeitplan.json')); FPS = P['fps']; E = P['ereignis']; Z = {z['id']: z for z in P['zeilen']}; ENDE = P['ende']
S = neu(); GLOB['col'] = S.collection; from figuren import *; from kulissen import *
import kulissen; welt(); _s = kulissen.schrift; kulissen.schrift = _s
cf = samml('Figuren'); O, M, L = Otto(), Silbon(), Lehrerin(); NOT = [note('n', mat('notengelb', '#ffd84a', 'glueh', 1.15)) for _ in range(12)]; RAUCH = [kugel('rauch', .3, mat('rauch', '#efeaf5', schatten=False), linie=.02, n=18) for _ in range(12)]
SETS = dict(zimmer=wohnzimmer(), dorf=dorf(), mond=mond(), schule=schule(), himmel=wolken()); GLOB['col'] = S.collection
su = bpy.data.lights.new('s', 'SUN'); su.angle = .0; su.shadow_cascade_count = 2; su.shadow_cascade_max_distance = 60; SO = obj('s', su, linie=0); cam = bpy.data.cameras.new('c'); CO = obj('c', cam, linie=0); S.camera = CO; cam.sensor_fit = 'VERTICAL'; cam.clip_end = 400; cam.clip_start = .05
sin, cos, pi = math.sin, math.cos, math.pi
def k(t, a, b): u = min(1, max(0, (t - a) / max(1e-6, b - a))); return u * u * (3 - 2 * u)
def raus(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return 1 - (1 - u) ** 3
def rein(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u ** 3
def mix(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b)) if isinstance(a, (tuple, list)) else a + (b - a) * u
def feder(t, a, d=.35, w=26): u = t - a; return 0 if u < 0 else math.exp(-u / d * 2.2) * cos(u * w)
def lippe(wer, t):
    for z in P['zeilen']:
        if z['wer'] == wer and z['a'] <= t <= z['e'] + .05: f = (t - z['a']) * FPS; i = int(f); l = z['lippen']; return l[min(i, len(l) - 1)] * (1 - f + i) + l[min(i + 1, len(l) - 1)] * (f - i)
    return 0
def rede(wer, t): return any(z['wer'] == wer and z['a'] - .05 <= t <= z['e'] + .1 for z in P['zeilen'])
def blinz(t, s=0): u = (t + s) % 2.9; return max(0, 1 - abs(u - .1) / .09)
def W(z, i): return Z[z]['worte'][i][1]
def a_(z): return Z[z]['a']
def e_(z): return Z[z]['e']
def weg(o):
    o.location = (0, -50, -50)
def noten(t, t0, t1, start, richt, gr, takt=.16, tempo=1.6, leb=1.3, wob=.12):
    for i, n in enumerate(NOT):
        j = int((t - t0) / takt) - i
        if j < 0 or t0 + j * takt > t1: weg(n); continue
        al = t - t0 - j * takt
        if al > leb or al < 0: weg(n); continue
        g = gr * min(1, al * 6) * (1 if al < leb - .25 else max(.01, (leb - al) * 4)); n.scale = (g,) * 3; w = al * 5 + j * 2.1; n.location = V(start) + V(richt) * al * tempo + V((sin(w) * wob * (1 + al), 0, cos(w * .8) * wob)) ; n.rotation_euler = (0, sin(w) * .35, 0)
def rauch(t, t0, ort, gr=1.):
    for i, r in enumerate(RAUCH):
        al = t - t0
        if al < 0 or al > 1.2: weg(r); continue
        w = i * 2.4; q = raus(al, 0, .8); r.location = V(ort) + V((cos(w) * q * .9 * gr, sin(w) * q * .5 * gr, .1 + q * (.15 + .4 * (i % 3)) * gr)); s = gr * (.35 + .9 * q) * max(.01, 1 - k(al, .5, 1.2)); r.scale = (s,) * 3
# ---------------------------------------------------------------- Grundhaltungen
R0 = (.62, -.02, .565)
def otto(t, lau=-.1, **q):
    l = lippe('otto', t); b = blinz(t); d = dict(sitz=1, ort=(0, -.02), kopf=(0, 1.2 * sin(t * 1.3), 1.5 * sin(t * .9)), auf=.20 - 1.05 * b, braue=(4, -2), mund=(l, .068 + .012 * l, lau, .7 if l < .1 else 0), atmen=sin(t * 2.1), ranzen='sofa'); wb = q.pop('weit', None); d.update(q)
    if wb is not None: d['auf'] = mix(wb, -1, b)
    O.pose(**d)
def silb(t, **q):
    l = lippe('silbon', t); d = dict(ort=(0, 1.50), auf=.72, mund=(.12 + .88 * l, .125 + .01 * l, .9, 0), braue=14, atmen=sin(t * 1.7), kopf=(4 * sin(t * 1.1), 3 * sin(t * .8), 4 * sin(t * .7)), hr=(-.62, -1.05, 1.16), hl=(.62, -1.05, 1.16), fr=(.55, .8, None), fl=(.55, .8, None), dr=(-.05, -.6, -.8), dl=(.05, -.6, -.8)); d.update(q); M.pose(**d)
def mein(x, y, z, o=(0, 1.50)): return (x - o[0], y - o[1], z)
def ranzen(ort, dreh=0, auf=0., gr=1., glut=0., kipp=0.):
    O.ranzen.location = ort; O.ranzen.rotation_euler = (kipp * RAD, 0, dreh * RAD); O.ranzen.scale = (gr,) * 3; O.klappe.rotation_euler = (-172 * auf * RAD, 0, 0)
    for g in O.glut: g.hide_render = glut < .05; g.scale = (1, 1, max(.08, glut))
def in_hand(o, i, vor=(0, 0, 0), rot=(0, 0, 0)):
    h = O.hand_welt(i); o.location = h @ V(vor); o.rotation_euler = [r * RAD for r in rot]
# ---------------------------------------------------------------- Einstellungen: (Beginn, Name, Kulisse, Funktion -> Kamera)
def e0(t):                                                        # HOOK: er ist schon da
    otto(t, blick=(.0, -.1), hl=(.2, -.36, .70)); silb(t, mund=(.1 + .9 * lippe('silbon', t), .12, .9, 0), pfeif=1 if t < .36 else 0, kopf=(8 - 6 * k(t, .3, 1), 0, 4 * sin(t * 2)), auf=.9); noten(t, -.25, .30, (.06, .20, 1.93), (.75, -.45, .25), .55, .16, .8, 1.1); u = k(t, 0, 2)
    return (0, -3.05 + .25 * u, 1.55), (0, 0, 1.55 + .02 * u), 43, 0
def e1(t): otto(t, kopf=(0, 3 * k(t, 2.0, 2.3), 0), blick=(0, -.1)); silb(t, kopf=(10, 0, -12), mund=(.15, .12, .2, 0)); return (.16, -1.95, 1.34), (.0, 0, 1.40), 43, 0
def e2(t):
    h = E['hinter']; u = raus(t, h - .06, h + .10); otto(t, blick=(-.25 * u, .1), capz=.03 * feder(t, h, .3)); silb(t, ort=(0, 1.50 - .28 * u), lehne=52 + 13 * u, kopf=(-4 + 10 * u, -14 * u, 16 * u), mund=(.15 + .85 * lippe('silbon', t) * (1 + .25 * u), .125 + .022 * u, .9, 0), auf=.75 + .25 * u, hr=mix((-.62, -1.05, 1.16), (-.50, -1.25, 1.30), u), hl=mix((.62, -1.05, 1.16), (.50, -1.25, 1.30), u))
    return (-.15, -2.60 + .30 * u, 1.50), (0, 0, 1.55), 43, .03 * abs(feder(t, h, .45))
def e3(t):
    c = E['chips']; u = k(t, c - .55, c); v = k(t, c + .05, c + .45); hh = mix((.24, -.36, .68), (.44, -.34, 1.02), k(t, W('o2', 1), W('o2', 1) + .3)); hh = mix(hh, (.16, -.42, .86), v); otto(t, kopf=(0, 0, 0), blick=(0, -.05), hl=hh, fl=(.15 + .35 * v, .6, None), dl=(.2, -.3, 1) if t < c else (0, -.5, .8)); silb(t, kopf=(2, 10 * u, -14 * u), auf=.95, braue=-10 * k(t, W('o2', 0), W('o2', 0) + .4), brh=k(t, W('o2', 0), W('o2', 0) + .4), mund=(.25 * (1 - u), .07, -.5, 0), hl=mix((.62, -1.05, 1.16), (.47, -1.80, 1.30), u) if t < c + .25 else mix((.47, -1.80, 1.30), (.62, -1.05, 1.16), k(t, c + .25, c + .7)), blick=(.5 * u, -.5 * u)); q = mix((.47, -.42, .96), (.16, -.46, .86), v) if t > c else mix((.66, .45, 1.06), (.47, -.42, .96), u); O.chips.location = V(q) + V((0, 0, .0)); O.chips.rotation_euler = (0, .15 * sin(t * 5) * (1 - v), 0); O.chips.scale = (1.15,) * 3
    return (.05, -2.75, 1.46), (.05, 0, 1.49), 43, 0
def strasse(t, ottoda=True):
    if ottoda: O.pose(ort=(-.16, 5.35), dreh=6, hr=(-.37, -.12, 1.24), fr=(.5, .3, 0.), dr=(.6, .1, .5), auf=.24 - blinz(t), kopf=(0, 7, 0), mund=(0, .068, -.1, .7), ranzen='x', gurt=False)
def e4(t): M.pose(ort=(0, 9.2), lehne=9, hals=14, huefte=1.35, auf=.85, kopf=(6, 5 * sin(t), 0), mund=(.25, .13, 1., 0), hr=(-.55, -.45, 1.0), fr=(.5, 1, None), hl=(.42, -.05, 2.05), fl=(.9, .2, None), dl=(0, .4, 1)); u = k(t, 7.7, 9.6); return (-.9 + .5 * u, 5.5, .55), (0, 9.2, 1.92), 47, 0
def e5(t): strasse(t); M.pose(ort=(2.3, 57), z=6.5, lehne=6, hals=10, gross=2.3, mund=(1, .14, .8, 0), auf=1, hr=(-.9, -.3, 2.2), hl=(.9, -.3, 2.2)); noten(t, E['laut'] - .75, E['laut'] + .9, (2.1, 46, 9.5), (-.045, -1, -.145), 5.2, .15, 32, 1.35, 1.0); return (.1, 3.1, 1.20), (.25, 9, 1.95), 46, 0
def e6(t):
    a = E['leise']; strasse(t); u = raus(t, a + .55, a + 1.5); b = W('n1', 19); v = raus(t, b - .05, b + .12); M.pose(ort=(-.05, 6.9 - .35 * v), z=-1.7 * (1 - u), lehne=40 + 12 * v, hals=10, huefte=1.05, auf=.8 + .2 * v, mund=(.12 + .9 * v, .125 + .02 * v, 1, 0), kopf=(4, 0, -5), hr=(-.62, -1.25, 1.2), hl=(.62, -1.25, 1.2), fr=(.5, .9, None), fl=(.5, .9, None), dr=(0, -.7, -.6), dl=(0, -.7, -.6), pfeif=1 if v < .05 else 0); noten(t, a - .05, a + .8, (.35, 5.9, 1.5), (-.25, -.6, .05), .42, .28, .7, 1.5); w = k(t, a, b + .2); return (.1 - .15 * w, 3.1 + .30 * w, 1.20 + .15 * w), (mix(.25, -.12, w), 9, mix(1.95, 1.9, w)), 46 - 2 * w, .025 * abs(feder(t, b, .4))
def e7(t): w = .03 * sin(t * 22) * (t < W('o3', 4)); otto(t, hr=(-.375 + w, -.10, 1.30), fr=(.95, .2, 0.), dr=(1, .1, .1), kopf=(0, 9 - 9 * k(t, W('o3', 4), W('o3', 4) + .25), 0), auf=((-.45 if t < W('o3', 4) else .2) - blinz(t) * .5, .22 - blinz(t)), blick=(0, .25 * k(t, W('o3', 4), W('o3', 4) + .2)), braue=(-6, 10)); silb(t, kopf=(0, 12, 0), auf=.9, braue=-12, brh=1, mund=(.3, .06, -.4, 0)); O.chips.location = (-.34, -.28, .57); O.chips.scale = (1,) * 3; return (.12, -2.05, 1.34), (-.02, 0, 1.39), 42, 0
def e8(t):
    p = Z['s4']['e']; otto(t, blick=(0, .2)); f = t > p; u = k(t, a_('s4'), a_('s4') + .3); silb(t, kopf=(-8 * u + 12 * k(t, p, p + .1), 0, -6), pfeif=1 if f else 0, mund=(.15 + .85 * lippe('silbon', t), .125, 1.1, 0), brh=.8 * u, braue=2, atmen=1 + 2.5 * k(t, p - .3, p), auf=.55, hr=(-.5, -.9, 1.5), hl=(.35, -.75, 1.75), fl=(.9, .2, .0), dl=(-.1, -.2, 1)); noten(t, p, p + .6, (.10, .16, 1.96), (.55, -.9, .25), .8, .08, 1.5, .8); return (.1, -1.5, 1.86), (0, .4, 2.08), 42, .012 * f
def flug(t, t0, d, y1, z1=0., x1=0., y0=1.5, gr=1.): q = min(1, max(0, (t - t0) / d)); u = raus(t, t0, t0 + d) if y1 < 20 else 1 - (1 - q) ** 1.5; yy = mix(y0, y1, u) if y1 < 20 else y0 * (y1 / y0) ** u; u = u if y1 < 20 else (yy - y0) / (y1 - y0); return dict(ort=(x1 * u, yy), z=mix(0, z1, u) + 1.3 * sin(pi * u) * (y1 > 4), kipp=-26 * sin(pi * min(1, u * 1.1)), lehne=mix(52, 10, u), hr=mix((-.6, -1.0, 1.3), (-.55, -.95, 1.7), u), hl=mix((.6, -1.0, 1.3), (.55, -.95, 1.7), u), dr=(0, -1, .2), dl=(0, -1, .2), fr=(0., 1, None), fl=(0., 1, None), auf=1, braue=-16, brh=1, gross=mix(1, gr, u), kopf=(0, 10 * sin(t * 30) * (1 - u), 0))
def achse(u=0): return (0, -3.25, 1.78), (0, 1, 1.72), 42, 0
def e9(t):
    a = E['weg1']; otto(t, blick=(.3 * k(t, a + .1, a + .3), .1), capz=.05 * max(0, feder(t, a, .5, 18)), auf=.45, hl=(.2, -.36, .7)); q = flug(t, a, 1.5, 57, 6.5, -2.2, gr=1.8); silb(t, **{**q, 'mund': (1, .13, -.6, 0)}); noten(t, a - .4, a + .10, (.35, .3, 2.0), (1, -.5, .35), .8, .10, 1.8, .7); p, z, f, _ = achse(); O.chips.location = (-.34, -.28, .57); O.chips.scale = (1,) * 3; return p, z, f, .035 * abs(feder(t, a, .6))
def e10(t):
    o = a_('o4'); u = k(t, o - .25, o + .05) * (1 - k(t, W('o4', 1) - .12, W('o4', 1) + .06)); otto(t, kopf=(0, 0, 62 * u), lehne=-4 * u, brh=.9, auf=.45 - blinz(t, .7), braue=(-4, 4), lau=.3 + .6 * k(t, W('o4', 1), W('o4', 1) + .3), blick=(.3 * u, 0)); M.pose(ort=(-2.2, 57), z=6.5, lehne=8, gross=1.8, hr=(-.5, -.3, 2.3 + .3 * sin(t * 20)), hl=(.5, -.3, 2.3 - .3 * sin(t * 20))); O.chips.location = (-.34, -.28, .57); return (-.1, -2.3, 1.42), (.02, 0, 1.46), 42, 0
def e11(t): a = E['her1'] + .28; u = raus(t, a - .25, a); otto(t, kopf=(0, -4, 6), blick=(.2, .35), capz=.04 * max(0, feder(t, a, .3))); silb(t, ort=(0, mix(9, 1.45, u)), lehne=mix(10, 54, u), kopf=(2, 10, -4 + 3 * sin(t * 25)), braue=24, mund=(.15 + .95 * lippe('silbon', t), .135, -.7, 0), auf=.9, blick=(0, -.4), hr=(-.58, -1.0, 1.16), hl=(.42, -1.28 + .05 * sin(t * 18), 1.62), fl=(.95, .1, .0), dl=(-.35, -.7, -.3), atmen=2 * sin(t * 9)); O.chips.location = (-.34, -.28, .57); return (.12, -2.6, 1.50), (.03, 0, 1.54), 43, .03 * abs(feder(t, a, .4))
def e12(t):
    m = E['mikro']; u = raus(t, m - .1, m + .25); g = e_('o5') + .05; otto(t, hl=mix((.24, -.36, .68), (.40, -.10, 1.42), u), fl=(.95, .1, None), dl=(.1, .1, 1), hr=(-.22, -.38, .74), fr=(.85, .2, None), dr=(0, -.6, .6), kopf=(0, -3, 0), lau=.2, blick=(0, 0)); in_hand(O.mik, 1, (0, 0, -.05)); O.mik.location = V(O.mik.location) + V((0, 0, -.06)); O.mik.rotation_euler = (.15, -.1, 0); in_hand(O.fern, 0, (0, 0, -.05), (-30, 0, 0)); v = k(t, m + .2, m + .7); silb(t, ort=(.08 * v, 1.42), lehne=52 + 4 * v, kopf=(10 * v, -12 * v, 10 * v), auf=.7, braue=14 - 24 * v, blick=(.25 * v, -.7 * v), pfeif=1 if t > g else 0, mund=(.12 + .88 * lippe('silbon', t), .09, 0, 0)); noten(t, g, g + .4, (.12, .1, 1.85), (.5, -.6, .2), .9, .1, 1.3, .8); O.chips.location = (-.34, -.28, .57)
    return (.1, -2.55, 1.50), (.06, 0, 1.53), 43, 0
def fb(t, d, lau=0., **q): u = max(0, 1 - abs(t - d) / .12); otto(t, hr=(-.17, -.40 - .05 * u, .96), fr=(.75, .2, None), dr=(.1, -.75, .5), lau=lau, **q); in_hand(O.fern, 0, (0, -.03, -.06), (-58, 0, 6)); weg(O.mik); O.chips.location = (-.34, -.28, .57)
def e13(t): d = W('o6', 1); fb(t, d, blick=(0, -.05)); silb(t, kopf=(3, 0, 10), auf=.85, braue=-4, pfeif=1, hr=(-.6, -1.0, 1.16)); noten(t, a_('o6') - .5, a_('o6') + 1.2, (.16, .1, 1.95), (.8, -.35, .25), .7, .15, 1.2, .9); return (-.10, -2.0, 1.34), (0, 0, 1.40), 42, 0
def e14(t): a = E['weg_o6']; fb(t, W('o7', 0)); u = raus(t, a, a + .4); v = raus(t, E['weg_o7'], E['weg_o7'] + .9); q = flug(t, a, .4, 7.2) if t < E['weg_o7'] else flug(t, E['weg_o7'], .9, 57, 6.5, 2.2, y0=7.2, gr=1.9); q['kipp'] += 8 * feder(t, a + .35, .4, 20); silb(t, **{**q, 'lehne': 10, 'mund': (.3 + .7 * lippe('silbon', t), .12, -.6, 0)}); p, z, f, _ = achse(); return (.0, -3.0, 1.80), (0, 1.0, 1.60), 42, .02 * abs(feder(t, a, .3)) + .03 * abs(feder(t, E['weg_o7'], .4))
def e15(t): M.pose(ort=(2.2, 57), z=6.5, lehne=16, hals=20, huefte=1.2, braue=24, auf=1, mund=(.1 + lippe('silbon', t), .14, -.8, 0), hr=(-.72, -.50, 2.02 + .16 * sin(t * 24)), fr=(1, .1, None), dr=(.1, -.2, 1), hl=(.75, -.3, 1.1), fl=(1, .1, None), kopf=(0, 6 * sin(t * 12), 0)); return (-1, 49.5, 9.3), (2.1, 57, 8.45), 29, .004
def e16(t): d = W('o8', 1); fb(t, d, lau=.5, kopf=(0, -5, 0)); weg(M.w); return (.12, -1.75, 1.26), (0, 0, 1.31), 41, 0
def e17(t):
    a = E['her_o8']; u = min(1, max(0, (t - a) / .26)); v = raus(t, a + .26, a + .42); fb(t, 0, blick=(0, .1), capz=.05 * max(0, feder(t, a + .26, .35))); silb(t, ort=(2.2 * (1 - u), 57 * (1.38 / 57) ** u), z=6.5 * ((57 * (1.38 / 57) ** u - 1.38) / 55.6), gross=mix(1.9, 1, u), lehne=mix(10, 56, u), auf=1, mund=(.3 + .8 * lippe('silbon', t), .14, 1, 0), hr=mix((-.6, -1.1, 1.9), (-.42, -1.45, 1.55), v), hl=mix((.6, -1.1, 1.9), (.42, -1.45, 1.55), v), fr=(.2, 1, None), fl=(.2, 1, None), dr=(.3, -1, -.2), dl=(-.3, -1, -.2), kopf=(4, 0, 0)); p, z, f, _ = achse(); return (0, -2.85, 1.55), (0, 0, 1.56), 43, .05 * abs(feder(t, a + .26, .4))
def e18(t):
    d = W('o9', 3); fb(t, d, lau=.5, blick=(-.35 + .35 * k(t, a_('o9'), a_('o9') + .6), .1), braue=(-4, 9)); j = .01 * sin(t * 40); silb(t, ort=(0, 1.36), lehne=56, auf=1 if t > d else .8, braue=14 - 30 * k(t, W('o9', 1), W('o9', 1) + .4), brh=k(t, W('o9', 1), W('o9', 1) + .4), mund=(.2, .11 - .04 * k(t, d, d + .2), 1 - 1.6 * k(t, W('o9', 1), W('o9', 1) + .4), 0), hr=(-.40 + j, -1.42, 1.55), hl=(.40 - j, -1.42, 1.55), fr=(.2, 1, None), fl=(.2, 1, None), dr=(.3, -1, -.2), dl=(-.3, -1, -.2), blick=(0, -.6), kopf=(8, 0, 0)); u = k(t, a_('o9'), e_('o9')); return (0, -2.45 + .30 * u, 1.44), (0, 0, 1.50), 42, 0
def e19(t):
    a = E['weg_o9']; u = min(1, max(0, (t - a) / 1.35)); w = (math.exp(3.4 * u) - 1) / (math.exp(3.4) - 1); zi = V((9, 109.5, 47)); q = V((.3, 5.5, 1)).lerp(zi, w) + V((0, 0, 3 * sin(pi * u) + 7 * sin(pi * w))); M.pose(ort=(q.x, q.y), z=q.z, lehne=5, kipp=-30 + 200 * u * u, roll=420 * u, gross=mix(1, 3.2, w), auf=1, braue=-18, brh=1, mund=(1, .13, -.8, 0), hr=(-.9, -.2, 2.3), hl=(.9, -.2, 2.3), fr=(0, 1, None), fl=(0, 1, None), beine=((-.45, -.2, .15), (.5, .1, .3)))
    noten(t, a - .1, a + .5, (.3, 6.5, 2.4), (.07, .9, .42), 2.2, .07, 30, .9, .4); v = k(t, a - .1, a + .7); return (0, 2.6, 1.1), mix((.6, 14, 4.2), (9, 118, 45), v), 46 - 14 * k(t, a + .5, a + 1.5), .03 * abs(feder(t, a, .5))
def e20(t):
    v = k(t, a_('o10') - .2, a_('o10') + .25); otto(t, lehne=9 * v, kopf=(-6 * v, 0, 0), auf=.15 - .6 * k(t, W('o10', 2), W('o10', 2) + .3), lau=.9, beine=((-.10, -.74, .46), (.13, -.78, .58)), hl=(.20, -.34, .86), hr=(-.14, -.34, .84 + .0 * t), fr=(.4, .5, None), braue=(-3, 3)); quader_hocker(True); O.chips.location = (.16, -.44, .74); O.chips.scale = (1,) * 3; weg(M.w); return (.05, -3.0, 1.30), (.02, 0, 1.34), 40, 0
HOCK = []
def quader_hocker(an):
    if not HOCK: GLOB['col'] = SETS['zimmer']; HOCK.append(quader('hocker', (.62, .42, .40), mat('sofa', ''), None, (0, -.86, .22), rund=.07)); GLOB['col'] = S.collection
    HOCK[0].location = (0, -.86, .22) if an else (0, -50, -50)
def mo(t, **q): d = dict(ort=(MX, 0), lehne=10, hals=14, huefte=1.15, auf=.95, braue=-20, brh=1, mund=(.1 + .6 * lippe('silbon', t), .055, -.4, 0), hr=(-.42, -.1, .95), hl=(.42, -.1, .95), kopf=(0, 0, 0)); d.update(q); M.pose(**d)
def e21(t): a = a_('s11'); mo(t, kopf=(0, 6 * sin(t * 2), 34 * sin((t - a) * 2.2))); return (MX - .4, -8.6, 1.3), (MX - .4, 0, 2.9), 45, 0
def e22(t):
    w = W('n2', 3); u = k(t, w + .5, w + 1.0); g = k(t, W('n2', 7), W('n2', 7) + .55); f = W('n2', 1) < t < w + .55
    mo(t, pfeif=1 if f else 0, hr=(-.42, -.1, .95), hl=mix((.42, -.1, .95), (.16, -.62, 1.98), u * (1 - g)), fl=(.9, .2, 0.), dl=(-.2, -.1, 1), auf=.95 - .35 * g, braue=-20 + 42 * g, brh=1 - g, mund=(.05 + .30 * g, mix(.05, .15, g), mix(-.3, 1.5, g), 0), blick=(.4 * u * (1 - g), .5 * u * (1 - g)), kopf=(-4 + 8 * g, 8 * u * (1 - g), 0)); v = k(t, a_('n2'), e_('n2')); return (MX + .1, -3.0 + .9 * v, 2.0), (MX, 0, 2.22), 40, 0
def e23(t):
    a = a_('o11'); b = W('o11', 3); u = k(t, a - .2, a + .2); otto(t, lehne=9 - 9 * k(t, b - .3, b), weit=mix(.2, .98, k(t, W('o11', 2), b + .15)), brh=k(t, W('o11', 2), b + .2), braue=(-8 * k(t, b - .2, b + .2), 8 * k(t, b - .2, b + .2)), hr=mix((-.14, -.34, .84), (-.10, -.44, 1.05), u), fr=(.7, .2, None), dr=(.3, -.2, 1), blick=(.0, .05), lau=-.3, mund=(max(.12, lippe('otto', t)) * u, .05, -.3, 0)); in_hand(O.chip, 0, (0, -.01, -.15), (20, 20, 10)); weg(M.w); O.chips.location = (.34, -.30, .57); O.chips.scale = (1,) * 3; v = k(t, a, e_('o11') + .2); return (0, -2.2 + .55 * v, 1.32), (0, 0, 1.36), 41, .004 * v
def e24(t):
    a = E['ganznah']; u = raus(t, a - .05, a + .10); otto(t, kopf=(0, 17 * u, -6), auf=1, brh=1, ort=(-.34 * u, -.05), capz=.07 * abs(feder(t, a, .5)), mund=(.15, .045, -1, 0), hl=(.2, -.34, .7)); silb(t, ort=(.20, mix(3, .78, u)), lehne=60, huefte=1.02, hals=18, kopf=(2, -6, 3 * sin(t * 30)), auf=1, mund=(.35 + .9 * lippe('silbon', t), .155, 1.1, 0), hr=(-.75, -1.05, .95), hl=(.75, -1.05, .95), braue=20); return (0, -2.05, 1.42), (.03, 0, 1.44), 51, .06 * abs(feder(t, a, .7)) + .01
def sackhaltung(t, z, **q):
    d = dict(ort=(.36, 1.34), lehne=50, sack=False, hr=(-.78, -1.30, z), hl=(-.12, -1.32, z), fr=(.95, .2, None), fl=(.95, .2, None), dr=(.25, -.3, -1), dl=(-.25, -.3, -1)); d.update(q); silb(t, **d); SACK.location = (-.09, .02, z - .04); SACK.rotation_euler = (0, .05 * sin(t * 9), 0)
def e25(t):
    l = W('s13', 1); u = raus(t, l - .2, l + .25); otto(t, kopf=(0, -4, 0), blick=(-.1, .6 * u), auf=.25 - blinz(t, 1)); sackhaltung(t, 2.62 - .66 * u, kopf=(-10 + 6 * sin(t * 26) * (t < l), 0, -8), auf=.55, mund=(.3 + .8 * lippe('silbon', t), .15, 1.3, 0), braue=18); return (.10, -3.05, 1.50), (.12, 0, 1.58), 44, .006
def e26(t):
    n = W('o12', 3); u = k(t, n - .25, n + .2); otto(t, lau=-.2, blick=(0, 0), auf=.12 - .9 * blinz(t, .3), braue=(10, 2), hl=mix((.24, -.36, .68), (.27, -.50, .80), u), hr=mix((-.24, -.36, .68), (-.27, -.50, .80), u), fr=(.5, .3, None), fl=(.5, .3, None), dr=(.3, -.2, -1), dl=(-.3, -.2, -1)); sackhaltung(t, 1.96 + .25 * u, kopf=(6, 0, 6 * u), auf=.75 + .2 * u, braue=10 - 26 * u, blick=(-.3, -.7), mund=(.3, .12, .9 - 1.5 * u, 0)); ranzen(mix(R0, (0, -.48, .46), u), 0, raus(t, n + .15, n + .45), 1); return (.06, -2.65, 1.40), (.06, 0, 1.46), 44, 0
def e27(t):
    d = E['stumm']; r = E['rein']; u = k(t, r - .12, r + .58) ** 1.3; otto(t, lau=-.1 + .8 * k(t, d, d + .3), kopf=(6, 0, 0), blick=(0, -.2), hl=(.27, -.50, .80), fl=(.5, .3, None), dl=(-.3, -.2, -1), hr=mix((-.27, -.50, .80), (-.33, -.50, 1.06), k(t, d - .5, d - .2)), fr=(.75, .2, None), dr=(-.1, -.3, 1)); in_hand(O.fern, 0, (0, -.02, -.06), (-20, 0, 12))
    w = 1 - u; v = min(1, u * 1.9); c = mix((0, 1.40), (0, -.50), v); silb(t, ort=c, z=.90 * u + .75 * sin(pi * min(1, u * 1.05)) ** 1.0 * (u < .95), gross=max(.02, 1 - .98 * u), lehne=50 - 42 * v, roll=9 * sin(t * 45) * u, kopf=(4, 5 * sin(t * 30), 0), auf=1, braue=-22, brh=1, blick=(0, -.8), mund=(.2 + .9 * lippe('silbon', t), .10, -.9, 0), hr=(-.55, -.7, 1.75 + .1 * sin(t * 23)), hl=(.55, -.7, 1.75 - .1 * sin(t * 23)), fr=(0, 1, None), fl=(0, 1, None), dr=(-.2, -.6, 1), dl=(.2, -.6, 1), sack=False); weg(SACK); ranzen((0, -.48, .46 + .03 * feder(t, r + .6, .3)), 0, 1 if t < r + .60 else 0, 1 + .10 * feder(t, r + .6, .35), .0, 0); return (.0, -2.75, 1.48), (0, 0, 1.50), 43, .03 * abs(feder(t, r + .6, .3)) + .01 * (r < t < r + .6)
def e28(t): r = E['rein'] + .62; otto(t, lau=.8, kopf=(4, 0, 0), hl=(.17, -.56, 1.02 + .05 * abs(sin(t * 9))), hr=(-.27, -.50, .80), dl=(-.3, -.6, -1), fl=(.1, .4, None)); ranzen((0, -.48, .46), 0, 0, 1 + .05 * sin(t * 30), max(0, sin(t * 12))); weg(M.w); return (.05, -2.2, 1.20), (0, 0, 1.24), 42, 0
def schul(t, dreh=-28, **q):
    wa = q.pop('wackel', 0); l = lippe('otto', t); d = dict(ort=(SX - .42, .1), dreh=dreh, sitz=0, auf=.2 - blinz(t), mund=(l, .07, -.1, .6 if l < .1 else 0), kopf=(0, 0, 14), hr=(-.16, -.20, .66), fr=(.6, .3, None), atmen=sin(t * 2), ranzen='ruecken'); d.update(q); O.pose(**d); r = d['dreh'] * RAD; h = d.get('huep', 0); ranzen((d['ort'][0] - sin(r) * .30, d['ort'][1] + cos(r) * .30, .47 + h + .006 * sin(t * 31) * (1 + .6 * wa)), d['dreh'] + 180, 0, .92, GL[0])
GL = [0]
def lehr(t, **q): l = lippe('lehrerin', t); d = dict(ort=(SX + .62, .25), dreh=24, mund=(l, .07 + .02 * l, -.6, 0), auf=.55 - blinz(t, 1.3) * 1.5, hl=(.38, -.42, 1.05), blick=(-.4, -.4)); d.update(q); L.pose(**d)
def e29(t): GL[0] = .7; schul(t); lehr(t, hl=(.10, -.45, 1.30)); noten(t, E['schule'], 99, (SX - .62, .35, 1.1), (-.5, -.1, .5), .5, .3, .7, 1.2); u = k(t, E['schule'], e_('n3')); return (SX + .12, -4.7 + .4 * u, 1.32), (SX + .12, 0, 1.36), 44, 0
def e30(t): GL[0] = .7; schul(t, dreh=-50, kopf=(0, 0, 40)); v = k(t, a_('l1') + .3, a_('l1') + 1.1); lehr(t, lehne=16 * v, kopf=(-8 * v, 0, -14), auf=.35, braue=20, ort=(SX + .62 - .12 * v, .2)); noten(t, a_('l1') - .6, 99, (SX - .5, .3, 1.15), (.5, -.25, .35), .5, .28, .7, 1.2); return (SX + .04, -3.3, 1.40), (SX + .05, .2, 1.38), 43, 0
def e31(t): GL[0] = .9; schul(t, dreh=-20, kopf=(0, 0, 18), blick=(.5 * k(t, W('o13', 0) + .25, W('o13', 0) + .5), .1), lau=0) if False else schul(t, dreh=-20, kopf=(0, 0, 18), blick=(.6 * k(t, W('o13', 0) + .2, W('o13', 0) + .4), .15)); lehr(t, ort=(SX + .8, .3)); return (SX - .20, -2.1, 1.18), (SX - .34, .1, 1.16), 36, 0
def e32(t): GL[0] = 1; schul(t, dreh=-30, kopf=(0, 0, 20), auf=.3, blick=(.6, .3)); w = k(t, a_('l2') - .1, a_('l2') + .1); lehr(t, ort=(SX + .45, .1), lehne=12 * w, kopf=(-4, 0, -10), braue=26, auf=.8, hl=(.30, -.40, 1.42 + .05 * sin(t * 20))); return (SX + .02, -3.2, 1.40), (SX + .03, 0, 1.38), 42, .012 * lippe('lehrerin', t)
def e33(t): g = W('s15', 1); GL[0] = .55 + .45 * k(t, a_('s15'), a_('s15') + .2); schul(t, dreh=158, kopf=(0, 0, 50 * k(t, g - .1, g + .1)), wackel=2 + 6 * k(t, g, g + .2), auf=.9 if t > g else .25, blick=(.3, 0), hr=(-.25, -.05, .55)); weg(L.w); noten(t, e_('s15') - .05, 99, (SX - .3, -.3, 1.1), (.3, -1, .4), 1.1, .07, 1.4, .8); u = k(t, a_('s15'), e_('s15')); return (SX - .50, -2.15 + .30 * u, 1.05), (SX - .52, 0, .98), 40, .02 * k(t, g, g + .3)
def e34(t): a = E['start']; u = max(0, t - a); GL[0] = 1; schul(t, dreh=-28, huep=.02 * abs(sin(t * 40)) + 7.5 * u * u * (1 + u), auf=1, mund=(0, .05, -.5, 0)); v = raus(t, a, a + .25); lehr(t, lehne=-16 * v, auf=1, braue=-20, mund=(.9 * v, .09, -.6, 0), kopf=(-18 * v, 0, 0), blick=(-.3, .8 * v), hl=(.42, -.2, 1.5)); rauch(t, a, (SX - .42, .1, 0), .5); noten(t, a - .3, a + .6, (SX - .42, .2, .7 + 7 * u * u), (.2, -.5, -1.), 1.5, .07, 1.6, .7, .3); return (SX, -4.2, 1.55), (SX, 0, 1.68 + .6 * k(t, a, a + .6)), 44, .06 * abs(feder(t, a, .6))
def e35(t):
    l = lippe('otto', t); g = E['himmel']; O.pose(ort=(HX, 0), huep=.1 * sin(t * 4), dreh=10 + 4 * sin(t * 2), hr=(.13, -.21, .79), hl=(-.13, -.25, .73), fr=(.9, .1, None), fl=(.9, .1, None), dr=(1, .5, .1), dl=(-1, .5, .1), auf=.16 - .9 * blinz(t, .2), kopf=(-3, 4, -6), mund=(l, .075, .9, .9 if l < .1 else 0), braue=(2, -6), beine=((-.12, .10, .08), (.14, -.02, .0)), ranzen='ruecken'); ranzen((HX - .05, .32, .50 + .1 * sin(t * 4)), 190, 0, .92, 1); noten(t, g - 1, 99, (HX, .2, .35), (.1, .0, -1), 1.1, .08, 3.4, .9, .2); weg(L.w); weg(M.w)
    for w in GLOB['wolken']: w.location = (HX + w['x'], w['y'], (w['z'] - t * (3.2 + 4 / w['y']) * 1.3 + 600) % 13 - 6.2)
    u = k(t, g, a_('n4')); return (HX + .3, -2.75 + .3 * u, .45), (HX, 0, .84), 42, .014
def e36(t):
    a = W('n4', 2); u = k(t, a + .15, ENDE - .55); v = k(t, ENDE - .6, ENDE - .04); otto(t, auf=.2, blick=(0, -.1), kopf=(0, 0, 0), hl=(.2, -.36, .70)); silb(t, z=-1.45 * (1 - u), pfeif=1, kopf=(8, 0, 0), auf=.9, mund=(.1, .12, .9, 0), hr=mix((-.62, -.9, 1.5), (-.62, -1.05, 1.16), u), hl=mix((.62, -.9, 1.5), (.62, -1.05, 1.16), u)); noten(t, a_('n4'), ENDE, (.5, .5, 1.75), (-.3, -.5, .12), .5, .5, .7, 1.4); return (0, -2.75 - .30 * v, 1.55), (0, 0, 1.55), 43, 0
T_ = [(0, 'hook', 'zimmer', e0), (a_('o1') - .08, 'noe', 'zimmer', e1), (a_('s2') - .06, 'hinter', 'zimmer', e2), (a_('o2') - .12, 'chips', 'zimmer', e3), (a_('n1') - .10, 'legende', 'dorf', e4), (W('n1', 4) - .06, 'laut', 'dorf', e5), (E['leise'] - .08, 'leise', 'dorf', e6), (a_('o3') - .08, 'ohr', 'zimmer', e7), (a_('s4') - .07, 'gern', 'zimmer', e8), (E['weg1'] - .10, 'weg', 'zimmer', e9), (a_('o4') - .22, 'praktisch', 'zimmer', e10), (E['her1'], 'kroete', 'zimmer', e11), (a_('o5') - .05, 'mikro', 'zimmer', e12), (a_('o6') - .12, 'zwanzig', 'zimmer', e13), (E['weg_o6'] - .05, 'ey', 'zimmer', e14), (a_('s8') - .10, 'lassdas', 'dorf', e15), (a_('o8') - .04, 'fuenf', 'zimmer', e16), (E['her_o8'] - .02, 'habdich', 'zimmer', e17), (a_('o9') - .03, 'hundert', 'zimmer', e18), (E['weg_o9'] - .03, 'zummond', 'dorf', e19), (a_('o10') - .22, 'ruhe', 'zimmer', e20), (E['mond'], 'hallo', 'mond', e21), (a_('n2') - .05, 'stille', 'mond', e22), (a_('o11') - .18, 'garnix', 'zimmer', e23), (E['ganznah'] - .06, 'ganznah', 'zimmer', e24), (a_('s13') - .02, 'sack', 'zimmer', e25), (a_('o12') - .08, 'fresse', 'zimmer', e26), (a_('s14') - .06, 'naeher', 'zimmer', e27), (E['rein'] + .74, 'klopf', 'zimmer', e28), (E['schule'], 'schule', 'schule', e29), (a_('l1') - .05, 'ranzen', 'schule', e30), (a_('o13') - .08, 'nix', 'schule', e31), (a_('l2') - .05, 'lauter', 'schule', e32), (a_('s15') - .12, 'glut', 'schule', e33), (E['start'] - .22, 'start', 'schule', e34), (E['himmel'], 'schulfrei', 'himmel', e35), (a_('n4') - .22, 'loop', 'zimmer', e36)]
SACK = leer('offensack'); SACK.scale = (1.15,) * 3; drehform('os', [(.30, -.02), (.34, .0), (.36, .25), (.33, .55), (.20, .74), (.18, .72), (.30, .54), (.33, .25)], mat('sack', '#8a6a44'), SACK); drehform('or', [(.285, -.03), (.35, -.03), (.35, .02), (.285, .02)], mat('knochen', '#ece2c4'), SACK, linie=.007)
LI = dict(zimmer=((.30, .29, .60), (1.06, .98, .88), (.05, .07, .16), (.15, .20, .44), (.40, .48, .74), (.04, .06, .12), (46, 16, -36), '#33457f', '#0b1030', .9), dorf=((.24, .27, .56), (.86, .90, 1.05), (.06, .09, .18), (.17, .21, .46), (.52, .60, .86), (.05, .07, .14), (50, 10, -40), '#3c4d8f', '#0a0f2c', 1.), mond=((.20, .20, .34), (1.10, 1.07, 1.0), (.06, .07, .12)) * 2 + ((48, 20, -50), '#05060f', '#020208', 1.), schule=((.60, .52, .66), (1.06, 1.03, .97), (.05, .05, .05)) * 2 + ((42, 14, -34), '#bfe6ff', '#7fc4f4', 0.), himmel=((.62, .62, .84), (1.08, 1.05, 1.0), (.08, .08, .08)) * 2 + ((40, 20, -40), '#bfe8ff', '#3f9fe8', 0.))
letzte = [None]
def stelle(t):
    i = max(j for j, s in enumerate(T_) if s[0] <= t + 1e-6); a, n, kul, fn = T_[i]; neu_ = letzte[0] != i
    for x in (M.w, L.w, O.fern, O.mik, O.chips, O.chip, SACK, *NOT, *RAUCH): weg(x)
    O.w.scale = (1,) * 3; quader_hocker(False); ranzen(R0) if kul == 'zimmer' else ranzen((0, -50, -50)); O.w.location = (0, -50, -50)
    p, z, f, w = fn(t)
    if neu_:
        for c, q in SETS.items(): q.hide_render = not (c == kul or (kul == 'zimmer' and c == 'dorf'))
        l = LI[kul]; licht(*l[0:3], g='A'); licht(*l[3:6], g='B'); SO.rotation_euler = [q * RAD for q in l[6]]; su.energy = 3.2; himmel(l[7], l[8], l[9])
        d = (V(p) - V(z)).length if kul != 'dorf' else 4.; q = min(1.35, max(.55, d / 3.0)); [setattr(m, 'thickness', g * q) for o, m, g in TINTE]; letzte[0] = i
    s = V((sin(t * 61) + sin(t * 37), cos(t * 53), sin(t * 47) + cos(t * 71))) * w * .5; p, z = V(p) + s, V(z) + s * 1.1; CO.location = p; CO.rotation_euler = (z - p).to_track_quat('-Z', 'Y').to_euler(); cam.angle = f * RAD; return n
if __name__ == '__main__':
    art, ziel = ARG[:2]; os.makedirs(ziel, exist_ok=True)
    if art == 'plan': json.dump([(round(s[0], 3), s[1]) for s in T_], open(D + '/bau/schnitte.json', 'w')); sys.exit()
    if art == 'lider':
        L_ = []
        for i in range(int(ARG[2]), int(ARG[3])):
            GLOB['zu'] = False; stelle(i / FPS); r = E['rein']
            if GLOB['zu'] or r + .55 < i / FPS < r + .8: L_.append(i)
        print('LIDER', *L_); sys.exit()
    if art == 'bilder': S.render.resolution_x, S.render.resolution_y = 396, 704; S.eevee.taa_render_samples = 5; S.eevee.shadow_cascade_size = '1024'; B = [float(x) for x in ARG[2].split(',')]
    else: S.render.resolution_x, S.render.resolution_y = 1080, 1920; S.eevee.taa_render_samples = 6; S.eevee.shadow_cascade_size = '1024'; B = [f / FPS for f in (range(int(ARG[2]), int(ARG[3])) if len(ARG) > 3 else map(int, ARG[2].split(',')))]
    for t in B:
        n = '%05d.png' % round(t * FPS)
        if art == 'film' and os.path.exists(f'{ziel}/{n}'): continue
        st = time.time(); q = stelle(t); S.render.filepath = f'{ziel}/.{n}' if art == 'film' else f'{ziel}/{n}'; bpy.ops.render.render(write_still=True)
        if art == 'film': os.rename(f'{ziel}/.{n}', f'{ziel}/{n}')
        print('BILD', n, q, round(time.time() - st, 2), flush=True)
