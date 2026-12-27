#!/usr/bin/env python3
"""Video 84: Take an festen Satzgrenzen schneiden, Pausen ~0,1 s, Tempo 1,2 -> voiceover.mp3 + words.json"""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "../../audio/84_4Uhr_N.mp3"); TEMPO = 1.2
CL = [(.12, 1.96, "Du kommst erst um 4 Uhr|nach Hause?"), (2.18, 2.84, "Freu dich."), (3.08, 4.23, "Alle Lichter sind aus.", .12), (4.59, 5.59, "Romantisch."), (5.98, 7.47, "Du schleichst die Treppe hoch.", .12),
 (7.75, 9.26, "Stufe 1 knarzt.", .12), (9.59, 10.94, "Stufe 2 knarzt."), (11.27, 12.70, "Stufe 3 schreit.", .15), (13.04, 14.73, "Der Schlüssel findet|das Loch nicht.", .25), (14.91, 15.77, "Der ist schüchtern."), (16.16, 17.29, "Die Tür quietscht.", .12), (17.64, 18.59, "Sie singt für dich."),
 (18.97, 19.87, "Der Hund bellt.", .12), (20.19, 21.94, "Der kleine Bastard|kündigt dich an."), (22.33, 23.92, "Du trittst auf|einen Spielstein.", .12), (24.26, 25.53, "Gratis Fußmassage.", .2), (25.90, 26.86, "Das Licht geht an.", .4), (27.25, 28.69, "Dein großer Auftritt.", .15),
 (29.03, 30.46, "Mama sitzt auf dem Sofa.", .15), (30.81, 31.95, "Seit 11 Uhr."), (32.33, 33.96, "So treue Fans|hat nicht jeder."), (34.35, 36.09, "40 verpasste Anrufe.", .12), (36.42, 37.64, "Sie vermisst deine Stimme."), (38.00, 39.52, "Sie sagt deinen vollen Namen.", .12), (39.83, 40.74, "Ganz feierlich."),
 (41.10, 42.01, "Papa kommt dazu.", .15), (42.37, 43.32, "In Unterhose."), (43.67, 44.79, "Extra schick gemacht."), (45.16, 46.35, "Sein Hausschuh fliegt.", .12), (46.69, 47.47, "Lieferservice."), (47.83, 49.72, "Dein großer Bruder|filmt alles.", .12), (50.06, 51.46, "Der Wichser|macht dich berühmt."),
 (51.83, 53.00, "Mama riecht an dir.", .12), (53.37, 54.66, "Duftnote Döner."), (55.01, 56.37, "Du sagst,|du warst bei Kevin.", .12), (56.71, 58.22, "Kevins Mutter|ist am Telefon.", .2), (58.58, 59.50, "Gruppenanruf."), (59.84, 60.80, "Dein Handy ist weg.", .12), (61.15, 62.21, "Es braucht Schlaf."),
 (62.54, 63.95, "4 Wochen Hausarrest.", .12), (64.32, 65.62, "Urlaub mit Vollpension."), (65.98, 66.94, "Endlich Bett.", .15), (67.30, 67.94, "6 Uhr.", .5), (68.31, 69.56, "Mama saugt Staub."), (69.70, 70.70, "Neben deinem Kopf.", .08), (71.04, 72.52, "Dein persönlicher Weckdienst.", .12),
 (72.87, 73.91, "Eine Woche später.", .4), (74.24, 75.26, "4 Uhr nachts."), (75.61, 76.24, "Es klingelt.", .3), (76.61, 77.71, "Papa steht vor der Tür.", .4), (78.07, 79.91, "Der Bastard hat seinen|Schlüssel vergessen.", .2)]
f, W, lab, t = [], [], "", 0
for i, c in enumerate(CL):
    a, b, tx = c[:3]; gp = c[3] if len(c) > 3 else (.1 if i else 0)
    if gp: f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gp}[g{i}]"); lab += f"[g{i}]"; t += gp
    a = max(0, a - .03); b += .05; d = (b - a) / TEMPO
    f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,atempo={TEMPO}[s{i}]"); lab += f"[s{i}]"
    ph = tx.split("|"); n = sum(map(len, ph)); x = t
    for p in ph: e = x + d * len(p) / n; W.append(dict(t=p, s=round(x, 3), e=round(e, 3), i=i)); x = e
    t += d
f.append(f"{lab}concat=n={lab.count('[')}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-filter_complex", ";".join(f), "-map", "[o]", "-b:a", "192k", os.path.join(H, "assets/voiceover.mp3")], check=True)
json.dump(W, open(os.path.join(H, "assets/words.json"), "w"), ensure_ascii=False, indent=0); print(len(W), round(t, 2))
