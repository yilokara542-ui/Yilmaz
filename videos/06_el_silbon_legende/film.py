"""Otto und die Legende von El Silbón. Vergangenheit: glühendes Abendrot, Schattenrisse, Hügelkamm vor dem Mond. Gegenwart: Otto am Lagerfeuer in der nächtlichen Ebene.
Der Erzähler ist nur eine Stimme und wird nie gezeigt. Das Monster spricht nie. Was es tut, folgt der Legende: Klingt sein Pfeifen fern, ist es ganz nah."""
import os, sys; os.environ.setdefault('FOLGE', os.path.dirname(os.path.abspath(__file__))); os.environ['ORTE'] = 'llanos rancho stube fluch grat hain ruine altstube'; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../studio')); from regie import *
def C(cam, ziel, fov=42, **q): return dict(cam=cam, ziel=ziel, fov=fov, **q)
ALLE = ('otto', 'silbon'); KRALL = dict(fr=(.25, 1, None), fl=(.25, 1, None))
OL, OD = (1.34, -.86), -48                                        # Otto auf dem Baumstamm am Feuer
OS = (.95, -1.75)                                                 # Otto steht
MH = (2.15, .55); MB = (-2.0, 2.3); MN = (-1.45, -.15); FERN = (2.4, 32)
def chips(t): in_hand(O.chips, O, 0, (0, -.03, -.08)); O.chips.location.z -= .10
def sitzt(t, **q):
    O.ranzen.location = (0, -50, -60); d = dict(ort=OL, dreh=OD, sitz=1, hr=(-.20, -.36, .78), fr=(.5, .3, None), hl=(.22, -.30, .74)); d.update(q); otto(t, **d)
def kauen(t): return (.25 + .25 * sin(t * 13)) * (sin(t * 1.3) > -.3)
TU = (1.22, -.52); EC = (-1.30, -.85); OT = (.48, -2.10); MT = (.30, -.92)      # alte Stube: Tür, dunkle Ecke, Mitte, hinter Otto
def fackel(t, hand=0, tief=.0):
    """Die brennende Fackel bleibt aufrecht in Ottos Faust."""
    in_hand(FACKEL, O, hand, (0, 0, -.05)); FACKEL.location.z += .04 - tief; FACKEL.rotation_euler = (.10 * sin(t * 3.1), .10 * sin(t * 2.3), 0)
def flack(t): return 1 + .05 * sin(t * 13) + .04 * sin(t * 21)
def winkel(t, ort, hoch, **q):
    """Unter der niedrigen Decke: Es passt nicht in den Raum, der Kopf hängt schief zwischen den Schultern."""
    silb(t, **{**dict(ort=ort, gross=.98, huefte=mix(.48, 1.06, hoch), knie=1 - .8 * hoch, lehne=mix(72, 44, hoch), hals=mix(0, 30, hoch), kopf=(mix(6, 26, hoch), 0, 0), starr=.85, auf=1.2, hr=mix((-.5, -.5, .1), (-.50, -.50, .75), hoch), hl=mix((.5, -.5, .1), (.50, -.50, .75), hoch), **KRALL), **q})
# ------------------------------------------------------------------ 1. Hook: schon im alten Haus
def s_hook(t, u):
    """Otto lauscht an einer alten Tür, zufrieden mit sich. Hinter ihm faltet sich etwas aus der dunklen Ecke bis unter die Decke."""
    h = k(t, .1, 1.9); lausch = 1 - k(t, W('o1', 3), W('o1', 3) + .25); ab = k(t, W('o1', 5) - .1, W('o1', 5) + .15); winkel(t, EC, h, dreh=blickwinkel(EC, TU) - 40, kopf=(mix(6, 22, h), 0, -40 * h))
    otto(t, ort=TU, dreh=mix(-4, 14, lausch), kopf=(-4, 9 * lausch, 22 * lausch - 14 * ab), hr=(-.47, -.02, .80), fr=(.9, .1, None), hl=mix(mix((.28, -.14, .60), (.33, -.05, 1.20), lausch), (.42, -.42, 1.0), ab), fl=(.12, .5, None), dl=(0, -.1, 1) if lausch > .5 else None, lau=.6, auf=.22 - blinz(t, .4), braue=(10, -6), fest=True); fackel(t); return B(*ALLE, az=-26, daz=-7, el=1, fov=40, oben=.17, unten=.24, ab=dict(otto=.30, silbon=.30), hell=flack(t), zeit=(.2, 1))
def s_bild2(t, u):
    """Von der Seite: Die Kralle schwebt schon über seiner Cap. Er merkt nichts."""
    a = E['bild2']; g = k(t, a + .05, a + 1.5); o = mix(EC, (-.10, -.70), g); winkel(t, o, 1, dreh=blickwinkel(EC, TU) - 6, hl=mix((.50, -.50, .75), (.22, -1.22, 1.32), g), dl=(0, -.6, -.8), mund=(.06 + .30 * g, .155, 1.2, 0), kopf=(26, knack(t, a + .1, 0, 16, 34), 0)); otto(t, ort=TU, dreh=4, kopf=(0, 5, -6), hr=(-.47, -.02, .80), fr=(.9, .1, None), hl=(.28, -.14, .60), lau=.9, auf=.12 - blinz(t, .4), braue=(10, -6), fest=True); fackel(t); return B(*ALLE, az=34, daz=8, el=4, fov=42, oben=.14, hell=flack(t))
# ------------------------------------------------------------------ 2. Die Legende
ST = (-1.15, -.55); PH = 20
def sohn_sitzt(t, **q):
    GLOB['stuhl'].location = (*ST, 0); GLOB['stuhl'].rotation_euler = (0, 0, PH * RAD); mensch(t, SOHN, .7, **{**dict(ort=ST, dreh=PH, sitz=1, lehne=-10, kopf=(-6, 0, 0), auf=.15 - blinz(t, .7), hr=(-.34, -.20, .74), hl=(.34, -.20, .74), mund=(0, .07, -.6, .5)), **q})
def s_rancho(t, u):
    """Abendrot: das Lehmhaus in der Ebene. Der Vater bringt dem Sohn das Essen, der thront auf seinem Stuhl."""
    a = E['alt']; s = 1.7 * (t - a); p = V((3.3, -2.0)) + (V((-.15, -1.55)) - V((3.3, -2.0))).normalized() * min(s, 3.2); sohn_sitzt(t, kopf=(-6, 0, 24)); geht = s < 3.2
    mensch(t, PAPA, 0, ort=tuple(p), dreh=-78 if geht else -60, **(dict(gehen=(s, .24, .10)) if geht else {}), hr=(-.16, -.42, .98), hl=(.16, -.42, .98), fr=(.1, .3, None), fl=(.1, .3, None), dr=(0, -1, 0), dl=(0, -1, 0), lehne=6, mund=(0, .06, .6, 0)); schale(PAPA); return B('sohn', 'papa', az=-6, daz=6, el=5, fov=40, oben=.22, unten=.27, extra=((3.6, 2.0, 2.4), (-1.6, 2, 0)))
def schale(f, vor=(0, -.50, 1.0)):
    bpy.context.view_layer.update(); TELLER.location = f.w.matrix_world @ V(vor)
