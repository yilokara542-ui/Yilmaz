"""Folge 1 THE ESCAPE: Schnitt, Untertitel, Bildtexte, Ton.  bvenv/bin/python scripts/f1_schnitt.py [--entwurf] [--nur-ton]
Sprachstücke werden nur in gemessenen Atempausen getrennt; Untertitel kommen aus den Wortzeiten derselben Aufnahme."""
import importlib.util
import json
import math
import os
import re
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
AS, K3, PI, F1 = (os.path.join(ROOT, "assets", x) for x in ("", "k3d_e01", "pilot", "k3d_f1"))
draft = "--entwurf" in sys.argv
FPS, SR = 30, 48000
OUT = os.path.join(ROOT, "renders", "k3d_f1")
spec = importlib.util.spec_from_file_location("s", os.path.join(ROOT, "stories/k3d_f1.py")); ST = importlib.util.module_from_spec(spec); spec.loader.exec_module(ST)
N = {s["id"]: s["frames"] for s in ST.SHOTS}
ROU, BLENDE, KARTE = 248, 11, 104
ORDER = ["roulette", "a_uhr", "b_dorf"] + [s["id"] for s in ST.SHOTS][1:] + ["karte"]
N.update(roulette=ROU - BLENDE, b_dorf=105, karte=KARTE)
N.update(c_fenster=180, i_laden=90, j_weben=128, k_sprung=40, l_frei=98, n_zurueck=142, q_tor=134)   # Schnitt folgt der Stimme: Leerlauf am Ende fällt weg
AB = dict(o_jagd=14)                                         # übersprungene Bilder am Anfang
N["o_jagd"] -= AB["o_jagd"]
START, t = {}, 0
for q in ORDER:
    START[q] = t; t += N[q]
GES = t
at = lambda s, x=0.0: START[s] / FPS + x  # noqa: E731
fr = lambda s, f: (START[s] + f - 1 - AB.get(s, 0)) / FPS  # noqa: E731
K1, K2, K_3 = ST.KLOPF
CD = (.22, 1.20, 2.18)                                     # 3 – 2 – 1 in der angehaltenen Zeit
# (Satzanfang, nächster Satzanfang in der Aufnahme, Filmzeit).  Eine durchgehende Aufnahme; geschnitten wird nur in echten Atempausen
SAETZE = [(.16, 1.656, .25), (1.656, 3.673, 2.0), (3.673, 4.937, 4.55), (4.937, 6.087, 6.0), (6.087, 8.853, at("a_uhr", -.25)), (8.853, 12.752, at("b_dorf", .02)), (12.752, 18.917, at("c_fenster", .25)),
          (18.917, 26.776, at("d_kiste", .20)), (26.776, 30.992, at("f_faden", .22)), (30.992, 32.041, at("g_maske", -.36)), (32.041, 33.394, at("g_maske", .75)), (33.394, 35.246, at("h_fuehlt", .72)), (35.246, 37.141, at("i_laden", -.10)),
          (37.141, 38.836, at("j_weben", -.45)), (38.836, 40.711, at("j_weben", 1.2)), (40.711, 41.972, at("j_weben", 3.1)), (41.972, 42.983, at("k_sprung", -.05)), (42.983, 44.486, at("k_dreht", .0)),
          (44.486, 45.149, at("l_frei", CD[0])), (45.149, 45.991, at("l_frei", CD[1])), (45.991, 46.822, at("l_frei", CD[2])), (46.822, 51.560, at("m_uhr", .0)), (51.560, 56.049, at("n_zurueck", .0)), (56.049, 58.071, at("o_jagd", .0)),
          (58.071, 63.162, at("p_glocke", .0)), (63.162, 67.271, at("q_tor", .25)), (67.271, 73.587, at("r_riss", .08)), (73.587, 78.375, at("t_null", .05)), (78.375, 79.641, fr("t_null", K1) + .32), (79.641, 80.40, fr("t_null", K2) + .32)]
