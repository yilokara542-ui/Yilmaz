"""Weltkarte als PNG: python3 map.py (Stand = Weltzustand nach der letzten Folge in episodes/)."""
import os, subprocess, sys
import world as W
POS = {"labor": (300, 760), "notausgang": (300, 600), "wald": (300, 450), "lichtung": (160, 330), "huette": (160, 190),
       "waldstrasse": (470, 260), "dorf": (680, 260), "tankstelle": (880, 190), "schule": (720, 430),
       "stadt": (1060, 260), "krankenhaus": (1060, 520), "tunnel": (720, 680), "zentrum": (1000, 760)}
MCOL = {"weeping_girl": "#9fc4d8", "crawler": "#ff8a2a", "laughing_man": "#ff2a2a"}
def svg(w, title):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="900" font-family="Montserrat,Arial" >',
           '<rect width="1240" height="900" fill="#0b0f1a"/>',
           f'<text x="40" y="60" fill="#fff" font-size="30" font-weight="900">KAMMERWELT · WELTKARTE</text>',
           f'<text x="40" y="92" fill="#ff8a2a" font-size="18" font-weight="700">{title}</text>',
           '<rect x="40" y="700" width="560" height="170" rx="8" fill="#1a1010" opacity=".5"/>',
           '<text x="56" y="860" fill="#7a5a5a" font-size="14">UNTER DER ERDE</text>']
    for a, b in W.PATHS:
        (x1, y1), (x2, y2) = POS[a], POS[b]
        dash = ' stroke-dasharray="8 8"' if "tunnel" in (a, b) else ""
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#3a4560" stroke-width="5"{dash}/>')
    h = w["hero"]["location"]
    for k, (x, y) in POS.items():
        o = w["locations"][k]
        col = {"intakt": "#5a8cff", "beschädigt": "#ff8a2a", "zerstört": "#ff2a2a"}.get(o["state"], "#555")
        seen = bool(o["visited"])
        out.append(f'<circle cx="{x}" cy="{y}" r="26" fill="{"#16203a" if seen else "#0f1320"}" stroke="{col if seen else "#33384a"}" stroke-width="4"/>')
        out.append(f'<text x="{x}" y="{y + 50}" fill="{"#e8ebf2" if seen else "#5a6075"}" font-size="17" font-weight="800" text-anchor="middle">{W.LOCATIONS[k][0].upper()}</text>')
        if o["visited"]:
            out.append(f'<text x="{x}" y="{y + 70}" fill="#8a93a8" font-size="13" text-anchor="middle">besucht: {", ".join("F" + str(v) for v in o["visited"])}</text>')
        if k == h:
            out.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#c81e2a" stroke="#fff" stroke-width="3"/>')
    n = {}
    for mid, m in w["monsters"].items():
        if m["status"] == "aktiv" and m["last_seen"]:
            loc = m["last_seen"]["location"]; i = n.get(loc, 0); n[loc] = i + 1
            x, y = POS[loc]; x += 40 + i * 0; y += -30 + i * 26
            out.append(f'<rect x="{x}" y="{y - 16}" width="{14 + 10 * len(m["name"])}" height="22" rx="4" fill="{MCOL.get(mid, "#b07cff")}"/>')
            out.append(f'<text x="{x + 7}" y="{y}" fill="#000" font-size="14" font-weight="900">{m["kammer"]} {m["name"].replace("THE ", "")}</text>')
    out.append('<circle cx="60" cy="130" r="9" fill="#c81e2a" stroke="#fff" stroke-width="2"/><text x="78" y="135" fill="#ccc" font-size="15">THE OUTCAST</text>')
    out.append('<text x="230" y="135" fill="#ccc" font-size="15">Rahmen: blau intakt · orange beschädigt · rot zerstört · grau unbekannt · Etikett = Monster zuletzt gesehen</text>')
    out.append('</svg>')
    return "\n".join(out)
def main():
    for n in sorted(W.load_episodes() and [e["episode"] for e in W.load_episodes()]):
        w = W.build("m07", n)
        st = next(e for e in W.load_episodes() if e["episode"] == n).get("status")
        p = os.path.join(W.HERE, f"weltkarte_nach_f{n:02d}.svg")
        open(p, "w").write(svg(w, f"STAND NACH FOLGE {n} ({st.upper()}) · {sum(m['status'] != 'in_kammer' for m in w['monsters'].values())} MONSTER FREI"))
        js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1240,height:900}}}});await p.goto('file://{p}');await p.screenshot({{path:'{p[:-4]}.png'}});await b.close();}})();"""
        subprocess.run(["node", "-e", js], check=True)
        os.remove(p)
        print("→", os.path.basename(p[:-4]) + ".png")
main()
