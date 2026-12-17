"""Cutout-animation art for the film look (rigged parts with ids, parallax layers).

Every function returns SVG. Parts that move have ids built from a prefix:
  hero rig  : {p} (motion), {p}bd body, {p}hd head, {p}fc face, {p}al/{p}ar arms, {p}ll/{p}lr legs,
              expression groups {p}e_n/{p}e_w/{p}e_c, {p}b_n/{p}b_u, {p}m_n/{p}m_w/{p}m_o/{p}m_s, {p}sw
  monster   : {p} (motion), {p}bd, {p}hd, {p}fc, {p}al/{p}ar, {p}ll/{p}lr
  world     : {p}sky, {p}far, {p}mid, {p}fg (parallax layers), grass clumps class "gr"
"""
import random

INK = "#0b0b0e"
HEAD = "#f3f5fb"
HEAD_S = "#d6dcec"
SHIRT = "#7f9fd6"       # blue with light vertical stripes
SHIRT_D = "#6585bf"
STRIPE = "#c9d8f3"
CAP = "#1f2f73"
CAP_L = "#3448a0"

COAT = "#5c1218"        # very dark red coat ("long red coat" in the voice-over), reads almost black
COAT_D = "#3a0a0e"
SKIN_M = "#e9e4da"
HAT = "#17110f"

HERO_PIVOT = {"hd": (0, -430), "al": (-92, -400), "ar": (92, -400), "ll": (-34, -205), "lr": (34, -205)}
MON_PIVOT = {"hd": (0, -1150), "al": (-58, -1095), "ar": (58, -1095), "ll": (-20, -640), "lr": (20, -640)}


