const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('console', m => console.log('CONSOLE', m.type(), m.text().slice(0,200)));
  p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0,300)));
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  const r = await p.evaluate(() => { const tl = window.__timelines.main; tl.seek(4.8); return [tl.duration(), getComputedStyle(document.querySelector('#n-st')).opacity, document.querySelector('#n-st').getAttribute('style')]; });
  console.log(JSON.stringify(r)); await b.close();
})();
