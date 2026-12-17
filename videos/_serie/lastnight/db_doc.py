"""Erzeugt MONSTER-DATENBANK.md aus db/*.json (nie von Hand bearbeiten – die JSON-Dateien sind die Quelle).
python3 db_doc.py"""
from pathlib import Path

import database as D
import universe as U

OUT = Path(__file__).with_name("MONSTER-DATENBANK.md")
ROLE_DE = {"defeat": "besiegt", "escape": "Flucht", "info": "Info", "unlock": "öffnet Weg", "distract": "lenkt ab"}


def loc(k):
    return U.SHORT.get(k, k)


def main():
    o = ["# THE LAST NIGHT – 03:17 AM · Monster-Datenbank & Survival-Inventar", "",
         "> Automatisch erzeugt aus `videos/_serie/lastnight/db/*.json` mit `python3 db_doc.py`. Nicht von Hand bearbeiten.",
         "> Bild-Prompts sind **nur Prompts** – damit wurde nichts erzeugt. Fertig gezeichnet (cast.py) sind die Monster mit „Zeichnung: ✔“.", ""]
    ms = sorted(D.MONSTERS.values(), key=D._id_num)
    its = sorted(D.ITEMS.values(), key=lambda i: i["id"])
    new_m = sum(not m["canon"] for m in ms)
    new_i = sum(not i["canon"] for i in its)
    o += [f"**Umfang:** {len(ms)} Monster ({new_m} neu, 4 Kanon) · {len(its)} Gegenstände ({new_i} neu, 4 Kanon) · {len(D.LINKS)} Monster-Gegenstand-Verknüpfungen · "
          f"ID 005 reserviert ({D.RESERVED_IDS.get('005', '')}).", ""]
    # Übersicht
    o += ["## Übersicht Monster", "", "| ID | Name | Kategorie | Fähigkeit | Schwäche | Gefahr | Lebensraum | Zeichnung |", "|---|---|---|---|---|---|---|---|"]
    for m in ms:
        c = D.CATEGORIES["monster"][m["category"]]["name"]
        o.append(f"| {m['id']} | **{m['name']}** | {c} | {m['ability']} | {m['weakness']} | {'●' * int(m['danger'])} | {loc(m['habitat']['loc'])} | {'✔ ' + m['draw'] if m.get('draw') else '– (Prompt)'} |")
    o += ["", "## Kategorien", ""]
    for k, c in D.CATEGORIES["monster"].items():
        names = ", ".join(m["name"] for m in ms if m["category"] == k)
        o += [f"- **{c['name']}** ({c['de']}): {c['visual']}. *{c['traits']}.* → {names}"]
    # Monster im Detail
    o += ["", "## Monster im Detail", ""]
    for m in ms:
        k = m["key"]
        f = D.full_monster(k)
        s, a, d = f["story"], f["anim"], f["design"]
        cat = D.CATEGORIES["monster"][m["category"]]
        snd = m["sound"] if isinstance(m["sound"], list) else [m["sound"]]
        o += [f"### {m['id']} · {m['name']} ({cat['name']}){'  · Kanon' if m['canon'] else ''}", "",
              f"| | |", "|---|---|",
              f"| Aussehen | {m['look']} |", f"| Größe | {m['size_vs_hero']} |",
              f"| Fähigkeit | **{m['ability']}** {m.get('ability_long', '')} |", f"| Schwäche | {m['weakness']} |",
              f"| Bewegung | {m['movement']} |", f"| Sounds | {' · '.join(snd)} |", f"| Jagdweise | {m['hunt']} |",
              f"| Erster Auftritt | {a['first']} |", f"| Ort in der Natur | {loc(m['habitat']['loc'])} – {m['habitat']['detail']} |",
              f"| Versteckter Hinweis | {s['clue']['text']} ({loc(s['clue']['where'])}, Folge {s['clue']['ep']}) |",
              f"| Animationen | Ruhe: {a['idle']} · Jagd: {a['hunt']} · Schwäche: {a['weak']} |", ""]
        o += ["**Geschichte** (Folge = wann der Zuschauer es erfährt):", ""]
        for q, label in D.STORIES["questions"].items():
            o.append(f"- *{label}* {s[q]['text']} — Folge {s[q]['ep']}")
        o += ["", "**Gegenstände, die helfen:**", ""]
        for l in f["items"]:
            o.append(f"- {D.ITEMS[l['item']]['name']} ({ROLE_DE[l['role']]}): {l['how']}")
        o += ["", "**Bild-Prompt:**", "", f"> {D.prompt(k)}", ""]
    # Gegenstände
    o += ["## Survival-Inventar", "", "| ID | Gegenstand | Kategorie | Funktion | Nachteil | hilft gegen |", "|---|---|---|---|---|---|"]
    for it in its:
        c = D.CATEGORIES["item"][it["category"]]["name"]
        who = ", ".join(D.MONSTERS[l["monster"]]["name"].replace("THE ", "") for l in D.links_for(item=it["key"]))
        o.append(f"| {it['id']} | **{it['name']}** | {c} | {it['function']} | {it['drawback']} | {who} |")
    o += ["", "### Gegenstände im Detail", ""]
    for it in its:
        an = D.ANIMATIONS["items"][it["key"]]
        env = "; ".join(f"{loc(e['loc'])}: {e['effect']}" for e in it["env"])
        o += [f"**{it['id']} · {it['name']}**{'  · Kanon' if it['canon'] else ''}{'  · Zeichnung ✔' if it.get('draw') else ''}  ",
              f"Aussehen: {it['look']}  ", f"Beschreibung: {it['description']}  ", f"Funktion: {it['function']}  ",
              f"In der Geschichte: {it['story_use']}  ", f"Nachteil: {it['drawback']}  ", f"Sound: {it['sound']}  ",
              f"Inventar-Animation: {an['inv']} · Einsatz: {an['use']}  ", f"Umgebung: {env}", ""]
    # System
    o += ["## Monster-Gegenstand-System", "",
          "- Das Monster wird **zuerst** gewählt (einmal pro Folge). Danach baut `database.item_pool(monster)` das **eine** Gegenstands-Menü "
          "aus 4 Gegenständen, die alle gegen dieses Monster helfen, möglichst mit verschiedenen Rollen.",
          "- Rollen: " + " · ".join(f"**{ROLE_DE[r]}** = {t}" for r, t in D.ROLES.items()) + ".",
          "- Nicht jeder Gegenstand besiegt: Manche liefern nur Information, öffnen einen Weg oder kaufen Zeit.",
          "- `story.EpisodeState` sperrt beide Auswahlen nach dem ersten Mal (`SelectionLocked`) und lehnt Gegenstände ab, die gegen das gewählte Monster nicht helfen.",
          "- `database.selection_pool(folge, used=…)` liefert das eine Monster-Menü: 4 Monster aus verschiedenen Kategorien, ohne bereits benutzte. Mit `require_drawing=True` nur fertig gezeichnete Monster.",
          ""]
    # Hinweise je Folge
    o += ["## Hinweise je Folge (verteilt)", ""]
    for ep in range(1, 17):
        r = D.reveals(ep)
        if r:
            o.append(f"- **Folge {ep}:** " + " · ".join(f"{D.MONSTERS[x['monster']]['name'].replace('THE ', '')}: {x['text']}" for x in r if x["field"] == "clue")
                     + f" ({len(r)} Enthüllungen)")
    OUT.write_text("\n".join(o) + "\n")
    print(OUT, len(o), "Zeilen")


if __name__ == "__main__":
    main()
