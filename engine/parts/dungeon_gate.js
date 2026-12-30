
// ---------------------------------------------------------------- Day 14: THE GATE (idea by @lv.gray1, 16 likes): a gate on the cave mouth, the old adventurers revived as its guards
// Drawn at the surface in the cave frame (dgCaveW): sx across the mouth (screen right), d toward the viewer (screen down), h up. Sorted with dgTop's items (hook dgTopG).
// ST keys: gtOn (1 = the gate scene: the flagstone avenue; the skulls on stakes and the stone on the avenue are gone)
//   gtB (0..1 the gate rises: the towers course by course, the wall, the merlons, the doors)  gtDoor (0 open .. 1 shut)  gtFire (0..1 blue fire on the towers)
//   gtKn (a list of absolute times: a knock on the doors: they shake, dust falls, the Heart on the doors flares)  gtDw (0..1 the dwarves at work)  gtDust (0..1 dust of the building)
//   gdA (0..1 the empty armors on the avenue)  spG (0..1 the spirits come out through the doors and hover over the armors)  gdFill (0..1 they dive in, one after the other)
//   gdDraw (0..1 the guards raise their swords)  gdClue (0..1 the visor of the armor that stays empty flickers white: the hidden clue, never explained)
//   gdMine (0..1, Day 15: that armor answers its owner: it straightens, its visor burns white, its sword rises)  gdWhite (0..1 the visors of the seven other guards turn white: the hidden clue of Day 15)  gtPortal / gtPFlash (the portal in the doorway)  gtPGhost (0..1 its plan, drawn on the shut doors)
//   stD (the stranger: his distance d down the avenue; unset = not there)  stWalk (0..1)  stHands (0..1 his open hands raised)  stKnock (0..1 his fist on the doors)  stA (0..1)
const GT = { tw: [[-4.4, 1.7], [4.4, 1.7]], tr: 1.2, tH: 8.0, wl: [-3.35, 3.35, 1.25, 2.35, 4.6, 6.8], dd: 1.95, dw: 3.2, dh: 4.6,
  gd: [[-1.85, 4.0], [1.85, 4.0], [-1.85, 5.45], [1.85, 5.45], [-1.85, 6.9], [1.85, 6.9], [-1.85, 8.35], [1.85, 8.35]], empty: 4 };
function gtW(sx, d, h) { return dgCaveW(sx, d, h || 0); }
function gtP(sx, d, h) { const w = dgCaveW(sx, d, h || 0); return ip(w[0], w[1], w[2]); }
function gtXY(sx, d) { const w = dgCaveW(sx, d, 0); return [w[0], w[1]]; }
function gtK(d) { return DGK.cv[0] + DGK.cv[1] + 1.41421356 * d; }
function gtKnock(t) { let s = 0, last = -1; const L = ST.gtKn; if (Array.isArray(L)) for (const tk of L) { const a = t - tk; if (a >= 0) { s += Math.exp(-a / 0.09); if (a < 1.6) last = a; } } return { s, last }; }
function gtBeat(t) { return dgBeat(dgPhase(t)); }

