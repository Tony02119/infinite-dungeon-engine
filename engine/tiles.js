/* Infinite Wood · map tiles for the site (1024 px JPEG, same grid as the original map).
   node engine/tiles.js out/site/tiles 4:4-9:5-11 5:10-19:10-18 ...   (zoom:x0-x1:y0-y1)
   Map pixel at zoom 4 = ((x + 6000) * 1.25, (y + 7000) * 1.25 * 0.86); zoom z is scaled by 2^(z-4). Day light, no overlay. */
'use strict';
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const ROOT = path.resolve(__dirname, '..'); const srv = require('./server')(ROOT, 8790 + Math.floor(Math.random() * 9));
const port = srv.address().port;
(async () => {
  const [outDir, ...specs] = process.argv.slice(2), jobs = [];
  for (const s of specs) { const [z, xr, yr] = s.split(':'); const [x0, x1] = xr.split('-').map(Number), [y0, y1] = yr.split('-').map(Number);
    for (let x = x0; x <= x1; x++) for (let y = y0; y <= y1; y++) jobs.push([+z, x, y]); }
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 512, height: 512 } });
  p.on('pageerror', e => console.error('page error:', e.message));
  await p.goto(`http://127.0.0.1:${port}/engine/page.html`);
  const DATA = Object.assign({ world: '../data/wd.json', close: '../data/c4.json', day4: '../data/day4.json' }, JSON.parse(process.env.IW_DATA || '{}')), STATE = JSON.parse(process.env.IW_STATE || '{}');
  await p.evaluate(d => IW.load(d, document.getElementById('c'), 512, 512, 2), DATA);
  const t0 = Date.now();
  for (const [z, x, y] of jobs) {
    const f = Math.pow(2, z - 4), cxp = (x + 0.5) * 1024 / f, cyp = (y + 0.5) * 1024 / f;
    const wx = cxp / 1.25 - 6000, wy = cyp / (1.25 * 0.86) - 7000, scl = 1.25 * f / 2;     // logical px per world unit (canvas is 512 logical, x2)
    const url = await p.evaluate(([wx, wy, scl, ortho, st]) => { IW.frame(Object.assign({ t: 0, cam: { x: wx, y: wy, z: scl / (512 / 540) }, night: 0, ortho }, st)); return document.getElementById('c').toDataURL('image/jpeg', 0.86); }, [wx, wy, scl, +(process.env.IW_ORTHO || 0) || undefined, STATE]);
    const dir = path.join(outDir, String(z), String(x)); fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, `${y}.jpg`), Buffer.from(url.split(',')[1], 'base64'));
  }
  console.log(`${jobs.length} tiles in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  await b.close(); srv.close();
})();
