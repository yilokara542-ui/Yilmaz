# KAMMERWELT · Folge 3 „DIE JAGD“ · Konzept für die fortlaufende Monsterwelt

**Auftrag (19.12.2026):** „ULTIMATE HORROR UNIVERSE – Die Entwicklung einer fortlaufenden Monster-Survival-Serie“, 15 Teile.
Gewünscht waren: Analyse des aktuellen Videos, was bleibt, was besser werden muss, Storyplan, neues Skript für 90–120 s, Szenenplan mit Zeiten, Voice-over und Dialoge, Animation, Kamera, Ton und Musik, Monsterpositionen und Kontinuitätsplan.

> **Stand: Konzept und Planung, kein fertiges Video.**
> - Für Folge 3 gibt es noch **keine** Sprachaufnahme, **keine** neuen Zeichnungen und **keinen** Render.
> - Fertig und getestet ist der Weltzustand (`videos/_serie/kammerwelt/`). Er baut sich aus den Folgen auf und prüft die Kontinuität automatisch.
> - Was für die Produktion noch fehlt, steht in Abschnitt 13.

Weltzustand vor und nach dieser Folge: `videos/_serie/kammerwelt/WELTZUSTAND.md`. Weltkarten: `weltkarte_nach_f02.png` und `weltkarte_nach_f03.png`.

---

## 1. Analyse des aktuellen Videos (Folge 2 v4, „ER SPÜRT JEDEN SCHRITT“)

| Bereich | Befund |
|---|---|
| Aufbau | Titel → Auswahl an der Kammerwand → Steckbrief → Wald → Kiste mit Kugel → Vision → Beweis (Zapfen) → Entscheidung A/B → Ende → Cliffhanger → Abstimmung. Klar, schnell, gut lesbar. |
| Länge | 64,3 s (A) / 55,6 s (B). Für die neue Vorgabe (90–120 s) zu kurz. Die Geschichte endet, bevor sie sich ausbreiten kann. |
| Hook | Seit v4 beginnt die Folge mit dem Titel „19 MONSTER. EIN AUSBRUCH.“. Das ist stark als Serien-Marke, aber **ohne Bezug zur Vorfolge**. Wer Folge 1 gesehen hat, erfährt nicht, wo der Held gerade ist. |
| Monsterwelt | **Das Hauptproblem.** THE WEEPING GIRL aus Folge 1 kommt nicht vor. Sie ist nicht gefangen, aber auch nicht mehr da. Genau das soll die neue Serie nicht mehr tun. |
| Monster | THE CRAWLER ist gut umgesetzt: Er ist blind, spürt Erschütterungen und wird zuerst nur in Teilen gezeigt (Fühler, Bodenringe, POV). Die Regel wird vor der Entscheidung bewiesen (der Zapfen). |
| Gegenstand | Die Seherkugel hat eine echte Rolle (Vision vor der Entscheidung). Sie verschwindet danach aber aus der Geschichte. Ein Inventar gibt es nicht. |
| Held | Ruhig und misstrauisch, mit passenden Ausdrücken. Schuhe ausziehen und den Schuh werfen: gute körperliche Handlung. |
| Ende | „KAMMER 08: ÜBERLEBT.“ klingt, als wäre das Monster erledigt. Es lebt aber weiter unter dem Wald. Das FAILED-Ende tötet den Helden, und eine Serie mit fortlaufender Welt braucht einen gültigen Strang. |
| Cliffhanger | „Aber in Kammer eins hat sich etwas bewegt.“ funktioniert und ist echt gezogen: Folge 3 = K-01. |
| Ton und Pausen | Seit v4 sauber: Schnitte in den Atempausen, Stille nur vor Schrecks, Untertitel wortgleich. |
| Bild | Totale, Push-in, POV, Monster in Teilen. Schwächen: Die Hände an der Kugel sind schlicht, und Welt-Spuren fehlen (keine beschädigten Orte, keine Spuren früherer Monster). |
| Bekannte Unstimmigkeit | Am Ende von Folge 1 kratzt schon etwas im Geäst („KAMMER 8 IST OFFEN“), obwohl der Crawler erst in Folge 2 ausbricht. Ab jetzt zählt das als **Warnung**: Das Schild ist ein Labor-Alarm, das Kratzen kam von Ästen. Der Weltzustand führt den Ausbruch in Folge 2. |

## 2. Das bleibt

1. **Marke:** Name KAMMERWELT, Kammerwand mit 20 Kammern, 03:17, Farbsystem (Rot Gefahr, Orange Labor, Violett Vision, Blau Nacht, Grün Erfolg).
2. **Die Ziehung:** echter Zufall (`draw20.py`, gespeichert in `draws20.json`); gezeigt = erzählt. Folge 3 ist schon gezogen: **K-01 THE LAUGHING MAN + SCANNER** (18.12., 18:25).
3. **Schnelle Auswahl:** Scroll über die Wand, Zögern, harter Stopp. Kein Durchzählen.
4. **THE OUTCAST** unverändert (rote Kapuzenjacke, Narbe, ruhig und misstrauisch) und genau **ein** Vergangenheits-Hinweis pro Folge.
5. **Monster in Teilen zeigen**, dann einmal groß. Dazu Monster-POV.
6. **Regel vor der Entscheidung beweisen** (fair). Entscheidung A/B mit 3-2-1. Abstimmung „Schreib A oder B“.
7. **Ton-Regeln aus v4:** Sprachschnitte nur in gemessenen Atempausen, Stille nur vor Schrecks, Stimme = Untertitel, Animation nicht unter den Untertiteln, großer Bildtext nie in der zoomenden Kamera.
8. **Kein Monster vor dem Titel** (Feedback 19.12.). Die Hook zeigt bekannte Monster nur als **Spuren** (Tropfen, Klicken), nie ein neues Monster vor dem Titel.