// ---------------------------------------------------------------- the avenue: flagstones from the doors down toward us
function gtAvenue(t) {
  const lw = Math.max(0.4, IS * 0.02);
  ipath([gtP(-2.55, 2.3), gtP(2.55, 2.3), gtP(2.75, 10.9), gtP(-2.75, 10.9)]); ctx.fillStyle = '#3e3c48'; ctx.fill();
  for (let r = 0; r < 14; r++) { const d0 = 2.38 + r * 0.61, d1 = d0 + 0.54, half = 2.45 + 0.2 * r / 14; let s = -half + (r % 2 ? 0.32 : 0), i = 0;
    if (r % 2) { const q = [gtP(-half, d0), gtP(s - 0.06, d0), gtP(s - 0.06, d1), gtP(-half, d1)]; ipath(q); ctx.fillStyle = rgbk([128, 124, 142], 0.9); ctx.fill(); }
    while (s < half - 0.05) { const w = 0.55 + 0.4 * hash(r * 17 + i, 7101), e = Math.min(half, s + w), j = 0.04 * (hash(r * 17 + i, 7102) - 0.5), kk = 0.82 + 0.3 * hash(r * 17 + i, 7103);
      const q = [gtP(s, d0 + j), gtP(e - 0.06, d0 - j), gtP(e - 0.06, d1 + j), gtP(s, d1 - j)]; ipath(q); ctx.fillStyle = rgbk([138, 134, 152], kk); ctx.fill(); ctx.strokeStyle = 'rgba(16,14,24,0.55)'; ctx.lineWidth = lw; ctx.stroke();
      if (hash(r * 17 + i, 7104) > 0.72) { const c = gtP(s + w * 0.5, d0 + 0.27); ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 0.16, IS * 0.07, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(80,130,90,0.45)'; ctx.fill(); }   // moss
      s = e; i++; } }
  for (const sg of [-1, 1]) { const q = [gtP(sg * 2.55, 2.3), gtP(sg * 2.75, 10.9)]; line(q, 'rgba(14,12,22,0.7)', Math.max(0.8, IS * 0.06)); }      // kerbs
}

// ---------------------------------------------------------------- a round tower, course by course; blue fire on top
function gtTower(c, t, side) {
  const rise = eOut3(clamp(sv('gtB', 0) / 0.5)); if (rise <= 0.002) return; const H = GT.tH * rise, r = GT.tr, n = 14, poly = [], lw = Math.max(0.4, IS * 0.022);
  for (let i = 0; i < n; i++) { const a = i / n * 2 * PI; poly.push(gtXY(c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r)); }
  dgPrism(poly, 0, H, [126, 124, 142], { top: [150, 148, 164], seed: 7110 + side, kt: 1.0 });
  ctx.save(); ctx.lineWidth = lw * 0.9; ctx.strokeStyle = 'rgba(18,16,30,0.34)';
  for (let i = 0; i < n; i++) { const a = poly[i], b = poly[(i + 1) % n], nx = b[1] - a[1], ny = -(b[0] - a[0]); if (nx + ny <= 0) continue;
    for (let j = 1; j * 0.5 < H; j++) { const h = j * 0.5, p0 = ip(a[0], a[1], h), p1 = ip(b[0], b[1], h); ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.stroke();
      const u = (j + i) % 2 ? 0.3 : 0.75, x = lerp(a[0], b[0], u), y = lerp(a[1], b[1], u), q0 = ip(x, y, h - 0.5), q1 = ip(x, y, h); ctx.beginPath(); ctx.moveTo(q0[0], q0[1]); ctx.lineTo(q1[0], q1[1]); ctx.stroke(); } }
  ctx.restore();
  const fr = clamp(sv('gtFire', 0));
  for (const hs of [3.0, 5.6]) if (H > hs + 0.9) { const a = gtP(c[0] + (side ? -0.25 : 0.25), c[1] + r * 0.99, hs), b = gtP(c[0] + (side ? -0.25 : 0.25), c[1] + r * 0.99, hs + 0.85);      // arrow slits
    ctx.beginPath(); ctx.roundRect(a[0] - IS * 0.07, b[1], IS * 0.14, a[1] - b[1], IS * 0.05); ctx.fillStyle = fr > 0.05 ? `rgba(${lerp(14, 90, fr) | 0},${lerp(12, 180, fr) | 0},${lerp(20, 255, fr) | 0},1)` : '#0e0c16'; ctx.fill(); }
  const mer = clamp((sv('gtB', 0) - 0.5) / 0.15); if (mer <= 0.002) return;
  const M = []; for (let m = 0; m < 8; m++) { const a = (m + 0.5) / 8 * 2 * PI; M.push({ a, s: Math.sin(a) }); } M.sort((u, v) => u.s - v.s);
  const merlon = m => { const r0 = r - 0.34, r1 = r, da = 0.2, P = [[r0, m.a - da], [r1, m.a - da], [r1, m.a + da], [r0, m.a + da]].map(([rr, a]) => gtXY(c[0] + Math.cos(a) * rr, c[1] + Math.sin(a) * rr)); dgPrism(P, H, H + 0.62 * eOutBack(mer, 1.6), [132, 130, 148], { top: [156, 154, 170], seed: 7130 + side, kt: 1.0 }); };
  M.filter(m => m.s < 0.2).forEach(merlon);
  if (fr > 0.01) { const w = gtW(c[0], c[1], H); icyl(w[0], w[1], H, 0.32, 0.4, [70, 72, 86]); const top = ip(w[0], w[1], H + 0.4), fl = 1 + 0.12 * Math.sin(t * 15 + side * 2) + 0.07 * Math.sin(t * 27 + side), h = IS * 1.25 * fr * fl, wd = IS * 0.36;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(top[0], top[1] - h * 0.4, 0, top[0], top[1] - h * 0.4, IS * 2.0); g.addColorStop(0, `rgba(110,190,255,${0.55 * fr})`); g.addColorStop(1, 'rgba(40,90,255,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(top[0], top[1] - h * 0.4, IS * 2.0, 0, 7); ctx.fill(); ctx.restore();
    for (const [k, col] of [[1, '#1f6ae0'], [0.7, '#4fb8ff'], [0.4, '#dff6ff']]) { ctx.beginPath(); ctx.moveTo(top[0] - wd * k, top[1]); ctx.quadraticCurveTo(top[0] - wd * k, top[1] - h * k * 0.6, top[0] + Math.sin(t * 8 + side) * wd * 0.35, top[1] - h * k); ctx.quadraticCurveTo(top[0] + wd * k, top[1] - h * k * 0.6, top[0] + wd * k, top[1]); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); }
    dgLight([top[0], top[1] - h * 0.3], IS * 7, [90, 170, 255], 0.9 * fr); dgEmit(() => glow16([top[0], top[1] - h * 0.4], IS * 1.6, '110,200,255', 0.5 * fr)); }
  M.filter(m => m.s >= 0.2).forEach(merlon);
}

// ---------------------------------------------------------------- the wall over the doors (Zero stands on it); machicolations, the Heart as the keystone
function gtWall(t) {
  const u = eOut3(clamp((sv('gtB', 0) - 0.42) / 0.25)); if (u <= 0.002) return; const [s0, s1, d0, d1, z0, z1] = GT.wl, zt = z0 + (z1 - z0) * u, lw = Math.max(0.4, IS * 0.022);
  dgPrism([gtXY(s0, d0), gtXY(s1, d0), gtXY(s1, d1), gtXY(s0, d1)], z0, zt, [122, 120, 138], { top: [146, 144, 160], seed: 7120 });
  ctx.save(); ctx.strokeStyle = 'rgba(18,16,30,0.34)'; ctx.lineWidth = lw * 0.9;
  for (let j = 1; z0 + j * 0.44 < zt; j++) { const h = z0 + j * 0.44, a = gtP(s0, d1, h), b = gtP(s1, d1, h); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
  for (let j = 0; z0 + j * 0.44 < zt; j++) for (let s = s0 + (j % 2 ? 0.45 : 0.9); s < s1; s += 0.9) { const a = gtP(s, d1, z0 + j * 0.44), b = gtP(s, d1, Math.min(zt, z0 + (j + 1) * 0.44)); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
  ctx.restore();
  for (let s = s0 + 0.35; s < s1; s += 0.62) { const a = gtP(s - 0.18, d1, z0), b = gtP(s + 0.18, d1, z0), c = gtP(s + 0.1, d1, z0 - 0.32), e = gtP(s - 0.1, d1, z0 - 0.32); ipath([a, b, c, e]); ctx.fillStyle = rgbk([110, 108, 126], 0.8); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,22,0.5)'; ctx.lineWidth = lw; ctx.stroke(); }
  if (u > 0.6) { const b = gtBeat(t), on = clamp((u - 0.6) / 0.3), kq = gtP(0, d1 + 0.02, 5.75), ks = IS * 0.3, kn = gtKnock(t);                                          // the Heart, as the keystone
    ipath([gtP(-0.42, d1 + 0.01, 5.1), gtP(0.42, d1 + 0.01, 5.1), gtP(0.52, d1 + 0.01, 6.45), gtP(-0.52, d1 + 0.01, 6.45)]); ctx.fillStyle = rgbk([150, 146, 166], 1); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,22,0.6)'; ctx.lineWidth = lw; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(kq[0], kq[1] - ks * 1.5); ctx.lineTo(kq[0] + ks * 0.75, kq[1]); ctx.lineTo(kq[0], kq[1] + ks * 1.5); ctx.lineTo(kq[0] - ks * 0.75, kq[1]); ctx.closePath(); ctx.fillStyle = '#ff4a5a'; ctx.fill(); ctx.strokeStyle = 'rgba(40,6,14,0.9)'; ctx.lineWidth = lw; ctx.stroke();
    dgEmit(() => glow16(kq, ks * 4, '255,60,76', (0.3 + 0.45 * b + 0.6 * Math.min(1, kn.s)) * on)); dgLight(kq, IS * 3.5, [255, 60, 76], (0.35 + 0.3 * b) * on); }
  if (u >= 0.999) { dgPrism([gtXY(s0, d0), gtXY(s1, d0), gtXY(s1, d0 + 0.22), gtXY(s0, d0 + 0.22)], z1, z1 + 0.32, [132, 130, 148], { top: [156, 154, 170], seed: 7121 }); }      // the low parapet at the back
}
function gtParapet(t) {
  const mer = clamp((sv('gtB', 0) - 0.62) / 0.15); if (mer <= 0.002) return; const [s0, s1, d0, d1, z0, z1] = GT.wl, hh = 0.58 * eOutBack(mer, 1.6);
  for (const s of [-2.95, -2.05, -1.15, 1.15, 2.05, 2.95]) dgPrism([gtXY(s - 0.3, d1 - 0.36), gtXY(s + 0.3, d1 - 0.36), gtXY(s + 0.3, d1), gtXY(s - 0.3, d1)], z1, z1 + hh, [132, 130, 148], { top: [156, 154, 170], seed: 7140 + Math.round(s * 10) });
}

// ---------------------------------------------------------------- the doors: iron-banded oak, the Heart split between the two leaves, its veins beat
function gtDoors(t) {
  const app = clamp((sv('gtB', 0) - 0.72) / 0.2); if (app <= 0.002) return; const sh = eInOut3(clamp(sv('gtDoor', 0))), an = (1 - sh) * 1.42, D = GT.dd, Wd = GT.dw, Hd = GT.dh, lw = Math.max(0.4, IS * 0.024);
  const kn = gtKnock(t), jit = Math.min(1, kn.s) * IS * 0.035 * Math.sin(t * 95), b = gtBeat(t);
  const pt = clamp(sv('gtPortal', 0)), pf = clamp(sv('gtPFlash', 0));                                                       // Day 15: the portal in the doorway (it drops you over the acid)
  if (pt > 0.01 && sh < 0.985) { const c = gtP(0, D - 0.05, 2.25), rx = 2.75 * 1.2247 * IS, ry = 2.2 * IS;
    ctx.save(); const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], rx); g.addColorStop(0, `rgba(30,6,60,${0.95 * pt})`); g.addColorStop(0.7, `rgba(90,30,170,${0.9 * pt})`); g.addColorStop(1, `rgba(170,110,255,${0.5 * pt})`);
    ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, 7); ctx.fillStyle = g; ctx.fill(); ctx.globalCompositeOperation = 'lighter';
    for (let k = 0; k < 7; k++) { const r = 1 - k * 0.12, ph = t * (1.6 + k * 0.45) * (k % 2 ? -1 : 1); ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * r, ry * r, 0, ph, ph + 3.6); ctx.strokeStyle = `rgba(${200 - k * 10},${120 + k * 18},255,${0.75 * pt})`; ctx.lineWidth = Math.max(1, IS * (0.14 - k * 0.014)); ctx.stroke(); }
    if (pf > 0.01) { const gf = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], rx); gf.addColorStop(0, `rgba(252,244,255,${0.95 * pf})`); gf.addColorStop(0.55, `rgba(230,200,255,${0.75 * pf})`); gf.addColorStop(1, `rgba(190,120,255,${0.15 * pf})`); ctx.fillStyle = gf; ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, 7); ctx.fill(); }
    ctx.restore(); dgLight(c, IS * 7, [170, 90, 255], 0.8 * pt + 0.8 * pf); dgEmit(() => glow16(c, IS * 2.6, '170,100,255', 0.35 * pt + 0.5 * pf)); }
  ctx.save(); ctx.globalAlpha *= app; ctx.translate(jit, 0);
  for (const sg of [-1, 1]) { const hs = sg * Wd, es = hs - sg * Wd * Math.cos(an), ed = D + Wd * Math.sin(an), A = gtP(hs, D, 0), B = gtP(es, ed, 0), Dp = gtP(hs, D, Hd), L = (u, v) => [A[0] + (B[0] - A[0]) * u + (Dp[0] - A[0]) * v, A[1] + (B[1] - A[1]) * u + (Dp[1] - A[1]) * v];
    const kq = sg > 0 ? 0.9 : 1.0; ipath([L(0, 0), L(1, 0), L(1, 1), L(0, 1)]); const g = ctx.createLinearGradient(L(0, 1)[0], L(0, 1)[1], L(0, 0)[0], L(0, 0)[1]); g.addColorStop(0, rgbk([92, 64, 44], kq)); g.addColorStop(1, rgbk([60, 40, 28], kq)); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw * 1.4; ctx.stroke();
    ctx.strokeStyle = 'rgba(20,12,8,0.55)'; ctx.lineWidth = lw; for (let i = 1; i < 6; i++) { const p0 = L(i / 6, 0), p1 = L(i / 6, 1); ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.stroke(); }
    for (const v of [0.14, 0.5, 0.84]) { ipath([L(0, v - 0.035), L(1, v - 0.035), L(1, v + 0.035), L(0, v + 0.035)]); ctx.fillStyle = '#2c2e38'; ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,0.6)'; ctx.lineWidth = lw * 0.7; ctx.stroke();
      for (let i = 0; i < 6; i++) { const p = L((i + 0.5) / 6, v); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.5, IS * 0.035), 0, 7); ctx.fillStyle = '#8a8e9c'; ctx.fill(); } }
    const rp = L(0.8, 0.42), rr = IS * 0.2; ctx.beginPath(); ctx.arc(rp[0], rp[1] + rr * 0.6, rr, 0, 7); ctx.strokeStyle = '#1a1b22'; ctx.lineWidth = IS * 0.07; ctx.stroke(); ctx.strokeStyle = '#9a9eae'; ctx.lineWidth = IS * 0.035; ctx.stroke();   // ring knocker
    if (sh > 0.6) { const hu = (u, v) => L(u, v), e = 0.11, h0 = 0.62, vh = 0.15;                                                                                       // half of the Heart on each leaf, and its veins
      ctx.beginPath(); const p0 = hu(1, h0 + vh), p1 = hu(1 - e, h0), p2 = hu(1, h0 - vh); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.closePath(); ctx.fillStyle = '#ff4a5a'; ctx.fill(); ctx.strokeStyle = 'rgba(40,6,14,0.9)'; ctx.lineWidth = lw; ctx.stroke();
      const va = (0.35 + 0.65 * b) * clamp((sh - 0.6) / 0.3); ctx.strokeStyle = `rgba(255,70,84,${0.75 * va})`; ctx.lineWidth = Math.max(0.6, IS * 0.03);
      for (let i = 0; i < 5; i++) { let u = 1 - e, v = h0; ctx.beginPath(); let p = hu(u, v); ctx.moveTo(p[0], p[1]); for (let j = 0; j < 5; j++) { u -= 0.09 + 0.05 * hash(i * 9 + j + (sg > 0 ? 50 : 0), 7151); v += (i - 2) * 0.05 + 0.06 * (hash(i * 9 + j + (sg > 0 ? 50 : 0), 7152) - 0.5); p = hu(u, v); ctx.lineTo(p[0], p[1]); } ctx.stroke(); } } }
  ctx.restore();
  const pg = clamp(sv('gtPGhost', 0));                                                                                      // Day 15: the plan of the portal, drawn on the shut doors (it is behind them)
  if (pg > 0.01) { const c = gtP(0, D + 0.03, 2.25), rx = 2.75 * 1.2247 * IS, ry = 2.2 * IS;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], rx); g.addColorStop(0, `rgba(160,90,255,${0.5 * pg})`); g.addColorStop(1, 'rgba(120,50,230,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, 7); ctx.fill();
    for (let k = 0; k < 6; k++) { const r = 1 - k * 0.14, ph = t * (1.6 + k * 0.45) * (k % 2 ? -1 : 1); ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * r, ry * r, 0, ph, ph + 3.4); ctx.strokeStyle = `rgba(${205 - k * 10},${140 + k * 16},255,${0.7 * pg})`; ctx.lineWidth = Math.max(1, IS * (0.11 - k * 0.012)); ctx.stroke(); }
    ctx.setLineDash([IS * 0.3, IS * 0.22]); ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * 1.04, ry * 1.04, 0, 0, 7); ctx.strokeStyle = `rgba(235,215,255,${0.9 * pg})`; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke(); ctx.setLineDash([]); ctx.restore();
    dgLight(c, IS * 6.5, [175, 105, 255], 0.75 * pg); dgEmit(() => glow16(c, IS * 2.4, '170,100,255', 0.28 * pg)); }
  if (sh > 0.6) { const c = gtP(0, D + 0.02, Hd * 0.62); dgEmit(() => glow16(c, IS * (1.2 + 0.4 * b), '255,60,76', 0.35 + 0.3 * b)); dgLight(c, IS * 3, [255, 70, 84], 0.4 + 0.25 * b);
    if (kn.last >= 0) { const a = kn.last; dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * (0.6 + 4 * a), IS * (0.4 + 2.6 * a), 0, 0, 2 * PI); ctx.strokeStyle = `rgba(255,120,130,${Math.max(0, 0.8 * (1 - a / 0.7))})`; ctx.lineWidth = IS * 0.12; ctx.stroke(); ctx.restore(); });
      for (let i = 0; i < 16; i++) { const s = -3.0 + 6.0 * hash(i, 7161), fall = a * a * 4.9 * (0.5 + 0.5 * hash(i, 7162)), h = GT.wl[4] - 0.1 - fall; if (h < 0) continue; const p = gtP(s, D + 0.35 + 0.3 * hash(i, 7163), h);
        ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.5, IS * (0.03 + 0.03 * hash(i, 7164))), 0, 7); ctx.fillStyle = `rgba(190,184,170,${0.8 * (1 - a / 1.6)})`; ctx.fill(); } } }
}

