# KAMMERWELT · Folge 2 neu (v5) „ER JAGT IHRE TRÄNEN“: Produktion

Auftrag (19.12.2026): „Mache mir folge 2 komplett neu und benutze meinen skill“.
Grundlage ist der Skill-Block **KAMMERWELT – FORTLAUFENDE MONSTERWELT**: Drehbuch zuerst (`DREHBUCH.md`), dann Weltzustand, Stimme, Bild, Prüfung.
Die alte Fassung v4 bleibt unverändert in `videos/15_kammerwelt_m07_e02/`.

## Was gleich blieb, was neu ist

| Punkt | Stand |
|---|---|
| Ziehung | unverändert: K-08 THE CRAWLER + SEHERKUGEL (`draws20.json`, m07 Folge 2). `build.py` bricht ab, wenn `episode.json` nicht passt. |
| Endzustand | in der Hütte, barfuß, ein Schuh, Lampe 1 Balken. `[FB 19.12.]` Seherkugel **verbraucht**: Die letzte Ladung zeigt am Ende das Labor, wo das Glas von Kammer 1 bricht. |
| Geschichte | neu (Wald-Hook nach F1, zwei Monster, Kiste „FÜR 005“, Kanon mit Wiegenlied) |
| Stimme | neu: ein Viktor-Take für die Geschichte, dazu `[FB 19.12.]` eine kurze zweite Aufnahme für den Cliffhanger (`assets/vo_kw2n_kugel.mp3`, 8,44 s, eleven_v4, gleiche Stimme, 1 Generierung, Wortzeiten aus dem Alignment in `assets/words_kw2n_kugel.json`). Hauptaufnahme: (eleven_v4, Stimme UWIS1FSyElVr3TaO2JYD, 1 Generierung), 101,96 s, Datei `assets/vo_kw2n.mp3`, Wortzeiten `assets/words_kw2n.json` (Scribe) |
| Bilder | neue Szenen: Wald-Hook mit fallenden Tränen, Labor 03:17, Erdwulst unter dem Helden, Lichtung mit drei Laborkisten, Inventar-Leiste, Tropfen-Detail, Kopfdrehung unter der Erde, Totale mit ihrem Flimmer-Umriss, Summen mit Noten, Ergebniskarte, Was-wäre-wenn-Stempel |
| Übernommen und neu getaktet | Kammerwand-Auswahl, Ausbruch aus Kammer 8, Kugel-Vision in 8 Stufen, Monster-POV, Zapfen-Beweis, Entscheidung mit Countdown, Tür/Schuhwurf, Rennen, Cliffhanger K-01, Abstimmung |

## Weltzustand

`videos/_serie/kammerwelt/episodes/m07_e02.json` ist neu geschrieben: 24 Ereignisse, darunter
- eine Zwei-Monster-Szene (Crawler + Weeping Girl),
- der Hinweis „FÜR 005“,
- die neue Frage „Wer oder was ist 005?“.

`[FB 19.12.]` Dazu kommt ein weiteres `item_use` der Seherkugel: die letzte Ladung, danach ist sie `verbraucht`. Das Ereignis „Kammer 1 bewegt sich“ heißt jetzt: Vision, das Glas von Kammer 1 bricht. Der Ausbruch selbst zählt für Folge 3 (R2). Zwei Kanon-Tests in `test_world.py` wurden angepasst (Kugel nach Folge 2 leer statt 1 Ladung).

`python3 world.py` meldet: alle Regeln R1–R6 erfüllt. 15 Tests sind OK. Die Karten wurden mit `map.py` neu erzeugt.

## Schnittpunkte (gemessene Atempausen im Take, Mitte der Pause < −42 dB)

| Stück im Take | Inhalt | danach |
|---|---|---|
| 0,00–19,48 | Hook + Labor („Eine Nacht ist vorbei …“ bis „… die nächste.“) | Auswahl läuft 1,45 s mit Ticks aus, harter Stopp |
| 19,48–42,70 | Kammer acht … Vision „Und dann …“ | 0,5 s Stille, Biss in der Kugel |
| 42,70–45,52 | Unter dir: ein Klicken. Bleib stehen. | 0,8 s Stille (Erstarren) |
| 45,52–69,95 | Zapfen … Tränen … Entscheidung | Countdown 3-2-1 (2,35 s) |
| B 69,95–80,44 / 80,44–84,21 | Schuhe aus … „Vor der Tür: wieder das Klicken.“ / Schuhwurf … drin | 0,6 s Stille vor dem Hochschnellen |
| B 84,21–88,03 | Nacht zwei: überlebt … | Cliffhanger |
| A 88,03–92,25 / 92,25–96,22 | Du rennst … / Nacht zwei: nicht überlebt … | 0,7 s Blackout nach dem Biss |
| Kugel-Take 0,00–8,30 | „Die Kugel glüht ein letztes Mal … Dann ist sie leer.“ (Pausen 2,07–2,75 · 3,79–4,42 · 5,20–5,73 · 6,68–7,25) | 0,45 s Stille vor „Das Glas bricht.“ |
| 98,67–101,95 | Abstimmung | Ende |

