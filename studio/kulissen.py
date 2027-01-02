"""Kulissen: Wohnzimmer mit großem offenen Fenster, Dorf bei Nacht, Mond, Klassenzimmer, Himmel."""
from bau import *
def welt():
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; n = w.node_tree; N, L = n.nodes, n.links; bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .55; L.new(sp.outputs[2], mr.inputs[0]); m = N.new('ShaderNodeMixRGB'); L.new(mr.outputs[0], m.inputs[0]); GLOB['horizont'], GLOB['zenit'] = m.inputs[1], m.inputs[2]
    v = N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 90; L.new(tc.outputs['Generated'], v.inputs[0]); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = .10; L.new(v.outputs['Distance'], lt.inputs[0]); q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; L.new(lt.outputs[0], q.inputs[0]); GLOB['sterne'] = q.inputs[1]; a = N.new('ShaderNodeMixRGB'); a.blend_type = 'ADD'; a.inputs[2].default_value = (.9, .9, 1, 1); L.new(q.outputs[0], a.inputs[0]); L.new(m.outputs[0], a.inputs[1]); L.new(a.outputs[0], bg.inputs[0])
def himmel(h, z, st): GLOB['horizont'].default_value = (*lin(h), 1); GLOB['zenit'].default_value = (*lin(z), 1); GLOB['sterne'].default_value = st
def samml(n): c = bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); GLOB['col'] = c; return c
def punkt(o, farbe, w, r=.1, e=None): l = bpy.data.lights.new('p', 'POINT'); l.energy = w; l.color = lin(farbe); l.shadow_soft_size = r; l.use_shadow = False; return obj('p', l, e, o, linie=0)
def note(n, ma):
    g = leer('note'); kugel('nk', (.075, .05, .058), ma, g, rot=(0, -22, 0), linie=.012, n=16); rohr('ns', [(.066, 0, .02), (.066, 0, .30)], .013, ma, g, linie=.010, ordnung=2); form('nf', [(.06, .31), (.06, .22), (.14, .15), (.155, .08), (.185, .16), (.14, .23)], .022, ma, g, linie=.010); return g
def wohnzimmer():
    c = samml('Wohnzimmer'); W = mat('tapete', '#176069', muster='x', f2='#1f7480', sk=1.35, schatten=False); HZ = mat('holz', '#a8642f'); RA = mat('rahmen', '#e9d9b6'); BO = mat('dielen', '#9a5530', muster='dielen', f2='#4a2412', sk=1.6); quader('boden', (8, 12, .1), BO, None, (0, -5.0, -.05), rund=0, linie=0)
    for g, o in (((1.95, .12, 4), (-2.02, 1.0, 2)), ((1.95, .12, 4), (2.02, 1.0, 2)), ((2.1, .12, 1.0), (0, 1.0, .5)), ((2.1, .12, 1.0), (0, 1.0, 3.5))): quader('wand', g, W, None, o, rund=0, linie=0)
    wandloch('wl', (-2.45, -4.2, 0), (0, 5.2, 0), 4, mat('tapete_y', '#176069', muster='y', f2='#1f7480', sk=1.35, schatten=False, innen=True)); wohnzimmer_rest(W); quader('leiste', (5, .05, .16), RA, None, (0, .92, .08), rund=.01); 
    for g, o in (((.11, .2, 2.12), (-1.08, .96, 2.0)), ((.11, .2, 2.12), (1.08, .96, 2.0)), ((2.27, .2, .12), (0, .96, 3.02)), ((2.4, .34, .09), (0, .90, .98))): quader('rahmen', g, RA, None, o, rund=.015)
    for x in (-1, 1):                                   # offene Fensterflügel und Vorhänge
        f = leer('fluegel', None, (x * 1.05, .88, 2.0), (0, 0, x * 112)); [quader('fr', g, RA, f, (-x * o[0], 0, o[1]), rund=.008, linie=.008) for g, o in (((.07, .05, 1.96), (.03, 0)), ((.07, .05, 1.96), (.93, 0)), ((.97, .05, .07), (.48, .95)), ((.97, .05, .07), (.48, -.95)), ((.97, .04, .05), (.48, 0)))]
        vs, fs = [], []; K = 30
        for k in range(K + 1):
            for z, b in ((3.15, 1.), (1.5, .75), (.35, 1.0)): u = k / K; vs.append((x * (1.12 + u * .62 * b), .80 + .045 * math.sin(u * 34), z))
        for k in range(K):
            for r in (0, 1): a = k * 3 + r; fs.append((a, a + 1, a + 4, a + 3))
        obj('vorhang', netz('vorhang', vs, fs, [mat('vorhang', '#d99a25', schatten=False)]), None, linie=.010)
    rohr('stange', [(-1.9, .80, 3.17), (1.9, .80, 3.17)], .028, HZ, None, ordnung=2)
    S = mat('sofa', '#b3263a'); SD = mat('sofa2', '#8c1a2e'); quader('sitz', (2.1, .85, .26), SD, None, (0, .12, .28), rund=.06); [quader('kissen', (.98, .80, .20), S, None, (x * .50, .06, .46), rund=.07) for x in (-1, 1)]; [quader('ruecken', (1.0, .24, .58), S, None, (x * .51, .50, .70), rund=.09, rot=(-7, 0, 0)) for x in (-1, 1)]; [quader('armlehne', (.26, .92, .50), S, None, (x * 1.15, .10, .44), rund=.10) for x in (-1, 1)]; [zylb(x, y, HZ) for x in (-1.05, 1.05) for y in (-.25, .45)]
    drehform('teppich', [(.02, 0), (1.5, 0), (1.5, .02), (.02, .022)], mat('teppich', '#3a2c6e'), None, (0, -1.35, 0), n=48); [drehform('tr', [(r, .0), (r + .1, .0), (r + .1, .026), (r, .026)], mat('teppich2', '#e0a53a'), None, (0, -1.35, 0), n=48, linie=0) for r in (.5, 1.1)]
    L = leer('lampe', None, (-1.72, .45, 0)); drehform('lf', [(.02, 0), (.2, 0), (.18, .04), (.03, .07), (.02, 1.75)], HZ, L); drehform('schirm', [(.26, 1.62), (.285, 1.62), (.17, 2.02), (.15, 2.02)], mat('schirmglut', '#ffc35a', 'glueh', 1.25), L, linie=.01); GLOB['lampe'] = punkt((-1.72, .2, 1.55), '#ffb257', 26)
    P = leer('poster', None, (1.66, .925, 2.08), (0, 3, 0)); quader('pp', (.66, .012, .92), mat('papier', '#f0c531'), P, rund=0, linie=.008); schrift('CHEF', .22, mat('schwarz', '#15121c', schatten=False), P, (0, -.012, .30)); schrift('bin ich.', .12, mat('schwarz', ''), P, (0, -.012, -.34)); kugel('pk', (.17, .01, .17), mat('papierrot', '#d4322c'), P, (0, -.008, -.02), linie=0); form('krone', [(-.15, .0), (-.17, .16), (-.08, .07), (0, .18), (.08, .07), (.17, .16), (.15, .0)], .01, mat('gold', '#f5b81f'), P, (0, -.014, .08), linie=.006)
    R = leer('regal', None, (-1.72, .80, 2.5)); quader('rb', (.95, .24, .05), HZ, R, rund=.01); random.seed(3); x = -.40
    for k in range(9): h = random.uniform(.22, .34); b = random.uniform(.05, .09); quader('buch', (b, .17, h), mat('buch%d' % (k % 5), ('#c9402f', '#e8b23a', '#3b6fb5', '#6f3f97', '#3f8f5a')[k % 5]), R, (x, 0, .03 + h / 2), rund=.006, linie=.007); x += b + .006
    return c
def zylb(x, y, m): return drehform('fuss', [(.02, 0), (.03, 0), (.045, .16), (.02, .16)], m, None, (x, y, 0), n=12)
def haus(x, y, d, farbe, dach, s=1., an=True):
    h = leer('haus', None, (x, y, 0), (0, 0, d)); h.scale = (s,) * 3; quader('hk', (3.4, 3, 2.6), mat('hw' + farbe, farbe), h, (0, 0, 1.3), rund=.03, linie=.03); form('dach', [(-2.0, 2.5), (0, 4.3), (2.0, 2.5)], 3.5, mat('hd' + dach, dach), h, linie=.03); quader('kamin', (.4, .4, .9), mat('ziegel', '#6e3b35'), h, (.9, .2, 3.7), rund=.02, linie=.03); L = mat('fensteran', '#ffc04a', 'glueh', 1.5); A = mat('fensteraus', '#26344f'); RA = mat('rahmen', '#e9d9b6')
    for k, (u, z) in enumerate(((-.95, 1.5), (.95, 1.5), (0, 3.1))): quader('fr', (.82, .08, .82), RA, h, (u, -1.52, z if k < 2 else 3.15), rund=.01, linie=.018); quader('fg', (.66, .1, .66), L if an and k != 1 else A, h, (u, -1.535, z if k < 2 else 3.15), rund=0, linie=0); quader('fk', (.05, .12, .66), RA, h, (u, -1.54, z if k < 2 else 3.15), rund=0, linie=0); quader('fq', (.66, .12, .05), RA, h, (u, -1.54, z if k < 2 else 3.15), rund=0, linie=0)
    quader('tuer', (.72, .1, 1.5), mat('tuer', '#7c4626'), h, (0, -1.53, .75), rund=.02, linie=.018)
