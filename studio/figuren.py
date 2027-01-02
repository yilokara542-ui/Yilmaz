"""Otto (Held, Gangster-Look), El Silbón (Der Pfeifer), sein Papa (Gerippe), Lehrerin, lose Knochen und Hähnchenkeule."""
from bau import *
FONT = None
class Hand:
    """Comic-Hand mit drei Fingern und Daumen. Ursprung = Handgelenk, Finger zeigen nach -z."""
    def __init__(s, eltern, g, ma, seite, lang=1., duenn=1., kralle=None):
        s.g = leer('hand', eltern); s.k, s.seite, s.l = g, seite, lang; kugel('ballen', (g * .62, g * .40, g * .66), ma, s.g, (0, 0, -g * .55)); s.f = []
        for i in range(4): s.f.append(rohr('finger', [(0, 0, 0), (0, 0, -.5), (0, 0, -1)], g * (.235 if lang < 1.5 else .17) * duenn, ma, s.g, radien=[1, 1, .85 if not kralle else .55], aufl=4))
        s.n = [kugel('kralle', (g * .12, g * .12, g * .34), kralle, s.g) for _ in range(4)] if kralle else []
    def pose(s, krumm=.25, spreiz=.5, zeig=None, daumen=.6):
        g, L = s.k, s.l
        for i in range(4):
            kr = krumm if not (zeig is not None and i == 0) else zeig
            if i < 3: x = (i - 1) * g * .40; b = V((x, 0, -g * .95)); sp = (i - 1) * spreiz * .5; l = g * L * (.95, 1.05, .9)[i]
            else: b = V((s.seite * g * .5, -g * .1, -g * .45)); sp = s.seite * daumen * 1.1; l = g * L * .62; kr = krumm * .5
            a1, a2 = kr * 1.5, kr * 3.1; d1 = V((math.sin(sp) * math.cos(a1), -math.sin(a1), -math.cos(sp) * math.cos(a1))); d2 = V((math.sin(sp) * math.cos(a2), -math.sin(a2), -math.cos(sp) * math.cos(a2))); p1 = b + d1 * l * .52; p2 = p1 + d2 * l * .48; rohr_setze(s.f[i], (b, p1, p2))
            if s.n: s.n[i].location = p2 + d2 * g * .18; s.n[i].rotation_euler = (d2.to_track_quat('Z', 'X')).to_euler()
    def richte(s, p, d, roll=0.):
        s.g.location = p; s.g.rotation_euler = ((-V(d)).to_track_quat('Z', 'Y') @ Euler((0, 0, roll)).to_quaternion()).to_euler()
