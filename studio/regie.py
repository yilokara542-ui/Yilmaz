"""Regie-Werkzeuge: Szene, Figuren, Zeitfunktionen, Lippen, Noten, Staub, Licht, Kamera und Aufruf. Eine Folge importiert alles mit `from regie import *`."""
import sys, os, time, json, math; ST = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ST)
from bau import *; import figuren
ARG = sys.argv[sys.argv.index('--') + 1:]; FOLGE = os.environ['FOLGE']; P = json.load(open(FOLGE + '/bau/zeitplan.json')); FPS = P['fps']; E = P['ereignis']; Z = {z['id']: z for z in P['zeilen']}; ENDE = P['ende']
S = neu(); GLOB['col'] = S.collection; figuren.FONT = None; from figuren import *; from kulissen import *; welt(); sin, cos, pi = math.sin, math.cos, math.pi
def k(t, a, b): u = min(1, max(0, (t - a) / max(1e-6, b - a))); return u * u * (3 - 2 * u)
def lin_(t, a, b): return min(1, max(0, (t - a) / max(1e-6, b - a)))
def raus(t, a, b): return 1 - (1 - lin_(t, a, b)) ** 3
def rein(t, a, b): return lin_(t, a, b) ** 3
def ueber(t, a, b, s=1.7): u = lin_(t, a, b) - 1; return 1 + (s + 1) * u ** 3 + s * u * u       # schwingt leicht über das Ziel
def mix(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b)) if isinstance(a, (tuple, list, V)) else a + (b - a) * u
def weg_(t, *p):                                                   # Stützpunkte (Zeit, Wert) weich verbunden
    for (a, x), (b, y) in zip(p, p[1:]):
        if t <= b: return mix(x, y, k(t, a, b))
    return p[-1][1]
def feder(t, a, d=.35, w=26): u = t - a; return 0 if u < 0 else math.exp(-u / d * 2.2) * cos(u * w)
def lippe(wer, t):
    for z in P['zeilen']:
        if z['wer'] == wer and z['a'] <= t <= z['e'] + .05: f = (t - z['a']) * FPS; i = int(f); l = z['lippen']; return l[min(i, len(l) - 1)] * (1 - f + i) + l[min(i + 1, len(l) - 1)] * (f - i)
    return 0
def blinz(t, s=0): u = (t + s) % 2.9; return max(0, 1 - abs(u - .1) / .09)
def W(z, i): return Z[z]['worte'][i][1]
def a_(z): return Z[z]['a']
def e_(z): return Z[z]['e']
def weg(*o):
    for x in o: x.location = (0, -50, -60)
cf = samml('Figuren'); O, M, L, G = Otto(), Silbon(), Lehrerin(), Gerippe(); KN = [knochen('lose', .30 + .05 * (i % 4), .026) for i in range(16)]; KE = keule(None, 1.25); DECKE_ = kugel('bettdecke', (.66, .52, .30), mat('decke_b', '#b8413a'), linie=.014); NOT = [note('n', mat('notengelb', '#ffd84a', 'glueh', 1.15)) for _ in range(12)]; RAUCH = [kugel('rauch', .3, mat('rauch', '#efeaf5', schatten=False), linie=.02, n=16) for _ in range(12)]
SACK = leer('offensack'); SACK.scale = (1.15,) * 3; drehform('os', [(.30, -.02), (.34, .0), (.36, .25), (.33, .55), (.20, .74), (.18, .72), (.30, .54), (.33, .25)], mat('sack', '#8a6a44'), SACK); drehform('or', [(.285, -.03), (.35, -.03), (.35, .02), (.285, .02)], mat('knochen', '#ece2c4'), SACK, linie=.007)
GLOB['grp'] = 'B'; LATTE = [quader('latte', (.16, .05, .85), mat('zaun', '#cdbfae'), None, rund=.02, linie=.012) for _ in range(8)]; GLOB['grp'] = 'A'
CHIPS = [kugel('flieg', (.045, .012, .036), mat('chipgold', '#f2b03c'), None, linie=.006, n=10) for _ in range(9)]
BAU = dict(zimmer=wohnzimmer, dorf=dorf, mond=mond, schule=schule, himmel=wolken, flur=flur, kueche=kueche, kind=kinderzimmer, imsack=imsack, llanos=llanos, rancho=rancho, stube=stube, fluch=fluchort, grat=grat, hain=hain, ruine=ruine, altstube=altstube)
ORTE = os.environ.get('ORTE', 'zimmer dorf mond schule himmel flur kueche kind imsack').split()      # eine Folge baut nur die Orte, die sie braucht (os.environ['ORTE'] vor dem Import)
if 'rancho' in ORTE:                                               # Menschen und Gegenstände der Legende
    SOHN = Mensch('Sohn', hemd='#d8c9a8', poncho=('#33202c', '#6e2430'), hose='#2c2230', lang=True, hut=('#4a382e', '#6b1620'), krone=.34, schlank=.9, gross=1.0, streng=16); PAPA = Mensch('Papa', hemd='#efe4c8', hose='#8a6a48', hut=('#c99a45', '#6b1620'), krone=.24, bart=('schnurr', '#4a342a'), haar='#3a2822', schlank=1.05, gross=1.06, streng=-10)
    OPA = Mensch('Opa', haut='#b87f58', hemd='#b9a98c', poncho=('#55504a', '#7a6a50'), hose='#3b332e', hut=('#6a5a48', '#2b2420'), bart=('voll', '#d8d2c8'), haar='#d8d2c8', stab=True, gross=1.06, streng=22); MUTTER = Mensch('Mutter', hemd='#8a4a4a', rock='#5a3248', tuch='#3f3a5a', haar='#241a1c', gross=.98, streng=-14); BUENDEL, SCHAEDEL, CAPLOS, STROH, FACKEL = buendel(), totenkopf(), muetze(), strohhut(), fackel()
