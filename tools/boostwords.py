"""Beleidigungen im Voiceover hörbar betonen (Feedback Video 67): Lautstärke-Anhebung (+dB) auf den Wortzeiten
der Beleidigungs-Wörter in assets/voiceover.mp3. Läuft NACH speedseg.py + trimsil.py im Video-Ordner.
Aufruf: python3 ../../tools/boostwords.py [dB=4] [wort1,wort2,...]"""
import json, re, subprocess, sys
DB = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
WORDS = sys.argv[2].split(",") if len(sys.argv) > 2 else ["bastard", "opfer", "wixxer", "wichser", "lappen", "hurensohn", "penner", "idiot", "vollidiot", "schnorrer", "schmarotzer", "verräter", "bettler", "heuchler", "streber", "schwätzer", "vollpfosten", "hohlbirne"]
W = json.load(open("assets/words.json"))
spans = []
for i, w in enumerate(W):
    if re.sub(r"[^\wäöüß]", "", w["t"].lower()) in WORDS:
        a = w["s"] - .03
        if i > 0 and W[i - 1]["t"].lower() in ("der", "dem", "den", "ein", "du", "wie"):   # Artikel davor mitbetonen
            a = W[i - 1]["s"] - .03
        spans.append((max(0, a), w["e"] + .06))
if not spans:
    sys.exit("keine Beleidigungen gefunden")
subprocess.run(["cp", "assets/voiceover.mp3", "assets/voiceover_noboost.mp3"], check=True)
f = ",".join(f"volume=enable='between(t,{a:.3f},{b:.3f})':volume={DB}dB" for a, b in spans)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "assets/voiceover_noboost.mp3", "-af", f + ",alimiter=limit=0.95", "-c:a", "libmp3lame", "-q:a", "2", "assets/voiceover.mp3"], check=True)
print(f"{len(spans)} Stellen um {DB} dB angehoben:", ", ".join(f"{a:.1f}s" for a, _ in spans))
