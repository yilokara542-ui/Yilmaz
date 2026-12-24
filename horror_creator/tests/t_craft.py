"""Schnelle Modellbilder der Handcrafted-Bausteine:  bvenv/bin/python tests/t_craft.py hero|widow|house <out.png> [az] [spp]"""
import math, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy
from mathutils import Vector
from hc import core as C, craft as K, render as R

what, out = sys.argv[1], sys.argv[2]
azs = [float(a) for a in (sys.argv[3] if len(sys.argv) > 3 else "25").split(",")]
spp = int(sys.argv[4]) if len(sys.argv) > 4 else 16
C.clear_scene()
sc = bpy.context.scene
sc.render.engine = "CYCLES"
cy = sc.cycles
cy.samples, cy.use_adaptive_sampling, cy.use_denoising, cy.denoiser = spp, False, True, "OPENIMAGEDENOISE"
cy.max_bounces = 2
sc.render.resolution_x, sc.render.resolution_y = 540, 960
R.world((0.10, 0.12, 0.17), 1.0)
sc.view_settings.view_transform = "AgX"
if what == "hero":
    from hc.hero_craft import CraftHero
    ob = CraftHero("hero"); ob.expr(1, sys.argv[5] if len(sys.argv) > 5 else "verängstigt", blend=0); c, d, z = Vector((0, 0, .92)), 6.2, .95
elif what == "face":
    from hc.hero_craft import CraftHero
    ob = CraftHero("hero"); ob.expr(1, sys.argv[5] if len(sys.argv) > 5 else "verängstigt", blend=0); c, d, z = Vector((0, 0, 1.42)), 2.1, 1.5
elif what == "widow":
    from hc.widow import CraftWidow
    ob = CraftWidow("wd"); ob.finish(1, 3); c, d, z = Vector((0, 0, .75)), 9, 1.8
k = K.Kit("floor"); k.piece([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], K.mat("ground", "ground", .5, .6)); k.build()
R.light("key", "AREA", (-3, -4, 5), (0, 0, 1), 260, (.72, .8, 1), 2.5)
R.light("warm", "AREA", (3.2, -1.5, 1.8), (0, 0, 1), 110, (1, .6, .28), .8)
R.light("rim", "AREA", (1, 4, 4), (0, 0, 1), 160, (.6, .7, 1), 1.5)
cam = R.camera("cam", (0, -d, z), tuple(c), 50)
sc.frame_set(1)
for i, a in enumerate(azs):
    r = math.radians(a)
    cam.location = c + Vector((math.sin(r) * d, -math.cos(r) * d, z - c.z)); R.aim(cam, tuple(c))
    sc.render.filepath = out.replace(".png", f"_{i}.png")
    t = time.time(); bpy.ops.render.render(write_still=True); print("T", round(time.time() - t, 1), flush=True)
