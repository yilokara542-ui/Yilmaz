"""Die Anlage: unterirdische Halle mit langen Reihen von Glaskammern (vordere Reihe, zweite Reihe, Galerie).
Aufbau und Licht für das MONSTER ROULETTE.  Blickrichtung der Monster: -Y, Kamera fährt bei y ~ -5."""
import math
import random

import bpy
from mathutils import Matrix, Vector

from . import core as C, craft as K, creatures as CR, render as R
from . import roulette as RO

PR, PH, SO = 1.24, 3.02, .30                              # Radius, Glashöhe, Sockelhöhe
AKZENT = ("#ff1a0c", "#4f8dff", "#ff1a0c", "#5fe06a", "#ff1a0c", "#e8b83a", "#4f8dff")
rad = math.radians


def _mat():
    m = K.mat
    return dict(metal=m("stone", "#4a5058", 1.1, .7, rough=.42, spec=.6, contrast=1.1), dark=m("stone", "#262a30", 1.2, .8, rough=.5, spec=.5), edge=m("stone", "#7c848e", 2, .6, rough=.35, spec=.7),
                wall=m("stone", "#2b2d33", .5, 1.0, rough=.8, spec=.25, contrast=1.3), floor=m("stone", "#22252b", .55, .6, rough=.24, spec=.7, contrast=1.1), rust=m("stone", "#5e3426", 1.4, 1, rough=.7),
                yel=m("stone", "#c9a02a", 1.5, .6, rough=.6), blk=m("stone", "#121316", 2, .4, rough=.6), cab=m("felt", "#17181c", 3, .4))


def glas(name="glas", tint=(.80, .90, 1.0), staerke=.62, grund=.035, glimm=.10):
    """dünnes Glas: durchsichtig, am Rand spiegelnd, feine Schlieren.  Kein Brechungsglas (zu teuer, rauscht)"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    o, mix, tr, gl, lw, mr = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeBsdfGlossy"), N("ShaderNodeLayerWeight"), N("ShaderNodeMapRange")
    tr.inputs[0].default_value = (.93, .96, .98, 1); gl.inputs["Color"].default_value = (*tint, 1); gl.inputs["Roughness"].default_value = .06
    lw.inputs["Blend"].default_value = .32; mr.inputs["To Min"].default_value = grund; mr.inputs["To Max"].default_value = staerke
    em, ad = N("ShaderNodeEmission"), N("ShaderNodeAddShader"); em.inputs[0].default_value = (.35, .55, .9, 1); em.inputs[1].default_value = glimm   # Rand glimmt leicht, Kontur bleibt lesbar
    L(gl.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1])
    L(lw.outputs["Facing"], mr.inputs[0]); L(mr.outputs[0], mix.inputs[0]); L(tr.outputs[0], mix.inputs[1]); L(ad.outputs[0], mix.inputs[2]); L(mix.outputs[0], o.inputs[0])
    return m


def dunst(name, col, st, scale=.6, zlo=0.0, zhi=1.0, tempo=.004):
    """Nebelbahn: Rauschen x Höhenverlauf, leuchtet schwach und verdeckt etwas; zieht langsam"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    o, mix, tr, em = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission")
    em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = st
    g, sp, mp, no = N("ShaderNodeNewGeometry"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeMapping"), N("ShaderNodeTexNoise")
    no.inputs["Scale"].default_value = scale; no.inputs["Detail"].default_value = 3
    mp.inputs["Scale"].default_value = (.55, .55, 1.5)
    for f in (1, RO.ENDE):
        mp.inputs["Location"].default_value = (f * tempo, 0, f * tempo * .3); mp.inputs["Location"].keyframe_insert("default_value", frame=f)
    h, c, mu = N("ShaderNodeMapRange"), N("ShaderNodeMapRange"), N("ShaderNodeMath"); mu.operation = "MULTIPLY"
    h.inputs["From Min"].default_value, h.inputs["From Max"].default_value, h.inputs["To Min"].default_value, h.inputs["To Max"].default_value = zlo, zhi, 1, 0
    u, mw = N("ShaderNodeMapRange"), N("ShaderNodeMath"); mw.operation = "MULTIPLY"; u.inputs["From Min"].default_value, u.inputs["From Max"].default_value = zlo + .02, zlo + .34   # unten weich, sonst Kante am Boden
    L(sp.outputs[2], u.inputs[0]); L(h.outputs[0], mw.inputs[0]); L(u.outputs[0], mw.inputs[1])
    c.inputs["From Min"].default_value, c.inputs["From Max"].default_value, c.inputs["To Max"].default_value = .42, .74, .62
    L(g.outputs["Position"], sp.inputs[0]); L(g.outputs["Position"], mp.inputs[0]); L(mp.outputs[0], no.inputs[0]); L(sp.outputs[2], h.inputs[0]); L(no.outputs["Fac"], c.inputs[0])
    L(mw.outputs[0], mu.inputs[0]); L(c.outputs[0], mu.inputs[1]); L(mu.outputs[0], mix.inputs[0]); L(tr.outputs[0], mix.inputs[1]); L(em.outputs[0], mix.inputs[2]); L(mix.outputs[0], o.inputs[0])
    return m


def kegel_mat(col=(.75, .86, 1.0), st=.075):
    """Lichtkegel unter der Deckenlampe: oben hell, unten weg, Ränder weich"""
    m = bpy.data.materials.new("kegel"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    o, ad, tr, em = N("ShaderNodeOutputMaterial"), N("ShaderNodeAddShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission")
    lw, tc, sp, h, a, b, inv = N("ShaderNodeLayerWeight"), N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeMapRange"), N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMath")
    lw.inputs["Blend"].default_value = .5; inv.operation, inv.inputs[0].default_value = "SUBTRACT", 1; a.operation = b.operation = "MULTIPLY"; b.inputs[1].default_value = st
    h.inputs["From Min"].default_value, h.inputs["From Max"].default_value = .9, SO + PH
    L(tc.outputs["Object"], sp.inputs[0]); L(sp.outputs[2], h.inputs[0]); L(lw.outputs["Facing"], inv.inputs[1]); L(inv.outputs[0], a.inputs[0]); L(h.outputs[0], a.inputs[1]); L(a.outputs[0], b.inputs[0])
    em.inputs[0].default_value = (*col, 1); L(b.outputs[0], em.inputs[1]); L(tr.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1]); L(ad.outputs[0], o.inputs[0])
    return m


