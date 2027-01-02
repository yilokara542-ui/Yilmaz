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
4. **Der Erzähler hat eine männliche Stimme und ist NUR eine Stimme. Er wird niemals gezeigt:** keine Figur, kein Avatar, keine Silhouette, kein Geist,
   keine Hand, kein Buch im Bild. Er existiert als Person nicht. Keine Figur, Animation oder Grafik für ihn bauen (`qualitaet.py` bricht sonst ab).
   Feste Stimmen in `studio/stimmen.py`: NARRATOR_VOICE, BOY_VOICE.
5. Alles auf Deutsch, faceless, 1080×1920, komplettes fertiges Video.

## Figuren (V, Aussehen nie ohne Auftrag ändern)
| Figur | Aussehen | Stimme (eleven_v4) |
|---|---|---|
| Otto, Held | schwarze Cap verkehrt herum, rote Haare, Goldkette mit „O“, schwarz-goldene Jacke, Brauen-Cut, Pflaster, Ohrring, lila Ranzen | Tibble Tink `pL8iBarQSJexWe9hSHht` |
| Erzähler | **nie sichtbar**, nur Stimme | Helmut `JiW03c2Gt43XNUQAumRP` |
| El Silbón (neu ab Folge 05) | viel zu lange Glieder und Krallen, glühende Punkte in leeren Augenhöhlen, Grinsen von Ohr zu Ohr, zerfetzter Hut und Poncho, Knochenkette, Knochensack | Haunting-Hector `DUAKkudcC2PI6KEqJ60K`, 2 Halbtöne tiefer |
| Papa (Skelett) | klein, weißer Schnurrbart, Strohhut, ein Bein ist eine Hähnchenkeule | Axel Jones `GVG6vCY93b4R39IDNNer` |
| Lehrerin | grauer Dutt, rote Brille, Zeigestock | Elinor `gDQfVolj9RbmXgumLcOq` |

Nie Figuren, Sprüche, Szenen oder Gags von Nox, Ren oder David übernehmen („Be like Ren“, „Mach das Fenster zu“, Kuschelhase, Papiertüte).

## Idee (V)
1. **Weltbekanntes Monster** aus Urban Legend oder Creepypasta. 2. **Eine Regel in einem Satz.** 3. **Der Held nutzt genau diese Regel gegen das
Monster.** 4. **Die Pointe ist ein Bild**, das man ohne Ton versteht und Freunden schickt. 5. **Zwei Steigerungen derselben Mechanik**, die Wendung folgt
logisch aus der Regel. Gibt der Nutzer nur ein Thema vor, daraus selbstständig die ganze Folge bauen, ohne Rückfragen.

## Das Monster trägt die Geschichte (Nutzer, 2027-01-02, wichtigste Regel)
„Die Dialoge sind die Würze der Geschichte, nicht die gesamte Geschichte.“ Steht das Monster nur da, ist die Folge nicht fertig.
- **Steckbrief vor dem Skript, für jedes Monster neu:** Ziel (was will es von Otto?), Persönlichkeit, Regel, 2–3 Fähigkeiten, eigene Bewegungsart, Schwachstelle.
  Die Besonderheit aus der Legende bestimmt die Handlung (El Silbón: laut = fern, leise = nah, zählt Knochen, verzählt = von vorn). Nie dieselbe Handlung wiederholen.
- **Mindestens 12 eigene Taten**, die die Lage ändern, höchstens 7 s Abstand: verschwinden, woanders auftauchen, Licht löschen, Weg versperren, packen, zu einer Entscheidung zwingen.
  Liste `taten()` im Drehbuch. Mindestens 55 % der Zeit im Bild, sonst durch Pfeifen, Licht, Schatten oder Reaktion spürbar (`spuk()`).
- **Wirklich gruselig im Cartoon-Stil:** bedrohliche Silhouette, falsche Proportionen, verstörende Haltung. Verboten: niedliche Gesichter, Schnurrbart, Kulleraugen, Standardgang.
  Bewegung: völlig starr (`starr=1`), ruckartige Kopfdrehungen mit Knacken (`knack()`), zu langsam oder plötzlich da. Es rennt nie, es ist schon da.
- **Otto provoziert auch das Monster direkt** (mindestens 5-mal, `an='silbon'`), und es antwortet sichtbar. Seine Frechheit geht nach hinten los. Wird es ernst, hat er echte Angst.
- **Während geredet wird, geht die Handlung weiter:** höchstens 7 s Gespräch ohne neue Monsterhandlung. Der Zuschauer sieht die Gefahr vor Otto.
- **Aufbau:** 0–3 s Hook mit Monster → 3–15 s Monster und Regel zeigen → 15–30 s erste Konfrontation → 30–50 s Eskalation mit Fähigkeiten → 50–70 s Höhepunkt, aktiver Kampf
  → 70–90 s Wendung und passendes Ende. Zeiten flexibel.
