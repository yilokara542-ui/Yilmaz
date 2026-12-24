"""Handcrafted-Look (Stilreferenz: .claude/skills/horror-roulette-video/stilreferenz-bild3.png).

Kit   sammelt viele kleine Bastelteile (Bretter, Schindeln, Glieder, Steine, Stiche) in EINEM Netz.
      Jedes Teil bekommt eigene Texturlage (Maserung läuft längs), eigenen Farbton und kleine Unregelmäßigkeiten.
mat() ein einziger wiederverwendbarer Shader: 1 Bildtextur (assets/craft) -> Farbe, Relief, Moos. Matt.
Läuft in Blender 4.0 (System) und im bpy-Modul 4.5 (Cycles + Entrauscher, siehe scripts/render_shots.py).
"""
import math
import os
import random

import bpy
from mathutils import Matrix, Vector, noise

from . import core as C

TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "craft")
_M = {}

# Farbwelt aus Bild 3 (entsättigt; Bernstein nur für Licht)
PAL = dict(bark="#4d3a35", wood="#5e463d", wood_dark="#46342f", wood_warm="#7a5a45", shingle="#4c3b38", needle="#3f443b", needle2="#4a4c40",
           leaf="#4b4d33", moss="#53523a", ground="#4d453a", path="#665a49", stone="#6d6a70", felt="#68403a", felt2="#4f302c",
           knit="#cbb795", pants="#483931", skin="#bd946f", hair="#3a2826", leather="#6a452c", thread="#cdb58c", boots="#3a2c26",
           widow="#55403f", widow2="#3f2f33", leg="#5f463f", mask="#cfc0a6", red="#a02824", silk="#cfcdc6", plaster="#8b8073")


def reset():
    _M.clear()
    C._MATS.clear()


