# Serien-Bibel: feste Figuren, Gegenstände und Ablauf

`[FB]` Vom Nutzer verlangt (17.12.2026): eigenständige, wiedererkennbare Horrorfiguren, in **jeder Szene und jeder Folge exakt gleich**.
Gezeichnet sind sie **nur** in `videos/_serie/cast.py` (Monster, Gegenstände) und `videos/_serie/film.py` (Spielfigur, Welt).
Neue Folgen importieren diese Dateien (`sys.path` auf `videos/_serie`) und zeichnen nie eigene Varianten.
Modellblatt zum Nachschauen: `videos/_serie/modelsheet.png` (neu erzeugen mit `python3 videos/_serie/modelsheet.py`).

Gemeinsamer Stil (alle gehören in ein Universum): dicke schwarze Kontur (`#0b0b0e`), flache Farbflächen mit genau einer
Schattenfläche auf der rechten Seite, leuchtende Augen mit Lichthof (Klasse `glow`), einfache klare Formen.
Proportionen nie pro Szene ändern, nur als Ganzes skalieren.

## Die vier Monster

| | THE HOLLOW | THE WRAITH | THE PUPPET | THE WATCHER |
|---|---|---|---|---|
| Silhouette | extrem groß und dünn (1330), Arme bis unter die Knie, glatter Eierkopf ohne Haare/Hut | Rauchkörper ohne Beine, schwebt, zwei verdrehte asymmetrische Hörner + Dornenkranz | menschengroße Marionette (Kopf bei ca. 880), Fäden zum Spielkreuz darüber | riesige gebückte Masse, sehr breit, schleifende Arme, kleiner Kopf, 6 schwebende Augen um ihn |
| Palette | Anthrazit-Blau `#20253a`, Porzellan `#f1ede4`, Rot `#ff2a2a` | Violett-Schwarz `#1a1427`/`#2a2040`, Horn `#a8afc4`, Eisblau `#4fd8ff` | Anzug `#1a1820`, Porzellan `#f2eadc`, Fliege `#8a1218`, Rouge `#d96a78` | Bleich-Oliv `#cdd1ba`, Schatten `#a7ac93`, Gelb `#ffd23a` |
| Gesicht (aus der Ferne erkennbar) | weißes Porzellan, schwarze Mandel-Augenhöhlen mit roten Glutpupillen, feiner Riss | schwarze Kapuzenleere mit zwei blau glühenden Schlitzaugen | gesprungenes Porzellan, ausgebrochenes Loch, zu breites gemaltes Lächeln, Kieferlinien | Augen zugenäht, Mund-Naht mit kleinen Zähnen (die Augen schweben frei) |
| Bewegung | lautlos, langsam: kaum Atmen, Kopf neigt sich sehr langsam, Finger krümmen sich, Augen pulsieren. **Im Licht friert er komplett ein**, bewegt sich nur im Dunkeln (zwischen zwei Bildern steht er anders) | schwebt auf und ab, Rauchschichten verformen sich ständig gegeneinander, Schwaden peitschen, Augen flackern | ruckartig wie an Fäden: Kopf schnappt, Arme werden hochgerissen und fallen, Kiefer klappt, Beine baumeln, nie weich | sehr langsam, schweres Atmen; jedes der 6 Augen schwebt, blinzelt und schaut einzeln umher |
| Fähigkeit (Auswahltext) | BEWEGT SICH NUR IM DUNKELN | WIRD ZU RAUCH. KEINE TÜR HÄLT IHN. | LÄCHELT IMMER. FOLGT DEINER STIMME. | SECHS AUGEN. SIEHT DICH ÜBERALL. |
| Kurzwort | LAUTLOS | FORMLOS | AN FÄDEN | ALLSEHEND |

Code: `C.monster(kind, prefix)`, Drehpunkte `C.PIVOT[kind]`, Bewegung `monster_life()` in `videos/03_hollow_laterne/build.py`.
Für Nahaufnahmen gibt es bisher `C.hollow_face()`. Weitere Gesichter (Puppet, Watcher, Wraith) beim ersten Einsatz in `cast.py` ergänzen, mit gleichen Farben und Merkmalen.

## Die vier übernatürlichen Gegenstände („Waffen“)

| | THE BLOOD LANTERN | THE BROKEN MIRROR | THE TIMEKEEPER | THE FORGOTTEN MASK |
|---|---|---|---|---|
| Deutsch | DIE BLUTLATERNE | DER ZERBROCHENE SPIEGEL | DER ZEITWÄCHTER | DIE VERGESSENE MASKE |
| Aussehen | alte Eisenlaterne, rotes Glas, rote Flamme, Messingsockel mit Gravur „LASS SIE NIE AUSGEHEN“ | ovaler Handspiegel, Silberrahmen mit Perlen, Glas gesprungen, Splitter schweben | goldene Taschenuhr an Kette, gesprungenes Glas, Zahnrad im Fenster | blasse Zeremonienmaske, lila glühende Augenlöcher, schwarze Tränen, Bänder |
| Animation | pendelt am Griff, Flamme flackert, Lichthof pulsiert | Glanz wandert übers Glas, im Glas öffnet sich ein rotes Auge | Zeiger laufen rückwärts, Zahnrad dreht, Uhr pendelt | schwebt und dreht sich leicht, Augen glühen, Tränen laufen |
| Fähigkeit | SCHÜTZT DICH, SOLANGE SIE BRENNT | ZEIGT, WAS HINTER DIR STEHT | HÄLT DIE ZEIT AN. DREIMAL. | MACHT DICH UNSICHTBAR. FAST. |
| HUD-Zähler in der Geschichte | FLAMME 5 Balken → 0 | RISSE 0 → 5 | STOPPS 3 → 0 | ZEIT UNSICHTBAR (Sekunden) |

