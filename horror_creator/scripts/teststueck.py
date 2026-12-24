"""Teststück: 2D-Einstieg (5,2 s) + fünf Testaufnahmen hintereinander, mit vorhandenen Geräuschen (keine Stimme).

  python3 scripts/teststueck.py   ->   renders/stiltest/teststueck.mp4
"""
import re
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parent.parent
D = R / "renders/stiltest"
K, P = R / "assets/k3d_e01", R / "assets/pilot"
CLIPS = [R / "ui/einstieg/renders/ui.mp4"] + [D / f"{t}.mp4" for t in ("t4", "t1", "t2", "t3", "t5")]
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", str(f)]).decode().strip().strip(","))  # noqa: E731
T = [0.0]
for c in CLIPS:
    T.append(T[-1] + dur(c))
_, dorf, held, spinne, beide, jagd, ende = T
# Sprünge der Auswahl aus derselben Quelle wie das Bild
q = re.search(r"h0, stop, g = ([\d.]+), ([\d.]+), ([\d.]+)", (R / "ui/einstieg/build_ui.py").read_text())
h0, stop, g = map(float, q.groups()); n = 18
s = (stop - h0) / sum(g ** i for i in range(n - 1)); hops = [h0]
for i in range(n - 1):
    hops.append(hops[-1] + s * g ** i)
SFX = [(P / "amb_wind.mp3", dorf, 8)] + [(K / "tick.wav", h, -6 + i / 4) for i, h in enumerate(hops[:-1])] + [
    (P / "sfx_sting1.mp3", stop, -4), (K / "sfx_crack.mp3", 3.8, 6), (K / "sfx_crack.mp3", 4.15, 8), (K / "sfx_shatter.mp3", 4.5, -2),
    (P / "sfx_snowsteps.mp3", held, -8), (K / "sfx_legs.mp3", spinne + .2, 16), (K / "sfx_sigh.mp3", spinne + 2.2, 20),
    (K / "sfx_legs.mp3", beide + .3, 14), (P / "sfx_sting1.mp3", beide + 1.15, -7), (K / "sfx_run.mp3", jagd, -6), (K / "sfx_legs.mp3", jagd, 16)]
END = {dorf: ende, held: spinne, jagd: ende}                      # Schritte enden mit der Einstellung
cmd = ["ffmpeg", "-y", "-loglevel", "error"]
for c in CLIPS:
    cmd += ["-i", str(c)]
cmd += ["-stream_loop", "-1", "-i", str(K / "amb_lab.mp3")]
for f, *_ in SFX:
    cmd += ["-i", str(f)]
n = len(CLIPS)
fc = "".join(f"[{i}:v]fps=30,format=yuv420p,setsar=1{',fade=t=in:st=0:d=0.3:color=0xb9bcc8' if i == 1 else ''}[v{i}];" for i in range(n))
fc += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v];[{n}:a]atrim=0:{dorf},volume=4dB,afade=t=out:st={dorf - .3}:d=0.3[a0];"
for i, (f, at, db) in enumerate(SFX):
    cut = f"atrim=0:{END[at] - at:.3f},afade=t=out:st={END[at] - at - .2:.3f}:d=0.2," if at in END else ""
    fc += f"[{n + 1 + i}:a]{cut}volume={db}dB,adelay={int(at * 1000)}:all=1[s{i}];"
fc += "[a0]" + "".join(f"[s{i}]" for i in range(len(SFX))) + f"amix=inputs={len(SFX) + 1}:normalize=0,aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=14,aresample=48000,alimiter=limit=0.72:level=0,atrim=0:{ende}[a]"
cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart", str(D / "teststueck.mp4")]
subprocess.run(cmd, check=True)
print("Schnitte", [round(t, 2) for t in T])
