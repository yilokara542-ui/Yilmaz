"""THE LAST NIGHT – 03:17 AM: MONSTER MEMORY – das Gedächtnis der Monster.

"JEDES MONSTER HAT EIN GEHEIMNIS. ABER NICHT JEDER ÜBERLEBT, UM ES ZU ENTDECKEN."

Kein eigenes System daneben, sondern eine Schicht über database.py + story.py:
    research_file(key)        vollständige Forschungsakte (12 Felder) aus Kanon, Datenbank und db/memory.json
    unlocks_for_episode(st)   was die Folge freischaltet – abgeleitet aus den Beats von story.plan_episode()
    Memory                    Serien-Speicher (save/memory.json): nur anhängen, nie vergessen
    dossier(key, mem)         Zuschauer-Sicht: gesperrte Felder = UNBEKANNT
    card(key, mem, ep)        die kurze Akte, die im Video nach der Monsterwahl erscheint (EN, wie die Menüs)

Memory löst KEINE eigene Auswahl aus: Monster und Gegenstand bleiben je Folge genau eine Wahl (story.EpisodeState).
Gespeichert wird getrennt: Besonderheit, Fähigkeiten, Schwäche liegen in den Daten; was freigeschaltet wurde, liegt im Speicher.
"""
import json
from pathlib import Path

try:
    from . import database as D
    from . import story as ST
    from . import universe as U
except ImportError:
    import database as D
    import story as ST
    import universe as U

MEM = json.loads((D.DB / "memory.json").read_text())
TRAITS = MEM["monsters"]
REVEALS = MEM["item_reveals"]
SAVE = Path(__file__).with_name("save") / "memory.json"

FIELDS = [
    ("name", "NAME"), ("class", "KLASSIFIZIERUNG"), ("appearance", "ERSCHEINUNG"), ("trait", "BESONDERHEIT"),
    ("behavior", "VERHALTEN"), ("abilities", "FÄHIGKEITEN"), ("weakness", "SCHWÄCHE"), ("traces", "SPUREN"),
    ("first_sighting", "ERSTE SICHTUNG"), ("secret", "GEHEIMNIS"), ("link_0317", "03:17-AM-VERBINDUNG"),
    ("survival", "ÜBERLEBENSSTRATEGIE"),
]
KEYS = [k for k, _ in FIELDS]
LABEL = dict(FIELDS)
LOCKED = "UNBEKANNT"
NOT_RECOVERED = "NICHT GEBORGEN"          # wer stirbt, nimmt die Überlebensstrategie mit
DANGER = {1: "NIEDRIG", 2: "MITTEL", 3: "HOCH", 4: "SEHR HOCH", 5: "TÖDLICH"}
DANGER_EN = {1: "LOW", 2: "MEDIUM", 3: "HIGH", 4: "SEVERE", 5: "LETHAL"}

# ------------------------------------------------------------------ Freischalt-Regeln (aus den Beats von story.py)
# Beat-ID -> Felder des GEWÄHLTEN Monsters
BEAT_UNLOCKS = {
    "subject_selected": ("appearance", "abilities", "trait"),  # SUBJECT SELECTED: Fähigkeit + Besonderheit werden gezeigt
    "breakout": ("first_sighting",),
    "lure": ("trait", "behavior"),             # erste Begegnung: Besonderheit wird SICHTBAR gezeigt
    "caught": ("trait", "behavior"),
    "at_the_door": ("trait", "behavior"),
    "logbook": ("weakness",),
    "map_zone": ("link_0317",),
    "weakness_clue": ("weakness",),            # jede weitere Folge (story.plan_generic)
    "see_through_lure": ("trait",),            # Folge 2: der einzelne Hausschuh vor dem Spalt (Besonderheit sichtbar)
    "secret_0317": ("link_0317",),
}
STORY_TIMED = {"link_0317": "link_0317"}     # Feld -> Frage in stories.json (Folge der Enthüllung gilt)
MENU_FIELDS = ("name", "class")   # für jedes Monster, das im Roulette durchläuft (Name + Klassifizierung auf der Karte)
GENERIC = ("schnell", "schneller", "stark", "stärker", "unsichtbar", "speed", "strength", "invisible")


