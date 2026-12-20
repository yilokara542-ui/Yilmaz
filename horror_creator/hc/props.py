"""Requisiten und Effekte: Sanduhr, Fäden (mit Vibration), goldener Zeit-Ring, Glasrisse und Splitter, Text im Raum."""
import math
import random

import bpy
from mathutils import Vector

from . import core as C


def _empty(name, loc=(0, 0, 0), coll=None, size=0.05):
    e = bpy.data.objects.new(name, None)
    e.empty_display_size = size
    e.location = loc
    C.link(e, coll)
    return e


def _fade_key(node_input, f, v):
    node_input.default_value = v
    node_input.keyframe_insert("default_value", frame=f)


def emission_input(m):
    return m.node_tree.nodes["Emission"].inputs["Strength"] if "Emission" in m.node_tree.nodes else None


# --------------------------------------------------------------------------- Sanduhr
def hourglass(name, loc=(0, 0, 0), coll=None, s=1.0):
    """Sanduhr (Datenbank: dunkles Holz, Messingkappen, Glas mit leuchtend goldenem Sand, Riss im oberen Glas).
    Höhe 0,24 m * s.  Rückgabe: dict(root, top, bot, light, sand_mat)."""
    root = _empty(name, loc, coll)
    wood = C.mat("hg_wood", (0.16, 0.08, 0.04), 0.55)
    brass = C.mat("hg_brass", (0.85, 0.62, 0.28), 0.25, metal=1.0)
    glass = C.mat("hg_glass", (0.85, 0.9, 1.0), 0.05, alpha=0.18, spec=0.9)
    sand = bpy.data.materials.get(name + "_sand") or C.emission_mat(name + "_sand", (1.0, 0.74, 0.25), 2.5)
    crack = C.mat("hg_crack", (0.95, 0.95, 1.0), 0.2)
    parts = []
    for z in (0.11, -0.11):
        parts.append(C.cone(name + f"_cap{z}", 0.075, 0.075, 0.022, (0, 0, z), brass, seg=24, smooth=True, coll=coll))
        parts.append(C.cone(name + f"_rim{z}", 0.082, 0.082, 0.008, (0, 0, z + (0.014 if z > 0 else -0.014)), wood, seg=24, coll=coll))
    for k in range(3):
        a = 2 * math.pi * k / 3
        p = (math.cos(a) * 0.062, math.sin(a) * 0.062)
        parts.append(C.capsule(name + f"_col{k}", (p[0], p[1], -0.1), (p[0], p[1], 0.1), 0.008, 0.008, wood, seg=8, coll=coll))
    for z in (0.05, -0.05):
        parts.append(C.sphere(name + f"_bulb{z}", (0, 0, z), (0.048, 0.048, 0.058), material=glass, seg=20, rings=14, coll=coll))
    parts.append(C.cone(name + "_neck", 0.012, 0.012, 0.02, (0, 0, 0), glass, seg=12, coll=coll))
    top = C.cone(name + "_stop", 0.036, 0.004, 0.045, (0, 0, 0.032), sand, seg=16, smooth=True, coll=coll)
    bot = C.cone(name + "_sbot", 0.04, 0.004, 0.04, (0, 0, -0.088), sand, seg=16, smooth=True, coll=coll)
    for o in (top, bot):
        o.location.z += 0
    bot.scale = (1, 1, 1)
    parts += [top, bot]
    # Riss im oberen Glas
    pts = [(0.035, -0.032, 0.075), (0.042, -0.025, 0.06), (0.04, -0.03, 0.045), (0.046, -0.018, 0.035)]
    for i in range(len(pts) - 1):
        parts.append(C.capsule(name + f"_crk{i}", pts[i], pts[i + 1], 0.0012, 0.0012, crack, seg=6, coll=coll))
    lt = bpy.data.lights.new(name + "_glow", "POINT")
    lt.energy = 4.0
    lt.color = (1.0, 0.7, 0.3)
    lt.shadow_soft_size = 0.05
    lo = bpy.data.objects.new(name + "_glow", lt)
    C.link(lo, coll)
    parts.append(lo)
    for p in parts:
        p.parent = root
    root.scale = (s, s, s)
    return dict(root=root, top=top, bot=bot, light=lo, sand=sand)


def hg_sand(h, f, top_k, bot_k):
    """Sandmenge (0..1) oben/unten."""
    for o, k in ((h["top"], top_k), (h["bot"], bot_k)):
        o.scale = (max(0.02, k), max(0.02, k), max(0.02, k))
        o.keyframe_insert("scale", frame=f)


