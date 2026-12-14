#!/usr/bin/env python3
"""Generates index.html (HyperFrames composition) for episode 02 – Kuchisake-Onna.

Run:  python3 build.py   (reads assets/words.json, writes index.html)
"""
import json, re, html
from pathlib import Path

HERE = Path(__file__).parent
END = 86.6  # total length in seconds

# (start, end, kind, image, kenburns-variant)
SHOTS = [
    (0.0, 1.7, "img", "s01", "in"),
    (1.7, 3.6, "img", "s02", "push"),
    (3.6, 5.1, "img", "s03", "in"),
    (5.1, 6.4, "img", "s04", "slam"),
    (6.4, 7.9, "card", None, None),
    (7.9, 10.7, "img", "s05", "out"),
    (10.7, 15.7, "title", "s06", "out"),
    (15.7, 18.1, "img", "s07", "left"),
    (18.1, 20.5, "img", "s08", "push"),
    (20.5, 22.6, "img", "s09", "in"),
    (22.6, 25.3, "img", "s10", "in"),
    (25.3, 28.8, "img", "s11", "right"),
    (28.8, 31.4, "img", "s12", "in"),
    (31.4, 33.4, "img", "s13", "out"),
    (33.4, 36.8, "img", "s14", "push"),
    (36.8, 39.6, "img", "s15", "left"),
    (39.6, 42.8, "img", "s16", "in"),
    (42.8, 46.3, "img", "s17", "right"),
    (46.3, 50.0, "img", "s18", "slam"),
    (50.0, 53.7, "img", "s19", "in"),
    (53.7, 56.6, "img", "s20", "push"),
    (56.6, 59.3, "img", "s21", "in"),
    (59.3, 61.6, "img", "s22", "push"),
    (61.6, 63.9, "img", "s23", "in"),
    (63.9, 67.8, "img", "s24", "out"),
    (67.8, 70.3, "img", "s25", "right"),
    (70.3, 73.4, "img", "s26", "out"),
    (73.4, 76.2, "img", "s26", "tight"),
    (76.2, 78.7, "img", "s27", "push"),
    (78.7, 81.3, "img", "s03", "in"),
    (81.3, 82.7, "card", None, None),
    (82.7, 85.0, "img", "s28", "in"),
    (85.0, END, "img", "s29", "scare"),
]

# Ken Burns presets: (from, to) as dicts for gsap
KB = {
    "in":    ({"scale": 1.04, "x": 0, "y": 0},   {"scale": 1.16, "x": 0, "y": -20}),
    "out":   ({"scale": 1.18, "x": 0, "y": 10},  {"scale": 1.04, "x": 0, "y": 0}),
    "left":  ({"scale": 1.14, "x": 50, "y": 0},  {"scale": 1.14, "x": -50, "y": 0}),
    "right": ({"scale": 1.14, "x": -50, "y": 0}, {"scale": 1.14, "x": 50, "y": 0}),
    "push":  ({"scale": 1.06, "x": 0, "y": 40},  {"scale": 1.18, "x": 0, "y": -30}),
    "slam":  ({"scale": 1.30, "x": 0, "y": 0},   {"scale": 1.10, "x": 0, "y": 0}),
    "tight": ({"scale": 1.45, "x": 0, "y": 60},  {"scale": 1.62, "x": 0, "y": 80}),
    "scare": ({"scale": 1.40, "x": 0, "y": 0},   {"scale": 1.05, "x": 0, "y": 0}),
}

KEYWORDS = {
    "JAPAN", "MASKE", "HÜBSCH", "FALSCHE", "KUCHISAKE-ONNA", "AUFGESCHLITZTEN",
    "MUND", "STRAßENECKEN", "MANTEL", "SCHWARZES", "WEIßE", "SCHERE", "SCHÖNSTE",
    "EIFERSÜCHTIGER", "OHR", "SCHÖN", "FRAGE", "1979", "ANGST", "LEHRER", "BEGLEITETEN",
    "WIRKLICH", "NEIN", "TÖTET", "SOFORT", "JA", "JETZT", "WEGRENNEN", "VOR", "OKAY",
    "VERWIRRT", "FLIEHEN", "WORT", "POMADE", "DREIMAL", "ALLEIN", "NAHE", "NICHT",
    "FREUNDLICH",
}
# no captions while a card carries the text itself
NO_CAPTION = [(6.4, 7.9), (10.7, 15.7), (81.3, 82.7)]


