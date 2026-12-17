# THE LAST NIGHT – 03:17 AM · Folge 1 (v2): THE ESCAPE

> Interaktives Survival-Horror-Universum · TikTok 9:16 (1080×1920) · Deutsch
> Diese Folge: **THE FACELESS (003)** + **ORTUNGSGERÄT**
> Zwei fertige Videos aus **einem** Build:
> - `renders/lastnight_e01_v2_SUCCESS_DE.mp4`: Entscheidung B, 126 s
> - `renders/lastnight_e01_v2_FAILED_DE.mp4`: Entscheidung A, 72 s

---

## Ehrliche Vorbemerkungen

- **Kein neues Originalvideo angehängt.** Mit dieser Nachricht kam kein neues Video. Analysiert wurde das bestehende Projekt (Folge 1 v1 in `videos/04_lastnight_e01/`, Serien-Bibel, Skill) und die drei früheren Referenzvideos.
- **Was wirklich produziert ist:** beide Videos oben (fertig gerendert, mit Ton), die Weltkarte `weltkarte.png` und alle Bausteine im Code.
- **Was nur Prompt ist:** Die Bild- und Animations-Prompts in Abschnitt 22 sind Texte für andere KI-Tools. Mit ihnen wurde **nichts** erzeugt. Die Animation im Video ist mit HyperFrames/GSAP aus eigenen SVG-Zeichnungen gebaut.
- **Keine erfundenen Zugangsdaten.** Ton über das verbundene ElevenLabs-Konto, sonst nur lokale Werkzeuge (HyperFrames 0.10.46, FFmpeg, Python, Playwright).
- **Andere Monster/Item-Kombinationen** sind als Logik fertig (`universe.COUNTER`, `story.plan_episode`). Ihnen fehlen aber Sprechertext und Szenen-Bausteine. Der Build bricht mit einer klaren Meldung ab (siehe Abschnitt 27).

---

## 1. Projekt-Analyse: Was war da, was ist neu

| Bereich | vorher (v1, Folge 04) | jetzt (v2, Folge 05) |
|---|---|---|
| Ablauf | Ausbruch → Auswahl → Geschichte im Labor | 03:17-Gang → Alarm → **Monster-Wahl** → Ausbruch **des gewählten** Monsters → Notausgang → **Item-Wahl** → **Wald** |
| Schauplatz | nur Labor | Labor ist nur der Start. Hauptwelt: Wald mit fester Karte (13 Orte) |
| Auswahl | im Build fest verdrahtet | einmal gewählt, gespeichert in `episode.json` (`EpisodeState`, wird nie neu gefragt: `SelectionLocked`) |
| Story | lineares Skript | Beat-Plan aus `story.plan_episode(state)`. Jeder Beat hat Ort, Phase, Hinweis und Item-Einsatz |
| Enden | eines | SUCCESS / FAILED. Folgen logisch aus der Entscheidung `e1_lure` (`story.resolve_ending`) |
| Bausteine | alles in einer build.py | wiederverwendbar: `_serie/kit.py` (Timeline, Held, Labor, Auswahl), `_serie/forest.py` (Wald-Sets), `_serie/cast.py` (Monster und Items) |
| Tests | 12 Logik-Tests | 12 Logik-Tests (OK) plus Build-Prüfung: Jeder Beat braucht einen Baustein, sonst Abbruch |

Die Architektur wurde **nicht umgeworfen**. Die bewährten Teile aus v1 (Held-Rig, Kuppeln, Swipe, Mix) wurden in `kit.py` ausgelagert. v1 bleibt unverändert reproduzierbar.

## 2. Dateistruktur

```
videos/_serie/
  cast.py            Monster 001–004 + 4 Items (flashlight, mirror, keycard, tracker) als SVG
  film.py            Held "The Sleepwalker" (Rig, Ausdrücke)
  kit.py             Timeline-Helfer, Held-Platzierung, Labor-Sets, Kuppeln, Auswahl-Mechanik, CSS
  forest.py          Wald, Bunker, Rangerhaus innen/außen, Hütte, Baum, See+Steg, Turm, Tonband, Logbuch, Weltkarte
  lastnight/
    universe.py      Kanon: Held, 4 Monster (Design, Fähigkeit, Schwäche), 4 Items, 13 Orte, Wege, Staffel
    story.py         EpisodeState, Entscheidungen, plan_episode(), resolve_ending(), Köder/Vertrauen, Folge-2-Frage
    test_story.py    12 Tests
videos/05_lastnight_e01_v2/
  episode.json       {"monster":"faceless","item":"tracker","decisions":{"e1_lure":"B"}}  → SUCCESS
  episode_A.json     dasselbe mit "A"                                                     → FAILED
  build.py           liest den Zustand, baut jeden Beat mit b_<beat_id>(), schreibt index.html + assets/plan.json
  mix.py             Ton-Mix (Sprecher, Mutterstimme, SFX, Wald-/Labor-Atmo, Drone, UI-Ticks) → assets/mix.m4a
  weltkarte.png      feste Weltkarte
  renders/           die zwei fertigen MP4
```

**Bauen:**
```
python3 build.py --mix                  # SUCCESS-Fassung
python3 build.py episode_A.json --mix   # FAILED-Fassung
npx --yes hyperframes@0.10.46 render -o renders/raw.mp4
```

## 3. Auswahl-Logik (höchste Priorität)

- **Genau zwei Auswahlen**, jede genau **einmal**:
  1. **CHOOSE YOUR MONSTER** (8,1–15,9 s): Kamera-Swipe durch die 4 Kuppeln wie ein Spielmenü. Dann eine Roulette-Totale, die auf Kuppel 003 landet: „GEWÄHLT“.
  2. **CHOOSE YOUR ITEM** (23,6–31,4 s): Karussell mit 4 Karten, Swipe, Landung auf dem Ortungsgerät, Stempel.
- Gespeichert als fester Folgen-Zustand in `episode.json`. `EpisodeState` wirft `SelectionLocked`, wenn ein Wert ein zweites Mal gesetzt werden soll. Es wird nie neu gefragt.
- **Das gewählte Monster jagt dich die ganze Folge.** Ausbruch, Wald, Rangerhaus-Tür, Hütte und Steg zeigen alle THE FACELESS. Das HUD oben links zeigt dauerhaft „FACELESS + ORTUNGSGERÄT“.
- **Das gewählte Item wird aktiv benutzt** (Abschnitt 9). Der Held trägt es **erst nach** der Item-Wahl. Davor hat er nichts in der Hand (geprüft auf den Probebildern).

