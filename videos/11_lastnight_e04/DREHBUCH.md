# THE LAST NIGHT – 03:17 AM · Folge 4: „DAS SIGNAL“ – Drehbuch

Gebaut nach dem Skill (MASTER FEEDBACK 18.12.2026): erst das Skript, dann die Bilder. Ziel ist eine Länge von **65–80 s** (Folge 3 war mit 128 s zu lang).

## 0. Was feststeht (echter Zufall, gespeichert)
| | Ergebnis | Wie |
|---|---|---|
| Monster | **012 THE STATIC**: Gestalt aus Fernseh-Rauschen, Kopf ist ein alter Röhrenfernseher mit einem Auge, Kabel hängen wie Adern aus den Armen, ca. 2× so groß wie der Outcast | `draw.py --episode 4`, secrets.SystemRandom, reel_seed 1415521556 |
| Gegenstand | **ITM-001 TASCHENLAMPE**: blendet; 3 Akku-Balken, Licht verrät dich | dieselbe Ziehung, unabhängig |
| Startort | **Bootshaus am See**: Antwort A auf „Bootshaus oder Ufer?“ aus Folge 3 | keine Kommentare vorhanden → Zufall (`vote_e03.json`), ehrlich markiert |

**Aus der Datenbank (nicht erfunden):**
- **Fähigkeit:** Er spürt jedes eingeschaltete Gerät und leert Akkus, wenn er nah ist.
- **Bewegung:** springt in Bildfehlern, zerfällt kurz in Streifen.
- **Besonderheit (Memory):** Alle Bildschirme in seiner Nähe zeigen dasselbe Kinderzimmer von 1987.
- **Schwäche:** Ein geerdeter Metallmast zieht ihn an und hält ihn fest.
- **Lockruf:** Ein Funkgerät rauscht deinen Namen.
- **Lösung:** an den geerdeten Stahlmast des Turms locken.

**Warum die Kombination spannend ist:** Der Gegenstand hilft (Licht, Blenden) und verrät dich zugleich, denn er ist ein Gerät. Das ist das Dilemma der ganzen Folge.

## 1. Hook: Varianten und Wahl
1. **Serien-Formel** (Uhr 03:17, Kuppeln gehen an, Regel in einem Satz): sofort verständlich und wiedererkennbar.
2. **Kalter Einstieg:** Ein Bildschirm springt an und zeigt dich live von hinten. Sehr stark, aber ohne die Regel versteht man das Konzept nicht.
3. **Rauschen füllt das Bild, darin ein Auge, dann Schnitt in die Halle.**

**Wahl:** 1, gemischt mit 3.
- Das allererste Bild ist Rauschen mit einem Auge. Es reißt auf zur Uhr 03:16:59 → 03:17, die Kuppeln gehen an.
- Die Regel kommt in zwei Sätzen statt vier (kürzer als Folge 3).

## 2. Sprechertext (Viktor, ein Take, ca. 205 Wörter für beide Enden)
**Gemeinsam**
1. „Drei Uhr siebzehn.“
2. „Jede Nacht öffnet das Labor eine Kammer.“
3. „Der Zufall wählt. Gejagt wirst immer du.“
4. *(Auswahl: keine Stimme, nur Licht, Ticks, Stille vor dem Stopp)*
5. „Kammer zwölf. The Static.“
6. „Auf seinem Bildschirm läuft ein Bild. Du. Im Bootshaus. Jetzt.“ ← **Grund der Wahl:** Er sieht dich schon.
7. *(Ausbruch: Ton)* „Das Licht geht aus. Er ist draußen.“
8. „Du hast keine Chance.“
9. *(Bootshaus: Glühbirne summt, Knistern, die Kamera dreht sich)* „Am Ende des Stegs steht er. Doppelt so groß wie du.“
10. „Der Pfeil von letzter Nacht zeigt auf Spind fünf. Was darin liegt, wählt wieder der Zufall.“
11. „Eine Taschenlampe. Sie blendet ihn.“
12. „Aber sie ist ein Gerät. Und er spürt jedes Gerät, das an ist.“
13. „Du schaltest sie ein. Sofort dreht er den Kopf.“
14. „Der alte Fernseher springt an. Von allein.“ ← **Regel 2:** Geräte in seiner Nähe gehen von selbst an (zeigt das Kinderzimmer von 1987).
15. „Licht aus.“
16. „Im letzten Lichtstrahl ein Plan: Der Mast am Turm ist geerdet. Daneben, von Hand: Er bleibt daran hängen.“ ← **Regel 3:** die Schwäche.
17. „Dann knistert das Funkgerät. Mit deiner Stimme: Bleib hier. Licht aus.“ ← **Lockruf**
18. „Verstecken im Dunkeln? Oder mit Licht zum Turm?“

