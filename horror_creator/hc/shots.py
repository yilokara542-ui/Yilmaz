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

KIND_LENS = {"frame": 32, "wide": 26, "track": 35, "close": 50, "ecu": 85, "ots": 32, "low": 24}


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
    if kind == "frame":
        for f, loc, tgt in plan_frame_shot(sh, f0, f1):
            t = ease((f - f0) / max(1, f1 - f0))
            cam.location = loc
            rot = _look_rot(loc, tgt, sh.get("roll", 0.0))
            if prev_rot is not None:
                rot.make_compatible(prev_rot)
            prev_rot = rot
            cam.rotation_euler = rot
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
            cam.data.lens = _lerp(lens0, lens1, t)
            cam.data.keyframe_insert("lens", frame=f)
        frames = []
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


# =====================================================================================================================
# Kamera-Engine v2: Einstellungen werden aus dem gewünschten BILDANTEIL berechnet, nicht aus festen Abständen.
#   kind "frame": subjects=[ids], az (Grad, 0 = Kamera im Süden/-Y, Blick nach +Y), el (Grad), fill (max. Anteil der
#   Bildhöhe, den die Motive zusammen einnehmen), fill_end (langsame Fahrt), lens, fy (Lage der Motivmitte im Bild,
#   -1 unten .. 1 oben), behind={"of": id, "toward": id|[x,y,z], "side": Grad} (Über-die-Schulter: Richtung automatisch),
#   track (Mitte folgt den Motiven) oder ruhige Kamera (Mitte aus der Einstellungsmitte), az_end (Schwenk um die Motive).
#   Regeln (fest): Motive ganz im Bild (x in ±0,86, y zwischen -0,52 und 0,92 = oberhalb der Untertitelzone),
#   kein Hindernis zwischen Kamera und Motiv (sonst wird der Winkel in 10°-Schritten verändert), weiche Bewegung.
# =====================================================================================================================
SAFE_X, SAFE_BOT, SAFE_TOP = 0.86, -0.52, 0.92
_SUBJ_CACHE = {}


def subject_objs(sid):
    if sid not in _SUBJ_CACHE:
        _SUBJ_CACHE[sid] = [o for o in bpy.data.objects if o.type in ("MESH", "CURVE", "FONT") and o.name.startswith(sid + "_")
                            and not o.name.endswith(("_veil", "_shadow"))]
    return _SUBJ_CACHE[sid]


def subject_points(sid):
    """Weltpunkte der Hülle eines Motivs (Ecken der Begrenzungsquader aller sichtbaren Teile)."""
    if isinstance(sid, (list, tuple)):
        return [Vector(sid)]
    if isinstance(sid, dict) and "obj" in sid and "r" in sid:      # Punkt + Radius (z. B. Sanduhr in der Hand)
        c = bpy.data.objects[sid["obj"]].matrix_world.translation
        r = sid["r"]
        return [c + Vector(v) * r for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    if isinstance(sid, dict) and "obj" in sid:
        o = bpy.data.objects[sid["obj"]]
        return [o.matrix_world @ Vector(c) for c in o.bound_box] if o.type != "EMPTY" else [o.matrix_world.translation.copy()]
    pts = []
    for o in subject_objs(sid):
        if o.matrix_world.to_scale().length < 0.01:        # ausgeblendet (Skalierung 0)
            continue
        mw = o.matrix_world
        pts += [mw @ Vector(c) for c in o.bound_box]
    return pts


def _basis(f):
    f = f.normalized()
    r = f.cross(Vector((0, 0, 1)))
    if r.length < 1e-4:
        r = Vector((1, 0, 0))
    r.normalize()
    return f, r, r.cross(f)


def _ndc(pts, cam, look, tv, th):
    f, r, up = _basis(look - cam)
    out = []
    for p in pts:
        q = p - cam
        z = q.dot(f)
        if z < 0.05:
            return None
        out.append((q.dot(r) / (z * th), q.dot(up) / (z * tv)))
    return out


def fit(pts, az, el, lens, fill, fy=0.1, aspect=1080 / 1920):
    """kleinster Abstand, bei dem alle Punkte in der sicheren Zone liegen und höchstens `fill` der Bildhöhe füllen."""
    tv = 12.0 / lens                     # Sensor: VERTICAL, 24 mm Höhe (render.camera)
    th = tv * aspect
    lo_ = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi_ = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    c = (lo_ + hi_) / 2
    a, e = math.radians(az), math.radians(el)
    u = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))

    def place(d):
        cam = c + u * d
        _, _, up = _basis(c - cam)
        look = c - up * (fy * tv * d)
        return cam, look

    def ok(d):
        cam, look = place(d)
        n = _ndc(pts, cam, look, tv, th)
        if n is None:
            return False
        ys = [y for _, y in n]
        return (all(abs(x) <= SAFE_X for x, _ in n) and min(ys) >= SAFE_BOT and max(ys) <= SAFE_TOP
                and (max(ys) - min(ys)) / 2 <= fill)

    lo, hi = 0.4, 120.0
    if not ok(hi):
        return place(hi)
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    return place(hi)


