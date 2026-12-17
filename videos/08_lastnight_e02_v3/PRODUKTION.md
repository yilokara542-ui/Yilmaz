# THE LAST NIGHT – 03:17 AM · Folge 2: THE MISSING ROOM

> Interaktives Survival-Horror-Universum · TikTok 9:16 (1080×1920) · 30 fps · Deutsch
> Diese Folge (echt gezogen): **THE UNDERNEATH (011)** + **SANDUHR (ITM-023, „HOURGLASS“)**
> Zwei fertige Videos aus **einem** Build:
> - `renders/lastnight_e02_SUCCESS_DE.mp4`: Entscheidung B „IM LICHT BLEIBEN“, 81,8 s
> - `renders/lastnight_e02_FAILED_DE.mp4`: Entscheidung A „DICH BÜCKEN“, 68,0 s

---

## Ehrliche Vorbemerkungen

- **Monster und Item sind echt zufällig gezogen.** Gezogen wurde mit `draw.py --episode 2` (`secrets.SystemRandom`, 25 Monster und 27 Items im Pool, Folge-1-Paar ausgeschlossen). Das Ergebnis steht in `_serie/lastnight/save/draws.json`: reel_seed 1605114963, 17.12.2026 22:07 UTC. Die Roulettes im Video landen deterministisch genau darauf. `build.py` bricht ab, wenn `episode.json` nicht zur Ziehung passt.
- **Die Zuschauer-Abstimmung aus Folge 1 wurde per Zufall entschieden.** Folge 1 fragt „Beobachtungsturm (A) oder unterirdischer Zugang (B)?“. Ein Kommentar-Ergebnis lag nicht vor, also wurde mit `secrets.SystemRandom` gezogen. Ergebnis: **A, Beobachtungsturm** (`vote_e01.json`, `story.VOTES[1]`). Sobald echte Kommentare vorliegen, gilt die Mehrheit ab Folge 3.
- **THE UNDERNEATH war vorher nicht gezeichnet** (nur Prompt in `designs.json`). Vor dem ersten Einsatz ist er in `cast.py` gezeichnet worden (`underneath()`): ein Bodenschlitz mit zwei weißen Augen, zwei extrem lange graue Gliederarme mit Knoten und fünf ungleich langen weißen Krallenfingern, dazu ein nasser hellblauer Kinderhausschuh (`slipper_svg`). Im Roulette erscheint er weiter als Silhouette (`db/monsters.json` → `draw: null`), weil seine Ruhepose nur ein Schlitz ist und auf der Karte nicht lesbar wäre. Die Zeichnung wird in der Geschichte benutzt.
- **Länge weicht ab.** Die `[FB]`-Regel verlangt 55–70 s. FAILED hält das mit 68,0 s ein, SUCCESS liegt mit **81,8 s** darüber. Der Grund: Der Pflicht-Anfang (Hook, zwei Roulettes, zwei Karten, Ausbruch) dauert allein ca. 27 s, und der SUCCESS-Weg braucht Jagd, Zeitstopp, Flucht, Gegen-Einsatz, Ende, „ANOTHER SUBJECT“ und Abstimmung. Kürzen ginge nur über ein schnelleres Roulette oder einen kürzeren Sprechertext. Das ist eine Entscheidung für Folge 3.
- **Nur Prompts** sind die Texte in Abschnitt 22. Mit ihnen wurde nichts erzeugt. Die Animation ist HyperFrames/GSAP mit eigenen SVG-Zeichnungen.
- **Keine erfundenen Zugangsdaten.** Ton kommt über das verbundene ElevenLabs-Konto, alles andere ist lokal (HyperFrames 0.10.46, FFmpeg, Python, Playwright).

---

## 1. Was ist neu gegenüber Folge 1