STUECKE = [(a - .07, min(b - .07, 80.32), z - .07) for a, b, z in SAETZE]
ROT, ORA, VIO, BLA, GRU = "#ff2a2a", "#ff8a2a", "#b07cff", "#5a8cff", "#5dff9a"
FARBE = {ROT: "monster widow springt schlag schreit zittern zittert klopft innen null fangen jagt greift genau".split(), ORA: "siebzehn faden fäden berührung notfallkiste glockenseil glockenschlag zerrissen tür tor fensterladen".split(),
         VIO: "niemand labor kammern weiter uhr".split(), GRU: "sanduhr stillsteht still sekunden".split()}


# Sinneinheiten, die die Automatik falsch trennen würde
FEST = [x.split() for x in ("sie gibt dir|genau eine sache|drehst du sie um|steht drei sekunden lang|alles still|auch hier ist es|drei uhr siebzehn|dann streifst du|einen faden|das zittern läuft|von haus zu haus|sie muss dich|nicht sehen|"
        "aber sie spannt|schon neue fäden|du drehst|die sanduhr um|nur die turmuhr nicht|sie läuft zum|ersten mal weiter|dann ist|die sanduhr leer|und jeder faden|hinter dir|zittert auf einmal|im dorf führt sie|zum turm|aber sie greift|nicht an|"
        "die fäden sollten|dich nie fangen|sie sollten|diese tür zuhalten|und dein glockenschlag|hat sie zerrissen|jetzt weiß sie|genau wo du bist|das labor hat|zwanzig kammern|eins kommt|heute nacht frei").split("|")]
nackt = lambda w: re.sub(r"[^a-zäöüß]", "", w.lower())  # noqa: E731


def worte():
    d = json.load(open(os.path.join(F1, "words3.json"), encoding="utf-8"))["words"]; o, tag = [], False
    for w in d:
        if w["text"].startswith("["):
            tag = True
        if not tag:
            o.append((w["text"], w["start"], w["end"]))
        if w["text"].endswith("]"):
            tag = False
    return o


def untertitel():
    """höchstens vier Wörter, Trennung an Satzzeichen, kein einzelnes Restwort"""
    W, U = worte(), []
    for a, b, z in STUECKE:
        ws = [(t, s - a + z, e - a + z) for t, s, e in W if a <= s < b]; g = []
        if " ".join(w[0] for w in ws) in ("The Widow.", "Drei.", "Zwei.", "Eins."):    # steht groß im Bild
            continue
        fest = 0
        for j, w in enumerate(ws):
            if fest:
                fest -= 1; continue
            v = [] if g else max((q for q in FEST if [nackt(x[0]) for x in ws[j:j + len(q)]] == q), key=len, default=[])
            if v:
                U.append(ws[j:j + len(v)]); fest = len(v) - 1; continue
            g.append(w); satz = w[0][-1] in ".!?:"; rest = 0
            for x in ws[j + 1:]:
                rest += 1
                if x[0][-1] in ".!?:,":
                    break
            komma = w[0][-1] == "," and not (len(g) == 1 and rest == 1)
            if satz or komma or len(g) == 4 or (len(g) == 3 and rest == 2) or (len(g) == 2 and rest == 3 and len(re.sub(r"\W", "", w[0])) > 3):
                U.append(g); g = []
        if g:
            U.append(g)
    E = []
    for i, g in enumerate(U):
        nx = U[i + 1][0][1] if i + 1 < len(U) else 1e9
        E.append((" ".join(w[0] for w in g).strip(",.").replace(":", ""), g[0][1], min(nx, g[-1][2] + .28)))
    return E


FONT = os.path.join(ROOT, "assets/fonts/Anton-Regular.ttf")


