"""Alle Monster der Datenbank (videos/_serie/db20/monsters.json) als handgefertigte 3D-Figuren.

  m = make("raven", pos=(0, 0, 0), seed=3)      Blick nach -Y, Füße auf z = 0 der Position
  m.life(f0, f1)                                eigene Ruhebewegung (Atmen, Kopf, Arme) nach Bewegungsprofil
  m.stare(f, ziel)                              Kopf dreht sich plötzlich zum Punkt
  m.auftritt(f, vor)                            Enthüllung: kommt an die Scheibe, Kopf ruckt, Arme heben sich

Neue Datenbank-Einträge ohne eigenen Bauplan bekommen automatisch einen (generisch): Größe, Farben und Körperbau aus dem
Eintrag, Proportionen aus dem Schlüssel.  Wer es genauer will, schreibt eine Funktion b_<schluessel>(m) dazu.
"""
import json
import math
import os
import random
import re
import zlib

import bpy
from mathutils import Matrix, Vector

from . import core as C
from . import craft as K

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "videos", "_serie", "db20", "monsters.json")
S = (1, -1)
rad = math.radians


def load_db():
    return json.load(open(DB, encoding="utf-8"))["monsters"]


# Bewegungsprofil: (Kopfart, Ausschlag Grad, Dauer einer Bewegung in Bildern, Armschwung Grad, Atemhub)
MOVE = dict(laughing_man=("kipp", 32, 8, 8, .012), tall_one=("langsam", 14, 46, 2, .006), hollow_sister=("dreh", 40, 5, 0, .010), broken_mascot=("raster", 28, 4, 14, .004),
            abomination=("langsam", 14, 24, 10, .030), nightmare=("nick", 16, 40, 3, .012), weeping_girl=("schwank", 10, 44, 5, .010), crawler=("zitter", 9, 3, 12, .014),
            porcelain_doll=("klick", 30, 2, 3, .000), mimic=("kipp", 26, 14, 16, .014), hollow_deer=("dreh", 50, 9, 0, .012), drowned=("schwank", 9, 38, 9, .018),
            scarecrow=("kipp", 22, 18, 5, .003), horned_king=("nick", 12, 30, 4, .014), doctor=("kipp", 20, 22, 4, .010), machine=("raster", 42, 7, 0, .000),
            grinner=("kipp", 34, 40, 6, .018), raven=("zuck", 34, 3, 9, .014), forgotten=("langsam", 5, 50, 6, .024))


class Mon:
    def __init__(self, key, pos=(0, 0, 0), seed=0, coll=None, entry=None):
        self.key, self.coll, self.pos = key, coll or C.collection("dyn"), Vector(pos)
        self.e = entry or {}
        self.r = random.Random(zlib.crc32(key.encode()) + seed)
        self.root = bpy.data.objects.new(f"m_{key}", None)
        C.link(self.root, self.coll)
        self.root.location = self.pos
        self.P, self.piv, self.kits, self.objs = {}, {}, {}, []
        self.arms, self.float, self.eyes = [], 0.0, []
        self.face = Vector((0, -.2, 1.6))                 # Gesichtsmitte für die Nahaufnahme

    def part(self, nm, piv=(0, 0, 0), parent=None):
        """bewegliches Teil mit Drehpunkt; Geometrie wird in Figur-Koordinaten gebaut"""
        o = bpy.data.objects.new(f"m_{self.key}_{nm}", None)
        C.link(o, self.coll)
        o.parent = self.P[parent] if parent else self.root
        o.location = Vector(piv) - (self.piv[parent] if parent else Vector())
        self.P[nm], self.piv[nm] = o, Vector(piv)
        k = self.kits[nm] = K.Kit(f"m_{self.key}_{nm}_k", zlib.crc32((self.key + nm).encode()) % 9999, self.coll)
        if nm.startswith("arm"):
            self.arms.append(nm)
        return k

    def done(self, scale=1.0):
        for nm, k in self.kits.items():
            if k.v:
                o = k.build(self.P[nm]); o.location = -self.piv[nm]
                self.objs.append(o)
        self.scale = scale
        self.root.scale = (scale,) * 3
        return self

    # ------------------------------------------------------------------ Bewegung
    def _rot(self, nm, f, x=0, y=0, z=0, it=None):
        o = self.P[nm]
        o.rotation_euler = (rad(x), rad(y), rad(z))
        o.keyframe_insert("rotation_euler", frame=f)
        if it:
            for fc in o.animation_data.action.fcurves:
                fc.keyframe_points[-1].interpolation = it

    def life(self, f0, f1):
        art, amp, dur, arm, hub = MOVE.get(self.key, ("langsam", 16, 24, 6, .012))
        r, b = self.r, self.P["body"]
        f, i, per = f0 - r.randrange(20), 0, r.randint(26, 36)
        while f <= f1 + per:                                  # Atmen, eigene Phase
            s = hub * (i % 2)
            b.scale = (1 + s, 1 + s * 1.4, 1 + s * .6); b.keyframe_insert("scale", frame=f)
            b.rotation_euler = (rad(1.2 * (i % 2)), rad((1.8 if art == "schwank" else .7) * (1 if i % 4 < 2 else -1)), 0); b.keyframe_insert("rotation_euler", frame=f)
            if self.float:
                self.root.location = self.pos + Vector((0, 0, self.float * (.35 if i % 2 else 0))); self.root.keyframe_insert("location", frame=f)
            f += per; i += 1
        if "head" in self.P:
            f, z, y, x = f0 - 2, r.uniform(-.5, .5) * amp, 0, 0
            self._rot("head", f, 0, 0, z)
            while f <= f1:
                f += r.randint(8, 26) if art not in ("zitter", "zuck") else r.randint(3, 14)
                self._rot("head", f, x, y, z)                 # Pause
                if art in ("kipp",):
                    y, z = r.uniform(-1, 1) * amp, r.uniform(-.5, .5) * amp
                elif art == "nick":
                    x, z = r.uniform(-.2, 1) * amp, r.uniform(-1, 1) * amp
                elif art == "schwank":
                    y, z, x = r.uniform(-1, 1) * amp, r.uniform(-1, 1) * amp, r.uniform(-.4, .8) * amp
                else:
                    z, x = r.uniform(-1, 1) * amp, r.uniform(-.25, .25) * amp
                f += dur
                self._rot("head", f, x, y, z)
        for j, a in enumerate(self.arms):
            f, i = f0 - 3 * j, j
            while f <= f1 + 30:
                self._rot(a, f, arm * (.5 if i % 2 else -.35), 0, 0); f += r.randint(22, 36); i += 1

    def clear_after(self, f):
        """Schlüsselbilder nach f entfernen (vorher Stand festhalten), damit der Auftritt sauber übernimmt"""
        for o in list(self.P.values()) + [self.root]:
            if o.animation_data and o.animation_data.action:
                for fc in o.animation_data.action.fcurves:
                    v = fc.evaluate(f)
                    for kp in reversed([q for q in fc.keyframe_points if q.co.x >= f]):
                        fc.keyframe_points.remove(kp)
                    fc.keyframe_points.insert(f, v)

    def stare(self, f, yaw, dur=4):
        if "head" in self.P:
            self._rot("head", f + dur, 0, 0, yaw)

    def auftritt(self, f, vor=.42, f1=300, bruch=None):
        """f: Stopp. Starre, Kopfruck in die Kamera, dann an die Scheibe, Arme/Beine hoch, schweres Atmen"""
        self.clear_after(f)
        if "head" in self.P:
            cur = [math.degrees(a) for a in self._eval("head", f)]
            self._rot("head", f + 9, *cur)
            self._rot("head", f + 13, 4, 0, 0)
            self._rot("head", f + 40, 7, 0, 0)
            self._rot("head", f + 46, 5, 17 if self.key != "machine" else 0, 0)
            for q in range(f + 60, f1, 22):
                self._rot("head", q, 5, 17 + self.r.uniform(-4, 3) if self.key != "machine" else 0, self.r.uniform(-3, 3))
        self.root.keyframe_insert("location", frame=f + 16)
        self.root.location = self.pos + Vector((0, -vor * .55, 0)); self.root.keyframe_insert("location", frame=f + 27)
        self.root.location = self.pos + Vector((0, -vor * .6, 0)); self.root.keyframe_insert("location", frame=f + 36)
        self.root.location = self.pos + Vector((0, -vor, 0)); self.root.keyframe_insert("location", frame=f + 46)
        if bruch:                                              # Glas bricht: Satz auf die Kamera zu
            self.root.keyframe_insert("location", frame=bruch)
            self.root.location = self.pos + Vector((0, -vor - .85, .04)); self.root.keyframe_insert("location", frame=bruch + 13)
        for q, (x, s) in {f + 16: (0, 1), f + 27: (3, 1), f + 46: (8, 1.03), f + 66: (7, 1.0), f + 84: (8, 1.03), f + 104: (7, 1)}.items():
            b = self.P["body"]
            b.rotation_euler = (rad(x), 0, 0); b.scale = (s, s, 1); b.keyframe_insert("rotation_euler", frame=q); b.keyframe_insert("scale", frame=q)
        for j, a in enumerate(self.arms):
            sx = 1 if "L" in a else -1
            self._rot(a, f + 30 + 3 * j, 0)
            self._rot(a, f + 40 + 5 * j, *self.reach(a, sx))
            self._rot(a, f + 70 + 5 * j, *[v * .93 for v in self.reach(a, sx)])

    def reach(self, a, sx):
        return (-62, 0, sx * 7)

    def _eval(self, nm, f):
        o = self.P[nm]
        return [fc.evaluate(f) for fc in sorted((c for c in o.animation_data.action.fcurves if c.data_path == "rotation_euler"), key=lambda c: c.array_index)]


# ---------------------------------------------------------------------------------------------- Bauteile
def mt(tex, col, sc=2.0, b=.9, **k):
    return K.mat(tex, col, sc, b, **k)


def ring(rx, ry, z, n=22, cy=0.0, cx=0.0):
    return [(cx + math.cos(2 * math.pi * i / n) * rx, cy + math.sin(2 * math.pi * i / n) * ry, z) for i in range(n)]


def tube(k, prof, m, n=22, smooth=True, wave=0.0):
    """Rumpf/Gewand aus Profil (z, rx, ry[, cy[, cx]]); wave: Faltenwurf"""
    rg = []
    for q in prof:
        z, rx, ry = q[:3]
        r = ring(rx, ry, z, n, *(q[3:] if len(q) > 3 else ()))
        if wave:
            c = Vector((q[4] if len(q) > 4 else 0, q[3] if len(q) > 3 else 0, z))
            r = [c + (Vector(p) - c) * (1 + wave * rx * math.sin(i * 2 * math.pi / n * 7 + z * 1.5)) for i, p in enumerate(r)]
        rg.append(r)
    k.rings(rg, m, smooth=smooth)


def eye(k, c, r, col, st=7.0, socket=None, n=1.5):
    c = Vector(c)
    if socket:
        k.ball(c + Vector((0, r * .25, 0)), (r * n, r * .8, r * n), socket, seg=14, rg=9, wob=.08)
    k.ball(c - Vector((0, r * .45, 0)), (r, r * .6, r), K.glow("e" + col.strip("#") + str(st), col, st), seg=12, rg=8, wob=0)


def eyeball(k, c, r, iris="#14161a", white="#ece8dc", look=(0, 0)):
    c = Vector(c)
    k.ball(c, r, mt("stone", white, 5, .1, var=0, contrast=.3, rough=.25, spec=.5, emit=.25), seg=16, rg=10, wob=0)
    k.ball(c + Vector((look[0] * r, -r * .72, look[1] * r)), (r * .42, r * .36, r * .42), mt("stone", iris, 5, 0, var=0, contrast=.2, rough=.2, spec=.6), seg=12, rg=8, wob=0)


def teeth(k, c, w, n, h, m, curve=.0, y=0.0, up=True):
    """Zahnreihe um c, Breite w, gebogen (Lächeln)"""
    for i in range(n):
        t = -1 + 2 * (i + .5) / n
        p = Vector(c) + Vector((t * w / 2, y * t * t, curve * t * t))
        a = h * k.r.uniform(.75, 1.2)
        k.limb([p, p + Vector((k.r.uniform(-.1, .1) * a, 0, -a if up else a))], [w / n * .55, w / n * .22], m, sides=5, jitter=.12)


