"""Test: Ausdrucksblatt der Hauptfigur. blender -b -P tests/t_expressions.py -- <outdir> [preset]"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy  # noqa: E402

from hc import character as CH, core as C, render as R  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = argv[0] if argv else "/tmp/hc_expr"
preset = argv[1] if len(argv) > 1 else "outcast"
os.makedirs(out, exist_ok=True)
C.clear_scene()
names = ["neutral", "verängstigt", "überrascht", "verwirrt", "nervös", "traurig", "panisch", "misstrauisch", "erleichtert"]
R.setup(res=(600, 600), samples=16, frame_range=(1, len(names)))
R.world((0.05, 0.06, 0.09), 1.0)
ch = CH.Character("hero", preset)
hz = ch.head_c.z
R.light("key", "AREA", (1.6, -2.6, hz + 1.4), (0, 0, hz), 260, (1.0, 0.92, 0.85), 1.5)
R.light("fill", "AREA", (-2.0, -1.8, hz + 0.2), (0, 0, hz), 60, (0.6, 0.7, 1.0), 2.0)
R.light("rim", "AREA", (-0.6, 2.0, hz + 1.2), (0, 0, hz), 220, (0.6, 0.75, 1.0), 1.0)
cam = R.camera(loc=(0.45, -2.15, hz + 0.05), target=(0, 0, hz - 0.05), lens=50)
for i, n in enumerate(names):
    ch.expr(i + 1, n, blend=0)
    if n == "misstrauisch":
        ch.look(i + 1, 0.15, 0)
    else:
        ch.look(i + 1, 0, 0)
for o in bpy.data.objects:
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
for sk in (ch.mouth.data.shape_keys,):
    if sk.animation_data and sk.animation_data.action:
        for fc in sk.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
sc = bpy.context.scene
for i in range(len(names)):
    sc.frame_set(i + 1)
    sc.render.filepath = os.path.join(out, f"e{i + 1:02d}.png")
    bpy.ops.render.render(write_still=True)
print("DONE", out)