## 3. Das muss besser werden

| # | Problem | Neu |
|---|---|---|
| 1 | Frühere Monster verschwinden | **Persistente Monsterwelt (R1–R6)**, technisch geprüft in `world.py`. Ab Folge 3 Pflicht: mindestens ein bekanntes Monster und mindestens eine Szene mit zwei Monstern. |
| 2 | Kein Bezug zur Vorfolge | Die Hook beginnt genau da, wo die letzte Folge aufgehört hat (Ort, Zustand, Gegenstände). |
| 3 | Jede Folge spielt woanders | **Feste Weltkarte** mit 13 Orten und Wegen. Der Held reist nur entlang der Wege. Besuchte Orte bleiben und verändern sich. |
| 4 | Gegenstände verschwinden | **Inventar** mit Status (im Besitz, verbraucht, verloren) und Ladungen. Alte Gegenstände werden wiederverwendet (Lampe in Folge 3). |
| 5 | „KAMMER 08: ÜBERLEBT.“ täuscht | Neue Ergebnis-Karte: **„NACHT 3 ÜBERLEBT · 3 MONSTER FREI“** bzw. **„NACHT 3 NICHT ÜBERLEBT“** mit Warum-Zeile. |
| 6 | Zwei Enden, keins gültig | **Kanon = Überlebens-Ende** (R6). Das andere Ende ist ein „Was wäre wenn“ und ändert die Welt nicht. |
| 7 | Monster agieren allein | **Monster-Interaktion** über ihre Fähigkeiten: In Folge 3 greift der Crawler den Clown an, weil dessen Schuhe laut aufschlagen. |
| 8 | Zu kurz | **90–120 s**, aber nicht gestreckt: jede Szene mit Zweck, ruhige Momente nur vor Schrecks. |
| 9 | Keine Welt-Spuren | Beschädigte Orte (aufgewölbter Asphalt), Spuren früherer Monster (Tränen auf der Windschutzscheibe), Monster im Hintergrund, die der Zuschauer **vor** dem Helden sieht. |
| 10 | Wiederholte Floskeln | Keine Sätze wie „Du hast keine Chance“ oder „Es kommt näher“. Jeder Satz kündigt Gefahr an, bringt Information, treibt die Handlung, erklärt eine Entscheidung oder bereitet eine Überraschung vor. |

## 4. Storyplan Folge 3 „DIE JAGD“

**Ausgangslage (Kanon nach Folge 2):**
- `[FB 19.12.]` Folge 2 endet mit der letzten Ladung der Seherkugel: Die Vision zeigt im Labor, wie das Glas von Kammer 1 bricht. Folge 3 knüpft daran an: Er weiß, was ausgebrochen ist, bevor es ihn findet. Der Ausbruch selbst (03:17, Ziehung) passiert in Folge 3.
- Der Held ist in der Hütte, barfuß, mit einem Schuh in der Hand.
- Im Inventar: TASCHENLAMPE (1 Balken, aus Folge 1) und SEHERKUGEL **verbraucht** (die letzte Ladung zeigte am Ende von Folge 2, wie das Glas von Kammer 1 bricht; seitdem schwarz und gesprungen, er trägt sie noch).
- Frei: THE WEEPING GIRL (zuletzt im Wald, vom Wiegenlied beruhigt) und THE CRAWLER (unter dem Boden rund um die Hütte).

| Pflichtpunkt | Umsetzung |
|---|---|
| 1. Starke Hook | Die Hütte ist umzingelt: Unter den Dielen klickt der Crawler, durch das Dach tropfen schwarze Tränen. Er darf nicht gehen und sich nicht umdrehen. |
| 2. Bezug zur Vorfolge | Barfuß, ein Schuh, dieselbe Hütte, dieselbe Nacht. Das Wiegenlied aus Folge 1 rettet ihn wieder. |
| 3. Neues Ereignis | 03:17: Das System öffnet Kammer 1. |
| 4. Neue Gefahr | THE LAUGHING MAN wird zu einem Menschen, dem man vertraut. Nur die roten Schuhe bleiben. |
| 5. Moment mit bekanntem Monster | Hook mit zwei bekannten Monstern. Auf der Straße: Tränenspur auf der Windschutzscheibe (nur der Zuschauer sieht sie), Crawler unter dem Asphalt. |
| 6. Neue Entwicklung | Die Hütte gehört zum Labor (Laborregal). Der Held kennt den „Wachmann“ aus dem Labor. Monster greifen einander an. |
| 7. Schwere Entscheidung | **A:** zum Wachmann ins Auto laufen (Rettung, aber Schritte auf dem Asphalt). **B:** stehen bleiben und den **letzten** Lampenbalken auf ihn richten (dann ist er im Dunkeln). Hinweis vorher: Der Scan bricht ab, der Bildschirm zeigt „SCHATTEN ≠ KÖRPER“. |
| 8. Starker Abschluss (Kanon B) | Im Licht hat der Wachmann den Schatten eines Clowns. Der Clown lacht und springt, seine Schuhe knallen auf den Asphalt, und der Crawler bricht **unter ihm** auf. Die Monster kämpfen, keins wird besiegt. Der Held kriecht davon. Die Lampe ist leer. |
| 9. Cliffhanger | Am Dorfrand sieht er zurück: Auf dem Autodach steht ein Junge mit roter Jacke, seiner Narbe und roten Schuhen. Der Clown trägt jetzt **sein** Gesicht. |

