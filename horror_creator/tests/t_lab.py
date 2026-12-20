"""Test: Labor mit 20 Kammern, Scanner, Widow in K-13, Alarm, Spind. blender -b -P tests/t_lab.py -- <outdir>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from mathutils import Vector
from hc import core as C, lab as LB, props as P, render as R, widow as W, character as CH
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True)
C.clear_scene()
R.setup(res=(360, 640), samples=8, frame_range=(1, 120), volumetrics=True)
R.world((0.01, 0.012, 0.02), 1.0, fog_density=0.008, fog_color=(0.6, 0.7, 0.9))
lab = LB.lab_chambers((1, 120))
p13 = lab["pods"][12]
w = W.Widow("wd", loc=tuple(p13["pos"] + Vector((0.25, 0, 0.35))), rot_z=90, scale=0.85)
w.mode(1, "fold"); w.mask(1, 180); w.mask(60, 180); w.mask(75, 0)
w.finish(1, 120)
LB.scan_run(lab, [3, 17, 8, 1, 14, 5, 12], 10, 50)
LB.alarm(lab, 80, 120)
LB.open_locker(lab, 90)
hero = CH.Character("hero", "outcast", loc=tuple(LB.LO + Vector((-1.4, 0.5, 0)))); hero.expr(1, "verängstigt", blend=0)
sc = bpy.context.scene
L = LB.LO
shots = {"wide": (5, L + Vector((0, -2.6, 3.2)), L + Vector((0, 12, 1.2)), 24), "scan": (30, L + Vector((-0.5, -2.0, 2.4)), L + Vector((0, 10, 1.4)), 24),
         "k13": (70, L + Vector((0.2, 5.0, 1.6)), p13["center"] + Vector((0, 0, -0.4)), 30), "alarm": (100, L + Vector((-1.0, 1.0, 2.0)), L + Vector((1.5, 9, 1.0)), 24),
         "locker": (110, L + Vector((-0.4, -0.5, 1.7)), lab["locker"]["c"] + Vector((0, 0.3, 1.2)), 35)}
for k, (f, loc, tgt, lens) in shots.items():
    cam = R.camera("c_" + k, tuple(loc), tuple(tgt), lens); sc.camera = cam
    sc.frame_set(f); sc.render.filepath = os.path.join(out, f"lab_{k}.png"); bpy.ops.render.render(write_still=True)
print("DONE")
