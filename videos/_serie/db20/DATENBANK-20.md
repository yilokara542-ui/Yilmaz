# THE LAST NIGHT – 20 KAMMERN: Monster, Gegenstände, Kombinationen

Feste Datenbank (Auftrag 18.12.2026). Quelle: `monsters.json`, `items.json`, `combos.json` (aus `combos_src.py`).
Zeichnungen: `../beasts.py` (Monster), `../relics.py` (Gegenstände). Designbogen: `DESIGNBOGEN-MONSTER.png`, `DESIGNBOGEN-ITEMS.png`.
Prüfung: `python3 -m unittest test_db20`. Ziehung: `python3 draw20.py --episode N` (gespeichert in `draws20.json`).

**Urheberrecht:** Die genannten Filme und Spiele dienen nur als Archetyp-Inspiration. Jede Figur hat im Feld *Abgrenzung* festgehalten, welche Erkennungsmerkmale bewusst fehlen.

## Übersicht

| Kammer | Monster | Bedrohung | Fähigkeit | Schwäche | starke Gegenstände |
|---|---|---|---|---|---|
| K-01 | **THE LAUGHING MAN** | ▲▲▲▲▲ | Verwandelt sich in eine vertraute Person (Wachmann, Freund). Nur die roten Schuhe bleiben gleich. | Sein Schatten verwandelt sich nie mit: Im Licht wirft er immer den Schatten eines Clowns. | TASCHENLAMPE, POLAROIDKAMERA |
| K-02 | **THE TALL ONE** | ▲▲▲▲▲ | Dehnt den Raum: Wenn er nah ist, werden Gänge länger und Türen weiter weg. | Wo eine Uhr tickt, kann er den Raum nicht dehnen. Gezählte Zeit hält den Raum fest. | STOPPUHR |
| K-03 | **THE HOLLOW SISTER** | ▲▲▲▲ | Ihr Gebet löscht jedes Licht im Raum. | Ein Glockenschlag zwingt sie in Gebetsstarre (3 Sekunden pro Schlag). | SILBERNE GLOCKE |
| K-04 | **THE BROKEN MASCOT** | ▲▲▲ | Läuft eine programmierte Route und öffnet jede Tür auf ihr. Lockt mit einem Kinderlied aus dem Lautsprecher. | Seine alte Show-Melodie zwingt ihn zur Tanzroutine (10 Sekunden Stillstand am Platz). | SPIELUHR, SICHERHEITSSCHLOSS |
| K-05 | **THE ABOMINATION** | ▲▲▲▲ | Rammt durch Wände und Türen in gerader Linie. | Links blind (Auge zugewachsen). Nach einem Ansturm braucht er 3 Sekunden, um sich zu drehen. | SANDUHR |
| K-06 | **THE NIGHTMARE** | ▲▲▲▲ | Schattensprung: Er taucht in jedem dunklen Bereich auf. | Er kann nicht in Licht springen. Ein beleuchteter Kreis ist sicher, solange das Licht hält. | TASCHENLAMPE, ENERGIEKRISTALL |
| K-07 | **THE WEEPING GIRL** | ▲▲▲ | Für Augen unsichtbar: Man sieht nur ihre Tränenspur. Wer sich nach ihrem Weinen umdreht, wird markiert. | Ein Wiegenlied beruhigt sie, dann hört sie auf zu suchen. | SPIELUHR, GEISTERLATERNE |
| K-08 | **THE CRAWLER** | ▲▲▲▲ | Spürt jede Erschütterung im Boden und erreicht dich durch Schächte und Decken. | Blind: Wer lautlos geht, ist für ihn nicht da. | SCHATTENFEDER |
| K-09 | **THE PORCELAIN DOLL** | ▲▲▲▲ | Bewegt sich nur, wenn niemand sie ansieht. | Solange man sie sieht, auch indirekt in einem Spiegel, ist sie erstarrt. | SPIEGEL |
| K-10 | **THE MIMIC** | ▲▲▲▲ | Ahmt jede Stimme nach, die es gehört hat, und ruft dich damit. | Über Funk ist es stumm: Seine nachgeahmten Stimmen kommen nie im Funkgerät an, echte schon. | FUNKGERÄT |
| K-11 | **THE HOLLOW DEER** | ▲▲▲ | Kommt näher, solange du still stehst. | Kann fließendes Wasser nicht überqueren. | ENERGIEFLASCHE |
| K-12 | **THE DROWNED** | ▲▲▲ | Reist durch jedes Wasser: Pfütze, Becken, Rohr. | Auf trockenem Boden wird er nach zehn Schritten langsam. Strom im Wasser treibt ihn zurück. | ENERGIEKRISTALL |
| K-13 | **THE WIDOW** | ▲▲▲▲ | Spannt unsichtbare Fäden. Jede Berührung meldet ihr, wo du bist. | Vibration lockt sie: Ein Glockenton an einem Faden lässt sie dorthin rennen. | GEISTERLATERNE, SILBERNE GLOCKE |
| K-14 | **THE SCARECROW** | ▲▲▲ | Tarnung: Er steht reglos zwischen echten Vogelscheuchen. Wer an ihm vorbeigeht, verliert ihn aus dem Blick. | Sein Glutherz erlischt bei Wasser. Er meidet Regen und Pfützen. | BLUTKRISTALL |
| K-15 | **THE HORNED KING** | ▲▲▲▲▲ | Befiehlt anderen Kreaturen: In seiner Nähe werden sie schneller und wütender. Waffen prallen an der Rüstung ab. | Die Rüstung ist leer. Der Glutstein im Rücken ist sein einziger Kern. | POLAROIDKAMERA, SCANNER |
| K-16 | **THE DOCTOR** | ▲▲▲▲ | Hört deinen Herzschlag durch Wände und folgt dem schnellsten Puls. | Er holt nur 'Kranke': Wer ruhig atmet und volle Kraft hat, ist für ihn kein Patient. | ENERGIEFLASCHE |
| K-17 | **THE MACHINE** | ▲▲▲▲ | Scannt Wärme und Bewegung und verriegelt Türen per Funk. | Nach einer Funkstörung muss er neu kalibrieren (2 Sekunden blind). | FUNKGERÄT, ALTER SCHLÜSSEL |
| K-18 | **THE GRINNER** | ▲▲▲▲ | Sein Blick lähmt: Wer ihm in die Augen sieht, erstarrt für drei Sekunden. | Grelles Blitzlicht blendet ihn (5 Sekunden). | POLAROIDKAMERA |
| K-19 | **THE RAVEN** | ▲▲▲ | Ihre Raben sind ihre Augen: Sie sieht jeden Ort, an dem ein Rabe sitzt. | Sie folgt allem, was glänzt und klingt. | SILBERNE GLOCKE |
| K-20 | **THE FORGOTTEN** | ▲▲▲▲▲ | Löscht Erinnerungen: Wer es sieht, vergisst den Weg, den er gekommen ist. | Es kann nicht nehmen, was nicht im Kopf ist: Ein Kompass führt trotzdem nach draußen. | KOMPASS |

## Phase 1: Steckbriefe der Monster

### K-01 · THE LAUGHING MAN

- **Archetyp:** Horror-Clown / Gestaltwandler
- **Erscheinungsbild:** Hagerer Clown mit kreidebleichem, rissigem Schminkgesicht, schwarzen Rauten um die Augen, gelblichem Grinsen und kleinem schwarzem Melonenhut. Schachbrett-Anzug in verblichenem Mintgrün und Knochenweiß, schwarze Halskrause, weiße Handschuhe, viel zu große rote Schuhe.
- **Größe und Proportionen:** 2,10 m, sehr lange Arme und Beine, schmaler Oberkörper, Kopf leicht zu groß
- **Farbpalette:** #e9e2d0 Knochenweiß, #7fb8a4 Mint, #14161a Schwarz, #a3242c Schuhrot, #d9c46a Zahngelb
- **Besondere Merkmale:** rote Riesenschuhe bleiben bei jeder Verwandlung gleich; Riss quer über die Schminke; Hut sitzt schief
- **Bewegung:** unberechenbar: friert mitten im Schritt ein, springt dann ruckartig zur Seite, Kopf kippt bis 40°, tänzelnder Seitschritt
- **Persönlichkeit:** verspielt, geduldig, genießt Angst mehr als die Jagd
- **Fähigkeit:** Verwandelt sich in eine vertraute Person (Wachmann, Freund). Nur die roten Schuhe bleiben gleich.
- **Schwäche:** Sein Schatten verwandelt sich nie mit: Im Licht wirft er immer den Schatten eines Clowns.
- **Bedrohung (1–5):** 5
- **Sounddesign:** rückwärts laufendes Kichern, quietschende Gummisohlen, ein einzelner Hupton
- **Animation:** Idle: Kopf ruckt in drei Stufen schief, Finger trommeln; Auftritt: steht still, dann ein Sprung zur Seite; Verwandlung: Glitch-Überblendung, Schuhe bleiben
- **Abgrenzung:** keine orangen Haare, kein silberner Anzug, kein Ballon, keine roten Linien über den Augen

