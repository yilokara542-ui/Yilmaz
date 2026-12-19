"""Ton für KAMMERWELT Serie m07 Folge 2 v3 (Kammerwand, Wald, EINE Sprachaufnahme vo_kw2.mp3, bewusste Stille-Fenster aus plan["silence"]). Liest assets/plan.json (Sprachplatzierung + Effektplan aus build.py) und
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
    if kind == "static":          # THE STATIC: kurzer Rausch-Stoß (Bildfehler-Sprung), oben und unten beschnitten
        n = int(0.42 * SR); t = np.arange(n) / SR
        r = np.random.default_rng(k + 100).standard_normal(n)
        r = r - np.convolve(r, np.ones(9) / 9, mode="same")
        chop = (np.sin(2 * np.pi * 37 * t) > -0.2).astype(float)
        return 0.22 * r * chop * np.minimum(1, t / 0.01) * np.exp(-t * 5)
    if kind == "spark":           # Funken: knisternde Einzelklicks
        n = int(0.5 * SR); out = np.zeros(n)
        rng = np.random.default_rng(k + 200)
        for _ in range(14):
            i = rng.integers(0, n - 400)
            out[i:i + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 40) * rng.uniform(0.2, 0.6)
        return 0.6 * out
    if kind == "hv":              # Hochspannung am geerdeten Mast: Brummen 50 Hz + Obertöne + Knistern, 2,4 s
        n = int(2.4 * SR); t = np.arange(n) / SR
        hum = sum(np.sin(2 * np.pi * 50 * h * t) / h for h in (1, 2, 3, 5, 7))
        r = np.random.default_rng(k + 300).standard_normal(n) * (np.random.default_rng(k + 301).random(n) > 0.995)
        env = np.minimum(1, t / 0.03) * np.minimum(1, (2.4 - t) / 0.5)
        return env * (0.16 * hum + 0.5 * np.convolve(r, np.exp(-np.arange(200) / 30), mode="same"))
    if kind == "radio":           # Funkgerät: bandbegrenztes Rauschen, zerhackt, 1,1 s
        n = int(1.1 * SR); t = np.arange(n) / SR
        r = np.random.default_rng(k + 400).standard_normal(n)
        r = np.convolve(r, np.ones(6) / 6, mode="same") - np.convolve(r, np.ones(60) / 60, mode="same")
        chop = 0.5 + 0.5 * (np.sin(2 * np.pi * 9 * t + np.sin(2 * np.pi * 3 * t)) > 0)
        return 0.35 * r * chop * np.minimum(1, t / 0.02) * np.minimum(1, (1.1 - t) / 0.2)
    if kind == "pop":             # Laterne platzt: Knall + Glas-Klirren
        n = int(0.5 * SR); t = np.arange(n) / SR
        r = np.random.default_rng(k + 500).standard_normal(n)
        out = 0.7 * r * np.exp(-t * 30)
        g = M4._sine(3200, 2600, 0.4, 0.15)
        out[: len(g)] += 0.25 * g[:n]
        return out
    if kind == "clank":           # Lampe schlägt an den Stahlmast
        a, b = M4._sine(820, 760, 0.5, 0.35), M4._sine(1460, 1400, 0.5, 0.25)
        m = min(len(a), len(b))
        return 0.5 * a[:m] + 0.3 * b[:m]
    if kind == "write":           # Kreide/Stift (Handschrift erscheint)
        n = int(1.4 * SR); t = np.arange(n) / SR
        r = np.random.default_rng(k + 600).standard_normal(n)
        return 0.05 * r * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * t) ** 2)
    if kind == "wood":            # wet planks creak
        return 0.5 * M4._sine(140, 95, 0.5, 0.18) * (1 + 0.5 * np.sin(np.arange(int(0.5 * SR)) / SR * 2 * np.pi * 23))
    if kind == "scan":            # Scanner-Strahl: steigender Sweep mit Flattern
        n = int(0.9 * SR); t = np.arange(n) / SR
        f = 300 + 900 * t / 0.9
        env = np.sin(np.pi * t / 0.9) ** 2 * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * t))
        return 0.11 * env * np.sin(2 * np.pi * np.cumsum(f) / SR)
    if kind == "breath":          # Atmen der Kreatur: tiefes, gefiltertes Rauschen, ein Zug ein, einer aus
        n = int(1.6 * SR); t = np.arange(n) / SR
        r = np.random.default_rng(k).standard_normal(n)
        r = np.convolve(r, np.ones(60) / 60, mode="same")
        env = np.where(t < 0.7, np.sin(np.pi * t / 1.4), 0) + np.where(t >= 0.8, np.sin(np.pi * (t - 0.8) / 1.6) * 0.8, 0)
        return 0.9 * env * r * (1 + 0.3 * np.sin(2 * np.pi * 55 * t))
    if kind == "hum":             # UV-Röhre: leises Summen mit Flattern
        n = int(1.2 * SR); t = np.arange(n) / SR
        env = np.minimum(1, t / 0.05) * np.exp(-t * 1.2)
        return 0.06 * env * (np.sin(2 * np.pi * 120 * t) + 0.5 * np.sin(2 * np.pi * 240 * t)) * (1 + 0.3 * np.sin(2 * np.pi * 9 * t))
    if kind == "click":           # Schalter / Stromausfall
        return M4.P((0.5, M4._sine(2200, 900, 0.03, 0.01)))
    if kind == "thud":            # schwerer Aufprall
        return 0.9 * M4._sine(90, 40, 0.35, 0.2)
    if kind == "splash_soft":     # leises Plätschern (Bach im Dunkeln)
        n = int(0.9 * SR); t = np.arange(n) / SR
        r = np.random.default_rng(k + 700).standard_normal(n)
        r = np.convolve(r, np.ones(8) / 8, mode="same") - np.convolve(r, np.ones(80) / 80, mode="same")
        return 0.25 * r * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t) ** 2) * np.sin(np.pi * t / 0.9)
    if kind == "drip":            # Tropfen: kurzer, fallender Ton mit Plopp
        return 0.35 * M4._sine(1900, 700, 0.12, 0.05)
    if kind == "lullaby":         # Wiegenlied, leise gesummt/Spieluhr: Sinustöne mit weichem Anschlag (synthetisch)
        notes = [(64, .6), (67, .6), (69, 1.2), (67, .6), (64, .6), (62, 1.2), (64, .6), (67, .6), (69, .6), (71, .6), (69, 1.2)]
        out = []
        for m, d in notes:
            n = int(d * SR); t = np.arange(n) / SR
            f = 440 * 2 ** ((m - 69) / 12)
            env = np.minimum(1, t / 0.04) * np.exp(-t * 1.6)
            out.append(0.12 * env * (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)))
        return np.concatenate(out)
    if kind == "orb":             # Seherkugel: Glasklingen mit Schweben (zwei verstimmte Sinus + Obertöne, langsames Abklingen)
        n = int(1.6 * SR); t = np.arange(n) / SR
        env = np.minimum(1, t / 0.01) * np.exp(-t * 2.2)
        return 0.16 * env * (np.sin(2 * np.pi * 1318 * t) + 0.8 * np.sin(2 * np.pi * 1324 * t) + 0.3 * np.sin(2 * np.pi * 2637 * t)) * (0.8 + 0.2 * np.sin(2 * np.pi * 5 * t))
    if kind in ("skitter", "skitter_soft"):   # Crawler: schnelles Klicken vieler Beine (kurze Klicks, unregelmäßig)
        rng = np.random.default_rng(k + 300)
        dur = 0.9 if kind == "skitter" else 0.45
        out = np.zeros(int(dur * SR))
        tt = 0.0
        while tt < dur - 0.02:
            i = int(tt * SR); m = int(0.006 * SR)
            click = rng.standard_normal(m) * np.exp(-np.arange(m) / (0.0015 * SR))
            out[i:i + m] += click
            tt += rng.uniform(0.018, 0.045)
        out = np.convolve(out, [1, -0.9], mode="same")
        return (0.32 if kind == "skitter" else 0.18) * out * np.minimum(1, np.linspace(1.4, 0, len(out)) + 0.3)
    if kind == "thud_soft":       # Schritt auf Waldboden: tiefer, kurzer Schlag
        return 0.45 * M4._sine(90, 45, 0.12, 0.08)
    if kind == "glass":           # Kugel-Bild zerspringt: heller Glasriss
        rng = np.random.default_rng(k + 900)
        n = int(0.5 * SR); t = np.arange(n) / SR
        r = rng.standard_normal(n); r = r - np.convolve(r, np.ones(6) / 6, mode="same")
        return 0.3 * r * np.exp(-t * 9) + 0.1 * np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 6)
    if kind == "rustle_soft":     # Schuhe ausziehen: leises Rascheln
        rng = np.random.default_rng(k + 1200)
        n = int(0.5 * SR); t = np.arange(n) / SR
        r = np.convolve(rng.standard_normal(n), np.ones(30) / 30, mode="same")
        return 0.25 * r * np.sin(np.pi * t / 0.5)
    if kind in ("rustle", "rattle", "sting", "crack", "shatter", "alarm", "splash", "run", "silence", "whine_end", "door"):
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

    FX = {"": "", "radio": ",highpass=f=450,lowpass=f=2900,acrusher=bits=10:mix=0.25,volume=2dB",
          "whisper": ",highpass=f=600,lowpass=f=2600,volume=1dB"}
    for a, b, f, fx, src in vo:
        add(src, a, b, 4, f, FX[fx] + ",afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.04" % (b - a - 0.04))
    for file, a, b, t, g, fx in plan["sfx"]:
        add(file, a, b, g, t, fx)

    def win(name, level):
        ws = plan["beds"][name]
        if not ws:
            return "0"
        return "+".join(f"{level}*between(t,{a},{b})" for a, b in ws)
    sil = "+".join(f"between(t,{a},{b})" for a, b in plan.get("silence", [])) or "0"
    duck = f"(1-0.7*({sil}))"          # bewusste Stille vor Überraschungen: Atmo fast weg (nicht ganz)
    bed("sfx_lab.mp3", f"({win('lab', 0.8)})*{duck}")
    bed("sfx_forest.mp3", f"({win('forest', 1.4)})*{duck}")
    bed("sfx_station.mp3", win("station", 1.2), loops=3)
    # dynamische Musik: Kurve aus plan["music"], unter der Stimme auf 45 % (die Stimme wird nie verdeckt)
    curve = "+".join(f"between(t,{a},{b})*({la}+({lb}-{la})*(t-{a})/{max(0.01, b - a)})" for a, b, la, lb in plan["music"])
    speak = "+".join(f"between(t,{f},{f + b - a})" for a, b, f, _, _s in vo)
    bed("music_drone.mp3", f"({curve})*if(gt({speak},0),0.45,1)")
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
