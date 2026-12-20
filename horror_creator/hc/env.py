"""3D-Umgebungen. Jede Funktion baut einen kompletten Ort mit Licht, Materialien und Bewegung
(Schnee, Nebel, Wind in den Bäumen, flackerndes Licht) und gibt wichtige Punkte (marks) zurück.

Alles prozedural und deterministisch (fester Seed), damit jedes Rendern gleich aussieht.
"""
import math
import random

import bmesh
import bpy
from mathutils import Vector, noise

from . import core as C
from . import render as R


def _terrain(name, size=80, res=80, amp=0.35, seed=1, flat_r=9.0, mat=None, coll=None):
    """Hügeliger Boden, in der Mitte (Spielfläche) flach."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=res, y_segments=res, size=size / 2)
    off = Vector((seed * 13.1, seed * 7.7, 0))
    for v in bm.verts:
        d = math.hypot(v.co.x, v.co.y)
        k = min(1.0, max(0.0, (d - flat_r) / 14.0))
        v.co.z = (noise.noise((v.co / 9.0) + off) * amp + noise.noise((v.co / 2.5) + off) * amp * 0.25) * (0.04 + k) + k * k * 2.2
    ob = C._obj_from_bm(name, bm, mat, coll=coll)
    return ob


def _footsteps(name, p0, p1, coll=None, n=16):
    """Fußspuren im Schnee (flache dunkle Ovale) von p0 nach p1."""
    m = C.mat("print", (0.5, 0.55, 0.68), 0.8)
    a, b = Vector((*p0, 0)), Vector((*p1, 0))
    d = (b - a).normalized()
    side = Vector((-d.y, d.x, 0))
    out = []
    for i in range(n):
        q = a + (b - a) * (i / (n - 1)) + side * (0.12 if i % 2 else -0.12)
        out.append(C.sphere(f"{name}{i}", (q.x, q.y, 0.012), (0.07, 0.13, 0.012), material=m, seg=10, rings=6, coll=coll))
    return out


def pine(name, loc, h=6.0, seed=0, snow=True, coll=None):
    """Tanne: Stamm + 4 versetzte Kegel, Schnee auf den Ästen, leicht unregelmäßig."""
    rng = random.Random(seed)
    m_bark = C.mat("bark", (0.22, 0.15, 0.1), 0.9)
    m_ndl = C.mat("needles", (0.09, 0.2, 0.15), 0.85)
    m_snow = C.mat("snow", (0.86, 0.9, 0.98), 0.55, sss=0.2)
    root = bpy.data.objects.new(name, None)
    C.link(root, coll)
    root.location = loc
    parts = [C.cone(name + "_trunk", 0.16 * h / 6, 0.1 * h / 6, h * 0.35, (0, 0, h * 0.17), m_bark, seg=8, coll=coll)]
    for i in range(4):
        r = (1.6 - 0.32 * i) * h / 6 * rng.uniform(0.9, 1.1)
        z = h * (0.28 + 0.19 * i)
        dep = h * 0.34
        c = C.cone(f"{name}_t{i}", r, 0.02, dep, (0, 0, z + dep / 2), m_ndl, seg=9, coll=coll)
        c.rotation_euler = (0, 0, rng.uniform(0, 6.28))
        parts.append(c)
        if snow:
            s = C.cone(f"{name}_s{i}", r * 0.78, 0.02, dep * 0.62, (0, 0, z + dep * 0.47 + 0.05), m_snow, seg=9, coll=coll)
            s.rotation_euler = c.rotation_euler
            parts.append(s)
    for p in parts:
        p.parent = root
    root["sway"] = rng.uniform(0.6, 1.0)
    return root


def cabin(name, loc, rot_z=0.0, coll=None, window_light=True):
    """Blockhütte: Balkenwände, Schneedach, Tür, Fenster mit warmem Licht (innen eine Lampe)."""
    m_log = C.mat("log", (0.36, 0.22, 0.13), 0.85)
    m_log2 = C.mat("log2", (0.29, 0.17, 0.1), 0.9)
    m_snow = C.mat("snow", (0.86, 0.9, 0.98), 0.55, sss=0.2)
    m_door = C.mat("door", (0.2, 0.12, 0.07), 0.8)
    m_win = C.emission_mat("window_warm", (1.0, 0.66, 0.32), 6.0) if window_light else C.mat("window_dark", (0.05, 0.06, 0.08), 0.2)
    m_frame = C.mat("frame", (0.15, 0.09, 0.05), 0.8)
    root = bpy.data.objects.new(name, None)
    C.link(root, coll)
    W, D, H = 4.4, 3.6, 2.4
    parts = []
    for i in range(8):                     # Balkenlagen
        z = 0.16 + i * 0.3
        m = m_log if i % 2 == 0 else m_log2
        for (x, y, lx, ly) in ((0, -D / 2, W + 0.3, 0.3), (0, D / 2, W + 0.3, 0.3), (-W / 2, 0, 0.3, D + 0.3), (W / 2, 0, 0.3, D + 0.3)):
            parts.append(C.box(f"{name}_log{i}_{x}_{y}", (lx, ly, 0.29), (x, y, z), m, bevel=0.06, coll=coll))
    # Dach (zwei Flächen) + Schnee
    for sx in (1, -1):
        r = C.box(f"{name}_roof{sx}", (W / 2 / math.cos(math.radians(33)) + 0.6, D + 1.0, 0.16), (sx * W / 4.0, 0, H + 0.78), m_log2, bevel=0.03, coll=coll)
        r.rotation_euler = (0, sx * math.radians(33), 0)
        nrm = Vector((sx * math.sin(math.radians(33)), 0, math.cos(math.radians(33))))
        s = C.box(f"{name}_rsnow{sx}", (W / 2 / math.cos(math.radians(33)) + 0.62, D + 1.04, 0.14), Vector((sx * W / 4.0, 0, H + 0.78)) + nrm * 0.14, m_snow, bevel=0.06, coll=coll, smooth=True)
        s.rotation_euler = r.rotation_euler
        parts += [r, s]
    for sx in (1, -1):                     # Giebel
        bm = bmesh.new()
        vs = [bm.verts.new(v) for v in ((-W / 2, sx * D / 2, H), (W / 2, sx * D / 2, H), (0, sx * D / 2, H + 1.45))]
        bm.faces.new(vs)
        g = C._obj_from_bm(f"{name}_gable{sx}", bm, m_log2, smooth=False, coll=coll)
        md = g.modifiers.new("s", "SOLIDIFY")
        md.thickness = 0.3
        parts.append(g)
    # Vorderseite (-Y): Tür und Fenster
    # Tür an einem Scharnier (drehbar: hinge.rotation_euler.z > 0 öffnet nach innen)
    hinge = bpy.data.objects.new(f"{name}_hinge", None)
    C.link(hinge, coll)
    hinge.location = (-0.9 - 0.475, -D / 2 - 0.12, 0)
    door = C.box(f"{name}_door", (0.95, 0.12, 1.85), (0.475, 0, 0.95), m_door, bevel=0.03, coll=coll)
    knob = C.sphere(f"{name}_knob", (0.82, -0.08, 0.95), (0.04, 0.04, 0.04), material=C.mat("brass", (0.8, 0.6, 0.3), 0.3, 0.8), coll=coll)
    door.parent = knob.parent = hinge
    parts.append(hinge)
    # Holzboden innen
    parts.append(C.box(f"{name}_floor", (W - 0.1, D - 0.1, 0.06), (0, 0, 0.03), C.mat("floorboards", (0.3, 0.19, 0.11), 0.8), coll=coll))
    parts.append(C.box(f"{name}_winframe", (1.15, 0.14, 0.95), (1.0, -D / 2 - 0.1, 1.35), m_frame, coll=coll))
    win = C.box(f"{name}_win", (0.95, 0.15, 0.78), (1.0, -D / 2 - 0.11, 1.35), m_win, coll=coll)
    parts.append(win)
    for (sx, sz, lx, lz) in ((1.0, 1.35, 0.06, 0.8), (1.0, 1.35, 0.98, 0.06)):
        parts.append(C.box(f"{name}_mull{lx}", (lx, 0.17, lz), (sx, -D / 2 - 0.12, sz), m_frame, coll=coll))
    parts.append(C.box(f"{name}_sill", (1.3, 0.3, 0.1), (1.0, -D / 2 - 0.2, 0.88), m_snow, bevel=0.04, coll=coll))
    parts.append(C.box(f"{name}_step", (1.4, 0.7, 0.18), (-0.9, -D / 2 - 0.45, 0.09), m_log2, bevel=0.03, coll=coll))
    parts.append(C.box(f"{name}_chim", (0.55, 0.55, 1.6), (1.2, 0.6, H + 1.3), C.mat("stone", (0.32, 0.31, 0.3), 0.95), bevel=0.04, coll=coll))
    for p in parts:
        p.parent = root
    lamp = None
    if window_light:
        lamp = R.light(f"{name}_inner", "POINT", (1.0, -D / 2 + 0.9, 1.5), (1.0, -D, 1.3), 260, (1.0, 0.6, 0.28), 0.3, coll=coll)
        lamp.parent = root
        spill = R.light(f"{name}_spill", "AREA", (1.0, -D / 2 - 0.3, 1.35), (1.0, -D / 2 - 3.0, 0.0), 120, (1.0, 0.62, 0.3), 0.9, coll=coll)
        spill.parent = root
    root.location = loc
    root.rotation_euler = (0, 0, rot_z)
    return root, dict(door=Vector((-0.9, -D / 2 - 0.9, 0)), window=Vector((1.0, -D / 2 - 0.2, 1.35)), lamp=lamp, hinge=hinge)


def snowfall(name, center=(0, 0, 0), size=(24, 24), height=9.0, count=2500, frames=(1, 300), coll=None, seed=3):
    """Fallender Schnee: Partikel (deterministisch), kleine helle Flocken, langsam mit Drift."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1.0)
    em = C._obj_from_bm(name, bm, None, smooth=False, coll=coll)
    em.scale = (size[0] / 2, size[1] / 2, 1)
    em.location = (center[0], center[1], center[2] + height)
    em.hide_render = False
    flake = C.sphere(name + "_flake", (0, 0, -50), (1, 1, 1), r=0.02, material=C.emission_mat("flake", (0.92, 0.95, 1.0), 1.6), seg=6, rings=4, coll=coll)
    ps = em.modifiers.new(name + "_ps", "PARTICLE_SYSTEM").particle_system
    st = ps.settings
    st.count = count
    st.frame_start = frames[0] - 260
    st.frame_end = frames[1]
    st.lifetime = 400
    st.emit_from = "FACE"
    st.normal_factor = 0.0
    st.object_align_factor = (0, 0, -0.55)
    st.effector_weights.gravity = 0.0
    st.brownian_factor = 0.06
    st.render_type = "OBJECT"
    st.instance_object = flake
    st.particle_size = 1.0
    st.size_random = 0.6
    st.use_rotations = False
    ps.seed = seed
    em.show_instancer_for_render = False
    return em


