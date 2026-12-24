"""THE OUTCAST, handgefertigt (Bild 3): dicke Haarsträhnen, geschnitztes Gesicht mit spitzer Nase, dunkle Ovalaugen,
rostrote Filzjacke mit hellen Nähten, Strickpulli, Rucksack mit Rolle.  Gleiche Knochen und Befehle wie
character.Character (anim.py, director.py laufen unverändert weiter).
"""
import math

import bpy
from mathutils import Matrix, Quaternion, Vector

from . import character as CH
from . import core as C
from . import craft as K

HC, HR = Vector((0, 0, 1.535)), Vector((0.158, 0.168, 0.2))      # Kopfmitte, Halbachsen
MOUTH = CH.MOUTH_KEYS


def _on_face(x, z, out=0.0):
    """Punkt + Normale auf dem Gesicht (Vorderseite -Y)."""
    y = -HR.y * math.sqrt(max(0.02, 1 - (x / HR.x) ** 2 - (z / HR.z) ** 2))
    n = Vector((x / HR.x ** 2, y / HR.y ** 2, z / HR.z ** 2)).normalized()
    return HC + Vector((x, y, z)) + n * out, n


def _face_q(n):
    x = n.cross(Vector((0, 0, 1))).normalized()
    return Matrix((x, n, x.cross(n).normalized())).transposed().to_quaternion()


