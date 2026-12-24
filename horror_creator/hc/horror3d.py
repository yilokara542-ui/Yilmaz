"""Stil-System ab 25.12.2026 „3D-HORROR“ (Referenzvideo des Nutzers für Technik, eigene düstere Welt).  Gilt ab dem Ende des Roulettes.

Regeln (Werte hier, Begründung in .claude/skills/horror-roulette-video/stil-3d-horror.md):
  Figuren  weich modelliert, KEINE Umrisslinie, plastische Brauen, deutliche Mimik · Held schlicht und dunkel gekleidet
  Monster  eigene Oberfläche mit Glanzkante, bewegter Kiefer, Augen, die enger werden, ruckhafte und schleichende Phasen
  Licht    ein hartes kaltes Mondlicht mit echten Schatten, wenig Aufhellung, warme Fenster, ein roter Akzent, Lichtkegel im Nebel
  Kamera   fährt wirklich im Raum (Parallaxe), Schnitt alle 1,5–2,5 s, Gesicht / halbnah / Totale / Monster groß im Wechsel
"""
import math
import random

import bpy
from mathutils import Euler, Matrix, Vector, noise

from . import core as C, craft as K, f1_props as P, hero_plain as H, render as R

from .stil3d_look import LOOK  # noqa: E402,F401

# ------------------------------------------------------------------ Held: gleiche Figur, dunkle schlichte Kleidung, mehr Mimik
KLEID = dict(H.LOOK, haut="#d8cec4", muetze="#14161d", jacke="#262a33", kragen="#1b1e25", streifen="#262a33", shirt="#4a4d55", hose="#121216", hand="#0c0c0e", schuhe="#34353b", strich="#040405")
MIMIK = {
    "neutral": dict(auge=(1, 1), braue=((.002, .10), (.002, .10)), mund=(.034, 0, -.002, 0)),
    "lauscht": dict(auge=(1.02, 1.10), braue=((.014, .22), (.002, .30)), mund=(.022, 0, -.003, .004)),
    "verunsichert": dict(auge=(1, .86), braue=((.012, .42), (.002, .34)), mund=(.030, .001, -.009, .008)),
    "ängstlich": dict(auge=(1.08, 1.22), braue=((.010, .62), (.010, .62)), mund=(.034, .008, -.016, 0)),
    "erschrocken": dict(auge=(1.18, 1.38), braue=((.018, .52), (.018, .52)), mund=(.026, .034, -.006, 0)),
    "überrascht": dict(auge=(1.12, 1.34), braue=((.018, .08), (.018, .08)), mund=(.016, .020, 0, 0)),
    "entschlossen": dict(auge=(1, .84), braue=((-.004, -.46), (-.004, -.46)), mund=(.031, 0, -.004, 0)),
}


class Held(H.Hero):
    """Hero mit dunkler Kleidung, ohne Umrisslinie, mit plastischen Brauen"""

    def __init__(self, loc=(0, 0, 0), rot=0.0, coll=None, name="hero"):
        alt = H.LOOK, H.AUSDRUCK
        H.LOOK, H.AUSDRUCK = KLEID, MIMIK
        try:
            super().__init__(loc, rot, coll, name, kontur=0)
        finally:
            H.LOOK, H.AUSDRUCK = alt
        for t in ("braueL", "braueR"):
            o = self.gesicht[t]; s = o.modifiers.new("dick", "SOLIDIFY"); s.thickness, s.offset = .0075, 0
            m = o.data.materials[0].copy(); m.name = "held_braue"; o.data.materials[0] = m; b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = .75, .2
        for o in self.parts:
            for m in o.data.materials:
                b = m and m.node_tree.nodes.get("Principled BSDF")
                if not b:
                    continue
                if m.name.startswith("held_haut"):
                    b.inputs["Roughness"].default_value, b.inputs["Subsurface Weight"].default_value = .48, .12
                    b.inputs["Subsurface Radius"].default_value = (.05, .03, .02); b.inputs["Specular IOR Level"].default_value = .35
                elif m.name.startswith("held_knopf"):
                    b.inputs["Base Color"].default_value = (.012, .012, .015, 1)
                elif m.name.startswith("held_strich"):
                    b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = .18, .7
                elif m.name.startswith(("held_jacke", "held_aermel", "held_kragen", "held_hose", "held_muetze")):
                    b.inputs["Sheen Weight"].default_value, b.inputs["Sheen Roughness"].default_value = .35, .5

    def expr(self, frame, name, blend=5):
        alt = H.AUSDRUCK; H.AUSDRUCK = MIMIK
        try:
            super().expr(frame, name, blend)
        finally:
            H.AUSDRUCK = alt