### K-02 · THE TALL ONE

- **Archetyp:** Gesichtsloser Riese im Anzug
- **Erscheinungsbild:** Extrem großer, schmaler Mann im schwarzen Anzug mit schmaler grauer Krawatte. Glatter, graublasser Kopf ohne Gesicht, nur eine feine senkrechte Naht. Zu lange Arme mit grauen Händen, die bis zu den Knien reichen.
- **Größe und Proportionen:** 2,80 m, Arme 1,6-fache Länge, Kopf klein im Verhältnis
- **Farbpalette:** #0f1014 Anzugschwarz, #9aa0a8 Hautgrau, #3c4250 Krawatte, #cfe3ff Rauschblau
- **Besondere Merkmale:** Naht über dem Kopf; Elektronik in seiner Nähe rauscht blau; keine Füße sichtbar, die Hosenbeine enden im Nebel
- **Bewegung:** fast regungslos: gleitet ohne Schritte, neigt nur den Kopf sehr langsam; ist nach jedem Lichtflackern ein Stück näher
- **Persönlichkeit:** kalt, beobachtend, unendlich geduldig
- **Fähigkeit:** Dehnt den Raum: Wenn er nah ist, werden Gänge länger und Türen weiter weg.
- **Schwäche:** Wo eine Uhr tickt, kann er den Raum nicht dehnen. Gezählte Zeit hält den Raum fest.
- **Bedrohung (1–5):** 5
- **Sounddesign:** tiefes Rauschen, das lauter wird, wenn er näher ist; ein Ton wie ein gedehnter Atemzug
- **Animation:** Idle: Kopf neigt sich in 4 s um 8°, Finger strecken sich einzeln; Auftritt: erscheint zwischen zwei Lichtflackern näher; Raumdehnung: Hintergrund zoomt weg
- **Abgrenzung:** keine Tentakel, keine Krawatte in Rot, eigener Name; Archetyp 'gesichtsloser Mann' ist allgemein

### K-03 · THE HOLLOW SISTER

- **Archetyp:** Nonnengestalt
- **Erscheinungsbild:** Schwebende Nonne in aschgrauem, bodenlangem Habit mit violettem Unterkleid. Ein grauer Schleier hängt VOR dem Gesicht, darunter nur Schwärze. Gesprungener weißer Kragen, gefaltete graue Hände mit einer Kette aus alten Schlüsseln.
- **Größe und Proportionen:** 1,90 m, schwebt 20 cm über dem Boden, schmal und gerade wie eine Säule
- **Farbpalette:** #6c6a72 Aschgrau, #3a2a4a Violett, #ece6da Kragenweiß, #f2c96a Kerzengelb
- **Besondere Merkmale:** Schleier vor dem Gesicht; Schlüsselkette; Saum löst sich in Rauch auf; Kerzen erlöschen in ihrer Nähe
- **Bewegung:** gleitet auf fester Höhe, Hände gefaltet; plötzliche Drehung des Kopfes, ohne dass der Körper folgt
- **Persönlichkeit:** streng, stumm, betet unaufhörlich
- **Fähigkeit:** Ihr Gebet löscht jedes Licht im Raum.
- **Schwäche:** Ein Glockenschlag zwingt sie in Gebetsstarre (3 Sekunden pro Schlag).
- **Bedrohung (1–5):** 4
- **Sounddesign:** leises Summen eines Chors, Flüstern ohne Worte, Zischen erlöschender Kerzen
- **Animation:** Idle: schwebt auf und ab (3 s), Schleier weht; Gebet: Hände heben sich, Lichter erlöschen nacheinander; Starre: Rucken und Stillstand
- **Abgrenzung:** kein weißes Dämonengesicht, keine gelben Augen, kein schwarz-weißes Habit-Design einer Filmfigur

### K-04 · THE BROKEN MASCOT

- **Archetyp:** Kaputtes mechanisches Maskottchen
- **Erscheinungsbild:** Elefanten-Maskottchen PEPPO eines geschlossenen Freizeitparks: verblichenes Babyblau-Fell, ein Ohr abgerissen, darunter Metallgestänge. Der Rüssel hängt schlaff, ein Glasauge hängt am Kabel. Gestreifte Weste mit Namensschild 'PEPPO', Lautsprecher im Bauch.
- **Größe und Proportionen:** 2,00 m, rund und schwer, kurze Beine, große Hände mit drei Fingern
- **Farbpalette:** #8fb3c9 Babyblau, #e7d9b8 Bauch, #c84f3c Westenrot, #f2d26b Westengelb, #5a5f66 Metall
- **Besondere Merkmale:** abgerissenes linkes Ohr mit Metall; hängendes Auge; Lautsprecher spielt verzerrte Musik; Namensschild PEPPO
- **Bewegung:** mechanisch und ruckartig: Kopf dreht sich in Rasterschritten, Servos stottern, erstarrt mitten in einer Tanzpose
- **Persönlichkeit:** folgt seinem alten Show-Programm, freundlich-tödlich
- **Fähigkeit:** Läuft eine programmierte Route und öffnet jede Tür auf ihr. Lockt mit einem Kinderlied aus dem Lautsprecher.
- **Schwäche:** Seine alte Show-Melodie zwingt ihn zur Tanzroutine (10 Sekunden Stillstand am Platz).
- **Bedrohung (1–5):** 3
- **Sounddesign:** Servo-Surren, metallische Schritte, verzerrtes Jingle 'Peppo ist da'
- **Animation:** Idle: Kopf in 15°-Schritten, Arm hebt sich ruckartig zum Winken; Tanz: Schritt-Klatsch-Drehung im Takt; Defekt: Funken aus dem Ohr
- **Abgrenzung:** kein Bär, kein Hase, kein Fuchs, kein Huhn; kein Zylinder, keine Fliege; eigener Park und Name

### K-05 · THE ABOMINATION

- **Archetyp:** Laborexperiment / Mutant
- **Erscheinungsbild:** Massiger, schiefer Koloss mit buckligem Rücken. Der rechte Arm ist riesig und mit Knochenplatten bedeckt, der linke klein und dünn. Grünlich leuchtende Wucherung an der Brust. Gerissene Laborfesseln an Handgelenk und Hals, Etikett 'TEST 05'.
- **Größe und Proportionen:** 2,60 m, extrem asymmetrisch: rechte Seite doppelt so breit
- **Farbpalette:** #b4a29a Grau-Rosa, #c6e85a Galle-Grün, #6b3b2a Rost, #f1ead8 Knochen
- **Besondere Merkmale:** linkes Auge zugewachsen; leuchtendes Herz in der Brust; Fesselreste mit Etikett TEST 05
- **Bewegung:** schwer und schleppend, zieht den großen Arm über den Boden; plötzlicher Ansturm in gerader Linie
- **Persönlichkeit:** wütend, verwirrt, sucht die Menschen, die ihn gebaut haben
- **Fähigkeit:** Rammt durch Wände und Türen in gerader Linie.
- **Schwäche:** Links blind (Auge zugewachsen). Nach einem Ansturm braucht er 3 Sekunden, um sich zu drehen.
- **Bedrohung (1–5):** 4
- **Sounddesign:** nasses Atmen, Knacken von Knochenplatten, dumpfe Bodenschläge
- **Animation:** Idle: Atmen hebt den Buckel, Herz pulsiert grün; Ansturm: Vorneigen, Sprint, Aufprall mit Staub; Drehung: langsam und schwerfällig
- **Abgrenzung:** eigenes Design, keine Tyrant-/Nemesis-Merkmale (kein Trenchcoat, kein Raketenwerfer, kein Tentakelarm)

### K-06 · THE NIGHTMARE