class Otto:
    def __init__(s):
        s.w = leer('Otto'); H = mat('haut', '#f6c79b'); HD = mat('haut2', '#e9ae80'); J = mat('jacke', '#232330'); G = mat('gold', '#f5b81f'); W = mat('weiss', '#f4f1ea'); HA = mat('haar', '#d9541a', schatten=False); CAP = mat('cap', '#191922', schatten=False); s.H = H
        s.becken = leer('becken', s.w, (0, 0, .46)); s.rumpf = leer('rumpf', s.becken)
        drehform('jacke', [(.02, -.06), (.17, -.06), (.205, -.02), (.198, .05), (.212, .07), (.205, .2), (.19, .32), (.15, .40), (.085, .445), (.02, .45)], J, s.rumpf, flach=.82); drehform('bund', [(.19, -.055), (.214, -.05), (.214, .0), (.19, .005)], mat('bund', '#3a3a4a'), s.rumpf, flach=.82, linie=.006); drehform('kragen', [(.075, .41), (.118, .41), (.128, .475), (.1, .48)], J, s.rumpf, flach=.9, linie=.008); drehform('kragengold', [(.10, .452), (.131, .452), (.131, .466), (.10, .466)], G, s.rumpf, flach=.9, linie=0)
        rohr('zip', [(0, -.150, .36), (0, -.172, .2), (0, -.176, .0)], .008, G, s.rumpf, linie=0)
        s.kette = [rohr('kette', [(-.10, -.03, .44), (-.10, -.16, .36), (0, -.215, .24), (.10, -.16, .36), (.10, -.03, .44)], .0135, G, s.rumpf, linie=.006)]; an = leer('anhaenger', s.rumpf, (0, -.198, .222)); drehform('ring', [(.030, -.012), (.055, -.012), (.055, .012), (.030, .012)], G, an, rot=(90, 0, 0), n=28, linie=.006)
        kugel('hals', (.062, .062, .09), H, s.rumpf, (0, 0, .46), linie=0); s.kopf = leer('kopf', s.rumpf, (0, 0, .50)); K = s.k = leer('kopfmitte', s.kopf, (0, -.01, .255)); A = s.ab = (.315, .29, .295); kugel('schaedel', A, H, K, n=40)
        for x in (-1, 1): kugel('ohr', (.045, .035, .065), H, K, (x * .312, .03, -.03)); kugel('ohrin', (.022, .02, .038), HD, K, (x * .33, .008, -.03), linie=0)
        kugel('nase', (.030, .030, .026), H, K, (0, -.298, -.045), linie=.006); drehform('ohrring', [(.010, -.005), (.021, -.005), (.021, .005), (.010, .005)], G, K, (.338, .0, -.105), rot=(0, 90, 0), n=16, linie=.004)
        s.augen = [Auge(K, (x * .118, -.232, .035), .098, mat('lid', '#e3a678'), dreh=x * 20) for x in (-1, 1)]
        s.braue = []
        for x in (-1, 1):
            b = leer('braue', K, (x * .122, -.272, .158), (0, 0, x * 22)); s.braue.append(b); R = [(-.068, .008, .0), (-.02, -.012, .012), (.02, -.012, .012), (.068, .008, .0)]
            if x < 0: rohr('br', R, .0165, mat('brauen', '#7d2c0c', schatten=False), b, linie=.004, radien=[.7, 1, 1, .7])
            else: rohr('br1', [(-.068, .008, 0), (-.03, -.01, .010), (.010, -.014, .013)], .0165, MAT['brauen'], b, linie=.004, radien=[.7, 1, .9]); rohr('br2', [(.036, -.008, .009), (.050, .0, .005), (.070, .008, 0)], .0150, MAT['brauen'], b, linie=.004, radien=[.9, .9, .6])
        pf = leer('pflaster', K, (-.195, -.212, -.082), (0, -22, -42)); quader('pf', (.10, .014, .036), mat('pflaster', '#e8c79a'), pf, rund=.006, linie=.005); quader('pf2', (.030, .018, .030), mat('pflaster2', '#cfa878'), pf, rund=.004, linie=0)
        for x, z in ((.17, -.075), (.205, -.055), (.215, -.095)): kugel('sommer', (.009, .006, .009), mat('sommer', '#c9793f'), K, (x, -.29 * math.sqrt(1 - (x / .315) ** 2 - (z / .295) ** 2) - .003, z), linie=0, n=10)
        s.mund = Mund(K, A, (0, -.155), [MAT['tinte'], mat('zahn', '#fffaf0', schatten=False), mat('rachen', '#5a1020', schatten=False), mat('zunge', '#e2566a', schatten=False)])
        # Cap verkehrt herum: Schirm hinten, vorne der Bogen mit Haaren
        c = leer('cap', K, (0, .008, .035), (-9, 0, 0)); s.cap = c; kugel('kappe', (.338, .318, .318), CAP, c, von=18, n=40); drehform('band', [(.318, .085), (.329, .085), (.326, .125), (.314, .125)], CAP, c, flach=.94, linie=.006, n=40); kugel('knopf', (.03, .03, .018), G, c, (0, 0, .318), linie=.005)
        sch = kugel('schirm', (.235, .23, .03), CAP, c, (0, .33, .10), rot=(-14, 0, 0)); kugel('schirmgold', (.238, .233, .012), G, c, (0, .333, .088), rot=(-14, 0, 0), linie=0)
        bog = [(.105 * math.cos(w * RAD), .088 * math.sin(w * RAD)) for w in range(0, 181, 12)]; b = leer('bogen', c, (0, -.298, .125), (-22, 0, 0)); form('loch', bog, .04, HA, b, linie=.007); quader('riemen', (.215, .03, .026), G, b, (0, -.012, .0), rund=.008, linie=.005)
        for x, z, w, l in ((-.06, .02, 28, .12), (-.015, .022, 6, .14), (.035, .02, -18, .13), (.07, .02, -38, .10)): rohr('pony', [(x, -.01, z), (x - math.sin(w * RAD) * l * .5, -.055, z - .035), (x - math.sin(w * RAD) * l, -.045, z - l * .75)], .030, HA, b, radien=[1, .9, .12], linie=.006)
        for x in (-1, 1):
            for y, z, l in ((-.13, .10, .11), (-.05, .085, .14), (.04, .08, .15), (.13, .075, .15)): r = .30 * math.sqrt(max(.1, 1 - (y / .30) ** 2)); rohr('strahn', [(x * r * .98, y, z), (x * (r + .05), y - .01, z - l * .45), (x * (r + .018), y + .01, z - l)], .040, HA, K, radien=[1, .95, .15], linie=.006)
        for i in range(7): w = (20 + i * 23.3) * RAD; rohr('nacken', [(.27 * math.cos(w), .27 * math.sin(w), .08), (.33 * math.cos(w), .32 * math.sin(w), -.02), (.30 * math.cos(w), .29 * math.sin(w), -.14)], .05, HA, K, radien=[1, 1, .15], linie=.006)
        s.arm, s.streif, s.hand, s.saum = [], [], [], []
        for x in (-1, 1): s.arm.append(rohr('arm', [(0, 0, 0)] * 4, .062, J, s.w, radien=[1.0, 1.12, .95, .9], aufl=10)); s.streif.append(rohr('streif', [(0, 0, 0)] * 4, .012, G, s.w, linie=0, aufl=10)); s.saum.append(kugel('saum', (.060, .060, .026), mat('bund', ''), s.w, linie=.006)); s.hand.append(Hand(s.w, .066, H, -x))
        s.bein, s.bstreif, s.schuh = [], [], []
        for x in (-1, 1):
            s.bein.append(rohr('bein', [(0, 0, 0)] * 3, .082, mat('hose', '#2b2b38'), s.w, radien=[1.1, 1, .82], aufl=10)); s.bstreif.append(rohr('bstr', [(0, 0, 0)] * 3, .012, W, s.w, linie=0, aufl=10)); f = leer('schuh', s.w); s.schuh.append(f); kugel('sneaker', (.082, .135, .07), W, f, (0, -.05, .06)); quader('sohle', (.155, .27, .035), mat('sohle', '#d9d4c8'), f, (0, -.05, .018), rund=.016, linie=.007); quader('swoosh', (.17, .07, .018), G, f, (0, -.03, .07), rund=.004, linie=0, rot=(18, 0, 0)); kugel('schaft', (.066, .07, .05), W, f, (0, .03, .10), linie=.006)
        # Schulranzen
        R = s.ranzen = leer('ranzen'); L = mat('lila', '#6d3aa8'); LD = mat('lila2', '#4c2580'); RE = mat('reflex', '#e9eef5'); quader('kasten', (.44, .24, .46), L, R, (0, 0, .25), rund=.045); s.klappe = leer('klappe', R, (0, .10, .47)); quader('kl', (.45, .25, .035), LD, s.klappe, (0, -.11, .012), rund=.014); quader('kl2', (.45, .03, .20), LD, s.klappe, (0, -.235, -.085), rund=.014); quader('kr', (.455, .034, .022), RE, s.klappe, (0, -.236, -.14), rund=.004, linie=0); quader('tasche', (.32, .07, .16), LD, R, (0, -.14, .13), rund=.02); quader('tr', (.325, .072, .022), RE, R, (0, -.142, .15), rund=.004, linie=0); quader('schlossl', (.05, .02, .06), G, s.klappe, (0, -.255, -.17), rund=.006, linie=.005)
        s.loch = quader('innen', (.38, .18, .03), mat('innen', '#0b0612', 'glueh', .0), R, (0, 0, .475), rund=0, linie=0); s.glut = [kugel('glut', (.046, .014, .036), mat('glut', '#ffd21a', 'glueh', 1.6), R, (x * .085, -.166, .40), linie=0, n=16) for x in (-1, 1)]; drehform('griff', [(.045, -.01), (.065, -.01), (.065, .01), (.045, .01)], LD, R, (0, .10, .50), rot=(90, 0, 0), n=18, linie=.005)
        s.gurt = [rohr('gurt', [(x * .10, .17, .42), (x * .145, .05, .47), (x * .135, -.155, .36), (x * .15, -.14, .14), (x * .17, .12, .06)], .019, LD, s.rumpf, linie=.006) for x in (-1, 1)]
        # Requisiten
        s.fern = quader('fernbedienung', (.055, .03, .19), mat('fern', '#3b3f4d'), None, rund=.012, linie=.006); quader('knopfr', (.022, .012, .016), mat('rot', '#ff3326', 'glueh', 1.3), s.fern, (0, -.017, .065), rund=0, linie=0); [quader('kn', (.012, .01, .012), W, s.fern, (x, -.016, z), rund=0, linie=0) for x in (-.014, .014) for z in (.03, .005, -.02, -.045)]
        s.mik = leer('mikro'); rohr('griffm', [(0, 0, 0), (0, 0, .09), (0, 0, .19)], .024, mat('mik', '#2c2c36'), s.mik, linie=.006); kugel('korb', .046, mat('korb', '#aab2bf'), s.mik, (0, 0, .225), linie=.007); drehform('mring', [(.03, 0), (.036, 0), (.036, .018), (.03, .018)], G, s.mik, (0, 0, .178), n=18, linie=0)
        C = s.chips = leer('chips'); form('tuete', [(-.11, .0), (-.125, .03), (-.10, .15), (-.12, .29), (.12, .29), (.10, .15), (.125, .03), (.11, 0)], .09, mat('chipsrot', '#e02f2a'), C, linie=.008); form('tu2', [(-.104, .10), (-.104, .19), (.104, .19), (.104, .10)], .096, mat('chipsgelb', '#ffcf2e'), C, linie=0); schrift('CHIPS', .066, mat('chipsrot', ''), C, (0, -.052, .145), font=FONT); s.chip = kugel('chip', (.045, .012, .036), mat('chipgold', '#f2b03c'), None, linie=.006, n=14)
    def pose(s, ort=(0, 0), dreh=0., sitz=0., lehne=0., kopf=(0, 0, 0), auf=.22, blick=(0, 0), braue=(0, 0), brh=0., mund=(0, .07, 0, 0), hr=None, hl=None, fr=(.25, .5, None), fl=(.25, .5, None), rr=0., rl=0., dr=None, dl=None, ranzen='ruecken', huep=0., beine=None, atmen=0., capz=0., gurt=None, kipp=0., roll=0., fuss=(0, 0), twist=0.):
        """hr/hl: Handziel im Figurenraum (x rechts im Bild = +x). fr/fl: (krumm, spreiz, zeigefinger)"""
        s.w.location = (*ort, huep); s.w.rotation_euler = (kipp * RAD, roll * RAD, dreh * RAD); hz = .46 + (.56 - .46) * sitz; s.becken.location = (0, 0, hz); s.rumpf.rotation_euler = (-lehne * RAD, 0, twist * RAD); s.rumpf.scale = (1 - atmen * .004, 1 - atmen * .004, 1 + atmen * .012); s.kopf.rotation_euler = (kopf[0] * RAD, kopf[1] * RAD, kopf[2] * RAD); s.cap.location.z = .035 + capz
        for a, x in zip(s.augen, (-1, 1)): a.setze(auf if not isinstance(auf, tuple) else auf[0 if x < 0 else 1], *blick, schief=x * -6)
        for b, x in zip(s.braue, (0, 1)): b.location.z = .158 + brh * (.045 if x == 0 or brh < 0 else .06); b.rotation_euler = (0, (1, -1)[x] * braue[x] * RAD, (-22, 22)[x] * RAD)
        s.mund.setze(mund[0] * .19, mund[1], mund[2] * .05, mund[3] * .02)
        M = Matrix.Translation((0, 0, hz)) @ Euler((-lehne * RAD, 0, twist * RAD)).to_matrix().to_4x4()
        for i, x in enumerate((-1, 1)):
            S = M @ V((x * .165, .0, .355)); S0 = M @ V((x * .10, .0, .36)); h = (hr, hl)[i]
            if h is None: h = (x * .29, -.07, .42 + .1 * sitz) if not sitz else (x * .22, -.33, .66)
            h = V(h); E = ik(S, h, .19, .19, (x * .8, .35, -.5)); E = S + (E - S) * 1.12; rohr_setze(s.arm[i], (S0, S + (E - S) * .25, E + (h - E) * .1, h)); o = V((x * .058, -.012, .018)); rohr_setze(s.streif[i], (S0 + o, S + (E - S) * .25 + o * 1.14, E + (h - E) * .1 + o, h + o * .9)); d = (dr, dl)[i]; d = V(d).normalized() if d else (h - E).normalized(); dd = (h - E).normalized(); s.saum[i].location = h - dd * .012; s.saum[i].rotation_euler = dd.to_track_quat('Z', 'X').to_euler(); s.hand[i].richte(h, d, (rr, rl)[i] * RAD); f = (fr, fl)[i]; s.hand[i].pose(f[0], f[1], f[2])
            B = M @ V((x * .085, 0, -.03)); F = V(beine[i]) if beine else (V((x * .12, -.60, .0)) if sitz else V((x * .10, 0, 0))); kn = ik(B, F + V((0, .02, .10)), .29, .29, (x * .15, -1, .55 if sitz else .1)) if sitz or beine else (B + F + V((0, .02, .1))) / 2 + V((x * .008, -.012, 0)); e = F + V((0, .03, .10)); rohr_setze(s.bein[i], (B, kn + (kn - (B + e) / 2) * (.55 if sitz else 0), e)); q = V((x * .078, -.01, .01)); rohr_setze(s.bstreif[i], (B + q, kn + (kn - (B + e) / 2) * (.55 if sitz else 0) + q, e + q * .85)); s.schuh[i].location = F; s.schuh[i].rotation_euler = (fuss[i] * RAD, 0, x * 12 * RAD)
        g = ranzen == 'ruecken' if gurt is None else gurt
        for q in s.gurt: q.hide_render = not g
    def hand_welt(s, i): bpy.context.view_layer.update(); h = s.hand[i].g.matrix_world; return h
