"""Erzeugt stories/k3d_e01.json – KAMMERWELT 3D, Folge 1: THE WIDOW (K-13) + SANDUHR.

Die Ziehung ist echt und gespeichert (videos/_serie/db20/draws20.json, Serie "k3d"): Folge 1 = widow + hourglass,
Folge 2 = hollow_sister + scanner.  Der Scanner-Weg kommt aus draw20.path(reel_seed, Ergebnis).
Alle Zeiten hängen an Wörtern der Sprecherspur ({"i": Index} = Wortbeginn, {"ie": Index} = Wortende).

  python3 stories/k3d_e01_gen.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "videos", "_serie", "db20"))
import draw20  # noqa: E402

draws = json.load(open(os.path.join(REPO, "videos", "_serie", "db20", "draws20.json"), encoding="utf-8"))["series"]["k3d"]["episodes"]
E1, E2 = draws["1"], draws["2"]
assert E1["monster"] == "widow" and E1["item"] == "hourglass" and E2["monster"] == "hollow_sister"
K13, K03 = 12, 2
PATH1 = draw20.path(E1["reel_seed"], K13)
PATH2 = draw20.path(E2["reel_seed"], K03)
assert PATH1[-1] == K13 and PATH2[-1] == K03

LO = (300.0, 0.0, 0.0)


def L(x, y, z=0.0):
    return [round(LO[0] + x, 3), round(LO[1] + y, 3), round(z, 3)]


def pod(i):
    return (-2.6, 2.0 + 2.8 * i) if i < 10 else (2.6, 2.0 + 2.8 * (i - 10))


def heading(dx, dy):
    """rot_z (Grad), damit die Vorderseite (-Y) in Richtung (dx, dy) zeigt."""
    return round(math.degrees(math.atan2(dx, -dy)), 1)


def w(i, d=0.0):
    return {"i": i, "d": d} if d else {"i": i}


def we(i, d=0.0):
    return {"ie": i, "d": d} if d else {"ie": i}


def at_(t):
    return round(t, 3)


# --------------------------------------------------------------------------- Sprecherspur-Abschnitte
# Schnitte nur in gemessenen Atempausen (silencedetect -42 dB); Lücken = Handlung ohne Sprache.
SEG = [  # (quelle_von, quelle_bis, lücke_danach)
    (0.00, 5.55, 2.40),    # Hook -> Scanner läuft
    (5.55, 13.75, 3.20),   # K-13 ... drei Schläge -> Ausbruch
    (13.75, 21.55, 0.80),  # Spind, Sanduhr, Regel -> Wald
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

# --------------------------------------------------------------------------- Wald: Bäume + Fäden
EXTRA_PINES = [(-2.45, -3.3, 7.5), (2.35, -3.1, 8.0), (-2.4, -1.95, 7.0), (2.45, -1.75, 8.5), (-2.55, -0.55, 6.5), (2.35, -0.4, 6.8),
               (-3.4, 0.9, 7.0), (2.95, 0.7, 7.5), (-4.85, 1.2, 7.0), (-7.55, 2.5, 8.0), (-3.2, -6.6, 6.5), (3.0, -6.9, 7.0),
               (-4.6, -4.2, 8.0), (4.4, -4.6, 8.5)]
THREADS = {
    "T1": ((-2.3, -3.3, 1.42), (2.2, -3.1, 1.38)),
    "T2": ((-2.25, -1.95, 1.33), (2.3, -1.75, 1.36)),
    "T3": ((-2.4, -0.55, 1.4), (2.2, -0.4, 1.38)),
    "TP": ((-4.7, 1.2, 1.68), (-7.4, 2.5, 1.58)),
    "TW": ((2.05, 2.28, 1.45), (2.4, 4.05, 1.2)),
    "TA": ((-3.25, 0.9, 5.3), (2.8, 0.7, 5.4)),
    "D1": ((-2.3, -3.3, 2.6), (2.3, -1.75, 0.7)), "D2": ((2.2, -3.1, 2.9), (-2.25, -1.95, 3.4)),
    "D3": ((-2.25, -1.95, 0.6), (-2.4, -0.55, 2.5)), "D4": ((2.3, -1.75, 2.2), (2.2, -0.4, 0.8)),
    "D5": ((-2.4, -0.55, 3.1), (2.2, -0.4, 3.3)), "D6": ((-2.3, -3.3, 0.9), (-4.5, -4.2, 2.2)),
    "D7": ((2.2, -3.1, 1.0), (4.3, -4.6, 2.6)), "D8": ((-3.25, 0.9, 1.1), (-4.7, 1.2, 2.9)),
    "D9": ((2.8, 0.7, 2.4), (2.2, -0.4, 1.9)), "D10": ((-3.1, -6.6, 1.7), (-2.3, -3.3, 2.1)),
    "D11": ((2.9, -6.9, 2.3), (2.2, -3.1, 1.9)), "D12": ((-3.25, 0.9, 3.6), (-2.4, -0.55, 1.2)),
}
props = [{"id": "hg", "type": "hourglass", "attach": {"who": "hero", "bone": "fore_R", "side": "R", "offset": [0.0, -0.05, -0.08]}}]
props += [{"id": k, "type": "thread", "p0": list(p0), "p1": list(p1), "sag": 0.03 if k.startswith("T") else 0.08} for k, (p0, p1) in THREADS.items()]
HANG = (-0.7, 0.62)
props += [{"id": "silk", "type": "anchored_thread", "anchor": [HANG[0], HANG[1] + 0.95 * 0.85, 5.35], "to": "wd", "local": [0, 1.17, 0.87]},
          {"id": "clump", "type": "snowclump", "loc": [-6.0, 1.82, -30.0]}]

# --------------------------------------------------------------------------- Besetzung
P13 = pod(K13)
cast = [{"id": "hero", "kind": "character", "preset": "outcast", "loc": L(0.3, -1.6)[:2], "rot": 180, "expr": "neutral"},
        {"id": "wd", "kind": "monster", "type": "widow", "loc": L(P13[0] - 0.25, P13[1], 0.35), "rot": -90, "scale": 0.85}]

A = []


def act(at, who, do, **kw):
    d = {"at": at, "who": who, "do": do}
    d.update(kw)
    A.append(d)


# ---- Spinne im Labor
act(0, "wd", "w_mode", mode="fold")
act(0, "wd", "w_mask", yaw=180)                                     # Maske schaut zur Rückwand
act(0, "wd", "w_veil", until=DUR)
for k, leg in enumerate(("L1", "R2", "L2", "R1", "L3")):
    act(w(12, 0.12 * k), "wd", "w_tap", leg=leg, h=0.1)
act(w(14, -0.1), "wd", "w_mask", yaw=180, **{"from": w(14, -0.1)})
act(we(15, 0.4), "wd", "w_mask", yaw=0)                            # Eulen-Drehung zur Kamera
HIT0 = w(22, -0.5)                                                  # Ausbruch-Ton startet hier
HITS = [w(22, 1.45), w(22, 2.73), w(22, 3.75)]
GLASS = L(P13[0] - 0.9, P13[1], 1.3)
for k, (h, leg) in enumerate(zip(HITS, ("L0", "R0", "L0"))):
    hh = dict(h)
    hh["d"] = hh.get("d", 0) - 10 / 30
    act(hh, "wd", "w_strike", leg=leg, target=GLASS)
    if k == 2:
        h2 = dict(hh)
        h2["d"] += 0.03
        act(h2, "wd", "w_strike", leg="R0", target=L(P13[0] - 0.9, P13[1] + 0.25, 1.2))
    act(h, "wd", "w_key", loc=L(P13[0] - 0.45, P13[1], 0.35), rot=[0, 0, -90])
    hb = dict(h)
    hb["d"] += 0.25
    act(hb, "wd", "w_key", loc=L(P13[0] - 0.25, P13[1], 0.35), rot=[0, 0, -90])
act(HITS[0], None, "crack", pod=K13, dy=0.12, z=1.4, size=0.32, name="crackA")
act(HITS[1], None, "crack", pod=K13, dy=-0.18, z=1.15, size=0.5, name="crackB")
act(HITS[2], None, "shatter", pod=K13)
act(w(22), None, "alarm", until=w(46))
act(w(22), None, "pod_color", pod=K13, color=[1.0, 0.12, 0.08], energy=260)
out0 = dict(HITS[2]); out0["d"] += 0.1
out1 = dict(HITS[2]); out1["d"] += 0.45
out2 = dict(HITS[2]); out2["d"] += 0.8
out3 = dict(HITS[2]); out3["d"] += 2.6
act(out0, "wd", "w_mode", mode="stand")
act(out0, "wd", "w_key", loc=L(P13[0] - 0.4, P13[1], 0.0), rot=[0, 0, -90])
act(out1, "wd", "w_key", loc=L(1.0, P13[1] - 0.2, 0.0), rot=[0, 0, -120])
act(out2, "wd", "w_key", loc=L(0.6, P13[1] + 1.0, 0.0), rot=[0, 0, 180])
act(out3, "wd", "w_key", loc=L(0.4, 22.0, 0.0), rot=[0, 0, 180])
act(w(29), "wd", "w_key", loc=L(0.3, 25.5, 0.0), rot=[0, 0, 180])
act(w(34), "wd", "w_key", loc=L(0.3, 25.5, 0.0), rot=[0, 0, 0])      # dreht sich am Gangende zu dir um
act(w(42), "wd", "w_tap", leg="L0", h=0.15)
act(w(44), "wd", "w_tap", leg="R0", h=0.15)
act(w(47, -0.4), "wd", "w_key", loc=L(0.3, 25.5, 0.0), rot=[0, 0, 0], interp="CONSTANT")

# ---- Labor: Scanner, Spind, Held
act(w(6), None, "scan", path=PATH1, until=w(11, 0.25))
act(w(28, 0.1), None, "locker_open", dur=12)
act(0, "hero", "idle", until=w(16), energy=0.7)
act(w(16, 0.3), "hero", "expr", name="verängstigt")
act(w(22, 0.1), "hero", "startle", expr="panisch")
act(w(28), "hero", "walk", to=L(1.15, -2.45)[:2], until=w(32))
act(w(32), "hero", "turn", rot=heading(0.45, -0.75), dur=6)
act(w(32), "hero", "pose", bones={"arm_R": [-70, 0, 8], "fore_R": [-30, 0, 0]})
act(w(33, 0.2), "hero", "pose", bones={"arm_R": [-62, 0, 12], "fore_R": [-58, 0, 0]})
act(w(33, 0.2), None, "hg_show", id="lab_hourglass", on=False)
act(0, None, "hg_show", id="hg", on=False)
act(w(33, 0.2), None, "hg_show", id="hg", on=True)
act(0, None, "hg_sand", id="hg", top=0.9, bot=0.25)
act(w(33, 0.2), "hero", "expr", name="nervös")
act(w(36), "hero", "turn", rot=180, dur=14)
act(w(36), "hero", "hold_up", k=1.0)

# ---- Wald
act(w(47, -0.3), "hero", "place", loc=[-0.3, -9.0], rot=180)
act(w(47, -0.3), "hero", "expr", name="panisch")
act(w(47), "hero", "walk", **{"from": [-0.3, -9.0]}, to=[-0.55, -4.4], until=w(56), run=True)
act(w(56), "hero", "stand")
act(w(56, 0.05), "hero", "expr", name="verängstigt")
act(w(57), "hero", "head", yaw=-20, pitch=8, dur=14)
act(w(61), "hero", "head", yaw=22, pitch=10, dur=16)
act(w(64), "hero", "head", yaw=38, pitch=0, dur=14)
act(w(82), "hero", "head", yaw=0, pitch=0, dur=10)
act(w(82, 0.2), "hero", "expr", name="nervös")
act(w(86), "hero", "crouch_walk", **{"from": [-0.55, -4.4]}, to=[HANG[0], HANG[1] - 0.15], until=w(97, 0.6), cycle=18, lean=30, crouch=1.0)
act(w(94, 0.3), "hero", "expr", name="verängstigt")
act(w(98, 0.3), "hero", "expr", name="verängstigt")   # "panisch" (offener Mund) wirkt in der Nahaufnahme wie Lachen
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
act(w(126), "hero", "startle", expr="panisch")
act(w(129), "hero", "hold_up", k=0.9)
act(w(129, 0.2), "hero", "expr", name="traurig")
act(w(133), "hero", "idle", until=DUR - 0.1, energy=0.6)

# ---- Spinne im Wald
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
act(w(131), "wd", "w_key", loc=[2.3, 1.35, 0.0], rot=[0, 0, 180])
act(w(136, -0.35), "wd", "w_strike", leg="R0", target=[2.18, 2.85, 1.33])
act(w(136, 0.0), None, "vibrate", id="TW", amp=0.05, dur=36)

# ---- Fäden: unsichtbar bis zur Entdeckung, dann Glitzern
act(0, None, "glint", strength=0.0)
act(w(59), None, "glint", strength=0.0)
act(w(60), None, "glint", strength=1.6)
act(w(61), None, "glint", strength=0.55)
act(w(107), None, "glint", strength=0.55)
act(w(109), None, "glint", strength=2.0)
act(w(112), None, "glint", strength=0.7)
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

# ---- Labor am Schluss: nächste Kammer
act(w(140), None, "scan", path=PATH2, until=w(146, 0.45))
act(w(146, 0.5), None, "pod_color", pod=K03, color=[1.0, 0.12, 0.08], energy=25)

# --------------------------------------------------------------------------- Einstellungen
S = []


def shot(sid, start, kind, **kw):
    d = {"id": sid, "start": start, "kind": kind}
    d.update(kw)
    S.append(d)


p13c = L(P13[0], P13[1], 1.55)
shot("l01", 0, "wide", **{"from": L(0, -2.9, 3.7), "to": L(0, -1.2, 3.1), "look": L(0, 14, 1.0), "lens": 20, "lens_end": 22})
shot("l02", w(6), "wide", **{"from": L(-0.2, -2.2, 2.5), "to": L(0.2, 1.8, 2.1), "look_from": L(0, 10, 1.2), "look_to": L(0.6, 8.5, 1.3), "lens": 22})
shot("l03", w(10, -0.05), "wide", **{"from": L(-1.2, 4.6, 1.5), "to": L(-0.8, 5.4, 1.45), "look": L(P13[0], P13[1], 1.0), "lens": 30, "shake": 0.25})
shot("l04", w(12, -0.1), "wide", **{"from": L(0.4, 6.6, 0.9), "to": L(0.6, 6.9, 0.95), "look": L(2.4, 7.6, 0.7), "lens": 34})
shot("l05", w(14, -0.15), "wide", **{"from": L(1.25, 7.1, 1.2), "to": L(1.38, 7.4, 1.2), "look": {"obj": "wd_mask"}, "lens": 45})
shot("l06", w(16, -0.1), "close", subject="hero", offset=[0.05, 1.7, 0.0], offset_end=[0.05, 1.45, 0.0], lens=42, look_up=0.02)
shot("l07", w(22, -0.1), "wide", **{"from": L(0.0, 4.6, 1.45), "to": L(0.25, 5.4, 1.45), "look": p13c, "lens": 26, "shake": 0.45})
o = dict(HITS[2]); o["d"] -= 0.35
shot("l08", o, "wide", **{"from": L(-1.6, 3.4, 1.0), "to": L(-1.7, 4.0, 1.05), "look_from": L(2.2, 7.6, 1.1), "look_to": L(0.6, 16, 0.6), "lens": 22,
                          "shake": 0.7})
shot("l09", w(28, -0.2), "wide", **{"from": L(2.5, -2.0, 1.7), "to": L(2.4, -2.3, 1.6), "look": L(0.9, -2.3, 1.2), "lens": 24})
shot("l10", w(33, 0.25), "wide", **{"from": L(1.9, -2.2, 1.45), "to": L(1.95, -2.05, 1.45)}, look={"obj": "hg"}, lens=34,
     dof={"fstop": 2.0, "focus": {"obj": "hg"}})
shot("l11", w(42, -0.15), "ots", subject="hero", look=L(0.3, 25.0, 0.9), offset=[0.45, 0.65, 0.2], offset_end=[0.4, 0.55, 0.18], lens=28)
shot("f01", w(47, -0.25), "track", subject="hero", offset=[0.55, -2.3, 1.25], offset_end=[0.5, -1.9, 1.2], look=[0.9, 4.1, 1.5], lens=26,
     shake=0.6, lock_heading=True)
shot("f02", w(56, -0.1), "close", subject="hero", offset=[0.12, 1.7, 0.05], lens=42)
shot("f03", w(60, -0.1), "wide", **{"from": [1.2, -7.2, 1.55], "to": [1.0, -6.6, 1.6], "look": [-0.3, -2.6, 1.4], "lens": 24})
shot("f04", w(64, -0.1), "wide", **{"from": [-6.8, -0.6, 1.4], "to": [-6.7, -0.3, 1.45], "look_from": [-6.0, 1.82, 2.9], "look_to": [-6.0, 1.82, 1.8], "lens": 34})
shot("f05", w(74, -0.1), "wide", **{"from": [-6.0, 0.3, 0.5], "to": [-6.05, 0.35, 0.5], "look_from": [-11.0, 0.2, 0.7], "look_to": [-6.6, 1.9, 0.9],
                                   "lens": 26, "shake": 0.35})
shot("f06", w(82, -0.1), "close", subject="hero", offset=[-0.1, 1.8, 0.0], offset_end=[-0.1, 1.55, 0.0], lens=42)
shot("f07", w(86, -0.1), "track", subject="hero", offset=[2.0, 0.6, 0.85], look_up=0.85, lens=28)
shot("f08", w(94, -0.1), "close", subject="hero", offset=[1.1, 1.45, 0.25], lens=36, look_up=0.1)
shot("f09", we(97, 0.05), "wide", **{"from": [-0.15, -3.2, 0.45], "to": [-0.2, -2.8, 0.5], "look": [-0.7, 0.5, 2.4], "lens": 22})
shot("f10", w(102, -0.1), "close", subject="hero", offset=[0.0, 1.55, -0.3], lens=38, look_up=0.15)
shot("f11", w(105, -0.05), "wide", **{"from": [-0.05, 0.1, 0.9], "to": [-0.1, 0.15, 0.95], "look": {"obj": "wd_mask"}, "lens": 24})
shot("f12", we(106, 0.05), "wide", **{"from": [-0.35, -0.55, 2.05], "to": [-0.42, -0.35, 2.1], "look": {"obj": "wd_mask"}, "lens": 50,
                                     "dof": {"fstop": 2.2, "focus": {"obj": "wd_mask"}}})
shot("f13", w(107, -0.1), "wide", **{"from": [-0.6, -1.9, 1.6], "to": [-0.4, -6.8, 4.6], "look_from": [-0.7, 0.3, 1.5], "look_to": [-0.6, -0.5, 1.8],
                                    "lens": 24})
shot("f14", w(113, -0.1), "close", subject="hero", offset=[0.25, 0.65, -0.35], look={"obj": "hg"}, lens=36)
shot("f15", we(117, 0.3), "wide", **{"from": [0.6, -1.8, 1.3], "to": [0.7, -1.2, 1.35], "look_from": [-0.7, 0.4, 1.9], "look_to": [-0.9, 3.4, 1.5],
                                    "lens": 24})
shot("f16", w(121, -0.15), "wide", **{"from": [1.9, -2.4, 0.65], "to": [1.8, -2.1, 0.7], "look": [-0.65, 1.2, 1.0], "lens": 22, "shake": 0.5})
shot("f17", w(125, -0.1), "wide", **{"from": [0.9, -0.2, 1.25], "to": [0.8, 0.2, 1.25], "look": [-0.9, 4.1, 1.1], "lens": 28})
shot("f18", w(129, -0.1), "close", subject="hero", offset=[-0.25, 0.65, -0.38], look={"obj": "hg"}, lens=38,
     dof={"fstop": 2.2, "focus": {"obj": "hg"}})
shot("f19", w(133, -0.1), "wide", **{"from": [4.6, -1.3, 1.5], "to": [4.3, -0.8, 1.45], "look": [2.2, 2.9, 1.2], "lens": 30})
shot("l12", w(139, -0.1), "wide", **{"from": L(0, -0.8, 2.6), "to": L(0, 2.0, 2.2), "look": L(0, 11, 1.2), "lens": 22})
p03 = pod(K03)
shot("l13", w(146, 0.45), "wide", **{"from": L(0.6, p03[1] - 3.2, 1.5), "to": L(0.0, p03[1] - 2.4, 1.7), "look": L(p03[0], p03[1], 1.9),
                                    "lens": 30, "shake": 0.2})
cards = [
    {"at": 0.0, "until": we(3, 0.15), "lines": [["KAMMERWELT", "title"], ["FOLGE 1", "name"]]},
    {"at": w(10, 0.05), "until": we(11, 0.1), "lines": [["K-13", "name"], ["THE WIDOW", "title"]]},
    {"at": w(146, 1.95), "until": DUR, "black": True,
     "lines": [["KAMMERWELT", "title"], ["FOLGE 2 FOLGT", "name"], ["K-03 · THE HOLLOW SISTER", "sub"]]},
]
story = {
    "id": "k3d_e01",
    "title": "KAMMERWELT 3D · Folge 1 · THE WIDOW + SANDUHR",
    "fps": 30,
    "duration": DUR,
    "render": {"res": [810, 1440], "samples": 6, "preview_res": [270, 480], "preview_samples": 4, "volumetrics": True},
    "draw": {"series": "k3d", "episode": 1, "monster": "widow", "item": "hourglass", "reel_seed": E1["reel_seed"], "path": PATH1,
             "next": {"episode": 2, "monster": "hollow_sister", "reel_seed": E2["reel_seed"], "path": PATH2}},
    "vo": {"file": "assets/k3d_e01/vo.mp3", "words": "assets/k3d_e01/words.json", "segments": segments, "gain_db": 0},
    "environments": [{"type": "winter_cabin", "args": {"extra_pines": [list(p) for p in EXTRA_PINES]}},
                     {"type": "lab_chambers", "args": {"widow_slot": K13, "sister_slot": K03}}],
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
                {"file": "assets/k3d_e01/amb_lab.mp3", "gain_db": 2, "loop": True},
                {"file": "assets/pilot/amb_wind.mp3", "gain_db": 4, "loop": True}],
        "silence": [[we(97, 0.05), w(98, -0.05)], [we(117, 0.6), w(121, -0.2)]],
        "sfx": [
            {"file": "assets/k3d_e01/sfx_scanner.mp3", "at": w(6, -0.2), "gain_db": 12},
            {"file": "assets/k3d_e01/sfx_scanner.mp3", "at": w(140, -0.2), "gain_db": 10},
            {"file": "assets/k3d_e01/sfx_legs.mp3", "at": w(12, -0.5), "gain_db": 14},
            {"file": "assets/k3d_e01/sfx_sigh.mp3", "at": w(16, 0.0), "gain_db": 14},
            {"file": "assets/k3d_e01/sfx_breakout.mp3", "at": HIT0, "gain_db": 2},
            {"file": "assets/k3d_e01/sfx_alarm.mp3", "at": w(22, 0.2), "until": w(33), "gain_db": 6},
            {"file": "assets/k3d_e01/sfx_crack.mp3", "at": HITS[0], "gain_db": 6},
            {"file": "assets/k3d_e01/sfx_shatter.mp3", "at": HITS[2], "gain_db": -2},
            {"file": "assets/k3d_e01/sfx_legs.mp3", "at": dict(HITS[2], d=HITS[2]["d"] - 0.2), "gain_db": 16},
            {"file": "assets/k3d_e01/sfx_door.mp3", "at": w(28, 0.0), "gain_db": -4},
            {"file": "assets/pilot/sfx_sting1.mp3", "at": w(42, -0.1), "gain_db": -10},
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
            {"file": "assets/pilot/sfx_sting1.mp3", "at": w(146, 0.45), "gain_db": -6},
        ],
    },
}
with open(os.path.join(HERE, "k3d_e01.json"), "w", encoding="utf-8") as fh:
    json.dump(story, fh, ensure_ascii=False, indent=1)
print("k3d_e01.json:", DUR, "s,", len(S), "Einstellungen,", len(A), "Aktionen; Scanner F1", PATH1, "F2", PATH2)
