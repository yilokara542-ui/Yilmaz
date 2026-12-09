"""Leitfaden 6 „Schnitt“: jede echte Pause > 100 ms (Stille-Schwelle −40 dB) aus assets/voiceover.mp3 schneiden.
Läuft NACH speedseg.py im Video-Ordner. Verschiebt assets/words.json mit. Pausen werden auf KEEP Sekunden gekürzt."""
import json, re, subprocess, sys
TH = sys.argv[1] if len(sys.argv) > 1 else "-40dB"; MIN = .1; KEEP = .08
r = subprocess.run(["ffmpeg", "-i", "assets/voiceover.mp3", "-af", f"silencedetect=n={TH}:d={MIN}", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "assets/voiceover.mp3"], capture_output=True, text=True).stdout)
words = json.load(open("assets/words.json"))
# Optional: Schutzbereiche als JSON [[erstes_wort, letztes_wort], …] (Wortindex in words.json) – dort bleiben die Pausen (z. B. bewusst langsame Stellen)
PROT = json.loads(sys.argv[2]) if len(sys.argv) > 2 else []
prot = [(words[i]["s"] - .3, words[j]["e"] + .3) for i, j in PROT]
cuts = [(a + KEEP / 2, b - KEEP / 2) for a, b in zip(st, en) if b - a > MIN and a > .05 and b < words[-1]["e"] and not any(p0 < b and a < p1 for p0, p1 in prot)]
def mp(t):
    sh = 0
    for a, b in cuts:
        if t >= b: sh += b - a
        elif t > a: return round(a - sh, 3)
    return round(t - sh, 3)
for w in words: w["s"], w["e"] = mp(w["s"]), mp(w["e"])
keep = []; cur = 0
for a, b in cuts: keep.append((cur, a)); cur = b
keep.append((cur, dur))
parts = [f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={max(0, b - a - .005):.3f}:d=0.005[p{k}]" for k, (a, b) in enumerate(keep)]
parts.append("".join(f"[p{k}]" for k in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[o]")
subprocess.run(["cp", "assets/voiceover.mp3", "assets/voiceover_untrimmed.mp3"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "assets/voiceover_untrimmed.mp3", "-filter_complex", ";".join(parts), "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k", "assets/voiceover.mp3"], check=True)
json.dump(words, open("assets/words.json", "w"), ensure_ascii=False)
print(f"{len(cuts)} Pausen gekürzt, −{sum(b - a for a, b in cuts):.2f} s, Ende {words[-1]['e']}")
