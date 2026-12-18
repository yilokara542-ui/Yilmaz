# THE LAST NIGHT · 20 KAMMERN · Serie m07, Folge 2 „ER SPÜRT JEDEN SCHRITT“ – Produktion

Auftrag (18.12.2026): „Mache mir teil 2 der Serie“.

**Überarbeitung (v2) nach Feedback:** Pause nach „Neunzehn sind noch zu.“ zu lang; Monster nicht in Zahlenreihenfolge; „Folge 2“ am Anfang draufschreiben.
- Pause von 2,2 s auf ca. 0,75 s verkürzt: Alles ab „Das Licht springt.“ liegt 1,6 s früher (`SH` in build.py).
- Cliffhanger nicht mehr K-09 (wäre die nächste Zahl gewesen): Das Monster der Folge 3 ist echt gezogen, ohne Nachbarkammern der Vorfolge → **K-01 THE LAUGHING MAN** (Gegenstand Folge 3: SCANNER, `reel_seed` 1496367963). Die Kugel zeigt ihn, die Tafel sagt „KAMMER 1 IST OFFEN“. Den gesprochenen Satz „Kammer neun ist offen.“ habe ich aus dem Ton geschnitten, statt neu zu generieren.
- Stempel „FOLGE 2“ ab Bild 1, nach 3,5 s klein oben rechts bis zum Ende (über den beiden Karten kurz ausgeblendet).
- SUCCESS-Endkarte 1 s länger, damit die Zeile zur nächsten Kammer lesbar ist.
- K-08 in dieser Folge bleibt: Folge 1 hat „KAMMER 8 IST OFFEN“ als Cliffhanger schon gezeigt.

## Ziehung

- Monster **K-08 THE CRAWLER**: **nicht gezogen**. Es folgt aus dem Cliffhanger von Folge 1 („KAMMER 8 IST OFFEN“). Gespeichert als `monster_quelle: "Kontinuität: Cliffhanger Folge 1 (KAMMER 8 IST OFFEN)"`.
- Gegenstand **SEHERKUGEL**: echt gezogen mit `secrets.SystemRandom`, ohne die Taschenlampe aus Folge 1.
  - Befehl: `draw20.py --series m07 --monster crawler --monster-quelle "…" --episode 2`.
  - Gezogen am 2026-12-18T17:42:26Z, `reel_seed` 953949273, gespeichert in `videos/_serie/db20/draws20.json` → `series.m07.episodes.2`.
  - Neu in `draw20.py`: Parameter `--monster-quelle`.
- `build.py` bricht ab, wenn `episode.json` nicht CRAWLER + SEHERKUGEL ist.

## Geschichte (Drehbuch: `DREHBUCH.md`)

1. **Kammerwand.** K-07 aus Folge 1 ist zerbrochen (Risse, Loch, „LEER“, rote LED, roter Rahmenblitz bei „leer“). Scroll, Stopp auf K-08.
2. **Ausbruch.** Der Crawler zerschlägt das Glas. Name, Nahaufnahme mit Mandibeln, er taucht in den Boden ab, Ringe laufen nach außen. Info-Karte.
3. **SEHERKUGEL.** Laborkiste im Wald, der Deckel öffnet sich, Karte mit 2 Ladungen.
4. **Vision 1.** Hand auf der Kugel. In der Kugel rennt der Held, der Boden bricht auf. Glas knackt, Blitz, Ladung 1 im HUD erlischt.
5. **Unter dir.** Querschnitt durch den Boden: der Crawler kriecht unter dem Helden durch.
6. **Hinweis.** Schuhe am Weg und der Zettel „ER IST BLIND. GEH LEISE.“
7. **Entscheidung.** Hütte in der Ferne, Ringe kommen näher. A RENNEN · ZUR HÜTTE / B SCHUHE AUS · UND LEISE GEHEN, Countdown.
8. **Ende B (leise) = SUCCESS:** barfuß weiter, die Schuhe bleiben liegen. Der Crawler bricht neben ihm auf, die Fühler tasten an seinem Gesicht vorbei, er versinkt. Die Kugel leuchtet ein letztes Mal (Ladung 2): THE LAUGHING MAN kippt den Kopf. Tafel „KAMMER 1 IST OFFEN · K-01 · THE LAUGHING MAN“.
9. **Ende A (rennen) = FAILED:** Ringe bei jedem Schritt, der Crawler bricht unter ihm hervor, Blitz, schwarz. Warum-Zeile: „DU BIST GERANNT. ER SPÜRT JEDEN SCHRITT IM BODEN. DIE KUGEL HATTE ES DIR GEZEIGT.“
10. **Akte K-08 und Abstimmung** „WÄRST DU GERANNT?“, „18 KAMMERN SIND NOCH ZU“.

## Technik

