#!/usr/bin/env python3
"""Video 82 „Ich habe aus Versehen das Auto meines Nachbarn geklaut“: Tonspur aus 6 Stimmen.
Aufruf: python3 assemble.py <Ordner mit N/B/F/H/C/V.mp3>  → assets/voiceover.mp3 + assets/words.json (Satz-Ebene, Sprecher)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1]
# Sprecher-Codes: N = Erzähler (Ich), D = Ich als Figur/Gedanke (gleiche Stimme Rob), B = Nachbar, F = Frau, H = Hundebesitzer, C = Kind, V = Mann am Supermarkt
CL = {
 "B1": ("B", "B.mp3", 0.00, 2.08, "Wo zum Teufel ist mein Auto?!"),
 "N1a": ("N", "N.mp3", 0.00, 2.66, "Ich wollte eigentlich nur kurz zum Supermarkt."),
 "N1b": ("N", "N.mp3", 2.90, 6.75, "Aber irgendwie habe ich aus Versehen das Auto meines Nachbarn geklaut."),
 "N2a": ("N", "N.mp3", 7.25, 11.38, "Das Problem war nur: Mein Nachbar hatte exakt dasselbe Auto wie ich."),
 "N2b": ("N", "N.mp3", 11.65, 15.59, "Gleiche Farbe, gleiches Modell, sogar fast dasselbe Kennzeichen."),
 "B2": ("B", "B.mp3", 3.52, 4.88, "Moment mal …"),
 "N3a": ("N", "N.mp3", 15.99, 20.27, "Nach ungefähr fünf Minuten bemerkte ich, dass irgendetwas nicht stimmte."),
 "N3b": ("N", "N.mp3", 20.58, 24.26, "Mein Nachbar hatte nämlich einen ziemlich ungewöhnlichen Geschmack."),
 "N3c": ("N", "N.mp3", 24.65, 26.62, "Ein Plüsch-Dino mit Sonnenbrille."),
 "N3d": ("N", "N.mp3", 26.90, 28.16, "Ein Kinderfußball."),
 "N3e": ("N", "N.mp3", 28.46, 30.55, "Und eine Sammlung Spielzeugfiguren."),
 "N3f": ("N", "N.mp3", 30.88, 34.33, "Und auf dem Armaturenbrett: ein Foto von meinem Nachbarn."),
 "D1": ("D", "N.mp3", 34.81, 35.93, "Oh nein."),
 "N4": ("N", "N.mp3", 36.23, 40.86, "Zu Hause startete mein Nachbar währenddessen die größte Suchaktion aller Zeiten."),
 "B3": ("B", "B.mp3", 6.48, 7.82, "Mein Auto ist weg!"),
 "F1": ("F", "F.mp3", 0.18, 3.30, "Hast du nicht gestern gesagt, dass du es verkaufen willst?"),
 "B4": ("B", "B.mp3", 8.83, 10.58, "JA, ABER NICHT HEUTE!"),
 "H1": ("H", "H.mp3", 0.40, 3.62, "Ich glaube, ich habe es gerade wegfahren sehen."),
 "N5": ("N", "N.mp3", 41.16, 44.89, "Spätestens jetzt war klar: Das ist nicht mein Auto."),
 "D2a": ("D", "N.mp3", 45.21, 47.16, "Okay. Erst zurückbringen."),
 "D2b": ("D", "N.mp3", 47.43, 50.04, "Aber vielleicht kann ich vorher noch schnell einkaufen."),
 "N6": ("N", "N.mp3", 50.39, 57.01, "Und weil ich offensichtlich nicht die besten Entscheidungen meines Lebens getroffen habe, beschloss ich, erst noch schnell einkaufen zu gehen."),
 "C1": ("C", "C.mp3", 0.04, 3.62, "PAPA! DU HAST UNSEREN DINOSAURIER GEFUNDEN!"),
 "V1": ("V", "V.mp3", 0.04, 1.87, "Das ist unser Auto!"),
 "N7": ("N", "N.mp3", 57.32, 60.82, "Mein Nachbar hatte inzwischen seine ganze Familie mobilisiert."),
 "D3": ("D", "N.mp3", 61.11, 65.14, "Endlich. Jetzt bringe ich das Auto zurück und niemand wird es merken."),
 "B5": ("B", "B.mp3", 10.93, 12.12, "Da ist der Wichser!"),
 "D4": ("D", "N.mp3", 65.44, 66.45, "Ich kann das erklären!"),
 "B6": ("B", "B.mp3", 12.43, 13.97, "DU HAST MEIN AUTO!"),
 "D5": ("D", "N.mp3", 66.71, 68.09, "Ich dachte, es wäre meins!"),
 "B7": ("B", "B.mp3", 14.24, 17.06, "UND WARUM HAST DU DANN MEINEN DINOSAURIER MITGENOMMEN?!"),
 "D6": ("D", "N.mp3", 68.37, 70.16, "Der sah irgendwie aus wie meiner."),
 "N8": ("N", "N.mp3", 70.47, 74.29, "Und dann wurde mir klar, dass ich nicht nur das falsche Auto genommen hatte …"),
 "N9": ("N", "N.mp3", 74.58, 78.90, "Ich hatte sogar mein eigenes Auto die ganze Zeit direkt vor der Nase."),
}
# Reihenfolge + Pause davor (kurz; etwas länger nur vor Pointen / für Bild-Gags)
ORDER = [("B1", 0), ("N1a", .15), ("N1b", .05), ("N2a", .25), ("N2b", .05), ("B2", .55), ("N3a", .35), ("N3b", .05), ("N3c", .15), ("N3d", .1), ("N3e", .1),
         ("N3f", .15), ("D1", .5), ("N4", .35), ("B3", .15), ("F1", .2), ("B4", .15), ("H1", .3), ("N5", .35), ("D2a", .15), ("D2b", .05), ("N6", .15),
         ("C1", .45), ("V1", .15), ("N7", .4), ("D3", .2), ("B5", .4), ("D4", .15), ("B6", .1), ("D5", .1), ("B7", .1), ("D6", .7), ("N8", .5), ("N9", .15)]
TEMPO = {"N": 1.2, "D": 1.15, "B": 1.08, "F": 1.1, "H": 1.05, "C": 1.05, "V": 1.0}
GAIN = {"N": 1.0, "D": 1.0, "B": 0.9, "F": 1.05, "H": 1.05, "C": 0.95, "V": 1.05}
t = 0.0; words = []; parts = []; inputs = []
for k, (cid, gap) in enumerate(ORDER):
    spk, fn, a, b, txt = CL[cid]
    t += gap
    if gap > 0:
        parts.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gap:.3f}[g{k}]")
    inputs += ["-i", os.path.join(SRC, fn)]
    ii = len(inputs) // 2 - 1
    d = (b - a) / TEMPO[spk]
    parts.append(f"[{ii}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono,volume={GAIN[spk]},atempo={TEMPO[spk]},afade=t=in:d=0.015,afade=t=out:st={d - .03:.3f}:d=0.03[c{k}]")
    words.append({"t": txt, "s": round(t + .03, 3), "e": round(t + d - .05, 3), "spk": spk, "clip": cid})
    t += d
labels = "".join((f"[g{k}]" if g > 0 else "") + f"[c{k}]" for k, (c, g) in enumerate(ORDER))
n = sum(2 if g > 0 else 1 for c, g in ORDER)
parts.append(f"{labels}concat=n={n}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(parts), "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k", os.path.join(HERE, "assets/voiceover.mp3")], check=True)
json.dump(words, open(os.path.join(HERE, "assets/words.json"), "w"), ensure_ascii=False, indent=0)
open(os.path.join(HERE, "script.txt"), "w").write("\n".join(f'{w["spk"]}: {w["t"]}' for w in words) + "\n")
print(f"Länge Sprache: {t:.2f} s, Sätze: {len(words)}")