**Ende A (Was wäre wenn):** Er rennt. Jeder Schritt hallt durch den Asphalt. Der Wachmann hält die Tür auf und lächelt zu breit. Schwarz. „NACHT 3 NICHT ÜBERLEBT. Er sah aus wie jemand, dem du vertraust.“

**Fairness:**
- Die Regel (rote Schuhe) steht im Steckbrief.
- Der Zuschauer sieht die roten Schuhe in Nahaufnahme vor der Entscheidung.
- Der Scanner zeigt „SCHATTEN ≠ KÖRPER“.
- Dass der Crawler auf Schritte reagiert, weiß man seit Folge 2.
- Schwer bleibt die Entscheidung trotzdem: Der Wachmann ist ein bekanntes Gesicht und bietet ein Auto an. Die Lampe hat nur noch einen Balken, und Licht verrät die eigene Position.

**Vergangenheits-Hinweis (genau einer):** Er kennt das Gesicht des Wachmanns, aus dem Labor. Der Laughing Man verwandelt sich immer in eine **vertraute** Person. Also war der Held schon einmal im Labor.

## 5. Skript (Viktor + Wachmann), Ende B = Kanon

Die Zeiten sind geplant: Viktors Tempo aus Folge 2 (2,36 Wörter/s) plus die eingeplanten Pausen. Die echten Zeiten kommen nach der Aufnahme aus den gemessenen Pausen, wie in v4.

| Zeit (s) | Sprecher | Text |
|---|---|---|
| 0,0–9,3 | Viktor | „Du hast es in die Hütte geschafft. Barfuß. Ein Schuh in der Hand. Unter den Dielen: ein Klicken. Er ist noch da.“ |
| 9,3–9,9 | – | **Stille** (Tropfen) |
| 9,9–18,4 | Viktor | „Dann tropft es. Schwarz. Durch das Dach. Sie hat dich wiedergefunden. Gehen kannst du nicht. Umdrehen darfst du dich nicht.“ |
| 18,4–20,6 | – | Uhr springt auf 03:17, Alarm |
| 20,6–24,8 | Viktor | „Unter dem Wald: drei Uhr siebzehn. Das System wählt wieder.“ |
| 24,8–25,8 | – | Stopp, Glas springt |
| 25,8–33,5 | Viktor | „Kammer eins. The Laughing Man. Er wird zu jemandem, dem du vertraust. Nur die roten Schuhe bleiben gleich.“ |
| 33,8–39,7 | Viktor | „Drei Monster sind jetzt frei. Auf dem Regal liegt ein Scanner aus dem Labor.“ |
| 40,2–46,5 | Viktor | „Du summst das Lied von gestern. Das Tropfen wird leiser. Ferse zuerst, zur Tür hinaus.“ |
| 47,7–55,0 | Viktor | „Die Waldstraße. Der Asphalt ist aufgewölbt, als wäre etwas darunter entlanggekrochen. Ein Auto. Die Tür steht offen.“ |
| 55,4–58,4 | **Wachmann** | „Hey! Junge! Hier rüber, ich bring dich raus!“ |
| 58,7–63,4 | Viktor | „Ein Wachmann. Du kennst dieses Gesicht. Aus dem Labor. Aber woher?“ |
| 64,0–68,7 | Viktor | „Du hebst den Scanner. Er braucht drei Sekunden. Eins. Zwei. Abgebrochen.“ |
| 69,0–70,9 | **Wachmann** | „Was ist los? Komm schon!“ |
| 71,1–80,4 | Viktor | „Unter dem Asphalt klickt es. Läufst du zu ihm, zum Auto? Oder bleibst du stehen und gibst ihm deinen letzten Balken Licht?“ |
| 80,4–82,8 | – | 3 – 2 – 1 |
| **B** 83,0–96,6 | Viktor | „Du bleibst stehen. Klick. Im Licht steht der Wachmann. Aber sein Schatten trägt einen schiefen Hut. Er lacht und springt. Die Schuhe knallen auf den Asphalt. Der Boden bricht auf. Unter ihm.“ |
| **B** 97,2–101,4 | Viktor | „Die Lampe ist leer. Du kriechst durch den Graben davon.“ |
| **B** 102,4–110,0 | Viktor | „Am Dorfrand siehst du zurück. Auf dem Autodach steht ein Junge. Rote Jacke. Deine Narbe. Und rote Schuhe.“ |
| **A** 83,0–91,7 | Viktor | „Du rennst. Jeder Schritt hallt durch den Asphalt. Der Wachmann hält dir die Tür auf. Er lächelt. Viel zu breit.“ |
| **A** 92,9–97,0 | Viktor | „Nacht drei: nicht überlebt. Er sah aus wie jemand, dem du vertraust.“ |
| B 110,8–115,1 / A 102,8–107,1 | Viktor | „Drei sind frei. Auto oder Licht? Schreib A oder B.“ |

