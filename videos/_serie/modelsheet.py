#!/usr/bin/env python3
"""Modellblatt der Serie: alle Monster, Gegenstände und die Spielfigur nebeneinander -> modelsheet.html / modelsheet.png"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import cast as C
import film as F

W, H = 2400, 1500
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
     f'<rect width="{W}" height="{H}" fill="#101119"/>',
     '<text x="60" y="80" font-family="Montserrat" font-weight="900" font-size="54" fill="#fff">GRUSEL ZIEHUNG <tspan fill="#ff2a2a">· SERIEN-CAST</tspan></text>']
base = 1040
xs = [170, 470, 800, 1110, 1390, 1650]
for i, k in enumerate(C.ORDER):
    m = C.MONSTERS[k]
    s = 0.62
    o.append(f'<g transform="translate({xs[i]},{base}) scale({s})">{C.monster(k, "m"+k, **({"eyes": False} if k == "hollow" else {}))}</g>')
    o.append(f'<text x="{xs[i]}" y="{base+70}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="{m["accent"]}">{m["name"].replace("THE ", "")}</text>')
    for j, line in enumerate(m["ability"].split(". ")):
        o.append(f'<text x="{xs[i]}" y="{base+104+j*22}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="15" fill="#c8ccd6">{line}</text>')
o.append(f'<g transform="translate(1930,{base}) scale(0.62)">{F.hero("hero")}</g>')
o.append(f'<text x="1930" y="{base+70}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="38" fill="#7f9fd6">DU</text>')
o.append(f'<g transform="translate(2220,{base}) scale(0.62)">{F.hero("hero2", hold='<g transform="scale(0.42)">' + C.lantern("hl", top_origin=True) + "</g>")}</g>')
for i, k in enumerate(("mirror", "lantern", "timekeeper", "mask")):
    it = C.ITEMS[k]
    x = 230 + i * 560
    o.append(f'<g transform="translate({x},1300) scale(0.42)">{C.item(k, "i"+k)}</g>')
    o.append(f'<text x="{x+110}" y="1300" font-family="Montserrat" font-weight="900" font-size="28" fill="{it["accent"]}">{it["name"].replace("THE ", "")}</text>')
o.append('</svg>')
css = ("@font-face{font-family:Montserrat;font-weight:800;src:url(../03_hollow_laterne/assets/montserrat-latin-800-normal.woff2)}"
       "@font-face{font-family:Montserrat;font-weight:900;src:url(../03_hollow_laterne/assets/montserrat-latin-900-normal.woff2)}body{margin:0}")
(HERE / "modelsheet.html").write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(o)}</body></html>")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});
await p.goto('file://{HERE}/modelsheet.html');await p.waitForTimeout(300);await p.screenshot({{path:'{HERE}/modelsheet.png'}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
print("ok")
