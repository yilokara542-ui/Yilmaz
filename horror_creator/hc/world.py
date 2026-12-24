"""Fortlaufende Monsterwelt der Serie k3d (Monster-Gedächtnis + Referenzsystem).

Zustand = Datenbank (videos/_serie/db20/monsters.json) + Folgen-Protokolle (world/k3d/episodes/eNN.json).
Für jedes Monster: Status (in_kammer / frei), Ort, Fähigkeiten, bisherige Taten, aktiv, Beziehungen.
Referenz (Kapitel 16): festes Aussehen jedes 3D-Modells, damit es in jeder Folge gleich bleibt.

  python3 hc/world.py     # prüft die Regeln und schreibt world/k3d/WELTZUSTAND.md + world/k3d/state.json
Regeln:
  R1  Ein Monster ist nur frei, wenn sein Ausbruch in einer Folge GEZEIGT wurde.
  R2  Ein freies Monster verschwindet nie ohne gezeigte Erklärung (Status bleibt frei, Ort = letzter bekannter Ort).
  R3  Pro Folge genau ein neuer Ausbruch; der Cliffhanger nennt das echt gezogene Monster der nächsten Folge.
  R4  Verbrauchte Gegenstände bleiben verbraucht.
  R5  Jedes Monster hat mindestens eine Verbindung (world/k3d/verbindungen.json).
  R6  Staffelplan (world/k3d/staffel1.json) = gespeicherte Ziehung.
  R7  Ab Folge 2 kommt mindestens ein bekanntes, freies Monster vor.
  R8  Die Uhr rückt mit jeder Folge vor (03:17:00 bis 03:18).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
REPO = os.path.abspath(os.path.join(ROOT, ".."))
DB = os.path.join(REPO, "videos", "_serie", "db20")
WDIR = os.path.join(ROOT, "world", "k3d")

# Referenzsystem: feste 3D-Merkmale (Kapitel 16). Änderungen nur mit Freigabe des Nutzers.
REFERENCE = {
    "hero": {"modell": "hc/character.py Preset 'outcast'", "groesse_m": 1.85, "kleidung": "dunkelrote Kapuzenjacke, schwarze Hose",
             "kopf": "runder blasser Kopf, große Augen, Kapuze auf", "farben": ["#7c1820", "#111111", "#e8dfd4"]},
    "widow": {"modell": "hc/widow.py (Widow, scale 0.85)", "groesse_m": "Körper 1,0 m hoch, Beinspanne ca. 2,6 m",
              "merkmale": "glänzend schwarzer Körper, rote Sanduhr auf dem Hinterleib, blasse Frauenmaske mit roten Pupillen, Spitzenschleier",
              "farben": ["#050505", "#d0101a", "#efe8e0"], "2d": "videos/_serie/beasts.py widow (gleiche Merkmale)"},
    # Neuer Look ab v3 (Testaufnahmen vom 24.12.2026, noch nicht freigegeben); die Einträge oben gelten für v1/v2
    "hero_v3": {"modell": "hc/hero_craft.py", "groesse_m": 1.85, "kleidung": "weinroter Filzmantel mit heller Handnaht, Strickpullover, braune Hose, Rucksack mit Rolle",
                "kopf": "geschnitzter Kopf, große dunkle Augen, braunes Haar aus Filzlappen"},
    "hero_v4": {"modell": "hc/hero_plain.py", "groesse_m": 1.70, "vorlage": "assets/referenz/hauptfigur.png", "gilt": "ab 24.12.2026, ersetzt hero und hero_v3",
                "kleidung": "gedämpft blaues Oberteil mit feinen Streifen und V-Ausschnitt, schwarze Hose, schwarze Handschuhe, weiße Schuhe",
                "kopf": "großer runder heller Kopf, zwei kleine schwarze Ovalaugen, Strichmund, dezente Brauen, dunkelblaue Mütze"},
    "widow_v3": {"modell": "hc/widow.py CraftWidow (scale 1.12)", "merkmale": "dunkler Filzkörper mit Nähten, Holzbeine mit Garnbindung, rissige Maske, helle Augen",
                 "2d": "ui/einstieg/build_ui.py (gleiche Farben und Augen)"},
    "hollow_sister": {"modell": "videos/_serie/beasts.py hollow_sister (2D); 3D-Modell erst in Folge 2",
                      "merkmale": "grauer Habit, Schleier, darunter Schwärze, weißer Kragen, gefaltete Hände"},
}


def load_db():
    return json.load(open(os.path.join(DB, "monsters.json"), encoding="utf-8"))["monsters"]


def episodes():
    out = []
    for f in sorted(os.listdir(os.path.join(WDIR, "episodes"))):
        if f.endswith(".json"):
            out.append(json.load(open(os.path.join(WDIR, "episodes", f), encoding="utf-8")))
    return out


def build():
    db = load_db()
    draws = json.load(open(os.path.join(DB, "draws20.json"), encoding="utf-8"))["series"]["k3d"]["episodes"]
    st = {k: dict(name=m["name"], kammer=m["kammer"], status="in_kammer", ort=f"Labor, {m['kammer']}", aktiv=False,
                  faehigkeit=m["faehigkeit"], schwaeche=m["schwaeche"], bewegung=m["bewegung"], sound=m["sound"],
                  taten=[], beziehungen={}, referenz=REFERENCE.get(k)) for k, m in db.items()}
    inv, errors = {}, []
    for ep in episodes():
        n = ep["episode"]
        mk = ep["ausbruch"]["monster"]
        if draws[str(n)]["monster"] != mk:
            errors.append(f"R3 Folge {n}: Ausbruch {mk} passt nicht zur Ziehung {draws[str(n)]['monster']}")
        if not ep["ausbruch"].get("gezeigt"):
            errors.append(f"R1 Folge {n}: Ausbruch von {mk} nicht gezeigt")
        st[mk].update(status="frei", aktiv=True, ausgebrochen_in=n)
        for e in ep["monster_ereignisse"]:
            if e["monster"] in st:
                if st[e["monster"]]["status"] != "frei":
                    errors.append(f"R1 Folge {n}: {e['monster']} handelt, ist aber nicht frei")
                st[e["monster"]]["taten"].append(f"F{n}: {e['was']}")
        for k, v in ep["ende"].items():
            st[k]["ort"], st[k]["aktiv"] = v["ort"], v.get("aktiv", True)
            if v["status"] != "frei" and not v.get("gezeigt"):
                errors.append(f"R2 Folge {n}: {k} verschwindet ohne gezeigte Erklärung")
        for k, v in ep.get("inventar", {}).items():
            if inv.get(k, {}).get("status") == "verbraucht" and v["status"] != "verbraucht":
                errors.append(f"R4 Folge {n}: {k} war verbraucht")
            inv[k] = v
        nx = ep.get("cliffhanger", {}).get("monster")
        if nx and str(n + 1) in draws and draws[str(n + 1)]["monster"] != nx:
            errors.append(f"R3 Folge {n}: Cliffhanger {nx} ist nicht das gezogene Monster der nächsten Folge")
    free = [k for k, v in st.items() if v["status"] == "frei"]
    for a, b, was in json.load(open(os.path.join(WDIR, "verbindungen.json"), encoding="utf-8"))["paare"]:
        st[a]["beziehungen"][b] = st[b]["beziehungen"][a] = was
    for k, m in db.items():                                      # Monster-Memory: alles, was die Akte braucht
        st[k].update(aussehen=m["aussehen"], verhalten=m["persoenlichkeit"], auftritte=[e["episode"] for e in episodes() if e["ausbruch"]["monster"] == k or any(x["monster"] == k for x in e["monster_ereignisse"])])
        if not st[k]["beziehungen"]:
            errors.append(f"R5 {k} hat keine Verbindung zu einem anderen Monster")
    # Staffel: Ziehung, freie Monster und Uhr müssen zusammenpassen
    staffel = json.load(open(os.path.join(WDIR, "staffel1.json"), encoding="utf-8")); frei_bis = []
    uhr = staffel["uhr"]["stand_nach_folge"]
    for f in staffel["folgen"]:
        n = str(f["nr"])
        if n in draws and (draws[n]["monster"], draws[n]["item"]) != (f["monster"], f["item"]):
            errors.append(f"R6 Staffelplan Folge {n}: {f['monster']}/{f['item']} passt nicht zur Ziehung")
        text = " ".join(f["bekannte"])
        if frei_bis and not text:
            errors.append(f"R7 Folge {n}: kein bekanntes Monster kommt vor")
        for k in db:
            if any(t.split(":")[0].find(k) >= 0 for t in f["bekannte"]) and k not in frei_bis:
                errors.append(f"R7 Folge {n}: {k} kommt vor, ist aber noch nicht frei")
        if f["nr"] > 1 and uhr[n] <= uhr[str(f["nr"] - 1)]:
            errors.append(f"R8 Folge {n}: Uhr läuft nicht vorwärts")
        frei_bis.append(f["monster"])
    offen, geklaert = [], []
    for ep in episodes():
        g = ep.get("geheimnisse", {}); geklaert += g.get("geklaert", []); offen += [x for x in g.get("offen", []) if x not in offen]
    n = max([e["episode"] for e in episodes()], default=0)
    memory = dict(ereignisse=[f"F{e['episode']}: {x}" for e in episodes() for x in e.get("ereignisse", [])], hinweise_0317=[f"F{e['episode']}: {x}" for e in episodes() for x in e.get("hinweise_0317", [])],
                  geheimnisse_offen=[x for x in offen if x not in geklaert], geheimnisse_geklaert=geklaert, uhr=f"03:17:{uhr.get(str(n), 0):02d}",
                  staffel=dict(folge=n, von=len(staffel["folgen"]), naechste=next((f["titel"] for f in staffel["folgen"] if f["nr"] == n + 1), None)))
    return dict(monster=st, inventar=inv, frei=free, memory=memory), errors


def write(state):
    json.dump(state, open(os.path.join(WDIR, "state.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    lines = ["# KAMMERWELT 3D (k3d) – Weltzustand", "", "Automatisch erzeugt von `hc/world.py`. Nicht von Hand ändern.", "",
             "| Kammer | Monster | Status | Letzter Ort | Aktiv |", "|---|---|---|---|---|"]
    for k, v in sorted(state["monster"].items(), key=lambda kv: kv[1]["kammer"]):
        lines.append(f"| {v['kammer']} | {v['name']} | {v['status']} | {v['ort']} | {'ja' if v['aktiv'] else 'nein'} |")
    lines += ["", "## Freie Monster", ""]
    for k in state["frei"]:
        v = state["monster"][k]
        lines += [f"### {v['name']} ({v['kammer']})", f"- Fähigkeit: {v['faehigkeit']}", f"- Bewegung: {v['bewegung']}",
                  f"- Letzter bekannter Ort: {v['ort']}", "- Taten:"] + [f"  - {t}" for t in v["taten"]]
        if v.get("referenz"):
            lines.append(f"- Referenz (fest): {json.dumps(v['referenz'], ensure_ascii=False)}")
        lines.append("")
    m = state["memory"]
    lines += ["## Story-Memory", "", f"- Staffel: Folge {m['staffel']['folge']} von {m['staffel']['von']}, als Nächstes: {m['staffel']['naechste']}", f"- Uhr: {m['uhr']}"]
    for titel, k in (("Ereignisse", "ereignisse"), ("Hinweise auf 03:17", "hinweise_0317"), ("Offene Geheimnisse", "geheimnisse_offen"), ("Geklärt", "geheimnisse_geklaert")):
        lines += [f"- {titel}:"] + [f"  - {x}" for x in m[k]]
    lines += ["", "## Verbindungen der Monster", ""] + [f"- {state['monster'][a]['name']} / {state['monster'][b]['name']}: {t}" for a in state["monster"] for b, t in state["monster"][a]["beziehungen"].items() if a < b]
    lines += ["", "## Inventar", ""] + [f"- {k}: {v['status']} ({v.get('grund', '')})" for k, v in state["inventar"].items()]
    lines += ["", "## Referenz Hauptfigur", "", f"- {json.dumps(REFERENCE['hero_v4'], ensure_ascii=False)}", ""]
    open(os.path.join(WDIR, "WELTZUSTAND.md"), "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    state, errors = build()
    for e in errors:
        print("FEHLER", e)
    write(state)
    print(f"Weltzustand: {len(state['frei'])} frei ({', '.join(state['frei'])}), {len(errors)} Fehler")
    sys.exit(1 if errors else 0)