**Länge:** Ende B (Kanon) ≈ **117,6 s**, Ende A ≈ **113,7 s**. Zusammen sind es 243 + 31 Wörter. Kein Satz kommt doppelt vor, und keine der verbotenen Floskeln.

Der Gesprächsanteil ist klein: zwei kurze Zeilen des Wachmanns. Er spricht freundlich und etwas zu fröhlich. Am Ende von B läuft unter dem Bild ein **rückwärts laufendes Kichern** (der Sound des Laughing Man aus der Datenbank).

## 6. Szenenplan mit Zeiten (Ende B = Kanon)

Für jede Szene: Bild und Animation, Kamera, Held, Monster mit Position und Interaktion, Ton und Musik, Übergang. Die Untertitel sind wortgleich zur Stimme, max. 4 Wörter, y ≈ 1215–1400. Alle Bildaktion liegt über y 1440.

### S1 Hook: die Hütte (0,0–9,3)
- **Bild/Animation:** Innenraum der Hütte, Nacht. Ein warmer Lichtstreifen fällt durch den Türspalt (aus Folge 2). Bodendielen mit Ritzen. In der Mitte steht er, ein Fuß nackt, in der Hand der Schuh. Ab Bild 1 steht oben „KAMMERWELT · FOLGE 3“ (0–2,5 s) und darunter klein „DIE JAGD“.
- **Kamera:** Totale von schräg oben (Figur klein), langsamer Dolly nach unten auf Dielenhöhe. Bei „Klicken“ Schnitt auf extreme Nahaufnahme der Ritze.
- **Held:** steht still, Atem sichtbar, Augen gehen nach unten. `look_around` nur mit den Augen, kein Schritt.
- **Monster:** **CRAWLER unter den Dielen.** Zuerst nur Staub, der aus den Ritzen springt, dann ein Fühler, der kurz durch die Ritze tastet. Position: genau unter ihm.
- **Ton:** Hütten-Atmo (Holz knarzt, Wind), leises Klicken von unten (das Crawler-Sound-Motiv aus Folge 2). Musik: tiefer Drone, sehr leise.
- **Übergang:** harter Schnitt auf das Dach.

### S2 Die Tränen (9,3–19,5)
- **Bild/Animation:** 0,6 s Stille. Dann fällt ein schwarzer Tropfen aus einer Dachritze **hinter** ihm und landet im Lichtstreifen. Dann ein zweiter und ein dritter. Blaues Geisterglimmen an der Dachkante.
- **Kamera:** Nahaufnahme des Gesichts von vorn. Hinter seiner Schulter (unscharf) fallen die Tropfen. Der Zuschauer sieht sie vor ihm.
- **Held:** Augen weit, `fear` subtil, er dreht **nicht** den Kopf, nur die Augen zur Seite (wie in Folge 1). Bei „Gehen kannst du nicht“: Blick nach unten. Bei „Umdrehen …“: Blick zur Seite.
- **Monster:** **WEEPING GIRL auf dem Dach**, unsichtbar: nur Tropfen, Glimmen und ein Haarstrang, der kurz durch die Ritze hängt. **Zwei-Monster-Szene:** unten der Crawler, oben sie.
- **Ton:** Stille, Tropfen, leises Schluchzen von hinten oben, Klicken von unten. Die Musik setzt aus.
- **Übergang:** Die Wanduhr der Hütte springt von 03:16 auf 03:17. Schnitt ins Labor.

### S3 Labor, 03:17 (19,5–25,5)
- **Bild/Animation:** die Kammerwand mit 20 Kammern; K-07 und K-08 sind **zerbrochen und leer** (Welt-Kontinuität). Leitstand „ZUFALLSAUSWAHL“. Schneller Schlangenlinien-Scroll (wie in Folge 2), Zögern, harter Stopp auf K-01. Die anderen Kammern werden dunkel.
- **Kamera:** Scroll mit Bewegungsunschärfe, Stopp mit Ruck.
- **Monster:** THE LAUGHING MAN in K-01: steht still, dann ruckt der Kopf in drei Stufen schief.
- **Ton:** Alarm, Ticks pro Kammer, Stopp-Hit. Die Musik wird lauter (Labor-Thema).
- **Übergang:** Riss im Glas → S4.

### S4 Ausbruch K-01 (25,5–33,6)
- **Bild/Animation:** Das Glas springt (stilisierte Splitter). Er steigt heraus, tänzelnder Seitschritt. Nahaufnahme: Die Schminke reißt. **Verwandlung als Probe:** Ein Glitch macht ihn kurz zu einem Laborarzt im Kittel. Nur die roten Schuhe bleiben, der Schatten an der Wand bleibt ein Clown (Schwäche, aber noch nicht ausgesprochen). Name groß: „THE LAUGHING MAN“, darunter „K-01“.
- **Kamera:** Push-in auf das Gesicht, dann Tilt nach unten auf die Schuhe (Schuhe groß im Bild bei „rote Schuhe“).
- **Ton:** Glas, rückwärts laufendes Kichern, quietschende Gummisohlen, ein einzelner Hupton beim Stopp.
- **Übergang:** Schnitt zurück in die Hütte.

