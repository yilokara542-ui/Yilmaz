"""Qualitätsprüfung eines fertigen MP4 gegen die Produktionsregeln. Schreibt renders/<id>/qa/report.json + Kontaktbogen.

  python3 scripts/qa.py stories/<id>.json [exports/<id>.mp4]

Prüft: Auflösung 1080x1920, 30 fps, H.264 + AAC, Länge = Story, Lautheit (-16..-12 LUFS), True Peak < -1 dBTP,
Dekodierfehler, unerwartete Schwarzbilder, eingefrorene Bilder > 1 s, Stille > 0.8 s außerhalb geplanter Stille,
Untertitel (max. Wörter, Mindestdauer), Gesamtlänge 60–120 s (bei Pilot-/Testszenen nur Hinweis).
"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hc.story import ROOT, Story  # noqa: E402
import assemble  # noqa: E402


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def main():
    story = Story(sys.argv[1])
    sid = story.d["id"]
    mp4 = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "exports", f"{sid}.mp4")
    qdir = os.path.join(ROOT, "renders", sid, "qa")
    os.makedirs(qdir, exist_ok=True)
    res = {"file": os.path.relpath(mp4, ROOT), "checks": []}

    def check(name, ok, info, level="FEHLER"):
        res["checks"].append({"check": name, "ok": bool(ok), "info": info, "level": "OK" if ok else level})

    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", mp4]).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    a = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    dur = float(pr["format"]["duration"])
    check("Auflösung 1080x1920", (v["width"], v["height"]) == (1080, 1920), f"{v['width']}x{v['height']}")
    check("30 fps", v["r_frame_rate"] == "30/1", v["r_frame_rate"])
    check("H.264", v["codec_name"] == "h264", v["codec_name"])
    check("AAC-Ton", bool(a) and a[0]["codec_name"] == "aac", a[0]["codec_name"] if a else "kein Ton")
    check("Länge = Story", abs(dur - story.duration) < 0.1, f"{dur:.2f}s (Story {story.duration}s)")
    pilot = "pilot" in sid
    check("Videolänge 60–120 s", 60 <= dur <= 120, f"{dur:.1f}s" + (" – Pilotszene, kein ganzes Video" if pilot else ""),
          "HINWEIS" if pilot else "FEHLER")
    err = run(["ffmpeg", "-v", "error", "-i", mp4, "-f", "null", "-"]).stderr.strip()
    check("Dekodierfehler", not err, err[:300] or "keine")
    eb = run(["ffmpeg", "-nostats", "-i", mp4, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"]).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)[-1])
    check("Lautheit -16..-12 LUFS", -16 <= I <= -12, f"{I} LUFS")
    check("True Peak < -1 dBTP", tp < -1.0, f"{tp} dBTP")
    # Schwarzbilder: nur in Karten mit black=true erlaubt
    allowed = [(story.t(c["at"]) - 0.2, story.t(c["until"]) + 0.1) for c in story.d.get("cards", []) if c.get("black")]
    bd = run(["ffmpeg", "-i", mp4, "-vf", "blackdetect=d=0.1:pix_th=0.06", "-an", "-f", "null", "-"]).stderr
    blacks = [(float(x), float(y)) for x, y in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bd)]
    bad = [b for b in blacks if not any(b[0] >= lo and b[1] <= hi for lo, hi in allowed)]
    check("keine ungeplanten Schwarzbilder", not bad, f"{blacks}")
    fz = run(["ffmpeg", "-i", mp4, "-vf", "freezedetect=n=0.001:d=1.0", "-an", "-f", "null", "-"]).stderr
    frz = re.findall(r"freeze_start: ([\d.]+)", fz)
    frz_bad = [float(x) for x in frz if not any(lo <= float(x) <= hi for lo, hi in allowed)]
    check("keine Standbilder > 1 s", not frz_bad, f"Standbild ab {frz_bad}" if frz_bad else "keine")
    sil_plan = [(story.t(x) - 0.1, story.t(y) + 0.3) for x, y in story.d.get("audio", {}).get("silence", [])]
    sd = run(["ffmpeg", "-i", mp4, "-af", "silencedetect=n=-45dB:d=0.8", "-vn", "-f", "null", "-"]).stderr
    sils = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", sd)]
    sil_bad = [s for s in sils if not any(lo <= s <= hi for lo, hi in sil_plan)]
    check("keine Tonlöcher > 0.8 s", not sil_bad, f"{sil_bad}" if sil_bad else "keine")
    wj = story.d.get("vo", {}).get("words")
    tm = bool(wj) and json.load(open(story.asset(wj), encoding="utf-8")).get("testmode", False)
    check("echte Sprecherstimme (kein Testmodus)", not tm, "TESTMODUS-Spur" if tm else "ok")
    groups = assemble.caption_groups(story)
    mx = story.d.get("subtitles", {}).get("max_words", 4)
    long_g = [" ".join(w[0] for w in g) for g in groups if len(g) > mx]
    check(f"Untertitel max. {mx} Wörter", not long_g, f"{len(groups)} Einblendungen" + (f", zu lang: {long_g}" if long_g else ""))
    short = [" ".join(w[0] for w in g) for g in groups if (g[-1][2] - g[0][1]) < 0.3]
    check("Untertitel lesbar (>= 0.3 s gesprochen)", not short, f"{short}" if short else "ok", "HINWEIS")
    # Kontaktbogen: Mitte jeder Einstellung
    shots = story.shot_ranges()
    tiles = []
    for k, (sh, f0, f1) in enumerate(shots):
        t = ((f0 + f1) / 2 - 1) / story.fps
        p = os.path.join(qdir, f"shot_{k + 1:02d}_{sh['id']}.jpg")
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1", "-vf", "scale=270:480", p])
        tiles.append(p)
    sheet = os.path.join(qdir, "contact.jpg")
    cols = min(len(tiles), 7)
    args = sum((["-i", t] for t in tiles), [])
    run(["ffmpeg", "-y", "-loglevel", "error"] + args + ["-filter_complex", f"hstack=inputs={cols}" if cols > 1 else "null", sheet])
    res["contact_sheet"] = os.path.relpath(sheet, ROOT)
    res["passed"] = all(c["ok"] or c["level"] == "HINWEIS" for c in res["checks"])
    with open(os.path.join(qdir, "report.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1)
    for c in res["checks"]:
        print(f"  [{c['level']:7}] {c['check']}: {c['info']}")
    print("QA BESTANDEN" if res["passed"] else "QA NICHT BESTANDEN")
    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()