TELLER = leer('tellerl'); drehform('tl', [(.02, 0), (.13, 0), (.21, .05), (.20, .06), (.12, .02), (.02, .02)], mat('ton', '#b5683f'), TELLER, n=28); [kugel('kl', (.05, .05, .035), mat('bohnen', '#5a2f22'), TELLER, (x, y, .05), linie=.005, n=12) for x, y in ((-.05, 0), (.04, .05), (.05, -.04), (-.01, -.06))]; PARK.append(TELLER)
def s_sohn(t, u):
    """Er schlägt dem Vater den Teller aus der Hand."""
    w = E['teller']; g = k(t, w - .25, w); z = k(t, w + .1, w + .5); sohn_sitzt(t, lehne=-10 + 20 * g, kopf=(-6, 0, 50), auf=.3 - blinz(t, .7), brh=-.5, hl=mix((.34, -.20, .74), (.30, -.62, 1.05), g * (1 - z)), hr=(-.34, -.20, .74), fl=(.1, .4, None), mund=(.5 * g * (1 - z), .07, -.8, .6))
    r = k(t, w, w + .3); mensch(t, PAPA, 0, ort=(-.15 + .25 * r, -1.55 - .05 * r), dreh=-60, lehne=8 - 14 * r, kopf=(10 - 10 * r, 0, 0), auf=.5 + .4 * r, brh=.8 * r, braue=-16, hr=mix((-.16, -.42, .98), (-.30, -.38, 1.25), r), hl=mix((.16, -.42, .98), (.30, -.38, 1.25), r), fr=(.1, .6, None), fl=(.1, .6, None), mund=(.35 * r, .05, -.5, 0))
    if t < w: schale(PAPA)
    else: q = t - w; TELLER.location = (-.62 + .9 * q * 1.6, -1.85 - .5 * q, max(.04, 1.05 + 2.2 * q - 6.5 * q * q)); TELLER.rotation_euler = (9 * min(q, .6), 6 * min(q, .6), 0)
    return B('sohn', 'papa', az=-26, daz=-7, el=2, fov=38, oben=.17, unten=.24, ab=dict(sohn=.35, papa=.35))
SO_, TI = (-.85, -1.16), (-.85, -1.75)
def s_tisch(t, u):
    """In der Stube: Er haut auf den Tisch und zeigt zur Tür. Der Vater nimmt den Hut ab und geht."""
    f = E['faust']; h = k(t, f - .35, f - .1) * (1 - k(t, f - .06, f)); n = k(t, f + .2, f + .5); dz = .04 * feder(t, f, .3, 34); GLOB['tisch2'].location.z = abs(dz); mensch(t, SOHN, .7, ort=SO_, dreh=8, sitz=1, lehne=10 + 10 * k(t, f - .1, f), kopf=(-4, 0, 30), auf=.35 - blinz(t, .7), brh=-.6, hl=mix(mix((.28, -.40, .90), (.34, -.30, 1.45), h), (.55, -.38, 1.28), n), fl=(1, 0, None) if n < .5 else (.1, .3, None), hr=(-.28, -.40, .90), mund=(.6 * k(t, f - .1, f) * (1 - k(t, f + .3, f + .5)), .075, -.7, .4))
    mensch(t, PAPA, 0, ort=(.72, -1.35), dreh=-62, lehne=12, kopf=(16, 0, 0), auf=.35 - blinz(t, .2), braue=-18, hr=(-.13, -.34, 1.02), hl=(.13, -.34, 1.02), mund=(0, .05, -.8, 0)); return B('sohn', 'papa', az=30, daz=-7, el=4, fov=38, oben=.16, unten=.24, ab=dict(sohn=.55, papa=.55), licht='maerchen')
def s_leer_(t, u):
    """Nacht. Der Vater steht in der Tür und zeigt seine leeren Hände."""
    a = E['leer']; s = .95 * min(t - a, 1.25); g = k(t, W('n3', 10) - .2, W('n3', 10) + .2); y = -.15 - s; mensch(t, PAPA, 0, ort=(1.35 - .25 * s, y), dreh=-34, **(dict(gehen=(s, .22, .09)) if s < 1.18 else {}), lehne=10, kopf=(14, 0, 0), braue=-20, auf=.4 - blinz(t, .2), hr=mix((-.25, -.12, .78), (-.36, -.40, 1.04), g), hl=mix((.25, -.12, .78), (.36, -.40, 1.04), g), fr=(.05, .7, None), fl=(.05, .7, None), dr=(-.2, -1, .4) if g > .5 else None, dl=(.2, -1, .4) if g > .5 else None, mund=(0, .05, -.9, 0)); ru = k(t, a + .5, a + .8)
    mensch(t, SOHN, .7, ort=SO_, dreh=14, sitz=1, lehne=14, kopf=(0, 0, 18 + 44 * ru), auf=.25 - blinz(t, .7), brh=-.8 * g, hl=(.28, -.40, .90), hr=(-.28, -.40, .90), fr=(.3 + .7 * g, 0, None), fl=(.3 + .7 * g, 0, None), mund=(0, .06, -1, 0)); return B('sohn', 'papa', az=-36, daz=6, el=4, fov=40, oben=.17, licht='maerchen', hell=.9)
def s_haende(t, u):
    """Detail: leere Hände."""
    a = E['haende']; g = k(t, a - .1, a + .3); mensch(t, PAPA, 0, ort=(1.05, -1.35), dreh=-20, lehne=12, kopf=(20, 0, 6 * sin(t * 2)), braue=-20, auf=.4 - blinz(t, .2), hr=mix((-.25, -.12, .78), (-.48, -.26, 1.12), g), hl=mix((.25, -.12, .78), (.48, -.26, 1.12), g), fr=(.05, .7, None), fl=(.05, .7, None), dr=(-.7, -.5, .35), dl=(.7, -.5, .35), mund=(0, .05, -.9, 0)); mensch(t, SOHN, .7, ort=SO_, dreh=14, sitz=1, kopf=(0, 0, 60)); return B('papa', az=-30, daz=5, el=6, fov=34, oben=.16, unten=.30, seite=.16, ab=dict(papa=.80), vorn=('sohn',), licht='maerchen', hell=.9)
def s_pizza(t, u):
    """Kurz zurück ans Feuer: Otto hat eine Lösung."""
    b = spricht('otto', t); sitzt(t, kopf=(-2, 0, 20), lau=.5, auf=.12 - blinz(t, .9), braue=(10, -6), hl=mix((.22, -.30, .74), (.44, -.34, .98), b), fl=(.05, .5, None), dl=(.5, -.5, .5) if b > .5 else None); chips(t); return B('otto', az=-40, daz=6, el=3, fov=34, oben=.20, unten=.27, seite=.12, ab=dict(otto=.42), zoom=.06, scharf=(*OL, 1.3))
def s_wut(t, u):
    """Schattenspiel vor glutroter Wand: Der Sohn springt auf, wächst und stürzt auf den Vater zu. Dann erlischt die Kerze."""
    a, s, d = E['wut'], E['sprung'], E['dunkel1']; h = k(t, a + .05, s); v = k(t, s, s + .9); n = k(t, s + .9, d); mensch(t, SOHN, .7, ort=mix((-.85, -1.05), (.05, -1.05), v), dreh=mix(20, 78, h), sitz=0, gross=1 + .22 * v, lehne=10 + 16 * v, gehen=(.9 * v, .24, .1) if 0 < v < 1 else None, hr=mix((-.30, -.30, .9), (-.38, -.46, 1.78), h), hl=mix((.30, -.30, .9), (.34, -.52, 1.55 + .15 * n), h), fr=(.25, 1, None), fl=(.25, 1, None), auf=.6, mund=(.9 * h, .08, -.6, 0))
    mensch(t, PAPA, 0, ort=(1.05 + .35 * k(t, s + .2, d), -1.1), dreh=-80, lehne=-10 * v - 16 * n, kopf=(-16 * v, 0, 0), huefte=.84 - .22 * n, hr=(-.22, -.40, 1.05 + .45 * v), hl=(.22, -.40, 1.05 + .40 * v), fr=(.05, 1, None), fl=(.05, 1, None), dr=(0, -.5, 1), dl=(0, -.5, 1)); q = 1 - .93 * k(t, d, d + .12); return B('sohn', 'papa', az=2, daz=5, el=2, fov=38, oben=.16, licht='riss', licht_b='rot', hell_b=q * (1 + .08 * sin(t * 15)), weg=('esstisch', 'hocker', 'balken') + (('kerzenlicht',) if t > d else ()), zeit=(0, .9))
