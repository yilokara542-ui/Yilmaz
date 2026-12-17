"""Character art for the horror series: the player character and the roulette roster.

The player character is deliberately simple (round head, dot eyes, plain grey hoodie) so the monsters carry the frame.
The roster mixes a public-domain film character (Count Orlok, Nosferatu 1922), folklore
(Krampus, Hachishakusama, Kuchisake-onna) and original takes on horror archetypes
(evil clown, demonic nun, creepy grandma). Protected film/game characters are not copied.
"""

OUT = "#2b1a12"          # outline for the human character
SKIN = "#ebbd98"
SKIN_D = "#cf946f"
HAIR = "#2a1b13"
HAIR_L = "#4a3324"
JACKET = "#3f4a36"
JACKET_D = "#2c3426"
HOODIE = "#9aa0a8"
HOODIE_D = "#7c828b"
JEANS = "#34506e"
RED = "#ff2a2a"

_n = [0]


def _id(p):
    _n[0] += 1
    return f"{p}{_n[0]}"


# ------------------------------------------------------------------ player character (simple, like the genre)
# Round white head, thick black outline, dot eyes, stick legs, black ball hands.
# Clothes are plain and muted on purpose, so the eye goes to the monsters.
INK = "#0d0d10"
HEAD = "#f2f4fa"
HEAD_S = "#d9deeb"
HOOD = "#4d5560"       # muted slate-grey hoodie
HOOD_D = "#3a4049"
HAIRC = "#1c1d22"


def _face(cx, cy, r, expr):
    """simple face inside a head of radius r centred on (cx,cy)"""
    k = r / 300
    ex, ey = 130 * k, 30 * k
    g = ['<g class="heyes">']
    if expr == "relief":
        for s in (-1, 1):
            g.append(f'<path d="M{cx+s*ex-30*k},{cy-ey} q{30*k},{22*k} {60*k},0" stroke="{INK}" stroke-width="{12*k}" fill="none" stroke-linecap="round"/>')
    elif expr == "shock":
        for s in (-1, 1):
            g.append(f'<circle cx="{cx+s*ex}" cy="{cy-ey}" r="{46*k}" fill="#fff" stroke="{INK}" stroke-width="{10*k}"/>'
                     f'<circle cx="{cx+s*ex}" cy="{cy-ey}" r="{14*k}" fill="{INK}"/>')
    else:
        dx = -26 * k if expr == "side" else 0
        for s in (-1, 1):
            g.append(f'<ellipse cx="{cx+s*ex+dx}" cy="{cy-ey}" rx="{22*k}" ry="{34*k}" fill="{INK}"/>')
    g.append('</g>')
    # brows
    if expr in ("worried", "side"):
        for s in (-1, 1):
            g.append(f'<path d="M{cx+s*(ex+40*k)},{cy-ey-62*k} L{cx+s*(ex-36*k)},{cy-ey-84*k}" stroke="{INK}" stroke-width="{9*k}" stroke-linecap="round"/>')
    elif expr == "shock":
        for s in (-1, 1):
            g.append(f'<path d="M{cx+s*(ex+44*k)},{cy-ey-82*k} Q{cx+s*ex},{cy-ey-110*k} {cx+s*(ex-44*k)},{cy-ey-86*k}" stroke="{INK}" stroke-width="{9*k}" fill="none" stroke-linecap="round"/>')
    # mouth
    my = cy + 110 * k
    if expr == "shock":
        g.append(f'<ellipse cx="{cx}" cy="{my+10*k}" rx="{34*k}" ry="{46*k}" fill="{INK}"/>')
    elif expr == "relief":
        g.append(f'<circle cx="{cx}" cy="{my}" r="{14*k}" fill="none" stroke="{INK}" stroke-width="{9*k}"/>')
    elif expr in ("worried", "side"):
        g.append(f'<path d="M{cx-50*k},{my} q{25*k},{-16*k} {50*k},0 q{25*k},{16*k} {50*k},0" stroke="{INK}" stroke-width="{9*k}" fill="none" stroke-linecap="round"/>')
    else:
        g.append(f'<path d="M{cx-44*k},{my} H{cx+44*k}" stroke="{INK}" stroke-width="{9*k}" stroke-linecap="round"/>')
    # sweat drop
    if expr in ("worried", "side", "shock"):
        sx, sy = cx + 205 * k, cy - 175 * k
        g.append(f'<path d="M{sx},{sy} q{-22*k},{34*k} 0,{46*k} q{22*k},{-12*k} 0,{-46*k}z" fill="#bfe6ff" stroke="{INK}" stroke-width="{6*k}"/>')
    return "".join(g)


