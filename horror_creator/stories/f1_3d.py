"""MONSTER WORLD Folge 1 – THE ESCAPE im Stil „3D-HORROR“.  Drehbuch: stories/DREHBUCH-F1.md · Schnitt und Ton: scripts/f1_3d_schnitt.py
Kamera (Feedback des Nutzers): Zoom nur gezielt.  Normal steht die Kamera oder gleitet seitlich mit; heran geht es nur an Kammer 00."""
import inspect
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k3d_f1 as T  # noqa: E402
import stil3d as Z3  # noqa: E402
from stiltest import camera, frei, moon_to  # noqa: E402

from hc.stil3d_look import LOOK  # noqa: E402,F401

ID = "f1_3d"
_alt = T.base, T.turmfrei
W_, H_ = [], []                                            # in der Einstellung angelegte Widow / Held (für Mimik nach dem Aufbau)


def neu(kokons=False, himmel=.55, mond=.80, fuell=.45):
    """stellt die bewährten Aufbauten aus k3d_f1 auf den neuen Stil um: Figuren, nasse Welt, hartes Mondlicht"""
    from hc import core as C, f1_props as P, horror3d as S
    W_.clear(); H_.clear()

    def base():
        V, mk = _alt[0](); S.naesse(); matt()
        if kokons:
            E = C.collection("env")
            for i, (x, y, z, l, s) in enumerate(((-1.15, 5.6, 4.0, 1.55, .72), (1.75, 8.6, 4.4, 1.6, 1.0), (.35, 12.2, 5.0, 1.55, 1.3), (-2.3, 15.0, 4.6, 1.4, .8), (2.4, 17.5, 4.6, 1.6, .7))):
                S.kokon(E, (V.street_x(y) + x, y, z), l, s, 20 + i); V.silk(f"tragfaden{i}", (V.street_x(y) - 4.2, y - .4, z + .45), (V.street_x(y) + 4.4, y + .5, z + .35), sag=.30, r=.010, coll=E, side=i)
            S.netz(E, (V.street_x(3) - 2.95, 4.9, 2.1), (.55, -1, .05), 1.25, 3); S.netz(E, (V.street_x(10) + 3.4, 10.4, 2.4), (-.6, -1, .1), 1.5, 5, 15)
        T.mk_ = mk; return V, mk

    def held(x, y, rot, V, name="hero"):
        h = S.Held(loc=(x, y, V.ground_z(x, y) + .03), coll=C.collection("dyn"), name=name); h.ort(1, (x, y, V.ground_z(x, y) + .03), rot); H_.append(h); return h

    def widow(V, surface=None):
        w = S.Widow3D("wd", scale=T.G, coll=C.collection("dyn")); w.surface = surface or V.ground_z; W_.append(w); return w

    def licht(cam, az=-55, el=42, power=2.6, fu=70):
        S.nacht(cam, az, el, power * mond, himmel, fuell=fu * fuell)
    T.base, T.held, T.widow, T.licht = base, held, widow, licht
    if not issubclass(P.Weberin, S.Widow3D):
        P.Weberin = S.Widow3D
    return S


def matt():
    import bpy
    for m in bpy.data.materials:
        b = m.node_tree and m.node_tree.nodes.get("Principled BSDF")
        if b and "ground_path" in m.name:
            b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = .55, .42


def lampen(ctx, *extra):
    mk = getattr(T, "mk_", None)
    ctx["lampen"] = ([(tuple(mk[f"lamp{i}"]), (1, .52, .20), .8) for i in (0, 1, 3)] if mk else []) + list(extra); return ctx


def leben(w, N, augen=((1, .9),), kiefer=(), wind=1.3):
    for f, a in augen:
        w.augen(f, a)
    for f, g in kiefer:
        w.kiefer(f, g)
    w.wind(1, N, wind)


def schwenk(ctx, grad, lens=None):
    """Bildausschnitt drehen (positiv = nach links), damit niemand am Rand abgeschnitten ist"""
    from mathutils import Matrix
    c = ctx["cam"]; lo = c.location.copy(); R3 = Matrix.Rotation(math.radians(grad), 3, "Z") @ c.matrix_basis.to_3x3(); c.rotation_mode = "QUATERNION"; c.rotation_quaternion = R3.to_quaternion(); c.location = lo
    if lens:
        c.data.lens = lens
    return ctx


def dampf2d(x, y, br, ho, k=.5):
    """weicher Dampf über der Tasse (Kamera steht): x, y = Mitte des Tassenrands in Bildanteilen"""
    import cv2
    import numpy as np

    def fn(im, f, t):
        H, W = im.shape[:2]; h, w = int(ho * H), int(br * W); v, u = np.mgrid[0:h, 0:w].astype(np.float32); v = 1 - v / h; u = u / w - .5; a = np.zeros((h, w), np.float32)
        for i in range(4):
            c = .10 * (i - 1.5) * (1 - v * .4) + (.03 + .16 * v) * np.sin(v * (5 + i) - t * (1.5 + .2 * i) + i * 2.1); b = .022 + .075 * v
            a += np.exp(-((u - c) / b) ** 2) * np.clip(v / .10, 0, 1) * (1 - v) ** 1.3 * (.55 + .45 * np.sin(v * 7 - t * 2.2 + i * 1.7))
        a = cv2.GaussianBlur(a, (0, 0), W * .006) * k; x0, y1 = int(x * W - w / 2), int(y * H); y0 = max(0, y1 - h); a = a[h - (y1 - y0):]; s0, s1 = max(0, x0), min(W, x0 + w); a = a[:, s0 - x0:s1 - x0, None]
        o = im.copy(); q = o[y0:y1, s0:s1]; o[y0:y1, s0:s1] = np.clip(q + (1 - q) * a * np.array((.95, .86, .74), np.float32) * .55, 0, 1); return o
    return fn


def tor_licht(k=1.4):
    from hc import f1_props as P
    return ((P.TX, P.PY + .6, P.PZ + 2.2), (1, .10, .05), k)


# ------------------------------------------------------------------ Dorf
def a_uhr(N):
    neu(); c = T.a_uhr(N); leben(W_[0], N); W_[0].kopf(1, 0, 0, 0); W_[0].kopf(30, 0, 6, 0); W_[0].kopf(38, 24, 14, -20); W_[0].kopf(N, 26, 16, -24)
    from hc import f1_props as P
    return lampen(c, ((P.TX, 30.0, 4.8), (1, .75, .42), .5))


def b_netze(N):
    """seitliche Fahrt vorbei an einer eingesponnenen Gestalt; ihre Finger zucken einmal"""
    S = neu(True); V, mk = T.base(); y = 8.6; x = V.street_x(y) + 1.75; from_ = (x - 1.75, y - 2.9, 2.15)
    cam = camera(from_, (x - .15, y + .3, 2.35), 30)
    S.fahrt(cam, [(1, from_, (x - .30, y + .1, 2.50), 30), (N, (x - .15, y - 3.0, 2.05), (x + .05, y + .1, 2.50), 30)], N, .02, 7)
    moon_to((-.35, 1, .75)); S.nacht(cam, az=-70, el=38, mond=5.0, himmel=.55, fuell=30)
    w = T.widow(V, mk["h4"]["roof"]) if False else None  # noqa: F841
    return lampen(dict(cam=cam, dyn=[], ground=V.ground_z))


