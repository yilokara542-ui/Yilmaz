# horror_creator – Analyse, Architektur und Entwicklungsplan

Stand: 20.12.2026. Erste funktionierende Version: Pilotszene „Die Hütte“ (15,3 s, echtes 3D, 1080×1920).
Dieses Dokument trennt ehrlich: **was gebaut und getestet ist**, **was nur geplant ist** und **was technisch nicht geht**.

---

## 1. Technische Analyse

### 1.1 Referenzvideos (3 Uploads)

| | Video 1 | Video 2 | Video 3 |
|---|---|---|---|
| Format | 576×1024, 30 fps | 576×1024, 30 fps | 576×1024, 30 fps |
| Länge | 65 s | 69 s | 98 s |
| Mittlere Lautheit | ca. −20 dB | ca. −20 dB | ca. −21 dB |

Alle drei sind als „AI-generated“ markiert und tragen eine fremde Marke. Übernommen wird nur die **Machart**, nicht Figuren, Geschichten, Szenen oder Marke.

**Beobachtete Machart:**

- **Look:** stilisiertes Low-Poly-3D wie aus einer Spiel-Engine.
  - Menschen: große runde Köpfe, einfach gemalte Gesichter (weiße Augen mit kleinen Pupillen, Wangenröte), starre Gelenkteile ohne sichtbare Verformung.
  - Weiches Licht, Warm/Kalt-Kontrast (Lagerfeuer, Fenster, Mond), Nebel, fallender Schnee.
- **Monster:** deutlich detaillierter und dunkler als die Menschen, leuchtende Augen. Sie werden in Teilen gezeigt, bevor man sie ganz sieht.
- **2D-Effekte über dem 3D-Bild:** Schocklinien, Schweißtropfen.
- **Kamera:**
  - viele Nahaufnahmen der Gesichter bei jeder Gefühlswende
  - Totalen mit kleiner Figur
  - Reveals über die Schulter oder durch einen Schwenk
  - langsame Push-ins
- **Ablauf:** Intro mit Eindämmungs-Kapseln und Scan, dann Namenskarte des Monsters, dann die Geschichte in der Du-Perspektive, am Ende ein Cliffhanger.
- **Text:** 1–3 Wörter pro Untertitel, weiß und fett mit schwarzer Kontur, ein rotes Schlüsselwort, unteres Mittelfeld.

### 1.2 Vorhandenes Projekt

- **Bisherige Videos (KAMMERWELT Folgen 1–2 und frühere Serien):** 2D-SVG-Animation mit GSAP, gerendert über HyperFrames/Chromium.
  - Das ist Cutout-Animation und kein 3D. Das stand in jedem Produktionsbericht so.
- **Wiederverwendbar:**
  - Weltzustand (`videos/_serie/kammerwelt/`)
  - Monster-Datenbank mit 20 Profilen (`videos/_serie/db20/monsters.json`): Aussehen, Bewegungsprofil, Abgrenzung
  - Serienstimme Viktor (ElevenLabs)
  - Regelwerk (`.claude/skills/horror-roulette-video/SKILL.md`)
  - Schnitt- und Ton-Erfahrung (Pausen am Pegel messen, Untertitel als Sinneinheiten)

### 1.3 Arbeitsumgebung (gemessen)

| Punkt | Befund |
|---|---|
| Blender | 4.0.2 (apt), läuft headless |
| GPU | **keine**. EEVEE rendert über Software-OpenGL (llvmpipe). Die EGL-Warnungen im Log sind harmlos. |
| CPU / RAM | 4 Kerne, 15 GB |
| Renderzeit | **ca. 10–11 s pro Bild** bei 1080×1920, EEVEE, 8 Samples, Volumen-Nebel, Bloom. Zwei parallele Prozesse bringen kaum mehr (zusammen ca. 10,5 s/Bild). |
| Folgerung | 1 s Video = ca. 5 min Rechenzeit, 90 s Video = ca. 7,5 h |
| Cycles | Läuft, aber ohne OpenImageDenoise-Build (Entrauschen aus): bei sauberem Bild langsamer als EEVEE |
| ffmpeg | mit libass (Untertitel), libx264, AAC, ebur128 |
| Schrift | Inter Display Black (lokal, frei lizenziert) |

---

## 2. Produktionsarchitektur

