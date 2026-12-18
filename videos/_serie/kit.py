"""Serien-Baukasten THE LAST NIGHT (aus Folge 1 v1 extrahiert, dort unverändert gelassen).
Zeitachse (tl, scenes, TICKS), Kamera-Szenen, Held-Rig mit Mimik/Gehen/Zittern, Monster-/Gegenstands-Bewegung,
Kuppeln, Auswahl-Roulette, Labor-Kulissen (Wand, Gang, Monitor, 03:17-Uhr, Warnlicht, Kamera).
Benutzung: import kit as K  (Listen werden nur verändert, nie neu zugewiesen)."""
import json
import math
import random
import sys
from pathlib import Path

_HERE = Path(__file__).parent
sys.path.insert(0, str(_HERE))
import cast as C   # noqa: E402
import film as F   # noqa: E402
import outcast as O   # noqa: E402  THE OUTCAST: einzige Zeichnung des Protagonisten

W, H = 1080, 1920
RED = "#ff2a2a"
INK = "#0b0b0e"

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


def loop(t0, t1, sel, period, frm, to, ease="sine.inOut", late=False):
    """yoyo loop that ends exactly inside [t0, t1]. late=True: Startwert erst ab t0 (sonst sofort gerendert –
    bei Szenen, die vor t0 schon sichtbar sind, leckt der Startwert nach vorn)."""
    n = int((t1 - t0) / period)
    if n < 1:
        return
    tween(t0, sel, round(period, 3), ease=ease, frm=frm, late=late, yoyo=True, repeat=n - 1, **to)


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


# ----------------------------------------------------------------- hero rig: THE OUTCAST (outcast.py) + Bewegungen
_PENDING = []
HERO_WIN, EXPR = {}, {}
_EXPR_GROUPS = O.GROUPS
_EXPRS = O.EXPRS
HP = O.PIVOT
BODY = f"{O.PIVOT['bd'][0]} {O.PIVOT['bd'][1]}"


def _o(pt):
    return f"{pt[0]} {pt[1]}"


# Maßstab des Gegenstands in seiner Hand (Serien-Konstante; natürliche Proportionen -> kleiner als beim Sleepwalker)
HELD = {"mirror": 0.18, "tracker": 0.16, "flashlight": 0.19, "keycard": 0.15, "timekeeper": 0.17, "uv_lamp": 0.2}
MIRROR_HELD = HELD["mirror"]


def hero_at(x, y, s, expr="neutral", sitting=False, mirror=False, item=None, back=False):
    """THE OUTCAST (Serien-Protagonist). item: Gegenstand in der rechten Hand, Gruppe {pid}hm, Zeichnung {pid}M.
    back=True: von hinten (Rückansicht im selben Rig, siehe turn_around)."""
    pid = uid("h")
    _PENDING.append(pid)
    EXPR[pid] = [(-1, expr)]
    hold = ""
    item = item or ("mirror" if mirror else None)
    if item:
        sc = HELD.get(item, 0.16)
        hold = f'<g id="{pid}hm"><g transform="translate(0,{-150 * sc:.0f}) scale({sc})">{C.item(item, pid + "M")}</g></g>'
    svgh = f'<g transform="translate({x},{y}) scale({s})">{O.outcast(pid, expr, sitting, hold=hold, back=back)}</g>'
    return pid, svgh


def _attach(sid, start, end):
    while _PENDING:
        pid = _PENDING.pop(0)
        dur = end - start
        HERO_WIN[pid] = (start, end)
        n = max(0, int(dur / 1.4) - 1)
        # Atmen, leichtes Kopfwiegen; Haare, Kapuzenrand und Kordeln bewegen sich etwas mit
        tween(start, f"#{pid}bd", 1.4, ease="sine.inOut", frm={"scaleY": 1, "svgOrigin": BODY}, scaleY=1.012, yoyo=True, repeat=n)
        tween(start, f"#{pid}hd", round(dur, 3), ease="sine.inOut", frm={"rotation": -1.2, "svgOrigin": _o(HP["hd"])}, rotation=1.2)
        loop(start, end, f"#{pid}hr", 1.9, {"skewX": -2, "svgOrigin": "0 -720"}, {"skewX": 2.5})
        loop(start + 0.3, end, f"#{pid}hood", 2.3, {"scale": 1, "svgOrigin": "0 -600"}, {"scale": 1.008})
        loop(start + 0.1, end, f"#{pid}ds", 1.3, {"rotation": -3, "svgOrigin": "0 -486"}, {"rotation": 3})
        # kleine Blicksprünge der Augen (kein starrer Blick): alle ~1,7 s ein kurzer Sprung, dann zurück
        t, k = start + 0.9 + (int(pid[1:]) % 3) * 0.4, 0
        while t < end - 0.5:
            dx = (3, -3, 2, -2)[k % 4]
            tween(t, f"#{pid}ey", 0.06, ease="power2.out", x=dx)
            tween(t + 0.7, f"#{pid}ey", 0.08, ease="power2.out", x=0)
            t += 1.7 + (k % 3) * 0.35; k += 1