## 4. Geschichte (Kurzfassung)

03:17 Uhr. Du wachst im Labor B-7 auf, Alarm, ein Monster bricht aus. Du wählst die Kuppel – THE FACELESS. Das Glas zerspringt, er sieht dich, du rennst zum Notausgang. Im Notfallschrank ist Zeit für eins: das Ortungsgerät. Draußen Nebelwald. Das Gerät piept: der rote Punkt ist hinter dir. Dann ruft die Stimme deiner Mutter deinen Namen. **Folgst du der Stimme oder dem Gerät?**

- **B (Gerät):** Stimme und Punkt kommen von derselben Seite – du rennst in die andere Richtung. Im Rangerhaus findest du unter dem Boden eine Kiste mit Karte, Tonband und Logbuch. Das Logbuch verrät die Schwäche: *Er folgt jeder Stimme, die er hört.* Die Karte zeigt ZONE 03:17 und eine Notiz „KUPPEL ÖFFNEN 03:17 – BEFEHL DR. W.“: Der Ausbruch war kein Unfall. Die Mutterstimme an der Tür, der Punkt an der Tür. Flucht durch den Hinterausgang, die Hütte ist verschlossen, Abkürzung unter dem umgestürzten Baum. Am See hast du den Plan: Du sprichst aufs Tonband „Hier bin ich“, legst es ans Ende des morschen Stegs und versteckst dich. Der Punkt folgt der Aufnahme, das Holz bricht, der See wird still. **SURVIVAL STATUS: SUCCESS.** Dann piept das Gerät noch einmal: ein neuer Punkt beim Beobachtungsturm. **ANOTHER SUBJECT IS AWAKE.**
- **A (Stimme):** Du folgst der Stimme in den Nebel. Da steht jemand. „Schatz?“ – „Mama?“ Sie dreht sich um. Sie hat kein Gesicht. **SURVIVAL STATUS: FAILED.** *Warum? Der rote Punkt war die ganze Zeit bei der Stimme.*

## 5. Szenenablauf mit Zeiten (SUCCESS-Fassung, 126,0 s)

| Zeit (s) | Beat | Ort | Phase | Inhalt | Kamera |
|---|---|---|---|---|---|
| 0,0–3,0 | corridor_317 | Labor | ESCAPE | dunkler Gang, Uhr 03:17, Held wacht auf | langsamer Push |
| 3,0–5,6 | alarm_hook | Labor | ESCAPE | rote Lichter: „EIN MONSTER BRICHT AUS.“ | Wackeln bei Alarm |
| 5,6–8,1 | give_up | Labor | ESCAPE | Glitch: „DU KANNST JETZT SCHON AUFGEBEN.“ | statisch, Glitch-Balken |
| 8,1–15,9 | select_monster | Kuppelhalle | ESCAPE | 3 Swipes (8,95 / 9,75 / 10,55), Roulette-Totale, Landung 13,75, „GEWÄHLT“ | horizontaler Kamera-Swipe |
| 15,9–20,0 | breakout | Kuppelhalle → Gang | ESCAPE | Riss 16,15, Bersten 16,95, Splitter, Warnung, „Er hat dich gesehen“, „LAUF!“ | Shake, Zoom-in, Speed-Lines |
| 20,0–23,6 | run_to_exit | Gang → Notausgang | ESCAPE | Rennen, Notfallschrank öffnet bei „Zeit“ | Verfolgung |
| 23,6–31,4 | select_item | Notausgang | ESCAPE | Karussell, Swipes 25,85 / 26,6 / 27,35, Landung 28,15, Stempel | Swipe |
| 31,4–37,8 | forest_arrival | Bunker → Nebelwald | SURVIVAL | Bunkertür springt auf, Waldweg, Nebel | Totale, Fog-Drift |
| 37,8–41,9 | item_ping | Nebelwald | SURVIVAL | Gerät groß: Punkt „HINTER DIR“, Faceless am Bunker | Gerät in der Hand |
| 41,9–48,5 | lure | Nebelwald | SURVIVAL | Stimme der Mutter, Schallwellen von links | Held halbnah |
| 48,5–53,8 | decision_lure | Nebelwald | SURVIVAL | Karten A/B, Countdown 51,4, Ergebnis-Stempel | statisch (HUD blendet aus) |
| 53,8–58,0 | see_through_lure | Nebelwald | SURVIVAL | Gerät: Stimme und Punkt dieselbe Seite: „SELBE RICHTUNG“ | Gerät |
| 58,0–60,5 | ranger_house | Rangerhaus außen | SURVIVAL | Held rennt nach rechts zum Haus | Totale |
| 60,5–66,9 | hidden_box | Rangerhaus innen | SURVIVAL | Gerät piept, Bodenluke, Kiste: Karte, Tonband, Logbuch | Draufsicht, Push |
| 66,9–74,0 | logbook | Rangerhaus | SURVIVAL | Logbuch: „ER FOLGT JEDER STIMME“, Stempel „SCHWÄCHE GEFUNDEN“ | Insert |
| 74,0–78,9 | map_zone | Rangerhaus | THE SECRET | Karte: ZONE 03:17 pulsiert, Notiz „BEFEHL DR. W.“ | Push auf Zone |
| 78,9–83,1 | at_the_door | Rangerhaus | THE HUNT | Mutterstimme hinter der Tür, Punkt „AN DER TÜR“ | Gerät / Tür |
| 83,1–85,25 | chase | Nebelwald | THE HUNT | Hinterausgang, Rennen | Verfolgung |
| 85,25–88,35 | hut_locked | Hütte | THE HUNT | Schloss rüttelt, Graffiti 03:17 | Halbnah |
| 88,35–92,25 | shortcut | Umgestürzter Baum | THE HUNT | Kriechen unter dem Baum, Faceless dahinter | Seitlich |
| 92,25–95,85 | lake_plan | See | FINAL SURVIVAL | morscher Steg, Bootshaus. „Jetzt hast du einen Plan.“ | Totale |
| 95,85–108,25 | trap | See | FINAL SURVIVAL | Aufnahme REC, Band auf den Steg, PLAY, verstecken, Punkt folgt, Faceless läuft den Steg | Insert → Gerät → Totale |
| 108,25–112,15 | jetty_breaks | See | FINAL SURVIVAL | Holz bricht, Wellenringe, See still, Punkt weg | Totale, Shake |
| 112,15–115,7 | ending | – | – | **SURVIVAL STATUS: SUCCESS.** / DU HAST DIESE NACHT ÜBERLEBT. / Grund | statisch |
| 115,7–120,55 | another_subject | See | – | neuer Punkt beim Turm, Glitch: **ANOTHER SUBJECT IS AWAKE.** | Gerät |
| 120,55–126,0 | vote | – | – | Kommentar-Frage A/B, „FOLGE 2: THE MISSING ROOM“ | statisch |