### S5 Inventar und Scanner (33,6–40,0)
- **Bild/Animation:** In der Hütte schwenkt der Blick auf ein Laborregal (Laborlogo, Kabel). Darauf liegt der SCANNER mit grünem Display. Kleine **Inventar-Leiste** am oberen Rand für 3 s: LAMPE ▮ (1 Balken), KUGEL ☐ (leer, schwarz), SCHUH ×1, SCANNER (neu, ploppt grün auf). Dazu oben „3 MONSTER FREI“.
- **Kamera:** POV-Schwenk zum Regal, die Hand (roter Ärmel) greift zu.
- **Ton:** Scanner piept beim Einschalten.
- **Übergang:** Hand nimmt den Scanner, Schnitt auf die Tür.

### S6 Raus aus der Hütte (40,0–47,3)
- **Bild/Animation:** Er summt (Notenzeichen steigen auf, wie in Folge 1). Die Tropfen ziehen von der Tür weg, das Glimmen wandert über das Dach nach hinten. Dann gehen die Füße barfuß, **Ferse zuerst**, über die Dielen. Die Ritzen bleiben ruhig.
- **Kamera:** Füße in Nahaufnahme (über y 1440), dann Totale der Hütte von außen: Er tritt hinaus.
- **Monster:** Weeping Girl beruhigt (bleibt aktiv). Crawler hört nichts.
- **Ton:** Summen des Wiegenlieds (Melodie aus Folge 1), sehr leise Schritte, das Klicken wird leiser.
- **Übergang:** Wischer durch einen Baumstamm.

### S7 Die Waldstraße (47,3–55,2): die Welt reagiert
- **Bild/Animation:** Asphaltstraße im Mondlicht. Ein **aufgewölbter Riss** läuft quer über die Straße (Crawler-Gang). Ein umgeknicktes Warnschild „LABOR · SPERRGEBIET“. Ein Auto mit offener Fahrertür, Innenlicht flackert. **Nur der Zuschauer sieht es:** Auf der Windschutzscheibe läuft eine schwarze Tränenspur. Sie ist ihm gefolgt.
- **Kamera:** seitliche Kamerafahrt mit Parallax, Figur klein. Kurzer Detail-Insert der Windschutzscheibe (1 s).
- **Held:** `look_around`, misstrauisch, bleibt am Straßenrand (Gras dämpft die Schritte).
- **Monster:** Weeping Girl als Spur, Crawler-Riss.
- **Ton:** Wind, das Innenlicht summt, ein Tropfen auf Blech.
- **Übergang:** ein Lichtkegel kommt die Straße herauf.

### S8 Der Wachmann (55,2–63,7)
- **Bild/Animation:** Ein Wachmann im dunklen Uniformhemd, mit Mütze und Taschenlampe, winkt freundlich. **Insert für den Zuschauer:** Schnitt auf seine Füße, **rote, viel zu große Clownsschuhe** (1,2 s). Der Held sieht nur das Licht im Gesicht.
- **Kamera:** POV des Helden (Wachmann halbnah), Insert Schuhe, Push-in auf das Gesicht des Helden bei „Du kennst dieses Gesicht“.
- **Held:** `unsure` → kurzes Wiedererkennen (Brauen hoch), dann `suspicious`.
- **Monster:** LAUGHING MAN als Wachmann, 20 m entfernt auf der Straße, mitten auf dem Asphalt. Sein Kopf kippt kurz 10° (Tick).
- **Ton:** Stimme des Wachmanns. Die Musik setzt aus. Bei den Schuhen quietscht eine Gummisohle.
- **Übergang:** Hand hebt den Scanner.

### S9 Der Scan (63,7–68,9)
- **Bild/Animation:** Grüne Laserlinie aus dem Scanner. Das Display zählt „1 … 2 …“. Der Wachmann tritt hinter das Auto, die Sicht ist weg. Display: „SCAN ABGEBROCHEN“, darunter flackert kurz **„SCHATTEN ≠ KÖRPER“**.
- **Kamera:** Über-die-Schulter, das Display groß im Vordergrund (Text liegt in einer festen Ebene, nicht in der Kamera).
- **Ton:** Scanner-Piepen, Datenrauschen, Abbruch-Ton.
- **Übergang:** hart auf den Wachmann am Auto.

### S10 Die Entscheidung (68,9–83,0)
- **Bild/Animation:** Der Wachmann hält die Autotür auf. Vor seinen Füßen zittert der Asphalt-Riss (der Crawler ist unter der Straße). Karten oben: **A ZUM AUTO** (rot) und **B LICHT AN · LETZTER BALKEN** (blau), dann 3-2-1.
- **Kamera:** Totale (Held links, Auto rechts, Riss dazwischen), Countdown über dem Kopf. Die Karten verdecken kein Gesicht.
- **Monster:** **Drei Gefahren im Bild:** Clown vorn, Crawler darunter (Riss zittert), Tränenspur am Auto.
- **Ton:** Klicken unter dem Asphalt, Herzschlag, Countdown-Piepen.
- **Übergang:** Schnitt auf die Lampe.

### S11B Licht an (83,0–101,8), Kanon
- **Bild/Animation:**
  - Klick. Der letzte Balken leuchtet. Im Kegel steht der Wachmann.
  - Sein **Schatten** auf dem Asphalt hat einen schiefen Melonenhut und lange Clownsarme.
  - Das Gesicht des Wachmanns grinst und reißt in der Schminke auf.
  - Er lacht und springt auf den Helden zu. **Beide Schuhe knallen auf den Asphalt.**
  - Der Boden bricht **unter ihm** auf: Panzerplatten, Fühler, Mandibeln (stilisiert, kein Gore).
  - Der Clown springt seitlich weg auf das Autodach. Der Crawler wühlt unter dem Auto und jagt seinen Sprüngen nach.
  - Die Lampe erlischt. Der Held kriecht in den Graben.
