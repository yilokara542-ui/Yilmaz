// Schnelle Standbilder: node shots.js index.html outdir "t1,t2,..." [nosub]
const { chromium } = require('playwright');
(async () => { const [, , f, o, ts, ns] = process.argv; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('PAGEERROR', e.message)); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400); let k = 0;
  for (const t of ts.split(',').map(Number)) { await p.evaluate(([t, ns]) => { window.__timelines.main.seek(t); document.querySelectorAll('.scene,.sub').forEach(e => { const s = +e.dataset.start, d = +e.dataset.duration; e.style.display = t >= s && t < s + d && !(ns && e.classList.contains('sub')) ? 'block' : 'none'; }); }, [t, ns]);
    await p.screenshot({ path: `${o}/${String(k++).padStart(3, '0')}.png` }); } await b.close(); })();
