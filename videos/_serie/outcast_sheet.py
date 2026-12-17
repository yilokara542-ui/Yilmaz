#!/usr/bin/env python3
"""Character Reference THE OUTCAST -> outcast_reference.png (verbindliche Vorlage für jede Szene)
   und Licht-/Perspektiv-Test -> outcast_lighttest.png.
   Alles kommt aus outcast.py (einzige Zeichnung der Figur)."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import outcast as O

FONT = ("@font-face{font-family:Montserrat;font-weight:900;src:url(../03_hollow_laterne/assets/montserrat-latin-900-normal.woff2)}"
        "@font-face{font-family:Montserrat;font-weight:800;src:url(../03_hollow_laterne/assets/montserrat-latin-800-normal.woff2)}body{margin:0;background:#0b0b10}")


def txt(x, y, s, size=40, col="#e8ebf2", anchor="middle", w=900):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Montserrat" font-weight="{w}" font-size="{size}" fill="{col}">{s}</text>'


def crop(x, y, w, h, vb, inner, bg="#14151c"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{bg}" stroke="#2b2e3a" stroke-width="3"/>'
            f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner}</svg>')


def shoot(name, svg, W, H):
    html = HERE / f"{name}.html"
    html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONT}</style></head><body>{svg}</body></html>")
    js = (f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});"
          f"await p.goto('file://{html}');await p.waitForTimeout(400);await p.screenshot({{path:'{HERE}/{name}.png'}});await b.close();}})();")
    subprocess.run(["node", "-e", js], check=True)
    html.unlink()
    print(HERE / f"{name}.png")


def reference():
    W, H = 2400, 3560
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#0b0b10"/>',
         txt(W / 2, 120, "THE OUTCAST", 110, "#c8303a"),
         txt(W / 2, 190, "CHARACTER REFERENCE · THE LAST NIGHT – 03:17 AM · VERBINDLICH FÜR JEDE SZENE", 34, "#8a90a0", w=800)]
    # Reihe 1: Front, Seite, Rücken, Ganzkörper mit Maß
    vb = "-130 -800 260 830"
    cols = [("FRONT", O.outcast("rf", "neutral")), ("SEITE (rechts)", O.outcast_side("rs", "neutral")),
            ("RÜCKEN", O.outcast("rb", "neutral", back=True)), ("GANZKÖRPER + ITEM", O.outcast("rg", "determined", hold=_tracker()))]
    for i, (lab, inner) in enumerate(cols):
        x = 60 + i * 575
        o.append(crop(x, 250, 535, 1700, vb, inner))
        o.append(txt(x + 267, 1910, lab, 38, "#e8ebf2"))
    # Maßlinien auf dem Ganzkörper
    o.append(txt(1785, 290, "760 = 7 Köpfe · Kopf 1/7", 26, "#8a90a0", w=800))
    # Reihe 2: Gesicht groß + Erkennungszeichen
    o.append(crop(60, 2000, 1100, 1100, "-66 -750 132 150", O.outcast("rc", "neutral"), bg="#16101a"))
    o.append(txt(610, 3150, "NAHAUFNAHME GESICHT", 38))
    notes = ["ERKENNUNGSZEICHEN", "1  DUNKELROTE KAPUZENJACKE (#7c1820), KAPUZE MEIST AUF",
             "2  NARBE DURCH SEINE RECHTE AUGENBRAUE (Bild links),", "    senkrecht, 2 feine Querstriche, Braue geteilt",
             "", "FEST – NIE ÄNDERN", "· zerzauste schwarze Haare, Strähnen ins Gesicht",
             "  (lange Strähne über dem linken Auge, Narbe frei)", "· helle, leicht blasse Haut",
             "· dunkle, müde Augen mit halb bedeckter Iris", "· schwarzes Shirt unter offener Jacke",
             "· dunkle Hose, schwarze Schuhe, keine Accessoires", "· schlank, natürliche Proportionen",
             "· dunkle 2D-Illustration, feine Kontur,", "  Zellschatten, Licht von links oben"]
    for k, n in enumerate(notes):
        head = n in ("ERKENNUNGSZEICHEN", "FEST – NIE ÄNDERN")
        o.append(txt(1220, 2060 + k * 62, n, 40 if head else 31, "#c8303a" if head else "#d6d9e2", anchor="start", w=900 if head else 800))
    # Farbpalette
    for k, (n, c) in enumerate(O.COLORS.items()):
        x, y = 1220 + (k % 6) * 190, 3060 + (k // 6) * 200
        o.append(f'<rect x="{x}" y="{y}" width="150" height="110" rx="12" fill="{c}" stroke="#3a3d4a" stroke-width="3"/>')
        o.append(txt(x + 75, y + 145, n.upper(), 20, "#9aa0b0", w=800))
        o.append(txt(x + 75, y + 172, c, 20, "#6c7180", w=800))
    o.append("</svg>")
    shoot("outcast_reference", "".join(o), W, H)


def expressions():
    W, H = 2400, 1500
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#0b0b10"/>',
         txt(W / 2, 110, "THE OUTCAST · GESICHTSAUSDRÜCKE (subtil – er schreit nicht)", 60, "#c8303a")]
    for i, (k, lab) in enumerate(O.EXPR_DE.items()):
        x, y = 60 + (i % 4) * 580, 170 + (i // 4) * 660
        o.append(crop(x, y, 540, 560, "-70 -752 140 156", O.outcast(f"x{i}", k)))
        o.append(txt(x + 270, y + 615, lab, 38))
    o.append("</svg>")
    shoot("outcast_expressions", "".join(o), W, H)


def _tracker():
    sys.path.insert(0, str(HERE))
    import cast as C
    return f'<g transform="translate(0,{-190 * 0.3:.0f}) scale(0.3)">{C.item("tracker", "trk")}</g>'


def lighttest():
    """6 Licht-/Kamera-Situationen der Serie mit derselben Figur"""
    W, H = 2400, 2900
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#0b0b10"/>',
         '<defs><radialGradient id="lr" cx="50%" cy="20%" r="80%"><stop offset="0" stop-color="#ff2a2a" stop-opacity=".55"/><stop offset="1" stop-color="#200004" stop-opacity=".0"/></radialGradient>'
         '<radialGradient id="lm" cx="80%" cy="10%" r="90%"><stop offset="0" stop-color="#9fb8ff" stop-opacity=".35"/><stop offset="1" stop-color="#05070f" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="lf" cx="50%" cy="40%" r="40%"><stop offset="0" stop-color="#fff6d0" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="lg" cx="60%" cy="62%" r="45%"><stop offset="0" stop-color="#5dff9a" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></linearGradient></defs>',
         txt(W / 2, 110, "THE OUTCAST · LICHT- UND PERSPEKTIV-TEST", 64, "#c8303a")]
    panels = [
        ("LABOR · ROTER ALARM · TOTALE", "#16070a", "-262 -818 524 864", O.outcast("t1", "focused"), "lr", "multiply"),
        ("WALD · MONDLICHT · NEBEL", "#0a0f1c", "-262 -818 524 864", O.outcast("t2", "suspicious"), "lm", None),
        ("TASCHENLAMPE · HALBNAH", "#08080a", "-110 -790 220 300", O.outcast("t3", "fear"), "lf", None),
        ("ITEM-LICHT (TRACKER) · NAH VON UNTEN", "#050807", "-70 -760 140 190", O.outcast("t4", "determined"), "lg", None),
        ("VON HINTEN · UMDREHEN", "#0c0d14", "-262 -818 524 864", O.outcast("t5", "neutral", back=True), "lm", None),
        ("PROFIL · DUNKELHEIT, NUR KANTE", "#040406", "-110 -790 220 300", O.outcast_side("t6", "shock"), None, "dark"),
    ]
    for i, (lab, bg, vb, inner, light, mode) in enumerate(panels):
        x, y = 60 + (i % 3) * 780, 170 + (i // 3) * 1340
        w, h = 740, 1220
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{bg}" stroke="#2b2e3a" stroke-width="3"/>')
        cid = f"cl{i}"
        o.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/></clipPath><g clip-path="url(#{cid})">')
        if i == 3:      # Untersicht: Figur leicht schräg nach oben gekippt
            inner = f'<g transform="rotate(-6 0 -680)">{inner}</g>'
        o.append(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{inner}</svg>')
        if mode == "dark":
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#000" opacity=".62"/>'
                     f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#lr)" opacity=".7" style="mix-blend-mode:screen"/>')
        else:
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#dk)"/>')
            if light:
                o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{light})" style="mix-blend-mode:screen"/>')
        o.append('</g>')
        o.append(txt(x + w / 2, y + h + 60, lab, 32))
    o.append("</svg>")
    shoot("outcast_lighttest", "".join(o), W, H)


if __name__ == "__main__":
    reference()
    expressions()
    lighttest()
