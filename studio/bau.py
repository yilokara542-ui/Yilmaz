"""Cel-Look-Baukasten für Blender: Material mit harter Schattenkante, Tintenlinie, Grundformen, IK-Arme, gezeichneter Mund."""
import bpy, math, random
from mathutils import Vector as V, Matrix, Euler
RAD = math.pi / 180
MAT, TINTE, GLOB = {}, [], {}
def lin(h):
    h = h.lstrip('#'); return tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
def gruppe(G_):
    g = bpy.data.node_groups.new('Ton' + G_, 'ShaderNodeTree'); g.interface.new_socket('Farbe', in_out='INPUT', socket_type='NodeSocketColor'); g.interface.new_socket('Shader', in_out='OUTPUT', socket_type='NodeSocketShader'); N, L = g.nodes, g.links
    i, o = N.new('NodeGroupInput'), N.new('NodeGroupOutput'); d = N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (1, 1, 1, 1); r = N.new('ShaderNodeShaderToRGB'); L.new(d.outputs[0], r.inputs[0])
    b = N.new('ShaderNodeRGBToBW'); L.new(r.outputs[0], b.inputs[0]); c = N.new('ShaderNodeValToRGB'); L.new(b.outputs[0], c.inputs[0]); cr = c.color_ramp; cr.elements[0].position = .16; cr.elements[0].color = (0, 0, 0, 1); cr.elements[1].position = .21; cr.elements[1].color = (.78, .78, .78, 1); q = cr.elements.new(.95); q.color = (1, 1, 1, 1)
    sh, li, ri = N.new('ShaderNodeRGB'), N.new('ShaderNodeRGB'), N.new('ShaderNodeRGB'); GLOB.update({'schatten' + G_: sh.outputs[0], 'licht' + G_: li.outputs[0], 'rand' + G_: ri.outputs[0]})
    m = N.new('ShaderNodeMixRGB'); L.new(c.outputs[0], m.inputs[0]); L.new(sh.outputs[0], m.inputs[1]); L.new(li.outputs[0], m.inputs[2]); x = N.new('ShaderNodeMixRGB'); x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L.new(i.outputs[0], x.inputs[1]); L.new(m.outputs[0], x.inputs[2])
    w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .32; gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .62; L.new(w.outputs[1], gt.inputs[0]); nz = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(nz.outputs['Normal'], sp.inputs[0]); up = N.new('ShaderNodeMath'); up.operation = 'GREATER_THAN'; up.inputs[1].default_value = .05; L.new(sp.outputs[2], up.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(gt.outputs[0], mu.inputs[0]); L.new(up.outputs[0], mu.inputs[1])
    a = N.new('ShaderNodeMixRGB'); a.blend_type = 'ADD'; L.new(mu.outputs[0], a.inputs[0]); L.new(x.outputs[0], a.inputs[1]); L.new(ri.outputs[0], a.inputs[2]); cd = N.new('ShaderNodeCameraData'); du = N.new('ShaderNodeMapRange'); L.new(cd.outputs['View Distance'], du.inputs[0]); du.inputs[1].default_value = 9; du.inputs[2].default_value = 75; du.inputs[4].default_value = 0; dm = N.new('ShaderNodeMixRGB'); L.new(du.outputs[0], dm.inputs[0]); L.new(a.outputs[0], dm.inputs[1]); df = N.new('ShaderNodeRGB'); L.new(df.outputs[0], dm.inputs[2]); GLOB['dunst' + G_] = (du, df.outputs[0])      # Dunst: Fernes verblasst zur Himmelsfarbe
    e = N.new('ShaderNodeEmission'); L.new(dm.outputs[0], e.inputs[0]); L.new(e.outputs[0], o.inputs[0])
def neu():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'BLENDER_EEVEE'; e = s.eevee; e.taa_render_samples = 12; e.use_bloom = True; e.bloom_threshold = 1.05; e.bloom_intensity = .045; e.bloom_radius = 5.5; e.use_soft_shadows = False; e.shadow_cascade_size = '2048'; e.use_gtao = False
    s.view_settings.view_transform = 'Standard'; s.render.film_transparent = False; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.compression = 25; s.render.use_persistent_data = True
    gruppe('A'); gruppe('B'); GLOB['grp'] = 'A'
    licht((.36, .34, .62), (1.05, 1, .95), (.03, .05, .10))
    t = bpy.data.materials.new('Tinte'); t.use_nodes = True; t.use_backface_culling = True; t.shadow_method = 'NONE'; n = t.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.008, .006, .014, 1); u = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], u.inputs[0]); MAT['tinte'] = t
    return s
