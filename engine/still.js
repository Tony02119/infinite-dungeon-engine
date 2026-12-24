// node engine/still.js states.json out_prefix  -> renders one PNG per state (for checks and boards)
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const ROOT = path.resolve(__dirname, '..'); const srv = require('./server')(ROOT, 8766);
(async () => {
  const states = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), pre = process.argv[3];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 540, height: 960 } });
  p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => m.type() === 'error' && console.log('console', m.text()));
  await p.goto('http://127.0.0.1:8766/engine/page.html');
  console.log(await p.evaluate(async () => { await document.fonts.load('40px Anton'); await document.fonts.load('600 12px Inter'); return IW.load({ world: '../data/wd.json', close: '../data/c4.json', day4: '../data/day4.json' }, document.getElementById('c')); }));
  for (let i = 0; i < states.length; i++) {
    const t0 = Date.now();
    const url = await p.evaluate(s => { IW.frame(s); if (window.OV && s.ov) OV.draw(IW.ctx, s.ov, s.t); return document.getElementById('c').toDataURL('image/png'); }, states[i]);
    fs.writeFileSync(`${pre}_${i}.png`, Buffer.from(url.split(',')[1], 'base64')); console.log(i, Date.now() - t0, 'ms');
  }
  await b.close(); srv.close();
})();