def inside(cam):
    """Steckt die Kamera in einem Objekt (Baumkrone, Stamm, Wand)?  Kurze Strahlen in 6 Richtungen."""
    sc = bpy.context.scene
    dg = bpy.context.evaluated_depsgraph_get()
    n = 0
    for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        hit, loc, nrm, i, ob, _ = sc.ray_cast(dg, cam, Vector(d), distance=0.6)
        if hit and nrm.dot(Vector(d)) > 0 and not ob.name.startswith(("snow", "thread")):   # Rückseite getroffen = innen
            n += 1
    return n >= 2


def blocked(cam, pts, ignore=()):
    """Liegt etwas (außer den Motiven) zwischen Kamera und Motivpunkten?  -> Name des Hindernisses oder None"""
    sc = bpy.context.scene
    dg = bpy.context.evaluated_depsgraph_get()
    c = sum(pts, Vector()) / len(pts)
    top = max(pts, key=lambda p: p.z)
    for tgt in (c, top.lerp(c, 0.25)):
        d = tgt - cam
        if d.length < 0.1:
            continue
        hit, loc, n, i, ob, _ = sc.ray_cast(dg, cam, d.normalized(), distance=d.length - 0.05)
        if hit and not any(ob.name.startswith(s + "_") for s in ignore) and not ob.name.startswith(("snow", "thread", "T", "D")):
            return ob.name
    return None


def _frame_az(sh, f):
    b = sh.get("behind")
    if not b:
        return sh.get("az", 0.0)
    me = sum(subject_points(b["of"]), Vector()) / max(1, len(subject_points(b["of"])))
    tp = subject_points(b["toward"])
    to = sum(tp, Vector()) / len(tp)
    v = me - to                            # Kamera hinter "of", Blick zum Ziel
    return math.degrees(math.atan2(v.x, -v.y)) + b.get("side", 15.0)


