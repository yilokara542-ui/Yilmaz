"""KAMMERWELT – kurzer 2D-Einstieg (5,2 s) nach dem Feedback vom 24.12.2026.

0,0 ganze Wand · 0,35–3,0 Licht springt (gespeicherte Ziehung, gleiche Folge wie bisher, nur schneller) · 3,0 Stopp K-13
· 3,15 Zoom · 3,8 / 4,15 / 4,5 drei Schläge, Glas springt · 5,2 weißer Übergang in die 3D-Welt. Danach nie wieder Kammer.
Die Zeichnung der Widow bekommt nur hier Farben und Augen des Handcrafted-Modells (beasts.py bleibt unverändert).

  python3 ui/einstieg/build_ui.py && (cd ui/einstieg && npx --yes hyperframes@0.10.46 render -o renders/ui.mp4)
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "k3d_e01"))
import build_ui as U  # noqa: E402

B, K = U.B, U.K
B.WI.update(blk="#33201c", gl="#6d4a3d", red="#8e2f28", mask="#cdbd9b")
_alt = B.FUNCS["widow"]


def widow(p):
    """Filz statt Lack, helle Augen, Nähte über dem Hinterleib"""
    s = _alt(p)
    a = s.index(f'<g id="{p}ey">'); b = s.index(f'<g id="{p}vl">', a)
    lid = B.ST("M-36,-490 Q-24,-500 -12,-490 M12,-490 Q24,-500 36,-490", B.INK, 4)
    auge = "".join(f'<ellipse cx="{x}" cy="-486" rx="17" ry="20" fill="#241a18"/><circle cx="{x}" cy="-486" r="12" fill="#ffe7a6"/>'
                   f'<circle cx="{x}" cy="-486" r="7" fill="#fffdf2"/>' for x in (-25, 25))
    s = s[:a] + f'<g id="{p}ey">{auge}</g>' + B.ST("M-22,-416 Q0,-436 22,-416", "#5a1a1c", 7) + s[b:]
    s = s.replace(lid, "", 1)
    s = s.replace(f'fill="{B.WI["blk"]}" opacity=".55"', f'fill="{B.WI["blk"]}" opacity=".12"', 1).replace('"#3a3842"', '"none"')
    s = s.replace('stroke="#3a3842"', 'stroke="none"')       # Schleierlinien weg, das Gesicht muss lesbar sein
    naht = "".join(f'<path d="M{x},{y} l14,16" stroke="#cdb88c" stroke-width="6" stroke-linecap="round"/>' for x, y in
                   ((-132, -640), (-134, -680), (-128, -720), (-112, -758), (118, -640), (122, -680), (116, -720), (100, -758)))
    i = s.index(f'<g id="{p}hg">')
    return s[:i] + naht + s[i:]


B.FUNCS["widow"] = widow

T = 5.2
n = len(U.P["path1"])
h0, stop, g = 0.35, 3.0, 1.10                       # Sprünge werden gleichmäßig langsamer
q = (stop - h0) / sum(g ** i for i in range(n - 1))
hops = [h0]
for i in range(n - 1):
    hops.append(round(hops[-1] + q * g ** i, 3))
U.P.update(stop=hops[-1], hops1=hops, hits=[3.8, 4.15, 4.5], words=dict(acht=3.3, maske=3.55, gesehen=3.75))
U.A_LEN = T
_hud = U.hud
U.hud = lambda p, t: _hud(p, "KAMMERWELT · FOLGE 1")
U.part_a()
html = K.page(T, "", ".cam svg{overflow:visible}")
assert 'stop-color="#fffbe6" stop-opacity=".75"' in html
html = html.replace('stop-color="#fffbe6" stop-opacity=".75"', 'stop-color="#fffbe6" stop-opacity=".34"')   # Suchlicht überstrahlt das Gesicht nicht
(HERE / "index.html").write_text(html)
print("Einstieg", T, "s, Stopp", hops[-1], "Sprünge", [round(b - a, 2) for a, b in zip(hops, hops[1:])])