- **Archetyp:** Hutmann aus der Schlafparalyse-Folklore
- **Erscheinungsbild:** Schattengestalt in langem Mantel mit breitkrempigem, verbeultem Hut. Kein Gesicht, nur zwei winzige violette Lichtpunkte unter der Krempe. Der Mantelsaum zerfasert in Schattenfäden.
- **Größe und Proportionen:** 2,20 m, schmale Schultern, Mantel weit ausgestellt
- **Farbpalette:** #0a0a12 Schattenschwarz, #2b2440 Nachtviolett, #b07cff Augenviolett, #3b3550 Rauch
- **Besondere Merkmale:** Hut mit Delle; nur Augenpunkte; Schattenfäden am Saum; wirft selbst keinen Schatten
- **Bewegung:** springt von Schatten zu Schatten (Verwischen, Auftauchen), schreitet sonst lautlos; der Hut kippt langsam nach vorn
- **Persönlichkeit:** lauernd, still, steht am Bettende und wartet
- **Fähigkeit:** Schattensprung: Er taucht in jedem dunklen Bereich auf.
- **Schwäche:** Er kann nicht in Licht springen. Ein beleuchteter Kreis ist sicher, solange das Licht hält.
- **Bedrohung (1–5):** 4
- **Sounddesign:** tiefes Brummen, Rascheln von Stoff, ein Knarzen wie Dielen
- **Animation:** Idle: Saumfäden wehen, Augen glimmen; Sprung: Gestalt zerfällt zu Rauch und setzt sich woanders zusammen; Licht: weicht zurück, Fäden ziehen sich ein
- **Abgrenzung:** kein Zylinder, kein blasses Gesicht, keine Klauen, kein gestreifter Pullover; Hutmann-Folklore ist allgemein

### K-07 · THE WEEPING GIRL

- **Archetyp:** Schwebender Geist
- **Erscheinungsbild:** Schwebendes Mädchen in nassem, grauweißem Nachthemd. Sehr lange schwarze Haare hängen vor dem Gesicht. Unter den Haaren laufen schwarze Tränen und hinterlassen Tropfspuren. Nackte Füße, die den Boden nie berühren.
- **Größe und Proportionen:** 1,40 m, schwebt 40 cm hoch, Haare bis zu den Knien
- **Farbpalette:** #d9dde0 Nachthemd, #08090c Haar, #20242c Tränenschwarz, #9fc4d8 Geisterblau
- **Besondere Merkmale:** Haare bewegen sich wie unter Wasser; schwarze Tropfspur; man hört sie immer hinter sich
- **Bewegung:** schwebend und schwankend, gleitet auch rückwärts; Haare wehen langsam, Füße hängen schlaff
- **Persönlichkeit:** traurig, verloren, sucht jemanden, der sich umdreht
- **Fähigkeit:** Für Augen unsichtbar: Man sieht nur ihre Tränenspur. Wer sich nach ihrem Weinen umdreht, wird markiert.
- **Schwäche:** Ein Wiegenlied beruhigt sie, dann hört sie auf zu suchen.
- **Bedrohung (1–5):** 3
- **Sounddesign:** leises Schluchzen hinter dir, Tropfen, eine Melodie, die sie summt
- **Animation:** Idle: 2 s Schweben, Haarsträhnen wellen; Tränen tropfen in Abständen; Markieren: Haare öffnen sich einen Spalt
- **Abgrenzung:** Yūrei-Folklore allgemein; kein Brunnen, kein Videoband, kein bekanntes Filmmotiv

### K-08 · THE CRAWLER

- **Archetyp:** Riesen-Insekt
- **Erscheinungsbild:** Gepanzerte Riesenkreatur zwischen Tausendfüßer und Käfer: ockerschwarze Panzerplatten, zwölf spitze Beine, Mandibeln und orange glühende Atemlöcher an den Seiten. Der Kopf hat keine sichtbaren Augen.
- **Größe und Proportionen:** 4 m lang, 1,2 m hoch, flach und breit
- **Farbpalette:** #2a2116 Panzerschwarz, #a8762a Ocker, #ff8a2a Glühorange, #d8c9a0 Mandibel
- **Besondere Merkmale:** keine Augen; glühende Atemlöcher; weiche Stelle unter der dritten Platte
- **Bewegung:** schnell und vielgliedrig, Beine laufen in Wellen; klettert an Wänden und Decken; erstarrt mit zitternden Fühlern
- **Persönlichkeit:** Instinkt, Jagdtrieb, kein Verstand
- **Fähigkeit:** Spürt jede Erschütterung im Boden und erreicht dich durch Schächte und Decken.
- **Schwäche:** Blind: Wer lautlos geht, ist für ihn nicht da.
- **Bedrohung (1–5):** 4
- **Sounddesign:** schnelles Klicken, Schaben von Panzer auf Metall, Zischen der Atemlöcher
- **Animation:** Idle: Fühler tasten, Atemlöcher pulsieren; Lauf: Beinwelle von vorn nach hinten; Lauschen: Körper flach, alles erstarrt
- **Abgrenzung:** eigenes Wesen, keine bekannte Spielkreatur

### K-09 · THE PORCELAIN DOLL

- **Archetyp:** Lebensgroße Puppe
- **Erscheinungsbild:** Lebensgroße Porzellanpuppe mit glänzend weißem Gesicht, rosigen Wangen und starren blauen Glasaugen. Ein Stück der linken Wange fehlt, dahinter ist nur Schwärze. Kupferrote Korkenzieherlocken, staubrosa Rüschenkleid mit Spitzenkragen.
- **Größe und Proportionen:** 1,50 m, steife Glieder mit sichtbaren Gelenkkugeln
- **Farbpalette:** #f4efe8 Porzellan, #e8a0a0 Wange, #5fa0d8 Glasauge, #b8532e Locken, #c99aa4 Kleid
- **Besondere Merkmale:** Loch in der Wange; Gelenkkugeln an Ellbogen und Knien; Augen folgen dir
- **Bewegung:** minimale Positionsänderungen: zwischen zwei Blicken steht sie etwas anders; der Kopf dreht sich mit einem Klick
- **Persönlichkeit:** kindlich, besitzergreifend, will 'spielen'
- **Fähigkeit:** Bewegt sich nur, wenn niemand sie ansieht.
- **Schwäche:** Solange man sie sieht, auch indirekt in einem Spiegel, ist sie erstarrt.
- **Bedrohung (1–5):** 4
- **Sounddesign:** Klicken von Porzellan, kurzes Kinderkichern, Schleifen von Stoff
- **Animation:** Idle: nur Augenzwinkern der Glasaugen; Wechsel: zwischen Schnitten neue Pose; Kopfklick: 20° in einem Bild
- **Abgrenzung:** keine bekannte Filmpuppe (keine Zöpfe mit Kleid in Weiß, kein Clownsgesicht)

### K-10 · THE MIMIC

- **Archetyp:** Stimmen- und Bewegungsnachahmer
- **Erscheinungsbild:** Hagerer, glatter, beigegrauer Humanoid mit zu vielen Gelenken in Armen und Fingern. Statt eines Gesichts eine flache ovale Fläche mit einem Mund-Schlitz. Am Hals ein Kehlsack, der rosa leuchtet, wenn er spricht.
- **Größe und Proportionen:** 1,90 m, sehr schmal, Arme mit zwei Ellbogen
- **Farbpalette:** #cbbfae Beige, #8c8478 Schatten, #ff8fa8 Kehlsack-Rosa, #1a1716 Mund
- **Besondere Merkmale:** Doppel-Ellbogen; leuchtender Kehlsack; leere Gesichtsfläche, auf der kurz andere Gesichter flackern
- **Bewegung:** kopiert deine Bewegungen mit einer halben Sekunde Verzögerung, leicht falsch; eigene Bewegung knickt in den Extra-Gelenken
- **Persönlichkeit:** neugierig, lernend, lockend
- **Fähigkeit:** Ahmt jede Stimme nach, die es gehört hat, und ruft dich damit.
- **Schwäche:** Über Funk ist es stumm: Seine nachgeahmten Stimmen kommen nie im Funkgerät an, echte schon.
- **Bedrohung (1–5):** 4
- **Sounddesign:** Stimmfetzen, die abbrechen; feuchtes Klicken im Kehlsack
- **Animation:** Idle: Kehlsack pulsiert, Kopf kippt beim Lauschen; Nachahmen: spiegelt die Bewegung des Helden verzögert; Ruf: Kehlsack leuchtet
- **Abgrenzung:** eigenes Wesen; Folklore-Archetyp Stimmenimitator

### K-11 · THE HOLLOW DEER