| Bereich | Neu |
|---|---|
| Monster | THE UNDERNEATH gezeichnet (`cast.underneath`, `slipper_svg`, `PIVOT`), Bewegung in `kit.monster_life` (Arme pendeln in `steps(4)`, Finger beugen sich, Augen blinzeln) |
| Item | Die Sanduhr hält in der Hand `K.HELD["timekeeper"]`. Sie hat 3 STOPPS (Nachteil laut `items.json`): eine Anzeige im HUD mit 3 Balken, die beim Einsatz auf 2 fällt |
| Orte/Sets | `forest.py`: Beobachtungsturm, Glühbirne, Kellerwand, Bauplan mit Lücke, Regal, versteckte Tür, hängende Kapuzenjacke mit Etikett, Dielen mit Spalt, Tankstelle mit Uhr |
| Story-Logik | `story.start_loc`, `_plan_from_vote`: Ab Folge 2 startet die Geschichte an dem Ort, den die Abstimmung bestimmt hat. `NEXT_QUESTION[2]`, `VOTES`, `SECRET_ROOM` |
| Tests | `test_draw` lässt einen harten Schnitt zum Startort zu; `memory.BEAT_UNLOCKS["see_through_lure"]` |

## 2. Dateistruktur (Folge 2)

```
videos/06_lastnight_e02/
  build.py          Szenen, HUD, Untertitel, Tonplan (beat-getrieben)
  mix.py            Ton-Mix (Stimme, SFX, Betten: Labor / Wald / Tankstelle, Musik)
  episode.json      kanonisch: underneath + hourglass, e2_lure = B
  episode_A.json    gleiche Ziehung, e2_lure = A
  vote_e01.json     Zufallsentscheid der Folge-1-Abstimmung
  assets/           vo_intro (Serien-Hook, aus Folge 1), vo_story (neu), words_*.json, sfx_*.mp3
  renders/          die zwei MP4
```

## 3. Auswahl-Logik

1. Monster-Roulette über alle 26 Datenbank-Einträge → **THE UNDERNEATH**. Danach die Karte SUBJECT SELECTED (ID 011, SHADOW CREATURES, WAITS BELOW, SPECIAL TRAIT: ONE SLIPPER, alles andere UNKNOWN).
2. Item-Roulette über alle 28 Items → **HOURGLASS**. Danach ITEM SELECTED, SPECIAL ABILITY: STOPS TIME WHILE SAND FALLS, „3 STOPPS“.
3. In der Folge gibt es keine weitere Monster- oder Item-Wahl, nur **eine** Entscheidung: bücken oder im Licht bleiben.

## 4. Geschichte (Kurzfassung)

03:17. Kuppel 011 bleibt ganz, aber unter dem Laborboden kratzt es. Dann ist das Kratzen weg. Bis zum Notausgang schieben sich Finger unter der Tür durch. Die Abstimmung schickt dich zum alten Beobachtungsturm. Im Keller hängt ein Bauplan, auf dem Sektor 03 fehlt. Genau dort ist eine Tür, die auf keinem Plan steht. Drinnen hängt eine dunkelrote Kapuzenjacke wie deine, Etikett „005“, die Uhr im Raum steht auf 03:17. An der Wand steht mit Kreide: „Er greift nie ins Licht.“ Dann weint unter den Dielen ein Kind.

- **B (bleibst im Licht):** Vor der Lücke steht ein einzelner Hausschuh. Das ist kein Kind. Die Glühbirne platzt, graue Arme schießen aus dem Boden, du drehst die Sanduhr: alles steht still, nur du nicht. Raus zur Tankstelle, grelles Licht. Die Arme greifen bis an den Rand des Lichts und nicht weiter. → SUCCESS → die Tankstellenuhr springt von 03:16 auf 03:17: ANOTHER SUBJECT IS AWAKE. → Abstimmung für Folge 3.
- **A (bückst dich):** Das Weinen hört auf. Weiße Finger greifen nach deinem Knöchel. Er greift nie ins Licht, und du warst im Dunkeln. → FAILED, Warum-Zeile → Kommentarfrage.

## 5. Szenenablauf mit Zeiten

