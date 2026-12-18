# THE LAST NIGHT – 03:17 AM · Folge 3: „DIE SPUR“ – Drehbuch

Gebaut nach dem „MASTER FEEDBACK – KOMPLETTE ÜBERARBEITUNG“ (18.12.2026). Das Skript ist komplett neu geschrieben. Die Bilder richten sich nach dem Skript, nicht umgekehrt.

## 0. Was feststeht (echter Zufall, gespeichert, nicht änderbar)
| | Ergebnis | Wie |
|---|---|---|
| Monster | **008 THE BRANCH HOUNDS** („die Asthunde“): drei magere Hunde aus schwarzen Ästen, je drei Beine, keine Augen, lange Schnauze mit Moos, der Anführer trägt ein rostiges Halsband | `draw.py --episode 3`, secrets.SystemRandom, `save/draws.json`, reel_seed 230630437 |
| Gegenstand | **ITM-018 UV-LAMPE**: macht Unsichtbares sichtbar, leuchtet aber kaum | dieselbe Ziehung, unabhängig vom Monster |
| Startort | **in der Tankstelle**: Antwort A auf die Frage am Ende von Folge 2 | Kommentare lagen nicht vor, deshalb per Zufall gezogen (`vote_e02.json`), ehrlich markiert |

**Aus der Datenbank, nicht erfunden:**
- **Besonderheit:** Ihre Pfotenabdrücke erscheinen *vor* ihnen, dort wo sie gleich sein werden.
- **Schwäche:** Wasser und starker Geruch löschen deine Spur; ohne den Anführer laufen die anderen ziellos.
- **Lockruf:** Ein Hund jault wie verletzt.

## 1. Analyse des Feedbacks: was schlecht war und was sich ändert
| Kritik | Ursache im alten Video | Neue Lösung |
|---|---|---|
| Hook zu technisch | „26 Kammern, das System sucht …“ liest die Oberfläche vor | Die Hook erklärt die **Regel** der Serie in einem Satz und zeigt sie gleichzeitig |
| Monster zu klein | Monitor-Kacheln und kleine Röhren | **Große Glaskuppeln**: maximal zwei bis drei im Bild, jede Kreatur bildfüllend in ihrem eigenen Licht |
| Auswahl wie eine Liste | Fadenkreuz auf einem Raster | Das **Licht in der Halle** springt von Kuppel zu Kuppel, die Kamera reißt hinterher, wird langsamer, Fehlstopp, dann Stopp |
| Warum gerade dieses Monster? | Es gab keinen Grund | In ihrer Kuppel hängt ein **Fetzen deiner roten Jacke** (die zweite Jacke „005“ aus Folge 2). Sie schnüffeln daran: Sie kennen deinen Geruch längst |
| Ausbruch unlogisch | Monster plötzlich woanders | Durchgehend in einer Einstellung: sie bemerken die Wahl → Bewegung ändert sich → Strom fällt aus → Rotlicht → das Glas bricht → **sie laufen sichtbar aus der Kuppel durch den Gang** |
| Szene nach „keine Chance“ | winziges Monster neben dem Helden | **Großer Raum (Tankstelle):** Held allein → Geräusch → Kamera dreht sich zur Glastür am anderen Ende → **alle drei Hunde vollständig sichtbar**, Abstand klar → Reaktion des Helden |
| Skript monoton | Bedrohungssätze, die beschreiben, was man sieht | Neue Geschichte mit einer Regel (Spuren zeigen die Zukunft), einem Rätsel und einer fairen Entscheidung |
| Inventar zu technisch | Tresor mit 28 Fächern, dann Sprung | Der Gegenstand liegt **in der Geschichte**: eine Notfallkiste des Labors hinter der Kasse. Danach ist er die Hauptmechanik: Die UV-Lampe zeigt die Pfotenspuren der Zukunft. Fähigkeit **und Grenze** werden gesagt und gezeigt |
| Orte ohne Logik | Turm → Keller → Tankstelle ohne Grund | Ein Ort mit Begründung: Die Tankstelle ist das einzige Licht (Ende Folge 2), das Wasser ist die Schwäche, der See ist der Ausweg |

