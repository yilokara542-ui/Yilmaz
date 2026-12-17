"""THE LAST NIGHT – 03:17 AM: ECHTE Zufallsauswahl von Monster und Gegenstand (einmal pro Folge, dauerhaft gespeichert).

- Pool = die GESAMTE Datenbank (database.MONSTERS / database.ITEMS), dynamisch: neue Einträge sind automatisch dabei.
- Zufall = secrets.SystemRandom (Zufall des Betriebssystems, nicht vorhersagbar, kein fester Seed).
- Monster und Gegenstand werden UNABHÄNGIG gezogen: der Gegenstand wird nie passend zum Monster ausgesucht.
  story.item_role() gibt ihm danach eine sinnvolle Rolle in der Handlung.
- Einmal pro Folge: das Ergebnis steht in save/draws.json. Ein zweiter Aufruf für dieselbe Folge liefert IMMER das
  gespeicherte Ergebnis (kein Neuberechnen, kein anderes Ergebnis nach Neuladen/Neubauen).
- Keine unnötigen Wiederholungen: was in früheren Folgen gezogen wurde, ist gesperrt, bis der Pool leer ist;
  danach ist nur das Ergebnis der direkten Vorfolge gesperrt.
- Das Roulette im Video (reel) wird aus dem gespeicherten reel_seed gebaut und endet IMMER auf dem gezogenen Eintrag.

    python3 draw.py --episode 2 [--state ../../<folge>/episode.json]
"""
import datetime
import json
import os
import random
import secrets
from pathlib import Path

try:
    from . import database as D
    from . import story as ST
except ImportError:
    import database as D
    import story as ST

DRAWS = Path(__file__).with_name("save") / "draws.json"
KINDS = ("monster", "item")


def pool(kind):
    """alle wählbaren Einträge, sortiert nach ID – dynamisch aus der Datenbank"""
    src = D.MONSTERS if kind == "monster" else D.ITEMS
    return sorted(src, key=lambda k: D._id_num(src[k]) if kind == "monster" else src[k]["id"])


def load(path=DRAWS):
    p = Path(path)
    return json.loads(p.read_text()) if p.exists() else {"draws": {}}


def _save(data, path=DRAWS):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    os.replace(tmp, p)                      # atomar: nie eine halb geschriebene Datei


def candidates(kind, ep, data):
    """Pool ohne Wiederholungen aus früheren Folgen (solange Alternativen da sind)"""
    allk = pool(kind)
    used = {d[kind] for e, d in data["draws"].items() if int(e) < ep}
    c = [k for k in allk if k not in used]
    if not c:
        prev = data["draws"].get(str(ep - 1), {}).get(kind)
        c = [k for k in allk if k != prev]
    return c


def draw(ep, path=DRAWS, rng=None):
    """zieht Monster UND Gegenstand der Folge – oder gibt das bereits gespeicherte Ergebnis zurück"""
    data = load(path)
    if str(ep) in data["draws"]:
        return data["draws"][str(ep)]
    rng = rng or secrets.SystemRandom()
    cm, ci = candidates("monster", ep, data), candidates("item", ep, data)
    entry = dict(episode=ep, monster=rng.choice(cm), item=rng.choice(ci), reel_seed=rng.randrange(1, 2 ** 31),
                 method="secrets.SystemRandom", pool=dict(monster=len(pool("monster")), item=len(pool("item"))),
                 candidates=dict(monster=len(cm), item=len(ci)),
                 drawn_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"))
    data["draws"][str(ep)] = entry
    _save(data, path)
    return entry


def register_existing(ep, monster, item, reason, reel_seed=317, path=DRAWS):
    """für eine Folge, deren Monster/Gegenstand schon VOR dem Zufallssystem feststand (Folge 1) – ehrlich markiert"""
    data = load(path)
    old = data["draws"].get(str(ep))
    if old:
        if (old["monster"], old["item"]) != (monster, item):
            raise ValueError(f"Folge {ep} hat bereits {old['monster']} + {old['item']}")
        return old
    entry = dict(episode=ep, monster=monster, item=item, reel_seed=reel_seed, method="festgelegt", reason=reason,
                 pool=dict(monster=len(pool("monster")), item=len(pool("item"))))
    data["draws"][str(ep)] = entry
    _save(data, path)
    return entry


def state_for(ep, path=DRAWS, decisions=None):
    """Episoden-Zustand aus der Ziehung: die Geschichte nutzt EXAKT das gezogene Monster und den gezogenen Gegenstand"""
    e = draw(ep, path)
    st = ST.EpisodeState(ep)
    st.choose_monster(e["monster"])
    st.choose_item(e["item"])
    for k, v in (decisions or {}).items():
        st.decide(k, v)
    return st


def check_state(st, path=DRAWS):
    """build.py ruft das auf: episode.json muss zur gespeicherten Ziehung passen"""
    e = load(path)["draws"].get(str(st.episode))
    if e is None:
        raise RuntimeError(f"Folge {st.episode} wurde noch nicht gezogen (python3 draw.py --episode {st.episode}).")
    if (e["monster"], e["item"]) != (st.monster, st.item):
        raise RuntimeError(f"episode.json ({st.monster} + {st.item}) passt nicht zur Ziehung ({e['monster']} + {e['item']}).")
    return e


def reel(kind, entry, loops=3):
    """Reihenfolge der Karten im Roulette: alle Einträge der Datenbank, mehrfach gemischt, letzte Karte = Ergebnis.
    Deterministisch aus reel_seed (das Video sieht bei jedem Neubau gleich aus)."""
    allk = pool(kind)
    r = random.Random(entry["reel_seed"] * 2 + (0 if kind == "monster" else 1))
    seq = []
    for _ in range(loops):
        o = allk[:]
        r.shuffle(o)
        if seq and o[0] == seq[-1]:
            o.append(o.pop(0))
        seq += o
    last = allk[:]
    r.shuffle(last)
    res = entry[kind]
    last.remove(res)
    seq += last[: max(4, len(last) // 3)] + [res]
    return seq


if __name__ == "__main__":
    import sys
    a = sys.argv
    ep = int(a[a.index("--episode") + 1])
    e = draw(ep)
    print(json.dumps(e, ensure_ascii=False, indent=1))
    if "--state" in a:
        p = Path(a[a.index("--state") + 1])
        if p.exists():
            st = ST.EpisodeState.load(p)
            check_state(st)
            print("episode.json passt zur Ziehung:", p)
        else:
            state_for(ep).save(p)
            print("geschrieben:", p)