# ------------------------------------------------------------------ Haus
def _stube(N, cam, look, lens, bein_=(), kerze=1.0):
    from hc import f1_props as P, render as R, village as V
    S = neu(); T.mk_ = None; V.sky_and_light(coll=T.E()); dampf = P.stube(T.E(), T.D()); c = camera(cam, look, lens); S.nacht(c, -100, 40, 1.5, .45)
    for i, o in enumerate(dampf):
        l = o.location.copy()
        for f in range(1, N + 20, 10):
            u = ((f / 60) + i / 3) % 1; o.location = l + type(l)((.02 * math.sin(f * .11 + i * 2), 0, u * .10)); o.scale = (.7 + .9 * u, 1, .6 + .7 * u); o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
    for o in dampf:
        __import__("bpy").data.objects.remove(o)            # Dampf kommt weich im Nachgang (dampf2d)
    _tasse(T.E())
    if bein_:
        b = P.bein("bein", T.D()); b.rotation_euler = (0, 0, math.radians(25))
        for f, x, z in bein_:
            b.location = (x, -.52, z); b.keyframe_insert("location", frame=f)
        R.light("beinlicht", "AREA", (-1.0, -1.9, 2.2), (.4, -.5, 1.4), 26, (.55, .72, 1.0), .8, coll=T.E())
    d = T.fertig(V, c, ground=lambda x, y: 0.0); d["lampen"] = [((.23, 1.42, 1.27), (1, .60, .26), .55 * kerze)]; return d


def _tasse(coll):
    """runde glatte Tasse und Kerze für nahe Bilder"""
    from mathutils import Vector
    from hc import craft as K
    k = K.Kit("tasse_nah", 77, coll); po, te, wa = K.mat("stone", "#d8d2c4", 2, .05, var=.02, rough=.28, spec=.55), K.mat("felt", "#4a240c", 3, 0, var=0, rough=.12, spec=.8), K.mat("felt", "#e2d5b2", 3, .1, rough=.45)
    c = Vector((-.06, 1.12, 1.065)); up = lambda z: c + Vector((0, 0, z))  # noqa: E731
    k.limb([up(-.002), up(.010), up(.035), up(.080), up(.122), up(.136), up(.137)], [.044, .056, .068, .079, .083, .083, .078], po, sides=72, jitter=0, smooth=True); k.ball(up(.139), (.0765, .0765, .002), te, wob=0, seg=64)
    k.limb([up(.137) + Vector((math.cos(a) * .0805, math.sin(a) * .0805, 0)) for a in [i * math.pi / 36 for i in range(73)]], [.0042] * 73, po, sides=10, jitter=0, smooth=True)
    k.limb([c + Vector((.074 + math.sin(q) * .046, 0, .070 + math.cos(q) * .043)) for q in [i * math.pi / 24 for i in range(25)]], [.0105] * 25, po, sides=14, jitter=0, smooth=True)
    p = Vector((.23, 1.42, 1.06)); k.limb([p, p + Vector((0, 0, .146)), p + Vector((0, 0, .152))], [.0275, .0265, .020], wa, sides=40, jitter=0, smooth=True)
    k.build(); k = K.Kit("flamme", 78, T.D()); k.limb([Vector((0, 0, z)) for z in (.0, .008, .022, .038, .054, .070, .080)], [.004, .0105, .0145, .0130, .0085, .0035, .0006], K.glow("flamme", "#ffc870", 11), sides=24, jitter=0, smooth=True)
    o = k.build(); o.location = p + Vector((0, 0, .156))
    for f in range(1, 90, 4):                              # Flamme flackert
        o.scale = (1 + .06 * math.sin(f * 1.3), 1, 1 + .14 * math.sin(f * .9) * math.sin(f * .37 + 1)); o.rotation_euler = (0, .10 * math.sin(f * .5), 0); o.keyframe_insert("scale", frame=f); o.keyframe_insert("rotation_euler", frame=f)


def c_fenster(N):
    return _stube(N, (-.42, -1.75, 1.72), (.02, 1.4, 1.42), 27)


def c_tasse(N):
    return _stube(N, (-.42, .30, 1.42), (.02, 1.25, 1.14), 42, kerze=.8)


def c_wanduhr(N):
    """innen 03:17, draußen setzt ein riesiges Bein auf"""
    return _stube(N, (.02, -1.55, 1.70), (.16, 2.8, 2.02), 40, ((1, -.10, 2.7), (30, -.10, 2.7), (37, -.16, 1.32), (41, -.16, 1.27), (N, -.16, 1.27)))


# ------------------------------------------------------------------ Gegenstand
T.REEL_STOP, T.REEL = 112, 27


def d_kiste(N):
    neu(); c = T.d_kiste(N); leben(W_[0], N); return lampen(schwenk(c, -1.5, 29), ((T.KX, T.KY - .1, T.KZ), (.35, 1, .55), .5))


def e_sanduhr(N):
    neu(); c = T.e_sanduhr(N); h = H_[0]; h.expr(1, "neutral", blend=0); leben(W_[0], N, kiefer=((1, 0), (66, 0), (80, 10))); return lampen(schwenk(c, -6))


def sanduhr_nah(coll, name="uhrglas"):
    """große Sanduhr mit beweglichem Sand: (Gestell, oben, unten, Strahl, Körner)"""
    from hc import craft as K
    ho, me, gl, gold = K.mat("wood", "wood_dark", 2, .8), K.mat("stone", "#a98444", 3, .4, rough=.35, spec=.6), K.mat("stone", "#a9c8d8", 2, .1, var=0, emit=.18, rough=.15, spec=.8), K.glow("sandgold", "#ffb63a", 2.4)
    k = K.Kit(name, 60, coll)
    for z in (-.105, .105):
        k.limb([(0, 0, z - .012), (0, 0, z + .012)], [.078, .078], ho, sides=28, jitter=.02); k.limb([(0, 0, z * .86 - .005), (0, 0, z * .86 + .005)], [.068, .068], me, sides=28, jitter=0)
    for i in range(3):
        a = 2.09 * i + .5; k.stick((math.cos(a) * .066, math.sin(a) * .066, -.1), (math.cos(a) * .066, math.sin(a) * .066, .1), .007, ho)
    for s in (1, -1):
        for i in range(10):
            a = i * .628 + .2; k.limb([(math.cos(a) * q, math.sin(a) * q, s * z) for q, z in ((.006, .003), (.020, .016), (.038, .032), (.049, .056), (.050, .088))], [.0011] * 5, gl, sides=4, jitter=0)
    g = k.build(); T_ = []
    for nm, pts, rr in (("oben", [(0, 0, .002), (0, 0, .018), (0, 0, .034), (0, 0, .052), (0, 0, .055)], [.003, .018, .036, .045, .030]), ("unten", [(0, 0, -.001), (0, 0, .012), (0, 0, .034), (0, 0, .058)], [.047, .044, .026, .002])):
        k = K.Kit(name + nm, 61, coll); k.limb(pts, rr, gold, sides=24, jitter=.01, smooth=True); o = k.build(); o.parent = g
        if nm == "unten":
            o.location = (0, 0, -.088)
        T_.append(o)
    k = K.Kit(name + "strahl", 62, coll); k.limb([(0, 0, .004), (0, 0, -.084)], [.0022, .0016], gold, sides=6, jitter=.3); st = k.build(); st.parent = g; ko = []
    for i in range(16):
        k = K.Kit(f"{name}korn{i}", 63 + i, coll); k.ball((0, 0, 0), .0022 + .0006 * (i % 3), gold, seg=8, rg=6, wob=.1); o = k.build(); o.parent = g; ko.append(o)
    return g, T_[0], T_[1], st, ko


