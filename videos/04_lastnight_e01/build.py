#!/usr/bin/env python3
"""THE LAST NIGHT – 03:17 AM · Folge 1: THE ESCAPE
Kombination dieser Folge: THE FACELESS (ID 004) + THE BROKEN MIRROR. Held: THE SLEEPWALKER (rote Pyjama).
Ablauf: EIN MONSTER BRICHT AUS (Swipe durch die Labor-Kuppeln 001-005, 004 bricht aus, Warnsignal)
-> DU KANNST JETZT SCHON AUFGEBEN (Glitch) -> Runde 1: 4 Kuppeln -> Bestätigung -> Runde 2: Gegenstand-Karussell
-> Kombination -> Geschichte (8 Schritte) -> Monster-Akte -> Abstimmung im Kommentar.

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
SEGS = [(0.0, 2.1, 7.95),       # "Du kannst jetzt schon aufgeben."
        (2.1, 5.0, 10.55),      # "Vier Kuppeln. Wähle ein Monster."
        (5.0, 6.6, 14.0),       # "The Faceless."
        (6.6, 8.7, 15.95),      # "Jetzt wähle, was du mitnimmst."
        (8.7, 10.8, 20.05),     # "Der zerbrochene Spiegel."
        (10.8, 43.25, 23.3),    # the story
        (43.25, 47.6, 57.4)]    # vote
HOOK_VO = 0.05                  # assets/vo_hook.mp3 "Ein Monster bricht aus."
STORY_T0, STORY_T1 = 10.8, 43.25
STORY0 = 23.3
END_SHOT_END = 57.45
CTA0 = 57.3
TOTAL = 63.2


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
    return round(t - STORY_T0 + STORY0, 3)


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
 <pattern id="scan" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="2" fill="#000"/></pattern>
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


MIRROR_HELD = 0.32   # mirror scale in the Sleepwalker's hand (series constant)


def hero_at(x, y, s, expr="neutral", sitting=False, mirror=True):
    """THE SLEEPWALKER (series hero). mirror: the Broken Mirror in the right hand, group {pid}hm (counter-rotate when raised)"""
    pid = uid("h")
    _PENDING.append(pid)
    EXPR[pid] = [(-1, expr)]
    hold = ""
    if mirror:
        hold = f'<g id="{pid}hm"><g transform="translate(0,{-190 * MIRROR_HELD:.0f}) scale({MIRROR_HELD})">{C.mirror(pid + "M")}</g></g>'
    svgh = f'<g transform="translate({x},{y}) scale({s})">{F.sleepwalker(pid, expr, sitting, hold=hold)}</g>'
    return pid, svgh


def _attach(sid, start, end):
    while _PENDING:
        pid = _PENDING.pop(0)
        dur = end - start
        HERO_WIN[pid] = (start, end)
        n = max(0, int(dur / 1.2) - 1)
        tween(start, f"#{pid}bd", 1.2, ease="sine.inOut", frm={"scaleY": 1, "svgOrigin": "0 -215"}, scaleY=1.02, yoyo=True, repeat=n)
        tween(start, f"#{pid}hd", round(dur, 3), ease="sine.inOut", frm={"rotation": -1.5, "svgOrigin": _o(HP["hd"])}, rotation=1.5)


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
    # the mirror arm only swings a little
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
    kind = C.ALIAS.get(kind, kind)
    if kind == "crawler":     # six long legs ripple one after another, the big head bobs and tilts, tiny eyes blink
        for k, (s_, j) in enumerate(C.CRAWLER_LEGS):
            sx = s_ * (40 + j * 30)
            loop(t0 + k * 0.11, t1, f"#{p}g{k}", 0.55 + j * 0.08, {"rotation": -5 * s_, "svgOrigin": f"{sx} -420"}, {"rotation": 6 * s_})
        loop(t0, t1, f"#{p}bd", 0.8, {"y": -10}, {"y": 12})
        loop(t0, t1, f"#{p}hd", 1.9, {"rotation": -8, "svgOrigin": _o(P["hd"])}, {"rotation": 8})
        t = t0 + rr(rng, 0.3, 1.0)
        while t < t1 - 0.3:
            at(t, f"#{p}ey", scaleY=0.1, svgOrigin="0 -480")
            at(t + 0.12, f"#{p}ey", scaleY=1, svgOrigin="0 -480")
            t += rr(rng, 1.2, 2.2)
        return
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
    elif kind == "timekeeper":   # the hourglass: sand runs from top to bottom, red glow pulses, it hovers
        loop(t0, t1, f"#{p}sw", 1.4, {"y": -10, "rotation": -3, "svgOrigin": "0 0"}, {"y": 10, "rotation": 3})
        d = round(t1 - t0, 3)
        tween(t0, f"#{p}st", d, ease="none", frm={"scaleY": 1, "svgOrigin": "0 -20"}, scaleY=0.35)
        tween(t0, f"#{p}sb", d, ease="none", frm={"scaleY": 0.45, "svgOrigin": "0 170"}, scaleY=1)
        loop(t0, t1, f"#{p}ss", 0.12, {"opacity": 0.6}, {"opacity": 1}, ease="steps(1)")
        loop(t0, t1, f"#{p}gl", 0.6, {"opacity": 0.4}, {"opacity": 1})
    elif kind == "mask":
        loop(t0, t1, f"#{p}fl", 1.3, {"y": -16, "rotation": -4, "svgOrigin": "0 0"}, {"y": 16, "rotation": 4})
        loop(t0, t1, f"#{p}ey", 0.7, {"opacity": 0.35}, {"opacity": 1})
        loop(t0, t1, f"#{p}tr", 1.5, {"scaleY": 0.5, "svgOrigin": "0 -14"}, {"scaleY": 1.05})
        loop(t0, t1, f"#{p}rb", 0.9, {"skewY": -6, "svgOrigin": "0 0"}, {"skewY": 6})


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


def monster_scale(kind, h, w=None):
    s = 0.84 * h / max(C.MONSTERS[kind]["height"], 1100)
    if kind == "crawler" and w:
        s = min(s, 0.86 * w / 940)
    return round(s, 4)


def dome(did, kind, mp, cx, base, w, h, broken=False, eyes=False, name=None, tag=None, sel=False):
    """a glass dome on a pedestal with a monster inside. ids: {did}gw glow, {did}in (scale), {did}m monster wrapper,
    {did}gl glass, {did}ck cracks (stroke-dasharray), {did}dm dim, {did}hl red selection frame, {did}sh shards, {did}sm smoke"""
    shape = dome_shape(cx, base, w, h)
    r = w / 2
    s = monster_scale(kind, h, w) if kind else 1
    mon = C.monster(kind, mp, **({"eyes": eyes} if C.ALIAS.get(kind, kind) == "hollow" else {})) if kind else ""
    acc = C.MONSTERS[kind]["accent"] if kind else "#5a5e6e"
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

CENTERS = {}      # prefix -> svgOrigin centers of the selectable boxes
DIM = {"mc": 0.55, "ic": 0.45}
CARD_X = [54 + i * 228 for i in range(4)]
CARD_Y, CARD_W, CARD_H = 430, 212, 610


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


# ================================================================= THE LAST NIGHT: lab set pieces
LAB_WALL, LAB_WALL2, LAB_FLOOR, LAB_LINE = "#171b26", "#1d2230", "#0f1118", "#0a0b10"
HAZ = "#d6a92a"
GREEN = "#5dff9a"
COLD = "#cfe6ff"


def beacon(x, y, r=18, cls="bcn"):
    """red warning light (half dome on a base); class bcn pulses during the alarm"""
    return (f'<g class="{cls}"><circle cx="{x}" cy="{y + r*0.3:.0f}" r="{r*4.5:.0f}" fill="url(#redglow)" opacity=".55"/></g>'
            f'<rect x="{x - r*1.1:.0f}" y="{y + r*0.6:.0f}" width="{r*2.2:.0f}" height="{r*0.7:.0f}" fill="#2a2d38" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x - r},{y + r*0.6:.0f} A{r},{r} 0 0 1 {x + r},{y + r*0.6:.0f}z" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x - r*0.45:.0f},{y - r*0.05:.0f} A{r*0.5:.0f},{r*0.5:.0f} 0 0 1 {x},{y - r*0.3:.0f}" stroke="#ffb3b3" stroke-width="3" fill="none"/>')


def monitor(x, y, w, h, inner="", mid=None):
    mid = mid or uid("mn")
    return (f'<g id="{mid}"><rect x="{x - 10}" y="{y - 10}" width="{w + 20}" height="{h + 20}" rx="10" fill="#22252f" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#06140e"/>{inner}'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#scan)" opacity=".45"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#000" stroke-width="3"/></g>')


def clock_screen(x, y, w, h, fs=None, cls="clk317"):
    fs = fs or int(h * 0.5)
    return monitor(x, y, w, h, f'<text class="{cls}" x="{x + w/2}" y="{y + h/2 + fs*0.36:.0f}" text-anchor="middle" font-family="Montserrat" '
                               f'font-weight="900" font-size="{fs}" fill="{GREEN}">03:17</text>')


def cctv(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({s * f},{s})"><rect x="-6" y="0" width="12" height="40" fill="#2a2d38"/>'
            f'<g transform="rotate(14 0 50)"><rect x="-70" y="36" width="110" height="46" rx="8" fill="#c9cdd6" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-94" y="44" width="28" height="30" rx="4" fill="#2a2d38" stroke="{INK}" stroke-width="4"/>'
            f'<circle class="camled" cx="22" cy="52" r="7" fill="{RED}"/></g></g>')


def plate(cx, y, txt, col="#e8ebf2", fs=34, w=None, pid=None, bg="#0c0d12"):
    w = w or int(len(txt) * fs * 0.68 + 40)
    i = f' id="{pid}"' if pid else ""
    return (f'<g{i}><rect x="{cx - w/2:.0f}" y="{y}" width="{w}" height="{fs + 22}" rx="8" fill="{bg}" stroke="#3a3f4c" stroke-width="4"/>'
            f'<text x="{cx}" y="{y + fs + 2}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{fs}" letter-spacing="2" fill="{col}">{txt}</text></g>')


def lab_wall(x0, x1, floor=1480, seed=1, lamps=True):
    """flat front view of a lab wall: ceiling strip with lamps, panels, pipes, hazard edge, floor"""
    rng = random.Random(seed)
    w = x1 - x0
    o = [f'<rect x="{x0}" y="0" width="{w}" height="{floor}" fill="{LAB_WALL}"/>',
         f'<rect x="{x0}" y="0" width="{w}" height="120" fill="#0b0c11"/>']
    for x in range(int(x0) - int(x0) % 190, int(x1), 190):
        o.append(f'<path d="M{x},120 V{floor}" stroke="{LAB_LINE}" stroke-width="5"/>')
        o.append(f'<rect x="{x + 18}" y="{floor - 300}" width="150" height="230" fill="{LAB_WALL2}" opacity=".6"/>')
    o.append(f'<path d="M{x0},940 H{x1}" stroke="{LAB_LINE}" stroke-width="5"/>')
    o.append(f'<rect x="{x0}" y="150" width="{w}" height="26" fill="#2a2e3a" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{x0}" y="196" width="{w}" height="16" fill="#3a2226" stroke="{INK}" stroke-width="3"/>')
    for x in range(int(x0) - int(x0) % 380 + 120, int(x1), 380):
        o.append(f'<rect x="{x}" y="140" width="22" height="80" fill="#3a3f4c" stroke="{INK}" stroke-width="3"/>')
    if lamps:
        for x in range(int(x0) - int(x0) % 260 + 60, int(x1), 260):
            o.append(f'<rect x="{x}" y="96" width="140" height="18" rx="6" fill="#dfe8ff" class="lamp"/>'
                     f'<path d="M{x + 10},114 h120 l90,220 h-300z" fill="#dfe8ff" opacity=".035"/>')
    o.append(f'<rect x="{x0}" y="{floor}" width="{w}" height="{1920 - floor}" fill="{LAB_FLOOR}"/>'
             f'<rect x="{x0}" y="{floor}" width="{w}" height="22" fill="{HAZ}"/>'
             + "".join(f'<path d="M{x},{floor} l22,0 l-22,22 l-22,0z" fill="#111" />' for x in range(int(x0) - int(x0) % 60, int(x1) + 60, 60))
             + f'<rect x="{x0}" y="{floor + 22}" width="{w}" height="10" fill="#000" opacity=".5"/>')
    for k in range(3):
        o.append(f'<ellipse cx="{rng.randint(int(x0), int(x1))}" cy="{floor + rng.randint(120, 380)}" rx="{rng.randint(160, 320)}" ry="{rng.randint(20, 40)}" fill="#ff2a2a" opacity=".05"/>')
    return "".join(o)


# ---- corridor in one-point perspective (story)
BW_X0, BW_X1, BW_Y0, BW_Y1 = 380, 700, 650, 1080


def lw(t, v):
    """point on the left wall: t depth (0 near .. 1 back wall), v height (0 top .. 1 floor)"""
    return BW_X0 * t, (1 - t) * 1920 * v + t * (BW_Y0 + v * (BW_Y1 - BW_Y0))


def rw(t, v):
    return 1080 + (BW_X1 - 1080) * t, (1 - t) * 1920 * v + t * (BW_Y0 + v * (BW_Y1 - BW_Y0))


def depth_scale(feet_y, height=760, k=0.5):
    """scale of a figure standing at feet_y so that it is k of the corridor height there"""
    wall = (BW_Y1 - BW_Y0) + (feet_y - BW_Y1) / (1920 - BW_Y1) * (1920 - (BW_Y1 - BW_Y0))
    return round(k * wall / height, 3)


def corridor(p, door_open=False, dark=0.0, sign="SEKTOR 03", extra_back=""):
    o = [f'<rect width="{W}" height="{H}" fill="{LAB_WALL}"/>',
         f'<path d="M0,0 H1080 L{BW_X1},{BW_Y0} H{BW_X0}z" fill="#0c0e14"/>',
         f'<path d="M0,1920 H1080 L{BW_X1},{BW_Y1} H{BW_X0}z" fill="{LAB_FLOOR}"/>',
         f'<path d="M0,0 L{BW_X0},{BW_Y0} V{BW_Y1} L0,1920z" fill="{LAB_WALL}"/>',
         f'<path d="M1080,0 L{BW_X1},{BW_Y0} V{BW_Y1} L1080,1920z" fill="#131720"/>']
    for t in (0.2, 0.42, 0.6, 0.73, 0.83, 0.9):
        xl, yt = lw(t, 0); _, yb = lw(t, 1); xr, _ = rw(t, 0)
        sw = max(2, 9 * (1 - t))
        o.append(f'<path d="M{xl:.0f},{yt:.0f} V{yb:.0f} M{xr:.0f},{yt:.0f} V{yb:.0f}" stroke="{LAB_LINE}" stroke-width="{sw:.0f}"/>'
                 f'<path d="M{xl:.0f},{yb:.0f} H{xr:.0f}" stroke="#1a1d27" stroke-width="{sw*0.7:.0f}"/>')
    for t0, t1 in ((0.05, 0.16), (0.34, 0.42), (0.56, 0.61), (0.72, 0.75)):      # ceiling lights
        a, b = 1 - t0, 1 - t1
        xa, ya = 540 - 150 * a - (540 - 150 - BW_X0) * 0, 0
        y0 = t0 * BW_Y0; y1 = t1 * BW_Y0
        w0 = 160 * (1 - t0) + 40 * t0; w1 = 160 * (1 - t1) + 40 * t1
        o.append(f'<path class="clt" d="M{540 - w0:.0f},{y0:.0f} H{540 + w0:.0f} L{540 + w1:.0f},{y1:.0f} H{540 - w1:.0f}z" fill="#e6eeff" opacity=".85"/>'
                 f'<path class="clt" d="M{540 - w0:.0f},{y0:.0f} H{540 + w0:.0f} L{540 + w0*2.6:.0f},{1920 - (1920 - BW_Y1) * t0 * 0.6:.0f} H{540 - w0*2.6:.0f}z" fill="#e6eeff" opacity=".025"/>')
    for v, col, wd in ((0.12, "#2a2e3a", 34), (0.155, "#3a2226", 18)):           # pipes along both walls
        (x0, y0), (x1, y1) = lw(0, v), lw(1, v)
        (x2, y2), (x3, y3) = rw(0, v), rw(1, v)
        o.append(f'<path d="M{x0:.0f},{y0:.0f} L{x1:.0f},{y1:.0f} L{x1:.0f},{y1 + wd*0.25:.0f} L{x0:.0f},{y0 + wd:.0f}z M{x2:.0f},{y2:.0f} L{x3:.0f},{y3:.0f} '
                 f'L{x3:.0f},{y3 + wd*0.25:.0f} L{x2:.0f},{y2 + wd:.0f}z" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    (x0, y0), (x1, y1) = lw(0, 1), lw(1, 1)
    (x2, y2), (x3, y3) = rw(0, 1), rw(1, 1)
    o.append(f'<path d="M{x0:.0f},{y0:.0f} L{x1:.0f},{y1:.0f} M{x2:.0f},{y2:.0f} L{x3:.0f},{y3:.0f}" stroke="{HAZ}" stroke-width="14" stroke-dasharray="40 30"/>')
    for t in (0.2, 0.6):                                                           # red beacons on the walls
        x, y = lw(t, 0.3); o.append(f'<g transform="translate({x + 28:.0f},{y:.0f}) scale({1.6 * (1 - t) + 0.3:.2f})">{beacon(0, 0)}</g>')
        x, y = rw(t, 0.3); o.append(f'<g transform="translate({x - 28:.0f},{y:.0f}) scale({1.6 * (1 - t) + 0.3:.2f})">{beacon(0, 0)}</g>')
    x, y = rw(0.42, 0.5)
    o.append(f'<g transform="translate({x - 40:.0f},{y - 60:.0f}) skewY(-28) scale(.7)">{clock_screen(-90, -60, 180, 110)}</g>')
    x, y = lw(0.3, 0.02)
    o.append(f'<g transform="translate({x + 40:.0f},{y:.0f}) scale(.9)">{cctv(0, 0)}</g>')
    # back wall + security door
    o.append(f'<rect x="{BW_X0}" y="{BW_Y0}" width="{BW_X1 - BW_X0}" height="{BW_Y1 - BW_Y0}" fill="{LAB_WALL2}"/>')
    dx0, dx1, dy0 = 470, 610, 840
    if door_open:
        o.append(f'<rect x="{dx0}" y="{dy0}" width="{dx1 - dx0}" height="{BW_Y1 - dy0}" fill="{COLD}"/>')
    else:
        o.append(f'<rect x="{dx0}" y="{dy0}" width="{dx1 - dx0}" height="{BW_Y1 - dy0}" fill="#3a3f4c" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M540,{dy0} V{BW_Y1}" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{dx0}" y="{dy0 + 100}" width="{dx1 - dx0}" height="12" fill="{HAZ}"/>')
    o.append(f'<rect x="{dx0 - 6}" y="{dy0 - 50}" width="{dx1 - dx0 + 12}" height="34" fill="#0c0d12" stroke="#3a3f4c" stroke-width="3"/>'
             f'<text x="540" y="{dy0 - 25}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="20" fill="{RED}">{sign}</text>'
             f'{extra_back}')
    if dark:
        o.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="{dark}"/>')
    return "".join(o)


def glass_dome(did, cx, base, w, h, content="", plate_txt=None, plate_col="#e8ebf2", glass=True, glow=None):
    """a dome with any content (used for the hero trapped in 004)"""
    shape = dome_shape(cx, base, w, h)
    r = w / 2
    ph = max(36, h * 0.07)
    o = [f'<g id="{did}">']
    if glow:
        o.append(f'<circle cx="{cx}" cy="{base - h*0.5}" r="{w}" fill="url(#redglow)" opacity="{glow}"/>')
    o.append(f'<path d="{shape}" fill="#2c3247"/>'
             f'<path d="M{cx - r*0.25},{base - h} L{cx + r*0.25},{base - h} L{cx + r*0.95},{base} L{cx - r*0.95},{base}z" fill="#dfe8ff" opacity=".07"/>'
             f'<g id="{did}m">{content}</g>')
    if glass:
        o.append(f'<g id="{did}gl"><path d="{shape}" fill="#bfe0ff" opacity=".1"/>'
                 f'<path d="M{cx - r*0.72},{base - h*0.18} V{base - h + r*0.9} A{r*0.72},{r*0.72} 0 0 1 {cx - r*0.1},{base - h + r*0.28}" stroke="#fff" stroke-width="{max(5, w*0.022):.0f}" fill="none" opacity=".45" stroke-linecap="round"/>'
                 f'<path d="M{cx + r*0.78},{base - h + r*0.75} A{r*0.78},{r*0.78} 0 0 0 {cx + r*0.45},{base - h + r*0.32}" stroke="#fff" stroke-width="{max(3, w*0.012):.0f}" fill="none" opacity=".35" stroke-linecap="round"/>'
                 f'<path d="{shape}" fill="none" stroke="#d8ecff" stroke-width="{max(4, w*0.014):.0f}" opacity=".85"/></g>')
    o.append(f'<rect x="{cx - r - 18}" y="{base}" width="{w + 36}" height="{ph:.0f}" rx="8" fill="#1c1e27" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{cx - r}" y="{base + ph*0.42:.0f}" width="{w}" height="{max(4, ph*0.14):.0f}" fill="{RED}" opacity=".85"/>')
    if plate_txt:
        o.append(plate(cx, int(base - h - 90), plate_txt, plate_col, 34, pid=f"{did}pl"))
    o.append('</g>')
    return "".join(o)


def hand_from_bottom(x, y, s=1.0, ang=0, hid=None):
    """the Sleepwalker's arm entering the frame: red striped sleeve + black round hand (series look)"""
    stripes = "".join(f'<rect x="{xx}" y="0" width="12" height="1200" fill="{F.SW_STRIPE}"/>' for xx in (-52, -22, 8, 38))
    cid = uid("slc")
    return (f'<g id="{hid or uid("hn")}"><g transform="translate({x},{y}) rotate({ang}) scale({s})">'
            f'<rect x="-14" y="-40" width="28" height="200" fill="{INK}"/>'
            f'<clipPath id="{cid}"><path d="M-70,120 L70,120 L80,1200 L-80,1200z"/></clipPath>'
            f'<path d="M-70,120 L70,120 L80,1200 L-80,1200z" fill="{F.SW_RED}"/><g clip-path="url(#{cid})">{stripes}</g>'
            f'<path d="M-70,120 L70,120 L80,1200 L-80,1200z" fill="none" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-74" y="112" width="148" height="34" rx="10" fill="{F.SW_RED_D}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="0" cy="-30" r="58" fill="{INK}"/></g></g>')



