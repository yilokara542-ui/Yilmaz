"""Ort LABOR: Halle mit 20 Glaskammern (2 Reihen à 10), Scanner-Licht, Alarm, Notfallspind.

Lage: Ursprung LO (weit weg vom Wald, damit beide Orte in einer Szene liegen).  Gang entlang +Y.
K-01..K-10 links (x = -2.6, Blick nach +X), K-11..K-20 rechts (x = +2.6, Blick nach -X).
Jede Kammer hat ihr eigenes Licht in der Farbe der Kreatur, Nummernschild und LED.
"""
import math
import random

import bpy
from mathutils import Vector

from . import core as C
from . import props as P
from . import render as R

LO = Vector((300.0, 0.0, 0.0))
POD_R, POD_H = 0.95, 2.5
COLORS = ["#7fd1ff", "#ffb36b", "#b07cff", "#6bff9e", "#ff6b8a", "#ffe46b", "#6b8cff", "#ff8a2a", "#9effe0", "#d06bff",
          "#ff5a3a", "#a8ff6b", "#ff2a2a", "#6bd5ff", "#ffcf9e", "#c4a0ff", "#7bffb0", "#ff9ed2", "#ffd36b", "#8aa0ff"]


def pod_pos(i):
    """Weltlage der Kammer i (0..19) am Boden + Blickrichtung in den Gang."""
    if i < 10:
        return LO + Vector((-2.6, 2.0 + 2.8 * i, 0)), Vector((1, 0, 0))
    return LO + Vector((2.6, 2.0 + 2.8 * (i - 10), 0)), Vector((-1, 0, 0))


def _silhouette(name, kind, color, coll, seed):
    """Dunkle Kreatur (nur Umriss + leuchtende Augen) – generisch, damit nichts Fremdes nachgebaut wird."""
    rng = random.Random(seed)
    m = C.mat("sil_dark", (0.02, 0.02, 0.025), 0.5, spec=0.5)
    eye = C.emission_mat(f"sil_eye_{name}", color, 12.0)
    root = bpy.data.objects.new(name, None)
    C.link(root, coll)
    parts = []
    if kind == 0:      # groß und dünn
        parts += [C.capsule(name + "_b", (0, 0, 0.35), (0, 0, 1.7), 0.14, 0.11, m, coll=coll),
                  C.sphere(name + "_h", (0, -0.02, 1.95), (0.14, 0.13, 0.19), material=m, coll=coll)]
        for sx in (1, -1):
            parts.append(C.capsule(name + f"_a{sx}", (sx * 0.16, 0, 1.6), (sx * 0.3, -0.1, 0.55), 0.04, 0.03, m, coll=coll))
            parts.append(C.capsule(name + f"_l{sx}", (sx * 0.08, 0, 0.4), (sx * 0.12, 0, 0.0), 0.05, 0.04, m, coll=coll))
        ez = 1.97
    elif kind == 1:    # massig, gebückt
        parts += [C.sphere(name + "_b", (0, 0.1, 0.9), (0.42, 0.36, 0.55), material=m, coll=coll),
                  C.sphere(name + "_h", (0, -0.22, 1.2), (0.2, 0.2, 0.18), material=m, coll=coll)]
        for sx in (1, -1):
            parts.append(C.capsule(name + f"_a{sx}", (sx * 0.38, -0.05, 1.1), (sx * 0.45, -0.25, 0.1), 0.09, 0.07, m, coll=coll))
        ez = 1.22
    elif kind == 2:    # vierbeinig
        parts += [C.capsule(name + "_b", (0, 0.45, 0.8), (0, -0.35, 0.9), 0.22, 0.18, m, coll=coll),
                  C.sphere(name + "_h", (0, -0.62, 1.0), (0.14, 0.2, 0.13), material=m, coll=coll)]
        for sx in (1, -1):
            for sy in (0.4, -0.3):
                parts.append(C.capsule(name + f"_l{sx}{sy}", (sx * 0.15, sy, 0.75), (sx * 0.22, sy, 0.0), 0.05, 0.035, m, coll=coll))
        ez = 1.04
    elif kind == 3:    # schwebend, klein
        parts += [C.sphere(name + "_b", (0, 0, 1.25), (0.32, 0.3, 0.38), material=m, coll=coll)]
        for k in range(6):
            a = 2 * math.pi * k / 6
            parts.append(C.capsule(name + f"_t{k}", (math.cos(a) * 0.2, math.sin(a) * 0.2, 1.0),
                                   (math.cos(a) * 0.35, math.sin(a) * 0.35, 0.25 + rng.uniform(0, 0.2)), 0.04, 0.012, m, coll=coll))
        ez = 1.32
    else:              # Geweih / Zacken
        parts += [C.capsule(name + "_b", (0, 0, 0.3), (0, 0, 1.45), 0.2, 0.15, m, coll=coll),
                  C.sphere(name + "_h", (0, -0.05, 1.68), (0.15, 0.15, 0.17), material=m, coll=coll)]
        for sx in (1, -1):
            parts.append(C.capsule(name + f"_g{sx}", (sx * 0.08, 0, 1.8), (sx * 0.4, 0.05, 2.25), 0.025, 0.01, m, coll=coll))
            parts.append(C.capsule(name + f"_g2{sx}", (sx * 0.25, 0.03, 2.0), (sx * 0.2, 0.05, 2.3), 0.018, 0.008, m, coll=coll))
        ez = 1.7
    for sx in (1, -1):
        hy = -0.62 if kind == 2 else (-0.22 if kind == 1 else -0.14)
        parts.append(C.sphere(name + f"_e{sx}", (sx * 0.055, hy - 0.06 - (0.12 if kind == 2 else 0), ez), (0.024, 0.012, 0.016),
                              material=eye, coll=coll))
    for p in parts:
        p.parent = root
    return root