def rieseln(u, N, a=1.0, b=.35, ende=None):
    """Sand läuft von Füllstand a nach b; ende = Bild, ab dem oben leer ist"""
    g, ob, un, st, ko = u
    for f in range(1, N + 1):
        t = min(1, (f - 1) / ((ende or N) - 1)); q = max(.001, a + (b - a) * t); s = q ** .45
        ob.scale = (s, s, s); ob.keyframe_insert("scale", frame=f); s = (1.02 - q) ** .4; un.scale = (s, s, max(.05, s)); un.keyframe_insert("scale", frame=f)
        lauf = ende is None or f < ende; st.scale = (1 + .5 * math.sin(f * 2.1), 1, 1) if lauf else (0, 0, 0); st.keyframe_insert("scale", frame=f)
        for i, o in enumerate(ko):
            p = ((f * .16) + i / 16 * 1.0 + (i * .37) % 1) % 1; h = -.004 - .078 * p * p; r_ = .003 + .020 * p ** 3 * (i % 5) / 4; w = i * 2.4
            o.location = (math.cos(w) * r_, math.sin(w) * r_, h); o.scale = (1, 1, 1) if lauf else (0, 0, 0); o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)


def hand(coll, h=None):
    """seine Hand hält die Sanduhr: vier Finger und Daumen am unteren Holz, dunkler Ärmel"""
    from hc import craft as K
    k = K.Kit("faust", 90, coll); m, a = K.mat("felt", "#0f0f12", 4, .25, var=.05, rough=.7, spec=.3), K.mat("weave", "#262a33", 3, .5, var=.06, rough=.8)
    k.ball((.012, .045, -.140), (.062, .050, .040), m, seg=20, rg=14, wob=.03)
    for i in range(4):
        z = -.092 - .021 * i; k.limb([(.066, .040, z), (.090, -.010, z), (.070, -.062, z), (.020, -.084, z + .002)], [.0125, .0130, .0122, .0098], m, sides=10, jitter=.03, smooth=True)
    k.limb([(-.045, .040, -.135), (-.086, -.012, -.112), (-.058, -.066, -.094)], [.015, .0145, .011], m, sides=10, jitter=.03, smooth=True)
    k.limb([(.012, .06, -.150), (.030, .10, -.25), (.055, .16, -.42)], [.052, .068, .080], a, sides=20, jitter=.03, smooth=True)
    return k.build()


def _uhr_nah(N, farbe=1.0):
    from hc import core as C, render as R
    S = neu(); V, mk = T.base(); hx, hy = V.street_x(-1.8) + .35, -1.8; z0 = 1.55
    cam = camera((hx - .02, hy - .92, z0 + .10), (hx, hy, z0 - .015), 50); moon_to((-.10, 1, .60)); S.nacht(cam, -118, 34, 4.4, .55, kante=8, kante_ziel=(hx, hy, z0))
    u = sanduhr_nah(T.D()); u[0].location = (hx, hy, z0); fa = hand(T.D()); fa.location = (hx, hy, z0)
    R.light("sandlicht", "POINT", (hx, hy - .02, z0 - .02), (0, 0, 0), 1.1, (1, .66, .25), .05, coll=T.E()); R.light("glas", "AREA", (hx - .7, hy - .8, z0 + .5), (hx, hy, z0), 5, (.6, .75, 1), .4, coll=T.E())
    return V, u, fa, cam


def e_nah(N):
    """er sieht sie an: Sanduhr groß vorn, sein Gesicht dahinter"""
    from hc import render as R
    S = neu(); V, mk = T.base(); hx, hy = 1.2, -1.6
    cam = camera((hx + .34, hy - 1.72, 1.52), (hx + .13, hy, 1.50), 33); moon_to((-.3, 1, .6)); S.nacht(cam, 118, 34, 4.4, .45, kante=45, kante_ziel=(hx, hy, 1.5))
    h = T.held(hx, hy, 4, V); h.expr(1, "überrascht", blend=0); h.expr(22, "verunsichert", 6); h.blink(16); h.look(1, .18, -.22); h.look(34, .10, -.12)
    h.stehpose(1, head=(9, 0, 10), neck=(4, 0, 5)); h.stehpose(26, head=(7, 0, 8), neck=(4, 0, 5), chest=(2, 0, 0)); h.stehpose(N, head=(3, 0, 3), neck=(3, 0, 2))
    u = sanduhr_nah(T.D()); u[0].location = (hx + .30, hy - .52, 1.40); u[0].scale = (1.15,) * 3; rieseln(u, 2, .98, .98); [(o.animation_data_clear(), setattr(o, "scale", (0, 0, 0))) for o in [u[3], *u[4]]]; fa = hand(T.D()); fa.location = u[0].location; fa.scale = (1.15,) * 3
    for f, r in ((1, -.10), (N, .22)):
        u[0].rotation_euler = (.05, 0, r); u[0].keyframe_insert("rotation_euler", frame=f)
    R.light("sandlicht", "POINT", (hx + .28, hy - .50, 1.42), (0, 0, 0), 5, (1, .64, .25), .05, coll=T.E()); h.fertig()
    return lampen(T.fertig(V, cam))


# ------------------------------------------------------------------ Faden
def f_arm(N):
    """Nah: sein Ärmel streift den Faden, der Faden schwingt"""
    from hc import f1_props as P
    S = neu(); V, mk = T.base(); hx, hy = V.street_x(3), 3.0
    cam = camera((hx + 1.35, hy + 1.25, 1.35), (hx + .02, hy + .02, 1.22), 34); moon_to((.1, 1, .56)); S.nacht(cam, -118, 32, 4.8, .75, kante=40, kante_ziel=(hx, hy, 1.3), fuell=45)
    h = T.held(hx, hy - .75, 180, V); h.gehen(1, 30, (hx - .05, hy - .75), (hx - .05, hy + .05), z=lambda x, y: V.ground_z(x, y) + .03, angst=.3); h.stehpose(36, arm_R=(-6, -15, 0), fore_R=(-24, 0, 0)); h.schreck(38)
    f = P.Faden((-2.4, hy + .16, 1.30), (hx + 1.9, hy + .24, 1.04), .05, .010, T.D(), "f0", .6); f.zittern(24, 24, 1.1, 2); h.expr(1, "verunsichert", blend=0); h.expr(30, "erschrocken", 3); h.fertig()
    return lampen(T.fertig(V, cam))