def research_file(key):
    """die vollständige Akte (Forscher-Sicht) – jeder Wert aus genau einer Quelle"""
    m = D.full_monster(key)
    t = TRAITS[key]
    s = m.get("story", {})
    cat = D.CATEGORIES["monster"][m["category"]]["de"]
    traces = list(t["traces"])
    if s.get("clue"):
        traces.append(s["clue"]["text"])
    return {
        "name": f'{m["name"]} · ID {m["id"]}',
        "class": f'{cat} · GEFAHR {m["danger"]}/5 ({DANGER[m["danger"]]})',
        "appearance": m["look"],
        "trait": t["trait"],
        "behavior": m["hunt"],
        "abilities": m["ability"].rstrip("."),
        "weakness": m["weakness"],
        "traces": traces,
        "first_sighting": f'Ausbruch aus Kuppel {m["id"]} um 03:17 AM · Revier: {m["habitat"]["detail"]}',
        "secret": t["secret"],
        "link_0317": s.get("link_0317", {}).get("text", "—"),
        "survival": t["survival"],
    }


# ------------------------------------------------------------------ was eine Folge freischaltet
def menu_for(st):
    """alle Monster, die im Roulette der Folge durchlaufen (= die ganze Datenbank)"""
    return list(D.MONSTERS)


def unlocks_for_episode(st, ending=None):
    """Liste von (monster, feld, via, notiz). Leitet alles aus plan_episode/resolve_ending ab – nie zufällig."""
    beats = ST.plan_episode(st)
    if ending is None:
        ending, _ = ST.resolve_ending(st)
    out = []
    for k in menu_for(st):
        for f in MENU_FIELDS:
            out.append((k, f, "menu", None))
    mon, item = st.monster, st.item
    visited = {b["loc"] for b in beats}
    item_used = any(b.get("item_use") for b in beats)
    story = D.STORIES["stories"].get(mon, {})
    for b in beats:
        for f in BEAT_UNLOCKS.get(b["id"], ()):
            if f in STORY_TIMED and story.get(STORY_TIMED[f], {}).get("ep", 0) > st.episode:
                continue                       # Hintergrund kommt laut stories.json erst später
            out.append((mon, f, f"beat:{b['id']}", None))
    if item_used:
        for it, mk, f, text in REVEALS:
            if it == item and mk == mon:
                out.append((mon, f, f"item:{item}", text))
    clue = D.STORIES["stories"].get(mon, {}).get("clue")
    if clue and clue.get("ep") == st.episode and clue.get("where") in visited:
        out.append((mon, "traces", f"clue:{clue['where']}", clue["text"]))
    if ending == "SUCCESS":
        out.append((mon, "survival", "ending:SUCCESS", None))
    return out


# ------------------------------------------------------------------ Serien-Speicher
class EpisodeConflict(Exception):
    """eine bereits gespeicherte Folge soll mit anderer Wahl überschrieben werden"""


