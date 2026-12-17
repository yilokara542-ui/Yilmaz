#!/usr/bin/env python3
"""Generates index.html (HyperFrames composition) for horror video 02: Kuchisake-onna.

All art is inline SVG, all motion is GSAP on one paused root timeline.
Timing comes from the voiceover's word timestamps (assets/words.json).
Run: python3 build.py && npx hyperframes check
"""
import json
import math
import random
from pathlib import Path

import art as A
import film as F

HERE = Path(__file__).parent
W, H = 1080, 1920
VO = 8.0            # voiceover starts after the (extended) roulette intro
VO_FILE = "vo_de_take1.mp3"


def load_words(name):
    out, tag = [], False
    for w in json.load(open(HERE / "assets" / name))["words"]:
        if w.get("type") != "word":
            continue
        t = w["text"]
        if t.startswith("["):
            tag = True
        if not tag:
            out.append(w)
        if t.endswith("]"):
            tag = False
    return out


def sentence_starts(ws):
    """start time of every sentence (a word ending in . or ? but not in an ellipsis)"""
    out, new = [], True
    for w in ws:
        if new:
            out.append(w["start"])
        t = w["text"].rstrip('"“”')
        new = t.endswith((".", "?")) and not t.endswith(("...", "…"))
    return out


words_en = load_words("words_en.json")   # the shots were timed on the English take
words = load_words("words_de.json")      # the film plays the German take
_a, _b = sentence_starts(words_en), sentence_starts(words)
assert len(_a) == len(_b), (len(_a), len(_b))
ANCH = list(zip(_a, _b)) + [(words_en[-1]["end"], words[-1]["end"])]
TOTAL = round(VO + words[-1]["end"] + 1.9, 2)   # hold the last frame ~1.5 s, then black


def v(t):
    """English-take time -> film time on the German take (piecewise linear per sentence)"""
    for (a0, b0), (a1, b1) in zip(ANCH, ANCH[1:]):
        if t <= a1 or (a1, b1) == ANCH[-1]:
            m = b0 + (t - a0) * (b1 - b0) / max(1e-6, a1 - a0)
            return round(m + VO, 3)
    return round(t + VO, 3)


# ----------------------------------------------------------------- palette
INK = "#0d0f14"
SKIN = "#f4f6fb"
HOOD = "#d9a441"
HOOD_D = "#b4842c"
PANTS = "#2b2f3a"
RED = "#ff2a2a"
KO_RED = F.COAT
KO_RED_D = F.COAT_D
LAMP = "#ffd98a"

# ----------------------------------------------------------------- helpers
tl = []        # GSAP statements
scenes = []    # html strings
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def svg(inner, bg=None):
    b = f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ""
    return (f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'xmlns="http://www.w3.org/2000/svg">{b}{inner}</svg>')


def scene(start, end, inner, cam=(1.0, 1.08), origin="50% 45%", pan=(0, 0, 0, 0), bg=INK, shake=False):
    """A full-frame clip with a slowly moving camera (no still frames)."""
    sid = uid("s")
    dur = round(end - start, 3)
    scenes.append(
        f'<div id="{sid}" class="clip scene" data-start="{start}" data-duration="{dur}" '
        f'data-track-index="1"><div class="cam" id="{sid}c" style="transform-origin:{origin}">'
        f'{svg(inner, bg)}</div></div>')
    x0, y0, x1, y1 = pan
    if cam is not None:
        tl.append(f'tl.fromTo("#{sid}c",{{scale:{cam[0]},x:{x0},y:{y0}}},'
                  f'{{scale:{cam[1]},x:{x1},y:{y1},duration:{dur},ease:"sine.inOut"}},{start});')
    _attach(sid, start, end)
    if 'class="gr"' in inner:
        n = max(0, int(dur / 1.3) - 2)
        tween(start, f"#{sid} .gr", 1.3, ease="sine.inOut", frm={"skewX": -4, "transformOrigin": "50% 100%"}, skewX=5,
              yoyo=True, repeat=n, stagger=0.09)
    if shake:
        for i in range(8):
            t = start + i * 0.05
            dx = [14, -12, 10, -8, 6, -4, 2, 0][i]
            tl.append(f'tl.set("#{sid}",{{x:{dx},y:{-dx//2}}},{t:.3f});')
    return sid


def act(sid, start, end):
    """the character is alive in every shot: breathes, sways a little, blinks"""
    dur = end - start
    d = 1.3
    n = int(dur / d) - 1
    if n >= 0:
        tween(start, f"#{sid} .hbody", d, ease="sine.inOut", frm={"scaleY": 1, "transformOrigin": "50% 100%"},
              scaleY=1.014, yoyo=True, repeat=n)
    tween(start, f"#{sid} .hhead", round(dur, 3), ease="sine.inOut", frm={"rotation": -1.6, "y": 0, "transformOrigin": "50% 100%"},
          rotation=1.6, y=-4)
    t = start + 0.45 + (_uid[0] % 3) * 0.3
    while t < end - 0.3:
        at(t, f"#{sid} .heyes", scaleY=0.12, transformOrigin="50% 50%")
        at(t + 0.09, f"#{sid} .heyes", scaleY=1, transformOrigin="50% 50%")
        t += 2.3 + (_uid[0] % 4) * 0.2


def at(t, sel, **props):
    p = ",".join(f"{k}:{json.dumps(v_)}" for k, v_ in props.items())
    tl.append(f'tl.set("{sel}",{{{p}}},{t:.3f});')


def tween(t, sel, dur, ease="power2.out", frm=None, late=False, **props):
    p = ",".join(f"{k}:{json.dumps(v_)}" for k, v_ in props.items())
    if late:
        p += ",immediateRender:false"
    if frm:
        f = ",".join(f"{k}:{json.dumps(v_)}" for k, v_ in frm.items())
        tl.append(f'tl.fromTo("{sel}",{{{f}}},{{{p},duration:{dur},ease:"{ease}"}},{t:.3f});')
    else:
        tl.append(f'tl.to("{sel}",{{{p},duration:{dur},ease:"{ease}"}},{t:.3f});')


def flicker(sel, t0, pattern):
    """pattern: list of (offset, opacity)"""
    for off, op in pattern:
        at(t0 + off, sel, opacity=op)


# ----------------------------------------------------------------- shared defs
DEFS = f'''
<svg width="0" height="0" style="position:absolute"><defs>
 <pattern id="haz" width="36" height="36" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="18" height="36" fill="#f2c230"/><rect x="18" width="18" height="36" fill="#15161a"/></pattern>
 <radialGradient id="lampglow"><stop offset="0" stop-color="{LAMP}" stop-opacity=".95"/>
  <stop offset=".25" stop-color="{LAMP}" stop-opacity=".45"/><stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>
 <linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{LAMP}" stop-opacity=".55"/>
  <stop offset="1" stop-color="{LAMP}" stop-opacity=".05"/></linearGradient>
 <radialGradient id="pool"><stop offset="0" stop-color="{LAMP}" stop-opacity=".55"/><stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>
 <linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070d"/><stop offset="1" stop-color="#151c33"/></linearGradient>
 <linearGradient id="asphalt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10131b"/><stop offset="1" stop-color="#232733"/></linearGradient>
 <radialGradient id="vign" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>
 <radialGradient id="redglow"><stop offset="0" stop-color="#ff2a1a" stop-opacity=".85"/><stop offset=".45" stop-color="#a00c10" stop-opacity=".5"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
 <radialGradient id="torch" cx=".5" cy=".45" r=".5"><stop offset="0" stop-color="#fff6dd" stop-opacity=".55"/><stop offset=".6" stop-color="#fff6dd" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
 <radialGradient id="spot" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d7488"/><stop offset="1" stop-color="#2a3846"/></linearGradient>
 <linearGradient id="floorref" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1f2a"/><stop offset="1" stop-color="#07080b"/></linearGradient>
</defs></svg>'''

VIGN = f'<rect width="{W}" height="{H}" fill="url(#vign)"/>'


# ----------------------------------------------------------------- cutout characters (film.py) + their animation
_PENDING = []      # (pid, kind) drawn but not yet attached to a scene
HERO_WIN = {}      # pid -> (start, end) of its scene
EXPR = {}          # pid -> [(t, name)]
_EXPR_GROUPS = ("e_n", "e_w", "e_c", "b_n", "b_u", "m_n", "m_w", "m_o", "m_s", "sw")
_EXPRS = {
    "neutral": ("e_n", "b_n", "m_n"), "unsure": ("e_n", "b_u", "m_w"), "fear": ("e_n", "b_u", "m_w", "sw"),
    "shock": ("e_w", "b_u", "m_o", "sw"), "closed": ("e_c", "b_n", "m_n"), "relief": ("e_c", "b_n", "m_s"),
}
HP = F.HERO_PIVOT
MP = F.MON_PIVOT


def _o(pt):
    return f"{pt[0]} {pt[1]}"


def hero_at(x, y, s, expr="neutral", sitting=False):
    pid = uid("h")
    _PENDING.append((pid, "hero"))
    EXPR[pid] = [(-1, expr)]
    return pid, f'<g transform="translate({x},{y}) scale({s})">{F.hero(pid, expr, sitting)}</g>'


def mon_at(x, y, s, mask=True, silhouette=False):
    pid = uid("m")
    _PENDING.append((pid, "mon"))
    return pid, f'<g transform="translate({x},{y}) scale({s})">{F.monster(pid, mask, silhouette)}</g>'


def closeup(expr, bg_inner, tint=None):
    """head-and-shoulders of the same rig; returns (pid, svg)"""
    pid, h = hero_at(540, 2290, 2.6, expr)
    t = f'<rect width="{W}" height="{H}" fill="{tint}" opacity=".35"/>' if tint else ""
    return pid, bg_inner + h + t + VIGN


def bg_world(seed, lamp=True):
    """background for close-ups: the night field without bus stop and foreground"""
    p = uid("w")
    svgw, _ = F.world(p, seed=seed, bus_stop=False, lamp=lamp, lamp_x=640, fg_grass=False)
    return p, svgw


