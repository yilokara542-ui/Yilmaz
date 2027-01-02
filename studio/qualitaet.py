"""Qualitätskontrolle.   python studio/qualitaet.py FOLGE [VIDEO]
Ohne Video: prüft Regie und Ton vor dem Rendern (braucht bau/schnitte.json und bau/bewegung/). Mit Video: prüft zusätzlich das fertige Bild und den Ton."""
import json, sys, glob, subprocess, collections, math, re, os
F = sys.argv[1]; VID = sys.argv[2] if len(sys.argv) > 2 else None; P = json.load(open(F + '/bau/zeitplan.json')); SZ = json.load(open(F + '/bau/schnitte.json')); END = P['ende']; B = []
for f in sorted(glob.glob(F + '/bau/bewegung/b*.json')): B += json.load(open(f))
fehler, warn, note = [], [], {}; LEG = P.get('rollen') == 'legende'; FIGUREN = ('otto', 'silbon', 'lehrerin', 'vater', 'sohn', 'papa', 'opa', 'mutter')      # LEG: der Erzähler trägt die Legende (ab Folge 06)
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
if LEG and len(raum) < 6: fehler.append(f'Nur {len(raum)} Orte, die Geschichte braucht mindestens 6')
if LEG and max(raum.values()) / END > .40: fehler.append('Ein Ort füllt mehr als 40% der Zeit')
if max(d) > 4.2: warn.append('Lange Einstellung: ' + ', '.join(f"{s['name']} {x:.1f}s" for s, x in zip(SZ, d) if x > 4.2))
if min(d) < .3: warn.append('Sehr kurz: ' + ', '.join(f"{s['name']} {x:.2f}s" for s, x in zip(SZ, d) if x < .3))
n_('Hook', 10 - (SZ[0]['e'] > 3) * 2 - (sum(1 for v in SZ[0]['koepfe'].values() if v) < 2) * 3 - (P['zeilen'][0]['a'] > .8) * 2, f"erster Schnitt nach {SZ[0]['e']:.1f}s, {sum(1 for v in SZ[0]['koepfe'].values() if v)} Figuren im ersten Bild, Stimme ab {P['zeilen'][0]['a']:.1f}s")
# Bewegung
still, lang, spr = 0, [], []
if B:
    def q(a, b, na): return 0 if na not in a or na not in b else max(math.dist(x, y) for x, y in zip(a[na][:-2], b[na][:-2])) / a[na][-2] + sum(abs(x - y) for x, y in zip(a[na][-1], b[na][-1]) if abs(x - y) < 3) * .25
    lauf = 0; AB = P.get('absicht', {}); gewollt = 0
    for j, (a, b) in enumerate(zip(B, B[1:])):
        ge = lambda x, y, na: math.dist(x[na][0], y[na][0]) if na in x and na in y and x['n'] == y['n'] else 0
        if a['n'] != b['n']: lauf = 0; continue
        v = max(q(a, b, na) for na in FIGUREN); ruhig = v < .0022 and a['n'] not in AB.get('starr', ()); still += ruhig; lauf = lauf + 1 if ruhig else 0
        if lauf == 27: lang.append(f"{a['n']} bei {a['i'] / P['fps']:.1f}s")
        for na in FIGUREN:
            if a['n'] in AB.get('sprung', ()): gewollt += (na in a) != (na in b); continue
            if (na in a) != (na in b): spr.append(f"{na} {'verschwindet' if na in a else 'erscheint'} in {a['n']} bei {b['i'] / P['fps']:.2f}s")
            elif na in a and b[na][-2] < 14 and (m := math.dist(a[na][0], b[na][0])) / b[na][-2] > .12 and m > 3.2 * max(.05, ge(B[j - 1], a, na) if j else 0, ge(b, B[j + 2], na) if j + 2 < len(B) else 0): spr.append(f"{na} springt {m:.2f} m in {a['n']} bei {b['i'] / P['fps']:.2f}s")
    n_('Charakteranimation', 10 - still / len(B) * 12 - len(lang) * 1.2 - len(spr) * .5, f'{still / len(B) * 100:.0f}% der Bilder fast ohne Bewegung; Stillstand über 0,9 s: {len(lang)}; Sprünge: {len(spr)}' + (f'; gewollt reglos oder plötzlich da: {", ".join(sorted({*AB.get("starr", ()), *AB.get("sprung", ())}))}' if AB else '')); warn += ['Stillstand: ' + x for x in lang] + ['Sprung: ' + x for x in spr]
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
if LEG:
    gr_ = collections.Counter()
    for s, x in zip(SZ, d): h_ = max((k[n][3] - k[n][1] for k in s.get('kaesten', []) for n in k if n in s['wer']), default=0); gr_['Detail' if s['nah'] else 'über die Schulter' if s['vorn'] else 'halbnah' if h_ > .52 else 'Totale'] += x
    n_('Bildgrößen', 10 - max(0, max(gr_.values()) / END - .60) * 20 - (len(gr_) < 3) * 3, ', '.join(f'{k_} {v / END * 100:.0f}%' for k_, v in gr_.most_common()))
