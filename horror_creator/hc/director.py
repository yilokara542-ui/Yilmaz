"""Regie: baut aus einer Story-Datei die komplette 3D-Szene (Ort, Figuren, Monster, Aktionen, Kameras)."""
import json
import math
import os

import bpy
from mathutils import Vector

from . import anim as A
from . import character as CH
from . import core as C
from . import env as E
from . import lab as LB
from . import monster as M
from . import props as P
from . import render as R
from . import shots as S
from . import widow as WD
from .story import ROOT

ENVS = {"winter_cabin": E.winter_cabin, "lab_chambers": LB.lab_chambers}
MONSTERS = {"laughing_man": M.LaughingMan, "widow": WD.Widow}



def _hold_before(ob, f):
    """Keyt Position/Drehung bei f-1 mit dem aktuellen Wert und setzt den Key auf CONSTANT (harter Schnitt)."""
    ad = ob.animation_data
    if not ad or not ad.action:
        return
    for fc in ad.action.fcurves:
        if fc.data_path in ("location", "rotation_euler"):
            v = fc.evaluate(f - 1)
            k = fc.keyframe_points.insert(f - 1, v)
            k.interpolation = "CONSTANT"

class Director:
    def __init__(self, story, preview=False, report=False):
        self.s = story
        self.preview = preview
        self.report = report
        self.cast = {}
        self.marks = {}

    # --------------------------------------------------------------- Aufbau
    def build(self):
        s = self.s
        rd = s.d.get("render", {})
        C.clear_scene()
        res = tuple(rd.get("preview_res", (270, 480))) if self.preview else tuple(rd.get("res", (1080, 1920)))
        R.setup(res=res, fps=s.fps, samples=rd.get("preview_samples", 4) if self.preview else rd.get("samples", 8),
                frame_range=(1, s.frames), volumetrics=rd.get("volumetrics", True), motion_blur=rd.get("motion_blur", False))
        envs = s.d.get("environments") or [s.d["environment"]]
        for env in envs:
            m = ENVS[env["type"]](frames=(1, s.frames), **env.get("args", {}))
            self.marks[env["type"]] = m
            self.marks.update({k: v for k, v in m.items() if k not in self.marks})
        for c in s.d["cast"]:
            if c["kind"] == "character":
                if c.get("preset", "outcast") == "outcast":          # Hauptfigur: überall dasselbe Modell
                    from .hero_plain import Hero
                    ch = Hero(loc=tuple(c["loc"]) + (0,), rot=c.get("rot", 0), coll=C.collection(c["id"]), name=c["id"])
                else:
                    ch = CH.Character(c["id"], c["preset"], loc=tuple(c["loc"]) + (0,), rot_z=math.radians(c.get("rot", 0)))
                ch.expr(1, c.get("expr", "neutral"), blend=0)
                ch.move(1, loc=tuple(c["loc"]) + (0,), rot_z=c.get("rot", 0))
            elif c["type"] == "widow":
                ch = WD.Widow(c["id"], loc=tuple(c["loc"]), rot_z=c.get("rot", 0), scale=c.get("scale", 1.0))
            else:
                ch = MONSTERS[c["type"]](c["id"], loc=tuple(c["loc"]) + (0,), rot_z=c.get("rot", 0))
                ch.move(1, loc=tuple(c["loc"]) + (0,), rot_z=c.get("rot", 0))
            self.cast[c["id"]] = ch
        self.props = {}
        if self.marks.get("bunker"):
            self.props["bunker_hourglass"] = self.marks["bunker"]["hourglass"]
        if "lab_chambers" in self.marks:
            self.props["lab_hourglass"] = self.marks["lab_chambers"]["locker"]["hourglass"]
        for pr in s.d.get("props", []):
            self._prop(pr)
        for a in sorted(s.d["actions"], key=lambda a: s.t(a["at"])):
            self.act(a)
        for ch in self.cast.values():
            if isinstance(ch, WD.Widow):
                ch.finish(1, s.frames)
            else:
                A.finish(ch)
        for fz in s.d.get("freeze", []):
            self.freeze(s.f(fz["from"]), s.f(fz["to"]), tuple(fz.get("keep", ())))
        reports = []
        for sh, f0, f1 in s.shot_ranges():
            if sh.get("ui"):                       # 2D-Spieloberfläche (HyperFrames) – keine 3D-Kamera
                continue
            cam = S.build_shot(sh, f0, f1)
            if self.report:
                reports.append(S.framing_report(sh, cam, f0, f1))
        if self.report:
            out = os.path.join(ROOT, "renders", s.d["id"], "qa")
            os.makedirs(out, exist_ok=True)
            json.dump(reports, open(os.path.join(out, "framing.json"), "w"), ensure_ascii=False, indent=1)
        return self

    # --------------------------------------------------------------- Aktionen
    def act(self, a):
        s = self.s
        ch = self.cast.get(a.get("who"))
        f = s.f(a["at"])
        f1 = s.f(a["until"]) if "until" in a else None
        do = a["do"]
        is_mon = isinstance(ch, M.Creature)
        if self._act_ext(a, ch, f, f1):
            return
        if do == "walk":
            p0 = tuple(ch.rig.location)[:2] if "from" not in a else tuple(a["from"])
            A.locomote(ch, f, f1, p0, tuple(a["to"]), run=a.get("run", False), cycle=a.get("cycle"))
            if is_mon:
                ch.cur_loc = ch.rig.location.copy()
                ch.cur_loc.xy = a["to"]
        elif do == "idle":
            if is_mon:
                ch.idle(f, f1)
            else:
                A.idle(ch, f, f1, energy=a.get("energy", 1.0), seed=a.get("seed", 0))
        elif do == "stand":
            A.stand(ch, f)
        elif do == "hear":
            A.hear(ch, f, yaw=a.get("yaw", 35), expr=a.get("expr", "misstrauisch"))
        elif do == "head":
            A.head_turn(ch, f, a.get("dur", 14), yaw=a.get("yaw", 0), pitch=a.get("pitch", 0), eyes_first=a.get("eyes_first", 5))
        elif do == "pose":
            ch.pose(f, {k: tuple(v) for k, v in a["bones"].items()})
        elif do == "expr":
            ch.expr(f, a["name"], blend=a.get("blend", 5))
        elif do == "look":
            ch.look(f, math.radians(a.get("yaw", 0)), math.radians(a.get("pitch", 0)))
        elif do == "blink":
            ch.blink(f, a.get("dur", 4))
        elif do == "turn":                                  # Körper drehen (Grad, absolut)
            bpy.context.scene.frame_set(f)
            cur = math.degrees(ch.rig.rotation_euler.z)
            ch.move(f, rot_z=cur)
            ch.move(f + a.get("dur", 10), rot_z=a["rot"])
        elif do == "place":
            _hold_before(ch.rig, f)                     # Teleport: vorher halten, kein Gleiten
            ch.move(f, loc=tuple(a["loc"]) + (0,), rot_z=a.get("rot"))
            if is_mon:
                ch.cur_loc = ch.rig.location.copy()
        elif do == "startle":
            bpy.context.scene.frame_set(f)
            A.startle(ch, f, expr=a.get("expr", "panisch"))
        elif do == "hold":
            ch.hold(f, f1)
        elif do == "tilt_head":
            ch.tilt_head(f, a.get("deg", 40), a.get("steps", 3), a.get("gap", 7), a.get("yaw", 0))
        elif do == "snap_head":
            ch.snap_head(f, a.get("tilt", 0), a.get("yaw", 0), a.get("pitch", 0))
        elif do == "side_jump":
            ch.side_jump(f, a["dx"], a.get("dur", 5))
        elif do == "giggle":
            ch.giggle(f, f1, a.get("amp", 4))
        elif do == "grin":
            ch.grin_wide(f, a.get("k", 1.6), a.get("dur", 6))
        elif do == "drum":
            ch.drum_fingers(f, f1, a.get("side", "R"))
        else:
            raise ValueError(f"Unbekannte Aktion '{do}' – erlaubt: siehe hc/director.py")

    # --------------------------------------------------------------- Requisiten
    def _prop(self, pr):
        kind = pr["type"]
        if kind == "hourglass":
            h = P.hourglass(pr["id"], tuple(pr.get("loc", (0, 0, -50))), s=pr.get("scale", 1.0))
            at = pr.get("attach")
            if at:
                ch = self.cast[at["who"]]
                bpy.context.view_layer.update()
                hand = bpy.data.objects[f"{at['who']}_hand_{at.get('side', 'R')}"].matrix_world.translation
                h["root"].location = hand + Vector(at.get("offset", (0, -0.04, -0.07)))
                C.parent_keep(h["root"], ch.rig, at.get("bone", "fore_R"))
            self.props[pr["id"]] = h
        elif kind == "thread":
            self.props[pr["id"]] = P.thread(pr["id"], pr["p0"], pr["p1"], sag=pr.get("sag", 0.06))
        elif kind == "anchored_thread":
            tgt = self.cast[pr["to"]].rig
            self.props[pr["id"]] = P.anchored_thread(pr["id"], tuple(pr["anchor"]), tgt, local=tuple(pr.get("local", (0, 0.95, 0.65))))
        elif kind == "snowclump":
            m = C.mat("clump_snow", (0.86, 0.9, 0.98), 0.55, emit=(0.7, 0.8, 1.0), emit_strength=0.35, sss=0.2)
            root = P._empty(pr["id"], tuple(pr["loc"]))
            rng = __import__("random").Random(5)
            for k in range(7):
                o = C.sphere(pr["id"] + f"_{k}", (rng.uniform(-0.12, 0.12), rng.uniform(-0.12, 0.12), rng.uniform(-0.08, 0.08)),
                             (0.09, 0.09, 0.08), material=m, seg=10, rings=6)
                o.parent = root
            self.props[pr["id"]] = dict(root=root)
        else:
            raise ValueError(kind)

    # --------------------------------------------------------------- erweiterte Aktionen
    def _act_ext(self, a, ch, f, f1):
        do = a["do"]
        s = self.s
        if do == "w_key":                       # Spinne: Körperbahn
            ch.key(f, tuple(a["loc"]) if "loc" in a else None, tuple(a["rot"]) if "rot" in a else None, a.get("interp"))
        elif do == "w_hold":
            ch.hold(f, f1)
        elif do == "w_mode":
            ch.mode(f, a["mode"])
        elif do == "w_tap":
            ch.tap(f, a["leg"], a.get("h", 0.12))
        elif do == "w_strike":
            ch.strike(f, a["leg"], a["target"])
        elif do == "w_mask":
            ch.mask(f, a.get("yaw", 0), a.get("pitch", 0), a.get("roll", 0), hold_from=s.f(a["from"]) if "from" in a else None)
        elif do == "w_sigh":
            ch.sigh(f, a.get("k", 1.0))
        elif do == "w_veil":
            ch.veil_sway(f, f1)
        elif do == "scan":
            path = a["path"]
            LB.scan_run(self.marks["lab_chambers"], path, f, f1)
        elif do == "alarm":
            LB.alarm(self.marks["lab_chambers"], f, f1)
        elif do == "bunker_locker":
            E.open_bunker_locker(self.marks["bunker"], f, a.get("dur", 12))
        elif do == "show_obj":
            P.show(bpy.data.objects[a["id"]], f, a.get("on", True), a.get("scale", 1.0))
        elif do == "locker_open":
            LB.open_locker(self.marks["lab_chambers"], f, a.get("dur", 14))
        elif do == "crack":
            pod = self.marks["lab_chambers"]["pods"][a["pod"]]
            c = pod["pos"] + pod["face"] * (LB.POD_R + 0.01) + Vector((0, a.get("dy", 0.0), a.get("z", 1.4)))
            P.crack_star(a.get("name", f"crack{f}"), tuple(c), tuple(pod["face"]), f, size=a.get("size", 0.4), seed=f)
        elif do == "shatter":
            pod = self.marks["lab_chambers"]["pods"][a["pod"]]
            P.show(pod["glass"], f - 1, True)
            P.show(pod["glass"], f, False)
            for o in bpy.data.objects:
                if o.name.startswith("crack") and o.type == "EMPTY":
                    P.show(o, f - 1, True)
                    P.show(o, f, False)
            P.shatter(f"shard{a['pod']}", tuple(pod["pos"] + Vector((0, 0, 0.35))), LB.POD_R, LB.POD_H, tuple(pod["face"]), f)
        elif do == "pod_color":
            pod = self.marks["lab_chambers"]["pods"][a["pod"]]
            pod["light"].data.keyframe_insert("color", frame=f)
            pod["light"].data.color = tuple(a["color"])
            pod["light"].data.energy = a.get("energy", 160)
            pod["light"].data.keyframe_insert("color", frame=f + 2)
            pod["light"].data.keyframe_insert("energy", frame=f + 2)
        elif do == "crouch_walk":
            p0 = tuple(ch.rig.location)[:2] if "from" not in a else tuple(a["from"])
            A.locomote(ch, f, f1, p0, tuple(a["to"]), run=False, cycle=a.get("cycle", 16), lean=a.get("lean", 34), crouch=a.get("crouch", 1.0))
        elif do == "hold_up":                   # Sanduhr vor die Brust halten
            k = a.get("k", 1.0)
            ch.pose(f, {"arm_R": (-62 * k, 0, 12 * k), "fore_R": (-58 * k, 0, 0), "arm_L": (-45 * k, 0, -18 * k), "fore_L": (-60 * k, 0, 0)})
        elif do == "hg_show":
            h = self.props[a["id"]]
            P.show(h["root"], f, a.get("on", True), a.get("scale", 1.0))
        elif do == "hg_flip":
            P.hg_flip(self.props[a["id"]], f, a.get("dur", 8), a.get("axis", 0))
        elif do == "hg_sand":
            P.hg_sand(self.props[a["id"]], f, a["top"], a["bot"])
        elif do == "hg_glow":
            P.hg_glow(self.props[a["id"]], f, a["sand"], a["light"])
        elif do == "ring":
            P.time_ring(a.get("name", f"ring{f}"), self._point(a["center"]), f, a.get("dur", 20), a.get("r", 14.0))
        elif do == "vibrate":
            P.vibrate(self.props[a["id"]], f, a.get("amp", 0.06), a.get("dur", 30))
        elif do == "glint":
            P.thread_glint(f, a["strength"])
        elif do == "move_obj":
            o = self.props[a["id"]]["root"] if a["id"] in self.props else bpy.data.objects[a["id"]]
            o.location = tuple(a["loc"])
            o.keyframe_insert("location", frame=f)
        elif do == "bevel":                     # Faden ein-/ausblenden (Dicke)
            cu = self.props[a["id"]]["obj"].data
            cu.bevel_depth = a["value"]
            cu.keyframe_insert("bevel_depth", frame=f)
            for fc in cu.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "CONSTANT"
        elif do == "door":
            h = self.marks["hinge"]
            h.rotation_euler = (0, 0, math.radians(a.get("from", 0)))
            h.keyframe_insert("rotation_euler", frame=f)
            h.rotation_euler = (0, 0, math.radians(a["angle"]))
            h.keyframe_insert("rotation_euler", frame=f + a.get("dur", 10))
        else:
            return False
        return True

    def _point(self, spec):
        if isinstance(spec, (list, tuple)):
            return tuple(spec)
        bpy.context.view_layer.update()
        return tuple(bpy.data.objects[spec["obj"]].matrix_world.translation + Vector(spec.get("add", (0, 0, 0))))

    # --------------------------------------------------------------- Zeitstopp
    def freeze(self, f0, f1, keep):
        """Alles außer 'keep' (Namens-Präfixe) steht zwischen f0 und f1 still; danach läuft es weiter.
        Schnee: Zeitschritt der Partikel wird fast 0."""
        def frozen(datablock_name):
            return not any(datablock_name.startswith(k) for k in keep)

        def hold(ad_owner, name):
            ad = getattr(ad_owner, "animation_data", None)
            if not ad or not ad.action or not frozen(name):
                return
            for fc in ad.action.fcurves:
                v0 = fc.evaluate(f0)
                pts = [kp for kp in fc.keyframe_points if f0 < kp.co.x <= f1]
                for kp in reversed(pts):
                    fc.keyframe_points.remove(kp)
                k0 = fc.keyframe_points.insert(f0, v0)
                k0.interpolation = "CONSTANT"
                k1 = fc.keyframe_points.insert(f1, v0)
                fc.update()
        for o in bpy.data.objects:
            if o.type == "CAMERA":
                continue
            hold(o, o.name)
        for l in bpy.data.lights:
            hold(l, l.name)
        for m in bpy.data.materials:
            if m.node_tree:
                hold(m.node_tree, m.name)
        for ps in bpy.data.particles:
            ps.time_tweak = 1.0
            ps.keyframe_insert("time_tweak", frame=f0 - 1)
            ps.time_tweak = 0.002
            ps.keyframe_insert("time_tweak", frame=f0 + 2)
            ps.keyframe_insert("time_tweak", frame=f1)
            ps.time_tweak = 1.0
            ps.keyframe_insert("time_tweak", frame=f1 + 2)
