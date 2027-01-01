"""Tonspur + Zeitachse: schneidet die Stimmen, setzt sie auf die Zeitachse, erzeugt alle Geräusche selbst und mischt.
Ergebnis: bau/zeitplan.json (Zeilen, Wörter, Lippen) und bau/ton.wav"""
import json, os, subprocess, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); B = H + '/bau'; os.makedirs(B, exist_ok=True); SR = 44100; FPS = 24
rng = np.random.default_rng(7)
def lade(f, flt='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/audio/{f}.mp3', '-af', flt, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
Q = {'otto': lade('otto'), 'silbon': lade('silbon'), 'erzaehler': lade('erzaehler'), 'lehrerin': lade('lehrerin')}
# id, Sprecher, Pause davor, Ende in der Quelle, Wörter mit Startzeit in der Quelle
Z = [
 ('s1','silbon',.40,1.60,[('Hörst',.08),('du',.48),('mein',.60),('Pfeifen?',.88)]),
 ('o1','otto',.22,1.25,[('Nö,',.313),('Digga.',.56)]),
 ('s2','silbon',.15,5.30,[('Dann',3.12),('steh',3.44),('ich',3.84),('schon',4.04),('HINTER',4.40),('DIR!',4.88)]),
 ('o2','otto',.28,5.30,[('Stabil.',2.857),('Gib',3.84),('mal',4.0),('die',4.16),('Chips,',4.32),('du',4.64),('Lauch.',4.80)]),
 ('n1','erzaehler',.25,6.90,[('Das',.08),('ist',.32),('El',.48),('Silbón.',.64),('Pfeift',1.44),('er',1.84),('LAUT,',1.96),('ist',2.48),('er',2.72),('weit',2.88),('weg.',3.24),('Hörst',4.0),('du',4.28),('ihn',4.4),('kaum',4.6),('noch …',4.88),('steht',5.44),('er',5.68),('direkt',5.92),('HINTER',6.24),('DIR.',6.56)]),
 ('o3','otto',.15,9.10,[('Ich',6.707),('hör',6.8),('nix,',7.04),('Alter.',7.36),('Pfeif',8.0),('mal',8.32),('LAUTER!',8.48)]),
 ('s4','silbon',.15,13.0,[('Lauter?',11.60),('Gern!',12.507)]),
 ('s5','silbon',.72,15.75,[('WAAAAH!',14.16)]),
 ('o4','otto',.10,12.20,[('Oha.',10.40),('Praktisch.',11.36)]),
 ('s6','silbon',.35,19.15,[('Was',16.80),('hast',17.04),('du',17.24),('gemacht,',17.36),('du',17.84),('kleine',18.08),('KRÖTE?!',18.56)]),
 ('o5','otto',.10,16.32,[('Ist',13.50),('deine',13.68),('Regel,',14.0),('du',14.32),('Clown.',14.56),('Sing',15.28),('mal',15.52),('hier',15.68),('rein.',15.92)]),
 ('o6','otto',.55,18.90,[('Lautstärke',17.64),('ZWANZIG.',18.16)]),
 ('s7','silbon',.15,20.80,[('Ey!',20.32)]),
 ('o7','otto',.15,20.80,[('FÜNFZIG.',20.053)]),
 ('s8','silbon',.22,23.20,[('Lass',21.84),('das',22.16),('sofort!',22.32)]),
 ('o8','otto',.05,22.80,[('Und',21.84),('FÜNF.',22.16)]),
 ('s9','silbon',.20,25.20,[('Hab',24.24),('ich',24.56),('dich!',24.72)]),
 ('o9','otto',.05,25.70,[('Tschüss,',23.84),('du',24.16),('Lappen.',24.32),('HUNDERT!',25.04)]),
 ('s10','silbon',.10,27.70,[('NEEEEIN!',26.24)]),
 ('o10','otto',.35,28.55,[('Endlich',26.96),('Ruhe,',27.68),('Mann.',28.08)]),
 ('s11','silbon',.85,29.40,[('Hallo?',28.80)]),
 ('n2','erzaehler',.30,11.10,[('Das',7.84),('Problem:',8.28),('Im',8.96),('WELTALL',9.2),('hört',9.76),('man',10.0),('gar',10.24),('NICHTS.',10.48)]),
 ('o11','otto',.25,32.06,[('Und',29.92),('gar',30.32),('nix',30.68),('heißt …',31.12)]),
 ('s12','silbon',.30,31.60,[('GANZ',30.48),('NAH!',31.04)]),
 ('s13','silbon',.05,35.90,[('Hihihi!',33.2),('Jetzt',34.0),('kommst',34.4),('du',34.92),('in',35.08),('den',35.2),('SACK!',35.44)]),
 ('o12','otto',.20,35.45,[('Halt',33.2),('die',33.44),('Fresse.',33.56),('NÄHER',34.4),('geht',34.72),('auch.',34.96)]),
 ('s14','silbon',.10,39.85,[('Noch',37.067),('näher?',37.28),('Nein.',38.16),('Nein,',38.88),('nein,',39.093),('NEIN!',39.387)]),
 ('n3','erzaehler',1.15,13.44,[('Am',11.84),('nächsten',11.96),('Morgen.',12.32),('MATHE.',12.96)]),
 ('l1','lehrerin',.12,2.72,[('Otto!',.081),('Was',.881),('pfeift',1.281),('da',1.681),('in',1.801),('deinem',1.881),('RANZEN?',2.201)]),
 ('o13','otto',.20,36.95,[('Nix.',36.32)]),
 ('l2','lehrerin',.10,6.56,[('LAUTER!',4.321),('Ich',5.281),('höre',5.481),('dich',5.801),('nicht!',6.041)]),
 ('s15','silbon',.25,42.60,[('Lauter?',40.96),('GERN!',41.84)]),
 ('o14','otto',1.75,39.04,[('Schulfrei,',37.842),('Digga.',38.589)]),
 ('n4','erzaehler',.35,16.16,[('Und',14.304),('du?',14.4),('Hörst',15.12),('du',15.4),('ihn',15.52),('NOCH?',15.72)]),
]
def tiefer(x, h, fest=1.0):           # Halbtöne tiefer bei gleichem Tempo
    f = 2 ** (-h / 12); p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'asetrate={int(SR*f)},aresample={SR},atempo={fest/f:.5f}', '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True); return np.frombuffer(p.stdout, np.float32).astype(float)
def tp(x, fc):                        # Tiefpass
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (f / fc) ** 4), len(x))
def hp(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X * (f / fc) ** 4 / (1 + (f / fc) ** 4), len(x))
def norm(x, z=.14):
    k = x[np.abs(x) > .02]; return x * z / (np.sqrt((k ** 2).mean()) + 1e-9) if len(k) else x