def zeile(teile, px, rand=7):
    """[(Text, Farbe)] -> RGBA mit Kontur und weichem Schatten"""
    f = ImageFont.truetype(FONT, px); sp = f.getlength(" ") * 1.15; b = [f.getlength(t) for t, _ in teile]; W = int(sum(b) + sp * (len(b) - 1)) + 80; H = int(px * 1.75)
    im = Image.new("RGBA", (W, H)); sh = Image.new("L", (W, H)); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh); x = 40
    for (t, c), w in zip(teile, b):
        e.text((x, H / 2 + 5), t, font=f, fill=235, anchor="lm", stroke_width=rand + 4, stroke_fill=235); d.text((x, H / 2), t, font=f, fill=c, anchor="lm", stroke_width=rand, stroke_fill="#08070a"); x += w + sp
    a = np.array(im).astype(np.float32) / 255; s = cv2.GaussianBlur(np.array(sh).astype(np.float32) / 255, (0, 0), 9) * .75
    al = a[..., 3] + s * (1 - a[..., 3]); return np.dstack([a[..., :3] * a[..., 3:4], al])


def male(img, rgba, cx, cy, sk=1.0, al=1.0):
    if draft:
        sk, cx, cy = sk * .5, cx * .5, cy * .5
    if sk != 1:
        rgba = cv2.resize(rgba, None, fx=sk, fy=sk, interpolation=cv2.INTER_AREA if sk < 1 else cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]; x, y = int(cx - w / 2), int(cy - h / 2); H, W = img.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    q = rgba[y0 - y:y1 - y, x0 - x:x1 - x]; a = q[..., 3:4] * al; reg = img[y0:y1, x0:x1]
    img[y0:y1, x0:x1] = np.clip(reg * (1 - a) + q[..., :3] * al * 255, 0, 255).astype(np.uint8)


def farbig(s):
    o, n = [], 0
    for w in s.split():
        k = re.sub(r"[^a-zäöüß]", "", w.lower()); c = next((c for c, l in FARBE.items() if k in l), None)
        if c and n and not (o and o[-1][0] == w.upper().strip(",.")):
            c = None
        n += c is not None; o.append((w.upper().strip(",."), c or "#ffffff"))
    return o


_c = {}


def text(s, px=84, farbe=None):
    if (s, px) not in _c:
        z = zeile(farbe or farbig(s), px)
        if z.shape[1] > 900:
            z = zeile(farbe or farbig(s), int(px * 900 / z.shape[1]))
        _c[s, px] = z
    return _c[s, px]


BILDTEXT = [  # (Teile, Größe, y, von, bis, Art)
    ([("MONSTER WORLD", "#ffffff"), ("FOLGE 1", ROT)], 50, 215, at("a_uhr", .25), at("b_dorf", 2.9), "blende"),
    ([("WELCHER", "#ffffff"), ("GEGENSTAND?", GRU)], 96, 250, at("d_kiste", .08), fr("d_kiste", ST.REEL_STOP), "pop"),
    ([("SANDUHR", GRU)], 150, 250, fr("d_kiste", ST.REEL_STOP) + .05, at("e_sanduhr", 1.0), "schlag"),
    ([("3 SEKUNDEN. NUR EINMAL.", "#ffffff")], 60, 385, fr("d_kiste", ST.REEL_STOP) + .45, at("e_sanduhr", 1.0), "pop"),
    ([("3", "#ffd27a")], 330, 400, at("l_frei", CD[0]), at("l_frei", CD[1] - .06), "schlag"), ([("2", "#ffd27a")], 330, 400, at("l_frei", CD[1]), at("l_frei", CD[2] - .06), "schlag"), ([("1", ROT)], 330, 400, at("l_frei", CD[2]), at("l_frei", 3.2), "schlag"),
    ([("WER KLOPFT?", ROT)], 170, 800, at("karte", .35), at("karte", 3.3), "schlag"), ([("FOLGE 2: THE MISSING ROOM", "#ffffff")], 74, 985, at("karte", .95), at("karte", 3.3), "pop")]


# ------------------------------------------------------------------ Ton
def filt(x, lo, hi):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X * (1 / (1 + (lo / np.maximum(q, 1)) ** 6)) ** .5 * (1 / (1 + (q / hi) ** 6)) ** .5, len(x))


norm = lambda x: x / (np.abs(x).max() + 1e-9)  # noqa: E731
_d = {}


def datei(p, mono=True):
    if p not in _d:
        _d[p] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1" if mono else "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    return _d[p]


