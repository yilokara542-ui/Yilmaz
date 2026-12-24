"""Requisiten für MONSTER WORLD Folge 1: Turmuhr, Kapellenportal mit Stahltür 00, Glockenseil, Notfallkiste mit allen 20 Gegenständen,
gedeckter Tisch hinter dem Fenster, reißende und zitternde Fäden, Beinhaltungen der Widow an Wänden und im Sprung."""
import math

import bpy
from mathutils import Matrix, Vector

from . import core as C
from . import craft as K
from . import render as R
from . import village as V
from . import widow as W

FONT = "assets/fonts/Anton-Regular.ttf"
TX = V.street_x(33)                                      # Mitte des Kapellenturms
rz = lambda a: Matrix.Rotation(a, 4, "Z")  # noqa: E731


def lin(o, *pfade):
    """gleichmäßige Bewegung statt weicher"""
    for fc in o.animation_data.action.fcurves:
        if not pfade or fc.data_path in pfade:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def text(name, s, M, size, mat, coll, extr=.006):
    import os
    cu = bpy.data.curves.new(name, "FONT")
    cu.body, cu.size, cu.align_x, cu.align_y, cu.extrude = s, size, "CENTER", "CENTER", extr
    cu.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", FONT), check_existing=True)
    o = bpy.data.objects.new(name, cu); o.data.materials.append(mat); C.link(o, coll)
    o.matrix_world = M @ Matrix.Rotation(math.pi / 2, 4, "X")
    return o


# ------------------------------------------------------------------ Uhr
def uhr(name, M, r, coll, dyn=None, sekunde=0.0):
    """Zifferblatt in der XZ-Ebene, Blick nach -Y, steht auf 03:17.  Rückgabe: Sekundenzeiger (rotation_euler.y = Winkel)"""
    k = K.Kit(name, 11, coll)
    rim, face, ink = K.mat("wood", "wood_dark", 1.4, .8), K.mat("stone", "#d9c79c", 1.4, .5, var=0, emit=.34), K.mat("felt", "#15100f", 4, .1, var=0, contrast=.3)
    ring = lambda q, y: [(math.cos(a) * q, y, math.sin(a) * q) for a in [2 * math.pi * i / 40 for i in range(40)]]  # noqa: E731
    k.rings([ring(r * 1.16, 0), ring(r * 1.18, -.09), ring(r * 1.04, -.12), ring(r * .99, -.05)], rim, cap=False)
    k.piece([(0, -.045, 0)] + ring(r * 1.02, -.045), [(0, 1 + i, 1 + (i + 1) % 40) for i in range(40)], face, var=.5)
    for i in range(60):
        a = 2 * math.pi * i / 60; d = Vector((math.sin(a), 0, math.cos(a))); g = i % 5 == 0
        k.plank(d * r * (.72 if g else .86) + Vector((0, -.055, 0)), d * r * .93 + Vector((0, -.055, 0)), r * (.075 if g else .018), .012, ink, up=(0, -1, 0), rough=0, seg=1)
    for a, L, w, y in ((math.radians(98.5), .52, .085, -.072), (math.radians(102), .80, .055, -.086)):
        d = Vector((math.sin(a), 0, math.cos(a)))
        k.plank(d * -r * .14 + Vector((0, y, 0)), d * r * L + Vector((0, y, 0)), r * w, .014, ink, up=(0, -1, 0), rough=0, seg=1)
    k.build().matrix_world = M
    k = K.Kit(name + "sek", 12, dyn or coll)
    red = K.mat("felt", "#c21d24", 4, .1, var=0, emit=.5)
    k.plank((0, -.100, -r * .22), (0, -.100, r * .86), r * .032, .012, red, up=(0, -1, 0), rough=0, seg=1)
    k.ball((0, -.105, 0), (r * .05, .02, r * .05), red, seg=12, rg=8, wob=0)
    o = k.build(); o.matrix_world = M; o.rotation_euler.y += math.radians(sekunde * 6)
    return o


def turmuhr(coll, dyn=None, sekunde=0.0):        # Staffelregel: Folge 1 beginnt bei Sekunde 0 und endet bei Sekunde 3
    return uhr("turmuhr", Matrix.Translation((TX, 30.18, 4.80)), .74, coll, dyn, sekunde)


# ------------------------------------------------------------------ Portal mit Kammer 00
PY, PB, PH = 29.05, 1.12, 2.75                            # Vorderkante, halbe Breite, Höhe der Öffnung
PZ = V.ground_z(TX, PY)


