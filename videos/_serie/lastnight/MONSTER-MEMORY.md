# THE LAST NIGHT – MONSTER MEMORY

> **JEDES MONSTER HAT EIN GEHEIMNIS. ABER NICHT JEDER ÜBERLEBT, UM ES ZU ENTDECKEN.**

Erzeugt von `mem_doc.py`. Daten: `db/memory.json` (Besonderheit, Spuren, Geheimnis, Überlebensstrategie, Enthüllungen der Gegenstände), Kanon/Datenbank (Fähigkeit, Schwäche, Aussehen), Serien-Speicher `save/memory.json` (was der Zuschauer schon weiß).

## 1. So funktioniert es

- **Keine zusätzliche Auswahl.** Pro Folge bleibt es bei genau einer Monster- und einer Gegenstandswahl (`story.EpisodeState`). Memory liest nur den Verlauf.
- **Akte nach der Wahl:** Direkt nach „GEWÄHLT“ erscheint kurz die Forschungsakte (Stand VOR der Folge): beim ersten Mal sind BESONDERHEIT `???`, SCHWÄCHE und THREAT LEVEL `UNKNOWN`. Kehrt ein Monster zurück, steht dort `RETURNED`, und alles bereits Bekannte ist ausgefüllt.
- **Besonderheit wird gezeigt, nicht erzählt:** Jedes Monster hat eine `trait_show`-Umsetzung (Animation, Ton oder Überraschungsszene).
- **Endkarte „MONSTER MEMORY UPDATED“:** zeigt, was die Folge freigeschaltet hat. Bei FAILED steht dort: ÜBERLEBENSSTRATEGIE = NICHT GEBORGEN.
- **Nie vergessen:** Der Speicher wird nur ergänzt. Die früheste Folge zählt. Wird eine gespeicherte Folge mit einer anderen Wahl erneut eingetragen, gibt es einen Fehler (`EpisodeConflict`).

### Freischalt-Regeln

| Auslöser | Feld(er) |
|---|---|
| Monster stand im Menü | NAME, KLASSIFIZIERUNG, ERSCHEINUNG |
| Beat `subject_selected` (gewähltes Monster) | ERSCHEINUNG, FÄHIGKEITEN, BESONDERHEIT |
| Beat `breakout` (gewähltes Monster) | ERSTE SICHTUNG |
| Beat `lure` (gewähltes Monster) | BESONDERHEIT, VERHALTEN |
| Beat `caught` (gewähltes Monster) | BESONDERHEIT, VERHALTEN |
| Beat `at_the_door` (gewähltes Monster) | BESONDERHEIT, VERHALTEN |
| Beat `logbook` (gewähltes Monster) | SCHWÄCHE |
| Beat `map_zone` (gewähltes Monster) | 03:17-AM-VERBINDUNG |
| Beat `weakness_clue` (gewähltes Monster) | SCHWÄCHE |
| Beat `see_through_lure` (gewähltes Monster) | BESONDERHEIT |
| Beat `secret_0317` (gewähltes Monster) | 03:17-AM-VERBINDUNG |
| Gegenstand im Einsatz + passende Enthüllung | Feld laut `item_reveals` (Text als Beobachtung gespeichert) |
| versteckter Hinweis (stories.json) in dieser Folge, am besuchten Ort | SPUREN |
| Ende SUCCESS | ÜBERLEBENSSTRATEGIE |
| Ende FAILED | ÜBERLEBENSSTRATEGIE bleibt **NICHT GEBORGEN** |
| GEHEIMNIS | nur über Gegenstände oder spätere Folgen, nie im ersten Kontakt |

Hintergrund-Felder mit Folgenangabe in `stories.json` (z. B. 03:17-Verbindung) werden erst ab dieser Folge per Beat freigeschaltet.

## 2. Besonderheiten (alle einzigartig)

| ID | Monster | Besonderheit | Karten-Tag | Zeigen als | Umsetzung im Video |
|---|---|---|---|---|---|
| 001 | THE SMILER | Auf jeder neuen Aufnahme hat sein Grinsen einen Zahn mehr – zähl sie, und du weißt, wie oft er dich schon gesehen hat. | ONE MORE TOOTH | anim | Standbild-Vergleich: zwei Kamera-Frames nebeneinander, im zweiten blitzt ein zusätzlicher Zahn auf; Zahl-Overlay zählt hoch. |
| 002 | THE ANTLER | In seinem Geweih hängen verlorene Dinge von Menschen – bei jeder Begegnung ein neues. | LOST THINGS IN ITS ANTLERS | scene | Ein Ast schwingt ins Licht: im Geweih baumelt ein Schlüsselbund, beim nächsten Auftritt zusätzlich ein Kinderschuh. |
| 003 | THE FACELESS | Wenn er mit einer geliehenen Stimme spricht, drückt sich das Gesicht dieser Person für eine Sekunde von innen gegen seinen leeren Kopf. | BORROWED FACE | anim | Während die Mutter-Stimme ruft, wölben sich Augenbögen, Nase und Mund aus dem glatten weißen Kopf – dann wird er wieder glatt. |
| 004 | THE CRAWLER | Sein Kopf bleibt immer aufrecht – selbst wenn er kopfüber an der Decke hängt. | UPRIGHT HEAD | anim | Er kriecht an der Decke, der Körper dreht sich 180°, der Kopf dreht sich mit einem Knacken zurück und bleibt waagerecht. |
| 006 | THE STRAWMAN | Aus seinem Stroh fallen Zettel mit den Namen von Vermissten. | NAMES IN THE STRAW | scene | Ein Windstoß – Halme fallen, dazwischen ein gefalteter Zettel, der sich im Licht öffnet: ein Name, ein Datum. |
| 007 | THE ELDER | Die Zeichen in seiner Rinde erscheinen kurz darauf an Bäumen in deiner Nähe – auch das Labor-Logo. | CARVED SIGNS | anim | Ein Baum neben dir: Rinde reißt von selbst auf, ein Zeichen brennt sich ein – derselbe Kreis wie auf der Labortür. |
| 008 | THE BRANCH HOUNDS | Ihre Pfotenabdrücke erscheinen VOR ihnen – dort, wo sie gleich sein werden. | PAWPRINTS AHEAD | anim | Im Schlamm drücken sich Abdrücke ein, ganz ohne Tier – Sekunden später rennt das Rudel genau darüber. |
| 009 | THE SHADOW | Er hat keinen Körper – aber ein Spiegelbild: in Fenstern steht der Nachtwächter von damals. | REFLECTION WITHOUT BODY | scene | Ein Fenster spiegelt die Hütte: im Glas steht ein Mann mit Mütze und Taschenlampe, im Raum ist nur ein Schatten. |
| 010 | THE WICK | Der Rauch jedes gelöschten Lichts schreibt ein Wort – oft '317'. | SMOKE WORDS | anim | Eine Kerze erlischt, der Rauchfaden krümmt sich zu den Ziffern 3-1-7 und verweht. |
| 011 | THE UNDERNEATH | Vor jedem Spalt, unter dem er wartet, steht ein einzelner Hausschuh. | ONE SLIPPER | scene | Ein Steg, Kamera kippt nach unten: vor der Lücke zwischen den Brettern steht ein nasser Kinderhausschuh. |
| 012 | THE STATIC | Alle Bildschirme in seiner Nähe zeigen dasselbe Standbild eines Kinderzimmers von 1987. | 1987 BEDROOM | anim | Funkgerät-Display, Kamera, Ortungsgerät flackern – überall dasselbe Zimmer: Bett, Teddy, Kalender 'OKT 1987'. |
| 013 | THE SWARM | Die Motten fliegen in Buchstabenform und schreiben Wörter in die Luft. | MOTH LETTERS | anim | Der Schwarm zieht über den Himmel und bildet für zwei Sekunden das Wort 'LAUF'. |
| 014 | THE TWINS | Das Kabel zwischen ihnen pulsiert in DEINEM Herzschlag. | YOUR HEARTBEAT | sound | Das Kabel leuchtet in Stößen; der Ton des Herzschlags im Mix synchron mit dem Pulsieren – schneller, je näher sie kommen. |
| 015 | THE DEER | An seinem Hals hängt eine Glocke, die nie klingelt – außer wenn du stehen bleibst. | SILENT BELL | sound | Stille, der Held hält an: ein einzelnes helles Glöckchen. Er läuft weiter: Stille. |
| 016 | THE GUEST | Er bringt immer ein Geschenk mit – etwas, das du einmal verloren hast. | GIFT FROM YOUR PAST | scene | Vor der Tür liegt ein eingewickeltes Päckchen; darin der Kinderschlüsselanhänger des Helden. |
| 017 | THE ECHO | Er wiederholt jedes Geräusch – nur das Wort 'Hilfe' nie. | NEVER SAYS HELP | sound | Du rufst 'Hallo' – Echo antwortet 'Hallo'. Du rufst 'Hilfe' – absolute Stille. |
| 018 | THE BURROW | Entlang seines Weges wächst eine Linie weißer Pilze – in Minuten. | WHITE MUSHROOM LINE | anim | Zeitraffer am Boden: eine Kette weißer Pilze sprießt in einer Linie auf den Helden zu. |
| 019 | THE MINER | Er singt ein Bergmannslied; jede Strophe nennt einen Namen – die letzte deinen. | NAMES IN THE SONG | sound | Gesang aus dem Schacht, Strophen mit Namen; als Untertitel erscheint am Ende der Name 'DU'. |
| 020 | THE DROWNED | Ihr Spiegelbild im Wasser ist trocken – ein lebendes Mädchen von 1987. | DRY REFLECTION | anim | Sie beugt sich übers Wasser: oben nasses Haar, unten im Spiegel ein lächelndes Mädchen mit Haarspange. |
| 021 | THE FERRYMAN | Seine Laterne wirft die Silhouetten aller früheren Passagiere an die Bootswand. | PASSENGER SILHOUETTES | anim | Laternenlicht auf dem Boot: dutzende Schatten sitzen dicht an dicht – das Boot ist leer. |
| 022 | THE WISP | Jedes seiner Lichter ist eine echte verlorene Taschenlampe – mit einem Namen darauf. | NAMED FLASHLIGHTS | scene | Ein Licht kommt nah: es ist eine alte Taschenlampe, auf dem Gehäuse eingeritzt 'TOM'. |
| 023 | THE WHISPER | Sein Haar wird jedes Mal länger, wenn sich jemand umdreht. | HAIR GROWS | anim | Am Rand des Bildes schiebt sich eine Strähne nach vorn – jedes Mal, wenn der Held den Kopf dreht, wächst sie sichtbar. |
| 024 | THE BELLMAN | Zwischen seinen Glockenschlägen herrscht totale Stille – kein Wind, keine Grillen. | DEAD SILENCE | sound | Nach jedem Schlag wird der Mix komplett stumm, auch die Atmo; Blätter frieren im Bild ein. |
| 025 | THE PALE GIRL | Wenn sie zählt, zählt eine erwachsene Frauenstimme mit – ihre Mutter. | MOTHER COUNTS ALONG | sound | Kinderstimme 'eins, zwei…' und leicht versetzt dazu eine Frauenstimme; nur sie bricht bei 'sieben' ab. |
| 026 | THE MINUTE | Mit jeder Schleife fehlt ein kleines Detail der Welt. | MISSING DETAIL | scene | Gleiche Einstellung zweimal: beim zweiten Mal fehlt der Mond, beim dritten das Schild. |
| 027 | THE OTHER | Er trägt eine Schramme an der Wange, die du erst in der nächsten Folge bekommen wirst. | SCAR FROM TOMORROW | scene | Großaufnahme: der Andere dreht sich, frische Schramme auf der Wange; Folgen später bekommt der Held genau diese. |

