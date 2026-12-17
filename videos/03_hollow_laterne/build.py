#!/usr/bin/env python3
"""Video 03: WÄHLE DEIN MONSTER – WÄHLE SEINE WAFFE – ÜBERLEBE DIE NACHT.
Kombination dieser Folge: THE HOLLOW + THE BLOOD LANTERN.
Intro (v2): Glaskuppel-Halle, Swipe durch die Monster, die vierte Kuppel bricht unerwartet (THE HOLLOW).

Figuren und Gegenstände kommen aus dem Serien-Cast (videos/_serie/cast.py, film.py), nie hier neu zeichnen.
Zeitbasis: eine Sprachaufnahme (assets/vo_take1.mp3, Wortzeiten assets/words.json), in Abschnitte
geschnitten und im Film neu platziert (SEGS). Story-Zeiten im Code sind Take-Zeiten -> S(t).
Run: python3 build.py [--mix] && npx --yes hyperframes@0.10.46 check
"""
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "_serie"))
import cast as C   # noqa: E402
import film as F   # noqa: E402

W, H = 1080, 1920
RED = "#ff2a2a"
INK = "#0b0b0e"

# ----------------------------------------------------------------- voice: one take, cut into blocks
# (take_start, take_end, film_start)
SEGS = [(0.0, 3.6, 7.35),     # "Du hast zehn Sekunden. Wähle dein Monster."  (after the breakout)
        (3.6, 5.0, 11.0),     # "The Hollow."
        (5.0, 7.1, 12.45),    # "Jetzt wähle seine Waffe."
        (7.1, 8.6, 15.6),     # "Die Blutlaterne."
        (8.6, 54.4, 17.65),   # the story
        (54.4, 58.7, 63.95)]  # call to action
HOOK_VO = 0.05                # assets/vo_hook.mp3 "Ein Monster bricht aus." (own take)
R1_LAND, R1_END = 10.55, 10.8
R2_START, R2_LAND, R2_END = 12.4, 15.45, 15.65
STORY0 = 17.65
CTA0 = 63.95
TOTAL = 69.55


def seg_of(t):
    for a, b, f in SEGS:
        if a <= t < b:
            return a, b, f
    return SEGS[-1]


def FT(t):
    """take time -> film time"""
    a, b, f = seg_of(t)
    return round(f + t - a, 3)


def S(t):
    """story take time -> film time"""
    return round(t - 8.6 + STORY0, 3)


def load_words():
    out, tag = [], False
    for w in json.load(open(HERE / "assets" / "words.json"))["words"]:
        t = w["text"]
        if t.startswith("["):
            tag = True
        if not tag and t not in ("...", "…"):
            out.append(dict(w, fs=FT(w["start"]), fe=FT(w["end"])))
        if t.endswith("]"):
            tag = False
    return out


WORDS = load_words()

# ----------------------------------------------------------------- timeline helpers
tl, scenes = [], []
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def svg(inner, bg=None):
    b = f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ""
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">{b}{inner}</svg>'


def at(t, sel, **props):
    p = ",".join(f"{k}:{json.dumps(v)}" for k, v in props.items())
    tl.append(f'tl.set("{sel}",{{{p}}},{t:.3f});')


def tween(t, sel, dur, ease="power2.out", frm=None, late=False, **props):
    p = ",".join(f"{k}:{json.dumps(v)}" for k, v in props.items())
    if late:
        p += ",immediateRender:false"
    if frm:
        f = ",".join(f"{k}:{json.dumps(v)}" for k, v in frm.items())
        tl.append(f'tl.fromTo("{sel}",{{{f}}},{{{p},duration:{dur},ease:"{ease}"}},{t:.3f});')
    else:
        tl.append(f'tl.to("{sel}",{{{p},duration:{dur},ease:"{ease}"}},{t:.3f});')


def loop(t0, t1, sel, period, frm, to, ease="sine.inOut"):
    """yoyo loop that ends exactly inside [t0, t1]"""
    n = int((t1 - t0) / period)
    if n < 1:
        return
    tween(t0, sel, round(period, 3), ease=ease, frm=frm, yoyo=True, repeat=n - 1, **to)


def flicker(sel, t0, pattern):
    for off, op in pattern:
        at(t0 + off, sel, opacity=op)


def shake(sel, t, amp=16, n=8):
    for i in range(n):
        a = amp * (1 - i / n) * (1 if i % 2 else -1)
        at(t + i * 0.04, sel, x=round(a), y=round(-a / 2))
    at(t + n * 0.04, sel, x=0, y=0)


def scene(start, end, inner, cam=(1.0, 1.06), origin="50% 50%", pan=(0, 0, 0, 0), bg="#07080d", z=1, ease="sine.inOut"):
    sid = uid("s")
    dur = round(end - start, 3)
    scenes.append(f'<div id="{sid}" class="clip scene" style="z-index:{z}" data-start="{start}" data-duration="{dur}" data-track-index="1">'
                  f'<div class="cam" id="{sid}c" style="transform-origin:{origin}">{svg(inner, bg)}</div></div>')
    x0, y0, x1, y1 = pan
    if cam:
        tween(start, f"#{sid}c", dur, ease=ease, frm={"scale": cam[0], "x": x0, "y": y0}, scale=cam[1], x=x1, y=y1)
    _attach(sid, start, end)
    if 'class="gr"' in inner:
        n = max(0, int(dur / 1.3) - 2)
        tween(start, f"#{sid} .gr", 1.3, ease="sine.inOut", frm={"skewX": -4, "transformOrigin": "50% 100%"}, skewX=5,
              yoyo=True, repeat=n, stagger=0.09)
    return sid


def overlay(start, end, html, z=4, cls=""):
    oid = uid("o")
    scenes.append(f'<div id="{oid}" class="clip {cls}" style="z-index:{z}" data-start="{start}" data-duration="{round(end-start,3)}" data-track-index="2">{html}</div>')
    return oid


def blackout(t0, t1, fade_in=0.0, fade_out=0.06):
    """the light is gone: full black (the Hollow moves now)"""
    oid = overlay(t0, t1, "", z=4)
    scenes[-1] = scenes[-1].replace('style="z-index:4"', 'style="z-index:4;background:#000;opacity:0"')
    if fade_in:
        tween(t0, f"#{oid}", fade_in, ease="power1.in", frm={"opacity": 0}, opacity=1)
    else:
        at(t0, f"#{oid}", opacity=1)
    tween(t1 - fade_out, f"#{oid}", fade_out, ease="none", late=True, opacity=0)
    return oid


def flash(t, col="#fff", peak=0.8, d=0.25, z=6):
    oid = overlay(round(t, 3), round(t + d, 3), "", z=z)
    scenes[-1] = scenes[-1].replace(f'style="z-index:{z}"', f'style="z-index:{z};background:{col};opacity:0"')
    tween(t, f"#{oid}", d, ease="power2.out", frm={"opacity": peak}, opacity=0)


# ----------------------------------------------------------------- defs
DEFS = '''
<svg width="0" height="0" style="position:absolute"><defs>
 <linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1430"/><stop offset="1" stop-color="#34436e"/></linearGradient>
 <radialGradient id="vign" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
 <radialGradient id="redpool"><stop offset="0" stop-color="#ff3a1a" stop-opacity=".55"/><stop offset=".5" stop-color="#c0140f" stop-opacity=".2"/><stop offset="1" stop-color="#c0140f" stop-opacity="0"/></radialGradient>
 <radialGradient id="redglow"><stop offset="0" stop-color="#ff2a1a" stop-opacity=".85"/><stop offset=".45" stop-color="#a00c10" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
 <radialGradient id="moon" cx=".8" cy=".12" r=".9"><stop offset="0" stop-color="#9fb3ff" stop-opacity=".22"/><stop offset="1" stop-color="#9fb3ff" stop-opacity="0"/></radialGradient>
 <radialGradient id="cardglow" cx=".5" cy=".7" r=".6"><stop offset="0" stop-color="#ff2a2a" stop-opacity=".55"/><stop offset="1" stop-color="#ff2a2a" stop-opacity="0"/></radialGradient>
 <linearGradient id="hall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0b12"/><stop offset=".6" stop-color="#140c14"/><stop offset="1" stop-color="#2a0c10"/></linearGradient>
 <linearGradient id="cardbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#171923"/><stop offset="1" stop-color="#0c0d12"/></linearGradient>
 <linearGradient id="brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e5634"/><stop offset=".5" stop-color="#58432a"/><stop offset="1" stop-color="#3e2e1c"/></linearGradient>
 <linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a1f18"/><stop offset="1" stop-color="#3a2b20"/></linearGradient>
</defs></svg>'''
VIGN = f'<rect width="{W}" height="{H}" fill="url(#vign)"/>'
MOON = f'<rect width="{W}" height="{H}" fill="url(#moon)" style="mix-blend-mode:screen"/>'


def redpool(x, y, r, cls="rl"):
    return f'<circle class="{cls}" cx="{x}" cy="{y}" r="{r}" fill="url(#redpool)" style="mix-blend-mode:screen"/>'


# ----------------------------------------------------------------- hero rig (shared film.hero) + idle life
_PENDING = []
HERO_WIN, EXPR = {}, {}
_EXPR_GROUPS = ("e_n", "e_w", "e_c", "b_n", "b_u", "m_n", "m_w", "m_o", "m_s", "sw")
_EXPRS = {"neutral": ("e_n", "b_n", "m_n"), "unsure": ("e_n", "b_u", "m_w"), "fear": ("e_n", "b_u", "m_w", "sw"),
          "shock": ("e_w", "b_u", "m_o", "sw"), "closed": ("e_c", "b_n", "m_n"), "relief": ("e_c", "b_n", "m_s")}
HP = F.HERO_PIVOT


def _o(pt):
    return f"{pt[0]} {pt[1]}"


LANTERN_HELD = 0.42   # lantern scale in the hero's hand (series constant)


def hero_at(x, y, s, expr="neutral", sitting=False, lantern=True, flame=1.0):
    pid = uid("h")
    _PENDING.append(pid)
    EXPR[pid] = [(-1, expr)]
    hold = ""
    if lantern:
        hold = f'<g transform="scale({LANTERN_HELD})">{C.lantern(pid + "L", top_origin=True)}</g>'
    svgh = f'<g transform="translate({x},{y}) scale({s})">{F.hero(pid, expr, sitting, hold=hold)}</g>'
    return pid, svgh


def _attach(sid, start, end):
    while _PENDING:
        pid = _PENDING.pop(0)
        dur = end - start
        HERO_WIN[pid] = (start, end)
        n = max(0, int(dur / 1.2) - 1)
        tween(start, f"#{pid}bd", 1.2, ease="sine.inOut", frm={"scaleY": 1, "svgOrigin": "0 -215"}, scaleY=1.02, yoyo=True, repeat=n)
        tween(start, f"#{pid}hd", round(dur, 3), ease="sine.inOut", frm={"rotation": -1.5, "svgOrigin": _o(HP["hd"])}, rotation=1.5)
        lantern_life(pid + "L", start, end, swing=4)


def expr(pid, t, name):
    EXPR[pid].append((t, name))
    on = _EXPRS[name]
    for g in _EXPR_GROUPS:
        at(t, f"#{pid}{g}", opacity=1 if g in on else 0)


def _expr_at(pid, t):
    cur = EXPR[pid][0][1]
    for tt, n in EXPR[pid]:
        if tt <= t:
            cur = n
    return cur


def finish_blinks():
    for pid, (t0, t1) in HERO_WIN.items():
        t = t0 + 0.6 + (int(pid[1:]) % 3) * 0.35
        while t < t1 - 0.3:
            near = any(abs(tt - t) < 0.3 for tt, _ in EXPR[pid][1:])
            if not near and _expr_at(pid, t) in ("neutral", "unsure", "fear"):
                at(t, f"#{pid}e_n", opacity=0); at(t, f"#{pid}e_c", opacity=1)
                at(t + 0.12, f"#{pid}e_n", opacity=1); at(t + 0.12, f"#{pid}e_c", opacity=0)
            t += 2.4 + (int(pid[1:]) % 4) * 0.3


def look(pid, t, dx, dur=0.12):
    tween(t, f"#{pid}fc", dur, ease="steps(2)", x=dx)


def tremble(pid, t0, t1, amp=3):
    t, k = t0, 0
    while t < t1:
        at(t, f"#{pid}", x=amp if k % 2 else -amp)
        t += 0.05; k += 1
    at(t1, f"#{pid}", x=0)