def baum(x, y, s, art=0):
    g = leer('baum', None, (x, y, 0)); g.scale = (s,) * 3; drehform('stamm', [(.02, 0), (.16, 0), (.10, 1.2), (.02, 1.2)], mat('stamm', '#4b3130'), g, n=12, linie=.02); M = mat('tanne', '#1f5a4c'); [drehform('krone', [(.02, z), (r, z - .05), (r * .55, z + .55), (.02, z + 1.15)], M, g, n=14, linie=.025) for z, r in ((.8, 1.0), (1.5, .8), (2.2, .58))]
def laterne(x, y, licht=True):
    g = leer('lat', None, (x, y, 0)); GLOB.setdefault('laternen', []).append(g); I = mat('eisen', '#2b2f3f'); drehform('pf', [(.02, 0), (.11, 0), (.09, .2), (.04, .3), (.035, 2.7), (.02, 2.7)], I, g, n=12, linie=.015); drehform('lg', [(.02, 2.68), (.12, 2.7), (.19, 3.05), (.02, 3.05)], mat('latglut', '#ffcf6b', 'glueh', 2.4), g, n=8, linie=.015); drehform('ld', [(.02, 3.05), (.25, 3.05), (.03, 3.3), (.02, 3.3)], I, g, n=8, linie=.015)
    if licht: punkt((x, y, 2.7), '#ffb04a', 55)
def dorf():
    GLOB['grp'] = 'B'; c = samml('Dorf'); quader('wiese', (160, 130, .1), mat('wiese', '#2f6b4f'), None, (0, 66, -.06), rund=0, linie=0); vs = []; fs = []; K = 24
    for k in range(K + 1): y = 1.3 + k * 2.2; x = 1.1 * math.sin(k * .42) * min(1, k / 4); b = 1.5; vs += [(x - b, y, .0), (x + b, y, .0)]
    for k in range(K): fs.append((2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2))
    obj('weg', netz('weg', vs, fs, [mat('weg', '#8d7c86')]), None, linie=0)
    haus(-6.2, 11, 24, '#8a5a6b', '#3f3157'); haus(6.0, 14, -26, '#5d7f93', '#5a2f3e'); haus(-7.0, 21, 20, '#a78a5a', '#47324a', an=False); haus(7.4, 25, -18, '#8a5a6b', '#33405e'); haus(-7.5, 33, 14, '#5d7f93', '#5a2f3e'); haus(8.5, 37, -14, '#a78a5a', '#3f3157')
    for x, y in ((-2.6, 6.5), (2.9, 11), (-3.0, 18), (3.0, 26)): laterne(x, y)
    random.seed(5)
    for k in range(22): x = random.choice((-1, 1)) * random.uniform(9, 26); baum(x, random.uniform(12, 58), random.uniform(1.1, 2.1))
    baum(-4.4, 6.2, .9); baum(4.9, 7.8, 1.1)
    for x in range(-9, 10):
        if abs(x) > 1: quader('zaun', (.16, .05, .85), mat('zaun', '#cdbfae'), None, (x * .62, 4.6, .42), rund=.02, linie=.012)
    for x in (-1, 1): [quader('zq', (4.6, .04, .09), mat('zaun', ''), None, (x * 3.4, 4.63, z), rund=.01, linie=.012) for z in (.28, .62)]
    kugel('huegel', (34, 16, 9), mat('huegel', '#27564f'), None, (0, 66, -1.2), linie=.06, n=48); kugel('huegel2', (30, 14, 11), mat('huegel2', '#1f4450'), None, (-32, 84, -1.5), linie=.06, n=40); kugel('huegel3', (34, 14, 12), mat('huegel2', ''), None, (34, 88, -1.5), linie=.06, n=40)
    m = GLOB['mond'] = leer('mondscheibe', None, (9, 118, 47)); kugel('ms', 7.5, mat('mondglut', '#fff0c2', 'glueh', 1.12), m, linie=0, n=48); [kugel('mk', (r, .3, r), mat('mondkr', '#eed79a', 'glueh', 1.), m, (x, -7.6 * math.sqrt(max(.05, 1 - (x * x + z * z) / 57)), z), linie=0, n=20) for x, z, r in ((-2.2, 2, 1.3), (2, -1.5, 1.7), (1.4, 3.6, .8), (-3, -2.6, .9))]; GLOB['grp'] = 'A'; return c
MX = 400
def mond():
    c = samml('Mond'); G = mat('mondboden', '#b9b2a6'); GD = mat('mondkrater', '#8f887f'); kugel('mb', (16, 16, 16), G, None, (MX, 0, -16), linie=.04, n=72); random.seed(11)
    for k in range(26):
        a, r = random.uniform(0, 6.28), random.uniform(1.6, 9); s = random.uniform(.25, 1.1); x, y = r * math.cos(a), r * math.sin(a); z = math.sqrt(256 - r * r) - 16; g = leer('kr', None, (MX + x, y, z - .01)); g.rotation_euler = V((x, y, z + 16)).to_track_quat('Z', 'X').to_euler(); drehform('kw', [(.62 * s, 0), (s, 0), (.86 * s, .11 * s), (.74 * s, .11 * s)], G, g, n=28, linie=.016); drehform('ki', [(.02, .015), (.66 * s, .015), (.66 * s, .02), (.02, .02)], GD, g, n=28, linie=0)
    e = leer('erde', None, (MX - 6.5, 34, 14)); kugel('er', 5.2, mat('erde', '#2f7fd0', schatten=False), e, linie=.08, n=48); random.seed(2)
    for k in range(11): a, b = random.uniform(-1.2, 1.2), random.uniform(-.9, .9); s = random.uniform(.8, 1.9); p = V((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))) * 5.05; kugel('ld', (s, s * .8, .32), mat('land' if k % 3 else 'wolke', '#4fae5c' if k % 3 else '#f4f7ff', schatten=False), e, p, linie=0, n=20, rot=[q / RAD for q in p.to_track_quat('Z', 'X').to_euler()])
    return c
SX = -400
def schule():
    c = samml('Schule'); W = mat('swand', '#e7cf97', schatten=False); HZ = mat('holz', '#a8642f'); quader('sb', (9, 8, .1), mat('sboden', '#b98a5a', muster='dielen', f2='#7c5530', sk=1.1), None, (SX, -2, -.05), rund=0, linie=0); quader('sw', (9, .1, 11), W, None, (SX, 1.6, 5.5), rund=0, linie=0); quader('su', (9, .06, 1.0), mat('ssockel', '#5f9a8f'), None, (SX, 1.54, .5), rund=0, linie=.01); quader('sl', (.1, 8, 11), W, None, (SX - 3.4, -2, 5.5), rund=0, linie=0); quader('sr', (.1, 8, 11), W, None, (SX + 3.4, -2, 5.5), rund=0, linie=0)
    T = leer('tafel', None, (SX, 1.5, 1.95)); quader('ta', (3.5, .06, 1.6), mat('tafel', '#1f5a47', schatten=False), T, rund=.01, linie=0); [quader('tr', g, HZ, T, o, rund=.015) for g, o in (((3.72, .12, .11), (0, 0, .84)), ((3.72, .2, .11), (0, -.04, -.84)), ((.11, .12, 1.7), (-1.81, 0, 0)), ((.11, .12, 1.7), (1.81, 0, 0)))]; K = mat('kreide', '#f5f5ea', schatten=False); schrift('MATHE', .40, K, T, (0, -.045, .46)); schrift('2 + 2 = Digga', .25, K, T, (-.15, -.045, -.02)); schrift('SEHR WITZIG, OTTO!', .13, mat('kreiderot', '#ff8d80', schatten=False), T, (.35, -.045, -.45), rot=(90, -4, 0))
    F = leer('sfenster', None, (SX + 2.75, 1.52, 2.2)); quader('sg', (.95, .03, 1.5), mat('tag', '#9fdcff', 'glueh', 1.), F, rund=0, linie=0); [quader('sf', g, mat('weiss', '#f4f1ea'), F, o, rund=.01) for g, o in (((1.1, .1, .09), (0, 0, .77)), ((1.1, .1, .09), (0, 0, -.77)), ((.09, .1, 1.6), (-.5, 0, 0)), ((.09, .1, 1.6), (.5, 0, 0)), ((.05, .09, 1.5), (0, 0, 0)))]
    drehform('uhr', [(.02, 0), (.26, 0), (.26, .06), (.02, .06)], mat('weiss', ''), None, (SX - 2.5, 1.5, 3.1), rot=(90, 0, 0)); rohr('uz', [(SX - 2.5, 1.42, 3.28), (SX - 2.5, 1.42, 3.1), (SX - 2.38, 1.42, 3.1)], .014, mat('schwarz', '#15121c'), None, ordnung=2, linie=0)
    for x in (-1.55, 1.55): g = leer('tisch', None, (SX + x, -2.25, 0)); quader('tp', (1.2, .6, .07), HZ, g, (0, 0, .72), rund=.02); [quader('tb', (.06, .06, .7), mat('eisen', '#2b2f3f'), g, (u, v, .35), rund=.01) for u in (-.5, .5) for v in (-.22, .22)]
    return c