zeilen = []; t = 0; stuecke = []
for i, sp, p, ende, w in Z:
    a = max(0, w[0][1] - .03); x = Q[sp][int(a * SR):int(ende * SR)].copy(); f = 1.0
    x = norm(x)
    if sp == 'silbon': f = 1.13; x = norm(tiefer(x, 3.5, f), .15)
    if sp == 'erzaehler': f = 1.14; x = norm(tiefer(x, 0, f), .135)
    if sp in ('otto', 'lehrerin'): f = 1.06 if sp == 'otto' else 1.1; x = norm(tiefer(x, 0, f), .14)
    n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    t += p; d = len(x) / SR; g = 1.
    if i == 's1': g = .8
    if i == 'n4': g = 1.6
    if i == 's8': x = hp(x, 350); g = .55
    if i == 's11': x = tp(hp(x, 300), 3000); g = .8
    if i == 's15': x = tp(x, 900); g = 1.1
    if i in ('s5', 's10'): g = 1.; x *= np.linspace(1.1, .12, len(x)) ** 1.1; x = np.interp(np.cumsum(np.linspace(1.05, .88, len(x))), np.arange(len(x)), x, right=0)
    u = np.sqrt(np.convolve(x ** 2, np.ones(1400) / 1400, 'same')); nf = int(np.ceil(d * FPS)) + 1
    h = [float(u[min(len(u) - 1, int(k / FPS * SR))]) for k in range(nf)]; m = np.percentile(h, 90) + 1e-6
    zeilen.append(dict(id=i, wer=sp, a=round(t, 3), e=round(t + d, 3), worte=[[q, round(t + (s - a) / f, 3)] for q, s in w], lippen=[round(min(1, max(0, v / m * 1.05 - .1)), 3) for v in h]))
    stuecke.append((t, x * g, i)); t += d
