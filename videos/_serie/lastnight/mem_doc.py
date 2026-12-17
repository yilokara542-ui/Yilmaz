"""erzeugt MONSTER-MEMORY.md aus memory.py + db/memory.json + save/memory.json (nie von Hand bearbeiten)"""
from pathlib import Path

import database as D
import memory as M

TAG = "JEDES MONSTER HAT EIN GEHEIMNIS. ABER NICHT JEDER ÜBERLEBT, UM ES ZU ENTDECKEN."


def main():
    mem = M.Memory.load()
    L = [f"# THE LAST NIGHT – MONSTER MEMORY\n\n> **{TAG}**\n",
         "Erzeugt von `mem_doc.py`. Daten: `db/memory.json` (Besonderheit, Spuren, Geheimnis, Überlebensstrategie, Enthüllungen der Gegenstände), "
         "Kanon/Datenbank (Fähigkeit, Schwäche, Aussehen), Serien-Speicher `save/memory.json` (was der Zuschauer schon weiß).\n",
         "## 1. So funktioniert es\n",
         "- **Keine zusätzliche Auswahl.** Pro Folge bleibt es bei genau einer Monster- und einer Gegenstandswahl (`story.EpisodeState`). Memory liest nur den Verlauf.",
         "- **Akte nach der Wahl:** Direkt nach „GEWÄHLT“ erscheint kurz die Forschungsakte (Stand VOR der Folge): beim ersten Mal sind BESONDERHEIT `???`, SCHWÄCHE und THREAT LEVEL `UNKNOWN`. Kehrt ein Monster zurück, steht dort `RETURNED`, und alles bereits Bekannte ist ausgefüllt.",
         "- **Besonderheit wird gezeigt, nicht erzählt:** Jedes Monster hat eine `trait_show`-Umsetzung (Animation, Ton oder Überraschungsszene).",
         "- **Endkarte „MONSTER MEMORY UPDATED“:** zeigt, was die Folge freigeschaltet hat. Bei FAILED steht dort: ÜBERLEBENSSTRATEGIE = NICHT GEBORGEN.",
         "- **Nie vergessen:** Der Speicher wird nur ergänzt. Die früheste Folge zählt. Wird eine gespeicherte Folge mit einer anderen Wahl erneut eingetragen, gibt es einen Fehler (`EpisodeConflict`).\n",
         "### Freischalt-Regeln\n", "| Auslöser | Feld(er) |", "|---|---|",
         "| Monster stand im Menü | NAME, KLASSIFIZIERUNG, ERSCHEINUNG |"]
    for b, fs in M.BEAT_UNLOCKS.items():
        L.append(f"| Beat `{b}` (gewähltes Monster) | {', '.join(M.LABEL[f] for f in fs)} |")
    L += ["| Gegenstand im Einsatz + passende Enthüllung | Feld laut `item_reveals` (Text als Beobachtung gespeichert) |",
          "| versteckter Hinweis (stories.json) in dieser Folge, am besuchten Ort | SPUREN |",
          "| Ende SUCCESS | ÜBERLEBENSSTRATEGIE |",
          "| Ende FAILED | ÜBERLEBENSSTRATEGIE bleibt **NICHT GEBORGEN** |",
          "| GEHEIMNIS | nur über Gegenstände oder spätere Folgen, nie im ersten Kontakt |\n",
          "Hintergrund-Felder mit Folgenangabe in `stories.json` (z. B. 03:17-Verbindung) werden erst ab dieser Folge per Beat freigeschaltet.\n",
          "## 2. Besonderheiten (alle einzigartig)\n",
          "| ID | Monster | Besonderheit | Karten-Tag | Zeigen als | Umsetzung im Video |", "|---|---|---|---|---|---|"]
    for k, m in sorted(D.MONSTERS.items(), key=lambda x: x[1]["id"]):
        t = M.TRAITS[k]
        L.append(f'| {m["id"]} | {m["name"]} | {t["trait"]} | {t["trait_tag"]} | {t["trait_show"]["type"]} | {t["trait_show"]["how"]} |')
    L += ["\n## 3. Gegenstände enthüllen\n", "| Gegenstand | Monster | Feld | Was du siehst/hörst |", "|---|---|---|---|"]
    for it, mk, f, text in M.REVEALS:
        L.append(f'| {D.ITEMS[it]["name"]} | {D.MONSTERS[mk]["name"]} | {M.LABEL[f]} | {text} |')
    L += ["\n## 4. Zuschauer-Stand (Serien-Speicher)\n"]
    eps = mem.data["episodes"]
    if not eps:
        L.append("_noch keine Folge gespeichert_\n")
    for e, r in sorted(eps.items(), key=lambda x: int(x[0])):
        L.append(f'- **Folge {e}:** {D.MONSTERS[r["monster"]]["name"]} + {D.ITEMS[r["item"]]["name"]}, Entscheidungen {r["decisions"]}, Ende **{r["ending"]}** (kanonischer Weg)')
    L.append("")
    for k, rec in mem.data["monsters"].items():
        m = D.MONSTERS[k]
        L.append(f'### {m["name"]} · {m["id"]} — Status: {rec.get("status") or "nur gesichtet (Menü)"}\n')
        L += ["| Feld | Stand | seit Folge |", "|---|---|---|"]
        for f, lab, v, ep in M.dossier(k, mem):
            v = " · ".join(v) if isinstance(v, list) else v
            L.append(f"| {lab} | {v} | {ep or '—'} |")
        L.append("")
    L += ["## 5. Vollständige Forschungsakten (Forscher-Sicht, Spoiler)\n"]
    for k, m in sorted(D.MONSTERS.items(), key=lambda x: x[1]["id"]):
        rf = M.research_file(k)
        L.append(f'### {m["name"]} · {m["id"]}\n')
        for f, lab in M.FIELDS:
            v = rf[f]
            v = " · ".join(v) if isinstance(v, list) else v
            L.append(f"- **{lab}:** {v}")
        L.append("")
    L += ["## 6. Neues Monster ergänzen\n",
          "1. Eintrag in `db/monsters.json`, `designs.json`, `stories.json`, `animations.json`, `links.json` (siehe MONSTER-DATENBANK.md).",
          "2. In `db/memory.json → monsters` ergänzen: `trait` (einzigartig, kein Tempo/Stärke/Unsichtbarkeit), `trait_tag`, `trait_show {type, how}`, `traces` (≥2), `secret`, `survival`, `status`, `tags`.",
          "3. Optional `item_reveals` ergänzen.",
          "4. `python3 memory.py` und `python3 -m unittest test_db test_story test_memory` ausführen, danach `python3 mem_doc.py`.",
          "5. Nach dem Veröffentlichen einer Folge: `python3 memory.py --record ../../<folge>/episode.json`, um den kanonischen Weg zu speichern.\n"]
    Path(__file__).with_name("MONSTER-MEMORY.md").write_text("\n".join(L) + "\n")
    print("MONSTER-MEMORY.md", len(L))


if __name__ == "__main__":
    main()