# ------------------------------------------------------------------ THE WIDOW: gleiches Design, lebendiges Gesicht, Oberfläche mit Glanzkante
def _schale(k, c, rad, m, linie, oben, spalte=72, reihen=40):
    """halbe Maske, deren Rand genau der Mundlinie folgt (oben = Gesicht, unten = Kiefer); feine Bruchkante"""
    off, vs = Vector((3.1, 7.7, 1.3)), []; a0, a1 = math.radians(172), math.radians(368)

    def pt(t, a):
        d = Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))); q = 1 + .030 * noise.noise(d * 2.2 + off) + .012 * noise.noise(d * 7 + off)
        return Vector((d.x * rad.x, d.y * rad.y, d.z * rad.z)) * q
    for i in range(spalte + 1):
        a = a0 + (a1 - a0) * i / spalte; lo, hi = 0.0, math.pi
        for _ in range(22):                                    # Winkel, bei dem die Mundlinie liegt
            mi = (lo + hi) / 2; lo, hi = (mi, hi) if pt(mi, a).z > linie(pt(mi, a)) else (lo, mi)
        t1 = lo + .022 * noise.noise(Vector((i * .55, 2, 9))) + .012 * noise.noise(Vector((i * 1.7, 5, 1)))
        for j in range(reihen + 1):
            u = j / reihen; vs.append(pt((t1 * u if oben else t1 + .012 + (math.pi - t1 - .012) * u), a))
    n = reihen + 1; k.piece(vs, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(spalte) for j in range(reihen)], m, Matrix.Translation(c), True)