def s_hut(t, u):
    """Nur sein Strohhut fällt zu Boden. Dahinter steht der Sohn."""
    a = E['hut']; q = t - a; f = min(1, q / .42); z = 1.5 * (1 - f * f) + .02; r = k(t, a + .42, a + 1.1); STROH.location = (.55 + .30 * f - .28 * r, -2.35, z + .16 * (1 - r) * (f >= 1)); STROH.rotation_euler = (0, mix(50, 2, r) * RAD * (1 if f >= 1 else f), 2.2 * f + 1.4 * r); STROH.scale = (1.15,) * 3
    mensch(t, SOHN, .7, ort=(-.35, -.9), dreh=18, lehne=14, kopf=(22, 0, 8), hr=(-.30, -.14, .74), hl=(.30, -.14, .74), fr=(.3, .8, None), fl=(.3, .8, None)); return B('sohn', az=20, daz=5, el=9, fov=38, oben=.16, unten=.28, extra=((.2, -2.7, 0), (1.15, -2.5, .1)), licht='riss', licht_b='rot', hell_b=.55 + .05 * sin(t * 11), weg=('esstisch', 'hocker', 'kerzenlicht', 'balken'))
def s_familie(t, u):
    """Mutter und Großvater in der Tür. Der Sohn steht mit hängendem Kopf vor ihnen."""
    a = E['familie']; s = k(t, a + .1, a + .9); e = k(t, W('n5', 4) - .1, W('n5', 5) + .1); mensch(t, MUTTER, 1.4, ort=(.75 + .1 * (1 - s), -.62 - .25 * s), dreh=-40, kopf=(6, 0, 0), auf=.5 + .5 * e, brh=e, braue=-20, hr=mix((-.24, -.16, .86), (-.09, -.27, 1.40), e), hl=mix((.24, -.16, .86), (.09, -.27, 1.40), e), dr=(.2, -.3, 1) if e > .5 else None, dl=(-.2, -.3, 1) if e > .5 else None, mund=(.5 * e, .04, -.6, 0))
    mensch(t, OPA, 2.1, ort=(1.55, -.55 - .30 * s), dreh=-46, lehne=12, kopf=(-2 + 6 * e, 0, 0), auf=.45 - blinz(t, 2.1), hr=(-.40, -.20, 1.12), fr=(.9, .1, None), hl=(.27, -.12, .78), mund=(0, .05, -.8, 0))
    mensch(t, SOHN, .7, ort=(-1.05, -1.75), dreh=150 - 160 * 0, lehne=18, kopf=(24, 0, 20 * e), hr=(-.28, -.16, .74), hl=(.28, -.16, .74)); return B('sohn', 'mutter', 'opa', az=-34, daz=6, el=3, fov=38, oben=.16, unten=.24, ab=dict(sohn=.5, mutter=.5, opa=.5), hell=.85, licht='maerchen', weg=('esstisch', 'hocker', 'balken'))
SK, OK_ = (.75, -.35), (-1.0, -.45)
def kniet(t, **q): mensch(t, SOHN, .7, **{**dict(ort=SK, dreh=-82, huefte=.50, beine=((-.20, .22, .0), (.20, .22, .0)), fuss=(0, 0), lehne=14, kopf=(14, 0, 0), auf=.4 - blinz(t, .7), braue=-14, hr=(-.28, -.24, .52), hl=(.28, -.24, .52), mund=(0, .06, -.9, 0)), **q})
def s_fluch(t, u):
    """Unter dem kahlen Baum hebt der Großvater den Stab. Als er aufschlägt, zuckt ein Blitz über die Ebene."""
    a, w = E['fluch'], E['stab']; h = k(t, a + .2, w - .25) * (1 - rein(t, w - .14, w)); n = k(t, w, w + .2); mensch(t, OPA, 2.1, ort=OK_, dreh=80, lehne=4 + 8 * n, kopf=(-10 * h + 8, 0, 0), auf=.55, brh=-.6, hr=(-.36, -.36, 1.12 + .48 * h), fr=(1, .1, None), stab=((-.37, -.40, .46 * h), (-6 * h, 0)), hl=mix((.27, -.12, .78), (.24, -.56, 1.36), k(t, w - .3, w)), fl=(.05, .9, None), mund=(.5 * lin_(t, a + .3, w) * abs(sin(t * 11)), .06, -.7, 0))
    kniet(t, kopf=(mix(-18, 26, n), 0, 0), lehne=mix(4, 26, n), hr=mix((-.30, -.36, .95), (-.28, -.34, .40), n), hl=mix((.30, -.36, .95), (.28, -.34, .40), n)); mensch(t, MUTTER, 1.4, ort=(-2.1, .7), dreh=58, kopf=(14, 0, 0), braue=-22, auf=.2, hr=(-.09, -.27, 1.15), hl=(.09, -.27, 1.15)); bl = max(0, 1 - abs(t - w - .05) / .10) + .7 * max(0, 1 - abs(t - w - .33) / .08); return B('opa', 'sohn', 'mutter', az=-26, daz=7, el=3, fov=40, oben=.24, hell=1 + .9 * bl, hell_b=1 + 1.6 * bl, wackel=.05 * max(0, feder(t, w, .3, 20)))
def last_(ort, dreh, lehne=30, gross=1., gr=1.0, h=1.28):
    """Der Sack sitzt auf dem Rücken des Sohnes."""
    r = Euler((lehne * RAD, 0, dreh * RAD)).to_matrix(); BUENDEL.location = V((*ort, 0)) + Euler((0, 0, dreh * RAD)).to_matrix() @ V((0, .36 - .30 * sin(lehne * RAD), h - .62 - .35 * (1 - cos(lehne * RAD)))) * gross; BUENDEL.rotation_euler = (lehne * .6 * RAD, 0, dreh * RAD); BUENDEL.scale = (gr * gross,) * 3
def s_last(t, u):
    """Der Großvater hebt den Sack und legt ihn dem Knienden auf den Rücken. Der bricht unter der Last ein."""
    a, d = E['last'], E['druck']; h = k(t, a + .15, d - .55); v = k(t, d - .55, d); nr = raus(t, d, d + .3); o = mix((-.55, -.50), (.05, -.42), v); mensch(t, OPA, 2.1, ort=(o[0] - .42, o[1]), dreh=82, lehne=mix(40, 6, h) + 20 * v, kopf=(10, 0, 0), auf=.5, gehen=(.6 * v, .2, .08) if 0 < v < 1 else None, hr=mix((-.26, -.50, .50), (-.28, -.58, 1.10), h), hl=mix((.26, -.50, .50), (.28, -.58, 1.10), h), stab=((-.9, .5, 0), (0, 0)))
    kniet(t, lehne=14 + 26 * nr, kopf=(14 + 14 * nr, 0, 0), huefte=.50 - .10 * nr, hr=mix((-.28, -.24, .52), (-.32, -.44, .10), nr), hl=mix((.28, -.24, .52), (.32, -.44, .10), nr), fr=(.05, .9, None), fl=(.05, .9, None), mund=(.7 * nr * (1 - k(t, d + .4, d + .8)), .06, -.8, 0), auf=.4 + .6 * nr); p0 = V((-.45, -.55, .02)).lerp(V((-.15, -.55, .85)), h); p1 = V((SK[0] + .22, SK[1] + .0, .62 - .10 * nr)); BUENDEL.location = p0.lerp(p1, v) + V((0, 0, .35 * sin(pi * v))); BUENDEL.rotation_euler = (0, 24 * v * RAD, 0); BUENDEL.scale = (1.15,) * 3
    return B('opa', 'sohn', az=34, daz=-7, el=5, fov=38, oben=.17, extra=((0, -.4, 1.9), (1.55, -.35, .8)))