# ================================================================= OPENING: EIN MONSTER BRICHT AUS (lab dome hall)
SLOTS = ["smiler", "antler", None, "faceless", "crawler"]       # Kuppel 001..005 (003 ist leer: Hinweis)
FID = SLOTS.index("faceless")
SW_GAP = 760
SW_W, SW_H, SW_BASE = 600, 1000, 1480
SWIPE_STOPS = [(0.0, 0), (1.05, 1), (2.05, 2), (2.72, 3)]
SWIPE_DUR = 0.42
CRACK_T, SHATTER_T, INTRO_END = 4.45, 6.45, 7.95
GIVEUP0, GIVEUP1 = 7.85, 10.6
SEL0, SEL_LAND, SEL1 = 10.45, 13.85, 14.1
CONF0, CONF1 = 13.95, 16.05
ITEM0, ITEM_LAND, ITEM1 = 15.9, 18.98, 21.0
COMBO0 = 20.9


def slot_info(i):
    k = SLOTS[i]
    if k is None:
        return "KUPPEL 003", "ID 003 · LEER", "#6a6e7e"
    f = C.FILES[k]
    return C.MONSTERS[k]["name"], f"ID {f['id']} · GEFAHR {f['danger']}", C.MONSTERS[k]["accent"]


def handprints(cx, cy, s=1.0, op=0.35):
    """small hand prints on the inside of the empty dome 003 (somebody was in there)"""
    one = lambda x, y, a: (f'<g transform="translate({x},{y}) rotate({a}) scale({s})" opacity="{op}"><ellipse cx="0" cy="0" rx="20" ry="24" fill="#d8ecff"/>'
                           + "".join(f'<ellipse cx="{fx}" cy="{fy}" rx="6" ry="13" fill="#d8ecff"/>' for fx, fy in ((-18, -30), (-6, -38), (6, -38), (18, -30), (28, -6)))
                           + '</g>')
    return one(cx - 60, cy, -12) + one(cx + 50, cy - 40, 10)


