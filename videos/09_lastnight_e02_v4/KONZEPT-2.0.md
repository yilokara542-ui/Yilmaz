# THE LAST NIGHT – 03:17 AM · Konzept 2.0 (Master-Feedback, 17.12.2026)

Grundlage: das fertige Video Folge 2 v1 (`06_lastnight_e02`, beide Enden). Es wurde vollständig angesehen: alle 0,5 s ein Bild über 81,8 s, die ersten 6 s mit 6 Bildern pro Sekunde, dazu Tonanalyse (Lautheit, Stille).

**Was in dieser Runde wirklich produziert ist** (`07_lastnight_e02_v2`, beide Enden gerendert):
- der neue Anfang (`_serie/opening.py`);
- das neue Zufallssystem mit Zellenwand und Spindwand (`_serie/containment.py`);
- der Innenraum der leeren Zelle;
- die Sinneinheiten in den Untertiteln;
- der behobene Regie-Tag-Fehler;
- ein neuer Tonplan für den Anfang.

**Was nur Konzept, Skript oder Prompt ist:** alles in Phase 3–5, was als „v3“ markiert ist (neues Skript mit neuer Sprachaufnahme, Outcast 2.0, Bewegungsprofile der übrigen Monster). Davon ist **nichts** animiert, solange es hier nicht als „umgesetzt“ steht.

---

## PHASE 1 – ANALYSE (ehrlich)

### Was funktioniert (behalten)
1. **Das Zufalls-Versprechen.** „Was dich jagt, entscheidet der Zufall. Und was du bei dir hast, auch.“ ist ein klarer, wiederholbarer Serien-Satz. Die echte Ziehung mit gespeichertem Ergebnis ist ein Alleinstellungsmerkmal.
2. **Das Universum:** 03:17, Labor, Wald-Weltkarte, Monster-Akten, Memory-Endkarte, Abstimmung für die nächste Folge. Das ist Serien-Bindung, die austauschbare KI-Horror-Kanäle nicht haben.
3. **Der Lore-Moment „005“** (zweite Jacke im fehlenden Raum) ist das stärkste Bild der Folge.
4. **Der Ton:** keine Stille, −13,3 LUFS, die Stimme ist gut verständlich.
5. **Die Regel als Versprechen** („Er greift nie ins Licht“) wird im Finale eingelöst.

### Was schlecht funktioniert
| Zeit (v1) | Problem | Gewicht |
|---|---|---|
| 0,00 s | **Erstes Bild ist ein grauer Blitz.** Das Vorschaubild auf TikTok ist grau und leer. | hoch |
| 0–3,9 s | Das Hook-Monster ist ein **statisches Gesicht** (zwei rote Katzenaugen, eine Zahnreihe). Es bewegt sich nicht, hat keine Körpersprache und sieht aus wie ein Emoji. Genau die Kritik des Nutzers. | hoch |
| 3,9–8,6 s | Das **Roulette zeigt nur 3–5 Karten gleichzeitig.** „26 SUBJECTS IN DATABASE“ ist eine Behauptung, die man nicht sieht. Die Karten sind klein, die Hintergrundfiguren lenken ab, der Stopp wirkt gesetzt. | hoch |
| 8,6–11,2 s | Die Akte ist eine **Textfolie** (9 Zeilen Schreibmaschinenschrift auf Schwarz). | mittel |
| 11,2–19,5 s | Das Item-Roulette ist dasselbe Muster in Grün. Danach steht ITEM SELECTED **4,5 s auf einer Folie**. | mittel |
| 4–15 s | Die Untertitel zerreißen Sätze: „WAS DICH HEUTE NACHT“ / „JAGT, ENTSCHEIDET…“, „DIR HAST, AUCH.“ | mittel |
| 9,28 s | **Regie-Tag sichtbar** („LEISE, LANGSAME HORROR-ERZÄHLUNG]“, 2 Bilder lang). Verstößt gegen eine `[FB]`-Regel. | Fehler |
| 19,5–27 s | **Logikbruch:** „Ein Monster ist ausgebrochen“, aber die Kuppel bleibt ganz. Ohne Erklärung wirkt das wie ein Fehler, nicht wie eine Wendung. Der Laborboden ist ein leeres graues Raster, der Notausgang 2 s eine stehende Tür. | hoch |
| 27–55 s | Der **Held steht meistens frontal und klein** im Bild, ohne Lichtbezug zur Szene. Die Untertitel liegen über seinem Körper. Er wirkt eingefügt („Fremdkörper“). | hoch |
| 30–43 s | Bauplan, Tür, Jacke und Kreide sind **Einzelobjekt-Szenen**: ein Objekt in der Mitte, leichter Zoom. Folien-Anmutung. | mittel |
| ganzes Video | Das **HUD ist dauernd voll** (3 Kästen, Minikarte, STOPPS). Es nimmt die obere Bildhälfte ein, auch wenn es nichts Neues sagt. | mittel |
| 49–54 s | **Die Entscheidung ist keine.** Die Regel „nie ins Licht“ steht 5 s vorher an der Wand, im Licht zu bleiben kostet nichts. Der Zuschauer weiß die Antwort, also gibt es keine Spannung. | hoch |
| 49–54 s | Die Auswahlkarten stehen 4,7 s still mit Countdown. | mittel |
| 57–65 s | Die Arme „erscheinen“ und stehen dann. Das Einfrieren der Zeit ist nur ein blauer Farbfilter. Keine Verfolgung, keine Choreografie. | mittel |
| 71–82 s | Ende, ANOTHER SUBJECT und Abstimmung sind drei Folien hintereinander (10 s). | mittel |
| 81,8 s | Länge über der 55–70-s-Regel. | mittel |