**FAILED-Fassung (72,2 s):** bis 53,8 s identisch, dann:

| Zeit (s) | Beat | Inhalt |
|---|---|---|
| 53,8–57,9 | follow_lure | Du folgst der Stimme tiefer in den Nebel |
| 57,9–63,5 | caught | Silhouette, „Schatz?“ geflüstert, „Mama?“, sie dreht sich um: kein Gesicht. Schwarzblende 62,4 (nicht blutig) |
| 63,5–68,6 | ending | **SURVIVAL STATUS: FAILED.** / DU HAST DIESE NACHT NICHT ÜBERLEBT. / „WARUM? DER ROTE PUNKT WAR DIE GANZE ZEIT BEI DER STIMME.“ plus Gerät mit Punkt |
| 68,6–72,2 | vote | „WAS HÄTTEST DU GETAN?“ A/B |

## 6. Skript (Sprechertext mit Zeiten im Film)

Sprecher: **„Viktor“** (ElevenLabs v4), ruhig, tief, Hörbuch-Ton. Mutter: **„Laura Mondschein“**.

| Film-Zeit | Text |
|---|---|
| 0,90 | Drei Uhr siebzehn. |
| 3,25 | *(Hook)* Ein Monster bricht aus. |
| 5,75 | Du kannst jetzt schon aufgeben. |
| 8,30 | Vier Kuppeln. Wähle ein Monster. |
| 14,10 | The Faceless. |
| 16,85 | Glas zerspringt. |
| 18,15 | Er hat dich gesehen. |
| 19,40 | Lauf. |
| 20,30 | Notausgang. Ein Notfallschrank. Zeit für eins. |
| 23,80 | Jetzt wähle, was du mitnimmst. |
| 28,40 | Das Ortungsgerät. Es zeigt, wo er wirklich ist. |
| 33,20 | Wald. Nebel. Stille. Du glaubst, du hast es geschafft. Dann piept das Gerät. Ein roter Punkt. Er ist dir gefolgt. Jemand ruft deinen Namen mit der Stimme deiner Mutter. |
| 45,00 | **MUTTER:** „Schatz? Wo bist du? Komm her zu mir.“ |
| 48,60 | Folgst du der Stimme oder dem Gerät? |

**Weg B (SUCCESS):**

| Film-Zeit | Text |
|---|---|
| 53,80 | Die Stimme kommt von links, der rote Punkt auch. Du rennst nach rechts. Ein altes Rangerhaus. Das Gerät piept. Unter dem Boden eine Kiste, eine Karte, ein Tonband und das Logbuch des Rangers. Letzter Eintrag drei Uhr siebzehn. Er ruft mit Stimmen, die du liebst, und er folgt jeder Stimme, die er hört. Auf der Karte Zone drei siebzehn. Das Labor war schon lange vor dir hier. Der Punkt ist an der Tür. |
| 80,60 | **MUTTER (durch die Tür, minimal zu tief):** „Mach auf, Schatz. Ich bin's.“ |
| 83,10 | Hinterausgang durch den Nebel. Die Hütte verschlossen. Der Punkt kommt näher. Unter dem umgestürzten Baum eine Lücke. Du kriechst hindurch. Der See. Ein morscher Steg. Jetzt hast du einen Plan. Du sprichst aufs Band: „Hier bin ich. Ans Ende des Stegs. Play.“ Und du versteckst dich. |
| 102,0 | **TONBAND:** »Hier bin ich.« (zweimal) |
| 103,85 | Der rote Punkt folgt der Stimme auf den Steg. Weiter, weiter. Das Holz bricht. Der See wird still. Der Punkt ist weg. Du hast diese Nacht überlebt. |
| 115,70 | Dann piept das Gerät noch einmal. Ein neuer Punkt beim alten Beobachtungsturm. Gehst du zum Turm oder in Zone drei siebzehn? Schreib A oder B in die Kommentare. |

**Weg A (FAILED):**

| Film-Zeit | Text |
|---|---|
| 53,80 | Du folgst der Stimme tiefer in den Nebel. Da steht jemand. Mama? |
| 58,25 | **MUTTER (geflüstert):** „Schatz?“ |
| 59,50 | Sie dreht sich um. Sie hat kein Gesicht. |
| 63,50 | Du hast der Stimme geglaubt, nicht dem Gerät. Du hast diese Nacht nicht überlebt. |
| 68,60 | Was hättest du getan? Schreib es in die Kommentare. |

## 7. Texte auf dem Bildschirm (exakt)