def _attach(sid, start, end):
    """give every character drawn for this scene its idle life"""
    while _PENDING:
        pid, kind = _PENDING.pop(0)
        dur = end - start
        if kind == "hero":
            HERO_WIN[pid] = (start, end)
            d = 1.2
            n = max(0, int(dur / d) - 1)
            tween(start, f"#{pid}bd", d, ease="sine.inOut", frm={"scaleY": 1, "svgOrigin": "0 -215"}, scaleY=1.02, yoyo=True, repeat=n)
            tween(start, f"#{pid}hd", round(dur, 3), ease="sine.inOut", frm={"rotation": -1.5, "svgOrigin": _o(HP["hd"])}, rotation=1.5)
        else:
            d = 1.7
            n = max(0, int(dur / d) - 1)
            tween(start, f"#{pid}bd", d, ease="sine.inOut", frm={"scaleY": 1, "svgOrigin": "0 -640"}, scaleY=1.012, yoyo=True, repeat=n)
            tween(start, f"#{pid}al", d * 1.3, ease="sine.inOut", frm={"rotation": 0, "svgOrigin": _o(MP["al"])}, rotation=3, yoyo=True,
                  repeat=max(0, int(dur / (d * 1.3)) - 1))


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
    """blinks for every hero, only while its eyes are open and no expression change is near"""
    for pid, (t0, t1) in HERO_WIN.items():
        t = t0 + 0.7 + (int(pid[1:]) % 3) * 0.35
        while t < t1 - 0.3:
            near = any(abs(tt - t) < 0.3 for tt, _ in EXPR[pid][1:])
            if not near and _expr_at(pid, t) in ("neutral", "unsure", "fear"):
                at(t, f"#{pid}e_n", opacity=0); at(t, f"#{pid}e_c", opacity=1)
                at(t + 0.12, f"#{pid}e_n", opacity=1); at(t + 0.12, f"#{pid}e_c", opacity=0)
            t += 2.6 + (int(pid[1:]) % 4) * 0.3


def look(pid, t, dx, dur=0.12):
    """turn the head: the face slides sideways (cutout style, a little jerky)"""
    tween(t, f"#{pid}fc", dur, ease="steps(2)", x=dx)


def tremble(pid, t0, t1, amp=3):
    t, k = t0, 0
    while t < t1:
        at(t, f"#{pid}", x=amp if k % 2 else -amp)
        t += 0.05; k += 1
    at(t1, f"#{pid}", x=0)


def lean(pid, t, deg, dur=0.6):
    tween(t, f"#{pid}bd", dur, ease="power2.out", rotation=deg, svgOrigin="0 -215")


def walk(pid, t0, t1, dx, step=0.5, run=False):
    """alternating legs, swinging arms, body bob, moving forward; stepped easing = cutout feel"""
    n = max(1, int((t1 - t0) / step))
    a = 26 if run else 16
    rep = n - 1
    tween(t0, f"#{pid}ll", step, ease="steps(4)", frm={"rotation": -a, "svgOrigin": _o(HP["ll"])}, rotation=a, yoyo=True, repeat=rep)
    tween(t0, f"#{pid}lr", step, ease="steps(4)", frm={"rotation": a, "svgOrigin": _o(HP["lr"])}, rotation=-a, yoyo=True, repeat=rep)
    tween(t0, f"#{pid}al", step, ease="steps(4)", frm={"rotation": a * 0.8, "svgOrigin": _o(HP["al"])}, rotation=-a * 0.8, yoyo=True, repeat=rep)
    tween(t0, f"#{pid}ar", step, ease="steps(4)", frm={"rotation": -a * 0.8, "svgOrigin": _o(HP["ar"])}, rotation=a * 0.8, yoyo=True, repeat=rep)
    tween(t0, f"#{pid}", round(t1 - t0, 3), ease="none", frm={"x": 0}, x=dx)


def stop_walk(pid, t):
    for part in ("ll", "lr", "al", "ar"):
        at(t, f"#{pid}{part}", rotation=0)


def mon_walk(pid, t0, t1, dx, step=1.4, ang=24):
    """very slow, extremely long steps; the legs move independently of the body, which sways"""
    n = max(1, int((t1 - t0) / step))
    tween(t0, f"#{pid}ll", step, ease="sine.inOut", frm={"rotation": -ang, "svgOrigin": _o(MP["ll"])}, rotation=ang, yoyo=True, repeat=n - 1)
    tween(t0, f"#{pid}lr", step, ease="sine.inOut", frm={"rotation": ang, "svgOrigin": _o(MP["lr"])}, rotation=-ang, yoyo=True, repeat=n - 1)
    tween(t0, f"#{pid}", round(t1 - t0, 3), ease="none", frm={"x": 0}, x=dx)


def mon_turn(pid, t, deg, dur=1.6):
    """slow head turn / tilt towards the hero"""
    tween(t, f"#{pid}hd", dur, ease="sine.inOut", rotation=deg, svgOrigin=_o(MP["hd"]))


def parallax(p, t0, t1, dx, dy=0):
    """camera dolly: each layer moves at its own speed"""
    for layer, k in (("sky", 0.08), ("far", 0.3), ("mid", 0.65), ("fg", 1.45)):
        tween(t0, f"#{p}{layer}", round(t1 - t0, 3), ease="sine.inOut", frm={"x": 0, "y": 0}, x=round(dx * k), y=round(dy * k))


def wipe(t):
    """a tree trunk passes the camera and hides the cut"""
    wid = uid("wp")
    scenes.append(f'<div id="{wid}" class="clip" style="z-index:4" data-start="{round(t - 0.3, 3)}" data-duration="0.6" data-track-index="2">'
                  f'{svg(F.tree_wipe(wid + "t"))}</div>')
    tween(t - 0.3, f"#{wid}t", 0.6, ease="none", frm={"x": 1150}, x=-1900)


def dip(t, d=0.3):
    """short dark transition around a cut"""
    did = uid("dp")
    scenes.append(f'<div id="{did}" class="clip" style="z-index:4;background:#000;opacity:0" data-start="{round(t - d, 3)}" data-duration="{2*d}" data-track-index="2"></div>')
    tween(t - d, f"#{did}", d, ease="power1.in", frm={"opacity": 0}, opacity=1)
    tween(t, f"#{did}", d, ease="power1.out", late=True, opacity=0)


# ----------------------------------------------------------------- Kuchisake-onna
def ko_body(mask=True, pid=None, silhouette=False):
    """the tall thin woman in the long dark-red coat and wide hat (film.monster), ~720 tall here"""
    return f'<g transform="scale(0.54)">{F.monster(pid or uid("km"), mask, silhouette)}</g>'


def ko_at(x, y, s, mask=True, extra="", pid=None, silhouette=False):
    return f'<g transform="translate({x},{y}) scale({s})" {extra}>{ko_body(mask, pid, silhouette)}</g>'


def ko_face(mask=True, mask_id=None, mouth_id=None, pre="kf"):
    """Big frontal face for the reveal, centred on (540,900).
    ids: {pre}br breathing wrapper, {pre}hd head (pivot 0,380), {pre}ey pupils, {pre}lid eyelids, mouth {pre}m"""
    mouth_id = mouth_id or f"{pre}m"
    f = []
    f.append(f'<g transform="translate(540,900)"><g id="{pre}br">')
    # hair mass
    f.append('<path d="M-360,-260 C-420,200 -380,700 -330,1100 L330,1100 C380,700 420,200 360,-260 C300,-560 -300,-560 -360,-260z" fill="#060609"/>')
    # coat collar
    f.append(f'<path d="M-330,640 L-120,430 L0,560 L120,430 L330,640 L380,1100 L-380,1100z" fill="{KO_RED}" stroke="#2a0507" stroke-width="8"/>')
    f.append(f'<path d="M-120,430 L0,560 L120,430 L60,1100 L-60,1100z" fill="{KO_RED_D}"/>')
    # neck + face
    f.append(f'<g id="{pre}hd">')
    f.append('<rect x="-70" y="300" width="140" height="200" fill="#d6d1c8"/>')
    f.append('<ellipse cx="0" cy="40" rx="250" ry="330" fill="#ebe7df" stroke="#111" stroke-width="10"/>')
    f.append('<path d="M120,-200 C260,-60 250,200 150,330 C230,150 220,-40 120,-200z" fill="#b9b2a6" opacity=".35"/>')
    # bangs
    f.append('<path d="M-262,-30 C-250,-300 -120,-380 0,-380 C120,-380 250,-300 262,-30 L236,-30 L222,-84 L-222,-84 L-236,-30z" fill="#060609"/>')
    f.append('<path d="M-240,-20 C-290,200 -270,420 -250,520 L-200,520 C-220,380 -230,160 -200,0z M240,-20 C290,200 270,420 250,520 L200,520 C220,380 230,160 200,0z" fill="#060609"/>')
    # eyes: dark sockets, tiny pupils
    f.append('<ellipse cx="-95" cy="-10" rx="78" ry="64" fill="#1a1216" opacity=".75"/><ellipse cx="95" cy="-10" rx="78" ry="64" fill="#1a1216" opacity=".75"/>')
    f.append('<ellipse cx="-95" cy="-6" rx="54" ry="42" fill="#030305"/><ellipse cx="95" cy="-6" rx="54" ry="42" fill="#030305"/>')
    f.append(f'<g id="{pre}ey"><circle cx="-95" cy="-6" r="13" fill="#5a0a0e"/><circle cx="95" cy="-6" r="13" fill="#5a0a0e"/>'
             '<circle cx="-88" cy="-10" r="7" fill="#fff"/><circle cx="102" cy="-10" r="7" fill="#fff"/></g>')
    f.append(f'<g id="{pre}lid"><ellipse cx="-95" cy="-6" rx="54" ry="40" fill="#e0dbd2" stroke="#111" stroke-width="6"/>'
             '<ellipse cx="95" cy="-6" rx="54" ry="40" fill="#e0dbd2" stroke="#111" stroke-width="6"/></g>')
    f.append('<path d="M-150,-70 L-50,-56 M150,-70 L50,-56" stroke="#111" stroke-width="10" stroke-linecap="round"/>')
    # slit mouth (always drawn, hidden behind the mask until it slides off)
    mid = f' id="{mouth_id}"' if mouth_id else ""
    f.append(f'<g{mid}>'
             f'<path d="M-236,40 C-150,250 150,250 236,40 C150,190 -150,190 -236,40z" fill="#1a0306" stroke="#111" stroke-width="8"/>'
             f'<path d="M-200,80 C-120,175 120,175 200,80" stroke="#f2efe6" stroke-width="14" stroke-dasharray="18 10" fill="none"/>'
             f'<path d="M-236,40 C-150,250 150,250 236,40" stroke="{KO_RED}" stroke-width="12" fill="none"/>'
             f'<path d="M-236,40 L-262,0 M236,40 L262,0" stroke="{KO_RED}" stroke-width="10" stroke-linecap="round"/>'
             + "".join(f'<path d="M{x},{120 + abs(x)//8 - 30} l-10,-26 M{x},{120 + abs(x)//8 - 30} l10,-26" stroke="#2a0507" stroke-width="5"/>'
                       for x in (-190, -120, 120, 190)) +
             '</g>')
    if mask:
        mk = f' id="{mask_id}"' if mask_id else ""
        f.append(f'<g{mk}>'
                 '<path d="M-250,20 L-300,-10 M250,20 L300,-10" stroke="#f4f4f0" stroke-width="10"/>'
                 '<path d="M-235,30 Q0,-10 235,30 L210,250 Q0,320 -210,250z" fill="#f6f6f2" stroke="#111" stroke-width="9"/>'
                 '<path d="M-200,100 Q0,70 200,100 M-205,160 Q0,130 205,160 M-200,215 Q0,200 200,215" stroke="#cfcfc9" stroke-width="6" fill="none"/>'
                 '</g>')
    # wide dark hat
    f.append(f'<path d="M-250,-250 C-240,-520 240,-520 250,-250z" fill="{F.HAT}" stroke="#000" stroke-width="10"/>'
             f'<path d="M-560,-230 Q0,-330 560,-230 Q0,-150 -560,-230z" fill="{F.HAT}" stroke="#000" stroke-width="10"/>'
             '<path d="M-246,-290 Q0,-320 246,-290" stroke="#3a2a22" stroke-width="22" fill="none"/>')
    f.append('</g></g></g>')
    return "".join(f)