def portal(coll, dyn, offen=None, rot=0.0, beule=()):
    """Steinbogen vor dem Turm, zwei Torflügel, dahinter die Laborstahltür.  offen=[(Bild, Grad)], rot = Lichtstärke, beule = Bilder der Schläge"""
    k = K.Kit("portal", 21, coll)
    st, w, d = K.mat("stone", "stone", 1.5, 1.0, var=.25, moss=.35), K.mat("wood", "shingle", 1.6, 1.0, var=.3, moss=.4), K.mat("wood", "wood_dark", 1.2, 1.0, var=.2)
    for s in (-1, 1):
        for i in range(8):
            z = PZ + .17 + i * .345
            for y in (PY + .16, PY + .55, PY + .95):
                k.rock((TX + s * (PB + .24), y, z), (.27, .23, .185), st, 9)
    for i in range(9):                                       # Bogensteine
        a = math.pi * (i + .5) / 9
        k.rock((TX - math.cos(a) * (PB + .24), PY + .16, PZ + PH + math.sin(a) * .42), (.25, .25, .21), st, 9)
    for s in (-1, 1):
        for j in range(4):
            for i in range(4):
                a = Vector((TX + s * (.0 + j * .42), PY - .18 + i * .36, PZ + PH + 1.02 - j * .26)); b = a + Vector((s * .56, 0, -.34))
                k.plank(a, b, .35, .045, w, up=(s * .5, 0, .85), rough=1.4, seg=2)
    k.plank((TX - PB, PY + .2, PZ + PH + .05), (TX + PB, PY + .2, PZ + PH + .06), .5, .3, d, up=(0, 0, 1))
    k.plank((TX - PB - .3, PY - .05, PZ - .04), (TX + PB + .3, PY - .05, PZ - .02), .9, .16, st, up=(0, 0, 1))
    k.build()
    # Torflügel mit Scharnier außen
    fl = []
    for s in (-1, 1):
        k = K.Kit(f"tor{'L' if s < 0 else 'R'}", 23 + s, dyn)
        for i in range(5):
            x = -s * (PB / 5) * (i + .5)
            k.plank((x, 0, .04), (x, 0, PH - .03 - .02 * (i % 2)), PB / 5 * .97, .08, K.mat("wood", "wood_warm", 1.2, 1.0, var=.22), up=(0, -1, 0))
        for z in (.45, 1.4, 2.35):
            k.plank((0, -.06, z), (-s * PB * .96, -.06, z), .17, .05, d, up=(0, -1, 0))
        ir = K.mat("stone", "#2d2a2b", 4, .5, rough=.7, spec=.3)
        k.limb([(-s * (PB - .16) + math.cos(q) * .09, -.13, 1.25 + math.sin(q) * .09) for q in [j * .63 for j in range(11)]], [.016] * 11, ir, sides=5)
        o = k.build(); o.location = (TX + s * PB, PY + .16, PZ); fl.append((s, o))
        for f, g in offen or [(1, 0)]:
            o.rotation_euler.z = math.radians(-s * g); o.keyframe_insert("rotation_euler", frame=f)      # nach innen wäre kein Platz: sie werden von innen aufgestoßen
    # Laborstahl
    k = K.Kit("stahltuer", 25, dyn if beule else coll)
    m, m2, gelb = K.mat("stone", "#5b6672", 1.0, .25, var=.06, rough=.45, spec=.6), K.mat("stone", "#39424c", 1.2, .3, var=.06, rough=.5, spec=.5), K.mat("felt", "#c99a2a", 4, .2, var=.05)
    y = PY + .88
    nx, nz = 26, 44
    vs = [(-PB + 2 * PB * i / nx, 0, (PH - .02) * j / nz) for j in range(nz + 1) for i in range(nx + 1)]
    k.piece(vs, [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)], m, smooth=True, var=.5)
    o = k.build(); o.location = (TX, y, PZ)
    if beule:                                                # drei Schläge von innen: jede Beule bleibt
        o.shape_key_add(name="Basis")
        for n, (f, cx, cz, q, t) in enumerate(beule):
            sk = o.shape_key_add(name=f"b{n}")
            for i, p in enumerate(vs):
                e = math.hypot(p[0] - cx, p[2] - cz) / q
                sk.data[i].co = Vector(p) + Vector((0, -t * math.exp(-e * e * 1.6), 0))
            for ff, v in ((1, 0), (f - 1, 0), (f + 1, 1.25), (f + 4, .92), (f + 7, 1)):
                sk.value = v; sk.keyframe_insert("value", frame=ff)
    k = K.Kit("stahlrahmen", 26, coll)
    for a, b in (((-PB, 0, 0), (-PB, 0, PH)), ((PB, 0, 0), (PB, 0, PH)), ((-PB, 0, PH - .08), (PB, 0, PH - .08)), ((-PB, 0, .08), (PB, 0, .08))):
        k.plank(Vector(a) + Vector((TX, y - .05, PZ)), Vector(b) + Vector((TX, y - .05, PZ)), .2, .12, m2, up=(0, -1, 0), rough=.1, seg=1)
    for i in range(9):                                       # Warnstreifen oben
        x = -PB + .16 + i * .24
        k.plank((TX + x, y - .13, PZ + PH - .16), (TX + x + .10, y - .13, PZ + PH - .02), .08, .01, gelb, up=(0, -1, 0), rough=0, seg=1)
    for sx in (-1, 1):
        for i in range(7):
            k.ball((TX + sx * (PB - .0), y - .125, PZ + .3 + i * .36), .022, m, seg=8, rg=6)
    k.limb([(TX + math.cos(q) * .2, y - .16, PZ + .92 + math.sin(q) * .2) for q in [j * .42 for j in range(16)]], [.02] * 16, m2, sides=6, jitter=.02)
    for q in (0, 2.09, 4.19):
        k.stick((TX, y - .16, PZ + .92), (TX + math.cos(q) * .2, y - .16, PZ + .92 + math.sin(q) * .2), .014, m2)
    k.build()
    weiss = K.mat("felt", "#e9e4d8", 4, .1, var=0, emit=.55)
    text("null", "00", Matrix.Translation((TX, y - .10, PZ + 1.72)), .92, weiss, dyn if beule else coll)
    text("kammer", "KAMMER", Matrix.Translation((TX, y - .10, PZ + 2.26)), .21, weiss, dyn if beule else coll)
    lamp = K.glow("alarm00", "#ff2a1c", 4.0 if rot else .05)
    k = K.Kit("alarmlampe", 27, coll); k.ball((TX, y - .2, PZ + PH - .28), (.09, .07, .06), lamp, wob=0); k.build()
    if rot:
        R.light("rot00", "AREA", (TX, y - .32, PZ + PH - .30), (TX, PY - 2.6, PZ), rot, (1, .10, .06), .8, coll=coll)
        R.light("rot00b", "AREA", (TX, PY - .15, PZ + 2.5), (TX, y, PZ + 1.2), rot * .22, (1, .22, .15), .7, coll=coll)
    return fl