Entscheidung: **prozedurales 3D in Blender-Python.** Jede Figur, jedes Monster und jeder Ort wird aus Code gebaut.

Gründe:
1. reproduzierbar (gleicher Code = gleiches Bild, keine Charakterwechsel zwischen Szenen)
2. keine fremden Assets und keine Lizenzfragen
3. voll automatisierbar ohne Benutzeroberfläche
4. passt zum Referenz-Look: starre Teile an Knochen, einfache Formen

```
stories/<id>.json            Drehbuch als Daten: Ort, Besetzung, Aktionen, Einstellungen, Untertitel, Karten, Ton
assets/<id>/                 vo.mp3 + words.json (Wortzeiten), Atmo, SFX
        │
        ▼
scripts/render_story.py      (Blender) hc.director baut die Szene:
   hc/env.py                   Orte: winter_cabin (Terrain, Tannen, Blockhütte, Mond, Berge, Schnee-Partikel,
                               Nebel, Wind in den Bäumen, flackernde Laterne)
   hc/character.py             Figuren: Skelett + Teile, 8 Ausdrücke (+ erleichtert), Augen/Lider/Brauen/Mund,
                               Blinzeln, Blick, Schweißtropfen; Presets outcast / leni / ranger
   hc/anim.py                  Bewegung: Atmen/Idle, Gehen, Rennen, Kopf drehen (Augen zuerst), Hinhören, Erschrecken
   hc/monster.py               Monster: eigenes Skelett + Bewegungsprofil (K-01 THE LAUGHING MAN)
   hc/shots.py                 Kamera: wide/track/close/ecu/ots/low, Push-in, Brennweitenfahrt, Handkamera-Rauschen,
                               jede Einstellung eine Kamera, umgeschaltet über Marker
   hc/story.py                 Zeitachse: Aktionen und Schnitte hängen an WÖRTERN der Sprecherspur
        │  PNG-Einzelbilder renders/<id>/frames/
        ▼
scripts/assemble.py          ffmpeg: Bilder + Sprecher + Atmo (mit geplanter Stille vor dem Schreck) + SFX
                             + ASS-Untertitel (Sinneinheiten, max. 4 Wörter, farbige Schlüsselwörter)
                             + Karten (Monstername, Schwarzblende mit Titel) -> loudnorm -14 LUFS
                             -> exports/<id>.mp4 (1080×1920, 30 fps, H.264 CRF 18, AAC 192k)
        ▼
scripts/qa.py                Prüfbericht (siehe Abschnitt 6) + Kontaktbogen je Einstellung
scripts/produce.py           alles in einem Lauf (Kontrollbilder -> Render -> Schnitt -> QA)
scripts/audio_gen.py         ElevenLabs TTS mit Wortzeiten / SFX über API-Schlüssel, sonst TESTMODUS
tests/t_*.py                 Modultests mit Bildausgabe (Ausdrücke, Turnaround, Gehen, Umgebung, Monster)
```

Warum die Zeitachse an Wörtern hängt: Ändert sich der Sprechertext oder die Aufnahme, wandern Schnitte, Reaktionen und Schreck-Momente automatisch mit. Beispiel: `{"w": "Kichern", "d": 0.1}` bedeutet 0,1 s nach Beginn des Worts „Kichern“.

---

## 3. Programme und Abhängigkeiten

| Programm | Zweck | Lizenz / Kosten |
|---|---|---|
| Blender 4.0+ (`/usr/bin/blender`) | 3D-Aufbau, Animation, Rendern (EEVEE) | GPL, kostenlos |
| Python 3 (in Blender + System) | Pipeline-Skripte | frei |
| ffmpeg mit libass, libx264 | Schnitt, Ton, Untertitel, Encoding, Messungen | frei |
| Schrift Inter Display | Untertitel und Karten | SIL OFL, kostenlos |
| Python-Paket `requests` | nur für `audio_gen.py` mit API-Schlüssel | frei |

Keine weiteren Installationen nötig. **Optional später:** Rendern auf einem Rechner mit GPU. Gleicher Code, EEVEE wird dort 20–50× schneller.

---

## 4. Kostenpflichtige Dienste