| Zeit (s) | Beat | Bild |
|---|---|---|
| 0–3,9 | hook | Nahaufnahme eines unbekannten Monsters, „EIN MONSTER IST AUSGEBROCHEN.“ / Glitch „DU HAST KEINE CHANCE.“ |
| 3,9–8,6 | monster_roulette | 26 Karten, schnell → langsam → abrupter Stopp bei 8,35 |
| 8,6–11,2 | subject_selected | Akte; „SPECIAL TRAIT: ONE SLIPPER“: Hausschuh, Augen im Schlitz |
| 11,2–15,0 | item_roulette | 28 Item-Karten |
| 15,0–19,5 | item_selected | HOURGLASS, „3 STOPPS“ |
| 19,5–25,0 | breakout | Kuppel 011 mit 03:17: Arme ziehen sich in den Schlitz zurück, Kuppel bleibt ganz; Kratzspuren auf dem Laborboden |
| 25,0–27,3 | run_to_exit | Notausgang, Finger rutschen unter der Tür durch |
| 27,3–29,3 | arrival | harter Schnitt: Beobachtungsturm im Mondlicht, HUD erscheint |
| 29,3–30,4 | item_first_use | Sanduhr groß, „3 STOPPS“ |
| 30,4–43,15 | missing_room | Bauplan (Ring „FEHLT“ um Sektor 03) → Regal + versteckte Tür → Raum mit Jacke, Uhr 03:17, Glühbirne → Etikett 005 groß |
| 43,15–46,8 | weakness_clue | Kreide erscheint Wort für Wort: ER GREIFT / NIE / INS LICHT. |
| 46,8–49,1 | lure | Held im Lichtkreis, die Lücke liegt im Dunkeln, Weinen |
| 49,1–53,8 | decision_lure | A „DICH BÜCKEN“ / B „IM LICHT BLEIBEN“ |
| **B** 53,8–57,5 | see_through_lure | Hausschuh vor der Lücke, Augen; Held sieht es |
| 57,5–64,9 | hunt | Glühbirne platzt (Blitz), Arme schießen hoch, Sanduhr gedreht, alles friert ein („ZEIT STEHT“), STOPPS 3 → 2 |
| 64,9–67,7 | travel | Waldstraße zur Tankstelle |
| 67,7–71,2 | counter | Arme aus dem Gully greifen bis zum Lichtrand und zucken zurück |
| 71,2–74,6 | ending | SUCCESS + Memory-Karte |
| 74,6–76,3 | another_subject | Tankstellenuhr 03:16 → 03:17, ANOTHER SUBJECT IS AWAKE. |
| 76,3–81,8 | vote | TANKSTELLE ODER STRASSE? |
| **A** 53,8–56,3 | follow_lure | Held geht ins Dunkle, bückt sich |
| 56,3–58,8 | caught | weiße Finger am Knöchel, Blackout |
| 58,8–64,7 | ending | FAILED, Warum-Zeile, Memory-Karte (ÜBERLEBENSSTRATEGIE: NICHT GEBORGEN) |
| 64,7–68,0 | vote | WAS HÄTTEST DU GETAN? |

## 6. Skript (Sprechertext; Zeiten in der Aufnahme `vo_story.mp3`)

Serien-Hook (`vo_intro.mp3`, aus Folge 1 wiederverwendet): „Ein Monster ist ausgebrochen. Du hast keine Chance. Was dich heute Nacht jagt, entscheidet der Zufall. Und was du bei dir hast, auch.“