def s_immer(t, u):
    """Er zerrt am Sack, aber der löst sich nicht. Die Familie geht fort und dreht sich nicht um."""
    a = E['immer']; z = sin((t - a) * 8.5); s = .75 * (t - a); mensch(t, SOHN, .7, ort=(.2, -1.1), dreh=-22 + 8 * z, lehne=30, kopf=(-8, 6 * z, 10 * z), auf=.9, brh=.7, braue=-18, hr=(-.22 + .05 * z, -.10, 1.30), hl=(.22 + .05 * z, -.10, 1.30), fr=(1, .1, None), fl=(1, .1, None), mund=(.65, .06, -.8, 0)); last_((.2, -1.1), -22 + 8 * z, 30, gr=1.1); mensch(t, OPA, 2.1, ort=(-1.15 - .35 * s, 1.0 + s), dreh=200, gehen=(s, .2, .08), lehne=10, hr=(-.40, -.20, 1.12), fr=(.9, .1, None)); mensch(t, MUTTER, 1.4, ort=(-1.85 - .35 * s, 1.1 + s), dreh=200, gehen=(s, .2, .05), lehne=12, kopf=(16, 0, 0)); return B('sohn', 'opa', 'mutter', az=-30, daz=6, el=6, fov=38, oben=.20)
def s_heckle(t, u):
    """Otto legt den Kopf in den Nacken und meckert den Erzähler an. Dessen Nein lässt ihn die Augen rollen."""
    n = k(t, a_('n7') + .15, a_('n7') + .45); b = spricht('otto', t); sitzt(t, dreh=-20, kopf=(-20 + 14 * n, 0, mix(18, -16, n)), blick=(0, .9 * n), auf=mix(.25, .45, n) - blinz(t, .9), braue=(14, -8), lau=-.5, lehne=-6, hl=mix((.22, -.30, .74), (.40, -.30, 1.22), b), fl=(.05, .7, None), dl=(.2, -.4, .9) if b > .5 else None); chips(t); return B('otto', az=36, daz=-6, el=10, fov=34, oben=.20, unten=.27, seite=.13, ab=dict(otto=.42), zoom=.05, scharf=(*OL, 1.3))
def s_grat(t, u):
    """Ein schwarzer Umriss wandert mit seinem Sack vor dem riesigen Mond."""
    a = E['grat']; s = .95 * (t - a) + .2; p = (-1.9 + s, 0); g = 1 + .22 * u; mensch(t, SOHN, .7, ort=p, z=-.01, dreh=84, gehen=(s / g, .24, .10), lehne=28, gross=g, kopf=(4, 0, 0), hr=(-.16, -.16, 1.25), fr=(1, .1, None)); last_(p, 84, 28, g, 1.15); return B('sohn', az=-4, daz=7, el=-3, fov=36, oben=.34, unten=.30, seite=.10, extra=((-2.1, 0, 0), (2.1, 0, 1.0)))
def s_hain(t, u):
    """Es tritt zwischen den Palmen hervor und überragt sie."""
    a = E['hain']; s = 1.25 * (t - a); silb(t, ort=(.55 - .25 * s, 2.5 - s), dreh=10, gross=1.75, huefte=1.28, lehne=14, hals=12, kopf=(10, 0, 0), gehen=(s / 1.75, .22, .10), hr=(-.52, -.18, .55), hl=(.52, -.18, .55), **KRALL); return B('silbon', az=30, daz=-6, el=-4, fov=42, oben=.14, unten=.25, seite=.2, licht='grusel')
MP = (.10, -.2)
def s_pfeifer(t, u):
    """Es bleibt stehen, der Kopf ruckt herum, es spitzt die Lippen und pfeift."""
    b, p = E['blick'], E['pf']; pf = t > p - .12; silb(t, ort=MP, dreh=-14, gross=1.45, huefte=1.22, lehne=22, hals=16, starr=.85, kopf=(mix(26, 10, k(t, b, b + .3)), knack(t, b, 0, 6, 14), knack(t, b, 62, 30, 6)), auf=.2 + 1.0 * k(t, b, b + .15), pfeif=1 + .1 * sin(t * 9) if pf else 0, hr=(-.52, -.20, .55), hl=(.52, -.20, .55), **KRALL); noten(t, p, 999, V((MP[0], -1.5, 4.0)), (.55, -.9, .10), .9, .16, 2.4, 1.3, .3); return B('silbon', az=-34, daz=8, el=-2, fov=40, oben=.20, unten=.27, seite=.12, zoom=.08, licht='grusel')
# ------------------------------------------------------------------ 3. Begegnung
def steht(t, **q): otto(t, **{**dict(ort=OS, dreh=-30), **q})
def fernmonster(t, **q): silb(t, **{**dict(ort=FERN, gross=1.5, dreh=-6, huefte=1.28, lehne=12, hals=12, starr=1, pfeif=1, auf=1.25), **q})
OF = (.45, -2.3)
def s_fern(t, u):
    """Über Ottos Schulter: Ganz klein am Horizont steht eine Gestalt vor dem Mond, und trotzdem ist das Pfeifen laut."""
    fernmonster(t); otto(t, ort=OF, dreh=176, kopf=(-2, 0, 8 * sin(t * 1.4)), hr=(-.33, -.12, .62), hl=mix((.28, -.14, .58), (.30, -.24, 1.16), k(t, E['fern'] + .2, E['fern'] + .5)), fl=(.1, .1, None), dl=(-1, -.3, .1) if t > E['fern'] + .35 else None, fest=True); noten(t, E['fern'], 999, (2.6, 30, 5.0), (-.07, -1, -.06), 1.7, .2, 9, 1.8, .6); return C((-.55 + .2 * u, -7.2, 1.75), (.75, 4, 1.55), 36)
def s_weg(t, u):
    """Dieselbe Ebene, aber der Horizont ist leer. Das Pfeifen klingt nur noch ganz fern."""
    a = E['leer2']; otto(t, ort=OF, dreh=mix(176, 205, k(t, a + .3, a + .9)), kopf=(-2, 0, 30 * sin((t - a) * 2.6)), hl=(.30, -.24, 1.16), fl=(.1, .1, None), dl=(-1, -.3, .1), hr=(-.33, -.12, .62), fest=True); return C((-.35 + .15 * u, -7.0, 1.75), (.75, 4, 1.55), 36)
def nah(t, **q): silb(t, **{**dict(ort=MB, gross=1.3, dreh=blickwinkel(MB, OS), huefte=1.26, lehne=18, hals=18, starr=1, kopf=(20, 0, 0), auf=1.15, hr=(-.52, -.18, .55), hl=(.52, -.18, .55), **KRALL), **q})
def s_nah(t, u):
    """Otto sucht rechts den Horizont ab. Links, keine vier Schritte entfernt, steht es schon."""
    nah(t); otto(t, ort=OS, dreh=100, kopf=(-4, 0, 10 * sin(t * 3)), hr=(-.30, -.24, 1.16), fr=(.1, .1, None), dr=(1, -.3, .1), hl=(.33, -.12, .62), auf=.3 - blinz(t, .3), fest=True); return B(*ALLE, az=-26, daz=7, el=2, fov=40, oben=.15)
def s_ruf(t, u):
    """Otto entdeckt es und brüllt es an, statt wegzulaufen."""
    a = E['ruf']; d = k(t, a, a + .3); b = spricht('otto', t); nah(t, kopf=(20, 0, 0)); ru = (-.36, -.32, 1.02); otto(t, ort=OS, dreh=mix(100, -52, d), huep=.12 * sin(pi * lin_(t, a + .02, a + .26)), kopf=(-16, 0, 0), lehne=-8 * b, auf=.35 - blinz(t, .3), braue=(14, -8), lau=.5, hr=mix((-.30, -.10, .7), ru, b), hl=mix((.30, -.10, .7), (.36, -.32, 1.02), b), fr=(.05, .7, None), fl=(.05, .7, None), dr=(-.6, -.6, .5) if b > .5 else None, dl=(.6, -.6, .5) if b > .5 else None); return B(*ALLE, az=38, daz=-8, el=3, fov=40, oben=.15)
