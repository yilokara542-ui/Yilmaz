#!/usr/bin/env python3
"""TikTok-Profilbild im Format-D-Look (1080×1080, Motiv mittig für runden Ausschnitt)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../strich"))
from strich import *  # noqa

def svg(inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080"><rect width="1080" height="1080" fill="{BG}"/>{inner}</svg>'

# 1 Großer Kopf, der dich auslacht + „HA HA“
head = (f'<circle cx="500" cy="600" r="290" fill="#ffffff" stroke="{INK}" stroke-width="30"/>'
        + f'<g transform="translate(500,600) scale(5.0)">{face("laugh", 0, 0, INK)}</g>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>' for x, y in ((380, 760), (420, 790), (470, 805), (530, 805), (580, 790), (620, 760), (400, 735), (600, 735))))
v1 = svg(head + text(700, 250, "HA HA", 120, RED, 900))

# 2 Signatur-Gag: Riesen-Zeigefinger auf schockierte Figur
v2 = svg(stick("p", 400, 1320, 1.9, "shock", "down", stubble=True) + finger(590, 515, 1.35))

# 3 Figur zuckt mit den Schultern + lila „?“ + rotes „HA“
v3 = svg(stick("q", 560, 1180, 1.75, "smug", "shrug") + text(250, 430, "?", 240, LILA, 900) + text(835, 360, "HA", 130, RED, 900))

for name, s in (("profilbild_1_lacher", v1), ("profilbild_2_finger", v2), ("profilbild_3_schulterzucken", v3)):
    open(os.path.join(HERE, name + ".svg"), "w").write(s)
print("ok")