| Take (s) | Text |
|---|---|
| 0,08–1,44 | The Underneath. |
| 1,76–5,84 | Die Sanduhr. Sie hält die Zeit an, solange der Sand fällt. |
| 6,16–11,2 | Drei Uhr siebzehn. Die Kuppel bleibt ganz. Aber unter dem Boden kratzt es. |
| 11,52–13,32 | Dann ist das Kratzen weg. |
| 13,76–15,44 | Der alte Beobachtungsturm. |
| 15,68–28,4 | Im Keller ein Bauplan. Sektor drei fehlt. Genau dort ist eine Tür, die auf keinem Plan steht. Drinnen: eine dunkelrote Kapuzenjacke. Wie deine. Auf dem Etikett: null null fünf. |
| 28,44–32,0 | An der Wand, in Kreide: Er greift nie ins Licht. |
| 32,08–34,32 | Dann weint unter den Dielen ein Kind. |
| 34,37–36,72 | Bückst du dich, oder bleibst du im Licht? |
| B 36,75–40,4 | Vor der Lücke steht ein einzelner Hausschuh. Das ist kein Kind. |
| B 40,44–47,76 | Die Glühbirne platzt. Graue Arme schießen aus dem Boden. Du drehst die Sanduhr. Alles steht still. Nur du nicht. |
| B 47,8–50,48 | Raus, zur Tankstelle. Grelles Licht. |
| B 50,52–53,84 | Die Arme greifen bis an den Rand des Lichts. Und nicht weiter. |
| B 54,16–55,72 | Du hast diese Nacht überlebt. |
| B 55,92–61,04 | Gehst du in die Tankstelle, oder zurück auf die Straße? Schreib A oder B in die Kommentare. |
| A 61,28–63,6 | Du bückst dich. Das Weinen hört auf. |
| A 63,76–65,96 | Weiße Finger greifen nach deinem Knöchel. |
| A 66,16–69,6 | Er greift nie ins Licht. Und du warst im Dunkeln. |
| A 69,68–71,68 | Du hast diese Nacht nicht überlebt. |
| A 71,76–74,4 | Was hättest du getan? Schreib es in die Kommentare. |

Die Platzierung im Film steht in `build.py` (`INTRO`, `COMMON`, `PATH_B`, `PATH_A`). Die Untertitel kommen Wort für Wort aus `words_story.json`.

## 7. Texte auf dem Bildschirm (exakt)

EIN MONSTER IST AUSGEBROCHEN. · DU HAST KEINE CHANCE. · WAS JAGT DICH HEUTE NACHT? · 26 SUBJECTS IN DATABASE · SUBJECT SELECTED (Akte) · SPECIAL TRAIT: ONE SLIPPER · WAS HAST DU BEI DIR? · 28 ITEMS IN DATABASE · ITEM SELECTED / HOURGLASS / SPECIAL ABILITY: STOPS TIME WHILE SAND FALLS · ITM-023 · … · 3 STOPPS · KUPPEL 011 · THE UNDERNEATH · 03:17 · NOTAUSGANG · KELLER · TURM 7 · UNTERGESCHOSS · BAUPLAN / SEKTOR 01–06 / FEHLT · 005 · ER GREIFT NIE INS LICHT. · WAS TUST DU? · DICH BÜCKEN / IM LICHT BLEIBEN · ZEIT STEHT · TANKSTELLE · 24 H · 03:16 → 03:17 · SURVIVAL STATUS: SUCCESS./FAILED. · DU HAST DIESE NACHT (NICHT) ÜBERLEBT. · DU HAST SEINE SCHWÄCHE GENUTZT: ER GREIFT NIE INS LICHT. / WARUM? ER GREIFT NIE INS LICHT – UND DU WARST IM DUNKELN. · MONSTER MEMORY UPDATED · ANOTHER SUBJECT IS AWAKE. · TANKSTELLE ODER STRASSE? · SCHREIB A ODER B IN DIE KOMMENTARE · FOLGE 3: 03:17 AM · THE NIGHT HAS JUST BEGUN.
HUD: UNDERNEATH + SANDUHR · 03:17 AM · PHASE · SURVIVAL / THE SECRET / THE HUNT / FINAL SURVIVAL · Minikarte (TURM → TANKSTELLE) · STOPPS ▮▮▮.

## 8. Dialoge

Keine Figur spricht. Der Erzähler spricht in der Du-Perspektive. Das „Kind“ ist nur ein Weinen (`sfx_child.mp3`, gefiltert, mit Hall unter den Dielen).

## 9. Einsatz des Gegenstands (Sanduhr, Rolle „escape“)