GLOB['col'] = S.collection; SETS = {n: BAU[n]() for n in ORTE}; GLOB['col'] = S.collection
if 'llanos' in SETS: SETS['morgen'] = SETS['llanos']
if 'ruine' in SETS: SETS['hausmorgen'] = SETS['ruine']
su = bpy.data.lights.new('s', 'SUN'); su.angle = 0; su.shadow_cascade_count = 2; su.shadow_cascade_max_distance = 60; SO = obj('s', su, linie=0); cam = bpy.data.cameras.new('c'); CO = obj('c', cam, linie=0); S.camera = CO; cam.sensor_fit = 'VERTICAL'; cam.clip_end = 400; cam.clip_start = .04
def noten(t, t0, t1, start, richt, gr, takt=.16, tempo=1.6, leb=1.3, wob=.12):
    for i, n in enumerate(NOT):
        j = int((t - t0) / takt) - i; al = t - t0 - j * takt
        if j < 0 or t0 + j * takt > t1 or al > leb or al < 0: weg(n); continue
        g = gr * min(1, al * 6) * (1 if al < leb - .25 else max(.01, (leb - al) * 4)); n.scale = (g,) * 3; w = al * 5 + j * 2.1; n.location = V(start) + V(richt) * al * tempo + V((sin(w) * wob * (1 + al), 0, cos(w * .8) * wob)); n.rotation_euler = (0, sin(w) * .35, 0)
def staub(t, t0, ort, gr=1., dauer=1.2, n=12):
    for i, r in enumerate(RAUCH):
        al = t - t0
        if al < 0 or al > dauer or i >= n: weg(r); continue
        w = i * 2.4; q = raus(al, 0, .8); r.location = V(ort) + V((cos(w) * q * .9 * gr, sin(w) * q * .5 * gr, .1 + q * (.15 + .4 * (i % 3)) * gr)); r.scale = (gr * (.35 + .9 * q) * max(.01, 1 - k(al, .4 * dauer, dauer)),) * 3
def chipsflug(t, t0, ort, richt=(0, -1, 2.6), n=9):
    for i, c in enumerate(CHIPS):
        al = t - t0
        if al < 0 or i >= n: weg(c); continue
        w = i * 2.3; c.location = V(ort) + V((richt[0] + cos(w) * 1.1, richt[1] + sin(w) * .9, richt[2] + (i % 4) * .5)) * al + V((0, 0, -4.9 * al * al)); c.rotation_euler = (al * 9 + i, al * 7, i)
def leben(d, t, st=1., ph=0.):
    """Niemand steht je ganz still: Gewichtsverlagerung, Kopf, Atem und Hände driften ständig leicht (unregelmäßig, nicht im Takt)."""
    a, b, c = sin(t * 2.3 + ph) + .5 * sin(t * 3.7 + 2 * ph), sin(t * 1.9 + 1.3 + ph) + .5 * sin(t * 4.3), sin(t * 2.9 + 2.1 + ph); h = d.get('kopf', (0, 0, 0)); d['kopf'] = (h[0] + 1.6 * st * a, h[1] + 1.5 * st * b, h[2] + 2.0 * st * c); d['lehne'] = d.get('lehne', 0) + 1.1 * st * b; d['twist'] = d.get('twist', 0) + 1.8 * st * a
    for i, n in enumerate(('hr', 'hl')):
        if d.get(n) is not None: x = d[n]; d[n] = (x[0] + .010 * st * sin(t * 2.7 + i * 2), x[1] + .010 * st * b, x[2] + .014 * st * sin(t * 3.1 + i + ph))
def betonung(wer, t):
    """Pulse auf jedem zweiten gesprochenen Wort: Kopf, Brauen und Hände reden mit. 0 = Ruhe, 1 = Betonung."""
    b = 0
    for z in P['zeilen']:
        if z['wer'] == wer and z['a'] - .1 <= t <= z['e'] + .4:
            for i, (w, s_) in enumerate(z['worte']): u = t - s_ + .08; laut = w.upper() == w and len(w) > 2; b = max(b, (1.25 if laut else .7 if i % 2 == 0 else .25) * sin(pi * min(1, max(0, u / .42))) )
    return b
