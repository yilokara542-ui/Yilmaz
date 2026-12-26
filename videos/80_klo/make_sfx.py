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
# Video 80: Geräusche nur bei Ereignissen (Story-Sounddesign), keine Musik
def knock(t0, n=3, g=.55):
    for k in range(n): noise(t0 + k * .22, .07, .02, 2, g); tone(t0 + k * .22, 140, 90, .12, g * .7, .04)
def tick(t0, t1, step=.09):
    t = t0
    while t < t1: tone(t, 2400, 2200, .02, .05, .01); t += step
def meow(t0): tone(t0, 600, 1100, .25, .12, .2); tone(t0 + .22, 1100, 520, .35, .12, .2)
def boing(t0, dur=1.6):
    L = int(dur * SR); x = np.arange(L) / SR; f = 220 + 120 * np.sin(2 * np.pi * 7 * x)
    add(t0, .14 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 1.2))
def plopp(t0): tone(t0, 260, 900, .09, .35, .05); splash(t0 + .06)
def flush(t0): noise(t0, 1.6, .8, 6, .45); noise(t0 + .2, 1.2, .5, 2, .15); tone(t0 + 1.0, 300, 120, .5, .08, .2)
def thud(t0, g=.6): tone(t0, 90, 50, .35, g, .12); noise(t0, .15, .05, 6, g * .6)
def creak(t0): tone(t0, 180, 320, .4, .07, .3)
def steps(t0, n=4, step=.18, g=.18):
    for k in range(n): tap(t0 + k * step) if g >= .3 else (noise(t0 + k * step, .05, .015, 3, g), tone(t0 + k * step, 180, 140, .06, g * .6, .02))
pop(.3, 1100, .05); tick(C["t_t"] + .1, C["t_lg"] - .2)
noise(C["t_lg"] + .4, .9, .5, 1, .05)                                   # Kribbeln
steps(C["t_sp"], 4); knock(C["t_sp"] + .7)                              # Kevin kommt, klopft
pop(C["t_d1"] - .05, 900, .07)                                          # Sprechblase
steps(C["t_l_in"], 4)                                                   # Lena kommt
steps(C["t_cat"] - .2, 5, .16, .1); meow(C["t_cat"] + .8)               # Katze
whoosh(C["t_steh"] + .05, .3, .2); boing(C["t_pud"] + .5)               # aufstehen, Pudding
whoosh(C["t_fly"] + .1, 1.6, .12)                                       # Zeitlupe
plopp(C["t_plopp"])                                                     # PLOPP
flush(C["t_flush"])                                                     # Spülung
creak(C["t_door"] + .05); thud(C["t_fall"] + .4)                        # Tür auf, Aufprall
for k, t0 in enumerate((C["t_over"] + .2, C["t_over"] + 1.0, C["t_over"] + 1.7)): pop(t0 + .4, 700 + k * 150, .08)
thud(C["t_zu"] + .67, .7)                                               # Tür knallt
whoosh(C["t_later"] - .05, .4, .2); tick(C["t_later"] + .1, C["t_fin"] - .2, .12)
knock(C["t_fin"] + .3, 4, .6)                                           # jetzt klopfst du
# Kamera-Zooms/Wackeln/Blitze bewusst OHNE eigene Geräusche (Feedback Video 54)
out = out/max(1e-6, np.max(np.abs(out)))*.5
with wave.open(os.path.join(HERE, "assets/sfx_bed.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok", T)
