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

### ~~THE SLEEPWALKER~~ (abgelöst am 17.12.2026 durch THE OUTCAST – nur noch Archiv)

`F.sleepwalker()` in `videos/_serie/film.py`, Bild: `videos/_serie/sleepwalker.png` (neu: `python3 videos/_serie/sleepwalker_sheet.py`).
Großer runder weißer Kopf (ohne Schattierung), kleine schwarze Ovalaugen mit schweren Lidern (müde), leichte Augenringe, gerader Mund,
dünne schwarze Arme und Beine, schwarze runde Hände, **rot gestreifter Pyjama** (`#d0313b`, Streifen `#f6d4d2`, kurze Ärmel, Knöpfe),
**rote gestreifte Schlafmütze** mit dunkelrotem Bund, Zipfel hängt zur Seite, **kleiner Bommel** (kein Fell-Rand, sonst wirkt es wie eine Weihnachtsmütze),
**rote Hausschuhe** mit hellem Rand. Flach, saubere schwarze Kontur, keine Schatten.
Gleiche Rig-Ids und Drehpunkte wie `F.hero()` (`HERO_PIVOT`, Ausdrücke neutral/unsure/fear/shock/closed/relief, `hold=` für Gegenstände): in jeder Szene 1:1 austauschbar.
Noch in keinem Video eingesetzt.

### `[FB]` THE OUTCAST – Protagonist und Gesicht der Serie (ab 17.12.2026, ersetzt alle früheren Spielfiguren)

**`[FB]` DESIGN v3 – minimalistisch (18.12.2026, Master-Prompt „Komplettes Charakterdesign“, gilt ab Folge 2 v4 für ALLE Folgen, hat Vorrang vor Aussehen/Redesign v2 darunter):**
- Orientierung an der Einfachheit eines Referenz-Accounts, **ohne ihn zu kopieren**. Das Referenzbild lag nicht bei; die Figur ist aus dem Text gebaut.
- **Kopf:** fast rund, blassgrau `#d8d7dc`, dicke schwarze Kontur (LW 6), keine realistischen Merkmale.
- **Gesicht:** schwarze ovale Augen mit weißem Glanzpunkt, kleiner Mund, einfache Brauen.
- **Kapuze:** dunkelrot `#7c1820`, umrahmt den Kopf, Gesicht bleibt ganz sichtbar.
- **Erkennungszeichen** (statt der Narbe, für Minimalismus): kleine Spitze hinten an der Kapuze, **Kerbe im linken Kapuzenrand**, zwei ungleich lange helle Kordeln.
- **Körper:** kompakter Hoodie ohne Logos und Muster mit leichter Abnutzung (Bauchtasche, ausgefranste Bündchen); dünne schwarze Arme und Beine; schwarze Kugelhände; schwarze Schuhe.
- **8 Ausdrücke** (`outcast.EXPRS`, weiche Übergänge mit `K.expr`): neutral, unsicher, Angst, Panik, Überraschung, erschöpft, Erleichterung, entschlossen. Jeder ändert mindestens 2 Merkmale; keine Emoji-Gesichter.
- **Bewegungen:** gehen (`walk`), vorsichtig gehen (`cautious_walk`), rennen (`walk(run=True)`), abrupt stoppen (`abrupt_stop`), umdrehen (`turn_around`), über die Schulter schauen (`look_over_shoulder`), erschrocken zurückweichen (`startle`, `back_away`), zittern (`tremble`), ducken (`duck`/`hide`; nur die Beine knicken, der Kopf wird nie gestaucht), greifen (`reach`), zeigen (`point`), umsehen (`look_around`), erschöpft stehen (`exhausted_stand`), Erleichterung (`relief`).
- **Er darf die Monster nie überstrahlen:** keine Leuchtfarben, kein Glow auf der Figur.
- **Designbogen:** `_serie/outcast_reference.png` (Front, Dreiviertel, Seite, Rücken, 6 Posen) und `outcast_expressions.png` (8 Ausdrücke). Tests: `lastnight/test_hero.py`.
- **Vergangenheit:** Die Hinweise 3/5/7/8 zeigen jetzt auf die Kapuzen-Kerbe statt auf die Narbe (`universe.HERO["past_clues"]`).

**Quelle:** `videos/_serie/outcast.py` (einzige Zeichnung), Kanon `lastnight/universe.py` → `HERO`, Test `lastnight/test_hero.py`.
Referenzblätter: `_serie/outcast_reference.png`, `outcast_expressions.png`, `outcast_lighttest.png` (neu: `python3 videos/_serie/outcast_sheet.py`).

**Aussehen:**
- junger Mann, schlank, natürliche Proportionen (Gesicht ca. 1/7 der Höhe, Figur 760 Einheiten hoch)
- blasse Haut `#e6dcd3`
- zerzauste schwarze Haare, spitze Strähnen fallen ins Gesicht, eine lange über seinem linken Auge
- dunkle, müde Augen mit halb bedeckter Iris und leichten Augenringen; ernster Blick
- **Dunkelrote Kapuzenjacke `#7c1820`**, offen, Kapuze meist auf, graue Kordeln. Darunter schwarzes Shirt, dunkle Hose `#1e2028`, schwarze Schuhe, keine Accessoires.
- **Narbe:** senkrecht durch seine RECHTE Augenbraue (im Bild links), Braue geteilt, zwei feine Querstriche wie genäht. Sie ist in jeder Ansicht gleich; in der Seitenansicht nach rechts sichtbar.
- **Stil:** dunkle 2D-Illustration, feine schwarze Kontur, Zellschatten mit Licht von links oben. Rot leuchtet gegen schwarz-graue Umgebungen. Nie realistisch, nie 3D.

**`[FB]` Redesign v2 (17.12.2026, Folge 2 v3, gilt für alle Folgen):** Rote Kapuze, 2D-Stil und Silhouette bleiben. Neu und verbindlich:
- erwachsener und geheimnisvoller: schmaleres, kantiges Gesicht, hohle Wangen, längere Nase, Schatten der Kapuze auf der Stirn, Kopf leicht eingezogen, Schultern hochgezogen (Anspannung)
- dunkle, ausdrucksstarke Augen: Augenhöhlen-Schatten `#8c7672`, große fast schwarze Iris `#0c0a10`, gedämpftes Augenweiß `#cdc6c0`, Mund neutral nach unten
- getragene Kleidung: Schmutz und Zickzack-Riss am Shirt, ausgefranster Saum und Ärmelbündchen, Riss am linken Ellbogen, abgewetztes Knie, ausgefranster Hosensaum, Kerbe im Kapuzenrand
- Prüfung: `test_hero.py` (16 Tests), Blätter neu erzeugt. Jede Szene nutzt weiter nur `K.hero_at()`.

