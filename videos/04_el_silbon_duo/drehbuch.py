"""Otto und der Erzähler gegen El Silbón. Z = (Kürzel, Sprecher, Aufnahme, Pause davor, Text, Optionen). Die Aufnahme bestimmt die Länge."""
TIEFE = dict(silbon=3.5); TEMPO = dict(otto=1.13, erzaehler=1.16, silbon=1.18); NACHLAUF = .55
Z = [
 ('n1', 'erzaehler', 'erz_a', .12, 'Hinter Otto schlich ein Monster.'),
 ('o1', 'otto', 'otto_a', .22, 'Weiß ich. Das stinkt.'),
 ('n2', 'erzaehler', 'erz_a', .30, 'Otto hatte furchtbare ANGST.'),
 ('o2', 'otto', 'otto_a', .10, 'Hab ich GAR nicht!'),
 ('n3', 'erzaehler', 'erz_a', .14, 'Steht aber HIER!'),
 ('o3', 'otto', 'otto_a', .16, 'Dann steht da MÜLL, Opa.'),
 ('n4', 'erzaehler', 'erz_a', .55, 'Das ist El Silbón. Pfeift er LAUT, ist er weit weg. Pfeift er LEISE…', dict(tempo=1.2)),
 ('o4', 'otto', 'otto_a', .05, 'Steht er HINTER mir.'),
 ('n5', 'erzaehler', 'erz_a', .12, 'Das war MEIN Satz!'),
 ('s1', 'silbon', 'sil_c', .18, 'Ich bin auch noch da!'),
 ('o5', 'otto', 'otto_a', .15, 'Dann mach dich nützlich. CHIPS.'),
 ('s2', 'silbon', 'sil_c', .12, 'ICH?'),
 ('o8', 'otto', 'otto_a', .90, 'Ich hör nix, Alter. Pfeif mal LAUTER!'),
 ('s3', 'silbon', 'sil_c', .12, 'Lauter? GERN!'),
 ('n8', 'erzaehler', 'erz_a', 1.45, 'Das stand NICHT im Buch!'),
 ('o9', 'otto', 'otto_a', .12, "Dann schreib's halt rein."),
 ('s4', 'silbon', 'sil_c', .55, 'Was hast du gemacht, du kleine KRÖTE?!'),
 ('o10', 'otto', 'otto_a', .14, 'Ist deine Regel, du Clown. Sing mal hier rein.'),
 ('n9', 'erzaehler', 'erz_a', .16, 'Auf KEINEN Fall auf hundert!'),
 ('o11', 'otto', 'otto_a', .12, 'Auf HUNDERT? Alles klar!'),
 ('s5', 'silbon', 'sil_c', .30, 'NEEEEEIN!'),
 ('n10', 'erzaehler', 'erz_a', .45, 'Otto hatte GEWONNEN.'),
 ('n11', 'erzaehler', 'erz_a', .25, 'Nur hört man im WELTALL gar nichts.'),
 ('n12', 'erzaehler', 'erz_a', .18, 'Und gar NICHTS heißt…'),
 ('o14', 'otto', 'otto_b', .22, 'Ganz NAH.'),
 ('s6', 'silbon', 'sil_d', .70, 'HAB DICH!'),
 ('o15', 'otto', 'otto_b', .08, 'Oh, SCHEISSE!'),
 ('n13', 'erzaehler', 'erz_c', .12, 'Otto rannte um sein LEBEN!'),
 ('o16', 'otto', 'otto_c', .08, 'Dann HILF mir doch!'),
 ('n14', 'erzaehler', 'erz_c', .08, 'Ich bin nur der ERZÄHLER.'),
 ('o17', 'otto', 'otto_c', .08, 'Dann erzähl, dass er STOLPERT!'),
 ('n14b', 'erzaehler', 'erz_c', .15, 'Na gut. Das Monster STOLPERTE.'),
 ('s7', 'silbon', 'sil_d', .06, 'AUA!'),
 ('n15', 'erzaehler', 'erz_c', .80, 'Niemand wusste, wo Otto war.'),
 ('o19', 'otto', 'otto_c', .18, 'Psst! Du VERRÄTST mich!'),
 ('n16', 'erzaehler', 'erz_c', .20, 'Niemand ahnte, dass er UNTERM BETT lag!'),
 ('s8', 'silbon', 'sil_c', .40, 'GEFUNDEN!'),
 ('o19b', 'otto', 'otto_c', .30, 'Halt die FRESSE, Alter!'),
 ('o20', 'otto', 'otto_b', .25, 'NÄHER geht auch.'),
 ('s9', 'silbon', 'sil_c', .12, 'Noch näher?'),
 ('o21', 'otto', 'otto_b', .15, 'STUMM.'),
 ('s10', 'silbon', 'sil_c', .10, 'Nein. Nein, nein, NEIN!'),
 ('n17', 'erzaehler', 'erz_b', .75, 'Und so besiegte der ERZÄHLER das Monster.'),
 ('o22', 'otto', 'otto_b', .08, 'Bitte WER?'),
 ('o23', 'otto', 'otto_b', .85, 'Hast du grad GEPFIFFEN?'),
 ('n18', 'erzaehler', 'erz_b', .15, 'Nein. Du?'),
]
def ereignisse(T, W, K):
    E = {}; S = []; a = lambda z: T[z]['a']; e = lambda z: T[z]['e']
    def ton(t, n, x, g=1.): S.append((t, n, x, g))
    ton(0, 'dielen', K.datei('dielen', .7, 4.9, .30)); ton(.0, 'pfiff ganz leise', K.hall(K.pfiff(5, .15, .4)), .09); E['halt'] = a('o2') - .15; ton(E['halt'] + .05, 'Bremsen', K.schritt(150, .35))
    E['kueche'] = a('n4') - .22; E['laut'] = W('n4', 4) - .06; E['leise'] = W('n4', 11) - .08; ton(E['laut'] + .05, 'pfiff laut vom Hügel', K.hall(K.pfiff(7, .09, .45)), .30); ton(a('o4') - .1, 'Kühlschrank', K.datei('kuehlschrank', .7, 2.2, .30))
    E['zeig'] = W('o5', 4); E['griff'] = e('s2') + .28; ton(E['griff'], 'Chipstüte', K.knister(.5)); E['zimmer'] = a('o8') - .52; E['sofa'] = a('o8') - .18; ton(E['sofa'], 'Sofa', K.plumps(.45))
    E['weg1'] = e('s3') + .50; ton(e('s3') + .03, 'pfiff volle Kraft', K.pfiff(7, .065, .5), .7); ton(E['weg1'], 'Sog', K.wusch(1.0, 2600, 250)); E['buch'] = a('n8') - .18; ton(a('n8') + .15, 'Erzähler blättert', K.hp(K.reiss(.3), 3000), .5)
    E['rueck'] = a('s4') - .34; ton(E['rueck'] - .1, 'schwere Schritte', K.datei('monsterlauf', .1, .85, .5)); E['mikro'] = W('o10', 5); E['druck'] = e('o11') - .05; ton(E['druck'] - .05, 'Fernbedienung voll', K.piep(14)); E['weg3'] = E['druck'] + .22; ton(E['weg3'], 'Abschuss', K.datei('rakete', 0, 1.3, .55)); E['einschlag'] = a('n10') - .42; ton(E['einschlag'], 'Einschlag Mond', K.hp(K.wumm(.5, 300, 120, .5), 200), .5)
    E['ruhe'] = a('n10') - .16; ton(e('n10') - .1, 'Erzähler klappt Buch zu', K.plumps(.5)); E['mond'] = W('n11', 1) - .05; E['jaund'] = a('n12') - .12; E['licht'] = a('o14') + .25; ton(E['licht'], 'Licht flackert', K.klick(1900, .03, .2), .6); E['nah'] = a('s6') - .02; ton(E['nah'] - .26, 'Anflug', K.wusch(.3, 200, 4200, .9)); ton(E['nah'], 'Schlag', K.wumm(.9, 170, 33, .9))
    E['flucht'] = e('o15') - .06; ton(E['flucht'], 'Otto rennt', K.datei('rennen', 0, 1.9, .45)); ton(a('o16') - .1, 'Monster rennt mit Sack', K.datei('monsterlauf', .1, 1.6, .55)); ton(a('n14') + .1, 'Otto rennt weiter', K.datei('rennen', .2, 2.0, .35)); E['stolper'] = W('n14b', 4) + .05; E['platsch'] = E['stolper'] + .50; ton(E['stolper'], 'Stolpern', K.schritt(120, .5)); ton(E['platsch'], 'Hinfallen', K.wumm(.5, 120, 45, .8)); E['versteck'] = e('s7') + .22; ton(E['versteck'] + .15, 'unters Bett rutschen', K.wusch(.35, 700, 300, .45)); E['tuer'] = a('n15') + .5; ton(E['tuer'], 'Tür knarzt', K.datei('tuerknarzen', .35, 1.45, .35))
    E['gefunden'] = a('s8') - .10; ton(E['gefunden'], 'Bett hoch', K.wumm(.4, 110, 60, .5)); E['auf'] = a('o20') - .30; E['ranzen'] = W('o20', 1); ton(E['ranzen'] - .05, 'Reißverschluss auf', K.reiss(.3)); E['stumm'] = e('o21') - .18; ton(E['stumm'], 'Stummtaste', K.klick(500, .08, .5)); E['rein'] = e('s10') - .22; ton(E['rein'], 'Einsaugen', K.schlurf(.62)); E['zu'] = E['rein'] + .62; ton(E['zu'], 'Ranzen zu', K.klick(220, .09, .8)); E['sitzt'] = a('n17') - .04; ton(E['sitzt'], 'Otto setzt sich', K.plumps(.35), .8)
    E['loop'] = e('o22') + .22; ton(E['loop'] + .08, 'pfiff Schluss', K.hall(K.pfiff(4, .11, .35)), .16); ton(E['loop'] + .1, 'Dielen Schluss', K.datei('dielen', 2.2, 4.4, .22))
    M = [(0, E['halt'], 'musik_schleichen', .85, 0, .05, .05), (a('n3') + .1, E['kueche'], 'musik_schleichen', .7, 8, .1, .1), (E['kueche'], a('o4'), 'musik_spannung', .8, 1.2, .1, .08), (a('n5'), E['griff'] + .5, 'musik_schleichen', .8, 19, .1, .1), (E['sofa'], E['weg1'], 'musik_schleichen', .8, 32, .15, .05), (a('o9'), E['rueck'] - .1, 'musik_schleichen', .7, 45, .1, .1), (a('o10'), E['weg3'], 'musik_schleichen', .9, 19, .1, .05), (E['ruhe'], E['mond'], 'musik_schleichen', .8, 50, .1, .05), (a('n12') - .05, E['nah'] - .28, 'musik_spannung', 1.1, 7.5, .3, .03), (E['nah'] + .3, E['versteck'] + .4, 'musik_jagd', 1.1, 0, .02, .1), (E['tuer'], a('n16') + .1, 'musik_spannung', .7, 2.5, .3, .05), (a('o20') - .1, E['rein'], 'musik_spannung', .9, 7.5, .2, .1), (E['sitzt'], a('o22') - .03, 'musik_jagd', .7, 9.6, .08, .04), (E['loop'], e('n18') + .5, 'musik_schleichen', .8, 0, .2, .05)]
    return E, S, M
def LUFT(E): return [(0, 1), (E['mond'] - .05, 1), (E['mond'], 0), (E['jaund'] - .01, 0), (E['jaund'], 1)]
def anzeige(T, W, E): return dict(titel=[(W('n4', 2), E['laut'] + .0, 'EL SILBÓN', '')], pegel=[(5, W('o11', 2) - .1, E['druck'], 5), (100, E['druck'], E['ruhe'] - .5, 5)], stumm=(E['stumm'], E['rein'] + .6))
