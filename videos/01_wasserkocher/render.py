#!/usr/bin/env python3
"""Baut das TikTok-Video (1080x1920) aus Bildern, Voiceover und Wort-Timings.

Aufruf: python3 render.py   (im Ordner videos/01_wasserkocher)
Erwartet: assets/voiceover.mp3, assets/scene1.png ... scene7.png
"""
import json, subprocess, pathlib

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / "assets"
W, H, FPS = 1080, 1920, 30
words = [{"text": t, "start": st} for t, st in json.loads((HERE / "words.json").read_text()) if t != "–"]
END = 39.6  # Video-Länge in Sekunden (Voiceover 38,35 s + Ausklang)

# (Startzeit, Bild, Titel oben)
scenes = [
    (0.0,  "scene1.png", "SO SIEHT DEIN\\NWASSERKOCHER AUS?"),
    (4.2,  "scene2.png", "KALK = MEHR STROM"),
    (10.4, "scene3.png", "2 EL ZITRONENSÄURE\\N+ 0,5 L WASSER"),
    (15.1, "scene4.png", "NICHT KOCHEN!\\NNUR LAUWARM"),
    (23.8, "scene5.png", "30 MINUTEN WARTEN"),
    (29.2, "scene6.png", "NACHHER"),
    (34.9, "scene7.png", "FOLGEN FÜR MEHR\\NHAUSHALTS-HACKS"),
]

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

# --- ASS-Untertitel: Titel oben + Wortgruppen-Captions mit Highlight ---
ass = [
    "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    # Titel: weiß auf schwarzer Box, oben
    "Style: Title,Inter Black,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&HC0000000,1,0,0,0,100,100,0,0,3,18,0,8,60,60,230,1",
    # Captions: weiß mit dicker Kontur, mittleres unteres Drittel
    "Style: Cap,Inter Black,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,7,3,2,70,70,560,1",
    "", "[Events]",
    "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
for i, (start, _, title) in enumerate(scenes):
    end = scenes[i + 1][0] if i + 1 < len(scenes) else END
    pop = r"{\fad(120,0)\t(0,150,\fscx108\fscy108)\t(150,300,\fscx100\fscy100)}"
    ass.append(f"Dialogue: 1,{ts(start)},{ts(end)},Title,,0,0,0,,{pop}{title}")

# Wörter in Gruppen zu max. 3 Wörtern (Bruch an Satzzeichen)
groups, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) == 3 or w["text"][-1] in ".,!?:":
        groups.append(cur); cur = []
if cur: groups.append(cur)

YELLOW = r"{\c&H00E6FF&}"   # BGR -> Gelb
WHITE = r"{\c&HFFFFFF&}"
for gi, g in enumerate(groups):
    g_end = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else END
    for wi, w in enumerate(g):
        s = w["start"]
        e = g[wi + 1]["start"] if wi + 1 < len(g) else g_end
        parts = []
        for k, x in enumerate(g):
            t = x["text"].upper()
            parts.append((YELLOW if k == wi else WHITE) + t)
        ass.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{' '.join(parts)}")

(HERE / "captions.ass").write_text("\n".join(ass), encoding="utf-8")

# --- ffmpeg: jede Szene mit langsamem Zoom (Ken Burns), dann concat ---
inputs, filters = [], []
for i, (start, img, _) in enumerate(scenes):
    end = scenes[i + 1][0] if i + 1 < len(scenes) else END
    dur = end - start
    frames = int(round(dur * FPS))
    inputs += ["-i", str(A / img)]
    zin = i % 2 == 0  # abwechselnd rein- und rauszoomen
    z = f"min(1+0.0006*on,1.12)" if zin else f"max(1.12-0.0006*on,1.0)"
    # Querformat-Bild (16:9): unscharfer Hintergrund füllt 9:16, scharfes Bild groß in der Mitte
    fg_h = 1150
    filters.append(
        f"[{i}:v]split[b{i}][f{i}];"
        f"[b{i}]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.12[bg{i}];"
        f"[f{i}]scale=-2:{fg_h},crop={W}:{fg_h}[fg{i}];"
        f"[bg{i}][fg{i}]overlay=0:(H-h)/2-40,scale={W*2}:{H*2},"
        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
        f"setsar=1,format=yuv420p[v{i}]"
    )
n = len(scenes)
filters.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc]")
filters.append(f"[vc]ass={HERE/'captions.ass'}[vout]")
audio_idx = n
cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs,
       "-i", str(A / "voiceover.mp3"),
       "-filter_complex", ";".join(filters),
       "-map", "[vout]", "-map", f"{audio_idx}:a",
       "-af", f"apad,atrim=0:{END}",
       "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", str(FPS),
       "-c:a", "aac", "-b:a", "192k", "-t", f"{END}", "-movflags", "+faststart",
       str(HERE / "wasserkocher_entkalken_tiktok.mp4")]
subprocess.run(cmd, check=True)
print("fertig:", HERE / "wasserkocher_entkalken_tiktok.mp4")