**Ende B: SUCCESS** (mit Licht zum Turm)
19. „Licht an. Du rennst.“
20. „Er folgt dem Licht. Hinter dir platzen die Laternen.“
21. „Am Turm wirfst du die Lampe an den Mast.“
22. „Er greift zu. Und bleibt hängen.“
23. „Deine Lampe ist aus. Trotzdem dreht er den Kopf zu dir.“
24. „Auf seinem Bildschirm blinkt ein Signal. Genau da, wo du stehst.“ ← **Hinweis Vergangenheit 4** (etwas an dir sendet)
25. „Zone drei siebzehn oder zurück zur Tankstelle? Schreib A oder B in die Kommentare.“

**Ende A: FAILED** (im Boot verstecken)
19a. „Du kriechst ins Boot. Licht aus.“
20a. „Das Funkgerät verstummt.“
21a. „Dann geht die Lampe in deiner Hand an. Von allein.“
22a. „Über dir: ein Bildschirm. Und ein Auge.“
23a. „Hättest du die Lampe angelassen? Schreib es in die Kommentare.“

**Fairness der Entscheidung:** Alle drei Regeln sind vorher gesagt und gezeigt:
- Er folgt eingeschalteten Geräten (13).
- Geräte in seiner Nähe gehen von selbst an (14).
- Der geerdete Mast hält ihn (16).

Wer aufpasst, erkennt: Das Funkgerät ist von allein angegangen, also ist er schon da und die Stimme ist er. Im Boot würde auch die Lampe von allein angehen. Mit Licht zum Mast zu rennen ist riskant, aber logisch.