# ----------------------------------------------------------------- environment pieces
VP = (540, 760)          # vanishing point of the road
LIGHT_S = [0.92, 0.58, 0.40, 0.285, 0.205, 0.15]   # depth of light 1 (nearest) .. 6 (farthest)


def lamp_pos(i):
    s = LIGHT_S[i]
    base_x = VP[0] + 560 * s
    base_y = VP[1] + 1150 * s
    return s, base_x, base_y


def road(prefix, lit=(1, 1, 1, 1, 1, 1), woman=None, woman_mask=True):
    """POV down the empty road. Every lamp gets ids prefix-L{i} for on/off animation."""
    rnd = random.Random(7)
    o = [f'<g id="{prefix}sky"><rect x="-200" width="{W+400}" height="{H}" fill="url(#nightsky)"/>']
    for _ in range(55):
        o.append(f'<circle cx="{rnd.uniform(-150, W+150):.0f}" cy="{rnd.uniform(40, VP[1]-200):.0f}" r="{rnd.choice((1.5, 2, 2.5)):.1f}" fill="#e9eefc" opacity="{rnd.uniform(.3,.9):.2f}"/>')
    o.append('<circle cx="860" cy="260" r="46" fill="#e9eefc" opacity=".85"/><circle cx="860" cy="260" r="160" fill="#9fb3ff" opacity=".07"/></g>')
    # distant forest band with a few houses (warm windows)
    o.append(f'<g id="{prefix}far">')
    x = -260
    while x < W + 260:
        h = rnd.uniform(90, 200); w = rnd.uniform(90, 160)
        o.append(F._tree(x, VP[1] + 4, h, w, rnd, "#080b14"))
        x += w * 0.55
    for hx, hw, hh, wl in ((120, 90, 60, (1, 0)), (760, 110, 70, (1, 1)), (960, 80, 52, (0, 1))):
        o.append(F._house(hx, VP[1] + 6, hw, hh, wl))
    o.append('</g>')
    # fields either side, fences receding to the vanishing point
    o.append(f'<g id="{prefix}mid">')
    o.append(f'<rect x="-300" y="{VP[1]}" width="{W+600}" height="{H-VP[1]}" fill="#10201a"/>')
    for side in (-1, 1):
        for k in range(9):
            a = (k / 9) ** 1.8
            px = VP[0] + side * (40 + 1100 * a)
            py = VP[1] + 1150 * a * 0.62
            ph = 10 + 150 * a
            o.append(f'<rect x="{px - 3 - 6*a:.0f}" y="{py - ph:.0f}" width="{6 + 12*a:.0f}" height="{ph:.0f}" fill="#2a241e"/>')
        o.append(f'<path d="M{VP[0] + side*40},{VP[1]-8} L{VP[0] + side*1140},{VP[1] + 713 - 120}" stroke="#5a6478" stroke-width="2" opacity=".6"/>'
                 f'<path d="M{VP[0] + side*40},{VP[1]-4} L{VP[0] + side*1140},{VP[1] + 713 - 60}" stroke="#5a6478" stroke-width="2" opacity=".6"/>')
    for tx, tb, th in ((-60, 1150, 1100), (1120, 1100, 1000), (150, 900, 520)):
        o.append(F._tree(tx, tb, th, th * 0.35, rnd, "#05070b"))
    o.append(f'<path d="M{VP[0]-6},{VP[1]} L{VP[0]+6},{VP[1]} L{W+380},{H} L{-380},{H}z" fill="url(#asphalt)"/>')
    # kerb/sidewalk right
    o.append(f'<path d="M{VP[0]+6},{VP[1]} L{VP[0]+14},{VP[1]} L{W+900},{H} L{W+380},{H}z" fill="#2b303d"/>')
    o.append(f'<path d="M{VP[0]-6},{VP[1]} L{VP[0]-14},{VP[1]} L{-900},{H} L{-380},{H}z" fill="#232733"/>')
    # dashed centre line
    for k in range(14):
        a = (k / 14) ** 1.9; b = ((k + .5) / 14) ** 1.9
        y0 = VP[1] + (H - VP[1]) * a; y1 = VP[1] + (H - VP[1]) * b
        w0 = 2 + 26 * a; w1 = 2 + 26 * b
        o.append(f'<path d="M{540-w0/2},{y0} L{540+w0/2},{y0} L{540+w1/2},{y1} L{540-w1/2},{y1}z" fill="#c9c3a6" opacity=".55"/>')
    # lamps, far to near so near ones overlap
    for i in reversed(range(6)):
        s, bx, by = lamp_pos(i)
        top = by - 980 * s
        arm = bx - 190 * s
        gid = f"{prefix}L{i}"
        o.append(f'<g id="{gid}" opacity="{1 if lit[i] else 0}">'
                 f'<ellipse cx="{arm}" cy="{by}" rx="{360*s}" ry="{90*s}" fill="url(#pool)"/>'
                 f'<path d="M{arm-24*s},{top+16*s} L{arm+24*s},{top+16*s} L{arm+210*s},{by} L{arm-210*s},{by}z" fill="url(#cone)" opacity=".55"/>'
                 f'<circle cx="{arm}" cy="{top+14*s}" r="{150*s}" fill="url(#lampglow)"/></g>')
        o.append(f'<path d="M{bx},{by} L{bx},{top} Q{bx},{top-30*s} {bx-40*s},{top-30*s} L{arm},{top-10*s}" '
                 f'stroke="#2d323e" stroke-width="{max(3,18*s)}" fill="none" stroke-linecap="round"/>')
        o.append(f'<rect x="{arm-34*s}" y="{top-6*s}" width="{68*s}" height="{20*s}" rx="{6*s}" fill="#3a404d"/>')
        if woman == i:
            o.append(f'<g id="{prefix}W">{ko_at(arm, by - 4*s, s * 1.4, woman_mask, pid=prefix + "M")}</g>')
    o.append('</g>')
    o.append(f'<g id="{prefix}fg">' + F._grass(-200, 260, 1960, 140, 300, 6, rnd, "#0c1a12", "#10231a", width=12)
             + F._grass(820, 1280, 1960, 140, 300, 6, rnd, "#0c1a12", "#10231a", width=12) + '</g>')
    o.append(VIGN)
    return "".join(o)


def bus_stop(expr="neutral"):
    o = [f'<rect width="{W}" height="{H}" fill="url(#nightsky)"/>']
    o.append('<circle cx="220" cy="300" r="44" fill="#e9eefc" opacity=".85"/>')
    o.append('<rect y="1180" width="1080" height="740" fill="#11141c"/>')
    o.append('<rect y="1160" width="1080" height="40" fill="#2b303d"/>')
    o.append('<rect y="1560" width="1080" height="360" fill="#161922"/>')
    o.append('<path d="M0,1700 H1080" stroke="#c9c3a6" stroke-width="10" stroke-dasharray="90 70" opacity=".5"/>')
    # streetlight left
    o.append('<path d="M150,1180 V430 Q150,400 190,400 H330" stroke="#2d323e" stroke-width="22" fill="none" stroke-linecap="round"/>')
    o.append('<rect x="296" y="392" width="76" height="22" rx="7" fill="#3a404d"/>')
    o.append('<path d="M310,412 L360,412 L560,1190 L110,1190z" fill="url(#cone)" opacity=".5"/>')
    o.append('<ellipse cx="335" cy="1190" rx="330" ry="60" fill="url(#pool)"/><circle cx="334" cy="410" r="160" fill="url(#lampglow)"/>')
    # shelter
    o.append('<rect x="380" y="640" width="640" height="40" rx="8" fill="#22262f" stroke="#111" stroke-width="6"/>')
    o.append('<rect x="400" y="680" width="600" height="500" fill="url(#glass)" opacity=".35" stroke="#3b4656" stroke-width="10"/>')
    o.append('<path d="M700,680 V1180" stroke="#3b4656" stroke-width="10"/>')
    rnd = random.Random(3)
    for _ in range(14):
        x = rnd.randint(720, 960); y = rnd.randint(740, 900)
        o.append(f'<path d="M{x},{y} l{rnd.randint(-30,30)},{rnd.randint(8,40)}" stroke="#d6e2ec" stroke-width="3" opacity=".55"/>')
    o.append('<rect x="460" y="1010" width="500" height="26" rx="8" fill="#5a4636" stroke="#111" stroke-width="5"/>')
    o.append('<path d="M490,1036 V1180 M930,1036 V1180" stroke="#2d323e" stroke-width="14"/>')
    # stop sign
    o.append('<path d="M1040,1180 V560" stroke="#2d323e" stroke-width="14"/><circle cx="1040" cy="540" r="44" fill="#d6dbe6" stroke="#111" stroke-width="6"/>'
             '<text x="1040" y="556" font-family="Montserrat" font-weight="900" font-size="40" text-anchor="middle" fill="#1a1d26">9</text>')
    o.append(kid_at(660, 1180, 0.62, expr, sitting=True))
    o.append(VIGN)
    return "".join(o)


def stop_sign():
    o = [f'<rect width="{W}" height="{H}" fill="#07090e"/>']
    o.append('<rect x="510" y="0" width="60" height="1920" fill="#22262f"/>')
    o.append('<rect x="190" y="420" width="700" height="980" rx="30" fill="#c9ced8" stroke="#111" stroke-width="10"/>')
    o.append('<circle cx="540" cy="600" r="120" fill="#1d3f8a" stroke="#111" stroke-width="8"/>'
             '<text x="540" y="648" font-family="Montserrat" font-weight="900" font-size="130" text-anchor="middle" fill="#fff">9</text>')
    o.append('<text x="540" y="800" font-family="Montserrat" font-weight="900" font-size="56" text-anchor="middle" fill="#1a1d26">LINIE 9</text>')
    rows = [("22:40", "#1a1d26"), ("23:10", "#1a1d26"), ("23:40", "#1a1d26"), ("LETZTER BUS", RED)]
    for k, (t, c) in enumerate(rows):
        y = 930 + k * 100
        o.append(f'<rect x="260" y="{y-62}" width="560" height="80" rx="10" fill="#e4e7ee"/>')
        o.append(f'<text x="540" y="{y}" font-family="Montserrat" font-weight="800" font-size="52" text-anchor="middle" fill="{c}">{t}</text>')
    o.append(f'<path d="M290,1190 L790,1290 M790,1190 L290,1290" stroke="{RED}" stroke-width="12" stroke-linecap="round" opacity=".9"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#torch)"/>' + VIGN)
    return "".join(o)


