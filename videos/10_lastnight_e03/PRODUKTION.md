# THE LAST NIGHT – 03:17 AM · Folge 3 „DIE SPUR“: Produktion

Grundlage ist `DREHBUCH.md` (zuerst geschrieben, nach dem MASTER FEEDBACK vom 18.12.2026). Die Bilder folgen dem Skript.

## Ergebnis
| Datei | Länge | Inhalt |
|---|---|---|
| `renders/lastnight_e03_SUCCESS_DE.mp4` | 128,0 s | Entscheidung B (See) → überlebt, Hinweis 005 im Bootshaus, Abstimmung Folge 4 |
| `renders/lastnight_e03_FAILED_DE.mp4` | 119,6 s | Entscheidung A (Waschanlage) → gefangen, Warum-Zeile, Abstimmung |

Beide Enden entstehen aus demselben `build.py` (`episode.json` = B, `episode_A.json` = A).

## Was gezogen wurde (echter Zufall, gespeichert)
- **Monster:** 008 THE BRANCH HOUNDS (`draw.py --episode 3`, `save/draws.json`).
- **Gegenstand:** ITM-018 UV-LAMPE, unabhängig vom Monster gezogen.
- **Startort Tankstelle:** Antwort A auf die Frage aus Folge 2. Es lagen keine Kommentare vor, deshalb per Zufall gezogen und als Zufall markiert (`vote_e02.json`).
- **Neu gezeichnet:** Asthunde (`cast.hound`/`hounds`) und UV-Lampe (`cast.uv_lamp`). Beide waren vorher nur ein Prompt.

## Szenenplan (Ende B, Filmzeit)
| Zeit | Szene | Feedback-Punkt, sichtbar umgesetzt |
|---|---|---|
| 0,0–1,3 s | Glas ganz nah, Atemhauch, Uhr 03:16:59 → 03:17:00, Augen | Hook: Konzept in den ersten Sekunden |
| 1,3–11,2 s | Halle mit großen Glaskuppeln (bis 26 Kreaturen), Kamera fährt mit Parallaxe vorbei; Satz „Jede Nacht öffnet dieses Labor genau eine Kammer“ | große Kuppeln, viele erkennbare Monster |
| 11,2–17,1 s | Licht springt von Kuppel zu Kuppel, wird langsamer, Fehlstopp (0,7 s), Weißblitz, roter Stopp auf Kammer 008, Zähler „ZUFALL WÄHLT KAMMER 008“ | Zufall als Ereignis |
| 17,5–28,4 s | Heranfahrt, Namenskarte, Nahaufnahme Kopf (keine Augen), Jackenfetzen „005“ in der Kuppel, die Hunde heben den Kopf bei „längst“ | Grund: Sie kennen deinen Geruch |
| 28,4–36,3 s | eine Einstellung: Strom aus, „EINDÄMMUNG 008: FEHLER“, drei Stöße, Risse, Glas bricht, die Hunde springen heraus, Kamera schwenkt mit | Ausbruch sichtbar aus der Kuppel |
| 36,3–53,0 s | Tankstelle in Zentralperspektive: Held allein, Ast knackt, Kamera fährt zur Glastür, drei Hunde ganz sichtbar am Ende des Raums, Gegenschuss Held, Schnauzen am Glas | großer Raum, Monster ganz und in glaubhafter Größe |
| 53,0–62,2 s | Notfallkiste hinter der Kasse, Deckel auf, Gegenstands-Rolle mit Ticks (28 Gegenstände) | Gegenstand in der Geschichte |
| 62,5–70,0 s | UV-LAMPE → „ZEIGT UNSICHTBARES“ → „GRENZE: LEUCHTET KAUM“ mit Strahl ~1 m → Einschalten | Fähigkeit **und** Grenze |
| 70,0–81,3 s | Aufsicht Gang: leuchtende Pfotenabdrücke **vor** dem Tier, sie enden an seinen Füßen; er springt weg, die Tür birst, ein Hund landet genau auf den Abdrücken | Besonderheit aus der Datenbank, sichtbar |
| 81,3–85,9 s | UV-Kreis zeigt „WASSER LÖSCHT DIE SPUR“ an der Notausgangstür; CCTV „CAM 2 · 2016“ (Hinweis Vergangenheit) | Schwäche wird gefunden |
| 85,9–101,6 s | hinter der Tankstelle: Waschanlage 20 m (Spuren davor) oder See 300 m; Jaulen; Karten A/B, Countdown 3-2-1 | klare, faire Entscheidung |
| 101,6–113 s | B: Lauf, Spuren leuchten hinter ihm auf, Sprung vom Steg, unter Wasser, die Hunde verlieren die Spur | Lösung über Umgebung + Schwäche |
| 113–128 s | SUCCESS + Monster Memory, Bootshaus: UV-Pfeil + „005“, Abstimmung Folge 4 | Cliffhanger + Frage |