def f_faden(N):
    """das Zittern läuft von Haus zu Haus bis zu ihr aufs Dach"""
    from hc import f1_props as P
    S = neu(); V, mk = T.base(); hx, hy = V.street_x(3) - .05, 3.0
    cam = camera((hx + .15, hy - 5.0, 1.55), (hx - 1.95, 8.5, 2.95), 25); moon_to((.10, 1, .56)); S.nacht(cam, -118, 36, 4.8, .6, fuell=40)
    h = T.held(hx, hy, 180, V); h.stehpose(1, arm_R=(-8, -14, 0), fore_R=(-24, 0, 0)); h.horchen(12, 1, 24); h.stehen(50, N, 1.5)
    roof = mk["h3"]["roof"]; wx, wy = -3.75, 10.3; wz = roof(wx, wy) - .30
    F = [P.Faden(a, b, .10, .011, T.D(), f"f{i}", .5) for i, (a, b) in enumerate((((-2.25, hy + .12, 1.32), (hx + .2, hy + .10, 1.02)), ((hx + .2, hy + .10, 1.02), (2.9, 5.0, 2.5)), ((2.9, 5.0, 2.5), (-2.7, 6.6, 2.9)), ((-2.7, 6.6, 2.9), (3.4, 9.6, 3.2)), ((3.4, 9.6, 3.2), (wx + 1.5, wy - .5, wz + 1.0))))]
    F[0].zittern(2, 20, .7); an = P.impuls(F[1:], 4, 14, T.D()); w = T.widow(V, roof)
    w.key(1, (wx, wy, wz), (6, 0, 70)); w.key(an, (wx, wy, wz), (6, 0, 70)); w.key(an + 5, (wx + .1, wy - .1, wz + .1), (0, 0, 24)); w.key(an + 14, (wx + .15, wy - .2, wz + .35), (-8, 0, 22)); w.key(N, (wx + .15, wy - .2, wz + .4), (-9, 0, 22))
    w.kopf(1); w.kopf(an + 1); w.kopf(an + 4, 0, 6, 0); w.kopf(an + 12, 0, 8, 0); w.kopf(an + 15, 0, 10, 28); w.kopf(N, 0, 10, 30); leben(w, N, ((1, .15), (an, .15), (an + 3, 1.2))); w.finish(1, N); h.fertig()
    return lampen(T.fertig(V, cam))


def i_laden(N):
    neu(mond=1.05, himmel=.7); c = T.i_laden(N); a = T.LADEN[0]; leben(W_[0], N, ((1, .5), (a, .5), (a + 2, 1.2)), ((1, 0), (a + 4, 0), (50, 26), (72, 8))); return lampen(c)


# ------------------------------------------------------------------ Weg zu, Sprung, Sanduhr
T.WEBT = tuple(round(4 + (f - 16) * .62) for f in (16, 30, 42, 53, 63, 72, 80, 87, 94, 100))


def j_weben(N):
    """hinter ihm schießen Fäden quer über die Straße"""
    import random
    from hc import f1_props as P
    S = neu(); V, mk = T.base(); hx, hy = V.street_x(-.6) + .55, -.6
    cam = camera((hx - .55, hy - 2.9, 1.40), (hx - .12, 4.0, 1.82), 27); moon_to((-.22, 1, .55)); S.nacht(cam, -122, 34, 4.8, .55, kante=40, kante_ziel=(hx, hy, 1.4), fuell=36)
    h = T.held(hx, hy, -4, V); h.expr(1, "ängstlich", blend=0); h.stehen(1, 20, .8); h.look(20, 0, 0); h.look(25, .28, 0); h.horchen(30, 1, 58); h.expr(44, "erschrocken", 4)
    r = random.Random(8); w = T.widow(V); x, y = V.street_x(5), 5.4
    for i, f in enumerate(T.WEBT):
        s = 1 if i % 2 else -1; yy = 1.9 + .16 * i; a = (s * 2.75, yy, r.uniform(.4, 2.9)); b = (-s * 2.75, yy + r.uniform(-.2, .3), r.uniform(.4, 2.9)); P.Faden(a, b, .07, .011, T.D(), f"w{i}", .5).spannen(f, 5)
        if i in (1, 4, 7):
            w.strike(max(2, f - 8), "R0" if s < 0 else "L0", (s * 1.9, yy + .9, a[2]))
    w.key(1, (x - .7, y, .1), (0, 0, -10)); w.key(22, (x + .5, y - .1, .25), (-6, 0, 10)); w.key(44, (x - .5, y - .2, .15), (-2, 0, -10)); w.key(N, (x - .25, y - .5, .5), (-11, 0, 0))
    w.kopf(1, -14); w.kopf(24, 16); w.kopf(42, -12); w.kopf(52, 0, 6, 0); w.kopf(56, 0, 8, 26); w.kopf(N, 0, 8, 28); leben(w, N, ((1, .6), (50, .6), (55, 1.2))); w.finish(1, N); h.fertig()
    return lampen(T.fertig(V, cam))


def k_sprung(N):
    neu(); c = T.k_sprung(N); leben(W_[0], N, ((1, .4), (13, .3), (17, 1.3)), ((1, 0), (14, 4), (22, 42), (N, 46)), 2); return lampen(c)


def k_dreht(N):
    neu(); c = T.k_dreht(N); leben(W_[0], T.DREH[1], ((1, 1.3),), ((1, 46),), 2); return lampen(schwenk(c, -6))


def u_sand(N):
    """angehaltene Zeit, nah: Nur der Sand fällt"""
    V, u, fa, cam = _uhr_nah(N); rieseln(u, N, .97, .62); return lampen(T.fertig(V, cam))


def _starr(S, V):
    from hc import craft as K
    import random
    w = T._haenger(V); w.kiefer(1, 40); w.augen(1, 1.2); w.wind(1, 1, 2); r = random.Random(5); k = K.Kit("staub", 44, T.E()); m = K.mat("felt", "silk", 4, .2, emit=.3)
    for _ in range(110):
        k.ball((T.FX + r.gauss(0, 1.3), T.FY + r.gauss(0, 1.6), r.uniform(.2, 3.2)), r.uniform(.005, .015), m, seg=6, rg=4)
    k.build(); return w


def v_beine(N):
    """ihre Beinspitze steht eine Handbreit vor seinem Gesicht; nur seine Augen bewegen sich"""
    from hc import f1_props as P, render as R
    S = neu(); V, mk = T.base(); hx, hy = T.FX + .10, -2.75
    cam = camera((hx + 1.05, hy + 1.25, 1.42), (hx + .02, hy + .12, 1.50), 38); moon_to((.5, -1, .6)); S.nacht(cam, -112, 34, 4.6, .55, kante=50, kante_ziel=(hx, hy, 1.4))
    h = T.held(hx, hy, 180, V); h.expr(1, "erschrocken", blend=0); h.stehpose(1, head=(-4, 0, 0), arm_L=(-40, 8, 0), fore_L=(-70, 0, 0)); h.look(1, 0, .02); h.look(14, 0, .02); h.look(20, -.12, .30); h.expr(24, "ängstlich", 6); h.stehpose(18, head=(-4, 0, 0), arm_L=(-40, 8, 0), fore_L=(-70, 0, 0)); h.stehpose(34, head=(-15, 0, -5), neck=(-5, 0, 0), arm_L=(-40, 8, 0), fore_L=(-70, 0, 0)); h.stehpose(N, head=(-17, 0, -6), neck=(-6, 0, 0), arm_L=(-40, 8, 0), fore_L=(-70, 0, 0))
    b = P.bein("starrbein", T.E()); b.location = (hx + .02, hy + .34, 1.44); b.rotation_euler = (0, 0, math.radians(75)); b.scale = (1.5,) * 3; h.fertig()
    R.light("mon", "AREA", (hx - 1.4, hy + 1.8, 2.6), (hx, hy, 1.4), 26, (.7, .82, 1.0), 1.0, coll=T.E())
    return lampen(T.fertig(V, cam))