## 3. Gegenstände enthüllen

| Gegenstand | Monster | Feld | Was du siehst/hörst |
|---|---|---|---|
| TASCHENLAMPE | THE SHADOW | SPUREN | Im Lichtkegel fällt dein eigener Schatten zweimal – einer bewegt sich nicht mit. |
| TASCHENLAMPE | THE WICK | BESONDERHEIT | Die Lampe erlischt – und ihr Rauch schreibt '317'. |
| DEFEKTER SPIEGEL | THE FACELESS | GEHEIMNIS | Im Spiegel hat er ein Gesicht: deins. |
| DEFEKTER SPIEGEL | THE WHISPER | BESONDERHEIT | Im Spiegel siehst du hinter dir sein Haar – es wächst, während du hinsiehst. |
| SCHLÜSSELMODUL | THE STATIC | 03:17-AM-VERBINDUNG | Jeder Leser, den das Modul öffnet, zeigt kurz: 03:17 – ZIMMER 1987. |
| ORTUNGSGERÄT | THE FACELESS | SPUREN | Der Punkt steht dort, wo die Stimme war – nie da, wo er spricht. |
| ORTUNGSGERÄT | THE OTHER | 03:17-AM-VERBINDUNG | Sein Signal kommt immer 17 Sekunden zu früh. |
| NACHTSICHTKAMERA | THE SMILER | BESONDERHEIT | Auf der grünen Aufnahme zählst du die Zähne: einer mehr als vorhin. |
| NACHTSICHTKAMERA | THE CRAWLER | BESONDERHEIT | Im Nachtbild: Der Körper hängt an der Decke, der Kopf bleibt aufrecht. |
| WÄRMESCANNER | THE FACELESS | SPUREN | Er hat keine Wärme – nur dort, wo das Gesicht durchdrückt, leuchtet es kurz rot. |
| WÄRMESCANNER | THE DROWNED | GEHEIMNIS | Ihr Spiegelbild im Wasser ist warm. Sie selbst nicht. |
| SOFORTBILDKAMERA | THE GUEST | GEHEIMNIS | Auf dem Foto hält er dein verlorenes Geschenk – und hinter ihm steht ein zweiter. |
| SOFORTBILDKAMERA | THE DEER | ERSCHEINUNG | Das Foto zeigt einen Menschen auf allen vieren mit einer Glocke um den Hals. |
| FERNGLAS | THE BRANCH HOUNDS | BESONDERHEIT | Durchs Fernglas siehst du ihre Spuren entstehen – bevor sie da sind. |
| FERNGLAS | THE ANTLER | BESONDERHEIT | Im Geweih hängt etwas Neues: ein Schlüsselbund mit deinem Anhänger. |
| KAPUTTER KOMPASS | THE WISP | SPUREN | Die Nadel zeigt auf eine Lampe mit Namen – nicht nach Norden. |
| KREIDE | THE MINUTE | BESONDERHEIT | Deine Kreidepfeile verschwinden mit jeder Schleife – einer nach dem anderen. |
| KLETTERSEIL MIT HAKEN | THE UNDERNEATH | SPUREN | Das Seil kommt nass zurück – mit einem Hausschuh am Haken. |
| FUNKGERÄT | THE STATIC | BESONDERHEIT | Auf dem Display: ein Kinderzimmer, Kalender OKT 1987. |
| FUNKGERÄT | THE MINER | GEHEIMNIS | Auf Kanal 3 singen Bergleute – 1952 verschüttet. |
| DIKTIERGERÄT | THE FACELESS | BESONDERHEIT | Langsam abgespielt: unter der Mutter-Stimme eine zweite, fremde Stimme. |
| DIKTIERGERÄT | THE ECHO | BESONDERHEIT | Auf dem Band fehlt jedes 'Hilfe' – nur Rauschen an dieser Stelle. |
| TRILLERPFEIFE | THE BELLMAN | BESONDERHEIT | Nach deinem Pfiff: kein Echo, kein Wind – totale Stille. |
| VERBANDSKASTEN | THE OTHER | GEHEIMNIS | Im Kasten fehlt genau ein Pflaster – er hat es schon benutzt. |
| RIECHSALZ | THE PALE GIRL | BESONDERHEIT | Wach geworden hörst du eine zweite, erwachsene Stimme mitzählen. |
| WACHMACHER-TABLETTEN | THE DEER | BESONDERHEIT | Wach genug, um es zu hören: die Glocke klingt nur, wenn du stehst. |
| UV-LAMPE | THE SWARM | BESONDERHEIT | Unter UV leuchten Mottenbuchstaben am Fenster: L-A-U-F. |
| UV-LAMPE | THE ELDER | 03:17-AM-VERBINDUNG | Unter UV: das Labor-Logo in seiner Rinde – mit '0317' darunter. |
| STOPPUHR DER ZONE | THE FACELESS | 03:17-AM-VERBINDUNG | Jedes Mal, wenn er eine Stimme stiehlt, springt der Zeiger auf 03:17. |
| STOPPUHR DER ZONE | THE MINUTE | GEHEIMNIS | Die Uhr zählt, was fehlt: 17 Dinge bis jetzt. |
| KANARIENVOGEL IM KÄFIG | THE BURROW | SPUREN | Der Vogel verstummt über einer Linie weißer Pilze. |
| ALTE MÜNZE | THE FERRYMAN | BESONDERHEIT | Bezahlt: Im Laternenlicht siehst du alle Passagiere vor dir. |
| BLUTLATERNE | THE WICK | GEHEIMNIS | Rotes Licht kann er nicht löschen – der Rauch schreibt einen Namen. |
| SANDUHR | THE MINUTE | 03:17-AM-VERBINDUNG | Im stehenden Sand: die Minute beginnt immer bei 03:16:59. |
| VERGESSENE MASKE | THE GUEST | BESONDERHEIT | Mit der Maske bringt er dir kein Geschenk – er erkennt dich nicht. |
| STIMMGABEL 0317 | THE TWINS | BESONDERHEIT | Die Stimmgabel bringt das Kabel aus dem Takt – dein Herzschlag stolpert mit. |
| LEUCHTSTÄBE | THE WICK | SCHWÄCHE | Kaltes Licht bleibt – und er weicht zurück. |
| SIGNALFACKEL | THE STRAWMAN | BESONDERHEIT | Im roten Rauch fallen Zettel aus ihm – Namen von Vermissten. |
| KAMPFERÖL | THE BRANCH HOUNDS | SCHWÄCHE | Der Geruch – die Spuren vor ihnen verschwinden. |

