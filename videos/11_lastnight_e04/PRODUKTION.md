# THE LAST NIGHT – 03:17 AM · Folge 4 „DAS SIGNAL“: Produktion

Grundlage ist `DREHBUCH.md`. Es wurde zuerst geschrieben, die Bilder folgen dem Skript. Gebaut nach dem Skill `horror-roulette-video` (Regeln Stand 18.12.2026).

## Ergebnis
| Datei | Länge | Inhalt |
|---|---|---|
| `renders/lastnight_e04_SUCCESS_DE.mp4` | 95,0 s | Entscheidung B (mit Licht zum Turm) → überlebt, Cliffhanger „Signal 005“, Abstimmung Folge 5 |
| `renders/lastnight_e04_FAILED_DE.mp4` | 87,6 s | Entscheidung A (im Boot verstecken) → gefangen, Warum-Zeile, Frage |

Beide Enden entstehen aus demselben `build.py` (`episode.json` = B, `episode_A.json` = A).

## Was gezogen wurde (echter Zufall, gespeichert)
- **Monster:** 012 THE STATIC (`draw.py --episode 4`, secrets.SystemRandom, `save/draws.json`, reel_seed 1415521556).
- **Gegenstand:** ITM-001 TASCHENLAMPE, unabhängig vom Monster gezogen.
- **Startort Bootshaus:** Antwort A auf die Frage aus Folge 3 („Bootshaus oder Ufer?“). Es lagen keine Kommentare vor, deshalb wurde per Zufall gezogen und das als Zufall markiert (`vote_e03.json`, `story.VOTES[3]`).
- **Neu gezeichnet:** THE STATIC (`cast.static_m`, `cast.static_screen`). Vorher gab es ihn nur als Prompt. Er hat einen Röhrenfernseher-Kopf mit umschaltbarem Bildschirm (Auge, Kinderzimmer 1987, Live-Bild, Signal-Radar), einen Körper aus Rausch-Streifen, Kabel-Arme mit Steckern und Funken.
- **Neue Sets:** Bootshaus in Zentralperspektive (Kanal, Stege, Seetor, Glühbirne, Regal mit Fernseher, Boot mit Funkgerät), Spindwand mit Pfeil 005, Schaltplan mit Stromzähler 0317, Ufer mit Laternen, Turm mit geerdetem Stahlmast.

## Szenenplan (Ende B, Filmzeit)
| Zeit | Szene | Regel / Feedback, sichtbar umgesetzt |
|---|---|---|
| 0,0–0,6 s | Rauschen mit einem Auge, klappt zusammen wie ein ausgeschalteter Fernseher | Hook ab Bild 1 |
| 0,6–1,3 s | Uhr 03:16:59 → 03:17:00, Augen im Dunkeln | Serien-Formel |
| 1,3–11,9 s | Halle mit großen Kuppeln, Fahrt, Licht springt, „ZUFALL WÄHLT KAMMER …“, Stopp auf 012 | Zufall als Ereignis |
| 11,9–19,9 s | Name THE STATIC; sein Bildschirm zeigt dich live im Bootshaus (REC 03:17); bei „Jetzt.“ springt das Auge zur Kamera | Grund der Wahl: Er sieht dich schon |
| 19,9–23,4 s | eine Einstellung: Lampen flackern zu ihm, Strom aus, Warnung, blaue Risse, Glas bricht, er springt in Bildfehlern hinaus | Ausbruch aus der Kuppel |
| 23,4–30,9 s | Bootshaus: Held allein, Glühbirne, Knistern, Kamera zum Seetor, am Ende des Stegs steht er; Gegenschuss mit „DU HAST KEINE CHANCE.“ als Glitch | großer Raum, Monster ganz, glaubhafte Größe |
| 30,9–38,5 s | Pfeil 005 aus Folge 3 → Spind 005 öffnet sich → Trommel mit 28 Gegenständen | Gegenstand in der Geschichte |
| 38,7–46,5 s | TASCHENLAMPE → BLENDET → GRENZE: 3 Akku-Balken, IST EIN GERÄT (Funkwellen) → Einschalten | Fähigkeit **und** Grenze |
| 46,5–50,6 s | Kegel bis zum Tor, er dreht sofort den Kopf, ein Akku-Balken erlischt; der alte Fernseher springt von allein an und zeigt das Kinderzimmer, OKT 1987 | Regeln 1 und 2 + Besonderheit |
| 50,6–58,4 s | Licht aus, er springt suchend näher; der Schaltplan im Mondlicht: Turm, Stahlmast GEERDET, Handschrift „ER BLEIBT DARAN HÄNGEN!“, Zähler 0317 | Regel 3 (Schwäche) + 03:17-Geheimnis |
| 58,4–63,3 s | Funkgerät im Boot knistert von allein an, Kinderzimmer auf der Anzeige, bei „Licht aus.“ kurz SEIN Auge | Lockruf + fairer Hinweis |
| 63,3–69,2 s | Totale: BOOT oder TURM, Karten A/B, Countdown 3-2-1 | klare Entscheidung |
| 69,2–74,0 s | B: Lauf am Ufer, Lampe an, er springt hinterher, Laternen platzen, Akku 1 Balken | Lösung über die Regeln |
| 74,0–78,5 s | Wurf an den Mast, er springt hin und greift zu, Blitz, Strom durch das Erdungsseil, er hängt fest | Schwäche am Ort genutzt |
| 78,5–81,8 s | SUCCESS + „DER GEERDETE MAST HÄLT IHN FEST.“ + Monster Memory | Ende mit Grund |
| 81,8–89,0 s | Lampe aus, trotzdem dreht er den Kopf; Bildschirm wird Radar: Signal 005 „genau da, wo du stehst“; am Held blinkt etwas rot unter der Jacke | Hinweis Vergangenheit 4, Cliffhanger |
| 89,0–95,0 s | „ZONE 03:17 ODER TANKSTELLE?“, Karten, Kommentar-Aufforderung | Kommentar-Frage = Startort Folge 5 |