- „03:17“ (Wanduhr), „EIN MONSTER BRICHT AUS.“, „DU KANNST JETZT SCHON AUFGEBEN.“
- „CHOOSE YOUR MONSTER“ / „WÄHLE DEIN MONSTER · NUR EINMAL“ / „ES JAGT DICH DIE GANZE NACHT“; Info-Panel je Kuppel (Name, ID, Fähigkeit); „GEWÄHLT“
- „KUPPEL 003 · THE FACELESS“, „WARNUNG – KUPPEL 003 · EINDÄMMUNG VERLETZT“, „LAUF!“
- „NOTAUSGANG“, „NOTFALLSCHRANK“
- „CHOOSE YOUR ITEM“ / „NUR EINS · KEIN ZURÜCK“; Karten mit Tags: „LICHT ZEIGT SPUREN. BLENDET.“ · „ZEIGT, WAS HINTER DIR STEHT.“ · „ÖFFNET JEDE LABOR-TÜR.“ · „ZEIGT, WO ES WIRKLICH IST.“
- HUD: „FACELESS + ORTUNGSGERÄT“, „03:17 AM“ (blinkt), „PHASE · …“, Minikarte mit Ortsnamen
- Gerät-Labels: „HINTER DIR“, „SELBE RICHTUNG“, „AN DER TÜR“, „TURM“
- „WAS TUST DU?“ / A „DER STIMME FOLGEN“ / B „DEM GERÄT VERTRAUEN“
- „RANGER STATION 7“, Logbuch-Zeilen, „SCHWÄCHE GEFUNDEN“, Karte „FORSTGEBIET B-7 · STAND 1987“, „ZONE 03:17“, „DO NOT ENTER“, Notiz „KUPPEL ÖFFNEN 03:17 / BEFEHL DR. W.“
- Tonband „RANGER · BAND 7“ mit REC / PLAY / STOP
- Ende A: „SURVIVAL STATUS: SUCCESS.“ „DU HAST DIESE NACHT ÜBERLEBT.“ „DU HAST SEINE SCHWÄCHE GENUTZT: ER FOLGT JEDER STIMME.“ „ANOTHER SUBJECT IS AWAKE.“
- Ende B: „SURVIVAL STATUS: FAILED.“ „DU HAST DIESE NACHT NICHT ÜBERLEBT.“ „WARUM? DER ROTE PUNKT WAR DIE GANZE ZEIT BEI DER STIMME.“
- Schluss: „SCHREIB A ODER B IN DIE KOMMENTARE“ / „FOLGE 2: THE MISSING ROOM“ / „THE NIGHT HAS JUST BEGUN.“

Untertitel: wortgenau aus der Scribe-Transkription. Höchstens 4 Wörter pro Gruppe, Schlüsselwörter rot. Mutterstimme kursiv rosa, Tonband grün. Wenn „LAUF!“ groß im Bild steht, gibt es keinen doppelten Untertitel.

## 8. Dialoge

Nur die Mutterstimme spricht, und es ist **nie** die Mutter: Es ist der Faceless.
- Ruf im Wald: „Schatz? Wo bist du? Komm her zu mir.“ (normal, warm)
- An der Tür: „Mach auf, Schatz. Ich bin's.“ (Tiefpass, etwas zu tief → „minimal falsch“)
- Weg A, Flüstern: „Schatz?“ (zu tief, mit Echo)
- Held: keine Stimme. Der Erzähler spricht in Du-Form. Einzige Ausnahme ist die Tonband-Aufnahme »Hier bin ich.«

## 9. Einsatz des Gegenstands (Ortungsgerät)

| Zeit | Einsatz | Wirkung auf die Geschichte |
|---|---|---|
| 37,8 | Punkt erscheint „HINTER DIR“ | zeigt: er ist dir gefolgt |
| 53,8 | Stimme links, Punkt links | **Entlarvt die Stimme.** Du rennst nach rechts |
| 60,5 | piept über dem Boden | findet die versteckte Kiste |
| 78,9 | Punkt „AN DER TÜR“ | du weißt, wer klopft. Flucht durch den Hinterausgang |
| 103,85 | Punkt folgt dem Tonband auf den Steg | Timing der Falle |
| 108,25 | Punkt verschwindet | Beweis: er ist im See |
| 115,7 | neuer Punkt beim Turm | Cliffhanger und Folge-2-Frage |
| Weg A | Punkt war die ganze Zeit bei der Stimme | Erklärt das FAILED-Ende |

## 10. Entscheidungspunkte und Konsequenzen

| ID | Frage | A | B | Konsequenz |
|---|---|---|---|---|
| e1_lure (in der Folge) | Folgst du der Stimme oder dem Gerät? | Stimme folgen | Gerät vertrauen | A → gefangen, FAILED. B → Rangerhaus, Schwäche, Falle, SUCCESS |
| Folge-2-Frage (`story.NEXT_QUESTION[1]`, Kommentare) | Gehst du zum Turm oder in Zone 03:17? | Zum Beobachtungsturm | In Zone 03:17 | A: Folge 2 beginnt am Turm. B: Folge 2 beginnt am unterirdischen Zugang. Die Mehrheit der Kommentare entscheidet und wird in die `episode.json` von Folge 2 eingetragen |

Die Konsequenzen sind in `story.TRUST` / `story.LURES` hinterlegt (welche Wahl bei welchem Monster/Item-Paar „richtig“ ist) und werden in `resolve_ending()` ausgewertet.

## 11. Überlebens- und Scheiterbedingungen

- **SUCCESS:** Das Item wurde gegen die Fähigkeit eingesetzt (Gerät statt Stimme), **und** die Schwäche wurde gefunden (Logbuch) **und** genutzt (Tonband-Falle).
- **FAILED:** Du hast der Fähigkeit des Monsters nachgegeben (der Stimme geglaubt), obwohl das Item die Wahrheit zeigte.
- Beides ist im Bild begründet: Bei SUCCESS gibt es die Zeile „DU HAST SEINE SCHWÄCHE GENUTZT“, bei FAILED „WARUM? …“ plus das Gerät.
- Keine Gewalt-Details: Das Monster fällt in den See bzw. es folgt eine Schwarzblende.

## 12. Versteckte Hinweise auf das 03:17-Geheimnis

1. Wanduhr im Gang: 03:17.
2. HUD-Uhr bleibt die ganze Folge auf 03:17 (die Zeit läuft nicht weiter).
3. Logbuch: „LETZTER EINTRAG · 03:17“.
4. Rotes Graffiti „03:17“ an der verschlossenen Hütte.
5. Karte: ZONE 03:17 – DO NOT ENTER, „Stand 1987“ → „Das Labor war schon lange vor dir hier.“
6. Notiz: „KUPPEL ÖFFNEN 03:17 – BEFEHL DR. W.“ → **Der Ausbruch war kein Unfall.**
7. Neuer Punkt beim Turm → ein weiteres Versuchsobjekt ist wach.

## 13. Kommentar-Fragen

- SUCCESS: „Gehst du zum Turm oder in Zone 03:17? Schreib A oder B in die Kommentare.“
- FAILED: „Was hättest du getan? Schreib es in die Kommentare.“
- Für den angepinnten Kommentar: „Welches Monster soll in Folge 4 als ZWEITES ausbrechen? 001, 002 oder 004?“

## 14. Die 4 Monster (feste Designs, Kanon in `universe.py`)

