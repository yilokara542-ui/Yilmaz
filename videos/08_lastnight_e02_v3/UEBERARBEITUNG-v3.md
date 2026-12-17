# THE LAST NIGHT – Folge 2 v3: Überarbeitung nach dem Video-Feedback (17.12.2026)

Auftrag: „KOMPLETTES VIDEO-FEEDBACK & ÜBERARBEITUNG – HORROR SURVIVAL SERIE“.
Ordner `videos/08_lastnight_e02_v3/` (Kopie von v2). Ältere Versionen bleiben unverändert.

Zwei fertige Videos aus einem Build:

| Datei | Weg | Länge |
|---|---|---|
| `renders/lastnight_e02_v3_SUCCESS_DE.mp4` | B: „IM LICHT BLEIBEN“ | 82,0 s |
| `renders/lastnight_e02_v3_FAILED_DE.mp4` | A: „IHM HELFEN“ | 70,8 s |

Monster und Item bleiben die echte Ziehung der Folge 2: THE UNDERNEATH (011) und SANDUHR (`draws.json`, reel_seed 1605114963).

## Umsetzung nach Prioritäten

### 1. Glaskuppel-Labor (`_serie/domelab.py`)
- 28 Plätze in 4 Galerien zu je 7 Kuppeln: alle 26 Monster der Datenbank, 005 als gesperrter Platz („GESPERRT“) und ein Terminal.
- Jede Kuppel hat Glas mit Reflex, Lichtkegel, Sockel mit Namensschild „ID · NAME“ und eine eigene Lampe.
- Kamera:
  1. Hook (0–0,45 s): extreme Nahaufnahme der Kuppel 001 (SMILER).
  2. Rückzug in die **Totale** mit dem ganzen Labor; ruhiges Halten mit leichter Drift.
  3. Fahrt entlang Galerie 3, Kranfahrt hoch zu Galerie 4.
  4. Zurück in die Übersicht für die Auswahl.
- Monster:
  - Gezeichnet und animiert: 8 (SMILER, ANTLER, FACELESS, CRAWLER, STRAWMAN, WHISPER, PALE GIRL, UNDERNEATH). Sie atmen, neigen den Kopf, einige drehen den Blick zur Kamera.
  - Die übrigen 17 sind Silhouetten aus `glyphs.py` mit Randlicht und leuchtenden Augen.

### 2. Zufallsauswahl
- Ein weißes Lichtsignal (Kegel von oben, Ring am Sockel) springt von Kuppel zu Kuppel.
- Ablauf:
  1. In der ersten Runde kommt **jede** Kuppel einmal dran.
  2. Dann folgen zufällige Sprünge und 4 Beinahe-Treffer bei den Nachbarn.
  3. Die Sprünge werden langsamer, die Kamera folgt ab 0,3 s Abstand.
  4. Stopp: roter Kegel, die anderen Kuppeln werden dunkel, Rotblitz, Fahrt in die Nahaufnahme.
- Unten läuft eine Lampenleiste mit allen 26 IDs mit („WER BRICHT AUS?“), so ist jederzeit sichtbar, wo das Licht steht. Jeder Sprung hat einen Piepton.
- Das Ergebnis ist nicht inszeniert, sondern kommt aus `draw.py`. Der Pfad landet deterministisch darauf.

### 3. Ausbruch (14,2–22,4 s)
1. Das Monster öffnet die Augen und presst die Hände ans Glas („Er hat dich gesehen.“), rotes Pulsieren.
2. Die Hallenlampen sterben, rote Warnleuchten drehen sich, die Meldung „EINDÄMMUNG 011: FEHLER / SICHERHEITSSYSTEM AUSGEFALLEN“ erscheint mit Glitch, die Nachbarkuppeln reagieren.
3. Drei Schläge gegen das Glas, jeder mit wachsenden Rissen und Kamerastoß.
4. Kurze Stille, dann das Zerspringen mit Splittern und Blitz.
5. Untersicht: Die Arme ragen riesig ins Bild, die Splitter fallen.
6. Der Held allein im Gang: „DU HAST KEINE CHANCE.“ / „ABER DU KANNST VERSUCHEN, ZU ÜBERLEBEN.“. Er schaut zur Seite, wird entschlossen und rennt los.

