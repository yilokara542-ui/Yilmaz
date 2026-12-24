"""Hauptfigur der Serie (Referenzbild des Nutzers: assets/referenz/hauptfigur.png).  Extrem einfache 3D-Cartoonfigur:
großer runder heller Kopf, zwei kleine schwarze Ovalaugen, Strichmund, dezente Brauen, dunkelblaue Mütze, blaues Oberteil
mit feinen Streifen, schwarze Hose, schwarze Handschuhe, weiße Schuhe, leichte schwarze Kontur.  Keine Texturen, keine Haare.

Er ist nur der Orientierungspunkt: Monster und Umgebung stehen im Mittelpunkt (Kameraregeln: stil-handcrafted.md).
LOOK, G und KOPF sind fest: in jeder Folge gleich (tests/test_hero_plain.py prüft den Fingerabdruck).

  h = Hero(loc=(0, 0, 0), rot=0)
  h.gehen(f0, f1, (x0, y0), (x1, y1))    Gang, Schrittlänge passt zum Tempo; rennen=True für Flucht
  h.stehen(f0, f1) · h.umdrehen(f, grad) · h.horchen(f, seite) · h.schreck(f)
  h.expr(f, "ängstlich") · h.blink(f) · h.look(f, yaw, pitch)
  h.fertig()
expr/look/blink/pose/move/parts sind gleich benannt wie in character.Character: anim.py und director.py laufen unverändert.
"""
import hashlib
import json
import math

import bpy
from mathutils import Matrix, Vector

from . import core as C
from . import craft as K

LOOK = dict(groesse=1.70, haut="#ded3c8", muetze="#111a42", jacke="#3f5f98", kragen="#34507f", streifen="#8ea6cc", shirt="#c3c8d2", hose="#0d0d10", hand="#09090b", schuhe="#dedad4", strich="#060507")
# Gelenke (m), linke Seite; rechts gespiegelt
G = dict(huefte=(.082, 0, .74), knie=(.112, -.012, .44), knoechel=(.132, .015, .135), zehen=(.140, -.15, .04),
         schulter=(.140, .004, 1.165), ellbogen=(.200, .018, .975), hand=(.246, -.010, .805), finger=(.262, -.03, .70))
KOPF, KR = Vector((0, -.005, 1.452)), Vector((.190, .182, .174))      # Kopfmitte, Halbachsen
JACKE = ((.735, .172, .122), (.750, .178, .128), (.85, .166, .120), (1.0, .150, .112), (1.10, .143, .106), (1.17, .126, .094), (1.215, .086, .076), (1.24, .060, .060))

# Gesicht: Augen (Breite, Höhe), Brauen (Höhe, Neigung; > 0 = innen hoch) links/rechts, Mund (Breite, Öffnung, Bogen; < 0 = Winkel nach unten, schief)
AUSDRUCK = {
    "neutral": dict(auge=(1, 1), braue=((0, .20), (0, .20)), mund=(.036, 0, 0, 0)),
    "erschrocken": dict(auge=(1.06, 1.18), braue=((.013, .34), (.013, .34)), mund=(.026, .021, -.006, 0)),
    "ängstlich": dict(auge=(1, 1.06), braue=((.004, .44), (.004, .44)), mund=(.030, .005, -.013, 0)),
    "überrascht": dict(auge=(1.04, 1.14), braue=((.017, .02), (.017, .02)), mund=(.015, .016, 0, 0)),
    "verunsichert": dict(auge=(1, .90), braue=((.009, .30), (-.003, .16)), mund=(.027, 0, -.004, .007)),
    "entschlossen": dict(auge=(1, .92), braue=((-.004, -.40), (-.004, -.40)), mund=(.031, 0, -.002, 0)),
}
ALIAS = {"verängstigt": "ängstlich", "panisch": "erschrocken", "nervös": "verunsichert", "verwirrt": "verunsichert", "traurig": "ängstlich", "misstrauisch": "entschlossen", "erleichtert": "neutral",
         "afraid": "ängstlich", "surprised": "überrascht", "confused": "verunsichert", "nervous": "verunsichert", "sad": "ängstlich", "panic": "erschrocken", "suspicious": "entschlossen", "relief": "neutral"}


def fingerabdruck():
    return hashlib.sha256(json.dumps([LOOK, G, tuple(round(x, 4) for x in (*KOPF, *KR)), JACKE, AUSDRUCK], sort_keys=True).encode()).hexdigest()[:12]