def _hollow_sister(name, coll):
    """K-03 THE HOLLOW SISTER (nur für den Cliffhanger): schwebende Säulengestalt im aschgrauen Habit,
    grauer Schleier vor dem Gesicht, darunter Schwärze, weißer gesprungener Kragen, gefaltete Hände."""
    root = bpy.data.objects.new(name, None)
    C.link(root, coll)
    habit = C.mat("hs_habit", C.hexrgb("#3e3c44"), 0.85)
    under = C.mat("hs_under", C.hexrgb("#1c1622"), 0.8)
    collar = C.mat("hs_collar", C.hexrgb("#ece6da"), 0.6)
    void = C.mat("hs_void", (0.0, 0.0, 0.0), 1.0)
    veil = C.mat("hs_veil", C.hexrgb("#5a5860"), 0.9)
    hand = C.mat("hs_hand", (0.62, 0.6, 0.6), 0.7)
    ps = [C.cone(name + "_robe", 0.46, 0.17, 1.5, (0, 0, 0.85), habit, seg=24, smooth=True, coll=coll),
          C.cone(name + "_under", 0.4, 0.3, 0.2, (0, 0, 0.2), under, seg=24, smooth=True, coll=coll),
          C.sphere(name + "_collar", (0, 0, 1.62), (0.26, 0.22, 0.06), material=collar, coll=coll),
          C.sphere(name + "_face", (0, -0.03, 1.86), (0.12, 0.11, 0.17), material=void, coll=coll)]
    # Schleier als Kapuze: vorn offen, darunter nur Schwärze; fällt bis auf die Schultern
    v = C.sphere(name + "_veil", (0, 0.03, 1.88), (0.19, 0.18, 0.26), material=veil, seg=28, rings=18, coll=coll)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(v.data)
    bmesh.ops.delete(bm, geom=[q for q in bm.verts if q.co.y < -0.06 and q.co.z < 0.16], context="VERTS")
    bm.to_mesh(v.data)
    bm.free()
    v.modifiers.new("s", "SOLIDIFY").thickness = 0.01
    ps.append(v)
    ps.append(C.cone(name + "_drape", 0.3, 0.17, 0.45, (0, 0.04, 1.62), veil, seg=24, smooth=True, coll=coll))
    # lange gefaltete Finger vor der Brust
    for sx in (1, -1):
        ps.append(C.capsule(name + f"_arm{sx}", (sx * 0.2, -0.05, 1.5), (sx * 0.05, -0.27, 1.22), 0.05, 0.04, habit, coll=coll))
        for k in range(3):
            ps.append(C.capsule(name + f"_fg{sx}{k}", (sx * 0.04, -0.29, 1.24 - 0.025 * k), (sx * 0.01, -0.31, 1.02 - 0.03 * k), 0.011, 0.006,
                                hand, seg=8, coll=coll))
    for p in ps:
        p.parent = root
    root.location.z = 0.2
    return root