def hg_glow(h, f, sand_strength, light_energy):
    _fade_key(emission_input(h["sand"]), f, sand_strength)
    h["light"].data.energy = light_energy
    h["light"].data.keyframe_insert("energy", frame=f)


def hg_flip(h, f, dur=8, axis=0):
    r = h["root"]
    r.keyframe_insert("rotation_euler", frame=f)
    e = r.rotation_euler.copy()
    e[axis] += math.pi
    r.rotation_euler = e
    r.keyframe_insert("rotation_euler", frame=f + dur)


def show(obj, f, on=True, s=1.0):
    """Sichtbarkeit über die Skalierung (sicher in jeder Render-Teilmenge)."""
    obj.scale = (s, s, s) if on else (0.0001, 0.0001, 0.0001)
    obj.keyframe_insert("scale", frame=f)
    for fc in (obj.animation_data.action.fcurves if obj.animation_data else []):
        if fc.data_path == "scale":
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"


# --------------------------------------------------------------------------- Fäden
def thread_mat(strength=0.35):
    m = bpy.data.materials.get("thread")
    if m is None:
        m = C.emission_mat("thread", (0.78, 0.86, 1.0), strength)
    return m


def thread(name, p0, p1, sag=0.06, coll=None, r=0.0045):
    """Gespannter Faden p0 -> p1, Mitte hängt etwas durch; Mitte ist an ein Empty gehakt (für Vibration)."""
    p0, p1 = Vector(p0), Vector(p1)
    mid = (p0 + p1) / 2 - Vector((0, 0, sag))
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    cu.bevel_resolution = 2
    cu.resolution_u = 12
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(2)
    for bp, p in zip(sp.bezier_points, (p0, mid, p1)):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    ob = bpy.data.objects.new(name, cu)
    ob.data.materials.append(thread_mat())
    C.link(ob, coll)
    hk = _empty(name + "_hook", (0, 0, 0), coll)
    md = ob.modifiers.new("hook", "HOOK")
    md.object = hk
    md.vertex_indices_set([3, 4, 5])
    ob["mid"] = tuple(mid)
    return dict(obj=ob, hook=hk, p0=p0, p1=p1, mid=mid)


