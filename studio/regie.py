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
cf = samml('Figuren'); O, M, L = Otto(), Silbon(), Lehrerin(); NOT = [note('n', mat('notengelb', '#ffd84a', 'glueh', 1.15)) for _ in range(12)]; RAUCH = [kugel('rauch', .3, mat('rauch', '#efeaf5', schatten=False), linie=.02, n=16) for _ in range(12)]
SACK = leer('offensack'); SACK.scale = (1.15,) * 3; drehform('os', [(.30, -.02), (.34, .0), (.36, .25), (.33, .55), (.20, .74), (.18, .72), (.30, .54), (.33, .25)], mat('sack', '#8a6a44'), SACK); drehform('or', [(.285, -.03), (.35, -.03), (.35, .02), (.285, .02)], mat('knochen', '#ece2c4'), SACK, linie=.007)
GLOB['grp'] = 'B'; LATTE = [quader('latte', (.16, .05, .85), mat('zaun', '#cdbfae'), None, rund=.02, linie=.012) for _ in range(8)]; GLOB['grp'] = 'A'
CHIPS = [kugel('flieg', (.045, .012, .036), mat('chipgold', '#f2b03c'), None, linie=.006, n=10) for _ in range(9)]
SETS = dict(zimmer=wohnzimmer(), dorf=dorf(), mond=mond(), schule=schule(), himmel=wolken(), flur=flur(), kueche=kueche(), kind=kinderzimmer()); GLOB['col'] = S.collection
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
def otto(t, **q):
    """Otto mit Atem, Blinzeln und Lippen. gehen=(Strecke, Weite, Hub) macht aus der zurückgelegten Strecke passende Schritte."""
    l = lippe('otto', t); b = blinz(t); g = q.pop('gehen', None); weit = q.pop('weit', None); lau = q.pop('lau', -.1); d = dict(ort=(0, 0), auf=.20 - 1.05 * b, braue=(4, -2), mund=(l, .068 + .012 * l, lau, .7 if l < .1 else 0), atmen=sin(t * 2.1), ranzen='x', kopf=(0, 1.2 * sin(t * 1.3), 1.5 * sin(t * .9)))
    if g:
        s, we, hub = g[:3]; r = gang(s / (we * 4) * 2 * pi, we, hub, wipp=.035 if we < .25 else .07); sw = r['schwung']; d.update(beine=r['beine'], fuss=r['fuss'], huep=r['huep'], twist=7 * sw); arm = .16 if we < .25 else .30
        d.update(hr=(-.27, -.06 + arm * sw, .50 if we < .25 else .66 + .12 * sw), hl=(.27, -.06 - arm * sw, .50 if we < .25 else .66 - .12 * sw), fr=(.6, .2, None), fl=(.6, .2, None))
    d.update(q)
    if weit is not None: d['auf'] = mix(weit, -1, b)
    leben(d, t, 1.); O.pose(**d)
def silb(t, **q):
    l = lippe('silbon', t); g = q.pop('gehen', None); d = dict(ort=(0, 0), huefte=1.2, lehne=18, hals=20, auf=.72, mund=(.12 + .88 * l, .125 + .01 * l, .9, 0), braue=14, atmen=sin(t * 1.7), kopf=(4 * sin(t * 1.1), 3 * sin(t * .8), 4 * sin(t * .7)))
    if g: s, we, hub = g[:3]; r = gang(s / (we * 4) * 2 * pi, we, hub, .15, .05); d.update(beine=r['beine'], fuss=r['fuss'], z=r['huep']); d['twist'] = 0
    d.update(q); leben(d, t, 1.9, .6); M.pose(**d)
def ranzen(ort, dreh=0, auf=0., gr=1., glut=0., kipp=0.):
    O.ranzen.location = ort; O.ranzen.rotation_euler = (kipp * RAD, 0, dreh * RAD); O.ranzen.scale = (gr,) * 3; O.klappe.rotation_euler = (-172 * auf * RAD, 0, 0)
    for g in O.glut: g.hide_render = glut < .05; g.scale = (1, 1, max(.08, glut))
def in_hand(o, fig, i, vor=(0, 0, 0), rot=(0, 0, 0)):
    bpy.context.view_layer.update(); o.location = fig.hand[i].g.matrix_world @ V(vor); o.rotation_euler = [r * RAD for r in rot]