def mat(tex, color, scale=1.0, bump=0.5, var=0.18, contrast=1.0, moss=0.0, moss_col=None, rough=0.92, spec=0.12, emit=None, sheen=0.0):
    """tex: Datei in assets/craft; color: Name aus PAL oder #hex; scale: Kacheln pro Meter; moss: 0..1 (Oberseiten)."""
    key = (tex, color, scale, bump, var, contrast, moss, moss_col, rough, spec, emit, sheen)
    if key in _M:
        return _M[key]
    col = [C.srgb_to_lin(c) for c in C.hexrgb(PAL.get(color, color))]
    m = bpy.data.materials.new(f"craft_{tex}_{color.strip('#')}")
    m.use_nodes = True
    nt = m.node_tree
    N, K = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
    uv = N("ShaderNodeUVMap"); uv.uv_map = "UV"
    mp = N("ShaderNodeVectorMath"); mp.operation = "SCALE"; mp.inputs["Scale"].default_value = scale
    im = N("ShaderNodeTexImage")
    path = os.path.join(TEX, tex + ".png")
    im.image = bpy.data.images.load(path, check_existing=True)
    im.image.colorspace_settings.name = "Non-Color"
    sep = N("ShaderNodeSeparateColor")
    K(uv.outputs[0], mp.inputs[0]); K(mp.outputs[0], im.inputs[0]); K(im.outputs[0], sep.inputs[0])
    at = N("ShaderNodeAttribute"); at.attribute_name = "var"
    tone = N("ShaderNodeMapRange"); tone.inputs["From Min"].default_value = 0.3; tone.inputs["From Max"].default_value = 0.95
    tone.inputs["To Min"].default_value = 1 - 0.72 * contrast; tone.inputs["To Max"].default_value = 1 + 0.42 * contrast
    K(sep.outputs[0], tone.inputs[0])
    vr = N("ShaderNodeMapRange"); vr.inputs["To Min"].default_value = 1 - var; vr.inputs["To Max"].default_value = 1 + var
    K(at.outputs["Fac"], vr.inputs[0])
    mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"
    K(tone.outputs[0], mu.inputs[0]); K(vr.outputs[0], mu.inputs[1])
    cm = N("ShaderNodeVectorMath"); cm.operation = "SCALE"; cm.inputs[0].default_value = col
    K(mu.outputs[0], cm.inputs["Scale"])
    out = cm.outputs[0]
    if moss:
        g = N("ShaderNodeNewGeometry"); sx = N("ShaderNodeSeparateXYZ"); K(g.outputs["Normal"], sx.inputs[0])
        su = N("ShaderNodeMath"); su.operation = "MULTIPLY_ADD"; su.inputs[1].default_value = 0.9
        K(sx.outputs[2], su.inputs[0]); K(sep.outputs[2], su.inputs[2])
        r = N("ShaderNodeMapRange"); r.inputs["From Min"].default_value = 1.55 - 0.8 * moss; r.inputs["From Max"].default_value = 1.8 - 0.8 * moss
        K(su.outputs[0], r.inputs[0])
        mx = N("ShaderNodeMix"); mx.data_type = "RGBA"
        mc = [C.srgb_to_lin(c) for c in C.hexrgb(PAL.get(moss_col or "moss", moss_col or "moss"))]
        ms = N("ShaderNodeVectorMath"); ms.operation = "SCALE"; ms.inputs[0].default_value = mc
        K(tone.outputs[0], ms.inputs["Scale"])
        K(r.outputs[0], mx.inputs["Factor"]); K(out, mx.inputs[6]); K(ms.outputs[0], mx.inputs[7])
        out = mx.outputs[2]
    K(out, b.inputs["Base Color"])
    if bump:
        bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = min(1.0, bump); bp.inputs["Distance"].default_value = 0.05 * bump / scale
        K(sep.outputs[1], bp.inputs["Height"]); K(bp.outputs[0], b.inputs["Normal"])
    if emit:
        K(out, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    _M[key] = m
    return m


def glow(name, color, strength):
    k = ("glow", name)
    if k not in _M:
        _M[k] = C.emission_mat("glow_" + name, C.hexrgb(color), strength)
    return _M[k]


def _basis(p0, p1, up=None):
    """Matrix: Z = Längsachse p0->p1, X quer, Y dick (zeigt möglichst nach `up`)."""
    p0, p1 = Vector(p0), Vector(p1)
    z = (p1 - p0)
    L = z.length
    z = z / L if L else Vector((0, 0, 1))
    up = Vector(up) if up is not None else (Vector((0, 0, 1)) if abs(z.z) < 0.9 else Vector((0, -1, 0)))
    x = up.cross(z)
    if x.length < 1e-4:
        x = Vector((1, 0, 0)).cross(z)
    x.normalize()
    y = z.cross(x)
    M = Matrix((x, y, z)).transposed().to_4x4()
    M.translation = p0
    return M, L


class Kit:
    def __init__(self, name, seed=0, coll=None):
        self.name, self.coll = name, coll
        self.r = random.Random(seed)
        self.v, self.f, self.mi, self.sm, self.uv, self.var, self.mats = [], [], [], [], [], [], []

    # ------------------------------------------------------------------ Kern
    def piece(self, verts, faces, m, M=None, smooth=False, var=None, uvs=1.0):
        """Teil anfügen. verts im eigenen Raum (Z = längs, Meter) -> UV per Würfelprojektion, Maserung längs Z."""
        if m not in self.mats:
            self.mats.append(m)
        k, o = self.mats.index(m), len(self.v)
        var = self.r.random() if var is None else var
        ou, ov = self.r.random() * 7, self.r.random() * 7
        vs = [Vector(q) for q in verts]
        for fc in faces:
            a, b, c = vs[fc[0]], vs[fc[1]], vs[fc[2]]
            n = (b - a).cross(c - b)
            ax = max(range(3), key=lambda i: abs(n[i]))
            for i in fc:
                q = vs[i]
                u, w = ((q.y, q.z), (q.x, q.z), (q.x, q.y))[ax]
                self.uv += (u * uvs + ou, w * uvs + ov)
            self.f.append([i + o for i in fc])
            self.mi.append(k)
            self.sm.append(smooth)
        self.v += [tuple(M @ q) for q in vs] if M is not None else [tuple(q) for q in vs]
        self.var += [var] * len(vs)

    def build(self, parent=None):
        me = bpy.data.meshes.new(self.name)
        me.from_pydata(self.v, [], self.f)
        for m in self.mats:
            me.materials.append(m)
        me.polygons.foreach_set("material_index", self.mi)
        me.polygons.foreach_set("use_smooth", self.sm)
        me.uv_layers.new(name="UV").data.foreach_set("uv", self.uv)
        me.attributes.new("var", "FLOAT", "POINT").data.foreach_set("value", self.var)
        me.update()
        ob = bpy.data.objects.new(self.name, me)
        C.link(ob, self.coll)
        if parent:
            ob.parent = parent
        return ob

    # ------------------------------------------------------------------ Formen
    def rings(self, rings, m, M=None, smooth=False, cap=True, close=True, var=None):
        """Schlauch aus Punktringen (gleiche Anzahl)."""
        n = len(rings[0])
        vs = [p for r in rings for p in r]
        fs = []
        for j in range(len(rings) - 1):
            for i in range(n if close else n - 1):
                a, b = j * n + i, j * n + (i + 1) % n
                fs.append((a, b, b + n, a + n))
        if cap:
            fs.append(tuple(reversed(range(n))))
            fs.append(tuple(range(len(vs) - n, len(vs))))
        self.piece(vs, fs, m, M, smooth, var)

    def plank(self, p0, p1, w, t, m, up=None, rough=1.0, seg=3, var=None):
        """handgesägtes Brett von p0 nach p1: gebrochene Kanten, leicht krumm, Enden schief."""
        M, L = _basis(p0, p1, up)
        r, c = self.r, min(w, t) * 0.22
        jit = min(w, t) * 0.10 * rough
        bow = r.uniform(-1, 1) * L * 0.008 * rough
        rg = []
        for j in range(seg + 1):
            z = L * j / seg
            k = 1 + r.uniform(-0.05, 0.05) * rough
            s = bow * math.sin(math.pi * j / seg)
            a, b = w / 2 * k, t / 2 * (1 + r.uniform(-0.06, 0.06) * rough)
            tilt = max(-.03, min(.03, r.uniform(-0.12, 0.12) * w)) * rough if j in (0, seg) else 0
            rg.append([(x + s + r.uniform(-jit, jit), y + r.uniform(-jit, jit) * 0.7, z + tilt * x / a)
                       for x, y in ((-a + c, -b), (a - c, -b), (a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c))])
        self.rings(rg, m, M, var=var)

    def limb(self, pts, radii, m, sides=7, jitter=0.1, smooth=False, flat=1.0, var=None, twist=0.0):
        """geschnitztes Glied / Ast entlang pts mit Radien; kantig, unregelmäßig."""
        pts = [Vector(p) for p in pts]
        r = self.r
        ph = [r.uniform(-0.25, 0.25) for _ in range(sides)]
        rg, uvz = [], 0.0
        M0, _ = _basis(pts[0], pts[-1] if (pts[-1] - pts[0]).length > 1e-5 else pts[0] + Vector((0, 0, 1)))
        for j, (p, ra) in enumerate(zip(pts, radii)):
            d = (pts[min(j + 1, len(pts) - 1)] - pts[max(j - 1, 0)])
            Mb, _ = _basis((0, 0, 0), d if d.length > 1e-6 else (0, 0, 1), up=M0.col[1].xyz)
            ring = []
            for i in range(sides):
                a = 2 * math.pi * (i + ph[i] * 0.6) / sides + twist * j
                k = ra * (1 + r.uniform(-jitter, jitter))
                ring.append(M0.inverted() @ (p + Mb.to_3x3() @ Vector((math.cos(a) * k, math.sin(a) * k * flat, 0))))
            rg.append(ring)
        self.rings(rg, m, M0, smooth, var=var)

    def ball(self, c, rad, m, seg=22, rg=14, wob=0.05, freq=2.2, smooth=True, M=None, cut=None, var=None, sharp=0.0):
        """unregelmäßiges Ellipsoid. cut(v)->False lässt Punkte weg (z. B. offene Schale). sharp: geschnitzte Facetten."""
        rad = Vector((rad,) * 3) if isinstance(rad, (int, float)) else Vector(rad)
        off = Vector([self.r.uniform(-50, 50) for _ in range(3)])
        vs, fs = [], []
        for j in range(rg + 1):
            t = math.pi * j / rg
            for i in range(seg):
                a = 2 * math.pi * i / seg
                d = Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)))
                k = 1 + wob * noise.noise(d * freq + off) + wob * 0.45 * noise.noise(d * freq * 2.7 + off)
                if sharp:
                    k += sharp * (noise.cell(d * 3.1 + off) - 0.5)
                vs.append(Vector((d.x * rad.x, d.y * rad.y, d.z * rad.z)) * k)
        for j in range(rg):
            for i in range(seg):
                a, b = j * seg + i, j * seg + (i + 1) % seg
                q = (a, a + seg, b + seg, b)
                if cut is None or all(cut(vs[x]) for x in q):
                    fs.append(q)
        T = (Matrix.Translation(c) @ M) if M is not None else Matrix.Translation(c)
        self.piece(vs, fs, m, T, smooth, var)

    def rock(self, c, rad, m, cuts=11):
        """kantiger Stein: Kugel, von zufälligen Ebenen abgeschnitten."""
        r = self.r
        rad = Vector((rad,) * 3) if isinstance(rad, (int, float)) else Vector(rad)
        pl = []
        for _ in range(cuts):
            n = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 0.9))).normalized()
            pl.append((n, r.uniform(0.62, 0.9)))
        vs, fs, seg, rg = [], [], 18, 11
        for j in range(rg + 1):
            for i in range(seg):
                t, a = math.pi * j / rg, 2 * math.pi * i / seg
                d = Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)))
                k = min([1.0] + [h / d.dot(n) for n, h in pl if d.dot(n) > 0.05])
                vs.append(Vector((d.x * rad.x, d.y * rad.y, d.z * rad.z)) * k * (1 + 0.025 * noise.noise(d * 5)))
        for j in range(rg):
            for i in range(seg):
                a, b = j * seg + i, j * seg + (i + 1) % seg
                fs.append((a, a + seg, b + seg, b))
        self.piece(vs, fs, m, Matrix.Translation(c) @ Matrix.Rotation(r.uniform(0, 6.3), 4, "Z"))

    def slab(self, outline, th, m, M=None, bend=None, smooth=False, var=None):
        """flaches, dickes Teil aus einem Umriss (x, z); bend(v) verformt die Punkte (Blatt, Zweig, Stoffstück)."""
        n = len(outline)
        cx, cz = sum(p[0] for p in outline) / n, sum(p[1] for p in outline) / n
        rows = [[Vector((cx + (x - cx) * k, y, cz + (z - cz) * k)) for x, z in outline]
                for k, y in ((0.55, -th * 0.62), (1, -th * 0.25), (1, th * 0.25), (0.55, th * 0.62))]
        vs = [p for r in rows for p in r]
        fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)]
        vs += [Vector((cx, -th * 0.68, cz)), Vector((cx, th * 0.68, cz))]
        fs += [((i + 1) % n, i, 4 * n) for i in range(n)] + [(3 * n + i, 3 * n + (i + 1) % n, 4 * n + 1) for i in range(n)]
        if bend:
            vs = [Vector(bend(p)) for p in vs]
        self.piece(vs, fs, m, M, smooth, var)

    def stick(self, a, b, r, m, sides=5):
        M, L = _basis(a, b)
        self.rings([[(math.cos(t) * r * k, math.sin(t) * r * k, z) for t in [2 * math.pi * i / sides for i in range(sides)]]
                    for z, k in ((0, 0.75), (L * 0.2, 1), (L * 0.8, 1), (L, 0.75))], m, M, True)

    def stitches(self, pts, nrm, m, size=0.02, r=0.0022, gap=0.03, slant=0.35):
        """helle Handstiche quer über eine Naht. pts: Linie auf der Fläche, nrm: Normale(n) (Liste oder Funktion)."""
        pts = [Vector(p) for p in pts]
        acc, nxt = 0.0, gap * 0.5
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            L = (b - a).length
            if L < 1e-6:
                continue
            t = (b - a) / L
            while nxt <= acc + L:
                p = a.lerp(b, (nxt - acc) / L)
                n = Vector(nrm(p) if callable(nrm) else (nrm[i] if isinstance(nrm, list) else nrm)).normalized()
                s = n.cross(t).normalized()
                d = (s + t * (slant + self.r.uniform(-0.25, 0.25))).normalized() * size * self.r.uniform(0.75, 1.2) / 2
                self.stick(p - d + n * r * 0.4, p + d + n * r * 0.4, r, m)
                nxt += gap * self.r.uniform(0.8, 1.2)
            acc += L

    def frays(self, points, m, size=0.03, r=0.0014):
        """abstehende Fäden: points = [(ort, normale)]"""
        for p, n in points:
            p, n = Vector(p), Vector(n).normalized()
            t = Vector([self.r.gauss(0, 1) for _ in range(3)]).cross(n).normalized()
            L = size * self.r.uniform(0.5, 1.4)
            q = p + n * L * 0.55 + t * L * 0.35
            self.limb([p - n * 0.004, q, q + (t * 0.8 + n * 0.1) * L * 0.6], [r, r, r * 0.5], m, sides=4, jitter=0)
