"""Verlassenes Dorf „Fadenau“ + Waldrand im Handcrafted-Look (Bild 3).  Baukasten aus hc/craft.py.

Warum dieser Ort für THE WIDOW: Sie spürt Berührungen über Fäden. Zwischen eng stehenden Häusern, Zäunen und
Wäscheleinen kann sie ein ganzes Dorf verspannen, von Dach zu Dach laufen und wird von der Kapellenglocke gelockt.
Koordinaten: Dorfstraße läuft von Süden (Waldrand, y=-14) nach Norden (Kapelle, y=33).  Mond steht im Norden links.
"""
import math
import random

import bpy
from mathutils import Matrix, Vector, noise

from . import core as C
from . import craft as K
from . import render as R


def street_x(y):
    """Mittellinie der Dorfstraße"""
    return 0.9 * math.sin(y * 0.16) + 0.35 * math.sin(y * 0.41 + 1)


def ground_z(x, y):
    d = abs(x - street_x(y))
    k = min(1, max(0, (d - 1.6) / 5))
    z = k * (0.16 * noise.noise(Vector((x * .22, y * .22, 3))) + 0.05 * noise.noise(Vector((x * .9, y * .9, 7))) + .05)
    far = max(0, math.hypot(x, (y - 10) * .62) - 17) / 14
    return z + 1.7 * min(1.6, far) ** 1.6


def rz(a):
    return Matrix.Rotation(a, 4, "Z")


# ------------------------------------------------------------------ Pflanzen, Bäume, Steine (als Instanzen)
def _inst(proto, loc, rot=0.0, s=1.0, coll=None, tilt=(0, 0)):
    o = bpy.data.objects.new(proto.name + "_i", proto.data)
    o.location = loc
    o.rotation_euler = (tilt[0], tilt[1], rot)
    o.scale = (s, s, s) if isinstance(s, (int, float)) else s
    C.link(o, coll)
    return o


def pine_proto(i, coll):
    """Tanne: Etagen aus dicken, gezackten Lappen, die nach unten hängen."""
    k = K.Kit(f"pine{i}", 300 + i, coll)
    r = k.r
    bark = K.mat("bark", "bark", 1.1, 1.0)
    nd = K.mat("felt", ("needle", "needle2", "needle")[i % 3], 1.1, 1.0, var=.24, contrast=1.2)
    H = 7.0
    k.limb([(r.uniform(-.06, .06) * j, r.uniform(-.06, .06) * j, H * j / 6) for j in range(7)], [.23, .19, .165, .14, .10, .065, .02], bark, sides=8, jitter=.12)
    tiers = 9
    for t in range(tiers):
        f = t / (tiers - 1)
        z = 1.35 + (H - 1.7) * f
        L = (2.35 * (1 - f) ** .8 + .30) * r.uniform(.92, 1.08)
        n = max(5, int(10 - 4 * f))
        for j in range(n):
            a = 2 * math.pi * (j + .5 * (t % 2)) / n + r.uniform(-.13, .13)
            W = L * math.tan(math.pi / n) * 1.55
            l_ = L * r.uniform(.85, 1.1)
            ol = [(-.04, 0)]
            for q in (.3, .52, .74, .92):               # gezackter Rand
                w = W * math.sin(math.pi * min(1, q * .62 + .1))
                ol += [(-w * (1.1 - .3 * q), -l_ * q), (-w * (.72 - .35 * q), -l_ * (q + .035))]
            ol += [(0, -l_ * 1.03)]
            ol += [(-x * r.uniform(.9, 1.1), zz + r.uniform(-.02, .02)) for x, zz in reversed(ol[:-1])]
            droop = r.uniform(.42, .62)
            M = Matrix.Translation((0, 0, z + .34 * L)) @ rz(a) @ Matrix.Rotation(math.radians(58), 4, "X")
            k.slab(ol, .05 + .03 * (1 - f), nd, M, lambda v, l_=l_, d=droop: Vector((v.x, v.y + d * (v.z / l_) ** 2 * l_ * -.35 + .10 * abs(v.x), v.z)))
    return k.build()


def gnarl_proto(i, coll):
    """kahler, knorriger Baum mit wenigen Blättern (rahmt Bilder)"""
    k = K.Kit(f"gnarl{i}", 340 + i, coll)
    r = k.r
    bark = K.mat("bark", "bark", .9, 1.0, contrast=1.15)
    leaf = K.mat("felt", "leaf", 3, .6, var=.25)

    def branch(p, d, L, ra, dep):
        pts, rs = [p], [ra]
        for j in range(5):
            d = (d + Vector([r.gauss(0, .24) for _ in range(3)]) + Vector((0, 0, .05))).normalized()
            p = p + d * L / 5
            pts.append(p); rs.append(ra * (1 - .13 * (j + 1)))
            if dep and j in (1, 2, 3, 4) and r.random() < (.85 if dep > 1 else .7):
                s = d.cross(Vector([r.gauss(0, 1) for _ in range(3)])).normalized()
                branch(p, (d * .45 + s).normalized(), L * r.uniform(.45, .68), ra * .5, dep - 1)
        k.limb(pts, rs, bark, sides=7 if dep else 5, jitter=.15)
        if dep == 0:
            for _ in range(2):
                if r.random() < .5:
                    q = pts[-1] - d * r.uniform(0, .15)
                    M = Matrix.Translation(q) @ Matrix.Rotation(r.uniform(0, 6.3), 4, "Z") @ Matrix.Rotation(r.uniform(.4, 1.8), 4, "X")
                    k.slab([(0, 0), (.05, .07), (.045, .14), (0, .21), (-.045, .14), (-.05, .07)], .012, leaf, M)
    for a in range(5):
        k.limb([(math.cos(a * 1.26) * .75, math.sin(a * 1.26) * .75, -.1), (math.cos(a * 1.26) * .32, math.sin(a * 1.26) * .32, .12), (0, 0, .75)], [.05, .13, .16], bark, sides=6)
    branch(Vector((0, 0, 0)), Vector((.12, 0, 1)).normalized(), 4.6, .30, 2)
    return k.build()