class Memory:
    """Persistenter Speicher über alle Folgen. Freigeschaltetes bleibt für immer (frühste Folge zählt)."""

    def __init__(self, data=None):
        self.data = data or {"episodes": {}, "monsters": {}}

    @classmethod
    def load(cls, path=SAVE):
        p = Path(path)
        return cls(json.loads(p.read_text())) if p.exists() else cls()

    def save(self, path=SAVE):
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(self.data, ensure_ascii=False, indent=1) + "\n")

    def _mon(self, k):
        return self.data["monsters"].setdefault(k, {"fields": {}, "notes": [], "encounters": [], "status": None, "lost": []})

    def unlock(self, k, field, ep, via, note=None):
        if k not in TRAITS or field not in KEYS:
            raise KeyError((k, field))
        m = self._mon(k)
        cur = m["fields"].get(field)
        if cur is None or ep < cur["ep"]:
            m["fields"][field] = {"ep": ep, "via": via}
        if note and not any(n["text"] == note for n in m["notes"]):
            m["notes"].append({"ep": ep, "field": field, "via": via, "text": note})

    def record_episode(self, st, ending=None):
        """schreibt eine Folge in den Speicher. Gleiche Folge zweimal = nichts Neues; andere Wahl = Fehler."""
        if ending is None:
            ending, _ = ST.resolve_ending(st)
        key = str(st.episode)
        entry = {"monster": st.monster, "item": st.item, "decisions": dict(st.decisions), "ending": ending}
        old = self.data["episodes"].get(key)
        if old is not None and old != entry:
            raise EpisodeConflict(f"Folge {key} ist schon gespeichert: {old}")
        self.data["episodes"][key] = entry
        for k, f, via, note in unlocks_for_episode(st, ending):
            self.unlock(k, f, st.episode, via, note)
        m = self._mon(st.monster)
        if st.episode not in m["encounters"]:
            m["encounters"].append(st.episode)
        m["status"] = TRAITS[st.monster]["status"] if ending == "SUCCESS" else "ESCAPED"
        if ending == "FAILED" and st.episode not in m["lost"]:
            m["lost"].append(st.episode)
        return self

    def before(self, ep):
        """Stand VOR Folge ep: alle gespeicherten früheren Folgen erneut angewandt (deterministisch)"""
        out = Memory()
        for e in sorted(self.data["episodes"], key=int):
            if int(e) < ep:
                r = self.data["episodes"][e]
                st = ST.EpisodeState(int(e))
                st.choose_monster(r["monster"]); st.choose_item(r["item"])
                for k, v in r["decisions"].items():
                    st.decide(k, v)
                out.record_episode(st, r["ending"])
        return out

    def known(self, k):
        return set(self.data["monsters"].get(k, {}).get("fields", {}))

    def returning(self, k):
        """kennt der Zuschauer das Monster schon aus einer früheren Folge?"""
        return bool(self.data["monsters"].get(k, {}).get("encounters"))


def apply_episode(mem, st, ending=None):
    """Kopie des Speichers nach einer Folge – ohne den gespeicherten Stand zu verändern (für Pfad-A/B-Vorschauen)."""
    return Memory(json.loads(json.dumps(mem.data))).record_episode(st, ending)


# ------------------------------------------------------------------ Zuschauer-Sicht
def dossier(k, mem):
    full = research_file(k)
    rec = mem.data["monsters"].get(k, {})
    known = rec.get("fields", {})
    out = []
    for f, label in FIELDS:
        if f in known:
            v = full[f]
            notes = [n["text"] for n in rec.get("notes", []) if n["field"] == f]
            if f == "traces":                 # Spuren: nur die bereits gefundenen
                v = notes or v[:1]
            elif known[f]["via"].startswith("item:") and notes:
                v = notes[0]                  # per Gegenstand entdeckt: genau diese Beobachtung
            out.append((f, label, v, known[f]["ep"]))
        elif f == "survival" and rec.get("lost"):
            out.append((f, label, NOT_RECOVERED, None))
        else:
            out.append((f, label, LOCKED, None))
    return out


def card(k, mem, ep):
    """Zeilen der kurzen Forschungsakte nach der Monsterwahl (Stand VOR der Folge, plus was die Wahl selbst zeigt)"""
    m = D.MONSTERS[k]
    known = mem.known(k)
    trait = TRAITS[k]
    return [
        ("SUBJECT SELECTED", None),
        ("SUBJECT", m["name"]),
        ("ID", m["id"]),
        ("CLASS", D.CATEGORIES["monster"][m["category"]]["name"].upper()),
        ("ABILITY", trait["tags"]["ability"]),
        ("SPECIAL TRAIT", trait["trait_tag"]),        # wird bei der Auswahl gezeigt (SUBJECT SELECTED)
        ("STATUS", "RETURNED" if mem.returning(k) else "UNKNOWN"),
        ("THREAT LEVEL", DANGER_EN[m["danger"]] if "weakness" in known else "UNKNOWN"),
        ("WEAKNESS", trait["tags"]["weakness"] if "weakness" in known else "UNKNOWN"),
        ("LAST SEEN", "03:17 AM"),
    ]