### 4. Held v2 (`_serie/outcast.py`)
- Rote Kapuze, 2D-Stil und Silhouette bleiben.
- Neu:
  - schmales, kantiges Gesicht, hohle Wangen, Kapuzenschatten auf der Stirn
  - dunkle Augenhöhlen, große fast schwarze Iris
  - Mund neutral nach unten
  - hochgezogene Schultern, Kopf eingezogen
  - Risse, Schmutz und ausgefranste Säume
- Eine einzige Zeichnung für alle Szenen (`K.hero_at`). Referenzblätter neu erzeugt, `test_hero` grün.

### 5. Animation und Kamera
- Jede Kamerafahrt hat einen Grund: Überblick → Suche → Fund → Bedrohung → Flucht.
- Behoben in dieser Runde:
  - Die Halle verschwand nach dem Rückzug (GSAP-`svgOrigin` in jedem Tween).
  - Der Held stand vor dem Losrennen in Schrittstellung (`kit.walk`: `fromTo` wirkte ab Bild 0, jetzt `late=True`).

### 6. Geschichte und Ton
- Neuer Sprecher-Take: Viktor, `eleven_v4`, **1 Generierung**, 78,3 s, 593 Credits, Wortzeiten über Transkription.
- Der Text ist knapper und logisch geordnet: Auswahl → Ausbruch → Drohung → Item → Flucht → Turm → Lockruf → Entscheidung.
- Ton (`mix.py`, synthetisch genau auf Bildzeiten):
  - Labor-Brummen, Piepton pro Lichtsprung, Landungsschlag beim Stopp
  - Alarm, Risse, Glasbruch, Monster-Stinger, Laufschritte, Tür
  - kurze Stille vor dem Stopp und vor dem Zerspringen

## Was nicht oder nur teilweise geht (ehrlich)

| Wunsch | Stand | Alternative |
|---|---|---|
| Viele große, **vollständig gezeichnete** Monster | 8 von 26 gezeichnet, 17 als Silhouette mit Randlicht und Augen | Pro Folge das gezogene Monster und 1–2 weitere in `cast.py` zeichnen, so wächst das Labor mit |
| Echte 3D-Kamerafahrt durch das Labor | Nicht möglich im 2D-SVG-Stil | 2.5D: Galerien in Ebenen, Fahrten und Kran per Skalierung und Verschiebung |
| Länge 55–70 s | FAILED 70,8 s (knapp darüber), SUCCESS 82,0 s | Für Folge 3 die Waldgeschichte um einen Beat kürzen |
| Item-Auswahl | Spindwand aus v2 beibehalten, nur nach dem Ausbruch verschoben | Kann als Lichtsignal-Variante an die Kuppel-Optik angeglichen werden |

## Prüfprotokoll
- `npx hyperframes@0.10.46 check`: 0 Fehler für beide Wege.
- Probebilder zu folgenden Zeitpunkten (s):
  - Weg B: 0,4 · 1,2 · 2,6 · 3,8 · 5,0 · 6,4 · 8,0 · 9,6 · 10,6 · 11,2 · 12,6 · 13,9 · 15,0 · 15,8 · 16,6 · 18,6 · 20 · 21 · 21,5 · 22 · 57,5 · 58,5 · 59,4 · 62 · 66 · 69 · 72 · 75 · 81,75
  - Weg A: 56,8–70,55
- Geprüft:
  - Alle 26 IDs in Totale und Lampenleiste sichtbar.
  - Das Licht springt nachvollziehbar und stoppt auf 011.
  - Der Held ist in allen Szenen die v2-Zeichnung.
  - Untertitel kollidieren nicht mit der Kuppel.
  - Rückblende „KUPPEL 011“ ist nicht verdeckt.
- Tests: `lastnight` 72 grün (`intro_beats`: Auswahl → Ausbruch → Item).