def phone(prefix, pct="2%", time="23:58"):
    o = [f'<rect width="{W}" height="{H}" fill="#05060a"/>']
    o.append('<rect x="250" y="360" width="600" height="1220" rx="80" fill="#14161c" stroke="#2b2e36" stroke-width="10"/>')
    o.append(f'<g id="{prefix}scr"><rect x="280" y="392" width="540" height="1156" rx="58" fill="#1d4fd6"/>'
             '<rect x="280" y="392" width="540" height="1156" rx="58" fill="#0a1a55" opacity=".45"/>'
             f'<text x="550" y="720" font-family="Montserrat" font-weight="800" font-size="150" text-anchor="middle" fill="#fff">{time}</text>'
             '<text x="550" y="790" font-family="Montserrat" font-weight="800" font-size="34" text-anchor="middle" fill="#dfe6ff">Donnerstag, 17. Dezember</text>'
             f'<g id="{prefix}bat"><rect x="690" y="430" width="70" height="34" rx="8" fill="none" stroke="{RED}" stroke-width="5"/>'
             f'<rect x="760" y="440" width="7" height="14" fill="{RED}"/><rect x="696" y="436" width="8" height="22" fill="{RED}"/>'
             f'<text x="672" y="460" font-family="Montserrat" font-weight="900" font-size="30" text-anchor="end" fill="{RED}">{pct}</text></g>'
             '<text x="550" y="1460" font-family="Montserrat" font-weight="800" font-size="28" text-anchor="middle" fill="#dfe6ff" opacity=".7">Kein Netz</text></g>')
    # hand
    o.append('<path d="M180,1900 C170,1500 220,1300 290,1250 L330,1600 C360,1700 420,1760 520,1780 L640,1920z" fill="#1b1e27"/>')
    o.append('<path d="M850,1100 C930,1110 960,1180 930,1240 C900,1300 860,1300 840,1280z M850,1300 C930,1310 950,1380 920,1430 L850,1440z" fill="#1b1e27"/>')
    o.append(VIGN)
    return "".join(o)


def scratch_lines(rnd, x0, y0, w, h, n, width=4, op=.6):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x0 + w); y = rnd.uniform(y0, y0 + h)
        out.append(f'<path d="M{x:.0f},{y:.0f} l{rnd.uniform(-160,160):.0f},{rnd.uniform(-40,40):.0f}" '
                   f'stroke="#e6eef5" stroke-width="{width}" opacity="{op}" stroke-linecap="round"/>')
    return "".join(out)


def glass(prefix, reveal=False):
    rnd = random.Random(11)
    o = [f'<rect width="{W}" height="{H}" fill="#0c1118"/>']
    o.append('<rect x="60" y="120" width="960" height="1680" fill="url(#glass)" stroke="#3b4656" stroke-width="18"/>')
    o.append(scratch_lines(rnd, 80, 140, 920, 1640, 60, 2, .25))
    o.append(f'<g id="{prefix}t1" font-family="Special Elite" font-size="90" fill="#eef4f8" text-anchor="middle" opacity=".92">'
             '<text x="540" y="560">WENN SIE FRAGT,</text></g>')
    o.append(f'<g id="{prefix}t2" font-family="Special Elite" font-size="90" fill="#eef4f8" text-anchor="middle" opacity=".92">'
             '<text x="540" y="700">SAG NICHT NEIN</text></g>')
    # scraped area
    o.append(f'<g id="{prefix}scr">' + scratch_lines(random.Random(5), 140, 860, 800, 420, 140, 9, .55) + '</g>')
    if reveal:
        o.append(f'<g id="{prefix}r1" font-family="Special Elite" font-size="110" fill="#ffffff" text-anchor="middle" opacity="0">'
                 '<text x="540" y="1010">SAG AUCH</text></g>')
        o.append(f'<g id="{prefix}r2" font-family="Special Elite" font-size="124" fill="{RED}" text-anchor="middle" opacity="0">'
                 '<text x="540" y="1170">NICHT JA</text></g>')
    o.append(f'<ellipse id="{prefix}torch" cx="540" cy="640" rx="620" ry="620" fill="url(#torch)"/>')
    o.append(VIGN)
    return "".join(o)


def heels(prefix):
    o = [f'<rect width="{W}" height="{H}" fill="#07080c"/>']
    o.append('<rect y="1100" width="1080" height="820" fill="#151821"/>')
    o.append('<ellipse cx="540" cy="1480" rx="620" ry="260" fill="url(#pool)" opacity=".9"/>')
    rnd = random.Random(2)
    for _ in range(70):
        o.append(f'<circle cx="{rnd.randint(0,1080)}" cy="{rnd.randint(1120,1900)}" r="{rnd.randint(2,5)}" fill="#2a2f3c"/>')
    # coat hem
    o.append(f'<path d="M180,0 L900,0 L960,520 Q540,600 120,520z" fill="{KO_RED}" stroke="#2a0507" stroke-width="8"/>')
    o.append(f'<path d="M540,0 V560" stroke="{KO_RED_D}" stroke-width="10"/>')
    for k, (x, gid) in enumerate(((410, "a"), (670, "b"))):
        o.append(f'<g id="{prefix}{gid}"><rect x="{x-17}" y="540" width="34" height="820" fill="#0b0b0e"/>'
                 f'<path d="M{x-46},1350 L{x+40},1350 L{x+150},1420 Q{x+170},1450 {x+140},1460 L{x-20},1460 L{x-30},1420 L{x-46},1560 L{x-62},1560z" '
                 f'fill="{KO_RED}" stroke="#2a0507" stroke-width="6"/></g>')
    o.append(VIGN)
    return "".join(o)


def hand_on_shoulder(prefix):
    o = [f'<rect width="{W}" height="{H}" fill="#06070b"/>']
    o.append(F.hero_back(prefix + 'b'))
    # the hand
    fingers = ""
    for k, (dx, ln) in enumerate(((0, 300), (60, 340), (120, 330), (180, 280))):
        fingers += (f'<path d="M{760+dx},960 C{770+dx},{960+ln*0.5} {780+dx},{960+ln*0.8} {790+dx},{960+ln}" stroke="#e8e4dc" stroke-width="44" stroke-linecap="round" fill="none"/>'
                    f'<path d="M{790+dx},{960+ln} l0,26" stroke="{KO_RED}" stroke-width="30" stroke-linecap="round"/>')
    o.append(f'<g id="{prefix}h"><path d="M760,600 C800,760 980,800 1100,760 L1180,600z" fill="{KO_RED}" stroke="#2a0507" stroke-width="8"/>'
             f'<path d="M740,820 C760,940 960,1000 1000,960 L1060,760 C980,700 820,720 740,820z" fill="#e8e4dc" stroke="#111" stroke-width="8"/>'
             f'{fingers}</g>')
    o.append(VIGN)
    return "".join(o)


def dark_eyes(prefix):
    return (f'<rect width="{W}" height="{H}" fill="#020204"/>'
            f'<g id="{prefix}e" opacity=".9"><ellipse cx="490" cy="880" rx="12" ry="18" fill="#cfd6ea"/>'
            f'<ellipse cx="590" cy="880" rx="12" ry="18" fill="#cfd6ea"/></g>')


def red_bg():
    return (f'<rect width="{W}" height="{H}" fill="#050306"/>'
            f'<circle cx="540" cy="900" r="900" fill="url(#redglow)"/>')


# ----------------------------------------------------------------- roulette intro
def creature(kind):
    return {"orlok": A.orlok, "clown": A.clown, "nonne": A.nun, "oma": A.granny_type,
            "krampus": A.krampus, "hachi": A.hachi, "empty": A.empty,
            "ko": lambda: ko_body(True)}[kind]()


_C = {
    "orlok": ("orlok", "DER BLUTGRAF", "GEFAHR: EXTREM", RED),
    "clown": ("clown", "GRINSEFRATZE", "GEFAHR: HOCH", "#9a5cff"),
    "nonne": ("nonne", "SCHWESTER QUAL", "GEFAHR: EXTREM", RED),
    "oma": ("oma", "OMA KNOCHENBRECH", "GEFAHR: SCHWER", "#ff7a1a"),
    "krampus": ("krampus", "DER KETTENBOCK", "GEFAHR: HOCH", "#9a5cff"),
    "hachi": ("hachi", "DIE LANGE FRAU", "GEFAHR: EXTREM", RED),
    "empty": ("empty", "LEER", "NUR EIN TRAUM", "#f2c230"),
    "ko": ("ko", "DIE SCHLITZFRAU", "GEFAHR: EXTREM", RED),
}
STRIP = ("orlok", "clown", "nonne", "oma", "krampus", "hachi", "clown", "nonne", "empty", "ko", "oma", "orlok")
CAPSULES = [_C[k] for k in STRIP]
CAP_W = 420           # spacing between capsule centres
CAP_EMPTY = 8         # the wheel nearly stops here ("just a dream")
CAP_TARGET = 9        # Kuchisake-onna
_SCALE = {"hachi": 0.9, "krampus": 0.82, "clown": 0.95, "oma": 1.0, "empty": 1.0}


def capsule(i, kind, label, threat, col):
    cx = i * CAP_W + 210
    o = [f'<g id="cap{i}">']
    o.append(f'<rect x="{cx-170}" y="560" width="340" height="900" fill="#1c2029" stroke="#0a0b0f" stroke-width="8"/>')
    o.append(f'<rect x="{cx-150}" y="660" width="300" height="720" fill="#272c37"/>')
    o.append(f'<rect x="{cx-150}" y="660" width="300" height="720" fill="{col}" opacity=".07"/>')
    o.append(f'<rect x="{cx-170}" y="560" width="22" height="900" fill="url(#haz)"/><rect x="{cx+148}" y="560" width="22" height="900" fill="url(#haz)"/>')
    o.append(f'<rect x="{cx-120}" y="600" width="240" height="44" rx="6" fill="#0d0f14" stroke="#3b404c" stroke-width="3"/>')
    o.append(f'<text x="{cx}" y="632" font-family="Montserrat" font-weight="900" font-size="{24 if len(label) < 12 else 18}" text-anchor="middle" fill="{"#7cf2a4" if kind=="empty" else "#c8ccd6"}">{label}</text>')
    o.append(f'<path d="M{cx-150},660 L{cx+150},660 L{cx+150},1380 L{cx-150},1380z" fill="url(#spot)" opacity=".5"/>')
    o.append(f'<ellipse cx="{cx}" cy="1345" rx="130" ry="22" fill="#000" opacity=".45"/>')
    o.append(f'<g transform="translate({cx},1340) scale({_SCALE.get(kind, 0.95)})"><g id="lunge{i}"><g id="bob{i}">{creature(kind)}</g></g></g>')
    o.append(f'<rect id="cl{i}" x="{cx-150}" y="660" width="300" height="720" fill="#000" opacity="0"/>')
    # glass front with a highlight
    o.append(f'<path d="M{cx-150},660 L{cx-60},660 L{cx-150},900z" fill="#fff" opacity=".06"/>')
    o.append(f'<rect x="{cx-180}" y="1380" width="360" height="90" rx="8" fill="#14171e" stroke="#0a0b0f" stroke-width="6"/>')
    o.append(f'<rect x="{cx-130}" y="1404" width="260" height="42" rx="6" fill="#0b0c10" stroke="{col}" stroke-width="4"/>')
    o.append(f'<text x="{cx}" y="1435" font-family="Montserrat" font-weight="900" font-size="22" text-anchor="middle" fill="{col}">{threat}</text>')
    o.append(f'<rect x="{cx-150}" y="1470" width="300" height="160" fill="{col}" opacity=".10"/>')
    o.append(f'<circle cx="{cx}" cy="540" r="10" fill="{"#7cf2a4" if kind=="empty" else RED}"/>')
    o.append('</g>')
    return "".join(o)