def lean(pid, t, deg, dur=0.6):
    tween(t, f"#{pid}bd", dur, ease="power2.out", rotation=deg, svgOrigin="0 -215")


def walk(pid, t0, t1, dx, step=0.5, run=False, carry=True):
    n = max(1, int((t1 - t0) / step))
    a = 28 if run else 16
    rep = n - 1
    tween(t0, f"#{pid}ll", step, ease="steps(4)", frm={"rotation": -a, "svgOrigin": _o(HP["ll"])}, rotation=a, yoyo=True, repeat=rep)
    tween(t0, f"#{pid}lr", step, ease="steps(4)", frm={"rotation": a, "svgOrigin": _o(HP["lr"])}, rotation=-a, yoyo=True, repeat=rep)
    tween(t0, f"#{pid}al", step, ease="steps(4)", frm={"rotation": a * 0.8, "svgOrigin": _o(HP["al"])}, rotation=-a * 0.8, yoyo=True, repeat=rep)
    # the lantern arm only swings a little (he holds the light up)
    ka = 0.25 if carry else 0.8
    tween(t0, f"#{pid}ar", step, ease="steps(4)", frm={"rotation": -a * ka, "svgOrigin": _o(HP["ar"])}, rotation=a * ka, yoyo=True, repeat=rep)
    if run:
        lean(pid, t0, 8, 0.2)
    tween(t0, f"#{pid}", round(t1 - t0, 3), ease="none", frm={"x": 0}, x=dx)


def parallax(p, t0, t1, dx, dy=0):
    for layer, k in (("sky", 0.08), ("far", 0.3), ("mid", 0.65), ("fg", 1.45)):
        tween(t0, f"#{p}{layer}", round(t1 - t0, 3), ease="sine.inOut", frm={"x": 0, "y": 0}, x=round(dx * k), y=round(dy * k))


def wipe(t):
    wid = uid("wp")
    scenes.append(f'<div id="{wid}" class="clip" style="z-index:4" data-start="{round(t - 0.3, 3)}" data-duration="0.6" data-track-index="2">'
                  f'{svg(F.tree_wipe(wid + "t"))}</div>')
    tween(t - 0.3, f"#{wid}t", 0.6, ease="none", frm={"x": 1150}, x=-1900)


# ----------------------------------------------------------------- monster + item motion identities (series rules)
def rr(rng, a, b):
    return round(rng.uniform(a, b), 2)


def monster_life(kind, p, t0, t1, seed=1, calm=False):
    """each monster has its own way of moving (see serie-bibel.md)"""
    rng = random.Random(seed)
    P = C.PIVOT[kind]
    if kind == "hollow":      # slow, silent: barely breathes, head tilts very slowly, long fingers curl, eyes pulse
        loop(t0, t1, f"#{p}bd", 2.2, {"scaleY": 1, "svgOrigin": _o(P["bd"])}, {"scaleY": 1.008})
        t, a = t0 + 0.2, 0
        while t < t1 - 1.2:
            a = rr(rng, -9, 9)
            d = rr(rng, 1.4, 2.2)
            tween(t, f"#{p}hd", min(d, t1 - t), ease="sine.inOut", rotation=a, svgOrigin=_o(P["hd"]))
            t += d + 0.3
        for side in ("fal", "far"):
            loop(t0 + (0.3 if side == "far" else 0), t1, f"#{p}{side}", 1.3, {"scaleY": 1, "skewX": 0}, {"scaleY": 0.84, "skewX": 6})
        loop(t0, t1, f"#{p}al", 2.6, {"rotation": -1.5, "svgOrigin": _o(P["al"])}, {"rotation": 1.5})
        loop(t0, t1, f"#{p}ar", 2.9, {"rotation": 1.5, "svgOrigin": _o(P["ar"])}, {"rotation": -1.5})
        loop(t0, t1, f"#{p}ey .glow", 0.9, {"opacity": 0.15}, {"opacity": 0.6})
    elif kind == "whisper":   # a head that floats; the hair drifts as if under water; tiny red eyes pulse
        loop(t0, t1, f"#{p}bd", 1.7, {"y": -26}, {"y": 22})
        loop(t0, t1, f"#{p}hd", 2.6, {"rotation": -7, "svgOrigin": _o(P["hd"])}, {"rotation": 7})
        for k in range(5):
            loop(t0 + k * 0.12, t1, f"#{p}h{k}", 0.9 + k * 0.13, {"skewX": -10, "svgOrigin": f"{(k - 2) * 55} -440"}, {"skewX": 10})
        loop(t0, t1, f"#{p}ey .glow", 0.7, {"opacity": 0.1}, {"opacity": 0.7})
    elif kind == "wraith":    # a hunter: stands low and still, antler head sweeps slowly, long arms sway, eyes pulse blue
        loop(t0, t1, f"#{p}bd", 2.0, {"scaleY": 1, "svgOrigin": _o(P["bd"])}, {"scaleY": 1.012})
        loop(t0, t1, f"#{p}hd", 2.3, {"rotation": -7, "svgOrigin": _o(P["hd"])}, {"rotation": 7})
        loop(t0, t1, f"#{p}al", 1.9, {"rotation": -4, "svgOrigin": _o(P["al"])}, {"rotation": 4})
        loop(t0 + 0.5, t1, f"#{p}ar", 1.9, {"rotation": 4, "svgOrigin": _o(P["ar"])}, {"rotation": -4})
        loop(t0, t1, f"#{p}ey .glow", 0.55, {"opacity": 0.15}, {"opacity": 0.75})
    elif kind == "strawman":  # stiff like on a pole; the head snaps sideways in jerks, arms dangle, hat wobbles
        t = t0 + 0.2
        while t < t1 - 0.3:
            tween(t, f"#{p}hd", 0.12, ease="steps(2)", rotation=rr(rng, -22, 22), svgOrigin=_o(P["hd"]))
            t += rr(rng, 0.7, 1.4)
        loop(t0, t1, f"#{p}al", 1.3, {"rotation": -6, "svgOrigin": _o(P["al"])}, {"rotation": 6})
        loop(t0 + 0.3, t1, f"#{p}ar", 1.5, {"rotation": 6, "svgOrigin": _o(P["ar"])}, {"rotation": -6})
        loop(t0, t1, f"#{p}ht", 0.9, {"rotation": -3, "svgOrigin": _o(P["ht"])}, {"rotation": 3})
        loop(t0, t1, f"#{p}ey .glow", 0.8, {"opacity": 0.15}, {"opacity": 0.7})
    elif kind == "girl":      # tilts her big head very far, blinks slowly, sways like a child waiting
        loop(t0, t1, f"#{p}hd", 2.4, {"rotation": -14, "svgOrigin": _o(P["hd"])}, {"rotation": 14})
        loop(t0, t1, f"#{p}bd", 1.6, {"rotation": -2, "svgOrigin": "0 0"}, {"rotation": 2})
        loop(t0, t1, f"#{p}hr", 1.2, {"skewX": -3, "svgOrigin": _o(P["hr"])}, {"skewX": 3})
        t = t0 + rr(rng, 0.4, 1.2)
        while t < t1 - 0.3:
            at(t, f"#{p}ey", scaleY=0.1, svgOrigin="0 -690")
            at(t + 0.16, f"#{p}ey", scaleY=1, svgOrigin="0 -690")
            t += rr(rng, 1.5, 2.6)
    elif kind == "grin":      # the smile grows too wide, the head twitches, long limbs sway
        loop(t0, t1, f"#{p}sm", 0.9, {"scaleX": 1, "scaleY": 1, "svgOrigin": _o(P["sm"])}, {"scaleX": 1.14, "scaleY": 1.1})
        loop(t0, t1, f"#{p}bd", 1.8, {"rotation": -2, "svgOrigin": "0 0"}, {"rotation": 2})
        loop(t0, t1, f"#{p}al", 1.6, {"rotation": -5, "svgOrigin": _o(P["al"])}, {"rotation": 5})
        loop(t0 + 0.4, t1, f"#{p}ar", 1.6, {"rotation": 5, "svgOrigin": _o(P["ar"])}, {"rotation": -5})
        t = t0 + 0.3
        while t < t1 - 0.3:
            at(t, f"#{p}hd", rotation=rr(rng, -12, 12), svgOrigin=_o(P["hd"]))
            at(t + 0.08, f"#{p}hd", rotation=0, svgOrigin=_o(P["hd"]))
            t += rr(rng, 0.6, 1.3)


def lantern_life(p, t0, t1, swing=5, flame=1.0, seed=3):
    rng = random.Random(seed)
    loop(t0, t1, f"#{p}sw", 1.25, {"rotation": -swing, "svgOrigin": "0 -190"}, {"rotation": swing})
    t = t0
    while t < t1 - 0.05:
        s = round(flame * rng.uniform(0.86, 1.1), 3)
        at(t, f"#{p}fl", scaleY=s, scaleX=round(flame * rng.uniform(0.9, 1.05), 3), svgOrigin="0 60")
        t += 0.09
    loop(t0, t1, f"#{p}gl", 0.5, {"opacity": 0.75}, {"opacity": 1})


def item_life(kind, p, t0, t1, seed=5):
    if kind == "lantern":
        lantern_life(p, t0, t1, seed=seed)
    elif kind == "mirror":
        loop(t0, t1, f"#{p}sh", 1.6, {"x": -120}, {"x": 260}, ease="power1.inOut")
        loop(t0 + 0.4, t1, f"#{p}ey", 1.1, {"scaleY": 0.05, "svgOrigin": "-10 -32"}, {"scaleY": 1})
        loop(t0, t1, f"#{p}sd", 0.9, {"y": -8, "rotation": -3}, {"y": 8, "rotation": 3})
    elif kind == "timekeeper":
        loop(t0, t1, f"#{p}sw", 1.4, {"rotation": -6, "svgOrigin": "0 -250"}, {"rotation": 6})
        tween(t0, f"#{p}mh", round(t1 - t0, 3), ease="none", frm={"rotation": 0, "svgOrigin": "0 20"}, rotation=-300 * (t1 - t0))
        tween(t0, f"#{p}hh", round(t1 - t0, 3), ease="none", frm={"rotation": 0, "svgOrigin": "0 20"}, rotation=-60 * (t1 - t0))
        tween(t0, f"#{p}gr", round(t1 - t0, 3), ease="none", frm={"rotation": 0, "svgOrigin": "0 0"}, rotation=180 * (t1 - t0))
        loop(t0, t1, f"#{p}gl", 0.6, {"opacity": 0.4}, {"opacity": 1})
    elif kind == "mask":
        loop(t0, t1, f"#{p}fl", 1.3, {"y": -16, "rotation": -4, "svgOrigin": "0 0"}, {"y": 16, "rotation": 4})
        loop(t0, t1, f"#{p}ey", 0.7, {"opacity": 0.35}, {"opacity": 1})
        loop(t0, t1, f"#{p}tr", 1.5, {"scaleY": 0.5, "svgOrigin": "0 -14"}, {"scaleY": 1.05})
        loop(t0, t1, f"#{p}rb", 0.9, {"skewY": -6, "svgOrigin": "0 0"}, {"skewY": 6})


# ----------------------------------------------------------------- selection screens
M_ORDER = list(C.ORDER_SWIPE)          # swipe order in the dome hall = grid order (3 x 2)
I_ORDER = ["mirror", "lantern", "timekeeper", "mask"]
M_PICK, I_PICK = M_ORDER.index("hollow"), 1
CARD_X = [54 + i * 228 for i in range(4)]
CARD_Y, CARD_W, CARD_H = 430, 212, 610
I_SCALE = {"mirror": 0.62, "lantern": 0.66, "timekeeper": 0.6, "mask": 0.56}
TAG_I = {"mirror": "SPIEGEL", "lantern": "LATERNE", "timekeeper": "UHR", "mask": "MASKE"}
CENTERS = {}      # prefix -> svgOrigin centers of the selectable boxes


def hall_bg(seed, beams=True):
    rng = random.Random(seed)
    o = [f'<rect width="{W}" height="{H}" fill="url(#hall)"/>']
    if beams:
        for i in range(4):      # light beams from above onto every card
            cx = CARD_X[i] + CARD_W / 2
            o.append(f'<path d="M{cx-30},0 L{cx+30},0 L{cx+150},{CARD_Y+CARD_H} L{cx-150},{CARD_Y+CARD_H}z" fill="#c8d2ff" opacity=".04"/>')
    for k in range(5):      # low red fog
        o.append(f'<ellipse class="fog" cx="{rng.randint(0, 1080)}" cy="{rng.randint(1350, 1800)}" rx="{rng.randint(300, 520)}" ry="{rng.randint(60, 120)}" fill="#ff2a2a" opacity=".07"/>')
    o.append('<rect y="1460" width="1080" height="460" fill="#000" opacity=".35"/>')
    return "".join(o)


