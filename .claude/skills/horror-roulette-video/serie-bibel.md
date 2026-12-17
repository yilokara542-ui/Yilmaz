# Serien-Bibel: feste Figuren, Gegenstände und Ablauf

`[FB]` Vom Nutzer verlangt (17.12.2026): eigenständige, wiedererkennbare Horrorfiguren, in **jeder Szene und jeder Folge exakt gleich**.
Gezeichnet sind sie **nur** in `videos/_serie/cast.py` (Monster, Gegenstände) und `videos/_serie/film.py` (Spielfigur, Welt).
Neue Folgen importieren diese Dateien (`sys.path` auf `videos/_serie`) und zeichnen nie eigene Varianten.
Modellblatt zum Nachschauen: `videos/_serie/modelsheet.png` (neu erzeugen mit `python3 videos/_serie/modelsheet.py`).

`[FB]` Gemeinsamer Stil (Nutzer-Vorgabe, 17.12.2026): **dünne schwarze Kontur** (`#0b0b0e`), **flache Farben ohne Schattenflächen**,
einfache runde oder ungewöhnliche Kopfformen, minimale Gesichter, einfache Proportionen, ganzer Körper sichtbar, leicht animierbar,
kein Realismus, kein 3D, keine Texturen. Leuchtende Augen mit Lichthof (Klasse `glow`).
Proportionen nie pro Szene ändern, nur als Ganzes skalieren.

## Die sechs Monster `[FB]` (Designs vom Nutzer, ersetzen Puppet und Watcher)

| | THE HOLLOW | THE WHISPER | THE WRAITH | THE STRAWMAN | THE PALE GIRL | THE GRIN |
|---|---|---|---|---|---|---|
| Design (Nutzer) | sehr groß, extrem dünn, **komplett weißer Kopf ohne Gesicht**, schwarzer Anzug (weißes Hemd, schwarze Krawatte), lange dünne Arme, schwarze Hände mit langen Fingern | **schwebender blasser Kopf ohne Körper**, lange glatte schwarze Haare (Mittelscheitel, Strähnen hängen spitz nach unten), winzige rote Augen, rätselhaftes schiefes Lächeln | großer dünner **schwarzer** Humanoid, **riesiges geschwungenes Geweih** (Knochenfarbe), leuchtend blaue Augen, sehr lange Arme mit Krallen | dünne **Vogelscheuche**: alter brauner Strohhut, Sackkopf mit Zickzack-Naht-Mund, rot glühende Augen, schmales grünes Hemd mit Flicken, lange Arme, Stroh an Händen und Füßen | **Geistermädchen**: großer runder weißer Kopf, lange schwarze Haare mit Pony, kleine schwarze Punktaugen, schlichtes weißes Kleid, dünne blasse Arme und Beine | großer dünner **schwarzer Schatten**-Humanoid, **riesiges weißes unnatürliches Lächeln** mit Zähnen, winzige weiße Punktaugen, lange Arme und Beine |
| Palette | Anzug `#262630`, Kopf `#f4f3ee`, Augen Rot `#ff2a2a` | Haut `#ece8de`, Haar `#0d0d12`, Rot | Körper `#1c1c25`, Geweih `#ddd3bb`, Blau `#4fd8ff` | Sack `#cdb689`, Hut `#7a5530`, Hemd `#4f5f42`, Stroh `#e2c565`, Rot | Kopf/Kleid `#f6f6f2`, Haar `#0d0d12` | Körper `#121219`, Zähne `#f6f6f2` |
| Akzent (Name, Rahmen) | `#ff2a2a` | `#ff5fa2` | `#4fd8ff` | `#ffb02a` | `#a8d8ff` | `#f2f2f2` |
| Bewegung | lautlos, langsam, Kopf neigt sich, Finger krümmen sich. **Ohne Gesicht** – rote Augen glühen nur auf, wenn er erwacht/jagt (`hollow(p, eyes=True)`). Im Licht friert er ein | schwebt auf und ab, Haare treiben wie unter Wasser, Kopf neigt sich, Augen pulsieren | steht still wie ein Jäger, Geweih-Kopf schwenkt langsam, Arme pendeln, Augen pulsieren | steif wie am Pfahl, Kopf schnappt ruckartig zur Seite, Arme baumeln, Hut wackelt | neigt den großen Kopf sehr weit, blinzelt langsam, wiegt sich wie ein wartendes Kind | Lächeln wird zu breit (pulsiert), Kopf zuckt, lange Glieder pendeln |
| Fähigkeit (Auswahltext) | KEIN GESICHT. BEWEGT SICH NUR IM DUNKELN. | FLÜSTERT DEINEN NAMEN. DREH DICH NIE UM. | JAGT IM NEBEL. SIEHT DICH IM DUNKELN. | STEHT NIE DORT, WO DU IHN ZULETZT SAHST. | ZÄHLT BIS ZEHN. DANN SUCHT SIE DICH. | SEIN LÄCHELN IST DAS LETZTE, WAS DU SIEHST. |
| Kurzwort | LAUTLOS | SCHWEBT | JÄGER | REGLOS | SPIELT | LÄCHELT |

