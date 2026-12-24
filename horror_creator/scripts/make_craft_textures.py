"""Kachelbare Bastel-Texturen (einmal rechnen, dann nur noch nachschlagen).

Jede Datei assets/craft/<name>.png: R = Tonwert (Faktor für die Farbe), G = Höhe (Bump), B = Zweitmaske
(Moosflecken, Faserspitzen ...).  Alles nahtlos: Rauschen entsteht im Frequenzraum, Striche laufen über den Rand.
  python3 scripts/make_craft_textures.py
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "craft")
rng = np.random.default_rng(13)


def norm(a, lo=1, hi=99):
    p, q = np.percentile(a, (lo, hi))
    return np.clip((a - p) / (q - p), 0, 1)


def noise(beta=1.6, ax=1.0, ay=1.0, lo=0, hi=1e9):
    """periodisches Rauschen, Spektrum 1/f^beta, richtungsabhängig (ax, ay = Streckung), Band lo..hi"""
    f = np.fft.fft2(rng.standard_normal((N, N)))
    ky, kx = np.meshgrid(np.fft.fftfreq(N) * N, np.fft.fftfreq(N) * N, indexing="ij")
    k = np.hypot(kx * ax, ky * ay)
    k[0, 0] = 1
    f *= k ** -beta * (k >= lo) * (k <= hi)
    f[0, 0] = 0
    return norm(np.fft.ifft2(f).real)


def warp(a, dx, dy):
    y, x = np.mgrid[0:N, 0:N]
    return a[(y + dy).astype(int) % N, (x + dx).astype(int) % N]


def strokes(n, length, width, angle=None, curl=0.5, val=(120, 255)):
    im = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = rng.uniform(0, N, 2)
        a = rng.uniform(0, 2 * math.pi) if angle is None else rng.normal(angle, 0.12)
        pts = [(x, y)]
        for _ in range(5):
            a += rng.normal(0, curl)
            x += math.cos(a) * length / 5
            y += math.sin(a) * length / 5
            pts.append((x, y))
        v = int(rng.uniform(*val))
        for ox in (-N, 0, N):
            for oy in (-N, 0, N):
                q = [(px + ox, py + oy) for px, py in pts]
                if max(p[0] for p in q) < 0 or min(p[0] for p in q) > N or max(p[1] for p in q) < 0 or min(p[1] for p in q) > N:
                    continue
                d.line(q, fill=v, width=width)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(0.7)), float) / 255


def save(name, tone, height, mask=None):
    m = np.zeros((N, N)) if mask is None else mask
    a = np.stack([np.clip(x, 0, 1) for x in (tone, height, m)], -1)
    Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(OUT, name + ".png"), optimize=True)
    print(name)


def felt():
    f1, f2 = strokes(9000, 70, 2), strokes(5000, 45, 3)
    lump = noise(1.7, hi=40)
    save("felt", 0.55 + 0.25 * lump + 0.22 * f1 - 0.06 * f2, 0.45 * lump + 0.4 * f1 + 0.25 * f2, f1)


def weave():
    y, x = np.mgrid[0:N, 0:N] / N * 2 * math.pi
    j = (noise(1.4, hi=60) - 0.5) * 1.5
    k = 40
    u, v = np.sin(x * k + j), np.sin(y * k + j[::-1])
    over = np.sin(x * k / 2 + j) * np.sin(y * k / 2 + j[::-1]) > 0
    h = np.where(over, np.abs(u) ** 0.7, np.abs(v) ** 0.7 * 0.85)
    fib = strokes(6000, 40, 1)
    lump = noise(1.7, hi=24)
    save("weave", 0.45 + 0.3 * h + 0.22 * lump + 0.1 * fib, 0.65 * h + 0.25 * lump + 0.15 * fib, fib)


def knit():
    y, x = np.mgrid[0:N, 0:N] / N
    cols, rows = 16, 22
    fx = (x * cols) % 1 - 0.5
    ph = (y * rows + np.abs(fx) * 1.5) % 1
    h = np.sin(ph * math.pi) ** 0.6 * np.clip(1.15 - (np.abs(np.abs(fx) - 0.25) * 4) ** 2, 0, 1)
    fib = strokes(6000, 30, 1)
    lump = noise(1.6, hi=20)
    save("knit", 0.5 + 0.35 * h + 0.12 * lump + 0.08 * fib, 0.8 * h + 0.1 * fib + 0.1 * lump, fib)


def wood():
    w = (noise(1.8, ax=1.0, ay=4.0, hi=30) - 0.5) * 150
    grain = warp(noise(0.9, ax=1.0, ay=22.0), w, 0)
    fine = warp(noise(0.5, ax=1.0, ay=40.0, lo=20), w, 0)
    gouge = norm(noise(1.3, ax=1.0, ay=6.0, lo=3, hi=60)) ** 2.2
    crack = np.clip((0.16 - grain) * 7, 0, 1)
    save("wood", 0.38 + 0.42 * grain + 0.2 * fine - 0.3 * crack + 0.08 * gouge,
         0.5 * grain + 0.2 * fine + 0.35 * gouge - 0.4 * crack + 0.15, gouge)


def bark():
    w = (noise(1.7, ax=1.0, ay=2.0, hi=20) - 0.5) * 190
    r = warp(noise(1.1, ax=1.0, ay=7.0, lo=3, hi=90), w, 0)
    ridge = 1 - np.abs(r * 2 - 1)
    plates = norm(noise(1.2, ax=1.4, ay=1.0, lo=4, hi=40))
    fine = noise(0.6, ax=1.0, ay=5.0, lo=30)
    h = 0.65 * ridge ** 0.6 + 0.2 * plates + 0.15 * fine
    save("bark", 0.3 + 0.55 * h + 0.1 * fine, h, norm(noise(1.9, hi=12)))


def stone():
    big, mid, fine = noise(1.9, hi=10), noise(1.5, lo=6, hi=80), noise(0.7, lo=40)
    pits = np.clip((0.2 - noise(1.0, lo=20, hi=120)) * 6, 0, 1)
    save("stone", 0.5 + 0.22 * big + 0.2 * mid + 0.12 * fine - 0.25 * pits, 0.45 * mid + 0.3 * fine + 0.25 * big - 0.4 * pits + 0.15,
         norm(noise(1.9, hi=9)))


def ground():
    big, mid, fine = noise(1.8, hi=10), noise(1.3, lo=6, hi=90), noise(0.6, lo=50)
    leaf = strokes(1500, 26, 7, curl=0.15, val=(90, 255))
    twig = strokes(260, 80, 3, curl=0.2)
    save("ground", 0.4 + 0.25 * mid + 0.18 * fine + 0.14 * big + 0.12 * leaf + 0.15 * twig,
         0.4 * mid + 0.25 * fine + 0.35 * leaf + 0.3 * twig, norm(noise(1.7, hi=14)))


def moss():
    tuft = norm(noise(0.9, lo=18, hi=130))
    blades = strokes(14000, 20, 2, curl=0.25)
    big = noise(1.8, hi=12)
    save("moss", 0.3 + 0.35 * tuft + 0.3 * blades + 0.15 * big, 0.5 * tuft + 0.5 * blades, big)


def carved():
    """geschnitztes, bemaltes Holz/Ton: flache Schnittfacetten + feine Poren"""
    y, x = np.mgrid[0:N, 0:N]
    pts = rng.uniform(0, N, (150, 2))
    best = np.full((N, N), 1e9)
    idx = np.zeros((N, N), int)
    for i, (px, py) in enumerate(pts):
        dx = np.abs(x - px); dx = np.minimum(dx, N - dx)
        dy = np.abs(y - py); dy = np.minimum(dy, N - dy)
        d = dx * dx + dy * dy * 0.45
        m = d < best
        best[m] = d[m]; idx[m] = i
    lvl = rng.uniform(0, 1, 150)[idx]
    cut = 1 - norm(np.sqrt(best))
    fine, big = noise(0.7, ax=1, ay=3, lo=30), noise(1.8, hi=10)
    save("carved", 0.66 + 0.1 * lvl + 0.1 * fine + 0.16 * big, 0.3 * lvl + 0.35 * cut + 0.25 * fine + 0.1 * big, big)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for f in (felt, weave, knit, wood, bark, stone, ground, moss, carved):
        f()
