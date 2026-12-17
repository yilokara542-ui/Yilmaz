"""THE LAST NIGHT – Wald-Kulissen (Hauptwelt ab Folge 1). Flache 2D-Formen, dicke Kontur nur bei Objekten,
dunkle entsättigte Blau-/Grüntöne, Nebelbänder, Mondlicht; Rot = Gefahr, Grün = Technik.
Alle Funktionen liefern SVG-Strings im Bildraum 1080x1920 (oder lokal um einen Ankerpunkt). Keine Zeitachse hier.
Klassen für Bewegung: .fog (Nebel treibt), .bush (Busch raschelt), .twig (Ast wippt), .ff (Glühwürmchen/Staub)."""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import cast as C        # noqa: E402

INK = "#0b0b0e"
RED = "#ff2a2a"
GREEN = "#5dff9a"
SKY0, SKY1 = "#070b16", "#1b2740"
FAR, MID, NEAR = "#1b2536", "#121a27", "#090d15"
GROUND, GROUND2 = "#121820", "#0d1218"
FOG = "#a9b8d0"
WOOD, WOOD_D, WOOD_L = "#4a3a2c", "#2e241b", "#6a5440"
MOONC = "#e3e9f6"

DEFS = '''
 <linearGradient id="fsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b16"/><stop offset="1" stop-color="#1b2740"/></linearGradient>
 <radialGradient id="fmoon"><stop offset="0" stop-color="#e3e9f6" stop-opacity=".55"/><stop offset=".25" stop-color="#9fb3ff" stop-opacity=".18"/><stop offset="1" stop-color="#9fb3ff" stop-opacity="0"/></radialGradient>
 <linearGradient id="flake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2638"/><stop offset="1" stop-color="#05080e"/></linearGradient>
 <radialGradient id="fwarm"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".5"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient>
 <radialGradient id="fgreen"><stop offset="0" stop-color="#5dff9a" stop-opacity=".55"/><stop offset="1" stop-color="#5dff9a" stop-opacity="0"/></radialGradient>
 <linearGradient id="fogv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9b8d0" stop-opacity="0"/><stop offset="1" stop-color="#a9b8d0" stop-opacity=".22"/></linearGradient>
'''


def pine(x, base, h, col, w=None, trunk=True):
    w = w or h * 0.42
    o = []
    if trunk:
        o.append(f'<rect x="{x - w*0.05:.0f}" y="{base - h*0.18:.0f}" width="{w*0.1:.0f}" height="{h*0.18 + 4:.0f}" fill="{col}"/>')
    for k in range(4):
        y0 = base - h * 0.12 - k * h * 0.2
        ww = w * (1 - k * 0.2)
        o.append(f'<path d="M{x - ww/2:.0f},{y0:.0f} L{x},{y0 - h*0.36:.0f} L{x + ww/2:.0f},{y0:.0f}z" fill="{col}"/>')
    return "".join(o)


def _bush(x, y, s, col, bid=None):
    i = f' id="{bid}"' if bid else ""
    return (f'<g class="bush"{i}><g transform="translate({x},{y}) scale({s})">'
            f'<circle cx="-50" cy="-30" r="52" fill="{col}"/><circle cx="20" cy="-58" r="64" fill="{col}"/>'
            f'<circle cx="80" cy="-28" r="48" fill="{col}"/><rect x="-100" y="-30" width="230" height="32" fill="{col}"/></g></g>')


def fog_bands(seed, y0=900, y1=1800, n=6, op=0.12):
    rng = random.Random(seed)
    return "".join(f'<ellipse class="fog" cx="{rng.randint(-100, 1180)}" cy="{rng.randint(y0, y1)}" rx="{rng.randint(380, 700)}" '
                   f'ry="{rng.randint(50, 110)}" fill="{FOG}" opacity="{op * rng.uniform(0.6, 1.2):.2f}"/>' for _ in range(n))


def sky(moon=(800, 300), stars=40, seed=1):
    rng = random.Random(seed)
    o = ['<rect width="1080" height="1920" fill="url(#fsky)"/>']
    o += [f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(0, 900)}" r="{rng.choice((1.5, 2, 2.5))}" fill="#cfd8ee" opacity="{rng.uniform(.25, .7):.2f}"/>' for _ in range(stars)]
    if moon:
        mx, my = moon
        o.append(f'<circle cx="{mx}" cy="{my}" r="420" fill="url(#fmoon)"/><circle cx="{mx}" cy="{my}" r="70" fill="{MOONC}"/>'
                 f'<circle cx="{mx + 22}" cy="{my - 14}" r="12" fill="#c9d2e6"/><circle cx="{mx - 20}" cy="{my + 20}" r="8" fill="#c9d2e6"/>')
    return "".join(o)