**Persönlichkeit:** geheimnisvoll, ruhig, zurückhaltend, beobachtet genau, intelligent, zeigt selten Gefühle, vertraut niemandem leicht, gibt nicht auf. Er schreit nicht. Taucht ein Monster auf, versucht er erst zu verstehen, dann handelt er.

**Ausdrücke:** neutral, misstrauisch, konzentriert, erschrocken, verängstigt, wütend, entschlossen, erschöpft.

**Bewegungen** (`kit.py`):

| Bewegung | Funktion |
|---|---|
| Gehen und Rennen | `walk` |
| Umsehen | `look_around` |
| Zurückweichen | `back_away` |
| Erschrecken | `startle` |
| Verstecken und Beobachten | `hide`, `peek` |
| Untersuchen | `inspect` |
| Tür öffnen | `reach` |
| Umdrehen | `turn_around` |
| Erleichterung | `relief` |

**Vergangenheit (pro Folge ein kleiner Hinweis, Auflösung erst in Staffel 2):**
1. Der Notausgang erkennt ihn: „WILLKOMMEN ZURÜCK“.
2. Zweite rote Jacke mit Etikett „005“.
3. Altes Tankstellen-Foto: ein Junge mit derselben Narbe.
4. Ein dritter Punkt auf dem Tracker, dort wo er steht.
5. Akte SUBJECT 005: „ENTKOMMEN – ERINNERUNG GELÖSCHT“.
6. Vermisstenplakat ohne Gesicht, aber mit der Jacke.
7. Der Ranger: „Daher die Narbe.“
8. Die Narbe ist dort, wo ein Chip entfernt wurde. Wer ihn entfernt hat, bleibt offen.

Damit ist **SUBJECT 005 = THE OUTCAST** (bisher der Sleepwalker).

**THE OTHER (027)** ist sein grauer Doppelgänger: graue Kapuzenjacke, lidlose Augen, Narbe **gespiegelt** in der linken Braue.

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


---

## `[FB]` KAMMERWELT – FORTLAUFENDE MONSTERWELT (ab 19.12.2026, Folge 3; hat Vorrang)

Konzept: `videos/16_kammerwelt_m07_e03/KONZEPT.md` · Zustand: `videos/_serie/kammerwelt/WELTZUSTAND.md` (automatisch erzeugt) · Karten: `videos/_serie/kammerwelt/weltkarte_nach_fNN.png`.

- **Grundsatz:** Jedes ausgebrochene Monster bleibt in der Welt, bis eine Folge sein Ende zeigt. Pro Folge bricht genau eins aus. Die Welt wird mit jeder Folge gefährlicher.
- **Kanon:** Das Überlebens-Ende jeder Folge. Das andere Ende ist ein „Was wäre wenn“.
- **Welt (13 Orte):**
  - Labor – Notausgang – Wald – Lichtung – Hütte – Waldstraße – Dorf
  - Dorf – Tankstelle – Stadt – Krankenhaus
  - Dorf – Schule – Tunnel
  - Tunnel – Labor / Krankenhaus / Forschungszentrum
- **Folge 2 neu produziert (19.12., `videos/17_kammerwelt_m07_e02_neu/`, „ER JAGT IHRE TRÄNEN“):**
  - Start im Wald direkt nach Folge 1; ihre Tränen fallen hinter ihm.
  - 03:17 → Kammer 8 THE CRAWLER bricht aus.
  - Laborkisten auf der Lichtung, eine trägt „FÜR 005“ (Hinweis F2).
  - Seherkugel: Vision beim Rennen, 1 Blick verbraucht.
  - Zwei Monster: Der Crawler jagt die Tropfen des Weeping Girl, und die Tropfen folgen dem Helden.
  - Kanon: Schuhe aus, ihr Lied summen; die Tropfen ziehen weg, der Crawler folgt ihnen; Schuhwurf an der Hütte.
  - Neue Frage: Wer oder was ist 005?
  - `[FB 19.12.]` **Cliffhanger = letzte Ladung der Seherkugel:** In der Hütte glüht die Kugel ein letztes Mal. Die Vision zeigt das Labor: Das Glas von Kammer 01 (THE LAUGHING MAN) bricht. Danach springt die Kugel und wird schwarz. Kanon nach Folge 2: Kugel **verbraucht**. Folge 3 beginnt also ohne Kugel, und der Held weiß schon, was ausgebrochen ist.
- **Stand nach Folge 2 (neu produziert):**
  - Frei: WEEPING GIRL (Wald, beruhigt) und CRAWLER (unter der Hütte).
  - Held in der Hütte, barfuß, ein Schuh.
  - Im Inventar: Taschenlampe (1 Balken), Seherkugel **verbraucht** (schwarz, gesprungen; letzte Vision = Kammer 01 bricht auf).
- **Folge 3 „DIE JAGD“ (geplant):**
  - K-01 LAUGHING MAN + SCANNER (gezogen).
  - Hook: zwischen Crawler und Weeping Girl.
  - Der Clown kommt als Wachmann, den der Held kennt.
  - Das letzte Licht zeigt den Clown-Schatten, der Crawler greift den Clown an.
  - Cliffhanger: Der Clown trägt das Gesicht des Helden.
- **Rollen:**

  | Monster | Rolle |
  |---|---|
  | Weeping Girl | Verfolgerin (Umdrehen verboten) |
  | Crawler | der Boden selbst, verändert die Welt (Risse, Einstürze) |
  | Laughing Man | Verräter, trägt ab F3 das Gesicht des Helden |

  Neue Monster bekommen eine eigene, andere Rolle.
- **Bogen:**
  1. DREH DICH NICHT UM
  2. ER SPÜRT JEDEN SCHRITT
  3. DIE JAGD
  4. KEIN SICHERER ORT (Dorf, Hütte eingestürzt)
  5. DAS SIGNAL (Tankstelle, Funkanlage: „Hier Schule. Wir sind noch fünf.“)
  6. DIE FALSCHE TÜR (Schule, mehrere Monster)
  7. DIE ÜBERLEBENDEN (eine Frau summt sein Wiegenlied)
  8. DIE WAHRHEIT (Forschungszentrum: Das System öffnet jede Nacht eine Kammer, um Subjekt 005 zurückzuholen. Er ist 005.)
- **Vergangenheits-Hinweise:**

  | Folge | Hinweis |
  |---|---|
  | F1 | Wiegenlied |
  | F2 | Laborkiste „FÜR 005“ (nur im Bild) |
  | F3 | Er kennt den Wachmann |
  | F4 | Vermisstenplakat |
  | F5 | Foto mit Narbe |
  | F6 | Bett 005 |
  | F7 | „Daher die Narbe.“ |
  | F8 | Chip |

## `[FB]` KAMMERWELT – Name, Look und Ablauf der Serie (ab 18.12.2026, Folge 2 v3; hat Vorrang vor dem Labor-Ablauf darunter)