def spricht(wer, t, vor=.12, nach=.15): return max([k(t, z['a'] - vor, z['a']) * (1 - k(t, z['e'], z['e'] + nach)) for z in P['zeilen'] if z['wer'] == wer] or [0])
def zu(ort, dreh, ziel, gr=62): w = (blickwinkel(ort, ziel) - dreh + 180) % 360 - 180; return max(-gr, min(gr, w))      # Kopfdrehung, damit eine Figur wirklich zum Ziel schaut
def mitreden(d, b, hoch):
    """Betonung auf Kopf, Brauen und freie Hand legen (additiv, nie auf eine festgelegte Greifhand)."""
    h = d['kopf']; d['kopf'] = (h[0] + 5 * b, h[1] + 4 * b, h[2]); d['brh'] = d.get('brh', 0) + .35 * b
    if d.get('hr') is not None and not d.pop('fest', False): x = d['hr']; d['hr'] = (x[0] - .03 * b, x[1] - .05 * b, x[2] + hoch * b)
    d.pop('fest', None)
def otto(t, **q):
    """Otto mit Atem, Blinzeln und Lippen. gehen=(Strecke, Weite, Hub) macht aus der zurückgelegten Strecke passende Schritte."""
    l = lippe('otto', t); b = blinz(t); g = q.pop('gehen', None); weit = q.pop('weit', None); lau = q.pop('lau', -.1); d = dict(ort=(0, 0), auf=.20 - 1.05 * b, braue=(4, -2), mund=(l, .068 + .012 * l, lau, .7 if l < .1 else 0), atmen=sin(t * 2.1), ranzen='x', kopf=(0, 1.2 * sin(t * 1.3), 1.5 * sin(t * .9)))
    if g:
        s, we, hub = g[:3]; r = gang(s / (we * 4) * 2 * pi, we, hub, wipp=.035 if we < .25 else .07); sw = r['schwung']; d.update(beine=r['beine'], fuss=r['fuss'], huep=r['huep'], twist=7 * sw); arm = .16 if we < .25 else .30
        d.update(hr=(-.27, -.06 + arm * sw, .50 if we < .25 else .66 + .12 * sw), hl=(.27, -.06 - arm * sw, .50 if we < .25 else .66 - .12 * sw), fr=(.6, .2, None), fl=(.6, .2, None))
    d.update(q)
    if weit is not None: d['auf'] = mix(weit, -1, b)
    mitreden(d, betonung('otto', t), .07); leben(d, t, 1.); O.pose(**d)
def mensch(t, f, ph=0., **q):
    """Mensch aus der Vergangenheit: atmet, blinzelt, geht mit gehen=(Strecke, Weite, Hub)."""
    g = q.pop('gehen', None); d = dict(ort=(0, 0), auf=.45 - 1.4 * blinz(t, ph), kopf=(0, 2 * sin(t * 1.1 + ph), 0))
    if g: s, we, hub = g[:3]; r = gang(s / (we * 4) * 2 * pi, we, hub, .11, .03); sw = r['schwung']; d.update(beine=r['beine'], fuss=r['fuss'], huep=r['huep'], hr=(-.27, -.10 + .20 * sw, .80), hl=(.27, -.10 - .20 * sw, .80))
    d.update(q); leben(d, t, .9, ph); f.pose(**d)
def stimme(dreh, az, seite=12, gr=68):
    """Kopfhaltung, wenn Otto mit dem unsichtbaren Erzähler redet: Die Stimme kommt immer von schräg oben neben der Kamera."""
    w = (az + seite - dreh + 180) % 360 - 180; return (-13, 0, max(-gr, min(gr, w)))
def silb(t, **q):
    """El Silbón. Er bewegt sich nie wie ein Mensch: zu langsam oder zu plötzlich, dazwischen völlig starr. starr=1 friert ihn ein (nur die Augen leben),
    sonst ruckt er leise wie eine Puppe (acht Haltungen je Sekunde statt fließender Bewegung)."""
    l = lippe('silbon', t); g = q.pop('gehen', None); starr = q.pop('starr', 0.); d = dict(ort=(0, 0), huefte=1.2, lehne=18, hals=20, auf=1., mund=(.05 + .75 * l, .150 - .02 * l, 1.15, 0), braue=14, atmen=(1 - starr) * sin(t * 1.3), kopf=(0, 0, 0))
    if g: s, we, hub = g[:3]; r = gang(s / (we * 4) * 2 * pi, we, hub, .15, .05); d.update(beine=r['beine'], fuss=r['fuss'], z=r['huep']); d['twist'] = 0
    d.update(q); mitreden(d, .35 * betonung('silbon', t) * (1 - starr), .03); d['brh'] = q.get('brh', 0); leben(d, math.floor(t * 8) / 8, 1.1 * (1 - starr), .6); M.pose(**d)
def knack(t, a, *stufen, d=.055, halt=.15):
    """Unnatürliche Kopfdrehung in kurzen Rucken: knack(t, a, 0, 30, 75) springt ab a von 0 auf 30 und weiter auf 75, dazwischen Stillstand."""
    w = stufen[0]
    for i, z in enumerate(stufen[1:]): b = a + i * (d + halt); w = mix(w, z, ueber(t, b, b + d, 1.2)) if t > b else w
    return w
