"""Qualitätskontrolle.   python studio/qualitaet.py FOLGE [VIDEO]
Ohne Video: prüft Regie und Ton vor dem Rendern (braucht bau/schnitte.json und bau/bewegung/). Mit Video: prüft zusätzlich das fertige Bild und den Ton."""
import json, sys, glob, subprocess, collections, math, re, os
F = sys.argv[1]; VID = sys.argv[2] if len(sys.argv) > 2 else None; P = json.load(open(F + '/bau/zeitplan.json')); SZ = json.load(open(F + '/bau/schnitte.json')); END = P['ende']; B = []
for f in sorted(glob.glob(F + '/bau/bewegung/b*.json')): B += json.load(open(f))
fehler, warn, note = [], [], {}
def n_(name, wert, text): note[name] = (round(max(1, min(10, wert)), 1), text)
d = [s['e'] - s['a'] for s in SZ]; raum = collections.Counter(); az = collections.Counter(); hoehe = collections.Counter(); gr = collections.Counter(); faehrt = 0
for s, x in zip(SZ, d):
    raum[s['raum']] += x; k = s['kamera']; a = k[1][0]; az[round(((a + 180) % 360) / 30)] += x; e = k[1][1]; hoehe['tief' if e > -4 else 'hoch' if e < -8 else 'mittel'] += x
    h = [v for v in s['koepfe'].values() if v]; m = max((v[2] for v in h), default=0); gr['Detail' if m > .33 else 'nah' if m > .17 else 'halbnah' if m > .085 else 'total'] += x
    faehrt += x * (math.dist(k[0][2], k[2][2]) > .08 or abs(k[0][0] - k[2][0]) > 3 or abs(k[0][1] - k[2][1]) > 3)
pro = lambda c: ', '.join(f'{k} {v / END * 100:.0f}%' for k, v in c.most_common()); wdh = max(az.values()) / END; folge = sum(1 for p, q in zip(SZ, SZ[1:]) if p['raum'] == q['raum'] and abs(p['kamera'][2][0] - q['kamera'][0][0]) < 15 and abs(p['kamera'][1][1] - q['kamera'][1][1]) < 6 and abs(p['kamera'][1][3] - q['kamera'][1][3]) < 4)
n_('Visuelle Abwechslung', 10 - max(0, wdh - .3) * 14 - folge * .7, f'häufigste Blickrichtung {wdh * 100:.0f}% der Zeit; {len(raum)} Schauplätze ({pro(raum)}); {folge} Schnitte ohne neuen Blick'); 
n_('Kameraführung', 10 - max(0, .5 - faehrt / END) * 8 - (len([1 for v in hoehe.values() if v / END > .1]) < 3) * 2 - (len(gr) < 2) * 1.5, f'{faehrt / END * 100:.0f}% bewegt; Höhe: {pro(hoehe)}; Größen: {pro(gr)}')
if max(raum.values()) / END > .45: fehler.append(f'Ein Schauplatz füllt {max(raum.values()) / END * 100:.0f}% der Zeit (höchstens 45%)')
if wdh > .45: fehler.append('Zu oft dieselbe Kamerarichtung')
if max(d) > 4.2: warn.append('Lange Einstellung: ' + ', '.join(f"{s['name']} {x:.1f}s" for s, x in zip(SZ, d) if x > 4.2))
if min(d) < .3: warn.append('Sehr kurz: ' + ', '.join(f"{s['name']} {x:.2f}s" for s, x in zip(SZ, d) if x < .3))
n_('Hook', 10 - (SZ[0]['e'] > 3) * 2 - (sum(1 for v in SZ[0]['koepfe'].values() if v) < 2) * 3 - (P['zeilen'][0]['a'] > .8) * 2, f"erster Schnitt nach {SZ[0]['e']:.1f}s, {sum(1 for v in SZ[0]['koepfe'].values() if v)} Figuren im ersten Bild, Stimme ab {P['zeilen'][0]['a']:.1f}s")
# Bewegung
still, lang, spr = 0, [], []
if B:
    def q(a, b, na): return 0 if na not in a or na not in b else max(math.dist(x, y) for x, y in zip(a[na][:-2], b[na][:-2])) / a[na][-2] + sum(abs(x - y) for x, y in zip(a[na][-1], b[na][-1]) if abs(x - y) < 3) * .25
    lauf = 0
    for j, (a, b) in enumerate(zip(B, B[1:])):
        ge = lambda x, y, na: math.dist(x[na][0], y[na][0]) if na in x and na in y and x['n'] == y['n'] else 0
        if a['n'] != b['n']: lauf = 0; continue
        v = max(q(a, b, na) for na in ('otto', 'silbon', 'lehrerin')); ruhig = v < .0022; still += ruhig; lauf = lauf + 1 if ruhig else 0
        if lauf == 27: lang.append(f"{a['n']} bei {a['i'] / P['fps']:.1f}s")
        for na in ('otto', 'silbon', 'lehrerin'):
            if (na in a) != (na in b): spr.append(f"{na} {'verschwindet' if na in a else 'erscheint'} in {a['n']} bei {b['i'] / P['fps']:.2f}s")
            elif na in a and b[na][-2] < 14 and (m := math.dist(a[na][0], b[na][0])) / b[na][-2] > .12 and m > 3.2 * max(.05, ge(B[j - 1], a, na) if j else 0, ge(b, B[j + 2], na) if j + 2 < len(B) else 0): spr.append(f"{na} springt {m:.2f} m in {a['n']} bei {b['i'] / P['fps']:.2f}s")
    n_('Charakteranimation', 10 - still / len(B) * 12 - len(lang) * 1.2 - len(spr) * .5, f'{still / len(B) * 100:.0f}% der Bilder fast ohne Bewegung; Stillstand über 0,9 s: {len(lang)}; Sprünge: {len(spr)}'); warn += ['Stillstand: ' + x for x in lang] + ['Sprung: ' + x for x in spr]