def card(prefix, i, art, name, tag, accent):
    x, y = CARD_X[i], CARD_Y
    cid = f"{prefix}{i}"
    clip = f"{cid}cp"
    fs = 22 if len(name) <= 12 else 19
    return (f'<g id="{cid}"><g id="{cid}in">'
            f'<rect id="{cid}gw" x="{x-26}" y="{y-26}" width="{CARD_W+52}" height="{CARD_H+52}" rx="26" fill="url(#cardglow)" opacity="0"/>'
            f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="14"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="14" fill="url(#cardbg)"/>'
            f'<g clip-path="url(#{clip})"><rect x="{x}" y="{y + CARD_H - 260}" width="{CARD_W}" height="260" fill="{accent}" opacity=".10"/>'
            f'{art}'
            f'<rect x="{x}" y="{y + CARD_H - 58}" width="{CARD_W}" height="58" fill="#07070b" opacity=".92"/></g>'
            f'<text x="{x + CARD_W/2}" y="{y + CARD_H - 20}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{fs}" fill="{accent}">{name}</text>'
            f'<rect id="{cid}dm" x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="14" fill="#000" opacity=".45"/>'
            f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="14" fill="none" stroke="#2d2f3c" stroke-width="4"/>'
            f'<g id="{cid}hl" opacity="0"><rect x="{x-6}" y="{y-6}" width="{CARD_W+12}" height="{CARD_H+12}" rx="18" fill="none" stroke="{RED}" stroke-width="22" opacity=".25"/>'
            f'<rect x="{x-4}" y="{y-4}" width="{CARD_W+8}" height="{CARD_H+8}" rx="17" fill="none" stroke="{RED}" stroke-width="8"/>'
            f'<path d="M{x + CARD_W/2 - 18},{y - 34} l18,22 l18,-22z" fill="{RED}"/></g>'
            f'</g><text x="{x + CARD_W/2}" y="{y + CARD_H + 44}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="21" letter-spacing="2" fill="#9aa0b0">{tag}</text></g>')


# ---- glass domes (monster prisons)
def dome_shape(cx, base, w, h):
    r = w / 2
    return f"M{cx - r},{base} V{base - h + r} A{r},{r} 0 0 1 {cx + r},{base - h + r} V{base}z"


def monster_scale(kind, h):
    return round(0.84 * h / max(C.MONSTERS[kind]["height"], 1100), 4)


def dome(did, kind, mp, cx, base, w, h, broken=False, eyes=False, name=None, tag=None, sel=False):
    """a glass dome on a pedestal with a monster inside. ids: {did}gw glow, {did}in (scale), {did}m monster wrapper,
    {did}gl glass, {did}ck cracks (stroke-dasharray), {did}dm dim, {did}hl red selection frame, {did}sh shards, {did}sm smoke"""
    shape = dome_shape(cx, base, w, h)
    r = w / 2
    s = monster_scale(kind, h)
    mon = C.monster(kind, mp, **({"eyes": eyes} if kind == "hollow" else {}))
    acc = C.MONSTERS[kind]["accent"]
    ph = max(36, h * 0.07)
    o = [f'<g id="{did}"><g id="{did}in">']
    o.append(f'<rect id="{did}gw" x="{cx - r - 40}" y="{base - h - 40}" width="{w + 80}" height="{h + ph + 80}" rx="{r}" fill="url(#cardglow)" opacity="0"/>')
    # inside: lit, so even the black monsters read clearly
    o.append(f'<path d="{shape}" fill="#2c3247"/>'
             f'<path d="M{cx - r*0.25},{base - h} L{cx + r*0.25},{base - h} L{cx + r*0.95},{base} L{cx - r*0.95},{base}z" fill="#dfe8ff" opacity=".07"/>'
             f'<ellipse cx="{cx}" cy="{base - 6}" rx="{r*0.8:.0f}" ry="{h*0.03:.0f}" fill="{acc}" opacity=".18"/>')
    o.append(f'<g id="{did}m"><g transform="translate({cx},{base - 8}) scale({s})">{mon}</g></g>')
    if not broken:
        o.append(f'<g id="{did}gl"><path d="{shape}" fill="#bfe0ff" opacity=".08"/>'
                 f'<path d="M{cx - r*0.72},{base - h*0.18} V{base - h + r*0.9} A{r*0.72},{r*0.72} 0 0 1 {cx - r*0.1},{base - h + r*0.28}" stroke="#fff" stroke-width="{max(5, w*0.022):.0f}" fill="none" opacity=".45" stroke-linecap="round"/>'
                 f'<path d="M{cx - r*0.55},{base - h*0.3} V{base - h*0.55}" stroke="#fff" stroke-width="{max(3, w*0.012):.0f}" opacity=".3" stroke-linecap="round"/>'
                 f'<path d="M{cx + r*0.78},{base - h + r*0.75} A{r*0.78},{r*0.78} 0 0 0 {cx + r*0.45},{base - h + r*0.32}" stroke="#fff" stroke-width="{max(3, w*0.012):.0f}" fill="none" opacity=".35" stroke-linecap="round"/>'
                 f'<path d="{shape}" fill="none" stroke="#d8ecff" stroke-width="{max(4, w*0.014):.0f}" opacity=".85"/></g>')
        ck = (f"M{cx + r*0.1},{base - h*0.55} l{-w*0.08},{-h*0.08} l{w*0.04},{-h*0.07} l{-w*0.09},{-h*0.06} "
              f"M{cx + r*0.1},{base - h*0.55} l{w*0.12},{h*0.03} l{w*0.06},{-h*0.06} l{w*0.1},{h*0.02} "
              f"M{cx + r*0.1},{base - h*0.55} l{w*0.02},{h*0.1} l{-w*0.07},{h*0.07} l{w*0.03},{h*0.09} "
              f"M{cx + r*0.1},{base - h*0.55} l{-w*0.13},{h*0.04} l{-w*0.08},{-h*0.03}")
        o.append(f'<path id="{did}ck" d="{ck}" stroke="#ffffff" stroke-width="{max(3, w*0.009):.1f}" fill="none" stroke-linejoin="bevel" '
                 f'stroke-dasharray="{h*1.6:.0f}" stroke-dashoffset="{h*1.6:.0f}" opacity=".95"/>')
    else:
        # broken: only a jagged glass rim is left, shards on the pedestal
        o.append(f'<path d="M{cx - r},{base} V{base - h*0.28} L{cx - r*0.8},{base - h*0.2} L{cx - r*0.6},{base - h*0.33} L{cx - r*0.45},{base - h*0.12} '
                 f'L{cx - r*0.2},{base - h*0.06} M{cx + r},{base} V{base - h*0.36} L{cx + r*0.78},{base - h*0.18} L{cx + r*0.6},{base - h*0.26} L{cx + r*0.38},{base - h*0.08}" '
                 f'stroke="#d8ecff" stroke-width="{max(4, w*0.014):.0f}" fill="none" opacity=".85"/>')
    o.append(f'<rect x="{cx - r - 18}" y="{base}" width="{w + 36}" height="{ph:.0f}" rx="8" fill="#1c1e27" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{cx - r}" y="{base + ph*0.42:.0f}" width="{w}" height="{max(4, ph*0.14):.0f}" fill="{RED}" opacity=".85"/>')
    if broken:
        o.append("".join(f'<path d="M{cx + dx},{base - 2} l{a},{-b} l{a},{b}z" fill="#d8ecff" opacity=".6"/>' for dx, a, b in
                         ((-r*0.7, 10, 18), (-r*0.3, 14, 10), (r*0.2, 8, 16), (r*0.6, 12, 12))))
    o.append(f'<path id="{did}dm" d="{shape}" fill="#000" opacity="0"/>')
    if sel:
        o.append(f'<g id="{did}hl" opacity="0"><path d="{dome_shape(cx, base + ph + 8, w + 30, h + ph + 24)}" fill="none" stroke="{RED}" stroke-width="22" opacity=".25"/>'
                 f'<path d="{dome_shape(cx, base + ph + 8, w + 30, h + ph + 24)}" fill="none" stroke="{RED}" stroke-width="8"/>'
                 + (f'<path d="M{cx - 18},{base - h - 44} l18,22 l18,-22z" fill="{RED}"/>' if h > 500 else '') + '</g>')
    o.append('</g>')
    if name:
        o.append(f'<text x="{cx}" y="{base + ph + 42:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{30 if len(name) <= 10 else 25}" fill="{acc}" stroke="#000" stroke-width="4" paint-order="stroke">{name}</text>')
    o.append('</g>')
    return "".join(o)


def info_panel(prefix, entries, y0=1150):
    """big readable description of the highlighted entry (name + ability)"""
    o = [f'<rect x="60" y="{y0}" width="960" height="250" rx="20" fill="#08080c" opacity=".88" stroke="#2d2f3c" stroke-width="4"/>']
    for k, (name, sub, ability, accent) in enumerate(entries):
        lines = [ln for ln in ability.split(". ") if ln]
        txt = "".join(f'<text x="540" y="{y0 + 162 + j*48}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="38" fill="#fff">{ln.rstrip(".")}{"." if len(lines) > 1 else ""}</text>' for j, ln in enumerate(lines))
        o.append(f'<g id="{prefix}{k}" opacity="0"><text x="540" y="{y0 + 86}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{60 if len(name) <= 12 else 50}" fill="{accent}">{name}</text>'
                 f'{f"<text x=540 y={y0 + 120} text-anchor=middle font-family=Montserrat font-weight=800 font-size=24 fill=#9aa0b0>{sub}</text>" if sub else ""}{txt}</g>')
    return "".join(o)


def title(prefix, l1, l2, sub):
    return (f'<g id="{prefix}" font-family="Montserrat" font-weight="900">'
            f'<text x="60" y="206" font-size="70" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">{l1}</text>'
            f'<text x="56" y="318" font-size="112" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke">{l2}</text>'
            f'<text x="62" y="378" font-size="26" font-weight="800" letter-spacing="3" fill="#9aa0b0">{sub}</text></g>')


def cycle_times(t0, t1, steps):
    gaps = [0.08 + 0.5 * (k / (steps - 1)) ** 2.4 for k in range(steps - 1)]
    s = sum(gaps)
    out, t = [t0], t0
    for g in gaps:
        t += g * (t1 - t0) / s
        out.append(round(t, 3))
    return out


TICKS = []       # (time, kind) for the synthesized UI sound track


def run_selection(prefix, info_prefix, t0, t1, pick, steps=14):
    """highlight jumps from box to box (roulette), slows down and lands on pick"""
    centers = CENTERS[prefix]
    n = len(centers)
    seq = [(k + (pick - (steps - 1)) % n) % n for k in range(steps)]
    times = cycle_times(t0, t1, steps)
    prev = None
    for k, (t, i) in enumerate(zip(times, seq)):
        if prev is not None:
            at(t, f"#{prefix}{prev}hl", opacity=0); at(t, f"#{prefix}{prev}dm", opacity=DIM[prefix])
            at(t, f"#{prefix}{prev}gw", opacity=0); at(t, f"#{info_prefix}{prev}", opacity=0)
            at(t, f"#{prefix}{prev}in", scale=1, svgOrigin=centers[prev])
        at(t, f"#{prefix}{i}hl", opacity=1); at(t, f"#{prefix}{i}dm", opacity=0)
        at(t, f"#{prefix}{i}gw", opacity=1); at(t, f"#{info_prefix}{i}", opacity=1)
        tween(t, f"#{prefix}{i}in", 0.12, ease="back.out(3)", frm={"scale": 1.0, "svgOrigin": centers[i]}, scale=1.05)
        TICKS.append((t, "tick"))
        prev = i
    return times[-1]


DIM = {"mc": 0.55, "ic": 0.45}
GRID_X = [185, 540, 895]
GRID_BASE = [815, 1300]
GRID_W, GRID_H = 300, 375