- **Serienname:** KAMMERWELT. Die 20 Kammern, die Datenbank 20/20, THE OUTCAST und die Ziehung bleiben (Identität).
- **Farbsystem:**

  | Farbe | Bedeutung |
  |---|---|
  | ROT | Gefahr |
  | ORANGE | Warnung / Labor |
  | VIOLETT | Vision / Kugel |
  | BLAU | Nacht / Sicherheit |
  | GRÜN | Erfolg |

- ~~**Ablauf jeder Folge (55–75 s):**~~ `[FB 19.12.]` abgelöst ab Folge 3 durch „FORTLAUFENDE MONSTERWELT“ (unten). Alter Ablauf (Folge 1–2):
  1. ~~Hook-Ereignis (0–2 s)~~ `[FB 19.12.]` kein Monster am Anfang: Bild 1 ist der Titel „KAMMERWELT · FOLGE N“
  2. Titel „19 MONSTER. EIN AUSBRUCH. KEINER IST SICHER.“ (Zahl = verbliebene Monster)
  3. lebendige Wand
  4. zufälliger Stopp
  5. Ausbruch und Steckbrief durch Bild
  6. Wald + Gegenstand
  7. Vision / Hinweis
  8. Beweis der Regel
  9. Entscheidung A/B mit 3-2-1
  10. Folge
  11. „KAMMER 0X / ÜBERLEBT.“ oder „NICHT ÜBERLEBT.“ + Warum
  12. Pause
  13. „ABER ETWAS HAT SICH IN KAMMER 0Y BEWEGT.“ (nächstes, echt gezogenes Monster, kurz zu sehen)
  14. „WAS HÄTTEST DU GETAN? SCHREIB A ODER B“
- **Bildsprache:** Totale mit kleiner Figur, Gesichts-Push-in, Details, Monster-POV, Monster in Teilen. Kein Mini-HUD. Untertitel max. 4 Wörter.
- **Ton:** bewusste Stille (0,5–1 s) nur vor Schrecks.
- **Folge 2:** `videos/15_kammerwelt_m07_e02/` (CRAWLER + SEHERKUGEL, Cliffhanger K-01 THE LAUGHING MAN). Die alte Fassung `14_kammern_m07_e02` bleibt als Archiv.

## `[FB]` 20 KAMMERN – neue Datenbank (ab 18.12.2026, ersetzt alle früheren Monster und Gegenstände)

Übersicht: `videos/_serie/db20/DATENBANK-20.md`, Bilder `DESIGNBOGEN-MONSTER.png` / `DESIGNBOGEN-ITEMS.png`.

**Labor-Ablauf `[FB]` (18.12., SCHNELLE MONSTERAUSWAHL):**
1. Bild 1: die ganze Kammerwand, alle 20 Kammern, Lichter gehen an.
2. Schneller Scroll der Kamera in Schlangenlinie über alle 20 Kammern.
3. Die Kamera wird langsamer, zögert und stoppt plötzlich auf der gezogenen Kammer. Die anderen werden dunkel.
4. Sofort der Ausbruch: Kopf dreht sich, Rotlicht, Alarm, Risse, Glas springt.
5. Nahaufnahme mit Name und Fähigkeit.

Keine Einzelvorstellung, kein Durchzählen. Die Auswahl dauert ca. 5 s.

| K | Monster | Fähigkeit (kurz) |
|---|---|---|
| K-01 | THE LAUGHING MAN | Verwandelt sich in eine vertraute Person (Wachmann, Freund). Nur die roten Schuhe bleiben gleich. |
| K-02 | THE TALL ONE | Dehnt den Raum: Wenn er nah ist, werden Gänge länger und Türen weiter weg. |
| K-03 | THE HOLLOW SISTER | Ihr Gebet löscht jedes Licht im Raum. |
| K-04 | THE BROKEN MASCOT | Läuft eine programmierte Route und öffnet jede Tür auf ihr. Lockt mit einem Kinderlied aus dem Lautsprecher. |
| K-05 | THE ABOMINATION | Rammt durch Wände und Türen in gerader Linie. |
| K-06 | THE NIGHTMARE | Schattensprung: Er taucht in jedem dunklen Bereich auf. |
| K-07 | THE WEEPING GIRL | Für Augen unsichtbar: Man sieht nur ihre Tränenspur. Wer sich nach ihrem Weinen umdreht, wird markiert. |
| K-08 | THE CRAWLER | Spürt jede Erschütterung im Boden und erreicht dich durch Schächte und Decken. |
| K-09 | THE PORCELAIN DOLL | Bewegt sich nur, wenn niemand sie ansieht. |
| K-10 | THE MIMIC | Ahmt jede Stimme nach, die es gehört hat, und ruft dich damit. |
| K-11 | THE HOLLOW DEER | Kommt näher, solange du still stehst. |
| K-12 | THE DROWNED | Reist durch jedes Wasser: Pfütze, Becken, Rohr. |
| K-13 | THE WIDOW | Spannt unsichtbare Fäden. Jede Berührung meldet ihr, wo du bist. |
| K-14 | THE SCARECROW | Tarnung: Er steht reglos zwischen echten Vogelscheuchen. Wer an ihm vorbeigeht, verliert ihn aus dem Blick. |
| K-15 | THE HORNED KING | Befiehlt anderen Kreaturen: In seiner Nähe werden sie schneller und wütender. Waffen prallen an der Rüstung ab. |
| K-16 | THE DOCTOR | Hört deinen Herzschlag durch Wände und folgt dem schnellsten Puls. |
| K-17 | THE MACHINE | Scannt Wärme und Bewegung und verriegelt Türen per Funk. |
| K-18 | THE GRINNER | Sein Blick lähmt: Wer ihm in die Augen sieht, erstarrt für drei Sekunden. |
| K-19 | THE RAVEN | Ihre Raben sind ihre Augen: Sie sieht jeden Ort, an dem ein Rabe sitzt. |
| K-20 | THE FORGOTTEN | Löscht Erinnerungen: Wer es sieht, vergisst den Weg, den er gekommen ist. |

Gegenstände (Reihenfolge fest): SANDUHR, TASCHENLAMPE, SCHUTZAMULETT, SPIEGEL, FUNKGERÄT, ENERGIEKRISTALL, ALTER SCHLÜSSEL, ENERGIEFLASCHE, KOMPASS, STOPPUHR, GEISTERLATERNE, POLAROIDKAMERA, SILBERNE GLOCKE, BLUTKRISTALL, SPIELUHR, SCANNER, SEHERKUGEL, SICHERHEITSSCHLOSS, SCHATTENFEDER, WIEDERHOLUNGSUHR.