def hand(k, p, d, m, n=4, L=.16, r=.012, spread=.5, claw=None):
    p, d = Vector(p), Vector(d).normalized()
    side = Vector((1, 0, 0)) if abs(d.x) < .8 else Vector((0, 0, 1))
    side = (side - d * side.dot(d)).normalized()
    k.ball(p, (r * 2.6, r * 2.2, r * 3), m, seg=10, rg=7, wob=.15)
    for i in range(n):
        t = -1 + 2 * i / max(1, n - 1)
        q1 = p + side * t * r * 2.4 + (d + side * t * spread * .5).normalized() * L * .5
        q2 = q1 + (d + side * t * spread * .25 + Vector((0, -.25, 0))).normalized() * L * .5
        k.limb([p + side * t * r * 1.6, q1, q2], [r, r * .85, r * .35], m, sides=5, jitter=.1)
        if claw:
            k.limb([q2 - d * .01, q2 + (d + Vector((0, -.3, 0))) * L * .22], [r * .7, .001], claw, sides=5, jitter=.05)


def legs(k, z, x, r, m, foot=None, fl=.24, y=0.0):
    for s in S:
        k.limb([(s * x * .7, y, z), (s * x, y - .02, z * .52), (s * x, y + .01, .06)], [r * 1.15, r, r * .8], m, sides=9, jitter=.07, smooth=True)
        if foot:
            k.ball((s * x, y - fl * .3, .055), (r * 1.25, fl * .55, .062), foot, seg=14, rg=9, wob=.08)


def arm(m, side, sh, el, wr, r, mat, hnd=None, n=4, L=.16, hr=.013, claw=None, parent="body", cuff=None):
    k = m.part("arm" + side, sh, parent)
    k.limb([sh, el, wr], [r * 1.1, r, r * .75], mat, sides=9, jitter=.07, smooth=True)
    k.ball(sh, r * 1.32, mat, seg=14, rg=10, wob=.06)
    if cuff:
        k.limb([Vector(wr).lerp(Vector(el), .12), wr], [r * 1.15, r * 1.2], cuff, sides=10, jitter=.05)
    if hnd:
        hand(k, wr, Vector(wr) - Vector(el), hnd, n, L, hr, claw=claw)
    return k


def fringe(k, z, rx, ry, n, L, m, w=.05, cy=0.0):
    for i in range(n):
        a = 2 * math.pi * i / n + k.r.uniform(-.1, .1)
        p = Matrix.Translation((math.cos(a) * rx, math.sin(a) * ry + cy, z)) @ Matrix.Rotation(a + math.pi / 2, 4, "Z")
        l = L * k.r.uniform(.5, 1.3)
        k.slab([(-w, .05), (w, .05), (w * .6, -l * .6), (.0, -l), (-w * .7, -l * .7)], .012, m, p)


# ---------------------------------------------------------------------------------------------- 20 Baupläne
def b_laughing_man(m):
    white, mint, blk, red = mt("carved", "#e4dccb", 3, .7, var=.03), mt("weave", "#7fae9c", 3, .8), mt("felt", "#191a1f", 3, .6), mt("carved", "#a3242c", 3, .6)
    cream = mt("weave", "#dcd3bd", 3, .8)
    b = m.part("body", (0, 0, .95))
    legs(b, 1.0, .11, .062, mint)
    for s in S:
        b.ball((s * .13, -.14, .075), (.095, .235, .08), red, seg=18, rg=12, wob=.05)
        for i in range(5):
            b.limb([(s * .11, -.0, .28 + i * .14), (s * .11, -.0, .34 + i * .14)], [.068, .068], cream, sides=9, jitter=.04)
    tube(b, ((.93, .12, .09), (1.0, .15, .11), (1.3, .17, .12), (1.52, .18, .12), (1.6, .10, .09)), mint)
    for i in range(5):
        for j in range(4):
            if (i + j) % 2:
                a = -math.pi / 2 + (j - 1.5) * .55
                M = Matrix.Translation((math.cos(a) * .172, math.sin(a) * .125, 1.06 + i * .105)) @ Matrix.Rotation(a + math.pi / 2, 4, "Z")
                b.slab([(-.043, -.05), (.043, -.05), (.043, .05), (-.043, .05)], .01, cream, M)
    for z in (1.12, 1.27, 1.42):
        b.ball((0, -.135, z), .026, red, seg=10, rg=7)
    for i in range(16):
        a = 2 * math.pi * i / 16
        M = Matrix.Translation((math.cos(a) * .13, math.sin(a) * .12, 1.6)) @ Matrix.Rotation(a + math.pi / 2, 4, "Z") @ Matrix.Rotation(-1.2, 4, "X")
        b.slab([(-.04, 0), (.04, 0), (.055, .12), (0, .15), (-.055, .12)], .012, blk, M)
    for s, n in ((1, "L"), (-1, "R")):
        arm(m, n, (s * .2, 0, 1.52), (s * .29, .03, 1.16), (s * .27, -.06, .82), .05, mint if s > 0 else cream, white, 4, .2, .02)
    h = m.part("head", (0, 0, 1.64), "body")
    c = Vector((0, -.02, 1.85)); m.face = c
    h.ball(c, (.17, .165, .215), white, seg=26, rg=18, wob=.05, sharp=.015)
    for s in S:
        h.slab([(0, .085), (.038, 0), (0, -.085), (-.038, 0)], .014, blk, Matrix.Translation(c + Vector((s * .068, -.158, .045))))
        eye(h, c + Vector((s * .068, -.165, .045)), .019, "#ffe27a", 6)
        h.ball(c + Vector((s * .17, .03, .06)), (.05, .08, .09), red, seg=12, rg=8, wob=.35, freq=5)
    h.ball(c + Vector((0, -.185, -.01)), .034, red, seg=12, rg=8)
    h.slab([(-.125, .0), (-.06, -.05), (0, -.062), (.06, -.05), (.125, 0), (.07, -.10), (0, -.12), (-.07, -.10)], .03, blk, Matrix.Translation(c + Vector((0, -.135, -.045))), lambda q: q + Vector((0, 4.5 * q.x * q.x, 0)))
    teeth(h, c + Vector((0, -.165, -.103)), .19, 11, .034, mt("carved", "#cdb35c", 5, .3), .045, .05)
    h.limb([c + Vector((.02, -.165, .19)), c + Vector((.05, -.172, .1)), c + Vector((.03, -.172, .0)), c + Vector((.07, -.16, -.05))], [.003, .006, .004, .002], blk, sides=4)
    hat = Matrix.Translation(c + Vector((.03, .02, .19))) @ Matrix.Rotation(rad(12), 4, "Y")
    h.rings([[hat @ Vector(p) for p in ring(r, r, z)] for z, r in ((0, .19), (.018, .195), (.02, .125), (.12, .12), (.17, .08), (.18, .02))], blk, smooth=True)
    h.rings([[hat @ Vector(p) for p in ring(r, r, z)] for z, r in ((.02, .129), (.05, .127))], red, smooth=True)


def b_tall_one(m):
    suit, skin, tie, sh = mt("weave", "#1d1f27", 3, .7), mt("carved", "#a9aeb4", 2, .5, var=.03), mt("felt", "#4b5262", 4, .6), mt("weave", "#c9ced6", 4, .4)
    b = m.part("body", (0, 0, 1.3))
    legs(b, 1.42, .09, .068, suit, suit, .26)
    tube(b, ((1.32, .15, .10), (1.5, .145, .10), (1.85, .17, .115), (2.12, .205, .115), (2.2, .10, .08), (2.3, .052, .055)), suit)
    b.slab([(-.05, .30), (.05, .30), (0, 0)], .012, sh, Matrix.Translation((0, -.115, 1.86)) @ Matrix.Rotation(-.02, 4, "X"))
    b.slab([(-.017, .24), (.017, .24), (.024, -.08), (0, -.12), (-.024, -.08)], .012, tie, Matrix.Translation((0, -.128, 1.9)))
    for s in S:
        b.slab([(0, .3), (s * .075, .24), (s * .09, .1), (0, -.1)], .014, mt("weave", "#2b2e3a", 3, .7), Matrix.Translation((s * .035, -.115, 1.86)))
    for s, n in ((1, "L"), (-1, "R")):
        arm(m, n, (s * .22, 0, 2.1), (s * .29, .04, 1.45), (s * .27, -.05, .86), .048, suit, skin, 5, .3, .013, cuff=sh)
    h = m.part("head", (0, 0, 2.28), "body")
    c = Vector((0, -.02, 2.5)); m.face = c
    h.ball(c, (.125, .14, .195), skin, seg=26, rg=18, wob=.05)
    dk = mt("felt", "#3a3c42", 4, .3)
    ln = [c + Vector((0, -.14 * math.sqrt(max(.01, 1 - (z / .195) ** 2)) - .003, z)) for z in [-.15 + .025 * i for i in range(14)]]
    h.limb(ln, [.004] * 14, dk, sides=4); h.stitches(ln, (0, -1, 0), dk, .045, .003, .03, 0)
    for s in S:
        h.ball(c + Vector((s * .05, -.112, .035)), (.034, .02, .028), mt("carved", "#8d9299", 2, .5), seg=12, rg=8)


def b_hollow_sister(m):
    hab, un, col, veil, sk, gold = mt("weave", "#6a6872", 2.2, 1), mt("felt", "#4a3560", 2, .8), mt("carved", "#e6dfcf", 3, .6), mt("weave", "#83818c", 2.2, 1), mt("carved", "#a5a2a4", 3, .6), mt("stone", "#c9a24a", 5, .3, rough=.4, spec=.5)
    m.float = .16
    b = m.part("body", (0, 0, 1.0))
    tube(b, ((.24, .37, .33), (.5, .32, .28), (.95, .235, .19), (1.3, .19, .14), (1.52, .20, .13), (1.62, .10, .09)), hab, n=36, wave=.16)
    b.slab([(-.07, .72), (.07, .72), (.12, -.42), (-.12, -.42)], .02, un, Matrix.Translation((0, -.25, .82)) @ Matrix.Rotation(-.17, 4, "X"))
    fringe(b, .27, .34, .30, 20, .24, hab)
    tube(b, ((1.5, .20, .15), (1.56, .215, .16), (1.62, .12, .11)), col)
    for s in S:
        b.limb([(s * .2, 0, 1.46), (s * .27, -.08, 1.2), (s * .05, -.27, 1.12)], [.07, .085, .065], hab, sides=10, jitter=.08, smooth=True)
        hand(b, (s * .025, -.31, 1.12), (-s * .1, -.15, 1), sk, 4, .17, .012, .2)
    b.limb([(-.02, -.31, 1.05), (0, -.29, .8), (.03, -.285, .62)], [.006] * 3, gold, sides=5)
    for i, x in enumerate((-.04, .03, .08)):
        z = .66 - i * .05
        b.limb([(x, -.3, z), (x, -.3, z - .13)], [.008, .008], gold, sides=5); b.limb([(x, -.3, z - .12), (x + .035, -.3, z - .12)], [.008, .008], gold, sides=5)
        b.limb([(x + .025 * math.cos(a), -.3, z + .02 + .025 * math.sin(a)) for a in [i * .7 for i in range(10)]], [.006] * 10, gold, sides=4)
    h = m.part("head", (0, 0, 1.6), "body")
    c = Vector((0, -.02, 1.82)); m.face = c
    h.ball(c, (.12, .115, .17), mt("felt", "#040405", 2, 0, contrast=.2), seg=18, rg=12)
    h.ball(c + Vector((0, .025, .02)), (.205, .195, .27), veil, seg=30, rg=20, wob=.07, cut=lambda v: v.y > -.1 or v.z > .13)
    h.slab([(-.13, .14), (.13, .14), (.12, -.10), (.05, -.16), (-.02, -.09), (-.12, -.15)], .008, mt("weave", "#77757f", 4, .8), Matrix.Translation(c + Vector((0, -.185, .06))), lambda q: q + Vector((0, 3.5 * q.x * q.x + .01 * math.sin(q.x * 60), 0)))
    tube(h, ((1.45, .27, .2, .03), (1.6, .225, .18, .03), (1.75, .195, .165, .04)), veil, n=28, wave=.2)


