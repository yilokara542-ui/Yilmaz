---
name: horror-roulette-video
description: Regeln für die faceless TikTok-Horrorvideos des Accounts (animierte Du-Perspektive-Gruselgeschichten mit Roulette-Einstieg, Urban Legends, SCP, Kreaturen). Laden, sobald ein Skript, Storyboard, Hook, Voiceover, Szenenplan oder Render (HyperFrames, Blender, FFmpeg) für ein Video dieses Accounts entsteht oder überarbeitet wird. Laden, wenn der Nutzer Feedback zu einem Video gibt, und das Feedback dann in diese Datei einarbeiten.
---

# Horror-Roulette-Videos: Regelwerk

Diese Datei ist das Gedächtnis des Accounts. Jedes Video wird gegen diese Regeln gebaut und geprüft.
Grundlage: Analyse von 3 Referenzvideos der Nische (Stand 17.12.2026), danach Feedback des Nutzers.

## 0. Pflege dieser Datei (immer zuerst lesen)

- Gibt der Nutzer Feedback („zu langsam“, „Hook schwach“, „mehr davon“), arbeite es **sofort** hier ein, bevor das nächste Video entsteht:
  1. Die betroffene Regel in Abschnitt 1–9 ändern oder ergänzen, nicht nur anhängen. Widerspricht Feedback einer Analyse-Regel, gewinnt das Feedback.
  2. Einen Eintrag im **Feedback-Log** (Abschnitt 10) mit Datum, Zitat/Kern des Feedbacks und geänderter Regel anlegen.
  3. Regeln aus Feedback mit `[FB]` markieren, damit klar ist, dass sie vom Nutzer kommen und Vorrang haben.
- Danach committen und pushen, damit die Regeln die Sitzung überleben.
- Regeln konkret halten (Zahlen, Sekunden, Wortanzahl), keine vagen Wünsche.

## 1. Format und Länge

| Punkt | Regel |
|---|---|
| Seitenverhältnis | 9:16, 1080×1920 rendern, 30 fps, `[FB]` **keine schwarzen Balken**. Sichere Zonen: Wichtiges zwischen y 150 und 1600, rechts ab x 950 ab y 900 frei (TikTok-Buttons), unten ab y 1600 frei |
| Gesamtlänge | `[FB 19.12.]` **KAMMERWELT ab Folge 3: 90–120 s**, etwas länger nur, wenn die Geschichte es braucht; nie künstlich strecken (keine langen Standbilder, kein Durchzählen, keine langsamen Übergänge, wenige Texteinblendungen). ~~`[FB]` **55–70 s** (neue Vorgabe 17.12., ersetzt 70–90 s).~~ Geschichte ca. 105–110 Wörter (Viktor ≈ 45 s), dazu 14 s Auswahl und 5–6 s CTA. ~~70–90 s~~ Referenzen liefen 2:37–3:08; nie unter 1 min (Creator Rewards). Bei 70–90 s: ca. 160–180 Wörter Sprechertext, 4 s Intro, 1–2 s Halten am Schluss. |
| Aufteilung | `[FB]` **2 s Hook → 2 Auswahlrunden (Monster, dann Waffe) bis ca. 14 s → Geschichte → Cliffhanger → CTA** (Ablauf: `serie-bibel.md`) |
| Sprache | `[FB]` **Komplett Deutsch**: Stimme, Untertitel und jeder Text im Bild (HUD, Schilder, Handy, Warnung, Zellen-Schilder). Nur Eigennamen bleiben: `[FB]` die festen Serien-Namen **THE HOLLOW / THE WRAITH / THE PUPPET / THE WATCHER** und **THE BLOOD LANTERN / THE BROKEN MIRROR / THE TIMEKEEPER / THE FORGOTTEN MASK** (vom Nutzer so benannt), Beschreibungen darunter deutsch. |
| Ton | `[FB]` KAMMERWELT: bewusste Stille 0,5–1,0 s nur direkt vor einem Schreck (siehe Abschnitt 2, KAMMERWELT), sonst durchgehend Ton, keine Stille über 0,8 s bis zum Ende (Referenzen: keine einzige Stille vor der Endkarte). Lautheit ca. −11 bis −13 dB Mittelwert. |
| Faceless | Kein echtes Gesicht. Eine gezeichnete Spielfigur steht für „du“. |

## 2. Einstieg `[FB]` NEU ab Video 03: WÄHLE DEIN MONSTER – WÄHLE SEINE WAFFE – ÜBERLEBE DIE NACHT

### `[FB]` MONSTER WORLD (24.12.2026, höchster Vorrang; bei Widerspruch gilt dieser Block vor allen darunter)
Aufträge: „MONSTER ROULETTE – VIRAL HORROR INTRO“, „CHARACTER REDESIGN – SIMPLE HORROR PROTAGONIST“, „MONSTER WORLD – HORROR STORY“.
- `[FB]` **Bildstil ab dem Ende des Roulettes = „3D-HORROR“: `stil-3d-horror.md` zuerst lesen** (25.12.2026, Vorrang vor `stil-handcrafted.md`). Das Roulette selbst bleibt unverändert. Neue Stile immer erst als ca. 10-s-Testsequenz zeigen und Freigabe abwarten.
- `[FB]` **Einstieg = 3D-Monster-Roulette** in jeder Folge (`scripts/roulette.py`, echte Ziehung aus `draws20.json`). Es löst 2D-Einstieg und Kammerwand ab. 0–2 s große Auswahl, 2–5 s Fahrt, 5–8 s Stopp mit ganzem Monster und Name, 8–10 s beginnt die Geschichte. Das gewählte Monster wird von Anfang an ganz gezeigt.
- `[FB]` **Danach Gegenstands-Roulette in der Spielwelt** (Folge 1: Notfallkiste am Wegrand), nie als Menü. Der Gegenstand wird benutzt und hat einen Preis.
- `[FB]` **Hauptfigur = `hc/hero_plain.py`** nach Referenzbild (`assets/referenz/hauptfigur.png`): runder weißer Kopf, Ovalaugen, kleine blaue Mütze, blaues gestreiftes Oberteil, schwarze Hose und Handschuhe, weiße Schuhe. Der Fingerabdruck im Test sperrt das Design; Änderungen nur mit Freigabe. Ist er zu hell, wird das Licht geändert, nicht die Figur.
- `[FB]` **Kamera:** er klein, oft von hinten, seitlich oder über die Schulter, viel Weitwinkel. Das Monster ist deutlich größer und möglichst in jeder Einstellung sichtbar, oft bevor er es bemerkt. Keine Einstellung der Welt über 7 s ohne Spur des Monsters.
- `[FB]` **Story-Memory zuerst:** vor jeder Folge `world/k3d/staffel1.json`, `verbindungen.json` und `episodes/` lesen, danach `python3 hc/world.py` (0 Fehler). Entkommene Monster bleiben in der Welt und handeln mit eigenen Zielen.
- `[FB]` **03:17 in jeder Folge**, Uhrstand exakt nach Staffelplan (Folge 1: Sekunde 0 → 3). Kleinste Details wie Sekundenzeiger gegen den Plan prüfen.
- `[FB]` **Skript:** jede Szene bringt etwas Neues; Wendung aus der eigenen Regel des Monsters. Verboten: „Er geht durch den Wald.“, „Plötzlich erscheint ein Monster.“, „Er rennt weg.“ Drehbuch mit 11 Feldern je Szene (Dauer, Umgebung, Monster, Aktion, Perspektive, Bewegung, Licht, Ton, Sprecher, Text, Übergang).
- `[FB]` **Länge 90–120 s**, Schluss führt direkt in die nächste Folge.
- `[FB]` **Stimme:** pro Folge eine einzige durchgehende Aufnahme mit EINER Regieangabe am Anfang (ruhig, dunkel, klar, gleichmäßig). Kein Flüstern, keine wechselnden Tags, keine zweite Aufnahme dazwischenschneiden. Muss Text dazu, alles neu aufnehmen. Danach jeden Satz auf gleiche Lautstärke bringen.
- `[FB]` **Pausen:** normal 0,3–0,75 s. Über 0,75 s nur, wenn im Bild gerade etwas passiert (Abbremsen, Einschlag, Klopfen), nie über 1,1 s. Die Stimme führt den Schnitt: Szenen kürzen statt Löcher lassen. Vor dem Senden messen.
- `[FB]` **Gegenstand dreimal nennen:** was er kann, der Moment des Benutzens („Du drehst die Sanduhr um.“) und sein Preis („Dann ist die Sanduhr leer.“). Der Moment des Benutzens bekommt eine eigene nahe Einstellung.
- **Gelernt:** erst Standbilder jeder Einstellung im Entwurf ansehen (Kamera in einer Hauswand, Baum vor dem Turm, Monster durch die Kamera – alles nur im Bild erkennbar), dann Endrender. Höchstens zwei Ausschnittgruppen pro Bild (`sammeln()` in `stories/k3d_f1.py`), sonst rechnet jedes Trümmerstück einzeln.

### `[FB]` KAMMERWELT 3D – HANDCRAFTED (24.12.2026, oberster Vorrang)
**Vor jeder Arbeit an einer 3D-Folge `stil-handcrafted.md` lesen und `stilreferenz-bild3.png` ansehen.** Kurzfassung:
- Look wie Bild 3: matte Bastelwelt aus Filz, Holz, Stein, Moos mit Nähten und schiefen Formen. Kein Plastik, kein Glanz, kein Schwarz.
- Auswahl 4–6 s, Geschichte ab spätestens 6–8 s. Danach **nie wieder** Kammer, Labor oder Auswahl, auch nicht als Cliffhanger.
- Jede Folge bekommt einen eigenen Schauplatz, der zum Monster passt und in der Handlung mitspielt.
- Gleiches Monster und gleicher Held in jeder Einstellung. Neue Monster nur durch die Handlung.
- Flüssige, posenbetonte Animation. Held nicht ständig von hinten.
- Erst fünf Testaufnahmen und Freigabe, dann die ganze Folge.

**Dadurch ungültig:** Cliffhanger auf der Kammerwand, Zoom auf die gewählte Kammer mit drei Schlägen, Bunker/Labor als Handlungsort, das glatte Kugelkopf-Design des Helden, Glanzschwarz bei THE WIDOW.

### `[FB]` KAMMERWELT 3D – ULTIMATE MASTER PRODUCTION PROMPT (21.12.2026, Vorrang vor allem darunter; bei Widerspruch gilt der HANDCRAFTED-Block darüber)
Vorlage: `horror_creator/stories/k3d_e01_gen.py` (v2) + `horror_creator/ui/k3d_e01/build_ui.py`. Vergleich alt/neu: `horror_creator/VERGLEICH_F1.md`.
- `[FB]` **Auswahl = 2D-Game-UI, Story = 3D-Welt. Nie vermischen.**
  - Monsterauswahl, Ausbruch-Moment und Cliffhanger-Auswahl laufen auf der flachen Kammerwand (`videos/_serie/kammern.py`, 4 x 5, frontal, HyperFrames).
  - **Verboten:** 3D-Laborflur, 3D-Kammern, Kamerafahrt zwischen Kammern während der Auswahl.
  - Ablauf: Wand ab Bild 1 → Auswahl beginnt sofort (`draw20.path`, echte gespeicherte Ziehung) → schneller, dann langsamer → harter Stopp → rote Markierung → Zoom frontal auf die Kammer (Nachbarn ausgeblendet) → Monster reagiert → drei Schläge mit Rissen → Glas springt → weißer Übergang → 3D.
  - Das 2D-Monster muss dieselben Merkmale haben wie das 3D-Modell (Widow: schwarz, rote Sanduhr, blasse Maske, Schleier).
- `[FB]` **Kamera mit Abstand** (`hc/shots.py` Einstellungsart `frame`):
  - Der Abstand wird aus dem Bildanteil berechnet (`fill`).
  - Figuren ganz im Bild, x ±0,86, y zwischen −0,52 und 0,92, also über der Untertitelzone.
  - Hindernistest für jedes Pflichtmotiv (`must_see`, auch Punkte) bei Anfang, Mitte und Ende einer Fahrt.
  - Bildanteile: Totale 0,15–0,3, Halbnah 0,55–0,7, Monster ganz 0,4–0,6.
  - Höchstens 1–2 Nahaufnahmen pro Folge.
  - Pro Einstellung eine Rolle angeben (`role`: establishing / medium / full-body monster / over-the-shoulder / tracking / close-up).
  - Der Prüfbericht `renders/<id>/qa/framing.json` muss sauber sein (`--report`).
  - Kamera-Sensor: 24 mm Höhe (VERTICAL), sonst stimmen die Abstände nicht.
- `[FB]` **Licht:** Mond 1,9, Himmel-Fill 1300, Welt 1,8, kaltes Flutlicht an Orten, warmes Licht nur als Akzent. QA-Helligkeit: Bildmittel ≥ 7 % oder 90-%-Wert ≥ 20 %. Keine schwarzen Bilder, keine Bäume vor der Kamera.
- `[FB]` **Orte räumlich erkennbar:** Bunker-Notausgang (Tor, Warnstreifen, Schild, Spind, Warnleuchte), Wald mit Wegen, Hütte mit Einrichtung. Jeder neue Ort beginnt mit einer Totale.
- `[FB]` **Native 1080×1920.** Hochskalieren gilt nicht als Qualität. Die Renderzeit wird gesenkt, indem 2D-Teile nicht in 3D gerendert werden und unnötige Lichter wegfallen, nicht durch eine kleinere Auflösung.
- `[FB]` **Monster-Gedächtnis:** `horror_creator/hc/world.py` + `world/k3d/episodes/eNN.json`.
  - Inhalt: Status, Ort, Taten, aktiv, Beziehungen, feste Referenz für das Aussehen.
  - Regeln: Ausbruch nur gezeigt, kein Verschwinden ohne Erklärung, Cliffhanger = gezogenes Monster, verbraucht bleibt verbraucht.
  - Vor jeder neuen Folge `python3 hc/world.py` und `python3 -m unittest tests.test_world_k3d` ausführen.
- `[FB]` **Nie fertig ohne Sichtprüfung:** Kontaktbogen (`qa/contact.jpg` mit Rollen), Bilder aus Auswahl, Übergang, erster 3D-Szene, Mitte, Höhepunkt und Ende selbst ansehen.

### `[FB]` 3D-PRODUKTION – horror_creator (ab 20.12.2026, Auftrag „MASTER PROMPT – AUTOMATISIERTE 3D-HORROR-TIKTOK-PRODUKTION“; hat für neue 3D-Videos Vorrang)
System: `horror_creator/` (Analyse, Architektur, Kosten, Plan: `horror_creator/ANALYSE.md`). Vorlage: `stories/pilot_huette.json`.
- `[FB]` **Echtes 3D statt Folien.** Stilisiertes Spiel-Look-3D, gebaut prozedural in Blender-Python (`hc/`), gerendert mit EEVEE.
  - Figuren, Monster und Orte existieren nur als Code-Module. Dasselbe Modul gilt für jede Szene, so gibt es keine Charakterwechsel.
  - Held im 3D = THE OUTCAST, Preset `outcast` (blasser runder Kopf, dunkelrote Kapuze).
- `[FB]` **Figuren:** 8 Ausdrücke (neutral, verängstigt, überrascht, verwirrt, nervös, traurig, panisch, misstrauisch), Augen gehen vor dem Kopf. Gehen, Rennen, Idle, Hinhören, Erschrecken. Monster haben ihr Bewegungsprofil aus `db20/monsters.json` im eigenen Modul.
- `[FB]` **Ablauf pro Video:**
  1. Story-JSON: Aktionen und Schnitte hängen an Wörtern der Sprecherspur.
  2. `produce.py --preview-only`: Kontrollbilder **ansehen**.
  3. Rendern.
  4. `assemble.py`
  5. `qa.py`. Ohne bestandene QA ist der Export nicht fertig.
- `[FB]` **Bildausschnitt 9:16:** Der horizontale Bildwinkel ist schmal (50 mm ≈ 15°).
  - Nahaufnahme Gesicht: ca. 1,7–2,1 m Abstand bei 40 mm.
  - Detail: ca. 1,5 m bei 50 mm.
  - Über die Schulter: Kopf ca. 0,6 m seitlich und 1,8 m zurück, sonst verdeckt die Kapuze das Ziel.
  - Kameras nie in Tannen oder Köpfen. Das prüfen die Kontrollbilder.
  - Vor dem Vollrender zusätzlich Strahltest Kamera → Motiv je Einstellung (scratch `cand.py`-Muster): Folge 1 hatte 4 schwarze Einstellungen (Kamera im Stamm / in der Kapuze), die nur so gefunden wurden.
- **Teleports** (Labor → Wald) immer als harter Sprung (`place` hält den Wert bei f−1, CONSTANT), sonst gleitet die Figur durch die Welt und steht in Zwischen-Einstellungen falsch.
- **Laufwege von Monstern** gegen Baumstämme prüfen (Beine laufen sonst durch Stämme).
- `[FB]` **Ehrlich:**
  - Renderzeit ohne GPU: Wald ca. 9–11 s pro Bild; Labor mit 20 Kammern ca. 40 s in 1080×1920/8 Samples (≈ 5 s pro Sample, Nebel und Schatten fast egal). Folge 1 deshalb 810×1440 mit 6 Samples, hochskaliert auf 1080×1920 – im Bericht so nennen.
  - Testmodus-Stimme (kein API-Schlüssel) fällt in der QA durch.
  - Eine Szene heißt Szene, keine Folge. Was nur geplant ist, steht als „offen“ in ANALYSE.md.

### `[FB]` KONZEPT 2.0 – Signatur-Anfang, Eindämmungs-Scan, Qualitätsregeln (ab 17.12.2026, Vorrang vor allem darunter)
Vorlage: `videos/07_lastnight_e02_v2/` (build.py, KONZEPT-2.0.md mit Analyse, Konzept, Skript v3, Storyboard, Prompts, Qualitätskontrolle). Bausteine: `_serie/opening.py`, `_serie/containment.py`.
- `[FB]` **Anfang = `OP.hook()`** (ersetzt die Monster-Nahaufnahme mit roten Augen und Zähnen):
  1. **Alarmgang ab Bild 1**, kein grauer oder schwarzer Blitz als erstes Bild: Rundumleuchten, Rotlicht-Puls, Nebel, Handkamera-Fahrt in den Gang.
  2. Am Gangende das **Unbekannte als Silhouette mit Körpersprache**: Atmen, Kopfruck, Augenpunkte, Weghuschen.
  3. Schnitt auf die Zellentür: Eine Hand schlägt von innen ans Glas.
  4. „DU HAST KEINE CHANCE.“, Glas zerspringt.

  Nie ein statisches Monsterbild, und die Identität des Monsters bleibt bis zum Scan offen.
- `[FB]` **Zufall = Teil der Welt** (`CT.wall`, ersetzt das Karten-Roulette `R.reel`):
  - **EINDÄMMUNGS-SCAN:** Alle Subjekte stehen gleichzeitig in einer Zellenwand, dazu Zelle 005 GESPERRT und ein Kontrollfeld mit Ziehungsnummer und Seed. Der Scanner springt, bremst, streift Nachbarn und trifft die **leere** Zelle. Danach fährt die Kamera in die Zelle.
  - **NOTFALL-SPINDE:** alle Gegenstände; genau ein Spind öffnet sich.
  - Der Scan-Weg ist deterministisch aus `reel_seed` und endet immer auf dem gespeicherten Ergebnis.
  - Kommt ein 29. Eintrag dazu, das Raster erweitern (assert).
- `[FB]` **Logik vor Effekt:** Was gezeigt wird, muss zur Geschichte passen. Beispiel: Die Kuppel bleibt ganz → die leere Zelle zeigt das intakte Glas und den Spalt im Boden.
- `[FB]` **Entscheidungen brauchen Kosten auf beiden Seiten.** Keine Antwort darf sich vorher ablesen lassen. Der Gegenstand spielt in der Entscheidung mit (Ressource, Nachteil). Wendungen werden vorher gesät.
- `[FB]` **Hauptfigur integriert** (Outcast 2.0, Charakter-Bibel in KONZEPT-2.0.md):
  - Kontaktschatten und Randlicht in der Lichtfarbe der Szene.
  - Untertitel nie über dem Oberkörper.
  - In Personenszenen mindestens 45 % Bildhöhe.
  - 3/4-Ansicht beim Gehen, Angst über den Körper statt über Grimassen.
  - Das Design wird nur nach Freigabe durch den Nutzer geändert, nie still zwischen Szenen.
