# `[FB]` KAMMERWELT – HANDCRAFTED 3D HORROR ADVENTURE (24.12.2026)

Verbindlich für jede neue 3D-Folge. Hat Vorrang vor allen älteren Regeln in SKILL.md, die etwas anderes sagen.
**Maßstab ist `stilreferenz-bild3.png` (Bild 3 des Nutzers). Vor jeder Arbeit an Look, Figur, Monster oder Ort ansehen.**

## 1. Was Bild 3 zeigt (genau hinsehen)

| Element | Beobachtung | Folge für uns |
|---|---|---|
| Himmel | mittelhelles, staubiges Blaugrau mit leichter Papierstruktur, **nie schwarz** | Nacht = Blaugrau `#5a6272`–`#7a8090`, Boden der Tonwerte angehoben |
| Mond | groß, warm-cremefarben, fleckig, kaum Glühen | matte Scheibe, kein Bloom-Ball |
| Palette | Pflaumenbraun, Rostrot, Moosgrün, Creme; dazu **ein** warmes Bernsteinlicht | entsättigt; Bernstein nur Fenster und Laternen |
| Nebel | gestaffelte Tannen, jede Ebene heller und blauer | Tiefe entsteht durch 3–4 Nebelebenen |
| Tannen | Etagen aus einzelnen, dicken, gezackten Lappen (wie geschnitzt oder aus Filz) | keine glatten Kegel |
| Laubbaum | rotbraune Rinde mit Längsfurchen, knorriger Ast rahmt das Bild oben | Vordergrund-Rahmen nutzen |
| Hütte | schiefe, dicke Bretter, Schindeln mit Moos, Steinkamin, Veranda, Geländer, Stufen, Fass | jedes Brett eigen: Länge, Winkel, Ton |
| Laterne/Fenster | warmes Licht liegt sichtbar auf dem Holz rundherum | Licht beleuchtet die Fläche, nicht nur sich selbst |
| Spinne | runder Körper aus grobem Stoff/Leder mit **abstehenden Fäden und Nähten**, Beine wie geschnitzte, kantige Holzglieder, helle runde Augen; sitzt auf dem Dach, überragt alles | Struktur + klare Silhouette gegen den hellen Himmel |
| Held | dicke Haarsträhnen, geschnitztes Gesicht mit Kanten, spitze Nase, einfache dunkle Ovalaugen, rostrote Filzjacke mit hellen Nähten, cremefarbener Strickpulli, Rucksack mit Rolle | siehe Abschnitt 3 |
| Boden | Erde, Moos, kleine Pflanzen, kantige Steine | nie leere glatte Fläche |
| Komposition | Vordergrund-Stein und Pflanzen, Held links unten im Halbprofil, Monster rechts oben, beide ganz lesbar | Held und Monster in einem Bild, Blickrichtung zeigt aufs Monster |

## 2. Materialien
- Alles **matt**: Rauheit ≥ 0,8, Glanz fast 0. Ausnahme: Augen, Glas, Metall (höchstens leicht).
- Jede Fläche trägt eine sichtbare Struktur: Filz, Webstoff, Strick, Holzmaserung, Rinde, Stein, Moos, Schindel, Erde, geschnitzte Haut.
- Umsetzung: vorberechnete, kachelbare Texturen (Farbe + Höhe), `hc/craft.py`. Keine prozeduralen Rausch-Shader (rechnen bei jedem Bild neu), kein starkes Displacement.
- Kleidung und Stoff-Monster: sichtbare helle Nähte mit einzelnen Stichen, abstehende Fäden. Sparsam, damit die Form klar bleibt.
- Verboten: Plastik, Hochglanz, Spiegelungen, starkes Bloom, Fotorealismus, realistische Haut, sterile Symmetrie, flache 2D-Optik.

## 3. Formen und Figuren
- Keine perfekte Kugel, kein perfekter Zylinder: leichte Dellen, Facetten, schiefe Achsen, fester Zufallswert (in jeder Szene gleich).
- **Hauptfigur (neues Design, Freigabe durch Bild 3):** THE OUTCAST. Dunkle, dicke, zerzauste Haarsträhnen; geschnitztes, kantiges Gesicht, spitze Nase, dunkle Ovalaugen; rostrote Filzjacke mit Kapuze im Nacken und hellen Nähten; cremefarbener Strickpulli; Rucksack mit Rolle; braune Hose; Stiefel. Rostrot bleibt sein Erkennungszeichen. Kopf kleiner als früher (ca. 1/4 der Körperhöhe), nicht Cartoon, nicht realistisch. In allen Szenen dasselbe Modell.
- **Monster:** eigene Silhouette, eigene Oberfläche, eigener Bewegungsrhythmus, Persönlichkeit, Fähigkeit, Geräusch. Festes Profil in `hc/world.py` (REFERENCE), nie zwischen Szenen ändern. Auch im Dunkeln klar vom Hintergrund getrennt (hellerer Himmel/Nebel dahinter oder Randlicht).
- THE WIDOW: grober dunkler Stoff mit Nähten und Fäden, geschnitzte Holzbeine, aufgenähte rote Sanduhr, rissige helle Maske mit leuchtenden Augen, zerrissener Schleier.
- Alle Elemente eines Bildes stammen aus derselben Bastelwelt (Figur, Monster, Baum, Haus, Gegenstand, Boden, Licht).