### Was komplett neu gemacht werden sollte
- Hook (neu gebaut, siehe Phase 2).
- Zufallsdarstellung (neu gebaut).
- Die Entscheidung muss etwas kosten (Skript v3).
- Integration des Helden in Licht und Raum (Outcast 2.0, Vorschlag).
- Endsequenz: Ende und Abstimmung zu einer bewegten Szene zusammenführen (v3).

---

## PHASE 2 – KONZEPT

### Leitidee: „Das Labor würfelt.“
Der Zufall ist kein Spielmenü, sondern **ein Ereignis in der Welt**: Das Labor hat einen Ausbruch und weiß selbst nicht, welches Subjekt fehlt. Es scannt jede Zelle, bis es die leere findet. Danach entriegelt das Notfallsystem einen zufälligen Spind für dich. Der Zuschauer sieht **alle** Möglichkeiten gleichzeitig und kann prüfen, dass der Scan überall hätte landen können.

### Signatur-Ablauf (umgesetzt in v2)
| Zeit | Beat | Inhalt |
|---|---|---|
| 0,0–1,7 s | **Gang** | Erstes Bild ist schon der Alarmgang: Rundumleuchten drehen sich, Rotlicht pulsiert, Lampen flackern, Nebel zieht über den Boden, „EINDÄMMUNG VERLETZT“ an der Wand. Die Kamera fährt mit Handkamera-Ruckeln auf das Gangende zu. Dort steht etwas Großes, Dünnes, Gebeugtes, mit Armen bis zum Boden. Sein Kopf ruckt zweimal, zwei Augenpunkte glimmen. Bei „ausgebrochen“ huscht es seitlich weg, das Licht fällt kurz aus. |
| 1,7–3,9 s | **Zellentür** | Hinter Milchglas atmet die Silhouette. Bei „Du“ klatscht eine lange Hand mit überlangen Fingern und hellen Nägeln von innen ans Glas: Riss, Wackler, Blitz. Die Finger ziehen langsam nach unten, der Kopf dahinter neigt sich ruckartig. Bei „Chance.“ der zweite Schlag: Das Glas zerspringt, Splitter fliegen zur Kamera, die Kamera wird nach vorn gerissen, Schwarz. |
| 3,9–8,6 s | **EINDÄMMUNGS-SCAN** | Zellenwand mit 4 × 7 Feldern: alle 26 Subjekte nach ID mit Silhouette, Name und Gefahr, dazu Zelle 005 „GESPERRT“ (Serien-Geheimnis) und ein Kontrollfeld „ZIEHUNG #002 · SEED 1605114963“. Der Scanner springt erst schnell, dann langsamer über die Zellen und streift zum Schluss Nachbarn (Beinahe-Treffer). Treffer: Rotblitz, „LEER“, alle anderen Zellen dunkeln ab, „ZELLE 011 IST LEER“, die Kamera fährt in die Zelle. |
| 8,6–11,2 s | **Leere Zelle** | Innenraum der Zelle: Das Glas ist **ganz**, im Boden ist ein Spalt, davor steht ein Kinderhausschuh. Die Akte erscheint. Damit hat der Satz „Die Kuppel bleibt ganz“ eine Erklärung: Es ging durch den Boden. |
| 11,2–15,0 s | **NOTFALL-SPINDE** | 28 Spinde, alle Gegenstände sichtbar. Grüner Scanner, Treffer: Die Spindtür schwingt auf, die Sanduhr leuchtet. |
| 15,0–19,5 s | Item-Karte | wie v1 |

