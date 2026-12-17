#!/usr/bin/env python3
"""Bild-Übersicht der Monster-Datenbank -> MONSTER-INDEX.png (gezeichnete Monster mit Figur, die übrigen als 'nur Prompt')."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import cast as C           # noqa: E402
import database as D       # noqa: E402

COLS, CW, CH, GAP, TOP = 3, 340, 560, 10, 170
ms = sorted(D.MONSTERS.values(), key=D._id_num)
rows = -(-len(ms) // COLS)
W, H = 1080, TOP + rows * (CH + GAP) + 40
FONT = "font-family='Montserrat' font-weight='900'"


def wrap(t, n):
    out, cur = [], ""
    for w in t.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    return out + ([cur] if cur else [])


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', f'<rect width="{W}" height="{H}" fill="#0b0c10"/>',
     f"<text x='40' y='80' {FONT} font-size='46' fill='#fff'>MONSTER-DATENBANK <tspan fill='#ff2a2a'>· 03:17 AM</tspan></text>",
     f"<text x='42' y='122' {FONT} font-size='20' fill='#9aa0b0' letter-spacing='2'>{len(ms)} MONSTER · 8 KATEGORIEN · 005 RESERVIERT · ✔ = GEZEICHNET</text>"]
for n, m in enumerate(ms):
    x = 20 + (n % COLS) * (CW + GAP)
    y = TOP + (n // COLS) * (CH + GAP)
    cat = D.CATEGORIES["monster"][m["category"]]
    col = cat["accent"]
    o.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="18" fill="#14151c" stroke="{col}" stroke-width="3"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{CW}" height="44" rx="18" fill="{col}"/><rect x="{x}" y="{y + 26}" width="{CW}" height="18" fill="{col}"/>')
    o.append(f"<text x='{x + 16}' y='{y + 31}' {FONT} font-size='20' fill='#0b0c10'>{m['id']}</text>")
    o.append(f"<text x='{x + CW - 14}' y='{y + 30}' text-anchor='end' {FONT} font-size='14' fill='#0b0c10'>{cat['name']}</text>")
    base = y + 360
    o.append(f'<ellipse cx="{x + CW / 2}" cy="{base}" rx="110" ry="14" fill="#000" opacity=".5"/>')
    draw = m.get("draw")
    if draw:
        kind = C.ALIAS.get(m["key"], draw) if m["key"] in C.ALIAS else draw
        h = C.MONSTERS.get(kind, C.MONSTERS.get(m["key"], {})).get("height", 1150)
        s = min(0.27, 300 / h)
        kw = {"eyes": True} if kind == "hollow" else {}
        o.append(f'<g transform="translate({x + CW / 2},{base}) scale({s:.3f})">{C.monster(kind, "s" + m["key"], **kw)}</g>')
        o.append(f"<text x='{x + CW - 16}' y='{y + 76}' text-anchor='end' {FONT} font-size='26' fill='{col}'>✔</text>")
    else:
        o.append(f"<text x='{x + CW / 2}' y='{base - 90}' text-anchor='middle' {FONT} font-size='150' fill='{col}' opacity='.25'>?</text>")
        o.append(f"<text x='{x + CW / 2}' y='{base - 20}' text-anchor='middle' {FONT} font-size='16' fill='#6a7186' letter-spacing='2'>NUR PROMPT</text>")
    name = m["name"].replace("THE ", "")
    o.append(f"<text x='{x + CW / 2}' y='{base + 52}' text-anchor='middle' {FONT} font-size='{34 if len(name) <= 11 else 26}' fill='#fff'>{name}</text>")
    o.append(f"<text x='{x + CW / 2}' y='{base + 80}' text-anchor='middle' {FONT} font-size='15' fill='{col}' letter-spacing='2'>{m['menu_tag']}</text>")
    for j, ln in enumerate(wrap(m["ability"], 27)[:3]):
        o.append(f"<text x='{x + CW / 2}' y='{base + 112 + j * 22}' text-anchor='middle' font-family='Montserrat' font-weight='800' font-size='16' fill='#c8ccd6'>{ln}</text>")
    o.append(f"<text x='{x + CW / 2}' y='{y + CH - 18}' text-anchor='middle' font-family='Montserrat' font-weight='800' font-size='15' fill='#ff2a2a'>{'●' * int(m['danger'])}<tspan fill='#3a3f4c'>{'●' * (5 - int(m['danger']))}</tspan></text>")
o.append("</svg>")
fonts = HERE.parents[1] / "05_lastnight_e01_v2" / "assets"
css = (f"@font-face{{font-family:Montserrat;font-weight:800;src:url(file://{fonts}/montserrat-latin-800-normal.woff2)}}"
       f"@font-face{{font-family:Montserrat;font-weight:900;src:url(file://{fonts}/montserrat-latin-900-normal.woff2)}}body{{margin:0}}")
html = HERE / "MONSTER-INDEX.html"
html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(o)}</body></html>")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});
await p.goto('file://{html}');await p.waitForTimeout(500);await p.screenshot({{path:'{HERE}/MONSTER-INDEX.png'}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
html.unlink()
print("ok", W, H)