// ---------------------------------------------------------------- a guard: an old adventurer's armor; empty, it slumps; a spirit inside lights the visor blue
function dgGuard14(P, o) {
  const t = o.t || 0, f = o.f || 1, k = o.k || 1, a = clamp(o.a ?? 1), fill = clamp(o.fill || 0), dr = clamp(o.draw || 0), clue = clamp(o.clue || 0), wh = clamp(o.white || 0), sd = o.sd || 0; if (a <= 0.01) return null;
  dgShadow(P, 0.42 * k, 0.42 * a); let vis = null; const slump = 1 - Math.max(fill, wh), jolt = o.jolt || 0;
  dgIn(P, f, k, () => {
    ctx.globalAlpha = a; ctx.translate(0, -0.04 * jolt); ctx.rotate(0.06 * slump);
    ctx.beginPath(); ctx.moveTo(-0.47, -1.32); ctx.lineTo(-0.13, -1.32); ctx.quadraticCurveTo(-0.1, -0.72, -0.3, -0.4); ctx.quadraticCurveTo(-0.5, -0.72, -0.47, -1.32); ctx.closePath(); dgBlobF('#3a3d48');    // the kite shield, slung on the back
    ctx.beginPath(); ctx.moveTo(-0.3, -1.2); ctx.lineTo(-0.21, -1.02); ctx.lineTo(-0.3, -0.84); ctx.lineTo(-0.39, -1.02); ctx.closePath(); ctx.fillStyle = '#b0303a'; ctx.fill();
    for (const x of [-0.1, 0.1]) { dgLimb(x, -0.66, x, -0.1, 0.16, '#686c7a'); ctx.beginPath(); ctx.ellipse(x + 0.06, -0.06, 0.15, 0.075, 0, 0, 2 * PI); dgBlobF('#40444f'); }
    ctx.beginPath(); ctx.roundRect(-0.27, -1.3, 0.54, 0.68, 0.1); dgBlobF('#7a7f8e');
    ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.fillRect(0.12, -1.24, 0.07, 0.4);
    ctx.beginPath(); ctx.moveTo(-0.14, -1.22); ctx.lineTo(0.14, -1.22); ctx.lineTo(0.15, -0.5); ctx.lineTo(0, -0.42); ctx.lineTo(-0.15, -0.5); ctx.closePath(); dgBlobF('#3a1c26', 0.02);       // the tabard of the dungeon
    ctx.beginPath(); ctx.moveTo(0, -1.12); ctx.lineTo(0.06, -1.0); ctx.lineTo(0, -0.88); ctx.lineTo(-0.06, -1.0); ctx.closePath(); ctx.fillStyle = '#e04050'; ctx.fill();
    for (const [x, y, r] of [[-0.18, -0.78, 0.06], [0.2, -1.05, 0.045], [-0.05, -1.25, 0.04]]) { ctx.beginPath(); ctx.ellipse(x, y, r, r * 0.7, 0.5, 0, 2 * PI); ctx.fillStyle = 'rgba(126,76,46,0.6)'; ctx.fill(); }   // rust
    ctx.fillStyle = '#2a2420'; ctx.fillRect(-0.27, -0.74, 0.54, 0.07);
    for (const sx of [-0.28, 0.28]) { ctx.beginPath(); ctx.ellipse(sx, -1.2, 0.13, 0.11, 0, 0, 2 * PI); dgBlobF('#8a8f9e'); }
    const e = eOut3(dr), an = lerp(PI, 0.55, e), hx = lerp(0.34, 0.44, e), hy = lerp(-0.98, -1.12, e) + 0.02 * slump;
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(an);
    ctx.beginPath(); ctx.moveTo(-0.05, -0.08); ctx.lineTo(-0.045, -0.88); ctx.lineTo(0, -1.0); ctx.lineTo(0.045, -0.88); ctx.lineTo(0.05, -0.08); ctx.closePath(); dgBlobF('#c8ccd8', 0.022);
    ctx.beginPath(); ctx.moveTo(0, -0.12); ctx.lineTo(0, -0.9); ctx.strokeStyle = 'rgba(110,116,134,0.8)'; ctx.lineWidth = 0.014; ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-0.17, -0.1, 0.34, 0.06, 0.02); dgBlobF('#6a6e7c', 0.02); ctx.beginPath(); ctx.roundRect(-0.03, -0.05, 0.06, 0.2, 0.02); dgBlobF('#3a2a20', 0.02); ctx.beginPath(); ctx.arc(0, 0.17, 0.045, 0, 7); dgBlobF('#6a6e7c', 0.02);
    ctx.restore();
    dgLimb(0.2, -1.17, hx, hy, 0.13, '#7a7f8e'); ctx.beginPath(); ctx.arc(hx, hy, 0.07, 0, 7); dgBlobF('#5a5e6c');
    ctx.save(); ctx.translate(0.02, 0.05 * slump); ctx.rotate(0.12 * slump);
    ctx.beginPath(); ctx.moveTo(-0.08, -1.86); ctx.bezierCurveTo(-0.34, -1.9, -0.36, -2.1, -0.2, -2.12); ctx.bezierCurveTo(-0.12, -2.0, -0.06, -1.94, 0.02, -1.88); ctx.closePath(); dgBlobF('#5a1a22', 0.02);   // a dark plume
    ctx.beginPath(); ctx.roundRect(-0.23, -1.88, 0.47, 0.56, [0.17, 0.17, 0.05, 0.05]); dgBlobF('#8a8fa0'); ctx.fillStyle = 'rgba(255,255,255,0.26)'; ctx.beginPath(); ctx.ellipse(0.1, -1.76, 0.07, 0.05, -0.3, 0, 2 * PI); ctx.fill();
    ctx.beginPath(); ctx.ellipse(-0.1, -1.48, 0.05, 0.035, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(126,76,46,0.6)'; ctx.fill();
    const fl = Math.max(wh, clue > 0 ? (0.6 + 0.4 * Math.sin(t * 47)) * clue : 0), slit = fl > 0.02 ? `rgba(255,248,220,${0.5 + 0.5 * fl})` : fill > 0.02 ? `rgba(${lerp(12, 150, fill) | 0},${lerp(13, 238, fill) | 0},${lerp(18, 255, fill) | 0},1)` : '#0c0d12';
    ctx.beginPath(); ctx.roundRect(-0.02, -1.67, 0.27, 0.065, 0.02); ctx.fillStyle = slit; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.02; ctx.stroke();
    ctx.fillStyle = '#0c0d12'; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(0.1 + i * 0.05, -1.46, 0.012, 0, 7); ctx.fill(); }
    const m = ctx.getTransform(); vis = [(m.a * 0.13 + m.c * -1.64 + m.e) / dpr, (m.b * 0.13 + m.d * -1.64 + m.f) / dpr];
    ctx.restore();
  });
  if (vis && (fill > 0.02 || clue > 0.02 || wh > 0.02)) { const fl = Math.max(wh, clue > 0 ? (0.6 + 0.4 * Math.sin(t * 47)) * clue : 0), big = 1 + 0.9 * wh;
    if (fl > 0.02) { dgEmit(() => glow16(vis, IS * 0.6 * big, '255,246,210', 0.9 * fl)); dgLight(vis, IS * 2.4 * big, [255, 240, 200], 0.6 * fl + 0.25 * wh); }
    else { dgEmit(() => glow16(vis, IS * 0.5, '120,230,255', 0.85 * fill * a)); dgLight(vis, IS * 2.2, [90, 200, 255], 0.55 * fill * a); } }
  return vis;
}