- **Labor:** Kammerwand 4×5 unter dem Wald. Jede Kammer ist gleich gebaut und hat ihr eigenes Licht. Über der Wand steht „KAMMERWAND · 20 SUBJEKTE“, der Leitstand zeigt „ZUFALLSAUSWAHL“. Um 03:17 wählt das System.
- **Auswahl:** Ein Suchscheinwerfer springt von Kammer zu Kammer (draw20.path), bremst ab, macht einen Fehlstopp und landet. Marker und LED werden rot.
- **Gezogene Folgen:** Folge 1 = THE HOLLOW DEER (K-11) + FUNKGERÄT (keine Sonder-Kombination, nur Warnungen). Die Ziehung ist in `draws20.json` gespeichert.
- **Kontinuität Folge 1 → 2:** In Ende A meldet das Funkgerät „Kammer zwölf ist offen“ (THE DROWNED reist durch jedes Wasser), während der Held im Bach steht. Die Zuschauerfrage lautet „Hättest du dich versteckt?“ (A/B).
- **Held:** THE OUTCAST bleibt unverändert.

### `[FB]` Serie m07 – Start mit K-07 THE WEEPING GIRL (ab 18.12.2026)

- **Folge 1:** THE WEEPING GIRL (vom Nutzer vorgegeben) + TASCHENLAMPE (echt gezogen). Gespeichert in `draws20.json["series"]["m07"]`. Ordner `videos/13_kammern_m07_e01/`.
- **Regel der Folge:** Sie ist für Augen unsichtbar, man sieht nur ihre Tränen (fallende Tropfen, Pfützen). Wer sich nach ihrem Weinen umdreht, wird markiert. Die Taschenlampe zeigt die frischen Tropfen, der Akku sinkt sichtbar (3 → 2 → 1 Balken).
- **Ablauf:** Kammerwand → Stopp auf K-07 → Ausbruch, Nahaufnahme (Augen hinter dem Haar) → Info-Karte → TASCHENLAMPE-Karte → Flucht in den dunklen Wald (POV, Lichtkegel) → Weinen hinter dem Helden → Schnitzerei „NICHT UMDREHEN. SING IHR ETWAS VOR.“ → Entscheidung bei 1 Balken: A umdrehen und leuchten / B weitergehen und singen.
- **Enden:** singen = SUCCESS (sie bleibt zurück; über ihm in den Ästen hängt THE CRAWLER: „KAMMER 8 IST OFFEN“). Umdrehen = FAILED (der Lichtkegel findet nur ihr Gesicht, Blitz, schwarz).
- **Hinweis zur Vergangenheit:** Der Held kennt das Wiegenlied, das er summt, ohne zu wissen woher.
- **Kontinuität Folge 1 → 2:** THE CRAWLER (K-08) ist offen und spürt jede Erschütterung im Boden. Zuschauerfrage: „Hättest du dich umgedreht?“
- **Folge 2 „ER SPÜRT JEDEN SCHRITT“:** THE CRAWLER (K-08, aus dem Cliffhanger von Folge 1, nicht gezogen) + SEHERKUGEL (echt gezogen, `reel_seed` 953949273). Ordner `videos/14_kammern_m07_e02/`.
  - **Regel:** Er hat keine Augen und spürt jeden Schritt im Boden (Ringe im Boden bei jedem Schritt). Die Seherkugel zeigt zweimal, was gleich passiert (2 violette Ladungen im HUD).
  - **Ablauf:** Kammerwand (K-07 zerbrochen, „LEER“) → Stopp auf K-08 → Ausbruch, Nahaufnahme (Mandibeln), er taucht in den Boden → Laborkiste im Wald → SEHERKUGEL-Karte → Vision 1: der Held rennt, der Boden bricht auf → Querschnitt: der Crawler kriecht unter ihm → Schuhe + Zettel „ER IST BLIND. GEH LEISE.“ → Entscheidung: A rennen / B Schuhe aus und leise gehen.
  - **Enden:** leise = SUCCESS (er geht barfuß, der Crawler bricht neben ihm auf, Fühler tasten am Gesicht vorbei, er verschwindet; die Kugel leuchtet ein letztes Mal: THE LAUGHING MAN, „KAMMER 1 IST OFFEN“). Rennen = FAILED (jeder Schritt dröhnt, genau wie in der Kugel; der Crawler bricht unter ihm hervor, schwarz).
  - **Hinweis zur Vergangenheit:** keiner neu (siehe PRODUKTION.md, ehrliche Abweichung).
  - **Kontinuität Folge 2 → 3:** K-01 THE LAUGHING MAN ist offen (echt gezogen am 18.12., `reel_seed` 1496367963; Gegenstand Folge 3: SCANNER, ebenfalls gezogen). Er sieht aus wie jemand, den du kennst; nur die roten Schuhe bleiben. Zuschauerfrage: „Wärst du gerannt?“
- `[FB]` **Reihenfolge:** Die Monster der Serie kommen durcheinander, nie die nächste Kammernummer (Nachbarkammern der Vorfolge sind ausgeschlossen). Jede Folge trägt am Anfang groß „FOLGE N“, danach klein oben rechts.

## `[FB]` THE LAST NIGHT – Survival-Universum (ab Folge 1 v2, Video 05; ersetzt Nummerierung und Gegenstände des Abschnitts darunter)

### `[FB]` Folge 3 „DIE SPUR“: Großkuppel-Halle + Begegnung im großen Raum (18.12.2026, hat Vorrang vor Labor v4)
- **Halle:**
  - Zwei Reihen GROSSER Glaskuppeln (Sockel mit Nummer und Farblicht), Nebel am Boden, Laufstege, Kabel.
  - Die Kamera fährt seitlich; im Bild sind immer 2–3 Kuppeln, jede Kreatur ist groß und bewegt sich.
  - Auswahl: Ein Suchscheinwerfer springt von Kuppel zu Kuppel, die Kamera reißt hinterher, Beinahe-Stopp, Stopp.
- **Grund der Wahl:** Ein Fetzen der roten Jacke „005“ (Folge 2) hängt in Kuppel 008. Die Asthunde kennen den Geruch des Outcast.
- **THE BRANCH HOUNDS (008), erste Zeichnung:**
  - drei Hunde aus verflochtenen schwarzen Ästen, drei Beine, keine Augen, Moos an der Schnauze
  - der Anführer trägt ein rostiges Halsband mit Marke
  - Größe: bis zur Brust des Outcast
  - Bewegung: Dreibein-Galopp, ruckartiges Schnüffeln
- **Besonderheit im Bild:** Mit der UV-Lampe sichtbare Pfotenabdrücke zeigen, wo die Hunde gleich sein werden. Das ist die Kernregel der Folge.
- **UV-LAMPE (ITM-018):** zeigt Unsichtbares, leuchtet aber kaum. Die Grenze wird gesagt.
- **Entscheidung:**
  - A: Waschanlage (nah, aber Spuren davor + Jaulen = Lockruf) → FAILED
  - B: See (weit, keine Spuren, Wasser löscht die Spur) → SUCCESS
  - Cliffhanger: UV-Pfeil mit „005“ am Bootshaus. Nächste Frage (`NEXT_QUESTION[3]`): Bootshaus oder Ufer.
