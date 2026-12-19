"""KAMMERWELT – fortlaufende Monsterwelt (persistenter Weltzustand).

Der Zustand der Welt wird NIE von Hand gepflegt, sondern aus den Folgen-Dateien
in `episodes/` neu aufgebaut (Ereignis-Liste, Reihenfolge = Folgen-Nummer).
So kann kein Monster „vergessen“ werden und kein Gegenstand aus dem Nichts kommen.

Regeln (aus dem Auftrag „ULTIMATE HORROR UNIVERSE“, 19.12.2026):
  R1  Ein ausgebrochenes Monster bleibt AKTIV, bis eine Folge ausdrücklich
      `capture` / `vanish` / `defeat` mit einer gezeigten Begründung enthält.
  R2  Pro Folge bricht höchstens EIN neues Monster aus (Ziehung aus draws20.json).
  R3  Ab Folge 3 muss jede Folge mindestens ein bereits bekanntes, aktives Monster
      sinnvoll einbauen und mindestens eine Szene mit zwei Monstern enthalten.
  R4  Der Held bewegt sich nur entlang der Weltkarte (LOCATIONS/PATHS).
  R5  Gegenstände: nur was im Inventar ist, kann benutzt werden; Ladungen sinken;
      verlorene oder verbrauchte Gegenstände kommen nicht zurück.
  R6  Kanon ist das Überlebens-Ende einer Folge; das andere Ende ist ein
      „Was wäre wenn“ und ändert den Weltzustand nicht.

Aufruf:
  python3 world.py                 # prüft alle Folgen, schreibt WELTZUSTAND.md
  python3 world.py --until 2       # Zustand nach Folge 2 (vor Folge 3)
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB20 = os.path.join(HERE, "..", "db20")

# ------------------------------------------------------------------ Weltkarte
# id: (Name, Beschreibung)
LOCATIONS = {
    "labor":       ("Das Labor", "Kammerwand mit 20 Kammern unter dem Wald. Um 03:17 wählt das System."),
    "notausgang":  ("Notausgang", "Stahltür am Waldhang, einziger Weg aus dem Labor nach oben."),
    "wald":        ("Der Wald", "Dichter Nadelwald über dem Labor. Hier begann Folge 1."),
    "lichtung":    ("Lichtung mit Laborkiste", "Abgeworfene Laborkisten, hier lag die Seherkugel."),
    "huette":      ("Die Hütte", "Alte Außenstation des Labors, 50 m von der Lichtung. Regal mit Laborgerät."),
    "waldstrasse": ("Die Waldstraße", "Schmale Asphaltstraße durch den Wald, verlassenes Auto, Warnschild."),
    "dorf":        ("Das verlassene Dorf", "Zwölf Häuser, eine Kirche, alle Fenster dunkel. Evakuiert um 03:17."),
    "tankstelle":  ("Die alte Tankstelle", "Am Dorfausgang. Kühlraum, Werkstatt, ein altes Foto an der Kasse."),
    "schule":      ("Die verlassene Schule", "Hinter dem Dorf. Turnhalle mit Feldbetten: hier wurde evakuiert."),
    "stadt":       ("Die alte Stadt", "Hinter dem Pass. Ampeln blinken gelb, kein Mensch."),
    "krankenhaus": ("Das Krankenhaus", "Am Stadtrand. Ein Flügel trägt das Laborlogo."),
    "tunnel":      ("Das Tunnelsystem", "Versorgungstunnel zwischen Labor, Krankenhaus und Forschungszentrum."),
    "zentrum":     ("Das Forschungszentrum", "Die Zentrale. Hier wird entschieden, welche Kammer sich öffnet."),
}
PATHS = [
    ("labor", "notausgang"), ("notausgang", "wald"), ("wald", "lichtung"), ("lichtung", "huette"),
    ("huette", "waldstrasse"), ("wald", "waldstrasse"), ("waldstrasse", "dorf"), ("dorf", "tankstelle"),
    ("dorf", "schule"), ("tankstelle", "stadt"), ("stadt", "krankenhaus"),
    ("labor", "tunnel"), ("tunnel", "krankenhaus"), ("tunnel", "zentrum"), ("schule", "tunnel"),
]
LOC_STATES = ("intakt", "beschädigt", "zerstört", "unbekannt")
MON_STATES = ("in_kammer", "aktiv", "gefangen", "verschwunden", "besiegt", "unbekannt")
ITEM_STATES = ("im_besitz", "verbraucht", "verloren")


def neighbours(loc):
    return sorted({b for a, b in PATHS if a == loc} | {a for a, b in PATHS if b == loc})


class ContinuityError(Exception):
    pass


def _db():
    mons = json.load(open(os.path.join(DB20, "monsters.json")))["monsters"]
    items = json.load(open(os.path.join(DB20, "items.json")))["items"]
    return mons, items


def _draws():
    return json.load(open(os.path.join(DB20, "draws20.json")))


# ------------------------------------------------------------------ Zustand
def empty_world(series="m07"):
    mons, _ = _db()
    return {
        "series": series,
        "episode": 0,
        "monsters": {k: {"name": v["name"], "kammer": v["kammer"], "status": "in_kammer",
                         "escaped_in": None, "last_seen": None, "known": [], "history": []}
                     for k, v in mons.items()},
        "locations": {k: {"name": n, "state": "intakt", "visited": [], "notes": []}
                      for k, (n, _) in LOCATIONS.items()},
        "hero": {"location": "labor", "condition": [], "inventory": {}, "scanned": [],
                 "past_clues": [], "experienced": []},
        "events": [],
        "secrets": [],
        "open_questions": [],
    }


def _need(cond, msg):
    if not cond:
        raise ContinuityError(msg)


def apply_episode(w, ep):
    """Wendet eine Folgen-Datei an. Prüft dabei alle Regeln (wirft ContinuityError)."""
    mons, items = _db()
    w = copy.deepcopy(w)
    n = ep["episode"]
    _need(n == w["episode"] + 1, f"Folge {n} folgt nicht auf Folge {w['episode']}")
    escapes, scenes_multi, known_used = 0, False, set()
    active_before = {k for k, m in w["monsters"].items() if m["status"] == "aktiv"}
    hero = w["hero"]
    if n == 1:
        hero["location"] = ep.get("start", "labor")
    for loc in [hero["location"]]:
        if n not in w["locations"][loc]["visited"]:
            w["locations"][loc]["visited"].append(n)

    def mon(mid):
        _need(mid in w["monsters"], f"F{n}: unbekanntes Monster {mid}")
        return w["monsters"][mid]

    def loc_ok(lid):
        _need(lid in LOCATIONS, f"F{n}: unbekannter Ort {lid}")

    for i, op in enumerate(ep["events"]):
        t = op["op"]
        where = f"F{n} Ereignis {i + 1} ({t})"
        if t == "escape":
            m = mon(op["monster"])
            _need(m["status"] == "in_kammer", f"{where}: {op['monster']} ist nicht in seiner Kammer")
            escapes += 1
            _need(escapes <= 1, f"{where}: mehr als ein Ausbruch in einer Folge (R2)")
            m.update(status="aktiv", escaped_in=n)
            loc_ok(op.get("location", "labor"))
            m["last_seen"] = {"episode": n, "location": op.get("location", "labor"), "what": op["text"]}
            m["history"].append({"episode": n, "event": op["text"]})
        elif t == "appear":
            m = mon(op["monster"])
            _need(m["status"] == "aktiv", f"{where}: {op['monster']} ist nicht aktiv ({m['status']})")
            loc_ok(op["location"])
            m["last_seen"] = {"episode": n, "location": op["location"], "what": op["text"]}
            m["history"].append({"episode": n, "event": op["text"]})
            if op["monster"] in active_before:
                known_used.add(op["monster"])
        elif t == "scene":
            for mid in op["monsters"]:
                _need(mon(mid)["status"] == "aktiv", f"{where}: {mid} ist in der Szene, aber nicht aktiv")
                if mid in active_before:
                    known_used.add(mid)
            loc_ok(op["location"])
            if len(op["monsters"]) >= 2:
                scenes_multi = True
            w["events"].append({"episode": n, "text": op["text"]})
        elif t in ("capture", "vanish", "defeat"):
            m = mon(op["monster"])
            _need(m["status"] == "aktiv", f"{where}: {op['monster']} ist nicht aktiv")
            _need(op.get("gezeigt", "").strip() != "", f"{where}: ohne gezeigte Begründung verboten (R1)")
            m["status"] = {"capture": "gefangen", "vanish": "verschwunden", "defeat": "besiegt"}[t]
            m["history"].append({"episode": n, "event": op["gezeigt"]})
        elif t == "learn":
            m = mon(op["monster"])
            if op["fact"] not in m["known"]:
                m["known"].append(op["fact"])
        elif t == "move":
            _need(op["to"] in neighbours(hero["location"]),
                  f"{where}: kein Weg von {hero['location']} nach {op['to']} (R4)")
            hero["location"] = op["to"]
            if n not in w["locations"][op["to"]]["visited"]:
                w["locations"][op["to"]]["visited"].append(n)
        elif t == "item_gain":
            _need(op["item"] in items, f"{where}: Gegenstand {op['item']} gibt es nicht")
            _need(op["item"] not in hero["inventory"], f"{where}: {op['item']} war schon einmal im Inventar")
            hero["inventory"][op["item"]] = {"name": items[op["item"]]["name"], "status": "im_besitz",
                                             "charges": op.get("charges", items[op["item"]]["ladungen"]),
                                             "since": n, "log": [f"F{n}: {op['text']}"]}
        elif t == "item_use":
            it = hero["inventory"].get(op["item"])
            _need(it is not None, f"{where}: {op['item']} ist nicht im Inventar (R5)")
            _need(it["status"] == "im_besitz", f"{where}: {op['item']} ist {it['status']} (R5)")
            if op.get("cost", 1):
                _need(it["charges"] >= op.get("cost", 1), f"{where}: {op['item']} hat keine Ladung mehr (R5)")
                it["charges"] -= op.get("cost", 1)
            if op["item"] == "scanner":
                _need(op.get("target") not in hero["scanned"], f"{where}: Scanner nur einmal pro Kreatur")
                hero["scanned"].append(op["target"])
            it["log"].append(f"F{n}: {op['text']}")
            if it["charges"] == 0 and op.get("empty_is_spent", True) and items[op["item"]]["ladungen"] > 0:
                it["status"] = "verbraucht"
        elif t == "item_lose":
            it = hero["inventory"].get(op["item"])
            _need(it is not None and it["status"] == "im_besitz", f"{where}: {op['item']} nicht im Besitz")
            it["status"] = "verloren"
            it["log"].append(f"F{n}: {op['text']}")
        elif t == "condition":
            if op.get("remove"):
                _need(op["remove"] in hero["condition"], f"{where}: Zustand {op['remove']} gab es nicht")
                hero["condition"].remove(op["remove"])
            if op.get("add"):
                hero["condition"].append(op["add"])
        elif t == "location":
            loc_ok(op["location"])
            _need(op["state"] in LOC_STATES, f"{where}: unbekannter Ortszustand")
            w["locations"][op["location"]]["state"] = op["state"]
            w["locations"][op["location"]]["notes"].append(f"F{n}: {op['text']}")
        elif t == "clue":
            hero["past_clues"].append({"episode": n, "text": op["text"]})
        elif t == "secret":
            w["secrets"].append({"episode": n, "text": op["text"]})
        elif t == "question":
            w["open_questions"].append({"episode": n, "text": op["text"]})
        elif t == "answer":
            qs = [q for q in w["open_questions"] if q["text"] == op["question"]]
            _need(qs, f"{where}: offene Frage nicht gefunden")
            w["open_questions"].remove(qs[0])
        elif t == "event":
            w["events"].append({"episode": n, "text": op["text"]})
        else:
            raise ContinuityError(f"{where}: unbekannte Operation {t}")

    # Ziehung = Erzählung
    draw = _draws()["series"].get(w["series"], {}).get("episodes", {}).get(str(n))
    if draw and escapes:
        esc = [op["monster"] for op in ep["events"] if op["op"] == "escape"][0]
        _need(esc == draw["monster"], f"F{n}: Ausbruch {esc} ≠ Ziehung {draw['monster']}")
        _need(draw["item"] in hero["inventory"], f"F{n}: gezogener Gegenstand {draw['item']} kommt nicht vor")
    # R3
    if n >= 3:
        _need(known_used, f"F{n}: kein bekanntes Monster aus früheren Folgen eingebaut (R3)")
        _need(scenes_multi, f"F{n}: keine Szene mit zwei Monstern (R3)")
    hero["experienced"].append({"episode": n, "title": ep["title"], "summary": ep["summary"]})
    w["episode"] = n
    return w


def load_episodes(series="m07"):
    d = os.path.join(HERE, "episodes")
    eps = []
    for f in sorted(os.listdir(d)):
        if f.startswith(series + "_e") and f.endswith(".json"):
            eps.append(json.load(open(os.path.join(d, f))))
    return sorted(eps, key=lambda e: e["episode"])


def build(series="m07", until=None):
    w = empty_world(series)
    for ep in load_episodes(series):
        if until is not None and ep["episode"] > until:
            break
        w = apply_episode(w, ep)
        w.setdefault("_status", {})[ep["episode"]] = ep.get("status", "geplant")
    return w


# ------------------------------------------------------------------ Bericht
def report(w, title):
    mons, _ = _db()
    L = [f"## {title}", ""]
    free = [k for k, m in w["monsters"].items() if m["status"] != "in_kammer"]
    L.append(f"**Monster frei:** {len(free)} · **noch in Kammern:** {20 - len(free)}")
    L.append("")
    L.append("| Monster | Kammer | Status | seit | zuletzt (Folge, Ort) | was zuletzt | Fähigkeit | bekannt |")
    L.append("|---|---|---|---|---|---|---|---|")
    for k in free:
        m = w["monsters"][k]
        ls = m["last_seen"] or {}
        L.append(f"| {m['name']} | {m['kammer']} | {m['status']} | F{m['escaped_in']} | F{ls.get('episode')}, "
                 f"{LOCATIONS[ls['location']][0] if ls else '–'} | {ls.get('what', '–')} | {mons[k]['faehigkeit']} | "
                 f"{'; '.join(m['known']) or '–'} |")
    h = w["hero"]
    L += ["", f"**Held (THE OUTCAST):** Ort: {LOCATIONS[h['location']][0]}. "
              f"Zustand: {', '.join(h['condition']) or 'unverletzt'}.", "",
          "| Gegenstand | Status | Ladungen | seit | Verlauf |", "|---|---|---|---|---|"]
    for k, it in h["inventory"].items():
        L.append(f"| {it['name']} | {it['status']} | {it['charges']} | F{it['since']} | {' / '.join(it['log'])} |")
    if h["scanned"]:
        L.append(f"\nGescannt (Scanner nur einmal pro Kreatur): {', '.join(w['monsters'][s]['name'] for s in h['scanned'])}")
    L += ["", "**Orte:**", "", "| Ort | Zustand | besucht in | Notizen |", "|---|---|---|---|"]
    for k, o in w["locations"].items():
        if o["visited"] or o["notes"]:
            L.append(f"| {o['name']} | {o['state']} | {', '.join('F' + str(v) for v in o['visited']) or '–'} | "
                     f"{' / '.join(o['notes']) or '–'} |")
    L += ["", "**Hinweise auf die Vergangenheit des Helden:**", ""]
    L += [f"- F{c['episode']}: {c['text']}" for c in h["past_clues"]] or ["- –"]
    L += ["", "**Geheimnisse (entdeckt):**", ""]
    L += [f"- F{s['episode']}: {s['text']}" for s in w["secrets"]] or ["- –"]
    L += ["", "**Offene Fragen:**", ""]
    L += [f"- (seit F{q['episode']}) {q['text']}" for q in w["open_questions"]] or ["- –"]
    L += ["", "**Bisher passiert:**", ""]
    L += [f"- F{e['episode']} „{e['title']}“ ({w.get('_status', {}).get(e['episode'], '')}): {e['summary']}"
          for e in h["experienced"]]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", default="m07")
    ap.add_argument("--until", type=int)
    ap.add_argument("--out", default=os.path.join(HERE, "WELTZUSTAND.md"))
    a = ap.parse_args()
    eps = load_episodes(a.series)
    parts = ["# KAMMERWELT · Weltzustand (automatisch aus `episodes/` erzeugt, nicht von Hand ändern)", "",
             "Erzeugt mit `python3 videos/_serie/kammerwelt/world.py`. Kanon = Überlebens-Ende jeder Folge (R6).", ""]
    last = max(e["episode"] for e in eps)
    for n in range(1, last + 1):
        st = next(e for e in eps if e["episode"] == n).get("status", "geplant")
        parts.append(report(build(a.series, n), f"Nach Folge {n} ({st})"))
        parts.append("")
    open(a.out, "w").write("\n".join(parts))
    print(f"OK: {last} Folgen geprüft, alle Regeln erfüllt → {os.path.relpath(a.out)}")


if __name__ == "__main__":
    try:
        main()
    except ContinuityError as e:
        print("KONTINUITÄTSFEHLER:", e)
        sys.exit(1)
