#!/usr/bin/env python3
"""Video 86: Geräusche genau auf den Bild-Ereignissen (aus cues.json). Keine Hintergrundmusik."""
import json, wave, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(os.path.join(HERE, "assets/cues.json")))
SR = 44100; T = C["TOTAL"]; n = int(SR * T); rng = np.random.default_rng(3); out = np.zeros(n)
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
def knock1(t, g=.5): noise(t, .08, .022, 2, g); tone(t, 150, 90, .14, g * .8, .045)
def bell(t):
    for k, f in ((0, 784), (.38, 622)):
        for m, a in ((1, .2), (2, .07), (3.01, .04)): tone(t + k, f * m, f * m, .9, a, .32)
def siren(t, d):
    L = int(d * SR); x = np.arange(L) / SR; f = np.where((x * 1.7) % 1 < .5, 440, 587); s_ = np.sin(2 * np.pi * np.cumsum(f) / SR)
    add(t, .11 * (s_ + .3 * np.sign(s_)) * np.minimum(1, x / .15) * np.clip((d - x) / .9, 0, 1))
def grumble(t, d):
    L = int(d * SR); x = np.arange(L) / SR; f = 130 + 45 * np.sin(2 * np.pi * 3.1 * x) + 25 * np.sin(2 * np.pi * 7.3 * x); ph = 2 * np.pi * np.cumsum(f) / SR
    add(t, lp(np.sign(np.sin(ph)), 40) * .2 * (.5 + .5 * np.abs(np.sin(2 * np.pi * 4.2 * x))) * np.minimum(1, x / .05) * np.minimum(1, (d - x) / .1))
def cricket(t):
    for r in range(2):
        for k in range(4): tone(t + r * .5 + k * .05, 4300, 4300, .035, .06, .02)
def bird(t):
    for k in range(4): tone(t + k * .17, 2600 + 300 * (k % 2), 3500, .11, .07, .05)
def howl(t):
    L = int(1.0 * SR); x = np.arange(L) / SR; f = 420 + 330 * np.minimum(1, x / .3) - 200 * np.clip((x - .6) / .4, 0, 1) + 8 * np.sin(2 * np.pi * 6 * x); ph = 2 * np.pi * np.cumsum(f) / SR
    add(t, .13 * (np.sin(ph) + .3 * np.sin(2 * ph)) * np.minimum(1, x / .1) * np.clip((1 - x) / .25, 0, 1))
def cry(t):
    for r in range(3):
        L = int(.42 * SR); x = np.arange(L) / SR; f = 520 + 160 * np.sin(np.pi * x / .42) + 18 * np.sin(2 * np.pi * 9 * x); ph = 2 * np.pi * np.cumsum(f) / SR
        add(t + r * .52, .08 * (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * np.sin(np.pi * x / .42) ** .6)
def strum(t):
    for k, f in enumerate((196, 247, 294, 392)): tone(t + k * .02, f, f, .5, .08, .18)
def squeak(t):
    L = int(.8 * SR); x = np.arange(L) / SR; f = 700 + 700 * x / .8 + 90 * np.sin(2 * np.pi * 13 * x); add(t, .09 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * x / .8) ** .5 * (.6 + .4 * np.sin(2 * np.pi * 27 * x)))
def scream(t):
    L = int(.75 * SR); x = np.arange(L) / SR; f = 620 + 420 * np.minimum(1, x / .12) + 30 * np.sin(2 * np.pi * 11 * x) - 250 * np.clip((x - .5) / .25, 0, 1); ph = 2 * np.pi * np.cumsum(f) / SR
    add(t, .08 * (np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph)) * np.minimum(1, x / .03) * np.clip((.75 - x) / .15, 0, 1))
def bark(t): tone(t, 520, 240, .13, .3, .06); noise(t, .1, .03, 3, .35)
def vacuum(t, d):
    L = int(d * SR); x = np.arange(L) / SR; ev = np.minimum(1, x / .2) * np.minimum(1, (d - x) / .08)
    add(t, ev * (.05 * np.sign(np.sin(2 * np.pi * 118 * x)) + .05 * np.sin(2 * np.pi * (590 + 25 * np.sin(2 * np.pi * 1.6 * x)) * x) + .22 * lp(rng.standard_normal(L), 4)))