Code: `C.item(kind, prefix)`, Bewegung `item_life()`.

## Die Spielfigur (du)

`F.hero()`: großer runder weißer Kopf, blau gestreifte Kleidung, dunkelblaue Mütze, schwarze Hände und Beine.
Trägt den gewählten Gegenstand in der rechten Hand (`hold=`; Laterne in Skala 0,42).

## Wie die Kombination die Geschichte steuert (Pflicht)

Jede Geschichte = **Regel des Monsters × Mechanik des Gegenstands**. Daraus entstehen Spannung, Wendepunkt und Pointe.
Der Gegenstand ist das ganze Video sichtbar (in der Hand, als HUD-Zähler) und verbraucht sich. Die Pointe bricht genau die Sicherheit,
die der Gegenstand versprochen hat. Ideen für die 16 Kombinationen (Folge 03 erledigt):

| Monster + Gegenstand | Mechanik / Pointe |
|---|---|
| Hollow + Laterne ✔ (Folge 03) | Er bewegt sich nur im Dunkeln, die Flamme wird kleiner. Im sicheren Haus brennt kein Licht. Die Laterne geht aus. |
| Hollow + Spiegel | Im Spiegel steht er immer einen Schritt näher als in echt. Am Ende ist im Spiegel nur noch sein Gesicht. |
| Hollow + Uhr | Jeder Zeitstopp ist für ihn Dunkelheit: während alles steht, kommt er näher. Der dritte Stopp … |
| Hollow + Maske | Die Maske macht dich unsichtbar, aber nur im Licht. |
| Wraith + Laterne | Sein Rauch erstickt die Flamme bei jedem Vorbeiziehen. |
| Wraith + Spiegel | Nur im Spiegel hat er eine feste Form. Nur dann hält ihn eine Tür auf. |
| Wraith + Uhr | Im Zeitstopp gefriert der Rauch zu einer Wand, durch die du gehen musst. |
| Wraith + Maske | Mit der Maske kannst du in seinem Rauch atmen, bis sie zu glühen aufhört. |
| Puppet + Laterne | Das Licht zeigt die Fäden. Einer führt nicht zu ihm, sondern zu dir. |
| Puppet + Spiegel | Im Spiegel hängst du an Fäden. |
| Puppet + Uhr | Er bewegt sich nur, wenn die Uhr tickt. Du musst sie anhalten, dreimal. |
| Puppet + Maske | Mit der Maske hält er dich für eine Puppe und nimmt dich mit. |
| Watcher + Laterne | Licht zieht die Augen an. Löschst du es, siehst du sie nicht mehr kommen. |
| Watcher + Spiegel | Seine Augen sehen keine Spiegelbilder: du gehst rückwärts, nur mit dem Spiegel. |
| Watcher + Uhr | Im Zeitstopp bewegen sich nur noch seine Augen. |
| Watcher + Maske | Die Maske versteckt dich, nur eines seiner Augen findet immer die Augenlöcher der Maske. |

## Fester Ablauf jeder Folge (55–70 s)

| Zeit | Teil |
|---|---|
| 0–2 s | Hook: „DU HAST 10 SEKUNDEN.“ + „WÄHLE DEIN MONSTER UND SEINE WAFFE.“ (Stimme sagt es), Herzschlag, Bass-Hits, Monster-Silhouetten im Dunkeln |
| 2–12 s | sichtbarer 10-Sekunden-Countdown (Ring oben rechts, Piepen, letzte 3 rot) |
| 1,9–6,5 s | **Runde 1: Monster**: 4 Karten in einer Reihe, Name + Kurzwort, großes Infofeld mit Fähigkeit; roter Rahmen + Lichtschein springt wie ein Glücksrad (Tick-Sound), bremst, landet; die anderen dunkeln ab |
| 6,5–8,4 s | **Bestätigung**: dunkel, gewähltes Monster groß in der Mitte, rote Strahlen, Name knallt rein (Stimme sagt ihn), Stempel „GEWÄHLT“ |
| 8,3–12 s | **Runde 2: Waffe**: eigene Szene, Kartenreihe fährt von unten rein, gewähltes Monster bleibt groß und blass im Hintergrund, gleiche Highlight-Mechanik |
| 12–14 s | **Kombination**: Monster + Gegenstand zusammen, „ÜBERLEBE DIE NACHT.“, Kamera fährt in den Gegenstand → Geschichte |
| ca. 14–60 s | Geschichte mit HUD oben: links Kombination, rechts Zähler des Gegenstands |
| letzte 5–6 s | CTA: Frage „WELCHE KOMBINATION HÄTTE DIE BESTEN ÜBERLEBENSCHANCEN?“, alle 4 Monster + 4 Gegenstände, Kasten „SCHREIB DEINE MONSTER-WAFFEN-KOMBI IN DIE KOMMENTARE“, Stimme fragt natürlich nach |