- **Vergangenheit (Hinweis 3):** CCTV-Standbild der Tankstelle, 10 Jahre alt, Kind mit roter Kapuze und Kerbe.
- **Stand 18.12.2026:** produziert in `videos/10_lastnight_e03/` (Bausteine `_serie/greatdome.py`, Hunde/UV-Lampe in `cast.py`), beide Enden gerendert (B 128 s, A 119,6 s), Memory gespeichert. Startzustand Folge 4 = Antwort auf „Bootshaus oder Ufer?“.

#### Folge 4 „DAS SIGNAL“ (THE STATIC + TASCHENLAMPE, Start Bootshaus)
- **Gezogen:** 012 THE STATIC + ITM-001 TASCHENLAMPE (`draw.py --episode 4`). Startort Bootshaus = Antwort A aus Folge 3 (keine Kommentare → Zufall, `vote_e03.json`).
- **Grund der Wahl:** Sein Bildschirm zeigt den Outcast live im Bootshaus (REC 03:17). Er sieht dich schon.
- **THE STATIC (012), erste Zeichnung** (`cast.static_m`):
  - Kopf ist ein Röhrenfernseher; der Bildschirm schaltet um: Auge, Kinderzimmer OKT 1987, Live-Bild, Signal-Radar
  - Körper aus grauen Rausch-Streifen, Kabel-Arme mit Steckern, blaue Funken
  - ca. 2× so groß wie der Outcast
  - Bewegung: springt in Bildfehlern (`glitch_to`), Streifen zucken ständig
- **Taschenlampe:** blendet, aber 3 Akku-Balken (HUD „AKKU“ zählt sichtbar runter) und sie ist ein Gerät: Er spürt sie.
- **Drei Regeln vor der Entscheidung (gesagt und gezeigt):** Er folgt eingeschalteten Geräten. Geräte in seiner Nähe gehen von allein an (Fernseher, Funkgerät). Der geerdete Stahlmast am Turm hält ihn fest (Schaltplan).
- **Lockruf:** Das Funkgerät spricht mit deiner Stimme: „Bleib hier. Licht aus.“ Die Anzeige zeigt kurz sein Auge.
- **Entscheidung:** A: im Boot verstecken → FAILED (die Lampe geht von allein an, er steht über dir). B: mit Licht zum Turm → SUCCESS (er greift die Lampe am Mast und bleibt hängen).
- **Geheimnis 03:17:** Stromzähler im Bootshaus zeigt 0317.
- **Vergangenheit (Hinweis 4, angepasst):** Sein Bildschirm zeigt ein Signal „005“ genau dort, wo der Outcast steht; unter seiner Jacke blinkt etwas rot. (Kanon nennt das Ortungsgerät, das war nicht gezogen.)
- **Nächste Frage (`NEXT_QUESTION[4]`):** A „IN ZONE 03:17“ (Start zone) oder B „ZURÜCK ZUR TANKSTELLE“ (Start gas).
- **Stand 18.12.2026:** produziert in `videos/11_lastnight_e04/`, beide Enden gerendert (B 95,0 s, A 87,6 s), Memory gespeichert.

### `[FB]` Labor v4: farbige Kammern + Monitor-Scanner + Item-Tresor (ab Folge 2 v4, 18.12.2026, hat Vorrang vor dem Kuppel-Labor darunter)

Baustein `videos/_serie/scanlab.py`, Vorlage `videos/09_lastnight_e02_v4/build.py`.

**Farben:**
- Jede Kammer hat ihr eigenes Licht (`SL.chamber_col`, fest für jedes Monster): Violett, Giftgrün, Blutrot, Türkis, Orange, Eisblau, Gelb.
- THE UNDERNEATH = Violett.
- Kalte Grautöne nur für Wände und Metall.
- Rot bleibt Alarm und Gefahr, Orange ist Warnung.

**Eigene Bewegung pro Kammer** (`SL.life_kind`): langsamer Kopf, Ruck, unabhängige Augen, Umsetzen, Stillstand. Alle atmen.

**Umgebung** (Pflicht in jeder Labor-Szene):
- Rohre, Kabel, Kameras, Monitore, Warnleuchten, Warnstreifen
- Nebel, Staub
- Bodenspiegelung jeder Kammer
- Parallax in 4 Ebenen

**Ablauf v4:**

| Zeit | Teil |
|---|---|
| 0–1,9 s | Harter Start nah an den Kammern, Rückfahrt, „DU BIST IN EINEM LABOR GEFANGEN.“ |
| 1,9–5,3 s | Kammern flackern, WARNUNG (orange), Rotlicht, „LETZTE SICHERHEITSKAMMER“ → Stempel „GEÖFFNET“ |
| 5,3–12,2 s | Großer Monitor mit allen 28 Feeds (26 Monster in Kammerfarbe, 005 gesperrt, Systemfeld mit Fortschrittsbalken). Fadenkreuz springt schnell → langsam, das Licht wechselt in die Farbe des Feeds, 2× SCAN-FEHLER (Glitch, Rauschen, „SYSTEM INSTABIL“), Beinahe-Treffer, Bestätigung „OFFEN“ + „KAMMER 011 · VERRIEGELUNG OFFEN“ + Piepton, Kamera fährt in den Feed |
| 12,2–16,2 s | Die echte Kammer 011 (violett), Akte, Besonderheit, „Du hast wirklich Pech.“ |
| 16,2–24,1 s | Ausbruch (Nachbarkammern farbig), Held: „Du hast keine Chance …“ |
| 24,1–27,2 s | Inventar-Tresor: 28 Fächer, jedes mit der Silhouette des Gegenstands im Licht seiner Kategorie, Scan, Fach öffnet |
| 27,2–30,7 s | Enthüllung in fester Reihenfolge: **Silhouette → Licht → Name → Fähigkeit → kurze Erklärung** |

**Regeln:**
- Der Scanner-Pfad ist `DL.path(entry)`: jede Kammer kann gewinnen, und das Ergebnis ist immer die gespeicherte Ziehung.
- Ehrlich:
  - Monster ohne Zeichnung bleiben eingefärbte Silhouetten.
  - Nur der gezogene Gegenstand bekommt die große Illustration; die anderen 27 sind Icon-Silhouetten.
- **Cliffhanger:** „Aber das System hat gerade eine zweite offene Kammer gemeldet.“ → Monitor mit orangem Feed „KAMMER ???“, LED springt auf Rot, SYSTEM-MELDUNG, „ANOTHER SUBJECT IS AWAKE.“

### `[FB]` Glaskuppel-Labor statt Zellenwand (ab Folge 2 v3, 17.12.2026, hat Vorrang vor Roulette-Karten)

Baustein `videos/_serie/domelab.py`, Vorlage `videos/08_lastnight_e02_v3/build.py`.