def intro_domes():
    t0, t1 = 0.0, INTRO_END
    o = [f'<rect width="{W}" height="{H}" fill="{LAB_WALL}"/>']
    hall = [lab_wall(-1200, SW_GAP * 5 + 1200, SW_BASE, seed=3)]
    for k in range(-1, 6):              # pillars between the domes: beacon, small monitor, cables
        x = 540 + k * SW_GAP + SW_GAP / 2
        hall.append(f'<rect x="{x - 40}" y="120" width="80" height="{SW_BASE - 120}" fill="#11141c" stroke="{INK}" stroke-width="4"/>'
                    f'<rect x="{x - 40}" y="{SW_BASE - 260}" width="80" height="40" fill="{HAZ}" opacity=".8"/>'
                    + beacon(x, 300, 22))
        if k == 2:
            hall.append(f'<g transform="translate({x},560)">{clock_screen(-70, 0, 140, 90, 44)}</g>')
        elif k in (0, 4):
            hall.append(monitor(x - 64, 560, 128, 84, f'<path d="M{x - 54},{620} l20,-14 l16,10 l22,-30 l18,20 l20,-8" stroke="{GREEN}" stroke-width="4" fill="none"/>'))
        if k == 3:
            hall.append(cctv(x, 120, 1.0, flip=True))
    for i, k in enumerate(SLOTS):
        cx = 540 + i * SW_GAP
        name, sub, acc = slot_info(i)
        hall.append(plate(cx, 400, f"KUPPEL 00{i + 1}", "#e8ebf2", 30))
        if k is None:
            hall.append(glass_dome(f"sd{i}", cx, SW_BASE, SW_W, SW_H, content=handprints(cx, SW_BASE - 560)))
        else:
            hall.append(dome(f"sd{i}", k, f"sm{i}", cx, SW_BASE, SW_W, SW_H, eyes=False))
    shd, _ = shards("sd", 540 + FID * SW_GAP, SW_BASE - SW_H * 0.55)
    smoke = "".join(f'<circle cx="{540 + FID*SW_GAP + dx}" cy="{SW_BASE - dy}" r="{r}" fill="#8f95a3"/>' for dx, dy, r in
                    ((-200, 60, 70), (190, 70, 76), (-60, 40, 64), (80, 50, 70), (-250, 220, 52), (250, 250, 52), (-220, 480, 44), (230, 540, 44)))
    hall.append(shd + f'<g id="sdsm" opacity="0">{smoke}</g>')
    o.append(f'<g id="zoomg"><g id="strip">{"".join(hall)}</g></g>')
    o.append(f'<rect id="rmfl" width="{W}" height="{H}" fill="#000" opacity="0"/>'
             f'<rect id="alrm" width="{W}" height="{H}" fill="{RED}" opacity="0" style="mix-blend-mode:multiply"/>')
    names = "".join(f'<g id="sn{i}" opacity="0"><text x="540" y="1650" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" '
                    f'fill="{slot_info(i)[2]}" stroke="#000" stroke-width="6" paint-order="stroke">{slot_info(i)[0]}</text>'
                    f'<text x="540" y="1700" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="28" letter-spacing="2" fill="#9aa0b0">{slot_info(i)[1]}</text></g>'
                    for i in range(len(SLOTS)))
    dots = "".join(f'<circle id="dt{i}" cx="{540 + (i - 2) * 34}" cy="1752" r="9" fill="#5a5e6e"/>' for i in range(len(SLOTS)))
    o.append(f'<g id="ui">{names}{dots}'
             f'<text x="120" y="1668" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="72" fill="#fff" opacity=".5">‹</text>'
             f'<text x="960" y="1668" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="72" fill="#fff" opacity=".5">›</text>'
             f'<g id="fing" opacity="0"><circle cx="0" cy="0" r="46" fill="#fff" opacity=".25"/><circle cx="0" cy="0" r="26" fill="#fff" opacity=".75"/></g></g>')
    # headline: white with red highlight, not too big
    o.append(f'<g id="ttl" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="tt1" x="540" y="236" font-size="80" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">EIN <tspan fill="{RED}">MONSTER</tspan></text>'
             f'<text id="tt2" x="540" y="330" font-size="80" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">BRICHT <tspan fill="{RED}">AUS.</tspan></text></g>')
    # warning signal
    o.append(f'<g id="warn" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="40" y="170" width="1000" height="170" rx="16" fill="#120406" stroke="{RED}" stroke-width="8"/>'
             f'<path d="M110,300 l45,-80 l45,80z" fill="{RED}"/><text x="155" y="292" font-size="48" fill="#000">!</text>'
             f'<path d="M880,300 l45,-80 l45,80z" fill="{RED}"/><text x="925" y="292" font-size="48" fill="#000">!</text>'
             f'<text x="540" y="244" font-size="58" fill="{RED}">WARNUNG</text>'
             f'<text x="540" y="304" font-size="32" fill="#fff" letter-spacing="2">KUPPEL 004 · EINDÄMMUNG VERLETZT</text></g>')
    o.append(f'<g id="frei" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="150" y="380" width="780" height="150" rx="14" fill="none" stroke="{RED}" stroke-width="12" transform="rotate(-6 540 455)"/>'
             f'<text x="540" y="492" font-size="92" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke" transform="rotate(-6 540 455)">AUSGEBROCHEN</text></g>')
    o.append(VIGN)
    sid = scene(t0, t1, "".join(o), cam=None, bg="#060609")

    tween(0.08, "#tt1", 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.7, "svgOrigin": "540 210"}, opacity=1, scale=1)
    tween(0.42, "#tt2", 0.24, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.9, "svgOrigin": "540 300"}, opacity=1, scale=1)
    shake(f"#{sid}c", 0.5, 12)
    loop(0.0, CRACK_T, f"#{sid} .bcn", 1.1, {"opacity": 0.35}, {"opacity": 0.8})
    loop(0.0, t1, f"#{sid} .camled", 0.5, {"opacity": 0.2}, {"opacity": 1}, ease="steps(1)")
    TICKS.extend([(0.08, "boom"), (0.42, "boom")])
    for i, k in enumerate(SLOTS):
        if k:
            monster_life(k, f"sm{i}", t0, CRACK_T if k == "faceless" else t1, seed=11 + i)
    at(0.0, "#strip", x=0)
    at(0.0, "#sn0", opacity=1); at(0.0, "#dt0", attr={"fill": RED, "r": 12})
    for ts, i in SWIPE_STOPS[1:]:
        tween(ts, "#strip", SWIPE_DUR, ease="power3.inOut", x=-i * SW_GAP)
        tween(ts - 0.05, "#fing", SWIPE_DUR + 0.05, ease="power2.inOut", frm={"opacity": 0.9, "x": 820, "y": 1500}, x=260, y=1480)
        at(ts + SWIPE_DUR + 0.02, "#fing", opacity=0)
        at(ts + 0.08, f"#sn{i-1}", opacity=0); at(ts + 0.08, f"#dt{i-1}", attr={"fill": "#5a5e6e", "r": 9})
        tween(ts + SWIPE_DUR - 0.08, f"#sn{i}", 0.2, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.4, "svgOrigin": "540 1630"}, opacity=1, scale=1)
        at(ts + SWIPE_DUR - 0.08, f"#dt{i}", attr={"fill": RED, "r": 12})
        TICKS.extend([(ts, "whoosh"), (ts + SWIPE_DUR - 0.04, "soft")])
    # on to dome 005 ... and 004 cracks behind the swipe
    ts = 3.85
    tween(ts, "#strip", CRACK_T - ts, ease="power2.in", x=-(FID + 0.24) * SW_GAP)
    tween(ts - 0.05, "#fing", CRACK_T - ts + 0.05, ease="power2.in", frm={"opacity": 0.9, "x": 820, "y": 1500}, x=640, y=1495)
    at(CRACK_T, "#fing", opacity=0)
    at(ts + 0.1, f"#sn{FID}", opacity=0)
    TICKS.append((ts, "whoosh"))
    # CRACK + WARNING SIGNAL
    tween(CRACK_T, "#strip", 0.28, ease="back.out(2.2)", x=-FID * SW_GAP)
    tween(CRACK_T, "#ttl", 0.2, ease="power2.in", opacity=0, y=-40)
    tween(CRACK_T, f"#sd{FID}ck", 0.12, ease="power3.out", attr={"stroke-dashoffset": SW_H * 1.6 * 0.72})
    shake(f"#sd{FID}in", CRACK_T, 14, 8)
    flicker("#rmfl", CRACK_T, [(0, 0.85), (0.06, 0.1), (0.14, 0.8), (0.22, 0), (0.42, 0.7), (0.5, 0), (1.4, 0.6), (1.48, 0)])
    flicker(f"#{sid} .lamp", CRACK_T, [(0, 0.1), (0.06, 1), (0.14, 0.1), (0.22, 0.2)])
    t = CRACK_T + 0.25
    while t < SHATTER_T + 0.9:                    # alarm: everything pulses red, the warning blinks
        at(t, "#alrm", opacity=0.55); at(t, f"#{sid} .bcn", opacity=1); at(t, "#warn", opacity=1)
        at(t + 0.28, "#alrm", opacity=0.1); at(t + 0.28, f"#{sid} .bcn", opacity=0.3); at(t + 0.28, "#warn", opacity=0.25)
        t += 0.56
    at(SHATTER_T + 1.0, "#warn", opacity=0); at(SHATTER_T + 1.0, "#alrm", opacity=0.15)
    tween(CRACK_T + 0.25, "#warn", 0.2, ease="back.out(2.5)", frm={"scale": 1.4, "svgOrigin": "540 255"}, scale=1)
    tween(CRACK_T + 0.3, f"#sn{FID}", 0.2, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.6, "svgOrigin": "540 1630"}, opacity=1, scale=1)
    TICKS.extend([(CRACK_T, "boom"), (CRACK_T, "stamp")])
    m = f"sm{FID}"
    PV = C.PIVOT["faceless"]
    tween(CRACK_T + 0.25, f"#{m}hd", 0.9, ease="sine.inOut", rotation=-16, svgOrigin=_o(PV["hd"]))
    tween(CRACK_T + 1.15, f"#{m}hd", 0.25, ease="power3.out", rotation=4, svgOrigin=_o(PV["hd"]))
    tween(CRACK_T + 1.15, f"#{m}ey", 0.18, ease="power2.out", opacity=1)
    tween(CRACK_T + 1.15, f"#{m}ey .glow", 0.3, ease="power2.out", opacity=0.55)
    TICKS.append((CRACK_T + 1.15, "boom"))
    tween(CRACK_T + 0.45, "#zoomg", SHATTER_T - CRACK_T - 0.45, ease="power2.in", frm={"scale": 1, "svgOrigin": "540 1000"}, scale=1.55)
    tween(CRACK_T + 1.2, f"#sd{FID}ck", 0.15, ease="power3.out", attr={"stroke-dashoffset": SW_H * 1.6 * 0.4})
    tween(CRACK_T + 1.6, f"#sd{FID}ck", 0.12, ease="power3.out", attr={"stroke-dashoffset": 0})
    tween(CRACK_T + 1.0, f"#{m}al", 0.35, ease="power2.out", rotation=25, svgOrigin=_o(PV["al"]))
    tween(CRACK_T + 1.0, f"#{m}ar", 0.35, ease="power2.out", rotation=-25, svgOrigin=_o(PV["ar"]))
    t, k = CRACK_T + 0.3, 0
    while t < SHATTER_T:
        a = 3 + 10 * (t - CRACK_T) / (SHATTER_T - CRACK_T)
        at(t, f"#sd{FID}", x=round(a if k % 2 else -a, 1))
        t += 0.05; k += 1
    at(SHATTER_T, f"#sd{FID}", x=0)
    for tb in (CRACK_T + 0.5, CRACK_T + 0.95, CRACK_T + 1.3, CRACK_T + 1.6, CRACK_T + 1.8):
        TICKS.append((tb, "beat"))
    TICKS.append((SHATTER_T - 0.75, "rise"))
    # SHATTER
    at(SHATTER_T, f"#sd{FID}gl", opacity=0); at(SHATTER_T, f"#sd{FID}ck", opacity=0)
    at(SHATTER_T, "#sdsh", opacity=1)
    cx, cy = 540 + FID * SW_GAP, SW_BASE - SW_H * 0.55
    rng = random.Random(8)
    for k in range(18):
        a = 2 * math.pi * k / 18
        d = rng.uniform(500, 900)
        tween(SHATTER_T, f"#sds{k}", 0.8, ease="power2.out", x=round(math.cos(a) * d), y=round(math.sin(a) * d * 0.9 + 200),
              rotation=rng.randint(-300, 300), svgOrigin=f"{cx} {cy}", opacity=0)
    tween(SHATTER_T, "#sdsm", 0.15, ease="power2.out", frm={"opacity": 0, "scale": 0.6, "svgOrigin": f"{cx} {SW_BASE - 400}"}, opacity=0.6, scale=1)
    tween(SHATTER_T + 0.35, "#sdsm", 0.7, ease="power1.in", scale=1.5, opacity=0, svgOrigin=f"{cx} {SW_BASE - 400}")
    flash(SHATTER_T, "#fff", 0.95, 0.35)
    flash(SHATTER_T + 0.05, RED, 0.5, 0.5)
    shake(f"#{sid}c", SHATTER_T, 30, 12)
    tween(SHATTER_T, f"#{m}al", 0.3, ease="power2.out", rotation=8, svgOrigin=_o(PV["al"]))
    tween(SHATTER_T, f"#{m}ar", 0.3, ease="power2.out", rotation=-8, svgOrigin=_o(PV["ar"]))
    tween(SHATTER_T + 0.3, f"#sd{FID}m", INTRO_END - SHATTER_T - 0.3, ease="power2.out",
          frm={"scale": 1, "svgOrigin": f"{cx} {SW_BASE}"}, scale=1.22, y=90)
    tween(SHATTER_T + 0.3, f"#{m}ll", 0.35, ease="steps(3)", rotation=-14, svgOrigin=_o(PV["ll"]), yoyo=True, repeat=1)
    tween(SHATTER_T + 0.65, f"#{m}lr", 0.35, ease="steps(3)", rotation=14, svgOrigin=_o(PV["lr"]), yoyo=True, repeat=1)
    tween(SHATTER_T + 0.35, "#frei", 0.22, ease="back.out(3)", frm={"opacity": 0, "scale": 2.2, "svgOrigin": "540 455"}, opacity=1, scale=1)
    shake(f"#{sid}c", SHATTER_T + 0.4, 14)
    TICKS.extend([(SHATTER_T, "land"), (SHATTER_T + 0.38, "stamp")])


