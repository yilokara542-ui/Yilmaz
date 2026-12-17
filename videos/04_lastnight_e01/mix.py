"""Ton für THE LAST NIGHT Folge 1: Stimme (in Abschnitten), Labor-Brummen, Musik-Drone, Alarm, Glas, Tür,
synthetische UI-Sounds exakt auf die Bildzeiten (assets/ticks.json): Swipe, Auswahl, Glitch, Tastenfeld, Schreibmaschine -> assets/mix.m4a"""
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

import build as B

HERE = Path(__file__).parent
SR = 48000


def _env(n, a=0.002, d=0.1):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def _sine(f0, f1, dur, d=0.2, a=0.002):
    n = int(dur * SR)
    f = np.linspace(f0, f1, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * _env(n, a, d)


def _noise(dur, d=0.1, seed=0, smooth=1):
    rs = np.random.RandomState(seed)
    x = rs.normal(0, 1, int(dur * SR))
    if smooth > 1:
        x = np.convolve(x, np.ones(smooth) / smooth, "same") * np.sqrt(smooth)
    return x * _env(len(x), 0.002, d)


def P(*parts):
    """sum of (gain, signal) of different lengths"""
    n = max(len(x) for _, x in parts)
    out = np.zeros(n)
    for g, x in parts:
        out[:len(x)] += g * x
    return out


def sound(kind, k):
    if kind == "tick":
        return P((0.5, _sine(2100, 1700, 0.05, 0.012)), (0.25, _noise(0.02, 0.004, k)))
    if kind == "soft":
        return 0.18 * _sine(1300, 1200, 0.05, 0.015)
    if kind == "count":
        return 0.22 * _sine(880, 880, 0.12, 0.05)
    if kind == "count_hi":
        return P((0.38, _sine(1320, 1320, 0.25, 0.09)), (0.15, _sine(660, 660, 0.25, 0.09)))
    if kind == "beat":
        a = _sine(70, 45, 0.2, 0.06)
        out = np.zeros(int(0.4 * SR)); out[:len(a)] += a; s = int(0.17 * SR); out[s:s + len(a)] += 0.7 * a
        return 0.85 * out
    if kind == "boom":
        return P((0.95, _sine(62, 30, 1.4, 0.45)), (0.35, _noise(0.6, 0.08, k, 30)))
    if kind == "land":
        metal = sum(_sine(f, f * 0.98, 0.9, 0.25) for f in (523, 811, 1187, 1730)) / 4
        return P((0.9, _sine(58, 32, 1.4, 0.5)), (0.45, metal), (0.3, _noise(0.3, 0.05, k, 8)))
    if kind == "stamp":
        return P((0.8, _sine(110, 60, 0.35, 0.09)), (0.4, _noise(0.08, 0.02, k, 4)))
    if kind == "whoosh":
        n = _noise(0.6, 10, k, 40)
        t = np.arange(len(n)) / SR
        return 0.5 * n * np.sin(np.pi * np.clip(t / 0.6, 0, 1)) ** 2
    if kind == "rise":
        n = _noise(0.75, 10, k, 20)
        t = np.arange(len(n)) / SR
        return 0.45 * n * (t / 0.75) ** 2 + 0.3 * _sine(180, 900, 0.75, 10) * (t / 0.75) ** 2
    if kind == "glitch":
        n = _noise(0.18, 0.08, k, 2)
        sq = np.sign(np.sin(2 * np.pi * 180 * np.arange(len(n)) / SR))
        return 0.35 * n * sq * _env(len(n), 0.001, 0.06)
    if kind == "key":
        return P((0.35, _sine(1480, 1480, 0.12, 0.05)), (0.2, _noise(0.02, 0.005, k, 3)))
    if kind == "ok":
        return P((0.3, _sine(988, 988, 0.5, 0.18)), (0.3, np.concatenate([np.zeros(int(0.09 * SR)), _sine(1318, 1318, 0.5, 0.2)])))
    if kind == "type":
        return P((0.5, _noise(0.04, 0.008, k, 2)), (0.3, _sine(300, 200, 0.05, 0.015)))
    if kind == "glass":
        return P((0.4, sum(_sine(f, f, 0.6, 0.12) for f in (2793, 3520, 4186)) / 3), (0.4, _noise(0.12, 0.03, k, 1)))
    return np.zeros(1)


def ui_track(path):
    ticks = json.load(open(HERE / "assets" / "ticks.json"))
    ticks += [[B.STORY0, "boom"]]
    out = np.zeros(int(B.TOTAL * SR) + SR)
    for k, (t, kind) in enumerate(ticks):
        s = sound(kind, k)
        i = int(t * SR)
        out[i:i + len(s)] += s[: len(out) - i]
    out = np.tanh(out * 0.9) * 0.9
    with wave.open(str(path), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype("<i2").tobytes())


def run():
    S = B.S
    ui_track(HERE / "assets" / "ui.wav")
    ms = lambda t: int(round(t * 1000))
    TOTAL = B.TOTAL
    ins, fl, labels = [], [], []

    def add(file, a, b, gain, t, extra=""):
        ins.extend(["-i", f"assets/{file}"])
        k = ins.count("-i") - 1
        fl.append(f"[{k}]atrim={a}:{b},asetpts=PTS-STARTPTS{extra},volume={gain}dB,adelay={ms(t)}|{ms(t)}[a{k}]")
        labels.append(f"[a{k}]")

    def bed(file, gain_expr, loops=2):
        ins.extend(["-stream_loop", str(loops), "-i", f"assets/{file}"])
        k = ins.count("-i") - 1
        fl.append(f"[{k}]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,volume='{gain_expr}':eval=frame,afade=t=in:d=0.4[a{k}]")
        labels.append(f"[a{k}]")

    for a, b, f in B.SEGS:
        add("vo_take1.mp3", a, b, 5, f, ",afade=t=in:d=0.02")
    add("vo_hook.mp3", 0, 2.2, 5, B.HOOK_VO, ",afade=t=in:d=0.02")
    # breakout: cracks, alarm, flicker, shatter
    add("sfx_crack.mp3", 0, 2.5, 4, B.CRACK_T - 0.02)
    add("sfx_crack.mp3", 0, 2.0, 2, B.CRACK_T + 1.18)
    add("sfx_crack.mp3", 0, 1.5, 3, B.CRACK_T + 1.58)
    add("sfx_alarm.mp3", 0, 3.4, 0, B.CRACK_T + 0.2, ",afade=t=out:st=2.8:d=0.6")
    add("sfx_light2.mp3", 3.85, 5.0, 0, B.CRACK_T)
    add("sfx_shatter.mp3", 0, 3.0, 4, B.SHATTER_T - 0.03)
    # beds: lab hum all the time; music loud in the opening, under the voice in the story, gone in the silence
    q0, q1 = S(16.08), S(20.4)
    bed("sfx_lab.mp3", f"if(lt(t,{B.STORY0}),0.55,if(lt(t,{q0}),0.9,if(lt(t,{q1}),1.2,0.9)))")
    bed("music_drone.mp3", f"if(lt(t,{B.STORY0}),1.4,if(lt(t,{q0}),0.6,if(lt(t,{q1}),0.06,if(lt(t,{B.END_SHOT_END}),0.7,1.0))))")
    # story
    add("sfx_alarm.mp3", 0, 2.0, -12, S(14.2), ",afade=t=out:st=1.4:d=0.6")
    for tc in B.CRACK_TIMES:
        add("sfx_crack.mp3", 0, 1.6, 2, S(tc) - 0.02)
    add("sfx_sting2.mp3", 0, 3, -2, S(28.2))       # he stands at the end of the corridor
    add("sfx_light1.mp3", 4.08, 5.5, -2, S(17.0))
    add("sfx_door.mp3", 0, 3, 3, S(34.85))
    add("sfx_sting1.mp3", 0, 3, -3, S(39.7))       # glass behind you
    add("sfx_sting4.mp3", 0, 3, 0, S(42.45))       # his eyes ignite outside your dome
    ins.extend(["-i", "assets/ui.wav"])
    k = ins.count("-i") - 1
    fl.append(f"[{k}]volume=0dB[a{k}]"); labels.append(f"[a{k}]")
    fl.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{TOTAL},"
              f"afade=t=out:st={TOTAL - 0.6}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[out]", "-c:a", "aac", "-b:a", "192k", "assets/mix.m4a"]
    subprocess.run(cmd, check=True, cwd=HERE)
    print("mix ok", TOTAL)