def _ease(name, p):
    if name == "sine.in":
        return 1 - math.cos(p * math.pi / 2)
    if name == "power3.out":
        return 1 - (1 - p) ** 3
    if name == "sine.inOut":
        return -(math.cos(math.pi * p) - 1) / 2
    if name == "back.out(1.6)":
        s = 1.6
        return 1 + (s + 1) * (p - 1) ** 3 + s * (p - 1) ** 2
    return p


def head_motion(sel, pivot, t0, t1, rng, amp=18):
    """creepy head motion: slow tilts broken up by jerky twitches (deterministic, non-overlapping)"""
    o = f"{pivot[0]} {pivot[1]}"
    t, ang = t0, 0.0
    at(0, sel, rotation=0, svgOrigin=o)
    while t < t1 - 0.4:
        new = rng.uniform(-amp, amp)
        if rng.random() < 0.45:
            d = rng.uniform(0.6, 1.3)
            d = min(d, t1 - t)
            tween(t, sel, round(d, 3), ease="sine.inOut", rotation=round(new, 1), svgOrigin=o)
        else:
            j = [new + rng.uniform(-14, 14) for _ in range(2)]
            for k, a in enumerate(j + [new]):
                at(t + k * 0.045, sel, rotation=round(a, 1), svgOrigin=o)
            d = 0.14
        t += d + rng.uniform(0.15, 0.55)
        ang = new


def beacon(bid, x, y):
    beam = f'<path d="M{x},{y} L{x+340},{y-90} L{x+340},{y+90}z" fill="{RED}" opacity=".28"/>'
    return (f'<g id="{bid}o" opacity="0"><g id="{bid}">{beam}</g>'
            f'<circle cx="{x}" cy="{y}" r="60" fill="{RED}" opacity=".25"/>'
            f'<path d="M{x-26},{y+18} a26,30 0 0 1 52,0z" fill="{RED}" stroke="#300" stroke-width="4"/>'
            f'<rect x="{x-34}" y="{y+16}" width="68" height="14" rx="4" fill="#2a2d36"/></g>')


