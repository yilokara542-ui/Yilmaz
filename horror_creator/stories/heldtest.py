"""Hauptfigur in Szene: drei Testaufnahmen nach den Kameraregeln des Nutzers.  Er ist Orientierungspunkt, das Monster dominiert.
r1 Rückansicht, Weitwinkel: er klein auf der Dorfstraße, THE WIDOW riesig vor ihm · r2 über die Schulter: sie richtet sich auf · r3 Seitenansicht: Flucht"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stiltest import base, camera, hero, licht, moon_to, push, vordergrund  # noqa: E402

ID = "heldtest"


def r1(N):
    from hc import core as C, widow as W
    V, mk = base()
    cam = camera((.85, -5.4, 1.45), (-.05, 5.0, 2.05), 25)
    moon_to((-.10, 1, .46)); licht(cam, -122, 36, 5.2, 80)
    X = lambda y: V.street_x(y) + .12  # noqa: E731
    h = hero((X(-1.7), -1.7, .02), 180)
    h.gehen(1, 46, (X(-1.7), -1.7), (X(.1), .1), z=lambda x, y: .02, angst=.5)
    h.stehpose(52); h.horchen(54, -1, 16); h.stehen(82, N, 1.4)
    w = W.CraftWidow("wd", scale=1.75, coll=C.collection("dyn")); w.surface = V.ground_z
    x, y = V.street_x(8) - .1, 8.2
    w.key(1, (x, y, -.12), (4, 0, -35)); w.key(50, (x, y, -.14), (4, 0, -35)); w.key(62, (x, y - .5, .05), (-4, 0, 6)); w.key(84, (x, y - .7, .42), (-12, 0, 5)); w.key(N, (x, y - .8, .46), (-13, 0, 4))
    w.mask(1, 0, 0, 30); w.mask(52, 0, 0, 30); w.mask(63, 0, 0, 0); w.mask(N, 4, 14, 0)
    for f, l in ((12, "L1"), (26, "R0"), (38, "L0")):
        w.tap(f, l, .2)
    w.finish(1, N); h.fertig()
    vordergrund(V, mk, cam, [("rocks", 1, 2.3, -.75, .55), ("plants", 0, 2.4, -.95, 1.1), ("plants", 3, 3.0, 1.0, 1.4), ("rocks", 2, 3.8, 1.3, .5)])
    return dict(cam=cam, dyn=list(C.collection("dyn").objects), ground=V.ground_z)


def r2(N):
    from hc import core as C, widow as W
    V, mk = base()
    hx, hy = V.street_x(1.0) + .62, 1.0
    cam = camera((hx + .10, hy - 1.75, 1.62), (V.street_x(6) - .25, 6.0, 1.78), 31)
    moon_to((-.12, 1, .50)); licht(cam, -118, 34, 5.6, 70)
    h = hero((hx, hy, .02), 180); h.stehen(1, 40, 1.3); h.schreck(46); h.stehen(96, N, 1.6)
    w = W.CraftWidow("wd", scale=1.75, coll=C.collection("dyn")); w.surface = V.ground_z
    x, y = V.street_x(6) - .35, 6.4
    w.key(1, (x, y, .1), (0, 0, 6)); w.key(32, (x, y - .1, .06), (2, 0, 6)); w.key(46, (x, y - .9, .55), (-14, 0, 5)); w.key(N, (x, y - 1.15, .62), (-16, 0, 4))
    w.mask(1, 0, 0, 0); w.mask(22, 0, 0, 40); w.mask(38, 0, 0, 40); w.mask(46, 4, 12, 0); w.mask(N, 6, 18, 0); w.sigh(50, 1.2)
    w.finish(1, N); h.fertig()
    return dict(cam=cam, dyn=list(C.collection("dyn").objects), ground=V.ground_z)


def r3(N):
    from hc import core as C, render as R, widow as W
    V, mk = base()
    cam = camera((5.1, -6.9, 1.35), (-1.2, 1.4, 1.45), 26)
    moon_to((-.60, .80, .44)); licht(cam, -120, 36, 5.4, 90)
    X = lambda y: V.street_x(y) + .35  # noqa: E731
    v = 1.66 / 17; y0 = 3.9
    h = hero((X(y0), y0, .02), 0); h.gehen(1, N, (X(y0), y0), (X(y0 - v * N), y0 - v * N), rennen=True, z=lambda x, y: .02)
    h.expr(1, "erschrocken", blend=0)
    w = W.CraftWidow("wd", scale=1.75, coll=C.collection("dyn")); w.surface = V.ground_z
    for f, d, z, rx in ((1, 5.2, .1, 0), (14, 4.9, .0, 3), (28, 4.3, .22, -4), (42, 3.9, .08, 2), (N, 3.2, .20, -3)):
        y = y0 - v * f + d; w.key(f, (V.street_x(y), y, z), (rx, 0, 0))
    w.mask(1, 0, 0, 0); w.mask(N // 2, 0, 9, 0); w.mask(N, 0, -6, 0); w.finish(1, N); h.fertig()
    R.light("mon", "AREA", (3.2, 1.5, 3.4), (0, 4.5, 1.2), 150, (.86, .88, 1.0), 2.4)
    return dict(cam=cam, dyn=list(C.collection("dyn").objects), ground=V.ground_z)


Q = dict(module=("hero_plain",), size=(1134, 2016))
SHOTS = [dict(id="r1", frames=108, setup=r1, move=push(567, 1008, 1134, 567, 985, 1080), **Q),
         dict(id="r2", frames=100, setup=r2, move=push(567, 1008, 1134, 560, 975, 1085), **Q),
         dict(id="r3", frames=60, setup=r3, move=push(567, 1008, 1134, 567, 1008, 1100), **Q)]
