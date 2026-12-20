"""Kamera-System: jede Einstellung ist eine eigene Kamera, die über einen Zeitleisten-Marker aktiv wird.

Die Kamera wird NACH der Animation gebaut: sie tastet die animierten Figuren Bild für Bild ab
(Kopf-Position, Blickrichtung) und keyt Position + Ausrichtung selbst (kein Track-Constraint), damit
Handkamera-Wackeln als F-Kurven-Rauschen dazukommen kann.

Einstellungs-Arten (kind):
  wide    – Totale, Position a→b (push-in/pull-out), Blick auf einen Punkt / ein Objekt
  track   – Kamera fährt mit dem Motiv mit (Versatz im Bezugssystem des Motivs)
  close   – Nahaufnahme Gesicht (Versatz vor dem Kopf, langsamer Push)
  ecu     – Detail (Augen), wie close mit langer Brennweite
  ots     – über die Schulter: Kamera hinter dem Kopf des Motivs, Blick auf ein Ziel
  low     – Untersicht auf das Motiv (Monster wirkt groß)
"""
import math

import bpy
from mathutils import Matrix, Vector

from . import render as R

KIND_LENS = {"wide": 26, "track": 35, "close": 50, "ecu": 85, "ots": 32, "low": 24}


def head_pos(name):
    """Weltposition des Kopfes einer Figur/eines Monsters (Objekt <name>_head)."""
    return bpy.data.objects[name + "_head"].matrix_world.translation.copy()


def basis(name):
    """(Position am Boden, vorn, rechts) des Motivs; Figuren schauen in Ruhe nach -Y."""
    rig = bpy.data.objects[name + "_rig"]
    m = rig.matrix_world
    fwd = (m.to_3x3() @ Vector((0, -1, 0)))
    fwd.z = 0
    fwd.normalize()
    right = Vector((-fwd.y, fwd.x, 0))          # rechts vom Motiv aus gesehen ist -X bei Blick -Y
    return m.translation.copy(), fwd, -right


def resolve(spec, f):
    """Punkt-Angabe: [x,y,z] | {"head": name} | {"obj": name} | {"root": name, "up": h}."""
    if isinstance(spec, (list, tuple)):
        return Vector(spec)
    if "head" in spec:
        return head_pos(spec["head"]) + Vector(spec.get("add", (0, 0, 0)))
    if "obj" in spec:
        return bpy.data.objects[spec["obj"]].matrix_world.translation.copy() + Vector(spec.get("add", (0, 0, 0)))
    if "root" in spec:
        p, _, _ = basis(spec["root"])
        return p + Vector((0, 0, spec.get("up", 1.0)))
    raise ValueError(spec)


def _look_rot(cam_loc, target, roll=0.0):
    d = (target - cam_loc).normalized()
    q = d.to_track_quat("-Z", "Y")
    if roll:
        q = q @ Matrix.Rotation(math.radians(roll), 4, "Z").to_quaternion()
    return q.to_euler()


def _lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    return t * t * (3 - 2 * t)


def build_shot(sh, f0, f1, coll=None):
    """sh = dict aus der Story-Datei (siehe stories/*.json). Gibt die Kamera zurück."""
    sc = bpy.context.scene
    kind = sh["kind"]
    lens0 = sh.get("lens", KIND_LENS[kind])
    lens1 = sh.get("lens_end", lens0)
    cam = R.camera("cam_" + sh["id"], (0, 0, 0), (0, 1, 0), lens0, coll=coll)
    cam.rotation_mode = "XYZ"
    step = sh.get("sample", 2)
    frames = list(range(f0, f1 + 1, step))
    if frames[-1] != f1:
        frames.append(f1)
    subj = sh.get("subject")
    prev_rot = None
    static = kind == "wide" and ("look" not in sh or isinstance(sh["look"], (list, tuple)))
    for f in frames:
        if not static:
            sc.frame_set(f)
        t = ease((f - f0) / max(1, f1 - f0))
        if kind == "ots":
            # über die Schulter: Kamera hinter dem Kopf des Motivs auf der Linie zum Ziel, seitlich versetzt
            hp = head_pos(subj)
            tgt = resolve(sh["look"], f)
            u = (hp - tgt)
            u.z = 0
            u.normalize()
            side = Vector((u.y, -u.x, 0))
            o = _lerp(Vector(sh.get("offset", (0.18, 0.75, 0.15))), Vector(sh.get("offset_end", sh.get("offset", (0.18, 0.75, 0.15)))), t)
            loc = hp + side * o.x + u * o.y + Vector((0, 0, o.z))
        elif kind == "wide":
            loc = _lerp(Vector(sh["from"]), Vector(sh.get("to", sh["from"])), t)
            tgt = resolve(sh["look"], f) if "look" in sh else _lerp(Vector(sh["look_from"]), Vector(sh["look_to"]), t)
        else:
            base, fwd, right = basis(subj)
            o0 = Vector(sh.get("offset", (0.0, 1.0, 1.0)))
            o1 = Vector(sh.get("offset_end", o0))
            o = _lerp(o0, o1, t)
            anchor = head_pos(subj) if kind in ("close", "ecu") else base
            if sh.get("lock_heading"):      # Bezugssystem bei f0 einfrieren (Motiv darf sich drehen)
                if f == frames[0]:
                    sh["_frame"] = (fwd.copy(), right.copy())
                fwd, right = sh["_frame"]
            loc = anchor + right * o.x + fwd * o.y + Vector((0, 0, o.z))
            if "look" in sh:
                tgt = resolve(sh["look"], f)
            elif kind in ("close", "ecu"):
                tgt = head_pos(subj) + Vector((0, 0, sh.get("look_up", 0.0)))
            else:
                tgt = base + Vector((0, 0, sh.get("look_up", 1.0)))
        cam.location = loc
        rot = _look_rot(loc, tgt, sh.get("roll", 0.0))
        if prev_rot is not None:                          # Euler-Sprünge vermeiden
            rot.make_compatible(prev_rot)
        prev_rot = rot
        cam.rotation_euler = rot
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        cam.data.lens = _lerp(lens0, lens1, t)
        cam.data.keyframe_insert("lens", frame=f)
    ad = cam.animation_data
    for fc in ad.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    shake = sh.get("shake", 0.0)
    if shake:
        for fc in ad.action.fcurves:
            if fc.data_path == "rotation_euler":
                n = fc.modifiers.new("NOISE")
                n.scale = 18 + 6 * fc.array_index
                n.strength = math.radians(shake)
                n.phase = 13.7 * (fc.array_index + 1) + f0
    if sh.get("dof"):
        cam.data.dof.use_dof = True
        cam.data.dof.aperture_fstop = sh["dof"].get("fstop", 2.8)
        if "focus" in sh["dof"]:
            fo = sh["dof"]["focus"]
            if "head" in fo:
                cam.data.dof.focus_object = bpy.data.objects[fo["head"] + "_head"]
            elif "obj" in fo:
                cam.data.dof.focus_object = bpy.data.objects[fo["obj"]]
    m = sc.timeline_markers.new("shot_" + sh["id"], frame=f0)
    m.camera = cam
    if f0 == sc.frame_start:
        sc.camera = cam
    return cam