def s_starrt(t, u):
    """Keine Antwort. Nur der Kopf kippt mit einem Knacken zur Seite."""
    nah(t, kopf=(18, knack(t, E['kipp'], 0, 18, 46), 0), mund=(.06, .150, 1.25, 0)); weg(O.w); return B('silbon', az=40, daz=6, el=-4, fov=34, oben=.13, unten=.24, seite=.10, zoom=.12, ab=dict(silbon=1.5))
def s_geht(t, u):
    """Mit drei viel zu langen Schritten ist es am Feuer."""
    a = E['geht']; v = lin_(t, a, a + 1.75); L_ = (V(MN) - V(MB)).length; p = mix(MB, MN, v); silb(t, ort=p, gross=1.3, dreh=blickwinkel(MB, OS), gehen=(L_ * v / 1.3 * 1.0, .30, .16) if v < 1 else None, huefte=1.24, lehne=24, hals=18, kopf=(20, 46 * (1 - k(t, a + .3, a + .8)), 0), starr=.5, hr=(-.50, -.35 - .2 * sin(v * 9), .62), hl=(.50, -.35 + .2 * sin(v * 9), .62), **KRALL); e = k(t, a + 1.0, a + 1.5); steht(t, dreh=-50, kopf=(-14 - 8 * e, 0, 0), auf=.3 + .4 * e - blinz(t, .3), hr=(-.22, -.34, .80), hl=(.22, -.34, .80), fr=(.6, .2, None), fl=(.6, .2, None)); return B(*ALLE, az=42, daz=-8, el=2, fov=40, oben=.15)
def dicht(t, **q): silb(t, **{**dict(ort=MN, gross=1.3, dreh=blickwinkel(MN, OS), huefte=1.24, lehne=24, hals=20, starr=.7, kopf=(24, 0, 0), hr=(-.52, -.25, .58), hl=(.52, -.25, .58), **KRALL), **q})
SP = V((-1.25, -1.75, 0)); ZP = V((.72, -2.28, .15))
def sack_ab(t):
    a = E['ab']; v = k(t, a, a + .55); m = V((MN[0] + .15, MN[1] + .35, 2.1)); BUENDEL.location = m.lerp(SP, v) + V((-.35 * sin(pi * v), -.3 * sin(pi * v), 0)); BUENDEL.scale = (1.35,) * 3; BUENDEL.rotation_euler = (0, 0, -20 * RAD); return v
def schaedel(t):
    a = E['roll']; v = raus(t, a, a + 1.15); p = V((SP.x + .25, SP.y - .15, .16)).lerp(ZP, v); p.z = .17 + .22 * abs(sin(pi * min(1, v * 2.2))) * (1 - v); SCHAEDEL.location = p if t > a else (0, -50, -60); SCHAEDEL.rotation_euler = (0, 2 * pi * 1.5 * v * 1.333, mix(-1.5, .5, v))
def s_sack(t, u):
    """Langsam setzt es den Sack ab. Etwas kullert heraus und rollt am Feuer vorbei zu Otto."""
    v = sack_ab(t); schaedel(t); a = E['ab']; h = mix((.1, -.3, 1.7), (.42, -1.00, .62), v); dicht(t, sack=False, huefte=1.24 - .30 * v, knie=.1 + .4 * v, lehne=24 + 28 * v, kopf=(24 - 10 * v, 0, 0), hl=h, hr=(-.52, -.25, .58)); steht(t, dreh=-50, kopf=(-14 + 30 * k(t, E['roll'] + .3, E['roll'] + .9), 0, 0), auf=.35 - blinz(t, .3), hr=(-.28, -.14, .62)); return B(*ALLE, az=-30, daz=8, el=9, fov=40, oben=.15, extra=((-.95, -2.2, 0), (.8, -2.6, 0)))
def s_schaedel(t, u):
    """Vor Ottos Füßen liegt ein Totenschädel und schaut ihn an. Otto zieht den Fuß weg."""
    sack_ab(99); schaedel(t); a = E['schaedel']; f = k(t, a + .25, a + .5); steht(t, dreh=-16, ort=(OS[0], OS[1] + .12 * f), kopf=(24, 0, 0), auf=mix(.4, .85, f) - blinz(t, .3), brh=.7 * f, lau=-.5, beine=((-.10, 0, 0), (.10, .10 * f, .20 * f)), fuss=(0, -14 * f), hr=(-.33, -.16, .74 + .12 * f), hl=(.33, -.16, .74 + .12 * f), fr=(.05, .9, None), fl=(.05, .9, None)); return B('otto', az=24, daz=-5, el=13, fov=36, oben=.24, unten=.30, seite=.16, extra=((.5, -2.5, 0), (.95, -2.5, 0)))
def s_papa(t, u):
    """Über die Schulter des Monsters: Otto, klein, Hände in den Hüften, hat keinerlei Hemmungen mehr."""
    sack_ab(99); schaedel(99); b = k(t, W('o7', 7) - .15, W('o7', 7) + .1); dicht(t, sack=False, huefte=.94, knie=.5, lehne=52, kopf=(14 + 6 * sin(t * 1.5), 0, 0), hl=(.42, -1.0, .62), brh=-1); otto(t, ort=OS, dreh=-136, lehne=-10 * (1 - b) + 6 * b, kopf=(-18, 6 * sin(t * 6), 0), auf=.28 - blinz(t, .3), braue=(16, -10), lau=.9, hr=mix((-.25, -.02, .56), (-.34, -.38, 1.05), b), hl=mix((.25, -.02, .56), (.40, -.40, 1.15 + .08 * sin(t * 12)), b), fr=(.5, .2, None) if b < .5 else (.05, .6, None), fl=(.5, .2, None) if b < .5 else (.05, .6, None), fest=True); return B('otto', az=-163, daz=5, el=11, fov=40, oben=.32, unten=.25, seite=.22, vorn=('silbon',), extra=((-.3, -1.2, 0),))
def s_auf(t, u):
    """Es richtet sich auf, höher als je zuvor. Das Feuer duckt sich, Otto muss den Kopf in den Nacken legen."""
    a = E['auf']; v = k(t, a + .05, a + 1.5); sack_ab(99); schaedel(99); dicht(t, sack=False, gross=1.3 + .30 * v, huefte=mix(.94, 1.34, v), knie=.5 - .4 * v, lehne=mix(52, 4, v), hals=mix(20, 2, v), kopf=(mix(14, 36, v), 0, 0), auf=1 + .25 * v, hr=mix((-.52, -.25, .58), (-.95, -.35, 1.45), v), hl=mix((.42, -1.0, .62), (.95, -.35, 1.45), v), mund=(.05 + .5 * v, .155, 1.1, 0), brh=-1); steht(t, dreh=-50, kopf=(-12 - 20 * v, 0, 0), lehne=-10 * v, auf=.28 + .6 * v, brh=v, lau=.9 - 1.6 * v, hr=(-.34, -.20, .70), hl=(.34, -.20, .70)); return B(*ALLE, az=-24, daz=6, el=-3, fov=44, oben=.13, feuer=1 - .62 * v, hell=1 - .28 * v)