HX = 800
def wolken():
    c = samml('Himmel'); W = mat('wolke', '#f4f7ff'); random.seed(4); GLOB['wolken'] = []
    for k in range(12):
        g = leer('wk', None); g['x'], g['y'], g['z'] = random.uniform(-5, 5), random.uniform(1.5, 9), random.uniform(-6, 6); GLOB['wolken'].append(g); s = random.uniform(.5, 1.1)
        for j in range(5): r = s * random.uniform(.45, .8); kugel('wb', (r, r * .7, r * .7), W, g, ((j - 2) * s * .55, random.uniform(-.2, .2), random.uniform(-.1, .25) * s), linie=.022, n=20)
    return c

def tuerrahmen(ort, dreh, b=1.05, h=2.12, ma=None):
    g = leer('tuerrahmen', None, ort, (0, 0, dreh)); R = ma or mat('rahmen', '#e9d9b6'); [quader('tr', q, R, g, o, rund=.012) for q, o in (((.11, .22, h), (-b / 2 - .03, 0, h / 2)), ((.11, .22, h), (b / 2 + .03, 0, h / 2)), ((b + .28, .24, .13), (0, 0, h + .05)))]; return g
def tuerblatt(ort, dreh, b=1.0, h=2.06, farbe='#c9702f'):
    """Türblatt mit Angel am Ursprung, schwenkt über rotation_euler.z"""
    g = leer('tuerblatt', None, ort, (0, 0, dreh)); M = mat('tuerblatt' + farbe, farbe); quader('tb', (b, .055, h), M, g, (b / 2, 0, h / 2), rund=.01); [quader('tf', (b * .68, .075, h * .36), mat('tuerfeld' + farbe, farbe), g, (b / 2, 0, z), rund=.02, linie=.006) for z in (h * .27, h * .72)]; [kugel('knauf', .038, mat('gold', '#f5b81f'), g, (b * .9, y, h * .48), linie=.006, n=14) for y in (-.06, .06)]; return g
def bild(ort, dreh, b, h, f1, f2, art=0):
    g = leer('bild', None, ort, (0, 0, dreh)); quader('br', (b, .05, h), mat('goldrahmen', '#b9843a'), g, rund=.015); quader('bi', (b * .8, .06, h * .8), mat('bg' + f1, f1), g, rund=0, linie=0); M = mat('bm' + f2, f2)
    if art == 0: kugel('b0', (b * .22, .012, b * .24), M, g, (0, -.032, .03), linie=.005, n=20); kugel('b1', (b * .30, .012, b * .2), M, g, (0, -.03, -h * .28), linie=.005, n=20)
    elif art == 1: form('b2', [(-b * .34, -h * .3), (-b * .1, h * .15), (b * .08, -h * .08), (b * .2, h * .08), (b * .34, -h * .3)], .012, M, g, (0, -.034, 0), linie=.004)
    else: kugel('b3', (b * .2, .012, b * .2), M, g, (b * .1, -.032, h * .12), linie=.004, n=20)
    return g
def wohnzimmer_rest(W):
    WY = mat('tapete_y', '#176069', muster='y', f2='#1f7480', sk=1.35, schatten=False, innen=True); WX = mat('tapete_i', '#176069', muster='x', f2='#1f7480', sk=1.35, schatten=False, innen=True); RA = mat('rahmen', '#e9d9b6'); HZ = mat('holz', '#a8642f')
    wandloch('wr', (2.45, 1, 0), (0, -5.2, 0), 4, WY, [(2.85, 3.9, 0, 2.12)]); tuerrahmen((2.47, -2.375, 0), 90); wandloch('wv', (2.45, -4.2, 0), (-4.9, 0, 0), 4, WX); flaeche('decke', (-3.9, 1, 3.96), (7.8, 0, 0), (0, -12, 0), mat('decke', '#d9cfae', schatten=False, innen=True))
    FL = mat('flurwand', '#5b4a86', schatten=False); quader('hinterflur', (.05, 2.6, 3), FL, None, (4.0, -2.3, 1.5), rund=0, linie=0); quader('hfb', (1.6, 2.6, .02), mat('flurboden', '#7a452b'), None, (3.25, -2.3, -.01), rund=0, linie=0); [quader('hfs', (1.55, .05, 3), FL, None, (3.25, y, 1.5), rund=0, linie=0) for y in (-3.55, -1.0)]; bild((3.95, -2.2, 1.7), -90, .5, .6, '#e8c04a', '#b93c2c')
    quader('tvtisch', (1.9, .5, .45), HZ, None, (0, -3.85, .24), rund=.03); quader('tvg', (1.7, .14, 1.02), mat('tvrahmen', '#1b1d28'), None, (0, -3.92, 1.05), rund=.04); GLOB['schirm'] = quader('schirm', (1.56, .02, .88), mat('tvbild', '#4f8fe0', 'glueh', .9), None, (0, -3.84, 1.05), rund=0, linie=0); bild((-1.7, -4.14, 1.9), 180, .7, .9, '#3f6fa8', '#f0d9a0', 1); bild((1.75, -4.14, 2.0), 180, .6, .6, '#a84238', '#f0c531', 2); bild((-2.4, -2.1, 1.9), 90, .8, .7, '#d8c9a0', '#3f6f5a', 1)
    drehform('topf', [(.02, 0), (.17, 0), (.22, .34), (.19, .34), (.02, .30)], mat('topf', '#c4572f'), None, (2.05, .45, 0)); [rohr('blatt', [(2.05, .45, .32), (2.05 + .22 * math.cos(w), .45 + .2 * math.sin(w), .85), (2.05 + .5 * math.cos(w), .45 + .42 * math.sin(w), .95 + .12 * (i % 3))], .05, mat('blatt', '#3c8a52'), None, radien=[.4, 1.2, .1]) for i, w in enumerate([a * .9 for a in range(7)])]
    # Fassade von außen
    FA = mat('fassade', '#b4694f', muster='z', f2='#a45b44', sk=2.2, schatten=False, innen=True); DA = mat('dachziegel', '#3f3157'); wandloch('fassade', (4.2, 1.09, 0), (-8.4, 0, 0), 4.1, FA, [(3.12, 5.28, .96, 3.08)]); [quader('ar', g, RA, None, o, rund=.02, linie=.02) for g, o in (((.14, .1, 2.3), (-1.14, 1.12, 2.02)), ((.14, .1, 2.3), (1.14, 1.12, 2.02)), ((2.5, .1, .15), (0, 1.12, 3.13)), ((2.6, .3, .1), (0, 1.2, .92)))]
    form('hausdach', [(-4.9, 4.0), (0, 6.6), (4.9, 4.0)], 5.9, DA, None, (0, -1.45, 0), linie=.03); [quader('fensterlicht', (.8, .05, .9), mat('fensteran2', '#ffc04a', 'glueh', 1.3), None, (x, 1.10, 1.9), rund=0, linie=0) for x in (-2.9, 2.9)]; [quader('fl', (.96, .08, .09), RA, None, (x, 1.13, z), rund=.01, linie=.015) for x in (-2.9, 2.9) for z in (1.42, 2.38)]; [quader('fl2', (.09, .08, 1.0), RA, None, (x + d, 1.13, 1.9), rund=.01, linie=.015) for x in (-2.9, 2.9) for d in (-.45, 0, .45)]; kugel('busch', (.9, .5, .55), mat('busch', '#2f7a4c'), None, (-2.7, 1.7, .3), linie=.02); kugel('busch', (.8, .5, .5), mat('busch', ''), None, (2.8, 1.7, .25), linie=.02)