// ---------------------------------------------------------------- the stranger in white, seen from behind; open hands raised; his fist on the doors
function dgStranger14(P, o) {
  const t = o.t || 0, a = clamp(o.a ?? 1), wk = clamp(o.walk || 0), hn = clamp(o.hands || 0), kn = clamp(o.knock || 0); if (a <= 0.01) return;
  const ph = t * 6.5, hop = Math.abs(Math.sin(ph)) * 0.035 * wk, sw = 0.05 * Math.sin(ph) * wk + 0.02 * Math.sin(t * 1.7);
  dgShadow(P, 0.46, 0.42 * a); let mid = null;
  dgIn(P, 1, 1, () => {
    ctx.globalAlpha = a; ctx.translate(0, -hop);
    for (const s of [-1, 1]) { const lift = Math.max(0, s * Math.cos(ph)) * 0.06 * wk; ctx.beginPath(); ctx.ellipse(s * 0.12, -0.02 - lift, 0.09, 0.05, 0, 0, 2 * PI); dgBlobF('#3a3442'); }
    const arm = (s, hx, hy, fist) => { dgLimb(s * 0.28, -1.36, hx, hy, 0.15, '#eceae2'); ctx.beginPath(); fist ? ctx.arc(hx, hy - 0.02, 0.075, 0, 7) : ctx.ellipse(hx, hy - 0.04, 0.065, 0.09, s * 0.25, 0, 2 * PI); dgBlobF('#e6cfb4', 0.02);
      if (!fist) { ctx.strokeStyle = 'rgba(120,90,70,0.7)'; ctx.lineWidth = 0.012; for (let i = -1; i <= 1; i++) { ctx.beginPath(); ctx.moveTo(hx + i * 0.025, hy - 0.08); ctx.lineTo(hx + i * 0.025, hy - 0.12); ctx.stroke(); } } };
    if (hn > 0.02) arm(-1, lerp(-0.34, -0.6, hn), lerp(-0.95, -1.86, hn), false);
    ctx.beginPath(); ctx.moveTo(-0.2, -1.55); ctx.quadraticCurveTo(-0.44, -1.5, -0.38, -1.18); ctx.lineTo(-0.47 - sw, -0.03); ctx.quadraticCurveTo(0, 0.04, 0.47 - sw, -0.03); ctx.lineTo(0.38, -1.18); ctx.quadraticCurveTo(0.44, -1.5, 0.2, -1.55); ctx.closePath();
    const g = ctx.createLinearGradient(0, -1.55, 0, 0); g.addColorStop(0, '#fbfaf3'); g.addColorStop(1, '#c4c7d6'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.028; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, -1.5); ctx.quadraticCurveTo(0.03 - sw * 0.5, -0.7, -sw * 0.8, -0.04); ctx.strokeStyle = 'rgba(140,140,166,0.55)'; ctx.lineWidth = 0.02; ctx.stroke();
    for (const x of [-0.24, 0.24]) { ctx.beginPath(); ctx.moveTo(x * 0.9, -1.3); ctx.quadraticCurveTo(x * 1.25 - sw * 0.6, -0.6, x * 1.5 - sw, -0.06); ctx.strokeStyle = 'rgba(150,150,176,0.4)'; ctx.lineWidth = 0.016; ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(-0.46 - sw, -0.1); ctx.quadraticCurveTo(0, -0.04, 0.46 - sw, -0.1); ctx.strokeStyle = '#d9b24a'; ctx.lineWidth = 0.055; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.25, -1.5); ctx.quadraticCurveTo(-0.31, -1.96, 0.0, -2.1); ctx.quadraticCurveTo(0.31, -1.96, 0.25, -1.5); ctx.quadraticCurveTo(0, -1.42, -0.25, -1.5); ctx.closePath(); dgBlobF('#f6f5ee');
    ctx.beginPath(); ctx.moveTo(-0.01, -2.07); ctx.quadraticCurveTo(0.06, -1.8, 0.02, -1.5); ctx.strokeStyle = 'rgba(150,150,176,0.55)'; ctx.lineWidth = 0.018; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.23, -1.52); ctx.quadraticCurveTo(0, -1.44, 0.23, -1.52); ctx.strokeStyle = '#d9b24a'; ctx.lineWidth = 0.035; ctx.stroke();
    if (hn > 0.02 || kn > 0.02) { const rx = lerp(lerp(0.34, 0.6, hn), 0.14, kn), ry = lerp(lerp(-0.95, -1.86, hn), -2.02, kn); arm(1, rx, ry, kn > 0.3); }
    const rk = clamp(o.rk || 0); if (o.reach && rk > 0.02 && hn <= 0.02 && kn <= 0.02) { const R = o.reach, s = R[0] < 0 ? -1 : 1, d = Math.hypot(R[0] - s * 0.28, R[1] + 1.36), m2 = Math.min(1, 0.95 / Math.max(0.01, d)), tx = s * 0.28 + (R[0] - s * 0.28) * m2, ty = -1.36 + (R[1] + 1.36) * m2; arm(s, lerp(s * 0.34, tx, eInOut3(rk)), lerp(-0.95, ty, eInOut3(rk)), true); }
    const m = ctx.getTransform(); mid = [(m.c * -1.1 + m.e) / dpr, (m.d * -1.1 + m.f) / dpr];
  });
  if (mid) { dgEmit(() => glow16(mid, IS * 1.5, '230,236,255', 0.22 * a)); dgLight(mid, IS * 3.2, [226, 232, 255], 0.4 * a); }
}

