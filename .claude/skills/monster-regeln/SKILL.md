---
name: monster-regeln
description: Alle Regeln für die TikTok-Videos des Nutzers im Format „Otto gegen Monster“ (faceless 3D-Cartoon-Horror-Comedy auf Deutsch, ein unbeeindruckter Junge im Gangster-Look trifft eine bekannte Gruselfigur und stört den ernsten Erzähler einer echten Legende und provoziert das Monster). Immer zuerst lesen, wenn es um ein Video, Thema, Skript, Hook, eine Stimme, Untertitel, Blender-Szene oder einen Render mit Otto, Monstern, Urban Legends, Creepypasta oder Horror-Comedy geht. Ebenso immer verwenden, wenn der Nutzer Feedback zu so einem Video gibt („zu langsam“, „mach das immer so“, „gefällt mir“), damit es hier als Regel gespeichert wird.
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
| Menschen der Legende (Folge 06) | Sohn mit Hut und Poncho wie später El Silbón, Vater mit Strohhut, Großvater mit Stab, Mutter mit Tuch | sprechen nicht, der Erzähler erzählt |
| Papa (Skelett, nur Folge 05) | klein, weißer Schnurrbart, Strohhut, ein Bein ist eine Hähnchenkeule | Axel Jones `GVG6vCY93b4R39IDNNer` |
| Lehrerin | grauer Dutt, rote Brille, Zeigestock | Elinor `gDQfVolj9RbmXgumLcOq` |

Nie Figuren, Sprüche, Szenen oder Gags von Nox, Ren oder David übernehmen („Be like Ren“, „Mach das Fenster zu“, Kuschelhase, Papiertüte).

## Drei Rollen, nie vermischen (Nutzer, 2027-01-02, wichtigste Regel; ersetzt das Comedy-Duo)
„Der Erzähler erzählt die Legende. Otto kommentiert sie frech und provoziert das Monster. Das Monster ist die unheimliche Bedrohung.“
- **Erzähler (70–80 % der Sprechzeit):** ruhig, ernst, souverän, wie jemand, der eine alte Legende erzählt. Mehrere zusammenhängende Sätze am Stück, Herkunft, Regel und
  Geschehen in der Gegenwart. Er ist **nicht Ottos Freund**: keine Tipps, keine Warnungen („Lauf!“, „Guck nicht hoch“), keine Anrede, kein Geplänkel. Höchstens 1–2 sehr kurze,
  trockene Antworten je Folge („Nein.“). Auf Ottos Angst antwortet er nicht.
- **Otto (20–30 %):** immer gleich frech, in jeder Folge neue Sprüche passend zur Legende. Stört den Erzähler 1–2-mal, provoziert das Monster mindestens 3-mal und wird dabei **immer dreister**
  (`frech=1…7` im Drehbuch, darf nie sinken). Erst bei unmittelbarer Gefahr kurz unsicher, aber nie ganz ohne Spruch. Nicht jede Szene braucht einen Witz. Kein Spruch mitten in der schlimmsten Stelle.
- **Monster:** eigene Legende, eigener Körper, eigene Bewegung, treibt die Handlung. Spricht nur, wenn die Legende es hergibt (El Silbón pfeift nur). Wird immer wieder sichtbar, reagiert auf Provokation, bleibt bedrohlich.
- **Humor darf den Horror nie zerstören.** Muster: Erzähler beschreibt → Otto wird frech → Monster kommt näher → Erzähler erzählt weiter.