Code: `C.monster(kind, prefix)`, Reihenfolge `C.ORDER`, Kuppel-/Auswahl-Reihenfolge `C.ORDER_SWIPE`, Drehpunkte `C.PIVOT[kind]`,
Bewegung `monster_life()` in `videos/03_hollow_laterne/build.py`. Nahaufnahme bisher nur `C.hollow_face()` (weißer Kopf ohne Gesicht, rote Augen + Risse).
Weitere Nahaufnahmen beim ersten Einsatz in `cast.py` ergänzen, gleiche Farben und Merkmale.
Hinweis: THE HOLLOW erinnert an bekannte „Slender“-Creepypasta-Figuren; Name, Krawatte und rote Augen bleiben eigen, keine Tentakel, kein „Slender“-Name.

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

### `[FB]` THE SLEEPWALKER (zweite Spielfigur, Nutzer-Design 17.12.2026)

`F.sleepwalker()` in `videos/_serie/film.py`, Bild: `videos/_serie/sleepwalker.png` (neu: `python3 videos/_serie/sleepwalker_sheet.py`).
Großer runder weißer Kopf (ohne Schattierung), kleine schwarze Ovalaugen mit schweren Lidern (müde), leichte Augenringe, gerader Mund,
dünne schwarze Arme und Beine, schwarze runde Hände, **rot gestreifter Pyjama** (`#d0313b`, Streifen `#f6d4d2`, kurze Ärmel, Knöpfe),
**rote gestreifte Schlafmütze** mit dunkelrotem Bund, Zipfel hängt zur Seite, **kleiner Bommel** (kein Fell-Rand, sonst wirkt es wie eine Weihnachtsmütze),
**rote Hausschuhe** mit hellem Rand. Flach, saubere schwarze Kontur, keine Schatten.
Gleiche Rig-Ids und Drehpunkte wie `F.hero()` (`HERO_PIVOT`, Ausdrücke neutral/unsure/fear/shock/closed/relief, `hold=` für Gegenstände): in jeder Szene 1:1 austauschbar.
Noch in keinem Video eingesetzt.

## Wie die Kombination die Geschichte steuert (Pflicht)