# ------------------------------------------------------------------ 4. Flucht durch die Ebene
wegx = lambda y: -.35 + .9 * sin(y * .16) * min(1, max(0, y) / 6)
def s_los(t, u):
    """Otto geht, die Fackel in der Hand, ganz lässig. Hinter ihm steht es mitten auf dem Weg."""
    a = E['los']; s = .95 * (t - a) + .25 * (t - a) ** 2; y = 13.2 - s; x = wegx(y); b = k(t, a + .75, a + 1.0) * (1 - k(t, a + 1.45, a + 1.7)); silb(t, ort=(wegx(21), 21), gross=1.5, dreh=blickwinkel((wegx(21), 21), (x, y)), huefte=1.28, lehne=14, hals=12, starr=1, pfeif=1, auf=1.3, hr=(-.52, -.18, .5), hl=(.52, -.18, .5))
    otto(t, ort=(x, y), dreh=blickwinkel((wegx(y + .4), y + .4), (x, y)), gehen=(s, .17, .07), hr=(-.34, -.24, .88), fr=(.9, .1, None), lau=mix(.6, -.5, b), auf=mix(.25, .7, b) - blinz(t, .5), kopf=(-2, 0, -62 * b), blick=(-.8 * b, 0), fest=True); fackel(t); return B('otto', az=8, daz=-5, el=3, fov=38, oben=.30, unten=.25, seite=.24, ab=dict(otto=.25), anker=(x, y, 0), vorn=('silbon',))
def s_lauf(t, u):
    """Jetzt rennt er, am Wasser entlang. Zwischen den Palmen steht es schon und dreht nur den Kopf mit."""
    a = E['lauf']; s = 2.9 * (t - a); x = -2.9 + s; M0 = (.6, 6.2); silb(t, ort=M0, gross=1.6, dreh=blickwinkel(M0, (x, 1.05)) * .35, huefte=1.28, lehne=18, hals=16, starr=1, auf=1.3, kopf=(20, 0, .65 * blickwinkel(M0, (x, 1.05))), hr=(-.52, -.18, .5), hl=(.52, -.18, .5), **KRALL)
    otto(t, ort=(x, 1.05), dreh=82, gehen=(s, .36, .20), lehne=-14, hr=(-.34, -.34, 1.02), fr=(.9, .1, None), kopf=(-4, 0, 26 * sin((t - a) * 3.5)), auf=.85 - blinz(t, .5) * .5, brh=.7, lau=-.6, mund=(.25 + .15 * sin(t * 14), .07, -.5, 0), fest=True); fackel(t); return B('otto', az=-10, daz=12, el=3, fov=42, oben=.44, unten=.24, seite=.28, anker=(x, 1.05, 0), vorn=('silbon',))
def s_haus(t, u):
    """Dieselbe Einstellung wie am Anfang der Legende, nur ist alles verfallen. Otto läuft zur Tür. Über dem Dach wächst eine Hutkrempe."""
    a = E['haus']; v = lin_(t, a, a + 2.9); s = 5.0 * v; p = mix((-2.3, -1.9), (2.05, .70), v); st = k(t, a + 2.9, a + 3.1); otto(t, ort=p, dreh=mix(blickwinkel((-2.3, -1.9), (2.05, .70)), 172, st), gehen=(s, .30, .14) if v < 1 else None, lehne=-8, kopf=(-6, 0, -34 * sin(min(3.1, (t - a) * 1.5))), hr=(-.34, -.30, .98), fr=(.9, .1, None), hl=None if st < .5 else (.25, -.42, .95), auf=.7, brh=.5, lau=-.4, fest=True); fackel(t)
    h = raus(t, a + 1.0, a + 2.9); silb(t, ort=(-.4, 7.2), z=-3.6 + 3.6 * h, gross=2.15, dreh=blickwinkel((-.4, 7.2), p), huefte=1.3, lehne=16, hals=14, starr=1, auf=1.3, kopf=(24, 0, 0), hr=(-.52, -.18, .5), hl=(.52, -.18, .5)); return B('otto', az=-6, daz=6, el=5, fov=40, oben=.24, unten=.27, vorn=('silbon',), extra=((3.6, 2.0, 2.4), (-1.9, 2, 0), (-.4, 7.2, 5.4)), zeit=(0, 1))
# ------------------------------------------------------------------ 5. Die alte Stube
def tuerblatt_(w): GLOB['altblatt'].rotation_euler = (0, 0, w * RAD)
def hut_liegt(): STROH.location = (.57, -2.62, .02); STROH.rotation_euler = (0, 2 * RAD, 1.4); STROH.scale = (1.15,) * 3
def s_tuer(t, u):
    """Otto schlüpft herein und drückt die Tür mit dem Rücken zu. Vor ihm am Boden liegt ein alter Strohhut."""
    a = E['tuer']; s = k(t, a, a + .5); z = k(t, a + .45, a + .80); tuerblatt_(-104 * (1 - z)); hut_liegt(); p = mix((1.36, .55), (1.30, -.78), s); q = mix(p, (1.25, -.42), k(t, a + .55, a + .85)); otto(t, ort=q, dreh=mix(0, 6, z), gehen=(1.3 * s, .24, .1) if s < 1 else None, lehne=6 * z, kopf=(-4, 0, 20 * sin(t * 5)), hr=(-.34, -.30, .92), fr=(.9, .1, None), hl=mix((.28, -.14, .60), (.36, .10, .62), z), auf=.8 - blinz(t, .5), brh=.6, lau=-.3, fest=True); fackel(t); return B('otto', az=-36, daz=7, el=7, fov=42, oben=.20, unten=.27, extra=((.2, -2.9, 0), (1.2, -2.8, 0)), zeit=(.35, 1), hell=flack(t))
def s_lausch(t, u):
    """Ohr an die Tür. Das Pfeifen klingt immer weiter weg."""
    a = E['lausch']; otto(t, ort=(1.12, -.48), dreh=118, kopf=(0, 12 + 3 * sin(t * 2), -8), lehne=-4, hl=(.16, -.36, 1.16), fl=(.05, .5, None), dl=(.0, -.5, 1), hr=(-.42, .16, .82), fr=(.9, .1, None), blick=(.5 * sin(t * 1.9), .7), auf=.5 - blinz(t, .5), lau=mix(-.2, .7, k(t, e_('n22') - .3, e_('n22') + .2)), fest=True); fackel(t); return B('otto', az=42, daz=-7, el=3, fov=36, oben=.19, unten=.26, seite=.13, ab=dict(otto=.30), hell=flack(t), scharf=(1.12, -.48, 1.2))
def s_denkste(t, u):
    """Otto winkt ab. In der dunklen Ecke hinter ihm gehen zwei Augen auf."""
    a = E['denkste']; g = E['denkste'] + .3; winkel(t, (-.80, -.62), .15, dreh=44, auf=1.25 * k(t, g, g + .12) + .01); b = spricht('otto', t); otto(t, ort=(1.12, -.75), dreh=mix(100, 34, k(t, a, a + .3)), kopf=(-4, 6, 0), auf=.10 - blinz(t, .3), braue=(14, -4), lau=1., hr=(-.34, -.26, .88), fr=(.9, .1, None), hl=mix((.28, -.14, .60), (.46, -.36, .98 + .06 * sin(t * 13)), b), fl=(.05, .5, None), dl=(.6, -.6, .2) if b > .5 else None, fest=True); fackel(t); return B('otto', az=60, daz=5, el=3, fov=38, oben=.27, unten=.25, seite=.27, ab=dict(otto=.25), vorn=('silbon',), hell=flack(t))
def auf_kopf(): return O.k.matrix_world @ V((0, .02, .235))
def s_stille(t, u):
    """Otto findet den Strohhut des toten Vaters und setzt ihn sich auf. Kein Laut mehr."""
    a, h = E['stille'], E['heb']; bu = k(t, a + .05, h + .15) * (1 - k(t, h + .3, h + .75)); v = k(t, h + .2, h + .75); hut_liegt(); otto(t, ort=OT, dreh=6, lehne=-46 * bu, kopf=(24 * bu + 12 * v, 0, 6), hl=mix(mix((.28, -.14, .60), (.12, -.52, .16), bu), mix((.22, -.30, 1.42), (.30, -.12, .62), k(t, h + .95, h + 1.15)), v), fl=(.5, .2, None), hr=(-.36, -.16, .90 - .15 * bu), fr=(.9, .1, None), auf=.45 - blinz(t, .3), braue=(4, 8), lau=0, fest=True); fackel(t)
    if t > h + .2: bpy.context.view_layer.update(); y = k(t, h + .55, h + .85); STROH.location = (O.hand[1].g.matrix_world @ V((-.10, -.10, -.06))).lerp(auf_kopf(), y); STROH.rotation_euler = mix((0, -.3, 1.0), tuple(O.k.matrix_world.to_euler()), y); STROH.scale = (1.08,) * 3
    return B('otto', az=-44, daz=7, el=10, fov=38, oben=.20, unten=.28, seite=.16, extra=((.57, -2.9, 0),), hell=flack(t))