def blickwinkel(von, nach): return math.degrees(math.atan2(nach[0] - von[0], -(nach[1] - von[1])))     # dreh, damit eine Figur nach `nach` schaut
LICHT = dict(nacht_innen=((.40, .38, .72), (1.10, 1.02, .92), (.06, .08, .18)), draussen=((.34, .38, .74), (.98, 1.0, 1.14), (.08, .11, .20)), garten=((.24, .29, .58), (.62, .70, .96), (.05, .07, .14)), mond=((.28, .28, .44), (1.12, 1.08, 1.0), (.06, .07, .12)), tag=((.66, .60, .74), (1.08, 1.05, 1.0), (.06, .06, .06)))
RAUM = dict(zimmer=('nacht_innen', 'garten', ('#33457f', '#0b1030', .9), ('zimmer', 'dorf')), dorf=('draussen', 'garten', ('#40529a', '#0c1234', 1.), ('dorf', 'zimmer')), flur=('nacht_innen', 'garten', ('#0b1030', '#0b1030', 0), ('flur',)), kueche=('nacht_innen', 'garten', ('#0b1030', '#0b1030', 0), ('kueche',)), kind=('nacht_innen', 'garten', ('#0b1030', '#0b1030', 0), ('kind',)), mond=('mond', 'mond', ('#05060f', '#020208', 1.), ('mond',)), schule=('tag', 'tag', ('#bfe6ff', '#7fc4f4', 0.), ('schule',)), himmel=('tag', 'tag', ('#bfe8ff', '#3f9fe8', 0.), ('himmel',)))
VERST = []; letzte, PARK = [None], [M.w, L.w, O.w, O.fern, O.mik, O.chips, O.chip, SACK, O.ranzen, *NOT, *RAUCH, *LATTE, *CHIPS]
def stelle(SZ, t):
    """Stellt die Szene für den Zeitpunkt t: SZ = [(Beginn, Name, Raum, Funktion)], Funktion(t, u) -> dict(cam, ziel, fov, wackel, hell, licht, weg)"""
    i = max(j for j, s in enumerate(SZ) if s[0] <= t + 1e-6); a, n, raum, fn = SZ[i]; b = SZ[i + 1][0] if i + 1 < len(SZ) else ENDE; weg(*PARK); O.fern.scale = O.chips.scale = O.w.scale = (1,) * 3; GLOB['bett'].location = (-.95, -.85, 0); GLOB['bett'].rotation_euler = (0, 0, 0); GLOB['ktuer'].rotation_euler = (0, 0, 0); GLOB['ztuer'].rotation_euler = (0, 0, 90 * RAD)
    for x, y in zip(LATTE, range(8)): x.location = (-.54 + y * .155, 4.6, .42); x.rotation_euler = (0, 0, 0)
    r = fn(t, (t - a) / (b - a)); p, z = V(r['cam']), V(r['ziel']); li, lb, hi, sets = RAUM[raum]; h = r.get('hell', 1)
    for c, q in SETS.items(): q.hide_render = c not in sets
    for o in VERST: o.hide_render = False
    VERST.clear()
    for o in bpy.data.objects:                                     # Requisiten, die nur in dieser Einstellung im Weg stehen
        if r.get('weg') and o.name.split('.')[0] in r['weg']: q = [o, *o.children_recursive]; [setattr(x, 'hide_render', True) for x in q]; VERST.extend(q)
    l = LICHT[r.get('licht', li)]; licht([x * h for x in l[0]], [x * h for x in l[1]], l[2], 'A'); l = LICHT[lb if raum != 'dorf' else 'draussen' if r.get('nahlicht') else lb]; licht(*l, 'B'); himmel(*hi)
    az = math.atan2(z.x - p.x, z.y - p.y); w = r.get('sonne', -38); SO.rotation_euler = Euler((46 * RAD, 0, 0)).to_matrix().to_euler(); SO.rotation_euler = (46 * RAD, 0, -az + w * RAD); su.energy = 3.2
    if letzte[0] != i: d = (p - z).length; q = r.get('linie') or min(1.3, max(.5, d / 3.2)); [setattr(m, 'thickness', g * q) for o, m, g in TINTE]; letzte[0] = i
    w = r.get('wackel', 0); s = V((sin(t * 61) + sin(t * 37), cos(t * 53), sin(t * 47) + cos(t * 71))) * w * .5; p, z = p + s, z + s * 1.1; CO.location = p; CO.rotation_euler = (z - p).to_track_quat('-Z', 'Y').to_euler(); CO.rotation_euler.rotate_axis('Z', r.get('kippung', 0) * RAD); cam.angle = r.get('fov', 42) * RAD
    for x in NOT: x.rotation_euler.z = -az
    return n
def los(SZ):
    art, ziel = ARG[:2]; os.makedirs(ziel, exist_ok=True); S.eevee.shadow_cascade_size = '1024'
    if art == 'plan':                                              # Schnittliste mit Kameradaten für die Qualitätsprüfung
        pl = []
        for i, s in enumerate(SZ):
            b = SZ[i + 1][0] if i + 1 < len(SZ) else ENDE; pr = []
            for u in (.1, .5, .9): t = s[0] + (b - s[0]) * u; stelle(SZ, t); f = CO.rotation_euler.to_quaternion() @ V((0, 0, -1)); pr.append([round(math.degrees(math.atan2(f.x, f.y))), round(math.degrees(math.asin(max(-1, min(1, f.z))))), [round(x, 2) for x in CO.location], round(math.degrees(cam.angle))])
            # Gesichter im Bild: Untertitelzone frei?
            from bpy_extras.object_utils import world_to_camera_view as wv; stelle(SZ, (s[0] + b) / 2); bpy.context.view_layer.update(); S.render.resolution_x, S.render.resolution_y = 1080, 1920; g = {}
            for na, k_ in (('otto', O.k), ('silbon', M.kopf), ('lehrerin', L.kopf)):
                m = k_.matrix_world.translation; c = wv(S, CO, m); r = wv(S, CO, m + CO.rotation_euler.to_quaternion() @ V((0, .31, 0))); g[na] = [round(c.x, 2), round(1 - c.y, 2), round(abs(r.y - c.y), 3), round(c.z, 2)] if c.z > 0 and -.2 < c.x < 1.2 and -.2 < c.y < 1.2 else None
            pl.append(dict(a=round(s[0], 3), e=round(b, 3), name=s[1], raum=s[2], kamera=pr, koepfe=g))
        json.dump(pl, open(FOLGE + '/bau/schnitte.json', 'w')); print('PLAN', len(pl)); return
    if art == 'bewegung':                                          # Kopf, Hände und Füße je Bild: findet Sprünge und Stillstand ohne Rendern
        D = []
        for i in range(int(ARG[2]), int(ARG[3])):
            n = stelle(SZ, i / FPS); bpy.context.view_layer.update(); z = dict(i=i, n=n)
            for na, f, kopf in (('otto', O, O.k), ('silbon', M, M.kopf), ('lehrerin', L, L.kopf)):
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
