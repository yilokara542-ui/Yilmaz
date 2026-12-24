"""Fünf Testaufnahmen für den Handcrafted-Look (Vorgabe des Nutzers vom 24.12.2026), alle im Dorf der neuen Folge 1.
t1 Held am Waldrand · t2 Widow ganz (Dach) · t3 beide zusammen (Bildaufbau wie Bild 3) · t4 Fahrt durchs Dorf · t5 Verfolgung"""
import math

ID = "stiltest"


def base():
    from hc import village as V
    from hc import core as C
    mk = V.build(C.collection("env"))
    return V, mk


def camera(loc, look, lens):
    from hc import render as R
    c = R.camera("cam", loc, look, lens)
    return c


def moon_to(d):
    """sichtbare Mondscheibe bildgerecht setzen (Licht bleibt gleich)"""
    import bpy
    from mathutils import Matrix, Vector
    from hc import craft as K
    d = Vector(d).normalized()
    o = bpy.data.objects["moon"]
    c = bpy.context.scene.camera.matrix_world.translation
    o.matrix_world = Matrix.Translation(c + d * 150) @ K._basis((0, 0, 0), d)[0].to_3x3().to_4x4() @ Matrix.Scale(5.4, 4)


def licht(cam, az=-55, el=42, power=2.6, fuell=70):
    """weiches Mondlicht als Schlüssellicht, az relativ zur Blickrichtung (−180 = von vorn auf die Szene, 0 = Gegenlicht)"""
    import bpy
    from mathutils import Matrix, Vector
    f = cam.matrix_basis.to_3x3() @ Vector((0, 0, -1)); f.z = 0
    d = Matrix.Rotation(math.radians(-az), 3, "Z") @ f.normalized()
    d = (d * math.cos(math.radians(el)) + Vector((0, 0, math.sin(math.radians(el)))))
    o = bpy.data.objects["moon_sun"]
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    o.data.energy, o.data.angle = power, math.radians(14)
    o.data.color = (.80, .86, 1.0)
    if fuell:                                          # großer, schwacher Aufheller neben der Kamera
        from hc import render as R
        rt = cam.matrix_basis.to_3x3() @ Vector((1, 0, 0))
        q = cam.location + rt * (-1.6 if az > 0 else 1.6) + Vector((0, 0, 1.0))
        R.light("aufheller", "AREA", q, q + f * 5 - Vector((0, 0, .6)), fuell, (.86, .88, 1.0), 2.2)


def frei(cam, dist, winkel=17):
    """Bäume, die der Kamera im Weg stehen, aus dem Sichtkeil nehmen (nur in dieser Einstellung)"""
    import bpy
    from mathutils import Vector
    c, f = cam.location.copy(), cam.matrix_basis.to_3x3() @ Vector((0, 0, -1))
    f.z = 0; f.normalize()
    for o in list(bpy.data.objects):
        if o.name.startswith(("pine", "gnarl")) and "_i" in o.name:
            d = o.location - c; d.z = 0
            if d.length < 2.6 or (d.length < dist and math.degrees(d.angle(f)) < winkel + 45 / max(1, d.length)):
                bpy.data.objects.remove(o)


def hero(loc, rot):
    from hc import core as C
    from hc.hero_plain import Hero                   # Hauptfigur ab 24.12.2026 (Referenzbild des Nutzers)
    h = Hero(loc=loc, coll=C.collection("dyn"))
    h.move(1, loc=loc, rot_z=rot)
    return h