def expr(pid, t, name, fade=0.1):
    """Ausdruck wechseln: kurze Überblendung (fade s) statt hartem Umschalten"""
    prev = _expr_at(pid, t) if EXPR.get(pid) else None
    EXPR[pid].append((t, name))
    on = _EXPRS[name]
    old = _EXPRS.get(prev, ()) if prev else ()
    for g in _EXPR_GROUPS:
        if g in on and g not in old:
            tween(t, f"#{pid}{g}", fade, ease="power1.out", opacity=1, late=True)
        elif g in old and g not in on:
            tween(t, f"#{pid}{g}", fade, ease="power1.in", opacity=0, late=True)
        else:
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
            cur = _expr_at(pid, t)
            if not near and cur in O.BLINKABLE:
                eg = O.eye_group(cur)
                at(t, f"#{pid}{eg}", opacity=0); at(t, f"#{pid}e_c", opacity=1)
                at(t + 0.12, f"#{pid}{eg}", opacity=1); at(t + 0.12, f"#{pid}e_c", opacity=0)
            t += 2.6 + (int(pid[1:]) % 4) * 0.3


def look(pid, t, dx, dur=0.12):
    """Blick zur Seite: Gesicht wandert ein wenig, der Kopf dreht mit (dx wie früher, ±40 = ganz zur Seite)"""
    tween(t, f"#{pid}fc", dur, ease="power2.out", x=round(dx * 0.5, 1))
    tween(t, f"#{pid}hd", max(dur, 0.25), ease="power2.out", rotation=round(dx * 0.12, 1), svgOrigin=_o(HP["hd"]))


def tremble(pid, t0, t1, amp=3):
    t, k = t0, 0
    while t < t1:
        at(t, f"#{pid}", x=amp if k % 2 else -amp)
        t += 0.05; k += 1
    at(t1, f"#{pid}", x=0)


def lean(pid, t, deg, dur=0.6):
    tween(t, f"#{pid}bd", dur, ease="power2.out", rotation=deg, svgOrigin=BODY)


def walk(pid, t0, t1, dx, step=0.5, run=False, carry=True):
    """Gehen/Rennen: Beine und Arme schwingen gegenläufig, beim Rennen Oberkörper vor, Körper federt"""
    n = max(1, int((t1 - t0) / step))
    a = 19 if run else 11          # lange Beine: kleine Winkel, sonst Spagat
    rep = n - 1
    tween(t0, f"#{pid}ll", step, ease="sine.inOut", frm={"rotation": -a, "svgOrigin": _o(HP["ll"])}, rotation=a, yoyo=True, repeat=rep, late=True)
    tween(t0, f"#{pid}lr", step, ease="sine.inOut", frm={"rotation": a, "svgOrigin": _o(HP["lr"])}, rotation=-a, yoyo=True, repeat=rep, late=True)
    tween(t0, f"#{pid}al", step, ease="sine.inOut", frm={"rotation": a * 0.9, "svgOrigin": _o(HP["al"])}, rotation=-a * 0.9, yoyo=True, repeat=rep, late=True)
    ka = 0.3 if carry else 0.9          # der Arm mit dem Gegenstand schwingt nur wenig
    tween(t0, f"#{pid}ar", step, ease="sine.inOut", frm={"rotation": -a * ka, "svgOrigin": _o(HP["ar"])}, rotation=a * ka, yoyo=True, repeat=rep, late=True)
    tween(t0, f"#{pid}bd", step / 2, ease="sine.inOut", frm={"y": 0}, y=-6 if run else -3, yoyo=True, repeat=n * 2 - 1, late=True)
    if run:
        lean(pid, t0, 7, 0.2)
        tween(t0, f"#{pid}hood", 0.3, ease="power1.out", rotation=-4, svgOrigin="0 -600")
    tween(t0, f"#{pid}", round(t1 - t0, 3), ease="none", frm={"x": 0}, x=dx, late=True)