def monster_grid(start, end):
    """round 1: the six domes in a 3 x 2 grid; the Hollow's dome is broken (he got out)"""
    prefix, ip = "mc", "mi"
    domes, entries, pids, centers = [], [], [], []
    for i, k in enumerate(M_ORDER):
        cx, base = GRID_X[i % 3], GRID_BASE[i // 3]
        p = f"{prefix}a{i}"
        domes.append(dome(f"{prefix}{i}", k, p, cx, base, GRID_W, GRID_H, broken=(k == "hollow"), eyes=True,
                          name=C.MONSTERS[k]["name"], sel=True))
        d = C.MONSTERS[k]
        entries.append((d["name"], "", d["ability"], d["accent"]))
        pids.append((k, p))
        centers.append(f"{cx} {base - GRID_H/2}")
    CENTERS[prefix] = centers
    inner = (hall_bg(1, beams=False) + title(prefix + "t", "WÄHLE DEIN", "MONSTER", "RUNDE 1 / 2 · 6 KUPPELN")
             + "".join(domes) + info_panel(ip, entries, y0=1420) + VIGN)
    inner = inner.replace(f'<rect x="60" y="1420" width="960" height="250"', f'<rect x="60" y="1420" width="960" height="190"')
    sid = scene(start, end, inner, cam=(1.0, 1.02), bg="#07070b")
    for i in range(6):
        at(start, f"#{prefix}{i}dm", opacity=DIM[prefix] * 0.6)
    return sid, prefix, ip, pids


def select_screen(start, end, kind_list, pick, round_no, is_item):
    """round 2: item cards in a row (the chosen monster stays faded behind)"""
    prefix, ip = "ic", "ii"
    arts, entries, pids = [], [], []
    for i, k in enumerate(kind_list):
        cx = CARD_X[i] + CARD_W / 2
        d = C.ITEMS[k]
        p = f"{prefix}a{i}"
        art = f'<g transform="translate({cx},{CARD_Y + 270}) scale({I_SCALE[k]})">{C.item(k, p)}</g>'
        arts.append(card(prefix, i, art, d["name"].replace("THE ", ""), TAG_I[k], d["accent"]))
        entries.append((d["name"], d["de"], d["ability"], d["accent"]))
        pids.append((k, p))
    CENTERS[prefix] = [f"{CARD_X[i] + CARD_W/2} {CARD_Y + CARD_H/2}" for i in range(4)]
    head = title(prefix + "t", "WÄHLE SEINE", "WAFFE", f"RUNDE {round_no} / 2 · FÜR THE HOLLOW")
    back = (f'<g id="{prefix}bk" opacity=".22"><g transform="translate(540,1480) scale(0.9)">{C.hollow(prefix + "H", eyes=True)}</g></g>')
    inner = (hall_bg(round_no) + back + head + f'<g id="{prefix}row">' + "".join(arts) + '</g>'
             + info_panel(ip, entries) + VIGN)
    sid = scene(start, end, inner, cam=(1.0, 1.02), bg="#07070b")
    for i in range(4):
        at(start, f"#{prefix}{i}dm", opacity=DIM[prefix])
    return sid, prefix, ip, pids


# ---- INTRO: "EIN MONSTER BRICHT AUS." swipe through the dome hall, one dome breaks
SW_GAP = 760                   # distance between domes in the hall
SW_W, SW_H, SW_BASE = 600, 1000, 1480
SWIPE_STOPS = [(0.0, 0), (1.0, 1), (2.1, 2), (3.2, 3)]   # (start of swipe, index it arrives at)
SWIPE_DUR = 0.42
CRACK_T, SHATTER_T, INTRO_END = 4.32, 6.1, 7.3
HID = M_ORDER.index("hollow")


def shards(did, cx, cy, n=18, seed=5):
    rng = random.Random(seed)
    o = [f'<g id="{did}sh" opacity="0">']
    for k in range(n):
        a = 2 * math.pi * k / n + rng.uniform(-0.2, 0.2)
        x, y = cx + math.cos(a) * rng.uniform(40, 220), cy + math.sin(a) * rng.uniform(60, 380)
        sz = rng.uniform(18, 46)
        o.append(f'<path id="{did}s{k}" d="M{x:.0f},{y:.0f} l{sz:.0f},{sz*0.3:.0f} l{-sz*0.5:.0f},{sz*0.9:.0f}z" fill="#d8ecff" opacity=".85" stroke="#fff" stroke-width="2"/>')
    o.append('</g>')
    return "".join(o), rng


def intro_domes():
    t0, t1 = 0.0, INTRO_END
    o = [f'<rect width="{W}" height="{H}" fill="url(#hall)"/>',
         f'<circle id="dmglow" cx="540" cy="980" r="980" fill="url(#redglow)" opacity=".28"/>']
    hall = []
    total_w = SW_GAP * 5 + 2400
    # back wall with pillars + floor, moving with the domes (it is one long hall)
    hall.append(f'<rect x="-1200" y="1480" width="{total_w}" height="440" fill="#0b0a0f"/>')
    for k in range(-2, 9):
        x = 540 + k * SW_GAP + SW_GAP / 2
        hall.append(f'<rect x="{x - 26}" y="0" width="52" height="1480" fill="#0d0e15"/>'
                    f'<path d="M{x - 90},0 h180 l-60,110 h-60z" fill="#14151e"/>')
    for i, k in enumerate(M_ORDER):
        cx = 540 + i * SW_GAP
        hall.append(f'<path d="M{cx - 40},0 L{cx + 40},0 L{cx + 330},{SW_BASE} L{cx - 330},{SW_BASE}z" fill="#dfe8ff" opacity=".05"/>'
                    f'<path d="M{cx - 70},0 h140 v26 h-140z" fill="#1c1e27"/><circle cx="{cx}" cy="40" r="16" fill="#ffe9c4" class="lamp"/>')
        hall.append(dome(f"sd{i}", k, f"sm{i}", cx, SW_BASE, SW_W, SW_H, eyes=False))
    shd, _ = shards("sd", 540 + HID * SW_GAP, SW_BASE - SW_H * 0.55)
    smoke = "".join(f'<circle cx="{540 + HID*SW_GAP + dx}" cy="{SW_BASE - dy}" r="{r}" fill="#8f95a3"/>' for dx, dy, r in
                    ((-230, 90, 120), (210, 110, 130), (-70, 60, 110), (90, 70, 120), (-300, 300, 100), (300, 340, 100), (-250, 620, 90), (260, 700, 90)))
    hall.append(shd + f'<g id="sdsm" opacity="0">{smoke}</g>')
    o.append(f'<g id="zoomg"><g id="strip">{"".join(hall)}</g></g>')
    o.append(f'<rect id="rmfl" width="{W}" height="{H}" fill="#000" opacity="0"/>')
    # game UI: names, page dots, swipe finger, headline
    names = "".join(f'<text id="sn{i}" x="540" y="1640" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" '
                    f'fill="{C.MONSTERS[k]["accent"]}" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">{C.MONSTERS[k]["name"]}</text>'
                    for i, k in enumerate(M_ORDER))
    dots = "".join(f'<circle id="dt{i}" cx="{540 + (i - 2.5) * 34}" cy="1700" r="9" fill="#5a5e6e"/>' for i in range(6))
    o.append(f'<g id="ui">{names}{dots}'
             f'<text x="135" y="1655" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="72" fill="#fff" opacity=".5">‹</text>'
             f'<text x="945" y="1655" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="72" fill="#fff" opacity=".5">›</text>'
             f'<g id="fing" opacity="0"><circle cx="0" cy="0" r="46" fill="#fff" opacity=".25"/><circle cx="0" cy="0" r="26" fill="#fff" opacity=".75"/></g></g>')
    o.append(f'<g id="ttl" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="tt1" x="540" y="250" font-size="104" fill="#fff" stroke="#000" stroke-width="7" paint-order="stroke" opacity="0">EIN MONSTER</text>'
             f'<text id="tt2" x="540" y="372" font-size="118" fill="{RED}" stroke="#000" stroke-width="7" paint-order="stroke" opacity="0">BRICHT AUS.</text></g>'
             f'<g id="frei" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="150" y="250" width="780" height="150" rx="14" fill="none" stroke="{RED}" stroke-width="12" transform="rotate(-6 540 325)"/>'
             f'<text x="540" y="362" font-size="92" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke" transform="rotate(-6 540 325)">AUSGEBROCHEN</text></g>')
    o.append(VIGN)
    sid = scene(t0, t1, "".join(o), cam=None, bg="#060609")

    # headline slams in at once
    tween(0.08, "#tt1", 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.9, "svgOrigin": "540 220"}, opacity=1, scale=1)
    tween(0.42, "#tt2", 0.24, ease="back.out(2.5)", frm={"opacity": 0, "scale": 2.3, "svgOrigin": "540 340"}, opacity=1, scale=1)
    shake(f"#{sid}c", 0.5, 16)
    loop(0.0, CRACK_T, "#dmglow", 0.8, {"opacity": 0.2}, {"opacity": 0.38})
    TICKS.extend([(0.08, "boom"), (0.42, "boom")])

    # every monster moves inside its dome
    for i, k in enumerate(M_ORDER):
        monster_life(k, f"sm{i}", t0, CRACK_T if k == "hollow" else t1, seed=11 + i)
    # swipes: finger drags right->left, strip follows, a stop at every dome
    at(0.0, "#strip", x=0)
    at(0.0, "#sn0", opacity=1); at(0.0, "#dt0", attr={"fill": RED, "r": 12})
    for ts, i in SWIPE_STOPS[1:]:
        tween(ts, "#strip", SWIPE_DUR, ease="power3.inOut", x=-i * SW_GAP)
        tween(ts - 0.05, "#fing", SWIPE_DUR + 0.05, ease="power2.inOut", frm={"opacity": 0.9, "x": 820, "y": 1500}, x=260, y=1480)
        at(ts + SWIPE_DUR + 0.02, "#fing", opacity=0)
        at(ts + 0.08, f"#sn{i-1}", opacity=0); at(ts + 0.08, f"#dt{i-1}", attr={"fill": "#5a5e6e", "r": 9})
        tween(ts + SWIPE_DUR - 0.08, f"#sn{i}", 0.2, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.4, "svgOrigin": "540 1620"}, opacity=1, scale=1)
        at(ts + SWIPE_DUR - 0.08, f"#dt{i}", attr={"fill": RED, "r": 12})
        TICKS.extend([(ts, "whoosh"), (ts + SWIPE_DUR - 0.04, "soft")])
    # the user swipes on to the next dome ... and the Hollow's dome cracks
    ts = 3.62 + 0.4
    tween(ts, "#strip", CRACK_T - ts, ease="power2.in", x=-(HID + 0.22) * SW_GAP)
    tween(ts - 0.05, "#fing", CRACK_T - ts + 0.05, ease="power2.in", frm={"opacity": 0.9, "x": 820, "y": 1500}, x=640, y=1495)
    at(CRACK_T, "#fing", opacity=0)
    at(ts + 0.1, f"#sn{HID}", opacity=0)
    TICKS.append((ts, "whoosh"))
    # CRACK: the swipe is ripped back, light flickers, headline goes away
    tween(CRACK_T, "#strip", 0.28, ease="back.out(2.2)", x=-HID * SW_GAP)
    tween(CRACK_T, "#ttl", 0.2, ease="power2.in", opacity=0, y=-40)
    tween(CRACK_T, f"#sd{HID}ck", 0.12, ease="power3.out", attr={"stroke-dashoffset": SW_H * 1.6 * 0.72})
    shake(f"#sd{HID}in", CRACK_T, 14, 8)
    flicker("#rmfl", CRACK_T, [(0, 0.85), (0.06, 0.1), (0.14, 0.8), (0.22, 0), (0.42, 0.7), (0.5, 0), (1.4, 0.6), (1.48, 0)])
    flicker(".lamp", CRACK_T, [(0, 0.1), (0.06, 1), (0.14, 0.1), (0.22, 1)])
    tween(CRACK_T + 0.3, f"#sn{HID}", 0.2, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.6, "svgOrigin": "540 1620"}, opacity=1, scale=1)
    tween(CRACK_T, "#dmglow", 0.4, ease="power2.out", opacity=0.75)
    TICKS.extend([(CRACK_T, "boom"), (CRACK_T, "stamp")])
    # he turns his head (no face) ... the eyes ignite red
    m = f"sm{HID}"
    tween(CRACK_T + 0.25, f"#{m}hd", 0.9, ease="sine.inOut", rotation=-16, svgOrigin=_o(C.PIVOT["hollow"]["hd"]))
    tween(CRACK_T + 1.15, f"#{m}hd", 0.25, ease="power3.out", rotation=4, svgOrigin=_o(C.PIVOT["hollow"]["hd"]))
    tween(CRACK_T + 1.15, f"#{m}ey", 0.18, ease="power2.out", opacity=1)
    tween(CRACK_T + 1.15, f"#{m}ey .glow", 0.3, ease="power2.out", opacity=0.55)
    TICKS.append((CRACK_T + 1.15, "boom"))
    # the camera pushes in on the dome; more cracks; he presses against the glass
    tween(CRACK_T + 0.45, "#zoomg", SHATTER_T - CRACK_T - 0.45, ease="power2.in", frm={"scale": 1, "svgOrigin": "540 1000"}, scale=1.55)
    tween(CRACK_T + 1.2, f"#sd{HID}ck", 0.15, ease="power3.out", attr={"stroke-dashoffset": SW_H * 1.6 * 0.4})
    tween(CRACK_T + 1.55, f"#sd{HID}ck", 0.12, ease="power3.out", attr={"stroke-dashoffset": 0})
    tween(CRACK_T + 1.0, f"#{m}al", 0.35, ease="power2.out", rotation=25, svgOrigin=_o(C.PIVOT["hollow"]["al"]))
    tween(CRACK_T + 1.0, f"#{m}ar", 0.35, ease="power2.out", rotation=-25, svgOrigin=_o(C.PIVOT["hollow"]["ar"]))
    t, k = CRACK_T + 0.3, 0
    while t < SHATTER_T:                    # the dome trembles harder and harder
        a = 3 + 10 * (t - CRACK_T) / (SHATTER_T - CRACK_T)
        at(t, f"#sd{HID}", x=round(a if k % 2 else -a, 1))
        t += 0.05; k += 1
    at(SHATTER_T, f"#sd{HID}", x=0)
    for tb in (CRACK_T + 0.5, CRACK_T + 0.95, CRACK_T + 1.3, CRACK_T + 1.55, CRACK_T + 1.72):
        TICKS.append((tb, "beat"))
    TICKS.append((SHATTER_T - 0.75, "rise"))
    # SHATTER: flash, the glass bursts (stylised shards), smoke; he steps out of the smoke
    at(SHATTER_T, f"#sd{HID}gl", opacity=0); at(SHATTER_T, f"#sd{HID}ck", opacity=0)
    at(SHATTER_T, "#sdsh", opacity=1)
    cx, cy = 540 + HID * SW_GAP, SW_BASE - SW_H * 0.55
    rng = random.Random(8)
    for k in range(18):
        a = 2 * math.pi * k / 18
        d = rng.uniform(500, 900)
        tween(SHATTER_T, f"#sds{k}", 0.8, ease="power2.out", x=round(math.cos(a) * d), y=round(math.sin(a) * d * 0.9 + 200),
              rotation=rng.randint(-300, 300), svgOrigin=f"{cx} {cy}", opacity=0)
    tween(SHATTER_T, "#sdsm", 0.15, ease="power2.out", frm={"opacity": 0, "scale": 0.6, "svgOrigin": f"{cx} {SW_BASE - 400}"}, opacity=0.8, scale=1)
    tween(SHATTER_T + 0.35, "#sdsm", 0.7, ease="power1.in", scale=1.5, opacity=0, svgOrigin=f"{cx} {SW_BASE - 400}")
    flash(SHATTER_T, "#fff", 0.95, 0.35)
    flash(SHATTER_T + 0.05, RED, 0.5, 0.5)
    shake(f"#{sid}c", SHATTER_T, 30, 12)
    tween(SHATTER_T, f"#{m}al", 0.3, ease="power2.out", rotation=8, svgOrigin=_o(C.PIVOT["hollow"]["al"]))
    tween(SHATTER_T, f"#{m}ar", 0.3, ease="power2.out", rotation=-8, svgOrigin=_o(C.PIVOT["hollow"]["ar"]))
    tween(SHATTER_T + 0.3, f"#sd{HID}m", INTRO_END - SHATTER_T - 0.3, ease="power2.out",
          frm={"scale": 1, "svgOrigin": f"{cx} {SW_BASE}"}, scale=1.22, y=90)
    tween(SHATTER_T + 0.3, f"#{m}ll", 0.35, ease="steps(3)", rotation=-14, svgOrigin=_o(C.PIVOT["hollow"]["ll"]), yoyo=True, repeat=1)
    tween(SHATTER_T + 0.65, f"#{m}lr", 0.35, ease="steps(3)", rotation=14, svgOrigin=_o(C.PIVOT["hollow"]["lr"]), yoyo=True, repeat=1)
    tween(SHATTER_T + 0.35, "#frei", 0.22, ease="back.out(3)", frm={"opacity": 0, "scale": 2.2, "svgOrigin": "540 325"}, opacity=1, scale=1)
    shake(f"#{sid}c", SHATTER_T + 0.4, 14)
    TICKS.extend([(SHATTER_T, "land"), (SHATTER_T + 0.38, "stamp"), (INTRO_END - 0.3, "whoosh")])
    tween(INTRO_END - 0.3, f"#{sid}", 0.3, ease="power2.in", opacity=0)