def forest_bg(p, seed=1, horizon=1150, ground=1500, path=True, moon=(800, 300), bushes=True, gap=None):
    """Nebelwald in drei Ebenen (ids {p}sky {p}far {p}mid {p}fg). gap=(x0,x1): Lichtung ohne Bäume in der Mitte."""
    rng = random.Random(seed)
    o = [f'<g id="{p}sky">{sky(moon, seed=seed)}</g>']
    far = [f'<rect y="{horizon - 40}" width="1080" height="{1920 - horizon + 40}" fill="{FAR}"/>']
    x = -60
    while x < 1140:
        h = rng.randint(330, 470)
        far.append(pine(x, horizon, h, FAR, trunk=False))
        x += rng.randint(60, 110)
    far.append(fog_bands(seed + 1, horizon - 120, horizon + 80, 4, 0.16))
    o.append(f'<g id="{p}far">{"".join(far)}</g>')
    mid = [f'<rect y="{horizon + 40}" width="1080" height="{1920 - horizon}" fill="{GROUND}"/>']
    if path:
        mid.append(f'<path d="M500,{horizon + 40} L580,{horizon + 40} L860,1920 L220,1920z" fill="#1d252e"/>'
                   f'<path d="M520,{horizon + 60} L560,{horizon + 60} L640,1920 L440,1920z" fill="#242d37" opacity=".6"/>')
    x = -80
    while x < 1160:
        if not (gap and gap[0] < x < gap[1]):
            h = rng.randint(620, 900)
            mid.append(pine(x, horizon + rng.randint(80, 220), h, MID))
        x += rng.randint(120, 200)
    mid.append(fog_bands(seed + 2, horizon, ground, 5, 0.13))
    o.append(f'<g id="{p}mid">{"".join(mid)}</g>')
    fg = []
    for x in (-40, 1120):     # big dark trunks at the frame edge
        fg.append(f'<rect x="{x - 70}" y="0" width="140" height="{ground + 60}" fill="{NEAR}"/>'
                  f'<path d="M{x - 70},{ground + 60} q70,-40 140,0z" fill="{NEAR}"/>')
    fg.append(f'<path class="twig" d="M70,260 q180,40 300,150 M200,300 q30,-60 90,-80 M250,340 q-10,70 30,110" stroke="{NEAR}" stroke-width="16" fill="none" stroke-linecap="round"/>')
    if bushes:
        fg.append(_bush(140, ground + 80, 1.2, NEAR, f"{p}b0") + _bush(930, ground + 120, 1.4, NEAR, f"{p}b1"))
    fg.append(f'<rect y="{ground + 120}" width="1080" height="{1920 - ground}" fill="{NEAR}" opacity=".55"/>')
    o.append(f'<g id="{p}fg">{"".join(fg)}</g>')
    o.append(f'<rect y="{horizon - 200}" width="1080" height="{1920 - horizon + 200}" fill="url(#fogv)"/>')
    return "".join(o)


def bunker(cx, base, s=1.0, open_=False, did=None):
    """Notausgang im Hang: Betonblock mit Stahltür, grünes NOTAUSGANG-Schild, rotes Warnlicht. ids {did}dr (Tür), {did}lt (Licht)"""
    did = did or "bk"
    door = (f'<g id="{did}dr"><rect x="-90" y="-300" width="180" height="300" fill="#4a505e" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-70" y="-160" width="140" height="16" fill="#8a909e" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-90" y="-40" width="180" height="16" fill="#d6a92a"/></g>')
    inside = '<rect x="-90" y="-300" width="180" height="300" fill="#cfe6ff"/><circle cx="0" cy="-150" r="260" fill="#cfe6ff" opacity=".15"/>'
    return (f'<g transform="translate({cx},{base}) scale({s})">'
            f'<path d="M-520,40 Q-420,-520 0,-560 Q420,-520 520,40z" fill="#1a2230"/>'
            f'<rect x="-200" y="-420" width="400" height="420" fill="#5b6070" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-200" y="-420" width="400" height="60" fill="#6c7182" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-200,-300 H200 M-200,-180 H-110 M110,-180 H200" stroke="#4a4f5c" stroke-width="5"/>'
            + (inside if open_ else "") + door +
            f'<rect x="-130" y="-400" width="260" height="44" rx="6" fill="#0b2a18" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="-367" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="28" fill="{GREEN}">NOTAUSGANG</text>'
            f'<g id="{did}lt"><circle cx="160" cy="-460" r="70" fill="url(#redglow)" opacity=".6"/></g>'
            f'<path d="M140,-450 A20,20 0 0 1 180,-450z" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
            f'<text x="-160" y="-440" font-family="Montserrat" font-weight="900" font-size="22" fill="#9aa0b0">B-7</text></g>')


def planks(x, y, w, h, col=WOOD, step=34, dark=WOOD_D, horiz=True, seed=1):
    rng = random.Random(seed)
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>']
    if horiz:
        for yy in range(int(y) + step, int(y + h), step):
            o.append(f'<path d="M{x},{yy} H{x + w}" stroke="{dark}" stroke-width="5"/>')
            o.append(f'<circle cx="{x + rng.randint(10, int(w) - 10)}" cy="{yy - step/2:.0f}" r="4" fill="{dark}"/>')
    else:
        for xx in range(int(x) + step, int(x + w), step):
            o.append(f'<path d="M{xx},{y} V{y + h}" stroke="{dark}" stroke-width="5"/>')
    return "".join(o)


def ranger_ext(cx, base, s=1.0, lit=False, door_open=False, pid="rg"):
    """ALTES RANGERHAUS von außen: Holzhaus mit Veranda, Schild RANGER STATION 7, dunkles Fenster. ids {pid}dr Tür"""
    win = "#ffcf7a" if lit else "#0d131c"
    return (f'<g transform="translate({cx},{base}) scale({s})">'
            f'<path d="M-380,-430 L0,-680 L380,-430z" fill="#2a2320" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-330,-440 L0,-650 L330,-440" stroke="#3a302a" stroke-width="10" fill="none"/>'
            + planks(-340, -430, 680, 430, WOOD, 36, WOOD_D, seed=4) +
            f'<rect x="-340" y="-430" width="680" height="430" fill="none" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-270" y="-330" width="160" height="140" fill="{win}" stroke="{INK}" stroke-width="7"/><path d="M-190,-330 V-190 M-270,-260 H-110" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-262,-322 L-230,-322 L-262,-280z" fill="#9fb3d0" opacity=".25"/>'
            + (f'<rect x="40" y="-300" width="140" height="300" fill="#05070b"/>' if door_open else "") +
            f'<g id="{pid}dr"><rect x="40" y="-300" width="140" height="300" fill="{WOOD_D}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="160" cy="-150" r="9" fill="#9aa0b0"/></g>'
            f'<rect x="-120" y="-520" width="240" height="56" rx="6" fill="#20301f" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="-484" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="#d9d2b8">RANGER STATION 7</text>'
            f'<rect x="-400" y="0" width="800" height="30" fill="#2a2320" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-380,30 v60 M380,30 v60 M-100,30 v60 M100,30 v60" stroke="#2a2320" stroke-width="16"/>'
            f'<path d="M-300,-430 l-30,-40 M300,-430 l20,-30" stroke="{INK}" stroke-width="5"/></g>')


