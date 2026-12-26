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
# Video 81: Geräusche nur bei Ereignissen (Story-Sounddesign), keine Musik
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
def beep(t0): tone(t0, 1800, 1800, .09, .12, .05)
def ding(t0): tone(t0, 1320, 1320, .6, .14, .35); tone(t0 + .12, 990, 990, .7, .12, .4)
def rattle(t0, dur): noise(t0, dur, dur, 2, .06)
def coins(t0):
    for k in range(3): tone(t0 + k * .09, 2600 - k * 200, 2400, .12, .08, .06)
def engine(t0, dur, g=.07, f=70):
    L = int(dur * SR); x = np.arange(L) / SR
    add(t0, g * np.sin(2 * np.pi * (f + 8 * np.sin(2 * np.pi * 3 * x)) * x) * np.minimum(1, x / .2) * np.minimum(1, (dur - x) / .3 + .01))
def door(t0): thud(t0, .35); noise(t0 + .02, .08, .03, 3, .12)
def ring(t0, n=2):
    for k in range(n): tone(t0 + k * .5, 1400, 1400, .3, .08, .25); tone(t0 + k * .5 + .02, 1800, 1800, .28, .05, .25)
def boing2(t0): tone(t0, 300, 900, .25, .12, .2)
# Video 82: Auto, Türen, Schritte, Telefon, Überraschung, Cartoon-Effekte
steps(.05, 6, .14, .14); engine(.1, C["t_prob"] - .2, .05)
engine(C["t_aberirgend"] + .2, 2.0, .08, 90)
steps(C["t_prob"] + .1, 10, .25, .1); door(C["t_gleich"] - .4)
for k in range(3): pop(C["t_gleich"] + k * .85, 1200, .06)
door(C["t_gleich"] + 3.0); engine(C["t_gleich"] + 3.1, 1.3, .1, 110); whoosh(C["t_gleich"] + 3.6, .5, .2)
boing2(C["t_mom"] + .5)
engine(C["t_nach"] - .1, C["t_geschm"] - C["t_nach"], .05)
for t0 in (C["t_dino"], C["t_ball"], C["t_fig"], C["t_foto"] + .2): pop(t0, 900, .08)
tone(C["t_ohnein"] + .1, 700, 200, .6, .1, .4)
for k in range(3): whoosh(C["t_such"] + .3 + k * .9, .25, .15)
ring(C["t_weg"] - .9, 2)
sting(C["t_heute"], .25)
tone(C["t_hund"] + 2.6, 600, 1200, .3, .1, .2)
engine(C["t_klar"] - .1, .8, .06, 60); door(C["t_klar"] + .5)
steps(C["t_weil"], 14, .22, .1)
steps(C["t_kid"] - .3, 5, .12, .12); tone(C["t_kid"] + .9, 500, 1500, .2, .06, .1)
door(C["t_kdgo"] + .1); engine(C["t_kdgo"] + .3, .9, .1, 120); whoosh(C["t_kdgo"] + .5, .5, .2)
for k in range(5): pop(C["t_fam"] + .2 + k * .6, 1000 + k * 80, .06)
engine(C["t_endl"], C["t_wx"] - C["t_endl"] - .2, .07, 80)
sting(C["t_wx"], .3)
door(C["t_erkl"] - .1); thud(C["t_duhast"], .3)
tone(C["t_warum"] + 1.0, 900, 900, .08, .05, .03)
boing2(C["t_nase_end"] + .1); pop(C["t_nase_end"] + .7, 700, .1); pop(C["t_nase_end"] + .78, 1050, .1)
# Kamera-Zooms/Wackeln/Blitze bewusst OHNE eigene Geräusche (Feedback Video 54)
out = out/max(1e-6, np.max(np.abs(out)))*.5
with wave.open(os.path.join(HERE, "assets/sfx_bed.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok", T)