1. Gezeigt mit dem Nachteil „3 STOPPS“ (item_first_use, HUD-Anzeige mit 3 Balken).
2. In der Jagd gedreht: Alles friert ein, Arme und Staub stehen still, „ZEIT STEHT“, die Anzeige fällt auf 2. Nur so kommt der Held aus dem Keller.
3. Gerettet wird er aber durch die **Umgebung**: das grelle Licht der Tankstelle (Schwäche LIT FLOOR). Die Sanduhr verschafft Zeit, sie besiegt nichts.

## 10. Entscheidung und Konsequenz

| Wahl | Folge |
|---|---|
| A: DICH BÜCKEN | Du verlässt den Lichtkreis → gefasst → FAILED |
| B: IM LICHT BLEIBEN | Du siehst den Hausschuh (Besonderheit), erkennst den Lockruf → Zeitstopp → Tankstelle → SUCCESS |

## 11. Überlebens- und Scheiterbedingungen

- Überleben: Regel aus der Kreide anwenden. Nur auf erhelltem Boden bist du sicher.
- Scheitern: einmal den Kopf ins Dunkle senken.

## 12. 03:17-Hinweise und Vergangenheit des Outcast

- Die Uhr in Kuppel 011 steht auf 03:17. Die Uhr im fehlenden Raum steht auf 03:17. Die Tankstellenuhr springt am Ende von 03:16 auf 03:17.
- Sektor 03 fehlt auf dem Bauplan (`story.SECRET_ROOM[2]`).
- **Vergangenheit (genau ein Hinweis, `HERO.past_clues[2]`):** Im fehlenden Raum hängt eine zweite dunkelrote Kapuzenjacke, Etikett „005“. 005 ist die reservierte Nummer der Datenbank.

## 13. Kommentar-Fragen

- SUCCESS: „Gehst du in die Tankstelle, oder zurück auf die Straße? Schreib A oder B in die Kommentare.“ (`NEXT_QUESTION[2]`: A → gas, B → road; das entscheidet Folge 3)
- FAILED: „Was hättest du getan? Schreib es in die Kommentare.“

## 14. Monster: THE UNDERNEATH (011)

Kategorie SHADOW CREATURES · Fähigkeit WAITS BELOW · Besonderheit ONE SLIPPER · Schwäche LIT FLOOR · Lockruf: weinendes Kind unter Brettern.
Zeichnung: siehe Vorbemerkung. Farben Arm #6a7186 / dunkel #4a5064 / Fingerspitzen #f6f6f2. Gezeigt wird er erst in Teilen (Schlitz, Augen, Finger unter der Tür, Hausschuh) und ganz erst in der Jagd (57,5 s, letztes Drittel).
Abweichung: `memory.json` beschreibt die Besonderheit an einem Steg. Weil die Abstimmung zum Turm führte, steht der Hausschuh hier vor einem Spalt in den Kellerdielen. Die Szene ist dieselbe, nur der Ort ist ein anderer.

## 15. Held

THE OUTCAST, unverändert aus `outcast.py` (`K.hero_at`). Bewegungen in dieser Folge: walk, look, look_around, startle, inspect, reach (versteckte Tür), back_away, hide (A: bücken), relief, Ausdrücke focused/suspicious/shock/unsure/fear/determined. Die Sanduhr hält er erst nach der Item-Wahl.

## 16.–19. Wald, Weltkarte, Orte, räumliche Kontinuität

Die Weltkarte ist unverändert (`../05_lastnight_e01_v2/weltkarte.png`, `universe.LOCATIONS/PATHS`). Weg dieser Folge: **Labor → (Schnitt, Abstimmung) → Beobachtungsturm → Waldstraße → Tankstelle**. `test_draw` prüft, dass jeder Ortswechsel entlang der Karte geht. Den Sprung zum Startort erlaubt er nur mit `cut=True`. Die Minikarte im HUD zeigt TURM, dann TANKSTELLE.

## 20. Visuelle Kontinuität

