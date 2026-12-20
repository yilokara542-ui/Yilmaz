"""Test: Winterhütte bei Nacht. blender -b -P tests/t_env.py -- <outdir>"""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from hc import anim as A, character as CH, core as C, env as E, render as R
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True)
C.clear_scene()
R.setup(res=(540, 960), samples=16, frame_range=(1, 120), volumetrics=True)
t = time.time()
m = E.winter_cabin(frames=(1, 120))
ch = CH.Character("hero", "outcast", loc=(-0.6, -1.0, 0), rot_z=180)
ch.expr(1, "nervös", blend=0); A.idle(ch, 1, 120); A.finish(ch)
print("BUILD", time.time() - t)
shots = {"wide": ((-0.5, -13, 2.2), (0, 4, 2.0), 28), "hut": ((5, -4, 2.0), (0, 6, 2.2), 30),
         "back": ((-1.2, -3.0, 1.2), (0, 5, 1.4), 30)}
sc = bpy.context.scene
for k, (loc, tgt, lens) in shots.items():
    cam = R.camera("cam_" + k, loc, tgt, lens); sc.camera = cam
    sc.frame_set(60); sc.render.filepath = os.path.join(out, f"env_{k}.png")
    t = time.time(); bpy.ops.render.render(write_still=True); print("RENDER", k, time.time() - t)
