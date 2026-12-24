"""Modellbogen der Hauptfigur: Ansichten + Bewegungen.  bvenv/bin/python tests/t_hero_plain.py <out.jpg> [bogen|gang|gesicht]"""
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy  # noqa: E402

from hc import core as C, craft as K, hero_plain as H, render as R  # noqa: E402

out, art = os.path.abspath(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else "bogen"
C.clear_scene(); K.reset()
h = H.Hero()
if art == "bogen":
    J = [(1, a) for a in (0, 40, 90, 180)]; h.stehen(1, 200)
    h.umdrehen(40, 150); h.ort(75, rot=0); h.horchen(90, 1); h.stehpose(125); h.schreck(130); J += [(49, 0), (55, 0), (115, 0), (134, 40), (146, 40)]
elif art == "gang":
    h.gehen(1, 33, (0, 0), (0, -1.0)); h.gehen(60, 78, (0, 0), (0, -1.66), rennen=True); J = [(1 + 4 * i, 90) for i in range(8)] + [(60 + 3 * i, 90) for i in range(6)]
else:
    J = []
    for i, e in enumerate(H.AUSDRUCK):
        h.expr(1 + 20 * i, e); J.append((1 + 20 * i, 0 if i else 25))
h.fertig()
sc = bpy.context.scene; R.world((.07, .08, .11), 1.0)
R.light("k", "AREA", (-1.8, -2.6, 3.2), (0, 0, 1.2), 170, (1, .96, .9), 1.4); R.light("b", "AREA", (1.6, 2, 2.6), (0, 0, 1.2), 140, (.5, .65, 1), 1.0)
C.box("fl", (9, 9, .1), (0, 0, -.05), C.mat("fl", (.2, .2, .22)))
sc.render.engine = "CYCLES"; sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; sc.view_settings.view_transform = "AgX"
W, Hh = (345, 345) if art == "gesicht" else (230, 420); sc.render.resolution_x, sc.render.resolution_y = W, Hh
import math  # noqa: E402
ims = []
for f, a in J:
    sc.frame_set(f); p = h.rig.matrix_world.translation; r = math.radians(a)
    d, z, L = (2.1, 1.45, 60) if art == "gesicht" else (5.2, 1.1, 62)
    c = (p.x + math.sin(r) * d, p.y - math.cos(r) * d, z); cam = R.camera("c", c, (p.x, p.y, 1.42 if art == "gesicht" else .87), L)
    sc.render.filepath = out + ".png"; bpy.ops.render.render(write_still=True); ims.append(cv2.imread(out + ".png"))
os.remove(out + ".png"); cv2.imwrite(out, np.hstack(ims))