class Silbon:
    """Der Pfeifer: viel zu lange Glieder, glühende Punkte in leeren Augenhöhlen, Grinsen von Ohr zu Ohr, zerfetzter Poncho, Knochenkette, Sack voller Knochen."""
    def __init__(s):
        R_ = random.Random(5); s.w = leer('Silbon'); H = mat('shaut', '#9db0a2'); HD = mat('shaut2', '#6d8176'); P = mat('poncho', '#33202c', muster='z', f2='#6e2430', sk=1.3); HU = mat('hut', '#4a382e'); DK = mat('dunkel', '#0b0810', schatten=False); KN = mat('knochen', '#ece2c4'); SA = mat('sack', '#7d6244'); HO = mat('shose', '#251d29')
        s.brust = leer('brust', s.w); z = [(.02, .30), (.09, .31), (.19, .26), (.28, .12), (.33, -.15), (.37, -.42), (.41, -.66), (.36, -.67), (.02, -.55)]; o = drehform('poncho', z, P, s.brust, flach=.72, n=60); fetzen = [R_.uniform(-.34, .12) for _ in range(30)]
        for v in o.data.vertices:
            if v.co.z < -.35: w = (math.atan2(v.co.y, v.co.x) / 6.283 % 1) * 60; v.co.z += fetzen[int(w / 2) % 30] * (1 if int(w) % 2 else .25) * min(1, (-.35 - v.co.z) / .25)
        s.unter = rohr('leib', [(0, 0, 0)] * 3, .12, HO, s.w, radien=[.9, .8, 1.05], aufl=8); s.hals = rohr('shals', [(0, 0, 0)] * 3, .050, H, s.w, aufl=8)
        for i in range(9): w = (-72 + i * 18) * RAD; p = V((math.sin(w) * .20, -math.cos(w) * .19 - .02, .235 - .07 * math.cos(w))); rohr('kette', [p, p + V((math.sin(w) * .03, -.02, -.07)), p + V((math.sin(w) * .05, -.035, -.15))], .014, KN, s.brust, linie=.005, radien=[1.5, .8, 1.5])
        s.kopf = leer('skopf', s.w); K = s.kopf; s.ab = (.195, .20, .345); kugel('sschaedel', s.ab, H, K, n=40)
        for x in (-1, 1): kugel('jochbein', (.060, .045, .034), H, K, (x * .118, -.150, -.020), linie=.006, rot=(0, x * 24, 0)); kugel('wange', (.042, .030, .085), HD, K, (x * .135, -.128, -.105), linie=0, rot=(0, x * 12, 0)); kugel('hoehle', (.078, .050, .084), DK, K, (x * .084, -.158, .070), linie=0, rot=(0, x * -16, 0)); rohr('nasloch', [(x * .010, -.214, .0), (x * .022, -.212, -.045)], .010, DK, K, linie=0, radien=[.5, 1.1])
        s.augen, s.braue = [], []; GL = mat('sglut', '#ffe14a', 'glueh', 2.1)
        for x in (-1, 1): a = leer('sauge', K, (x * .084, -.206, .070)); kugel('sglut', (.034, .012, .034), GL, a, linie=0, n=18); kugel('spup', (.010, .006, .016), DK, a, (0, -.010, 0), linie=0, n=12); s.augen.append(a)
        for x in (-1, 1): b = leer('sbraue', K, (x * .086, -.196, .140)); s.braue.append(b); rohr('swulst', [(-.082, .030, 0), (0, -.010, .012), (.082, .030, 0)], .026, H, b, radien=[.6, 1.1, .6], linie=.006)
        s.mund = Mund(K, s.ab, (0, -.150), [MAT['tinte'], mat('szahn', '#efe6bf', schatten=False), mat('srachen', '#1d0510', schatten=False), mat('szahn2', '#d8caa0', schatten=False)], zack=1, K=26, rand=.010); s.lippe = drehform('lippe', [(.010, -.018), (.034, -.016), (.038, .012), (.012, .016)], HD, K, (0, -.198, -.150), rot=(90, 0, 0), n=20, linie=.006); kugel('lippenloch', (.014, .006, .016), DK, s.lippe, (0, 0, .018), linie=0, n=12)
        for i in range(15):
            w = (-8 + i * 14.0) * RAD; x, y = math.cos(w), math.sin(w); l = .62 + .16 * math.sin(i * 2.7); rohr('shaar', [(x * .17, y * .17 + .02, .17), (x * .225, y * .215 + .03, -.08), (x * (.235 + .03 * math.sin(i * 5)), y * .20 + .03, .1 - l)], .026, DK, K, radien=[1, .85, .1], linie=0)
        for x in (-.10, .045): rohr('straehne', [(x, -.165, .22), (x * 1.5, -.245, .05), (x * 1.3, -.235, -.22)], .0085, DK, K, radien=[1, .9, .1], linie=0)
        h = leer('hut', K, (0, .02, .185), (-13, 0, 0)); s.hut = h; o = drehform('krempe', [(.19, .03), (.38, -.005), (.55, .0), (.66, .03), (.67, .045), (.55, .03), (.38, .025), (.19, .06)], HU, h, n=72); riss = {k: R_.uniform(.10, .24) for k in (5, 6, 17, 31, 44, 45, 58, 66)}
        for v in o.data.vertices:
            r = math.hypot(v.co.x, v.co.y); w = math.atan2(v.co.y, v.co.x); k = round(w / 6.283 * 72) % 72; f = max(0, (r - .38) / .29)
            if k in riss and r > .5: q = 1 - riss[k] * f / r; v.co.x *= q; v.co.y *= q
            v.co.z += (.05 * math.cos(2 * w + .5) - .10 * abs(math.cos(w)) + .03 * math.sin(7 * w)) * f
        o = drehform('krone', [(.235, .02), (.215, .12), (.17, .28), (.115, .42), (.02, .45)], HU, h)
        for v in o.data.vertices: v.co.x += .45 * max(0, v.co.z - .12) ** 1.6; v.co.y += .30 * max(0, v.co.z - .1) ** 1.5
        drehform('hutband', [(.220, .045), (.236, .045), (.226, .10), (.212, .10)], mat('hutband', '#6b1620'), h, linie=.005); s.arm, s.hand = [], []
        for x in (-1, 1): s.arm.append([rohr('sarm', [(0, 0, 0)] * 3, .036, H, s.w, radien=[1, .8, .75], aufl=10), rohr('saermel', [(0, 0, 0)] * 4, .070, HO, s.w, radien=[.9, 1.05, .8, 1.05], aufl=8)]); s.hand.append(Hand(s.w, .082, H, -x, lang=3.1, duenn=.85, kralle=DK))
        s.bein = [rohr('sbein', [(0, 0, 0)] * 3, .050, HO, s.w, radien=[1.2, .9, .7], aufl=8) for _ in '12']; s.fuss = [kugel('sfuss', (.075, .22, .055), mat('stiefel', '#1d1718'), s.w, linie=.011) for _ in '12']
        S = s.sack = leer('sack', s.brust, (.27, .33, -.06)); S.scale = (1.12,) * 3; kugel('beutel', (.33, .27, .42), SA, S, (0, 0, -.12)); drehform('hals_s', [(.15, .2), (.07, .28), (.15, .37), (.11, .375), (.02, .33)], SA, S); drehform('strick', [(.07, .262), (.092, .27), (.092, .292), (.07, .3)], KN, S, linie=.004); quader('flicken', (.17, .02, .15), mat('flicken', '#4b3826'), S, (-.05, -.255, -.10), rot=(0, 12, 0), rund=.008, linie=.005)
        kugel('schaedelchen', (.085, .08, .09), KN, S, (-.12, .0, .38)); [kugel('sl', (.026, .012, .032), DK, S, (-.12 + x * .035, -.078, .385), linie=0, n=12) for x in (-1, 1)]
        for a, b in (((.05, 0, .28), (.15, 0, .56)), ((.0, .05, .28), (.02, .10, .62)), ((.08, -.03, .26), (.27, -.05, .44))): rohr('knochen1', [a, mix3(a, b, .5), b], .022, KN, S, linie=.007); [kugel('kn', .034, KN, S, V(b) + V(d), linie=.007, n=14) for d in ((-.024, 0, .01), (.026, 0, -.01))]
    def pose(s, ort=(0, 1.75), z=0., huefte=1.25, lehne=52., hals=10., kopf=(0, 0, 0), dreh=0., auf=.9, blick=(0, 0), braue=14., brh=0., mund=(0, .14, 1., 0), pfeif=0., hr=None, hl=None, fr=(.25, .6, None), fl=(.25, .6, None), dr=None, dl=None, rr=0., rl=0., gross=1., roll=0., kipp=0., beine=None, atmen=0., sack=True, fuss=(0, 0), twist=0., knie=.15, rumpf=.72):
        """knie: 0 = Knie nach vorn, 1 = Spinnenhocke mit Knien weit nach außen."""
        s.w.location = (*ort, z); s.w.rotation_euler = (kipp * RAD, roll * RAD, dreh * RAD); s.w.scale = (gross,) * 3; R = Euler((lehne * RAD, 0, 0)).to_matrix(); hu = V((0, 0, huefte)); br = hu + R @ V((0, 0, rumpf)); s.brust.location = br; s.brust.rotation_euler = (lehne * .72 * RAD, 0, 0); s.brust.scale = (1 + atmen * .05,) * 3; M = Matrix.Translation(br) @ Euler((lehne * .72 * RAD, 0, 0)).to_matrix().to_4x4(); rohr_setze(s.unter, (hu - V((0, 0, .05)), hu + R @ V((0, .05, .35)), br)); [setattr(q, 'hide_render', not sack) for q in (s.sack, *s.sack.children_recursive)]
        nh = M @ V((0, 0, .28)); R2 = Euler(((lehne * .72 + hals) * RAD, 0, 0)).to_matrix(); k = nh + R2 @ V((0, 0, .34)); rohr_setze(s.hals, (nh - V((0, 0, .03)), nh + R2 @ V((0, .05, .14)), k - V((0, -.04, .10)))); s.kopf.location = k; s.kopf.rotation_euler = (kopf[0] * RAD, kopf[1] * RAD, kopf[2] * RAD); s.kopfort = k
        for a, x in zip(s.augen, (-1, 1)): a.scale = (1, 1, max(.10, min(1.25, auf))); a.location = (x * .084 + blick[0] * .024, -.206, .070 + blick[1] * .022)
        for b, x in zip(s.braue, (-1, 1)): b.location.z = .142 + brh * .035; b.rotation_euler = (0, -x * braue * RAD, x * 14 * RAD)
        pf = pfeif >= .5; [setattr(q, 'hide_render', not pf) for q in (s.lippe, *s.lippe.children)]; s.mund.o.hide_render = pf; s.mund.setze(mund[0] * .30, mund[1], mund[2] * .07, mund[3] * .02); q = 1 + .14 * math.sin(pfeif * 40); s.lippe.scale = (q, q, 1)
        for i, x in enumerate((-1, 1)):
            S = M @ V((x * .23, -.02, .17)); h = (hr, hl)[i]; h = V(h) if h is not None else S + V((x * .16, -.10, -1.30)); E = ik(S, h, .78, .80, (x * (.45 + .55 * knie), .45, -.55 + .65 * knie)); E = S + (E - S) * 1.06; rohr_setze(s.arm[i][0], (S, E, h)); S0 = M @ V((x * .08, 0, .17)); rohr_setze(s.arm[i][1], (S0, S + (E - S) * .12, S + (E - S) * .5, S + (E - S) * .82)); d = (dr, dl)[i]; d = V(d).normalized() if d else (h - E).normalized(); s.hand[i].richte(h, d, (rr, rl)[i] * RAD); f = (fr, fl)[i]; s.hand[i].pose(*f)
            B = hu + V((x * .11, 0, -.08)); F = V(beine[i]) if beine else V((x * (.17 + .22 * knie), .0, .0)); q = F + V((0, .03, .08)); kn = ik(B, q, .66, .68, (x * (.15 + 1.3 * knie), -1 + .55 * knie, .05 + .9 * knie)); rohr_setze(s.bein[i], (B, kn + (kn - (B + q) / 2) * .45, q)); s.fuss[i].location = F + V((0, -.08, .05)); s.fuss[i].rotation_euler = (fuss[i] * RAD, 0, x * (8 + 30 * knie) * RAD)