def b_broken_mascot(m):
    fur, bel, red, yel, met, blk = mt("felt", "#8fb3c9", 1.6, 1, contrast=1.3), mt("felt", "#dccfae", 1.6, 1), mt("felt", "#c84f3c", 2, .9), mt("felt", "#e8c860", 2, .9), mt("stone", "#6c727a", 4, .4, rough=.45, spec=.5), mt("felt", "#15161a", 3, .4)
    b = m.part("body", (0, 0, .75))
    for s in S:
        b.limb([(s * .17, 0, .75), (s * .2, 0, .4), (s * .2, 0, .1)], [.17, .15, .155], fur, sides=12, jitter=.05, smooth=True)
        b.ball((s * .21, -.08, .09), (.17, .24, .10), fur, wob=.08)
    b.ball((0, 0, 1.02), (.40, .33, .46), fur, seg=28, rg=20, wob=.06)
    b.ball((0, -.09, .98), (.29, .27, .36), bel, seg=24, rg=16, wob=.05)
    for s in S:
        for j in range(5):
            t = (j - .5) * .21
            a = -math.pi / 2 + s * (.78 + .1 * abs(j - 2))
            for q in range(4):
                aa = a + s * q * .24; z = .70 + j * .155
                w = math.sqrt(max(.05, 1 - ((z - 1.02) / .47) ** 2))
                M = Matrix.Translation((math.cos(aa) * .415 * w, math.sin(aa) * .345 * w, z)) @ Matrix.Rotation(aa + math.pi / 2, 4, "Z")
                b.slab([(-.06, -.085), (.06, -.085), (.06, .085), (-.06, .085)], .022, yel if j % 2 else red, M)
    b.ball((0, -.345, .86), (.115, .04, .115), met, seg=18, rg=10, wob=.02)
    for i in range(12):
        b.ball((.055 * ((i % 4) - 1.5) * .9, -.382, .81 + .045 * (i // 4)), .012, blk, seg=7, rg=5)
    b.slab([(-.1, -.035), (.1, -.03), (.1, .035), (-.1, .03)], .015, bel, Matrix.Translation((.2, -.335, 1.2)) @ Matrix.Rotation(.35, 4, "Z"))
    for s, n in ((1, "L"), (-1, "R")):
        k = arm(m, n, (s * .36, 0, 1.28), (s * .55, -.02, 1.0), (s * .52, -.14, .74), .11, fur)
        k.ball((s * .52, -.16, .7), (.12, .11, .12), bel, wob=.08)
        for q in (-1, 0, 1):
            k.limb([(s * .52 + q * .07, -.19, .67), (s * .52 + q * .1, -.24, .56)], [.045, .03], bel, sides=8, smooth=True)
    h = m.part("head", (0, 0, 1.42), "body")
    c = Vector((0, -.04, 1.72)); m.face = c
    h.ball(c, (.33, .30, .33), fur, seg=30, rg=20, wob=.05)
    e = Matrix.Translation(c + Vector((.36, .06, .03))) @ Matrix.Rotation(rad(-22), 4, "Z")
    o = [(math.cos(a) * .2, math.sin(a) * .25) for a in [i * math.pi / 8 for i in range(16)]]
    h.slab(o, .05, fur, e, smooth=True); h.slab([(x * .7, z * .7) for x, z in o], .062, mt("felt", "#d99aa0", 2, .8), e, smooth=True)
    for i, (p, q) in enumerate((((-.3, .03, .1), (-.47, .04, .2)), ((-.47, .04, .2), (-.42, .03, .33)), ((-.31, .03, 0), (-.5, .02, -.02)), ((-.5, .02, -.02), (-.56, 0, .09)))):
        h.limb([c + Vector(p), c + Vector(q)], [.02, .016], met, sides=6, jitter=.04); h.ball(c + Vector(q), .028, met, seg=9, rg=6)
    eyeball(h, c + Vector((.12, -.255, .07)), .075, look=(.1, -.1))
    h.ball(c + Vector((-.13, -.25, .07)), (.08, .05, .085), blk, wob=.15)
    h.limb([c + Vector((-.13, -.29, .05)), c + Vector((-.17, -.34, -.08)), c + Vector((-.15, -.34, -.2))], [.008] * 3, red, sides=5)
    eyeball(h, c + Vector((-.15, -.35, -.25)), .065, look=(.2, -.3))
    h.limb([c + Vector((0, -.27, -.0)), c + Vector((0, -.42, -.1)), c + Vector((.02, -.43, -.27)), c + Vector((.05, -.36, -.44)), c + Vector((.07, -.38, -.52))], [.1, .085, .07, .058, .05], fur, sides=12, jitter=.05, smooth=True)
    for i in range(1, 7):
        h.limb([c + Vector((0, -.425 - .004 * i, -.09 - .05 * i)) + Vector((-.07 + .003 * i, .01, 0)), c + Vector((0, -.5 + .012 * i, -.09 - .05 * i)), c + Vector((.07, -.415, -.09 - .05 * i))], [.005] * 3, mt("felt", "#5f8299", 3, .5), sides=4)
    h.slab([(-.2, .03), (0, -.03), (.2, .03), (.12, -.09), (0, -.12), (-.12, -.09)], .03, blk, Matrix.Translation(c + Vector((0, -.262, -.15))), lambda q: q + Vector((0, 1.6 * q.x * q.x, 0)))
    teeth(h, c + Vector((0, -.285, -.145)), .32, 12, .045, bel, .05, .06)


def b_abomination(m):
    fl, bone, rust, dk = mt("carved", "#a08c84", 1.3, 1.1, contrast=1.4), mt("carved", "#e8dfc8", 3, .7), mt("carved", "#6b3b2a", 3, .7), mt("felt", "#1a1214", 3, .3)
    b = m.part("body", (0, 0, .85))
    for s, r in ((1, .13), (-1, .17)):
        b.limb([(s * .2, 0, .95), (s * .24, -.05, .5), (s * .23, 0, .08)], [r * 1.25, r, r * .95], fl, sides=11, jitter=.12, smooth=True)
        b.ball((s * .24, -.1, .08), (.15, .24, .09), fl, wob=.15)
        for i in (-1, 0, 1):
            b.ball((s * .24 + i * .08, -.31, .06), .04, bone, seg=8, rg=6)
    b.ball((0, .02, 1.15), (.42, .34, .42), fl, seg=28, rg=20, wob=.16, freq=2.5)
    b.ball((-.12, .08, 1.62), (.52, .40, .44), fl, seg=30, rg=20, wob=.18, freq=2.2)
    b.ball((-.24, .16, 1.9), (.32, .28, .24), fl, seg=20, rg=14, wob=.2)
    for i in range(7):
        a = .5 + i * .33
        b.limb([(-.45 + i * .12, .28, 1.95 + .1 * math.sin(a * 2)), (-.48 + i * .125, .42, 2.12 + .13 * math.sin(a * 2))], [.045, .004], bone, sides=6, jitter=.15)
    b.ball((.1, -.33, 1.42), (.12, .07, .14), K.glow("abo", "#a6e02c", 1.1), seg=16, rg=11, wob=.3, freq=3)
    for i in range(9):
        a = i * .7
        b.limb([(.1 + .1 * math.cos(a), -.34, 1.42 + .12 * math.sin(a)), (.1 + .2 * math.cos(a + .2), -.33, 1.42 + .24 * math.sin(a + .2))], [.022, .006], fl, sides=6, jitter=.2)
    b.limb([(-.22, -.18, 1.84), (0, -.32, 1.78), (.2, -.2, 1.84)], [.05, .05, .05], rust, sides=6)
    for i in range(6):
        b.limb([(-.12 + i * .05, -.35, 1.12 - .01 * i), (-.11 + i * .05, -.355, 1.0)], [.008, .005], dk, sides=4)
    k = m.part("armR", (-.5, 0, 1.72), "body")
    k.limb([(-.42, 0, 1.72), (-.72, -.06, 1.3), (-.68, -.2, .78), (-.62, -.26, .38)], [.27, .23, .21, .17], fl, sides=13, jitter=.1, smooth=True)
    for i in range(5):
        z = 1.62 - i * .24; x = -.66 - .1 * math.sin(i * .8)
        k.limb([(x, -.16 - .04 * i, z), (x - .13, -.27 - .045 * i, z + .06)], [.1, .012], bone, sides=7, jitter=.15)
    k.limb([(-.68, -.2, .66), (-.65, -.23, .56)], [.225, .225], rust, sides=14, jitter=.03)
    for i in range(4):
        x = -.74 + i * .08
        k.limb([(x, -.3, .36), (x + .01, -.4, .2), (x + .02, -.36, .05)], [.055, .045, .02], fl, sides=8, smooth=True); k.limb([(x + .02, -.36, .1), (x + .03, -.42, .0)], [.03, .002], bone, sides=6)
    arm(m, "L", (.36, 0, 1.66), (.47, 0, 1.36), (.4, -.2, 1.15), .06, fl, fl, 4, .16, .015, bone)
    h = m.part("head", (.06, -.12, 1.92), "body")
    c = Vector((.08, -.26, 2.04)); m.face = c
    h.ball(c, (.17, .17, .2), fl, seg=24, rg=16, wob=.15)
    eye(h, c + Vector((.07, -.15, .05)), .024, "#c6f05a", 8, dk)
    h.ball(c + Vector((-.075, -.14, .05)), (.05, .04, .04), fl, wob=.3); h.stitches([c + Vector((-.12, -.17, .05)), c + Vector((-.03, -.18, .045))], (0, -1, 0), dk, .04, .004, .02, 0)
    h.slab([(-.1, .0), (0, .025), (.11, .015), (.08, -.06), (0, -.075), (-.08, -.055)], .03, dk, Matrix.Translation(c + Vector((0, -.16, -.08))), lambda q: q + Vector((0, 4 * q.x * q.x, 0)))
    teeth(h, c + Vector((0, -.18, -.07)), .17, 6, .045, bone, 0, .03); teeth(h, c + Vector((.02, -.18, -.145)), .13, 4, .05, bone, 0, .03, False)


def b_nightmare(m):
    co, hat, sm = mt("felt", "#2f2848", 1.8, 1, contrast=1.3), mt("felt", "#241f38", 2, .9), mt("felt", "#17131f", 2, .8)
    b = m.part("body", (0, 0, .9))
    tube(b, ((.16, .52, .42), (.5, .42, .34), (1.0, .29, .22), (1.4, .24, .17), (1.66, .27, .16), (1.78, .12, .10)), co, n=40, wave=.22)
    fringe(b, .2, .49, .40, 26, .34, sm, .055)
    b.limb([(0, -.17, 1.7), (.01, -.25, 1.1), (0, -.41, .3)], [.012] * 3, sm, sides=5)
    for s in S:
        b.slab([(0, .24), (s * .17, .2), (s * .13, -.12), (s * .02, -.3)], .025, hat, Matrix.Translation((s * .03, -.19, 1.52)) @ Matrix.Rotation(-.08, 4, "X"))
        b.limb([(s * .03, -.1, 1.72), (s * .15, -.06, 1.84), (s * .16, .06, 1.9)], [.05, .06, .03], co, sides=8)
    for s, n in ((1, "L"), (-1, "R")):
        arm(m, n, (s * .27, 0, 1.6), (s * .40, .02, 1.2), (s * .36, -.12, .86), .075, co, sm, 4, .3, .014)
    h = m.part("head", (0, 0, 1.76), "body")
    c = Vector((0, -.02, 1.92)); m.face = c
    h.ball(c, (.125, .13, .17), mt("felt", "#08070c", 2, 0, contrast=.2), seg=18, rg=12)
    for s in S:
        eye(h, c + Vector((s * .048, -.128, .01)), .017, "#b98cff", 14)
    T = Matrix.Translation(c + Vector((0, 0, .09))) @ Matrix.Rotation(rad(7), 4, "X")
    h.rings([[T @ (Vector(p) + Vector((0, 0, .03 * math.sin(3 * math.atan2(p[1], p[0]) + 1) * (r > .3)))) for p in ring(r, r * .92, z, 30)] for z, r in ((.0, .40), (.02, .41), (.035, .19), (.2, .165), (.29, .14), (.30, .08), (.27, .02))], hat, smooth=True)
    h.rings([[T @ Vector(p) for p in ring(r, r * .92, z, 30)] for z, r in ((.03, .197), (.075, .188))], mt("felt", "#5a3f88", 3, .8), smooth=True)


def b_weeping_girl(m):
    dr, hair, sk = mt("weave", "#c4cace", 2.4, 1), mt("wood", "#15141a", 3, 1, contrast=1.2), mt("carved", "#b9c3ca", 3, .5)
    m.float = .22
    b = m.part("body", (0, 0, 1.1))
    for s in S:
        b.limb([(s * .06, 0, .75), (s * .065, .0, .42), (s * .06, -.02, .2)], [.045, .036, .026], sk, sides=8, smooth=True)
        b.limb([(s * .06, -.01, .21), (s * .065, -.07, .08)], [.03, .018], sk, sides=8, smooth=True)
    tube(b, ((.5, .29, .23), (.8, .235, .185), (1.1, .165, .125), (1.33, .15, .11), (1.42, .07, .06)), dr, n=32, wave=.25)
    fringe(b, .53, .27, .215, 18, .12, dr, .045)
    dk = mt("felt", "#0a0b0e", 4, .2)
    for i in range(7):
        x = -.12 + i * .04
        b.limb([(x, -.15 - .02 * (i % 2), 1.0), (x + .005, -.21, .74), (x, -.24, .55 + .05 * (i % 3))], [.007, .006, .002], dk, sides=4)
    for s, n in ((1, "L"), (-1, "R")):
        arm(m, n, (s * .15, 0, 1.33), (s * .21, .0, 1.05), (s * .2, -.05, .78), .034, sk, sk, 4, .13, .009)
    h = m.part("head", (0, 0, 1.4), "body")
    c = Vector((0, 0, 1.58)); m.face = c
    h.ball(c, (.125, .13, .165), sk, seg=18, rg=12)
    h.ball(c + Vector((0, .01, .02)), (.15, .155, .18), hair, seg=24, rg=16, wob=.05, cut=lambda v: v.z > -.03)
    eye(h, c + Vector((.04, -.158, -.01)), .012, "#bfe6ff", 10)
    for ring_, (R, cnt) in enumerate(((.145, 34), (.165, 26))):
        for i in range(cnt):
            a = 2 * math.pi * i / cnt + ring_ * .1
            if ring_ and abs(a - 3 * math.pi / 2 - .22) < .09:
                continue
            L = h.r.uniform(.75, 1.02); w = h.r.uniform(-.05, .05); d = Vector((math.cos(a), math.sin(a), 0))
            h.limb([c + d * R * .55 + Vector((0, 0, .15)), c + d * R + Vector((0, 0, .03)), c + d * (R + .02) + Vector((w * .5, 0, -L * .45)), c + d * (R * .92) + Vector((w, 0, -L))], [.017, .021, .016, .003], hair, sides=5, jitter=.12, smooth=True)


def b_crawler(m):
    sh, oc, man, leg = mt("carved", "#4a3b28", 1.8, .9, rough=.45, spec=.5, contrast=1.2), mt("carved", "#a8762a", 2, .8, rough=.5, spec=.4), mt("carved", "#d8c9a0", 3, .6), mt("bark", "#8b6428", 2, .9)
    b = m.part("body", (0, .3, .3))
    path = [Vector((0, .55, .16)), Vector((.05, .42, .34)), Vector((-.03, .34, .62)), Vector((.04, .30, .92)), Vector((-.02, .24, 1.22)), Vector((.02, .12, 1.50)), Vector((0, -.04, 1.74))]
    for i, p in enumerate(path):
        r = .30 - .012 * i - .035 * (i == 6)
        b.ball(p, (r, .21, .19), sh, seg=22, rg=14, wob=.05, sharp=.02)
        b.ball(p + Vector((0, -.06, 0)), (r * .78, .2, .125), oc, seg=18, rg=11, wob=.06)
        for s in S:
            b.ball(p + Vector((s * r * .62, -.19, .0)), .032, K.glow("crw", "#ff7a1a", 3.2), seg=10, rg=7, wob=.1)
            q = p + Vector((s * r * .85, -.05, 0))
            z = max(.04, p.z - .42)
            b.limb([q, q + Vector((s * .26, -.12, .20)), q + Vector((s * .42, -.24, .02)), Vector((q.x + s * .44, q.y - .30, z))], [.04, .034, .026, .005], leg, sides=7, jitter=.08)
    h = m.part("head", (0, -.06, 1.82), "body")
    c = Vector((0, -.18, 1.98)); m.face = c
    h.ball(c, (.21, .19, .19), sh, seg=22, rg=14, wob=.05, sharp=.025)
    h.ball(c + Vector((0, -.05, .05)), (.17, .16, .15), oc, seg=18, rg=12, wob=.05)
    for s in S:
        h.limb([c + Vector((s * .12, -.12, -.08)), c + Vector((s * .2, -.26, -.17)), c + Vector((s * .13, -.34, -.28)), c + Vector((s * .02, -.33, -.33))], [.05, .045, .03, .004], man, sides=8, jitter=.06)
        for q in (.35, .6):
            h.limb([c + Vector((s * .18, -.24 - q * .12, -.12 - q * .16)), c + Vector((s * .1, -.27 - q * .12, -.13 - q * .17))], [.018, .002], man, sides=5)
        h.limb([c + Vector((s * .08, -.05, .16)), c + Vector((s * .2, -.12, .45)), c + Vector((s * .42, -.2, .62)), c + Vector((s * .62, -.3, .55))], [.014, .011, .008, .003], oc, sides=5, jitter=.05, smooth=True)
    h.ball(c + Vector((0, -.17, -.12)), (.08, .05, .06), mt("felt", "#120c08", 3, .2), wob=.2)
    h.ball(c + Vector((0, -.2, -.12)), .022, K.glow("crw", "#ff7a1a", 3.2), seg=8, rg=6)


def b_porcelain_doll(m):
    por, dr, hair, lace, dk, bt = mt("stone", "#efe8df", 3, .15, var=.02, contrast=.4, rough=.3, spec=.5), mt("felt", "#c08a96", 2, .9), mt("wood", "#b8532e", 3, 1), mt("knit", "#e9e2d4", 5, .8), mt("felt", "#0b0809", 3, .2), mt("carved", "#3b2422", 3, .6)
    b = m.part("body", (0, 0, .8))
    for s in S:
        b.limb([(s * .09, 0, .75), (s * .095, 0, .48)], [.055, .045], por, sides=12, jitter=.01, smooth=True); b.ball((s * .095, -.005, .44), .05, por, seg=14, rg=10, wob=0)
        b.limb([(s * .095, 0, .40), (s * .095, 0, .22)], [.045, .04], por, sides=12, jitter=.01, smooth=True)
        b.limb([(s * .095, 0, .24), (s * .095, 0, .07)], [.052, .058], bt, sides=12, jitter=.03, smooth=True); b.ball((s * .095, -.05, .05), (.058, .11, .05), bt, wob=.04)
    tube(b, ((.52, .40, .34), (.60, .37, .315), (.85, .22, .18), (.95, .14, .11), (1.15, .155, .115), (1.24, .07, .06), (1.32, .045, .045)), dr, n=40, wave=.18)
    for z, r in ((.52, .405), (.60, .375)):
        for i in range(34):
            a = 2 * math.pi * i / 34
            b.ball((math.cos(a) * r, math.sin(a) * r * .85, z), (.045, .03, .04), lace, seg=8, rg=6)
    for i in range(14):
        a = 2 * math.pi * i / 14
        b.ball((math.cos(a) * .11, math.sin(a) * .09, 1.225), (.045, .04, .03), lace, seg=8, rg=6)
    b.ball((0, -.115, 1.2), .022, mt("stone", "#5fa0d8", 3, .1, rough=.2, spec=.6), seg=10, rg=7)
    for s, n in ((1, "L"), (-1, "R")):
        k = m.part("arm" + n, (s * .17, 0, 1.17), "body")
        k.ball((s * .185, 0, 1.13), (.085, .08, .085), dr, wob=.1)
        k.limb([(s * .2, 0, 1.08), (s * .235, 0, .93)], [.036, .032], por, sides=12, jitter=.01, smooth=True); k.ball((s * .238, 0, .9), .038, por, seg=12, rg=9, wob=0)
        k.limb([(s * .24, -.01, .87), (s * .235, -.09, .70)], [.032, .026], por, sides=12, jitter=.01, smooth=True); hand(k, (s * .235, -.1, .67), (0, -.3, -1), por, 4, .1, .01)
    h = m.part("head", (0, 0, 1.3), "body")
    c = Vector((0, -.02, 1.52)); m.face = c
    h.ball(c, (.185, .175, .215), por, seg=30, rg=20, wob=.015)
    for s in S:
        eyeball(h, c + Vector((s * .072, -.143, .035)), .042, "#3f86c6")
        h.limb([c + Vector((s * .03, -.178, .1)), c + Vector((s * .075, -.172, .115)), c + Vector((s * .12, -.148, .098))], [.004, .006, .003], hair, sides=5)
        for j in range(5):
            x = .045 + j * .014
            h.limb([c + Vector((s * x, -.182 + j * .003, .068)), c + Vector((s * (x + .006 * (j - 1)), -.2, .092))], [.003, .001], dk, sides=4)
        for i in range(11):
            a = i * 1.15
            h.ball(c + Vector((s * (.175 + .012 * math.cos(a)), .02 + .03 * math.sin(a), .10 - i * .045)), (.046, .046, .036), hair, seg=9, rg=7, wob=.1)
    h.ball(c + Vector((-.10, -.135, -.045)), (.04, .018, .03), mt("felt", "#d98f8f", 3, .2, var=0, contrast=.4))
    h.slab([(-.05, .02), (-.01, .055), (.03, .03), (.05, -.03), (.0, -.05), (-.03, -.02)], .035, dk, Matrix.Translation(c + Vector((.10, -.138, -.06))) @ Matrix.Rotation(rad(35), 4, "Z"))
    for pts in ([(.1, -.02), (.12, .04), (.1, .09)], [(.06, -.07), (.03, -.11)], [(.14, -.09), (.12, -.14)]):
        h.limb([c + Vector((x, -.177 * math.sqrt(max(.05, 1 - (x / .187) ** 2 - (z / .217) ** 2)) - .002, z)) for x, z in pts], [.0035, .003, .001][:len(pts)], dk, sides=4)
    h.ball(c + Vector((0, -.178, -.015)), (.016, .014, .014), por)
    h.slab([(-.032, .006), (0, -.004), (.032, .006), (.02, -.014), (0, -.02), (-.02, -.014)], .012, mt("felt", "#b0383c", 3, .1), Matrix.Translation(c + Vector((0, -.163, -.085))))
    h.ball(c + Vector((0, .025, .045)), (.198, .185, .205), hair, seg=28, rg=18, wob=.06, cut=lambda v: v.y > -.07 or v.z > .115)
    for s in S:
        h.slab([(0, 0), (.09, .055), (.1, -.05)], .03, mt("felt", "#3f6aa0", 3, .7), Matrix.Translation(c + Vector((.1, -.08, .22))) @ Matrix.Scale(s, 4, (1, 0, 0)))


def b_mimic(m):
    sk, sh, mo = mt("carved", "#c9b9a4", 2, .8, contrast=1.2), mt("carved", "#8c8074", 2, .8), mt("felt", "#140f0e", 3, .2)
    b = m.part("body", (0, 0, 1.0))
    for s in S:
        b.limb([(s * .07, 0, 1.0), (s * .13, -.05, .72), (s * .08, .06, .42), (s * .12, 0, .06)], [.055, .042, .036, .026], sk, sides=9, jitter=.08, smooth=True)
        for p in ((s * .13, -.05, .72), (s * .08, .06, .42)):
            b.ball(p, .052, sh, seg=12, rg=8)
        b.ball((s * .12, -.09, .035), (.045, .15, .035), sk)
    tube(b, ((.94, .11, .085), (1.05, .095, .07), (1.25, .12, .085), (1.48, .165, .095), (1.58, .07, .06), (1.7, .04, .045)), sk)
    for i in range(5):
        for s in S:
            b.limb([(s * .02, -.093 - .004 * i, 1.2 + i * .06), (s * .1, -.075, 1.22 + i * .06), (s * .14, -.01, 1.25 + i * .06)], [.009, .011, .006], sh, sides=5)
    b.ball((0, -.065, 1.62), (.07, .06, .075), K.glow("mimk", "#ff7f9c", .9), seg=14, rg=10, wob=.1)
    for s, n in ((1, "L"), (-1, "R")):
        k = m.part("arm" + n, (s * .17, 0, 1.5), "body")
        P = [(s * .17, 0, 1.5), (s * .33, .05, 1.24), (s * .24, -.07, .98), (s * .33, -.12, .74)]
        k.limb(P, [.036, .03, .028, .02], sk, sides=9, jitter=.08, smooth=True)
        for p in P[1:3]:
            k.ball(p, .043, sh, seg=12, rg=8)
        hand(k, P[3], (0, -.2, -1), sk, 5, .32, .009, .6)
    h = m.part("head", (0, 0, 1.68), "body")
    c = Vector((0, -.03, 1.88)); m.face = c
    h.ball(c, (.135, .12, .19), sk, seg=26, rg=18, wob=.04)
    h.ball(c + Vector((0, -.055, .01)), (.108, .078, .15), mt("carved", "#ddd0bc", 2, .5), seg=22, rg=14, wob=.02)
    h.slab([(-.075, .012), (0, -.012), (.075, .012), (.03, -.02), (0, -.026), (-.03, -.02)], .02, mo, Matrix.Translation(c + Vector((0, -.122, -.075))))
    for s in S:
        h.ball(c + Vector((s * .045, -.118, .045)), (.026, .012, .018), mt("carved", "#b3a48f", 2, .5), seg=10, rg=7)


def b_hollow_deer(m):
    fur, sk, moss, dk = mt("felt", "#75634f", 1.8, 1.1, contrast=1.4), mt("carved", "#e0d6be", 2.5, .8), mt("moss", "#5f7d3a", 3, .9), mt("felt", "#0c0d08", 3, .2)
    b = m.part("body", (0, .2, 1.1))
    T = lambda x, y, z: (x + y * .38, y, z)                    # schräg zur Scheibe, damit der Körper lesbar ist  # noqa: E731
    for y0 in (-.18, .52):
        for s in S:
            b.limb([T(s * .1, y0, 1.12), T(s * .13, y0 - .06, .78), T(s * .11, y0 + .07, .42), T(s * .12, y0, .05)], [.085, .045, .034, .024], fur, sides=8, jitter=.1, smooth=True)
            b.limb([T(s * .12, y0 - .0, .08), T(s * .12, y0 - .05, .0)], [.035, .042], dk, sides=8)
    b.limb([T(0, -.32, 1.24), T(0, -.12, 1.26), T(0, .2, 1.24), T(0, .5, 1.26), T(0, .72, 1.22)], [.12, .19, .13, .16, .09], fur, sides=14, jitter=.05, smooth=True)
    b.ball(T(0, .05, 1.12), .15, K.glow("deer", "#7dff4e", 1.2), seg=14, rg=10, wob=.2)
    for i in range(6):
        y = -.2 + i * .1
        for s in S:
            b.limb([T(s * .03, y, 1.36), T(s * .21, y - .01, 1.2), T(s * .17, y, .98), T(s * .02, y - .01, .9)], [.017, .02, .017, .01], sk, sides=6, jitter=.08, smooth=True)
    b.limb([T(0, .74, 1.24), T(.02, .85, 1.3), T(.0, .9, 1.2)], [.04, .045, .01], fur, sides=8)
    b.limb([T(0, -.28, 1.26), (-.12, -.42, 1.52), (-.1, -.44, 1.74)], [.115, .075, .062], fur, sides=11, jitter=.08, smooth=True)
    h = m.part("head", (-.1, -.44, 1.74), "body")
    c = Vector((-.1, -.52, 1.86)); m.face = c
    h.limb([c + Vector((0, .1, .04)), c + Vector((0, -.02, .02)), c + Vector((0, -.16, -.10)), c + Vector((0, -.28, -.21)), c + Vector((0, -.31, -.25))], [.07, .105, .07, .048, .03], sk, sides=12, jitter=.05, smooth=True)
    for s in S:
        eye(h, c + Vector((s * .075, -.07, .03)), .021, "#a6ff7a", 10, dk, 2.0)
        h.ball(c + Vector((s * .02, -.31, -.215)), (.013, .02, .02), dk, seg=8, rg=6)
        h.limb([c + Vector((s * .09, .06, .06)), c + Vector((s * .22, .08, .10)), c + Vector((s * .3, .06, .06))], [.03, .045, .005], fur, sides=8, smooth=True)
        A = [c + Vector((s * .05, .05, .10)), c + Vector((s * .16, .08, .30)), c + Vector((s * .33, .05, .46)), c + Vector((s * .36, -.02, .70))]
        h.limb(A, [.026, .022, .018, .004], sk, sides=7, jitter=.1, smooth=True)
        for j, (t, d) in enumerate(((1, (.02, -.1, .2)), (1.5, (.2, -.02, .08)), (2, (-.1, -.08, .22)), (2.4, (.14, -.04, .12)))):
            q = A[int(t)].lerp(A[min(3, int(t) + 1)], t % 1)
            h.limb([q, q + Vector((s * d[0], d[1], d[2])) * .6, q + Vector((s * d[0] * .8, d[1], d[2] * 1.15))], [.016, .012, .002], sk, sides=6)
        for j in range(4):
            q = A[1].lerp(A[2], j / 3)
            h.slab([(-.03, 0), (.03, 0), (.015, -.12 - .05 * (j % 2)), (-.01, -.16)], .012, moss, Matrix.Translation(q))


def b_drowned(m):
    br, tang, ch, dk = mt("stone", "#b0843a", 3, .5, rough=.4, spec=.6), mt("weave", "#2f5a4c", 1.8, 1.1, contrast=1.4), mt("stone", "#6e6f70", 5, .4, rough=.45, spec=.5), mt("felt", "#1d3a34", 2, 1)
    b = m.part("body", (0, 0, .9))
    legs(b, .98, .15, .105, tang, dk, .3)
    tube(b, ((.85, .24, .17), (1.05, .25, .18), (1.35, .30, .20), (1.52, .31, .19), (1.6, .18, .15)), tang, wave=.1)
    for i in range(46):
        a, z = b.r.uniform(0, 6.28), b.r.uniform(.7, 1.6)
        r = .27 if z > .9 else .2
        p = Vector((math.cos(a) * r, math.sin(a) * r * .72, z)); L = b.r.uniform(.25, .6)
        b.limb([p, p + Vector((math.cos(a) * .05, math.sin(a) * .05, -L * .5)), p + Vector((math.cos(a) * .02, math.sin(a) * .02, -L))], [.017, .022, .004], dk if i % 2 else tang, sides=5, jitter=.2)
    for y0, y1 in ((1.5, 1.0), (1.05, 1.5)):
        P = [Vector((-.28 + .56 * t, -.225 - .035 * math.sin(math.pi * t), y0 + (y1 - y0) * t)) for t in [i / 13 for i in range(14)]]
        for i, p in enumerate(P):
            b.limb([p + Vector((math.cos(a) * .026, (math.sin(a) * .026) if i % 2 else 0, 0 if i % 2 else math.sin(a) * .026)) for a in [j * .8 for j in range(9)]], [.0075] * 9, ch, sides=4)
    for s, n in ((1, "L"), (-1, "R")):
        k = arm(m, n, (s * .31, 0, 1.48), (s * .42, .02, 1.12), (s * .38, -.12, .8), .085, tang, dk, 5, .24, .02)
        for i in range(8):
            p = Vector((s * .38, -.02, .98)) + Vector((k.r.uniform(-.07, .07), k.r.uniform(-.1, .06), 0)); k.limb([p, p + Vector((0, -.02, -.26))], [.014, .003], dk, sides=4)
    h = m.part("head", (0, 0, 1.6), "body")
    c = Vector((0, -.02, 1.84)); m.face = c
    tube(h, ((1.55, .27, .24), (1.6, .275, .245), (1.64, .2, .19)), br)
    h.ball(c, (.25, .245, .26), br, seg=30, rg=20, wob=.02)
    h.ball(c + Vector((0, -.17, .0)), (.145, .10, .145), mt("stone", "#17332f", 3, .1, rough=.08, spec=.9), seg=22, rg=14, wob=0)
    eye(h, c + Vector((0, -.255, .015)), .032, "#5af0e0", 9)
    h.limb([c + Vector((math.cos(a) * .155, -.205, math.sin(a) * .155)) for a in [i * math.pi / 12 for i in range(26)]], [.026] * 26, br, sides=8, jitter=.02, smooth=True)
    for i in range(8):
        a = i * math.pi / 4 + .39
        h.ball(c + Vector((math.cos(a) * .155, -.236, math.sin(a) * .155)), .015, ch, seg=8, rg=6)
    for x in (-.06, .06):
        h.limb([c + Vector((x, -.262, -.13)), c + Vector((x, -.275, .13))], [.009, .009], br, sides=6)
    for s in S:
        h.limb([c + Vector((s * .22, 0, 0)), c + Vector((s * .3, 0, 0))], [.07, .075], br, sides=14, jitter=.02)
    h.limb([c + Vector((0, .05, .24)), c + Vector((0, .05, .32))], [.05, .035], br, sides=10)


def b_scarecrow(m):
    sack, straw, red, coat, pole = mt("weave", "#b59a6a", 3.5, 1.2, contrast=1.3), mt("wood", "#d9b850", 4, .9), mt("weave", "#8a2f26", 3, 1), mt("weave", "#55523d", 2.2, 1.1, contrast=1.3), mt("bark", "#6b513a", 1.6, 1.1)
    dk = mt("felt", "#17110d", 4, .3)

    def st(k, p, d, n, L):
        for _ in range(n):
            q = Vector(p) + Vector([k.r.uniform(-.035, .035) for _ in range(3)])
            k.stick(q, q + (Vector(d).normalized() + Vector([k.r.gauss(0, .33) for _ in range(3)])) * L * k.r.uniform(.5, 1.2), .0055, straw, 4)
    b = m.part("body", (0, .1, .1))
    b.limb([(.04, .13, 0), (.0, .13, .9), (-.05, .14, 1.75), (-.03, .14, 2.2)], [.05, .045, .042, .035], pole, sides=8, jitter=.1)
    b.limb([(-.72, .1, 1.60), (0, .12, 1.56), (.72, .1, 1.62)], [.03, .036, .03], pole, sides=7, jitter=.1)
    for s in S:
        b.limb([(s * .08, .03, .9), (s * .13, -.02, .52), (s * .1, .04, .14)], [.035, .03, .028], pole, sides=7, jitter=.12); st(b, (s * .1, .02, .16), (s * .2, -.5, -.6), 14, .2)
    tube(b, ((.62, .27, .2), (.8, .24, .18), (1.1, .19, .13), (1.45, .21, .13), (1.6, .13, .1)), coat, n=28, wave=.2)
    st(b, (0, 0, .64), (0, -.2, -1), 34, .26); st(b, (0, -.06, 1.6), (0, -.6, .5), 22, .2)
    b.limb([(0, -.14, 1.55), (.01, -.175, 1.1), (0, -.215, .66)], [.009] * 3, dk, sides=5)
    for x, z, mm in ((.1, .98, red), (-.12, 1.28, red), (-.13, .82, mt("weave", "#767a35", 3, 1))):
        M = Matrix.Translation((x, -.168 - .03 * (z < 1), z)) @ Matrix.Rotation(rad(x * 260), 4, "Z")
        b.slab([(-.055, -.06), (.06, -.055), (.055, .06), (-.06, .055)], .016, mm, M); b.stitches([M @ Vector(q) for q in ((-.05, -.012, -.055), (.055, -.012, -.05), (.05, -.012, .055), (-.055, -.012, .05), (-.05, -.012, -.055))], (0, -1, 0), straw, .022, .003, .028)
    for s, n in ((1, "L"), (-1, "R")):
        k = m.part("arm" + n, (s * .17, .06, 1.55), "body")
        k.limb([(s * .15, .05, 1.54), (s * .4, .06, 1.53), (s * .6, .05, 1.44)], [.085, .08, .095], coat, sides=11, jitter=.08, smooth=True)
        st(k, (s * .62, .03, 1.42), (s * .8, -.3, -.6), 30, .24)
        k.slab([(-.06, -.06), (.06, -.055), (.055, .06), (-.06, .055)], .016, red, Matrix.Translation((s * .38, -.03, 1.54)))
    h = m.part("head", (-.02, .05, 1.64), "body")
    c = Vector((-.02, -.02, 1.84)); m.face = c
    h.ball(c, (.175, .165, .205), sack, seg=24, rg=16, wob=.12)
    eye(h, c + Vector((.07, -.165, .035)), .027, "#ff8a2a", 11, dk, 1.7)
    for a in (1, -1):
        h.limb([c + Vector((-.105, -.155, .035 + a * .035)), c + Vector((-.035, -.17, .035 - a * .035))], [.007, .007], dk, sides=5)
    P = [c + Vector((x, -.172 + 1.9 * x * x, -.085 + 2.2 * x * x)) for x in [-.12 + .02 * i for i in range(13)]]
    h.limb(P, [.006] * 13, dk, sides=4); h.stitches(P, (0, -1, 0), dk, .055, .0055, .03, 0)
    T = Matrix.Translation(c + Vector((0, .02, .12))) @ Matrix.Rotation(rad(-6), 4, "Y")
    h.rings([[T @ (Vector(p) + Vector((0, 0, -.05 * math.cos(2 * math.atan2(p[1], p[0])) * (r > .3)))) for p in ring(r, r, z, 28)] for z, r in ((-.01, .39), (.012, .385), (.03, .18), (.12, .165), (.19, .11), (.21, .02))], straw, smooth=True)
    h.rings([[T @ Vector(p) for p in ring(r, r, z, 28)] for z, r in ((.03, .19), (.075, .182))], red, smooth=True)
    for i in range(44):
        a = i * 2 * math.pi / 44; d = Vector((math.cos(a), math.sin(a), 0)); h.stick(T @ (d * .36 + Vector((0, 0, -.05 * math.cos(2 * a)))), T @ (d * h.r.uniform(.42, .5) + Vector((0, 0, -.05 * math.cos(2 * a) + h.r.uniform(-.05, .01)))), .005, straw, 4)


def b_horned_king(m):
    ir, ed, cape, horn, gold, dk = mt("stone", "#34343b", 1.8, 1, rough=.42, spec=.6, contrast=1.2), mt("stone", "#6a6a74", 2.4, .8, rough=.4, spec=.6), mt("felt", "#6b1f1f", 1.6, 1.1, contrast=1.3), mt("bark", "#cdbb94", 2.2, 1), mt("stone", "#c9a24a", 4, .5, rough=.4, spec=.6), mt("felt", "#0c0a0a", 3, .2)
    b = m.part("body", (0, 0, 1.0))
    for s in S:
        b.limb([(s * .17, 0, 1.05), (s * .2, -.03, .62)], [.15, .125], ir, sides=9, jitter=.05); b.ball((s * .2, -.06, .6), (.12, .12, .1), ed, sharp=.05, smooth=False)
        b.limb([(s * .2, -.02, .56), (s * .2, 0, .12)], [.115, .13], ir, sides=9, jitter=.05); b.slab([(-.1, 0), (.1, 0), (.09, .13), (-.09, .13)], .3, ir, Matrix.Translation((s * .2, -.08, .0)))
    tube(b, ((.92, .28, .2), (1.1, .25, .185), (1.35, .33, .23), (1.62, .40, .24), (1.74, .2, .16)), ir, n=12, smooth=False)
    for i in range(3):
        b.slab([(-.26 + .02 * i, .05), (0, .0), (.26 - .02 * i, .05), (.26 - .02 * i, -.05), (0, -.1), (-.26 + .02 * i, -.05)], .02, ed, Matrix.Translation((0, -.215 - .012 * i, 1.1 + i * .13)), lambda q: q + Vector((0, 1.2 * q.x * q.x, 0)))
    for i in range(5):
        a = -math.pi / 2 + (i - 2) * .55; b.slab([(-.085, .16), (.085, .16), (.07, -.16), (0, -.21), (-.07, -.16)], .025, ir, Matrix.Translation((math.cos(a) * .3, math.sin(a) * .22, .88)) @ Matrix.Rotation(a + math.pi / 2, 4, "Z"))
    b.slab([(-.42, .8), (.42, .8), (.56, -.7), (.35, -.62), (.2, -.78), (0, -.65), (-.2, -.8), (-.38, -.62), (-.56, -.72)], .03, cape, Matrix.Translation((0, .24, .86)), lambda q: q + Vector((0, .05 * math.sin(q.x * 14) - .5 * q.x * q.x, 0)))
    for s, n in ((1, "L"), (-1, "R")):
        for j in range(3):
            b.ball((s * (.44 + .03 * j), 0, 1.68 - .075 * j), (.17 - .02 * j, .18 - .015 * j, .1), ed if j == 0 else ir, sharp=.04, smooth=False)
        b.limb([(s * .46, 0, 1.76), (s * .56, 0, 1.95)], [.045, .003], ed, sides=6)
        k = arm(m, n, (s * .46, 0, 1.56), (s * .54, .02, 1.22), (s * .5, -.12, .92), .085, ir)
        k.limb([(s * .53, 0, 1.16), (s * .505, -.1, .97)], [.1, .115], ed, sides=8); hand(k, (s * .5, -.14, .87), (0, -.2, -1), ir, 4, .15, .024, .3)
        if s < 0:
            k.limb([(-.5, -.2, .96), (-.5, -.2, .78)], [.02, .02], dk, sides=8); k.limb([(-.64, -.2, .77), (-.36, -.2, .77)], [.024, .024], gold, sides=6)
            k.slab([(-.04, 0), (.04, 0), (.032, -.62), (0, -.74), (-.032, -.62)], .016, ed, Matrix.Translation((-.5, -.2, .76)))
    h = m.part("head", (0, 0, 1.74), "body")
    c = Vector((0, -.02, 1.95)); m.face = c
    h.rings([[(c.x + x * r, c.y + y * r2, c.z + z) for x, y in [(math.cos(a), math.sin(a)) for a in [-math.pi / 2 + i * math.pi / 5 for i in range(10)]]] for z, r, r2 in ((-.2, .13, .15), (-.08, .165, .19), (.08, .17, .18), (.19, .12, .13), (.23, .04, .04))], ir)
    h.slab([(-.115, .02), (.115, .02), (.105, -.018), (0, -.028), (-.105, -.018)], .02, dk, Matrix.Translation(c + Vector((0, -.178, .035))), lambda q: q + Vector((0, 3.2 * q.x * q.x, 0)))
    h.slab([(-.1, .011), (.1, .011), (.09, -.009), (-.09, -.009)], .014, K.glow("hk", "#ff7a1a", 4), Matrix.Translation(c + Vector((0, -.19, .037))), lambda q: q + Vector((0, 3.2 * q.x * q.x, 0)))
    for i in range(5):
        h.limb([c + Vector((-.06 + i * .03, -.186, -.06)), c + Vector((-.05 + i * .025, -.165, -.17))], [.006, .006], dk, sides=4)
    for s in S:
        h.limb([c + Vector((s * (.13 + .19 * math.sin(t) + .03 * t), .03 - .05 * t, .1 + .15 * (1 - math.cos(t)) - .11 * max(0, t - 2.2))) for t in [i * .42 for i in range(11)]], [.075, .076, .073, .068, .062, .055, .047, .038, .028, .017, .004], horn, sides=9, jitter=.1)
        for i in range(3):
            h.limb([c + Vector((s * (.02 + .045 * i), -.12 + .03 * i, .19)), c + Vector((s * (.025 + .055 * i), -.14 + .03 * i, .33 - .03 * i))], [.022, .003], gold, sides=5)
    h.limb([c + Vector((math.cos(a) * .135, math.sin(a) * .14, .185)) for a in [i * math.pi / 9 for i in range(19)]], [.02] * 19, gold, sides=6)


def b_doctor(m):
    lea, brass, ap, bk = mt("carved", "#543c2a", 1.7, 1, rough=.6, spec=.3, contrast=1.3), mt("stone", "#b8873a", 4, .4, rough=.35, spec=.6), mt("weave", "#cfc6b2", 2.6, .9), mt("carved", "#2c2019", 2, .8, rough=.55, spec=.35)
    b = m.part("body", (0, 0, .9))
    for s in S:
        b.ball((s * .13, -.12, .06), (.08, .18, .065), bk)
    tube(b, ((.1, .38, .32), (.5, .31, .26), (1.0, .24, .185), (1.3, .235, .165), (1.55, .25, .155), (1.64, .12, .1)), lea, n=32, wave=.13)
    b.slab([(-.13, .56), (.13, .56), (.19, .1), (.21, -.62), (-.21, -.62), (-.19, .1)], .022, ap, Matrix.Translation((0, -.225, .92)) @ Matrix.Rotation(-.10, 4, "X"), lambda q: q + Vector((0, 1.0 * q.x * q.x + .008 * math.sin(q.x * 40), 0)))
    b.limb([(math.cos(a) * .25, math.sin(a) * .2, 1.05) for a in [i * math.pi / 10 for i in range(21)]], [.018] * 21, bk, sides=6)
    dark = mt("felt", "#7c2a24", 3, .3)
    for x, z, r in ((.05, .8, .05), (-.08, .62, .035), (.1, .55, .025), (-.02, .45, .02)):
        b.ball((x, -.285 - (.92 - z) * .1, z), (r, .008, r * 1.3), dark, wob=.5, freq=4)
    b.limb([(-.12, -.1, 1.62), (-.11, -.22, 1.4), (0, -.25, 1.2), (.11, -.22, 1.4), (.12, -.1, 1.62)], [.012] * 5, bk, sides=6, smooth=True); b.limb([(0, -.25, 1.2), (.0, -.275, 1.04)], [.012] * 2, bk, sides=6); b.ball((0, -.285, 1.02), (.035, .015, .035), brass)
    for s, n in ((1, "L"), (-1, "R")):
        k = arm(m, n, (s * .27, 0, 1.5), (s * .37, .02, 1.17), (s * .33, -.14, .92), .08, lea, bk, 4, .17, .018, cuff=bk)
        if s < 0:
            k.slab([(-.15, -.11), (.15, -.11), (.13, .10), (-.13, .10)], .13, mt("carved", "#6a452c", 2.4, .9, rough=.5, spec=.4), Matrix.Translation((-.33, -.2, .62))); k.ball((-.33, -.275, .69), .022, brass)
            k.limb([(-.4, -.2, .72), (-.33, -.2, .80), (-.26, -.2, .72)], [.012] * 3, bk, sides=6, smooth=True)
    h = m.part("head", (0, 0, 1.62), "body")
    c = Vector((0, -.04, 1.82)); m.face = c + Vector((0, -.05, 0))
    h.ball(c, (.14, .14, .175), bk, seg=20, rg=14)
    h.limb([c + Vector((0, -.09, -.02)), c + Vector((0, -.22, -.05)), c + Vector((0, -.36, -.12)), c + Vector((0, -.47, -.22))], [.095, .065, .04, .008], lea, sides=12, jitter=.04, smooth=True)
    h.stitches([c + Vector((.0, -.15, .052)), c + Vector((0, -.24, .012)), c + Vector((0, -.36, -.08))], (0, -.3, 1), brass, .03, .003, .028, 0)
    for s in S:
        q = c + Vector((s * .072, -.13, .045))
        eye(h, q + Vector((0, -.012, 0)), .036, "#aaffc0", 5)
        h.limb([q + Vector((math.cos(a) * .046, -.018, math.sin(a) * .046)) for a in [i * math.pi / 8 for i in range(18)]], [.012] * 18, brass, sides=6, smooth=True)
    h.ball(c + Vector((0, .04, .03)), (.215, .20, .245), lea, seg=28, rg=18, wob=.08, cut=lambda v: v.y > -.075 or v.z > .175)
    tube(h, ((1.52, .26, .19, .03), (1.63, .2, .17, .03), (1.72, .19, .17, .05)), lea, wave=.12)


def b_machine(m):
    gr, yel, blk, st = mt("stone", "#7b828b", 1.6, .6, rough=.4, spec=.6, contrast=1.1), mt("stone", "#e0b32c", 2, .5, rough=.45, spec=.4), mt("stone", "#1f2226", 3, .4, rough=.5, spec=.4), mt("stone", "#4b5058", 3, .4, rough=.35, spec=.7)
    b = m.part("body", (0, .1, 1.05))
    R = Matrix.Rotation(rad(24), 4, "Z")
    w = lambda x, y, z: R @ Vector((x, y, z))                # noqa: E731

    def bx(k, c, sx, sy, sz, mm, T=R):
        k.slab([(-sx + .04, -sz), (sx - .04, -sz), (sx, -sz + .04), (sx, sz - .04), (sx - .04, sz), (-sx + .04, sz), (-sx, sz - .04), (-sx, -sz + .04)], sy * 1.6, mm, T @ Matrix.Translation(c))
    bx(b, (0, .12, 1.12), .28, 1.05, .2, gr); bx(b, (0, .2, 1.33), .2, .7, .06, st); bx(b, (0, .12, .9), .2, .8, .06, blk)
    for s in S:
        for i in range(6):
            b.slab([(-.05, -.09), (.03, -.09), (.07, .09), (-.01, .09)], .012, yel if i % 2 == 0 else blk, R @ Matrix.Translation((s * .292, -.28 + i * .10, 1.12)) @ Matrix.Rotation(rad(90 * s), 4, "Z"))
        for y0 in (-.42, .62):
            P = [w(s * .3, y0, 1.08), w(s * .36, y0 + .2, .68), w(s * .36, y0 - .06, .34), w(s * .36, y0 - .02, .05)]
            b.limb(P[:2], [.075, .06], gr, sides=8, jitter=.03); b.limb(P[1:3], [.055, .045], st, sides=8, jitter=.03); b.limb(P[2:], [.045, .035], gr, sides=8, jitter=.03)
            for p, r in zip(P, (.105, .075, .06, 0)):
                r and b.ball(p, r, blk, seg=14, rg=10, wob=0)
            bx(b, (s * .36, y0 - .06, .035), .07, .16, .035, blk); b.limb([w(s * .3, y0 + .1, 1.0), w(s * .33, y0 + .24, .8), w(s * .33, y0 + .1, .5)], [.012] * 3, yel, sides=5, smooth=True)
    for i in range(5):
        b.limb([w(-.1 + i * .05, -.42, 1.18), w(-.14 + i * .07, -.6, 1.12 - .03 * i), w(-.06 + i * .03, -.66, 1.3)], [.014] * 3, blk if i % 2 else yel, sides=5, smooth=True)
    b.limb([w(.12, .7, 1.36), w(.14, .74, 1.8)], [.01, .005], st, sides=5); b.ball(w(.14, .74, 1.82), .026, K.glow("ant", "#ff2a2a", 12), seg=9, rg=7)
    b.limb([w(0, -.4, 1.2), w(0, -.62, 1.42)], [.08, .07], blk, sides=10)
    p = w(0, -.64, 1.44)
    h = m.part("head", p, "body")
    T = Matrix.Translation(p + Vector((0, -.12, .12))); m.face = p + Vector((0, -.2, .12))
    h.slab([(-.22, -.13), (.22, -.13), (.25, -.06), (.25, .1), (.19, .16), (-.19, .16), (-.25, .1), (-.25, -.06)], .36, gr, T)
    h.slab([(-.19, -.055), (.19, -.055), (.19, .07), (-.19, .07)], .05, blk, T @ Matrix.Translation((0, -.225, 0)))
    h.slab([(-.165, -.016), (.165, -.016), (.165, .03), (-.165, .03)], .03, K.glow("scan", "#ff1a14", 2.6), T @ Matrix.Translation((0, -.25, 0)))
    for s in S:
        h.ball(T @ Vector((s * .27, 0, .02)), (.05, .09, .09), st, wob=0)
        h.slab([(-.05, -.02), (.05, -.02), (.05, .02), (-.05, .02)], .02, yel, T @ Matrix.Translation((s * .13, -.235, -.1)))


def b_grinner(m):
    sk, gown, dk, th = mt("carved", "#e0dbd0", 2.2, .8, contrast=1.1), mt("weave", "#8a939d", 2.4, 1, contrast=1.2), mt("felt", "#1a1013", 3, .3), mt("carved", "#efe6c8", 5, .3)
    b = m.part("body", (0, 0, .85))
    for s in S:
        b.limb([(s * .08, .03, .85), (s * .13, -.08, .5), (s * .1, .03, .06)], [.06, .046, .032], sk, sides=9, jitter=.08, smooth=True); b.ball((s * .13, -.09, .5), .052, sk, seg=10, rg=8); b.ball((s * .1, -.07, .035), (.045, .15, .035), sk)
    tube(b, ((.55, .24, .19, -.02), (.75, .22, .17, .0), (1.0, .18, .14, .03), (1.28, .2, .14, .0), (1.45, .19, .13, -.08), (1.52, .07, .07, -.12)), gown, n=28, wave=.2)
    fringe(b, .57, .225, .18, 14, .09, gown, .045)
    b.limb([(0, -.08, 1.48), (0, -.15, 1.58), (0, -.2, 1.66)], [.05, .045, .05], sk, sides=9, smooth=True)
    for s, n in ((1, "L"), (-1, "R")):
        k = arm(m, n, (s * .19, -.06, 1.42), (s * .33, .0, 1.02), (s * .28, -.2, .55), .036, sk, sk, 5, .32, .011)
        k.ball((s * .33, 0, 1.02), .045, sk, seg=10, rg=8); k.ball((s * .2, -.05, 1.4), (.08, .08, .08), gown)
        if s > 0:
            k.limb([(.29, -.165, .64), (.287, -.18, .60)], [.045, .045], mt("weave", "#e7e9ee", 4, .3), sides=12, jitter=.02)
    h = m.part("head", (0, -.18, 1.62), "body")
    c = Vector((0, -.26, 1.82)); m.face = c
    h.ball(c, (.18, .185, .235), sk, seg=30, rg=20, wob=.06)
    for s in S:
        h.ball(c + Vector((s * .075, -.145, .055)), (.066, .04, .07), dk, seg=16, rg=11, wob=.08)
        eyeball(h, c + Vector((s * .075, -.158, .055)), .05); h.ball(c + Vector((s * .18, .02, -.0)), (.025, .04, .055), sk)
    f = lambda q: q + Vector((0, 5.2 * q.x * q.x, 0))        # noqa: E731
    h.slab([(-.165, .055), (-.08, .0), (0, -.015), (.08, .0), (.165, .055), (.11, -.065), (0, -.10), (-.11, -.065)], .03, dk, Matrix.Translation(c + Vector((0, -.178, -.075))), f)
    teeth(h, c + Vector((0, -.2, -.088)), .29, 18, .042, th, .058, .115); teeth(h, c + Vector((0, -.2, -.165)), .24, 15, .038, th, .066, .085, False)
    for s in S:
        for i in range(3):
            h.limb([c + Vector((s * (.03 + .05 * i), -.17 + .01 * i, .13 + .02 * i)), c + Vector((s * (.05 + .05 * i), -.16 + .015 * i, .145 + .02 * i))], [.005, .002], mt("carved", "#a8a297", 3, .5), sides=4)


def b_raven(m):
    fe, fe2, bone, claw = mt("wood", "#27304a", 2.4, 1.1, contrast=1.4, rough=.6, spec=.4), mt("wood", "#3d5080", 2.4, 1.1, contrast=1.3, rough=.55, spec=.4), mt("carved", "#e2d6ba", 2.4, .9), mt("carved", "#c9b98f", 3, .7)
    b = m.part("body", (0, 0, .9))
    for s in S:
        b.limb([(s * .11, .0, .85), (s * .13, .06, .5), (s * .12, .0, .08)], [.06, .032, .026], claw, sides=7, jitter=.1)
        for a in (-.5, 0, .5):
            b.limb([(s * .12, 0, .06), (s * .12 + math.sin(a) * .12, -.13, .05), (s * .12 + math.sin(a) * .2, -.22, .0)], [.022, .018, .003], claw, sides=6)
    tube(b, ((.72, .15, .14), (.95, .25, .21), (1.3, .28, .23, .0), (1.6, .25, .2, -.05), (1.78, .13, .13, -.12)), fe, n=20)

    def feather(k, p, d, L, w, mm, out):
        z = -Vector(d).normalized(); x = Vector(out).cross(z).normalized(); y = z.cross(x)
        M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = p
        k.slab([(-w * .5, 0), (w * .5, 0), (w, -L * .35), (w * .75, -L * .8), (0, -L), (-w * .75, -L * .8), (-w, -L * .35)], .014, mm, M)
    for j in range(7):
        z = 1.74 - j * .135; r = .16 + .125 * math.sin(min(1.6, .35 + j * .3))
        for i in range(15):
            a = 2 * math.pi * (i + .5 * (j % 2)) / 15; o = Vector((math.cos(a), math.sin(a), 0))
            feather(b, Vector((o.x * r, o.y * r * .85 - .05, z)), o * .35 + Vector((0, 0, -1)), b.r.uniform(.2, .28), .042, fe2 if b.r.random() < .3 else fe, o)
    for s, n in ((1, "L"), (-1, "R")):
        k = m.part("arm" + n, (s * .24, 0, 1.64), "body")
        A = [Vector((s * .22, 0, 1.66)), Vector((s * .46, .08, 1.58)), Vector((s * .56, -.02, 1.18)), Vector((s * .52, -.14, .92))]
        k.limb(A, [.075, .06, .045, .03], fe, sides=9, smooth=True)
        for j in range(16):
            t = j / 15 * 2.6; q = A[int(t)].lerp(A[int(t) + 1], t % 1)
            feather(k, q + Vector((0, .05, 0)), Vector((s * (.28 - .12 * t), .12, -1)), .42 + .32 * math.sin(math.pi * j / 15) + .12, .055, fe2 if j % 3 == 0 else fe, (s * .5, -1, 0))
            feather(k, q + Vector((0, -.03, .02)), Vector((s * .18, 0, -1)), .22, .045, fe, (s * .4, -1, 0))
        hand(k, A[3], (0, -.25, -1), claw, 4, .24, .014, .7, bone)
    h = m.part("head", (0, -.1, 1.76), "body")
    c = Vector((0, -.18, 1.93)); m.face = c + Vector((0, -.1, -.03))
    h.ball(c, (.15, .17, .155), bone, seg=24, rg=16, wob=.06, sharp=.015)
    h.limb([c + Vector((0, -.09, .0)), c + Vector((0, -.24, -.03)), c + Vector((0, -.40, -.11)), c + Vector((0, -.50, -.24))], [.10, .072, .045, .005], bone, sides=11, jitter=.04, smooth=True)
    h.limb([c + Vector((0, -.08, -.09)), c + Vector((0, -.24, -.12)), c + Vector((0, -.36, -.19))], [.06, .04, .006], bone, sides=9, jitter=.05, smooth=True)
    dk = mt("felt", "#0a0a0c", 3, .2)
    for s in S:
        eye(h, c + Vector((s * .083, -.125, .05)), .025, "#ffd23c", 10, dk, 1.8)
    eye(h, c + Vector((0, -.155, .10)), .021, "#ffd23c", 10, dk, 1.7)
    for i in range(22):
        a = math.pi * (.0 + i / 21); o = Vector((math.cos(a), .5 + .3 * math.sin(a), .4 * math.sin(a)))
        feather(h, c + Vector((o.x * .13, .06 + .05 * math.sin(a), .02 + .13 * math.sin(a))), Vector((o.x * .7, .8, .5 * math.sin(a) - .5)), .24, .034, fe2 if i % 3 == 0 else fe, o)


def b_forgotten(m):
    dk, dk2, mask = mt("bark", "#26242f", 1.4, 1.2, contrast=1.5), mt("bark", "#383444", 1.8, 1.2, contrast=1.4), mt("carved", "#e4e2da", 2.4, .8, contrast=1.1)
    b = m.part("body", (0, 0, .4))
    b.ball((0, .16, 1.28), (.80, .52, 1.32), dk, seg=36, rg=26, wob=.22, freq=2.2)
    for i in range(30):
        a = b.r.uniform(-2.9, -.25); r0 = b.r.uniform(.5, .72); z = b.r.uniform(.4, 2.2)
        p = Vector((math.cos(a) * r0 * .95, math.sin(a) * r0 * .62 + .12, z)); q = p + Vector((math.cos(a + .7) * .22, -.1, -.3)); e = Vector((math.cos(a) * b.r.uniform(.75, .98), math.sin(a) * b.r.uniform(.55, .9), max(.02, z - b.r.uniform(.6, 1.6))))
        b.limb([p + Vector((0, .1, .1)), p, q, e], [.05, .06, .045, .008], dk2 if i % 3 else dk, sides=7, jitter=.18, smooth=True)
    b.ball((0, -.36, .98), (.15, .09, .15), K.glow("forg", "#d8281e", .8), seg=16, rg=11, wob=.3)
    for i in range(22):
        t = b.r.uniform(-1, 1); z = b.r.uniform(.45, 2.35)
        if abs(t) < .32 and 1.2 < z < 2.0:
            continue
        w = math.sqrt(max(.05, 1 - ((z - 1.28) / 1.34) ** 2)); x = t * .66 * w; y = .16 - .53 * w * math.sqrt(max(.05, 1 - (t * .8) ** 2)) - .03
        r = b.r.uniform(.022, .045)
        b.ball((x, y + .012, z), (r * 1.7, r, r * 1.15), dk, seg=10, rg=7); b.ball((x, y - r * .4, z), (r * 1.15, r * .7, r * .75), K.glow("fe", "#dfe8f2", 1.7), seg=10, rg=7); b.ball((x, y - r * 1.0, z), (r * .3, r * .22, r * .5), mt("felt", "#08080a", 3, 0), seg=8, rg=6)
    for s, n in ((1, "L"), (-1, "R")):
        k = m.part("arm" + n, (s * .55, -.15, 1.7), "body")
        k.limb([(s * .5, -.05, 1.75), (s * .74, -.32, 1.45), (s * .66, -.52, 1.0), (s * .6, -.6, .72)], [.11, .075, .055, .035], dk2, sides=8, jitter=.18, smooth=True); hand(k, (s * .6, -.61, .7), (0, -.2, -1), dk2, 5, .36, .016, .8)
    h = m.part("head", (0, -.3, 1.5), "body")
    c = Vector((0, -.50, 1.66)); m.face = c
    h.ball(c + Vector((0, .08, 0)), (.25, .13, .3), dk2, wob=.25)
    h.ball(c, (.2, .10, .26), mask, seg=28, rg=20, wob=.02, sharp=.015)
    bk = mt("felt", "#060607", 3, .1)
    for s in S:
        h.slab([(-.055, .0), (0, .03), (.055, .0), (0, -.024)], .03, bk, Matrix.Translation(c + Vector((s * .08, -.082, .045))) @ Matrix.Rotation(rad(s * -8), 4, "Y"))
        eye(h, c + Vector((s * .08, -.1, .045)), .010, "#ffffff", 9)
    h.slab([(-.06, 0), (0, .012), (.06, 0), (0, -.02)], .025, bk, Matrix.Translation(c + Vector((0, -.083, -.12))))
    P = [(.03, .25), (.05, .17), (.01, .1), (.04, .02), (-.01, -.06), (.03, -.14), (.0, -.24)]
    h.limb([c + Vector((x, -.10 * math.sqrt(max(.02, 1 - (x / .2) ** 2 - (z / .262) ** 2)) - .003, z)) for x, z in P], [.004, .009, .006, .009, .007, .006, .003], bk, sides=5)
    for q, d in ((1, (.09, .04)), (3, (.1, -.03)), (4, (-.09, -.03))):
        x, z = P[q]; h.limb([c + Vector((x + d[0] * t, -.10 * math.sqrt(max(.02, 1 - ((x + d[0] * t) / .2) ** 2 - ((z + d[1] * t) / .262) ** 2)) - .003, z + d[1] * t)) for t in (0, .5, 1)], [.006, .004, .001], bk, sides=4)


def generisch(m):
    """Automatischer Bauplan für neue Datenbank-Einträge: Größe, Farben, Merkmale aus dem Text, Rest aus dem Schlüssel"""
    e, r = m.e, m.r
    pal = [p.split()[0] for p in e.get("palette", [])] or ["#5a5560", "#b7a894", "#c43a2a"]
    lum = lambda h: sum(C.hexrgb(h))                          # noqa: E731
    pal = (pal * 3)[:max(3, len(pal))]
    glowc = max(pal, key=lambda h: max(C.hexrgb(h)) - min(C.hexrgb(h)))
    rest = [p for p in pal if p != glowc] or pal
    a, sk = mt(r.choice(("felt", "weave", "bark", "carved")), rest[0] if lum(rest[0]) > .25 else "#3a3844", 2, 1, contrast=1.3), mt("carved", max(rest, key=lum), 2.4, .8)
    dk = mt("felt", "#0d0b0e", 3, .2)
    txt = " ".join(str(v) for v in e.values()).lower()
    g = re.search(r"(\d+[.,]\d+)\s*m", e.get("groesse", "")); H = min(2.7, max(1.4, float(g.group(1).replace(",", ".")) if g else r.uniform(1.7, 2.5)))
    broad, neck, al = r.uniform(.7, 1.7), r.uniform(.02, .16), r.uniform(.9, 1.5)
    four = any(w in txt for w in ("vierbein", "hund", "wolf", "vier beine")); hov = any(w in txt for w in ("schweb", "geist"))
    b = m.part("body", (0, 0, H * .45))
    hip, sh = H * .46, H * .80
    if four:
        for y0 in (-.25, .45):
            for s in S:
                b.limb([(s * .16, y0, H * .5), (s * .2, y0 - .08, H * .28), (s * .18, y0, .03)], [.08, .05, .03], a, sides=8, jitter=.1, smooth=True)
        b.limb([(0, -.4, H * .62), (0, 0, H * .58), (0, .55, H * .52)], [.2 * broad, .22 * broad, .14], a, sides=14, smooth=True); hd = Vector((0, -.6, H * .78)); b.limb([(0, -.35, H * .62), hd], [.13, .09], a, sides=9, smooth=True)
    else:
        if hov:
            m.float = .18; tube(b, ((.25, .3 * broad, .26), (hip, .2 * broad, .16), (sh, .2 * broad, .13), (sh + .06, .08, .08)), a, n=32, wave=.2); fringe(b, .28, .28 * broad, .24, 18, .25, a)
        else:
            legs(b, hip, .11 * broad, .06 * broad, a, a); tube(b, ((hip - .06, .15 * broad, .12), (H * .62, .16 * broad, .13), (sh - .03, .21 * broad, .14), (sh + .04, .08, .08)), a)
        for s, n in ((1, "L"), (-1, "R")):
            arm(m, n, (s * .2 * broad, 0, sh - .03), (s * (.2 * broad + .12), .02, sh - .32 * al), (s * (.2 * broad + .08), -.1, sh - .62 * al), .045, a, sk, r.choice((3, 4, 5)), r.uniform(.15, .32), .013, sk)
        hd = Vector((0, -.03, sh + .16 + neck)); b.limb([(0, 0, sh), hd], [.06, .055], sk, sides=9)
    h = m.part("head", hd - Vector((0, 0, .1)), "body")
    R3 = (r.uniform(.12, .19), .14, r.uniform(.15, .22)); m.face = hd
    h.ball(hd, R3, sk, seg=24, rg=16, wob=.08, sharp=.02)
    for i in range(r.choice((1, 2, 2, 3))):
        x = (0, .07, -.07)[i] if r.random() < .3 else (.065, -.065, 0)[i]
        eye(h, hd + Vector((x, -.135, .03 + .06 * (i == 2))), .021, glowc, 9, dk, 1.8)
    if any(w in txt for w in ("horn", "geweih")) or r.random() < .35:
        for s in S:
            h.limb([hd + Vector((s * .08, 0, .13)), hd + Vector((s * .22, .03, .28)), hd + Vector((s * .2, -.02, .46))], [.035, .025, .003], sk, sides=7, jitter=.12, smooth=True)
    elif r.random() < .5:
        h.ball(hd + Vector((0, .04, .03)), (R3[0] * 1.2, .17, R3[2] * 1.15), a, wob=.15, cut=lambda v: v.y > -.05 or v.z > .12)
    h.slab([(-.08, .01), (0, -.01), (.08, .01), (0, -.05)], .025, dk, Matrix.Translation(hd + Vector((0, -.125, -.08)))); teeth(h, hd + Vector((0, -.145, -.075)), .13, 8, .03, sk, .01, .03)


class WidowMon:
    """THE WIDOW: vorhandenes Story-Modell (hc/widow.py CraftWidow), hängt in der Kammer am Faden"""
    key, float = "widow", 0

    def __init__(self, pos=(0, 0, 0), coll=None):
        from . import widow as W
        self.pos, self.sc = Vector(pos), .98
        self.w = W.CraftWidow("m_widow", scale=self.sc, coll=coll or C.collection("dyn"))
        self.z = .74
        self.face = Vector((0, -.75, 1.95)); self.f0 = 1
        self.w.modes = [(-99, "hang")]
        nah = self.w._local
        self.w._local = lambda k, mode: (lambda q: q["att"] + q["d"] * .74 + Vector((0, 0, -.62)))(self.w.rest[k]) if mode == "hang" else nah(k, mode)   # Platz der Kammer
        k = K.Kit("m_widow_faden", 1, coll); k.limb([self.pos + Vector((0, .3, 1.9)), self.pos + Vector((0, .3, 3.0))], [.008, .008], mt("felt", "silk", 5, 0), sides=5); k.build()

    def life(self, f0, f1):
        self.f0, self.f1 = f0, f1
        r = random.Random(13)
        self.L = [(f, self.pos + Vector((.03 * math.sin(f / 19), 0, self.z + .04 * math.sin(f / 23))), (0, 1.5 * math.sin(f / 17), 3 * math.sin(f / 31))) for f in range(f0 - 2, f1 + 12, 8)]
        self.M = []
        f = f0
        while f < f1:
            y = r.uniform(-24, 24); self.M.append((f, y, 0)); f += r.randint(12, 26); self.M.append((f, y, 0)); f += 7

    def auftritt(self, f, vor=.42, f1=300, bruch=None):
        P = self.pos
        self.L = [q for q in self.L if q[0] <= f] + [(f + 16, P + Vector((0, 0, self.z)), (0, 0, 0)), (f + 27, P + Vector((0, -vor * .5, self.z - .10)), (6, 0, 0)), (f + 37, P + Vector((0, -vor * .5, self.z - .10)), (6, 0, 0)),
                                                       (f + 45, P + Vector((0, -vor * .95, self.z - .02)), (10, 0, 0)), (f + 80, P + Vector((0, -vor, self.z + .02)), (11, 2, 0)), (f1, P + Vector((0, -vor, self.z)), (11, 0, 0))]
        if bruch:
            self.L = self.L[:-1] + [(bruch, P + Vector((0, -vor, self.z)), (11, 0, 0)), (bruch + 13, P + Vector((0, -vor - .85, self.z + .05)), (16, 0, 0)), (f1, P + Vector((0, -vor - .9, self.z + .05)), (16, 0, 0))]
        self.M = [q for q in self.M if q[0] <= f] + [(f + 9, self.M[-1][1], 0), (f + 13, 0, 0), (f + 44, 0, 0), (f + 50, 0, 18), (f1, 0, 14)]
        gl = P.y - 1.12; self.bruch = bruch
        self.hit = [(f + 38, "L0", P + Vector((.52, 0, 2.2))), (f + 44, "R0", P + Vector((-.55, 0, 1.75)))]
        self.gl = gl

    def finish(self):
        w = self.w
        for f, p, r in self.L:
            w.key(f, tuple(p), r)
        for f, y, ro in self.M:
            w.mask(f, y, 3, ro)
        w.surface = None
        w.finish(self.f0, self.f1)
        for f, leg, q in getattr(self, "hit", []):                 # Vorderbeine schlagen gegen die Scheibe und bleiben dort
            ft = w.feet[leg]; act = ft.animation_data.action
            for fc in act.fcurves:
                v = fc.evaluate(f)
                for kp in reversed([x for x in fc.keyframe_points if x.co.x >= f]):
                    fc.keyframe_points.remove(kp)
                t = (q.x, self.gl, q.z)[fc.array_index]
                back = (q.x, self.gl + .45, q.z + .25)[fc.array_index]
                for ff, vv in ((f, v), (f + 4, back), (f + 7, t), (f + 9, t)) + (((self.bruch, t), (self.bruch + 13, t + ((.5 if leg[0] == "L" else -.5), -1.0, .35)[fc.array_index])) if self.bruch else ((self.f1, t),)):
                    fc.keyframe_points.insert(ff, vv)


HOEHE = dict(laughing_man=1.16, tall_one=1.05, hollow_sister=1.2, broken_mascot=1.2, abomination=1.12, nightmare=1.12, weeping_girl=1.32, crawler=1.05, porcelain_doll=1.45, mimic=1.24,
             hollow_deer=1.06, drowned=1.18, scarecrow=1.14, horned_king=1.1, doctor=1.2, machine=1.2, grinner=1.25, raven=1.18, forgotten=.98)


def make(key, pos=(0, 0, 0), coll=None, entry=None):
    if key == "widow":
        return WidowMon(pos, coll)
    m = Mon(key, pos, 0, coll, entry)
    fn = globals().get("b_" + key)
    (fn or generisch)(m)
    m.done(HOEHE.get(key, 1.1))
    m.finish = lambda: None
    return m
