"""Designbogen der 20 Monster + 20 Gegenstände (PNG) – rendert mit Playwright.
    python3 beasts_sheet.py [monsters|items|both] [out_dir]"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "db20"))
import beasts as B  # noqa
import db20 as D  # noqa

FONT = (HERE.parent / "11_lastnight_e04" / "assets")


def font_css():
    css = ""
    for f in sorted(FONT.glob("*.woff2")):
        name = f.stem
        css += f'@font-face{{font-family:"{name}";src:url("{f.as_uri()}");}}'
    return css


def cell_monster(k, w=420, h=560):
    m = D.MONSTERS[k]
    bw, bh = B.SIZE[k]
    s = min((w - 40) / bw, (h - 150) / bh)
    pal = "".join(f'<rect x="{20 + i * 34}" y="{h - 48}" width="28" height="18" fill="{c.split()[0]}" stroke="#000" stroke-width="2"/>' for i, c in enumerate(m["palette"]))
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><radialGradient id="bg{k}" cx=".5" cy=".55" r=".7"><stop offset="0" stop-color="#2a2f3c"/><stop offset="1" stop-color="#0b0c10"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#bg{k})"/>'
            f'{B.fitted(k, "m" + k + "_", w / 2, h - 80, w - 40, h - 150)[0]}'
            f'<text x="20" y="34" font-family="Montserrat,Arial" font-weight="900" font-size="22" fill="#ff3a3a">{m["kammer"]}</text>'
            f'<text x="20" y="62" font-family="Montserrat,Arial" font-weight="900" font-size="24" fill="#fff">{m["name"]}</text>'
            f'<text x="{w - 20}" y="34" font-family="Montserrat,Arial" font-weight="800" font-size="18" text-anchor="end" fill="#ffcf40">{"▲" * m["bedrohung"]}</text>'
            f'{pal}</svg>')


def page(cells, cols, title):
    return (f'<html><head><style>{font_css()}body{{margin:0;background:#06070a;color:#fff;font-family:Montserrat,Arial}}'
            f'h1{{margin:0;padding:24px 28px 8px;font-weight:900;font-size:40px}} h1 b{{color:#ff3a3a}}'
            f'.g{{display:grid;grid-template-columns:repeat({cols},auto);gap:8px;padding:16px 28px 28px}}</style></head>'
            f'<body><h1>{title}</h1><div class="g">{"".join(cells)}</div></body></html>')


def render(html, out, w, h):
    import subprocess
    tmp = Path(out).with_suffix(".html")
    tmp.write_text(html)
    js = (f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();"
          f"const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('{tmp.as_uri()}');"
          f"await p.waitForTimeout(500);await p.screenshot({{path:'{out}',fullPage:true}});await b.close();}})();")
    subprocess.run(["node", "-e", js], check=True)
    tmp.unlink()


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "both"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "db20"
    if what in ("monsters", "both"):
        cells = [cell_monster(k) for k in D.M_ORDER]
        render(page(cells, 5, 'THE LAST NIGHT · <b>20 KAMMERN</b> · MONSTER-DESIGNBOGEN'), out / "DESIGNBOGEN-MONSTER.png", 2200, 2400)
    if what in ("items", "both"):
        import relics as R  # noqa
        cells = [R.cell(k) for k in D.I_ORDER]
        render(page(cells, 5, 'THE LAST NIGHT · <b>INVENTAR</b> · 20 GEGENSTÄNDE'), out / "DESIGNBOGEN-ITEMS.png", 2200, 1800)
    print("ok")
