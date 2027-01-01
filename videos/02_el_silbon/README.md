# Otto gegen Monster, Folge 1: El Silbón
Animation komplett in Blender (kein KI-Video). ElevenLabs liefert nur Stimmen und Musik, alle Geräusche werden in `ton.py` berechnet.

| Schritt | Befehl | Ergebnis |
|---|---|---|
| 1. Ton und Zeitachse | `python ton.py` (numpy, soundfile, ffmpeg) | `bau/ton.wav`, `bau/zeitplan.json` |
| 2. Schnittliste | `blender -b --factory-startup -P film.py -- plan x` | `bau/schnitte.json` |
| 3. Kontrolle | `bash stills.sh ORDNER PYTHON ".12 .55 .90"` (Pillow) | Kontaktbogen aller Einstellungen |
| 4. Bilder | `bash rendern.sh` (rund 40 min auf 4 Kernen, fortsetzbar) | `bau/bilder/` |
| 5. Untertitel | `python overlay.py` | `overlay/index.html` für Hyperframes |
| 6. Schnitt | `bash schnitt.sh` | `Otto_01_El_Silbon.mp4` |

`bau.py` Baukasten (Cel-Material, Tintenlinie, Arme, Mund) · `figuren.py` Otto, El Silbón, Lehrerin · `kulissen.py` Orte · `film.py` Regie.
Neue Folge: Ordner kopieren, in `ton.py` die Zeilen `Z` ersetzen, in `film.py` die Einstellungen `e0…` und die Liste `T_` anpassen.