- **Archetyp:** Unheimliche Hirschgestalt
- **Erscheinungsbild:** Ausgezehrter Hirsch mit zu langen Beinen und einem blanken Schädel als Kopf. Das Geweih ist mit Moos und Stofffetzen behangen. Der Brustkorb ist offen und leer, darin glimmt ein schwaches grünes Licht.
- **Größe und Proportionen:** 2,40 m bis zur Geweihspitze, Beine doppelt so lang wie normal
- **Farbpalette:** #6a5b4a Fellbraun, #e6dcc6 Schädel, #5f7d3a Moos, #a6ff7a Glimmgrün
- **Besondere Merkmale:** leerer Brustkorb mit Licht; Moos am Geweih; Ohren zucken einzeln
- **Bewegung:** steht tot still, dann ein einzelner, gestelzter Schritt; Kopf dreht sich weiter, als ein Tier es könnte; Ohren zucken
- **Persönlichkeit:** lautlos, ungeduldig, wartet nicht
- **Fähigkeit:** Kommt näher, solange du still stehst.
- **Schwäche:** Kann fließendes Wasser nicht überqueren.
- **Bedrohung (1–5):** 3
- **Sounddesign:** Knacken von Ästen, hohles Atmen durch den Schädel, Glöckchen aus dem Geweih
- **Animation:** Idle: Ohrzucken, Licht im Brustkorb pulsiert; Annäherung: nur zwischen Schnitten näher; Kopfdrehung: 150° langsam
- **Abgrenzung:** Wald-Folklore allgemein, kein Wendigo-Film-Design

### K-12 · THE DROWNED

- **Archetyp:** Wasserkreatur
- **Erscheinungsbild:** Gestalt aus schwarzgrünem Seetang und Ketten unter einem alten Messing-Taucherhelm. Hinter dem runden Fenster schwappt dunkles Wasser mit einem türkisen Licht. Aus Ärmeln und Helm läuft ständig Wasser.
- **Größe und Proportionen:** 2,00 m, schwer, Schultern breit durch den Helm
- **Farbpalette:** #b0843a Messing, #1d3a34 Tangschwarzgrün, #4fe0d0 Türkis, #5a5a5a Kette
- **Besondere Merkmale:** Taucherhelm mit Wasser und Licht; Ketten; hinterlässt Pfützen
- **Bewegung:** langsames Waten, als ginge er gegen Strömung; versinkt in einer Pfütze und steigt aus einer anderen
- **Persönlichkeit:** traurig, schwer, zieht nach unten
- **Fähigkeit:** Reist durch jedes Wasser: Pfütze, Becken, Rohr.
- **Schwäche:** Auf trockenem Boden wird er nach zehn Schritten langsam. Strom im Wasser treibt ihn zurück.
- **Bedrohung (1–5):** 3
- **Sounddesign:** Gurgeln, Blasen, Knarzen des Helms, Kettenrasseln
- **Animation:** Idle: Wasser schwappt im Helm, Tropfen; Reise: sinkt ein (Ringe), taucht anderswo auf; trocken: Schritte werden langsamer
- **Abgrenzung:** eigenes Design, kein Big-Daddy-Taucher (kein Bohrer, kein Leuchtfenster-Gitter)

### K-13 · THE WIDOW

- **Archetyp:** Riesenspinne
- **Erscheinungsbild:** Große schwarze Spinne mit acht langen, glänzenden Beinen. Statt eines Spinnenkopfs eine blasse Frauen-Maske unter einem schwarzen Spitzenschleier. Auf dem Hinterleib glüht eine rote Sanduhr.
- **Größe und Proportionen:** Spannweite 3 m, Körper 1,2 m
- **Farbpalette:** #0c0b0e Glanzschwarz, #2c2a33 Glanz, #c41e2e Sanduhrrot, #efe8e0 Maske
- **Besondere Merkmale:** Maske mit Schleier; rote Sanduhr; seilt sich von der Decke ab
- **Bewegung:** lange Pausen, dann eine schnelle Kaskade aller Beine; seilt sich lautlos ab
- **Persönlichkeit:** geduldig, elegant, trauernd
- **Fähigkeit:** Spannt unsichtbare Fäden. Jede Berührung meldet ihr, wo du bist.
- **Schwäche:** Vibration lockt sie: Ein Glockenton an einem Faden lässt sie dorthin rennen.
- **Bedrohung (1–5):** 4
- **Sounddesign:** Tickern vieler Beine, ein Seufzen hinter dem Schleier, das Zupfen eines Fadens
- **Animation:** Idle: Beine tippen einzeln, Schleier weht; Abseilen: senkt sich am Faden; Sprint: Beinkaskade
- **Abgrenzung:** eigenes Wesen

### K-14 · THE SCARECROW

- **Archetyp:** Lebendige Vogelscheuche
- **Erscheinungsbild:** Vogelscheuche mit Sackleinen-Kopf, grob vernähtem Lächeln und einem glühenden Glutstück als Auge. Breiter, zerfranster Strohhut, geflickter Mantel mit roten Flicken, Stroh quillt aus Ärmeln und Kragen. Ein krummer Pfahl als Rückgrat.
- **Größe und Proportionen:** 2,10 m, dünne Stockglieder, Pfahl ragt über die Schultern
- **Farbpalette:** #b59a6a Sackleinen, #e3c45a Stroh, #8a2f26 Flickenrot, #ff7a1a Glut, #3b3a2e Mantel
- **Besondere Merkmale:** ein Glutauge; Pfahl im Rücken; Stroh rieselt beim Gehen
- **Bewegung:** hängt starr am Pfahl, bis er kippt: dann taumelnder, steifer Gang, die Glieder schlackern lose
- **Persönlichkeit:** listig, still, versteckt sich unter echten Vogelscheuchen
- **Fähigkeit:** Tarnung: Er steht reglos zwischen echten Vogelscheuchen. Wer an ihm vorbeigeht, verliert ihn aus dem Blick.
- **Schwäche:** Sein Glutherz erlischt bei Wasser. Er meidet Regen und Pfützen.
- **Bedrohung (1–5):** 3
- **Sounddesign:** Rascheln von Stroh, Knarzen des Pfahls, Glut knistert
- **Animation:** Idle: Stroh weht, Glut flackert; Erwachen: Kopf fällt zur Seite und richtet sich auf; Gang: Glieder schwingen nach
- **Abgrenzung:** allgemeiner Folklore-Archetyp

### K-15 · THE HORNED KING

- **Archetyp:** Gehörnter dunkler Ritter
- **Erscheinungsbild:** Hünenhafte Gestalt in schwarzer, schartiger Eisenrüstung. Widderhörner wachsen aus dem Helm, mit einer verbogenen Krone dazwischen. Ein glühender orangefarbener Sehschlitz. Zerrissener ochsenblutroter Umhang, ein langes Schwert schleift am Boden.
- **Größe und Proportionen:** 2,50 m, breite Schultern, Hörner +40 cm
- **Farbpalette:** #1b1b1f Eisen, #4a4a52 Kante, #ff8c2a Glut, #5c1a1a Ochsenblut, #c9a24a Kronengold
- **Besondere Merkmale:** Widderhörner mit Krone; Sehschlitz glüht; Schwert schlägt Funken; Rüstung ist innen leer, der Kern ist ein Glutstein im Rücken
- **Bewegung:** langsame, schwere Schritte mit Klirren; Schwert schleift Funken; kniet nieder und erhebt sich wie eine Maschine
- **Persönlichkeit:** herrschend, stolz, befiehlt
- **Fähigkeit:** Befiehlt anderen Kreaturen: In seiner Nähe werden sie schneller und wütender. Waffen prallen an der Rüstung ab.
- **Schwäche:** Die Rüstung ist leer. Der Glutstein im Rücken ist sein einziger Kern.
- **Bedrohung (1–5):** 5
- **Sounddesign:** Klirren von Platten, schleifendes Schwert, tiefe Glocke, Atem wie ein Blasebalg
- **Animation:** Idle: Glut atmet im Schlitz, Umhang weht; Gang: schwere Schritte mit Funken; Befehl: hebt die Hand, andere Augen leuchten auf
- **Abgrenzung:** Name stammt vom Nutzer. Ein Disney-Bösewicht trägt denselben Namen, aber Design und Geschichte sind eigen (Ritter statt Lich, keine Kutte).

### K-16 · THE DOCTOR

- **Archetyp:** Pestarzt
- **Erscheinungsbild:** Gestalt in langem dunkelbraunem Ledermantel mit Kapuze und einer alten Schnabelmaske mit runden Messinglinsen, die blassgrün leuchten. Helle Schürze, Lederhandschuhe, ein Stethoskop um den Hals und eine Arzttasche.
- **Größe und Proportionen:** 2,00 m, schmal, aufrecht, Schnabel 40 cm
- **Farbpalette:** #3a2a1e Leder, #b8873a Messing, #b6ffc8 Linsengrün, #d8d0c0 Schürze
- **Besondere Merkmale:** Schnabel; leuchtende Linsen; Stethoskop; Arzttasche mit Messingschloss
- **Bewegung:** präzise und klinisch: gemessene Schritte, legt das Stethoskop an Wände, neigt den Kopf beim 'Untersuchen'
- **Persönlichkeit:** ruhig, höflich, unerbittlich
- **Fähigkeit:** Hört deinen Herzschlag durch Wände und folgt dem schnellsten Puls.
- **Schwäche:** Er holt nur 'Kranke': Wer ruhig atmet und volle Kraft hat, ist für ihn kein Patient.
- **Bedrohung (1–5):** 4
- **Sounddesign:** gedämpftes Atmen durch den Schnabel, Knarzen von Leder, ein Herzschlag aus dem Stethoskop
- **Animation:** Idle: Kopf neigt sich, Linsen pulsieren; Lauschen: Stethoskop an die Wand, Herzschlag-Ton; Gang: gemessen, ohne Eile
- **Abgrenzung:** historische Pestarzt-Tracht (gemeinfrei)

