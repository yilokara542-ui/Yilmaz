# THE LAST NIGHT · 20 KAMMERN · Folge 1 „BLEIB NICHT STEHEN“ – Produktion

Auftrag: „ULTIMATE HORROR SURVIVAL DATABASE – 20 MONSTER UND 20 GEGENSTÄNDE“ (18.12.2026), Phasen 1–8.

## Phase 1–3: Datenbank

Alles liegt in `videos/_serie/db20/`, die Übersicht in `DATENBANK-20.md`.

- **20 Monster** in der vorgegebenen Reihenfolge K-01 bis K-20.
  - Jedes hat 12 Profilfelder: Aussehen, Größe, Palette, Merkmale, Bewegung, Persönlichkeit, Fähigkeit, Schwäche, Bedrohung, Sound, Animation und Kammer.
  - Dazu kommt das Feld `abgrenzung`: Inspiration ja, Kopie nein.
- **20 Gegenstände** mit je 8 Feldern sowie Grenzen und Ladungen.
- **83 Kombinationen** in `combos.json` (stark / teilweise / nutzlos).
- **Tests:** `test_db20.py` (7 Tests) und `db20.validate()`.
  - Prüft Vollständigkeit und Nummerierung.
  - Fähigkeiten, Schwächen und Funktionen sind jeweils eindeutig.
  - Jedes Monster hat mindestens einen starken Konter und mindestens ein nutzloses Item.
  - Jedes Item hilft gegen mindestens 2 Monster.

## Phase 4: Zeichnungen

- **Monster:** `_serie/beasts.py`, 20 SVG-Rigs mit Teilen für Kopf, Körper, Arme, Beine und Effekte, plus Drehpunkten.
- **Gegenstände:** `_serie/relics.py`, 20 Item-SVGs, jeweils mit eigener Effekt-Ebene.
- **Bewegungsstile:** `_serie/beast_motion.py`, 20 eigene Stile. Es gibt keine gemeinsame Laufanimation.
- **Designbögen:** `db20/DESIGNBOGEN-MONSTER.png` und `DESIGNBOGEN-ITEMS.png`.
- **Kammerwand:** `_serie/kammern.py`, 4×5 gleich gebaute Glaskammern, jede mit eigenem Licht und Sockel (K-Nummer, Name, LED), mit Marker und Suchscheinwerfer.

## Phase 5–6: Ziehung, Drehbuch, Ton

- **Ziehung:** `python3 draw20.py --episode 1` (secrets.SystemRandom) am 2026-12-18T09:58:18Z.
  - Ergebnis: **THE HOLLOW DEER (K-11) + FUNKGERÄT (ITEM 05)**, `reel_seed` 1524430712, gespeichert in `draws20.json`.
- **Kombination:** Für dieses Paar gibt es keinen Eintrag in `combos.json`. Das Funkgerät wirkt deshalb nur mit seiner Grundfunktion: Es empfängt Warnungen. Die Warnung liefert die Regel und die Schwäche vor der Entscheidung.
- **Drehbuch:** `DREHBUCH.md`.
- **Sprecher:** ElevenLabs eleven_v4, Stimme Viktor, **eine** Generierung (786 Credits).
  - Mit atempo 1.08 gestrafft: `vo_k01f.mp3`.
  - Wortzeiten per Transkription: `words_k01f.json`.
  - Die Funkstimme bekommt im Mix einen Bandpass (`mix.py`, Filter „radio“).

## Phase 7: Szenenablauf (Filmzeit, Ende A)