class CraftHero(CH.Character):
    def __init__(self, name="hero", preset="outcast", loc=(0, 0, 0), rot_z=0.0, coll=None):
        super().__init__(name, preset, loc, rot_z, coll)

    def _build(self):
        n, cl = self.name, self.coll
        self.head_r, self.head_c = 0.2, HC
        J = dict(hip=0.80, sh=1.235)
        arm = bpy.data.armatures.new(n + "_rig")
        rig = self.rig = bpy.data.objects.new(n + "_rig", arm)
        C.link(rig, cl)
        bpy.context.view_layer.objects.active = rig
        bpy.ops.object.mode_set(mode="EDIT")

        def bone(nm, h, t, par=None):
            b = arm.edit_bones.new(nm)
            b.head, b.tail = Vector(h), Vector(t)
            if par:
                b.parent = arm.edit_bones[par]
        bone("root", (0, 0, 0), (0, -0.2, 0))
        bone("hips", (0, 0, J["hip"]), (0, 0, 0.9), "root")
        bone("spine", (0, 0, 0.9), (0, 0, 1.33), "hips")
        bone("head", (0, 0, 1.33), (0, 0, 1.75), "spine")
        for s, x in (("L", 1), ("R", -1)):
            bone(f"arm_{s}", (x * 0.195, 0, 1.235), (x * 0.235, 0, 0.99), "spine")
            bone(f"fore_{s}", (x * 0.235, 0, 0.99), (x * 0.25, -0.01, 0.76), f"arm_{s}")
            bone(f"thigh_{s}", (x * 0.09, 0, 0.8), (x * 0.1, -0.01, 0.44), "hips")
            bone(f"shin_{s}", (x * 0.1, -0.01, 0.44), (x * 0.1, 0, 0.1), f"thigh_{s}")
        bpy.ops.object.mode_set(mode="OBJECT")
        for pb in rig.pose.bones:
            pb.rotation_mode = "XYZ"
        self.parts = []

        def add(ob, b):
            C.parent_keep(ob, rig, b)
            self.parts.append(ob)
            return ob
        self._add = add

        felt = K.mat("felt", "felt", 2.0, 1.0, var=0.1, contrast=1.4)
        felt2 = K.mat("felt", "felt2", 2.0, 1.0, var=0.1, contrast=1.3)
        knit = K.mat("knit", "knit", 3.0, 1.0, var=0.05, contrast=1.1)
        pants = K.mat("weave", "pants", 2.6, 0.8, var=0.1)
        skin = K.mat("carved", "skin", 2.1, 0.55, var=0.05, contrast=0.9)
        nose = K.mat("carved", "#ad6c52", 2.1, 0.4, var=0.03)
        hair = K.mat("wood", "hair", 2.5, 0.8, var=0.28)
        lea = K.mat("carved", "leather", 3.0, 0.6, var=0.14)
        boot = K.mat("carved", "boots", 3.0, 0.7, var=0.1)
        khaki = K.mat("weave", "#7a7355", 2.4, 0.8, var=0.08)
        thr = K.mat("felt", "thread", 6.0, 0.0, var=0.12)
        brass = K.mat("stone", "#8a6c3c", 5, 0.3, rough=0.55, spec=0.4)
        kit = lambda nm, sd: K.Kit(f"{n}_{nm}", sd, cl)  # noqa: E731

        # ------------------------------------------------ Rumpf: Strickpulli + offene Filzjacke
        t = kit("torso", 1)
        t.rings([[(math.cos(a) * rx, math.sin(a) * ry, z) for a in [2 * math.pi * i / 24 for i in range(24)]]
                 for z, rx, ry in ((0.845, .12, .09), (0.86, .148, .112), (0.88, .146, .108), (0.97, .14, .105), (1.12, .155, .11),
                                   (1.23, .125, .098), (1.29, .072, .07), (1.315, .082, .08), (1.36, .08, .078), (1.37, .062, .062))], knit, smooth=True)
        gap, na = math.radians(23), 26
        ang = [-math.pi / 2 + gap + (2 * math.pi - 2 * gap) * i / na for i in range(na + 1)]
        prof = ((0.60, .222, .182), (0.63, .218, .178), (0.74, .198, .158), (0.88, .182, .142), (1.02, .188, .14), (1.14, .196, .138),
                (1.225, .172, .126), (1.275, .115, .10))
        rg, outer = [], []
        for j, (z, rx, ry) in enumerate(prof):
            o, inn = [], []
            for i, a in enumerate(ang):
                w = 1 + 0.035 * math.sin(a * 3 + j) + t.r.uniform(-.012, .012)
                dz = 0.012 * math.sin(a * 5 + 1) if j < 2 else 0
                o.append(Vector((math.cos(a) * rx * w, math.sin(a) * ry * w, z + dz)))
                inn.append(Vector((math.cos(a) * (rx * w - .02), math.sin(a) * (ry * w - .02), z + dz)))
            outer.append(o)
            rg.append(o + inn[::-1])
        t.rings(rg, felt, smooth=True)
        rad = lambda p: Vector((p.x / .19 ** 2, p.y / .14 ** 2, 0))  # noqa: E731
        for i, off in ((1, 1), (na - 1, -1)):          # Nähte an den Vorderkanten
            t.stitches([outer[j][i] for j in range(len(prof))], rad, thr, 0.026, 0.0024, 0.034)
        t.stitches([outer[1][i] + Vector((0, 0, 0.012)) for i in range(na + 1)], rad, thr, 0.026, 0.0024, 0.036)
        for i in (6, na - 6):                         # Seitennähte
            t.stitches([outer[j][i] for j in range(1, 7)], rad, thr, 0.02, 0.0022, 0.045)
        t.frays([(outer[0][i], (outer[0][i].x, outer[0][i].y, -0.12)) for i in range(0, na, 2)], thr, 0.03)
        for x in (1, -1):                              # aufgenähte Taschen
            a = -math.pi / 2 + x * math.radians(50)
            p = Vector((math.cos(a) * .206, math.sin(a) * .166, 0.755))
            d = Vector((p.x, p.y, 0)).normalized()
            M = Matrix.Translation(p) @ Matrix.Rotation(math.atan2(d.y, d.x) - math.pi / 2, 4, "Z")
            t.slab([(-.05, -.05), (.05, -.055), (.055, .04), (-.052, .045)], .014, felt2, M, smooth=False)
            t.stitches([M @ Vector(q) for q in ((-.046, .009, .035), (-.044, .009, -.044), (.044, .009, -.048), (.048, .009, .034))], d, thr, .014, .0018, .02)
        # Kapuze im Nacken
        t.limb([(math.cos(a) * .118, math.sin(a) * .108 + .012, 1.285 + .035 * math.sin(a)) for a in [math.radians(-62 + 304 * i / 14) for i in range(15)]],
               [.022, .036, .043, .047, .052, .058, .064, .067, .064, .058, .052, .047, .043, .036, .022], felt, sides=9, jitter=.07, smooth=True)
        t.ball((0, .135, 1.225), (.115, .07, .1), felt, wob=.12, smooth=True)
        add(t.build(), "spine")

        # ------------------------------------------------ Rucksack mit Rolle
        b = kit("pack", 2)
        b.ball((0, .225, .985), (.165, .115, .235), khaki, seg=16, rg=12, wob=.10, sharp=.02, smooth=True)
        b.ball((0, .315, .90), (.105, .06, .1), khaki, seg=14, rg=9, wob=.10, smooth=True)
        b.slab([(-.14, -.07), (0, -.085), (.14, -.07), (.13, .07), (-.13, .07)], .022, lea, Matrix.Translation((0, .322, 1.09)) @ Matrix.Rotation(.18, 4, 'X'))
        b.limb([(-.21, .235, 1.25), (-.1, .235, 1.255), (.1, .235, 1.25), (.21, .235, 1.255)], [.062, .066, .066, .061], K.mat("knit", "#8d8260", 3.0, .9), sides=14, jitter=.03, smooth=True)
        for x in (-.215, .215):
            for r in (.05, .032, .014):
                b.limb([(x, .235 + math.cos(q) * r, 1.252 + math.sin(q) * r) for q in [k * .7 for k in range(10)]], [.006] * 10, khaki, sides=4, jitter=0)
        for x in (-.11, .11):
            b.limb([(x, .235 + math.cos(q) * .07, 1.252 + math.sin(q) * .07) for q in [k * .7 for k in range(10)]], [.011] * 10, lea, sides=4, jitter=.05)
            b.limb([(x, .20, .84), (x * 1.18, .05, .86), (x * 1.45, -.09, .95), (x * 1.2, -.146, 1.05), (x * 1.12, -.142, 1.16), (x * 1.1, -.09, 1.262),
                    (x, .03, 1.31), (x * .9, .15, 1.24)], [.017] * 8, lea, sides=6, jitter=.05, flat=.45)
            b.plank((x * 1.22, -.152, 1.03), (x * 1.18, -.153, 1.085), .045, .014, brass, up=(0, -1, 0), rough=.4, seg=1)
        b.stitches([(-.1, .338, .96), (.1, .338, .96)], (0, 1, 0), thr, .02, .002, .035)
        add(b.build(), "spine")

        # ------------------------------------------------ Arme, Hände
        for s, x in (("L", 1), ("R", -1)):
            u = kit(f"uarm_{s}", 10 + x)
            sh, el, wr = Vector((x * .195, 0, 1.235)), Vector((x * .235, 0, .99)), Vector((x * .25, -.01, .76))
            u.limb([sh + Vector((-x * .05, 0, .02)), sh, sh.lerp(el, .35), sh.lerp(el, .7), el, el + Vector((0, 0, -.03))], [.045, .073, .076, .068, .069, .045], felt, sides=14, jitter=.05, smooth=True)
            u.stitches([sh + Vector((math.cos(a) * .078 * x, math.sin(a) * .078, -.012)) for a in [k * .5 for k in range(13)]],
                       lambda p, c=sh: (p - c) * Vector((1, 1, 0)), thr, .022, .0022, .034)
            u.slab([(-.035, -.045), (.035, -.04), (.032, .045), (-.034, .04)], .012, felt2, Matrix.Translation(el + Vector((x * .012, .064, .035))))
            u.stitches([el + Vector((x * .012 + dx, .073, .035 + dz)) for dx, dz in ((-.03, .036), (-.03, -.04), (.03, -.036), (.028, .04), (-.03, .036))], (0, 1, 0), thr, .013, .0018, .018)
            add(u.build(), f"arm_{s}")
            f = kit(f"farm_{s}", 20 + x)
            f.limb([el + Vector((0, 0, .02)), el.lerp(wr, .3), el.lerp(wr, .7), wr + Vector((0, 0, .02))], [.062, .068, .064, .064], felt, sides=14, jitter=.05, smooth=True)
            f.limb([wr + Vector((0, 0, .045)), wr + Vector((0, 0, .03)), wr, wr + Vector((0, 0, -.012))], [.066, .074, .073, .06], felt2, sides=14, jitter=.06, smooth=True)
            f.stitches([wr + Vector((math.cos(a) * .076, math.sin(a) * .076, .036)) for a in [k * .5 for k in range(13)]], lambda p, c=wr: (p - c) * Vector((1, 1, 0)), thr, .02, .0021, .03)
            f.stitches([el.lerp(wr, .1) + Vector((x * .066, 0, 0)), el.lerp(wr, .8) + Vector((x * .066, 0, 0))], (x, 0, 0), thr, .018, .002, .04)
            f.ball(wr + Vector((0, 0, -.052)), (.03, .043, .05), skin, seg=12, rg=8, wob=.1, smooth=False)
            for i in range(4):
                y = -.032 + i * .021
                b0 = wr + Vector((0, y, -.088))
                L = (.034, .04, .038, .03)[i]
                f.limb([b0, b0 + Vector((-x * .006, 0, -L * .8)), b0 + Vector((-x * .024, 0, -L * 1.35))], [.0125, .012, .0095], skin, sides=5, jitter=.08)
            f.limb([wr + Vector((-x * .008, -.036, -.045)), wr + Vector((-x * .018, -.058, -.075)), wr + Vector((-x * .026, -.058, -.1))], [.013, .0125, .009], skin, sides=5, jitter=.08)
            ob = f.build()
            add(ob, f"fore_{s}")
            hand = bpy.data.objects.new(n + f"_hand_{s}", None)          # Greifpunkt (Requisiten)
            C.link(hand, cl); hand.location = wr + Vector((-x * .02, -.01, -.085))
            add(hand, f"fore_{s}")
            # ------------------------------------------ Beine, Stiefel
            hp, kn, an = Vector((x * .085, 0, .8)), Vector((x * .1, -.01, .44)), Vector((x * .1, 0, .1))
            q = kit(f"thigh_{s}", 30 + x)
            q.limb([hp + Vector((0, 0, .05)), hp, hp.lerp(kn, .4), hp.lerp(kn, .8), kn + Vector((0, 0, -.035))], [.07, .096, .092, .08, .06], pants, sides=14, jitter=.05, smooth=True)
            q.stitches([hp + Vector((x * .095, 0, -.03)), kn + Vector((x * .08, 0, .03))], (x, 0, 0), thr, .016, .0019, .04)
            add(q.build(), f"thigh_{s}")
            q = kit(f"shin_{s}", 40 + x)
            q.limb([kn + Vector((0, 0, .03)), kn, kn.lerp(an, .4), kn.lerp(an, .72), kn.lerp(an, .8)], [.062, .077, .078, .083, .07], pants, sides=14, jitter=.06, smooth=True)
            q.limb([an + Vector((0, 0, .11)), an + Vector((0, 0, .09)), an + Vector((0, 0, .0)), an + Vector((0, -.01, -.05))], [.058, .068, .066, .07], boot, sides=10, jitter=.06)
            q.ball(an + Vector((0, -.065, -.052)), (.068, .13, .055), boot, seg=14, rg=9, wob=.09, sharp=.05, smooth=False)
            q.slab([(-.05, -.105), (.05, -.105), (.062, .02), (.045, .125), (-.045, .125), (-.062, .02)], .028, K.mat("wood", "wood_dark", 3, .5),
                   Matrix.Translation(an + Vector((0, -.06, -.086))) @ Matrix.Rotation(math.radians(90), 4, "X"))
            for i in range(3):
                z = an + Vector((0, -.072 - .025 * i, .035 - .028 * i))
                q.stick(z + Vector((-.03, 0, 0)), z + Vector((.03, 0, .008)), .004, thr)
            add(q.build(), f"shin_{s}")
        p = kit("pelvis", 3)
        p.ball((0, 0, .785), (.155, .118, .1), pants, wob=.05)
        p.limb([(math.cos(a) * .148, math.sin(a) * .114, .835) for a in [k * .42 for k in range(16)]], [.014] * 16, lea, sides=4, jitter=.05)
        add(p.build(), "hips")

        # ------------------------------------------------ Kopf: geschnitzt, mit Haarsträhnen
        h = kit("head", 5)
        h.ball(HC, HR, skin, seg=26, rg=18, wob=.03, sharp=.035, smooth=False)
        h.ball(HC + Vector((0, -.035, -.115)), (.105, .115, .085), skin, seg=16, rg=11, wob=.05, sharp=.04, smooth=False)
        h.limb([(0, .01, 1.27), (0, .005, 1.36), (0, 0, 1.42)], [.058, .055, .066], skin, sides=9, jitter=.05)
        np_, _ = _on_face(0, -.018)
        h.limb([np_ + Vector((0, .03, .045)), np_ + Vector((0, -.012, .015)), np_ + Vector((0, -.062, -.018)), np_ + Vector((0, -.07, -.026))], [.012, .03, .017, .008], nose, sides=5, jitter=.06)
        for x in (1, -1):
            e = HC + Vector((x * .165, .012, -.02))
            h.ball(e, (.022, .04, .052), skin, seg=12, rg=8, wob=.08, smooth=False)
            h.ball(e + Vector((x * .014, -.006, .002)), (.012, .022, .03), nose, seg=10, rg=6, wob=.05)
        self._hair(h, hair)
        add(h.build(), "head")
        # ------------------------------------------------ bewegliches Gesicht
        eye = K.mat("stone", "#0e0b0c", 6, 0.0, var=0, contrast=.2, rough=.35, spec=.5)
        dark = K.mat("felt", "#1d0f10", 4, .2, var=0, contrast=.3)
        gl = K.glow("glint", "#fff4dc", 1.6)
        self.eye = {}
        for s, x in (("L", 1), ("R", -1)):
            pt, nn = _on_face(x * .064, .012, .001)
            q = _face_q(nn)
            e = kit(f"eye_{s}", 50)
            e.ball((0, 0, 0), (.0215, .009, .036), eye, seg=16, rg=10, wob=0)
            e.ball((-.006, .0085, .013), (.0055, .003, .0075), gl, seg=8, rg=5, wob=0)
            eo = e.build(); eo.rotation_mode = "QUATERNION"; eo.rotation_quaternion = q; eo.location = pt
            add(eo, "head")
            pb, nb = _on_face(x * .066, .078, .006)
            k = kit(f"brow_{s}", 52 + x)
            k.limb([(-.04, 0, -.003), (-.012, .004, .005), (.02, .003, .004), (.042, 0, -.004)], [.006, .0115, .0115, .006], hair, sides=5, jitter=.12, flat=.8)
            br = k.build(); br.rotation_mode = "QUATERNION"; qb = _face_q(nb); br.rotation_quaternion = qb; br.location = pb
            add(br, "head")
            # nach dem Anhängen an den Knochen zählen die lokalen Werte
            self.eye[s] = dict(ob=eo, loc=eo.location.copy(), q=eo.rotation_quaternion.copy(), brow=br, bloc=br.location.copy(), bq=br.rotation_quaternion.copy(), sx=x)
        pm, nm = _on_face(0, -.098, .002)
        pm = Vector((0, pm.y - .022, pm.z))
        mo = self._mouth(n + "_mouth", dark, .038, .006)
        mo.rotation_mode = "QUATERNION"; mo.rotation_quaternion = _face_q(Vector((0, -1, -.12)).normalized()); mo.location = pm
        add(mo, "head")
        self.mouth, self.mouth_q = mo, mo.rotation_quaternion.copy()
        self.look_v = (0.0, 0.0)
        bpy.context.view_layer.update()
        self.expr(1, "neutral", blend=0)

    def _hair(self, h, m):
        """dicke, geschnitzte Strähnen; Wirbel hinten oben, zerzauster Pony"""
        r = h.r
        h.ball(HC + Vector((0, .018, .022)), (.17, .176, .198), m, seg=22, rg=14, wob=.06, sharp=.06, smooth=False,
               cut=lambda v: v.y > -.075 or v.z > .085)
        crown = HC + Vector((.01, .05, .205))
        for ring, (cnt, tilt, L) in enumerate(((7, 22, .15), (11, 48, .17), (13, 74, .17), (12, 100, .15), (9, 124, .12))):
            for i in range(cnt):
                az = 2 * math.pi * (i + .5 * (ring % 2)) / cnt + r.uniform(-.14, .14)
                t = math.radians(tilt + r.uniform(-6, 6))
                d = Vector((math.sin(t) * math.sin(az), -math.sin(t) * math.cos(az), math.cos(t)))
                front = max(0, math.cos(az)) * math.sin(t)
                if d.y < -.45 and d.z < .30 or (abs(d.x) > .55 and d.y < -.1 and d.z < .05):
                    continue
                p = HC + Vector((d.x * .165, d.y * .172 + .012, d.z * .2 + .012))
                tang = (p - crown); tang = (tang - d * tang.dot(d))
                tang = tang.normalized() if tang.length > 1e-3 else Vector((1, 0, 0))
                sw = d.cross(tang) * r.uniform(-.35, .35)
                L_ = L * r.uniform(.75, 1.1) * (.72 if front > .5 else 1)
                k = r.uniform(.028, .038)
                h.limb([p - tang * L_ * .42 + d * .004, p - tang * .02 + d * .026, p + (tang + sw * .5) * L_ * .32 + d * .030,
                        p + (tang + sw) * L_ * .58 + d * r.uniform(.012, .04)], [k * .55, k, k * .82, .005], m, sides=5, jitter=.13, flat=.72)

    # ------------------------------------------------------------------ Gesicht
    def _set_face(self, v):
        for s, e in self.eye.items():
            dz, tilt = v.get(f"brow_{s.lower()}", v["brow"])
            sg = 1 if s == "L" else -1
            e["brow"].location = e["bloc"] + e["bq"] @ Vector((0, 0, dz * .75))
            e["brow"].rotation_quaternion = e["bq"] @ Quaternion((0, 1, 0), -sg * tilt * .9)
            wide = 1.18 if v["pupil"] < .85 else 1.0
            e["open"] = wide * (1 - .75 * max(0, v["lid"][0] - .24))
            e["ob"].scale = (wide ** .5, 1, e["open"])
        for k in MOUTH:
            self.mouth.data.shape_keys.key_blocks[k].value = min(1.0, v["mouth"].get(k, 0.0))
        self.mouth.rotation_quaternion = self.mouth_q @ Quaternion((0, 1, 0), v.get("tilt", 0.0))

    def _key_face(self, frame):
        for e in self.eye.values():
            for ob, path in ((e["brow"], "location"), (e["brow"], "rotation_quaternion"), (e["ob"], "scale")):
                ob.keyframe_insert(path, frame=frame)
        for k in MOUTH:
            self.mouth.data.shape_keys.key_blocks[k].keyframe_insert("value", frame=frame)
        self.mouth.keyframe_insert("rotation_quaternion", frame=frame)

    def blink(self, frame, dur=5):
        for e in self.eye.values():
            for f, k in ((frame, 1), (frame + dur // 2, .1), (frame + dur, 1)):
                e["ob"].scale.z = e["open"] * k
                e["ob"].keyframe_insert("scale", frame=f)

    def look(self, frame, yaw=0.0, pitch=0.0):
        """Augen wandern auf dem Gesicht (yaw > 0 = zu seiner linken Seite)."""
        for e in self.eye.values():
            e["ob"].location = e["loc"] + e["q"] @ Vector((-yaw * .075, 0, pitch * .07))
            e["ob"].keyframe_insert("location", frame=frame)
