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
for k in ("t_satz0", "t_kopf0", "t_ausgegrenzt", "t_gehirn", "t_schmerz", "t_rein", "t_raus", "t_spass2", "t_wundert", "t_redet", "t_lob", "t_lachen", "t_hey", "t_weisst", "t_wie", "t_spruch_j", "t_wen"):
    pop(C[k], 880)
# trauriger Klavier-Anfang (Feedback: Anfang trauriger)
def piano(t0, f, dur=2.4, g=.09):
    L = int(dur * SR); x = np.arange(L) / SR
    add(t0, g * (np.sin(2 * np.pi * f * x) + .4 * np.sin(4 * np.pi * f * x) + .15 * np.sin(6 * np.pi * f * x)) * np.exp(-x * 1.6) * np.minimum(1, x * 200))
CH = ((220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (261.6, 329.6, 392.0), (196.0, 246.9, 293.7))
t, k = 0.15, 0
while t < C["t_e1"] - 1.0:
    ch = CH[k % 4]
    piano(t, ch[0] / 2, 3.0, .07)
    for j, f in enumerate(ch): piano(t + j * .28, f, 2.6, .055)
    t += 2.2; k += 1
tone(C["t_fieses"] + .2, 160, 90, .6, .18, .4)
tone(C["t_gefickt"], 180, 90, .8, .15, .5)
whoosh(C["t_tiefer"] - .2, 1.6, .2)
for k in ("t_e1", "t_e2", "t_e3", "t_e4"): tone(C[k], 300, 200, .6, .12, .4)
tone(C["t_kaugummi2"], 300, 200, .3, .15, .15)
tone(C["t_fieser"], 160, 90, .5, .25, .2)
tone(C["t_teil"], 200, 120, 1.0, .15, .6)
for k in range(5): pop(C["t_fuenf"] + k * .1, 900 + k * 80)
tap(C["t_clown"] - .4); tone(C["t_innerlich"], 300, 180, .6, .15, .3)
noise(C["t_arsch"] - .3, .25, .05, 3, .4); tone(C["t_arsch"] - .25, 140, 70, .6, .3, .25)
whoosh(C["t_dunkel"], 1.0, .25); tone(C["t_teil2"], 200, 100, .8, .25, .4)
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