def v_netze(N):
    """seitliche Fahrt an ihrem erstarrten Gesicht vorbei; Staub steht in der Luft"""
    from mathutils import Vector
    S = neu(); V, mk = T.base(); w = _starr(S, V); fc = w._matrix(1) @ Vector((0, -.60, 1.12))
    p = lambda a, d, z: tuple(fc + Vector((math.sin(math.radians(a)) * d, -math.cos(math.radians(a)) * d, z)))  # noqa: E731
    cam = camera(p(-34, 2.7, -.55), tuple(fc), 34); S.fahrt(cam, [(1, p(-36, 2.7, -.60), tuple(fc + Vector((0, 0, -.10))), 34), (N, p(4, 2.7, -.50), tuple(fc + Vector((0, 0, -.10))), 34)], N, 0, 3)
    moon_to((.36, .85, .52)); S.nacht(cam, 118, 34, 4.8, .5, kante=70, kante_ziel=tuple(fc), fuell=25)
    return lampen(dict(cam=cam, dyn=[], ground=V.ground_z))


def v_faden(N):
    """ihr Netz vor dem Mond, ohne jede Bewegung; nur die Kamera gleitet vorbei"""
    from hc import craft as K
    import random
    S = neu(True); V, mk = T.base(); y = 4.9; x = V.street_x(3) - 1.2; c = (x, y, 2.5); S.netz(T.E(), c, (.10, -1, .05), 1.15, 31, 17, "gross")
    for i, (dx, dz) in enumerate(((-1.7, 1.3), (1.7, 1.5), (-1.6, -.9), (1.8, -.7))):
        V.silk(f"halt{i}", c, (x + dx * 1.5, y + .1, 2.5 + dz * 1.5), sag=.02, r=.008, coll=T.E(), side=i)
    r = random.Random(7); k = K.Kit("tau", 45, T.E()); m = K.mat("felt", "silk", 4, .2, emit=.4)
    for _ in range(60):
        k.ball((x + r.gauss(0, .9), y + r.uniform(-1.6, .4), 2.5 + r.gauss(0, .9)), r.uniform(.004, .010), m, seg=6, rg=4)
    k.build(); a, b = (x - .05, y - 3.1, 2.05), (x + .85, y - 3.1, 2.05); cam = camera(a, c, 31); S.fahrt(cam, [(1, a, (x - .10, y, 2.55), 31), (N, b, (x + .10, y, 2.55), 31)], N, 0, 4)
    moon_to((.05, 1, .30)); S.nacht(cam, -60, 34, 5.0, .55, fuell=30); return lampen(dict(cam=cam, dyn=[], ground=V.ground_z))


def l_frei(N):
    """er geht unter der starren Widow hindurch, die Kamera gleitet mit"""
    from hc import f1_props as P, render as R
    S = neu(); V, mk = T.base(); FX, FY = T.FX, T.FY
    cam = camera((-3.9, -4.9, 1.25), (FX, -.9, 1.75), 24); frei(cam, 10, 18); S.fahrt(cam, [(1, (-3.6, -4.6, 1.15), (FX, -1.2, 1.85), 24), (N, (-3.9, -3.4, 1.15), (FX, -.35, 1.85), 24)], N, 0, 2)
    moon_to((.36, .85, .52)); S.nacht(cam, 118, 36, 5.0, .55, fuell=70); _starr(S, V); x0, x1 = FX + .30, FX - .02
    h = T.held(x0, -2.4, 180, V); h._kopf = True; h.expr(1, "ängstlich", blend=0); h.gehen(1, N, (x0, -2.4), (x1, .55), z=lambda x, y: V.ground_z(x, y) + .03, angst=.3)
    for f in range(1, N + 1, 9):
        h.haltung(f, {"arm_R": (-52, -12, 0), "fore_R": (-66, 0, 0)})
    for f, a in ((1, -10), (24, -26), (44, -30), (N, -8)):
        h.haltung(f, {"head": (a, 0, 0), "neck": (a * .3, 0, 0)})
    o = P.gegenstand("hourglass", T.D(), "sand"); o.scale = (1.35,) * 3; T.in_hand(h, o, "R", (.03, 0, .10)); l = R.light("sandlicht", "POINT", (0, 0, 0), (0, 0, 0), 12, (1, .66, .25), .06, coll=T.D()); T.in_hand(h, l, "R", (.1, -.1, .16)); h.fertig()
    R.light("mon", "AREA", (-2.9, -3.9, 2.8), (FX, FY, 2.6), 60, (.70, .82, 1.0), 2.0, coll=T.E())
    return lampen(dict(cam=cam, dyn=[], ground=V.ground_z))


# ------------------------------------------------------------------ Turmuhr
def m_uhr(N):
    from hc import f1_props as P
    neu(); alt = T.TICKS; T.TICKS = (900, 930, 960)
    try:
        return lampen(T.m_uhr(N), ((P.TX, 30.0, 4.8), (1, .75, .42), .6))
    finally:
        T.TICKS = alt


TICK = (20, 50, 80)                                        # genau drei Sekunden (Staffelplan)


def _blatt(N, sek):
    from hc import f1_props as P
    S = neu(); V, mk = T.base(); P.portal(T.E(), T.E()); s = P.turmuhr(T.E(), T.D(), sek); T.turmfrei()
    cam = camera((P.TX - .55, 26.6, 4.15), (P.TX + .02, 30.18, 4.80), 33); moon_to((.15, 1, .5)); S.nacht(cam, -116, 34, 4.6, .55, fuell=20)
    return V, P, S, s, cam


def m_nah(N):
    """Zifferblatt groß: Der Sekundenzeiger rückt genau dreimal vor"""
    V, P, S, s, cam = _blatt(N, 0.0); a0 = s.rotation_euler.y
    for i, z in enumerate((3.95, 4.15, 5.55)):
        V.silk(f"uhrfaden{i}", (P.TX - 1.6, 29.6, z + .5), (P.TX + 1.7, 29.5, z), sag=.08, r=.010, coll=T.E(), side=i)
    for f in range(1, N + 1):
        n = sum(f >= q for q in TICK); u = f - TICK[n - 1] if n else 0; x = n - (1 - min(1, u / 2)) + .22 * math.exp(-u / 2) * math.cos(u * 1.6) if n else 0
        s.rotation_euler.y = a0 + math.radians(6 * x); s.keyframe_insert("rotation_euler", frame=f)
    P.lin(s); return lampen(T.fertig(V, cam), ((P.TX, 30.0, 4.8), (1, .75, .42), .35))


