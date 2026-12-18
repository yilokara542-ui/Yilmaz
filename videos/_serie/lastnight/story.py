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
            effect={"A": "Folge 2 beginnt am Beobachtungsturm (Ort: tower).", "B": "Folge 2 beginnt am unterirdischen Zugang (Ort: underground)."},
            start={"A": "tower", "B": "underground"}),
    2: dict(question="GEHST DU IN DIE TANKSTELLE ODER ZURÜCK AUF DIE STRASSE?", A="IN DIE TANKSTELLE", B="ZURÜCK AUF DIE STRASSE",
            effect={"A": "Folge 3 beginnt in der Tankstelle (Ort: gas).", "B": "Folge 3 beginnt auf der Waldstraße (Ort: road)."},
            start={"A": "gas", "B": "road"}),
    3: dict(question="GEHST DU INS BOOTSHAUS ODER WEITER AM UFER?", A="INS BOOTSHAUS", B="WEITER AM UFER",
            effect={"A": "Folge 4 beginnt am Bootshaus des Sees (Ort: lake).", "B": "Folge 4 beginnt am Ufer Richtung Turm (Ort: tower)."},
            start={"A": "lake", "B": "tower"}),
    4: dict(question="ZONE 03:17 ODER ZURÜCK ZUR TANKSTELLE?", A="IN ZONE 03:17", B="ZURÜCK ZUR TANKSTELLE",
            effect={"A": "Folge 5 beginnt an ZONE 03:17 (Ort: zone).", "B": "Folge 5 beginnt an der Tankstelle (Ort: gas)."},
            start={"A": "zone", "B": "gas"}),
}
# Ergebnis der Kommentar-Frage einer Folge (bestimmt den Startort der nächsten). Ehrlich markiert, wie es zustande kam.
VOTES = {
    1: dict(result="A", method="secrets.SystemRandom",
            note="Das Kommentar-Ergebnis von Folge 1 lag bei der Produktion von Folge 2 nicht vor; der Nutzer hatte Zufall "
                 "als Option angeboten bekommen. Gezogen am 17.12.2026 (videos/06_lastnight_e02/vote_e01.json)."),
    2: dict(result="A", method="secrets.SystemRandom",
            note="Das Kommentar-Ergebnis von Folge 2 lag bei der Produktion von Folge 3 nicht vor; per Zufall gezogen "
                 "am 18.12.2026 (videos/10_lastnight_e03/vote_e02.json)."),
    3: dict(result="A", method="secrets.SystemRandom",
            note="Das Kommentar-Ergebnis von Folge 3 lag bei der Produktion von Folge 4 nicht vor; per Zufall gezogen "
                 "am 18.12.2026 (videos/11_lastnight_e04/vote_e03.json)."),
}
# Kanon-Geheimnis einer Folge (universe.SEASON): ein eigener SECRET-Beat am Startort, für jedes Monster gleich
SECRET_ROOM = {
    2: dict(id="missing_room", clue="Bauplan mit Lücke bei Sektor 03 – eine Tür, die auf keinem Plan steht; die Uhr im Raum steht auf 03:17",
            past=2),
}


def start_loc(ep):
    """Startort einer Folge aus der Abstimmung der Vorfolge (None = Folge 1: Notausgang -> Nebelwald)"""
    v, q = VOTES.get(ep - 1), NEXT_QUESTION.get(ep - 1)
    return q["start"][v["result"]] if v and q else None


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
        """Der Gegenstand wird ZUFÄLLIG gezogen (draw.py) – nie passend zum Monster ausgesucht.
        Jede Kombination ist erlaubt; item_role() gibt ihm danach eine sinnvolle Rolle in der Handlung."""
        if self.monster is None:
            raise RuntimeError("Erst das Monster wählen, dann den Gegenstand.")
        if self.item is not None:
            raise SelectionLocked(f"Gegenstand ist bereits gewählt: {self.item}")
        if key not in D.ITEMS:
            raise KeyError(key)
        self.item = key

    def decide(self, point_id, option):
        points = {d["id"]: d for d in decision_points(self.episode)}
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


# ------------------------------------------------------------------ Handlung für JEDE Kombination (Zufallsauswahl)
_PLOT = json.loads((D.DB / "plot.json").read_text())
PLOT, ITEM_ROLES, ITEM_DEFAULT = _PLOT["monsters"], _PLOT["item_roles"], _PLOT["item_default"]


def lure_id(ep):
    return f"e{ep}_lure"


def decision_points(ep):
    """feste Entscheidungen (Folge 1) oder der Standard-Köder jeder weiteren Folge"""
    if ep in DECISIONS:
        return DECISIONS[ep]
    return [dict(id=lure_id(ep), question="WAS TUST DU?", options=("A", "B"),
                 consequence={"A": "Du folgst dem Köder → FAILED.", "B": "Du durchschaust den Köder → Hinweis, Plan → SUCCESS."})]