def glockenseil(coll, dyn, zug=()):
    """Balken am Turm, Seil bis in Griffhöhe; zug = Bilder, in denen es nach unten gerissen wird"""
    x, y = TX - 1.95, 29.3
    k = K.Kit("seilbalken", 31, coll)
    k.plank((TX - .5, 30.5, 6.55), (x - .2, y - .05, 6.6), .16, .16, K.mat("wood", "wood_dark", 1.2, 1.0), up=(0, 0, 1)); k.build()
    k = K.Kit("seil", 32, dyn); m = K.mat("felt", "#a08a62", 5, .5, var=.2)
    k.limb([(math.sin(i * 1.1) * .012, 0, -i * .22) for i in range(-1, 25)], [.021] * 26, m, sides=6, jitter=.12)
    k.ball((0, 0, -5.28), (.05, .05, .08), m)
    o = k.build(); o.location = (x, y, 6.55)
    for f in zug or ():
        for ff, dz in ((f - 6, 0), (f, -.30), (f + 9, .06), (f + 18, 0)):
            o.location.z = 6.55 + dz; o.keyframe_insert("location", frame=ff)
    return Vector((x, y, 1.55)), o


# ------------------------------------------------------------------ Fäden
class Faden:
    """Spinnfaden von a nach b: zittert, reißt in der Mitte und schnellt zurück; läuft über Formschlüssel"""
    def __init__(self, a, b, sag=.10, r=.0075, coll=None, name="faden", glanz=.34):
        a, b = Vector(a), Vector(b); L = (b - a).length; n = 9; self.a, self.b, self.sag = a, b, sag
        self.c = c = lambda t: a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t)))  # noqa: E731
        k = K.Kit(name, int(L * 1000) % 997, coll); m = K.mat("felt", "silk", 4, .3, var=.1, emit=glanz); T = []
        for h in (0, 1):
            ts = [(i / n * .5) + .5 * h for i in range(n + 1)]
            k.limb([c(t) for t in ts], [r * k.r.uniform(.8, 1.25) for _ in ts], m, sides=5, jitter=.1); T += [(h, t) for t in ts for _ in range(5)]
        while len(T) < len(k.v):                                # Deckelpunkte, falls vorhanden
            q = Vector(k.v[len(T)]); t = max(0, min(1, (q - a).dot(b - a) / L ** 2)); T.append((int(t > .5), t))
        self.o = o = k.build(); o.shape_key_add(name="Basis"); quer = (b - a).cross(Vector((0, 0, 1))).normalized() + Vector((0, 0, .6))
        v, ri = o.shape_key_add(name="v"), o.shape_key_add(name="riss"); v.slider_min = -3
        for i, (h, t) in enumerate(T):
            p = Vector(k.v[i]); v.data[i].co = p + quer * math.sin(math.pi * t) * .1
            s = (t if h == 0 else 1 - t) * 2; an, ri_ = (a, b - a) if h == 0 else (b, a - b)
            ziel = an + ri_.normalized() * (.16 * math.sin(s * 5)) + Vector((0, 0, -s * L * .30)) + quer * .08 * math.sin(s * 9 + h)
            ri.data[i].co = ziel + (p - c(t)) * .8
        self.v, self.ri = v, ri

    def zittern(self, f, dur=24, amp=1.0, per=3):
        i, x = 0, f
        self.v.value = 0; self.v.keyframe_insert("value", frame=f - 1)
        while x <= f + dur:
            self.v.value = amp * (1 - (x - f) / dur) * (1 if i % 2 == 0 else -1); self.v.keyframe_insert("value", frame=x); x += per; i += 1
        self.v.value = 0; self.v.keyframe_insert("value", frame=f + dur + per)
        return self

    def reissen(self, f):
        self.zittern(f - 8, 8, .5, 2)
        for ff, v in ((f - 1, 0), (f + 2, .55), (f + 5, 1.0), (f + 10, .88), (f + 16, 1)):
            self.ri.value = v; self.ri.keyframe_insert("value", frame=ff)
        return self

    def spannen(self, f, dur=7):
        """erscheint: schießt von a nach b"""
        self.ri.value = 1; self.ri.keyframe_insert("value", frame=1); self.ri.keyframe_insert("value", frame=f); self.ri.value = 0; self.ri.keyframe_insert("value", frame=f + dur)
        self.o.scale = (0, 0, 0); self.o.keyframe_insert("scale", frame=max(0, f - 1)); self.o.scale = (1, 1, 1); self.o.keyframe_insert("scale", frame=f)
        for fc in self.o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
        return self.zittern(f + dur, 14, .8)


