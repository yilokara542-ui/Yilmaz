# horror_creator – 3D-Horror-Produktionssystem (KAMMERWELT)

Prozedurales 3D in Blender-Python → automatischer Schnitt mit ffmpeg → 9:16-MP4 mit Stimme, Untertiteln, Ton.
Analyse, Architektur, Kosten und Plan: **[ANALYSE.md](ANALYSE.md)**.

## Schnellstart
```bash
# 1. Ton (echte Stimme braucht ELEVENLABS_API_KEY, sonst TESTMODUS)
python3 scripts/audio_gen.py tts "Text …" assets/<id>/vo.mp3 assets/<id>/words.json
# 2. Story-Datei schreiben: stories/<id>.json (Vorlage: stories/pilot_huette.json)
# 3. Alles: Kontrollbilder -> Render 1080x1920 -> Schnitt -> QA
python3 scripts/produce.py stories/<id>.json --preview-only   # erst Kontrollbilder ansehen
python3 scripts/produce.py stories/<id>.json --jobs 2
```
Einzelschritte: `blender -b -P scripts/render_story.py -- stories/<id>.json [--preview] [--stills ..] [--frames A:B]`,
`python3 scripts/assemble.py stories/<id>.json [--dummy]`, `python3 scripts/qa.py stories/<id>.json`.

## Module (`hc/`)
| Modul | Inhalt |
|---|---|
| `core.py` | Szene, Materialien, Grundformen, Parenting |
| `render.py` | EEVEE-Setup (AgX, Bloom, AO, weiche Schatten, Nebel), Licht, Kamera |
| `character.py` | Figuren mit Skelett, 8 Ausdrücken, Augen/Lidern/Brauen/Mund, Blick, Blinzeln |
| `anim.py` | Idle, Gehen, Rennen, Kopf/Augen, Hinhören, Erschrecken |
| `env.py` | Ort `winter_cabin` mit Schnee, Nebel, Wind, Flackern |
| `monster.py` | K-01 THE LAUGHING MAN mit eigenem Bewegungsprofil |
| `shots.py` | Einstellungen wide/track/close/ecu/ots/low |
| `story.py`, `director.py` | Story-Datei → Szene, Zeitachse an Wörtern der Sprecherspur |

## Tests (mit Bildausgabe)
`blender -b -P tests/t_expressions.py -- <out>` · `t_turnaround.py` · `t_walk.py` · `t_env.py` · `t_monster.py`
