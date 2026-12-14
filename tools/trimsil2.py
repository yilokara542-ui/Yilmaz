"""Natürlicher Schnitt (Feedback Video 72 „Pausen korrigieren, flüssiger“): Pausen werden je nach Satzzeichen
auf eine Ziellänge GEKÜRZT (nie verlängert): Satzende .?! → END, : → COLON, , → COMMA, sonst → MID.
Optional: Wortindizes, VOR denen ein Abschnitts-Wechsel liegt (→ SEC), und Wortindizes, NACH denen eine Pointe liegt (→ PUNCH).
Aufruf im Video-Ordner nach speedseg.py:  python3 trimsil2.py '[sec-indizes]' '[punch-indizes]' '[[schutz_von,bis],…]'"""
import json, re, subprocess, sys
END, COLON, COMMA, MID, SEC, PUNCH = .34, .24, .16, .06, .55, .5
SEC_I = set(json.loads(sys.argv[1])) if len(sys.argv) > 1 else set()
PUN_I = set(json.loads(sys.argv[2])) if len(sys.argv) > 2 else set()
PROT = json.loads(sys.argv[3]) if len(sys.argv) > 3 else []
r = subprocess.run(["ffmpeg", "-i", "assets/voiceover.mp3", "-af", "silencedetect=n=-42dB:d=0.06", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "assets/voiceover.mp3"], capture_output=True, text=True).stdout)
W = json.load(open("assets/words.json"))
prot = [(W[i]["s"] - .2, W[j]["e"] + .2) for i, j in PROT]
cuts = []
for a, b in zip(st, en):
    if a < .05 or b > W[-1]["e"] or any(p0 < b and a < p1 for p0, p1 in prot):
        continue
    mid = (a + b) / 2
    prev = max((k for k, w in enumerate(W) if w["e"] <= mid + .15), default=None)
    if prev is None or prev + 1 >= len(W):
        continue
    t = W[prev]["t"]
    keep = END if re.search(r"[.?!]“?$", t) else COLON if t.endswith(":") else COMMA if re.search(r",“?$", t) else MID
    if prev + 1 in SEC_I: keep = max(keep, SEC)
    if prev in PUN_I: keep = max(keep, PUNCH)
    if b - a > keep + .02:
        cuts.append((a + keep / 2, b - keep / 2))
def mp(t):
    sh = 0
    for a, b in cuts:
        if t >= b: sh += b - a
        elif t > a: return round(a - sh, 3)
    return round(t - sh, 3)
for w in W: w["s"], w["e"] = mp(w["s"]), mp(w["e"])
segs = []; cur = 0
for a, b in cuts: segs.append((cur, a)); cur = b
segs.append((cur, dur))
parts = [f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0, b - a - .012):.3f}:d=0.012[p{k}]" for k, (a, b) in enumerate(segs)]
parts.append("".join(f"[p{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1[o]")
subprocess.run(["cp", "assets/voiceover.mp3", "assets/voiceover_untrimmed.mp3"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "assets/voiceover_untrimmed.mp3", "-filter_complex", ";".join(parts), "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k", "assets/voiceover.mp3"], check=True)
json.dump(W, open("assets/words.json", "w"), ensure_ascii=False)
print(f"{len(cuts)} Pausen gekürzt, −{sum(b - a for a, b in cuts):.2f} s, Ende {W[-1]['e']}")
