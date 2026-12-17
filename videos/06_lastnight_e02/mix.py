"""Ton für THE LAST NIGHT Folge 2 (THE MISSING ROOM). Liest assets/plan.json (Sprachplatzierung + Effektplan aus build.py) und
assets/ticks.json (synthetische UI-/Radar-Sounds auf Bildzeiten) -> assets/mix.m4a
Betten: Labor-Brummen bis zum Notausgang, danach Nachtwald; Drone-Musik laut im Intro, leise unter der Stimme."""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "04_lastnight_e01"))
SR = 48000


def _synth():
    import importlib.util
    spec = importlib.util.spec_from_file_location("mix04", HERE.parent / "04_lastnight_e01" / "mix.py")
    src = (HERE.parent / "04_lastnight_e01" / "mix.py").read_text().replace("import build as B", "B = None")
    mod = importlib.util.module_from_spec(spec)
    exec(compile(src, "mix04", "exec"), mod.__dict__)
    return mod


M4 = _synth()


def sound(kind, k):
    if kind == "beep":            # the tracker: short, high, clean
        return M4.P((0.32, M4._sine(1760, 1760, 0.09, 0.04)), (0.12, M4._sine(3520, 3520, 0.05, 0.02)))
    if kind == "wood":            # wet planks creak
        return 0.5 * M4._sine(140, 95, 0.5, 0.18) * (1 + 0.5 * np.sin(np.arange(int(0.5 * SR)) / SR * 2 * np.pi * 23))
    if kind in ("rustle", "rattle", "click", "sting"):
        return np.zeros(1)        # these come from recorded effects in the sound plan
    return M4.sound(kind, k)


def ui_track(path, total):
    ticks = json.load(open(HERE / "assets" / "ticks.json"))
    out = np.zeros(int(total * SR) + SR)
    for k, (t, kind) in enumerate(ticks):
        s = sound(kind, k)
        i = int(t * SR)
        if i < len(out):
            out[i:i + len(s)] += s[: len(out) - i]
    out = np.tanh(out * 0.9) * 0.9
    with wave.open(str(path), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype("<i2").tobytes())


def run(out="assets/mix.m4a"):
    plan = json.load(open(HERE / "assets" / "plan.json"))
    TOTAL = plan["total"]
    vo = plan["vo"]
    ui_track(HERE / "assets" / "ui.wav", TOTAL)
    ms = lambda t: int(round(t * 1000))
    ins, fl, labels = [], [], []

    def add(file, a, b, gain, t, extra=""):
        ins.extend(["-i", f"assets/{file}"])
        k = ins.count("-i") - 1
        tr = f"atrim={a}:{b}," if b is not None else f"atrim={a},"
        fl.append(f"[{k}]{tr}asetpts=PTS-STARTPTS{extra},volume={gain}dB,adelay={ms(t)}|{ms(t)}[a{k}]")
        labels.append(f"[a{k}]")

    def bed(file, gain_expr, loops=4):
        ins.extend(["-stream_loop", str(loops), "-i", f"assets/{file}"])
        k = ins.count("-i") - 1
        fl.append(f"[{k}]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,volume='{gain_expr}':eval=frame,afade=t=in:d=0.4[a{k}]")
        labels.append(f"[a{k}]")

    for a, b, f in vo["story"]:
        add("vo_story.mp3", a, b, 4, f, ",afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.04" % (b - a - 0.04))
    for a, b, f in vo["intro"]:
        add("vo_intro.mp3", a, b, 5, f, ",afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.04" % (b - a - 0.04))
    for file, a, b, t, g, fx in plan["sfx"]:
        add(file, a, b, g, t, fx)
    end = [b["t"] for b in plan["beats"] if b["id"] == "ending"][0]

    def win(name, level):
        ws = plan["beds"][name]
        if not ws:
            return "0"
        return "+".join(f"{level}*between(t,{a},{b})" for a, b in ws)
    bed("sfx_lab.mp3", win("lab", 0.8))
    bed("sfx_forest.mp3", win("forest", 1.4))
    bed("sfx_station.mp3", win("station", 1.2), loops=3)
    bed("music_drone.mp3", f"if(lt(t,{plan['beds']['lab'][0][1]}),1.3,if(lt(t,{end[0]}),0.5,if(lt(t,{end[1]}),1.3,0.9)))")
    ins.extend(["-i", "assets/ui.wav"])
    k = ins.count("-i") - 1
    fl.append(f"[{k}]volume=0dB[a{k}]"); labels.append(f"[a{k}]")
    fl.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,asetpts=N/SR/TB,apad=whole_dur={TOTAL},atrim=0:{TOTAL},"
              f"afade=t=out:st={TOTAL - 0.6}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[out]", "-c:a", "aac", "-b:a", "192k", out]
    subprocess.run(cmd, check=True, cwd=HERE)
    print("mix ok", TOTAL, out)


if __name__ == "__main__":
    run()