def plant_protos(coll):
    out = []
    for i in range(3):                                   # Blattpflanzen
        k = K.Kit(f"plant{i}", 360 + i, coll)
        m = K.mat("felt", ("leaf", "needle2", "#5b5a38")[i], 3, .7, var=.25)
        for j in range(8 + 2 * i):
            a, L = k.r.uniform(0, 6.3), k.r.uniform(.2, .42)
            M = rz(a) @ Matrix.Rotation(k.r.uniform(.35, 1.0), 4, "X")
            w = L * .17
            k.slab([(-.006, 0), (.006, 0), (w, L * .45), (w * .8, L * .72), (0, L), (-w * .8, L * .72), (-w, L * .45)], .013, m, M,
                   lambda v, L=L: Vector((v.x, v.y - .35 * (v.z / L) ** 2 * L + abs(v.x) * .5, v.z)))
        out.append(k.build())
    for i in range(2):                                   # Grasbüschel
        k = K.Kit(f"grass{i}", 370 + i, coll)
        m = K.mat("felt", ("#5f5c3c", "#4d5136")[i], 4, .4, var=.3)
        for j in range(16):
            a, L, q = k.r.uniform(0, 6.3), k.r.uniform(.12, .3), k.r.uniform(0, .1)
            b = Vector((math.cos(a) * q, math.sin(a) * q, -.02)); d = Vector((math.cos(a), math.sin(a), 0))
            k.limb([b, b + d * L * .15 + Vector((0, 0, L * .6)), b + d * L * .5 + Vector((0, 0, L))], [.009, .007, .001], m, sides=4, jitter=.1, flat=.5)
        out.append(k.build())
    return out


def rock_protos(coll):
    out = []
    for i in range(4):
        k = K.Kit(f"rock{i}", 380 + i, coll)
        k.rock((0, 0, .12), (k.r.uniform(.36, .5), k.r.uniform(.3, .42), k.r.uniform(.26, .36)), K.mat("stone", "#625963", 1.3, 1.0, moss=.45))
        out.append(k.build())
    return out


