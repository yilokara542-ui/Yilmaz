"""THE LAST NIGHT – 03:17 AM: Monster-Datenbank und Survival-Inventar.

Getrennte Daten in db/ (jede Datei einzeln erweiterbar):
    categories.json  Kategorien (Monster, Gegenstände) und Rollen der Verknüpfungen
    monsters.json    Spielwerte: Identität, Fähigkeit, Schwäche, Bewegung, Ton, Jagd, Lebensraum
    designs.json     Bild-Prompts (10 Pflichtteile, gemeinsamer Serien-Stil)
    stories.json     Hintergrund (7 Fragen) + versteckter Hinweis, jeweils mit Folge der Enthüllung
    animations.json  Animationen der Monster (erster Auftritt …) und der Gegenstände (Inventar, Einsatz)
    items.json       Gegenstände: Funktion, Einsatz, Nachteil, Ton, Umgebung
    links.json       Monster-Gegenstand-System mit Rollen

Die Kanon-Einträge aus universe.py (Monster 001-004, die vier Notfallschrank-Gegenstände) werden NIE verändert,
nur um neue Felder ergänzt ('extend'). validate() prüft alle Regeln; test_db.py ruft sie auf.
"""
import json
import re
from copy import deepcopy
from pathlib import Path

try:
    from . import universe as U
except ImportError:
    import universe as U

DB = Path(__file__).with_name("db")


def _load(name):
    return json.loads((DB / f"{name}.json").read_text())


CATEGORIES = _load("categories")
_M = _load("monsters")
DESIGNS = _load("designs")
STORIES = _load("stories")
ANIMATIONS = _load("animations")
_I = _load("items")
_L = _load("links")

RESERVED_IDS = _M.get("reserved_ids", {})
ROLES = CATEGORIES["link_roles"]


def _merge(canon, ext, what):
    out = {}
    for k, rec in canon.items():
        add = ext.get(k, {})
        clash = set(add) & set(rec)
        if clash:
            raise ValueError(f"{what} {k}: 'extend' würde Kanon-Felder überschreiben: {sorted(clash)}")
        out[k] = {**deepcopy(rec), **add, "canon": True}
    return out


# ------------------------------------------------------------------ Monster
MONSTERS = _merge(U.MONSTERS, _M["extend"], "Monster")
for _k, _rec in _M["monsters"].items():
    if _k in MONSTERS:
        raise ValueError(f"doppeltes Monster: {_k}")
    MONSTERS[_k] = {**_rec, "canon": False}
for _k, _rec in MONSTERS.items():
    _rec.setdefault("ability_long", _rec["ability"].capitalize())
    _rec["key"] = _k

# ------------------------------------------------------------------ Gegenstände
ITEMS = _merge(U.ITEMS, _I["extend"], "Gegenstand")
for _k, _rec in _I["items"].items():
    if _k in ITEMS:
        raise ValueError(f"doppelter Gegenstand: {_k}")
    ITEMS[_k] = {**_rec, "canon": False}
for _k, _rec in ITEMS.items():
    _rec["key"] = _k
    _rec.setdefault("description", _rec.get("function", ""))

# ------------------------------------------------------------------ Verknüpfungen (Kanon aus universe.COUNTER + links.json)
LINKS = []
for (m, i), how in U.COUNTER.items():
    LINKS.append(dict(monster=m, item=i, role=_L["canon_roles"][f"{m}|{i}"], how=how, canon=True))
for m, i, role, how in _L["links"]:
    LINKS.append(dict(monster=m, item=i, role=role, how=how, canon=False))


def links_for(monster=None, item=None):
    return [l for l in LINKS if (monster is None or l["monster"] == monster) and (item is None or l["item"] == item)]


def helps(monster, item):
    """True, wenn der Gegenstand gegen dieses Monster einen fairen Nutzen hat (Pflicht für das Auswahlmenü)."""
    return bool(links_for(monster, item))


def full_monster(key):
    """alles zu einem Monster an einem Ort (für Menüs, Doku, Prompts)"""
    m = deepcopy(MONSTERS[key])
    m["design"] = DESIGNS["designs"].get(key)
    m["story"] = STORIES["stories"].get(key)
    m["anim"] = ANIMATIONS["monsters"].get(key)
    m["items"] = links_for(monster=key)
    return m


def prompt(key):
    """kompletter Bild-Prompt (nur Text – erzeugt nichts)"""
    d = DESIGNS["designs"][key]
    parts = "; ".join(f"{p.replace('_', ' ')}: {d[p]}" for p in DESIGNS["parts"])
    return f"{MONSTERS[key]['name']} – {DESIGNS['style']}; {DESIGNS['hero_ref']}; {parts}"


