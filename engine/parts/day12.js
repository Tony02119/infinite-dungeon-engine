// =================================================================== Day 12 additions (9 Nov 2026)
// THE DRAGON HUNT and THE CITY OF THE ELVES. 200 houses rebuilt on the burned plots of Day 2; the north road, the dragon valley
// (cliff, cave, peaks, four-clawed tracks, bones); a great red dragon (walk, neck, wings, fire); nets, chains, burning lines, charred
// remains; Bin on his horse; 350 candles at the memorial; the cage that opens; the north-east road (river, ford, hills); the city of
// the elves: giant trees with decks and round houses, towers of living wood, rope bridges with lanterns, the great tree, the gate.
let D12 = null;
const DRED = [0.66, 0.11, 0.08], DREDD = [0.30, 0.05, 0.04], DREDL = [0.92, 0.32, 0.16], IVORY = [0.93, 0.87, 0.72], BARK = [0.36, 0.27, 0.20], BARKL = [0.58, 0.46, 0.34];
const CANOPY = [[0.12, 0.33, 0.19], [0.16, 0.42, 0.22], [0.22, 0.52, 0.26], [0.30, 0.60, 0.30]], ELFWALL = [0.93, 0.90, 0.80], ELFROOF = [[0.20, 0.52, 0.42], [0.30, 0.58, 0.34], [0.72, 0.62, 0.30], [0.26, 0.46, 0.58]];
function day12Data() {
  if (!D12) return;
  const d11 = C3.day11_count || 0;
  for (const h of H3) if (d11 && h.n - 5000 >= d11) { h.day = 12; h.k12 = h.n - 5000 - d11; }
  const E = D12.elves;
  E.all = [...E.trees, ...E.wild];
  for (const g of E.all) { g.cr = g.h * (g.type === 'great' ? 0.24 : g.type === 'wild' ? 0.3 : 0.22); g.deckH = []; const n = g.decks || 0; for (let k = 0; k < n; k++) g.deckH.push(g.h * (n === 1 ? 0.42 : 0.2 + 0.5 * k / (n - 1))); g.rd = g.w * (g.type === 'great' ? 2.5 : 1.9); }
}
function addLightP(p, r, c, a) { if (ST.night > 0.02) { const m = ctx.getTransform(); LIGHTS.push([m.a * p[0] + m.c * p[1] + m.e, m.b * p[0] + m.d * p[1] + m.f, r * sc * dpr, c, a]); } }
function near12(x, y, box, pad) { return inBox(x, y, box, pad); }
// ---------------------------------------------------------------- ground
function drawGround12(t, box) {
  if (!D12) return;
  const N = D12.north, E = D12.elves, NE = D12.ne;
  // --- the north: the road, the valley, the slope behind the cliff
  if (N.road.some(([x, y]) => inBox(x, y, box, 600))) { line(N.road, 'rgba(70,56,38,1)', 26); line(N.road, 'rgba(112,94,64,1)', 18); line(N.road, 'rgba(132,112,78,0.6)', 7); }
  const V = N.valley, Cl = N.cliff;
  if (inBox(V.x, V.y, box, 1800)) {
    // the slope between the cliff and the peaks
    ctx.fillStyle = '#4a4440'; ctx.fillRect(Cl.x0 - 1500, Cl.y - 1300, Cl.x1 - Cl.x0 + 3000, 1300);
    const sg = ctx.createLinearGradient(0, Cl.y - 1300, 0, Cl.y); sg.addColorStop(0, '#6c6a70'); sg.addColorStop(1, '#3c3632'); ctx.fillStyle = sg; ctx.fillRect(Cl.x0 - 1500, Cl.y - 1300, Cl.x1 - Cl.x0 + 3000, 1300);
    for (let k = 0; k < 160; k++) { const x = Cl.x0 - 1400 + hash(k, 301) * (Cl.x1 - Cl.x0 + 2800), y = Cl.y - 40 - hash(k, 302) * 1200, r = 10 + 40 * hash(k, 303); ell(x, y, r, r * 0.6); fs(`rgba(${70 + 40 * hash(k, 304)},${66 + 36 * hash(k, 304)},${64 + 34 * hash(k, 304)},0.85)`); }
    // the barren valley
    ell(V.x, V.y, V.rx + 120, V.ry + 90); fs('rgba(70,62,46,0.85)');
    ell(V.x, V.y, V.rx, V.ry); fs('#6a5f4e');
    const vg = ctx.createRadialGradient(V.x, V.y - 200, 50, V.x, V.y, V.rx); vg.addColorStop(0, 'rgba(120,108,88,0.9)'); vg.addColorStop(1, 'rgba(80,70,54,0)'); ctx.fillStyle = vg; ell(V.x, V.y, V.rx, V.ry); ctx.fill();
    for (let k = 0; k < 220; k++) { const a = hash(k, 311) * 2 * PI, r = Math.sqrt(hash(k, 312)), x = V.x + Math.cos(a) * V.rx * r, y = V.y + Math.sin(a) * V.ry * r, s = 3 + 12 * hash(k, 313) ** 2;
      ell(x + s * 0.3, y + s * 0.3, s, s * 0.7); fs('rgba(30,26,20,0.35)'); ell(x, y, s, s * 0.7); fs(`rgba(${110 + 40 * hash(k, 314)},${102 + 36 * hash(k, 314)},${92 + 30 * hash(k, 314)},1)`); ell(x - s * 0.25, y - s * 0.25, s * 0.45, s * 0.3); fs('rgba(200,195,185,0.35)'); }
    for (let k = 0; k < 18; k++) { const x = V.x + (hash(k, 321) - 0.5) * V.rx * 1.6, y = V.y + (hash(k, 322) - 0.5) * V.ry * 1.4, r = 30 + 60 * hash(k, 323); ell(x, y, r, r * 0.6); fs('rgba(28,22,18,0.35)'); }   // old scorch marks
    // tracks: four-clawed prints, deep
    for (const [x, y, sd] of N.tracks) { const X = V.x + x, Y = y; ell(X, Y, 11, 12); fs('rgba(40,32,24,0.75)'); ell(X, Y + 1, 8.5, 9); fs('rgba(60,50,38,0.8)');
      for (let c = -1; c <= 1; c++) { ell(X + c * 6, Y - 13 + Math.abs(c) * 2, 3.4, 4.5); fs('rgba(40,32,24,0.8)'); poly([[X + c * 6 - 2, Y - 16 + Math.abs(c) * 2], [X + c * 6 + 2, Y - 16 + Math.abs(c) * 2], [X + c * 8, Y - 25 + Math.abs(c) * 3]]); fs('rgba(26,20,14,0.95)'); }
      poly([[X + sd * 6, Y + 8], [X + sd * 9, Y + 6], [X + sd * 12, Y + 17]]); fs('rgba(26,20,14,0.95)'); }
    // bones and broken gear
    for (const [x, y, k, r] of N.bones) { ctx.save(); ctx.translate(x, y); ctx.rotate(r);
      if (k === 0) { for (let j = -3; j <= 3; j++) { ctx.beginPath(); ctx.ellipse(0, j * 4, 12, 3, 0, PI * 1.1, PI * 1.9); ctx.strokeStyle = css(IVORY); ctx.lineWidth = 1.6; ctx.stroke(); } line([[0, -14], [0, 14]], css(IVORY.map(v => v * 0.9)), 2.2); }
      else if (k === 1) { ell(0, 0, 6, 5); fs(css(IVORY), 'rgba(80,70,50,0.8)', 0.6); ell(-2, -1, 1.3, 1.3); fs('#2a2018'); ell(2, -1, 1.3, 1.3); fs('#2a2018'); rect8(-3, 3, 6, 2, css(IVORY.map(v => v * 0.85))); }
      else if (k === 2) { line([[-14, 0], [14, 0]], css(IVORY), 2.4); for (const s of [-1, 1]) { ell(s * 14, -1.5, 2, 1.6); fs(css(IVORY)); ell(s * 14, 1.5, 2, 1.6); fs(css(IVORY)); } }
      else { ell(0, 0, 7, 7); fs('rgba(90,60,40,1)', 'rgba(40,26,16,1)', 1); line([[-4, -4], [4, 4]], 'rgba(40,26,16,1)', 1.2); }
      ctx.restore(); }
  }
  // --- scorched ground (persistent) and ground fires
  const SZ = ST.scorch12 && ST.scorch12.z;
  if (SZ) for (const [x, y, rx, ry, t0, dur] of SZ) { if (t < t0 || !inBox(x, y, box, rx + 100)) continue;
    const a = clamp((t - t0) / (dur + 0.4)); ell(x, y, rx * 1.1 * a + 2, ry * 1.1 * a + 2); fs('rgba(22,16,12,0.85)'); ell(x, y, rx * 0.8 * a + 1, ry * 0.8 * a + 1); fs('rgba(12,8,6,0.75)');
    const hot = clamp(1 - (t - t0 - dur) / 7); if (hot > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let k = 0; k < 26; k++) { const u = hash(k, x) * 2 * PI, r = Math.sqrt(hash(k, y)), fx = x + Math.cos(u) * rx * r * a, fy = y + Math.sin(u) * ry * r * a, f = 0.6 + 0.4 * Math.sin(t * 13 + k);
      ell(fx, fy, 3 * f + 1, 2 * f + 0.6); fs(`rgba(255,${110 + 80 * hash(k, 9)},30,${0.55 * hot})`); } ctx.restore(); addLight(x, y, 6, rx * 1.4, [1, 0.45, 0.12], 0.8 * hot); } }
  // --- the north-east: road, river, ford
  if (NE.road.some(([x, y]) => inBox(x, y, box, 700))) { line(NE.road, 'rgba(66,54,36,1)', 22); line(NE.road, 'rgba(104,88,60,1)', 15); line(NE.road, 'rgba(126,108,76,0.55)', 5); }
  if (NE.river.some(([x, y]) => inBox(x, y, box, 600))) { stream(NE.river, 44);
    const [fx, fy] = NE.ford; for (let k = 0; k < 26; k++) { const a = hash(k, 341) * 2 * PI, r = 30 * Math.sqrt(hash(k, 342)); ell(fx + Math.cos(a) * r * 1.4, fy + Math.sin(a) * r, 6 + 4 * hash(k, 343), 4 + 3 * hash(k, 343)); fs('rgba(150,146,136,0.95)', 'rgba(70,66,60,0.8)', 0.6); } }
  // --- the city of the elves
  if (inBox(E.x, E.y, box, E.r + 1300)) drawElfGround12(t, box);
}
function drawCandles12(n, t) {
  const [cx, cy] = D4.memorial.center, rings = [34, 41, 48, 55, 62, 69, 76]; let k = 0;
  const tot = rings.reduce((s, r) => s + r, 0);
  for (const r of rings) { const m = Math.round(350 * r / tot); for (let j = 0; j < m && k < n; j++, k++) {
    const a = (j + (r % 2) * 0.5) / m * 2 * PI, x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r * 0.9;
    const b = P(x, y, 0), tp = P(x, y, 4.5); line([b, tp], 'rgba(240,232,210,1)', 1.6);
    const f = 1 + 0.25 * Math.sin(t * 11 + k * 1.7); ell(tp[0], tp[1] - 1.6 * f, 1.1 * f, 2.2 * f); fs('rgba(255,200,90,0.95)'); ell(tp[0], tp[1] - 1.2, 0.5, 1); fs('rgba(255,250,220,1)');
    if (k % 12 === 0) addLight(x, y, 5, 22, [1, 0.72, 0.35], 0.3); } }
}
// ---------------------------------------------------------------- the city of the elves: ground
function drawElfGround12(t, box) {
  const E = D12.elves, X = E.x, Y = E.y, R = E.r, night = ST.night;
  ell(X, Y, R + 260, R + 260); fs('#1d3420');
  const g = ctx.createRadialGradient(X, Y, 200, X, Y, R + 260); g.addColorStop(0, 'rgba(70,110,64,0.9)'); g.addColorStop(0.7, 'rgba(40,74,44,0.6)'); g.addColorStop(1, 'rgba(29,52,32,0)'); ctx.fillStyle = g; ell(X, Y, R + 260, R + 260); ctx.fill();
  for (let k = 0; k < 420; k++) { const a = hash(k, 401) * 2 * PI, r = (R + 200) * Math.sqrt(hash(k, 402)), x = X + Math.cos(a) * r, y = Y + Math.sin(a) * r; if (!inBox(x, y, box, 80)) continue; ell(x, y, 20 + 50 * hash(k, 403), 14 + 30 * hash(k, 403)); fs(hash(k, 404) > 0.5 ? 'rgba(52,92,50,0.55)' : 'rgba(34,66,40,0.55)'); }
  for (const S of E.streams) stream(S, 26);
  const [px, py, prx, pry] = E.pond; ell(px, py, prx + 14, pry + 12); fs('#3e5a3a'); ell(px, py, prx, pry); fs('#2e6a78'); ell(px - prx * 0.2, py - pry * 0.25, prx * 0.6, pry * 0.4); fs('rgba(150,210,220,0.35)');
  for (let k = 0; k < 24; k++) { const a = hash(k, 411) * 2 * PI, r = 0.75 * Math.sqrt(hash(k, 412)); ell(px + Math.cos(a) * prx * r, py + Math.sin(a) * pry * r, 7, 5); fs('rgba(70,140,70,0.95)'); if (k % 4 === 0) { ell(px + Math.cos(a) * prx * r + 2, py + Math.sin(a) * pry * r - 1, 2, 1.6); fs('rgba(250,220,240,1)'); } }
  // the avenue from the gate to the great tree, the plaza
  const [gx, gy] = E.gate; line([[gx, gy], [X, Y]], 'rgba(90,96,84,1)', 46); line([[gx, gy], [X, Y]], 'rgba(196,196,176,1)', 36);
  const L = Math.hypot(X - gx, Y - gy), ux = (X - gx) / L, uy = (Y - gy) / L;
  for (let s = 30; s < L - 260; s += 22) { for (const sd of [-1, 1]) { const x = gx + ux * s - uy * 21 * sd, y = gy + uy * s + ux * 21 * sd; ell(x, y, 2.6, 2.2); fs(`rgba(${night > 0.3 ? 200 : 170},255,${night > 0.3 ? 210 : 190},0.95)`); if (((s / 22) | 0) % 3 === 0) addLight(x, y, 2, 30, [0.55, 1, 0.7], 0.6); } }
  for (let s = 0; s < L - 260; s += 9) line([[gx + ux * s - uy * 17, gy + uy * s + ux * 17], [gx + ux * s + uy * 17, gy + uy * s - ux * 17]], 'rgba(150,150,132,0.35)', 0.8);
  ell(X, Y, 300, 300); fs('rgba(200,198,180,1)', 'rgba(90,96,84,1)', 6);
  for (const r of [120, 170, 220, 270]) { ell(X, Y, r, r); fs(null, 'rgba(150,150,130,0.7)', 2); }
  for (let k = 0; k < 24; k++) { const a = k / 24 * 2 * PI; line([[X + Math.cos(a) * 120, Y + Math.sin(a) * 120], [X + Math.cos(a) * 270, Y + Math.sin(a) * 270]], 'rgba(150,150,130,0.55)', 1.6); const lx = X + Math.cos(a + 0.13) * 245, ly = Y + Math.sin(a + 0.13) * 245; ell(lx, ly, 9, 5, a); fs('rgba(110,170,110,0.6)'); }
  // glowing mushrooms and fireflies
  for (let k = 0; k < 260; k++) { const a = hash(k, 421) * 2 * PI, r = R * Math.sqrt(hash(k, 422)), x = X + Math.cos(a) * r, y = Y + Math.sin(a) * r; if (r < 320 || !inBox(x, y, box, 30)) continue;
    for (let j = 0; j < 4; j++) { const mx = x + (hash(k, j + 430) - 0.5) * 16, my = y + (hash(k, j + 440) - 0.5) * 10; ell(mx, my, 2.4, 1.8); fs(night > 0.25 ? 'rgba(120,255,220,0.95)' : 'rgba(220,240,230,0.9)'); }
    if (k % 3 === 0) addLight(x, y, 2, 34, [0.4, 1, 0.85], 0.55); }
  // paths from the plaza to the trees
  for (const q of E.trees) { if (q.type === 'great') continue; const d = Math.hypot(q.x - X, q.y - Y); if (d > 1300 || hash(q.seed || 1, 7) < 0.5) continue; ctx.beginPath(); ctx.moveTo(X + (q.x - X) / d * 300, Y + (q.y - Y) / d * 300); ctx.quadraticCurveTo((X + q.x) / 2 + (hash(q.seed, 3) - 0.5) * 200, (Y + q.y) / 2 + (hash(q.seed, 4) - 0.5) * 200, q.x, q.y + q.w * 1.5); ctx.strokeStyle = 'rgba(170,170,150,0.6)'; ctx.lineWidth = 8; ctx.stroke(); }
}
// ---------------------------------------------------------------- tall things
function draws12(box, draw) {
  if (!D12) return;
  const N = D12.north, E = D12.elves, NE = D12.ne;
  N.peaks.forEach((q, k) => { if (inBox(q[0], q[1], box, q[2] + q[3])) draw.push([q[1], 19, { p: q, k: 1000 + k }]); });
  if (inBox(N.cliff.x0, N.cliff.y, box, 1400) || inBox(N.cliff.x1, N.cliff.y, box, 1400)) draw.push([N.cliff.y, 31, 'cliff']);
  for (const hl of NE.hills) if (inBox(hl[0], hl[1], box, hl[2] + 200)) draw.push([hl[1] - hl[2] * 0.4, 17, hl]);
  if (inBox(E.x, E.y, box, E.r + 2000)) {
    for (const q of E.all) if (inBox(q.x, q.y - q.h * 0.7, box, q.h + q.cr + 60)) draw.push([q.y, 32, { gt: q }]);
    for (const [i, j] of E.bridges) { const a = E.trees[i], b = E.trees[j]; if (inBox((a.x + b.x) / 2, (a.y + b.y) / 2 - 200, box, 700)) draw.push([(a.y + b.y) / 2 + 0.5, 33, { br: [a, b] }]); }
    if (inBox(E.gate[0], E.gate[1], box, 500)) draw.push([E.gate[1] + 2, 36, 'gate']);
  }
  if (sv('drag12', 0) > 0) { const y = sv('dy12', 0), C = N.cliff; draw.push([y < C.y + 40 && y > C.y - 400 ? C.y + 1 : y + 40, 34, 'dragon']); }
  if (ST.nets12 || ST.chains12) draw.push([1e7, 35, 'fx']);
}
function drawPart12(o, t, sun) {
  if (o === 'cliff') return drawCliff12(t);
  if (o === 'dragon') return drawDragon12(t);
  if (o === 'fx') return drawNetsChains12(t);
  if (o === 'gate') return drawElfGate12(t);
  if (o.gt) return drawGiant12(o.gt, t);
  if (o.br) return drawBridge12(o.br[0], o.br[1], t);
}
// ---------------------------------------------------------------- the cliff and the cave
function cavePath12() { const Cv = D12.north.cave, C = D12.north.cliff, w = Cv.w / 2, h = Cv.h; const pts = []; for (let k = 0; k <= 20; k++) { const a = PI - k / 20 * PI, x = Cv.x + Math.cos(a) * w, z = Math.sin(a) * h * (0.9 + 0.1 * hash(k, 501)); pts.push(L8(x, C.y + 1, z)); } return pts; }
function drawCliff12(t) {
  const C = D12.north.cliff, H = C.h, Cv = D12.north.cave;
  const top = []; for (let k = 0; k <= 40; k++) { const x = lerp(C.x0 - 260, C.x1 + 260, k / 40), edge = Math.min(1, Math.min(k, 40 - k) / 6); top.push([x, H * edge * (0.75 + 0.35 * hash(k, 511))]); }
  const face = [L8(C.x0 - 260, C.y, 0), ...top.map(([x, z]) => L8(x, C.y, z)), L8(C.x1 + 260, C.y, 0)];
  poly(face); const g = ctx.createLinearGradient(0, L8(0, C.y, H)[1], 0, L8(0, C.y, 0)[1]); g.addColorStop(0, '#8a8480'); g.addColorStop(0.5, '#6a625c'); g.addColorStop(1, '#3e3832'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = 'rgba(30,26,22,0.9)'; ctx.lineWidth = 2; ctx.stroke();
  ctx.save(); poly(face); ctx.clip();
  for (let k = 0; k < 9; k++) { const z = H * (0.12 + k * 0.1); ctx.beginPath(); for (let j = 0; j <= 30; j++) { const x = lerp(C.x0 - 260, C.x1 + 260, j / 30), p = L8(x, C.y, z + 6 * Math.sin(j * 0.9 + k)); j ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } ctx.strokeStyle = 'rgba(40,34,30,0.35)'; ctx.lineWidth = 1.4; ctx.stroke(); }
  for (let k = 0; k < 40; k++) { const x = lerp(C.x0 - 240, C.x1 + 240, hash(k, 521)), z = H * hash(k, 522); line([L8(x, C.y, z), L8(x + (hash(k, 523) - 0.5) * 20, C.y, z - 10 - 20 * hash(k, 524)), L8(x + (hash(k, 525) - 0.5) * 30, C.y, z - 30)], 'rgba(30,26,22,0.5)', 1); }
  for (let k = 0; k < 60; k++) { const x = lerp(C.x0 - 240, C.x1 + 240, hash(k, 531)), z = H * hash(k, 532), p = L8(x, C.y, z); ell(p[0], p[1], 8 + 10 * hash(k, 533), 5); fs(`rgba(${150 + 40 * hash(k, 534)},${142 + 40 * hash(k, 534)},${136 + 40 * hash(k, 534)},0.2)`); }
  // soot fan above the mouth
  const m = L8(Cv.x, C.y, Cv.h * 0.9), sg = ctx.createRadialGradient(m[0], m[1], 10, m[0], m[1] - 30, 160); sg.addColorStop(0, 'rgba(10,8,6,0.85)'); sg.addColorStop(1, 'rgba(10,8,6,0)'); ctx.fillStyle = sg; ctx.fillRect(m[0] - 200, m[1] - 200, 400, 300);
  ctx.restore();
  // the mouth: a black arch with rock teeth
  const arch = cavePath12(); poly(arch); const ag = ctx.createLinearGradient(0, arch[10][1], 0, arch[0][1]); ag.addColorStop(0, '#000'); ag.addColorStop(1, '#0d0a08'); ctx.fillStyle = ag; ctx.fill(); ctx.strokeStyle = '#1a1410'; ctx.lineWidth = 5; ctx.stroke();
  for (let k = 2; k < 19; k += 2) { const p = arch[k], q = L8(lerp(Cv.x - Cv.w / 2, Cv.x + Cv.w / 2, k / 20), C.y + 1, 0); const z = (p[1] - q[1]); poly([[p[0] - 4, p[1]], [p[0] + 4, p[1]], [p[0] + (hash(k, 541) - 0.5) * 3, p[1] + 10 + 8 * hash(k, 542)]]); fs('#4a4038'); }
  // boulders at the foot
  for (let k = 0; k < 26; k++) { const x = lerp(C.x0 - 220, C.x1 + 220, hash(k, 551)); if (Math.abs(x - Cv.x) < Cv.w * 0.7) continue; const y = C.y + 8 + 30 * hash(k, 552), r = 10 + 22 * hash(k, 553), p = L8(x, y, r * 0.5);
    ell(x + 5, y + 5, r, r * 0.5); fs('rgba(0,0,0,0.3)'); ell(p[0], p[1], r, r * 0.75); fs('#6e665e', '#2e2824', 1.2); ell(p[0] - r * 0.3, p[1] - r * 0.3, r * 0.45, r * 0.3); fs('rgba(190,184,176,0.35)'); }
}
// ---------------------------------------------------------------- the dragon
// state: drag12, dx12, dy12, drot12 (heading, 0 = east, PI/2 = south), dz12 (altitude), dwing12 (0 folded .. 1 spread), dflap12 (flaps a second),
// dneck12 (0 low .. 1 reared), djaw12 (0..1), dfire12 (0..1), dfireL12 (length), daim12 (fire angle vs heading), dwalk12 (steps a second), dk12 (scale), ddark12 (0..1 darkness, inside the cave)
function drawDragon12(t) {
  const x = sv('dx12', 0), y = sv('dy12', 0), r = sv('drot12', PI / 2), z = sv('dz12', 0), K = sv('dk12', 1), wing = clamp(sv('dwing12', 0.15)), flap = sv('dflap12', 0), neck = clamp(sv('dneck12', 0.3)), jaw = clamp(sv('djaw12', 0)), fire = clamp(sv('dfire12', 0)), walk = sv('dwalk12', 0), aim = sv('daim12', 0), dark = clamp(sv('ddark12', 0));
  const fx = Math.cos(r), fy = Math.sin(r), sx = -fy, sy = fx;
  const W = (u, v, h) => L8(x + (fx * u + sx * v) * K, y + (fy * u + sy * v) * K, z + h * K);
  const G = (u, v) => [x + (fx * u + sx * v) * K, y + (fy * u + sy * v) * K];
  const C = D12.north.cliff, Cv = D12.north.cave, clipCave = z < 5 && y - 160 * K < C.y && y > C.y - 600;
  ctx.save();
  if (clipCave) { const arch = cavePath12(), b0 = L8(C.x0 - 3000, C.y, 0); ctx.beginPath(); ctx.moveTo(arch[0][0], arch[0][1]); for (const p of arch) ctx.lineTo(p[0], p[1]); ctx.closePath(); ctx.rect(b0[0], b0[1], 8000, 4000); ctx.clip(); }
  // shadow
  const sh = clamp(1 - z / 700) * (clipCave ? 0.4 : 1);
  ctx.save(); ctx.globalAlpha = 0.38 * sh; ctx.translate(z * 0.35, z * 0.22);
  poly([G(60, 0), G(20, 24), G(-60, 18), G(-170, 0), G(-60, -18), G(20, -24)]); fs('#000');
  if (wing > 0.3) { for (const sd of [-1, 1]) poly([G(26, 14 * sd), G(20 + 10 * wing, (40 + 110 * wing) * sd), G(-60 * wing, (60 + 120 * wing) * sd), G(-40, 16 * sd)]); fs('#000'); }
  ctx.restore();
  const ph = t * walk * 2 * PI, swayT = t * 1.6;
  // legs (behind the body)
  const legs = [[34, -1, 0], [34, 1, PI], [-32, -1, PI], [-32, 1, 0]];
  for (const [u, sd, o] of legs) { const st = walk > 0 ? Math.sin(ph + o) : 0, lift = walk > 0 ? Math.max(0, Math.cos(ph + o)) * 6 : 0, tuck = clamp(z / 60);
    const hip = W(u, 15 * sd, 14), knee = W(u - 6 + st * 6, 30 * sd, 9 + lift * 0.6 + tuck * 8), foot = W(u + st * 14 - tuck * 16, 32 * sd, lift + tuck * 10);
    line([hip, knee, foot], css(DREDD), 9 * K); line([hip, knee, foot], css(DRED.map(v => v * 0.8)), 5.5 * K);
    for (let c = -1; c <= 1; c++) { const tip = W(u + st * 14 + 7 - tuck * 16, (32 + c * 4) * sd, lift + tuck * 10); line([foot, tip], css(IVORY), 1.6 * K); } }
  // tail
  const tail = []; for (let i = 0; i <= 14; i++) { const u = -40 - i * 10, v = Math.sin(swayT + i * 0.42) * i * (1.4 + walk * 0.6); tail.push([u, v, Math.max(2, 14 - i * 0.9)]); }
  for (let i = 0; i < tail.length - 1; i++) { const [u0, v0, h0] = tail[i], [u1, v1, h1] = tail[i + 1], w = (21 - i * 1.35) * K; line([W(u0, v0, h0), W(u1, v1, h1)], css(DREDD), w + 2.5); }
  for (let i = 0; i < tail.length - 1; i++) { const [u0, v0, h0] = tail[i], [u1, v1, h1] = tail[i + 1], w = (21 - i * 1.35) * K; line([W(u0, v0, h0), W(u1, v1, h1)], css(DRED), w); line([W(u0, v0 - 3, h0 + 2), W(u1, v1 - 3, h1 + 2)], css(DREDL.map(v => v * 0.9)), w * 0.25); }
  for (let i = 1; i < tail.length - 2; i++) { const [u, v, h] = tail[i], a = W(u + 4, v, h + 1), b = W(u - 4, v, h + 1), c = W(u, v, h + 9 - i * 0.4); poly([a, b, c]); fs(css(IVORY), 'rgba(60,40,20,0.7)', 0.5); }
  const tt = tail[tail.length - 1]; poly([W(tt[0], tt[1] - 7, tt[2]), W(tt[0] - 22, tt[1], tt[2]), W(tt[0], tt[1] + 7, tt[2])]); fs(css(DREDD));               // the tail blade
  // wings
  const flp = flap > 0 ? Math.sin(t * flap * 2 * PI) : 0;
  for (const sd of [-1, 1]) {
    const e = (20 + 70 * flp) * wing, sp = 0.15 + 0.85 * wing;
    const sh0 = [24, 14 * sd, 26], wr = [22 + 26 * sp, (18 + 70 * sp) * sd, 26 + e * 0.6 + 10 * sp];
    const tips = [0, 1, 2, 3].map(k => [wr[0] + (12 - 40 * k) * sp - 30 * (1 - sp) * (k + 1), wr[1] + ((96 - 26 * k) * sp + 8) * sd, wr[2] + e * (1 - k * 0.15)]);
    const root = [-36, 14 * sd, 22];
    const M = [W(...sh0), W(...wr)]; for (let k = 0; k < 4; k++) { M.push(W(...tips[k])); const nx = k < 3 ? tips[k + 1] : root, mid = [(tips[k][0] + nx[0]) / 2 + 10 * sp, (tips[k][1] + nx[1]) / 2 - 12 * sd * sp, (tips[k][2] + nx[2]) / 2 - 6]; M.push(W(...mid)); }
    M.push(W(...root));
    poly(M); const mg = ctx.createLinearGradient(M[1][0], M[1][1], M[5][0], M[5][1]); mg.addColorStop(0, 'rgba(120,20,16,0.97)'); mg.addColorStop(1, 'rgba(70,10,10,0.9)'); ctx.fillStyle = mg; ctx.fill(); ctx.strokeStyle = css(DREDD); ctx.lineWidth = 1.6; ctx.stroke();
    for (let k = 0; k < 4; k++) { line([W(...wr), W(...tips[k])], css(DREDD), 2.6 * K); line([W(...wr), W(...tips[k])], css(DRED.map(v => v * 1.2)), 1.1 * K); }
    line([W(...sh0), W(...wr)], css(DREDD), 5 * K); line([W(...sh0), W(...wr)], css(DRED), 3 * K);
    const cl = W(wr[0] + 6, wr[1], wr[2] + 2); poly([[cl[0] - 2, cl[1]], [cl[0] + 2, cl[1]], [cl[0], cl[1] - 7 * K]]); fs(css(IVORY));
    for (let k = 0; k < 3; k++) { const a = tips[k], b = tips[k + 1]; line([W(...a), W((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 * 0.9, (a[2] + b[2]) / 2 - 4)], 'rgba(160,40,30,0.35)', 0.8); }
  }
  // body
  const prof = u => 26 * Math.sqrt(Math.max(0, 1 - (u / 52) ** 2));
  const bodyL = [], bodyR = []; for (let u = -50; u <= 52; u += 6) { bodyL.push(W(u, -prof(u), 18)); bodyR.push(W(u, prof(u), 18)); }
  poly([...bodyL, ...bodyR.reverse()]); const bg = ctx.createLinearGradient(...W(0, -26, 18), ...W(0, 26, 18)); bg.addColorStop(0, css(DREDL)); bg.addColorStop(0.45, css(DRED)); bg.addColorStop(1, css(DREDD)); ctx.fillStyle = bg; ctx.fill(); ctx.strokeStyle = css(DREDD.map(v => v * 0.7)); ctx.lineWidth = 2; ctx.stroke();
  for (let row = -2; row <= 2; row++) for (let u = -42; u <= 44; u += 7) { const v = row * 8, p = W(u + (row % 2) * 3.5, v, 20); if (Math.abs(v) > prof(u) - 3) continue; ctx.beginPath(); ctx.arc(p[0], p[1], 3.2 * K, 0.15 * PI, 0.85 * PI); ctx.strokeStyle = 'rgba(40,6,4,0.45)'; ctx.lineWidth = 0.9; ctx.stroke(); }
  line([W(-10, -18, 21), W(12, -14, 21)], 'rgba(230,190,170,0.6)', 1.4); line([W(-20, 12, 21), W(-2, 18, 21)], 'rgba(230,190,170,0.5)', 1.2);                  // old scars
  for (let u = 42; u >= -44; u -= 8) { const a = W(u + 4, 0, 22), b = W(u - 4, 0, 22), c = W(u, 0, 34 - Math.abs(u) * 0.06); poly([a, b, c]); fs(css(IVORY), 'rgba(70,46,24,0.8)', 0.6); }   // dorsal spikes
  // neck and head
  const sway = Math.sin(t * 0.9) * 6 * (1 - fire * 0.7), hU = 44 + 70 * (1 - 0.32 * neck), hH = 22 + 56 * neck, hV = sway + Math.sin(aim) * 30;
  const neckP = []; for (let i = 0; i <= 8; i++) { const s = i / 8, e = s * s * (3 - 2 * s); neckP.push([lerp(44, hU, s), hV * s * s, lerp(22, hH, e)]); }
  for (let i = 0; i < 8; i++) { const w = (19 - i * 0.9) * K; line([W(...neckP[i]), W(...neckP[i + 1])], css(DREDD), w + 2.5); }
  for (let i = 0; i < 8; i++) { const w = (19 - i * 0.9) * K; line([W(...neckP[i]), W(...neckP[i + 1])], css(DRED), w); line([W(neckP[i][0], neckP[i][1] - 3, neckP[i][2] + 2), W(neckP[i + 1][0], neckP[i + 1][1] - 3, neckP[i + 1][2] + 2)], css(DREDL.map(v => v * 0.9)), w * 0.25); }
  for (let i = 1; i < 8; i++) { const [u, v, h] = neckP[i], a = W(u + 3, v, h + 4), b = W(u - 3, v, h + 4), c = W(u, v, h + 13); poly([a, b, c]); fs(css(IVORY), 'rgba(70,46,24,0.8)', 0.5); }
  const ha = aim + Math.atan2(hV - neckP[7][1], hU - neckP[7][0]) * 0.6, hfx = Math.cos(ha), hfy = Math.sin(ha);
  const Hd = (a, b, h) => W(hU + hfx * a - hfy * b, hV + hfy * a + hfx * b, hH + h);
  if (jaw > 0.05) { poly([Hd(2, -9, -1), Hd(36, -5 - jaw * 4, -4 - jaw * 8), Hd(36, 5 + jaw * 4, -4 - jaw * 8), Hd(2, 9, -1)]); fs(css(DREDD.map(v => v * 0.8)));
    poly([Hd(6, -6, 0), Hd(33, -3 - jaw * 3, -2 - jaw * 5), Hd(33, 3 + jaw * 3, -2 - jaw * 5), Hd(6, 6, 0)]); fs(fire > 0.05 ? 'rgba(255,190,80,1)' : '#3a0806');
    for (let k = 0; k < 6; k++) { const a = 10 + k * 4.2; for (const sd of [-1, 1]) { const p = Hd(a, sd * (5 + jaw * 2), -1 - jaw * 3); poly([[p[0] - 1, p[1]], [p[0] + 1, p[1]], [p[0], p[1] + 2.4 * K]]); fs(css(IVORY)); } } }
  poly([Hd(-8, -12, 4), Hd(14, -10, 6), Hd(36, -4, 3), Hd(40, 0, 2), Hd(36, 4, 3), Hd(14, 10, 6), Hd(-8, 12, 4)]); const hg = ctx.createLinearGradient(...Hd(0, -12, 6), ...Hd(0, 12, 6)); hg.addColorStop(0, css(DREDL)); hg.addColorStop(1, css(DREDD)); ctx.fillStyle = hg; ctx.fill(); ctx.strokeStyle = css(DREDD.map(v => v * 0.6)); ctx.lineWidth = 1.6; ctx.stroke();
  line([Hd(0, -6, 7), Hd(30, -3, 4)], 'rgba(40,6,4,0.4)', 1); line([Hd(0, 6, 7), Hd(30, 3, 4)], 'rgba(40,6,4,0.4)', 1);
  for (const sd of [-1, 1]) { const broken = sd > 0, L = broken ? 14 : 34; ctx.beginPath(); const p0 = Hd(-4, 10 * sd, 7), p1 = Hd(-18, (16 + L * 0.3) * sd, 14), p2 = Hd(-4 - L, (14 + L * 0.35) * sd, 18 + L * 0.2); ctx.moveTo(p0[0], p0[1]); ctx.quadraticCurveTo(p1[0], p1[1], p2[0], p2[1]); ctx.strokeStyle = css(IVORY); ctx.lineWidth = (broken ? 5 : 5.5) * K; ctx.stroke(); ctx.strokeStyle = 'rgba(90,70,40,0.6)'; ctx.lineWidth = 1; ctx.stroke(); if (broken) { ell(p2[0], p2[1], 2.6 * K, 2 * K); fs('rgba(200,180,140,1)'); } }
  for (let k = 0; k < 4; k++) for (const sd of [-1, 1]) { const p = Hd(-6 - k * 4, (11 + k) * sd, 5); poly([[p[0] - 1.2, p[1]], [p[0] + 1.2, p[1]], [p[0] + sd * 2, p[1] - 5 * K]]); fs(css(IVORY)); }
  const eyes = [-1, 1].map(sd => Hd(16, 7 * sd, 7));
  const drawEyes = a => { for (const e of eyes) { ell(e[0], e[1], 3.4 * K, 1.8 * K, ha); fs(`rgba(255,${200 + 40 * fire},40,${a})`); ell(e[0], e[1], 0.8 * K, 1.6 * K, ha); fs(`rgba(30,10,0,${a})`); addLightP(e, 26, [1, 0.8, 0.2], 0.8 * a); } };
  drawEyes(1);
  if (fire < 0.05 && neck > 0.2) { for (let k = 0; k < 4; k++) { const age = (t * 0.6 + k / 4) % 1, p = Hd(42 + age * 20, (k % 2 ? 4 : -4) + age * 6, 2 + age * 18); ell(p[0], p[1], 3 + age * 10, 2 + age * 7); fs(`rgba(80,74,70,${0.35 * (1 - age)})`); } }
  // the darkness of the cave
  if (dark > 0.01) { const arch = cavePath12(); ctx.save(); poly(arch); ctx.clip(); ctx.fillStyle = `rgba(0,0,0,${0.97 * dark})`; ctx.fillRect(arch[0][0] - 50, arch[10][1] - 50, (arch[20][0] - arch[0][0]) + 100, (arch[0][1] - arch[10][1]) + 400); ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (const e of eyes) { const g = ctx.createRadialGradient(e[0], e[1], 0, e[0], e[1], 14 * K); g.addColorStop(0, 'rgba(255,200,60,0.55)'); g.addColorStop(1, 'rgba(255,120,20,0)'); ctx.fillStyle = g; ctx.fillRect(e[0] - 14 * K, e[1] - 14 * K, 28 * K, 28 * K); } ctx.restore(); drawEyes(1); }
  ctx.restore();
  // fire
  if (fire > 0.01) { const mouth = [hU + hfx * 40, hV + hfy * 40, hH - 2], L = sv('dfireL12', 260) * fire, d = ha;
    const mx = x + (fx * mouth[0] + sx * mouth[1]) * K, my = y + (fy * mouth[0] + sy * mouth[1]) * K, ddx = Math.cos(r + d), ddy = Math.sin(r + d), mh = z + mouth[2] * K;
    const fr = Math.floor(t * 24);
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let i = 40; i >= 0; i--) { const s = i / 40, j1 = (hash(i, fr) - 0.5), j2 = (hash(i + 70, fr) - 0.5), rr = (5 + L * 0.2 * s) * (0.8 + 0.4 * hash(i + 9, fr)) * K;
      const px = mx + ddx * L * s + (-ddy) * j1 * rr * 0.8, py = my + ddy * L * s + ddx * j1 * rr * 0.8, p = L8(px, py, mh * Math.pow(1 - s, 1.4) + j2 * rr * 0.4);
      const c = s < 0.12 ? [255, 250, 220] : s < 0.35 ? [255, 210, 80] : s < 0.7 ? [255, 120, 30] : [220, 60, 20];
      const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr); g.addColorStop(0, `rgba(${c[0]},${c[1]},${c[2]},${0.85 * fire})`); g.addColorStop(0.6, `rgba(${c[0]},${c[1] * 0.6 | 0},${c[2] * 0.4 | 0},${0.35 * fire})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], rr, 0, 2 * PI); ctx.fill();
      if (i % 8 === 0) addLight(px, py, mh * (1 - s), 60 + L * 0.5 * s, [1, 0.55, 0.15], 0.9 * fire); }
    ctx.restore();
    for (let k = 0; k < 14; k++) { const age = (t * 0.7 + k / 14) % 1, s = 0.75 + age * 0.5, px = mx + ddx * L * s + (hash(k, 3) - 0.5) * 80, py = my + ddy * L * s + (hash(k, 4) - 0.5) * 80, p = L8(px, py, 10 + age * 140), rr = 20 + age * 70;   // smoke
      const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr); g.addColorStop(0, `rgba(50,44,40,${0.4 * fire * (1 - age)})`); g.addColorStop(1, 'rgba(50,44,40,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], rr, 0, 2 * PI); ctx.fill(); }
  }
}
// ---------------------------------------------------------------- burning: zones in ST.scorch12.z = [[x, y, rx, ry, t0, dur], ...] (global seconds)
function burn12(x, y, t) {
  const Z = ST.scorch12 && ST.scorch12.z; if (!Z) return 0; let b = 0;
  for (const [zx, zy, rx, ry, t0, dur] of Z) { const d = ((x - zx) / rx) ** 2 + ((y - zy) / ry) ** 2; if (d > 1) continue; const lt = (t - (t0 + dur * Math.sqrt(d) * 0.7 + hash(Math.round(x * 3), Math.round(y * 3)) * 0.15)) / 0.9; if (lt > 0) b = Math.max(b, lt); }
  return b;
}
function flames12(x, y, t, i, s, H) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 4; k++) { const f = 0.7 + 0.3 * Math.sin(t * 15 + k * 2 + i), p = P(x + (k - 1.5) * 2.2, y, (H || 8) + k * 2.5 * f); ell(p[0], p[1] - 3 * f, 2.6 * s * f, 5 * s * f); fs(`rgba(255,${120 + 40 * k},40,0.7)`); }
  ctx.restore(); addLight(x, y, 10, 24, [1, 0.5, 0.15], 0.7 * s);
}
function charred12(x, y, i, t, big) {
  const K = big ? 2 : 1;
  ell(x + 1, y + 1, 6 * K, 3.4 * K); fs('#15100d'); ell(x - 1.5 * K, y - 0.5, 3 * K, 1.8 * K); fs('#231a14');
  if (i % 3 === 0) { ell(x + 4 * K, y + 1.5, 3 * K, 2.4 * K); fs('rgba(90,20,18,1)', 'rgba(40,30,10,1)', 0.6); }
  for (let k = 0; k < 3; k++) { const e = 0.5 + 0.5 * Math.sin(t * 3 + i + k * 2); ell(x + (k - 1) * 2.5 * K, y, 0.8, 0.6); fs(`rgba(255,${90 + 50 * e},30,${0.6 * e})`); }
  const age = (t * 0.3 + hash(i, 17)) % 1, p = P(x, y, 4 + age * 30); ell(p[0], p[1], 2 + age * 6, 1.6 + age * 4); fs(`rgba(70,66,62,${0.3 * (1 - age)})`);
}
// ---------------------------------------------------------------- units: soldiers with gear, Bin on his horse, elves
function unit12(kind, x, y, t, i, extra) {
  if (kind === 'royalg') {
    const b = burn12(x, y, t); if (b >= 1) { charred12(x, y, i, t); return true; }
    const ex = Object.assign({}, extra); if (b > 0) { ex.down = Math.min(1, b * 1.1); ex.moving = false; }
    fighter11('royal', x, y, t, i, ex);
    if (b < 0.5) { const g = i % 3, s = P(x - 2.5, y + 0.5, 10);
      if (g === 0) { ctx.beginPath(); ctx.ellipse(s[0], s[1], 3, 2, 0.3, 0, 2 * PI); ctx.strokeStyle = 'rgba(190,160,100,1)'; ctx.lineWidth = 1.1; ctx.stroke(); ctx.beginPath(); ctx.ellipse(s[0], s[1], 2, 1.3, 0.3, 0, 2 * PI); ctx.stroke(); }
      else if (g === 1) { rect8(s[0] - 3, s[1] - 2.5, 6, 5, 'rgba(120,100,70,1)'); for (let k = -2; k <= 2; k += 2) { line([[s[0] + k, s[1] - 2.5], [s[0] + k, s[1] + 2.5]], 'rgba(60,46,30,0.9)', 0.4); line([[s[0] - 3, s[1] + k], [s[0] + 3, s[1] + k]], 'rgba(60,46,30,0.9)', 0.4); } }
      else { for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.ellipse(s[0] - 3 + k * 1.6, s[1] + Math.sin(k) * 0.8, 1, 0.7, 0, 0, 2 * PI); ctx.strokeStyle = 'rgba(150,152,160,1)'; ctx.lineWidth = 0.6; ctx.stroke(); } } }
    if (b > 0) flames12(x, y, t, i, 1 - b * 0.4);
    return true;
  }
  if (kind === 'binrider') return binRider12(x, y, t, i, extra);
  if (kind === 'elfc' || kind === 'earcher') return elfCitizen12(kind, x, y, t, i, extra, P);
  return false;
}
function binRider12(x, y, t, i, extra) {
  const b = burn12(x, y, t); if (b >= 1) { charred12(x, y, i, t, true); return true; }
  const gal = extra.gallop ? 1 : 0, bob = Math.abs(Math.sin(t * (8 + 6 * gal) + i)) * (1.4 + 1.6 * gal), ro = extra.rot ?? -PI / 2, ca = Math.cos(ro), sa = Math.sin(ro), K = 1.25;
  const W = (dx, dy, h) => P(x + (dx * ca - dy * sa) * K, y + (dx * sa + dy * ca) * K, h * K);
  const sAng = Math.atan2(sa * COS, ca), lenK = Math.hypot(ca, sa * COS);
  ell(x + 2, y + 3, (4.5 + 6.5 * Math.abs(ca)) * K, (4.5 + 5 * Math.abs(sa)) * K); fs('rgba(0,0,0,0.35)');
  for (const [lx, ly, ph] of [[-6, -1.8, 0], [-3, 1.8, 1.6], [5, -1.8, 0.8], [8, 1.8, 2.4]]) { const sw = Math.sin(t * (8 + 7 * gal) + ph) * (2 + 2 * gal); line([W(lx, ly, 6 + bob), W(lx + sw, ly, 0)], css([0.16, 0.10, 0.07]), 1.8 * K); }
  const bd = W(0, 0, 9 + bob); ell(bd[0], bd[1], Math.max(4.6, 10 * lenK) * K, 4.8 * K, sAng); fs(css([0.20, 0.13, 0.09]), css([0.08, 0.05, 0.03]), 0.7);
  poly([W(-8, -4.6, 10 + bob), W(7, -4.6, 10 + bob), W(7, 4.6, 10 + bob), W(-8, 4.6, 10 + bob), W(-9, 4.6, 4 + bob), W(-9, -4.6, 4 + bob)]); fs(css(ROYAL), css(GOLD11), 0.9);   // the caparison
  line([W(-9, 0, 11 + bob), W(-14, 0, 5 + bob)], css([0.08, 0.06, 0.04]), 2);
  const front = sa > 0.3, head = () => { const nk = W(9, 0, 13 + bob), hd = W(13, 0, 15 + bob); line([W(7, 0, 10 + bob), nk], css([0.18, 0.12, 0.08]), 3.8 * K); ell(hd[0], hd[1], Math.max(2.2, 3.2 * lenK) * K, 2.3 * K, sAng); fs(css([0.18, 0.12, 0.08]), css([0.06, 0.04, 0.02]), 0.6); const pl = W(12, 0, 17 + bob); ell(pl[0], pl[1], 1.2 * K, 1.2 * K); fs(css(GOLD11)); };
  if (!front) head();
  const cape = Math.sin(t * 6) * 1.5 * (1 + gal); poly([W(-3, -3, 21 + bob), W(-3, 3, 21 + bob), W(-14 - 4 * gal, 4 + cape, 13 + bob), W(-15 - 4 * gal, -4 + cape, 13 + bob)]); fs(css(ROYAL), css(ROYALD), 0.6);
  const rb = W(-1, 0, 13 + bob), rt = W(-1, 0, 21 + bob); line([rb, rt], css(GOLD11), 4.6 * K);
  const rh = W(-1, 0, 24 + bob); ell(rh[0], rh[1], 2.6 * K, 2.7 * K); fs(css(GOLD11), css([0.5, 0.36, 0.1]), 0.6); line([[rh[0], rh[1] - 2.4 * K], [rh[0] - 1.5 * K, rh[1] - 7 * K], [rh[0] - 3.5 * K, rh[1] - 8 * K]], css(ROYAL), 1.8 * K);
  const sw = W(3, 2.5, 22 + bob), st = extra.gallop ? W(14, 3, 30 + bob) : W(3, 2.5, 34 + bob); line([sw, st], css([0.95, 0.96, 1]), 1.4 * K);
  if (front) head();
  if (b > 0) flames12(x, y, t, i, 1.4, 14);
  return true;
}
// elf citizens and archers (ground or on a deck): proj = P for the ground, a lifted L8 for the decks
function elfCitizen12(kind, x, y, t, i, extra, proj, z0) {
  i = Math.abs(Math.round(i)); const z = (extra && extra.z) || z0 || 0, mv = extra && extra.moving, bob = Math.abs(Math.sin(t * 7 + i)) * (mv ? 1.1 : 0.2), K = (extra && extra.k) || 1;
  const B = (dx, dy, h) => proj(x + dx, y + dy, z + h * K);
  const hair = [[0.96, 0.84, 0.50], [0.92, 0.92, 0.96], [0.66, 0.34, 0.18], [0.98, 0.90, 0.62]][i % 4], robe = kind === 'earcher' ? [0.20, 0.40, 0.26] : [[0.30, 0.56, 0.38], [0.92, 0.92, 0.86], [0.24, 0.52, 0.56], [0.80, 0.70, 0.40]][(i >> 2) % 4];
  if (z < 1) { ell(x + 1, y + 1, 3.8 * K, 2.4 * K); fs('rgba(0,0,0,0.35)'); }
  const b = B(0, 0, 0), s = B(0, 0, 11 + bob), hd = B(0, 0, 14 + bob);
  poly([[b[0] - 4 * K, b[1]], [b[0] + 4 * K, b[1]], [s[0] + 2.2 * K, s[1]], [s[0] - 2.2 * K, s[1]]]); fs(css(robe), css(robe.map(v => v * 0.5)), 0.5);
  line([[s[0], s[1] + 1], [b[0], b[1] - 1]], 'rgba(240,220,150,0.6)', 0.5);
  poly([[hd[0] - 2.6 * K, hd[1] - 1], [hd[0] + 2.6 * K, hd[1] - 1], [hd[0] + 3.2 * K, hd[1] + 5 * K], [hd[0] - 3.2 * K, hd[1] + 5 * K]]); fs(css(hair));
  ell(hd[0], hd[1], 2.3 * K, 2.6 * K); fs(css([0.98, 0.93, 0.86]), css([0.7, 0.6, 0.5]), 0.4);
  for (const sd of [-1, 1]) { poly([[hd[0] + sd * 2 * K, hd[1]], [hd[0] + sd * 4.6 * K, hd[1] - 2 * K], [hd[0] + sd * 2.3 * K, hd[1] + 1 * K]]); fs(css([0.98, 0.93, 0.86])); }
  ell(hd[0], hd[1] - 1.6 * K, 2.6 * K, 1.4 * K); fs(css(hair));
  if (kind === 'earcher') { const bw = B(3.6, 0, 9 + bob); ctx.beginPath(); ctx.arc(bw[0], bw[1], 7 * K, -PI * 0.42, PI * 0.42); ctx.strokeStyle = '#6a4a28'; ctx.lineWidth = 1.2; ctx.stroke(); line([[bw[0] + Math.cos(-PI * 0.42) * 7 * K, bw[1] + Math.sin(-PI * 0.42) * 7 * K], [bw[0] + Math.cos(PI * 0.42) * 7 * K, bw[1] + Math.sin(PI * 0.42) * 7 * K]], 'rgba(230,230,210,0.8)', 0.4);
    const q = B(-2.6, 0, 10 + bob); rect8(q[0] - 1.2, q[1] - 5, 2.4, 6, '#5a3a20'); for (let k = -1; k <= 1; k++) line([[q[0] + k * 0.7, q[1] - 5], [q[0] + k * 0.7, q[1] - 7.5]], 'rgba(240,240,230,1)', 0.5); }
  return true;
}
// ---------------------------------------------------------------- the cage opens (Day 11 cage, ST.cageopen 0..1)
// ---------------------------------------------------------------- nets in the air, chains to the dragon's neck
function drawNetsChains12(t) {
  const NT = ST.nets12 && ST.nets12.n;
  if (NT) for (const [x0, y0, x1, y1, t0, dur, tb] of NT) { if (t < t0) continue; const p = clamp((t - t0) / dur), burnt = clamp((t - tb) / 0.7); if (burnt >= 1) continue;
    const x = lerp(x0, x1, p), y = lerp(y0, y1, p), h = 10 + 150 * Math.sin(PI * p), s = (10 + 14 * p) * (1 - burnt * 0.7), rot = t * 3 + x0;
    const c = (a, b) => L8(x + Math.cos(rot) * a - Math.sin(rot) * b, y + Math.sin(rot) * a + Math.cos(rot) * b, h);
    ctx.save(); ctx.globalAlpha = 1 - burnt * 0.5;
    for (let k = -2; k <= 2; k++) { line([c(k * s / 2, -s), c(k * s / 2, s)], burnt > 0 ? 'rgba(255,150,40,0.95)' : 'rgba(150,126,90,0.95)', 0.9); line([c(-s, k * s / 2), c(s, k * s / 2)], burnt > 0 ? 'rgba(255,150,40,0.95)' : 'rgba(150,126,90,0.95)', 0.9); }
    ctx.restore();
    if (burnt > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let k = 0; k < 8; k++) { const q = c((hash(k, x0) - 0.5) * 2 * s, (hash(k, y0) - 0.5) * 2 * s); ell(q[0], q[1] - burnt * 10, 3, 4); fs(`rgba(255,${130 + 60 * hash(k, 5)},40,${0.8 * (1 - burnt)})`); } ctx.restore(); addLightP(c(0, 0), 60, [1, 0.5, 0.15], 0.8 * (1 - burnt)); } }
  const CH = ST.chains12;
  if (CH && CH.a) { const dk = sv('dk12', 1), melt = clamp((t - (CH.melt ?? 1e9)) / 1.2), tx = sv('dx12', 0), ty = sv('dy12', 0) + 70 * dk, th = (30 + 40 * sv('dneck12', 0.3)) * dk;
    for (const [ax, ay] of CH.a) { const pts = []; for (let k = 0; k <= 16; k++) { const u = k / 16; if (melt > 0 && u > 1 - melt * 0.8 && u < 1 - melt * 0.8 + 0.2) continue; pts.push(L8(lerp(ax, tx, u), lerp(ay, ty, u), lerp(10, th, u) - 30 * Math.sin(PI * u) * (1 + melt))); }
      for (let k = 0; k < pts.length - 1; k++) { const glow = melt > 0 ? clamp(melt * 2 - (1 - k / pts.length)) : 0; line([pts[k], pts[k + 1]], glow > 0 ? `rgba(255,${120 + 100 * glow},${40 + 60 * glow},1)` : 'rgba(110,112,120,1)', 1.8); if (glow > 0.4 && k % 4 === 0) addLightP(pts[k], 30, [1, 0.5, 0.15], 0.6 * glow); } } }
}
// ---------------------------------------------------------------- the city of the elves: giant trees, decks, houses, towers
function pod12(x, y, h, i, t, front) {
  const r = 9 + 3 * hash(i, 601), wh = 11 + 4 * hash(i, 602), roof = ELFROOF[((i % 4) + 4) % 4];
  const b = L8(x, y, h), m = L8(x, y, h + wh);
  rect8(b[0] - r, m[1], 2 * r, b[1] - m[1], css(ELFWALL)); ell(b[0], b[1], r, r * 0.86); fs(css(ELFWALL), 'rgba(120,110,90,0.8)', 0.6);
  ctx.fillStyle = 'rgba(0,0,0,0.12)'; ctx.fillRect(b[0] + r * 0.2, m[1], r * 0.8, b[1] - m[1]);
  const w = L8(x, y + r * 0.85, h + wh * 0.5); const lit = ST.night > 0.2; ell(w[0], w[1], 2, 2.4); fs(lit ? 'rgba(255,214,120,1)' : 'rgba(60,80,90,1)', 'rgba(200,170,90,1)', 0.6); if (lit) addLightP(w, 28, [1, 0.8, 0.45], 0.55);
  const top = L8(x, y, h + wh + r * 1.4); poly([[m[0] - r * 1.2, m[1]], [m[0] - r * 0.6, m[1] - r * 0.7], [top[0], top[1]], [m[0] + r * 0.6, m[1] - r * 0.7], [m[0] + r * 1.2, m[1]]]); fs(css(roof), css(roof.map(v => v * 0.55)), 0.7);
  ell(m[0], m[1], r * 1.2, r * 0.5); fs(css(roof.map(v => v * 0.85))); line([[top[0], top[1]], [top[0], top[1] - 4]], css([1, 0.84, 0.45]), 1);
}
function drawGiant12(g, t) {
  const { x, y, w, h, cr, type } = g, n = ST.night, seed = g.seed || 0, near = sc > 0.22;
  // roots
  for (let k = 0; k < 7; k++) { const a = k / 7 * 2 * PI + hash(seed, k) * 0.5, L = w * (1.8 + hash(seed, k + 9)); ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * w * 0.6, y + Math.sin(a) * w * 0.6); ctx.quadraticCurveTo(x + Math.cos(a + 0.3) * L * 0.6, y + Math.sin(a + 0.3) * L * 0.6, x + Math.cos(a) * L, y + Math.sin(a) * L); ctx.strokeStyle = css(BARK.map(v => v * 0.8)); ctx.lineWidth = w * 0.35; ctx.stroke(); }
  ell(x + w, y + w * 0.6, w * 1.6, w * 1.2); fs('rgba(0,0,0,0.3)');
  const levels = [0, ...(g.deckH || []), type === 'tower' ? h * 0.9 : h * 0.8];
  const wAt = z => w * (1 - 0.45 * z / h) * (type === 'tower' ? (1 - 0.2 * z / h) : 1);
  const trunk = (z0, z1) => { const a = L8(x - wAt(z0), y, z0), b = L8(x + wAt(z0), y, z0), c = L8(x + wAt(z1), y, z1), d = L8(x - wAt(z1), y, z1);
    poly([a, b, c, d]); const tg = ctx.createLinearGradient(a[0], 0, b[0], 0); tg.addColorStop(0, css(BARKL)); tg.addColorStop(0.4, css(BARK)); tg.addColorStop(1, css(BARK.map(v => v * 0.45))); ctx.fillStyle = tg; ctx.fill();
    if (near) for (let k = -2; k <= 2; k++) { ctx.beginPath(); for (let j = 0; j <= 6; j++) { const z = lerp(z0, z1, j / 6), p = L8(x + k * wAt(z) * 0.35 + Math.sin(z * 0.05 + k + seed) * 2, y, z); j ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } ctx.strokeStyle = 'rgba(30,20,14,0.35)'; ctx.lineWidth = 1.4; ctx.stroke(); }
    if (type === 'tower' || type === 'great') { for (let k = 0; k < 6; k++) { const z = lerp(z0, z1, (k + 0.5) / 6), ph = z * 0.035 + seed, xs = Math.sin(ph) * wAt(z) * 0.8, p = L8(x + xs, y, z); if (Math.cos(ph) > 0) { line([L8(x + Math.sin(ph - 0.25) * wAt(z) * 0.8, y, z - 10), L8(x + Math.sin(ph + 0.25) * wAt(z) * 0.8, y, z + 10)], 'rgba(170,140,100,0.6)', 3); if (n > 0.2 && k % 2) { ell(p[0], p[1], 2.2, 3); fs('rgba(255,220,140,1)'); addLightP(p, 30, [1, 0.8, 0.45], 0.5); } } } } };
  for (let L = 0; L < levels.length - 1; L++) {
    trunk(levels[L], levels[L + 1]);
    if (L + 1 < levels.length - 1) drawDeck12(g, L, levels[L + 1], t);
  }
  const zt = levels[levels.length - 1];
  if (type === 'tower') {                                                             // the spire of living wood with a glowing crystal
    const s0 = wAt(zt), a = L8(x - s0, y, zt), b = L8(x + s0, y, zt), tip = L8(x, y, h * 1.12);
    poly([a, b, tip]); const tg = ctx.createLinearGradient(a[0], 0, b[0], 0); tg.addColorStop(0, css(BARKL)); tg.addColorStop(1, css(BARK.map(v => v * 0.5))); ctx.fillStyle = tg; ctx.fill();
    for (let k = 1; k <= 4; k++) { const z = lerp(zt, h * 1.12, k / 5), r = s0 * (1 - k / 5) * 2.4 + 6, p = L8(x, y, z); ell(p[0], p[1], r, r * 0.5); fs(css(CANOPY[k % 4]), 'rgba(10,30,14,0.6)', 0.6); }
    const gl = 0.7 + 0.3 * Math.sin(t * 2 + seed); ell(tip[0], tip[1] - 6, 5, 9); fs(`rgba(190,255,220,${gl})`, 'rgba(255,255,255,0.9)', 0.8); addLightP([tip[0], tip[1] - 6], 120, [0.6, 1, 0.8], 0.9 * gl);
    if (n < 0.3) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const gg = ctx.createRadialGradient(tip[0], tip[1] - 6, 0, tip[0], tip[1] - 6, 40); gg.addColorStop(0, `rgba(160,255,210,${0.5 * gl})`); gg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gg; ctx.fillRect(tip[0] - 40, tip[1] - 46, 80, 80); ctx.restore(); }
    return;
  }
  // the canopy: clusters of leaves, dark beneath, lit on the upper left
  const c = L8(x, y, h), R = cr, big = type === 'great', wild = type === 'wild';
  ell(c[0] + R * 0.1, c[1] + R * 0.3, R * 0.9, R * 0.55); fs('rgba(8,22,12,0.55)');
  const nCl = big ? 11 : 7;
  for (let k = 0; k < nCl; k++) { const a = k / nCl * 2 * PI + seed * 0.7, d = R * (0.5 + 0.12 * hash(seed, k + 30)), q = [c[0] + Math.cos(a) * d, c[1] + Math.sin(a) * d * 0.62], rr = R * (0.42 + 0.12 * hash(seed, k + 20));
    ell(q[0], q[1] + rr * 0.12, rr, rr * 0.78); fs(css(CANOPY[0])); ell(q[0] - rr * 0.12, q[1] - rr * 0.08, rr * 0.82, rr * 0.62); fs(css(CANOPY[wild ? 1 : 1 + (k % 2)])); ell(q[0] - rr * 0.3, q[1] - rr * 0.25, rr * 0.38, rr * 0.26); fs(`rgba(${wild ? 120 : 150},${wild ? 170 : 200},${wild ? 100 : 120},0.45)`); }
  ell(c[0], c[1] - R * 0.15, R * 0.55, R * 0.42); fs(css(CANOPY[1])); ell(c[0] - R * 0.15, c[1] - R * 0.28, R * 0.3, R * 0.2); fs('rgba(170,215,140,0.45)');
  if (big) for (let k = 0; k < 70; k++) { const a = hash(seed + k, 611) * 2 * PI, rr = Math.sqrt(hash(seed + k, 612)) * R * 0.95, q = [c[0] + Math.cos(a) * rr, c[1] + Math.sin(a) * rr * 0.65 - R * 0.1]; ell(q[0], q[1], 3.2, 2.6); fs('rgba(255,246,215,0.95)'); }
  if (!big && !wild && near) for (let k = 0; k < 10; k++) { const a = hash(seed + k, 611) * 2 * PI, rr = Math.sqrt(hash(seed + k, 612)) * R * 0.9, q = [c[0] + Math.cos(a) * rr, c[1] + Math.sin(a) * rr * 0.6 - R * 0.1]; ell(q[0], q[1], 2, 1.6); fs('rgba(255,240,200,0.8)'); }
  if (wild) return;
  // lanterns under the canopy (front edge)
  for (let k = 0; k < (big ? 14 : 6); k++) { const a = PI * 0.1 + k / (big ? 13 : 5) * PI * 0.8, q = L8(x + Math.cos(a) * R * 0.85, y + Math.sin(a) * R * 0.7, h - R * 0.3 - 10 * hash(seed, k)); line([[q[0], q[1] - 8], q], 'rgba(60,50,30,0.7)', 0.6);
    ell(q[0], q[1] + 2, 2.6, 3.4); fs(n > 0.2 ? 'rgba(255,220,130,1)' : 'rgba(255,240,200,0.9)', 'rgba(150,120,60,1)', 0.5); if (k % 2 === 0) addLightP(q, big ? 90 : 60, [1, 0.82, 0.45], 0.75); }
  if (big) { const gl = 0.6 + 0.2 * Math.sin(t * 1.2); addLightP(c, 600, [1, 0.9, 0.6], 0.5 * gl); ctx.save(); ctx.globalCompositeOperation = 'lighter'; const gg = ctx.createRadialGradient(c[0], c[1] - R * 0.2, 0, c[0], c[1] - R * 0.2, R * 1.4); gg.addColorStop(0, `rgba(255,240,180,${0.18 * gl})`); gg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gg; ctx.fillRect(c[0] - R * 1.5, c[1] - R * 1.6, R * 3, R * 3); ctx.restore(); }
}
function drawDeck12(g, L, z, t) {
  const { x, y, seed = 0 } = g, rd = g.rd * (1 - 0.1 * L), n = ST.night, near = sc > 0.22, i0 = seed * 13 + L * 7;
  const c = L8(x, y, z), u = L8(x, y, z - 5);
  ell(u[0], u[1], rd, rd); fs(css(BARK.map(v => v * 0.6)));
  for (let k = 0; k < 6; k++) { const a = k / 6 * 2 * PI + 0.3, e = L8(x + Math.cos(a) * rd * 0.9, y + Math.sin(a) * rd * 0.9, z - 5), s = L8(x + Math.cos(a) * g.w * 0.8, y + Math.sin(a) * g.w * 0.8, z - rd * 0.6); if (Math.sin(a) > -0.2) line([s, e], css(BARK.map(v => v * 0.7)), 3); }
  ell(c[0], c[1], rd, rd); fs(css([0.50, 0.37, 0.24]), css([0.24, 0.15, 0.09]), 1.6); ell(c[0], c[1], rd * 0.93, rd * 0.93); fs(null, 'rgba(150,115,75,0.6)', 1);
  for (let k = 0; k < 16; k++) { const a = k / 16 * 2 * PI; line([[c[0] + Math.cos(a) * g.w, c[1] + Math.sin(a) * g.w], [c[0] + Math.cos(a) * rd, c[1] + Math.sin(a) * rd]], 'rgba(60,40,24,0.35)', 0.8); }
  const pods = 3 + (L % 2) + (g.type === 'great' ? 5 : 0), list = [];
  for (let k = 0; k < pods; k++) { const a = k / pods * 2 * PI + hash(seed, L * 10 + k) * 0.5, pr = (g.w + rd) * 0.55; list.push([x + Math.cos(a) * pr, y + Math.sin(a) * pr * 0.95, Math.sin(a)]); }
  for (const [px, py, s] of list) if (s < 0) pod12(px, py, z, i0 + Math.round(px), t);
  if (near) for (let k = 0; k < 3; k++) { const a = t * 0.15 * (k % 2 ? 1 : -1) + k * 2.1 + seed, er = rd * 0.86; if (Math.sin(a) >= 0) continue; elfCitizen12('elfc', x + Math.cos(a) * er, y + Math.sin(a) * er, t, i0 + k, { moving: true, k: 0.9 }, L8, z); }
  ctx.save(); ctx.beginPath(); ctx.rect(c[0] - rd - 10, c[1], 2 * rd + 20, rd + 30); ctx.clip();                                           // the front half of the railing
  const r1 = L8(x, y, z + 6); ell(r1[0], r1[1], rd, rd); fs(null, 'rgba(110,80,50,0.9)', 1.2); ctx.restore();
  for (let k = 0; k < 18; k++) { const a = k / 18 * 2 * PI; if (Math.sin(a) < 0) continue; line([L8(x + Math.cos(a) * rd, y + Math.sin(a) * rd, z), L8(x + Math.cos(a) * rd, y + Math.sin(a) * rd, z + 6)], 'rgba(100,72,44,0.9)', 0.9); }
  for (const [px, py, s] of list) if (s >= 0) pod12(px, py, z, i0 + Math.round(px), t);
  if (near) for (let k = 0; k < 3; k++) { const a = t * 0.15 * (k % 2 ? 1 : -1) + k * 2.1 + seed, er = rd * 0.86; if (Math.sin(a) < 0) continue; elfCitizen12('elfc', x + Math.cos(a) * er, y + Math.sin(a) * er, t, i0 + k, { moving: true, k: 0.9 }, L8, z); }
  for (let k = 0; k < 4; k++) { const a = PI * 0.15 + k / 3 * PI * 0.7, q = L8(x + Math.cos(a) * rd, y + Math.sin(a) * rd, z + 10); ell(q[0], q[1], 2.2, 2.8); fs(n > 0.2 ? 'rgba(255,224,140,1)' : 'rgba(250,240,210,0.95)', 'rgba(140,110,50,1)', 0.5); if (k % 2 === 0 || g.type === 'great') addLightP(q, 46, [1, 0.82, 0.45], 0.7); }
}
function drawBridge12(a, b, t) {
  const za = a.deckH && a.deckH.length ? a.deckH[Math.min(1, a.deckH.length - 1)] : a.h * 0.45, zb = b.deckH && b.deckH.length ? b.deckH[Math.min(1, b.deckH.length - 1)] : b.h * 0.45;
  const d = Math.hypot(b.x - a.x, b.y - a.y), ux = (b.x - a.x) / d, uy = (b.y - a.y) / d, nx = -uy, ny = ux, s0 = a.rd * 0.95, s1 = d - b.rd * 0.95; if (s1 <= s0 + 20) return;
  const P0 = u => { const s = lerp(s0, s1, u); return [a.x + ux * s, a.y + uy * s, lerp(za, zb, u) - d * 0.06 * 4 * u * (1 - u)]; };
  const deck = [], rl = [], rr = []; for (let k = 0; k <= 20; k++) { const [x, y, z] = P0(k / 20); deck.push(L8(x, y, z)); rl.push(L8(x + nx * 5, y + ny * 5, z + 7)); rr.push(L8(x - nx * 5, y - ny * 5, z + 7)); }
  line(deck, 'rgba(70,50,30,1)', 9); line(deck, 'rgba(150,116,76,1)', 7);
  if (sc > 0.3) for (let k = 0; k <= 40; k++) { const [x, y, z] = P0(k / 40); line([L8(x + nx * 4, y + ny * 4, z), L8(x - nx * 4, y - ny * 4, z)], 'rgba(80,58,36,0.7)', 0.6); }
  line(rl, 'rgba(200,180,130,0.9)', 0.9); line(rr, 'rgba(200,180,130,0.9)', 0.9);
  for (let k = 1; k < 20; k += 3) { line([deck[k], rl[k]], 'rgba(200,180,130,0.6)', 0.5); line([deck[k], rr[k]], 'rgba(200,180,130,0.6)', 0.5); }
  for (let k = 2; k < 20; k += 6) { const q = rl[k]; ell(q[0], q[1] + 3, 2, 2.6); fs(ST.night > 0.2 ? 'rgba(255,224,140,1)' : 'rgba(250,240,210,0.95)'); addLightP(q, 40, [1, 0.82, 0.45], 0.65); }
  if (sc > 0.45) { const u = (t * 0.05 + hash(Math.round(a.x), 3)) % 1, [x, y, z] = P0(u); elfCitizen12('elfc', x, y, t, Math.round(a.x + b.y), { moving: true, k: 0.9 }, L8, z); }
}
function drawElfGate12(t) {
  const E = D12.elves, [gx, gy] = E.gate, dx = E.x - gx, dy = E.y - gy, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, nx = -uy, ny = ux, H = 230, n = ST.night;
  for (const sd of [-1, 1]) { const bx = gx + nx * 70 * sd, by = gy + ny * 70 * sd; const pts = [], pts2 = [];
    for (let k = 0; k <= 16; k++) { const u = k / 16, a = u * PI * 0.5, x = gx + nx * 70 * sd * Math.cos(a), y = gy + ny * 70 * sd * Math.cos(a), z = H * Math.sin(a); pts.push(L8(x, y, z)); }
    line(pts, css(BARK.map(v => v * 0.6)), 26); line(pts, css(BARK), 20); line(pts.map(p => [p[0] - 4, p[1]]), css(BARKL), 5);
    for (let k = 0; k < 7; k++) { const a = k / 7 * 2 * PI; line([[bx, by], [bx + Math.cos(a) * 50, by + Math.sin(a) * 40]], css(BARK.map(v => v * 0.8)), 8); } }
  const top = L8(gx, gy, H); for (let k = 0; k < 9; k++) { const a = k / 9 * 2 * PI, q = [top[0] + Math.cos(a) * 46, top[1] + Math.sin(a) * 26 - 10]; ell(q[0], q[1], 34, 24); fs(css(CANOPY[k % 4])); }
  for (let k = 0; k < 10; k++) { const u = (k + 0.5) / 10, a = u * PI, x = gx + nx * 70 * Math.cos(a), y = gy + ny * 70 * Math.cos(a), z = H * Math.sin(a) - 20, q = L8(x, y, z); ell(q[0], q[1], 2.6, 3.2); fs(n > 0.2 ? 'rgba(255,224,140,1)' : 'rgba(250,240,210,0.95)'); addLightP(q, 50, [1, 0.82, 0.45], 0.7); }
  const rn = L8(gx, gy, H * 0.82); ell(rn[0], rn[1], 10, 10); fs('rgba(160,255,210,0.9)', 'rgba(255,255,255,1)', 1); addLightP(rn, 90, [0.6, 1, 0.8], 0.8);
}

// ---------------------------------------------------------------- the wall of the dead (replaces the goblin chief's head on the memorial) and the one candle
// ST.wallDead on: the pike is gone; a low curved wall of grey stone behind the memorial, every stone engraved with names, a bronze plaque "RULE 5".
// sv('candle12') 0..1: one tall candle in front of the wall, lit for the 350 of Day 12.
function drawWallDead12(t) {
  const [cx, cy] = D4.memorial.center, y = cy - 22, W = 34, n = 5, D = 5;
  ell(cx, y + 3, W + 6, 6); fs('rgba(0,0,0,0.3)');
  for (let k = 0; k < n; k++) {
    const x0 = cx - W + 2 * W * k / n + 0.6, x1 = cx - W + 2 * W * (k + 1) / n - 0.6, h = (k === 2 ? 24 : k === 1 || k === 3 ? 20 : 16), sh = 0.92 + 0.08 * hash(k, 701);
    q8([L8(x0, y - D, h), L8(x1, y - D, h), L8(x1, y, h), L8(x0, y, h)], css([0.80 * sh, 0.80 * sh, 0.83 * sh]), 'rgba(40,40,44,0.9)', 0.6);           // top
    q8([L8(x0, y, 0), L8(x1, y, 0), L8(x1, y, h), L8(x0, y, h)], css([0.62 * sh, 0.62 * sh, 0.65 * sh]), 'rgba(40,40,44,0.9)', 0.8);                  // the face
    const rows = Math.floor((h - 5) / 3.2);
    for (let r = 0; r < rows; r++) { const z = h - 3.2 - r * 3.2; if (k === 2 && z > 11 && z < 19) continue; const f1 = 0.62 + 0.25 * hash(k * 13 + r, 702);
      line([L8(lerp(x0, x1, 0.14), y + 0.2, z), L8(lerp(x0, x1, f1), y + 0.2, z)], 'rgba(46,46,54,0.55)', 0.55); }
  }
  const p0 = L8(cx - 4.5, y + 0.3, 12), p1 = L8(cx + 4.5, y + 0.3, 18);                                                     // the bronze plaque
  rect8(p0[0], p1[1], p1[0] - p0[0], p0[1] - p1[1], css([0.74, 0.54, 0.28])); ctx.strokeStyle = 'rgba(70,46,18,1)'; ctx.lineWidth = 0.5; ctx.strokeRect(p0[0], p1[1], p1[0] - p0[0], p0[1] - p1[1]);
  const pc = L8(cx, y + 0.3, 15); ctx.fillStyle = 'rgba(55,32,10,0.95)'; ctx.font = 'bold 2.6px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('RULE 5', pc[0], pc[1]); ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
}
function drawOneCandle12(t) {
  const lit = clamp(sv('candle12', 0)); if (lit <= 0 && !ST.wallDead) return;
  const [cx, cy] = D4.memorial.center, x = cx, y = cy - 10, H = 11;
  ell(x + 1.5, y + 1, 4.5, 2.4); fs('rgba(0,0,0,0.35)');
  const b = P(x, y, 0); ell(b[0], b[1], 4.2, 2.6); fs('#7a6a58', '#3a2e22', 0.6);                                                 // the base
  const c0 = P(x - 2.2, y, 0.5), c1 = P(x + 2.2, y, H); rect8(c0[0], c1[1], c1[0] - c0[0], c0[1] - c1[1], 'rgba(244,236,214,1)');
  ctx.fillStyle = 'rgba(0,0,0,0.12)'; ctx.fillRect(c0[0] + (c1[0] - c0[0]) * 0.6, c1[1], (c1[0] - c0[0]) * 0.4, c0[1] - c1[1]);
  const tp = P(x, y, H); ell(tp[0], tp[1], 2.2, 0.9); fs('rgba(250,244,226,1)'); line([[tp[0], tp[1]], [tp[0], tp[1] - 1.4]], '#2a2018', 0.5);
  if (lit > 0) { const f = (1 + 0.18 * Math.sin(t * 9) + 0.08 * Math.sin(t * 23)) * lit;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(tp[0], tp[1] - 4, 0, tp[0], tp[1] - 4, 26 * lit); g.addColorStop(0, `rgba(255,190,90,${0.45 * lit})`); g.addColorStop(1, 'rgba(255,140,40,0)'); ctx.fillStyle = g; ctx.fillRect(tp[0] - 30, tp[1] - 34, 60, 60); ctx.restore();
    ell(tp[0], tp[1] - 3.4 * f, 1.7 * f, 3.6 * f); fs('rgba(255,180,70,0.95)'); ell(tp[0], tp[1] - 2.6 * f, 0.8 * f, 1.8 * f); fs('rgba(255,250,225,1)');
    addLight(x, y, H + 4, 70 * lit, [1, 0.72, 0.35], 0.95 * lit); }
}