def load_words():
    raw = json.load(open(HERE / "assets/words.json"))["words"]
    out = []
    skip_tag = False
    for w in raw:
        t = w["text"].strip()
        if t.startswith("["):
            skip_tag = not t.endswith("]")
            continue
        if skip_tag:
            skip_tag = not t.endswith("]")
            continue
        if "kɯtɕisake" in t:
            out.append({"text": "Kuchisake-Onna.", "start": w["start"], "end": 12.88})
            continue
        if t.startswith("onna/"):
            continue
        out.append({"text": t, "start": w["start"], "end": w["end"]})
    return out


def blocked(t):
    return any(a - 0.05 <= t < b for a, b in NO_CAPTION)


def group(words):
    groups, cur, chars = [], [], 0
    for i, w in enumerate(words):
        if blocked(w["start"]):
            if cur:
                groups.append(cur); cur, chars = [], 0
            continue
        if cur and (len(cur) >= 3 or chars + len(w["text"]) > 17
                    or w["start"] - cur[-1]["end"] > 0.45):
            groups.append(cur); cur, chars = [], 0
        cur.append(w); chars += len(w["text"]) + 1
        if re.search(r"[.?!:,…]$", w["text"]):
            groups.append(cur); cur, chars = [], 0
    if cur:
        groups.append(cur)
    return groups


def norm(t):
    return re.sub(r"[.,?!:…]", "", t).upper()


def r(x):
    return round(x, 3)