def vibrate(th, f, amp=0.06, dur=30, period=4):
    """Gedämpftes Zittern der Fadenmitte."""
    hk = th["hook"]
    hk.location = (0, 0, 0)
    hk.keyframe_insert("location", frame=f)
    n = dur // period * 2
    for i in range(1, n + 1):
        a = amp * (1 - i / n) ** 1.5 * (1 if i % 2 else -1)
        hk.location = (a * 0.3, 0, a)
        hk.keyframe_insert("location", frame=f + i * period // 2)
    hk.location = (0, 0, 0)
    hk.keyframe_insert("location", frame=f + dur + 2)


def thread_glint(f, strength, m=None):
    _fade_key(emission_input(m or thread_mat()), f, strength)


def anchored_thread(name, anchor, target_obj, local=(0, 0, 0), coll=None, r=0.005):
    """Faden von einem festen Punkt zu einem (bewegten) Objekt (Abseilen)."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    sp = cu.splines.new("POLY")
    sp.points.add(1)
    sp.points[0].co = (*anchor, 1)
    sp.points[1].co = (0, 0, 0, 1)          # wird vom Hook auf das Ende gesetzt
    ob = bpy.data.objects.new(name, cu)
    ob.data.materials.append(thread_mat())
    C.link(ob, coll)
    end = _empty(name + "_end", local, coll)
    end.parent = target_obj
    md = ob.modifiers.new("hook", "HOOK")
    md.object = end
    md.vertex_indices_set([1])
    return dict(obj=ob, end=end)


def torus(name, major, minor, loc=(0, 0, 0), material=None, coll=None, seg=64):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, major_segments=seg, minor_segments=8, location=loc)
    t = bpy.context.active_object
    t.name = name
    for c in t.users_collection:
        c.objects.unlink(t)
    C.link(t, coll)
    if material:
        t.data.materials.append(material)
    return t


# --------------------------------------------------------------------------- Zeit-Ring
def time_ring(name, center, f, dur=20, r_end=14.0, coll=None):
    m = C.emission_mat(name + "_m", (1.0, 0.78, 0.32), 10.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.02, major_segments=96, minor_segments=8, location=center)
    t = bpy.context.active_object
    t.name = name
    for c in t.users_collection:
        c.objects.unlink(t)
    C.link(t, coll)
    t.data.materials.append(m)
    t.scale = (0.0001,) * 3
    t.keyframe_insert("scale", frame=f - 1)
    t.scale = (0.05,) * 3
    t.keyframe_insert("scale", frame=f)
    t.scale = (r_end, r_end, r_end * 0.4)
    t.keyframe_insert("scale", frame=f + dur)
    t.scale = (0.0001,) * 3
    t.keyframe_insert("scale", frame=f + dur + 1)
    st = emission_input(m)
    _fade_key(st, f, 14.0)
    _fade_key(st, f + dur, 0.0)
    return t


# --------------------------------------------------------------------------- Glas
def crack_star(name, center, normal, f, size=0.35, seed=1, coll=None, n=7):
    """Weißer Sternriss auf einer Glasfläche, wächst bei f in 3 Bildern auf."""
    rng = random.Random(seed)
    m = C.emission_mat("crack_glow", (0.85, 0.92, 1.0), 2.5)
    nrm = Vector(normal).normalized()
    u = nrm.cross(Vector((0, 0, 1)))
    if u.length < 1e-3:
        u = Vector((1, 0, 0))
    u.normalize()
    v = nrm.cross(u)
    root = _empty(name, center, coll)
    for i in range(n):
        a = 2 * math.pi * i / n + rng.uniform(-0.3, 0.3)
        L = size * rng.uniform(0.5, 1.0)
        p = Vector((0, 0, 0))
        for seg in range(3):
            d = (u * math.cos(a) + v * math.sin(a)) * (L / 3)
            q = p + d + (u * rng.uniform(-1, 1) + v * rng.uniform(-1, 1)) * L * 0.06
            c = C.capsule(name + f"_{i}_{seg}", p, q, 0.006, 0.004, m, seg=6, coll=coll)
            c.parent = root
            p = q
            a += rng.uniform(-0.4, 0.4)
    root.scale = (0.0001,) * 3
    root.keyframe_insert("scale", frame=f - 1)
    root.scale = (1, 1, 1)
    root.keyframe_insert("scale", frame=f + 2)
    return root


def shatter(name, center, radius, height, facing, f, n=70, seed=3, coll=None, speed=4.5):
    """Splitter eines Glaszylinders fliegen bei f in Richtung facing (Welt) auseinander und fallen."""
    rng = random.Random(seed)
    m = C.mat("shard", (0.8, 0.9, 1.0), 0.05, alpha=0.45, spec=1.0, emit=(0.6, 0.75, 1.0), emit_strength=0.6)
    fac = Vector(facing).normalized()
    import bmesh
    shards = []
    for i in range(n):
        a = math.atan2(fac.y, fac.x) + rng.uniform(-1.3, 1.3)
        z = rng.uniform(0.15, height)
        p0 = Vector(center) + Vector((math.cos(a) * radius, math.sin(a) * radius, z))
        bm = bmesh.new()
        sz = rng.uniform(0.05, 0.16)
        vs = [bm.verts.new((rng.uniform(-sz, sz), rng.uniform(-0.004, 0.004), rng.uniform(-sz, sz))) for _ in range(3)]
        bm.faces.new(vs)
        o = C._obj_from_bm(name + f"_{i}", bm, m, smooth=False, coll=coll)
        o.location = p0
        o.rotation_euler = (rng.uniform(0, 6), rng.uniform(0, 6), a)
        o.scale = (0.0001,) * 3
        o.keyframe_insert("scale", frame=f - 1)
        o.keyframe_insert("location", frame=f)
        o.scale = (1, 1, 1)
        o.keyframe_insert("scale", frame=f)
        o.keyframe_insert("rotation_euler", frame=f)
        v = (Vector((math.cos(a), math.sin(a), 0)) * rng.uniform(0.5, 1.0) + fac * rng.uniform(0.4, 1.0)) * speed
        v.z = rng.uniform(0.5, 2.5)
        p = p0.copy()
        for k in range(1, 6):
            t = k * 0.1
            q = p0 + Vector((v.x * t, v.y * t, v.z * t - 4.9 * t * t))
            if q.z < 0.02:
                q.z = 0.02
            o.location = q
            o.keyframe_insert("location", frame=f + k * 3)
        o.rotation_euler = (o.rotation_euler.x + rng.uniform(3, 9), o.rotation_euler.y + rng.uniform(3, 9), a)
        o.keyframe_insert("rotation_euler", frame=f + 15)
        shards.append(o)
    return shards


# --------------------------------------------------------------------------- Text im Raum
def text3d(name, body, loc, rot=(90, 0, 0), size=0.16, material=None, coll=None, align="CENTER"):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body
    cu.size = size
    cu.align_x = align
    cu.align_y = "CENTER"
    cu.extrude = 0.004
    ob = bpy.data.objects.new(name, cu)
    if material:
        ob.data.materials.append(material)
    ob.location = loc
    ob.rotation_euler = tuple(math.radians(a) for a in rot)
    C.link(ob, coll)
    return ob
