#!/usr/bin/env python3
"""Einzelbild THE SLEEPWALKER (Spielfigur-Variante) -> sleepwalker.png (1080x1920, dunkler Hintergrund)"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import film as F

W, H = 1080, 1920
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#1a1c27"/>'
       f'<g transform="translate(540,1560) scale(1.55)">{F.sleepwalker("sw")}</g>'
       '<text x="540" y="1720" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="#d0313b">THE SLEEPWALKER</text></svg>')
css = ("@font-face{font-family:Montserrat;font-weight:900;src:url(../03_hollow_laterne/assets/montserrat-latin-900-normal.woff2)}body{margin:0}")
(HERE / "sleepwalker.html").write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{svg}</body></html>")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});
await p.goto('file://{HERE}/sleepwalker.html');await p.waitForTimeout(300);await p.screenshot({{path:'{HERE}/sleepwalker.png'}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
print("ok")
