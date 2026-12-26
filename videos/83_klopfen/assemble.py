#!/usr/bin/env python3
"""Video 83 v3 (ohne Füllwörter): Take N3 an festen Satzgrenzen schneiden, Pausen ~0,1 s, Tempo 1,2 -> voiceover.mp3 + words.json"""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, "../../audio/"); TEMPO = 1.25
# (Quelle, Start, Ende, Text mit | = Untertitel-Umbruch, Pause davor)
N, D, O = 0, 1, 2   # O = erster Take (N): Wunschsatz des Users, „Und“ exakt weggeschnitten
CL = [(N, .09, 2.55, "Dein Nachbar klopft nachts um drei|gegen die Wand?", 0), (N, 2.77, 3.48, "Freu dich.", .1), (N, 3.69, 4.78, "Der klatscht mit.", .1), (N, 4.90, 6.39, "Der Bastard hat Rhythmus.", .12),
 (N, 6.82, 8.10, "Dem gefällt deine Musik.", .12), (N, 8.38, 9.41, "Er hört sie nur schlecht.", .1), (N, 9.57, 10.22, "Mach lauter.", .1), (N, 10.52, 11.12, "40.", .1), (N, 11.29, 11.95, "60.", .1), (N, 12.21, 12.87, "80.", .1),
 (N, 13.38, 14.90, "Oma klopft von unten.", .15), (N, 15.18, 16.08, "Mit dem Besen.", .08), (N, 16.38, 17.27, "Die macht den Bass.", .1), (N, 17.69, 19.27, "Der Hund von nebenan jault.", .12), (D, None, None, "Der singt Background.", .1),
 (N, 19.57, 21.43, "Das Baby von oben weint.", .12), (N, 21.63, 22.54, "Vor Rührung.", .15), (N, 22.93, 23.58, "Glückwunsch,", .15), (N, 23.78, 24.73, "ihr seid eine Band.", .08), (N, 25.14, 25.83, "Es klingelt.", .3),
 (N, 26.17, 27.61, "Dein Nachbar steht vor der Tür.", .25), (N, 27.88, 29.12, "Im Schlafanzug.", .1), (N, 29.15, 31.65, "Keine Zeit zum Umziehen,|so sehr freut er sich.", .08), (N, 32.01, 33.19, "Er schreit irgendwas.", .1),
 (N, 33.47, 35.39, "Du hörst nichts,|die Musik ist zu laut.", .15), (N, 35.71, 37.08, "Bestimmt ein Liedwunsch.", .1), (N, 37.27, 38.11, "Dreh auf 100.", .1), (N, 38.50, 39.53, "Guck aus dem Fenster.", .25), (N, 39.87, 41.96, "Das ganze Haus gegenüber ist wach.", .1),
 (N, 42.24, 43.87, "24 Fenster.", .1), (N, 44.15, 45.08, "Alle winken dir.", .1), (N, 45.32, 46.18, "Mit der Faust.", .1), (N, 46.49, 48.35, "So nette Bastarde|hat nicht jeder.", .1), (N, 48.74, 50.06, "Eier fliegen ans Fenster.", .15), (N, 50.36, 51.43, "Das Catering ist da.", .12),
 (N, 51.77, 52.79, "Der Vermieter ruft an.", .15), (N, 53.07, 54.11, "14 Mal.", .1), (N, 54.42, 55.25, "Der will dich buchen.", .1), (N, 55.61, 57.50, "Der Hausmeister|dreht dir den Strom ab.", .15), (N, 57.80, 58.98, "Er will es unplugged.", .15), (N, 59.22, 60.89, "Pech.|Deine Box hat Akku.", .12),
 (O, 46.735, 48.126, "Dann kommt sogar die Polizei.", .15), (N, 62.62, 64.52, "Die bringen ihr eigenes|Discolicht mit.", .1), (N, 64.83, 66.29, "Zwei Mann in Uniform.", .1), (N, 66.60, 67.71, "Die machen bei dir die Tür.", .1), (N, 68.06, 69.24, "Deine Box nehmen sie mit.", .12), (N, 69.47, 70.84, "Die wollen zu Hause weiterhören.", .1),
 (N, 71.21, 72.20, "Du kriegst einen Zettel.", .12), (N, 72.52, 73.72, "500 Euro.", .1), (N, 73.98, 74.68, "Deine Gage.", .12), (N, 75.04, 75.52, "Stille.", .5), (N, 75.88, 76.94, "7 Uhr morgens.", .6), (N, 77.27, 78.00, "Du schläfst ein.", .12), (N, 78.39, 79.38, "Er klopft wieder.", .45), (N, 79.73, 81.56, "Der Wichser will eine Zugabe.", .25)]
CL[14] = (D, 2.09, 3.27, *CL[14][3:])
f, W, lab, t = [], [], "", 0
for i, (src, a, b, tx, gp) in enumerate(CL):
    if gp: f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gp}[g{i}]"); lab += f"[g{i}]"; t += gp
    a = max(0, a - .03); b += .05; tp = 1.12 if src == O else TEMPO; d = (b - a) / tp
    f.append(f"[{src}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,atempo={tp}[s{i}]"); lab += f"[s{i}]"
    ph = tx.split("|"); n = sum(map(len, ph)); x = t
    for p in ph: e = x + d * len(p) / n; W.append(dict(t=p, s=round(x, 3), e=round(e, 3), i=i)); x = e
    t += d
f.append(f"{lab}concat=n={lab.count('[')}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", A + "83_Klopfen_N3.mp3", "-i", A + "83_Klopfen_N4.mp3", "-i", A + "83_Klopfen_N.mp3", "-filter_complex", ";".join(f), "-map", "[o]", "-b:a", "192k", os.path.join(H, "assets/voiceover.mp3")], check=True)
json.dump(W, open(os.path.join(H, "assets/words.json"), "w"), ensure_ascii=False, indent=0); print(len(W), round(t, 2))