def in_haenden(t):
    """Otto trägt den Strohhut des toten Vaters über seiner Cap."""
    bpy.context.view_layer.update(); STROH.location = auf_kopf(); STROH.rotation_euler = O.k.matrix_world.to_euler(); STROH.scale = (1.08,) * 3
def s_hand(t, u):
    """Von beiden Seiten schieben sich lange Krallen ins Licht."""
    a = E['hand']; h = k(t, a, a + 1.0); m = k(t, a + .35, a + .6); winkel(t, MT, 1, dreh=-2, lehne=48, hr=mix((-.72, .1, .55), (-.50, -1.06, .86), h), hl=mix((.72, .1, .55), (.50, -1.06, .86), h), dr=(.3, -.6, -.5), dl=(-.3, -.6, -.5)); otto(t, ort=OT, dreh=6, kopf=(12 * (1 - m), 0, 0), hl=(.30, -.12, .62), hr=(-.36, -.16, .90), fr=(.9, .1, None), auf=mix(.15, .8, m), blick=(0, .2 * m), brh=.6 * m, lau=1 - 1.4 * m, fest=True); fackel(t); in_haenden(t); return B(*ALLE, az=-2, daz=4, el=3, fov=40, oben=.13, unten=.24, ab=dict(otto=.30, silbon=.5), zeit=(.3, 1), hell=flack(t))
def s_merkt(t, u):
    """Otto fragt die Stimme. Die antwortet nicht."""
    b = k(t, E['merkt'], E['merkt'] + 2); winkel(t, MT, 1, dreh=-2, lehne=48 + 5 * b, hr=(-.50, -1.06, .86), hl=(.50, -1.06, .86), dr=(.3, -.6, -.5), dl=(-.3, -.6, -.5), mund=(.06 + .26 * b, .155, 1.25, 0)); otto(t, ort=OT, dreh=4, kopf=(-6, 0, -4), blick=(.9 * sin(t * 2.2), .5), auf=.95 - blinz(t, .3) * .5, brh=.8, braue=(-10, 10), lau=-.6, hr=(-.46, -.12, .72 + .01 * sin(t * 38)), fr=(.9, .1, None), hl=(.12, -.34, .84), fl=(.7, .1, None), fest=True); fackel(t); in_haenden(t); return B(*ALLE, az=-36, daz=7, el=1, fov=36, oben=.13, unten=.25, ab=dict(otto=.45, silbon=.7), zoom=.07, hell=flack(t) * .95)
def s_dreh(t, u):
    """Ganz langsam dreht er sich um und schaut an ihm hoch. Und kann es trotzdem nicht lassen."""
    a = E['dreh']; d = k(t, a, a + .9); winkel(t, MT, 1, dreh=-2, lehne=52, hr=(-.55, -.95, .75), hl=(.55, -.95, .75)); otto(t, ort=OT, dreh=mix(4, 112, d), kopf=(-26 * d, 0, 30 * d), lehne=-8 * d, auf=.9 - blinz(t, .3) * .5, brh=.9, braue=(-12, 12), lau=-.4, hr=mix((-.46, -.12, .72), (-.42, .12, .64), d), fr=(.9, .1, None), hl=(.14, -.34, .84 + .01 * sin(t * 37)), fl=(.7, .2, None), fest=True); fackel(t); in_haenden(t); return B(*ALLE, az=58, daz=-7, el=2, fov=40, oben=.14, hell=flack(t) * .95)
def gesicht(t):
    """Gesicht an Gesicht."""
    a, p = E['beug'], E['stumm']; v = k(t, a + .05, a + 1.05); winkel(t, (OT[0], mix(MT[1], OT[1] + 1.92, v)), 1, dreh=-2, huefte=mix(1.06, .60, v), knie=.2 + .8 * v, lehne=mix(52, 78, v), hals=mix(30, 6, v), kopf=(mix(26, 0, v), 0, 30 * v), pfeif=1. if t > p else 0, hr=mix((-.55, -.95, .75), (-.52, -1.45, .05), v), hl=mix((.55, -.95, .75), (.52, -1.45, .05), v)); otto(t, ort=OT, dreh=172, kopf=(mix(-26, -4, v), 0, 0), lehne=-12 * v, auf=1, brh=1, braue=(-14, 14), lau=-.9, hr=(-.40, .20, .60 + .012 * sin(t * 44)), fr=(.9, .1, None), hl=(.22, -.24, .84 + .012 * sin(t * 41)), fl=(.5, .3, None), fest=True)
def s_beug(t, u):
    """Wirbel für Wirbel kommt es herunter, bis die Gesichter sich fast berühren. Es spitzt die Lippen und pfeift. Man hört nichts, aber die Flamme legt sich."""
    gesicht(t); fackel(t); in_haenden(t); w = k(t, E['stumm'], E['nein']); return B('otto', az=66, daz=10, el=2, fov=34, oben=.19, unten=.27, seite=.09, ab=dict(otto=.62), extra=((OT[0], OT[1] + 1.25, 1.5), (OT[0], OT[1] + 1.2, .8)), vorn=('silbon',), nah=True, zoom=.10, zeit=(.5, 1), fackel=1 - .7 * w, hell=flack(t) * (.95 - .25 * w))
NO, NM = (.62, -1.95), (-1.02, -1.30)                              # Otto und das Monster, wenn es kippt
def schimpft(t, **q):
    """Otto mit dem Hut des Vaters, in Vaterpose: Brust raus, Arm in der Hüfte, der andere zeigt zur Tür."""
    z = k(t, W('o11', 4) - .10, W('o11', 4) + .12); st = k(t, W('o11', 6) - .16, W('o11', 6)) * (1 - k(t, W('o11', 6), W('o11', 6) + .10)); n = k(t, E['nein'] - .02, E['nein'] + .14)
    otto(t, **{**dict(ort=NO, dreh=-38, lehne=10 * n - 4 * z, kopf=(-14, 0, -18), auf=.30 - blinz(t, .3), braue=(20, -14), lau=-.5, hr=mix((-.25, -.02, .56), (-.44, -.34, 1.06 + .04 * sin(t * 12)), n * (1 - z)), fr=(.5, .2, None) if z > .5 else (.05, .5, None), hl=mix((.46, -.16, .80), (.62, .04, 1.00 + .05 * sin(t * 12)), z), fl=(.9, .1, None), huep=.07 * st, fest=True), **q}); fackel(t, 1); in_haenden(t)
def s_nein(t, u):
    """NEIN! Das Gesicht schnellt zurück. Mit jedem Wort wird das Monster kleiner."""
    a = E['nein']; r = ueber(t, a + .20, a + .38, 1.3); s = k(t, W('o11', 1), W('o11', 6) + .2); d = blickwinkel(NM, NO); winkel(t, NM, mix(1, .30, s), dreh=d, lehne=mix(mix(70, 30, r), 58, s), hals=mix(mix(8, 34, r), 4, s), kopf=(mix(mix(4, 4, r), -16, s), knack(t, a + .22, 0, 14, -8, 4), 0), auf=mix(1., 1.45, r), brh=.9 * r, braue=mix(14, -16, r), mund=(.07 + .05 * r, .07, -.8 * r, 0), hr=mix(mix((-.5, -1.0, .6), (-.66, -.30, 1.7), r), (-.20, -.66, .84), s), hl=mix(mix((.5, -1.0, .6), (.66, -.30, 1.7), r), (.20, -.66, .84), s), starr=.3); schimpft(t); return B(*ALLE, az=-4, daz=8, el=3, fov=38, oben=.16, unten=.26, ab=dict(otto=.28, silbon=.30), zeit=(.1, 1), hell=flack(t) * 1.05)
