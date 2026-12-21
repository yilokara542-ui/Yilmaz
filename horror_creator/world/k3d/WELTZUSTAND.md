# KAMMERWELT 3D (k3d) – Weltzustand

Automatisch erzeugt von `hc/world.py`. Nicht von Hand ändern.

| Kammer | Monster | Status | Letzter Ort | Aktiv |
|---|---|---|---|---|
| K-01 | THE LAUGHING MAN | in_kammer | Labor, K-01 | nein |
| K-02 | THE TALL ONE | in_kammer | Labor, K-02 | nein |
| K-03 | THE HOLLOW SISTER | in_kammer | Labor, K-03 | nein |
| K-04 | THE BROKEN MASCOT | in_kammer | Labor, K-04 | nein |
| K-05 | THE ABOMINATION | in_kammer | Labor, K-05 | nein |
| K-06 | THE NIGHTMARE | in_kammer | Labor, K-06 | nein |
| K-07 | THE WEEPING GIRL | in_kammer | Labor, K-07 | nein |
| K-08 | THE CRAWLER | in_kammer | Labor, K-08 | nein |
| K-09 | THE PORCELAIN DOLL | in_kammer | Labor, K-09 | nein |
| K-10 | THE MIMIC | in_kammer | Labor, K-10 | nein |
| K-11 | THE HOLLOW DEER | in_kammer | Labor, K-11 | nein |
| K-12 | THE DROWNED | in_kammer | Labor, K-12 | nein |
| K-13 | THE WIDOW | frei | Hütte am Waldrand (draußen, vor dem Fenster) | ja |
| K-14 | THE SCARECROW | in_kammer | Labor, K-14 | nein |
| K-15 | THE HORNED KING | in_kammer | Labor, K-15 | nein |
| K-16 | THE DOCTOR | in_kammer | Labor, K-16 | nein |
| K-17 | THE MACHINE | in_kammer | Labor, K-17 | nein |
| K-18 | THE GRINNER | in_kammer | Labor, K-18 | nein |
| K-19 | THE RAVEN | in_kammer | Labor, K-19 | nein |
| K-20 | THE FORGOTTEN | in_kammer | Labor, K-20 | nein |

## Freie Monster

### THE WIDOW (K-13)
- Fähigkeit: Spannt unsichtbare Fäden. Jede Berührung meldet ihr, wo du bist.
- Bewegung: lange Pausen, dann eine schnelle Kaskade aller Beine; seilt sich lautlos ab
- Letzter bekannter Ort: Hütte am Waldrand (draußen, vor dem Fenster)
- Taten:
  - F1: spannt Fäden zwischen allen Bäumen; jede Berührung verrät die Position
  - F1: rast zu einem Faden, auf den Schnee fällt (Beweis der Regel)
  - F1: hängt über dem Helden, fällt nach dem Zeitstopp auf die Stelle, an der er stand
  - F1: zupft am Faden vor dem Fenster der Hütte – weiß, wo er ist
- Referenz (fest): {"modell": "hc/widow.py (Widow, scale 0.85)", "groesse_m": "Körper 1,0 m hoch, Beinspanne ca. 2,6 m", "merkmale": "glänzend schwarzer Körper, rote Sanduhr auf dem Hinterleib, blasse Frauenmaske mit roten Pupillen, Spitzenschleier", "farben": ["#050505", "#d0101a", "#efe8e0"], "2d": "videos/_serie/beasts.py widow (gleiche Merkmale)"}

## Inventar

- hourglass: verbraucht (einmal umgedreht, Sand durchgelaufen)

## Referenz Hauptfigur

- {"modell": "hc/character.py Preset 'outcast'", "groesse_m": 1.85, "kleidung": "dunkelrote Kapuzenjacke, schwarze Hose", "kopf": "runder blasser Kopf, große Augen, Kapuze auf", "farben": ["#7c1820", "#111111", "#e8dfd4"]}
