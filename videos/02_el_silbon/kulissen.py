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
    c = samml('Wohnzimmer'); W = mat('tapete', '#176069', muster='x', f2='#1f7480', sk=1.35, schatten=False); HZ = mat('holz', '#a8642f'); RA = mat('rahmen', '#e9d9b6'); BO = mat('dielen', '#9a5530', muster='dielen', f2='#4a2412', sk=1.6); quader('boden', (6, 5.2, .1), BO, None, (0, -1.6, -.05), rund=0, linie=0)
    for g, o in (((1.95, .12, 4), (-2.02, 1.0, 2)), ((1.95, .12, 4), (2.02, 1.0, 2)), ((2.1, .12, 1.0), (0, 1.0, .5)), ((2.1, .12, 1.0), (0, 1.0, 3.5))): quader('wand', g, W, None, o, rund=0, linie=0)
    quader('wl', (.1, 5.2, 4), W, None, (-2.5, -1.6, 2), rund=0, linie=0); quader('wr', (.1, 5.2, 4), W, None, (2.5, -1.6, 2), rund=0, linie=0); quader('leiste', (5, .05, .16), RA, None, (0, .92, .08), rund=.01); 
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
    F = GLOB['tv'] = leer('tv', None, (0, -3.6, 0)); GLOB['tvlicht'] = punkt((0, -2.3, 1.0), '#7fb4ff', 22); return c
def zylb(x, y, m): return drehform('fuss', [(.02, 0), (.03, 0), (.045, .16), (.02, .16)], m, None, (x, y, 0), n=12)
def haus(x, y, d, farbe, dach, s=1., an=True):
    h = leer('haus', None, (x, y, 0), (0, 0, d)); h.scale = (s,) * 3; quader('hk', (3.4, 3, 2.6), mat('hw' + farbe, farbe), h, (0, 0, 1.3), rund=.03, linie=.03); form('dach', [(-2.0, 2.5), (0, 4.3), (2.0, 2.5)], 3.5, mat('hd' + dach, dach), h, linie=.03); quader('kamin', (.4, .4, .9), mat('ziegel', '#6e3b35'), h, (.9, .2, 3.7), rund=.02, linie=.03); L = mat('fensteran', '#ffc04a', 'glueh', 1.5); A = mat('fensteraus', '#26344f'); RA = mat('rahmen', '#e9d9b6')
    for k, (u, z) in enumerate(((-.95, 1.5), (.95, 1.5), (0, 3.1))): quader('fr', (.82, .08, .82), RA, h, (u, -1.52, z if k < 2 else 3.15), rund=.01, linie=.018); quader('fg', (.66, .1, .66), L if an and k != 1 else A, h, (u, -1.535, z if k < 2 else 3.15), rund=0, linie=0); quader('fk', (.05, .12, .66), RA, h, (u, -1.54, z if k < 2 else 3.15), rund=0, linie=0); quader('fq', (.66, .12, .05), RA, h, (u, -1.54, z if k < 2 else 3.15), rund=0, linie=0)
    quader('tuer', (.72, .1, 1.5), mat('tuer', '#7c4626'), h, (0, -1.53, .75), rund=.02, linie=.018)
def baum(x, y, s, art=0):
    g = leer('baum', None, (x, y, 0)); g.scale = (s,) * 3; drehform('stamm', [(.02, 0), (.16, 0), (.10, 1.2), (.02, 1.2)], mat('stamm', '#4b3130'), g, n=12, linie=.02); M = mat('tanne', '#1f5a4c'); [drehform('krone', [(.02, z), (r, z - .05), (r * .55, z + .55), (.02, z + 1.15)], M, g, n=14, linie=.025) for z, r in ((.8, 1.0), (1.5, .8), (2.2, .58))]
def laterne(x, y, licht=True):
    g = leer('lat', None, (x, y, 0)); I = mat('eisen', '#2b2f3f'); drehform('pf', [(.02, 0), (.11, 0), (.09, .2), (.04, .3), (.035, 2.7), (.02, 2.7)], I, g, n=12, linie=.015); drehform('lg', [(.02, 2.68), (.12, 2.7), (.19, 3.05), (.02, 3.05)], mat('latglut', '#ffcf6b', 'glueh', 2.4), g, n=8, linie=.015); drehform('ld', [(.02, 3.05), (.25, 3.05), (.03, 3.3), (.02, 3.3)], I, g, n=8, linie=.015)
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
    c = samml('Schule'); W = mat('swand', '#e7cf97', schatten=False); HZ = mat('holz', '#a8642f'); quader('sb', (9, 8, .1), mat('sboden', '#b98a5a', muster='dielen', f2='#7c5530', sk=1.1), None, (SX, -2, -.05), rund=0, linie=0); quader('sw', (9, .1, 5.5), W, None, (SX, 1.6, 2.75), rund=0, linie=0); quader('su', (9, .06, 1.0), mat('ssockel', '#5f9a8f'), None, (SX, 1.54, .5), rund=0, linie=.01); quader('sl', (.1, 8, 5.5), W, None, (SX - 3.4, -2, 2.75), rund=0, linie=0); quader('sr', (.1, 8, 5.5), W, None, (SX + 3.4, -2, 2.75), rund=0, linie=0)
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
