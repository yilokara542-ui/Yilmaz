"""Wortzeiten ohne Anbieterdaten: Satzteile an den echten Pausen verankern, Wörter darin nach Silben verteilen und an Lautstärketäler ziehen.
python studio/wortzeiten.py AUFNAHME.mp3 TEXTE.txt   (eine Zeile je gesprochenem Abschnitt zwischen zwei Pausen) -> AUFNAHME.json"""
import sys, json, re, subprocess, numpy as np
SR = 16000; f = sys.argv[1]; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); T = [l.strip() for l in open(sys.argv[2]) if l.strip()]
n = 160; r = np.sqrt(np.convolve(np.pad(x ** 2, 240), np.ones(480) / 480, 'same')[240:-240])[::n]; g = np.percentile(r, 90) * .045
def teile(p):
    s, out, i = r < g, [], 0
    while i < len(s):
        if s[i]: i += 1; continue
        j = i
        while j < len(s) and not s[j:j + int(p * 100)].all(): j += 1
        if j - i > 12: out.append((i / 100, j / 100))
        i = j + 1
    return out
for p in np.arange(.60, .14, -.01):                                     # kürzeste Pause, bei der die Zahl der Abschnitte passt
    A = teile(p)
    if len(A) >= len(T): break
if len(A) != len(T): print(len(A), 'Abschnitte statt', len(T), A); sys.exit(1)
silben = lambda w: max(1, len(re.findall(r'[aeiouyäöüó]+', w.lower()))) + .09 * len(w); o = []
for (a, b), t in zip(A, T):
    w = t.split(); c = np.cumsum([0] + [silben(q) for q in w]); gr = a + (b - a) * c / c[-1]
    for i in range(1, len(w)): k = int(gr[i] * 100); u = r[max(0, k - 7):k + 8]; gr[i] = (max(0, k - 7) + int(np.argmin(u))) / 100
    o += [[q, round(float(gr[i]), 3), round(float(gr[i + 1]), 3)] for i, q in enumerate(w)]
json.dump(o, open(f.rsplit('.', 1)[0] + '.json', 'w'), ensure_ascii=False); [print(f'{a:6.2f}-{b:6.2f} {t}') for (a, b), t in zip(A, T)]