def tada(t):
    for k, (f, o_) in enumerate(((523, 0), (659, 0), (784, 0), (659, .16), (784, .16), (1047, .16))): tone(t + o_, f, f, .5 if o_ else .12, .07, .3 if o_ else .06)
def laugh(t):
    for k in range(5): tone(t + k * .13, 620 - k * 25, 430 - k * 20, .1, .09, .05)
def sneeze(t):
    L = int(.33 * SR); x = np.arange(L) / SR; add(t, .1 * (x / .33) ** 2 * lp(rng.standard_normal(L), 3) * 2.5); noise(t + .36, .4, .12, 2, .7); tone(t + .36, 700, 250, .2, .2, .07)
def shower(t, d):
    L = int(d * SR); x = np.arange(L) / SR; add(t, .13 * lp(rng.standard_normal(L), 2) * np.minimum(1, x / .08) * np.minimum(1, (d - x) / .08))
def cheer(t):
    L = int(1.0 * SR); x = np.arange(L) / SR; v = sum(np.sin(2 * np.pi * np.cumsum(f + 60 * np.sin(2 * np.pi * (3 + k) * x)) / SR) for k, f in enumerate((420, 530, 640, 760))); add(t, .035 * v * np.sin(np.pi * x)); add(t, .16 * lp(rng.standard_normal(L), 4) * np.sin(np.pi * x))
def choir(t):
    for f in (523, 659, 784, 1047):
        L = int(.9 * SR); x = np.arange(L) / SR; add(t, .035 * np.sin(2 * np.pi * f * x + .4 * np.sin(2 * np.pi * 5 * x)) * np.sin(np.pi * x / .9))
def rim(t): thud(t, .3); thud(t + .14, .3); noise(t + .3, .5, .2, 1, .14)
def wind(t, d=.9, g=.12, k_=14):
    L = int(d * SR); x = np.arange(L) / SR; add(t, g * lp(rng.standard_normal(L), k_) * np.sin(np.pi * x / d) * (1 + .5 * np.sin(2 * np.pi * 3 * x)) * 2)
def clang(t): [tone(t, f, f, .5, .06, .16) for f in (1180, 1720, 2630, 3310)]
def sad(t): tone(t, 392, 370, .28, .12, .3); tone(t + .28, 330, 262, .5, .12, .4)
def motor(t, d, f0=62, g=.05):
    L = int(d * SR); x = np.arange(L) / SR; f = f0 + 6 * np.sin(2 * np.pi * 2.3 * x); ph = 2 * np.pi * np.cumsum(f) / SR
    add(t, g * (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * np.minimum(1, x / .06) * np.minimum(1, (d - x) / .06))
def tractor(t, d):
    k = 0
    while k * .085 < d: tone(t + k * .085, 95, 60, .07, .2, .03); k += 1
def tires(t):
    L = int(.4 * SR); x = np.arange(L) / SR; add(t, .05 * np.sin(2 * np.pi * (1250 + 220 * np.sin(2 * np.pi * 31 * x)) * x) * np.sin(np.pi * x / .4)); noise(t, .35, .2, 2, .12)
def honk(t): [tone(t + o, f, f, .16, .1, .4) for o in (0, .22) for f in (392, 494)]
def moo(t):
    L = int(.8 * SR); x = np.arange(L) / SR; f = 175 - 45 * x + 7 * np.sin(2 * np.pi * 6 * x); ph = 2 * np.pi * np.cumsum(f) / SR; add(t, .12 * (np.sin(ph) + .6 * np.sin(2 * ph) + .35 * np.sin(3 * ph)) * np.sin(np.pi * x / .8) ** .6)
def monkey(t): [tone(t + k * .13, 480 + 60 * k, 820 + 60 * k, .09, .1, .05) for k in range(5)]
def whale(t):
    L = int(1.1 * SR); x = np.arange(L) / SR; f = 210 + 160 * np.sin(np.pi * x / 1.1) ** 2; add(t, .13 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * x / 1.1))