def intro():
    strip_w = len(CAPSULES) * CAP_W
    caps = "".join(capsule(i, *c) for i, c in enumerate(CAPSULES))
    hall = (f'<rect width="{W}" height="{H}" fill="#0b0d13"/>'
            '<rect y="0" width="1080" height="520" fill="#10131b"/>'
            '<rect y="480" width="1080" height="40" fill="url(#haz)" opacity=".85"/>'
            '<rect y="1470" width="1080" height="450" fill="url(#floorref)"/>')
    for k in range(6):
        hall += (f'<g id="il{k}" opacity="0"><rect x="{k*200+40}" y="380" width="120" height="16" rx="6" fill="#e6ecf8"/>'
                 f'<ellipse cx="{k*200+100}" cy="400" rx="120" ry="40" fill="#c9d2e6" opacity=".18"/></g>')
    blur = ('<filter id="mblur" filterUnits="userSpaceOnUse" x="-400" y="0" width="6200" height="1920">'
            '<feGaussianBlur id="mbd" stdDeviation="0 0"/></filter>')
    strip = f'<defs>{blur}</defs><g id="strip" filter="url(#mblur)">{caps}</g>'
    refl = f'<g transform="translate(0,2940) scale(1,-1)" opacity=".12"><use href="#strip"/></g>'
    hd = '<rect id="ihd" width="1080" height="1920" fill="#000" opacity=".92"/>'
    title = ('<g id="ititle" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             '<text x="540" y="170" font-size="94" fill="#fff" stroke="#000" stroke-width="5" paint-order="stroke">GRUSEL <tspan fill="#ff2a2a">ZIEHUNG</tspan></text>'
             '<text x="540" y="232" font-size="34" fill="#c8ccd6" letter-spacing="5">WER HOLT DICH HEUTE NACHT?</text></g>')
    # LED board shows the name that is currently under the pointer
    names = sorted({c[1] for c in CAPSULES})
    led = ['<g id="iled" opacity="0"><rect x="250" y="262" width="580" height="74" rx="10" fill="#050608" stroke="#3a3f4c" stroke-width="4"/>']
    for n in names:
        nid = "led_" + "".join(ch for ch in n if ch.isalnum())
        colr = "#7cf2a4" if n == "LEER" else ("#ff4a3a" if n == "DIE SCHLITZFRAU" else "#ffb020")
        led.append(f'<text id="{nid}" opacity="0" x="540" y="{314 if len(n) <= 12 else 311}" font-family="Montserrat" font-weight="900" font-size="{40 if len(n) <= 12 else 33}" '
                   f'letter-spacing="4" text-anchor="middle" fill="{colr}">{n}</text>')
    led.append('<rect x="254" y="266" width="572" height="66" rx="8" fill="url(#ledscan)" opacity=".5"/></g>')
    led = "".join(led)
    led_defs = ('<defs><pattern id="ledscan" width="6" height="6" patternUnits="userSpaceOnUse">'
                '<rect width="6" height="3" fill="#000"/></pattern></defs>')
    beacons = beacon("ib1", 60, 500) + beacon("ib2", 1020, 500)
    dim = '<rect id="idim" width="1080" height="1920" fill="#000" opacity="0"/>'
    spot = (f'<g id="ispot" opacity="0"><path d="M470,0 L610,0 L760,1480 L320,1480z" fill="#fff" opacity=".18"/>'
            f'<ellipse cx="540" cy="1480" rx="260" ry="50" fill="#fff" opacity=".25"/></g>')
    dream = ('<g id="idream" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             '<text x="540" y="1640" font-size="78" fill="#7cf2a4" stroke="#000" stroke-width="5" paint-order="stroke">NUR EIN TRAUM?</text></g>')
    green = '<rect id="igreen" width="1080" height="1920" fill="#7cf2a4" opacity="0"/>'
    redf = f'<rect id="ired" width="1080" height="1920" fill="{RED}" opacity="0"/>'
    white = '<rect id="iwhite" width="1080" height="1920" fill="#fff" opacity="0"/>'
    pointer = f'<path id="iptr" d="M540,1488 l-26,40 h52z" fill="{RED}" stroke="#000" stroke-width="4"/>'
    inner = (led_defs + hall + f'<g id="stripwrap">{strip}{refl}</g>' + dim + spot + beacons + green + redf + hd
             + VIGN + led + title + pointer + dream + white)
    sid = scene(0, VO, inner, cam=None, bg="#0b0d13")

    def xo(i):
        return 540 - (i * CAP_W + 210)

    # --- 0-0.6 s: hall lights clunk on one by one, title slams in
    for k in range(6):
        at(0.06 + k * 0.08, f"#il{k}", opacity=1)
        at(0.06 + k * 0.08, "#ihd", opacity=round(0.92 - 0.15 * (k + 1), 2))
    at(0.6, "#ihd", opacity=0)
    tween(0.35, "#ititle", 0.28, ease="back.out(2.2)", frm={"opacity": 0, "scale": 2.4, "svgOrigin": "540 190"}, opacity=1, scale=1)
    for k, dx in enumerate((18, -14, 10, -6, 3, 0)):
        at(0.63 + k * 0.04, f"#{sid}", x=dx, y=-dx // 2)
    tween(0.7, "#iled", 0.2, ease="none", frm={"opacity": 0}, opacity=1)

    # --- strip motion (same segments are evaluated below to drive the LED board)
    segs = [(0.0, 1.2, xo(0) + 40, xo(0) - 140, "sine.in"),
            (1.2, 5.0, xo(0) - 140, xo(CAP_EMPTY) + 60, "power3.out"),
            (5.0, 5.6, xo(CAP_EMPTY) + 60, xo(CAP_EMPTY) - 40, "sine.inOut"),
            (5.6, 6.2, xo(CAP_EMPTY) - 40, xo(CAP_TARGET), "back.out(1.6)")]
    at(0, "#stripwrap", x=segs[0][2])
    for t0, t1, a, b, e in segs:
        tween(t0, "#stripwrap", round(t1 - t0, 3), ease=e, x=b)

    # horizontal motion blur follows the speed
    tween(1.0, "#mbd", 0.5, ease="power1.in", frm={"attr": {"stdDeviation": "0 0"}}, attr={"stdDeviation": "38 0"})
    tween(2.0, "#mbd", 2.4, ease="power2.in", late=True, attr={"stdDeviation": "0 0"})

    # LED board + pointer tick at every capsule crossing
    def centred(t):
        for t0, t1, a, b, e in segs:
            if t <= t1:
                p = (t - t0) / (t1 - t0)
                x = a + (b - a) * _ease(e, max(0.0, min(1.0, p)))
                return max(0, min(len(CAPSULES) - 1, round((540 - x - 210) / CAP_W)))
        return CAP_TARGET
    cur, last_tick = None, -1
    for f in range(int(0.7 * 60), int(6.2 * 60) + 1):
        t = f / 60
        i = centred(t)
        if i != cur:
            nid = "#led_" + "".join(ch for ch in CAPSULES[i][1] if ch.isalnum())
            if cur is not None:
                oid = "#led_" + "".join(ch for ch in CAPSULES[cur][1] if ch.isalnum())
                if oid != nid:
                    at(t, oid, opacity=0)
            at(t, nid, opacity=1)
            if t - last_tick > 0.07:
                at(t, "#iptr", rotation=-16, svgOrigin="540 1488")
                at(t + 0.06, "#iptr", rotation=0, svgOrigin="540 1488")
                last_tick = t
            cur = i

    # life in the capsules: breathing, broken-doll head twitches, claws, tongue, flickering cell lights
    for i, c in enumerate(CAPSULES):
        kind = c[0]
        if kind == "empty":
            continue
        rng = random.Random(100 + i)
        t0, d = 0.05 * (i % 5), 0.45 + 0.05 * (i % 3)
        rep_n = int((VO - 0.4 - t0) / d) // 2 * 2 - 1
        if kind == "nonne":      # she floats
            tween(t0, f"#bob{i}", 0.9, ease="sine.inOut", frm={"y": 0}, y=-26, yoyo=True, repeat=int((VO - 0.4 - t0) / 0.9) // 2 * 2 - 1)
        else:
            tween(t0, f"#bob{i}", d, ease="sine.inOut", frm={"scaleY": 1, "transformOrigin": "50% 100%"},
                  scaleY=1.035, yoyo=True, repeat=rep_n)
        hp, fp = A.PIVOT[kind]
        head_motion(f"#cap{i} .hd", hp, 0.2 + rng.random() * 0.4, 6.15 if i == CAP_TARGET else VO - 0.5, rng,
                    amp=34 if kind in ("clown", "oma") else 18)
        if fp:
            fx = f"#cap{i} .fx"
            if kind == "orlok":   # claws flex
                tween(t0, fx, 0.32, ease="power2.inOut", frm={"scaleY": 1, "svgOrigin": f"{fp[0]} {fp[1]}"}, scaleY=1.12,
                      yoyo=True, repeat=int((VO - 0.5) / 0.32) // 2 * 2 - 1)
            if kind == "oma":     # rolling pin raised, ready to strike
                tween(t0 + 0.3, fx, 0.7, ease="power3.inOut", frm={"rotation": 0, "svgOrigin": f"{fp[0]} {fp[1]}"}, rotation=-28,
                      yoyo=True, repeat=int((VO - 1.0) / 0.7) // 2 * 2 - 1)
            if kind == "krampus": # tongue lashes
                tween(t0, fx, 0.18, ease="sine.inOut", frm={"scaleY": 1, "skewX": 0, "svgOrigin": f"{fp[0]} {fp[1]}"}, scaleY=1.35, skewX=14,
                      yoyo=True, repeat=int((VO - 0.5) / 0.18) // 2 * 2 - 1)
        for _ in range(3):
            tf = 0.8 + rng.random() * 5.0
            flicker(f"#cl{i}", tf, [(0, .75), (.05, 0), (.1, .55), (.17, 0)])
    tween(0, f"#{sid} .glow", 0.25, ease="sine.inOut", frm={"opacity": 1}, opacity=0.25, yoyo=True, repeat=23)

    # rotating red alarm beacons once the wheel spins
    tween(1.2, "#ib1o", 0.15, ease="none", frm={"opacity": 0}, opacity=1)
    tween(1.2, "#ib2o", 0.15, ease="none", frm={"opacity": 0}, opacity=1)
    tween(1.2, "#ib1", 6.8, ease="none", frm={"rotation": 0, "svgOrigin": "60 500"}, rotation=360 * 9)
    tween(1.2, "#ib2", 6.8, ease="none", frm={"rotation": 180, "svgOrigin": "1020 500"}, rotation=180 - 360 * 9)

    # --- 5.0-5.6 s: fake-out on "LEER" (green flash), then glitch and one more click
    flicker("#igreen", 5.0, [(0, 0.28), (0.08, 0.05), (0.14, 0.18), (0.24, 0)])
    tween(5.05, "#idream", 0.22, ease="back.out(2)", frm={"opacity": 0, "scale": 1.5, "svgOrigin": "540 1620"}, opacity=1, scale=1)
    flicker("#ired", 5.5, [(0, 0.4), (0.04, 0), (0.08, 0.35), (0.12, 0.05), (0.18, 0.3), (0.24, 0)])
    for k, dx in enumerate((-26, 22, -14, 30, -8, 0)):
        at(5.5 + k * 0.04, "#idream", x=dx, opacity=0 if k >= 3 else 1)
        at(5.5 + k * 0.04, "#stripwrap", y=[0, 8, -6, 4, -2, 0][k])

    # --- 6.25 s: boom: white flash, spotlight slam, shake, the creature lunges, name slams in
    flicker("#iwhite", 6.25, [(0, 0.85), (0.05, 0.5), (0.1, 0.2), (0.16, 0)])
    at(6.25, "#idim", opacity=0.5)
    at(6.25, "#ispot", opacity=1)
    flicker("#ispot", 6.25, [(0.05, 0.2), (0.1, 1), (0.16, 0.5), (0.2, 1)])
    at(6.25, "#ib1o", opacity=0)
    at(6.25, "#ib2o", opacity=0)
    for k, dx in enumerate((24, -20, 16, -12, 8, -4, 2, 0)):
        at(6.27 + k * 0.035, f"#{sid}", x=dx, y=-dx // 2)
    hsel = f"#cap{CAP_TARGET} .hd"
    hp = A.PIVOT["ko"][0]
    for k, r in enumerate((-16, 12, -6, 8)):
        at(6.25 + k * 0.05, hsel, rotation=r, svgOrigin=f"{hp[0]} {hp[1]}")
    tween(6.5, hsel, 1.3, ease="sine.inOut", rotation=14)
    tween(6.25, f"#lunge{CAP_TARGET}", 0.35, ease="back.out(3)", frm={"scale": 1, "transformOrigin": "50% 100%"}, scale=1.12)
    tween(6.25, f"#{sid}c", 1.5, ease="power2.inOut", frm={"scale": 1, "y": 0}, scale=1.32, y=-120)
    scenes.append(f'<div id="inamec" class="clip" data-start="6.45" data-duration="{VO - 6.45}" data-track-index="2">{svg(name_svg())}</div>')
    tween(6.5, "#iname", 0.22, ease="back.out(2.5)", frm={"opacity": 0, "scale": 1.7, "svgOrigin": "540 1700"}, opacity=1, scale=1)
    for k, dx in enumerate((14, -10, 6, -3, 0)):
        at(6.72 + k * 0.035, "#inamec", x=dx)
    tween(VO - 0.35, "#inamec", 0.35, ease="none", opacity=0)
    tween(VO - 0.35, f"#{sid}", 0.35, ease="none", opacity=0)
    return sid


def name_svg():
    return ('<g id="iname" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text x="540" y="1690" font-size="92" fill="{RED}" stroke="#000" stroke-width="4" paint-order="stroke">DIE SCHLITZFRAU</text>'
            '<text x="540" y="1756" font-size="34" fill="#fff" letter-spacing="2" stroke="#000" stroke-width="3" paint-order="stroke">KUCHISAKE-ONNA · SIE FRAGT NUR EINMAL</text></g>')


# ----------------------------------------------------------------- HUD + captions
def hud():
    vals = [(v(4.0), "6/6"), (v(25.84), "5/6"), (v(37.64), "4/6"), (v(47.32), "3/6"),
            (v(52.52), "2/6"), (v(53.28), "1/6"), (v(54.2), "0/6")]
    html = [f'<div id="hud" class="clip" data-start="{v(4.0)}" data-duration="{round(TOTAL - v(4.0) - 0.4, 3)}" data-track-index="3">'
            '<div class="hl">LINIE 9 · <span id="clkA">23:58</span><span id="clkB" style="display:none">23:59</span></div><div class="hr" id="hr">LICHTER ']
    for k, (t, val) in enumerate(vals):
        html.append(f'<span class="hv" id="hv{k}">{val}</span>')
    html.append('</div><div class="rec"><span class="dot"></span>REC</div></div>')
    for k, (t, val) in enumerate(vals):
        at(t, f"#hv{k}", display="inline")
        if k + 1 < len(vals):
            at(vals[k + 1][0], f"#hv{k}", display="none")
        if k:
            tween(t, "#hr", 0.5, frm={"scale": 1.35, "backgroundColor": "#ff2a2a"}, late=k > 1, scale=1, backgroundColor="rgba(16,18,24,0.88)")
    at(v(49.9), "#clkA", display="none"); at(v(49.9), "#clkB", display="inline")
    return "".join(html)


HIGHLIGHT = set("""bushaltestelle leer laternen mitternacht prozent bus auto glas geritzt nein weggekratzt letzte
flackert aus fünf schritte langsam absätze klack vier dritten frau roter maske bewegt blinzelst drei zweiten
handy zwei eins dunkelheit hören atmest weg kalte schulter nah rutscht lächeln ohren lesen ja hübsch""".split())


def captions():
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        txt = w["text"]
        end_sentence = txt.endswith((".", "?", ",", '."', '?"', "...", ',"'))
        nchar = sum(len(x["text"]) for x in cur)
        if end_sentence or len(cur) >= 3 or nchar >= 15:
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    html = []
    for gi, g in enumerate(groups):
        # words carry German-take times: film time = VO + t (v() is only for English-take times)
        start = round(VO + g[0]["start"] - 0.04, 3)
        nxt = round(VO + groups[gi + 1][0]["start"] - 0.04, 3) if gi + 1 < len(groups) else TOTAL - 0.5
        end = min(nxt, round(VO + g[-1]["end"] + 0.45, 3))
        if gi + 1 == len(groups):
            end = TOTAL - 0.5
        red_done = False
        parts = []
        cid = f"cap_{gi}"
        for wi, w in enumerate(g):
            t = w["text"].upper().replace('"', "")
            key = w["text"].lower().replace("...", "").strip('".,?!:\u201c\u201d\u2026')
            cls = ""
            if (not red_done) and key in HIGHLIGHT:
                cls = ' class="r"'; red_done = True
            parts.append(f'<b id="{cid}w{wi}"{cls}>{t}</b>')
            # each word pops in exactly when it is spoken
            wt = max(start, round(VO + w["start"] - 0.03, 3))
            tween(wt, f"#{cid}w{wi}", 0.1, frm={"scale": 0.7, "opacity": 0}, scale=1, opacity=1)
        text = " ".join(parts)
        html.append(f'<div id="{cid}" class="clip cap" data-start="{start}" data-duration="{round(end-start,3)}" data-track-index="4"><span>{text}</span></div>')
    return "".join(html)


# ----------------------------------------------------------------- the story, shot by shot
def blink_in(sid, t, dur=0.6):
    """eyes opening: black lids part"""
    pass


def ko_head(sel, t0, t1, seed, amp=14):
    head_motion(sel, A.PIVOT["ko"][0], t0, t1, random.Random(seed), amp=amp)


def face_life(pre, t0, t1, seed, tilt=0, twitch=False, blink=None):
    """make the big face feel alive: breathing, slow head tilt, twitches, darting pupils, a slow blink"""
    rng = random.Random(seed)
    dur = t1 - t0
    n = max(1, int(dur / 0.9) // 2 * 2 - 1)
    tween(t0, f"#{pre}br", round(dur / (n + 1), 3), ease="sine.inOut", frm={"scale": 1, "svgOrigin": "0 600"}, scale=1.018,
          yoyo=True, repeat=n)
    o = "0 380"
    at(t0, f"#{pre}lid", scaleY=0, transformOrigin="50% 0%")
    if twitch:
        t, k = t0 + 0.3, 0
        at(t0, f"#{pre}hd", rotation=0, svgOrigin=o)
        while t < t1 - 0.6:
            a = tilt * (0.5 + 0.5 * (k % 2)) + rng.uniform(-3, 3)
            for j, b in enumerate((a + rng.uniform(-6, 6), a)):
                at(t + j * 0.05, f"#{pre}hd", rotation=round(b, 1), svgOrigin=o)
            t += rng.uniform(0.5, 1.0); k += 1
    else:
        tween(t0, f"#{pre}hd", round(dur, 3), ease="sine.inOut", frm={"rotation": 0, "svgOrigin": o}, rotation=tilt)
    # pupils dart (sets only, so they snap like an animal's)
    t = t0 + 0.25
    while t < t1 - 0.3:
        at(t, f"#{pre}ey", x=round(rng.uniform(-14, 14)), y=round(rng.uniform(-6, 6)))
        t += rng.uniform(0.35, 0.8)
    if blink and blink < t1 - 0.5:
        tween(blink, f"#{pre}lid", 0.16, ease="power2.in", scaleY=1)
        tween(blink + 0.3, f"#{pre}lid", 0.35, ease="power1.out", late=True, scaleY=0)


def build_story():
    # 1. "Du wachst an einer Bushaltestelle auf." - wide shot, zoom out: small boy, big night
    p = "wa"
    w, info = F.world(p, seed=3, lamp_x=120, stop_x=330)
    bx, gy = info["bench"]
    h1, hs = hero_at(bx, gy, 0.55, "closed", sitting=True)
    scene(v(0.0), v(2.2), w + hs + VIGN, cam=(2.3, 1.0), origin=f"{bx/10.8:.0f}% {(gy-170)/19.2:.0f}%")
    parallax(p, v(0.0), v(2.2), -40)
    expr(h1, v(0.45), "neutral")
    look(h1, v(1.0), -16); look(h1, v(1.6), 16); look(h1, v(2.05), 0)
    # 2. "Die Strasse ist leer." - he walks to the road, the camera dollies along (parallax)
    wipe(v(2.2))
    p = "wb"
    w, info = F.world(p, seed=4, bus_stop=False, lamp_x=760)
    h2, hs = hero_at(300, info["road"] + 14, 0.5, "unsure")
    scene(v(2.2), v(4.0), w + hs + VIGN, cam=(1.06, 1.06))
    parallax(p, v(2.2), v(4.0), -260)
    walk(h2, v(2.2), v(3.6), 230, step=0.42)
    stop_walk(h2, v(3.6))
    look(h2, v(3.65), -18)
    # 3. six streetlights pop on, far to near
    scene(v(4.0), v(6.8), road("rb"), cam=(1.25, 1.12), origin="62% 45%")
    parallax("rb", v(4.0), v(6.8), -50)
    for i in range(6):
        at(v(4.0), f"#rbL{i}", opacity=0)
        at(v(4.1) + (5 - i) * 0.2, f"#rbL{i}", opacity=1)
    # 4. phone 23:58 / 2 %
    scene(v(6.8), v(10.8), phone("pa"), cam=(1.0, 1.08), origin="50% 40%")
    for k in range(6):
        at(v(9.5) + k * 0.4, "#pabat", opacity=0.15 if k % 2 == 0 else 1)
    # 5. no buses: timetable, last bus gone
    scene(v(10.8), v(12.1), stop_sign(), cam=(1.0, 1.06))
    # 6. no cars: close-up, he looks left, right
    p, bg = bg_world(5)
    h6, cs = closeup("unsure", bg)
    scene(v(12.1), v(13.6), cs, cam=None)
    parallax(p, v(12.1), v(13.6), -80)
    look(h6, v(12.2), -34); look(h6, v(12.8), 34); look(h6, v(13.35), 0)
    # 7. "Someone scratched words into the glass" - he turns to the glass, camera slowly closes in on it
    p = "wd"
    w, info = F.world(p, seed=6, lamp_x=60, stop_x=230)
    bx, gy = info["bench"]
    h7, hs = hero_at(bx - 90, gy, 0.62, "unsure", sitting=True)
    scene(v(13.6), v(15.2), w + hs + VIGN, cam=(1.0, 1.45), origin="66% 66%")
    look(h7, v(13.9), 30)
    lean(h7, v(14.0), 6, 0.8)
    # 8./9. the warning on the glass (zoom transition lands here)
    scene(v(15.2), v(16.8), glass("ga"), cam=(0.85, 1.0), origin="50% 32%")
    scene(v(16.8), v(20.0), glass("gb"), cam=(1.15, 1.28), origin="50% 32%")
    at(v(16.8), "#gbt1", opacity=0); at(v(16.8), "#gbt2", opacity=0)
    tween(v(16.88), "#gbt1", 0.5, opacity=0.92)
    tween(v(18.4), "#gbt2", 0.5, opacity=0.92)
    tween(v(16.8), "#gbtorch", 3.0, ease="sine.inOut", frm={"x": -140, "y": -40}, x=40, y=20)
    scene(v(20.0), v(22.2), glass("gc"), cam=(1.3, 1.4), origin="50% 55%", pan=(0, 40, 0, -60))
    tween(v(20.0), "#gctorch", 1.9, ease="sine.inOut", frm={"y": 200}, y=460)
    # 10. "Behind you..." - eyes slide to the side, sweat, trembling
    p, bg = bg_world(7)
    h10, cs = closeup("unsure", bg)
    scene(v(22.2), v(23.9), cs, cam=None)
    parallax(p, v(22.2), v(23.9), 60)
    expr(h10, v(22.7), "fear")
    look(h10, v(22.8), 40, dur=0.5)
    tremble(h10, v(23.0), v(23.9), 2)
    # 11. the last streetlight flickers and goes out
    scene(v(23.9), v(27.0), road("re"), cam=(1.6, 1.75), origin="60% 40%")
    parallax("re", v(23.9), v(27.0), -30)
    flicker("#reL5", v(23.95), [(0, .2), (.08, 1), (.3, .1), (.36, 1), (.9, .3), (.97, 1), (1.3, .1), (1.36, .7), (1.5, 1)])
    flicker("#reL5", v(25.84), [(0, 0), (.06, .6), (.12, 0)])
    # 12. "Five. Then you hear it." - shock
    p, bg = bg_world(8, lamp=False)
    h12, cs = closeup("unsure", bg)
    scene(v(27.0), v(29.5), cs, cam=None)
    parallax(p, v(27.0), v(29.5), -50)
    expr(h12, v(28.55), "shock")
    tremble(h12, v(28.7), v(29.5), 3)
    # 13. "Footsteps. Slow." - only her legs: extremely long, slow steps (partial reveal)
    wipe(v(29.5))
    p = "wf"
    w, info = F.world(p, seed=9, bus_stop=False, lamp_x=-60)
    m13, ms = mon_at(-80, info["ground"] - 20, 2.25)
    scene(v(29.5), v(31.8), w + ms + VIGN, cam=(1.0, 1.0))
    parallax(p, v(29.5), v(31.8), -60)
    mon_walk(m13, v(29.5), v(31.8), 520, step=1.15, ang=12)
    # 14. high heels: click... click... click
    scene(v(31.8), v(35.6), heels("hh"), cam=(1.0, 1.08), origin="50% 70%")
    for k, t in enumerate((31.9, 33.12, 34.12, 34.96)):
        sel = "#hha" if k % 2 == 0 else "#hhb"
        tween(v(t) - 0.25, sel, 0.25, ease="power1.in", frm={"y": -60}, late=k >= 2, y=0)
    # 15. "You don't turn around." - frozen, leaning forward, trembling
    p, bg = bg_world(10, lamp=False)
    h15, cs = closeup("fear", bg)
    scene(v(35.6), v(37.6), cs, cam=None)
    parallax(p, v(35.6), v(37.6), 40)
    lean(h15, v(35.7), 4, 1.0)
    tremble(h15, v(35.8), v(37.6), 2)
    # 16. four
    scene(v(37.6), v(38.5), road("ri", lit=(1, 1, 1, 1, 1, 0)), cam=(1.2, 1.26), shake=True)
    flicker("#riL4", v(37.62), [(0, .3), (.05, 1), (.1, 0)])
    # 17. under the third light, a woman: first only a silhouette, then she is there
    scene(v(38.5), v(41.2), road("rj", lit=(1, 1, 1, 1, 0, 0), woman=2), cam=(1.1, 1.45), origin="45% 47%")
    at(v(38.5), "#rjW", opacity=0)
    flicker("#rjW", v(39.9), [(0, .7), (.06, 0), (.12, 1)])
    ko_head("#rjW .hd", v(40.1), v(41.2), 11, amp=8)
    # 18. long red coat, white mask: the camera tilts up the very tall figure
    s = scene(v(41.2), v(44.8), road("rk", lit=(1, 1, 1, 1, 0, 0), woman=2), cam=None, origin="0% 0%")
    sl, bx_, by_ = lamp_pos(2)
    fx = bx_ - 190 * sl
    k = 1.4 * 0.54 * sl
    sc = 4.2
    y_legs, y_face = by_ - 300 * k, by_ - 1205 * k
    tl.append(f'tl.fromTo("#{s}c",{{scale:{sc},x:{540-fx*sc},y:{1050-y_legs*sc}}},'
              f'{{x:{540-fx*sc},y:{880-y_face*sc},duration:3.6,ease:"power1.inOut"}},{v(41.2)});')
    tween(v(42.6), "#rkMhd", 2.0, ease="sine.inOut", rotation=8, svgOrigin="0 -1150")
    # 19. she doesn't move - unnaturally still, only the head tilts
    scene(v(44.8), v(46.3), road("rl", lit=(1, 1, 1, 1, 0, 0), woman=2), cam=(1.6, 1.66), origin="44% 46%")
    at(v(44.8), "#rlW .hd", rotation=10, svgOrigin="0 -1150")
    for kk, r in enumerate((16, 6, 12)):
        at(v(45.6) + kk * 0.05, "#rlW .hd", rotation=r, svgOrigin="0 -1150")
    # 20. you blink
    p, bg = bg_world(11)
    h20, cs = closeup("fear", bg)
    scene(v(46.3), v(47.3), cs + '<rect id="bT" width="1080" height="960" y="-980" fill="#000"/><rect id="bB" y="1940" width="1080" height="960" fill="#000"/>',
          cam=None)
    expr(h20, v(46.38), "closed")
    tween(v(46.44), "#bT", 0.18, ease="power2.in", y=0)
    tween(v(46.44), "#bB", 0.18, ease="power2.in", y=960)
    # 21. three: she's under the second light now
    scene(v(47.3), v(49.9), road("rn", lit=(1, 1, 1, 0, 0, 0), woman=1), cam=(1.35, 1.5), origin="38% 52%", shake=True)
    flicker("#rnL3", v(47.3), [(0, 1), (.08, 0)])
    ko_head("#rnW .hd", v(47.4), v(49.9), 13, amp=14)
    # 22. you look down, your phone dies
    scene(v(49.9), v(52.4), phone("pb", pct="1%", time="23:59"), cam=(1.08, 1.14), origin="50% 40%")
    flicker("#pbscr", v(51.5), [(0, .3), (.06, 1), (.12, .1), (.2, .8), (.28, 0)])
    # 23. two. one.
    scene(v(52.4), v(53.25), road("ro", lit=(1, 1, 1, 0, 0, 0), woman=1), cam=(1.5, 1.55), origin="38% 52%", shake=True)
    flicker("#roL2", v(52.5), [(0, .3), (.06, 0)])
    at(v(52.4), "#roW .hd", rotation=-18, svgOrigin="0 -1150")
    scene(v(53.25), v(54.2), road("rp", lit=(1, 1, 0, 0, 0, 0)), cam=(1.7, 1.75), origin="45% 55%", shake=True)
    flicker("#rpL1", v(53.28), [(0, .3), (.06, 0)])
    at(v(53.25), "#rpL0", opacity=1)
    # 24. darkness. the footsteps stop.
    dip(v(54.2), 0.2)
    scene(v(54.2), v(56.8), dark_eyes("da"), cam=(1.0, 1.06))
    flicker("#dae", v(55.0), [(0, 0), (.12, .9)])
    # 25. you breathe out. maybe she's gone. (false relief)
    h25, cs = closeup("relief", f'<rect width="{W}" height="{H}" fill="#0a0f1e"/>', tint="#0a1430")
    scene(v(56.8), v(59.7), cs +
          '<g id="puff" opacity="0"><circle cx="560" cy="1500" r="40" fill="#cfd8ef"/><circle cx="610" cy="1460" r="30" fill="#cfd8ef"/><circle cx="650" cy="1430" r="20" fill="#cfd8ef"/></g>',
          cam=None)
    lean(h25, v(57.0), -3, 1.2)
    tween(v(57.2), "#puff", 1.4, ease="sine.out", frm={"opacity": .5, "y": 0}, opacity=0, y=-140)
    expr(h25, v(58.3), "neutral")
    # 26. then... a cold hand on your shoulder
    scene(v(59.7), v(62.4), hand_on_shoulder("ho"), cam=(1.0, 1.04), origin="70% 40%", shake=True)
    tween(v(60.3), "#hoh", 1.3, ease="power2.out", frm={"x": 420, "y": -380}, x=0, y=0)
    for kk in range(16):
        at(v(61.0) + kk * 0.05, "#hobhd", x=3 if kk % 2 else -3)
    # 27. she leans in close
    scene(v(62.4), v(64.0), red_bg() + ko_face(True, pre="fa"), cam=(0.9, 1.05), origin="50% 45%", pan=(380, 0, 0, 0))
    face_life("fa", v(62.4), v(64.0), 21, tilt=-8, blink=v(63.1))
    # 28. the mask slides off
    scene(v(64.0), v(65.8), red_bg() + ko_face(True, mask_id="km", pre="fb"), cam=(1.1, 1.15), origin="50% 50%")
    face_life("fb", v(64.0), v(65.8), 22, tilt=6)
    tween(v(64.6), "#km", 0.9, ease="power2.in", frm={"y": 0, "rotation": 0, "svgOrigin": "540 1000"}, y=1300, rotation=-14)
    # 29. her smile goes all the way to her ears
    scene(v(65.8), v(69.0), red_bg() + ko_face(False, pre="fc"), cam=(1.15, 1.45), origin="50% 52%", shake=True)
    face_life("fc", v(65.8), v(69.0), 23, tilt=-7, twitch=True, blink=v(67.9))
    tween(v(65.8), "#fcm", 2.6, ease="power2.out", frm={"scaleX": 0.82, "scaleY": 0.9, "svgOrigin": "0 100"}, scaleX=1.08, scaleY=1.06)
    # 30. the rest of the words on the glass
    dip(v(69.0), 0.2)
    scene(v(69.0), v(74.5), glass("gd", reveal=True), cam=(1.2, 1.34), origin="50% 55%")
    tween(v(69.0), "#gdtorch", 2.5, ease="sine.inOut", frm={"y": 0}, y=460)
    tween(v(71.0), "#gdscr", 1.4, ease="none", opacity=0.12)
    tween(v(72.56), "#gdr1", 0.4, opacity=1)
    tween(v(73.2), "#gdr2", 0.35, frm={"opacity": 0, "scale": 1.25, "svgOrigin": "540 1130"}, opacity=1, scale=1)
    # 31. "Am I pretty?" - hold on her face, then cut
    scene(v(74.5), TOTAL - 0.4, red_bg() + ko_face(False, pre="fd"), cam=(1.55, 1.8), origin="50% 52%", shake=True)
    face_life("fd", v(74.5), TOTAL - 0.4, 24, tilt=9, twitch=True, blink=v(74.5) + 2.2)
    tween(v(74.5), "#fdm", 2.4, ease="sine.inOut", frm={"scaleX": 0.95, "svgOrigin": "0 100"}, scaleX=1.1)
    finish_blinks()


# ----------------------------------------------------------------- assemble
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
#hud .hl,#hud .hr{position:absolute;top:150px;font-weight:900;font-size:27px;letter-spacing:1px;color:#e8ebf2;
 background:rgba(16,18,24,.88);border:2px solid #3a3f4c;border-radius:8px;padding:8px 16px}
#hud .hl{left:36px}
#hud .hr{right:36px;border-color:#ff2a2a;color:#fff;transform-origin:100% 50%}
#hud .hv{display:none}
#hud .rec{position:absolute;left:40px;top:212px;font-weight:900;font-size:28px;color:#ff5a5a;text-shadow:0 0 6px #000,0 2px 0 #000;letter-spacing:2px}
#hud .dot{display:inline-block;width:14px;height:14px;border-radius:50%;background:#ff2a2a;margin-right:8px}
.cap{z-index:6;display:flex;justify-content:center;align-items:flex-start;padding-top:1250px}
.cap span{display:inline-block;max-width:880px;text-align:center;font-weight:900;font-size:70px;line-height:1.08;
 color:#fff;text-transform:uppercase;-webkit-text-stroke:3px #000;paint-order:stroke fill;
 text-shadow:0 5px 0 #000,0 0 18px rgba(0,0,0,.8)}
.cap .r{color:#ff2a2a}
.cap b{display:inline-block;font-weight:900}
#film{pointer-events:none;z-index:8;overflow:hidden}
#grainl{position:absolute;left:0;top:0;width:1260px;height:2100px;background:url(assets/grain.png) repeat;
 mix-blend-mode:overlay;opacity:.4}
#film .lb{position:absolute;left:0;width:1080px;height:72px;background:#000}
"""


def film_look():
    """letterbox bars and moving film grain over the whole film"""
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
    return (f'<div id="film" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="7">'
            '<div id="grainl"></div><div class="lb" style="top:0"></div><div class="lb" style="bottom:0"></div></div>')


def main():
    intro()
    build_story()
    hud_html = hud() + film_look()
    cap_html = captions()
    # REC dot blink
    for k in range(int((TOTAL - v(4.0)) / 0.6)):
        at(v(4.0) + k * 0.6, "#hud .dot", opacity=0.15 if k % 2 else 1)
    html = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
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
{hud_html}
{cap_html}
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
    print("scenes", len(scenes), "tweens", len(tl), "bytes", len(html))


def mix():
    """assets/mix.m4a: voice + ambience + effects, cue times from the same v() map as the pictures."""
    import subprocess
    ms = lambda t: int(round(t * 1000))
    cues = [  # (file, trim_start, trim_end, gain_dB, film_time)
        ("sfx_roulette4.mp3", 0.5, 10, 2, 0.0),                      # ticks while spinning, boom at 6.25 s
        ("sfx_light1.mp3", 4.08, 7.5, 4, v(23.92)),                   # flicker ... clunk on "goes out"
        ("sfx_light2.mp3", 3.85, 6.5, 4, v(37.64) - 0.4),
        ("sfx_light3.mp3", 6.6, 9.0, 4, v(47.32) - 0.4),
        ("sfx_light1.mp3", 5.6, 8.0, 4, v(52.52) - 0.4),
        ("sfx_light2.mp3", 3.85, 6.5, 4, v(53.28) - 0.4),
        ("sfx_light3.mp3", 6.6, 9.0, 6, v(54.2) - 0.4),
        ("sfx_sting2.mp3", 0, 3, -6, v(39.9)),                        # she appears
        ("sfx_sting1.mp3", 0, 3, -1, v(59.76)),                       # hand on the shoulder
        ("sfx_sting3.mp3", 0, 3, 0, v(65.9)),                         # the smile
        ("sfx_sting4.mp3", 0, 3, 0, v(74.5)),                         # "am I pretty?"
    ]
    heels1 = (v(29.3), v(40.3))           # footsteps approach, stop when she stands still
    heels2 = (v(49.95), v(55.84))         # closer in the dark, stop on "the footsteps stop"
    amb_dip, amb_back = v(54.0), v(59.7)
    ins = ["-i", f"assets/{VO_FILE}", "-stream_loop", "4", "-i", "assets/sfx_amb4.mp3"]
    fl = [f"[0]volume=6dB,adelay={ms(VO)}|{ms(VO)}[vo]",
          f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,"
          f"volume='if(lt(t,{amb_dip - VO + 0.3:.2f}),1,if(lt(t,{amb_back - VO + 0.3:.2f}),0.18,0.7))':eval=frame,"
          f"afade=t=in:d=1.5,adelay={ms(VO - 0.3)}|{ms(VO - 0.3)},volume=6dB[amb]"]
    labels = ["[vo]", "[amb]"]
    n = 2
    for k, (f, a, b, g, t) in enumerate(cues):
        ins += ["-i", f"assets/{f}"]
        fl.append(f"[{n}]atrim={a}:{b},asetpts=PTS-STARTPTS,volume={g}dB,adelay={ms(t)}|{ms(t)}[c{k}]")
        labels.append(f"[c{k}]"); n += 1
    for k, ((t0, t1), g) in enumerate(((heels1, 8), (heels2, 10))):
        ins += ["-i", "assets/sfx_heels4.mp3"]
        d = round(t1 - t0, 2)
        fl.append(f"[{n}]atrim=0:{d},asetpts=PTS-STARTPTS,afade=t=out:st={max(0, d - 0.6)}:d=0.6,"
                  f"volume={g}dB,adelay={ms(t0)}|{ms(t0)}[h{k}]")
        labels.append(f"[h{k}]"); n += 1
    fl.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,"
              f"atrim=0:{TOTAL},afade=t=out:st={TOTAL - 0.45}:d=0.4,"
              "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl),
           "-map", "[out]", "-c:a", "aac", "-b:a", "192k", "assets/mix.m4a"]
    subprocess.run(cmd, check=True, cwd=HERE)
    print("mix ok", TOTAL)


if __name__ == "__main__":
    import sys
    main()
    if "--mix" in sys.argv:
        mix()