Das alte Stück 96,22–98,67 („Aber in Kammer eins hat sich etwas bewegt.“) wird nicht mehr verwendet.

Zusätzliche Pausen gibt es nur als bewusste Stille vor einem Schreck. Sonst laufen die natürlichen Sprechpausen weiter.

## Länge

| Ende | Länge |
|---|---|
| SUCCESS (Kanon, leise) | 106,69 s (vorher 100,51 s) |
| FAILED (Was wäre wenn, rennen) | 97,03 s (vorher 90,85 s) |

Beide liegen in der neuen Vorgabe von 90–120 s.

## Qualitätskontrolle am fertigen MP4

| Prüfung | SUCCESS (Kanon) | FAILED (Was wäre wenn) |
|---|---|---|
| Länge, Format | 100,53 s · 1080×1920 · 30 fps | 90,87 s · 1080×1920 · 30 fps |
| Lautheit | Mittel −15,9 dB, Spitze −1,3 dB | Mittel −16,1 dB, Spitze −1,2 dB |
| Stille ≥ 0,5 s unter −45 dB | keine | keine |
| `hyperframes check` | bestanden, 0 Fehler | bestanden, 0 Fehler |
| Lautheit (EBU R128) | −13,2 LUFS, LRA 2,7 | −13,4 LUFS, LRA 2,7 |
| Decodierung (ffmpeg, ganze Datei) | 0 Fehler, Bild und Ton gleich lang | 0 Fehler, Bild und Ton gleich lang |

Angesehen wurden je 21–23 Bilder an allen Text-Momenten:
- Titel in Bild 1
- Inventar-Leiste LAMPE 1/3
- Kammerwand, Stopp K-08
- Boden-Wall, Laborkiste „FÜR 005“
- Kugel, Vision, „UND DANN…“
- Tropfen auf den Füßen
- K-08 unter der Erde, Weeping Girl als Umriss
- 50 M, Karten A/B, Countdown
- Schuhe aus, Noten, Tür, Schuhwurf
- Ergebniskarte „NACHT 2: ÜBERLEBT. · 2 MONSTER SIND JETZT FREI.“ bzw. „NICHT ÜBERLEBT“ mit WAS-WÄRE-WENN-Stempel
- Cliffhanger, Abstimmung

Alle Texte sind lesbar und von nichts verdeckt.

Zweiter Durchgang SUCCESS 67–92 s, alle 1,25 s ein Bild: Entscheidung, Countdown, Schuhe aus, Summen, Tür, Schuhwurf, „DU BIST DRIN“, Ergebniskarte. Untertitel und Bild passen zusammen.

Kleinigkeit: „ZIEHT ER HINTERHER.“ steht beim Schnitt auf die Tür noch ca. 1 s weiter. Das ist das natürliche Satzende der Stimme und kein Fehler.

**Offen / ehrlich:**
- Die Monster-Ziehung (K-08 + Seherkugel) ist dieselbe wie in v4. Die Ziehung ist gespeichert und wurde nicht neu gezogen.
- Die Zeichnungen sind 2D-Vektoren, kein 3D.
- Die Stimme ist ein einziger Take.


## Qualitätskontrolle nach dem Feedback „letzte Kugel-Ladung“ (19.12.)

| Prüfung | SUCCESS (Kanon) | FAILED (Was wäre wenn) |
|---|---|---|
| Länge, Format | 106,70 s · 1080×1920 · 30 fps | 97,03 s · 1080×1920 · 30 fps |
| Lautheit (EBU R128) | −13,2 LUFS, Spitze −1,3 dB | −13,5 LUFS, Spitze −1,2 dB |
| Stille ≥ 0,5 s unter −45 dB | keine | keine |
| Decodierung | 0 Fehler, Bild und Ton gleich lang | 0 Fehler, Bild und Ton gleich lang |
| `hyperframes check` | bestanden, 0 Fehler | bestanden, 0 Fehler |

Angesehen am fertigen MP4, Cliffhanger alle 0,6–1 s:
- Glühen mit Inventar KUGEL 1/2
- Vision Labor, „THE LAUGHING MAN“, Risse
- „AUSGEBROCHEN“, Kugel gesprungen und schwarz, Inventar KUGEL 0/2
- Abstimmung

Die Untertitel decken sich mit der neuen Zeile.

Beim Bauen gefunden und behoben:
- Ein Untertitel hatte eine negative Dauer, weil die Untertitel bisher an der Ergebniskarte endeten.
- Der FAILED-Blackout hing an „der letzten Stille“; durch die neue Stille im Cliffhanger war das die falsche. Jetzt gibt es die eigene Variable `BLK0`.
- Der Kopf des Laughing Man ragte beim Ausbruch bis an den Titel; die Bewegung ist jetzt kleiner.
