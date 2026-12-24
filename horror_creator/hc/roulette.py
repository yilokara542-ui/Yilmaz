"""MONSTER ROULETTE: Auswahl, Reihenfolge, Zeitplan und Kamerafahrt (ohne Blender, deshalb testbar).

Die Auswahl kommt IMMER aus der gespeicherten Ziehung (videos/_serie/db20/draws20.json, secrets.SystemRandom).
  plan("k3d", 1)  ->  dict(monster, reihe=[Schlüssel ...], stopp=Index der gezogenen Kammer, ...)
Gibt es für die Folge noch keine Ziehung, wird einmal gezogen und gespeichert.  Alles Weitere (Reihenfolge der Kammern,
Startplatz, Stopp) wird aus der Ziehung berechnet: gleiche Folge = gleiches Bild, andere Folge = andere Reihe.
"""
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB20 = os.path.abspath(os.path.join(HERE, "..", "..", "videos", "_serie", "db20"))

FPS = 30
PITCH = 2.95                      # Abstand der Kammern (m)
START, STOPP = 14, 132            # Bild: Fahrt beginnt / plötzlicher Stopp
SCHLAG, BRUCH, ENDE = 206, 226, 248   # Monster schlägt an die Scheibe / Glas bricht / letztes Bild
FAHRT = 14                        # Kammern zwischen Start und Stopp
SICHTBAR = 24                     # so viele Kammern hat die vordere Reihe höchstens


def _lies(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def monster_db():
    return _lies(os.path.join(DB20, "monsters.json"))["monsters"]


def ziehung(series, ep):
    sys.path.insert(0, DB20)
    import draw20
    rec, _ = draw20.draw_series(series, ep)
    return rec


def plan(series=None, ep=None, rec=None, db=None):
    db = db or monster_db()
    rec = rec or ziehung(series, ep)
    ziel = rec["monster"]
    if ziel not in db:
        raise SystemExit(f"Ziehung nennt unbekanntes Monster {ziel}")
    r = random.Random(rec["reel_seed"])
    rest = sorted(k for k in db if k != ziel)
    r.shuffle(rest)
    stopp = FAHRT + r.randint(1, 3)                       # Startplatz wechselt, Fahrstrecke bleibt gleich lang
    n = min(SICHTBAR, max(len(db), stopp + 4))
    while len(rest) < n - 1:                              # kleine Datenbank: Reihe wiederholt sich, das Ziel bleibt einmalig
        rest += rest[:n - 1 - len(rest)]
    reihe = rest[:stopp] + [ziel] + rest[stopp:n - 1]
    return dict(series=series, episode=ep, monster=ziel, name=db[ziel]["name"], kammer=db[ziel].get("kammer", ""), reel_seed=rec["reel_seed"], quelle=rec.get("quelle", ""),
                pool=len(db), reihe=reihe, stopp=stopp, hinten=rest[stopp:] + rest[:stopp])


def pruefe_story(p, story_json):
    """Monster der Geschichte muss das gezogene sein"""
    s = _lies(story_json)
    m = s.get("monster") or s.get("world", {}).get("monster") or next((v["monster"] for v in s.values() if isinstance(v, dict) and "monster" in v), None)
    if m != p["monster"]:
        raise SystemExit(f"ABWEICHUNG: Roulette zeigt {p['monster']}, Geschichte erzählt {m}")
    return True


# ------------------------------------------------------------------ Kamera (x längs der Reihe, Blick nach +y)
def slot_x(i):
    return i * PITCH


def cam_x(p, f):
    """langsam -> immer schneller -> plötzlicher Stopp mit kurzem Nachschwingen"""
    ziel = slot_x(p["stopp"]); a = ziel - (FAHRT + .9) * PITCH
    if f <= STOPP:
        u = max(0.0, (f - START) / (STOPP - START))
        kriech = .012 * min(f, START + 30)
        return a + kriech + (ziel - a - .012 * (START + 30)) * u ** 2.45
    k = f - STOPP
    return ziel + .34 * math.exp(-k / 3.2) * math.sin(k * .95)


def schwenk(f):
    """0 = schräg die Halle entlang (Totale), 1 = Blick gerade auf die Kammern"""
    t = min(1.0, max(0.0, (f - 16) / 40))
    return t * t * (3 - 2 * t)


def tempo(p, f):
    return cam_x(p, f) - cam_x(p, f - 1)
