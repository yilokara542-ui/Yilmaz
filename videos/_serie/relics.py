"""THE LAST NIGHT – die 20 Gegenstände der festen Inventar-Datenbank (db20/items.json), EINE Zeichnung pro Gegenstand.

draw(key, p) -> SVG-Gruppe id=p, Mitte (0,0), passt in ein Feld von ca. 300 x 300.
Teile für die Animation: {p}fx = Aktivierungseffekt (startet unsichtbar, opacity 0), dazu je Gegenstand eigene Teile
(Sand, Zeiger, Nadel, Flamme …). cell(key) = Karte für den Designbogen.
"""
from beasts import P, SH, HL, L, ST, eye, INK


def hourglass(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle r="170" fill="none" stroke="#ffd36a" stroke-width="8"/><circle r="140" fill="#ffd36a" opacity=".12"/></g>'
            + P("M-90,-140 L90,-140 L90,-116 L-90,-116z", "#5a3a22") + P("M-90,140 L90,140 L90,116 L-90,116z", "#5a3a22")
            + P("M-80,-116 L-80,116 L-66,116 L-66,-116z", "#b8873a", 4) + P("M80,-116 L80,116 L66,116 L66,-116z", "#b8873a", 4)
            + P("M-56,-110 Q-56,-30 -8,0 Q-56,30 -56,110 L56,110 Q56,30 8,0 Q56,-30 56,-110z", "#cfe6f2", 4, 'fill-opacity=".35"')
            + f'<g id="{p}st"><path d="M-40,-80 L40,-80 Q30,-30 0,-6 Q-30,-30 -40,-80z" fill="#f2c24a"/></g>'
            + f'<g id="{p}sb"><path d="M-48,104 L48,104 Q20,60 0,58 Q-20,60 -48,104z" fill="#f2c24a"/></g>'
            + ST("M0,-6 L0,58", "#f2c24a", 4) + ST("M-30,-96 l18,24 l-8,14", INK, 2) + HL("M30,-104 Q46,-60 20,-20 Q34,-60 24,-100z", "#fff", .5) + '</g>')


def flashlight(p):
    return (f'<g id="{p}" transform="rotate(-30)">' + f'<g id="{p}fx" opacity="0"><path d="M0,-120 L-150,-420 L150,-420z" fill="#fff6c8" opacity=".35"/></g>'
            + P("M-40,-120 L40,-120 L52,-60 L-52,-60z", "#f2c230") + f'<ellipse cx="0" cy="-120" rx="40" ry="10" fill="#fff6c8" stroke="{INK}" stroke-width="4"/>'
            + P("M-30,-60 L30,-60 L30,140 Q0,150 -30,140z", "#1d1f24") + HL("M10,-60 L24,-60 L24,138 L10,140z", "#fff", .12)
            + "".join(f'<rect id="{p}b{k}" x="-14" y="{20 + k * 24}" width="28" height="16" fill="#4dff88" stroke="{INK}" stroke-width="3"/>' for k in range(3))
            + f'<rect x="-12" y="-20" width="24" height="20" fill="#c84f3c" stroke="{INK}" stroke-width="3"/>' + '</g>')


def amulet(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle r="160" fill="#9fdcff" opacity=".18" stroke="#9fdcff" stroke-width="6"/></g>'
            + ST("M-60,-150 Q0,-60 60,-150", "#6a4a2a", 8)
            + P("M0,-80 C70,-80 90,-20 90,20 C90,80 50,110 0,110 C-50,110 -90,80 -90,20 C-90,-20 -70,-80 0,-80z", "#a8acb4")
            + P("M0,-40 C40,-40 50,0 50,20 C50,56 30,70 0,70 C-30,70 -50,56 -50,20 C-50,0 -40,-40 0,-40z", "#cfd4dc", 4)
            + f'<g id="{p}gm">{eye(0, 16, 22, "#7ec8ff", "#e8f8ff")}</g>'
            + "".join(ST(f"M{x},{y} l{dx},{dy}", "#6a6e76", 3) for x, y, dx, dy in ((-74, 0, 14, 0), (74, 0, -14, 0), (0, 96, 0, -14)))
            + f'<circle cx="0" cy="-86" r="12" fill="none" stroke="#a8acb4" stroke-width="7"/>' + '</g>')