**Neue Reihenfolge des Anfangs:** Hook → Kuppel-Labor (Totale, Fahrten) → Zufallsauswahl per Lichtsignal → Nahaufnahme + Akte → **Ausbruch** → Held: „Du hast keine Chance. Aber du kannst versuchen, zu überleben.“ → Item-Wand → Notausgang → Wald. Der Ausbruch kommt also **vor** dem Item.

| Zeit (Folge 2 v3) | Teil |
|---|---|
| 0,0–2,5 s | Hook: Nahaufnahme Kuppel 001 (SMILER), Rückzug in die Totale |
| 2,5–5,2 s | Totale aller 28 Plätze (26 Monster, 005 gesperrt, Terminal), Fahrt entlang Galerie 3, Kran zu Galerie 4 |
| 5,2–10,0 s | Lichtsignal springt von Kuppel zu Kuppel, Piepton pro Sprung, Lampenleiste mit allen IDs unten („WER BRICHT AUS?“), wird langsamer, Kamera folgt, Stopp |
| 10,0–14,2 s | Nahaufnahme der gezogenen Kuppel, Akte SUBJECT SELECTED, Besonderheit, „Er hat dich gesehen.“ |
| 14,2–17,9 s | Ausbruch: Lampen sterben, rote Warnleuchten, „EINDÄMMUNG 011: FEHLER / SICHERHEITSSYSTEM AUSGEFALLEN“, drei Schläge mit Rissen, Stille, Zerspringen, Untersicht auf die Arme |
| 17,9–22,4 s | Held allein im Gang, Drohsatz groß, er rennt los |

**Regeln:**
- Jede Kuppel kann gewinnen. Der Pfad (`DL.path`) beleuchtet in der ersten Runde jede Kuppel einmal, dann zufällige Sprünge und 4 Beinahe-Treffer bei den Nachbarn. Er endet immer auf der Ziehung aus `draw.py`.
- In jeder Kuppel ist ein Monster sichtbar. Gezeichnet (cast.py) sind 10 (SMILER, ANTLER, FACELESS, CRAWLER, STRAWMAN, WHISPER, PALE GIRL, UNDERNEATH, BRANCH HOUNDS, THE STATIC). Die übrigen erscheinen als Silhouette mit Randlicht und leuchtenden Augen. Einige bewegen sich, einige schauen in die Kamera.
- Kamera: Welt-Gruppe `{p}w`, `svgOrigin` **nur einmal** mit `at()` setzen. Wird es in jedem Tween neu gesetzt, verschiebt GSAP x/y und die Halle verschwindet.
- Ton: Labor-Brummen, Piepton pro Sprung, Alarm, Risse, Glas, Monster-Stinger, kurze Stille vor Stopp und vor dem Zerspringen.

### `[FB]` Zufallssystem und neuer Videoanfang (ab 17.12.2026, hat Vorrang)

**Ablauf jeder Folge** (keine weiteren Auswahlen):

| Nr. | Teil | Dauer |
|---|---|---|
| 1 | Hook mit Monster-Nahaufnahme | ca. 4 s |
| 2 | Monster-Roulette über **alle** Monster der Datenbank | |
| 3 | Zufälliges Monster | |
| 4 | SUBJECT SELECTED: Akte + Besonderheit sichtbar | |
| 5 | Item-Roulette über **alle** Items | |
| 6 | Zufälliges Item | |
| 7 | ITEM SELECTED + SPECIAL ABILITY | |
| 8 | Ausbruch im Labor (nur Übergang) | ca. 8 s |
| 9 | Überleben im Wald | |

Folge 1 dauert so bis zum Wald 31,4 s.

**Ziehung:** `videos/_serie/lastnight/draw.py`.
- Ein Monster und ein Item je Folge, unabhängig voneinander, mit echtem Zufall aus der ganzen Datenbank.
- Das Ergebnis wird in `save/draws.json` gespeichert und nie neu gezogen.
- Schon gezogene Monster und Items sind gesperrt, bis alle einmal dran waren.
- Folge 1 = THE FACELESS + TRACKER (Ortungsgerät), gespeichert als „festgelegt“, weil vor dem System produziert.

**Jede Kombination funktioniert** (`db/plot.json`):
- Jedes Monster hat einen Lockruf (die Entscheidungsfalle), einen Ort mit Schwächen-Hinweis und einen Gegen-Einsatz über die Umgebung.
- Das Item hilft unterwegs mit seiner Rolle (Info, Spuren, Weg, Ablenkung, Zeit), muss die Schwäche aber nicht verraten.
- Die Geschichte passt sich der Kombination an, nicht die Ziehung der Geschichte.

**Englische Kartentexte:** `name_en` und `ability_tag` in `db/items.json`. Beispiel: CRACKED MIRROR / REVEALS HIDDEN PRESENCES.

**Darstellung:** Monster ohne eigene Zeichnung erscheinen im Roulette als Silhouette aus `_serie/glyphs.py`. Für eine echte Folge mit so einem Monster muss erst eine Figur gezeichnet werden.

**Kanon im Code:** `videos/_serie/lastnight/universe.py` (Held, Monster, Items, Orte, Wege, Gegen-Einsätze, Staffel), `story.py` (Zustand, Beats, Enden, Entscheidungen). Was dort steht, gilt.

**Monster (feste Nummern):**

| ID | Name | Fähigkeit | Schwäche (wird in der Geschichte entdeckt) |
|---|---|---|---|
| 001 | THE SMILER | erscheint auf Kameras, wo er nicht ist | kann sich nicht bewegen, solange ihn ein Mensch mit eigenen Augen ansieht |
| 002 | THE ANTLER | hört jede Bewegung, auch aus der Ferne | blind: Stille macht unsichtbar, fremde Geräusche lenken ihn ab |
| 003 | THE FACELESS | ahmt vertraute Stimmen nach | muss jeder Stimme folgen, auch einer Aufnahme |
| 004 | THE CRAWLER | kriecht durch jede Engstelle | meidet offenes Wasser |

**Items:**
- TASCHENLAMPE: Licht zeigt Spuren, blendet
- DEFEKTER SPIEGEL: zeigt, was hinter dir steht; jeder Blick kostet einen Riss
- SCHLÜSSELMODUL: öffnet jede Labor-Tür, jedes Tor und jeden Notfallschrank
- ORTUNGSGERÄT: roter Punkt zeigt, wo das Monster wirklich ist; piept bei Nähe

Der Gegen-Einsatz für alle 16 Paare steht in `universe.COUNTER`.

**Welt:**
- Labor B-7, dann Notausgang (Bunker im Hang), dann Wald.
- Feste Karte mit 13 Orten (Bild: `videos/05_lastnight_e01_v2/weltkarte.png`).
- Uhr bleibt 03:17, Mond oben rechts.
- Wald: drei Tannen-Ebenen, Nebelbänder in Bewegung, Wald-Atmo.