### K-17 · THE MACHINE

- **Archetyp:** Autonome Wachmaschine
- **Erscheinungsbild:** Vierbeiniger Wachroboter mit grauem Industriepanzer, gelb-schwarzen Warnstreifen, offenen Kabeln und einem drehbaren Sensorkopf mit einem roten Scanbalken. Laborlogo und Nummer 17 auf der Seite.
- **Größe und Proportionen:** 1,60 m hoch, 2,20 m lang, Beine knicken nach hinten
- **Farbpalette:** #6b7078 Industriegrau, #f2c230 Warngelb, #ff2a2a Scanrot, #202328 Kabel
- **Besondere Merkmale:** roter Scanbalken; Warnstreifen; Antenne; Nummer 17
- **Bewegung:** präzise und robotisch: Sensorkopf schwenkt in festen Bögen, Körper bleibt waagerecht, plötzlich schneller Trab
- **Persönlichkeit:** Programm: finden, melden, verriegeln
- **Fähigkeit:** Scannt Wärme und Bewegung und verriegelt Türen per Funk.
- **Schwäche:** Nach einer Funkstörung muss er neu kalibrieren (2 Sekunden blind).
- **Bedrohung (1–5):** 4
- **Sounddesign:** Hydraulikzischen, Piepen beim Scan, Relais-Klacken
- **Animation:** Idle: Scanbalken wandert hin und her; Scan: Kegel aus rotem Licht; Neustart: Balken flackert, Kopf zuckt
- **Abgrenzung:** allgemeiner Robotik-Archetyp, kein Markenroboter

### K-18 · THE GRINNER

- **Archetyp:** Blasse Gestalt mit breitem Lächeln
- **Erscheinungsbild:** Ausgemergelte, kahle, kreideblasse Gestalt in einem grauen Krankenhemd. Die Augen sind weit aufgerissen und blinzeln nie. Das Lächeln reicht von Ohr zu Ohr und zeigt viele kleine Zähne. Lange, dünne Finger.
- **Größe und Proportionen:** 1,85 m, gebeugt, Arme fast bis zum Boden
- **Farbpalette:** #e8e4dc Kreide, #9a968e Schatten, #7c8590 Hemdgrau, #14161a Augen
- **Besondere Merkmale:** Ohr-zu-Ohr-Lächeln; weit offene Augen; Patientenarmband
- **Bewegung:** steht still und lächelt, der Kopf kippt langsam zur Seite; dann schnell auf allen vieren
- **Persönlichkeit:** stumm, fröhlich auf falsche Art
- **Fähigkeit:** Sein Blick lähmt: Wer ihm in die Augen sieht, erstarrt für drei Sekunden.
- **Schwäche:** Grelles Blitzlicht blendet ihn (5 Sekunden).
- **Bedrohung (1–5):** 4
- **Sounddesign:** leises, gleichmäßiges Ausatmen durch die Zähne, Knöchelknacken
- **Animation:** Idle: Lächeln wird in 3 s breiter, Kopf kippt; Lähmung: Zoom auf die Augen; Sprint: auf allen vieren
- **Abgrenzung:** eigener Archetyp

### K-19 · THE RAVEN

- **Archetyp:** Vogelartige Kreatur
- **Erscheinungsbild:** Große, gebeugte Gestalt mit blauschwarzem Gefieder. Der Kopf ist ein knöcherner Rabenschädel mit drei goldenen Augen. Die Flügel trägt sie wie einen zerrissenen Mantel, die Finger sind lange Krallen.
- **Größe und Proportionen:** 2,30 m, Flügelspannweite 4 m
- **Farbpalette:** #0e1220 Blauschwarz, #2b3a5c Schimmer, #e8dcc0 Knochen, #f2c230 Augengold
- **Besondere Merkmale:** drei goldene Augen; Schädel-Schnabel; Rabenschwarm um sie herum
- **Bewegung:** ruckartige Vogel-Kopfbewegungen, kurze Hüpfer, Flügel schlagen auf; hockt auf Kanten
- **Persönlichkeit:** wachsam, sammelt, merkt sich alles
- **Fähigkeit:** Ihre Raben sind ihre Augen: Sie sieht jeden Ort, an dem ein Rabe sitzt.
- **Schwäche:** Sie folgt allem, was glänzt und klingt.
- **Bedrohung (1–5):** 3
- **Sounddesign:** Krächzen, Flügelschlag, Klacken des Schnabels
- **Animation:** Idle: Kopf ruckt in drei Positionen, Federn sträuben sich; Hocken; Flügelschlag mit Federn
- **Abgrenzung:** allgemeiner Vogel-Archetyp

### K-20 · THE FORGOTTEN

- **Archetyp:** Riesige Schattenkreatur
- **Erscheinungsbild:** Riesige Masse aus Schatten und Wurzeln, die ihre Kammer ganz ausfüllt. In der Mitte eine gesprungene weiße Maske. In der Dunkelheit öffnen sich nach und nach Dutzende blasse Augen.
- **Größe und Proportionen:** über 5 m, ohne feste Form, füllt jeden Raum
- **Farbpalette:** #050507 Schwarz, #1a1a22 Rauch, #eef2f6 Augenweiß, #7a1a1a Kernrot
- **Besondere Merkmale:** gesprungene Maske; viele Augen; schwach rot glimmender Kern
- **Bewegung:** bewegt sich kaum; die ganze Dunkelheit atmet; Augen öffnen sich einzeln, Wurzeln kriechen langsam
- **Persönlichkeit:** alt, hungrig nach Erinnerungen
- **Fähigkeit:** Löscht Erinnerungen: Wer es sieht, vergisst den Weg, den er gekommen ist.
- **Schwäche:** Es kann nicht nehmen, was nicht im Kopf ist: Ein Kompass führt trotzdem nach draußen.
- **Bedrohung (1–5):** 5
- **Sounddesign:** tiefer Atem eines Gebäudes, Flüstern vieler Stimmen, Knacken von Wurzeln
- **Animation:** Idle: Masse atmet (Skalierung 2 %), Augen öffnen sich einzeln; Annäherung: Schatten kriechen von den Rändern
- **Abgrenzung:** eigenes Wesen

## Phase 2: Gegenstände

### ITEM 01 · SANDUHR

- **Kategorie:** Zeit
- **Design:** Sanduhr aus dunklem Holz mit Messingkappen, Glas mit leuchtend goldenem Sand, ein Riss im oberen Glas
- **Funktion:** Hält die Zeit für 3 Sekunden an. Nur du bewegst dich.
- **Animation:** Sand fällt nach oben, die Welt wird blaugrau, Staub bleibt in der Luft stehen
- **Aktivierung:** Umdrehen: goldener Ring breitet sich aus, alles erstarrt
- **Sound:** tiefes Wusch, danach absolute Stille, Rieseln rückwärts
- **Grenzen:** einmal pro Nacht; 3 Sekunden; Kreaturen außerhalb der Zeit (FORGOTTEN) sind nicht betroffen
- **Im Inventar:** steht aufrecht, Sand rieselt langsam, goldene Kante
- **Anwendung:** THE ABOMINATION stürmt los: Die Sanduhr gibt dir drei Sekunden, um zur Seite zu gehen.
- **Ladungen (0 = unbegrenzt):** 1

### ITEM 02 · TASCHENLAMPE

- **Kategorie:** Licht
- **Design:** schwere schwarze Metall-Taschenlampe mit gelbem Gummiring, Akkuanzeige mit drei Balken
- **Funktion:** Beleuchtet dunkle Räume und schafft einen sicheren Lichtkreis.
- **Animation:** Lichtkegel mit Staub, Akkubalken nehmen ab
- **Aktivierung:** Klick, Kegel öffnet sich von schmal zu breit
- **Sound:** metallischer Klick, leises Summen
- **Grenzen:** 3 Akkubalken; flackert bei Störungen (TALL ONE, MACHINE)
- **Im Inventar:** liegt schräg, Akkubalken leuchten grün
- **Anwendung:** THE NIGHTMARE kann nicht in den Lichtkreis springen.
- **Ladungen (0 = unbegrenzt):** 3

### ITEM 03 · SCHUTZAMULETT