## 4. Zuschauer-Stand (Serien-Speicher)

- **Folge 1:** THE FACELESS + ORTUNGSGERÄT, Entscheidungen {'e1_lure': 'B'}, Ende **SUCCESS** (kanonischer Weg)
- **Folge 2:** THE UNDERNEATH + SANDUHR, Entscheidungen {'e2_lure': 'B'}, Ende **SUCCESS** (kanonischer Weg)
- **Folge 3:** THE BRANCH HOUNDS + UV-LAMPE, Entscheidungen {'e3_lure': 'B'}, Ende **SUCCESS** (kanonischer Weg)
- **Folge 4:** THE STATIC + TASCHENLAMPE, Entscheidungen {'e4_lure': 'B'}, Ende **SUCCESS** (kanonischer Weg)

### THE SMILER · 001 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE SMILER · ID 001 | 1 |
| KLASSIFIZIERUNG | Schattenwesen · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE ANTLER · 002 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE ANTLER · ID 002 | 1 |
| KLASSIFIZIERUNG | Waldwesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE FACELESS · 003 — Status: ESCAPED

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE FACELESS · ID 003 | 1 |
| KLASSIFIZIERUNG | Nachahmer · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | sehr großer, dünner Humanoid, glatter weißer Eikopf ohne Gesicht, schwarzer Anzug, weißes Hemd, schwarze Krawatte, überlange schwarze Finger | 1 |
| BESONDERHEIT | Wenn er mit einer geliehenen Stimme spricht, drückt sich das Gesicht dieser Person für eine Sekunde von innen gegen seinen leeren Kopf. | 1 |
| VERHALTEN | Ruft mit Stimmen, die du liebst, und wartet dort, wohin die Stimme dich führt. Läuft nie, erscheint lautlos. | 1 |
| FÄHIGKEITEN | AHMT VERTRAUTE STIMMEN NACH | 1 |
| SCHWÄCHE | Er muss jeder Stimme folgen, die er hört – auch einer Aufnahme. | 1 |
| SPUREN | Der Punkt steht dort, wo die Stimme war – nie da, wo er spricht. | 1 |
| ERSTE SICHTUNG | Ausbruch aus Kuppel 003 um 03:17 AM · Revier: Nebelwald zwischen Bunker und Rangerhaus | 1 |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | Logbuch des Rangers: letzter Eintrag 03:17. Die Kuppel wurde um 03:17 auf Befehl geöffnet. | 1 |
| ÜBERLEBENSSTRATEGIE | Spiel ihm eine Aufnahme vor und geh in die Gegenrichtung. | 1 |