| Dienst | Wofür | Status | Kosten |
|---|---|---|---|
| **ElevenLabs** | Sprecherstimme (Viktor) mit Wortzeiten, Soundeffekte | **benutzt.** Hier über die ElevenLabs-Verbindung der Sitzung; automatisiert über `ELEVENLABS_API_KEY` in `audio_gen.py` | Credits. Pilot: 1 Sprecher-Take ca. 74 Credits + 4 SFX je ca. 8 Credits. Nie zum Nachbessern neu generieren. |
| GPU-Rechner / Cloud-Render | schnelleres Rendern | **nicht benutzt** | je nach Anbieter. Ohne GPU dauert ein 90-s-Video ca. 7–8 h Rechenzeit, das ist machbar, aber langsam. |
| KI-Videogeneratoren (Kling, Runway, Veo …) | – | **bewusst nicht benutzt**: Figuren bleiben dort nicht konsistent, keine Kontrolle über Animation und Kamera, Kosten pro Sekunde | – |
| Mixamo (Animationen) | – | **nicht benutzt**: braucht Adobe-Login im Browser, nicht automatisierbar. Unsere Figuren haben starre Teile, keine Haut-Gewichtung. | kostenlos, aber manuell |

Es wurden **keine API-Schlüssel erfunden oder eingetragen**. Ohne `ELEVENLABS_API_KEY` läuft `audio_gen.py` im TESTMODUS (stille Spur mit geschätzten Wortzeiten, markiert mit `"testmode": true`). Die QA lässt ein Video mit Testmodus-Stimme durchfallen.

---

## 5. Entwicklungsplan und Stand

Priorität laut Auftrag: 3D-Look, Animation, Monster, Kamera, Story, Automatisierung, Export.

| Phase | Inhalt | Stand |
|---|---|---|
| 1 Analyse | Referenzen, Umgebung, Renderzeiten | **fertig** (dieses Dokument) |
| 2 Figur | Skelett, Teile, 8 Ausdrücke, Augen/Lider/Brauen/Mund, Blinzeln, Blick, 3 Presets | **fertig und getestet** (`tests/t_expressions.py`, `t_turnaround.py`) |
| 3 Animation | Idle, Gehen, Rennen, Kopf/Augen, Hinhören, Erschrecken | **fertig und getestet** (`tests/t_walk.py`) |
| 4 Umgebung | Winterhütte bei Nacht mit Schnee, Nebel, Wind, Flackern | **fertig und getestet** (`tests/t_env.py`) |
| 5 Monster | K-01 THE LAUGHING MAN: Design nach Datenbank, eigenes Bewegungsprofil (Kopf ruckt in 3 Stufen, Erstarren, Seitsprung, Kichern, Finger trommeln, Grinsen reißt auf) | **fertig und getestet** (`tests/t_monster.py`) |
| 6 Kamera | 6 Einstellungsarten, Push-in, Handkamera, über die Schulter, Untersicht | **fertig**, in der Pilotszene eingesetzt |
| 7 Story-Daten + Pipeline | Story-JSON, Wort-Zeitachse, Render, Schnitt, Untertitel, Ton, QA | **fertig**, Pilotszene läuft komplett durch |
| 8 Ganze Folge (60–120 s) | Labor-Intro mit Kapseln und Scan, Ausbruch, Wald, Entscheidung, Cliffhanger in 3D | **offen.** Braucht neue Orte (Labor mit Kammern, Wald, Innenraum der Hütte), mehr Monster, längere Rechenzeit (ca. 7–8 h pro Folge) |
| 9 Monster-Bibliothek ≥ 30 | weitere Monster aus `db20` in 3D | **offen.** Bisher 1 von 20 in 3D. Etwa 1 Monster pro Arbeitsschritt mit Test. |
| 10 Story aus einer Idee | Idee -> Story-JSON (Struktur Hook…Cliffhanger) automatisch | **offen.** Das Format steht. Den Schritt „Idee -> JSON“ übernimmt im Moment Claude in der Sitzung, ein eigener Generator ist noch nicht gebaut. |
| 11 2D-Effekte über 3D | Schocklinien, Glitch, Kamera-Ruck beim Schreck | **offen** (der Schweißtropfen ist schon in 3D) |

Nächste konkrete Schritte:
1. Ort `lab_chambers` (Kammerwand mit 20 Glas-Kammern, Scanlicht) als Serien-Intro.
2. Zwei weitere Monster aus der Datenbank, aktuell nach Weltzustand die ausgebrochenen K-07 WEEPING GIRL und K-08 CRAWLER.
3. Folge 3 als ganzes 3D-Video, aufgebaut nach `videos/16_kammerwelt_m07_e03/KONZEPT.md`.