## 2. Hook: vier Ansätze und die Entscheidung
1. **Uhr springt auf 03:17, alle Kuppeln gehen gleichzeitig an, Regel in einem Satz.** Erklärt das Konzept sofort und zeigt in Sekunde 1 viele Monster.
2. **Kalter Einstieg beim Helden:** Hecheln im Dunkeln, dann Rückblende. Spannend, aber das Konzept versteht man erst nach 10 s.
3. **Schwarzes Bild, Glas knackt, eine Kreatur atmet gegen die Scheibe.** Starker Reiz, verrät aber zu früh, welches Monster es ist.
4. **POV aus der Kuppel heraus:** Ein Monster sieht dich an. Gruselig, aber unklar, wer „du“ bist.

**Entscheidung: Ansatz 1, mit dem Reiz von 3.**
- Bild 1 zeigt das Glas einer großen Kuppel ganz nah, ein Atemhauch beschlägt es. Uhr 03:16:59 → **03:17**.
- Mit einem tiefen Schlag gehen nacheinander alle Kuppeln an. Die Kamera reißt zurück in die Halle.
- So sieht man in unter 2 s einen starken Reiz, viele Kreaturen und die Regel.

## 3. Voice-over, komplett (Viktor, ruhig und gespannt, ca. 175 Wörter)
**Gemeinsamer Teil**
1. „Drei Uhr siebzehn.“
2. „Jede Nacht öffnet dieses Labor genau eine Kammer.“
3. „Was herauskommt, entscheidet der Zufall.“
4. „Wen es jagt, steht schon fest.“ *(kurze Pause)* „Dich.“
5. *(Auswahl: keine Stimme, nur Licht und Ton)*
6. „Kammer acht.“ „Die Asthunde.“
7. „Sie haben keine Augen. Sie brauchen keine.“
8. „In ihrer Kammer hängt ein Fetzen roter Stoff. Von deiner Jacke.“
9. „Sie kennen deinen Geruch längst.“
10. *(Ausbruch: Ton)* „Und jetzt sind sie draußen.“
11. „Du bist noch in der Tankstelle. Das einzige Licht im ganzen Wald.“
12. *(Ast knackt)* „Dann hörst du es. Hecheln. Wie Wind durch trockenes Holz.“
13. „Am anderen Ende, hinter der Glastür, stehen drei.“
14. „Du hast keine Chance. Wegrennen ist sinnlos. Sie riechen dich überall.“
15. „Hinter der Kasse steht eine Notfallkiste. Mit dem Zeichen des Labors.“
16. „Was drin ist, entscheidet wieder der Zufall.“
17. „Eine UV-Lampe. Sie zeigt, was unsichtbar ist.“
18. „Aber sie leuchtet kaum. Den Weg siehst du damit nicht.“
19. „Du schaltest sie ein.“
20. „Auf dem Boden leuchten Pfotenabdrücke. Ganz frisch.“
21. „Aber hier drin war noch kein Hund.“
22. „Die Spuren zeigen, wo sie gleich sein werden.“
23. „Und sie enden genau unter deinen Füßen.“
24. *(Sprung zur Seite, ein Hund kracht durch das Regal, genau auf die Spuren)*
25. „An der Hintertür, unsichtbar geschrieben: Wasser löscht die Spur.“
26. „Zwei Wege zum Wasser.“
27. „Die Waschanlage. Zwanzig Meter. Davor leuchten frische Spuren.“
28. „Oder der See. Dreihundert Meter durch den dunklen Wald.“
29. „Hinter der Waschanlage jault ein Hund. Wie verletzt.“
30. „Was tust du?“

**Ende B, See → ÜBERLEBT**
31. „Du rennst zum See.“
32. „Hinter dir leuchten Spuren auf. Schneller als du.“
33. „Du springst.“
34. „Unter Wasser ist es still.“
35. „Am Ufer schnüffeln sie ins Leere. Deine Spur ist weg.“
36. „Du hast überlebt.“
37. „Aber am anderen Ufer leuchtet etwas im UV-Licht. Ein Pfeil. Und die Zahl: null null fünf.“
38. „Gehst du ins Bootshaus, oder weiter am Ufer? Schreib A oder B.“

**Ende A, Waschanlage → NICHT ÜBERLEBT**
31. „Du nimmst die Waschanlage.“
32. „Das Jaulen hört auf.“
33. „Um dich herum leuchten Spuren. Ein Kreis. Er wird enger.“
34. „Dann das Hecheln. Direkt hinter dir.“
35. „Du hast nicht überlebt.“
36. „Die Spuren haben es dir gezeigt. Hättest du sie gelesen? Schreib es in die Kommentare.“

