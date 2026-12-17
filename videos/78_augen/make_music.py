#!/usr/bin/env python3
"""assets/music.wav – eigene, ruhige Hintergrundmusik (Leitfaden 9: ~9 dB unter der Stimme, am Ende ausblenden).
Am–F–C–G, 88 BPM: weiche Flächen + gezupftes Arpeggio + leiser Bass. Pegel wird per ffmpeg-loudnorm auf (Stimme − 9 LU) gesetzt."""
import json, os, re, subprocess, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, "assets/cues.json")))
SR = 44100; T = C["TOTAL"]; n = int(SR * T); out = np.zeros(n)
BPM = 88; beat = 60 / BPM; bar = 4 * beat
f = lambda m: 440 * 2 ** ((m - 69) / 12)
CH = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]   # Am F C G
def add(t0, s):
    i0 = int(t0 * SR); i1 = min(n, i0 + len(s))
    if i0 < n: out[i0:i1] += s[:i1 - i0]
t = 0.0; k = 0
while t < T:
    ch = CH[k % 4]; L = int(bar * SR); x = np.arange(L) / SR
    env = np.minimum(1, x / .4) * np.minimum(1, (bar - x) / .4)
    pad = sum(np.sin(2 * np.pi * f(m) * x) + .3 * np.sin(2 * np.pi * f(m) * 2.003 * x) for m in ch) * env * .08
    add(t, pad)
    bass = np.sin(2 * np.pi * f(ch[0] - 12) * x) * env * .12; add(t, bass)
    for j in range(8):   # Achtel-Arpeggio
        m = (ch + (ch[0] + 12,))[[0, 1, 2, 3, 2, 1, 2, 3][j]] + 12
        Lp = int(.5 * SR); xp = np.arange(Lp) / SR
        add(t + j * beat / 2, .06 * np.sin(2 * np.pi * f(m) * xp) * np.exp(-xp * 7) * np.minimum(1, xp / .005))
    t += bar; k += 1
fade = np.ones(n); fl = int(2.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); fade[:int(.5 * SR)] = np.linspace(0, 1, int(.5 * SR)); out *= fade
_d = np.ones(n); _a, _b = int((C["t_also"] - .3) * SR), int((C["t_shout"] - .1) * SR)   # beim Flüstern leiser
_d[_a:_b] = .45; _d = np.convolve(_d, np.ones(int(.2 * SR)) / int(.2 * SR), mode="same"); out *= _d
out = out / np.max(np.abs(out)) * .8
tmp = os.path.join(HERE, "assets/_music_raw.wav")
with wave.open(tmp, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
def lufs(p):
    r = subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
vo = lufs(os.path.join(HERE, "assets/voiceover.mp3")); target = vo - 9
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", f"loudnorm=I={target}:TP=-6:LRA=11:linear=true", "-ar", "44100", os.path.join(HERE, "assets/music.wav")], check=True)
os.remove(tmp)
print("Stimme", vo, "LUFS → Musik", round(lufs(os.path.join(HERE, "assets/music.wav")), 1), "LUFS")