- **12 Fragen vor jedem Render:** wichtige Rolle? bedrohlich? eigene Aktionen? Handlung entwickelt sich? klare Konfrontation? frech zum Erzähler? frech zum Monster? reagiert es?
  genug Spannung? Humor und Horror ausgewogen? zu lange Dialoge? ohne Ton verständlich? `qualitaet.py` misst die zählbaren davon und bricht sonst ab.

## Erzählen durch Handlung (Nutzer, 2027-01-01, Master-Prompt)
- **Zeigen statt erzählen.** Zu jedem Satz gehört eine sichtbare Handlung. Test: Ist die Geschichte ohne Ton verständlich?
- **Hook in 1–3 s:** sofort eine laufende Handlung, die zum gesprochenen Satz passt, keine Begrüßung, keine Erklärung. Beide Figuren im ersten Bild.
- Jede Szene bringt etwas Neues: Problem, Reaktion, Entscheidung, Folge, Überraschung oder Information. Nie dieselbe Situation wiederholen.
- Spannung in Stufen: Entdeckung → etwas stimmt nicht → Gefahr sichtbar → Lösungsversuch → macht es schlimmer → Wendung → Höhepunkt → Auflösung.
  Reihenfolge von Folge zu Folge ändern. Mindestens einmal gerät der Held wirklich in Not (Flucht, Versteck), sonst fehlt die Spannung.
- **Otto und der Erzähler sind ein Comedy-Duo.** Der Erzähler erzählt, baut Spannung auf, weiß mehr als Otto, ist eitel und schnell beleidigt.
  Otto lässt sich nichts gefallen: Er unterbricht, widerspricht, kommentiert, gibt Widerworte, nutzt den Erzähler sogar aus („Dann erzähl, dass er stolpert!“).
- 5 bis 12 direkte Wortwechsel je Video (ersetzt: mindestens 8), rund 150 Wörter statt 190. Jeder Wortwechsel bringt Handlung, Humor oder Spannung, nie ein Witz im Stillstand.
- Nur Otto redet mit dem Erzähler. Er schaut dabei nach schräg oben neben die Kamera (`stimme(dreh, az)`), rollt die Augen, verschränkt die Arme, zuckt die Schultern.
- Humor ja, aber er darf die Spannung nicht zerstören. Dialoge kurz, beide Figuren zeigen, Reaktion zeigen, Blickwinkel wechseln.
- Erzähler höchstens 40 % der Zeit, kein Monolog über 4,5 s, mindestens 25 % reine Handlung ohne Sprache. Nichts nur wegen der Länge.

## Kamera (Nutzer, 2.0)
- **Standard ist weit:** ganze Figuren mit Kopf, Händen und Füßen, sichtbarer Raum, Abstand zu allen Rändern. Zwei Figuren passen beide ganz ins Bild.
- Nie von Hand schätzen: `B('otto', 'silbon', az=…, el=…)` rechnet den Abstand aus den Umrissen aller Figuren über die ganze Einstellung. Ränder: oben 15 %, unten 26 % (Untertitel), Seiten 7,5 %.
  Allein im Bild: `oben=.28, seite=.16`. Möbel vor der Kamera verschwinden automatisch, im Zimmer bleibt die Kamera unter der Decke.
- **Reaktionsbild auf der Pointe** (von den Referenzen gelernt): 3–5-mal je Video kurz auf Otto schneiden, genau wenn er begreift, grinst oder sich empört (`reaktion(...)` in `film.py`).
- Nahaufnahmen (`nah=True`) nur gezielt für Überraschung, Angst, Sarkasmus oder Enthüllung, höchstens 15 % der Zeit, Gesicht nie angeschnitten.
- Ruhig und filmisch: langsame Fahrt (`daz` 5–10°) oder Mitgehen (`anker`), keine hektischen Zooms, kein Wackeln ohne Aufprall. Einstellungen 2–4 s.
- Abwechslung über die Seite (`az` −38 bis +64) und Höhe (`el` 1 bis 12), keine Blickrichtung über 35 % der Zeit, jeder Raum aus mehreren Richtungen.
- Kein leeres oder stehendes Bild über 0,5 s, auch nicht am Schluss. Anzeigen nie über ein Gesicht legen. Hat die Einstellung eine Anzeige oben (Lautstärke, Stumm), `oben=.32` setzen, damit auch gehaltene Gegenstände frei bleiben.

## Figuren spielen (Nutzer)
- Niemand steht nur da und spricht. Gehen, rennen, schleichen, zeigen, greifen, werfen, springen, sich verstecken, erschrecken, anstoßen.
- Beim Reden spielt der Körper mit: `betonung()` legt Kopf, Brauen und Hand auf die betonten Wörter. Bei Gefahr ändert sich die Haltung sichtbar. Figuren schauen sich wirklich an (`zu()`). Nie ein einzelner ausgestreckter Finger: Bei der Comic-Hand liest er sich als Mittelfinger. Stattdessen flache Hand oder ganzer Arm.
- Schritte mit `gehen=(Strecke, Weite, Hub)`, damit Füße nicht rutschen. `leben()` verhindert Stillstand. Kein Stillstand über 0,9 s, keine Sprünge.
- Türen, Schränke, Betten und Gegenstände werden wirklich benutzt. Aussehen der Figuren bleibt immer gleich.

