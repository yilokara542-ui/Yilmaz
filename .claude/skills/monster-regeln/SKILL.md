---
name: monster-regeln
description: Alle Regeln für die TikTok-Videos des Nutzers im Format „Otto gegen Monster“ (faceless 3D-Cartoon-Horror-Comedy auf Deutsch, ein unbeeindruckter Junge im Gangster-Look trifft eine bekannte Gruselfigur und dreht deren eigene Regel um). Immer zuerst lesen, wenn es um ein Video, Thema, Skript, Hook, eine Stimme, Untertitel, Blender-Szene oder einen Render mit Otto, Monstern, Urban Legends, Creepypasta oder Horror-Comedy geht. Ebenso immer verwenden, wenn der Nutzer Feedback zu so einem Video gibt („zu langsam“, „mach das immer so“, „gefällt mir“), damit es hier als Regel gespeichert wird.
---

# Otto gegen Monster – Video-Regeln

Rangfolge: neuestes Nutzer-Feedback > ältere Nutzer-Vorgaben > Werte aus der Analyse. (V) = Vorschlag aus der Analyse, keine Vorgabe.
Das Format „Dein Hund will …“ hat eigene Regeln (Skill `tiktok-video-regeln`), nichts davon gilt hier.

## Vorgaben des Nutzers
1. **Animation immer selbst in Blender.** ElevenLabs nie für Bild, Video oder Animation, nur für Stimmen, Musik und Geräusche.
2. **Der Hauptcharakter ist immer ein Junge.**
3. **Der Held hat einen Gangster-Look, der zu seiner asozialen Redensart passt:** Cap verkehrt herum, Goldkette, Trainingsjacke,
   Cut in der Augenbraue, Pflaster. Er redet frech und abgebrüht („Digga“, „du Lauch“, „Halt die Fresse“).
4. **Der Erzähler hat eine männliche Stimme.**
5. Alles auf Deutsch, faceless, 1080×1920, komplettes fertiges Video.

## Figuren (V, Aussehen nie ohne Auftrag ändern)
| Figur | Aussehen | Stimme (eleven_v4) |
|---|---|---|
| Otto, Held | schwarze Cap verkehrt herum, rote Haare, Goldkette mit „O“, schwarz-goldene Jacke, Brauen-Cut, Pflaster, Ohrring, lila Ranzen | Tibble Tink `pL8iBarQSJexWe9hSHht` |
| Erzähler | unsichtbar | Helmut `JiW03c2Gt43XNUQAumRP` |
| El Silbón | Riesenhut, Schnurrbart, gelbe Augen, Streifenponcho, Knochensack | Troll Eisenkrone `tMneyKCPbNXxw4qvyR0E`, 3,5 Halbtöne tiefer |
| Lehrerin | grauer Dutt, rote Brille, Zeigestock | Elinor `gDQfVolj9RbmXgumLcOq` |

Nie Figuren, Sprüche, Szenen oder Gags von Nox, Ren oder David übernehmen („Be like Ren“, „Mach das Fenster zu“, Kuschelhase, Papiertüte).

## Idee (V)
1. **Weltbekanntes Monster** aus Urban Legend oder Creepypasta. 2. **Eine Regel in einem Satz.** 3. **Der Held nutzt genau diese Regel gegen das
Monster.** 4. **Die Pointe ist ein Bild**, das man ohne Ton versteht und Freunden schickt. 5. **Zwei Steigerungen derselben Mechanik**, die Wendung folgt
logisch aus der Regel. Gibt der Nutzer nur ein Thema vor, daraus selbstständig die ganze Folge bauen, ohne Rückfragen.

## Erzählen durch Handlung (Nutzer, 2027-01-01, Master-Prompt)
- **Zeigen statt erzählen.** Zu jedem Satz gehört eine sichtbare Handlung. Test: Ist die Geschichte ohne Ton verständlich?
- **Hook in 1–3 s:** sofort eine laufende Handlung, die zum gesprochenen Satz passt, keine Begrüßung, keine Erklärung. Beide Figuren im ersten Bild.
- Jede Szene bringt etwas Neues: Problem, Reaktion, Entscheidung, Folge, Überraschung oder Information. Nie dieselbe Situation wiederholen.
- Spannung in Stufen: Entdeckung → etwas stimmt nicht → Gefahr sichtbar → Lösungsversuch → macht es schlimmer → Wendung → Höhepunkt → Auflösung.
  Reihenfolge von Folge zu Folge ändern. Mindestens einmal gerät der Held wirklich in Not (Flucht, Versteck), sonst fehlt die Spannung.
- Humor ja, aber er darf die Spannung nicht zerstören. Dialoge kurz, beide Figuren zeigen, Reaktion zeigen, Blickwinkel wechseln.
- Erzähler höchstens 20 % der Zeit, mindestens 15 % reine Handlung ohne Sprache. Nichts nur wegen der Länge.

## Kamera (Nutzer)
- **Nie wieder nur frontal.** Je Folge alle nutzen: Totale, Halbnah, Nah, Detail, Über-die-Schulter, Profil, Untersicht (Bedrohung), Aufsicht (Verletzlichkeit).
- Messwerte: keine Blickrichtung über 35 % der Zeit, kein Schnitt ohne neuen Blick, mindestens 60 % bewegte Kamera, jede Bewegung mit Grund.
- Jeder Raum wird aus mehreren Richtungen gezeigt. Wände sind einseitig (`wandloch`, `flaeche`), die Kamera darf also außerhalb stehen.
- Kein leeres oder stehendes Bild über 0,5 s, auch nicht am Schluss: In der Schleife kommt Otto sofort ins Bild.
- Anzeigen (Lautstärke, STUMM) nie über ein Gesicht legen. Nach dem Schnitt Kontaktbogen ansehen, nur betroffene Einstellungen neu rendern.
- Nie exakt von der Seite filmen: Kamera 20–30° nach vorn, Köpfe 25–35° zur Kamera drehen, sonst sieht man keine Gesichter.
- Hochformat ist schmal: Zwei Figuren nebeneinander brauchen 5–7 m Abstand bei 42°.

