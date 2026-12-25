"""Einstellungen auf die Länge aus f1_3d_takt.py bringen: Zwischenbilder aus dem Bewegungsfluss, aber nur in den ruhigsten Momenten; bewegte Stellen bleiben Bild für Bild original.
python3 scripts/f1_3d_dehnen.py [name …] -> renders/f1_3d/dehnung/<name>.mp4"""
import multiprocessing as mp
import os
import subprocess
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_3d_takt import takt, zusatz  # noqa: E402

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "renders"); ZIEL = os.path.join(R, "f1_3d", "dehnung"); W, H = 1080, 1920
os.makedirs(ZIEL, exist_ok=True)


def quelle(n, q):
    return os.path.join(R, "stil3d" if q == 1 else "f1_3d", f"{q if isinstance(q, str) else n}.mp4")


def eins(a):
    n, q, ab, roh, soll = a; cv2.setNumThreads(1); p = os.path.join(ZIEL, f"{n}.mp4"); m = p + ".txt"; key = f"v2 {ab} {roh} {soll} {os.path.getmtime(quelle(n, q))}"
    if os.path.exists(p) and os.path.exists(m) and open(m).read() == key:
        return f"{n} vorhanden"
    d = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", quelle(n, q), "-vf", f"select='between(n,{ab - 1},{ab + roh - 2})'", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    B = np.frombuffer(d, np.uint8).reshape(-1, H, W, 3); assert len(B) == roh, (n, len(B), roh)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-threads", "1", "-c:v", "libx264", "-crf", "13", "-preset", "veryfast", "-pix_fmt", "yuv420p", p], stdin=subprocess.PIPE)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); merk = (-1, None, None)
    gr = lambda i: cv2.cvtColor(cv2.resize(B[i], (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)  # noqa: E731
    z = zusatz(n, soll - roh); L = [q for k in range(roh) for q in ([(k, 0)] + ([(k, .5)] if k in z else []))]; assert len(L) == soll
    for i, t in L:
        if not t:
            enc.stdin.write(B[i].tobytes()); continue
        if merk[0] != i:
            a_, b_ = gr(i), gr(i + 1); g = lambda x, y: cv2.resize(dis.calc(x, y, None), (W, H)) * 2; merk = (i, g(a_, b_), g(b_, a_))  # noqa: E731
        f, r = merk[1], merk[2]
        x = cv2.remap(B[i], gx - f[..., 0] * t, gy - f[..., 1] * t, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); y = cv2.remap(B[i + 1], gx - r[..., 0] * (1 - t), gy - r[..., 1] * (1 - t), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        # wo beide Bilder sich nicht einig sind (Verdeckung, dünne Fäden), zählt nur das nähere Bild
        u = cv2.GaussianBlur(np.abs(x - y).max(2), (0, 0), 2); w = np.clip((u - 14) / 30, 0, 1); v = t * (1 - w) + (1.0 if t > .5 else 0.0) * w
        enc.stdin.write((x * (1 - v[..., None]) + y * v[..., None]).clip(0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); open(m, "w").write(key); return f"{n} {roh}->{soll}"


if __name__ == "__main__":
    A = [c for c in takt()[0] if c[1] in (0, 1) or c[1] in ("q_tor", "r_riss")]; A = [c for c in A if c[3] != c[4] and (len(sys.argv) < 2 or c[0] in sys.argv[1:])]
    with mp.Pool(3) as P:
        for z in P.imap_unordered(eins, sorted(A, key=lambda c: -c[4])):
            print(z, flush=True)
