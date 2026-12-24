"""Grundbausteine für Blender (bpy): Szene leeren, Materialien, einfache Formen, Eltern-Zuordnung.

Läuft nur innerhalb von Blender (`blender -b -P skript.py`). Alle Assets entstehen aus Code:
reproduzierbar, ohne Lizenzfragen, wiederverwendbar.
"""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

# ----------------------------------------------------------------- Szene

def clear_scene():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.armatures, bpy.data.cameras, bpy.data.lights,
                 bpy.data.curves, bpy.data.particles, bpy.data.node_groups, bpy.data.images, bpy.data.worlds):
        for b in list(coll):
            if b.users == 0:
                coll.remove(b)


def link(obj, coll=None):
    (coll or bpy.context.scene.collection).objects.link(obj)
    return obj


def collection(name):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(c)
    return c


# ----------------------------------------------------------------- Materialien

_MATS = {}


def mat(name, color, rough=0.6, metal=0.0, emit=None, emit_strength=0.0, alpha=1.0, sss=0.0, spec=0.3):
    """Principled-Material, gecacht nach Name. color = (r, g, b) in 0..1 (sRGB-Werte werden linearisiert)."""
    if name in _MATS:
        return _MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    lin = tuple(srgb_to_lin(c) for c in color)
    b.inputs["Base Color"].default_value = (*lin, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = spec
    if sss and "Subsurface Weight" in b.inputs:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.6, 0.25, 0.15)
        b.inputs["Subsurface Scale"].default_value = 0.03
    if emit is not None:
        b.inputs["Emission Color"].default_value = (*tuple(srgb_to_lin(c) for c in emit), 1)
        b.inputs["Emission Strength"].default_value = emit_strength
    if alpha < 1.0:
        b.inputs["Alpha"].default_value = alpha
        m.blend_method = "BLEND"
        if hasattr(m, "shadow_method"):          # ab Blender 4.2 entfallen
            m.shadow_method = "NONE"
    _MATS[name] = m
    return m


def emission_mat(name, color, strength=5.0):
    if name in _MATS:
        return _MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*tuple(srgb_to_lin(c) for c in color), 1)
    em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    _MATS[name] = m
    return m


def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


# ----------------------------------------------------------------- Formen (bmesh, ohne bpy.ops -> schnell und kontextfrei)

def _obj_from_bm(name, bm, material=None, smooth=True, coll=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    if material:
        me.materials.append(material)
    link(ob, coll)
    return ob


def sphere(name, loc=(0, 0, 0), scale=(1, 1, 1), r=1.0, material=None, seg=24, rings=16, coll=None, rot=None):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    ob = _obj_from_bm(name, bm, material, coll=coll)
    ob.location = loc
    ob.scale = scale
    if rot is not None:
        ob.rotation_mode = "QUATERNION"
        ob.rotation_quaternion = rot
    return ob


def box(name, size=(1, 1, 1), loc=(0, 0, 0), material=None, bevel=0.0, coll=None, smooth=False):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    ob = _obj_from_bm(name, bm, material, smooth=smooth, coll=coll)
    ob.location = loc
    if bevel:
        md = ob.modifiers.new("bevel", "BEVEL")
        md.width = bevel
        md.segments = 3
        md.limit_method = "ANGLE"
    return ob


def cone(name, r1, r2, depth, loc=(0, 0, 0), material=None, seg=12, coll=None, smooth=False):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=depth)
    ob = _obj_from_bm(name, bm, material, smooth=smooth, coll=coll)
    ob.location = loc
    return ob


def capsule(name, p0, p1, r0, r1=None, material=None, seg=16, coll=None):
    """Rundes Glied von p0 nach p1 (Ursprung = p0), Radius r0 -> r1, mit Kugelkappen."""
    r1 = r0 if r1 is None else r1
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    L = d.length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=seg, radius1=r0, radius2=r1, depth=L,
                          matrix=Matrix.Translation((0, 0, L / 2)))
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=10, radius=r0)
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=10, radius=r1, matrix=Matrix.Translation((0, 0, L)))
    ob = _obj_from_bm(name, bm, material, coll=coll)
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = d.to_track_quat("Z", "Y")
    ob.location = p0
    return ob


def parent_keep(child, parent, bone=None):
    """Eltern setzen und die Weltlage behalten (auch für Knochen-Eltern)."""
    if child.parent is None:
        mw = child.matrix_basis.copy()          # neue Objekte: matrix_world ist vor einem Update noch leer
    else:
        bpy.context.view_layer.update()
        mw = child.matrix_world.copy()
    child.parent = parent
    if bone:
        child.parent_type = "BONE"
        child.parent_bone = bone
    bpy.context.view_layer.update()
    child.matrix_world = mw


def key(obj, path, frame, index=-1):
    obj.keyframe_insert(data_path=path, frame=frame, index=index)


def smooth_all_fcurves(obj, interp="BEZIER"):
    ad = obj.animation_data
    if not ad or not ad.action:
        return
    for fc in ad.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = interp
