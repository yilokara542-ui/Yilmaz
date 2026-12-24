"""K-13 THE WIDOW – Riesenspinne mit Frauenmaske unter schwarzem Spitzenschleier, rote Sanduhr auf dem Hinterleib.

Datenbank (videos/_serie/db20/monsters.json): Spannweite 3 m, Körper 1,2 m, Glanzschwarz #0c0b0e / #2c2a33,
Sanduhrrot #c41e2e, Maske #efe8e0.  Bewegung: lange Pausen, dann eine schnelle Kaskade aller Beine; seilt sich
lautlos ab.  Sound: Tickern vieler Beine, Seufzen hinter dem Schleier, Zupfen eines Fadens.

Technik: 8 Beine mit je 3 Knochen und IK auf ein Fuß-Ziel (Empty in Weltkoordinaten).  Die Füße werden in
finish() aus der Körperbahn berechnet: im Stand bleiben sie stehen, beim Laufen setzt jedes Bein neu auf,
sobald es zu weit zurückliegt (Nachbarbeine nie gleichzeitig = Kaskade).  Im Modus "fold" (Kammer) und
"hang" (am Faden) hängen die Füße fest am Körper.
"""
import math

import bpy
from mathutils import Euler, Matrix, Vector

from . import core as C

HZ = 0.72                                   # Körperhöhe im Stand
AZ = (28, 64, 106, 146)                     # Bein-Ansatz, Grad von vorn (-Y)
CEPH_Y = -0.22
# Pol-Winkel je Bein (numerisch gesucht: Knie oben, in der Beinebene; tests/t_widow.py)
POLE = {"L0": -148, "L1": 160, "L2": 126, "L3": 106, "R0": -32, "R1": 20, "R2": 54, "R3": 74}


def _hex(h):
    return tuple(C.srgb_to_lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))


