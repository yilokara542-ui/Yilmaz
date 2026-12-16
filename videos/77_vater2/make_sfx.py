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
tone(.1, 200, 900, 3.6, .05, 3.6)                                   # Ladebalken lädt hoch
tone(C["t_mach"] - .1, 600, 120, .5, .12, .3); noise(C["t_mach"] - .05, .2, .05, 3, .3)   # ABGEBROCHEN
tone(C["t_guckt"], 300, 300, .6, .04, .5)                           # Todesblick
tone(C["t_schwieger"] + .4, 1500, 1500, .4, .04, .3)               # *friert ein*
tap(C["t_bastard1"] - .1)                                           # Finger
tone(C["t_messerq"] - .1, 2500, 1200, .25, .05, .15)                # Messer blitzt
noise(C["t_esstisch"], 1.8, .05, 1, .06)                            # Messer schärfen
whoosh(C["t_zieht"])                                                # Schüssel weg
tone(C["t_tasse"] - .4, 900, 900, .1, .06, .05)                     # Tasse
noise(C["t_handsch"] - .2, .4, .1, 3, .15)                          # Schrank auf
tone(C["t_boxer"] - .1, 160, 80, .8, .12, .5)                       # Boom BOXER
pop(C["t_kind"], 900); pop(C["t_geliebt"], 1100)                    # Herz
tone(C["t_schluessel"], 2400, 2600, .3, .05, .2)                    # Schlüssel klimpert
noise(C["t_garage"], .7, .2, 4, .15)                                # Garagentor
pop(C["t_17"], 800); pop(C["t_17"] + .05, 1000)                     # 17
sting(C["t_shout"] - .05, .4)                                       # Schrei
tone(C["t_schaufel"], 140, 70, 1.2, .12, .8)                        # Schaufel – Endgegner
# Kamera-Zooms/Wackeln/Blitze bewusst OHNE eigene Geräusche (Feedback Video 54)
out = out/max(1e-6, np.max(np.abs(out)))*.5
with wave.open(os.path.join(HERE, "assets/sfx_bed.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok", T)
