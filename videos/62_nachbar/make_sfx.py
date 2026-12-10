#!/usr/bin/env python3
"""assets/sfx_bed.wav – Format D: keine Musik, nur sehr dezente Effekte."""
import json, wave, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, "assets/cues.json")))
SR = 44100; T = C["TOTAL"]; n = int(SR*T); rng = np.random.default_rng(3); out = np.zeros(n)
def add(t0, s):
    i0 = int(t0*SR); i1 = min(n, i0+len(s))
    if 0 <= i0 < n: out[i0:i1] += s[:i1-i0]
def lp(x, k): return np.convolve(x, np.ones(k)/k, mode="same")
def env(L, a, d): x = np.arange(L)/SR; return np.minimum(1, x/max(a, 1e-4))*np.exp(-x/d)
def tone(t0, f0, f1, dur, g, dec=.1):
    L = int(dur*SR); f = np.linspace(f0, f1, L); add(t0, g*np.sin(2*np.pi*np.cumsum(f)/SR)*env(L, .003, dec))
def noise(t0, dur, dec, k, g): L = int(dur*SR); add(t0, g*env(L, .002, dec)*lp(rng.standard_normal(L), k))
def pop(t0, f=900, g=.08): tone(t0, f, f*1.4, .08, g, .03)
def whoosh(t0, dur=.35, g=.18): L = int(dur*SR); x = np.arange(L)/L; add(t0, g*np.sin(np.pi*x)**2*lp(rng.standard_normal(L), 10))
def splash(t0):
    noise(t0, .5, .18, 3, .5); tone(t0, 600, 200, .25, .15, .08)
    for k in range(5): tone(t0+.05+k*.05, 1400-k*150, 900, .06, .06, .03)
def tap(t0): noise(t0, .05, .01, 2, .35); tone(t0, 220, 160, .08, .2, .03)
def sting(t0, g=.35):
    L = int(1.2*SR); x = np.arange(L)/SR
    add(t0, g*(np.sin(2*np.pi*55*x) + .5*np.sin(2*np.pi*82*x))*np.exp(-x*2.5)); noise(t0, .2, .05, 4, g*.6)
# Leitfaden 9: Effekte nur bei bestimmten Ereignissen, nie rhythmisch
def brr(t0, dur, g=.06):   # Bohrer-Surren (Ereignis: Bohren im Bild)
    L = int(dur * SR); x = np.arange(L) / SR; e = np.minimum(1, np.minimum(x, dur - x) / .08)
    add(t0, g * e * (np.sign(np.sin(2 * np.pi * 180 * x)) * .5 + lp(rng.standard_normal(L), 3)) * (1 + .3 * np.sin(2 * np.pi * 22 * x)))
brr(.1, C["t_fette"] - .4)                                        # Hook: Bohrer
brr(C["t_e1"] + .1, 1.4, .05)                                     # Bohrmaschine Erstens
tone(C["t_dezibel"], 500, 900, .3, .12, .15)                      # Riser vor Zahl / Ding
for k in ("t_e1", "t_e2", "t_e3"): tone(C[k], 600, 900, .25, .12, .15)   # Ding
noise(C["t_gas"], .5, .2, 6, .12)                                 # Motorrad-Gas
for k in range(3): noise(C["t_loch"] - .1 + k * .02, .04, .01, 2, .15)
noise(C["t_zwoelf"], .2, .05, 3, .25)                             # Stempel 12
tap(C["t_duebel"] + .75)                                          # Dübel fällt
tone(C["t_teil"], 200, 120, 1.0, .12, .6)                         # Boom (Head Fake)
noise(C["t_verboten"] - .2, .2, .05, 3, .22)                     # Stempel verboten
whoosh(C["t_lauch"] - .4); tap(C["t_lauch"] - .1)                 # Finger
tone(C["t_fette"], 160, 90, .45, .12, .2); tone(C["t_fette"] + .12, 140, 100, .3, .08, .15)   # Bauch-Wabbel
tone(C["t_trick"] - .1, 900, 1400, .3, .1, .2)                    # Ding Glühbirne
sting(C["t_shout"] - .05, .4)                                     # Schrei-Boom
whoosh(C["t_bastard3"] - .4); tap(C["t_bastard3"] - .1)           # Finger
brr(C["t_sonst"], C["TOTAL"] - C["t_sonst"] - .1)                 # Loop: Bohrer wie am Anfang
# Kamera-Zooms/Wackeln/Blitze bewusst OHNE eigene Geräusche (Feedback Video 54)
out = out/max(1e-6, np.max(np.abs(out)))*.5
with wave.open(os.path.join(HERE, "assets/sfx_bed.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok", T)
