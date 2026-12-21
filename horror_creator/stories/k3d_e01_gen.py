"""Erzeugt stories/k3d_e01.json – KAMMERWELT 3D, Folge 1 (v2): THE WIDOW (K-13) + SANDUHR.

v2 nach dem Feedback „ULTIMATE MASTER PRODUCTION PROMPT“ (21.12.2026):
  * Auswahl, Ausbruch und Cliffhanger = flache 2D-Spieloberfläche (Kammerwand 4 x 5, HyperFrames, ui/k3d_e01/).
    Kein 3D-Laborflur mehr. Die 3D-Welt beginnt erst nach dem Ausbruch (Bunker-Notausgang im Wald).
  * Kamera: fast nur Einstellungsart "frame" (hc/shots.py) – Abstand wird aus dem Bildanteil berechnet,
    Figuren ganz im Bild und oberhalb der Untertitel, Hindernis-Test. Nur 1 Nahaufnahme (Sanduhr in der Hand).
  * Heller: Mond/Himmel stärker, Flutlicht am Bunker, Hütte innen eingerichtet und beleuchtet.
  * Render nativ 1080 x 1920 (keine Hochskalierung).

Die Ziehung ist echt und gespeichert (videos/_serie/db20/draws20.json, Serie "k3d"): Folge 1 = widow + hourglass,
Folge 2 = hollow_sister + scanner. Der Weg des Auswahl-Lichts kommt aus draw20.path(reel_seed, Ergebnis).
Zeiten hängen an Wörtern der Sprecherspur ({"i": Index} = Wortbeginn, {"ie": Index} = Wortende).

  python3 stories/k3d_e01_gen.py      # schreibt stories/k3d_e01.json und ui/k3d_e01/ui_plan.json
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
REPO = os.path.abspath(os.path.join(ROOT, ".."))
sys.path.insert(0, os.path.join(REPO, "videos", "_serie", "db20"))
import draw20  # noqa: E402

draws = json.load(open(os.path.join(REPO, "videos", "_serie", "db20", "draws20.json"), encoding="utf-8"))["series"]["k3d"]["episodes"]
E1, E2 = draws["1"], draws["2"]
assert E1["monster"] == "widow" and E1["item"] == "hourglass" and E2["monster"] == "hollow_sister"
K13, K03 = 12, 2
PATH1 = draw20.path(E1["reel_seed"], K13)
PATH2 = draw20.path(E2["reel_seed"], K03)
assert PATH1[-1] == K13 and PATH2[-1] == K03
WORDS = json.load(open(os.path.join(ROOT, "assets", "k3d_e01", "words.json"), encoding="utf-8"))["words"]


def heading(dx, dy):
    """rot_z (Grad), damit die Vorderseite (-Y) in Richtung (dx, dy) zeigt."""
    return round(math.degrees(math.atan2(dx, -dy)), 1)


def w(i, d=0.0):
    return {"i": i, "d": d} if d else {"i": i}


def we(i, d=0.0):
    return {"ie": i, "d": d} if d else {"ie": i}


# --------------------------------------------------------------------------- Sprecherspur (1 Take, unverändert)
SEG = [  # (quelle_von, quelle_bis, lücke_danach) – Schnitte nur in gemessenen Atempausen
    (0.00, 5.55, 1.80),    # Hook -> Auswahl läuft aus (Ticks)
    (5.55, 13.75, 2.30),   # K-13 ... drei Schläge -> Ausbruch (3 Schläge, Glas springt, Übergang in 3D)
    (13.75, 21.55, 0.80),  # Spind, Sanduhr, Regel -> Monster tritt heraus
    (21.55, 41.02, 0.90),  # Lauf, Fäden, Beweis, Ducken -> Stille vor dem Schreck
    (41.02, 44.68, 1.40),  # über dir -> Seufzen, Maske
    (44.68, 48.83, 0.70),  # Rennen heißt ... Sanduhr -> Umdrehen, Ring
    (48.83, 51.26, 0.60),  # Eins Zwei Drei -> Sturz
    (51.26, 55.35, 0.60),  # Zeit läuft weiter ... leer
    (55.35, 60.40, 0.00),  # Draußen ... nächste Kammer
]
segments, t = [], 0.3
for a, b, gap in SEG:
    segments.append([a, b, round(t, 3)])
    t += (b - a) + gap
DUR = round(t + 3.6, 2)


def ft(i, d=0.0, end=False):
    """Filmzeit eines Worts (wie hc/story.py: Wortende auf das Abschnittsende begrenzt)."""
    _, s0, s1 = WORDS[i]
    src = s1 if end else s0
    for a, b, st in segments:
        if a - 1e-6 <= s0 < b:
            return round(st + (min(src, b) - a) + d, 3)
    raise ValueError(i)


# --------------------------------------------------------------------------- 2D-Spieloberfläche: Zeiten
T_HOP0 = 1.9                                   # Auswahl beginnt sofort mit „Zwanzig Monster.“
T_STOP = round(ft(10) - 0.35, 3)               # harter Stopp kurz vor „Kammer dreizehn.“
HITS = [round(ft(22) + x, 3) for x in (1.45, 2.73, 3.75)]   # „Das Glas hält genau drei Schläge.“
T3D = round(ft(28) - 0.45, 3)                  # erstes 3D-Bild (Bunker-Notausgang), kurz vor „Im Notfallspind“
CL0 = round(ft(139) - 0.15, 3)                 # „Und im Labor öffnet sich …“ -> zurück in die Spieloberfläche
T_STOP2 = round(ft(145) + 0.35, 3)             # nächste Kammer: K-03


def hop_times(seq, t0, t1, r=1.14):
    n = len(seq)
    span = (t1 - 0.5) - t0
    base = span * (r - 1) / (r ** (n - 1) - 1)
    t, out = t0, []
    for j in range(n - 1):
        out.append(round(t, 3))
        t += base * r ** j
    out.append(t1)
    return out


HOPS1 = hop_times(PATH1, T_HOP0, T_STOP)
HOPS2 = hop_times(PATH2, CL0 + 0.55, T_STOP2, r=1.12)
ui_plan = dict(fps=30, duration=DUR, t3d=T3D, cl0=CL0, stop=T_STOP, stop2=T_STOP2, hits=HITS, path1=PATH1, hops1=HOPS1,
               path2=PATH2, hops2=HOPS2, target=K13, next=K03, reel_seed=E1["reel_seed"], reel_seed2=E2["reel_seed"],
               words={k: ft(i) for k, i in (("kammer13", 10), ("acht", 12), ("maske", 14), ("gesehen", 21), ("glas", 23),
                                              ("labor", 141), ("kammer_next", 146))})
os.makedirs(os.path.join(ROOT, "ui", "k3d_e01"), exist_ok=True)
json.dump(ui_plan, open(os.path.join(ROOT, "ui", "k3d_e01", "ui_plan.json"), "w"), indent=1)

# --------------------------------------------------------------------------- Welt: Bunker, Wald, Fäden, Hütte
BUNKER = (0.0, -12.6, 0.0)                     # Mitte der Torschwelle, Front nach +Y (zur Hütte)
LOCKER = (2.75, -12.21)
EXTRA_PINES = [(-2.45, -3.3, 7.5), (2.35, -3.1, 8.0), (-2.4, -1.95, 7.0), (2.45, -1.75, 8.5), (-2.55, -0.55, 6.5), (2.35, -0.4, 6.8),
               (-3.4, 0.9, 7.0), (2.95, 0.7, 7.5), (-4.85, 1.2, 7.0), (-7.55, 2.5, 8.0), (-3.6, -7.2, 6.5), (3.6, -7.4, 7.0),
               (-4.6, -4.2, 8.0), (4.4, -4.6, 8.5), (-7.5, -10.0, 8.5), (7.2, -9.5, 9.0)]
THREADS = {
    "T1": ((-2.3, -3.3, 1.42), (2.2, -3.1, 1.38)),
    "T2": ((-2.25, -1.95, 1.33), (2.3, -1.75, 1.36)),
    "T3": ((-2.4, -0.55, 1.4), (2.2, -0.4, 1.38)),
    "TP": ((-4.7, 1.2, 1.68), (-7.4, 2.5, 1.58)),
    "TW": ((-0.2, 3.62, 1.5), (2.4, 3.55, 1.25)),          # quer vor dem Fenster der Hütte
    "TA": ((-3.25, 0.9, 5.3), (2.8, 0.7, 5.4)),
    "D1": ((-2.3, -3.3, 2.6), (2.3, -1.75, 0.7)), "D2": ((2.2, -3.1, 2.9), (-2.25, -1.95, 3.4)),
    "D3": ((-2.25, -1.95, 0.6), (-2.4, -0.55, 2.5)), "D4": ((2.3, -1.75, 2.2), (2.2, -0.4, 0.8)),
    "D5": ((-2.4, -0.55, 3.1), (2.2, -0.4, 3.3)), "D6": ((-2.3, -3.3, 0.9), (-4.5, -4.2, 2.2)),
    "D7": ((2.2, -3.1, 1.0), (4.3, -4.6, 2.6)), "D8": ((-3.25, 0.9, 1.1), (-4.7, 1.2, 2.9)),
    "D9": ((2.8, 0.7, 2.4), (2.2, -0.4, 1.9)), "D10": ((-3.4, -7.2, 1.7), (-2.3, -3.3, 2.1)),
    "D11": ((3.5, -7.4, 2.3), (2.2, -3.1, 1.9)), "D12": ((-3.25, 0.9, 3.6), (-2.4, -0.55, 1.2)),
}
props = [{"id": "hg", "type": "hourglass", "attach": {"who": "hero", "bone": "fore_R", "side": "R", "offset": [0.0, -0.05, -0.08]}}]
props += [{"id": k, "type": "thread", "p0": list(p0), "p1": list(p1), "sag": 0.03 if k.startswith("T") else 0.08} for k, (p0, p1) in THREADS.items()]
HANG = (-0.7, 0.62)
props += [{"id": "silk", "type": "anchored_thread", "anchor": [HANG[0], HANG[1] + 0.95 * 0.85, 5.35], "to": "wd", "local": [0, 1.17, 0.87]},
          {"id": "clump", "type": "snowclump", "loc": [-6.0, 1.82, -30.0]}]

HERO0 = (LOCKER[0], LOCKER[1] + 0.85)
cast = [{"id": "hero", "kind": "character", "preset": "outcast", "loc": list(HERO0), "rot": 0, "expr": "verängstigt"},
        {"id": "wd", "kind": "monster", "type": "widow", "loc": [0.0, -16.5, 0.0], "rot": 180, "scale": 0.85}]

A = []


def act(at, who, do, **kw):
    d = {"at": at, "who": who, "do": do}
    d.update(kw)
    A.append(d)


# ---- Held am Bunker: Spind, Sanduhr, Geräusch im Tor, Flucht
act(0, "hero", "idle", until=w(29), energy=0.7)
act(w(28, 0.05), None, "bunker_locker", dur=12)
act(w(29, 0.1), "hero", "pose", bones={"arm_R": [-70, 0, 8], "fore_R": [-30, 0, 0]})
act(0, None, "hg_show", id="hg", on=False)
act(w(33, -0.1), None, "hg_show", id="bunker_hourglass", on=False)
act(w(33, -0.1), None, "hg_show", id="hg", on=True)
act(0, None, "hg_sand", id="hg", top=0.9, bot=0.25)
act(w(33, -0.1), "hero", "pose", bones={"arm_R": [-62, 0, 12], "fore_R": [-58, 0, 0]})
act(w(33, 0.1), "hero", "expr", name="nervös")
act(w(34), "hero", "turn", rot=heading(-0.4, 1.0), dur=10)
act(w(34), "hero", "hold_up", k=1.0)
act(w(42, -0.2), "hero", "turn", rot=heading(-2.75, -0.6), dur=8)          # Geräusch im Tor: er dreht sich um
act(w(44, 0.2), "hero", "startle", expr="verängstigt")
act(w(47, -0.05), "hero", "walk", **{"from": list(HERO0)}, to=[-0.55, -4.4], until=w(56), run=True)
act(w(47, -0.05), "hero", "expr", name="panisch")
act(w(56), "hero", "stand")
act(w(56, 0.05), "hero", "expr", name="verängstigt")
act(w(57), "hero", "head", yaw=-20, pitch=8, dur=14)
act(w(61), "hero", "head", yaw=22, pitch=10, dur=16)
act(w(64), "hero", "head", yaw=38, pitch=0, dur=14)
act(w(82), "hero", "head", yaw=0, pitch=0, dur=10)
act(w(82, 0.2), "hero", "expr", name="nervös")
act(w(86), "hero", "crouch_walk", **{"from": [-0.55, -4.4]}, to=[HANG[0], HANG[1] - 0.15], until=w(97, 0.6), cycle=18, lean=30, crouch=1.0)
act(w(94, 0.3), "hero", "expr", name="verängstigt")
act(w(98, 0.3), "hero", "expr", name="verängstigt")
act(w(103), "hero", "pose", bones={"head": [-30, 0, 0]})
act(w(102), "hero", "pose", bones={"head": [0, 0, 0]})
act(w(113), "hero", "hold_up", k=1.0)
act(w(113), "hero", "expr", name="nervös")
act(w(114, 0.15), None, "hg_flip", id="hg", dur=9)
act(we(117, 0.05), None, "ring", center={"obj": "hg"}, dur=22, r=16.0)
act(we(117, 0.05), None, "hg_glow", id="hg", sand=4.0, light=6.0)
act(we(117, 0.2), None, "hg_glow", id="hg", sand=9.0, light=30.0)
act(we(117, 0.1), None, "hg_sand", id="hg", top=0.9, bot=0.25)
act(w(120, 0.4), None, "hg_sand", id="hg", top=0.02, bot=0.7)
FZ0, FZ1 = we(117, 0.12), w(121, -0.2)
act(w(118, -0.05), "hero", "crouch_walk", **{"from": [HANG[0], HANG[1] - 0.15]}, to=[-0.9, 3.35], until=w(119, 0.35), cycle=16, lean=26,
    crouch=0.8)
act(w(118, 0.5), None, "door", angle=95, dur=12)
act(w(119, 0.35), "hero", "walk", **{"from": [-0.9, 3.35]}, to=[-0.85, 5.0], until=w(120, 0.45))
act(w(121, 0.1), None, "hg_sand", id="hg", top=0.02, bot=0.02)
act(w(121, 0.1), None, "hg_glow", id="hg", sand=9.0, light=30.0)
act(w(121, 0.5), None, "hg_glow", id="hg", sand=0.0, light=0.0)
act(w(125, 0.25), None, "door", **{"from": 95}, angle=0, dur=4)
act(w(125, 0.3), "hero", "turn", rot=180, dur=6)                           # Rücken an der Tür
act(w(126), "hero", "startle", expr="verängstigt")
act(w(129), "hero", "hold_up", k=0.9)
act(w(129, 0.2), "hero", "expr", name="traurig")
act(w(133, -0.3), "hero", "walk", **{"from": [-0.85, 5.0]}, to=[-0.25, 5.2], until=w(134, 0.2))
act(w(134, 0.2), "hero", "turn", rot=heading(1.25, -1.0), dur=8)          # zum Fenster
act(w(134, 0.4), "hero", "idle", until=DUR - 0.1, energy=0.6)

# ---- Spinne: tritt aus dem Bunkertor, verschwindet links im Wald
act(0, "wd", "w_mode", mode="stand")
act(0, "wd", "w_mask", yaw=0)
act(0, "wd", "w_veil", until=DUR)
act(w(42, -0.4), "wd", "w_key", loc=[0.0, -16.5, 0.0], rot=[0, 0, 180])
act(we(46, -0.1), "wd", "w_key", loc=[0.0, -11.9, 0.0], rot=[0, 0, 180])      # ganz aus dem Tor
act(w(47, 0.2), "wd", "w_key", loc=[0.0, -11.9, 0.0], rot=[0, 0, heading(2.6, 0.6)])   # schaut zu dir
act(w(47, 0.2), "wd", "w_mask", yaw=0, roll=0, **{"from": w(47, 0.2)})
act(w(48, 0.2), "wd", "w_mask", yaw=0, roll=16)
act(w(49, 0.4), "wd", "w_key", loc=[-3.6, -10.8, 0.0], rot=[0, 0, heading(-3.6, 1.1)])
act(w(56, 0.0), "wd", "w_key", loc=[-9.5, -8.5, 0.0], rot=[0, 0, heading(-5.9, 2.3)])
act(w(74, -0.25), "wd", "w_key", loc=[-9.5, -8.5, 0.0], rot=[0, 0, heading(-5.9, 2.3)], interp="CONSTANT")
RUSH0, RUSH1 = (-13.0, -0.5), (-6.15, 2.0)
act(w(74, -0.2), "wd", "w_key", loc=[RUSH0[0], RUSH0[1], 0.0], rot=[0, 0, heading(RUSH1[0] - RUSH0[0], RUSH1[1] - RUSH0[1])])
act(w(76, 0.4), "wd", "w_key", loc=[RUSH1[0], RUSH1[1], 0.0], rot=[0, 0, heading(RUSH1[0] - RUSH0[0], RUSH1[1] - RUSH0[1])])
act(w(79), "wd", "w_key", loc=[RUSH1[0], RUSH1[1], 0.0], rot=[0, 0, heading(5.6, -6.4)])     # schaut zu dir
act(w(84), "wd", "w_mask", yaw=0, pitch=0, roll=0, **{"from": w(84)})
act(w(85), "wd", "w_mask", yaw=0, pitch=0, roll=14)
act(w(97), "wd", "w_key", loc=[RUSH1[0], RUSH1[1], 0.0], rot=[0, 0, heading(5.6, -6.4)], interp="CONSTANT")
act(w(97, 0.6), "wd", "w_mode", mode="hang")
act(w(97, 0.6), "wd", "w_key", loc=[HANG[0], HANG[1], 5.1], rot=[90, 0, 0])
act(w(97, 0.6), "wd", "w_mask", yaw=0, roll=0)
act(w(98), "wd", "w_key", loc=[HANG[0], HANG[1], 5.0], rot=[90, 0, 0])
act(w(103, 0.3), "wd", "w_key", loc=[HANG[0], HANG[1], 3.05], rot=[90, 0, 0])
act(we(106, 0.3), "wd", "w_sigh", k=1.2)
act(we(106, 0.3), "wd", "w_mask", yaw=0, roll=0, **{"from": we(106, 0.3)})
act(we(106, 1.1), "wd", "w_mask", yaw=0, roll=-18)
act(w(121, -0.25), "wd", "w_key", loc=[HANG[0], HANG[1], 3.05], rot=[90, 0, 0])
act(w(121, 0.05), "wd", "w_key", loc=[HANG[0], HANG[1] + 0.2, 0.0], rot=[0, 0, 180])
act(w(121, 0.05), "wd", "w_mode", mode="stand")
act(w(123), "wd", "w_mask", yaw=0, roll=0)
act(w(127), "wd", "w_key", loc=[HANG[0], HANG[1] + 0.9, 0.0], rot=[0, 0, 180])
act(w(130), "wd", "w_key", loc=[HANG[0], HANG[1] + 0.9, 0.0], rot=[0, 0, 180])
act(w(132, 0.3), "wd", "w_key", loc=[1.05, 2.45, 0.0], rot=[0, 0, 180])      # vor dem Fenster
act(w(136, -0.35), "wd", "w_strike", leg="R0", target=[1.05, 3.6, 1.38])
act(w(136, 0.0), None, "vibrate", id="TW", amp=0.05, dur=36)

# ---- Fäden: unsichtbar bis zur Entdeckung, dann Glitzern
act(0, None, "glint", strength=0.0)
act(w(59), None, "glint", strength=0.0)
act(w(60), None, "glint", strength=1.6)
act(w(61), None, "glint", strength=0.7)
act(w(107), None, "glint", strength=0.7)
act(w(109), None, "glint", strength=2.0)
act(w(112), None, "glint", strength=0.8)
act(0, None, "bevel", id="silk", value=0.0)
act(w(97, 0.6), None, "bevel", id="silk", value=0.006)
act(w(121, 0.05), None, "bevel", id="silk", value=0.006)
act(w(64), None, "move_obj", id="clump", loc=[-6.0, 1.82, 3.1])
act(w(68), None, "move_obj", id="clump", loc=[-6.0, 1.82, 3.1])
act(w(71), None, "move_obj", id="clump", loc=[-6.0, 1.82, 1.66])
act(w(71, 0.25), None, "move_obj", id="clump", loc=[-6.1, 1.9, 0.05])
act(w(71), None, "vibrate", id="TP", amp=0.09, dur=60)
act(w(95, 0.1), None, "vibrate", id="T3", amp=0.07, dur=45)
act(w(89), None, "vibrate", id="T1", amp=0.015, dur=20)
act(w(91), None, "vibrate", id="T2", amp=0.015, dur=20)

# --------------------------------------------------------------------------- Einstellungen
# frame = automatische Bildgestaltung (hc/shots.py). az: 0 = Kamera im Süden (Blick nach Norden zur Hütte),
# 180 = Kamera im Norden (Blick nach Süden zum Bunker). fill = Anteil der Bildhöhe für alle Motive zusammen.
S = []


def shot(sid, start, kind="frame", **kw):
    d = {"id": sid, "start": start, "kind": kind}
    d.update(kw)
    S.append(d)


GATE = [[-1.6, -12.6, 0.0], [1.6, -12.6, 2.8]]
CABIN = [[-2.4, 4.0, 0.0], [2.4, 4.4, 3.9]]
DOOR = [[-0.9, 4.1, 0.0], [-0.9, 4.1, 2.0]]
shot("ui_a", 0, "wide", ui=True)
# Bunker-Notausgang: Ort zeigen (Totale), Held am Spind, Sanduhr, Geräusch, das Monster tritt ganz heraus
shot("b01", T3D, "wide", **{"from": [-1.0, -5.6, 2.8], "to": [-0.95, -6.0, 2.7], "look": [1.8, -12.3, 1.2], "lens": 20},
     must_see=["hero"], role="establishing")
shot("b02", w(30, -0.15), subjects=["hero", {"obj": "locker_body"}], az=235, el=10, fill=0.62, lens=35, must_see=["hero"], role="medium")
shot("b03", w(34, 0.3), subjects=["hero"], az=200, el=10, fill=0.75, lens=35, must_see=["hero"], role="medium: Sanduhr",
     dof={"fstop": 4.0, "focus": {"obj": "hg"}})
shot("b04", w(42, -0.15), "wide", **{"from": [5.2, -9.6, 1.9], "to": [5.0, -9.8, 1.85], "look": [0.6, -12.4, 1.2], "lens": 26},
     must_see=["hero"], role="over-the-shoulder")
shot("b05", w(45, -0.1), subjects=["wd", [0, -11.9, 0], [0, -11.9, 1.6]], az=165, el=7, fill=0.55, lens=30, must_see=["wd"],
     role="full-body monster")
shot("b06", w(47, -0.15), subjects=["hero"], behind={"of": "hero", "toward": [-0.6, -3.0, 1.0], "side": 28}, el=12, fill=0.42, lens=32,
     track=True, must_see=["hero"], role="tracking")
# Waldrand: Hütte, Fäden, Beweis der Regel
shot("f01", w(49, -0.1), subjects=["hero"], behind={"of": "hero", "toward": [0.0, 4.5, 1.5], "side": 20}, el=14, fill=0.55, lens=24, track=True,
     must_see=["hero"], role="establishing: Hütte vor ihm")
shot("f02", w(56, -0.1), subjects=["hero"], az=175, el=6, fill=0.6, lens=35, must_see=["hero"], role="medium")
shot("f03", w(61, -0.1), subjects=["hero", [-2.4, -3.3, 1.4], [2.3, -0.4, 1.4], [0, -0.5, 3.4]], az=20, el=26, fill=0.55, lens=30,
     must_see=["hero"], role="wide: Fäden")
shot("f04", w(64, -0.1), "wide", **{"from": [-6.8, -0.6, 1.4], "to": [-6.7, -0.35, 1.45], "look_from": [-6.0, 1.82, 2.6],
                                   "look_to": [-6.0, 1.82, 1.7], "lens": 28}, role="medium: Schnee auf dem Faden")
shot("f05", w(74, -0.1), "wide", **{"from": [-7.6, -3.2, 1.3], "to": [-7.5, -2.9, 1.3], "look": {"obj": "wd_mask"}, "lens": 22, "shake": 0.3}, must_see=["wd"], role="full-body monster: Ansturm")
shot("f06", w(82, -0.1), subjects=["hero"], az=150, el=5, fill=0.62, lens=35, must_see=["hero"], role="medium")
shot("f07", w(86, -0.1), subjects=["hero"], az=175, el=8, fill=0.6, lens=30, track=True, must_see=["hero"], role="tracking (seitlich)")
shot("f08", w(93, -0.1), subjects=["hero"], az=40, el=10, fill=0.7, lens=35, track=True, must_see=["hero"], role="medium")
shot("f09", w(98, -0.1), subjects=["hero", "wd"], az=120, el=-4, fill=0.85, lens=28, track=True, must_see=["hero", "wd"], role="low angle, beide")
shot("f10", w(107, -0.1), subjects=["hero", "wd", [-2.4, -0.55, 1.4], [2.2, -0.4, 1.38]], az=200, el=34, fill=0.62, lens=30,
     must_see=["hero", "wd"], role="wide (erhöht)")
shot("f11", w(113, -0.1), subjects=["hero"], az=160, el=10, fill=0.68, lens=35, must_see=["hero"], role="medium: Sanduhr drehen")
shot("f12", we(117, 0.3), "wide", **{"from": [-0.1, -4.0, 2.0], "to": [-0.2, -3.3, 1.95], "look_from": [-0.7, 1.0, 2.5],
                                    "look_to": [-0.9, 3.4, 1.6], "lens": 20}, must_see=["hero", "wd"], role="wide: Zeit steht")
shot("f13", w(121, -0.15), subjects=["wd"] + DOOR, az=340, el=10, fill=0.62, lens=30, must_see=["wd"], role="full-body monster")
shot("f14", w(129, -0.1), subjects=["hero"], az=180, el=8, fill=0.62, lens=24, must_see=["hero"], role="medium (Hütte innen)")
shot("f15", w(133, -0.1), subjects=["wd", [1.0, 4.1, 0.9], [1.0, 4.1, 1.8]], az=15, el=8, fill=0.6, lens=30, must_see=["wd"],
     role="full-body monster am Fenster")
shot("ui_b", CL0, "wide", ui=True)

cards = [
    {"at": 0.0, "until": we(3, 0.15), "lines": [["KAMMERWELT", "title"], ["FOLGE 1", "name"]]},
    {"at": w(10, 0.05), "until": we(11, 0.1), "lines": [["K-13", "name"], ["THE WIDOW", "title"]]},
    {"at": w(146, 1.95), "until": DUR, "black": True,
     "lines": [["KAMMERWELT", "title"], ["FOLGE 2 FOLGT", "name"], ["K-03 · THE HOLLOW SISTER", "sub"]]},
]
TICK = "assets/k3d_e01/tick.wav"
sfx = [{"file": TICK, "at": h, "gain_db": -6 + 6 * (j / len(HOPS1))} for j, h in enumerate(HOPS1[:-1])]
sfx += [{"file": TICK, "at": h, "gain_db": -8 + 4 * (j / len(HOPS2))} for j, h in enumerate(HOPS2[:-1])]
sfx += [
    {"file": "assets/pilot/sfx_sting1.mp3", "at": T_STOP, "gain_db": -4},
    {"file": "assets/k3d_e01/sfx_alarm.mp3", "at": round(T_STOP + 0.1, 3), "until": T3D, "gain_db": 2},
    {"file": "assets/k3d_e01/sfx_legs.mp3", "at": w(12, -0.5), "gain_db": 12},
    {"file": "assets/k3d_e01/sfx_sigh.mp3", "at": w(16, 0.0), "gain_db": 14},
    {"file": "assets/k3d_e01/sfx_crack.mp3", "at": HITS[0], "gain_db": 6},
    {"file": "assets/k3d_e01/sfx_crack.mp3", "at": HITS[1], "gain_db": 8},
    {"file": "assets/k3d_e01/sfx_shatter.mp3", "at": HITS[2], "gain_db": -2},
    {"file": "assets/k3d_e01/sfx_door.mp3", "at": w(28, 0.05), "gain_db": -6},
    {"file": "assets/k3d_e01/sfx_legs.mp3", "at": w(42, -0.5), "gain_db": 16},
    {"file": "assets/pilot/sfx_sting1.mp3", "at": we(46, -0.2), "gain_db": -10},
    {"file": "assets/k3d_e01/sfx_run.mp3", "at": w(47, -0.55), "until": w(56, 0.2), "gain_db": -6},
    {"file": "assets/k3d_e01/sfx_pluck.mp3", "at": w(71, 0.0), "gain_db": 4},
    {"file": "assets/k3d_e01/sfx_legs.mp3", "at": w(76, -0.7), "gain_db": 12},
    {"file": "assets/pilot/sfx_snowsteps.mp3", "at": w(86, 0.0), "until": we(97), "gain_db": -6},
    {"file": "assets/k3d_e01/sfx_pluck.mp3", "at": w(95, 0.05), "gain_db": 0},
    {"file": "assets/k3d_e01/sfx_legs.mp3", "at": w(98, -0.55), "gain_db": 16},
    {"file": "assets/k3d_e01/sfx_sigh.mp3", "at": we(106, 0.25), "gain_db": 22},
    {"file": "assets/k3d_e01/sfx_freeze.mp3", "at": we(117, -0.1), "gain_db": 2},
    {"file": "assets/k3d_e01/sfx_breakout.mp3", "at": w(121, 0.08), "src": 1.9, "gain_db": 0},
    {"file": "assets/k3d_e01/sfx_door.mp3", "at": w(125, 0.1), "gain_db": 0},
    {"file": "assets/k3d_e01/sfx_legs.mp3", "at": w(130, -0.4), "gain_db": 10},
    {"file": "assets/k3d_e01/sfx_pluck.mp3", "at": w(136, 0.0), "gain_db": 6},
    {"file": "assets/pilot/sfx_sting1.mp3", "at": T_STOP2, "gain_db": -6},
]
story = {
    "id": "k3d_e01",
    "title": "KAMMERWELT 3D · Folge 1 · THE WIDOW + SANDUHR (v2)",
    "fps": 30,
    "duration": DUR,
    "render": {"res": [1080, 1920], "samples": 6, "preview_res": [270, 480], "preview_samples": 4, "volumetrics": True},
    "render_frames": [int(round(T3D * 30)) + 1, int(round(CL0 * 30)) + 1],
    "ui": {"clip": "ui/k3d_e01/renders/ui.mp4", "a": [0, T3D], "b": [CL0, DUR], "plan": "ui/k3d_e01/ui_plan.json"},
    "draw": {"series": "k3d", "episode": 1, "monster": "widow", "item": "hourglass", "reel_seed": E1["reel_seed"], "path": PATH1,
             "next": {"episode": 2, "monster": "hollow_sister", "reel_seed": E2["reel_seed"], "path": PATH2}},
    "vo": {"file": "assets/k3d_e01/vo.mp3", "words": "assets/k3d_e01/words.json", "segments": segments, "gain_db": 0},
    "environments": [{"type": "winter_cabin", "args": {"extra_pines": [list(p) for p in EXTRA_PINES], "bunker": list(BUNKER), "interior": True,
                                                       "moon_light": 1.9, "sky_fill": 1300, "world_strength": 1.8,
                                                       "extra_lights": [{"kind": "SPOT", "loc": [-5.2, -1.2, 7.5], "target": [-6.0, 1.8, 1.6],
                                                                         "energy": 1400, "color": [0.7, 0.8, 1.0], "size": 0.6,
                                                                         "spot": [0.9, 0.5]}]}}],
    "cast": cast,
    "props": props,
    "actions": A,
    "freeze": [{"from": FZ0, "to": FZ1, "keep": ["hero", "hg", "ring", "cabin_hinge", "cabin_door", "cabin_knob", "cam_"]}],
    "grade": [{"from": FZ0, "to": FZ1, "saturation": 0.3, "blue": 0.14}],
    "shots": S,
    "cards": cards,
    "subtitles": {"max_words": 4, "keywords": {
        "kammern": "o", "monster": "r", "dreizehn": "r", "maske": "r", "schläge": "r", "notfallspind": "o", "sanduhr": "b", "still": "b",
        "sekunden": "b", "mal": "o", "rennst": "r", "licht": "c", "fäden": "r", "faden": "r", "zittert": "r", "dunkelheit": "r",
        "verrät": "r", "kapuze": "o", "tickern": "r", "dir": "r", "zerreißen": "r", "eins": "b", "zwei": "b", "drei": "b",
        "weiter": "c", "tür": "g", "leer": "o", "zupft": "r", "labor": "o", "kammer": "r"}},
    "audio": {
        "target_lufs": -14,
        "bed": [{"file": "assets/pilot/music_drone.mp3", "gain_db": -19, "loop": True},
                {"file": "assets/k3d_e01/amb_lab.mp3", "gain_db": 2, "loop": True, "windows": [[0, T3D], [CL0, DUR]]},
                {"file": "assets/pilot/amb_wind.mp3", "gain_db": 4, "loop": True, "windows": [[T3D, CL0]]}],
        "silence": [[round(T_STOP - 0.6, 3), round(T_STOP - 0.05, 3)], [we(97, 0.05), w(98, -0.05)], [we(117, 0.6), w(121, -0.2)]],
        "sfx": sfx,
    },
}
with open(os.path.join(HERE, "k3d_e01.json"), "w", encoding="utf-8") as fh:
    json.dump(story, fh, ensure_ascii=False, indent=1)
print(f"k3d_e01.json: {DUR} s, {len(S)} Einstellungen ({len(S) - 2} in 3D), {len(A)} Aktionen; 3D {T3D:.2f}–{CL0:.2f} s; "
      f"Auswahl {PATH1} Stopp {T_STOP} s; Cliffhanger {PATH2}")