# ---- DU KANNST JETZT SCHON AUFGEBEN. (glitch text over the slow zoom on his face)
def give_up():
    t0, t1 = GIVEUP0, GIVEUP1
    p = "gu"
    w_l1 = FT(0.081)
    w_l2 = FT(0.841)

    def gtext(gid, y, fs, txt, red_word=None):
        def body(fill, hl):
            if red_word:
                a, b = txt.split(red_word)
                return f'{a}<tspan fill="{hl}">{red_word}</tspan>{b}'
            return txt
        return (f'<g id="{gid}" data-layout-allow-overlap opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
                f'<text id="{gid}c" x="540" y="{y}" font-size="{fs}" fill="#2ef0ff" opacity=".75">{txt}</text>'
                f'<text id="{gid}r" x="540" y="{y}" font-size="{fs}" fill="#ff1030" opacity=".8">{txt}</text>'
                f'<text id="{gid}m" x="540" y="{y}" font-size="{fs}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">{body("#fff", RED)}</text></g>')
    inner = (f'<rect width="{W}" height="{H}" fill="#07060a"/><circle id="gugl" cx="540" cy="800" r="980" fill="url(#redglow)" opacity=".45"/>'
             f'<g id="guf"><g transform="translate(540,820) scale(1.05)">{C.hollow_face(p, crack=False)}</g></g>'
             f'<rect id="gudk" width="{W}" height="{H}" fill="#000" opacity="0"/>'
             f'<g id="gutx">{gtext("gu1", 1400, 68, "DU KANNST JETZT")}{gtext("gu2", 1490, 78, "SCHON AUFGEBEN.", "AUFGEBEN.")}</g>'
             f'<g id="gubar" opacity="0"><rect x="0" y="1380" width="1080" height="18" fill="#2ef0ff" opacity=".35"/><rect x="0" y="1520" width="1080" height="10" fill="{RED}" opacity=".5"/></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.2), origin="50% 38%", bg="#07060a", ease="power1.in")
    at(t0, f"#{p}gw", opacity=1)
    loop(t0, t1, f"#{p}gw", 0.5, {"opacity": 0.55}, {"opacity": 1})
    tween(t0, f"#{p}hd", t1 - t0, ease="sine.inOut", frm={"rotation": 3, "svgOrigin": "0 300"}, rotation=-4)
    tween(t0 + 0.2, "#gudk", t1 - t0 - 0.2, ease="power1.in", opacity=0.3)
    tween(t0 + 0.2, "#gugl", t1 - t0 - 0.2, ease="power1.in", opacity=0.12)
    tween(t0, f"#{sid}", 0.15, frm={"opacity": 0}, opacity=1)
    for gid, tt in (("gu1", w_l1), ("gu2", w_l2)):
        at(tt, f"#{gid}", opacity=1)
        tween(tt, f"#{gid}", 0.18, ease="back.out(3)", frm={"scale": 1.5, "svgOrigin": "540 1500"}, scale=1)
        shake(f"#{sid}c", tt, 18, 8)
        TICKS.extend([(tt, "boom"), (tt, "glitch")])
    rng = random.Random(21)
    t = w_l1
    while t < t1 - 0.1:                         # RGB split jitter + glitch bars
        for gid in ("gu1", "gu2"):
            dx = rng.choice((4, 7, 10, 14))
            at(t, f"#{gid}c", x=-dx, y=rng.randint(-3, 3)); at(t, f"#{gid}r", x=dx, y=rng.randint(-3, 3))
            at(t, f"#{gid}m", x=rng.choice((0, 0, 0, -5, 5)), skewX=rng.choice((0, 0, 0, -8, 8)))
        if rng.random() < 0.3:
            at(t, "#gubar", opacity=1, y=rng.randint(-200, 200))
            TICKS.append((t, "glitch"))
        else:
            at(t, "#gubar", opacity=0)
        t = round(t + 0.07, 3)
    TICKS.append((w_l2 + 0.9, "beat"))
    tween(t1 - 0.2, f"#{sid}", 0.2, ease="power2.in", opacity=0)


# ---- ROUND 1: four domes
LAB_X = [140, 407, 673, 940]
LAB_BASE, LAB_W, LAB_H = 1060, 228, 560
M_PICK = C.LAB_ORDER.index("faceless")


def lab_select():
    prefix, ip = "mc", "mi"
    t0, t1 = SEL0, SEL1
    domes, entries, pids, centers = [], [], [], []
    for i, k in enumerate(C.LAB_ORDER):
        cx = LAB_X[i]
        p = f"{prefix}a{i}"
        f = C.FILES[k]
        domes.append(dome(f"{prefix}{i}", k, p, cx, LAB_BASE, LAB_W, LAB_H, broken=(k == "faceless"), eyes=True,
                          name=C.MONSTERS[k]["name"], sel=True))
        domes.append(f'<text x="{cx}" y="{LAB_BASE + 118}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="22" letter-spacing="2" '
                     f'fill="{RED if k == "faceless" else "#9aa0b0"}">ID {f["id"]}{" · ENTKOMMEN" if k == "faceless" else ""}</text>')
        d = C.MONSTERS[k]
        entries.append((d["name"], f"ID {f['id']} · STATUS: {f['status']} · GEFAHR: {f['danger']}", d["ability"], d["accent"]))
        pids.append((k, p))
        centers.append(f"{cx} {LAB_BASE - LAB_H/2}")
    CENTERS[prefix] = centers
    inner = (lab_wall(0, 1080, 1200, seed=5) + '<rect width="1080" height="1920" fill="#000" opacity=".45"/>'
             + title(prefix + "t", "WÄHLE DAS", "MONSTER", "RUNDE 1 / 2 · 4 KUPPELN")
             + "".join(domes) + info_panel(ip, entries, y0=1290) + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.03), bg="#07070b")
    for i in range(4):
        at(t0, f"#{prefix}{i}dm", opacity=DIM[prefix] * 0.6)
    tween(t0, f"#{prefix}t", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -80}, opacity=1, x=0)
    for i in range(4):
        tween(t0 + 0.03 + i * 0.06, f"#{prefix}{i}", 0.4, ease="back.out(1.4)", frm={"y": 600, "opacity": 0}, y=0, opacity=1)
    tween(t0, f"#{sid}", 0.12, frm={"opacity": 0}, opacity=1)
    TICKS.append((t0, "whoosh"))
    for k, p in pids:
        monster_life(k, p, t0, t1, seed=len(k))
    land = run_selection(prefix, ip, t0 + 0.75, SEL_LAND, M_PICK, steps=14)
    flash(land, RED, 0.35, 0.3)
    shake(f"#{sid}c", land, 14)
    for i in range(4):
        if i != M_PICK:
            tween(land + 0.08, f"#{prefix}{i}", 0.2, ease="power2.in", opacity=0.15)
    TICKS.append((land, "land"))


