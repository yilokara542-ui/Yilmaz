#!/usr/bin/env python3
"""Video 81 „Er drängelt vor“: setzt die Dialog-Tonspur aus 4 Stimmen zusammen.
Quelle: Roh-Takes je Stimme (eine Aufnahme pro Figur, Sätze durch Pausen getrennt) in SRC.
Ergebnis: assets/voiceover.mp3 + assets/words.json (Satz-Ebene, mit Sprecher) – Aufruf: python3 assemble.py <SRC-Ordner>"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1]
# Clips: (Sprecher, Datei-Start, Datei-Ende, [(Satz, Start, Ende) in Datei-Zeit])
CL = {
 "N1": ("N", 0.00, 5.15, [("Du stehst an der Kasse.", .08, 1.36), ("Mit einer Milch.", 1.60, 2.45), ("Und dann drängelt sich so ein Bastard vor.", 2.72, 5.12)], "N2.mp3"),
 "K1": ("K", 0.08, 1.98, [("Sorry, Bro.", .16, .95), ("Ich hab's eilig!", 1.06, 1.95)]),
 "N2": ("N", 4.80, 8.05, [("Er hat's eilig.", 4.94, 5.95), ("Mit zweihundert Teilen im Wagen.", 6.06, 8.00)]),
 "N3": ("N", 8.25, 10.90, [("Hinter dir stehen inzwischen fünfzehn Leute.", 8.39, 10.85)]),
 "K2": ("K", 2.92, 5.28, [("Ach, warte!", 2.95, 3.92), ("Ich hab die Eier vergessen!", 4.00, 5.26)]),
 "N4": ("N", 6.25, 10.25, [("Und weg ist der Wichser.", 6.32, 7.90), ("Alle warten.", 8.05, 8.90), ("Auf seine Eier.", 9.05, 10.20)], "N2.mp3"),
 "M1": ("M", 0.08, 1.70, [("Ich mach Kasse zwei auf!", .16, 1.68)]),
 "N5": ("N", 14.80, 18.00, [("Kasse zwei geht auf.", 14.95, 16.32), ("Alle rennen los.", 16.44, 17.30), ("Du auch.", 17.45, 17.98)]),
 "N6": ("N", 18.20, 19.98, [("Du bist Erster.", 18.30, 19.28), ("Endlich.", 19.44, 19.95)]),
 "K3": ("K", 5.78, 8.00, [("Bro! Ich war vor dir!", 5.85, 7.98)]),
 "N7": ("N", 20.25, 22.78, [("Er ist schon wieder vor dir.", 20.39, 21.85), ("Mit Eiern.", 21.98, 22.75)]),
 "M2": ("M", 3.20, 5.80, [("Kevin?!", 3.25, 3.85), ("Drängelst du dich schon wieder vor?!", 4.15, 5.78)]),
 "K4": ("K", 9.02, 9.68, [("Mama?!", 9.06, 9.66)]),
 "N8": ("N", 23.05, 24.88, [("Die Kassiererin ist seine Mama.", 23.17, 24.85)]),
 "M3": ("M", 6.08, 8.95, [("Ab nach hinten!", 6.13, 6.95), ("Und die Milch vom jungen Mann zahlst du!", 7.20, 8.93)]),
 "N9": ("N", 25.08, 27.42, [("Und so bekommst du deine Milch umsonst.", 25.32, 27.40)]),
 "N10": ("N", 27.68, 31.62, [("Kevin stellt sich hinten an.", 27.95, 29.10), ("Ganz hinten.", 29.35, 30.06), ("Und probiert's bei der Oma.", 30.33, 31.60)]),
 "NA1": ("N", 0.10, 2.75, [("Dann will er zahlen.", .20, 1.32), ("Karte abgelehnt.", 1.60, 2.72)], "N3.mp3"),
 "NA2": ("N", 4.20, 7.08, [("Also zahlt er mit Kleingeld.", 4.28, 5.72), ("Cent für Cent.", 5.92, 7.04)], "N3.mp3"),
 "NA3": ("N", 7.50, 10.62, [("Bei Cent siebenundachtzig verzählt er sich.", 7.57, 9.80), ("Von vorne.", 10.00, 10.58)], "N3.mp3"),
 "NB1": ("N", 11.90, 14.12, [("Die Oma hinter dir schreibt schon ihr Testament.", 11.96, 14.08)], "N3.mp3"),
 "NC1": ("N", 14.55, 18.08, [("Am nächsten Tag.", 14.60, 15.55), ("Gleiche Kasse.", 15.84, 16.96), ("Gleiche Milch.", 17.00, 18.05)], "N3.mp3"),
 "K6": ("K", 0.10, 2.62, [("Moment, Bro! Ich hab noch Gutscheine!", .16, 2.60)], "K2b.mp3"),
 "K1b": ("K", 0.08, 1.98, [("Sorry, Bro.", .16, .95), ("Ich hab's eilig!", 1.06, 1.95)]),
 "K5": ("K", 10.25, 11.28, [("Aua!", 10.30, 11.26)]),
 "N11": ("N", 10.50, 12.55, [("Schlechte Idee, du Wichser.", 10.60, 12.50)], "N2.mp3"),
}
# Feedback 81: Voiceover zu langsam, Pausen zu lang → Tempo hoch, Pausen deutlich kürzer
# Feedback 81 v3: ganzes Video schneller → Tempo noch höher, Pausen noch kürzer
# Feedback 81 v4: Video muss über 1 Minute sein → mehr Story statt längerer Pausen (Kleingeld, Gutscheine, Testament, Loop-Ende)
ORDER = [("N1", 0), ("K1", .08), ("N2", .1), ("N3", .8), ("NA1", .15), ("NA2", .15), ("NA3", .2), ("K6", .15), ("K2", .2), ("N4", .1), ("NB1", .15),
         ("M1", .45), ("N5", .1), ("N6", .4), ("K3", .25), ("N7", .1), ("M2", .15), ("K4", .25), ("N8", .1), ("M3", .2), ("N9", .15), ("N10", .2),
         ("K5", .85), ("N11", .15), ("NC1", .5), ("K1b", .4)]
TEMPO = {"N": 1.25, "K": 1.15, "M": 1.15}
FILE = {"N": "N.mp3", "K": "K.mp3", "M": "M.mp3"}
GAIN = {"N": 1.0, "K": 1.0, "M": 1.0}
t = 0.0; words = []; parts = []; inputs = []
for k, (cid, gap) in enumerate(ORDER):
    spk, a, b, sents = CL[cid][:4]
    fname = CL[cid][4] if len(CL[cid]) > 4 else FILE[spk]
    t += gap
    if gap > 0:
        parts.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gap:.3f}[g{k}]")
    inputs += ["-i", os.path.join(SRC, fname)]
    ii = len(inputs) // 2 - 1
    parts.append(f"[{ii}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono,volume={GAIN[spk]},atempo={TEMPO[spk]},afade=t=in:d=0.015,afade=t=out:st={(b - a) / TEMPO[spk] - .03:.3f}:d=0.03[c{k}]")
    for txt, s, e in sents:
        words.append({"t": txt, "s": round(t + (s - a) / TEMPO[spk], 3), "e": round(t + (e - a) / TEMPO[spk], 3), "spk": spk, "clip": cid})
    t += (b - a) / TEMPO[spk]
labels = "".join((f"[g{k}]" if g > 0 else "") + f"[c{k}]" for k, (c, g) in enumerate(ORDER))
n = sum(2 if g > 0 else 1 for c, g in ORDER)
parts.append(f"{labels}concat=n={n}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(parts), "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k",
                os.path.join(HERE, "assets/voiceover.mp3")], check=True)
json.dump(words, open(os.path.join(HERE, "assets/words.json"), "w"), ensure_ascii=False, indent=0)
open(os.path.join(HERE, "script.txt"), "w").write("\n".join(f'{w["spk"]}: {w["t"]}' for w in words) + "\n")
print(f"Länge Sprache: {t:.2f} s, Sätze: {len(words)}")