def ton(wav):
    n = int(GES / FPS * SR); fx, bg, vo = np.zeros((n, 2)), np.zeros((n, 2)), np.zeros(n); r = np.random.default_rng(317)

    def add(x, z, g=1.0, pan=0.0, ziel=None, ein=.003, aus=.02):
        z = max(0, z); i = int(z * SR); x = x[:max(0, n - i)].copy(); k = min(len(x), int(ein * SR)); j = min(len(x), int(aus * SR))
        if not len(x):
            return
        x[:k] *= np.linspace(0, 1, k); x[len(x) - j:] *= np.linspace(1, 0, j); m = fx if ziel is None else ziel
        m[i:i + len(x), 0] += x * g * math.sqrt((1 - pan) / 2) * 1.35; m[i:i + len(x), 1] += x * g * math.sqrt((1 + pan) / 2) * 1.35
    S = lambda name, a=0.0, d=99.0: norm(datei(f"{K3 if os.path.exists(f'{K3}/{name}') else PI}/{name}"))[int(a * SR):int((a + d) * SR)]  # noqa: E731
    c_ = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731

    def bass(z, g=1.0, f0=85, f1=30, d=1.5):
        c = c_(d); q = f1 + (f0 - f1) * np.exp(-c * 10); add(np.tanh(np.sin(2 * np.pi * np.cumsum(q) / SR) * np.exp(-c * 2.6) * 2.2) + .3 * filt(r.standard_normal(len(c)), 40, 500) * np.exp(-c * 14), z, g * .8)

    def saite(z, f=220, g=.4, d=1.2, pan=0.0):                # Faden als gezupfte tiefe Saite
        c = c_(d); add(norm(sum(np.sin(2 * np.pi * f * k * c * (1 + .0006 * k * k) + k) * np.exp(-c * (3.5 + 1.6 * k)) / k for k in range(1, 9))), z, g, pan)

    def riss(z, g=.5, pan=0.0):
        c = c_(.35); add(norm(r.standard_normal(len(c)) * np.exp(-c * 70) + np.sin(2 * np.pi * np.cumsum(900 * np.exp(-c * 9) + 120) / SR) * np.exp(-c * 14)), z, g, pan)

    def glocke(z, g=1.0, d=5.0):
        c = c_(d); add(norm(sum(a * np.sin(2 * np.pi * 172 * k * c + k) * np.exp(-c * z_) for k, a, z_ in ((.5, .7, .5), (1, 1, .7), (1.19, .8, 1.0), (1.5, .5, 1.3), (2, .9, 1.5), (2.52, .4, 2.4), (3.01, .35, 3.2), (4.1, .22, 5))) + .25 * r.standard_normal(len(c)) * np.exp(-c * 50)), z, g)

    def klopf(z, g=1.0):                                    # Faust gegen dicken Stahl
        c = c_(2.4); add(norm(sum(a * np.sin(2 * np.pi * q * c) * np.exp(-c * z_) for q, a, z_ in ((41, 1.2, 5), (73, 1, 5), (131, .7, 7), (223, .5, 8), (391, .35, 10), (677, .2, 14))) + .5 * filt(r.standard_normal(len(c)), 60, 1800) * np.exp(-c * 32)), z, g); bass(z, g * .8, 70, 26, 1.8)

    def herz(z, g=.8):
        for dz, q in ((0, 1), (.19, .7)):
            c = c_(.28); add(np.sin(2 * np.pi * np.cumsum(38 + 40 * np.exp(-c * 30)) / SR) * np.exp(-c * 15), z + dz, g * q)

    def wusch(z, d=.6, g=.5, lo=200, hi=3000, pan=0.0):
        k = int(d * SR); q = np.arange(k) / k; add(norm(filt(r.standard_normal(k), lo, hi)) * np.sin(np.pi * q ** .7) ** 2, z, g, pan)
    tick = lambda z, g=.8: add(norm(datei(f"{K3}/tick.wav")), z, g)  # noqa: E731

    def beine(z, d, g=.5, pan=0.0, a=0.0):
        add(S("sfx_legs.mp3", a, d), z, g, pan, aus=.12)

    def schritte(z, d, g=.35, a=0.0):
        add(S("sfx_snowsteps.mp3", a, d), z, g, aus=.1)
    # Roulette: eigener fertiger Ton
    ro = os.path.join(ROOT, "renders/roulette/k3d_e1", "roulette_fertig.mp4"); ro = ro if os.path.exists(ro) and not draft else ro.replace(".mp4", "_entwurf.mp4")
    q = datei(ro, False).reshape(-1, 2) * .92; duck = np.ones(len(q)); duck[int(.2 * SR):int(3.65 * SR)] = .42; duck[int(4.6 * SR):int(6.75 * SR)] = .5; duck = np.convolve(duck, np.ones(4800) / 4800, "same"); q = q * duck[:, None]; k = min(len(q), n); q[-9000:] *= np.linspace(1, 0, 9000)[:, None]; fx[:k] += q[:k]
    # Grund: Wind und tiefes Brummen, beides reißt in der angehaltenen Zeit ab
    a0, a1 = at("a_uhr", -.4), at("karte"); L = int((a1 - a0) * SR); w = np.resize(norm(datei(f"{PI}/amb_wind.mp3")), L); add(w, a0, .20, 0, bg, .6, .3)
    c = np.arange(L) / SR; dr = np.resize(norm(datei(f"{PI}/music_drone.mp3")), L); u = c / c[-1]; add(dr * (.6 + .5 * u), a0, .30, 0, bg, 1.2, .3); add(norm(filt(r.standard_normal(L), 30, 85)) * (.4 + .6 * u), a0, .20, 0, bg, 1, .3)
    env = np.ones(n)
    for x0, x1, g in ((fr("k_dreht", ST.DREH[1]), at("n_zurueck", .24), .04), (at("i_laden", ST.LADEN[1] / 30 - .55), at("i_laden", ST.LADEN[1] / 30), .15), (at("g_maske", 0), at("g_maske", .33), .12), (fr("t_null", K1) - .7, fr("t_null", K1), .05), (fr("t_null", K_3) - .75, at("karte"), .03), (at("k_sprung", 0), at("k_sprung", .4), .3)):
        env[int(x0 * SR):int(x1 * SR)] = g
    env = np.convolve(env, np.ones(1920) / 1920, "same"); bg *= env[:, None]
    # Szenen
    for f in (1, 14, 27, 40, 53, 66):
        saite(fr("a_uhr", f), 96, .10, .8, .3)
    beine(at("a_uhr", .1), 1.9, .30, .3); saite(at("b_dorf", 2.2), 130, .22, 1.6, -.4); saite(at("b_dorf", 2.9), 98, .20, 1.6, .4)
    z = fr("c_fenster", 110); bass(z, .8, 90, 34, 1.2); add(S("sfx_crack.mp3", 0, .5), z, .35); wusch(fr("c_fenster", 98), .5, .3); wusch(fr("c_fenster", 167), .6, .3); beine(fr("c_fenster", 170), 1.2, .25, .5)
    letzte = 0
    for f in range(2, ST.REEL_STOP + 1):                     # ein Klack je Gegenstand
        k = int(ST.rolle(f))
        if k != letzte:
            letzte = k; tick(fr("d_kiste", f), .35 + .4 * f / ST.REEL_STOP)
    z = fr("d_kiste", ST.REEL_STOP); bass(z, .75, 120, 48, .7); add(S("sfx_scanner.mp3", 0, 1.0), z + .05, .16); c = c_(1.8); add(norm(sum(np.sin(2 * np.pi * q * c) * np.exp(-c * 3) for q in (660, 990, 1320))), z + .06, .16)
    beine(at("e_sanduhr", 1.9), 1.0, .2, -.4); add(norm(filt(r.standard_normal(int(3.4 * SR)), 3500, 9000)), at("e_sanduhr", .3), .035)     # rieselnder Sand
    schritte(at("f_faden", 0), 1.1, .3); saite(fr("f_faden", 35), 262, .6, 1.4)
    for i in range(5):
        saite(fr("f_faden", 40 + 17 * i), (247, 208, 175, 147, 98)[i], .42 + .05 * i, 1.3, .6 * (-1) ** i)
    bass(fr("f_faden", 110), .5, 70, 32, 1.4); beine(fr("f_faden", 112), 1.0, .35, -.4)
    add(S("sfx_sting1.mp3"), fr("g_maske", 11), .5); bass(fr("g_maske", 11), .8); add(S("sfx_crack.mp3", 0, .4), fr("g_maske", 10), .4); add(S("sfx_sigh.mp3"), at("g_maske", .75), .5)
    for f in (22, 64):
        saite(fr("h_fuehlt", f), 116, .35, 1.3, -.4 if f < 40 else .4); bass(fr("h_fuehlt", f), .25, 60, 34, .6)
    beine(at("h_fuehlt", 1.1), 1.2, .22)
    A_, B_ = ST.LADEN
    c = c_(.9); add(norm(filt(r.standard_normal(len(c)), 700, 1500)) * np.sin(2 * np.pi * (5 + 4 * c) * c) ** 8 * .5, at("i_laden", .05), .16); z = fr("i_laden", A_); add(S("sfx_door.mp3", 0, .5), z, .3); bass(z, .35, 150, 70, .35); saite(z, 294, .5, 1.2); wusch(fr("i_laden", B_ - 12), .42, .55)
    z = fr("i_laden", B_); bass(z, 1.15); add(S("sfx_breakout.mp3", 0, 2.2), z, .8); add(S("sfx_crack.mp3", 0, 1.0), z, .8); beine(fr("i_laden", A_ + 3), .9, .5)
    for i, f in enumerate(ST.WEBT):
        saite(fr("j_weben", f + 5), 150 * 2 ** (i / 12), .24 + .03 * i, .9, .6 * (-1) ** i); wusch(fr("j_weben", f - 1), .22, .12 + .02 * i, 900, 6000, .5 * (-1) ** i)
    herz(at("j_weben", 2.4), .5); herz(at("j_weben", 3.3), .7)
    z = fr("k_sprung", 14); bass(z, .8, 110, 40, .8); wusch(z, 1.0, .85, 150, 2600); add(S("sfx_breakout.mp3", .1, 1.0), z, .5, aus=.05)
    z = fr("k_dreht", ST.DREH[0]); wusch(z - .05, .45, .5, 300, 4000); tick(z, .7); add(norm(filt(r.standard_normal(int(.5 * SR)), 3500, 9000)), z, .10)
    z = fr("k_dreht", ST.DREH[1]); fx[int(z * SR):int((z + 4.5) * SR)] *= 0; bass(z, .5, 90, 34, .8); tick(z, 1.0); add(S("sfx_freeze.mp3", 0, 2.0), z, .55); c = c_(2.2); add(norm(sum(np.sin(2 * np.pi * q * c) * np.exp(-c * 2.4) for q in (1244, 1865, 2489))), z, .12)
    for i in range(4):
        herz(at("l_frei", .30 + i * .98), .75)
    schritte(at("l_frei", .1), 3.0, .10, 2.0)
    for i, f in enumerate(ST.TICKS):
        z = fr("m_uhr", f)
        tick(z, 1.1); c = c_(.16); add(np.sin(2 * np.pi * 310 * c) * np.exp(-c * 38), z, .5); bass(z, .10 + .05 * i, 60, 40, .35)
    z = fr("n_zurueck", 8); wusch(z - .3, .5, .6); bass(fr("n_zurueck", 13), 1.2); add(S("sfx_breakout.mp3", 0, 1.4), fr("n_zurueck", 13), .7)
    for i in range(16):
        saite(fr("n_zurueck", 56 + i * 5), 180 + 23 * ((i * 7) % 11), .16 + .012 * i, .8, .8 * math.sin(i * 2.1))
    c = c_(2.9); u = c / c[-1]; add(norm(filt(r.standard_normal(len(c)), 700, 5000)) * u ** 2 * (.6 + .4 * np.sin(2 * np.pi * 24 * c)), fr("n_zurueck", 56), .22); beine(fr("n_zurueck", 74), 1.6, .5); add(S("sfx_sting1.mp3"), fr("n_zurueck", 92), .35)
    add(S("sfx_run.mp3", 0, 2.05), at("o_jagd"), .5, aus=.1); beine(at("o_jagd"), 2.05, .8)
    for f in range(18, 84, 9):
        bass(fr("o_jagd", f), .32, 80, 42, .28)
    z = fr("p_glocke", ST.ZUG + 2); glocke(z, 1.05); glocke(z + .62, .28, 4); bass(z, .5); add(norm(filt(r.standard_normal(int(.3 * SR)), 200, 900)), z - .25, .12)
    for i in range(14):
        saite(z + .12 + i * .06, 330 - 15 * i, .16, .8, .8 * math.sin(i * 1.7))
    beine(fr("p_glocke", ST.ZUG + 12), 2.8, .85, .3); wusch(fr("p_glocke", ST.ZUG + 22), .6, .6); add(S("sfx_crack.mp3", 0, .8), fr("p_glocke", ST.ZUG + 44), .3)
    beine(at("q_tor", .0), 1.6, .5); bass(fr("q_tor", 50), .7); add(S("sfx_sigh.mp3"), fr("q_tor", 86), .75); bass(fr("q_tor", 74), .45, 60, 28, 2)
    for i, f in enumerate(ST.RISSE):
        riss(fr("r_riss", f), .34 + .02 * i, .6 * (-1) ** i); saite(fr("r_riss", f), 330 - 14 * i, .22, .5, .5 * (-1) ** i)
    for f, g in ((36, .5), (60, .65), (82, .85)):
        bass(fr("r_riss", f), g, 90, 36, .9); add(S("sfx_door.mp3", 0, .8), fr("r_riss", f), g * .5)
    z = fr("s_auf", 9); bass(z, 1.1); add(S("sfx_door.mp3"), z, .8); add(S("sfx_breakout.mp3", 0, 1.6), z, .45); beine(fr("s_auf", 26), 1.9, .75, -.4)
    al = filt(datei(f"{K3}/sfx_alarm.mp3"), 60, 750); al = norm(np.concatenate([al, al, al])); k = int((fr("t_null", K_3) - .75 - at("s_auf", .4)) * SR); add(al[:k], at("s_auf", .4), .13, 0, None, .5, .3); schritte(at("t_null", .0), 1.6, .25, 5)
    add(norm(sum(np.sin(2 * np.pi * q * c_(6.2)) for q in (55, 82.5, 58.3))) * np.linspace(0, 1, len(c_(6.2))) ** 1.6, at("t_null", 1.0), .20)
    klopf(fr("t_null", K1), 1.0); klopf(fr("t_null", K2), 1.05); klopf(fr("t_null", K_3), 1.35); add(S("sfx_crack.mp3", 0, .7), fr("t_null", K_3), .5); bass(at("karte", .35), .55, 60, 26, 2.2)
    # Stimme
    quelle = datei(f"{F1}/vo3.mp3"); laut = lambda x: np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); ziel = laut(quelle)  # noqa: E731
    for a, b, z in STUECKE:
        x = quelle[int(max(0, a) * SR):int(b * SR)].copy(); x *= np.clip((ziel / laut(x)) ** .8, .6, 1.8); e = 480; x[:e] *= np.linspace(0, 1, e); x[-e:] *= np.linspace(1, 0, e); i = int(z * SR); x = x[:n - i]; vo[i:i + len(x)] += x
    vo = vo / np.sqrt(np.mean(vo[np.abs(vo) > .01] ** 2)) * .15; vo = np.tanh(vo * 1.25) / 1.1
    h = np.convolve(np.abs(vo), np.ones(7200) / 7200, "same"); du = 1 - .42 * np.clip(h / .05, 0, 1); du[:int(at("a_uhr") * SR)] = 1
    m = bg * du[:, None] + np.tanh(fx * .62) * (.55 + .45 * du)[:, None] + vo[:, None] * 1.25; m[-7200:] *= np.linspace(1, 0, 7200)[:, None]
    roh = m.astype("<f8").tobytes(); kopf = ["-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-"]
    q = subprocess.run(["ffmpeg", "-hide_banner"] + kopf + ["-af", "ebur128", "-f", "null", "-"], input=roh, capture_output=True).stderr.decode(); lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", q)[-1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + kopf + ["-af", f"volume={-14 - lufs:.2f}dB,alimiter=limit=0.8:level=0", "-ar", str(SR), wav], input=roh, check=True)
    print(f"Ton {n / SR:.2f} s, vorher {lufs} LUFS", flush=True)