- **Kamera:** POV mit Lampe, Detail Schatten, schneller Wechsel Clown/Boden (unter 1 s pro Einstellung = Paniksequenz), Totale von oben: beide Monster am Auto, der Held klein im Graben.
- **Held:** `startle`, dann `hide`, kriecht (langsame Kriechbewegung).
- **Monster-Interaktion:** Der Crawler greift den Clown an, weil dessen Schuhe laut aufschlagen. Der Clown weicht tänzelnd aus. **Keiner wird besiegt** (R1).
- **Ton:** Lampenklick, rückwärts Kichern, zwei Schuh-Knalle, Erdbruch, Kreischen von Metall, dann nur noch Klicken in der Ferne. 0,6 s Stille vor „Die Lampe ist leer“.
- **Übergang:** Graben → Totale des Dorfrands.

### S12 Cliffhanger am Dorfrand (101,8–110,4)
- **Bild/Animation:** Ortsschild, dunkle Häuser. Er dreht sich um (hier ist es sicher: das Weinen ist weg). In der Ferne auf dem Autodach steht der Clown. Glitch, und er wird zum **Helden selbst**: rote Kapuzenjacke, Narbe, aber **rote Clownsschuhe**. Der Kopf kippt in drei Stufen. Er winkt.
- **Kamera:** über die Schulter, langsamer Zoom auf die Gestalt (Monster, kein Zoom auf den Helden). Letztes Bild: die roten Schuhe.
- **Ton:** völlige Stille, dann ein einzelner Hupton und das rückwärts laufende Kichern.
- **Text:** keine Untertitel nötig (Stimme kurz). Am Ende groß: **„NACHT 3 ÜBERLEBT · 3 MONSTER FREI“** (grün/rot, feste Ebene).

### S13 Abstimmung (110,4–117,6)
- **Bild:** „AUTO ODER LICHT?“, Karten A/B, „SCHREIB A ODER B“. Darunter **Kammerwand-Leiste:** K-01, K-07, K-08 offen, 17 zu. Klein: „FOLGE 4 · KEIN SICHERER ORT“.
- **Ton:** Musik-Akzent, dann ausklingen.

**Ende A (83,0–~107):** Er rennt, Ringe bei jedem Schritt (wie in Folge 2). Der Wachmann hält die Tür auf, sein Lächeln wird zu breit, dann Blackout. „NACHT 3 NICHT ÜBERLEBT“, darunter „Er sah aus wie jemand, dem du vertraust.“ Danach S13.

## 7. Dialoge und Voice-over

- **Erzähler:** Viktor (wie Folge 1 und 2), **eine** Aufnahme für den ganzen Erzähltext, `generations_count` 1. Regie: ruhig, leise, dichter als in Folge 2. „Abgebrochen.“ trocken. Die drei kurzen Sätze im Cliffhanger („Rote Jacke. Deine Narbe. Und rote Schuhe.“) mit Pausen.
- **Wachmann:** eine **zweite Stimme** (deutsch, männlich, mittleres Alter, freundlich, eine Spur zu fröhlich). Zwei Zeilen in einer Aufnahme. Die Stimme wird bei der Produktion aus der ElevenLabs-Liste gewählt, nicht erfunden.
- **Laughing Man:** keine Worte. Nur Kichern rückwärts, Hupton, Gummisohlen.

## 8.–10. Animation, Kamera, Ton (Übersicht)

| Szene | Animation (Kern) | Kamera | Ton / Musik |
|---|---|---|---|
| S1 | Staub aus Ritzen, Fühler | Totale → Dielenhöhe → Detail | Holz, Klicken, Drone leise |
| S2 | Tropfen hinter ihm, Haarstrang | Gesicht nah, Tropfen unscharf hinten | **Stille**, Tropfen, Schluchzen |
| S3 | Scroll, Stopp, Kopf ruckt | Scroll mit Unschärfe | Alarm, Ticks, Labor-Musik |
| S4 | Glas, Seitschritt, Glitch-Verwandlung, Schatten | Push-in Gesicht, Tilt auf Schuhe | Glas, Kichern, Hupton |
| S5 | Regal, Inventar-Leiste | POV-Schwenk, Hand | Scanner-Piep |
| S6 | Summen (Noten), Tropfen ziehen ab, Fersengang | Füße nah, Totale außen | Wiegenlied gesummt |
| S7 | Riss im Asphalt, Auto, Tränen auf der Scheibe | seitliche Fahrt, Insert | Wind, Tropfen auf Blech |
| S8 | Wachmann winkt, Insert Schuhe | POV, Insert, Push-in Held | Stimme, Musik weg, Quietschen |
| S9 | Laserlinie, Display bricht ab | über die Schulter | Piepen, Abbruch |
| S10 | Tür auf, Riss zittert, Karten | Totale mit drei Gefahren | Klicken, Herz, Countdown |
| S11B | Schatten-Clown, Sprung, Boden bricht, Kampf | POV, schnelle Wechsel, Vogelperspektive | Knalle, Erdbruch, Kreischen |
| S12 | Glitch zum Doppelgänger, Kopf kippt | über die Schulter, Zoom auf ihn | **Stille**, Hupton, Kichern |
| S13 | Karten, Kammerleiste | statisch mit leichtem Drift | Akzent, Ausklang |