def flur():
    c = samml('Flur'); WX = mat('flur_x', '#5b4a86', muster='x', f2='#67559a', sk=1.0, schatten=False, innen=True); WY = mat('flur_y', '#5b4a86', muster='y', f2='#67559a', sk=1.0, schatten=False, innen=True); RA = mat('rahmen', '#e9d9b6'); HZ = mat('holz', '#a8642f'); L = 9.
    quader('fb', (2 * L, 9.0, .1), mat('flurdielen', '#8a4f30', muster='dielen', f2='#3f2013', sk=1.4), None, (0, -4.5, -.05), rund=0, linie=0); quader('laeufer', (2 * L - 1, .95, .015), mat('laeufer', '#a5303f'), None, (0, -1.0, .008), rund=0, linie=0); [quader('lk', (2 * L - 1, .05, .018), mat('laeufergold', '#e0a53a'), None, (0, y, .01), rund=0, linie=0) for y in (-1.42, -.58)]
    wandloch('fw', (-L, 0, 0), (2 * L, 0, 0), 3.0, WX); wandloch('fv', (L, -2, 0), (-2 * L, 0, 0), 3.0, WX); wandloch('fe', (L, 0, 0), (0, -2, 0), 3.0, WY); wandloch('fa', (-L, -2, 0), (0, 2, 0), 3.0, WY); flaeche('fd', (-L, 0, 3.0), (2 * L, 0, 0), (0, -12, 0), mat('flurdecke', '#7d70a6', schatten=False, innen=True))
    [quader('leiste', (2 * L, .04, .16), RA, None, (0, y, .08), rund=.01, linie=.008) for y in (-.02,)]; quader('bordueren', (2 * L, .03, .05), RA, None, (0, -.015, 1.05), rund=0, linie=.006)
    for i, x in enumerate((-6.4, -2.6, 1.2, 5.0)): tuerrahmen((x, -.03, 0), 0, .95, 2.06); quader('tuerloch', (.95, .02, 2.05), mat('tuerloch', '#07060f', 'glueh', 1.), None, (x, -.012, 1.03), rund=0, linie=0); GLOB.setdefault('flurtueren', []).append(tuerblatt((x - .47, -.06, 0), 0, .94, 2.04, ('#c9702f', '#3f8f86', '#c9702f', '#b8413a')[i]))
    for i, (x, b, h, f1, f2, a) in enumerate(((-4.9, .5, .62, '#e8c04a', '#b93c2c', 0), (-4.2, .42, .42, '#3f6fa8', '#f0d9a0', 2), (-.9, .72, .56, '#d8c9a0', '#3f6f5a', 1), (-.15, .36, .46, '#a84238', '#f0c531', 0), (2.9, .5, .5, '#3f8f86', '#f4e8c8', 2), (3.6, .55, .68, '#e8c04a', '#5b3a7a', 0), (6.9, .7, .5, '#a84238', '#f0d9a0', 1))): bild((x, -.03, 1.72 + .05 * (i % 2)), 0, b, h, f1, f2, a)
    GLOB['flurlampen'] = []
    for x in (-5.6, -1.7, 2.1, 6.0): GLOB['flurlampen'].append(kugel('wl', (.10, .09, .15), mat('wandglut', '#ffc766', 'glueh', 1.35), None, (x, -.13, 2.15), linie=.01, n=20)); quader('wh', (.07, .12, .07), mat('gold', '#f5b81f'), None, (x, -.06, 1.97), rund=.01); punkt((x, -.6, 2.1), '#ffb45a', 9)
    quader('konsole', (.9, .34, .06), HZ, None, (3.25, -.2, .82), rund=.015); [quader('kb', (.05, .05, .8), HZ, None, (3.25 + d, -.2, .4), rund=.01) for d in (-.4, .4)]; drehform('vase', [(.02, 0), (.07, 0), (.1, .12), (.05, .24), (.065, .3), (.04, .3), (.02, .28)], mat('vase', '#3b82b5'), None, (3.1, -.2, .85), n=20); [rohr('blume', [(3.1, -.2, 1.1), (3.1 + d, -.2, 1.3), (3.1 + 1.7 * d, -.22, 1.42)], .012, mat('blatt', '#3c8a52'), None, linie=.005) for d in (-.07, .01, .08)]; [kugel('bl', .045, mat('bluete', '#f26d5b'), None, (3.1 + 1.7 * d, -.23, 1.44), linie=.006, n=12) for d in (-.07, .01, .08)]; return c
def haengelampe(x, y, z, farbe):
    """Deckenlampe, damit die Totale oben nicht leer wirkt."""
    g = leer('haengelampe', None, (x, y, z)); rohr('hlk', [(0, 0, 0), (0, 0, -.28)], .010, mat('eisen', '#2b2f3f'), g, ordnung=2, linie=.004); drehform('hls', [(.22, -.46), (.235, -.45), (.10, -.27), (.03, -.25), (.02, -.27), (.09, -.29)], mat('hl' + farbe, farbe), g, n=28); kugel('hlb', .075, mat('schirmglut', '#ffc35a', 'glueh', 1.25), g, (0, 0, -.43), linie=0, n=16); return g
IX = 1200
def imsack():
    """Im Knochensack: enge Stoffhöhle, Knochenhaufen, oben die verschnürte Öffnung mit etwas Licht."""
    c = samml('ImSack'); ST = mat('sackinnen', '#6f5133', muster='x', f2='#5c4128', sk=2.6, schatten=False, innen=True); o = kugel('sackwand', (2.3, 2.3, 2.5), ST, None, (IX, 0, 1.55), linie=0, n=40); o.data.flip_normals()
    K = mat('knochen', '#ece2c4'); KD = mat('knochen2', '#cdbf98'); DK = mat('dunkel', '#0b0810', schatten=False); kugel('haufen', (2.1, 2.1, .55), mat('sackboden', '#8a6a44'), None, (IX, 0, -.25), linie=.01, n=40); random.seed(9)
    for i in range(46):
        w, r = random.uniform(0, 6.28), random.uniform(.55, 1.75); x, y = r * math.cos(w), r * math.sin(w); z = .33 - .11 * r * r + random.uniform(0, .08); l = random.uniform(.16, .34); d = V((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-.25, .5))).normalized() * l; p = V((IX + x, y, z)); M_ = K if i % 3 else KD; rohr('ik', [p - d, p, p + d], .030, M_, None, linie=.007, radien=[1.1, .8, 1.1]); [kugel('ikk', .042, M_, None, p + d * q + V((0, j * .026, 0)), linie=.006, n=10) for q in (-1, 1) for j in (-1, 1)]
    for x, y, z, g, d in ((-.95, .25, .42, 1., 25), (1.05, .45, .40, 1.15, -30), (.75, -1.0, .30, .85, -10)):
        s = leer('isch', None, (IX + x, y, z), (0, 8, d)); s.scale = (g,) * 3; kugel('is', (.17, .17, .18), K, s, n=24); kugel('ij', (.10, .11, .08), K, s, (0, -.05, -.15), n=18); [kugel('ih', (.048, .03, .054), DK, s, (q * .065, -.148, .01), linie=0, n=14) for q in (-1, 1)]; kugel('in', (.018, .014, .028), DK, s, (0, -.172, -.055), linie=0, n=10)
    kugel('loch', (.42, .42, .05), mat('sackloch', '#ffd9a0', 'glueh', 1.25), None, (IX, .15, 3.78), linie=0, n=28); punkt((IX, -.6, 2.6), '#ffb968', 60); punkt((IX, -1.6, 1.3), '#ff9d55', 18); return c
def kueche():
    c = samml('Kueche'); GLOB['klampe'] = haengelampe(-.1, -1.0, 3.1, '#2f8377'); WX = mat('kueche_x', '#d9a24a', muster='x', f2='#e0ac56', sk=1.6, schatten=False, innen=True); WY = mat('kueche_y', '#d9a24a', muster='y', f2='#e0ac56', sk=1.6, schatten=False, innen=True); RA = mat('rahmen', '#e9d9b6'); HZ = mat('holz', '#a8642f'); GR = mat('kuechengruen', '#2f8377'); PL = mat('platte', '#f0e6cf')
    for i in range(-5, 24):
        for j in range(18): quader('fl', (.5, .5, .02), mat('fliese%d' % ((i + j) % 2), ('#c8493a', '#f1e3c4')[(i + j) % 2]), None, (-2.75 + .5 * i, -.25 - .5 * j, -.012), rund=0, linie=0)
    wandloch('kw', (-2.5, 0, 0), (5, 0, 0), 3.1, WX); wandloch('kv', (2.5, -4, 0), (-5, 0, 0), 3.1, WX); wandloch('kr', (2.5, 0, 0), (0, -4, 0), 3.1, WY); wandloch('kl', (-2.5, -4, 0), (0, 4, 0), 3.1, WY, [(1.6, 2.65, 0, 2.12)]); flaeche('kd', (-9, 0, 3.1), (22, 0, 0), (0, -18, 0), mat('decke', '#d9cfae', schatten=False, innen=True)); tuerrahmen((-2.48, -1.875, 0), 90)
    FL = mat('flurwand', '#5b4a86', schatten=False); quader('kfl', (.05, 3, 3.1), FL, None, (-4.3, -1.9, 1.5), rund=0, linie=0); quader('kfb', (1.8, 3, .02), mat('flurboden', '#7a452b'), None, (-3.4, -1.9, -.01), rund=0, linie=0); bild((-4.25, -1.9, 1.7), 90, .55, .7, '#e8c04a', '#b93c2c'); punkt((-3.2, -1.9, 2.3), '#ffb45a', 14)
    for x in (-1.95, -1.25, -.55): quader('us', (.68, .6, .82), GR, None, (x, -.32, .45), rund=.015); quader('uf', (.52, .03, .6), mat('kuechengruen2', '#27705f'), None, (x, -.63, .45), rund=.02, linie=.006); kugel('ug', .025, mat('gold', '#f5b81f'), None, (x + .2, -.66, .62), linie=.005, n=10)
    quader('ap', (2.12, .66, .06), PL, None, (-1.25, -.33, .89), rund=.015); quader('spuele', (.5, .36, .02), mat('stahl', '#9fb0bd'), None, (-1.25, -.34, .925), rund=.01, linie=.006); rohr('hahn', [(-1.25, -.1, .92), (-1.25, -.1, 1.3), (-1.25, -.34, 1.3), (-1.25, -.34, 1.18)], .022, mat('stahl', ''), None)
    quader('bord', (1.3, .3, .05), HZ, None, (-1.5, -.17, 2.22), rund=.01); [quader('bh', (.05, .22, .18), HZ, None, (x, -.13, 2.12), rund=.01) for x in (-2.0, -1.0)]; [drehform('dose', [(.02, 0), (.075, 0), (.075, .2), (.055, .23), (.02, .23)], mat('dose%d' % i, f), None, (x, -.17, 2.245), n=18) for i, (x, f) in enumerate(((-2.02, '#3b82b5'), (-1.83, '#e8c04a'), (-1.64, '#b8413a')))]
    quader('kfenster', (.9, .05, .8), mat('nachtglas', '#22306a', 'glueh', 1.), None, (-1.45, -.01, 1.52), rund=0, linie=0); [quader('kfr', g, RA, None, o, rund=.01) for g, o in (((1.04, .1, .08), (-1.45, -.03, 1.93)), ((1.04, .1, .08), (-1.45, -.03, 1.11)), ((.08, .1, .85), (-1.94, -.03, 1.52)), ((.08, .1, .85), (-.96, -.03, 1.52)), ((.05, .08, .8), (-1.45, -.03, 1.52)))]; kugel('kmond', (.09, .01, .09), mat('mondglut', '#fff0c2', 'glueh', 1.12), None, (-1.24, -.045, 1.72), linie=0, n=20)
    # Kühlschrank: Korpus offen nach vorn, Tür mit Angel rechts
    KS = mat('kuehl', '#e2724a'); KI = mat('kuehlinnen', '#dff1ff', 'glueh', .95); X0, X1, Y = .30, 1.16, -.74; [quader('ks', g, KS, None, o, rund=.02) for g, o in (((.05, .72, 1.9), (X0, -.38, .97)), ((.05, .72, 1.9), (X1, -.38, .97)), ((.9, .72, .05), (.73, -.38, 1.92)), ((.9, .72, .10), (.73, -.38, .05)))]; quader('kir', (.82, .03, 1.8), KI, None, (.73, -.05, .98), rund=0, linie=0); [quader('kboden' if z < 1 else 'koben', (.80, .5, .02), mat('glas', '#a8cfe6'), None, (.73, -.32, z), rund=0, linie=.005) for z in (.55, .95, 1.35)]
    drehform('milch', [(.02, 0), (.06, 0), (.06, .2), (.03, .26), (.03, .32), (.02, .32)], mat('weiss', '#f4f1ea'), None, (.47, -.5, .96), n=18); quader('saft', (.11, .11, .24), mat('saft', '#f08a24'), None, (.98, -.48, 1.08), rund=.01); quader('kaese', (.2, .14, .1), mat('kaese', '#f5c83c'), None, (.52, -.5, 1.42), rund=.01); kugel('tomate', .06, mat('tomate', '#d4322c'), None, (.95, -.5, 1.42), n=16); kugel('tomate', .06, mat('tomate', ''), None, (.84, -.46, 1.42), n=16); drehform('schuessel', [(.05, 0), (.13, .09), (.12, .1), (.05, .02)], mat('vase', '#3b82b5'), None, (.72, -.42, .57), n=20)
    T = GLOB['ktuer'] = leer('ktuer', None, (X1 + .02, Y, 0)); quader('kt', (.9, .07, 1.9), KS, T, (-.45, -.03, .97), rund=.03); quader('kg', (.04, .06, .5), mat('stahl', '#9fb0bd'), T, (-.80, -.09, 1.1), rund=.015); quader('kti', (.78, .03, 1.7), mat('kuehltuer', '#eaf4fb'), T, (-.45, .02, .97), rund=.02, linie=.005); quader('zettel', (.2, .01, .24), mat('papier', '#f0c531'), T, (-.35, -.07, 1.35), rund=0, linie=.005, rot=(0, 5, 0)); GLOB['kuehllicht'] = punkt((.73, -.9, 1.3), '#cfe8ff', 24)
    quader('tisch', (1.1, .8, .06), HZ, None, (1.75, -3.1, .74), rund=.03); [quader('tb', (.07, .07, .72), HZ, None, (1.75 + u, -3.1 + v, .36), rund=.01) for u in (-.45, .45) for v in (-.3, .3)]; return c
