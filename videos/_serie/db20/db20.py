"""THE LAST NIGHT – feste Datenbank: 20 Monster, 20 Gegenstände, Kombinationen (Auftrag 18.12.2026).

    monsters.json  20 Steckbriefe (12 Pflichtfelder + Abgrenzung zu bekannten Figuren)
    items.json     20 Gegenstände (8 Pflichtfelder + Kategorie, Ladungen)
    combos.json    Monster-Gegenstand-Kombinationen (stark / teilweise / nutzlos), erzeugt aus combos_src.py
Zeichnungen: ../beasts.py (Monster) und ../relics.py (Gegenstände), gleiche IDs.
validate() prüft alle Regeln; test_db20.py ruft sie auf.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
MONSTERS = json.loads((HERE / "monsters.json").read_text())["monsters"]
ITEMS = json.loads((HERE / "items.json").read_text())["items"]
COMBOS = json.loads((HERE / "combos.json").read_text())["combos"]

M_FIELDS = ["name", "aussehen", "groesse", "palette", "merkmale", "bewegung", "persoenlichkeit",
            "faehigkeit", "schwaeche", "bedrohung", "sound", "animation"]
I_FIELDS = ["design", "funktion", "animation", "aktivierung", "sound", "grenzen", "inventar", "szenario"]
WIRKUNG = ("stark", "teilweise", "nutzlos")

M_ORDER = sorted(MONSTERS, key=lambda k: MONSTERS[k]["nr"])
I_ORDER = sorted(ITEMS, key=lambda k: ITEMS[k]["nr"])


def combo(m, i):
    for c in COMBOS:
        if c["monster"] == m and c["item"] == i:
            return c
    return None


def helps(m):
    """Gegenstände, die gegen Monster m wirken (stark zuerst)"""
    cs = [c for c in COMBOS if c["monster"] == m and c["wirkung"] != "nutzlos"]
    return sorted(cs, key=lambda c: WIRKUNG.index(c["wirkung"]))


def validate():
    err = []
    if len(MONSTERS) != 20 or len(ITEMS) != 20:
        err.append(f"genau 20/20 verlangt: {len(MONSTERS)}/{len(ITEMS)}")
    if sorted(m["nr"] for m in MONSTERS.values()) != list(range(1, 21)):
        err.append("Monster-Nummern 1-20 lückenlos")
    if sorted(i["nr"] for i in ITEMS.values()) != list(range(1, 21)):
        err.append("Item-Nummern 1-20 lückenlos")
    for k, m in MONSTERS.items():
        for f in M_FIELDS:
            if not m.get(f):
                err.append(f"{k}: Feld {f} fehlt")
        if not 1 <= m.get("bedrohung", 0) <= 5:
            err.append(f"{k}: Bedrohung 1-5")
        if not any(c["monster"] == k and c["wirkung"] == "stark" for c in COMBOS):
            err.append(f"{k}: kein starker Gegenstand (unlösbar)")
        if len(helps(k)) > 5:
            err.append(f"{k}: zu viele hilfreiche Gegenstände (zu leicht)")
        if not any(c["monster"] == k and c["wirkung"] == "nutzlos" for c in COMBOS) and len(helps(k)) > 3:
            err.append(f"{k}: braucht mindestens einen nutzlosen Gegenstand")
    for k, i in ITEMS.items():
        for f in I_FIELDS:
            if not i.get(f):
                err.append(f"{k}: Feld {f} fehlt")
        if sum(1 for c in COMBOS if c["item"] == k and c["wirkung"] != "nutzlos") < 2:
            err.append(f"{k}: wirkt gegen weniger als 2 Monster")
    for field, src in (("faehigkeit", MONSTERS), ("schwaeche", MONSTERS), ("funktion", ITEMS)):
        vals = [v[field] for v in src.values()]
        if len(set(vals)) != len(vals):
            err.append(f"doppelte {field}")
    for c in COMBOS:
        if c["monster"] not in MONSTERS or c["item"] not in ITEMS or c["wirkung"] not in WIRKUNG:
            err.append(f"ungültige Kombination {c}")
    pairs = [(c["monster"], c["item"]) for c in COMBOS]
    if len(set(pairs)) != len(pairs):
        err.append("doppelte Kombination")
    return err


if __name__ == "__main__":
    e = validate()
    print("\n".join(e) or "DB20 OK")
