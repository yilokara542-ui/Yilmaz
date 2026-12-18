"""Eigene Bewegungsstile der 20 Monster (db20). Keine gemeinsame Laufanimation.

life(key, p, t0, t1, seed)   Leerlauf in der Kammer / Szene, typisch für die Kreatur
react(key, p, t)             Reaktion, wenn der Suchscheinwerfer sie trifft (Auswahl)
Alle Zeiten in Filmsekunden. Nutzt kit.at / tween / loop (GSAP-Zeitleiste).
"""
import random

import kit as K
import beasts as B

at, tween, loop = K.at, K.tween, K.loop


def _o(key, part):
    x, y = B.PIVOT[key][part]
    return f"{x} {y}"


def _jerks(rng, t0, t1, sel, svg, vals, gap=(0.6, 1.3), hold=0.0):
    t = t0 + rng.uniform(0.05, 0.4)
    while t < t1 - 0.2:
        at(t, sel, rotation=rng.choice(vals), svgOrigin=svg)
        t += rng.uniform(*gap)


def life(key, p, t0, t1, seed=1):
    if t1 - t0 < 0.3:
        return
    rng = random.Random(seed)
    o = lambda part: _o(key, part)  # noqa: E731
    f = globals().get("_" + key)
    f(p, t0, t1, rng, o)


# ------------------------------------------------------------------ einzelne Stile
def _laughing_man(p, t0, t1, rng, o):
    """unberechenbar: Einfrieren, Kopf ruckt in Stufen schief, plötzliche Seitsprünge"""
    _jerks(rng, t0, t1, f"#{p}hd", o("hd"), (-14, -24, -36, 0, 10, 22), (0.35, 0.9))
    t = t0 + rng.uniform(0.3, 0.8)
    while t < t1 - 0.4:
        dx = rng.choice((-40, 40, -24, 30))
        tween(t, f"#{p}", 0.12, ease="power4.out", x=dx, late=True)
        tween(t + 0.12, f"#{p}", 0.2, ease="back.out(3)", x=0, late=True)
        at(t, f"#{p}al", rotation=rng.choice((-30, 20)), svgOrigin=o("al"))
        at(t + 0.3, f"#{p}al", rotation=0, svgOrigin=o("al"))
        t += rng.uniform(1.0, 1.8)


def _tall_one(p, t0, t1, rng, o):
    """fast regungslos: Kopf neigt sich sehr langsam, Finger strecken sich"""
    loop(t0, t1, f"#{p}hd", 4.0, {"rotation": -2, "svgOrigin": o("hd")}, {"rotation": 8})
    loop(t0 + 0.5, t1, f"#{p}fal", 2.6, {"scaleY": 1, "svgOrigin": "-150 -476"}, {"scaleY": 1.12})


def _hollow_sister(p, t0, t1, rng, o):
    """schwebt auf fester Höhe, Kopf dreht ohne Körper (Ruck), Saum raucht"""
    loop(t0, t1, f"#{p}bd", 3.0, {"y": 0}, {"y": -14})
    loop(t0, t1, f"#{p}hd", 3.0, {"y": 0}, {"y": -14})
    loop(t0, t1, f"#{p}fx", 1.4, {"opacity": .5, "y": 0}, {"opacity": .9, "y": 8})
    _jerks(rng, t0, t1, f"#{p}hd", o("hd"), (0, -18, 16, 0), (1.0, 1.8))


def _broken_mascot(p, t0, t1, rng, o):
    """mechanisch: Kopf in Rasterschritten, Winken in Rucken, Funken am Ohr"""
    t = t0 + 0.1
    a = 0
    while t < t1 - 0.15:
        a = rng.choice((-15, 0, 15, 30, 0))
        at(t, f"#{p}hd", rotation=a, svgOrigin=o("hd"))
        t += rng.choice((0.25, 0.5, 0.75))
    t = t0 + rng.uniform(0.2, 0.6)
    while t < t1 - 0.6:
        for k, deg in enumerate((-40, -80, -60, -80, -40, 0)):
            at(t + k * 0.12, f"#{p}ar", rotation=deg, svgOrigin=o("ar"))
        at(t + 0.05, f"#{p}sp", opacity=1)
        at(t + 0.15, f"#{p}sp", opacity=0)
        t += rng.uniform(1.4, 2.2)
    loop(t0, t1, f"#{p}ey2", 0.9, {"rotation": -8, "svgOrigin": "-54 -870"}, {"rotation": 8})


