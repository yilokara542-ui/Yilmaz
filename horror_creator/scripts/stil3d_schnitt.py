"""Schnitt der Testsequenz „3D-HORROR“ (10 s): Untertitel, Bewegungsgeräusche auf das Bild genau.  bvenv/bin/python scripts/stil3d_schnitt.py [--entwurf]"""
import os
import subprocess
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f1_schnitt as F  # noqa: E402

SR, FPS, draft = 48000, 30, "--entwurf" in sys.argv
OUT = os.path.join(F.ROOT, "renders", "stil3d")
CLIPS = [("s_dorf", 60), ("s_gesicht", 66), ("s_dach", 54), ("s_maske", 45), ("s_beide", 75)]
START, t = {}, 0
for q, n in CLIPS:
    START[q] = t; t += n
GES = t
fr = lambda s, f: (START[s] + f - 1) / FPS  # noqa: E731
SAETZE = [(11.012, 12.752, .12), (7.545, 8.80, fr("s_gesicht", 34)), (32.041, 33.394, fr("s_dach", 3)), (33.394, 35.246, fr("s_dach", 52)), (40.711, 41.972, fr("s_beide", 6))]
UT = [("Aber niemand", .12, .85), ("ist mehr da", .85, 1.95), ("Sie ist schon da", fr("s_gesicht", 34), fr("s_dach", 1)), ("Sie muss dich", fr("s_dach", 3), fr("s_dach", 3) + .5), ("nicht sehen", fr("s_dach", 3) + .5, fr("s_dach", 50)),
      ("Sie fühlt jede Berührung", fr("s_dach", 52), fr("s_beide", 1)), ("Direkt hinter dir", fr("s_beide", 6), fr("s_beide", 46))]