T = {z['id']: z for z in zeilen}; ENDE = t + .85; N = int(ENDE * SR); sprache = np.zeros(N + SR); fx = np.zeros(N + SR)
for s, x, i in stuecke: k = int(s * SR); sprache[k:k + len(x)] += x
def dazu(t0, x, g=1.): k = int(max(0, t0) * SR); x = x[:len(fx) - k]; fx[k:k + len(x)] += x * g
def hk(d, a=.01, r=.1): n = int(d * SR); e = np.ones(n); i, o = int(a * SR), int(r * SR); e[:i] = np.linspace(0, 1, i); e[-o:] *= np.linspace(1, 0, o) ** 2; return e
TONL = [523, 587, 659, 698, 784, 880, 988]                # Legende: er pfeift die Tonleiter
def pfiff(toene, d=.16, letzt=.5, vib=6):
    F = np.concatenate([np.full(int((letzt if k == len(toene) - 1 else d) * SR), f * 2.) for k, f in enumerate(toene)]); kk = int(.03 * SR); F = np.convolve(np.pad(F, kk, 'edge'), np.ones(kk) / kk, 'same')[kk:-kk]; n = len(F); ti = np.arange(n) / SR
    F = F * (1 + .008 * np.sin(2 * np.pi * vib * ti)); ph = 2 * np.pi * np.cumsum(F) / SR; x = np.sin(ph) + .08 * np.sin(2 * ph); r = hp(rng.normal(0, 1, n), 2500) * .06; return (x + r) * hk(n / SR, .03, .12) * .5
def hall(x, g=.35, dl=(.09, .17, .29, .43)):
    y = np.concatenate([x, np.zeros(int(.8 * SR))])
    for k, q in enumerate(dl): o = int(q * SR); y[o:o + len(x)] += x * g * .62 ** k
    return y
def wusch(d, f0, f1, g=.5):
    n = int(d * SR); r = rng.normal(0, 1, n); S = 2048; y = np.zeros(n + S); w = np.hanning(S); f = np.fft.rfftfreq(S, 1 / SR)
    for k in range(0, n - S, S // 4):
        u = k / n; c = f0 * (f1 / f0) ** u; y[k:k + S] += np.fft.irfft(np.fft.rfft(r[k:k + S] * w) * np.exp(-((np.log(f + 1) - np.log(c)) / .5) ** 2), S) * w
    y = y[:n]; return y / (np.abs(y).max() + 1e-9) * g * np.sin(np.pi * np.linspace(0, 1, n) ** .8)
def wumm(d=.7, f0=130, f1=38, g=.8):
    ti = np.arange(int(d * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-ti * 14); return (np.sin(2 * np.pi * np.cumsum(f) / SR) + tp(rng.normal(0, 1, len(ti)), 400) * np.exp(-ti * 30) * 1.5) * np.exp(-ti * 5.5) * g
def klick(f=900, d=.05, g=.3): ti = np.arange(int(d * SR)) / SR; return np.sign(np.sin(2 * np.pi * f * ti)) * np.exp(-ti * 70) * g
def piep(n, hoch=True): return np.concatenate([klick(700 * 2 ** ((k if hoch else -k) / 12), .045, .22) for k in range(n)])
def schlurf(d=.55): ti = np.arange(int(d * SR)) / SR; f = 260 * (5.5 ** (ti / d)); return np.sin(2 * np.pi * np.cumsum(f * (1 + .12 * np.sin(2 * np.pi * 28 * ti))) / SR) * hk(d, .02, .08) * .35
def reiss(d=.38): n = int(d * SR); ti = np.arange(n) / SR; return hp(rng.normal(0, 1, n), 2200) * (.5 + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(70 + 110 * ti / d) / SR))) * hk(d, .02, .03) * .22
def knister(d=.5):
    n = int(d * SR); x = np.zeros(n)
    for k in rng.integers(0, n - 800, 26): x[k:k + 800] += rng.normal(0, 1, 800) * np.exp(-np.arange(800) / 120.) * rng.uniform(.2, 1)
    return hp(x, 1800) * .18
def gong(g=.3): ti = np.arange(int(1.3 * SR)) / SR; return sum(np.sin(2 * np.pi * 620 * k * ti) * a * np.exp(-ti * 3 * k) for k, a in ((1, 1), (2.01, .5), (2.9, .3))) * g
# ---- Geräusche an der Handlung
E = {}
dazu(.0, hall(pfiff(TONL[:4], .09, .22)), .12)                                  # kaum hörbar: er ist nah
E['hinter'] = T['s2']['worte'][4][1]; dazu(E['hinter'] - .02, wumm(), .75)
E['chips'] = T['o2']['worte'][1][1] + .35; dazu(E['chips'] + .1, knister()); dazu(T['o2']['e'] - .05, knister(.45))
n1 = T['n1']; E['laut'] = n1['worte'][6][1]; dazu(E['laut'] - .3, hall(pfiff(TONL, .09, .5)), .30); E['leise'] = n1['worte'][11][1]; dazu(E['leise'] + .1, pfiff(TONL[:5], .12, .3), .06); dazu(n1['worte'][19][1], wumm(.6), .6)
E['weg1'] = T['s4']['e'] + .55; dazu(T['s4']['e'] + .05, pfiff(TONL, .07, .55), .75); dazu(E['weg1'], wusch(.9, 2600, 250), 1.); dazu(E['weg1'], wumm(.4), .5)
E['her1'] = T['s6']['a'] - .30; dazu(E['her1'], wusch(.35, 300, 2600), .8); dazu(T['s6']['a'] - .02, wumm(.4), .45)
E['mikro'] = T['o5']['worte'][5][1]; dazu(T['o5']['e'] + .08, pfiff(TONL[2:5], .09, .4), .35)
for z, n, f0 in (('o6', 8, 1), ('o7', 9, 1), ('o9', 14, 1)):
    w = T[z]['worte'][-1][1]; dazu(w + .1, piep(n)); E['weg_' + z] = T[z]['e'] - .12; dazu(E['weg_' + z], wusch(.5 if n < 14 else 1.1, 2400, 200 if n < 14 else 120), .9)
