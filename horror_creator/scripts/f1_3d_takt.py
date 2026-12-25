"""Sprechtakt Folge 1: legt jeden Satz mit echter Pause auf seine Einstellung und rechnet aus, wie lang jede Einstellung stehen muss.
Regel [FB 25.12.]: zwischen zwei Sätzen nie unter 0,40 s, an Sinnabschnitten 0,55–0,75 s.  python3 scripts/f1_3d_takt.py zeigt den Plan."""
import json
import os

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "k3d_f1", "saetze5.json")
SATZ = json.load(open(D, encoding="utf-8"))
# (Name, Quelle, erstes Bild, Bilder); Quelle 0 = f1_3d, 1 = Testsequenz
ROH = [("roulette", "roulette", 1, 237), ("a_uhr", 0, 1, 75), ("s_dorf", 1, 1, 60), ("s_gesicht", 1, 1, 66), ("b_netze", 0, 1, 68), ("c_fenster", 0, 1, 70), ("c_tasse", 0, 1, 45), ("c_wanduhr", 0, 1, 72),
       ("d_kiste", 0, 1, 136), ("e_sanduhr", 0, 1, 95), ("e_nah", 0, 1, 52), ("f_arm", 0, 1, 50), ("f_faden", 0, 1, 92), ("s_dach", 1, 1, 54), ("s_maske", 1, 1, 45), ("i_laden", 0, 1, 88), ("j_weben", 0, 1, 66), ("s_beide", 1, 1, 68),
       ("k_sprung", 0, 1, 40), ("k_dreht", 0, 1, 42), ("u_sand", 0, 1, 42), ("v_netze", 0, 1, 52), ("v_beine", 0, 1, 46), ("v_faden", 0, 1, 42), ("l_frei", 0, 1, 66), ("m_uhr", 0, 1, 60), ("m_nah", 0, 1, 105),
       ("n_leer", 0, 1, 40), ("n_zurueck", 0, 1, 98), ("o_jagd", 0, 1, 60), ("p_zug", 0, 1, 64), ("p_turm", 0, 56, 79), ("q_tor_a", "q_tor", 9, 67), ("q_nah", 0, 1, 48), ("q_tor_b", "q_tor", 84, 52),
       ("r_riss_a", "r_riss", 1, 62), ("r_held", 0, 1, 50), ("m_seit", 0, 1, 42), ("r_riss_b", "r_riss", 63, 50), ("s_auf", 0, 1, 80), ("t_held", 0, 1, 56), ("t_null", 0, 1, 214), ("karte", "karte", 1, 118)]
# Satznummer -> (Einstellung, frühester Beginn in s ab Einstellung, Pause davor).  Zahl statt Name: feste Zeit im unveränderten Roulette.  ("t_null", "b122") = Bildnummer
PLAN = [(0, None, .12, 0), (1, None, 1.98, 0), (2, None, 4.55, 0), (3, None, 6.05, 0), (4, "a_uhr", .10, .5), (5, "a_uhr", .1, .45), (6, "s_dorf", -.30, .5), (7, "s_gesicht", .25, .5), (8, "b_netze", .10, .55), (9, "b_netze", .1, .35),
        (10, "c_fenster", .35, .6), (11, "c_tasse", .15, .5), (12, "c_wanduhr", .15, .5), (13, "d_kiste", .20, .6), (14, "d_kiste", .1, .45), (15, "d_kiste", "b117", .42), (16, "e_sanduhr", .30, .5), (17, "e_nah", .10, .5),
        (18, "f_arm", .10, .6), (19, "f_faden", .35, .5), (20, "f_faden", .1, .45), (21, "s_dach", .10, .5), (22, "s_maske", .05, .42), (23, "i_laden", .10, .55), (24, "j_weben", .15, .5), (25, "s_beide", .15, .5), (26, "k_sprung", .10, .5), (27, "k_dreht", .05, .45),
        (28, "v_netze", .20, .6), (29, "v_beine", .20, .55), (30, "v_faden", .20, .55), (31, "l_frei", .15, .55), (32, "m_uhr", -.40, .5), (33, "m_uhr", .1, .45), (34, "m_nah", "b21", .42), (35, "m_nah", "b51", .3), (36, "m_nah", "b81", .3),
        (37, "n_leer", .10, .5), (38, "n_zurueck", .20, .5), (39, "o_jagd", -.10, .5), (40, "p_zug", .20, .45), (41, "p_zug", "b46", .42), (42, "p_turm", .15, .5), (43, "q_tor_a", .40, .5), (44, "q_nah", .15, .5), (45, "q_tor_b", .15, .5),
        (46, "r_riss_a", .15, .6), (47, "r_held", .10, .5), (48, "m_seit", .10, .5), (49, "r_riss_b", .05, .5), (50, "s_auf", .60, .6), (51, "t_held", .20, .5), (52, "t_null", .05, .45), (53, "t_null", "b113", .3), (54, "t_null", "b157", .42), (55, "karte", .40, .6)]
