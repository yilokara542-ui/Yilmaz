"""Stilisierte 3D-Figuren mit Skelett, beweglichen Augen, Lidern, Brauen und animierbarem Mund.

Ein Bausystem für alle Menschen der Serie: gleicher Körperbau, gleiche Gesichtstechnik, eigene
Kleidung, Haare und Proportionen pro Figur (PRESETS). Gesichtsausdrücke (EXPR) werden als Keyframes
auf Brauen, Lider, Pupillen und Mund-Shapekeys gesetzt, also während der Handlung animiert.
"""
import math

import bmesh
import bpy
from mathutils import Euler, Matrix, Quaternion, Vector

from . import core as C

# ----------------------------------------------------------------- Figuren-Vorlagen
PRESETS = {
    # Hauptfigur (THE OUTCAST in 3D): blass, dunkelrote Kapuzenjacke, Kapuze auf
    "outcast": dict(skin="#efe3d8", top="#7c1820", top2="#5e1118", pants="#26282f", shoes="#121216",
                    hair=None, hood=True, brow="#2a1a14", height=1.0, width=1.0, head=1.0),
    "leni": dict(skin="#f6dccb", top="#c22a2a", top2="#9c1f22", pants="#2b3a5c", shoes="#3a2418",
                 hair="pigtails", hair_col="#9a5a2c", hood=False, brow="#7a4424", height=0.86, width=0.92, head=1.02),
    "ranger": dict(skin="#e6c2a2", top="#3f5a3a", top2="#2f452c", pants="#4a3a2a", shoes="#1e1a16",
                   hair="cap", hair_col="#7a1f1f", hood=False, brow="#5a5a5a", height=1.06, width=1.12, head=0.96),
}

# Ausdrücke: Brauen (Höhe, Neigung; Neigung > 0 = innen hoch), Lider (oben, unten 0..1),
# Pupillengröße, Mund-Shapekeys, Schweißtropfen, Mundneigung, Augen-Blick (yaw, pitch)
EXPR = {
    "neutral":    dict(brow=(0.0, 0.0), lid=(0.24, 0.0), pupil=1.0, mouth={}, sweat=0),
    "verängstigt": dict(brow=(0.022, 0.38), lid=(0.0, 0.0), pupil=0.78, mouth={"open": 0.45, "frown": 0.6}, sweat=0),
    "überrascht": dict(brow=(0.045, 0.08), lid=(0.0, 0.0), pupil=0.72, mouth={"o": 1.0}, sweat=0),
    "verwirrt":   dict(brow=(0.02, 0.0), brow_l=(0.045, -0.15), brow_r=(-0.006, 0.25), lid=(0.16, 0.0), pupil=1.0,
                       mouth={"frown": 0.25}, tilt=0.18, sweat=0),
    "nervös":     dict(brow=(0.01, 0.3), lid=(0.22, 0.0), pupil=0.9, mouth={"frown": 0.45, "wide": 0.25, "open": 0.12}, sweat=1),
    "traurig":    dict(brow=(-0.004, 0.48), lid=(0.42, 0.06), pupil=1.0, mouth={"frown": 0.85}, sweat=0),
    "panisch":    dict(brow=(0.06, 0.52), lid=(0.0, 0.0), pupil=0.55, mouth={"open": 1.3, "wide": 0.55, "frown": 0.35}, sweat=1),
    "misstrauisch": dict(brow=(-0.018, -0.36), lid=(0.46, 0.26), pupil=1.0, mouth={"wide": 0.1}, sweat=0),
    "erleichtert": dict(brow=(0.01, 0.12), lid=(0.3, 0.1), pupil=1.0, mouth={"smile": 0.7}, sweat=0),
}
EXPR_DE_EN = {"afraid": "verängstigt", "surprised": "überrascht", "confused": "verwirrt", "nervous": "nervös",
              "sad": "traurig", "panic": "panisch", "suspicious": "misstrauisch", "relief": "erleichtert"}