- `[FB]` **Jedes Monster braucht ein Bewegungsprofil:** Fortbewegung, Ruhehaltung, Drohgeste, Geräusch, Persönlichkeit, Gefahr-Signal. Ablauf: andeuten → Teile zeigen → ganz zeigen. Nie einfach erscheinen und verschwinden.
- `[FB]` **Keine Folien:**
  - Keine Szene mit nur einem Objekt und Text länger als 2,5 s.
  - Keine drei Textkarten hintereinander.
  - HUD nur bei Orts- oder Zustandswechsel einblenden.
- `[FB]` **Untertitel als Sinneinheiten:**
  - Trennen am Komma.
  - Kein Rest aus einem Wort.
  - Regie-Tags (`[ruhig, …]`) werden schon beim Laden der Wortzeiten entfernt.
- `[FB]` **Qualitätsregeln 1–10 des Nutzers gelten immer:**
  1. Keine statischen Szenen, wo Animation sinnvoll ist.
  2. Keine Charakterwechsel.
  3. Ein Animationsstil pro Video.
  4. Keine unpassenden Monster.
  5. Keine Textblöcke.
  6. Keine langweiligen Übergänge.
  7. Keine unlogischen Entscheidungen.
  8. Keine grundlosen Wiederholungen.
  9. Keine Präsentationsfolien.
  10. Alles wirkt wie Teil einer gestalteten Horror-Survival-Welt.
- `[FB]` **Arbeitsweise bei großen Überarbeitungen:** Analyse → Konzept → Drehbuch → Storyboard → Produktionsplan → Qualitätskontrolle. Ehrlich trennen, was gerendert ist und was nur Plan oder Prompt ist.

### `[FB]` KAMMERWELT – FORTLAUFENDE MONSTERWELT (ab 19.12.2026, Folge 3; hat Vorrang vor allem darunter)
Konzept und Vorlage: `videos/16_kammerwelt_m07_e03/KONZEPT.md`. `[FB 19.12.]` **Erste fertig produzierte Folge nach diesem Block: Folge 2 neu, `videos/17_kammerwelt_m07_e02_neu/`** (DREHBUCH.md, build.py, PRODUKTION.md; Bausteine `inv_bar`, `fall_drop/drop_anim`, `girl`, `ridge`, `tears_wide`). Weltzustand: `videos/_serie/kammerwelt/` (`world.py`, `episodes/`, `WELTZUSTAND.md`, `map.py`, 15 Tests).
- `[FB]` **Monster bleiben in der Welt.** Ein ausgebrochenes Monster ist ab dann aktiv. Gefangen, verschwunden oder besiegt gilt nur, wenn die Folge das ausdrücklich und nachvollziehbar zeigt (`world.py` R1 verlangt `gezeigt`).
- `[FB]` **Pro Folge genau ein neuer Ausbruch** (Ziehung wie bisher, R2). Die Welt wird mit jeder Folge gefährlicher: Die Kammerwand zeigt die offenen Kammern zerbrochen und leer.
- `[FB]` **Ab Folge 3 Pflicht (R3):**
  - mindestens ein bekanntes Monster, das wirklich handelt
  - mindestens eine Szene mit zwei Monstern
  - Jedes freie Monster wird mindestens als Spur gezeigt oder erwähnt.
  - Monster interagieren über ihre Fähigkeiten (blockieren einen Weg, reagieren aufeinander, greifen einander an), sind aber keine Verbündeten.
  - Nicht jede Begegnung ist eine Verfolgung: Manchmal ist ein Monster nur im Hintergrund, und **der Zuschauer sieht es vor dem Helden**.
- `[FB]` **Feste Weltkarte** (13 Orte, `world.LOCATIONS/PATHS`): Labor, Notausgang, Wald, Lichtung, Hütte, Waldstraße, Dorf, Tankstelle, Schule, Stadt, Krankenhaus, Tunnel, Forschungszentrum. Der Held reist nur entlang der Wege (R4). Besuchte Orte kommen verändert wieder (Zustand intakt/beschädigt/zerstört).
- `[FB]` **Inventar** (R5): im Besitz / verbraucht / verloren, mit Ladungen. Alte Gegenstände werden wiederverwendet, Leeres bleibt leer, nichts kommt aus dem Nichts. Kurze Inventar-Leiste im Bild, wenn sich etwas ändert.
- `[FB]` **Kanon = Überlebens-Ende** (R6). Das andere Ende ist ein „Was wäre wenn“ und ändert die Welt nicht. Ergebnis-Karte „NACHT N ÜBERLEBT · X MONSTER FREI“ statt „KAMMER 0X: ÜBERLEBT“ (das klang, als wäre das Monster erledigt).
- `[FB 19.12.]` **Cliffhanger über den Gegenstand, nicht über einen Erzähler-Satz:** Hat der Held am Ende noch die letzte Ladung eines Sicht-Gegenstands (Seherkugel), wird sie im Cliffhanger verbraucht. Ablauf:
  1. Glühen, Inventar zeigt die letzte Ladung.
  2. Vision unscharf → scharf, die Kamera fährt in den Gegenstand.
  3. Darin das Labor: die Kammer des echt gezogenen nächsten Monsters, Name groß, Licht flackert, Kopf ruckt.
  4. Zwei Schläge mit Rissen, dazwischen Stille.
  5. Das Glas bricht, Stempel „AUSGEBROCHEN“.
  6. Die Vision reißt ab, der Gegenstand springt und wird schwarz, Inventar zählt auf 0.

  Der Sprechertext beschreibt genau das („Die Kugel glüht ein letztes Mal. Sie zeigt das Labor. Kammer eins. Das Glas bricht. Dann ist sie leer.“), mit Untertiteln. Im Was-wäre-wenn-Ende liegt der Gegenstand allein am Boden und glüht von selbst. Im Weltzustand ist es ein `item_use` (danach `verbraucht`) und ein `event`; der eigentliche Ausbruch zählt für die nächste Folge (R2). Vorlage: `b_cliff()` in `videos/17_kammerwelt_m07_e02_neu/build.py`.
- `[FB]` **Episodenaufbau (7 Phasen):**
  1. Hook direkt aus der letzten Kanon-Szene: gleicher Ort, Zustand und Gegenstände. Bekannte Monster als Spur oder Gefahr. Bild 1 trägt den Titel „KAMMERWELT · FOLGE N“, **kein neues Monster vor dem Titel**.
  2. 03:17 im Labor: schneller Scroll, Stopp.
  3. Ausbruch mit Fähigkeit im Bild.
  4. Die Welt reagiert: Schäden, Spuren, Monster im Hintergrund.
  5. Mehrere Monster.
  6. Entscheidung A/B mit nachvollziehbaren Folgen.
  7. Cliffhanger.
  
  Jede Folge braucht die 9 Punkte aus dem Auftrag: Hook, Bezug, neues Ereignis, neue Gefahr, bekanntes Monster, neue Entwicklung, Entscheidung, Abschluss, Cliffhanger. Den Aufbau nicht einfach wiederholen.
- `[FB]` **Sprechertext:** wie eine echte Horrorgeschichte. Jeder Satz kündigt Gefahr an, bringt Information, treibt die Handlung, erklärt eine Entscheidung oder bereitet eine Überraschung vor. Floskeln verboten: „Du hast keine Chance.“, „Es kommt näher.“, „Du musst überleben.“. Planung mit 2,36 Wörtern/s (Viktor), ca. 240 Wörter für ~115 s.
- `[FB]` **Vor jeder neuen Folge:**
  1. `draw20.py` (Ziehung)
  2. `episodes/m07_eNN.json` als Plan
  3. `python3 world.py` + `python3 -m unittest test_world` + `python3 map.py`
  4. erst dann Skript und Szenen

  Nie eine Ausgangslage erfinden, die dem Weltzustand widerspricht.
- `[FB 19.12.]` **Neuproduktion einer alten Folge („Mache mir Folge N komplett neu“):** Die Ziehung (Monster + Gegenstand) bleibt gespeichert und unverändert. Neu sind Geschichte, Stimme und Bilder. Der Weltzustand der Folge (`episodes/m07_eNN.json`) wird neu geschrieben, aber der **Endzustand bleibt kompatibel** zur nächsten Folge (Ort, Zustand, Inventar). Danach `world.py` + Tests + `map.py`. Neuer Ordner, der alte bleibt als Archiv.
- `[FB 19.12.]` **Zwei Monster über ihre Fähigkeiten verbinden** (Vorlage Folge 2 neu): Die Tränen des Weeping Girl sind Aufpralle, also jagt der blinde Crawler ihre Tränen, und die Tränen folgen dem Helden. Die Lösung nutzt die bekannte Regel des alten Monsters (Wiegenlied aus Folge 1). Ein unsichtbares Monster bleibt unsichtbar: nur als Flimmer-Umriss (Deckkraft 0,12–0,28), den der Zuschauer sieht, der Held nicht.
- `[FB 19.12.]` **Was-wäre-wenn-Ende kennzeichnen:** violetter Stempel „WAS WÄRE WENN …“ während der Handlung und auf der Ergebniskarte „ZÄHLT NICHT ZUR GESCHICHTE“. Die Ergebniskarte ist wortgleich zur Stimme („NACHT 2: ÜBERLEBT. / 2 MONSTER SIND JETZT FREI.“).
- `[FB]` **Ehrlich:** Ein Konzept heißt Konzept. Folge 3 hat (Stand 19.12.) noch keine Stimme, keine neuen Zeichnungen und keinen Render.

### `[FB]` KAMMERWELT – Film-Standard (ab 18.12.2026, hat Vorrang vor allen Ablauf-, HUD-, Untertitel- und Ton-Regeln darunter)
Vorlage: `videos/15_kammerwelt_m07_e02/` (build.py, mix.py, KONZEPT-KAMMERWELT.md, DREHBUCH.md mit 11 Feldern pro Szene, PRODUKTION.md).
- `[FB]` **Serienname KAMMERWELT** (ersetzt „THE LAST NIGHT · 20 KAMMERN“ im Bild). Badge klein oben links „KAMMERWELT · FOLGE N“ erst ab der ersten Waldszene; groß „KAMMERWELT / FOLGE N“ im Titel.
- `[FB]` **Kein Menü, ein animierter Horror-Kurzfilm.** 2D-Cartoon-Horror in Ebenen, wechselnde Einstellungen. Pflicht in jeder Folge:
  - Totale mit kleiner Figur
  - langsamer Push-in auf das Gesicht
  - Detailaufnahme (Füße, Fühler, Gegenstand)
  - **Monster-POV**
  - Monster nur in Teilen bis zum Höhepunkt
- `[FB]` **Ablauf:**
  - ~~0–2 s: sofortiges Ereignis (Monster schlägt gegen das Glas)~~ `[FB 19.12.]` **Kein Monster am Anfang.** Bild 1 ist sofort die Titelszene: ganze Wand, „KAMMERWELT · FOLGE N“, dann ab ca. 0,3 s Zeile für Zeile „19 MONSTER. EIN AUSBRUCH. KEINER IST SICHER.“ synchron zur Stimme.
  - 5–9 s: lebendige Wand mit allen Monstern.
  - ca. 10 s: zufälliger Stopp (Pfad aus `draw20.path(reel_seed)`, nie der Reihe nach, schnell → langsam → harter Stopp).
  - Danach: Steckbrief durch Bild (nicht durch Karten), Gegenstand, Vision, Beweis der Regel, Entscheidung mit Countdown, Konsequenz.
  - Ende: „KAMMER 08 / ÜBERLEBT.“ bzw. „NICHT ÜBERLEBT.“ + Warum-Zeile.
  - Cliffhanger: Pause, „ABER ETWAS HAT SICH IN KAMMER 0X BEWEGT.“ plus kurzer Blick auf das nächste (echt gezogene) Monster. `[FB 19.12.]` Ist noch ein Sicht-Gegenstand mit Ladung da, zeigt stattdessen seine letzte Ladung den Ausbruch (siehe FORTLAUFENDE MONSTERWELT).
  - Abstimmung A/B.
- `[FB]` **Farbsystem, fest:**

  | Farbe | Bedeutung |
  |---|---|
  | ROT `#ff2a2a` | Gefahr |
  | ORANGE `#ff8a2a` | Warnung / Labor |
  | VIOLETT `#b07cff` | Vision / Kugel |
  | BLAU `#5a8cff` | Nacht / Sicherheit |
  | GRÜN `#5dff9a` | Erfolg |

  Gilt für Licht, Karten und das farbige Schlüsselwort im Untertitel (CSS-Klassen `.b` violett, `.o` orange, `.c` blau, rot = Standard).
- `[FB]` **Kein Mini-HUD.** Keine kleinen Zähler, Minikarten oder Statuszeilen. Eine Aussage pro Szene, groß.
- `[FB]` **Untertitel max. 4 Wörter pro Einblendung**, ein farbiges Schlüsselwort, y ≈ 1460–1600. Gesperrt, solange großer Bildtext steht (Titel, Auswahl, Ende, Cliffhanger, Abstimmung).
- `[FB]` **Show, don't tell:** Die Regel des Monsters wird im Bild bewiesen (Folge 2: ein fallender Zapfen; das blinde Monster schnappt nach dem Aufprall, nicht nach dir). Erst Regel, dann Beweis, dann Vision, dann die Wahl. So ist die Wahl fair.
- `[FB]` **Seherkugel-Vision in 8 Schritten:** Glühen → Unschärfe (feGaussianBlur) → Partikel → Push-in → Handlung in der Kugel → Hinweis (Ringe) → Stille → Schreck + Glasriss.
- `[FB]` **Bewusste Stille statt Dauer-Ton:** 0,5–1,0 s Stille (Atmo um 70 % abgesenkt, `plan["silence"]` in mix.py) direkt vor jedem Schreck. Ersetzt für KAMMERWELT die Regel „keine Stille über 0,8 s“. Sonst keine Lücken.
- `[FB]` **Gelerntes aus dem Referenzvideo** (El Silbón):
  - langsame Gesichts-Push-ins
  - Totalen mit winziger Figur
  - Umgebungs-Inserts
  - Monster in Teilen
  - blaue, gut lesbare Nacht
  - 2–4 Wörter pro Untertitel
  - kein HUD

  Nur die Machart übernehmen, nie Figuren, Namen oder Layout.
- `[FB]` **Sprachschnitte nur in echten Atempausen (19.12.):**
  - Die Schnittpunkte werden am Pegel der Aufnahme gemessen: 10-ms-Fenster, Pausen unter −42 dB, Schnitt in der Mitte der Pause.
  - Nie an den Wortzeiten der Transkription schneiden. Deren Wortenden liegen ca. 0,3 s zu spät, Schnitte daran haben Wortanfänge abgeschnitten („Unter“, „Ein“, „Direkt“).
  - Zusammenhängende Sätze bleiben EIN Stück mit den natürlichen Sprechpausen.
- `[FB]` **Pausen (19.12.):**
  - Zusätzliche Pausen gibt es nur als bewusste Stille direkt vor einem Schreck (0,45–0,85 s).
  - Der Countdown dauert 0,75 s pro Zahl.
  - Zwischen zwei Sätzen sonst nie mehr als die natürliche Sprechpause. Einzige Ausnahme: das Abbremsen der Auswahl (ca. 1,5 s mit Ticks).
- `[FB]` **Stimme = Text im Bild (19.12.):**
  - Jeder gesprochene Satz steht als Untertitel oder als großer Bildtext da, mit denselben Wörtern in derselben Reihenfolge (z. B. „ABER IN KAMMER 01 / HAT SICH ETWAS BEWEGT.“).
  - Untertitel sind nur gesperrt, solange genau dieser Satz groß im Bild steht.
  - Beim Aufploppen eines Worts darf der Wortabstand nicht verschwinden: Skalierung höchstens 1,08 und `.cap b{margin:0 .04em}`.
- `[FB]` **Animation nicht unter den Untertiteln (19.12.):** Wichtige Bildaktion (Füße, Schuhe, Zapfen, Bodenringe, Ausbruch) liegt über y ≈ 1440. Karten oben dürfen kein Gesicht verdecken. Bei der Schuh-Einstellung nur Beine und Schuhe zeigen. **Großer Bildtext nie in eine zoomende Kamera-Gruppe legen** (Szene mit `cam`/Kamerafahrt), sondern in `overlay()`: Beim Cliffhanger schob der Zoom 1,7–2,5× den Text komplett aus dem Bild. Am fertigen MP4 jede Text-Einblendung einmal ansehen.
- `[FB]` **SVG-Kamera:** Für Zoom auf eine Kammer der Wand die Szenen-Div (`#{sid}c`) mit Pixel-`transformOrigin` bewegen, nicht die SVG-Gruppe mit `svgOrigin` (das war versetzt). `.cam svg{overflow:visible}`, damit beim Zoom kein schwarzer Rand entsteht. Vollflächige Overlays größer als das Bild anlegen.

### `[FB]` 20 KAMMERN – Datenbank 20/20 (ab 18.12.2026, hat Vorrang vor allen Monster-, Item- und Auswahl-Regeln darunter)
Vorlage: `videos/12_kammern_e01/` (build.py, mix.py, episode.json / episode_B.json, DREHBUCH.md, PRODUKTION.md).
Daten: `videos/_serie/db20/` (monsters.json, items.json, combos.json, db20.py, draw20.py, test_db20.py, DATENBANK-20.md, Designbögen).
Zeichnungen: `_serie/beasts.py` (20 Monster), `_serie/relics.py` (20 Gegenstände), `_serie/beast_motion.py` (Bewegungsstile), `_serie/kammern.py` (Kammerwand).
- `[FB]` **Feste Datenbank: genau 20 Monster und 20 Gegenstände** in der vom Nutzer vorgegebenen Reihenfolge. Die alten Monster (SMILER, ANTLER, FACELESS, STATIC …) und Items gefallen dem Nutzer nicht und werden nicht mehr verwendet; sie sind nur noch Archiv.
  - Jedes Monster hat 12 Profilfelder plus `abgrenzung`: nur Archetypen, keine geschützte Figur nachbauen; Namensgleichheiten (z. B. THE HORNED KING) ehrlich vermerken.
  - Jedes Item hat 8 Felder, Ladungen und Grenzen. Nichts ist übermächtig.
  - Kombinationen stehen in `combos.json` (stark / teilweise / nutzlos). Ohne Eintrag gilt nur die Grundfunktion des Items. Das wird so erzählt, ohne eine Sonderwirkung zu erfinden.
  - Nach jeder Änderung `python3 -m unittest test_db20` ausführen (Vollständigkeit, eindeutige Fähigkeiten/Schwächen, jedes Monster hat einen starken Konter, jedes Item hilft mindestens zweimal).
- `[FB]` **Glaskammer-Labor = Kammerwand** (`kammern.py`):
  - 20 gleich gebaute Kammern im Raster 4×5 (Stahlrahmen, gewölbtes Glas, Lampe, Sockel mit K-Nummer, Name und LED). Jede Kammer hat ihr eigenes Licht in der Farbe der Kreatur.
  - Jede Kreatur ist **ganz** sichtbar (Einpassen über `beasts.fitted`, SIZE/CX).
  - Die Kamera ist nur der Transform der Weltgruppe `{p}wd`. `svgOrigin` wird EINMAL gesetzt (`smoothOrigin:false`), sonst verschiebt GSAP die Welt aus dem Bild.