### THE CRAWLER · 004 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE CRAWLER · ID 004 | 1 |
| KLASSIFIZIERUNG | Untergrundwesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE STRAWMAN · 006 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE STRAWMAN · ID 006 | 1 |
| KLASSIFIZIERUNG | Waldwesen · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE ELDER · 007 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE ELDER · ID 007 | 1 |
| KLASSIFIZIERUNG | Waldwesen · GEFAHR 5/5 (TÖDLICH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE BRANCH HOUNDS · 008 — Status: ESCAPED

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE BRANCH HOUNDS · ID 008 | 1 |
| KLASSIFIZIERUNG | Waldwesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | drei magere Hunde aus verflochtenen schwarzen Ästen, je nur drei Beine, keine Augen, nur eine lange Schnauze mit Moos; der Anführer trägt ein rostiges Halsband mit Marke | 3 |
| BESONDERHEIT | Ihre Pfotenabdrücke erscheinen VOR ihnen – dort, wo sie gleich sein werden. | 3 |
| VERHALTEN | Einer treibt dich, zwei warten seitlich. Sie bellen nie – das erste Geräusch ist das Hecheln direkt hinter dir. | 3 |
| FÄHIGKEITEN | JAGEN IM RUDEL NACH GERUCH | 3 |
| SCHWÄCHE | Wasser und starker Geruch löschen deine Spur. Ohne den Anführer (Halsband) laufen die anderen ziellos. | 3 |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | Ausbruch aus Kuppel 008 um 03:17 AM · Revier: Gräben entlang der verlassenen Waldstraße | 3 |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | Lauf durch Wasser, nimm dem Anführer das Halsband. | 3 |

### THE SHADOW · 009 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE SHADOW · ID 009 | 1 |
| KLASSIFIZIERUNG | Schattenwesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE WICK · 010 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE WICK · ID 010 | 1 |
| KLASSIFIZIERUNG | Schattenwesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE UNDERNEATH · 011 — Status: ESCAPED

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE UNDERNEATH · ID 011 | 1 |
| KLASSIFIZIERUNG | Schattenwesen · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | man sieht nie den Körper: nur zwei extrem lange graue Arme mit zu vielen Gelenken und weißen Fingerspitzen, die aus dunklen Spalten unter Betten, Böden und Stegen greifen; dazwischen zwei winzige Augen | 2 |
| BESONDERHEIT | Vor jedem Spalt, unter dem er wartet, steht ein einzelner Hausschuh. | 2 |
| VERHALTEN | Lässt dich zu Boden-Verstecken laufen (unter Betten, Stege) – genau dort ist er. | 2 |
| FÄHIGKEITEN | WARTET UNTER JEDEM BODEN | 2 |
| SCHWÄCHE | Er kann nie ganz herauskommen und greift nicht in Licht. Ein erhellter Boden ist sicher. | 2 |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | Ausbruch aus Kuppel 011 um 03:17 AM · Revier: unter dem Bootshaus und dem Steg, unter Hüttenböden | 2 |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | Bleib auf erhelltem Boden. | 2 |

### THE STATIC · 012 — Status: ESCAPED

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE STATIC · ID 012 | 1 |
| KLASSIFIZIERUNG | Laborschöpfungen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | humanoide Gestalt aus grauem Bildschirm-Rauschen, Körper flimmert in Streifen; Kabel hängen wie Adern aus den Armen; Kopf ist ein alter Röhrenfernseher mit einem einzigen Auge im Rauschen | 4 |
| BESONDERHEIT | Alle Bildschirme in seiner Nähe zeigen dasselbe Standbild eines Kinderzimmers von 1987. | 4 |
| VERHALTEN | Folgt Strom: Lampen flackern auf seinem Weg, Geräte schalten sich von selbst ein. Wer Elektronik trägt, wird zum Signal. | 4 |
| FÄHIGKEITEN | WIRD VON JEDEM EINGESCHALTETEN GERÄT ANGEZOGEN | 4 |
| SCHWÄCHE | Ein geerdeter Metallmast oder Zaun zieht ihn an und hält ihn fest, bis der Strom abgeleitet ist. | 4 |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | Ausbruch aus Kuppel 012 um 03:17 AM · Revier: Strommasten an der Tankstelle und Trafohäuschen | 4 |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | Jeder Stromausfall im Labor begann um 03:17. | 4 |
| ÜBERLEBENSSTRATEGIE | Führe ihn zu einem geerdeten Mast oder Zaun. | 4 |

### THE SWARM · 013 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE SWARM · ID 013 | 1 |
| KLASSIFIZIERUNG | Laborschöpfungen · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE TWINS · 014 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE TWINS · ID 014 | 1 |
| KLASSIFIZIERUNG | Laborschöpfungen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE DEER · 015 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE DEER · ID 015 | 1 |
| KLASSIFIZIERUNG | Nachahmer · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE GUEST · 016 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE GUEST · ID 016 | 1 |
| KLASSIFIZIERUNG | Nachahmer · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE ECHO · 017 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE ECHO · ID 017 | 1 |
| KLASSIFIZIERUNG | Nachahmer · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE BURROW · 018 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE BURROW · ID 018 | 1 |
| KLASSIFIZIERUNG | Untergrundwesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE MINER · 019 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE MINER · ID 019 | 1 |
| KLASSIFIZIERUNG | Untergrundwesen · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE DROWNED · 020 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE DROWNED · ID 020 | 1 |
| KLASSIFIZIERUNG | Wasserwesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE FERRYMAN · 021 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE FERRYMAN · ID 021 | 1 |
| KLASSIFIZIERUNG | Wasserwesen · GEFAHR 2/5 (MITTEL) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE WISP · 022 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE WISP · ID 022 | 1 |
| KLASSIFIZIERUNG | Wasserwesen · GEFAHR 3/5 (HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE WHISPER · 023 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE WHISPER · ID 023 | 1 |
| KLASSIFIZIERUNG | Uralte Wesen · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE BELLMAN · 024 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE BELLMAN · ID 024 | 1 |
| KLASSIFIZIERUNG | Uralte Wesen · GEFAHR 5/5 (TÖDLICH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE PALE GIRL · 025 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE PALE GIRL · ID 025 | 1 |
| KLASSIFIZIERUNG | Unbekannte Objekte · GEFAHR 4/5 (SEHR HOCH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE MINUTE · 026 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE MINUTE · ID 026 | 1 |
| KLASSIFIZIERUNG | Unbekannte Objekte · GEFAHR 5/5 (TÖDLICH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

### THE OTHER · 027 — Status: nur gesichtet (Menü)

| Feld | Stand | seit Folge |
|---|---|---|
| NAME | THE OTHER · ID 027 | 1 |
| KLASSIFIZIERUNG | Unbekannte Objekte · GEFAHR 5/5 (TÖDLICH) | 1 |
| ERSCHEINUNG | UNBEKANNT | — |
| BESONDERHEIT | UNBEKANNT | — |
| VERHALTEN | UNBEKANNT | — |
| FÄHIGKEITEN | UNBEKANNT | — |
| SCHWÄCHE | UNBEKANNT | — |
| SPUREN | UNBEKANNT | — |
| ERSTE SICHTUNG | UNBEKANNT | — |
| GEHEIMNIS | UNBEKANNT | — |
| 03:17-AM-VERBINDUNG | UNBEKANNT | — |
| ÜBERLEBENSSTRATEGIE | UNBEKANNT | — |

## 5. Vollständige Forschungsakten (Forscher-Sicht, Spoiler)

### THE SMILER · 001

- **NAME:** THE SMILER · ID 001
- **KLASSIFIZIERUNG:** Schattenwesen · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** schwarzer, sehr dünner Schatten-Mensch, überlange Arme und Finger, riesiges weißes Grinsen mit Zähnen, winzige weiße Augen
- **BESONDERHEIT:** Auf jeder neuen Aufnahme hat sein Grinsen einen Zahn mehr – zähl sie, und du weißt, wie oft er dich schon gesehen hat.
- **VERHALTEN:** Taucht auf Monitoren, Wildkameras und Handy-Displays immer näher auf. Treibt dich in Räume ohne Fenster, in denen du nur noch Bildschirme hast.
- **FÄHIGKEITEN:** ERSCHEINT AUF KAMERAS, WO ER NICHT IST
- **SCHWÄCHE:** Er kann sich nicht bewegen, solange ihn ein Mensch mit eigenen Augen ansieht – nur Bildschirme lügen.
- **SPUREN:** Speicherkarten, auf denen nur noch Zähne zu sehen sind · Kamera-Linsen von innen beschlagen, als hätte jemand dagegen geatmet · Kassette 'TANKE 14.10.1987' im Überwachungsraum
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 001 um 03:17 AM · Revier: Überwachungsraum des versteckten Komplexes, Wildkameras am Waldrand
- **GEHEIMNIS:** Die Zähne gehören den Wachleuten, die ihn 1987 gefilmt haben.
- **03:17-AM-VERBINDUNG:** Auf jeder Aufnahme mit ihm steht die Zeitmarke 03:17.
- **ÜBERLEBENSSTRATEGIE:** Sieh ihn mit eigenen Augen an, nie über einen Bildschirm – und geh rückwärts.

### THE ANTLER · 002

- **NAME:** THE ANTLER · ID 002
- **KLASSIFIZIERUNG:** Waldwesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** großer schwarzer Humanoid mit riesigem verzweigtem Geweih, leuchtend blaue Augen, lange Arme
- **BESONDERHEIT:** In seinem Geweih hängen verlorene Dinge von Menschen – bei jeder Begegnung ein neues.
- **VERHALTEN:** Steht reglos zwischen Bäumen und lauscht. Jedes Geräusch ist ein Peilsignal; er läuft in gerader Linie auf die Quelle zu und bricht durch Äste.
- **FÄHIGKEITEN:** HÖRT JEDE BEWEGUNG – AUCH AUS DER FERNE
- **SCHWÄCHE:** Er ist blind. Wer völlig still bleibt, existiert für ihn nicht – und jedes fremde Geräusch lenkt ihn ab.
- **SPUREN:** Schlüssel und Schnürsenkel hoch oben in Ästen · abgeschabte Rinde in Geweihhöhe · zerbrochene Jagdhochsitze mit Kratzspuren in 2,5 m Höhe
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 002 um 03:17 AM · Revier: tiefer Nebelwald, wo die Bäume am dichtesten stehen
- **GEHEIMNIS:** Das neueste Ding in seinem Geweih gehört immer der Person, die als Nächstes verschwindet.
- **03:17-AM-VERBINDUNG:** Er schweigt jede Nacht um 03:17 – dann hört er etwas, das sonst niemand hört.
- **ÜBERLEBENSSTRATEGIE:** Bleib völlig still. Wirf ein Geräusch weit weg von dir.

### THE FACELESS · 003

- **NAME:** THE FACELESS · ID 003
- **KLASSIFIZIERUNG:** Nachahmer · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** sehr großer, dünner Humanoid, glatter weißer Eikopf ohne Gesicht, schwarzer Anzug, weißes Hemd, schwarze Krawatte, überlange schwarze Finger
- **BESONDERHEIT:** Wenn er mit einer geliehenen Stimme spricht, drückt sich das Gesicht dieser Person für eine Sekunde von innen gegen seinen leeren Kopf.
- **VERHALTEN:** Ruft mit Stimmen, die du liebst, und wartet dort, wohin die Stimme dich führt. Läuft nie, erscheint lautlos.
- **FÄHIGKEITEN:** AHMT VERTRAUTE STIMMEN NACH
- **SCHWÄCHE:** Er muss jeder Stimme folgen, die er hört – auch einer Aufnahme.
- **SPUREN:** Waldboden ohne Fußspuren dort, wo die Stimme herkam · ein Handabdruck von innen in beschlagenem Glas · auf dem Tonband 'RANGER · BAND 7' ist leise eine zweite Stimme zu hören, wenn man es langsamer abspielt
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 003 um 03:17 AM · Revier: Nebelwald zwischen Bunker und Rangerhaus
- **GEHEIMNIS:** Jede Stimme, die er stiehlt, verliert ihr Besitzer – für immer.
- **03:17-AM-VERBINDUNG:** Logbuch des Rangers: letzter Eintrag 03:17. Die Kuppel wurde um 03:17 auf Befehl geöffnet.
- **ÜBERLEBENSSTRATEGIE:** Spiel ihm eine Aufnahme vor und geh in die Gegenrichtung.

### THE CRAWLER · 004

- **NAME:** THE CRAWLER · ID 004
- **KLASSIFIZIERUNG:** Untergrundwesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** großer runder blasser Kopf, kleine schwarze Augen, sechs sehr lange dünne Spinnenbeine, Knie hoch über dem Kopf
- **BESONDERHEIT:** Sein Kopf bleibt immer aufrecht – selbst wenn er kopfüber an der Decke hängt.
- **VERHALTEN:** Kommt aus Rohren, Lüftungsschächten und Spalten hinter dir. Schneidet dir den Weg ab, statt dich zu verfolgen.
- **FÄHIGKEITEN:** KRIECHT DURCH JEDE ENGSTELLE UND TAUCHT ÜBERALL AUF
- **SCHWÄCHE:** Er meidet offenes Wasser – seine Beine finden dort keinen Halt.
- **SPUREN:** Kratzspuren an Decken, nie am Boden · verbogene Lüftungsgitter von innen · Kratzspuren in Form von '317' in einem Rohr
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 004 um 03:17 AM · Revier: Rohrsysteme des unterirdischen Zugangs, Drainagen unter der Waldstraße
- **GEHEIMNIS:** Er war ein Mensch, der sich weigerte, den Blick abzuwenden.
- **03:17-AM-VERBINDUNG:** Die Rohre klopfen jede Nacht um 03:17 – dreimal, einmal, siebenmal.
- **ÜBERLEBENSSTRATEGIE:** Lauf über offenes Wasser oder steh hinein.

### THE STRAWMAN · 006

- **NAME:** THE STRAWMAN · ID 006
- **KLASSIFIZIERUNG:** Waldwesen · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** dünne Vogelscheuche: alter brauner Strohhut, Sackkopf mit Zickzack-Naht-Mund, rot glühende Augen, schmales grünes Hemd mit Flicken, lange Arme, Stroh an Händen und Füßen (Nutzer-Design)
- **BESONDERHEIT:** Aus seinem Stroh fallen Zettel mit den Namen von Vermissten.
- **VERHALTEN:** Füllt ein Feld mit vielen gleichen Vogelscheuchen. Mit jeder Böe steht eine näher. Er jagt in Wind-Wellen: Böe – Stille – Böe.
- **FÄHIGKEITEN:** STEHT NIE DORT, WO DU IHN ZULETZT SAHST
- **SCHWÄCHE:** Ohne Wind kann er sich nicht bewegen, und nasses Stroh macht ihn schwer und langsam.
- **SPUREN:** vergilbte Zettel im Feld, alle von 1987 · Krähen, die nie auf ihm landen · Die Wetterfahne der Tankstelle zeigt immer auf das Feld, und unter der Hutkrempe steckt eine Laborplakette '006'
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 006 um 03:17 AM · Revier: verwilderte Felder hinter der verlassenen Tankstelle
- **GEHEIMNIS:** Auf dem letzten Zettel steht ein Name, der noch nicht vermisst wird.
- **03:17-AM-VERBINDUNG:** Der Wind dreht in dieser Gegend jede Nacht um 03:17.
- **ÜBERLEBENSSTRATEGIE:** Warte auf Windstille und mach das Stroh nass.

### THE ELDER · 007

- **NAME:** THE ELDER · ID 007
- **KLASSIFIZIERUNG:** Waldwesen · GEFAHR 5/5 (TÖDLICH)
- **ERSCHEINUNG:** uralte hohle Eiche mit einem riesigen eingeschnitzten Gesicht aus Rinde; zwei glühende Bernstein-Augen im Astloch; Wurzeln wie lange Finger
- **BESONDERHEIT:** Die Zeichen in seiner Rinde erscheinen kurz darauf an Bäumen in deiner Nähe – auch das Labor-Logo.
- **VERHALTEN:** Lässt dich im Kreis laufen, bis du wieder vor ihm stehst. Wurzeln packen nur Füße, die auf Erde stehen.
- **FÄHIGKEITEN:** DER WALD BEWEGT SICH FÜR IHN
- **SCHWÄCHE:** Er erkennt nur, was den Waldboden berührt. Wer über Steine, Asphalt oder Holzstege geht, ist für ihn unsichtbar.
- **SPUREN:** frisch geschnitzte Zeichen ohne Splitter am Boden · Bäume, die über Nacht ihren Standort gewechselt haben · Wanderwegschild 'RUNDWEG' zeigt in zwei Richtungen auf denselben Baum
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 007 um 03:17 AM · Revier: Lichtung im tiefsten Nebelwald, wo keine Vögel singen
- **GEHEIMNIS:** Das Labor wurde in seinen Wald gebaut – er hat das Logo zuerst getragen.
- **03:17-AM-VERBINDUNG:** Ihre Jahresringe zählen 317 Ringe – und in der Mitte steckt ein Metallsplitter mit derselben Legierung wie die Kuppeln.
- **ÜBERLEBENSSTRATEGIE:** Geh nur über Stein, Asphalt oder Holzstege.

### THE BRANCH HOUNDS · 008

- **NAME:** THE BRANCH HOUNDS · ID 008
- **KLASSIFIZIERUNG:** Waldwesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** drei magere Hunde aus verflochtenen schwarzen Ästen, je nur drei Beine, keine Augen, nur eine lange Schnauze mit Moos; der Anführer trägt ein rostiges Halsband mit Marke
- **BESONDERHEIT:** Ihre Pfotenabdrücke erscheinen VOR ihnen – dort, wo sie gleich sein werden.
- **VERHALTEN:** Einer treibt dich, zwei warten seitlich. Sie bellen nie – das erste Geräusch ist das Hecheln direkt hinter dir.
- **FÄHIGKEITEN:** JAGEN IM RUDEL NACH GERUCH
- **SCHWÄCHE:** Wasser und starker Geruch löschen deine Spur. Ohne den Anführer (Halsband) laufen die anderen ziellos.
- **SPUREN:** Pfotenspuren, die vor deiner eigenen Spur beginnen · abgebrochene Äste in Hüfthöhe · leere Hundezwinger mit Laborwappen hinter dem Rangerhaus
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 008 um 03:17 AM · Revier: Gräben entlang der verlassenen Waldstraße
- **GEHEIMNIS:** Die Spuren führen immer zu dem Ort, an dem du gleich sein wirst.
- **03:17-AM-VERBINDUNG:** Die Marke am Halsband des Anführers: 'BRUNO – DIENST BIS 03:17'.
- **ÜBERLEBENSSTRATEGIE:** Lauf durch Wasser, nimm dem Anführer das Halsband.

### THE SHADOW · 009

- **NAME:** THE SHADOW · ID 009
- **KLASSIFIZIERUNG:** Schattenwesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** eine flache, tiefschwarze Menschensilhouette ohne Dicke, wie ausgeschnitten; nur zwei weiße Punkt-Augen; Ränder flimmern
- **BESONDERHEIT:** Er hat keinen Körper – aber ein Spiegelbild: in Fenstern steht der Nachtwächter von damals.
- **VERHALTEN:** Wartet in langen Schatten bei tiefem Licht (Laternen, Mond), springt in deinen Schatten und hält dich fest, bis das Licht wechselt.
- **FÄHIGKEITEN:** LEBT IN JEDEM SCHATTEN
- **SCHWÄCHE:** Ohne Schatten kein Weg: Licht direkt von oben oder völlige Dunkelheit schließen ihn ein.
- **SPUREN:** Schatten, die in die falsche Richtung fallen · eine Wachmannsmütze an einem Haken, staubfrei · Stempelkarte eines Nachtwächters 'AUS: 03:17' am Hüttenbrett
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 009 um 03:17 AM · Revier: lange Schatten der Holzhütte im Mondlicht
- **GEHEIMNIS:** Der Nachtwächter hat die Kuppel nie verlassen. Sein Schatten schon.
- **03:17-AM-VERBINDUNG:** Der Nachtwächter wurde nie gefunden. Seine Stempelkarte endet um 03:17.
- **ÜBERLEBENSSTRATEGIE:** Licht direkt von oben oder völlige Dunkelheit.

### THE WICK · 010

- **NAME:** THE WICK · ID 010
- **KLASSIFIZIERUNG:** Schattenwesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** hagere schwarze Gestalt im langen Mantel, statt eines Kopfes ein heruntergebrannter Kerzenstumpf mit erloschenem Docht; Wachs tropft auf die Schultern
- **BESONDERHEIT:** Der Rauch jedes gelöschten Lichts schreibt ein Wort – oft '317'.
- **VERHALTEN:** Löscht der Reihe nach alle Lichter auf deinem Weg. Wenn das letzte Licht aus ist, steht er davor.
- **FÄHIGKEITEN:** LÖSCHT JEDES LICHT IN SEINER NÄHE
- **SCHWÄCHE:** Kaltes chemisches Licht (Leuchtstäbe) kann er nicht löschen – er weicht davor zurück.
- **SPUREN:** Rußspuren an der Decke in Schriftform · Streichholzschachteln, alle leer, alle feucht · ein Kerzenstumpf mit Laboretikett '010' im Rangerhaus-Fenster
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 010 um 03:17 AM · Revier: Rangerhaus und Waldwege mit alten Laternen
- **GEHEIMNIS:** Die Rauchwörter sind die letzten Worte der Menschen, deren Licht er gelöscht hat.
- **03:17-AM-VERBINDUNG:** In der Kapelle steht eine Kerze, die genau bis zur Markierung '3:17' heruntergebrannt ist.
- **ÜBERLEBENSSTRATEGIE:** Leuchtstäbe – kaltes Licht kann er nicht löschen.

### THE UNDERNEATH · 011

- **NAME:** THE UNDERNEATH · ID 011
- **KLASSIFIZIERUNG:** Schattenwesen · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** man sieht nie den Körper: nur zwei extrem lange graue Arme mit zu vielen Gelenken und weißen Fingerspitzen, die aus dunklen Spalten unter Betten, Böden und Stegen greifen; dazwischen zwei winzige Augen
- **BESONDERHEIT:** Vor jedem Spalt, unter dem er wartet, steht ein einzelner Hausschuh.
- **VERHALTEN:** Lässt dich zu Boden-Verstecken laufen (unter Betten, Stege) – genau dort ist er.
- **FÄHIGKEITEN:** WARTET UNTER JEDEM BODEN
- **SCHWÄCHE:** Er kann nie ganz herauskommen und greift nicht in Licht. Ein erhellter Boden ist sicher.
- **SPUREN:** einzelne Hausschuhe an Ufern und Türschwellen · nasse Fingerspuren unter Brettern · Kinderzeichnung unter dem Steg: zwei Arme, darunter '3:17'
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 011 um 03:17 AM · Revier: unter dem Bootshaus und dem Steg, unter Hüttenböden
- **GEHEIMNIS:** Der zweite Hausschuh ist bei ihm unten.
- **03:17-AM-VERBINDUNG:** Das Kind schlief jede Nacht bis 03:17. Dann sprach es mit jemandem unter dem Bett.
- **ÜBERLEBENSSTRATEGIE:** Bleib auf erhelltem Boden.

### THE STATIC · 012

- **NAME:** THE STATIC · ID 012
- **KLASSIFIZIERUNG:** Laborschöpfungen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** humanoide Gestalt aus grauem Bildschirm-Rauschen, Körper flimmert in Streifen; Kabel hängen wie Adern aus den Armen; Kopf ist ein alter Röhrenfernseher mit einem einzigen Auge im Rauschen
- **BESONDERHEIT:** Alle Bildschirme in seiner Nähe zeigen dasselbe Standbild eines Kinderzimmers von 1987.
- **VERHALTEN:** Folgt Strom: Lampen flackern auf seinem Weg, Geräte schalten sich von selbst ein. Wer Elektronik trägt, wird zum Signal.
- **FÄHIGKEITEN:** WIRD VON JEDEM EINGESCHALTETEN GERÄT ANGEZOGEN
- **SCHWÄCHE:** Ein geerdeter Metallmast oder Zaun zieht ihn an und hält ihn fest, bis der Strom abgeleitet ist.
- **SPUREN:** durchgebrannte Sicherungen · Haare stehen in seiner Nähe ab · Stromzähler der Tankstelle steht auf 0317
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 012 um 03:17 AM · Revier: Strommasten an der Tankstelle und Trafohäuschen
- **GEHEIMNIS:** Das Zimmer gehört dem ersten Versuchskind des Labors.
- **03:17-AM-VERBINDUNG:** Jeder Stromausfall im Labor begann um 03:17.
- **ÜBERLEBENSSTRATEGIE:** Führe ihn zu einem geerdeten Mast oder Zaun.

### THE SWARM · 013

- **NAME:** THE SWARM · ID 013
- **KLASSIFIZIERUNG:** Laborschöpfungen · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** eine menschenähnliche Form aus tausenden blassen Labor-Motten, die sich ständig neu anordnet; wo das Gesicht wäre, kreisen zwei Motten mit grünen Punkten (Markierungs-Farbe des Labors)
- **BESONDERHEIT:** Die Motten fliegen in Buchstabenform und schreiben Wörter in die Luft.
- **VERHALTEN:** Kommt durch jede Öffnung. Zieht sich zusammen, wenn du stehen bleibst – zerstreut sich, wenn du rennst, und wartet vorn.
- **FÄHIGKEITEN:** ZERFÄLLT UND SETZT SICH NEU ZUSAMMEN
- **SCHWÄCHE:** UV-Licht zieht alle Motten unwiderstehlich an – sie vergessen ihre Form und kreisen um die Lampe.
- **SPUREN:** Mottenstaub in Buchstabenform an Fenstern · Löcher in Stoffen in Wortmustern · grün markierte Motten an der Turmlampe
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 013 um 03:17 AM · Revier: Lampe des alten Beobachtungsturms
- **GEHEIMNIS:** Was die Motten schreiben, hat ihnen ein Mensch beigebracht, der im Turm eingesperrt war.
- **03:17-AM-VERBINDUNG:** Die Motten fliegen jede Nacht um 03:17 zur Lampe des Turms – als würden sie gerufen.
- **ÜBERLEBENSSTRATEGIE:** UV-Licht – sie vergessen ihre Form.

### THE TWINS · 014

- **NAME:** THE TWINS · ID 014
- **KLASSIFIZIERUNG:** Laborschöpfungen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** zwei identische kleine graue Gestalten in Krankenhaushemden mit Barcode auf der Stirn, durch ein langes grünes Kabel zwischen ihren Hinterköpfen verbunden; runde schwarze Augen, kein Mund
- **BESONDERHEIT:** Das Kabel zwischen ihnen pulsiert in DEINEM Herzschlag.
- **VERHALTEN:** Zangenbewegung: einer im Blick, einer im Rücken. Je weiter sie auseinander sind, desto straffer das Kabel – und desto gefährlicher das Netz dazwischen.
- **FÄHIGKEITEN:** WAS EINER SIEHT, WEISS DER ANDERE
- **SCHWÄCHE:** Wird das Kabel getrennt oder durch Wasser unterbrochen, verlieren beide die Orientierung und rufen nacheinander.
- **SPUREN:** zwei identische Fußspuren, immer exakt gleich weit auseinander · Kabelabrieb an Türrahmen · Kinderhemd mit Barcode '014-A' am Zaun des Komplexes
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 014 um 03:17 AM · Revier: Kinderstation des versteckten Forschungskomplexes
- **GEHEIMNIS:** Das Kabel ist das Ende eines EKGs aus dem Labor.
- **03:17-AM-VERBINDUNG:** Ihr Geburtsdatum in der Akte: 03.17.
- **ÜBERLEBENSSTRATEGIE:** Trenn das Kabel oder bring Wasser dazwischen.

### THE DEER · 015

- **NAME:** THE DEER · ID 015
- **KLASSIFIZIERUNG:** Nachahmer · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** ein schlankes helles Reh mit großen dunklen Augen – aber die Knie biegen sich wie Menschenknie und die Augen stehen nach vorn wie bei einem Menschen; sein Schatten ist ein Mensch auf allen vieren
- **BESONDERHEIT:** An seinem Hals hängt eine Glocke, die nie klingelt – außer wenn du stehen bleibst.
- **VERHALTEN:** Steht mitten auf dem Weg wie ein gewöhnliches Tier und wartet, bis du anhältst, um es anzusehen. Jeder Halt bringt es näher.
- **FÄHIGKEITEN:** KOMMT NÄHER, SOLANGE DU STILL STEHST
- **SCHWÄCHE:** Sein Schatten lügt nicht: im Licht wirft es immer den Schatten eines Menschen auf allen vieren. Wer das erkennt und weitergeht, lässt es zurück.
- **SPUREN:** Hufspuren, die zu Handabdrücken werden · eine Glocke ohne Klöppel auf einem Baumstumpf · stehengebliebene Armbanduhr im Gras beim umgestürzten Baum
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 015 um 03:17 AM · Revier: Lichtung beim umgestürzten Baum
- **GEHEIMNIS:** Die Glocke gehörte zum Hund des Rangers.
- **03:17-AM-VERBINDUNG:** Der Jäger trug eine Uhr, die um 03:17 stehenblieb – sie liegt noch auf der Lichtung.
- **ÜBERLEBENSSTRATEGIE:** Erkenne den menschlichen Schatten und geh weiter.

### THE GUEST · 016

- **NAME:** THE GUEST · ID 016
- **KLASSIFIZIERUNG:** Nachahmer · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** sieht aus wie der letzte Mensch, den du gesehen hast (z. B. der Ranger in grüner Jacke) – aber mit einem Lächeln, das zu lange hält, und Augen, die nie blinzeln; beim Enttarnen wird das Gesicht glatt und grau wie Knete
- **BESONDERHEIT:** Er bringt immer ein Geschenk mit – etwas, das du einmal verloren hast.
- **VERHALTEN:** Bietet Hilfe an und führt dich zu einem Ort, an dem du eingesperrt bist. Jagt nie offen.
- **FÄHIGKEITEN:** KOPIERT DAS AUSSEHEN DES LETZTEN MENSCHEN, DEN DU GESEHEN HAST
- **SCHWÄCHE:** Er weiß nichts, was er nicht gesehen hat: Eine geheime Frage oder ein verstecktes Detail enttarnt ihn.
- **SPUREN:** Geschenkband an Türgriffen · Teetassen für zwei, eine noch warm · zwei identische Ranger-Jacken an der Garderobe, eine davon nass
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 016 um 03:17 AM · Revier: Tür des Rangerhauses, verlassene Autos auf der Waldstraße
- **GEHEIMNIS:** Er bekommt die Geschenke von dem, der sie dir damals genommen hat.
- **03:17-AM-VERBINDUNG:** Der echte Ranger lebt (Folge 7) – der Mann an der Tür um 03:17 war nicht er.
- **ÜBERLEBENSSTRATEGIE:** Stell eine Frage, die nur der Echte beantworten kann.

### THE ECHO · 017

- **NAME:** THE ECHO · ID 017
- **KLASSIFIZIERUNG:** Nachahmer · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** eine dürre, graue Gestalt mit riesigen ohrmuschelförmigen Ohren statt eines Gesichts, Körper wie aus Schallwellen-Ringen; kauert auf Felsen
- **BESONDERHEIT:** Er wiederholt jedes Geräusch – nur das Wort 'Hilfe' nie.
- **VERHALTEN:** Spielt dir deine eigenen Geräusche falsch zurück, bis du in eine Sackgasse oder zu einem anderen Monster läufst.
- **FÄHIGKEITEN:** WIEDERHOLT JEDES GERÄUSCH – AUS DER FALSCHEN RICHTUNG
- **SCHWÄCHE:** Er muss wiederholen. Wer ihm absichtlich ein Geräusch gibt, weiß genau, wo das Echo – und damit er – herkommt.
- **SPUREN:** Vögel, die mit Menschenstimmen singen · ein Kassettenrekorder ohne Band, warm · Graffiti 'NICHT RUFEN' an einem Felsen unter dem Turm
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 017 um 03:17 AM · Revier: Felsen und Schlucht unter dem Beobachtungsturm
- **GEHEIMNIS:** 'Hilfe' war das letzte Wort, das er selbst sagte, bevor er zum Echo wurde.
- **03:17-AM-VERBINDUNG:** Wer in der Schlucht '03:17' ruft, hört eine andere Stimme antworten.
- **ÜBERLEBENSSTRATEGIE:** Gib ihm absichtlich ein Geräusch und orte ihn daran.

### THE BURROW · 018

- **NAME:** THE BURROW · ID 018
- **KLASSIFIZIERUNG:** Untergrundwesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** ein riesiger blasser, blinder Wurm-Körper mit einem runden Maul voller stumpfer Steinzähne; nur der Kopf bricht aus der Erde, Ringe aus Erde fallen ab; tastende Borsten
- **BESONDERHEIT:** Entlang seines Weges wächst eine Linie weißer Pilze – in Minuten.
- **VERHALTEN:** Wartet unter offenen Wiesen und Wegen. Je schneller du rennst, desto deutlicher spürt er dich.
- **FÄHIGKEITEN:** SPÜRT DEIN GEWICHT AUF DEM BODEN
- **SCHWÄCHE:** Er gräbt nicht durch Stein, Beton oder Holzbohlen – und Höhe ist sicher.
- **SPUREN:** Pilzringe um Stellen, an denen jemand stand · Erdhügel, die ausatmen · abgesackte Stelle der Waldstraße mit Warnbake 'BAUSTELLE 018'
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 018 um 03:17 AM · Revier: weiche Erde über dem unterirdischen Zugang
- **GEHEIMNIS:** Die Pilze sind sein Nervensystem – er fühlt durch sie.
- **03:17-AM-VERBINDUNG:** Das Seismometer im Komplex zeigt jede Nacht um 03:17 einen kleinen Ausschlag.
- **ÜBERLEBENSSTRATEGIE:** Steig auf Stein, Beton, Holz oder nach oben.

### THE MINER · 019

- **NAME:** THE MINER · ID 019
- **KLASSIFIZIERUNG:** Untergrundwesen · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** gebückter Bergmann in zerrissener Arbeitskleidung, rostiger Helm mit gelber Lampe; unter dem Helm nur Schwärze und zwei Lampenreflexe; eine Spitzhacke schleift am Boden
- **BESONDERHEIT:** Er singt ein Bergmannslied; jede Strophe nennt einen Namen – die letzte deinen.
- **VERHALTEN:** Leuchtet systematisch Gänge ab und taucht an einem anderen Schacht vor dir auf.
- **FÄHIGKEITEN:** KENNT JEDEN TUNNEL UND TAUCHT AN JEDEM SCHACHT AUF
- **SCHWÄCHE:** Er sieht nur, was seine Helmlampe trifft. Wer im Lampenkegel stehen bleibt und nicht hineinsieht, wird übersehen.
- **SPUREN:** Ruß-Handabdrücke an Leitern · Grubenlampe brennt ohne Öl · rostige Grubenlampe mit Gravur '1902' im unterirdischen Zugang
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 019 um 03:17 AM · Revier: alte Stollen und Lüftungsschächte unter dem Wald
- **GEHEIMNIS:** Die Namen sind die Bergleute, die 1952 nicht herauskamen – und ihr Nachfolger.
- **03:17-AM-VERBINDUNG:** Die Grubenuhr am Förderturm blieb beim Unglück um 03:17 stehen.
- **ÜBERLEBENSSTRATEGIE:** Bleib im Lampenkegel stehen, sieh nicht hinein.

### THE DROWNED · 020

- **NAME:** THE DROWNED · ID 020
- **KLASSIFIZIERUNG:** Wasserwesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** eine aufgedunsene bläuliche Gestalt mit Algen im langen Haar, weiße leere Augen, Wasser läuft ständig aus Ärmeln und Mund; man sieht sie meist nur als Spiegelbild im Wasser
- **BESONDERHEIT:** Ihr Spiegelbild im Wasser ist trocken – ein lebendes Mädchen von 1987.
- **VERHALTEN:** Wartet auf Regen. Jede Pfütze auf deinem Weg wird zur Tür.
- **FÄHIGKEITEN:** BEWEGT SICH DURCH JEDES WASSER – AUCH PFÜTZEN
- **SCHWÄCHE:** Sie kann trockenen Boden nicht betreten. Bei Trockenheit oder hinter einer trockenen Linie ist sie machtlos.
- **SPUREN:** nasse Fußspuren, die an der Uferlinie enden · Seerosen in Pfützen · Bootshaus-Logbuch, letzte Zeile 03:17
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 020 um 03:17 AM · Revier: dunkler See, Regenpfützen am Ufer
- **GEHEIMNIS:** Das Mädchen im Spiegelbild wartet noch darauf, gerettet zu werden.
- **03:17-AM-VERBINDUNG:** Ein Ruderboot wurde 1987 leer gefunden – das Logbuch des Bootshauses endet um 03:17.
- **ÜBERLEBENSSTRATEGIE:** Bleib auf trockenem Boden, zieh eine trockene Linie.

### THE FERRYMAN · 021

- **NAME:** THE FERRYMAN · ID 021
- **KLASSIFIZIERUNG:** Wasserwesen · GEFAHR 2/5 (MITTEL)
- **ERSCHEINUNG:** sehr große, schmale Gestalt im langen grauen Umhang mit Kapuze, stehend in einem schwarzen Holzboot; Gesicht im Schatten, nur ein langes Ruder und eine Laterne mit grünem Licht; Hände aus Knochenweiß
- **BESONDERHEIT:** Seine Laterne wirft die Silhouetten aller früheren Passagiere an die Bootswand.
- **VERHALTEN:** Jagt nicht. Er wartet. Wer den See ohne Münze überqueren will, gehört ihm.
- **FÄHIGKEITEN:** BRINGT DICH ÜBER DEN SEE – FÜR EINEN PREIS
- **SCHWÄCHE:** Er muss Wort halten: Wer mit einer alten Münze bezahlt, wird sicher übergesetzt – selbst wenn ein anderes Monster folgt.
- **SPUREN:** nasse Münzen auf dem Steg · Ruderspuren auf windstillem Wasser · alte Münzen auf dem Steg, alle von 1987
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 021 um 03:17 AM · Revier: mitten auf dem dunklen See, Anleger beim Bootshaus
- **GEHEIMNIS:** Einer der Schatten gehört jemandem, der noch lebt.
- **03:17-AM-VERBINDUNG:** Seine Laterne brennt nur zwischen 03:17 und 03:18.
- **ÜBERLEBENSSTRATEGIE:** Bezahl mit einer alten Münze.

### THE WISP · 022

- **NAME:** THE WISP · ID 022
- **KLASSIFIZIERUNG:** Wasserwesen · GEFAHR 3/5 (HOCH)
- **ERSCHEINUNG:** kleine schwebende grüne Lichtkugeln über dem Moorwasser; erst nah sieht man, dass sie an langen dünnen, durchsichtigen Fäden hängen, die zu einem schlammigen Maul unter der Oberfläche führen
- **BESONDERHEIT:** Jedes seiner Lichter ist eine echte verlorene Taschenlampe – mit einem Namen darauf.
- **VERHALTEN:** Zieht dich mit Licht in Nebel und Sumpf und wartet, bis du einsinkst.
- **FÄHIGKEITEN:** LOCKT DICH MIT LICHTERN VOM WEG
- **SCHWÄCHE:** Ein Kompass spielt in ihrer Nähe verrückt – wer markiert, woher er kam, findet sicher zurück.
- **SPUREN:** Batterien im Schilf · Kompassnadeln, die sich drehen · Wanderschuh im Schlamm, Taschenlampe daneben noch an
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 022 um 03:17 AM · Revier: sumpfiges Westufer des Sees
- **GEHEIMNIS:** Er sammelt die Lampen der Suchtrupps.
- **03:17-AM-VERBINDUNG:** Die Lichter bilden um 03:17 über dem Moor die Ziffern 3 1 7.
- **ÜBERLEBENSSTRATEGIE:** Markiere, woher du kamst; dem Kompass nicht trauen.

### THE WHISPER · 023

- **NAME:** THE WHISPER · ID 023
- **KLASSIFIZIERUNG:** Uralte Wesen · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** schwebender blasser Kopf ohne Körper, lange glatte schwarze Haare mit Mittelscheitel, Strähnen hängen spitz nach unten, winzige rote Augen, rätselhaftes schiefes Lächeln (Nutzer-Design)
- **BESONDERHEIT:** Sein Haar wird jedes Mal länger, wenn sich jemand umdreht.
- **VERHALTEN:** Folgt dir unsichtbar und flüstert in den Momenten, in denen du dich umdrehen MUSST (Geräusch, Ruf, Licht).
- **FÄHIGKEITEN:** FLÜSTERT DEINEN NAMEN. DREH DICH NIE UM
- **SCHWÄCHE:** Er kann nur hinter dir sein: Wer mit dem Rücken zu einer Wand oder einem Baum steht, ist sicher.
- **SPUREN:** lange schwarze Haare um Türklinken · Flüstern in leeren Räumen · in den Brunnenrand geritzte Namen – der letzte ist deiner
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 023 um 03:17 AM · Revier: alter Brunnen am Fuß des Beobachtungsturms
- **GEHEIMNIS:** Sein Haar besteht aus den Blicken derer, die sich umgedreht haben.
- **03:17-AM-VERBINDUNG:** Er flüstert nicht nur Namen. Um 03:17 flüstert er eine Nummer: 'fünf'.
- **ÜBERLEBENSSTRATEGIE:** Rücken an Wand oder Baum.

### THE BELLMAN · 024

- **NAME:** THE BELLMAN · ID 024
- **KLASSIFIZIERUNG:** Uralte Wesen · GEFAHR 5/5 (TÖDLICH)
- **ERSCHEINUNG:** riesige Gestalt in verblasster brauner Mönchskutte, statt eines Kopfes eine grünspanige Bronzeglocke mit eingravierten Ziffern, an einem Seil hängt der Klöppel bis zum Boden
- **BESONDERHEIT:** Zwischen seinen Glockenschlägen herrscht totale Stille – kein Wind, keine Grillen.
- **VERHALTEN:** Kein Rennen, nur Zählen. Die Spannung liegt in den Schlägen: 14 … 15 … 16 …
- **FÄHIGKEITEN:** MIT JEDEM GLOCKENSCHLAG KOMMT ER NÄHER
- **SCHWÄCHE:** Er zählt die Schläge. Läutet jemand eine andere Glocke dazwischen, verzählt er sich und beginnt von vorn.
- **SPUREN:** Glockenstaub (Grünspan) auf Blättern · Vögel liegen still, aber lebendig · Glocken-Ziffern 1-17, die 17 ist rot nachgezogen
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 024 um 03:17 AM · Revier: eingestürzte Kapelle am Rand von ZONE 03:17
- **GEHEIMNIS:** Er läutet für jeden, der in der Zone gestorben ist – noch nie zu Ende.
- **03:17-AM-VERBINDUNG:** Er schlägt 17-mal. Der 17. Schlag fällt immer um 03:17.
- **ÜBERLEBENSSTRATEGIE:** Läute eine andere Glocke dazwischen.

### THE PALE GIRL · 025

- **NAME:** THE PALE GIRL · ID 025
- **KLASSIFIZIERUNG:** Unbekannte Objekte · GEFAHR 4/5 (SEHR HOCH)
- **ERSCHEINUNG:** Geistermädchen: großer runder weißer Kopf, lange schwarze Haare mit Pony, kleine schwarze Punktaugen, schlichtes weißes Kleid, dünne blasse Arme und Beine (Nutzer-Design)
- **BESONDERHEIT:** Wenn sie zählt, zählt eine erwachsene Frauenstimme mit – ihre Mutter.
- **VERHALTEN:** Jede Runde: zählen – suchen – finden. Die Spannung sind die Zahlen und das Versteck.
- **FÄHIGKEITEN:** ZÄHLT BIS ZEHN. DANN SUCHT SIE DICH
- **SCHWÄCHE:** Sie hält sich an die Spielregeln: Wer vor ihr den Anschlagbaum berührt und 'Eins, zwei, drei – ich bin frei' ruft, ist für diese Runde frei.
- **SPUREN:** Kreidezahlen an Bäumen · ein Teddy mit verbundenen Augen · Kreide-Hüpfspiel im Komplex, Feld 10 mit '03:17' beschriftet
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 025 um 03:17 AM · Revier: verlassener Spielraum im Forschungskomplex; Anschlagbaum davor
- **GEHEIMNIS:** Ihre Mutter war Laborärztin und hat nie aufgehört, sie zu suchen.
- **03:17-AM-VERBINDUNG:** Sie verschwand am 14.10.1987 um 03:17 – das ist der Beginn des Projekts.
- **ÜBERLEBENSSTRATEGIE:** Berühr den Anschlagbaum und ruf den Spruch.

### THE MINUTE · 026

- **NAME:** THE MINUTE · ID 026
- **KLASSIFIZIERUNG:** Unbekannte Objekte · GEFAHR 5/5 (TÖDLICH)
- **ERSCHEINUNG:** hohe schwarze Gestalt, deren Körper ein durchsichtiges Uhrengehäuse ist; innen drehen sich Zahnräder, auf der Brust eine Digitalanzeige, die immer 03:17 zeigt; Gesicht ein leeres Zifferblatt ohne Zeiger
- **BESONDERHEIT:** Mit jeder Schleife fehlt ein kleines Detail der Welt.
- **VERHALTEN:** Die Minute wiederholt sich – du musst in 60 Sekunden das Richtige tun, sonst beginnt alles neu und sie ist einen Schritt weiter.
- **FÄHIGKEITEN:** WIEDERHOLT DIE MINUTE 03:17 – IMMER WIEDER
- **SCHWÄCHE:** Ein Gegenstand von außerhalb der Schleife (eine Sanduhr, eine stehengebliebene Uhr) zeigt, wann die Minute neu beginnt – wer genau dann den Kreis verlässt, bricht die Schleife.
- **SPUREN:** Uhren ohne Minutenzeiger · Fußspuren, die sich selbst kreuzen · die HUD-Uhr springt einmal kurz auf 03:16 und zurück
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 026 um 03:17 AM · Revier: Mitte von ZONE 03:17
- **GEHEIMNIS:** Was fehlt, landet in der Minute vor 03:17.
- **03:17-AM-VERBINDUNG:** Sie IST 03:17.
- **ÜBERLEBENSSTRATEGIE:** Zeitgeber von außen; den Kreis genau beim Neubeginn verlassen.

### THE OTHER · 027

- **NAME:** THE OTHER · ID 027
- **KLASSIFIZIERUNG:** Unbekannte Objekte · GEFAHR 5/5 (TÖDLICH)
- **ERSCHEINUNG:** sieht aus wie ein ausgeblichener Outcast: gleiche Statur, aber eine graue Kapuzenjacke statt der roten, Kapuze auf, aschgraue Haut, die Augen weit offen und ohne Lider, er blinzelt nie; die Narbe sitzt in der LINKEN Braue – gespiegelt (eigene Figur, verändert den Helden nicht)
- **BESONDERHEIT:** Er trägt eine Schramme an der Wange, die du erst in der nächsten Folge bekommen wirst.
- **VERHALTEN:** Wartet an dem Ort, an den du fliehen wirst. Je logischer du handelst, desto sicherer findet er dich.
- **FÄHIGKEITEN:** IST SCHON DORT, WO DU IN 17 SEKUNDEN SEIN WIRST
- **SCHWÄCHE:** Er tut nur, was du tun würdest. Etwas völlig Unvernünftiges, das du nie tun würdest, kann er nicht vorhersehen.
- **SPUREN:** deine eigenen Fußspuren, die schon da sind · dein Atem auf einer Scheibe, bevor du ankommst · eine graue Kapuzenjacke, ordentlich gefaltet, in der leeren Kuppel
- **ERSTE SICHTUNG:** Ausbruch aus Kuppel 027 um 03:17 AM · Revier: leere Kuppel im Labor B-7, später überall
- **GEHEIMNIS:** Er ist das, was von dir übrig bleibt, wenn du die Nacht nicht überlebst.
- **03:17-AM-VERBINDUNG:** Sein Armband trägt die Nummer 0317. Deins trägt 005.
- **ÜBERLEBENSSTRATEGIE:** Tu etwas, das du nie tun würdest.

## 6. Neues Monster ergänzen

1. Eintrag in `db/monsters.json`, `designs.json`, `stories.json`, `animations.json`, `links.json` (siehe MONSTER-DATENBANK.md).
2. In `db/memory.json → monsters` ergänzen: `trait` (einzigartig, kein Tempo/Stärke/Unsichtbarkeit), `trait_tag`, `trait_show {type, how}`, `traces` (≥2), `secret`, `survival`, `status`, `tags`.
3. Optional `item_reveals` ergänzen.
4. `python3 memory.py` und `python3 -m unittest test_db test_story test_memory` ausführen, danach `python3 mem_doc.py`.
5. Nach dem Veröffentlichen einer Folge: `python3 memory.py --record ../../<folge>/episode.json`, um den kanonischen Weg zu speichern.