def confirm_monster(t0, t1):
    tn = FT(5.2)
    rays = "".join(f'<path d="M540,900 L{540 + 1600*math.cos(a):.0f},{900 + 1600*math.sin(a):.0f} L{540 + 1600*math.cos(a + 0.12):.0f},{900 + 1600*math.sin(a + 0.12):.0f}z" fill="{RED}" opacity=".07"/>'
                   for a in [k * math.pi / 9 for k in range(18)])
    f = C.FILES["faceless"]
    inner = (f'<rect width="{W}" height="{H}" fill="#060508"/><circle cx="540" cy="900" r="950" fill="url(#redglow)" opacity=".55"/>'
             f'<g id="cfr">{rays}</g>'
             f'<g id="cfm"><g transform="translate(540,1560) scale(0.94)">{C.monster("faceless", "cfH", eyes=True)}</g></g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="cfn" x="540" y="228" font-size="96" fill="{RED}" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">THE FACELESS</text>'
             f'<text id="cfa" x="540" y="292" font-size="36" font-weight="800" fill="#fff" opacity="0">KANN LAUTLOS ERSCHEINEN</text>'
             f'<text id="cfi" x="540" y="340" font-size="26" font-weight="800" letter-spacing="3" fill="#9aa0b0" opacity="0">ID {f["id"]} · STATUS: {f["status"]}</text>'
             f'<g id="cfs" opacity="0"><rect x="300" y="1290" width="480" height="104" rx="12" fill="none" stroke="{RED}" stroke-width="10" transform="rotate(-7 540 1342)"/>'
             f'<text x="540" y="1370" font-size="74" fill="{RED}" transform="rotate(-7 540 1342)">GEWÄHLT</text></g></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=(1.0, 1.07), origin="50% 30%", bg="#060508")
    tween(t0, "#cfm", 0.45, ease="back.out(1.6)", frm={"scale": 0.42, "x": 0, "y": -260, "opacity": 0.3, "svgOrigin": "540 1560"}, scale=1, y=0, opacity=1)
    tween(t0, "#cfr", t1 - t0, ease="none", frm={"rotation": 0, "svgOrigin": "540 900"}, rotation=25)
    tween(tn, "#cfn", 0.25, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.8, "svgOrigin": "540 200"}, opacity=1, scale=1)
    tween(tn + 0.34, "#cfa", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(tn + 0.5, "#cfi", 0.3, frm={"opacity": 0, "y": 20}, opacity=1, y=0)
    tween(tn + 0.6, "#cfs", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 2.2, "svgOrigin": "540 1342"}, opacity=1, scale=1)
    shake(f"#{sid}c", tn + 0.62, 18)
    monster_life("faceless", "cfH", t0, t1, seed=4)
    tween(tn + 0.04, "#cfH .glow", 0.3, ease="power2.out", frm={"opacity": 0.2}, opacity=0.6)
    TICKS.extend([(t0, "whoosh"), (tn, "boom"), (tn + 0.62, "stamp")])


# ---- ROUND 2: the chosen monster stays big, camera moves back, a row of items rises, swipe, pick
I_ORDER = ["lantern", "timekeeper", "mask", "mirror"]
I_PICK = I_ORDER.index("mirror")
CAR_GAP, CW2, CH2, CAR_Y = 700, 600, 840, 470
ITEM_SWIPES = [(16.85, 1), (17.65, 2), (18.45, 3)]
I_ART = {"lantern": 1.2, "timekeeper": 1.1, "mask": 1.15, "mirror": 1.15}


def wrap_words(txt, n=22):
    out, cur = [], ""
    for w in txt.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    return out + ([cur] if cur else [])