def kinderzimmer():
    c = samml('Kinderzimmer'); haengelampe(.35, -1.1, 3.1, '#e8a13a'); WX = mat('kind_x', '#3f6d9c', muster='x', f2='#4a7bac', sk=1.2, schatten=False, innen=True); WY = mat('kind_y', '#3f6d9c', muster='y', f2='#4a7bac', sk=1.2, schatten=False, innen=True); RA = mat('rahmen', '#e9d9b6'); HZ = mat('holz', '#a8642f')
    quader('zb', (9, 9, .1), mat('zdielen', '#a7683c', muster='dielen', f2='#54301a', sk=1.5), None, (0, -4.4, -.05), rund=0, linie=0); wandloch('zw', (-2.5, 0, 0), (5, 0, 0), 3.1, WX); wandloch('zv', (2.5, -4, 0), (-5, 0, 0), 3.1, WX); wandloch('zr', (2.5, 0, 0), (0, -4, 0), 3.1, WY, [(1.3, 2.35, 0, 2.12)]); wandloch('zl', (-2.5, -4, 0), (0, 4, 0), 3.1, WY); flaeche('zd', (-7, 0, 3.1), (14, 0, 0), (0, -11, 0), mat('decke', '#d9cfae', schatten=False, innen=True)); tuerrahmen((2.48, -1.825, 0), 90); GLOB['ztuer'] = tuerblatt((2.46, -2.33, 0), 90, 1.0, 2.08, '#3f8f86')
    quader('zfl', (.05, 3, 3.1), mat('flurwand', '#5b4a86', schatten=False), None, (4.2, -1.8, 1.5), rund=0, linie=0); quader('zfb', (1.7, 3, .02), mat('flurboden', '#7a452b'), None, (3.35, -1.8, -.01), rund=0, linie=0); punkt((3.3, -1.8, 2.2), '#ffb45a', 16)
    drehform('zt', [(.02, 0), (1.15, 0), (1.15, .02), (.02, .022)], mat('zteppich', '#d88a2e'), None, (.3, -2.1, 0), n=40); drehform('zt2', [(.55, 0), (.68, 0), (.68, .026), (.55, .026)], mat('zteppich2', '#f0d9a0'), None, (.3, -2.1, 0), n=40, linie=0)
    B = GLOB['bett'] = leer('bett', None, (-.95, -.85, 0)); quader('bm', (2.5, 1.15, .22), mat('weiss', '#f4f1ea'), B, (0, 0, .93), rund=.06); quader('bd', (1.75, 1.22, .26), mat('decke_b', '#b8413a'), B, (.35, -.02, .98), rund=.08); quader('bk', (.55, .8, .2), mat('kissen', '#f0e6cf'), B, (-.9, 0, 1.10), rund=.09); quader('br', (2.6, 1.2, .10), HZ, B, (0, 0, .79), rund=.02); [quader('bs', (.1, 1.24, h), HZ, B, (x, 0, h / 2), rund=.03) for x, h in ((-1.3, 1.45), (1.3, 1.15))]
    quader('zfenster', (1.0, .05, 1.0), mat('nachtglas', '#22306a', 'glueh', 1.), None, (1.25, -.01, 1.85), rund=0, linie=0); [quader('zfr', g, RA, None, o, rund=.01) for g, o in (((1.14, .1, .08), (1.25, -.03, 2.37)), ((1.14, .1, .08), (1.25, -.03, 1.33)), ((.08, .1, 1.05), (.72, -.03, 1.85)), ((.08, .1, 1.05), (1.78, -.03, 1.85)), ((.05, .08, 1.0), (1.25, -.03, 1.85)))]; kugel('zmond', (.13, .01, .13), mat('mondglut', '#fff0c2', 'glueh', 1.12), None, (1.5, -.045, 2.08), linie=0, n=24)
    P = leer('zposter', None, (-.2, -.02, 2.2), (0, -3, 0)); quader('pp', (.7, .012, .9), mat('papier', '#f0c531'), P, rund=0, linie=.008); schrift('KEIN', .17, mat('schwarz', '#15121c', schatten=False), P, (0, -.012, .28)); schrift('BOCK', .2, mat('papierrot', '#d4322c'), P, (0, -.012, .08)); kugel('pk', (.16, .01, .14), mat('schwarz', ''), P, (0, -.008, -.2), linie=0)
    quader('schrank', (.95, .6, 2.3), mat('schrank', '#8c5630'), None, (-2.0, -2.9, 1.15), rund=.02, rot=(0, 0, 90)); [quader('sf', (.04, .42, 2.0), mat('schrank2', '#a06a3c'), None, (-1.68, -2.9 + d, 1.15), rund=.02, linie=.006) for d in (-.23, .23)]; kugel('ball', .17, mat('ball', '#f08a24'), None, (1.4, -3.3, .17)); quader('klotz', (.16, .16, .16), mat('klotz', '#3b82b5'), None, (1.0, -3.0, .08), rund=.015, rot=(0, 0, 25)); quader('klotz', (.16, .16, .16), mat('klotz2', '#e8c04a'), None, (1.15, -2.8, .08), rund=.015, rot=(0, 0, 60))
    N = leer('zlampe', None, (.75, -.35, 0)); quader('nt', (.5, .42, .55), HZ, N, (0, 0, .28), rund=.02); drehform('nl', [(.02, .55), (.07, .55), (.02, .6), (.02, .75)], mat('gold', '#f5b81f'), N, n=16); drehform('ns', [(.15, .74), (.165, .74), (.09, .96), (.08, .96)], mat('schirmglut', '#ffc35a', 'glueh', 1.25), N, n=24, linie=.008); punkt((.75, -.9, 1.1), '#ffb257', 20); return c