def mix3(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def knochen(name, l=.5, r=.03, eltern=None, ma=None):
    g = leer(name, eltern); K = ma or mat('knochen', '#ece2c4'); rohr('kb', [(-l / 2, 0, 0), (0, 0, .012), (l / 2, 0, 0)], r, K, g, linie=.007, radien=[1.1, .8, 1.1]); [kugel('kk', r * 1.5, K, g, (x * l / 2, y * r, 0), linie=.007, n=12) for x in (-1, 1) for y in (-1, 1)]; return g
def keule(eltern=None, r=1.):
    g = leer('keule', eltern); kugel('kf', (.082 * r, .078 * r, .115 * r), mat('braten', '#b5622a'), g, (0, 0, .10 * r)); rohr('kst', [(0, 0, 0), (0, 0, -.06 * r), (0, 0, -.13 * r)], .020 * r, mat('knochen', ''), g, linie=.006); [kugel('kkn', .028 * r, mat('knochen', ''), g, (x * .020 * r, 0, -.14 * r), linie=.006, n=12) for x in (-1, 1)]; return g
class Gerippe:
    """Der Papa aus dem Sack: kleines, stocksaures Skelett mit buschigem Schnurrbart. Ein Unterschenkel ist eine Hähnchenkeule."""
    def __init__(s):
        s.w = leer('Vater'); K0 = mat('knochen', '#ece2c4'); DK = mat('dunkel', '#0b0810', schatten=False); BT = mat('vbart', '#c9c4cc', schatten=False); s.rumpf = leer('vrumpf', s.w, (0, 0, .82)); rohr('wirbel', [(0, .03, 0), (0, .06, .28), (0, .03, .58)], .030, K0, s.rumpf, linie=.007)
        for i in range(8): kugel('wb', (.042, .040, .024), K0, s.rumpf, (0, .03 + .035 * math.sin(i / 7 * 3.14), .04 + i * .075), linie=.006, n=12)
        for z, r in ((.50, .17), (.41, .20), (.32, .205), (.23, .18)):
            for x in (-1, 1): rohr('rippe', [(0, .05, z), (x * r * 1.25, .04, z + .01), (x * r * 1.15, -.15, z - .05), (x * .02, -.165, z - .035)], .0165, K0, s.rumpf, linie=.006)
        rohr('brustbein', [(0, -.16, .48), (0, -.17, .34), (0, -.16, .18)], .020, K0, s.rumpf, linie=.006); [rohr('schluessel', [(0, -.10, .56), (x * .12, -.07, .575), (x * .24, .0, .55)], .018, K0, s.rumpf, linie=.006) for x in (-1, 1)]; [kugel('becken', (.11, .07, .085), K0, s.rumpf, (x * .07, .02, -.02), rot=(0, x * 24, 0), linie=.008) for x in (-1, 1)]
        K = s.kopf = leer('vkopf', s.rumpf, (0, 0, .82)); s.ab = (.215, .22, .215); kugel('vschaedel', s.ab, K0, K, (0, 0, .04), n=36); s.kiefer = leer('kiefer', K, (0, .0, -.06)); drehform('kief', [(.02, -.125), (.10, -.125), (.145, -.075), (.15, -.02), (.02, -.02)], K0, s.kiefer, (0, -.055, 0), flach=.95, n=28); [quader('vz', (.030, .02, .040), mat('szahn', '#efe6bf'), q, (-.066 + i * .033, -.186 + abs(i - 2) * .010, z), rund=.005, linie=.004) for q, z in ((K, -.085), (s.kiefer, -.030)) for i in range(5)]
        for x in (-1, 1): kugel('vh', (.066, .035, .072), DK, K, (x * .082, -.185, .055), linie=0)
        s.augen = [kugel('vglut', (.026, .012, .026), mat('vglut', '#8fe6ff', 'glueh', 1.9), K, (x * .082, -.222, .055), linie=0, n=16) for x in (-1, 1)]; kugel('vnase', (.022, .014, .032), DK, K, (0, -.212, -.012), linie=0, n=12); s.braue = []
        for x in (-1, 1): b = leer('vbraue', K, (x * .086, -.215, .140)); s.braue.append(b); rohr('vb', [(-.070, .018, 0), (0, -.012, .012), (.070, .018, 0)], .024, BT, b, radien=[.5, 1.2, .5], linie=.005); rohr('vbart', [(x * .008, -.235, -.045), (x * .075, -.245, -.050), (x * .150, -.190, -.110)], .030, BT, K, radien=[1, 1.2, .2], linie=.006)
        h = leer('vhut', K, (0, .01, .20), (-6, 0, 6)); drehform('vkr', [(.16, .0), (.34, .0), (.345, .018), (.16, .03)], mat('stroh', '#c99a45'), h, n=40); drehform('vkn', [(.17, .01), (.155, .12), (.10, .155), (.02, .15)], mat('stroh', ''), h); drehform('vband', [(.168, .025), (.180, .025), (.172, .062), (.160, .062)], mat('hutband', '#6b1620'), h, linie=.004)
        s.arm = [[rohr('varm', [(0, 0, 0)] * 2, .020, K0, s.w, ordnung=2, linie=.006) for _ in '12'] for _ in '12']; s.ell = [kugel('vell', .030, K0, s.w, linie=.006, n=12) for _ in '12']; s.hand = [Hand(s.w, .058, K0, -x, lang=1.45, duenn=.75) for x in (-1, 1)]; s.bein = [[rohr('vbein', [(0, 0, 0)] * 2, .026, K0, s.w, ordnung=2, linie=.007) for _ in '12'] for _ in '12']; s.knie = [kugel('vknie', .038, K0, s.w, linie=.006, n=12) for _ in '12']; s.fuss = [kugel('vfuss', (.06, .13, .045), K0, s.w, linie=.008) for _ in '12']; s.keule = keule(s.w, 1.55)
    def pose(s, ort=(0, 0), dreh=0., z=0., lehne=0., kopf=(0, 0, 0), auf=1., braue=20., mund=0., hr=None, hl=None, fr=(.3, .5, None), fl=(.3, .5, None), dr=None, dl=None, beine=None, gross=1., twist=0., fuss=(0, 0), huep=0.):
        s.w.location = (*ort, z); s.w.rotation_euler = (0, 0, dreh * RAD); s.w.scale = (gross,) * 3; s.rumpf.location.z = .82 + huep; s.rumpf.rotation_euler = (lehne * RAD, 0, twist * RAD); s.kopf.rotation_euler = [q * RAD for q in kopf]; s.kiefer.rotation_euler = (-22 * mund * RAD, 0, 0); s.kiefer.location.z = -.06 - .05 * mund; M = Matrix.Translation((0, 0, .82 + huep)) @ Euler((lehne * RAD, 0, twist * RAD)).to_matrix().to_4x4()
        for a in s.augen: a.scale = (1, 1, max(.1, auf))
        for b, x in zip(s.braue, (-1, 1)): b.rotation_euler = (0, -x * braue * RAD, x * 14 * RAD)
        for i, x in enumerate((-1, 1)):
            S = M @ V((x * .25, 0, .54)); h = (hr, hl)[i]; h = V(h) if h is not None else S + V((x * .10, -.10, -.52)); E = ik(S, h, .29, .29, (x, .4, -.4)); rohr_setze(s.arm[i][0], (S, E)); rohr_setze(s.arm[i][1], (E, h)); s.ell[i].location = E; d = (dr, dl)[i]; s.hand[i].richte(h, V(d).normalized() if d else (h - E).normalized()); s.hand[i].pose(*(fr, fl)[i])
            B = M @ V((x * .10, .02, -.05)); F = V(beine[i]) if beine else V((x * .12, 0, 0)); q = F + V((0, .03, .06)); kn = ik(B, q, .37, .37, (x * .1, -1, .1)); rohr_setze(s.bein[i][0], (B, kn)); rohr_setze(s.bein[i][1], (kn, q)); s.knie[i].location = kn; s.fuss[i].location = F + V((0, -.05, .04)); s.fuss[i].rotation_euler = (fuss[i] * RAD, 0, x * 10 * RAD)
            if i: s.bein[1][1].hide_render = True; s.keule.location = q + (kn - q) * .42; s.keule.rotation_euler = (kn - q).to_track_quat('Z', 'Y').to_euler()
class Lehrerin:
    def __init__(s):
        s.w = leer('Lehrerin'); H = mat('lhaut', '#f0bd98'); K0 = mat('kleid', '#2f7f79'); G = mat('grau', '#b9b4c4'); s.rumpf = leer('lrumpf', s.w, (0, 0, .75)); drehform('lkleid', [(.02, -.62), (.34, -.62), (.36, -.55), (.29, -.2), (.25, 0), (.29, .22), (.25, .42), (.12, .54), (.02, .55)], K0, s.rumpf, flach=.85); drehform('lkr', [(.07, .50), (.17, .48), (.18, .52), (.09, .56)], mat('weiss', '#f4f1ea'), s.rumpf, linie=.007); [kugel('perle', .026, mat('weiss', ''), s.rumpf, (.13 * math.sin(w * RAD), -.155 * math.cos(w * RAD) - .02, .46 - .06 * math.cos(w * RAD)), linie=.004, n=12) for w in range(-70, 71, 20)]
        kugel('lhals', (.07, .07, .1), H, s.rumpf, (0, 0, .56), linie=0); K = s.kopf = leer('lkopf', s.rumpf, (0, 0, .84)); s.ab = (.25, .235, .275); kugel('lsch', s.ab, H, K, n=36); kugel('lhaar', (.275, .262, .29), G, K, (0, .035, .03), von=8, n=36); kugel('lhaar2', (.272, .2, .25), G, K, (0, .09, -.01), n=32); kugel('dutt', (.14, .13, .125), G, K, (0, .05, .36)); rohr('stift', [(-.2, .03, .33), (0, .04, .37), (.2, .05, .41)], .014, mat('gold', '#f5b81f'), K, linie=.005)
        s.augen = [Auge(K, (x * .092, -.19, .02), .072, mat('llid', '#d99d9a'), dreh=x * 16, iris='#39699a') for x in (-1, 1)]; [drehform('lbrille', [(.088, -.009), (.104, -.009), (.104, .009), (.088, .009)], mat('brille', '#8c1c2c'), K, (x * .102, -.238, .015), rot=(90, 0, x * 14), n=28, linie=.004) for x in (-1, 1)]; rohr('steg', [(-.012, -.262, .025), (0, -.268, .035), (.012, -.262, .025)], .009, mat('brille', ''), K, linie=.003); kugel('lnase', (.03, .035, .034), H, K, (0, -.245, -.05), linie=.006)
        s.braue = [leer('lb', K, (x * .1, -.215, .135)) for x in (-1, 1)]; [rohr('lbr', [(-.06, .01, 0), (0, -.012, .014), (.06, .01, 0)], .011, mat('graud', '#6d6880'), b, linie=.003) for b in s.braue]; s.mund = Mund(K, s.ab, (0, -.14), [MAT['tinte'], MAT['zahn'], MAT['rachen'], MAT['zunge']], rand=.014); s.arm = [rohr('larm', [(0, 0, 0)] * 3, .062, K0, s.w, radien=[1.1, .9, .8], aufl=10) for _ in '12']; s.hand = [Hand(s.w, .068, H, -x) for x in (-1, 1)]; s.stock = rohr('stock', [(0, 0, .1), (0, 0, -.3), (0, 0, -.72)], .011, mat('holzstock', '#c98a4a'), s.hand[1].g, linie=.005)
    def pose(s, ort=(0, 0), dreh=0., lehne=0., kopf=(0, 0, 0), auf=.5, blick=(0, 0), braue=14., mund=(0, .07, -.5, 0), hr=None, hl=None, fl=(.9, .3, None), fr=(.3, .5, None), dutt=0.):
        s.w.location = (*ort, 0); s.w.rotation_euler = (0, 0, dreh * RAD); s.rumpf.rotation_euler = (lehne * RAD, 0, 0); s.kopf.rotation_euler = [k * RAD for k in kopf]; [a.setze(auf, *blick) for a in s.augen]; [setattr(b, 'rotation_euler', (0, -x * braue * RAD, 0)) for b, x in zip(s.braue, (-1, 1))]; s.mund.setze(mund[0] * .2, mund[1], mund[2] * .05, 0); M = Matrix.Translation((0, 0, .75)) @ Euler((lehne * RAD, 0, 0)).to_matrix().to_4x4()
        for i, x in enumerate((-1, 1)): S = M @ V((x * .23, 0, .40)); h = (hr, hl)[i]; h = V(h) if h else V((x * .36, -.15, .72)); E = ik(S, h, .25, .25, (x, .3, -.6)); rohr_setze(s.arm[i], (S, E, h)); s.hand[i].richte(h, (h - E).normalized()); s.hand[i].pose(*(fr, fl)[i])

def gang(ph, weite=.26, hub=.12, breite=.10, wipp=.03):
    """Geh- oder Laufzyklus: ph läuft um 2*pi je Doppelschritt. Liefert Fußpunkte, Fußwinkel, Auf und Ab, Armschwung."""
    F, W = [], []
    for i, x in enumerate((-1, 1)):
        p = ph + i * math.pi; F.append((x * breite, -weite * math.sin(p), hub * max(0, math.cos(p)))); W.append(-34 * max(0, math.cos(p + .7)) * (hub > .05) + 18 * max(0, math.sin(p)) * (math.cos(p) > 0))
    return dict(beine=F, fuss=W, huep=wipp * abs(math.cos(ph)), schwung=math.sin(ph))
class Mensch:
    """Menschen aus der Vergangenheit einer Legende: Sohn, Vater, Großvater, Mutter. Alles über Farben und Schalter, damit jede Folge eigene Leute bekommt."""
    def __init__(s, name, haut='#c98d62', hemd='#e3d5b5', hose='#4a3a32', poncho=None, haar='#17111a', lang=False, hut=None, krone=.30, bart=None, rock=None, tuch=None, stab=False, schlank=1., gross=1., streng=8):
        f = lambda c, **q: mat('m' + c + str(q.get('f2', '')), c, **q); s.w = leer(name); s.gross = gross; H = f(haut); HA = mat('mh' + haar, haar, schatten=False); HE = f(hemd); s.streng = streng; b = schlank
        s.rumpf = leer('mrumpf', s.w, (0, 0, .84)); drehform('mhemd', [(.02, -.10), (.165 * b, -.10), (.17 * b, .02), (.155 * b, .16), (.19 * b, .36), (.165 * b, .47), (.07, .545), (.02, .55)], HE, s.rumpf, flach=.74); drehform('mbinde', [(.158 * b, -.01), (.182 * b, -.01), (.176 * b, .065), (.150 * b, .065)], f('#8c2a2c'), s.rumpf, flach=.76, linie=.006); rohr('mhals', [(0, 0, .48), (0, -.01, .62)], .058, H, s.rumpf, ordnung=2, linie=.006)
        if poncho:
            o = drehform('mponcho', [(.02, .55), (.09, .56), (.20, .50), (.29, .34), (.34, .10), (.37, -.10), (.355, -.11), (.02, .0)], f(poncho[0], muster='z', f2=poncho[1], sk=1.3), s.rumpf, flach=.74, n=48)
        if rock: drehform('mrock', [(.02, .05), (.16, .05), (.22, -.15), (.30, -.55), (.35, -.82), (.33, -.83), (.02, -.6)], f(rock), s.rumpf, flach=.85)
        K = s.kopf = leer('mkopf', s.rumpf, (0, -.01, .80)); s.ab = A = (.185, .18, .225); kugel('mschaedel', A, H, K, n=36); HD = f('#b87a52'); [kugel('mohr', (.032, .028, .05), H, K, (x * .185, .02, -.01), linie=.006) for x in (-1, 1)]; kugel('mnase', (.030, .045, .042), H, K, (0, -.185, -.035), linie=.006)
        s.augen = [Auge(K, (x * .070, -.140, .032), .050, HD, dreh=x * 20, iris='#2b1a12') for x in (-1, 1)]; s.braue = []; BT = mat('mb' + (bart[1] if bart else haar), bart[1] if bart else haar, schatten=False)
        for x in (-1, 1): q = leer('mbraue', K, (x * .074, -.172, .098)); s.braue.append(q); rohr('mbr', [(-.048, .012, 0), (0, -.008, .008), (.048, .012, 0)], .013, BT, q, radien=[.6, 1.1, .6], linie=.003)
        s.mund = Mund(K, A, (0, -.115), [MAT['tinte'], MAT['zahn'], MAT['rachen'], MAT['zunge']], rand=.010)
        if bart and bart[0] == 'schnurr': [rohr('mbart', [(x * .004, -.196, -.070), (x * .055, -.196, -.072), (x * .105, -.160, -.110)], .020, BT, K, radien=[1, 1.1, .2], linie=.005) for x in (-1, 1)]
        if bart and bart[0] == 'voll':
            for i in range(9): w = (-64 + i * 16) * RAD; rohr('mvoll', [(math.sin(w) * .165, -math.cos(w) * .155, -.10), (math.sin(w) * .165, -math.cos(w) * .185, -.20), (math.sin(w) * .07, -math.cos(w) * .16, -.40 + .05 * abs(i - 4) * .5)], .040, BT, K, radien=[1, 1, .2], linie=.005)
            [rohr('mbart', [(x * .004, -.196, -.070), (x * .060, -.200, -.075), (x * .115, -.160, -.15)], .024, BT, K, radien=[1, 1.1, .2], linie=.005) for x in (-1, 1)]
        if tuch: kugel('mtuch', (.222, .205, .262), f(tuch), K, (0, .085, .020), n=32); drehform('mschal', [(.10, .56), (.20, .50), (.26, .34), (.25, .22), (.23, .22), (.10, .50)], f(tuch), s.rumpf, flach=.82)
        else:
            kugel('mhaar', (.200, .195, .235), HA, K, (0, .022, .018), von=14, n=32); kugel('mhaar2', (.190, .150, .20), HA, K, (0, .065, -.02), n=28)
            if lang:
                for i in range(11): w = (-4 + i * 18.8) * RAD; x, y = math.cos(w), math.sin(w); rohr('mstr', [(x * .17, y * .15 + .02, .10), (x * .205, y * .18 + .03, -.10), (x * .20, y * .17 + .03, -.34 - .05 * math.sin(i * 2.7))], .030, HA, K, radien=[1, .9, .1], linie=0)
                for x in (-.07, .035): rohr('mpony', [(x, -.150, .19), (x * 1.6, -.215, .07), (x * 1.5, -.200, -.05)], .012, HA, K, radien=[1, .9, .1], linie=0)
        s.hut = None
        if hut: s.hut = h = leer('mhut', K, (0, .015, .135), (-8, 0, 0)); hutform(h, f(hut[0]), f(hut[1]), krone)
        s.arm = [[rohr('marm', [(0, 0, 0)] * 3, .050, HE, s.w, radien=[1.15, 1., .9], aufl=8)] for _ in '12']; s.hand = [Hand(s.w, .062, H, -x) for x in (-1, 1)]; HO = f(hose); s.bein = [rohr('mbein', [(0, 0, 0)] * 3, .072, HO, s.w, radien=[1.15, 1, .8], aufl=8) for _ in '12']; s.fuss = [kugel('mfuss', (.062, .135, .048), f('#3a2a22'), s.w, linie=.008) for _ in '12']
        s.stab = None
        if stab: s.stab = leer('mstab', s.w); rohr('stabh', [(0, 0, 0), (.02, 0, .6), (-.01, 0, 1.2), (.05, 0, 1.62)], .024, mat('stabholz', '#5b3b26'), s.stab, radien=[.8, 1, 1, 1.3]); kugel('stabk', .050, mat('stabholz', ''), s.stab, (.06, 0, 1.64))
    def pose(s, ort=(0, 0), dreh=0., z=0., lehne=0., kopf=(0, 0, 0), auf=.35, blick=(0, 0), braue=None, brh=0., mund=(0, .06, 0, 0), hr=None, hl=None, fr=(.3, .5, None), fl=(.3, .5, None), dr=None, dl=None, beine=None, fuss=(0, 0), huep=0., huefte=.84, sitz=0., twist=0., hut=True, stab=None, kipp=0., roll=0., gross=None, rr=0., rl=0.):
        s.w.location = (*ort, z); s.w.rotation_euler = (kipp * RAD, roll * RAD, dreh * RAD); s.w.scale = (gross or s.gross,) * 3; hz = mix1(huefte, .56, sitz) + huep; s.rumpf.location = (0, 0, hz); s.rumpf.rotation_euler = (lehne * RAD, 0, twist * RAD); s.kopf.rotation_euler = [q * RAD for q in kopf]; braue = s.streng if braue is None else braue
        for a, x in zip(s.augen, (-1, 1)): a.setze(auf, *blick, schief=x * -4)
        for b, x in zip(s.braue, (-1, 1)): b.location.z = .098 + brh * .03; b.rotation_euler = (0, -x * braue * RAD, x * 18 * RAD)
        s.mund.setze(mund[0] * .15, mund[1], mund[2] * .035, mund[3] * .015)
        if s.hut: [setattr(q, 'hide_render', not hut) for q in s.hut.children_recursive]
        M = Matrix.Translation((0, 0, hz)) @ Euler((lehne * RAD, 0, twist * RAD)).to_matrix().to_4x4()
        for i, x in enumerate((-1, 1)):
            S = M @ V((x * .19, 0, .43)); h = (hr, hl)[i]; h = V(h) if h is not None else S + V((x * .07, -.06, -.50)); E = ik(S, h, .27, .27, (x * .8, .5, -.5)); rohr_setze(s.arm[i][0], (S, E + (E - (S + h) / 2) * .4, h)); d = (dr, dl)[i]; s.hand[i].richte(h, V(d).normalized() if d else (h - E).normalized(), (rr, rl)[i] * RAD); s.hand[i].pose(*(fr, fl)[i])
            B = M @ V((x * .095, 0, -.06)); F = V(beine[i]) if beine else V((x * .12, -.42 * sitz, 0)); q = F + V((0, .03, .08)); kn = ik(B, q, .40, .40, (x * (.1 + .25 * sitz), -1, .1 + .6 * sitz)); rohr_setze(s.bein[i], (B, kn + (kn - (B + q) / 2) * .4, q)); s.fuss[i].location = F + V((0, -.05, .045)); s.fuss[i].rotation_euler = (fuss[i] * RAD, 0, x * 10 * RAD)
        if s.stab: p = stab or ((-.42, -.16, 0), (0, 0)); s.stab.location = p[0]; s.stab.rotation_euler = (p[1][0] * RAD, p[1][1] * RAD, 0)
def mix1(a, b, u): return a + (b - a) * u
def hutform(h, ma, band, hoch=.30):
    o = drehform('mkrempe', [(.15, .02), (.30, -.01), (.40, .01), (.405, .025), (.30, .015), (.15, .045)], ma, h, n=48)
    for v in o.data.vertices: w = math.atan2(v.co.y, v.co.x); v.co.z += .05 * abs(math.cos(w)) * max(0, math.hypot(v.co.x, v.co.y) - .2) / .2
    drehform('mkrone', [(.190, .01), (.180, .09), (.145, hoch * .75), (.08, hoch), (.02, hoch)], ma, h); drehform('mband', [(.184, .03), (.197, .03), (.190, .075), (.178, .075)], band, h, linie=.004)
def totenkopf(name='totenkopf', g=1.):
    s = leer(name); i = leer('ti', s); i.scale = (g,) * 3; K = mat('knochen', '#ece2c4'); DK = mat('dunkel', '#0b0810', schatten=False); kugel('is', (.17, .18, .17), K, i, n=28); kugel('ij', (.105, .11, .085), K, i, (0, -.05, -.14), n=20); [kugel('ih', (.050, .03, .056), DK, i, (q * .068, -.158, .005), linie=0, n=14) for q in (-1, 1)]; kugel('in', (.018, .014, .030), DK, i, (0, -.180, -.060), linie=0, n=10); [rohr('iz', [(x, -.155, -.135), (x, -.150, -.185)], .004, DK, i, ordnung=2, linie=0) for x in (-.05, -.025, 0, .025, .05)]; return s
def buendel():
    """Der Knochensack als eigener Gegenstand (Boden = Ursprung)."""
    w = leer('buendel'); S = leer('bs', w, (0, 0, .46)); SA = mat('sack', '#7d6244'); KN = mat('knochen', '#ece2c4'); kugel('beutel', (.33, .29, .42), SA, S, (0, 0, -.06)); drehform('hals_s', [(.15, .26), (.07, .34), (.15, .43), (.11, .435), (.02, .39)], SA, S); drehform('strick', [(.07, .322), (.092, .33), (.092, .352), (.07, .36)], KN, S, linie=.004); quader('flicken', (.17, .02, .15), mat('flicken', '#4b3826'), S, (-.05, -.275, -.04), rot=(0, 12, 0), rund=.008, linie=.005)
    for a, b in (((.05, 0, .34), (.15, 0, .62)), ((.0, .05, .34), (-.05, .10, .68)), ((.08, -.03, .32), (.27, -.05, .50))): rohr('knochen1', [a, mix3(a, b, .5), b], .022, KN, S, linie=.007); [kugel('kn', .034, KN, S, V(b) + V(d), linie=.007, n=14) for d in ((-.024, 0, .01), (.026, 0, -.01))]
    return w
def muetze():
    """Ottos Cap als loser Gegenstand, gleiches Aussehen wie auf seinem Kopf."""
    w = leer('muetze'); c = leer('mc', w); CAP = mat('cap', '#191922', schatten=False); G = mat('gold', '#f5b81f'); kugel('kappe', (.338, .318, .30), CAP, c, von=10, n=40); drehform('band', [(.318, .045), (.332, .045), (.329, .09), (.314, .09)], CAP, c, flach=.94, linie=.006, n=40); kugel('knopf', (.03, .03, .018), G, c, (0, 0, .300), linie=.005); kugel('schirm', (.235, .26, .03), CAP, c, (0, -.35, .07), rot=(10, 0, 0)); kugel('schirmgold', (.240, .265, .012), G, c, (0, -.353, .056), rot=(10, 0, 0), linie=0); return w
def strohhut():
    w = leer('strohhut'); hutform(leer('sh', w), mat('m#c99a45', '#c99a45'), mat('m#6b1620', '#6b1620'), .24); return w