def intro():
    intro_domes()
    T1 = INTRO_END - 0.05            # round 1 starts right after the breakout
    countdown(T1 + 0.1, T1 + 10.1)
    s1, pre, ip, pids = monster_grid(T1, R1_END)
    tween(T1, f"#{pre}t", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -80}, opacity=1, x=0)
    for i in range(6):
        tween(T1 + 0.03 + i * 0.05, f"#{pre}{i}", 0.4, ease="back.out(1.4)", frm={"y": 500, "opacity": 0}, y=0, opacity=1)
    TICKS.append((T1, "whoosh"))
    for k, p in pids:
        monster_life(k, p, T1, R1_END, seed=len(k))
    land = run_selection(pre, ip, T1 + 0.5, R1_LAND, M_PICK, steps=16)
    flash(land, RED, 0.35, 0.3)
    shake(f"#{s1}c", land, 14)
    for i in range(6):
        if i != M_PICK:
            tween(land + 0.1, f"#{pre}{i}", 0.3, ease="power2.in", opacity=0.15)
    TICKS.append((land, "land"))
    # --- confirm: the chosen monster big in the middle
    confirm_hollow(R1_END - 0.1, R2_START + 0.15)
    # --- round 2: weapons / supernatural items
    t2 = R2_START
    s2, pre2, ip2, ipids = select_screen(t2, R2_END, I_ORDER, I_PICK, 2, True)
    tween(t2, f"#{pre2}t", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -80}, opacity=1, x=0)
    for i in range(4):
        tween(t2 + 0.05 + i * 0.08, f"#{pre2}{i}", 0.5, ease="power3.out", frm={"y": 1100}, y=0)
    TICKS.append((t2 + 0.05, "whoosh"))
    tween(t2, f"#{pre2}bk", R2_END - t2, ease="sine.inOut", frm={"scale": 1.05, "svgOrigin": "540 1400"}, scale=1.0)
    monster_life("hollow", pre2 + "H", t2, R2_END, seed=9)
    for k, p in ipids:
        item_life(k, p, t2, R2_END)
    land2 = run_selection(pre2, ip2, t2 + 0.6, R2_LAND, I_PICK, steps=13)
    flash(land2, RED, 0.35, 0.3)
    shake(f"#{s2}c", land2, 14)
    for i in range(4):
        if i != I_PICK:
            tween(land2 + 0.1, f"#{pre2}{i}", 0.25, ease="power2.in", opacity=0.15)
    TICKS.append((land2, "land"))
    combo(R2_END - 0.1, STORY0 + 0.05)


def confirm_hollow(t0, t1):
    tn = FT(3.8)                     # "The Hollow" is spoken
    rays = "".join(f'<path d="M540,900 L{540 + 1600*math.cos(a):.0f},{900 + 1600*math.sin(a):.0f} L{540 + 1600*math.cos(a + 0.12):.0f},{900 + 1600*math.sin(a + 0.12):.0f}z" fill="{RED}" opacity=".07"/>'
                   for a in [k * math.pi / 9 for k in range(18)])
    inner = (f'<rect width="{W}" height="{H}" fill="#060508"/><circle cx="540" cy="900" r="950" fill="url(#redglow)" opacity=".55"/>'
             f'<g id="cfr">{rays}</g>'
             f'<g id="cfm"><g transform="translate(540,1530) scale(0.94)">{C.hollow("cfH", eyes=True)}</g></g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="cfn" x="480" y="228" font-size="100" fill="{RED}" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">THE HOLLOW</text>'
             f'<text id="cfa" x="480" y="290" font-size="36" font-weight="800" fill="#fff" opacity="0">BEWEGT SICH NUR IM DUNKELN</text>'
             f'<g id="cfs" opacity="0"><rect x="300" y="1290" width="480" height="104" rx="12" fill="none" stroke="{RED}" stroke-width="10" transform="rotate(-7 540 1342)"/>'
             f'<text x="540" y="1370" font-size="74" fill="{RED}" transform="rotate(-7 540 1342)">GEWÄHLT</text></g></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.07), origin="50% 30%", bg="#060508")
    tween(t0, "#cfm", 0.45, ease="back.out(1.6)", frm={"scale": 0.42, "x": 0, "y": -260, "opacity": 0.3, "svgOrigin": "540 1530"}, scale=1, y=0, opacity=1)
    tween(t0, "#cfr", t1 - t0, ease="none", frm={"rotation": 0, "svgOrigin": "540 900"}, rotation=25)
    tween(tn, "#cfn", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.8, "svgOrigin": "540 200"}, opacity=1, scale=1)
    tween(tn + 0.34, "#cfa", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(tn + 0.5, "#cfs", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 2.2, "svgOrigin": "540 1342"}, opacity=1, scale=1)
    shake(f"#{sid}c", tn + 0.52, 18)
    monster_life("hollow", "cfH", t0, t1, seed=4)
    tween(tn + 0.04, "#cfH .glow", 0.3, ease="power2.out", frm={"opacity": 0.2}, opacity=0.6)
    tween(t1 - 0.55, f"#{sid}", 0.55, ease="power1.in", opacity=0)
    TICKS.extend([(t0, "whoosh"), (tn, "boom"), (tn + 0.52, "stamp")])


