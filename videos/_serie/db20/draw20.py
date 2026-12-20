"""Echte Zufallsziehung aus der 20/20-Datenbank: einmal pro Folge, dauerhaft gespeichert (draws20.json).

- secrets.SystemRandom: Zufall des Betriebssystems, kein fester Seed, nicht manipulierbar über den Build.
- Monster und Gegenstand werden unabhängig gezogen.
- Ein zweiter Aufruf für dieselbe Folge liefert IMMER das gespeicherte Ergebnis.
- Bereits gezogene Monster/Gegenstände sind gesperrt, bis der Pool leer ist.
- Der Auswahlweg im Video (Lichtsprünge über die Kammern) kommt aus reel_seed und endet IMMER auf dem Ergebnis.

    python3 draw20.py --episode 1
"""
import argparse
import datetime
import json
import random
import secrets
from pathlib import Path

import db20 as D

SAVE = Path(__file__).with_name("draws20.json")


def load():
    return json.loads(SAVE.read_text()) if SAVE.exists() else {"episodes": {}}


def draw(ep):
    data = load()
    key = str(ep)
    if key in data["episodes"]:
        return data["episodes"][key], False
    used_m = {e["monster"] for e in data["episodes"].values()}
    used_i = {e["item"] for e in data["episodes"].values()}
    pm = [m for m in D.M_ORDER if m not in used_m] or list(D.M_ORDER)
    pi = [i for i in D.I_ORDER if i not in used_i] or list(D.I_ORDER)
    rng = secrets.SystemRandom()
    rec = {"monster": rng.choice(pm), "item": rng.choice(pi), "reel_seed": rng.randrange(1, 2**31),
           "pool_monster": len(pm), "pool_item": len(pi),
           "zeit": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "quelle": "secrets.SystemRandom"}
    data["episodes"][key] = rec
    tmp = SAVE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    tmp.replace(SAVE)
    return rec, True


def draw_series(series, ep, monster=None, monster_quelle="Nutzer-Vorgabe", exclude=()):
    """Eigene Serie (z. B. "m07": Start mit Monster Nr. 7). Monster kann vom Nutzer festgelegt sein,
    der Gegenstand wird immer echt gezogen. Gespeichert unter data["series"][series]["episodes"][ep]."""
    data = load()
    ser = data.setdefault("series", {}).setdefault(series, {"episodes": {}})
    key = str(ep)
    if key in ser["episodes"]:
        return ser["episodes"][key], False
    used_m = {e["monster"] for e in ser["episodes"].values()}
    used_i = {e["item"] for e in ser["episodes"].values()}
    pm = [m for m in D.M_ORDER if m not in used_m and m not in exclude] or list(D.M_ORDER)
    pi = [i for i in D.I_ORDER if i not in used_i] or list(D.I_ORDER)
    rng = secrets.SystemRandom()
    if monster:
        if monster not in D.MONSTERS:
            raise SystemExit(f"unbekanntes Monster {monster}")
        mq = monster_quelle
    else:
        # [FB] durcheinander, nie die nächste Zahl: Nachbarkammern (±1) der Vorfolge sind ausgeschlossen
        prev = ser["episodes"].get(str(ep - 1))
        if prev:
            k = D.M_ORDER.index(prev["monster"])
            nb = {D.M_ORDER[j] for j in (k - 1, k + 1) if 0 <= j < len(D.M_ORDER)}
            pm = [m for m in pm if m not in nb] or pm
        monster, mq = rng.choice(pm), "secrets.SystemRandom (ohne Nachbarkammern der Vorfolge" + (
            f", ohne bereits gezeigte: {', '.join(exclude)}" if exclude else "") + ")"
    rec = {"monster": monster, "monster_quelle": mq, "item": rng.choice(pi), "reel_seed": rng.randrange(1, 2**31),
           "pool_monster": len(pm), "pool_item": len(pi),
           "zeit": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "quelle": "secrets.SystemRandom (Gegenstand)"}
    ser["episodes"][key] = rec
    tmp = SAVE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    tmp.replace(SAVE)
    return rec, True


def path(seed, target, n=20, hops=(18, 24)):
    """Lichtsprünge über die Kammern (Indizes 0..n-1), endet auf target. Abstände werden länger (Abbremsen)."""
    r = random.Random(seed)
    k = r.randint(*hops)
    seq = [target]
    cur = target
    for _ in range(k - 1):
        nxt = r.choice([j for j in range(n) if j != cur])
        seq.append(nxt)
        cur = nxt
    seq.reverse()
    if seq[-2] == target:
        seq[-2] = (target + 1) % n
    return seq


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", type=int, required=True)
    ap.add_argument("--series", help="eigene Serie, z. B. m07")
    ap.add_argument("--monster", help="festgelegtes Monster (nur mit --series)")
    ap.add_argument("--exclude", default="", help="Monster-Keys, die nicht gezogen werden dürfen (Komma), z. B. schon gezeigte")
    ap.add_argument("--monster-quelle", default="Nutzer-Vorgabe", help="warum das Monster feststeht, z. B. Cliffhanger der Vorfolge")
    a = ap.parse_args()
    rec, new = draw_series(a.series, a.episode, a.monster, a.monster_quelle, tuple(x for x in a.exclude.split(',') if x)) if a.series else draw(a.episode)
    m, i = D.MONSTERS[rec["monster"]], D.ITEMS[rec["item"]]
    print(("NEU GEZOGEN" if new else "GESPEICHERT"), f"Folge {a.episode}: {m['name']} ({m['kammer']}) + {i['name']}")
    c = D.combo(rec["monster"], rec["item"])
    print("Kombination:", c["wirkung"] if c else "keine besondere Wirkung (Grundfunktion)")