def _abomination(p, t0, t1, rng, o):
    """schwer: Buckel hebt sich, Herz pulsiert, großer Arm schleift"""
    loop(t0, t1, f"#{p}bd", 1.6, {"scaleY": 1, "svgOrigin": o("bd")}, {"scaleY": 1.03})
    loop(t0, t1, f"#{p}hz", 0.45, {"opacity": .7}, {"opacity": 1})
    loop(t0, t1, f"#{p}ar", 2.2, {"rotation": 0, "svgOrigin": o("ar")}, {"rotation": -4})
    _jerks(rng, t0, t1, f"#{p}hd", o("hd"), (-6, 4, 10), (0.9, 1.6))


def _nightmare(p, t0, t1, rng, o):
    """Schattenfäden wehen, Hut kippt langsam, Gestalt verwischt kurz (Schattensprung)"""
    loop(t0, t1, f"#{p}fx", 0.9, {"y": 0, "opacity": .6}, {"y": 10, "opacity": 1})
    loop(t0, t1, f"#{p}hat", 3.2, {"rotation": 0, "svgOrigin": "0 -1000"}, {"rotation": 6})
    t = t0 + rng.uniform(0.6, 1.4)
    while t < t1 - 0.4:
        tween(t, f"#{p}", 0.08, ease="none", opacity=0.15, x=rng.choice((-30, 30)), late=True)
        tween(t + 0.12, f"#{p}", 0.1, ease="none", opacity=1, x=0, late=True)
        t += rng.uniform(1.6, 2.6)


def _weeping_girl(p, t0, t1, rng, o):
    """schwebt und schwankt, Haare wellen, Tränen tropfen"""
    loop(t0, t1, f"#{p}bd", 2.0, {"y": 0, "rotation": -2, "svgOrigin": o("bd")}, {"y": -24, "rotation": 2})
    loop(t0, t1, f"#{p}hd", 2.0, {"y": 0, "rotation": -2, "svgOrigin": o("bd")}, {"y": -24, "rotation": 2})
    loop(t0, t1, f"#{p}hr", 1.3, {"skewX": -2, "svgOrigin": o("hr")}, {"skewX": 3})
    loop(t0, t1, f"#{p}tr", 0.8, {"y": 0, "opacity": 1}, {"y": 40, "opacity": .2}, ease="power1.in")


def _crawler(p, t0, t1, rng, o):
    """vielgliedrig: Beine laufen in Wellen, Fühler tasten, Mandibeln klicken, dann Erstarren"""
    for k in range(7):
        for s in "ab":
            loop(t0 + k * 0.05, t1, f"#{p}lg{k}{s}", 0.22, {"rotation": -6 if s == "a" else 6, "svgOrigin": f"{B.CR_SEG[k][0]} {B.CR_SEG[k][1]}"},
                 {"rotation": 6 if s == "a" else -6})
    loop(t0, t1, f"#{p}fu", 0.6, {"rotation": -4, "svgOrigin": "90 -1030"}, {"rotation": 5})
    loop(t0, t1, f"#{p}ml", 0.18, {"rotation": 0, "svgOrigin": o("ml")}, {"rotation": 14})
    loop(t0, t1, f"#{p}mr", 0.18, {"rotation": 0, "svgOrigin": o("mr")}, {"rotation": -14})
    loop(t0, t1, f".{p}spr", 0.5, {"opacity": .5}, {"opacity": 1})