# ---- Bewegungs-Set THE OUTCAST (Nutzer-Liste: umsehen, zurückweichen, erschrecken, verstecken/beobachten,
#      untersuchen, Tür öffnen, umdrehen bei Geräusch, Erleichterung). Ruhig und glaubwürdig, nie übertrieben.
def look_around(pid, t0, t1):
    """vorsichtiges Umsehen: links – Pause – rechts – Pause – zurück; misstrauischer Blick"""
    d = (t1 - t0) / 5
    expr(pid, t0, "suspicious")
    look(pid, t0, -36, 0.3); look(pid, t0 + 2 * d, 34, 0.35); look(pid, t0 + 4 * d, 0, 0.3)


def back_away(pid, t0, t1, dx=-120):
    """langsames Zurückweichen: kleine Schritte, Oberkörper leicht zurück, Blick bleibt vorn"""
    walk(pid, t0, t1, dx, step=0.55)
    lean(pid, t0, -4, 0.5)
    tween(t1, f"#{pid}bd", 0.4, ease="power2.out", rotation=0, svgOrigin=BODY)


def startle(pid, t, back=-14):
    """erschrockenes Reagieren: kurzes Zusammenzucken nach oben, Schultern hoch, Arme leicht vor den Körper"""
    expr(pid, t, "shock")
    tween(t, f"#{pid}bd", 0.09, ease="power3.out", y=-14, scaleY=1.03, svgOrigin=BODY)
    tween(t + 0.09, f"#{pid}bd", 0.35, ease="power2.out", y=0, scaleY=1, rotation=back * 0.3, svgOrigin=BODY)
    tween(t, f"#{pid}al", 0.15, ease="power2.out", rotation=back, svgOrigin=_o(HP["al"]))
    tween(t, f"#{pid}ar", 0.15, ease="power2.out", rotation=-back, svgOrigin=_o(HP["ar"]))
    tween(t + 0.6, f"#{pid}al", 0.5, ease="sine.inOut", rotation=0, svgOrigin=_o(HP["al"]))
    tween(t + 0.6, f"#{pid}ar", 0.5, ease="sine.inOut", rotation=0, svgOrigin=_o(HP["ar"]))


def hide(pid, t, dur=0.45):
    """Ducken / Verstecken: nur die Beine knicken ein (keine Verzerrung von Kopf und Körper), Oberkörper sinkt und
    neigt sich vor, Kopf eingezogen"""
    for side, x in (("ll", -20), ("lr", 20)):
        tween(t, f"#{pid}{side}", dur, ease="power2.out", scaleY=0.64, rotation=16 if x < 0 else -16, svgOrigin=f"{x} 0")
    tween(t, f"#{pid}bd", dur, ease="power2.out", y=107, rotation=7, svgOrigin=BODY)
    tween(t, f"#{pid}hd", dur, ease="power2.out", y=10)


duck = hide


def peek(pid, t, deg=-10, dur=0.5):
    """Beobachten aus dem Versteck: Oberkörper zur Seite, konzentrierter Blick"""
    expr(pid, t, "focused")
    lean(pid, t, deg, dur)


def stand_up(pid, t, dur=0.5):
    for side, x in (("ll", -20), ("lr", 20)):
        tween(t, f"#{pid}{side}", dur, ease="power2.inOut", scaleY=1, rotation=0, svgOrigin=f"{x} 0")
    tween(t, f"#{pid}bd", dur, ease="power2.inOut", y=0, rotation=0, svgOrigin=BODY)
    tween(t, f"#{pid}hd", dur, ease="power2.inOut", y=0)
    lean(pid, t, 0, dur)


def inspect(pid, t0, t1):
    """Gegenstand untersuchen: rechte Hand hebt ihn vor die Brust, Kopf neigt sich, konzentriert"""
    expr(pid, t0, "focused")
    tween(t0, f"#{pid}ar", 0.5, ease="power2.out", rotation=34, svgOrigin=_o(HP["ar"]))   # Hand mit Gegenstand vor den Bauch
    tween(t0, f"#{pid}hd", 0.5, ease="power2.out", rotation=6, y=4, svgOrigin=_o(HP["hd"]))
    tween(t1 - 0.4, f"#{pid}ar", 0.4, ease="sine.inOut", rotation=0, svgOrigin=_o(HP["ar"]))
    tween(t1 - 0.4, f"#{pid}hd", 0.4, ease="sine.inOut", rotation=0, y=0, svgOrigin=_o(HP["hd"]))


