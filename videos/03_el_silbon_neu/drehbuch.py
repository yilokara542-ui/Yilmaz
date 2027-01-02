"""Otto Folge 1, neue Fassung. Jede Zeile hängt an einer Handlung: id, Sprecher, Tondatei, Pause davor (Zeit für Handlung), Ende, Wörter, Optionen."""
TEMPO = dict(otto=1.07, silbon=1.16, erzaehler=1.14, lehrerin=1.12); TIEFE = dict(silbon=3.5); NACHLAUF = 1.35
Z = [
 ('n1','erzaehler','erzaehler2',.35,4.80,[('Wenn',.16),('du',.32),('nachts',.613),('ein',.96),('ganz',1.24),('LEISES',1.68),('Pfeifen',2.16),('hörst …',2.8),('dreh',3.76),('dich',4.0),('NICHT',4.2),('um.',4.48)]),
 ('n2','erzaehler','erzaehler2',.55,9.80,[('Das',5.52),('ist',5.76),('El',5.92),('Silbón.',6.08),('Pfeift',6.96),('er',7.28),('LAUT,',7.40),('ist',7.68),('er',7.84),('weit',8.04),('weg.',8.28),('Pfeift',8.76),('er',9.08),('LEISE …',9.20)]),
 ('s1','silbon','silbon',.30,1.60,[('Hörst',.08),('du',.48),('mein',.60),('Pfeifen?',.88)]),
 ('o1','otto','otto',.15,1.25,[('Nö,',.313),('Digga.',.56)]),
 ('s2','silbon','silbon',.25,5.30,[('Dann',3.12),('steh',3.44),('ich',3.84),('schon',4.04),('HINTER',4.40),('DIR!',4.88)]),
 ('o2','otto','otto2',.55,9.62,[('Da',7.19),('OBEN.',7.36),('Die',8.24),('Chips,',8.48),('du',8.88),('Lauch.',9.04)]),
 ('s2b','silbon','silbon2',.05,11.95,[('Was?',10.987),('ICH?',11.52)]),
 ('s3','silbon','silbon2',1.95,2.85,[('AUA!',.16),('Blöde',1.44),('Tür!',2.16)],dict(tempo=1.3)),
 ('o3','otto','otto',.35,9.10,[('Ich',6.707),('hör',6.8),('nix,',7.04),('Alter.',7.36),('Pfeif',8.0),('mal',8.32),('LAUTER!',8.48)]),
 ('s4','silbon','silbon',.08,13.0,[('Lauter?',11.60),('Gern!',12.507)]),
 ('s5','silbon','silbon',.62,15.75,[('WAAAAH!',14.16)],dict(weg=1)),
 ('o4','otto','otto',.55,12.20,[('Praktisch.',11.36)]),
 ('s6','silbon','silbon',.90,19.15,[('Was',16.80),('hast',17.04),('du',17.24),('gemacht,',17.36),('du',17.84),('kleine',18.08),('KRÖTE?!',18.56)]),
 ('o5','otto','otto',.05,16.32,[('Ist',13.50),('deine',13.68),('Regel,',14.0),('du',14.32),('Clown.',14.56),('Sing',15.28),('mal',15.52),('hier',15.68),('rein.',15.92)]),
 ('o6','otto','otto',.50,18.90,[('ZWANZIG.',18.16)]),
 ('s7','silbon','silbon2',.25,15.95,[('NICHT',14.0),('loslassen!',14.80)],dict(tempo=1.25)),
 ('o7','otto','otto',.02,20.80,[('FÜNFZIG.',20.053)]),
 ('o8','otto','otto',.95,22.80,[('Und',21.84),('FÜNF.',22.16)]),
 ('s9','silbon','silbon',.50,25.20,[('Hab',24.24),('ich',24.56),('dich!',24.72)]),
 ('o9','otto','otto',.20,25.70,[('Tschüss,',23.84),('du',24.16),('Lappen.',24.32),('HUNDERT!',25.04)]),
 ('s10','silbon','silbon',.12,27.70,[('NEEEEIN!',26.24)],dict(weg=1)),
 ('o10','otto','otto',.55,28.55,[('Endlich',26.96),('Ruhe,',27.68),('Mann.',28.08)]),
 ('s11','silbon','silbon',.95,29.40,[('Hallo?',28.80)],dict(fern=1,g=.85)),
 ('n3','erzaehler','erzaehler',.15,11.10,[('Das',7.84),('Problem:',8.28),('Im',8.96),('WELTALL',9.2),('hört',9.76),('man',10.0),('gar',10.24),('NICHTS.',10.48)]),
 ('o11','otto','otto',.35,32.06,[('Und',29.92),('gar',30.32),('nix',30.68),('heißt …',31.12)]),
 ('s12','silbon','silbon',.85,31.60,[('GANZ',30.48),('NAH!',31.04)]),
 ('o12','otto','otto2',.02,1.36,[('Oh,',.08),('SCHEISSE!',.56)]),
 ('s13','silbon','silbon',.35,35.90,[('Jetzt',34.0),('kommst',34.4),('du',34.92),('in',35.08),('den',35.2),('SACK!',35.44)]),
 ('s14','silbon','silbon2',1.55,7.35,[('Wo',4.4),('bist',4.8),('du,',5.28),('kleine',5.6),('KRÖTE?',6.24)],dict(tempo=1.22)),
 ('o14','otto','otto2',.15,11.75,[('Warte',10.72),('mal.',11.12)]),
 ('s15','silbon','silbon2',.55,9.60,[('GEFUNDEN.',8.56)]),
 ('o15','otto','otto',.20,35.45,[('Halt',33.2),('die',33.44),('Fresse.',33.56),('NÄHER',34.4),('geht',34.72),('auch.',34.96)]),
 ('s16','silbon','silbon',.10,39.85,[('Noch',37.067),('näher?',37.28),('Nein.',38.16),('Nein,',38.88),('nein,',39.093),('NEIN!',39.387)]),
 ('o16','otto','otto2',1.10,14.0,[('PLATZ,',12.907),('Digga.',13.387)]),
 ('n5','erzaehler','erzaehler',.45,13.44,[('Am',11.84),('nächsten',11.96),('Morgen.',12.32),('MATHE.',12.96)]),
 ('l1','lehrerin','lehrerin',.10,2.72,[('Otto!',.081),('Was',.881),('pfeift',1.281),('da',1.681),('in',1.801),('deinem',1.881),('RANZEN?',2.201)]),
 ('o17','otto','otto',.20,36.95,[('Nix.',36.32)]),
 ('l2','lehrerin','lehrerin',.05,6.56,[('LAUTER!',4.321),('Ich',5.281),('höre',5.481),('dich',5.801),('nicht!',6.041)]),
 ('s17','silbon','silbon',.25,42.60,[('Lauter?',40.96),('GERN!',41.84)],dict(dumpf=1,g=1.15)),
 ('o18','otto','otto',1.70,39.04,[('Schulfrei,',37.842),('Digga.',38.589)]),
 ('n6','erzaehler','erzaehler2',.45,15.72,[('Und',13.60),('du?',14.242),('Hörst',14.722),('du',15.0),('ihn',15.122),('NOCH?',15.322)],dict(g=1.35)),
]
def ereignisse(T, W, K):
    E = {}; S = []; a = lambda z: T[z]['a']; e = lambda z: T[z]['e']
    def ton(t, n, x, g=1.): S.append((t, n, x, g))
    ton(0, 'dielen', K.datei('dielen', .7, 4.9, .34)); ton(.05, 'pfiff ganz leise', K.hall(K.pfiff(5, .15, .4)), .10)
    E['stehen'] = W('n1', 8); E['legende'] = a('n2') - .12; E['laut'] = W('n2', 4) - .05; E['leise'] = W('n2', 11) - .10
    ton(E['laut'] + .05, 'pfiff laut vom Hügel', K.hall(K.pfiff(7, .09, .45)), .34)
    E['kuehl'] = E['leise'] + .05; ton(E['kuehl'], 'Kühlschrank', K.datei('kuehlschrank', .7, 2.2, .45))
    E['hinter'] = W('s2', 4); ton(E['hinter'] - .16, 'Kühlschranktür zu', K.plumps(.55)); ton(E['hinter'], 'Schreck', K.wumm(.9, 150, 36, .9))
    E['oben'] = W('o2', 1); E['griff'] = a('s2b') + .62; ton(E['griff'] + .15, 'Chipstüte', K.knister(.5)); E['geht'] = E['griff'] + .62
    E['bonk'] = a('s3') - .05; ton(E['bonk'], 'Kopf an Tür', K.datei('bonk', 0, .9, .9)); E['sofa'] = a('o3') - .22; ton(E['sofa'], 'Sofa', K.plumps(.45))
    E['weg1'] = e('s4') + .48; ton(e('s4') + .02, 'pfiff volle Kraft', K.pfiff(7, .065, .5), .8); ton(E['weg1'], 'Sog', K.wusch(1.0, 2600, 250)); 
    E['fenster'] = a('o4') - .42; E['rueck'] = a('s6') - .72; ton(E['rueck'] - .1, 'schwere Schritte', K.datei('monsterlauf', .1, .85, .5)); E['mikro'] = W('o5', 5); ton(e('o5') + .05, 'pfiff ins Mikro', K.pfiff(3, .1, .3, 2), .4)
    w = W('o6', 0); ton(w + .08, 'Fernbedienung hoch', K.piep(8)); E['zug1'] = w + .26; ton(E['zug1'], 'Zug über den Rasen', K.wusch(.45, 1400, 500, .45))
    w = W('o7', 0); ton(w + .08, 'Fernbedienung höher', K.piep(10)); E['bruch'] = e('o7') - .05; ton(E['bruch'], 'Zaun bricht', K.datei('zaunbruch', .55, 1.5, .9)); ton(E['bruch'] + .1, 'Flug zum Hügel', K.wusch(.7, 900, 170, .6))
    w = W('o8', 1); ton(w + .05, 'Fernbedienung runter', K.piep(9, False)); E['zurueck'] = e('o8') - .04; ton(E['zurueck'], 'Rückflug', K.wusch(.55, 260, 3200, .8)); E['greift'] = a('s9') - .02
    w = W('o9', 3); ton(w + .06, 'Fernbedienung voll', K.piep(14)); E['weg3'] = e('o9') - .08; ton(E['weg3'], 'Abschuss', K.datei('rakete', 0, 1.3, .55)); E['einschlag'] = E['weg3'] + 1.28; ton(E['einschlag'], 'Einschlag Mond', K.hp(K.wumm(.5, 300, 120, .5), 200), .5)
    E['chips2'] = a('o10') + .1; ton(E['chips2'] + .2, 'Chips kauen', K.knister(.3), .7); E['mond'] = a('s11') - .72; E['null'] = W('n3', 7); E['licht'] = e('o11') + .12; ton(E['licht'], 'Licht flackert', K.klick(1900, .03, .2), .6); E['nah'] = a('s12'); ton(E['nah'] - .24, 'Anflug', K.wusch(.3, 200, 4200, .9)); ton(E['nah'], 'Schlag', K.wumm(.9, 170, 33, 1.))
    E['flucht'] = e('o12') - .25; ton(E['flucht'] + .05, 'Otto rennt', K.datei('rennen', 0, 1.9, .5)); ton(E['flucht'] + .55, 'Monster rennt mit Sack', K.datei('monsterlauf', .1, 1.6, .7)); E['versteck'] = e('s13') + .10; ton(E['versteck'] + .18, 'Otto rutscht unters Bett', K.wusch(.3, 700, 300, .4)); E['tuer'] = a('s14') - .75; ton(E['tuer'] - .1, 'Tür knarzt', K.datei('tuerknarzen', .35, 1.45, .55)); ton(a('o14') + .0, 'pfiff im Zimmer', K.hall(K.pfiff(3, .13, .3)), .05)
    E['idee'] = a('o14'); E['gefunden'] = a('s15') - .06; ton(E['gefunden'], 'Bett hoch', K.wumm(.4, 110, 60, .5)); E['ranzen'] = W('o15', 3); ton(E['ranzen'] - .1, 'Reißverschluss auf', K.reiss(.3)); E['stumm'] = W('s16', 3); ton(E['stumm'] - .1, 'Stummtaste', K.klick(500, .08, .5)); E['rein'] = e('s16') - .15; ton(E['rein'], 'Einsaugen', K.schlurf(.62)); E['zu'] = E['rein'] + .66; ton(E['zu'], 'Ranzen zu', K.klick(220, .09, .8)); E['sitzt'] = a('o16') - .22; ton(E['sitzt'], 'Otto setzt sich', K.plumps(.35), .8)
    E['schule'] = a('n5') - .22; ton(E['schule'], 'Schulglocke', K.datei('schulglocke', 0, 1.1, .32)); ton(a('l1') - .05, 'pfiff im Ranzen', K.tp(K.pfiff(6, .12, .4), 2000), .16); E['start'] = e('s17') + .24; ton(e('s17') - .05, 'pfiff Explosion', K.pfiff(7, .045, .9), .75); ton(E['start'], 'Ottos Start', K.wumm(.9, 120, 40, .9)); ton(E['start'] + .03, 'Steigflug', K.wusch(1.4, 500, 2400, .8)); E['himmel'] = E['start'] + .98
    ton(E['himmel'] + .1, 'Wind', K.tp(K.wusch(1.9, 600, 900, .4), 1500), .6); E['loop'] = a('n6') - .25; ton(e('n6') + .1, 'pfiff Schluss', K.hall(K.pfiff(4, .13, .4)), .09); ton(e('n6') + .15, 'Dielen Schluss', K.datei('dielen', 2.2, 3.2, .3))
    M = [(0, a('s2'), 'musik_spannung', .75, 1.2, .1, .15), (E['oben'] - .1, E['weg1'], 'musik_schleichen', .95, 0, .15, .06), (E['fenster'], E['weg3'], 'musik_schleichen', .95, 19, .2, .05), (a('o10') - .2, E['mond'], 'musik_schleichen', .8, 45, .1, .12), (a('o11'), E['nah'] - .25, 'musik_spannung', 1.25, 7.5, .3, .03), (E['nah'] + .3, E['versteck'] + .45, 'musik_jagd', 1.35, 0, .02, .1), (E['tuer'], E['rein'], 'musik_spannung', .9, 2.5, .4, .1), (a('o16') - .1, E['start'], 'musik_schleichen', .9, 32, .1, .05), (E['himmel'], E['loop'], 'musik_jagd', 1.0, 9.6, .05, .25), (E['loop'], e('n6') + 1.3, 'musik_spannung', .7, 1.2, .2, .1)]
    return E, S, M
def LUFT(E): return [(0, 1), (E['mond'] - .05, 1), (E['mond'], 0), (E['null'] + .8, 0), (E['null'] + .9, 1), (E['schule'], 1), (E['schule'] + .01, .3), (E['loop'], .3), (E['loop'] + .1, 1)]
def anzeige(T, W, E):
    """Texttafeln und Lautstärke-Balken: Zustände der Geschichte sind auch ohne Ton lesbar."""
    a = lambda z: T[z]['a']; z, f, r, h, n = W('o6', 0), W('o7', 0), W('o8', 1), W('o9', 3), W('n3', 7)
    return dict(titel=[(0, E['stehen'] - 1.5, 'EL SILBÓN', ''), (W('n2', 2), W('n2', 4) - .05, 'EL SILBÓN', '')], pegel=[(5, a('o6') - .2, z, 5), (20, z, f, 5), (50, f, r, 20), (5, r, h, 50), (100, h, a('o10') - .2, 5), (0, a('o11') - .2, a('o11') + .9, 100)], stumm=(E['stumm'] - .1, E['rein'] + .7))
