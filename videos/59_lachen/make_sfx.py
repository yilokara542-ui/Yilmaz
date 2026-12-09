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
for k in ("t_witze", "t_verstanden", "t_durch1", "t_witzig", "t_dazu", "t_lautesten", "t_lustig2", "t_anderen", "t_band", "t_echtes", "t_gespielt", "t_verbindet", "t_hormone", "t_hey", "t_weisst", "t_wie", "t_worueber"):
    pop(C[k], 880)
def chuckle(t0, g=.1, n=4, f=300):
    for k in range(n): tone(t0 + k * .13, f, f * .8, .1, g, .06)
chuckle(C["t_witze"] + .2); chuckle(C["t_lachst0"] + .1, .12, 5, 360)
for k in range(6): tone(C["t_glueck"] + k * .05, 1200 + k * 150, 1600 + k * 150, .08, .06, .04)
tap(C["t_depp"] - .3); tone(C["t_depp"], 400, 200, .5, .2, .2)
whoosh(C["t_je"] + .6, 2.6, .14)
for k in ("t_e1", "t_e2", "t_e3", "t_e4"): tone(C[k], 300, 200, .6, .12, .4)
for k in range(5): pop(C["t_forscher"] + .3 + k * .15, 800 + k * 50)
noise(C["t_fuenfte"] - .1, .2, .05, 3, .3)
chuckle(C["t_nachpl"], .1, 4, 700); tone(C["t_papagei2"], 300, 200, .3, .15, .15)
chuckle(C["t_band"] + .2, .08, 6, 330)
tone(C["t_teil"], 200, 120, 1.0, .15, .6)
noise(C["t_zwei"] - .1, .25, .05, 3, .3); tap(C["t_clown"] - .4)
chuckle(C["t_und_l"] + .1, .1, 5, 380)
noise(C["t_lappen"] - .4, .25, .05, 3, .4); tone(C["t_lappen"] - .35, 140, 70, .6, .3, .25)
whoosh(C["t_dunkel"], 1.4, .2); tone(C["t_teil2"], 200, 100, .8, .25, .4)
# Kamera-Zooms/Wackeln/Blitze bewusst OHNE eigene Geräusche (Feedback Video 54)
# sehr leiser Klangteppich (Viral-Learning 11d.12, Test)
import numpy as _np
_x = _np.arange(n)/SR
out += .012*(_np.sin(2*_np.pi*110*_x) + .6*_np.sin(2*_np.pi*164.8*_x) + .4*_np.sin(2*_np.pi*220*_x))*(.6+.4*_np.sin(2*_np.pi*.1*_x))
def sting(t0, g=.35):
    L = int(1.2*SR); x = np.arange(L)/SR
    add(t0, g*(np.sin(2*np.pi*55*x) + .5*np.sin(2*np.pi*82*x))*np.exp(-x*2.5)); noise(t0, .2, .05, 4, g*.6)
out = out/max(1e-6, np.max(np.abs(out)))*.5
with wave.open(os.path.join(HERE, "assets/sfx_bed.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok", T)
