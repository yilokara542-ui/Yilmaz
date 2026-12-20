"""Regie: baut aus einer Story-Datei die komplette 3D-Szene (Ort, Figuren, Monster, Aktionen, Kameras)."""
import math

import bpy

from . import anim as A
from . import character as CH
from . import core as C
from . import env as E
from . import monster as M
from . import render as R
from . import shots as S

ENVS = {"winter_cabin": E.winter_cabin}
MONSTERS = {"laughing_man": M.LaughingMan}


class Director:
    def __init__(self, story, preview=False):
        self.s = story
        self.preview = preview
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
        env = s.d["environment"]
        self.marks = ENVS[env["type"]](frames=(1, s.frames), **env.get("args", {}))
        for c in s.d["cast"]:
            if c["kind"] == "character":
                ch = CH.Character(c["id"], c.get("preset", "outcast"), loc=tuple(c["loc"]) + (0,), rot_z=math.radians(c.get("rot", 0)))
                ch.expr(1, c.get("expr", "neutral"), blend=0)
            else:
                ch = MONSTERS[c["type"]](c["id"], loc=tuple(c["loc"]) + (0,), rot_z=c.get("rot", 0))
            ch.move(1, loc=tuple(c["loc"]) + (0,), rot_z=c.get("rot", 0))
            self.cast[c["id"]] = ch
        for a in sorted(s.d["actions"], key=lambda a: s.t(a["at"])):
            self.act(a)
        for ch in self.cast.values():
            A.finish(ch)
        for sh, f0, f1 in s.shot_ranges():
            S.build_shot(sh, f0, f1)
        return self

    # --------------------------------------------------------------- Aktionen
    def act(self, a):
        s = self.s
        ch = self.cast[a["who"]]
        f = s.f(a["at"])
        f1 = s.f(a["until"]) if "until" in a else None
        do = a["do"]
        is_mon = isinstance(ch, M.Creature)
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