def licht(s, l, r, g='AB'):
    for G_ in g:
        for k, v in zip(('schatten', 'licht', 'rand'), (s, l, r)): GLOB[k + G_].default_value = (*v, 1)
def dunst(farbe=None, staerke=0., ab=9., bis=75.):
    for G_ in 'AB': du, df = GLOB['dunst' + G_]; du.inputs[1].default_value = ab; du.inputs[2].default_value = bis; du.inputs[4].default_value = staerke; df.default_value = (*lin(farbe), 1) if farbe else (0, 0, 0, 1)
def mat(name, farbe=None, art='ton', staerke=1., muster=None, f2=None, sk=4., schatten=True, innen=False):
    name += '' if GLOB['grp'] == 'A' else '#B'
    if name in MAT: return MAT[name]
    m = bpy.data.materials.new(name); MAT[name] = m; m.use_nodes = True; n = m.node_tree; N, L = n.nodes, n.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); c = (*lin(farbe), 1); m.use_backface_culling = innen
    if not schatten: m.shadow_method = 'NONE'
    if art == 'glueh':
        e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = c; e.inputs[1].default_value = staerke; L.new(e.outputs[0], o.inputs[0]); m.shadow_method = 'NONE'; return m
    g = N.new('ShaderNodeGroup'); g.node_tree = bpy.data.node_groups['Ton' + GLOB['grp']]; L.new(g.outputs[0], o.inputs[0]); tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'], mp.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.1; nz.inputs['Detail'].default_value = 2; L.new(mp.outputs[0], nz.inputs[0]); rr = N.new('ShaderNodeMapRange'); rr.inputs[1].default_value = .35; rr.inputs[2].default_value = .65; rr.inputs[3].default_value = .86; rr.inputs[4].default_value = 1.1; L.new(nz.outputs[0], rr.inputs[0])
    hv = N.new('ShaderNodeHueSaturation'); L.new(rr.outputs[0], hv.inputs['Value']); hv.inputs['Color'].default_value = c
    if muster:
        b = N.new('ShaderNodeMixRGB'); b.inputs[1].default_value = c; b.inputs[2].default_value = (*lin(f2), 1)
        if muster == 'dielen':
            t = N.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value = sk; t.inputs['Mortar Size'].default_value = .008; t.inputs['Brick Width'].default_value = 1.6; t.inputs['Row Height'].default_value = .22; t.inputs['Color1'].default_value = c; t.inputs['Color2'].default_value = tuple(x * .78 for x in c[:3]) + (1,); t.inputs['Mortar'].default_value = (*lin(f2), 1); L.new(mp.outputs[0], t.inputs[0]); L.new(t.outputs[0], hv.inputs['Color'])
        else:
            w = N.new('ShaderNodeTexWave'); w.bands_direction = {'x': 'X', 'y': 'Y', 'z': 'Z'}[muster]; w.inputs['Scale'].default_value = sk; L.new(mp.outputs[0], w.inputs[0]); gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .55; L.new(w.outputs[1], gt.inputs[0]); L.new(gt.outputs[0], b.inputs[0]); L.new(b.outputs[0], hv.inputs['Color'])
    L.new(hv.outputs[0], g.inputs[0]); return m
def obj(name, data, eltern=None, ort=(0, 0, 0), rot=(0, 0, 0), sk=(1, 1, 1), linie=.011, col=None):
    o = bpy.data.objects.new(name, data); (col or GLOB['col']).objects.link(o); o.parent = eltern; o.location = ort; o.rotation_euler = [r * RAD for r in rot]; o.scale = sk
    if linie and data is not None:
        k = o.modifiers.new('Linie', 'SOLIDIFY'); k.thickness = linie; k.offset = 1; k.use_flip_normals = True; k.use_rim = False; k.material_offset = 8; data.materials.append(MAT['tinte']) if len(data.materials) > 8 else None
        while len(data.materials) < 9: data.materials.append(MAT['tinte'])
        TINTE.append((o, k, linie))
    return o
def leer(name, eltern=None, ort=(0, 0, 0), rot=(0, 0, 0)): return obj(name, None, eltern, ort, rot, linie=0)
def netz(name, vs, fs, mats, idx=None, glatt=True):
    m = bpy.data.meshes.new(name); m.from_pydata(vs, [], fs); [m.materials.append(x) for x in mats]
    for k, p in enumerate(m.polygons): p.use_smooth = glatt; p.material_index = idx[k] if idx else 0
    m.update(); return m