def bilder(q):
    W, H = (540, 960) if draft else (1080, 1920); e = "_entwurf" if draft else ""
    p = {"roulette": os.path.join(ROOT, f"renders/roulette/k3d_e1/roulette_fertig{e}.mp4"), "b_dorf": os.path.join(ROOT, "renders/stiltest/t4.mp4")}.get(q, os.path.join(OUT, f"{q}{e}.mp4"))
    if not os.path.exists(p):
        raise SystemExit(f"fehlt: {p}")
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = pr.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)


def film():
    W, H = (540, 960) if draft else (1080, 1920)
    for q in ORDER:
        if q == "karte":
            for _ in range(KARTE):
                yield np.zeros((H, W, 3), np.uint8)
            continue
        g = bilder(q)
        if q == "roulette":
            alt = [x.copy() for x in g]
            if len(alt) != ROU:
                raise SystemExit(f"Roulette hat {len(alt)} Bilder, erwartet {ROU}")
            yield from alt[:ROU - BLENDE]
            alt = alt[ROU - BLENDE:]; continue
        k = 0
        for x in g:
            if k < AB.get(q, 0):
                k += 1; continue
            if q == "a_uhr" and k < BLENDE:
                a = (k + 1) / (BLENDE + 1); x = (alt[k] * (1 - a) + x * a).astype(np.uint8)
            if k - AB.get(q, 0) < N[q]:
                yield x
            k += 1
        if k - AB.get(q, 0) < N[q]:
            raise SystemExit(f"{q}: nur {k} von {N[q]} Bildern")