def s_klein(t, u):
    """An Otto vorbei: Da hockt es, der Hut sinkt ihm ins Gesicht. So hat seit dem Vater niemand mit ihm geredet."""
    h = k(t, W('n23', 4) + .2, W('n23', 4) + .9); winkel(t, NM, .22, dreh=blickwinkel(NM, NO), lehne=56, hals=4, kopf=(mix(-20, 24, h), mix(4, -10, h), 0), auf=mix(1.3, .75, h), brh=.8, braue=-18, mund=(.05, .07, -1., 0), hr=(-.16, -.66, .84), hl=(.16, -.66, .84), starr=.4); schimpft(99, ort=(1.75, -1.6), lehne=-8)
    return B('silbon', az=24, daz=-7, el=9, fov=34, oben=.20, unten=.28, seite=.12, ab=dict(silbon=.62), nah=True, zoom=.06, hell=flack(t))
def s_raus(t, u):
    """Es schleicht zur Tür hinaus und zieht sie ganz leise hinter sich zu. Otto schaut ihm zufrieden nach."""
    a, z = E['raus'], E['zu']; g = min(1, max(0, (t - a) / (z - .15 - a))); tuerblatt_(-104 * (1 - k(t, z, z + .36))); p = mix((.72, -.95), (1.30, -.30), min(1, g * 2)) if g < .5 else mix((1.30, -.30), (1.36, 1.6), g * 2 - 1); b = spricht('otto', t)
    silb(t, ort=p, dreh=mix(145, 178, k(g, .35, .6)), gross=.86, huefte=.74, knie=.7, lehne=40, hals=8, kopf=(26, 0, 0), auf=.7, gehen=(2.7 * g, .22, .08), hr=(-.3, -.30, .45), hl=(.3, -.30, .45), starr=.2); otto(t, ort=(.02, -1.35), dreh=50, kopf=(-6, 0, 22), auf=.14 - blinz(t, .3), braue=(14, -6), lau=1., hl=(.42, -.20, .84), fl=(.9, .1, None), hr=mix((-.25, -.02, .56), (-.34, -.50, 1.10 + .05 * sin(t * 13)), b), fr=(.05, .5, None), fest=True); fackel(t, 1); in_haenden(t)
    return B('otto', az=20, daz=-7, el=5, fov=40, oben=.20, unten=.26, seite=.10, ab=dict(otto=.12), extra=((1.72, -.1, 1.9),), vorn=('silbon',), zeit=(0, 1), hell=flack(t))
# ------------------------------------------------------------------ 6. Der Morgen und der Zuschauer
def s_du(t, u):
    """Morgen. Otto steht mit dem Hut des Vaters vor dem Haus und kaut. Weit hinten trottet das Monster mit hängendem Kopf davon."""
    s = 1.0 * (t - E['du']); silb(t, ort=(-9.0 - .5 * s, 9 + .6 * s), dreh=140, gross=1.6, huefte=1.1, lehne=34, hals=6, kopf=(24, 0, 0), gehen=(s / 1.5, .26, .10), hr=(-.3, -.30, .35), hl=(.3, -.30, .35))
    m = .5 + .5 * sin(t * 4.2); otto(t, ort=(.42, -2.0), dreh=-10, kopf=(-4, 3 * sin(t * 2), -30), auf=.12 - blinz(t, .3), braue=(12, -4), lau=1., mund=(kauen(t), .07, .6, 0), hl=(.26, -.34, .64), fl=(.5, .3, None), hr=mix((-.20, -.34, .76), (-.10, -.34, 1.08), m), fr=(.4, .4, None), fest=True); in_hand(O.chips, O, 1, (0, -.03, -.08)); in_haenden(t)
    return C((2.3 - .15 * u, -5.6, 1.15), (-2.85, 3.2, 1.55), 41, fackel=0, weg=('mondscheibe',))
def s_schluss(t, u):
    """Wieder Nacht. Das Lager ist leer, das Pfeifen klingt ganz weit weg. Dann schiebt sich sein Gesicht von der Seite vor den Zuschauer."""
    a = E['rein']; v = k(t, a, a + 1.1)
    if t > a - .05: silb(t, ort=(mix(3.1, .92, v), -3.75), dreh=-12, gross=1.15, huefte=.92, knie=.5, lehne=34, hals=20, kopf=(14, knack(t, a + .8, 10, 24, 40), mix(-10, 6, v)), starr=.9, auf=1.25, mund=(.05 + .30 * k(t, a + 1.0, a + 1.5), .158, 1.3, 0), hr=(-.62, -.35, .75), hl=(.62, -.35, .75), **KRALL)
    return C((.25, -8.3, 1.75), (.35, -1, 1.55), 38, feuer=.0 if t > a else .0, licht='grusel', hell=1.0)
SZ = [(0, 'hook', 'altstube', s_hook), (E['bild2'], 'bild2', 'altstube', s_bild2), (E['alt'], 'rancho', 'rancho', s_rancho), (E['sohn'], 'sohn', 'rancho', s_sohn), (E['tisch'], 'tisch', 'stube', s_tisch), (E['leer'], 'leer', 'stube', s_leer_), (E['haende'], 'haende', 'stube', s_haende), (E['otto1'], 'pizza', 'llanos', s_pizza), (E['wut'], 'wut', 'stube', s_wut), (E['hut'], 'hut', 'stube', s_hut), (E['familie'], 'familie', 'stube', s_familie), (E['fluch'], 'fluch', 'fluch', s_fluch), (E['last'], 'last', 'fluch', s_last), (E['immer'], 'immer', 'fluch', s_immer), (E['otto2'], 'heckle', 'llanos', s_heckle), (E['grat'], 'grat', 'grat', s_grat), (E['hain'], 'hain', 'hain', s_hain), (E['name'], 'pfeifer', 'hain', s_pfeifer),
      (E['lager'], 'fern', 'llanos', s_fern), (E['leer2'], 'horizont', 'llanos', s_weg), (E['nah'], 'nah', 'llanos', s_nah), (E['ruf'], 'ruf', 'llanos', s_ruf), (E['starrt'], 'starrt', 'llanos', s_starrt), (E['geht'], 'geht', 'llanos', s_geht), (E['ab'], 'sack', 'llanos', s_sack), (E['schaedel'], 'schaedel', 'llanos', s_schaedel), (E['papa'], 'papa', 'llanos', s_papa), (E['auf'], 'auf', 'llanos', s_auf), (E['los'], 'los', 'llanos', s_los), (E['lauf'], 'lauf', 'hain', s_lauf), (E['haus'], 'haus', 'ruine', s_haus),
      (E['tuer'], 'tuer', 'altstube', s_tuer), (E['lausch'], 'lausch', 'altstube', s_lausch), (E['denkste'], 'denkste', 'altstube', s_denkste), (E['stille'], 'stille', 'altstube', s_stille), (E['hand'] - .05, 'hand', 'altstube', s_hand), (E['merkt'], 'merkt', 'altstube', s_merkt), (E['dreh'], 'dreh', 'altstube', s_dreh), (E['beug'], 'beug', 'altstube', s_beug), (E['nein'], 'nein', 'altstube', s_nein), (E['klein'], 'klein', 'altstube', s_klein), (E['raus'], 'raus', 'altstube', s_raus), (E['du'], 'du', 'hausmorgen', s_du), (E['nacht'], 'schluss', 'llanos', s_schluss)]
los(SZ)