def item_role(monster, item):
    """Welche Rolle der ZUFÄLLIG gezogene Gegenstand gegen dieses Monster spielt. Reihenfolge:
    1. eine Verknüpfung aus links.json (defeat/escape/info/unlock/distract),
    2. eine Enthüllung aus memory.json (Info über das Monster),
    3. die Standardrolle des Gegenstands (plot.json item_default), für neue Gegenstände die seiner Kategorie.
    Ein Gegenstand 'besiegt' nur, wenn links.json das ausdrücklich sagt – sonst hilft er, Infos zu sammeln oder zu überleben."""
    ls = D.links_for(monster, item)
    if ls:
        return dict(role=ls[0]["role"], how=ls[0]["how"], source="links")
    mem = json.loads((D.DB / "memory.json").read_text())
    for it, mk, f, text in mem["item_reveals"]:
        if it == item and mk == monster:
            return dict(role="info", how=text, source=f"memory:{f}")
    name = D.MONSTERS[monster]["name"]
    if item in ITEM_DEFAULT:
        r = ITEM_DEFAULT[item]
        return dict(role=r["role"], how=r["how"].format(m=name), source="item_default")
    cat = D.ITEMS[item]["category"]                       # neuer Gegenstand ohne eigenen Eintrag
    r = ITEM_ROLES[cat]
    return dict(role=r["role"], how=r["how"].format(m=name), source=f"category:{cat}")


def route(a, b):
    """kürzester Weg zwischen zwei Orten über universe.PATHS (Breitensuche)"""
    prev, todo = {a: None}, [a]
    while todo:
        x = todo.pop(0)
        if x == b:
            break
        for p, q in U.PATHS:
            for u, v in ((p, q), (q, p)):
                if u == x and v not in prev:
                    prev[v] = x
                    todo.append(v)
    out, x = [], b
    while x is not None:
        out.append(x)
        x = prev[x]
    return out[::-1]


def intro_beats():
    """Videoanfang (ab Folge 2 v3, [FB] Kuppel-Labor): Hook im Kuppel-Labor → Monster-Auswahl (Suchlicht über alle
    Kuppeln) → Nahaufnahme/Reaktion → AUSBRUCH → Item-Auswahl → Funktion → Flucht.
    Genau EINE Monster- und EINE Gegenstands-Auswahl; das Ergebnis steht vorher fest (draw.py) und wird nur gezeigt."""
    return [
        _b("hook", "INTRO", "lab"),
        _b("monster_roulette", "INTRO", "lab", select="monster"),
        _b("subject_selected", "INTRO", "lab"),
        _b("breakout", "ESCAPE", "lab"),
        _b("item_roulette", "ESCAPE", "lab", select="item"),
        _b("item_selected", "ESCAPE", "lab"),
        _b("run_to_exit", "ESCAPE", "exit"),
    ]


def plan_generic(st):
    """Beats für jede Monster-Gegenstand-Kombination. Lösbar ist jede Kombination, weil die Schwäche immer über einen
    Hinweis (plot.json weakness_clue) gefunden und am Ort ohne bestimmten Gegenstand genutzt wird (counter).
    Der Gegenstand bekommt seine Rolle aus item_role() und wird mehrfach aktiv eingesetzt."""
    m, i = st.monster, st.item
    pl = PLOT[m]
    role = item_role(m, i)
    use = f"{D.ITEMS[i]['name']}: {role['how']}"
    start = start_loc(st.episode)
    if start:
        return _plan_from_vote(st, start, pl, role, use)
    beats = intro_beats() + [
        _b("forest_arrival", "ESCAPE", "fog_forest"),
        _b("item_first_use", "ESCAPE", "fog_forest", item_use=use, item_role=role["role"]),
        _b("lure", "SURVIVAL", "fog_forest", lure=pl["lure"]["say"]),
        _b("decision_lure", "SURVIVAL", "fog_forest", decision=lure_id(st.episode)),
    ]
    choice = st.decisions.get(lure_id(st.episode))
    if choice is None:
        raise RuntimeError(f"Entscheidung {lure_id(st.episode)} fehlt im Zustand.")
    if choice == "A":
        return beats + [_b("follow_lure", "SURVIVAL", "fog_forest", consequence=pl["lure"]["follow"]),
                        _b("caught", "SURVIVAL", "fog_forest"),
                        _b("ending", "END", "fog_forest", ending="FAILED"),
                        _b("vote", "END", "fog_forest")]
    beats.append(_b("see_through_lure", "SURVIVAL", "fog_forest"))
    here = "fog_forest"

    def go(to, phase):
        nonlocal here
        for loc in route(here, to)[1:]:
            beats.append(_b("travel", phase, loc))
        here = to

    go(pl["weakness_clue"]["loc"], "SURVIVAL")
    beats.append(_b("weakness_clue", "SURVIVAL", here, clue=pl["weakness_clue"]["text"]))
    beats.append(_b("secret_0317", "SECRET", here, clue="03:17 – derselbe Zeitstempel wie beim Ausbruch"))
    beats.append(_b("hunt", "HUNT", here, item_use=f"{D.ITEMS[i]['name']} im Einsatz auf der Flucht ({role['role']})"))
    go(pl["counter"]["loc"], "HUNT")
    beats.append(_b("counter", "FINAL", here, how=pl["counter"]["how"],
                    item_use=f"{D.ITEMS[i]['name']} hilft beim Plan" + (" – und entscheidet ihn" if role["role"] == "defeat" else "")))
    beats.append(_b("ending", "END", here, ending="SUCCESS"))
    beats.append(_b("another_subject", "END", here))
    beats.append(_b("vote", "END", here))
    return beats