## Otto verliert nie (Nutzer, 2027-01-02, gilt für jede Folge und jedes Monster)
„Otto verliert nie gegen ein Monster. Seine freche Art lässt ihn immer siegen.“
1. Otto wird **nie** gefangen, mitgenommen, gefressen oder verschwindet. Kein Ende, das offenlässt, ob er es geschafft hat (keine liegende Cap, kein schwarzes Bild nach dem Angriff).
2. Er gewinnt **durch einen frechen Spruch**, nie durch Zufall, Weglaufen, Waffen, Hilfe des Erzählers oder einer anderen Figur. Sein dreistester Satz der Folge (`frech=7`) ist der Siegessatz.
3. Der Spruch trifft die **Schwachstelle aus der Legende** (El Silbón: Sohn, der immer bekam, was er wollte → Otto sagt als Erster „Nein!“, mit dem Hut des Vaters auf dem Kopf). Kein Zaubertrick, kein Fantasie-Twist.
4. Das Monster bleibt bis dahin eine echte Bedrohung: Erst ist es ganz nah und Otto sitzt in der Falle, dann kippt es. Es zuckt innerhalb von 1 s sichtbar zurück, wird klein und geht. Es stirbt nicht, seine Legende geht weiter.
5. Danach sieht man Otto mindestens einmal heil und zufrieden (Chips, verschränkte Haltung). Sein letztes Bild in der Folge ist ein Siegerbild.
6. Das unheimliche Schlussbild trifft nur den **Zuschauer**, nie Otto.
`SIEG` im Drehbuch (Satz, warum, Reaktion, Bilder) ist Pflicht, `qualitaet.py` bricht sonst ab.

## Die Legende ist die Geschichte (Nutzer, 2027-01-02)
1. Die **echte, bekannte Legende** ist die Grundlage. Bei mehreren Fassungen eine zusammenhängende wählen, nicht mischen. Vom Nutzer genannte Punkte gehen vor.
2. Verboten: erfundene Nebenhandlungen, neue Verwandte oder Fantasiewesen, alberne Auflösung, zufälliges Happy End, Fantasie-Twist. Ottos Sieg ist Pflicht, kommt aber aus der Legende (siehe oben).
3. `LEGENDE` im Drehbuch: jeder Teil der Überlieferung → Satz → Einstellung, die ihn zeigt. Fehlt einer, bricht `qualitaet.py` ab.
4. Die Tat wird gezeigt, aber ohne Blut: Schattenriss, ein fallender Hut, ein leerer Platz.
5. Für jedes Monster eigene Geschichte, Umgebung, Regel, Farbwelt, Geräusche und Eskalation. Nie dieselbe Folge mit anderem Kostüm.

## Aufbau (Nutzer, 7 Phasen, Länge 60–90 s, bis 98 s wenn die Legende es braucht)
Hook aus der stärksten Szene → Legende mit eigenen Bildern der Vergangenheit → Otto kommt ins Spiel → die Handlung wird größer und wechselt Orte → Eskalation → Höhepunkt, in dem Legende und
Monster-Eigenschaft zusammenkommen → **Otto siegt mit einem frechen Spruch** → unheimliches Ende für den Zuschauer, das aus der Regel folgt und in den Hook zurückführt (Loop).

## Eine ganze Welt statt einer Kulisse (Nutzer, 2027-01-02)
- **Zuerst der Szenenplan, dann die Dialoge, dann die Animation.** `SZENENPLAN` im Drehbuch, je Szene: Ort, Bilder, Handlung, Aufgabe für die Geschichte, Figuren, Sätze, was das Monster tut, Kamera, Verbindung zur
  nächsten Szene. `qualitaet.py` prüft Vollständigkeit und Reihenfolge gegen den Film.
- **Mindestens 6 Orte, keiner über 40 %.** Jeder neue Ort zeigt etwas Neues oder ermöglicht eine Handlung. Der Weg muss klar sein (Lagerfeuer → Weg → Wasser → altes Haus → Stube).
  Stark: Ein Ort der Legende taucht in der Gegenwart verfallen wieder auf, in derselben Einstellung.
- Orte passen zur Legende (Land, Zeit, Bauweise), keine zufälligen modernen Zimmer. Verschiedene Tageszeiten. Vergangenheit und Gegenwart haben eigene Farben (Glutrot gegen Nachtblau).
- Tiefe durch Dunst (`DUNST` in `regie.py`), viel Gras, Bäume und Himmel, keine leeren Flächen.
- **Während jemand spricht, passiert etwas im Bild:** Jemand geht, findet, hebt auf, das Monster erscheint im Hintergrund. Gegenstände aus der Legende werden benutzt (Strohhut des Vaters, Schädel, Fackel).
- Test: Ist die Geschichte ohne Ton verständlich?