**Musik-Kurve:**
1. Drone leise (S1)
2. weg (S2)
3. Labor-Thema laut (S3–S4)
4. leise Spannung (S5–S7)
5. weg beim Wachmann (S8)
6. Puls (S10)
7. Hits (S11)
8. Stille (S12)
9. Ausklang (S13)

## 11. Monsterpositionen und Interaktionen

| Zeit | THE CRAWLER (K-08) | THE WEEPING GIRL (K-07) | THE LAUGHING MAN (K-01) |
|---|---|---|---|
| 0–9 | unter den Dielen, direkt unter dem Helden | – | in K-01 (Labor) |
| 9–19 | unter den Dielen | **auf dem Dach**, hinter ihm | in K-01 |
| 19–34 | unter der Hütte | auf dem Dach | Auswahl, Ausbruch (Labor) |
| 40–47 | unter der Hütte, hört nichts | beruhigt, zieht nach hinten ab | auf dem Weg nach oben |
| 47–55 | **unter der Straße** (Riss) | **Tränen auf der Windschutzscheibe** (nur der Zuschauer sieht sie) | – |
| 55–83 | unter der Straße, der Riss zittert | am Auto (Spur) | **als Wachmann** auf der Straße, dann am Auto |
| 83–101 | **bricht unter dem Clown auf**, wühlt unter dem Auto | – | Schatten-Clown, Sprung, **Autodach** |
| 102–110 | unter der Straße (Klicken fern) | – | auf dem Autodach, **trägt das Gesicht des Helden** |

**Interaktionen in dieser Folge:**
1. **Zwischen zwei Gefahren** (S1–S2): Der Crawler verbietet Schritte, das Weeping Girl verbietet das Umdrehen.
2. **Der Zuschauer sieht zuerst** (S2, S7, S8): Tropfen hinter ihm, Tränen auf der Scheibe, rote Schuhe.
3. **Monster gegen Monster** (S11): Der Crawler reagiert auf die Schritte des Clowns. Damit ist auch klar: Monster sind keine Verbündeten.
4. **Ein Monster blockiert den Fluchtweg** (S10): Der Riss liegt zwischen Held und Auto.

## 12. Kontinuitätsplan

**Technisch:** `videos/_serie/kammerwelt/`
- `world.py` baut den Zustand aus `episodes/m07_eNN.json` und prüft die Regeln R1–R6.
- `test_world.py` enthält 15 Tests.
- `map.py` erzeugt die Weltkarten.
- `WELTZUSTAND.md` wird erzeugt, nie von Hand geändert.
- Vor jeder neuen Folge:
  1. die Ziehung (`draw20.py`)
  2. `episodes/m07_eNN.json` als Plan anlegen
  3. `python3 world.py` und die Tests laufen lassen
  4. erst danach das Skript schreiben

**Stand nach Folge 3 (Kanon):**

| | |
|---|---|
| Frei (3) | WEEPING GIRL (Hütte/Straße, beruhigt, folgt ihm), CRAWLER (unter der Waldstraße), LAUGHING MAN (Autodach, trägt das Gesicht des Helden) |
| Held | am Dorfrand, barfuß, ein Schuh |
| Inventar | SEHERKUGEL **verbraucht** (seit Folge 2) · SCANNER (K-01 gescannt, unvollständig) · TASCHENLAMPE **verbraucht** (er trägt sie noch, sie ist leer) |
| Orte | Waldstraße **beschädigt**. Hütte intakt, aber nicht mehr sicher (Crawler). |
| Offene Fragen | Woher kennt er das Wiegenlied? Wer öffnet die Kammern um 03:17? Warum kennt er den Wachmann? Wem kann er trauen, wenn der Clown sein Gesicht trägt? |

**Feste Regeln für alle weiteren Folgen:**
- Jede neue Folge beginnt am Ort und im Zustand der letzten Kanon-Szene.
- Jedes freie Monster wird in jeder Folge mindestens **erwähnt oder als Spur** gezeigt. Mindestens eins handelt wirklich.
- Gegenstände kommen nur durch die Ziehung oder als Fund am Ort. Was verbraucht ist, bleibt leer.
- Die Ziehung der nächsten Monster bleibt echter Zufall. Ein Ort oder eine Handlung darf nicht von einem bestimmten künftigen Monster abhängen.

### Storybogen Folgen 1–8