class Widow3D(P.Weberin):
    """bisherige Widow + Kiefer mit Nadelzähnen, eigene Augen, wehender Schleier.
    kiefer(f, grad) · augen(f, weite) · kopf(f, yaw, pitch, roll) · huschen/lauern über key()"""

    def _parts(self):
        super()._parts()
        n, cl, fc = self.name, self.coll, self.face_c
        for o in [o for o in self.parts if o.name.startswith(n + "_mask")]:
            self.parts.remove(o); bpy.data.objects.remove(o)
        bone, dark = K.mat("carved", "#c9bda8", 2.6, 1.0, var=.05, contrast=1.45, rough=.5, spec=.4), K.mat("felt", "#050304", 4, .2, var=0, contrast=.3, rough=1, spec=0)
        gum, tooth = K.mat("felt", "#2a0a0c", 3, .5, var=.1, rough=.35, spec=.5), K.mat("carved", "#b9aa86", 5, .4, var=.1, rough=.35, spec=.5)
        mr = Vector((.172, .118, .245)); ZM = -.088                                       # ZM: Mundlinie

        def fp(x, z, out=0.):
            return fc + Vector((x, -mr.y * math.sqrt(max(.03, 1 - (x / mr.x) ** 2 - (z / mr.z) ** 2)) - out, z))
        kit = lambda nm, sd: K.Kit(f"{n}_{nm}", sd, cl)  # noqa: E731
        # Oberteil der Maske: eingefallene Wangen, tiefe Höhlen, Risse
        k = kit("mask", 4); lin = lambda v: ZM + .020 - .55 * abs(v.x)  # noqa: E731
        _schale(k, fc, mr, bone, lin, True)
        k.ball(fc + Vector((0, .014, .015)), (.138, .088, .150), dark, wob=0)
        for x in (1, -1):
            k.ball(fp(x * .070, .038, -.014), (.050, .030, .062), dark, seg=18, rg=12, wob=.10)
            k.limb([fp(x * .018, .088, .004), fp(x * .060, .118, .012), fp(x * .108, .098, .010), fp(x * .140, .050, .002)], [.008, .015, .014, .005], bone, sides=8, jitter=.06, smooth=True)   # Brauenwulst
            k.limb([fp(x * .125, .010, .000), fp(x * .110, -.030, .008), fp(x * .078, -.052, .006)], [.006, .013, .005], bone, sides=8, jitter=.05, smooth=True)                                        # Wangenknochen
            for z0, z1, w in ((-.026, -.085, .0060), (-.020, -.060, .0035)):
                xx = .066 if w > .005 else .088
                k.limb([fp(x * xx, z0, .001), fp(x * (xx + .010), (z0 + z1) / 2, .001), fp(x * (xx + .002), z1, .001)], [w * .7, w, .0012], dark, sides=5, jitter=.2)
        k.limb([fp(0, .070, .002), fp(0, .010, .014), fp(0, -.026, .022)], [.008, .012, .015], bone, sides=8, jitter=.04, smooth=True)
        for x in (1, -1):
            k.ball(fp(x * .010, -.036, .016), (.005, .006, .007), dark, seg=8, rg=6, wob=0)
        for pts in ([(.03, .235), (.050, .17), (.026, .13), (.058, .09)], [(-.13, .03), (-.112, -.02), (-.13, -.07)], [(-.05, .22), (-.078, .18), (-.060, .14), (-.090, .11)], [(.10, .16), (.125, .12), (.112, .085)]):
            k.limb([fp(x, z, .0006) for x, z in pts], [.0022, .0042, .0032, .001][:len(pts)], dark, sides=4, jitter=.2)
        for i in range(11):                                                                    # Nadelzähne oben
            x = -.075 + .015 * i; L = .034 + .016 * (i % 2) + .010 * k.r.random(); z = ZM + .018 - .55 * abs(x)
            k.limb([fp(x, z + .006, -.012), fp(x * 1.02, z - L * .5, -.010), fp(x * .98, z - L, -.016)], [.0052, .0036, .0006], tooth, sides=6, jitter=.05, smooth=True)
        self.add(k.build(), "head")
        # Kiefer am eigenen Gelenk
        self.gelenk = self._leer("kiefer", fc + Vector((0, .035, ZM + .02)))
        k = kit("jaw", 5)
        _schale(k, fc, mr * .985, bone, lin, False)
        k.ball(fc + Vector((0, .012, -.045)), (.122, .078, .125), gum, wob=.05, cut=lambda v: v.z < -.05)
        for i in range(10):
            x = -.0675 + .015 * i; L = .026 + .014 * (i % 2) + .008 * k.r.random(); z = ZM + .006 - .55 * abs(x)
            k.limb([fp(x, z - .010, -.016), fp(x, z + L * .5, -.016), fp(x, z + L, -.022)], [.0050, .0034, .0006], tooth, sides=6, jitter=.05, smooth=True)
        o = k.build(); self._an(o, self.gelenk); self.parts.append(o)
        # Augen: je ein Lichtpunkt, der sich verengen kann
        self.auge = []; eye = K.glow("wd_eye3", "#ffcf7a", 9.0)
        for x in (1, -1):
            e = self._leer("auge" + "LR"[x < 0], fp(x * .070, .034, .015)); k = kit("eye" + "LR"[x < 0], 7); k.ball(e.matrix_world.translation, (.0165, .010, .0175), eye, seg=16, rg=10, wob=0)
            o = k.build(); self._an(o, e); self.parts.append(o); self.auge.append(e)
        # Schleier weht um den Scheitel
        self.wehen = self._leer("schleier", fc + Vector((0, .05, .20))); v = self.veil; self._an(v, self.wehen)
        for m in {m for o in self.parts for m in o.data.materials if m}:                      # Stoffe und Holz bekommen eine Glanzkante, damit das Mondlicht die Form zeichnet
            b = m.node_tree.nodes.get("Principled BSDF")
            if b and ("weave" in m.name or "bark" in m.name):
                b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = (.50, .55) if "bark" in m.name else (.62, .45)
                b.inputs["Coat Weight"].default_value, b.inputs["Coat Roughness"].default_value = .30, .28

    def _leer(self, nm, ort):
        e = bpy.data.objects.new(f"{self.name}_{nm}", None); C.link(e, self.coll); e.matrix_world = Matrix.Translation(ort); bpy.context.view_layer.update()
        C.parent_keep(e, self.rig, "head"); bpy.context.view_layer.update(); return e

    @staticmethod
    def _an(o, e):
        bpy.context.view_layer.update(); w = o.matrix_world.copy(); o.parent = e; o.parent_type = "OBJECT"; o.matrix_parent_inverse = e.matrix_world.inverted(); o.matrix_world = w

    def kiefer(self, f, grad):
        e = self.gelenk; e.delta_rotation_euler = (math.radians(grad), 0, 0); e.keyframe_insert("delta_rotation_euler", frame=f)

    def augen(self, f, weite=1.0):
        for e in self.auge:
            e.delta_scale = (1.0 + .15 * (1 - weite), 1, max(.06, weite)); e.keyframe_insert("delta_scale", frame=f)

    def kopf(self, f, yaw=0, pitch=0, roll=0):
        """yaw = nach links/rechts sehen, roll = Kopf zur Schulter kippen (Knochenachsen des Kopfes: y zeigt nach oben)"""
        self.mask(f, roll, pitch, yaw)

    def wind(self, f0, f1, k=1.0):
        for f in range(f0, f1 + 1, 7):
            self.wehen.delta_rotation_euler = tuple(math.radians(6 * k * noise.noise(Vector((f * .045, i * 7.3, 2)))) for i in range(3)); self.wehen.keyframe_insert("delta_rotation_euler", frame=f)