### Hauptcharakter: Vorschlag Outcast 2.0 (Entscheidung des Nutzers nötig)
Der Nutzer hat THE OUTCAST erst in dieser Woche beauftragt (Gesicht der Marke). Darum gibt es zwei Wege:
- **A (empfohlen): Outcast 2.0.** Die Identität bleibt (rote Kapuzenjacke, Narbe, Etikett 005 als Serien-Geheimnis). Die Schwächen werden behoben: Haltung, Silhouette, Licht, Bildgröße, Bewegung. Die Charakter-Bibel steht unten.
- **B: völlig neue Figur.** Dann verliert die 005-Geschichte ihren Träger.

Bis zur Entscheidung bleibt die Zeichnung unverändert. Es gibt keine stillen Wechsel.

**Charakter-Bibel Outcast 2.0**

| Punkt | Festlegung |
|---|---|
| Aussehen | junger Mann, Anfang 20, schmal; nicht „Game-Held“, sondern jemand, der zu lange wach ist |
| Kleidung | dunkelrote Kapuzenjacke #7c1820, Kapuze **tief**: Der Schatten verdeckt die Stirn. Ärmel zu lang, Daumen durch Löcher im Bündchen (neu, Wiedererkennung). Schwarzes Shirt, dunkle Hose, schwarze Schuhe mit **weißem Etikett „005“ an der Ferse** (neu, nur von hinten sichtbar) |
| Proportionen | 7,5 Köpfe; Schultern leicht nach vorn gezogen (Grundhaltung 6° Vorneigung); Hände groß im Verhältnis (für Ausdruck) |
| Farben | Jacke #7c1820 / Schatten #4a0d13 / Haut #e9e2d6 / Haare #0f0f14. Eine Randlichtkante in der Lichtfarbe der Szene (warm an der Birne, kalt im Mondlicht, rot im Labor) |
| Gesicht | schmal, müde dunkle Augen mit Schatten, Narbe senkrecht durch die rechte Braue, Strähne über dem linken Auge |
| Bewegung | schleicht in 3/4-Ansicht (nie frontal laufen), Gewicht auf dem hinteren Bein, Blick zuerst, dann Kopf, dann Körper. Rennen: Kapuze rutscht nach hinten (Ausnahmezustand) |
| Emotionen | Angst zeigt er mit dem Körper, nicht mit Grimassen: Schultern hoch, Hand an die Jackenkordel, Atem sichtbar (Brust und Kordeln). Schreck = Einfrieren für 4 Bilder, dann ein Schritt zurück |
| Wiedererkennung | Silhouette mit Kapuzenspitze + zu lange Ärmel; rote Jacke als einzige gesättigte Farbe neben der Gefahr; Etikett 005 |
| Integration | immer Kontaktschatten, Randlicht der Szene, Untertitel nie über dem Oberkörper (Held oberhalb y 1150 oder Untertitel nach oben); Bildhöhe des Helden mindestens 45 % in Personenszenen |

### Monster: Bewegungsprofile (Pflicht vor jeder Folge)
Jedes Monster bekommt ein Profil: **Fortbewegung · Ruhehaltung · Drohgeste · Geräusch · Persönlichkeit · Gefahr-Signal.**

| Monster | Fortbewegung | Drohgeste | Geräusch | Persönlichkeit |
|---|---|---|---|---|
| UNDERNEATH (umgesetzt) | nie sichtbar laufend; Arme schießen gelenkweise aus Spalten | Finger tippen einzeln auf den Boden, bevor sie greifen | Kratzen unter Dielen, Kinderweinen | geduldig, lockt statt jagt |
| FACELESS (Folge 1) | gleitet ohne Schritte, Kopf zuerst | fremdes Gesicht drückt von innen gegen den leeren Kopf | Stimmen von Bekannten | täuscht |
| SMILER (Profil v3) | steht still, solange eine Kamera ihn sieht; bewegt sich nur zwischen zwei Bildern | Lächeln wird pro Schnitt einen Zahn breiter | Kamera-Auslöser | spielt |
| ANTLER (Profil v3) | sehr lange, langsame Schritte, Geweih streift Äste | dreht den Kopf zum Geräusch, Geweih vibriert | Knacken von Holz | lauscht |
| CRAWLER (Profil v3) | auf allen vieren, Gelenke falsch herum, schnelle Stopps | quetscht sich durch Lücken, die zu klein sind | Knochenknacken, Schaben | hungrig |

