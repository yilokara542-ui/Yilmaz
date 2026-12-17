"""Character art for the horror series: the player character and the roulette roster.

The player character is semi-realistic (human proportions, shaded skin, irises, nose, ears).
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


# ------------------------------------------------------------------ player character: close-up
def _eye(x, y, expr):
    """one eye in screen coordinates"""
    if expr == "relief":
        return (f'<path d="M{x-46},{y} Q{x},{y+20} {x+46},{y}" stroke="{OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                f'<path d="M{x-40},{y+14} Q{x},{y+30} {x+40},{y+14}" stroke="{SKIN_D}" stroke-width="5" fill="none" opacity=".6"/>')
    k = 1.22 if expr == "shock" else 1.0
    ir = 14 if expr == "shock" else 19
    dx = -15 if expr == "side" else 0
    dy = -4 if expr == "worried" else 0
    cid = _id("ec")
    w, h1, h2 = 48 * k, 34 * k, 28 * k
    sclera = f"M{x-w},{y} Q{x},{y-h1*2} {x+w},{y} Q{x},{y+h2*2} {x-w},{y}z"
    return (f'<clipPath id="{cid}"><path d="{sclera}"/></clipPath>'
            f'<path d="M{x-w+4},{y+10} Q{x},{y+h2*2+18} {x+w-4},{y+10}" stroke="{SKIN_D}" stroke-width="10" fill="none" opacity=".35"/>'
            f'<path d="{sclera}" fill="#fbf7f2"/>'
            f'<g clip-path="url(#{cid})">'
            f'<circle cx="{x+dx}" cy="{y+dy}" r="{ir}" fill="#6b4423" stroke="#2a170c" stroke-width="3"/>'
            f'<circle cx="{x+dx}" cy="{y+dy}" r="{ir*0.48:.1f}" fill="#0e0907"/>'
            f'<circle cx="{x+dx+6}" cy="{y+dy-6}" r="5" fill="#fff"/>'
            f'<path d="M{x-w},{y-h1*1.2} H{x+w} V{y-h1*0.55} Q{x},{y-h1*1.1} {x-w},{y-h1*0.55}z" fill="#000" opacity=".12"/></g>'
            f'<path d="{sclera}" fill="none" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M{x-w-3},{y+2} Q{x},{y-h1*2-6} {x+w+3},{y+2}" stroke="{OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>')


def _brows(expr):
    if expr in ("worried", "side"):
        l, r = (405, 712, 500, 678), (580, 678, 675, 712)
    elif expr == "shock":
        l, r = (405, 668, 500, 650), (580, 650, 675, 668)
    elif expr == "relief":
        l, r = (408, 700, 500, 696), (580, 696, 672, 700)
    else:
        l, r = (405, 700, 500, 690), (580, 690, 675, 700)
    return "".join(f'<path d="M{a},{b} Q{(a+c)/2},{min(b,d)-12} {c},{d}" stroke="{HAIR}" stroke-width="17" fill="none" stroke-linecap="round"/>'
                   for a, b, c, d in (l, r))


def _mouth(expr):
    if expr == "shock":
        return ('<ellipse cx="540" cy="992" rx="36" ry="48" fill="#3a1212" stroke="#5c2a20" stroke-width="5"/>'
                '<rect x="512" y="948" width="56" height="12" rx="4" fill="#f4efe8"/>'
                '<ellipse cx="540" cy="1022" rx="20" ry="10" fill="#9b4a48"/>')
    if expr == "relief":
        return '<ellipse cx="540" cy="985" rx="13" ry="15" fill="#4a1c18" stroke="#7a3a2a" stroke-width="4"/>'
    if expr in ("worried", "side"):
        return '<path d="M500,990 Q520,972 540,978 Q560,972 580,990" stroke="#8a4434" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return ('<path d="M498,978 Q540,992 582,978" stroke="#8a4434" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<path d="M515,1000 Q540,1010 565,1000" stroke="#c98a74" stroke-width="5" fill="none" opacity=".7"/>')


def hero_closeup(expr="neutral"):
    """Head-and-shoulders, drawn in screen coordinates (1080 x 1920)."""
    g = []
    # hoodie hood behind the neck, jacket
    g.append(f'<ellipse cx="540" cy="1215" rx="310" ry="105" fill="{HOODIE_D}" stroke="{OUT}" stroke-width="5"/>')
    g.append(f'<path d="M100,1920 L135,1360 Q160,1250 300,1210 L460,1175 L620,1175 L780,1210 Q920,1250 945,1360 L980,1920z" '
             f'fill="{JACKET}" stroke="{OUT}" stroke-width="6"/>')
    g.append(f'<path d="M135,1360 Q160,1250 300,1210 L330,1260 Q220,1300 200,1400 L180,1920 L100,1920z" fill="{JACKET_D}" opacity=".7"/>')
    g.append(f'<path d="M470,1190 Q540,1300 610,1190 L600,1920 L480,1920z" fill="{HOODIE}" stroke="{OUT}" stroke-width="5"/>')
    g.append('<path d="M508,1250 C505,1320 510,1380 506,1430 M572,1250 C575,1320 570,1380 574,1430" stroke="#eeeae4" stroke-width="9" stroke-linecap="round" fill="none"/>')
    g.append(f'<path d="M460,1176 Q420,1250 470,1340 L470,1920 M620,1176 Q660,1250 610,1340 L610,1920" stroke="{JACKET_D}" stroke-width="22" fill="none"/>')
    g.append('<path d="M478,1340 V1920 M602,1340 V1920" stroke="#9aa39a" stroke-width="4" stroke-dasharray="8 6"/>')
    g.append(f'<path d="M300,1210 Q330,1150 455,1150 M780,1210 Q750,1150 625,1150" stroke="{JACKET_D}" stroke-width="34" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M230,1500 Q260,1480 290,1520 M850,1500 Q820,1480 790,1520" stroke="{JACKET_D}" stroke-width="6" fill="none"/>')
    # neck
    g.append(f'<path d="M472,1000 L608,1000 L622,1210 Q540,1245 458,1210z" fill="{SKIN}" stroke="{OUT}" stroke-width="5"/>')
    g.append(f'<path d="M472,1030 Q540,1110 608,1030 L612,1090 Q540,1150 468,1090z" fill="{SKIN_D}" opacity=".7"/>')
    # ears
    for x, s in ((346, -1), (734, 1)):
        g.append(f'<ellipse cx="{x}" cy="800" rx="28" ry="52" fill="{SKIN}" stroke="{OUT}" stroke-width="5"/>'
                 f'<path d="M{x+8*s},{772} q{14*s},20 {2*s},52" stroke="{SKIN_D}" stroke-width="6" fill="none"/>')
    # head
    g.append(f'<path d="M345,760 C345,540 735,540 735,760 C735,905 690,1012 610,1066 Q540,1106 470,1066 C390,1012 345,905 345,760z" '
             f'fill="{SKIN}" stroke="{OUT}" stroke-width="6"/>')
    g.append(f'<path d="M660,600 C740,700 742,900 628,1050 Q712,880 660,600z" fill="{SKIN_D}" opacity=".55"/>')
    g.append(f'<path d="M420,900 Q450,940 490,930 M590,930 Q630,940 660,900" stroke="{SKIN_D}" stroke-width="10" fill="none" opacity=".35"/>')
    # hair
    g.append(f'<path d="M332,790 C295,560 420,440 565,448 C715,450 800,570 752,800 C742,720 722,668 696,640 '
             f'C668,690 600,704 556,660 C520,704 452,704 420,650 C394,690 368,736 332,790z" fill="{HAIR}" stroke="{OUT}" stroke-width="5"/>')
    g.append(f'<path d="M420,520 Q500,470 600,490 M450,560 Q540,520 650,560 M380,620 Q400,560 440,540" stroke="{HAIR_L}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    # face
    g.append(_brows(expr))
    g.append(_eye(452, 768, expr) + _eye(628, 768, expr))
    g.append(f'<path d="M540,790 Q530,850 516,884 Q540,902 566,886" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
             f'<path d="M552,800 Q570,850 566,880" stroke="{SKIN_D}" stroke-width="9" fill="none" opacity=".55"/>')
    g.append(_mouth(expr))
    if expr in ("worried", "side", "shock"):
        g.append('<path d="M728,628 q-20,32 0,44 q20,-12 0,-44z" fill="#b8e4ff" stroke="#3b6a8a" stroke-width="4"/>'
                 '<path d="M380,860 q-12,22 0,30 q12,-8 0,-30z" fill="#b8e4ff" stroke="#3b6a8a" stroke-width="3" opacity=".8"/>')
    return "".join(g)


def hero_back():
    """Back of the head and shoulders (for the hand-on-shoulder shot)."""
    g = []
    g.append(f'<path d="M-100,1920 L-60,1120 Q300,900 700,1010 Q1000,1090 1180,1300 L1180,1920z" fill="{JACKET}" stroke="{OUT}" stroke-width="10"/>')
    g.append(f'<path d="M120,1080 Q440,900 800,1030 Q700,1240 420,1220 Q200,1200 120,1080z" fill="{HOODIE}" stroke="{OUT}" stroke-width="8"/>')
    g.append(f'<path d="M180,1090 Q440,960 740,1050" stroke="{HOODIE_D}" stroke-width="16" fill="none"/>')
    g.append(f'<path d="M380,1000 L580,1000 L566,1090 L396,1090z" fill="{SKIN_D}" stroke="{OUT}" stroke-width="8"/>')
    for x in (160, 800):
        g.append(f'<ellipse cx="{x}" cy="730" rx="34" ry="62" fill="{SKIN}" stroke="{OUT}" stroke-width="8"/>')
    g.append(f'<path d="M150,720 C130,420 300,340 480,340 C660,340 830,420 810,720 C800,900 700,1030 480,1040 C260,1030 160,900 150,720z" '
             f'fill="{HAIR}" stroke="{OUT}" stroke-width="10"/>')
    for k in range(9):
        x = 230 + k * 62
        g.append(f'<path d="M{x},{420 + abs(4-k)*18} C{x+20},{620} {x-10},{820} {x+14},{990 - abs(4-k)*20}" stroke="{HAIR_L}" stroke-width="8" fill="none" opacity=".8"/>')
    return "".join(g)


# ------------------------------------------------------------------ player character: full body
def hero_body(expr="neutral", sitting=False):
    """Full figure, origin at the feet, ~830 units tall (human proportions)."""
    g = []
    if sitting:
        legs = (f'<path d="M-62,-250 L-20,-250 L-26,0 L-58,0z M20,-250 L62,-250 L58,0 L26,0z" fill="{JEANS}" stroke="{OUT}" stroke-width="5"/>'
                f'<path d="M-80,-300 H80 L72,-232 H-72z" fill="#2c4560" stroke="{OUT}" stroke-width="5"/>')
        up = 170
    else:
        legs = (f'<path d="M-66,-400 L-8,-400 L-16,0 L-54,0z M8,-400 L66,-400 L54,0 L16,0z" fill="{JEANS}" stroke="{OUT}" stroke-width="5"/>'
                f'<path d="M-20,-380 L-22,-200 M20,-380 L22,-200" stroke="#2c4560" stroke-width="5"/>')
        up = 0
    g.append(legs)
    g.append('<path d="M-82,0 Q-80,-30 -50,-30 L-12,-28 L-10,4 L-84,6z M82,0 Q80,-30 50,-30 L12,-28 L10,4 L84,6z" fill="#f1f1ee" stroke="#333" stroke-width="5"/>'
             '<path d="M-84,0 H-10 M84,0 H10" stroke="#9a9a9a" stroke-width="8"/>')
    b = f'<g transform="translate(0,{up})">'
    b += f'<ellipse cx="0" cy="-702" rx="96" ry="30" fill="{HOODIE_D}" stroke="{OUT}" stroke-width="4"/>'
    b += f'<path d="M-118,-690 Q-130,-560 -126,-420 L-96,-410 L-92,-600z M118,-690 Q130,-560 126,-420 L96,-410 L92,-600z" fill="{JACKET}" stroke="{OUT}" stroke-width="5"/>'
    b += f'<ellipse cx="-112" cy="-402" rx="18" ry="22" fill="{SKIN}" stroke="{OUT}" stroke-width="4"/><ellipse cx="112" cy="-402" rx="18" ry="22" fill="{SKIN}" stroke="{OUT}" stroke-width="4"/>'
    b += f'<path d="M-110,-690 Q-60,-716 0,-712 Q60,-716 110,-690 L104,-390 Q0,-374 -104,-390z" fill="{JACKET}" stroke="{OUT}" stroke-width="5"/>'
    b += f'<path d="M-26,-706 L26,-706 L20,-392 L-20,-392z" fill="{HOODIE}"/>'
    b += f'<path d="M-104,-410 Q0,-394 104,-410" stroke="{JACKET_D}" stroke-width="14" fill="none"/>'
    b += f'<rect x="-18" y="-746" width="36" height="44" fill="{SKIN_D}"/>'
    b += f'<ellipse cx="-50" cy="-790" rx="9" ry="16" fill="{SKIN}" stroke="{OUT}" stroke-width="3"/><ellipse cx="50" cy="-790" rx="9" ry="16" fill="{SKIN}" stroke="{OUT}" stroke-width="3"/>'
    b += f'<path d="M-48,-800 C-48,-860 48,-860 48,-800 C48,-760 30,-732 0,-730 C-30,-732 -48,-760 -48,-800z" fill="{SKIN}" stroke="{OUT}" stroke-width="4"/>'
    b += f'<path d="M-52,-790 C-62,-870 60,-880 52,-790 C46,-818 30,-826 16,-820 C6,-830 -20,-830 -28,-818 C-38,-826 -50,-812 -52,-790z" fill="{HAIR}" stroke="{OUT}" stroke-width="3"/>'
    dx = -5 if expr == "side" else 0
    b += f'<ellipse cx="{-18+dx}" cy="-790" rx="5" ry="6" fill="#1a0f09"/><ellipse cx="{18+dx}" cy="-790" rx="5" ry="6" fill="#1a0f09"/>'
    b += f'<path d="M-28,-806 L-10,-803 M10,-803 L28,-806" stroke="{HAIR}" stroke-width="5" stroke-linecap="round"/>'
    b += '<path d="M-10,-756 Q0,-752 10,-756" stroke="#8a4434" stroke-width="4" fill="none"/>'
    b += '</g>'
    return "".join(g) + b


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
    "ko": ((0, -585), None),
}
