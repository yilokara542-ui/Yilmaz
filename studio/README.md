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
