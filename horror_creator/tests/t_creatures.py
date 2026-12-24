"""Kontaktbogen aller Datenbank-Monster in 3D.  bvenv/bin/python tests/t_creatures.py <out.jpg> [schluessel,...] [breite]"""
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy  # noqa: E402

from hc import core as C, craft as K, creatures as CR, render as R  # noqa: E402

out = os.path.abspath(sys.argv[1]); db = CR.load_db()
keys = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] != "alle" else list(db)
W = int(sys.argv[3]) if len(sys.argv) > 3 else 300
H = int(W * 1.45); ims = []
for key in keys:
    C.clear_scene(); K.reset()
    m = CR.make(key, entry=db.get(key, {"palette": ["#443322 a", "#ddccaa b", "#44ddff c"], "groesse": "2,3 m"}))
    m.life(1, 60); m.finish()
    sc = bpy.context.scene; sc.frame_set(30)
    R.world((.05, .06, .09), 1.0)
    R.light("k", "AREA", (1.2, -2.2, 4), (0, 0, 1.3), 260, (1, .97, .92), 1.2); R.light("b", "AREA", (-1.6, 2, 3), (0, 0, 1.4), 260, (.4, .6, 1), 1.0); R.light("r", "AREA", (-2.4, -1.5, 1.5), (0, 0, 1.3), 60, (1, .15, .1), 1.0)
    C.box("fl", (8, 8, .1), (0, 0, -.05), C.mat("fl", (.1, .1, .12)))
    cam = R.camera("c", (0, -6.2, 1.7), (0, 0, 1.38), 44)
    sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2
    sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = "AgX"
    p = f"{out}.{key}.png"; sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    im = cv2.imread(p); os.remove(p); cv2.putText(im, key, (6, 18), 0, .5, (255, 255, 255), 1); ims.append(im)
n = min(7, len(ims))
while len(ims) % n:
    ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]))