# ------------------------------------------------------------------ Welt: nass, verwebt, verlassen
def naesse():
    """Weg glänzt nass, Holz verwittert, Fäden fangen Licht"""
    for m in bpy.data.materials:
        b = m.node_tree and m.node_tree.nodes.get("Principled BSDF")
        if not b:
            continue
        if "ground_path" in m.name:
            b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = .30, .75
        elif "craft_ground" in m.name or "stone" in m.name:
            b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = .52, .45
        elif "craft_wood" in m.name or "shingle" in m.name:
            b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = .58, .40


def netz(coll, mitte, normal, r=1.1, seed=1, speichen=13, name="netz", loch=.0):
    """Radnetz: gespannte Speichen, durchhängende Spirale, zerrissene Stellen"""
    k = K.Kit(f"{name}{seed}", seed, coll); m = K.mat("felt", "#b9c4d2", 4, .1, var=.1, rough=.4, spec=.6, emit=.06); q = k.r; c = Vector(mitte)
    M = K._basis((0, 0, 0), normal)[0].to_3x3(); a_ = [2 * math.pi * (i + q.uniform(-.25, .25)) / speichen for i in range(speichen)]; R_ = [r * q.uniform(.75, 1.25) for _ in a_]
    at = lambda a, d, dz=0: c + M @ Vector((math.cos(a) * d, math.sin(a) * d, 0)) - Vector((0, 0, dz))  # noqa: E731
    for a, d in zip(a_, R_):
        k.stick(at(a, .02), at(a, d), .0042, m, 4)
    for j in range(1, 13):
        t = (j / 12) ** 1.15
        for i in range(speichen):
            if q.random() < .10 + loch:
                continue
            i2 = (i + 1) % speichen; p0, p1 = at(a_[i], R_[i] * t * .93), at(a_[i2], R_[i2] * t * .93); mid = (p0 + p1) / 2 + (c - (p0 + p1) / 2) * .08 - Vector((0, 0, .02 * r * t))
            k.limb([p0, mid, p1], [.0024, .0021, .0024], m, sides=4, jitter=0)
    return k.build()