def ranger_int(p, hatch_open=False, map_on_wall=True):
    """Innenraum Rangerhaus (Frontansicht): Bretterwand, Fenster mit Mondlicht, Tisch, umgekippter Stuhl, Bett,
    Bodenluke (ids {p}hatch, {p}hl Lukendeckel), Tür rechts ({p}door, {p}knob)."""
    o = [planks(0, 0, 1080, 1360, "#3a2e24", 52, "#2a2119", seed=7),
         f'<rect y="1360" width="1080" height="560" fill="#2a2119"/>']
    for yy in range(1400, 1920, 70):
        o.append(f'<path d="M0,{yy} H1080" stroke="#1d1712" stroke-width="5"/>')
    o.append(f'<rect x="120" y="360" width="300" height="320" fill="#0d1626" stroke="{INK}" stroke-width="10"/>'
             f'<circle cx="330" cy="450" r="40" fill="{MOONC}" opacity=".8"/>'
             f'<path d="M270,360 V680 M120,520 H420" stroke="{INK}" stroke-width="8"/>'
             f'<path d="M140,690 L420,690 L720,1500 L250,1500z" fill="#9fb3d0" opacity=".07"/>')
    if map_on_wall:
        o.append(f'<rect x="560" y="400" width="200" height="150" fill="#cfc4a4" stroke="{INK}" stroke-width="5" transform="rotate(3 660 475)"/>'
                 f'<path d="M580,430 q40,30 80,0 t80,20 M600,500 q30,-20 70,10" stroke="#6a6250" stroke-width="4" fill="none" transform="rotate(3 660 475)"/>')
    o.append(f'<g id="{p}door"><rect x="860" y="560" width="200" height="800" fill="{WOOD_D}" stroke="{INK}" stroke-width="10"/>'
             f'<path d="M880,600 H1040 M880,1320 H1040" stroke="#1d1712" stroke-width="6"/><circle id="{p}knob" cx="890" cy="980" r="16" fill="#9aa0b0" stroke="{INK}" stroke-width="4"/></g>')
    o.append(f'<rect x="80" y="1110" width="380" height="40" fill="#5a4636" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M110,1150 V1360 M430,1150 V1360" stroke="#3a2e24" stroke-width="18"/>'
             f'<path d="M110,1150 V1360 M430,1150 V1360" stroke="{INK}" stroke-width="4" fill="none"/>'
             f'<rect x="150" y="1060" width="70" height="50" fill="#c9cdd6" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<g transform="rotate(-70 640 1350)"><rect x="560" y="1180" width="120" height="20" fill="#5a4636" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M570,1200 V1340 M670,1200 V1340 M570,1180 V1080 M670,1180 V1080" stroke="#5a4636" stroke-width="14"/></g>')
    hx, hy = 470, 1600
    o.append(f'<g id="{p}hatch"><rect x="{hx - 150}" y="{hy - 70}" width="300" height="140" fill="#0a0806" stroke="{INK}" stroke-width="7"/>')
    if hatch_open:
        o.append(f'<path d="M{hx - 150},{hy - 70} L{hx - 120},{hy - 330} L{hx + 180},{hy - 330} L{hx + 150},{hy - 70}z" fill="#4a3a2c" stroke="{INK}" stroke-width="7"/>')
    else:
        o.append(f'<g id="{p}hl"><rect x="{hx - 150}" y="{hy - 70}" width="300" height="140" fill="#4a3a2c" stroke="{INK}" stroke-width="7"/>'
                 f'<path d="M{hx - 150},{hy - 25} H{hx + 150} M{hx - 150},{hy + 22} H{hx + 150}" stroke="#2a2119" stroke-width="5"/>'
                 f'<rect x="{hx - 30}" y="{hy - 10}" width="60" height="18" rx="6" fill="#9aa0b0" stroke="{INK}" stroke-width="4"/></g>')
    o.append('</g>')
    return "".join(o)


def hut(cx, base, s=1.0, pid="ht"):
    """VERFALLENE HOLZHÜTTE: schiefes Dach, vernageltes Fenster, Tür mit Kette und Vorhängeschloss ({pid}lk, {pid}dr)."""
    return (f'<g transform="translate({cx},{base}) scale({s})">'
            f'<path d="M-300,-360 L-20,-560 L310,-330z" fill="#241d18" stroke="{INK}" stroke-width="8"/>'
            + planks(-270, -360, 540, 360, "#3d3128", 40, "#261e18", horiz=False) +
            f'<rect x="-270" y="-360" width="540" height="360" fill="none" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-220" y="-280" width="140" height="120" fill="#06080c" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-232,-250 L-68,-200 M-232,-190 L-68,-236" stroke="#5a4636" stroke-width="18"/>'
            f'<g id="{pid}dr"><rect x="20" y="-260" width="160" height="260" fill="#2b221b" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M40,-170 Q100,-130 160,-170 M40,-150 Q100,-110 160,-150" stroke="#7d8597" stroke-width="9" fill="none"/>'
            f'<g id="{pid}lk"><path d="M84,-150 a16,18 0 0 1 32,0" stroke="#9aa0b0" stroke-width="8" fill="none"/>'
            f'<rect x="76" y="-150" width="48" height="42" rx="6" fill="#c9a23a" stroke="{INK}" stroke-width="5"/></g></g>'
            f'<path d="M-270,-360 l-20,-20 M240,-330 l40,10" stroke="{INK}" stroke-width="6"/>'
            f'<text x="-40" y="-20" font-family="\'Special Elite\'" font-size="30" fill="{RED}" opacity=".8" transform="rotate(-6 -40 -20)">03:17</text></g>')