// ---------------------------------------------------------------- the surface items of the gate scene (dgTop sorts them)
function dgTopG(t) {
  const out = []; if (sv('gtOn', 0) < 0.5) return out; const C = DGK.cv;
  out.push({ k: -1e6, fn: () => gtAvenue(t) });
  out.push({ k: C[0] + C[1] + 2.25, fn: () => gtWall(t) });
  GT.tw.forEach((c, i) => out.push({ k: gtK(c[1]) + 0.05, fn: () => gtTower(c, t, i) }));
  out.push({ k: gtK(GT.dd) + 0.05, fn: () => gtDoors(t) });
  out.push({ k: gtK(2.2), fn: () => gtParapet(t) });
  const dw = clamp(sv('gtDw', 0));
  if (dw > 0.01) [[-3.3, 3.3, -1, 0], [3.3, 3.3, 1, 0.37], [0.75, 2.8, -1, 0.66]].forEach(([s, d, f, o], i) => { const W = gtW(s, d), ph = (t * 1.25 + o) % 1, sw = ph < 0.55 ? ph / 0.55 * 0.5 : 0.5 + (ph - 0.55) / 0.45 * 0.5;
    out.push({ k: gtK(d), fn: () => { const e = dgDwarfU(W, { f, sw, a: dw, k: 1.05, ham: 1 }); if (e) dgEmit(() => glow16(e, IS * 0.45, '120,255,140', 0.8 * dw));
      if (ph < 0.14) { const hp = gtP(s + f * 0.62, d - 0.05, 0.35), u = ph / 0.14; dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let j = 0; j < 9; j++) { const an = -PI / 2 + (hash(j + i * 20, 7171) - 0.5) * 2.2, r = IS * (0.3 + 1.0 * u) * (0.6 + 0.5 * hash(j, 7172));
        ctx.beginPath(); ctx.arc(hp[0] + Math.cos(an) * r, hp[1] + Math.sin(an) * r + IS * 0.6 * u * u, Math.max(0.6, IS * 0.04), 0, 7); ctx.fillStyle = `rgba(255,${190 + 50 * hash(j, 7173) | 0},120,${1 - u})`; ctx.fill(); } ctx.restore(); }); dgLight(hp, IS * 2, [255, 170, 90], 0.6 * (1 - u)); } } }); });
  const gA = clamp(sv('gdA', 0)), spg = clamp(sv('spG', 0)), gf = sv('gdFill', 0), gdr = clamp(sv('gdDraw', 0)), clue = clamp(sv('gdClue', 0)), mine = clamp(sv('gdMine', 0)), gw = clamp(sv('gdWhite', 0));
  if (gA > 0.01) GT.gd.forEach(([s, d], i) => { const r = i < GT.empty ? i : i - 1, emp = i === GT.empty, fi = emp ? 0 : clamp((gf - r * 0.1 - 0.3) / 0.03), jolt = emp ? 0 : Math.max(0, 1 - Math.abs(gf - r * 0.1 - 0.32) / 0.04);
    out.push({ k: gtK(d), fn: () => dgGuard14(gtW(s, d), { t, f: s < 0 ? 1 : -1, a: clamp(gA * 1.4 - (7 - i) * 0.05), fill: fi, draw: emp ? eOutBack(mine, 1.6) : gdr, clue: emp ? clue : 0, white: emp ? mine : 0.7 * gw, sd: i, jolt: emp ? 2.5 * Math.sin(PI * mine) : jolt }) }); });
  if (spg > 0.01) GT.gd.forEach(([s, d], i) => { if (i === GT.empty) return; const r = i < GT.empty ? i : i - 1, g = eInOut3(clamp(spg * 1.7 - r * 0.1)), v = clamp((gf - r * 0.1) / 0.32); if (g <= 0.01 || v >= 1) return;
    const S = [0, GT.dd + 0.4, 1.2], Hv = [s * 1.05, d - 0.15, 3.0 + 0.15 * Math.sin(t * 2 + i)], Cc = [s * 0.5, (GT.dd + d) / 2, 4.6], Hm = [s, d, 1.0];
    let p; if (v <= 0) { const u = g, w = 1 - u; p = [w * w * S[0] + 2 * w * u * Cc[0] + u * u * Hv[0], w * w * S[1] + 2 * w * u * Cc[1] + u * u * Hv[1], w * w * S[2] + 2 * w * u * Cc[2] + u * u * Hv[2]]; }
    else { const e = v * v; p = [lerp(Hv[0], Hm[0], e), lerp(Hv[1], Hm[1], e), lerp(Hv[2], Hm[2], e)]; }
    const W = gtW(p[0], p[1], p[2]), sc = v > 0 ? 1.05 - 0.6 * v : 1.05;
    out.push({ k: gtK(p[1]) + 0.1, fn: () => { const c = ip(W[0], W[1], W[2]); ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(sc, sc); ctx.translate(-c[0], -c[1]);
      dgSpiritH([W[0], W[1], W[2] - 0.75], { t, a: g * (v > 0.85 ? (1 - v) / 0.15 : 1), f: s < 0 ? 1 : -1, kneel: 0, atk: 0, sd: i * 1.37, kind: i }); ctx.restore();
      if (v > 0) dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const q = ip(W[0], W[1], W[2] + 0.6), q0 = gtP(Hv[0], Hv[1], Hv[2]); ctx.beginPath(); ctx.moveTo(q0[0], q0[1]); ctx.lineTo(q[0], q[1]); ctx.strokeStyle = `rgba(140,230,255,${0.5 * (1 - v)})`; ctx.lineWidth = IS * 0.3 * (1 - v) + 1; ctx.lineCap = 'round'; ctx.stroke(); ctx.restore(); });
      dgEmit(() => glow16(ip(W[0], W[1], W[2] - 0.1), IS * 0.9 * sc, '120,210,255', 0.35 * g)); dgLight(c, IS * 2.5, [90, 190, 255], 0.5 * g); } }); });
  if (ST.stD != null) { const d = sv('stD', 10), W = gtW(0, d); out.push({ k: gtK(d), fn: () => dgStranger14(W, { t, a: sv('stA', 1), walk: sv('stWalk', 0), hands: sv('stHands', 0), knock: sv('stKnock', 0) }) }); }
  const du = clamp(sv('gtDust', 0)), rise = clamp(sv('gtB', 0));
  if (du > 0.01 && rise > 0.01 && rise < 0.99) out.push({ k: 1e5, fn: () => { ctx.save(); for (let i = 0; i < 40; i++) { const side = i % 3, s = side === 2 ? (hash(i, 7181) - 0.5) * 6 : (side ? 4.4 : -4.4) + (hash(i, 7181) - 0.5) * 3, hTop = side === 2 ? GT.wl[4] + 2.2 * clamp((rise - 0.42) / 0.25) : GT.tH * eOut3(clamp(rise / 0.5)),
    u = (t * 0.6 + hash(i, 7182)) % 1, p = gtP(s, 2.6 + 1.5 * hash(i, 7183), Math.max(0, hTop - 0.2 - 1.2 * u) + (i % 4 === 0 ? 0 : -hTop * 0.6 * u));
    ctx.beginPath(); ctx.arc(p[0], p[1], IS * (0.18 + 0.4 * u), 0, 7); ctx.fillStyle = `rgba(176,170,160,${0.22 * du * (1 - u)})`; ctx.fill(); } ctx.restore(); } });
  if (typeof dgTopG17 === 'function') for (const a of dgTopG17(t)) out.push(a);
  if (typeof dgTopG18 === 'function') for (const a of dgTopG18(t)) out.push(a);
  if (typeof dgTopG19 === 'function') for (const a of dgTopG19(t)) out.push(a);
  if (typeof dgTopG20 === 'function') for (const a of dgTopG20(t)) out.push(a);
  if (typeof dgTopB20 === 'function') for (const a of dgTopB20(t)) out.push(a);
  if (typeof dgTopM21 === 'function') for (const a of dgTopM21(t)) out.push(a);
  if (typeof dgTopMinus21 === 'function') for (const a of dgTopMinus21(t)) out.push(a);
  if (typeof dgTopBook22 === 'function') for (const a of dgTopBook22(t)) out.push(a);
  if (typeof dgTopHero23 === 'function') for (const a of dgTopHero23(t)) out.push(a);
  return out;
}
