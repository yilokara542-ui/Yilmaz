"""Schnelle Render-Strecke: jede Einstellung für sich, mit Cache.

  bvenv/bin/python scripts/render_shots.py stories/stiltest.py <einstellung> [--draft] [--still f1,f2] [--post] [--from A --to B]

Verfahren „Kulisse + Ausschnitt“ (Kamera steht, Bewegung entsteht durch Fahrt im größeren Bild):
  1. Kulisse ohne Figuren EINMAL in hoher Qualität.
  2. Pro Bild nur der Bereich, in dem Figuren oder ihre Schatten liegen (aus der Geometrie berechnet).
  3. Übernommen wird nur, was sich gegenüber der Kulisse wirklich ändert -> Hintergrund steht absolut ruhig.
Verfahren „voll“ (Kamera fährt im Raum): ganzes Bild pro Frame.
Rohdaten (linear + Tiefe) bleiben im Cache; Farbe, Nebel und Ausschnitt lassen sich mit --post in Sekunden ändern.
Cache-Schlüssel = Einstellung + Quelltext der beteiligten Module: Unverändertes wird nie neu gerechnet.
"""
import hashlib
import importlib.util
import inspect
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
import cv2  # noqa: E402
import numpy as np  # noqa: E402
import OpenEXR  # noqa: E402

from hc import post as PO  # noqa: E402

A = sys.argv[1:]
opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d  # noqa: E731
spec = importlib.util.spec_from_file_location("story", A[0])
story = importlib.util.module_from_spec(spec); spec.loader.exec_module(story)
shot = {s["id"]: s for s in story.SHOTS}[A[1]]
draft = "--draft" in A
FPS = 30
N = shot["frames"]
W, H = shot.get("size", (1080, 1920))
if draft:
    W, H = W // 2, H // 2
q = dict(plate=24, spp=5, full=4)                              # shot['quality'] kann überschreiben, z. B. figur=.75
q.update(shot.get("quality", {}))
if draft:
    q = dict(plate=8, spp=3, full=3)
for k_, f_ in (("figur", float), ("gi", int), ("spp", int)):   # Messläufe: --figur .75 (Ausschnitt kleiner rechnen) · --gi 1 (schnelles Umgebungslicht) · --spp n
    if "--" + k_ in A:
        q[k_] = f_(opt("--" + k_))


def key():
    h = hashlib.sha256()
    for m in ("core", "craft", "render", "village", "hero_craft", "widow", "anim", "character") + tuple(shot.get("module", ())):
        h.update(open(os.path.join(ROOT, "hc", m + ".py"), "rb").read())
    h.update(inspect.getsource(shot["setup"]).encode())
    h.update(json.dumps({k: v for k, v in shot.items() if k not in ("setup", "look", "move", "verwischen", "nachher", "alle", "klein", "unscharf")}, default=str, sort_keys=True).encode())
    h.update(json.dumps([W, H, q]).encode())
    return h.hexdigest()[:12]


cache = os.path.join(ROOT, "renders", story.ID, "cache", f"{shot['id']}_{'d_' if draft else ''}{key()}")
os.makedirs(cache, exist_ok=True)
if "--zeige-cache" in A:
    print(cache); sys.exit()
f0, f1 = int(opt("--from", 1)), int(opt("--to", N))
frames = [int(x) for x in opt("--still").split(",")] if "--still" in A else list(range(f0, f1 + 1))
raw = lambda f: os.path.join(cache, f"r{f:04d}.npz")  # noqa: E731
full = shot.get("mode", "plate") == "full"


def read_exr(p):
    ch = OpenEXR.File(p, separate_channels=True).channels()
    g = lambda s: next(v.pixels for k, v in ch.items() if k.endswith(s))  # noqa: E731
    rgb = np.stack([g("Combined.R"), g("Combined.G"), g("Combined.B")], -1).astype(np.float32)
    return rgb, next(v.pixels for k, v in ch.items() if "Mist" in k).astype(np.float32)