dazu(T['o8']['worte'][1][1] + .05, piep(9, False)); E['her_o8'] = T['o8']['e'] - .05; dazu(E['her_o8'], wusch(.26, 300, 3000), .9); dazu(T['s9']['a'], wumm(.35), .5)
E['mond'] = T['s11']['a'] - .70; E['stille_a'] = T['s10']['e'] + 1.75
E['ganznah'] = T['s12']['a']; dazu(E['ganznah'] - .22, wusch(.3, 200, 4000), 1.); dazu(E['ganznah'], wumm(.9, 160, 34, 1.), 1.)
E['ranzen'] = T['o12']['worte'][3][1]; dazu(E['ranzen'] - .2, reiss(.3)); E['stumm'] = T['s14']['worte'][3][1]; dazu(E['stumm'] - .25, klick(500, .08, .5))
E['rein'] = T['s14']['e'] - .25; dazu(E['rein'], schlurf(.6)); dazu(E['rein'] + .62, klick(220, .09, .8)); dazu(E['rein'] + .78, reiss(.38), 1.2)
E['schule'] = T['n3']['a'] - .18; dazu(E['schule'], gong(), .8); dazu(T['l1']['a'] - .1, tp(pfiff(TONL[:6], .12, .4), 2200), .14)
E['start'] = T['s15']['e'] + .30; dazu(T['s15']['e'] - .05, pfiff(TONL, .05, 1.0), .8); dazu(E['start'], wusch(1.5, 500, 2400), 1.); dazu(E['start'], wumm(.9), 1.); E['himmel'] = E['start'] + .95
dazu(T['n4']['e'] + .15, pfiff(TONL[:5], .13, .35), .07)
E['ende'] = ENDE
# ---- Raum, Musik, Mischung
ti = np.arange(len(fx)) / SR; nacht = tp(rng.normal(0, 1, len(fx)), 300) * .02 + hp(np.sin(2 * np.pi * 4300 * ti) * (np.sin(2 * np.pi * 17 * ti) > .2) * (np.sin(2 * np.pi * .55 * ti) > .3), 2000) * .006
maske = np.ones(len(fx)); a, b = int(E['mond'] * SR), int((E['ganznah'] - .22) * SR); ra = int(.15 * SR); maske[a:b] = 0; maske[a - ra:a] = np.linspace(1, 0, ra); nm = maske.copy(); nm[int(E['schule'] * SR):] = 0
mu = lade('musik'); k = np.where(np.abs(mu) > .02)[0][0]; mu = np.resize(mu[k:], len(fx)); mu = mu / np.sqrt((mu ** 2).mean()) * .11
du = np.convolve(np.abs(sprache) > .01, np.ones(int(.25 * SR)) / int(.25 * SR), 'same'); mu *= maske * (.34 - .20 * np.clip(du * 1.5, 0, 1)); mu[-int(.9 * SR) - SR:-SR] *= np.linspace(1, 0, int(.9 * SR)); mu[-SR:] = 0
mix = sprache * 1.15 + fx * .42 + nacht * nm + mu; mix = np.tanh(mix[:N] * 1.5) / 1.1
sf.write(B + '/roh.wav', mix, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', B + '/roh.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000', '-ac', '2', B + '/ton.wav'], check=True)
json.dump(dict(fps=FPS, ende=ENDE, zeilen=zeilen, ereignis=E), open(B + '/zeitplan.json', 'w'), ensure_ascii=False, indent=0)
print('Länge', round(ENDE, 2), 'Wörter', sum(len(z['worte']) for z in zeilen)); print({k: round(v, 2) for k, v in E.items()}); print([(z['id'], z['a'], z['e']) for z in zeilen])
