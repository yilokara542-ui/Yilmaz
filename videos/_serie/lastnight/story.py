"""THE LAST NIGHT – 03:17 AM: Episoden-Zustand, einmalige Auswahl, Entscheidungen, Verzweigungen, Enden.

Eine Episode ist ein fester Zustand (episode.json im Folgen-Ordner):
    {"episode": 1, "monster": "faceless", "item": "tracker", "decisions": {"e1_lure": "B"}}
- Monster und Gegenstand werden genau EINMAL gewählt (SelectionLocked bei jedem zweiten Versuch).
- plan_episode(state) liefert die Szenenfolge (Beats) inkl. Verzweigung; build.py baut genau diese Beats.
- resolve_ending(state) leitet SUCCESS / FAILED nur aus dem Verlauf ab (nie zufällig).
"""
import json
from dataclasses import dataclass, field, asdict
from pathlib import Path

try:
    from . import universe as U
    from . import database as D
except ImportError:          # direkt aus dem Ordner gestartet
    import universe as U
    import database as D


class SelectionLocked(Exception):
    """eine Auswahl wurde in dieser Episode schon getroffen"""


# ------------------------------------------------------------------ Entscheidungspunkte (wenige, klar, TikTok-tauglich)
# Köder je Monster: so versucht es dich in die Falle zu locken (Folge 1, Entscheidung im Wald)
LURES = {
    "faceless": dict(say="Jemand ruft deinen Namen. Mit der Stimme deiner Mutter.", follow="DU FOLGST DER STIMME."),
    "smiler": dict(say="Die Waldkamera zeigt ihn links. Weit weg.", follow="DU GLAUBST DER KAMERA."),
    "antler": dict(say="Hinter dir knackt ein Ast. Dann Stille.", follow="DU RENNST LOS."),
    "crawler": dict(say="Ein enger Felsspalt. Der kürzeste Weg.", follow="DU KRIECHST HINEIN."),
}
TRUST = {"tracker": "DU VERTRAUST DEM GERÄT.", "mirror": "DU SCHAUST IN DEN SPIEGEL.",
         "flashlight": "DU LEUCHTEST ZUERST HIN.", "keycard": "DU NIMMST DAS LABOR-TOR."}

DECISIONS = {
    1: [dict(id="e1_lure", question="WAS TUST DU?", options=("A", "B"),
             consequence={"A": "Du läufst in den Köder des Monsters → FAILED.",
                          "B": "Du durchschaust den Köder → Rangerhaus, Hinweise, Plan → SUCCESS möglich."})],
}
# Frage an die Kommentare (entscheidet den Weg von Folge 2)
NEXT_QUESTION = {
    1: dict(question="EIN NEUER PUNKT. WOHIN GEHST DU?", A="ZUM BEOBACHTUNGSTURM", B="IN ZONE 03:17",
            effect={"A": "Folge 2 beginnt am Beobachtungsturm (Ort: tower).", "B": "Folge 2 beginnt am unterirdischen Zugang (Ort: underground)."}),
}


@dataclass
class EpisodeState:
    episode: int
    monster: str = None
    item: str = None
    decisions: dict = field(default_factory=dict)

    def choose_monster(self, key):
        if self.monster is not None:
            raise SelectionLocked(f"Monster ist bereits gewählt: {self.monster}")
        if key not in D.MONSTERS:          # ganze Monster-Datenbank (Kanon 001-004 + Erweiterung)
            raise KeyError(key)
        self.monster = key

    def choose_item(self, key):
        if self.monster is None:
            raise RuntimeError("Erst das Monster wählen, dann den Gegenstand.")
        if self.item is not None:
            raise SelectionLocked(f"Gegenstand ist bereits gewählt: {self.item}")
        if key not in D.ITEMS:
            raise KeyError(key)
        if not D.helps(self.monster, key):  # Menü zeigt nur Gegenstände, die gegen dieses Monster fair helfen
            raise ValueError(f"{key} hilft nicht gegen {self.monster} – darf nicht im Menü stehen")
        self.item = key

    def decide(self, point_id, option):
        points = {d["id"]: d for d in DECISIONS.get(self.episode, [])}
        if point_id not in points:
            raise KeyError(point_id)
        if option not in points[point_id]["options"]:
            raise ValueError(option)
        if point_id in self.decisions:
            raise SelectionLocked(f"Entscheidung {point_id} ist bereits getroffen: {self.decisions[point_id]}")
        self.decisions[point_id] = option

    # persistence
    def save(self, path):
        Path(path).write_text(json.dumps(asdict(self), ensure_ascii=False, indent=2) + "\n")

    @classmethod
    def load(cls, path):
        raw = json.loads(Path(path).read_text())
        st = cls(raw["episode"])
        if raw.get("monster"):
            st.choose_monster(raw["monster"])
        if raw.get("item"):
            st.choose_item(raw["item"])
        for k, v in raw.get("decisions", {}).items():
            st.decide(k, v)
        return st