# ------------------------------------------------------------------ Legenden-Welt: Llanos bei Nacht, Rancho, Stube, Fluchbaum, Grat, Palmenhain (Folge 06)
def grasfeld(cx, cy, b, n, h, ma, zf=None, frei=None):
    """Ein Büschelfeld als ein Objekt. frei(x, y) = True hält Stellen offen (Weg, Lager)."""
    vs, fs = [], []
    for _ in range(n):
        x, y = cx + random.uniform(-b, b) / 2, cy + random.uniform(-b, b) / 2
        if frei and frei(x, y): continue
        z = zf(x, y) if zf else 0
        for k in range(6): w = random.uniform(0, 6.28); l = h * random.uniform(.55, 1.15); d = random.uniform(.1, .45) * l; br = .035 + .02 * h; i = len(vs); ex, ey = math.cos(w), math.sin(w); ox, oy = x + ex * .06, y + ey * .06; vs += [(ox - ey * br, oy + ex * br, z), (ox + ey * br, oy - ex * br, z), (ox + ex * d, oy + ey * d, z + l)]; fs.append((i, i + 1, i + 2))
    return obj('gras', netz('gras', vs, fs, [ma], glatt=False), None, linie=0) if fs else None
def scheibe(ort, r, farbe, staerke=1.12, krater=True):
    m = leer('mondscheibe', None, ort); kugel('ms', r, mat('mond' + farbe, farbe, 'glueh', staerke), m, linie=0, n=56)
    if krater: [kugel('mk', (q * r, q * r * .30, q * r), mat('mkr' + farbe, farbe, 'glueh', staerke * .88), m, V((x, -math.sqrt(max(.05, 1 - x * x - z * z)), z)) * r, linie=0, n=24, rot=[w / RAD for w in V((x, -math.sqrt(max(.05, 1 - x * x - z * z)), z)).to_track_quat('-Y', 'Z').to_euler()]) for x, z, q in ((-.3, .27, .17), (.27, -.2, .22), (.19, .48, .11), (-.4, -.35, .12))]
    return m
def palme(x, y, h=3.4, s=1., neig=.3, farbe='#2d5a45'):
    g = leer('palme', None, (x, y, 0)); g.rotation_euler = (0, 0, random.uniform(0, 6.28)); rohr('pstamm', [(0, 0, 0), (neig * .3, 0, h * .4), (neig, 0, h * .8), (neig * 1.2, 0, h)], .10 * s, mat('pstamm', '#5a4436'), g, radien=[1.4, 1, .85, .9], linie=.02); vs, fs = [], []; T = V((neig * 1.2, 0, h))
    for k in range(13):
        w = k * 2.4; st = .55 - .9 * (k / 13); L = s * random.uniform(1.0, 1.35); e = V((math.cos(w), math.sin(w), 0)); q = V((-e.y, e.x, 0)); i = len(vs)
        for j in range(7): u = j / 6; p = T + e * L * u + V((0, 0, L * (st * u - .95 * u * u))); b = .17 * s * math.sin(math.pi * min(1, .12 + u * .88)) ** .7 * (1 - .5 * u); vs += [tuple(p - q * b - V((0, 0, .06 * s))), tuple(p + V((0, 0, .02))), tuple(p + q * b - V((0, 0, .06 * s)))]
        for j in range(6): a = i + j * 3; fs += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    obj('pblatt', netz('pblatt', vs, fs, [mat('pb' + farbe, farbe)], glatt=False), g, linie=.016); return g
def ast(p, d, l, r, n, ma, g):
    """Kahler Baum: Ast mit Verzweigungen."""
    q = p + d * l * .5 + V((random.uniform(-.1, .1), 0, .04)) * l; e = p + d * l; rohr('ast', [p, q, e], r, ma, g, radien=[1, .82, .62], linie=.016, aufl=5)
    if n:
        for k in range(2 + (n > 2)): a = (k - .5 * (1 + (n > 2))) * random.uniform(.75, 1.05); dd = V((d.x * math.cos(a) + d.z * math.sin(a), d.y + random.uniform(-.35, .35), d.z * math.cos(a) - d.x * math.sin(a) + .10)).normalized(); ast(e, dd, l * random.uniform(.62, .8), r * .60, n - 1, ma, g)
def flamme(ort, s=1., e=None, licht=30, n='feuer'):
    g = leer(n, e, ort); g.scale = (s,) * 3; F = []
    for k, (r, h, f, st) in enumerate(((.20, .62, '#ff6a1f', 1.15), (.155, .50, '#ffab2e', 1.35), (.10, .33, '#fff0a8', 1.6))):
        for j, (x, y, q) in enumerate(((0, 0, 1), (.13, .02, .62), (-.13, -.01, .70))): F.append(drehform('fl', [(.02, 0), (r * .8, .05 * h), (r, .22 * h), (r * .62, .58 * h), (.02, h)], mat('flamme%d' % k, f, 'glueh', st), g, (x, y - .11 * k, 0), n=14, linie=0)); F[-1]['q'] = q
    L = punkt((0, -.15, .55), '#ff9a4a', licht, e=g); L['e'] = licht; GLOB.setdefault('flammen', []).append((g, F, L, s)); return g
def feuer(t, st=1., fk=1.):
    """Alle Feuer flackern lassen. st = Größe des Lagerfeuers (0 = aus)."""
    for i, (g, F, L, s) in enumerate(GLOB.get('flammen', [])):
        q = st if g.name.startswith('feuer') else fk if g.name.startswith('fackelflamme') else 1.
        for k, o in enumerate(F): w = t * 9 + k * 1.9 + i; o.scale = (o['q'] * (1 + .10 * math.sin(w * 1.3)), o['q'], o['q'] * (1 + .20 * math.sin(w) + .12 * math.sin(w * 2.3))); o.rotation_euler = (0, .10 * math.sin(w * .7), 0); o.hide_render = q < .03
        g.scale = (s * max(.02, q) ** .6,) * 3; L.data.energy = L['e'] * q * (1 + .12 * math.sin(t * 13) + .08 * math.sin(t * 21)) 
def llanos():
    """Nächtliche Ebene: Lagerfeuer mit Baumstamm, Weg zum Horizont, Zaun mit Lücke, großer Baum, Palmen. Kamera darf rundherum."""
    c = samml('Llanos'); random.seed(6); weg_x = lambda y: -.35 + .9 * math.sin(y * .16) * min(1, max(0, y) / 6)
    HZ = mat('stammholz', '#5d4030'); ST = mat('stein', '#77737f')
    for k in range(9): w = k * .698; kugel('fstein', (.11, .09, .075), ST, None, (.42 * math.cos(w), -1.2 + .40 * math.sin(w), .04), rot=(0, 0, k * 40), n=14)
    for w in (20, 80, 140): a = w * RAD; rohr('scheit', [(-.33 * math.cos(a), -1.2 - .33 * math.sin(a), .05), (.33 * math.cos(a), -1.2 + .33 * math.sin(a), .12)], .05, HZ, None, ordnung=2)
    kugel('asche', (.34, .32, .05), mat('asche', '#2b2630'), None, (0, -1.2, .0), linie=0, n=24); GLOB['lager'] = flamme((0, -1.2, .06), 1.05, licht=46); g = leer('sitzstamm', None, (1.38, -.80, .23), (0, 0, 78)); rohr('stammq', [(-.62, 0, 0), (.62, 0, 0)], .23, HZ, g, ordnung=2, linie=.014); [drehform('schnitt', [(.02, 0), (.20, 0), (.20, .01), (.02, .012)], mat('schnitt', '#c99b66'), g, (x * .625, 0, 0), rot=(0, x * 90, 0), n=24, linie=0) for x in (-1, 1)]
    GLOB['grp'] = 'B'; quader('boden', (260, 260, .1), mat('steppe', '#4a6a4b'), None, (0, 40, -.07), rund=0, linie=0); vs, fs = [], []; n = 40
    for k in range(n + 1): y = -1 + k * 1.6; b = .85; vs += [(weg_x(y) - b, y, -.005), (weg_x(y) + b, y, -.005)]
    obj('weg', netz('weg', vs, [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n)], [mat('erdweg', '#9a866a')]), None, linie=0); drehform('lagerplatz', [(.02, -.002), (2.5, -.002), (2.5, -.001), (.02, .0)], mat('erdplatz', '#8c775c'), None, (.3, -1.1, 0), n=40, linie=0)
    G = mat('grashalm', '#5f8a52'); G2 = mat('grashalm2', '#3f6a4a'); frei = lambda x, y: abs(x - weg_x(y)) < 1.0 and y > -1 or math.hypot(x - .3, y + 1.1) < 2.6
    for i in range(-7, 8):
        for j in range(-6, 10):
            x, y = i * 3.2, j * 3.2; r = math.hypot(x, y + 1.1)
            if r < 24: grasfeld(x, y, 3.3, 34 if r < 12 else 18, .42 if r < 7 else .62, G if (i + j) % 2 else G2, frei=frei)
    for j in range(5): grasfeld(-16 + 8 * j, 34, 9, 130, .9, G2, frei=frei)
    grasfeld(.3, -1.1, 6.4, 46, .17, G, frei=lambda x, y: math.hypot(x - .3, y + 1.1) < 1.9)
    Z = mat('pfosten', '#7a6350')
    for x in (-7.4, -5.6, -3.8, -2.0, 1.5, 3.3, 5.1, 6.9): quader('zpf', (.13, .12, 1.15), Z, None, (x, 5.6 + .1 * math.sin(x), .55), rot=(0, 3 * math.sin(x * 3), 0), rund=.02, linie=.012)
    for a, b in ((-7.5, -1.95), (1.45, 7.0)): [rohr('draht', [(a, 5.6, z), ((a + b) / 2, 5.6, z - .05), (b, 5.6, z)], .022, Z, None, linie=.008) for z in (.45, .88)]
    BA = mat('baumstamm', '#4f3a33'); LA = mat('laub', '#2f5b41'); T = leer('grosserbaum', None, (-4.3, 9.0, 0)); rohr('bst', [(0, 0, -.1), (.15, 0, 1.2), (-.1, 0, 2.6)], .42, BA, T, radien=[1.5, .9, .8], linie=.03)
    for dx, dz, r in ((-2.2, 1.9, .6), (-.7, 2.5, .6), (1.0, 2.5, .6), (2.4, 1.7, .55)): rohr('bas', [(-.1, 0, 2.4), (dx * .5, 0, 2.5 + dz * .5), (dx, 0, 2.5 + dz)], .18, BA, T, radien=[1.2, .8, .5], linie=.02); kugel('blatt', (1.5, 1.3, .62), LA, T, (dx, 0, 2.7 + dz), linie=.04, n=26)
    for x, y, h in ((6.5, 15, 4.4), (8.2, 17, 3.6), (-10, 19, 4.6), (12, 26, 5), (-13.5, 27, 4.4), (4.2, 30, 4.4), (-7, -16, 4.2), (9, -18, 4.6)): palme(x, y, h, 1.35)
    for x, y, a, b in ((0, 120, 90, 2.6), (-60, 110, 40, 5), (55, 115, 46, 4.4), (0, -120, 120, 4), (-120, 0, 30, 5), (120, 0, 30, 5)): kugel('ferne', (a, 12, b), mat('ferne', '#35554e'), None, (x, y, -.4), linie=.05, n=36)
    GLOB['mondl'] = scheibe((17, 128, 40), 9.5, '#fff0c2'); GLOB['grp'] = 'A'; return c