**Ende A ab 69,2 s:** Er kriecht ins Boot, Licht aus, das Funkgerät verstummt. Dann geht die Lampe in seiner Hand von allein an. Der Kegel zeigt nach oben: über ihm der Bildschirmkopf mit dem Auge. Rauschen, schwarz. FAILED mit „WARUM? GERÄTE IN SEINER NÄHE GEHEN VON ALLEIN AN. DIE STIMME IM FUNK WAR ER.“, dann die Frage „HÄTTEST DU DIE LAMPE ANGELASSEN?“.

## Fairness der Entscheidung
Vor der Wahl sind alle drei Regeln **gesagt und gezeigt**:
1. Er folgt eingeschalteten Geräten: Kopfdrehung beim Einschalten, Funkwellen auf der Gegenstandskarte.
2. Geräte in seiner Nähe gehen von allein an: der Fernseher, dann das Funkgerät mit seinem Auge auf der Anzeige.
3. Der geerdete Mast hält ihn: der Schaltplan.

Wer aufpasst, weiß: Die Stimme im Funk ist er. Im Dunkeln verstecken hilft nicht, Licht zum Mast ist riskant, aber logisch.

## Ton
- **Sprecher:** Viktor (eleven_v4), **1 Generierung**, 717 Credits, Rohlänge 98,6 s. Wortzeiten mit eleven_scribe_v1. Mit atempo 1,08 gestrafft (91,3 s); so klingt er noch natürlich.
- **Geräusche:** Die Aufnahmen aus Folge 3 werden wiederverwendet (Alarm, Glas, Glühbirne, Lauf, Stinger, Kinderzimmer-Echo). Neu und synthetisch in `mix.py`, ohne Credits: Rausch-Stoß bei jedem Bildfehler-Sprung, Funken, Hochspannung am Mast, Funkgerät, platzende Laternen, Metall-Klang, Stift. Alles liegt genau auf den Bildzeiten (`assets/ticks.json`).
- Die Musik ist dynamisch und wird unter der Stimme auf 0,45 gesenkt. Lautheit wird auf −14 LUFS normalisiert.

