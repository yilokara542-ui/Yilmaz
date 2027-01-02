"""Otto und die Legende von El Silbón. Der Erzähler erzählt die Legende, Otto stört ihn und reizt das Monster, das Monster spricht nie, es pfeift.
LEGENDE nennt zu jedem Teil der Überlieferung den Satz und die Einstellung, die ihn zeigen. qualitaet.py prüft, dass nichts fehlt."""
TIEFE = {}; TEMPO = dict(otto=1.22, erzaehler=1.16); NACHLAUF = 1.8; ROLLEN = 'legende'
ZM = lambda f: dict(an='silbon', frech=f)
ZE = lambda f: dict(an='erzaehler', frech=f)
Z = [
 ('o1', 'otto', 'otto_a', .55, 'Hört ihr das? Der ist VOLL weit weg.'),
 ('n1', 'erzaehler', 'erz_a', .14, 'Das haben schon VIELE geglaubt.'),
 ('n2', 'erzaehler', 'erz_a', .85, 'In den Ebenen Südamerikas erzählt man sich von einem SOHN, der immer bekam, was er WOLLTE.'),
 ('n3', 'erzaehler', 'erz_a', .32, 'Eines Abends verlangte er HIRSCHFLEISCH. Doch sein Vater kam mit LEEREN Händen zurück.'),
 ('o2', 'otto', 'otto_a', .25, "Dann bestell halt 'ne PIZZA, Alter.", dict(frech=1)),
 ('n4', 'erzaehler', 'erz_a', .42, 'Aus Wut TÖTETE er seinen eigenen VATER.'),
 ('n5', 'erzaehler', 'erz_a', 1.10, 'Die Familie erkannte, was er GETAN hatte. Und sein Großvater VERFLUCHTE ihn.'),
 ('n6', 'erzaehler', 'erz_a', .42, 'Er lud ihm die KNOCHEN des Vaters auf den Rücken. Für IMMER.'),
 ('o3', 'otto', 'otto_a', .28, "Ey, MÄRCHENONKEL! Geht das auch SCHNELLER?", ZE(2)),
 ('n7', 'erzaehler', 'erz_a', .16, 'NEIN.'),
 ('n8', 'erzaehler', 'erz_a', .50, 'Seit jener Nacht wandert er RUHELOS umher. Dürr, und größer als jeder MENSCH.'),
 ('n9', 'erzaehler', 'erz_a', .28, 'Man nennt ihn EL SILBÓN. Den PFEIFER.'),
 ('n10', 'erzaehler', 'erz_a', 1.15, 'Klingt sein Pfeifen NAH, ist er noch weit ENTFERNT.'),
 ('n11', 'erzaehler', 'erz_a', .42, 'Klingt es FERN,'),
 ('n12', 'erzaehler', 'erz_a', .80, 'steht er ganz in der NÄHE.'),
 ('o5', 'otto', 'otto_a', .50, 'Ey, BOHNENSTANGE! Hast du auch was mit BASS?', ZM(4)),
 ('n13', 'erzaehler', 'erz_a', .40, 'El Silbón antwortet NICHT.'),
 ('n14', 'erzaehler', 'erz_a', .80, 'Er kommt NÄHER.'),
 ('n15', 'erzaehler', 'erz_a', 1.95, 'Es sind die Knochen seines VATERS.'),
 ('o7', 'otto', 'otto_a', .28, 'Du schleppst immer noch deinen PAPA rum? Werd mal ERWACHSEN!', ZM(5)),
 ('n20', 'erzaehler', 'erz_b', 1.95, 'Otto geht. Erst langsam. Dann immer SCHNELLER.'),
 ('n21', 'erzaehler', 'erz_b', .55, 'Bis zu dem HAUS, in dem einst alles BEGANN.'),
 ('n22', 'erzaehler', 'erz_b', 1.35, 'Das Pfeifen wird LEISER.'),
 ('o8', 'otto', 'otto_a', .50, 'Der haut AB.'),
 ('o9', 'otto', 'otto_a', 2.75, 'Der steht HINTER mir, oder?'),
 ('o10', 'otto', 'otto_a', 1.25, 'Kannst du auch HAPPY BIRTHDAY?', ZM(6)),
 ('o11', 'otto', 'otto_b', 1.70, 'NEIN! Hirschfleisch ist AUS. Ab ins BETT!', ZM(7)),
 ('n23', 'erzaehler', 'erz_c', .30, 'Noch nie hatte jemand NEIN zu ihm gesagt.'),
 ('o12', 'otto', 'otto_b', .40, 'Und TÜR zu!', ZM(7)),
 ('n19', 'erzaehler', 'erz_a', .78, 'Und wenn du heute Nacht ein PFEIFEN hörst, ganz weit WEG...'),
]
# Otto verliert nie: welcher freche Spruch das Monster besiegt, woran man die Niederlage sieht und in welchen Einstellungen Otto danach als Sieger zu sehen ist
SIEG = dict(satz='o11', warum='Der Sohn bekam immer, was er wollte. Otto trägt den Hut des Vaters und sagt als Erster Nein', monster='zuckt zurück, schrumpft und schleicht zur Tür hinaus', bilder=['klein', 'raus', 'du'])
LEGENDE = [('verwöhnter Sohn', 'n2', 'sohn'), ('verlangt Essen, Vater kommt mit leeren Händen', 'n3', 'haende'), ('tötet den Vater aus Wut', 'n4', 'wut'), ('Familie erkennt die Tat', 'n5', 'familie'), ('Großvater verflucht ihn', 'n5', 'fluch'), ('Knochen des Vaters im Sack', 'n6', 'last'), ('wandert ruhelos', 'n8', 'grat'), ('übermenschlich groß und dürr', 'n8', 'hain'), ('sein Pfeifen', 'n9', 'pfeifer'), ('klingt nah = weit weg', 'n10', 'fern'), ('klingt fern = ganz nah', 'n12', 'nah'), ('Sack mit den Knochen', 'n15', 'schaedel')]
# Szenenplan: wird VOR der Animation geschrieben. Jede Szene braucht Ort, Handlung, Aufgabe für die Geschichte, Figuren, Sätze, Monster, Kamera und die Verbindung zur nächsten.
def S_(ort, bilder, handlung, aufgabe, figuren, saetze, monster, kamera, weiter): return dict(ort=ort, bilder=bilder.split(), handlung=handlung, aufgabe=aufgabe, figuren=figuren.split(), saetze=saetze.split(), monster=monster, kamera=kamera, weiter=weiter)
SZENENPLAN = [
 S_('altstube', 'hook bild2', 'Otto lauscht mit einer Fackel an einer alten Tür, hinter ihm faltet sich etwas aus der Ecke', 'Hook: Warum merkt er es nicht?', 'otto silbon', 'o1 n1', 'richtet sich lautlos auf, streckt die Hand aus', 'halbnah, dann Totale von der Seite', 'Der Erzähler geht zurück an den Anfang: dasselbe Haus, viele Jahre früher'),
 S_('rancho', 'rancho sohn', 'Der Vater bedient den Sohn, der schlägt ihm den Teller aus der Hand', 'Legende: der verwöhnte Sohn', 'sohn papa', 'n2', 'noch ein Mensch, aber schon grausam', 'Totale des Hauses, dann halbnah', 'Beide gehen ins Haus, es wird Abend'),
 S_('stube', 'tisch leer haende', 'Der Sohn fordert Hirschfleisch, der Vater kommt mit leeren Händen zurück', 'Legende: der Auslöser', 'sohn papa', 'n3', 'schlägt auf den Tisch, ballt die Fäuste', 'halbnah, Blick zur Tür, Detail der leeren Hände', 'Otto hört am Feuer zu und gibt seinen Senf dazu'),
 S_('llanos', 'pizza', 'Otto sitzt am Lagerfeuer in der Ebene, kaut und winkt ab', 'Otto einführen, kurzer Kontrast vor dem Schlimmsten', 'otto', 'o2', 'nur in der Erzählung', 'halbnah', 'Zurück in die Stube, jetzt kippt die Stimmung'),
 S_('stube', 'wut hut familie', 'Schattenriss: Der Sohn stürzt sich auf den Vater, der Hut fällt, die Familie steht in der Tür', 'Legende: die Tat und die Entdeckung', 'sohn papa mutter opa', 'n4 n5', 'wird zum Ungeheuer', 'Schattenspiel, Detail am Boden, Dreiviertelansicht', 'Der Großvater führt ihn hinaus unter den kahlen Baum'),
 S_('fluch', 'fluch last immer', 'Der Großvater schlägt den Stab auf, lädt ihm die Knochen auf und geht', 'Legende: der Fluch und der Sack', 'opa sohn mutter', 'n5 n6', 'bricht unter der Last zusammen', 'Totale, halbnah, Blick an ihm vorbei auf die Familie', 'Otto wird ungeduldig'),
 S_('llanos', 'heckle', 'Otto meckert den Erzähler an, der bleibt ungerührt', 'einziger direkter Wortwechsel, zeigt die Rollen', 'otto', 'o3 n7', 'nur in der Erzählung', 'halbnah von oben', 'Der Erzähler fährt fort: die lange Wanderung'),
 S_('grat', 'grat', 'Ein Umriss mit Sack wandert vor dem Mond', 'Legende: ruhelose Wanderung', 'sohn', 'n8', 'wandert', 'Totale als Schattenriss', 'Jahre vergehen, aus dem Menschen wird etwas anderes'),
 S_('hain', 'hain pfeifer', 'Zwischen Palmen tritt die übergroße Gestalt hervor, dreht den Kopf und pfeift', 'Verwandlung, Name und Pfeifen', 'silbon', 'n8 n9', 'überragt die Palmen, pfeift laut', 'tief von unten, dann heranfahrend', 'Das Pfeifen fliegt über die Ebene bis zu Ottos Feuer'),
 S_('llanos', 'fern horizont nah ruf starrt geht', 'Otto sucht den Pfeifer am Horizont, da steht er schon neben dem Baum', 'Die Regel der Legende sehen und hören', 'otto silbon', 'n10 n11 n12 o5 n13 n14', 'steht erst fern, dann plötzlich nah, kippt den Kopf, kommt näher', 'über die Schulter, Totale, halbnah, tief', 'Mit drei Schritten ist es am Feuer'),
 S_('llanos', 'sack schaedel papa auf', 'Es setzt den Sack ab, ein Schädel rollt zu Otto. Der wird noch frecher, da richtet es sich auf', 'Der Sack, der Höhepunkt der Frechheit, die Lage kippt', 'otto silbon', 'n15 o7', 'setzt den Sack ab, wächst, drückt das Feuer nieder', 'Totale, Detail am Boden, über die Schulter des Monsters, tief', 'Otto greift einen brennenden Ast und geht'),
 S_('llanos', 'los', 'Otto geht mit der Fackel den Weg entlang, hinter ihm steht es auf dem Weg', 'Die Flucht beginnt, er tut noch lässig', 'otto silbon', 'n20', 'steht hinter ihm', 'Kamera fährt rückwärts vor ihm her', 'Der Weg führt ans Wasser'),
 S_('hain', 'lauf', 'Otto rennt am Wasser entlang, zwischen den Palmen steht es schon', 'Jeder Ort gehört ihm', 'otto silbon', 'n20', 'ist schon vor ihm da', 'seitliche Mitfahrt', 'Hinter den Palmen steht ein Haus'),
 S_('ruine', 'haus', 'Das Haus aus der Legende, heute verfallen, mit Grabkreuz. Otto läuft hinein', 'Der Kreis schließt sich: Hier begann alles', 'otto silbon', 'n21', 'ragt hinter dem Dach auf', 'dieselbe Totale wie in der Legende', 'Durch die Tür in die Stube'),
 S_('altstube', 'tuer lausch denkste stille hand merkt dreh beug nein klein raus', 'Otto drückt die Tür zu, setzt sich den Strohhut des toten Vaters auf und merkt zu spät, dass er nicht allein ist. Dann schimpft er mit dem Monster wie ein Vater und schickt es ins Bett', 'Höhepunkt: Stille heißt ganz nah. Otto siegt mit dem ersten Nein im Leben des verwöhnten Sohns', 'otto silbon', 'n22 o8 o9 o10 o11 n23 o12', 'öffnet die Augen, greift um ihn herum, pfeift lautlos, zuckt zurück, schrumpft, schleicht hinaus', 'halbnah, Detail des Huts, frontal, seitlich, Gesicht an Gesicht, über die Schulter', 'Die Tür geht zu, draußen ist es Morgen'),
 S_('hausmorgen', 'du', 'Otto steht mit dem Hut des Vaters und Chips vor dem Haus und schaut zu, wie das Monster davontrottet', 'Otto hat gewonnen, das Monster wandert weiter wie in der Legende', 'otto silbon', 'n19', 'trottet mit hängendem Kopf davon', 'weite Totale an Otto vorbei', 'Der Erzähler wendet sich an den Zuschauer'),
 S_('llanos', 'schluss', 'Leere Ebene bei Nacht, das Pfeifen klingt ganz weit weg, dann schiebt sich sein Gesicht ins Bild', 'Die Regel trifft den Zuschauer, führt in den Hook zurück', 'silbon', 'n19', 'ist beim Zuschauer', 'feste Totale, das Monster kommt zur Kamera', 'Loop: Hört ihr das?'),
]
def ereignisse(T, W, K):
    E = {}; S = []; a = lambda z: T[z]['a']; e = lambda z: T[z]['e']
    def ton(t, n, x, g=1.): S.append((t, n, x, g))
    w = K.wusch; d = K.datei; P = K.pfiff; F = K.fern
    # Hook: fern klingendes Pfeifen, er steht direkt hinter ihm
    ton(.0, 'Pfeifen klingt fern, Hook', (lambda y: y * __import__('numpy').interp(__import__('numpy').arange(len(y)) / 44100, [0, .42, .58, 2.55, 2.8], [1, 1, .28, .28, .8]))(F(P(7, .13, .7))), .28); E['bild2'] = a('n1') - .06; ton(E['bild2'] + .05, 'Gelenk knackt', d('genick', .05, .6, .30)); E['alt'] = a('n2') - .55; ton(E['alt'] - .25, 'Übergang in die Vergangenheit', w(.9, 1400, 110, .7))
    ton(0, 'Lagerfeuer Hook', K.schleife('lagerfeuer', E['alt'] + .1, .13, .05, .3))
    # Vergangenheit
    E['sohn'] = W('n2', 9) - .30; E['teller'] = W('n2', 13) + .10; ton(E['teller'], 'Teller fliegt', w(.25, 500, 2200, .5)); ton(E['teller'] + .42, 'Teller zerbricht', K.ticken(5, .06, .5)); ton(E['alt'] + .2, 'Abendwind', K.schleife('steppenwind', 5.2, .22, .8, .8))
    E['tisch'] = a('n3') - .20; E['faust'] = W('n3', 4) + .10; ton(E['faust'], 'Faust auf den Tisch', K.wumm(.45, 130, 55, .8)); E['leer'] = W('n3', 5) - .15; E['haende'] = W('n3', 10) - .10; ton(E['leer'] + .15, 'Schritte in die Stube', d('dielen', .1, 1.6, .30)); E['otto1'] = a('o2') - .16
    E['wut'] = a('n4') - .28; ton(E['wut'], 'Blut rauscht', w(2.3, 60, 300, .8)); E['sprung'] = W('n4', 2) - .12; ton(E['sprung'], 'Stuhl kippt um', K.wumm(.4, 170, 70, .8)); E['dunkel1'] = W('n4', 6) + .18; ton(E['dunkel1'], 'Kerze erlischt', K.aus(.4)); E['hut'] = E['dunkel1'] + .22; ton(E['hut'] + .42, 'Strohhut fällt', K.plumps(.45)); ton(E['hut'] + .78, 'Hut rollt aus', K.knister(.5), .7)
    E['familie'] = a('n5') - .18; ton(E['familie'] + .05, 'Tür', d('tuerknarzen', .3, 1.2, .25)); E['fluch'] = W('n5', 7) - .30; E['stab'] = W('n5', 10) + .05; ton(E['stab'], 'Stab schlägt auf', K.wumm(1.1, 150, 30, 1.)); ton(E['stab'] + .05, 'Blitz über der Ebene', d('gebruell', 0, 1.6, .25), .5); ton(E['fluch'], 'Wind des Fluchs', K.schleife('steppenwind', a('o3') - E['fluch'], .30, .3, .2))
    E['last'] = a('n6') - .12; E['druck'] = W('n6', 9) - .05; ton(E['druck'], 'Knochen landen auf dem Rücken', d('knochen_auskippen', .05, 1., .55)); ton(E['druck'] + .02, 'er geht in die Knie', K.wumm(.6, 110, 40, .8)); E['immer'] = W('n6', 10) - .22; E['otto2'] = a('o3') - .12
    E['grat'] = a('n8') - .30; ton(E['grat'] + .1, 'Knochen klappern im Gehen', K.ticken(6, .45, .25)); E['hain'] = W('n8', 7) - .16; ton(E['hain'] + .35, 'Schritt im Wasser', K.plumps(.55)); ton(E['hain'] + 1.45, 'zweiter Schritt im Wasser', K.plumps(.6)); E['name'] = a('n9') - .12; E['blick'] = W('n9', 3) - .02; ton(E['blick'], 'Genick ruckt', d('genick', 0, None, .6)); E['pf'] = e('n9') + .10; ton(E['pf'], 'das Pfeifen, laut', K.hall(P(7, .17, .95), .25), .62)
    # Begegnung: laut = weit weg
    E['lager'] = a('n10') - .16; ton(E['lager'] - .1, 'Lagerfeuer Nacht', K.schleife('lagerfeuer', a('n20') - E['lager'] + .2, .20, .3, .8)); ton(E['lager'], 'Grillen', K.grillen(a('n12') - E['lager'] - .55)); E['fern'] = a('n10') - .16; ton(E['lager'] + .05, 'Pfeifen laut vom Horizont', K.hall(P(5, .15, .6), .25), .55); E['leer2'] = a('n11') - .22; ton(e('n11') + .06, 'Pfeifen klingt fern', F(P(5, .14, .6)), .30); E['nah'] = a('n12') - .10; ton(E['nah'] + .06, 'er steht da', K.wumm(.9, 120, 34, .7))
    E['ruf'] = a('o5') - .12; E['starrt'] = a('n13') - .12; E['kipp'] = e('n13') - .15; ton(E['kipp'], 'Kopf kippt', d('genick', .12, None, .7)); E['geht'] = a('n14') - .58
    for i in range(3): ton(E['geht'] + .30 + i * .56, 'schwerer Schritt %d' % (i // 2), K.wumm(.5, 95, 38, .55 + .1 * i))
    E['ab'] = e('n14') + .22; ton(E['ab'] + .55, 'Sack setzt auf', d('knochen_auskippen', .0, 1.1, .6)); E['roll'] = E['ab'] + .78; ton(E['roll'], 'Schädel rollt', K.ticken(7, .13, .4)); E['schaedel'] = a('n15') - .22; E['papa'] = a('o7') - .12
    # Er wächst, das Feuer duckt sich. Otto nimmt einen brennenden Ast und geht.
    E['auf'] = e('o7') + .08; ton(E['auf'] + .05, 'er richtet sich auf', w(1.4, 70, 340, .9)); ton(E['auf'] + .35, 'Gelenke knacken', d('genick', 0, None, .7), .8); ton(E['auf'] + .55, 'Feuer duckt sich', w(.6, 1800, 300, .4)); E['los'] = a('n20') - .12; ton(E['los'] + .1, 'Schritte im Gras', K.ticken(4, .42, .10)); ton(E['los'], 'Nachtwind', K.schleife('steppenwind', a('n21') + .8 - E['los'], .22, .5, .6)); ton(e('n20') - 2.0, 'Pfeifen hinter ihm, fern', F(P(6, .15, .5)), .24)
    E['lauf'] = W('n20', 4) - .15; ton(E['lauf'] + .05, 'Otto rennt am Wasser', d('rennen', 0, 1.9, .42)); ton(E['lauf'] + .7, 'Wasser spritzt', K.plumps(.35)); E['haus'] = a('n21') - .30; E['tuer'] = e('n21') + .10; ton(E['tuer'] + .05, 'alte Tür knarrt', d('tuerknarzen', 0, 1.0, .45)); ton(E['tuer'] + .78, 'Tür schlägt zu', K.wumm(.5, 190, 60, .8)); ton(E['tuer'], 'Fackel knistert', K.schleife('lagerfeuer', a('n19') - .22 - E['tuer'], .12, .2, .3))
    E['lausch'] = a('n22') - .25; ton(e('n22') + .04, 'Pfeifen wird leiser', F(P(5, .15, .5)), .13); E['denkste'] = a('o8') - .12; E['stille'] = e('o8') + .15; ton(E['stille'] + .2, 'Pfeifen kaum zu hören', F(P(7, .15, .6)), .05); E['heb'] = E['stille'] + .35; ton(E['heb'] + .2, 'Strohhut aufgesetzt', K.knister(.35), .8); E['hand'] = E['stille'] + 1.45; ton(E['hand'], 'ein Knochen klickt', K.klick(620, .05, .35)); ton(E['stille'] + .9, 'Herz', K.herz(5, .6, .58)); E['merkt'] = a('o9') - .22; E['dreh'] = e('o9') + .16
    E['beug'] = e('o10') + .10; ton(E['beug'], 'er beugt sich herunter', w(1.1, 300, 70, .7)); ton(E['beug'] + .15, 'Wirbel für Wirbel', d('knochen_bauen', .2, 1.3, .30)); E['stumm'] = E['beug'] + 1.15; E['nein'] = a('o11') - .10; ton(E['nein'] + .22, 'Genick ruckt zurück', d('genick', .05, .7, .5)); ton(W('o11', 1) + .1, 'er schrumpft Wirbel für Wirbel', d('knochen_bauen', .9, 2.2, .26)); ton(W('o11', 6), 'Fuß stampft auf', K.wumm(.35, 150, 60, .7))
    E['klein'] = a('n23') - .18; ton(W('n23', 4) + .35, 'Hut sinkt', w(.5, 500, 140, .35)); E['raus'] = e('n23') + .08; ton(E['raus'], 'Sack schleift hinaus', d('sack_schleifen', .2, 1.5, .35)); E['zu'] = e('o12') + .02; ton(E['zu'] - .05, 'Tür geht leise zu', d('tuerknarzen', .4, .9, .30)); ton(E['zu'] + .38, 'Tür klickt ins Schloss', K.klick(300, .06, .5))
    # Morgen und Schluss
    E['du'] = a('n19') - .22; ton(E['du'], 'Morgenwind', K.schleife('steppenwind', W('n19', 5) - E['du'], .22, .2, .3)); ton(E['du'] + .5, 'Otto kaut Chips', K.knister(.3), .7); E['nacht'] = W('n19', 5) - .12; ton(E['nacht'], 'Grillen am Ende', K.grillen(e('n19') + .35 - E['nacht'], .04)); E['letzt'] = e('n19') + .12; ton(E['letzt'], 'Pfeifen ganz weit weg', F(P(7, .16, .8)), .16); E['rein'] = E['letzt'] + .10
    L = 'musik_legende'; G = 'musik_grusel'; M = [(0, E['alt'] - .1, G, .8, 2, .05, .2), (E['alt'], E['otto1'], L, 1.05, 0, .3, .04), (E['wut'], E['dunkel1'], G, 1.25, 20, .1, .03), (E['hut'] + .5, E['otto2'], L, 1.1, 17, .5, .03), (E['grat'], E['blick'], L, 1.1, 31, .2, .03), (E['lager'] + .1, E['leer2'], 'musik_schleichen', .55, 19, .2, .1), (E['leer2'] + .2, E['ruf'], G, .8, 6, .3, .1), (E['starrt'], E['ab'], G, 1., 12, .1, .1), (E['ab'], E['papa'], L, .9, 40, .3, .05), (E['auf'], E['lauf'], 'musik_spannung', 1.3, 8, .1, .1), (E['lauf'], E['tuer'] + .78, 'musik_jagd', .9, 3, .05, .05), (E['lausch'], E['stille'], G, .8, 26, .3, .2), (E['merkt'], E['dreh'] + .6, G, .9, 31, .2, .3), (E['beug'], E['stumm'], 'musik_spannung', 1.2, 11, .2, .02), (E['klein'] + .1, E['zu'] + .3, 'musik_schleichen', .8, 19, .2, .2), (E['du'] + .1, E['nacht'], L, 1.1, 1, .2, .3)]
    return E, S, M
def W_(T, z, i): return T[z]['worte'][i][1]
def taten(T, E):
    return [(.3, 'faltet sich hinter Otto aus der dunklen Ecke'), (E['bild2'] + .3, 'streckt die Hand nach ihm aus'), (E['teller'], 'Sohn schlägt den Teller weg'), (E['faust'], 'Sohn schlägt auf den Tisch'), (E['haende'] + .3, 'Sohn ballt die Fäuste'), (E['sprung'], 'Sohn springt den Vater an'), (E['stab'], 'Sohn sackt unter dem Fluch zusammen'), (E['druck'], 'bricht unter den Knochen zusammen'), (E['immer'], 'zerrt vergeblich am Sack'), (E['grat'], 'wandert über den Hügelkamm'), (E['hain'] + .3, 'überragt die Palmen'), (E['blick'], 'dreht den Kopf ruckartig her'), (E['pf'], 'pfeift'), (E['fern'], 'steht am Horizont und pfeift laut'), (E['nah'], 'steht plötzlich neben dem Lager'), (E['kipp'], 'legt den Kopf schief'), (E['geht'], 'kommt näher'), (E['ab'], 'setzt den Sack ab'), (E['roll'], 'lässt den Schädel zu Otto rollen'), (E['auf'], 'wächst, das Feuer duckt sich'), (E['los'] + .6, 'steht hinter Otto auf dem Weg'), (E['lauf'] + .8, 'steht zwischen den Palmen'), (E['haus'] + .9, 'steht hinter dem alten Haus'), (E['denkste'] + .3, 'öffnet in der dunklen Ecke die Augen'), (E['hand'], 'greift von hinten um Otto herum'), (E['merkt'] + .5, 'beugt sich über ihn'), (E['beug'], 'kommt mit dem Gesicht ganz nah'), (E['stumm'], 'pfeift, und man hört nichts'), (E['nein'] + .22, 'zuckt vor Ottos Nein zurück'), (W_(T, 'o11', 1) + .1, 'schrumpft zusammen'), (W_(T, 'n23', 4) + .2, 'lässt den Kopf hängen'), (E['raus'] + .1, 'schleicht zur Tür hinaus'), (E['zu'], 'macht leise die Tür zu'), (E['du'], 'trottet davon'), (E['rein'], 'schiebt sich vor die Kamera')]
def spuk(T, E): return [(E['lager'], E['nah']), (E['tuer'], E['hand']), (E['dunkel1'], E['familie']), (E['zu'], E['du']), (E['nacht'], E['rein'])]
def gegenwart(T, E): return [(0, E['alt']), (E['lager'], E['du'])]
ABSICHT = dict(starr=('fern', 'horizont', 'nah', 'starrt', 'hut', 'haende', 'klein', 'du', 'schluss'), sprung=('nah', 'nein', 'haus', 'tuer', 'hut', 'schluss', 'sack', 'lauf', 'immer'))
def LUFT(E): return [(0, 1)]
def anzeige(T, W, E): return dict(titel=[(W('n9', 3), T['n9']['e'] + .8, 'EL SILBÓN', 'DER PFEIFER')])