def rancho(alt=False):
    """Vergangenheit, Abendrot: Lehmhaus mit Palmdach, davor der Stuhl des Sohnes. alt=True: dasselbe Haus heute, verfallen, mit Grabkreuz."""
    c = samml('Ruine' if alt else 'Rancho'); random.seed(8); GLOB['grp'] = 'B'; quader('rb', (240, 240, .1), mat('rerde', '#a9713f'), None, (0, 40, -.06), rund=0, linie=0); L = mat('lehm', '#d09a63'); HZ = mat('rholz', '#6b4329'); D = mat('palmdach', '#8a6a3c'); g = leer('hutte', None, (1.7, 2.6, 0), (0, 0, -8)); quader('hw', (4.6, 3.0, 2.3), L, g, (0, 0, 1.15), rund=.06, linie=.02); form('hdach', [(-3.0, 2.05), (0, 3.9), (3.0, 2.05), (2.75, 1.95), (0, 3.55), (-2.75, 1.95)], 4.2, D, g, (0, -.3, 0), linie=.025); form('hgiebel', [(-2.3, 2.2), (0, 3.6), (2.3, 2.2)], 2.9, L, g, linie=0)
    for i in range(23):
        if alt and i in (4, 5, 6, 11, 15, 16, 20): continue
        x = -2.9 + i * .264; z = 3.9 - abs(x) * .615; rohr('hhalm', [(x, -2.42, z), (x + .02, -2.52, z - .22), (x - .03, -2.46, z - .46)], .07, D, g, radien=[1, .9, .2], linie=.008)
    quader('htuer', (.95, .1, 1.85), mat('rtuer', '#3b2018'), g, (.55, -1.52, .92), rund=.02, linie=.015); quader('hfen', (.8, .1, .7), mat('rfensteralt', '#0d0a18', 'glueh', 1.) if alt else mat('rfenster', '#ffb84d', 'glueh', 1.35), g, (-1.2, -1.53, 1.35), rund=0, linie=0); [quader('hfr', q, HZ, g, o, rund=.01) for q, o in (((.95, .14, .09), (-1.2, -1.54, 1.72)), ((.95, .14, .09), (-1.2, -1.54, .98)), ((.07, .14, .75), (-1.2, -1.54, 1.35)))]; [rohr('hpf', [(x, -2.25, 0), (x, -2.25, 2.1)], .07, HZ, g, ordnung=2, linie=.012) for x in (-2.5, 2.5)]
    if alt:
        [quader('hbrett', (1.15, .05, .16), HZ, g, (-1.2, -1.60, z), rot=(0, w, 0), rund=.01) for z, w in ((1.55, 14), (1.20, -11))]; quader('hriss', (.9, .04, 1.9), mat('rtuernacht', '#07050f', 'glueh', 1.), g, (.55, -1.58, .95), rund=0, linie=0); form('dloch', [(-1.9, 2.75), (-1.3, 3.12), (-.9, 2.95), (-1.1, 2.62), (-1.6, 2.50)], .05, mat('rtuernacht', ''), g, (0, -2.46, 0), linie=.012)
        k = leer('kreuz', None, (-1.35, -.75, 0), (0, 7, 14)); quader('kr1', (.10, .09, 1.25), HZ, k, (0, 0, .6), rund=.015); quader('kr2', (.66, .08, .10), HZ, k, (0, 0, .88), rund=.015); kugel('grab', (.34, .75, .13), mat('graberde', '#6a4a33'), None, (-1.2, -1.45, 0), n=24); [kugel('grabst', (.10, .09, .08), mat('stein', '#77737f'), None, (-1.2 + .42 * math.cos(w * .8), -1.45 + .85 * math.sin(w * .8), .03), n=12) for w in range(8)]
        q = leer('altzaun', None, (3.9, -.4, 0)); [quader('az', (.11, .10, 1.0), HZ, q, (x, 0, .45), rot=(w, w * .6, 0), rund=.015) for x, w in ((0, 9), (.9, -14), (1.8, 5))]; rohr('ad', [(0, 0, .75), (.9, 0, .55), (1.8, 0, .70)], .02, HZ, q, linie=.006); grasfeld(1.9, .2, 3.0, 26, .6, mat('grashalm', '#5f8a52'), frei=lambda x, y: 1.2 < x < 3.0 and y < .8); grasfeld(-3.2, .6, 3.2, 30, .7, mat('grashalm2', '#3f6a4a'))
    for x, y, h in ((-5.5, 8, 4.6), (-7, 9.5, 3.8), (7.5, 9, 4.8), (-12, 22, 5), (12, 24, 5.4)): palme(x, y, h, 1.4, farbe='#5a5a36')
    GR = mat('grashalm', '#5f8a52') if alt else mat('dgras', '#b98a45')
    for i in range(-6, 7):
        for j in range(-1, 6):
            x, y = i * 3.2, 3 + j * 3.2
            if not (-1.6 < x < 5.4 and y < 6): grasfeld(x, y, 3.2, 20, .5, GR)
    grasfeld(0, -2, 7, 26, .15, GR); [kugel('rhuegel', (a, 14, b), mat('rhuegel', '#8a4a3a'), None, (x, y, -.5), linie=.06, n=36) for x, y, a, b in ((-40, 100, 50, 7), (35, 110, 60, 9))]; scheibe((-16, 120, 30), 10, '#fff0c2') if alt else scheibe((-16, 120, 15), 15, '#ffb057', 1.2, False); GLOB['grp'] = 'A'
    if alt: return c
    HA = mat('stuhlholz', '#7c4a2a'); g = GLOB['stuhl'] = leer('stuhl', None, (0, 0, 0)); quader('ssitz', (.62, .56, .07), HA, g, (0, 0, .44), rund=.02); [quader('sb', (.07, .07, .44), HA, g, (x, y, .22), rund=.01) for x in (-.26, .26) for y in (-.23, .23)]; [quader('sl', (.07, .07, 1.0), HA, g, (x, .25, .92), rund=.015) for x in (-.26, .26)]; [quader('sq', (.50, .04, .10), HA, g, (0, .25, z), rund=.01) for z in (.72, .98, 1.26)]; [quader('sarml', (.07, .5, .06), HA, g, (x, 0, .72), rund=.015) for x in (-.30, .30)]; return c