## Ehrliche Abweichungen
- **Länge:** 95,0 s (B) und 87,6 s (A). Das liegt über dem Drehbuch-Ziel von 65–80 s und über der älteren Skill-Regel von 55–70 s, ist aber 33 s kürzer als Folge 3 (128 s). Die Stimme allein dauert für Ende B schon 77 s; dazu kommen die Auswahl ohne Stimme, die Spind-Trommel, der Countdown und die Abstimmung. Wenn kürzer gewünscht: die Spind-Trommel (2,6 s) und die Fahrt durch die Halle (5 s) kürzen, das spart etwa 6 s.
- **Hinweis Vergangenheit 4** (`universe.HERO.past_clues[4]`) lautet im Kanon: „Das Ortungsgerät zeigt einen dritten Punkt – genau dort, wo er selbst steht.“ Das Ortungsgerät war in dieser Folge nicht gezogen. Deshalb zeigt der Bildschirm des Static das Signal. Die Aussage (etwas an ihm sendet) bleibt gleich, der Träger ist angepasst. So steht es auch in `assets/plan.json`.
- **Beat „run_to_exit“** (Lauf zum Labor-Ausgang) ist nur die letzte halbe Sekunde des Ausbruchs. Die Folge springt danach ins Bootshaus, wie in Folge 3.
- **Ende A, Grund aus `story.resolve_ending`:** Der Datenbank-Text lautet „Du bist dem Köder gefolgt: du schaltest es ein.“ und passt sprachlich nicht genau. Im Bild steht die konkrete Warum-Zeile oben.
- **Stil:** flache 2D-Vektoranimation (SVG + GSAP) mit Kamerafahrten, Parallaxe und Zentralperspektive, kein echtes 3D.

## In der Bildprüfung gefunden und behoben
- Die Arme und Funken des Static waren als SVG ungültig (`q--8`, Pfad brach ab): Vorzeichenfehler in `cast.py` behoben.
- Der Ausbruch war zu langsam: Der Static sprang erst nach Szenenende aus dem Bild. Jetzt springt er sichtbar in vier Bildfehlern hinaus, der Zoom bleibt mittig.
- Die Kuppel-Nummer lag unter den Untertiteln (Kuppel höher gesetzt, Nummer nur noch in der Warnung).
- „DU HAST KEINE CHANCE“ lag unter dem HUD (tiefer gesetzt). Der Held war beim Größenvergleich halb aus dem Bild (nach innen gesetzt).
- Die Spindwand und der Pfeil 005 lagen unter dem HUD (alles tiefer). Spind 005 hatte nach dem Öffnen zwei Nummernschilder (behoben).
- Die Grenzen-Karte der Lampe und der Stromzähler 0317 lagen auf Untertitel-Höhe (nach oben verschoben). Die Funkwellen waren schon vor „spürt“ zu sehen (jetzt erst beim Wort). Der Hintergrund der Lampe war zu hell.
- Der Kopf des Static drehte sich nicht, weil die Leerlauf-Animation die Drehung überschrieb (abschaltbar gemacht).
- Am Turm griff der Static am Mast vorbei (Position und Armwinkel korrigiert). Der rote Punkt an der Jacke lag unter den Untertiteln (höher gesetzt).
- Ende A: Der Lichtkegel der Lampe zeigte mit der Spitze nach oben. Jetzt geht er von der Hand aus.

## Prüfungen
- `npx hyperframes check`: bestanden für beide Enden (0 Fehler). Übrig sind nur Warnungen „line_unread“ bei schnellen Untertiteln (gewolltes Genre-Tempo) und überlappende Tweens in der Kuppel-Halle (aus `greatdome.py`, wie in Folge 3).
- Probebilder aller Szenen beider Enden angesehen.
- Tests in `_serie/lastnight` grün (75). Monster Memory für Folge 4 mit `memory.py --record` gespeichert.

## QA der fertigen MP4s

| Datei | Länge | Bild | Ton Mittel / Spitze | Stillen > 0,8 s (−50 dB) | Sichtprüfung (6 Bilder je Ende) |
|---|---|---|---|---|---|
| `renders/lastnight_e04_SUCCESS_DE.mp4` | 95,0 s | 1080×1920, 30 fps, H.264 + AAC | −16,4 dB / −1,3 dB | 0 | Kuppel-Halle, Kuppel 004, Item-Karte, Bootshaus, Ufer/Turm, Signal 005: ok |
| `renders/lastnight_e04_FAILED_DE.mp4` | 87,6 s | 1080×1920, 30 fps, H.264 + AAC | −16,4 dB / −1,3 dB | 0 | gleicher Anfang, „caught“ (Bildschirm-Auge über dem Outcast), Abstimmung A/B: ok |

Mittlere Lautheit liegt mit −16,4 dB unter der Regel (−11 bis −13 dB, Referenzwert). Das ist bewusst nicht nachgeregelt, weil TikTok normalisiert. Im nächsten Schritt prüfen, ob der Nutzer es lauter möchte.