def vater(t, **q):
    l = lippe('vater', t); g = q.pop('gehen', None); d = dict(ort=(0, 0), mund=l, kopf=(4 * sin(t * 2.3), 3 * sin(t * 1.7), 0), hr=(-.34, -.10, .62), hl=(.34, -.10, .62))
    if g: s, we, hub = g[:3]; r_ = gang(s / (we * 4) * 2 * pi, we, hub, .11, .03); d.update(beine=r_['beine'], fuss=r_['fuss'], huep=r_['huep'])
    d.update(q); b = betonung('vater', t); h = d['kopf']; d['kopf'] = (h[0] + 7 * b, h[1] + 4 * b, h[2]); leben(d, t, 1.2, 1.); G.pose(**d)
def lokal(ort, dreh, p, z=0., gross=1., roll=0., kipp=0.):
    """Weltpunkt p in den Raum einer Figur umrechnen, damit eine Hand wirklich dort zugreift."""
    m = Matrix.Translation((*ort, z)) @ Euler((kipp * RAD, roll * RAD, dreh * RAD)).to_matrix().to_4x4() @ Matrix.Scale(gross, 4); return tuple(m.inverted() @ V(p))
def ranzen(ort, dreh=0, auf=0., gr=1., glut=0., kipp=0.):
    O.ranzen.location = ort; O.ranzen.rotation_euler = (kipp * RAD, 0, dreh * RAD); O.ranzen.scale = (gr,) * 3; O.klappe.rotation_euler = (-172 * auf * RAD, 0, 0)
    for g in O.glut: g.hide_render = glut < .05; g.scale = (1, 1, max(.08, glut))
def in_hand(o, fig, i, vor=(0, 0, 0), rot=(0, 0, 0)):
    bpy.context.view_layer.update(); o.location = fig.hand[i].g.matrix_world @ V(vor); o.rotation_euler = [r * RAD for r in rot]