| F | Titel | Ort (Karte) | Neues Monster | Bekannte Monster, Rolle | Kern | Vergangenheits-Hinweis |
|---|---|---|---|---|---|---|
| 1 ✔ | DREH DICH NICHT UM (The First Escape) | Labor → Wald | K-07 Weeping Girl | – | Erstes Monster, erste Regel | kennt das Wiegenlied |
| 2 ✔ | ER SPÜRT JEDEN SCHRITT (The Second Escape) | Lichtung → Hütte | K-08 Crawler | (Weeping Girl fehlt, Schwäche von F2) | Barfuß zur Hütte | – |
| 3 | DIE JAGD (The Hunt) | Hütte → Waldstraße → Dorfrand | K-01 Laughing Man (gezogen) | Crawler + Weeping Girl in der Hook, Crawler gegen Clown | Zwischen drei Gefahren, Monster gegen Monster | kennt den Wachmann |
| 4 | KEIN SICHERER ORT (No Safe Place) | Dorf → Rückblick Hütte | Ziehung | Der Clown mit **seinem** Gesicht ist schon im Dorf. Die Hütte, sein „sicherer Ort“, ist eingestürzt (Crawler). | Selbst sein eigenes Gesicht ist nicht mehr sicher. Das Dorf war evakuiert, warum um 03:17? | Vermisstenplakat: rote Jacke, kein Gesicht |
| 5 | DAS SIGNAL (The Signal) | Dorf → Tankstelle | Ziehung | Weeping Girl folgt ihm seit F3: Er muss summen, während er funkt. Der Crawler unterbricht die Kabel unter der Straße. | Funkspruch über die Werkstatt-Funkanlage (fester Ort, kein Inventar): „Hier Schule. Wir sind noch fünf. Kommt nicht nach 03:17.“ | Foto an der Kasse: ein Junge mit derselben Narbe |
| 6 | DIE FALSCHE TÜR (The Wrong Door) | Tankstelle → Dorf → Schule | Ziehung | In der Turnhalle sind **mehrere** bekannte Monster gleichzeitig. Ein „Überlebender“ an der Tür hat rote Schuhe. | Die falsche Tür führt mitten in sie hinein. Ohne Kugel gibt es keine Vorschau mehr: Der Scanner zeigt nur, welche Tür warm ist. | Bettenliste der Evakuierung: Bett 005 ist leer |
| 7 | DIE ÜBERLEBENDEN (The Survivors) | Schule → Tunnel | Ziehung | Die Überlebenden haben gelernt, mit den Monstern zu leben (Regeln an der Wand). Der Clown hat sich unter sie gemischt. | Er ist nicht allein. Eine Frau summt sein Wiegenlied. | „Daher die Narbe.“ (sie kennt ihn) |
| 8 | DIE WAHRHEIT (The Truth) | Tunnel → Forschungszentrum | Ziehung | Alle Freien treffen sich im Tunnel. Jedes reagiert auf seine Art (Licht aus, Schritte, Tränen, Gesichter). | Das System öffnet um 03:17 jede Nacht eine Kammer. Das Ziel ist **Subjekt 005**, ihn zurückzuholen. Er ist 005. | Die Narbe ist dort, wo ein Chip saß |

**Monster-Rollen in der Serie** (damit sie sich nicht wiederholen):

| Monster | Rolle |
|---|---|
| Weeping Girl | Die **Verfolgerin**, die nie ganz weg ist. Nicht aggressiv, aber das Umdrehen ist verboten. |
| Crawler | Der **Boden** selbst. Überall, wo Erde oder Asphalt ist. Die Welt verändert er sichtbar (Risse, Einstürze). |
| Laughing Man | Der **Verräter**. Er macht jedes Vertrauen zur Gefahr und trägt ab Folge 3 das Gesicht des Helden. |

Neu gezogene Monster bekommen beim Anlegen der Folge eine eigene Rolle, die sich von diesen drei unterscheidet: Beobachter, Fallensteller, Umwelt-Veränderer, Anführer (z. B. HORNED KING, falls gezogen).

## 13. Was für die Produktion noch fehlt

| Bedarf | Stand |
|---|---|
| Sprachaufnahme Viktor (1 Take) | fehlt, **kostet Credits** |
| Zweite Stimme Wachmann (1 Take, Stimme aus der Liste) | fehlt, **kostet Credits** |
| Set Hütte innen (Dielen, Dach mit Ritzen, Regal mit Laborlogo, Wanduhr) | **neu zu zeichnen** |
| Set Waldstraße (Asphalt mit Riss, Auto mit Tür, Warnschild) | **neu zu zeichnen** |
| Set Dorfrand (Ortsschild, dunkle Häuser) | **neu zu zeichnen** |
| Laughing Man als Wachmann (+ rote Schuhe, Clown-Schatten) | **neu zu zeichnen** (Grundfigur vorhanden in `beasts.py`) |
| Laughing Man als Held-Doppelgänger | aus dem Outcast-Rig + roten Schuhen ableiten |
| Crawler bricht aus dem Asphalt | aus vorhandenem Crawler ableiten |
| Weeping Girl als Spur (Tropfen, Haarstrang, Glimmen) | vorhanden (Folge 1) |
| Kammerwand mit zerbrochenen K-07/K-08 | vorhandenes `kammern.py`, nur Zustand setzen |
| Scanner | vorhanden (`relics.py`) |
| Inventar-Leiste, Ergebnis-Karte „NACHT 3“ | neu, klein |
| Sounds: Kichern rückwärts, Hupton, Gummisohle, Metall | aus vorhandenen SFX ableiten oder neu generieren (Credits) |

**Ehrlich:**
- Das ist ein Konzept. Animation, Stimme und Render für Folge 3 gibt es noch nicht.
- Die Zeiten im Skript sind gerechnet und werden nach der Aufnahme an den echten Pausen ausgerichtet.
- Folge 2 bleibt, wie sie ist. Dass das Weeping Girl dort fehlt, wird ab Folge 3 aufgefangen (sie ist ihm gefolgt). Folge 2 wird nicht nachträglich geändert.