def _cyl(r, z0, z1, n, a0=0.0, a1=2 * math.pi):
    v = [(math.cos(a0 + (a1 - a0) * i / n) * r, math.sin(a0 + (a1 - a0) * i / n) * r, z) for z in (z0, z1) for i in range(n + 1)]
    return v, [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)]


def _mesh(name, v, f, m, coll, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.materials.append(m)
    me.polygons.foreach_set("use_smooth", [smooth] * len(f)); me.update()
    return C.link(bpy.data.objects.new(name, me), coll)


def kammer_modelle(M, coll):
    """einmal bauen, dann als Kopien aufstellen"""
    k = K.Kit("pod", 1, coll)
    ri = lambda r, z, n=28: [(math.cos(2 * math.pi * i / n) * r, math.sin(2 * math.pi * i / n) * r, z) for i in range(n)]  # noqa: E731
    k.rings([ri(PR + .20, 0), ri(PR + .20, .10), ri(PR + .10, .13), ri(PR + .10, .23), ri(PR + .04, SO), ri(PR - .04, SO)], M["metal"])
    T = SO + PH
    k.rings([ri(PR - .1, T), ri(PR + .06, T), ri(PR + .10, T + .06), ri(PR + .10, T + .22), ri(PR - .1, T + .30), ri(PR - .5, T + .42), ri(.2, T + .46)], M["metal"])
    for i in range(24):                                    # Nieten, Rippen
        a = 2 * math.pi * i / 24
        k.ball((math.cos(a) * (PR + .12), math.sin(a) * (PR + .12), .18), .022, M["edge"], seg=7, rg=5, wob=0); k.ball((math.cos(a) * (PR + .11), math.sin(a) * (PR + .11), T + .14), .02, M["edge"], seg=7, rg=5, wob=0)
    for a in (28, 152):                                    # hintere Streben
        x, y = math.cos(rad(a)) * (PR + .02), math.sin(rad(a)) * (PR + .02); k.limb([(x, y, SO - .05), (x, y, T + .05)], [.045, .045], M["dark"], sides=6, jitter=.02)
    for a in (-168, -12):                                  # vordere Schienen, seitlich: verdecken das Monster nicht
        x, y = math.cos(rad(a)) * (PR + .015), math.sin(rad(a)) * (PR + .015); k.limb([(x, y, SO - .05), (x, y, T + .05)], [.026, .026], M["edge"], sides=6, jitter=.02)
    v, f = _cyl(PR - .03, SO, T, 14, rad(35), rad(145)); k.piece(v, f, M["dark"], None, True)
    for i in range(6):
        z = SO + .3 + i * .5; k.limb([(math.cos(a) * (PR - .06), math.sin(a) * (PR - .06), z) for a in [rad(38 + 104 * j / 8) for j in range(9)]], [.022] * 9, M["metal"], sides=5, jitter=.02)
    for x in (-.42, .1, .5):                               # Schläuche nach oben
        k.limb([(x, .35, T + .4), (x * 1.3, .6, T + .8), (x * 1.2, 1.5, T + 1.0), (x, 2.0, T + 1.5)], [.06, .06, .06, .06], M["cab"], sides=8, jitter=.04, smooth=True)
    pod = k.build()
    lamp = K.Kit("podlampe", 2, coll); lamp.rings([ri(.46, T - .035), ri(.46, T - .005)], K.glow("deckel", "#dcebff", 2.6)); lampe = lamp.build()
    v, f = _cyl(PR, SO, T, 44); gl = _mesh("podglas", v, f, glas(), coll)
    v = [(math.cos(2 * math.pi * i / 28) * r, math.sin(2 * math.pi * i / 28) * r, z) for z, r in ((.75, .98), (T - .04, .40)) for i in range(28)]
    keg = _mesh("podkegel", v, [(i, (i + 1) % 28, 28 + (i + 1) % 28, 28 + i) for i in range(28)], kegel_mat(), coll)
    for o in (gl, keg):
        o.visible_shadow = o.visible_diffuse = False
    keg.visible_glossy = False
    lampe.visible_diffuse = False
    ringe = {}
    for c in set(AKZENT) | {"rot"}:
        q = K.Kit("podring" + c.strip("#"), 3, coll); q.rings([ri(PR + .105, .145), ri(PR + .118, .15), ri(PR + .118, .205), ri(PR + .105, .21)], K.glow("ring" + c, "#ff1408" if c == "rot" else c, 3.2 if c == "rot" else 1.5), cap=False)
        ringe[c] = q.build()
    return dict(pod=pod, lampe=lampe, glas=gl, kegel=keg, **{"ring" + k_: v_ for k_, v_ in ringe.items()})


def halle(L0, L1, M, coll):
    """Boden, Rückwände, Galerie, Träger, Rohre, Warnstreifen, Warnleuchten"""
    k = K.Kit("halle", 9, coll); r = random.Random(4)
    k.slab([(L0, -14), (L1, -14), (L1, 9), (L0, 9)], .2, M["floor"], Matrix.Translation((0, 0, -.1)) @ Matrix.Rotation(rad(90), 4, "X") @ Matrix.Scale(-1, 4, (0, 0, 1)))
    k.slab([(L0, -.3), (L1, -.3), (L1, 12), (L0, 12)], .3, M["wall"], Matrix.Translation((0, 8.2, 0)))
    k.slab([(L0, -.3), (L1, -.3), (L1, 12), (L0, 12)], .3, M["wall"], Matrix.Translation((0, -13.5, 0)))
    for x in (L0, L1):
        k.slab([(-14, -.3), (9, -.3), (9, 12), (-14, 12)], .3, M["wall"], Matrix.Translation((x, 0, 0)) @ Matrix.Rotation(rad(90), 4, "Z"))
    k.slab([(L0, 4.62), (L1, 4.62), (L1, 4.86), (L0, 4.86)], 5.6, M["dark"], Matrix.Translation((0, 5.4, 0)))             # Galerieboden hinter der ersten Reihe
    n = int((L1 - L0) / 2.95)
    for i in range(n + 1):
        x = L0 + i * 2.95 + 1.475
        k.slab([(-.13, 0), (.13, 0), (.13, 4.7), (-.13, 4.7)], .3, M["dark"], Matrix.Translation((x, 2.55, 0)))
        for z in (1.1, 2.2, 3.3):
            k.slab([(-.17, -.05), (.17, -.05), (.17, .05), (-.17, .05)], .36, M["rust"], Matrix.Translation((x, 2.55, z)))
        k.slab([(-.16, 4.8), (.16, 4.8), (.16, 11), (-.16, 11)], .4, M["dark"], Matrix.Translation((x, 7.6, 0)))
        k.limb([(x, 2.62, 4.86), (x, 2.62, 5.75)], [.03, .03], M["edge"], sides=6, jitter=.02)                        # Geländer
        for j in range(3):                                                                                            # Warnstreifen an der Bühnenkante
            k.slab([(-.22, -.07), (.08, -.07), (.22, .07), (-.08, .07)], .02, M["yel"] if (i * 3 + j) % 2 else M["blk"], Matrix.Translation((x - .98 + j * .98, 2.58, 4.74)))
    for z in (5.3, 5.75):
        k.limb([(L0, 2.62, z), (L1, 2.62, z)], [.028, .028], M["edge"], sides=6, jitter=.0)
    for y, z, q, mm in ((2.3, 4.35, .11, "metal"), (2.15, 4.1, .06, "rust"), (7.7, 10.2, .28, "metal"), (6.9, 9.6, .16, "rust"), (-2.0, 7.6, .20, "dark"), (-3.2, 8.0, .32, "metal")):
        P = [(L0 + (L1 - L0) * i / 24, y, z) for i in range(25)]; k.limb(P, [q] * 25, M[mm], sides=10, jitter=.01, smooth=True)
        for i in range(1, n, 2):
            x = L0 + i * 2.95; k.limb([(x - .06, y, z), (x + .06, y, z)], [q * 1.22] * 2, M["edge"], sides=10, jitter=.02)
    for i in range(1, n, 2):                                                                                          # Deckenträger quer
        x = L0 + i * 2.95; k.slab([(-13, 8.4), (8, 8.4), (8, 8.9), (-13, 8.9)], .34, M["dark"], Matrix.Translation((x, 0, 0)) @ Matrix.Rotation(rad(90), 4, "Z"))
    for x in [L0 + .6 + i * .6 for i in range(int((L1 - L0) / .6) - 1)]:                                              # Streifen am Boden vor den Kammern
        k.slab([(-.20, -.10), (.06, -.10), (.20, .10), (-.06, .10)], .006, M["yel"] if int(round((x - L0) / .6)) % 2 else M["blk"], Matrix.Translation((x, -1.82, .02)) @ Matrix.Rotation(rad(-90), 4, "X"))
    g = K.glow("rohrrot", "#ff2a1c", 6.0); gb = K.glow("rohrblau", "#4f8dff", 3.0)
    for i in range(n):                                                                                                # rote Leuchtröhren unter der Galerie, blaue an der Rückwand
        x = L0 + i * 2.95 + 1.475
        k.limb([(x - .75, 2.36, 4.56), (x + .75, 2.36, 4.56)], [.026, .026], g, sides=6, jitter=0)
        if i % 3 == 1:
            k.limb([(x, 7.9, 5.4), (x, 7.9, 8.6)], [.035, .035], gb, sides=6, jitter=0)
    o = k.build()
    k = K.Kit("leuchten", 5, coll)
    for i in range(0, n, 2):                                                                                          # Warnleuchten auf den Pfeilern
        x = L0 + i * 2.95 + 1.475; k.limb([(x, 2.34, 3.72), (x, 2.34, 3.80)], [.12, .12], M["blk"], sides=12, jitter=0); k.ball((x, 2.34, 3.88), (.09, .09, .12), K.glow("warn", "#ff1c10", 14), seg=14, rg=9, wob=0)
    return o, k.build()


def schild(text, loc, coll, size=.34, mat_=None):
    cu = bpy.data.curves.new("schild", "FONT"); cu.body = text; cu.size = size; cu.align_x = "CENTER"; cu.extrude = .008
    o = C.link(bpy.data.objects.new("schild", cu), coll); o.location = loc; o.rotation_euler = (rad(90), 0, 0)
    cu.materials.append(mat_ or K.mat("stone", "#d8dade", 3, 0, rough=.5, contrast=.6, emit=.25))
    return o


def _kopie(o, loc, coll, rot=0.0):
    c = C.link(o.copy(), coll); c.location = loc; c.rotation_euler = (0, 0, rot); return c


def _anim(datablock, pfad, werte, interp="LINEAR"):
    for f, v in werte:
        setattr(datablock, pfad, v); datablock.keyframe_insert(pfad, frame=f)
    for fc in datablock.animation_data.action.fcurves:
        if fc.data_path == pfad:
            for kp in fc.keyframe_points:
                kp.interpolation = interp


def baue(p, db):
    """komplette Anlage für die geplante Auswahl p (hc/roulette.plan)"""
    env, dyn = C.collection("env"), C.collection("dyn")
    M = _mat(); mod = kammer_modelle(M, env)
    n, st = len(p["reihe"]), p["stopp"]
    L0, L1 = RO.slot_x(-5), RO.slot_x(n + 8)
    halle(L0, L1, M, env)
    r = random.Random(p["reel_seed"])
    S, E, B = RO.STOPP, RO.ENDE, RO.BRUCH

    def stelle(x, y, z, akz, front=False, ziel=False):
        for nm in ("pod", "lampe", "glas", "kegel"):
            o = _kopie(mod[nm], (x, y, z), env)
            if ziel and nm in ("lampe", "kegel"):                  # Deckenlicht der gewählten Kammer fällt aus, nur noch Alarmrot
                for f, h in ((1, False), (S, False), (S + 1, True), (S + 3, True), (S + 4, False), (S + 6, True)):
                    o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
            if ziel and nm == "glas":
                o.name = "zielglas"
                for f, h in ((1, False), (B - 1, False), (B, True)):
                    o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
        o = _kopie(mod["ring" + akz], (x, y, z), env)
        if ziel:
            q = _kopie(mod["ringrot"], (x, y, z), env)
            for ob, a, b in ((o, False, True), (q, True, False)):
                for f, h in ((1, a), (S, a), (S + 1, b)):
                    ob.hide_render = h; ob.keyframe_insert("hide_render", frame=f)
    zeig = {}
    vorn, stehend = [], {}
    for i, key in enumerate(p["reihe"]):
        x = RO.slot_x(i)
        stelle(x, 0, 0, AKZENT[r.randrange(len(AKZENT))], True, i == st)
        m = CR.make(key, (x, 0, SO), env if i != st else dyn, db.get(key)); m.slot = i
        ankunft = next((f for f in range(1, S + 1) if RO.cam_x(p, f) > x - 2.5), S)
        m.life(1, E + 4)
        if i == st:
            m.auftritt(S, .46, E + 4, B); zeig["ziel"] = m
        elif hasattr(m, "stare") and i % 2 == 0:              # reißt den Kopf zur Kamera, wenn sie vorbeikommt
            f = max(4, ankunft + 4)
            if "head" in m.P:
                m.clear_after(f); m.stare(f, -18, 4); m.stare(f + 40, 22, 6)
        m.finish(); vorn.append(m)
        kn = db[key].get("kammer", f"K-{db[key]['nr']:02d}") if key in db else ""
        schild(kn.replace("KAMMER ", "K-") if kn else "", (x, -PR - .125, SO + PH + .02), env, .20)
    bpy.context.scene.frame_set(1); dg = bpy.context.evaluated_depsgraph_get()
    for m in vorn:                                            # Standbild-Geometrie für die hinteren Reihen (gleiche Netze, kein Zusatzspeicher)
        if m.key != "widow" and m.key not in stehend:
            stehend[m.key] = [(o, o.evaluated_get(dg).matrix_world.copy()) for o in m.objs]
            stehend[m.key + "_o"] = Matrix.Translation(m.root.matrix_world.translation)
    # zweite Reihe und Galerie: andere Reihenfolge, anderes Monster als direkt davor
    hint = [k_ for k_ in p["hinten"] if k_ in stehend and k_ != p["monster"]]
    j = 0
    for reihe, y, z, off, schr in (("b", 4.9, 0, .5, 1), ("g", 4.6, 4.86, 0, 1)):
        for i in range(-2, n + 3, schr):
            x = RO.slot_x(i + off); key = hint[(j * 7 + 3) % len(hint)]; j += 1
            stelle(x, y, z, AKZENT[(j * 3) % len(AKZENT)])
            e = bpy.data.objects.new("hinten", None); C.link(e, env); e.location = (x, y, z + SO)
            for f in range(1 - r.randrange(30), E + 40, 34):
                e.rotation_euler = (0, rad(1.2 * (1 if (f // 34) % 2 else -1)), rad(r.uniform(-9, 9))); e.keyframe_insert("rotation_euler", frame=f)
            for o, mw in stehend[key]:
                c = C.link(bpy.data.objects.new("hinten_" + key, o.data), env); c.parent = e; c.matrix_local = stehend[key + "_o"].inverted() @ mw
    # Nebelbahnen: zwischen den Reihen, vor der Galerie und flach über dem Boden
    fa, fb = dunst("dunst_rot", (.30, .055, .045), .55, .55, .0, 3.6), dunst("dunst_blau", (.10, .16, .26), .50, .5, .0, 2.4, -.005)
    fo = dunst("dunst_boden", (.17, .19, .24), .55, .8, -.1, .62, .007); fg = dunst("dunst_oben", (.24, .035, .03), .45, .4, 4.4, 9.5)
    for y, h, mm in ((1.95, 4.4, fa), (3.4, 4.4, fb), (-1.55, .62, fo), (-2.3, .5, fo), (2.45, 9.5, fg)):
        o = _mesh("dunst", [(L0, y, 0 if h < 5 else 4.9), (L1, y, 0 if h < 5 else 4.9), (L1, y, h), (L0, y, h)], [(0, 1, 2, 3)], mm, env)
        o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    licht(p, L0, L1, env)
    zeig["m"] = vorn
    glasbruch(p, dyn)
    return zeig


def licht(p, L0, L1, coll):
    """lange Leuchtbänder statt vieler Einzellampen: gleichmäßig, wenig Rauschen, schnell"""
    S, B, E = RO.STOPP, RO.BRUCH, RO.ENDE
    X, xm, Lg = RO.slot_x(p["stopp"]), (L0 + L1) / 2, L1 - L0
    R.world((.012, .016, .026), 1.0)

    def band(name, y, z, ziel, e, col, br, dim):
        o = R.light(name, "AREA", (xm, y, z), (xm, *ziel), e * Lg, col, 1, coll=coll)
        o.data.shape = "RECTANGLE"
        o.rotation_mode = "QUATERNION"
        d = (Vector((xm, *ziel)) - Vector((xm, y, z))).normalized()
        o.rotation_quaternion = Matrix((Vector((1, 0, 0)), (-d).cross(Vector((1, 0, 0))), -d)).transposed().to_quaternion()
        o.data.size, o.data.size_y = Lg, br
        o.visible_glossy = o.visible_camera = False
        a = e * Lg
        _anim(o.data, "energy", [(1, a), (S, a), (S + 2, a * dim * .6), (S + 5, a * dim * 2.2), (S + 7, a * dim * .6), (B, a * dim * .6), (B + 4, a * dim * .3)])
        return o
    band("key", -4.3, 4.6, (0, 1.45), 46, (.86, .92, 1.0), .8, .07)              # kühles Hauptlicht auf die Monster
    band("fuell", -7.5, 2.6, (0, 1.9), 5, (1.0, .42, .34), 1.6, .30)              # rotes Raumlicht von vorn
    band("rot", -1.6, 7.6, (4.8, 3.0), 60, (1.0, .10, .06), .7, .55)               # rot auf Galerie und Wände
    band("blau", 2.3, 3.4, (0, 1.4), 34, (.30, .52, 1.0), .5, .30)                 # kaltes Gegenlicht
    band("blau2", 7.2, 3.6, (4.9, 1.0), 26, (.28, .50, 1.0), .5, .3)
    band("hint", 3.0, 4.3, (4.9, 1.0), 13, (.9, .6, .55), .4, .3)

    def nur(name, kind, loc, ziel, col, size, werte, spot=None):
        o = R.light(name, kind, loc, ziel, 1, col, size, spot, coll)
        o.visible_glossy = name.startswith("z_ref")
        _anim(o.data, "energy", [(1, 0), (S, 0)] + werte)
        return o
    puls = [(f, 560 * (1 if ((f - S) // 9) % 2 == 0 else .42)) for f in range(S + 3, B, 9)]
    nur("z_rot", "AREA", (X - 2.4, -3.6, 4.6), (X, 0, 1.6), (1, .07, .04), 1.1, [(S + 1, 1500), (S + 2, 420)] + puls + [(B, 1200), (B + 6, 260), (E, 60)])
    nur("z_rot2", "AREA", (X + 2.6, -2.6, .5), (X, -.3, 1.8), (1, .10, .05), .8, [(S + 1, 240), (B, 240), (B + 8, 60)])
    nur("z_ges", "AREA", (X + 2.3, -3.2, 3.3), (X, -.5, 1.9), (1, .86, .76), .45, [(S + 6, 0), (S + 9, 90), (S + 11, 10), (S + 13, 80), (B, 95), (B + 8, 60)])   # Gesicht bleibt lesbar
    nur("z_blau", "AREA", (X + .8, 1.9, 3.0), (X, 0, 1.7), (.3, .55, 1.0), 1.0, [(S + 1, 520), (B, 520), (B + 8, 200)])
    for i, sx in enumerate((-1, 1)):                                             # drehende Warnleuchten
        o = nur(f"z_alarm{i}", "SPOT", (X + sx * 1.475, 2.2, 3.9), (X, -6, 1), (1, .06, .03), .1, [(S + 1, 2600), (E, 2600)], spot=(rad(70), .6))
        o.rotation_mode = "XYZ"
        for f in (S, E):
            o.rotation_euler = (rad(78), 0, rad(180 * i + (f - S) * 13)); o.keyframe_insert("rotation_euler", frame=f)
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def glasbruch(p, coll):
    """Risse beim Schlag, danach fliegen Scherben auf die Kamera zu"""
    X, H, B = RO.slot_x(p["stopp"]), RO.SCHLAG, RO.BRUCH
    r = random.Random(p["reel_seed"] + 5)
    weiss = K.glow("riss", "#ffd9d0", .75)
    P = lambda a, z, o=.006: (X + math.sin(a) * (PR + o), -math.cos(a) * (PR + o), z)                                # noqa: E731
    for t, (ca, cz, gr) in enumerate(((.38, 2.45, .55), (-.40, 2.15, .75), (.05, 1.9, 1.15))):
        k = K.Kit(f"riss{t}", 20 + t, coll)
        for i in range(19):
            w = 2 * math.pi * i / 19 + r.uniform(-.25, .25); L = gr * r.choice((.2, .3, .45, .8)); q, pts = (ca, cz), []
            for s in range(6):
                pts.append(P(*q)); w += r.uniform(-.8, .8); q = (q[0] + math.cos(w) * L / 6 / PR, min(SO + PH - .05, q[1] + math.sin(w) * L / 6))
            k.limb(pts, [.0030, .0026, .0022, .0018, .0012, .0005], weiss, sides=4, jitter=.2)
        for R_ in (.05, .11):
            k.limb([P(ca + math.cos(w) * R_ * gr / PR * r.uniform(.85, 1.15), cz + math.sin(w) * R_ * gr * r.uniform(.85, 1.15)) for w in [i * math.pi / 7 for i in range(15)]], [.0018] * 15, weiss, sides=4, jitter=.2)
        o = k.build(); o.visible_shadow = o.visible_diffuse = False
        an = (H, H + 7, H + 14)[t]
        for f, h in ((1, True), (an - 1, True), (an, False), (B - 1, False), (B, True)):
            o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
    gm = glas("scherbe", (1, .85, .8), .8, .26, .30)
    for i in range(150):
        a, z, s = r.uniform(-1.25, 1.25), r.uniform(SO + .2, SO + PH - .1), r.uniform(.03, .15)
        pts = [(math.cos(w) * s * r.uniform(.5, 1.2), 0, math.sin(w) * s * r.uniform(.5, 1.2)) for w in (0, 1.4, 2.6, 4.4)]
        o = _mesh("scherbe", pts, [(0, 1, 2, 3)], gm, coll, False); o.visible_shadow = o.visible_diffuse = False
        q0 = Vector(P(a, z)); v = Vector((math.sin(a) * r.uniform(1.5, 4), -r.uniform(3.5, 10), r.uniform(-.5, 3))); o.rotation_euler = (0, 0, a)
        for f, h in ((1, True), (B - 1, True), (B, False)):
            o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
        o.keyframe_insert("rotation_euler", frame=B)
        for f in range(B, RO.ENDE + 1, 3):
            t = (f - B) / 30; o.location = q0 + v * t + Vector((0, 0, -4.9 * t * t)); o.location.z = max(.02, o.location.z); o.keyframe_insert("location", frame=f)
        o.rotation_euler = [r.uniform(-9, 9) for _ in range(3)]; o.keyframe_insert("rotation_euler", frame=RO.ENDE)
