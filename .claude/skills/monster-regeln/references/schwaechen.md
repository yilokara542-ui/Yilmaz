# Schwächen von Folge 1 (erste Fassung) und was dagegen gebaut wurde
Gemessen am 2027-01-01 mit `studio/qualitaet.py` und am Quelltext. Erste Fassung → neue Fassung.

| Schwäche | Erste Fassung | Neue Fassung | Ursache im System → Lösung |
|---|---|---|---|
| Kamera fast nur frontal | 98 % der Zeit | 30 % häufigste Richtung | Räume hatten nur eine Wand → rundum geschlossene Räume mit einseitigen Wänden |
| Gleiche Höhe | 91 % Augenhöhe | 52 % mittel, 31 % tief, 16 % hoch | feste Kameraformel → jede Einstellung hat eigene Kamera |
| Ein Ort | Wohnzimmer 63 % | Wohnzimmer 29 %, 8 Orte | Flur, Küche, Kinderzimmer und Fassade fehlten → gebaut |
| Figuren sitzen und reden | Otto 60 s auf dem Sofa | geht, zeigt, springt, flieht, versteckt sich | kein Gehzyklus, keine Knie → `gang()`, `gehen=`, IK-Beine |
| Keine echte Gefahr | Held nie in Not | Jagd, Versteck, Entdeckung | Geschichte war nur Dialog → Handlungsteil zwischen Mond und Ranzen |
| Ein Musikstück | 1 | 3 Stücke, 10 Abschnitte | Mischung kannte nur eine Spur → Musikabschnitte im Drehbuch |
| Geräusche wiederholt | dieselben Wusch- und Pfiffklänge | 46 verschiedene | alles aus 8 Formeln → Klangvorrat plus Prüfung |
| Auflösung | 810×1440 hochskaliert, 24 fps | 1080×1920 echt, 30 fps | Render gespart → Schatten und Abtastung optimiert |
| Kontrolle nur per Auge | – | 10 Messwerte vor dem Rendern | `studio/qualitaet.py`, `studio/pruefen.sh` |

Die Noten messen Handwerk (Winkel, Bewegung, Wiederholung), nicht Humor oder Viralität. Das zeigen erst echte Aufrufe.
