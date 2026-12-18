# THE LAST NIGHT – Folge 2 v4 · Überarbeitung (18.12.2026)

Grundlage sind zwei Aufträge: „MASTER PROMPT – KOMPLETTES CHARAKTERDESIGN“ und „COMPLETE HORROR SURVIVAL VIDEO OVERHAUL“.
Gezogen per `draw.py`: THE UNDERNEATH (011) + SANDUHR (ITM-023), reel_seed 1605114963. Das ist unverändert gegenüber v3, die Ziehung wurde nicht neu gemacht.

Renders:
- `renders/lastnight_e02_v4_SUCCESS_DE.mp4`: Weg B, 83,0 s
- `renders/lastnight_e02_v4_FAILED_DE.mp4`: Weg A, 70,8 s

## Phase 1 – Charakter (zuerst die Vorlage, dann das Video)
- `_serie/outcast.py` ist neu gezeichnet (Design v3, minimalistisch):
  - fast runder, blassgrauer Kopf mit dicker schwarzer Kontur
  - schwarze ovale Augen mit weißem Glanzpunkt, kleiner Mund
  - dunkelrote Kapuze, die den Kopf rahmt
  - kompakter Hoodie ohne Logos, mit Abnutzung
  - dünne schwarze Arme und Beine, schwarze Hände und Schuhe
- **Erkennungszeichen:** Spitze und Kerbe in der Kapuze, zwei ungleich lange Kordeln. Die Narbe entfällt; die Hinweise auf seine Vergangenheit zeigen jetzt auf die Kerbe.
- **Designbogen:**
  - `_serie/outcast_reference.png`: vorne, ¾, Seite, Rücken; Stehen, Gehen, Rennen, Ducken, Zurückweichen, Nach-hinten-Schauen
  - `_serie/outcast_expressions.png`: die 8 Ausdrücke
- **Ausdrücke:** neutral, unsicher, Angst, Panik, Überraschung, erschöpft, Erleichterung, entschlossen. Weiche Übergänge mit `K.expr` (Überblendung). Die Augen springen leicht (Sakkaden), die Figur blinzelt.
- **Neue Bewegungen** in `kit.py`: `cautious_walk`, `abrupt_stop`, `look_over_shoulder`, `point`, `exhausted_stand`. Beim Ducken knicken nur die Beine.
- **Tests:** `lastnight/test_hero.py`; alle 75 Tests in `lastnight/` grün.

## Phase 2–5 – Monster, Zufall, Items, Animation
| Zeit | Szene | Was neu ist |
|---|---|---|
| 0,0–1,9 s | Hook | Harter Kamerastart dicht an den Kammern, Rückfahrt. 10 Kammern in 7 Lichtfarben, jedes Monster mit eigener Bewegung. Rohre, Kabel, Kameras, Monitore, Warnstreifen, Nebel, Staub, Bodenspiegelung, Parallax in 4 Ebenen. „DU BIST IN EINEM LABOR GEFANGEN.“ |
| 1,9–5,3 s | Alarm | Kammern flackern, Warnleuchten, Rotlicht, „WARNUNG · LETZTE SICHERHEITSKAMMER“, Stempel „GEÖFFNET“, Status springt von STABIL auf FEHLER |
| 5,3–12,2 s | Scanner | Großer Monitor mit 28 Feeds (26 Monster in Kammerfarbe, 005 gesperrt, Systemfeld mit Fortschrittsbalken). Fadenkreuz schnell → langsam, Raumlicht in der Farbe des Feeds, Scan-Strahl. 2× SCAN-FEHLER mit Glitch, Rauschen und „SYSTEM INSTABIL“. Beinahe-Treffer, Bestätigung „OFFEN“ + „KAMMER 011 · VERRIEGELUNG OFFEN“, Kamera fährt in den Feed |
| 12,2–16,2 s | Kammer 011 | Violettes Kammerlicht, Akte, Besonderheit (Hausschuh), Augen öffnen sich bei „Du hast wirklich Pech.“ |
| 16,2–24,1 s | Ausbruch | Nachbarkammern farbig (orange/eisblau), Alarm, drei Schläge, Zerspringen, Untersicht, Held |
| 24,1–27,2 s | Inventar-Tresor | 28 Fächer, jedes mit der Silhouette des Gegenstands im Licht seiner Kategorie, Scan, Fach ITM-023 öffnet |
| 27,2–30,7 s | Enthüllung | Silhouette (Goldrand) → Licht (Blitz, Strahlen, Staub) → Name → Fähigkeit → Erklärung „DREHEN = ALLES STEHT STILL · NUR 3 MAL“. Der Sand läuft |
| 30,7 s – Ende | Geschichte | wie v3, auf die neue Stimme getaktet |
| Ende B | Cliffhanger | Monitor: oranger Feed „KAMMER ???“, LED wird rot, „SYSTEM-MELDUNG · ZWEITE KAMMER: OFFEN“, „ANOTHER SUBJECT IS AWAKE.“ |

