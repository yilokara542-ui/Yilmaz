"""misst alle Roulette-Grafiken (getBBox in Chromium) -> glyph_boxes.json, und schreibt glyphs_sheet.html zur Sichtprüfung.
python3 measure_glyphs.py  (danach node-Schritt läuft automatisch)"""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "lastnight"))
import glyphs as G, database as D

items = []
for k, m in D.MONSTERS.items():
    svg, drawn = G.monster_glyph(k, f"g{len(items)}", m.get("draw"), m.get("accent", "#ff2a2a"))
    items.append(("monster", k, m["name"], svg, drawn))
for k, it in D.ITEMS.items():
    svg, drawn = G.item_glyph(k, f"g{len(items)}", it.get("draw"))
    items.append(("item", k, it["name_en"], svg, drawn))
cells = "".join(f'<div class="c"><svg id="s{i}" viewBox="-400 -1100 800 1200" width="200" height="300" style="background:#2a1a1e"><g id="m{i}">{svg}</g></svg><p>{n}{"" if d else " ·S"}</p></div>'
                for i, (kind, k, n, svg, d) in enumerate(items))
html = f'<html><body style="background:#111;color:#eee;font:14px sans-serif;margin:0"><div style="display:flex;flex-wrap:wrap;width:1800px">{cells}</div></body></html>'
(HERE / "glyphs_sheet.html").write_text(html.replace('<style', '<x').replace('</style>', '</x>'))
keys = [f"{kind}:{k}" for kind, k, *_ in items]
js = """
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:3000}});
await p.goto('file://'+process.argv[2]);const n=%d;const out=[];
for(let i=0;i<n;i++){out.push(await p.evaluate(i=>{const r=document.getElementById('m'+i).getBBox();return [r.x,r.y,r.width,r.height].map(v=>Math.round(v))},i));}
await p.screenshot({path:process.argv[3],fullPage:true});console.log(JSON.stringify(out));await b.close();})();""" % len(items)
(HERE / ".measure.js").write_text(js)
r = subprocess.run(["node", str(HERE / ".measure.js"), str(HERE / "glyphs_sheet.html"), sys.argv[1] if len(sys.argv) > 1 else "/tmp/glyphs.png"],
                   capture_output=True, text=True, cwd=str(HERE / "../05_lastnight_e01_v2"))
boxes = json.loads(r.stdout.strip().splitlines()[-1])
(HERE / "glyph_boxes.json").write_text(json.dumps(dict(zip(keys, boxes)), indent=0))

print(len(boxes), "Rahmen gemessen")