**Warum die Entscheidung fair ist:** Die Regel (Spuren = wo sie gleich sein werden) wird in Szene 9 erklärt und gezeigt. Wer aufgepasst hat, weiß: Spuren vor der Waschanlage heißen, dass sie dort warten. Das Jaulen ist ihr Lockruf. Der See ist weiter weg, aber dort gibt es noch keine Spuren.

## 4. Szenenfolge mit Animation, Kamera, Ton, Text und Übergang
Die Zeiten sind Richtwerte und werden nach der Aufnahme an die echten Wortzeiten angepasst.

| # | Zeit | Szene / Animation | Kamera | Ton | Text im Bild | Übergang |
|---|---|---|---|---|---|---|
| 1 | 0–3 s | **HOOK.** Nahes Glas, Atem beschlägt es, zwei Augen im Dunkeln. Digitaluhr 03:16:59 → 03:17. Die Kuppeln gehen eine nach der anderen an, jede in ihrer Farbe | Extreme Nahaufnahme, dann Rückzug mit Zoom-out in die Halle | Herzschlag, Uhr-Klick, tiefer Schlag pro Kuppel, Maschinenbass | „03:17“ groß, darunter klein „EINE KAMMER ÖFFNET SICH.“ | Zoom-out |
| 2 | 3–9 s | **Galerie.** Riesige Halle, zwei Reihen großer Glaskuppeln. Die Kamera fährt langsam seitlich, immer 2–3 große Kuppeln im Bild, insgesamt 10+ Kreaturen nacheinander. Jede bewegt sich auf ihre Art (Kopf neigt sich, Ruck, Augen, Umsetzen, Stillstand). Nebel am Boden, Spiegelung, Laufstege, Kabel, Kameras | Seitliche Dolly-Fahrt mit 4 Parallax-Ebenen, Vordergrund-Geländer zieht schneller vorbei | Summen, Kreaturen-Atmen je Kuppel, ferne Alarme | – | Kamera stoppt hart |
| 3 | 9–16 s | **Zufallsauswahl.** Ein weißer Suchscheinwerfer springt von Kuppel zu Kuppel (alle 26 kommen dran). Die Kamera reißt jedes Mal hinterher (Whip-Pan), anfangs schnell, dann langsamer. Jede getroffene Kreatur reagiert auf das Licht. Beinahe-Stopp bei einer Nachbarkuppel, Licht flackert, springt weiter. Stopp: **Kuppel 008** | Whip-Pans, die immer langsamer werden; am Ende ruhiger Push-in | Tick pro Sprung, steigender Puls der Musik, kurze Stille vor dem Stopp, harter Bestätigungsschlag | Kleine Zählerleiste unten „KAMMER 0xx“ wechselt mit; am Ende „KAMMER 008“ | Lichtblitz |
| 4 | 16–23 s | **Das Monster.** Kuppel 008 bildfüllend. Drei Asthunde, der Anführer mit rostigem Halsband vorn. Sie schnüffeln mit gesenkten Köpfen an einem roten Stofffetzen (Etikett 005). Grünlich-braunes Kammerlicht | Push-in auf die Kuppel, dann Nahaufnahme der Schnauzen (Moos, Äste) | Schnelles Schnüffeln, Knacken von Zweigen | Name groß: „THE BRANCH HOUNDS“, kleine Akte: RUDEL · JAGEN NACH GERUCH · BESONDERHEIT ??? | Schnitt auf Nahaufnahme |
| 5 | 23–30 s | **Ausbruch, eine durchgehende Einstellung.** Die Köpfe schnellen hoch und schnüffeln Richtung Kamera (sie bemerken die Wahl). Das Kammerlicht fällt aus, Rotlicht und Warnleuchten. „EINDÄMMUNG 008: FEHLER“. Der Anführer rammt das Glas: Riss, zweiter Riss, das Glas bricht. Die drei springen nacheinander aus der Kuppel auf den Hallenboden und laufen im Dreibein-Galopp nach rechts aus dem Bild | Halbtotale, leichtes Zittern beim Aufprall, Schwenk mit den Hunden | Alarm, Stromausfall-Klonk, drei Aufprälle, Glas bricht, Krallen auf Metall | Warnbanner (orange/rot) | Die Hunde laufen aus dem Bild → harter Schnitt (Bewegungsübergang) |
| 6 | 30–41 s | **Die Tankstelle (große Szene).** Innenraum in Zentralperspektive, Regalreihen, Kühlschränke, Neonröhren (eine flackert), am anderen Ende die Glastür mit dunklem Parkplatz. Der Held allein in der Mitte. Ast knackt: er sieht auf (Überraschung). Die Kamera schwenkt langsam an ihm vorbei zur Glastür. Hinter der Tür, voll sichtbar und in richtiger Größe für die Entfernung: **alle drei Hunde**, Schnauzen am Glas, sie schnüffeln. Gegenschuss: Gesicht des Helden, Angst, er weicht zurück | Totale → langsamer Schwenk mit Zoom über die Schulter zur Tür → Gegenschuss Nahaufnahme | Neonbrummen, Stille, Ast, Hecheln, Glas-Kratzen | – (nur Untertitel) | Schnitt |
| 7 | 41–48 s | **Gegenstand.** Hinter der Kasse eine graue Kiste mit Laborzeichen. Der Held öffnet sie: eine Trommel mit Fächern dreht sich hinter einem Sichtfenster (Gegenstände als Silhouetten), wird langsamer, rastet ein. **Enthüllung:** Silhouette → violettes Licht → Name → Fähigkeit → Grenze | Nahaufnahme der Kiste, dann groß die UV-Lampe | Klacken der Trommel, Einrasten, Summen der UV-Röhre | „UV-LAMPE“ · „ZEIGT UNSICHTBARES“ · „GRENZE: LEUCHTET KAUM“ | Licht flutet violett |
| 8 | 48–56 s | **Die Regel.** Der Raum ist dunkel, nur ein violetter Kegel. Auf dem Boden erscheinen leuchtende Pfotenabdrücke (je drei pro Hund, Dreibein-Rhythmus) von der Tür bis unter die Schuhe des Helden. Er springt zur Seite, ein Hund kracht durch das Regal und landet **genau auf den Spuren** | Draufsicht schräg, dann schnelle Halbtotale beim Aufprall | UV-Summen, Stille, dann Regal-Crash, Dosen rollen | „SPUREN = WO SIE GLEICH SEIN WERDEN“ (kurz, violett) | Kamerawackler |
| 9 | 56–60 s | **Hinweis.** Der Held flieht zur Hintertür. Im UV-Kegel erscheint Schrift: „WASSER LÖSCHT DIE SPUR“. Daneben auf dem Überwachungsmonitor ein Standbild „CAM 2 · 2016“: ein Kind mit roter Kapuze und Kerbe (Hinweis auf seine Vergangenheit, ohne Erklärung) | Nahaufnahme Tür, kurzer Schwenk auf den Monitor | Leises Summen, Herzschlag | UV-Schrift | Tür auf, Nachtluft |
| 10 | 60–68 s | **Entscheidung.** Draußen hinter der Tankstelle, Blick von oben. Links die Waschanlage (20 m), davor leuchten Spuren. Rechts der Waldweg zum See (300 m), dunkel, ohne Spuren. Hinter der Waschanlage jault es. Der Held schaut hin und her (Unsicherheit) | Langsamer Kran nach oben, ruhig | Musik fast weg, nur Jaulen und Wind | Karten „A WASCHANLAGE · 20 M“ / „B SEE · 300 M“, Countdown 3–2–1 | Countdown endet → Schnitt |
| 11B | 68–80 s | **See.** Lauf durch den Wald, hinter ihm erscheinen leuchtende Spuren, schneller als er. Sprung vom Steg, unter Wasser Stille (blau, Blasen). Auftauchen: am Ufer drei Hunde, sie schnüffeln ins Leere, der Anführer dreht sich weg. SUCCESS. Dann UV-Pfeil am Bootshaus mit „005“ | Seitliche Verfolgungsfahrt, Unterwasser-Blende, Halbtotale Ufer | Schritte, Hecheln, Platschen, dumpfe Stille, Wasser | „SURVIVAL STATUS: SUCCESS“, Memory-Karte, Pfeil „005“ | Platsch-Blende in Blau |
| 11A | 68–76 s | **Waschanlage.** Nasse Bürsten, tropfendes Wasser, das Jaulen hört auf. Im UV-Licht erscheinen um ihn herum Spuren im Kreis, der Kreis zieht sich zu. Hecheln hinter ihm, er dreht den Kopf (Panik) → Schwarz. FAILED mit Warum-Zeile | Langsamer Push-in, dann Kreisfahrt | Tropfen, Stille, Hecheln ganz nah, Schlag | „SURVIVAL STATUS: FAILED“, „DIE SPUREN HABEN ES DIR GEZEIGT.“ | Schwarzblende |
| 12 | Ende | **Abstimmung.** B: „BOOTSHAUS oder UFER?“ · A: „Hättest du die Spuren gelesen?“, Kommentar-Aufforderung, Folge-4-Hinweis | ruhig | Schlusston | Karten A/B | Ausblenden |