def _porcelain_doll(p, t0, t1, rng, o):
    """minimal: nur die Augen wandern; zwischen Momenten steht sie anders (harte Posenwechsel)"""
    t = t0 + 0.4
    while t < t1 - 0.2:
        dx = rng.choice((-5, 0, 5))
        at(t, f"#{p}pl", x=dx)
        at(t, f"#{p}pr", x=dx)
        t += rng.uniform(0.7, 1.4)
    t = t0 + rng.uniform(0.8, 1.6)
    while t < t1 - 0.2:
        at(t, f"#{p}hd", rotation=rng.choice((-12, 0, 14, 20)), svgOrigin=o("hd"))
        at(t, f"#{p}al", rotation=rng.choice((0, -20, 15)), svgOrigin=o("al"))
        t += rng.uniform(1.6, 2.4)


def _mimic(p, t0, t1, rng, o):
    """Kehlsack pulsiert, Kopf kippt lauschend, Gesichter flackern auf der leeren Fläche"""
    loop(t0, t1, f"#{p}sac", 0.6, {"scale": 1, "svgOrigin": "0 -796"}, {"scale": 1.25})
    _jerks(rng, t0, t1, f"#{p}hd", o("hd"), (-20, 0, 18, -8), (0.7, 1.3))
    t = t0 + rng.uniform(0.5, 1.2)
    while t < t1 - 0.3:
        at(t, f"#{p}fc", opacity=1)
        at(t + 0.15, f"#{p}fc", opacity=0)
        t += rng.uniform(1.2, 2.0)


def _hollow_deer(p, t0, t1, rng, o):
    """steht tot still, Ohren zucken einzeln, Licht im Brustkorb pulsiert, Kopf dreht ruckartig weit"""
    loop(t0, t1, f"#{p}lt", 1.2, {"opacity": .3}, {"opacity": .7})
    t = t0 + rng.uniform(0.1, 0.4)
    while t < t1 - 0.2:
        ear = rng.choice(("el", "er"))
        at(t, f"#{p}{ear}", rotation=-20 if ear == "el" else 20, svgOrigin="-180 -970" if ear == "el" else "-180 -970")
        at(t + 0.1, f"#{p}{ear}", rotation=0, svgOrigin="-180 -970")
        t += rng.uniform(0.5, 1.1)
    _jerks(rng, t0, t1, f"#{p}hd", o("hd"), (0, -8, 12, 0), (1.3, 2.2))


def _drowned(p, t0, t1, rng, o):
    """schweres Waten am Platz, Wasser schwappt im Helm, Tropfen fallen"""
    loop(t0, t1, f"#{p}wt", 0.9, {"rotation": -6, "svgOrigin": "0 -820"}, {"rotation": 6})
    loop(t0, t1, f"#{p}bd", 2.4, {"rotation": -1.5, "svgOrigin": o("bd")}, {"rotation": 1.5})
    loop(t0, t1, f"#{p}hd", 2.4, {"rotation": -2, "svgOrigin": o("hd")}, {"rotation": 2})
    loop(t0, t1, f".{p}drip", 0.7, {"y": 0, "opacity": 1}, {"y": 60, "opacity": 0}, ease="power1.in")


def _widow(p, t0, t1, rng, o):
    """lange Pause, dann tippt ein Bein nach dem anderen (Kaskade); Schleier weht; Sanduhr glüht"""
    loop(t0, t1, f"#{p}hg", 0.8, {"opacity": .7}, {"opacity": 1})
    loop(t0, t1, f"#{p}vl", 1.8, {"skewX": -2, "svgOrigin": "0 -580"}, {"skewX": 2})
    t = t0 + rng.uniform(0.6, 1.2)
    while t < t1 - 0.8:
        for k in range(4):
            for s in "ab":
                sel = f"#{p}g{k}{s}"
                orig = f"{-40 if s == 'a' else 40} -420"
                at(t + k * 0.06 + (0.03 if s == "b" else 0), sel, rotation=-5 if s == "a" else 5, svgOrigin=orig)
                at(t + k * 0.06 + 0.12, sel, rotation=0, svgOrigin=orig)
        t += rng.uniform(1.5, 2.6)