def impuls(faeden, f, je=11, coll=None):
    """Zittern läuft sichtbar als heller Punkt von Faden zu Faden; gibt das Ankunftsbild zurück"""
    k = K.Kit("impuls", 5, coll); k.ball((0, 0, 0), (.045, .045, .045), K.glow("impuls", "#ffe7b0", 9), seg=12, rg=8, wob=0); o = k.build()
    o.scale = (0, 0, 0); o.keyframe_insert("scale", frame=f - 1); o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=f)
    for q in faeden:
        q.zittern(f, je + 16, 1.0)
        for i in range(5):
            o.location = q.c(i / 4); o.keyframe_insert("location", frame=f + je * i / 4)
        f += je
    o.keyframe_insert("scale", frame=f); o.scale = (0, 0, 0); o.keyframe_insert("scale", frame=f + 2); lin(o, "location")
    return round(f)


# ------------------------------------------------------------------ Widow an der Wand / im Sprung
class Weberin(W.CraftWidow):
    """zusätzliche Beinhaltungen: „wand“ (klettert, Füße in der Körperebene), „sprung“ (Vorderbeine gestreckt)"""
    _f, takt = 0, 11

    def _matrix(self, f):
        self._f = f
        return super()._matrix(f)

    def _mode_at(self, f):
        m = super()._mode_at(f)
        return "hang" if m in ("wand", "sprung") else m

    def _local(self, k, mode):
        m = super()._mode_at(self._f); r = self.rest[k]; i = int(k[1])
        if m == "wand":
            ph = ((self._f / self.takt) + i * .25 + (.5 if k[0] == "R" else 0)) % 1
            hub = math.sin(math.pi * min(1, ph / .3)) * .22 if ph < .3 else 0
            y = (-.22 + .44 * ph / .3) * -1 if ph < .3 else (-.22 + .44 * (ph - .3) / .7)
            return Vector((r["tip"].x * .66, r["tip"].y * .72 + y * self.gang, hub))
        if m == "sprung":
            v = (1.15, .95, .9, 1.05)[i]; d = r["d"]
            return r["att"] + Vector((d.x * v * .82, d.y * v, 0)) + Vector((0, (-.42, -.2, .1, .3)[i], (.12, -.30, -.42, -.30)[i]))
        return super()._local(k, mode)

    gang = 1.0


