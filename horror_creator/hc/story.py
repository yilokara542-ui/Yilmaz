"""Story-Datei laden und Zeitangaben auflösen (reines Python, läuft in Blender UND in den ffmpeg-Skripten).

Zeitangaben in der Story:
  3.2                       -> Sekunde 3.2 im Film
  {"w": "Kichern"}          -> Start des Worts (erstes Vorkommen) in der Sprecherspur + VO-Versatz
  {"w": "die", "n": 2}      -> zweites Vorkommen
  {"we": "Licht."}          -> Ende des Worts
  {"w": "...", "d": -0.2}   -> plus Versatz in Sekunden
  {"shot": "s3"}            -> Start der Einstellung s3 ({"shot_end": "s3"} = deren Ende)
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _norm(w):
    return re.sub(r"[^\wäöüß]", "", w.lower())


class Story:
    def __init__(self, path):
        self.path = os.path.abspath(path)
        self.dir = os.path.dirname(self.path)
        with open(path, encoding="utf-8") as fh:
            self.d = json.load(fh)
        self.fps = self.d.get("fps", 30)
        vo = self.d.get("vo", {})
        self.vo_offset = vo.get("offset", 0.0)
        self.words = []
        if vo.get("words"):
            with open(self.asset(vo["words"]), encoding="utf-8") as fh:
                self.words = [tuple(w) for w in json.load(fh)["words"]]
        # Sprecherspur in Abschnitten: [[quelle_von, quelle_bis, film_start], ...] – Schnitte nur in gemessenen
        # Atempausen; die Lücken dazwischen geben Platz für Handlung ohne Sprache.  Wortzeiten werden in Filmzeit
        # umgerechnet (vo_offset ist dann 0).
        self.segments = [tuple(x) for x in vo.get("segments", [])]
        if self.segments:
            mapped = []
            for w, a, b in self.words:
                seg = next(sg for sg in self.segments if sg[0] <= a < sg[1])
                mapped.append((w, seg[2] + a - seg[0], seg[2] + min(b, seg[1]) - seg[0]))   # Wortende nie über den Schnitt
            self.words = mapped
            self.vo_offset = 0.0
        self._shots = {s["id"]: s for s in self.d["shots"]}

    def src_to_film(self, t, end=False):
        for a, b, f0 in self.segments:
            if a <= t < b or (end and a < t <= b):
                return f0 + (t - a)
        raise ValueError(f"Zeit {t} liegt in keinem Sprecher-Abschnitt")

    def asset(self, rel):
        for base in (self.dir, ROOT):
            p = os.path.join(base, rel)
            if os.path.exists(p):
                return p
        return os.path.join(ROOT, rel)

    # --- Zeit
    def _word(self, w, n=1):
        k = 0
        for t in self.words:
            if _norm(t[0]) == _norm(w):
                k += 1
                if k == n:
                    return t
        raise KeyError(f"Wort '{w}' ({n}.) nicht in der Sprecherspur")

    def t(self, spec):
        if spec is None:
            return None
        if isinstance(spec, (int, float)):
            return float(spec)
        d = spec.get("d", 0.0)
        if "i" in spec:                         # Wort über seinen Index in der Wortliste (eindeutig)
            return self.vo_offset + self.words[spec["i"]][1] + d
        if "ie" in spec:
            return self.vo_offset + self.words[spec["ie"]][2] + d
        if "w" in spec:
            return self.vo_offset + self._word(spec["w"], spec.get("n", 1))[1] + d
        if "we" in spec:
            return self.vo_offset + self._word(spec["we"], spec.get("n", 1))[2] + d
        if "shot" in spec:
            return self.t(self._shots[spec["shot"]]["start"]) + d
        if "shot_end" in spec:
            return self.shot_end(spec["shot_end"]) + d
        raise ValueError(spec)

    def f(self, spec):
        """Zeitangabe -> Bildnummer (Bild 1 = Sekunde 0)."""
        return int(round(self.t(spec) * self.fps)) + 1

    def shot_end(self, sid):
        ids = [s["id"] for s in self.d["shots"]]
        i = ids.index(sid)
        if "end" in self._shots[sid]:
            return self.t(self._shots[sid]["end"])
        if i + 1 < len(ids):
            return self.t(self._shots[ids[i + 1]]["start"])
        return self.duration

    @property
    def duration(self):
        return float(self.d["duration"])

    @property
    def frames(self):
        return int(round(self.duration * self.fps))

    def shot_ranges(self):
        out = []
        for s in self.d["shots"]:
            f0 = self.f(s["start"])
            f1 = int(round(self.shot_end(s["id"]) * self.fps))
            out.append((s, f0, f1))
        return out
