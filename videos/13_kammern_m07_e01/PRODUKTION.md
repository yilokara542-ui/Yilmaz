# THE LAST NIGHT · 20 KAMMERN · Serie m07, Folge 1 „SIE WEINT HINTER DIR“ – Produktion

Auftrag (18.12.2026): „Mache mir jetzt ein komplette tik tok Serie aber fange mit dem Monster Nr 7 an.“ → „Erstelle mir ein komplettes Video mit Folge 1 und dem Monster nr7“.

## Ziehung

- Monster **K-07 THE WEEPING GIRL**: vom Nutzer vorgegeben (`monster_quelle: "Nutzer-Vorgabe"`).
- Gegenstand **TASCHENLAMPE**: echt gezogen mit `secrets.SystemRandom`. Befehl: `draw20.py --series m07 --monster weeping_girl --episode 1`.
  - Gezogen am 2026-12-18T16:00:33Z, `reel_seed` 1319696962.
  - Gespeichert in `videos/_serie/db20/draws20.json` → `series.m07.episodes.1`.
- `build.py` bricht ab, wenn `episode.json` nicht zur Ziehung passt.

## Geschichte (Drehbuch: `DREHBUCH.md`)

1. **Kammerwand.** Alle 20 Kammern. Schneller Scroll, dann Stopp auf K-07 (die Kammer ist vorgegeben, die Bewegung ist dieselbe wie in Folge 1).
2. **Ausbruch.**
   - Alarm und Rotlicht, dazu ihr Weinen.
   - Drei Stöße gegen das Glas, dann springt es.
   - Sie schwebt heraus, der Name erscheint.
   - Nahaufnahme: Das Haar teilt sich, die Augen werden sichtbar.
   - Bei „danach“ flackert sie weg. Es bleiben nur fallende Tränen und Pfützen.
   - Info-Karte erscheint.
3. **TASCHENLAMPE.**
   - Gegenstandskarte, Klick, 3 Akku-Balken.
   - Flucht durch den Gang in den dunklen Wald (POV).
   - Der Lichtkegel zeigt frische Tropfen.
4. **Sie weint hinter ihm.** Der Held von vorn, hinter ihm fällt ein Tropfen, blaues Leuchten. Seine Augen gehen zur Seite.
5. **Schnitzerei im Baum:** „NICHT UMDREHEN. SING IHR ETWAS VOR.“
   - Licht flackert, der Akku sinkt auf 2 Balken.
6. **Entscheidung.**
   - Akku 1 Balken, rot.
   - Haarsträhnen an seinem Ohr, ein Tropfen.
   - A: „UMDREHEN UND LEUCHTEN“. B: „WEITERGEHEN UND SINGEN“. Countdown 3-2-1.
7. **Ende B (singen) = SUCCESS:**
   - Er summt ein Wiegenlied (Hinweis auf seine Vergangenheit: Er kennt es, ohne zu wissen, woher).
   - Sie bleibt zurück.
   - Über ihm hängt THE CRAWLER kopfüber in den Ästen. Schild: „KAMMER 8 IST OFFEN“.
8. **Ende A (umdrehen) = FAILED:**
   - Der Lichtkegel streicht über den leeren Wald, dann füllt ihr Gesicht das Licht.
   - Blitz, schwarz. Die Warum-Zeile erklärt die Regel.
9. **Akte K-07 und Abstimmung** „HÄTTEST DU DICH UMGEDREHT?“.

## Technik

- `build.py` (HyperFrames 0.10.46, Bausteine `_serie/kit.py`, `kammern.py`, `beasts.py`, `relics.py`).
  - `python3 build.py episode.json --mix` baut SUCCESS, `episode_B.json` baut FAILED.
- **Stimme:** ElevenLabs eleven_v4, Viktor (`UWIS1FSyElVr3TaO2JYD`), **eine** Generierung (ca. 551 Credits), 70,84 s.
  - Datei `assets/vo_m07.mp3`, Wortzeiten `assets/words_m07.json` (eleven_scribe_v1).
  - Blöcke in `VO_R`, `_COMMON` und den Pfad-Stücken platziert.
- **Ton:** `mix.py`.
  - Neu sind die synthetischen Klänge „drip“ (Tropfen) und „lullaby“ (Sinus-Melodie).
  - Das Weinen ist `sfx_child.mp3`.
  - Atmo: Labor bis zum dunklen Wald, danach Wald.
- **Taschenlampe:** SVG-Maske (`beam_mask`). Ein dunkles Rechteck mit einem Loch in Kegelform, der Schein liegt außerhalb der Maske.

## Bei der Prüfung gefunden und behoben

- **Uhr-ID überschrieb Kammer K-07.**
  - Ursache: Die HUD-Uhr hieß `{p}c6`/`{p}c7`, dieselbe ID wie die Zelle K-07. K-07 verschwand beim Uhrwechsel von der Wand.
  - Umbenannt in `clk6`/`clk7`, hier und in `12_kammern_e01/build.py`.
  - Das schon gelieferte HOLLOW-DEER-Video hat den Fehler noch (K-07 fehlt ab ca. 4,85 s auf der Wand). Es ist nicht neu gerendert.
- **Pfützen** zu klein und unter dem Schild: vergrößert und auf den Kuppelboden gelegt.
- **Eigener Lampenkegel des Items im POV** sah doppelt aus: im POV entfernt.
- **Schnitzerei-Text** am Rand abgeschnitten: Schrift und Clip angepasst.
- **Haarsträhnen am Ohr** unsichtbar: Kontur in WGC-Blau, länger.
- **Summ-Szene:**
  - Das Mädchen war zu klein: neu platziert.
  - Die Noten waren als Text gestapelt (8 content_overlap-Fehler im Check): jetzt SVG-Pfade.

## Ehrliche Abweichungen

- **Länge:** SUCCESS ca. 77,6 s, FAILED ca. 71,7 s. Beide liegen über der Vorgabe von 55–70 s.
  - Grund: Der Sprechertext (70,8 s) plus Auswahl und CTA.
  - Nicht neu generiert, um keine zweite Generierung zu verbrauchen.
- **Monster nicht gezogen:** Das Monster ist eine Vorgabe des Nutzers, die Auswahl-Animation endet absichtlich auf K-07. Nur der Gegenstand ist gezogen.
- **Wiegenlied:** eine synthetische Sinus-Melodie, keine gesungene Aufnahme.
- **Weinen:** vorhandener Effekt `sfx_child.mp3`, kein eigens erzeugter Ton.

## QA

| Prüfung | SUCCESS (singen) | FAILED (umdrehen) |
|---|---|---|
| Länge | 77,67 s | 71,70 s |
| Bild | 1080×1920, 30 fps | 1080×1920, 30 fps |
| Lautheit (Mittel/Spitze) | −17,2 / −2,2 dB | −17,1 / −2,2 dB |
| Stille > 0,8 s (−45 dB) | 0 | 0 |
| `hyperframes check` | bestanden | bestanden |

Beim Ansehen des ersten Renders gefunden: Die Akkubalken an der POV-Lampe zeigten immer 3 grüne Balken, während das HUD schon 2 bzw. 1 rote zeigte. Behoben mit `lamp_bars()`: Ab dem Flackern sind es 2 Balken, im Umdreh-Ende 1 roter. Danach neu gerendert und an den Bildern bei 44 s und 61 s geprüft.