def m_seit(N):
    """dieselbe Uhr nach dem Glockenschlag: Fäden am Zeiger reißen"""
    V, P, S, s, cam = _blatt(N, 3.0)
    for i, z in enumerate((3.95, 4.15, 5.55)):
        P.Faden((P.TX - 1.6, 29.6, z + .5), (P.TX + 1.7, 29.5, z), .08, .010, T.D(), f"uf{i}", .45).reissen((13, 22, 30)[i])
    return lampen(T.fertig(V, cam), ((P.TX, 30.0, 4.8), (1, .75, .42), .35))


# ------------------------------------------------------------------ Zeit läuft wieder
def n_leer(N):
    V, u, fa, cam = _uhr_nah(N); rieseln(u, N, .10, 0, 16); return lampen(T.fertig(V, cam))


def n_zurueck(N):
    """sie schlägt leer auf, alle Fäden zittern gleichzeitig, sie dreht sich zu ihm"""
    import random
    from hc import f1_props as P, render as R
    S = neu(); V, mk = T.base(); FX, FY, FZ = T.FX, T.FY, T.FZ
    cam = camera((-2.5, -5.4, 1.25), (FX + .05, .20, 1.80), 24); frei(cam, 10, 18); moon_to((.36, .85, .52)); S.nacht(cam, 118, 36, 5.0, .55, fuell=70)
    w = T.widow(V); w.mode(0, "sprung"); w.mode(8, "stand"); w.key(1, (FX, FY, FZ), (2, 0, 6)); w.key(3, (FX, FY, FZ), (2, 0, 6)); w.key(9, (FX + .25, FY - .8, -.30), (3, 0, -12)); w.key(16, (FX + .25, FY - .9, .10), (-3, 0, -16)); w.key(44, (FX + .25, FY - .9, .08), (-3, 0, -18))
    w.key(56, (FX + .30, FY - .9, .30), (-6, 0, -58)); w.key(72, (FX + .35, FY - .8, .32), (-5, 0, -92)); w.key(N, (FX + .35, FY - .7, .22), (-3, 0, -112))
    w.kopf(1, 0, -16, 0); w.kopf(11, 0, -6, 0); w.kopf(20, 26, -4, 12); w.kopf(30, -26, -4, -12); w.kopf(46, -26, -2, -12); w.kopf(50, -40, 4, 20); w.kopf(N, -12, 6, 10); leben(w, N, ((1, 1.2), (12, .3), (45, .4), (50, 1.3)), ((1, 40), (9, 4), (48, 4), (56, 24), (N, 30)), 2); w.finish(1, N)
    h = T.held(FX - .05, 1.7, 180, V); h.stehen(1, 26, 1); h.umdrehen(34, 150, 22); h.schreck(64); h.expr(40, "erschrocken"); r = random.Random(12)
    for i in range(11):
        s = 1 if i % 2 else -1; y = -2.4 + i * .52; P.Faden((-2.9, y, r.uniform(1.6, 3.2)), (3.0, y + s * r.uniform(.2, .9), r.uniform(1.5, 3.1)), .1, .011, T.D(), f"f{i}", .5).zittern(40 + (i * 5) % 9, N - 50, 1.2, 2 + i % 2)
    R.light("mon", "AREA", (-2.9, -3.9, 2.8), (FX, FY, 1.6), 60, (.70, .82, 1.0), 2.0, coll=T.E()); h.fertig()
    return lampen(T.fertig(V, cam))