def _farbe(name, col, rau=.6, spec=.25, streifen=0, kragen=False):
    """glatte Farbe ohne Textur.  streifen = Anzahl feiner Längsstreifen um die Achse, kragen = weißes Shirt im V-Ausschnitt"""
    m = bpy.data.materials.new("held_" + name); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; b = nt.nodes["Principled BSDF"]
    lin = lambda c: (*[C.srgb_to_lin(x) for x in C.hexrgb(c)], 1)  # noqa: E731
    b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value, b.inputs["Base Color"].default_value = rau, spec, lin(col)

    def ma(op, a, c=0.0):
        q = N("ShaderNodeMath"); q.operation = op
        for i, v in enumerate((a, c)):
            if isinstance(v, (int, float)):
                q.inputs[i].default_value = v
            else:
                L(v, q.inputs[i])
        return q.outputs[0]

    def mix(f, a, c):
        q = N("ShaderNodeMix"); q.data_type = "RGBA"; L(f, q.inputs[0])
        for i, v in ((6, a), (7, c)):
            if isinstance(v, tuple):
                q.inputs[i].default_value = v
            else:
                L(v, q.inputs[i])
        return q.outputs[2]
    if streifen:
        at, sp = N("ShaderNodeAttribute"), N("ShaderNodeSeparateXYZ"); at.attribute_name = "achse"; L(at.outputs["Vector"], sp.inputs[0])
        d = ma("ABSOLUTE", ma("SUBTRACT", ma("FRACT", ma("MULTIPLY", ma("ARCTAN2", sp.outputs[0], sp.outputs[1]), streifen / (2 * math.pi))), .5))
        aus = mix(ma("MULTIPLY", ma("LESS_THAN", d, .055), .62), lin(col), lin(LOOK["streifen"]))
        if kragen:
            at, sp = N("ShaderNodeAttribute"), N("ShaderNodeSeparateXYZ"); at.attribute_name = "ruhe"; L(at.outputs["Vector"], sp.inputs[0])
            v = ma("MULTIPLY", ma("GREATER_THAN", sp.outputs[2], ma("ADD", ma("MULTIPLY", ma("ABSOLUTE", sp.outputs[0]), 2.5), 1.055)), ma("LESS_THAN", sp.outputs[1], 0.0))
            aus = mix(v, aus, lin(LOOK["shirt"]))
        L(aus, b.inputs["Base Color"])
    return m