def kokon(coll, oben, laenge=1.5, seil=.8, seed=1, dick=.24):
    """eingesponnene Gestalt, kopfüber: Schultern und Kopf nur zu ahnen"""
    k = K.Kit(f"kokon{seed}", seed, coll); m, f = K.mat("weave", "#8d97a3", 1.6, 1.0, var=.12, contrast=1.3, rough=.6, spec=.4), K.mat("felt", "#aab4c1", 4, .2, var=.15, rough=.45, spec=.5)
    p = Vector(oben); q = k.r; k.stick(p, p - Vector((0, 0, seil)), .012, f); p = p - Vector((0, 0, seil)); L = laenge
    prof = ((0, .05), (.06, .085), (.20, .10), (.38, .15), (.50, .165), (.62, .19), (.74, .235), (.79, .20), (.825, .085), (.86, .10), (.92, .135), (.975, .11), (1.0, .03))
    k.limb([p - Vector((q.uniform(-.02, .02), q.uniform(-.02, .02), L * t)) for t, _ in prof], [r * dick / .24 for _, r in prof], m, sides=16, jitter=.07, smooth=True, flat=.8)
    for i in range(26):                                                                       # Wicklungen
        t = q.uniform(.05, .97); r = next(a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]) for a, b in zip(prof, prof[1:]) if t <= b[0]) * dick / .24 * 1.04; s = q.uniform(-.09, .09)
        k.limb([p + Vector((math.cos(a) * r, math.sin(a) * r * .8, -L * t + s * math.cos(a + i))) for a in [j * .55 for j in range(12)]], [.0065] * 12, f, sides=4, jitter=.1)
    b = K.mat("carved", "#a99f92", 3, .4, var=.05, rough=.5, spec=.3); sx = 1 if seed % 2 else -1; o = p + Vector((sx * .20 * dick / .24, -.05, -L * .73))                           # ein Arm hängt heraus
    k.limb([o, o + Vector((sx * .07, -.03, -.24)), o + Vector((sx * .05, -.06, -.47))], [.042, .036, .028], m, sides=8, jitter=.05, smooth=True); hd = o + Vector((sx * .05, -.06, -.50)); k.ball(hd, (.032, .022, .045), b)
    for i in range(4):
        k.limb([hd + Vector((-.02 + .0135 * i, 0, -.03)), hd + Vector((-.024 + .016 * i, -.012, -.085)), hd + Vector((-.02 + .0135 * i, -.03, -.12))], [.0085, .0075, .004], b, sides=6, jitter=.05, smooth=True)
    for _ in range(9):
        t = q.uniform(.1, .9); a = q.uniform(0, 6.28); o = p + Vector((math.cos(a) * .2, math.sin(a) * .16, -L * t)); k.limb([o, o + Vector((q.uniform(-.1, .1), q.uniform(-.1, .1), -q.uniform(.1, .35)))], [.004, .001], f, sides=4)
    return k.build()


