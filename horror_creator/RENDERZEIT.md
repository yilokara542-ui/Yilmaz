# Renderzeit: Messungen und schnelle Renderstrecke (24.12.2026)

Rechner: 4 CPU-Kerne, 15 GB RAM, **keine Grafikkarte**. Alle Werte bei 1080×1920 (gerechnet 1134×2016 für die Kamerafahrt im Bild).

## 1. Alte Strecke (v2, EEVEE): wo die Zeit bleibt
EEVEE braucht eine Grafikkarte; hier rechnet die CPU sie nach. Ein Bild allein: 9,8–10,7 s. Drei Jobs parallel: 22,2 s je Bild und Job, also rund **7,4 s pro Bild**.

| Einzeln geändert | s/Bild | Wirkung |
|---|---|---|
| Ausgang (6 Samples) | 9,8–10,7 | |
| 4 Samples | 7,1 | spart, rauscht mehr |
| Schatten halbe Auflösung | 9,0 | klein |
| harte Schatten | 9,0 | klein |
| ohne Umgebungsverdeckung | 8,8 | klein |
| Nebel gröber | 9,9 | keine |

Schalter allein bringen also kaum etwas. Es musste weniger Bildfläche gerechnet werden.

## 2. Neue Strecke (`scripts/render_shots.py`, Cycles auf der CPU + Entrauscher)
1. **Kulisse einmal** in hoher Qualität (58–84 s), danach steht der Hintergrund absolut ruhig.
2. **Pro Bild nur der Ausschnitt** mit Figuren und Schatten, 5 Samples.
3. **Figuren mit 75 % Auflösung** (`quality=dict(figur=.75)`), Kulisse bleibt voll. Tiefe wird geglättet, sonst zacken Kanten.
4. **Ruhige Bewegung** (unter 12 px pro Bild): jedes zweite Bild aus Bewegungsschätzung. Schnelles wird immer echt gerechnet, die Bildrate bleibt 30.
5. **Cache pro Einstellung**: Farbe, Nebel und Ausschnitt ändern sich ohne neues Rendern (`--post`, unter 0,5 s/Bild).
6. **Entwurf** (`--draft`, halbe Größe): 0,8–2,7 s/Bild.

### Testaufnahmen
Gesamtzeit je Aufnahme inklusive Kulisse und Nachgang. „s je fertigem Bild“ ist mit den 7,4 s der alten Strecke vergleichbar.

| Aufnahme | Bilder (gerechnet) | Ausschnitt | s je gerechnetem Bild | gesamt | s je fertigem Bild |
|---|---|---|---|---|---|
| t1 Held | 110 (89) | 22 % | 4,7 | 9:00 | 4,9 |
| t2 Monster | 110 (84) | 40 % | 8,2 | 13:07 | 7,2 |
| t3 beide | 105 (72) | 84 % | 16,8 | 22:16 | 12,7 |
| t4 Kamerafahrt, alle Bilder | 105 (105) | 100 % | 9,3 | ca. 17 min | ca. 9,6 |
| t4 mit Zwischenbildern | 105 (53) | 100 % | 9,5 | 8:58 | 5,1 |
| t5 Verfolgung, Figuren 100 % | 78 (77) | 30 % | 6,1 | 9:18 | 7,2 |
| **t5 Verfolgung, Figuren 75 %** | 78 (77) | 30 % | **3,3** | **5:33** | **4,3** |

t5 ist der direkte Vergleich (gleiche Bewegung, nur Licht leicht geändert): 40 % weniger Gesamtzeit, gegenüber der alten Strecke rund 42 % weniger je Bild.
t1–t3 sind noch mit 100 % gerechnet. Hochgerechnet (nicht gemessen) landen sie mit 75 % bei etwa 3, 4,5 und 8 s je fertigem Bild.
**Schwachpunkt:** Große Figuren im ganzen Bild und echte Kamerafahrten sind nicht schneller als die alte Strecke, sehen aber deutlich hochwertiger aus.

### Einzelne Stellschrauben (Vergleich mit 40-Sample-Bild)
SSIM 1,0 = identisch, gemessen im Figurbereich.

| Bild | Einstellung | s/Bild | SSIM |
|---|---|---|---|
| t3 Bild 40 | 40 Samples, voll | 126,4 | Referenz |
| | 5 Samples, voll | 15,7 | 0,954 |
| | 5 Samples, Figuren 75 % (mit Kantenglättung) | **9,9** | 0,917 |
| | 7 Samples, Figuren 75 % | 13,3 | 0,926 |
| | 8 Samples, Figuren 60 % | 9,4 | 0,905 |
| t5 Bild 70 | 40 Samples, voll | 82,9 | Referenz |
| | 5 Samples, voll | 12,4 | 0,978 |
| | 5 Samples, Figuren 75 % | **6,7** | 0,946 |
| | 7 Samples, Figuren 75 % | 8,9 | 0,950 |
| | 8 Samples, Figuren 60 % | 6,6 | 0,932 |

Außer der Zeile „mit Kantenglättung“ sind die 75-%-/60-%-Werte vor der Kantenglättung gemessen.
Die 75-%-Figuren sind etwas weicher; im Handyformat fällt das kaum auf. Für Nahaufnahmen von Gesichtern `figur=1`.

### Zwischenbilder
Güte gegen echt gerechnete Bilder (Entwurf, nur Bewegungsbereich): 29–30 dB bei Figuren, 32–35 dB bei der Kamerafahrt.
In voller Größe waren die Zwischenbilder der Kamerafahrt etwa 6 % weicher als die echten; für die fertige Fassung deshalb `--alle`.

### Was nichts brachte
Lichter ausblenden, 1 statt 2 Lichtsprünge, Entrauscher ohne Vorfilter (schlechter, nicht schneller). Ohne Light Tree schneller, aber sichtbar schlechter (0,855).
`emission_sampling="NONE"` für leuchtende Flächen spart rund 10–15 %.

## 3. Einrichten
```bash
uv venv --python 3.11 /home/user/bvenv
uv pip install --python /home/user/bvenv/bin/python "bpy>=4.5,<4.6" pillow opencv-python-headless OpenEXR "numpy<2"
PY=/home/user/bvenv/bin/python
$PY scripts/render_shots.py stories/stiltest.py t3 --draft            # Vorschau
$PY scripts/render_shots.py stories/stiltest.py t3                    # Endqualität (t4 zusätzlich --alle)
$PY scripts/render_shots.py stories/stiltest.py t3 --still 40         # Einzelbild
python3 ui/einstieg/build_ui.py && (cd ui/einstieg && npx --yes hyperframes@0.10.46 render -o renders/ui.mp4)
python3 scripts/teststueck.py && $PY scripts/vergleich.py
```