def _kontur():
    """leichte schwarze Umrisslinie: umgestülpte Hülle, nur für die Kamera sichtbar"""
    m = bpy.data.materials.get("held_kontur")
    if m:
        return m
    m = bpy.data.materials.new("held_kontur"); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes.new, nt.links.new
    nt.nodes.remove(nt.nodes["Principled BSDF"]); o = nt.nodes["Material Output"]
    g, lp, mu, t, e, mx = N("ShaderNodeNewGeometry"), N("ShaderNodeLightPath"), N("ShaderNodeMath"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission"), N("ShaderNodeMixShader")
    e.inputs[0].default_value = (.002, .002, .003, 1); mu.operation = "MULTIPLY_ADD"                 # Kamera * (1 - Rückseite)
    s = N("ShaderNodeMath"); s.operation = "SUBTRACT"; s.inputs[0].default_value = 1; L(g.outputs["Backfacing"], s.inputs[1])
    L(s.outputs[0], mu.inputs[0]); L(lp.outputs["Is Camera Ray"], mu.inputs[1]); mu.inputs[2].default_value = 0
    L(mu.outputs[0], mx.inputs[0]); L(t.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs["Surface"])
    return m


def auf_kopf(x, z, out=.0022):
    y = -KR.y * math.sqrt(max(.02, 1 - (x / KR.x) ** 2 - (z / KR.z) ** 2)); n = Vector((x / KR.x ** 2, y / KR.y ** 2, z / KR.z ** 2)).normalized()
    return KOPF + Vector((x, y, z)) + n * out


class Hero:
    mouth = None                                               # Mund steckt im Gesichtsnetz (anim.finish überspringt ihn)

    def __init__(self, loc=(0, 0, 0), rot=0.0, coll=None, name="hero", kontur=.0042):
        self.name, self.coll, self.kontur = name, coll or C.collection("dyn"), kontur
        self.parts, self.gesicht, self.cur = [], {}, None
        self._skelett(); self._koerper(); self._gesicht()
        self.rig.location, self.rig.rotation_euler = loc, (0, 0, math.radians(rot))
        self.rot = rot
        self.stehpose(1); self.expr(1, "neutral", blend=0)

    # ------------------------------------------------------------------ Aufbau
    def _skelett(self):
        arm = bpy.data.armatures.new(self.name + "_rig"); rig = self.rig = bpy.data.objects.new(self.name + "_rig", arm)
        C.link(rig, self.coll); bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT")

        def bone(n, a, b, p=None):
            q = arm.edit_bones.new(n); q.head, q.tail = Vector(a), Vector(b); q.roll = 0
            if p:
                q.parent = arm.edit_bones[p]
        bone("hips", (0, 0, .76), (0, 0, .86)); bone("spine", (0, 0, .86), (0, 0, 1.02), "hips"); bone("chest", (0, 0, 1.02), (0, 0, 1.20), "spine")
        bone("neck", (0, 0, 1.20), (0, 0, 1.285), "chest"); bone("head", (0, 0, 1.285), (0, 0, 1.70), "neck")
        for s, x in (("L", 1), ("R", -1)):
            q = lambda k: (G[k][0] * x, G[k][1], G[k][2])  # noqa: E731
            bone("clav_" + s, (x * .03, 0, 1.18), q("schulter"), "chest"); bone("arm_" + s, q("schulter"), q("ellbogen"), "clav_" + s)
            bone("fore_" + s, q("ellbogen"), q("hand"), "arm_" + s); bone("hand_" + s, q("hand"), q("finger"), "fore_" + s)
            bone("thigh_" + s, q("huefte"), q("knie"), "hips"); bone("shin_" + s, q("knie"), q("knoechel"), "thigh_" + s); bone("foot_" + s, q("knoechel"), q("zehen"), "shin_" + s)
        bpy.ops.object.mode_set(mode="OBJECT")
        self.basis = {}
        for pb in rig.pose.bones:                              # Drehungen immer um die Körperachsen x (vor/zurück), y (seitlich), z (drehen)
            pb.rotation_mode = "QUATERNION"; self.basis[pb.name] = pb.bone.matrix_local.to_3x3()

    def _haut_ueber(self, k, mat, voxel, glatt, gew, dreh=None):
        """grobe Formen -> eine geschlossene weiche Fläche -> Knochengewichte nach Abstand"""
        o = k.build(); me = o.data
        rm = o.modifiers.new("r", "REMESH"); rm.mode, rm.voxel_size, rm.use_smooth_shade = "VOXEL", voxel, True
        sm = o.modifiers.new("s", "SMOOTH"); sm.factor, sm.iterations = .5, glatt
        dg = bpy.context.evaluated_depsgraph_get(); neu = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        o.modifiers.clear(); o.data = neu; bpy.data.meshes.remove(me); neu.materials.clear(); neu.materials.append(mat)
        if dreh:
            for v in neu.vertices:
                v.co = dreh(v.co)
        self._binde(o, gew); return o

    def _binde(self, o, gew):
        me = o.data
        me.attributes.new("ruhe", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", [c for v in me.vertices for c in v.co])
        vg = {b: o.vertex_groups.new(name=b) for b in gew}; B = {b: (self.rig.data.bones[b].head_local, self.rig.data.bones[b].tail_local) for b in gew}
        for v in me.vertices:
            d = {}
            for b, (p, q) in B.items():
                if (b.endswith("_L") and v.co.x < -.012) or (b.endswith("_R") and v.co.x > .012):
                    continue
                t = max(0, min(1, (v.co - p).dot(q - p) / (q - p).length_squared)); d[b] = max(.004, (v.co - p.lerp(q, t)).length - (.055 if b in ("hips", "spine", "chest") else 0))
            w = {b: 1 / x ** 4 for b, x in d.items()}; g = sum(w.values())
            for b, x in w.items():
                if x / g > .02:
                    vg[b].add([v.index], x / g, "REPLACE")
        self._ende(o)

    def _starr(self, o, bone):
        me = o.data; me.attributes.new("ruhe", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", [c for v in me.vertices for c in v.co])
        g = o.vertex_groups.new(name=bone); g.add(list(range(len(me.vertices))), 1, "REPLACE")
        self._ende(o)

    def _ende(self, o):
        o.parent = self.rig; md = o.modifiers.new("rig", "ARMATURE"); md.object = self.rig; md.use_deform_preserve_volume = True
        if self.kontur:
            o.data.materials.append(_kontur()); so = o.modifiers.new("kontur", "SOLIDIFY")
            so.thickness, so.offset, so.use_flip_normals, so.use_rim, so.material_offset = self.kontur, 1, True, False, len(o.data.materials) - 1
        self.parts.append(o)

    def _achse(self, o, fn):
        o.data.attributes.new("achse", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", [c for v in o.data.vertices for c in fn(v.co)])

    def _koerper(self):
        n, cl, d = self.name, self.coll, K.mat("felt", "#444444", 3, 0)
        kit = lambda nm: K.Kit(f"{n}_{nm}", 1, cl)  # noqa: E731
        haut, blau, kragen = _farbe("haut", LOOK["haut"], .62, .2), _farbe("jacke", LOOK["jacke"], .8, .12, 30, True), _farbe("kragen", LOOK["kragen"], .8, .12)
        aermel, hose, hand = _farbe("aermel", LOOK["jacke"], .8, .12, 11), _farbe("hose", LOOK["hose"], .85, .12), _farbe("hand", LOOK["hand"], .7, .2)
        schuh, muetze, knopf = _farbe("schuh", LOOK["schuhe"], .45, .35), _farbe("muetze", LOOK["muetze"], .85, .12), _farbe("knopf", "#1c2f63", .5, .3)
        q = lambda k_, x: Vector((G[k_][0] * x, G[k_][1], G[k_][2]))  # noqa: E731
        lb = lambda k_, pts, r, m=d, fl=1.0, sd=20: k_.limb(pts, r, m, sides=sd, jitter=0, smooth=True, flat=fl)  # noqa: E731

        def vorn(x, z, out=0.0):                               # Punkt auf der Jackenvorderseite
            for (z0, a0, b0), (z1, a1, b1) in zip(JACKE[1:], JACKE[2:]):
                if z <= z1:
                    break
            t = (z - z0) / (z1 - z0); rx, ry = a0 + (a1 - a0) * t, b0 + (b1 - b0) * t
            return Vector((x, -ry * math.sqrt(max(.05, 1 - (x / rx) ** 2)) - out, z))
        # Oberteil: glockig, feine Längsstreifen, V-Ausschnitt mit weißem Shirt, Revers, Knöpfe, liegende Kapuze
        k = kit("jacke")
        k.rings([[(math.cos(a) * rx, math.sin(a) * ry, z) for a in [2 * math.pi * i / 40 for i in range(40)]] for z, rx, ry in JACKE], d, smooth=True)
        o = self._haut_ueber(k, blau, .009, 5, ["hips", "spine", "chest", "clav_L", "clav_R"]); self._achse(o, lambda c: (c.x, c.y * 1.40, 0))
        k = kit("revers")
        for x in (1, -1):
            pt = [vorn(x * a, z, .004) for a, z in ((.070, 1.205), (.058, 1.17), (.040, 1.125), (.020, 1.085), (.003, 1.058))]
            lb(k, pt, [.012, .021, .022, .016, .006], kragen, .42, 12)
        lb(k, [vorn(.002, z, .0005) for z in (1.055, .95, .85, .752)], [.0032] * 4, knopf, 1, 8)
        for z in (1.005, .915, .825):
            k.ball(vorn(.017, z, .002), (.0115, .006, .0115), knopf, seg=16, rg=10, wob=0)
        self._binde(k.build(), ["hips", "spine", "chest", "clav_L", "clav_R"])
        k = kit("kapuze")
        lb(k, [(math.cos(a) * .082, math.sin(a) * .078 + .012, 1.212 + .022 * math.sin(a)) for a in [math.radians(-52 + 284 * i / 18) for i in range(19)]], [.010, .016, .020, .023, .026, .029, .031, .033, .034, .034, .034, .033, .031, .029, .026, .023, .020, .016, .010])
        k.ball((0, .098, 1.150), (.092, .040, .085), d, wob=0)
        self._haut_ueber(k, kragen, .008, 4, ["chest", "neck", "clav_L", "clav_R"])
        for s, x in (("L", 1), ("R", -1)):
            a, e, h = q("schulter", x), q("ellbogen", x), q("hand", x); k = kit("aermel" + s)
            lb(k, [a + Vector((-x * .045, 0, .008)), a + Vector((-x * .010, 0, .002)), a.lerp(e, .35), a.lerp(e, .75), e, e.lerp(h, .4), e.lerp(h, .8), h], [.040, .052, .053, .054, .055, .058, .061, .060])
            o = self._haut_ueber(k, aermel, .008, 4, ["clav_" + s, "arm_" + s, "fore_" + s])

            def um(c, a=a, e=e, h=h):
                p, r_ = (a, e) if c.z > e.z else (e, h); t = (c.z - p.z) / (r_.z - p.z); m = p + (r_ - p) * t; return (c.x - m.x, c.y - m.y, 0)
            self._achse(o, um)
            # Handschuh: runde Fäustlingsform mit drei weichen Fingern und Daumen
            f = q("finger", x); di = (f - h).normalized(); k = kit("hand" + s); k.ball(h + di * .045, (.034, .046, .050), d, wob=0); lb(k, [h - di * .035, h + di * .02], [.038, .038])
            for i in range(3):
                b0 = h + di * .070 + Vector((0, -.027 + i * .027, 0)); lb(k, [b0, b0 + di * .034 + Vector((-x * .004, 0, 0)), b0 + di * .056 + Vector((-x * .018, 0, 0))], [.0175, .0180, .0130])
            lb(k, [h + di * .025 + Vector((-x * .004, -.034, 0)), h + di * .055 + Vector((-x * .014, -.056, 0)), h + di * .082 + Vector((-x * .020, -.058, 0))], [.017, .0165, .012])
            self._haut_ueber(k, hand, .0055, 2, ["hand_" + s])
            gr = bpy.data.objects.new(f"{n}_griff_{s}", None); C.link(gr, cl); gr.location = h + di * .08; C.parent_keep(gr, self.rig, "hand_" + s)      # Greifpunkt für Gegenstände
            # Schuh: große weiße Kappe auf flacher Sohle
            a, z = q("knoechel", x), q("zehen", x); k = kit("schuh" + s); mx, my = (a.x + z.x) / 2, -.052
            k.ball((mx, my + .010, .052), (.080, .128, .070), d, seg=30, rg=20, wob=0); k.ball((mx, my - .035, .050), (.081, .088, .064), d, seg=30, rg=20, wob=0); lb(k, [a + Vector((0, 0, -.02)), a + Vector((0, 0, .03))], [.055, .05])
            fl = lambda c: Vector((c.x, c.y, max(c.z, .012)))  # noqa: E731
            self._haut_ueber(k, schuh, .007, 3, ["foot_" + s], fl)
            k = kit("sohle" + s); k.rings([[(mx + math.cos(t) * .084, my - .004 + math.sin(t) * .134, h_) for t in [2 * math.pi * i / 36 for i in range(36)]] for h_ in (.001, .024)], schuh, smooth=False); self._starr(k.build(), "foot_" + s)
        # Hose: schmal, unten leicht weit
        k = kit("hose"); k.rings([[(math.cos(a) * rx, math.sin(a) * ry, z) for a in [2 * math.pi * i / 28 for i in range(28)]] for z, rx, ry in ((.70, .120, .088), (.76, .142, .102), (.84, .130, .095))], d, smooth=True)
        for x in (1, -1):
            h, kn, a = q("huefte", x), q("knie", x), q("knoechel", x)
            lb(k, [h + Vector((0, 0, .02)), h.lerp(kn, .3), h.lerp(kn, .75), kn, kn.lerp(a, .5), a + Vector((0, 0, .03)), a + Vector((0, 0, -.025))], [.074, .073, .067, .066, .068, .076, .080])
        falt = lambda c: c + Vector((c.x - math.copysign(.13, c.x), c.y, 0)).normalized() * (.005 * math.sin(c.z * 85 + c.x * 14) * max(0, 1 - abs(c.z - .19) / .08))  # noqa: E731
        self._haut_ueber(k, hose, .010, 4, ["hips"] + [b + s for b in ("thigh_", "shin_") for s in "LR"], falt)
        # Kopf, Hals, Mütze
        k = kit("kopf"); k.ball(KOPF, KR, haut, seg=56, rg=36, wob=0); self._starr(k.build(), "head")
        k = kit("hals"); lb(k, [(0, 0, 1.18), (0, 0, 1.24), (0, 0, 1.31)], [.052, .050, .052]); self._haut_ueber(k, haut, .008, 2, ["chest", "neck", "head"])
        k = kit("muetze"); ex = lambda v, p: math.copysign(abs(v) ** p, v)  # noqa: E731
        rg = []
        for i in range(25):                                    # weiche, oben abgeflachte Form; hinten etwas tiefer
            a = math.radians(-68 + 156 * i / 24); r_ = .211 * max(.02, math.cos(a)) ** .40; h_ = .143 + .080 * ex(math.sin(a), .78)
            rg.append([(KOPF.x + ex(math.cos(t), .93) * r_, KOPF.y + .006 + ex(math.sin(t), .93) * r_ * .98, KOPF.z + h_ - .12 * math.sin(t) * r_) for t in [2 * math.pi * (j + .5) / 64 for j in range(64)]])
        k.rings(rg, muetze, smooth=True, cap=True); self._starr(k.build(), "head")

    # ------------------------------------------------------------------ Gesicht: drei einfache schwarze Formen auf dem Kopf
    @staticmethod
    def _punkte(teil, v, n, m, zu=1.0, dx=0.0, dz=0.0):
        """Raster n × m einer Form im Ausdruck v (gleiche Punktzahl in jedem Ausdruck -> weicher Übergang)"""
        out = []
        for i in range(n):
            t = -1 + 2 * i / (n - 1)
            for j in range(m):
                u = -1 + 2 * j / (m - 1)
                if teil[0] == "a":
                    s = 1 if teil[-1] == "L" else -1; w, h = v["auge"]; a = math.pi * (1 - (t + 1) / 2)
                    x, z = s * .068 + dx + .0185 * w * math.cos(a), .000 + dz + .0325 * h * zu * math.sin(a) * u
                elif teil[0] == "b":
                    s = 1 if teil[-1] == "L" else -1; hb, ne = v["braue"][0 if s > 0 else 1]; q = t * .026
                    x = s * .072 + s * q * math.cos(ne); z = .0480 + hb - q * math.sin(ne) + .0035 * (1 - t * t) + u * .0046 * math.sqrt(max(.05, 1 - t ** 4))
                else:
                    w, o, c, sch = v["mund"]; x = w * t; z = -.082 + c * t * t + sch * t + u * (.0030 * math.sqrt(max(.05, 1 - t ** 6)) + o * math.sqrt(max(0, 1 - t * t)))
                out.append(auf_kopf(x, z, .0045 if teil[0] == "b" else .0022))
        return out

    def _gesicht(self):
        schwarz = _farbe("strich", LOOK["strich"], .45, .2)
        for teil, n, m in (("augeL", 17, 7), ("augeR", 17, 7), ("braueL", 11, 3), ("braueR", 11, 3), ("mund", 21, 7)):
            P = lambda name, **k: self._punkte(teil, AUSDRUCK[name], n, m, **k)  # noqa: E731, B023
            me = bpy.data.meshes.new(f"{self.name}_{teil}"); f = [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)]
            me.from_pydata(P("neutral"), [], f); me.materials.append(schwarz); me.polygons.foreach_set("use_smooth", [True] * len(f))
            o = bpy.data.objects.new(f"{self.name}_{teil}", me); C.link(o, self.coll); o.shape_key_add(name="Basis")
            keys = {k: P(k) for k in AUSDRUCK if k != "neutral"}
            if teil[0] == "a":
                keys.update(zu=P("neutral", zu=.10), blick_x=P("neutral", dx=.022), blick_z=P("neutral", dz=.016))
            for k, pts in keys.items():
                sk = o.shape_key_add(name=k); sk.slider_min = -1; sk.data.foreach_set("co", [c for p in pts for c in p])
            g = o.vertex_groups.new(name="head"); g.add(list(range(len(me.vertices))), 1, "REPLACE")
            o.parent = self.rig; o.modifiers.new("rig", "ARMATURE").object = self.rig; self.parts.append(o); self.gesicht[teil] = o

    def _gkey(self, f, werte, nur=None):
        for t, o in self.gesicht.items():
            for k, v in werte.items():
                kb = o.data.shape_keys.key_blocks.get(k)
                if kb and (nur is None or t.startswith(nur)):
                    kb.value = v; kb.keyframe_insert("value", frame=f)

    def expr(self, frame, name, blend=5):
        """Ausdruck wechseln: hält den alten bis frame - blend, dann weich"""
        name = ALIAS.get(name, name); w = lambda a: {k: float(k == a) for k in AUSDRUCK if k != "neutral"}  # noqa: E731
        if name not in AUSDRUCK:
            raise ValueError(f"unbekannter Ausdruck: {name}")
        if self.cur and blend:
            self._gkey(frame - blend, w(self.cur))
        self._gkey(frame, w(name)); self.cur = name

    def blink(self, frame, dur=5):
        for f, v in ((frame, 0.0), (frame + dur // 2, 1.0), (frame + dur, 0.0)):
            self._gkey(f, {"zu": v})

    def look(self, frame, yaw=0.0, pitch=0.0):
        """Augen wandern auf dem Gesicht (Bogenmaß, yaw > 0 = zu seiner linken Seite)"""
        self._gkey(frame, {"blick_x": max(-1, min(1, yaw / .3)), "blick_z": max(-1, min(1, pitch / .3))})

    # ------------------------------------------------------------------ gemeinsame Schnittstelle mit character.Character
    def pose(self, frame, bones, interp=None):
        """Winkel in den Knochenachsen wie bei character.Character (anim.py, director.py, Szenen)"""
        self.haltung(frame, {b: (x, -z, y) if b in ("hips", "spine", "chest", "neck", "head") else (x, z, -y) for b, (x, y, z) in bones.items()})

    def move(self, frame, loc=None, rot_z=None):
        self.ort(frame, loc, rot_z)

    # ------------------------------------------------------------------ Bewegung
    def haltung(self, f, w):
        """w: {Knochen: (x, y, z) Grad um die Körperachsen}.  x > 0 = nach vorn beugen / Bein nach hinten"""
        for b, (x, y, z) in w.items():
            pb, B = self.rig.pose.bones[b], self.basis[b]
            R_ = Matrix.Rotation(math.radians(z), 3, "Z") @ Matrix.Rotation(math.radians(y), 3, "Y") @ Matrix.Rotation(math.radians(x), 3, "X")
            q = (B.inverted() @ R_ @ B).to_quaternion()
            if pb.rotation_quaternion.dot(q) < 0:
                q.negate()
            pb.rotation_quaternion = q; pb.keyframe_insert("rotation_quaternion", frame=f)

    def ort(self, f, loc=None, rot=None):
        if loc is not None:
            self.rig.location = loc; self.rig.keyframe_insert("location", frame=f)
        if rot is not None:
            self.rot = rot; self.rig.rotation_euler = (0, 0, math.radians(rot)); self.rig.keyframe_insert("rotation_euler", frame=f)

    RUHE = {"hips": (0, 0, 0), "spine": (2, 0, 0), "chest": (3, 0, 0), "neck": (2, 0, 0), "head": (-4, 0, 0), "clav_L": (0, 0, 0), "clav_R": (0, 0, 0), "arm_L": (3, 1, 0), "arm_R": (1, -1, 0),
            "fore_L": (-14, 0, 0), "fore_R": (-11, 0, 0), "hand_L": (-4, 0, 0), "hand_R": (-4, 0, 0), "thigh_L": (-2, -1.5, 0), "thigh_R": (2, 1.5, 0), "shin_L": (3, 0, 0), "shin_R": (2, 0, 0), "foot_L": (0, 0, 0), "foot_R": (0, 0, 0)}

    def stehpose(self, f, **ab):
        self.haltung(f, {**self.RUHE, **ab})

    def stehen(self, f0, f1, unruhe=1.0):
        f, i = f0, 0
        while f <= f1:
            a, s = i % 2, 1 if (i // 2) % 2 else -1
            self.haltung(f, {"chest": (3 - 1.8 * a * unruhe, 0, .8 * s * unruhe), "spine": (2, .5 * s * unruhe, 0), "clav_L": (0, 1.2 * a * unruhe, 0), "clav_R": (0, -1.2 * a * unruhe, 0), "arm_L": (3 + a, 1, 0), "arm_R": (1 + a, -1, 0),
                          "hips": (0, .8 * s * unruhe, 0), "thigh_L": (-2, -1.5 - .8 * s * unruhe, 0), "thigh_R": (2, 1.5 - .8 * s * unruhe, 0)})
            f += round(27 / max(.7, unruhe)); i += 1

    # Gang: Hüfte, Knie, Fuß über einen Doppelschritt (nach Ganganalyse, vereinfacht)
    PH = (0, .12, .30, .42, .50, .62, .75, .88)
    GEHEN = dict(thigh=(-24, -20, -2, 8, 11, 1, -20, -27), shin=(5, 15, 6, 8, 26, 58, 52, 16), foot=(-4, 7, -5, -9, 6, 18, 2, -4))
    RENNEN = dict(thigh=(-32, -20, 6, 24, 20, -12, -46, -48), shin=(18, 34, 20, 26, 62, 104, 92, 44), foot=(-2, -6, -8, 14, 22, 12, 0, -4))

    def gehen(self, f0, f1, p0, p1, rennen=False, z=None, angst=0.0, drehen=True):
        p0, p1 = Vector((*p0[:2], 0)), Vector((*p1[:2], 0)); weg = (p1 - p0).length; T = self.RENNEN if rennen else self.GEHEN
        schritt = (1.66 if rennen else 1.0) * (1 - .25 * angst)                    # Weg je Doppelschritt
        cyc = max(1, round(weg / schritt * 2) / 2); rz = math.degrees(math.atan2(p1.x - p0.x, -(p1.y - p0.y))); z = z or (lambda x, y: 0.0)
        if drehen:
            self.ort(f0, rot=rz); self.ort(f1, rot=rz)
        q = lambda k, ph: next((T[k][i] + (T[k][(i + 1) % 8] - T[k][i]) * (ph - self.PH[i]) / (((self.PH + (1.0,))[i + 1]) - self.PH[i]) for i in range(7, -1, -1) if ph >= self.PH[i]))  # noqa: E731
        n = round(cyc * 8); lean = 13 if rennen else 3 + 4 * angst
        for i in range(n + 1):
            t = i / n; f = f0 + (f1 - f0) * t; ph = (cyc * t) % 1; g = math.cos(2 * math.pi * ph)
            p = p0.lerp(p1, t); hub = (.030 if rennen else .013) * -math.cos(4 * math.pi * (ph - (.02 if not rennen else .12)))
            self.ort(f, (p.x, p.y, z(p.x, p.y) + hub - (.034 if rennen else .010)))
            w = {}
            for s, o in (("L", 0), ("R", .5)):
                a = (ph + o) % 1; x = 1 if s == "L" else -1
                for b in ("thigh", "shin", "foot"):
                    w[f"{b}_{s}"] = (q(b, a), -1.5 * x if b == "thigh" else 0, 0)
                c = math.cos(2 * math.pi * a)
                w["arm_" + s] = ((30 if rennen else 15) * c * (1 - .5 * angst) + (4 if not rennen else 8), x * 1, 0); w["fore_" + s] = (-(78 if rennen else 20) - (12 if rennen else 7) * -c - 14 * angst, 0, 0)
                w["clav_" + s] = (0, -x * 5 * angst, 0); w["hand_" + s] = (-5, 0, 0)
            w.update(hips=(2, 1.8 * math.sin(2 * math.pi * ph), -5 * g), spine=(lean * .6, 0, 4 * g), chest=(lean * .5, 0, 5 * g), neck=(2, 0, -2 * g), head=(-lean * .8, 0, -2 * g))
            if hasattr(self, "_kopf"):
                w.pop("neck"); w.pop("head")
            self.haltung(f, w)

    def umdrehen(self, f, grad, dauer=26):
        """über die Schulter: erst Kopf, dann Oberkörper, dann Füße mit einem Nachstellschritt"""
        r0 = self.rot; s = 1 if grad > 0 else -1; k = min(62, abs(grad)) * s
        self.ort(f, rot=r0); self.haltung(f, {"head": (-4, 0, 0), "neck": (2, 0, 0), "chest": (3, 0, 0), "spine": (2, 0, 0)})
        self.haltung(f + round(dauer * .35), {"head": (-3, 0, k * .62), "neck": (2, 0, k * .38), "chest": (3, 0, k * .35), "spine": (2, 0, k * .12)})
        self.ort(f + round(dauer * .30), rot=r0)
        v, h = ("L", "R") if s > 0 else ("R", "L")
        m = f + round(dauer * .6)
        self.haltung(f + round(dauer * .3), {"thigh_" + v: (-2, 0, 0), "shin_" + v: (3, 0, 0), "thigh_" + h: (2, 0, 0), "shin_" + h: (2, 0, 0)})
        self.haltung(m, {"thigh_" + v: (-13, 0, 14 * s), "shin_" + v: (24, 0, 0), "thigh_" + h: (6, 0, -10 * s), "shin_" + h: (10, 0, 0)})
        e = f + dauer; self.ort(e, rot=r0 + grad); self.stehpose(e + 4); self.rot = r0 + grad

    def horchen(self, f, seite=1, grad=48):
        """erstarrt; Augen und Kopf wandern langsam zum Geräusch, Schultern leicht hoch"""
        self.haltung(f, {"head": (-4, 0, 0), "neck": (2, 0, 0), "chest": (3, 0, 0), "clav_L": (0, 0, 0), "clav_R": (0, 0, 0)})
        self.haltung(f + 5, {"head": (-7, 0, 3 * seite), "neck": (0, 0, 0), "chest": (1, 0, 0), "clav_L": (0, -4, 0), "clav_R": (0, 4, 0)})
        self.haltung(f + 24, {"head": (-5, 0, grad * .62 * seite), "neck": (1, 0, grad * .38 * seite), "chest": (2, 0, 9 * seite), "clav_L": (0, -5, 0), "clav_R": (0, 5, 0)})

    def schreck(self, f):
        """dezent: Zucken, Oberkörper zurück, Hände halb hoch, ein halber Schritt zurück, danach flacher Atem"""
        l = self.rig.location.copy(); b = Matrix.Rotation(math.radians(self.rot), 3, "Z") @ Vector((0, .15, 0)); s = lambda y: {"clav_L": (0, -y, 0), "clav_R": (0, y, 0)}  # noqa: E731
        self.ort(f, tuple(l)); self.stehpose(f)
        self.haltung(f + 4, {"spine": (-5, 0, 0), "chest": (-4, 0, 0), "head": (6, 0, 0), "arm_L": (-13, 10, 0), "arm_R": (-17, -10, 0), "fore_L": (-52, 0, 0), "fore_R": (-60, 0, 0), "thigh_L": (-9, -1, 0), "shin_L": (18, 0, 0), "thigh_R": (-3, 1, 0), "shin_R": (14, 0, 0), **s(9)})
        self.ort(f + 4, tuple(l + b * .2 - Vector((0, 0, .02))))
        self.haltung(f + 12, {"thigh_R": (17, 1, 0), "shin_R": (12, 0, 0), "foot_R": (-9, 0, 0), "thigh_L": (-14, -1, 0), "shin_L": (10, 0, 0), "foot_L": (4, 0, 0)}); self.ort(f + 12, tuple(l + b - Vector((0, 0, .03))))
        for i in range(4):
            self.haltung(f + 14 + i * 11, {"spine": (-2, 0, 0), "chest": (-1 + 2.4 * (i % 2), 0, 0), "head": (1, 0, 0), "arm_L": (-7, 8, 0), "arm_R": (-10, -8, 0), "fore_L": (-38, 0, 0), "fore_R": (-44, 0, 0), **s(6 + 1.5 * (i % 2))})

    def fertig(self):
        for fc in self.rig.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"; kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED" if fc.data_path != "location" or fc.array_index == 2 else "AUTO"
