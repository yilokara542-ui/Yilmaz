# `[FB]` 3D-HORROR – Stil-System der Monsterwelt (ab 25.12.2026)

Auftrag „MONSTER WORLD – KOMPLETTE ÄNDERUNG DES ANIMATIONSSTILS“ + Referenzvideo. **Gilt ab dem Ende des Roulettes und hat dort Vorrang vor `stil-handcrafted.md`.** Das Roulette bleibt unverändert.
Umsetzung: `horror_creator/hc/horror3d.py` (Held, Widow3D, Welt, Licht, Kamera), `hc/stil3d_look.py` (Farben), Vorlage `stories/stil3d.py`. Erste ganze Folge: `stories/f1_3d.py` + `scripts/f1_3d_schnitt.py`. **Status: vom Nutzer freigegeben (25.12.2026), gilt für alle Folgen.**

## Was das Referenzvideo macht (gemessen)
| Punkt | Referenz | Folge 1 bisher | Regel |
|---|---|---|---|
| Einstellungslänge | Median 2,1 s | 5,9 s | 1,5–2,5 s, höchstens 3,5 s |
| Figur im Bild | 45–70 % der Höhe, oft Gesicht | klein, oft von hinten | jede dritte Einstellung ein Gesicht (Held oder Monster) |
| Körper | weich modelliert, keine Umrisslinie | schwarze Konturen | keine Konturen |
| Mimik | Brauen als 3D-Körper, Augen, Mund, ständig in Bewegung | selten | alle 0,5–1 s ändert sich etwas im Gesicht |
| Kamera | fährt, drückt heran | Ausschnitt im stehenden Bild | echte Fahrt im Raum (`fahrt`, mode `full`) |

Nur die Technik übernehmen, nie Figuren, Farben oder Stimmung des Referenzvideos.

## Feste Werte
- **Held (`horror3d.Held`):** gleiche Form wie `hero_plain`, dunkle schlichte Kleidung (`KLEID`), sieben Ausdrücke (`MIMIK`). Augen gehen zuerst, dann Brauen, dann Kopf, dann Schultern.
- **Licht (`nacht`):** ein hartes kaltes Mondlicht mit echten Schatten, dunkelblauer Himmel, warme Fenster und Laternen, höchstens ein roter Akzent. Eine Gesichtshälfte darf im warmen Licht oder im Schatten liegen. Nie flächig grau.
- **Welt:** nasser Weg (`naesse`; bei langer Fahrt über den Weg nur matt, Rauheit ca. 0,62, sonst wirkt die Laternenspiegelung wie ein verwischter Fleck), feine Fäden bei bewegter Kamera immer Bild für Bild rendern (`alle`, Zwischenbilder reißen sie auf), Radnetze, eingesponnene Dorfbewohner (`kokon`): verstörende Details, kein Blut.
- **Monster:** bekanntes Design plus eigenes Gesicht. THE WIDOW (`Widow3D`): Maske reißt an einer feinen Linie auf (`kiefer`), Augen werden eng oder weit (`augen`), Kopf kippt ruckweise und hält dann (`kopf`).
- **Bewegung der Monster:** lange still, dann plötzlich, dann wieder still. Der Zuschauer sieht das Monster vor dem Helden.
- **Ton:** jede Kopfdrehung knackt, jeder Schritt schlägt ein, vor dem Schreck 0,3 s Stille. Zeiten hängen an den Bildnummern der Bewegung.

## `[FB]` Kamera: Zoom nur gezielt (25.12.2026, „nicht zu viel zoomen, passend und gezielt“)
- **Normalfall:** Kamera steht still oder gleitet seitlich mit (`WAAGE`, `fahrt` mit gleicher Brennweite). Kein automatisches Heranfahren pro Einstellung, `push` nicht mehr benutzen.
- **Heranfahren höchstens zwei- bis dreimal pro Folge**, nur wenn es etwas erzählt: der Moment, in dem er begreift, und das Finale. Nie zwei Einstellungen hintereinander.
- Nähe entsteht durch den **Schnitt** (Totale → nah), nicht durch Zoom. Spannung im Zeitstopp durch seitliche Fahrt um das erstarrte Monster.
- Stöße (`stoss`) nur bei echten Einschlägen.

## Gelernt
- Fenster, Kiste und Tür immer mit Luft zum Rand: Vor dem Vollrender je Einstellung sechs Entwurfsbilder über die ganze Länge ansehen (fand angeschnittene Figuren, verdeckte Gesichter, eine Dachkante vor der Kamera).
- Dampf nie als Geometrie (sieht aus wie Draht), sondern weich im Nachgang (`dampf2d`).
- Türen, die sich „leicht bewegen“: seitlich gleiten lassen, sonst sieht man von vorn keinen Spalt.
- Tiefenunschärfe nie in der Kamera, sondern im Nachgang (`unscharf=(Trennabstand, Stärke)`), sonst entsteht ein heller Saum um die Figuren.
- Kanten, die sich öffnen (Mund), als eigene Schale bauen (`_schale`), nicht aus einer Kugel ausschneiden: Das gibt Treppenstufen.
- Erst Standbilder, dann Bewegungsentwurf in halber Größe, erst dann voll rendern.

## Stimme und Pausen `[FB 25.12.2026]`
Feedback: „korrigiere die Stimme, es hört sich zu gequetscht an; an manchen Stellen braucht das Video kurze, mehr Pausen zwischen den Sätzen“. Hat Vorrang vor älteren Pausenregeln.
- **Zwischen zwei Sätzen immer 0,40–0,75 s Pause**, an Sinnabschnitten 0,55 s oder mehr. Nie unter 0,35 s, nie Überlappung. Länger nur bei einer Bildaktion.
- **Die Stimme gibt den Takt vor, das Bild folgt.** Zuerst Satzlängen messen, dann Einstellungslängen planen (`scripts/f1_3d_takt.py`). Reicht das Bild nicht: Satz bis 0,45 s über den Schnitt laufen lassen oder eine Einstellung mit stehender Kamera verlängern (`f1_3d_dehnen.py`). Zusatzbilder nur in die ruhigsten Momente legen; Kamerafahrten und schnelle Bewegungen nie dehnen, dünne Fäden reißen sonst in Zwischenbildern.
- **Aufnahme:** Regieanweisung „entspannte offene Stimme, langsames Tempo, deutliche Aussprache“, jeder Satz als eigener Absatz.
- **Aufnahme immer prüfen:** Das Modell spricht Sätze manchmal doppelt, und die Wortzeiten des Transkripts können um bis zu 1 s danebenliegen. Sprechblöcke am Pegel messen und je Satz genau eine Fassung wählen.
- **Mischung:** Stimme im Mittel mindestens 10 dB über Musik und Geräuschen, Begrenzer nimmt der Stimme höchstens 1,5 dB. Kein Übersteuern der Stimme, um lauter zu wirken.
