"""MONSTER ROULETTE für eine Folge: Auswahl lesen, rendern, Texte, Ton, Übergang in die Geschichte, Kontrolle.  Ein Befehl:

  bvenv/bin/python scripts/roulette.py --series k3d --episode 1 --story stories/k3d_e01.json --weiter renders/stiltest/t4.mp4 [--entwurf] [--ohne-render]

1. Ziehung: gespeicherte Auswahl der Folge (gibt es noch keine, wird einmal echt gezogen und gespeichert).
2. Prüfung: Monster der Geschichte = gezogenes Monster, sonst Abbruch.
3. Bild: scripts/render_shots.py mit stories/roulette.py (Cache: Unverändertes wird nicht neu gerechnet).
4. Texte (nacheinander), Ton (aus derselben Kamerafahrt berechnet, deshalb synchron), Übergang.
Ergebnis: renders/roulette/<serie>_e<folge>/roulette_fertig.mp4 (nur Einstieg) und vorschau.mp4 (mit Beginn der Geschichte), auswahl.json
"""
import json
import math
import os
import re
import subprocess
import sys
import zlib

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
from hc import roulette as RO  # noqa: E402

A = sys.argv[1:]
opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d  # noqa: E731
SERIE, FOLGE = opt("--series", "k3d"), int(opt("--episode", 1))
draft = "--entwurf" in A
S, H, B, E, FPS, SR = RO.STOPP, RO.SCHLAG, RO.BRUCH, RO.ENDE, RO.FPS, 48000
K3, PI = os.path.join(ROOT, "assets", "k3d_e01"), os.path.join(ROOT, "assets", "pilot")