| Zeit | Szene | Inhalt |
|---|---|---|
| 0,0–5,2 | Hook | Drei extreme Nahaufnahmen hinter Glas (K-01 Clown, K-18 Grinner, K-13 Witwe), jede reagiert. HUD 03:16. |
| 5,2–14,85 | Labor | Totale der Kammerwand, Lichter klacken Reihe für Reihe an. Kamerafahrt in einer Schlangenlinie durch alle 10 Kammerpaare, jede Kreatur ganz sichtbar und in eigener Bewegung. Zurück auf die Totale: Die Porzellanpuppe hat sich bewegt („… wenn du nicht hinsiehst“). |
| 14,85–18,0 | System | Leitstand: 03:16:59 → 03:17:00, „ZUFALLSAUSWAHL · 20 SUBJEKTE“, „AUSWAHL LÄUFT · ERGEBNIS WIRD GESPEICHERT“. |
| 18,0–22,75 | Auswahl | Der Suchscheinwerfer springt 23-mal (`draw20.path`), wird langsamer, macht einen Fehlstopp auf K-16 und landet auf K-11. Jede beleuchtete Kreatur reagiert, die LEDs werden gelb, das Ergebnis rot. Danach fährt die Kamera in die Kammer. |
| 22,75–28,1 | Enthüllung | Große Kammer K-11: Name, Bedrohung ●●●○○, Zoom auf den Schädel, der Kopf dreht sich. Fähigkeit „KOMMT NÄHER, SOLANGE DU STILLSTEHST“, Schwäche ???. Ein gestelzter Schritt. |
| 28,1–29,7 | Ausbruch | Warnung „EINDÄMMUNG VERLETZT“, Rotlicht, Risse, das Glas zerspringt, der Hirsch steigt Bein für Bein heraus. |
| 29,7–34,9 | Gegenstand | Notfallschrank klappt auf. Karte „ITEM 05 · INFO · FUNKGERÄT“ mit Fähigkeit und Grenze, Display und Funkwellen laufen. |
| 34,9–41,5 | Flucht | Der Held rennt durch den Notausgang in den Wald und bleibt erschöpft stehen. Ab hier hält er das Funkgerät (HUD: Ausdauer sinkt). |
| 41,5–45,6 | Erste Begegnung | Über die Schulter: der Hirsch klein zwischen den Bäumen. Lidschlag (Schwarz), dann steht er deutlich näher. Er bewegt sich nur zwischen den Bildern. |
| 45,6–52,6 | Einsatz Gegenstand | Funkgerät nah, das Display schreibt mit: „LEITSTELLE AN ALLE / KAMMER 11 IST OFFEN / NICHT STEHEN BLEIBEN / ÜBER FLIESSENDES WASSER KOMMT ES NICHT“. Bei jedem Knacken steht der Hirsch hinten näher. |
| 52,6–62,9 | Entscheidung | Ausdauer leer (rot blinkend). Schwenk nach links zur Hütte mit Riegel (warmes Licht), nach rechts zum Bach im Dunkeln. Hinten taucht der Hirsch auf. Karten A/B, Countdown 3-2-1. |
| A 62,9–76,95 | Weiterlaufen | Lauf mit Parallaxe. Wenn er langsamer wird, knacken Äste und der Hirsch blitzt hinter ihm auf. Im eiskalten Bach (Wasser bis zu den Knien) dreht er sich um. Am Ufer setzt der Hirsch einen Fuß an und zieht ihn zurück. Das Funkgerät meldet „KAMMER 12 IST OFFEN“, im Wasser hinter ihm leuchtet ein Taucherhelm-Licht (THE DROWNED). |
| B 62,9–71,6 | Verstecken | Riegel vor, er kauert still. Das Funkgerät flüstert „Nicht stehen bleiben.“ Grünes Licht zwischen den Brettern, ein Auge im Spalt. Danach Schwarz, kein Gore. |
| Ende | Endkarte | SUCCESS: „ÜBER FLIESSENDES WASSER KOMMT ES NICHT“ + Akte K-11 (Schwäche ✔) + „KAMMER 12 IST OFFEN“. FAILED: „WARUM? DU BIST STEHEN GEBLIEBEN.“ + Akte (Schwäche gehört, nicht genutzt ✖). |
| Schluss | Kommentar | „HÄTTEST DU DICH VERSTECKT?“ A/B, „SCHREIB A ODER B IN DIE KOMMENTARE“, „19 KAMMERN SIND NOCH ZU“. |

Länge: Ende A (SUCCESS) 86,1 s, Ende B (FAILED) 80,7 s.

## Phase 8: Prüfung (vor dem Render)

- `npx hyperframes@0.10.46 check` meldet für beide Enden **Check passed**.
  - Übrig bleiben Warnungen „line_unread“ bei schnellen Untertiteln (Genre-Tempo) und überlappende Kopf-Tweens bei den Lichtreaktionen.