def fallen_tree(cx, base, s=1.0):
    """UMGESTÜRZTER BAUM über dem Weg; darunter eine Lücke (die Abkürzung)"""
    return (f'<g transform="translate({cx},{base}) scale({s})">'
            f'<path d="M-700,-60 Q-300,-300 120,-250 L700,-330 L700,-190 L120,-120 Q-300,-160 -700,60z" fill="#2e241b" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-600,-40 Q-300,-220 100,-190 M-200,-160 l60,-30 M200,-210 l70,-20" stroke="#4a3a2c" stroke-width="8" fill="none"/>'
            f'<ellipse cx="-700" cy="0" rx="40" ry="62" fill="#5a4636" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="-700" cy="0" r="22" fill="none" stroke="#2e241b" stroke-width="5"/>'
            f'<path d="M120,-250 l-40,-170 M250,-280 l60,-150 l40,-40 M-200,-200 l-50,-120" stroke="#2e241b" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-560,60 Q-200,-40 300,-60" stroke="#05070b" stroke-width="40" opacity=".7"/></g>')


def tower(x, base, s=1.0, col="#0f1622", lamp=False):
    """ALTER BEOBACHTUNGSTURM (Silhouette, Hinweis auf Folge 2). lamp: rotes Licht oben (class tlamp)"""
    o = (f'<g transform="translate({x},{base}) scale({s})">'
         f'<path d="M-90,0 L-40,-620 M90,0 L40,-620 M-80,-150 L70,-300 M80,-150 L-70,-300 M-65,-320 L55,-460 M65,-320 L-55,-460" stroke="{col}" stroke-width="16"/>'
         f'<rect x="-80" y="-720" width="160" height="110" fill="{col}"/><path d="M-100,-720 L0,-790 L100,-720z" fill="{col}"/>')
    if lamp:
        o += f'<g class="tlamp"><circle cx="0" cy="-665" r="70" fill="url(#redglow)"/><circle cx="0" cy="-665" r="12" fill="{RED}"/></g>'
    return o + '</g>'


def lake(p, moon=(780, 330), jetty=True, n_planks=8):
    """DUNKLER SEE: Ufer unten, Steg von unten-mitte in den See ({p}j0..j{n} Bretter, {p}jend Ende),
    Bootshaus links ({p}bh, Versteck), Schilf. Tiefe: oben = weit weg."""
    o = [sky(moon, 30, seed=5)]
    o.append(f'<rect y="900" width="1080" height="1020" fill="url(#flake)"/>')
    x, rng = -60, random.Random(11)
    while x < 1140:
        o.append(pine(x, 920, rng.randint(240, 380), FAR, trunk=False)); x += rng.randint(50, 100)
    o.append(f'<path d="M{moon[0] - 30},960 h60 l40,700 h-140z" fill="{MOONC}" opacity=".08"/>'
             + "".join(f'<path d="M{moon[0] - 50 + k*7},{1000 + k*90} h{70 - k*3}" stroke="{MOONC}" stroke-width="5" opacity=".3"/>' for k in range(7)))
    o.append(f'<g id="{p}rip"></g>')
    if jetty:
        # posts + planks in perspective: bottom (near, wide) -> top (far, narrow)
        for k in range(n_planks):
            t0, t1 = k / n_planks, (k + 1) / n_planks
            y0, y1 = 1720 - t0 * 640, 1720 - t1 * 640
            w0, w1 = 260 - t0 * 170, 260 - t1 * 170
            cx = 600 - t0 * 40
            cx1 = 600 - t1 * 40
            o.append(f'<path id="{p}j{k}" d="M{cx - w0/2:.0f},{y0:.0f} L{cx1 - w1/2:.0f},{y1 + 4:.0f} L{cx1 + w1/2:.0f},{y1 + 4:.0f} L{cx + w0/2:.0f},{y0:.0f}z" '
                     f'fill="{"#5a4636" if k % 2 else "#4a3a2c"}" stroke="{INK}" stroke-width="{max(3, 6 - k*0.4):.0f}"/>')
            if k % 2 == 0:
                o.append(f'<path d="M{cx - w0/2 + 6:.0f},{y0:.0f} v{60 - k*6} M{cx + w0/2 - 6:.0f},{y0:.0f} v{60 - k*6}" stroke="#2e241b" stroke-width="{12 - k}"/>')
        o.append(f'<g id="{p}jend"></g>')
    o.append(f'<g id="{p}bh"><path d="M-40,1180 L180,1040 L400,1180z" fill="#1d1713" stroke="{INK}" stroke-width="8"/>'
             + planks(0, 1180, 360, 340, "#2b221b", 40, "#1d1713", horiz=False) +
             f'<rect x="0" y="1180" width="360" height="340" fill="none" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="110" y="1300" width="150" height="220" fill="#05070b"/>'
             f'<rect x="40" y="1220" width="210" height="40" fill="#20301f" stroke="{INK}" stroke-width="4"/>'
             f'<text x="145" y="1249" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="20" fill="#d9d2b8">BOOTSHAUS</text></g>')
    o.append(f'<path d="M0,1700 Q300,1640 540,1720 T1080,1680 V1920 H0z" fill="#0c120f"/>')
    for k in range(14):
        x = 40 + k * 78 + rng.randint(-20, 20)
        o.append(f'<path class="twig" d="M{x},1760 q{rng.randint(-20, 20)},-{rng.randint(120, 220)} {rng.randint(-30, 30)},-{rng.randint(200, 300)}" stroke="#121a14" stroke-width="8" fill="none"/>')
    o.append(fog_bands(17, 900, 1300, 5, 0.12))
    return "".join(o)


