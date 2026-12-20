"""Test: Geh- und Renn-Zyklus von der Seite + Hinhören/Erschrecken. blender -b -P tests/t_walk.py -- <outdir>"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from hc import anim as A, character as CH, core as C, render as R
out = sys.argv[sys.argv.index("--") + 1]
os.makedirs(out, exist_ok=True)
C.clear_scene()
R.setup(res=(360, 480), samples=4)
R.world((0.05, 0.06, 0.09), 1.0)
C.box("floor", (60, 60, 0.1), (0, 0, -0.05), C.mat("floor", (0.18, 0.19, 0.22), 0.9))
ch = CH.Character("hero", "outcast")
ch.expr(1, "neutral", blend=0)
A.locomote(ch, 1, 44, (0, 0), (2.6, 0))            # 2 Doppelschritte gehen nach +X
A.locomote(ch, 45, 73, (2.6, 0), (5.6, 0), run=True)
A.stand(ch, 80)
A.hear(ch, 82, yaw=40)
A.startle(ch, 120)
A.finish(ch)
R.light("key", "SUN", (3, -6, 6), (0, 0, 1), 3.0, (1.0, 0.93, 0.86), 0.1)
cam = R.camera(loc=(0, -6, 1.0), target=(0, 0, 0.9), lens=35)
cons = cam.constraints.new("COPY_LOCATION"); cons.target = ch.rig; cons.use_y = False; cons.use_z = False; cons.use_offset = False
sc = bpy.context.scene
for f in list(range(1, 45, 3)) + list(range(45, 74, 2)) + [84, 96, 108, 116, 122, 124, 130, 140]:
    sc.frame_set(f)
    sc.render.filepath = os.path.join(out, f"w{f:03d}.png")
    bpy.ops.render.render(write_still=True)
print("DONE")