def reach(pid, t, side="al", deg=70, hold=0.6):
    """Tür öffnen / nach etwas greifen: Arm seitlich nach außen-oben (deg > 0 = vom Körper weg), kurz halten, zurück"""
    sgn = 1 if side == "al" else -1
    tween(t, f"#{pid}{side}", 0.35, ease="power2.out", rotation=deg * sgn, svgOrigin=_o(HP[side]))
    lean(pid, t, -4 * sgn, 0.35)
    tween(t + 0.35 + hold, f"#{pid}{side}", 0.4, ease="sine.inOut", rotation=0, svgOrigin=_o(HP[side]))
    lean(pid, t + 0.35 + hold, 0, 0.4)


def turn_around(pid, t, to_back=True, dur=0.36):
    """sich umdrehen (z. B. bei einem Geräusch): Figur wird schmal, Vorder-/Rückansicht wechseln, wieder breit"""
    h = dur / 2
    tween(t, f"#{pid}", h, ease="power2.in", scaleX=0.12, svgOrigin="0 0")
    for g in ("bkh", "bkt"):
        at(t + h, f"#{pid}{g}", opacity=1 if to_back else 0)
    tween(t + h, f"#{pid}", h, ease="power2.out", scaleX=1, svgOrigin="0 0")


def relief(pid, t):
    """Erleichterung: Augen zu, Schultern sinken mit einem langen Ausatmen, dann ruhig"""
    expr(pid, t, "relief")
    tween(t, f"#{pid}bd", 0.25, ease="power2.out", scaleY=1.025, svgOrigin=BODY)
    tween(t + 0.25, f"#{pid}bd", 0.9, ease="sine.inOut", scaleY=0.975, y=4, svgOrigin=BODY)
    tween(t + 1.15, f"#{pid}bd", 0.6, ease="sine.inOut", scaleY=1, y=0, svgOrigin=BODY)


# ---- v3-Bewegungen (Charakter-Vorgabe 18.12.2026): vorsichtig gehen, abrupt anhalten, über die Schulter schauen,
#      zeigen, erschöpft stehen. Körpersprache passt immer zum Ausdruck.
def cautious_walk(pid, t0, t1, dx):
    """vorsichtiges Gehen: kleine langsame Schritte, Oberkörper leicht vor, Arme nah am Körper, unsicherer Blick"""
    expr(pid, t0, "unsure")
    walk(pid, t0, t1, dx, step=0.7)
    lean(pid, t0, 4, 0.5)
    tween(t0, f"#{pid}al", 0.4, ease="power2.out", rotation=10, svgOrigin=_o(HP["al"]))
    lean(pid, t1, 0, 0.4)


def abrupt_stop(pid, t, name="surprise"):
    """abruptes Anhalten: Körper kippt kurz nach vorn und federt zurück, Arme schwingen nach, Ausdruck springt"""
    expr(pid, t, name, fade=0.05)
    tween(t, f"#{pid}bd", 0.1, ease="power3.out", rotation=8, svgOrigin=BODY)
    tween(t + 0.1, f"#{pid}bd", 0.4, ease="back.out(3)", rotation=0, svgOrigin=BODY)
    for side, d in (("al", -18), ("ar", 18)):
        tween(t, f"#{pid}{side}", 0.1, ease="power3.out", rotation=d, svgOrigin=_o(HP[side]))
        tween(t + 0.1, f"#{pid}{side}", 0.5, ease="back.out(2)", rotation=0, svgOrigin=_o(HP[side]))
    for side, x in (("ll", -20), ("lr", 20)):
        tween(t, f"#{pid}{side}", 0.08, ease="power3.out", rotation=0, svgOrigin=f"{x} -298")


def look_over_shoulder(pid, t, dur=1.0, name="fear"):
    """über die Schulter schauen: Rückansicht, der Kopf dreht sich zur Kamera, dann wieder nach vorn"""
    at(t, f"#{pid}bkt", opacity=1)
    tween(t, f"#{pid}bkh", 0.25, ease="power2.out", opacity=0)
    expr(pid, t, name)
    tween(t, f"#{pid}hd", 0.3, ease="power2.out", rotation=-8, svgOrigin=_o(HP["hd"]))
    tween(t + dur, f"#{pid}bkh", 0.2, ease="power2.in", opacity=1)
    tween(t + dur, f"#{pid}hd", 0.3, ease="sine.inOut", rotation=0, svgOrigin=_o(HP["hd"]))