def tape_recorder(p, s=1.0):
    """altes Kassettengerät aus der Kiste. ids {p}r0 {p}r1 Spulen (Rotation), {p}rec rote Aufnahme-LED, {p}pl PLAY-Taste"""
    o = [f'<g transform="scale({s})"><rect x="-240" y="-150" width="480" height="300" rx="26" fill="#3a3f4c" stroke="{INK}" stroke-width="8"/>',
         f'<rect x="-200" y="-110" width="400" height="150" rx="14" fill="#151720" stroke="{INK}" stroke-width="5"/>',
         f'<rect x="-150" y="-90" width="300" height="110" rx="10" fill="#cfc4a4"/>',
         f'<text x="0" y="-60" text-anchor="middle" font-family="\'Special Elite\'" font-size="26" fill="#3a2e24">RANGER · BAND 7</text>']
    for k, cx in enumerate((-70, 70)):
        o.append(f'<g id="{p}r{k}"><circle cx="{cx}" cy="-20" r="34" fill="#f3f5fb" stroke="{INK}" stroke-width="5"/>'
                 + "".join(f'<path d="M{cx},{-20} L{cx + 24*math.cos(a):.0f},{-20 + 24*math.sin(a):.0f}" stroke="{INK}" stroke-width="7"/>' for a in (0, 2.09, 4.19))
                 + '</g>')
    for k, (lbl, col) in enumerate((("REC", RED), ("PLAY", "#5dff9a"), ("STOP", "#9aa0b0"))):
        x = -150 + k * 110
        bid = {0: f"{p}rb", 1: f"{p}pl", 2: f"{p}st"}[k]
        o.append(f'<g id="{bid}"><rect x="{x - 45}" y="70" width="90" height="56" rx="8" fill="#22252f" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="{x}" y="108" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" fill="{col}">{lbl}</text></g>')
    o.append(f'<circle id="{p}rec" cx="190" cy="98" r="16" fill="#4a1010" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M150,-150 L170,-230 h80 v80" stroke="#2a2d38" stroke-width="14" fill="none"/></g>')
    return "".join(o)


def logbook(p, lines):
    """aufgeschlagenes Logbuch (Nahaufnahme). lines: [(text, farbe)] -> ids {p}l0.. (Schreibmaschinen-Schrift)"""
    o = [f'<g transform="rotate(-3 540 960)"><path d="M80,560 Q300,520 540,580 Q780,520 1000,560 L1000,1440 Q780,1400 540,1460 Q300,1400 80,1440z" fill="#d8cdb0" stroke="{INK}" stroke-width="9"/>',
         f'<path d="M540,580 V1460" stroke="#a89c80" stroke-width="8"/>',
         f'<text x="140" y="660" font-family="\'Special Elite\'" font-size="34" fill="#3a2e24">LOGBUCH · RANGER STATION 7</text>']
    for k in range(14):
        o.append(f'<path d="M130,{720 + k*50} H{510 if k < 7 else 960}" stroke="#b8ad90" stroke-width="2"/>')
    for k, (txt, col) in enumerate(lines):
        o.append(f'<text id="{p}l{k}" x="150" y="{780 + k*96}" font-family="\'Special Elite\'" font-size="50" fill="{col}" opacity="0">{txt}</text>')
    o.append(f'<path d="M760,620 q40,-10 60,20 q-30,40 -60,-20" fill="#6a2a20" opacity=".55"/></g>')
    return "".join(o)