# ------------------------------------------------------------------ Auswahlmenüs (je Folge EINMAL; der Zustand in story.EpisodeState sperrt)
def _id_num(rec):
    return int(re.sub(r"\D", "", rec["id"]))


def selection_pool(episode, used=(), n=4, require_drawing=False):
    """n Monster für das eine Monster-Menü einer Folge: deterministisch, ohne bereits benutzte,
    möglichst aus verschiedenen Kategorien. require_drawing=True nimmt nur Monster mit fertiger Zeichnung (cast.py)."""
    cands = [m for k, m in MONSTERS.items() if k not in used and (not require_drawing or m.get("draw"))]
    cands.sort(key=_id_num)
    if len(cands) < n:
        raise ValueError(f"nur {len(cands)} Monster verfügbar, Menü braucht {n}")
    start = ((episode - 1) * n) % len(cands)
    ring = cands[start:] + cands[:start]
    out, cats = [], set()
    for m in ring:                                   # erst eine pro Kategorie …
        if m["category"] not in cats:
            out.append(m["key"]); cats.add(m["category"])
        if len(out) == n:
            return out
    for m in ring:                                   # … dann auffüllen
        if m["key"] not in out:
            out.append(m["key"])
        if len(out) == n:
            break
    return out


def item_pool(monster, n=4, canon_first=False):
    """n Gegenstände für das eine Item-Menü – ALLE helfen gegen das gewählte Monster, möglichst verschiedene Rollen.
    Das Monster wird vor dem Gegenstand gewählt, deshalb kann das Menü passend gebaut werden."""
    ls = links_for(monster=monster)
    if canon_first:
        ls = sorted(ls, key=lambda l: not l["canon"])
    if len(ls) < n:
        raise ValueError(f"{monster}: nur {len(ls)} hilfreiche Gegenstände, Menü braucht {n}")
    out, roles = [], set()
    for l in ls:
        if l["role"] not in roles:
            out.append(l["item"]); roles.add(l["role"])
        if len(out) == n:
            return out
    for l in ls:
        if l["item"] not in out:
            out.append(l["item"])
        if len(out) == n:
            break
    return out


def reveals(episode):
    """was der Zuschauer in dieser Folge über die Monster erfährt (verteilte Hinweise)"""
    out = []
    for k, s in STORIES["stories"].items():
        for q, a in s.items():
            if a.get("ep") == episode:
                out.append(dict(monster=k, field=q, text=a["text"], where=a.get("where")))
    return out


# ------------------------------------------------------------------ Qualitätskontrolle
M_FIELDS = ["id", "name", "category", "look", "size_vs_hero", "ability", "weakness", "movement", "sound", "hunt", "habitat", "accent", "danger", "menu_tag"]
I_FIELDS = ["id", "name", "name_en", "ability_tag", "category", "look", "description", "function", "story_use", "drawback", "sound", "env"]
STORY_Q = list(STORIES["questions"])
ANIM_M = ["first", "idle", "hunt", "weak"]
ANIM_I = ["inv", "use"]


def _norm(t):
    return re.sub(r"[^a-zäöüß0-9]", "", t.lower())