def point(pid, t, hold=0.8, side="ar"):
    """auf etwas zeigen: Arm geht gerade zur Seite hoch, Blick folgt"""
    sgn = -1 if side == "ar" else 1
    tween(t, f"#{pid}{side}", 0.3, ease="back.out(1.6)", rotation=-95 * sgn, svgOrigin=_o(HP[side]))
    look(pid, t, 30 if side == "ar" else -30, 0.25)
    tween(t + 0.3 + hold, f"#{pid}{side}", 0.4, ease="sine.inOut", rotation=0, svgOrigin=_o(HP[side]))
    look(pid, t + 0.3 + hold, 0, 0.3)


def exhausted_stand(pid, t0, t1):
    """erschöpft stehen: Schultern hängen, Kopf gesenkt, schweres Atmen"""
    expr(pid, t0, "exhausted")
    tween(t0, f"#{pid}hd", 0.6, ease="sine.inOut", rotation=7, y=8, svgOrigin=_o(HP["hd"]))
    for side, d in (("al", 5), ("ar", -5)):
        tween(t0, f"#{pid}{side}", 0.6, ease="sine.inOut", rotation=d, svgOrigin=_o(HP[side]))
    loop(t0, t1, f"#{pid}bd", 0.8, {"scaleY": 0.99, "svgOrigin": BODY}, {"scaleY": 1.025})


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
    if kind == "underneath":  # nie der Körper: Finger trommeln/tasten, Arme wiegen ruckartig, winzige Augen blinzeln im Spalt
        for side, sg in (("al", -1), ("ar", 1)):
            loop(t0 + (0.2 if sg > 0 else 0), t1, f"#{p}{side}", rr(rng, 1.1, 1.5), {"rotation": -3 * sg, "svgOrigin": _o(P[side])}, {"rotation": 4 * sg},
                 ease="steps(4)" if not calm else "sine.inOut")
            loop(t0, t1, f"#{p}f{side}", 0.18, {"scaleY": 1, "svgOrigin": f"{sg * 250} -960"}, {"scaleY": 0.82})
        t = t0 + rr(rng, 0.3, 0.9)
        while t < t1 - 0.3:
            at(t, f"#{p}ey", scaleY=0.1, svgOrigin="0 -4")
            at(t + 0.1, f"#{p}ey", scaleY=1, svgOrigin="0 -4")
            t += rr(rng, 0.9, 1.8)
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
        lines = [w for ln in ability.split(". ") if ln for w in wrap_words(ln.rstrip(".") + ".", 32)]
        fs = 38 if len(lines) <= 2 else 32
        txt = "".join(f'<text x="540" y="{y0 + 158 + j*(fs + 8)}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{fs}" fill="#fff">{ln}</text>' for j, ln in enumerate(lines))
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
    """sein Arm von unten ins Bild (POV): dunkelroter Kapuzenjacken-Ärmel, blasse Hand (outcast.sleeve_from_bottom)"""
    return O.sleeve_from_bottom(x, y, s, ang, hid=hid or uid("hn"), clip_id=uid("slc"))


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


def film_grain(here, total):
    import numpy as np
    from PIL import Image
    rs = np.random.RandomState(9)
    n = rs.normal(128, 46, (360, 360)).clip(0, 255).astype("uint8")
    a = np.full((360, 360), 70, "uint8")
    Image.fromarray(np.dstack([n, n, n, a]), "RGBA").save(Path(here) / "assets" / "grain.png")
    rng = random.Random(3)
    t = 0.0
    while t < total - 0.1:
        at(t, "#grainl", x=rng.randint(-170, 0), y=rng.randint(-170, 0))
        t = round(t + 1 / 12, 4)
    return f'<div id="film" class="clip" data-start="0" data-duration="{total}" data-track-index="7"><div id="grainl"></div></div>'


def page(total, extra, css_extra=""):
    return f"""<!doctype html>
<html lang="de" data-resolution="portrait">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>{CSS}{css_extra}</style>
</head>
<body>
{DEFS}
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
{''.join(scenes)}
{extra}
<audio id="mix" class="clip" data-start="0" data-duration="{total}" data-track-index="9" src="assets/mix.m4a"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
tl.set({{}}, {{}}, {total});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""


def wrap_words(txt, n=22):
    out, cur = [], ""
    for w in txt.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    return out + ([cur] if cur else [])