def mirror(p):
    return (f'<g id="{p}" transform="rotate(14)">' + f'<g id="{p}fx" opacity="0"><ellipse cx="0" cy="-50" rx="130" ry="150" fill="#fff" opacity=".15"/></g>'
            + P("M-20,60 L20,60 L16,170 Q0,180 -16,170z", "#4a2e1c")
            + P("M0,-170 C80,-170 96,-100 96,-50 C96,10 60,60 0,60 C-60,60 -96,10 -96,-50 C-96,-100 -80,-170 0,-170z", "#c0c4cc")
            + f'<ellipse cx="0" cy="-54" rx="80" ry="100" fill="#3a4c66" stroke="{INK}" stroke-width="4"/>'
            + f'<g id="{p}rf"><path d="M-50,-120 L-20,-120 L-60,20 L-80,10z" fill="#fff" opacity=".35"/></g>'
            + f'<g id="{p}in" opacity="0"></g>'
            + ST("M50,-130 L30,-96 L44,-80", "#e8f0ff", 3) + '</g>')


def radio(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0">' + "".join(f'<path d="M{50 + k * 22},-210 q{30 + k * 10},{-20 - k * 6} {60 + k * 22},0" stroke="#4dff88" stroke-width="6" fill="none"/>' for k in range(3)) + '</g>'
            + L("M50,-80 L56,-210", "#202328", 10) + f'<circle cx="56" cy="-214" r="10" fill="#202328"/>'
            + P("M-80,-90 Q-80,-110 -60,-110 L60,-110 Q80,-110 80,-90 L80,150 Q80,166 60,166 L-60,166 Q-80,166 -80,150z", "#e86a1e")
            + SH("M-80,-90 L-60,-90 L-60,166 Q-80,166 -80,150z", .25)
            + P("M-56,-80 L56,-80 L56,-10 L-56,-10z", "#0d1a12", 4)
            + f'<g id="{p}ds"><path d="M-46,-44 L-30,-44 L-24,-62 L-14,-28 L-4,-56 L6,-36 L16,-44 L46,-44" stroke="#4dff88" stroke-width="4" fill="none"/></g>'
            + "".join(f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="#2a1408"/>' for x in (-50, -26, -2, 22) for y in (20, 44, 68, 92))
            + P("M-30,124 L30,124 L30,146 L-30,146z", "#2a1408", 3) + f'<circle cx="60" cy="-100" r="8" fill="#ff2a2a"/>' + '</g>')


def energy_crystal(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle r="170" fill="#4fe0d0" opacity=".2"/>' + "".join(ST(f"M0,0 L{x},{y}", "#bffff6", 4) for x, y in ((150, -60), (-140, -80), (100, 120), (-110, 110))) + '</g>'
            + P("M-60,90 L60,90 L50,150 L-50,150z", "#5a5f66") + P("M-14,150 L14,150 L14,176 L-14,176z", "#c9a24a", 3)
            + f'<g id="{p}cr">' + P("M0,-160 L56,-80 L56,60 L0,110 L-56,60 L-56,-80z", "#4fe0d0") + P("M0,-160 L0,110 L-56,60 L-56,-80z", "#2ab8a8", 4)
            + HL("M8,-130 L40,-80 L40,20 L14,-40z", "#fff", .5) + f'<circle r="40" fill="#bffff6" opacity=".45"/>' + '</g>' + '</g>')


def old_key(p):
    return (f'<g id="{p}" transform="rotate(-35)">' + f'<g id="{p}fx" opacity="0"><circle cx="0" cy="120" r="50" fill="#ffcf60" opacity=".5"/></g>'
            + f'<circle cx="0" cy="-110" r="56" fill="none" stroke="{INK}" stroke-width="30"/><circle cx="0" cy="-110" r="56" fill="none" stroke="#6a5a44" stroke-width="20"/>'
            + f'<circle cx="0" cy="-110" r="22" fill="none" stroke="#6a5a44" stroke-width="10"/>'
            + P("M-12,-56 L12,-56 L12,140 L-12,140z", "#6a5a44") + P("M12,90 L50,90 L50,110 L36,110 L36,126 L50,126 L50,140 L12,140z", "#6a5a44")
            + HL("M2,-50 L8,-50 L8,136 L2,136z", "#fff", .2)
            + f'<g id="{p}tg"><path d="M40,-150 L120,-190 L140,-150 L60,-110z" fill="#e9e0c8" stroke="{INK}" stroke-width="3"/>'
            + f'<text x="92" y="-148" font-family="Montserrat,Arial" font-weight="900" font-size="22" text-anchor="middle" fill="{INK}" transform="rotate(-26 92 -150)">K-00</text></g>' + '</g>')


def energy_drink(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle r="160" fill="#7dff6a" opacity=".16"/></g>'
            + P("M-26,-160 L26,-160 L26,-120 L-26,-120z", "#a87a4a") + P("M-20,-120 L20,-120 L20,-80 Q70,-60 70,10 L70,130 Q70,160 40,160 L-40,160 Q-70,160 -70,130 L-70,10 Q-70,-60 -20,-80z", "#cfe6f2", 4, 'fill-opacity=".35"')
            + f'<g id="{p}lq"><path d="M-64,0 Q0,-14 64,0 L64,128 Q64,152 40,152 L-40,152 Q-64,152 -64,128z" fill="#7dff6a" opacity=".85"/></g>'
            + f'<circle cx="-20" cy="60" r="8" fill="#eaffd8" opacity=".8"/><circle cx="14" cy="100" r="6" fill="#eaffd8" opacity=".8"/>'
            + HL("M30,-60 Q60,-30 60,20 L52,20 Q52,-30 26,-56z", "#fff", .5)
            + P("M-50,40 L50,40 L50,90 L-50,90z", "#f4f0e4", 3) + ST("M-30,66 L-10,66 L0,50 L10,80 L20,66 L30,66", "#2a8a2a", 4) + '</g>')


def compass(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle r="170" fill="#ff5a5a" opacity=".12"/></g>'
            + P("M-120,-60 Q-130,-150 0,-160 Q130,-150 120,-60 L110,-50 Q0,-140 -110,-50z", "#8a6a2a")
            + f'<circle r="120" fill="#b8873a" stroke="{INK}" stroke-width="5"/><circle r="96" fill="#f0e6cc" stroke="{INK}" stroke-width="4"/>'
            + "".join(ST(f"M0,-92 L0,-76", INK, 4).replace('d="', f'transform="rotate({a})" d="') for a in range(0, 360, 30))
            + f'<text x="0" y="-52" font-family="Montserrat,Arial" font-weight="900" font-size="26" text-anchor="middle" fill="{INK}">N</text>'
            + f'<g id="{p}nd"><path d="M0,-80 L14,0 L0,80 L-14,0z" fill="#c41e2e" stroke="{INK}" stroke-width="3"/><path d="M0,0 L14,0 L0,80 L-14,0z" fill="#e8e0d0" stroke="{INK}" stroke-width="3"/>'
            + f'<circle r="10" fill="#b8873a" stroke="{INK}" stroke-width="3"/></g>'
            + f'<circle cx="0" cy="-130" r="14" fill="#b8873a" stroke="{INK}" stroke-width="4"/>' + '</g>')


def stopwatch(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0">' + "".join(f'<path d="M{s * 130},-40 q{s * 20},40 0,80" stroke="#ff5a5a" stroke-width="6" fill="none"/>' for s in (-1, 1)) + '</g>'
            + P("M-20,-160 L20,-160 L20,-130 L-20,-130z", "#c0c4cc") + P("M70,-120 L100,-150 L116,-134 L86,-104z", "#c0c4cc")
            + f'<circle r="120" fill="#c0c4cc" stroke="{INK}" stroke-width="5"/><circle r="98" fill="#f4f6f8" stroke="{INK}" stroke-width="4"/>'
            + "".join(ST("M0,-94 L0,-80", INK, 4).replace('d="', f'transform="rotate({a})" d="') for a in range(0, 360, 30))
            + f'<g id="{p}hd"><path d="M-4,10 L0,-86 L4,10z" fill="#c41e2e" stroke="{INK}" stroke-width="2"/></g>'
            + f'<circle r="9" fill="#c41e2e" stroke="{INK}" stroke-width="3"/>'
            + f'<text id="{p}tx" x="0" y="54" font-family="Montserrat,Arial" font-weight="900" font-size="26" text-anchor="middle" fill="#c41e2e">00:30</text>' + '</g>')


def ghost_lantern(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle r="180" fill="#8ad8ff" opacity=".18"/></g>'
            + f'<path d="M-30,-160 Q0,-200 30,-160" stroke="{INK}" stroke-width="14" fill="none"/><path d="M-30,-160 Q0,-200 30,-160" stroke="#3a3e46" stroke-width="7" fill="none"/>'
            + P("M-70,-140 L70,-140 L56,-110 L-56,-110z", "#2a2d33")
            + P("M-56,-110 L56,-110 L66,100 L-66,100z", "#7ac0a0", 4, 'fill-opacity=".35"')
            + f'<g id="{p}fl"><path d="M0,-60 Q40,0 20,50 Q0,70 -20,50 Q-40,0 0,-60z" fill="#8ad8ff"/><path d="M0,-10 Q14,20 6,44 Q0,50 -6,44 Q-14,20 0,-10z" fill="#e8f8ff"/></g>'
            + "".join(ST(f"M{x},-110 L{x * 1.18},100", "#2a2d33", 10) for x in (-56, 0, 56))
            + P("M-80,100 L80,100 L70,140 L-70,140z", "#2a2d33") + HL("M30,-100 L46,-100 L54,90 L40,90z", "#fff", .25) + '</g>')


def polaroid(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle cx="70" cy="-60" r="200" fill="#fff" opacity=".7"/></g>'
            + f'<g id="{p}ph" opacity="0"><rect x="-70" y="60" width="140" height="160" fill="#f4f2ee" stroke="{INK}" stroke-width="4"/><rect id="{p}pi" x="-56" y="74" width="112" height="104" fill="#2a2d33"/></g>'
            + P("M-140,-90 L140,-90 L140,80 L-140,80z", "#f2f0ea") + P("M-140,-140 L60,-140 L80,-90 L-140,-90z", "#e2e0da")
            + "".join(f'<rect x="-140" y="{-60 + k * 12}" width="280" height="10" fill="{c}"/>' for k, c in enumerate(("#e84a3a", "#f2a23a", "#f2d23a", "#4ab84a", "#3a8ae8")))
            + f'<circle cx="0" cy="10" r="58" fill="#2a2d33" stroke="{INK}" stroke-width="5"/><circle cx="0" cy="10" r="38" fill="#0a0c10"/><circle cx="12" cy="-2" r="10" fill="#fff" opacity=".5"/>'
            + P("M70,-130 L126,-130 L126,-100 L70,-100z", "#cfd4dc", 4) + f'<rect x="-110" y="-128" width="30" height="20" fill="#e84a3a" stroke="{INK}" stroke-width="3"/>'
            + P("M-100,70 L100,70 L100,84 L-100,84z", "#1a1a1a", 3) + '</g>')


def silver_bell(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0">' + "".join(f'<circle cx="0" cy="40" r="{110 + k * 40}" fill="none" stroke="#e8f0ff" stroke-width="5" opacity="{.7 - k * .2}"/>' for k in range(3)) + '</g>'
            + f'<g id="{p}bl">' + P("M-20,-160 L20,-160 L16,-90 L-16,-90z", "#7a1a22")
            + P("M0,-100 C60,-100 80,-40 84,40 Q90,90 110,100 L-110,100 Q-90,90 -84,40 C-80,-40 -60,-100 0,-100z", "#c8ccd4")
            + SH("M-84,40 C-80,-40 -60,-100 0,-100 C-40,-80 -54,-30 -56,40 Q-60,86 -76,100 L-110,100 Q-90,90 -84,40z", .2)
            + HL("M30,-90 Q66,-60 70,30 Q52,-40 26,-80z", "#fff", .6) + ST("M-60,40 Q0,56 60,40", "#8a8e98", 4)
            + f'<circle cx="0" cy="116" r="18" fill="#a8acb4" stroke="{INK}" stroke-width="4"/>' + '</g>' + '</g>')


def blood_crystal(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle cy="30" r="150" fill="#ff2a3a" opacity=".18"/><circle cy="30" r="90" fill="#ff2a3a" opacity=".2"/></g>'
            + ST("M-70,-170 Q0,-110 70,-170", "#8a8e98", 5) + P("M-16,-130 L16,-130 L16,-110 L-16,-110z", "#8a8e98", 4)
            + f'<g id="{p}cr">' + P("M0,-110 L54,-20 L30,150 L0,180 L-30,150 L-54,-20z", "#8a1020") + P("M0,-110 L0,180 L-30,150 L-54,-20z", "#5a0812", 4)
            + f'<ellipse id="{p}co" cx="0" cy="30" rx="18" ry="40" fill="#ff4a5a"/>' + HL("M10,-80 L40,-20 L24,80 L14,0z", "#fff", .4) + '</g>' + '</g>')


def music_box(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0">' + "".join(f'<text x="{x}" y="{y}" font-size="48" fill="#ffd36a" font-family="Arial">{n}</text>' for x, y, n in ((-110, -150, "♪"), (60, -190, "♫"), (100, -110, "♪"))) + '</g>'
            + P("M-120,-20 L120,-20 L120,120 L-120,120z", "#6a3a22") + P("M-120,-20 L120,-20 L100,-60 L-100,-60z", "#8a4a2a")
            + SH("M-120,-20 L-90,-20 L-90,120 L-120,120z", .25) + ST("M-110,40 L110,40", "#c9a24a", 5) + ST("M-110,100 L110,100", "#c9a24a", 5)
            + f'<g id="{p}dc"><circle cx="0" cy="-74" r="30" fill="#c9a24a" opacity=".4"/>' + L("M0,-70 L0,-120", "#f0e6cc", 6, 3)
            + f'<circle cx="0" cy="-130" r="12" fill="#f0e6cc" stroke="{INK}" stroke-width="3"/>' + P("M-26,-96 Q0,-110 26,-96 L10,-80 L-10,-80z", "#e8a0b4", 3) + '</g>'
            + f'<g id="{p}kb">' + L("M120,50 L180,50 L180,10", "#c9a24a", 10) + f'<circle cx="180" cy="0" r="14" fill="#c9a24a" stroke="{INK}" stroke-width="4"/></g>' + '</g>')


def scanner(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><path d="M-40,-150 L-300,-260 L-300,40z" fill="#4dff88" opacity=".18"/><path d="M-40,-150 L-300,-110" stroke="#4dff88" stroke-width="4"/></g>'
            + P("M-50,-180 L120,-180 Q150,-180 150,-150 L150,-80 L-50,-80 Q-80,-80 -80,-110 L-80,-150 Q-80,-180 -50,-180z", "#3a3e46")
            + P("M40,-80 L110,-80 L130,140 Q110,160 80,150z", "#2a2d33")
            + P("M-70,-166 L-50,-166 L-50,-94 L-70,-94z", "#4dff88", 3)
            + P("M-30,-164 L130,-164 L130,-96 L-30,-96z", "#0d1a12", 4)
            + f'<g id="{p}ds"><path d="M-20,-130 L10,-130 L20,-150 L34,-110 L46,-140 L60,-130 L120,-130" stroke="#4dff88" stroke-width="4" fill="none"/></g>'
            + P("M60,-60 L80,-60 L84,-20 L64,-20z", "#c41e2e", 3) + HL("M-40,-176 L140,-176 L140,-170 L-44,-170z", "#fff", .2) + '</g>')


def seer_orb(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle cy="-30" r="180" fill="#b07cff" opacity=".18"/></g>'
            + P("M-80,100 Q-90,140 -60,150 L60,150 Q90,140 80,100 Q0,80 -80,100z", "#3a2a1e")
            + "".join(L(f"M{x},96 Q{x * 1.4},70 {x * 1.2},40", "#3a2a1e", 12, 4) for x in (-60, 0, 60))
            + f'<circle cy="-30" r="120" fill="#2a1a4a" stroke="{INK}" stroke-width="5"/>'
            + f'<g id="{p}nb"><path d="M-80,-40 Q-40,-100 20,-60 Q80,-20 40,30 Q-20,60 -60,10z" fill="#b07cff" opacity=".55"/><path d="M-30,-60 Q30,-90 60,-40 Q20,-10 -20,-20z" fill="#e8d8ff" opacity=".5"/></g>'
            + HL("M30,-136 Q100,-110 104,-40 Q80,-100 30,-124z", "#fff", .45) + '</g>')


def security_lock(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><rect x="-150" y="-180" width="300" height="360" rx="30" fill="#4dff88" opacity=".12"/></g>'
            + f'<g id="{p}sh"><path d="M-70,-30 L-70,-110 Q-70,-180 0,-180 Q70,-180 70,-110 L70,-30" stroke="{INK}" stroke-width="44" fill="none"/>'
            + f'<path d="M-70,-30 L-70,-110 Q-70,-180 0,-180 Q70,-180 70,-110 L70,-30" stroke="#a8acb4" stroke-width="30" fill="none"/></g>'
            + P("M-110,-40 L110,-40 L110,150 Q110,170 90,170 L-90,170 Q-110,170 -110,150z", "#f2c230")
            + SH("M-110,-40 L-80,-40 L-80,170 L-90,170 Q-110,170 -110,150z", .2)
            + P("M-70,0 L70,0 L70,110 L-70,110z", "#2a2d33", 4)
            + "".join(f'<rect x="{x}" y="{y}" width="30" height="22" fill="#4a4e56"/>' for x in (-56, -15, 26) for y in (12, 44, 76))
            + f'<circle id="{p}led" cx="80" cy="140" r="10" fill="#ff2a2a" stroke="{INK}" stroke-width="3"/>' + '</g>')


def shadow_feather(p):
    return (f'<g id="{p}" transform="rotate(25)">' + f'<g id="{p}fx" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3b3550" opacity=".5"/>' for x, y, r in ((-60, 120, 40), (40, 140, 50), (0, 90, 30))) + '</g>'
            + ST("M0,180 L0,-180", "#2a2440", 6)
            + P("M0,-180 Q70,-120 60,0 Q50,100 0,160 Q-50,100 -60,0 Q-70,-120 0,-180z", "#141220")
            + "".join(ST(f"M0,{y} L{s * 56},{y - 40}", "#3b3550", 3) for s in (-1, 1) for y in range(-130, 140, 26))
            + "".join(f'<path d="M{s * 58},{y} q{s * 30},-10 {s * 40},10" stroke="#3b3550" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>' for s in (-1, 1) for y in (-40, 30, 90))
            + HL("M6,-160 Q50,-100 44,0 Q30,-100 6,-150z", "#b07cff", .25) + '</g>')