| | 001 THE SMILER | 002 THE ANTLER | 003 THE FACELESS | 004 THE CRAWLER |
|---|---|---|---|---|
| Aussehen | sehr dünner schwarzer Schatten-Mensch, überlange Arme und Finger, riesiges weißes Grinsen mit Zähnen, winzige weiße Augen | großer schwarzer Humanoid, riesiges verzweigtes Geweih, leuchtend blaue Augen, lange Arme | 2,6 m, glatter weißer Eikopf, schwarzer Anzug, weißes Hemd, Krawatte, überlange Finger | großer runder blasser Kopf, kleine schwarze Augen, sechs sehr lange Spinnenbeine, Knie über dem Kopf |
| Fähigkeit | erscheint auf Kameras, wo er nicht ist | hört jede Bewegung, auch aus der Ferne | ahmt vertraute Stimmen nach | kriecht durch jede Engstelle und taucht überall auf |
| Schwäche | kann sich nicht bewegen, solange ihn ein Mensch mit eigenen Augen ansieht | blind: Wer völlig still bleibt, existiert nicht; fremde Geräusche lenken ihn ab | muss jeder Stimme folgen, auch einer Aufnahme | meidet offenes Wasser |
| Bewegung | Kopf zuckt ruckartig, bewegt sich nur, wenn niemand hinsieht | steht reglos, Geweih schwenkt, schnellt bei Geräuschen vor | kaum Bewegung, Kopf neigt sich langsam, lautlos | Beine wellen nacheinander, zwängt sich durch Rohre und Schächte |
| Ton | zu langes Kichern, Bildschirm-Rauschen | Äste knacken, tiefes Schnauben, Klicken | keine Schritte; Stimmen minimal falsch; nasses Klicken | trockenes Trippeln, Kratzen in Rohren |

Farben, Gesicht und Animationen stehen vollständig in `universe.MONSTERS[...]`. Zeichnungen: `cast.monster(...)`, Modellblatt: `_serie/modelsheet.png`.

**THE FACELESS in dieser Folge:**
- Animationen: Kopf neigt sich (18,1 s, Tür, Steg), Augen glühen beim Jagen, Finger krümmen sich, lautloses Erscheinen (Bunker, Baum, Steg).
- Ton: `sfx_faceless` (nasses Klicken, Atem) bei jedem Auftritt. Keine Schritte.

## 15. Held: Referenz, Bewegung, Ausdrücke