- Probebilder angesehen; gefunden und behoben:
  1. **Kammerwand ab 5,2 s unsichtbar.** GSAP hat bei jedem erneuten `svgOrigin` die Weltgruppe verschoben (y ≈ +4000). Jetzt wird `svgOrigin` einmal gesetzt (`smoothOrigin:false`).
  2. **Ergebnis-Marker an K-11 leuchtete schon vor der Auswahl.** Die Blink-Schleife wurde sofort gerendert und hätte das Ergebnis vorweggenommen. Jetzt `loop(..., late=True)`; `kit.loop` hat dafür den Parameter `late` bekommen.
  3. **Item-Infobox lag unter den Untertiteln.** Sie wurde nach oben versetzt.
  4. **Funk-Display überdeckte das HUD.** Es wurde nach unten versetzt.
  5. **Infobox überdeckte das Kammerschild K-11.** Die Kammer wurde verkleinert.
  6. **Schwenk in der Entscheidung sprang nicht nach rechts zum Bach.** Er läuft jetzt über eine x-Verschiebung; der Bach ist deutlicher zu sehen.
  7. **Im Bach war der Held nicht knietief im Wasser.** Die vordere Wasserkante wurde angehoben.
  8. **Maschine und Witwe am Kammerrand angeschnitten.** SIZE/CX wurden angepasst.

## Ehrliche Abweichungen

- **Länge:** 80–86 s statt der Regel 55–70 s. Die Sprachaufnahme allein dauert 85,7 s (gestrafft). Die 20 Kammern brauchen Bildschirmzeit (Auftrag Punkt 5). Kürzen ginge nur mit einer neuen Sprachaufnahme.
- **2D statt 3D:** Die Kreaturen und das Labor sind 2D-Vektorzeichnungen im Serienstil, keine 3D-Modelle. Die „Kamerafahrt“ ist ein 2D-Kameraschwenk über die Wand.
- **THE HORNED KING:** Der Name wird auch für eine Disney-Figur verwendet. Das Design ist eigenständig (siehe `abgrenzung` in `monsters.json`). Wenn das Video monetarisiert wird, wäre eine Umbenennung sicherer.
- **Funkgerät + Hirsch:** keine Sonder-Kombination, nur die Grundfunktion (Warnung). Die Lösung kommt aus der Umgebung (Bach).
- Die Funkstimme ist dieselbe Sprecherstimme mit Funkfilter, keine zweite Stimme.

## QA der fertigen MP4s

| Datei | Länge | Bild | Ton | Lautheit (mittel / Spitze) | Stille > 0,8 s (−50 dB) |
|---|---|---|---|---|---|
| `renders/kammern_e01_SUCCESS_DE.mp4` | 86,1 s | 1080×1920, 30 fps, H.264 | AAC | −16,0 dB / −1,3 dB | 0 |
| `renders/kammern_e01_FAILED_DE.mp4` | 80,7 s | 1080×1920, 30 fps, H.264 | AAC | −16,1 dB / −1,3 dB | 0 |

Bilder aus den fertigen MP4s geprüft (SUCCESS bei 3, 10, 20, 25, 29, 33, 43, 50, 58, 66, 72, 75, 80 s; FAILED bei 64, 68, 70,5, 73, 78 s): Kammerwand, Auswahl, Enthüllung, Ausbruch, Item, Wald, Funk, Entscheidung, beide Enden und Abstimmung sind wie geplant zu sehen.

Panne beim Rendern: Während Ende B lief, wurde index.html für Ende A neu erzeugt. Der Render wurde abgebrochen und vollständig neu gestartet. Die gelieferten Dateien stammen aus dem sauberen zweiten Lauf.

---

## v2 (18.12.2026): Kammergang – jede Kreatur einzeln und groß

Feedback: Der Nutzer hat den kompletten Auftrag noch einmal eingefügt. Auf Rückfrage hat er „Labor + Bildschirmzeit“ gewählt: Kamerafahrt durch das Labor, jede Kreatur einzeln groß, ca. 1,5 s pro Monster.

**Vorher:** Fahrt über die 4×5-Wand, zwei Kammern pro Halt, ca. 0,4 s pro Kreatur, Kammern ca. 510 px breit.