---

## 6. Qualitätsprüfung vor dem Export (`scripts/qa.py`)

Automatisch geprüft:
- 1080×1920, 30 fps, H.264 und AAC
- Länge gleich der Story; 60–120 s für ganze Folgen (bei Pilot-/Testszenen nur ein Hinweis)
- keine Dekodierfehler
- Lautheit −16 bis −12 LUFS, True Peak unter −1 dBTP
- keine ungeplanten Schwarzbilder
- keine Standbilder über 1 s
- keine Tonlöcher über 0,8 s außerhalb der geplanten Stille
- echte Stimme statt Testmodus
- Untertitel mit max. 4 Wörtern und lesbarer Dauer
- dazu ein Kontaktbogen mit einem Bild aus der Mitte jeder Einstellung

**Nicht automatisch prüfbar**, deshalb vor jedem Export von Hand:
- Kontrollbilder ansehen (`produce.py` erzeugt sie vor dem teuren Rendern)
- Bildausschnitt und Verdeckungen
- ob Animation und Text zur Geschichte passen

In der Pilotszene hat genau diese Sichtprüfung drei Fehler gefunden, bevor gerendert wurde: Kamera in einer Tanne, Kamera im Kopf, Kapuze verdeckt das Monster.

---

## 7. Ehrliche Grenzen dieser ersten Version

- **Rechenzeit:** Ohne GPU kostet jede Sekunde ca. 5 Minuten. Eine ganze Folge ist über Nacht möglich, aber nicht „schnell“.
- **Detailgrad:** Die Monster sind prozedural aus Grundformen gebaut. Sie wirken stimmig und unheimlich, sind aber einfacher als die fein modellierten Monster der Referenzen. Bessere Modelle gingen nur mit handmodellierten oder gekauften Assets (Lizenz prüfen) oder mit mehr Arbeitszeit pro Monster.
- **Animation:**
  - Die Figuren haben starre Teile am Skelett, keine verformbare Haut. Das passt zum Referenz-Look, schließt aber weiche Kleidung und Finger-Animation (außer beim Monster) aus.
  - Lippensynchronität gibt es nicht. Die Erzählung ist Off-Stimme, die Figuren sprechen nicht.
- **Pilotszene:** 15,3 s, kein komplettes Video. Sie zeigt alle Bausteine im Zusammenspiel: Totale, Mitfahrt, Nahaufnahme, Detail, Reveal über die Schulter, Untersicht, Reaktion, Stille vor dem Schreck, Namenskarte, Schwarzblende.

---

## 8. Ergebnis Pilotszene (20.12.2026)

- **Export:** `exports/pilot_huette.mp4`, 15,3 s, 1080×1920, 30 fps, H.264/AAC, −14,7 LUFS. QA bestanden (`renders/pilot_huette/qa/report.json`).
- **Render:** 459 Bilder mit 2 Blender-Prozessen in ca. 75 min. Nach dem Render wurde nur der Schnitt wiederholt, die Bilder blieben gleich.
- **Bei der eigenen Durchsicht gefunden und behoben:**
  - Die gelieferte Atmo-Datei ist sehr leise (−40 dB). Mit −15 dB Dämpfung war sie unhörbar, und der Reveal lag bei −36 dB, gefühlt ein Tonloch.
  - Das Kichern hat knapp 1 s Stille am Dateianfang und kam deshalb zu spät.

  Jetzt liegen alle Abschnitte bei −16 bis −19 dB, nur die geplante Stille vor dem Schreck ist leiser. Daraus folgt: **Pegel jeder SFX-Datei vor dem Einbau messen.**
- **Offene Schwächen, im Video sichtbar:**
  - Die Lider wirken in Nahaufnahmen wulstig (Kugelsegmente).
  - Die Arme des Monsters hängen beim Sprung zu starr.
  - Das Monster ist beim Reveal über die Schulter eher klein im Bild.
  - Der Untertitel liegt in den Nahaufnahmen über der Brust der Figur.

  Das sind die nächsten Verbesserungen an `character.py`, `monster.py` und den Einstellungen.