def lace_mat(name):
    """Schwarze Spitze: Alpha aus Voronoi-Muster (EEVEE: Alpha Hashed)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.blend_method = "BLEND"
    if hasattr(m, "shadow_method"):
        m.shadow_method = "HASHED"
    m.show_transparent_back = False
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.006, 0.005, 0.008, 1)
    b.inputs["Roughness"].default_value = 0.55
    tc = nt.nodes.new("ShaderNodeTexCoord")
    vo = nt.nodes.new("ShaderNodeTexVoronoi")
    vo.feature = "DISTANCE_TO_EDGE"
    vo.inputs["Scale"].default_value = 34.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.025
    ramp.color_ramp.elements[0].color = (1, 1, 1, 1)
    ramp.color_ramp.elements[1].position = 0.06
    ramp.color_ramp.elements[1].color = (0.2, 0.2, 0.2, 1)
    nt.links.new(tc.outputs["Object"], vo.inputs["Vector"])
    nt.links.new(vo.outputs["Distance"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Alpha"])
    return m


def _leg_dir(side, i):
    sx = 1 if side == "L" else -1
    a = math.radians(AZ[i])
    return Vector((sx * math.sin(a), -math.cos(a), 0)), sx


class Widow:
    LEGS = [(s, i) for s in ("L", "R") for i in range(4)]

    def __init__(self, name, loc=(0, 0, 0), rot_z=0.0, coll=None, scale=1.0):
        self.name = name
        self.coll = coll or C.collection(name)
        self.parts = []
        self.scale = scale
        self.modes = [(0, "stand")]
        self.overrides = []          # (leg, [(frame, local_or_world, pos)])
        self._build()
        self.rig.scale = (scale, scale, scale)
        self.cur_loc = Vector(loc)
        self.cur_rot = Vector((0, 0, rot_z))
        self.key(1, loc, (0, 0, rot_z))

    # ------------------------------------------------------------------ Aufbau
    def _build(self):
        n = self.name
        cl = self.coll
        arm = bpy.data.armatures.new(n + "_rig")
        rig = bpy.data.objects.new(n + "_rig", arm)
        C.link(rig, cl)
        self.rig = rig
        bpy.context.view_layer.objects.active = rig
        bpy.ops.object.mode_set(mode="EDIT")
        eb = arm.edit_bones

        def bone(nm, h, t, parent=None):
            b = eb.new(nm)
            b.head, b.tail = Vector(h), Vector(t)
            if parent:
                b.parent = eb[parent]
            return b

        bone("body", (0, 0, HZ), (0, CEPH_Y - 0.2, HZ), None)
        bone("abd", (0, 0.12, HZ + 0.04), (0, 0.6, HZ + 0.12), "body")
        bone("head", (0, CEPH_Y - 0.2, HZ + 0.06), (0, CEPH_Y - 0.2, HZ + 0.4), "body")
        self.rest = {}
        for side, i in self.LEGS:
            d, sx = _leg_dir(side, i)
            att = Vector((0, CEPH_Y, HZ)) + d * 0.2
            knee = att + d * 0.5 + Vector((0, 0, 0.55))
            ank = att + d * 1.05 + Vector((0, 0, 0.28))
            tip = att + d * 1.32 + Vector((0, 0, -HZ))
            k = f"{side}{i}"
            bone(f"lg{k}a", att, knee, "body")
            bone(f"lg{k}b", knee, ank, f"lg{k}a")
            bone(f"lg{k}c", ank, tip, f"lg{k}b")
            self.rest[k] = dict(att=att, knee=knee, ank=ank, tip=tip, d=d)
        bpy.ops.object.mode_set(mode="OBJECT")
        for pb in rig.pose.bones:
            pb.rotation_mode = "XYZ"
        self._parts()
        self._ik()

    def _parts(self):
        n, cl, A = self.name, self.coll, self.add
        m_body = C.mat("wd_body", _hex("#0c0b0e"), 0.16, spec=0.8)
        m_leg = C.mat("wd_leg", _hex("#1b1a20"), 0.22, spec=0.7)
        m_joint = C.mat("wd_joint", _hex("#2c2a33"), 0.3, spec=0.6)
        m_mask = C.mat("wd_mask", _hex("#efe8e0"), 0.42, sss=0.12)
        m_dark = C.mat("wd_socket", (0.01, 0.008, 0.01), 0.7)
        m_lip = C.mat("wd_lip", (0.22, 0.02, 0.04), 0.4)
        self.m_glass = C.emission_mat("wd_hourglass", (0.95, 0.08, 0.12), 7.0)
        self.m_eye = C.emission_mat("wd_eye", (1.0, 0.18, 0.15), 9.0)
        m_lace = lace_mat("wd_lace")
        # Körper
        A(C.sphere(n + "_ceph", (0, CEPH_Y, HZ + 0.03), (0.27, 0.3, 0.2), material=m_body, seg=32, rings=20, coll=cl), "body")
        A(C.sphere(n + "_pedicel", (0, 0.12, HZ + 0.06), (0.1, 0.1, 0.09), material=m_joint, coll=cl), "body")
        self.abd_c = Vector((0, 0.62, HZ + 0.2))
        A(C.sphere(n + "_abd", self.abd_c, (0.42, 0.56, 0.4), material=m_body, seg=36, rings=24, coll=cl), "abd")
        # rote Sanduhr oben auf dem Hinterleib: flaches Zeichen, per Shrinkwrap auf die Rundung gelegt
        import bmesh
        abd = self.parts[-1]
        bm = bmesh.new()
        for tri in (((-0.1, -0.17), (0.1, -0.17), (0.0, -0.012)), ((0.0, 0.012), (0.1, 0.17), (-0.1, 0.17))):
            vs = [bm.verts.new((x, y, 0)) for x, y in tri]
            bm.faces.new(vs)
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=5, use_grid_fill=True)
        hg = C._obj_from_bm(n + "_hglass", bm, self.m_glass, smooth=False, coll=cl)
        hg.location = self.abd_c + Vector((0, 0.06, 0.55))
        sw = hg.modifiers.new("wrap", "SHRINKWRAP")
        sw.target = abd
        sw.wrap_method = "PROJECT"
        sw.use_project_z = True
        sw.use_negative_direction = True
        sw.offset = 0.006
        A(hg, "abd")
        # Spinnwarzen hinten (dort hängt der Faden)
        A(C.sphere(n + "_spin", self.abd_c + Vector((0, 0.55, -0.05)), (0.06, 0.06, 0.06), material=m_joint, coll=cl), "abd")
        # Hals + Maske (Frauengesicht, leicht nach vorn geneigt)
        A(C.capsule(n + "_neck", (0, CEPH_Y - 0.12, HZ + 0.1), (0, CEPH_Y - 0.26, HZ + 0.36), 0.075, 0.06, m_body, coll=cl), "head")
        fc = Vector((0, CEPH_Y - 0.33, HZ + 0.46))
        self.face_c = fc
        A(C.sphere(n + "_mask", fc, (0.15, 0.1, 0.2), material=m_mask, seg=32, rings=24, coll=cl), "head")
        for s, sx in (("L", 1), ("R", -1)):
            A(C.sphere(n + f"_eye{s}", fc + Vector((sx * 0.055, -0.074, 0.04)), (0.04, 0.026, 0.024), material=m_dark, coll=cl), "head")
            A(C.sphere(n + f"_pupil{s}", fc + Vector((sx * 0.055, -0.097, 0.038)), (0.007, 0.004, 0.007), material=self.m_eye, coll=cl), "head")
            A(C.sphere(n + f"_brow{s}", fc + Vector((sx * 0.056, -0.083, 0.08)), (0.04, 0.012, 0.008), material=m_mask, coll=cl), "head")
        A(C.capsule(n + "_nose", fc + Vector((0, -0.095, 0.02)), fc + Vector((0, -0.104, -0.02)), 0.009, 0.012, m_mask, seg=10, coll=cl), "head")
        A(C.sphere(n + "_lip", fc + Vector((0, -0.088, -0.09)), (0.03, 0.012, 0.009), material=m_lip, coll=cl), "head")
        # Schleier: Halbschale über Kopf und Gesicht, unten offen; schwingt leicht
        veil = C.sphere(n + "_veil", fc + Vector((0, 0.015, 0.03)), (0.19, 0.14, 0.27), material=m_lace, seg=32, rings=20, coll=cl)
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(veil.data)
        cut = [v for v in bm.verts if v.co.z < (-0.85 if v.co.y > 0.2 else -0.62)]
        bmesh.ops.delete(bm, geom=cut, context="VERTS")
        bm.to_mesh(veil.data)
        bm.free()
        md = veil.modifiers.new("s", "SOLIDIFY")
        md.thickness = 0.004
        A(veil, "head")
        self.veil = veil
        # schwaches kaltes Gesichtslicht: die blasse Maske bleibt auch im dunklen Wald lesbar
        ld = bpy.data.lights.new(n + "_facelight", "POINT")
        ld.energy = 6.0
        ld.color = (0.75, 0.85, 1.0)
        ld.shadow_soft_size = 0.25
        ld.use_shadow = False
        lo = bpy.data.objects.new(n + "_facelight", ld)
        lo.location = fc + Vector((0, -0.42, 0.12))
        C.link(lo, cl)
        A(lo, "head")
        # Beine
        for side, i in self.LEGS:
            k = f"{side}{i}"
            r = self.rest[k]
            th = 0.05 - 0.004 * abs(i - 1.5)
            A(C.sphere(n + f"_cx{k}", r["att"], (0.07, 0.07, 0.07), material=m_joint, coll=cl), f"lg{k}a")
            A(C.capsule(n + f"_fe{k}", r["att"], r["knee"], th, th * 0.85, m_leg, seg=12, coll=cl), f"lg{k}a")
            A(C.sphere(n + f"_kn{k}", r["knee"], (th * 1.1,) * 3, material=m_joint, coll=cl), f"lg{k}b")
            A(C.capsule(n + f"_ti{k}", r["knee"], r["ank"], th * 0.85, th * 0.6, m_leg, seg=12, coll=cl), f"lg{k}b")
            A(C.capsule(n + f"_ta{k}", r["ank"], r["tip"], th * 0.6, 0.008, m_leg, seg=10, coll=cl), f"lg{k}c")
    def _ik(self):
        n, cl, rig = self.name, self.coll, self.rig
        # IK: Fuß-Ziele (Welt) + Pol-Ziele (am Körper)
        self.feet, self.poles = {}, {}
        for side, i in self.LEGS:
            k = f"{side}{i}"
            r = self.rest[k]
            ft = bpy.data.objects.new(n + f"_foot{k}", None)
            ft.empty_display_size = 0.05
            C.link(ft, cl)
            pl = bpy.data.objects.new(n + f"_pole{k}", None)
            pl.empty_display_size = 0.05
            C.link(pl, cl)
            pl.parent = rig
            pl.location = r["att"] + r["d"] * 0.55 + Vector((0, 0, 1.6))
            pb = rig.pose.bones[f"lg{k}c"]
            ik = pb.constraints.new("IK")
            ik.target = ft
            ik.pole_target = pl
            ik.pole_angle = math.radians(POLE[k])
            ik.chain_count = 3
            ik.use_tail = True
            self.feet[k], self.poles[k] = ft, pl

    def add(self, ob, bone):
        C.parent_keep(ob, self.rig, bone)
        self.parts.append(ob)
        return ob

    # ------------------------------------------------------------------ Steuerung
    def key(self, f, loc=None, rot=None, interp=None):
        """Körperbahn: loc (m), rot (Grad xyz)."""
        if loc is not None:
            self.rig.location = Vector(loc)
            self.rig.keyframe_insert("location", frame=f)
            self.cur_loc = Vector(loc)
        if rot is not None:
            self.rig.rotation_euler = Euler(tuple(math.radians(a) for a in rot), "XYZ")
            self.rig.keyframe_insert("rotation_euler", frame=f)
            self.cur_rot = Vector(rot)
        if interp:
            for fc in self.rig.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    if abs(kp.co.x - f) < 0.5:
                        kp.interpolation = interp

    def hold(self, f0, f1):
        self.key(f0, tuple(self.cur_loc), tuple(self.cur_rot))
        self.key(f1, tuple(self.cur_loc), tuple(self.cur_rot))

    def mode(self, f, name):
        """stand (Füße am Boden, laufen) | fold (Beine eng am Körper) | hang (am Faden, Beine gespreizt)."""
        self.modes.append((f, name))

    def bone(self, f, name, rot):
        pb = self.rig.pose.bones[name]
        pb.rotation_euler = Euler(tuple(math.radians(a) for a in rot), "XYZ")
        pb.keyframe_insert("rotation_euler", frame=f)

    def mask(self, f, yaw=0, pitch=0, roll=0, dur=None, hold_from=None):
        """Maske drehen (Grad).  Mit dur: vorher Stillstand, dann langsame Drehung."""
        if hold_from is not None:
            pb = self.rig.pose.bones["head"]
            self.bone(hold_from, "head", tuple(math.degrees(a) for a in pb.rotation_euler))
        self.bone(f, "head", (pitch, roll, yaw))

    def sigh(self, f, k=1.0):
        """Seufzen hinter dem Schleier: Hinterleib hebt und senkt sich, Maske neigt sich."""
        abd = self.rig.pose.bones["abd"]
        abd.scale = (1, 1, 1)
        abd.keyframe_insert("scale", frame=f)
        abd.scale = (1 + 0.06 * k, 1 + 0.06 * k, 1 + 0.08 * k)
        abd.keyframe_insert("scale", frame=f + 14)
        abd.scale = (1, 1, 1)
        abd.keyframe_insert("scale", frame=f + 40)

    def tap(self, f, leg, h=0.12):
        """Ein Bein tippt (Idle)."""
        self.overrides.append((leg, f, [(0, Vector((0, 0, 0))), (3, Vector((0, -0.05, h))), (6, Vector((0, 0, 0)))]))

    def strike(self, f, leg, target, back=0.35):
        """Vorderbein holt aus und schlägt auf einen Weltpunkt (z. B. Glas)."""
        self.overrides.append((leg, f, [(0, None), (6, "raise"), (10, Vector(target)), (16, Vector(target)), (22, None)]))

    def veil_sway(self, f0, f1, amp=4.0, period=50):
        o = self.veil
        o.rotation_mode = "XYZ"
        base = o.rotation_euler.copy()
        f, i = f0, 0
        while f <= f1:
            s = 1 if i % 2 else -1
            o.rotation_euler = (base.x + math.radians(amp * s * 0.6), base.y + math.radians(amp * s), base.z)
            o.keyframe_insert("rotation_euler", frame=f)
            f += period // 2
            i += 1

    # ------------------------------------------------------------------ Füße berechnen
    def _matrix(self, f):
        act = self.rig.animation_data.action
        loc = [act.fcurves.find("location", index=i).evaluate(f) for i in range(3)]
        rot = [act.fcurves.find("rotation_euler", index=i).evaluate(f) for i in range(3)]
        s = self.scale
        return Matrix.Translation(loc) @ Euler(rot, "XYZ").to_matrix().to_4x4() @ Matrix.Diagonal((s, s, s, 1))

    def _mode_at(self, f):
        m = self.modes[0][1]
        for ff, name in sorted(self.modes):
            if ff <= f:
                m = name
        return m

    def _local(self, k, mode):
        r = self.rest[k]
        if mode == "fold":
            return r["att"] + r["d"] * 0.42 + Vector((0, 0, -0.42))
        if mode == "hang":
            return r["att"] + r["d"] * 1.1 + Vector((0, 0, -0.4))
        return Vector((r["tip"].x, r["tip"].y, 0))

    surface = None                 # Funktion (x, y) -> Höhe: Füße auf Dach oder Gelände statt auf z = 0

    def finish(self, f0, f1, ground=0.02):
        gz = (lambda p: self.surface(p.x, p.y) + 0.02) if self.surface else (lambda p: ground)
        keys = {k: {} for k in self.feet}
        planted = {}
        stepping = {}                  # k -> end frame
        prev_M = self._matrix(f0)
        order = [f"{s}{i}" for s, i in self.LEGS]
        for f in range(f0, f1 + 1):
            M = self._matrix(f)
            mode = self._mode_at(f)
            vel = (M.translation - prev_M.translation)
            speed = vel.length * 30
            prev_M = M
            if mode in ("fold", "hang"):
                if f % 2 == 0 or self._mode_at(f - 1) != mode:
                    for k in order:
                        keys[k][f] = M @ self._local(k, mode)
                planted.clear()
                stepping.clear()
                continue
            for k in order:
                want = M @ self._local(k, "stand")
                want.z = gz(want)
                if k not in planted:
                    planted[k] = want
                    keys[k][f + 4] = want.copy()
                    stepping[k] = f + 4
                    continue
                if stepping.get(k, 0) > f:
                    continue
                thr = 0.42 if speed < 2 else 0.75
                if (planted[k] - want).length > thr:
                    side, i = k[0], int(k[1])
                    nb = [f"{side}{j}" for j in (i - 1, i + 1) if 0 <= j < 4] + [("R" if side == "L" else "L") + str(i)]
                    if any(stepping.get(x, 0) > f for x in nb):
                        continue
                    dur = 3 if speed > 3 else 5
                    tgt = want + vel * dur * 0.9
                    tgt.z = gz(tgt)
                    keys[k][f] = planted[k].copy()
                    mid = planted[k].lerp(tgt, 0.5)
                    mid.z = max(planted[k].z, tgt.z) + (0.3 if speed > 3 else 0.2)
                    keys[k][f + dur // 2 + 1] = mid
                    keys[k][f + dur] = tgt
                    planted[k] = tgt
                    stepping[k] = f + dur
        # Einzelbewegungen (tippen, schlagen) überschreiben die Grundbahn im Zeitfenster
        for k, fs, seq in self.overrides:
            span = (fs, fs + seq[-1][0])
            base = None
            for ff in sorted(keys[k]):
                if ff <= fs:
                    base = keys[k][ff]
            if base is None:
                base = self._matrix(fs) @ self._local(k, "stand")
            for ff in [x for x in keys[k] if span[0] <= x <= span[1]]:
                del keys[k][ff]
            M = self._matrix(fs)
            for dt, p in seq:
                if p is None:
                    keys[k][fs + dt] = base.copy()
                elif p == "raise":
                    r = self.rest[k]
                    keys[k][fs + dt] = M @ (r["att"] + r["d"] * 0.5 + Vector((0, -0.25, 0.75)))
                elif isinstance(p, Vector) and p.length < 0.5:
                    keys[k][fs + dt] = base + p
                else:
                    keys[k][fs + dt] = p.copy()
        for k, kk in keys.items():
            ft = self.feet[k]
            for ff in sorted(kk):
                ft.location = kk[ff]
                ft.keyframe_insert("location", frame=ff)


class CraftWidow(Widow):
    """THE WIDOW, handgefertigt (Bild 3): grober Stoff mit Nähten und Fäden, geschnitzte Holzbeine, aufgenähte rote
    Filz-Sanduhr, rissige Maske mit hellen Augen, zerrissener Schleier.  Skelett, IK und Bewegung wie Widow."""

    def _parts(self):
        from . import craft as K
        n, cl = self.name, self.coll
        cloth = K.mat("weave", "widow", 1.9, 1.0, var=0.12, contrast=1.15)
        cloth2 = K.mat("weave", "widow2", 1.9, 1.0, var=0.2, contrast=1.1)
        leg = K.mat("bark", "leg", 1.7, 1.0, var=0.16, contrast=1.1)
        thr = K.mat("felt", "thread", 5, 0, var=0.15)
        red = K.mat("felt", "red", 2.2, 0.9, var=0.05, emit=0.35)
        bone = K.mat("carved", "mask", 2.2, 0.8, var=0.04, contrast=1.1)
        dark = K.mat("felt", "#120c0d", 4, 0.2, var=0, contrast=0.4)
        self.m_eye = K.glow("wd_eye", "#ffd98a", 5.0)
        kit = lambda nm, sd: K.Kit(f"{n}_{nm}", sd, cl)  # noqa: E731

        def seam(k, c, rad, ax, tilt, a0, a1, size=.05, gap=.07, cnt=30):
            """Naht als Großkreis-Bogen auf einem Ellipsoid"""
            u = Vector(ax).normalized(); v = u.cross(Vector(tilt)).normalized()
            pts = []
            for i in range(cnt + 1):
                a = a0 + (a1 - a0) * i / cnt
                d = u * math.cos(a) + v * math.sin(a)
                pts.append(Vector(c) + Vector((d.x * rad[0], d.y * rad[1], d.z * rad[2])) * 1.012)
            nr = lambda p: Vector(((p.x - c[0]) / rad[0] ** 2, (p.y - c[1]) / rad[1] ** 2, (p.z - c[2]) / rad[2] ** 2))  # noqa: E731
            k.limb(pts, [.007] * len(pts), cloth2, sides=4, jitter=.2)
            k.stitches(pts, nr, thr, size, .0042, gap)
            k.frays([(p, nr(p)) for p in pts[::3]], thr, .075, .0026)

        def fuzz(k, c, rad, cnt):
            pts = []
            for _ in range(cnt):
                d = Vector([k.r.gauss(0, 1) for _ in range(3)]).normalized()
                pts.append((Vector(c) + Vector((d.x * rad[0], d.y * rad[1], d.z * rad[2])), d))
            k.frays(pts, thr, .07, .0024)

        # Vorderkörper
        c, rad = (0, CEPH_Y, HZ + .05), (.31, .33, .24)
        k = kit("ceph", 1)
        k.ball(c, rad, cloth, seg=28, rg=18, wob=.12, freq=1.8)
        seam(k, c, rad, (0, -1, .3), (1, 0, 0), -.4, 2.6)
        seam(k, c, rad, (1, 0, .4), (0, 0, 1), 0, 3.0)
        fuzz(k, c, rad, 26)
        k.limb([(0, .02, HZ + .08), (0, .14, HZ + .11), (0, .26, HZ + .16)], [.15, .11, .15], cloth2, sides=10, jitter=.1)
        self.add(k.build(), "body")
        # Hinterleib mit aufgenähter Sanduhr
        self.abd_c = c = Vector((0, .70, HZ + .27)); rad = (.50, .60, .47)
        k = kit("abd", 2)
        k.ball(c, rad, cloth, seg=36, rg=24, wob=.10, freq=1.7)
        seam(k, c, rad, (0, -.55, 1), (0, 1, .6), -2.0, 2.0)
        seam(k, c, rad, (.6, .2, 1), (.7, -1, 0), -1.6, 1.7)
        seam(k, c, rad, (-.7, .1, .8), (.2, 1, .3), -1.5, 1.4)
        fuzz(k, c, rad, 80)

        def on_abd(q):                               # Umriss (x, z) -> Oberseite des Hinterleibs
            d = Vector((q.x / rad[0], .30 + q.z / rad[1] * 1.0, 0))
            d.z = math.sqrt(max(.02, 1 - d.x ** 2 - d.y ** 2))
            return c + Vector((d.x * rad[0], d.y * rad[1], d.z * rad[2])) * (1.035 + q.y * 1.5)
        for tri in ([(-.15, .22), (0, .235), (.15, .22), (.075, .10), (.012, .005), (-.012, .005), (-.075, .10)],
                    [(-.15, -.22), (-.075, -.10), (-.012, -.005), (.012, -.005), (.075, -.10), (.15, -.22), (0, -.235)]):
            k.slab(tri, .012, red, None, on_abd, smooth=False)
            loop = [on_abd(Vector((x * .86, .006, z * .9 + (.012 if z > 0 else -.012)))) for x, z in tri + tri[:1]]
            k.stitches(loop, lambda p: p - c, thr, .034, .0038, .045)
        k.ball(c + Vector((0, .6, -.08)), (.08, .09, .08), cloth2, wob=.2)
        self.add(k.build(), "abd")
        # Maske: geschnitzt, rissig, gesenkter Mund, helle Augen
        fc = self.face_c = Vector((0, CEPH_Y - .36, HZ + .47))
        k = kit("neck", 3)
        k.limb([(0, CEPH_Y - .14, HZ + .1), (0, CEPH_Y - .22, HZ + .24), (0, CEPH_Y - .28, HZ + .4)], [.13, .10, .11], cloth2, sides=10, jitter=.1)
        k.ball(fc + Vector((0, .09, .02)), (.17, .15, .22), cloth2, wob=.12)
        self.add(k.build(), "head")
        k = kit("mask", 4)
        mr = Vector((.172, .115, .235))
        k.ball(fc, mr, bone, seg=26, rg=18, wob=.03, sharp=.03, smooth=False)

        def fp(x, z, out=0.):
            return fc + Vector((x, -mr.y * math.sqrt(max(.03, 1 - (x / mr.x) ** 2 - (z / mr.z) ** 2)) - out, z))
        for x in (1, -1):
            k.ball(fp(x * .066, .035, -.006), (.045, .022, .052), dark, seg=14, rg=9, wob=.12)
            k.ball(fp(x * .066, .030, .012), (.0215, .012, .0235), self.m_eye, seg=12, rg=8, wob=0)
            k.limb([fp(x * .02, .10, .004), fp(x * .07, .115, .006), fp(x * .125, .075, .002)], [.009, .014, .006], bone, sides=5, jitter=.12)
            k.limb([fp(x * .07, -.03, .001), fp(x * .078, -.08, .001), fp(x * .07, -.13, .001)], [.004, .0055, .002], dark, sides=4, jitter=.2)   # Tränenriss
        k.limb([fp(0, .06), fp(0, .0, .012), fp(0, -.035, .02)], [.009, .014, .019], bone, sides=5, jitter=.06)
        k.slab([(-.062, -.026), (-.04, .004), (0, .016), (.04, .004), (.062, -.026), (.03, -.012), (0, -.007), (-.03, -.012)], .012, dark,
               Matrix.Translation(fp(0, -.10, .002)))
        for i in range(6):
            x = -.042 + i * .017
            k.limb([fp(x, -.092 - abs(x) * .32, .006), fp(x + .002, -.112 - abs(x) * .32, .007)], [.006, .001], bone, sides=4, jitter=.1)
        for pts in ([(.03, .20), (.045, .15), (.028, .12), (.05, .09)], [(-.12, .02), (-.105, -.03), (-.12, -.07)], [(-.05, .2), (-.07, .17), (-.06, .14)]):
            k.limb([fp(x, z, .0005) for x, z in pts], [.0022, .0035, .003, .001][:len(pts)], dark, sides=4, jitter=.2)
        self.add(k.build(), "head")
        # Schleier: dunkler Stoff über dem Hinterkopf, Fetzen hängen seitlich herunter
        k = kit("veil", 6)
        k.ball(fc + Vector((0, .035, .035)), (.205, .185, .262), cloth2, seg=26, rg=16, wob=.08, smooth=True,
               cut=lambda v: (v.y > -.045 - .25 * max(0, v.z - .1)) and v.z > -.12)
        for i in range(13):
            a = math.radians(-18 + 216 * i / 12)
            p = fc + Vector((math.cos(a) * .2, math.sin(a) * .18 + .035, -.02))
            L = k.r.uniform(.22, .4)
            M = Matrix.Translation(p) @ Matrix.Rotation(a - math.pi / 2, 4, "Z")
            k.slab([(-.04, .06), (.04, .06), (.034, -L * .6), (.01, -L), (-.004, -L * .7), (-.03, -L * .92)], .008, cloth2, M,
                   lambda q, L=L, s=k.r.uniform(-.05, .05): q + Vector((s * q.z / L, .22 * (q.z / L) ** 2 * L, 0)))
        v = k.build()
        self.add(v, "head")
        self.veil = v
        # Beine: geschnitzte Glieder, Gelenke mit Garn umwickelt, Splitter
        for side, i in self.LEGS:
            nm = f"{side}{i}"
            r = self.rest[nm]
            th = .062 - .004 * abs(i - 1.5)
            for b, p0, p1, r0, r1 in (("a", r["att"], r["knee"], th * 1.05, th * .92), ("b", r["knee"], r["ank"], th * .9, th * .68), ("c", r["ank"], r["tip"], th * .7, .012)):
                k = kit(f"leg{nm}{b}", 100 + i * 7 + ord(b) + (50 if side == "L" else 0))
                d = p1 - p0
                sd = d.cross(Vector((0, 0, 1))).normalized() * d.length * k.r.uniform(-.025, .025)
                pts = [p0 - d * .03] + [p0 + d * t + sd * math.sin(math.pi * t) for t in (.15, .4, .65, .88)] + [p1 + d * (.035 if b != "c" else 0)]
                k.limb(pts, [r0 * .9, r0 * 1.12, r0 * .92, (r0 + r1) / 2, r1 * 1.05, r1 * .95], leg, sides=6, jitter=.11)
                for _ in range(3 if b != "c" else 2):
                    t = k.r.uniform(.15, .85); o = p0 + d * t
                    nn = d.cross(Vector([k.r.gauss(0, 1) for _ in range(3)])).normalized()
                    k.limb([o + nn * r1 * .7, o + nn * (r1 + .05) + d.normalized() * .05], [.011, .002], leg, sides=4, jitter=.1)
                if b != "a":
                    x, y = K._basis(p0, p1)[0].col[0].xyz, K._basis(p0, p1)[0].col[1].xyz
                    k.limb([p0 + (x * math.cos(q) + y * math.sin(q)) * r0 * 1.16 + d.normalized() * (q * .0042 - .03) for q in [j * .75 for j in range(20)]], [.0065] * 20, thr, sides=4, jitter=.12)
                self.add(k.build(), f"lg{nm}{b}")
