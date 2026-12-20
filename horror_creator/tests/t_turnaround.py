"""Test: alle Figuren-Vorlagen in voller Größe, vorn / 3/4 / Seite. blender -b -P tests/t_turnaround.py -- <out.png>"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from hc import character as CH, core as C, render as R
out = sys.argv[sys.argv.index("--") + 1]
C.clear_scene()
R.setup(res=(1600, 900), samples=16)
R.world((0.05, 0.06, 0.09), 1.0)
fl = C.box("floor", (30, 30, 0.1), (0, 0, -0.05), C.mat("floor", (0.18, 0.19, 0.22), 0.9))
x = -3.6
for pre in ("outcast", "leni", "ranger"):
    for k, rz in enumerate((0, 35, 90)):
        ch = CH.Character(f"{pre}{k}", pre, loc=(x, 0, 0), rot_z=math.radians(rz))
        ch.expr(1, "neutral", blend=0)
        x += 0.8
    x += 0.4
R.light("key", "AREA", (3, -6, 6), (0, 0, 1), 1800, (1.0, 0.93, 0.86), 6)
R.light("rim", "AREA", (-2, 5, 4), (0, 0, 1), 900, (0.6, 0.75, 1.0), 4)
R.camera(loc=(0.2, -9.5, 1.3), target=(0.2, 0, 0.95), lens=40)
bpy.context.scene.camera.data.sensor_fit = "HORIZONTAL"
bpy.context.scene.camera.data.sensor_width = 36
bpy.context.scene.render.filepath = out
bpy.ops.render.render(write_still=True)
print("DONE")
