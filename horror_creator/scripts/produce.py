"""Komplette Produktion einer Story: Kontrollbilder -> Render -> Schnitt -> QA.

  python3 scripts/produce.py stories/<id>.json [--preview-only] [--jobs 2]

Schritte (jeder einzeln wiederholbar, bereits gerenderte Bilder werden übersprungen):
  1. Kontrollbilder (Mitte jeder Einstellung, kleine Auflösung) -> renders/<id>/preview/
  2. Volles Rendern 1080x1920 in N parallelen Blender-Prozessen -> renders/<id>/frames/
  3. assemble.py: Ton + Untertitel + Karten -> exports/<id>.mp4
  4. qa.py: Prüfbericht -> renders/<id>/qa/report.json (Export gilt erst nach bestandener QA als fertig)
Ton und Wortzeiten müssen vorher existieren (scripts/audio_gen.py oder ElevenLabs-Oberfläche).
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from hc.story import ROOT, Story  # noqa: E402

story_path = sys.argv[1]
story = Story(story_path)
jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 2
B = ["blender", "-b", "-P", os.path.join(ROOT, "scripts", "render_story.py"), "--", story_path]
mids = [str((f0 + f1) // 2) for _, f0, f1 in story.shot_ranges()]
subprocess.run(B + ["--preview", "--stills", ",".join(mids)], check=True, stdout=subprocess.DEVNULL)
print(f"[produce] Kontrollbilder: renders/{story.d['id']}/preview/ – vor dem vollen Rendern ansehen!")
if "--preview-only" in sys.argv:
    sys.exit(0)
n = story.frames
cuts = [1 + round(i * n / jobs) for i in range(jobs + 1)]
procs = []
for i in range(jobs):
    a, b = cuts[i], cuts[i + 1] - 1 if i + 1 < jobs else n
    log = open(os.path.join(ROOT, "renders", story.d["id"], f"render_{i}.log"), "w")
    procs.append(subprocess.Popen(B + ["--frames", f"{a}:{b}"], stdout=log, stderr=subprocess.STDOUT))
for p in procs:
    if p.wait() != 0:
        sys.exit("[produce] Renderfehler – siehe renders/<id>/render_*.log")
subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "assemble.py"), story_path], check=True)
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "qa.py"), story_path])
sys.exit(r.returncode)