def t3(N):
    """Held entdeckt sie: Spinne auf dem Hüttendach, er im Vordergrund links"""
    import bpy
    from mathutils import Matrix, Vector
    from hc import anim as A, core as C, craft as K, widow as W
    V, mk = base()
    cam = camera((-3.55, -14.9, 1.05), (2.45, -7.85, 2.62), 25)
    moon_to((.57, .82, .47)); licht(cam, 122, 36, 6.4, 120); frei(cam, 11.5)
    cab = mk["cabin"]
    hp = (-1.79, -12.22)
    h = hero((*hp, V.ground_z(*hp)), 12)
    z = V.ground_z(*hp)
    halt(h, 1, "vorsicht", z); halt(h, 20, "vorsicht", z, 1.08); halt(h, 30, "vorsicht", z, .95)
    halt(h, 35, "ausholen", z); halt(h, 42, "schreck", z, 1.1); halt(h, 49, "schreck", z, .97); halt(h, 74, "schreck", z, 1.02); halt(h, N, "schreck", z, .98)
    for f, x in ((35, 0), (42, -.16), (N, -.17)):       # halber Schritt zurück
        h.rig.location.x, h.rig.location.y = hp[0] + x * .7, hp[1] - x * -.25
        h.rig.keyframe_insert("location", frame=f)
    h.expr(1, "nervös", blend=0); h.expr(39, "verängstigt", blend=5); h.blink(8); h.blink(72)
    h.pose(1, {"head": (0, -22, 0)}); h.pose(14, {"head": (0, -22, 0)}); h.pose(24, {"head": (-5, 10, 0)}); h.pose(34, {"head": (-3, 12, 0)})
    h.pose(42, {"head": (-14, 0, 0)}); h.pose(52, {"head": (-10, 1, 0)}); h.pose(N, {"head": (-12, 4, 0)})
    h.look(10, 0, 0); h.look(16, .16, .16)
    M = cab["M"]
    w = W.CraftWidow("wd", scale=1.12, coll=C.collection("dyn"))
    w.surface = cab["roof"]
    a, b = M @ Vector((.35, .75, 0)), M @ Vector((-.35, -.35, 0))
    face = math.degrees(math.atan2(-1.6 - b.x, -(-13.2 - b.y)))
    z = lambda p: cab["roof"](p.x, p.y) - .18  # noqa: E731
    w.key(1, (a.x, a.y, z(a)), (8, 0, face)); w.key(18, (a.x, a.y, z(a)), (8, 0, face))
    w.key(40, (b.x, b.y, z(b)), (24, 0, face)); w.key(N, (b.x, b.y, z(b) - .03), (27, 0, face))
    w.mask(1, 0, 0, 0); w.mask(42, 0, 0, 0); w.mask(62, 6, 8, 20); w.mask(N, 6, 9, 22)
    w.tap(70, "L0", .16)
    w.finish(1, N); A.finish(h)
    fg = C.collection("env")
    f, r = Vector((.70, .714, 0)), Vector((.714, -.70, 0))
    at = lambda d, x: Vector((-3.55, -14.9, 0)) + f * d + r * x  # noqa: E731
    for i, d, x, z_, q in ((1, 2.15, .42, -.05, 1.75), (3, 1.95, -.12, -.05, .8), (0, 5.4, 1.15, 0, .7)):
        p = at(d, x); V._inst(mk["protos"]["rocks"][i], (p.x, p.y, z_), 1.1 * i, q, fg)
    for i, d, x, q in ((0, 2.5, -.55, 1.1), (1, 2.9, .75, 1.3), (2, 2.35, .98, 1.0), (0, 4.6, .55, 1.0), (3, 4.2, -.2, 1.4), (4, 5.0, .9, 1.4)):
        p = at(d, x); V._inst(mk["protos"]["plants"][i], (p.x, p.y, V.ground_z(p.x, p.y)), d * 7, q, fg)
    for i, d, x, q in ((0, 14, -6.4, .95), (1, 19, -7.6, 1.0), (2, 25, -11.6, 1.1), (1, 29, -11, 1.1), (0, 12.5, -7.0, .8)):    # gestaffelte Tannen im Dunst
        p = at(d, x); V._inst(mk["protos"]["pines"][i], (p.x, p.y, -.05), i * 2.1, q, fg)
    roof = cab["roof"]; Mi = M.inverted()
    gnd = lambda x, y: roof(x, y) if abs((Mi @ Vector((x, y, 0))).x) < 2.9 and abs((Mi @ Vector((x, y, 0))).y) < 2.6 else V.ground_z(x, y)  # noqa: E731
    p = at(5.6, -2.75); V._inst(mk["protos"]["gnarl"][0], (p.x, p.y, -.05), 5.3, 1.25, fg)
    return dict(cam=cam, dyn=list(C.collection("dyn").objects), ground=gnd)