def ufo(t):
    L = int(1.0 * SR); x = np.arange(L) / SR; add(t, .07 * np.sin(2 * np.pi * np.cumsum(620 + 190 * np.sin(2 * np.pi * 7 * x)) / SR) * np.sin(np.pi * x))
for c in C["q"]:
    t, k, g = c["t"], c["n"], c.get("g")
    if k == "knock": knock1(t, g or .5)
    elif k == "thud": thud(t, g or .5)
    elif k == "boom": sting(t, .28)
    elif k == "pop": pop(t, 900, .09)
    elif k == "ding": ding(t)
    elif k == "tick": tone(t, 2000, 1800, .03, .09, .012)
    elif k == "click": tap(t) if not g else noise(t, .03, .008, 2, .16)
    elif k == "dingdong": bell(t)
    elif k == "door": creak(t); thud(t + .25, .3)
    elif k == "step": steps(t, 1, .1, .2)
    elif k == "coins": coins(t)
    elif k == "whoosh": whoosh(t)
    elif k == "siren": siren(t, c["d"])
    elif k == "grumble": grumble(t, c["d"])
    elif k == "cricket": cricket(t)
    elif k == "bird": bird(t)
    elif k == "squeak": squeak(t)
    elif k == "laugh": laugh(t)
    elif k == "engine": motor(t, c["d"])
    elif k == "tractor": tractor(t, c["d"])
    elif k == "rumble": motor(t, c["d"], 48, .06); noise(t, c["d"], 1.0, 9, .3)
    elif k == "tires": tires(t)
    elif k == "honk": honk(t)
    elif k == "moo": moo(t)
    elif k == "monkey": monkey(t)
    elif k == "jungle": bird(t); tone(t + .5, 1700, 2300, .12, .05, .06)
    elif k == "whale": whale(t)
    elif k == "ufo": ufo(t)
    elif k == "crash": noise(t, .4, .12, 2, .8); clang(t)
    elif k == "sneeze": sneeze(t)
    elif k == "shower": shower(t, c["d"])
    elif k == "cheer": cheer(t)
    elif k == "choir": choir(t)
    elif k == "rim": rim(t)
    elif k == "wind": wind(t)
    elif k == "wave": wind(t, 1.5, .12, 5)
    elif k == "clang": clang(t)
    elif k == "sad": sad(t)
    elif k == "rattle": [tone(t + j * .06, 1500 + 250 * (j % 3), 1300, .03, .07, .012) for j in range(int(c["d"] / .06))]
    elif k == "boing": boing(t, .7)
    elif k == "boing2": boing2(t)
    elif k == "plopp": plopp(t)
    elif k == "scream": scream(t)
    elif k == "bark": bark(t)
    elif k == "vacuum": vacuum(t, c["d"])
    elif k == "tada": tada(t)
    elif k == "creak": creak(t); noise(t + .1, .3, .12, 3, .08)
    elif k == "sting": sting(t, .24)
    elif k == "scrape": noise(t, .07, .02, 2, .25); tone(t, 2600, 2100, .05, .06, .02)
    elif k == "sniff": noise(t, .22, .12, 2, .2)
    elif k == "spray": noise(t, .35, .15, 1, .12)
    elif k == "beep": beep(t)
    elif k == "shutter": tap(t); tap(t + .07)
    elif k == "howl": howl(t)
    elif k == "cry": cry(t)
    elif k == "strum": strum(t)
    elif k == "splat": noise(t, .16, .05, 5, .7); tone(t, 300, 120, .1, .2, .04)
    elif k == "ring": [tone(t + j * .045, 1350 if j % 2 else 1050, 1350 if j % 2 else 1050, .045, .07, .05) for j in range(12)]
    elif k == "down": tone(t, 400, 50, .6, .16, .3)
    else: raise SystemExit("unbekannt: " + k)
for i, a, b in json.load(open(os.path.join(HERE, "assets/scenes.json")))[1:]: whoosh(max(0, a - .08), .18, .07)
out = np.tanh(out * 1.1); out = (out / max(1e-6, np.abs(out).max()) * .85 * 32767).astype(np.int16)
w = wave.open(os.path.join(HERE, "assets/sfx_bed.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close(); print("ok", T)
