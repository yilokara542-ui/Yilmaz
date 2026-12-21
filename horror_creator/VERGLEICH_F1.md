# KAMMERWELT Folge 1 – Vergleich v1 → v2 (Feedback „ULTIMATE MASTER PRODUCTION PROMPT“, 21.12.2026)

Export: `exports/k3d_e01.mp4` (v2, 73,4 s, 1080×1920 nativ, 30 fps, H.264/AAC, QA bestanden).
Kontaktbogen: `renders/k3d_e01/qa/contact.jpg`. Prüfbericht: `renders/k3d_e01/qa/report.json`, Bildausschnitt: `qa/framing.json`.

## Was geändert wurde
| Bereich | v1 | v2 |
|---|---|---|
| Monsterauswahl | 3D-Laborflur mit Kammern, Kamerafahrt | **flache 2D-Spieloberfläche** (Kammerwand 4×5, HyperFrames), Licht springt nach `draw20.path` (echte Ziehung), Stopp auf K-13 |
| Ausbruch | 3D-Kammer im Flur | 2D: Zoom frontal auf K-13, drei Schläge mit Rissen, Glas springt, Monster kommt nach vorn, weißer Übergang |
| Übergang | – | 2D-Widow (schwarz, rote Sanduhr, Maske, Schleier) = gleiche Merkmale wie 3D-Widow; erstes 3D-Bild: Bunker-Notausgang, sie tritt sichtbar aus dem Tor |
| Kamera | feste Abstände, viele Nahaufnahmen, Gesichter füllten das Bild, Kameras in Bäumen | Einstellungsart `frame`: Abstand aus Bildanteil, Motive ganz im Bild und über den Untertiteln, Hindernistest (alle 6 Bilder bei Fahrten, Kamera-in-Objekt-Test); 0 Einstellungen mit Motiv > 80 % Bildhöhe |
| Einstellungsarten | meist close/wide | Rollen: establishing, medium, full-body monster, over-the-shoulder, tracking, 1× medium Sanduhr |
| Licht | sehr dunkel, Schwarzbilder | Mond 1,9, Himmel-Fill 1300, Flutlicht am Bunker, Mondstrahl auf dem Fadenbaum; QA-Helligkeit jede Sekunde |
| Orte | Laborflur, Wald, Hütte außen | Bunker-Notausgang B3 (Tor, Warnstreifen, Schild, Spind, Warnleuchte), Wald mit Pfad und Fäden, Hütte mit Einrichtung (Tisch, Lampe, Stuhl, Bett, Regal, Ofen) |
| Auflösung | 810×1440, auf 1080×1920 hochskaliert | **1080×1920 nativ** (6 EEVEE-Samples); Rechenzeit gespart, weil die Auswahl nicht mehr in 3D gerendert wird |
| Cliffhanger | 3D-Labor | 2D-Kammerwand: K-13 zerbrochen und LEER, Licht stoppt auf K-03 THE HOLLOW SISTER (echt gezogen) |
| Monster-Gedächtnis | – | `hc/world.py`, `world/k3d/` (Status, Ort, Taten, aktiv, Beziehungen, feste Referenz), Regeln R1–R4, Tests |
| QA | Technik, Ton, Untertitel | zusätzlich Helligkeit, Bildausschnitt, Nahaufnahmen-Zähler, „Auswahl = 2D“, Kontaktbogen mit Rollen |

## Geänderte Dateien
`hc/shots.py` (Kamera-Engine, Prüfbericht), `hc/env.py` (Bunker, Hütteneinrichtung, Licht), `hc/director.py` (Bericht, Bunker-Spind, `show_obj`),
`hc/world.py` (neu), `scripts/assemble.py` (2D + 3D + 2D, Atmo-Fenster), `scripts/qa.py`, `scripts/render_story.py` (`--report`, nur 3D-Bereich),
`stories/k3d_e01_gen.py` (neue Zeitachse und Einstellungen), `ui/k3d_e01/build_ui.py` (neu), `world/k3d/*`, `tests/test_world_k3d.py`.
Sprecherspur unverändert (gleicher Take, keine neue Generierung), nur neu angeordnet.

## Was noch nicht gut ist (ehrlich)
- Einstellung „Schnee fällt auf den Faden“ (ca. 34–36 s): Baumkrone bleibt sehr dunkel; der Klumpen ist sichtbar, der Ast kaum.
- Der Held ist oft von hinten zu sehen (über die Schulter / Verfolgung); Gesicht nur in wenigen halbnahen Einstellungen.
- Das Hüttenfenster ist nur auf die Wand gemalt (kein Durchblick) – deshalb zeigt die letzte 3D-Einstellung die Spinne von außen am Fenster.
- Der Bunkerhügel ist eine einfache verschneite Kugelform.
- THE HOLLOW SISTER gibt es bisher nur als 2D-Zeichnung (3D-Modell erst für Folge 2).
- Zwei Hinweise im Prüfbericht: kurz verdeckt am Ende von f12 (Held geht durch die Tür) und am Anfang von f13 (Baumspitze).
- Rendern ohne GPU: ca. 20–25 s pro 3D-Bild in 1080×1920 (3 Jobs parallel), Gesamt ca. 5 h für die 3D-Teile.