def blickwinkel(von, nach): return math.degrees(math.atan2(nach[0] - von[0], -(nach[1] - von[1])))     # dreh, damit eine Figur nach `nach` schaut
LICHT = dict(grusel=((.16, .17, .43), (.74, .77, 1.0), (.03, .05, .12)), fackel=((.15, .15, .36), (1.02, .84, .64), (.05, .07, .16)), altstube_b=((.13, .14, .28), (.46, .44, .52), (0, 0, 0)), lager=((.17, .16, .42), (1.06, .86, .64), (.06, .09, .20)), steppe=((.12, .16, .32), (.50, .60, .84), (0, 0, 0)), dunkel_b=((.05, .07, .17), (.17, .21, .38), (0, 0, 0)), dunkel=((.07, .08, .20), (.24, .28, .50), (.05, .08, .18)), maerchen=((.36, .17, .24), (1.10, .80, .54), (.20, .08, .03)), maerchen_b=((.30, .13, .19), (.96, .60, .40), (0, 0, 0)), stube_b=((.40, .19, .17), (.92, .62, .42), (.03, .01, .0)), riss=((.030, .010, .028), (.055, .018, .036), (.42, .10, .03)), rot=((.62, .12, .06), (1.35, .36, .14), (0, 0, 0)), fluchnacht=((.30, .13, .22), (1.02, .66, .50), (.18, .05, .04)), fluch_b=((.22, .08, .14), (.74, .36, .32), (0, 0, 0)), morgen=((.50, .46, .62), (1.02, .92, .84), (.08, .05, .04)), morgen_b=((.42, .42, .56), (.90, .82, .78), (0, 0, 0)), finster=((.07, .08, .22), (.20, .24, .46), (.12, .20, .40)), sack=((.44, .30, .30), (1.08, .90, .70), (.16, .10, .05)), nacht_innen=((.40, .38, .72), (1.10, 1.02, .92), (.06, .08, .18)), draussen=((.34, .38, .74), (.98, 1.0, 1.14), (.08, .11, .20)), garten=((.24, .29, .58), (.62, .70, .96), (.05, .07, .14)), mond=((.28, .28, .44), (1.12, 1.08, 1.0), (.06, .07, .12)), tag=((.66, .60, .74), (1.08, 1.05, 1.0), (.06, .06, .06)))
RAUM = dict(ruine=('grusel', 'steppe', ('#31497c', '#0a1030', 1.), ('ruine', 'hausmorgen')), hausmorgen=('morgen', 'morgen_b', ('#f0b98e', '#7f8fb8', 0.), ('ruine', 'hausmorgen')), altstube=('fackel', 'altstube_b', ('#0c1228', '#0c1228', 0), ('altstube',)), llanos=('lager', 'steppe', ('#31497c', '#0a1030', 1.), ('llanos', 'morgen')), morgen=('morgen', 'morgen_b', ('#f0b98e', '#7f8fb8', 0.), ('llanos', 'morgen')), rancho=('maerchen', 'maerchen_b', ('#ff9a52', '#4a1f4a', .3), ('rancho',)), stube=('maerchen', 'stube_b', ('#1c0f2a', '#1c0f2a', 0), ('stube',)), fluch=('fluchnacht', 'fluch_b', ('#b8402f', '#2a0e26', .6), ('fluch',)), grat=('riss', 'fluch_b', ('#8a3a3a', '#1e0c28', .7), ('grat',)), hain=('grusel', 'steppe', ('#31497c', '#0a1030', 1.), ('hain',)), imsack=('sack', 'garten', ('#0b0705', '#0b0705', 0), ('imsack',)), zimmer=('nacht_innen', 'garten', ('#33457f', '#0b1030', .9), ('zimmer', 'dorf')), dorf=('draussen', 'garten', ('#40529a', '#0c1234', 1.), ('dorf', 'zimmer')), flur=('nacht_innen', 'garten', ('#0b1030', '#0b1030', 0), ('flur',)), kueche=('nacht_innen', 'garten', ('#0b1030', '#0b1030', 0), ('kueche',)), kind=('nacht_innen', 'garten', ('#0b1030', '#0b1030', 0), ('kind',)), mond=('mond', 'mond', ('#05060f', '#020208', 1.), ('mond',)), schule=('tag', 'tag', ('#bfe6ff', '#7fc4f4', 0.), ('schule',)), himmel=('tag', 'tag', ('#bfe8ff', '#3f9fe8', 0.), ('himmel',)))
DUNST = dict(llanos=('#4a68a4', .62, 9, 60), hain=('#4a68a4', .55, 15, 55), ruine=('#4a68a4', .60, 9, 55), morgen=('#efc0a0', .70, 8, 60), hausmorgen=('#efc0a0', .70, 8, 60), rancho=('#ff9f5c', .55, 10, 70), fluch=('#a8402f', .55, 9, 60), grat=('#8a3a3a', .5, 9, 60))      # Farbe, Stärke, ab Meter, bis Meter
VERST = []; AKT = [None]; letzte, PARK = [None], [M.w, L.w, O.w, O.fern, O.mik, O.chips, O.chip, SACK, O.ranzen, G.w, *KN, KE, DECKE_, *NOT, *RAUCH, *LATTE, *CHIPS, *([SOHN.w, PAPA.w, OPA.w, MUTTER.w, BUENDEL, SCHAEDEL, CAPLOS, STROH, FACKEL] if 'rancho' in ORTE else [])]
# ------------------------------------------------------------------ Bildausschnitt: Die Kamera rechnet ihren Abstand selbst aus
FIG = dict(otto=(O, O.k), silbon=(M, M.kopf), lehrerin=(L, L.kopf), vater=(G, G.kopf), **(dict(sohn=(SOHN, SOHN.kopf), papa=(PAPA, PAPA.kopf), opa=(OPA, OPA.kopf), mutter=(MUTTER, MUTTER.kopf)) if 'rancho' in ORTE else {})); _PK = {}
RICHT = [V((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))) for a in [i * pi / 4 for i in range(8)] for b in (-.8, 0, .8)] + [V((0, 0, 1)), V((0, 0, -1))]
def umriss(name, ab=None):
    """Außenpunkte einer Figur (Hut, Hände, Füße) im Raum. ab = nur Punkte über dieser Höhe in Metern."""
    f = FIG[name][0]; o = _PK.get(name)
    if o is None:
        o = _PK[name] = [[x, list({max(range(len(x.data.vertices)), key=lambda i: x.data.vertices[i].co.dot(r)) for r in RICHT}) if x.type == 'MESH' and x.name.split('.')[0] != 'mund' else None] for x in f.w.children_recursive if x.type in ('MESH', 'CURVE') and not x.name.startswith(('mund', 'gurt'))]
    aus = []
    for x, idx in o:
        if x.hide_render: continue
        w = x.matrix_world
        if x.type == 'MESH': aus += [w @ x.data.vertices[i].co for i in idx]
        else: r = x.data.bevel_depth; aus += [w @ V(q.co[:3]) + d * r for q in x.data.splines[0].points for d in (V((1, 0, 0)), V((-1, 0, 0)), V((0, 1, 0)), V((0, -1, 0)), V((0, 0, 1)), V((0, 0, -1)))]
    return [p for p in aus if ab is None or p.z > ab]
def B(*wer, az=20., el=8., fov=36., oben=.15, unten=.26, seite=.075, daz=0., dele=0., zoom=0., anker=None, zeit=(0, 1), ab=None, nah=False, vorn=(), extra=(), **q):
    """Kamera, die alle Figuren in `wer` während der ganzen Einstellung vollständig zeigt. az = Seite (0 vorn, + rechts), el = Höhe in Grad.
    Ränder als Anteil des Bildes; unten Platz für Untertitel. daz/dele = ruhige Fahrt, zoom = langsames Herangehen, anker = Punkt, dem die Kamera folgt.
    ab = {Figur: Höhe}: nur der Teil darüber zählt (steht hinter Fenster oder Sofa). nah = gewollte Nahaufnahme. vorn = Figuren, die angeschnitten sein dürfen."""
    return dict(rahmen=dict(wer=wer, az=az, el=el, fov=fov, oben=oben, unten=unten, seite=seite, daz=daz, dele=dele, zoom=zoom, zeit=zeit, ab=ab or {}, nah=nah, vorn=vorn, extra=extra), anker=V(anker or (0, 0, 0)), fov=fov, **q)