**Zustand:**
- `episode.json` = {Folge, Monster, Item, Entscheidungen}.
- Monster und Item werden einmal gesetzt und nie neu gefragt.
- Die Kommentar-Mehrheit wird als Entscheidung der nächsten Folge eingetragen.

**Monster-Datenbank (ab der Erweiterung, 26 Monster, 28 Gegenstände):**
- Quelle sind `videos/_serie/lastnight/db/*.json` + `database.py`. Lesbare Übersicht: `lastnight/MONSTER-DATENBANK.md`, Bild-Index: `lastnight/MONSTER-INDEX.png`.
- **Kategorien:**
  - FOREST: ANTLER, STRAWMAN, ELDER, BRANCH HOUNDS
  - SHADOW: SMILER, SHADOW, WICK, UNDERNEATH
  - EXPERIMENTAL: STATIC, SWARM, TWINS
  - MIMIC: FACELESS, DEER, GUEST, ECHO
  - UNDERGROUND: CRAWLER, BURROW, MINER
  - WATER: DROWNED, FERRYMAN, WISP
  - ANCIENT: WHISPER, BELLMAN
  - UNKNOWN: PALE GIRL, MINUTE, OTHER
- IDs 006–027. **005 ist reserviert** (SUBJECT 005 = THE OUTCAST, Folge 5).
- Die Nutzer-Designs STRAWMAN, WHISPER und PALE GIRL sind jetzt 006, 023 und 025 (Zeichnungen unverändert). HOLLOW = FACELESS, WRAITH = ANTLER, GRIN = SMILER.
- **Gegenstands-Kategorien:**
  - Observation: Nachtsichtkamera, Wärmescanner, Sofortbildkamera, Fernglas, Ortungsgerät
  - Navigation: Kaputter Kompass, Kreide, Kletterseil, Schlüsselmodul
  - Communication: Funkgerät, Diktiergerät, Trillerpfeife
  - Medical: Verbandskasten, Riechsalz, Wachmacher-Tabletten
  - Investigation: UV-Lampe, Stoppuhr der Zone, Kanarienvogel, Alte Münze, Defekter Spiegel
  - Experimental: Blutlaterne, Sanduhr, Vergessene Maske, Stimmgabel 0317
  - Survival: Taschenlampe, Leuchtstäbe, Signalfackel, Kampferöl
- **Staffel-Fäden in den Geschichten:**
  - 14.10.1987, 03:17: das Verschwinden von PALE GIRL = Beginn des Projekts
  - die Eiche ELDER war vor dem Labor da
  - THE MINUTE ist der Ursprung der Zone
  - THE OTHER trägt die 0317, du die 005

**`[FB]` Monster Memory – das Gedächtnis der Monster (Leitsatz: „JEDES MONSTER HAT EIN GEHEIMNIS. ABER NICHT JEDER ÜBERLEBT, UM ES ZU ENTDECKEN.“):**
- Quellen: `lastnight/memory.py`, `db/memory.json`, Serien-Speicher `save/memory.json`. Übersicht in `lastnight/MONSTER-MEMORY.md`.
- Jede Akte hat 12 Felder: NAME, KLASSIFIZIERUNG, ERSCHEINUNG, BESONDERHEIT, VERHALTEN, FÄHIGKEITEN, SCHWÄCHE, SPUREN, ERSTE SICHTUNG, GEHEIMNIS, 03:17-AM-VERBINDUNG, ÜBERLEBENSSTRATEGIE.
- Jedes der 26 Monster hat eine **einzigartige Besonderheit**, die kein Tempo, keine Stärke und keine Unsichtbarkeit ist und sich von der Fähigkeit unterscheidet. Beispiele:
  - FACELESS: BORROWED FACE – das Gesicht der nachgeahmten Person drückt sich von innen gegen den leeren Kopf.
  - SMILER: ein Zahn mehr pro Aufnahme.
  - DEER: Glocke, die nur klingt, wenn du stehst.
  - ECHO: sagt nie „Hilfe“.
  - OTHER: trägt die Schramme, die du erst nächste Folge bekommst.
- Alle 28 Gegenstände enthüllen etwas (39 Enthüllungen). Beispiele: die NACHTSICHTKAMERA zeigt den zusätzlichen Zahn, das DIKTIERGERÄT eine zweite Stimme, der WÄRMESCANNER die kalte Spur, der SPIEGEL das Geheimnis, die STOPPUHR die 03:17-Verbindung.
- Stand nach Folge 1 (kanonischer Weg B):
  - FACELESS hat 11 von 12 Feldern freigeschaltet; das GEHEIMNIS ist offen.
  - SMILER, ANTLER und CRAWLER: nur Name, Klasse und Aussehen.
  - Status FACELESS: ESCAPED. Er ist im See versunken, aber nicht geborgen; er kann zurückkehren und erscheint dann auf der Akte als RETURNED.

**Folge 1 (FACELESS + ORTUNGSGERÄT):**
- Entscheidung „Stimme oder Gerät?“
  - B: Rangerhaus → Logbuch (Schwäche) → Karte (ZONE 03:17, „KUPPEL ÖFFNEN 03:17 – BEFEHL DR. W.“) → Tonband-Falle am morschen Steg → SUCCESS → neuer Punkt beim Turm.
  - A: der Stimme gefolgt → kein Gesicht → FAILED.
- Folge 2 startet am Turm (A) oder am unterirdischen Zugang (B).
- Das ältere Rätsel „leere Kuppel 003“ und die Sanduhr ruhen. Die Kuppel-Reihe 005+ ist für Staffel 2 reserviert (der Sleepwalker = SUBJECT 005).

**Folge 2 „THE MISSING ROOM“ (UNDERNEATH 011 + SANDUHR, produziert 17.12.2026, `videos/06_lastnight_e02/`):**
- Ziehung echt zufällig (`draws.json`). Die Abstimmung aus Folge 1 war mangels Kommentaren per Zufall entschieden: **A = Beobachtungsturm** (`story.VOTES[1]`).
- Start am Turm (`story.start_loc`, harter Schnitt vom Labor). Im Keller fehlt auf dem Bauplan Sektor 03; dort ist eine Tür, die auf keinem Plan steht (`SECRET_ROOM[2]`). Im fehlenden Raum hängt eine **zweite dunkelrote Kapuzenjacke mit Etikett „005“** (Vergangenheits-Hinweis 2), die Uhr zeigt 03:17. An der Wand steht mit Kreide: „Er greift nie ins Licht.“
- Entscheidung „Bückst du dich, oder bleibst du im Licht?“
  - B: Hausschuh erkannt → Birne platzt → Sanduhr-Stopp (3 → 2 STOPPS) → Tankstelle, die Arme enden am Lichtrand → SUCCESS → Tankstellenuhr 03:16 → 03:17.
  - A: gebückt → Finger am Knöchel → FAILED.