## 3. Szenen (Richtzeiten, Ende B)
| Zeit | Szene | Animation / Kamera | Ton | Text im Bild | Übergang |
|---|---|---|---|---|---|
| 0–1,5 | Rauschen mit einem Auge, reißt auf → Uhr 03:16:59 → 03:17:00 | Glitch-Streifen, Zoom zurück | Rauschen, Schlag | Uhr | Rauschen-Riss |
| 1,5–12 | Halle mit großen Kuppeln, Fahrt an 9+ Kuppeln vorbei, Licht springt (Whip-Pans), Fehlstopp, Stopp auf 012 | Parallaxe, Whip-Pans, Shake beim Stopp | Ticks, Puls, Stille, Schlag | „ZUFALL WÄHLT KAMMER 0xx“ | Push-in |
| 12–19 | THE STATIC groß in seiner Kuppel: Bildschirmkopf, Auge; das Bild wechselt zu einer Live-Aufnahme: der Outcast im Bootshaus, Zeitstempel 03:17 | Push-in, Rauschen über den Streifen | Summen | Name groß | — |
| 19–24 | eine Einstellung: Er bemerkt die Wahl (Auge ruckt zur Kamera), Lampen in der Halle flackern zu ihm, Strom aus, Rotlicht, Glas bricht, er springt in Bildfehlern aus der Kuppel und durch die Halle aus dem Bild | Kamera folgt, Shake | Hochspannung, Glas, Stille | „EINDÄMMUNG 012: FEHLER“ | Rauschen-Wischer |
| 24–33 | Bootshaus (großer, langer Raum, Zentralperspektive): Held allein, Glühbirne summt und flackert, Knistern; Kamera dreht zum offenen Seetor; am Ende des Stegs steht THE STATIC ganz, 2× so groß, Auge leuchtet; Gegenschuss Held | langsame Fahrt, Drehung, Push-in | Summen, Knistern, Bass | — | Schnitt |
| 33–40 | Pfeil „005“ (aus Folge 3) an der Wand → Spind 005, Tür auf, Item-Rolle im Spind (alle 28), Stopp | Ticks, Stopp | — | „28 GEGENSTÄNDE · ZUFALL“ | — |
| 40–46 | Enthüllung: Silhouette → Licht → TASCHENLAMPE → „BLENDET“ → Grenze: „3 AKKU-BALKEN · IST EIN GERÄT“ | Licht-Aufbau | Klick | Name, Fähigkeit, Grenze | Klick-Blitz |
| 46–53 | Lampe an: Kegel über den Steg, er dreht den Kopf sofort, ein Balken erlischt (Funken an seinen Kabeln); der alte Fernseher im Regal geht von selbst an und zeigt das Kinderzimmer „OKT 1987“; Lampe aus, er bleibt suchend stehen | Schnitt Held/Monster | Klick, Rauschen, Funken | Akku-Anzeige an der Lampe | — |
| 53–58 | Schaltplan an der Wand im letzten Lichtstrahl: Turm, Mast, Erdungssymbol, Handschrift „ER BLEIBT DARAN HÄNGEN“; Stromzähler 0317 | Push-in | — | Plan | — |
| 58–66 | Funkgerät im Boot knistert an (von allein), Display zeigt das Kinderzimmer, Stimme; Karten A/B, Countdown | Push-in auf Funkgerät, dann Totale | Knistern, Puls, Piepen | A: IM BOOT VERSTECKEN · B: MIT LICHT ZUM TURM | — |
| 66–76 | B: Lauf am Ufer zum Turm, Lampe an, er springt hinter ihm her, Laternen platzen nacheinander, Akku 1 Balken; Wurf an den Mast, er greift, Blitz, er hängt fest, Strom läuft als Linien in die Erde | seitliche Verfolgungsfahrt, Weitwinkel am Turm | Schritte, Platzen, Hochspannung | — | Blitz |
| 76–84 | SUCCESS + Memory; Cliffhanger: Lampe aus, sein Kopf dreht sich trotzdem zu dir, Bildschirm: Radar mit Signal „005“ an deiner Position; Abstimmung | — | Puls, Stille | SUCCESS, Memory, Frage A/B | — |

**Ende A ab 66 s:** Er kriecht ins Boot, Lampe aus, das Funkgerät verstummt; die Lampe in seiner Hand geht von allein an; über ihm erscheint der Bildschirmkopf mit dem Auge, Rauschen, schwarz; FAILED + „WARUM? GERÄTE IN SEINER NÄHE GEHEN VON ALLEIN AN. DIE STIMME IM FUNK WAR ER.“; Frage.

## 4. Vergleich mit Folge 3
| Folge 3 | Folge 4 |
|---|---|
| 128 s, VO-Blöcke mit viel Wiederholung der Serienregel | Ziel ~84 s, Regel in 2 Sätzen, eine Info pro Satz |
| Item-Grenze („leuchtet kaum“) spielt später kaum eine Rolle | Die Grenze **ist** das Rätsel: Die Lampe hilft und verrät |
| Lösung über Schwäche + Ort | Lösung über drei vorher gezeigte Regeln, Entscheidung gegen die Intuition (Licht an ist richtig) |

## 5. Neue Zeichnungen und Sets
- **THE STATIC** in `cast.py` (bisher nur Prompt): Röhrenfernseher-Kopf mit Bildschirm (Auge / Kinderzimmer / Live-Bild / Radar umschaltbar), Körper aus grauen Rausch-Streifen, Kabel-Arme mit Stecker-Fingern, Funken.
- **Sets:** Bootshaus innen (Zentralperspektive, Wasserkanal, Steg, Seetor), Spind 005, alter Fernseher, Funkgerät im Boot, Schaltplan; Ufer mit Laternen; Turm mit Stahlmast und Erdungsseil.
- **Taschenlampe:** schon in `cast.py` gezeichnet, Akku-Balken animiert.
