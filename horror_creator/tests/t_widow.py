"""Test: THE WIDOW – Stand, Lauf (Beinkaskade), Hängen am Faden, Maske nah, Größenvergleich. blender -b -P tests/t_widow.py -- <outdir>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from hc import character as CH, core as C, render as R, widow as W
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True)
C.clear_scene()
R.setup(res=(480, 720), samples=12, frame_range=(1, 80))
R.world((0.05, 0.06, 0.09), 1.0)
C.box("floor", (60, 60, 0.1), (0, 0, -0.05), C.mat("floor", (0.3, 0.31, 0.34), 0.9))
w = W.Widow("wd", loc=(0.6, 0, 0), rot_z=0)
w.tap(10, "L0"); w.tap(16, "R1"); w.tap(24, "L2")
w.key(40, (0.6, 0, 0), (0, 0, 0)); w.key(60, (0.6, -2.5, 0), (0, 0, 0))
w.mask(1, 0); w.mask(30, 18, 8, 6)
w.sigh(30)
w.veil_sway(1, 80)
w.finish(1, 80)
h = W.Widow("wh", loc=(-2.6, 1.0, 2.6), rot_z=0)
h.mode(1, "hang"); h.key(1, (-2.6, 1.0, 2.6), (90, 0, 0)); h.finish(1, 80)
hero = CH.Character("hero", "outcast", loc=(-0.9, -0.4, 0)); hero.expr(1, "verängstigt", blend=0)
R.light("key", "AREA", (2.5, -4, 4), (0, 0, 1.0), 900, (1, 0.95, 0.9), 3)
R.light("rim", "AREA", (-2, 3, 3), (0, 0, 1.0), 700, (0.6, 0.75, 1.0), 2)
sc = bpy.context.scene
shots = {"stand": (20, (1.5, -6.5, 2.2), (0, 0, 0.8), 30), "side": (20, (6.0, -0.5, 1.6), (0.3, 0, 0.7), 30),
         "walk": (52, (4.5, -5.5, 2.0), (0.6, -1.5, 0.6), 30), "face": (36, (0.95, -1.7, 1.25), (0.62, -0.6, 1.15), 50),
         "top": (20, (0.6, -2.0, 5.5), (0.6, 0.1, 0.5), 30), "hang": (20, (-2.3, -3.5, 1.2), (-2.6, 1.0, 2.0), 30)}
for k, (f, loc, tgt, lens) in shots.items():
    cam = R.camera("c_" + k, loc, tgt, lens); sc.camera = cam
    sc.frame_set(f); sc.render.filepath = os.path.join(out, f"wd_{k}.png"); bpy.ops.render.render(write_still=True)
print("DONE")