def validate():
    """Liste aller Regelverstöße (leer = alles in Ordnung)"""
    err = []
    mcats, icats = set(CATEGORIES["monster"]), set(CATEGORIES["item"])
    # Monster
    ids, names = {}, {}
    for k, m in MONSTERS.items():
        for f in M_FIELDS:
            if not m.get(f):
                err.append(f"Monster {k}: Feld fehlt: {f}")
        if m.get("category") not in mcats:
            err.append(f"Monster {k}: unbekannte Kategorie {m.get('category')}")
        if not re.fullmatch(r"\d{3}", str(m.get("id", ""))):
            err.append(f"Monster {k}: ID nicht dreistellig")
        if m.get("id") in RESERVED_IDS:
            err.append(f"Monster {k}: ID {m['id']} ist reserviert")
        if m.get("id") in ids:
            err.append(f"Monster-ID doppelt: {m['id']} ({ids[m['id']]}, {k})")
        ids[m.get("id")] = k
        if m.get("name") in names:
            err.append(f"Monster-Name doppelt: {m['name']}")
        names[m.get("name")] = k
        if m.get("habitat", {}).get("loc") not in U.LOCATIONS:
            err.append(f"Monster {k}: Lebensraum nicht auf der Weltkarte")
        if not (1 <= int(m.get("danger", 0)) <= 5):
            err.append(f"Monster {k}: Gefahr nicht 1-5")
        if not isinstance(m.get("sound"), (list, str)) or (isinstance(m.get("sound"), list) and len(m["sound"]) < 2 and not m.get("canon")):
            err.append(f"Monster {k}: mindestens 2 Soundeffekte")
        d = DESIGNS["designs"].get(k)
        if not d or any(not d.get(p) for p in DESIGNS["parts"]):
            err.append(f"Monster {k}: Bild-Prompt unvollständig")
        s = STORIES["stories"].get(k)
        if not s or any(q not in s or not s[q].get("text") or not s[q].get("ep") for q in STORY_Q + ["clue"]):
            err.append(f"Monster {k}: Geschichte unvollständig")
        else:
            eps = {s[q]["ep"] for q in STORY_Q}
            if len(eps) < 2:
                err.append(f"Monster {k}: Hinweise nicht über Folgen verteilt")
            if s["clue"].get("where") not in U.LOCATIONS:
                err.append(f"Monster {k}: Hinweis-Ort nicht auf der Karte")
        a = ANIMATIONS["monsters"].get(k)
        if not a or any(not a.get(x) for x in ANIM_M):
            err.append(f"Monster {k}: Animationen unvollständig")
        ls = links_for(monster=k)
        if len(ls) < 4:
            err.append(f"Monster {k}: nur {len(ls)} hilfreiche Gegenstände (mind. 4)")
        if len({l['role'] for l in ls}) < 2:
            err.append(f"Monster {k}: Gegenstände haben nur eine Rolle")
    # einzigartig: Fähigkeit, Schwäche, Silhouette
    for f, src in (("ability", MONSTERS), ("weakness", MONSTERS)):
        seen = {}
        for k, m in src.items():
            n = _norm(m.get(f, ""))
            if n in seen:
                err.append(f"{f} doppelt: {seen[n]} / {k}")
            seen[n] = k
    seen = {}
    for k, d in DESIGNS["designs"].items():
        n = _norm(d.get("silhouette", ""))
        if n in seen:
            err.append(f"Silhouette doppelt: {seen[n]} / {k}")
        seen[n] = k
    for k in list(DESIGNS["designs"]) + list(STORIES["stories"]) + list(ANIMATIONS["monsters"]):
        if k not in MONSTERS:
            err.append(f"Eintrag ohne Monster: {k}")
    # Gegenstände
    ids, names = {}, {}
    for k, it in ITEMS.items():
        for f in I_FIELDS:
            if not it.get(f):
                err.append(f"Gegenstand {k}: Feld fehlt: {f}")
        if it.get("category") not in icats:
            err.append(f"Gegenstand {k}: unbekannte Kategorie")
        if not re.fullmatch(r"ITM-\d{3}", str(it.get("id", ""))):
            err.append(f"Gegenstand {k}: ID-Format ITM-000")
        if it.get("id") in ids:
            err.append(f"Gegenstands-ID doppelt: {it['id']}")
        ids[it.get("id")] = k
        if it.get("name") in names:
            err.append(f"Gegenstands-Name doppelt: {it['name']}")
        names[it.get("name")] = k
        for e in it.get("env", []):
            if e.get("loc") not in U.LOCATIONS:
                err.append(f"Gegenstand {k}: Umgebung nicht auf der Karte")
        if not links_for(item=k):
            err.append(f"Gegenstand {k}: hilft gegen kein Monster (nur Deko)")
        a = ANIMATIONS["items"].get(k)
        if not a or any(not a.get(x) for x in ANIM_I):
            err.append(f"Gegenstand {k}: Animationen unvollständig")
    # Verknüpfungen
    pairs = set()
    for l in LINKS:
        if l["monster"] not in MONSTERS or l["item"] not in ITEMS:
            err.append(f"Verknüpfung mit unbekanntem Eintrag: {l['monster']} / {l['item']}")
        if l["role"] not in ROLES:
            err.append(f"unbekannte Rolle {l['role']}")
        p = (l["monster"], l["item"])
        if p in pairs:
            err.append(f"Verknüpfung doppelt: {p}")
        pairs.add(p)
    # Zeichnungen, die angegeben sind, müssen in cast.py existieren
    try:
        import importlib.util, sys
        spec = importlib.util.spec_from_file_location("cast", Path(__file__).resolve().parents[1] / "cast.py")
        cast = importlib.util.module_from_spec(spec); spec.loader.exec_module(cast)
        for k, m in MONSTERS.items():
            if m.get("draw") and not hasattr(cast, m["draw"]):
                err.append(f"Monster {k}: Zeichnung {m['draw']} fehlt in cast.py")
        for k, it in ITEMS.items():
            if it.get("draw") and not (hasattr(cast, it["draw"])):
                err.append(f"Gegenstand {k}: Zeichnung {it['draw']} fehlt in cast.py")
    except Exception as e:                            # pragma: no cover
        err.append(f"cast.py nicht ladbar: {e}")
    return err