# ------------------------------------------------------------------ Texte
class Texte:
    ROT, WEISS = (226, 22, 16), (236, 228, 214)

    def __init__(self, w, h, name):
        self.w, self.h, self.k = w, h, w / 1080
        rng = np.random.default_rng(5)
        n = cv2.resize(rng.random((h // 14, w // 14), dtype=np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * .55 + cv2.resize(rng.random((h // 5, w // 5), dtype=np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * .45
        self.rost = np.clip((n - .16) / .09, 0, 1)            # abgenutzte Farbe
        t = name.upper().split()
        vor, haupt = ((" ".join(t[:-1]), t[-1]) if len(t) > 1 else ("", t[0]))
        W, R_ = self.WEISS, self.ROT
        # (von, bis, Zeilen[(Text, Breite max, Höhe max, Farbe)], Mitte y, Art)
        self.plan = [(4, 47, [("WELCHES MONSTER", 760, 118, W), ("WIRD AUSGEWÄHLT?", 800, 150, R_)], 1385, "ruhig"),
                     (54, 126, [("MONSTER", 700, 150, W), ("ROULETTE", 800, 200, R_)], 1385, "fahrt"),
                     (S + 3, S + 33, [("AUSGEWÄHLT", 800, 230, R_)], 1400, "schlag"),
                     (S + 39, B, ([(vor, 420, 92, W)] if vor else []) + [(haupt, 820, 280, R_)], 1400, "name")]
        self.bild = [self._setze(z) for _, _, z, _, _ in self.plan]

    def _setze(self, zeilen):
        lay = []
        for txt, bw, bh, col in zeilen:
            g = 40
            while True:
                f = ImageFont.truetype(os.path.join(ROOT, "assets/fonts/Anton-Regular.ttf"), g + 4)
                b = f.getbbox(txt)
                if b[2] - b[0] > bw * self.k or b[3] - b[1] > bh * self.k:
                    break
                g += 4
            f = ImageFont.truetype(os.path.join(ROOT, "assets/fonts/Anton-Regular.ttf"), g); lay.append((txt, f, f.getbbox(txt), col))
        gap = int(26 * self.k); hoch = sum(b[3] - b[1] for _, _, b, _ in lay) + gap * (len(lay) - 1)
        rand = int(90 * self.k); br = self.w; Ht = hoch + 2 * rand
        rgb, al = Image.new("RGB", (br, Ht)), Image.new("L", (br, Ht)); y = rand
        for txt, f, b, col in lay:
            x = (br - (b[2] - b[0])) // 2 - b[0]
            ImageDraw.Draw(rgb).rectangle((0, y - gap // 2, br, y + b[3] - b[1] + gap // 2), fill=col)
            ImageDraw.Draw(al).text((x, y - b[1]), txt, font=f, fill=255); y += b[3] - b[1] + gap
        a = np.asarray(al, np.float32) / 255
        c = np.asarray(rgb, np.float32) / 255 * np.linspace(1.08, .74, Ht, dtype=np.float32)[:, None, None]
        a2 = a * (.18 + .82 * self.rost[:Ht, :br])
        blur = lambda q: np.asarray(al.filter(ImageFilter.GaussianBlur(q * self.k)), np.float32) / 255  # noqa: E731
        return c, a2, np.clip(blur(7) * 1.5 + blur(26) * .9, 0, 1), blur(34)

    def zeichne(self, im, f):
        for (f0, f1, _, cy, art), (c, a, sch, gl) in zip(self.plan, self.bild):
            if not f0 <= f < f1:
                continue
            t, rest = f - f0, f1 - f
            r = np.random.default_rng(f)
            hart = art in ("schlag", "name")
            s = 1 + (1.1 if hart else .16) * math.exp(-t / (1.5 if hart else 2.5)) + .0009 * t
            op = min(1, (t + 1) / (2 if hart else 5)) * min(1, rest / (2 if art != "ruhig" else 4))
            jx = jy = 0.0
            if art == "fahrt":
                v = min(1, RO.tempo(P, f) / .9); jx, jy = r.normal(0, 6 * v), r.normal(0, 3.5 * v)
            elif hart:
                q = math.exp(-t / 5) * 14 + (5 if f >= H and (f - H) % 7 < 3 else 0); jx, jy = r.normal(0, q), r.normal(0, q)
            if art == "ruhig" and t in (9, 10, 21):
                op *= .35                                     # Flackern wie eine kaputte Leuchtschrift
            hh, ww = a.shape
            M = np.float32([[s, 0, ww / 2 * (1 - s) + jx * self.k], [0, s, cy * self.k - hh / 2 * s + jy * self.k]])
            w = lambda x: cv2.warpAffine(x, M, (self.w, self.h), flags=cv2.INTER_LINEAR)  # noqa: E731
            sm_, gm, am, cm = w(sch)[..., None], w(gl)[..., None], w(a)[..., None], w(c)
            im = im * (1 - .72 * op * sm_) + np.array((.55, .02, .01), np.float32) * gm * op * (.55 + .12 * math.sin(f * .9))
            im = im * (1 - am * op) + cm * am * op
        return np.clip(im, 0, 1)


def texte(quelle, ziel, name):
    w, h = (540, 960) if draft else (1080, 1920)
    T = Texte(w, h, name)
    ein = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", quelle, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    aus = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", ziel], stdin=subprocess.PIPE)
    f = 0
    while True:
        d = ein.stdout.read(w * h * 3)
        if len(d) < w * h * 3:
            break
        f += 1
        im = np.frombuffer(d, np.uint8).reshape(h, w, 3)
        if any(a <= f < b for a, b, *_ in T.plan):
            im = (T.zeichne(im.astype(np.float32) / 255, f) * 255 + .5).astype(np.uint8)
        aus.stdin.write(im.tobytes())
    aus.stdin.close(); aus.wait(); ein.wait()
    if f != E:
        raise SystemExit(f"Bildzahl {f} statt {E}")


# ------------------------------------------------------------------ Ton
def filt(x, lo, hi):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (1 / (1 + (lo / np.maximum(q, 1)) ** 4)) * (1 / (1 + (q / hi) ** 4)), len(x))


def norm(x, p=1.0):
    return x / (np.abs(x).max() + 1e-9) * p


def datei(p):
    b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return norm(np.frombuffer(b, np.float32).astype(np.float64))


def monsterlaut(e, key, dauer=1.6):
    """eigener Laut je Monster, aus der Lautbeschreibung der Datenbank: Klicken, Atmen, Metall, Grollen, Stimme"""
    r = np.random.default_rng(zlib.crc32(key.encode())); n = int(dauer * SR); t = np.arange(n) / SR
    txt = (e.get("sound", "") + " " + e.get("name", "")).lower(); g = re.search(r"(\d+[.,]?\d*)\s*m", e.get("groesse", "2 m")); gr = float(g.group(1).replace(",", ".")) if g else 2.0
    hat = lambda *w: any(x in txt for x in w)  # noqa: E731
    out = np.zeros(n); hk = np.minimum(1, t / .08) * np.minimum(1, (dauer - t) / .3)
    f0 = 95 / max(.8, gr) * r.uniform(.85, 1.2)
    ph = 2 * np.pi * np.cumsum(f0 * (1 + .25 * np.sin(2 * np.pi * r.uniform(.6, 1.3) * t + r.uniform(0, 6)) + .04 * np.repeat(r.standard_normal(n // 400 + 1), 400)[:n])) / SR
    out += (np.sign(np.sin(ph)) * .4 + np.sin(ph * 2.01) * .3 + np.sin(ph * .5)) * (.6 + .4 * np.sin(2 * np.pi * r.uniform(17, 31) * t)) * (.8 if hat("brumm", "rausch", "tief", "atem eines", "boden", "glocke", "gurgel") else .4)
    out = filt(out, 30, 900)
    if hat("atm", "atem", "seufz", "schluchz", "flüster", "ausatmen", "zisch", "stimm", "summ", "kicher"):
        a = filt(r.standard_normal(n), r.uniform(350, 900), r.uniform(1800, 4200)); out += norm(a) * (.5 + .5 * np.sin(2 * np.pi * r.uniform(.7, 1.6) * t - 1.4)) ** 2 * .9
    if hat("klick", "knack", "ticker", "klack", "tropf", "schab", "piep", "raschel", "knarz"):
        c = np.zeros(n)
        for q in np.cumsum(r.exponential(.07, 60)):
            i = int(q * SR)
            if i + 900 < n:
                c[i:i + 900] += r.standard_normal(900) * np.exp(-np.arange(900) / r.uniform(40, 220)) * r.uniform(.4, 1)
        out += norm(filt(c, 900, 7500)) * .9
    if hat("metall", "klirr", "servo", "hydraul", "kette", "helm", "platten", "schwert"):
        for f_ in r.uniform(420, 3100, 7):
            out += np.sin(2 * np.pi * f_ * t) * np.exp(-t * r.uniform(2, 7)) * .16
    if hat("krächz", "flügel"):
        out += norm(filt(np.sign(np.sin(2 * np.pi * np.cumsum(620 - 260 * t / dauer + 40 * r.standard_normal(n)) / SR)), 500, 3800)) * (np.sin(2 * np.pi * 2.4 * t) > .1) * .6
    return norm(out * hk)


LAUTE = {"widow": [("sfx_legs.mp3", 0, 1.5), ("sfx_sigh.mp3", .75, 1.6)], "laughing_man": [("../pilot/sfx_giggle.mp3", 0, 1.0)]}   # vorhandene Aufnahmen gehen vor


def ton(p, db, laenge, wav, musik_ab):
    n = int((laenge + .5) * SR); m = np.zeros((n, 2)); r = np.random.default_rng(p["reel_seed"] % 2 ** 32)
    T = lambda f: (f - 1) / FPS  # noqa: E731

    def add(x, at, g, pan=0.0):
        i = int(at * SR); x = x[:max(0, n - i)]
        m[i:i + len(x), 0] += x * g * math.sqrt((1 - pan) / 2) * 1.2; m[i:i + len(x), 1] += x * g * math.sqrt((1 + pan) / 2) * 1.2
    ts = T(S); nt = int(ts * SR); t = np.arange(nt) / SR; u = np.clip((t - T(RO.START)) / (ts - T(RO.START)), 0, 1)
    # Industrie-Atmosphäre und Brummen
    lab = datei(f"{K3}/amb_lab.mp3"); add(lab[:nt] * np.minimum(1, t / .15), 0, .55)
    brumm = filt(r.standard_normal(nt), 28, 110); add(norm(brumm) * (.6 + .4 * u), 0, .42); add(np.sin(2 * np.pi * 49 * t) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * t)) * np.minimum(1, t / .3), 0, .14)
    add(norm(filt(np.concatenate([np.exp(-np.arange(SR) / SR * 5) * r.standard_normal(SR)]), 30, 260)), 0, .8)                       # Schlag zum Start: Licht an
    # steigende Spannung: Ton und Rauschen ziehen mit der Kamera hoch und reißen beim Stopp ab
    f_ = 70 * 2 ** (2.6 * u ** 1.8); ph = 2 * np.pi * np.cumsum(f_) / SR
    add((np.sin(ph) + .5 * np.sin(ph * 1.503) + .35 * np.sin(ph * 2.02)) * u ** 1.6 * (.75 + .25 * np.sin(2 * np.pi * np.cumsum(4 + 16 * u) / SR)), 0, .30)
    hiss = r.standard_normal(nt); a, b = norm(filt(hiss, 300, 1500)), norm(filt(hiss, 1500, 7000)); add((a * (1 - u) + b * u) * u ** 2.2, 0, .8)
    # ein Whoosh je Kammer, genau wenn sie an der Kamera vorbeizieht
    for i in range(p["stopp"] + 1):
        x = RO.slot_x(i); f = next((q for q in range(2, S + 1) if RO.cam_x(p, q) >= x > RO.cam_x(p, q - 1)), None)
        if not f or f < 24:
            continue
        v = RO.tempo(p, f) / .95; d = .42 - .26 * v; k = int(d * SR); q = np.arange(k) / k
        w = norm(filt(r.standard_normal(k + 2000), 180 + 500 * v, 900 + 3200 * v)[1000:1000 + k]) * np.sin(np.pi * q ** .8) ** 2
        for hälfte, pan in ((q < .5, .55), (q >= .5, -.55)):
            add(w * hälfte, max(0, T(f) - d / 2), .34 + .75 * v, pan)
        if f < 95:                                           # Geräusche aus den Kammern, solange man sie hören kann
            add(monsterlaut(db.get(p["reihe"][i], {}), p["reihe"][i], 1.0), T(f) - .25, .20)
    m[nt:] = 0; m[max(0, nt - 200):nt] *= np.linspace(1, 0, 200)[:, None]                                                              # plötzlicher Sound-Stopp
    # Stopp: metallischer Schlag, drei Zehntel Leere, dann tiefer Bass und Alarm
    c = np.arange(SR) / SR; add(norm(sum(np.sin(2 * np.pi * q * c) * np.exp(-c * z) for q, z in ((83, 9), (211, 14), (467, 17), (905, 24))) + r.standard_normal(SR) * np.exp(-c * 60)), ts, 1.25); add(np.tanh(np.sin(2 * np.pi * np.cumsum(45 + 60 * np.exp(-c * 14)) / SR) * 2) * np.exp(-c * 5), ts, .8)

    def bass(at, g, f0=78, f1=29, d=1.7):
        c = np.arange(int(d * SR)) / SR; fr = f1 + (f0 - f1) * np.exp(-c * 9); x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-c * 2.3); add(np.tanh(x * 2.2) + .25 * filt(r.standard_normal(len(c)), 40, 400) * np.exp(-c * 12), at, g)
    al = datei(f"{K3}/sfx_alarm.mp3"); k = int((T(B) - T(S + 9)) * SR); al = al[:k] * np.minimum(1, np.arange(min(k, len(al))) / 900); al[-6000:] *= np.linspace(1, 0, 6000); add(al, T(S + 9), .42)
    k = int((laenge - ts) * SR); add(norm(filt(r.standard_normal(k), 26, 90)) * np.minimum(1, np.arange(k) / SR / .6), ts + .25, .42)
    bass(T(S + 39), 1.0); add(datei(f"{PI}/sfx_sting1.mp3"), T(S + 39), .34)                                                            # Name: kräftiger Bass
    # Laut des gezogenen Monsters
    laute = [(datei(os.path.join(K3, q)), at, g) for q, at, g in LAUTE.get(p["monster"], [])]
    e = monsterlaut(db[p["monster"]], p["monster"], 1.9)
    for x, at, g in laute or [(e, 0, .55)]:
        add(x[:int(1.9 * SR)], T(S + 14) + at, g * .55)
    add(e, T(S + 60), .30)
    for q in (H, H + 7, H + 14):                               # Schläge an die Scheibe, Risse
        bass(T(q), .62, 120, 45, .5); add(datei(f"{K3}/sfx_crack.mp3")[:int(.5 * SR)], T(q), .5)
    add(datei(f"{K3}/sfx_shatter.mp3"), T(B), .85); bass(T(B), .95, 95, 27, 1.6); add(e * .8, T(B) + .05, .5)
    st = norm(filt(r.standard_normal(int(1.3 * SR)), 500, 6000)); q = np.arange(len(st)) / len(st); add(st * np.sin(np.pi * q ** .6) ** 2, T(B + 4), .32)   # Dampf
    w = datei(f"{PI}/amb_wind.mp3")[:n - int(musik_ab * SR)]; add(w * np.minimum(1, np.arange(len(w)) / SR / .9), musik_ab, .5)
    m = np.tanh(m * .9); m = m[:int(laenge * SR)]; m[-9600:] *= np.linspace(1, 0, 9600)[:, None]
    roh = m.astype("<f8").tobytes(); kopf = ["-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-"]                                      # feste Verstärkung: Dynamik (Stille -> Schlag) bleibt erhalten
    q = subprocess.run(["ffmpeg", "-hide_banner"] + kopf + ["-af", "ebur128", "-f", "null", "-"], input=roh, capture_output=True).stderr.decode()
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", q)[-1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + kopf + ["-af", f"volume={-14 - lufs:.2f}dB,alimiter=limit=0.8:level=0", wav], input=roh, check=True)


if __name__ == "__main__":
    P = RO.plan(SERIE, FOLGE); DBM = RO.monster_db()
    if opt("--story"):
        RO.pruefe_story(P, opt("--story"))
    D = os.path.join(ROOT, "renders", "roulette", f"{SERIE}_e{FOLGE}"); os.makedirs(D, exist_ok=True)
    json.dump({k: v for k, v in P.items() if k != "hinten"}, open(os.path.join(D, "auswahl.json"), "w"), ensure_ascii=False, indent=1)
    print(f"Folge {FOLGE}: {P['name']} in Kammer-Platz {P['stopp'] + 1} von {len(P['reihe'])} (Pool {P['pool']})", flush=True)
    s = "_entwurf" if draft else ""
    if "--ohne-render" not in A:
        subprocess.run([sys.executable, os.path.join(ROOT, "scripts/render_shots.py"), os.path.join(ROOT, "stories/roulette.py"), "roulette"] + (["--draft"] if draft else []), env={**os.environ, "ROULETTE": f"{SERIE}:{FOLGE}"}, check=True)
    j = lambda x: os.path.join(D, x)  # noqa: E731
    texte(j(f"roulette{s}.mp4"), j(f"_text{s}.mp4"), P["name"])
    w = opt("--weiter"); BL = 11 / FPS                         # Nebel der Kammer blendet in den Nebel der Geschichte
    l2 = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", w]).decode().strip().strip(",")) if w else 0
    ges = E / FPS + (l2 - BL if w else 0)
    ton(P, DBM, ges, j("_ton.wav"), E / FPS - .8)
    enc = ["-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", j(f"_text{s}.mp4"), "-i", j("_ton.wav"), "-map", "0:v", "-map", "1:a", "-t", f"{E / FPS:.3f}"] + enc + [j(f"roulette_fertig{s}.mp4")], check=True)
    if w:
        g = "540:960" if draft else "1080:1920"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", j(f"_text{s}.mp4"), "-i", w, "-i", j("_ton.wav"), "-filter_complex",
                        f"[0:v]fps=30,settb=AVTB,format=yuv420p,setsar=1[a];[1:v]scale={g},fps=30,settb=AVTB,format=yuv420p,setsar=1[b];[a][b]xfade=transition=fade:duration={BL:.4f}:offset={E / FPS - BL:.4f}[v]",
                        "-map", "[v]", "-map", "2:a"] + enc + [j(f"vorschau{s}.mp4")], check=True)
    for x in (f"_text{s}.mp4", "_ton.wav"):
        os.remove(j(x))
    print("fertig:", D, f"{ges:.2f} s", flush=True)