def rewind_watch(p):
    return (f'<g id="{p}">' + f'<g id="{p}fx" opacity="0"><circle r="170" fill="#7dff6a" opacity=".14"/><path d="M-150,0 A150,150 0 1 1 0,150" stroke="#7dff6a" stroke-width="8" fill="none"/><path d="M0,150 l-30,-26 l40,-6z" fill="#7dff6a"/></g>'
            + f'<circle cx="0" cy="-138" r="18" fill="none" stroke="#c9a24a" stroke-width="8"/>' + P("M-16,-124 L16,-124 L16,-104 L-16,-104z", "#c9a24a", 4)
            + f'<circle r="110" fill="#c9a24a" stroke="{INK}" stroke-width="5"/><circle r="88" fill="#1a2a1a" stroke="{INK}" stroke-width="4"/>'
            + f'<circle r="88" fill="#7dff6a" opacity=".18"/>'
            + "".join(ST("M0,-84 L0,-70", "#e8f0d8", 4).replace('d="', f'transform="rotate({a})" d="') for a in range(0, 360, 30))
            + f'<g id="{p}hm"><path d="M-4,6 L0,-56 L4,6z" fill="#e8f0d8"/></g><g id="{p}hh"><path d="M-5,6 L0,-36 L5,6z" fill="#e8f0d8"/></g>'
            + f'<circle r="7" fill="#c9a24a"/>' + HL("M30,-80 Q76,-50 80,0 Q60,-50 30,-70z", "#fff", .25) + '</g>')