**Jetzt (Filmzeit 6,95–36,74 s):**
- Neue Szene **Kammergang**:
  - Ein Schild „SEKTOR K · KAMMERGANG“, dann 20 große Kuppeln in einer Reihe, je 820 × 1043 px, eine pro Bild. Es ist dieselbe Kammer-Zeichnung wie an der Wand (`kammern.chamber`).
  - Hintergrund mit Parallax (Stützen, Warnleuchten).
- **Tempo:** 1,25 s pro Kreatur (0,35 s Fahrt, dann Halt mit langsamem Gleiten). Das Licht geht bei der Ankunft an, jede Kreatur reagiert und bewegt sich in ihrem eigenen Stil (`beast_motion`).
- **Kopfleiste:** „KAMMER n / 20 · GEFAHR ■■■■□“ (Bedrohung aus der Datenbank).
- **Stimme:**
  - Die Erzählzeilen sitzen an passenden Kuppeln: „Manche lachen.“ bei K-01 Laughing Man, „Manche warten.“ bei K-02 Tall One.
  - „Manche bewegen sich nur, wenn du nicht hinsiehst.“ läuft bei K-09. Die Kamera schwenkt kurz zu K-10 und zurück; die Puppe hat Kopf und Position geändert.
  - Die übrigen 17 Namen spricht derselbe Sprecher (`assets/vo_namesf.mp3`, 1 Generierung, eleven_v4, Viktor, atempo 1,08), mit Untertiteln.
- Danach wie bisher: Leitstand 03:17, dann die Zufallsauswahl auf der Wand (unverändert echt, `draw20.path`).
- **Technik:**
  - Die Zeitachse wird verschoben: `TM()` bildet die alte Zeit (Sprachaufnahme) auf die Filmzeit ab, gesprochene Stücke immer mit Steigung 1.
  - Die Galerie baut in Filmzeit (`with raw()`).
  - Gefundener Fehler: Der Schalter hieß zuerst `RAW` wie die Wortliste, deshalb wurde nichts verschoben und die Wand war bei der Auswahl schwarz. Er heißt jetzt `RAWF`.
- **Kontrast:** Die Wandbeschriftung „KAMMERWAND · 20 SUBJEKTE“ ist heller (Check-Fehler 1,8:1 behoben).

**Ehrlich:**
- 1,25 s statt 1,5 s pro Kreatur, sonst wäre das Video über 113 s lang.
- Länge jetzt SUCCESS 107,9 s und FAILED 102,6 s, also deutlich über der Regel 55–70 s. Der Grund ist die gewünschte Bildschirmzeit (20 × 1,25 s).

| Datei | Länge | Bild | Lautheit (mittel / Spitze) | Stille > 0,8 s |
|---|---|---|---|---|
| kammern_e01_SUCCESS_DE.mp4 | 107,93 s | 1080×1920, 30 fps, H.264 + AAC | −15,3 / −1,1 dB | 0 |
| kammern_e01_FAILED_DE.mp4 | 102,57 s | 1080×1920, 30 fps, H.264 + AAC | −15,5 / −1,1 dB | 0 |

`hyperframes check`: bestanden. Geprüfte Bilder: Gang-Einfahrt, K-01, K-04, K-09 (Puppen-Gag), K-15, K-20, Leitstand, Auswahl auf der Wand, K-11-Enthüllung, Wald, Funk, Enden.

## v3 (18.12.2026): Schnelle Monsterauswahl

Feedback: „WICHTIGE ÄNDERUNG – SCHNELLE MONSTERAUSWAHL“. Die Kreaturen sollen nicht mehr einzeln vorgestellt und gezählt werden. Gewünscht ist eine schnelle Kamerafahrt über alle 20 Kammern, ein plötzlicher Stopp auf einer zufälligen Kammer, Alarm, Ausbruch und Nahaufnahme.

**Der Kammergang aus v2 ist entfernt**, ebenso die 17 gesprochenen Namen und die Dateien `vo_names*.mp3` und `names_f.json`.