def world_map(p, U, scale=0.82, x0=130, y0=380, title=True, zone=True, note=True):
    """die feste Weltkarte (aus universe.LOCATIONS / PATHS): Wald, Wege, Orte, ZONE 03:17. ids {p}zn Zone-Kreis, {p}nt Notiz"""
    def pt(k):
        x, y = U.LOCATIONS[k]["xy"]
        return x0 + x * scale, y0 + y * scale * 0.8
    w, h = 1000 * scale, 1400 * scale * 0.8
    o = [f'<rect x="{x0 - 30}" y="{y0 - 40}" width="{w + 60}" height="{h + 80}" fill="#d8cdb0" stroke="{INK}" stroke-width="9"/>',
         f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#c9bf9f"/>']
    rng = random.Random(3)
    for _ in range(70):
        tx, ty = x0 + rng.uniform(0, w), y0 + rng.uniform(0, h)
        o.append(f'<path d="M{tx - 9:.0f},{ty + 8:.0f} L{tx:.0f},{ty - 12:.0f} L{tx + 9:.0f},{ty + 8:.0f}z" fill="#7d8a6a" opacity=".55"/>')
    lx, ly = pt("lake")
    o.append(f'<ellipse cx="{lx + 20}" cy="{ly - 10}" rx="{110*scale:.0f}" ry="{70*scale:.0f}" fill="#7f97a6" stroke="#4d5a63" stroke-width="4"/>')
    for a, b in U.PATHS:
        (ax, ay), (bx, by) = pt(a), pt(b)
        o.append(f'<path d="M{ax:.0f},{ay:.0f} L{bx:.0f},{by:.0f}" stroke="#6a5440" stroke-width="5" stroke-dasharray="12 8"/>')
    for k, d in U.LOCATIONS.items():
        x, y = pt(k)
        if k == "zone":
            continue
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{"#3a3f4c" if d["lab"] else "#3a2e24"}"/>'
                 f'<text x="{x + 16:.0f}" y="{y + 7:.0f}" font-family="\'Special Elite\'" font-size="21" fill="#2a2119">{U.SHORT.get(k, k)}</text>')
    zx, zy = pt("zone")
    if zone:
        o.append(f'<g id="{p}zn"><circle cx="{zx:.0f}" cy="{zy:.0f}" r="70" fill="{RED}" opacity=".18" stroke="{RED}" stroke-width="7"/>'
                 f'<path d="M{zx - 40:.0f},{zy - 40:.0f} L{zx + 40:.0f},{zy + 40:.0f} M{zx + 40:.0f},{zy - 40:.0f} L{zx - 40:.0f},{zy + 40:.0f}" stroke="{RED}" stroke-width="7"/>'
                 f'<text x="{zx:.0f}" y="{zy - 86:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="{RED}">ZONE 03:17</text>'
                 f'<text x="{zx + 150:.0f}" y="{zy + 10:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" fill="{RED}">DO NOT ENTER</text></g>')
    if title:
        o.append(f'<text x="{x0}" y="{y0 - 8}" font-family="\'Special Elite\'" font-size="30" fill="#2a2119">FORSTGEBIET B-7 · STAND 1987</text>')
    if note:
        o.append(f'<g id="{p}nt"><g transform="translate({x0 + 10},{y0 + h - 160}) rotate(-5)">'
                 f'<rect width="300" height="130" fill="#f3efe2" stroke="{INK}" stroke-width="5"/><rect x="120" y="-14" width="60" height="26" fill="#9aa0b0" opacity=".7"/>'
                 f'<text x="16" y="52" font-family="\'Special Elite\'" font-size="25" fill="#2a2119">KUPPEL ÖFFNEN 03:17</text>'
                 f'<text x="16" y="96" font-family="\'Special Elite\'" font-size="25" fill="{RED}">BEFEHL DR. W.</text></g></g>')
    return "".join(o)


def mother_figure(p, s=1.0):
    """Gestalt im Nebel, von hinten: Frau im langen Mantel, Haarknoten (die Nachahmung). ids {p}fg"""
    return (f'<g id="{p}fg" transform="scale({s})"><path d="M-120,0 L-90,-520 Q0,-600 90,-520 L120,0z" fill="#1b1f2a"/>'
            f'<circle cx="0" cy="-640" r="90" fill="#1b1f2a"/><circle cx="0" cy="-730" r="40" fill="#1b1f2a"/>'
            f'<path d="M-90,-500 L-150,-200 M90,-500 L150,-200" stroke="#1b1f2a" stroke-width="40" stroke-linecap="round"/></g>')


# ================================================================== Folge 2: Beobachtungsturm, Keller, fehlender Raum, Tankstelle
def watchtower(cx, base, s=1.0, pid="wt", lamp=True):
    """ALTER BEOBACHTUNGSTURM aus der Nähe: Holzbeine mit Streben, Leiter, Kanzel oben (rotes Licht {pid}lp, class tlamp),
    unten ein Betonsockel mit Kellertür ({pid}dr, Drehpunkt links)"""
    o = [f'<g transform="translate({cx},{base}) scale({s})">',
         f'<rect x="-230" y="-200" width="460" height="200" fill="#4a4f5c" stroke="{INK}" stroke-width="8"/>',
         f'<path d="M-230,-140 H230 M-230,-70 H-90 M90,-70 H230" stroke="#3a3f4c" stroke-width="5"/>',
         f'<rect x="-70" y="-170" width="140" height="170" fill="#05070b"/>',
         f'<g id="{pid}dr"><rect x="-70" y="-170" width="140" height="170" fill="#5b4a3a" stroke="{INK}" stroke-width="6"/>'
         f'<path d="M-70,-120 H70 M-70,-60 H70" stroke="#3a2e24" stroke-width="5"/><circle cx="48" cy="-86" r="8" fill="#9aa0b0"/></g>',
         f'<text x="0" y="-178" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" fill="#c9ccd6">KELLER</text>']
    for sx in (-1, 1):
        o.append(f'<path d="M{sx*190},-200 L{sx*80},-1150" stroke="{INK}" stroke-width="30"/><path d="M{sx*190},-200 L{sx*80},-1150" stroke="{WOOD}" stroke-width="20"/>')
    for k, y in enumerate((-330, -560, -790, -1010)):
        a = 190 - (y + 200) / -950 * 110
        b = 190 - (y - 190 + 200) / -950 * 110
        o.append(f'<path d="M{-a:.0f},{y} L{b:.0f},{y-190} M{a:.0f},{y} L{-b:.0f},{y-190}" stroke="{WOOD_D}" stroke-width="12"/>')
    o.append(f'<path d="M30,-200 L30,-1150 M80,-200 L80,-1150" stroke="{WOOD_L}" stroke-width="7"/>'
             + "".join(f'<path d="M30,{y} H80" stroke="{WOOD_L}" stroke-width="6"/>' for y in range(-240, -1150, -60)))
    o.append(f'<rect x="-170" y="-1330" width="340" height="190" fill="{WOOD}" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="-130" y="-1300" width="260" height="90" fill="#05070b" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-210,-1330 L0,-1450 L210,-1330z" fill="{WOOD_D}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
             + planks(-170, -1210, 340, 70, WOOD, 24, WOOD_D))
    if lamp:
        o.append(f'<g id="{pid}lp" class="tlamp"><circle cx="0" cy="-1255" r="110" fill="url(#redglow)"/><circle cx="0" cy="-1255" r="16" fill="{RED}"/></g>')
    o.append('</g>')
    return "".join(o)