Regel: Kein Monster „erscheint“ einfach. Es wird angedeutet (Geräusch, Schatten, Spur), dann teilweise gezeigt und erst im letzten Drittel ganz.

### Animation und Bild
- Jede Szene hat **eine** motivierte Bewegung (Kamera **oder** Figur **oder** Licht), nicht alle gleichzeitig.
- Licht erzählt: Rotlicht = Gefahr, warmes Licht = Sicherheit, kaltes Licht = Ausgesetztsein.
- Nebel und Partikel nur, wo der Raum es begründet (Gang, Wald, Keller).
- HUD nur bei Ortswechsel oder Zustandsänderung einblenden (2 s), sonst nur das kleine Paar-Abzeichen.

### Storytelling-Regeln
- Jede Entscheidung braucht **Kosten auf beiden Seiten** (keine richtige Antwort, die man ablesen kann).
- Der Gegenstand muss in der Entscheidung eine Rolle spielen (Ressource, Nachteil).
- Jede Wendung wird vorher gesät (Hausschuh in der Zelle → Hausschuh vor der Lücke).

### Ton
Alarm über der Stimme gedämpft. Monster-Signaturgeräusch früh leise, im Finale laut. 0,4–0,8 s Atmo-Rückgang vor Schocks. Eigene Scanner-Klicks pro Sprung, Treffer = Bass + Stempel, Spind = Metallriegel.

### Typografie
Montserrat 900 für alles Gesprochene und Titel; Special Elite nur für diegetische Schrift (Akten, Kreide, Monitore). Weiß + höchstens 2 rote Wörter. Ein Satz = eine Sinneinheit, an Kommas getrennt. Keine Folie mit mehr als 3 Textzeilen außer der Akte.

---

## PHASE 3 – DREHBUCH v3 (Vorschlag, braucht neue Sprachaufnahme, ca. 600 Credits)

Hook und Scan bleiben wie in v2 (Serien-Hook-Aufnahme).

| # | Sprechertext | Bildschirmtext |
|---|---|---|
| 1 | The Underneath. | ZELLE 011 IST LEER |
| 2 | Das Glas ist ganz. Er ist nicht durch die Tür. Er ist durch den Boden. | – |
| 3 | Die Sanduhr. Drei Mal hält sie die Zeit an. Nicht öfter. | STOPPS ▮▮▮ |
| 4 | Die Kommentare haben entschieden: der alte Beobachtungsturm. | IHR HABT ENTSCHIEDEN: TURM |
| 5 | Im Keller ein Bauplan. Sektor drei fehlt. Dahinter eine Tür, die es nicht gibt. | FEHLT |
| 6 | Eine dunkelrote Kapuzenjacke. Wie deine. Etikett: null null fünf. | 005 |
| 7 | Kreide an der Wand: Er greift nie ins Licht. | ER GREIFT NIE INS LICHT. |
| 8 | Die Glühbirne flackert. Noch ein paar Sekunden. | (Birne zählt herunter) |
| 9 | Unter den Dielen weint ein Kind. „Hilf mir. Bitte.“ | – |
| 10 | Hilfst du dem Kind, oder bleibst du im Licht, solange es noch brennt? | A HELFEN / B IM LICHT BLEIBEN |
| B1 | Du bleibst. Vor der Lücke steht ein einzelner Hausschuh. Den kennst du. Aus Zelle elf. | (Rückblende 0,3 s: Hausschuh in der Zelle) |
| B2 | Die Birne geht aus. Arme schießen aus dem Boden. Du drehst die Sanduhr. Ein Stopp weniger. | STOPPS ▮▮ |
| B3 | In der stehenden Zeit rennst du. Bis zur Tankstelle. Grelles Licht. | – |
| B4 | Die Finger greifen bis an den Rand des Lichts und verbrennen. | – |
| B5 | Du hast diese Nacht überlebt. Aber die Uhr der Tankstelle springt auf drei Uhr siebzehn. | 03:16 → 03:17 |
| B6 | Gehst du hinein, oder zurück auf die Straße? Schreib A oder B. | A / B |
| A1 | Du kniest dich hin. Das Weinen hört auf. Dann sagt die Stimme deinen Namen. | – |
| A2 | Er greift nie ins Licht. Du hast es verlassen. | FAILED |
| A3 | Hättest du geholfen? Schreib es in die Kommentare. | – |