Jede Geschichte = **Regel des Monsters × Mechanik des Gegenstands**. Daraus entstehen Spannung, Wendepunkt und Pointe.
Der Gegenstand ist das ganze Video sichtbar (in der Hand, als HUD-Zähler) und verbraucht sich. Die Pointe bricht genau die Sicherheit,
die der Gegenstand versprochen hat. Ideen für die 24 Kombinationen (Folge 03 erledigt):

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
| Whisper + Laterne | Im Licht flüstert sie nicht – aber die Flamme flackert jedes Mal, wenn sie deinen Namen sagt. |
| Whisper + Spiegel | Der Spiegel zeigt, was hinter dir ist, ohne dass du dich umdrehst. Bis sie im Spiegel vor dir ist. |
| Whisper + Uhr | Im Zeitstopp hörst du endlich, was sie flüstert. |
| Whisper + Maske | Die Maske macht dich unsichtbar, aber nicht stumm: sie hört dich atmen. |
| Strawman + Laterne | Im Licht steht er immer still auf dem Feld. Jedes Mal ein Feld näher. |
| Strawman + Spiegel | Im Spiegel ist sein Pfahl leer. |
| Strawman + Uhr | Jeder Zeitstopp: er ist schon woanders. |
| Strawman + Maske | Mit der Maske hält er dich für eine Vogelscheuche – und stellt sich neben dich. |
| Pale Girl + Laterne | Versteckspiel: die Laterne verrät dein Versteck. |
| Pale Girl + Spiegel | Sie zählt nur, solange du sie im Spiegel ansiehst. |
| Pale Girl + Uhr | Sie zählt bis zehn, die Uhr hält bei neun an. Dreimal. |
| Pale Girl + Maske | Sie findet dich nicht. Sie findet die Maske. |
| Grin + Laterne | Im Licht ist er nur ein Schatten. Nur das Lächeln bleibt, wenn die Flamme ausgeht. |
| Grin + Spiegel | Im Spiegel lächelst du auch. |
| Grin + Uhr | Im Zeitstopp ist nur sein Lächeln nicht eingefroren. |
| Grin + Maske | Unter der Maske beginnst du zu lächeln. |

## Fester Ablauf jeder Folge (55–70 s)

| Zeit | Teil |
|---|---|
| 0–7,3 s | `[FB]` **Intro „EIN MONSTER BRICHT AUS.“**: Glaskuppel-Halle, Swipe durch 3 Kuppeln (je ca. 0,6 s Halt), beim 4. Swipe unerwartet Riss → Swipe zurückgerissen, Licht flackert, Kopf dreht sich, Augen glühen, Zoom, Kuppel zerspringt, Rauch, „AUSGEBROCHEN“ |
| 7,4–17,4 s | „Du hast zehn Sekunden. Wähle dein Monster.“ + sichtbarer 10-Sekunden-Countdown (Ring oben rechts, letzte 3 rot) über beide Runden |
| 7,3–10,8 s | **Runde 1: Monster**: 6 Glaskuppeln im 3×2-Raster (ausgebrochene Kuppel zerbrochen), Name + Kurzwort, großes Infofeld mit Fähigkeit; roter Rahmen + Lichtschein springt wie ein Glücksrad (Tick-Sound), bremst, landet; die anderen dunkeln ab |
| 10,7–12,6 s | **Bestätigung**: dunkel, gewähltes Monster groß in der Mitte, rote Strahlen, Name knallt rein (Stimme sagt ihn), Stempel „GEWÄHLT“ |
| 12,4–15,7 s | **Runde 2: Waffe**: eigene Szene, Kartenreihe fährt von unten rein, gewähltes Monster bleibt groß und blass im Hintergrund, gleiche Highlight-Mechanik |
| 15,6–17,7 s | **Kombination**: Monster + Gegenstand zusammen, „ÜBERLEBE DIE NACHT.“, Kamera fährt in den Gegenstand → Geschichte |
| ca. 17,7–64 s | Geschichte mit HUD oben: links Kombination, rechts Zähler des Gegenstands |
| letzte 5–6 s | CTA: Frage „WELCHE KOMBINATION HÄTTE DIE BESTEN ÜBERLEBENSCHANCEN?“, alle 6 Monster + 4 Gegenstände, Kasten „SCHREIB DEINE MONSTER-WAFFEN-KOMBI IN DIE KOMMENTARE“, Stimme fragt natürlich nach |