if __name__ == "__main__":
    UT = untertitel(); json.dump(dict(gesamt=GES / FPS, start={k: round(v / FPS, 3) for k, v in START.items()}, untertitel=UT), open(os.path.join(OUT, "schnitt.json"), "w"), ensure_ascii=False, indent=0)
    print(f"Länge {GES / FPS:.2f} s, {len(UT)} Untertitel, längster {max(len(u[0].split()) for u in UT)} Wörter")
    if "--plan" in sys.argv:
        for u in UT:
            print(f"{u[1]:6.2f}-{u[2]:6.2f} {u[0]}")
        sys.exit()
    wav = os.path.join(OUT, "_ton.wav"); ton(wav)
    if "--nur-ton" in sys.argv:
        sys.exit()
    W, H = (540, 960) if draft else (1080, 1920); ziel = os.path.join(OUT, f"folge1{'_entwurf' if draft else ''}.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", ziel], stdin=subprocess.PIPE)
    for f, x in enumerate(film()):
        x = x.copy(); z = f / FPS
        for s, a, b in UT:
            if a <= z < b:
                male(x, text(s), 540, 1510 if z >= at("a_uhr", -.3) else 1095, 1 + .08 * max(0, 1 - (z - a) / .1))
        for teile, px, y, a, b, art in BILDTEXT:
            if a <= z < b:
                u = z - a; al = min(1, u / .25, (b - z) / .25) if art == "blende" else min(1, u / .06, (b - z) / .08); sk = 1 + (.5 * math.exp(-u * 16) if art == "schlag" else .1 * math.exp(-u * 20) if art == "pop" else 0)
                male(x, text("".join(t for t, _ in teile), px, teile), 540, y, sk, max(0, al))
        enc.stdin.write(x.tobytes())
    enc.stdin.close(); enc.wait(); os.remove(wav); print("fertig:", ziel, f + 1, "Bilder")
