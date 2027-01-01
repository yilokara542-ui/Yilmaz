"""Otto (Held, Gangster-Look), El Silbón, Lehrerin."""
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
    def __init__(s):
        s.w = leer('Silbon'); H = mat('shaut', '#8fa392'); P = mat('poncho', '#7a2030', muster='z', f2='#a8552e', sk=1.5); HU = mat('hut', '#a9793c'); DK = mat('dunkel', '#120d14', schatten=False); KN = mat('knochen', '#ece2c4'); SA = mat('sack', '#8a6a44'); HO = mat('shose', '#3a2f3d'); s.rest = []
        s.brust = leer('brust', s.w); z = [(.02, .30), (.10, .31), (.20, .25), (.27, .10), (.34, -.15), (.42, -.42), (.47, -.62), (.42, -.63), (.02, -.55)]; o = drehform('poncho', z, P, s.brust, flach=.78, n=48)
        for v in o.data.vertices:
            if v.co.z < -.35: w = math.atan2(v.co.y, v.co.x); v.co.z += (-.10 if int((w + 9) * 48 / 6.283) % 4 < 2 else .08) * min(1, (-.35 - v.co.z) / .2)
        s.unter = rohr('leib', [(0, 0, 0)] * 3, .17, HO, s.w, radien=[1, 1, 1.05], aufl=8); s.hals = rohr('shals', [(0, 0, 0)] * 3, .062, H, s.w, aufl=8)
        s.kopf = leer('skopf', s.w); K = s.kopf; s.ab = (.215, .205, .315); kugel('sschaedel', s.ab, H, K, n=40)
        for x in (-1, 1): kugel('hoehle', (.088, .05, .092), mat('hoehle', '#2a2230', schatten=False), K, (x * .092, -.158, .065), linie=0); kugel('wange', (.05, .03, .09), mat('shaut2', '#74887a'), K, (x * .145, -.135, -.085), linie=0)
        s.augen = [Auge(K, (x * .090, -.190, .068), .070, mat('slid', '#6c8072'), dreh=x * 5, flach=.55, iris='#e8860c', weiss='#ffe76a') for x in (-1, 1)]
        for n in ('augweiss#', ): pass
        s.braue = []
        for x in (-1, 1): b = leer('sbraue', K, (x * .094, -.205, .165), (0, 0, x * 16)); s.braue.append(b); rohr('sb', [(-.075, .012, 0), (0, -.016, .014), (.075, .012, 0)], .021, DK, b, radien=[.5, 1.1, .5], linie=.004)
        rohr('snase', [(0, -.17, .07), (0, -.30, .035), (0, -.335, -.055), (0, -.285, -.075)], .040, H, K, radien=[.6, .95, 1.05, .35], linie=.008, ordnung=3)
        for x in (-1, 1): rohr('bart', [(x * .012, -.222, -.072), (x * .07, -.235, -.062), (x * .125, -.20, -.095), (x * .155, -.185, -.155)], .0165, DK, K, radien=[1, 1.1, .8, .2], linie=.004)
        s.mund = Mund(K, s.ab, (0, -.140), [MAT['tinte'], mat('szahn', '#efe3b0', schatten=False), mat('srachen', '#2b0814', schatten=False), mat('szahn2', '#dccb92', schatten=False)], zack=1, K=20, rand=.012); s.lippe = drehform('lippe', [(.014, -.018), (.040, -.014), (.043, .012), (.016, .016)], mat('lippe', '#5f6f63'), K, (0, -.205, -.145), rot=(90, 0, 0), n=20, linie=.006)
        for i in range(11): w = (-28 + i * 23.6) * RAD; x, y = math.cos(w), math.sin(w); l = .42 + .1 * math.sin(i * 2.7); rohr('shaar', [(x * .18, y * .17 + .02, .16), (x * .245, y * .225 + .03, -.06), (x * .225, y * .21 + .03, .1 - l)], .040, DK, K, radien=[1, .9, .12], linie=.004)
        h = leer('hut', K, (0, .02, .175), (-10, 0, 0)); s.hut = h; o = drehform('krempe', [(.19, .03), (.38, -.005), (.53, .015), (.60, .065), (.61, .08), (.53, .045), (.38, .025), (.19, .06)], HU, h, n=48)
        for v in o.data.vertices: w = math.atan2(v.co.y, v.co.x); r = math.hypot(v.co.x, v.co.y); v.co.z += .055 * math.cos(2 * w) * (r / .6) ** 2
        drehform('krone', [(.235, .02), (.225, .10), (.19, .23), (.13, .285), (.02, .27)], HU, h); drehform('hutband', [(.225, .045), (.239, .045), (.233, .105), (.22, .105)], mat('hutband', '#7a1420'), h, linie=.005)
        s.arm, s.hand = [], []
        for x in (-1, 1): s.arm.append([rohr('sarm', [(0, 0, 0)] * 3, .046, H, s.w, radien=[1, .85, .75], aufl=10), rohr('saermel', [(0, 0, 0)] * 4, .088, HO, s.w, radien=[.9, 1.1, .95, 1.25], aufl=8)]); s.hand.append(Hand(s.w, .088, H, -x, lang=2.1, duenn=1., kralle=DK))
        s.bein = [rohr('sbein', [(0, 0, 0)] * 3, .062, HO, s.w, radien=[1.2, .9, .8], aufl=8) for _ in '12']; s.fuss = [kugel('sfuss', (.085, .19, .07), mat('stiefel', '#33241c'), s.w, linie=.011) for _ in '12']
        S = s.sack = leer('sack', s.brust, (.30, .34, -.02)); kugel('beutel', (.33, .27, .40), SA, S, (0, 0, -.12)); drehform('hals_s', [(.15, .2), (.07, .28), (.15, .37), (.11, .375), (.02, .33)], SA, S); drehform('strick', [(.07, .262), (.092, .27), (.092, .292), (.07, .3)], KN, S, linie=.004); quader('flicken', (.17, .02, .15), mat('flicken', '#5d4630'), S, (-.05, -.255, -.10), rot=(0, 12, 0), rund=.008, linie=.005)
        kugel('schaedelchen', (.085, .08, .08), KN, S, (-.12, .0, .38)); [kugel('sl', (.024, .012, .028), DK, S, (-.12 + x * .035, -.078, .385), linie=0, n=12) for x in (-1, 1)]; rohr('knochen1', [(.05, 0, .28), (.1, 0, .42), (.15, 0, .54)], .024, KN, S, linie=.007); [kugel('kn', .036, KN, S, p, linie=.007, n=14) for p in ((.13, 0, .55), (.18, 0, .53))]
    def pose(s, ort=(0, 1.75), z=0., huefte=1.25, lehne=52., hals=10., kopf=(0, 0, 0), dreh=0., auf=.7, blick=(0, 0), braue=12., brh=0., mund=(0, .12, -.4, 0), pfeif=0., hr=None, hl=None, fr=(.25, .6, None), fl=(.25, .6, None), dr=None, dl=None, rr=0., rl=0., gross=1., roll=0., kipp=0., beine=None, atmen=0., sack=True, fuss=(0, 0), twist=0.):
        s.w.location = (*ort, z); s.w.rotation_euler = (kipp * RAD, roll * RAD, dreh * RAD); s.w.scale = (gross,) * 3; R = Euler((lehne * RAD, 0, 0)).to_matrix(); hu = V((0, 0, huefte)); br = hu + R @ V((0, 0, .72)); s.brust.location = br; s.brust.rotation_euler = (lehne * .72 * RAD, 0, 0); s.brust.scale = (1 + atmen * .05,) * 3; M = Matrix.Translation(br) @ Euler((lehne * .72 * RAD, 0, 0)).to_matrix().to_4x4(); rohr_setze(s.unter, (hu - V((0, 0, .05)), hu + R @ V((0, .05, .35)), br)); s.sack.hide_render = not sack
        nh = M @ V((0, 0, .28)); R2 = Euler(((lehne * .72 + hals) * RAD, 0, 0)).to_matrix(); k = nh + R2 @ V((0, 0, .30)); rohr_setze(s.hals, (nh - V((0, 0, .03)), nh + R2 @ V((0, .05, .12)), k - V((0, -.04, .08)))); s.kopf.location = k; s.kopf.rotation_euler = (kopf[0] * RAD, kopf[1] * RAD, kopf[2] * RAD); s.kopfort = k
        for a, x in zip(s.augen, (-1, 1)): a.setze(auf, *blick, schief=-x * 10)
        for b, x in zip(s.braue, (-1, 1)): b.location.z = .165 + brh * .04; b.rotation_euler = (0, -x * braue * RAD, x * 16 * RAD)
        s.lippe.hide_render = pfeif < .5; s.mund.o.hide_render = pfeif >= .5; s.mund.setze(mund[0] * .20, mund[1], mund[2] * .07, mund[3] * .02); q = 1 + .18 * math.sin(pfeif * 40); s.lippe.scale = (q, q, 1)
        for i, x in enumerate((-1, 1)):
            S = M @ V((x * .24, -.02, .16)); h = (hr, hl)[i]; h = V(h) if h is not None else S + V((x * .18, -.12, -1.0)); E = ik(S, h, .56, .56, (x * .9, .25, -.35)); E = S + (E - S) * 1.1; rohr_setze(s.arm[i][0], (S, E, h)); S0 = M @ V((x * .08, 0, .17)); rohr_setze(s.arm[i][1], (S0, S + (E - S) * .12, S + (E - S) * .55, S + (E - S) * .95)); d = (dr, dl)[i]; d = V(d).normalized() if d else (h - E).normalized(); s.hand[i].richte(h, d, (rr, rl)[i] * RAD); f = (fr, fl)[i]; s.hand[i].pose(*f)
            B = hu + V((x * .11, 0, -.08)); F = V(beine[i]) if beine else V((x * .17, .0, .0)); q = F + V((0, .03, .08)); kn = ik(B, q, .60, .60, (x * .12, -1, .05)); rohr_setze(s.bein[i], (B, kn + (kn - (B + q) / 2) * .45, q)); s.fuss[i].location = F + V((0, -.07, .06)); s.fuss[i].rotation_euler = (fuss[i] * RAD, 0, x * 8 * RAD)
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