- **Kategorie:** Schutz
- **Design:** runder Anhänger aus mattem Silber mit einem blassblauen Stein, an einer Lederschnur
- **Funktion:** Schützt einmal vor einer übernatürlichen Berührung.
- **Animation:** blaue Schutzkugel um den Helden, zerspringt dann wie Glas
- **Aktivierung:** Stein leuchtet auf, Kugel öffnet sich
- **Sound:** heller Glockenton, dann Klirren
- **Grenzen:** einmal; hilft nicht gegen mechanische oder körperliche Kreaturen (MACHINE, ABOMINATION, CRAWLER)
- **Im Inventar:** hängt an der Schnur, Stein pulsiert
- **Anwendung:** THE WEEPING GIRL markiert dich: Das Amulett zerspringt statt deiner.
- **Ladungen (0 = unbegrenzt):** 1

### ITEM 04 · SPIEGEL

- **Kategorie:** Sicht
- **Design:** ovaler Handspiegel mit dunklem Holzgriff und Silberrand, ein Sprung in der Ecke
- **Funktion:** Zeigt Kreaturen außerhalb deines Sichtfelds.
- **Animation:** Spiegelbild schwenkt, im Glas erscheint, was hinter dir ist
- **Aktivierung:** Spiegel heben, Lichtreflex wandert über die Wand
- **Sound:** leises Glasklingen
- **Grenzen:** zeigt nur, was im Winkel liegt; zerbricht bei Stoß; zeigt den MIMIC nicht (kein Spiegelbild)
- **Im Inventar:** liegt flach, Reflex wandert über das Glas
- **Anwendung:** THE PORCELAIN DOLL steht hinter dir: Im Spiegel siehst du sie, und sie erstarrt.
- **Ladungen (0 = unbegrenzt):** 0

### ITEM 05 · FUNKGERÄT

- **Kategorie:** Info
- **Design:** oranges Hand-Funkgerät mit Antenne, kleinem grünem Display und Frequenzrad
- **Funktion:** Empfängt Nachrichten und Warnungen. Sendet ein Störsignal auf einer Frequenz.
- **Animation:** Display springt auf, Wellen aus der Antenne
- **Aktivierung:** Knopf drücken, Rauschen, Stimme
- **Sound:** Rauschen, Piepen, Stimme mit Verzerrung
- **Grenzen:** nur in Reichweite eines Senders; Störsignal leert die Batterie (2 Mal)
- **Im Inventar:** steht, Display blinkt grün
- **Anwendung:** THE MIMIC ruft mit der Stimme eines Freundes. Im Funk ist es still: Die Stimme ist falsch.
- **Ladungen (0 = unbegrenzt):** 2

### ITEM 06 · ENERGIEKRISTALL

- **Kategorie:** Technik
- **Design:** sechseckiger türkiser Kristall in einer Metallfassung mit Stecker
- **Funktion:** Aktiviert Geräte und Einrichtungen (Türen, Aufzüge, Lichter).
- **Animation:** Kristall leuchtet, Energiebahnen laufen in das Gerät
- **Aktivierung:** Einstecken, Funkenkranz, Lichter gehen an
- **Sound:** steigendes Summen, elektrisches Knistern
- **Grenzen:** einmal; nur Geräte mit Kristall-Fassung
- **Im Inventar:** schwebt leicht, pulsiert türkis
- **Anwendung:** Strom ins Wasserbecken: THE DROWNED wird aus dem Wasser getrieben.
- **Ladungen (0 = unbegrenzt):** 1

### ITEM 07 · ALTER SCHLÜSSEL

- **Kategorie:** Zugang
- **Design:** großer Bartschlüssel aus angelaufenem Eisen mit Anhänger 'K-00'
- **Funktion:** Öffnet eine bestimmte verschlossene Tür.
- **Animation:** Schlüssel dreht sich, Bart glüht kurz
- **Aktivierung:** Ins Schloss, Drehung, schweres Klacken
- **Sound:** Kratzen, Klacken, Quietschen der Tür
- **Grenzen:** passt nur zu einer Tür; die Tür bleibt offen
- **Im Inventar:** hängt, Anhänger schwingt
- **Anwendung:** Die alte Wartungstür hinter Kammer 00 ist der einzige Weg, den THE MACHINE nicht verriegeln kann.
- **Ladungen (0 = unbegrenzt):** 1

### ITEM 08 · ENERGIEFLASCHE

- **Kategorie:** Körper
- **Design:** kleine Glasflasche mit grüner leuchtender Flüssigkeit und Korken
- **Funktion:** Stellt Ausdauer wieder her. Puls und Atem werden ruhig.
- **Animation:** Ausdauerbalken füllt sich, grüner Schimmer
- **Aktivierung:** Korken ploppt, Schluck
- **Sound:** Plopp, Schluck, ruhiger werdender Herzschlag
- **Grenzen:** einmal; wirkt 20 Sekunden
- **Im Inventar:** steht, Flüssigkeit schwappt
- **Anwendung:** THE DOCTOR hört nur kranke Herzen: Mit ruhigem Puls bist du für ihn kein Patient.
- **Ladungen (0 = unbegrenzt):** 1

### ITEM 09 · KOMPASS

- **Kategorie:** Orientierung
- **Design:** Messingkompass mit Deckel und einer roten Nadel, die nicht nach Norden zeigt
- **Funktion:** Zeigt die Richtung zum nächsten wichtigen Ziel (Ausgang, Schlüssel).
- **Animation:** Nadel zittert und schnappt in eine Richtung
- **Aktivierung:** Deckel springt auf, Nadel dreht sich
- **Sound:** Klicken des Deckels, Surren der Nadel
- **Grenzen:** zeigt die Richtung, nicht den Weg; in der Nähe von THE MACHINE springt die Nadel
- **Im Inventar:** Deckel offen, Nadel zittert
- **Anwendung:** THE FORGOTTEN löscht deinen Weg aus dem Kopf. Der Kompass weiß ihn noch.
- **Ladungen (0 = unbegrenzt):** 0

### ITEM 10 · STOPPUHR

- **Kategorie:** Zeit
- **Design:** silberne Stoppuhr mit rotem Zeiger und tickendem Werk
- **Funktion:** Zeigt die verbleibende Zeit bis zum nächsten Ereignis (Tür, Patrouille). Ihr Ticken ist hörbar.
- **Animation:** Zeiger läuft, rote Zahl zählt herunter
- **Aktivierung:** Knopf drücken, Ticken setzt ein
- **Sound:** lautes, gleichmäßiges Ticken
- **Grenzen:** zeigt nur Ereignisse in der Nähe; Ticken ist laut (CRAWLER, DOCTOR hören es)
- **Im Inventar:** liegt, Zeiger springt
- **Anwendung:** THE TALL ONE dehnt den Gang. Die tickende Stoppuhr hält ihn fest.
- **Ladungen (0 = unbegrenzt):** 0

### ITEM 11 · GEISTERLATERNE

- **Kategorie:** Sicht
- **Design:** eiserne Laterne mit blassblauer Flamme hinter grünlichem Glas
- **Funktion:** Zeigt unsichtbare Spuren (Fußspuren, Fäden, Tränen).
- **Animation:** blaues Licht, Spuren leuchten im Kreis auf
- **Aktivierung:** Flamme entzündet sich ohne Streichholz
- **Sound:** leises Fauchen, Wispern
- **Grenzen:** Radius 3 m; zeigt nur Spuren, nicht die Kreatur selbst
- **Im Inventar:** hängt, Flamme flackert blau
- **Anwendung:** THE WIDOW hat Fäden gespannt: Im blauen Licht siehst du jeden.
- **Ladungen (0 = unbegrenzt):** 0

### ITEM 12 · POLAROIDKAMERA

- **Kategorie:** Sicht
- **Design:** weiße Sofortbildkamera mit Regenbogenstreifen, großer Blitz
- **Funktion:** Das Foto zeigt Verborgenes. Der Blitz blendet.
- **Animation:** Blitz, Foto fährt heraus und entwickelt sich langsam
- **Aktivierung:** Auslöser, weißer Blitz
- **Sound:** Klack, Blitzpfeifen, Surren des Fotos
- **Grenzen:** 3 Fotos; Entwicklung dauert 2 Sekunden
- **Im Inventar:** steht, Blitz glimmt
- **Anwendung:** THE GRINNER lähmt mit dem Blick. Der Blitz blendet ihn, bevor er dich ansieht.
- **Ladungen (0 = unbegrenzt):** 3

### ITEM 13 · SILBERNE GLOCKE