def lab_chambers(frames=(1, 240), coll=None, widow_slot=12, sister_slot=2):
    coll = coll or C.collection("lab")
    m_floor = C.mat("lab_floor", (0.07, 0.075, 0.085), 0.22, metal=0.3, spec=0.7)
    m_wall = C.mat("lab_wall", (0.11, 0.12, 0.14), 0.7)
    m_steel = C.mat("lab_steel", (0.32, 0.34, 0.37), 0.35, metal=0.8)
    m_dark = C.mat("lab_dark", (0.04, 0.045, 0.05), 0.6)
    m_glass = C.mat("pod_glass", (0.75, 0.88, 1.0), 0.04, alpha=0.16, spec=1.0)
    m_label = C.emission_mat("pod_label", (0.92, 0.95, 1.0), 2.2)
    m_stripe = C.emission_mat("lab_strip", (0.85, 0.9, 1.0), 3.0)
    L = LO
    C.box("lab_floor", (11, 36, 0.2), L + Vector((0, 14, -0.1)), m_floor, coll=coll)
    C.box("lab_ceil", (11, 36, 0.2), L + Vector((0, 14, 4.9)), m_wall, coll=coll)
    for sx in (1, -1):
        C.box(f"lab_wall{sx}", (0.3, 36, 5.0), L + Vector((sx * 4.6, 14, 2.4)), m_wall, coll=coll)
        for z in (4.2, 4.45):          # Rohre
            C.capsule(f"lab_pipe{sx}{z}", L + Vector((sx * 4.3, -3.5, z)), L + Vector((sx * 4.3, 31.5, z)), 0.07, 0.07, m_steel, seg=10, coll=coll)
    C.box("lab_endwall", (11, 0.3, 5.0), L + Vector((0, 31.8, 2.4)), m_wall, coll=coll)
    C.box("lab_startwall", (11, 0.3, 5.0), L + Vector((0, -3.4, 2.4)), m_wall, coll=coll)
    # Lichtleiste in der Gangmitte + Bodenmarkierung
    for k in range(9):
        C.box(f"lab_strip{k}", (0.18, 2.2, 0.04), L + Vector((0, 1.0 + 3.4 * k, 4.78)), m_stripe, coll=coll)
    m_yel = C.mat("lab_yellow", (0.85, 0.65, 0.1), 0.5)
    for sx in (1, -1):
        C.box(f"lab_line{sx}", (0.08, 32, 0.01), L + Vector((sx * 1.25, 14, 0.006)), m_yel, coll=coll)
    hall = [R.light(f"lab_hall{k}", "AREA", L + Vector((0, 2 + 6.5 * k, 4.6)), L + Vector((0, 2 + 6.5 * k, 0)), 260, (0.75, 0.85, 1.0), 2.0,
                    coll=coll) for k in range(5)]
    hall.append(R.light("lab_hall_start", "AREA", L + Vector((0, -1.7, 4.5)), L + Vector((0, -1.7, 0)), 170, (0.75, 0.85, 1.0), 2.5, coll=coll))
    pods = []
    for i in range(20):
        pos, face = pod_pos(i)
        col = C.hexrgb(COLORS[i])
        root = bpy.data.objects.new(f"pod{i}", None)
        C.link(root, coll)
        rz = math.atan2(face.y, face.x) - math.atan2(-1, 0)          # lokales -Y zeigt in den Gang
        parts = [C.cone(f"pod{i}_base", 1.05, 1.05, 0.35, (0, 0, 0.175), m_steel, seg=32, smooth=True, coll=coll),
                 C.cone(f"pod{i}_top", 1.05, 1.05, 0.3, (0, 0, POD_H + 0.5), m_dark, seg=32, smooth=True, coll=coll)]
        ring_m = C.emission_mat(f"pod_ring{i}", col, 2.0)
        parts.append(P.torus(f"pod{i}_ring", 1.06, 0.03, (0, 0, POD_H + 0.33), ring_m, coll=coll))
        parts.append(P.torus(f"pod{i}_ring2", 1.06, 0.025, (0, 0, 0.37), ring_m, coll=coll))
        glass = C.cone(f"pod{i}_glass", POD_R, POD_R, POD_H, (0, 0, 0.35 + POD_H / 2), m_glass, seg=40, smooth=True, coll=coll)
        parts.append(glass)
        plate = C.box(f"pod{i}_plate", (0.62, 0.04, 0.2), (0, -1.06, 0.2), m_dark, coll=coll)
        parts.append(plate)
        lab = P.text3d(f"pod{i}_txt", f"K-{i + 1:02d}", (0, -1.085, 0.2), rot=(90, 0, 0), size=0.15, material=m_label, coll=coll)
        parts.append(lab)
        led_m = C.emission_mat(f"pod_led{i}", (0.35, 1.0, 0.55), 6.0)
        parts.append(C.sphere(f"pod{i}_led", (0.4, -1.07, 0.2), (0.03, 0.03, 0.03), material=led_m, coll=coll))
        lt = R.light(f"pod{i}_light", "POINT", (0, -0.2, POD_H + 0.1), (0, 0, 0), 55, col, 0.3, coll=coll)
        lt.data.use_shadow = i in (widow_slot, sister_slot)      # Render-Zeit: nur die zwei Story-Kammern werfen Schatten
        parts.append(lt)
        for p in parts:
            p.parent = root
        root.location = pos
        root.rotation_euler = (0, 0, rz)
        crea = None
        if i == sister_slot:
            crea = _hollow_sister(f"pod{i}_crea", coll)
        elif i != widow_slot:
            crea = _silhouette(f"pod{i}_crea", i % 5, col, coll, seed=i)
        if crea:
            crea.parent = root
            crea.location = (0, 0.05, 0.35 + (0.2 if i == sister_slot else 0))
            # lebendig: langsames Wiegen, eigene Phase
            per = 70 + (i * 13) % 50
            f = frames[0] - (i * 17) % per
            k = 0
            while f <= frames[1] + per:
                s = 1 if k % 2 else -1
                crea.rotation_euler = (math.radians(2 * s), 0, math.radians(6 * s))
                crea.keyframe_insert("rotation_euler", frame=f)
                crea.location.z = 0.35 + (0.2 if i == sister_slot else 0) + (0.05 if (k % 2 and i in (3, 8, 13, 18, sister_slot)) else 0)
                crea.keyframe_insert("location", frame=f)
                f += per // 2
                k += 1
        pods.append(dict(root=root, glass=glass, ring=ring_m, led=led_m, light=lt, pos=pos, face=face, color=col,
                         center=pos + Vector((0, 0, 1.6))))
    # Scanner: Spot an der Decke, springt über die Kammern (konstante Interpolation)
    tgt = P._empty("scan_target", pods[0]["center"], coll)
    scan = R.light("scanner", "SPOT", L + Vector((0, 2, 4.5)), (0, 0, 0), 0, (1.0, 0.9, 0.55), 0.08, spot=(math.radians(26), 0.25), coll=coll)
    tc = scan.constraints.new("TRACK_TO")
    tc.target = tgt
    tc.track_axis = "TRACK_NEGATIVE_Z"
    tc.up_axis = "UP_Y"
    # Notfallspind an der Startwand (Blick nach +Y)
    lk_c = L + Vector((1.6, -3.2, 0))
    m_red = C.mat("locker_red", (0.62, 0.08, 0.06), 0.45)
    m_white = C.mat("locker_white", (0.9, 0.9, 0.88), 0.5)
    C.box("locker_body", (0.9, 0.45, 1.9), lk_c + Vector((0, 0.22, 0.95)), m_red, bevel=0.02, coll=coll)
    C.box("locker_inner", (0.8, 0.02, 1.8), lk_c + Vector((0, 0.44, 0.95)), m_dark, coll=coll)
    C.box("locker_shelf", (0.8, 0.35, 0.03), lk_c + Vector((0, 0.25, 1.15)), m_steel, coll=coll)
    hinge = P._empty("locker_hinge", lk_c + Vector((-0.45, 0.46, 0)), coll)
    door = C.box("locker_door", (0.9, 0.04, 1.86), (0.45, 0.0, 0.95), m_red, bevel=0.015, coll=coll)
    door.parent = hinge
    stripe = C.box("locker_stripe", (0.9, 0.045, 0.14), (0.45, 0.0, 1.55), m_white, coll=coll)
    stripe.parent = hinge
    sign = P.text3d("locker_sign", "NOTFALL", (0.45, 0.03, 1.55), rot=(90, 0, 180), size=0.09, material=C.mat("locker_txt", (0.6, 0.05, 0.05), 0.5),
                    coll=coll)
    sign.parent = hinge
    hg = P.hourglass("lab_hourglass", lk_c + Vector((0, 0.25, 1.29)), coll, s=1.0)
    gold = R.light("locker_gold", "POINT", lk_c + Vector((0, 0.15, 1.45)), (0, 0, 0), 0, (1.0, 0.72, 0.3), 0.1, coll=coll)
    # Alarm-Rundumleuchten (aus, bis der Ausbruch beginnt)
    beacons = []
    for k, y in enumerate((5.0, 13.0, 21.0)):
        for sx in (1, -1):
            b = R.light(f"beacon{k}{sx}", "SPOT", L + Vector((sx * 4.2, y, 4.3)), L + Vector((0, y, 0)), 0, (1.0, 0.08, 0.05), 0.1,
                        spot=(math.radians(40), 0.4), coll=coll)
            b.data.use_shadow = False
            beacons.append(b)
            C.sphere(f"beacon_lamp{k}{sx}", L + Vector((sx * 4.4, y, 4.3)), (0.1, 0.1, 0.1),
                     material=bpy.data.materials.get("beacon_m") or C.emission_mat("beacon_m", (1.0, 0.1, 0.06), 0.0), coll=coll)
    return dict(pods=pods, hall=hall, scanner=scan, scan_target=tgt, locker=dict(hinge=hinge, c=lk_c, hourglass=hg, gold=gold),
                beacons=beacons, origin=L)