# ------------------------------------------------------------------ 20 Gegenstände, einfach und eindeutig erkennbar (je etwa 0,2 m)
def gegenstand(key, coll, name=None):
    k = K.Kit(name or "it_" + key, 60, coll)
    ei, me, ho, gl, sc = K.mat("stone", "#4d525a", 3, .4, rough=.5, spec=.5), K.mat("stone", "#a98444", 3, .4, rough=.45, spec=.5), K.mat("wood", "wood_dark", 2, .8), K.mat("stone", "#93b4c4", 2, .1, var=0, emit=.25), K.mat("felt", "#141216", 4, .2, var=0)
    lp = lambda r, y=0, z=0, x=0, n=18: [(x + math.cos(a) * r, y, z + math.sin(a) * r) for a in [2 * math.pi * i / n for i in range(n + 1)]]  # noqa: E731
    li = lambda c, s=2.5: K.glow("gl" + c, c, s)  # noqa: E731
    if key == "hourglass":
        for z in (-.105, .105):
            k.limb([(0, 0, z - .012), (0, 0, z + .012)], [.078, .078], ho, sides=16, jitter=.02); k.limb([(0, 0, z * .86 - .005), (0, 0, z * .86 + .005)], [.068, .068], me, sides=16, jitter=0)
        for i in range(3):
            a = 2.09 * i + .5; k.stick((math.cos(a) * .064, math.sin(a) * .064, -.1), (math.cos(a) * .064, math.sin(a) * .064, .1), .007, ho)
        gold = li("#ffb63a", 3.2)
        k.limb([(0, 0, .005), (0, 0, .05), (0, 0, .062)], [.004, .040, .036], gold, sides=14, jitter=0); k.limb([(0, 0, -.088), (0, 0, -.06), (0, 0, -.03)], [.050, .036, .004], gold, sides=14, jitter=0)
        for s in (1, -1):
            for i in range(6):                                 # Glasrippen: Umriss ohne teures Glas
                a = i * 1.047; c, d = math.cos(a), math.sin(a)
                k.limb([(c * q, d * q, s * z) for q, z in ((.007, .004), (.034, .028), (.050, .058), (.050, .088))], [.0022] * 4, gl, sides=4, jitter=0)
    elif key == "flashlight":
        k.limb([(-.12, 0, 0), (.04, 0, 0)], [.03, .03], ei, sides=10); k.limb([(.04, 0, 0), (.10, 0, 0)], [.03, .052], ei, sides=12); k.ball((.103, 0, 0), (.01, .046, .046), li("#fff0b0"), wob=0)
    elif key == "amulet":
        k.limb([(math.sin(t) * .09, 0, .06 + math.cos(t) * .07) for t in [i * .4 for i in range(17)]], [.005] * 17, me, sides=4); k.ball((0, -.01, -.05), (.045, .02, .055), li("#b04cff", 1.6))
    elif key == "mirror":
        k.limb(lp(.085, 0, .03), [.014] * 19, me); k.ball((0, 0, .03), (.078, .008, .078), gl, wob=0); k.limb([(0, 0, -.05), (0, 0, -.14)], [.014, .018], me)
    elif key == "radio":
        k.plank((-.11, 0, 0), (.11, 0, 0), .13, .06, ho, up=(0, -1, 0)); k.ball((-.05, -.035, 0), (.042, .01, .042), sc, wob=0); k.ball((.05, -.035, .02), (.02, .01, .02), li("#ff8a3a")); k.stick((.09, 0, .06), (.13, 0, .19), .004, ei)
    elif key == "energy_crystal":
        for x, h, q in ((0, .24, .036), (-.045, .15, .026), (.045, .17, .026)):
            k.limb([(x, 0, -.10), (x * 1.2, 0, -.1 + h * .7), (x * 1.4, 0, -.1 + h)], [q * .8, q, .002], li("#48c8ff", 1.8), sides=6, jitter=.05)
    elif key == "old_key":
        k.limb(lp(.045, 0, .085), [.011] * 19, me); k.limb([(0, 0, .04), (0, 0, -.12)], [.011, .011], me); k.plank((0, 0, -.10), (.05, 0, -.10), .025, .012, me, up=(0, -1, 0)); k.plank((0, 0, -.065), (.038, 0, -.065), .02, .012, me, up=(0, -1, 0))
    elif key == "energy_drink":
        k.limb([(0, 0, -.10), (0, 0, -.09), (0, 0, .085), (0, 0, .10)], [.04, .048, .048, .038], K.mat("stone", "#b01f2c", 3, .1, rough=.4, spec=.6), sides=16, jitter=0); k.plank((0, -.049, -.05), (0, -.049, .05), .03, .004, li("#e6ff5a", 1.2), up=(0, -1, 0))
    elif key in ("compass", "stopwatch", "rewind_watch"):
        k.ball((0, 0, 0), (.09, .025, .09), me if key != "stopwatch" else ei, wob=0); k.ball((0, -.018, 0), (.074, .012, .074), K.mat("felt", "#e4dcc6", 3, .1, var=0), wob=0)
        a = dict(compass=.6, stopwatch=0, rewind_watch=-1.2)[key]; k.stick((0, -.034, 0), (math.sin(a) * .06, -.034, math.cos(a) * .06), .005, K.mat("felt", "#c21d24", 4, .1, var=0)); k.stick((0, -.034, 0), (-math.sin(a) * .045, -.034, -math.cos(a) * .045), .005, sc)
        if key != "compass":
            k.limb([(0, 0, .09), (0, 0, .12)], [.014, .017], ei)
    elif key == "ghost_lantern":
        V.lantern(k, (0, 0, -.02), ei, True, .8); k.ball((0, 0, -.02), (.05, .05, .07), li("#7dffc8", 2.2))
    elif key == "polaroid":
        k.plank((0, 0, -.09), (0, 0, .09), .16, .012, K.mat("felt", "#e9e4d8", 3, .1, var=0), up=(0, -1, 0)); k.plank((0, -.009, -.04), (0, -.009, .075), .125, .004, sc, up=(0, -1, 0)); k.ball((0, -.013, .01), (.02, .003, .035), gl)
    elif key == "silver_bell":
        k.limb([(0, 0, .07), (0, 0, .05), (0, 0, -.02), (0, 0, -.06)], [.02, .045, .055, .085], K.mat("stone", "#b9c0c8", 3, .2, rough=.35, spec=.7), sides=16, jitter=0); k.limb([(0, 0, .07), (0, 0, .14)], [.012, .016], ho); k.ball((0, 0, -.07), .02, ei)
    elif key == "blood_crystal":
        k.limb([(0, 0, -.12), (0, 0, .03), (0, 0, .13)], [.004, .055, .004], li("#ff2430", 1.6), sides=6, jitter=.06)
    elif key == "music_box":
        k.plank((-.1, 0, -.04), (.1, 0, -.04), .09, .11, ho, up=(0, -1, 0)); k.plank((-.1, .06, .05), (.1, .06, .05), .1, .012, ho, up=(0, -1, .3)); k.limb([(0, 0, .0), (0, 0, .06), (0, 0, .09)], [.03, .01, .014], K.mat("felt", "#e6b8c4", 4, .1)); k.stick((.1, 0, -.04), (.15, 0, -.04), .006, me)
    elif key == "scanner":
        k.plank((0, 0, -.12), (0, 0, .10), .10, .035, ei, up=(0, -1, 0), rough=.1); k.plank((0, -.02, -.01), (0, -.02, .085), .078, .006, li("#4dff8a", 1.3), up=(0, -1, 0), rough=0); k.stick((.03, 0, .1), (.03, 0, .16), .006, sc)
    elif key == "seer_orb":
        k.ball((0, 0, .02), (.08, .08, .08), li("#a06bff", 1.3), wob=0); k.limb([(0, 0, -.11), (0, 0, -.06)], [.07, .045], me, sides=10)
    elif key == "security_lock":
        k.limb([(math.cos(a) * .045, 0, .03 + math.sin(a) * .06) for a in [i * math.pi / 8 for i in range(9)]], [.012] * 9, ei); k.plank((0, 0, -.10), (0, 0, .035), .13, .05, me, up=(0, -1, 0), rough=.1); k.ball((0, -.03, -.03), (.014, .008, .02), sc)
    elif key == "shadow_feather":
        k.slab([(0, -.13), (.03, -.04), (.04, .05), (.012, .14), (-.03, .06), (-.03, -.03)], .008, sc); k.stick((0, -.007, -.15), (.005, -.007, .12), .004, ei)
    return k.build()