def passe(pkt, az, el, f):
    """Kleinster Kameraabstand, bei dem alle Punkte innerhalb der Ränder liegen (geschlossene Lösung je Bildkante)."""
    a, e = az * RAD, el * RAD; v = V((-sin(a) * cos(e), cos(a) * cos(e), -sin(e))); re = V((cos(a), sin(a), 0)); ho = re.cross(v); ty = math.tan(f['fov'] * RAD / 2); tx = ty * 9 / 16
    X, Y, Z_ = [p.dot(re) for p in pkt], [p.dot(ho) for p in pkt], [p.dot(v) for p in pkt]; s = tx * (1 - 2 * f['seite']); o, n = ty * (1 - 2 * f['oben']), ty * (1 - 2 * f['unten'])
    R_, L_ = max(x - s * z for x, z in zip(X, Z_)), min(x + s * z for x, z in zip(X, Z_)); H_, T_ = max(y - o * z for y, z in zip(Y, Z_)), min(y + n * z for y, z in zip(Y, Z_)); D = max((R_ - L_) / (2 * s), (H_ - T_) / (o + n)); cx = ((R_ - s * D) + (L_ + s * D)) / 2; cy = T_ + n * D if (H_ - T_) / (o + n) < D else ((H_ - o * D) + (T_ + n * D)) / 2
    return re * cx + ho * cy - v * D, v, D
RAHMEN, IMWEG, DECKE = {}, {}, dict(imsack=2.9, flur=2.62, kueche=2.72, kind=2.72, zimmer=3.5, stube=2.55, altstube=2.55)
def grund():
    weg(*PARK); O.fern.scale = O.chips.scale = O.w.scale = (1,) * 3; O.chips.rotation_euler = (0, 0, 0); SACK.rotation_euler = (0, 0, 0); SACK.scale = (1.15,) * 3; [setattr(x, 'rotation_euler', (0, 0, 0)) for x in (*GLOB.get('flurtueren', ()), *KN, KE)]; [setattr(x, 'scale', (1, 1, 1)) for x in (*KN, KE, *GLOB.get('flurlampen', ()), *GLOB.get('laternen', ()))]
    for n_, w_ in (('bett', 0), ('ktuer', 0), ('ztuer', 90), ('klampe', 0)):
        if n_ in GLOB: GLOB[n_].rotation_euler = (0, 0, w_ * RAD)
    if 'bett' in GLOB: GLOB['bett'].location = (-.95, -.85, 0)
    for x in ([BUENDEL, SCHAEDEL, CAPLOS, STROH] if 'rancho' in ORTE else []): x.rotation_euler = (0, 0, 0); x.scale = (1,) * 3
    for x, y in zip(LATTE, range(8)): x.location = (-.54 + y * .155, 4.6, .42 if 'dorf' in SETS else -60); x.rotation_euler = (0, 0, 0)
def rechne(i, raum, fn, a, b, f):
    if i in RAHMEN: return RAHMEN[i]
    pk, n = [], 18
    for j in range(n + 1):
        u = f['zeit'][0] + (f['zeit'][1] - f['zeit'][0]) * j / n; grund(); r = fn(a + (b - a) * u, u); bpy.context.view_layer.update(); pk += [p - r['anker'] for w in f['wer'] for p in umriss(w, f['ab'].get(w))] + [V(p) - r['anker'] for p in f['extra']]
    m = sum(pk, V((0, 0, 0))) / len(pk); pk = [p - m for p in pk]; K_ = []; hoch = DECKE.get(raum, 99)
    for h in (0, .5, 1):
        el = f['el'] + f['dele'] * h
        for _ in range(14):                                        # im Zimmer bleibt die Kamera unter der Decke: lieber flacher schauen als darüber schweben
            c, v, D = passe(pk, f['az'] + f['daz'] * h, el, f)
            if (c + m).z < hoch: break
            el -= 1
        K_.append((c + m - v * D * f['zoom'] * (1 - h), v, D))
    RAHMEN[i] = K_; c, v, D = K_[1]; nah_ = min((p - c).dot(v) for p in pk) + 0.; IMWEG[i] = []
    for o in SETS[raum].objects:                                   # Möbel und Bilder zwischen Kamera und Figuren ausblenden (Böden, Decken und einseitige Wände bleiben)
        if o.type not in ('MESH', 'CURVE', 'FONT') or not o.data.materials or o.data.materials[0].use_backface_culling or (o.parent and o.parent.name.startswith(('feuer', 'fackel'))): continue
        e = [o.matrix_world @ V(x) - f.get('_a', r['anker']) for x in o.bound_box]; mi = sum(e, V((0, 0, 0))) / 8
        if max(x.z for x in e) > .25 and max(max(x[j] for x in e) - min(x[j] for x in e) for j in (0, 1)) < 4 and (mi - m - c).dot(v) < nah_ - .05: IMWEG[i].append(o)
    return K_