# --------------------------------------------------------------------------- Abläufe
def scan_run(lab, path, f0, f1, final_color=(1.0, 0.12, 0.08), slow=1.18):
    """Scanner springt entlang path (Kammer-Indizes), wird langsamer, bleibt auf path[-1] stehen."""
    pods = lab["pods"]
    n = len(path)
    w = [slow ** k for k in range(n)]
    span = f1 - f0
    times = [f0]
    for k in range(1, n):
        times.append(times[-1] + span * w[k - 1] / sum(w[:-1]))
    tg, sc = lab["scan_target"], lab["scanner"]
    sc.data.energy = 0
    sc.data.keyframe_insert("energy", frame=f0 - 1)
    sc.data.energy = 9000
    sc.data.keyframe_insert("energy", frame=f0)
    for k, (i, t) in enumerate(zip(path, times)):
        f = int(round(t))
        tg.location = pods[i]["center"]
        tg.keyframe_insert("location", frame=f)
        sc.location = lab["origin"] + Vector((0, pods[i]["pos"].y - lab["origin"].y, 4.5))
        sc.keyframe_insert("location", frame=f)
        P._fade_key(P.emission_input(pods[i]["ring"]), f, 14.0)
        nxt = int(round(times[k + 1])) if k + 1 < n else None
        if nxt:
            P._fade_key(P.emission_input(pods[i]["ring"]), nxt, 2.0)
    for ob in (tg, sc):
        for fc in ob.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
    last = pods[path[-1]]
    fe = int(round(times[-1]))
    sc.data.color = (1.0, 0.9, 0.55)
    sc.data.keyframe_insert("color", frame=fe)
    sc.data.color = final_color
    sc.data.keyframe_insert("color", frame=fe + 4)
    P._fade_key(last["led"].node_tree.nodes["Emission"].inputs["Color"], fe, (0.35, 1.0, 0.55, 1))
    P._fade_key(last["led"].node_tree.nodes["Emission"].inputs["Color"], fe + 2, (1.0, 0.1, 0.05, 1))
    return fe


