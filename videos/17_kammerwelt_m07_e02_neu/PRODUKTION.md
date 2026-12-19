# KAMMERWELT · Folge 2 neu (v5) „ER JAGT IHRE TRÄNEN“: Produktion

Auftrag (19.12.2026): „Mache mir folge 2 komplett neu und benutze meinen skill“.
Grundlage ist der Skill-Block **KAMMERWELT – FORTLAUFENDE MONSTERWELT**: Drehbuch zuerst (`DREHBUCH.md`), dann Weltzustand, Stimme, Bild, Prüfung.
Die alte Fassung v4 bleibt unverändert in `videos/15_kammerwelt_m07_e02/`.

## Was gleich blieb, was neu ist

| Punkt | Stand |
|---|---|
| Ziehung | unverändert: K-08 THE CRAWLER + SEHERKUGEL (`draws20.json`, m07 Folge 2). `build.py` bricht ab, wenn `episode.json` nicht passt. |
| Endzustand | unverändert, damit Folge 3 passt: in der Hütte, barfuß, ein Schuh, Lampe 1 Balken, Kugel 1 Blick |
| Geschichte | neu (Wald-Hook nach F1, zwei Monster, Kiste „FÜR 005“, Kanon mit Wiegenlied) |
| Stimme | neu: ein Viktor-Take (eleven_v4, Stimme UWIS1FSyElVr3TaO2JYD, 1 Generierung), 101,96 s, Datei `assets/vo_kw2n.mp3`, Wortzeiten `assets/words_kw2n.json` (Scribe) |
| Bilder | neue Szenen: Wald-Hook mit fallenden Tränen, Labor 03:17, Erdwulst unter dem Helden, Lichtung mit drei Laborkisten, Inventar-Leiste, Tropfen-Detail, Kopfdrehung unter der Erde, Totale mit ihrem Flimmer-Umriss, Summen mit Noten, Ergebniskarte, Was-wäre-wenn-Stempel |
| Übernommen und neu getaktet | Kammerwand-Auswahl, Ausbruch aus Kammer 8, Kugel-Vision in 8 Stufen, Monster-POV, Zapfen-Beweis, Entscheidung mit Countdown, Tür/Schuhwurf, Rennen, Cliffhanger K-01, Abstimmung |

## Weltzustand

`videos/_serie/kammerwelt/episodes/m07_e02.json` ist neu geschrieben: 24 Ereignisse, darunter
- eine Zwei-Monster-Szene (Crawler + Weeping Girl),
- der Hinweis „FÜR 005“,
- die neue Frage „Wer oder was ist 005?“.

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
| 96,22–98,67 / 98,67–101,95 | Cliffhanger / Abstimmung | Ende |

Zusätzliche Pausen gibt es nur als bewusste Stille vor einem Schreck. Sonst laufen die natürlichen Sprechpausen weiter.

## Länge

| Ende | Länge |
|---|---|
| SUCCESS (Kanon, leise) | 100,51 s |
| FAILED (Was wäre wenn, rennen) | 90,85 s |

Beide liegen in der neuen Vorgabe von 90–120 s.