## Monster inszenieren (Nutzer)
- Mindestens 12 eigene Taten (`taten()`), höchstens 7 s Abstand, mindestens 55 % der Zeit im Bild, sonst spürbar (`spuk()`).
- Wirklich gruselig im Cartoon-Stil: falsche Proportionen, völlig starr (`starr=1`), ruckartige Kopfdrehung (`knack()`), zu langsam oder plötzlich da. Es rennt nie, es ist schon da.
  Verboten: niedliche Gesichter, Kulleraugen, Standardgang. Der Zuschauer sieht die Gefahr vor Otto.
- Die Besonderheit (Pfeifen) ist ein bewusstes Motiv mit Bedeutung, nie ein zufälliger Effekt. El Silbón: klingt nah und laut = weit weg, klingt fern und leise = ganz nah, lautlos = direkt vor dir.

## Hook und Stimmen-Regeln
- Hook in 1–3 s: laufende Handlung, Monster und Otto im ersten Bild, offene Frage, keine Begrüßung. Nie einen alten Einstieg wiederverwenden.
- Rund 200 Wörter. Mindestens 20 % reine Handlung ohne Sprache. Einzelner Satz höchstens 5,6 s.

## Kamera wie in einer Serie (Nutzer, 2027-01-02, an seinen Referenzvideos gemessen)
- **Mischung je Folge:** Totale 50–60 % (Orte und Handlung, ganze Figuren), halbnah ab den Knien 20–30 % (`ab={Figur: .25–.45}`, wer spricht), über die Schulter 10–20 % (`vorn=`), Detail 3–10 % (`nah=True`: Schädel, Hände, Gesichter).
- Dreiviertelansicht ist Standard, frontal ist die Ausnahme: keine 30°-Richtung über 35 % der Zeit. Zeigen, was Otto sieht, nicht nur Ottos Gesicht.
- Halbnah den Hintergrund leicht unscharf (`scharf=Punkt`), langsam heranschieben (`zoom=.05`). Einstellungen 1–4 s, im Schnitt 2,2 s.
- Nie von Hand schätzen: `B('otto', 'silbon', az=…, el=…)` rechnet den Abstand aus den Umrissen aller Figuren über die ganze Einstellung. Ränder: oben 15 %, unten 26 % (Untertitel), Seiten 7,5 %.
  Allein im Bild: `oben=.28, seite=.16`. Möbel vor der Kamera verschwinden automatisch, im Zimmer bleibt die Kamera unter der Decke.
- Ruhig und filmisch: langsame Fahrt (`daz` 5–10°) oder Mitgehen (`anker`), keine hektischen Zooms, kein Wackeln ohne Aufprall. Einstellungen 2–4 s.
- Höhe wechseln (`el` −5 bis 13), jeder Ort aus mehreren Richtungen. Nichts (Fackel, Hut, Haare) verdeckt ein Gesicht, auf das es ankommt.
- Kein leeres oder stehendes Bild über 0,5 s, auch nicht am Schluss. Anzeigen nie über ein Gesicht legen. Hat die Einstellung eine Anzeige oben (Lautstärke, Stumm), `oben=.32` setzen, damit auch gehaltene Gegenstände frei bleiben.

## Figuren spielen (Nutzer)
- Niemand steht nur da und spricht. Gehen, rennen, schleichen, zeigen, greifen, werfen, springen, sich verstecken, erschrecken, anstoßen.
- Beim Reden spielt der Körper mit: `betonung()` legt Kopf, Brauen und Hand auf die betonten Wörter. Bei Gefahr ändert sich die Haltung sichtbar. Figuren schauen sich wirklich an (`zu()`). Nie ein einzelner ausgestreckter Finger: Bei der Comic-Hand liest er sich als Mittelfinger. Stattdessen flache Hand oder ganzer Arm.
- Schritte mit `gehen=(Strecke, Weite, Hub)`, damit Füße nicht rutschen. `leben()` verhindert Stillstand. Kein Stillstand über 0,9 s, keine Sprünge.
- Türen, Schränke, Betten und Gegenstände werden wirklich benutzt. Aussehen der Figuren bleibt immer gleich.