Was besser wird:
- Die Entscheidung hat Kosten auf beiden Seiten: Das Licht geht sowieso aus, und das Kind bittet um Hilfe.
- Die Sanduhr ist eine Ressource.
- Der Hausschuh ist vorher gesät.
- A bekommt eine eigene Wendung (der Name).

Länge geschätzt: SUCCESS ca. 68 s, FAILED ca. 55 s.

---

## PHASE 4 – STORYBOARD

### v2 (umgesetzt)
| # | Dauer | Kamera | Figur | Monster | Hintergrund | Animation | Sound | Text | Übergang |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0–1,7 s | Zentralperspektive, Fahrt nach vorn (Skalierung 1 → 1,55 auf den Fluchtpunkt) + Handkamera-Ruckeln | – | Silhouette am Gangende: Atmen, Kopf ruckt, Augenpunkte, huscht weg | Laborgang, Zellentüren mit roten LEDs, Warnschrift | Rundumleuchten drehen, Rotlicht 0,45-s-Puls, Lampen flackern, Nebel | Alarm, Stinger, Glitch beim Kopfruck, Whoosh beim Weghuschen | EIN MONSTER / IST AUSGEBROCHEN. | Abdunkeln → harter Schnitt |
| 2 | 1,7–3,9 s | Nah auf die Zellentür, langsamer Zoom 1 → 1,12 | – | Silhouette hinter Milchglas atmet; Hand schlägt ans Glas, Finger ziehen nach unten, Kopf neigt sich ruckartig | Stahltür, ZELLE ▮▮▮, Warnstreifen | Riss, Wackler, Splitter, Vorwärts-Zoom | Glasriss, Bass, Splittern | DU HAST / KEINE CHANCE. | Splitter → Schwarz |
| 3 | 3,9–8,6 s | Wand frontal, leicht gekippt → gerade, am Ende Fahrt in die Zelle | – | Silhouetten in allen Zellen | Zellenwand 4 × 7 | Scanner mit Bremskurve, Scanlinie, Beinahe-Treffer, Rotblitz | Klick je Sprung, Bass + Stempel beim Treffer | Titel, „ZELLE 011 IST LEER“ | Kamerafahrt in die Zelle |
| 4 | 8,6–11,2 s | Innenraum, leichter Zoom | – | Augen im Spalt, Arme tasten heraus | leere Zelle, Glas intakt, Nummer 011 | Akte klappt auf, Rotlicht-Puls | Stempel, Stinger | Akte + SPECIAL TRAIT | Akte klappt zu |
| 5 | 11,2–15,0 s | Spindwand, Fahrt auf den Spind | – | – | 28 Spinde | grüner Scanner, Tür schwingt auf, Item leuchtet | Klicks, Metallriegel | „SPIND ITM-023 ENTRIEGELT“ | Schnitt |
| ab 15 s | wie v1 (siehe `../06_lastnight_e02/PRODUKTION.md`) | | | | | | | | |

### v3 (Vorschlag, nicht animiert)
- **Szene „Birne zählt“ (Skript 8):** Untersicht auf die Birne. Bei jedem Flackern wird der Lichtkreis am Boden kleiner. Die Figur zieht die Füße ein. Glühfaden-Summen, Stille dazwischen.
- **Szene „Hilf mir“ (9):** Kamera auf Bodenhöhe, Fluchtpunkt in der Dielenlücke. Ein Finger tippt einmal von unten an die Diele. Kinderstimme gefiltert. Untertitel in Anführungszeichen.
- **Szene „Entscheidung“ (10):** keine Folie. Das Bild teilt sich diagonal: links die Lücke im Dunkel (A), rechts der Lichtkreis (B). Die Buchstaben stehen klein in der Szene, 3 Herzschläge Countdown.
- **Szene „Stillstand“ (B3):** Die Welt wird entsättigt, Staub steht in der Luft. Nur der Held hat Farbe. Die Kamera folgt ihm seitlich durch die erstarrten Arme (Parallaxe). Sand-Rieseln ist das einzige Geräusch.
- **Szene „Ende“ (B5–B6):** Die SUCCESS-Zeile erscheint in der Tankstellenszene auf der Scheibe. Die Uhr springt, im Spiegelbild der Scheibe steht eine zweite Kapuzenfigur (Gänsehaut). Daraus geht es direkt in die A/B-Abstimmung als beleuchtete Zapfsäulen-Anzeigen. Keine drei Folien hintereinander.