# ------------------------------------------------------------------ Gebäude
def house(name, loc, rot, seed, W=4.6, D=3.8, H=2.35, pitch=36, porch=True, lit=True, chimney=True, ruin=0.0, coll=None, tint="wood"):
    """Bretterhütte: Vorderseite = -Y.  Gibt (Objekt, Marken) zurück; Marken in Weltkoordinaten."""
    k = K.Kit(name, seed, coll)
    r = k.r
    wood = K.mat("wood", tint, 1.15, 1.0, var=.26, contrast=1.2)
    dark = K.mat("wood", "wood_dark", 1.2, 1.0, var=.2)
    door = K.mat("wood", "wood_warm", 1.3, 1.0, var=.15)
    shing = K.mat("wood", "shingle", 1.7, 1.0, var=.32, contrast=1.1, moss=.80, moss_col="#6d6f3a")
    stone = K.mat("stone", "stone", 1.8, 1.0, var=.22, moss=.3)
    iron = K.mat("stone", "#2d2a2b", 4, .5, rough=.7, spec=.3)
    pane = K.mat("stone", "#ff7a2c", 1.1, 0, var=0, contrast=1.0, emit=.85) if lit else K.mat("stone", "#2b303a", 3, .2, rough=.5, spec=.4)
    base = .34 if porch else .12
    zt = base + H
    hw, hd = W / 2, D / 2
    dx, wx = .75, -1.05                                     # Tür rechts, Fenster links
    # Wände aus einzelnen Balkenbrettern (mit Lücken für Tür und Fenster)
    n = int(H / .235)
    for i in range(n):
        z = base + .12 + i * .235
        t = .11
        fr = []
        cut = [(dx - .5, dx + .5)] if z < base + 1.98 else []
        if base + .78 < z < base + 1.72:
            cut.append((wx - .52, wx + .52))
        x = -hw - .08
        for a, b in sorted(cut):
            fr.append((x, a)); x = b
        fr.append((x, hw + .08))
        for a, b in fr:
            if b - a > .1 and r.random() > ruin * .35:
                k.plank((a + r.uniform(-.03, .02), -hd + r.uniform(-.015, .015), z), (b + r.uniform(-.02, .03), -hd + r.uniform(-.015, .015), z + r.uniform(-.012, .012)), .235, t, wood, up=(0, -1, 0))
        for sx in (-1, 1):
            if r.random() > ruin * .35:
                k.plank((sx * hw, -hd - .1, z + .02), (sx * hw + r.uniform(-.02, .02), hd + .1, z + .02), .235, t, wood, up=(sx, 0, 0))
        k.plank((-hw - .08, hd, z), (hw + .08, hd, z), .235, t, wood, up=(0, 1, 0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.plank((sx * (hw + .03), sy * (hd + .03), -.1), (sx * (hw + .03) + r.uniform(-.04, .04), sy * (hd + .03), zt + .05), .2, .2, dark)
    # Fundament
    for i in range(int(W / .45)):
        k.rock((-hw + .2 + i * .45, -hd + .04, .03), (.27, .17, .18), stone, 8)
    # Giebel: senkrechte Bretter (Giebelseiten links/rechts, First läuft längs X)
    tp = math.tan(math.radians(pitch))
    for sx in (-1, 1):
        m = int(D / .24)
        for i in range(m):
            y = -hd + .12 + i * D / m
            h = (hd - abs(y)) * tp
            if h > .06 and r.random() > ruin * .4:
                k.plank((sx * hw, y, zt - .08), (sx * hw, y, zt + h + .02), D / m * 1.02, .07, wood, up=(sx, 0, 0), seg=2)
    # Dach: Sparren + versetzte Schindelreihen
    over, ov = .5, .42
    sl = (hd + over) / math.cos(math.radians(pitch))
    ridge = zt + hd * tp + .1
    ca, sa = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    for sy in (-1, 1):
        nx = Vector((0, sy * sa, ca))
        for i in range(6):
            x = -hw - ov * .8 + i * (W + 1.6 * ov) / 5
            k.plank((x, 0, ridge - .1), Vector((x, sy * ca * sl, ridge - sa * sl - .1)), .1, .12, dark, up=nx)
        rows = 8
        for j in range(rows):
            s0 = sl * j / rows
            x = -hw - ov + r.uniform(-.05, .02)
            while x < hw + ov:
                w = r.uniform(.22, .37)
                if r.random() > .02 + ruin * .3:
                    L = sl / rows * r.uniform(1.35, 1.62)
                    lift = .035 + r.uniform(0, .022)
                    a = Vector((x + w / 2, sy * ca * s0, ridge - sa * s0)) + nx * lift * .4
                    b = Vector((x + w / 2 + r.uniform(-.03, .03), sy * ca * (s0 + L), ridge - sa * (s0 + L))) + nx * (lift + .045)
                    k.plank(a, b, w * .97, .042, shing, up=nx, rough=1.5, seg=2)
                x += w
        x = -hw - ov
        while x < hw + ov:                                # First
            w = r.uniform(.4, .6)
            k.plank((x, sy * .07, ridge + .06), (min(x + w, hw + ov), sy * .07, ridge + .06), .2, .04, shing, up=nx, seg=2)
            x += w * .95
    if chimney:
        cx, cy = hw * .45, hd * .32
        z0, z1 = ridge - (cy + .3) * tp - .1, ridge + .62
        z = z0
        while z < z1:
            for q in range(4):
                a = q * math.pi / 2
                for s in (-1, 1):
                    k.plank(Vector((cx, cy, z)) + rz(a) @ Vector((s * .13 - .125, -.24, 0)), Vector((cx, cy, z)) + rz(a) @ Vector((s * .13 + .125, -.24, 0)), .125, .13, stone, up=(0, 0, 1), rough=1.6, seg=1)
            z += .135
        k.plank((cx - .36, cy, z1 + .02), (cx + .36, cy, z1 + .04), .7, .09, stone, up=(0, 0, 1), seg=2)
    # Tür
    dy = -hd - .03
    if r.random() > ruin:
        for i in range(4):
            x = dx - .33 + i * .22
            k.plank((x, dy, base + .06), (x + r.uniform(-.01, .01), dy, base + 1.88), .215, .06, door, up=(0, -1, 0))
        for z in (.45, 1.5):
            k.plank((dx - .42, dy - .045, base + z), (dx + .42, dy - .045, base + z + .02), .13, .035, dark, up=(0, -1, 0))
        k.ball((dx - .33, dy - .08, base + .98), .035, iron, seg=10, rg=7)
    for a, b in (((dx - .5, dy - .02, base), (dx - .5, dy - .02, base + 2.05)), ((dx + .5, dy - .02, base), (dx + .5, dy - .02, base + 2.05)), ((dx - .62, dy - .03, base + 2.03), (dx + .64, dy - .03, base + 2.05))):
        k.plank(a, b, .14, .1, dark, up=(0, -1, 0))
    # Fenster: leuchtende Scheiben, Kreuz, Rahmen, schiefer Laden
    wz = base + 1.25
    k.piece([(wx - .46, dy + .03, wz - .42), (wx + .46, dy + .03, wz - .42), (wx + .46, dy + .03, wz + .42), (wx - .46, dy + .03, wz + .42)], [(0, 1, 2, 3)], pane)
    for a, b, w in (((wx, 0, wz - .45), (wx, 0, wz + .45), .05), ((wx - .47, 0, wz + .02), (wx + .47, 0, wz), .05), ((wx - .5, 0, wz - .5), (wx - .5, 0, wz + .5), .11), ((wx + .5, 0, wz - .5), (wx + .5, 0, wz + .5), .11),
                    ((wx - .62, 0, wz + .5), (wx + .6, 0, wz + .51), .12), ((wx - .66, 0, wz - .5), (wx + .66, 0, wz - .49), .13)):
        k.plank(Vector(a) + Vector((0, dy - .03, 0)), Vector(b) + Vector((0, dy - .03, 0)), w, .08, dark, up=(0, -1, 0), seg=2)
    for i in range(3):
        k.plank((wx - .93 + i * .15, dy - .03, wz - .5 - .02 * i), (wx - .90 + i * .15, dy - .03, wz + .48 - .02 * i), .145, .04, door, up=(0, -1, 0))
    marks = {}
    if porch:
        P = 1.35
        yb = -hd - P
        m = int((W + .3) / .2)
        for i in range(m):                                # Dielen
            x = -hw - .1 + i * .2
            if r.random() > ruin * .3:
                k.plank((x, -hd, base - .03), (x + r.uniform(-.01, .01), yb - r.uniform(0, .06), base - .03), .19, .06, wood, up=(0, 0, 1), seg=2)
        k.plank((-hw - .2, yb + .06, base - .13), (hw + .2, yb + .06, base - .12), .15, .12, dark, up=(0, -1, 0))
        zp = ridge - (hd + over) * tp + .02
        for x in (-hw + .02, dx - .75, dx + .8, hw - .02):   # Pfosten + Vordach
            k.plank((x, yb + .1, -.1), (x + r.uniform(-.05, .05), yb + .12, zp - .28), .14, .14, dark)
        k.plank((-hw - .25, yb + .12, zp - .27), (hw + .25, yb + .12, zp - .25), .16, .14, dark, up=(0, -1, 0))
        ax = Vector((0, yb - .32, zp - .33)); ay = Vector((0, -hd - .15, zp + .19))
        nn = (ay - ax).cross(Vector((-1, 0, 0))).normalized()
        nn = nn if nn.z > 0 else -nn
        for j in range(4):
            x = -hw - ov
            while x < hw + ov:
                w = r.uniform(.22, .37)
                if r.random() > .02 + ruin * .35:
                    a = ay.lerp(ax, j / 4) + nn * .03; b = ay.lerp(ax, min(1.08, j / 4 + .4 * r.uniform(.9, 1.1))) + nn * .075
                    k.plank(a + Vector((x + w / 2, 0, 0)), b + Vector((x + w / 2, 0, 0)), w * .97, .042, shing, up=nn, rough=1.5, seg=2)
                x += w
        for x0, x1 in ((-hw + .02, dx - .75), (dx + .8, hw - .02)):    # Geländer
            for z in (.42, .82):
                k.plank((x0, yb + .1, base + z), (x1, yb + .1, base + z + r.uniform(-.03, .03)), .09, .07, wood, up=(0, -1, 0))
            c = max(1, int((x1 - x0) / .34))
            for i in range(1, c):
                x = x0 + (x1 - x0) * i / c
                k.plank((x, yb + .1, base), (x + r.uniform(-.03, .03), yb + .1, base + .84), .07, .06, wood)
        for i in range(3):                                 # Stufen
            y = yb - .12 - .27 * i
            k.plank((dx - .62, y, base - .07 - .1 * i), (dx + .66, y, base - .08 - .1 * i), .28, .06, wood, up=(0, 0, 1))
        lx = dx - .48                                      # Laterne am Pfosten
        lp = Vector((lx, yb + .02, zp - .72))
        k.limb([lp + Vector((0, .08, .5)), lp + Vector((0, 0, .47)), lp + Vector((0, 0, .2))], [.012, .012, .01], iron, sides=5)
        lantern(k, lp, iron, lit)
        marks["lantern"] = lp
    M = Matrix.Translation((loc[0], loc[1], ground_z(loc[0], loc[1]) - .04 if len(loc) < 3 else loc[2])) @ rz(rot)
    ob = k.build(); ob.matrix_world = M
    if lit:
        a = R.light(name + "_win", "AREA", M @ Vector((wx, dy - .12, wz)), M @ Vector((wx, dy - 3, .1)), 42, (1, .52, .2), .8, coll=coll)
        a.data.shape = "SQUARE"
        if porch:
            R.light(name + "_lan", "POINT", M @ (lp + Vector((0, -.02, 0))), (0, 0, 0), 26, (1, .55, .22), .09, coll=coll)

    def roof(x, y, inv=M.inverted(), M=M):
        q = inv @ Vector((x, y, 0))
        return (M @ Vector((q.x, q.y, ridge - abs(q.y) * tp + .12))).z
    marks.update(M=M, roof=roof, ridge=M @ Vector((0, 0, ridge)), door=M @ Vector((dx, yb - .9 if porch else -hd - .6, 0)), front=M @ Vector((0, -hd - 3, 0)))
    return ob, marks


def lantern(k, p, iron, lit=True, s=1.0):
    g = K.glow("lamp", "#ff9440", 1.5) if lit else K.mat("stone", "#39404a", 3, .2)
    p = Vector(p)
    k.limb([p + Vector((0, 0, -.115 * s)), p + Vector((0, 0, .115 * s))], [.062 * s, .07 * s], g, sides=6, jitter=.02)
    for i in range(6):
        a = 2 * math.pi * i / 6 + .5
        d = Vector((math.cos(a), math.sin(a), 0)) * .078 * s
        k.limb([p + d + Vector((0, 0, -.13 * s)), p + d * 1.08 + Vector((0, 0, .13 * s))], [.009 * s, .009 * s], iron, sides=4, jitter=.1)
    k.limb([p + Vector((0, 0, .12 * s)), p + Vector((0, 0, .17 * s)), p + Vector((0, 0, .235 * s))], [.115 * s, .085 * s, .02 * s], iron, sides=6, jitter=.05)
    k.limb([p + Vector((0, 0, -.165 * s)), p + Vector((0, 0, -.12 * s))], [.085 * s, .1 * s], iron, sides=6, jitter=.05)


def chapel(loc, rot, coll=None):
    ob, mk = house("chapel", loc, rot, 77, W=4.4, D=6.0, H=3.1, pitch=50, porch=False, lit=True, chimney=False, coll=coll, tint="wood_dark")
    k = K.Kit("belfry", 78, coll)
    wood, dark = K.mat("wood", "wood_dark", 1.2, 1.0, var=.22), K.mat("wood", "shingle", 1.6, 1.0, var=.3, moss=.5)
    Mw = mk["M"]
    z0, z1 = 0, 7.4
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.plank((sx * .85, sy * .85, z0), (sx * .72, sy * .72, z1), .22, .22, wood)
    for i in range(23):
        z = z0 + .13 + i * .24
        w = .86 - .13 * z / z1
        for q in range(4):
            Q = rz(q * math.pi / 2)
            k.plank(Q @ Vector((-w - .05, -w, z)), Q @ Vector((w + .05, -w, z + k.r.uniform(-.02, .02))), .235, .07, wood, up=Q @ Vector((0, -1, 0)))
    for q in range(4):
        Q = rz(q * math.pi / 2)
        for j in range(6):
            n = 6 - j
            for i in range(n):
                w = 1.12 * (1 - j / 6.3)
                a = Q @ Vector(((-.5 + (i + .5) / n) * 2 * w, -w, z1 + .05 + j * .36)); b = Q @ Vector(((-.5 + (i + .5) / n) * 2 * (w - .2), -w + .22, z1 + .55 + j * .36))
                k.plank(b, a, 2 * w / n * .98, .045, dark, up=Q @ Vector((0, -1, .5)), rough=1.4, seg=2)
    k.limb([(0, 0, z1 + 2.1), (0, 0, z1 + 3.0)], [.035, .025], wood)
    k.limb([(-.22, 0, z1 + 2.72), (.22, 0, z1 + 2.74)], [.028, .028], wood)
    ob2 = k.build(); T = Mw @ Matrix.Translation((0, -3.4, 0)); ob2.matrix_world = T
    b = K.Kit("bell", 79, coll)
    br = K.mat("stone", "#7b6238", 3, .6, rough=.5, spec=.5)
    b.rings([[(math.cos(a) * q, math.sin(a) * q, z) for a in [2 * math.pi * i / 18 for i in range(18)]] for z, q in ((-.62, .40), (-.55, .36), (-.35, .27), (-.12, .22), (0, .1))], br, smooth=True)
    b.ball((0, 0, -.6), .07, br)
    bo = b.build(); bo.matrix_world = T @ Matrix.Translation((0, 0, 6.95))
    mk.update(bell=T @ Vector((0, 0, 6.6)), tower=T)
    return ob, mk


# ------------------------------------------------------------------ Dorf-Requisiten
def fence(pts, coll, seed=5):
    k = K.Kit(f"fence{seed}", seed, coll)
    w = K.mat("wood", "wood", 1.3, 1.0, var=.3, moss=.25)
    for a, b in zip(pts, pts[1:]):
        a, b = Vector((*a, 0)), Vector((*b, 0))
        L = (b - a).length; n = max(1, int(L / 1.5)); d = (b - a) / L; up = d.cross(Vector((0, 0, 1)))
        for i in range(n + 1):
            p = a.lerp(b, i / n); z = ground_z(p.x, p.y)
            k.plank((p.x, p.y, z - .2), (p.x + k.r.uniform(-.1, .1), p.y + k.r.uniform(-.1, .1), z + k.r.uniform(.85, 1.1)), .11, .1, w)
            if i < n:
                q = a.lerp(b, (i + 1) / n); z2 = ground_z(q.x, q.y)
                for h in (.35, .72):
                    if k.r.random() > .14:
                        k.plank((p.x, p.y, z + h + k.r.uniform(-.06, .06)), (q.x, q.y, z2 + h + k.r.uniform(-.08, .08)), .12, .045, w, up=up)
    return k.build()


def well(loc, coll):
    k = K.Kit("well", 90, coll)
    st, w, sh = K.mat("stone", "stone", 1.6, 1.0, var=.25, moss=.45), K.mat("wood", "wood", 1.3, 1.0, var=.2), K.mat("wood", "shingle", 1.6, 1.0, var=.3, moss=.55)
    for j in range(4):
        for i in range(11):
            a = 2 * math.pi * (i + .5 * (j % 2)) / 11
            k.rock((math.cos(a) * .72, math.sin(a) * .72, .1 + j * .2), (.23, .2, .14), st, 9)
    k.ball((0, 0, .5), (.6, .6, .05), K.mat("felt", "#0f0d10", 2, 0), seg=16, rg=6)
    for s in (-1, 1):
        k.plank((s * .82, 0, 0), (s * .8, 0, 1.95), .13, .12, w)
    k.limb([(-.95, 0, 1.5), (0, 0, 1.5), (.95, 0, 1.5)], [.06, .08, .06], w, sides=8)
    for sy in (-1, 1):
        for j in range(3):
            for i in range(6):
                x = -1.02 + i * .39; s0 = j * .28
                k.plank((x, sy * s0 * .82, 2.32 - s0 * .57), (x, sy * (s0 + .4) * .82, 2.35 - (s0 + .4) * .57), .37, .04, sh, up=(0, sy * .57, .82), rough=1.4, seg=2)
    k.limb([(.1, 0, 1.45), (.1, 0, 1.0)], [.012, .012], K.mat("felt", "thread", 5, .3), sides=5)
    k.limb([(.1, 0, .82), (.1, 0, 1.04)], [.1, .13], w, sides=9)
    ob = k.build(); ob.location = (loc[0], loc[1], ground_z(*loc)); return ob


def barrel(k, p, s=1.0):
    w, ir = K.mat("wood", "wood", 1.5, 1.0, var=.25), K.mat("stone", "#38302e", 4, .5)
    p = Vector(p)
    for i in range(12):
        a = 2 * math.pi * i / 12
        d = Vector((math.cos(a), math.sin(a), 0))
        k.limb([p + d * .23 * s, p + d * .285 * s + Vector((0, 0, .36 * s)), p + d * .24 * s + Vector((0, 0, .74 * s))], [.072 * s, .08 * s, .072 * s], w, sides=5, flat=.55, jitter=.05)
    k.ball(p + Vector((0, 0, .69 * s)), (.24 * s, .24 * s, .02), w, seg=14, rg=5)
    for z in (.14, .58):
        k.limb([p + Vector((math.cos(q) * .302 * s, math.sin(q) * .302 * s, z * s)) for q in [j * .5 for j in range(14)]], [.017 * s] * 14, ir, sides=4)


def cart(loc, rot, coll):
    k = K.Kit("cart", 95, coll)
    w, d = K.mat("wood", "wood_warm", 1.3, 1.0, var=.25), K.mat("wood", "wood_dark", 1.3, 1.0, var=.2)
    for i in range(6):
        k.plank((-.5 + i * .2, -.95, .62), (-.5 + i * .2, .95, .6), .19, .05, w, up=(0, 0, 1))
    for s in (-1, 1):
        for z in (.76, .95):
            k.plank((s * .62, -1, z), (s * .64, 1, z), .17, .045, w, up=(s, 0, 0))
        c = Vector((s * .74, .1, .46))
        k.limb([c + Vector((0, math.cos(q) * .46, math.sin(q) * .46)) for q in [j * 2 * math.pi / 16 for j in range(17)]], [.05] * 17, d, sides=5, jitter=.08)
        for q in range(8):
            k.stick(c, c + Vector((0, math.cos(q * .785) * .45, math.sin(q * .785) * .45)), .024, d)
        k.ball(c, (.1, .08, .08), d, seg=10, rg=7)
        k.plank((s * .38, -.9, .55), (s * .34, -2.3, .12), .08, .08, d)
    ob = k.build(); ob.matrix_world = Matrix.Translation((loc[0], loc[1], ground_z(*loc))) @ rz(rot); return ob


def laundry(a, b, coll, seed=96):
    """Wäscheleine: Stofffetzen zwischen zwei Pfosten"""
    k = K.Kit(f"laundry{seed}", seed, coll)
    a, b = Vector(a), Vector(b)
    w, rope = K.mat("wood", "wood", 1.4, 1.0), K.mat("felt", "thread", 5, .3)
    for p in (a, b):
        k.plank((p.x, p.y, ground_z(p.x, p.y) - .2), p + Vector((0, 0, .1)), .1, .1, w)
    f = lambda t: a.lerp(b, t) - Vector((0, 0, .22 * 4 * t * (1 - t)))  # noqa: E731
    k.limb([f(i / 10) for i in range(11)], [.011] * 11, rope, sides=5, jitter=0)
    d = (b - a).normalized()
    M0 = Matrix((d, d.cross(Vector((0, 0, 1))), Vector((0, 0, 1)))).transposed().to_4x4()
    for i, (t, wd, h, c) in enumerate(((.18, .5, .85, "#8f8672"), (.42, .34, .55, "#6b4a44"), (.66, .55, .95, "#7d7a70"), (.86, .26, .45, "#8f8672"))):
        ol = [(-wd / 2, 0), (wd / 2, 0), (wd / 2, -h * .9), (wd * .3, -h * .84), (wd * .12, -h), (-wd * .1, -h * .86), (-wd * .32, -h * .97), (-wd / 2, -h * .88)]
        M = Matrix.Translation(f(t)) @ M0
        k.slab(ol, .015, K.mat("weave", c, 1.6, .9), M, lambda v, i=i: Vector((v.x, v.y + .05 * math.sin(v.x * 14 + i) * min(1, -v.z * 2), v.z)))
    return k.build()


def silk(name, a, b, sag=.12, r=.006, coll=None, side=5):
    """Spinnfaden der Widow (matt, hell), mit ein paar Querfasern"""
    k = K.Kit(name, 200 + side, coll)
    m = K.mat("felt", "silk", 4, .3, var=.1, emit=.22)
    a, b = Vector(a), Vector(b)
    pts = [a.lerp(b, i / 14) - Vector((0, 0, sag * 4 * (i / 14) * (1 - i / 14))) for i in range(15)]
    k.limb(pts, [r * k.r.uniform(.8, 1.25) for _ in pts], m, sides=5, jitter=.1)
    for p in pts[1:-1:2]:
        k.limb([p, p + Vector((k.r.uniform(-.05, .05), k.r.uniform(-.05, .05), -k.r.uniform(.05, .22)))], [r * .5, r * .2], m, sides=4, jitter=0)
    return k.build()


# ------------------------------------------------------------------ Welt
def sky_and_light(moon_dir=(-.36, 1.0, .50), coll=None):
    w = bpy.data.worlds.get("W") or bpy.data.worlds.new("W")
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (.225, .245, .30, 1)          # staubiges Blaugrau, wirkt als weiches Himmelslicht
    bg.inputs[1].default_value = 1.15
    d = Vector(moon_dir).normalized()
    R.light("moon_sun", "SUN", d * 50, (0, 0, 0), 1.55, (.66, .76, 1.0), .09, coll=coll)
    k = K.Kit("moon", 1, coll)
    Mb, _ = K._basis((0, 0, 0), d)
    seg = 40
    k.piece([(0, 0, 0)] + [(math.cos(2 * math.pi * i / seg), math.sin(2 * math.pi * i / seg), 0) for i in range(seg)], [(0, 1 + (i + 1) % seg, 1 + i) for i in range(seg)],
            K.mat("stone", "#e9cfa2", .35, 0, contrast=.7, emit=.62))
    m = k.build(); m.matrix_world = Matrix.Translation(d * 150 + Vector((0, 10, 0))) @ Mb.to_3x3().to_4x4() @ Matrix.Scale(5.4, 4)
    for a in ("visible_diffuse", "visible_glossy", "visible_shadow"):
        setattr(m, a, False)
    return d


def build(coll=None):
    """ganzes Dorf; gibt Marken zurück"""
    coll = coll or C.collection("env")
    rnd = random.Random(4)
    mk = {}
    sky_and_light(coll=coll)
    # Boden
    g = K.Kit("ground", 1, coll)
    nx, ny, x0, y0, sx, sy = 96, 150, -36, -52, 72, 108
    vs = [(x0 + sx * i / nx, y0 + sy * j / ny) for j in range(ny + 1) for i in range(nx + 1)]
    g.piece([(x, y, ground_z(x, y)) for x, y in vs], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)],
            K.mat("ground", "ground", .42, 1.0, contrast=1.15, moss=.50), smooth=True)
    g.build()
    p = K.Kit("path", 2, coll)                             # ausgetretener Weg mit Fahrspuren
    rows, cols = 150, 9
    pv = []
    for j in range(rows + 1):
        y = -48 + 82 * j / rows
        hw_ = 1.25 + .3 * noise.noise(Vector((y * .5, 1, 1)))
        for i in range(cols + 1):
            t = -1 + 2 * i / cols
            x = street_x(y) + t * hw_ + (.12 * noise.noise(Vector((y * 1.7, t * 3, 5))) if abs(t) > .9 else 0)
            rut = -.045 * math.exp(-((abs(t) - .48) / .13) ** 2)
            pv.append((x, y, ground_z(x, y) + (.03 if abs(t) < .85 else -.03) + rut + .015 * noise.noise(Vector((x * 3, y * 3, 2)))))
    p.piece(pv, [(j * (cols + 1) + i, j * (cols + 1) + i + 1, (j + 1) * (cols + 1) + i + 1, (j + 1) * (cols + 1) + i) for j in range(rows) for i in range(cols)],
            K.mat("ground", "path", .6, 1.0, contrast=1.05), smooth=True)
    p.build()
    # Häuser: (x, y, Drehung, Seed, Optionen) – Vorderseiten zur Straße
    H = [("h1", -5.6, 1.5, 90, dict(lit=True, chimney=True)), ("h2", 5.7, 5.2, -90, dict(lit=False, ruin=.35, W=4.9)),
         ("h3", -5.2, 10.6, 90, dict(lit=False, porch=False, W=4.2, pitch=44)), ("h4", 6.3, 13.4, -90, dict(lit=True, W=4.6)),
         ("h5", -5.9, 19.2, 90, dict(lit=True, W=4.8, porch=True)), ("h6", 5.9, 21.6, -90, dict(lit=False, porch=False, pitch=42, ruin=.2)),
         ("cabin", 4.3, -8.2, -24, dict(lit=True, W=4.8))]
    for i, (n, x, y, a, kw) in enumerate(H):
        _, mk[n] = house(n, (x + street_x(y) * .6, y), math.radians(a), 40 + i, coll=coll, **kw)
    _, mk["chapel"] = chapel((street_x(33), 34.5), 0, coll)
    # Zäune, Brunnen, Karren, Wäsche, Fässer
    fence([(-2.9, -4.5), (-3.0, -1.6)], coll, 5); fence([(3.1, .4), (3.3, 2.6)], coll, 6); fence([(-3.3, 5.0), (-3.5, 8.0)], coll, 7)
    fence([(3.5, 8.6), (3.7, 10.8)], coll, 8); fence([(-3.8, 13.4), (-3.9, 16.4)], coll, 9); fence([(4.0, 16.4), (4.1, 18.9)], coll, 11)
    well((street_x(16) + 2.35, 16.2), coll); cart((street_x(6.0) - 2.5, 5.7), .5, coll)
    laundry((-3.3, 4.6, 2.0), (-2.7, 8.3, 1.95), coll)
    bk = K.Kit("barrels", 97, coll)
    for x, y, s in ((3.05, 2.9, 1), (3.6, 3.15, .85), (-3.2, -.2, 1), (3.9, 15.4, 1), (1.2, -10.4, 1.05), (.75, -10.9, .8)):
        barrel(bk, (x, y, ground_z(x, y) - .03), s)
    lp = K.Kit("lampposts", 98, coll)                      # Straßenlaternen
    iron, w = K.mat("stone", "#2d2a2b", 4, .5, rough=.7, spec=.3), K.mat("wood", "wood_dark", 1.3, 1.0)
    for i, (x, y, on) in enumerate(((-2.0, 3.3, True), (2.4, 11.6, True), (-2.35, 17.8, False), (2.1, 24.5, True), (-1.9, -6.0, True))):
        x += street_x(y); z = ground_z(x, y); s = -1 if x > street_x(y) else 1
        lp.plank((x, y, z - .2), (x + .06, y + .04, z + 2.75), .13, .13, w)
        lp.plank((x - .1 * s, y, z + 2.55), (x + .62 * s, y, z + 2.66), .09, .08, w, up=(0, 0, 1))
        q = Vector((x + .52 * s, y, z + 2.27))
        lp.limb([q + Vector((0, 0, .33)), q + Vector((0, 0, .2))], [.012, .012], iron, sides=5)
        lantern(lp, q, iron, on, 1.15)
        if on:
            R.light(f"street{i}", "POINT", q - Vector((0, 0, .02)), (0, 0, 0), 55, (1, .56, .24), .1, coll=coll)
        mk[f"lamp{i}"] = q
    lp.build()
    # Fäden von Haus zu Haus
    S = [((-3.5, 2.4, 3.1), (3.9, 4.6, 2.7)), ((-3.6, 9.6, 2.9), (3.9, 6.4, 3.0)), ((-3.5, 11.6, 2.4), (4.3, 12.2, 2.9)), ((-3.9, 18.1, 3.0), (4.1, 14.8, 2.8)),
         ((-3.9, 20.4, 2.6), (4.2, 20.8, 2.9)), ((-3.6, .4, 2.7), (3.6, 3.7, 3.4)), ((-3.7, 9.8, 3.4), (4.2, 13.9, 3.2)), ((4.1, 22.6, 3.1), (-1.0, 31.0, 5.2))
         ]
    for i, (a, b) in enumerate(S):
        silk(f"silk{i}", a, b, sag=.1 + .05 * (i % 3), coll=coll, side=i)
    # Bäume, Pflanzen, Steine als Instanzen
    pr = C.collection("protos")
    pines, gn, pl, ro = [pine_proto(i, pr) for i in range(3)], [gnarl_proto(i, pr) for i in range(2)], plant_protos(pr), rock_protos(pr)
    for o in pines + gn + pl + ro:
        o.location = (0, 0, -60)
    occupied = [(mk[n]["M"].translation.x, mk[n]["M"].translation.y, 4.0) for n in ("h1", "h2", "h3", "h4", "h5", "h6", "cabin")] + [(street_x(34), 33, 5.5)]
    free = lambda x, y, m: abs(x - street_x(y)) > m and all(math.hypot(x - a, y - b) > c for a, b, c in occupied)  # noqa: E731
    trees = []
    for _ in range(2200):
        if len(trees) >= 235:
            break
        x, y = rnd.uniform(-31, 31), rnd.uniform(-50, 52)
        near = abs(x) < 9.2 and -4 < y < 30
        if near or not free(x, y, (2.7 if y < -16 else 3.4) if y < -4 else 4.5) or any(math.hypot(x - a, y - b) < 2.0 for a, b in trees):
            continue
        trees.append((x, y))
        _inst(rnd.choice(pines), (x, y, ground_z(x, y) - .1), rnd.uniform(0, 6.3), rnd.uniform(.8, 1.45), coll, (rnd.uniform(-.05, .05), rnd.uniform(-.05, .05)))
    for x, y, a, s, i in ((-4.3, -6.6, .5, 1.05, 0), (3.6, 8.9, 2.4, .8, 1), (-8.7, 14.8, 1.0, 1.1, 0), (-7.4, -11.0, 2.0, 1.15, 1), (3.3, 26.4, 4.2, 1.05, 0), (-4.4, 25.6, .2, 1.1, 1)):
        _inst(gn[i], (x, y, ground_z(x, y) - .06), a, s, coll)
    for _ in range(620):
        x, y = rnd.uniform(-11, 11), rnd.uniform(-18, 30)
        d = abs(x - street_x(y))
        if d < 1.35 or not all(math.hypot(x - a, y - b) > 2.6 for a, b, c in occupied):
            continue
        _inst(rnd.choice(pl[3:] * 3 + pl), (x, y, ground_z(x, y) - .02), rnd.uniform(0, 6.3), rnd.uniform(.7, 1.45), coll)
    for _ in range(95):
        x, y = rnd.uniform(-10, 10), rnd.uniform(-18, 30)
        if abs(x - street_x(y)) > 1.5 and all(math.hypot(x - a, y - b) > 2.9 for a, b, c in occupied):
            _inst(rnd.choice(ro), (x, y, ground_z(x, y) - .08), rnd.uniform(0, 6.3), rnd.uniform(.3, 1.1), coll)
    mk["protos"] = dict(rocks=ro, plants=pl, gnarl=gn, pines=pines)
    return mk