def ton(wav):
    n = int(GES / FPS * SR); m = np.zeros((n, 2)); r = np.random.default_rng(13); c_ = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731

    def add(x, z, g=1.0, pan=0.0, ein=.003, aus=.03):
        i = max(0, int(z * SR)); x = x[:max(0, n - i)].copy()
        if len(x) < 2:
            return
        k, j = min(len(x), int(ein * SR)), min(len(x), int(aus * SR)); x[:k] *= np.linspace(0, 1, k); x[-j:] *= np.linspace(1, 0, j)
        m[i:i + len(x), 0] += x * g * np.sqrt((1 - pan) / 2) * 1.35; m[i:i + len(x), 1] += x * g * np.sqrt((1 + pan) / 2) * 1.35
    S = lambda name, a=0.0, d=99.0: F.norm(F.datei(f"{F.K3 if os.path.exists(f'{F.K3}/{name}') else F.PI}/{name}"))[int(a * SR):int((a + d) * SR)]  # noqa: E731

    def bass(z, g=1.0, f0=85, f1=28, d=1.4):
        c = c_(d); add(np.tanh(np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-c * 10)) / SR) * np.exp(-c * 2.8) * 2.4) + .35 * F.filt(r.standard_normal(len(c)), 40, 700) * np.exp(-c * 18), z, g * .8)

    def knack(z, g=.5, pan=0, k=5):                           # Holz/Knochen: Kopf dreht, Kiefer springt
        for _ in range(k):
            c = c_(.09); f = r.uniform(500, 1900); add(F.norm((np.sin(2 * np.pi * f * c) + .8 * r.standard_normal(len(c))) * np.exp(-c * r.uniform(60, 130))), z + r.uniform(0, .10), g * r.uniform(.4, 1), pan)

    def grollen(z, d, g=.6, f=46):                            # Kehle: tiefer Puls mit Rauschen
        c = c_(d); h = np.sin(np.pi * np.clip(c / d, 0, 1)) ** .6; p = 2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(2 * np.pi * .7 * c) + .04 * r.standard_normal(len(c)).cumsum() / SR ** .5)) / SR
        x = np.tanh(sum(np.sin(p * k + k) / k for k in range(1, 14)) * 1.4) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 23 * c))) + .8 * F.filt(r.standard_normal(len(c)), 150, 1500) * (.5 + .5 * np.sin(2 * np.pi * 23 * c)); add(F.norm(F.filt(x, 35, 1700)) * h, z, g, 0, .05, .1)

    def knarren(z, d, g=.3, pan=0):
        c = c_(d); f = 95 + 60 * np.sin(2 * np.pi * .8 * c + 1); p = np.cumsum(f) / SR; add(F.norm(F.filt((np.mod(p, 1) < .08).astype(float) - .08, 250, 2600)) * np.sin(np.pi * c / d), z, g, pan)
    L = n; add(np.resize(S("amb_wind.mp3"), L), 0, .26, 0, .02, .02); c = c_(L / SR); add(np.resize(S("music_drone.mp3"), L) * (.5 + .5 * c / c[-1]), 0, .34, 0, .02, .02); add(F.norm(F.filt(r.standard_normal(L), 26, 70)) * (.4 + .6 * c / c[-1]), 0, .26)
    # 1 Dorf
    add(S("sfx_snowsteps.mp3", 0, 1.9), .05, .34); knarren(.35, .9, .16, -.6); knarren(1.3, .7, .12, .6)
    # 2 Gesicht: etwas knackt, Herz, dann das Aufglühen
    knack(fr("s_gesicht", 9), .45, .7, 3); knack(fr("s_gesicht", 21), .5, -.7, 4); m[int(fr("s_gesicht", 24) * SR):int(fr("s_gesicht", 33) * SR)] *= .25
    for f in (24, 34, 44, 53):
        for dz, q in ((0, 1), (.17, .7)):
            c = c_(.25); add(np.sin(2 * np.pi * np.cumsum(38 + 42 * np.exp(-c * 30)) / SR) * np.exp(-c * 15), fr("s_gesicht", f) + dz, .8 * q)
    bass(fr("s_gesicht", 34), .5, 60, 30); knarren(fr("s_gesicht", 44), .55, .22, -.4); bass(fr("s_gesicht", 57), .75, 130, 40, .7); add(S("sfx_legs.mp3", 0, .5), fr("s_gesicht", 50), .25, -.6)
    # 3 Dach: schleichen, vorschnellen, anhalten
    add(S("sfx_legs.mp3", 0, .5), fr("s_dach", 1), .22, -.3); add(S("sfx_legs.mp3", .5, .75), fr("s_dach", 26), .95); bass(fr("s_dach", 35), .85, 110, 36, .8); add(S("sfx_crack.mp3", 0, .5), fr("s_dach", 35), .5); knack(fr("s_dach", 15), .4); knack(fr("s_dach", 42), .7); grollen(fr("s_dach", 38), .75, .4)
    # 4 Maske: Genick knackt bei jeder Drehung, Kiefer, Vorstoß
    for f, g in ((9, .6), (19, .75), (31, .9)):
        knack(fr("s_maske", f), g, 0, 8)
    c = c_(.05); add(r.standard_normal(len(c)) * np.exp(-c * 90), fr("s_maske", 12), .15); knarren(fr("s_maske", 14), .6, .30); grollen(fr("s_maske", 14), 1.05, .55, 40); add(S("sfx_sting1.mp3", 0, .6), fr("s_maske", 34), .4); bass(fr("s_maske", 38), .7, 140, 45, .5)
    # 5 beide: Einschläge links und rechts, Stille, dann öffnet sie das Maul
    add(S("sfx_legs.mp3", 0, 1.3), fr("s_beide", 1), .7); bass(fr("s_beide", 32), 1.0, 120, 34, .9); add(S("sfx_crack.mp3", 0, .5), fr("s_beide", 32), .6, .5); bass(fr("s_beide", 39), 1.0, 105, 32, 1.0); add(S("sfx_crack.mp3", .1, .5), fr("s_beide", 39), .6, -.5)
    a, b = int(fr("s_beide", 46) * SR), int(fr("s_beide", 54) * SR); m[a:b] *= .18; knack(fr("s_beide", 52), .8, 0, 8); grollen(fr("s_beide", 55), .75, .95, 42); knarren(fr("s_beide", 56), .6, .35); add(S("sfx_sigh.mp3", .2, .8), fr("s_beide", 54), .4)
    vo, qu = np.zeros(n), F.datei(f"{F.F1}/vo3.mp3"); laut = lambda x: np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))  # noqa: E731
    for a, b, z in SAETZE:
        x = qu[int((a - .07) * SR):int((b - .07) * SR)].copy(); x *= (laut(qu) / laut(x)) ** .8; x[:480] *= np.linspace(0, 1, 480); x[-480:] *= np.linspace(1, 0, 480); i = max(0, int((z - .07) * SR)); vo[i:i + len(x)] += x[:n - i]
    vo = np.tanh(vo / laut(vo) * .15 * 1.25) / 1.1; h = np.convolve(np.abs(vo), np.ones(7200) / 7200, "same"); m = np.tanh(m * .62) * (1 - .42 * np.clip(h / .05, 0, 1))[:, None] + vo[:, None] * 1.25; m[-600:] *= np.linspace(1, 0, 600)[:, None]
    roh = m.astype("<f8").tobytes(); k = ["-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-"]; import re
    lu = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner"] + k + ["-af", "ebur128", "-f", "null", "-"], input=roh, capture_output=True).stderr.decode())[-1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + k + ["-af", f"volume={-14 - lu:.2f}dB,alimiter=limit=0.8:level=0", wav], input=roh, check=True)


wav = os.path.join(OUT, "_ton.wav"); ton(wav); W, H = (540, 960) if draft else (1080, 1920); e = "_entwurf" if draft else ""
ziel = os.path.join(OUT, f"testsequenz{e}.mp4")
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", wav, "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", ziel], stdin=subprocess.PIPE)
f = 0
for q, n in CLIPS:
    c = cv2.VideoCapture(os.path.join(OUT, f"{q}{e}.mp4"))
    for i in range(n):
        ok, x = c.read()
        if not ok:
            raise SystemExit(f"{q}: nur {i} Bilder")
        x = np.ascontiguousarray(x[..., ::-1]); z = f / FPS
        for s, a, b in UT:
            if a <= z < b:
                F.male(x, F.text(s), 540, 1510, 1 + .08 * max(0, 1 - (z - a) / .1))
        enc.stdin.write(x.tobytes()); f += 1
enc.stdin.close(); enc.wait(); os.remove(wav); print(ziel, f)
