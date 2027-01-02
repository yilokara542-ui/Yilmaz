"""Ton-Motor: Drehbuch (Zeilen, Geräusche, Musikabschnitte) -> bau/zeitplan.json + bau/ton.wav.   Aufruf: python studio/ton.py videos/FOLGE"""
import json, os, sys, subprocess, importlib.util, numpy as np, soundfile as sf
ST = os.path.dirname(os.path.abspath(__file__)); F = os.path.abspath(sys.argv[1]); B = F + '/bau'; os.makedirs(B, exist_ok=True); SR = 44100; FPS = 30; rng = np.random.default_rng(7)
sp = importlib.util.spec_from_file_location('drehbuch', F + '/drehbuch.py'); D = importlib.util.module_from_spec(sp); sp.loader.exec_module(D)
def lade(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def tiefer(x, h, fest=1.0):
    f = 2 ** (-h / 12); return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'asetrate={int(SR * f)},aresample={SR},atempo={fest / f:.5f}', '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
def _f(x, h): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X * h(f), len(x))
def tp(x, fc): return _f(x, lambda f: 1 / (1 + (f / fc) ** 4))
def hp(x, fc): return _f(x, lambda f: (f / fc) ** 4 / (1 + (f / fc) ** 4))
def glaetten(x, n): c = np.cumsum(np.concatenate([np.zeros(n // 2 + 1), x, np.zeros(n - n // 2 - 1)])); y = np.zeros(len(x)); m = c[n:] - c[:-n]; y[:len(m)] = m[:len(x)]; return y / n      # schneller gleitender Mittelwert
def norm(x, z=.14): k = x[np.abs(x) > .02]; return x * z / (np.sqrt((k ** 2).mean()) + 1e-9) if len(k) else x
def hk(d, a=.01, r=.1): n = int(round(d * SR)); e = np.ones(n); i, o = int(a * SR), int(r * SR); e[:i] = np.linspace(0, 1, i); e[-o:] *= np.linspace(1, 0, o) ** 2; return e
TONL = [523, 587, 659, 698, 784, 880, 988]
class K:                                                        # berechnete Geräusche
    def pfiff(n=7, d=.16, letzt=.5, ab=0):
        t = TONL[ab:ab + n]; F_ = np.concatenate([np.full(int((letzt if k == len(t) - 1 else d) * SR), f * 2.) for k, f in enumerate(t)]); kk = int(.03 * SR); F_ = np.convolve(np.pad(F_, kk, 'edge'), np.ones(kk) / kk, 'same')[kk:-kk]; m = len(F_); ti = np.arange(m) / SR; F_ = F_ * (1 + .008 * np.sin(2 * np.pi * 6 * ti)); ph = 2 * np.pi * np.cumsum(F_) / SR; return (np.sin(ph) + .08 * np.sin(2 * ph) + hp(rng.normal(0, 1, m), 2500) * .06) * hk(m / SR, .03, .12) * .5
    def hall(x, g=.35):
        y = np.concatenate([x, np.zeros(int(.8 * SR))])
        for k, q in enumerate((.09, .17, .29, .43)): o = int(q * SR); y[o:o + len(x)] += x * g * .62 ** k
        return y
    def wusch(d, f0, f1, g=.5):
        n = int(d * SR); r = rng.normal(0, 1, n); S = 2048; y = np.zeros(n + S); w = np.hanning(S); f = np.fft.rfftfreq(S, 1 / SR)
        for k in range(0, n - S, S // 4): c = f0 * (f1 / f0) ** (k / n); y[k:k + S] += np.fft.irfft(np.fft.rfft(r[k:k + S] * w) * np.exp(-((np.log(f + 1) - np.log(c)) / .5) ** 2), S) * w
        y = y[:n]; return y / (np.abs(y).max() + 1e-9) * g * np.sin(np.pi * np.linspace(0, 1, n) ** .8)
    def wumm(d=.7, f0=130, f1=38, g=.8): ti = np.arange(int(d * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-ti * 14); return (np.sin(2 * np.pi * np.cumsum(f) / SR) + tp(rng.normal(0, 1, len(ti)), 400) * np.exp(-ti * 30) * 1.5) * np.exp(-ti * 5.5) * g
    def klick(f=900, d=.05, g=.3): ti = np.arange(int(d * SR)) / SR; return np.sign(np.sin(2 * np.pi * f * ti)) * np.exp(-ti * 70) * g
    def piep(n, hoch=True): return np.concatenate([K.klick(700 * 2 ** ((k if hoch else -k) / 12), .045, .22) for k in range(n)])
    def schlurf(d=.55): ti = np.arange(int(round(d * SR))) / SR; f = 260 * (5.5 ** (ti / d)); return np.sin(2 * np.pi * np.cumsum(f * (1 + .12 * np.sin(2 * np.pi * 28 * ti))) / SR) * hk(d, .02, .08) * .35
    def reiss(d=.38): n = int(round(d * SR)); ti = np.arange(n) / SR; return hp(rng.normal(0, 1, n), 2200) * (.5 + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(70 + 110 * ti / d) / SR))) * hk(d, .02, .03) * .22
    def knister(d=.5):
        n = int(d * SR); x = np.zeros(n)
        for k in rng.integers(0, n - 800, 26): x[k:k + 800] += rng.normal(0, 1, 800) * np.exp(-np.arange(800) / 120.) * rng.uniform(.2, 1)
        return hp(x, 1800) * .18
    def plumps(g=.5): ti = np.arange(int(.35 * SR)) / SR; return (tp(rng.normal(0, 1, len(ti)), 600) * 3 + np.sin(2 * np.pi * 70 * ti)) * np.exp(-ti * 16) * g
    def schritt(f=180, g=.3): ti = np.arange(int(.12 * SR)) / SR; return (np.sin(2 * np.pi * f * ti * np.exp(-ti * 6)) + tp(rng.normal(0, 1, len(ti)), 1500) * .6) * np.exp(-ti * 45) * g
    def herz(n=3, g=.5, takt=.62): x = np.zeros(int((n * takt + .5) * SR)); [x.__setitem__(slice(int((k * takt + d) * SR), int((k * takt + d) * SR) + len(b)), x[int((k * takt + d) * SR):int((k * takt + d) * SR) + len(b)] + b * v) for k in range(n) for d, v in ((0, 1), (.17, .7)) for b in [K.wumm(.3, 75, 42, g)]]; return x
    def ticken(n=6, takt=.28, g=.5): x = np.zeros(int((n * takt + .3) * SR)); ti = np.arange(int(.09 * SR)) / SR; [x.__setitem__(slice(int(k * takt * SR), int(k * takt * SR) + len(ti)), (np.sin(2 * np.pi * (1150 + 90 * (k % 3)) * ti) + .6 * np.sin(2 * np.pi * 2730 * ti)) * np.exp(-ti * 75) * g) for k in range(n)]; return x
    def aus(g=.5): ti = np.arange(int(.5 * SR)) / SR; return (np.sin(2 * np.pi * np.cumsum(210 * np.exp(-ti * 5) + 30) / SR) * np.exp(-ti * 7) + hp(rng.normal(0, 1, len(ti)), 3000) * np.exp(-ti * 60) * .5) * g
    def fern(x, g=1.): return K.hall(tp(hp(x, 350), 1900), .62) * g          # klingt weit weg: dumpf, viel Nachhall
    def schleife(n, d, g=.2, ein=.4, aus=.4):                                  # Atmosphäre (Feuer, Wind) nahtlos auf Länge d
        x = lade(f'{ST}/klang/{n}.mp3'); x = x[int(.2 * SR):-int(.3 * SR)]; x = np.tanh(x / (np.sqrt((x ** 2).mean()) * 4 + 1e-9)); m = int(.5 * SR); f = np.linspace(0, 1, m); y = x.copy()
        while len(y) < d * SR + m: y[-m:] = y[-m:] * (1 - f) + x[:m] * f; y = np.concatenate([y, x[m:]])
        y = y[:int(d * SR)].copy(); i, o = int(ein * SR), int(aus * SR); y[:i] *= np.linspace(0, 1, i); y[-o:] *= np.linspace(1, 0, o); return y / (np.abs(y).max() + 1e-9) * g
    def grillen(d, g=.05):                                                     # Grillen; hören sie auf, ist etwas in der Nähe
        ti = np.arange(int(d * SR)) / SR; y = sum(np.sin(2 * np.pi * f * ti) * (np.sin(2 * np.pi * r * ti + p) > .2) * (np.sin(2 * np.pi * q * ti + p) > -.2) for f, r, q, p in ((4150, 31, .9, 0), (4480, 27, .7, 2), (3900, 35, 1.1, 4))); y = np.convolve(y, np.ones(5) / 5, 'same'); m = int(.25 * SR); y[:m] *= np.linspace(0, 1, m); y[-m // 3:] *= np.linspace(1, 0, m // 3); return y * g
    def datei(n, a=0, b=None, g=.3): x = lade(f'{ST}/klang/{n}.mp3'); x = x[int(a * SR):int(b * SR) if b else None].copy(); x /= np.abs(x).max() + 1e-9; m = min(len(x) // 3, int(.04 * SR)); x[-m:] *= np.linspace(1, 0, m); return x * g
    tp, hp = staticmethod(tp), staticmethod(hp)
# ------------------------------------------------------------------ Sprache: Die Aufnahme bestimmt die Länge, nie umgekehrt
Q = {q: lade(f'{F}/audio/{q}.mp3') for q in {z[2] for z in D.Z}}; zeilen, stuecke, t = [], [], 0; WZ = {}
glatt = lambda w: ''.join(c for c in w.casefold() if c.isalnum())
def pegel(x, a, b): y = x[max(0, int(a * SR)):max(0, int(b * SR))]; return np.sqrt((y ** 2).mean()) if len(y) else 0.
def finde(q, text, nr=0):
    """Sucht die Zeile Wort für Wort in der Aufnahme (audio/QUELLE.json aus zeiten.py)."""
    if q not in WZ: WZ[q] = json.load(open(f'{F}/audio/{q}.json'))
    w = WZ[q]; g = [glatt(x) for x in text.split() if glatt(x)]; h = [glatt(x[0]) for x in w]
    genau = lambda i: -sum(x.strip('.,!?…') == w[i + k][0].strip('.,!?…') for k, x in enumerate([x for x in text.split() if glatt(x)]))
    for i in [sorted((i for i in range(len(h) - len(g) + 1) if h[i:i + len(g)] == g), key=genau)[nr]] if nr else sorted((i for i in range(len(h) - len(g) + 1) if h[i:i + len(g)] == g), key=genau):
        return [[x, w[i + k][1]] for k, x in enumerate([x for x in text.split() if glatt(x)])], w[i + len(g) - 1][2], (w[i - 1][2] if i else 0), (w[i + len(g)][1] if i + len(g) < len(w) else 1e9)
    sys.exit(f'FEHLER  Zeile nicht in {q}.json gefunden: {text}')
def stille(x, a, b, vor, nach):
    """Schiebt beide Schnittkanten nach außen, bis die Stimme wirklich verklungen ist (60 ms Ruhe), höchstens bis zum Nachbarwort."""
    L = len(x) / SR; nach = min(nach, L); m = np.sqrt(np.percentile(x[int(a * SR):int(b * SR)] ** 2, 92)); g = m * .035; ruhe = lambda u, v: pegel(x, u, v) < g
    while a > vor + .03 and not ruhe(a - .06, a): a -= .01
    while b < nach - .03 and not ruhe(b, min(L, b + .06)): b += .01
    a, b = max(0, a - .05), min(L, b + .07); return a, b, pegel(x, a, a + .02) < m * .12, pegel(x, b - .02, b) < m * .12
kanten = []
def straffen(x, w, a, lang=.20, kurz=.13):
    """Kürzt nur echte Stille innerhalb einer Zeile (Atempausen über `lang` auf `kurz`), nie ein Wort. Wortzeiten wandern mit."""
    n = int(.01 * SR); r = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same')); still = r < np.sqrt(np.percentile(x ** 2, 92)) * .05; k = 0; raus_ = []
    while k < len(x):
        if still[k]:
            j = k
            while j < len(x) and still[j]: j += 1
            if j - k > lang * SR and k > 0 and j < len(x): m = (j - k - int(kurz * SR)); raus_.append((k + int(kurz * SR / 2), m))
            k = j
        else: k += 1
    for p_, m in raus_[::-1]:
        f = int(.006 * SR); y = x[:p_].copy(); z_ = x[p_ + m:].copy(); y[-f:] *= np.linspace(1, 0, f); z_[:f] *= np.linspace(0, 1, f); x = np.concatenate([y, z_])
    return x, [[q_, s_ - sum(min(m, max(0, int((s_ - a) * SR) - p_)) for p_, m in raus_) / SR] for q_, s_ in w]
for i, wer, q, pause, *r in D.Z:
    o = r[-1] if isinstance(r[-1], dict) else {}
    w, ende, vor, nach = finde(q, r[0], o.get('nr', 0)) if isinstance(r[0], str) else (r[1], r[0], 0, 1e9); a, ende, ok1, ok2 = stille(Q[q], w[0][1], ende, vor, nach); kanten.append((i, ok1 and ok2)); x, w = straffen(Q[q][int(a * SR):int(ende * SR)].copy(), w, a); x = norm(x); f = o.get('tempo', D.TEMPO[wer]); f = len(x) / SR / o['dauer'] if 'dauer' in o else f; x = norm(tiefer(x, o.get('tiefe', D.TIEFE.get(wer, 0)), f), .145); x = norm(x - .75 * tp(x, 210) + .5 * hp(x, 1800), .15) if wer in getattr(D, 'SCHLANK', ()) else x; x = norm(x + 1.1 * hp(x, 2200), .165) if o.get('fluester') else x;      # fluester: Zischlaute anheben, damit Geflüstertes verständlich bleibt
    n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); st = T_[o['ueber']]['a'] + pause if (o.get('ueber') and (T_ := {z['id']: z for z in zeilen})) else t + pause; d = len(x) / SR
    while len(w) > 1 and w[0][1] < a: w[0][1] = a
    if o.get('fern'): x = hp(x, 300)
    if o.get('dumpf'): x = tp(x, 900)
    if o.get('weg'): x = x * np.linspace(1.1, .12, len(x)) ** 1.1
    u = np.sqrt(np.convolve(x ** 2, np.ones(1400) / 1400, 'same')); nf = int(np.ceil(d * FPS)) + 1; h = [float(u[min(len(u) - 1, int(k / FPS * SR))]) for k in range(nf)]; m = np.percentile(h, 90) + 1e-6
    zeilen.append(dict(id=i, wer=wer, a=round(st, 3), e=round(st + d, 3), worte=[[q_, round(st + (s - a) / f, 3)] for q_, s in w], lippen=[round(min(1, max(0, v / m * 1.05 - .1)), 3) for v in h])); stuecke.append((st, x * o.get('g', 1))); t = st + d if not o.get('ueber') else max(t, st + d)
T = {z['id']: z for z in zeilen}; ENDE = round((t + D.NACHLAUF) * FPS) / FPS; N = int(ENDE * SR); spr = np.zeros(N + SR); fx = np.zeros(N + SR); mu = np.zeros(N + SR)
def rein(ziel, s, x, g=1.): k = int(max(0, s) * SR); x = x[:max(0, len(ziel) - k)]; ziel[k:k + len(x)] += x * g
[rein(spr, s, x) for s, x in stuecke]; E, klang, musik = D.ereignisse(T, lambda z, i: T[z]['worte'][i][1], K); E['ende'] = ENDE
for s, name, x, g in klang: rein(fx, s, x, g)
for a, b, stueck, g, ab, ein, aus in musik:                     # Abschnitte mit eigener Musik, hart oder weich gewechselt
    x = lade(f'{ST}/klang/{stueck}.mp3')[int(ab * SR):]; n = int((b - a) * SR); x = np.resize(x, n); x = x / (np.sqrt((x ** 2).mean()) + 1e-9) * .1 * g; i, o = max(1, int(ein * SR)), max(1, int(aus * SR)); x[:i] *= np.linspace(0, 1, i); x[-o:] *= np.linspace(1, 0, o); rein(mu, a, x)
leise_ = np.ones(N + SR); [leise_.__setitem__(slice(int((z['a'] - .1) * SR), int((z['e'] + .1) * SR)), .45) for z, q in zip(zeilen, D.Z) if isinstance(q[-1], dict) and q[-1].get('fluester')]; leise_ = glaetten(leise_ - 1, 2205) + 1; mu *= leise_; fx *= leise_
spricht = np.clip(glaetten((np.abs(spr) > .01).astype(float), int(.25 * SR)) * 1.5, 0, 1); mu *= 1 - .58 * spricht; fx *= 1 - .45 * spricht; ti = np.arange(len(fx)) / SR
luft = tp(rng.normal(0, 1, len(fx)), 300) * .016 * np.interp(ti, *zip(*D.LUFT(E))); mix = (spr * 1.15 + fx * .5 + mu + luft)[:N]; mix = np.where(np.abs(mix) < .7, mix, np.sign(mix) * (.7 + .28 * np.tanh((np.abs(mix) - .7) / .28))); sf.write(B + '/roh.wav', mix, SR)      # nur Spitzen werden weich begrenzt, sonst keine Kompression
m = json.loads(subprocess.run(['ffmpeg', '-hide_banner', '-i', B + '/roh.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('[Parsed_loudnorm')[-1].split(']', 1)[1]); gain = -14 - float(m['input_i'])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', B + '/roh.wav', '-af', f'volume={gain:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=disabled,aresample=48000', '-ac', '2', B + '/ton.wav'], check=True)
json.dump(dict(fps=FPS, ende=ENDE, zeilen=zeilen, ereignis=E, klaenge=[[round(s, 2), n] for s, n, _, _ in klang], musik=[[a, b, s] for a, b, s, *_ in musik], kanten=[i for i, ok in kanten if not ok], taten=[[round(t_, 2), x_] for t_, x_ in (D.taten(T, E) if hasattr(D, 'taten') else [])], an={z[0]: z[-1]['an'] for z in D.Z if isinstance(z[-1], dict) and 'an' in z[-1]}, spuk=D.spuk(T, E) if hasattr(D, 'spuk') else [], absicht=getattr(D, 'ABSICHT', {}), rollen=getattr(D, 'ROLLEN', ''), frech={z[0]: z[-1]['frech'] for z in D.Z if isinstance(z[-1], dict) and 'frech' in z[-1]}, legende=getattr(D, 'LEGENDE', []), sieg=getattr(D, 'SIEG', {}), szenenplan=getattr(D, 'SZENENPLAN', []), gegenwart=D.gegenwart(T, E) if hasattr(D, 'gegenwart') else [[0, ENDE]], anzeige=D.anzeige(T, lambda z, i: T[z]['worte'][i][1], E) if hasattr(D, 'anzeige') else {}), open(B + '/zeitplan.json', 'w'), ensure_ascii=False)
open(B + '/ablauf.txt', 'w').write('\n'.join(f"{z['a']:6.2f}-{z['e']:6.2f} {z['id']:4} {z['wer']:10} {' '.join(w for w, _ in z['worte'])}" for z in zeilen) + '\n' + '\n'.join(f'{v:6.2f} {k}' for k, v in sorted(E.items(), key=lambda q: q[1])))
print('Länge', ENDE, 'Wörter', sum(len(z['worte']) for z in zeilen))
for i, ok in kanten:
    if not ok: print('FEHLER  Wort angeschnitten:', i)
for p, q in zip(zeilen, zeilen[1:]):
    if q['a'] < p['e'] + .04: print('FEHLER  Stimmen überlappen:', p['id'], q['id'])
    if q['a'] - p['e'] > 2.2: print('Hinweis lange Sprechpause', round(q['a'] - p['e'], 1), 's nach', p['id'])
