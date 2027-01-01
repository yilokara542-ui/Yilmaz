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
