// =================================================================== Day 23 · 2.5D post effects, for the forest and for the real world (21 Nov 2026)
// tilt-shift: the top and bottom of the frame go out of focus, like a miniature diorama (ST.tilt23 = blur in px, tiltc23 centre 0..1,
// tiltw23 half-height of the sharp band). Foreground particles in three depth layers that move faster than the ground when the camera
// moves (parallax): ST.fg23 = 'embers' | 'ash' | 'mist' | 'dust' | 'bokeh', fgn23 = density 0..2, anchored to the shot's first camera
// (fgx23, fgy23, fgs23) so that a pan slides them and a zoom spreads them from the centre.
let BLURC23 = null;
function tilt23(px) {
  const cv = ctx.canvas, W = cv.width, H = cv.height; if (!BLURC23) BLURC23 = document.createElement('canvas'); if (BLURC23.width !== W || BLURC23.height !== H) { BLURC23.width = W; BLURC23.height = H; }
  const b = BLURC23.getContext('2d'); b.setTransform(1, 0, 0, 1, 0, 0); b.globalCompositeOperation = 'copy'; b.filter = `blur(${(px * dpr).toFixed(1)}px)`; b.drawImage(cv, 0, 0); b.filter = 'none'; b.globalCompositeOperation = 'source-over';
  const c = clamp(sv('tiltc23', 0.52)) * H, hw = clamp(sv('tiltw23', 0.17)) * H, ramp = 0.2 * H, N = 12;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'source-over';
  const top = Math.max(0, c - hw - ramp), bot = Math.min(H, c + hw + ramp);
  if (top > 0) { ctx.globalAlpha = 1; ctx.drawImage(BLURC23, 0, 0, W, top, 0, 0, W, top); }
  if (bot < H) { ctx.globalAlpha = 1; ctx.drawImage(BLURC23, 0, bot, W, H - bot, 0, bot, W, H - bot); }
  for (let i = 0; i < N; i++) { const u = (i + 0.5) / N, a = 1 - u, h = ramp / N;
    const y1 = top + i * h; if (y1 < H && y1 + h > 0) { ctx.globalAlpha = a; ctx.drawImage(BLURC23, 0, y1, W, h + 1, 0, y1, W, h + 1); }
    const y2 = bot - (i + 1) * h; if (y2 < H && y2 + h > 0) { ctx.globalAlpha = a; ctx.drawImage(BLURC23, 0, y2, W, h + 1, 0, y2, W, h + 1); } }
  ctx.restore();
}
function fgParts23(t, type) {
  const real = sv('real23', 0) > 0.5 || sv('dg', 0) > 0.5, scale = real ? cam.z : sc, n = sv('fgn23', 1), ax = sv('fgx23', cam.x), ay = sv('fgy23', cam.y), s0 = sv('fgs23', cam.z), zr = cam.z / Math.max(1e-6, s0);
  const L = [[1.35, 1, 0.55], [1.9, 0.55, 1], [2.9, 0.25, 1.8]], span = Math.max(vw, vh) * 1.4;
  ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalCompositeOperation = type === 'mist' || type === 'ash' ? 'source-over' : 'lighter';
  for (let li = 0; li < L.length; li++) {
    const [m, cnt, size] = L[li], S = scale * m, N = Math.round((type === 'mist' ? 7 : type === 'bokeh' ? 9 : 40) * cnt * n), zz = Math.pow(zr, m * 0.6);
    for (let k = 0; k < N; k++) {
      const sd = li * 1000 + k, h1 = hash(sd, 3101), h2 = hash(sd, 3102), h3 = hash(sd, 3103);
      let vx = 0, vy = 0; if (type === 'embers') { vx = 14 * Math.sin(t * 0.7 + k); vy = -(30 + 50 * h3) * m; } else if (type === 'ash') { vx = 12 * m; vy = (14 + 18 * h3) * m; } else if (type === 'mist') { vx = 10 * m; } else if (type === 'dust') { vx = 5 * Math.sin(t * 0.3 + k); vy = -4; } else if (type === 'bokeh') { vx = 3 * m; }
      const dX = cam.x - ax, dY = cam.y - ay, sx = real ? (dX - dY) * C30 * S : dX * S, sy = real ? (dX + dY) * S30 * S : dY * S * COS;
      let x = h1 * span - sx + vx * t, y = h2 * span - sy + vy * t;
      x = ((x % span) + span) % span - (span - vw) / 2; y = ((y % span) + span) % span - (span - vh) / 2;
      x = vw / 2 + (x - vw / 2) * zz; y = vh / 2 + (y - vh / 2) * zz; if (x < -200 || x > vw + 200 || y < -200 || y > vh + 200) continue;
      if (type === 'embers') { const r = (1.2 + 1.6 * h3) * size, f = 0.6 + 0.4 * Math.sin(t * 13 + k * 3), g = ctx.createRadialGradient(x, y, 0, x, y, r * 4); g.addColorStop(0, `rgba(255,${190 + 50 * h3 | 0},90,${0.9 * f})`); g.addColorStop(0.3, `rgba(255,120,30,${0.45 * f})`); g.addColorStop(1, 'rgba(255,80,20,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r * 4, 0, 7); ctx.fill();
        if (li < 2) { ctx.strokeStyle = `rgba(255,200,120,${0.35 * f})`; ctx.lineWidth = r * 0.6; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - vx * 0.03, y - vy * 0.03); ctx.stroke(); } }
      else if (type === 'ash') { const r = (1.4 + 2.2 * h3) * size, a = t * (1 + h1) + k; ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(1, 0.4 + 0.6 * Math.abs(Math.sin(a))); ctx.fillStyle = `rgba(${150 + 40 * h1 | 0},${150 + 30 * h1 | 0},${150 + 30 * h1 | 0},${li === 2 ? 0.35 : 0.6})`; ctx.fillRect(-r, -r * 0.6, 2 * r, 1.2 * r); ctx.restore(); }
      else if (type === 'mist') { const r = (70 + 120 * h3) * size, g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(200,215,235,${0.07 + 0.05 * h1})`); g.addColorStop(1, 'rgba(200,215,235,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x, y, r * 1.5, r * 0.8, 0, 0, 2 * PI); ctx.fill(); }
      else if (type === 'dust') { const r = (0.8 + 1.2 * h3) * size, f = 0.5 + 0.5 * Math.sin(t * 2 + k); ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = `rgba(255,236,200,${0.35 * f})`; ctx.fill(); }
      else if (type === 'bokeh') { if (li === 0) continue; const r = (10 + 22 * h3) * size, c = h1 < 0.6 ? '255,200,120' : '140,190,255', g = ctx.createRadialGradient(x, y, r * 0.6, x, y, r); g.addColorStop(0, `rgba(${c},0.10)`); g.addColorStop(0.85, `rgba(${c},0.16)`); g.addColorStop(1, `rgba(${c},0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
    }
  }
  ctx.restore();
}
function post23(t) {
  if (sv('real23', 0) <= 0.5 && sv('dg', 0) <= 0.5) { const bk = sv('black23', 0); if (bk > 0.001) { ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.fillStyle = `rgba(0,0,0,${clamp(bk)})`; ctx.fillRect(0, 0, vw, vh); ctx.restore(); if (bk > 0.99) return; } }
  const tb = sv('tilt23', 0); if (tb > 0.05) tilt23(tb);
  const fg = ST.fg23; if (fg && sv('fgn23', 1) > 0.01) fgParts23(t, typeof fg === 'string' ? fg : String(fg));
}