## 5. Grafik und Animation: was neu gebaut wird
- **THE BRANCH HOUNDS** werden zum ersten Mal richtig gezeichnet (`cast.hounds`), nicht als Silhouette. Drei Hunde aus verflochtenen Ästen, drei Beine, Moos an der Schnauze, Halsband mit Marke.
  - Rig je Hund: Kopf, Rumpf, 3 Beine.
  - Bewegungen: Dreibein-Galopp, ruckartiges Schnüffeln, Kopf heben.
- **Glaskuppel-Halle neu:** große Kuppeln (2–3 pro Bild) statt Röhren und Monitor. Die Auswahl findet mit Licht in der Halle statt.
- **Tankstelle innen** als neues Set in Zentralperspektive, mit Raumtiefe. Größen nach Entfernung korrekt skaliert.
- **UV-Lampe** als große Illustration (`cast.uv_lamp`), mit violettem Kegel und leuchtenden Pfotenabdrücken.
- **Waschanlage, See und Bootshaus:** vorhandene Wald-Bausteine plus neue Teile.
- **Held (Outcast v3):** Ausdrücke passend zur Situation:
  - Überraschung beim Ast
  - Angst an der Glastür
  - Panik beim Crash
  - Unsicherheit bei der Entscheidung
  - Erleichterung im See

