# KAMMERWELT · Folge 2 „ER SPÜRT JEDEN SCHRITT“ · Produktion v3 (Film-Fassung)

## Auftrag

Auftrag (18.12.2026): „Feedback zum Video: Analysiere den prompt und höre auf jedes einzelne Wort und setzte es genau so um.“ Dazu kam der MASTER-PRODUCTION-PROMPT „KAMMERWELT – KOMPLETTE VIDEOOPTIMIERUNG“ (17 Teile).

Danach kam das Referenzvideo („Das ist das Referenz Video“, 191,8 s, 576×1024).

## Wo was steht

| Datei | Inhalt |
|---|---|
| `KONZEPT-KAMMERWELT.md` | Schritt 1 (Analyse v2 + Referenz) und Schritt 2 (Konzept, Dramaturgie, Farbsystem, Ton, Identität) |
| `DREHBUCH.md` | Schritt 3–4: Skript mit Zeiten und 13 Szenen mit je 11 Feldern, beide Enden |
| Diese Datei | Schritt 5–9: Umsetzung, Prüfung, Vergleich, Abschluss-QA |

Die alte Fassung v2 bleibt unverändert in `videos/14_kammern_m07_e02/`.

## Ziehung (unverändert, Identität)

- **Monster:** K-08 THE CRAWLER. Aus dem Cliffhanger von Folge 1, nicht gezogen.
- **Gegenstand:** SEHERKUGEL. Echt gezogen mit `reel_seed` 953949273, gespeichert in `_serie/db20/draws20.json` unter `series.m07.episodes.2`.
- **Monster der Folge 3:** K-01 THE LAUGHING MAN. Echt gezogen, es ist der Cliffhanger.
- **Auswahl im Bild:** Die Sprünge des Lichtrahmens kommen aus `draw20.path(reel_seed, …, hops=(19,23))`. Das ist Zufall in fester Reihenfolge, nicht der Reihe nach, und landet immer auf dem gespeicherten Ergebnis.

## Schritt 5–6: Umsetzung (Prompt-Teil → was im fertigen Video zu sehen ist)

| Teil | Umsetzung im Video |
|---|---|
| Kein Menü, ein Film | 13 Szenen mit Totalen, Gesichts-Push-ins, Details (Füße, Fühler, Zapfen, Schuhe), Monster-POV aus der Erde. Info-Karten, Item-Karte und HUD sind entfallen. |
| Hook 0–2 s | Das Monster schlägt in seiner Kammer gegen das Glas, Risse in drei Stufen, rotes Alarmlicht, kein Text. Das Namensschild ist abgedeckt, nichts wird verraten. |
| 2–5 s | „KAMMERWELT / FOLGE 2“ und Zeile für Zeile „19 MONSTER. / EIN AUSBRUCH. / KEINER IST SICHER.“, groß über der lebendigen Wand. |
| 5–9 s / 9–12 s | Ganze Wand mit allen Monstern (atmen, zucken). Der Rahmen springt durcheinander, wird langsamer und stoppt hart bei 10,4 s auf K-08. Die Namenskarte unten läuft mit. |
| Story durch Bild | Die Regel „blind, spürt Schritte“ wird mit dem Zapfen bewiesen: Er schnappt nach dem Aufprall, nicht nach dir. Der geworfene Schuh nutzt dieselbe Regel. |
| Kugel 8 Schritte | Glühen → Unschärfe → Partikel → Push-in → du rennst in der Kugel → Ringe → Stille → Mandibeln schießen hoch und das Glas reißt. |
| Farbsystem | Rot Gefahr, Orange Labor/Ringe, Violett Kugel, Blau Nacht/B, Grün Erfolg. Gilt auch für das farbige Untertitel-Wort. |
| Untertitel | höchstens 4 Wörter pro Einblendung, groß, ein farbiges Schlüsselwort. Gesperrt, solange großer Bildtext steht. |
| Ton | Bewusste Stille vor jedem Schreck: 26,36 s, 30,96 s, A 49,50 und 64,05 s, B 51,30 s. Die Atmo wird um 70 % abgesenkt; `plan.silence` in `mix.py`. |
| Entscheidung | A LOSRENNEN (rot) / B SCHUHE AUS · LEISE GEHEN (blau), 3-2-1 über dem Kopf. Jede Folge wird gezeigt, mit Warum-Zeile. |
| Dramaturgie-Ende | „KAMMER 08 / ÜBERLEBT.“ (grün) bzw. „NICHT ÜBERLEBT.“ (rot). Dann Pause, „ABER ETWAS HAT SICH IN / KAMMER 01 BEWEGT.“ und ein kurzer Blick auf den Laughing Man (Licht flackert, Kopf ruckt). Danach „WAS HÄTTEST DU GETAN? SCHREIB A ODER B“. |
| Format | 1080×1920, 30 fps. Badge oben links erst ab dem Wald. Rechts ab x 950 nichts Wichtiges. Untertitel bei y ≈ 1460–1600. |