- THE UNDERNEATH ist jetzt in `cast.py` gezeichnet (`underneath`, `slipper_svg`): Schlitz mit weißen Augen, lange graue Gliederarme, weiße Krallen, nasser hellblauer Kinderhausschuh. Im Roulette bleibt er Silhouette.
- Memory (Weg B gespeichert): UNDERNEATH hat Besonderheit, Schwäche und Überlebensstrategie frei; GEHEIMNIS, SPUREN und 03:17-VERBINDUNG sind offen.
- Kommentarfrage für Folge 3: „GEHST DU IN DIE TANKSTELLE ODER ZURÜCK AUF DIE STRASSE?“ (`NEXT_QUESTION[2]`: A → Tankstelle, B → Waldstraße).
- Die Sanduhr hat noch 2 STOPPS, falls sie zurückkehrt.

## `[FB]` THE LAST NIGHT – 03:17 AM (Serie ab Video 04, verbindlich)

**Grundidee:** Unter der Erde liegt ein geheimes Labor (Sektor 03). In nummerierten Glaskuppeln sitzen Monster. Um 03:17 bricht eins aus. Du bist THE SLEEPWALKER. Die Uhr bleibt auf 03:17 stehen.

**Labor-Optik:**
- Wand #171b26, Boden #0f1118, rote Rundumleuchten
- grüne Monitore mit „03:17“, Deckenkameras mit roter LED
- gelb-schwarze Warnstreifen, Schild „SEKTOR 03“
- Sicherheitstüren mit Tastenfeld
- Gang in Zentralperspektive (`corridor()` in build.py 04)

**Kuppeln und Akten** (`C.FILES`, `C.LAB_ORDER`):

| ID | Monster | Zeichnung | Fähigkeit | Status nach Folge 1 |
|---|---|---|---|---|
| 001 | THE SMILER | `grin` | kann seine Gestalt verändern | gesichert, Gefahr 3/5 |
| 002 | THE ANTLER | `wraith` | verschmilzt mit Schatten | gesichert, 4/5 |
| 003 | ??? (leer, Handabdrücke) | – | – | Staffel-Geheimnis |
| 004 | THE FACELESS | `hollow` | kann lautlos erscheinen | ENTKOMMEN, UNBEKANNT, Schwäche „SPIEGEL?“, Sektor 03 |
| 005 | THE CRAWLER | `crawler` (neu) | kriecht ungesehen durch die Dunkelheit | gesichert, 4/5 |

Serien-Namen laufen über `C.ALIAS` auf die bestehenden Zeichnungen. WHISPER, STRAWMAN und PALE GIRL bleiben als Reserve für spätere Kuppeln (006+).

**Gegenstände:** BLOOD LANTERN, BROKEN MIRROR, THE TIMEKEEPER (jetzt eine geheimnisvolle **Sanduhr** mit rotem Sand: hält die Zeit an, solange der Sand fällt), FORGOTTEN MASK.

**Zustand über Folgen:**
- Der Spiegel bekommt pro Blick einen Riss (HUD „RISSE“).
- Nach Folge 1 hat der Spiegel 3 Risse, und der Sleepwalker sitzt in Kuppel 004.

**Abstimmung:** Das in den Kommentaren meistgenannte Monster bricht in der nächsten Folge aus. Folge 2 bietet SMILER, ANTLER und CRAWLER zur Wahl.

**Staffel 1:**
1. THE ESCAPE
2. THE MISSING ROOM
3. 03:17 AM
4. THE SECOND MONSTER
5. THE WRONG FILE
6. THE CITY
7. THE SURVIVOR
8. THE TRUTH

Details stehen in `videos/04_lastnight_e01/PRODUKTION.md`. Auflösung der Staffel: Der Sleepwalker war Insasse 003.

**Versteckte Hinweise:** pro Folge mindestens einer. Immer dabei:
- 03:17 sichtbar
- Kuppel 003
- ein Detail, das nur aufmerksamen Zuschauern auffällt

**Zeitplan Folge 1:**
- 0–7,95 Ausbruch-Intro
- 7,85–10,6 Aufgeben
- 10,45–14,1 Monster-Runde
- 13,95–16,05 Bestätigung
- 15,9–21 Gegenstand-Karussell
- 20,9–23,35 Kombination
- 23,3–57,45 Story mit Akte
- 57,3–63,2 Abstimmung

**`[FB]` KONZEPT 2.0 (17.12.2026, nach dem Master-Feedback zu Folge 2):**
- **Signatur-Anfang** (`_serie/opening.py`): Alarmgang → Silhouette am Gangende (Kopfruck, Augenpunkte, huscht weg) → Zellentür, Hand schlägt ans Glas → „DU HAST KEINE CHANCE.“ → Glas zerspringt. Das Monster bleibt unbekannt bis zum Scan.
- **Das Labor würfelt** (`_serie/containment.py`): Der EINDÄMMUNGS-SCAN sucht nach dem Ausbruch die leere Zelle (Zellenwand mit allen Subjekten, Zelle 005 GESPERRT, Ziehung und Seed sichtbar). Die NOTFALL-SPINDE entriegeln einen Gegenstand (alle 28 sichtbar). So ist der Zufall Teil der Welt.
- **Zelle 005 ist auf jeder Zellenwand gesperrt.** Sie gehört zum Geheimnis des Outcast (Etikett 005). Nie auflösen vor Staffel 2.
- Outcast 2.0 ist vorgeschlagen (Charakter-Bibel in `videos/07_lastnight_e02_v2/KONZEPT-2.0.md`). Die Zeichnung bleibt, bis der Nutzer entscheidet.
- Skript v3 für Folge 2: Die Entscheidung hat Kosten (Birne geht aus, Kind bittet um Hilfe), die Sanduhr ist eine Ressource, der Hausschuh ist gesät. Noch nicht aufgenommen.

## `[FB]` MONSTER WORLD – Staffel 1 (ab 24.12.2026, aktuelle Serie)
- **Quelle der Wahrheit:** `horror_creator/world/k3d/` (`STAFFEL1.md`, `state.json`, `episodes/`). Vor jeder Folge lesen und `hc/world.py` laufen lassen.
- **Folge 1 THE ESCAPE (fertig):** THE WIDOW (K-13) + SANDUHR, beide echt gezogen, Ort Dorf Fadenau. Die Widow ist weiter frei. Die Sanduhr ist verbraucht. Die Uhren standen auf 03:17:00; die Turmuhr lief in der angehaltenen Zeit genau 3 Sekunden weiter.
- **Wendung:** Ihre Fäden hielten das Tor zu, der Glockenschlag des Helden hat sie zerrissen. Dahinter liegt KAMMER 00, von innen klopft es dreimal.
- **Folge 2 THE MISSING ROOM** beginnt genau dort.
