#!/usr/bin/env python3
"""Video 83: Erzähler-Take an Sprechpausen schneiden, Pausen kürzen, Tempo leicht anheben -> voiceover.mp3 + words.json"""
import json, os, re, subprocess
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "../../audio/83_Klopfen_N.mp3"); TEMPO = 1.12
out = subprocess.run(["ffmpeg", "-i", SRC, "-af", "silencedetect=n=-36dB:d=0.13", "-f", "null", "-"], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]; se = [0.0] + [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
seg = list(zip(se, ss))
TX = ["Wenn dein Nachbar nachts um drei|gegen die Wand klopft,|dann freu dich.", "Der klatscht mit.", "Der Bastard hat sogar Rhythmus.", "Dem gefällt deine Musik.",
 "Er hört sie nur nicht gut genug.", "Also mach lauter.", "40.", "60.", "80.", "Jetzt klopft auch noch|die Oma von unten.", "Mit dem Besen.", "Die macht den Bass.",
 "Ihr seid jetzt offiziell eine Band.", "Oh,", "es klingelt.", "Dein Nachbar steht vor der Tür.", "Im Schlafanzug.", "Der wollte so schnell zu dir,|der hat sich nicht mal umgezogen.",
 "Jetzt schreit er irgendwas.", "Du hörst ihn nicht,|die Musik ist zu laut.", "Aber er wünscht sich|bestimmt ein Lied.", "Also dreh auf 100.", "Guck mal aus dem Fenster.",
 "Das ganze Haus gegenüber ist wach.", "24 Fenster.", "Und alle winken dir.", "Mit der Faust.", "So nette Bastarde|hat nicht jeder.", "Und dann kommt sogar die Polizei.",
 "Die bringen ihr eigenes|Discolicht mit.", "Zwei Mann in Uniform.", "Die machen bei dir die Tür.", "Und deine Box|nehmen sie auch mit.", "Die wollen zu Hause weiterhören.",
 "Dafür kriegst du einen Zettel.", "Da stehen 500 Euro drauf.", "Das ist deine Gage.", "Dann ist es still.", "7 Uhr morgens.", "Du schläfst", "endlich ein.", "Und hör mal.",
 "Er klopft schon wieder.", "Der Wichser will eine Zugabe."]
TX[35] = "Da steht 500 Euro drauf."
GAP = {9: .22, 13: .3, 14: .08, 15: .3, 22: .3, 28: .3, 37: .55, 38: .75, 39: .25, 40: .06, 41: .7, 42: .3, 43: .3}   # Pause VOR Satz i
# v2 (Feedback): Satz 27 neu eingesprochen mit „Bastarde“ -> Quelle N2, eigene Grenzen
SRC2 = os.path.join(H, "../../audio/83_Klopfen_N2.mp3"); NEW = {27: (2.61, 4.54)}
assert len(seg) == len(TX), (len(seg), len(TX))
f = []; t = 0; W = []; lab = ""
for i, (a, b) in enumerate(seg):
    if i:
        gp = GAP.get(i, .15); f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gp}[g{i}]"); lab += f"[g{i}]"; t += gp
    if i == 0: a = .0
    a, b = NEW.get(i, (a, b)); src = 1 if i in NEW else 0
    a2, b2 = max(0, a - .03), b + .05; d = (b2 - a2) / TEMPO
    f.append(f"[{src}:a]atrim={a2}:{b2},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,atempo={TEMPO}[s{i}]"); lab += f"[s{i}]"
    ph = TX[i].split("|"); n = sum(len(p) for p in ph); x = t
    for p in ph:
        e = x + d * len(p) / n; W.append(dict(t=p, s=round(x, 3), e=round(e, 3), i=i)); x = e
    t += d
f.append(f"{lab}concat=n={len(seg) * 2 - 1}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-i", SRC2, "-filter_complex", ";".join(f), "-map", "[o]", "-b:a", "192k", os.path.join(H, "assets/voiceover.mp3")], check=True)
json.dump(W, open(os.path.join(H, "assets/words.json"), "w"), ensure_ascii=False, indent=0); print(len(W), round(t, 2))