Die Jacke im Raum hat dieselbe Farbe (#7c1820) wie die des Helden. Der Hausschuh ist in der Akte, in der Lockruf-Szene und in der Endkarte identisch (`slipper_svg`). Die Uhr ist der gleiche Baustein wie in Folge 1 (`K.clock_screen`).

## 21. Kamera, Übergänge, Sound

- Kamera: langsame Zooms auf Objekte (Bauplan, Etikett), seitliche Fahrten beim Helden, kein Zoom auf den Helden. Wackler beim Platzen der Birne, Freeze beim Zeitstopp.
- Übergänge: harte Schnitte, Blackout nach der Birne und nach dem Griff an den Knöchel, Blitz.
- Sound (neu generiert): Kratzen unter dem Boden, Kinderweinen, Zeitstopp (Bass-Sog, Uhrticken bleibt stehen), platzende Glühbirne, Neonbrummen der Tankstelle. Dazu aus Folge 1: Drone, Alarm, Tür, Lauf, Stinger, Labor- und Wald-Atmo. Synthetische UI-Töne in `mix.py` aus `ticks.json`. Die Musik liegt ca. 18–20 dB unter der Stimme.

## 22. Prompts pro Szene (nur Prompts – damit wurde nichts erzeugt)

- Turm: „flat 2D dark illustration, old wooden forest watchtower at night, cold moonlight, single red-lit window, thin black outlines, cel shading, 9:16“
- Fehlender Raum: „flat 2D, bare cellar room, single swinging bulb, dark red hoodie hanging on a hook with tag ‘005’, green digital clock 03:17, thin outlines“
- Jagd: „flat 2D, grey jointed arms with long white claws bursting from floorboards, light bulb exploding, frozen dust, thin outlines, no gore“
- Tankstelle: „flat 2D, lonely 24h gas station in a dark forest, harsh white canopy light, grey arms stopping exactly at the light’s edge“

## 23. Testprotokoll

- `python3 -m unittest test_db test_story test_memory test_draw test_hero` → 72 Tests OK (nach den Story-Änderungen).
- `build.py`: B 40 Szenen, 81,8 s / A 30 Szenen, 68,0 s. `mix.py`: Länge per ffprobe = Videolänge (81,8 / 68,0).
- `hyperframes check`: 0 Fehler. Die Warnungen sind gewollt: line_unread bei Roulette-Karten und Untertiteln (Genre-Tempo), dazu Safe-Zone und Überlappung wie in Folge 1.
- Snapshots geprüft (B: 30 Zeitpunkte, A: 8). Korrigiert: Kreide-Wörter überlappten, die Raum-Uhr lag hinter dem HUD, „3 STOPPS“ stieß an das HUD, die Tankstellen-Nahaufnahme war schief beschnitten und zeigte „03:16“ doppelt.

## 24.–25. Phasen und Staffel

ESCAPE (Labor) → SURVIVAL (Turm) → THE SECRET (fehlender Raum) → THE HUNT → FINAL SURVIVAL (Tankstelle). Folge 3 startet je nach Abstimmung an der Tankstelle (A) oder auf der Straße (B).

## 26. Ton-Verbrauch dieser Runde (ElevenLabs)

1 Sprachaufnahme (`eleven_v4`, Viktor, `generations_count` 1, ca. 584 Credits), 5 Soundeffekte (je ca. 8 Credits), 1 Transkription (0 Credits). Zusammen ca. **626 Credits**. Vorher waren ca. 21.900 Credits frei. Keine Generierung wurde wiederholt.

## 27. Monster Memory

- Startakte: SPECIAL TRAIT ONE SLIPPER sichtbar, THREAT/WEAKNESS UNKNOWN.
- SUCCESS schaltet frei: Aussehen, Besonderheit, Verhalten, Fähigkeiten, Schwäche, erste Sichtung, Überlebensstrategie. Gesperrt bleiben SPUREN, GEHEIMNIS und 03:17-VERBINDUNG.
- FAILED: dasselbe ohne Überlebensstrategie („NICHT GEBORGEN“).
- Gespeichert ist der kanonische Weg B: `memory.py --record 06_lastnight_e02/episode.json`.