def update_lines(k, before, after):
    """'MONSTER MEMORY UPDATED': neu freigeschaltete Felder dieser Folge (für die Endkarte)"""
    a = after.known(k) - before.known(k)
    out = [(LABEL[f], f in a) for f in KEYS if f in a]
    rec = after.data["monsters"].get(k, {})
    if rec.get("lost") and "survival" not in after.known(k):
        out.append((LABEL["survival"], None))      # None = NICHT GEBORGEN
    locked = [LABEL[f] for f in KEYS if f not in after.known(k)]
    return out, locked


# ------------------------------------------------------------------ Qualitätskontrolle
def validate():
    errs = []
    if set(TRAITS) != set(D.MONSTERS):
        errs.append(f"memory.json: Monster fehlen/zu viel: {set(D.MONSTERS) ^ set(TRAITS)}")
    seen_t, seen_tag, seen_show = {}, {}, {}
    for k, t in TRAITS.items():
        for f in ("trait", "trait_tag", "trait_show", "traces", "secret", "survival", "status", "tags"):
            if not t.get(f):
                errs.append(f"{k}: {f} fehlt")
        low = t["trait"].lower()
        if any(w in low.split() for w in GENERIC):
            errs.append(f"{k}: Besonderheit ist generisch (Tempo/Stärke/Unsichtbarkeit): {t['trait']}")
        if k in D.MONSTERS and t["trait"].rstrip(".").upper() == D.MONSTERS[k]["ability"].rstrip(".").upper():
            errs.append(f"{k}: Besonderheit = Fähigkeit")
        if t["trait_show"].get("type") not in ("anim", "sound", "scene") or len(t["trait_show"].get("how", "")) < 30:
            errs.append(f"{k}: trait_show braucht type anim/sound/scene + konkrete Umsetzung")
        if len(t["traces"]) < 2:
            errs.append(f"{k}: mindestens 2 Spuren")
        for store, v, what in ((seen_t, t["trait"], "Besonderheit"), (seen_tag, t["trait_tag"], "Trait-Tag"),
                               (seen_show, t["trait_show"].get("how"), "Umsetzung")):
            if v in store:
                errs.append(f"{k}: {what} doppelt mit {store[v]}")
            store[v] = k
    weak = [D.MONSTERS[k]["weakness"] for k in D.MONSTERS]
    if len(set(weak)) != len(weak):
        errs.append("Schwächen nicht einzigartig")
    have = {r[0] for r in REVEALS}
    for it in D.ITEMS:
        if it not in have:
            errs.append(f"Gegenstand {it}: enthüllt nichts (item_reveals)")
    pairs = set()
    for it, mk, f, text in REVEALS:
        if it not in D.ITEMS or mk not in D.MONSTERS or f not in KEYS:
            errs.append(f"item_reveal ungültig: {it} {mk} {f}")
        if (it, mk) in pairs:
            errs.append(f"item_reveal doppelt: {it} {mk}")
        pairs.add((it, mk))
        if f in ("name", "class"):
            errs.append(f"item_reveal {it}/{mk}: Name/Klasse kommen aus dem Menü, nicht aus Gegenständen")
    for k in ("night_camera", "recorder", "thermal", "mirror", "time_watch"):     # Beispiele aus dem Auftrag
        if k not in have:
            errs.append(f"Pflicht-Enthüllung fehlt: {k}")
    for f in KEYS:
        if f not in research_file("faceless"):
            errs.append(f"Akte ohne Feld {f}")
    return errs


if __name__ == "__main__":
    import sys
    e = validate()
    print("\n".join(e) or "Monster Memory OK")
    if "--record" in sys.argv:              # python3 memory.py --record <episode.json>
        st = ST.EpisodeState.load(sys.argv[sys.argv.index("--record") + 1])
        mem = Memory.load().record_episode(st)
        mem.save()
        print("gespeichert:", SAVE)
    sys.exit(1 if e else 0)