## Fertige Orte in `studio/kulissen.py`
Legende: `llanos` (Ebene mit Lagerfeuer), `rancho` und `ruine` (Lehmhaus früher und heute), `stube` und `altstube`, `fluch` (kahler Baum), `grat` (Mond), `hain` (Palmen am Wasser), `morgen`, `hausmorgen`.
Älter: Flur, Küche, Wohnzimmer, Kinderzimmer, Dorf, Mond, Klassenzimmer, Himmel, im Sack. Eine Folge lädt nur ihre Orte (`os.environ['ORTE']`). Menschen der Vergangenheit: `Mensch(...)` in `figuren.py`, frei einstellbar.
Nachts gut erkennbar, natürliche Farben, nichts grau oder überbunt.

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
2. Legende recherchieren, eine Fassung festlegen (`LEGENDE`), Szenenplan schreiben (`SZENENPLAN`), erst danach die Sätze.
3. Ordner der letzten Folge kopieren (`videos/06_el_silbon_legende/`; fehlt er, liegt alles im Plugin unter `system/otto/`).
   `drehbuch.py` = Zeilen, Ereignisse, Geräusche, Musik. `film.py` = Einstellungen `s_…` und Liste `SZ`.
4. Stimmen über ElevenLabs, je Sprecher ein Aufruf mit `[long pause]`. Status-Ergebnis speichern, dann `python studio/zeiten.py STATUS.json FOLGE/audio NAMEN`. Fehlen dort Wortzeiten: `studio/wortzeiten.py`.
5. `python studio/ton.py FOLGE` → `bash studio/pruefen.sh FOLGE` (misst Regie, Bewegung, Ton) → `bash studio/stills.sh FOLGE ZIEL "0.12 0.5 0.88"` ansehen.
   **Erst rendern, wenn keine FEHLER mehr da sind** und die Bilder wirklich gut aussehen. Die Noten messen Handwerk, nicht ob es lustig ist.
6. `bash studio/rendern.sh FOLGE` (rund 75 min, fortsetzbar) → `python studio/overlay.py FOLGE` → `bash studio/schnitt.sh FOLGE Name.mp4` →
   `python studio/qualitaet.py FOLGE FOLGE/Name.mp4`. Fertiges Video selbst in Einzelbildern ansehen, Posting-Text mitliefern.

## Prüfung vor dem Render (Nutzer) und Checkliste vor Abgabe
- [ ] Echte Legende verständlich und vollständig gezeigt, nichts dazuerfunden
- [ ] Der Erzähler erzählt (70–80 %), ernst, keine Tipps, nie sichtbar
- [ ] Otto frech zu Erzähler und Monster, wird dreister, übernimmt die Geschichte nicht
- [ ] Otto gewinnt durch seinen frechsten Spruch, das Monster gibt sichtbar auf, Otto ist danach heil zu sehen
- [ ] Monster bedrohlich, aktiv, mit eigener Bewegung
- [ ] Mehrere sinnvolle Orte mit klarem Weg, Szenenplan vollständig, keine beliebige Szene
- [ ] Bildgrößen und Richtungen gemischt, keine Figur ungewollt angeschnitten, kein Gesicht verdeckt
- [ ] Bleibt trotz Humor düster, Ende folgt aus der Legende, Loop passt
- [ ] `qualitaet.py` ohne FEHLER, Ton mit Spracherkennung gegengehört, kein Geräusch öfter als zweimal
- [ ] 1080×1920 echt, 30 fps, fertiges Video selbst in Einzelbildern angesehen, am Ende mit den Referenzen verglichen

## Feedback
Bei jedem Feedback, auch beiläufigem und auch Lob, ohne extra Aufforderung:
1. `references/feedback-log.md` ergänzen: Datum, Video, O-Ton, abgeleitete Regel.
2. Regel hier ändern. Widerspricht sie einer alten, die alte ersetzen.
3. Gilt es nur für ein Video: nur ins Log, als „einmalig“.
4. Messbar formulieren („Untertitel 96 px“ statt „größer“).
5. In einem Satz sagen, was gespeichert wurde, und committen.