- `build.py` (HyperFrames 0.10.46, Bausteine `_serie/kit.py`, `kammern.py`, `beasts.py`, `relics.py`). `python3 build.py episode.json --mix` baut SUCCESS, `episode_B.json` baut FAILED.
- **Stimme:** ElevenLabs eleven_v4, Viktor (`UWIS1FSyElVr3TaO2JYD`), **eine** Generierung (463 Credits), 60,45 s. Datei `assets/vo_m07e2.mp3`, Wortzeiten `assets/words_m07e2.json` (eleven_scribe_v1, 156 Wörter).
- **Ton:** `mix.py`. Neue synthetische Klänge: `orb` (Kugel), `skitter`/`skitter_soft` (Klicken unter der Erde), `thud_soft`, `glass`, `rustle_soft`. Atmo: Labor bis zum Ausbruch, danach Wald.
- **Neue Bausteine in build.py:** `crawler_rise`/`sink_anim` (der Crawler bricht aus dem Boden, mit Riss und Erdbrocken), `ripple` (Bodenringe), `big_orb` (Seherkugel mit Vision im Inneren, Glasrissen, Halo), `shoes`, `soil` (Querschnitt).
- **Barfuß:** Die Schuhe der Figur bekommen eine Klasse und werden zur richtigen Zeit hautfarben umgefärbt (`attr fill`). Es gibt keine eigene Barfuß-Zeichnung.

## Bei der Prüfung gefunden und behoben (vor dem Render)

- Ton fehlte im ersten Check-Build: `--mix` gesetzt.
- Das HUD lag über der Gegenstandskarte: Das HUD beginnt jetzt erst mit der Vision.
- Der Ortstext lief aus dem Kasten: gekürzt auf „WALD · ZUR HÜTTE“.
- Der abtauchende Crawler war unter dem Boden zu sehen: Er blendet jetzt aus.
- Die Hand an der Kugel war unsichtbar bzw. nur ein schwarzer Strich: neu platziert, Ärmel sichtbar.
- Schuhe vom Zettel und den Untertiteln verdeckt: Hinweis-Szene neu aufgeteilt (Kamera fährt vom Zettel auf die Schuhe).
- Kopf der Puppe abgeschnitten, Tafel über dem Untertitel: verschoben. Die Tafel lag danach über dem HUD: Das HUD blendet bei „Kammer neun“ aus.
- **Rennender Held lief aus dem Bild:** `K.walk` bewegt die Figur schon, ein zweiter Tween auf der Hülle verdoppelte den Weg. Zweiten Tween entfernt.
- **Barfuß-Gehen ohne Beinbewegung:** Die Barfuß-Fassung war eine zweite Kopie mit denselben IDs, GSAP bewegte nur die versteckte. Jetzt eine Figur, umgefärbt.

## Ehrliche Abweichungen

- **Monster nicht gezogen:** Es kommt aus der Kontinuität. Die Kammerwand-Auswahl endet absichtlich auf K-08. Nur der Gegenstand ist gezogen.
- **Kein neuer Hinweis auf die Vergangenheit des Helden** in dieser Folge (die Regel verlangt genau einen pro Folge). Der Sprechertext war schon generiert; eine zweite Generierung wollte ich nicht verbrauchen, und ein Hinweis nur im Bild hätte neben Kugel und Zettel nicht klar gewirkt. In Folge 3 nachholen.
- **Geräusche der Kugel und des Klickens** sind synthetisch erzeugt, keine Aufnahmen.
- **Barfuß** nur durch Umfärben der Schuhe in Hautfarbe gezeigt, keine eigens gezeichneten Füße.

## QA

| Prüfung | SUCCESS (leise) | FAILED (rennen) |
|---|---|---|
| Länge | 69,30 s (v1: 69,90) | 61,67 s (v1: 63,27) |
| Bild | 1080×1920, 30 fps | 1080×1920, 30 fps |
| Lautheit (Mittel/Spitze) | −17,9 / −2,6 dB | −17,9 / −2,6 dB |
| Stille > 0,8 s (−45 dB) | 0 | 0 |
| `hyperframes check` | bestanden | bestanden |

v2 am fertigen MP4 angesehen: Stempel FOLGE 2 (0–3,5 s groß, danach oben rechts, über Monster- und Kugelkarte ausgeblendet), Pause nach „noch zu.“ kurz, Laughing Man in der Kugel, Endkarte „KAMMER 1 IST OFFEN.“ lesbar. v1: Kammerwand mit leerer K-07, Ausbruch K-08, Kiste, Vision, Zettel (Text erscheint Wort für Wort), Entscheidung mit Countdown, Barfuß-Gang, Fühler am Gesicht, Puppe mit Tafel, Renn-Ende mit Ringen und Ausbruch, FAILED-Karte, Abstimmung.
Kleiner Rest: In der Zettel-Szene liegen die Untertitel knapp über den Schuhen; die Schuhe bleiben erkennbar.