**Ablauf jetzt (Filmzeit):**
- **0–4,5 s:** Die ganze Wand mit 20 Kammern ist ab dem ersten Bild zu sehen. Die Lichter gehen Reihe für Reihe an, der Hook wird gesprochen. Die Uhr springt bei „Zufällig“ von 03:16 auf 03:17 (rot).
- **4,5–9,6 s:** Der gelbe Rahmen fährt die ganze Wand ab. Er springt alle 0,15 s eine Kammer weiter, mit einem Tick bei jedem Sprung. Die Kamera folgt, die übrigen Kammern sind abgedunkelt. Danach kommt ein zweiter Lauf, der immer langsamer wird (Faktor 1,16 pro Schritt). Er zögert kurz auf der Kammer davor und springt dann plötzlich auf K-11.
- **9,6–10,2 s:** Der Rahmen wird rot, ein Spot geht an und alle anderen Kammern werden fast schwarz. Dazu kommen Blitz, Wackeln und Sting.
- **10,2–12,7 s:**
  - Die Kamera fährt in K-11, der Hirsch dreht den Kopf.
  - Es erscheint „WARNUNG · KAMMER K-11 · EINDÄMMUNG VERLETZT“, mit Rotlicht, Rundumleuchten und Alarm.
  - Der Hirsch stößt dreimal gegen das Glas, die Risse werden größer.
- **12,7 s:** Das Glas springt (Splitter, Blitz).
- **12,7–18,9 s:**
  - Der Hirsch tritt in vier Schritten heraus, größer (Skalierung 1,3).
  - Der Name „THE HOLLOW DEER“ erscheint.
  - Bei „Schädel“ folgt die Nahaufnahme des Kopfes (Kamera 1,8×).
  - Danach erscheinen Fähigkeit und Schwäche, und er macht noch einen Schritt näher.
- Ab 18,9 s geht die Folge unverändert weiter (Funkgerät, Wald, Entscheidung, beide Enden).

**Technik:**
- Die Opening-Szenen sind in Filmzeit gebaut (`with raw()`). Der Rest wird über `TM()` mit ANCH `(29,70 → 18,90)` um −10,8 s verschoben.
- Die Sprechstücke kommen aus dem vorhandenen Take und werden neu angeordnet (`VO_R`). Es gab keine neue Generierung.
- Der Weg des Rahmens ist eine Schlangenlinie über alle 20 Zellen. Er endet immer auf der gespeicherten Ziehung (`draw20`, K-11). So wirkt die Auswahl zufällig, und das Ergebnis passt zur erzählten Geschichte.
- **Gefundene Fehler:**
  - Die Wandbeschriftung überlappte die HUD-Uhr. Sie ist jetzt rechtsbündig.
  - Der Kopf des Hirsches wurde beim Heraustreten von der Glasform abgeschnitten. Jetzt übernimmt eine Kopie außerhalb des Beschnitts.
  - Die Vergrößerung lag zuerst auf der inneren Gruppe in Zeichnungs-Koordinaten und wirkte deshalb nicht. Sie liegt jetzt auf der Hülle `RV3ox` in Bildkoordinaten.

**Ehrlich:**
- Die Sprechertexte sind dieselbe Aufnahme in neuer Reihenfolge. Die Zeile „Zwanzig Kammern“ steht deshalb im Hook.
- Die Länge ist 75,3 s (SUCCESS) und 69,9 s (FAILED). Damit liegt SUCCESS 5 s über der Regel von 55–70 s, weil Geschichte und Ende unverändert bleiben sollten.
- Nach dem Heraustreten verdecken die Beine des Hirsches teilweise das Kammerschild.

| Datei | Länge | Bild | Lautheit (mittel / Spitze) | Stille > 0,8 s |
|---|---|---|---|---|
| kammern_e01_SUCCESS_DE.mp4 | 75,30 s | 1080×1920, 30 fps, H.264 + AAC | −17,0 / −2,1 dB | 0 |
| kammern_e01_FAILED_DE.mp4 | 69,93 s | 1080×1920, 30 fps, H.264 + AAC | −17,2 / −2,1 dB | 0 |

`hyperframes check`: bestanden (0 Fehler, 0 Warnungen). Aus dem fertigen MP4 geprüfte Bilder:
- 0,5 s Wand
- 6 s Scroll
- 9,8 s Stopp auf K-11
- 12 s Alarm mit Rissen
- 13,6 s Heraustreten
- 15,5 s Nahaufnahme
- 30 s Wald
- 74 s Ende
- FAILED bei 68 s