ITEMS = "flashlight amulet mirror radio energy_crystal old_key energy_drink compass stopwatch ghost_lantern polaroid silver_bell blood_crystal music_box scanner seer_orb security_lock shadow_feather rewind_watch hourglass".split()


def kiste(M, coll, licht=True):
    """Notfallkiste des Labors: Stahlgehäuse mit Sichtfenster (.34 x .34) und grünem Innenlicht.  Fenster in der XZ-Ebene, Blick nach -Y"""
    k = K.Kit("kiste", 41, coll)
    st, st2, gelb, dk = K.mat("stone", "#55616b", 1.6, .4, var=.08, rough=.5, spec=.5), K.mat("stone", "#38414a", 2, .4, var=.08, rough=.5, spec=.5), K.mat("felt", "#c99a2a", 4, .3, var=.1), K.mat("felt", "#0d1412", 3, .1, var=0)
    B, H = .30, .36
    for s in (-1, 1):
        k.plank((s * (B - .05), 0, -H), (s * (B - .05), 0, H), .11, .30, st, up=(0, -1, 0), rough=.15, seg=1)
        k.plank((-B, 0, s * (H - .075)), (B, 0, s * (H - .075)), .17, .30, st, up=(0, -1, 0), rough=.15, seg=1)
        k.limb([(s * B * .98, -.16, -.22), (s * B * 1.15, -.16, -.12), (s * B * 1.15, -.16, .12), (s * B * .98, -.16, .22)], [.014] * 4, st2, sides=6)
        k.plank((s * .185, -.155, -.20), (s * .185, -.155, .20), .035, .02, st2, up=(0, -1, 0), rough=0, seg=1)
        k.plank((-.20, -.155, s * .195), (.20, -.155, s * .195), .035, .02, st2, up=(0, -1, 0), rough=0, seg=1)
    k.plank((0, .13, -H), (0, .13, H), 2 * B, .03, dk, up=(0, -1, 0), rough=0, seg=1)
    for i in range(10):
        k.plank((-B + .03 + i * .06, -.156, -H + .025), (-B + .06 + i * .06, -.156, -H + .085), .026, .006, gelb, up=(0, -1, 0), rough=0, seg=1)
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.ball((sx * (B - .035), -.155, sz * (H - .035)), .014, st2, seg=8, rg=6)
    k.build().matrix_world = M
    text("kist", "NOTFALL", M @ Matrix.Translation((0, -.158, H - .075)), .10, K.mat("felt", "#e9e4d8", 4, .1, var=0, emit=.4), coll, .002)
    if licht:
        R.light("kistenlicht", "AREA", M @ Vector((0, -.02, .16)), M @ Vector((0, .05, -.3)), 1.6, (.45, 1, .62), .22, coll=coll)
        R.light("kistenlicht2", "AREA", M @ Vector((0, -.12, -.16)), M @ Vector((0, .1, .1)), .9, (.8, 1, .85), .2, coll=coll)


