"""Kontrollbilder des Dorfs:  bvenv/bin/python tests/t_village.py <out_prefix> [spp] [name,name]"""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from hc import core as C, render as R, village as V
out, spp = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8
want = sys.argv[3].split(",") if len(sys.argv) > 3 else None
C.clear_scene(); t = time.time(); mk = V.build(); print("BUILD", round(time.time() - t, 1), len(bpy.data.objects), sum(len(m.polygons) for m in bpy.data.meshes))
sc = bpy.context.scene; sc.render.engine = "CYCLES"; cy = sc.cycles
cy.samples, cy.use_adaptive_sampling, cy.use_denoising, cy.denoiser, cy.max_bounces = spp, False, True, "OPENIMAGEDENOISE", 2
sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = 432, 768
VIEWS = dict(street=((.2, -4.5, 1.9), (.4, 12, 2.2), 26), cabin=((-1.6, -15.2, 1.5), (3.0, -8, 2.4), 28), mid=((1.4, 9.5, 1.7), (-.6, 22, 2.6), 24), chapel=((.8, 21, 1.6), (.2, 34, 4.4), 28), top=((-13, -13, 12), (1, 8, 0), 26))
cam = R.camera("cam", (0, 0, 0), (0, 1, 0), 28)
cam.data.clip_end = 600
for n, (a, b, l) in VIEWS.items():
    if want and n not in want: continue
    cam.location = a; R.aim(cam, b); cam.data.lens = l
    sc.render.filepath = f"{out}_{n}.png"; t = time.time(); bpy.ops.render.render(write_still=True); print("T", n, round(time.time() - t, 1), flush=True)