# Erzähler ist nur eine Stimme: keine Figur, kein Bild
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stimmen import NUR_STIMME
for n in NUR_STIMME:
    if any(n in k for s in SZ for k in s.get('kaesten', [])) or any(n in s['koepfe'] for s in SZ) or any(n in b for b in B): fehler.append(f'{n} ist als Figur sichtbar, darf aber nur Stimme sein')
# Dialog zwischen Otto und der Stimme, saubere Schnittkanten, keine Überlappung
zl = P['zeilen']; wechsel = sum(1 for p, q in zip(zl, zl[1:]) if {p['wer'], q['wer']} == {'otto', 'erzaehler'} and q['a'] - p['e'] < 1); oz = [z for z in zl if z['wer'] == 'otto']; stumm = max([oz[0]['a']] + [q['a'] - p['e'] for p, q in zip(oz, oz[1:])] + [END - oz[-1]['e']]); pau = [q['a'] - p['e'] for p, q in zip(zl, zl[1:])]
if not LEG: n_('Dialog', 10 - max(0, 5 - wechsel) * 1.5 - max(0, wechsel - 12) * .6 * bool(P.get('taten')) - max(0, stumm - 19) * .5, f'{wechsel} direkte Wortwechsel Otto/Erzähler (Ziel 5 bis 12), Otto höchstens {stumm:.1f}s ohne Satz, Pausen {min(pau):.2f}–{max(pau):.2f}s')
else:
    gs = {w: sum(z['e'] - z['a'] for z in zl if z['wer'] == w) for w in ('erzaehler', 'otto')}; an = gs['erzaehler'] / sum(gs.values()); hin = [q for p, q in zip(zl, zl[1:]) if p['wer'] == 'otto' and q['wer'] == 'erzaehler' and P['an'].get(p['id']) == 'erzaehler']; lf = max(len(list(g)) for k_, g in __import__('itertools').groupby(zip(zl, zl[1:]), key=lambda pq: pq[0]['wer'] != pq[1]['wer']) if k_)
    n_('Rollenverteilung', 10 - max(0, .68 - an) * 40 - max(0, an - .84) * 40 - max(0, wechsel - 16) * .5, f'Erzähler {an * 100:.0f}%, Otto {100 - an * 100:.0f}% der Sprechzeit (Ziel 70–80 / 20–30); Otto spricht den Erzähler {sum(v == "erzaehler" for v in P["an"].values())}-mal direkt an')
    if not .62 <= an <= .88: fehler.append(f'Sprechanteil Erzähler {an * 100:.0f}% statt 70–80%')
    rat = re.compile(r'\b(lauf|guck|pass auf|dreh dich|versteck|renn|vorsicht|psst|hör auf|nimm|Otto[,!.])', re.I)
    for z in zl:
        if z['wer'] == 'erzaehler' and rat.search(' '.join(w for w, _ in z['worte'])): fehler.append(f"Erzähler gibt Tipps oder redet Otto an: {z['id']}")
    fr = [P['frech'][z['id']] for z in zl if z['id'] in P.get('frech', {})]; n_('Otto wird dreister', 10 - sum(b_ < a_ for a_, b_ in zip(fr, fr[1:])) * 2 - (len(fr) < 5) * 2, 'Frechheit im Verlauf: ' + ' → '.join(map(str, fr)))
    namen = {x['name'] for x in SZ}; fehlt = [x[0] for x in P['legende'] if x[1] not in {z['id'] for z in zl} or x[2] not in namen]; n_('Legende', 10 - len(fehlt) * 2, f"{len(P['legende']) - len(fehlt)} von {len(P['legende'])} Teilen der Überlieferung erzählt und gezeigt" + (f", fehlt: {', '.join(fehlt)}" if fehlt else ''))
    if fehlt: fehler.append('Legende unvollständig: ' + ', '.join(fehlt))
    # Otto verliert nie (Nutzer, 2027-01-02): Ein frecher Spruch besiegt das Monster, es reagiert sofort, danach ist Otto als Sieger zu sehen
    sg = P.get('sieg') or {}; sz_ = next((z for z in zl if z['id'] == sg.get('satz')), None); nach_ = [s for s in SZ if s['name'] in sg.get('bilder', ())]; da_ = lambda s: 'otto' in s['wer'] or 'otto' in s['vorn'] or any('otto' in k_ for k_ in s.get('kaesten', [])); mit_ = [s for s in nach_ if da_(s)]; letzte_ = next((s for s in reversed(SZ) if da_(s)), None); wirkt = bool(sz_) and sz_['wer'] == 'otto' and P['an'].get(sz_['id']) == 'silbon' and any(sz_['a'] <= t_ <= sz_['e'] + .5 for t_, _ in P['taten']); ok_ = wirkt and bool(sg.get('warum')) and bool(sg.get('monster')) and bool(mit_) and mit_[-1]['a'] >= sz_['a'] and letzte_ is mit_[-1]
    n_('Otto gewinnt', 10 if ok_ else 0, f"besiegt mit: {' '.join(w for w, _ in sz_['worte'])} Danach in {len(mit_)} Einstellungen als Sieger zu sehen" if ok_ else 'kein Sieg durch einen frechen Spruch')
    if not ok_: fehler.append('Otto muss durch seine freche Art gewinnen und danach als Sieger zu sehen sein (SIEG im Drehbuch)')
    pl = P['szenenplan']; leer_ = [f"{x['ort']}: {k_}" for x in pl for k_ in ('ort', 'bilder', 'handlung', 'aufgabe', 'figuren', 'saetze', 'monster', 'kamera', 'weiter') if not x.get(k_)]; folge_ = [x for y in pl for x in y['bilder']]; falsch = [x['name'] for x in SZ if x['name'] not in folge_] + [f"{b_} nicht in {x['ort']}" for x in pl for b_ in x['bilder'] if next((q['raum'] for q in SZ if q['name'] == b_), None) != x['ort']]
    n_('Szenenplanung', 10 - len(leer_) - len(falsch), f'{len(pl)} Szenen mit Ort, Handlung, Aufgabe, Monster, Kamera und Anschluss')
    if leer_ or falsch or folge_ != [x['name'] for x in SZ]: fehler.append('Szenenplan passt nicht zum Film: ' + ', '.join(leer_ + falsch or ['Reihenfolge']))