def do_render(todo):
    import bpy
    from mathutils import Vector

    from hc import core as C, craft as K, render as R
    t0 = time.time()
    C.clear_scene(); K.reset()
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, N
    ctx = shot["setup"](N)                                   # -> dict(cam, dyn=[Objekte], lights...)
    cam = ctx["cam"]; cam.data.clip_end = 900
    sc.camera = cam
    sc.render.engine = "CYCLES"
    cy = sc.cycles
    cy.device, cy.use_adaptive_sampling, cy.use_denoising = "CPU", False, True
    cy.denoiser, cy.denoising_prefilter = "OPENIMAGEDENOISE", "FAST"
    cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces, cy.transmission_bounces = 2, 2, 1, 0
    cy.caustics_reflective = cy.caustics_refractive = False
    if q.get("gi"):
        cy.use_fast_gi, cy.fast_gi_method, cy.ao_bounces_render = True, "ADD" if q["gi"] == 2 else "REPLACE", 1
    cy.sample_clamp_indirect, cy.sample_clamp_direct = 2.0, 12.0
    cy.seed = 7
    for m_ in bpy.data.materials:                            # leuchtende Flächen nur sehen, nicht als Lampe abtasten
        m_.cycles.emission_sampling = "NONE"
    sc.render.use_persistent_data = True
    sc.render.threads_mode = "AUTO"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
    vl = sc.view_layers[0]; vl.use_pass_mist = True
    ms = bpy.context.scene.world.mist_settings; ms.start, ms.depth, ms.falloff = 0, PO.FAR, "LINEAR"
    im = sc.render.image_settings
    im.file_format, im.color_depth, im.exr_codec = "OPEN_EXR_MULTILAYER", "16", "ZIP"
    tmp = os.path.join(cache, f"tmp_{os.getpid()}.exr")

    def shoot(spp, border=None, scale=1.0):
        cy.samples = spp
        sc.render.resolution_percentage = round(100 * scale)
        cy.denoising_quality = "BALANCED" if spp > 20 else "FAST"
        sc.render.use_border = sc.render.use_crop_to_border = border is not None
        if border:
            sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = border
        sc.render.filepath = tmp
        bpy.ops.render.render(write_still=True)
        return read_exr(tmp)

    dyn = [o for o in ctx.get("dyn", []) if o.type in ("MESH", "CURVE")]
    sun = next((o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"), None)
    sd = -(sun.matrix_world.to_3x3() @ Vector((0, 0, 1))) if sun else Vector((0, 0, -1))
    gz = ctx.get("ground", lambda x, y: 0.0)
    if ctx.get("lampen"):                                     # Lampen im Bild für Lichthöfe im Nebel (Nachgang kennt keine Szene)
        from bpy_extras.object_utils import world_to_camera_view as w2c_
        L_ = {}
        for f in range(1, N + 1):
            sc.frame_set(f); L_[f] = [(*w2c_(sc, cam, Vector(p)), list(c), k) for p, c, k in ctx["lampen"]]
        json.dump(L_, open(os.path.join(cache, "lampen.json"), "w"))
    log = open(os.path.join(cache, "zeiten.txt"), "a")
    print(f"[{shot['id']}] Aufbau {time.time() - t0:.1f} s", flush=True)
    if full:
        if "--alle" not in A and "--still" not in A:           # ruhige Fahrt: jedes zweite Bild, dazwischen Bewegungsausgleich
            todo = [f for f in todo if f % 2 == 1 or f == N or any(a <= f <= b for a, b in shot.get("alle", ()))]   # schnelle Teile vollständig
        print(f"[{shot['id']}] rendert {len(todo)} von {len(frames)} Bildern", flush=True)
        for f in todo:
            t = time.time(); sc.frame_set(f)
            sk = next((s for a, b, s in shot.get("klein", ()) if a <= f <= b), 1.0)   # stark verwischte Bilder kleiner rechnen
            rgb, mist = shoot(q["full"], None, sk)
            if sk != 1:
                rgb, mist = np.maximum(0, cv2.resize(np.ascontiguousarray(rgb), (W, H), interpolation=cv2.INTER_CUBIC)), cv2.resize(np.ascontiguousarray(mist), (W, H), interpolation=cv2.INTER_LINEAR)
            np.savez(raw(f), rgb=rgb.astype(np.float16), mist=mist.astype(np.float16), box=(0, 0, W, H))
            log.write(f"{f} {time.time() - t:.2f} 1.00\n"); log.flush()
        os.path.exists(tmp) and os.remove(tmp)
        return
    pf = os.path.join(cache, "plate.npz")
    sc.frame_set(1)
    if not os.path.exists(pf):
        t = time.time()
        for o in dyn:
            o.hide_render = True
        rgb, mist = shoot(q["plate"])
        np.savez(pf, rgb=rgb.astype(np.float16), mist=mist.astype(np.float16))
        for o in dyn:
            o.hide_render = False
        log.write(f"plate {time.time() - t:.2f}\n")
        print(f"[{shot['id']}] Kulisse {time.time() - t:.1f} s", flush=True)
    from bpy_extras.object_utils import world_to_camera_view as w2c
    # Bewegungsplan: größte Verschiebung einer Figur auf dem Bildschirm (Pixel) von Bild zu Bild
    pj = os.path.join(cache, "plan.json")
    if not os.path.exists(pj):
        def pts(f):
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); r = []
            for o in dyn:
                e = o.evaluated_get(dg)
                r += [w2c(sc, cam, e.matrix_world @ Vector(c)) for c in e.bound_box]
            return np.array([(c.x * W, c.y * H) for c in r])
        D, last = [0.0, 0.0], pts(1)
        for f in range(2, N + 1):
            cur = pts(f); D.append(float(np.percentile(np.hypot(*(cur - last).T), 99.5))); last = cur
        lim = 12.0 * W / 1134
        K_, f = [1], 1
        while f < N:                                           # langsam: jedes zweite Bild, dazwischen interpolieren
            f = f + 2 if f + 2 <= N and max(D[f + 1], D[f + 2]) < lim else f + 1
            K_.append(f)
        json.dump(dict(shift=[round(x, 2) for x in D], keys=K_), open(pj, "w"))
    if "--alle" not in A and "--still" not in A:
        ks = set(json.load(open(pj))["keys"])
        todo = [f for f in todo if f in ks]
    print(f"[{shot['id']}] rendert {len(todo)} von {len(frames)} Bildern", flush=True)
    for f in todo:
        t = time.time(); sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        G = {}
        for o in dyn:
            oe = o.evaluated_get(dg)
            P = G.setdefault(o.name.split("_")[0], [])
            for c in oe.bound_box:
                p = oe.matrix_world @ Vector(c)
                P.append(p)
                if sd.z < -.05:                                # Mondschatten auf dem Boden
                    s = p + sd * ((gz(p.x, p.y) - p.z) / sd.z)
                    P.append(s if (s - p).length < 7 else p + (s - p).normalized() * 7)
        m, bx = .022, []
        for P in G.values():                                   # ein Ausschnitt pro Figur
            v = [c for c in (w2c(sc, cam, p) for p in P) if c.z > .05]
            if not v:
                continue
            x0, x1 = max(0, min(c.x for c in v) - m), min(1, max(c.x for c in v) + m)
            y0, y1 = max(0, min(c.y for c in v) - m * W / H), min(1, max(c.y for c in v) + m * W / H)
            if x1 > x0 and y1 > y0:
                bx.append([int(x0 * W), min(W, math.ceil(x1 * W)), int((1 - y1) * H), min(H, math.ceil((1 - y0) * H))])
        if len(bx) == 2:                                       # überlappend -> zusammenfassen, wenn das weniger Fläche ist
            (a0, a1, a2, a3), (b0, b1, b2, b3) = bx
            u = [min(a0, b0), max(a1, b1), min(a2, b2), max(a3, b3)]
            ar = lambda q: (q[1] - q[0]) * (q[3] - q[2])  # noqa: E731
            if ar(u) <= ar(bx[0]) + ar(bx[1]) or (min(a1, b1) > max(a0, b0) and min(a3, b3) > max(a2, b2)):
                bx = [u]
        d, fr = {}, 0
        for i, (X0, X1, Y0, Y1) in enumerate(bx):
            rgb, mist = shoot(q["spp"], (X0 / W, X1 / W, 1 - Y1 / H, 1 - Y0 / H), q.get("figur", 1.0))
            if q.get("figur", 1.0) != 1:                       # Figuren kleiner gerechnet, Kulisse bleibt voll aufgelöst
                rgb = np.maximum(0, cv2.resize(np.ascontiguousarray(rgb), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_CUBIC))
                mist = cv2.resize(np.ascontiguousarray(mist), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LINEAR)
            h, w = mist.shape
            d.update({f"rgb{i}": rgb.astype(np.float16), f"mist{i}": mist.astype(np.float16), f"box{i}": (X0, Y0, min(W, X0 + w), min(H, Y0 + h))})
            fr += w * h / (W * H)
        np.savez(raw(f), n=len(bx), skal=q.get("figur", 1.0), **d)
        log.write(f"{f} {time.time() - t:.2f} {fr:.2f}\n"); log.flush()
    os.path.exists(tmp) and os.remove(tmp)


def compose(f, plate):
    z = np.load(raw(f))
    if plate is None:
        return z["rgb"].astype(np.float32), z["mist"].astype(np.float32)
    R_, M_ = plate[0].copy(), plate[1].copy()
    e = 14
    ramp = lambda n, lo, hi: np.minimum(np.clip(np.arange(n) / e, 0, 1) if lo else 1, np.clip(np.arange(n)[::-1] / e, 0, 1) if hi else 1) * np.ones(n)  # noqa: E731
    for i in range(int(z["n"])):
        X0, Y0, X1, Y1 = z[f"box{i}"]
        h, w = Y1 - Y0, X1 - X0
        rgb, mist = z[f"rgb{i}"].astype(np.float32)[:h, :w], z[f"mist{i}"].astype(np.float32)[:h, :w]
        a, b = R_[Y0:Y1, X0:X1], M_[Y0:Y1, X0:X1]
        # Figur (andere Tiefe): neues Bild.  Nur Schatten/Licht (gleiche Tiefe): Kulisse x weiche Helligkeitsänderung,
        # so bleibt die Bodenstruktur der hochwertigen Kulisse erhalten.
        k = float(z["skal"]) if "skal" in z else 1.0           # Kulisse zum Vergleich gleich unscharf machen, sonst gelten feste Kanten als bewegt
        b2 = cv2.resize(cv2.resize(b, (max(1, round(w * k)), max(1, round(h * k))), interpolation=cv2.INTER_AREA), (w, h), interpolation=cv2.INTER_LINEAR) if k < 1 else b
        if k < 1:
            mist = cv2.GaussianBlur(mist, (0, 0), 1.1)         # Tiefe ist nicht entrauscht: Kanten glätten, sonst zackt der Nebel daran
            kn = np.ones((3, 3), np.uint8); lo, hi = np.minimum(cv2.erode(b, kn), b2), np.maximum(cv2.dilate(b, kn), b2)
            b2 = np.clip(mist, lo, hi)
        geo = cv2.dilate((np.abs(mist - b2) > .0010 + .004 * b).astype(np.float32), np.ones((3, 3) if k >= 1 else (7, 7), np.uint8))
        if shot.get("flach"):                                  # bewegtes Teil liegt direkt auf der Kulisse (Uhrzeiger): Tiefe unterscheidet es nicht
            geo = np.ones_like(geo)
        wt = 1 - cv2.dilate(geo, np.ones((5, 5), np.uint8))
        sg = 4.0 if draft else 8.0
        bl = lambda x: cv2.GaussianBlur(x * wt[..., None], (0, 0), sg)  # noqa: E731
        ratio = np.clip((bl(rgb) + 2e-4) / (bl(a) + 2e-4), .05, 4)
        act = np.clip((np.abs(np.log(ratio)).max(-1) - .05) / .10, 0, 1)
        act = cv2.GaussianBlur(act, (0, 0), sg)
        ed = (ramp(h, Y0 > 0, Y1 < H)[:, None] * ramp(w, X0 > 0, X1 < W)[None]).astype(np.float32)
        lit = a * (1 + (ratio - 1) * (act * ed)[..., None])
        m = cv2.GaussianBlur(geo, (0, 0), .7 if k >= 1 else 1.2) * ed
        R_[Y0:Y1, X0:X1] = lit + (rgb - lit) * m[..., None]
        M_[Y0:Y1, X0:X1] = b + (mist - b) * m
    return R_, M_


def between(f, plate):
    """fehlendes Bild aus den gerenderten Nachbarn: Bewegung schätzen, beide halb verschieben, mischen"""
    a, b = f - 1, f + 1
    (ra, ma), (rb, mb) = compose(a, plate), compose(b, plate)
    g = lambda x: (np.clip(x / (x + .12), 0, 1).mean(-1) * 255).astype(np.uint8)  # noqa: E731
    ga, gb = g(ra), g(rb)
    cc = np.ascontiguousarray
    ys, xs = np.where(cv2.absdiff(ga, gb) > 1)
    if len(ys) < 20:
        return ra, ma
    x0, x1, y0, y1 = max(0, xs.min() - 24), min(W, xs.max() + 24), max(0, ys.min() - 24), min(H, ys.max() + 24)
    S = np.s_[y0:y1, x0:x1]
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    fab, fba = dis.calc(cc(ga[S]), cc(gb[S]), None), dis.calc(cc(gb[S]), cc(ga[S]), None)
    h, w = fab.shape[:2]
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    wp = lambda im, fl: cv2.remap(im, gx - fl[..., 0] * .5, gy - fl[..., 1] * .5, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)  # noqa: E731
    R_, M_ = ra.copy(), ma.copy()
    R_[S] = np.maximum(0, (wp(cc(ra[S]), fab) + wp(cc(rb[S]), fba)) / 2)
    M_[S] = (wp(cc(ma[S]), fab) + wp(cc(mb[S]), fba)) / 2
    return R_, M_


def image(f, plate):
    return compose(f, plate) if os.path.exists(raw(f)) else between(f, plate)


todo = [f for f in frames if not os.path.exists(raw(f))]
if "--nur-render" in A:
    do_render(todo); sys.exit()
if todo and "--post" not in A:                               # eigener Prozess: Blender-Threads vertragen sich nicht mit dem Nachgang-Pool
    r = subprocess.run([sys.executable, __file__] + A + ["--nur-render"])
    if r.returncode:
        sys.exit(r.returncode)
cv2.setNumThreads(1)
plate = None
if not full:
    z = np.load(os.path.join(cache, "plate.npz")); plate = (z["rgb"].astype(np.float32), z["mist"].astype(np.float32))
P_ = PO.Post(W, H, {**getattr(story, "LOOK", {}), **shot.get("look", {})})
out = (540, 960) if draft else (1080, 1920)
mv = shot.get("move")
sf = .5 if draft else 1
dst = os.path.join(ROOT, "renders", story.ID); os.makedirs(dst, exist_ok=True)
t = time.time()
name = os.path.join(dst, f"{shot['id']}{'_entwurf' if draft else ''}.mp4")


_lp = os.path.join(cache, "lampen.json")
LAMPEN = json.load(open(_lp)) if os.path.exists(_lp) else {}


def job(f):
    cv2.setNumThreads(1)
    rgb, mist = image(f, plate)
    if "verwischen" in shot:                                 # Glas und Nebelbahnen: Tiefe ist verrauscht, glätten
        mist = cv2.GaussianBlur(cv2.medianBlur(np.ascontiguousarray(mist), 5), (0, 0), 3 * sf + .5)
    if "verwischen" in shot:
        rgb = shot["verwischen"](rgb, mist, f)
    im = P_.frame(rgb, mist, t=(f - 1) / FPS, lampen=LAMPEN.get(str(f)))
    if "unscharf" in shot:                                   # Tiefenunschärfe im Nachgang: Hintergrund weich, Figur scharf, kein Saum
        gr, sg = shot["unscharf"]; vg = np.clip((gr - mist * PO.FAR) / (.06 * gr) + .5, 0, 1).astype(np.float32); hi = 1 - cv2.dilate(vg, np.ones((3, 3), np.uint8)); g_ = lambda x: cv2.GaussianBlur(x, (0, 0), sg * sf)  # noqa: E731
        im = im * vg[..., None] + (1 - vg[..., None]) * (g_(im * hi[..., None]) / (g_(hi)[..., None] + 1e-3))
    if "nachher" in shot:
        im = shot["nachher"](im, f, (f - 1) / FPS)
    cr = tuple(c * sf for c in mv((f - 1) / max(1, N - 1))) if mv else None
    P_.rng = np.random.default_rng(f)
    return P_.finish(im, (f - 1) / FPS, cr, out)


if "--pruefe-zwischenbilder" in A:                             # Güte: berechnetes gegen echt gerendertes Bild (dB, nur Bewegungsbereich)
    D_ = [0] * (N + 1) if full else json.load(open(os.path.join(cache, "plan.json")))["shift"]
    for f in range(2, N, 2):
        if all(os.path.exists(raw(x)) for x in (f - 1, f, f + 1)):
            x, y = P_.frame(*between(f, plate), t=0), P_.frame(*compose(f, plate), t=0)
            mk_ = cv2.dilate((np.abs(P_.frame(*compose(f + 1, plate), t=0) - P_.frame(*compose(f - 1, plate), t=0)).max(-1) > .02).astype(np.uint8), np.ones((9, 9))) > 0
            mse = float(((x - y)[mk_] ** 2).mean()) if mk_.any() else 1e-9
            print(f"PRUEF {f} {max(D_[f - 1], D_[f]) * 1134 / W:.1f} {-10 * math.log10(mse + 1e-9):.1f}", flush=True)
    sys.exit()

import multiprocessing as mp  # noqa: E402

with mp.get_context("fork").Pool(min(4, len(frames))) as pool:
    if "--still" in A:
        for f, im in zip(frames, pool.imap(job, frames)):
            cv2.imwrite(os.path.join(dst, f"{shot['id']}_{f:04d}{'_d' if draft else ''}.png"), im[..., ::-1])
    else:
        enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{out[0]}x{out[1]}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", name], stdin=subprocess.PIPE)
        for im in pool.imap(job, frames):
            enc.stdin.write(im.tobytes())
        enc.stdin.close(); enc.wait()
print(f"[{shot['id']}] Nachgang {(time.time() - t) / len(frames):.2f} s/Bild", flush=True)
L = [x.split() for x in open(os.path.join(cache, "zeiten.txt"))] if os.path.exists(os.path.join(cache, "zeiten.txt")) else []
v = [float(x[1]) for x in L if x[0] != "plate"]
if v:
    print(f"[{shot['id']}] Render {np.mean(v):.2f} s/Bild ({len(v)} Bilder), Ausschnitt im Mittel {np.mean([float(x[2]) for x in L if x[0] != 'plate']):.0%}", flush=True)