## 6. Untertitel und Ton
- **Untertitel:** wortgenau, Farben nach Bedeutung (Gefahr rot, Überleben grün, Unbekanntes violett, Warnung orange).
- **Musik:**
  - dunkel am Anfang, steigt bei der Auswahl, Schlag beim Stopp
  - stark beim Ausbruch
  - leise in der Tankstelle (Stille vor dem Ast)
  - fast weg bei der Entscheidung, stark am Ende
  - unter der Stimme immer leiser
- **Neue Sounds**, wenn nötig: Hecheln wie Wind durch Holz, Schnüffeln, Knacken. Höchstens 1 Generierung pro Sound.

## 7. Vergleich mit dem alten Video (Pflichtprüfung)
- **Hook:** stärker. Regel und Reiz in 2 s statt Technik-Sätzen.
- **Monster:** deutlich erkennbar. Große Kuppeln, das gezogene Monster bildfüllend und neu gezeichnet.
- **Auswahl:** ein Ereignis in der Halle mit Licht, Kamera und Beinahe-Stopp, keine Liste.
- **Ausbruch:** logisch, eine Einstellung bis zum Verlassen der Kuppel.
- **Größen:** Hunde bis zur Brust des Helden. In der Tankstelle stehen sie am anderen Ende des Raums, kleiner durch die Entfernung, aber vollständig.
- **Held:** reagiert in jeder Szene sichtbar.
- **Geschichte:** zusammenhängend (Tankstelle → Kiste → Regel → Hinweis → Entscheidung → See oder Waschanlage), jeder Ortswechsel ist begründet.
- **Gegenstand:** liegt in der Geschichte, Fähigkeit und Grenze werden gesagt; er ist die Hauptmechanik.
- **Interaktion:** eine faire Entscheidung, die man mit der gezeigten Regel lösen kann.

## 8. Ehrlich
- **Kein 3D:** alles 2D-Vektoranimation mit Parallax.
- **Zufall:** Monster, Gegenstand und Startort sind echt gezogen. Die Kommentar-Abstimmung von Folge 2 ist ersetzt durch Zufall, markiert.
- **Länge:** Ziel ist 70–78 s (SUCCESS) bzw. ca. 65 s (FAILED), wegen der zusätzlichen Szenen etwas über der alten 70-s-Regel.
