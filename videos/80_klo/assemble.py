#!/usr/bin/env python3
"""Video 80 „Nur kurz aufs Klo“: setzt die Dialog-Tonspur aus 4 Stimmen zusammen.
Quelle: Roh-Takes je Stimme (eine Aufnahme pro Figur, Sätze durch Pausen getrennt) in SRC.
Ergebnis: assets/voiceover.mp3 + assets/words.json (Satz-Ebene, mit Sprecher) – Aufruf: python3 assemble.py <SRC-Ordner>"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1]
# Clips: (Sprecher, Datei-Start, Datei-Ende, [(Satz, Start, Ende) in Datei-Zeit])
CL = {
 "N1": ("N", 0.00, 4.30, [("Du gehst nur kurz aufs Klo.", .15, 1.88), ("Mit Handy.", 2.08, 2.88), ("Was soll schon passieren?", 3.04, 4.30)]),
 "N2": ("N", 4.60, 8.70, [("Aus zwei Minuten werden vierzig.", 4.83, 6.64), ("Und deine Beine schlafen längst.", 7.04, 8.64)]),
 "K1": ("K", 0.08, 2.80, [("Ey! Bist du da drin eingezogen oder was?!", .16, 2.80)]),
 "D1": ("D", 0.00, 1.10, [("Gleich!", .08, 1.05)]),
 "N3": ("N", 8.95, 11.15, [("Sagst du.", 9.09, 9.68), ("Und scrollst weiter.", 10.08, 11.15)]),
 "L1": ("L", 0.00, 2.68, [("Ich muss nur kurz mein Make-up machen.", .08, 1.76), ("Zwei Minuten!", 1.92, 2.68)]),
 "K2": ("K", 3.98, 6.66, [("Zwei Minuten?", 4.10, 5.10), ("Das hat der auch gesagt!", 5.30, 6.66)]),
 "N4": ("N", 11.45, 14.97, [("Draußen wird die Schlange länger.", 11.50, 13.12), ("Sogar die Katze stellt sich an.", 13.44, 14.96)]),
 "N5": ("N", 15.27, 18.35, [("Okay. Jetzt aber wirklich.", 15.36, 17.20), ("Du stehst auf.", 17.52, 18.35)]),
 "N6": ("N", 18.58, 21.15, [("Problem: Deine Beine sind Pudding.", 18.64, 21.15)]),
 "N7": ("N", 21.40, 25.62, [("Das Handy fliegt.", 21.57, 22.68), ("In Zeitlupe.", 22.88, 23.96), ("Direkt ins Klo.", 24.16, 25.62)]),
 "D2": ("D", 1.33, 2.72, [("Nein, nein, nein, nein!", 1.40, 2.72)]),
 "N8": ("N", 25.86, 29.28, [("Du greifst rein.", 25.92, 27.04), ("Und drückst dabei mit dem Ellbogen die Spülung.", 27.12, 29.28)]),
 "K3": ("K", 7.80, 8.66, [("Endlich!", 7.86, 8.62)]),
 "N9": ("N", 29.55, 32.75, [("Die Tür geht auf.", 29.60, 30.80), ("Und du fällst direkt auf die Fliesen.", 30.88, 32.75)]),
 "N10": ("N", 33.00, 36.66, [("Alle drei steigen über dich drüber.", 33.24, 35.20), ("Und knallen die Tür zu.", 35.32, 36.66)]),
 "L2": ("L", 3.05, 4.10, [("Sorry, Schatz!", 3.10, 4.10)]),
 "N11": ("N", 36.88, 38.69, [("Vierzig Minuten später.", 37.04, 38.60)]),
 "D3": ("D", 3.92, 7.31, [("Ey! Seid ihr da drin eingezogen oder was?!", 3.96, 7.31)]),
}
# Reihenfolge + Pause VOR dem Clip (Platz für Geräusche/Gags, kurze Stille vor Pointen)
ORDER = [("N1", 0), ("N2", .35), ("K1", 1.0), ("D1", .3), ("N3", .25), ("L1", .9), ("K2", .25), ("N4", .4), ("N5", 1.0),
         ("N6", .45), ("N7", .7), ("D2", .8), ("N8", .35), ("K3", 1.3), ("N9", .45), ("N10", .4), ("L2", .1), ("N11", 1.1), ("D3", .7)]
FILE = {"N": "N.mp3", "K": "K.mp3", "L": "L.mp3", "D": "D.mp3"}
GAIN = {"N": 1.0, "K": 1.0, "L": 1.05, "D": 1.0}
t = 0.0; words = []; parts = []; inputs = []
for k, (cid, gap) in enumerate(ORDER):
    spk, a, b, sents = CL[cid]
    t += gap
    if gap > 0:
        parts.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gap:.3f}[g{k}]")
    inputs += ["-i", os.path.join(SRC, FILE[spk])]
    ii = len(inputs) // 2 - 1
    parts.append(f"[{ii}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono,volume={GAIN[spk]},afade=t=in:d=0.015,afade=t=out:st={b - a - .03:.3f}:d=0.03[c{k}]")
    for txt, s, e in sents:
        words.append({"t": txt, "s": round(t + s - a, 3), "e": round(t + e - a, 3), "spk": spk, "clip": cid})
    t += b - a
labels = "".join((f"[g{k}]" if g > 0 else "") + f"[c{k}]" for k, (c, g) in enumerate(ORDER))
n = sum(2 if g > 0 else 1 for c, g in ORDER)
parts.append(f"{labels}concat=n={n}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(parts), "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k",
                os.path.join(HERE, "assets/voiceover.mp3")], check=True)
json.dump(words, open(os.path.join(HERE, "assets/words.json"), "w"), ensure_ascii=False, indent=0)
open(os.path.join(HERE, "script.txt"), "w").write("\n".join(f'{w["spk"]}: {w["t"]}' for w in words) + "\n")
print(f"Länge Sprache: {t:.2f} s, Sätze: {len(words)}")
