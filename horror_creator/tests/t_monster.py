"""Test: THE LAUGHING MAN – Turnaround, Größenvergleich mit dem Outcast, Gesicht nah. blender -b -P tests/t_monster.py -- <outdir>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from hc import character as CH, core as C, monster as M, render as R
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True)
C.clear_scene()
R.setup(res=(480, 720), samples=12)
R.world((0.05, 0.06, 0.09), 1.0)
C.box("floor", (60, 60, 0.1), (0, 0, -0.05), C.mat("floor", (0.2, 0.21, 0.24), 0.9))
lm = M.LaughingMan("lm", loc=(0.45, 0, 0))
lm.idle(1, 10)
hero = CH.Character("hero", "outcast", loc=(-0.55, 0, 0)); hero.expr(1, "verängstigt", blend=0)
R.light("key", "AREA", (2.5, -4, 4), (0, 0, 1.2), 900, (1, 0.95, 0.9), 3)
R.light("rim", "AREA", (-2, 3, 3), (0, 0, 1.4), 600, (0.6, 0.75, 1.0), 2)
sc = bpy.context.scene
for k, (loc, tgt, lens) in {"full": ((0, -6.5, 1.3), (0, 0, 1.1), 35), "side": ((6.5, -0.4, 1.3), (0, 0, 1.1), 35),
                            "face": ((0.6, -1.3, 2.0), (0.45, 0, 1.98), 50)}.items():
    cam = R.camera("c_" + k, loc, tgt, lens); sc.camera = cam
    sc.frame_set(5); sc.render.filepath = os.path.join(out, f"lm_{k}.png"); bpy.ops.render.render(write_still=True)
print("DONE")
