"""Erzeugt DATENBANK-20.md aus den JSON-Dateien."""
import db20 as D

o = ["# THE LAST NIGHT – 20 KAMMERN: Monster, Gegenstände, Kombinationen", "",
     "Feste Datenbank (Auftrag 18.12.2026). Quelle: `monsters.json`, `items.json`, `combos.json` (aus `combos_src.py`).",
     "Zeichnungen: `../beasts.py` (Monster), `../relics.py` (Gegenstände). Designbogen: `DESIGNBOGEN-MONSTER.png`, `DESIGNBOGEN-ITEMS.png`.",
     "Prüfung: `python3 -m unittest test_db20`. Ziehung: `python3 draw20.py --episode N` (gespeichert in `draws20.json`).", "",
     "**Urheberrecht:** Die genannten Filme und Spiele dienen nur als Archetyp-Inspiration. Jede Figur hat im Feld *Abgrenzung* festgehalten, welche Erkennungsmerkmale bewusst fehlen.", "",
     "## Übersicht", "", "| Kammer | Monster | Bedrohung | Fähigkeit | Schwäche | starke Gegenstände |", "|---|---|---|---|---|---|"]
for k in D.M_ORDER:
    m = D.MONSTERS[k]
    st = ", ".join(D.ITEMS[c["item"]]["name"] for c in D.COMBOS if c["monster"] == k and c["wirkung"] == "stark")
    o.append(f'| {m["kammer"]} | **{m["name"]}** | {"▲" * m["bedrohung"]} | {m["faehigkeit"]} | {m["schwaeche"]} | {st} |')
o += ["", "## Phase 1: Steckbriefe der Monster", ""]
lab = [("archetyp", "Archetyp"), ("aussehen", "Erscheinungsbild"), ("groesse", "Größe und Proportionen"), ("palette", "Farbpalette"),
       ("merkmale", "Besondere Merkmale"), ("bewegung", "Bewegung"), ("persoenlichkeit", "Persönlichkeit"), ("faehigkeit", "Fähigkeit"),
       ("schwaeche", "Schwäche"), ("bedrohung", "Bedrohung (1–5)"), ("sound", "Sounddesign"), ("animation", "Animation"), ("abgrenzung", "Abgrenzung")]
for k in D.M_ORDER:
    m = D.MONSTERS[k]
    o += [f'### {m["kammer"]} · {m["name"]}', ""]
    for f, l in lab:
        v = m[f]
        v = ", ".join(v) if isinstance(v, list) else v
        o.append(f"- **{l}:** {v}")
    o.append("")
o += ["## Phase 2: Gegenstände", ""]
ilab = [("kategorie", "Kategorie"), ("design", "Design"), ("funktion", "Funktion"), ("animation", "Animation"), ("aktivierung", "Aktivierung"),
        ("sound", "Sound"), ("grenzen", "Grenzen"), ("inventar", "Im Inventar"), ("szenario", "Anwendung"), ("ladungen", "Ladungen (0 = unbegrenzt)")]
for k in D.I_ORDER:
    i = D.ITEMS[k]
    o += [f'### ITEM {i["nr"]:02d} · {i["name"]}', ""] + [f"- **{l}:** {i[f]}" for f, l in ilab] + [""]
o += ["## Phase 3: Kombinationen", "", "Nicht aufgeführt = der Gegenstand hat nur seine Grundfunktion. Jedes Monster hat mindestens einen starken und einen nutzlosen Gegenstand, keines mehr als 5 hilfreiche.", ""]
for k in D.M_ORDER:
    o += [f'### {D.MONSTERS[k]["name"]}', "", "| Gegenstand | Wirkung | Wie | Grenze |", "|---|---|---|---|"]
    for c in sorted((c for c in D.COMBOS if c["monster"] == k), key=lambda c: D.WIRKUNG.index(c["wirkung"])):
        o.append(f'| {D.ITEMS[c["item"]]["name"]} | {c["wirkung"]} | {c["wie"]} | {c["grenze"]} |')
    o.append("")
open("DATENBANK-20.md", "w").write("\n".join(o))
print(len(o))