def nacht(cam, az=-120, el=34, mond=4.2, himmel=.50, kante=0, kante_ziel=None, fuell=0, farbe=(.50, .65, 1.0)):
    """hartes kaltes Mondlicht (az relativ zur Kamera: 0 = Gegenlicht, 180 = von vorn) + dunkler Nachthimmel als schwache Aufhellung"""
    bg = bpy.context.scene.world.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.060, .095, .180, 1); bg.inputs[1].default_value = himmel
    mo = bpy.data.objects["moon"]; b = mo.data.materials[0].node_tree.nodes["Principled BSDF"]; mo.matrix_world = mo.matrix_world @ Matrix.Scale(1.5, 4)   # großer blasser Mond
    b.inputs["Emission Strength"].default_value = .80; K_ = mo.data.materials[0].node_tree
    if b.inputs["Emission Color"].links:
        mu = K_.nodes.new("ShaderNodeMix"); mu.data_type, mu.blend_type = "RGBA", "MULTIPLY"; mu.inputs[0].default_value = 1; q = b.inputs["Emission Color"].links[0].from_socket
        K_.links.new(q, mu.inputs[6]); mu.inputs[7].default_value = (1.0, 1.42, 2.6, 1); K_.links.new(mu.outputs[2], b.inputs["Emission Color"])
    f = cam.matrix_basis.to_3x3() @ Vector((0, 0, -1)); f.z = 0; d = Matrix.Rotation(math.radians(-az), 3, "Z") @ f.normalized()
    d = d * math.cos(math.radians(el)) + Vector((0, 0, math.sin(math.radians(el)))); o = bpy.data.objects["moon_sun"]
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y"); o.data.energy, o.data.angle, o.data.color = mond, math.radians(2.6), farbe
    rt = cam.matrix_basis.to_3x3() @ Vector((1, 0, 0))
    if fuell:
        q = cam.location - rt * 1.5 + Vector((0, 0, .9)); R.light("fuell", "AREA", q, q + f.normalized() * 4 - Vector((0, 0, .5)), fuell, (.55, .68, 1.0), 2.0, coll=C.collection("env"))
    if kante:
        z = Vector(kante_ziel); q = z + f.normalized() * 2.4 + rt * 1.6 + Vector((0, 0, 1.7)); R.light("kante", "AREA", q, z, kante, (.60, .76, 1.0), .9, coll=C.collection("env"))


def fahrt(cam, keys, N, hand=.0, seed=1):
    """echte Kamerafahrt: keys = [(Bild, Ort, Blickziel, Brennweite)], weich verbunden; hand = leichtes Atmen der Kamera"""
    ks = sorted(keys); cam.rotation_mode = "QUATERNION"; last = None
    for f in range(1, N + 1):
        i = max(0, min(len(ks) - 2, sum(k[0] <= f for k in ks) - 1)); a, b = ks[i], ks[i + 1]; t = max(0, min(1, (f - a[0]) / (b[0] - a[0])))
        t = t if len(ks) > 2 and 0 < i < len(ks) - 2 else t * t * (3 - 2 * t) * .55 + t * .45
        o, z, l = Vector(a[1]).lerp(Vector(b[1]), t), Vector(a[2]).lerp(Vector(b[2]), t), a[3] + (b[3] - a[3]) * t
        nz = lambda q, s: noise.noise(Vector((f * .035 * s, q, seed * 3.1)))  # noqa: E731, B023
        o = o + Vector((nz(1, 1), nz(5, 1), nz(9, 1))) * hand; z = z + Vector((nz(13, 1.6), nz(17, 1.6), nz(21, 1.6))) * hand * 1.6
        q = (z - o).to_track_quat("-Z", "Y")
        if last and last.dot(q) < 0:
            q.negate()
        last = q; cam.location, cam.rotation_quaternion, cam.data.lens = o, q, l
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_quaternion", frame=f); cam.data.keyframe_insert("lens", frame=f)


def schaerfe(cam, d, blende=2.0, keys=()):
    cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = blende; cam.data.dof.focus_distance = d
    for f, x in keys:
        cam.data.dof.focus_distance = x; cam.data.dof.keyframe_insert("focus_distance", frame=f)
