"""Vergleichsbild: Referenz (Bild 3) links, rechts oben altes Video (v2), rechts unten die neuen Testaufnahmen.
  bvenv/bin/python scripts/vergleich.py  ->  renders/stiltest/vergleich.jpg"""
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
W, H, G = 432, 768, 16
ALT = [("Held", 21.3), ("Monster", 26.2), ("Beide", 53.7), ("Umgebung", 48.7), ("Verfolgung", 56.2)]
NEU = [("t1", 80), ("t2", 100), ("t3", 60), ("t4", 14), ("t5", 66)]
def bild(p, ms=None, n=None):
    c = cv2.VideoCapture(p)
    c.set(cv2.CAP_PROP_POS_MSEC, ms * 1000) if ms is not None else c.set(cv2.CAP_PROP_POS_FRAMES, n)
    return Image.fromarray(cv2.cvtColor(c.read()[1], cv2.COLOR_BGR2RGB)).resize((W, H), Image.LANCZOS)
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
rh = 2 * H + G + 40
ref = Image.open(os.path.join(R, "../.claude/skills/horror-roulette-video/stilreferenz-bild3.png")).convert("RGB")
rw = int(ref.width * rh / ref.height); ref = ref.resize((rw, rh), Image.LANCZOS)
B = Image.new("RGB", (rw + 5 * (W + G) + 2 * G, rh + 56 + G), "#16161a"); d = ImageDraw.Draw(B)
B.paste(ref, (G, 50)); d.text((G, 12), "BILD 3 (Referenz)", font=f, fill="white")
for i, ((t, s), (k, n)) in enumerate(zip(ALT, NEU)):
    x = rw + 2 * G + i * (W + G)
    B.paste(bild(os.path.join(R, "exports/k3d_e01.mp4"), ms=s), (x, 50)); B.paste(bild(os.path.join(R, f"renders/stiltest/{k}.mp4"), n=n), (x, 50 + H + 40 + G))
    d.text((x, 12), f"ALT: {t}", font=f, fill="#ff9a8a"); d.text((x, 50 + H + 12), f"NEU: {t}", font=f, fill="#a8e6a1")
B.save(os.path.join(R, "renders/stiltest/vergleich.jpg"), quality=88)
