"""KAMMERWELT Folge 1 (v2) – 2D-SPIELOBERFLÄCHE (HyperFrames): Monsterauswahl, Ausbruch, Cliffhanger.

Regel aus dem Feedback 21.12.2026: Die Auswahl ist eine flache Game-UI (Kammerwand 4 x 5, frontal, keine 3D-Kamerafahrt),
die Geschichte ist 3D. Diese Datei baut NUR die Spieloberfläche:
  Teil A (Film 0 .. t3d):   ganze Wand -> Auswahl-Licht springt (draw20.path, echte gespeicherte Ziehung) -> Stopp K-13
                            -> Zoom auf die Kammer -> Monster reagiert -> drei Schläge -> Glas springt -> Übergang in 3D
  Teil B (Film cl0 .. Ende): Wand mit leerer, zerbrochener K-13 -> Auswahl-Licht -> Stopp K-03 (nächste Folge, echt gezogen)
Zeiten kommen aus ui_plan.json (geschrieben von stories/k3d_e01_gen.py), damit Bild und Stimme zusammenpassen.

  python3 ui/k3d_e01/build_ui.py && (cd ui/k3d_e01 && npx --yes hyperframes@0.10.46 render -o renders/ui.mp4)
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
SERIE = HERE.parents[2] / "videos" / "_serie"
sys.path.insert(0, str(SERIE))
sys.path.insert(0, str(SERIE / "db20"))
import kit as K            # noqa: E402
import kammern as KM       # noqa: E402
import beasts as B         # noqa: E402
import beast_motion as BM  # noqa: E402
import db20 as D           # noqa: E402

at, tween, shake, scene, overlay, flash, svg = K.at, K.tween, K.shake, K.scene, K.overlay, K.flash, K.svg
W, H, VIGN = K.W, K.H, K.VIGN
RED, ORANGE = "#ff2a2a", "#ff8a2a"

P = json.load(open(HERE / "ui_plan.json"))
T3D, CL0, DUR = P["t3d"], P["cl0"], P["duration"]
A_LEN = T3D
B_LEN = round(DUR - CL0, 3)
TOTAL = round(A_LEN + B_LEN, 3)
TI, NX = P["target"], P["next"]
assert KM.ORDER[TI] == "widow" and KM.ORDER[NX] == "hollow_sister", "Ziehung und Kammerwand passen nicht zusammen"


def loop(*a, **kw):
    kw.setdefault("late", True)
    K.loop(*a, **kw)


def wall_view():
    """ganze Wand frontal im Bild (Maßstab, Versatz der Weltgruppe)."""
    s = 0.93
    return round(540 - s * 540, 1), round(1000 - s * (KM.Y0 + 5 * (KM.CH + KM.GAP) / 2), 1), s


def crack(p, k, cx, cy, size, seed):
    rng = random.Random(seed)
    ds = []
    for j in range(7):
        a = rng.uniform(0, 6.283)
        L = size * rng.uniform(0.5, 1.0)
        mx, my = cx + L * 0.5 * __import__("math").cos(a) + rng.uniform(-8, 8), cy + L * 0.5 * __import__("math").sin(a)
        ex, ey = cx + L * __import__("math").cos(a), cy + L * __import__("math").sin(a)
        ds.append(f"M{cx:.0f},{cy:.0f} L{mx:.0f},{my:.0f} L{ex:.0f},{ey:.0f}")
    return (f'<g id="{p}ck{k}" opacity="0"><path d="{" ".join(ds)}" stroke="#eaf6ff" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{size * 0.08:.0f}" fill="#eaf6ff" opacity=".7"/></g>')


def selection(p, t0, hops, path, stop, target, broken=()):
    """Auswahl-Licht springt über die Wand (echte Folge), wird langsamer, harter Stopp; Rest wird dunkel."""
    prev = None
    for j, (c, ta) in enumerate(zip(path, hops)):
        if prev is not None:
            at(ta, f"#{p}mk{prev}", opacity=0)
            at(ta, f"#{p}dk{prev}", opacity=0.5)
            at(ta, f"#{p}sp{prev}", opacity=0)
            at(ta, f"#{p}tn{prev}", opacity=0)
        at(ta, f"#{p}mk{c}", opacity=1)
        at(ta, f"#{p}dk{c}", opacity=0)
        at(ta, f"#{p}sp{c}", opacity=0.75)
        at(ta, f"#{p}tn{c}", opacity=1)
        if c not in broken and j + 1 < len(hops) and hops[j + 1] - ta > 0.22:
            BM.react(KM.ORDER[c], f"{p}m{c}_", ta + 0.02)
        prev = c
    at(stop, f"#{p}mk{target}", attr={"stroke": RED})
    at(stop, f"#{p}led{target}", attr={"fill": RED})
    at(stop, f"#{p}tc rect", attr={"stroke": RED})
    for i in range(20):
        if i != target:
            tween(stop, f"#{p}dk{i}", 0.2, opacity=0.88, late=True)
    flash(stop, "#ffffff", 0.45, 0.18)
    BM.react(KM.ORDER[target], f"{p}m{target}_", stop + 0.03)


def name_bar(p):
    """Spiel-Leiste unten: Name der Kammer unter dem Auswahl-Licht."""
    return (f'<g id="{p}tc" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<rect x="170" y="1660" width="740" height="104" rx="18" fill="#0b0c10" fill-opacity=".94" stroke="#ffd23a" stroke-width="6"/>'
            + "".join(f'<text id="{p}tn{i}" x="540" y="1731" font-size="46" fill="#fff" opacity="0">'
                      f'<tspan fill="{RED}">{D.MONSTERS[k]["kammer"]}</tspan> {D.MONSTERS[k]["name"].replace("THE ", "")}</text>'
                      for i, k in enumerate(KM.ORDER)) + '</g>')


def hud(p, title):
    """Kopfzeile der Spieloberfläche."""
    return (f'<g font-family="Montserrat" font-weight="900">'
            f'<rect x="0" y="0" width="{W}" height="150" fill="#06070a" opacity=".9"/>'
            f'<text x="40" y="96" font-size="34" letter-spacing="6" fill="#8a91a3">{title}</text>'
            f'<g id="{p}st"><circle cx="1000" cy="84" r="12" fill="{RED}"/></g></g>')


# ============================================================================= Teil A: Auswahl + Ausbruch
def part_a():
    p = "A"
    t0, t1 = 0.0, A_LEN
    wall = KM.wall(p, lit=False, dark=0.0)
    # Risse und Splitter in K-13 (im Weltsystem der Wand)
    x0, y0 = KM.cell_xy(TI)
    gx, gy, gw, gh = x0 + 14, y0 + 30, KM.CW - 28, KM.CH - 82
    cx, cy = gx + gw / 2, gy + gh * 0.45
    cracks = crack(p, 0, cx - 30, cy - 20, 70, 3) + crack(p, 1, cx + 26, cy + 30, 110, 5)
    sh, _ = K.shards(p, cx, cy, n=22, seed=9)
    sh = sh.replace(f'<g id="{p}sh"', f'<g id="{p}sh" transform="translate({cx:.0f},{cy:.0f}) scale(0.32) translate({-cx:.0f},{-cy:.0f})"', 1)
    ox = f'<g id="{p}ox" opacity="0">{B.fitted("widow", f"{p}x_", gx + gw / 2, y0 + KM.CH - 60, gw * 0.86, gh * 0.86)[0]}</g>'
    wall = wall[:wall.rindex("</g>")] + cracks + sh + ox + "</g>"
    inner = (wall + f'<rect id="{p}rl" x="-600" y="-600" width="{W + 1200}" height="{H + 1200}" fill="{RED}" opacity="0" style="mix-blend-mode:screen"/>'
             + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05060a")
    overlay(t0, t1, svg(hud(p, "KAMMERWAND · 20 SUBJEKTE") + name_bar(p)), z=5)
    cam, wd = f"#{sid}c", f"#{p}wd"
    at(t0, wd, svgOrigin="0 0", smoothOrigin=False)
    at(t0, f"#{p}hdr", opacity=0)
    for i, key in enumerate(KM.ORDER):
        BM.life(key, f"{p}m{i}_", t0, t1, seed=10 + i)
    X, Y, S = wall_view()
    # Bild 1: ganze Wand, Lichter klacken Reihe für Reihe an, sanfter Push
    tween(t0, wd, P["stop"], ease="sine.inOut", frm={"x": X, "y": Y, "scale": S}, x=X + 8, y=Y - 14, scale=S * 1.02)
    for i in range(20):
        r = i // 4
        at(0.08 + 0.12 * r, f"#{p}lt{i}", opacity=1)
        at(0.0, f"#{p}lt{i}", opacity=0)
    # Auswahl (sofort): Licht springt, wird langsamer, Stopp auf K-13
    for i in range(20):
        at(P["hops1"][0] - 0.02, f"#{p}dk{i}", opacity=0.5)
    tween(P["hops1"][0] - 0.15, f"#{p}tc", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
    selection(p, P["hops1"][0], P["hops1"], P["path1"], P["stop"], TI)
    shake(cam, P["stop"], 18, 6)
    loop(P["stop"], t1, f"#{p}rl", 0.55, {"opacity": 0.0}, {"opacity": 0.18})
    tween(P["stop"] + 0.3, f"#{p}tc", 0.2, opacity=0, late=True)
    # Zoom auf die gewählte Kammer (frontal, bleibt Spieloberfläche)
    zx, zy, zs = KM.cam_cell(TI, 3.6, fy=760)       # Kammer über der Untertitelzone
    tween(P["stop"] + 0.3, wd, 0.75, ease="power3.inOut", x=zx, y=zy, scale=zs, late=True)
    for i in range(20):                                   # Nachbarkammern treten zurück (nur K-13 zählt jetzt)
        if i != TI:
            tween(P["stop"] + 0.3, f"#{p}c{i}", 0.5, opacity=0.12, late=True)
    mp = f"{p}m{TI}_"
    w_ = P["words"]
    BM.react("widow", mp, w_["acht"] + 0.05)
    BM.react("widow", mp, w_["maske"] + 0.1)
    tween(w_["gesehen"] - 0.3, f"#{mp}ey", 0.25, ease="power2.out", scale=1.8, svgOrigin="0 -486", late=True)
    # drei Schläge: Kammer ruckt, Risse wachsen, Glas springt
    hits = P["hits"]
    for k, th in enumerate(hits):
        tween(th - 0.12, f"#{p}mw{TI}", 0.12, ease="power3.in", scale=1.06, svgOrigin=f"{cx:.0f} {y0 + KM.CH - 60:.0f}", late=True)
        tween(th, f"#{p}mw{TI}", 0.2, ease="power2.out", scale=1.0, svgOrigin=f"{cx:.0f} {y0 + KM.CH - 60:.0f}", late=True)
        shake(cam, th, 22 + 8 * k, 7)
        flash(th, "#ffffff", 0.25 + 0.15 * k, 0.12)
        if k < 2:
            tween(th, f"#{p}ck{k}", 0.08, opacity=1, late=True)
    ts = hits[2]
    at(ts, f"#{p}gl{TI}", opacity=0)
    at(ts, f"#{p}ck0", opacity=0)
    at(ts, f"#{p}ck1", opacity=0)
    at(ts, f"#{p}mw{TI}", opacity=0)
    at(ts, f"#{p}sh", opacity=1)
    for k in range(22):
        rng = random.Random(k)
        tween(ts, f"#{p}s{k}", 0.55, ease="power2.out", x=rng.uniform(-420, 420), y=rng.uniform(-360, 420),
              rotation=rng.uniform(-200, 200), opacity=0)
    # das Monster tritt aus der Kammer nach vorn (wird größer), dann weißer Übergang in die 3D-Welt
    at(ts, f"#{p}ox", opacity=1)
    BM.life("widow", f"{p}x_", ts, t1, seed=41)
    tween(ts, f"#{p}ox", t1 - ts, ease="power2.in", scale=2.6, svgOrigin=f"{cx:.0f} {cy:.0f}", late=True)
    flash(ts, "#fff3e0", 0.8, 0.2)
    oid = overlay(round(t1 - 0.3, 3), t1, "", z=7)
    K.scenes[-1] = K.scenes[-1].replace('style="z-index:7"', 'style="z-index:7;background:#e8eeff;opacity:0"')
    tween(t1 - 0.3, f"#{oid}", 0.3, ease="power2.in", frm={"opacity": 0}, opacity=1)


# ============================================================================= Teil B: Cliffhanger – nächste Kammer
def part_b():
    p = "B"
    t0, t1 = A_LEN, TOTAL
    sh = lambda t: round(A_LEN + (t - CL0), 3)  # noqa: E731   Filmzeit -> UI-Zeit
    wall = KM.wall(p, lit=True, dark=0.0)
    x0, y0 = KM.cell_xy(TI)
    gx, gy, gw, gh = x0 + 14, y0 + 30, KM.CW - 28, KM.CH - 82
    mx_, my_ = gx + gw / 2, gy + gh * 0.5
    broken = (f'<g>' + "".join(f'<path d="M{mx_:.0f},{my_:.0f} {d}" stroke="#e8fff0" stroke-width="4" fill="none" opacity=".85"/>'
                               for d in ("l-40,-50 l20,-46 l-30,-40", "l50,-24 l24,-60", "l-60,20 l-30,60", "l20,70 l-24,60"))
              + f'<text x="{mx_:.0f}" y="{gy + gh - 18:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" '
                f'fill="{RED}" letter-spacing="3">LEER</text></g>')
    wall = wall[:wall.rindex("</g>")] + broken + "</g>"
    inner = (wall + f'<rect id="{p}rl" x="-600" y="-600" width="{W + 1200}" height="{H + 1200}" fill="{ORANGE}" opacity="0" style="mix-blend-mode:screen"/>'
             + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#05060a")
    overlay(t0, t1, svg(hud(p, "KAMMERWAND · 19 SUBJEKTE") + name_bar(p)), z=5)
    cam, wd = f"#{sid}c", f"#{p}wd"
    at(t0, wd, svgOrigin="0 0", smoothOrigin=False)
    at(t0, f"#{p}hdr", opacity=0)
    for i, key in enumerate(KM.ORDER):
        if i != TI:
            BM.life(key, f"{p}m{i}_", t0, t1, seed=60 + i)
    at(t0, f"#{p}mw{TI}", opacity=0)
    at(t0, f"#{p}gl{TI}", opacity=0.3)
    at(t0, f"#{p}led{TI}", attr={"fill": RED})
    X, Y, S = wall_view()
    tween(t0, cam, 0.45, ease="power3.out", frm={"opacity": 0, "scale": 1.15, "transformOrigin": "50% 45%"}, opacity=1, scale=1.0)
    tween(t0, wd, sh(P["stop2"]) - t0, ease="sine.inOut", frm={"x": X, "y": Y, "scale": S}, x=X - 6, y=Y - 10, scale=S * 1.02)
    loop(t0, t1, f"#{p}rl", 0.6, {"opacity": 0.0}, {"opacity": 0.12})
    hops = [sh(h) for h in P["hops2"]]
    for i in range(20):
        at(hops[0] - 0.02, f"#{p}dk{i}", opacity=0.5)
    tween(hops[0] - 0.15, f"#{p}tc", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
    selection(p, hops[0], hops, P["path2"], sh(P["stop2"]), NX, broken=(TI,))
    shake(cam, sh(P["stop2"]), 16, 6)
    zx, zy, zs = KM.cam_cell(NX, 2.6, fy=760)
    tween(sh(P["stop2"]) + 0.35, wd, 1.4, ease="power2.inOut", x=zx, y=zy, scale=zs, late=True)
    for i in range(20):
        if i != NX:
            tween(sh(P["stop2"]) + 0.35, f"#{p}c{i}", 0.6, opacity=0.18, late=True)
    tween(sh(P["stop2"]) + 1.2, f"#{p}tc", 0.25, opacity=0, late=True)


def main():
    part_a()
    part_b()
    html = K.page(TOTAL, "", ".cam svg{overflow:visible}")
    (HERE / "index.html").write_text(html)
    json.dump(dict(total=TOTAL, a=[0, A_LEN], b=[A_LEN, TOTAL], film_b=[CL0, DUR]), open(HERE / "ui_timing.json", "w"), indent=1)
    print("UI:", TOTAL, "s (A", A_LEN, "+ B", B_LEN, "),", len(K.tl), "Tweens")


if __name__ == "__main__":
    main()