## Orte (Nutzer)
- Mindestens **6 Schauplätze**, keiner über 45 % der Zeit, logisch verbunden (Flur → Küche → Wohnzimmer). Geht jemand hinaus, wechselt der Ort.
- Fertig gebaut in `studio/kulissen.py`: Flur, Küche, Wohnzimmer, Kinderzimmer, Hausfassade mit Garten und Dorf, Mond, Klassenzimmer, Himmel. Neue Orte je Thema ergänzen.
- Nachtlicht `licht='grusel'` für Monsterszenen, trotzdem gut erkennbar, natürliche Farben, glaubwürdige Schatten, nichts grau oder überbunt.

## Ton und Untertitel (Nutzer)
- **Kein Wort wird je angeschnitten, keine Stimmen überlappen.** Die Aufnahme bestimmt die Szenenlänge, nie umgekehrt. `ton.py` sucht echte Stille vor und nach jeder Zeile,
  kürzt nur Atempausen und meldet sonst FEHLER. Im Drehbuch steht nur der Text, die Zeiten kommen aus `audio/NAME.json` (`zeiten.py`).
- Nach jedem Satz eine kurze natürliche Pause (0,05–0,35 s). Musik und Geräusche werden unter Sprache automatisch leiser, keine starke Kompression.
- Musik wechselt mit der Stimmung: schleichend, spannend, Jagd, Stille, Auflösung (mindestens 3 Stücke). Hörbar, aber immer unter der Stimme.
- Jedes Geräusch gehört zu einer Handlung und kommt höchstens zweimal vor. Vorrat in `studio/klang/`.
- Untertitel immer an derselben Stelle (72–82 % der Bildhöhe), Montserrat ExtraBold 76 px, höchstens 4 Wörter, Schlüsselwort rot, nie über Mund oder Augen.
  Otto gelb, Erzähler weiß, Monster hellgrün, Nebenfiguren hellblau.

## Technik (Nutzer)
- 1080×1920 **echt gerendert**, nie hochskaliert. 30 fps. 60–90 s, kürzer ist besser, solange die Geschichte vollständig ist. −14 LUFS.
- Kein Blut, keine Schusswaffen, keine Hassbegriffe. Keine Figuren, Geschichten oder Sprüche der Referenzen übernehmen. Nie einen alten Einstieg wiederverwenden.

## Ablauf: aus einem Thema wird ein Video
1. Diese Datei und `references/feedback-log.md` lesen, bei Bedarf `references/analyse.md` und `references/schwaechen.md`.
2. Drei Ideen prüfen, die stärkste nehmen. Szenenplan schreiben: je Szene Handlung, Ort, Figuren, Kamera, Geräusch, was ist neu?
3. Ordner der letzten Folge kopieren (`videos/05_el_silbon_knochen/`; fehlt er, liegt alles im Plugin unter `system/otto/`).
   `drehbuch.py` = Zeilen, Ereignisse, Geräusche, Musik. `film.py` = Einstellungen `s_…` und Liste `SZ`.
4. Stimmen über ElevenLabs, je Sprecher ein Aufruf mit `[long pause]`. Status-Ergebnis speichern, dann `python studio/zeiten.py STATUS.json FOLGE/audio NAMEN`.
5. `python studio/ton.py FOLGE` → `bash studio/pruefen.sh FOLGE` (misst Regie, Bewegung, Ton) → `bash studio/stills.sh FOLGE ZIEL "0.12 0.5 0.88"` ansehen.
   **Erst rendern, wenn keine FEHLER mehr da sind** und die Bilder wirklich gut aussehen. Die Noten messen Handwerk, nicht ob es lustig ist.
6. `bash studio/rendern.sh FOLGE` (rund 75 min, fortsetzbar) → `python studio/overlay.py FOLGE` → `bash studio/schnitt.sh FOLGE Name.mp4` →
   `python studio/qualitaet.py FOLGE FOLGE/Name.mp4`. Fertiges Video selbst in Einzelbildern ansehen, Posting-Text mitliefern.

## Checkliste vor Abgabe
- [ ] Erstes Bild zeigt beide Figuren in Bewegung, Geschichte ohne Ton verständlich, alle 2 s neue Information
- [ ] `qualitaet.py` ohne FEHLER, mindestens 6 Orte, alle Kameraarten benutzt, kein Stillstand
- [ ] Erzähler nirgends zu sehen, das Monster handelt in jeder Phase, kein Wort angeschnitten (Ton mit Spracherkennung gegenprüfen)
- [ ] Alle Figuren ganz im Bild, Nahaufnahmen unter 15 %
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