def plan_frame_shot(sh, f0, f1):
    """Liste (frame, cam, look) – mit Hindernis-Ausweichen und Glättung."""
    sc = bpy.context.scene
    subs = sh["subjects"]
    lens = sh.get("lens", 32)
    step = 3
    frames = list(range(f0, f1 + 1, step))
    if frames[-1] != f1:
        frames.append(f1)
    mid = (f0 + f1) // 2
    sc.frame_set(mid)
    az0 = _frame_az(sh, mid)
    pts = [p for s_ in subs for p in subject_points(s_)]
    el = sh.get("el", 12.0)
    ign = [s_ for s_ in subs if isinstance(s_, str)]
    # Hindernis-Test in der Einstellungsmitte: Winkel suchen, bei dem nichts im Weg steht
    best = None
    must = sh.get("must_see") or subs          # Motive (ids) oder wichtige Punkte ([x,y,z]), die frei sichtbar sein müssen
    for dz in (0, 10, -10, 20, -20, 30, -30, 45, -45, 60, -60, 90, -90, 120, -120, 180):
        for de in (0, 10, 20, 32, -6):
            ok_ = True
            for fc in (range(f0 + 2, f1, 6) if sh.get("track") else ((f0 + f1) // 2,)):   # Fahrt: alle 6 Bilder prüfen
                sc.frame_set(fc)
                pf = [p for s_ in subs for p in subject_points(s_)]
                cam, _ = fit(pf, (_frame_az(sh, fc) if sh.get("behind") else az0) + dz, el + de, lens, sh.get("fill", 0.5), sh.get("fy", 0.1))
                if inside(cam) or not all(blocked(cam, subject_points(m), ign) is None for m in must if subject_points(m)):
                    ok_ = False
                    break
            sc.frame_set(mid)
            if ok_:
                best = (dz, de)
                break
        if best:
            break
    if best is None:
        best = (0, 0)
        sh["_blocked"] = True
    sh["_az"], sh["_el"] = az0 + best[0], el + best[1]
    out = []
    track = sh.get("track", False)
    if not track:
        sc.frame_set(mid)
        pts_mid = [p for s_ in subs for p in subject_points(s_)]
    for f in frames:
        t = ease((f - f0) / max(1, f1 - f0))
        if track or sh.get("behind"):
            sc.frame_set(f)
            P = [p for s_ in subs for p in subject_points(s_)]
            az = (_frame_az(sh, f) + best[0]) if sh.get("behind") else sh["_az"]
        else:
            P, az = pts_mid, sh["_az"]
        az = az + (sh.get("az_end", sh.get("az", az)) - sh.get("az", az)) * t if "az_end" in sh else az
        fill = sh.get("fill", 0.5) + (sh.get("fill_end", sh.get("fill", 0.5)) - sh.get("fill", 0.5)) * t
        cam, look = fit(P, az, sh["_el"], lens, fill, sh.get("fy", 0.1))
        out.append([f, cam, look])
    # Glättung (gleitender Mittelwert), damit nichts zittert
    k = 2
    sm = []
    for i in range(len(out)):
        w = out[max(0, i - k): i + k + 1]
        sm.append((out[i][0], sum((x[1] for x in w), Vector()) / len(w), sum((x[2] for x in w), Vector()) / len(w)))
    return sm


def framing_report(sh, cam, f0, f1):
    """Prüfbericht einer Einstellung: Motive abgeschnitten? zu groß? verdeckt?"""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    subs = sh.get("must_see", sh.get("subjects", []))
    rep = dict(shot=sh["id"], kind=sh["kind"], frames=[f0, f1], issues=[], fill=[])
    if not subs:
        return rep
    for f in sorted({f0 + 2, (f0 + f1) // 2, max(f0, f1 - 2)}):
        sc.frame_set(f)
        for s_ in subs:
            pts = subject_points(s_)
            if not pts:
                continue
            ndc = [world_to_camera_view(sc, cam, p) for p in pts]
            xs, ys = [v.x for v in ndc], [v.y for v in ndc]
            out_ = sum(1 for v in ndc if not (0 <= v.x <= 1 and 0 <= v.y <= 1 and v.z > 0)) / len(ndc)
            hfrac = max(ys) - min(ys)
            rep["fill"].append(round(hfrac, 2))
            if out_ > 0.02:
                rep["issues"].append(f"f{f} {s_}: {out_:.0%} außerhalb des Bildes")
            if hfrac > sh.get("max_fill", 0.95) and sh["kind"] not in ("close", "ecu"):
                rep["issues"].append(f"f{f} {s_}: füllt {hfrac:.0%} der Bildhöhe")
            ob = blocked(cam.matrix_world.translation.copy(), pts, [x for x in subs if isinstance(x, str)])
            if ob:
                rep["issues"].append(f"f{f} {s_}: verdeckt von {ob}")
    return rep