FUNCS = dict(hourglass=hourglass, flashlight=flashlight, amulet=amulet, mirror=mirror, radio=radio, energy_crystal=energy_crystal,
             old_key=old_key, energy_drink=energy_drink, compass=compass, stopwatch=stopwatch, ghost_lantern=ghost_lantern,
             polaroid=polaroid, silver_bell=silver_bell, blood_crystal=blood_crystal, music_box=music_box, scanner=scanner,
             seer_orb=seer_orb, security_lock=security_lock, shadow_feather=shadow_feather, rewind_watch=rewind_watch)
ACCENT = dict(hourglass="#ffd36a", flashlight="#fff6c8", amulet="#9fdcff", mirror="#cfe0ff", radio="#4dff88", energy_crystal="#4fe0d0",
              old_key="#ffcf60", energy_drink="#7dff6a", compass="#ff5a5a", stopwatch="#ff5a5a", ghost_lantern="#8ad8ff", polaroid="#ffffff",
              silver_bell="#e8f0ff", blood_crystal="#ff2a3a", music_box="#ffd36a", scanner="#4dff88", seer_orb="#b07cff",
              security_lock="#f2c230", shadow_feather="#b07cff", rewind_watch="#7dff6a")


def draw(key, p, fx=False):
    s = FUNCS[key](p)
    return s.replace(f'id="{p}fx" opacity="0"', f'id="{p}fx" opacity="1"') if fx else s


def cell(key, w=420, h=420):
    import db20 as D
    it = D.ITEMS[key]
    acc = ACCENT[key]
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><radialGradient id="ib{key}" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{acc}" stop-opacity=".22"/><stop offset="1" stop-color="#0b0c10"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="#0b0c10"/><rect width="{w}" height="{h}" fill="url(#ib{key})"/>'
            f'<rect x="6" y="6" width="{w - 12}" height="{h - 12}" fill="none" stroke="{acc}" stroke-width="3" opacity=".6"/>'
            f'<g transform="translate({w / 2},{h / 2 + 10}) scale(.78)">{draw(key, "i" + key + "_", fx=True)}</g>'
            f'<text x="20" y="38" font-family="Montserrat,Arial" font-weight="900" font-size="20" fill="{acc}">ITEM {it["nr"]:02d}</text>'
            f'<text x="20" y="66" font-family="Montserrat,Arial" font-weight="900" font-size="26" fill="#fff">{it["name"]}</text>'
            f'<text x="20" y="{h - 22}" font-family="Montserrat,Arial" font-weight="800" font-size="16" fill="#c8ccd4">{it["kategorie"].upper()} · {"∞" if not it["ladungen"] else str(it["ladungen"]) + "×"}</text>'
            f'</svg>')
