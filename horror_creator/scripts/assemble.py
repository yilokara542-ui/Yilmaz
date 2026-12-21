"""Einzelbilder + Sprecher + Atmo + SFX + Untertitel + Karten -> fertiges MP4 (9:16, 1080x1920, 30 fps, H.264/AAC).

  python3 scripts/assemble.py stories/<id>.json [--preview]

Untertitel: weiß, fett, schwarze Kontur, Schlüsselwörter farbig (Farbsystem KAMMERWELT), unteres Mittelfeld
(y ca. 1450–1560), max. N Wörter pro Einblendung, getrennt an Satzzeichen. Während großer Karten keine Untertitel.
"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from hc.story import ROOT, Story  # noqa: E402

COLORS = {"r": "&H002A2AFF&", "o": "&H002A8AFF&", "b": "&H00FF7CB0&", "c": "&H00FF8C5A&", "g": "&H009AFF5D&", "w": "&H00FFFFFF&"}
FONT = "Inter Display Black"



def _windows(story, b):
    """Atmo nur in bestimmten Zeitfenstern hörbar (z. B. Labor-Atmo nur in der Spieloberfläche)."""
    if "windows" not in b:
        return ""
    ws = [(story.t(x), story.t(y)) for x, y in b["windows"]]
    inside = "+".join(f"between(t,{x:.3f},{y:.3f})" for x, y in ws)
    return f",volume=0:enable='not({inside})'"

def ass_time(t):
    t = max(0.0, t)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def norm(w):
    return re.sub(r"[^\wäöüß]", "", w.lower())


FUNC = {"die", "der", "das", "den", "dem", "des", "ein", "eine", "einen", "mit", "in", "im", "an", "auf", "zu", "zum", "zur",
        "und", "oder", "aber", "dann", "von", "vom", "nach", "hinter", "unter", "über", "vor", "bei", "für", "wie", "als", "dass"}


def _split(ws, mx):
    """Rekursiv teilen: beide Teile <= mx Wörter, kein Ein-Wort-Rest, bevorzugt vor Funktionswörtern."""
    n = len(ws)
    if n <= mx:
        return [ws]
    best, bk = None, None
    for k in range(2, n - 1):
        if k > mx and n - k > mx:
            continue
        sc = (3 if norm(ws[k][0]) in FUNC else 0) - abs(n - 2 * k) * 0.5 - (5 if k > mx or n - k > mx else 0)
        if best is None or sc > best:
            best, bk = sc, k
    return _split(ws[:bk], mx) + _split(ws[bk:], mx)


def caption_groups(story):
    """Sinneinheiten: an . ! ? , trennen, dann in Stücke mit max. N Wörtern (ausgeglichen, kein Ein-Wort-Rest)."""
    mx = story.d.get("subtitles", {}).get("max_words", 4)
    sents, cur = [], []
    for w in story.words:
        cur.append(w)
        if re.search(r"[.!?,…]$", w[0]):
            sents.append(cur)
            cur = []
    if cur:
        sents.append(cur)
    groups = []
    for s in sents:
        groups += _split(s, mx)
    return groups


def build_ass(story, path):
    st = story.d.get("subtitles", {})
    kw = st.get("keywords", {})
    off = story.vo_offset
    cards = [(story.t(c["at"]), story.t(c["until"])) for c in story.d.get("cards", [])]
    groups = caption_groups(story)
    lines = []
    for i, g in enumerate(groups):
        a = g[0][1] + off - 0.05
        b = (groups[i + 1][0][1] + off - 0.07) if i + 1 < len(groups) else g[-1][2] + off + 0.35
        b = min(b, g[-1][2] + off + 0.6)
        if any(a < cb and b > ca for ca, cb in cards):
            continue
        words = []
        for w in g:
            txt = w[0].upper()
            col = kw.get(norm(w[0]))
            words.append("{\\c%s}%s{\\c&H00FFFFFF&}" % (COLORS[col], txt) if col else txt)
        pop = "{\\fad(50,60)\\fscx88\\fscy88\\t(0,110,\\fscx100\\fscy100)}"
        lines.append(f"Dialogue: 1,{ass_time(a)},{ass_time(b)},Cap,,0,0,0,,{pop}{' '.join(words)}")
    for c in story.d.get("cards", []):
        a, b = story.t(c["at"]), story.t(c["until"])
        y = 960 if c.get("black") else 1430
        n = len(c["lines"])
        for j, (txt, style) in enumerate(c["lines"]):
            yy = y + (j - (n - 1) / 2) * (120 if style != "sub" else 100)
            anim = "{\\fad(120,120)\\fscx120\\fscy120\\t(0,160,\\fscx100\\fscy100)}" if style != "sub" else "{\\fad(200,120)}"
            lines.append(f"Dialogue: 2,{ass_time(a + 0.08 * j)},{ass_time(b)},{style.capitalize()},,0,0,0,,{{\\pos(540,{yy:.0f})}}{anim}{txt}")
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{FONT},84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,7,3,2,90,90,380,1
Style: Name,{FONT},112,{COLORS['r']},&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,2,0,1,8,4,5,60,60,0,1
Style: Sub,{FONT},50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,6,0,1,5,2,5,60,60,0,1
Style: Title,{FONT},128,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,4,0,1,8,4,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(head + "\n".join(lines) + "\n")
    return groups


def audio_graph(story, inputs):
    """Gibt (filter_complex-Teil, Label) zurück. inputs: Liste, an die Eingabedateien angehängt werden."""
    au = story.d.get("audio", {})
    dur = story.duration
    parts, labels = [], []
    sil = [(story.t(a), story.t(b)) for a, b in au.get("silence", [])]
    duck = "".join(f",volume=0.28:enable='between(t,{a:.3f},{b:.3f})'" for a, b in sil)

    def add(path, loop=False):
        if loop:
            inputs.extend(["-stream_loop", "-1"])
        inputs.extend(["-i", story.asset(path)])
        return inputs.count("-i") - 1

    vo = story.d.get("vo", {})
    if vo.get("file"):
        if story.segments:
            for k, (a, b, f0) in enumerate(story.segments):
                i = add(vo["file"])
                ms = int(round(f0 * 1000))
                parts.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim={a:.3f}:{b:.3f},asetpts=N/SR/TB,"
                             f"afade=t=in:d=0.03,afade=t=out:st={max(0, b - a - 0.04):.3f}:d=0.04,"
                             f"adelay={ms}|{ms},volume={vo.get('gain_db', 0)}dB[vo{k}]")
                labels.append(f"[vo{k}]")
        else:
            i = add(vo["file"])
            ms = int(round(story.vo_offset * 1000))
            parts.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume={vo.get('gain_db', 0)}dB[vo]")
            labels.append("[vo]")
    for k, b in enumerate(au.get("bed", [])):
        i = add(b["file"], loop=b.get("loop", True))
        parts.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{dur:.3f},asetpts=N/SR/TB,"
                     f"volume={b.get('gain_db', -18)}dB,afade=t=in:d=0.4{duck}{_windows(story, b)}[bed{k}]")
        labels.append(f"[bed{k}]")
    for k, s in enumerate(au.get("sfx", [])):
        i = add(s["file"])
        at = story.t(s["at"])
        ms = int(round(at * 1000))
        trim = ""
        src = s.get("src", 0.0)                  # ab dieser Stelle der Datei abspielen
        if "until" in s:
            ln = story.t(s["until"]) - at
            trim = f",atrim={src:.3f}:{src + ln:.3f},asetpts=N/SR/TB,afade=t=out:st={max(0, ln - 0.3):.3f}:d=0.3"
        elif src:
            trim = f",atrim=start={src:.3f},asetpts=N/SR/TB"
        parts.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo{trim},volume={s.get('gain_db', -6)}dB,adelay={ms}|{ms}[sfx{k}]")
        labels.append(f"[sfx{k}]")
    lufs = au.get("target_lufs", -14)
    parts.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:dropout_transition=0,"
                 f"atrim=0:{dur:.3f},apad=whole_dur={dur:.3f},loudnorm=I={lufs}:TP=-2.0:LRA=11,aresample=48000,alimiter=limit=0.79:level=disabled[aout]")
    return ";".join(parts), "[aout]"


def main():
    story = Story(sys.argv[1])
    preview = "--preview" in sys.argv
    dummy = "--dummy" in sys.argv            # Testmodus: Ton + Untertitel ohne Render (graues Bild)
    sid = story.d["id"]
    fdir = os.path.join(ROOT, "renders", sid, "preview" if preview else "frames")
    ui = story.d.get("ui")
    f0, f1 = story.d.get("render_frames", [1, story.frames])
    if not dummy:
        have = set(f for f in os.listdir(fdir) if f.endswith(".png"))
        need = [f"{i:05d}.png" for i in range(f0, f1 + 1)]
        miss = [n for n in need if n not in have]
        if miss:
            sys.exit(f"[assemble] Es fehlen Bilder: {len(miss)} von {len(need)} in {fdir} (z. B. {miss[:3]})")
    os.makedirs(os.path.join(ROOT, "exports"), exist_ok=True)
    work = os.path.join(ROOT, "renders", sid)
    ass = os.path.join(work, f"{sid}.ass")
    build_ass(story, ass)
    out = os.path.join(ROOT, "exports", f"{sid}{'_preview' if preview else ''}{'_dummy' if dummy else ''}.mp4")
    if dummy:
        inputs = ["-f", "lavfi", "-i", f"color=c=0x303845:s=1080x1920:r={story.fps}:d={story.duration:.3f}"]
    else:
        inputs = ["-framerate", str(story.fps), "-start_number", str(f0), "-i", os.path.join(fdir, "%05d.png")]
    vpre = ""
    if ui and not dummy:
        # 2D-Spieloberfläche (HyperFrames) + 3D-Bilder + 2D-Spieloberfläche, Schnitt bildgenau
        inputs += ["-i", os.path.join(ROOT, ui["clip"])]
        fps = story.fps
        a_end = (f0 - 1) / fps                       # Filmzeit des ersten 3D-Bildes
        b_start = (f1 - 1) / fps                     # Filmzeit, ab der wieder die Spieloberfläche läuft
        ui_a_len = ui["a"][1]                        # Länge von Teil A im UI-Film
        cl0 = ui["b"][0]
        n3d = f1 - f0
        vpre = (f"[1:v]trim=0:{a_end:.4f},setpts=PTS-STARTPTS,fps={fps},scale=1080:1920,setsar=1[uia];"
                f"[0:v]trim=start_frame=0:end_frame={n3d},setpts=PTS-STARTPTS,fps={fps},scale=1080:1920:flags=lanczos,setsar=1[v3d];"
                f"[1:v]trim={ui_a_len + (b_start - cl0):.4f}:{ui_a_len + (story.duration - cl0):.4f},setpts=PTS-STARTPTS,fps={fps},"
                f"scale=1080:1920,setsar=1[uib];[uia][v3d][uib]concat=n=3:v=1:a=0[vcat];")
    agraph, alab = audio_graph(story, inputs)
    vf = []
    blacks = [c for c in story.d.get("cards", []) if c.get("black")]
    for c in blacks:
        vf.append(f"fade=t=out:st={story.t(c['at']) - 0.12:.3f}:d=0.12")
    # Farbstimmung für Zeitabschnitte (z. B. Zeitstopp: blaugrau, entsättigt)
    for g in story.d.get("grade", []):
        a, b = story.t(g["from"]), story.t(g["to"])
        en = f"enable='between(t,{a:.3f},{b:.3f})'"
        vf.append(f"eq=saturation={g.get('saturation', 0.35)}:contrast={g.get('contrast', 1.05)}:brightness={g.get('brightness', -0.02)}:{en}")
        vf.append(f"colorbalance=bs={g.get('blue', 0.12)}:bm={g.get('blue', 0.12) * 0.6}:rs={-g.get('blue', 0.12) * 0.5}:{en}")
    vf.append("scale=1080:1920:flags=lanczos")
    vf.append(f"subtitles=filename='{ass}'")
    vf.append("format=yuv420p")
    fc = f"{vpre}[{'vcat' if vpre else '0:v'}]{','.join(vf)}[vout];{agraph}"
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs + [
        "-filter_complex", fc, "-map", "[vout]", "-map", alab,
        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-r", str(story.fps), "-g", str(story.fps * 2),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{story.duration:.3f}", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(f"[assemble] {out}")


if __name__ == "__main__":
    main()
