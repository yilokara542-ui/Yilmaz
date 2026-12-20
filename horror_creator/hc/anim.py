"""Prozedurale Figuren-Animation: Atmen, Gehen, Rennen, Kopf/Augen, Hinhören, Erschrecken.

Alle Bewegungen sind Keyframes auf dem Skelett (Character.rig) und laufen weich (Bezier).
Winkel in Grad. Knochen der Beine/Arme zeigen nach unten: Drehung um X schwingt nach vorn/hinten.
"""
import math

import bpy
from mathutils import Vector


def _fc_smooth(obj):
    ad = obj.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"


def heading(d):
    """Drehung um Z, damit die Figur (schaut in Ruhe nach -Y) in Richtung d schaut (Grad)."""
    return math.degrees(math.atan2(d[0], -d[1]))


def idle(ch, f0, f1, energy=1.0, seed=0):
    """Atmen + leichtes Gewicht-Verlagern + Arme hängen locker (nie ganz still)."""
    per = 48
    f = f0
    k = seed
    while f <= f1:
        a = 1 if k % 2 == 0 else -1
        ch.pose(f, {"spine": (2.0 * energy * (1 if a > 0 else 0), 0, 0.8 * a * energy),
                    "hips": (0, 0, -0.6 * a * energy),
                    "arm_L": (2 * a * energy, 0, 4), "arm_R": (-2 * a * energy, 0, -4),
                    "fore_L": (-6, 0, 0), "fore_R": (-6, 0, 0)})
        f += per // 2
        k += 1


def stand(ch, f):
    ch.pose(f, {b: (0, 0, 0) for b in ("hips", "spine", "head", "thigh_L", "thigh_R", "shin_L", "shin_R")})
    ch.pose(f, {"arm_L": (0, 0, 4), "arm_R": (0, 0, -4), "fore_L": (-6, 0, 0), "fore_R": (-6, 0, 0)})


def locomote(ch, f0, f1, p0, p1, run=False, cycle=None, lean=None, crouch=0.0):
    """Gehen/Rennen von p0 nach p1 zwischen f0 und f1 (Positionen in Metern, z wird ignoriert)."""
    p0, p1 = Vector((p0[0], p0[1], 0)), Vector((p1[0], p1[1], 0))
    cyc = cycle or (14 if run else 22)          # Bilder pro Doppelschritt
    sw = 38 if run else 24                      # Bein-Schwung
    arm = 34 if run else 18
    knee = 70 if run else 38
    bob = 0.045 if run else 0.022
    lean = (12 if run else 3) if lean is None else lean
    rz = heading(p1 - p0)
    ch.move(f0, loc=tuple(p0), rot_z=rz)
    n = max(1, round((f1 - f0) / (cyc / 4)))
    for i in range(n + 1):
        f = f0 + (f1 - f0) * i / n
        ph = i % 4                              # 0 L vorn, 1 Mitte, 2 R vorn, 3 Mitte
        t = i / n
        pos = p0.lerp(p1, t)
        z = (bob if ph in (1, 3) else 0.0) - 0.22 * crouch
        ch.rig.location = (pos.x, pos.y, z)
        ch.rig.keyframe_insert("location", frame=f)
        s = {0: 1, 1: 0, 2: -1, 3: 0}[ph]
        cq = crouch
        ch.pose(f, {"thigh_L": (-sw * s - 42 * cq, 0, 0), "thigh_R": (sw * s - 42 * cq, 0, 0),
                    "shin_L": ((knee * (1 if s < 0 else 0.15)) + 62 * cq, 0, 0) if ph != 1 else (knee * 0.6 + 62 * cq, 0, 0),
                    "shin_R": ((knee * (1 if s > 0 else 0.15)) + 62 * cq, 0, 0) if ph != 3 else (knee * 0.6 + 62 * cq, 0, 0),
                    "arm_L": (arm * s, 0, 5), "arm_R": (-arm * s, 0, -5),
                    "fore_L": (-(25 if run else 12), 0, 0), "fore_R": (-(25 if run else 12), 0, 0),
                    "spine": (lean, 0, 3 * s), "hips": (0, 0, -3 * s)})
    ch.move(f1, rot_z=rz)


def head_turn(ch, f0, dur, yaw=0, pitch=0, eyes_first=6):
    """Hinhören/Umsehen: Augen gehen zuerst, der Kopf folgt langsam."""
    ch.look(f0, 0, 0)
    ch.look(f0 + eyes_first, math.radians(min(14, abs(yaw))) * (1 if yaw > 0 else -1), math.radians(pitch) * 0.4)
    ch.pose(f0 + eyes_first - 1, {"head": (0, 0, 0)})
    ch.pose(f0 + dur, {"head": (-pitch, yaw, 0)})


def hear(ch, f, yaw=35, expr="misstrauisch"):
    """Er hört etwas: stoppt, Augen zur Seite, Kopf dreht langsam, Ausdruck wechselt."""
    ch.pose(f, {"spine": (0, 0, 0), "head": (0, 0, 0)})
    head_turn(ch, f + 2, 26, yaw=yaw, pitch=3)
    ch.pose(f + 30, {"spine": (-3, yaw * 0.25, 0)})
    ch.expr(f + 14, expr, blend=8)


def startle(ch, f, expr="panisch"):
    """Erschrecken: Zusammenzucken, Schultern hoch, Arme vor den Körper, einen halben Schritt zurück."""
    ch.pose(f, {"spine": (0, 0, 0), "arm_L": (0, 0, 4), "arm_R": (0, 0, -4)})
    ch.pose(f + 4, {"spine": (-9, 0, 0), "head": (-8, 0, 0), "arm_L": (-55, 0, 25), "arm_R": (-55, 0, -25),
                    "fore_L": (-70, 0, 0), "fore_R": (-70, 0, 0)})
    ch.pose(f + 12, {"spine": (-5, 0, 0), "arm_L": (-48, 0, 22), "arm_R": (-48, 0, -22),
                     "fore_L": (-62, 0, 0), "fore_R": (-62, 0, 0)})
    ch.expr(f + 3, expr, blend=3)
    loc = ch.rig.matrix_world.translation.copy()
    back = ch.rig.matrix_world.to_3x3() @ Vector((0, 0.18, 0))
    ch.move(f, loc=tuple(loc))
    ch.move(f + 10, loc=tuple(loc + back))


def finish(*chars):
    for ch in chars:
        _fc_smooth(ch.rig)
        for o in ch.parts:
            _fc_smooth(o)
        sk = ch.mouth.data.shape_keys if getattr(ch, "mouth", None) is not None else None
        if sk and sk.animation_data and sk.animation_data.action:
            for fc in sk.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "BEZIER"