# Bildausschnitt: Kopf, Hände und Füße jeder Figur aus dem Plan (fünf Zeitpunkte je Einstellung)
ganz = nahz = 0; schn, verdeckt = [], []
for s, x in zip(SZ, d):
    if 'kaesten' not in s: continue
    wer = s['wer'] or [n for k in s['kaesten'] for n in k]; nahz += x * s['nah']; gut = True
    for k in s['kaesten']:
        for n, b in k.items():
            if n in s['vorn'] and n not in s['wer']: continue
            rand = min(b[0], b[1], 1 - b[2], 1 - b[3])
            if rand < .004: gut = False; (schn.append(f"{s['name']}/{n}") if not s['nah'] and n not in s['vorn'] and f"{s['name']}/{n}" not in schn else 0)
            if not b[4] and n in s['wer'] and not s['nah'] and f"{s['name']}/{n}" not in [v.split(' ')[0] for v in verdeckt]: verdeckt.append(f"{s['name']}/{n} ({b[5]})")
    ganz += x * gut
if any('kaesten' in s for s in SZ):
    n_('Bildausschnitt', 10 - len(schn) * .8 - max(0, nahz / END - .15) * 20 - len(verdeckt) * .3, f"{ganz / END * 100:.0f}% der Zeit alle Figuren ganz im Bild, Nahaufnahmen {nahz / END * 100:.0f}%, angeschnitten: {', '.join(schn) or 'keine'}"); warn += ['Angeschnitten: ' + x for x in schn] + ['Gesicht verdeckt: ' + x for x in verdeckt]
    if len(schn) > 4: fehler.append('Zu viele angeschnittene Figuren')
# Erzähler ist nur eine Stimme: keine Figur, kein Bild
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stimmen import NUR_STIMME
for n in NUR_STIMME:
    if any(n in k for s in SZ for k in s.get('kaesten', [])) or any(n in s['koepfe'] for s in SZ) or any(n in b for b in B): fehler.append(f'{n} ist als Figur sichtbar, darf aber nur Stimme sein')
