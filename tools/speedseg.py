"""Voiceover straffen mit Abschnitten: SEGS = [(Startwort-Index, Tempo, MaxGap)], erstes Segment = Hook (Tempo 1, kein Kürzen)."""
import json, re, subprocess, sys
S, RAW = sys.argv[1], sys.argv[2]
SPEC = json.loads(sys.argv[3])   # [[wort_prefix, nach_index_von, tempo, maxgap], ...]
raw = json.load(open(RAW))
if isinstance(raw, dict): raw = raw.get("words", raw)
words = []; intag = False
for w in raw:
    t = w["text"].strip()
    if w.get("type", "word") != "word" or not t: continue
    if t.startswith("["): intag = not t.endswith("]"); continue
    if intag:
        if t.endswith("]"): intag = False
        continue
    if t == "...": continue
    words.append({"t": t, "s": w["start"], "e": w["end"]})
scr = re.sub(r"\[[^\]]*\]", " ", open("script.txt").read()).replace("...", " ").split()
assert [w["t"] for w in words] == scr
json.dump(words, open("assets/words_orig.json", "w"), ensure_ascii=False)
# Quelle = ungestraffte Rohaufnahme. Optional 4. Argument (z. B. nach Teil-Neuaufnahme/Schnitt), sonst assets/voiceover.mp3.
SRC = sys.argv[4] if len(sys.argv) > 4 else "assets/voiceover.mp3"
_d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
assert _d >= words[-1]["e"] - .15, f"{SRC} ({_d:.2f}s) ist kürzer als die Rohwörter ({words[-1]['e']:.2f}s) – schon gestrafft? Rohaufnahme als 4. Argument angeben!"
if SRC != "assets/voiceover_orig.mp3":
    subprocess.run(["cp", SRC, "assets/voiceover_orig.mp3"], check=True)
END = words[-1]["e"] + .4
# Segmentgrenzen (Wortindex)
bounds = []
for pref, after, tempo, mg in SPEC:
    i = next(i for i, w in enumerate(words) if i >= after and w["t"].startswith(pref))
    bounds.append((i, tempo, mg))
segs = []
for k, (i, tempo, mg) in enumerate(bounds):
    j = bounds[k + 1][0] if k + 1 < len(bounds) else len(words)
    t0 = 0.0 if i == 0 else words[i]["s"] - .06
    t1 = END if j == len(words) else words[j]["s"] - .06
    keep = []; cur = t0
    if mg is not None:
        for a, b in zip(words[i:j], words[i + 1:j]):
            if b["s"] - a["e"] > mg:
                keep.append((cur, a["e"] + mg / 2)); cur = b["s"] - mg / 2
    keep.append((cur, t1))
    segs.append((t0, t1, tempo, keep))
outpos = 0.0; maps = []
for t0, t1, tempo, keep in segs:
    maps.append((t0, t1, tempo, keep, outpos))
    outpos += sum(e - s for s, e in keep) / tempo
def mp(t):
    for t0, t1, tempo, keep, base in maps:
        if t <= t1:
            acc = 0
            for s, e in keep:
                if t <= e: return base + (acc + max(0, t - s)) / tempo
                acc += e - s
            return base + acc / tempo
    return outpos
for w in words: w["s"] = round(mp(w["s"]), 3); w["e"] = round(mp(w["e"]), 3)
json.dump(words, open("assets/words.json", "w"), ensure_ascii=False)
parts = []; labels = []; n = 0
for k, (t0, t1, tempo, keep) in enumerate(segs):
    pl = []
    for s, e in keep:
        parts.append(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS[p{n}]"); pl.append(f"[p{n}]"); n += 1
    parts.append("".join(pl) + f"concat=n={len(pl)}:v=0:a=1" + (f",atempo={tempo}" if tempo != 1 else "") + f"[s{k}]")
    labels.append(f"[s{k}]")
parts.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "assets/voiceover_orig.mp3", "-filter_complex", ";".join(parts), "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k", "assets/voiceover.mp3"], check=True)
print("segs", [(round(a, 2), round(b, 2), t) for a, b, t, _ in segs], "end", words[-1]["e"])