# ------------------------------------------------------------------ Stube hinter dem Fenster
def stube(coll, dyn, X=0.0):
    """Blick durchs Fenster: gedeckter Tisch, dampfender Tee, Wanduhr 03:17, niemand da.  Fenster bei y = 0, Kamera davor (-Y)"""
    k = K.Kit("stube", 51, coll)
    w, d, wa, t = K.mat("wood", "wood", 1.1, 1.0, var=.24), K.mat("wood", "wood_dark", 1.2, 1.0, var=.2), K.mat("wood", "wood_warm", 1.1, .9, var=.2), K.mat("weave", "#8d8064", 2.2, .8, var=.05)
    por, tee = K.mat("stone", "#d8d2c4", 2, .1, var=.03, rough=.4, spec=.4), K.mat("felt", "#5a2f12", 3, 0, var=0)
    for i in range(13):                                      # Außenwand mit Öffnung
        z = .1 + i * .23
        for a, b in (((-2.4, -.78), (.78, 2.4)) if .95 < z < 2.15 else ((-2.4, 2.4),)):
            k.plank((X + a, 0, z), (X + b, 0, z), .235, .11, w, up=(0, -1, 0))
    for i in range(14):
        k.plank((X - 1.95 + i * .3, 2.9, 0), (X - 1.95 + i * .3, 2.9, 2.7), .29, .06, wa, up=(0, -1, 0))
    k.piece([(X - 2.2, 3.0, -.2), (X + 2.2, 3.0, -.2), (X + 2.2, 3.0, 2.9), (X - 2.2, 3.0, 2.9)], [(0, 1, 2, 3)], K.mat('felt', '#0b0807', 3, 0, var=0))
    for s in (-1, 1):
        for i in range(12):
            k.plank((X + s * 1.9, .1, .1 + i * .23), (X + s * 1.9, 2.9, .1 + i * .23), .235, .06, wa, up=(-s, 0, 0))
    for i in range(12):
        k.plank((X - 1.9, .1 + i * .25, 0), (X + 1.9, .1 + i * .25, 0), .245, .05, d, up=(0, 0, 1)); k.plank((X - 1.9, .1 + i * .25, 2.65), (X + 1.9, .1 + i * .25, 2.65), .245, .05, d, up=(0, 0, 1))
    for a, b, q in (((-.8, 0, .92), (-.8, 0, 2.2), .14), ((.8, 0, .92), (.8, 0, 2.2), .14), ((-.92, 0, 2.2), (.92, 0, 2.2), .15), ((-.98, -.05, .92), (.98, -.05, .92), .16), ((-.30, .01, .92), (-.30, .01, 2.2), .05), ((.36, .01, .92), (.36, .01, 2.2), .05), ((-.8, .01, 1.62), (.8, .01, 1.62), .045)):
        k.plank(Vector(a) + Vector((X, -.06, 0)), Vector(b) + Vector((X, -.06, 0)), q, .09, d, up=(0, -1, 0), seg=2)
    tz = 1.02
    k.plank((X - .85, 1.35, tz), (X + .85, 1.35, tz + .005), .95, .06, wa, up=(0, 0, 1)); k.plank((X - .55, 1.35, tz + .036), (X + .55, 1.35, tz + .036), .80, .012, t, up=(0, 0, 1))
    for sx in (-1, 1):
        k.plank((X + sx * .75, 1.35, 0), (X + sx * .75, 1.35, tz), .12, .12, d)
    for x, y in ((-.42, 1.15), (.40, 1.2), (.05, 1.62)):       # drei Teller mit Besteck, drei leere Stühle
        k.limb([(X + x, y, tz + .045), (X + x, y, tz + .052), (X + x, y, tz + .068)], [.07, .10, .125], por, sides=20, jitter=0); k.plank((X + x + .16, y - .08, tz + .05), (X + x + .16, y + .08, tz + .05), .016, .006, K.mat("stone", "#8f959b", 3, .1, rough=.4, spec=.6), up=(0, 0, 1))
    for x, y in ((-.98, 1.5), (.98, 1.55), (.1, 2.12)):
        for q in (-.17, .17):
            k.plank((X + x + q, y, .3), (X + x + q, y, 1.62), .06, .05, d)
        for z in (1.25, 1.42, 1.57):
            k.plank((X + x - .2, y, z), (X + x + .2, y, z), .09, .03, wa, up=(0, -1, 0))
    c = Vector((X - .06, 1.12, tz + .045))                    # Tasse
    k.limb([c, c + Vector((0, 0, .015)), c + Vector((0, 0, .13))], [.045, .062, .078], por, sides=18, jitter=0); k.ball(c + Vector((0, 0, .131)), (.066, .066, .004), tee, wob=0)
    k.limb([c + Vector((.07 + math.sin(q) * .042, 0, .068 + math.cos(q) * .04)) for q in [i * .39 for i in range(9)]], [.009] * 9, por, sides=6, jitter=0)
    p = Vector((X + .23, 1.42, tz + .04)); k.limb([p, p + Vector((0, 0, .15))], [.026, .024], K.mat("felt", "#e2d5b2", 3, .2), sides=10); k.limb([p + Vector((0, 0, .16)), p + Vector((0, 0, .185)), p + Vector((0, 0, .225))], [.009, .014, .002], K.glow("kerze", "#ffb14a", 9), sides=8)
    k.build()
    R.light("kerzenlicht", "POINT", p + Vector((0, -.02, .28)), (0, 0, 0), 26, (1, .58, .26), .07, coll=coll)
    R.light("stubenlicht", "AREA", (X, 1.4, 2.5), (X, 1.6, 0), 34, (1, .66, .36), 1.3, coll=coll)
    uhr("wanduhr", Matrix.Translation((X + .12, 2.86, 2.16)), .25, coll, coll, 0)
    dampf = []
    for i in range(3):                                        # Dampf: weiche helle Bänder über der Tasse
        k = K.Kit(f"dampf{i}", 70 + i, dyn); mt = K.mat("felt", "#cfc6b8", 3, 0, var=0, emit=.12)
        k.limb([(math.sin(j * .9 + i * 2) * .018, 0, j * .035) for j in range(9)], [.0008 + .0028 * math.sin(math.pi * j / 8) for j in range(9)], mt, sides=6, smooth=True, jitter=0)
        o = k.build(); o.location = c + Vector((-.03 + .03 * i, 0, .15)); dampf.append(o)
    return dampf


def bein(name, dyn):
    """ein einzelnes Widow-Bein in Originalgröße (für Bilder, in denen sie über der Kamera steht): Fußspitze im Nullpunkt"""
    k = K.Kit(name, 81, dyn); leg, thr = K.mat("bark", "leg", 1.7, 1.0, var=.16, contrast=1.1), K.mat("felt", "thread", 5, 0, var=.15)
    k.limb([(0, 0, 0), (.02, 0, .35), (.05, 0, .9), (.10, 0, 1.35)], [.012, .045, .07, .085], leg, sides=6, jitter=.11); k.limb([(.08, 0, 1.3), (.42, 0, 1.75), (.95, 0, 2.3), (1.5, 0, 2.7)], [.095, .10, .11, .12], leg, sides=6, jitter=.11)
    k.limb([(.09 + math.cos(q * .75) * .10, math.sin(q * .75) * .10, 1.24 + q * .009) for q in range(22)], [.010] * 22, thr, sides=4, jitter=.12)
    return k.build()
