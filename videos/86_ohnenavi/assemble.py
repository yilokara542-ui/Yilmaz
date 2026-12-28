#!/usr/bin/env python3
"""Video 86: Take an festen Satzgrenzen schneiden, Pausen ~0,1 s, Tempo 1,2 -> voiceover.mp3 + words.json"""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "../../audio/86_OhneNavi_N.mp3"); TEMPO = 1.2
CL = [(.07, 2.16, "Dein Vater kennt den Weg,|ohne Navi."), (2.44, 3.00, "Freu dich.", .12), (3.38, 4.33, "Ihr wollt nach Köln.", .12), (4.49, 5.73, "2 Stunden, sagt er."), (6.19, 7.47, "Das Navi sagt links.", .15), (7.70, 8.76, "Baba fährt rechts."), (9.05, 10.72, "Der Satellit|hat keine Ahnung."),
 (11.11, 12.53, "Mama will jemanden fragen.", .12), (12.86, 14.25, "Baba macht das Radio lauter."), (14.53, 15.68, "Er kennt eine Abkürzung.", .12), (15.89, 16.61, "Ein Feldweg."), (16.99, 19.17, "Der Bastard von Traktor|überholt euch.", .12), (19.53, 21.13, "Kreisverkehr,|Runde 9.", .15), (21.50, 22.31, "Die Kuh winkt."),
 (22.59, 23.87, "Die Tankanzeige blinkt.", .12), (24.18, 25.46, "Baba nennt das Deko."), (25.78, 26.71, "Du musst aufs Klo.", .12), (27.04, 29.58, "Nächste Raststätte:|900 Kilometer."), (29.94, 31.15, "Die Straße hört auf.", .15), (31.45, 32.12, "Baba nicht.", .15), (32.48, 33.78, "Ihr fahrt durch die Wüste.", .15), (34.14, 35.64, "Ein Kamel|schüttelt den Kopf."),
 (35.94, 37.10, "Baba liest die Sonne.", .12), (37.45, 38.18, "Es ist Nacht.", .25), (38.57, 39.74, "Ihr fahrt durch den Dschungel.", .15), (40.07, 41.26, "Ein Affe sitzt vorne."), (41.61, 42.59, "Das Meer kommt.", .12), (42.90, 44.06, "Baba kennt eine Brücke."), (44.40, 45.16, "Die gibt es nicht.", .2), (45.51, 46.86, "Ein Wal bringt euch rüber.", .15),
 (47.21, 48.90, "Am Südpol|steht ein Pinguin.", .12), (49.22, 50.73, "Der Wichser|lacht euch aus."), (51.08, 53.23, "Baba sagt:|Köln hat sich verändert.", .15), (53.55, 54.94, "Mama sagt kein Wort.", .12), (55.29, 56.95, "Gefährlicher|als der Eissturm."), (57.32, 58.36, "Das Auto hebt ab.", .12), (58.63, 59.82, "Ihr parkt auf dem Mond."), (60.17, 61.63, "Fast da, sagt Baba."),
 (61.96, 63.38, "Ein Alien hat ein Navi.", .15), (63.69, 64.59, "Baba fragt nicht.", .15), (64.95, 65.99, "3 Wochen später.", .2), (66.31, 66.68, "Köln.", .15), (67.05, 68.26, "Siehst du, sagt er.", .15), (68.58, 69.24, "Ohne Navi."), (69.60, 71.17, "Omas Geburtstag|war im Mai.", .25), (71.53, 72.80, "20 Jahre später.", .3), (73.14, 74.14, "Du sitzt am Steuer.", .12),
 (74.49, 76.02, "Dein Kind|holt das Navi raus.", .12), (76.35, 78.74, "Der Bastard von Navi|fliegt aus dem Fenster.", .15), (79.10, 80.07, "Du kennst den Weg.", .4)]
# v2 (Feedback „Papa -> Baba“): diese Sätze kommen aus der Nachaufnahme 86_OhneNavi_Baba.mp3
SRC2 = os.path.join(H, "../../audio/86_OhneNavi_Baba.mp3")
NEU = {"Baba fährt rechts.": (1.56, 2.85), "Baba macht das Radio lauter.": (3.22, 4.70), "Baba nennt das Deko.": (5.06, 6.29), "Baba nicht.": (8.08, 8.81), "Baba liest die Sonne.": (9.15, 10.42), "Baba kennt eine Brücke.": (10.78, 12.06),
       "Baba sagt:|Köln hat sich verändert.": (12.41, 14.67), "Fast da, sagt Baba.": (15.00, 16.37), "Baba fragt nicht.": (16.81, 17.80)}
benutzt = set()
f, W, lab, t = [], [], "", 0
for i, c in enumerate(CL):
    a, b, tx = c[:3]; gp = c[3] if len(c) > 3 else (.1 if i else 0)
    if gp: f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gp}[g{i}]"); lab += f"[g{i}]"; t += gp
    q_ = 0
    if tx in NEU: (a, b), q_ = NEU[tx], 1; benutzt.add(tx)
    a = max(0, a - .03); b += .05; d = (b - a) / TEMPO
    f.append(f"[{q_}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{'volume=1.2dB,' if q_ else ''}aformat=sample_rates=44100:channel_layouts=mono,atempo={TEMPO}[s{i}]"); lab += f"[s{i}]"
    ph = tx.split("|"); n = sum(map(len, ph)); x = t
    for p in ph: e = x + d * len(p) / n; W.append(dict(t=p, s=round(x, 3), e=round(e, 3), i=i)); x = e
    t += d
f.append(f"{lab}concat=n={lab.count('[')}:v=0:a=1[o]")
assert benutzt == set(NEU), set(NEU) - benutzt
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-i", SRC2, "-filter_complex", ";".join(f), "-map", "[o]", "-b:a", "192k", os.path.join(H, "assets/voiceover.mp3")], check=True)
json.dump(W, open(os.path.join(H, "assets/words.json"), "w"), ensure_ascii=False, indent=0); print(len(W), round(t, 2))
