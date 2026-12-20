"""3D-Monster. Jedes Monster hat ein eigenes Skelett (gleiche Knochennamen wie die Figuren, damit
anim.locomote/pose funktionieren), eigene Proportionen und ein eigenes Bewegungsprofil.

Quelle der Designs: videos/_serie/db20/monsters.json (eigene Datenbank der Serie).
"""
import math

import bpy
from mathutils import Euler, Matrix, Vector

from . import core as C


def checker_mat(name, c1, c2, scale=9.0, rough=0.75):
    """Schachbrett-Stoff (Objekt-Koordinaten, wandert also mit dem Körperteil mit)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = rough
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ck = nt.nodes.new("ShaderNodeTexChecker")
    ck.inputs["Scale"].default_value = scale
    ck.inputs["Color1"].default_value = (*[C.srgb_to_lin(v) for v in c1], 1)
    ck.inputs["Color2"].default_value = (*[C.srgb_to_lin(v) for v in c2], 1)
    nt.links.new(tc.outputs["Object"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], bsdf.inputs["Base Color"])
    return m


def _frame_at(d):
    d = Vector(d).normalized()
    x = d.cross(Vector((0, 0, 1))).normalized()
    z = x.cross(d).normalized()
    return d, Matrix((x, d, z)).transposed().to_quaternion()


def _diamond(name, w, h, t, material, coll):
    """Senkrechte Raute in der XZ-Ebene (Y = Dicke, nach außen)."""
    import bmesh
    bm = bmesh.new()
    ring = [(0, h), (w, 0), (0, -h), (-w, 0)]
    front = [bm.verts.new((x, -t / 2, z)) for x, z in ring]
    back = [bm.verts.new((x, t / 2, z)) for x, z in ring]
    bm.faces.new(front)
    bm.faces.new(list(reversed(back)))
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((front[i], back[i], back[j], front[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return C._obj_from_bm(name, bm, material, smooth=False, coll=coll)


class Creature:
    """Basisklasse: Skelett + Teile; Bewegungs-Helfer, die jedes Monster nutzen kann."""
    mouth = None

    def __init__(self, name, loc=(0, 0, 0), rot_z=0.0, coll=None):
        self.name = name
        self.coll = coll or C.collection(name)
        self.parts = []
        self._build()
        self.rig.location = loc
        self.rig.rotation_euler = (0, 0, math.radians(rot_z))
        self.cur_loc = Vector(loc)
        self.cur_rz = rot_z

    # -- Skelett
    def _rig(self, hip_z, sh_z, head_top, sw, hip_w, wrist_z, ankle_z):
        n = self.name
        arm_d = bpy.data.armatures.new(n + "_rig")
        rig = bpy.data.objects.new(n + "_rig", arm_d)
        C.link(rig, self.coll)
        self.rig = rig
        bpy.context.view_layer.objects.active = rig
        bpy.ops.object.mode_set(mode="EDIT")
        eb = arm_d.edit_bones

        def bone(name, head, tail, parent=None):
            b = eb.new(name)
            b.head, b.tail = Vector(head), Vector(tail)
            if parent:
                b.parent = eb[parent]
            return b

        el_z = (sh_z + wrist_z) / 2
        kn_z = (hip_z + ankle_z) / 2
        bone("root", (0, 0, 0), (0, -0.2, 0))
        bone("hips", (0, 0, hip_z), (0, 0, hip_z + 0.12), "root")
        bone("spine", (0, 0, hip_z + 0.12), (0, 0, sh_z + 0.04), "hips")
        bone("head", (0, 0, sh_z + 0.04), (0, 0, head_top), "spine")
        for s, sx in (("L", 1), ("R", -1)):
            bone(f"arm_{s}", (sx * sw, 0, sh_z), (sx * (sw + 0.04), 0, el_z), "spine")
            bone(f"fore_{s}", (sx * (sw + 0.04), 0, el_z), (sx * (sw + 0.06), -0.01, wrist_z), f"arm_{s}")
            bone(f"thigh_{s}", (sx * hip_w, 0, hip_z), (sx * hip_w, -0.01, kn_z), "hips")
            bone(f"shin_{s}", (sx * hip_w, -0.01, kn_z), (sx * hip_w, 0, ankle_z), f"thigh_{s}")
        bpy.ops.object.mode_set(mode="OBJECT")
        for pb in rig.pose.bones:
            pb.rotation_mode = "XYZ"
        return dict(el_z=el_z, kn_z=kn_z)

    def add(self, ob, bone_name):
        C.parent_keep(ob, self.rig, bone_name)
        self.parts.append(ob)
        return ob

    # -- Animation (Grad)
    def pose(self, frame, bones):
        for b, r in bones.items():
            pb = self.rig.pose.bones[b]
            pb.rotation_euler = Euler(tuple(math.radians(a) for a in r), "XYZ")
            pb.keyframe_insert("rotation_euler", frame=frame)

    def move(self, frame, loc=None, rot_z=None):
        if loc is not None:
            self.rig.location = loc
            self.rig.keyframe_insert("location", frame=frame)
            self.cur_loc = Vector(loc)
        if rot_z is not None:
            self.rig.rotation_euler = (0, 0, math.radians(rot_z))
            self.rig.keyframe_insert("rotation_euler", frame=frame)
            self.cur_rz = rot_z

    def hold(self, f0, f1, bones=("spine", "head", "arm_L", "arm_R", "fore_L", "fore_R", "thigh_L", "thigh_R", "shin_L", "shin_R")):
        """Einfrieren: aktuelle Pose bei f0 und f1 festhalten (unnatürliche Stille)."""
        sc = bpy.context.scene
        sc.frame_set(f0)
        cur = {b: tuple(math.degrees(a) for a in self.rig.pose.bones[b].rotation_euler) for b in bones}
        self.pose(f0, cur)
        self.pose(f1, cur)
        loc = self.rig.location.copy()
        self.move(f0, tuple(loc))
        self.move(f1, tuple(loc))


class LaughingMan(Creature):
    """K-01 THE LAUGHING MAN – hagerer Clown, 2,10 m, Schachbrett-Anzug, rote Riesenschuhe, schiefer Hut.

    Bewegung (Datenbank): friert mitten im Schritt ein, springt ruckartig zur Seite, Kopf kippt in drei Stufen
    bis 40°, tänzelnder Seitschritt, Finger trommeln.  Abgrenzung: keine orangen Haare, kein silberner Anzug,
    kein Ballon, keine roten Linien über den Augen.
    """
    H = 2.10

    def _build(self):
        n = self.name
        bone_w, mint, black, red, teeth = (0.91, 0.89, 0.82), (0.50, 0.72, 0.64), (0.08, 0.085, 0.1), (0.64, 0.14, 0.17), (0.85, 0.77, 0.42)
        m_suit = checker_mat("lm_suit", mint, bone_w, scale=3.2)
        m_face = C.mat("lm_face", (0.93, 0.92, 0.88), 0.45, sss=0.1)
        m_black = C.mat("lm_black", black, 0.6)
        m_glove = C.mat("lm_glove", (0.95, 0.95, 0.93), 0.5)
        m_shoe = C.mat("lm_shoe", red, 0.25, spec=0.6)
        m_teeth = C.mat("lm_teeth", teeth, 0.35)
        m_mouth = C.mat("lm_mouth", (0.1, 0.02, 0.03), 0.5)
        m_eye = C.emission_mat("lm_eye", (1.0, 0.86, 0.45), 6.0)
        m_crack = C.mat("lm_crack", (0.25, 0.22, 0.2), 0.8)
        hip_z, sh_z = 1.12, 1.60
        r = 0.215
        hc = Vector((0, 0, sh_z + 0.1 + r * 1.1))
        self.head_c = hc
        d = self._rig(hip_z, sh_z, hc.z + r * 1.4, sw=0.2, hip_w=0.085, wrist_z=0.72, ankle_z=0.11)
        cl = self.coll
        A = self.add
        # Körper (schmal, lang)
        A(C.sphere(n + "_torso", (0, 0, hip_z + 0.26), (0.17, 0.12, 0.33), material=m_suit, coll=cl), "spine")
        A(C.sphere(n + "_pelvis", (0, 0, hip_z + 0.02), (0.15, 0.11, 0.1), material=m_suit, coll=cl), "hips")
        for i, z in enumerate((hip_z + 0.42, hip_z + 0.27, hip_z + 0.12)):
            A(C.sphere(n + f"_pom{i}", (0, -0.12, z), (0.028, 0.02, 0.028), material=m_black, coll=cl), "spine")
        # Halskrause: Ring aus Rüschen
        for i in range(14):
            a = 2 * math.pi * i / 14
            A(C.sphere(n + f"_ruff{i}", (math.cos(a) * 0.13, math.sin(a) * 0.11, sh_z + 0.05), (0.06, 0.06, 0.035),
                       material=m_black, seg=10, rings=6, coll=cl), "spine")
        for s, sx in (("L", 1), ("R", -1)):
            sh = Vector((sx * 0.2, 0, sh_z))
            el = Vector((sx * 0.24, 0, d["el_z"]))
            wr = Vector((sx * 0.26, -0.01, 0.72))
            A(C.sphere(n + f"_shoulder_{s}", sh, (0.055, 0.055, 0.055), material=m_suit, coll=cl), "spine")
            A(C.capsule(n + f"_uarm_{s}", sh, el, 0.045, 0.04, m_suit, coll=cl), f"arm_{s}")
            A(C.capsule(n + f"_farm_{s}", el, wr, 0.04, 0.036, m_suit, coll=cl), f"fore_{s}")
            A(C.sphere(n + f"_cuff_{s}", wr + Vector((0, 0, 0.01)), (0.05, 0.05, 0.025), material=m_black, coll=cl), f"fore_{s}")
            A(C.sphere(n + f"_hand_{s}", wr + Vector((0, 0, -0.05)), (0.05, 0.04, 0.06), material=m_glove, coll=cl), f"fore_{s}")
            for k in range(4):     # lange Finger
                fx = sx * (0.02 - 0.014 * k) * -1
                p0 = wr + Vector((fx, -0.015 + 0.008 * k, -0.09))
                A(C.capsule(n + f"_fing_{s}{k}", p0, p0 + Vector((fx * 0.4, -0.02, -0.11 + 0.01 * abs(k - 1.5))), 0.012, 0.009, m_glove, seg=8,
                            coll=cl), f"fore_{s}")
            hp = Vector((sx * 0.085, 0, hip_z))
            kn = Vector((sx * 0.085, -0.01, d["kn_z"]))
            an = Vector((sx * 0.085, 0, 0.11))
            A(C.capsule(n + f"_thigh_{s}", hp, kn, 0.055, 0.045, m_suit, coll=cl), f"thigh_{s}")
            A(C.capsule(n + f"_shin_{s}", kn, an, 0.045, 0.038, m_suit, coll=cl), f"shin_{s}")
            A(C.sphere(n + f"_shoe_{s}", an + Vector((0, -0.12, -0.05)), (0.1, 0.24, 0.075), material=m_shoe, coll=cl), f"shin_{s}")
        # Kopf: leicht eiförmig, Schminke weiß
        A(C.capsule(n + "_neck", (0, 0, sh_z), (0, 0, sh_z + 0.12), 0.045, 0.045, m_face, coll=cl), "head")
        ax = Vector((r, r * 0.95, r * 1.12))
        A(C.sphere(n + "_head", hc, tuple(ax), material=m_face, seg=40, rings=28, coll=cl), "head")

        def surf(dv, out=0.0):
            dv = Vector(dv).normalized()
            p = hc + Vector((dv.x * ax.x, dv.y * ax.y, dv.z * ax.z))
            return p + dv * out, dv

        for s, sx in (("L", 1), ("R", -1)):
            p, dv = surf((sx * 0.36, -1, 0.18), 0.0)
            _, q = _frame_at(dv)
            dia = _diamond(n + f"_diamond_{s}", 0.05, 0.095, 0.012, m_black, cl)
            dia.rotation_mode = "QUATERNION"
            dia.rotation_quaternion = q
            dia.location = p
            A(dia, "head")
            pe, _ = surf((sx * 0.36, -1, 0.18), 0.008)
            A(C.sphere(n + f"_eye_{s}", pe, (0.014, 0.008, 0.014), material=m_eye, rot=q, coll=cl), "head")
        # Grinsen: dunkles Band entlang eines nach oben gebogenen Bogens, obere + untere Zahnreihe
        self.grin = []
        N = 13
        for i in range(N):
            u = (i / (N - 1)) * 2 - 1                        # -1..1
            a = math.radians(44 * u)
            zz = -0.5 + 0.2 * u * u                          # Mundwinkel hoch = Grinsen
            pt, dt = surf((math.sin(a), -math.cos(a), zz), -0.001)
            _, qt = _frame_at(dt)
            hgt = 0.036 * (1 - 0.55 * u * u)
            b = C.sphere(n + f"_grin{i}", pt, (0.024, 0.006, hgt), material=m_mouth, rot=qt, seg=10, rings=6, coll=cl)
            A(b, "head")
            self.grin.append(b)
            if 0 < i < N - 1:
                up = qt @ Vector((0, 0, 1))
                for row, sg in (("u", 1), ("l", -1)):
                    tl = pt + dt * 0.006 + up * sg * hgt * 0.55
                    t = C.box(n + f"_tooth{row}{i}", (0.015, 0.008, hgt * 0.7), tl, m_teeth, bevel=0.003, coll=cl)
                    t.rotation_mode = "QUATERNION"
                    t.rotation_quaternion = qt
                    A(t, "head")
        # Riss quer über die Schminke (Segmente auf der Oberfläche)
        pts = [surf(v, 0.002)[0] for v in ((-0.2, -1, 1.05), (-0.08, -1, 0.82), (-0.15, -1, 0.62), (0.02, -1, 0.42), (-0.06, -1, 0.2), (0.1, -1, 0.02), (0.6, -1, -0.12))]
        for i in range(len(pts) - 1):
            A(C.capsule(n + f"_crack{i}", pts[i], pts[i + 1], 0.0032, 0.0032, m_crack, seg=6, coll=cl), "head")
        # Melonenhut, schief
        hat_c = hc + Vector((0.04, 0.01, ax.z * 0.86))
        dome = C.sphere(n + "_hat", hat_c + Vector((0, 0, 0.05)), (0.12, 0.12, 0.1), material=m_black, coll=cl)
        brim = C.cone(n + "_brim", 0.18, 0.18, 0.018, hat_c, m_black, seg=24, coll=cl)
        band = C.cone(n + "_band", 0.122, 0.122, 0.03, hat_c + Vector((0, 0, 0.025)), C.mat("lm_band", red, 0.5), seg=24, coll=cl)
        for o in (dome, brim, band):
            o.parent = None
        hat = bpy.data.objects.new(n + "_hatroot", None)
        C.link(hat, cl)
        hat.location = hat_c
        for o in (dome, brim, band):
            o.location -= hat_c
            o.parent = hat
        hat.rotation_euler = (math.radians(-6), math.radians(-14), 0)
        A(hat, "head")

    # ---- eigene Bewegungen (Bewegungsprofil aus der Datenbank)
    def tilt_head(self, f, deg=40, steps=3, gap=7, yaw=0):
        """Kopf ruckt in Stufen schief (jede Stufe 2 Bilder, dazwischen Stillstand)."""
        prev = 0
        for i in range(1, steps + 1):
            a = deg * i / steps
            self.pose(f + (i - 1) * gap, {"head": (0, yaw * (i - 1) / steps, prev)})
            self.pose(f + (i - 1) * gap + 2, {"head": (0, yaw * i / steps, a)})
            prev = a

    def snap_head(self, f, tilt=0, yaw=0, pitch=0):
        self.pose(f, {"head": (pitch, yaw, tilt)})

    def side_jump(self, f, dx, dur=5):
        """Ruckartiger Sprung zur Seite (in eigener Blickrichtung rechts/links), mit kurzem Abheben."""
        rz = math.radians(self.cur_rz)
        side = Vector((math.cos(rz), math.sin(rz), 0)) * dx
        p0 = self.cur_loc.copy()
        self.move(f, tuple(p0))
        self.pose(f, {"thigh_L": (0, 0, 0), "thigh_R": (0, 0, 0), "spine": (0, 0, 0)})
        mid = p0 + side * 0.6
        self.move(f + dur // 2, (mid.x, mid.y, 0.18))
        self.pose(f + dur // 2, {"thigh_L": (0, 0, 18 * (1 if dx > 0 else -1)), "thigh_R": (0, 0, 18 * (1 if dx > 0 else -1)),
                                 "spine": (0, 0, -10 * (1 if dx > 0 else -1))})
        p1 = p0 + side
        self.move(f + dur, (p1.x, p1.y, 0))
        self.pose(f + dur, {"thigh_L": (0, 0, 0), "thigh_R": (0, 0, 0), "spine": (0, 0, 0)})

    def giggle(self, f0, f1, amp=4):
        """Kichern: Schultern und Oberkörper zucken schnell, Kopf wippt."""
        f = f0
        i = 0
        while f <= f1:
            a = amp if i % 2 else -amp * 0.5
            self.pose(f, {"spine": (a * 0.6, 0, 0), "arm_L": (0, 0, 6 + a), "arm_R": (0, 0, -6 - a)})
            f += 2
            i += 1

    def grin_wide(self, f, k=1.0, dur=6):
        """Mund reißt auf (Band wird höher)."""
        for mo in self.grin:
            mo.keyframe_insert("scale", frame=f)
            s = mo.scale.copy()
            mo.scale = (s.x, s.y, s.z * k)
            mo.keyframe_insert("scale", frame=f + dur)

    def drum_fingers(self, f0, f1, side="R"):
        f = f0
        i = 0
        while f <= f1:
            self.pose(f, {f"fore_{side}": (-50 + (8 if i % 2 else 0), 0, 0)})
            f += 3
            i += 1

    def idle(self, f0, f1):
        """Ruhehaltung: leicht vorgebeugt, Arme hängen lang, minimales Schwanken (wirkt lauernd)."""
        f = f0
        i = 0
        while f <= f1:
            a = 1 if i % 2 else -1
            self.pose(f, {"spine": (8, 0, 1.5 * a), "arm_L": (3, 0, 3 + a), "arm_R": (3, 0, -3 + a), "fore_L": (-5, 0, 0),
                          "fore_R": (-5, 0, 0), "head": (-6, 0, 0)})
            f += 40
            i += 1