def image_fit(img):
    from PIL import Image
    im = Image.open(HERE / f"assets/img/{img}.png").convert("RGB")
    w, h = im.size
    g = im.convert("L")
    b = 1.0
    for y in range(h - 1, 0, -4):
        row = [g.getpixel((x, y)) for x in range(0, w, 8)]
        if max(row) - min(row) > 25:
            b = y / h
            break
    col = im.getpixel((w // 2, h - 3))
    return b, "#%02x%02x%02x" % col


def fit_html(img):
    b, col = image_fit(img)
    if b >= 0.95:
        return f'<img src="assets/img/{img}.png" alt="">'
    sc = min(1.0 / (b + 0.04), 1.3)
    top = round((b - 0.09) * 100, 1)
    return (f'<div class="fit" style="transform: scale({sc:.3f}); background:{col}">'
            f'<img src="assets/img/{img}.png" alt="">'
            f'<div class="fade" style="top:{top}%; background: linear-gradient(to bottom, {col}00 0%, {col} 100%)"></div></div>')


TITLE_HTML = ('<div class="title-wrap">'
              '<div class="t-kicker">JAPAN&nbsp;·&nbsp;LEGENDE</div>'
              '<div class="t-name">KUCHISAKE-ONNA</div>'
              '<div class="t-line"></div>'
              '<div class="t-sub">Die Frau mit dem<br>aufgeschlitzten Mund</div>'
              '</div>')


def title_js(sid, a):
    return [
        f'tl.fromTo("#{sid} .t-kicker",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},{r(a+0.15)});',
        f'tl.fromTo("#{sid} .t-name",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.9,ease:"power3.out"}},{r(a+1.0)});',
        f'tl.fromTo("#{sid} .t-line",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power2.out"}},{r(a+1.6)});',
        f'tl.fromTo("#{sid} .t-sub",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},13.3);',
    ]


# where to start inside a clip when one clip feeds two shots
MEDIA_START = {"s25": 0.0, "s07": 0.0, "s29": 3.3, "s28": 2.5, "s20": 1.0, "s22": 1.0, "s14": 0.0, "s18": 0.8}
DEFAULT_MS = 0.4


def build():
    words = load_words()
    groups = group(words)
    body, js = [], []

    # ---------- shots ----------
    for i, (a, b, kind, img, kb) in enumerate(SHOTS):
        sid = f"sh{i:02d}"
        dur = r(b - a)
        if kind == "card":
            body.append(
                f'<div id="{sid}" class="clip card" data-start="{a}" data-duration="{dur}" data-track-index="1">'
                f'<div class="card-in"><div class="cmd">ANTWORTE<br>NICHT.</div></div></div>')
            js.append(f'tl.fromTo("#{sid} .card-in",{{scale:1.18,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"power3.out"}},{a});')
            js.append(f'tl.to("#{sid} .card-in",{{scale:1.06,duration:{r(dur-0.22)},ease:"none"}},{r(a+0.22)});')
            js.append(f'tl.fromTo("#{sid} .cmd",{{opacity:0.55}},{{opacity:1,duration:0.06,repeat:3,yoyo:true,ease:"none"}},{r(a+0.25)});')
            continue
        vid = HERE / f"assets/vid/{img}.mp4"
        if vid.exists() and kind != "title_still":
            b_, col = image_fit(img)
            sc = 1.0 if b_ >= 0.95 else min(1.0 / (b_ + 0.04), 1.3)
            ms = MEDIA_START.get(img, DEFAULT_MS)
            if img == "s03" and a > 70:
                ms = 2.4
            if img == "s26" and kb == "tight":
                ms = 3.0
            body.append(
                f'<video id="{sid}" class="clip vid" src="assets/vid/{img}.mp4" muted playsinline '
                f'data-start="{a}" data-duration="{dur}" data-media-start="{ms}" data-track-index="1" '
                f'style="transform: scale({sc:.3f}); background:{col}"></video>')
            if b_ < 0.95:
                lo = round((b_ - 0.09) * sc * 100, 1)
                hi = round(min((b_ + 0.03) * sc, 1.0) * 100, 1)
                grad = f"linear-gradient(to bottom, {col}00 0%, {col}00 {lo}%, {col} {hi}%, {col} 100%)"
            else:
                grad = "none"
            extra = ""
            if kind == "title":
                extra = TITLE_HTML
            if kb == "scare":
                extra += '<div class="flash"></div>'
            body.append(
                f'<div id="{sid}o" class="clip ov" data-start="{a}" data-duration="{dur}" data-track-index="2">'
                f'<div class="fadeov" style="background:{grad}"></div><div class="vg"></div>{extra}</div>')
            if kind == "title":
                js.extend(title_js(f"{sid}o", a))
            if kb == "scare":
                js.append(f'tl.fromTo("#{sid}o .flash",{{opacity:0.9}},{{opacity:0,duration:0.35,ease:"power2.out"}},{a});')
            continue
        f, t = KB[kb]
        body.append(
            f'<div id="{sid}" class="clip shot" data-start="{a}" data-duration="{dur}" data-track-index="1">'
            f'<div class="kb">{fit_html(img)}</div><div class="flk"></div><div class="vg"></div></div>')
        js.append(f'tl.fromTo("#{sid} .kb",{json.dumps(f)},{{...{json.dumps(t)},duration:{dur},ease:"none"}},{a});')
        # light flicker so still shots breathe (deterministic pattern)
        for k, (off, op) in enumerate([(0.35, 0.55), (0.42, 0.0), (1.3, 0.35), (1.36, 0.0), (2.2, 0.5), (2.27, 0.0)]):
            if off < dur - 0.1:
                js.append(f'tl.set("#{sid} .flk",{{opacity:{op}}},{r(a+off)});')
        if kind == "title":
            body[-1] = body[-1][:-6] + (
                '<div class="title-wrap">'
                '<div class="t-kicker">JAPAN&nbsp;·&nbsp;LEGENDE</div>'
                '<div class="t-name">KUCHISAKE-ONNA</div>'
                '<div class="t-line"></div>'
                '<div class="t-sub">Die Frau mit dem<br>aufgeschlitzten Mund</div>'
                '</div></div>')
            js.append(f'tl.fromTo("#{sid} .t-kicker",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},{r(a+0.15)});')
            js.append(f'tl.fromTo("#{sid} .t-name",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.9,ease:"power3.out"}},{r(a+1.0)});')
            js.append(f'tl.fromTo("#{sid} .t-line",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power2.out"}},{r(a+1.6)});')
            js.append(f'tl.fromTo("#{sid} .t-sub",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},13.3);')
        if kind == "img" and kb == "scare":
            body[-1] = body[-1][:-6] + '<div class="flash"></div></div>'
            js.append(f'tl.fromTo("#{sid} .flash",{{opacity:0.9}},{{opacity:0,duration:0.35,ease:"power2.out"}},{a});')
            # deterministic shake
            shake = [(-18, 10), (16, -12), (-12, -8), (10, 12), (-6, 4), (0, 0)]
            for k, (dx, dy) in enumerate(shake):
                js.append(f'tl.to("#{sid} img",{{x:{dx},y:{dy},duration:0.05,ease:"none"}},{r(a+0.02+k*0.05)});')

    # ---------- vignette (always on) ----------

    # ---------- drifting fog over everything (below captions) ----------
    body.append(f'<div id="fog" class="clip" data-start="0" data-duration="{END}" data-track-index="4">'
                '<div class="fog f1"></div><div class="fog f2"></div></div>')
    js.append(f'tl.fromTo("#fog .f1",{{x:-260,y:40}},{{x:260,y:-60,duration:{END},ease:"none"}},0);')
    js.append(f'tl.fromTo("#fog .f2",{{x:240,y:0}},{{x:-300,y:80,duration:{END},ease:"none"}},0);')

    # ---------- captions ----------
    for gi, g in enumerate(groups):
        a = g[0]["start"]
        nxt = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else END
        b = min(nxt, g[-1]["end"] + 0.7, END)
        for lo, hi in NO_CAPTION:
            if a < lo < b:
                b = lo
        cid = f"cap{gi:03d}"
        red_done = False
        spans = []
        for wi, w in enumerate(g):
            word = re.sub(r"…$", "", w["text"])
            if word.endswith(",") or word.endswith(":"):
                word = word[:-1]
            cls = "w"
            if not red_done and norm(w["text"]) in KEYWORDS:
                cls += " red"; red_done = True
            spans.append(f'<span class="{cls}">{html.escape(word)}</span>')
            js.append(f'tl.fromTo("#{cid} .w:nth-child({wi+1})",{{opacity:0,y:18,scale:0.86}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"back.out(2)"}},{r(w["start"])});')
        body.append(
            f'<div id="{cid}" class="clip cap" data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="3">'
            f'<div class="cap-in">{" ".join(spans)}</div></div>')

    # ---------- audio ----------
    audio = [
        ('voice', 'voice.mp3', 0, 85.92, 1.0),
        ('music', 'music.mp3', 0, END, 0.32),
        ('hit1', 'sfx_hit.mp3', 6.42, 1.48, 0.8),
        ('schere', 'sfx_schere.mp3', 24.3, 1.2, 0.7),
        ('hit2', 'sfx_hit.mp3', 46.35, 1.48, 0.8),
        ('hit3', 'sfx_hit.mp3', 81.3, 1.3, 0.8),
        ('scare', 'sfx_jumpscare.mp3', 85.0, r(END - 85.0), 0.9),
    ]
    for k, (aid, src, s, d, v) in enumerate(audio):
        body.append(f'<audio id="{aid}" src="assets/{src}" data-start="{s}" data-duration="{d}" data-volume="{v}" data-track-index="{10+k}"></audio>')

    css = (HERE / "style.css").read_text()
    doc = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>
{css}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
{chr(10).join(body)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    (HERE / "index.html").write_text(doc)
    print(f"shots={len(SHOTS)} captions={len(groups)} tweens={len(js)}")


if __name__ == "__main__":
    build()