UEBER = .45          # so weit darf ein Satz über den Schnitt laufen
MIND = {"n_zurueck": 114}   # hier darf das Bild stehen, damit die Jagd danach Luft hat
MAX = 1.5           # stärker wird keine Einstellung gedehnt
# nie dehnen: Kamerafahrten (dünne Fäden reißen in Zwischenbildern), schnelle Bewegungen, taktgenaue Szenen
STARR = {"roulette", "karte", "k_sprung", "s_beide", "t_null", "m_nah", "s_dorf", "s_gesicht", "b_netze", "s_dach", "s_maske", "v_netze", "v_faden", "l_frei", "o_jagd", "f_arm"}


BEW = json.load(open(os.path.join(os.path.dirname(D), "bewegung.json"), encoding="utf-8"))      # Bewegungsstärke zwischen je zwei Bildern


def zusatz(n, mehr):
    """Zwischen welchen Bildern (0 = nach dem ersten) ein Zwischenbild steht: nur in den ruhigsten Momenten, möglichst nie zwei nebeneinander"""
    if mehr <= 0:
        return []
    v = BEW[n]; r = sorted(range(len(v)), key=lambda k: v[k]); w = set()
    for eng in (False, True):
        for k in r:
            if len(w) < mehr and k not in w and (eng or (k - 1 not in w and k + 1 not in w)):
                w.add(k)
    assert len(w) == mehr, n
    return sorted(w)


def lage(n, k, mehr):
    """Rohbild k (0 = erstes) -> Bild im Film ab Beginn der Einstellung"""
    return k + sum(1 for z in zusatz(n, mehr) if z < k)


def takt():
    """-> [(Name, Quelle, ab, Rohbilder, Bilder im Film)], [(Satz, Beginn)]"""
    kommt = {}
    for p in PLAN:
        kommt.setdefault(p[1], []).append(p)
    lang = {n: max(a, MIND.get(n, 0)) for n, _, _, a in ROH}
    for _ in range(4000):                                     # Einstellung verlängern, bis alle Sätze mit Pause hineinpassen
        t, start = 0, {}
        for n, *_ in ROH:
            start[n] = t; t += lang[n]
        z, ende, fertig = [], -9, True
        for i, clip, ab, pause in PLAN:
            if clip is None:
                b = ab
            else:
                roh = next(r for r in ROH if r[0] == clip)
                soll = start[clip] / 30 + (lage(clip, int(ab[1:]) - roh[2], lang[clip] - roh[3]) / 30 if isinstance(ab, str) else ab); b = max(soll, ende + pause)
            ende = b + SATZ[i]["end"] - SATZ[i]["start"]; z.append((i, b))
            if clip and clip != "karte":
                zuviel = ende - ((start[clip] + lang[clip]) / 30 + (UEBER if kommt[clip][-1][0] == i else 9))
                if zuviel > .01 and clip not in STARR:
                    lang[clip] += max(1, int(zuviel * 30)); fertig = False; break
                if not isinstance(ab, str) and b - soll > .30 and kommt[clip][0][0] == i:      # Satz käme zu spät ins Bild: vorige Einstellung länger
                    v = [r[0] for r in ROH]; v = v[v.index(clip) - 1]
                    if v not in STARR:
                        lang[v] += 2; fertig = False; break
                if isinstance(ab, str) and b - soll > .05:
                    lang[clip if clip not in STARR else [r[0] for r in ROH][[r[0] for r in ROH].index(clip) - 1]] += 2; fertig = False; break
        if fertig:
            break
    return [(n, q, a, c, lang[n]) for n, q, a, c in ROH], z


if __name__ == "__main__":
    C, Z = takt(); t = 0
    for n, _, _, a, b in C:
        print(f"{t / 30:6.2f} {n:10s} {a:3d} -> {b:3d}  x{b / a:.2f}{'  ZU VIEL' if b / a > MAX else ''}"); t += b
    print("Länge", t / 30); e = None
    for i, b in Z:
        print(f"{b:6.2f} Pause {b - e if e else 0:.2f}  {SATZ[i]['text']}"); e = b + SATZ[i]["end"] - SATZ[i]["start"]