# ------------------------------------------------------------------ hero (cutout rig)
def _hero_face(p, expr):
    def vis(names):
        return "1" if expr in names else "0"
    g = [f'<g id="{p}fc">']
    # eyes
    g.append(f'<g id="{p}e_n" opacity="{vis(("neutral", "unsure", "fear"))}">'
             '<ellipse cx="-44" cy="-560" rx="11" ry="17" fill="#0b0b0e"/><ellipse cx="44" cy="-560" rx="11" ry="17" fill="#0b0b0e"/></g>')
    g.append(f'<g id="{p}e_w" opacity="{vis(("shock",))}">'
             '<circle cx="-46" cy="-562" r="22" fill="#fff" stroke="#0b0b0e" stroke-width="5"/><circle cx="-46" cy="-562" r="7" fill="#0b0b0e"/>'
             '<circle cx="46" cy="-562" r="22" fill="#fff" stroke="#0b0b0e" stroke-width="5"/><circle cx="46" cy="-562" r="7" fill="#0b0b0e"/></g>')
    g.append(f'<g id="{p}e_c" opacity="{vis(("closed", "relief"))}">'
             '<path d="M-58,-558 q14,8 28,0 M30,-558 q14,8 28,0" stroke="#0b0b0e" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    # brows
    g.append(f'<g id="{p}b_n" opacity="{vis(("neutral", "closed", "relief"))}">'
             '<path d="M-60,-596 L-30,-598 M30,-598 L60,-596" stroke="#0b0b0e" stroke-width="5" stroke-linecap="round"/></g>')
    g.append(f'<g id="{p}b_u" opacity="{vis(("unsure", "fear", "shock"))}">'
             '<path d="M-62,-598 L-28,-612 M28,-612 L62,-598" stroke="#0b0b0e" stroke-width="5" stroke-linecap="round"/></g>')
    # mouths
    g.append(f'<path id="{p}m_n" opacity="{vis(("neutral", "closed"))}" d="M-20,-506 H20" stroke="#0b0b0e" stroke-width="5" stroke-linecap="round"/>')
    g.append(f'<path id="{p}m_w" opacity="{vis(("unsure", "fear"))}" d="M-24,-506 q8,-7 16,0 q8,7 16,0 q8,-7 16,0" stroke="#0b0b0e" stroke-width="5" fill="none" stroke-linecap="round"/>')
    g.append(f'<ellipse id="{p}m_o" opacity="{vis(("shock",))}" cx="0" cy="-502" rx="15" ry="20" fill="#0b0b0e"/>')
    g.append(f'<circle id="{p}m_s" opacity="{vis(("relief",))}" cx="0" cy="-506" r="7" fill="none" stroke="#0b0b0e" stroke-width="5"/>')
    g.append('</g>')
    g.append(f'<path id="{p}sw" opacity="{vis(("fear", "shock"))}" d="M96,-640 q-14,22 0,30 q14,-8 0,-30z" fill="#bfe6ff" stroke="#0b0b0e" stroke-width="4"/>')
    return "".join(g)


def _stripes(x0, y0, x1, y1, step=22, w=5):
    return "".join(f'<rect x="{x}" y="{y0}" width="{w}" height="{y1-y0}" fill="{STRIPE}"/>' for x in range(int(x0) + 8, int(x1), step))


def hero(p, expr="neutral", sitting=False, hold=""):
    """Front view, origin at the feet, ~700 tall. Wrap in a static <g transform> to place it.
    hold: SVG hanging from the right hand (origin = hand), e.g. the lantern."""
    up = 95 if sitting else 0
    g = [f'<g id="{p}">']
    g.append('<ellipse cx="0" cy="4" rx="120" ry="16" fill="#000" opacity=".45"/>')
    # legs (pivot at the hips)
    llen = 205 - up
    for side, sx in (("ll", -34), ("lr", 34)):
        g.append(f'<g id="{p}{side}"><path d="M{sx},{-215+up} V-12" stroke="{INK}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="{sx + (8 if sx > 0 else -8)}" cy="-6" rx="22" ry="11" fill="{INK}"/></g>')
    g.append(f'<g transform="translate(0,{up})"><g id="{p}bd">')
    # back arm, torso, front arm
    def arm(side, sx, extra=""):
        s = 1 if sx > 0 else -1
        return (f'<g id="{p}{side}">{extra}<path d="M{sx},-405 L{sx + s*26},-235 L{sx + s*2},-230 L{sx - s*16},-395z" fill="{SHIRT}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                f'<path d="M{sx + s*4},-395 L{sx + s*18},-245" stroke="{STRIPE}" stroke-width="4"/>'
                f'<circle cx="{sx + s*14}" cy="-218" r="22" fill="{INK}"/></g>')
    g.append(arm("al", -92))
    cid = f"{p}tc"
    torso = "M-88,-420 Q-92,-436 -70,-438 L70,-438 Q92,-436 88,-420 L96,-215 L-96,-215z"
    g.append(f'<clipPath id="{cid}"><path d="{torso}"/></clipPath>'
             f'<path d="{torso}" fill="{SHIRT}"/>'
             f'<g clip-path="url(#{cid})">{_stripes(-96, -440, 96, -215)}'
             f'<path d="M30,-440 C60,-340 80,-260 96,-215 L96,-440z" fill="{SHIRT_D}" opacity=".45"/></g>'
             f'<path d="{torso}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-46,-438 L0,-392 L46,-438" fill="{HEAD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
             + "".join(f'<circle cx="0" cy="{y}" r="7" fill="{SHIRT_D}" stroke="{INK}" stroke-width="3"/>' for y in (-362, -312, -262)))
    g.append(arm("ar", 92, f'<g transform="translate(106,-218)">{hold}</g>' if hold else ""))
    # head
    g.append(f'<g id="{p}hd"><rect x="-6" y="-450" width="12" height="20" fill="{INK}"/>')
    hc = f"{p}hc"
    g.append(f'<clipPath id="{hc}"><circle cx="0" cy="-560" r="118"/></clipPath>'
             f'<circle cx="0" cy="-560" r="118" fill="{HEAD}"/>'
             f'<g clip-path="url(#{hc})"><ellipse cx="40" cy="-470" rx="150" ry="70" fill="{HEAD_S}" opacity=".8"/></g>'
             f'<circle cx="0" cy="-560" r="118" fill="none" stroke="{INK}" stroke-width="8"/>')
    g.append(_hero_face(p, expr))
    # cap (rounded band on top of the head)
    g.append(f'<rect x="-112" y="-712" width="224" height="66" rx="30" fill="{CAP}" stroke="{INK}" stroke-width="7"/>'
             f'<rect x="-84" y="-700" width="150" height="12" rx="6" fill="{CAP_L}"/>')
    g.append('</g></g></g></g>')
    return "".join(g)


def hero_back(p):
    """Back of head and shoulders, screen coords (hand-on-shoulder shot)."""
    cid = f"{p}bc"
    sh = "M-100,1920 L-60,1180 Q300,1000 700,1060 Q1000,1120 1180,1320 L1180,1920z"
    return (f'<g id="{p}"><clipPath id="{cid}"><path d="{sh}"/></clipPath><path d="{sh}" fill="{SHIRT}"/>'
            f'<g clip-path="url(#{cid})">{_stripes(-100, 1000, 1180, 1920, step=70, w=16)}</g>'
            f'<path d="{sh}" fill="none" stroke="{INK}" stroke-width="12"/>'
            f'<rect x="462" y="980" width="34" height="120" fill="{INK}"/>'
            f'<g id="{p}hd"><circle cx="480" cy="700" r="330" fill="{HEAD}" stroke="{INK}" stroke-width="16"/>'
            f'<path d="M180,720 Q480,860 780,720" stroke="{HEAD_S}" stroke-width="60" fill="none" opacity=".6"/>'
            f'<rect x="160" y="300" width="640" height="190" rx="86" fill="{CAP}" stroke="{INK}" stroke-width="16"/>'
            f'<rect x="230" y="330" width="420" height="30" rx="14" fill="{CAP_L}"/></g></g>')


# ------------------------------------------------------------------ the monster: very tall, thin, hat, mask
def monster(p, mask=True, silhouette=False):
    """Origin at the feet, ~1330 tall (almost twice the hero)."""
    dk = "#050507"
    coat = dk if silhouette else COAT
    coat_d = dk if silhouette else COAT_D
    skin = dk if silhouette else SKIN_M
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="150" ry="16" fill="#000" opacity=".5"/>']
    # legs: extremely long and thin, pivot at the hip (under the coat)
    for side, sx in (("ll", -20), ("lr", 20)):
        g.append(f'<g id="{p}{side}"><path d="M{sx},-640 L{sx*1.4},-330 L{sx*1.2},-26" stroke="{INK}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                 f'<path d="M{sx*1.2-14},-26 l34,0 l4,18 h-40z M{sx*1.2+16},-12 v16" fill="{coat_d}" stroke="{coat_d}" stroke-width="5"/></g>')
    g.append(f'<g id="{p}bd">')
    # back arm
    def arm(side, sx):
        s = 1 if sx > 0 else -1
        fingers = "".join(f'<path d="M{sx*1.45 + s*(k*6-8)},-430 l{s*(k*4-4)},70" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>' for k in range(4))
        return (f'<g id="{p}{side}"><path d="M{sx},-1100 L{sx*1.45},-440" stroke="{coat_d}" stroke-width="30" stroke-linecap="round"/>'
                f'<path d="M{sx},-1100 L{sx*1.45},-440" stroke="{coat}" stroke-width="18" stroke-linecap="round"/>'
                f'<ellipse cx="{sx*1.45}" cy="-432" rx="16" ry="22" fill="{skin}"/>{fingers}</g>')
    g.append(arm("al", -58))
    # long coat, narrow at the shoulders, flaring down to the knee
    g.append(f'<path d="M-62,-1110 Q0,-1135 62,-1110 L104,-560 Q0,-540 -104,-560z" fill="{coat}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M20,-1110 L60,-560 L104,-560 L62,-1110z" fill="{coat_d}" opacity=".8"/>'
             f'<path d="M0,-1100 L0,-552" stroke="{coat_d}" stroke-width="4"/>'
             f'<path d="M-40,-1116 L0,-1040 L40,-1116" fill="{coat_d}" stroke="{INK}" stroke-width="4"/>')
    g.append(arm("ar", 58))
    # head: long hair, pale mask-like face, deep black eye sockets, wide dark hat
    g.append(f'<g id="{p}hd" class="hd">'
             f'<path d="M-58,-1250 C-74,-1170 -66,-1110 -52,-1080 L-18,-1080 L-18,-1160 L18,-1160 L18,-1080 L52,-1080 C66,-1110 74,-1170 58,-1250z" fill="{dk}"/>'
             f'<path d="M-12,-1165 L-14,-1100 L14,-1100 L12,-1165z" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="0" cy="-1205" rx="44" ry="56" fill="{skin}" stroke="{INK}" stroke-width="5"/>')
    g.append(f'<g id="{p}fc">')
    if not silhouette:
        g.append('<ellipse cx="-17" cy="-1214" rx="13" ry="15" fill="#050507"/><ellipse cx="17" cy="-1214" rx="13" ry="15" fill="#050507"/>'
                 '<path d="M-30,-1232 Q-17,-1238 -6,-1230 M6,-1230 Q17,-1238 30,-1232" stroke="#9a948a" stroke-width="3" fill="none"/>')
        if mask:
            g.append('<path d="M-40,-1196 Q0,-1206 40,-1196 L34,-1162 Q0,-1150 -34,-1162z" fill="#f6f6f2" stroke="#111" stroke-width="3"/>'
                     '<path d="M-34,-1184 Q0,-1192 34,-1184 M-32,-1172 Q0,-1178 32,-1172" stroke="#cfcfc9" stroke-width="2" fill="none"/>')
        else:
            g.append(f'<path d="M-42,-1188 Q0,-1150 42,-1188" stroke="#b3121b" stroke-width="5" fill="none"/>')
    g.append('<circle class="glow" cx="-15" cy="-1216" r="3" fill="#fff"/><circle class="glow" cx="19" cy="-1216" r="3" fill="#fff"/></g>')
    g.append(f'<path d="M-46,-1240 C-44,-1300 44,-1300 46,-1240z" fill="{HAT}" stroke="{INK}" stroke-width="4"/>'
             f'<ellipse cx="0" cy="-1240" rx="118" ry="17" fill="{HAT}" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-44,-1250 H44" stroke="#3a2a22" stroke-width="7"/></g>')
    g.append('</g></g>')
    return "".join(g)


# ------------------------------------------------------------------ night world (side view, parallax layers)
def _tree(x, base, h, w, rnd, col):
    """tall tree silhouette with an irregular crown"""
    o = [f'<path d="M{x-w*0.07},{base} L{x-w*0.04},{base-h*0.75} L{x+w*0.04},{base-h*0.75} L{x+w*0.07},{base}z" fill="{col}"/>']
    for k in range(7):
        cx = x + rnd.uniform(-w * 0.35, w * 0.35)
        cy = base - h * rnd.uniform(0.6, 0.95)
        r = w * rnd.uniform(0.22, 0.38)
        o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="{col}"/>')
    return "".join(o)


def _grass(x0, x1, base, hmin, hmax, n, rnd, col, col2, cls=True, width=6):
    """grass clumps; each clump is its own group so it can sway"""
    o = []
    step = (x1 - x0) / n
    for k in range(n):
        cx = x0 + k * step + rnd.uniform(0, step)
        blades = []
        for b in range(rnd.randint(4, 7)):
            h = rnd.uniform(hmin, hmax)
            bx = cx + rnd.uniform(-width * 3, width * 3)
            lean = rnd.uniform(-0.35, 0.35) * h
            c = col if rnd.random() < 0.6 else col2
            blades.append(f'<path d="M{bx-width:.0f},{base} Q{bx+lean*0.3:.0f},{base-h*0.6:.0f} {bx+lean:.0f},{base-h:.0f} Q{bx+lean*0.2+width*0.6:.0f},{base-h*0.5:.0f} {bx+width:.0f},{base}z" fill="{c}"/>')
        o.append(f'<g{" class=" + chr(34) + "gr" + chr(34) if cls else ""}>{"".join(blades)}</g>')
    return "".join(o)


def _house(x, base, w, h, lit):
    o = [f'<path d="M{x},{base} V{base-h} L{x+w/2},{base-h-w*0.38} L{x+w},{base-h} V{base}z" fill="#0d1019"/>']
    for k in range(2):
        if lit[k]:
            wx = x + w * (0.22 + k * 0.38)
            o.append(f'<rect x="{wx:.0f}" y="{base-h*0.7:.0f}" width="{w*0.18:.0f}" height="{h*0.28:.0f}" fill="#ffcf6b"/>'
                     f'<circle cx="{wx+w*0.09:.0f}" cy="{base-h*0.56:.0f}" r="{w*0.35:.0f}" fill="#ffcf6b" opacity=".08"/>')
    return "".join(o)


def world(p, width=1800, horizon=1080, seed=1, bus_stop=True, lamp=True, lamp_x=None, stop_x=None, extra_mid="", fg_grass=True, dirt=False):
    """Side view of the country road at night. Returns (svg, info) with layer ids p+sky/far/mid/fg."""
    rnd = random.Random(seed)
    W = width
    x0 = -(W - 1080) // 2
    sky = [f'<g id="{p}sky"><rect x="{x0}" y="0" width="{W}" height="1920" fill="url(#nightsky)"/>']
    for _ in range(70):
        sx = rnd.uniform(x0, x0 + W); sy = rnd.uniform(60, horizon - 260)
        sky.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{rnd.choice((1.5, 2, 2.5, 3)):.1f}" fill="#e9eefc" opacity="{rnd.uniform(.3, .9):.2f}"/>')
    sky.append('<circle cx="820" cy="300" r="58" fill="#e9eefc" opacity=".9"/><circle cx="820" cy="300" r="190" fill="#9fb3ff" opacity=".07"/>'
               '<circle cx="820" cy="300" r="320" fill="#9fb3ff" opacity=".04"/></g>')
    far = [f'<g id="{p}far">']
    x = x0 - 100
    while x < x0 + W + 100:          # distant forest band
        h = rnd.uniform(140, 260); w = rnd.uniform(110, 190)
        far.append(_tree(x, horizon, h, w, rnd, "#080b14"))
        x += w * 0.55
    far.append(f'<rect x="{x0}" y="{horizon-20}" width="{W}" height="40" fill="#080b14"/>')
    for hx, hw, hh, lit in ((x0 + 180, 120, 80, (1, 0)), (x0 + W * 0.55, 150, 96, (1, 1)), (x0 + W * 0.8, 110, 70, (0, 1))):
        far.append(_house(hx, horizon + 6, hw, hh, lit))
    far.append(f'<rect x="{x0}" y="{horizon}" width="{W}" height="{1920-horizon}" fill="#0e1a14"/>')
    far.append(_grass(x0, x0 + W, horizon + 40, 20, 46, 40, rnd, "#1a2e22", "#22392a", cls=False, width=4))
    far.append('</g>')
    mid = [f'<g id="{p}mid">']
    mid.append(f'<rect x="{x0}" y="{horizon+40}" width="{W}" height="{1920-horizon-40}" fill="#142219"/>')
    # tall trees in the middle ground
    for tx in (x0 + 120, x0 + 420, x0 + W - 260):
        mid.append(_tree(tx, horizon + 160, rnd.uniform(900, 1100), rnd.uniform(300, 380), rnd, "#06080d"))
    # fence with thin wires
    fy = horizon + 260
    for k in range(int(W / 230) + 2):
        px = x0 + 40 + k * 230
        mid.append(f'<rect x="{px}" y="{fy-130}" width="18" height="140" fill="#2a241e" stroke="#0b0b0e" stroke-width="3"/>')
    mid.append(f'<path d="M{x0},{fy-110} H{x0+W} M{x0},{fy-60} H{x0+W}" stroke="#5a6478" stroke-width="2.5" opacity=".7"/>')
    mid.append(_grass(x0, x0 + W, fy + 20, 50, 110, 30, rnd, "#1f3a28", "#2b4a32", width=6))
    # road
    ry = horizon + 380
    if dirt:   # field path: packed earth with ruts
        mid.append(f'<rect x="{x0}" y="{ry}" width="{W}" height="230" fill="#3a2f24"/>'
                   f'<rect x="{x0}" y="{ry}" width="{W}" height="12" fill="#4c3d2d"/>'
                   f'<path d="M{x0},{ry+70} H{x0+W} M{x0},{ry+150} H{x0+W}" stroke="#2a2119" stroke-width="10" stroke-dasharray="90 30 140 40"/>')
        for k in range(int(W / 90)):
            mid.append(f'<ellipse cx="{x0 + 40 + k*90 + rnd.uniform(-20, 20):.0f}" cy="{ry + rnd.uniform(30, 200):.0f}" rx="{rnd.uniform(5, 12):.0f}" ry="4" fill="#5a4a38"/>')
    else:
        mid.append(f'<rect x="{x0}" y="{ry}" width="{W}" height="230" fill="#1b1f28"/>'
                   f'<rect x="{x0}" y="{ry}" width="{W}" height="10" fill="#2b303c"/>')
        for k in range(int(W / 160) + 1):
            mid.append(f'<rect x="{x0 + k*160}" y="{ry+110}" width="80" height="10" fill="#8a8670" opacity=".6"/>')
    info = {"ground": ry + 200, "road": ry, "fence": fy}
    if lamp:
        lx = lamp_x if lamp_x is not None else 160
        top = ry - 820
        mid.append(f'<g id="{p}lamp"><ellipse cx="{lx+150}" cy="{ry+40}" rx="300" ry="60" fill="url(#pool)"/>'
                   f'<path d="M{lx+130},{top+30} L{lx+170},{top+30} L{lx+420},{ry+40} L{lx-120},{ry+40}z" fill="url(#cone)" opacity=".45"/>'
                   f'<circle cx="{lx+150}" cy="{top+24}" r="150" fill="url(#lampglow)"/></g>'
                   f'<path d="M{lx},{ry+20} V{top} Q{lx},{top-30} {lx+40},{top-30} H{lx+150}" stroke="#2d323e" stroke-width="16" fill="none"/>'
                   f'<rect x="{lx+110}" y="{top-36}" width="80" height="22" rx="6" fill="#3a404d"/>')
        info["lamp"] = (lx + 150, top + 24)
    if bus_stop:
        bx = stop_x if stop_x is not None else 360
        by = ry + 190
        mid.append(f'<g id="{p}stop"><rect x="{bx}" y="{by-560}" width="520" height="26" fill="#2a2f3b" stroke="#0b0b0e" stroke-width="5"/>'
                   f'<rect x="{bx+20}" y="{by-534}" width="480" height="534" fill="#9fb6d8" opacity=".10" stroke="#5b6a80" stroke-width="4"/>'
                   f'<rect x="{bx+10}" y="{by-534}" width="14" height="534" fill="#2a2f3b"/><rect x="{bx+496}" y="{by-534}" width="14" height="534" fill="#2a2f3b"/>'
                   + "".join(f'<path d="M{bx+300+a},{by-430+b} l{c},{d}" stroke="#d6e2f2" stroke-width="3" opacity=".55"/>'
                             for a, b, c, d in ((0, 0, 30, 40), (40, 10, -20, 46), (80, -10, 34, 30), (130, 20, 10, 50), (20, 90, 28, -20), (90, 100, -30, 34)))
                   + f'<rect x="{bx+60}" y="{by-78}" width="400" height="20" rx="6" fill="#5a4636" stroke="#0b0b0e" stroke-width="4"/>'
                   f'<path d="M{bx+90},{by-58} V{by} M{bx+430},{by-58} V{by}" stroke="#2a2f3b" stroke-width="10"/>'
                   f'<path d="M{bx+560},{by} V{by-640}" stroke="#2a2f3b" stroke-width="12"/>'
                   f'<circle cx="{bx+560}" cy="{by-670}" r="40" fill="#e9edf5" stroke="#0b0b0e" stroke-width="6"/>'
                   f'<text x="{bx+560}" y="{by-656}" font-family="Montserrat" font-weight="900" font-size="40" text-anchor="middle" fill="#0b0b0e">9</text></g>')
        info["bench"] = (bx + 260, by)
        info["stop"] = bx
    mid.append(extra_mid)
    mid.append('</g>')
    fg = [f'<g id="{p}fg">']
    if fg_grass:
        fg.append(_grass(x0 - 200, x0 + W + 200, 1940, 160, 340, 18, rnd, "#0c1a12", "#10231a", width=12))
        # an overhanging branch in the top corner
        fg.append(f'<path d="M{x0-40},180 C{x0+200},150 {x0+360},230 {x0+520},210 C{x0+380},250 {x0+220},230 {x0-40},260z" fill="#030406"/>'
                  + "".join(f'<ellipse cx="{x0 + 120 + k*80}" cy="{205 + (k % 2) * 30}" rx="46" ry="18" fill="#030406" transform="rotate({-20 + k*9} {x0 + 120 + k*80} {205 + (k % 2) * 30})"/>' for k in range(5)))
    fg.append('</g>')
    return "".join(sky) + "".join(far) + "".join(mid) + "".join(fg), info


def tree_wipe(p):
    """a big tree trunk that passes in front of the camera (transition)"""
    return (f'<g id="{p}"><rect x="0" y="-100" width="760" height="2200" fill="#020203"/>'
            '<path d="M760,-100 C700,500 820,1200 760,2100 L860,2100 C900,1200 800,500 880,-100z" fill="#020203"/>'
            '<path d="M120,-100 C100,600 140,1300 110,2100" stroke="#0c0d12" stroke-width="30" fill="none"/>'
            '<path d="M420,-100 C440,700 400,1300 430,2100" stroke="#0c0d12" stroke-width="18" fill="none"/></g>')


# ------------------------------------------------------------------ THE SLEEPWALKER (Nutzer-Design 17.12.2026)
# gleiche Rig-Ids und Drehpunkte wie hero() (HERO_PIVOT, Ausdrucks-Gruppen), also überall austauschbar.
# Stil: großer runder weißer Kopf, kleine schwarze Ovalaugen, müder neutraler Blick, dünne schwarze Arme und Beine,
# rot gestreifter Pyjama, rote Schlafmütze mit Bommel, rote Hausschuhe. Flach, saubere schwarze Kontur, KEINE Schatten.
SW_RED, SW_STRIPE, SW_RED_D, SW_POM = "#d0313b", "#f6d4d2", "#a8222b", "#f6f1ea"


def _sw_stripes(x0, y0, x1, y1, step=26, w=8):
    return "".join(f'<rect x="{x}" y="{y0}" width="{w}" height="{y1-y0}" fill="{SW_STRIPE}"/>' for x in range(int(x0) + 10, int(x1), step))


def sleepwalker(p, expr="neutral", sitting=False, hold=""):
    """Front view, origin at the feet, ~760 tall incl. cap. Same rig as hero(): {p}ll/lr/bd/al/ar/hd/fc + expression groups."""
    up = 95 if sitting else 0
    g = [f'<g id="{p}">', '<ellipse cx="0" cy="4" rx="110" ry="14" fill="#000" opacity=".4"/>']
    for side, sx in (("ll", -34), ("lr", 34)):
        s = 1 if sx > 0 else -1
        g.append(f'<g id="{p}{side}"><path d="M{sx},{-215+up} V-22" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M{sx - 26 + s*8},-4 Q{sx - 28 + s*8},-34 {sx + s*8},-34 Q{sx + 32 + s*8},-34 {sx + 30 + s*8},-4z" fill="{SW_RED}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{sx - 20 + s*8},-24 Q{sx + s*8},-32 {sx + 22 + s*8},-24" stroke="{SW_POM}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    g.append(f'<g transform="translate(0,{up})"><g id="{p}bd">')

    def arm(side, sx, extra=""):
        s = 1 if sx > 0 else -1
        cid = f"{p}{side}c"
        sleeve = f"M{sx - s*16},-420 L{sx + s*10},-424 L{sx + s*30},-330 L{sx - s*2},-322z"
        return (f'<g id="{p}{side}">{extra}'
                f'<path d="M{sx + s*12},-330 L{sx + s*18},-230" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
                f'<circle cx="{sx + s*18}" cy="-222" r="18" fill="{INK}"/>'
                f'<clipPath id="{cid}"><path d="{sleeve}"/></clipPath><path d="{sleeve}" fill="{SW_RED}"/>'
                f'<g clip-path="url(#{cid})">{_sw_stripes(sx - 40, -430, sx + 40, -315, step=22, w=7)}</g>'
                f'<path d="{sleeve}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>')
    g.append(arm("al", -92))
    cid = f"{p}tc"
    torso = "M-84,-424 Q-88,-438 -66,-440 L66,-440 Q88,-438 84,-424 L92,-205 L-92,-205z"
    g.append(f'<clipPath id="{cid}"><path d="{torso}"/></clipPath><path d="{torso}" fill="{SW_RED}"/>'
             f'<g clip-path="url(#{cid})">{_sw_stripes(-96, -442, 96, -205)}</g>'
             f'<path d="{torso}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-44,-440 L-6,-396 L-22,-440z M44,-440 L6,-396 L22,-440z" fill="{SW_RED_D}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
             + "".join(f'<circle cx="0" cy="{y}" r="7" fill="{SW_POM}" stroke="{INK}" stroke-width="3"/>' for y in (-356, -306, -256)))
    g.append(arm("ar", 92, f'<g transform="translate(110,-222)">{hold}</g>' if hold else ""))
    # head: plain white circle, no shading
    g.append(f'<g id="{p}hd"><rect x="-6" y="-452" width="12" height="20" fill="{INK}"/>'
             f'<circle cx="0" cy="-560" r="118" fill="{HEAD}" stroke="{INK}" stroke-width="6"/>')
    face = _hero_face(p, expr)
    # tired: heavy upper lids over the small oval eyes + faint bags
    lids = (f'<path d="M-58,-578 H-30 V-561 H-58z M30,-578 H58 V-561 H30z" fill="{HEAD}"/>'
            f'<path d="M-59,-561 H-29 M29,-561 H59" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M-54,-536 q10,5 20,0 M34,-536 q10,5 20,0" stroke="#9aa2b8" stroke-width="3" fill="none" stroke-linecap="round"/>')
    face = face.replace('<ellipse cx="44" cy="-560" rx="11" ry="17" fill="#0b0b0e"/></g>',
                        '<ellipse cx="44" cy="-560" rx="11" ry="17" fill="#0b0b0e"/>' + lids + '</g>', 1)
    g.append(face)
    # red striped sleeping cap: soft cone flopping down to the side (no fur brim), small pom-pom at the tip
    cc = f"{p}cc"
    cone = "M-112,-640 C-120,-770 60,-800 140,-740 C190,-704 214,-640 210,-590 L186,-592 C180,-650 150,-690 110,-690 L108,-640z"
    g.append(f'<g id="{p}cap"><clipPath id="{cc}"><path d="{cone}"/></clipPath><path d="{cone}" fill="{SW_RED}"/>'
             f'<g clip-path="url(#{cc})">' + "".join(f'<path d="M{x},-820 L{x + 90},-560" stroke="{SW_STRIPE}" stroke-width="12"/>' for x in range(-150, 240, 46)) + '</g>'
             f'<path d="{cone}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<rect x="-116" y="-662" width="232" height="38" rx="16" fill="{SW_RED_D}" stroke="{INK}" stroke-width="6"/>'
             f'<circle id="{p}pom" cx="198" cy="-578" r="17" fill="{SW_STRIPE}" stroke="{INK}" stroke-width="5"/></g>')
    g.append('</g></g></g></g>')
    return "".join(g)