# Das Monster treibt die Geschichte (ab Folge 05): eigene Taten, Präsenz, Provokation und Antwort, kein Gespräch im Stillstand
if P.get('taten'):
    tt = [t for t, _ in P['taten']]; luecke = max([q - p for p, q in zip(tt, tt[1:])] + [END - tt[-1]]); N_ = int(END * 10); da = [0] * N_
    for s, x in zip(SZ, d):
        ks = s['kaesten'] if 'kaesten' in s else []
        for j, k in enumerate(ks):
            if 'silbon' in k or 'sohn' in k:      # der Sohn ist das Monster, bevor es eines wurde
                for i in range(int((s['a'] + x * j / 5) * 10), min(N_, int((s['a'] + x * (j + 1) / 5) * 10))): da[i] = 1
    bild = sum(da) / N_
    for a_, b_ in P.get('spuk', []):
        for i in range(int(a_ * 10), min(N_, int(b_ * 10))): da[i] = 1
    weg_ = lauf = 0
    for v in da: lauf = 0 if v else lauf + 1; weg_ = max(weg_, lauf / 10)
    frech = [z for z in zl if P.get('an', {}).get(z['id']) == 'silbon']; antw = sum(1 for z in frech if any(z['a'] <= t <= z['e'] + 2.2 for t in tt)); reden = 0; i = 0
    while i < len(zl):                                         # längster Abschnitt, in dem nur Otto und die Stimme reden und das Monster nichts tut
        j = i
        while j < len(zl) and zl[j]['wer'] in ('otto', 'erzaehler') and not any(zl[i]['a'] < t < zl[j]['e'] for t in tt): reden = max(reden, zl[j]['e'] - zl[i]['a']); j += 1
        i = max(i + 1, j)
    hoehe_ = sum(1 for t in tt if .5 * END <= t <= .82 * END)
    n_('Monster', 10 - max(0, 12 - len(tt)) * .6 - max(0, luecke - 5) * .8 - max(0, .55 - bild) * 12 - max(0, weg_ - 7) * .5, f'{len(tt)} eigene Taten, höchstens {luecke:.1f}s ohne Tat, {bild * 100:.0f}% der Zeit im Bild, höchstens {weg_:.1f}s nicht zu sehen oder zu hören')
    n_('Konfrontation', 10 - max(0, (3 if LEG else 5) - len(frech)) * 1.5 - (len(frech) - antw) * 1. - max(0, 6 - hoehe_) * .8, f'Otto provoziert das Monster {len(frech)}-mal, es reagiert {antw}-mal darauf; {hoehe_} Taten im Höhepunkt')
    n_('Gespräch mit Handlung', 10 - max(0, reden - (14 if LEG else 5)) * 1.5, f'höchstens {reden:.1f}s reines Gespräch ohne neue Monsterhandlung')
    if len(tt) < 8 or luecke > 9 or bild < .4: fehler.append('Monster ist nur Dekoration: zu wenige oder zu seltene eigene Taten')
    if reden > (20 if LEG else 8): fehler.append('Otto und der Erzähler reden zu lange, während das Monster nichts tut')
    if len(frech) < 3: fehler.append('Otto provoziert das Monster zu selten')