def stelle(SZ, t):
    """Stellt die Szene für den Zeitpunkt t: SZ = [(Beginn, Name, Raum, Funktion)], Funktion(t, u) -> dict(cam, ziel, fov, wackel, hell, licht, weg)"""
    i = max(j for j, s in enumerate(SZ) if s[0] <= t + 1e-6); a, n, raum, fn = SZ[i]; b = SZ[i + 1][0] if i + 1 < len(SZ) else ENDE; u = (t - a) / (b - a); grund(); r = fn(t, u)
    if 'rahmen' in r:
        K_ = rechne(i, raum, fn, a, b, r['rahmen']); grund(); r = fn(t, u); h = k(u, -.15, 1.15); h = (h - k(0, -.15, 1.15)) / (k(1, -.15, 1.15) - k(0, -.15, 1.15)); (c0, v0, D0), (c1, v1, D1) = (K_[0], K_[1]) if h < .5 else (K_[1], K_[2]); h = h * 2 % 1 if h < 1 else 1; c = c0.lerp(c1, h) + r['anker']; r['cam'] = c; r['ziel'] = c + v0.lerp(v1, h).normalized() * mix(D0, D1, h)
    AKT[0] = r; p, z = V(r['cam']), V(r['ziel']); li, lb, hi, sets = RAUM[raum]; h = r.get('hell', 1)
    feuer(t, r.get('feuer', 1.), r.get('fackel', 1.)); dunst(*(r.get('dunst') or DUNST.get(raum, (None, 0))))
    if 'scharf' in r: cam.dof.use_dof = True; cam.dof.focus_distance = (V(r['scharf']) - p).length; cam.dof.aperture_fstop = r.get('blende', 1.8)
    else: cam.dof.use_dof = False
    for c, q in SETS.items(): q.hide_render = c not in sets
    for o in VERST: o.hide_render = False
    VERST.clear()
    if 'rahmen' in r: [setattr(x, 'hide_render', True) for x in IMWEG[i]]; VERST.extend(IMWEG[i])
    for o in bpy.data.objects:                                     # Requisiten, die nur in dieser Einstellung im Weg stehen
        if r.get('weg') and o.name.split('.')[0] in r['weg']: q = [o, *o.children_recursive]; [setattr(x, 'hide_render', True) for x in q]; VERST.extend(q)
    l = LICHT[r.get('licht', li)]; licht([x * h for x in l[0]], [x * h for x in l[1]], l[2], 'A'); l = LICHT[r.get('licht_b') or (lb if raum != 'dorf' else 'draussen' if r.get('nahlicht') else lb)]; hb = r.get('hell_b', 1); licht([x * hb for x in l[0]], [x * hb for x in l[1]], l[2], 'B'); himmel(*(r.get('himmel') or hi))
    az = math.atan2(z.x - p.x, z.y - p.y); w = r.get('sonne', -38); SO.rotation_euler = Euler((46 * RAD, 0, 0)).to_matrix().to_euler(); SO.rotation_euler = (46 * RAD, 0, -az + w * RAD); su.energy = 3.2
    if letzte[0] != i: d = (p - z).length; q = r.get('linie') or min(1.3, max(.5, d / 3.2)); [setattr(m, 'thickness', g * q) for o, m, g in TINTE]; letzte[0] = i
    w = r.get('wackel', 0); s = V((sin(t * 61) + sin(t * 37), cos(t * 53), sin(t * 47) + cos(t * 71))) * w * .5; p, z = p + s, z + s * 1.1; CO.location = p; CO.rotation_euler = (z - p).to_track_quat('-Z', 'Y').to_euler(); CO.rotation_euler.rotate_axis('Z', r.get('kippung', 0) * RAD); cam.angle = r.get('fov', 42) * RAD
    for x in NOT: x.rotation_euler.z = -az
    for x in GLOB.get('flammen', ()): x[0].rotation_euler.z = -az
    return n