def item_card(i, k):
    cx = 540 + i * CAR_GAP
    x, y = cx - CW2 / 2, CAR_Y
    d = C.ITEMS[k]
    cid = f"ic{i}"
    clip = f"{cid}cp"
    lines = wrap_words(d["ability"].rstrip("."), 24)
    return (f'<g id="{cid}">'
            f'<rect id="{cid}gw" x="{x-30}" y="{y-30}" width="{CW2+60}" height="{CH2+60}" rx="34" fill="url(#cardglow)" opacity="0"/>'
            f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{CW2}" height="{CH2}" rx="22"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{CW2}" height="{CH2}" rx="22" fill="url(#cardbg)"/>'
            f'<g clip-path="url(#{clip})"><rect x="{x}" y="{y + 330}" width="{CW2}" height="300" fill="{d["accent"]}" opacity=".08"/>'
            f'<g transform="translate({cx},{y + 300}) scale({I_ART[k]})">{C.item(k, f"ica{i}")}</g>'
            f'<rect x="{x}" y="{y + 590}" width="{CW2}" height="250" fill="#07070b" opacity=".93"/></g>'
            f'<text x="{cx}" y="{y + 652}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{46 if len(d["name"]) <= 17 else 40}" fill="{d["accent"]}">{d["name"]}</text>'
            f'<text x="{cx}" y="{y + 692}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" letter-spacing="2" fill="#9aa0b0">{d["de"]}</text>'
            + "".join(f'<text x="{cx}" y="{y + 750 + j * 42}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
            + f'<rect x="{x}" y="{y}" width="{CW2}" height="{CH2}" rx="22" fill="none" stroke="#2d2f3c" stroke-width="5"/>'
            f'<g id="{cid}hl" opacity="0"><rect x="{x-8}" y="{y-8}" width="{CW2+16}" height="{CH2+16}" rx="28" fill="none" stroke="{RED}" stroke-width="26" opacity=".25"/>'
            f'<rect x="{x-6}" y="{y-6}" width="{CW2+12}" height="{CH2+12}" rx="27" fill="none" stroke="{RED}" stroke-width="10"/></g></g>')


def item_carousel():
    t0, t1 = ITEM0, ITEM1
    cards = "".join(item_card(i, k) for i, k in enumerate(I_ORDER))
    dots = "".join(f'<circle id="idt{i}" cx="{540 + (i - 1.5) * 36}" cy="1400" r="10" fill="#5a5e6e"/>' for i in range(4))
    inner = (lab_wall(0, 1080, 1480, seed=9) + '<rect width="1080" height="1920" fill="#000" opacity=".5"/>'
             f'<circle cx="540" cy="900" r="900" fill="url(#redglow)" opacity=".25"/>'
             f'<g id="icbk"><g transform="translate(540,1600) scale(1.0)">{C.monster("faceless", "icH", eyes=True)}</g></g>'
             + f'<g id="icti" opacity="0" font-family="Montserrat" font-weight="900">'
             f'<text x="60" y="200" font-size="66" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">WÄHLE, WAS DU</text>'
             f'<text x="56" y="306" font-size="104" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke">MITNIMMST</text>'
             f'<text x="62" y="360" font-size="26" font-weight="800" letter-spacing="3" fill="#9aa0b0">RUNDE 2 / 2 · GEGEN THE FACELESS</text></g>'
             f'<g id="icrow"><g id="icstrip">{cards}</g></g>'
             f'<g id="icui" opacity="0">{dots}'
             f'<text x="70" y="960" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="80" fill="#fff" opacity=".6">‹</text>'
             f'<text x="1010" y="960" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="80" fill="#fff" opacity=".6">›</text>'
             f'<g id="ifing" opacity="0"><circle cx="0" cy="0" r="46" fill="#fff" opacity=".25"/><circle cx="0" cy="0" r="26" fill="#fff" opacity=".75"/></g></g>'
             f'<g id="icst" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="300" y="1440" width="480" height="104" rx="12" fill="none" stroke="{RED}" stroke-width="10" transform="rotate(-7 540 1492)"/>'
             f'<text x="540" y="1520" font-size="74" fill="{RED}" transform="rotate(-7 540 1492)">GEWÄHLT</text></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#07070b")
    # the monster is still big; the camera moves back, he stays behind like a shadow
    tween(t0, "#icbk", 0.9, ease="power2.inOut", frm={"scale": 1.0, "opacity": 1, "svgOrigin": "540 1600"}, scale=0.62, y=-60, opacity=0.22)
    monster_life("faceless", "icH", t0, t1, seed=9)
    tween(t0 + 0.35, "#icti", 0.3, ease="back.out(2)", frm={"opacity": 0, "x": -80}, opacity=1, x=0)
    tween(t0 + 0.4, "#icrow", 0.55, ease="back.out(1.3)", frm={"y": 1500}, y=0)
    tween(t0 + 0.7, "#icui", 0.3, frm={"opacity": 0}, opacity=1)
    TICKS.extend([(t0 + 0.05, "whoosh"), (t0 + 0.4, "rise")])
    at(t0, "#idt0", attr={"fill": RED, "r": 13})
    for i, k in enumerate(I_ORDER):
        item_life(k, f"ica{i}", t0, t1, seed=40 + i)
    at(t0 + 0.9, "#ic0hl", opacity=0.5)
    for ts, i in ITEM_SWIPES:
        tween(ts, "#icstrip", SWIPE_DUR, ease="power3.inOut", x=-i * CAR_GAP)
        tween(ts - 0.05, "#ifing", SWIPE_DUR + 0.05, ease="power2.inOut", frm={"opacity": 0.9, "x": 860, "y": 1100}, x=240, y=1080)
        at(ts + SWIPE_DUR + 0.02, "#ifing", opacity=0)
        at(ts + 0.1, f"#ic{i-1}hl", opacity=0)
        at(ts + SWIPE_DUR - 0.06, f"#ic{i}hl", opacity=0.5)
        at(ts + 0.1, f"#idt{i-1}", attr={"fill": "#5a5e6e", "r": 10}); at(ts + SWIPE_DUR - 0.06, f"#idt{i}", attr={"fill": RED, "r": 13})
        TICKS.extend([(ts, "whoosh"), (ts + SWIPE_DUR - 0.04, "tick")])
    land = ITEM_LAND
    at(land, f"#ic{I_PICK}hl", opacity=1); at(land, f"#ic{I_PICK}gw", opacity=1)
    tween(land, f"#ic{I_PICK}", 0.25, ease="back.out(3)", frm={"scale": 1.0, "svgOrigin": f"{540 + I_PICK*CAR_GAP} {CAR_Y + CH2/2}"}, scale=1.05)
    flash(land, RED, 0.35, 0.3)
    shake(f"#{sid}c", land, 14)
    TICKS.append((land, "land"))
    ts = FT(8.8)
    tween(ts, "#icst", 0.2, ease="back.out(3)", frm={"opacity": 0, "scale": 2.2, "svgOrigin": "540 1492"}, opacity=1, scale=1)
    shake(f"#{sid}c", ts + 0.02, 16)
    TICKS.append((ts, "stamp"))


def combo(t0, t1):
    inner = (f'<rect width="{W}" height="{H}" fill="#060508"/><circle cx="700" cy="930" r="1000" fill="url(#redglow)" opacity=".45"/>'
             f'<g id="cbm"><g transform="translate(290,1600) scale(0.82)">{C.monster("faceless", "cbH", eyes=True)}</g></g>'
             f'<g id="cbl"><g transform="translate(730,1000) scale(1.5)">{C.mirror("cbL")}</g></g>'
             f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<text id="cb1" x="540" y="200" font-size="84" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke">THE FACELESS</text>'
             f'<text id="cb2" x="540" y="278" font-size="64" fill="#fff">+</text>'
             f'<text id="cb3" x="540" y="356" font-size="64" fill="#9fd8ee" stroke="#000" stroke-width="5" paint-order="stroke">THE BROKEN MIRROR</text>'
             f'<g id="cb4"><text x="540" y="1700" font-size="44" fill="#fff" letter-spacing="4" stroke="#000" stroke-width="4" paint-order="stroke">THE LAST NIGHT</text>'
             f'<text x="540" y="1790" font-size="84" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke">03:17 AM</text>'
             f'<text x="540" y="1846" font-size="28" fill="#9aa0b0" letter-spacing="3">FOLGE 1 · THE ESCAPE</text></g></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=None, bg="#060508")
    tween(t0, "#cbm", 0.4, ease="power3.out", frm={"x": -500, "opacity": 0}, x=0, opacity=1)
    tween(t0 + 0.05, "#cbl", 0.45, ease="back.out(1.8)", frm={"y": 900, "scale": 0.4, "svgOrigin": "730 1000"}, y=0, scale=1)
    for k, n in enumerate(("cb1", "cb2", "cb3")):
        tween(t0 + 0.1 + k * 0.14, f"#{n}", 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.7, "svgOrigin": "540 300"}, opacity=1, scale=1)
    tween(t0 + 0.8, "#cb4", 0.3, ease="back.out(2)", frm={"opacity": 0, "y": 40}, opacity=1, y=0)
    monster_life("faceless", "cbH", t0, t1, seed=12)
    item_life("mirror", "cbL", t0, t1)
    tz = t1 - 0.6                      # zoom into the mirror glass -> the story starts on the other side
    gx, gy = 730, 1000 - 40 * 1.5
    tween(tz, f"#{sid}c", t1 - tz, ease="power3.in", scale=8, x=-(gx - 540) * 8, y=-(gy - 960) * 8, transformOrigin="50% 50%")
    flash(t1 - 0.18, COLD, 0.9, 0.45)
    TICKS.extend([(t0, "whoosh"), (t0 + 0.1, "boom"), (tz, "rise")])


def intro():
    intro_domes()
    give_up()
    lab_select()
    confirm_monster(CONF0, CONF1)
    item_carousel()
    combo(COMBO0, STORY0 + 0.05)



# ================================================================= STORY (take times -> S())
CRACK_TIMES = [23.3, 28.2, 39.7]          # each look into the mirror costs one crack
CRACK_D = ["M20,-70 L-30,-130 L-50,-175 M20,-70 L80,-118 L96,-150 M20,-70 L62,20 L98,50 M20,-70 L-24,-40",
           "M-48,40 L-100,8 M-48,40 L-22,108 L-60,152 M-48,40 L12,62 L46,24 M-48,40 L-70,90",
           "M0,-40 L-90,-170 M0,-40 L100,-168 M0,-40 L112,38 M0,-40 L-106,64 M0,-40 L-22,172 M0,-40 L62,140 M-40,-100 L-108,-60 M60,-100 L110,-80 M40,60 L100,100"]


def faceless_at(x, y, s, extra=""):
    p = uid("H")
    return p, f'<g transform="translate({x},{y}) scale({s})" {extra}>{C.monster("faceless", p, eyes=True)}</g>'


def frozen(p, t0, t1):
    loop(t0, t1, f"#{p}ey .glow", 0.8, {"opacity": 0.2}, {"opacity": 0.7})


def raise_mirror(pid, t, dur=0.35, ang=-112):
    tween(t, f"#{pid}ar", dur, ease="power2.out", rotation=ang, svgOrigin=_o(HP["ar"]))
    tween(t, f"#{pid}hm", dur, ease="power2.out", rotation=-ang, svgOrigin="0 0")


def reflection(kind, p):
    """what the mirror shows (drawn in screen space 1080x1920, mirrored, then shrunk into the glass)"""
    if kind == "glass":
        o = [f'<rect width="{W}" height="{H}" fill="#141a26"/>',
             f'<circle cx="540" cy="900" r="900" fill="url(#redglow)" opacity=".35"/>',
             f'<path d="M-200,1920 V700 A740,740 0 0 1 1280,700 V1920" fill="#bfe0ff" opacity=".12" stroke="#d8ecff" stroke-width="22"/>',
             f'<path d="M80,1500 V760 A520,520 0 0 1 560,250" stroke="#fff" stroke-width="40" fill="none" opacity=".55" stroke-linecap="round"/>',
             f'<path d="M980,700 A600,600 0 0 0 820,360" stroke="#fff" stroke-width="26" fill="none" opacity=".4" stroke-linecap="round"/>',
             f'<g transform="translate(540,400) scale(-1,1)"><rect x="-200" y="-70" width="400" height="130" rx="12" fill="#0c0d12" stroke="#3a3f4c" stroke-width="8"/>'
             f'<text x="0" y="36" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="104" fill="{RED}">004</text></g>']
        return "".join(o)
    back = ""
    if kind == "faceless":
        fp, fw = faceless_at(540, BW_Y1 + 10, depth_scale(BW_Y1 + 10, 1330, 0.75))
        back = fw
        REFL_F.append(fp)
    return f'<g transform="translate(1080,0) scale(-1,1)">{corridor(p, extra_back=back)}</g>'


REFL_F = []


def mirror_close(t0, t1, refl, cracks_before=0, new_crack=None, cx=540, cy=930, s=3.1, push=(1.0, 1.06), dark=0.55, heavy=False):
    """the Broken Mirror up close in the Sleepwalker's hand; the glass shows what stands behind you"""
    p = uid("mc")
    REFL_F.clear()
    k = 0.22
    rf = reflection(refl, p + "r")
    studs = "".join(f'<circle cx="{138*math.cos(a)*0.97:.0f}" cy="{-40 + 176*math.sin(a)*0.97:.0f}" r="9" fill="#b8bfcc" stroke="{INK}" stroke-width="3"/>'
                    for a in [j * math.pi / 6 for j in range(12)])
    cracks = []
    for j in range(3):
        if j < cracks_before or (new_crack is not None and j == cracks_before):
            anim = new_crack is not None and j == cracks_before
            da = ' stroke-dasharray="700" stroke-dashoffset="700"' if anim else ""
            cracks.append(f'<path id="{p}k{j}" d="{CRACK_D[j]}" stroke="#0a0d12" stroke-width="7" fill="none" opacity=".7"{da}/>'
                          f'<path id="{p}w{j}" d="{CRACK_D[j]}" stroke="#eef6ff" stroke-width="3" fill="none"{da}/>')
    gc = f"{p}gc"
    glass = (f'<clipPath id="{gc}"><ellipse cx="0" cy="-40" rx="112" ry="150"/></clipPath>'
             f'<ellipse cx="0" cy="-40" rx="112" ry="150" fill="#24323f"/>'
             f'<g clip-path="url(#{gc})"><g id="{p}rf" transform="translate({-540*k:.1f},{-40 - 960*k:.1f}) scale({k})">{rf}</g>'
             f'<rect x="-120" y="-200" width="240" height="320" fill="#9fd8ee" opacity=".08"/>'
             f'<path id="{p}sh" d="M-160,-260 L-110,-260 L60,200 L10,200z" fill="#fff" opacity=".14"/>{"".join(cracks)}</g>'
             f'<ellipse cx="0" cy="-40" rx="112" ry="150" fill="none" stroke="{INK}" stroke-width="5"/>')
    frame = (f'<path d="M-22,120 L22,120 L30,250 Q0,268 -30,250z" fill="#7d8597" stroke="{INK}" stroke-width="6"/>'
             f'<ellipse cx="0" cy="-40" rx="138" ry="176" fill="#8f97a8" stroke="{INK}" stroke-width="7"/>{studs}{glass}')
    hand = hand_from_bottom(0, 200, 0.42)
    bg = f'<g transform="translate(1080,0) scale(-1,1)">{corridor(p + "b", dark=dark)}</g>'
    inner = (bg + f'<g id="{p}all"><g transform="translate({cx},{cy}) scale({s})">{frame}{hand}</g></g>' + VIGN)
    sid = scene(t0, t1, inner, cam=push, origin=f"{cx/10.8:.0f}% {(cy - 120)/19.2:.0f}%")
    loop(t0, t1, f"#{p}all", 1.7, {"rotation": -1.5, "svgOrigin": f"{cx} {cy + 600}"}, {"rotation": 1.5})
    loop(t0, t1, f"#{p}sh", 2.2, {"x": -60}, {"x": 120})
    for fp in REFL_F:
        frozen(fp, t0, t1)
    if new_crack is not None:
        j = cracks_before
        tc = S(CRACK_TIMES[j])
        tween(tc, f"#{p}k{j}", 0.18, ease="power3.out", attr={"stroke-dashoffset": 0})
        tween(tc, f"#{p}w{j}", 0.18, ease="power3.out", attr={"stroke-dashoffset": 0})
        shake(f"#{p}all", tc, 10, 8)
        flash(tc, "#e6f2ff", 0.45, 0.2, z=3)
        TICKS.append((tc, "glass"))
    return sid, p


def build_story():
    # 1. "Drei Uhr siebzehn." the monitor: 03:17 AM, glitching
    scr = (f'<rect width="{W}" height="{H}" fill="#07080c"/>'
           + f'<g id="mo1">{monitor(90, 520, 900, 640, "", "mo1m")}'
           f'<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
           f'<text id="mo1t" x="540" y="900" font-size="230" fill="{GREEN}">03:17</text>'
           f'<text x="860" y="740" font-size="54" fill="{GREEN}">AM</text>'
           f'<text x="540" y="1060" font-size="34" font-weight="800" fill="{GREEN}" letter-spacing="3" opacity=".8">SEKTOR 03 · LABOR B-7</text>'
           f'<text id="mo1w" x="540" y="1120" font-size="34" fill="{RED}" letter-spacing="2">KUPPEL 004: SIGNAL VERLOREN</text></g>'
           f'<rect x="90" y="520" width="900" height="640" fill="url(#scan)" opacity=".5"/></g>'
           + f'<g transform="translate(540,1480)">{beacon(0, 0, 30)}</g>'
           + f'<rect id="mo1g" x="90" y="760" width="900" height="40" fill="{GREEN}" opacity="0"/>' + VIGN)
    t0, t1 = S(10.8), S(12.45)
    sid = scene(t0, t1, scr, cam=(1.0, 1.1), origin="50% 42%")
    loop(t0, t1, f"#{sid} .bcn", 0.5, {"opacity": 0.3}, {"opacity": 1})
    loop(t0, t1, "#mo1w", 0.3, {"opacity": 0.2}, {"opacity": 1}, ease="steps(1)")
    for tg in (S(11.2), S(11.9), S(12.2)):
        at(tg, "#mo1t", x=-14, skewX=-12); at(tg, "#mo1g", opacity=0.5, y=-60)
        at(tg + 0.06, "#mo1t", x=10, skewX=8); at(tg + 0.06, "#mo1g", opacity=0.3, y=40)
        at(tg + 0.12, "#mo1t", x=0, skewX=0); at(tg + 0.12, "#mo1g", opacity=0)
        TICKS.append((tg, "glitch"))

    # 2. "Du wachst im Labor auf." sitting on the corridor floor, red light, waking up
    hp, h = hero_at(540, 1760, 1.05, "closed", sitting=True, mirror=True)
    t0, t1 = S(12.45), S(14.15)
    sid = scene(t0, t1, corridor("c2") + h + VIGN, cam=(1.25, 1.0), origin="50% 80%", ease="power2.out")
    loop(t0, t1, f"#{sid} .bcn", 0.6, {"opacity": 0.3}, {"opacity": 0.9})
    expr(hp, S(13.1), "neutral")
    look(hp, S(13.4), -26); look(hp, S(13.75), 26); look(hp, S(14.05), 0)

    # 3. "Kuppel vier ist leer." the broken dome 004, empty; you stand in front of it
    room = lab_wall(0, 1080, 1480, seed=12)
    dm = dome("d3", None, "d3x", 620, 1480, 600, 1000, broken=True)
    dm += plate(620, 390, "KUPPEL 004", "#e8ebf2", 34) + plate(620, 1700, "ENTKOMMEN", RED, 40, pid="d3st")
    shards_floor = "".join(f'<path d="M{x},{y} l{a},{-b} l{a},{b}z" fill="#d8ecff" opacity=".55"/>' for x, y, a, b in
                           ((200, 1700, 22, 30), (380, 1760, 16, 22), (760, 1720, 20, 26), (930, 1800, 26, 30), (500, 1840, 14, 18)))
    hp, h = hero_at(210, 1790, 0.9, "unsure", mirror=True)
    t0, t1 = S(14.15), S(16.0)
    sid = scene(t0, t1, room + dm + shards_floor + h + VIGN, cam=(1.0, 1.08), origin="55% 50%")
    loop(t0, t1, "#d3st", 0.5, {"opacity": 0.3}, {"opacity": 1}, ease="steps(1)")
    look(hp, t0, 30)
    expr(hp, S(15.2), "fear")
    TICKS.append((S(14.6), "beat"))

    # 4. "The Faceless macht kein Geräusch." wide: the long corridor, you walk slowly, the lights flicker;
    #    for one frame something stands at the door far back (hidden detail)
    fp4, fw4 = faceless_at(600, BW_Y1 + 8, depth_scale(BW_Y1 + 8, 1330, 0.78), extra='id="f4w" opacity="0"')
    hp, h = hero_at(540, 1540, depth_scale(1540), "neutral", mirror=True)
    t0, t1 = S(16.0), S(18.1)
    sid = scene(t0, t1, corridor("c4", extra_back=fw4) + f'<g id="w{hp}">{h}</g>' + VIGN, cam=(1.0, 1.05))
    walk(hp, t0, t1 - 0.2, 0, step=0.55)
    tween(t0, f"#w{hp}", t1 - t0, ease="none", frm={"scale": 1, "svgOrigin": "540 1540"}, scale=1.12, y=60)
    flicker(f"#{sid} .clt", S(17.0), [(0, 0.1), (0.05, 0.85), (0.1, 0.05), (0.18, 0.85)])
    at(S(17.05), "#f4w", opacity=0.85); at(S(17.15), "#f4w", opacity=0)
    frozen(fp4, t0, t1)
    TICKS.append((S(17.0), "glitch"))

    # 5. "Keine Schritte. Kein Atem." close: you stop, hold your breath, listen
    hp, h = hero_at(540, 2250, 2.4, "fear", mirror=True)
    t0, t1 = S(18.1), S(20.45)
    corr = corridor("c5", dark=0.35)
    sid = scene(t0, t1, corr + h + VIGN, cam=None)
    look(hp, S(18.5), -40); look(hp, S(19.3), 40); look(hp, S(20.0), 0)
    expr(hp, S(19.3), "closed")
    expr(hp, S(19.9), "fear")
    tremble(hp, S(18.2), S(20.4), 2)

    # 6. "Nur dein Spiegel zeigt, was hinter dir steht. Hinter dir: der leere Gang." (crack 1)
    mirror_close(S(20.45), S(25.4), "empty", cracks_before=0, new_crack=True, push=(1.0, 1.1))

    # 7. "Du gehst weiter. Du schaust wieder hinein." walk on with the mirror; raise it, look in
    hp, h = hero_at(540, 1560, depth_scale(1560), "unsure", mirror=True)
    t0, t1 = S(25.4), S(28.05)
    sid = scene(t0, t1, corridor("c7", dark=0.2) + f'<g id="w{hp}">{h}</g>' + VIGN, cam=(1.0, 1.06))
    walk(hp, t0, S(26.6), 0, step=0.5, carry=True)
    tween(t0, f"#w{hp}", S(26.6) - t0, ease="none", frm={"scale": 1, "svgOrigin": "540 1560"}, scale=1.1, y=40)
    raise_mirror(hp, S(26.7))
    look(hp, S(26.9), 30)
    expr(hp, S(27.4), "fear")

    # 8. "Jetzt steht er am Ende des Gangs." (crack 2) – in the mirror, at the far end
    mirror_close(S(28.05), S(30.1), "faceless", cracks_before=1, new_crack=True, push=(1.0, 1.18))
    TICKS.append((S(28.6), "beat"))

    # 9. "Du rennst." close, running, camera shakes
    hp, h = hero_at(540, 1980, 1.55, "shock", mirror=True)
    t0, t1 = S(30.1), S(31.0)
    lines = "".join(f'<rect class="spd" x="{x}" y="{y}" width="6" height="{l}" fill="#fff" opacity=".25"/>' for x, y, l in
                    ((60, 300, 260), (180, 900, 340), (920, 420, 300), (1010, 1100, 280), (120, 1400, 240), (980, 1500, 300)))
    sid = scene(t0, t1, corridor("c9", dark=0.15) + lines + h + VIGN, cam=(1.06, 1.12))
    walk(hp, t0, t1, 0, step=0.18, run=True)
    loop(t0, t1, f"#{sid} .spd", 0.12, {"y": -200}, {"y": 300}, ease="none")
    shake(f"#{sid}c", t0, 16, 10)

    # 10. "Zur Sicherheitstür." the heavy door at the end: SEKTOR 03
    door = (lab_wall(0, 1080, 1480, seed=31)
            + f'<rect x="250" y="420" width="580" height="1060" fill="#0c0d12" stroke="{INK}" stroke-width="8"/>'
            + f'<g id="dl10"><rect x="262" y="432" width="278" height="1048" fill="#3a3f4c" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<path d="M262,{y} l60,-60 h40 l-60,60z" fill="{HAZ}"/>' for y in range(1440, 1480, 60)) + '</g>'
            + f'<g id="dr10"><rect x="540" y="432" width="278" height="1048" fill="#3a3f4c" stroke="{INK}" stroke-width="6"/></g>'
            + f'<rect x="262" y="1060" width="556" height="40" fill="{HAZ}"/>'
            + plate(540, 300, "SICHERHEITSTÜR · SEKTOR 03", "#e8ebf2", 32)
            + f'<g transform="translate(540,250)">{beacon(0, 0, 26)}</g>'
            + f'<rect x="880" y="900" width="120" height="180" rx="10" fill="#22252f" stroke="{INK}" stroke-width="5"/>'
            + f'<rect x="900" y="920" width="80" height="34" fill="#06140e"/><circle cx="940" cy="1050" r="9" fill="{RED}"/>')
    hp, h = hero_at(140, 1760, 0.95, "fear", mirror=True)
    t0, t1 = S(31.0), S(32.3)
    sid = scene(t0, t1, door + f'<g id="w{hp}">{h}</g>' + VIGN, cam=(1.0, 1.05))
    loop(t0, t1, f"#{sid} .bcn", 0.4, {"opacity": 0.3}, {"opacity": 1})
    walk(hp, t0, t1 - 0.1, 620, step=0.2, run=True)

    # 11. "Code: null, drei, eins, sieben." keypad close-up, digits at the words
    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "0", "#"]
    kx = lambda i: 330 + (i % 3) * 210
    ky = lambda i: 820 + (i // 3) * 200
    pad = (f'<rect width="{W}" height="{H}" fill="#161a24"/>' + lab_wall(0, 1080, 1800, seed=40, lamps=False)
           + '<rect width="1080" height="1920" fill="#000" opacity=".35"/>'
           + f'<rect x="190" y="330" width="700" height="1320" rx="40" fill="#22252f" stroke="{INK}" stroke-width="10"/>'
           + f'<rect x="250" y="420" width="580" height="240" rx="14" fill="#06140e" stroke="#000" stroke-width="6"/>'
           + f'<text x="540" y="395" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" letter-spacing="4" fill="#9aa0b0">SEKTOR 03</text>'
           + "".join(f'<g id="kp{i}"><rect x="{kx(i) - 85}" y="{ky(i) - 80}" width="170" height="160" rx="20" fill="#3a3f4c" stroke="{INK}" stroke-width="6"/>'
                     f'<text x="{kx(i)}" y="{ky(i) + 28}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="80" fill="#e8ebf2">{c}</text></g>'
                     for i, c in enumerate(keys))
           + "".join(f'<text id="kd{j}" x="{340 + j * 133}" y="600" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="130" fill="{GREEN}" opacity="0">{d}</text>'
                     for j, d in enumerate("0317"))
           + f'<circle id="kled" cx="540" cy="1590" r="22" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
           + f'<rect x="250" y="420" width="580" height="240" fill="url(#scan)" opacity=".45"/>'
           + hand_from_bottom(1500, 2400, 1.0, ang=-25, hid="kh") + VIGN)
    t0, t1 = S(32.3), S(34.6)
    sid = scene(t0, t1, pad, cam=(1.0, 1.05), origin="50% 45%")
    presses = [(32.96, 10), (33.28, 2), (33.73, 0), (34.0, 6)]
    tprev = t0
    for j, (tw, ki) in enumerate(presses):
        tt = S(tw)
        hx, hy = kx(ki), ky(ki) + 30
        tween(max(tprev, tt - 0.22), "#kh", min(0.2, tt - tprev), ease="power2.out", x=hx - 1500 + 12, y=hy - 2400 + 27)
        tween(tt, f"#kp{ki}", 0.12, ease="power2.out", frm={"scale": 0.9, "svgOrigin": f"{kx(ki)} {ky(ki)}"}, scale=1)
        at(tt, f"#kp{ki} rect", attr={"fill": "#5d6578"}); at(tt + 0.15, f"#kp{ki} rect", attr={"fill": "#3a3f4c"})
        at(tt, f"#kd{j}", opacity=1)
        TICKS.append((tt, "key"))
        tprev = tt
    tok = S(34.45)
    at(tok, "#kled", attr={"fill": GREEN})
    tween(tok, "#kled", 0.3, ease="back.out(3)", frm={"scale": 1.6, "svgOrigin": "540 1590"}, scale=1)
    tween(tok, "#kh", 0.3, ease="power2.in", x=0, y=0)
    TICKS.append((tok, "ok"))

    # 12. "Die Tür geht auf." the halves slide apart, cold light floods in
    t0, t1 = S(34.6), S(35.75)
    lit = f'<rect x="262" y="432" width="556" height="1048" fill="{COLD}"/><circle cx="540" cy="950" r="700" fill="{COLD}" opacity=".18"/>'
    sid = scene(t0, t1, door.replace('<g id="dl10">', lit + '<g id="dl12">').replace('id="dr10"', 'id="dr12"').replace(f'fill="{RED}"/>', f'fill="{GREEN}"/>')
                + VIGN, cam=(1.0, 1.12))
    tween(S(34.9), "#dl12", 0.7, ease="power2.inOut", x=-270)
    tween(S(34.9), "#dr12", 0.7, ease="power2.inOut", x=270)
    shake(f"#{sid}c", S(34.9), 8)

    # 13. "Du drehst dich um." close, looking back over the shoulder ... "Nichts." the empty corridor
    hp, h = hero_at(540, 2250, 2.4, "fear", mirror=True)
    t0, t1 = S(35.75), S(36.95)
    sid = scene(t0, t1, f'<rect width="{W}" height="{H}" fill="{COLD}"/><circle cx="540" cy="900" r="900" fill="#fff" opacity=".3"/>' + h + VIGN,
                cam=None, bg="#cfe6ff")
    tween(S(35.85), f"#{hp}hd", 0.35, ease="power2.out", rotation=-14, svgOrigin=_o(HP["hd"]))
    look(hp, S(35.9), -46)
    tremble(hp, S(36.3), S(36.9), 2)
    t0, t1 = S(36.95), S(37.75)
    sid = scene(t0, t1, corridor("c13", dark=0.4) + VIGN, cam=(1.0, 1.03))
    flicker(f"#{sid} .clt", t0 + 0.1, [(0, 0.2), (0.06, 0.85)])

    # 14. "Ein letzter Blick in den Spiegel." relief at the open door; you raise the mirror one more time
    hp, h = hero_at(540, 1830, 1.25, "relief", mirror=True)
    t0, t1 = S(37.75), S(39.65)
    bg = (f'<rect width="{W}" height="{H}" fill="#1a1e2a"/><rect x="240" y="0" width="600" height="1600" fill="{COLD}"/>'
          f'<circle cx="540" cy="800" r="800" fill="#fff" opacity=".18"/><rect y="1600" width="1080" height="320" fill="{LAB_FLOOR}"/>'
          f'<path d="M240,1600 L-100,1920 H1180 L840,1600z" fill="{COLD}" opacity=".12"/>')
    sid = scene(t0, t1, bg + h + VIGN, cam=(1.0, 1.06))
    raise_mirror(hp, S(38.3), 0.45)
    look(hp, S(38.5), 30)
    expr(hp, S(39.1), "unsure")

    # 15. "Hinter dir ist Glas." (crack 3) the mirror shows the curved glass of a dome and a reversed 004
    sid, mp = mirror_close(S(39.65), S(41.3), "glass", cracks_before=2, new_crack=True, push=(1.0, 1.25))
    TICKS.append((S(40.3), "beat"))

    # 16. "Du stehst in Kuppel vier." – the truth: you are inside dome 004; the Faceless stands outside
    room = lab_wall(-200, 1300, 1480, seed=44)
    room += f'<g transform="translate(150,620)">{clock_screen(-90, 0, 180, 110, 56)}</g>'
    room += f'<g id="unk" opacity=".0"><g transform="translate(60,1480) scale(0.55)">' \
            f'<path d="M-60,0 L-40,-700 Q0,-860 40,-700 L60,0z" fill="#000"/><circle cx="0" cy="-820" r="70" fill="#000"/></g></g>'
    room += cctv(980, 120, 1.0, flip=True)
    hp, h = hero_at(0, 0, 1.0, "shock", mirror=False)
    inside = f'<g transform="translate(420,1472)">{h}</g>'
    dm = glass_dome("d16", 420, 1480, 620, 1020, content=inside, plate_txt="KUPPEL 004 · BELEGT", plate_col=RED, glow=0.35)
    fp, fw = faceless_at(905, 1560, 0.98)
    t0, t1 = S(41.3), END_SHOT_END
    sid = scene(t0, t1, room + dm + fw + '<rect width="1080" height="1920" fill="#000" opacity=".12"/>' + VIGN,
                cam=(1.18, 1.0), origin="50% 55%", ease="power2.out")
    at(t0, f"#{hp}al", rotation=150, svgOrigin=_o(HP["al"])); at(t0, f"#{hp}ar", rotation=-150, svgOrigin=_o(HP["ar"]))
    tremble(hp, t0 + 0.2, t1 - 0.1, 2)
    loop(t0, t1, "#d16pl", 0.5, {"opacity": 0.35}, {"opacity": 1}, ease="steps(1)")
    at(t0, f"#{fp}ey", opacity=0)
    tween(S(42.5), f"#{fp}ey", 0.15, ease="none", opacity=1)
    tween(S(42.5), f"#{fp}ey .glow", 0.3, ease="power2.out", opacity=0.7)
    tween(S(42.5), f"#{fp}hd", 1.2, ease="sine.inOut", rotation=-10, svgOrigin=_o(C.PIVOT["faceless"]["hd"]))
    flicker("#unk", S(42.9), [(0, 0.16), (0.1, 0), (0.22, 0.12), (0.3, 0)])
    TICKS.append((S(42.5), "boom"))



# ================================================================= HUD, captions, monster file, vote
def hud():
    t0, t1 = S(10.85), S(43.2)
    html = [f'<div id="hud" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3">'
            f'<div class="hl"><span class="r">FACELESS</span> + <span class="o">SPIEGEL</span></div>'
            f'<div class="clk">03<b id="clkc">:</b>17 AM</div>'
            f'<div class="hr" id="hr"><span class="lbl">RISSE</span>']
    for k in range(3):
        html.append(f'<i id="rb{k}"></i>')
    html.append('</div></div>')
    loop(t0, t1, "#clkc", 0.5, {"opacity": 1}, {"opacity": 0.1}, ease="steps(1)")     # the clock never moves on
    for k, tc in enumerate(CRACK_TIMES):
        tt = S(tc)
        at(tt, f"#rb{k}", backgroundColor="#e6f2ff", boxShadow="0 0 10px #9fd8ee")
        tween(tt, "#hr", 0.5, frm={"scale": 1.3, "backgroundColor": "#9fd8ee"}, late=True, scale=1, backgroundColor="rgba(10,10,14,0.88)")
    return "".join(html)


HIGHLIGHT = set("""siebzehn labor kuppel vier leer geräusch schritte atem spiegel hinter gang gangs rennst sicherheitstür
null drei eins sieben tür nichts glas""".split())


def captions():
    story = [w for w in WORDS if STORY_T0 <= w["start"] < STORY_T1]
    sents, cur = [], []
    for w in story:
        cur.append(w)
        if w["text"].endswith((".", "?")) or (w["text"].endswith(":") and len(cur) > 1):
            sents.append(cur); cur = []
    if cur:
        sents.append(cur)
    groups = []
    for sn in sents:
        if len(sn) > 5:
            h = (len(sn) + 1) // 2
            groups += [sn[:h], sn[h:]]
        elif groups and len(sn) <= 2 and len(groups[-1]) <= 2 and sn[0]["fs"] - groups[-1][-1]["fe"] < 0.6 \
                and not groups[-1][-1]["text"].endswith(":"):
            groups[-1] = groups[-1] + sn
        else:
            groups.append(sn)
    html = []
    for gi, g in enumerate(groups):
        start = round(g[0]["fs"] - 0.05, 3)
        nxt = round(groups[gi + 1][0]["fs"] - 0.05, 3) if gi + 1 < len(groups) else S(STORY_T1)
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
            tween(max(start, w["fs"] - 0.02), f"#{cid}w{wi}", 0.16, ease="back.out(3)", frm={"scale": 1.16}, late=True, scale=1)
        html.append(f'<div id="{cid}" class="clip cap" data-start="{start}" data-duration="{round(end - start, 3)}" data-track-index="4"><span>{" ".join(parts)}</span></div>')
        tween(start, f"#{cid} span", 0.14, ease="power2.out", frm={"opacity": 0, "y": 16}, opacity=1, y=0)
    return "".join(html)


def monster_file():
    """the secret file of 004 is typed in over the last shot"""
    t0, t1 = 55.85, END_SHOT_END
    f = C.FILES["faceless"]
    rows = [("MONSTER-AKTE", "#9aa0b0"), (f"ID: {f['id']}", "#e8ebf2"), ("NAME: THE FACELESS", "#e8ebf2"),
            (f"STATUS: {f['status']}", RED), (f"GEFAHRENSTUFE: {f['danger']}", "#e8ebf2"),
            (f"LETZTER STANDORT: {f['last']}", "#e8ebf2"), (f"SCHWÄCHE: {f['weakness']}", "#9fd8ee")]
    o = [f'<g id="mf"><rect x="90" y="1060" width="900" height="560" rx="16" fill="#0b0c10" opacity=".94" stroke="#3a3f4c" stroke-width="5"/>'
         f'<rect x="90" y="1060" width="900" height="64" rx="16" fill="#1c1e27"/>'
         f'<g transform="rotate(-8 820 1160)"><rect x="660" y="1120" width="300" height="80" rx="8" fill="none" stroke="{RED}" stroke-width="7"/>'
         f'<text x="810" y="1178" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="{RED}">GEHEIM</text></g>']
    for j, (txt, col) in enumerate(rows):
        o.append(f'<text id="mfr{j}" x="130" y="{1106 + j * 72 + (16 if j else 0)}" font-family="\'Special Elite\'" font-size="{40 if j else 34}" fill="{col}" opacity="0">{txt}</text>')
    o.append('</g>')
    oid = overlay(t0, t1, svg("".join(o)), z=5)
    tween(t0, "#mf", 0.25, ease="back.out(2)", frm={"opacity": 0, "y": 80}, opacity=1, y=0)
    for j in range(len(rows)):
        tt = t0 + 0.2 + j * 0.17
        at(tt, f"#mfr{j}", opacity=1)
        TICKS.append((tt, "type"))
    TICKS.append((t0 + 0.2 + 3 * 0.17, "stamp"))


VOTE = ["smiler", "antler", "crawler"]


def cta():
    t0 = CTA0
    o = ['<rect width="1080" height="1920" fill="#060609" opacity=".9"/>',
         lab_wall(0, 1080, 1480, seed=50, lamps=False), '<rect width="1080" height="1920" fill="#000" opacity=".72"/>',
         '<g font-family="Montserrat" font-weight="900" text-anchor="middle">'
         '<text id="q1" x="540" y="250" font-size="64" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">WELCHES MONSTER</text>'
         f'<text id="q2" x="540" y="335" font-size="64" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">SOLL ALS <tspan fill="{RED}">NÄCHSTES</tspan></text>'
         f'<text id="q3" x="540" y="432" font-size="84" fill="{RED}" stroke="#000" stroke-width="5" paint-order="stroke">AUSBRECHEN?</text></g>']
    for i, k in enumerate(VOTE):
        cx = 200 + i * 340
        o.append(f'<g id="vt{i}">' + dome(f"vd{i}", k, f"vm{i}", cx, 1100, 270, 480, eyes=True, name=C.MONSTERS[k]["name"], sel=True)
                 + f'<text x="{cx}" y="1230" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" letter-spacing="2" fill="#9aa0b0">ID {C.FILES[k]["id"]}</text></g>')
    o.append('<g id="cta" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             f'<rect x="70" y="1300" width="940" height="140" rx="22" fill="{RED}"/>'
             '<text x="540" y="1366" font-size="46" fill="#fff">SCHREIB ES IN DIE</text>'
             '<text x="540" y="1418" font-size="46" fill="#fff">KOMMENTARE</text>'
             '<path id="ctar" d="M510,1462 h60 l-30,36z" fill="#fff"/></g>'
             '<g id="cta2" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             '<text x="540" y="1580" font-size="40" fill="#e8ebf2" letter-spacing="2">DIE MEHRHEIT ENTSCHEIDET.</text>'
             '<text x="540" y="1690" font-size="30" fill="#9aa0b0" letter-spacing="4">NÄCHSTE FOLGE</text>'
             f'<text x="540" y="1752" font-size="54" fill="{RED}">FOLGE 2: THE MISSING ROOM</text>'
             '<text x="540" y="1806" font-size="26" fill="#5a5e6e" letter-spacing="3">THE LAST NIGHT · 03:17 AM</text></g>')
    oid = overlay(t0, TOTAL, svg("".join(o)), z=5)
    tween(t0, f"#{oid}", 0.35, ease="power2.out", frm={"opacity": 0}, opacity=1)
    for k, n in enumerate(("q1", "q2", "q3")):
        tween(t0 + 0.1 + k * 0.12, f"#{n}", 0.25, ease="back.out(2.2)", frm={"opacity": 0, "scale": 1.5, "svgOrigin": "540 340"}, opacity=1, scale=1)
    for i, k in enumerate(VOTE):
        tween(t0 + 0.5 + i * 0.1, f"#vt{i}", 0.35, ease="back.out(1.8)", frm={"opacity": 0, "y": 80}, opacity=1, y=0)
        monster_life(k, f"vm{i}", t0, TOTAL, seed=30 + i)
        at(t0, f"#vd{i}dm", opacity=0.3)
    tween(t0 + 1.2, "#cta", 0.35, ease="back.out(2)", frm={"opacity": 0, "scale": 0.6, "svgOrigin": "540 1370"}, opacity=1, scale=1)
    tween(t0 + 1.6, "#cta2", 0.35, frm={"opacity": 0, "y": 30}, opacity=1, y=0)
    loop(t0 + 1.6, TOTAL, "#ctar", 0.35, {"y": 0}, {"y": 12})
    t, prev, i = t0 + 1.8, None, 0
    while t < TOTAL - 0.4:                        # the vote highlight wanders over the three domes
        if prev is not None:
            at(t, f"#vd{prev}hl", opacity=0); at(t, f"#vd{prev}dm", opacity=0.3)
        at(t, f"#vd{i}hl", opacity=1); at(t, f"#vd{i}dm", opacity=0)
        TICKS.append((t, "soft"))
        prev, i = i, (i + 1) % 3
        t += 0.6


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
#hud .hl .o{color:#9fd8ee}
#hud .clk{position:absolute;top:214px;left:36px;font-weight:900;font-size:30px;color:#5dff9a;background:rgba(6,20,14,.9);
 border:2px solid #1f5a3a;border-radius:10px;padding:6px 14px;letter-spacing:2px}
#hud .hr{right:36px;border-color:#ff2a2a;color:#fff;transform-origin:100% 50%;display:flex;align-items:center;gap:6px}
#hud .hr .lbl{margin-right:6px}
#hud .hr{border-color:#9fd8ee}
#hud .hr i{display:inline-block;width:18px;height:26px;border-radius:3px;background:#2a2e3a;border:2px solid #9fd8ee}
.cap{z-index:6;display:flex;justify-content:center;align-items:flex-start;padding-top:1480px}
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
    monster_file()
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