def alarm(lab, f, f_end):
    """Rotlicht: Hallenlicht kippt nach Rot, Rundumleuchten drehen sich."""
    for h in lab["hall"]:
        h.data.color = (0.75, 0.85, 1.0)
        h.data.keyframe_insert("color", frame=f)
        h.data.keyframe_insert("energy", frame=f)
        h.data.color = (1.0, 0.18, 0.12)
        h.data.energy = 140
        h.data.keyframe_insert("color", frame=f + 3)
        h.data.keyframe_insert("energy", frame=f + 3)
    bm = bpy.data.materials["beacon_m"]
    P._fade_key(P.emission_input(bm), f, 0.0)
    P._fade_key(P.emission_input(bm), f + 2, 18.0)
    for k, b in enumerate(lab["beacons"]):
        b.data.energy = 0
        b.data.keyframe_insert("energy", frame=f)
        b.data.energy = 2500
        b.data.keyframe_insert("energy", frame=f + 2)
        b.constraints.clear()
        b.rotation_mode = "XYZ"
        rot0 = (math.radians(60), 0, k * 1.3)
        b.rotation_euler = rot0
        b.keyframe_insert("rotation_euler", frame=f)
        b.rotation_euler = (rot0[0], 0, rot0[2] + (f_end - f) / 30 * 2 * math.pi * 0.8)
        b.keyframe_insert("rotation_euler", frame=f_end)
        for fc in b.animation_data.action.fcurves:
            if fc.data_path == "rotation_euler":
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"


def open_locker(lab, f, dur=14):
    h = lab["locker"]["hinge"]
    h.rotation_euler = (0, 0, 0)
    h.keyframe_insert("rotation_euler", frame=f)
    h.rotation_euler = (0, 0, math.radians(-105))
    h.keyframe_insert("rotation_euler", frame=f + dur)
    g = lab["locker"]["gold"]
    g.data.energy = 0
    g.data.keyframe_insert("energy", frame=f)
    g.data.energy = 120
    g.data.keyframe_insert("energy", frame=f + dur)