- `[FB]` **NEUE SERIE MIT VORGEGEBENEM MONSTER (ab 18.12.2026):** Der Nutzer darf für den Start einer neuen Serie das Monster festlegen („fange mit Monster Nr. 7 an“).
  - Ziehung mit `python3 videos/_serie/db20/draw20.py --series <name> --monster <key> --episode N --state <ordner>/episode.json`. Das Monster wird als `monster_quelle: "Nutzer-Vorgabe"` gespeichert, der Gegenstand wird weiter echt gezogen (`secrets.SystemRandom`).
  - Gespeichert unter `draws20.json["series"][<name>]["episodes"][N]`, nie neu berechnet. Erste Serie mit Vorgabe: `m07` (Folge 1 = WEEPING GIRL + TASCHENLAMPE, `videos/13_kammern_m07_e01/`).
  - Die Kammerwand-Auswahl läuft trotzdem; sie endet auf der vorgegebenen Kammer. In PRODUKTION.md ehrlich angeben, dass das Monster vorgegeben war.
  - `[FB]` **HUD-IDs dürfen nie mit Kammer-IDs kollidieren.** Die Uhr hieß `{p}c6/{p}c7` und überschrieb die Zelle K-07 (`{p}c6`), sodass K-07 beim Uhrwechsel von der Wand verschwand. Jetzt `{p}clk6/{p}clk7`. Neue Elemente immer mit eindeutigem Präfix benennen.
  - `[FB]` **MONSTER DURCHEINANDER, NIE DIE NÄCHSTE ZAHL (18.12.2026, Feedback zu m07 Folge 2):** Das Monster der nächsten Folge wird echt gezogen (`draw20.py --series <name> --episode N+1` ohne `--monster`). Die Nachbarkammern (±1) der Vorfolge sind ausgeschlossen, gezogene Monster auch. Nie K-07 → K-08 → K-09. Der Cliffhanger des SUCCESS-Endes zeigt das gezogene Monster (Folge 2 → K-01 THE LAUGHING MAN). Der Sprechertext nennt die Kammernummer des Cliffhangers nicht; Nummer und Name stehen auf der Tafel. So muss für den Cliffhanger nie neu gesprochen werden.
  - `[FB]` **FOLGE N GROSS AM ANFANG (18.12.2026):** In jedem Serien-Video steht ab Bild 1 ein Stempel „FOLGE N“ (rot umrandet, Unterzeile „20 KAMMERN · SERIE“, z 6). Nach ca. 3,5 s schrumpft er nach oben rechts (x 820–1050, y 140–205) und bleibt bis zum Schluss. Über Monster-Info-Karte und Gegenstandskarte blendet er kurz aus. Baustein `ep_badge()` in `videos/14_kammern_m07_e02/build.py`.
  - `[FB]` **KEINE LANGEN PAUSEN IM EINSTIEG (18.12.2026):** Zwischen zwei Sätzen in den ersten 10 s höchstens ca. 0,8 s Pause (Folge 2 hatte 2,2 s nach „Neunzehn sind noch zu.“). Die Bewegung (Scroll) setzt direkt mit dem nächsten Satz ein. Umsetzung: alles danach um `SH` früher legen.
  - `[FB]` **FOLGEN EINER SERIE („Mache mir teil 2 der Serie“, ab 18.12.2026):** Ab Folge 2 bestimmt der Cliffhanger der Vorfolge das Monster (Folge 1 endet mit „KAMMER 8 IST OFFEN“ → Folge 2 = K-08). Ziehung: `draw20.py --series m07 --monster <key> --monster-quelle "Kontinuität: Cliffhanger Folge N" --episode N+1`. Nur der Gegenstand wird echt gezogen.
    - Die Kammerwand zeigt die schon geleerten Kammern (zerbrochen, „LEER“, rote LED); die Auswahl springt von der Vorfolge-Kammer weiter auf die nächste. Text: „Kammer sieben ist leer. Neunzehn sind noch zu.“
    - Jede Folge endet im SUCCESS-Ende mit der nächsten offenen Kammer (Folge 2: „KAMMER 9 IST OFFEN · K-09 THE PORCELAIN DOLL“). Die Abstimmungskarte zählt herunter („18 KAMMERN SIND NOCH ZU“).
    - Eine Figur nie doppelt in eine Szene legen, um Kleidung zu tauschen (gleiche IDs → GSAP bewegt nur die versteckte Kopie, und doppelte x-Bewegung). Stattdessen Teile der Figur mit einer Klasse markieren und per `attr` umfärben (Barfuß-Szene Folge 2).
- `[FB]` **SCHNELLE MONSTERAUSWAHL (ab 18.12.2026, ersetzt den Kammergang und das Durchzählen):** Der Zuschauer soll in wenigen Sekunden verstehen: 20 Monster sind eingesperrt, die Auswahl läuft zufällig durch alle Kammern, bei einem bleibt sie stehen, dieses bricht aus.
  - **Kein** Durchzählen von 1 bis 20, **keine** 20 Einzelvorstellungen, keine Namen-Liste, keine langen Standbilder, kein Leitstand-Zwischenschnitt.
  - **0–4,5 s, Bild 1 = die ganze Kammerwand** mit allen 20 Kammern. Die Lichter klacken Reihe für Reihe an (0,1–0,8 s), langsamer Push.
  - **4,5–9,6 s, Scroll:** Die Kamera (Maßstab 2, zwei Kammern im Bild) fährt flüssig in Schlangenlinie über alle 20 Kammern, 0,15 s pro Kammer. Danach läuft sie noch einmal von vorn, immer langsamer (Faktor 1,16 pro Kammer), zögert auf der Kammer davor und springt dann plötzlich auf das Ergebnis.
    - Die Kammer unter der Kamera ist hell und hat einen gelben Rahmen, alle anderen sind abgedunkelt.
    - Kreaturen reagieren nur in der langsamen Phase. Bei jedem Wechsel ein Tick.
  - **Stopp:** Rahmen und LED rot, Suchlicht, alle anderen Kammern auf 86 % dunkel, Blitz und Schlag. Danach fährt die Kamera in die Kammer.
  - **Ausbruch sofort danach**, in der großen Kammer:
    1. Der Kopf dreht sich zum Zuschauer (+0,15 s).
    2. Rotlicht, Alarm und Warnung „EINDÄMMUNG VERLETZT“ (+0,5 s).
    3. Drei Stöße gegen das Glas mit wachsenden Rissen.
    4. Das Glas springt.
    5. Die Kreatur steigt heraus.
  - Danach eine **Nahaufnahme** mit Name, Kopf groß und Fähigkeit.
  - **Beim Heraustreten** wird eine identische Kopie der Zeichnung außerhalb der Glasform eingeblendet (`{p}ox`). Die Kreatur in der Kammer ist auf die Kuppelform beschnitten (clip-path), sonst fehlt beim Wachsen der Kopf.
  - **Zeitachse:** Der Anfang wird in Filmzeit gebaut (`with raw()`, `VO_R`, `wr()`). Ab dem Gegenstand gilt `TM()` (Take − 10,80 s). Sprechersätze aus der vorhandenen Aufnahme werden neu angeordnet, es gibt keine neue Generierung.
  - Ergebnis: Auswahl bis Stopp ca. 5 s, Ausbruch 2,4 s nach dem Stopp, Video SUCCESS 75 s, FAILED 70 s.
- `[FB]` **Echte Zufallsauswahl, nie per Schnitt vorgetäuscht:**
  - `python3 draw20.py --episode N` zieht Monster und Item mit `secrets.SystemRandom` und speichert sie atomar in `draws20.json`. Bereits gezogene werden gemieden.
  - Im Bild springt ein Suchscheinwerfer über die Wand. Der Weg ist `draw20.path(reel_seed, Ergebnis)`: schnell, dann langsamer, ein Fehlstopp, dann das Ergebnis. Jede beleuchtete Kreatur reagiert (`beast_motion.react`).
  - Der Marker wird rot, die LED rot, danach fährt die Kamera auf die Kammer zu.
  - `build.py` bricht ab, wenn `episode.json` nicht zur gespeicherten Ziehung passt.
- `[FB]` **Eigene Bewegung für jede Kreatur** (`beast_motion.life`). Es gibt keine gemeinsame Animation. Ein Monster bewegt sich in jeder Szene auf dieselbe Weise.
- `[FB]` **Inventar-Szene:** Der Gegenstand erscheint groß, mit Name, Kategorie, Fähigkeit, Grenze und eigener Animation. Danach hält der Held ihn (`K.HELD`, Fallback `relics.draw`), und er wird in der Handlung benutzt.
- `[FB]` **Storyreihenfolge:**
  1. Hook
  2. Labor
  3. Vorstellung (Fahrt)
  4. Zufallsauswahl
  5. Enthüllung
  6. Ausbruch
  7. Gegenstand
  8. Erste Begegnung
  9. Einsatz des Gegenstands
  10. Schwere Entscheidung
  11. Ende A/B
  12. Kommentarfrage
- `[FB]` **Ehrlich bleiben:** 2D-Vektorzeichnungen sind keine 3D-Modelle. Was technisch nicht geht, wird gesagt, und eine Alternative wird vorgeschlagen. Qualität und Konsistenz gehen vor der Zahl der Effekte.
- `[FB]` **Schleifen in Szenen, die vor ihrem Start schon sichtbar sind, mit `late=True`** (kit.loop). Sonst leuchtet ihr Startwert sofort, z. B. der Ergebnis-Marker vor der Auswahl. Gefunden in Folge 1 auf den Probebildern.

### `[FB]` THE LAST NIGHT – Survival-Universum (ab Video 05 = Folge 1 v2, hat Vorrang vor dem Block darunter)
Vorlage: `videos/06_lastnight_e02/` (Folge 2, neueste; Start am Abstimmungs-Ort) bzw. `videos/05_lastnight_e01_v2/` (build.py, mix.py, episode.json, PRODUKTION.md), Bausteine `videos/_serie/kit.py` + `forest.py` + `cast.py`, Logik `videos/_serie/lastnight/` (universe.py, story.py, Tests).
- `[FB]` **GLASKUPPEL-LABOR + AUSBRUCH VOR DEM ITEM (ab Folge 2 v3, 17.12.2026, Vorrang vor dem Monster-Roulette mit Karten):**
  - Monster-Auswahl in `videos/_serie/domelab.py` (`DL.hall`): großes dunkles Labor mit Glaskuppeln für **alle** Monster der Datenbank.
    - Zuerst die Totale (mindestens 1,5 s ruhig), dann langsame Fahrten aus mehreren Perspektiven.
    - Monster sind gut erkennbar; einige bewegen sich, einige schauen den Zuschauer an.
  - Zufallsauswahl als Lichtsignal von Kuppel zu Kuppel:
    - Piepton pro Sprung, Lampenleiste mit allen IDs, wird langsamer, Beinahe-Treffer, Stopp, roter Kegel, Nahaufnahme.
    - Jede Kuppel kommt im Pfad mindestens einmal dran. Das Ergebnis stammt immer aus `draw.py`.
  - Ausbruch direkt nach der Akte:
    - Reaktion des Monsters, Licht kippt auf Rot, Fehlermeldung des Sicherheitssystems, Schläge mit Rissen, Stille, Zerspringen.
    - Untersicht für Größe und Bedrohung.
    - Danach der Held mit „Du hast keine Chance. Aber du kannst versuchen, zu überleben.“
  - Erst danach die Item-Auswahl.
  - Monster ohne Zeichnung erscheinen in der Kuppel als Silhouette mit Randlicht und Augen. Das ehrlich in PRODUKTION.md vermerken.
  - GSAP: `svgOrigin` der Welt-Gruppe nur einmal setzen. Bei `fromTo`-Bewegungen, die später beginnen, `late=True` setzen, sonst greift die Startpose schon ab Bild 0 (Fehler: Held stand in Schrittstellung).
- `[FB]` **Held v2** (Details in `serie-bibel.md`):
  - erwachsener, weniger niedlich, geheimnisvolles schmales Gesicht
  - dunkle ausdrucksstarke Augen, getragene Kleidung
  - Körpersprache angespannt (Schultern hoch)
  - Rote Kapuze, 2D-Stil und Silhouette bleiben.
- `[FB]` **MASTER FEEDBACK „KOMPLETTE ÜBERARBEITUNG“ (18.12.2026, ab Folge 3, hat Vorrang vor OVERHAUL v4 und allem darunter).** Vorlage: `videos/10_lastnight_e03/` (zuerst `DREHBUCH.md`, dann Produktion).
  - **Zuerst Drehbuch, dann Bild:** Vor jeder Produktion ein komplett neues `DREHBUCH.md` mit diesen Teilen:
    - Hook-Varianten und Begründung der Wahl
    - vollständiger Sprechertext
    - Szenenfolge mit Animation, Kamera, SFX, Text im Bild und Übergang
    - beide Enden und die Entscheidung
    - Vergleich mit dem alten Video

    Die Bilder folgen dem Skript, nie umgekehrt.
  - **Hook:**
    - erklärt in einem Satz die REGEL der Serie („Jede Nacht öffnet dieses Labor genau eine Kammer.“), keine Oberfläche
    - zeigt in unter 2 s viele Kreaturen
    - endet mit Bedrohung („Wen es jagt, steht schon fest. Dich.“)
  - **Monster in GROSSEN Glaskuppeln:** max. 2–3 Kuppeln pro Bild, jede Kreatur bildfüllend, eigenes Licht und eigene Bewegung. Mindestens 10 Kreaturen werden in der Galerie sichtbar. Kachel-/Monitor-Übersichten sind nur Ergänzung.
  - **Auswahl als Ereignis:**
    - Licht springt durch die Halle, die Kamera reißt hinterher (Whip-Pans), wird langsamer, Fehlstopp, dann Stopp
    - Ton: Tick, Puls, Stille vor dem Stopp
    - Die Wahl muss einen erzählten GRUND bekommen (z. B. Jackenfetzen in der Kuppel = sie kennen deinen Geruch).
  - **Ausbruch in einer durchgehenden Einstellung:**
    - Ablauf: bemerkt die Wahl → Bewegung ändert sich → Strom fällt aus → Warnlicht → Glas bricht → verlässt die Kuppel SICHTBAR und läuft aus dem Bild
    - Kein Teleport. Der nächste Schnitt ist ein Bewegungsübergang.
  - **Erste Begegnung nach „Du hast keine Chance“:**
    - großer Raum, Held allein → Geräusch → Kamera dreht langsam → Monster am anderen Ende, VOLL sichtbar, mit Abstand → Reaktion des Helden in Nahaufnahme
    - Größen nach Datenbank und Entfernung korrekt (Größenvergleich zum Outcast). Ein Monster ist nie Deko neben dem Helden.
  - **Gegenstand in der Geschichte:**
    - Er liegt an einem logischen Ort (z. B. Notfallkiste des Labors); die Zufallsauswahl findet dort statt.
    - Enthüllung: Silhouette → Licht → Name → Fähigkeit → GRENZE, gesagt und gezeigt.
    - Danach ist er eine Mechanik der Handlung, kein Inventar-Eintrag.
  - **Skript:**
    - kurze natürliche Sätze, eine neue Information pro Satz
    - keine wiederholten Drohsätze, nie vorlesen, was im Bild steht
    - Die Entscheidung muss mit einer vorher gezeigten Regel FAIR lösbar sein.
  - **Orte:** Jeder Ortswechsel braucht einen erzählten Grund (warum hin, was entdeckt, warum weiter).
  - **Retention:** keine Infoscreens über 2 s ohne Bewegung; alle 3–5 s eine neue Information.
  - **Länge:** 65–80 s erlaubt, wenn jede Szene Neues bringt (ersetzt die 55–70-s-Grenze für THE LAST NIGHT).
- `[FB]` **OVERHAUL v4 (18.12.2026, hat Vorrang vor allen Labor-, Auswahl- und Figuren-Regeln darunter).** Vorlage: `videos/09_lastnight_e02_v4/`, Baustein `_serie/scanlab.py`, Details in `serie-bibel.md`.
  - **Figur = Outcast Design v3 (minimalistisch):**
    - runder blassgrauer Kopf, dicke schwarze Kontur, schwarze Ovalaugen mit Glanzpunkt
    - dunkelrote Kapuze mit Spitze und Kerbe, kompakter Hoodie, dünne schwarze Arme und Beine, schwarze Hände und Schuhe
    - **keine Narbe mehr**
    - 8 Ausdrücke: neutral, unsicher, Angst, Panik, Überraschung, erschöpft, Erleichterung, entschlossen
    - 14 Bewegungen
    - Er überstrahlt nie die Monster.
    - Immer zuerst den Designbogen anpassen (`outcast_sheet.py`), dann erst im Video verwenden.
  - **Start in 3 s:** farbiges Labor, harter Kamerastart, Hook-Satz groß; danach Alarm und „letzte Sicherheitskammer geöffnet“.
  - **Farbige Monster:**
    - jede Kammer mit eigener Lichtfarbe und eigener Bewegungsart; viele Monster gleichzeitig im Bild
    - Umgebung mit Rohren, Kabeln, Kameras, Monitoren, Warnlichtern, Nebel, Staub und Bodenspiegelung
    - Parallax in 4 Ebenen
  - **Zufall glaubwürdig zeigen (Monitor-Scanner):**
    - alle Feeds, Fadenkreuz schnell → langsam, Lichtwechsel pro Feed
    - 2 Systemfehler, Beinahe-Treffer, Bestätigung mit Ton
    - Ergebnis = gespeicherte Ziehung
  - **Items:**
    - Tresor mit allen Gegenständen als Silhouetten im Licht ihrer Kategorie
    - Enthüllung immer: Silhouette → Licht → Name → Fähigkeit → kurze Erklärung
  - **Skript kürzer und direkter:**
    - Hook „Du bist in einem Labor gefangen …“
    - Monster mit Drohsatz („Du hast wirklich Pech.“)
    - Item, Ereignisse, A/B mit echten Folgen
    - Cliffhanger „… eine zweite offene Kammer gemeldet.“
  - **Ehrlich bleiben:**
    - 17 Monster sind eingefärbte Silhouetten.
    - Kein 3D.
    - Länge über 70 s offen nennen.
