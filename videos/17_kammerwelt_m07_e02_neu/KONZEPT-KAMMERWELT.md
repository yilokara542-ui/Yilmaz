# KAMMERWELT – Videooptimierung (MASTER-PRODUCTION-PROMPT, 18.12.2026)

Grundlage: eigenes Video `14_kammern_m07_e02` (v2, SUCCESS 69,3 s / FAILED 61,7 s) und das Referenzvideo des Nutzers
(Nachreichung, 191,8 s, 576×1024, „Nightmare Roulette – El Silbón“). Umsetzung: `videos/15_kammerwelt_m07_e02/`.

## Schritt 1 – Analyse

### Eigenes Video v2 (1 Bild pro Sekunde gesichtet)
| Zeit | Schwäche | Prompt-Punkt |
|---|---|---|
| 0–4 s | statische Kammerwand + „FOLGE 2“-Stempel, nichts passiert → schwacher Hook | 3 |
| 4–9 s | Scroll mit 2-fach-Zoom: nur 2–4 Kammern sichtbar („nur vier Monster“) | 4 |
| 13–18 s | Info-Karte mit FÄHIGKEIT / SCHWÄCHE ??? (Text erklärt, statt zu zeigen) | 1, 7 |
| 19–31 s | graue Kiste, 5 s statische Item-Karte, statische Vision, statische Hand → Präsentation | 1, 2, 8 |
| 32–39 s | kleiner Held im Querschnitt; Zettel „ER IST BLIND“ erzählt die Lösung | 7 |
| 40–50 s | 7 s dieselbe Halbtotale während der Entscheidung, winziger Held | 3, 6 |
| 57–64 s | statische Kugel, textlastige AKTE-Karte | 1 |
| durchgehend | Mini-HUD mit 4 Kästchen ohne Story-Zweck; grauer Wald ohne Blau, kaum Partikel; Dauer-Klangteppich; wenig Gesichtsnah­aufnahmen, keine Monster-Sicht | 10, 11, 12 |

### Referenzvideo (Nachreichung)
| Beobachtung | Übernahme in KAMMERWELT |
|---|---|
| Hook: Kamerafahrt durch beleuchtete Zellen, Name groß in Rot, dann Schwarzblende in die Geschichte | sofortiger Ereignis-Hook + Zufallsauswahl, danach harter Schnitt |
| Tiefblaue Nacht, grünes Gras, Mond; dunkel, aber immer lesbar | BLAU als Nacht-/Sicherheitsfarbe, Mondlicht-Schicht über jeder Waldszene |
| Langsame Fahrten aufs Gesicht über mehrere Sekunden (Figur wird immer größer) | Gesichtsnahaufnahmen mit langsamem Push-in an jeder Gefühlswende |
| Extreme Totalen mit winziger Figur | Totale „50 M bis zur Hütte“, Zapfen-Szene |
| Bildfüllende Umgebungs-Einschübe (eingeritzter Pfosten, Grille im Gras) | Monster-Sicht unter der Erde, Fühler am Fuß, Schuhe in Großaufnahme |
| Monster erst in Teilen (Beine, Schwenk nach oben „THEY GO UP…“) | erst Silhouette hinter Glas, dann nur Fühler, dann ganz |
| Untertitel 2–4 Wörter, ein rotes Schlüsselwort, unteres Drittel | Untertitel max. 4 Wörter, Schlüsselwörter in der Farbe des Farbsystems |
| Kein HUD, keine Infokästen in der Geschichte | Mini-HUD entfernt, nur kleines Marken-Schild |
| ruhiges Tempo, Stille vor dem Schreck („NO CRICKETS.“) | bewusste Stille-Fenster vor Überraschungen |

Nicht übernommen (Eigenständigkeit): Name „Nightmare Roulette“, Strichfigur mit Mütze, Zellen-Layout 1:1.

## Schritt 2 – Konzept
**Ein Kurzfilm, kein Menü.** Jede Einstellung hat Bewegung (Kamera, Partikel, Figur oder Monster).
Die Geschichte wird über Handlung erzählt: Der Crawler reagiert auf ein **Geräusch** (Bolzen, Zapfen, Schuh), nie auf den Anblick des Helden.

### Dramaturgie (Prompt Teil 13)
Hook → Auswahl → Vorstellung → Überleben → erste Gefahr → Entscheidung → Eskalation → Überraschung → Auflösung → Cliffhanger.

### Farbsystem (verbindlich für die Serie)
| Farbe | Bedeutung | Einsatz in Folge 2 |
|---|---|---|
| ROT `#ff2a2a` | Gefahr, Monster | Alarm, Stopp-Rahmen, Monstername, A-Karte, FAILED |
| ORANGE `#ff8a2a` | Warnung, Labor | Laborkiste, Hallenlicht, Erschütterungsringe |
| VIOLETT `#b07cff` | Visionen, Kugel | Kugel, Vision, Erinnerungsblitz |
| BLAU `#5a8cff` | Nacht, sichere Bereiche | Mondlicht-Schicht, B-Karte „leise“ |
| GRÜN `#5dff9a` | Erfolg | „ÜBERLEBT.“, Licht hinter der Hüttentür |

### Ton
Atmosphäre (Labor, Wald), Schritte, Metall (Bolzen), Glas, Monster-Klicken (synthetisch, auf das Bild gesetzt), Stinger.
**Bewusste Stille:** vor dem Überraschungsbild der Kugel, beim Erstarren („Bleib stehen“), vor dem Ausbruch neben dem Helden und vor dem Cliffhanger. In diesen Fenstern ist die Musik weg und die Atmo auf 30 %.

### Serien-Identität bleibt
Kammern, Zufallsauswahl (gespeicherte Ziehung, `draw20.path`), Überleben, Entscheidung A/B mit zwei Enden, THE OUTCAST.

## Ehrlich
- Das Referenzvideo kam erst nach dem Start der Umsetzung. Die Analyse oben ist nachgetragen; die Untertitel-Länge (max. 4 Wörter) wurde danach angepasst.
- Neue Soundeffekte wurden nicht erzeugt. Alle Geräusche stammen aus vorhandenen Aufnahmen oder sind synthetisch erzeugt.
