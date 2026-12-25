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

## Neue Renderstrecke und neuer Stil (Handcrafted, ab v3)
Schnelle Strecke, Messwerte und Einrichtung: **[RENDERZEIT.md](RENDERZEIT.md)**. Aufruf: `scripts/render_shots.py stories/stiltest.py t1 [--draft]`.
Neue Module: `craft.py` (Filz, Holz, Papier, Nähte), `hero_craft.py` (Held), `widow.py` `CraftWidow`, `village.py` (Dorf Fadenau und Wald), `post.py` (Nebel, Himmel, Leuchten, Farbe).
2D-Einstieg 5,2 s: `ui/einstieg/`. Testaufnahmen: `renders/stiltest/`. Drehbuch-Entwurf: `stories/DREHBUCH-F1-v3.md`.

## Module (`hc/`)
| Modul | Inhalt |
|---|---|
| `core.py` | Szene, Materialien, Grundformen, Parenting |
| `render.py` | EEVEE-Setup (AgX, Bloom, AO, weiche Schatten, Nebel), Licht, Kamera |
| `character.py` | Figuren mit Skelett, 8 Ausdrücken, Augen/Lidern/Brauen/Mund, Blick, Blinzeln |
| `anim.py` | Idle, Gehen, Rennen, Kopf/Augen, Hinhören, Erschrecken |
| `env.py` | Ort `winter_cabin` mit Schnee, Nebel, Wind, Flackern |
| `monster.py` | K-01 THE LAUGHING MAN mit eigenem Bewegungsprofil |
| `widow.py` | K-13 THE WIDOW: Spinnenkörper mit 8 IK-Beinen (Schrittfolge, Falten in der Kammer, Hängen am Faden), Frauenmaske mit Schleier, Gesichtslicht |
| `props.py` | Sanduhr (Sand, Glühen, Umdrehen), Fäden mit Zittern/Glitzern, Zeit-Ring, Risse/Splitter, 3D-Text |
| `lab.py` | Labor mit 20 Kammern, Scanner-Lauf (`draw20.path`), Alarm, Notfallspind, K-03 THE HOLLOW SISTER |
| `shots.py` | Einstellungen wide/track/close/ecu/ots/low |
| `story.py`, `director.py` | Story-Datei → Szene, Zeitachse an Wörtern der Sprecherspur |

## Tests (mit Bildausgabe)
`blender -b -P tests/t_expressions.py -- <out>` · `t_turnaround.py` · `t_walk.py` · `t_env.py` · `t_monster.py` · `t_widow.py` · `t_lab.py`

## MONSTER WORLD Folge 1 „THE ESCAPE“ (aktuelle Fassung)
- Video: `renders/f1_3d/folge1.mp4` (1080×1920, 30 fps, 112,6 s, Stil 3D-HORROR). Neu schneiden: `f1_3d_takt.py` (Satzpausen) → `f1_3d_dehnen.py` → `f1_3d_schnitt.py`. Drehbuch `stories/DREHBUCH-F1.md` (Fassung 3), Szenen `stories/f1_3d.py`, Schnitt und Ton `scripts/f1_3d_schnitt.py`; Fassung 2 bleibt als `renders/k3d_f1/folge1.mp4`, Staffelplan `world/k3d/STAFFEL1.md` (enthält die Auflösung).
- Eine Einstellung rendern: `python scripts/render_shots.py stories/f1_3d.py <id>`; nur neu zusammensetzen: `--post`; Probebilder: `--still 1,40`.
- Schnitt, Untertitel, Ton: `python scripts/f1_schnitt.py` (`--plan` zeigt nur die Untertitel). Sinneinheiten, die falsch getrennt würden, stehen in `FEST`.

## Ältere Fassung Folge 1 (k3d_e01): THE WIDOW + SANDUHR
- Story: `python3 stories/k3d_e01_gen.py` → `stories/k3d_e01.json` (74,9 s, 32 Einstellungen, Zeiten an Wörtern der Sprecherspur).
- Ziehung echt und gespeichert (`videos/_serie/db20/draws20.json`, Serie `k3d`): Folge 1 = K-13 + Sanduhr, Folge 2 = K-03 + Scanner.
- Render-Zeit (4 Kerne, Software-GL): ca. 5 s pro EEVEE-Sample und Laborbild in 1080×1920. Deshalb rendert Folge 1 in
  810×1440 mit 6 Samples; der Schnitt skaliert mit Lanczos auf 1080×1920. Nebel- und Schatten-Einstellungen änderten die Zeit kaum.
- Vor dem Vollrender: Kontrollbilder je Einstellung (`--preview --stills`) und Strahltest Kamera → Motiv (verdeckt ein Baum/Wand?).