HALT = dict(            # ganze Körperhaltungen (klare Posen statt Schaufensterpuppe)
    vorsicht={"thigh_L": (-11, 0, 3), "shin_L": (12, 0, 0), "thigh_R": (9, 0, -3), "shin_R": (9, 0, 0), "spine": (6, 0, 0), "arm_L": (-12, 0, 9), "fore_L": (-28, 0, 0),
              "arm_R": (8, 0, -9), "fore_R": (-22, 0, 0)},
    ausholen={"thigh_L": (-17, 0, 3), "shin_L": (26, 0, 0), "thigh_R": (-6, 0, -3), "shin_R": (22, 0, 0), "spine": (13, 0, 0), "arm_L": (-4, 0, 6), "fore_L": (-34, 0, 0),
              "arm_R": (-4, 0, -6), "fore_R": (-34, 0, 0)},
    schreck={"thigh_L": (-31, 0, 7), "shin_L": (25, 0, 0), "thigh_R": (25, 0, -7), "shin_R": (13, 0, 0), "spine": (-9, -7, 0), "arm_L": (-46, 0, 27), "fore_L": (-64, 0, 0),
             "arm_R": (27, 0, -30), "fore_R": (-40, 0, 0)})


def vordergrund(V, mk, cam, teile):
    """Steine/Pflanzen am unteren Bildrand: (art, nr, Abstand, seitlich, Größe)"""
    from mathutils import Vector
    from hc import core as C
    f = cam.matrix_basis.to_3x3() @ Vector((0, 0, -1)); f.z = 0; f.normalize()
    r = Vector((f.y, -f.x, 0)); c = Vector((cam.location.x, cam.location.y, 0))
    for i, (art, n, d, x, q) in enumerate(teile):
        p = c + f * d + r * x
        V._inst(mk["protos"][art][n], (p.x, p.y, V.ground_z(p.x, p.y) - (.1 if art == "rocks" else .02)), i * 1.7, q, C.collection("env"))


def halt(h, f, name, z, k=1.0, dz=None):
    h.pose(f, {b: tuple(a * k for a in r) for b, r in HALT[name].items()})
    h.rig.location.z = z - (dict(vorsicht=.012, ausholen=.045, schreck=.075)[name] if dz is None else dz)
    h.rig.keyframe_insert("location", frame=f)


def push(x0, y0, w0, x1, y1, w1):
    e = lambda t: t * t * (3 - 2 * t)  # noqa: E731
    return lambda t: (x0 + (x1 - x0) * e(t), y0 + (y1 - y0) * e(t), w0 + (w1 - w0) * e(t))