def moon(loc=(-30, 60, 32), r=2.6, coll=None):
    m = C.sphere("moon", loc, (r, r, r), material=C.emission_mat("moon", (0.92, 0.95, 1.0), 4.0), coll=coll)
    return m


def mountains(coll=None, seed=4):
    rng = random.Random(seed)
    m = C.mat("mount", (0.42, 0.47, 0.6), 0.9)
    ms = C.mat("snow", (0.86, 0.9, 0.98), 0.55, sss=0.2)
    for i in range(9):
        a = math.radians(40 + i * 12 + rng.uniform(-4, 4))
        d = rng.uniform(70, 95)
        h = rng.uniform(14, 26)
        x, y = math.cos(a) * d, math.sin(a) * d
        C.cone(f"mt{i}", h * 1.3, 0.5, h, (x, y, h / 2 - 2), m, seg=7, coll=coll)
        C.cone(f"mts{i}", h * 0.48, 0.3, h * 0.36, (x, y, h * 0.82 - 2), ms, seg=7, coll=coll)


def wind_sway(objs, f0, f1, amp_deg=1.6, period=90):
    """Bäume wiegen leicht im Wind (jede Tanne eigene Phase)."""
    for k, o in enumerate(objs):
        o.rotation_mode = "XYZ"
        ph = (k * 37) % period
        f = f0 - ph
        i = 0
        a = amp_deg * o.get("sway", 1.0)
        while f <= f1 + period:
            o.rotation_euler = (math.radians(a * (1 if i % 2 else -1)), math.radians(a * 0.5 * (1 if i % 2 else -1)), o.rotation_euler.z)
            o.keyframe_insert("rotation_euler", frame=f)
            f += period // 2
            i += 1