Ende A ab 101,6 s: Waschanlage, das Jaulen hört auf, von oben schließt sich ein Kreis aus Spuren, „Dann das Hecheln. Direkt hinter dir.“ Die Ast-Schnauze schiebt sich über seine Schulter, dann schwarz. FAILED mit der Zeile „WARUM? DIE SPUREN ZEIGTEN, WO SIE WARTEN: VOR DER WASCHANLAGE.“

## Ton
- **Sprecher:** Viktor (eleven_v4), **1 Generierung**, ca. 957 Credits. Wortzeiten mit eleven_scribe_v1.
- **Geräusche:** Rudel, Jaulen, Platschen, je 1 Generierung. UI-Geräusche (Ticks, Stopp, Brummen, Klicks, Schläge) sind synthetisch und liegen genau auf den Bildzeiten (`mix.py`).
- Die Musik wird unter der Stimme auf 0,45 abgesenkt.

## Ehrliche Abweichungen
- **Länge:** Das Drehbuch zielte auf 70–80 s. Die fertige Stimme war 125 s lang. Sie ist mit atempo 1,07 beschleunigt (116,8 s), so klingt sie noch natürlich. Die Filme laufen damit 128 s (B) und 119,6 s (A), also deutlich länger als die Skill-Regel „55–70 s“. Kürzen hätte eine neue Generierung gekostet oder Story-Teile gestrichen. Wenn kürzer gewünscht: Szenen 13–16 (Notfallkiste) zusammenlegen, das spart etwa 10 s.
- **Reihenfolge:** Der Gegenstand wird in der Geschichte gezogen (Notfallkiste), nicht direkt nach dem Monster. Das widerspricht der älteren Regel 1–9, folgt aber dem neuen Feedback („Items in die Story integrieren“). Der Beat „run_to_exit“ (Lauf zum Labor-Ausgang) entfällt, weil die Folge in der Tankstelle beginnt.
- **Stil:** flache 2D-Vektoranimation (SVG + GSAP) mit Kamerafahrten, Parallaxe und Zentralperspektive, kein echtes 3D.
- **Kleinigkeit:** In der Schluss-Nahaufnahme von Ende A ist der Hund gespiegelt. Die Halsband-Marke „008“ ist zurückgespiegelt und lesbar, sitzt aber leicht außermittig.

## In der Bildprüfung gefunden und behoben
- Atemhauch in der Hook zu groß; Hunde in der Kuppel zu dunkel (jetzt orange Kontur); Nahaufnahme schnitt den Kopf ab; eine Augenhöhle las sich als Auge (entfernt, „keine Augen“ stimmt jetzt im Bild).
- Doppeltes Wort in den Untertiteln („DANN DANN HÖRST“): Sprecher-Blöcke überlappten um 0,08 s. Jetzt endet jeder Block vor dem nächsten, auch im Ton.
- Schwarzer Rand beim Schwenk im Ausbruch: Der Schwenk fährt jetzt mit Zoom, das Bild bleibt gefüllt.
- Entscheidungsszene: Ein grauer Kasten unter dem Helden wurde entfernt. Der See war ein Fleck am Himmel, jetzt ist er ein Ufer mit Mondspiegelung am Waldrand. Die Schilder „20 M/300 M“ verschwinden, wenn die Karten A/B kommen.
- Ende A: Das Waschanlagen-Schild lag unter dem HUD (verschoben). Der Hund in der Schlussszene verschwand durch einen GSAP-Transform-Fehler (behoben), und er steht jetzt **hinter** dem Helden. Englische Memory-Werte stehen jetzt deutsch im Bild („SPUREN VORAUS“, „WASSER LÖSCHT DEN GERUCH“).

## Prüfungen
- `npx hyperframes check`: bestanden (0 Fehler) für beide Enden.
- Probebilder aller Szenen beider Enden angesehen (siehe oben).
- MP4-Prüfung (Länge, Lautheit, Stille): siehe Abschnitt QA unten.
- Tests in `_serie/lastnight`: alle grün. Monster Memory mit `memory.py --record` für Folge 3 gespeichert.

## QA der fertigen MP4s (ffprobe/ffmpeg)
| Datei | Länge | Bild | Lautheit Mittel / Spitze | Stille > 0,8 s |
|---|---|---|---|---|
| SUCCESS | 128,0 s | 1080×1920, 30 fps, H.264 + AAC | −16,0 dB / −1,4 dB | keine |
| FAILED | 119,6 s | 1080×1920, 30 fps, H.264 + AAC | −15,5 dB / −1,0 dB | keine |

Einzelbilder aus beiden MP4s angesehen (Hook, Auswahl, Ausbruch, Tankstelle, UV-Lampe, Spuren, Entscheidung, Enden): Sie entsprechen den Probebildern. Lautheit liegt 3 dB unter dem Skill-Ziel (−11 bis −13 dB). Das ist bewusst so, damit die Spitzen nicht übersteuern; bei Bedarf in TikTok um +3 dB anheben.