if P.get('kanten'): fehler.append('Wort angeschnitten: ' + ', '.join(P['kanten']))
if min(pau) < .04: fehler.append('Stimmen überlappen')
# Erzählung, Ton, Untertitel
rede = collections.Counter(); [rede.update({z['wer']: z['e'] - z['a']}) for z in P['zeilen']]; erz = rede['erzaehler'] / END; ohne = 1 - sum(rede.values()) / END; lz = max(z['e'] - z['a'] for z in P['zeilen'])
n_('Storytelling', 10 - max(0, erz - (.62 if LEG else .40)) * 20 - max(0, .15 - ohne) * 20 - max(0, lz - (5.6 if LEG else 4.5)) * 2, f'Erzähler {erz * 100:.0f}%, reine Handlung ohne Sprache {ohne * 100:.0f}%, längste Zeile {lz:.1f}s')
ab = [b['a'] - a['a'] for a, b in zip(SZ, SZ[1:])]; dr = [sum(x for x in d[int(len(d) * i / 4):int(len(d) * (i + 1) / 4)]) / max(1, len(d[int(len(d) * i / 4):int(len(d) * (i + 1) / 4)])) for i in range(4)]
n_('Spannung', 10 - (len(set(m[2] for m in P['musik'])) < 3) * 2 - (max(dr) - min(dr) < .15) * 1.5 - (END > (98 if LEG else 90)) * 2, f"{len(SZ)} Einstellungen, Tempo je Viertel {' / '.join(f'{x:.1f}s' for x in dr)}, {len(P['musik'])} Musikabschnitte")
kl = collections.Counter(k[1] for k in P['klaenge']); wd = [k for k, v in kl.items() if v > 2]; n_('Sounddesign', 10 - len(wd) * 1.5 - (len(kl) < 15) * 2, f"{len(P['klaenge'])} Geräusche, {len(kl)} verschiedene" + (', wiederholt: ' + ', '.join(wd) if wd else ', keins öfter als zweimal')); 
if wd: fehler.append('Geräusch zu oft: ' + ', '.join(wd))
U0, U1 = P.get('utzone', [.705, .795]); verd = []
for s in SZ:
    for na, v in s['koepfe'].items():
        if v and v[2] > .05 and v[1] - v[2] * .15 < U1 and v[1] + v[2] * .55 > U0 and abs(v[0] - .5) < .42: verd.append(f"{s['name']}/{na}")
n_('Untertitel', 10 - len(verd) * .45, f'Mund in der Untertitelzone: {len(verd)}' + (f" ({', '.join(verd[:8])})" if verd else '')); n_('Umgebung', min(10, 4 + len(raum)), f'{len(raum)} Schauplätze'); n_('Verständlichkeit', 10 - (min(ab) < .25) * 1 - len(spr) * .4, f"kürzeste Einstellung {min(d):.2f}s, {sum(len(z['worte']) for z in P['zeilen'])} Wörter in {END:.0f}s")
if not 60 <= END <= (98 if LEG else 90): fehler.append(f'Länge {END:.0f}s zu lang oder zu kurz')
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