def _scarecrow(p, t0, t1, rng, o):
    """hängt starr, Stroh weht, Glut flackert; ab und zu fällt der Kopf zur Seite und richtet sich auf"""
    loop(t0, t1, f"#{p}ey", 0.25, {"opacity": .6}, {"opacity": 1}, ease="none")
    loop(t0, t1, f"#{p}al", 1.7, {"rotation": 0, "svgOrigin": o("al")}, {"rotation": 4})
    loop(t0 + 0.4, t1, f"#{p}ar", 1.9, {"rotation": 0, "svgOrigin": o("ar")}, {"rotation": -4})
    t = t0 + rng.uniform(0.8, 1.6)
    while t < t1 - 1.0:
        tween(t, f"#{p}hd", 0.3, ease="bounce.out", rotation=rng.choice((-28, 26)), svgOrigin=o("hd"), late=True)
        tween(t + 0.7, f"#{p}hd", 0.5, ease="power2.inOut", rotation=0, svgOrigin=o("hd"), late=True)
        t += rng.uniform(2.0, 3.0)


def _horned_king(p, t0, t1, rng, o):
    """schwer und still: Glut im Sehschlitz atmet, Umhang weht, langsames Heben des Kopfes"""
    loop(t0, t1, f"#{p}ey", 1.4, {"opacity": .55}, {"opacity": 1})
    loop(t0, t1, f"#{p}cp", 2.2, {"skewX": -1.5, "svgOrigin": o("cp")}, {"skewX": 1.5})
    loop(t0, t1, f"#{p}hd", 3.4, {"rotation": 0, "y": 0, "svgOrigin": o("hd")}, {"rotation": -3, "y": -6})


def _doctor(p, t0, t1, rng, o):
    """klinisch: neigt den Kopf beim Untersuchen, Linsen pulsieren, Tasche ruht"""
    loop(t0, t1, f"#{p}ey", 1.0, {"opacity": .7}, {"opacity": 1})
    t = t0 + rng.uniform(0.3, 0.8)
    while t < t1 - 0.6:
        a = rng.choice((-14, 12, -8))
        tween(t, f"#{p}hd", 0.5, ease="power2.inOut", rotation=a, svgOrigin=o("hd"), late=True)
        t += rng.uniform(1.3, 2.0)
    loop(t0, t1, f"#{p}bag", 2.0, {"rotation": -2, "svgOrigin": "165 -370"}, {"rotation": 2})


def _machine(p, t0, t1, rng, o):
    """robotisch: Sensorkopf schwenkt in festen Bögen, Scanbalken wandert, Antenne blinkt"""
    loop(t0, t1, f"#{p}sc", 0.8, {"x": 0}, {"x": 100}, ease="none")
    loop(t0, t1, f"#{p}an", 0.3, {"opacity": 1}, {"opacity": .1}, ease="steps(1)")
    t = t0 + 0.2
    k = 0
    while t < t1 - 0.3:
        at(t, f"#{p}hd", rotation=(-8, 0, 8, 0)[k % 4], svgOrigin=o("hd"))
        k += 1
        t += 0.6


def _grinner(p, t0, t1, rng, o):
    """steht still und lächelt; das Lächeln wird breiter, Kopf kippt langsam"""
    loop(t0, t1, f"#{p}mo", 2.6, {"scaleX": 1, "svgOrigin": "40 -830"}, {"scaleX": 1.12})
    loop(t0, t1, f"#{p}hd", 3.0, {"rotation": 0, "svgOrigin": o("hd")}, {"rotation": 16})


