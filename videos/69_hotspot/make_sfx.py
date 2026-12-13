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
pop(.1, 700)                                                      # Sprechblase
pop(C["t_jeden"] - .1, 800)                                       # Kalender
tone(C["t_machst"] - .1, 900, 1300, .15, .07, .08)                # Schalter AN
tone(C["t_fuenf"], 900, 200, 1.2, .08, .9)                        # Daten laufen leer
noise(C["t_leer"] - .1, .2, .05, 3, .3)                           # Stempel
tone(C["t_amende"] + .1, 200, 120, .8, .12, .5)                   # Boom WARUM
tone(C["t_verbindet"] - .1, 1200, 1600, .2, .07, .1)              # verbunden-Pling
pop(C["t_hd"] - .1, 900); pop(C["t_zwei"] - .1, 700)
tone(C["t_akku"] - .1, 500, 300, .4, .1, .2)                      # Akku-Warnung
tone(C["t_sie"] - .2, 600, 400, .3, .08, .15)                     # Benachrichtigung
tone(C["t_null"] - .1, 300, 120, .6, .14, .4)                     # Wah 0 GB
noise(C["t_wlan"] - .1, .2, .05, 3, .3)                           # Stempel
tone(C["t_aber"], 160, 90, 1.0, .12, .6)                          # Boom „krank“
pop(C["t_story"] - .1, 1000)                                      # Story-Pop
noise(C["t_wixxer"] - .1, .2, .05, 3, .3)                         # Stempel
tone(C["t_du2"] - .05, 200, 110, .8, .14, .5)                     # Boom DU
sting(C["t_shout"] - .05, .4)                                     # Schrei
whoosh(C["t_bastard2"] - .4); tap(C["t_bastard2"] - .1)           # Finger
# Kamera-Zooms/Wackeln/Blitze bewusst OHNE eigene Geräusche (Feedback Video 54)
out = out/max(1e-6, np.max(np.abs(out)))*.5
with wave.open(os.path.join(HERE, "assets/sfx_bed.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok", T)