def bulb(x, y, pid, cord=160, lit=True):
    """nackte Glühbirne am Kabel: {pid} (Pendel, Drehpunkt am Kabelende), {pid}g Lichtschein, {pid}gl Glas"""
    return (f'<g id="{pid}"><path d="M{x},{y - cord} V{y - 26}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - 12}" y="{y - 34}" width="24" height="18" fill="#6a6e7a" stroke="{INK}" stroke-width="3"/>'
            f'<g id="{pid}g" opacity="{1 if lit else 0}"><circle cx="{x}" cy="{y}" r="300" fill="url(#fwarm)"/><circle cx="{x}" cy="{y}" r="110" fill="url(#fwarm)"/></g>'
            f'<g id="{pid}gl"><circle cx="{x}" cy="{y}" r="22" fill="{"#fff1c4" if lit else "#3a3a40"}" stroke="{INK}" stroke-width="4"/></g></g>')


def cellar_wall(p, seed=3):
    """Betonkeller: Wand, Boden, Rohre, Feuchtflecken"""
    rng = random.Random(seed)
    stains = "".join(f'<ellipse cx="{rng.randint(0, 1080)}" cy="{rng.randint(300, 1300)}" rx="{rng.randint(40, 120)}" ry="{rng.randint(60, 200)}" fill="#20242c" opacity=".5"/>' for _ in range(8))
    return (f'<rect width="1080" height="1920" fill="#2a2e37"/>{stains}'
            f'<path d="M0,260 H1080" stroke="#1a1d24" stroke-width="40"/><path d="M0,330 H1080" stroke="#3a3f4c" stroke-width="14"/>'
            + "".join(f'<path d="M0,{y} H1080" stroke="#22262e" stroke-width="3"/>' for y in range(420, 1500, 140))
            + f'<rect y="1500" width="1080" height="420" fill="#1a1c21"/><path d="M0,1500 H1080" stroke="{INK}" stroke-width="8"/>')