## Phase 6 – Skript (neue Stimme, Viktor, 1 Generierung)
- „Du bist in einem Labor gefangen. Und gerade wurde die letzte Sicherheitskammer geöffnet. Sechsundzwanzig Kammern. Das System sucht die offene. Kammer null elf. The Underneath. Du hast wirklich Pech. Dieses Ding verfolgt dich die ganze Nacht. Du hast keine Chance. Aber du kannst versuchen, zu überleben. Dein einziger Gegenstand? Auch Zufall. Eine Sanduhr. Sie hält die Zeit an. Drei Mal. Raus. …“
- B fügt neu ein: „Du bleibst.“ und „Es war nie ein Kind.“
- Neuer Cliffhanger: „Aber das System hat gerade eine zweite offene Kammer gemeldet.“
- Ende A fragt am Schluss „Was hättest du getan?“.

## Phase 7 – Ton
- **Musik dynamisch** (`music_plan`):
  - dunkler Start, steigt im Scanner bis zum Stopp
  - Schlag bei der Enthüllung, stärker beim Ausbruch
  - leise bei der Entscheidung, stark am Ende
  - Unter jeder Sprechzeile automatisch auf 45 %.
- **Neu synthetisiert:** Scanner-Sweep pro Strahl, Atmen der Kreatur (Hook + Kammer 011).
- **Dazu:** Alarm beim Hook, Bestätigungs-Piepton, Item-Aktivierung (Glas + Schlag), System-Alarm beim Cliffhanger.
- **Untertitel:** Schlüsselwörter nach Bedeutung gefärbt: GEFAHR rot, ÜBERLEBEN grün, UNBEKANNT violett, WARNUNG orange. Wo der Satz schon groß im Bild steht, gibt es keine Untertitel.

## Ehrlich: Was nicht oder nur teilweise umgesetzt ist
- Das Referenzbild (sana.animations) lag dem Auftrag nicht bei. Die Figur ist aus dem Text entworfen und kopiert niemanden.
- Gezeichnet sind 8 Monster. Die übrigen 17 sind eingefärbte Silhouetten mit Randlicht, keine fertigen Charakter-Designs.
- Nur der gezogene Gegenstand (Sanduhr) hat eine große Illustration. Die anderen 27 erscheinen als Icon-Silhouetten im Tresor.
- Keine neuen Monster in der Datenbank: es sind 26. Kein 3D, alles 2D-SVG mit Parallax.
- Die Ton-Effekte sind die vorhandenen Aufnahmen plus Synthese; es wurden keine neuen Effekte generiert.
- **Länge:** SUCCESS 83 s, also über der 55–70-s-Regel. Grund: die längere Auswahl und zwei neue Sätze. FAILED hat 70,8 s.
- **Die Geschichte ab „Raus“** (Turm, Keller, Jacke, Kreide, Entscheidung, Enden) ist inhaltlich die aus v3, nur neu getaktet. Die Bilder dort sind nicht neu gestaltet, sie zeigen aber den Outcast v3.

## Endkontrolle
Wird nach dem Render in diesem Abschnitt ergänzt (Bilder aus den fertigen MP4s).