- **THE SLEEPWALKER**, immer identisch: großer runder weißer Kopf, kleine schwarze ovale Augen mit müden Lidern, roter Schlafanzug (#d0313b) mit hellen Streifen, rote Schlafmütze mit rosa Bommel, rote Hausschuhe, dicke schwarze Kontur, keine Schatten. Referenz: `_serie/sleepwalker.png`.
- **Regel:** nur als Ganzes skalieren, nie Proportionen ändern. Nahaufnahmen zeigen dieselbe Figur größer.
- **Ausdrücke:** neutral, unsure, fear, shock, closed, relief. In dieser Folge: shock (Ausbruch), fear (Flucht), unsure (Wald, Rangerhaus).
- **Bewegungen:** gehen, rennen (Schritt 0,18–0,2 s), umsehen (`look`), zittern (`tremble`), kriechen/ducken, sitzen, Gerät halten (`item=`, erst nach der Item-Wahl!).

## 16. Wald-Konzept

Flacher 2D-Stil wie das Labor: dunkle entsättigte Blautöne, Mond, drei Tannen-Ebenen (fern/mittel/vorn), Bodennebel-Bänder, die langsam driften, Büsche, die rascheln, ab und zu ein Zweig. Lebendige Natur: Nebel bewegt sich immer, Grillen und Wind in `sfx_forest`, Mond kalt, Wasser mit Wellenringen. Wärme gibt es nur im Rangerhaus (Lampe), Rot nur für Gefahr (Punkt, Graffiti, Zone).

## 17. Weltkarte

![Weltkarte](weltkarte.png)

Feste Karte aus `universe.LOCATIONS` und `universe.PATHS`. Dieselben Koordinaten steuern die Minikarte im HUD. Der Punkt wandert pro Beat zum richtigen Ort. Das Zone-X erscheint erst, nachdem der Held die Karte gefunden hat.

## 18. Orte (13)

Labor B-7 · Notausgang (Bunker im Hang) · Nebelwald · Verlassene Waldstraße · Altes Rangerhaus (Station 7) · Verfallene Hütte · Umgestürzter Baum (Abkürzung) · Dunkler See mit Steg und Bootshaus · Alter Beobachtungsturm · Verlassene Tankstelle · Versteckter Forschungskomplex · Unterirdischer Zugang · ZONE 03:17.

Folge 1 besucht: Labor → Notausgang → Nebelwald → Rangerhaus → Hütte → Baum → See. Turm und Zone sind gesetzt für Folge 2.

## 19. Räumliche Kontinuität

- Der Weg in Folge 1 folgt exakt den Kartenwegen (Nebelwald → Rangerhaus → Hütte → Baum → See). Die Minikarte beweist es.
- Die Stimme kommt **von links**, der Held rennt **nach rechts**. Auf der Karte liegt das Rangerhaus rechts vom Nebelwald.
- Der Turm liegt links oberhalb vom See. Der neue Punkt erscheint auf dem Gerät oben links.
- Uhrzeit bleibt 03:17. Der Mond steht immer oben rechts.

## 20. Visuelle Kontinuität

Gleiche Strichstärke (8–12 px, #111), gleiche Paletten (Labor: Grau/Rot/Grün; Wald: Nachtblau/Nebel; Innen: Holzbraun/Warmlicht), gleiche Schrift (Montserrat 900 für Bildschirmtext, Special Elite für Papier), gleiches HUD, Filmkorn über allem, Vignette in jeder Szene.

## 21. Kamera, Übergänge, Soundeffekte

- **Kamera:** langsame Pushes (1.0 → 1.08), Swipes in Menüs, Shake bei Riss/Bersten/LAUF/Steg, Draufsicht in die Kiste, Gerät-Nahaufnahmen „in der Hand“ mit leichtem Pendeln. Keine Zooms auf den Helden (alte Regel).
- **Übergänge:** harte Schnitte auf Sprecher-Wörter. Weißblitz plus Rotblitz beim Bersten, Schwarzblende bei FAILED, Glitch bei „ANOTHER SUBJECT IS AWAKE“, Kamera-Swipe zwischen Auswahl-Karten.
- **Sound** (Mix: Sprecher +4 dB, Lautheit −14 LUFS):
  - Labor-Atmo bis zum Bunker, danach Wald-Atmo (in der Endkarte leiser), Drone darunter
  - SFX: Alarm, Glas-Riss, Splittern, Tür, Lichter, Stings, Faceless-Klicken, Rennen, Rascheln, Schloss-Rütteln, Notausgang, Tonband, Steg-Bruch
  - synthetische UI-Ticks und Pieps, wortgenau gesetzt

## 22. Prompts pro Szene (nur Prompts – damit wurde nichts erzeugt)

Stil-Präfix für alle Prompts: *„flat 2D cartoon, simple shapes, thick black outlines, no shading, dark desaturated palette, red warning lights, green displays, fog, 9:16 vertical, no photorealism, no 3D, no anime“*.
Held-Zusatz: *„round white head, small tired black oval eyes, red pajamas with white stripes, red striped sleep cap with pink pom-pom, red slippers“*.

| Szene | Bild-Prompt | Animations-Prompt |
|---|---|---|
| Gang 03:17 | dark lab corridor, green wall clock showing 03:17, red beacons, hero waking up at the end | slow push-in, beacons pulse, hero blinks twice |
| Alarm | same corridor flooded red, warning text | red light pulses 0.5 s, camera shake on each pulse |
| Monster-Wahl | four glass domes in a dark hall, each with a different creature, game-menu UI | camera swipes left between domes, highlight frame pops, roulette slows down and lands |
| Ausbruch | faceless tall man in black suit inside cracking glass dome | crack line draws, glass explodes outward, smoke puffs, red flash |
| Notausgang | emergency exit door with green sign, red emergency locker with four items | hero runs in from left, locker door swings open, items pop in |
| Item-Wahl | four cards: flashlight, cracked mirror, keycard, radar tracker | carousel swipe, the tracker card glows and scales up, stamp |
| Wald | concrete bunker door in a hillside, foggy pine forest, full moon | door bursts open, fog drifts, hero walks into the forest |
| Gerät | radar tracker in hand, red dot behind | sweep rotates, red dot pulses, device beeps |
| Mutterstimme | hero alone on a forest path, sound waves from the left | waves pulse, hero turns his head left |
| Rangerhaus | wooden ranger cabin "RANGER STATION 7", warm window | hero runs in from left, door opens |
| Kiste | top view of a floor box: map, tape recorder, logbook | items pop in one by one |
| Logbuch | old logbook page, typewriter lines, red last entry 03:17 | lines write themselves, red underline, stamp |
| Karte | old forest map, red circle ZONE 03:17, pinned note | camera pushes onto the zone, circle pulses |
| Tür | inside the cabin, door, hero frozen | doorknob turns slowly, hero trembles |
| Hütte | locked wooden hut, red graffiti 03:17 | lock rattles, hero looks back |
| Baum | fallen tree with a gap underneath, tall faceless figure behind | hero crawls through, figure appears silently |
| See | dark lake, rotten jetty, boathouse, moon | water ripples, fog drifts |
| Falle | tape recorder on the end of the jetty | REC light blinks, reels turn, the figure walks onto the jetty |
| Steg bricht | jetty planks snapping | planks fall, ripples spread, then calm water |
| SUCCESS | black screen with green glow, status text | text pops, soft glow pulse |
| Another Subject | tracker with a new red dot near a watchtower | glitch RGB split on the text |
| FAILED-Weg | silhouette of a woman in the fog, then a blank white egg-shaped face | silhouette turns slowly, cut to black |

## 23. Testprotokoll (Kapitel 17)

| Prüfpunkt | Ergebnis | Wie geprüft |
|---|---|---|
| Monster-Auswahl funktioniert einmal | ✔ | `EpisodeState`: zweites Setzen → `SelectionLocked` (Test). Im Video gibt es nur eine Monster-Wahl |
| Item-Auswahl funktioniert | ✔ | Test plus Video 23,6–31,4 s |
| Item hat Einfluss | ✔ | 8 aktive Einsätze (Abschnitt 9). Ohne Gerät keine Kiste, keine Falle |
| Konsistenz | ✔ | Held erst nach der Wahl mit Gerät (Probebilder 18,8 / 19,7 / 20–23 s), gleiches Monster überall, HUD |
| Geschichte außerhalb des Labors | ✔ | ab 31,4 s nur Wald (SUCCESS: 95 von 126 s) |
| Logische Verbindungen | ✔ | Logbuch → Schwäche → Tonband-Falle. Karte → Zone → Folge-2-Frage |
| Enden funktionieren | ✔ | beide gerendert aus `episode.json` / `episode_A.json` |
| Entscheidungen haben Folgen | ✔ | e1_lure bestimmt das Ende. e2_route startet Folge 2 |
| `python3 -m unittest test_story` | ✔ | 12 Tests OK |
| `hyperframes check` | ✔ | 0 Fehler. Nur Warnungen zu kurzen Labels und kleinen Requisiten-Texten |

## 24. Phasen-Reihenfolge (Abweichung, bewusst)

Die Vorlage listet ESCAPE → SURVIVAL → THE HUNT → THE SECRET → FINAL. In der Folge steht **THE SECRET vor THE HUNT**: Erst die Karte (Geheimnis), dann klopft die Stimme an die Tür und die eigentliche Jagd beginnt. So hat die Jagd einen Grund und der Plan am See baut auf dem gefundenen Wissen auf. Pro Folge lässt sich die Reihenfolge in `story.plan_episode` ändern.

## 25. Staffel 1 (8 Folgen)

1 THE ESCAPE · 2 THE MISSING ROOM · 3 03:17 AM · 4 THE SECOND MONSTER · 5 THE WRONG FILE · 6 THE CITY · 7 THE SURVIVOR · 8 THE TRUTH. Pro Folge stehen Ort, Beat und Hinweis in `universe.SEASON`.

## 26. Ton-Verbrauch dieser Runde (ElevenLabs)

Etwa 1.606 Credits: Sprecher 847, Mutter 73, 8 Wald-SFX ca. 95, Scribe-Transkription 591. Jede Generierung lief einmal, ohne Wiederholungen.

## 27. Andere Monster/Item-Kombinationen – was fehlt

Logik **fertig**: Für alle 16 Paare steht der Gegen-Einsatz in `universe.COUNTER`, die Beats kommen aus `story.plan_episode`, und das Ende kommt aus `resolve_ending`.
Es **fehlen** pro Paar:
1. Sprechertext (ElevenLabs, ca. 800–900 Credits pro Paar mit Transkription),
2. Szenen-Bausteine `b_<beat>` für die paar-spezifischen Beats (z. B. Spiegel-Blick, Taschenlampen-Spuren, Kamera-Abschaltung),
3. passende SFX.
`build.py` bricht bei einer fehlenden Kombination mit einer klaren Meldung ab, statt ein falsches Video zu bauen.

## 28. Monster Memory in Folge 1

Daten und Logik stehen in `_serie/lastnight/memory.py`, `db/memory.json` und `save/memory.json`. Übersicht: `_serie/lastnight/MONSTER-MEMORY.md`. Der Build liest den Speicherstand vor der Folge (`Memory.before(1)` = leer) und berechnet daraus den Stand danach. Nichts davon ist fest im Code verdrahtet.

| Zeit (Film) | Was | Quelle |
|---|---|---|
| 14,45–15,9 s | **Forschungsakte** nach „GEWÄHLT“, Zeilen werden getippt: SUBJECT THE FACELESS · ID 003 · STATUS ESCAPED · THREAT LEVEL UNKNOWN · ABILITY VOICE IMITATION · SPECIAL TRAIT ??? (blinkt) · WEAKNESS UNKNOWN · LAST SEEN 03:17 AM. Am Ende schließt sie glitchend, dann folgt der Ausbruch. | `memory.card()` |
| 45,15–45,98 s | **Besonderheit BORROWED FACE**: Schnitt auf seinen Kopf. Während die Mutter-Stimme ruft, drückt sich ihr Gesicht von innen gegen den glatten Kopf und sinkt dann wieder weg (in beiden Wegen). | `cast.hollow_imprint`, `trait_show` |
| 59,95–60,6 s (nur A) | Sie dreht sich um: Der Kopf trägt noch ihren Gesichtsabdruck, er sinkt weg, dann glühen die roten Augen. | dito |
| 113,7–115,7 s (B) | **MONSTER MEMORY UPDATED**: ✔ BESONDERHEIT BORROWED FACE, ✔ SCHWÄCHE FOLLOWS EVERY VOICE, ✔ 03:17-VERBINDUNG, ✔ ÜBERLEBENSSTRATEGIE, ? GEHEIMNIS ??? | `memory.update_lines()` |
| 65,9–68,6 s (A) | **MONSTER MEMORY UPDATED**: ✔ BESONDERHEIT, ✖ SCHWÄCHE UNBEKANNT, ✖ 03:17 UNBEKANNT, ✖ ÜBERLEBENSSTRATEGIE NICHT GEBORGEN, ? GEHEIMNIS | dito |

- Das Ortungsgerät enthüllt bei FACELESS die SPUREN: „Der Punkt steht dort, wo die Stimme war – nie da, wo er spricht.“ Das zeigen die Lockruf-Szene und die FAILED-Erklärung.
- Gespeichert ist der kanonische Weg B (`python3 memory.py --record episode.json`). Folge 2 liest diesen Stand. Wählen die Zuschauer dort ein Monster, das schon da war, zeigt die Akte `RETURNED` und alles Bekannte.
- Ehrlich: Die Akte steht etwa 1,4 s vollständig im Bild. Länger geht nicht, ohne den Sprechertext zu verschieben (der Ausbruchs-Text beginnt bei 16,85 s). Zum Lesen muss man pausieren. Die ausführliche Fassung ist die Endkarte (2–2,7 s).
- Eine neue Tonaufnahme war nicht nötig. Die neuen Momente nutzen vorhandene Klänge (whoosh, sting, type).

---

## 29. Neuer Videoanfang + Zufalls-Roulettes (Update 17.12.2026)

**Ehrlich vorweg:**
- **Folge 1 wurde nicht zufällig gezogen.** Sie war mit THE FACELESS + ORTUNGSGERÄT schon produziert (Sprechertext, Szenen, Ton), bevor es das Zufallssystem gab. In `save/draws.json` steht sie deshalb als `method: festgelegt` mit Begründung. Das Roulette läuft echt über alle 26 bzw. 28 Einträge und landet auf diesem gespeicherten Ergebnis.
- **Ab Folge 2 wird echt gezogen.** Andere Kombinationen haben einen vollständigen Beat-Plan (`story.plan_generic`), aber noch **kein** produziertes Video: Sprechertext, Szenen und Figuren fehlen. 19 Monster gibt es bisher nur als Roulette-Silhouette.

**Neuer Anfang (beide Enden gleich):**

| Zeit | Teil | Inhalt |
|---|---|---|
| 0,0–4,0 s | Hook | Extreme Nahaufnahme eines unbekannten Monsters (rote Schlitzaugen, Zähne), Flackern, Whip-Pan, Sting. „EIN MONSTER IST AUSGEBROCHEN.“, dann als Glitch mit Zoom „DU HAST KEINE CHANCE.“ |
| 4,0–10,8 s | Monster-Roulette | „WAS JAGT DICH HEUTE NACHT?“. Alle 26 Monster mit ID, Klasse, Silhouette, Name und Bedrohung. Nahaufnahmen im Hintergrund, Kippen, Tick pro Karte, schnell → langsam → abrupter Stopp bei 10,55 s |
| 10,8–14,6 s | SUBJECT SELECTED | Akte (SUBJECT THE FACELESS, ID 003, CLASS MIMIC CREATURES, ABILITY VOICE IMITATION, SPECIAL TRAIT BORROWED FACE, STATUS UNKNOWN …). Der Gesichtsabdruck pulsiert sichtbar |
| 14,6–20,2 s | Item-Roulette | „WAS HAST DU BEI DIR?“. Alle 28 Items in Grün, Stopp bei 19,95 s |
| 20,2–23,6 s | ITEM SELECTED | TRACKER, SPECIAL ABILITY: SHOWS WHERE IT REALLY IS. Gerät mit piependem Punkt |
| 23,6–27,7 s | Ausbruch | Warnung, Kuppel bricht, roter Alarm. Der Held hält das Gerät schon |
| 27,7–31,4 s | Flucht | Lauf durch den Gang, Ausgangstür öffnet sich, danach Wald (Geschichte unverändert ab 31,4 s) |

Entfernt wurden: Labor-Gang mit weißen Lichtern und 03:17, „DU KANNST JETZT SCHON AUFGEBEN.“, das 4-Kuppel-Menü, der Notfallschrank und die alte Item-Wahl.

**Sprecher:** ein neues Intro `assets/vo_intro.mp3` (8,8 s, Viktor, eine einzige ElevenLabs-Generierung, ca. 89 Credits). Wortzeiten stehen in `assets/words_intro.json`. Text: „Ein Monster ist ausgebrochen. Du hast keine Chance. Was dich heute Nacht jagt, entscheidet der Zufall. Und was du bei dir hast, auch.“ Der restliche Sprechertext ist unverändert und nur verschoben.

**Code:**
- `_serie/roulette.py`: Karten, Rolle, Ticks und Stopp.
- `_serie/glyphs.py`: Silhouetten und Icons.
- `_serie/measure_glyphs.py`: misst die Zeichnungen, damit sie in die Karten passen.
- `_serie/lastnight/draw.py`: Ziehung und Speicherung.
- `db/plot.json`: Handlung für jedes Monster und Rolle für jedes Item.
- `build.py` prüft mit `draw.check_state`, ob die Folge zur Ziehung passt.

**Tests:**
- `python3 -m unittest test_db test_story test_memory test_draw` in `_serie/lastnight`: 56 Tests OK.
- `test_draw.EveryCombination` baut alle 26 × 28 × 2 Pläne. Geprüft wird jeweils: genau eine Monster- und eine Item-Wahl; Roulettes vor dem Ausbruch; zusammenhängende Wege auf der Weltkarte; jedes Ende passt; Weg B ist lösbar, mit mindestens 3 Item-Einsätzen und allen Phasen.
- `hyperframes check`: 0 Fehler in beiden Enden.

**Ton-Fehler gefunden und behoben:** Mit dem neuen Anfang lag die erste Tonspur bei 10,95 s. ffmpeg übernahm diesen Versatz, und `atrim` schnitt den Mix deshalb bei 61,25 s statt bei 72,2 s ab. Ende A wäre ab 61 s stumm gewesen. Lösung: `asetpts=N/SR/TB` vor dem Schnitt in `mix.py`. Beide Enden wurden mit dem korrigierten Mix gerendert.

---

## 30. Neue Hauptfigur THE OUTCAST (Update 17.12.2026)

**Ehrlich vorweg:**
- Der Auftrag nennt „das zweite Charakterdesign aus meiner Referenz“ als Vorlage. Ein Bild kam mit der Nachricht aber nicht an. Die Figur ist deshalb **genau nach der Textbeschreibung** entworfen.
- Sobald das Referenzbild da ist, gleiche ich `outcast.py` daran ab (eine Datei, alle Szenen ziehen automatisch mit).
- Für die Figur wurden keine ElevenLabs-Credits verbraucht; der Ton ist unverändert.

**Was gebaut ist (alles echt im Video, kein Prompt):**
- `_serie/outcast.py`: die einzige Zeichnung der Figur.
  - Front-Rig mit denselben IDs wie zuvor; dadurch hat er den Sleepwalker in **allen** Szenen ersetzt.
  - Eingebaute Rückansicht zum Umdrehen, Seitenansicht und POV-Ärmel.
  - 11 Ausdrücke, darunter die 8 verlangten.
- Referenzblätter (verbindlich):
  - `_serie/outcast_reference.png`: Front, Seite, Rücken, Ganzkörper mit Gegenstand, Gesicht groß, Erkennungszeichen, Farbpalette.
  - `_serie/outcast_expressions.png`: die 8 Ausdrücke.
  - `_serie/outcast_lighttest.png`: Labor mit rotem Alarm (Totale), Wald mit Mondlicht, Taschenlampe (halbnah), Tracker-Licht (nah von unten), Rückansicht, Profil im Dunkeln.
- Bewegungs-Set in `kit.py` und wo es in Folge 1 vorkommt:

| Bewegung | Wo in Folge 1 |
|---|---|
| Umsehen (`look_around`) | 33,6 s, Nebel |
| Erleichterung (`relief`) | „geschafft“ |
| Tür öffnen (`reach`) | 30,05 s |
| Umdrehen bei Geräusch (`turn_around`) | 40,75 s, man sieht ihn von hinten zum Faceless schauen |
| Erschrecken (`startle`) | „Namen“ |
| Untersuchen (`inspect`) | 60,5 s, Rangerhaus |
| Zurückweichen (`back_away`) | Hütte verschlossen |
| Entschlossen | „Plan“ am See |
| Gehen und Rennen | überall, mit kleineren Schrittwinkeln für die langen Beine |
| Verstecken und Beobachten (`hide`, `peek`) | gebaut und getestet, in Folge 1 noch nicht eingesetzt |

  Haare, Kapuzenrand und Kordeln bewegen sich leicht mit.
- **Vergangenheit, Hinweis Folge 1:** Am Notausgang springt das Türpanel ohne Karte von „ZUTRITT GESPERRT“ auf „WILLKOMMEN ZURÜCK“ (30,25 s, kurz lesbar). Die Hinweise für die Folgen 2–8 stehen in `universe.HERO["past_clues"]`; die Auflösung bleibt offen.
- **Datenbank:**
  - Größenvergleiche und Bild-Prompts beziehen sich jetzt auf den Outcast.
  - THE OTHER (027) ist sein grauer Doppelgänger mit gespiegelter Narbe.
  - Folge 2 enthält jetzt „die zweite Kapuzenjacke“, Folge 5 „SUBJECT 005 – THE OUTCAST“.
- **Prompt für andere KI-Tools** (`universe.HERO["prompt"]`, englisch): **nur ein Prompt, damit wurde nichts erzeugt.**
- **Tests:**
  - `test_hero.py` mit 16 Tests: Ausdrücke, Rig-IDs, Narbe und Farben in jeder Ansicht, Proportionen, keine alte Figur in kit/build, ein kleiner Hinweis pro Folge.
  - Insgesamt 72 Tests grün; `hyperframes check` mit 0 Fehlern; beide Enden neu gerendert.
