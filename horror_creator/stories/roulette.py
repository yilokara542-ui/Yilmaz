"""MONSTER ROULETTE als Einstellung für scripts/render_shots.py.  Aufruf normalerweise über scripts/roulette.py.
Welche Folge: Umgebungsvariable ROULETTE=<serie>:<folge> (Vorgabe k3d:1), Auswahl aus der gespeicherten Ziehung."""
import os

import cv2
import numpy as np

from hc import roulette as RO

SERIE, FOLGE = os.environ.get("ROULETTE", "k3d:1").split(":")
AUSWAHL = RO.plan(SERIE, int(FOLGE))
if os.environ.get("ROULETTE_ZIEL"):                       # nur für Tests: anderes Ziel zeigen, ohne die Ziehung anzufassen
    AUSWAHL = RO.plan("test", 0, rec=dict(monster=os.environ["ROULETTE_ZIEL"], reel_seed=int(os.environ.get("ROULETTE_SEED", 7))))
    SERIE, FOLGE = "test", AUSWAHL["monster"]
ID = f"roulette/{SERIE}_e{FOLGE}"
S, H, B, E = RO.STOPP, RO.SCHLAG, RO.BRUCH, RO.ENDE
sm = lambda t: (lambda u: u * u * (3 - 2 * u))(min(1.0, max(0.0, t)))  # noqa: E731
LENS = 21.0


def roulette(N):
    import bpy
    from mathutils import Vector
    from hc import render as R, vault as V
    p = AUSWAHL
    z = V.baue(p, RO.monster_db())
    m = z["ziel"]
    cam = R.camera("cam", (0, -5, 1.7), (0, 0, 1.6), LENS)
    X = RO.slot_x(p["stopp"])
    # Maße des gezogenen Monsters im Auftritt: ganze Figur passt ins Bild, danach Gesicht
    sc = bpy.context.scene; sc.frame_set(S + 48); dg = bpy.context.evaluated_depsgraph_get()
    alle = lambda: [o.evaluated_get(dg).matrix_world @ Vector(c) for o in bpy.data.collections["dyn"].objects if o.type == "MESH" and not o.name.startswith(("riss", "scherbe", "m_widow_faden")) for c in o.bound_box]
    P = alle()
    zu = -V.PR + .05 - min(q.y for q in P)
    if hasattr(m, "P") and zu > 0:                        # Hände und Schnabel bleiben hinter der Scheibe
        for fc in m.root.animation_data.action.fcurves:
            if fc.data_path == "location" and fc.array_index == 1:
                for kp in fc.keyframe_points:
                    if S + 16 < kp.co.x <= B:
                        kp.co.y = min(m.pos.y + .1, kp.co.y + zu)
        sc.frame_set(S + 49); sc.frame_set(S + 48); dg = bpy.context.evaluated_depsgraph_get(); P = alle()
    lo, hi = Vector([min(q[i] for q in P) for i in range(3)]), Vector([max(q[i] for q in P) for i in range(3)])
    if hasattr(m, "P"):
        nm = "head" if "head" in m.P else "body"
        kopf = m.P[nm].evaluated_get(dg).matrix_world @ (m.face - m.piv[nm])
    else:                                                 # Widow (eigenes Skelett)
        kopf = m.w.rig.evaluated_get(dg).matrix_world @ m.w.face_c
    cam["kopf"], cam["lo"], cam["hi"] = tuple(kopf), tuple(lo), tuple(hi)
    h2, w2 = 12 / LENS, 6.75 / LENS                       # halbe Bildhöhe/-breite je Meter Abstand
    mx, mz = (lo.x + hi.x) / 2, (lo.z + hi.z) / 2             # so weit weg, dass jede Ecke perspektivisch im Bild liegt
    gy = min(min(q.y - min(1.3, abs(q.x - mx)) / (w2 * .95), q.y - abs(q.z - mz) / (h2 * .82)) for q in P)
    ganz = (Vector((mx, max(-6.4, min(-2.6, gy)), (lo.z + hi.z) / 2 + .15)), Vector((mx, 0, (lo.z + hi.z) / 2 - .10)))
    nah = (Vector((X + .18, kopf.y - 1.75, kopf.z - .22)), Vector((kopf.x, kopf.y, kopf.z - .16)))
    fahrt_y, fahrt_z = -4.95, 1.60
    for f in range(1, N + 1):
        x = RO.cam_x(p, f)
        q = RO.schwenk(f)
        a = Vector((x, fahrt_y + .45 * (1 - q), fahrt_z + 1.1 * (1 - q)))
        b = Vector((x + 7.6 * (1 - q), 0, 1.93 + .45 * (1 - q)))
        if S - 40 < f <= S:                               # Tempo: Kamera lehnt sich in die Fahrt
            b.x += .5 * sm((f - S + 40) / 30)
        if f > S:
            k = f - S
            b.x += .5 * np.exp(-k / 2.5)
            t1, t2 = sm((f - S - 14) / 26), sm((f - S - 52) / (H - S - 52)) if f > S + 52 else 0
            a, b = a.lerp(ganz[0], t1), b.lerp(ganz[1], t1)
            a, b = a.lerp(nah[0], t2), b.lerp(nah[1], t2)
        amp = (.055 * np.exp(-(f - S) / 6) if f >= S else .010 * min(1, RO.tempo(p, f) / .5)) + (.05 * np.exp(-((f - H) % 7) / 2.5) if H <= f < B else 0) + (.12 * np.exp(-(f - B) / 7) if f >= B else 0)
        sh = Vector((np.sin(f * 2.7) * .7, 0, np.cos(f * 3.9))) * amp
        cam.location = a + sh; R.aim(cam, b + sh * 1.6)
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_quaternion", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    return dict(cam=cam, dyn=[])