def stube(alt=False):
    """Vergangenheit, innen: karge Lehmstube mit Tisch, Herdglut, Tür in die Nacht. Wände in Lichtgruppe B, damit davor Schattenrisse möglich sind."""
    c = samml('Altstube' if alt else 'Stube'); GLOB['grp'] = 'B'; W = 2.7; WX = mat('lehmx', '#c98a52', muster='z', f2='#bd7e48', sk=.5, schatten=False, innen=True); BD = mat('lehmboden', '#8a5534'); quader('stb', (16, 14, .1), BD, None, (0, -4, -.055), rund=0, linie=0); wandloch('stw', (-W, 0, 0), (2 * W, 0, 0), 2.7, WX, [(3.55, 4.55, 0, 2.05)]); wandloch('stv', (W, -4.2, 0), (-2 * W, 0, 0), 2.7, WX); wandloch('str', (W, 0, 0), (0, -4.2, 0), 2.7, WX); wandloch('stl', (-W, -4.2, 0), (0, 4.2, 0), 2.7, WX); flaeche('std', (-9, 0, 2.7), (22, 0, 0), (0, -18, 0), mat('lehmdecke', '#6b4028', schatten=False, innen=True))
    if alt: WX = None
    quader('nacht', (1.6, .05, 2.4), mat('tuernacht', '#1c0f2a', 'glueh', 1.), None, (1.35, .9, 1.1), rund=0, linie=0); GLOB['grp'] = 'A'; HZ = mat('stubenholz', '#6a3f26'); tuerrahmen((1.35, -.02, 0), 0, 1.0, 2.05, HZ); [rohr('balken', [(x, .0, 2.62), (x, -4.2, 2.62)], .08, HZ, None, ordnung=2) for x in (-1.9, 0, 1.9)]
    if alt:                                                        # heute: Tür in der Angel, umgekippter Tisch, Spinnweben, Dreck
        T = GLOB['altblatt'] = leer('altblatt', None, (.86, -.04, 0)); quader('abl', (.97, .06, 1.98), HZ, T, (.49, 0, 1.0), rund=.012); [quader('abq', (.85, .09, .11), HZ, T, (.49, -.01, z), rund=.01) for z in (.4, 1.55)]; kugel('abk', .04, mat('eisen', '#2b2f3f'), T, (.88, -.07, 1.0), n=12)
        g = leer('alttisch', None, (2.15, -2.0, .0), (0, -62, -24)); quader('et2', (1.4, .8, .08), HZ, g, (-.1, 0, .62), rund=.02); [quader('eb2', (.09, .09, .62), HZ, g, (x, y, .30), rund=.015) for x in (-.65, .45) for y in (-.3, .3)]; W2 = mat('webe', '#c9cfe6', schatten=False); random.seed(2)
        for X, Y, Z, sx in ((-2.66, -.05, 2.66, 1), (2.66, -.05, 2.66, -1)):
            P_ = [V((X + sx * .95 * math.cos(w), Y - .02, Z - .95 * math.sin(w))) for w in (.05, .45, .85, 1.2, 1.5)]; [rohr('faden', [(X, Y, Z), p], .006, W2, None, ordnung=2, linie=0) for p in P_]; [rohr('faden', [V((X, Y, Z)).lerp(p, q) for p in P_], .005, W2, None, linie=0) for q in (.4, .68, .92)]
        [kugel('schutt', (r, r * .8, r * .5), mat('lehmbr', '#a06c42'), None, (x, y, .02), n=10) for x, y, r in ((-2.2, -.4, .16), (-1.9, -.3, .10), (2.2, -2.4, .14), (-2.3, -3.0, .12), (1.9, -3.1, .08))]; quader('herdk', (.5, 1.1, .7), mat('herd', '#7d4c33'), None, (-2.44, -2.6, .35), rund=.05); return c
    g = GLOB['tisch2'] = leer('esstisch', None, (-.85, -1.75, 0)); quader('et', (1.5, .8, .08), HZ, g, (0, 0, .76), rund=.02); [quader('eb', (.09, .09, .72), HZ, g, (x, y, .36), rund=.015) for x in (-.65, .65) for y in (-.3, .3)]; drehform('teller', [(.02, .80), (.13, .80), (.20, .835), (.19, .845), (.12, .815), (.02, .815)], mat('ton', '#b5683f'), g, (0, -.08, 0), n=28); rohr('kerze', [(.48, .1, .80), (.48, .1, .98)], .035, mat('wachs', '#f0e2b8'), g, ordnung=2); GLOB['kerze'] = flamme((.48, .05, .97), .30, g, 14, 'kerzenlicht'); q = leer('hocker', None, (-.85, -.95, 0)); quader('hs', (.55, .45, .07), HZ, q, (0, 0, .44), rund=.02); [quader('hb', (.06, .06, .42), HZ, q, (x, y, .21), rund=.01) for x in (-.2, .2) for y in (-.16, .16)]; [quader('hl', (.06, .05, .95), HZ, q, (x, .22, .9), rund=.01) for x in (-.23, .23)]; quader('hq', (.46, .04, .12), HZ, q, (0, .22, 1.25), rund=.01)
    punkt((-2.2, -1.5, .8), '#ff7a3a', 26); K = mat('herd', '#7d4c33'); quader('herdk', (.5, 1.1, .7), K, None, (-2.44, -2.6, .35), rund=.05); quader('glut2', (.06, .6, .32), mat('herdglut', '#ff7a2a', 'glueh', 1.5), None, (-2.19, -2.6, .34), rund=.03, linie=0); rohr('topf', [(-2.42, -2.6, .72), (-2.42, -2.6, .95)], .19, mat('eisen', '#2b2f3f'), None, ordnung=2); return c
def fluchort():
    """Vergangenheit, Nacht des Fluchs: kahler Baum, Fackeln, roter Himmel."""
    c = samml('Fluchort'); random.seed(21); GLOB['grp'] = 'B'; quader('fb', (240, 240, .1), mat('fluchboden', '#7a4034'), None, (0, 40, -.06), rund=0, linie=0); DG = mat('dornen', '#6a3530')
    for i in range(-6, 7):
        for j in range(0, 6): grasfeld(i * 3.2, 4.4 + j * 3.2, 3.2, 15, .55, DG)
    grasfeld(0, -1, 9, 22, .15, DG); [kugel('fh', (a, 14, b), mat('fhuegel', '#4a1f2c'), None, (x, y, -.5), linie=.06, n=36) for x, y, a, b in ((-45, 100, 55, 10), (40, 110, 60, 7))]; scheibe((-13, 120, 32), 11, '#ff8a5a', 1.1); GLOB['grp'] = 'A'; g = leer('kahl', None, (.9, 2.5, 0)); BM = mat('kahlholz', '#3a2528'); rohr('kstamm', [(0, 0, -.1), (-.12, 0, .8), (.10, 0, 1.7)], .30, BM, g, radien=[1.6, .95, .8], linie=.02)
    for d in ((-.8, 0, .6), (.15, 0, 1), (.85, 0, .55)): ast(V((.08, 0, 1.6)), V(d).normalized(), 1.15, .17, 3, BM, g)
    for x, y in ((-2.5, .9), (3.0, .6)): rohr('fpf', [(x, y, 0), (x + .03, y, 1.5)], .045, mat('stammholz', '#5d4030'), None, ordnung=2); flamme((x + .03, y, 1.48), .75, None, 22, 'fackel')
    [kugel('fels', (r, r * .8, r * .6), mat('fels', '#5b4248'), None, (x, y, .05), n=16) for x, y, r in ((-3.4, 2.4, .6), (3.9, 2.2, .8), (-1.9, 3.3, .35))]; return c
def grat():
    """Schattenspiel: Hügelkamm vor riesigem Mond."""
    c = samml('Grat'); random.seed(3); GLOB['grp'] = 'B'; zf = lambda x, y: -(x * x / 260 + y * y / 46); kugel('kamm', (70, 12, 9.4), mat('kamm', '#2a1830'), None, (0, 0, -9.4), linie=0, n=72); DG = mat('kammgras', '#2a1830', schatten=False)
    for i in range(-6, 7): grasfeld(i * 2.2, .9, 2.2, 15, .38, DG, zf=zf)
    for x, y, h in ((-5.2, 1.6, 4.2), (6.0, 2.0, 5.0), (7.2, 2.6, 3.8)): palme(x, y, h, 1.3, farbe='#2a1830')
    scheibe((1.5, 90, 20), 26, '#ffd79a', 1.1); GLOB['grp'] = 'A'; return c
def hain():
    """Palmenhain am flachen Wasser: Der Maßstab für die übermenschliche Größe."""
    c = samml('Hain'); random.seed(14); GLOB['grp'] = 'B'; quader('hb', (240, 240, .1), mat('sumpf', '#3c5f58'), None, (0, 40, -.09), rund=0, linie=0); W_ = mat('wasser', '#4d7f9a'); drehform('tuempel', [(.02, 0), (1, 0), (1, .001), (.02, .001)], W_, None, (0, -1.2, -.03), n=48, linie=0).scale = (4.2, 1.9, 1); [drehform('glanzl', [(.02, 0), (1, 0), (1, .001), (.02, .001)], mat('wglanz', '#a9d2dc', 'glueh', .9), None, (x, y, -.02), n=24, linie=0).__setattr__('scale', (a, .035, 1)) for x, y, a in ((-1.2, -1.6, .8), (1.3, -.9, .9), (.4, -2.1, .6), (-2.2, -.8, .5))]
    for x, y, h in ((-2.7, 1.5, 3.5), (-4.4, 3.2, 3.9), (2.6, 1.9, 3.7), (4.3, 2.8, 3.3), (5.9, 5, 4), (-6.4, 6, 4), (-1.0, 8, 3.7), (2.4, 9.5, 3.9), (-9, 12, 4.4), (8.5, 12, 4.4)): palme(x, y, h, 1.25)
    G = mat('schilf', '#4f7d58')
    for i in range(-5, 6):
        for j in range(0, 5): grasfeld(i * 3.2, 2.2 + j * 3.2, 3.2, 26, .75, G, frei=lambda x, y: abs(x) < 1.3 and y < 3)
    [kugel('ferne', (a, 12, b), mat('ferne', '#35554e'), None, (x, y, -.4), linie=.05, n=36) for x, y, a, b in ((0, 120, 90, 2.6), (-60, 110, 40, 5), (55, 115, 46, 4.4))]; scheibe((-15, 128, 46), 11, '#fff0c2'); GLOB['grp'] = 'A'; return c
def ruine(): return rancho(True)
def altstube(): return stube(True)
def fackel():
    """Brennender Ast vom Lagerfeuer, Griff = Ursprung."""
    w = leer('fackelhand'); rohr('fst', [(0, 0, -.16), (.01, 0, .12), (-.005, 0, .44)], .026, mat('stammholz', '#5d4030'), w, radien=[.8, 1, 1.25], linie=.006); flamme((0, 0, .42), .42, w, 26, 'fackelflamme'); return w