def combo(t0, t1):
    inner = (f'<rect width="{W}" height="{H}" fill="#060508"/><circle cx="700" cy="930" r="1000" fill="url(#redglow)" opacity=".5"/>'
             f'<g id="cbm"><g transform="translate(300,1560) scale(0.82)">{C.hollow("cbH", eyes=True)}</g></g>'
             f'<g id="cbl"><g transform="translate(720,960) scale(1.35)">{C.lantern("cbL")}</g></g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="cb1" x="540" y="200" font-size="84" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke">THE HOLLOW</text>'
             f'<text id="cb2" x="540" y="278" font-size="64" fill="#fff">+</text>'
             f'<text id="cb3" x="500" y="356" font-size="60" fill="#ff6a3a" stroke="#000" stroke-width="5" paint-order="stroke">THE BLOOD LANTERN</text>'
             f'<text id="cb4" x="740" y="1420" font-size="60" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">ÜBERLEBE</text>'
             f'<text id="cb5" x="740" y="1490" font-size="60" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">DIE <tspan fill="{RED}">NACHT.</tspan></text></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#060508")
    tween(t0, "#cbm", 0.4, ease="power3.out", frm={"x": -500, "opacity": 0}, x=0, opacity=1)
    tween(t0 + 0.05, "#cbl", 0.45, ease="back.out(1.8)", frm={"y": 900, "scale": 0.4, "svgOrigin": "720 960"}, y=0, scale=1)
    for k, n in enumerate(("cb1", "cb2", "cb3")):
        tween(t0 + 0.1 + k * 0.14, f"#{n}", 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.7, "svgOrigin": "540 300"}, opacity=1, scale=1)
    for k, n in enumerate(("cb4", "cb5")):
        tween(t0 + 0.9 + k * 0.15, f"#{n}", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    monster_life("hollow", "cbH", t0, t1, seed=12)
    lantern_life("cbL", t0, t1, swing=6)
    tz = t1 - 0.6                      # zoom into the lantern flame -> the story starts inside its red light
    tween(tz, f"#{sid}", t1 - tz, ease="power3.in", scale=7, x=-180 * 7 + 180, y=-60 * 7 + 60, transformOrigin="50% 50%")
    flash(t1 - 0.18, "#ff3a1a", 0.9, 0.5)
    TICKS.extend([(t0, "whoosh"), (t0 + 0.1, "boom"), (tz, "rise")])


def countdown(t0=2.0, t1=12.0):
    cx, cy, r = 962, 230, 60
    circ = round(2 * math.pi * r, 1)
    nums = "".join(f'<text id="cd{n}" x="{cx}" y="{cy + 20}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="56" '
                   f'fill="{RED if n <= 3 else "#fff"}" opacity="0">{n}</text>' for n in range(11))
    html = svg(f'<g id="cdg"><circle cx="{cx}" cy="{cy}" r="{r + 12}" fill="#07070b" opacity=".9"/>'
               f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2d2f3c" stroke-width="10"/>'
               f'<circle id="cdr" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" '
               f'stroke-dasharray="{circ}" stroke-dashoffset="0" transform="rotate(-90 {cx} {cy})"/>{nums}'
               f'<text x="{cx}" y="{cy + r + 42}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="20" letter-spacing="3" fill="#9aa0b0">SEK.</text></g>')
    overlay(t0, t1 + 0.4, html, z=5)
    tween(t0, "#cdg", 0.3, ease="back.out(2)", frm={"opacity": 0, "scale": 0.4, "svgOrigin": f"{cx} {cy}"}, opacity=1, scale=1)
    tween(t0, "#cdr", t1 - t0, ease="none", frm={"attr": {"stroke-dashoffset": 0}}, attr={"stroke-dashoffset": circ})
    for k, n in enumerate(range(10, -1, -1)):
        t = t0 + k
        at(t, f"#cd{n}", opacity=1)
        if n < 10:
            at(t, f"#cd{n+1}", opacity=0)
        tween(t, f"#cd{n}", 0.25, ease="back.out(3)", frm={"scale": 1.5 if n <= 3 else 1.2, "svgOrigin": f"{cx} {cy}"}, scale=1)
        TICKS.append((t, "count_hi" if n <= 3 else "count"))
    tween(t1 + 0.1, "#cdg", 0.3, ease="power2.in", opacity=0, scale=0.6, svgOrigin=f"{cx} {cy}")



# ----------------------------------------------------------------- story scenes
LANT_FLAME = [1.0]     # current flame size (shrinks during the story)


def world(seed, **kw):
    p = uid("w")
    w, info = F.world(p, seed=seed, bus_stop=False, lamp=False, dirt=True, **kw)
    return p, w, info


def lantern_close(t0, t1, flame0, flame1, x=540, y=880, s=2.1, flick=None, out_at=None, hand=True, push=(1.0, 1.08)):
    """big lantern held up by the hero's black hand. flick: list of times with a flicker; out_at: dies"""
    p = uid("L")
    bp, bw, _ = world(21, fg_grass=False)
    hand_svg = (f'<rect x="-58" y="-1100" width="116" height="870" fill="{F.SHIRT}" stroke="{INK}" stroke-width="10"/>'
                + "".join(f'<rect x="{x}" y="-1100" width="9" height="866" fill="{F.STRIPE}"/>' for x in (-38, -12, 14, 40))
                + f'<circle cx="0" cy="-200" r="50" fill="{INK}"/>') if hand else ""
    inner = (bw + '<rect width="1080" height="1920" fill="#05060a" opacity=".62"/>'
             + f'<circle id="{p}rg" cx="{x}" cy="{y}" r="760" fill="url(#redpool)" style="mix-blend-mode:screen"/>'
             + f'<g transform="translate({x},{y}) scale({s})"><g id="{p}all">{C.lantern(p)}{hand_svg}</g></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=push, origin=f"{x/10.8:.0f}% {y/19.2:.0f}%")
    loop(t0, t1, f"#{p}all", 1.6, {"rotation": -3, "svgOrigin": "0 -200"}, {"rotation": 3})
    rng = random.Random(int(t0 * 10))
    t = t0
    while t < t1 - 0.05:
        k = (t - t0) / max(0.01, t1 - t0)
        fl = flame0 + (flame1 - flame0) * k
        if out_at and t >= out_at:
            fl = 0.0
        at(t, f"#{p}fl", scaleY=round(fl * rng.uniform(0.85, 1.1), 3), scaleX=round(max(0.0, fl * rng.uniform(0.9, 1.05)), 3), svgOrigin="0 60")
        at(t, f"#{p}gl", opacity=round(min(1, fl * rng.uniform(0.8, 1.0)), 2))
        at(t, f"#{p}rg", opacity=round(min(1, fl * rng.uniform(0.75, 1.0)), 2))
        t += 0.08
    for tf in (flick or []):
        flicker(f"#{p}fl", tf, [(0, 0.1), (0.07, 1), (0.13, 0.05), (0.2, 0.8), (0.26, 0.1), (0.33, 1)])
        flicker(f"#{p}rg", tf, [(0, 0.1), (0.07, 0.9), (0.13, 0.05), (0.2, 0.7), (0.26, 0.1), (0.33, 0.9)])
    return sid, p


def hollow_at(x, y, s, extra=""):
    p = uid("H")
    return p, f'<g transform="translate({x},{y}) scale({s})" {extra}>{C.hollow(p, eyes=True)}</g>'


def frozen(p, t0, t1):
    """in the light the Hollow never moves: only the eyes pulse"""
    loop(t0, t1, f"#{p}ey .glow", 0.8, {"opacity": 0.2}, {"opacity": 0.7})


def house(x, base, w, h, lit=True, pid=None):
    win = "#ffcf6b" if lit else "#11131a"
    glow = f'<circle cx="{x + w*0.5:.0f}" cy="{base - h*0.55:.0f}" r="{w*0.9:.0f}" fill="#ffcf6b" opacity=".12"/>' if lit else ""
    return (f'<g id="{pid or uid("hs")}"><path d="M{x},{base} V{base-h} L{x+w/2},{base-h-w*0.45} L{x+w},{base-h} V{base}z" fill="#0c0e15" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x + w*0.12:.0f}" y="{base - h*0.42:.0f}" width="{w*0.2:.0f}" height="{h*0.42:.0f}" fill="#06070b"/>'
            f'{glow}<rect x="{x + w*0.52:.0f}" y="{base - h*0.7:.0f}" width="{w*0.26:.0f}" height="{h*0.3:.0f}" fill="{win}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x + w*0.65:.0f},{base - h*0.7:.0f} V{base - h*0.4:.0f} M{x + w*0.52:.0f},{base - h*0.55:.0f} H{x + w*0.78:.0f}" stroke="{INK}" stroke-width="4"/></g>')


def interior(p, door_open=False, lamp_dead=True):
    """inside the house: wooden walls, door in the middle, window left, table with a cold oil lamp"""
    o = [f'<rect width="{W}" height="{H}" fill="#120d0b"/>']
    for k in range(14):
        o.append(f'<rect x="{k*80}" y="0" width="78" height="1500" fill="url(#wood)" opacity=".9"/>')
    o.append('<rect y="1500" width="1080" height="420" fill="#1c1410"/><rect y="1500" width="1080" height="14" fill="#0a0706"/>')
    # window (dark), moonlight
    o.append('<rect x="70" y="520" width="260" height="340" fill="#0a1020" stroke="#2a1f18" stroke-width="22"/>'
             '<path d="M200,520 V860 M70,690 H330" stroke="#2a1f18" stroke-width="14"/>'
             '<path d="M90,540 L150,540 L90,620z" fill="#9fb3ff" opacity=".18"/>')
    # door
    o.append(f'<rect x="420" y="760" width="300" height="740" fill="#050507"/>')
    if door_open:
        o.append(f'<g id="{p}out"><circle cx="560" cy="1010" r="7" fill="{RED}"/><circle cx="590" cy="1010" r="7" fill="{RED}"/>'
                 f'<circle cx="575" cy="1010" r="40" fill="{RED}" opacity=".2"/></g>')
    o.append(f'<g id="{p}dr"><rect x="420" y="760" width="300" height="740" fill="#3a2a1e" stroke="#0a0706" stroke-width="10"/>'
             f'<rect x="460" y="800" width="220" height="300" fill="none" stroke="#24190f" stroke-width="8"/>'
             f'<rect x="460" y="1150" width="220" height="300" fill="none" stroke="#24190f" stroke-width="8"/>'
             f'<circle cx="690" cy="1140" r="14" fill="#8a6a3a"/></g>'
             f'<rect x="400" y="740" width="340" height="24" fill="#24190f"/><rect x="400" y="740" width="22" height="760" fill="#24190f"/><rect x="718" y="740" width="22" height="760" fill="#24190f"/>')
    # table with oil lamp
    o.append('<rect x="790" y="1240" width="250" height="26" fill="#2a1d14" stroke="#0a0706" stroke-width="6"/>'
             '<path d="M810,1266 V1500 M1020,1266 V1500" stroke="#2a1d14" stroke-width="16"/>'
             '<path d="M880,1240 Q915,1170 950,1240z" fill="#4a3a2a" stroke="#0a0706" stroke-width="5"/>'
             '<path d="M895,1172 Q915,1080 935,1172z" fill="#1a2028" opacity=".8" stroke="#0a0706" stroke-width="4"/>')
    return "".join(o)


def build_story():
    # 1. "Du wachst auf einem Feldweg auf." wide, zoom out: you sit alone in the night, lantern beside you
    wp, w, info = world(4)
    road = info["road"]
    hp, h = hero_at(540, road + 150, 0.82, "closed", sitting=True)
    inner = w + redpool(560, road + 20, 520) + h + MOON + VIGN
    t0, t1 = S(8.6), S(11.0)
    scene(t0, t1, inner, cam=(1.55, 1.0), origin="50% 72%", ease="power2.out")
    parallax(wp, t0, t1, -60)
    expr(hp, S(9.55), "neutral")
    look(hp, S(10.0), -26); look(hp, S(10.5), 26); look(hp, S(10.9), 0)

    # 2. "In deiner Hand: eine Laterne. Ihr Licht ist blutrot." the lantern up close
    sid, lp = lantern_close(S(11.0), S(15.35), 0.9, 1.0)
    tween(S(14.24), f"#{lp}gl", 0.4, ease="power2.out", frm={"scale": 1, "svgOrigin": "0 10"}, scale=1.35)
    flash(S(14.24), "#ff2a1a", 0.25, 0.5, z=3)

    # 3. "Auf dem Griff steht: Lass sie nie ausgehen." engraving on the brass base
    eng = (f'<rect width="{W}" height="{H}" fill="#0a0605"/>'
           f'<g transform="rotate(-4 540 960)"><rect x="-60" y="640" width="1200" height="620" rx="30" fill="url(#brass)" stroke="#1a120a" stroke-width="16"/>'
           + "".join(f'<path d="M{x},{y} l{dx},{dy}" stroke="#2e2214" stroke-width="3" opacity=".7"/>' for x, y, dx, dy in
                     ((80, 700, 160, 20), (300, 1190, 220, -14), (820, 690, 120, 30), (700, 1210, 160, 4), (120, 1000, 60, 80)))
           + '<g font-family="\'Special Elite\'" text-anchor="middle">'
           '<text x="542" y="900" font-size="120" fill="#a8865a">LASS SIE</text><text x="538" y="896" font-size="120" fill="#24170b">LASS SIE</text>'
           '<text x="542" y="1080" font-size="104" fill="#a8865a">NIE AUSGEHEN</text><text x="538" y="1076" font-size="104" fill="#24170b">NIE AUSGEHEN</text></g></g>'
           f'<circle id="engl" cx="540" cy="420" r="900" fill="url(#redpool)" style="mix-blend-mode:screen"/>' + VIGN)
    sid = scene(S(15.35), S(18.7), eng, cam=(1.18, 1.04), pan=(60, 0, -40, 0))
    flicker("#engl", S(17.0), [(0, 0.5), (0.08, 1), (0.6, 0.7), (0.7, 1)])

    # 4. "Dann flackert sie." you walk on, the light stutters -> black
    wp, w, info = world(7)
    road = info["road"]
    hp, h = hero_at(330, road + 160, 0.8, "neutral")
    rl = f'<g id="rl4">{redpool(330, road - 120, 520)}</g>'
    face = f'<g id="peek" opacity="0" transform="translate(880,{1080 + 30}) scale(0.16)">{C.hollow("pk", eyes=True)}</g>'
    inner = w.replace(f'<g id="{wp}mid">', f'<g id="{wp}mid">{face}') + rl + h + MOON + VIGN
    t0, t1 = S(18.7), S(20.32)
    scene(t0, t1, inner, cam=None)
    walk(hp, t0, S(19.9), 150, step=0.45)
    parallax(wp, t0, t1, -180)
    tween(t0, "#rl4", t1 - t0, ease="none", x=150)
    at(S(19.3), "#peek", opacity=0.9)      # something pale at the tree line, for a moment
    at(S(19.55), "#peek", opacity=0)
    flicker("#rl4", S(19.12), [(0, 0.2), (0.07, 1), (0.13, 0.1), (0.22, 0.9), (0.3, 0.05), (0.42, 0.8)])
    blackout(S(19.75), S(20.33))

    # 5. "Licht. Am Waldrand steht etwas." POV over the field, something at the edge of the forest
    wp, w, info = world(11, horizon=1120)
    hp5, hw = hollow_at(760, 1150, 0.24)
    lant = f'<g transform="translate(900,1720) scale(0.95)"><g id="pv5">{C.lantern("pv5L", top_origin=True)}</g></g>'
    inner = w.replace(f'<g id="{wp}mid">', f'<g id="{wp}mid">{hw}') + redpool(900, 1800, 700) + lant + MOON + VIGN
    t0, t1 = S(20.32), S(22.9)
    sid = scene(t0, t1, inner, cam=(1.0, 1.35), origin="70% 52%")
    frozen(hp5, t0, t1)
    lantern_life("pv5L", t0, t1, swing=3)
    flash(t0, "#ff3a1a", 0.3, 0.3, z=3)

    # 6. "Groß. Dünn." tilt up along the body: legs, long arms, the head
    bg = (f'<rect width="{W}" height="{H}" fill="url(#nightsky)"/>'
          + "".join(f'<rect x="{x}" y="0" width="{wd}" height="1920" fill="#05070c"/>' for x, wd in ((40, 90), (300, 50), (880, 120)))
          + '<rect y="1720" width="1080" height="200" fill="#0e1a14"/>')
    hp6, hw = hollow_at(560, 1890, 1.28)
    inner = bg + hw + redpool(120, 1700, 800) + MOON + VIGN
    t0, t1 = S(22.9), S(24.75)
    scene(t0, t1, inner, cam=(1.45, 1.45), pan=(0, -560, 0, 700), ease="sine.inOut")
    frozen(hp6, t0, t1)

    # 7. "Ein Gesicht aus Porzellan." the face; the red eyes light up
    p7 = "hf7"
    inner = (f'<rect width="{W}" height="{H}" fill="#06070b"/><circle cx="540" cy="900" r="900" fill="url(#redglow)" opacity=".25"/>'
             f'<g transform="translate(540,940) scale(1.0)">{C.hollow_face(p7, crack=False)}</g>' + MOON + VIGN)
    t0, t1 = S(24.75), S(26.75)
    scene(t0, t1, inner, cam=(1.0, 1.1), origin="50% 45%")
    at(t0, f"#{p7}pu", opacity=0)
    tween(S(25.6), f"#{p7}pu", 0.15, ease="none", opacity=1)
    tween(S(25.6), f"#{p7}gw", 0.3, ease="power2.out", opacity=1)
    tween(t0, f"#{p7}hd", t1 - t0, ease="sine.inOut", frm={"rotation": 0, "svgOrigin": "0 300"}, rotation=-4)

    # 8. "Er bewegt sich nicht." you and him: he stands perfectly still at the tree line
    wp, w, info = world(11, horizon=1120)
    road = info["road"]
    hp8, hw = hollow_at(800, 1170, 0.3)
    hp, h = hero_at(250, road + 230, 1.05, "fear")
    inner = w.replace(f'<g id="{wp}mid">', f'<g id="{wp}mid">{hw}') + redpool(260, road - 80, 620) + h + MOON + VIGN
    t0, t1 = S(26.75), S(28.1)
    scene(t0, t1, inner, cam=None)
    parallax(wp, t0, t1, 60)
    frozen(hp8, t0, t1)
    look(hp, t0, 24)
    tremble(hp, S(27.0), S(28.0), 2)

    # 9. "Nur seine roten Augen folgen dir." extreme close-up, only the eyes move
    p9 = "hf9"
    inner = (f'<rect width="{W}" height="{H}" fill="#06070b"/>'
             f'<g transform="translate(540,1060) scale(1.9)">{C.hollow_face(p9, crack=False)}</g>' + VIGN)
    t0, t1 = S(28.1), S(30.45)
    scene(t0, t1, inner, cam=(1.0, 1.05))
    at(t0, f"#{p9}gw", opacity=1)
    tween(t0, f"#{p9}pu", 0.01, ease="none", x=-40)
    tween(S(29.0), f"#{p9}pu", 1.3, ease="sine.inOut", x=40)

    # 10. "Sie flackert wieder." the lantern stutters, black
    lantern_close(S(30.45), S(31.7), 0.85, 0.75, x=600, y=900, s=1.8, flick=[S(30.64)], push=(1.06, 1.12))
    blackout(S(31.2), S(31.7))

    # 11. "Licht. Er steht auf dem Weg. Viel näher." he is on the path behind you now, much closer
    wp, w, info = world(13)
    road = info["road"]
    hp11, hw = hollow_at(190, road + 150, 0.66, extra='')
    hp, h = hero_at(640, road + 165, 0.82, "neutral")
    inner = w.replace(f'<g id="{wp}fg">', f'{hw}<g id="{wp}fg">') + f'<g id="rl11">{redpool(640, road - 120, 560)}</g>' + h + MOON + VIGN
    t0, t1 = S(31.7), S(34.85)
    sid = scene(t0, t1, inner, cam=None)
    at(t0, f"#{hp11}hd", rotation=12, svgOrigin="0 -1125")     # posed differently: he moved in the dark
    at(t0, f"#{hp11}ar", rotation=-28, svgOrigin="52 -1062")
    frozen(hp11, t0, t1)
    walk(hp, t0, S(32.7), 90, step=0.45)
    tween(t0, "#rl11", S(32.7) - t0, ease="none", x=90)
    parallax(wp, t0, t1, -90)
    look(hp, S(32.7), -30)
    expr(hp, S(32.8), "unsure")
    expr(hp, S(33.84), "shock")
    tremble(hp, S(33.9), S(34.8), 3)
    shake(f"#{sid}c", S(33.84), 14)
    flash(t0, "#ff3a1a", 0.3, 0.3, z=3)

    # 12. "Er bewegt sich nur im Dunkeln." you understand (close-up, no zoom on you)
    bp, bw, _ = world(17, fg_grass=False)
    hp, h = hero_at(540, 2300, 2.6, "shock", lantern=False)
    inner = bw + h + f'<circle cx="540" cy="2000" r="900" fill="url(#redpool)" style="mix-blend-mode:screen"/>' + VIGN
    t0, t1 = S(34.85), S(36.75)
    scene(t0, t1, inner, cam=None)
    expr(hp, S(35.4), "fear")
    look(hp, S(35.9), -40); look(hp, S(36.3), 30)
    tremble(hp, S(35.0), S(36.7), 2)

    # 13. "Und die Flamme wird kleiner." the flame shrinks
    lantern_close(S(36.75), S(38.6), 0.75, 0.45, push=(1.0, 1.14))

    # 14. "Vorne: ein Haus mit Licht." a lit window far ahead
    wp, w, info = world(19, horizon=1100)
    road = info["road"]
    hs = house(600, 1112, 220, 150, True)
    inner = w.replace(f'<g id="{wp}mid">', f'<g id="{wp}mid">{hs}') + redpool(540, 1900, 700) + MOON + VIGN
    t0, t1 = S(38.6), S(40.5)
    scene(t0, t1, inner, cam=(1.0, 1.3), origin="65% 56%")

    # 15. "Du rennst."
    wp, w, info = world(23)
    road = info["road"]
    hp, h = hero_at(420, road + 165, 0.82, "fear")
    inner = w + f'<g id="rl15">{redpool(420, road - 120, 560)}</g>' + h + MOON + VIGN
    t0, t1 = S(40.5), S(41.45)
    scene(t0, t1, inner, cam=None)
    walk(hp, t0, t1, 160, step=0.22, run=True)
    tween(t0, "#rl15", t1 - t0, ease="none", x=160)
    parallax(wp, t0, t1, -520)

    # 16. "Dunkel." only a dying ember, heartbeat
    ember = (f'<rect width="{W}" height="{H}" fill="#000"/><circle id="emb" cx="560" cy="1500" r="10" fill="#ff3a1a"/>'
             f'<circle cx="560" cy="1500" r="60" fill="#ff3a1a" opacity=".15"/>')
    t0, t1 = S(41.45), S(42.24)
    scene(t0, t1, ember, cam=None, bg="#000")
    flicker("#emb", t0, [(0.1, 0.4), (0.2, 1), (0.4, 0.5), (0.55, 1)])

    # 17. "Licht. Er ist direkt hinter dir." light: he is right behind you, his hand reaching for your head
    wp, w, info = world(23)
    road = info["road"]
    hp17, hw = hollow_at(380, road + 150, 0.66)
    hp, h = hero_at(640, road + 165, 0.82, "shock")
    inner = w.replace(f'<g id="{wp}fg">', f'{hw}<g id="{wp}fg">') + f'<g id="rl17">{redpool(640, road - 120, 560)}</g>' + h + MOON + VIGN
    t0, t1 = S(42.24), S(44.3)
    sid = scene(t0, t1, inner, cam=(1.06, 1.0))
    at(t0, f"#{hp17}ar", rotation=-62, svgOrigin="52 -1062")
    at(t0, f"#{hp17}hd", rotation=18, svgOrigin="0 -1125")
    at(t0, f"#{hp17}fal", scaleY=0.84)
    frozen(hp17, t0, t1)
    walk(hp, t0, t1, 300, step=0.22, run=True)
    tween(t0, "#rl17", t1 - t0, ease="none", x=300)
    parallax(wp, t0, t1, -380)
    tween(t0, f"#{hp17}", t1 - t0, ease="none", x=-260)   # frozen in the world while the camera follows you
    shake(f"#{sid}c", t0 + 0.02, 20)
    flash(t0, "#ff3a1a", 0.45, 0.3, z=3)

    # 18/19. "Du knallst die Tür zu. Stille." inside: the door slams, red eyes outside vanish; you lean against it
    p = "in18"
    hp, h = hero_at(300, 1640, 1.0, "fear")
    inner = interior(p, door_open=True) + f'<g id="rl18">{redpool(300, 1400, 640)}</g>' + h + VIGN
    t0, t1 = S(44.3), S(46.7)
    sid = scene(t0, t1, inner, cam=None, bg="#120d0b")
    at(t0, f"#{p}dr", scaleX=0.06, svgOrigin="720 1130")
    tween(S(45.04), f"#{p}dr", 0.16, ease="power4.in", scaleX=1, svgOrigin="720 1130")
    shake(f"#{sid}c", S(45.2), 22)
    lean(hp, S(45.25), -6, 0.3)
    expr(hp, S(45.3), "closed")
    expr(hp, S(45.95), "relief")
    tween(S(45.4), f"#{sid}c", t1 - S(45.4), ease="sine.inOut", frm={"x": 0}, x=-30)

    # 20. "Dann merkst du es: Im Haus brennt kein Licht." the window was dark all along; the lamp is cold
    p = "in20"
    hp, h = hero_at(560, 1660, 0.95, "unsure")
    inner = interior(p) + '<rect width="1080" height="1920" fill="#000" opacity=".35"/>' + f'<g id="rl20">{redpool(560, 1420, 620)}</g>' + h + VIGN
    t0, t1 = S(46.7), S(49.85)
    scene(t0, t1, inner, cam=None, bg="#120d0b")
    look(hp, S(47.2), -34)        # to the dark window
    look(hp, S(48.3), 34)         # to the cold lamp
    expr(hp, S(49.2), "fear")
    look(hp, S(49.3), 0)

    # 21. "Und deine Laterne ... geht aus."
    lantern_close(S(49.85), S(52.25), 0.45, 0.3, flick=[S(50.9)], out_at=S(51.6), push=(1.05, 1.15))
    blackout(S(51.62), S(52.9), fade_in=0.25, fade_out=0.4)

    # 22. "Hinter dir knackt Porzellan." moonlight: over your shoulder, his face cracks open; eyes ignite
    p22 = "hf22"
    inner = (f'<rect width="{W}" height="{H}" fill="#04050a"/>'
             f'<g transform="translate(400,660) scale(0.8)">{C.hollow_face(p22)}</g>'
             f'<g transform="translate(330,720) scale(0.85)">{F.hero_back("hb22")}</g>'
             f'<rect width="{W}" height="{H}" fill="url(#moon)" style="mix-blend-mode:screen"/>' + VIGN)
    t0, t1 = S(52.25), TOTAL
    scene(t0, t1, inner, cam=(1.0, 1.12), origin="38% 35%", ease="power1.out")
    at(t0, f"#{p22}pu", opacity=0)
    tween(S(52.88), f"#{p22}ck", 1.2, ease="power2.out", attr={"stroke-dashoffset": 0})
    tween(S(53.2), f"#{p22}ck2", 1.0, ease="power2.out", attr={"stroke-dashoffset": 0})
    at(S(53.35), f"#{p22}pu", opacity=1)
    tween(S(53.35), f"#{p22}gw", 0.25, ease="power2.out", opacity=1)
    loop(S(53.7), TOTAL, f"#{p22}gw", 0.6, {"opacity": 0.6}, {"opacity": 1})
    shake("#hb22hd", S(53.4), 6, 10)


# ----------------------------------------------------------------- HUD, captions, CTA
def hud():
    t0, t1 = S(8.75), S(54.2)
    bars = [(t0, 5), (S(19.5), 4), (S(30.8), 3), (S(37.3), 2), (S(41.5), 1), (S(51.6), 0)]
    html = [f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="r">THE HOLLOW</span> + <span class="o">BLOOD LANTERN</span></div>'
            f'<div class="hr" id="hr"><span class="lbl">FLAMME</span>']
    for k in range(5):
        html.append(f'<i id="fb{k}"></i>')
    html.append('</div></div>')
    for t, n in bars[1:]:
        at(t, f"#fb{n}", opacity=0.15)
        tween(t, "#hr", 0.5, frm={"scale": 1.3, "backgroundColor": "#ff2a2a"}, late=True, scale=1, backgroundColor="rgba(10,10,14,0.88)")
    return "".join(html)


HIGHLIGHT = set("""feldweg laterne blutrot griff nie ausgehen flackert licht waldrand groß dünn porzellan roten augen
näher dunkeln flamme kleiner haus rennst dunkel hinter tür stille kein aus knackt""".split())


def captions():
    story = [w for w in WORDS if 8.6 <= w["start"] < 54.4]
    sents, cur = [], []
    for w in story:
        cur.append(w)
        if w["text"].endswith((".", "?")) or (w["text"].endswith(":") and len(cur) > 1):
            sents.append(cur); cur = []
    if cur:
        sents.append(cur)
    groups = []
    for sn in sents:
        if len(sn) > 5:                       # long sentence: two balanced lines of meaning
            h = (len(sn) + 1) // 2
            groups += [sn[:h], sn[h:]]
        elif groups and len(sn) == 1 and len(groups[-1]) == 1 and sn[0]["fs"] - groups[-1][-1]["fe"] < 0.6:
            groups[-1] = groups[-1] + sn      # "GROSS. DÜNN." / "DUNKEL. LICHT."
        else:
            groups.append(sn)
    html = []
    for gi, g in enumerate(groups):
        start = round(g[0]["fs"] - 0.05, 3)
        nxt = round(groups[gi + 1][0]["fs"] - 0.05, 3) if gi + 1 < len(groups) else S(54.4)
        end = min(nxt, round(g[-1]["fe"] + 0.5, 3))
        cid = f"cap_{gi}"
        parts, red = [], 0
        for wi, w in enumerate(g):
            t = w["text"].upper()
            key = w["text"].lower().strip('".,?!:\u2026')
            cls = ""
            if key in HIGHLIGHT and red < 2:
                cls = ' class="r"'; red += 1
            parts.append(f'<b id="{cid}w{wi}"{cls}>{t}</b>')
            # the spoken word gets a small pop; the whole line is readable from the start
            tween(max(start, w["fs"] - 0.02), f"#{cid}w{wi}", 0.16, ease="back.out(3)", frm={"scale": 1.16}, late=True, scale=1)
        html.append(f'<div id="{cid}" class="clip cap" data-start="{start}" data-duration="{round(end - start, 3)}" data-track-index="4"><span>{" ".join(parts)}</span></div>')
        tween(start, f"#{cid} span", 0.14, ease="power2.out", frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    return "".join(html)


def cta():
    t0 = CTA0 - 0.1
    o = ['<rect width="1080" height="1920" fill="#000" opacity=".72"/>',
         '<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         '<text id="q1" x="540" y="330" font-size="66" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">WELCHE KOMBINATION</text>'
         '<text id="q2" x="540" y="410" font-size="66" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">HÄTTE DIE BESTEN</text>'
         f'<text id="q3" x="540" y="500" font-size="78" fill="{RED}" stroke="#000" stroke-width="4" paint-order="stroke">ÜBERLEBENSCHANCEN?</text></g>']
    for i, k in enumerate(M_ORDER):
        x = 115 + i * 170
        s = round(300 / max(C.MONSTERS[k]["height"], 1100), 4)
        o.append(f'<g id="ctm{i}"><rect x="{x-80}" y="600" width="160" height="380" rx="14" fill="#1a1d29" stroke="{C.MONSTERS[k]["accent"]}" stroke-width="4"/>'
                 f'<g transform="translate({x},955) scale({s})">{C.monster(k, f"ct{k}", **({"eyes": True} if k == "hollow" else {}))}</g>'
                 f'<text x="{x}" y="1015" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{20 if len(C.MONSTERS[k]["name"]) < 12 else 17}" fill="{C.MONSTERS[k]["accent"]}">{C.MONSTERS[k]["name"].replace("THE ", "")}</text></g>')
    o.append(f'<text x="540" y="1090" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="#fff">+</text>')
    for i, k in enumerate(I_ORDER):
        x = 140 + i * 210
        o.append(f'<g id="cti{i}"><rect x="{x-92}" y="1120" width="184" height="190" rx="14" fill="#101119" stroke="{C.ITEMS[k]["accent"]}" stroke-width="4"/>'
                 f'<g transform="translate({x},1205) scale(0.33)">{C.item(k, f"cti{k}")}</g>'
                 f'<text x="{x}" y="1345" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="19" fill="{C.ITEMS[k]["accent"]}">{TAG_I[k]}</text></g>')
    o.append('<g id="cta" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             '<rect x="70" y="1395" width="940" height="170" rx="22" fill="#ff2a2a"/>'
             '<text x="540" y="1465" font-size="44" fill="#fff">SCHREIB DEINE MONSTER-WAFFEN-</text>'
             '<text x="540" y="1525" font-size="44" fill="#fff">KOMBI IN DIE KOMMENTARE</text>'
             '<path id="ctar" d="M510,1590 h60 l-30,40z" fill="#fff"/></g>')
    oid = overlay(t0, TOTAL, svg("".join(o)), z=5)
    tween(t0, f"#{oid}", 0.35, ease="power2.out", frm={"opacity": 0}, opacity=1)
    for k, n in enumerate(("q1", "q2", "q3")):
        tween(t0 + 0.1 + k * 0.12, f"#{n}", 0.25, ease="back.out(2.2)", frm={"opacity": 0, "scale": 1.5, "svgOrigin": "540 420"}, opacity=1, scale=1)
    for i in range(6):
        tween(t0 + 0.5 + i * 0.06, f"#ctm{i}", 0.3, ease="back.out(1.8)", frm={"opacity": 0, "y": 60}, opacity=1, y=0)
        monster_life(M_ORDER[i], f"ct{M_ORDER[i]}", t0, TOTAL, seed=30 + i)
    for i in range(4):
        tween(t0 + 0.9 + i * 0.08, f"#cti{i}", 0.3, ease="back.out(1.8)", frm={"opacity": 0, "y": 60}, opacity=1, y=0)
        item_life(I_ORDER[i], f"cti{I_ORDER[i]}", t0, TOTAL, seed=40 + i)
    tween(t0 + 1.4, "#cta", 0.35, ease="back.out(2)", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "540 1480"}, opacity=1, scale=1)
    loop(t0 + 1.8, TOTAL, "#ctar", 0.35, {"y": 0}, {"y": 14})
    # a slow "which one?" highlight wanders over the choices
    rng = random.Random(77)
    t, pm, pi = t0 + 2.0, None, None
    while t < TOTAL - 0.4:
        m, it = rng.randrange(6), rng.randrange(4)
        if pm is not None:
            at(t, f"#ctm{pm} rect", attr={"stroke-width": 4}); at(t, f"#cti{pi} rect", attr={"stroke-width": 4})
        at(t, f"#ctm{m} rect", attr={"stroke-width": 12}); at(t, f"#cti{it} rect", attr={"stroke-width": 12})
        pm, pi = m, it
        TICKS.append((t, "soft"))
        t += 0.55


CSS = """
@font-face{font-family:Montserrat;font-weight:800;src:url(assets/montserrat-latin-800-normal.woff2) format('woff2')}
@font-face{font-family:Montserrat;font-weight:900;src:url(assets/montserrat-latin-900-normal.woff2) format('woff2')}
@font-face{font-family:'Special Elite';font-weight:400;src:url(assets/special-elite-latin-400-normal.woff2) format('woff2')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Montserrat,sans-serif}
.clip{position:absolute;inset:0}
.scene{overflow:hidden}
.cam{position:absolute;inset:0;will-change:transform}
.cam svg{display:block}
#hud{pointer-events:none;z-index:5}
#hud .hl,#hud .hr{position:absolute;top:150px;font-weight:900;font-size:25px;letter-spacing:1px;color:#e8ebf2;
 background:rgba(10,10,14,.88);border:2px solid #3a3f4c;border-radius:10px;padding:9px 16px}
#hud .hl{left:36px}
#hud .hl .r{color:#ff2a2a}
#hud .hl .o{color:#ff6a3a}
#hud .hr{right:36px;border-color:#ff2a2a;color:#fff;transform-origin:100% 50%;display:flex;align-items:center;gap:6px}
#hud .hr .lbl{margin-right:6px}
#hud .hr i{display:inline-block;width:14px;height:26px;border-radius:3px;background:#ff3a1a;box-shadow:0 0 8px #ff3a1a}
.cap{z-index:6;display:flex;justify-content:center;align-items:flex-start;padding-top:1215px}
.cap span{display:inline-block;max-width:820px;text-align:center;font-weight:900;font-size:76px;line-height:1.1;
 color:#fff;text-transform:uppercase;-webkit-text-stroke:3px #000;paint-order:stroke fill;
 text-shadow:0 5px 0 #000,0 0 20px rgba(0,0,0,.9)}
.cap .r{color:#ff2a2a}
.cap b{display:inline-block;font-weight:900}
#film{pointer-events:none;z-index:8;overflow:hidden}
#grainl{position:absolute;left:0;top:0;width:1260px;height:2100px;background:url(assets/grain.png) repeat;mix-blend-mode:overlay;opacity:.22}
"""


def film_grain():
    import numpy as np
    from PIL import Image
    rs = np.random.RandomState(9)
    n = rs.normal(128, 46, (360, 360)).clip(0, 255).astype("uint8")
    a = np.full((360, 360), 70, "uint8")
    Image.fromarray(np.dstack([n, n, n, a]), "RGBA").save(HERE / "assets" / "grain.png")
    rng = random.Random(3)
    t = 0.0
    while t < TOTAL - 0.1:
        at(t, "#grainl", x=rng.randint(-170, 0), y=rng.randint(-170, 0))
        t = round(t + 1 / 12, 4)
    return f'<div id="film" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="7"><div id="grainl"></div></div>'


def main():
    intro()
    build_story()
    finish_blinks()
    cta()
    extra = hud() + film_grain() + captions()
    html = f"""<!doctype html>
<html lang="de" data-resolution="portrait">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
{DEFS}
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-fps="30">
{''.join(scenes)}
{extra}
<audio id="mix" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="9" src="assets/mix.m4a"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
tl.set({{}}, {{}}, {TOTAL});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
    (HERE / "index.html").write_text(html)
    json.dump(sorted(TICKS), open(HERE / "assets" / "ticks.json", "w"))
    print("scenes", len(scenes), "tweens", len(tl), "bytes", len(html), "total", TOTAL)


if __name__ == "__main__":
    main()
    if "--mix" in sys.argv:
        import mix
        mix.run()