def drehform(name, prof, ma, eltern=None, ort=(0, 0, 0), n=32, flach=1., **k):
    vs, fs = [], []; R = len(prof)
    for r, z in prof:
        for a in range(n): w = 2 * math.pi * a / n; vs.append((r * math.cos(w), r * math.sin(w) * flach, z))
    for i in range(R - 1):
        for a in range(n): b = (a + 1) % n; fs.append((i * n + a, i * n + b, (i + 1) * n + b, (i + 1) * n + a))
    if prof[0][0] > .021: fs += [((R - 1) * n + a, (R - 1) * n + (a + 1) % n, (a + 1) % n, a) for a in range(n)]
    else: fs.append(tuple(range(n))[::-1]); fs.append(tuple((R - 1) * n + a for a in range(n)))
    return obj(name, netz(name, vs, fs, [ma]), eltern, ort, **k)
def kugel(name, r, ma, eltern=None, ort=(0, 0, 0), n=32, von=-90, bis=90, **k):
    r = (r,) * 3 if not isinstance(r, (tuple, list)) else r; p = []; m = 18
    for i in range(m + 1): w = (von + (bis - von) * i / m) * RAD; p.append((max(.0005, math.cos(w)), math.sin(w)))
    vs, fs = [], []
    for c, z in p:
        for a in range(n): w = 2 * math.pi * a / n; vs.append((c * math.cos(w) * r[0], c * math.sin(w) * r[1], z * r[2]))
    for i in range(m):
        for a in range(n): b = (a + 1) % n; fs.append((i * n + a, i * n + b, (i + 1) * n + b, (i + 1) * n + a))
    return obj(name, netz(name, vs, fs, [ma]), eltern, ort, **k)
def quader(name, g, ma, eltern=None, ort=(0, 0, 0), rund=.02, **k):
    x, y, z = (a / 2 for a in g); vs = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    l = k.pop('linie', .011); o = obj(name, netz(name, vs, fs, [ma], glatt=rund > 0), eltern, ort, linie=0, **k)
    if rund: b = o.modifiers.new('Rund', 'BEVEL'); b.width = rund; b.segments = 3; o.data.use_auto_smooth = True; o.data.auto_smooth_angle = 60 * RAD
    if l:
        while len(o.data.materials) < 9: o.data.materials.append(MAT['tinte'])
        s = o.modifiers.new('Linie', 'SOLIDIFY'); s.thickness = l; s.offset = 1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = 8; TINTE.append((o, s, l))
    return o
def rohr(name, pts, r, ma, eltern=None, radien=None, linie=.011, aufl=6, ordnung=3, **k):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.use_fill_caps = True; c.materials.append(ma); s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); s.order_u = min(ordnung, len(pts)); s.use_endpoint_u = True; s.resolution_u = aufl
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = radien[i] if radien else 1
    return obj(name, c, eltern, linie=linie, **k)
def rohr_setze(o, pts):
    for q, p in zip(o.data.splines[0].points, pts): q.co = (*p, 1)
def form(name, pts, tiefe, ma, eltern=None, ort=(0, 0, 0), **k):       # Fläche in xz, nach y ausgezogen
    n = len(pts); vs = [(x, -tiefe / 2, z) for x, z in pts] + [(x, tiefe / 2, z) for x, z in pts]; fs = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    return obj(name, netz(name, vs, fs, [ma], glatt=False), eltern, ort, **k)
def schrift(text, g, ma, eltern=None, ort=(0, 0, 0), rot=(90, 0, 0), font=None, tiefe=.004):
    c = bpy.data.curves.new('T' + text, 'FONT'); c.body = text; c.size = g; c.extrude = tiefe; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.materials.append(ma)
    if font: c.font = GLOB.setdefault('font', bpy.data.fonts.load(font))
    return obj('T' + text, c, eltern, ort, rot, linie=0)
def ik(s, h, l1, l2, pol):
    s, h, pol = V(s), V(h), V(pol); d = h - s; D = max(1e-4, d.length); u = d / D
    if D >= (l1 + l2) * .999: return s + d * l1 / (l1 + l2)
    a = (l1 * l1 - l2 * l2 + D * D) / (2 * D); q = math.sqrt(max(0, l1 * l1 - a * a)); p = pol - u * pol.dot(u); p = p.normalized() if p.length > 1e-4 else V((0, 0, -1)); return s + u * a + p * q