## 4. Animation
- **Flüssig, nicht ruckelig.** Letzte Vorgabe des Nutzers: „keine durchgehend ruckelige Stop-Motion-Animation“. Sie geht vor dem früheren Vorschlag „15–18 Bewegungsbilder“.
- Stop-Motion-Gefühl kommt aus klaren Posen, Anhalten vor wichtigen Aktionen, kleinem Ausholen und Nachschwingen, nicht aus fehlenden Bildern.
- Kamera und Export immer 30 Bilder/s.
- Held: vorsichtig, schaut sich um, Kopf vor Körper, reagiert auf Geräusche. Jedes Monster bewegt sich anders.

## 5. Licht
- Weiches Mondlicht, warmes Fenster-/Laternenlicht, sichtbare Strahlen im Nebel, sanfte Schatten.
- Dunkel erlaubt, schwarz nicht. Held und Monster in jedem Bild sofort erkennbar.

## 6. Kamera
- Totale (Ort), Halbtotale (Held/Monster), über die Schulter, langsame Fahrt, Nahaufnahme nur bei Enthüllung.
- **Nicht ständig den Helden von hinten.** Höchstens jede dritte Einstellung; sein Gesicht muss regelmäßig zu sehen sein.
- Der Zuschauer weiß immer, wo Held und Monster stehen. Nichts abschneiden, Held nicht zu klein.

## 7. Einstieg
- **Auswahl 4–6 Sekunden, Geschichte spätestens nach 6–8 Sekunden.** 2D-Auswahl ab Bild 1, kurzes Zufalls-Scrollen, schneller eindeutiger Stopp.
- Kein Zählen, keine Erklärung, keine langen Fahrten, keine wiederholte Einblendung der gewählten Kammer.
- Gewähltes Monster = Monster der Geschichte (echte gespeicherte Ziehung).

## 8. Die Kammer verschwindet
- Nach der Auswahl **keine** Kammer, kein Labor, kein Auswahlbildschirm, kein Monster im Glas. Auch nicht am Ende.
- **Ersetzt** die alte Regel „Cliffhanger zeigt die Kammerwand“. Der Cliffhanger entsteht aus der Geschichte.
- Ein neues Monster kommt nur durch die Handlung hinein. Die Zahl der Monster ändert sich nie grundlos.

## 9. Schauplatz
- Für jede Folge neu entwickeln, passend zu Aussehen, Größe, Fähigkeit, Bewegung, Jagdverhalten und Fluchtwegen. Nicht immer Wald, nie Labor. Vor dem Bau eine Zeile begründen: „Dieser Ort, weil das Monster …“.
- Der Ort spielt mit: Spuren, Verstecke, Türen, Fenster, Gegenstände; das Monster nutzt ihn auf seine Weise; er verändert sich.
- Miniaturwelt: verwitterte Häuser, unregelmäßige Bäume, Pflanzen, alte Gegenstände, Spuren, Nebel. Detailreich, aber Held und Monster bleiben im Mittelpunkt.
- Nicht derselbe Ort aus anderem Winkel, ohne dass etwas Neues passiert.

## 10. Geschichte
1. sofort in der Situation → 2. etwas stimmt nicht → 3. erste Spuren → 4. überraschende Begegnung → 5. Fähigkeit im Bild → 6. es wird schlimmer → 7. Ausweg versucht → 8. Wendung/Cliffhanger.
Kurze natürliche Sätze, keine Floskeln („Du hast keine Chance“).

## 11. Produktion und Tempo
- Reihenfolge: **messen → fünf Testaufnahmen → Vergleich mit Bild 3 → Freigabe durch den Nutzer → ganze Folge.** Vorher schnelle Vorschau, dann Endqualität.
- Testaufnahmen: (1) Held in handgefertigter Umgebung, (2) Monster ganz, (3) beide zusammen, (4) Kamerafahrt durch einen Ort, (5) Verfolgung.
- Prüffragen: Plastik weg? Struktur sichtbar? Handgefertigt? 3D-Tiefe? Alles ein Stil? Flüssig? Gut erkennbar? Renderzeit akzeptabel?
- Jede Einstellung rendert für sich; Unverändertes wird nicht neu gerechnet. Zeiten pro Bild messen und dokumentieren.
- Ausgabe 1080×1920, 30 Bilder/s. Keine Bilder weglassen, wenn dadurch Ruckler entstehen.
- Im Bericht nennen: geänderte Dateien, echte Messwerte, offene Schwächen.

## Gelernt bei den Testaufnahmen (24.12.2026)
- Renderstrecke „Kulisse + Ausschnitt“ (`horror_creator/scripts/render_shots.py`, Werte in `RENDERZEIT.md`). Erst `--draft`, dann ansehen, dann Endqualität.
- Figuren mit 75 % Auflösung vor voller Kulisse sparen rund 40 % Zeit. Gesicht groß im Bild: volle Auflösung.
- Zwischenbilder nur bei ruhiger Bewegung; schnelle Bewegung und fertige Kamerafahrten immer echt rechnen.
- Hautton über die ganze Einstellung prüfen (erstes, mittleres, letztes Bild). Läuft die Figur auf die Kamera zu, braucht es ein zweites Fülllicht auf der Strecke.
- 2D-Zeichnung im Einstieg trägt dieselben Merkmale wie das 3D-Modell (helle offene Augen, Nähte, Filzfarben); das Suchlicht darf das Gesicht nicht überstrahlen.
