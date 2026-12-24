"""MONSTER WORLD Folge 1 – THE ESCAPE.  Drehbuch: stories/DREHBUCH-F1.md · Schnitt und Ton: scripts/f1_schnitt.py
Kameraregeln: er klein, oft von hinten; THE WIDOW ganz und groß.  Kamera steht im Raum, Bewegung durch Fahrt im größeren Bild."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stiltest import base, camera, frei, licht, moon_to, push, vordergrund  # noqa: E402

ID = "k3d_f1"
G = 1.75                                                   # Größe der Widow (feste Seriengröße)


def turmfrei():
    """die beiden knorrigen Bäume vor der Kapelle verdecken Uhr und Tor"""
    import bpy
    for o in list(bpy.data.objects):
        if o.name.startswith("gnarl") and "_i" in o.name and o.location.y > 21:
            bpy.data.objects.remove(o)


def held(x, y, rot, V, name="hero"):
    from hc import core as C
    from hc.hero_plain import Hero
    h = Hero(loc=(x, y, V.ground_z(x, y) + .03), coll=C.collection("dyn"), name=name)
    h.ort(1, (x, y, V.ground_z(x, y) + .03), rot)
    return h


def widow(V, surface=None):
    from hc import core as C, f1_props as P
    w = P.Weberin("wd", scale=G, coll=C.collection("dyn")); w.surface = surface or V.ground_z
    return w


def sammeln(objekte):
    """höchstens zwei Ausschnitte pro Bild: Held (mit Gegenstand in der Hand) und alles Übrige"""
    for o in objekte:
        if not o.name.startswith("hero_"):
            o.name = ("hero_" if any(c.type == "COPY_LOCATION" and c.name.startswith("hand") for c in o.constraints) else "wd_") + o.name.replace("_", "-")
    return objekte


def fertig(V, cam, extra=(), ground=None):
    return dict(cam=cam, dyn=sammeln(list(D().objects) + list(extra)), ground=ground or V.ground_z)


def D():
    from hc import core as C
    return C.collection("dyn")


def E():
    from hc import core as C
    return C.collection("env")


def in_hand(h, o, seite="L", heben=(0, 0, .02)):
    """Gegenstand folgt der Hand, bleibt aber aufrecht"""
    import bpy
    c = o.constraints.new("COPY_LOCATION"); c.name = "hand"; c.target = bpy.data.objects[f"{h.rig.name.split('_')[0]}_griff_{seite}"]; c.use_offset = True; o.location = heben


def portalfaeden(P, coll, n=14, seed=4, y=None):
    """Fäden quer über das Tor; Rückgabe von oben nach unten gemischt"""
    r = random.Random(seed); F = []
    for i in range(n):
        z0, z1 = P.PZ + r.uniform(.25, P.PH + .1), P.PZ + r.uniform(.25, P.PH + .1)
        F.append(P.Faden((P.TX - P.PB - .22, (y or P.PY) - .10 - .012 * i, z0), (P.TX + P.PB + .22, (y or P.PY) - .10 - .012 * i, z1), .05, .011, coll, f"pf{i}", .42))
    return F


# ------------------------------------------------------------------ 2 Dorf
def a_uhr(N):
    """Die Turmuhr steht auf 03:17.  Oben klettert sie, bevor er sie sieht"""
    from hc import f1_props as P
    V, mk = base(); P.portal(E(), E()); P.turmuhr(E())
    cam = camera((P.TX - .9, 17.6, 1.35), (P.TX + .05, 30.2, 5.75), 25); turmfrei()
    moon_to((-.30, 1, .66)); licht(cam, -118, 34, 6.2, 90)
    w = widow(V); w.gang = 1.0; w.mode(0, "wand")
    w.key(1, (P.TX + .35, 30.0, 7.3), (-90, 14, 180)); w.key(26, (P.TX + .22, 30.0, 7.75), (-90, 8, 180)); w.key(40, (P.TX + .20, 30.0, 7.8), (-90, 8, 180)); w.key(N, (P.TX - .1, 30.05, 8.6), (-90, -12, 180))
    w.mask(1, 0, 0, 0); w.mask(N, 0, 20, 0); w.finish(1, N)
    return fertig(V, cam)


def c_fenster(N):
    """gedeckter Tisch, dampfender Tee, Uhr 03:17; draußen setzt ein riesiges Bein auf"""
    from hc import f1_props as P, render as R, village as V
    V.sky_and_light(coll=E())
    dampf = P.stube(E(), D())
    cam = camera((-.18, -1.62, 1.66), (.05, 1.4, 1.46), 28)
    licht(cam, -100, 40, 1.6, 0)
    for i, o in enumerate(dampf):
        l = o.location.copy()
        for f in range(1, N + 20, 10):
            u = ((f / 60) + i / 3) % 1; o.location = l + type(l)((.02 * math.sin(f * .11 + i * 2), 0, u * .10)); o.scale = (.7 + .9 * u, 1, .6 + .7 * u)
            o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
    b = P.bein("bein", D()); b.rotation_euler = (0, 0, math.radians(25))
    for f, x, z in ((1, .16, 2.3), (100, .16, 2.3), (110, .02, .98), (114, .02, .94), (N - 40, .02, .94), (N - 30, .10, 2.3), (N, .10, 2.3)):
        b.location = (x, -.52, z); b.keyframe_insert("location", frame=f)
    R.light("beinlicht", "AREA", (-1.0, -1.9, 2.2), (.4, -.5, 1.4), 22, (.72, .82, 1.0), .8, coll=E())
    return fertig(V, cam, ground=lambda x, y: 0.0)


# ------------------------------------------------------------------ 3 Gegenstand
KX, KY, KZ = 1.95, -1.0, 1.22                             # Kiste am Pfosten


def _kiste(V, P, licht_=True):
    from mathutils import Matrix
    from hc import craft as K
    P.kiste(Matrix.Translation((KX, KY, KZ)), E(), licht_)
    k = K.Kit("kpfosten", 71, E()); k.plank((KX, KY + .24, -.2), (KX + .02, KY + .24, 1.95), .15, .14, K.mat("wood", "wood_dark", 1.3, 1.0)); k.build()


REEL, REEL_STOP = 23, 88                                   # Anzahl vorbeiziehender Gegenstände, Stoppbild


def rolle(f):
    t = min(1, max(0, (f - 4) / (REEL_STOP - 4)))
    return REEL * (1 - (1 - t) ** 2.0)


def d_kiste(N):
    """Gegenstands-Roulette: alle 20 rasen durchs Fenster der Kiste, Stopp auf der Sanduhr (echt gezogen)"""
    from hc import f1_props as P
    V, mk = base(); _kiste(V, P)
    cam = camera((KX - .16, KY - 2.12, KZ + .16), (KX - .09, KY, KZ + .10), 32)
    moon_to((-.2, 1, .5)); licht(cam, -118, 34, 4.6, 26)
    n = len(P.ITEMS); obs = [P.gegenstand(k, D()) for k in P.ITEMS]
    for f in range(1, N + 1):
        s = rolle(f)
        if f > REEL_STOP:                                  # kurzes Nachfedern
            s += .10 * math.exp(-(f - REEL_STOP) / 4) * math.sin((f - REEL_STOP) * 1.3)
        for i, o in enumerate(obs):
            q = (i - (n - 1) - s + REEL + n / 2) % n - n / 2      # Abstand zur Fenstermitte in Plätzen; am Ende liegt der letzte (Sanduhr) auf 0
            z = -q * .37
            o.location = (KX, KY + .02, KZ + z); o.keyframe_insert("location", frame=f)
            v = 1.22 if abs(z) < .27 else 0; g = 1 + (.12 * math.exp(-((f - REEL_STOP - 6) / 5) ** 2) if i == n - 1 else 0)
            o.scale = (v * g,) * 3; o.keyframe_insert("scale", frame=f)
            o.rotation_euler = (0, 0, .5 * math.sin(f * .07 + i)) if i != n - 1 else (0, 0, .02 * f); o.keyframe_insert("rotation_euler", frame=f)
    w = widow(V)
    y = 7.6
    w.key(1, (-2.0, y, 0), (0, 0, 60)); w.key(30, (-1.9, y, 0), (0, 0, 60)); w.key(74, (.15, y - .3, 0), (0, 0, 40)); w.key(REEL_STOP, (.2, y - .3, .05), (0, 0, 12)); w.key(N, (.2, y - .35, .1), (0, 0, 8))
    w.mask(1); w.mask(N, 0, 14, 0); w.finish(1, N)
    return fertig(V, cam)


def e_sanduhr(N):
    """er hebt die Sanduhr hoch, sie leuchtet; weit hinten steht sie und lauscht"""
    from hc import craft as K, f1_props as P, render as R
    V, mk = base(); _kiste(V, P)
    hx, hy = KX - .62, KY - .55
    cam = camera((hx - 1.15, hy - 3.25, 1.70), (hx - .30, 1.6, 1.55), 26)
    moon_to((-.10, 1, .50)); licht(cam, -118, 34, 5.2, 60)
    h = held(hx, hy, 188, V); h.stehen(1, 12, 1)
    hoch = {"arm_L": (-46, 10, 0), "fore_L": (-74, 0, 0), "head": (6, 0, 14), "neck": (4, 0, 8)}
    h.stehpose(14, **{"arm_L": (-30, 2, 0), "fore_L": (-40, 0, 0)}); h.stehpose(32, **hoch)
    for f in (56, 80, N):
        h.stehpose(f, **{**hoch, "chest": (3 + (f == 80) * 1.6, 0, 0), "arm_L": (-46 - (f == 80) * 3, 10, 0)})
    o = P.gegenstand("hourglass", D()); o.scale = (1.15,) * 3; in_hand(h, o, "L", (0, -.02, .10))
    for f in (1, N):
        o.rotation_euler = (.12, 0, .006 * f); o.keyframe_insert("rotation_euler", frame=f)
    l = R.light("sandlicht", "POINT", (0, 0, 0), (0, 0, 0), 7, (1, .68, .28), .06, coll=D()); in_hand(h, l, "L", (-.05, .08, .16))
    w = widow(V); x, y = V.street_x(8) - .55, 8.6
    w.key(1, (x, y, 0), (0, 0, 14)); w.key(60, (x, y, 0), (0, 0, 14)); w.key(76, (x + .1, y - .2, .15), (-6, 0, 18)); w.key(N, (x + .1, y - .2, .2), (-7, 0, 18))
    w.mask(1); w.mask(58, 0, 0, 0); w.mask(68, 0, 0, 34); w.mask(N, 0, 0, 36)
    w.tap(20, "L1", .2); w.tap(40, "R0", .2); w.finish(1, N); h.fertig()
    return fertig(V, cam)


# ------------------------------------------------------------------ 4 Faden
def f_faden(N):
    """sein Ärmel streift einen Faden; das Zittern läuft von Haus zu Haus bis zu ihr aufs Dach"""
    from hc import f1_props as P
    V, mk = base()
    hx, hy = V.street_x(3) - .05, 3.0
    cam = camera((hx + .15, hy - 5.0, 1.55), (hx - 1.75, 8.5, 2.75), 25)
    moon_to((.10, 1, .56)); licht(cam, -118, 36, 5.4, 80)
    h = held(hx, hy - 1.3, 180, V)
    h.gehen(1, 34, (hx, hy - 1.3), (hx, hy), z=lambda x, y: V.ground_z(x, y) + .03, angst=.3)
    h.stehpose(40, arm_R=(-8, -14, 0), fore_R=(-24, 0, 0)); h.horchen(46, 1, 20); h.stehen(92, N, 1.5)
    roof = mk["h3"]["roof"]; wx, wy = -3.75, 10.3; wz = roof(wx, wy) - .30
    F = [P.Faden(a, b, .10, .011, D(), f"f{i}", .5) for i, (a, b) in enumerate((((-2.25, hy + .12, 1.32), (hx + .2, hy + .10, 1.02)), ((hx + .2, hy + .10, 1.02), (2.9, 5.0, 2.5)), ((2.9, 5.0, 2.5), (-2.7, 6.6, 2.9)), ((-2.7, 6.6, 2.9), (3.4, 9.6, 3.2)), ((3.4, 9.6, 3.2), (wx + 1.5, wy - .5, wz + 1.0))))]
    F[0].zittern(35, 40, .9)
    an = P.impuls(F[1:], 40, 17, D())
    w = widow(V, roof)
    w.key(1, (wx, wy, wz), (6, 0, 70)); w.key(an, (wx, wy, wz), (6, 0, 70)); w.key(an + 5, (wx + .1, wy - .1, wz + .1), (0, 0, 24)); w.key(an + 16, (wx + .15, wy - .2, wz + .35), (-8, 0, 22)); w.key(N, (wx + .15, wy - .2, wz + .4), (-9, 0, 22))
    w.mask(1, 0, 0, 0); w.mask(an + 1, 0, 0, 0); w.mask(an + 5, 0, 6, 0); w.mask(N, 0, 12, 14); w.finish(1, N); h.fertig()
    return fertig(V, cam)


def g_maske(N):
    """ihre Maske ruckt herum: sie hat ihn"""
    from mathutils import Vector
    from hc import render as R
    V, mk = base(); roof = mk["h3"]["roof"]; wx, wy = -3.7, 10.2; wz = roof(wx, wy) + .05
    w = widow(V, roof); a = 22
    w.key(1, (wx, wy, wz), (-8, 0, a)); w.key(N, (wx, wy, wz + .05), (-9, 0, a))
    M = w._matrix(1); fc = M @ Vector((0, -.58, 1.19)); v = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0))
    cam = camera(tuple(fc + v * 2.35 + Vector((.12, 0, -.38))), tuple(fc + Vector((0, 0, -.10))), 34)
    moon_to((-.62, 1, .60)); licht(cam, -125, 30, 4.6, 34)
    w.mask(1, -46, 0, 34); w.mask(9, -46, 0, 34); w.mask(13, 6, 16, 0); w.mask(18, 4, 13, 0); w.mask(N, 4, 17, 0); w.sigh(14, 1)
    w.finish(1, N)
    return fertig(V, cam, ground=roof)


# ------------------------------------------------------------------ 5 Regel und Beweis
def h_fuehlt(N):
    """sie steht direkt vor ihm und tastet; er rührt sich nicht"""
    from hc import f1_props as P
    V, mk = base(); hx, hy = V.street_x(1) + .85, 1.0
    cam = camera((hx + .10, hy - 3.7, 1.75), (V.street_x(6) - .62, 6.0, 1.80), 26)
    moon_to((-.12, 1, .55)); licht(cam, -118, 34, 5.6, 70)
    h = held(hx, hy, 182, V); h.horchen(1, -1, 6); h.stehen(30, N, .5)
    fa = [P.Faden((-2.3, 3.4, 1.7), (2.9, 3.0, 1.9), .12, .010, D(), "f1", .5), P.Faden((-2.6, 2.6, 2.7), (3.0, 4.4, 2.5), .1, .009, D(), "f2", .5)]
    fa[0].zittern(18, 24, .5); fa[0].zittern(60, 24, .4)
    w = widow(V); x, y = V.street_x(6) - .75, 5.9
    w.key(1, (x, y, .1), (0, 0, 12)); w.key(40, (x + .2, y - .3, .0), (4, 0, 8)); w.key(N, (x + .35, y - .55, -.05), (7, 0, 6))
    w.mask(1, -20, 0, 10); w.mask(26, -22, 0, 12); w.mask(44, 24, 0, -14); w.mask(66, 24, 0, -14); w.mask(N, 4, -8, 4)
    w.strike(12, "L0", (-1.0, 3.45, 1.66)); w.tap(44, "R1", .25); w.strike(54, "R0", (.9, 3.2, 1.72)); w.finish(1, N); h.fertig()
    return fertig(V, cam)


LADEN = 26, 64                                             # Fensterladen trifft den Faden, ihr Bein trifft das Fenster


def i_laden(N):
    """loser Fensterladen schlägt gegen einen Faden, sie zerschmettert die Stelle"""
    from hc import craft as K, f1_props as P
    V, mk = base(); M = mk["h3"]["M"]; q = M @ __import__("mathutils").Vector((-1.05, -1.98, 1.37))
    cam = camera((2.1, 1.9, 1.5), (-1.05, 10.2, 2.0), 25)
    moon_to((-.34, 1, .60)); licht(cam, -140, 34, 7.6, 170)
    A, B = LADEN
    k = K.Kit("laden", 61, D()); m = K.mat("wood", "wood_warm", 1.3, 1.0, var=.2)
    for i in range(4):
        k.plank((.08 + i * .15, 0, -.52), (.08 + i * .15, 0, .52), .145, .04, m, up=(0, -1, 0))
    for z in (-.35, .35):
        k.plank((.02, -.03, z), (.62, -.03, z), .09, .03, K.mat("wood", "wood_dark", 1.2, 1.0), up=(0, -1, 0))
    la = k.build(); la.location = q + type(q)((.06, .55, 0))
    for f, g in ((1, -70), (9, -98), (18, -58), (A, -8), (A + 5, -30), (B, -22)):
        la.rotation_euler = (0, 0, math.radians(g)); la.keyframe_insert("rotation_euler", frame=f)
    la.keyframe_insert("scale", frame=B); la.scale = (0, 0, 0); la.keyframe_insert("scale", frame=B + 1)
    fa = P.Faden((q.x + .62, q.y + .2, 1.55), (2.6, 11.2, 2.6), .1, .011, D(), "f1", .55); fa.zittern(A, 16, 1.4, 2); fa.reissen(B + 1)
    r = random.Random(3)
    for i in range(16):                                    # Trümmer
        k = K.Kit(f"tr{i}", 200 + i, D()); L = r.uniform(.2, .6); k.plank((0, 0, -L / 2), (0, 0, L / 2), r.uniform(.07, .15), .035, m, rough=2.2); o = k.build()
        p0 = q + type(q)((.1, r.uniform(-.5, .5), r.uniform(-.5, .5))); v = type(q)((r.uniform(1.5, 4.4), r.uniform(-2.6, 1.2), r.uniform(1.0, 4.2)))
        o.scale = (0, 0, 0); o.keyframe_insert("scale", frame=B); o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=B + 1)
        for f in range(B, N + 1, 2):
            t = (f - B) / 30; p = p0 + v * t; p.z -= 4.9 * t * t; g = p.z < .06; tt = t if not g else o["tl"] if "tl" in o else t
            if g and "tl" not in o:
                o["tl"] = t; o["px"], o["py"] = p.x, p.y
            o.location = p if not g else (o["px"], o["py"], .06); o.rotation_euler = (tt * 9 * (1 if i % 2 else -1), tt * 6, i); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    w = widow(V)
    w.key(1, (.2, 12.6, 0), (0, 0, 4)); w.key(A + 1, (.2, 12.6, 0), (0, 0, 4)); w.key(A + 7, (.1, 12.3, .3), (-6, 0, -46)); w.key(B - 2, (-.35, 11.4, .55), (-10, 0, -48)); w.key(B + 3, (-.7, 11.0, .1), (8, 0, -48)); w.key(N, (-.6, 11.1, .2), (0, 0, -40))
    w.mask(1); w.mask(A + 1); w.mask(A + 4, 0, 0, 24); w.mask(B, 0, -10, 0); w.mask(N, 24, 0, 0)
    w.strike(B - 10, "R0", tuple(q)); w.strike(B - 8, "L0", tuple(q + type(q)((.1, .5, -.4)))); w.finish(1, N)
    return fertig(V, cam)


# ------------------------------------------------------------------ 6 Weg zu
WEBT = (16, 30, 42, 53, 63, 72, 80, 87, 94, 100)


def j_weben(N):
    """Blick auf ihn: hinter ihm schießen Fäden quer über die Straße"""
    from hc import f1_props as P, render as R
    V, mk = base(); hx, hy = V.street_x(-.6) + .55, -.6
    cam = camera((hx - .35, hy - 3.7, 1.42), (hx - .55, 4.0, 1.72), 26)
    moon_to((-.22, 1, .55)); licht(cam, -122, 34, 5.4, 90)
    h = held(hx, hy, -4, V); h.expr(1, "ängstlich", blend=0); h.stehen(1, 60, .8); h.blink(24)
    h.look(60, 0, 0); h.look(66, .28, 0); h.horchen(70, 1, 58); h.expr(76, "erschrocken"); h.stehpose(N, head=(-5, 0, 38), neck=(1, 0, 24), chest=(2, 0, 12), clav_L=(0, -7, 0), clav_R=(0, 7, 0))
    r = random.Random(8); w = widow(V); x, y = V.street_x(5), 5.4
    for i, f in enumerate(WEBT):
        s = 1 if i % 2 else -1; yy = 1.9 + .16 * i; a = (s * 2.75, yy, r.uniform(.4, 2.9)); b = (-s * 2.75, yy + r.uniform(-.2, .3), r.uniform(.4, 2.9))
        P.Faden(a, b, .07, .011, D(), f"w{i}", .5).spannen(f, 6)
        if i in (0, 2, 4, 6, 8):
            w.strike(f - 10, "R0" if s < 0 else "L0", (s * -1.9 * -1, yy + .9, a[2]))
    w.key(1, (x - .7, y, .1), (0, 0, -10)); w.key(36, (x + .5, y - .1, .25), (-6, 0, 10)); w.key(70, (x - .5, y - .2, .15), (-2, 0, -10)); w.key(N, (x - .25, y - .5, .5), (-11, 0, 0))
    w.mask(1, -14); w.mask(40, 16); w.mask(72, -12); w.mask(92, 0, 0, 0); w.mask(N, 0, 13, 12); w.finish(1, N); h.fertig()
    R.light("gesicht", "AREA", (hx - .9, hy - 2.2, 2.2), (hx, hy, 1.4), 16, (.9, .92, 1.0), 1.0, coll=E())
    return fertig(V, cam)


# ------------------------------------------------------------------ 7 Sprung und Sanduhr
def k_sprung(N):
    """sie springt über die Straße auf ihn zu"""
    V, mk = base(); hx, hy = V.street_x(-1.8) + .35, -1.8
    cam = camera((hx + .25, hy - 3.6, .95), (hx - .3, 5.0, 2.75), 23)
    moon_to((-.10, 1, .60)); licht(cam, -118, 34, 5.6, 90)
    h = held(hx, hy, 180, V); h.stehen(1, 12, 1); h.schreck(18)
    w = widow(V); x = V.street_x(6)
    w.key(1, (x, 7.4, .1), (0, 0, 0)); w.key(8, (x, 7.7, -.45), (10, 0, 0)); w.key(13, (x, 7.6, -.45), (8, 0, 0)); w.key(17, (x, 6.6, .7), (-26, 0, 0)); w.key(28, (x + .05, 3.9, 2.7), (-14, 0, 0)); w.key(N, (x + .1, .9, 2.35), (4, 0, 0))
    w.mode(15, "sprung"); w.mask(1); w.mask(14, 0, 6, 0); w.mask(24, 0, -14, 0); w.mask(N, 0, -20, 0); w.finish(1, N); h.fertig()
    return fertig(V, cam)


DREH = 12, 23                                              # die Sanduhr kippt; danach steht die Zeit


def k_dreht(N):
    """nah über die Schulter: er dreht die Sanduhr um, sie ist schon in der Luft und bleibt dort hängen"""
    from hc import f1_props as P, render as R
    V, mk = base(); hx, hy = V.street_x(-1.8) + .35, -1.8; A, B = DREH
    cam = camera((hx - .62, hy - 1.85, 1.42), (hx - .36, 3.0, 1.98), 24)
    moon_to((-.10, 1, .60)); licht(cam, -118, 34, 5.6, 90)
    h = held(hx, hy, 186, V)
    hoch = {"arm_L": (-50, 10, 0), "fore_L": (-70, 0, 0), "head": (8, 0, 12), "neck": (4, 0, 6)}
    h.stehpose(1, **{**hoch, "arm_L": (-40, 8, 0), "fore_L": (-58, 0, 0)}); h.stehpose(8, **hoch); h.stehpose(A + 5, **{**hoch, "arm_L": (-58, 12, 0)}); h.stehpose(B + 3, **hoch); h.stehpose(N, **{**hoch, "head": (-6, 0, 10)})
    o = P.gegenstand("hourglass", D()); o.scale = (1.35,) * 3; in_hand(h, o, "L", (0, -.02, .12))
    for f, w_ in ((1, 0), (A, 0), (B, math.pi), (N, math.pi)):
        o.rotation_euler = (.10, w_, 0); o.keyframe_insert("rotation_euler", frame=f)
    l = R.light("sandlicht", "POINT", (0, 0, 0), (0, 0, 0), 7, (1, .68, .28), .06, coll=D()); in_hand(h, l, "L", (-.05, .08, .16))
    w = widow(V); x = V.street_x(6) - .75; w.mode(0, "sprung")
    w.key(1, (x + .15, 6.6, 1.75), (-14, 0, 0)); w.key(B, (x + .15, 4.1, 1.85), (0, 0, 0)); w.key(N, (x + .15, 4.1, 1.85), (0, 0, 0))
    w.mask(1, 0, -14, 0); w.mask(N, 0, -16, 0); w.finish(1, N); h.fertig()
    return fertig(V, cam)


def _anhalten():
    """Farbe weicht genau in dem Moment, in dem die Sanduhr steht"""
    fr = _frost()
    return lambda im, f, t: im if f < DREH[1] else fr(im, f - DREH[1] + 1, t)


FX, FY, FZ = .45, -.35, 1.72                               # hier hängt sie in der angehaltenen Zeit


def _frost(warm=1.0, ein=True):
    """angehaltene Zeit: Farbe weicht, nur der goldene Sand bleibt"""
    import cv2
    import numpy as np

    def fn(im, f, t):
        k = min(1, f / 5) if warm and ein else 1
        l = im @ np.array((.3, .59, .11), np.float32); c = np.stack([l * .80, l * .95, l * 1.12], -1)
        gold = np.clip((im[..., 0] - im[..., 2]) * 4.2 - 1.25, 0, 1)[..., None]
        o = im * (1 - k) + k * (c * (1 - gold) + im * gold)
        if warm:                                            # überstrahlter Sand: Gold zurückholen und weich leuchten lassen
            g = cv2.GaussianBlur(cv2.dilate(gold[..., 0], np.ones((9, 9))), (0, 0), 6); near = np.clip(g * 3, 0, 1) * np.clip((l - .42) / .25, 0, 1)
            o = o * (1 - near[..., None]) + np.array((1.0, .70, .22), np.float32) * (near * np.clip(l * 1.05, 0, 1))[..., None]
            o = o + cv2.GaussianBlur(np.maximum(near, gold[..., 0]), (0, 0), 34)[..., None] * np.array((1.0, .58, .16), np.float32) * .9
        return np.clip(o, 0, 1).astype(np.float32)
    return fn


def _haenger(V):
    w = widow(V); w.mode(0, "sprung"); w.key(1, (FX, FY, FZ), (2, 0, 6)); w.mask(1, 0, -16, 0); w.finish(1, 3)
    return w


def l_frei(N):
    """drei Sekunden: er geht unter der starren Widow hindurch"""
    from hc import craft as K, f1_props as P, render as R
    V, mk = base()
    cam = camera((-4.75, -7.5, 1.35), (FX - .05, .35, 2.08), 26); frei(cam, 10, 18)
    moon_to((.36, .85, .52)); licht(cam, 118, 36, 5.6, 110)
    w = _haenger(V); starr = {o.name for o in D().objects}
    x0, x1 = FX + .30, FX - .05
    h = held(x0, -2.5, 180, V); h.gehen(8, N, (x0, -2.5), (x1, 1.7), z=lambda x, y: V.ground_z(x, y) + .03, angst=.15)
    h._kopf = True
    for f in range(8, N + 1, 9):
        h.haltung(f, {"arm_R": (-52, -12, 0), "fore_R": (-66, 0, 0)})
    for f, a in ((1, 0), (24, -18), (52, -34), (80, -20), (N, 0)):
        h.haltung(f, {"head": (a, 0, 0), "neck": (a * .3, 0, 0)})
    o = P.gegenstand("hourglass", D(), "sand"); o.scale = (1.35,) * 3; in_hand(h, o, "R", (.03, 0, .10))
    l = R.light("sandlicht", "POINT", (0, 0, 0), (0, 0, 0), 12, (1, .66, .25), .06, coll=D()); in_hand(h, l, "R", (.1, -.1, .16))
    R.light("mon", "AREA", (-2.9, -3.9, 2.8), (FX, FY, 2.6), 130, (.86, .90, 1.0), 2.0, coll=E())
    r = random.Random(5); k = K.Kit("staub", 44, E()); m = K.mat("felt", "silk", 4, .2, emit=.3)      # Staub und Splitter stehen in der Luft
    for _ in range(70):
        k.ball((FX + r.gauss(0, 1.3), FY + r.gauss(0, 1.6), r.uniform(.2, 3.2)), r.uniform(.006, .017), m, seg=6, rg=4)
    k.build(); h.fertig()
    return dict(cam=cam, dyn=sammeln([o for o in D().objects if o.name not in starr]), ground=V.ground_z)


TICKS = (50, 80, 110)                                       # genau drei Sekunden (Staffelplan)


def m_uhr(N):
    """alles steht, nur der Sekundenzeiger läuft an"""
    from hc import f1_props as P
    V, mk = base(); P.portal(E(), E()); s = P.turmuhr(E(), D())
    cam = camera((P.TX + .45, 12.5, 1.5), (P.TX, 30.2, 3.75), 45); turmfrei()
    moon_to((.15, 1, .36)); licht(cam, -116, 34, 5.4, 60)
    a0 = s.rotation_euler.y
    for f in range(1, N + 1):
        n = sum(f >= q for q in TICKS); u = f - TICKS[n - 1]
        x = n - (1 - min(1, u / 2)) + (.22 * math.exp(-u / 2) * math.cos(u * 1.6) if n else 0) if n else 0
        s.rotation_euler.y = a0 + math.radians(6 * x); s.keyframe_insert("rotation_euler", frame=f)
    P.lin(s)
    w = P.Weberin("wd", scale=G, coll=E()); w.surface = V.ground_z                     # starr im Vordergrund, gehört zur Kulisse
    w.mode(0, "sprung"); w.key(1, (P.TX + .30, 23.4, .45), (2, 0, 4)); w.mask(1, 0, -16, 0); w.finish(1, 3)
    return fertig(V, cam)


def n_zurueck(N):
    """die Zeit läuft weiter: sie schlägt leer auf, alle Fäden zittern gleichzeitig"""
    from hc import f1_props as P, render as R
    V, mk = base()
    cam = camera((-4.75, -7.5, 1.35), (FX + .62, .20, 1.66), 25); frei(cam, 10, 18)
    moon_to((.36, .85, .52)); licht(cam, 118, 36, 5.6, 110)
    w = widow(V); w.mode(0, "sprung"); w.mode(13, "stand")
    w.key(1, (FX, FY, FZ), (2, 0, 6)); w.key(8, (FX, FY, FZ), (2, 0, 6)); w.key(14, (FX + .25, FY - .8, -.30), (3, 0, -12)); w.key(22, (FX + .25, FY - .9, .10), (-3, 0, -16)); w.key(62, (FX + .25, FY - .9, .08), (-3, 0, -18))
    w.key(76, (FX + .30, FY - .9, .30), (-6, 0, -48)); w.key(98, (FX + .35, FY - .8, .32), (-5, 0, -84)); w.key(N, (FX + .35, FY - .7, .22), (-3, 0, -106))   # dreht sich an der Kamera vorbei zu ihm
    w.mask(1, 0, -16, 0); w.mask(16, 0, -6, 0); w.mask(34, 26, -4, 12); w.mask(50, -26, -4, -12); w.mask(66, -8, 0, 0); w.mask(100, -8, 6, 8); w.finish(1, N)
    x1 = FX - .05; h = held(x1, 1.7, 180, V); h.stehen(1, 40, 1); h.umdrehen(52, 150, 26); h.schreck(92); h.expr(60, "erschrocken")
    r = random.Random(12)
    for i in range(11):
        s = 1 if i % 2 else -1; y = -2.4 + i * .52
        P.Faden((-2.9, y, r.uniform(1.6, 3.2)), (3.0, y + s * r.uniform(.2, .9), r.uniform(1.5, 3.1)), .1, .011, D(), f"f{i}", .5).zittern(56 + (i * 5) % 9, N - 66, 1.2, 2 + i % 2)
    R.light("mon", "AREA", (-2.9, -3.9, 2.8), (FX, FY, 1.6), 130, (.86, .90, 1.0), 2.0, coll=E()); h.fertig()
    return fertig(V, cam)


def o_jagd(N):
    """er rennt auf uns zu zur Kapelle, sie füllt hinter ihm die Straße"""
    from hc import render as R
    V, mk = base(); X = V.street_x
    cam = camera((X(20.5) + .55, 20.5, 1.02), (X(12) - .15, 9.0, 1.95), 25)
    moon_to((.2, -1, .55)); licht(cam, 122, 36, 4.6, 90)
    v = 1.66 / 17; y0 = 9.0; z = lambda x, y: V.ground_z(x, y) + .03  # noqa: E731
    h = held(X(y0) + .3, y0, 180, V); h.expr(1, "erschrocken", blend=0)
    h.gehen(1, N, (X(y0) + .3, y0), (X(y0 + v * N) + .35, y0 + v * N), rennen=True, z=z)
    w = widow(V)
    for f, d, zz, rx in ((1, 5.0, .1, 0), (14, 4.7, .0, 3), (28, 4.1, .28, -5), (42, 3.8, .05, 3), (58, 3.3, .30, -5), (N, 2.6, .15, -3)):
        y = y0 + v * f - d; w.key(f, (X(y), y, zz), (rx, 0, 180))
    w.mask(1); w.mask(30, 0, 9, 0); w.mask(N, 0, -8, 0); w.finish(1, N); h.fertig()
    R.light("vorn", "AREA", (X(17) - 1.6, 18.5, 3.2), (X(12), 11, 1.4), 80, (.88, .90, 1.0), 2.2, coll=E())
    return fertig(V, cam)


# ------------------------------------------------------------------ 9 Glocke
ZUG = 44


def p_glocke(N):
    """er reißt am Glockenseil, sie jagt an ihm vorbei den Turm hinauf, dem Ton nach"""
    import bpy
    from hc import f1_props as P, render as R
    V, mk = base(); P.portal(E(), E()); P.turmuhr(E(), None, 3); portalfaeden(P, E())
    s, seil = P.glockenseil(E(), D(), (ZUG,))
    cam = camera((P.TX - .20, 20.6, 1.35), (P.TX - .25, 29.6, 3.95), 23); turmfrei()
    moon_to((.30, 1, .72)); licht(cam, -116, 34, 5.6, 120)
    hx, hy = s.x + .16, s.y - .36
    h = held(hx, hy, 186, V)
    oben = dict(arm_L=(-128, 6, 0), arm_R=(-118, -8, 0), fore_L=(-22, 0, 0), fore_R=(-30, 0, 0), head=(-16, 0, 0), chest=(-4, 0, 0))
    unten = dict(arm_L=(-74, 4, 0), arm_R=(-66, -6, 0), fore_L=(-66, 0, 0), fore_R=(-72, 0, 0), head=(4, 0, 0), chest=(14, 0, 0), spine=(12, 0, 0), thigh_L=(-30, 0, 0), shin_L=(48, 0, 0), thigh_R=(-18, 0, 0), shin_R=(40, 0, 0))
    h.stehpose(1); h.stehpose(14); h.stehpose(26, **oben); h.stehpose(ZUG - 7, **oben); h.stehpose(ZUG, **unten); z0 = V.ground_z(hx, hy) + .03
    for f, dz in ((1, 0), (ZUG - 7, 0), (ZUG, -.09), (ZUG + 12, -.02), (N, 0)):
        h.ort(f, (hx, hy, z0 + dz), 186)
    h.stehpose(ZUG + 12, **oben); h.stehpose(ZUG + 26, head=(-22, 0, -20)); h.schreck(ZUG + 30)
    b = bpy.data.objects["bell"]; b.rotation_mode = "XYZ"
    for f, g in ((1, 0), (ZUG - 2, 0), (ZUG + 4, 28), (ZUG + 13, -24), (ZUG + 22, 18), (ZUG + 31, -13), (ZUG + 40, 9), (ZUG + 50, -5), (N, 0)):
        b.rotation_euler.y = math.radians(g); b.keyframe_insert("rotation_euler", frame=f)
    R.light("seillicht", "AREA", (hx - 1.5, hy - 2.6, 2.8), (hx, hy, 1.1), 30, (.82, .88, 1.0), 1.0, coll=E())
    a = ZUG + 16; w = widow(V); w.mode(0, "stand"); w.mode(a + 23, "wand"); w.gang, w.takt = 1.3, 7
    w.key(1, (P.TX + 4.4, 13.0, 0), (0, 0, 176)); w.key(a, (P.TX + 4.0, 17.5, .1), (0, 0, 176)); w.key(a + 12, (P.TX + 2.5, 23.8, .2), (4, 0, 160)); w.key(a + 20, (P.TX + .8, 26.9, .25), (-14, 0, 170)); w.key(a + 28, (P.TX + .25, 28.7, 2.4), (-84, 0, 180)); w.key(a + 40, (P.TX + .05, 29.0, 4.9), (-86, 6, 180)); w.key(a + 56, (P.TX, 29.8, 7.2), (-88, -6, 180)); w.key(N, (P.TX, 29.85, 7.6), (-88, 3, 180))
    w.mask(1); w.finish(1, N); h.fertig()
    P.impuls([P.Faden((s.x, s.y - .02, 6.3), (-3.6, 21.0, 3.2), .1, .011, D(), "f1", .5)], ZUG + 2, 12, D())
    return fertig(V, cam, [b])


# ------------------------------------------------------------------ 10-12 Tor
def q_tor(N):
    """sie kommt kopfüber herunter, dreht sich zu ihm und breitet sich vor dem Tor aus"""
    from hc import f1_props as P
    V, mk = base(); P.portal(E(), E()); P.turmuhr(E(), None, 3); portalfaeden(P, E()); P.glockenseil(E(), E())
    hx, hy = P.TX + .28, 23.3
    cam = camera((P.TX - .60, 18.9, 1.55), (P.TX - .05, 29.0, 2.75), 25); turmfrei()
    moon_to((-.32, 1, .62)); licht(cam, -132, 32, 6.6, 210)
    h = held(hx, hy, 176, V); h.stehen(1, 60, 1.2); h.schreck(66); h.stehen(112, N, 1.2)
    w = widow(V); w.mode(0, "wand"); w.mode(47, "stand"); w.gang, w.takt = 1.2, 8
    w.key(1, (P.TX + .1, 29.3, 6.4), (88, 6, 0)); w.key(22, (P.TX, 29.1, 4.6), (86, -5, 0)); w.key(36, (P.TX, 28.7, 3.2), (78, 0, 0)); w.key(48, (P.TX - .05, 27.6, .35), (12, 0, 0)); w.key(60, (P.TX - .05, 27.3, .0), (4, 0, 0)); w.key(76, (P.TX - .05, 27.4, .75), (-17, 0, 0)); w.key(N, (P.TX - .05, 27.4, .85), (-18, 0, 0))
    w.mask(1, 0, -30, 0); w.mask(46, 0, -20, 0); w.mask(62, 0, 0, 0); w.mask(78, 0, 16, 0); w.mask(104, 0, 16, 18); w.mask(N, 0, 17, 18); w.sigh(84, 1.2)
    w.strike(70, "L0", (P.TX + 1.9, 27.4, 2.6)); w.strike(70, "R0", (P.TX - 1.9, 27.4, 2.6))
    w.overrides = [(l, f, [(0, None), (8, p), (N - f, p)]) for l, f, p in (("L0", 66, __import__("mathutils").Vector((P.TX + 1.85, 27.0, 2.9))), ("R0", 66, __import__("mathutils").Vector((P.TX - 1.95, 27.0, 2.9))))]
    w.finish(1, N); h.fertig()
    return fertig(V, cam)


RISSE = (10, 24, 36, 46, 54, 61, 67, 72, 77, 81, 85, 89, 93, 97)


def r_riss(N):
    """die Fäden vor dem Tor reißen einer nach dem anderen; dahinter drückt etwas"""
    from hc import f1_props as P, render as R
    V, mk = base(); cam = camera((P.TX + .75, 24.2, 1.62), (P.TX, 29.0, 1.92), 28); turmfrei()
    rt = [(1, 0), (34, 0), (37, 5), (42, 1), (58, 1), (61, 9), (67, 3), (80, 3), (83, 13), (90, 6), (100, 8), (N, 20)]
    P.portal(E(), D(), rt, 90); moon_to((-.5, 1, .9)); licht(cam, -112, 34, 4.6, 46)
    F = portalfaeden(P, D()); r = random.Random(2); r.shuffle(F)
    for q, f in zip(F, RISSE):
        q.reissen(f)
    for i, s in enumerate((-1, 1)):                        # ihre Beine stemmen sich gegen das Tor und rutschen ab
        b = P.bein(f"bein{i}", D()); b.scale = (s, 1, .92)
        for f, x, z in ((1, .74, 1.62), (36, .74, 1.62), (40, .80, 1.50), (60, .80, 1.50), (64, .92, 1.30), (N - 12, .92, 1.26), (N, 1.45, 1.5)):
            b.location = (P.TX + s * x, P.PY - .16, P.PZ + z); b.keyframe_insert("location", frame=f)
    return fertig(V, cam)


def s_auf(N):
    """das Tor springt auf, rotes Licht, sie weicht zurück und flieht an ihm vorbei"""
    from hc import f1_props as P
    V, mk = base(); hx, hy = P.TX + .38, 23.3
    cam = camera((P.TX - .60, 18.9, 1.55), (P.TX - .05, 29.0, 2.55), 25); turmfrei()
    P.portal(E(), D(), [(1, 8), (6, 8), (12, 104), (16, 96), (22, 101), (N, 100)], 95); P.turmuhr(E(), None, 3); P.glockenseil(E(), E())
    moon_to((-.32, 1, .62)); licht(cam, -118, 34, 4.6, 90)
    h = held(hx, hy, 176, V); h.stehen(1, 6, 1); h.schreck(10)
    w = widow(V)
    w.key(1, (P.TX - .05, 27.0, .5), (-10, 0, 0)); w.key(8, (P.TX - .05, 27.0, .5), (-10, 0, 0)); w.key(15, (P.TX - .5, 26.0, .1), (12, 0, -10)); w.key(28, (P.TX - .9, 25.2, .15), (2, 0, -30)); w.key(40, (P.TX - 1.1, 24.9, .2), (-3, 0, -34)); w.key(58, (P.TX - 2.8, 21.4, .15), (0, 0, -20)); w.key(N, (P.TX - 4.6, 16.0, .1), (0, 0, -10))
    w.mask(1, 0, 14, 0); w.mask(14, 0, -20, 0); w.mask(26, 60, 0, 0); w.mask(40, 62, 0, 10); w.mask(52, 0, 0, 0); w.finish(1, N); h.fertig()
    return fertig(V, cam)


KLOPF = (150, 204, 262)                                   # drei Schläge von innen


def t_null(N):
    """Laborstahl hinter der Kirchentür: Kammer 00.  Etwas klopft von innen"""
    from hc import f1_props as P
    V, mk = base(); cam = camera((P.TX + .20, 20.4, 1.35), (P.TX, 29.6, 2.25), 31); turmfrei()
    P.portal(E(), D(), [(1, 100)], 95, tuple((f, x, z, q, t) for f, (x, z, q, t) in zip(KLOPF, ((.42, 1.15, .34, .16), (-.45, 1.45, .40, .22), (.10, .62, .52, .30))))); P.turmuhr(E(), None, 3); P.glockenseil(E(), E())
    moon_to((-.32, 1, .75)); licht(cam, -118, 34, 3.8, 60)
    hx, hy = P.TX - .52, 27.2; h = held(hx, hy - 1.2, 180, V)
    h.gehen(1, 50, (hx, hy - 1.2), (hx, hy), z=lambda x, y: V.ground_z(x, y) + .03, angst=.6); h.stehpose(58); h.horchen(62, 1, 6); h.stehen(92, KLOPF[0] - 6, .8); h.schreck(KLOPF[0]); h.schreck(KLOPF[1])
    h.fertig()
    return fertig(V, cam)


def zittern(basis, schlaege, amp=9, aus=9):
    """Kamerafahrt + kurzer Stoß bei jedem Schlag (Bilder)"""
    def fn(t, N=[0]):
        x, y, w = basis(t); f = t * (fn.N - 1) + 1
        for s in schlaege:
            if f >= s:
                k = amp * math.exp(-(f - s) / aus * 2.2); x += k * math.sin((f - s) * 2.3); y += k * math.cos((f - s) * 2.9)
        return min(max(x, w / 2), 1134 - w / 2), min(max(y, w * 8 / 9), 2016 - w * 8 / 9), w
    return fn


Z = (567, 1008, 1134)
WEB, HELD = ("f1_props",), ("f1_props", "hero_plain")
gr = dict(figur=.7)


def shot(id, frames, setup, move, module=HELD, stoss=(), amp=9, **k):
    if stoss:
        move = zittern(move, stoss, amp); move.N = frames
    return dict(id=id, frames=frames, setup=setup, move=move, module=module, size=k.pop("size", (1134, 2016)), quality=k.pop("quality", gr), **k)


KLAR = dict(fog=.021, wisp=.45)
SHOTS = [
    shot("a_uhr", 72, a_uhr, push(567, 1008, 1134, 567, 930, 1040), WEB, look=KLAR),
    shot("c_fenster", 205, c_fenster, push(*Z, 590, 985, 960), WEB, look=dict(fog=.004)),
    shot("d_kiste", 112, d_kiste, push(*Z, 567, 1050, 1010), WEB, quality=dict(figur=.8)),
    shot("e_sanduhr", 112, e_sanduhr, push(*Z, 545, 985, 1040)),
    shot("f_faden", 150, f_faden, push(*Z, 540, 955, 1010), look=KLAR),
    shot("g_maske", 40, g_maske, push(567, 1008, 1134, 567, 985, 1010), WEB, stoss=(12,), amp=7),
    shot("h_fuehlt", 90, h_fuehlt, push(*Z, 567, 990, 1070)),
    shot("i_laden", 98, i_laden, push(567, 1008, 1110, 567, 1008, 1090), WEB, stoss=(LADEN[1],), amp=16, look=KLAR),
    shot("j_weben", 138, j_weben, push(567, 1008, 1134, 567, 960, 1010)),
    shot("k_sprung", 46, k_sprung, push(567, 1008, 1134, 567, 960, 1060), look=KLAR),
    shot("k_dreht", 42, k_dreht, push(*Z, 540, 1000, 1070), look=KLAR, nachher=_anhalten()),
    shot("l_frei", 115, l_frei, push(*Z, 545, 985, 1040), nachher=_frost(ein=False)),
    shot("m_uhr", 145, m_uhr, lambda t: tuple(a * 1.6 for a in push(567, 1008, 1134, 567, 850, 720)(t)), WEB, flach=True, size=(1814, 3226), look=dict(fog=.010, wisp=.35), nachher=_frost(0)),
    shot("n_zurueck", 146, n_zurueck, push(545, 985, 1040, *Z), stoss=(14,), amp=14),
    shot("o_jagd", 84, o_jagd, push(567, 985, 1070, *Z)),
    shot("p_glocke", 150, p_glocke, push(567, 1030, 1134, 567, 960, 1080), look=KLAR),
    shot("q_tor", 135, q_tor, push(*Z, 567, 985, 1050), look=KLAR),
    shot("r_riss", 112, r_riss, push(*Z, 567, 985, 1000), WEB, stoss=(37, 61, 83), amp=6),
    shot("s_auf", 80, s_auf, push(*Z, 567, 1000, 1070), stoss=(12,), amp=12, look=KLAR),
    shot("t_null", 268, t_null, push(*Z, 560, 1060, 800), stoss=KLOPF, amp=10, look=KLAR),
]