- **Kategorie:** Ablenkung
- **Design:** kleine silberne Handglocke mit Gravur und rotem Band
- **Funktion:** Ihr Ton lenkt bestimmte Kreaturen kurz ab oder hält sie fest.
- **Animation:** Schallringe breiten sich aus
- **Aktivierung:** Schütteln, Ton klingt nach
- **Sound:** heller, langer Glockenton
- **Grenzen:** 3 Schläge; zieht alle hörenden Kreaturen an (auch ungewollte)
- **Im Inventar:** hängt am Band, schwingt
- **Anwendung:** THE HOLLOW SISTER erstarrt bei jedem Glockenschlag im Gebet.
- **Ladungen (0 = unbegrenzt):** 3

### ITEM 14 · BLUTKRISTALL

- **Kategorie:** Warnung
- **Design:** spitzer dunkelroter Kristall an einer Kette, im Inneren pulsiert Licht
- **Funktion:** Zeigt die Nähe einer Kreatur an: Je näher, desto schneller pulsiert er.
- **Animation:** Pulsieren wird schneller, rote Wellen
- **Aktivierung:** Kristall wird warm und beginnt zu pulsieren
- **Sound:** Herzschlag-artiger Bass
- **Grenzen:** zeigt nur Entfernung, nicht die Richtung
- **Im Inventar:** hängt, pulsiert langsam
- **Anwendung:** THE SCARECROW steht zwischen echten Vogelscheuchen: Am Kristall merkst du, welche es ist.
- **Ladungen (0 = unbegrenzt):** 0

### ITEM 15 · SPIELUHR

- **Kategorie:** Ablenkung
- **Design:** kleine Spieluhr aus Holz mit Kurbel, auf dem Deckel eine Tänzerin
- **Funktion:** Spielt eine Melodie, die bestimmte Kreaturen beeinflusst.
- **Animation:** Kurbel dreht sich, Noten schweben, Tänzerin dreht sich
- **Aktivierung:** Aufziehen, Deckel öffnet sich
- **Sound:** zarte Spieluhr-Melodie
- **Grenzen:** läuft 10 Sekunden; muss aufgezogen werden (2 Sekunden)
- **Im Inventar:** Deckel zu, Tänzerin sichtbar durch Glas
- **Anwendung:** THE BROKEN MASCOT erkennt seine Show-Melodie und tanzt, statt zu jagen.
- **Ladungen (0 = unbegrenzt):** 2

### ITEM 16 · SCANNER

- **Kategorie:** Info
- **Design:** Handscanner mit grünem Display und Laserfenster, Laborlogo
- **Funktion:** Erkennt Eigenschaften und Schwächen eines Monsters.
- **Animation:** grüne Laserlinie fährt über die Kreatur, Daten erscheinen
- **Aktivierung:** Abzug, Laserlinie
- **Sound:** Piepen, Datenrauschen, Bestätigungston
- **Grenzen:** braucht 3 Sekunden freie Sicht; einmal pro Kreatur
- **Im Inventar:** liegt, Display zeigt Wellenlinie
- **Anwendung:** THE TALL ONE: Der Scanner zeigt 'REAGIERT AUF ZEIT'.
- **Ladungen (0 = unbegrenzt):** 0

### ITEM 17 · SEHERKUGEL

- **Kategorie:** Info
- **Design:** Glaskugel auf einem Krallenfuß, im Inneren violetter Nebel
- **Funktion:** Zeigt für einen Moment einen möglichen nächsten Verlauf.
- **Animation:** Nebel formt ein Bild, das Bild zerbricht
- **Aktivierung:** Hand auflegen, Nebel wirbelt
- **Sound:** Glasklingen, Wispern, Wind
- **Grenzen:** zweimal; die Zukunft kann sich ändern
- **Im Inventar:** steht, Nebel wirbelt langsam
- **Anwendung:** Vor der Entscheidung zeigt die Kugel, was hinter der linken Tür wartet.
- **Ladungen (0 = unbegrenzt):** 2

### ITEM 18 · SICHERHEITSSCHLOSS

- **Kategorie:** Zugang
- **Design:** schweres gelbes Bügelschloss mit Ziffernfeld und roter LED
- **Funktion:** Sichert einen Durchgang für 30 Sekunden.
- **Animation:** Bügel rastet ein, LED wird grün, Countdown
- **Aktivierung:** Einrasten mit Klacken
- **Sound:** schweres Klacken, Piepen
- **Grenzen:** einmal; hält nicht gegen THE ABOMINATION (rammt durch die Wand daneben)
- **Im Inventar:** liegt, LED blinkt rot
- **Anwendung:** THE BROKEN MASCOT öffnet jede Tür auf seiner Route, aber nicht diese.
- **Ladungen (0 = unbegrenzt):** 1

### ITEM 19 · SCHATTENFEDER

- **Kategorie:** Bewegung
- **Design:** lange schwarze Feder, deren Rand wie Rauch zerfasert
- **Funktion:** Macht deine Schritte für 15 Sekunden lautlos.
- **Animation:** Schattenrauch an den Füßen, Schritte ohne Ton
- **Aktivierung:** Feder über die Schuhe streichen, Rauch hüllt sie ein
- **Sound:** Wind, dann Stille
- **Grenzen:** einmal; nur Schritte, nicht Stimme oder Atem
- **Im Inventar:** schwebt leicht, Rand raucht
- **Anwendung:** THE CRAWLER ist blind und hört nur Schritte: Mit der Feder gehst du direkt an ihm vorbei.
- **Ladungen (0 = unbegrenzt):** 1

### ITEM 20 · WIEDERHOLUNGSUHR

- **Kategorie:** Zeit
- **Design:** goldene Taschenuhr mit rückwärts laufenden Zeigern und grünem Glas
- **Funktion:** Macht einmal die letzte Entscheidung rückgängig.
- **Animation:** Bild spult zurück, Zeiger drehen rückwärts, grünes Glimmen
- **Aktivierung:** Krone drücken, Welt läuft rückwärts
- **Sound:** rückwärts laufender Ton, Uhrwerk
- **Grenzen:** einmal; nur die letzten 10 Sekunden; die Uhr bleibt danach stehen
- **Im Inventar:** Deckel offen, Zeiger laufen rückwärts
- **Anwendung:** Die falsche Tür: Die Uhr spult zurück, und du wählst neu.
- **Ladungen (0 = unbegrenzt):** 1

## Phase 3: Kombinationen

Nicht aufgeführt = der Gegenstand hat nur seine Grundfunktion. Jedes Monster hat mindestens einen starken und einen nutzlosen Gegenstand, keines mehr als 5 hilfreiche.

### THE LAUGHING MAN

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| TASCHENLAMPE | stark | Im Lichtkegel wirft die vertraute Person den Schatten eines Clowns: Du erkennst ihn. | nur solange der Akku hält |
| POLAROIDKAMERA | stark | Das Foto zeigt seine wahre Gestalt, egal wen er spielt. | 2 Sekunden Entwicklung |
| BLUTKRISTALL | teilweise | Pulsiert, wenn die 'vertraute Person' zu nah kommt. | sagt nicht, wer es ist |
| SILBERNE GLOCKE | nutzlos | Er lacht über den Ton und kommt näher. | - |

### THE TALL ONE

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| STOPPUHR | stark | Ihr Ticken zählt die Zeit. Der Gang kann sich nicht dehnen. | das Ticken lockt andere Kreaturen |
| SANDUHR | teilweise | In der angehaltenen Zeit ist auch der Raum fest. 3 Sekunden echter Weg. | einmal |
| SCANNER | teilweise | Zeigt: 'REAGIERT AUF ZEIT'. | nur Information |
| TASCHENLAMPE | nutzlos | Das Licht flackert und stirbt in seinem Rauschen. | - |

### THE HOLLOW SISTER

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| SILBERNE GLOCKE | stark | Jeder Glockenschlag zwingt sie 3 Sekunden in Gebetsstarre. | 3 Schläge; lockt andere an |
| GEISTERLATERNE | teilweise | Ihre blaue Flamme ist kein gewöhnliches Licht und erlischt nicht. | zeigt nur Spuren, kein Schutz |
| SCHUTZAMULETT | teilweise | Hält ihre erste Berührung ab. | einmal |
| TASCHENLAMPE | nutzlos | Ihr Gebet löscht die Lampe. | - |

### THE BROKEN MASCOT

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| SPIELUHR | stark | Seine alte Show-Melodie: Er tanzt 10 Sekunden am Platz. | 2 Sekunden Aufziehen |
| SICHERHEITSSCHLOSS | stark | Diese Tür ist nicht in seinem Programm. Er kommt nicht durch. | 30 Sekunden |
| ENERGIEKRISTALL | teilweise | Überladung setzt sein Programm auf 'Showbeginn' zurück. | einmal, danach läuft die Route neu |
| ALTER SCHLÜSSEL | teilweise | Die Wartungstür liegt nicht auf seiner Route. | nur eine Tür |
| STOPPUHR | teilweise | Zeigt, wann seine Route wieder vorbeikommt. | nur Zeit, kein Schutz |
| SCHUTZAMULETT | nutzlos | Er ist Maschine, nicht Geist. | - |