- `[FB]` **HAUPTFIGUR = THE OUTCAST (ab 17.12.2026, ersetzt den Sleepwalker vollständig, Gesicht der Marke):**
  - **Eine zentrale Definition:** Zeichnung nur in `videos/_serie/outcast.py`, Kanon-Text in `universe.HERO`, Prüfung in `lastnight/test_hero.py`.
    - Verbindliche Vorlage: `_serie/outcast_reference.png` (Front, Seite, Rücken, Ganzkörper, Gesicht, Farben) und `outcast_expressions.png`.
    - Neu erzeugen mit `python3 videos/_serie/outcast_sheet.py`.
    - Jede Szene benutzt `K.hero_at()`. Keine zweite Zeichnung der Figur.
  - **Aussehen (nie ändern):**
    - junger Mann, schlank, natürliche Proportionen
    - blasse Haut, zerzauste schwarze Haare mit Strähnen im Gesicht (lange Strähne über seinem linken Auge)
    - müde, dunkle Augen
    - **dunkelrote Kapuzenjacke (#7c1820), Kapuze meist auf**, schwarzes Shirt, dunkle Hose, schwarze Schuhe, keine Accessoires
    - **Narbe senkrecht durch seine RECHTE Braue** (Bild links, zwei Querstriche)
    - Keine anderen Frisuren, Augenfarben, Gesichtsformen, Kleidung oder Proportionen und kein Stilwechsel (dunkle 2D-Illustration, feine Kontur, Zellschatten).
  - **Verhalten:** ruhig, beobachtend, misstrauisch. Er schreit nicht und gerät nicht ständig in Panik: erst verstehen (`K.look_around`, `K.inspect`), dann handeln.
  - **Ausdrücke:** neutral, suspicious, focused, shock, fear, angry, determined, exhausted (plus unsure/closed/relief). Subtil halten.
  - **Bewegungs-Set** in `kit.py`:
    - `walk` (auch rennen), `look_around`, `back_away`, `startle`, `hide`/`peek`/`stand_up`
    - `inspect`, `reach` (Tür; deg > 0 = vom Körper weg), `turn_around` (Rückansicht im selben Rig), `relief`
    - Haare, Kapuzenrand und Kordeln bewegen sich automatisch leicht mit.
    - Lange Beine: kleine Schrittwinkel (sonst Spagat).
  - **Gegenstände in der Hand:** klein (`K.HELD`, ca. 0,16). Der POV-Arm ist der rote Ärmel mit blasser Hand (`K.hand_from_bottom`).
  - **Vergangenheit:** pro Folge genau EIN kleiner Hinweis aus `universe.HERO["past_clues"]`. Nie alles auf einmal, die Auflösung erst in Staffel 2. Folge 1: Der Notausgang erkennt ihn („WILLKOMMEN ZURÜCK“).
  - **Ehrlich bleiben:** Ein Referenzbild kam mit dem Auftrag nicht an. Die Figur ist aus der Textbeschreibung gebaut. Kommt das Bild, gleiche `outcast.py` daran ab und erzeuge die Blätter neu.
- `[FB]` **NEUER VIDEOANFANG + ZUFALLS-ROULETTES (gilt ab 17.12.2026, hat Vorrang vor allen Reihenfolge- und Menü-Regeln darunter):**
  - **Reihenfolge, fest:**
    1. Sofortige Horror-Hook.
    2. Monster-Roulette über die gesamte Datenbank.
    3. Zufälliges Monster.
    4. Anzeige der Besonderheit.
    5. Item-Roulette über die gesamte Datenbank.
    6. Zufälliges Item.
    7. Anzeige der Funktion.
    8. Das Monster bricht aus.
    9. Die Überlebensgeschichte.

    Sonst gibt es **keine** Auswahl in der Folge. `story.intro_beats()` liefert genau diese Beats. `test_story` und `test_draw` prüfen das.
  - ~~**Hook ab Bild 1:** extreme Nahaufnahme eines unbekannten Monsters im Dunkeln (Augen, Zähne), schnelle Kamerafahrt, harter Sound. Dazu „EIN MONSTER IST AUSGEBROCHEN.“ und als Glitch mit Zoom „DU HAST KEINE CHANCE.“. **Kein** Labor-Gang, keine weißen Lichter und kein 03:17-Intro mehr vorweg.~~ (abgelöst durch KONZEPT 2.0: Alarmgang + Zellentür)
  - **Monster-Roulette** (`videos/_serie/roulette.py`, `R.reel`; **abgelöst durch `containment.wall`, KONZEPT 2.0**):
    - Karten **aller** Monster der Datenbank mit ID, Kategorie, Silhouette, Name und Bedrohung, dazu im Hintergrund wechselnde Nahaufnahmen.
    - Tempo: schnell → langsam → **abrupter** Stopp (Kurve wird bei 90 % abgeschnitten), mit Kippen und Perspektivwechsel.
    - Ein Tick bei jeder Karte. Zeige „N SUBJECTS IN DATABASE“.
    - Danach die Karte „SUBJECT SELECTED“ (SUBJECT, ID, CLASS, ABILITY, SPECIAL TRAIT, STATUS: UNKNOWN, THREAT, WEAKNESS, LAST SEEN 03:17) und die Besonderheit sichtbar animiert.
  - **Item-Roulette:**
    - Gleich aufgebaut, in Grün, über **alle** Items.
    - Englische Kartentexte aus `items.json` (`name_en`, `ability_tag`).
    - Danach „ITEM SELECTED: <NAME>“ und „SPECIAL ABILITY: …“.
  - **Echter Zufall** (`videos/_serie/lastnight/draw.py`):
    - Vor dem Bauen einer neuen Folge `python3 draw.py --episode N --state <ordner>/episode.json` ausführen.
    - Ziehung mit `secrets.SystemRandom` aus dem **dynamischen** Pool: neue Einträge in der Datenbank sind automatisch dabei.
    - Monster und Item werden **unabhängig** gezogen. Das Ergebnis wird einmal atomar in `save/draws.json` gespeichert und nie neu berechnet; ein Reload ändert nichts.
    - Bereits gezogene Monster und Items werden gemieden, bis der Pool leer ist.
    - Die Rolle ist aus `reel_seed` deterministisch und landet immer auf dem gespeicherten Ergebnis.
    - `build.py` bricht ab, wenn `episode.json` nicht zur Ziehung passt (`check_state`). Gezeigt = erzählt.
  - **Item passt nicht zwingend zum Monster:**
    - Die Geschichte gibt jedem Item eine sinnvolle Rolle (`story.item_role`): Verknüpfung → Memory-Enthüllung → `item_default` → Kategorie.
    - Die Lösung kommt immer über die Umgebung (`db/plot.json`: Lockruf, Schwächen-Hinweis und Gegen-Einsatz je Monster). So ist jede Kombination lösbar.
    - `test_draw.EveryCombination` prüft alle 26 × 28 × 2 Fälle.
  - **Labor nur als Übergang:** Warnung, Kuppel bricht, roter Alarm, Lauf zur Ausgangstür (ca. 8 s), dann sofort der Wald.
  - **Ehrlichkeit:**
    - Folge 1 ist als `festgelegt` gespeichert (vor dem Zufallssystem produziert); das steht so in `draws.json`.
    - Kombinationen ohne Sprechertext und Zeichnungen haben nur einen Beat-Plan und gelten **nicht** als produziertes Video.
    - Monster ohne eigene Zeichnung erscheinen im Roulette als Silhouette (`_serie/glyphs.py`).
- `[FB]` **(abgelöst durch NEUER VIDEOANFANG oben)** Alte Reihenfolge: dunkler Gang mit 03:17 → rote Lichter „EIN MONSTER BRICHT AUS.“ → „DU KANNST JETZT SCHON AUFGEBEN.“ → **CHOOSE YOUR MONSTER** (Kamera-Swipe durch 4 Kuppeln wie ein Spielmenü) → Ausbruch **des gewählten** Monsters → Flucht durch den Notausgang → **CHOOSE YOUR ITEM** → Überleben. Die Monster-Wahl kommt also **vor** dem Ausbruch.
- `[FB]` **Das Labor ist nur der Start.** Die Hauptwelt ist ein dunkler, abgelegener Wald mit **fester Weltkarte** (13 Orte in `universe.LOCATIONS`/`PATHS`): Nebelwald, Waldstraße, Rangerhaus, Hütte, umgestürzter Baum, See mit Steg, Beobachtungsturm, Tankstelle, Forschungskomplex, unterirdischer Zugang, ZONE 03:17. Wege nur entlang der Karte. Minikarte im HUD zeigt den Ort.
- `[FB]` **Genau zwei Auswahlen, jede einmal,** als fester Folgen-Zustand in `episode.json` (`EpisodeState`, zweites Setzen = `SelectionLocked`). Nie neu fragen. Das gewählte Monster jagt die ganze Folge, und das Item wird **aktiv** eingesetzt (mehrfach, mit sichtbarer Wirkung auf die Handlung).
- `[FB]` **Monster-Nummern:** 001 SMILER (Kameras), 002 ANTLER (hört alles), 003 FACELESS (Stimmen), 004 CRAWLER (Engstellen). Jedes hat eine feste Schwäche, die **in der Geschichte entdeckt** wird. Die Lösung passt zur Fähigkeit.
- `[FB]` **Items:** TASCHENLAMPE, DEFEKTER SPIEGEL, SCHLÜSSELMODUL, ORTUNGSGERÄT (je mit Funktion und Karten-Tag in `universe.ITEMS`).
- `[FB]` **Der Held hält das Item erst NACH der Item-Wahl** (`hero(..., item=False)` in allen Szenen davor). Auf Probebildern prüfen.
- `[FB]` **Build ist beat-getrieben:** `story.plan_episode(state)` liefert die Beats (Ort, Phase, Hinweis). Jeder Beat braucht einen Baustein `b_<beat_id>()`, sonst Abbruch mit Meldung. Kombinationen ohne Sprechertext und Bausteine werden **nicht** gebaut, sondern dokumentiert.
- `[FB]` **Phasen:** ESCAPE → SURVIVAL → THE SECRET → THE HUNT → FINAL SURVIVAL (Abweichung von der Vorlage begründet in PRODUKTION.md). Die Phase steht im HUD.
- `[FB]` **Eine Entscheidung in der Folge mit echten Folgen; beide Enden aus demselben Build** (`episode.json` / `episode_A.json`):
  - ENDE A: „SURVIVAL STATUS: SUCCESS.“ „DU HAST DIESE NACHT ÜBERLEBT.“ → „ANOTHER SUBJECT IS AWAKE.“
  - ENDE B: „SURVIVAL STATUS: FAILED.“ „DU HAST DIESE NACHT NICHT ÜBERLEBT.“ plus eine **Warum-Zeile**, damit der Zuschauer versteht, warum.
  - Kein Gore.
- `[FB]` **Kommentar-Frage am Ende entscheidet die nächste Folge** (`story.NEXT_QUESTION`). Folge 2 übernimmt sie als Startzustand.
- `[FB]` **Verbundene 03:17-Hinweise** in jeder Folge (Uhr, Logbuch, Graffiti, Karte, Notiz „BEFEHL DR. W.“: Der Ausbruch war kein Unfall).
- `[FB]` **Ehrlichkeit:** Prompts für andere KI-Tools als Prompts kennzeichnen, nie als fertige Animation ausgeben. Keine Zugangsdaten erfinden. Fehlendes in PRODUKTION.md auflisten.
- `[FB]` **Monster-Datenbank und Survival-Inventar** (`videos/_serie/lastnight/database.py` + `db/*.json`, Übersicht `MONSTER-DATENBANK.md` und `MONSTER-INDEX.png`):
  - Für jede neue Folge sind Monster und Gegenstände **nur** aus der Datenbank zu nehmen. Neue Einträge kommen in die JSON-Dateien, getrennt nach Daten, Design-Prompt, Geschichte, Animation und Verknüpfung.
  - Danach `python3 -m unittest test_db test_story` und `python3 db_doc.py` ausführen.
  - Kanon 001–004 nie verändern (nur `extend`). **005 bleibt reserviert.**
  - 8 Monster-Kategorien und 7 Gegenstands-Kategorien. Jede Kategorie hat einen gemeinsamen Look.
  - Jedes Monster braucht alle 12 Pflichtangaben, einen Bild-Prompt mit 10 Teilen im Serien-Stil, 7 Geschichtsantworten mit der Folge der Enthüllung, einen versteckten Hinweis und mindestens 4 hilfreiche Gegenstände mit mindestens 2 Rollen.
  - Jeder Gegenstand braucht Funktion, Einsatz, Nachteil, Sound, Inventar-Animation, eine Umgebungs-Interaktion und mindestens ein Monster, gegen das er hilft. Bloße Deko ist verboten.
  - Fähigkeit, Schwäche und Silhouette dürfen nicht doppelt vorkommen (der Test prüft das). Zwei Monster mit derselben Mechanik werden umgebaut (Beispiel: DEER kopierte wie GUEST → jetzt „kommt näher, solange du still stehst“).
- `[FB]` **(abgelöst durch die Zufalls-Roulettes oben; nur noch Archiv)** Menüs aus der Datenbank:
  - `selection_pool(folge, used)` liefert genau **ein** Monster-Menü mit 4 Monstern aus verschiedenen Kategorien, ohne bereits benutzte.
  - `item_pool(monster)` liefert genau **ein** Item-Menü. Es zeigt nur Gegenstände, die gegen das gewählte Monster helfen, mit gemischten Rollen: nicht jeder besiegt, manche geben nur Info, öffnen Wege oder lenken ab.
  - `EpisodeState` sperrt beide Auswahlen und lehnt unfaire Gegenstände ab.
  - Eine Kombination ohne Beats und Sprechertext wird **nicht** gebaut (`NotImplementedError`), sondern gemeldet.
- `[FB]` **Monster Memory** (`videos/_serie/lastnight/memory.py` + `db/memory.json`, Speicher `save/memory.json`, Übersicht `MONSTER-MEMORY.md`):
  - Jede Akte hat 12 Felder. Jedes Monster hat eine **einzigartige Besonderheit**: kein Tempo, keine Stärke, keine Unsichtbarkeit, nicht gleich der Fähigkeit. `validate()` prüft das.
  - Jede Besonderheit braucht eine **sichtbare Umsetzung** (`trait_show`: Animation, Ton oder Überraschungsszene). Text allein reicht nicht.
  - Im Video:
    1. Nach „GEWÄHLT“ erscheint kurz die Forschungsakte (MONSTER DATABASE, Stand VOR der Folge: SPECIAL TRAIT `???`, WEAKNESS/THREAT LEVEL `UNKNOWN`). Sie schließt glitchend, dann beginnt die Geschichte.
    2. Bei der ersten Begegnung wird die Besonderheit gezeigt (Folge 1: das Gesicht der Mutter drückt sich von innen gegen den Kopf des Faceless, 45,15 s, und noch einmal in „caught“).
    3. Die Endkarte „MONSTER MEMORY UPDATED“ zeigt, was die Folge freigeschaltet hat. FAILED zeigt bei der ÜBERLEBENSSTRATEGIE „NICHT GEBORGEN“.
  - Freischalten geschieht **nur aus dem Verlauf** (Menü, Beats, Gegenstand, Hinweis, Ende), nie zufällig. Memory löst keine zusätzliche Auswahl aus.
  - Jeder Gegenstand enthüllt mindestens ein Feld bei einem Monster (`item_reveals`).
  - GEHEIMNIS gibt es nie beim ersten Kontakt.
  - Nach dem Veröffentlichen einer Folge: `python3 memory.py --record <folge>/episode.json` (kanonischer Weg). Der Speicher wird nur ergänzt, nie überschrieben. Eine abweichende Wahl für eine gespeicherte Folge ist ein Fehler.
  - Zurückkehrende Monster: Die Akte zeigt `RETURNED` und alles bereits Bekannte.
- `[FB]` **Hinweise verteilen:** Pro Monster werden die Antworten über mehrere Folgen (1–16) enthüllt. Ein Hinweis bekommt nur dann „Folge 1“, wenn er im fertigen Video wirklich zu sehen ist.
- `[FB]` **Zeichnungen ehrlich kennzeichnen:** Gezeichnet (cast.py) sind 001–004, STRAWMAN, WHISPER, PALE GIRL und `[neu, Folge 2]` THE UNDERNEATH (011; im Roulette weiter Silhouette, weil die Ruhepose nur ein Schlitz ist). Dazu `[neu, Folge 3]` THE BRANCH HOUNDS (008) und `[neu, Folge 4]` THE STATIC (012). Alle anderen haben nur einen Prompt. Ein Monster ohne Zeichnung muss vor seinem ersten Einsatz in cast.py gezeichnet werden (Serien-Stil, Design-Prompt aus `designs.json`).
- `[FB]` **Lieferumfang PRODUKTION.md:** alle 33 Punkte (Geschichte, Skript mit Zeiten, Szenenablauf, Texte, Dialoge, Hinweise, Kommentarfragen, beide Enden, Monster, Held, Wald, Weltkarte als PNG, Orte, Kontinuität, Prompts, Kamera, SFX, Übergänge, Auswahl-Logik, Entscheidungen, Konsequenzen, Überlebens-/Scheiterbedingungen, Testprotokoll).

### `[FB]` Serie THE LAST NIGHT – 03:17 AM (ab Video 04 = Folge 1, verbindlich)
Universum, Monster-Akten, Staffelplan und Rätsel stehen in `serie-bibel.md` (Abschnitt THE LAST NIGHT). Vorlage: `videos/04_lastnight_e01/` (build.py, mix.py, PRODUKTION.md).
- `[FB]` **Grundidee nie verändern, nur weiterentwickeln.** Geheimes Untergrund-Labor, nummerierte Glaskuppeln (Nummer, Name, Gefahrenstufe, Fähigkeit), rote Warnlichter, Kameras, Monitore, Türen.
- `[FB]` **(abgelöst durch THE OUTCAST, siehe oben)** ~~Held immer THE SLEEPWALKER~~
- `[FB]` **Fester Ablauf (Richtzeiten, flexibel), 55–70 s:**
  - 0–3 s: „EIN MONSTER BRICHT AUS.“, weiß mit roten Hervorhebungen, **nicht zu groß** (ca. 80 px).
  - 3–9 s: Swipe durch die Kuppeln, nie die erste ausbrechen lassen.
  - Ausbruch: Kopfdrehung, Augen glühen, Risse, Flackern, **Warnsignal** („WARNUNG · KUPPEL 00X · EINDÄMMUNG VERLETZT“ + Alarm + Rotlicht), Zoom, stilisiertes Zerspringen, Monster tritt aus dem Rauch.
  - **Direkt danach „DU KANNST JETZT SCHON AUFGEBEN.“**: langsamer Zoom aufs Monstergesicht, glühende Augen, dunklerer Hintergrund, Glitch-Text mit Wackeln (RGB-Versatz), tiefer Bass, ca. 2–3 s.
  - Monster-Auswahl: 4 Kuppeln mit ID, roter Rahmen, Lichteffekt, Bestätigung groß in der Mitte.
  - Gegenstand-Auswahl **als eigene Szene**: Monster bleibt groß, Kamera fährt zurück, Reihe kommt von unten, **Swipe durch die 4 Gegenstände**, Auswahl + Bestätigung.
  - Story mit Cliffhanger, kein Gore.
  - Monster-Akte (getippt).
  - Abstimmung „WELCHES MONSTER SOLL ALS NÄCHSTES AUSBRECHEN?“.
- `[FB]` **Beide Wahlen müssen die Story steuern** (z. B. Spiegel = jeder Blick kostet einen Riss, beim dritten zeigt er die Wahrheit).
- `[FB]` **Jede Folge: mindestens ein versteckter Hinweis + 03:17 sichtbar** (Monitore, Code, Uhr im HUD steht still). Pflicht-Rätsel: leere Kuppel 003.
- `[FB]` **Zuschauer entscheiden mit:** Abstimmung über das nächste Monster; das meistgenannte bricht in der nächsten Folge aus.
- `[FB]` **Lieferumfang pro Folge** (PRODUKTION.md): Skript, Szenenplan mit Zeiten, Monster-Designs, Gegenstände, exakte Texte, Sprecher, Animationen, Kamera, SFX, Übergänge, versteckter Hinweis, Cliffhanger, Kommentarfrage, Prompts pro Szene, Kontinuität.

### Video 03 (Vorgänger-Format, weiter gültig wo oben nichts anderes steht)

**Verbindlich ab Video 03 (ersetzt die Roulette-Halle unten):** Ablauf, Figuren und Gegenstände stehen in **`serie-bibel.md`**, vor jedem Video lesen.
- `[FB]` **Intro „EIN MONSTER BRICHT AUS.“ (ab Video 03 v2, 6–9 s, ersetzt den alten 2-s-Hook):** Satz steht ab Bild 1 groß oben (weiß/rot) und wird gesprochen.
  Dunkle Halle mit **Glaskuppeln** (transparent, sichtbare Reflexe, Sockel mit rotem Lichtstreifen), in jeder Kuppel ein Monster ganz sichtbar und in Bewegung.
  Die Kamera **swipet horizontal** wie ein Finger durch die Auswahl (Finger-Punkt, Seitenpunkte, Pfeile, Name unter der Kuppel), stoppt kurz bei jeder Kuppel.
  `[FB]` **Nie die erste Kuppel ausbrechen lassen:** erst 2–3 Kuppeln normal zeigen, dann beim Weiterswipen **unerwartet** eine Kuppel: Swipe wird zurückgerissen, Riss + tiefer Schlag,
  Licht flackert, Monster dreht den Kopf, Augen glühen auf, Kamera zoomt, mehr Risse, Monster drückt gegen das Glas, Kuppel zerspringt (stilisierte Splitter, Blitz, Rauch, nicht grafisch),
  Monster tritt aus dem Rauch, Stempel „AUSGEBROCHEN“. Danach erst Auswahlrunde 1 („Du hast zehn Sekunden. Wähle dein Monster.“).
- Zwei getrennte Auswahlszenen, gleich hochwertig animiert: Runde 1 Monster (`[FB]` alle 6 Kuppeln im 3×2-Raster, die ausgebrochene Kuppel ist zerbrochen, roter Rahmen + Lichtschein, Tick-Sound, großes Infofeld mit Fähigkeit), Bestätigung (Monster groß in der Mitte, Name, Stempel), Runde 2 Waffe (eigene Szene, Reihe fährt von unten rein), Kombination gemeinsam zeigen.
- Sichtbarer 10-Sekunden-Countdown während der Auswahl.
- `[FB]` **Nur die 6 festen Monster (Nutzer-Designs) und 4 Gegenstände** aus `videos/_serie/cast.py`. Keine Zombies, Vampire, Standard-Geister, keine neuen Designs pro Video. Jedes Monster hat eigene Silhouette, Palette und Bewegung (Bibel).
- Die gewählte Kombination steuert die Geschichte (Regel des Monsters × Mechanik des Gegenstands, Tabelle in der Bibel) und ist die ganze Geschichte sichtbar (HUD links, Zähler rechts, Gegenstand in der Hand).

### Archiv: Roulette-Halle (Videos 01–02, abgelöst)

Der Einstieg ist in allen 3 Referenzen identisch und ist das Wiedererkennungsmerkmal der Serie:

1. **0,0–2,5 s:** Horizontale Kamerafahrt über eine Reihe beleuchteter Zellen/Kapseln in einer Hochsicherheits-Halle (Gelb-Schwarz-Warnstreifen, Spots von oben, Bodenspiegelung). In jeder Zelle eine Kreatur mit Namensschild und Gefahrenstufe („THREAT: EXTREME“, „SEVERE“, „HIGH“). Eine Zelle ist „EMPTY“ / „JUST A DREAM“ mit einem schlafenden Wesen: das ist der Hoffnungsschimmer, dass heute nichts passiert.
2. Die Fahrt **bremst ab wie ein Glücksrad**, kurz vorbeiziehen am „sicheren“ Feld, dann bleibt sie auf der Kreatur des Tages stehen.
3. **2,5–3,9 s:** Spot geht an, Kamera zoomt auf die Zelle, großer roter Name + weiße Unterzeile unten („TEKE TEKE – JAPANESE URBAN LEGEND“, „AKA MANTO – THE RED CLOAK“, „EL SILBÓN – THE WHISTLER“).
4. **Dauerhafte Kopfzeile** im Intro: Serientitel (weiß + rot) und kleine Frage darunter („WHO IS IT TONIGHT?“).
5. **Ab 3,9 s:** Harter Schnitt/Abblende in die Geschichte, erster Satz immer **„Du wachst … auf“**.

`[FB]` **Verlängertes Intro (8 s):** 0–1,5 s Titel + Halle; 1,5–4,5 s Glücksrad fährt an 8–10 Zellen vorbei (Monster gut erkennbar, Namensschilder lesbar); 4,5–5,6 s fast-Stopp auf „LEER – NUR EIN TRAUM“ (Täuschung); 5,6–6,3 s rutscht eine Zelle weiter auf die Kreatur; 6,3 s Spot + Boom; 6,6–8 s Name groß in Rot, Unterzeile; ab 8 s Geschichte.

Warum es funktioniert: Der Zuschauer erkennt die Serie in 1 Sekunde, das Glücksrad erzeugt sofort Neugier („wer ist es heute?“), und die Kreatur ist **gezeigt, aber noch nicht erklärt**, sodass man bis zum Auftauchen dranbleibt.

`[FB]` Optik so nah wie möglich am Original (Halle, Zellen, Warnstreifen, Spots, Namenskarte, flacher 2D-Stil, Strichfigur, HUD), nur Namen/Figur/Logo eigen.

Festgelegt mit Video 02: Serientitel `[FB]` deutsch **„GRUSEL ZIEHUNG“** (weiß + rot), Unterzeile „WER HOLT DICH HEUTE NACHT?“. Gefahrenstufen „GEFAHR: EXTREM / HOCH / SCHWER“, leere Zelle „LEER – NUR EIN TRAUM“. Erzählsprache Deutsch `[FB]`.

`[FB]` **Monster-Auswahl im Roulette: Figuren aus Horrorfilmen und -spielen**, aber rechtlich sicher:
- Erlaubt: gemeinfreie Filmfiguren (z. B. Graf Orlok aus *Nosferatu* 1922), Folklore/Urban Legends (Krampus, Hachishakusama, Kuchisake-onna, Wendigo …) und **eigene Archetypen** im Geist bekannter Figuren: „DER CLOWN“ (grüne Haare, lila-schwarz gestreift, gelbe Halskrause), „DIE NONNE“ (dämonisch, rote Augen), „DIE OMA“ (Nachthemd, Brille, Nudelholz).
- Verboten: geschützte Figuren 1:1 oder erkennbar nachgebaut (Pennywise, Valak/The Nun, Granny, Freddy, Chucky, Five-Nights-Figuren …). Auf einem monetarisierten Account drohen Copyright-Strikes und Verlust der Creator Rewards. Merkmale, an denen man das Original eindeutig erkennt (orange Haare + silberner Anzug + Ballon, gelbe Augen der Nonne usw.), weglassen.
- Figuren in `art.py` zeichnen, mit Schattierung und leuchtenden Augen (Klasse `glow`).
- `[FB]` **Jedes Monster bekommt einen gruseligen deutschen Namen** (nicht den Filmnamen, nicht „DIE OMA“), kurz genug für Schild und LED-Anzeige (≤ 16 Zeichen). Aktuelle Namen: DER BLUTGRAF, GRINSEFRATZE, SCHWESTER QUAL, OMA KNOCHENBRECH, DER KETTENBOCK, DIE LANGE FRAU, DIE SCHLITZFRAU. Der Legenden-Name darf in die Unterzeile („KUCHISAKE-ONNA · SIE FRAGT NUR EINMAL“).
- `[FB]` **Monster gruselig und lebendig animieren, nie still:** Kopf als eigene Gruppe (`hd`, Drehpunkt am Hals in `art.PIVOT`) mit langsamen Neigungen, unterbrochen von ruckartigen „kaputte-Puppe“-Zuckern; Atmen; ein typisches Extra-Teil (`fx`): Krallen beugen sich, Nudelholz hebt sich zum Schlag, Zunge peitscht; die Nonne schwebt; Zellenlicht flackert. In der Geschichte: Kopf neigt sich ruckartig, Pupillen springen, langsames Blinzeln, das Gesicht atmet, das Schlitzlächeln zieht sich in die Breite. Neigungen ≤ 15°, sonst sieht es kaputt statt gruselig aus.

`[FB]` **Intro-Animation (Pflicht-Ablauf, 8 s):** Hallenlichter klacken nacheinander an (0–0,5 s) → Titel knallt mit Wackler rein → LED-Anzeige oben zeigt live den Namen unter dem Zeiger → Glücksrad mit horizontaler Bewegungsunschärfe, Zeiger tickt bei jeder Zelle, rote Rundumleuchten drehen sich, Kreaturen atmen/wippen, Augen pulsieren → grüner Blitz + „NUR EIN TRAUM?“ beim Fast-Stopp auf LEER → roter Glitch, Rad rutscht eine Zelle weiter → Boom: Weißblitz, Spot, Kamerawackler, Kreatur springt nach vorn, Name knallt mit Wackler rein.

`[FB]` **Spielfigur nach der Animations-Vorgabe des Nutzers (ersetzt grauen Hoodie und halbrealistische Figur):** großer runder weißer Kopf, kleine schwarze ovale Augen, sehr einfacher Mund, kleine Brauen, **blaue Kleidung mit hellen senkrechten Streifen, dunkelblaue Kopfbedeckung**, schwarze Kugelhände, schwarze Strichbeine, dicke schwarze Konturen. In jeder Szene exakt gleich (ein einziges Rig `film.hero`, auch für Nahaufnahmen, nur skaliert). Hinweis: Damit ähnelt die Figur der des Referenz-Accounts stark; der Nutzer hat das so gewünscht. Eigenständigkeit kommt über Serientitel, Halle, Monster und Geschichten.

Eigene Marke (Pflicht): Serientitel, Halle, Figur und Logo selbst gestalten. **Nicht** den Namen „Nightmare Roulette“, die Figur oder das Layout des Referenz-Accounts 1:1 übernehmen, sonst drohen Reupload-/Originalitätsprobleme und keine Rewards. Struktur übernehmen, Look eigen.

## 3. Erzählperspektive und Skript

- **Zweite Person, Präsens:** „You wake up in long grass.“ Der Zuschauer ist die Figur.
- **Sehr kurze Sätze**, oft Satzfragmente: „One window lit.“ „Just grass.“ „You run.“ Zählen und Einwortsätze bauen Takt: „One.“ … „Nine.“ … „Fifteen.“
- Sprechtempo ruhig und gleichmäßig, ca. **2–2,5 Wörter/s**, tiefe, ruhige Erzählerstimme (Flüstertonlage, nie hektisch). Ein Video ≈ 350–450 Wörter.
- Jede Geschichte folgt dem Schema **Ort → Regel → Bruch der Ruhe → Eskalation → Begegnung**:
  1. **Aufwachen an einem alltäglichen, leeren Ort** (Feld bei Nacht, Schultoilette nach Schulschluss, Bahnsteig kurz nach Mitternacht). Sofort 1 konkretes Problem: Licht kommt nicht näher, Handy 4 %, alle sind weg.
  2. **Die Warnung/Regel** wird früh (ca. 10–30 % der Laufzeit) gefunden, eingeritzt oder geschrieben, mit Detail, das halb unlesbar ist: „When he sounds far …“ (Rest abgewetzt), „When he asks, don't pick a colour“, „If you hear tapping, don't run. She asks one question. Answer it.“ → Der Zuschauer kennt die Regel und wartet darauf, dass sie gebraucht wird.
  3. **Kleine Anomalien**, die man noch wegerklären kann: Geräusch, „a fox probably“, Schritte, etwas wird gezogen.
  4. **Eskalation in Stufen**, jede Stufe näher/lauter/schneller: Geräusch hält Schritt, Tür kracht, Klopfen wird schneller („It's getting faster“), Akku 4 % → 3 %.
  5. **Fehlentscheidung oder Zwang:** „You run.“ / „You don't stop.“ / „Your legs give …“ – die Figur bricht die Regel oder kann sie nicht einhalten.
  6. **Begegnung + Pointe:** Die Regel kehrt zurück und wird erst jetzt ganz verstanden (Teil-Wahrheit von Schritt 2 wird aufgelöst: „When he sounds far … he's close.“). Kreatur wird voll gezeigt.
- Folklore-Details der Kreatur in die Handlung einbauen (Teke Teke: Oberkörper, Ellbogen, Schuluniform, „my legs?“; Aka Manto: Toilette, rotes/blaues Papier; El Silbón: Pfeifen, Knochensack, Zählen). Kein Lexikon-Vortrag, nur über Handlung.
- **Ein Satz endet oft im nächsten Schnitt** („Then …“ / „And up …“ / „Into the trees.“): Satzbrüche über Schnitte hinweg ziehen weiter.

## 4. Untertitel (Text auf dem Bild)

- `[FB]` **KAMMERWELT: max. 4 Wörter pro Einblendung, ein farbiges Schlüsselwort nach Farbsystem** (hat Vorrang). `[FB]` **Ganze Sinneinheiten statt Einzelwörter** (ab Video 03): ein kurzer Satz pro Einblendung, längere Sätze (>5 Wörter) in zwei Hälften, einzelne Wörter nur, wenn sie allein Sinn ergeben („STILLE.“), zwei Ein-Wort-Sätze zusammen („GROSS. DÜNN.“). Groß (76 px), weiß, **max. 2 Schlüsselwörter rot**, das gerade gesprochene Wort ploppt kurz auf. Position y ≈ 1215–1400, max. 820 px breit. ~~1–4 Wörter pro Einblendung~~, wechselt synchron zur Stimme. `[FB]` **Jedes Wort erscheint genau in dem Moment, in dem es gesprochen wird** (Wort-Zeitstempel aus der Transkription der fertigen Stimme, keine Umrechnung). Regie-Tags in eckigen Klammern (z. B. „[flüsternd]“) gehören nie in die Untertitel. Ganzer Text in GROSSBUCHSTABEN, fett, serifenlos, weiß mit dünnem schwarzem Rand/Schatten.
- `[FB]` **Schlüsselwort-Farben nach Bedeutung (ab 18.12.2026):** GEFAHR **rot**, ÜBERLEBEN **grün**, UNBEKANNT **violett**, WARNUNG **orange** (`CAP_COL` in build.py, max. 2 farbige Wörter pro Einblendung). Wo der Satz schon groß im Bild steht (Hook, Scanner, Tresor-Frage, Endkarten), keine Untertitel.
- Position: unteres Drittel, mittig, ca. 75–80 % Bildhöhe. Nie verdeckt von TikTok-UI (rechte Spalte frei lassen).
- **1 Schlüsselwort pro Einblendung in Rot** (Gefahr, Ort, Sinneseindruck): „OLD **FENCE** POST“, „ONE **WINDOW LIT**“, „**RED** PAPER“, „HER **ELBOWS**“. Farbe passend zum Inhalt ist erlaubt („OR **BLUE** PAPER?“ in Blau).
- Zitate/gelesene Schrift in Anführungszeichen: „"TAPPING DON'T RUN"“.
- Auslassungspunkte bei Cliff-Sätzen: „THEN…“, „THE DOOR…“.

## 5. Bildsprache

`[FB]` **Verbindliche Animations-Vorgabe des Nutzers: `animation-prompt.md` (wörtlich gespeichert). Vor jedem Video lesen.** Kurzfassung und Umsetzung im Code (`film.py` Zeichnungen, Helfer in `build.py`):
- **Cutout-/Puppet-Animation:** Figuren aus Teilen mit Drehpunkten (`HERO_PIVOT`, `MON_PIVOT`). Hauptfigur: `walk()` (abwechselnde Beine, Armschwung, `steps(4)` für den leicht ruckartigen Handmade-Look), `look()` Kopfdrehung (Gesicht rutscht seitlich), `lean()` nach vorn bei Angst, `tremble()` Zittern, `expr()` Ausdrücke (neutral, unsure, fear mit Schweißtropfen, shock, closed, relief), automatisches Atmen, Kopfwiegen und Blinzeln in jeder Szene.
- **Monster:** extrem groß und dünn (fast doppelt so groß wie die Figur), sehr lange Beine und Arme, langer dunkler Mantel, breiter dunkler Hut, blasses maskenhaftes Gesicht, tiefschwarze Augenhöhlen. `mon_walk()` sehr langsam, extrem lange Schritte, Beine unabhängig vom Oberkörper; `mon_turn()` langsames Kopfneigen; unnatürlich langes Stillstehen. Zuerst nur Teile (Beine, Silhouette), dann Schwenk am Körper hoch, ganz erst am Ende.
- **Welt in Ebenen (2.5D-Parallax):** `F.world()`: Himmel mit Sternen und Mond / Wald-Silhouette mit Häusern und warmen Fenstern / Feld, Zaun mit Drähten, hohe Bäume, Straße, Laterne, Haltestelle / Vordergrund-Gras und Äste. `parallax()` bewegt jede Ebene unterschiedlich schnell (0,08 / 0,3 / 0,65 / 1,45). Gras wiegt sich immer (Klasse `gr`).
- **Kamera:** Weitwinkel mit Zoom-out (Figur klein und verloren), seitliche Kamerafahrten mit Parallax, langsamer Zoom auf Objekte/Monster, Nahaufnahmen, Perspektivwechsel Figur / Umgebung / Monster. Ruhig, kontrolliert.
- **Übergänge:** Baumstamm fährt durchs Bild (`wipe()`), kurze dunkle Übergänge (`dip()`), Zoom-Übergang (Zoom auf das Glas, Schnitt auf die Nahaufnahme), Schnitte auf Nahaufnahmen. Keine PowerPoint-Übergänge.
- **Nie ein Standbild:** in jeder Szene bewegen sich Kamera, Gras, Figur oder Monster.

- **Stil:** Flache 2D/2,5D-Vektor-Animation, einfache Low-Poly-Räume, keine Realbilder. Szenen in **First-Person-Kamera** (POV-Blick durch Gang/Feld) im Wechsel mit der **Spielfigur** (simple Strichfigur, runder Kopf, Mütze, gestreifter Pyjama).
- **Figur:** 3–4 Ausdrücke reichen: neutral, besorgt mit Schweißtropfen, Schock (Mund offen, Hand vorm Mund), Erleichterung. Nahaufnahme des Gesichts bei jeder Gefühlswende. Eigene Figur entwerfen (Abschnitt 2).
- **Farbe pro Geschichte = eine Hauptfarbe:** Nachtfeld: Dunkelblau/Grün; Toilette: kaltes Blau/Türkis; Bahnsteig: Ziegelrot/Schwarz mit Gelb. Rot ist reserviert für Gefahr (Kreatur, Akku, Schlüsselwörter).
- **Licht:** Kleine Lichtquelle in viel Dunkel (Mond, ein Fenster, Neonröhre, Notausgang-Schild). Vignette. Beim Höhepunkt rotes Glühen hinter der Kreatur.
- **HUD-Elemente für Spannung** (pro Geschichte eines): Kopfzeile oben links mit Ort/Uhrzeit („PLATFORM 2 – 00:41“, „STALL 5 OF 5“), oben rechts ein Zähler, der hochläuft/schrumpft („CHECKED 0/4 → 4/4“, Akku 4 % → 3 %), Überwachungskamera-Einblendung („CAM 2 – TOILETS B“, REC, Timecode). Der Zähler muss sich im Verlauf sichtbar ändern.
- **Kreatur:** Am Anfang nur im Roulette, in der Geschichte **lange nur Teile** zeigen: Schatten, Umhang am Boden, Füße unter der Tür, Hände/Finger, Beine, Silhouette in Kamera. **Ganz** erst im letzten Drittel, frontal, groß, zentriert, symmetrisch.
- **Schriftbilder** (eingeritzte Warnung, Holzwand, Zettel) als eigene bildfüllende Einstellung mit Taschenlampen-Lichtkegel, Text verwittert.

## 6. Tempo und Schnitt

- **Neue Einstellung alle 2–4 s** in ruhigen Passagen, **unter 1 s** in Paniksequenzen (Referenz Toilette: ca. 180 Bildwechsel in 2:37 inkl. HUD/Kamera-Zooms).
- Kein Standbild: jede Einstellung hat leichte Bewegung (langsamer Zoom, Kamerafahrt, Figur atmet, Gras wiegt, Licht flackert).
- Rhythmus wellenförmig: Ruhe (lange Einstellungen, leere Räume) → Spike (schnelle Schnitte, Kamerawackler, Knall) → wieder Ruhe. Mindestens **4–6 Spikes** pro Video, jeder stärker als der vorige.
- Vor einem Spike: 1–2 s leerer Raum/Stille in der Stimme (Atmo läuft weiter), dann der Effekt.
- ~~Schnelle Zooms (Push-In) auf Figurengesicht~~ `[FB]` **Keine Zooms auf die Spielfigur.** Einstellungen mit der Figur: feste Bildgröße, nur eine langsame seitliche Kamerafahrt (Dolly, sine.inOut). Leben kommt aus der Figur selbst: sie atmet, der Kopf neigt sich leicht, sie blinzelt (`act()` in build.py, greift automatisch bei Klasse `hero`). Langsames Heranfahren ist nur noch bei Monstern/Objekten erlaubt.
- `[FB]` **Keine schwarzen Balken mehr** (Vorgabe 17.12., ersetzt die Kinobalken). **Keine übermäßig dunklen Szenen:** Nachthimmel heller (`#0d1430` → `#34436e`), Mondlicht-Schicht, rotes Laternenlicht auf der Figur; ganz schwarz nur als kurzer Effekt (< 0,8 s).
- `[FB]` **Film-Look („als würde man einen Film gucken“):** ~~Kinobalken oben/unten (je 72 px)~~, bewegtes Filmkorn über allem (Kachel `assets/grain.png`, 12× pro Sekunde versetzt), Kamerabewegungen immer weich (sine.inOut statt linear), harte Schnitte wie im Film statt Effekt-Übergängen.

## 7. Sound

- Durchgehender Atmo-Teppich passend zum Ort (Wind/Grillen, Neonbrummen/Tropfen, Gleise/Wind) + leiser Drone.
- Diegetische Schlüsselgeräusche tragen die Geschichte: Pfeifen, Klopfen, Kratzen, Tür-Knall, Schritte. Das Geräusch der Kreatur wird **früh angedeutet** und kommt am Ende laut zurück.
- „Stille als Effekt“: Atmo bricht weg („No crickets.“, „Dies the sound“) kurz vor dem Höhepunkt.
- Hits/Stingers auf Schnitt-Spikes.
- `[FB]` **Ab Video 03:** dunkle Hintergrundmusik (Drone-Loop `music_drone.mp3`) **ca. 18–20 dB unter der Stimme**, in der Auswahl lauter, bei „Stille“ weg. Auswahl-Sounds (Tick pro Rahmen-Sprung, Countdown-Piepen, Landungs-Hit, Stempel, Whoosh bei Szenenwechsel) werden in `mix.py` synthetisch genau auf die Bildzeiten (`assets/ticks.json`) gesetzt. Tiefe Bass-Hits bei wichtigen Momenten.

- `[FB]` **Dynamische Musik (ab 18.12.2026):**
  - Verlauf: dunkler Start → steigt während der Auswahl → Schlag bei der Enthüllung → stärker in Gefahr → zurückgenommen bei Entscheidungen → stark beim Cliffhanger.
  - Unter jeder Sprechzeile automatisch auf 45 %, damit die Stimme nie verdeckt wird (`music_plan()` in build.py, `mix.py`).
  - Labor-Sounds: Brummen, Alarm, Scanner-Sweep pro Strahl (`scan`), Atmen der Kreatur (`breath`), Bestätigungs-Piepton, Item-Aktivierung.

## 8. Spannungsbogen bis zum Ende (Watchtime)

1. **Offene Frage ab Sekunde 1:** Wer ist es heute? → beantwortet, aber: Was macht die Kreatur?
2. **Regel als Versprechen:** Sobald die Warnung gelesen ist, wartet der Zuschauer auf den Moment, in dem sie zählt. Halb lesbare Regel = zweite offene Frage.
3. **Sichtbarer Countdown/Zähler** (Akku, Kabinen gecheckt, Zählen der Schritte), damit der Zuschauer spürt, dass es auf ein Ende zuläuft.
4. **Falsche Entwarnung** etwa bei 60–75 %: „You breathe out.“, „Fresh air.“, „Just grass.“ → direkt danach die stärkste Eskalation.
5. **Kreatur voll zeigen erst in den letzten 10–20 %.**
6. `[FB]` **Ende = Cliffhanger, danach CTA (ab Video 03):** nach dem letzten Bild der Kreatur 5–6 s Aufforderung: Frage „WELCHE KOMBINATION HÄTTE DIE BESTEN ÜBERLEBENSCHANCEN?“, alle Monster und Gegenstände zur Auswahl, Kasten „SCHREIB DEINE MONSTER-WAFFEN-KOMBI IN DIE KOMMENTARE“; die Stimme fragt natürlich („Welche Kombination hätte dich gerettet? Schreib sie in die Kommentare.“), keine Werbe-Sprache.
   Alt: **Ende = Cliffhanger, kein Abschluss:** Das Video endet im Moment der Begegnung, bevor man erfährt, ob „du“ überlebst. Letzte Zeile ist oft die Frage der Kreatur oder eine Feststellung („Red paper … or blue paper?“, „They twitch.“, „Told me …“). Danach sofort Ende, kein Outro, kein „Folge für Teil 2“-Gerede in der Geschichte.
7. Die Schluss-Frage ist zugleich **Kommentar-Köder**: Zuschauer schreiben ihre Antwort („blue!“), das treibt Kommentare.

## 8b. Produktion (Werkzeugkette, erprobt mit Video 02)

`[FB]` **Ab Video 03 ist `videos/03_hollow_laterne/` die Vorlage:** `build.py` (Auswahlrunden, Geschichte, HUD, CTA), `mix.py` (Ton), Serien-Cast aus `videos/_serie/`.
- Eine einzige Sprachaufnahme für alles (Hook, Namen, Geschichte, CTA), `generations_count` 1. Die Wortzeiten kommen direkt mit der Aufnahme. In `SEGS` wird sie in Blöcke geschnitten und im Film platziert; Story-Zeiten im Code als Take-Zeit `S(t)`.
- Spannungsbogen der Geschichte: Einstieg → Umgebung → erste Begegnung → Monster kommt näher → Wendepunkt (Regel verstanden) → Höhepunkt → Cliffhanger; keine Wiederholungen, jede Einstellung neue Information.

- **Vorlage:** `videos/02_kuchisake/` kopieren. `build.py` erzeugt `index.html` (HyperFrames): Szenen als Inline-SVG, Bewegung per GSAP, alle Zeiten aus `assets/words.json`. `mix.sh` mischt den Ton mit FFmpeg.
- **Blender wird nicht gebraucht:** Der Stil ist flach 2D, SVG in HyperFrames reicht und ist schneller zu ändern. Blender nur, wenn echte 3D-Kamerafahrten durch Räume gewünscht sind.
- **Stimme:** ElevenLabs `eleven_v4`, deutsche Stimme „Viktor – Audiobook Narrator“ (voice_id `UWIS1FSyElVr3TaO2JYD`, tief, Thriller). Erste Zeile mit `[ruhig, leise, langsame Horror-Erzählung]`, letzte Zeile der Kreatur mit `[flüsternd]`. ~165 deutsche Wörter ≈ 75–80 s. (Englische Fassung: „Mike/Stillwater“, `PovLkSo8643uWB3D1H0S`.)
- **Zeitplan aus der Sprache:** `build.py` richtet alle Szenen an Satzanfängen der Transkription aus (Satz-für-Satz-Zuordnung). Neues Skript daher mit gleicher Satzzahl pro Zeile wie das Vorlage-Skript schreiben oder die Szenenliste neu setzen.
- `[FB]` **Achtung Zeitbasis:** `v()` rechnet nur Zeiten der englischen Vorlage auf den deutschen Take um. Untertitel und alles, was aus `words_de.json` kommt, laufen direkt auf `VO + t`. Bei einem neuen Video ohne englische Vorlage `v()` weglassen.
- **Wortzeiten:** ElevenLabs-Transkription (`eleven_scribe_v1`) des gewählten Takes, Download `words.json`. Untertitel und Schnitte daran ausrichten.
- **Soundeffekte:** ElevenLabs `eleven_text_to_sound_v3`: Atmo-Loop (30 s), Lichtflackern + Klonk, langsame Absätze, Schock-Stinger, Roulette-Ticken + Spot-Boom. Varianten nach Lautstärkeverlauf auswählen.
- **Netz:** cdn.jsdelivr.net ist gesperrt → GSAP und Schriften (Montserrat 800/900, Special Elite) lokal in `assets/` (über npm geholt).
- **Ablauf:** `python3 build.py` → `npx hyperframes check` → `npx hyperframes snapshot --at …` ansehen → `npx hyperframes render -o renders/….mp4`. Warnungen „line_unread“ bei Untertiteln sind gewollt (Genre-Tempo).
- Untertitel bei y ≈ 1250–1330 px, HUD ab y = 150 px (außerhalb der TikTok-Kopfzeile).

- **Sprecher-Blöcke dürfen nicht überlappen** (gelernt in Folge 3): `_segs` endet jeden Block vor dem Start des nächsten. Sonst steht ein Wort doppelt in den Untertiteln („DANN DANN“) und eine Silbe doppelt im Ton.
- **GSAP auf SVG-Gruppen mit `transform`-Attribut:** Nie `x` direkt auf eine Gruppe mit `translate()/scale(-1)` tweenen, denn GSAP rechnet dann im falschen Raum und die Figur verschwindet. Außen eine leere Gruppe tweenen und den Transform innen lassen. Gespiegelte Figuren: Text (Marken, Nummern) zurückspiegeln.
- **Kameraschwenk mit Zoom:** Ein seitlicher Schwenk über 1080 px hinaus zeigt schwarzen Rand. Entweder die Szene breiter zeichnen oder beim Schwenk auf mindestens 1,4 zoomen.
- **SVG-Zahlen mit Vorzeichen (Folge 4):** Nie `q-{sx*8}` schreiben. Bei sx = −1 entsteht `q--8`, der Browser bricht den Pfad ab und Arme fehlen. Immer `q{-sx*8}`. `hyperframes check` meldet das als console_error.
- **Leerlauf-Schleifen überschreiben Einzel-Bewegungen (Folge 4):** `K.loop` ist ein fromTo und rendert sofort. Soll ein Teil (Kopf) gezielt gedreht werden, die Leerlauf-Schleife dafür abschalten (`static_life(..., head=False)`). Einblendungen, die erst bei einem Wort kommen sollen (Funkwellen), in eine äußere Gruppe mit `opacity=0` legen und diese per `at()` einschalten.
- **Letztes Wort eines Sprecher-Blocks (Folge 4):** Kommt das Wort im Block mehrfach vor („ein“), mit `"ein@35"` einen Suchstart angeben, sonst endet der Block zu früh.
- **Ton-Mix prüfen:** Nach `amix` immer zuerst `asetpts=N/SR/TB`, dann `atrim` (siehe `mix.py`). Sonst übernimmt ffmpeg den Zeitversatz der ersten Spur, und die Tonspur endet zu früh. In Folge 1 brach Ende A so bei 61 s statt 72 s ab. Danach die Länge von `assets/mix.m4a` mit `ffprobe` gegen die Videolänge prüfen.

## 9. Checkliste vor dem Export

- [ ] Erstes Bild = Alarmgang, kein Blitz/Schwarz; Monster im Hook mit Körpersprache, Identität offen `[FB]`
- [ ] Zufall als Zellenwand/Spindwand: alle Einträge gleichzeitig sichtbar, Seed sichtbar, Treffer = gespeichertes Ergebnis `[FB]`
- [ ] Entscheidung mit Kosten auf beiden Seiten, Wendung vorher gesät `[FB]`
- [ ] Keine Folie > 2,5 s, keine 3 Textkarten hintereinander, Untertitel nicht über dem Helden, kein Regie-Tag `[FB]`
- [ ] Hook in 2 s („DU HAST 10 SEKUNDEN …“), Countdown sichtbar `[FB]`
- [ ] Runde 1 Monster und Runde 2 Waffe als getrennte Szenen, Bestätigung groß in der Mitte, Kombination gemeinsam gezeigt `[FB]`
- [ ] Nur feste Serien-Figuren aus `_serie/cast.py`, identisch in jeder Szene; jedes Monster mit eigener Bewegung `[FB]`
- [ ] Kombination steuert die Geschichte und ist sichtbar (HUD, Gegenstand in der Hand, Zähler) `[FB]`
- [ ] Keine schwarzen Balken, keine zu dunklen Szenen, Wichtiges in sicheren Zonen `[FB]`
- [ ] CTA mit Kommentar-Aufforderung und offener Frage am Ende `[FB]`
- [ ] Musik unter der Stimme, Auswahl-Sounds, Bass-Hits `[FB]`
- [ ] Alles auf Deutsch: Stimme, Untertitel, HUD, Schilder, Handy, Warnung `[FB]`
- [ ] Länge 55–70 s `[FB]`
- [ ] Regel/Warnung bis spätestens 30 % der Laufzeit, Auflösung der Regel am Ende
- [ ] Mindestens 4 Spikes, jeder stärker; falsche Entwarnung vor dem Finale
- [ ] Kreatur erst im letzten Fünftel ganz gezeigt
- [ ] HUD-Zähler ändert sich sichtbar
- [ ] Untertitel als ganze Sinneinheiten, groß, weiß + max. 2 rote Schlüsselwörter, nichts unter der TikTok-UI `[FB]`
- [ ] Keine Stille > 0,8 s, keine Einstellung ohne Bewegung
- [ ] Endet als Cliffhanger mit Frage/Bild der Kreatur
- [ ] Eigener Serientitel und eigene Figur, nichts 1:1 vom Referenz-Account
- [ ] Roulette-Figuren nur gemeinfrei, Folklore oder eigener Archetyp, keine geschützte Film-/Spielfigur `[FB]`
- [ ] Animation erfüllt `animation-prompt.md`: Parallax-Ebenen, Gras bewegt sich, Figur läuft/dreht Kopf/zittert, Monster langsam und erst in Teilen, filmische Übergänge `[FB]`
- [ ] Spielfigur identisch in allen Szenen (blau gestreift, dunkelblaue Mütze) `[FB]`
- [ ] Jedes Monster mit gruseligem Namen, Kopf/Teile bewegen sich (Zucken, Atmen, Extra-Teil) `[FB]`
- [ ] Untertitel-Snapshot gegen Wort-Zeitstempel geprüft: Wort erscheint beim Sprechen, keine Regie-Tags `[FB]`
- [ ] Kein Zoom auf die Spielfigur; Filmkorn drin (keine Balken); Figur atmet/blinzelt `[FB]`
- [ ] Alle `[FB]`-Regeln aus dem Feedback-Log erfüllt

## 10. Feedback-Log

- 2026-12-25 – Feedback zu MONSTER WORLD Folge 1 (3D-HORROR): Stimme klingt zu gequetscht, mehr kurze Pausen zwischen den Sätzen. → `stil-3d-horror.md`, Abschnitt „Stimme und Pausen“: 0,40–0,75 s zwischen allen Sätzen, Bild folgt der Stimme, Stimme nicht in den Begrenzer fahren, Aufnahme auf doppelte Sätze prüfen.
- **2026-12-25 · „ja, produziere mir die komplette folge … Beachte beim zoomen das es nicht zu viel wird setzte das zoomen passend und gezielt ein.“** Stil 3D-HORROR freigegeben. Neue Regel in `stil-3d-horror.md`: Kamera steht oder gleitet seitlich, Heranfahren höchstens zwei- bis dreimal pro Folge und nur mit erzählerischem Grund. Folge 1 komplett neu (`stories/f1_3d.py`).
- **2026-12-24 · Vier Aufträge: Renderzeit senken · Intro/Story/Umgebungen · Handcrafted-Stil nach Bild 3 · Master-Feedback.** Neue Datei `stil-handcrafted.md`, neuer oberster Block in Abschnitt 2. Aufgelöste Widersprüche: Cliffhanger nicht mehr auf der Kammerwand; Auswahl 4–6 s statt ca. 17 s; „flüssig“ geht vor „15–18 Bewegungsbilder“; Heldendesign durch Bild 3 neu freigegeben.
- **2026-12-21 · „KAMMERWELT – ULTIMATE MASTER PRODUCTION PROMPT“ (Feedback zu Folge 1, 3D).** Neuer Block ganz oben in Abschnitt 2. Kern: Auswahl nur als flache 2D-Spieloberfläche, keine 3D-Laborflure; Kamera mit Abstand (automatische Bildgestaltung + Hindernistest); heller; Orte erkennbar; native 1080×1920; Monster-Gedächtnis; QA mit Helligkeit, Bildausschnitt und Kontaktbogen. Folge 1 neu produziert (v2).
- **2026-12-20 · „Mache mir ein komplettes neues Video mit Folge eins und einem neuen Monster“.** 3D-Serie `k3d`, Folge 1 = K-13 THE WIDOW + SANDUHR (echte Ziehung), Cliffhanger K-03 THE HOLLOW SISTER (echt gezogen für Folge 2). Neue Module `widow.py`, `props.py`, `lab.py`. Regeln ergänzt im 3D-Block: Strahltest vor dem Vollrender, harte Teleports, Laufwege gegen Stämme, ehrliche Renderauflösung.
- **2026-12-20 · MASTER PROMPT „AUTOMATISIERTE 3D-HORROR-TIKTOK-PRODUKTION“ + 3 Referenzvideos.** Neuer Block „3D-PRODUKTION – horror_creator“ (Abschnitt 2):
  - Analyse, Architektur, Abhängigkeiten, Kosten und Plan stehen in `horror_creator/ANALYSE.md`.
  - Gebaut und getestet: Figuren-, Animations-, Umgebungs-, Monster- und Kamera-Modul, Story-Pipeline mit Schnitt, Untertiteln und QA.
  - Erste echte 3D-Szene: „Die Hütte“, 15,3 s, kein ganzes Video.
- **2026-12-19 · „benutze am Ende das letzte von der Sehkugel, die dann zeigt, dass im Labor ein Monster ausbricht“** (Folge 2 neu). Neue Regel „Cliffhanger über den Gegenstand“ (FORTLAUFENDE MONSTERWELT):
  - Die letzte Kugel-Ladung zeigt in der Vision, wie das Glas von Kammer 01 bricht. Danach ist die Kugel leer.
  - Dafür gibt es eine kurze neue Viktor-Zeile (1 Take). Sie ersetzt „Aber in Kammer eins hat sich etwas bewegt.“
  - Weltzustand: Kugel `verbraucht`. Folge-3-Konzept angepasst (keine Kugel mehr, Folge 6 ohne „letzte Vision“).

- 2026-12-24 – Auftrag „PROJEKT: MONSTER WORLD – HORROR STORY“ + „Fange mit Folge 1 an“ + „Wähle alles zufällig“ + „Und benutze meinen skill und was du gelernt hast“ → Abschnitt 2, neuer Block MONSTER WORLD (Zeitplan, Story-Memory, Staffel 1, Gegenstands-Roulette, 03:17-Regel, Skriptverbote, 11 Felder).
- 2026-12-24 – Eigene Endkontrolle Folge 1 (kein Nutzer-Feedback): Untertitel lagen im Roulette auf dem großen Bildtext, und die Automatik trennte Sätze falsch („Nur die Uhr am / Turm nicht“). Regel: Steht großer Bildtext unten, sitzt der Untertitel darüber (y 1095). Vor jedem Schnitt `f1_schnitt.py --plan` lesen; Artikel, Präposition und Nomen bleiben zusammen, kein Untertitel endet auf „am“, „im“, „vor“, „von“.
- 2026-12-24 – „Korrigiere die Stimme und die Pausen. Erwähne das die Sanduhr benutz wird.“ (Folge 1) → Regeln Stimme, Pausen und Gegenstand im Block MONSTER WORLD.
- 2026-12-25 – „KOMPLETTE ÄNDERUNG DES ANIMATIONSSTILS“ + Referenzvideo + „PROMPT – MONSTER WORLD EPISODE 1“ → `stil-3d-horror.md`. Kern: Roulette unverändert, danach echte 3D-Animation mit Mimik und Kamerafahrten, deutlich mehr Horror. Für die neue Folge 1: Netze sind ihre Sinne, Sandkörner fallen sichtbar, Kirchturmuhr läuft im Stillstand weiter, Schluss „WER IST IN KAMMER 00? / FORTSETZUNG FOLGT.“ nach drei Klopfzeichen, die Tür bewegt sich leicht.
- 2026-12-24 – Auftrag „CHARACTER REDESIGN – SIMPLE HORROR PROTAGONIST“ mit Referenzbild → neue Hauptfigur `hc/hero_plain.py`, ersetzt alle früheren Figuren; Kameraregeln: er klein, Monster dominiert.
- 2026-12-24 – Auftrag „MONSTER ROULETTE – VIRAL HORROR INTRO“ → 3D-Kamerafahrt durch 20 Kammern ersetzt 2D-Einstieg und Kammerwand.
- 2026-12-19 – „Mache mir folge 2 komplett neu und benutze meinen skill“. Folge 2 nach dem Block FORTLAUFENDE MONSTERWELT neu produziert (`videos/17_kammerwelt_m07_e02_neu/`, v4 bleibt in `15_…`). Ablauf: Drehbuch → Weltzustand (`episodes/m07_e02.json`, R1–R6 grün, 15 Tests OK) → ein Viktor-Take (102 s, 1 Generierung) → Schnitte an gemessenen Atempausen → Bau → Check → Probebilder → Render beider Enden. Inhalt:
  - Hook im Wald direkt nach Folge 1 mit ihren Tränen; Titel auf Bild 1; kein neues Monster davor.
  - 03:17-Labor, Ausbruch Kammer 8.
  - Der Waldboden wölbt sich unter dem Helden.
  - Laborkisten mit „FÜR 005“ (Hinweis auf die Vergangenheit).
  - Inventar-Leiste (Lampe 1, Kugel 2 → 1).
  - Zwei-Monster-Szene: Er jagt ihre Tränen.
  - Kanon: barfuß + Wiegenlied.
  - Ergebniskarte „NACHT 2: ÜBERLEBT. 2 MONSTER SIND JETZT FREI.“
  - Länge SUCCESS 100,5 s, FAILED 90,9 s.

  Neue Regeln oben im Block FORTLAUFENDE MONSTERWELT: Neuproduktion, zwei Monster verbinden, Was-wäre-wenn kennzeichnen.
- 2026-12-19 – Auftrag „ULTIMATE HORROR UNIVERSE – DIE ENTWICKLUNG EINER FORTLAUFENDEN MONSTER-SURVIVAL-SERIE“. Kern:
  - persistente Monsterwelt: Ausgebrochene bleiben, nur gezeigtes Fangen zählt
  - zusammenhängende Welt mit verbundenen Orten
  - Monster interagieren
  - eigene Persönlichkeiten
  - Story wächst pro Folge (9 Pflichtpunkte, 7 Phasen)
  - 90–120 s
  - natürliches Skript ohne Floskeln
  - Inventar
  - Kontinuitäts-Übersicht vor jeder Folge
  - Bogen über 8 Folgen
  - für die nächste Folge 12 Lieferpunkte

  → Regel geändert: Abschnitt 1 (Länge 90–120 s), Abschnitt 2 (neuer Block „KAMMERWELT – FORTLAUFENDE MONSTERWELT“ mit Vorrang) und `serie-bibel.md` (Abschnitt fortlaufende Welt, Ablauf in 7 Phasen, Bogen F1–F8).

  Gebaut:
  - `videos/_serie/kammerwelt/world.py` (Weltzustand aus Folgen-Ereignissen, Regeln R1–R6)
  - `episodes/m07_e01–e03.json`
  - `test_world.py` (15 Tests)
  - `WELTZUSTAND.md`
  - Weltkarten nach F1/F2/F3
  - `videos/16_kammerwelt_m07_e03/KONZEPT.md` mit allen 12 Lieferpunkten: Analyse, bleibt, besser, Storyplan, Skript ≈ 117,6 s, Szenen S1–S13, Stimmen, Animation, Kamera, Ton, Monsterpositionen, Kontinuität, Bogen F1–F8

  Entscheidungen:
  - Kanon = Überlebens-Ende.
  - Die Hook zeigt bekannte Monster nur als Spur, damit das Feedback „kein Monster am Anfang“ weiter gilt.
  - Das Signal in F5 kommt von einer festen Funkanlage, weil Gegenstände gezogen werden.

  Ehrlich: Folge 3 ist geplant, nicht produziert.
- 2026-12-19 – Feedback zum Video: „korrigiere Fehler in der Animation und die Fehler beim reden sowohl die Pausen und passe die Stimme genau an die Untertitel an.“ und „Zeige am Anfang nicht das Monster fange sofort mit der Szene "19 Monster Folge 2 an"“.

  → Regel geändert: Abschnitt 2, KAMMERWELT. Neu bzw. geändert sind diese Regeln:
  - Kein Monster am Anfang.
  - Sprachschnitte nur in gemessenen Atempausen.
  - Pausen-Regel.
  - Stimme = Text im Bild.
  - Animation nicht unter den Untertiteln.

  Gefundene Ursachen:
  - Drei Schnitte lagen mitten im Wortanfang, weil die Transkript-Wortenden ca. 0,3 s zu spät liegen.
  - Lange Lücken entstanden durch einzeln platzierte Satzstücke (bis 2,9 s vor „Kammer acht“).
  - „Das Licht sucht sich eins aus.“ hatte keinen Untertitel.
  - Der Cliffhanger-Text stand in anderer Wortfolge als gesprochen.
  - Zapfen, Füße, Schuhe und Ringe lagen hinter den Untertiteln.
  - A/B-Karten verdeckten das Gesicht.
  - Beim Aufploppen verschwand der Wortabstand („THECRAWLER“).
  - Bei der Kontrolle des fertigen MP4 gefunden: Der Cliffhanger-Text lag in der zoomenden Kamera und war nie zu sehen. Er liegt jetzt auf einer festen Ebene, die zweite Zeile ist 60 px groß. Danach wurde neu gerendert.

  Folge 2 neu getaktet: SUCCESS 64,3 s, FAILED 55,5 s. Ohne neue Sprachgenerierung.
- 2026-12-18 – Feedback zum Video: „Analysiere den prompt und höre auf jedes einzelne Wort und setzte es genau so um.“ mit dem MASTER-PRODUCTION-PROMPT „KAMMERWELT – KOMPLETTE VIDEOOPTIMIERUNG“ (17 Teile) und danach dem Referenzvideo („Das ist das Referenz Video“).

  Inhalt des Auftrags:
  - Animierter Horror-Kurzfilm statt Menü.
  - Neue Intro-Zeiten 0–2 / 2–5 / 5–9 / 9–12 s.
  - Echte, sichtbare Zufallsauswahl.
  - Story durch Bild.
  - Kugel in 8 Schritten.
  - Farbsystem Rot/Orange/Violett/Blau/Grün.
  - Große Untertitel, kein Mini-HUD.
  - Stille vor Überraschungen.
  - Entscheidung mit klaren Folgen.
  - Cliffhanger „KAMMER 08 ÜBERLEBT.“ / „ABER ETWAS HAT SICH IN KAMMER 0X BEWEGT.“.
  - 1080×1920, 30 fps, sichere Zonen.
  - Arbeitsschritte 1–9 (Analyse bis QA), Identität behalten.

  → Regel neu: Abschnitt 2 „KAMMERWELT – Film-Standard“ (Vorrang). Abschnitt 1 Ton (bewusste Stille) und Abschnitt 4 (max. 4 Wörter, Farbsystem) angepasst. `serie-bibel.md` (KAMMERWELT). `mix.py` mit Stille-Fenstern.

  Gebaut: Folge 2 komplett neu als Film in `videos/15_kammerwelt_m07_e02/`:
  - neuer Sprechertext (1 Generierung)
  - 13 Szenen mit Monster-POV, Zapfen-Beweis und 8-Schritt-Vision
  - beide Enden

  Bei der Prüfung gefunden und behoben:
  - Hook verriet „08 CRAWLER“.
  - Titel lief aus dem Bild.
  - Badge über dem Wandkopf.
  - Untertitel über der Namenskarte.
  - Leere Schuh-Einstellung.
  - Countdown über dem Kopf.
  - Cliffhanger-Kamera versetzt und schwarzer Rand.
  - „NICHT ÜBERLEBT.“ zu breit.

  Ehrlich: Das Referenzvideo kam erst mitten in der Arbeit; seine Machart wurde danach eingearbeitet. Es wurden keine neuen Soundeffekte generiert (vorhandene Effekte plus synthetische Ticks).
- 2026-12-18 – Feedback zu m07 Folge 2: „nach dem Satz "19 sind noch zu" ist die Pause zulang bis es weiter geht verkürze das. Gehe nicht nach der Reihenfolge bei den Monstern es soll durcheinander sein und nicht immer die nächste Zahl.“ und „Schreibe bei dem Video am Anfang auch Folge 2 drauf um deutlich zu machen bei welchen Folgen wir schon sind“ → Regel neu: Abschnitt 2 „MONSTER DURCHEINANDER“, „FOLGE N GROSS AM ANFANG“, „KEINE LANGEN PAUSEN IM EINSTIEG“; `draw20.py` schließt Nachbarkammern der Vorfolge aus; `serie-bibel.md` (m07). Folge 2 überarbeitet: Pause 2,2 s → 0,75 s, Cliffhanger jetzt K-01 THE LAUGHING MAN (echt gezogen für Folge 3) statt K-09, der Satz „Kammer neun ist offen“ ist aus dem Ton geschnitten, Stempel „FOLGE 2“. Ohne neue Sprachgenerierung.
- 2026-12-18 – Auftrag „Mache mir teil 2 der Serie“ → Regel neu: Abschnitt 2 „FOLGEN EINER SERIE“ (Monster aus dem Cliffhanger der Vorfolge, Quelle `--monster-quelle`, geleerte Kammern sichtbar, nächste Kammer als Cliffhanger, keine doppelten Figuren für Kleidungswechsel); `serie-bibel.md` (m07 Folge 2). Gebaut: `draw20.py --monster-quelle`, Folge 2 der Serie m07 (THE CRAWLER aus der Kontinuität + SEHERKUGEL, gezogen) in `videos/14_kammern_m07_e02/` mit neuem Sprechertext (1 Generierung), beiden Enden (Schuhe aus und leise = SUCCESS, rennen = FAILED) und Cliffhanger K-09 THE PORCELAIN DOLL. Bei der Prüfung gefunden: doppelte Bewegung des rennenden Helden (lief aus dem Bild), Barfuß-Kopie bewegte die Beine nicht, Tafel „KAMMER 9“ überdeckte das HUD, Schuhe vom Zettel verdeckt – alles vor dem Render behoben.
- 2026-12-18 – Auftrag „Das passt. Mache mir jetzt ein komplette tik tok Serie aber fange mit dem Monster Nr 7 an.“ und danach „Erstelle mir ein komplettes Video mit Folge 1 und dem Monster nr7“ → Regel neu: Abschnitt 2 „NEUE SERIE MIT VORGEGEBENEM MONSTER“ (Monster vom Nutzer, Gegenstand echt gezogen, Speicherung unter `series`) und „HUD-IDs dürfen nie mit Kammer-IDs kollidieren“; `serie-bibel.md` (Serie m07). Gebaut: `draw20.py --series/--monster`, Folge 1 der Serie m07 (THE WEEPING GIRL + TASCHENLAMPE, gezogen) in `videos/13_kammern_m07_e01/` mit neuem Sprechertext (1 Generierung), beiden Enden (singen = SUCCESS, umdrehen = FAILED) und Cliffhanger K-08 THE CRAWLER. Bei der Prüfung gefunden: Uhr-ID überschrieb Kammer K-07 (auch im HOLLOW-DEER-Video; Quelle repariert, dort nicht neu gerendert).
- 2026-12-18 – Feedback „WICHTIGE ÄNDERUNG – SCHNELLE MONSTERAUSWAHL“. Kern:
  - Das langsame Durchzählen der 20 Monster entfernen, es dauert zu lange und kostet Zuschauer.
  - Neuer Ablauf: direkt das große Labor mit allen 20 Kammern; schnelles, flüssiges Durchscrollen ohne Einzelvorstellung; die Kamera wird langsamer und stoppt plötzlich zufällig; die gewählte Kammer wird hervorgehoben, die anderen dunkler.
  - Danach sofort: kurzer Spannungsmoment, Rotlicht, Alarm, beschädigte Kuppel, Ausbruch, Nahaufnahme. Alles in wenigen Sekunden, ohne unnötige Übergänge.

  → Regel geändert: Abschnitt 2, Block 20 KAMMERN. „SCHNELLE MONSTERAUSWAHL“ ersetzt „Kammergang“; `serie-bibel.md` angepasst.

  Gebaut:
  - Labor/Scroll/Ausbruch neu, Galerie, Leitstand und Hook-Nahaufnahmen entfernt
  - Namen-Aufnahme entfernt (vo_names*.mp3)
  - beide Enden neu gerendert

- 2026-12-18 – Feedback zu Folge 1 (20 KAMMERN): Der Nutzer hat den kompletten Auftrag noch einmal eingefügt. Auf Rückfrage hat er als Schwachstelle **„Labor + Bildschirmzeit“** gewählt: Kamerafahrt durch das Labor, jede Kreatur einzeln groß im Bild, ca. 1,5 s pro Monster (Auftrag Abschnitt 5: „Jedes Monster wird groß genug präsentiert“, „Jede Kreatur bekommt ausreichend Bildschirmzeit“).
  → Regel neu: Abschnitt 2, Block 20 KAMMERN, Punkt „Vorstellung = Kamerafahrt durch den Kammergang“; `serie-bibel.md` ergänzt.
  Gebaut:
  - Galerie mit 20 großen Kuppeln, 1,25 s pro Kreatur
  - Namen gesprochen (1 neue Generierung, 17 Namen)
  - Zeitachse per `TM()` verschoben
  - beide Enden neu gerendert: SUCCESS 107,9 s, FAILED 102,6 s

- 2026-12-18 – Auftrag „ULTIMATE HORROR SURVIVAL DATABASE – 20 MONSTER UND 20 GEGENSTÄNDE“:
  - „Die bisherigen Monster gefallen mir nicht.“
  - Feste Datenbank mit 20 Monstern (Reihenfolge vorgegeben, je 12 Felder, nur Inspiration und keine Kopie geschützter Figuren) und 20 Gegenständen (je 8 Felder, logische Kombinationen, nicht übermächtig).
  - Glaskammer-Labor mit 20 Kammern: einheitliche Architektur, eigenes Licht je Kammer, Kamerafahrt, jede Kreatur ganz sichtbar.
  - Echte Zufallsauswahl mit Markierung, Lichtsignalen, Kamerabewegung und Reaktionen („darf nicht manipuliert oder nur durch einen Schnitt vorgetäuscht werden“).
  - Inventar-Szene; feste Story-Reihenfolge; eigene Bewegungsstile je Monster; Phasen 1–8.
  - „Wenn eine Funktion technisch nicht umsetzbar ist, erkläre das ehrlich“; „Qualität, Konsistenz und Storytelling über die bloße Anzahl der Effekte“.

  → Regel neu: Abschnitt 2, Block „20 KAMMERN – Datenbank 20/20“ (Vorrang); `serie-bibel.md`, Abschnitt 20 KAMMERN.

  Gebaut:
  - `db20/` (Daten, Kombinationen, Ziehung, Tests, Doku, Designbögen)
  - `beasts.py`, `relics.py`, `beast_motion.py`, `kammern.py`
  - Folge 1 „BLEIB NICHT STEHEN“ (THE HOLLOW DEER + FUNKGERÄT, echt gezogen), beide Enden gerendert

  Lehre: GSAP `svgOrigin` nur einmal setzen; Schleifen mit `late=True`; Python-Playwright fehlt → Bilder über `node -e` mit `require('playwright')`.

- 2026-12-18 – Auftrag „MASTER FEEDBACK – KOMPLETTE ÜBERARBEITUNG DES HORROR-SURVIVAL-VIDEOS“ + „Erstelle mir erst das neue Drehbuch. Mache danach ein komplett neues Video mit einem neuen Zufall-Monster.“ Kritik:
  - Hook unklar
  - Monster zu klein und zu wenige sichtbar → große Glaskuppeln
  - Auswahl ohne Spannung und ohne Grund
  - Ausbruch unlogisch
  - Szene nach „keine Chance“: winziges Monster neben dem Held → großer Raum, Monster am anderen Ende
  - Skript neu, keine Wiederholungen
  - Items in die Geschichte mit Grenzen
  - Orte logisch verbinden
  - Held minimalistisch, Monster mehr Aufmerksamkeit
  - Animation, Kamera und Ton besser
  - Retention, klare Entscheidung

  → Regel geändert: Abschnitt 2 (neuer Block „MASTER FEEDBACK KOMPLETTE ÜBERARBEITUNG“ mit Vorrang), `serie-bibel.md` (Abschnitt Folge 3 / Großkuppel-Halle). Zuerst `videos/10_lastnight_e03/DREHBUCH.md` geschrieben. Folge 3 per echtem Zufall: 008 BRANCH HOUNDS + UV-LAMPE; Startort Tankstelle (Abstimmung von Folge 2 per Zufall ersetzt, `VOTES[2]`).
- 2026-12-18 – Zwei Aufträge.

  **„MASTER PROMPT – KOMPLETTES CHARAKTERDESIGN“:**
  - neue minimalistische Hauptfigur, an der Einfachheit eines Referenz-Accounts orientiert, ohne Kopie
  - runder blassgrauer Kopf, dicke Kontur, schwarze Ovalaugen mit Glanzpunkt, dunkelrote Kapuze und Hoodie, dünne schwarze Glieder
  - 8 Ausdrücke mit fließenden Übergängen, 14 Bewegungen
  - in jeder Folge identisch, darf die Monster nicht überstrahlen
  - zuerst den Designbogen, dann im Video verwenden

  **„MASTER-PROMPT: COMPLETE HORROR SURVIVAL VIDEO OVERHAUL“:**
  - Monster farbig, jedes mit eigener Identität und Bewegung, viele Monster
  - Labor mit farbigen Kammern, Kamerafahrt, Flackern, Warnsystem, Scan
  - glaubwürdiger Zufall am großen Bildschirm (Scanner, Tempo, Glitches, Bestätigung)
  - Items mit Silhouette → Licht → Name → Fähigkeit → Erklärung und großem Inventar
  - Kamera, Parallax und Umgebungsdetails
  - kürzeres, direkteres Skript mit Hook, Drohsatz, A/B und Cliffhanger „zweite Kreatur registriert“
  - dynamische Musik, die die Stimme nie verdeckt
  - farbige Untertitel-Schlüsselwörter, 9:16, Endkontrolle des gerenderten Videos

  → Regel geändert: Abschnitt 2 (neuer Block „OVERHAUL v4“ mit Vorrang), Abschnitt 4 (Schlüsselwort-Farben), Abschnitt 7 (dynamische Musik), `serie-bibel.md` (Outcast Design v3, Labor v4).

  Gebaut:
  - `outcast.py` v3 mit Designbogen und Tests
  - `kit.py`: 5 neue Bewegungen, weiche Ausdrucks-Übergänge
  - `scanlab.py` (Hook-Labor, Monitor-Scanner)
  - Tresor-Silhouetten in `containment.py`
  - Folge 2 v4: neue Stimme (1 Generierung), beide Enden gerendert

  Ehrlich:
  - Das Referenzbild lag nicht bei.
  - 17 Monster sind Silhouetten.
  - SUCCESS ist 83 s lang (über 70 s).
- 2026-12-17 – Auftrag „KOMPLETTES VIDEO-FEEDBACK & ÜBERARBEITUNG – HORROR SURVIVAL SERIE“. Inhalt:
  - Zellenwand durch ein großes dunkles Glaskuppel-Labor ersetzen: Totale, Fahrten, viele große erkennbare Monster.
  - Zufallsauswahl als springendes Lichtsignal mit Close-up, nachvollziehbar, jede Kuppel möglich.
  - Filmischer Ausbruch mit Warnlicht, Systemfehler und Zerspringen.
  - Held erwachsener und geheimnisvoller, mit dunklen Augen, getragener Kleidung und Angst-Körpersprache; rote Kapuze bleibt.
  - Flüssige, motivierte Kamera; kurze drohende Dialoge („Du hast keine Chance. Aber du kannst versuchen, zu überleben.“).
  - Sound für Labor, Auswahl, Alarm und Ausbruch, mit Stille vor Schlüsselmomenten.
  - Unmögliches ehrlich erklären; das Endvideo vollständig prüfen.

  → Regel geändert: Abschnitt 2 (neue Blöcke „GLASKUPPEL-LABOR“ und „Held v2“) und `serie-bibel.md` (Kuppel-Labor, Held-Redesign).

  Gebaut:
  - `domelab.py`, `outcast.py` v2, neuer Sprecher-Take (1 Generierung)
  - `videos/08_lastnight_e02_v3/`, beide Enden gerendert
  - Fix `kit.walk` (`late=True`)

  Ehrlich: 17 von 26 Monstern sind in den Kuppeln Silhouetten, keine fertigen Zeichnungen. SUCCESS liegt mit 82 s über 55–70 s.
- 2026-12-17 – „MASTER-FEEDBACK-PROMPT – KOMPLETTE VIDEOOPTIMIERUNG“ zu Folge 2.

  Inhalt des Feedbacks:
  - Video vollständig analysieren.
  - Anfang neu: Labor-Alarm, Gang, Schatten, kurze Nahaufnahme, bedrohliche Bewegung, „DU HAST KEINE CHANCE.“; kein statisches Monster mit roten Augen und Zähnen.
  - Hauptfigur komplett überarbeiten, mit Charakter-Bibel; nicht wie ein Fremdkörper.
  - Monster mit eigener Silhouette, Bewegung, Geräusch und Persönlichkeit.
  - Zufallssystem als Wiedererkennungsmerkmal: alle Kandidaten sichtbar, glaubwürdig, echt zufällig.
  - Lebendige Welt.
  - Skript mit echten Konsequenzen und Logik.
  - Soundkonzept, Typografie, TikTok-Optimierung, 10 Qualitätsregeln.
  - Arbeitsweise in 6 Phasen.

  → Regel geändert: Abschnitt 2 (neuer Block „KONZEPT 2.0“ mit Vorrang; alte Hook- und Roulette-Regel als abgelöst markiert) und Checkliste.

  Gebaut:
  - `opening.py` und `containment.py`.
  - Folge 2 v2 in `videos/07_lastnight_e02_v2/`: beide Enden gerendert; Zellen-Innenraum; Untertitel als Sinneinheiten.
  - `KONZEPT-2.0.md` mit allen 6 Phasen.

  Gefunden: In v1 war ein Regie-Tag 2 Bilder lang im Untertitel. Behoben.

  Offen, braucht Entscheidung oder Credits:
  - Outcast 2.0 oder eine völlig neue Figur.
  - Skript v3 mit neuer Sprachaufnahme (ca. 600 Credits).

- 2026-12-17 – Auftrag „Mache mir ein komplettes video mit einem neuen monster und neuer story benutze meinen skill“ (Auswahl im Fragebogen: Folge 2 THE LAST NIGHT; die Frage zur Abstimmung blieb unbeantwortet). Kein neues Feedback, also keine neue `[FB]`-Regel.

  Gebaut: Folge 2 „THE MISSING ROOM“ in `videos/06_lastnight_e02/`.
  - Echte Ziehung: THE UNDERNEATH + SANDUHR.
  - Folge-1-Abstimmung per Zufall → Turm; dokumentiert in `vote_e01.json` und `story.VOTES`.
  - UNDERNEATH in `cast.py` gezeichnet.
  - Neue Sets in `forest.py`; `story._plan_from_vote` (Start am Abstimmungs-Ort); `NEXT_QUESTION[2]`.
  - Neuer Ton (1 Stimme, 5 SFX, ca. 626 Credits).
  - Beide Enden gerendert: SUCCESS 81,8 s, FAILED 68,0 s.

  Ehrlich:
  - SUCCESS überschreitet die 55–70-s-Regel. Der Pflicht-Anfang braucht allein ca. 27 s. Bei der nächsten Folge Roulette oder Text straffen.
  - Regel ergänzt: Abschnitt 2 (Liste der gezeichneten Monster, Vorlage Folge 2).

- 2026-12-17 – Auftrag „CHARACTER PROMPT – THE OUTCAST“ (neuer fester Hauptcharakter statt des bisherigen; zweites Charakterdesign der Referenz als Vorlage; junger Mann, blass, zerzauste schwarze Haare mit Strähnen im Gesicht, müde dunkle Augen, dunkelrote Kapuzenjacke mit hochgezogener Kapuze, schwarzes Shirt, dunkle Hose, keine Accessoires, schlank; Persönlichkeit ruhig, misstrauisch, beobachtend, gibt nicht auf, keine Dauer-Panik; Erkennungszeichen Jacke + kleine ungewöhnliche Narbe über einer Braue; Animationen Gehen, Rennen, Umsehen, Zurückweichen, Erschrecken, Verstecken, Untersuchen, Tür öffnen, Umdrehen, Erleichterung; 8 Ausdrücke; dunkler 2D-Illustrationsstil, kein 3D; zentrale Charakterdefinition gegen Abweichungen; ersetzt den alten Protagonisten in allen Szenen; Vergangenheit in kleinen Hinweisen; Character Reference mit Front, Seite, Rücken, Ganzkörper, Gesicht, Ausdrücken; Tests mit verschiedenen Lichtern und Perspektiven).

  → Regel geändert: Abschnitt 2 (neuer Block „HAUPTFIGUR = THE OUTCAST“, Sleepwalker-Regel als abgelöst markiert) und `serie-bibel.md` (Abschnitt THE OUTCAST, Sleepwalker als abgelöst markiert).

  Gebaut:
  - `outcast.py` (Rig mit Rückansicht, Seitenansicht, POV-Ärmel)
  - `outcast_sheet.py` → 3 Referenzblätter (Referenz, Ausdrücke, Licht-/Perspektiv-Test)
  - 9 neue Bewegungen in `kit.py`
  - `universe.HERO` neu mit `past_clues` 1–8
  - `test_hero.py` (16 Tests)
  - Datenbank-Bezüge vom Sleepwalker auf den Outcast umgestellt (Größenvergleiche, Bild-Prompts, THE OTHER als grauer Doppelgänger mit gespiegelter Narbe)
  - Folge 1 mit dem Outcast neu gerendert (Bewegungen eingebaut, Hinweis „WILLKOMMEN ZURÜCK“)

  Ehrlich: Das Referenzbild lag nicht bei, die Figur ist aus dem Text entworfen.
- 2026-12-17 – Auftrag „UPDATE-PROMPT: NEUER VIDEOANFANG & ZUFÄLLIGE MONSTER-AUSWAHL“ und die Punkte 8–12 des Nutzers. Inhalt:
  - Alten Labor-Gang-Anfang entfernen. Sofortige Hook mit extremer Nahaufnahme eines unbekannten Monsters, schneller Kamera und starkem Sound, dazu „EIN MONSTER IST AUSGEBROCHEN.“ und „DU HAST KEINE CHANCE.“.
  - Monster-Roulette über die gesamte Datenbank (Silhouetten, Nahaufnahmen, Namen, Klassen; schnell → langsam → abrupter Stopp), danach „SUBJECT SELECTED“ mit Besonderheit und STATUS.
  - Item-Roulette über die gesamte Datenbank, danach „ITEM SELECTED“ und „SPECIAL ABILITY“.
  - Echter Zufall: dynamische Datenbank, genau eins pro Folge, gespeichert, nie neu berechnet; gezeigt = erzählt; neue Einträge automatisch dabei; Wiederholungen vermeiden.
  - Item unabhängig vom Monster ziehen; die Geschichte gibt ihm eine sinnvolle Rolle.
  - Reihenfolge 1–9; Labor nur als kurzer Übergang; Stil bleibt.
  - Viele Kombinationen testen.

  → Regel geändert: Abschnitt 2 (neuer Block „NEUER VIDEOANFANG + ZUFALLS-ROULETTES“ mit Vorrang, alte Reihenfolge und Menü-Regel als abgelöst markiert) und `serie-bibel.md` (Abschnitt Zufallssystem).

  Gebaut:
  - `draw.py`, `save/draws.json`, `db/plot.json` (Lockruf, Hinweis und Gegen-Einsatz für alle 26 Monster, Rollen für alle 28 Items)
  - `story.intro_beats`, `plan_generic`, `item_role`
  - `roulette.py`, `glyphs.py` (19 Monster-Silhouetten, 21 Item-Icons), `measure_glyphs.py`
  - `test_draw.py`; alle 1456 Kombinationen geprüft, 56 Tests grün
  - Folge 1: neuer Anfang (Hook, beide Roulettes, Karten, kurzer Laborübergang) mit neuem Sprecher-Intro (1 Generierung); beide Enden neu gerendert

  Ehrlich: Folge 1 ist festgelegt, nicht gezogen.
- 2026-12-17 – Auftrag „PROMPT: MONSTER MEMORY – DAS GEDÄCHTNIS DER MONSTER“: vollständiges Memory-System ins bestehende Projekt integrieren, kein loses Nebensystem. Inhalt: 12 Aktenfelder; einzigartige, außergewöhnliche Besonderheit je Monster (kein Tempo/Stärke/Unsichtbarkeit, keine Wiederholung); kurze Forschungsakte im Video bei der ersten Wahl; Besonderheit durch Animation, Ton oder Szene zeigen; Freischalten über Folgen durch Begegnungen, Hinweise, Gegenstände und Handlung, ohne dass etwas verloren geht; Gegenstände enthüllen Spezialinfos; eine Auswahl pro Folge bleibt; Qualitätskontrolle. → Regel neu: Abschnitt 2 „Monster Memory“, `serie-bibel.md` (Memory-Abschnitt). Gebaut:
  - `memory.py`, `db/memory.json` (26 Besonderheiten, 39 Enthüllungen durch Gegenstände), `save/memory.json` (Folge 1, Weg B), `test_memory.py` (15 Tests), `mem_doc.py` → `MONSTER-MEMORY.md`
  - in Folge 1: Forschungsakte nach der Wahl, Gesichtsabdruck des Faceless (`cast.hollow_imprint`) in der Lockruf-Szene und in „caught“, Endkarte „MONSTER MEMORY UPDATED“ in beiden Enden
  - beide Enden neu gerendert
- 2026-12-17 – Auftrag „EXPANSION PROMPT – THE LAST NIGHT · MONSTER DATABASE & SURVIVAL INVENTORY“ (mindestens 20 neue Monster mit je 12 Angaben, 8 Kategorien, detaillierter Bild-Prompt mit 10 Teilen im Originalstil; mindestens 20 neue Gegenstände in 7 Kategorien mit je 10 Angaben; Monster-Gegenstand-System mit mindestens 3 Gegenständen pro Monster, nicht jeder besiegt; eigene Hintergrundgeschichten mit 7 Fragen, Hinweise über Folgen verteilt; nur EINE Monster- und EINE Item-Auswahl pro Folge; getrennte, erweiterbare Datenstrukturen mit eindeutigen IDs, keine Duplikate; Qualitätskontrolle, austauschbare Konzepte entfernen; „Verändere keine bereits existierenden Monster“) → Regel geändert: Abschnitt 2 (Datenbank-Regeln, Menüs aus der Datenbank, Hinweise verteilen, Zeichnungen kennzeichnen), `serie-bibel.md` (Datenbank-Abschnitt). Gebaut: `database.py`, `db/` (7 JSON-Dateien), 22 neue Monster (006–027, 005 reserviert), 24 neue Gegenstände (ITM-005–028), 114 Verknüpfungen, `test_db.py` (15 Tests), `MONSTER-DATENBANK.md`, `MONSTER-INDEX.png`. Bei der Qualitätskontrolle umgebaut: DEER (zu nah an GUEST).
- 2026-12-17 – Auftrag „THE LAST NIGHT – 03:17 AM ULTIMATE MASTER PROMPT – INTERACTIVE SURVIVAL HORROR UNIVERSE – COMPLETE DEVELOPMENT“ (Labor nur Start, Hauptwelt dunkler Wald mit Weltkarte; 03:17 zentral; Zuschauer beeinflussen Überleben; Monster 001 SMILER / 002 ANTLER / 003 FACELESS / 004 CRAWLER mit Fähigkeit und Schwäche; genau zwei einmalige Auswahlen, Monster-Wahl VOR dem Ausbruch, Item-Wahl Taschenlampe/Defekter Spiegel/Schlüsselmodul/Ortungsgerät mit aktivem Einsatz; 5 Phasen; Enden SUCCESS/FAILED mit „ANOTHER SUBJECT IS AWAKE.“; Staffel mit 8 Folgen; 33 Lieferpunkte; Struktur und Tests; „Erfinde keine API-Schlüssel“, „behaupte nicht, dass eine Animation fertig produziert wurde, wenn lediglich ein Prompt erstellt wurde“) → Regel geändert: Abschnitt 2 (neuer Block „Survival-Universum“ mit Vorrang), `serie-bibel.md` (Abschnitt Survival-Universum, neue Nummerierung, Items, Welt, Zustand). Bausteine `kit.py`/`forest.py`, Items in `cast.py`. Folge 1 v2 (FACELESS + ORTUNGSGERÄT) in zwei Enden gerendert: SUCCESS 126 s, FAILED 72,2 s. PRODUKTION.md + Weltkarte. Bei der Prüfung gefunden: Der Held hielt das Gerät schon vor der Auswahl → Regel „Item erst nach der Wahl“.
- 2026-12-17 – Auftrag „ULTIMATE MASTER PROMPT – THE LAST NIGHT – 03:17 AM“ (Serien-Universum: Untergrund-Labor mit nummerierten Kuppeln, Held Sleepwalker im roten Pyjama, „EIN MONSTER BRICHT AUS.“ nicht zu groß, Ausbruch mit Warnsignal, danach „DU KANNST JETZT SCHON AUFGEBEN.“ als Glitch mit Zoom und Bass, 4 Monster FACELESS/ANTLER/SMILER/CRAWLER mit ID, Akte und Fähigkeit, Gegenstand-Runde als eigene Swipe-Szene mit BLOOD LANTERN/BROKEN MIRROR/TIMEKEEPER als Sanduhr/FORGOTTEN MASK, Monster-Akten, 03:17-Rätsel mit verstecktem Hinweis pro Folge, Zuschauer-Abstimmung, fester Zeitplan, Staffel 1 mit 8 Folgen, 15 Lieferpunkte, „VERÄNDERE NICHT DIE GRUNDIDEE. ENTWICKLE SIE WEITER.“) → Regel geändert: Abschnitt 2 (neuer Unterabschnitt THE LAST NIGHT), `serie-bibel.md` (Universum, Labor-Monster, Akten, Sanduhr, Staffelplan, Rätsel), Cast (CRAWLER neu, Serien-Namen per ALIAS, TIMEKEEPER = Sanduhr). Folge 1 „THE ESCAPE“ (63,2 s) + PRODUKTION.md gebaut.
- 2026-12-17 – Auftrag: Spielfigur „The Sleepwalker“ im Stil des Original-Referenzvideos (großer runder weißer Kopf, kleine schwarze Ovalaugen, müder neutraler Blick, dünne schwarze Arme/Beine, rot gestreifter Pyjama, rote Schlafmütze mit kleinem Bommel, rote Hausschuhe; flach, saubere Kontur, keine Schatten/Texturen, stehend frontal, dunkler Hintergrund) → Regel ergänzt: `serie-bibel.md` (Abschnitt THE SLEEPWALKER, Rig gleich `hero()`), Figur `F.sleepwalker()` + Bild `videos/_serie/sleepwalker.png`. Noch nicht im Video.
- 2026-12-17 – Feedback zu Video 03 v1: „ich gebe dir jetzt 6 Designs, erstelle mir genau die Monster“ (großer dünner Humanoid mit weißem gesichtslosem Kopf, schwarzem Anzug, schwarzen Händen; schwebender blasser Kopf mit langen schwarzen Haaren und winzigen roten Augen; großer dünner schwarzer Humanoid mit riesigem Geweih und blauen Augen; dünne Vogelscheuche mit braunem Strohhut und roten Augen; blasses Geistermädchen mit großem rundem weißem Kopf, schwarzen Haaren, weißem Kleid; schwarzer Schatten-Humanoid mit riesigem weißem Lächeln) + Stilregeln (dünne schwarze Kontur, flache Farben, keine Schatten, einfache Formen, ganzer Körper, leicht animierbar) + „INTRO-SZENE: EIN MONSTER BRICHT AUS“ (Glaskuppeln, Swipe, Ausbruch, dann Auswahl, 6–9 s) + Nachtrag: „Lass nicht direkt das erste Monster ausbrechen. Zeige erst zwei oder drei Kuppeln beim Swipen und lasse dann eine unerwartet anfangen zu zerbrechen.“ → Regel geändert: Abschnitt 2 (neues Intro, Ausbruch nie bei der ersten Kuppel, 6 Monster, 3×2-Raster), `serie-bibel.md` (6 Monster: HOLLOW, WHISPER, WRAITH, STRAWMAN, PALE GIRL, GRIN; Stil ohne Schattenflächen; Ablauf). Puppet und Watcher entfernt. Video 03 v2 (69,5 s) gebaut.
Neueste Einträge oben. Format: `- JJJJ-MM-TT – Feedback: "…" → Regel geändert: Abschnitt X, …`

- 2026-12-17 – Feedback zu Video 02 v6: „NEUES CHARAKTERDESIGN – KOMPLETTE VISUELLE ÜBERARBEITUNG“ (4 eigene Monster THE HOLLOW / WRAITH / PUPPET / WATCHER, zweite Auswahlrunde mit 4 Gegenständen, Kombination beeinflusst die Handlung, wiedererkennbar über alle Folgen) + Auftrag „WÄHLE DEIN MONSTER – WÄHLE SEINE WAFFE – ÜBERLEBE DIE NACHT“ (Hook in 2 s, 55–70 s, keine schwarzen Balken, sichere Zonen, große Untertitel weiß/rot ohne Einzelwörter, Musik + Auswahl-Sounds, Spannungsbogen, CTA + offene Frage, Qualitätskontrolle) → Regel geändert: neue Datei `serie-bibel.md` (Figuren, Paletten, Bewegungen, Gegenstände, Kombinations-Tabelle, Ablauf), Serien-Cast in `videos/_serie/`, Abschnitte 1, 2 (neues Format, Roulette archiviert), 4, 6, 7, 8 (CTA nach Cliffhanger), 8b, Checkliste. Video 03 (THE HOLLOW + THE BLOOD LANTERN, 66 s) gebaut.

- 2026-12-17 – Feedback zu Video 02 v5: "Mache die Animation genau wie ich es dir im Anhang erklärt habe." (ausführlicher Animations-Prompt, gespeichert als `animation-prompt.md`) → Regel geändert: Abschnitt 2 (Spielfigur blau gestreift mit dunkelblauer Mütze), Abschnitt 5 (Cutout-Rig, Monster-Design, Parallax-Welt, Kamera, Übergänge), Checkliste. Geschichte und Stimme behalten; Monster (Schlitzfrau) nach Vorgabe umgestaltet: extrem groß, dünn, Hut, dunkelroter Mantel (die Stimme sagt „roter Mantel“).
- 2026-12-17 – Feedback zu Video 02 v4: "Mache die Zooms zum Charakter weg. Mache die Animation so dass es aussieht als würde man einen film gucken." → Regel geändert: Abschnitt 6 (keine Zooms auf die Figur, Figur spielt selbst, Film-Look mit Balken, Korn, weichen Kamerafahrten), Checkliste.
- 2026-12-17 – Feedback zu Video 02 v3 (mit Referenzbild der schlichten Genre-Figur): "Mache den Charakter so aber änder die Kleidung, sodass der Fokus auf den Monster liegt und der Charakter schlicht gehalten ist" → Regel geändert: Abschnitt 2 (Spielfigur schlicht im Genre-Stil, eigene unauffällige Kleidung: grauer Hoodie statt Pyjama/Mütze), Checkliste. Ersetzt die Regel „Spielfigur realistischer“.
- 2026-12-17 – Feedback zu Video 02 v2: "Gebe jeden Monster einen gruseligeren Namen und animieren ihn auch gruseliger. Passe die Untertitel auf die Stimme an. Mache Monster besser und realistischer animiert" → Regel geändert: Abschnitt 2 (gruselige Namen, Animationsregeln für Monster), Abschnitt 4 (Wort-genaue Untertitel, keine Regie-Tags), 8b (Fehlerursache), Checkliste. Ursache der Asynchronität: deutsche Wortzeiten wurden fälschlich durch die Englisch→Deutsch-Umrechnung geschickt.
- 2026-12-17 – Feedback zu Video 02: "Benutze Charakter aus Horror Filme und spielen, wie Granny, pennywise, the nun … Mache den Anfang wo der Monster ausgewählt wird besser animiert … ändere den Charakter und mache ihn realistischer und ändere die Kleidung" → Regel geändert: Abschnitt 2 (Horror-Figuren, aber nur gemeinfrei/Folklore/eigene Archetypen, keine geschützten Figuren; Pflicht-Ablauf der Intro-Animation; realistische Spielfigur mit neuer Kleidung). Video 02 v2 gerendert.
- 2026-12-17 – Feedback zu Video 02: "Mache den Anfang mit den Monstern länger und ändere das Video komplett auf Deutsch" → Regel geändert: Abschnitt 1 (Aufteilung 8 s Intro, Sprache Deutsch), Abschnitt 2 (Ablauf verlängertes Intro, deutscher Serientitel), 8b (deutsche Stimme), Checkliste.

- 2026-12-17 – Feedback: „Video 70–90 Sekunden, Visuals sehr nah am Original, Thema/Skript ähnlich“ → Regel geändert: Abschnitt 1 Länge 70–90 s, Abschnitt 2 Optik nah am Original + festgelegte Marke, Abschnitt 8b Produktion ergänzt. Video 02 (Kuchisake-onna, 82 s) gebaut.
- 2026-12-17 – Regelwerk aus 3 Referenzvideos angelegt (Teke Teke / Bahnsteig, Aka Manto / Schultoilette, El Silbón / Feld). Noch kein Nutzer-Feedback.

## Offene Punkte (beim ersten Video klären)

- Serientitel „GRUSEL ZIEHUNG“ ist ein Vorschlag, bis der Nutzer zustimmt