def los(SZ):
    art, ziel = ARG[:2]; os.makedirs(ziel, exist_ok=True); S.eevee.shadow_cascade_size = '1024'
    if art == 'plan':                                              # Schnittliste mit Kameradaten für die Qualitätsprüfung
        pl = []
        teil, von = map(int, ARG[2].split('/')) if len(ARG) > 2 else (0, 1)          # plan x 2/4 = dritter von vier Teilen
        for i, s in enumerate(SZ):
            if i % von != teil: continue
            b = SZ[i + 1][0] if i + 1 < len(SZ) else ENDE; pr = []
            for u in (.1, .5, .9): t = s[0] + (b - s[0]) * u; stelle(SZ, t); f = CO.rotation_euler.to_quaternion() @ V((0, 0, -1)); pr.append([round(math.degrees(math.atan2(f.x, f.y))), round(math.degrees(math.asin(max(-1, min(1, f.z))))), [round(x, 2) for x in CO.location], round(math.degrees(cam.angle))])
            # Gesichter im Bild: Untertitelzone frei?
            from bpy_extras.object_utils import world_to_camera_view as wv; stelle(SZ, (s[0] + b) / 2); bpy.context.view_layer.update(); S.render.resolution_x, S.render.resolution_y = 1080, 1920; g = {}
            for na, k_ in [(n_, x_[1]) for n_, x_ in FIG.items()]:
                m = k_.matrix_world.translation; c = wv(S, CO, m); r = wv(S, CO, m + CO.rotation_euler.to_quaternion() @ V((0, .31, 0))); g[na] = [round(c.x, 2), round(1 - c.y, 2), round(abs(r.y - c.y), 3), round(c.z, 2)] if c.z > 0 and -.2 < c.x < 1.2 and -.2 < c.y < 1.2 else None
            bx = []                                                # Ausschnitt je Figur an fünf Zeitpunkten, dazu: Ist das Gesicht frei zu sehen?
            for u in (.03, .25, .5, .75, .97):
                stelle(SZ, s[0] + (b - s[0]) * u); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); f = (AKT[0].get('rahmen') or {}); z_ = {}
                for na, (fi, ko) in FIG.items():
                    if fi.w.matrix_world.translation.z < -20: continue
                    c = [wv(S, CO, p_) for p_ in umriss(na, (f.get('ab') or {}).get(na))]; c = [q for q in c if q.z > 0]
                    if not c: continue
                    x0, x1, y0, y1 = min(q.x for q in c), max(q.x for q in c), 1 - max(q.y for q in c), 1 - min(q.y for q in c)
                    if x1 < 0 or x0 > 1 or y1 < 0 or y0 > 1: continue
                    o_ = CO.location.copy(); zi = ko.matrix_world @ V((0, -.20, .0)); frei, wand = True, ''
                    for _ in range(40):
                        r_ = zi - o_; tr, po, no, _i, ob_, _m = S.ray_cast(dg, o_, r_.normalized(), distance=max(0, r_.length - .05))
                        if not tr: break
                        ma = ob_.data.materials[0] if ob_.data and len(ob_.data.materials) else None
                        if (ma and ma.use_backface_culling and no.dot(r_) > 0) or ob_.hide_render or any(c_.hide_render for c_ in ob_.users_collection): o_ = po + r_.normalized() * .01; continue
                        w_ = ob_
                        while w_.parent: w_ = w_.parent
                        if w_ == fi.w: break
                        frei, wand = False, ob_.name; break
                    z_[na] = [round(x0, 3), round(y0, 3), round(x1, 3), round(y1, 3), frei, wand]
                bx.append(z_)
            f = AKT[0].get('rahmen') or {}; pl.append(dict(a=round(s[0], 3), e=round(b, 3), name=s[1], raum=s[2], kamera=pr, koepfe=g, kaesten=bx, wer=list(f.get('wer', [])), nah=bool(f.get('nah')), vorn=list(f.get('vorn', [])), auto=bool(f)))
        json.dump(pl, open(FOLGE + '/bau/schnitte' + (f'_{teil}' if von > 1 else '') + '.json', 'w')); print('PLAN', len(pl)); return
    if art == 'bewegung':                                          # Kopf, Hände und Füße je Bild: findet Sprünge und Stillstand ohne Rendern
        D = []
        for i in range(int(ARG[2]), int(ARG[3])):
            n = stelle(SZ, i / FPS); bpy.context.view_layer.update(); z = dict(i=i, n=n)
            for na, f, kopf in [(n_, *x_) for n_, x_ in FIG.items()]:
                if f.w.matrix_world.translation.z < -20: continue
                p = [kopf.matrix_world.translation] + [h.g.matrix_world.translation for h in f.hand] + [x.matrix_world.translation for x in getattr(f, 'schuh', getattr(f, 'fuss', []))]; d = max(.6, (p[0] - CO.location).length); z[na] = [[round(c, 3) for c in q] for q in p] + [round(d, 2), list(map(lambda e: round(e, 2), kopf.matrix_world.to_euler()))]
            z['cam'] = [round(c, 3) for c in CO.location] + [round(c, 4) for c in CO.rotation_euler]; D.append(z)
        json.dump(D, open(f'{ziel}/b{int(ARG[2]):05d}.json', 'w')); print('BEWEGUNG', len(D)); return
    B = [float(x) for x in ARG[2].split(',')] if art == 'bilder' else [f / FPS for f in (range(int(ARG[2]), int(ARG[3])) if len(ARG) > 3 else map(int, ARG[2].split(',')))]
    S.render.resolution_x, S.render.resolution_y = (396, 704) if art == 'bilder' else (1080, 1920); S.eevee.taa_render_samples = 4 if art == 'bilder' else 5
    for t in B:
        n = '%05d.png' % round(t * FPS)
        if art == 'film' and os.path.exists(f'{ziel}/{n}'): continue
        st = time.time(); q = stelle(SZ, t); S.render.filepath = f'{ziel}/.{n}' if art == 'film' else f'{ziel}/{n}'; bpy.ops.render.render(write_still=True)
        if art == 'film': os.rename(f'{ziel}/.{n}', f'{ziel}/{n}')
        print('BILD', n, q, round(time.time() - st, 2), flush=True)