# ------------------------------------------------------------------ Szenenfolge (Beats)
def _b(bid, phase, loc, **kw):
    return dict(id=bid, phase=phase, loc=loc, **kw)


def plan_episode(st):
    """Beats in Reihenfolge. Felder: id, phase, loc, select (monster|item), item_use, clue, decision, ending."""
    if st.episode != 1:
        raise NotImplementedError("Bisher ist nur Folge 1 geplant.")
    if st.monster is None or st.item is None:
        raise RuntimeError("Monster und Gegenstand müssen gewählt sein.")
    if st.monster not in U.MONSTERS or st.item not in U.ITEMS:
        raise NotImplementedError(f"{st.monster} + {st.item}: in der Datenbank vorhanden, aber für Folge 1 (Kuppeln 001-004, "
                                  "Notfallschrank) gibt es dafür noch keine Beats, keinen Köder und keinen Sprechertext.")
    beats = [
        _b("corridor_317", "INTRO", "lab", clue="Uhr 03:17"),
        _b("alarm_hook", "INTRO", "lab"),
        _b("give_up", "INTRO", "lab"),
        _b("select_monster", "INTRO", "lab", select="monster"),
        _b("breakout", "ESCAPE", "lab"),
        _b("run_to_exit", "ESCAPE", "exit"),
        _b("select_item", "ESCAPE", "exit", select="item"),
        _b("forest_arrival", "ESCAPE", "fog_forest"),
        _b("item_ping", "ESCAPE", "fog_forest", item_use="zeigt: das Monster ist dir gefolgt"),
        _b("lure", "SURVIVAL", "fog_forest"),
        _b("decision_lure", "SURVIVAL", "fog_forest", decision="e1_lure"),
    ]
    choice = st.decisions.get("e1_lure")
    if choice is None:
        raise RuntimeError("Entscheidung e1_lure fehlt im Zustand.")
    if choice == "A":
        beats += [
            _b("follow_lure", "SURVIVAL", "fog_forest"),
            _b("caught", "SURVIVAL", "fog_forest"),
            _b("ending", "END", "fog_forest", ending="FAILED"),
            _b("vote", "END", "fog_forest"),
        ]
        return beats
    beats += [
        _b("see_through_lure", "SURVIVAL", "fog_forest", item_use="Punkt und Stimme kommen von derselben Seite"),
        _b("ranger_house", "SURVIVAL", "ranger"),
        _b("hidden_box", "SURVIVAL", "ranger", item_use="piept über dem versteckten Fach"),
        _b("logbook", "SURVIVAL", "ranger", clue="Schwäche: folgt jeder Stimme; 03:17"),
        _b("map_zone", "SECRET", "ranger", clue="ZONE 03:17 – DO NOT ENTER; Ausbruch war geplant"),
        _b("at_the_door", "HUNT", "ranger", item_use="Punkt steht an der Tür"),
        _b("chase", "HUNT", "hut"),
        _b("hut_locked", "HUNT", "hut"),
        _b("shortcut", "HUNT", "fallen_tree"),
        _b("lake_plan", "FINAL", "lake"),
        _b("trap", "FINAL", "lake", item_use="Punkt zeigt, wann er auf dem Steg ist"),
        _b("jetty_breaks", "FINAL", "lake"),
        _b("ending", "END", "lake", ending="SUCCESS"),
        _b("another_subject", "END", "lake", item_use="neuer Punkt: ANOTHER SUBJECT IS AWAKE", clue="neuer Punkt beim Turm"),
        _b("vote", "END", "lake"),
    ]
    return beats


def resolve_ending(st):
    """SUCCESS nur, wenn der Köder durchschaut UND die Schwäche im Logbuch gefunden wurde (Plan ist vorbereitet)."""
    beats = plan_episode(st)
    if st.decisions.get("e1_lure") == "A":
        return "FAILED", f"Du bist dem Köder gefolgt: {LURES[st.monster]['follow'].lower()}"
    found_weakness = any(b["id"] == "logbook" for b in beats)
    has_counter = (st.monster, st.item) in U.COUNTER
    if found_weakness and has_counter:
        return "SUCCESS", f"Schwäche entdeckt ({U.MONSTERS[st.monster]['weakness']}) und mit {U.ITEMS[st.item]['name']} genutzt."
    return "FAILED", "Schwäche nicht entdeckt."