MOUTH_KEYS = ("open", "o", "smile", "frown", "wide")
BROW_BASE = 0.2      # gleicht die Kugelkrümmung aus: Neigung 0 wirkt dann waagerecht (nicht böse)


def lid_scale(hs, v):
    """Lid offen (< 2 %) = ganz unsichtbar, sonst wächst es von der Kante über das Auge"""
    if v < 0.02:
        return (1e-4, 1e-4, 1e-4)
    return (0.1 * hs, 0.05, 0.102 * hs * v)


class Character:
    """Hält alle Teile einer Figur und bietet Animation: pose, expr, look, blink."""

    def __init__(self, name, preset="outcast", loc=(0, 0, 0), rot_z=0.0, coll=None):
        self.name = name
        self.p = dict(PRESETS[preset])
        self.coll = coll or C.collection(name)
        self.cur = {}
        self._build()
        self.rig.location = loc
        self.rig.rotation_euler = (0, 0, rot_z)

    # ------------------------------------------------------------- Aufbau
    def _build(self):
        p = self.p
        n = self.name
        h, w, hs = p["height"], p["width"], p["head"]
        m_skin = C.mat(f"{n}_skin", C.hexrgb(p["skin"]), rough=0.55, sss=0.15)
        m_top = C.mat(f"{n}_top", C.hexrgb(p["top"]), rough=0.8)
        m_top2 = C.mat(f"{n}_top2", C.hexrgb(p["top2"]), rough=0.85)
        m_pants = C.mat(f"{n}_pants", C.hexrgb(p["pants"]), rough=0.85)
        m_shoe = C.mat(f"{n}_shoe", C.hexrgb(p["shoes"]), rough=0.45)
        m_white = C.mat("eye_white", (0.97, 0.97, 0.95), rough=0.25, spec=0.6)
        m_pupil = C.mat("eye_pupil", (0.02, 0.02, 0.025), rough=0.08, spec=0.9)
        m_glint = C.emission_mat("eye_glint", (1, 1, 1), 2.5)
        m_brow = C.mat(f"{n}_brow", C.hexrgb(p["brow"]), rough=0.7)
        m_mouth = C.mat("mouth_in", (0.22, 0.04, 0.05), rough=0.5)
        m_blush = C.mat(f"{n}_blush", (0.96, 0.66, 0.62), rough=0.7)
        m_sweat = C.mat("sweat", (0.55, 0.8, 1.0), rough=0.05, spec=0.8)

        # Maße (Meter)
        hip_z, sh_z = 0.76 * h, 1.14 * h
        self.head_r = r = 0.34 * hs
        self.head_c = hc = Vector((0, 0, sh_z + 0.04 + r * 1.0))
        # --- Skelett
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
                b.use_connect = False
            return b

        bone("root", (0, 0, 0), (0, -0.2, 0))
        bone("hips", (0, 0, hip_z), (0, 0, hip_z + 0.12), "root")
        bone("spine", (0, 0, hip_z + 0.12), (0, 0, sh_z + 0.04), "hips")
        bone("head", (0, 0, sh_z + 0.04), (0, 0, sh_z + 0.04 + 2 * r), "spine")
        for s, sx in (("L", 1), ("R", -1)):
            sw = 0.24 * w
            bone(f"arm_{s}", (sx * sw, 0, sh_z), (sx * (sw + 0.04), 0, sh_z - 0.25 * h), "spine")
            bone(f"fore_{s}", (sx * (sw + 0.04), 0, sh_z - 0.25 * h), (sx * (sw + 0.06), -0.01, sh_z - 0.48 * h), f"arm_{s}")
            bone(f"thigh_{s}", (sx * 0.1 * w, 0, hip_z), (sx * 0.1 * w, -0.01, 0.42 * h), "hips")
            bone(f"shin_{s}", (sx * 0.1 * w, -0.01, 0.42 * h), (sx * 0.1 * w, 0, 0.1 * h), f"thigh_{s}")
        bpy.ops.object.mode_set(mode="OBJECT")
        for pb in rig.pose.bones:
            pb.rotation_mode = "XYZ"
        rig.show_in_front = False
        self.parts = []

        def add(ob, bone_name):
            C.parent_keep(ob, rig, bone_name)
            self.parts.append(ob)
            if ob.name not in self.coll.objects:
                for c in ob.users_collection:
                    c.objects.unlink(ob)
                self.coll.objects.link(ob)
            return ob

        cl = self.coll
        # --- Körper
        add(C.sphere(n + "_torso", (0, 0, hip_z + 0.21 * h), (0.25 * w, 0.18 * w, 0.27 * h), material=m_top, coll=cl), "spine")
        add(C.sphere(n + "_pelvis", (0, 0, hip_z + 0.02), (0.2 * w, 0.15 * w, 0.1), material=m_pants, coll=cl), "hips")
        add(C.box(n + "_pocket", (0.26 * w, 0.03, 0.09 * h), (0, -0.165 * w, hip_z + 0.13 * h), material=m_top2, bevel=0.015, coll=cl), "spine")
        if p.get("hood"):
            for sx in (1, -1):
                add(C.capsule(n + f"_string{sx}", (sx * 0.05, -0.17 * w, sh_z - 0.02), (sx * 0.055, -0.185 * w, sh_z - 0.14), 0.008,
                              material=C.mat("string", (0.92, 0.92, 0.9)), coll=cl), "spine")
        for s, sx in (("L", 1), ("R", -1)):
            sw = 0.24 * w
            sh = Vector((sx * sw, 0, sh_z))
            el = Vector((sx * (sw + 0.04), 0, sh_z - 0.25 * h))
            wr = Vector((sx * (sw + 0.06), -0.01, sh_z - 0.48 * h))
            add(C.sphere(n + f"_shoulder_{s}", sh + Vector((-sx * 0.01, 0, -0.01)), (0.064 * w, 0.064 * w, 0.064 * w), material=m_top, coll=cl), "spine")
            add(C.capsule(n + f"_uarm_{s}", sh, el, 0.058 * w, 0.052 * w, m_top, coll=cl), f"arm_{s}")
            add(C.capsule(n + f"_farm_{s}", el, wr, 0.052 * w, 0.046 * w, m_top, coll=cl), f"fore_{s}")
            add(C.sphere(n + f"_hand_{s}", wr + Vector((0, 0, -0.045)), (0.05, 0.042, 0.06), material=m_skin, coll=cl), f"fore_{s}")
            hp = Vector((sx * 0.1 * w, 0, hip_z))
            kn = Vector((sx * 0.1 * w, -0.01, 0.42 * h))
            an = Vector((sx * 0.1 * w, 0, 0.1 * h))
            add(C.capsule(n + f"_thigh_{s}", hp, kn, 0.075 * w, 0.065 * w, m_pants, coll=cl), f"thigh_{s}")
            add(C.capsule(n + f"_shin_{s}", kn, an, 0.064 * w, 0.056 * w, m_pants, coll=cl), f"shin_{s}")
            add(C.sphere(n + f"_shoe_{s}", an + Vector((0, -0.045, -0.045)), (0.075, 0.13, 0.062), material=m_shoe, coll=cl), f"shin_{s}")
        # --- Kopf
        add(C.sphere(n + "_neck", (0, 0, sh_z + 0.03), (0.07, 0.07, 0.07), material=m_skin, coll=cl), "head")
        add(C.sphere(n + "_head", hc, (r, r * 0.96, r * 0.97), material=m_skin, seg=40, rings=28, coll=cl), "head")
        for sx in (1, -1):   # Ohren
            add(C.sphere(n + f"_ear{sx}", hc + Vector((sx * r * 0.97, 0.02, 0.0)), (0.035, 0.05, 0.07), material=m_skin, coll=cl), "head")
        if p.get("hood"):
            add(self._hood(n + "_hood", hc, r, m_top), "head")
        if p.get("hair") == "pigtails":
            m_hair = C.mat(f"{n}_hair", C.hexrgb(p["hair_col"]), rough=0.7)
            add(self._cap(n + "_hair", hc, r * 1.04, m_hair, front_cut=0.05, low_cut=-0.15), "head")
            for sx in (1, -1):
                add(C.sphere(n + f"_tail{sx}", hc + Vector((sx * r * 1.05, 0.08, -0.05)), (0.08, 0.08, 0.12), material=m_hair, coll=cl), "head")
        if p.get("hair") == "cap":
            m_cap = C.mat(f"{n}_cap", C.hexrgb(p["hair_col"]), rough=0.9)
            add(self._cap(n + "_cap", hc + Vector((0, 0.01, 0.06)), r * 1.05, m_cap, front_cut=1.0, low_cut=0.2), "head")
            add(C.sphere(n + "_capbrim", hc + Vector((0, -r * 0.5, r * 0.62)), (r * 0.75, r * 0.45, 0.03), material=m_cap, coll=cl), "head")

        # --- Gesicht
        def frame_at(d):
            """Gesichtsrahmen: Y = nach außen (Flächennormale), X waagerecht, Z nach oben (kein Verkippen)"""
            d = Vector(d).normalized()
            x = d.cross(Vector((0, 0, 1))).normalized()
            z = x.cross(d).normalized()
            m = Matrix((x, d, z)).transposed()
            return d, m.to_quaternion()

        self.eye = {}
        for s, sx in (("L", 1), ("R", -1)):
            d, q = frame_at((sx * 0.37, -1, 0.1))
            up = q @ Vector((0, 0, 1))
            ec = hc + d * (r - 0.004)
            add(C.sphere(n + f"_sclera_{s}", ec, (0.085 * hs, 0.032, 0.1 * hs), material=m_white, rot=q, coll=cl), "head")
            piv = bpy.data.objects.new(n + f"_look_{s}", None)
            C.link(piv, cl)
            piv.location = hc
            add(piv, "head")
            piv.rotation_mode = "QUATERNION"
            bpy.context.view_layer.update()
            piv_q0 = piv.matrix_basis.to_quaternion()
            pu = C.sphere(n + f"_pupil_{s}", hc + d * (r + 0.022), (0.036 * hs, 0.016, 0.046 * hs), material=m_pupil, rot=q, coll=cl)
            C.parent_keep(pu, piv)
            self.parts.append(pu)
            gl = C.sphere(n + f"_glint_{s}", hc + d * (r + 0.036) + up * 0.018 + (q @ Vector((-0.012, 0, 0))), (0.011, 0.006, 0.011), material=m_glint, rot=q, coll=cl)
            C.parent_keep(gl, pu)
            self.parts.append(gl)
            lu = self._lid(n + f"_lidU_{s}", m_skin, top=True)
            lu.rotation_mode = "QUATERNION"
            lu.rotation_quaternion = q
            lu.location = hc + d * (r + 0.006) + up * 0.102 * hs
            lu.scale = (1e-4, 1e-4, 1e-4)
            add(lu, "head")
            ll = self._lid(n + f"_lidL_{s}", m_skin, top=False)
            ll.rotation_mode = "QUATERNION"
            ll.rotation_quaternion = q
            ll.location = hc + d * (r + 0.006) - up * 0.102 * hs
            ll.scale = (1e-4, 1e-4, 1e-4)
            add(ll, "head")
            db, qb = frame_at((sx * 0.37, -1, 0.5))
            bl = hc + db * (r + 0.012)
            br = C.sphere(n + f"_brow_{s}", bl, (0.078 * hs, 0.02, 0.019), material=m_brow, rot=qb, coll=cl)
            add(br, "head")
            dc, qc = frame_at((sx * 0.58, -1, -0.2))
            add(C.sphere(n + f"_blush_{s}", hc + dc * (r - 0.006), (0.055, 0.012, 0.03), material=m_blush, rot=qc, coll=cl), "head")
            self.eye[s] = dict(look=piv, look_q0=piv_q0, pupil=pu, lidU=lu, lidL=ll, brow=br, brow_loc=br.location.copy(),
                               brow_q=qb.copy(), brow_up=qb @ Vector((0, 0, 1)), sx=sx, pupil_s=pu.scale.copy())
        dm, qm = frame_at((0, -1, -0.45))
        mo = self._mouth(n + "_mouth", m_mouth, 0.064 * hs, 0.011)
        mo.rotation_mode = "QUATERNION"
        mo.rotation_quaternion = qm
        mo.location = hc + dm * (r + 0.003)
        add(mo, "head")
        self.mouth, self.mouth_q = mo, qm.copy()
        sw_ = C.sphere(n + "_sweat", hc + Vector((r * 0.75, -r * 0.55, r * 0.55)), (0.0001, 0.0001, 0.0001), material=m_sweat, coll=cl)
        add(sw_, "head")
        self.sweat = sw_
        bpy.context.view_layer.update()
        self.expr(1, "neutral", blend=0)

    def _hood(self, name, hc, r, m):
        bm = bmesh.new()
        R = r * 1.14
        bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=R)
        kill = [v for v in bm.verts if v.co.y < -0.12 * R or (v.co.z < -0.62 * R and v.co.y < 0.4 * R)]
        bmesh.ops.delete(bm, geom=kill, context="VERTS")
        for v in bm.verts:   # Kapuze hinten etwas länger, oben leichte Spitze
            if v.co.y > 0.3 * R and v.co.z > 0.5 * R:
                v.co.y += 0.06 * R * (v.co.z / R)
        ob = C._obj_from_bm(name, bm, m, coll=self.coll)
        ob.location = hc + Vector((0, 0.035, 0.03))
        md = ob.modifiers.new("solid", "SOLIDIFY")
        md.thickness = 0.035
        md.offset = 1
        return ob

    def _cap(self, name, hc, R, m, front_cut=0.05, low_cut=-0.15):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=22, radius=R)
        kill = [v for v in bm.verts if v.co.z < low_cut * R or (v.co.y < -front_cut * R and v.co.z < 0.45 * R)]
        bmesh.ops.delete(bm, geom=kill, context="VERTS")
        ob = C._obj_from_bm(name, bm, m, coll=self.coll)
        ob.location = hc
        md = ob.modifiers.new("solid", "SOLIDIFY")
        md.thickness = 0.02
        md.offset = 1
        return ob

    def _lid(self, name, m, top=True):
        """Halbes Ellipsoid, Ursprung an der Lidkante: Skalierung z wächst über das Auge."""
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=1.0)
        for v in bm.verts:
            v.co.z += -1.0 if top else 1.0
        return C._obj_from_bm(name, bm, m, coll=self.coll)

    def _mouth(self, name, m, w, h):
        """Flache Ellipse mit Shapekeys open, o, smile, frown, wide."""
        N = 28
        bm = bmesh.new()
        vs = [bm.verts.new((w * math.cos(2 * math.pi * i / N), 0, h * math.sin(2 * math.pi * i / N))) for i in range(N)]
        bm.faces.new(vs)
        ob = C._obj_from_bm(name, bm, m, smooth=False, coll=self.coll)
        md = ob.modifiers.new("solid", "SOLIDIFY")
        md.thickness = 0.012
        ob.shape_key_add(name="Basis")
        for k in MOUTH_KEYS:
            sk = ob.shape_key_add(name=k)
            for i, v in enumerate(ob.data.vertices):
                x, y, z = v.co
                u = x / w
                if k == "open":
                    sk.data[i].co = (x, y, z * 5.0 - h * 0.6 * (1 - u * u))
                elif k == "o":
                    sk.data[i].co = (x * 0.55, y, z * 4.6)
                elif k == "smile":
                    sk.data[i].co = (x, y, z + 0.022 * u * u - 0.006)
                elif k == "frown":
                    sk.data[i].co = (x, y, z - 0.02 * u * u + 0.006)
                elif k == "wide":
                    sk.data[i].co = (x * 1.45, y, z)
            sk.value = 0.0
        return ob

    # ------------------------------------------------------------- Animation
    def _key_face(self, frame):
        for s, e in self.eye.items():
            for ob, path in ((e["brow"], "location"), (e["brow"], "rotation_quaternion"), (e["lidU"], "scale"),
                             (e["lidL"], "scale"), (e["pupil"], "scale")):
                ob.keyframe_insert(path, frame=frame)
        for k in MOUTH_KEYS:
            self.mouth.data.shape_keys.key_blocks[k].keyframe_insert("value", frame=frame)
        self.mouth.keyframe_insert("rotation_quaternion", frame=frame)
        self.sweat.keyframe_insert("scale", frame=frame)

    def _set_face(self, v):
        hs = self.p["head"]
        for s, e in self.eye.items():
            dz, tilt = v.get(f"brow_{s.lower()}", v["brow"])
            sgn = 1 if s == "L" else -1
            e["brow"].location = e["brow_loc"] + e["brow_up"] * dz
            e["brow"].rotation_quaternion = e["brow_q"] @ Quaternion((0, 1, 0), -sgn * (tilt + BROW_BASE))   # > 0 = innen hoch
            e["lidU"].scale = lid_scale(hs, v["lid"][0])
            e["lidL"].scale = lid_scale(hs, v["lid"][1])
            e["pupil"].scale = e["pupil_s"] * v["pupil"]
        for k in MOUTH_KEYS:
            self.mouth.data.shape_keys.key_blocks[k].value = v["mouth"].get(k, 0.0)
        self.mouth.rotation_quaternion = self.mouth_q @ Quaternion((0, 1, 0), v.get("tilt", 0.0))
        s = 0.045 if v.get("sweat") else 0.0001
        self.sweat.scale = (s * 0.8, s * 0.6, s * 1.2)

    def expr(self, frame, name, blend=5):
        """Ausdruck wechseln: hält den alten bis frame-blend, dann weicher Übergang bis frame."""
        name = EXPR_DE_EN.get(name, name)
        v = EXPR[name]
        if self.cur and blend:
            self._set_face(self.cur)
            self._key_face(frame - blend)
        self._set_face(v)
        self._key_face(frame)
        self.cur = v

    def blink(self, frame, dur=4):
        if not self.cur:
            return
        hs = self.p["head"]
        lid0 = self.cur["lid"][0]
        for f, val in ((frame, lid0), (frame + dur // 2, 1.0), (frame + dur, lid0)):
            for e in self.eye.values():
                e["lidU"].scale = lid_scale(hs, val)
                e["lidU"].keyframe_insert("scale", frame=f)

    def look(self, frame, yaw=0.0, pitch=0.0):
        """Augen: yaw > 0 = Blick nach Bildlinks der Figur (ihr links), pitch > 0 = nach oben. Bogenmaß, max ~0.2."""
        rq = Euler((pitch, 0, yaw), "XYZ").to_quaternion()
        for e in self.eye.values():
            e["look"].rotation_quaternion = e["look_q0"] @ rq     # Grunddrehung (Knochen) behalten, Blick dazu
            e["look"].keyframe_insert("rotation_quaternion", frame=frame)

    def pose(self, frame, bones, interp=None):
        """bones = {"head": (rx, ry, rz), ...} in Grad, relativ zur Ruhelage."""
        for b, r in bones.items():
            pb = self.rig.pose.bones[b]
            pb.rotation_euler = Euler(tuple(math.radians(a) for a in r), "XYZ")
            pb.keyframe_insert("rotation_euler", frame=frame)

    def move(self, frame, loc=None, rot_z=None):
        if loc is not None:
            self.rig.location = loc
            self.rig.keyframe_insert("location", frame=frame)
        if rot_z is not None:
            self.rig.rotation_euler = (0, 0, math.radians(rot_z))
            self.rig.keyframe_insert("rotation_euler", frame=frame)