**Stimme:**
- ElevenLabs eleven_v4, Viktor (`UWIS1FSyElVr3TaO2JYD`), **eine** Generierung.
- Dateien: `assets/vo_kw2.mp3` (63,63 s), Wortzeiten in `assets/words_kw2.json`.
- Der Text ist neu geschrieben, damit er zur Film-Fassung passt.

## Schritt 7: Prüfung – gefunden und behoben

| Gefunden | Behoben |
|---|---|
| Hook zeigte „08 CRAWLER“ (Spoiler) | unterer Teil abgedeckt |
| Titel „EIN AUSBRUCH.“ lief aus dem Bild | Schrift 150/130/104 → 128/112/96 |
| Wandschrift „KAMMERWAND · 20 SUBJEKTE“ lag hinter „KAMMERWELT“ | während des Titels ausgeblendet (`{p}hdr` in `kammern.py`) |
| Badge ragte über den Wandkopf; „FOLGE 2“ ragte aus dem Kasten | Badge erst ab dem Wald; Kasten 474 px breit |
| Untertitel lagen über der Namenskarte der Auswahl | Untertitel gesperrt bis nach dem Stopp |
| „Bleib stehen“: Figur und Monster schlecht im Bild | neu kadriert |
| Schuh-Einstellung war leer | Waldboden und Figur neu platziert |
| Countdown lag über dem Kopf | Zahl bei y 700 |
| Cliffhanger-Kamera versetzt (`svgOrigin` auf der Wandgruppe) | Kamera jetzt auf der Szenen-Div mit Pixel-Ursprung |
| Cliffhanger: schwarzer Rand links, rotes Pulsieren nur teilweise | `.cam svg{overflow:visible}`, Overlay größer als das Bild |
| „NICHT ÜBERLEBT.“ zu breit | 100 px |
| **Im fertigen MP4 gefunden:** SUCCESS-Endbild zeigte die Hütte noch mit Kette und Schloss, obwohl „Du bist drin.“ | Schloss und Kette entfernt, Tür einen Spalt offen mit Licht; SUCCESS neu gerendert |

## Schritt 8: Vergleich

**Mit v2 (`14_kammern_m07_e02`):**