## Figuren spielen (Nutzer)
- Niemand steht nur da und spricht. Gehen, rennen, schleichen, zeigen, greifen, werfen, springen, sich verstecken, erschrecken, anstoßen.
- Schritte mit `gehen=(Strecke, Weite, Hub)`, damit Füße nicht rutschen. `leben()` verhindert Stillstand. Kein Stillstand über 0,9 s, keine Sprünge.
- Türen, Schränke, Betten und Gegenstände werden wirklich benutzt. Aussehen der Figuren bleibt immer gleich.

## Orte (Nutzer)
- Mindestens **6 Schauplätze**, keiner über 45 % der Zeit, logisch verbunden (Flur → Küche → Wohnzimmer). Geht jemand hinaus, wechselt der Ort.
- Fertig gebaut in `studio/kulissen.py`: Flur, Küche, Wohnzimmer, Kinderzimmer, Hausfassade mit Garten und Dorf, Mond, Klassenzimmer, Himmel. Neue Orte je Thema ergänzen.
- Hell genug, natürliche Farben, glaubwürdige Schatten, nichts grau oder überbunt.

## Ton und Untertitel (Nutzer)
- Musik wechselt mit der Stimmung: schleichend, spannend, Jagd, Stille, Auflösung (mindestens 3 Stücke). Hörbar, aber immer unter der Stimme.
- Jedes Geräusch gehört zu einer Handlung und kommt höchstens zweimal vor. Vorrat in `studio/klang/`.
- Untertitel immer an derselben Stelle (70–79 % der Bildhöhe), Montserrat ExtraBold 76 px, höchstens 4 Wörter, Schlüsselwort rot, nie über Mund oder Augen.
  Otto gelb, Monster und Erzähler weiß, Nebenfiguren hellblau.

## Technik (Nutzer)
- 1080×1920 **echt gerendert**, nie hochskaliert. 30 fps. 60–90 s, kürzer ist besser, solange die Geschichte vollständig ist. −14 LUFS.
- Kein Blut, keine Schusswaffen, keine Hassbegriffe. Keine Figuren, Geschichten oder Sprüche der Referenzen übernehmen. Nie einen alten Einstieg wiederverwenden.

## Ablauf: aus einem Thema wird ein Video
1. Diese Datei und `references/feedback-log.md` lesen, bei Bedarf `references/analyse.md` und `references/schwaechen.md`.
2. Drei Ideen prüfen, die stärkste nehmen. Szenenplan schreiben: je Szene Handlung, Ort, Figuren, Kamera, Geräusch, was ist neu?
3. Ordner der letzten Folge kopieren (`videos/03_el_silbon_neu/`; fehlt er, liegt alles im Plugin unter `system/otto/`).
   `drehbuch.py` = Zeilen, Ereignisse, Geräusche, Musik. `film.py` = Einstellungen `s_…` und Liste `SZ`.
4. Stimmen über ElevenLabs, je Sprecher ein Aufruf mit `[long pause]`. Wortzeiten stehen im Status-Ergebnis.
5. `python studio/ton.py FOLGE` → `bash studio/pruefen.sh FOLGE` (misst Regie, Bewegung, Ton) → `bash studio/stills.sh FOLGE ZIEL "0.12 0.5 0.88"` ansehen.
   **Erst rendern, wenn keine FEHLER mehr da sind** und die Bilder wirklich gut aussehen. Die Noten messen Handwerk, nicht ob es lustig ist.
6. `bash studio/rendern.sh FOLGE` (rund 75 min, fortsetzbar) → `python studio/overlay.py FOLGE` → `bash studio/schnitt.sh FOLGE Name.mp4` →
   `python studio/qualitaet.py FOLGE FOLGE/Name.mp4`. Fertiges Video selbst in Einzelbildern ansehen, Posting-Text mitliefern.

## Checkliste vor Abgabe
- [ ] Erstes Bild zeigt beide Figuren in Bewegung, Geschichte ohne Ton verständlich, alle 2 s neue Information
- [ ] `qualitaet.py` ohne FEHLER, mindestens 6 Orte, alle Kameraarten benutzt, kein Stillstand
- [ ] Held ist ein Junge im Gangster-Look, Erzähler männlich, alles in Blender animiert
- [ ] Musik wechselt, kein Geräusch öfter als zweimal, Untertitel verdecken keinen Mund
- [ ] 1080×1920 echt, 30 fps, 60–90 s, Loop passt, Frage am Ende

## Feedback
Bei jedem Feedback, auch beiläufigem und auch Lob, ohne extra Aufforderung:
1. `references/feedback-log.md` ergänzen: Datum, Video, O-Ton, abgeleitete Regel.
2. Regel hier ändern. Widerspricht sie einer alten, die alte ersetzen.
3. Gilt es nur für ein Video: nur ins Log, als „einmalig“.
4. Messbar formulieren („Untertitel 96 px“ statt „größer“).
5. In einem Satz sagen, was gespeichert wurde, und committen.