def o_jagd(N):
    """er rennt auf uns zu, die Kamera weicht zurück; sie füllt hinter ihm die Straße"""
    S = neu(True); V, mk = T.base(); X = V.street_x; v = 1.75 / 17; y0 = 9.0; q = lambda f: y0 + v * f  # noqa: E731
    k = lambda f: (f, (X(q(f) + 4.1) + .35, q(f) + 4.1, .95), (X(q(f)) + .05, q(f) - .6, 1.72), 24)  # noqa: E731
    cam = camera(k(1)[1], k(1)[2], 24); S.fahrt(cam, [k(1), k(N // 2), k(N)], N, .05, 6); moon_to((.2, -1, .55)); S.nacht(cam, 122, 36, 4.6, .60, fuell=60)
    h = T.held(X(y0) + .3, y0, 180, V); h.expr(1, "erschrocken", blend=0); h.gehen(1, N, (X(y0) + .3, y0), (X(q(N)) + .30, q(N)), rennen=True, z=lambda x, y: V.ground_z(x, y) + .03); h.look(24, .25, 0); h.look(38, 0, 0)
    w = T.widow(V)
    for f, d, zz, rx in ((1, 4.6, .1, 0), (12, 4.2, .0, 3), (24, 3.6, .30, -5), (36, 3.3, .05, 3), (48, 2.9, .32, -5), (N, 2.4, .15, -3)):
        y = q(f) - d; w.key(f, (X(y), y, zz), (rx, 0, 180))
    w.kopf(1); w.kopf(20, 0, 8, 8); w.kopf(40, 0, -4, -10); w.kopf(N, 0, -8, 0); leben(w, N, ((1, 1.1),), ((1, 6), (22, 24), (40, 14), (N, 40)), 2.5); w.finish(1, N); h.fertig()
    return lampen(dict(cam=cam, dyn=[], ground=V.ground_z))


# ------------------------------------------------------------------ Glocke, Tor
T.ZUG = 40


def p_zug(N):
    """nah: Er wirft sein ganzes Gewicht ans Seil"""
    neu(); c = T.p_glocke(150); import bpy
    from hc import f1_props as P
    h = H_[0]; h.expr(1, "ängstlich", blend=0); h.expr(24, "entschlossen", 5); h.expr(T.ZUG + 6, "ängstlich", 5); x, y = P.TX - 1.8, 28.9
    for o in [o for o in bpy.data.objects if o.name == "aufheller" or o.name.startswith("gnarl")]:
        pass
    cam = c["cam"]; from mathutils import Vector
    cam.location = (x + 1.75, y - 2.35, 1.75); cam.rotation_mode = "QUATERNION"; cam.rotation_quaternion = (Vector((x + .10, y + .1, 1.85)) - cam.location).to_track_quat("-Z", "Y"); cam.data.lens = 27
    import random
    from hc import craft as K
    k = K.Kit("wickel", 3, T.E()); tor = bpy.data.objects["portal"]; bpy.context.view_layer.update(); r = random.Random(4); m = next(o for o in bpy.data.objects if o.name.startswith("pf") and o.data and o.data.materials).data.materials[0]
    for i in range(14):                                     # Fadenenden laufen um die Torsteine herum, statt stumpf in der Luft zu enden
        z0, _ = P.PZ + r.uniform(.25, P.PH + .1), r.uniform(0, 1); x0, y0 = P.TX - P.PB - .22, P.PY - .10 - .012 * i; pts = [(x0 + .03, y0, z0)]
        zs = P.PZ + .17 + .345 * max(0, min(7, round((z0 - P.PZ - .17) / .345)))      # straff: Umriss auf Höhe der nächsten Steinmitte
        for q in range(45, 151, 15):                        # Strahlen waagerecht auf den Stein, links -> hinten
            d = Vector((-math.sin(math.radians(q)), -math.cos(math.radians(q)), 0)); ok, ort, _n, _f = tor.ray_cast(Vector((x0, P.PY + .14, zs)) + d * .36, -d, distance=.30)
            if ok:
                pts.append((ort.x + d.x * .010, ort.y + d.y * .010, z0))
        if len(pts) > 2:
            k.limb(pts, [.011] * (len(pts) - 1) + [.007], m, sides=6, jitter=0)
    k.build()
    return lampen(c)


def p_turm(N):
    neu(); c = T.p_glocke(N); leben(W_[0], N, ((1, 1.0),), ((1, 10), (100, 30)), 2); return lampen(c)


def q_tor(N):
    neu(); c = T.q_tor(N); leben(W_[0], N, ((1, 1.1), (50, .5), (76, 1.0)), ((1, 20), (46, 14), (64, 0)), 1.5); return lampen(c)


def q_nah(N):
    """ihr Gesicht direkt über ihm: Sie sieht ihn an und tut nichts"""
    from mathutils import Vector
    from hc import f1_props as P
    S = neu(); V, mk = T.base(); P.portal(T.E(), T.E()); T.portalfaeden(P, T.E()); T.turmfrei(); w = T.widow(V)
    w.key(1, (P.TX, 27.4, .85), (-14, 0, 0)); w.key(N, (P.TX, 27.35, .80), (-11, 0, 0)); fc = w._matrix(1) @ Vector((0, -.60, 1.15)); hx, hy = fc.x + .34, fc.y - 1.35
    w.overrides = [(l, 1, [(0, p), (N - 1, p)]) for l, p in (("L0", Vector((P.TX + 1.85, 27.0, 2.9))), ("R0", Vector((P.TX - 1.95, 27.0, 2.9))))]
    cam = camera((fc.x - .55, fc.y - 3.1, 1.75), (fc.x + .06, fc.y, fc.z - .42), 31); moon_to((-.32, 1, .62)); S.nacht(cam, -126, 32, 4.8, .5, kante=70, kante_ziel=tuple(fc), fuell=25)
    h = T.held(hx, hy, 172, V); h.expr(1, "ängstlich", blend=0); h.stehpose(1, head=(-16, 0, 0), neck=(-6, 0, 0)); h.stehen(8, N, 1.3)
    w.kopf(1, 0, 4, 0); w.kopf(12, 0, 4, 0); w.kopf(16, 0, 2, -26); w.kopf(N, 0, 2, -30); leben(w, N, ((1, .9), (22, .9), (25, .1), (28, .7), (N, .6)), ((1, 3), (N, 3)), 1); w.sigh(26, 1); w.finish(1, N); h.fertig()
    return lampen(T.fertig(V, cam))


def r_riss(N):
    neu(); return lampen(T.r_riss(N))


def _gesicht_tor(N, hy, rot):
    from hc import f1_props as P
    S = neu(True); V, mk = T.base(); T.turmfrei(); hx = P.TX - .10
    cam = camera((hx + .42, hy + 1.72, 1.62), (hx - .10, hy, 1.62), 36); moon_to((-.5, -1, .7)); S.nacht(cam, -118, 32, 4.4, .45, kante=30, kante_ziel=(hx, hy, 1.5))
    return S, V, mk, P, hx, cam


def r_held(N):
    """er begreift es: Das ist kein Netz. Das ist ein Schloss"""
    from hc import render as R
    S, V, mk, P, hx, cam = _gesicht_tor(N, 25.6, 0); h = T.held(hx, 25.6, 184, V); h.expr(1, "verunsichert", blend=0); h.blink(8); h.look(1, .12, .05); h.look(14, -.14, .12); h.expr(24, "überrascht", 4); h.expr(38, "erschrocken", 5)
    h.stehpose(1, head=(-2, 0, 6)); h.stehpose(16, head=(-6, 0, -5)); h.stehpose(28, head=(-3, 0, 0), neck=(-2, 0, 0), chest=(-2, 0, 0)); h.stehpose(N, head=(-2, 0, 2), chest=(-3, 0, 0), clav_L=(0, -6, 0), clav_R=(0, 6, 0))
    R.light("spalt", "AREA", (hx, 28.2, 1.7), (hx, 25.6, 1.4), 16, (1, .14, .08), .5, coll=T.E()); h.fertig(); return lampen(T.fertig(V, cam))


def s_auf(N):
    neu(); c = T.s_auf(N); H_[0].expr(6, "erschrocken", 3); leben(W_[0], N, ((1, .8), (12, 1.3)), ((1, 4), (14, 36), (30, 10)), 2.5); return lampen(c, tor_licht())


def t_held(N):
    """rotes Licht auf seinem Gesicht, weit hinter ihm sitzt sie auf dem Dach und wartet"""
    from hc import render as R
    S, V, mk, P, hx, cam = _gesicht_tor(N, 26.4, 0); h = T.held(hx, 26.4, 182, V); h.expr(1, "erschrocken", blend=0); h.expr(20, "verunsichert", 8); h.look(1, 0, 0); h.look(16, .04, .18); h.look(36, .02, .10); h.blink(28)
    h.stehpose(1, head=(-2, 0, 0)); h.stehpose(22, head=(-8, 0, 4), neck=(-3, 0, 2)); h.stehen(30, N, 1.4)
    R.light("rotvorn", "AREA", (hx, 28.9, 2.3), (hx, 26.4, 1.5), 60, (1, .10, .06), .9, coll=T.E()); w = T.widow(V); wx, wy = hx - 3.0, 17.6
    w.key(1, (wx, wy, 1.5), (-6, 0, 164)); w.key(N, (wx, wy, 1.6), (-6, 0, 166)); w.kopf(1); w.kopf(30); w.kopf(34, 0, 0, 24); w.kopf(N, 0, 0, 26); leben(w, N); w.finish(1, N); h.fertig()
    return lampen(T.fertig(V, cam))


KLOPF, SPALT = (54, 78, 102), 168                          # drei Schläge von innen, danach bewegt sich die Tür


def t_null(N):
    """langsame Fahrt auf KAMMER 00: Stille, drei Schläge, dann geht die Tür einen Spalt auf"""
    import bmesh
    import bpy
    from hc import craft as K, f1_props as P
    S = neu(); V, mk = T.base(); T.turmfrei(); y0, y1 = 21.4, 23.4
    cam = camera((P.TX + .30, y0, 1.50), (P.TX, 29.6, 2.10), 30); S.fahrt(cam, [(1, (P.TX + .35, y0, 1.50), (P.TX, 29.6, 2.10), 30), (N, (P.TX + .22, y1, 1.62), (P.TX + .20, 29.6, 1.98), 30)], N, .012, 9)
    P.portal(T.E(), T.D(), [(1, 100)], 95, tuple((f, *q) for f, q in zip(KLOPF, ((.55, 1.10, .20, .075), (-.56, 1.35, .22, .090), (.42, .52, .26, .12))))); P.turmuhr(T.E(), None, 3); P.glockenseil(T.E(), T.E())
    moon_to((-.32, 1, .75)); S.nacht(cam, -118, 34, 3.6, .50, fuell=30); y = P.PY + .88
    e = bpy.data.objects.new("schiene", None); T.D().objects.link(e); ra = bpy.data.objects["stahlrahmen"]; rad = ra.copy(); rad.data = ra.data.copy(); rad.name = "handrad"; T.D().objects.link(rad); bpy.context.view_layer.update()
    for o, innen in ((ra, False), (rad, True)):            # Handrad gehört zur Tür, nicht zum Rahmen
        bm = bmesh.new(); bm.from_mesh(o.data); weg = [v for v in bm.verts if (abs((o.matrix_world @ v.co).x - P.TX) < .30 and .6 < (o.matrix_world @ v.co).z - P.PZ < 1.25) != innen]; bmesh.ops.delete(bm, geom=weg, context="VERTS"); bm.to_mesh(o.data); bm.free()
    for n in ("stahltuer", "null", "kammer", "handrad"):
        o = bpy.data.objects[n]; m = o.matrix_world.copy(); o.parent = e; o.matrix_world = m
    for f, x in ((1, 0), (SPALT, 0), (SPALT + 3, -.035), (SPALT + 12, -.035), (SPALT + 30, -.23), (N, -.25)):   # Labortür gleitet ein Stück zur Seite
        e.location.x = x; e.keyframe_insert("location", frame=f)
    k = K.Kit("dunkel", 88, T.E()); k.plank((P.TX + P.PB - .32, y + .07, P.PZ), (P.TX + P.PB - .32, y + .07, P.PZ + P.PH), .62, .02, K.mat("felt", "#010101", 3, 0, var=0, contrast=.1, rough=1, spec=0), up=(0, -1, 0), rough=0, seg=1); k.build()
    hx, hy = P.TX - .52, 27.2; h = T.held(hx, hy, 180, V); h.stehen(1, KLOPF[0] - 6, 1); h.schreck(KLOPF[0]); h.stehen(KLOPF[2] + 40, N, 1.4); h.fertig()
    return lampen(dict(cam=cam, dyn=[], ground=V.ground_z), tor_licht(1.1))


# ------------------------------------------------------------------ Liste
ACH = ("f1_props", "hero_plain", "horror3d")
WAAGE = lambda dx, dy=0, w=1090: (lambda t: (567 + dx * (t - .5), 1008 + dy * (t - .5), w))  # noqa: E731  gleiten statt zoomen


NAH = "a_uhr c_fenster c_tasse c_wanduhr d_kiste e_nah f_arm u_sand v_beine n_leer m_nah m_seit q_nah r_held t_held".split()   # nahe Bilder in voller Auflösung, Totalen mit etwas kleineren Figuren


def shot(i, n, fn, alt=None, voll=False, move=None, stoss=(), amp=9, **k):
    q = "".join(inspect.getsource(x) for x in (neu, *([alt] if alt else [])))
    if voll:
        return dict(id=i, frames=n, setup=fn, mode="full", module=ACH, quality=dict(full=6), quelle=q, **k)
    m = move or WAAGE(0)
    if stoss:
        m = T.zittern(m, stoss, amp); m.N = n
    return dict(id=i, frames=n, setup=fn, move=m, module=ACH, size=(1134, 2016), quality=dict(plate=32, spp=6, figur=1.0 if i in NAH else .8), quelle=q, **k)


def _farbe(ab=None, bis=None):
    fr = T._frost(ein=False)
    return lambda im, f, t: fr(im, f, t) if (ab is None or f >= ab) and (bis is None or f < bis) else im


LEER = 16                                                  # Bild in n_leer, ab dem die Zeit wieder läuft
SHOTS = [
    shot("a_uhr", 75, a_uhr, T.a_uhr, move=WAAGE(0, 40)),
    shot("b_netze", 68, b_netze, voll=True, alle=((1, 68),)),
    shot("c_fenster", 70, c_fenster, _stube, look=dict(fog=.004), nachher=dampf2d(.475, .597, .14, .13, .9)),
    shot("c_tasse", 45, c_tasse, _stube, look=dict(fog=.004), nachher=dampf2d(.44, .46, .44, .42, 1.1)),
    shot("c_wanduhr", 72, c_wanduhr, _stube, stoss=(38,), amp=8, look=dict(fog=.004), nachher=dampf2d(.30, .955, .2, .2, .9)),
    shot("d_kiste", 136, d_kiste, T.d_kiste),
    shot("e_sanduhr", 95, e_sanduhr, T.e_sanduhr, move=WAAGE(-40)),
    shot("e_nah", 52, e_nah, sanduhr_nah, unscharf=(2.6, 5)),
    shot("f_arm", 50, f_arm, unscharf=(3.4, 5)),
    shot("f_faden", 92, f_faden, move=WAAGE(-40)),
    shot("i_laden", 88, i_laden, T.i_laden, stoss=(T.LADEN[1],), amp=16),
    shot("j_weben", 66, j_weben),
    shot("k_sprung", 40, k_sprung, T.k_sprung),
    shot("k_dreht", 42, k_dreht, T.k_dreht, nachher=T._anhalten()),
    shot("u_sand", 50, u_sand, _uhr_nah, unscharf=(1.5, 7), nachher=_farbe()),
    shot("v_beine", 46, v_beine, unscharf=(3.2, 5), nachher=_farbe()),
    shot("v_netze", 52, v_netze, _starr, voll=True, alle=((1, 52),), nachher=_farbe()),
    shot("v_faden", 42, v_faden, voll=True, alle=((1, 42),), nachher=_farbe()),
    shot("l_frei", 66, l_frei, _starr, voll=True, nachher=_farbe()),
    shot("m_uhr", 60, m_uhr, T.m_uhr, move=WAAGE(30), nachher=T._frost(0), look=dict(fog=.012)),
    shot("m_nah", 105, m_nah, _blatt, flach=True, nachher=T._frost(0)),
    shot("n_leer", 40, n_leer, _uhr_nah, unscharf=(1.5, 7), nachher=_farbe(bis=LEER + 4)),
    shot("n_zurueck", 98, n_zurueck, stoss=(9,), amp=14),
    shot("o_jagd", 60, o_jagd, voll=True, alle=((1, 60),)),
    shot("p_zug", 64, p_zug, T.p_glocke, stoss=(T.ZUG + 2,), amp=6),
    shot("p_turm", 134, p_turm, T.p_glocke, move=WAAGE(0, -40), von=63),
    shot("q_tor", 135, q_tor, T.q_tor, von=13),
    shot("q_nah", 48, q_nah, unscharf=(4.2, 4)),
    shot("r_riss", 112, r_riss, T.r_riss, stoss=(37, 61, 83), amp=6),
    shot("r_held", 50, r_held, _gesicht_tor, unscharf=(3.2, 6)),
    shot("m_seit", 42, m_seit, _blatt, flach=True),
    shot("s_auf", 80, s_auf, T.s_auf, stoss=(12,), amp=12),
    shot("t_held", 56, t_held, _gesicht_tor, unscharf=(3.2, 4)),
    shot("t_null", 214, t_null, voll=True, alle=((52, 62), (76, 86), (100, 112), (166, 200))),
]