class Mund:
    """Gezeichneter Mund auf der Kopfoberfläche: Lippenlinie, Zähne oben, Rachen, Zunge oder Zähne unten."""
    def __init__(s, kopf, ab, mitte, mats, zack=0, K=26, rand=.013, vor=.010):
        s.vor = vor; s.ab, s.m, s.K, s.zack, s.rand = ab, mitte, K, zack, rand; fs, idx = [], []
        for r in range(5):
            for k in range(K): a = r * (K + 1) + k; fs.append((a, a + 1, a + K + 2, a + K + 1)); idx.append((0, 1, 2, 3, 0)[r])
        s.o = obj('mund', netz('mund', [(0, 0, 0)] * (6 * (K + 1)), fs, mats, idx), kopf, linie=0)
    def setze(s, offen, breit, laune=0., schief=0.):
        A, B, C = s.ab; v = []; R = [[] for _ in range(6)]; o = max(0, offen); K = s.K
        for k in range(K + 1):
            u = -1 + 2 * k / K; x = u * breit; f = math.sqrt(max(0, 1 - u * u)); zc = laune * (u * u - .45) + schief * u; top = zc + o * .34 * f; bot = zc - o * .66 * f; h = top - bot; z = s.zack and (k % 2)
            t1 = top - h * ((.44 if z else .10) if s.zack else .26); t2 = bot + h * ((.36 if not z else .08) if s.zack else .30 * (1 - u * u)); rr = s.rand * (.5 + .5 * f) * (1 if o > .01 else .62) ; l = (top + rr, top, t1, t2, bot, bot - rr)
            for q in range(6): R[q].append((s.m[0] + x * (1 + (s.rand / max(breit, .01) if q in (0, 5) else 0)), s.m[1] + l[q]))
        for r in R:
            for x, z in r: q = 1 - (x / A) ** 2 - (z / C) ** 2; v += [x, -B * math.sqrt(max(.02, q)) - s.vor, z]
        s.o.data.vertices.foreach_set('co', v); s.o.data.update()
class Auge:
    def __init__(s, kopf, ort, r, haut, dreh=0, flach=.55, iris='#5b3212', weiss='#fff8ee', lid=True):
        s.lid = lid; s.g = leer('auge', kopf, ort, (0, 0, dreh)); s.g.scale = (r, r * flach, r); kugel('weiss', 1, mat('augweiss' + weiss, weiss, schatten=False), s.g, linie=.0, n=24); kugel('augrand', 1.045, MAT['tinte'], s.g, ort=(0, .22, 0), linie=0, n=24); s.b = leer('blick', s.g)
        kugel('iris', (.50, .13, .50), mat('iris' + iris, iris, schatten=False), s.b, (0, -.90, 0), linie=0, n=20); kugel('pupille', (.32, .075, .32), mat('pupille', '#08060c', schatten=False), s.b, (0, -.985, 0), linie=0, n=16); s.gl = kugel('glanz', (.11, .05, .11), mat('glanz', '#ffffff', 'glueh', 1.), s.b, (.17, -1.03, .17), linie=0, n=10)
        s.l = s.u = None
        if lid:
            s.l = leer('lidoben', s.g); kugel('lo', 1.10, haut, s.l, von=0, linie=0, n=28); drehform('wimper', [(1.08, -.02), (1.19, -.035), (1.19, .055), (1.08, .05)], MAT['tinte'], s.l, n=36, linie=0); s.u = leer('lidunten', s.g); kugel('lu', 1.08, haut, s.u, bis=0, linie=0, n=28)
    def setze(s, auf=.25, x=0., z=0., schief=0., unten=-62):      # auf: 1 weit offen, .25 gelangweilt, -1 zu
        if s.l: w = -58 + (auf + 1) * 58; s.l.rotation_euler = (-w * RAD, schief * RAD, 0); s.u.rotation_euler = (-(unten if auf > -.6 else -52) * RAD, 0, 0)
        s.gl.hide_render = s.lid and auf < .03; GLOB['zu'] = GLOB.get('zu', False) or s.gl.hide_render
        s.b.rotation_euler = (z * 26 * RAD, 0, x * 30 * RAD)

def flaeche(name, p, u, v, ma, teil=1):
    """Einseitige Wand: nur von der Seite sichtbar, auf die u x v zeigt. Die Kamera darf also außerhalb des Raums stehen."""
    p, u, v = V(p), V(u), V(v); return obj(name, netz(name, [p, p + u, p + u + v, p + v], [(0, 1, 2, 3)], [ma], glatt=False), None, linie=0)
def wandloch(name, p, u, hoehe, ma, loecher=()):
    """Wand ab p entlang u mit rechteckigen Öffnungen (von, bis, unten, oben) in Metern entlang u."""
    p, u = V(p), V(u); L = u.length; e = u / L; x = 0
    for a, b, z0, z1 in sorted(loecher):
        if a > x: flaeche(name, p + e * x, e * (a - x), (0, 0, hoehe), ma)
        if z0 > 0: flaeche(name, p + e * a, e * (b - a), (0, 0, z0), ma)
        if z1 < hoehe: flaeche(name, p + e * a + V((0, 0, z1)), e * (b - a), (0, 0, hoehe - z1), ma)
        x = b
    if x < L: flaeche(name, p + e * x, e * (L - x), (0, 0, hoehe), ma)