def flicker(light, f0, f1, base, seed=5, depth=0.25):
    rng = random.Random(seed)
    f = f0
    while f <= f1:
        light.data.energy = base * (1 - depth * rng.random() ** 2)
        light.data.keyframe_insert("energy", frame=f)
        f += rng.randint(2, 6)


def winter_cabin(frames=(1, 240), seed=7, snow=True, fog=0.006, coll=None, extra_pines=(), extra_lights=()):
    """Verschneiter Waldrand bei Nacht, Blockhütte mit warmem Fenster, Mond, Gegenlicht, fallender Schnee.

    Koordinaten: Hütte bei (0, 6), Tür zeigt zur Kamera (-Y). Freie Spielfläche um den Ursprung.
    """
    coll = coll or C.collection("env")
    R.world((0.012, 0.018, 0.045), 1.0, fog_density=fog, fog_color=(0.55, 0.65, 0.9))
    m_snow = C.mat("snow_ground", (0.8, 0.85, 0.95), 0.6, sss=0.15)
    ground = _terrain("ground", seed=seed, mat=m_snow, coll=coll)
    hut, hm = cabin("cabin", (0.0, 6.0, 0.0), 0.0, coll=coll)
    rng = random.Random(seed)
    trees = []
    for i in range(70):
        for _ in range(20):
            x, y = rng.uniform(-28, 28), rng.uniform(-6, 40)
            if abs(x) < 4.2 and y < 10.5:
                continue                     # Lichtung + Weg zur Hütte frei
            if math.hypot(x, y - 6) < 5.5:
                continue
            break
        h = rng.uniform(5.0, 9.5) * (1.0 if y > 0 else 0.85)
        trees.append(pine(f"pine{i}", (x, y, -0.05), h, seed=i, coll=coll))
    for i, (x, y, h) in enumerate(extra_pines):
        trees.append(pine(f"xpine{i}", (x, y, -0.05), h, seed=100 + i, coll=coll))
    for i, L in enumerate(extra_lights):
        R.light(f"xlight{i}", L.get("kind", "SPOT"), tuple(L["loc"]), tuple(L["target"]), L["energy"], tuple(L.get("color", (0.6, 0.75, 1.0))),
                L.get("size", 0.5), spot=L.get("spot"), coll=coll)
    mountains(coll)
    mo = moon(coll=coll)
    sun = R.light("moonlight", "SUN", (-10, 30, 30), (0, 0, 0), 0.9, (0.62, 0.74, 1.0), 0.02, coll=coll)
    rim = R.light("rimlight", "AREA", (4, 16, 7), (0, 2, 1.2), 900, (0.55, 0.7, 1.0), 6, coll=coll)
    fill = R.light("skyfill", "AREA", (0, -14, 9), (0, 2, 1), 500, (0.35, 0.45, 0.8), 14, coll=coll)
    # Weg aus Fußspuren / festgetretenem Schnee zur Hütte
    path = _footsteps("steps", (-0.75, -4.0), (-0.9, 3.0), coll)
    # Laterne am Weg (warmes Gegenlicht für die Figur)
    pole = C.box("lantern_pole", (0.1, 0.1, 1.9), (2.0, 2.2, 0.95), C.mat("iron", (0.08, 0.08, 0.09), 0.5, 0.6), coll=coll)
    lam = C.sphere("lantern_glass", (2.0, 2.2, 2.0), (0.12, 0.12, 0.16), material=C.emission_mat("lantern", (1.0, 0.7, 0.35), 10), coll=coll)
    lan = R.light("lantern_light", "POINT", (2.0, 2.1, 2.0), (2, 2, 0), 150, (1.0, 0.62, 0.3), 0.15, coll=coll)
    flicker(lan, frames[0], frames[1], 150, seed=11, depth=0.2)
    if hm["lamp"]:
        flicker(hm["lamp"], frames[0], frames[1], 260, seed=12, depth=0.15)
    wind_sway(trees, frames[0], frames[1])
    snow_em = snowfall("snow", (0, 2, 0), (30, 30), 10, 3000, frames, coll) if snow else None
    return dict(trees=trees, cabin=hut, hinge=hm["hinge"], snow=snow_em, lantern_light=lan, door=hm["door"] + Vector((0, 6, 0)), window=hm["window"] + Vector((0, 6, 0)),
                lantern=Vector((2.0, 2.2, 2.0)), moon=mo, tree_line_y=11.0)
