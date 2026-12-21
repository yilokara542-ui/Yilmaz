"""Story -> 3D-Szene -> Einzelbilder (PNG).

  blender -b -P scripts/render_story.py -- stories/<id>.json [--preview] [--frames A:B] [--step N] [--stills f1,f2,...] [--save]

--preview   kleine Auflösung, wenige Samples (Schnelltest)
--frames    nur diesen Bereich rendern (für Aufteilen auf mehrere Prozesse / Fortsetzen)
--step      jedes N-te Bild (Vorschau der Bewegung)
--stills    nur einzelne Bilder (Kontrollbilder)
--save      zusätzlich die .blend-Datei speichern (zum Ansehen in Blender)
Bereits vorhandene Bilder werden übersprungen (Fortsetzen nach Abbruch).
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy  # noqa: E402

from hc.director import Director  # noqa: E402
from hc.story import ROOT, Story  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
story = Story(argv[0])
preview = "--preview" in argv


def opt(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


t0 = time.time()
Director(story, preview=preview, report="--report" in argv).build()
print(f"[render_story] Szene gebaut in {time.time() - t0:.1f}s, {story.frames} Bilder, {len(story.d['shots'])} Einstellungen")
sc = bpy.context.scene
sub = "preview" if preview else "frames"
out = os.path.join(ROOT, "renders", story.d["id"], sub)
os.makedirs(out, exist_ok=True)
if "--save" in argv:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "renders", story.d["id"], story.d["id"] + ".blend"))
if opt("--stills"):
    frames = [int(x) for x in opt("--stills").split(",")]
else:
    rr = story.d.get("render_frames", [1, story.frames])      # 3D-Teil (2D-Spieloberfläche kommt aus HyperFrames)
    a, b = (opt("--frames") or f"{rr[0]}:{rr[1]}").split(":")
    frames = list(range(int(a), int(b) + 1, int(opt("--step", 1))))
done = 0
for f in frames:
    path = os.path.join(out, f"{f:05d}.png")
    if os.path.exists(path) and not opt("--stills"):
        continue
    t = time.time()
    sc.frame_set(f)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    done += 1
    print(f"[render_story] Bild {f}/{story.frames} in {time.time() - t:.1f}s", flush=True)
print(f"[render_story] FERTIG: {done} Bilder nach {out} in {time.time() - t0:.0f}s")
