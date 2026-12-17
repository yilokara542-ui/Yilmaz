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

HERE = Path(__file__).parent
W, H = 1080, 1920
VO = 8.0            # voiceover starts after the (extended) roulette intro
VO_FILE = "vo_de_take1.mp3"


def load_words(name):
    return [w for w in json.load(open(HERE / "assets" / name))["words"]
            if w.get("type") == "word" and not w["text"].startswith("[")]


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
KO_RED = "#c3161c"
KO_RED_D = "#8e0f14"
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
              f'{{scale:{cam[1]},x:{x1},y:{y1},duration:{dur},ease:"none"}},{start});')
    if shake:
        for i in range(8):
            t = start + i * 0.05
            dx = [14, -12, 10, -8, 6, -4, 2, 0][i]
            tl.append(f'tl.set("#{sid}",{{x:{dx},y:{-dx//2}}},{t:.3f});')
    return sid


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


# ----------------------------------------------------------------- the player character
def face(expr):
    if expr == "relief":
        eyes = ('<path d="M-60,-690 q16,12 32,0 M28,-690 q16,12 32,0" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
    elif expr == "shock":
        eyes = ('<circle cx="-42" cy="-690" r="24" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="-42" cy="-688" r="9" fill="#111"/>'
                '<circle cx="42" cy="-690" r="24" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="42" cy="-688" r="9" fill="#111"/>')
    else:
        dx = -16 if expr == "side" else 0
        eyes = (f'<ellipse cx="{-42+dx}" cy="-690" rx="11" ry="17" fill="#111"/>'
                f'<ellipse cx="{42+dx}" cy="-690" rx="11" ry="17" fill="#111"/>')
    brows = ""
    if expr in ("worried", "side"):
        brows = '<path d="M-70,-726 L-22,-742 M22,-742 L70,-726" stroke="#111" stroke-width="7" stroke-linecap="round"/>'
    if expr == "shock":
        brows = '<path d="M-72,-748 q28,-14 52,-4 M20,-752 q28,-10 52,4" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>'
    mouth = {
        "neutral": '<path d="M-20,-628 Q0,-622 20,-628" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/>',
        "worried": '<path d="M-26,-626 q13,-10 26,0 q13,10 26,0" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/>',
        "side": '<path d="M-26,-626 q13,-10 26,0 q13,10 26,0" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/>',
        "shock": '<ellipse cx="0" cy="-618" rx="26" ry="34" fill="#111"/><ellipse cx="0" cy="-602" rx="14" ry="10" fill="#7a2b33"/>',
        "relief": '<circle cx="0" cy="-626" r="10" fill="none" stroke="#111" stroke-width="6"/>',
    }[expr]
    sweat = ""
    if expr in ("worried", "side", "shock"):
        sweat = '<path d="M98,-772 q-16,26 0,34 q16,-8 0,-34z" fill="#9fdcff" stroke="#111" stroke-width="4"/>'
    return eyes + brows + mouth + sweat


def kid(expr="neutral", sitting=False):
    """Player character, origin at the feet, ~830 units tall."""
    lift = 130 if sitting else 0
    legs_top = -170 if sitting else -300
    g = []
    # legs + shoes
    g.append(f'<rect x="-58" y="{legs_top}" width="46" height="{-legs_top}" rx="18" fill="{PANTS}" stroke="#111" stroke-width="6"/>')
    g.append(f'<rect x="12" y="{legs_top}" width="46" height="{-legs_top}" rx="18" fill="{PANTS}" stroke="#111" stroke-width="6"/>')
    g.append('<ellipse cx="-38" cy="0" rx="40" ry="18" fill="#111"/><ellipse cx="38" cy="0" rx="40" ry="18" fill="#111"/>')
    up = f'<g transform="translate(0,{lift})">'
    up += f'<ellipse cx="0" cy="-588" rx="150" ry="66" fill="{HOOD_D}" stroke="#111" stroke-width="6"/>'
    up += f'<rect x="-152" y="-548" width="48" height="250" rx="22" fill="{HOOD}" stroke="#111" stroke-width="6"/>'
    up += f'<rect x="104" y="-548" width="48" height="250" rx="22" fill="{HOOD}" stroke="#111" stroke-width="6"/>'
    up += f'<circle cx="-128" cy="-292" r="25" fill="{SKIN}" stroke="#111" stroke-width="5"/><circle cx="128" cy="-292" r="25" fill="{SKIN}" stroke="#111" stroke-width="5"/>'
    up += f'<rect x="-112" y="-566" width="224" height="290" rx="42" fill="{HOOD}" stroke="#111" stroke-width="6"/>'
    up += f'<rect x="-64" y="-390" width="128" height="62" rx="16" fill="{HOOD_D}"/>'
    up += '<path d="M-26,-560 v70 M26,-560 v70" stroke="#f1ead8" stroke-width="7" stroke-linecap="round"/>'
    up += f'<circle cx="0" cy="-700" r="132" fill="{SKIN}" stroke="#111" stroke-width="8"/>'
    # messy dark hair
    up += ('<path d="M-128,-728 C-130,-830 -40,-856 10,-846 C70,-860 140,-810 130,-726 C110,-760 90,-770 66,-760 '
           'C60,-790 30,-792 14,-772 C0,-800 -40,-800 -46,-770 C-70,-790 -110,-770 -128,-728z" fill="#1b1e27" stroke="#111" stroke-width="6"/>')
    up += face(expr) + '</g>'
    return "".join(g) + up


def kid_at(x, y, s, expr="neutral", sitting=False, extra=""):
    return f'<g transform="translate({x},{y}) scale({s})" {extra}>{kid(expr, sitting)}</g>'


def closeup(expr, bg_inner, tint=None):
    """Head-and-shoulders shot like the reference closeups."""
    t = f'<rect width="{W}" height="{H}" fill="{tint}" opacity=".35"/>' if tint else ""
    return bg_inner + kid_at(540, 2560, 2.45, expr) + t + VIGN


# ----------------------------------------------------------------- Kuchisake-onna
def ko_body(mask=True):
    """Full figure, origin at feet, ~760 tall."""
    s = []
    s.append('<path d="M-30,-40 l-6,36 h-22 M30,-40 l6,36 h22" stroke="#111" stroke-width="16" stroke-linecap="round"/>')
    s.append(f'<path d="M-46,-6 h-24 l-6,10 h34z M46,-6 h24 l6,10 h-34z" fill="{KO_RED}"/>')
    s.append('<path d="M-150,-60 C-200,-40 -10,-20 0,-50 C10,-20 200,-40 150,-60" fill="#000" opacity=".4"/>')
    s.append(f'<path d="M-62,-560 L-130,-60 Q0,-30 130,-60 L62,-560 Q0,-590 -62,-560z" fill="{KO_RED}" stroke="#2a0507" stroke-width="6"/>')
    s.append(f'<path d="M0,-560 L0,-60" stroke="{KO_RED_D}" stroke-width="6"/>')
    s.append(f'<path d="M-62,-548 L-118,-250 L-92,-238 L-46,-470z M62,-548 L118,-250 L92,-238 L46,-470z" fill="{KO_RED_D}" stroke="#2a0507" stroke-width="5"/>')
    s.append('<path d="M-104,-240 l-10,56 M-98,-238 l-2,60 M-90,-240 l8,54 M104,-240 l10,56 M98,-238 l2,60 M90,-240 l-8,54" stroke="#e8e4dc" stroke-width="8" stroke-linecap="round"/>')
    # hair behind
    s.append('<path d="M-92,-700 C-120,-560 -110,-420 -80,-360 L80,-360 C110,-420 120,-560 92,-700z" fill="#08080b"/>')
    s.append('<ellipse cx="0" cy="-660" rx="72" ry="86" fill="#e8e4dc" stroke="#111" stroke-width="5"/>')
    s.append('<path d="M-80,-700 C-70,-770 70,-770 80,-700 C40,-730 10,-720 0,-700 C-10,-720 -40,-730 -80,-700z" fill="#08080b"/>')
    s.append('<ellipse cx="-26" cy="-668" rx="10" ry="12" fill="#111"/><ellipse cx="26" cy="-668" rx="10" ry="12" fill="#111"/>')
    if mask:
        s.append('<path d="M-60,-646 Q0,-662 60,-646 L52,-596 Q0,-578 -52,-596z" fill="#f4f4f0" stroke="#111" stroke-width="4"/>')
    else:
        s.append(f'<path d="M-70,-640 Q0,-600 70,-640" stroke="{KO_RED}" stroke-width="8" fill="none"/>')
    return "".join(s)


def ko_at(x, y, s, mask=True, extra=""):
    return f'<g transform="translate({x},{y}) scale({s})" {extra}>{ko_body(mask)}</g>'


def ko_face(mask=True, mask_id=None, mouth_id=None):
    """Big frontal face for the reveal, centred on (540,900)."""
    f = []
    f.append('<g transform="translate(540,900)">')
    # hair mass
    f.append('<path d="M-360,-260 C-420,200 -380,700 -330,1100 L330,1100 C380,700 420,200 360,-260 C300,-560 -300,-560 -360,-260z" fill="#060609"/>')
    # coat collar
    f.append(f'<path d="M-330,640 L-120,430 L0,560 L120,430 L330,640 L380,1100 L-380,1100z" fill="{KO_RED}" stroke="#2a0507" stroke-width="8"/>')
    f.append(f'<path d="M-120,430 L0,560 L120,430 L60,1100 L-60,1100z" fill="{KO_RED_D}"/>')
    # neck + face
    f.append('<rect x="-70" y="300" width="140" height="200" fill="#d6d1c8"/>')
    f.append('<ellipse cx="0" cy="40" rx="250" ry="330" fill="#ebe7df" stroke="#111" stroke-width="10"/>')
    # bangs
    f.append('<path d="M-262,-30 C-250,-300 -120,-380 0,-380 C120,-380 250,-300 262,-30 L236,-30 L222,-84 L-222,-84 L-236,-30z" fill="#060609"/>')
    f.append('<path d="M-240,-20 C-290,200 -270,420 -250,520 L-200,520 C-220,380 -230,160 -200,0z M240,-20 C290,200 270,420 250,520 L200,520 C220,380 230,160 200,0z" fill="#060609"/>')
    # eyes: dark sockets, tiny pupils
    f.append('<ellipse cx="-95" cy="-10" rx="62" ry="50" fill="#3a2a30" opacity=".55"/><ellipse cx="95" cy="-10" rx="62" ry="50" fill="#3a2a30" opacity=".55"/>')
    f.append('<ellipse cx="-95" cy="-6" rx="40" ry="30" fill="#0b0b0f"/><ellipse cx="95" cy="-6" rx="40" ry="30" fill="#0b0b0f"/>')
    f.append('<circle cx="-88" cy="-10" r="8" fill="#fff"/><circle cx="102" cy="-10" r="8" fill="#fff"/>')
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
    f.append('</g>')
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
    o = [f'<rect width="{W}" height="{H}" fill="url(#nightsky)"/>']
    # distant city silhouette + moon
    o.append('<circle cx="860" cy="260" r="46" fill="#e9eefc" opacity=".85"/><circle cx="860" cy="260" r="140" fill="#9fb3ff" opacity=".08"/>')
    rnd = random.Random(7)
    x = 0
    while x < W:
        w = rnd.randint(50, 120); h = rnd.randint(60, 220)
        o.append(f'<rect x="{x}" y="{VP[1]-h}" width="{w}" height="{h+4}" fill="#0a0d16"/>')
        if rnd.random() < .35:
            o.append(f'<rect x="{x+w//3}" y="{VP[1]-h+30}" width="10" height="14" fill="#ffcf73" opacity=".7"/>')
        x += w
    # ground
    o.append(f'<rect y="{VP[1]}" width="{W}" height="{H-VP[1]}" fill="#0b0e15"/>')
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
            o.append(f'<g id="{prefix}W">{ko_at(arm, by - 4*s, s * 1.05, woman_mask)}</g>')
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
        o.append(f'<g id="{prefix}{gid}"><rect x="{x-38}" y="540" width="76" height="820" fill="#16171d"/>'
                 f'<path d="M{x-46},1350 L{x+40},1350 L{x+150},1420 Q{x+170},1450 {x+140},1460 L{x-20},1460 L{x-30},1420 L{x-46},1560 L{x-62},1560z" '
                 f'fill="{KO_RED}" stroke="#2a0507" stroke-width="6"/></g>')
    o.append(VIGN)
    return "".join(o)


def hand_on_shoulder(prefix):
    o = [f'<rect width="{W}" height="{H}" fill="#06070b"/>']
    # back of the kid: hood + shoulder, big
    o.append(f'<path d="M-100,1920 L-60,1100 Q300,880 700,1000 Q1000,1080 1180,1300 L1180,1920z" fill="{HOOD}" stroke="#111" stroke-width="12"/>')
    o.append(f'<path d="M160,1060 Q420,900 760,1020 Q640,1200 380,1180 Q220,1170 160,1060z" fill="{HOOD_D}" stroke="#111" stroke-width="10"/>')
    o.append(f'<path d="M380,1000 L580,1000 L560,1080 L400,1080z" fill="{SKIN}" stroke="#111" stroke-width="10"/>')
    o.append('<circle cx="480" cy="700" r="330" fill="#1b1e27" stroke="#111" stroke-width="12"/>')
    o.append('<path d="M300,520 q40,-60 90,-40 M470,430 q50,-50 100,-10 M600,560 q50,-30 80,10" stroke="#2c303b" stroke-width="12" fill="none" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="150" cy="720" rx="34" ry="60" fill="{SKIN}" stroke="#111" stroke-width="10"/><ellipse cx="810" cy="720" rx="34" ry="60" fill="{SKIN}" stroke="#111" stroke-width="10"/>')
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
    if kind == "hachi":
        return ('<path d="M-70,-40 L-110,-560 Q0,-600 110,-560 L70,-40z" fill="#eeeeea" stroke="#111" stroke-width="6"/>'
                '<path d="M-60,-560 C-90,-450 -80,-360 -60,-300 L60,-300 C80,-360 90,-450 60,-560z" fill="#0b0b0f"/>'
                '<ellipse cx="0" cy="-610" rx="56" ry="66" fill="#e8e4dc" stroke="#111" stroke-width="5"/>'
                '<ellipse cx="0" cy="-660" rx="150" ry="26" fill="#f4f4f0" stroke="#111" stroke-width="5"/>'
                '<path d="M-60,-662 Q0,-760 60,-662z" fill="#f4f4f0" stroke="#111" stroke-width="5"/>'
                '<path d="M-56,-620 C-70,-520 -60,-460 -50,-440 M56,-620 C70,-520 60,-460 50,-440" stroke="#0b0b0f" stroke-width="22"/>'
                '<path d="M-30,-40 V0 M30,-40 V0" stroke="#111" stroke-width="14"/>')
    if kind == "rake":
        return ('<path d="M-60,-420 Q0,-470 60,-420 L50,-180 Q0,-160 -50,-180z" fill="#b9b8b2" stroke="#111" stroke-width="6"/>'
                '<path d="M-50,-200 L-80,0 M50,-200 L80,0" stroke="#b9b8b2" stroke-width="30" stroke-linecap="round"/>'
                '<path d="M-60,-400 L-150,-160 M60,-400 L150,-160" stroke="#b9b8b2" stroke-width="24" stroke-linecap="round"/>'
                '<path d="M-150,-160 l-20,60 M-150,-160 l0,64 M-150,-160 l20,60 M150,-160 l-20,60 M150,-160 l0,64 M150,-160 l20,60" stroke="#e8e6df" stroke-width="7" stroke-linecap="round"/>'
                '<ellipse cx="0" cy="-500" rx="62" ry="72" fill="#c9c8c1" stroke="#111" stroke-width="6"/>'
                '<ellipse cx="-24" cy="-506" rx="16" ry="22" fill="#000"/><ellipse cx="24" cy="-506" rx="16" ry="22" fill="#000"/>')
    if kind == "kune":
        return ('<path d="M-40,0 C-90,-120 30,-200 -20,-320 C-70,-440 60,-520 10,-620 Q40,-660 70,-610 C120,-500 0,-440 50,-320 C100,-200 -20,-120 40,0z" '
                'fill="#f4f4f0" stroke="#111" stroke-width="6"/>'
                '<path d="M10,-600 l-70,-60 M40,-560 l80,-70" stroke="#f4f4f0" stroke-width="18" stroke-linecap="round"/>')
    if kind == "shadow":
        return ('<path d="M-80,0 L-100,-480 Q0,-520 100,-480 L80,0z" fill="#050507"/>'
                '<ellipse cx="0" cy="-560" rx="60" ry="70" fill="#050507"/>'
                '<ellipse cx="0" cy="-620" rx="120" ry="18" fill="#050507"/><rect x="-60" y="-700" width="120" height="84" fill="#050507"/>'
                f'<circle cx="-20" cy="-560" r="7" fill="{RED}"/><circle cx="20" cy="-560" r="7" fill="{RED}"/>')
    if kind == "empty":
        return ('<path d="M-110,-20 C-140,-90 -60,-140 0,-120 C60,-150 140,-90 110,-20z" fill="#f3ead2" stroke="#111" stroke-width="6"/>'
                '<path d="M-44,-70 q12,8 24,0 M20,-70 q12,8 24,0" stroke="#111" stroke-width="5" fill="none"/>'
                '<text x="80" y="-150" font-family="Montserrat" font-weight="900" font-size="44" fill="#f3ead2">z</text>'
                '<text x="112" y="-196" font-family="Montserrat" font-weight="900" font-size="30" fill="#f3ead2">z</text>')
    if kind == "ko":
        return ko_body(True)
    return ""


_C = {
    "rake": ("rake", "DER RAKE", "GEFAHR: SCHWER", "#ff7a1a"),
    "hachi": ("hachi", "HACHISHAKUSAMA", "GEFAHR: EXTREM", RED),
    "kune": ("kune", "KUNEKUNE", "GEFAHR: HOCH", "#9a5cff"),
    "shadow": ("shadow", "SCHATTENMANN", "GEFAHR: HOCH", "#9a5cff"),
    "empty": ("empty", "LEER", "NUR EIN TRAUM", "#f2c230"),
    "ko": ("ko", "KUCHISAKE-ONNA", "GEFAHR: EXTREM", RED),
}
CAPSULES = [_C[k] for k in ("rake", "hachi", "kune", "shadow", "empty", "hachi", "rake",
                            "shadow", "empty", "ko", "kune", "hachi")]
CAP_W = 420           # spacing between capsule centres
CAP_EMPTY = 8         # the wheel nearly stops here ("just a dream")
CAP_TARGET = 9        # Kuchisake-onna


def capsule(i, kind, label, threat, col):
    cx = i * CAP_W + 210
    o = [f'<g id="cap{i}">']
    o.append(f'<rect x="{cx-170}" y="560" width="340" height="900" fill="#1c2029" stroke="#0a0b0f" stroke-width="8"/>')
    o.append(f'<rect x="{cx-150}" y="660" width="300" height="720" fill="#272c37"/>')
    o.append(f'<rect x="{cx-170}" y="560" width="22" height="900" fill="url(#haz)"/><rect x="{cx+148}" y="560" width="22" height="900" fill="url(#haz)"/>')
    o.append(f'<rect x="{cx-120}" y="600" width="240" height="44" rx="6" fill="#0d0f14" stroke="#3b404c" stroke-width="3"/>')
    o.append(f'<text x="{cx}" y="632" font-family="Montserrat" font-weight="900" font-size="{24 if len(label) < 12 else 18}" text-anchor="middle" fill="{"#7cf2a4" if kind=="empty" else "#c8ccd6"}">{label}</text>')
    o.append(f'<path d="M{cx-150},660 L{cx+150},660 L{cx+150},1380 L{cx-150},1380z" fill="url(#spot)" opacity=".5"/>')
    o.append(f'<g transform="translate({cx},1340) scale({0.95 if kind not in ("hachi",) else 0.98})">{creature(kind)}</g>')
    o.append(f'<rect x="{cx-180}" y="1380" width="360" height="90" rx="8" fill="#14171e" stroke="#0a0b0f" stroke-width="6"/>')
    o.append(f'<rect x="{cx-130}" y="1404" width="260" height="42" rx="6" fill="#0b0c10" stroke="{col}" stroke-width="4"/>')
    o.append(f'<text x="{cx}" y="1435" font-family="Montserrat" font-weight="900" font-size="22" text-anchor="middle" fill="{col}">{threat}</text>')
    o.append(f'<rect x="{cx-150}" y="1470" width="300" height="160" fill="{col}" opacity=".10"/>')
    o.append(f'<circle cx="{cx}" cy="540" r="10" fill="{"#7cf2a4" if kind=="empty" else RED}"/>')
    o.append('</g>')
    return "".join(o)


def intro():
    strip_w = len(CAPSULES) * CAP_W
    caps = "".join(capsule(i, *c) for i, c in enumerate(CAPSULES))
    hall = (f'<rect width="{W}" height="{H}" fill="#0b0d13"/>'
            '<rect y="0" width="1080" height="520" fill="#10131b"/>'
            '<rect y="480" width="1080" height="40" fill="url(#haz)" opacity=".85"/>'
            '<rect y="1470" width="1080" height="450" fill="url(#floorref)"/>')
    for k in range(6):
        hall += f'<rect x="{k*200+40}" y="380" width="120" height="16" rx="6" fill="#c9d2e6" opacity=".55"/>'
    strip = f'<g id="strip">{caps}</g>'
    # mirrored reflection of the strip on the floor
    refl = f'<g transform="translate(0,2940) scale(1,-1)" opacity=".12"><use href="#strip"/></g>'
    title = ('<g id="ititle" font-family="Montserrat" font-weight="900" text-anchor="middle">'
             '<text x="540" y="170" font-size="94" fill="#fff">GRUSEL <tspan fill="#ff2a2a">ZIEHUNG</tspan></text>'
             '<text x="540" y="232" font-size="34" fill="#c8ccd6" letter-spacing="5">WER HOLT DICH HEUTE NACHT?</text></g>')
    dim = '<rect id="idim" width="1080" height="1920" fill="#000" opacity="0"/>'
    spot = (f'<g id="ispot" opacity="0"><path d="M470,0 L610,0 L760,1480 L320,1480z" fill="#fff" opacity=".18"/>'
            f'<ellipse cx="540" cy="1480" rx="260" ry="50" fill="#fff" opacity=".25"/></g>')
    name = ('<g id="iname" opacity="0" font-family="Montserrat" font-weight="900" text-anchor="middle">'
            f'<text x="540" y="1690" font-size="96" fill="{RED}" stroke="#000" stroke-width="4" paint-order="stroke">KUCHISAKE-ONNA</text>'
            '<text x="540" y="1760" font-size="40" fill="#fff" letter-spacing="3">DIE FRAU MIT DEM SCHLITZMUND</text></g>')
    inner = hall + f'<g id="stripwrap">{strip}{refl}</g>' + dim + spot + VIGN + title
    pointer = f'<path d="M540,1488 l-26,40 h52z" fill="{RED}" stroke="#000" stroke-width="4"/>'
    inner += pointer
    sid = scene(0, VO, inner, cam=None, bg="#0b0d13")

    def xo(i):
        return 540 - (i * CAP_W + 210)
    # 0-1.2 s: title, hall creeps; 1.2-5.0 s: wheel spins and slows; nearly stops on "just a dream";
    # 5.6 s: one more click onto the creature; 6.25 s: spotlight + boom
    at(0, "#stripwrap", x=xo(0) + 40)
    tween(0, "#stripwrap", 1.2, ease="sine.in", x=xo(0) - 140)
    tween(1.2, "#stripwrap", 3.8, ease="power3.out", x=xo(CAP_EMPTY) + 60)
    tween(5.0, "#stripwrap", 0.6, ease="sine.inOut", x=xo(CAP_EMPTY) - 40)
    tween(5.6, "#stripwrap", 0.6, ease="back.out(1.6)", x=xo(CAP_TARGET))
    at(6.25, "#idim", opacity=0.45)
    at(6.25, "#ispot", opacity=1)
    flicker("#ispot", 6.25, [(0.05, 0.2), (0.1, 1), (0.16, 0.5), (0.2, 1)])
    tween(6.25, f"#{sid}c", 1.5, ease="power2.inOut", frm={"scale": 1, "y": 0}, scale=1.32, y=-120)
    scenes.append(f'<div id="inamec" class="clip" data-start="6.45" data-duration="{VO - 6.45}" data-track-index="2">{svg(name)}</div>')
    tween(6.5, "#iname", 0.25, frm={"opacity": 0, "scale": 1.3, "svgOrigin": "540 1700"}, opacity=1, scale=1)
    tween(VO - 0.35, "#inamec", 0.35, ease="none", opacity=0)
    tween(VO - 0.35, f"#{sid}", 0.35, ease="none", opacity=0)
    return sid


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
        start = v(g[0]["start"])
        nxt = v(groups[gi + 1][0]["start"]) if gi + 1 < len(groups) else TOTAL - 0.5
        end = min(nxt, v(g[-1]["end"]) + 0.6)
        if gi + 1 == len(groups):
            end = TOTAL - 0.5
        red_done = False
        parts = []
        for w in g:
            t = w["text"].upper().replace('"', "")
            key = w["text"].lower().replace("...", "").strip('".,?!:\u201c\u201d\u2026')
            if (not red_done) and key in HIGHLIGHT:
                parts.append(f'<span class="r">{t}</span>'); red_done = True
            else:
                parts.append(t)
        text = " ".join(parts)
        cid = f"cap_{gi}"
        html.append(f'<div id="{cid}" class="clip cap" data-start="{start}" data-duration="{round(end-start,3)}" data-track-index="4"><span>{text}</span></div>')
        tween(start, f"#{cid} span", 0.12, frm={"scale": 0.82, "opacity": 0}, scale=1, opacity=1)
    return "".join(html)


# ----------------------------------------------------------------- the story, shot by shot
def blink_in(sid, t, dur=0.6):
    """eyes opening: black lids part"""
    pass


def build_story():
    # 1. wake up at the bus stop: eyelids open
    s = scene(v(0.0), v(2.2), bus_stop("neutral") +
              '<rect id="lidT" width="1080" height="960" fill="#000"/><rect id="lidB" y="960" width="1080" height="960" fill="#000"/>',
              cam=(1.18, 1.05))
    tween(v(0.05), "#lidT", 0.9, ease="power2.inOut", y=-980)
    tween(v(0.05), "#lidB", 0.9, ease="power2.inOut", y=980)
    # 2. the road is empty
    scene(v(2.2), v(4.0), road("ra"), cam=(1.0, 1.1), origin="50% 40%")
    # 3. six streetlights: lamps pop on one by one (far to near)
    scene(v(4.0), v(6.8), road("rb"), cam=(1.25, 1.12), origin="62% 45%")
    for i in range(6):
        at(v(4.0), f"#rbL{i}", opacity=0)
        at(v(4.1) + (5 - i) * 0.2, f"#rbL{i}", opacity=1)
    # 4. phone 23:58 / 2 %
    scene(v(6.8), v(10.8), phone("pa"), cam=(1.0, 1.12), origin="50% 40%")
    for k in range(6):
        at(v(9.5) + k * 0.4, "#pabat", opacity=0.15 if k % 2 == 0 else 1)
    # 5. no buses: timetable, last bus gone
    scene(v(10.8), v(12.1), stop_sign(), cam=(1.0, 1.08))
    # 6. no cars: kid worried
    scene(v(12.1), v(13.6), closeup("worried", road("rc")), cam=(1.0, 1.06), origin="50% 40%")
    # 7. turns to the glass
    scene(v(13.6), v(15.2), closeup("side", bus_stop("side")), cam=(1.0, 1.05))
    scene(v(15.2), v(16.8), glass("ga"), cam=(0.75, 1.0), origin="50% 32%")
    # 8. the warning
    scene(v(16.8), v(20.0), glass("gb"), cam=(1.15, 1.28), origin="50% 32%")
    at(v(16.8), "#gbt1", opacity=0); at(v(16.8), "#gbt2", opacity=0)
    tween(v(16.88), "#gbt1", 0.5, opacity=0.92)
    tween(v(18.4), "#gbt2", 0.5, opacity=0.92)
    tween(v(16.8), "#gbtorch", 3.0, ease="sine.inOut", frm={"x": -140, "y": -40}, x=40, y=20)
    # 9. the rest is scraped away
    scene(v(20.0), v(22.2), glass("gc"), cam=(1.3, 1.4), origin="50% 55%", pan=(0, 40, 0, -60))
    tween(v(20.0), "#gctorch", 2.2, ease="sine.inOut", frm={"y": 200}, y=460)
    # 10. behind you...
    scene(v(22.2), v(23.9), closeup("side", road("rd")), cam=(1.0, 1.1), origin="50% 35%")
    # 11. the last streetlight flickers and goes out
    scene(v(23.9), v(27.0), road("re"), cam=(1.6, 1.75), origin="60% 40%")
    flicker("#reL5", v(23.95), [(0, .2), (.08, 1), (.3, .1), (.36, 1), (.9, .3), (.97, 1), (1.3, .1), (1.36, .7), (1.5, 1)])
    flicker("#reL5", v(25.84), [(0, 0), (.06, .6), (.12, 0)])
    # 12. five... then you hear it
    scene(v(27.0), v(29.5), closeup("shock", road("rf", lit=(1, 1, 1, 1, 1, 0))), cam=(1.0, 1.12), origin="50% 38%")
    # 13. footsteps, slow
    scene(v(29.5), v(31.8), road("rg", lit=(1, 1, 1, 1, 1, 0)), cam=(1.4, 1.6), origin="56% 40%")
    # 14. high heels: click... click... click
    scene(v(31.8), v(35.6), heels("hh"), cam=(1.0, 1.1), origin="50% 70%")
    for k, t in enumerate((31.9, 33.12, 34.12, 34.96)):
        sel = "#hha" if k % 2 == 0 else "#hhb"
        tween(v(t) - 0.25, sel, 0.25, ease="power1.in", frm={"y": -60}, late=k >= 2, y=0)
    # 15. you don't turn around
    scene(v(35.6), v(37.6), closeup("worried", road("rh", lit=(1, 1, 1, 1, 1, 0))), cam=(1.0, 1.22), origin="50% 36%")
    # 16. four
    scene(v(37.6), v(38.5), road("ri", lit=(1, 1, 1, 1, 1, 0)), cam=(1.2, 1.26), shake=True)
    flicker("#riL4", v(37.62), [(0, .3), (.05, 1), (.1, 0)])
    # 17. under the third light, a woman
    scene(v(38.5), v(41.2), road("rj", lit=(1, 1, 1, 1, 0, 0), woman=2), cam=(1.1, 1.45), origin="45% 47%")
    at(v(38.5), "#rjW", opacity=0)
    flicker("#rjW", v(39.9), [(0, .7), (.06, 0), (.12, 1)])
    # 18. long red coat, white mask (tilt up the figure)
    s = scene(v(41.2), v(44.8), road("rk", lit=(1, 1, 1, 1, 0, 0), woman=2), cam=None,
              origin="0% 0%")
    _, bx, by = lamp_pos(2)
    fx, fy = bx - 190 * LIGHT_S[2], by
    # frame the coat first, then pan up to the masked face
    sc = 4.2
    tl.append(f'tl.fromTo("#{s}c",{{scale:{sc},x:{540-fx*sc},y:{1100-(fy-120)*sc}}},'
              f'{{x:{540-fx*sc},y:{900-(fy-270)*sc},duration:3.6,ease:"power1.inOut"}},{v(41.2)});')
    # 19. she doesn't move
    scene(v(44.8), v(46.3), road("rl", lit=(1, 1, 1, 1, 0, 0), woman=2), cam=(1.6, 1.66), origin="44% 46%")
    # 20. you blink
    s = scene(v(46.3), v(47.3), closeup("neutral", road("rm", lit=(1, 1, 1, 1, 0, 0))) +
              '<rect id="bT" width="1080" height="960" y="-980" fill="#000"/><rect id="bB" y="1940" width="1080" height="960" fill="#000"/>',
              cam=(1.05, 1.08))
    tween(v(46.44), "#bT", 0.18, ease="power2.in", y=0)
    tween(v(46.44), "#bB", 0.18, ease="power2.in", y=960)
    # 21. three: she's under the second light now
    scene(v(47.3), v(49.9), road("rn", lit=(1, 1, 1, 0, 0, 0), woman=1), cam=(1.35, 1.5), origin="38% 52%", shake=True)
    flicker("#rnL3", v(47.3), [(0, 1), (.08, 0)])
    # 22. you look down, your phone dies
    scene(v(49.9), v(52.4), phone("pb", pct="1%", time="23:59"), cam=(1.08, 1.18), origin="50% 40%")
    flicker("#pbscr", v(51.5), [(0, .3), (.06, 1), (.12, .1), (.2, .8), (.28, 0)])
    # 23. two. one.
    scene(v(52.4), v(53.25), road("ro", lit=(1, 1, 1, 0, 0, 0), woman=1), cam=(1.5, 1.55), origin="38% 52%", shake=True)
    flicker("#roL2", v(52.5), [(0, .3), (.06, 0)])
    scene(v(53.25), v(54.2), road("rp", lit=(1, 1, 0, 0, 0, 0)), cam=(1.7, 1.75), origin="45% 55%", shake=True)
    flicker("#rpL1", v(53.28), [(0, .3), (.06, 0)])
    at(v(53.25), "#rpL0", opacity=1)
    # 24. darkness. the footsteps stop.
    scene(v(54.2), v(56.8), dark_eyes("da"), cam=(1.0, 1.15))
    flicker("#dae", v(55.0), [(0, 0), (.12, .9)])
    # 25. you breathe out. maybe she's gone. (false relief)
    s = scene(v(56.8), v(59.7), closeup("relief", f'<rect width="{W}" height="{H}" fill="#0a0f1e"/>', tint="#0a1430") +
              '<g id="puff" opacity="0"><circle cx="560" cy="1500" r="40" fill="#cfd8ef"/><circle cx="610" cy="1460" r="30" fill="#cfd8ef"/><circle cx="650" cy="1430" r="20" fill="#cfd8ef"/></g>',
              cam=(1.08, 1.0))
    tween(v(57.2), "#puff", 1.4, ease="sine.out", frm={"opacity": .5, "y": 0}, opacity=0, y=-140)
    # 26. then... a cold hand on your shoulder
    scene(v(59.7), v(62.4), hand_on_shoulder("ho"), cam=(1.0, 1.12), origin="70% 40%", shake=True)
    tween(v(60.3), "#hoh", 1.3, ease="power2.out", frm={"x": 420, "y": -380}, x=0, y=0)
    # 27. she leans in close
    scene(v(62.4), v(64.0), red_bg() + ko_face(True), cam=(0.9, 1.05), origin="50% 45%", pan=(380, 0, 0, 0))
    # 28. the mask slides off
    scene(v(64.0), v(65.8), red_bg() + ko_face(True, mask_id="km"), cam=(1.1, 1.15), origin="50% 50%")
    tween(v(64.6), "#km", 0.9, ease="power2.in", frm={"y": 0, "rotation": 0, "svgOrigin": "540 1000"}, y=1300, rotation=-14)
    # 29. her smile goes all the way to her ears
    scene(v(65.8), v(69.0), red_bg() + ko_face(False), cam=(1.15, 1.45), origin="50% 52%", shake=True)
    # 30. the rest of the words on the glass
    scene(v(69.0), v(74.5), glass("gd", reveal=True), cam=(1.2, 1.34), origin="50% 55%")
    tween(v(69.0), "#gdtorch", 2.5, ease="sine.inOut", frm={"y": 0}, y=460)
    tween(v(71.0), "#gdscr", 1.4, ease="none", opacity=0.12)
    tween(v(72.56), "#gdr1", 0.4, opacity=1)
    tween(v(73.2), "#gdr2", 0.35, frm={"opacity": 0, "scale": 1.25, "svgOrigin": "540 1130"}, opacity=1, scale=1)
    # 31. "Am I pretty?" - hold on her face, then cut
    scene(v(74.5), TOTAL - 0.4, red_bg() + ko_face(False), cam=(1.55, 1.8), origin="50% 52%", shake=True)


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
"""


def main():
    intro()
    build_story()
    hud_html = hud()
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
