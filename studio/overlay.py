"""Baut FOLGE/overlay/index.html für Hyperframes: Titel, Untertitel je Sprecher, Anzeigen.   python studio/overlay.py FOLGE"""
import json, os, html, sys, shutil
ST = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1]); os.makedirs(D + '/overlay', exist_ok=True); [shutil.copy(f'{ST}/{f}', D + '/overlay/') for f in ('Montserrat-ExtraBold.ttf', 'gsap.min.js')]; P = json.load(open(D + '/bau/zeitplan.json')); E = P['ereignis']; Z = {z['id']: z for z in P['zeilen']}; W = lambda z, i: Z[z]['worte'][i][1]
g = []
for z in P['zeilen']:
    akt = []
    def ab(ende):
        if akt: g.append((akt[0][1], ende, z['wer'], [w for w, _ in akt])); akt.clear()
    ws = z['worte']
    for i, (w, t) in enumerate(ws):
        L = sum(len(a) + 1 for a, _ in akt) + len(w)
        schluss = w[-1] in '.!?:,'
        if akt and (len(akt) >= (4 if schluss else 3) or L > (20 if schluss else 17) or akt[-1][0][-1] in '.!?:'): ab(t)
        akt.append((w, t))
    ab(z['e'] + .12)
g = [(a, min(b, g[i + 1][0]) if i + 1 < len(g) else min(b, P['ende'] - .05), c, d) for i, (a, b, c, d) in enumerate(g)]
def wort(w): return f'<b>{html.escape(w)}</b>' if w.upper() == w and len(w.strip('.,!?:')) > 2 else html.escape(w)
H, T = [], []
for i, (a, b, s, w) in enumerate(g):
    H.append(f'<div class="u {s}" id="u{i}"><span>{" ".join(map(wort, w))}</span></div>'); laut = any(x.upper() == x and len(x.strip(".,!?:")) > 2 for x in w)
    T.append(f'tl.set("#u{i}",{{opacity:1}},{a:.3f}).fromTo("#u{i} span",{{scale:{1.28 if laut else .86}}},{{scale:1,duration:.13,ease:"back.out(2.2)"}},{a:.3f}).set("#u{i}",{{opacity:0}},{b:.3f});')
def tv(i, wert, a, b, von=None):
    n = 20; an = round(wert / 5); H.append(f'<div class="tv" id="tv{i}"><div class="tvk"><em>LAUTSTÄRKE</em><i id="tz{i}">{wert}</i></div><div class="balken">{"".join("<s></s>" for _ in range(n))}</div></div>'); T.append(f'tl.set("#tv{i}",{{opacity:1}},{a:.3f}).set("#tv{i}",{{opacity:0}},{b:.3f});')
    v = 0 if von is None else round(von / 5)
    for k in range(n):
        c = '"#45e06f"' if k < 10 else ('"#ffd23a"' if k < 15 else '"#ff4433"'); da = k < an; T.append(f'tl.set("#tv{i} s:nth-child({k+1})",{{backgroundColor:{c if k < v else chr(34)+"#3a3f55"+chr(34)}}},0);')
        if (k < v) != da: T.append(f'tl.set("#tv{i} s:nth-child({k+1})",{{backgroundColor:{c if da else chr(34)+"#3a3f55"+chr(34)}}},{a + .04 + (abs(k - v) if da else abs(v - 1 - k)) * .028:.3f});')
    T.append(f'tl.fromTo("#tz{i}",{{scale:1.5}},{{scale:1,duration:.25,ease:"back.out(2)"}},{a:.3f});')
A = P.get('anzeige') or {}
for i, (w, a, b, von) in enumerate(A.get('pegel', [])): tv(i, w, a, b, von)
if A.get('stumm'):
    a, b = A['stumm']; H.append('<div class="stumm" id="stumm"><svg viewBox="0 0 100 100"><path d="M12 36h20l26-22v72L32 64H12z" fill="#fff" stroke="#12101c" stroke-width="5"/><path d="M68 36l26 28M94 36L68 64" stroke="#ff4433" stroke-width="11" stroke-linecap="round"/></svg><em>STUMM</em></div>'); T.append(f'tl.set("#stumm",{{opacity:1}},{a:.3f}).fromTo("#stumm",{{scale:1.5}},{{scale:1,duration:.22,ease:"back.out(2)"}},{a:.3f}).set("#stumm",{{opacity:0}},{b:.3f});')
for i, (a, b, h, p) in enumerate(A.get('titel', [])):
    H.append(f'<div class="titel" id="t{i}"><h1>{html.escape(h)}</h1>' + (f'<p>{html.escape(p)}</p>' if p else '') + '</div>'); T.append(f'tl.set("#t{i}",{{opacity:1}},{a:.3f})' + (f'.fromTo("#t{i} h1",{{scale:1.5}},{{scale:1,duration:.2,ease:"back.out(2)"}},{a:.3f})' if a > 0 else '') + f'.set("#t{i}",{{opacity:0}},{b:.3f});')
open(D + '/overlay/index.html', 'w').write(f'''<!doctype html><html lang="de"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><script src="gsap.min.js"></script><style>
@font-face{{font-family:M;src:url(Montserrat-ExtraBold.ttf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif;font-weight:800;color:#fff;text-align:center}}
.u{{position:absolute;left:70px;right:70px;top:1385px;height:190px;display:flex;align-items:center;justify-content:center;opacity:0}}.u span{{display:inline-block;font-size:76px;line-height:1.06;letter-spacing:-.01em;-webkit-text-stroke:20px #0d0b16;paint-order:stroke fill;text-shadow:0 8px 0 rgba(0,0,0,.45)}}
.u b{{color:#ff4a3a;font-weight:800;font-size:88px}}.otto span{{color:#ffd23a}}.lehrerin span{{color:#9fe3ff}}.erzaehler span{{color:#fff}}.silbon span{{color:#a8f0b4}}.vater span{{color:#9fe3ff}}
.titel{{position:absolute;left:0;right:0;top:150px;opacity:0}}.titel h1{{font-size:128px;line-height:1;color:#ff3d2e;-webkit-text-stroke:24px #0d0b16;paint-order:stroke fill;letter-spacing:-.01em}}.titel p{{margin-top:14px;font-size:52px;line-height:1.12;-webkit-text-stroke:14px #0d0b16;paint-order:stroke fill}}
.tv{{position:absolute;left:110px;right:110px;top:190px;padding:26px 34px 30px;background:#14162a;border:8px solid #0d0b16;border-radius:30px;box-shadow:0 12px 0 rgba(0,0,0,.35);opacity:0}}.tvk{{display:flex;justify-content:space-between;align-items:center;height:92px}}.tvk em{{font-style:normal;font-size:54px}}.tvk i{{font-style:normal;font-size:96px;color:#ffd23a;display:inline-block;transform-origin:right center}}.balken{{display:flex;gap:9px;margin-top:14px}}.balken s{{flex:1;height:52px;border-radius:7px;background:#3a3f55}}
.stumm{{position:absolute;left:60px;width:420px;text-align:center;top:170px;opacity:0;font-size:80px}}.stumm svg{{width:230px;display:block;margin:0 auto}}.stumm em{{font-style:normal;-webkit-text-stroke:18px #0d0b16;paint-order:stroke fill}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{P['ende']:.3f}" data-width="1080" data-height="1920">{"".join(H)}</div><script>const tl=gsap.timeline({{paused:true}});{"".join(T)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);</script></body></html>''')
json.dump({'name': 'overlay'}, open(D + '/overlay/meta.json', 'w')); print(len(g), 'Untertitel'); print([' '.join(x[3]) for x in g])