def verwischen(rgb, mist, f):
    """Bewegungsunschärfe der Kamerafahrt aus der Tiefe: nahe Dinge ziehen stärker als ferne (kein Rauschen, kein Mehraufwand)"""
    h, w = mist.shape
    v = abs(RO.tempo(AUSWAHL, f)) if f <= S + 6 else 0
    if v * RO.schwenk(f) < .03:
        return rgb
    d = np.clip(cv2.GaussianBlur(cv2.erode(np.clip(mist * 100, 3.0, 60).astype(np.float32), np.ones((9, 9), np.uint8)), (0, 0), w / 45), 3.0, 60)   # weich, sonst zacken die Glasränder
    L = v * RO.schwenk(f) * .24 * (LENS / 24) * h / d
    out, prev, lp = rgb, rgb, 1.0
    st = [q for q in (5, 11, 21, 37, 63, 101, 161) if q <= L.max() * 1.6]
    for q in st:
        k_ = int(q * .72) | 1; cur = cv2.blur(cv2.blur(rgb, (k_, 1)), (k_, 1)); t = np.clip((L - lp) / (q - lp), 0, 1)[..., None]
        out = np.where(L[..., None] > lp, prev * (1 - t) + cur * t, out); prev, lp = cur, q
    return out


def nebelstoss(im, f, t):
    """nach dem Bruch schießt kalter Dampf aus der Kammer und füllt das Bild: trägt hinüber in den Nebel der Geschichte"""
    a = sm((f - B - 5) / (E - B - 6))
    if a <= 0:
        return im
    h, w = im.shape[:2]
    r = np.random.default_rng(11)
    n = sum(cv2.resize(r.random((g, g), dtype=np.float32), (w * 2, h * 2), interpolation=cv2.INTER_CUBIC) * s for g, s in ((5, .55), (11, .3), (27, .15)))
    k = 1 + 1.0 * (f - B) / (E - B)
    M = np.float32([[k, 0, w / 2 - k * w], [0, k, h * .5 - k * h]])
    n = cv2.warpAffine(n, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    rr = np.hypot((xx / w - .5) * 1.0, (yy / h - .55) * 1.3)
    d = np.clip((a * 2.3 - rr * 1.2 - (1 - n) * .8) * 1.5, 0, 1)[..., None]
    col = np.array((.42, .45, .52), np.float32) * (.80 + .35 * n[..., None]) * (1 - .0 * a)
    rot = np.array((.34, .10, .10), np.float32) * (.6 + .5 * n[..., None]) * (1 - a) + col * a
    return im * (1 - d) + rot * d


LOOK = dict(fog_start=8.0, fog=.030, fog_max=.80, fog_lo=(.034, .010, .012), fog_hi=(.040, .008, .010), wisp=.45, sky_top=(.02, .01, .012), sky_hor=(.03, .012, .014),
            glow=.13, warm=.03, expo=1.95, sat=1.14, lift=(.0018, .0016, .0026), vig=.34, dust=46, grain=.0055)
SHOTS = [dict(id="roulette", frames=E, setup=roulette, mode="full", module=("creatures", "vault", "roulette"), auswahl=AUSWAHL, alle=[(52, 150), (H - 1, E)], klein=[(66, 131, .62)], quality=dict(full=4), verwischen=verwischen, nachher=nebelstoss)]