| | v2 | v3 KAMMERWELT |
|---|---|---|
| Einstieg | Stempel FOLGE 2, Text „Kammer sieben ist leer“ | sofortiges Ereignis ohne Text, dann großer Titel |
| Auswahl | Scroll über die Wand | ganze Wand, Zufallssprünge, Verlangsamung, harter Stopp |
| Monster-Info | Info-Karte (Text) | Bild: Mandibeln, Fühler, Abtauchen; Beweis durch den Zapfen |
| Gegenstand | Karte „SEHERKUGEL, 2 Ladungen“ | Kiste im Wald leuchtet violett, Gesicht im Schein |
| Vision | Hand auf der Kugel, kurz | 8 Schritte mit Stille und Schreck |
| Perspektiven | Figur halbnah | Totale, Gesichts-Push-in, Details, Monster-POV |
| Hinweis | Zettel „ER IST BLIND. GEH LEISE.“ | kein Zettel: Der Zuschauer sieht die Regel selbst (Zapfen) |
| HUD | Ort, Ladungen, Badge | kein HUD, nur ein kleines Badge |
| Ende | Karte und Akte | „KAMMER 08 / (NICHT) ÜBERLEBT.“ und Cliffhanger in der Halle |
| Ton | keine Stille | gezielte Stille vor Schrecks |

**Mit dem Referenzvideo:**
- Übernommen ist nur die **Machart**: langsame Gesichts-Push-ins, Totalen mit kleiner Figur, Umgebungs-Inserts, Monster in Teilen, gut lesbare blaue Nacht, 2–4 Wörter pro Untertitel, kein HUD.
- Nicht übernommen sind Figur, Namen, Layout und Halle. KAMMERWELT, THE OUTCAST und die Kammerwand bleiben eigen.
- Die Referenz läuft 3:12 und erzählt ruhiger. Wir bleiben bei 62–72 s mit höherem Tempo (Serienregel 55–75 s).

## Schritt 9: Abschluss-QA (am fertigen MP4)

| Prüfung | SUCCESS (leise) | FAILED (rennen) |
|---|---|---|
| Datei | `renders/kammerwelt_m07_e02_SUCCESS_DE.mp4` | `renders/kammerwelt_m07_e02_FAILED_DE.mp4` |
| Länge | 71,97 s | 62,17 s |
| Bild | 1080×1920, 30 fps, H.264 + AAC | 1080×1920, 30 fps, H.264 + AAC |
| Lautheit (Mittel / Spitze) | −17,0 / −2,2 dB | −16,5 / −1,7 dB |
| Stille (−45 dB, ≥ 0,5 s) | 1× 0,54 s bei 49,50 s (gewollt, vor „bricht der Boden auf“) | keine |
| `hyperframes check` | bestanden | bestanden |
| Bilder am MP4 gesichtet | Hook, Titel, Auswahl/Stopp, Steckbrief, Wald/Kiste, Gesicht, Kugel, Biss, Bleib stehen, Zapfen, 50 M, Entscheidung, Barfuß, Ausbruch daneben, Fühler am Gesicht, Tür, Schuhwurf, drin, ÜBERLEBT., Cliffhanger K-01, Abstimmung | Entscheidung 3-2-1, Rennen mit Ringen, Blackout, NICHT ÜBERLEBT. mit Warum-Zeile, Cliffhanger, Abstimmung |

## Ehrlich

- Das Referenzvideo kam erst, als Konzept und Teile des Builds schon standen. Seine Machart habe ich danach eingearbeitet (Push-ins, Totalen, kurze Untertitel, kein HUD).
- **Keine neuen Soundeffekte generiert.** Benutzt habe ich die vorhandenen Aufnahmen aus v2 plus synthetische Ticks (`orb`, `skitter`, `thud`, `glass`, `crack` usw.). Die Stille-Momente entstehen durch Absenken der Atmo, nicht durch neue Klänge.
- Die Kammerwand im Cliffhanger ist dieselbe Zeichnung wie in der Auswahl. Der Laughing Man ist nur kurz zu sehen, wie verlangt („ein Blick“).
- Kleine Reste:
  - Die Hände an der Kugel sind schlicht und dunkel gezeichnet.
  - Beim Aufploppen eines Untertitel-Worts fehlt für 1–2 Bilder der Wortabstand (Pop-Animation).
- Kein neuer Vergangenheits-Hinweis zum Outcast in dieser Folge (wie in v2). Er kommt in Folge 3.
