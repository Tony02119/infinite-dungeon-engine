/* Infinite Wood · video renderer (rebuilt 2 Nov 2026).
   node engine/render.js video  episodes/day5/episode.json out/day5_video.mp4 [workers=2]
   node engine/render.js stills episodes/day5/episode.json out/board 0.5 3 6.2 ...   (PNG per time + a contact sheet)
   node engine/render.js check  episodes/day5/episode.json
   Frames are drawn in headless Chromium by iw.js (world) + overlay.js (HUD, captions, cards),
   piped as JPEG into ffmpeg (H.264, CRF 17). Audio is added later by tools/sound.py + tools/finalize.py. */
'use strict';
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { spawn, execFileSync } = require('child_process');
const { stateAt, check } = require('./timeline');
const ROOT = path.resolve(__dirname, '..');

async function openPage(browser, port, ep) {
  const data = Object.assign({ world: '../data/wd.json', close: '../data/c4.json', day4: '../data/day4.json' }, ep.data || {});
  const p = await browser.newPage({ viewport: { width: 540, height: 960 } });
  p.on('pageerror', e => console.error('page error:', e.message));
  await p.goto(`http://127.0.0.1:${port}/engine/page.html`);
  await p.evaluate(async (data) => {
    for (const f of ['40px Anton', '400 12px Inter', '600 12px Inter', '700 12px Inter', '800 12px Inter']) await document.fonts.load(f);
    return IW.load(data, document.getElementById('c'));
  }, data);
  return p;
}
const grab = (p, st, fmt = 'image/jpeg', q = 0.93) => p.evaluate(([s, fmt, q]) => { IW.frame(s); OV.draw(IW.ctx, s.ov, s.t); return document.getElementById('c').toDataURL(fmt, q); }, [st, fmt, q]);

async function main() {
  const [mode, epPath, ...rest] = process.argv.slice(2);
  const ep = JSON.parse(fs.readFileSync(epPath, 'utf8'));
  if (mode === 'check') { console.log(check(ep).join('\n')); return; }
  const port = 8800 + Math.floor(Math.random() * 100), srv = require('./server')(ROOT, port);
  const browser = await chromium.launch();
  try {
    if (mode === 'stills') {
      const [pre, ...ts] = rest, p = await openPage(browser, port, ep), files = []; fs.mkdirSync(path.dirname(path.resolve(pre)), { recursive: true });
      for (const t of ts.map(Number)) { const url = await grab(p, stateAt(ep, t), 'image/png'); const f = `${pre}_${t.toFixed(2)}.png`; fs.writeFileSync(f, Buffer.from(url.split(',')[1], 'base64')); files.push([f, t]); }
      // contact sheet: 7 columns of 270x480 with the time on each
      if (files.length < 2) { console.log(files[0][0]); return; }
      const cols = Math.min(7, files.length), rows = Math.ceil(files.length / cols), args = [];
      files.forEach(([f]) => args.push('-i', f));
      const lab = files.map(([, t], i) => `[${i}]scale=270:480,drawtext=text='${t.toFixed(2)}s':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6[v${i}]`).join(';');
      const pad = cols * rows - files.length; let inputs = files.map((_, i) => `[v${i}]`).join('');
      let extra = ''; for (let k = 0; k < pad; k++) { extra += `;color=black:s=270x480:d=1[p${k}]`; inputs += `[p${k}]`; }
      execFileSync('ffmpeg', ['-v', 'error', '-y', ...args, '-filter_complex', `${lab}${extra};${inputs}xstack=inputs=${cols * rows}:layout=${Array.from({ length: cols * rows }, (_, i) => `${(i % cols) * 270}_${Math.floor(i / cols) * 480}`).join('|')}`, '-frames:v', '1', `${pre}_sheet.png`]);
      console.log(`${pre}_sheet.png`);
    } else if (mode === 'overlay') {                                      // 20 Dec 2026: only the overlay (HUD, captions, cards, flashes) on a transparent canvas, as PNG frames
      // node engine/render.js overlay ep.json outdir f0 f1 [workers]  -> outdir/ov_00000.png ... (frame numbers f0 .. f1-1 at ep.fps), no vignette
      const [out, f0s, f1s, wk] = rest, f0 = +f0s, f1 = +f1s, workers = +(wk || 2), fps = ep.fps || 30, per = Math.ceil((f1 - f0) / workers), t0 = Date.now(); fs.mkdirSync(out, { recursive: true });
      await Promise.all(Array.from({ length: workers }, async (_, w) => {
        const a = f0 + w * per, b = Math.min(f1, a + per), p = await openPage(browser, port, ep);
        for (let f = a; f < b; f++) { const st = stateAt(ep, f / fps); st.ov.vignette = 0;
          const url = await p.evaluate(s => { const c = IW.ctx; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, c.canvas.width, c.canvas.height); c.restore(); OV.draw(c, s.ov, s.t); return c.canvas.toDataURL('image/png'); }, st);
          fs.writeFileSync(path.join(out, `ov_${String(f).padStart(5, '0')}.png`), Buffer.from(url.split(',')[1], 'base64'));
          if (w === 0 && (f - a) % 120 === 0) console.log(`overlay ${f - a}/${b - a} · ${((Date.now() - t0) / 1000).toFixed(0)} s`); }
      }));
      console.log(`overlay frames ${f0}..${f1 - 1} in ${out}`);
    } else if (mode === 'video') {
      fs.mkdirSync(path.dirname(path.resolve(rest[0])), { recursive: true });
      const [out, wk, ra, rb] = rest, workers = +(wk || 2), fps = ep.fps || 30, F0 = ra != null ? Math.round(+ra * fps) : 0, N = (rb != null ? Math.round(+rb * fps) : Math.round(ep.duration * fps)) - F0, per = Math.ceil(N / workers), t0 = Date.now();   // optional time range [ra, rb)
      console.log(check(ep).join('\n'));
      const parts = await Promise.all(Array.from({ length: workers }, async (_, w) => {
        const a = w * per, b = Math.min(N, a + per), part = `${out}.part${w}.mp4`, p = await openPage(browser, port, ep);
        const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', part], { stdio: ['pipe', 'inherit', 'inherit'] });
        for (let f = a; f < b; f++) {
          const url = await grab(p, stateAt(ep, (F0 + f) / fps));
          if (!ff.stdin.write(Buffer.from(url.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
          if (w === 0 && (f - a) % 60 === 0) console.log(`frame ${f - a}/${b - a} (worker 0) · ${((Date.now() - t0) / 1000).toFixed(0)} s`);
        }
        ff.stdin.end(); await new Promise(r => ff.on('close', r)); return part;
      }));
      fs.writeFileSync(`${out}.txt`, parts.map(p => `file '${path.resolve(p)}'`).join('\n'));
      execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', `${out}.txt`, '-c', 'copy', out]);
      parts.forEach(p => fs.unlinkSync(p)); fs.unlinkSync(`${out}.txt`);
      console.log(`video ${out} · ${N} frames in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
    }
  } finally { await browser.close(); srv.close(); }
}
main().catch(e => { console.error(e); process.exit(1); });