def _plan_from_vote(st, start, pl, role, use):
    """Folge ab 2: die Geschichte beginnt dort, wohin die Abstimmung der Vorfolge den Outcast geschickt hat.
    Nach dem Labor-Übergang (das gezogene Monster entkommt) folgt ein Schnitt (cut=True) zum Outcast am Startort.
    Das Kanon-Geheimnis der Folge (SECRET_ROOM) und der Schwächen-Hinweis liegen am Startort – der Hinweis ist also in
    BEIDEN Enden zu sehen (Regel früh, Auflösung am Ende). Der Text des Hinweises kommt unverändert aus plot.json."""
    i, ep = st.item, st.episode
    sec = SECRET_ROOM.get(ep)
    beats = intro_beats() + [
        _b("arrival", "SURVIVAL", start, cut=True),
        _b("item_first_use", "SURVIVAL", start, item_use=use, item_role=role["role"]),
    ]
    if sec:
        beats.append(_b(sec["id"], "SECRET", start, clue=sec["clue"], past=U.HERO["past_clues"][sec["past"]]))
    else:
        beats.append(_b("secret_0317", "SECRET", start, clue="03:17 – derselbe Zeitstempel wie beim Ausbruch"))
    beats += [
        _b("weakness_clue", "SECRET", start, clue=pl["weakness_clue"]["text"]),
        _b("lure", "SURVIVAL", start, lure=pl["lure"]["say"]),
        _b("decision_lure", "SURVIVAL", start, decision=lure_id(ep)),
    ]
    choice = st.decisions.get(lure_id(ep))
    if choice is None:
        raise RuntimeError(f"Entscheidung {lure_id(ep)} fehlt im Zustand.")
    if choice == "A":
        return beats + [_b("follow_lure", "SURVIVAL", start, consequence=pl["lure"]["follow"]),
                        _b("caught", "SURVIVAL", start),
                        _b("ending", "END", start, ending="FAILED"),
                        _b("vote", "END", start)]
    beats += [_b("see_through_lure", "SURVIVAL", start),
              _b("hunt", "HUNT", start, item_use=f"{D.ITEMS[i]['name']} im Einsatz auf der Flucht ({role['role']})")]
    here = start
    for loc in route(here, pl["counter"]["loc"])[1:]:
        beats.append(_b("travel", "HUNT", loc))
        here = loc
    beats.append(_b("counter", "FINAL", here, how=pl["counter"]["how"],
                    item_use=f"{D.ITEMS[i]['name']} hilft beim Plan" + (" – und entscheidet ihn" if role["role"] == "defeat" else "")))
    beats += [_b("ending", "END", here, ending="SUCCESS"), _b("another_subject", "END", here), _b("vote", "END", here)]
    return beats


# ------------------------------------------------------------------ Szenenfolge (Beats)
def _b(bid, phase, loc, **kw):
    return dict(id=bid, phase=phase, loc=loc, **kw)


def plan_episode(st):
    """Beats in Reihenfolge. Felder: id, phase, loc, select (monster|item), item_use, clue, decision, ending."""
    if st.monster is None or st.item is None:
        raise RuntimeError("Monster und Gegenstand müssen gewählt sein.")
    if st.episode != 1 or st.monster not in U.MONSTERS or st.item not in U.ITEMS:
        return plan_generic(st)            # jede andere Kombination: Handlung aus plot.json + item_role()
    beats = [
        *intro_beats(),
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
    if not (st.episode == 1 and st.monster in U.MONSTERS and st.item in U.ITEMS):
        name = D.MONSTERS[st.monster]["name"]
        if st.decisions.get(lure_id(st.episode)) == "A":
            return "FAILED", f"Du bist dem Köder gefolgt: {PLOT[st.monster]['lure']['follow'].lower()}"
        ok = any(b["id"] == "weakness_clue" for b in beats) and any(b["id"] == "counter" for b in beats)
        return ("SUCCESS", f"Schwäche von {name} entdeckt und am Ort genutzt: {PLOT[st.monster]['counter']['how']}") if ok \
            else ("FAILED", "Schwäche nicht entdeckt.")
    if st.decisions.get("e1_lure") == "A":
        return "FAILED", f"Du bist dem Köder gefolgt: {LURES[st.monster]['follow'].lower()}"
    found_weakness = any(b["id"] == "logbook" for b in beats)
    has_counter = (st.monster, st.item) in U.COUNTER
    if found_weakness and has_counter:
        return "SUCCESS", f"Schwäche entdeckt ({U.MONSTERS[st.monster]['weakness']}) und mit {U.ITEMS[st.item]['name']} genutzt."
    return "FAILED", "Schwäche nicht entdeckt."
