"""Otto gegen El Silbón: Einer fehlt. Das Monster zählt jede Nacht seine Knochen, ihm fehlt genau einer, und Otto hat welche.
Z = (Kürzel, Sprecher, Aufnahme, Pause davor, Text, Optionen). an='silbon' = Otto redet mit dem Monster. Lange Pausen davor sind reine Monsterhandlung."""
TIEFE = dict(silbon=2.); TEMPO = dict(otto=1.17, erzaehler=1.2, silbon=1.22, vater=1.12); NACHLAUF = .45; SCHLANK = ('silbon',)      # tiefe Stimme: Bass etwas zurück, damit sie auch am Handylautsprecher trägt
AN = dict(an='silbon')
Z = [
 ('s1', 'silbon', 'sil_a', .45, 'Zweihundertfünf. Einer FEHLT.', dict(tempo=1.38)),
 ('n1', 'erzaehler', 'erz_a', .10, 'Jede Nacht zählt er seine KNOCHEN.'),
 ('o1', 'otto', 'otto_a', .12, "Dann kauf dir 'nen HUND, Alter.", AN),
 ('n2', 'erzaehler', 'erz_a', 1.45, 'Otto! Das ist El SILBÓN!'),
 ('o2', 'otto', 'otto_a', .12, 'Und warum trägt der Omas GARDINE?', AN),
 ('o3', 'otto', 'otto_a', 2.95, 'Hey! LATERNENPFAHL! Geht das auch in SCHÖN?', AN),
 ('n3', 'erzaehler', 'erz_a', .75, 'Pfeift er LAUT, ist er weit weg. Pfeift er LEISE, ist er ganz NAH.'),
 ('n4', 'erzaehler', 'erz_a', .55, 'Otto. Es wird LEISER.'),
 ('o4', 'otto', 'otto_a', .08, 'Klar. Der hat SCHISS vor mir.'),
 ('s2', 'silbon', 'sil_b', 1.05, 'Schöne KNOCHEN.', dict(dauer=1.604, tiefe=.5, g=1.15)),
 ('o5', 'otto', 'otto_a', .16, 'Finger WEG! Die sind ANGEWACHSEN!', AN),
 ('s3', 'silbon', 'sil_b', .35, 'NOCH.', dict(dauer=.946, tiefe=1.)),
 ('n6', 'erzaehler', 'erz_a', .25, 'LAUF, Otto!'),
 ('o6', 'otto', 'otto_a', 3.60, 'Wie macht der DAS?!'),
 ('n7', 'erzaehler', 'erz_a', .45, 'Guck jetzt nicht nach OBEN.'),
 ('o7', 'otto', 'otto_a', 1.10, 'Boah. Putz dir mal die ZÄHNE.', AN),
 ('n8', 'erzaehler', 'erz_a', 1.55, 'Und so endete OTTO.'),
 ('o8', 'otto', 'otto_a', .22, 'Ey! Ich LEBE noch!', dict(dumpf=1, g=1.25)),
 ('n9', 'erzaehler', 'erz_a', .30, 'Psst! VERZÄHLT er sich, muss er von VORN anfangen!'),
 ('o9', 'otto', 'otto_a', .18, 'Ach ECHT?'),
 ('s4', 'silbon', 'sil_a', 1.25, 'Eins. Zwei. DREI.', dict(tempo=1.45)),
 ('o10', 'otto', 'otto_a', .06, 'SIEBZEHN!', AN),
 ('s5', 'silbon', 'sil_a', .10, 'Siebzehn. Achtzehn. NEIN!', dict(tempo=1.4)),
 ('s6', 'silbon', 'sil_a', .85, 'Eins! ZWEI!', dict(nr=1)),
 ('o11', 'otto', 'otto_a', .06, 'Null! Eins! Sieben! SECHS!', dict(an='silbon', tempo=1.25)),
 ('n10', 'erzaehler', 'erz_a', .06, 'Er wird WÜTEND!'),
 ('s7', 'silbon', 'sil_a', .30, 'SCHLUSS!', dict(tempo=1.05)),
 ('s8', 'silbon', 'sil_a', 1.00, 'Zweihundertfünf. Und DU.', dict(tempo=1.45)),
 ('s9', 'silbon', 'sil_a', 1.65, 'ZWEIHUNDERTSECHS.', dict(tempo=1.15)),
 ('s10', 'silbon', 'sil_b', 2.30, 'PAPA?', dict(dauer=.693, tiefe=0)),
 ('v1', 'vater', 'vat_a', .22, 'Zwanzig JAHRE im SACK?!'),
 ('s11', 'silbon', 'sil_a', .06, 'Ich kann das ERKLÄREN!'),
 ('v2', 'vater', 'vat_a', .06, 'Ab nach HAUSE!'),
 ('v3', 'vater', 'vat_a', 1.05, 'Und DU: BETT!'),
 ('o12', 'otto', 'otto_a', .28, 'JAWOHL.'),
 ('n11', 'erzaehler', 'erz_a', .55, 'Und Otto schlief friedlich EIN.'),
 ('n12', 'erzaehler', 'erz_a', .60, 'Otto. Ist das die KEULE?'),
 ('o13', 'otto', 'otto_a', .15, 'Ich hatte HUNGER.'),
 ('s12', 'silbon', 'sil_b', 1.40, 'Einer FEHLT.', dict(dauer=1.449, tiefe=1.)),
]
def ereignisse(T, W, K):
    E = {}; S = []; a = lambda z: T[z]['a']; e = lambda z: T[z]['e']
    def ton(t, n, x, g=1.): S.append((t, n, x, g))
    w = K.wusch; d = K.datei
    # 1 Flur: zählen, aufrichten, Licht aus
    ton(.05, 'Kralle tippt auf Knochen', K.ticken(7, .27, .5)); E['luecke'] = W('s1', 1) - .1; ton(E['luecke'], 'Kralle klopft ins Leere', K.schritt(230, .4))
    E['schau'] = e('o1') + .12; ton(E['schau'], 'Genick knackt', d('genick', 0, None, .75)); E['hoch'] = E['schau'] + .50; ton(E['hoch'], 'Knochen fliegen in den Sack', d('knochen_bauen', .1, 1.1, .45)); ton(E['hoch'] + .05, 'Er richtet sich auf', w(1.0, 90, 420, .8)); E['schief'] = e('o2') + .22; ton(E['schief'], 'Kopf kippt', d('genick', .15, None, .8)); E['aus'] = E['schief'] + .62
    for i in range(4): ton(E['aus'] + i * .17, 'Lampe aus %d' % (i // 2), K.aus(.55))
    E['weg'] = E['aus'] + .95; ton(E['weg'], 'er verschwindet', w(.35, 1800, 120, .8))
    # 2 Fenster und Laternen: das Pfeifen wird leiser, er kommt näher
    E['zimmer'] = E['weg'] + .28; ton(E['zimmer'] + .05, 'Pfiff laut und fern', K.hall(K.pfiff(7, .085, .42)), .62); E['naht'] = e('o3') + .12; ton(E['naht'] + .05, 'Genick fern', d('genick', .05, .7, .5)); J = [W('n3', 2) - .04, W('n3', 6) + .12, W('n3', 9) - .04, W('n3', 13) - .05]; E.update(j1=J[0], j2=J[1], j3=J[2], j4=J[3]); ton(J[0], 'Pfiff am Hügel', K.hall(K.pfiff(5, .07, .3)), .42); ton(J[1], 'Laterne aus', K.aus(.5)); ton(J[2], 'Pfiff leise', K.hall(K.pfiff(4, .09, .3)), .13); ton(J[3] - .03, 'plötzlich da', K.wumm(.9, 150, 36, .9))
    E['arm'] = e('o4') + .25; ton(a('n4') + .1, 'Herzschlag', K.herz(4, .55)); ton(E['arm'], 'Krallen auf Stoff', K.knister(.8)); E['zu'] = a('s2') - .12; ton(E['zu'], 'er packt zu', K.plumps(.55)); E['los'] = a('n6') - .10; ton(E['los'] + .1, 'Otto springt', w(.3, 300, 1500, .5))
    # 3 Flucht: Er geht nie, er ist schon da
    R = e('n6') - .25; E['renn'] = R; ton(R, 'Otto rennt', d('rennen', 0, 1.25, .45)); E['tuer1'] = R + 1.05; ton(E['tuer1'] + .12, 'Tür auf', d('tuerknarzen', .35, .9, .4)); ton(E['tuer1'] + .32, 'Schreck', K.wumm(.8, 170, 33, .9)); E['zu1'] = E['tuer1'] + 1.0; ton(E['zu1'], 'Tür knallt', K.wumm(.35, 220, 70, .8)); E['tuer2'] = E['zu1'] + .22; ton(E['tuer2'], 'Otto rennt zurück', d('rennen', .3, 1.2, .4)); E['hand2'] = E['tuer2'] + .55; ton(E['hand2'], 'zweite Tür', d('tuerknarzen', .8, 1.4, .35)); ton(E['hand2'] + .25, 'Genick im Türspalt', d('bonk', 0, .3, .35)); E['mitte'] = a('o6') - .16
    ton(e('o6') + .05, 'Pfiff ganz nah', K.hall(K.pfiff(5, .15, .5), .2), .07); E['oben'] = e('n7') + .28; ton(E['oben'] - .05, 'er hängt von der Decke', w(.28, 200, 3200, .9)); ton(E['oben'] + .12, 'Schlag', K.wumm(1.0, 190, 30, .9)); E['grins'] = e('o7') + .10; ton(E['grins'], 'Kiefer klappt auf', K.reiss(.4)); ton(E['grins'] + .15, 'Gebrüll', d('gebruell', 0, 1.3, .75)); E['stulp'] = E['grins'] + 1.00; ton(E['stulp'], 'Sack drüber', w(.35, 1500, 150, .8)); ton(E['stulp'] + .22, 'Sack landet', K.plumps(.8)); E['schleif'] = a('n8') - .30; ton(E['schleif'], 'Sack schleift', d('sack_schleifen', 0, 3., .5)); ton(E['schleif'] + .1, 'Pfiff zufrieden', K.hall(K.pfiff(6, .12, .3)), .22); E['tritt'] = a('o8') - .05; ton(E['tritt'], 'Otto strampelt', K.schritt(150, .5)); E['innen'] = a('n9') - .12; ton(E['innen'] + .1, 'Knochen klappern', K.ticken(5, .11, .25))
    # 4 Küche: zählen, stören, Wut, Keule
    E['kipp'] = e('o9') + .22; ton(E['kipp'] + .12, 'Sack ausgeschüttet', d('knochen_auskippen', 0, 1.5, .7)); ton(a('s4') - .05, 'zählt auf Fliesen', K.ticken(3, .5, .45)); E['nein'] = W('s5', 2) - .03; ton(E['nein'], 'Knochen weggefegt', d('knochen_auskippen', .9, 2., .6)); ton(E['nein'] + .05, 'Faust auf Boden', K.wumm(.6, 110, 40, .9)); E['neu'] = E['nein'] + .62; ton(E['neu'] + .05, 'hastig sortiert', K.ticken(8, .09, .4)); E['wut'] = a('n10') - .06; ton(E['wut'] + .1, 'Knurren', K.tp(d('gebruell', .3, 1.9, .6), 420), 1.2); ton(E['wut'] + .3, 'Geschirr zittert', K.ticken(14, .06, .18)); E['pack'] = a('s7') - .05; ton(E['pack'], 'er schießt vor', w(.25, 200, 3000, .9)); ton(E['pack'] + .2, 'gegen den Kühlschrank', K.wumm(.6, 140, 50, .9)); ton(e('s7') + .1, 'zählt rasend', K.ticken(12, .07, .4)); E['und'] = W('s8', 1) - .05; E['griff'] = e('s8') + .15; ton(E['griff'] + .05, 'Kühlschrank auf', d('kuehlschrank', .7, 2., .35)); E['keule'] = E['griff'] + .85; ton(E['keule'], 'Keule klatscht in die Kralle', K.plumps(.7)); ton(E['keule'] + .25, 'Kopf kippt ratlos', K.klick(480, .06, .35)); E['leg'] = e('s9') + .05; ton(E['leg'] + .1, 'legt sie dazu', K.klick(320, .08, .4)); E['bau'] = E['leg'] + .35; ton(E['bau'], 'Knochen setzen sich zusammen', d('knochen_bauen', 0, 2.4, .7)); ton(E['bau'] + 1.55, 'Papa steht', K.wumm(.5, 130, 55, .7)); E['ohr'] = a('v2') - .05; ton(W('v2', 2), 'am Ohr gepackt', K.reiss(.2)); E['zieh'] = e('v2') - .15; ton(E['zieh'], 'Monster stolpert mit', d('monsterlauf', .2, 1.3, .45)); E['dreh'] = a('v3') - .32
    # 5 Bett
    E['kind'] = a('n11') - .22; E['biss'] = e('n11') + .18; ton(E['biss'], 'Schmatzen', K.knister(.28)); ton(E['biss'] + .32, 'noch ein Bissen', K.plumps(.18)); E['finster'] = e('o13') + .16; ton(E['finster'] + .28, 'Licht aus', K.klick(700, .05, .4)); E['lampe'] = E['finster'] + .30; ton(E['finster'] + .45, 'Pfiff unterm Bett', K.hall(K.pfiff(5, .13, .45), .15), .06); E['augen'] = E['finster'] + .95
    G = 'musik_grusel'; X = 'musik_spannung'; C = 'musik_schleichen'; M = [(0, E['schau'], G, .8, 2, .05, .05), (E['hoch'], E['schief'], G, 1., 12, .2, .03), (E['aus'], E['weg'] + .1, X, 1., 8, .1, .05), (a('o3') - .05, E['naht'], C, .8, 0, .05, .03), (E['naht'] + .1, E['j4'] - .05, G, 1., 20, .3, .03), (a('n4') + .1, e('o4'), C, .7, 19, .1, .05), (e('s2') - .1, E['los'], G, .9, 30, .2, .05), (E['los'], E['mitte'] - .1, 'musik_jagd', 1.1, 0, .03, .04), (a('n7') - .1, E['oben'] - .1, X, 1., 6.5, .2, .02), (E['oben'] + .4, E['grins'], G, .9, 33, .2, .03), (E['schleif'] + .3, E['innen'], C, .7, 32, .2, .1), (E['innen'], E['kipp'], X, .7, 2.5, .2, .1), (a('s4'), E['nein'], C, .9, 45, .05, .02), (E['neu'], E['wut'], 'musik_jagd', .9, 6, .05, .03), (E['wut'], E['pack'], X, 1.1, 9, .1, .02), (E['pack'] + .3, E['leg'], G, 1.1, 24, .1, .1), (E['bau'], a('s10') - .15, X, .9, 7, .2, .05), (a('v1'), E['kind'], 'musik_jagd', .8, 9.6, .05, .1), (E['kind'] + .1, E['finster'] + .28, C, .6, 50, .2, .02), (E['lampe'] + .2, e('s12') + .4, G, 1., 2, .3, .05)]
    return E, S, M
def taten(T, E):
    """Eigene Handlungen des Monsters, die die Lage verändern. qualitaet.py prüft Zahl und Abstand."""
    return [(.1, 'zählt seine Knochen, einer fehlt'), (E['schau'], 'dreht den Kopf knackend zu Otto'), (E['hoch'], 'richtet sich bis unter die Decke auf'), (E['schief'], 'legt den Kopf schief und löscht die Lampen'), (E['weg'], 'ist verschwunden'), (E['zimmer'], 'pfeift laut unter der fernen Laterne'), (E['naht'], 'hört auf zu pfeifen und starrt'), (E['j2'], 'springt eine Laterne näher'), (E['j3'], 'hockt auf dem Zaun'), (E['j4'], 'ist direkt vor dem Fenster'), (T['n4']['a'] + .6, 'schiebt sich lautlos hinter Otto hoch'), (E['arm'], 'greift hinter Otto durchs Fenster'), (E['zu'], 'packt Ottos Arm'), (T['s3']['a'], 'droht'), (E['tuer1'], 'steht hinter der ersten Tür'), (E['hand2'], 'kommt aus der zweiten Tür'), (E['mitte'] + .9, 'streckt die Arme von der Decke herunter'), (E['oben'], 'hängt von der Decke'), (E['grins'], 'reißt das Maul auf'), (E['stulp'], 'stülpt Otto den Sack über'), (E['schleif'], 'schleift ihn davon'), (E['kipp'], 'kippt den Sack aus'), (T['s4']['a'], 'zählt auf den Fliesen'), (E['nein'], 'fegt die Knochen weg'), (E['neu'], 'zählt von vorn'), (E['wut'], 'bäumt sich auf'), (E['pack'], 'drückt Otto an den Kühlschrank'), (E['und'], 'will Ottos Knochen'), (E['keule'], 'hält die Keule in der Kralle'), (E['leg'], 'legt sie dazu'), (T['s10']['a'], 'schrumpft vor seinem Papa'), (E['zieh'], 'wird am Ohr abgeführt'), (E['biss'] + .75, 'blinzelt unter dem Bett'), (E['augen'], 'kriecht unter dem Bett hervor')]
def spuk(T, E):
    """Zeiten, in denen das Monster nur zu hören oder zu ahnen ist (Pfeifen, Licht, Sack). Zählt als Präsenz."""
    return [(E['zimmer'], E['naht']), (E['mitte'], E['oben']), (E['innen'], E['kipp']), (E['finster'], E['augen'])]
ABSICHT = dict(starr=('naht',), sprung=('dunkel', 'naht', 'tuer1', 'tuer2', 'kipp', 'ende'))      # gewollt: Es steht völlig reglos und ist plötzlich woanders
def LUFT(E): return [(0, 1)]
def anzeige(T, W, E): return dict(titel=[(W('n2', 3), T['n2']['e'] + .1, 'EL SILBÓN', '')])
