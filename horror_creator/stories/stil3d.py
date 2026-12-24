"""Testsequenz (10 s) für den neuen Stil „3D-HORROR“: Dorf, Gesicht, Monster ganz, Monstergesicht, beide zusammen.
Alle Kameras fahren wirklich im Raum (mode="full")."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k3d_f1 import G, turmfrei  # noqa: E402
from stiltest import base, camera, frei, moon_to  # noqa: E402

ID = "stil3d"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from hc.stil3d_look import LOOK  # noqa: E402,F401


def welt(cocons=True):
    from hc import core as C, horror3d as S
    V, mk = base(); turmfrei(); S.naesse(); E = C.collection("env")
    if cocons:                                                 # die Bewohner von Fadenau
        for i, (x, y, z, l, s) in enumerate(((-1.15, 5.6, 4.0, 1.55, .72), (1.75, 8.6, 4.4, 1.6, 1.0), (.35, 12.2, 5.0, 1.55, 1.3), (-2.3, 15.0, 4.6, 1.4, .8), (2.4, 17.5, 4.6, 1.6, .7))):
            S.kokon(E, (V.street_x(y) + x, y, z), l, s, 20 + i); V.silk(f"tragfaden{i}", (V.street_x(y) - 4.2, y - .4, z + .45), (V.street_x(y) + 4.4, y + .5, z + .35), sag=.30, r=.010, coll=E, side=i)
        S.netz(E, (V.street_x(3) - 2.95, 4.9, 2.1), (.55, -1, .05), 1.25, 3); S.netz(E, (V.street_x(10) + 3.4, 10.4, 2.4), (-.6, -1, .1), 1.5, 5, 15)
    return V, mk, S


def held(S, V, x, y, rot):
    from hc import core as C
    z = V.ground_z(x, y) + .03; h = S.Held(loc=(x, y, z), coll=C.collection("dyn")); h.ort(1, (x, y, z), rot); return h


def widow(S, V, surface=None):
    from hc import core as C
    w = S.Widow3D("wd", scale=G, coll=C.collection("dyn")); w.surface = surface or V.ground_z; return w


def lampen(mk, *n, k=1.0):
    return [(tuple(mk[f"lamp{i}"]), (1, .52, .20), k) for i in n]


# ------------------------------------------------------------------ 1 Fahrt durchs Dorf
def s_dorf(N):
    from hc import core as C, render as R
    V, mk, S = welt(); hx = lambda y: V.street_x(y) + .15  # noqa: E731
    import bpy
    for m in bpy.data.materials:                      # lange Fahrt: starker Glanz läse sich als verwischter Fleck auf dem Weg
        b = m.node_tree and m.node_tree.nodes.get("Principled BSDF")
        if b and "ground_path" in m.name:
            b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = .62, .35
    cam = camera((V.street_x(-4) - .5, -5.2, 2.7), (V.street_x(6), 7, 2.2), 24)
    S.fahrt(cam, [(1, (V.street_x(-4) - 1.0, -5.6, 3.0), (V.street_x(6) + .3, 7, 1.75), 25), (N, (V.street_x(0) + .15, -1.7, 1.55), (V.street_x(8) + .1, 9, 2.25), 25)], N, .05, 1)
    moon_to((.10, 1, .62)); S.nacht(cam, az=-66, el=40, mond=5.6, himmel=.75); frei(cam, 9, 16)
    h = held(S, V, hx(2.2), 2.2, 180); h.gehen(1, N, (hx(2.2), 2.2), (hx(4.3), 4.3), z=lambda x, y: V.ground_z(x, y) + .03, angst=.8)
    h._kopf = True
    for f, a in ((1, 0), (18, 34), (32, 30), (46, -30), (N, -26)):
        h.haltung(f, {"head": (-9, 0, a), "neck": (0, 0, a * .3)})
    R.light("rot", "POINT", (V.street_x(33), 30.6, 2.2), (0, 0, 0), 420, (1, .10, .05), .5, coll=C.collection("env"))
    h.fertig(); return dict(cam=cam, dyn=[], ground=V.ground_z, lampen=lampen(mk, 0, 1, 3) + [((V.street_x(33), 30.8, 2.4), (1, .10, .05), 1.6)])


# ------------------------------------------------------------------ 2 Gesicht: er hört etwas; hinter ihm gehen zwei Lichter an
def s_gesicht(N):
    V, mk, S = welt(); x, y = V.street_x(0) + .1, 0.0
    a, z = (x + .30, y - 2.05, 1.38), (x - .20, y + .05, 1.42)
    cam = camera(a, z, 38); S.fahrt(cam, [(1, a, z, 37), (N, (x + .22, y - 1.62, 1.40), (x - .10, y + .02, 1.45), 36)], N, .012, 2)
    moon_to((.5, 1, .55)); S.nacht(cam, az=112, el=30, mond=4.4, himmel=.42, kante=60, kante_ziel=(x, y, 1.45))
    h = held(S, V, x, y, -8); h.expr(1, "neutral", blend=0); h.stehen(1, 12, 1.2)
    h.look(1, 0, 0); h.look(8, 0, 0); h.look(11, .28, .05); h.look(20, .28, .05); h.look(23, -.26, .08); h.look(31, -.26, .08); h.look(35, .30, 0)
    h.blink(4); h.expr(14, "lauscht", 4); h.expr(27, "verunsichert", 5); h.expr(41, "ängstlich", 6); h.expr(57, "erschrocken", 4)
    ha = lambda f, r, p=0, ro=0, c=0, s=0: h.haltung(f, {"head": (p, ro, r * .66), "neck": (2, 0, r * .34), "chest": (3 + c, 0, r * .14), "clav_L": (0, -s, 0), "clav_R": (0, s, 0)})  # noqa: E731
    ha(1, 0, 2); ha(9, 0, 2); ha(13, 5, -4, 0, -2, 4); ha(20, 8, -3, 4, 0, 5); ha(26, -13, -2, -5, 0, 5); ha(32, -14, -2, -5, 1, 6); ha(52, 42, 0, 4, 0, 8); ha(56, 44, 0, 5, 0, 9); ha(60, 36, 9, 0, -7, 14); ha(N, 37, 7, 0, -5, 13)
    w = widow(S, V, V.ground_z); wx, wy = V.street_x(6.5) - 2.42, 6.4
    w.key(1, (wx, wy + 1.2, .15), (4, 0, 10)); w.key(34, (wx, wy + .6, .15), (4, 0, 10)); w.key(N, (wx + .05, wy, .10), (10, 0, 12))
    w.mode(0, "stand"); w.kopf(1, 0, 4, 0); w.kopf(40, 0, 2, 0); w.kopf(58, 0, -2, 24); w.kopf(N, 0, -2, 27)
    w.augen(1, .06); w.augen(28, .06); w.augen(34, 1.0); w.augen(N, 1.0); w.finish(1, N); h.fertig()
    return dict(cam=cam, dyn=[], ground=V.ground_z, lampen=lampen(mk, 0, 1))


# ------------------------------------------------------------------ 3 Monster ganz: schleicht über den First, stürzt vor, hält an
def s_dach(N):
    V, mk, S = welt(False); roof = mk["h3"]["roof"]; sx = V.street_x(8)
    A, B, D_ = (-5.15, 11.5), (-4.55, 10.9), (-3.85, 9.75); z = lambda p, d=.10: roof(*p) + d  # noqa: E731
    cam = camera((sx + .9, 5.4, .75), (-4.3, 10.3, 3.9), 24); S.fahrt(cam, [(1, (sx + 1.7, 3.9, 1.5), (-4.4, 10.8, 4.75), 25), (N, (sx + .5, 4.1, .95), (-3.95, 9.9, 4.75), 26)], N, .035, 3)
    moon_to((-.42, 1, .84)); S.nacht(cam, az=-62, el=40, mond=5.2, himmel=.65, fuell=150)
    w = widow(S, V, roof); face = 38
    w.key(1, (*A, z(A)), (6, 0, face - 22)); w.key(20, (*B, z(B, .06)), (12, 0, face - 10)); w.key(27, (*B, z(B, .0)), (9, 0, face - 8)); w.key(35, (*D_, z(D_, .22)), (17, 0, face)); w.key(N, (*D_, z(D_, .16)), (19, 0, face + 2))
    w.kopf(1, 26, 2, 0); w.kopf(14, 22, 0, 6); w.kopf(17, -14, -4, -12); w.kopf(27, -12, -4, -12); w.kopf(34, 0, -8, 0); w.kopf(42, 0, -8, 4); w.kopf(45, 6, -8, -36); w.kopf(N, 6, -9, -40)
    w.kiefer(1, 2); w.kiefer(36, 3); w.kiefer(44, 24); w.kiefer(N, 19); w.augen(1, .8); w.augen(30, .5); w.augen(37, 1.1)
    w.wind(1, N, 1.4); w.finish(1, N)
    return dict(cam=cam, dyn=[], ground=roof, lampen=lampen(mk, 0, 1))


# ------------------------------------------------------------------ 4 Monstergesicht
def s_maske(N):
    from mathutils import Vector
    V, mk, S = welt(False); roof = mk["h3"]["roof"]; wx, wy = -3.8, 10.0; wz = roof(wx, wy) + .05; a = 24
    w = widow(S, V, roof); w.key(1, (wx, wy, wz), (-8, 0, a)); w.key(N - 7, (wx, wy, wz + .04), (-8, 0, a)); v = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0))
    e = Vector((wx, wy, wz)) + v * .42; w.key(N, (e.x, e.y, e.z - .02), (-3, 0, a))
    fc = w._matrix(1) @ Vector((0, -.60, 1.17)); rt = Vector((v.y, -v.x, 0))
    p0, p1 = fc + v * 2.75 + rt * 1.25 + Vector((0, 0, -.55)), fc + v * 2.45 + rt * .30 + Vector((0, 0, -.30))
    cam = camera(p0, fc, 36); S.fahrt(cam, [(1, p0, fc + Vector((0, 0, -.04)), 35), (25, (p0 + p1) / 2, fc - rt * .15 + Vector((0, 0, -.09)), 35), (N, p1, fc + Vector((0, 0, -.03)), 38)], N, .014, 4)
    moon_to((-.5, 1, .75)); S.nacht(cam, az=100, el=28, mond=4.6, himmel=.36, kante=130, kante_ziel=fc)
    w.kopf(1, 34, 2, 0); w.kopf(9, 31, 2, -3); w.kopf(12, 6, 0, -20); w.kopf(19, 5, 0, -23); w.kopf(22, -4, -2, -31); w.kopf(31, -6, -3, -35); w.kopf(34, 0, -5, -6); w.kopf(N, 0, -4, 0)
    w.kiefer(1, 0); w.kiefer(13, 1); w.kiefer(30, 17); w.kiefer(34, 12); w.kiefer(39, 40); w.kiefer(N, 44)
    w.augen(1, .9); w.augen(11, .9); w.augen(13, .12); w.augen(15, .9); w.augen(28, .45); w.augen(35, 1.25)
    w.wind(1, N, 1.6); w.finish(1, N)
    return dict(cam=cam, dyn=[], ground=roof, lampen=lampen(mk, 0, 1))


# ------------------------------------------------------------------ 5 beide: sie steht über ihm
def s_beide(N):
    V, mk, S = welt(); x, y = V.street_x(1) + .05, 1.0
    cam = camera((x + .75, y - 3.3, .55), (x, y + .8, 1.7), 24); S.fahrt(cam, [(1, (x + 1.35, y - 3.55, .60), (x + .10, y + 1, 1.45), 25), (N, (x + .35, y - 2.55, .50), (x + .02, y + .7, 1.95), 24)], N, .03, 5)
    moon_to((.2, 1, .8)); S.nacht(cam, az=-128, el=38, mond=4.4, himmel=.50, kante=45, kante_ziel=(x, y, 1.4), fuell=35)
    h = held(S, V, x, y, -6); h.stehen(1, 20, 1.4); h.expr(1, "ängstlich", blend=0); h.look(1, -.2, 0); h.look(14, -.2, 0); h.look(18, .28, 0); h.blink(9)
    st = {"spine": (-3, 0, 0), "chest": (-2, 0, 0), "arm_L": (-10, 12, 0), "arm_R": (-14, -12, 0), "fore_L": (-52, 0, 0), "fore_R": (-60, 0, 0), "clav_L": (0, -11, 0), "clav_R": (0, 11, 0)}
    h.haltung(28, {"head": (0, 0, 6), "neck": (2, 0, 2)}); h.stehpose(28); h.expr(33, "erschrocken", 3); h.haltung(32, {**st, "head": (8, 0, 4), "neck": (4, 0, 0), "thigh_L": (-10, -2, 0), "shin_L": (22, 0, 0), "thigh_R": (-6, 2, 0), "shin_R": (18, 0, 0)})
    h.haltung(42, {**st, "head": (2, 0, 18), "neck": (0, 0, 9)}); h.haltung(58, {**st, "head": (-20, 6, 14), "neck": (-9, 0, 8), "chest": (-6, 0, 8)}); h.haltung(N, {**st, "head": (-24, 8, 16), "neck": (-11, 0, 9), "chest": (-8, 0, 9)}); h.look(44, .2, .2); h.look(58, .22, .3)
    w = widow(S, V); p = lambda yy, zz: (V.street_x(yy) + .10, yy, zz)  # noqa: E731
    w.key(1, p(8.2, .5), (0, 0, -4)); w.key(24, p(4.6, .9), (4, 0, 0)); w.key(34, p(3.5, 1.05), (10, 0, 0)); w.key(56, p(2.85, 1.0), (22, 0, 0)); w.key(N, p(2.7, .92), (27, 0, 0))
    w.kopf(1, -14, 0, 0); w.kopf(22, 10, 0, 10); w.kopf(36, 0, -4, 0); w.kopf(52, 0, 2, 0); w.kopf(56, 0, 4, 30); w.kopf(N, 0, 6, 36)
    w.kiefer(1, 0); w.kiefer(44, 3); w.kiefer(62, 28); w.kiefer(N, 34); w.augen(1, .8); w.augen(40, .5); w.augen(54, 1.1); w.wind(1, N, 1.5)
    w.strike(22, "L0", (x + .85, y + .15, .05)); w.strike(29, "R0", (x - .85, y + .05, .05)); w.finish(1, N); h.fertig()
    return dict(cam=cam, dyn=[], ground=V.ground_z, lampen=lampen(mk, 0, 1))


Q = dict(full=6)
ACH = ("f1_props", "hero_plain", "horror3d")


def shot(i, n, fn, **k):
    return dict(id=i, frames=n, setup=fn, mode="full", module=ACH, quality=Q, **k)


SHOTS = [shot("s_dorf", 60, s_dorf, alle=((1, 60),)), shot("s_gesicht", 66, s_gesicht, alle=((1, 66),), unscharf=(3.2, 5.5), look=dict(fog=.05)), shot("s_dach", 54, s_dach, alle=((1, 54),)),
         shot("s_maske", 45, s_maske, unscharf=(6.5, 7), alle=((1, 45),), look=dict(fog=.05)), shot("s_beide", 75, s_beide, alle=((1, 75),))]
