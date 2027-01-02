# Studio: Produktionssystem für „Otto gegen Monster“
| Datei | Aufgabe |
|---|---|
| `bau.py` | Cel-Material, Tintenlinie, Grundformen, Arme und Beine mit Gelenken, Mund, Augen, einseitige Wände |
| `figuren.py` | Otto, El Silbón, Lehrerin, Gehzyklus |
| `kulissen.py` | alle Räume und Außenorte |
| `regie.py` | Zeitfunktionen, Lippen, Gehen, Licht, Kamera, Aufruf |
| `ton.py` | Drehbuch → Zeitachse und Mischung |
| `overlay.py`, `schnitt.sh` | Untertitel mit Hyperframes, fertiges MP4 |
| `pruefen.sh`, `qualitaet.py` | automatische Qualitätskontrolle vor und nach dem Rendern |
| `stills.sh`, `rendern.sh` | Kontaktbogen, voller Render (fortsetzbar) |
| `klang/` | Geräusche und Musik |

Ablauf und Regeln stehen im Skill `.claude/skills/monster-regeln/SKILL.md`. Python braucht `numpy soundfile pillow`.

## Update 2.0
- `regie.py`: `B(figuren, az, el, …)` berechnet den Kameraabstand aus den Umrissen, `stimme()` richtet Ottos Blick auf den unsichtbaren Erzähler, `betonung()` lässt Körper und Hände mitreden.
- `ton.py`: Zeile = Text, Schnitt nur in echter Stille, Prüfung auf angeschnittene Wörter und Überlappung. `zeiten.py` liest die Wortzeiten.
- `stimmen.py`: feste Stimmen. Der Erzähler ist nur Ton und darf nie als Figur gebaut werden.
- `qualitaet.py`: prüft zusätzlich Bildausschnitt, verdeckte Gesichter, Dialog und die Erzähler-Sperre.

## Update 3.0: Das Monster trägt die Geschichte
- `figuren.py`: El Silbón neu (Spinnenhocke `knie`, Glutaugen, `rumpf`), `Gerippe` (Papa), lose Knochen, Hähnchenkeule. Folge 03 und 04 wurden noch mit dem alten Monster gerendert.
- `regie.py`: `starr` (reglos), `knack()` (ruckartige Kopfdrehung), `lokal()` (Hand greift einen Weltpunkt), `vater()`, Licht `grusel`. `plan.sh` rechnet die Schnittliste vierfach parallel.
- `kulissen.py`: Innenraum des Knochensacks, Lampen und Laternen einzeln abschaltbar, Türen im Flur öffnen sich.
- Drehbuch: `taten()`, `spuk()`, `an='silbon'`, `ABSICHT` (gewollte Starre und Sprünge), `nr` für mehrfach gesprochene Zeilen.
- `qualitaet.py`: neue Noten Monster, Konfrontation, Gespräch mit Handlung; bricht ab, wenn das Monster nur Dekoration ist.

## Update 4.0: Legende, Reise und Serien-Inszenierung (Folge 06)
- **Story vor Animation:** `drehbuch.py` hat `LEGENDE` (Überlieferung → Satz → Einstellung) und `SZENENPLAN` (Ort, Handlung, Aufgabe, Figuren, Sätze, Monster, Kamera, Anschluss). `ROLLEN = 'legende'` schaltet den neuen Prüfmaßstab ein.
- **Rollen:** `qualitaet.py` misst Sprechanteile, findet Tipps oder Anreden des Erzählers, prüft steigende Frechheit (`frech=`), Legende, Szenenplan, Bildgrößen und Zahl der Orte. Alte Folgen werden weiter nach altem Maßstab geprüft.
- **Welt:** `kulissen.py` mit Llanos, Rancho/Ruine, Stube/Altstube, Fluchbaum, Grat, Palmenhain, Gras, Palmen, Feuer, Fackel. `regie.py` lädt nur die Orte aus `ORTE`, dazu Dunst (`DUNST`, `bau.dunst`), Tiefenunschärfe (`scharf=`), Lichtstimmungen.
- **Figuren:** `Mensch(...)` als Baukasten für Menschen der Vergangenheit, dazu Sack, Schädel, Cap, Strohhut, Fackel als Gegenstände.
- **Ton:** `K.fern` (klingt weit weg), `K.schleife` (Atmosphäre), `K.grillen`; `wortzeiten.py` berechnet Wortzeiten ohne Anbieterdaten.

## Update 4.1: Otto verliert nie
- `SIEG` im Drehbuch (Satz, warum, Reaktion des Monsters, Bilder). `qualitaet.py` prüft „Otto gewinnt“: frecher Spruch an das Monster, sofortige Reaktion, Otto danach als Sieger im letzten Bild, in dem er vorkommt.