def blueprint(p, x0=110, y0=420, w=860, h=860, gap_hi=True):
    """Bauplan des Turm-Kellers: Raster aus Sektoren 01..06, Sektor 03 fehlt (leere Lücke, rot umkreist {p}ring)"""
    o = [f'<g id="{p}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#1d3f6e" stroke="#e8ebf2" stroke-width="6"/>'
         + "".join(f'<path d="M{x0},{y0 + k*40} H{x0 + w}" stroke="#2c5590" stroke-width="2"/>' for k in range(1, h // 40))
         + "".join(f'<path d="M{x0 + k*40},{y0} V{y0 + h}" stroke="#2c5590" stroke-width="2"/>' for k in range(1, w // 40))
         + f'<text x="{x0 + 30}" y="{y0 + 60}" font-family="\'Special Elite\'" font-size="34" fill="#e8ebf2">TURM 7 · UNTERGESCHOSS · BAUPLAN</text>']
    cells = [(0, 0, "01"), (1, 0, "02"), (0, 1, None), (1, 1, "04"), (0, 2, "05"), (1, 2, "06")]
    cw, ch = (w - 120) / 2, (h - 160) / 3
    for cx_, cy_, lab in cells:
        x, y = x0 + 40 + cx_ * (cw + 40), y0 + 100 + cy_ * (ch + 10)
        if lab:
            o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{cw:.0f}" height="{ch:.0f}" fill="none" stroke="#e8ebf2" stroke-width="5"/>'
                     f'<text x="{x + cw/2:.0f}" y="{y + ch/2 + 14:.0f}" text-anchor="middle" font-family="\'Special Elite\'" font-size="40" fill="#e8ebf2">SEKTOR {lab}</text>')
        else:
            o.append(f'<g id="{p}gap"><rect x="{x:.0f}" y="{y:.0f}" width="{cw:.0f}" height="{ch:.0f}" fill="#1d3f6e" stroke="#e8ebf2" stroke-width="3" stroke-dasharray="10 12" opacity=".5"/>'
                     f'<text x="{x + cw/2:.0f}" y="{y + ch/2 + 14:.0f}" text-anchor="middle" font-family="\'Special Elite\'" font-size="40" fill="#e8ebf2" opacity=".35">SEKTOR 03</text></g>'
                     f'<g id="{p}ring" opacity="0"><ellipse cx="{x + cw/2:.0f}" cy="{y + ch/2:.0f}" rx="{cw*0.62:.0f}" ry="{ch*0.66:.0f}" fill="none" stroke="{RED}" stroke-width="9" transform="rotate(-6 {x + cw/2:.0f} {y + ch/2:.0f})"/>'
                     f'<text x="{x + cw/2:.0f}" y="{y + ch + 46:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="38" fill="{RED}">FEHLT</text></g>')
    o.append('</g>')
    return "".join(o)


def shelf(p, x, base, w=420, h=820):
    """Metallregal mit Kartons – steht vor der Tür, die auf keinem Plan steht. id {p}"""
    o = [f'<g id="{p}"><rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="none" stroke="#5a5e6e" stroke-width="12"/>']
    for k in range(4):
        y = base - h + 40 + k * (h - 60) / 3
        o.append(f'<path d="M{x},{y:.0f} H{x + w}" stroke="#5a5e6e" stroke-width="12"/>')
        if k < 3:
            o.append(f'<rect x="{x + 30 + k*20}" y="{y + 30:.0f}" width="{150}" height="{(h-60)/3 - 40:.0f}" fill="#6a5440" stroke="{INK}" stroke-width="5"/>'
                     f'<rect x="{x + 210 - k*10}" y="{y + 70:.0f}" width="{140}" height="{(h-60)/3 - 80:.0f}" fill="#5a4636" stroke="{INK}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def hidden_door(p, x, base, w=300, h=620):
    """schmale Stahltür ohne Nummer, Rahmen mit Kreide-Strich; {p}dr Türblatt (Drehpunkt links)"""
    return (f'<g><rect x="{x - 14}" y="{base - h - 14}" width="{w + 28}" height="{h + 14}" fill="#15171c" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="#000"/>'
            f'<g id="{p}dr"><rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="#3b3f4a" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x + 40}" y="{base - h + 60}" width="{w - 80}" height="{h * 0.35:.0f}" fill="none" stroke="#2c3038" stroke-width="5"/>'
            f'<circle cx="{x + w - 40}" cy="{base - h/2:.0f}" r="12" fill="#8a909e" stroke="{INK}" stroke-width="4"/></g></g>')


def hoodie_hung(p, x, y, s=1.0, tag="005"):
    """die ZWEITE Kapuzenjacke am Haken: gleiche Farbe wie seine (#7c1820), Etikett im Kragen ({p}tag)"""
    H, HS, HH = "#7c1820", "#4f0f17", "#a3303a"
    return (f'<g id="{p}" transform="translate({x},{y}) scale({s})">'
            f'<path d="M-10,-20 Q0,-50 14,-24" stroke="#9aa0b0" stroke-width="8" fill="none"/>'
            f'<path d="M-120,40 Q-40,-40 0,-10 Q40,-40 120,40 L210,330 L170,350 L120,170 L120,520 L-120,520 L-120,170 L-170,350 L-210,330z" fill="{H}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-120,40 Q-130,-60 -60,-90 Q0,-110 60,-90 Q130,-60 120,40 Q60,0 0,10 Q-60,0 -120,40z" fill="{HS}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-50,10 L-50,140 M50,10 L50,140" stroke="#c9ccd6" stroke-width="5"/>'
            f'<rect x="-95" y="330" width="190" height="80" rx="10" fill="{HS}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M0,40 V520" stroke="{HS}" stroke-width="5"/><path d="M-110,60 L-100,500" stroke="{HH}" stroke-width="8" opacity=".6"/>'
            f'<g id="{p}tag"><rect x="-38" y="-2" width="76" height="46" fill="#f2ead2" stroke="{INK}" stroke-width="4"/>'
            f'<text x="0" y="31" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="#1a1a1a">{tag}</text></g></g>')


def floorboards(p, y0=1380, gap_x=540, gap_w=180, seed=4):
    """Holzdielen mit einer dunklen Lücke ({p}gap) – unter der Lücke wartet er"""
    o = [planks(0, y0, 1080, 1920 - y0, "#3a2e24", 60, "#241c16", horiz=True, seed=seed)]
    o.append(f'<path id="{p}gap" d="M{gap_x - gap_w/2},{y0 + 150} Q{gap_x},{y0 + 120} {gap_x + gap_w/2},{y0 + 150} Q{gap_x},{y0 + 190} {gap_x - gap_w/2},{y0 + 150}z" fill="#000" stroke="{INK}" stroke-width="5"/>')
    return "".join(o)


def gas_station(cx, base, s=1.0, pid="gs", lit=True):
    """TANKSTELLE an der Waldstraße: Dach auf Pfeilern mit grellem Licht, zwei Zapfsäulen, kleiner Laden mit Uhr ({pid}clk),
    beleuchteter Boden ({pid}lf). Der Lichtrand ist sichtbar – dahinter Dunkel und ein Gully ({pid}drain)."""
    glow = (f'<g id="{pid}lf"><path d="M-520,0 L520,0 L470,-40 L-470,-40z" fill="#fff6d8" opacity=".55"/>'
            f'<path d="M-560,60 L560,60 L520,0 L-520,0z" fill="#fff6d8" opacity=".35"/>'
            f'<rect x="-440" y="-560" width="880" height="560" fill="#fff6d8" opacity=".10"/></g>') if lit else ""
    return (f'<g transform="translate({cx},{base}) scale({s})">'
            f'<rect x="250" y="-420" width="420" height="420" fill="#2a2e37" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="290" y="-330" width="200" height="190" fill="{"#e9f3ff" if lit else "#0b0d12"}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="520" y="-300" width="110" height="300" fill="#0b0d12" stroke="{INK}" stroke-width="6"/>'
            f'<g id="{pid}clk"><rect x="300" y="-400" width="180" height="56" rx="6" fill="#0b0c10" stroke="{INK}" stroke-width="4"/>'
            f'<text id="{pid}clkt" x="390" y="-360" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="36" fill="{RED}">03:16</text></g>'
            + glow +
            f'<rect x="-560" y="-640" width="1120" height="80" fill="#d9dde6" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-560" y="-580" width="1120" height="20" fill="{RED}"/>'
            f'<text x="0" y="-588" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="#1a1d24">TANKSTELLE · 24 H</text>'
            + "".join(f'<rect x="{x}" y="-560" width="36" height="560" fill="#9aa0b0" stroke="{INK}" stroke-width="6"/>' for x in (-500, 464))
            + "".join(f'<g transform="translate({x},0)"><rect x="-50" y="-230" width="100" height="230" rx="8" fill="#c9ccd6" stroke="{INK}" stroke-width="6"/>'
                      f'<rect x="-34" y="-200" width="68" height="44" fill="#0b2a18"/><path d="M50,-150 q40,0 40,60 v40" stroke="{INK}" stroke-width="8" fill="none"/></g>'
                      for x in (-220, 60))
            + (f'<path d="M-440,-560 L-560,0 M440,-560 L560,0" stroke="#fff6d8" stroke-width="6" opacity=".25"/>' if lit else "")
            + '</g>')