def _head(cx, cy, r, expr, back=False):
    w = max(6, r * 0.045)
    hid = _id("hc")
    g = [f'<clipPath id="{hid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{HEAD}"/>',
         f'<g clip-path="url(#{hid})"><ellipse cx="{cx+r*0.25}" cy="{cy+r*0.55}" rx="{r*1.1}" ry="{r*0.7}" fill="{HEAD_S}" opacity=".7"/>']
    # short dark hair: a flat cap on top (covers more of the head from behind)
    top = cy + r * 0.5 if back else cy - r * 0.55
    g.append(f'<path d="M{cx-r*1.1},{top} C{cx-r*0.6},{top-r*0.18} {cx-r*0.2},{top+r*0.12} {cx+r*0.15},{top-r*0.02} '
             f'C{cx+r*0.5},{top-r*0.16} {cx+r*0.8},{top+r*0.1} {cx+r*1.1},{top} L{cx+r*1.1},{cy-r*1.1} L{cx-r*1.1},{cy-r*1.1}z" fill="{HAIRC}"/>')
    g.append('</g>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
    if not back:
        g.append(_face(cx, cy + r * 0.08, r * 0.92, expr))
    return "".join(g)


def _torso(cx, top, wsh, h, sw):
    """plain hoodie: body, hood behind the neck, kangaroo pocket, sleeves, ball hands"""
    x0, x1 = cx - wsh / 2, cx + wsh / 2
    g = []
    g.append(f'<path d="M{x0},{top+h*0.06} Q{x0},{top} {x0+wsh*0.12},{top} L{x1-wsh*0.12},{top} Q{x1},{top} {x1},{top+h*0.06} '
             f'L{x1+wsh*0.02},{top+h} L{x0-wsh*0.02},{top+h}z" fill="{HOOD}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
    # hood lying on the shoulders
    g.append(f'<path d="M{cx-wsh*0.3},{top+2} Q{cx},{top+h*0.2} {cx+wsh*0.3},{top+2}" fill="{HOOD_D}" stroke="{INK}" stroke-width="{sw*0.8}"/>')
    g.append(f'<path d="M{cx-wsh*0.08},{top+h*0.1} v{h*0.18} M{cx+wsh*0.08},{top+h*0.1} v{h*0.18}" stroke="#c9ced8" stroke-width="{sw*0.7}" stroke-linecap="round"/>')
    g.append(f'<path d="M{cx-wsh*0.28},{top+h*0.62} H{cx+wsh*0.28} L{cx+wsh*0.22},{top+h*0.84} H{cx-wsh*0.22}z" fill="{HOOD_D}" stroke="{INK}" stroke-width="{sw*0.7}" stroke-linejoin="round"/>')
    g.append(f'<rect x="{x0-wsh*0.02}" y="{top+h*0.9}" width="{wsh*1.04}" height="{h*0.1}" fill="{HOOD_D}" stroke="{INK}" stroke-width="{sw*0.7}"/>')
    # sleeves + hands
    aw = wsh * 0.2
    for s in (-1, 1):
        ax = cx + s * (wsh / 2 + aw * 0.3)
        g.append(f'<path d="M{ax-aw/2},{top+h*0.05} Q{ax},{top-h*0.02} {ax+aw/2},{top+h*0.05} L{ax+aw/2 - s*aw*0.1},{top+h*0.86} L{ax-aw/2 - s*aw*0.1},{top+h*0.86}z" '
                 f'fill="{HOOD}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
        g.append(f'<circle cx="{ax - s*aw*0.1}" cy="{top+h*0.92}" r="{aw*0.55}" fill="{INK}"/>')
    return "".join(g)


def hero_closeup(expr="neutral"):
    """Head-and-shoulders, drawn in screen coordinates (1080 x 1920)."""
    g = []
    g.append(f'<rect x="530" y="1100" width="20" height="120" fill="{INK}"/>')
    g.append(_torso(540, 1190, 560, 900, 12))
    return ('<g class="hero"><g class="hbody">' + "".join(g) + '</g><g class="hhead">'
            + _head(540, 830, 300, expr) + '</g></g>')


def hero_back():
    """Back of the head and shoulders (for the hand-on-shoulder shot)."""
    g = [f'<path d="M-100,1920 L-60,1120 Q300,960 700,1020 Q1000,1090 1180,1300 L1180,1920z" fill="{HOOD}" stroke="{INK}" stroke-width="12"/>',
         f'<path d="M160,1080 Q440,960 780,1040 Q700,1220 440,1220 Q230,1210 160,1080z" fill="{HOOD_D}" stroke="{INK}" stroke-width="10"/>',
         f'<rect x="466" y="980" width="28" height="100" fill="{INK}"/>']
    return ('<g class="hero"><g class="hbody">' + "".join(g) + '</g><g class="hhead">'
            + _head(480, 700, 330, "neutral", back=True) + '</g></g>')


def hero_body(expr="neutral", sitting=False):
    """Full figure, origin at the feet, ~830 units tall."""
    g = []
    if sitting:
        g.append(f'<path d="M-40,-190 V-10 M40,-190 V-10" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>')
        up = 130
    else:
        g.append(f'<path d="M-40,-320 V-10 M40,-320 V-10" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>')
        up = 0
    g.append(f'<ellipse cx="-48" cy="-6" rx="34" ry="14" fill="{INK}"/><ellipse cx="48" cy="-6" rx="34" ry="14" fill="{INK}"/>')
    b = f'<g transform="translate({up and 0},{up})">'
    b += f'<rect x="-8" y="-600" width="16" height="50" fill="{INK}"/>'
    b += '<g class="hbody">' + _torso(0, -560, 220, 270, 6) + '</g>'
    b += '<g class="hhead">' + _head(0, -705, 132, expr) + '</g>'
    b += '</g>'
    return '<g class="hero">' + "".join(g) + b + '</g>'


# ------------------------------------------------------------------ roster for the roulette
def orlok():
    """Count Orlok (Nosferatu, 1922 - public domain)."""
    return ('<path d="M-82,-520 L-124,0 L124,0 L82,-520 Q0,-556 -82,-520z" fill="#16161c" stroke="#000" stroke-width="5"/>'
            '<path d="M-40,-510 L-46,-60 M40,-510 L46,-60" stroke="#26262e" stroke-width="5"/>'
            + "".join(f'<circle cx="{s*22}" cy="{-470 + k*48}" r="6" fill="#55555f"/>' for k in range(8) for s in (-1, 1)) +
            '<path d="M-60,-530 Q-120,-560 -96,-470 L-82,-520z M60,-530 Q120,-560 96,-470 L82,-520z" fill="#16161c"/>'
            '<path d="M-14,-540 L-10,-570 L10,-570 L14,-540z" fill="#cfcbb8"/>'
            '<g class="hd"><path d="M-54,-600 C-58,-700 58,-700 54,-600 C52,-560 30,-540 0,-538 C-30,-540 -52,-560 -54,-600z" fill="#d6d2bf" stroke="#111" stroke-width="5"/>'
            '<path d="M-52,-630 L-98,-690 L-48,-600z M52,-630 L98,-690 L48,-600z" fill="#cdc8b4" stroke="#111" stroke-width="4"/>'
            '<path d="M-42,-640 Q-24,-650 -8,-636 M8,-636 Q24,-650 42,-640" stroke="#111" stroke-width="7" fill="none"/>'
            '<ellipse cx="-24" cy="-622" rx="13" ry="10" fill="#1a1414"/><ellipse cx="24" cy="-622" rx="13" ry="10" fill="#1a1414"/>'
            '<circle class="glow" cx="-24" cy="-622" r="4" fill="#ffe9a8"/><circle class="glow" cx="24" cy="-622" r="4" fill="#ffe9a8"/>'
            '<path d="M0,-622 Q8,-590 -4,-576 Q4,-572 8,-578" stroke="#111" stroke-width="4" fill="none"/>'
            '<path d="M-14,-562 Q0,-568 14,-562" stroke="#3a2020" stroke-width="4" fill="none"/>'
            '<rect x="-8" y="-564" width="6" height="16" fill="#f4f0e0"/><rect x="2" y="-564" width="6" height="16" fill="#f4f0e0"/>'
            '<path d="M-40,-610 Q-46,-560 -30,-548 M40,-610 Q46,-560 30,-548" stroke="#a8a390" stroke-width="3" fill="none"/></g>'
            # claws raised in front of the chest
            '<g class="fx">' + "".join(f'<path d="M{sx*40},-420 C{sx*(46+k*8)},-470 {sx*(50+k*10)},-520 {sx*(58+k*12)},-560" stroke="#d6d2bf" stroke-width="7" fill="none" stroke-linecap="round"/>'
                      f'<path d="M{sx*(58+k*12)},-560 l{sx*6},-14" stroke="#3a3428" stroke-width="5" stroke-linecap="round"/>'
                      for sx in (-1, 1) for k in range(4)) +
            '<ellipse cx="-42" cy="-412" rx="18" ry="14" fill="#d6d2bf"/><ellipse cx="42" cy="-412" rx="18" ry="14" fill="#d6d2bf"/></g>')


def clown():
    """Original evil-clown design (not any film's clown)."""
    stripes = "".join(f'<rect x="{-100 + k*28}" y="-500" width="14" height="500" fill="#1d1430"/>' for k in range(8))
    cid = _id("clown")
    return (f'<clipPath id="{cid}"><path d="M-100,-500 L-110,-120 L-130,-10 L-20,-10 L0,-200 L20,-10 L130,-10 L110,-120 L100,-500z"/></clipPath>'
            '<path d="M-100,-500 L-110,-120 L-130,-10 L-20,-10 L0,-200 L20,-10 L130,-10 L110,-120 L100,-500z" fill="#6a2fa3" stroke="#111" stroke-width="5"/>'
            f'<g clip-path="url(#{cid})">{stripes}</g>'
            '<ellipse cx="-80" cy="2" rx="62" ry="18" fill="#2f9e44" stroke="#111" stroke-width="5"/><ellipse cx="80" cy="2" rx="62" ry="18" fill="#2f9e44" stroke="#111" stroke-width="5"/>'
            '<circle cx="0" cy="-420" r="12" fill="#f2c230" stroke="#111" stroke-width="3"/><circle cx="0" cy="-360" r="12" fill="#f2c230" stroke="#111" stroke-width="3"/>'
            '<path d="M-100,-490 L-150,-300 L-128,-292 L-90,-420z M100,-490 L150,-300 L128,-292 L90,-420z" fill="#6a2fa3" stroke="#111" stroke-width="4"/>'
            '<path d="M-150,-300 l-12,44 M-144,-296 l-2,48 M-136,-294 l8,44 M150,-300 l12,44 M144,-296 l2,48 M136,-294 l-8,44" stroke="#f4f4f0" stroke-width="10" stroke-linecap="round"/>'
            # yellow ruff
            + "".join(f'<circle cx="{-96 + k*24}" cy="{-500 + (6 if k % 2 else 0)}" r="20" fill="#f2c230" stroke="#111" stroke-width="3"/>' for k in range(9)) +
            # head
            '<g class="hd"><ellipse cx="0" cy="-590" rx="62" ry="74" fill="#f6f4ee" stroke="#111" stroke-width="5"/>'
            '<path d="M-60,-620 C-120,-680 -130,-560 -70,-580 C-120,-560 -110,-520 -60,-560z M60,-620 C120,-680 130,-560 70,-580 C120,-560 110,-520 60,-560z" fill="#3fbf5a" stroke="#111" stroke-width="4"/>'
            '<path d="M-36,-640 L-22,-600 L-36,-560 L-50,-600z M36,-640 L50,-600 L36,-560 L22,-600z" fill="#141018"/>'
            '<circle class="glow" cx="-36" cy="-602" r="6" fill="#ff3b30"/><circle class="glow" cx="36" cy="-602" r="6" fill="#ff3b30"/>'
            '<circle cx="0" cy="-580" r="14" fill="#e0241b" stroke="#111" stroke-width="3"/>'
            '<path d="M-52,-560 Q0,-500 52,-560 Q0,-530 -52,-560z" fill="#b5121b" stroke="#111" stroke-width="4"/>'
            + "".join(f'<path d="M{-40 + k*10},-556 l5,12 l5,-12z" fill="#fff"/>' for k in range(8)) + '</g>')


def nun():
    """Original demonic-nun design."""
    return ('<path d="M-70,-560 C-120,-420 -150,-180 -150,0 L150,0 C150,-180 120,-420 70,-560 Q0,-600 -70,-560z" fill="#121216" stroke="#000" stroke-width="5"/>'
            '<path d="M-150,0 C-120,-60 -100,-40 -80,0 M150,0 C120,-60 100,-40 80,0" stroke="#24242c" stroke-width="5" fill="none"/>'
            '<path d="M-86,-640 C-96,-520 -110,-470 -120,-420 L120,-420 C110,-470 96,-520 86,-640 Q0,-700 -86,-640z" fill="#0b0b0e"/>'
            '<g class="hd"><path d="M-58,-640 C-62,-580 -52,-530 -40,-510 L40,-510 C52,-530 62,-580 58,-640 Q0,-664 -58,-640z" fill="#f1efe9" stroke="#111" stroke-width="4"/>'
            '<path d="M-46,-626 C-48,-580 -36,-546 0,-536 C36,-546 48,-580 46,-626 Q0,-640 -46,-626z" fill="#c9c4bd"/>'
            '<path d="M-30,-620 l10,26 l-6,18 M24,-628 l-8,30" stroke="#6d665e" stroke-width="3" fill="none"/>'
            '<ellipse cx="-20" cy="-598" rx="13" ry="11" fill="#0b0b0e"/><ellipse cx="20" cy="-598" rx="13" ry="11" fill="#0b0b0e"/>'
            '<circle class="glow" cx="-20" cy="-598" r="5" fill="#ff3b30"/><circle class="glow" cx="20" cy="-598" r="5" fill="#ff3b30"/>'
            '<path d="M-22,-562 Q0,-546 22,-562 L18,-556 L12,-560 L6,-552 L0,-560 L-6,-552 L-12,-560 L-18,-556z" fill="#1a0a0c" stroke="#3a1a1a" stroke-width="2"/>'
            '<path d="M-58,-640 H58" stroke="#f1efe9" stroke-width="12"/></g>'
            # rosary
            + "".join(f'<circle cx="{-46 + k*10}" cy="{-500 + abs(k-4.5)*-6 + 60}" r="4" fill="#8a7d62"/>' for k in range(10)) +
            '<path d="M0,-428 V-388 M-12,-414 H12" stroke="#8a7d62" stroke-width="6"/>'
            '<path d="M-30,-470 Q0,-440 30,-470" stroke="#e9e5de" stroke-width="22" fill="none" stroke-linecap="round"/>')


def granny_type():
    """Original creepy-grandma design (nightgown, rolling pin)."""
    dots = "".join(f'<circle cx="{-70 + (k*37) % 140}" cy="{-420 + (k*53) % 380}" r="6" fill="#d9a7b2" opacity=".8"/>' for k in range(18))
    return ('<path d="M-60,-470 C-100,-300 -110,-150 -110,-20 L110,-20 C110,-150 100,-300 60,-470 Q0,-500 -60,-470z" fill="#a98089" stroke="#111" stroke-width="5"/>'
            + dots +
            '<path d="M-74,-470 Q0,-430 74,-470 L60,-380 Q0,-350 -60,-380z" fill="#7d7b80" stroke="#111" stroke-width="4"/>'
            '<path d="M-90,-20 h50 v18 h-56z M40,-20 h50 l6,18 h-56z" fill="#6a4c3a" stroke="#111" stroke-width="4"/>'
            '<path d="M-70,-450 L-130,-300 L-110,-290 L-60,-400z" fill="#a98089" stroke="#111" stroke-width="4"/>'
            '<ellipse cx="-122" cy="-292" rx="16" ry="14" fill="#e6dccf" stroke="#111" stroke-width="3"/>'
            '<g class="fx"><path d="M70,-450 L130,-560 L150,-548 L86,-420z" fill="#a98089" stroke="#111" stroke-width="4"/>'
            '<rect x="118" y="-680" width="26" height="150" rx="10" fill="#b07a47" stroke="#111" stroke-width="4" transform="rotate(18 131 -605)"/>'
            '<ellipse cx="138" cy="-556" rx="16" ry="14" fill="#e6dccf" stroke="#111" stroke-width="3"/></g>'
            # head (bent forward), bun, glasses
            '<g class="hd"><circle cx="-10" cy="-596" r="30" fill="#bfbcb6" stroke="#111" stroke-width="4"/>'
            '<path d="M-58,-540 C-60,-610 40,-620 42,-546 C40,-500 20,-474 -8,-472 C-38,-474 -56,-500 -58,-540z" fill="#e2d9cc" stroke="#111" stroke-width="5"/>'
            '<path d="M-60,-552 C-60,-600 40,-610 44,-552 C20,-580 -30,-580 -60,-552z" fill="#c9c6c0" stroke="#111" stroke-width="3"/>'
            '<circle cx="-28" cy="-530" r="15" fill="#f4f8ff" stroke="#2a2a2a" stroke-width="4"/><circle cx="14" cy="-530" r="15" fill="#f4f8ff" stroke="#2a2a2a" stroke-width="4"/>'
            '<path d="M-13,-530 H-1" stroke="#2a2a2a" stroke-width="4"/>'
            '<circle class="glow" cx="-28" cy="-530" r="5" fill="#0d0d10"/><circle class="glow" cx="14" cy="-530" r="5" fill="#0d0d10"/>'
            '<path d="M-36,-494 Q-8,-480 22,-494" stroke="#5a2a2a" stroke-width="4" fill="none"/>'
            '<path d="M-44,-508 l8,4 M30,-508 l-8,4 M-40,-552 q10,-4 20,0" stroke="#9a8f80" stroke-width="3" fill="none"/></g>')


def krampus():
    """Krampus (alpine folklore)."""
    fur = "".join(f'<path d="M{-110 + k*22},{-120 - (k % 3)*10} l10,40 l10,-40" fill="#3a2418"/>' for k in range(11))
    return ('<path d="M-100,-470 C-140,-300 -130,-140 -110,-100 L110,-100 C130,-140 140,-300 100,-470 Q0,-510 -100,-470z" fill="#4a2e1e" stroke="#111" stroke-width="5"/>'
            + fur +
            '<path d="M-70,-100 L-80,-20 L-50,0 L-30,-100z M70,-100 L80,-20 L50,0 L30,-100z" fill="#3a2418" stroke="#111" stroke-width="4"/>'
            '<path d="M-60,-6 h24 l-4,8 h-22z M50,-6 h24 l2,8 h-24z" fill="#111"/>'
            '<path d="M-120,-430 Q20,-300 120,-200 M-120,-280 Q0,-360 110,-420" stroke="#8d8f96" stroke-width="10" stroke-dasharray="16 6" fill="none"/>'
            '<path d="M100,-450 L150,-280 L132,-272 L86,-390z M-100,-450 L-150,-280 L-132,-272 L-86,-390z" fill="#4a2e1e" stroke="#111" stroke-width="4"/>'
            + "".join(f'<path d="M{-150 + k*4},-270 L{-176 + k*10},-140" stroke="#6b5136" stroke-width="4"/>' for k in range(6)) +
            '<g class="hd"><ellipse cx="0" cy="-560" rx="62" ry="70" fill="#5a2c22" stroke="#111" stroke-width="5"/>'
            '<path d="M-40,-610 C-110,-660 -130,-740 -90,-790 C-100,-720 -70,-680 -24,-630z M40,-610 C110,-660 130,-740 90,-790 C100,-720 70,-680 24,-630z" fill="#2b2420" stroke="#111" stroke-width="4"/>'
            '<path d="M-32,-588 L-8,-576 M32,-588 L8,-576" stroke="#111" stroke-width="6"/>'
            '<ellipse cx="-22" cy="-566" rx="12" ry="9" fill="#ffd23f"/><ellipse cx="22" cy="-566" rx="12" ry="9" fill="#ffd23f"/>'
            '<rect class="glow" x="-24" y="-574" width="4" height="16" fill="#111"/><rect class="glow" x="20" y="-574" width="4" height="16" fill="#111"/>'
            '<path d="M-30,-520 Q0,-500 30,-520 L24,-510 Q0,-496 -24,-510z" fill="#1a0a08"/>'
            '<path class="fx" d="M-6,-506 C-10,-470 10,-440 0,-400 C18,-440 16,-480 8,-506z" fill="#c22a3a" stroke="#5a0f18" stroke-width="3"/>'
            '<path d="M-26,-516 l4,12 l4,-12 M18,-516 l4,12 l4,-12" fill="#f4f0e0"/></g>')


def hachi():
    return ('<path d="M-70,-40 L-110,-560 Q0,-600 110,-560 L70,-40z" fill="#eeeeea" stroke="#111" stroke-width="6"/>'
            '<path d="M-60,-560 C-90,-450 -80,-360 -60,-300 L60,-300 C80,-360 90,-450 60,-560z" fill="#0b0b0f"/>'
            '<g class="hd"><ellipse cx="0" cy="-610" rx="56" ry="66" fill="#e8e4dc" stroke="#111" stroke-width="5"/>'
            '<ellipse cx="-20" cy="-616" rx="9" ry="12" fill="#111"/><ellipse cx="20" cy="-616" rx="9" ry="12" fill="#111"/>'
            '<circle class="glow" cx="-20" cy="-616" r="3" fill="#ff3b30"/><circle class="glow" cx="20" cy="-616" r="3" fill="#ff3b30"/>'
            '<path d="M-14,-582 Q0,-576 14,-582" stroke="#111" stroke-width="4" fill="none"/>'
            '<ellipse cx="0" cy="-660" rx="150" ry="26" fill="#f4f4f0" stroke="#111" stroke-width="5"/>'
            '<path d="M-60,-662 Q0,-760 60,-662z" fill="#f4f4f0" stroke="#111" stroke-width="5"/>'
            '<path d="M-56,-620 C-70,-520 -60,-460 -50,-440 M56,-620 C70,-520 60,-460 50,-440" stroke="#0b0b0f" stroke-width="22"/></g>'
            '<path d="M-30,-40 V0 M30,-40 V0" stroke="#111" stroke-width="14"/>')


def empty():
    return ('<path d="M-110,-20 C-140,-90 -60,-140 0,-120 C60,-150 140,-90 110,-20z" fill="#f3ead2" stroke="#111" stroke-width="6"/>'
            '<path d="M-44,-70 q12,8 24,0 M20,-70 q12,8 24,0" stroke="#111" stroke-width="5" fill="none"/>'
            '<text x="80" y="-150" font-family="Montserrat" font-weight="900" font-size="44" fill="#f3ead2">z</text>'
            '<text x="112" y="-196" font-family="Montserrat" font-weight="900" font-size="30" fill="#f3ead2">z</text>')


# pivot points (creature-local) for the head ("hd") and the extra part ("fx")
PIVOT = {
    "orlok": ((0, -545), (0, -410)),
    "clown": ((0, -520), None),
    "nonne": ((0, -520), None),
    "oma": ((-8, -478), (80, -440)),
    "krampus": ((0, -500), (0, -506)),
    "hachi": ((0, -560), None),
    "ko": ((0, -1150), None),
}