def t1(N):
    """Held kommt vorsichtig den Waldweg entlang, bleibt stehen, hört etwas, schaut sich um"""
    from mathutils import Vector
    from hc import anim as A, core as C
    V, mk = base()
    cam = camera((-.55, -9.2, 1.25), (-1.35, -15.5, 1.22), 27)
    moon_to((-.17, -1, .47)); licht(cam, -118, 38, 4.6, 110); frei(cam, 9, 20)
    X = lambda y: V.street_x(y) - .18  # noqa: E731
    y0, y1, st = -15.6, -13.0, 66
    h = hero((X(y0), y0, .03), 180)
    A.locomote(h, 1, st, (X(y0), y0), (X(y1), y1), cycle=30, lean=6)
    for f in (1, 16, 31, 46):                       # vorsichtiges Umsehen beim Gehen
        h.pose(f, {"head": (2, (0, 13, -4, -16)[(f // 15) % 4], 0)})
    halt(h, st + 6, "vorsicht", .03); halt(h, st + 22, "vorsicht", .03, 1.15); halt(h, N, "vorsicht", .03, 1.0)
    h.expr(1, "nervös", blend=0); h.blink(20); h.blink(62)
    h.pose(st + 6, {"head": (0, 0, 0)}); h.look(st + 8, 0, 0); h.look(st + 13, .2, .05)
    h.pose(st + 14, {"head": (0, 3, 0)}); h.pose(st + 28, {"head": (-5, 38, 0), "spine": (3, 9, 0)}); h.pose(N, {"head": (-6, 41, 0), "spine": (2, 10, 0)})
    h.expr(st + 24, "verängstigt", blend=7)
    A.finish(h)
    fg = C.collection("env")
    f, r = Vector((-.126, -.992, 0)), Vector((-.992, .126, 0))
    at = lambda d, x: Vector((-.55, -9.2, 0)) + f * d + r * x  # noqa: E731
    for i, d, x, q in ((2, 2.0, -.62, .8), (0, 2.5, .75, .75), (3, 5.2, 1.6, .9)):
        p = at(d, x); V._inst(mk["protos"]["rocks"][i], (p.x, p.y, V.ground_z(p.x, p.y) - .1), 2 * i, q, fg)
    for i, d, x, q in ((0, 1.9, .55, 1.0), (2, 2.4, -.62, 1.2), (3, 3.0, .8, 1.5), (1, 4.4, -1.3, 1.4), (4, 4.6, 1.25, 1.5), (0, 6.2, -1.6, 1.4)):
        p = at(d, x); V._inst(mk["protos"]["plants"][i], (p.x, p.y, V.ground_z(p.x, p.y)), d * 7, q, fg)
    p = at(6.2, 2.5); V._inst(mk["protos"]["gnarl"][1], (p.x, p.y, -.05), 1.2, 1.15, fg)
    p = at(8.5, -2.6); V._inst(mk["protos"]["pines"][0], (p.x, p.y, -.05), 1.2, 1.0, fg)
    return dict(cam=cam, dyn=list(C.collection("dyn").objects), ground=V.ground_z)


def t2(N):
    """THE WIDOW ganz: hockt reglos auf der Dorfstraße, Beine tasten, dann ruckt sie herum und richtet sich auf"""
    from hc import core as C, widow as W
    V, mk = base()
    cam = camera((1.05, .7, .80), (.05, 8.4, 1.46), 25)
    moon_to((-.02, 1, .47)); licht(cam, -122, 36, 5.2)
    vordergrund(V, mk, cam, [("rocks", 1, 2.3, -.62, .62), ("rocks", 3, 2.7, -.30, .3), ("plants", 0, 2.5, -.95, 1.1), ("plants", 2, 2.6, .78, 1.2), ("plants", 3, 3.1, .55, 1.4),
                             ("rocks", 2, 3.6, 1.1, .5), ("plants", 4, 3.7, -.95, 1.4), ("plants", 3, 4.9, 1.2, 1.5), ("rocks", 0, 5.4, -1.25, .4)])
    w = W.CraftWidow("wd", scale=1.12, coll=C.collection("dyn"))
    w.surface = V.ground_z
    x, y = V.street_x(8.2) - .10, 8.6
    w.key(1, (x, y, -.10), (0, 0, -62)); w.key(44, (x, y, -.12), (0, 0, -62))
    w.key(56, (x + .1, y - .35, .06), (-4, 0, 6)); w.key(74, (x + .1, y - .4, .02), (0, 0, 8))
    w.key(88, (x + .1, y - .45, .22), (-10, 0, 8)); w.key(N, (x + .1, y - .5, .24), (-11, 0, 8))
    w.mask(1, 0, 0, 0); w.mask(28, 0, 0, 0); w.mask(40, 0, 0, 46); w.mask(48, 0, 0, 46); w.mask(58, 0, 0, 0); w.mask(76, 4, 14, 0); w.mask(N, 6, 17, 0)
    for f, l in ((8, "L1"), (17, "L0"), (24, "R0"), (33, "L2")):
        w.tap(f, l, .17)
    w.sigh(66, 1.1)
    w.finish(1, N)
    return dict(cam=cam, dyn=list(C.collection("dyn").objects), ground=V.ground_z)


def t4(N):
    """langsame Fahrt durch das Dorf, unter den Fäden hindurch, Kapelle im Dunst"""
    from hc import render as R
    V, mk = base()
    cam = camera((0, 0, 1), (0, 10, 2), 24)
    e = lambda t: t * t * (3 - 2 * t) * .55 + t * .45  # noqa: E731
    for f in range(1, N + 1, 3):
        t = e((f - 1) / (N - 1))
        y = -5.6 + 6.4 * t
        cam.location = (V.street_x(y) + .35 - .5 * t, y, 1.25 + .55 * t)
        R.aim(cam, (V.street_x(y + 11) * .6 + .1, y + 11, 2.55 + .25 * t))
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    moon_to((-.13, 1, .46)); licht(cam, -112, 36, 5.5)
    return dict(cam=cam, dyn=[])


def t5(N):
    """Verfolgung: er rennt auf uns zu, hinter ihm die Beinkaskade der Spinne"""
    from hc import anim as A, core as C, widow as W
    V, mk = base()
    cam = camera((.95, -4.4, 1.02), (.30, 8.0, 1.70), 25)
    moon_to((-.17, 1, .45)); licht(cam, -138, 32, 5.6, fuell=260)
    from hc import render as R
    R.light("aufheller2", "AREA", (1.9, 3.0, 3.0), (.3, 9.0, 1.2), 170, (.86, .88, 1.0), 2.4)      # Gesicht bleibt auf der ganzen Strecke lesbar
    vordergrund(V, mk, cam, [("rocks", 1, 2.2, -.70, .6), ("rocks", 3, 2.7, -.30, .3), ("plants", 0, 2.5, -.95, 1.1), ("plants", 2, 2.6, .78, 1.2), ("plants", 3, 3.1, .55, 1.4),
                             ("rocks", 2, 3.6, 1.1, .5), ("plants", 4, 3.7, -.95, 1.4), ("plants", 3, 4.9, 1.2, 1.5), ("rocks", 0, 5.4, -1.25, .4)])
    X = lambda y: V.street_x(y) + .05  # noqa: E731
    v = 2.35 / 15                                                  # Meter pro Bild (passt zur Schrittlänge)
    yh = 11.2
    h = hero((X(yh), yh, .03), 0)
    A.locomote(h, 1, N, (X(yh), yh), (X(yh - v * N) + .15, yh - v * N), run=True, cycle=15, lean=15)
    h.expr(1, "panisch", blend=0)
    for f in range(1, N, 8):
        h.pose(f, {"head": (-9, 5 if (f // 8) % 2 else -5, 0)})
    h.pose(38, {"head": (-6, 0, 0)}); h.pose(47, {"head": (-4, -46, 0), "spine": (13, -14, 0)}); h.pose(56, {"head": (-4, -46, 0), "spine": (13, -14, 0)}); h.pose(64, {"head": (-9, 0, 0)})
    A.finish(h)
    w = W.CraftWidow("wd", scale=1.12, coll=C.collection("dyn"))
    w.surface = V.ground_z
    ys = yh + 4.6
    for f, dy, z, rx in ((1, 0, .02, 0), (12, .6, -.06, 3), (24, 3.6, .1, -4), (40, 6.6, .02, 2), (56, 9.9, .10, -3), (N, 9.9 + (N - 56) * .19, .05, 0)):
        y = ys - dy
        w.key(f, (V.street_x(y), y, z), (rx, 0, 0))
    w.mask(1, 0, 0, 0); w.mask(20, 0, 10, 0); w.mask(45, 0, -12, 0); w.mask(N, 0, 8, 0)
    w.finish(1, N)
    return dict(cam=cam, dyn=list(C.collection("dyn").objects), ground=V.ground_z)


SHOTS = [
    dict(id="t1", frames=110, size=(1134, 2016), setup=t1, move=push(567, 1008, 1134, 567, 995, 1080)),
    dict(id="t2", frames=110, size=(1134, 2016), setup=t2, move=push(567, 1008, 1134, 567, 985, 1080)),
    dict(id="t3", frames=105, size=(1134, 2016), setup=t3, move=push(567, 1008, 1134, 585, 995, 1080)),
    dict(id="t4", frames=105, setup=t4, mode="full"),
    dict(id="t5", frames=78, size=(1134, 2016), setup=t5, quality=dict(figur=.75), move=push(567, 985, 1080, 567, 1008, 1134)),
]