### THE ABOMINATION

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| SANDUHR | stark | 3 Sekunden Stillstand mitten im Ansturm: Du gehst zur Seite. | einmal |
| SCHATTENFEDER | teilweise | Lautlos von links (blinde Seite) an ihm vorbei. | 15 Sekunden |
| WIEDERHOLUNGSUHR | teilweise | Nach dem Ansturm zurückspulen und die andere Seite wählen. | einmal, 10 Sekunden |
| SICHERHEITSSCHLOSS | nutzlos | Er rammt die Wand neben der Tür. | - |

### THE NIGHTMARE

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| TASCHENLAMPE | stark | Er kann nicht in den Lichtkreis springen. | 3 Akkubalken |
| ENERGIEKRISTALL | stark | Schaltet das Licht im ganzen Raum ein. | einmal; nur Räume mit Fassung |
| GEISTERLATERNE | teilweise | Kleiner Lichtkreis, 3 m. | zu klein, um zu laufen |
| SCHUTZAMULETT | teilweise | Hält einen Griff aus dem Schatten ab. | einmal |
| POLAROIDKAMERA | nutzlos | Der Blitz ist zu kurz. Danach ist es dunkler als vorher. | - |

### THE WEEPING GIRL

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| SPIELUHR | stark | Das Wiegenlied beruhigt sie. Sie hört auf zu suchen. | 10 Sekunden |
| GEISTERLATERNE | stark | Ihre Tränenspur leuchtet blau: Du siehst, wo sie ist. | 3 m Radius |
| SCHUTZAMULETT | teilweise | Die Markierung trifft das Amulett statt dich. | einmal |
| SPIEGEL | nutzlos | Sie hat kein Spiegelbild, nur Tropfen auf dem Glas. | - |

### THE CRAWLER

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| SCHATTENFEDER | stark | Lautlose Schritte: Für ihn bist du nicht da. | 15 Sekunden; Atem bleibt hörbar |
| SILBERNE GLOCKE | teilweise | Ein Glockenton an der Wand lenkt ihn auf die Vibration. | 3 Schläge |
| STOPPUHR | nutzlos | Das Ticken verrät dich. | - |

### THE PORCELAIN DOLL

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| SPIEGEL | stark | Im Spiegel siehst du sie hinter dir. Gesehen = erstarrt. | zerbricht bei Stoß |
| POLAROIDKAMERA | teilweise | Das Foto hält sie 10 Sekunden lang im Blick. | 3 Fotos |
| TASCHENLAMPE | teilweise | Im Licht siehst du sie. Wird es dunkel, bewegt sie sich. | Akku |
| SCANNER | teilweise | Zeigt: 'BEWEGT SICH UNBEOBACHTET'. | nur Information |
| WIEDERHOLUNGSUHR | teilweise | Wer wegsieht, spult zurück und sieht wieder hin. | einmal |
| SILBERNE GLOCKE | nutzlos | Sie hört nicht. Sie wartet, bis du wegsiehst. | - |

### THE MIMIC

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| FUNKGERÄT | stark | Echte Stimmen kommen im Funk an, seine nicht. | nur in Reichweite |
| SPIEGEL | teilweise | Es hat kein Spiegelbild. So erkennst du es. | zeigt nur den Winkel |
| SCANNER | teilweise | Zeigt: 'KEIN EIGENER STIMMABDRUCK'. | nur Information |
| SEHERKUGEL | teilweise | Zeigt, wer wirklich hinter der Tür ruft. | zweimal |
| SILBERNE GLOCKE | nutzlos | Es ahmt den Glockenton nach und verwirrt dich. | - |

### THE HOLLOW DEER

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| ENERGIEFLASCHE | stark | Mit voller Ausdauer bleibst du in Bewegung, bis zum Bach. | 20 Sekunden |
| KOMPASS | teilweise | Zeigt die Richtung des nächsten Wassers. | zeigt nicht den Weg |
| SANDUHR | teilweise | Du bewegst dich in der angehaltenen Zeit, er nicht. | einmal |
| BLUTKRISTALL | teilweise | Warnt, bevor er zwischen den Bäumen steht. | keine Richtung |
| SICHERHEITSSCHLOSS | nutzlos | Im Wald gibt es keine Tür. | - |

### THE DROWNED

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| ENERGIEKRISTALL | stark | Strom ins Becken treibt ihn aus dem Wasser. | einmal |
| ENERGIEFLASCHE | teilweise | Über trockenen Boden davonlaufen, bis er langsam wird. | 20 Sekunden |
| BLUTKRISTALL | teilweise | Pulsiert, wenn er unter einer Pfütze wartet. | keine Richtung |

### THE WIDOW

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| GEISTERLATERNE | stark | Ihre unsichtbaren Fäden leuchten blau. | 3 m Radius |
| SILBERNE GLOCKE | stark | Glocke an einen Faden: Sie rennt zum Ton. | 3 Schläge |
| SCHATTENFEDER | nutzlos | Sie spürt Berührung, nicht Geräusch. | - |

### THE SCARECROW

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| BLUTKRISTALL | stark | Er pulsiert nur an der echten Vogelscheuche. | keine Richtung |
| POLAROIDKAMERA | teilweise | Auf dem Foto glüht nur sein Auge. | 2 Sekunden Entwicklung |
| TASCHENLAMPE | teilweise | Sein Glutauge spiegelt das Licht. | Akku |

### THE HORNED KING

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| POLAROIDKAMERA | stark | Das Foto zeigt die leere Rüstung und den Glutstein im Rücken. | 3 Fotos |
| SCANNER | stark | Zeigt den Kern: 'GLUTSTEIN RÜCKEN'. | 3 Sekunden freie Sicht |
| SANDUHR | teilweise | 3 Sekunden, um hinter ihn zu kommen. | einmal |
| SICHERHEITSSCHLOSS | teilweise | Hält ihn 30 Sekunden, dann bricht er das Tor. | einmal |
| SCHUTZAMULETT | nutzlos | Seine Klinge ist Eisen, kein Zauber. | - |

### THE DOCTOR

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| ENERGIEFLASCHE | stark | Ruhiger Puls: Für ihn bist du kein Patient. | 20 Sekunden |
| SEHERKUGEL | teilweise | Zeigt, an welcher Wand er lauschen wird. | zweimal |
| SCHATTENFEDER | nutzlos | Er hört dein Herz, nicht deine Schritte. | - |
| STOPPUHR | nutzlos | Das Ticken lockt ihn wie ein Puls. | - |

### THE MACHINE

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| FUNKGERÄT | stark | Störsignal auf seiner Frequenz: 2 Sekunden blind. | 2 Ladungen |
| ALTER SCHLÜSSEL | stark | Die alte Wartungstür hat kein Funkschloss. | eine Tür |
| ENERGIEKRISTALL | teilweise | Überladung lässt ihn neu starten. | einmal |
| STOPPUHR | teilweise | Zeigt die Zeit bis zur nächsten Patrouille. | nur Zeit |
| SCHUTZAMULETT | nutzlos | Gegen Maschinen wirkt kein Schutzzauber. | - |

### THE GRINNER

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| POLAROIDKAMERA | stark | Der Blitz blendet ihn 5 Sekunden, bevor er dich ansieht. | 3 Fotos |
| SPIEGEL | teilweise | Ansehen ohne Augenkontakt: über den Spiegel. | zeigt nur den Winkel |
| SCHUTZAMULETT | teilweise | Bricht eine Lähmung. | einmal |

### THE RAVEN

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| SILBERNE GLOCKE | stark | Was glänzt und klingt, zieht sie weg. | 3 Schläge |
| SPIEGEL | teilweise | Ein Lichtreflex lockt ihre Raben. | zeigt nur den Winkel |
| SCHATTENFEDER | teilweise | Ihre Raben halten dich für einen der ihren. | 15 Sekunden |

### THE FORGOTTEN

| Gegenstand | Wirkung | Wie | Grenze |
|---|---|---|---|
| KOMPASS | stark | Es löscht deinen Weg. Der Kompass weiß ihn noch. | Richtung, nicht Weg |
| SEHERKUGEL | teilweise | Zeigt, wo es als Nächstes die Dunkelheit füllt. | zweimal |
| WIEDERHOLUNGSUHR | teilweise | Holt die letzte Erinnerung zurück. | einmal |
| SANDUHR | nutzlos | Es steht außerhalb der Zeit. | - |