def _raven(p, t0, t1, rng, o):
    """Vogel-Rucke in drei Positionen, Flügel sträuben sich"""
    _jerks(rng, t0, t1, f"#{p}hd", o("hd"), (-18, 0, 14), (0.3, 0.7))
    t = t0 + rng.uniform(0.6, 1.4)
    while t < t1 - 0.5:
        for s, a in (("al", -12), ("ar", 12)):
            tween(t, f"#{p}{s}", 0.12, ease="power3.out", rotation=a, svgOrigin=o(s), late=True)
            tween(t + 0.2, f"#{p}{s}", 0.3, ease="power2.inOut", rotation=0, svgOrigin=o(s), late=True)
        t += rng.uniform(1.6, 2.4)


def _forgotten(p, t0, t1, rng, o):
    """die ganze Dunkelheit atmet; Augen öffnen sich einzeln"""
    loop(t0, t1, f"#{p}bd", 2.8, {"scale": 1, "svgOrigin": "0 -40"}, {"scale": 1.02})
    loop(t0, t1, f"#{p}co", 1.6, {"opacity": .5}, {"opacity": 1})
    for k in range(len(B.FG_EYES)):
        x, y, _ = B.FG_EYES[k]
        at(t0, f"#{p}e{k}", scaleY=0.05, svgOrigin=f"{x} {y}")
        t = t0 + 0.2 + k * min(0.35, (t1 - t0) / 14)
        if t < t1:
            tween(t, f"#{p}e{k}", 0.25, ease="power2.out", scaleY=1, svgOrigin=f"{x} {y}", late=True)


# ------------------------------------------------------------------ Reaktion auf den Suchscheinwerfer
REACT = dict(
    laughing_man=("hd", -36), tall_one=("hd", 10), hollow_sister=("hd", 180), broken_mascot=("hd", 30), abomination=("hd", 10),
    nightmare=("hd", 0), weeping_girl=("hd", 0), crawler=("hd", -8), porcelain_doll=("hd", 20), mimic=("hd", -20),
    hollow_deer=("hd", -14), drowned=("hd", 6), widow=("hd", 0), scarecrow=("hd", -26), horned_king=("hd", -6),
    doctor=("hd", 16), machine=("hd", -12), grinner=("hd", 22), raven=("hd", -18), forgotten=("hd", 0))


def react(key, p, t):
    """kurze, typische Reaktion im Licht (Ruck + Augen auf)"""
    part, a = REACT[key]
    if key == "hollow_sister":           # dreht den Kopf ohne den Körper
        tween(t, f"#{p}hd", 0.2, ease="power4.out", scaleX=-1, svgOrigin=_o(key, "hd"), late=True)
        tween(t + 0.5, f"#{p}hd", 0.2, ease="power4.out", scaleX=1, svgOrigin=_o(key, "hd"), late=True)
        return
    if key == "tall_one":
        at(t, f"#{p}ey", opacity=1)
        at(t + 0.5, f"#{p}ey", opacity=0)
        return
    if key == "nightmare":
        tween(t, f"#{p}", 0.06, ease="none", opacity=0.1, late=True)
        tween(t + 0.15, f"#{p}", 0.06, ease="none", opacity=1, late=True)
        return
    if key == "machine":
        at(t, f"#{p}cone", opacity=1)
        at(t + 0.45, f"#{p}cone", opacity=0)
    if key == "weeping_girl":
        at(t, f"#{p}ey", opacity=1)
        at(t + 0.5, f"#{p}ey", opacity=0)
        return
    if key == "forgotten":
        tween(t, f"#{p}eyes", 0.1, ease="none", opacity=0.2, late=True)
        tween(t + 0.15, f"#{p}eyes", 0.2, ease="none", opacity=1, late=True)
        return
    if key == "widow":
        tween(t, f"#{p}", 0.12, ease="power3.out", y=-30, late=True)
        tween(t + 0.2, f"#{p}", 0.3, ease="power2.in", y=0, late=True)
        return
    tween(t, f"#{p}{part}", 0.1, ease="power4.out", rotation=a, svgOrigin=_o(key, part), late=True)
    tween(t + 0.45, f"#{p}{part}", 0.25, ease="power2.inOut", rotation=0, svgOrigin=_o(key, part), late=True)
