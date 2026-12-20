"""Sprecher (TTS) und Soundeffekte erzeugen – ElevenLabs-API oder lokaler Testmodus.

  python3 scripts/audio_gen.py tts "Text ..." assets/<id>/vo.mp3 assets/<id>/words.json
  python3 scripts/audio_gen.py sfx "Beschreibung ..." assets/<id>/sfx_x.mp3 --seconds 3

Umgebungsvariablen:
  ELEVENLABS_API_KEY   Pflicht für echte Generierung (kostenpflichtig, Credits). Ohne Schlüssel: TESTMODUS.
  ELEVENLABS_VOICE_ID  Stimme (Standard: Viktor, UWIS1FSyElVr3TaO2JYD – die Serienstimme)
  ELEVENLABS_MODEL     TTS-Modell (Standard: eleven_multilingual_v2)

Verwendete, öffentlich dokumentierte Endpunkte:
  POST https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps   (Audio + Zeichen-Zeiten)
  POST https://api.elevenlabs.io/v1/sound-generation                            (Soundeffekte)

TESTMODUS (kein Schlüssel): schreibt eine stille Spur mit geschätzten Wortzeiten (2,36 Wörter/s, wie Viktor)
und markiert sie in words.json mit "testmode": true. Damit laufen Render, Untertitel und Schnitt komplett
durch – es ist aber KEINE echte Stimme. Jede Generierung kostet Credits: nie zum "Nachbessern" wiederholen.
"""
import base64
import json
import os
import re
import subprocess
import sys

API = "https://api.elevenlabs.io/v1"
WPS = 2.36


def _key():
    return os.environ.get("ELEVENLABS_API_KEY")


def _words_from_alignment(al):
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, a, b = [], "", None, None
    for c, s, e in zip(chars, st, en):
        if c.isspace():
            if cur:
                words.append([cur, a, b])
            cur, a = "", None
            continue
        if a is None:
            a = s
        cur += c
        b = e
    if cur:
        words.append([cur, a, b])
    # Regie-Tags wie [flüsternd] nie in die Untertitel
    return [w for w in words if not re.match(r"^\[.*\]?$|^.*\]$", w[0])]


def tts(text, out_mp3, out_words):
    os.makedirs(os.path.dirname(os.path.abspath(out_mp3)), exist_ok=True)
    key = _key()
    if not key:
        words, t = [], 0.3
        clean = re.sub(r"\[[^\]]*\]", "", text).split()
        for w in clean:
            d = max(0.18, len(w) / 13.0)
            words.append([w, round(t, 3), round(t + d, 3)])
            t += 1.0 / WPS + (0.35 if re.search(r"[.!?]$", w) else 0.0)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{t + 0.3:.2f}",
                        "-c:a", "libmp3lame", out_mp3], check=True)
        json.dump({"source": "TESTMODUS: keine echte Stimme (ELEVENLABS_API_KEY fehlt)", "testmode": True, "words": words},
                  open(out_words, "w", encoding="utf-8"), ensure_ascii=False)
        print(f"[audio_gen] TESTMODUS – stille Spur {t:.1f}s, geschätzte Wortzeiten -> {out_words}")
        return
    import requests
    voice = os.environ.get("ELEVENLABS_VOICE_ID", "UWIS1FSyElVr3TaO2JYD")
    model = os.environ.get("ELEVENLABS_MODEL", "eleven_multilingual_v2")
    r = requests.post(f"{API}/text-to-speech/{voice}/with-timestamps", headers={"xi-api-key": key},
                      json={"text": text, "model_id": model}, timeout=180)
    r.raise_for_status()
    j = r.json()
    open(out_mp3, "wb").write(base64.b64decode(j["audio_base64"]))
    words = _words_from_alignment(j["alignment"])
    json.dump({"source": f"ElevenLabs {model}, voice {voice}, 1 Take", "words": words}, open(out_words, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"[audio_gen] {out_mp3} ({len(words)} Wörter)")


def sfx(prompt, out_mp3, seconds=None):
    os.makedirs(os.path.dirname(os.path.abspath(out_mp3)), exist_ok=True)
    key = _key()
    if not key:
        d = seconds or 2.0
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anoisesrc=d={d}:c=pink:a=0.02",
                        "-af", "afade=t=out:st=%.2f:d=0.3" % max(0, d - 0.3), "-c:a", "libmp3lame", out_mp3], check=True)
        print(f"[audio_gen] TESTMODUS – Platzhalter-Rauschen {d}s für '{prompt[:40]}…' (kein echter Effekt)")
        return
    import requests
    body = {"text": prompt}
    if seconds:
        body["duration_seconds"] = seconds
    r = requests.post(f"{API}/sound-generation", headers={"xi-api-key": key}, json=body, timeout=180)
    r.raise_for_status()
    open(out_mp3, "wb").write(r.content)
    print(f"[audio_gen] {out_mp3}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "tts":
        tts(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "sfx":
        sec = float(sys.argv[sys.argv.index("--seconds") + 1]) if "--seconds" in sys.argv else None
        sfx(sys.argv[2], sys.argv[3], sec)
    else:
        sys.exit(__doc__)