---

## PHASE 5 – PRODUKTIONSPLAN

### Technisch (umgesetzt)
- `_serie/opening.py` → `hook(t0, t1, tw)`: zwei Szenen, Wortzeiten aus `words_intro.json`. Gibt die Splitter-Zeit für den Ton zurück.
- `_serie/containment.py` → `wall(kind, entry, ep, t0, t_stop, t1, title, sub)`:
  - `layout()` liefert 28 Felder.
  - `scan_path()` ist deterministisch aus `reel_seed`, der letzte Sprung ist das gespeicherte Ergebnis.
  - Kamerafahrt in das Treffer-Feld.
  - Neue Datenbank-Einträge erscheinen automatisch. Ab 29 Feldern braucht es eine 5. Spalte (assert).
- `build.py` (07): Hook, Wand und Spinde eingebaut; Zellen-Innenraum; Untertitel an Kommas getrennt; Regie-Tags beim Laden der Wortzeiten entfernt.
- Ton: Alarm 0–2,2 s, Glasriss beim Schlag, Splittern bei „Chance.“, Metallriegel beim Spind, Klicks pro Sprung.

### Prompts pro Szene (nur Prompts – damit wurde nichts erzeugt)
1. Gang: „flat 2D dark vector illustration, one-point perspective laboratory corridor, rotating red emergency beacons, floor fog, flickering ceiling panels, a very tall thin hunched silhouette with arms reaching the floor at the far end, thin black outlines, cel shading, 9:16, cinematic“
2. Zellentür: „flat 2D, steel cell door with frosted window, a long grey hand with elongated fingers and pale claws pressed against the glass from inside, cracks spreading, blurred breathing silhouette behind, red alarm light“
3. Zellenwand: „flat 2D UI-in-world, wall of 28 small containment cells with creature silhouettes and ID numbers, one cell sealed with hazard hatching labelled 005, red scanner frame, dark lab“
4. Spindwand: „flat 2D, wall of 28 green emergency lockers with item labels, one locker door swinging open revealing a glowing hourglass“
5. Outcast 2.0 (Turnaround): „flat 2D dark illustration, young thin man early twenties, deep dark-red hoodie with hood up casting shadow over forehead, sleeves too long with thumb holes, black shirt and trousers, scar vertically through right eyebrow, strand of black hair over left eye, slightly hunched posture, front / 3/4 / side / back, white '005' tag on shoe heel“
6. Stillstand (v3): „desaturated frozen basement, grey jointed arms suspended mid-air, dust particles frozen, only the young man in the red hoodie in full colour running between them“

---

## PHASE 6 – QUALITÄTSKONTROLLE

| Kriterium | v1 | v2 (umgesetzt) | v3 (Plan) |
|---|---|---|---|
| Erstes Bild | grauer Blitz | Alarmgang mit Rotlicht | = v2 |
| Monster im Hook | statisches Gesicht | Silhouette mit Haltung, Kopfruck, Hand, Glas zerspringt | = v2 |
| Zufall glaubwürdig | 3–5 Karten sichtbar | alle 26 + 28 gleichzeitig, Seed sichtbar, Beinahe-Treffer | = v2 |
| Zufall erzählt | Menü | Teil der Welt (leere Zelle, Notfall-Spind) | = v2 |
| Logik Kuppel ganz | ungeklärt | gezeigt: Glas ganz, Spalt im Boden | auch gesprochen |
| Untertitel | zerrissene Sätze, 1 Regie-Tag | Sinneinheiten, Tag entfernt | = v2 |
| Held integriert | nein | unverändert | Outcast 2.0 |
| Entscheidung mit Kosten | nein | unverändert | ja |
| Endsequenz | 3 Folien | unverändert | eine bewegte Szene |
| Länge | 81,8 / 68,0 s | 81,8 / 68,0 s | ca. 68 / 55 s |

**Ehrliches Urteil:** v2 ist in den ersten 15 Sekunden deutlich besser. Dort entscheidet TikTok, ob jemand bleibt. Die Mitte und das Ende sind noch v1-Qualität. Der größte offene Hebel ist Skript v3 (Entscheidung mit Kosten) zusammen mit Outcast 2.0.