# Dialog zwischen Otto und der Stimme, saubere Schnittkanten, keine Überlappung
zl = P['zeilen']; wechsel = sum(1 for p, q in zip(zl, zl[1:]) if {p['wer'], q['wer']} == {'otto', 'erzaehler'} and q['a'] - p['e'] < 1); oz = [z for z in zl if z['wer'] == 'otto']; stumm = max([oz[0]['a']] + [q['a'] - p['e'] for p, q in zip(oz, oz[1:])] + [END - oz[-1]['e']]); pau = [q['a'] - p['e'] for p, q in zip(zl, zl[1:])]
n_('Dialog', 10 - max(0, 8 - wechsel) - max(0, stumm - 9) * .7, f'{wechsel} direkte Wortwechsel Otto/Erzähler, Otto höchstens {stumm:.1f}s ohne Satz, Pausen {min(pau):.2f}–{max(pau):.2f}s')
if P.get('kanten'): fehler.append('Wort angeschnitten: ' + ', '.join(P['kanten']))
if min(pau) < .04: fehler.append('Stimmen überlappen')
# Erzählung, Ton, Untertitel
rede = collections.Counter(); [rede.update({z['wer']: z['e'] - z['a']}) for z in P['zeilen']]; erz = rede['erzaehler'] / END; ohne = 1 - sum(rede.values()) / END; lz = max(z['e'] - z['a'] for z in P['zeilen'])
n_('Storytelling', 10 - max(0, erz - .40) * 20 - max(0, .15 - ohne) * 20 - max(0, lz - 4.5) * 2, f'Erzähler {erz * 100:.0f}%, reine Handlung ohne Sprache {ohne * 100:.0f}%, längste Zeile {lz:.1f}s')
ab = [b['a'] - a['a'] for a, b in zip(SZ, SZ[1:])]; dr = [sum(x for x in d[int(len(d) * i / 4):int(len(d) * (i + 1) / 4)]) / max(1, len(d[int(len(d) * i / 4):int(len(d) * (i + 1) / 4)])) for i in range(4)]
n_('Spannung', 10 - (len(set(m[2] for m in P['musik'])) < 3) * 2 - (max(dr) - min(dr) < .15) * 1.5 - (END > 90) * 2, f"{len(SZ)} Einstellungen, Tempo je Viertel {' / '.join(f'{x:.1f}s' for x in dr)}, {len(P['musik'])} Musikabschnitte")
kl = collections.Counter(k[1] for k in P['klaenge']); wd = [k for k, v in kl.items() if v > 2]; n_('Sounddesign', 10 - len(wd) * 1.5 - (len(kl) < 15) * 2, f"{len(P['klaenge'])} Geräusche, {len(kl)} verschiedene" + (', wiederholt: ' + ', '.join(wd) if wd else ', keins öfter als zweimal')); 
if wd: fehler.append('Geräusch zu oft: ' + ', '.join(wd))
U0, U1 = P.get('utzone', [.705, .795]); verd = []
for s in SZ:
    for na, v in s['koepfe'].items():
        if v and v[2] > .05 and v[1] - v[2] * .15 < U1 and v[1] + v[2] * .55 > U0 and abs(v[0] - .5) < .42: verd.append(f"{s['name']}/{na}")
n_('Untertitel', 10 - len(verd) * .45, f'Mund in der Untertitelzone: {len(verd)}' + (f" ({', '.join(verd[:8])})" if verd else '')); n_('Umgebung', min(10, 4 + len(raum)), f'{len(raum)} Schauplätze'); n_('Verständlichkeit', 10 - (min(ab) < .25) * 1 - len(spr) * .4, f"kürzeste Einstellung {min(d):.2f}s, {sum(len(z['worte']) for z in P['zeilen'])} Wörter in {END:.0f}s")
if not 60 <= END <= 90: fehler.append(f'Länge {END:.0f}s außerhalb 60–90s')
if VID:
    i = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', VID], capture_output=True, text=True).stdout)['streams']; v = [x for x in i if x['codec_type'] == 'video'][0]
    for ok, t in (((v['width'], v['height']) == (1080, 1920), 'Auflösung nicht 1080x1920'), (v['r_frame_rate'] == '30/1', 'nicht 30 fps')):
        if not ok: fehler.append(t)
    t = subprocess.run(['ffmpeg', '-hide_banner', '-i', VID, '-vf', 'scale=270:-1,blackdetect=d=0.03:pix_th=0.06,signalstats,metadata=print:key=lavfi.signalstats.YAVG', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    if 'black_start' in t: fehler.append('Schwarze Bilder')
    y = [float(x) for x in re.findall(r'YAVG=([\d.]+)', t)]; l = float(re.findall(r'I:\s+(-[\d.]+) LUFS', t)[-1]); dunkel = sum(1 for x in y if x < 42) / max(1, len(y)); print(f'Technik: {v["width"]}x{v["height"]}, {v["r_frame_rate"]} fps, {float(v["duration"]):.1f}s, {l} LUFS, Helligkeit Mittel {sum(y) / max(1, len(y)):.0f}, zu dunkel {dunkel * 100:.0f}%')
    if abs(l + 14) > 1.2: warn.append(f'Lautheit {l}')
    if dunkel > .12: warn.append(f'{dunkel * 100:.0f}% der Bilder sind dunkel')
for k, (w, t) in note.items(): print(f'{w:4.1f}  {k:22} {t}')
print(f'Gesamt {sum(w for w, _ in note.values()) / len(note):.1f}'); [print('FEHLER ', x) for x in fehler]; [print('Hinweis', x) for x in warn]; json.dump(dict(noten=note, fehler=fehler, hinweise=warn), open(F + '/bau/qualitaet.json', 'w'), ensure_ascii=False, indent=1); sys.exit(1 if fehler else 0)
