
// =================================================================== Day 9 additions (6 Nov 2026)
// The SECOND RING OF WALLS (radius 2,340) sweeping around everything from the main gate both ways, in stone, with 8 gates, 47 towers,
// 2 water gates and two ballistas at every gate; a winged shadow above the clouds at midnight; the ballistas fire.
let D9 = null, WALL2_PIECES = [];
function day9Data() {
  if (!D9) return;
  const d8 = C3.day8_count || 0;
  for (const h of H3) if (d8 && h.n - 5000 >= d8) { h.day = 9; h.k9 = h.n - 5000 - d8; }
  const W = C3.wall2, R = W.r, gaps = W.gates.map((g, i) => [g, (W.gate_half[i] + 6) / R]).concat(W.water.map(w => [w, 34 / R]));
  const n = Math.round(2 * PI * R / 7); WALL2_PIECES = [];
  for (let q = 0; q < n; q++) {
    const a0 = -PI + 2 * PI * q / n, a1 = a0 + 2 * PI / n, am = (a0 + a1) / 2;
    if (gaps.some(([g, hw]) => Math.abs(normA(am - g)) < hw)) continue;
    WALL2_PIECES.push({ a0, a1, am, x: Math.cos(am) * R, y: Math.sin(am) * R, hq: W.h * (0.92 + 0.08 * hash(q, 4)), k: 0.06 * (hash(q, 1) - 0.5), i: q });
  }
}
// progress of the sweep at angle a: 0 not started, 0..1 rising, 1 done. ST.wall2 = 0..1 (fraction of the half-ring built from the main gate both ways)
function build9(a) {
  const s = sv('wall2', 1); if (s <= 0) return 0; if (s >= 1) return 1;
  const f = Math.abs(normA(a - C3.wall2.main)) / PI;
  return clamp((s * 1.12 - f) / 0.12);
}
function withWall2(fn) { const w = C3.wall; C3.wall = C3.wall2; try { fn(); } finally { C3.wall = w; } }
function rising(g, x, y, h, fn) {                                                 // a piece rising out of the ground: clip to the part already up, dust at its foot
  if (g >= 1) return fn();
  const b = P(x, y, 0), tp = P(x, y, h), yc = lerp(b[1] + 8, tp[1] - 10, ease(g));
  ctx.save(); ctx.beginPath(); ctx.rect(b[0] - 60, yc, 120, b[1] + 40 - yc); ctx.clip();
  ctx.translate(0, (b[1] - tp[1]) * (1 - ease(g)) * 0.5); fn(); ctx.restore();
  dustAt(b[0], b[1], 14, 0.9 * (1 - g), Math.round(x));
}
function wall2Draws(box, draw) {
  if (!D9 || !C3.wall2 || sv('wall2', 1) <= 0) return;
  const W = C3.wall2, R = W.r;
  const br15 = sv('breach15', 0) > 0.3, w15 = a => br15 && Math.abs(Math.atan2(Math.sin(a - PI), Math.cos(a - PI))) < 0.05;
  for (const p of WALL2_PIECES) if (inBox(p.x, p.y, box, 60) && build9(p.am) > 0 && !w15(p.am)) draw.push([p.y, 22, p]);
  W.gates.forEach((g, i) => { const x = Math.cos(g) * R, y = Math.sin(g) * R; if (inBox(x, y, box, 120) && build9(g) > 0 && !w15(g)) draw.push([y + 1, 23, i]); });
  W.water.forEach((w, i) => { const x = Math.cos(w) * R, y = Math.sin(w) * R; if (inBox(x, y, box, 120) && build9(w) > 0) draw.push([y + 1.5, 24, i]); });
  for (const [a] of W.towers) { const x = Math.cos(a) * R, y = Math.sin(a) * R; if (inBox(x, y, box, 80) && build9(a) > 0 && !w15(a)) draw.push([y + 2, 25, a]); }
  if (D9.ballistas && sv('ballistas', 0) > 0) for (const [g, sd] of D9.ballistas) { const q = ballistaPos(g, sd); if (inBox(q[0], q[1], box, 60) && build9(g) >= 1) draw.push([q[1] + 3, 26, [g, sd]]); }
}
function drawWall2Part(kind, o, t, sun) {
  const W = C3.wall2, R = W.r;
  withWall2(() => {
    if (kind === 22) rising(build9(o.am), o.x, o.y, o.hq + 12, () => as2W19(o.am, () => drawStoneWallPiece(o, sun)));
    else if (kind === 23) { const g = W.gates[o]; rising(build9(g), Math.cos(g) * R, Math.sin(g) * R, W.h + 60, () => as2W19(g, () => drawGate(o, sun))); }
    else if (kind === 24) { const g = W.water[o]; rising(build9(g), Math.cos(g) * R, Math.sin(g) * R, W.h + 50, () => as2W19(g, () => drawWaterGate(o, sun))); }
    else if (kind === 25) rising(build9(o), Math.cos(o) * R, Math.sin(o) * R, W.tower_h + 34, () => as2W19(o, () => drawArcherTower(o, sun, t)));
    else if (kind === 26) drawBallista(o[0], o[1], t);
  });
}
// the fronts of the sweep: dust, a glow and crews of builders where the ring is growing
function drawWall2Fronts(t) {
  const s = sv('wall2', 1); if (!D9 || s <= 0 || s >= 1) return;
  const R = C3.wall2.r, m = C3.wall2.main, f = clamp(s * 1.12 - 0.06);
  if (sc < 0.5) for (const sd of [-1, 1]) { ctx.beginPath(); const a0 = m, a1 = m + sd * f * PI; ctx.arc(0, 0, R, Math.min(a0, a1), Math.max(a0, a1)); ctx.strokeStyle = 'rgba(240,236,224,0.6)'; ctx.lineWidth = 4 / sc; ctx.stroke(); }
  for (const sd of [-1, 1]) {
    const a = m + sd * f * PI, x = Math.cos(a) * R, y = Math.sin(a) * R, p = P(x, y, 0);
    dustAt(p[0], p[1], sc < 0.5 ? 30 / sc : 40, 0.8, 9 + sd);
    for (let k = 0; k < 12; k++) { const age = (t * 1.1 + hash(k, 31)) % 1, aa = a + (hash(k, 32) - 0.5) * 0.04, q = P(Math.cos(aa) * (R + (hash(k, 33) - 0.5) * 30), Math.sin(aa) * (R + (hash(k, 33) - 0.5) * 30), age * 60); ell(q[0], q[1], (1.4 + hash(k, 34)) / Math.max(sc, 0.4) * 0.6); fs(`rgba(220,210,190,${1 - age})`); }
  }
}
// ---------------------------------------------------------------- ballistas on the wall walk, either side of each gate; they aim up and fire bolts
function ballistaPos(g, sd) { const W = C3.wall2, hw = W.gate_half[W.gates.indexOf(g)] || 30, a = g + sd * (hw + 46) / W.r; return [Math.cos(a) * W.r, Math.sin(a) * W.r, W.h + 4, a]; }
function drawBallista(g, sd, t) {
  const [x, y, z, a] = ballistaPos(g, sd), aim = sv('aim', 0.25), fire = ST.fire9 || [], K = 1.7;
  let rec = 0, flash = 0; for (const f0 of fire) { const dt = t - f0; if (dt > 0 && dt < 0.4) { rec = Math.max(rec, 1 - dt / 0.4); flash = Math.max(flash, 1 - dt / 0.12); } }
  const ux = Math.cos(a), uy = Math.sin(a), vx = -uy, vy = ux;                              // ux: outward (where it aims), vx: along the wall
  const Q = (o, s_, h) => P(x + ux * o + vx * s_, y + uy * o + vy * s_, z + h);
  const WOOD = [0.46, 0.30, 0.15], DARK = [0.22, 0.13, 0.06], IRON9 = [0.30, 0.31, 0.35];
  // a round timber platform on the wall walk, with a rail
  const deck = []; for (let k = 0; k < 16; k++) { const aa = k / 16 * 2 * PI; deck.push(Q(Math.cos(aa) * 9 * K, Math.sin(aa) * 9 * K, 0)); }
  poly(deck); fs(css([0.40, 0.27, 0.14]), css(DARK), 0.8);
  for (let k = -3; k <= 3; k++) line([Q(-8 * K, k * 2.6 * K, 0.2), Q(8 * K, k * 2.6 * K, 0.2)], 'rgba(30,18,8,0.35)', 0.5);
  for (let k = 0; k < 16; k += 2) { const aa = k / 16 * 2 * PI; if (Math.cos(aa) > 0.6) continue; line([Q(Math.cos(aa) * 9 * K, Math.sin(aa) * 9 * K, 0), Q(Math.cos(aa) * 9 * K, Math.sin(aa) * 9 * K, 3 * K)], css(WOOD), 1.2); }
  // swivel post and the stock (a long beam with a groove), tilted up by the aim
  line([Q(0, 0, 0), Q(0, 0, 5 * K)], css(DARK), 3 * K);
  const tilt = 0.95 * aim, Ls = 14 * K, r0 = -5 * K - 2.5 * K * rec, h0 = 5 * K;
  const S0 = Q(r0, 0, h0), S1 = Q(r0 + Math.cos(tilt) * Ls, 0, h0 + Math.sin(tilt) * Ls);
  line([S0, S1], css(DARK), 4.2 * K); line([S0, S1], css(WOOD), 3 * K); line([S0, S1], 'rgba(255,230,190,0.35)', 0.8);
  // the bow: two curved arms with iron tips, the string, a winch wheel at the back
  const ob = r0 + Math.cos(tilt) * Ls * 0.72, oz = h0 + Math.sin(tilt) * Ls * 0.72, arm = 11 * K, bend = rec > 0 ? 1.0 : 2.2;
  for (const side of [-1, 1]) { const pts = []; for (let k = 0; k <= 6; k++) { const u = k / 6; pts.push(Q(ob + Math.cos(tilt) * (-bend * K * u * u) - Math.sin(tilt) * 0, side * arm * u, oz + Math.sin(tilt) * (-bend * K * u * u) + 0.8 * K * u)); }
    line(pts, css(DARK), 2.6 * K); line(pts, css([0.56, 0.38, 0.20]), 1.6 * K); const tip = pts[6]; ell(tip[0], tip[1], 1.2 * K, 1.2 * K); fs(css(IRON9)); }
  const sb = ob - Math.cos(tilt) * (4.5 * K - 4 * K * rec), sz = oz - Math.sin(tilt) * (4.5 * K - 4 * K * rec);
  line([Q(ob - bend * K * Math.cos(tilt), -arm, oz + 0.8 * K), Q(sb, 0, sz), Q(ob - bend * K * Math.cos(tilt), arm, oz + 0.8 * K)], 'rgba(235,225,205,0.95)', 0.9 * K);   // the string
  const wh = Q(r0 - 1.5 * K, 0, h0 + 1.5 * K); ell(wh[0], wh[1], 2.4 * K, 2.4 * K); fs(css(DARK), css(IRON9), 0.8); for (let k = 0; k < 4; k++) { const aa = k * PI / 4 + t * 0.4 * (rec > 0 ? 0 : 1); line([[wh[0] - Math.cos(aa) * 2.2 * K, wh[1] - Math.sin(aa) * 2.2 * K], [wh[0] + Math.cos(aa) * 2.2 * K, wh[1] + Math.sin(aa) * 2.2 * K]], css(WOOD), 0.8); }   // winch wheel
  if (rec < 0.05) {                                                                                                                       // a bolt loaded in the groove: iron head, feathered tail
    const b0 = Q(sb, 0, sz + 0.6 * K), b1 = Q(sb + Math.cos(tilt) * 12 * K, 0, sz + 0.6 * K + Math.sin(tilt) * 12 * K);
    line([b0, b1], css([0.62, 0.62, 0.66]), 1.3 * K); ell(b1[0], b1[1], 1.1 * K, 0.8 * K); fs(css([0.80, 0.80, 0.85]));
    for (const side of [-1, 1]) line([b0, Q(sb - Math.cos(tilt) * 1.5 * K, side * 1.6 * K, sz + 0.6 * K)], css([0.85, 0.25, 0.20]), 1.0 * K);
  }
  if (flash > 0) { const m = Q(ob + Math.cos(tilt) * 4 * K, 0, oz + Math.sin(tilt) * 4 * K); const gr = ctx.createRadialGradient(m[0], m[1], 0, m[0], m[1], 16 * K * flash); gr.addColorStop(0, `rgba(255,240,200,${0.9 * flash})`); gr.addColorStop(1, 'rgba(255,200,120,0)'); ctx.fillStyle = gr; ctx.fillRect(m[0] - 20 * K, m[1] - 20 * K, 40 * K, 40 * K); }
  { const cx = x + ux * -9 * K + vx * sd * 6 * K, cy = y + uy * -9 * K + vy * sd * 6 * K, b = P(cx, cy, z + 1), tp = P(cx, cy, z + 5.5), hd = P(cx, cy, z + 8.2);   // the crewman at the winch
    line([b, tp], css([0.30, 0.34, 0.42]), 3.4); ell(hd[0], hd[1], 2.0); fs(css([0.9, 0.7, 0.54]), css([0.3, 0.18, 0.1]), 0.5); ell(hd[0], hd[1] - 0.9, 2.2, 1.4); fs(css([0.55, 0.56, 0.60])); }
  if (ST.night > 0.3) { const tp = Q(-9 * K, -sd * 8 * K, 0), tt = Q(-9 * K, -sd * 8 * K, 7 * K); line([tp, tt], css(DARK), 1.2); const f = 1 + 0.2 * Math.sin(t * 12 + a * 10); ell(tt[0], tt[1] - 2 * f, 1.8 * f, 3 * f); fs('rgba(255,170,70,0.95)'); addLight(x + ux * -9 * K - vx * sd * 8 * K, y + uy * -9 * K - vy * sd * 8 * K, z + 7 * K, 40, [1, 0.6, 0.25], 0.8); }   // a torch
}
// ---------------------------------------------------------------- fx: the winged shadow above the clouds, the bolts flying up
function fxDraw9(e, t) {
  if (e.type === 'wyvern') {
    // a dark silhouette gliding from (x0,y0) to (x1,y1) at height h; its shadow sweeps the ground; wings beat slowly
    const u = clamp(e.u), x = lerp(e.x0, e.x1, u), y = lerp(e.y0, e.y1, u), h = e.h || 420, dx = e.x1 - e.x0, dy = e.y1 - e.y0, L = Math.hypot(dx, dy) || 1, fx = dx / L, fy = dy / L, px = -fy, py = fx;
    const beat = Math.sin(t * 2.6), span = (e.s || 150) * (0.75 + 0.25 * beat), sh = ST.night > 0.3 ? 0.35 : 0.5, K = (e.s || 150) / 150;
    const sx = x + 120, sy = y + 90;                                                                                                       // ground shadow (sun/moon from the upper left)
    ctx.save(); ctx.globalAlpha = sh * (e.a ?? 1); ctx.filter = 'blur(6px)';
    poly([[sx + fx * 40 * K, sy + fy * 40 * K], [sx + px * span, sy + py * span - 10], [sx - fx * 30 * K + px * span * 0.5, sy - fy * 30 * K + py * span * 0.5], [sx - fx * 60 * K, sy - fy * 60 * K], [sx - fx * 30 * K - px * span * 0.5, sy - fy * 30 * K - py * span * 0.5], [sx - px * span, sy - py * span - 10]]); fs('rgba(5,5,10,1)');
    ctx.filter = 'none'; ctx.restore();
    const A = (o, s, dz) => L8(x + fx * o * K + px * s, y + fy * o * K + py * s, h + dz);
    ctx.save(); ctx.globalAlpha = (e.a ?? 1) * 0.92;
    poly([A(40, 0, 0), A(10, span, 10 + 8 * beat), A(-20, span * 0.55, 4), A(-70, 0, 0), A(-20, -span * 0.55, 4), A(10, -span, 10 + 8 * beat)]); fs('rgba(34,26,40,1)', 'rgba(190,180,220,0.95)', 2.4 * Math.max(1, K * 0.5));                                                    // moonlit rim
    for (const sd of [-1, 1]) for (let k = 1; k < 4; k++) line([A(20, sd * 10, 2), A(10 - k * 8, sd * span * (0.3 + 0.23 * k), 6 + 3 * beat)], 'rgba(70,58,80,0.9)', 1.4);
    line([A(-70, 0, 0), A(-130, 12 * K * Math.sin(t * 3), -4)], 'rgba(22,16,26,1)', 5 * Math.max(1, K * 0.6));                                                           // tail
    const hd = A(52, 0, 2); ell(hd[0], hd[1], 7, 4.5); fs('rgba(14,10,16,1)');
    for (const sd of [-1, 1]) { const ey = A(50, sd * 3 * K, 3); ell(ey[0], ey[1], 2.2 * K, 1.5 * K); fs(`rgba(255,60,30,${0.9 * (e.eyes ?? 1)})`); const gg = ctx.createRadialGradient(ey[0], ey[1], 0, ey[0], ey[1], 8 * K); gg.addColorStop(0, `rgba(255,80,40,${0.5 * (e.eyes ?? 1)})`); gg.addColorStop(1, 'rgba(255,80,40,0)'); ctx.fillStyle = gg; ctx.fillRect(ey[0] - 8 * K, ey[1] - 8 * K, 16 * K, 16 * K); }
    ctx.restore();
    if (e.eyes !== 0) addLight(x + 50 * fx, y + 50 * fy, 0, 30, [1, 0.2, 0.1], 0.3);
    return true;
  }
  if (e.type === 'bat') {
    // a giant bat: round body, tall ears, wide ragged membrane wings with finger bones, red eyes. Glides from (x0,y0) to (x1,y1) at height h.
    const u = clamp(e.u), x = lerp(e.x0, e.x1, u), y = lerp(e.y0, e.y1, u), h = e.h || 300, dx = e.x1 - e.x0, dy = e.y1 - e.y0, L = Math.hypot(dx, dy) || 1, fx = dx / L, fy = dy / L, px = -fy, py = fx;
    const K = (e.s || 150) / 150, beat = Math.sin(t * 5.5 + (e.ph || 0)), span = (e.s || 150) * (0.8 + 0.2 * beat), lift = 10 * K * beat, al = e.a ?? 1;
    const sx = x + 110, sy = y + 80;                                                                                                       // the shadow on the ground
    ctx.save(); ctx.globalAlpha = 0.38 * al; ctx.filter = 'blur(5px)';
    const wingShape = (W, s0, sgn, dz) => { const pts = [W(10, 0, 0)]; const bones = [[0.35, 1.0], [0.1, 0.85], [-0.25, 0.6], [-0.5, 0.3]];
      for (const [o, r] of bones) pts.push(W(o * 60, sgn * span * r, dz + lift * r));
      pts.push(W(-32, sgn * span * 0.45, dz + lift * 0.4), W(-42, sgn * span * 0.18, dz), W(-30, 0, 0)); return pts; };
    const G = (o, s_, dz) => [sx + fx * o * K + px * s_, sy + fy * o * K + py * s_];
    for (const sgn of [-1, 1]) { poly(wingShape(G, 0, sgn, 0)); fs('rgba(4,4,8,1)'); }
    ctx.filter = 'none'; ctx.restore();
    const A = (o, s_, dz) => L8(x + fx * o * K + px * s_, y + fy * o * K + py * s_, h + dz);
    ctx.save(); ctx.globalAlpha = al;
    for (const sgn of [-1, 1]) {
      const pts = wingShape(A, 0, sgn, 0); poly(pts); fs('rgba(30,22,34,1)', 'rgba(150,140,180,0.9)', 1.8 * Math.max(1, K * 0.5));
      for (const [o, r] of [[0.35, 1.0], [0.1, 0.85], [-0.25, 0.6], [-0.5, 0.3]]) line([A(6, sgn * 6 * K, 2), A(o * 60, sgn * span * r, lift * r)], 'rgba(90,76,100,0.95)', 1.3 * Math.max(1, K * 0.5));   // finger bones
    }
    const bd = A(-6, 0, 2); ell(bd[0], bd[1], 11 * K, 15 * K); fs('rgba(36,26,40,1)', 'rgba(150,140,180,0.8)', 1.4);                     // furry body
    const hd = A(18, 0, 4); ell(hd[0], hd[1], 8 * K, 7 * K); fs('rgba(36,26,40,1)', 'rgba(150,140,180,0.8)', 1.2);
    for (const sgn of [-1, 1]) { const e0 = A(20, sgn * 5 * K, 6), e1 = A(26, sgn * 9 * K, 18); poly([[e0[0] - 2 * K, e0[1]], [e0[0] + 2 * K, e0[1]], [e1[0], e1[1]]]); fs('rgba(36,26,40,1)', 'rgba(150,140,180,0.8)', 1); }   // ears
    for (const sgn of [-1, 1]) { const ey = A(22, sgn * 3.2 * K, 5); ell(ey[0], ey[1], 2.0 * K, 1.4 * K); fs(`rgba(255,50,30,${0.95 * (e.eyes ?? 1)})`);
      const gg = ctx.createRadialGradient(ey[0], ey[1], 0, ey[0], ey[1], 9 * K); gg.addColorStop(0, `rgba(255,80,40,${0.55 * (e.eyes ?? 1)})`); gg.addColorStop(1, 'rgba(255,80,40,0)'); ctx.fillStyle = gg; ctx.fillRect(ey[0] - 9 * K, ey[1] - 9 * K, 18 * K, 18 * K); }
    const mo = A(25, 0, 2); for (const sgn of [-1, 1]) { poly([[mo[0] + sgn * 1.2 * K, mo[1]], [mo[0] + sgn * 2.4 * K, mo[1]], [mo[0] + sgn * 1.8 * K, mo[1] + 2.2 * K]]); fs('rgba(240,235,225,0.95)'); }   // fangs
    ctx.restore();
    if ((e.eyes ?? 1) > 0) addLight(x + 20 * fx * K, y + 20 * fy * K, 0, 36 * K, [1, 0.2, 0.1], 0.3 * al);
    return true;
  }
  if (e.type === 'bolts') {
    // volleys from the gates towards a sky point: each bolt a heavy iron dart with a glowing trail; a launch flash; sparks where they arrive
    const n = e.count || 16, T = e.dur || 1.6, th = e.h || 400;
    for (let k = 0; k < n; k++) {
      const t0 = (e.every || 0.06) * k, lt = (e.u * T - t0) / (e.fly || 0.9); if (lt < 0 || lt > 1.15) continue;
      const [gx, gy] = e.from[k % e.from.length], tx = e.to[0] + (hash(k, 41) - 0.5) * (e.spread || 160), ty = e.to[1] + (hash(k, 42) - 0.5) * (e.spread || 160);
      const at = (v) => L8(lerp(gx, tx, v), lerp(gy, ty, v), 62 + th * v - 60 * v * v);
      if (lt <= 1) {
        for (let q = 1; q <= 5; q++) { const v0 = Math.max(0, lt - 0.035 * q), v1 = Math.max(0, lt - 0.035 * (q - 1)); line([at(v0), at(v1)], `rgba(255,${200 - 20 * q},${120 - 15 * q},${0.55 * (1 - q / 6) * (1 - lt * 0.4)})`, 4.5 - 0.7 * q); }
        const q0 = at(lt), q1 = at(Math.max(0, lt - 0.03)); line([q1, q0], 'rgba(230,230,240,1)', 2.4); ell(q0[0], q0[1], 2.2, 1.6); fs('rgba(255,255,245,1)');
        if (lt < 0.12) { const f = 1 - lt / 0.12, m = at(0.01); const gr = ctx.createRadialGradient(m[0], m[1], 0, m[0], m[1], 30 * f); gr.addColorStop(0, `rgba(255,240,200,${0.9 * f})`); gr.addColorStop(1, 'rgba(255,200,120,0)'); ctx.fillStyle = gr; ctx.fillRect(m[0] - 30, m[1] - 30, 60, 60); addLight(gx, gy, 62, 90, [1, 0.8, 0.5], f); }
      } else { const f = (lt - 1) / 0.15, m = at(1); for (let j = 0; j < 7; j++) { const aa = hash(k * 9 + j, 7) * 2 * PI, r = 4 + 26 * f * (0.5 + hash(j, k)); ell(m[0] + Math.cos(aa) * r, m[1] + Math.sin(aa) * r * 0.7, 1.6 * (1 - f)); fs(`rgba(255,210,120,${1 - f})`); } }   // sparks at arrival
    }
    return true;
  }
  return false;
}

// ---------------------------------------------------------------- GROUND-LEVEL SCENE (Day 9): the founder in the village square at night, looking up at the sky.
// Drawn in screen space (no drone projection). ST.sky = { look 0..1 (tilt from the square to the zenith), lantern 0..1 }
// ST.bats: [{t0, t1, x0, y0, x1, y1, s0, s1, ph, hit}] in screen fractions; ST.skyBolts: [{t, x (0..1 launch), tx, ty, fly}]; ST.skyShake: [t,...]
function renderSky(t) {
  const S = ST.sky, look = clamp(sv('skyLook', S.look ?? 0.5)), W = vw, H = vh;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  let jx = 0, jy = 0; for (const t0 of ST.skyShake || []) { const dt = t - t0; if (dt > 0 && dt < 0.35) { const k = (1 - dt / 0.35) * 7; jx += Math.sin(dt * 97) * k; jy += Math.cos(dt * 83) * k; } }
  ctx.translate(jx, jy);
  const hor = H * (0.60 + 0.34 * look);                                                         // the horizon slides down as he looks up
  // --- the sky
  const g = ctx.createLinearGradient(0, hor - H * 1.2, 0, hor); g.addColorStop(0, '#04050c'); g.addColorStop(0.55, '#0a1024'); g.addColorStop(1, '#1c2a4a'); ctx.fillStyle = g; ctx.fillRect(-20, -H, W + 40, hor + H + 20);
  const sky = (u, v) => [u * W, hor - (1 - v) * H * 1.3];                                        // u 0..1 across, v 0 (zenith) .. 1 (horizon)
  for (let k = 0; k < 220; k++) { const [x, y] = sky(hash(k, 1), hash(k, 2) ** 1.4), tw = 0.5 + 0.5 * Math.sin(t * (1 + 2 * hash(k, 3)) + k); if (y < -20) continue; ell(x, y, 0.6 + 0.9 * hash(k, 4) * tw); fs(`rgba(220,228,255,${0.35 + 0.55 * tw * (1 - hash(k, 2))})`); }
  const [mx, my] = sky(0.72, 0.18), mr = 44;
  { const hg = ctx.createRadialGradient(mx, my, mr * 0.9, mx, my, mr * 5); hg.addColorStop(0, 'rgba(200,215,255,0.28)'); hg.addColorStop(1, 'rgba(200,215,255,0)'); ctx.fillStyle = hg; ctx.fillRect(mx - mr * 5, my - mr * 5, mr * 10, mr * 10); }
  ell(mx, my, mr); fs('#e9eefb'); for (const [dx, dy, r] of [[-12, -8, 9], [14, 10, 6], [6, -18, 5], [-18, 14, 4], [20, -6, 3]]) { ell(mx + dx, my + dy, r); fs('rgba(190,200,225,0.55)'); }
  // --- clouds: three drifting layers, moonlit on their upper edge
  const cloud = (cx, cy, w, h, a, lit) => { for (let k = 0; k < 7; k++) { const px = cx + (hash(k, 11) - 0.5) * w, py = cy + (hash(k, 12) - 0.5) * h * 0.6, r = h * (0.45 + 0.4 * hash(k, 13));
      const cg = ctx.createRadialGradient(px, py - r * 0.3, 0, px, py, r); cg.addColorStop(0, `rgba(${34 + 34 * lit},${40 + 36 * lit},${64 + 44 * lit},${a})`); cg.addColorStop(0.75, `rgba(22,27,46,${a * 0.85})`); cg.addColorStop(1, 'rgba(18,22,40,0)'); ctx.fillStyle = cg; ctx.beginPath(); ctx.arc(px, py, r, 0, 2 * PI); ctx.fill(); } };
  for (let L = 0; L < 3; L++) { const speed = [6, 11, 20][L], n = [3, 3, 4][L]; for (let k = 0; k < n; k++) { const u = ((hash(k, 20 + L) * 1.8 + t * speed / W) % 1.8) - 0.4, v = 0.12 + 0.7 * hash(k, 30 + L); const [x, y] = sky(u, v);
      cloud(x, y, 420 + 260 * hash(k, 40 + L), 110 + 50 * hash(k, 41 + L), 0.7 + 0.15 * L / 2, Math.abs(u - 0.72) < 0.3 && v < 0.45 ? 1 : 0.25); } }
  // --- the bats and the bolts (in front of the clouds)
  const batAt = b => { const u = clamp((t - b.t0) / Math.max(0.01, b.t1 - b.t0)), x = lerp(b.x0, b.x1, u) * W, y = lerp(b.y0, b.y1, u) * (hor + 40) + (b.yoff || 0), s = lerp(b.s0, b.s1, u); let jolt = 0; if (b.hit != null) { const dt = t - b.hit; if (dt > 0 && dt < 0.6) jolt = Math.sin(dt * 30) * (1 - dt / 0.6) * 0.5; } return [x, y, s, u, jolt]; };
  const bats = (ST.bats || []).filter(b => t >= b.t0 - 0.05 && t <= b.t1 + 0.3);
  for (const b of bats) {                                                                        // the sweep of a shadow across the foreground is drawn later with the ground
    const [x, y, s, u, jolt] = batAt(b); if (s < 2) continue;
    const beat = Math.sin(t * 6.5 + (b.ph || 0)), dirx = (b.x1 - b.x0) >= 0 ? 1 : -1;
    ctx.save(); ctx.translate(x, y); ctx.rotate(Math.atan2((b.y1 - b.y0) * 0.5, (b.x1 - b.x0)) * 0.6 + jolt); ctx.scale(s / 100, s / 100);
    const wing = (sg) => { const f = 1 - 0.35 * beat; ctx.beginPath(); ctx.moveTo(sg * 10, -4);
      for (const [bx, by, ex, ey] of [[sg * 60, -70 * f, sg * 120, -40 * f], [sg * 95, -20 * f, sg * 130, 10 * f], [sg * 90, 30 * f, sg * 100, 55 * f], [sg * 55, 45 * f, sg * 50, 60 * f]]) ctx.quadraticCurveTo(bx, by, ex, ey);
      ctx.quadraticCurveTo(sg * 30, 30, sg * 8, 26); ctx.closePath(); };
    for (const sg of [-1, 1]) { wing(sg); ctx.fillStyle = '#120d16'; ctx.fill(); ctx.strokeStyle = 'rgba(170,165,210,0.85)'; ctx.lineWidth = 2.2; ctx.stroke();
      for (const [ex, ey] of [[120, -40], [130, 10], [100, 55]]) { ctx.beginPath(); ctx.moveTo(sg * 8, 0); ctx.quadraticCurveTo(sg * 60, ey * (1 - 0.35 * beat) * 0.3, sg * ex, ey * (1 - 0.35 * beat)); ctx.strokeStyle = 'rgba(120,110,150,0.9)'; ctx.lineWidth = 2.4; ctx.stroke(); } }
    ell(0, 8, 14, 22); fs('#161019', 'rgba(170,165,210,0.6)', 1.5); ell(0, -14, 11, 10); fs('#161019', 'rgba(170,165,210,0.6)', 1.2);
    for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 4, -20); ctx.lineTo(sg * 12, -40); ctx.lineTo(sg * 10, -17); ctx.closePath(); ctx.fillStyle = '#161019'; ctx.fill(); ctx.strokeStyle = 'rgba(170,165,210,0.6)'; ctx.lineWidth = 1; ctx.stroke(); }
    for (const sg of [-1, 1]) { ell(sg * 4.5, -14, 3.2, 2.2); fs('rgba(255,60,30,1)'); const eg = ctx.createRadialGradient(sg * 4.5, -14, 0, sg * 4.5, -14, 14); eg.addColorStop(0, 'rgba(255,80,40,0.7)'); eg.addColorStop(1, 'rgba(255,80,40,0)'); ctx.fillStyle = eg; ctx.fillRect(sg * 4.5 - 14, -28, 28, 28); }
    for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 2, -8); ctx.lineTo(sg * 4, -8); ctx.lineTo(sg * 3, -3); ctx.closePath(); ctx.fillStyle = '#f0ebe0'; ctx.fill(); }
    ctx.restore();
  }
  for (const bl of ST.skyBolts || []) {                                                          // bolts streak up from the walls (bottom corners) towards the target
    const lt = (t - bl.t) / (bl.fly || 0.8); if (lt < 0 || lt > 1.2) continue;
    const x0 = bl.x * W, y0 = H + 10, tx = bl.tx * W, ty = bl.ty * (hor + 40), at = v => [lerp(x0, tx, v), lerp(y0, ty, v) - 120 * v * (1 - v)];
    if (lt <= 1) { for (let q = 1; q <= 8; q++) { const a = at(Math.max(0, lt - 0.03 * q)), c = at(Math.max(0, lt - 0.03 * (q - 1))); line([a, c], `rgba(255,${210 - 15 * q},${130 - 12 * q},${0.6 * (1 - q / 9)})`, 7 - 0.7 * q); }
      const p = at(lt), p2 = at(Math.max(0, lt - 0.025)); line([p2, p], 'rgba(240,240,250,1)', 3); ell(p[0], p[1], 3, 2.2); fs('#fff');
      if (lt < 0.15) { const f = 1 - lt / 0.15, fg = ctx.createRadialGradient(x0, y0, 0, x0, y0, 160 * f); fg.addColorStop(0, `rgba(255,235,190,${0.8 * f})`); fg.addColorStop(1, 'rgba(255,200,120,0)'); ctx.fillStyle = fg; ctx.fillRect(x0 - 160, y0 - 160, 320, 320); }
    } else { const f = (lt - 1) / 0.2, p = at(1); for (let j = 0; j < 12; j++) { const aa = hash(j, 51) * 2 * PI, r = 6 + 60 * f * (0.4 + hash(j, 52)); ell(p[0] + Math.cos(aa) * r, p[1] + Math.sin(aa) * r, 2.4 * (1 - f)); fs(`rgba(255,220,140,${1 - f})`); } }
  }
  // --- the village below: far wall with torches, roofs, the tower, trees; everything in silhouette against the sky
  const grd = ctx.createLinearGradient(0, hor, 0, H); grd.addColorStop(0, '#141a2a'); grd.addColorStop(1, '#05060a'); ctx.fillStyle = grd; ctx.fillRect(-20, hor, W + 40, H - hor + 40);
  for (let k = 0; k < 26; k++) { const x = (k / 25) * W; ell(x, hor - 2, 1.6, 1.6); fs('rgba(255,170,80,0.9)'); const lg = ctx.createRadialGradient(x, hor - 2, 0, x, hor - 2, 14); lg.addColorStop(0, 'rgba(255,170,80,0.35)'); lg.addColorStop(1, 'rgba(255,170,80,0)'); ctx.fillStyle = lg; ctx.fillRect(x - 14, hor - 16, 28, 28); }   // torches on the far wall
  const roofs = (y0, hgt, n, seed, col) => { for (let k = 0; k < n; k++) { const x = (hash(k, seed) * 1.1 - 0.05) * W, w = 30 + 40 * hash(k, seed + 1), h = hgt * (0.7 + 0.6 * hash(k, seed + 2));
      poly([[x - w / 2, y0], [x, y0 - h], [x + w / 2, y0]]); fs(col); if (hash(k, seed + 3) < 0.35) { ell(x + (hash(k, seed + 4) - 0.5) * w * 0.5, y0 - h * 0.35, 2.2, 2.6); fs('rgba(255,190,110,0.9)'); } } };
  roofs(hor + 8, 26, 22, 60, '#0e1322'); roofs(hor + 30, 44, 14, 70, '#0a0e1a');
  { const tx = W * 0.3, tb = hor + 40, th = 190 + 120 * look; poly([[tx - 26, tb], [tx - 20, tb - th], [tx + 20, tb - th], [tx + 26, tb]]); fs('#07090f');   // the central tower, close by
    for (let k = 1; k < 5; k++) line([[tx - 24 + k, tb - th * k / 5], [tx + 24 - k, tb - th * k / 5]], 'rgba(40,46,70,0.6)', 1); poly([[tx - 28, tb - th], [tx + 28, tb - th], [tx, tb - th - 30]]); fs('#07090f');
    const f = 1 + 0.2 * Math.sin(t * 13); ell(tx, tb - th - 30, 4 * f, 7 * f); fs('rgba(255,160,70,0.95)'); const tg = ctx.createRadialGradient(tx, tb - th - 30, 0, tx, tb - th - 30, 60); tg.addColorStop(0, 'rgba(255,160,70,0.35)'); tg.addColorStop(1, 'rgba(255,160,70,0)'); ctx.fillStyle = tg; ctx.fillRect(tx - 60, tb - th - 90, 120, 120); }
  for (let k = 0; k < 30; k++) { const x = (hash(k, 80) * 1.2 - 0.1) * W, r = 10 + 12 * hash(k, 81), y = hor + 44 + 14 * hash(k, 82); for (let j = 0; j < 4; j++) { ell(x + (j - 1.5) * r * 0.5, y + 4 * (j % 2), r * 0.7, r * (0.9 - 0.2 * (j % 2))); fs('#05070c'); } }
  // the sweep of the bats' shadows over the square
  for (const b of bats) { const [x, , s] = batAt(b); if (s < 60) continue; const sg = ctx.createLinearGradient(x - s * 1.6, 0, x + s * 1.6, 0); sg.addColorStop(0, 'rgba(0,0,0,0)'); sg.addColorStop(0.5, `rgba(0,0,0,${0.45 * clamp((s - 60) / 100)})`); sg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = sg; ctx.fillRect(x - s * 1.6, hor, s * 3.2, H - hor); }
  // --- the founder, seen from behind, lantern in hand, head tipped back as he looks up
  const fx = W * 0.5, fy = H * 1.02, FH = H * 0.36, lan = S.lantern ?? 1;
  if (lan > 0) { const lx = fx - FH * 0.30, ly = fy - FH * 0.42, f = 1 + 0.06 * Math.sin(t * 9); const lg = ctx.createRadialGradient(lx, ly, 0, lx, ly, FH * 0.9 * f); lg.addColorStop(0, `rgba(255,190,110,${0.55 * lan})`); lg.addColorStop(0.5, `rgba(255,150,70,${0.18 * lan})`); lg.addColorStop(1, 'rgba(255,150,70,0)'); ctx.fillStyle = lg; ctx.fillRect(lx - FH, ly - FH, 2 * FH, 2 * FH); }
  ctx.save(); ctx.translate(fx, fy); const u = FH / 100;
  const coat = '#3a0c16', coatL = '#5a1a26', dark = '#120a0c';
  for (const sd of [-1, 1]) { rrect(sd * 9 * u - 7 * u, -30 * u, 14 * u, 32 * u, 4 * u); fs('#15110e'); }                                 // boots
  poly([[-20 * u, -28 * u], [20 * u, -28 * u], [26 * u, -70 * u], [-26 * u, -70 * u]]); fs(coat, dark, 1.5);                              // the long coat, back
  line([[-2 * u, -30 * u], [-2 * u, -68 * u]], 'rgba(0,0,0,0.35)', 2 * u);
  poly([[-26 * u, -70 * u], [26 * u, -70 * u], [20 * u, -86 * u], [-20 * u, -86 * u]]); fs(coatL, dark, 1.5);                             // shoulders
  line([[22 * u, -82 * u], [36 * u, -58 * u]], coat, 9 * u);                                                                               // right arm down
  line([[-22 * u, -82 * u], [-30 * u, -48 * u]], coat, 9 * u); const hx = -30 * u, hy = -46 * u;                                          // left arm holds the lantern
  ell(hx, hy, 4.5 * u, 4 * u); fs('#d9b08c');
  if (lan > 0) { rrect(hx - 6 * u, hy + 2 * u, 12 * u, 16 * u, 2 * u); fs('rgba(40,30,20,1)', '#0a0806', 1); rrect(hx - 4 * u, hy + 4 * u, 8 * u, 12 * u, 1.5 * u); fs(`rgba(255,200,120,${0.95 * lan})`); ell(hx, hy + 10 * u, 2 * u, 3.5 * u); fs('#fff6d0'); line([[hx, hy + 2 * u], [hx, hy - 1 * u]], '#0a0806', 1.5 * u); }
  const tilt = -0.95 * look;                                                                     // the head tips back as he looks up
  ctx.save(); ctx.translate(0, -88 * u); ctx.rotate(0); ctx.scale(1, 1 - 0.35 * look); ell(0, -8 * u, 9 * u, 11 * u); fs('#1a1410'); ctx.restore();   // the head (hair, from behind), foreshortened as it tips back
  ctx.save(); ctx.translate(0, -100 * u + 14 * u * look); ctx.scale(1, 0.55 + 0.45 * look);
  ell(0, 0, 24 * u, 9 * u); fs(coat, dark, 1.5); rrect(-12 * u, -16 * u, 24 * u, 17 * u, 5 * u); fs(coat, dark, 1.5); line([[-12 * u, -4 * u], [12 * u, -4 * u]], '#c9a24a', 1.6 * u);   // the bordeaux hat with its band
  ctx.restore();
  { const rg = ctx.createLinearGradient(-26 * u, 0, 26 * u, 0); rg.addColorStop(0, 'rgba(255,170,90,0.25)'); rg.addColorStop(0.4, 'rgba(0,0,0,0)'); rg.addColorStop(1, 'rgba(120,140,200,0.18)'); poly([[-26 * u, -70 * u], [26 * u, -70 * u], [20 * u, -28 * u], [-20 * u, -28 * u]]); ctx.fillStyle = rg; ctx.fill(); }   // lantern rim on the left, moon rim on the right
  ctx.restore();
  // ground in front of him, lit by the lantern
  { const gg = ctx.createRadialGradient(fx - FH * 0.3, H, 0, fx - FH * 0.3, H, FH * 0.8); gg.addColorStop(0, `rgba(120,80,40,${0.35 * lan})`); gg.addColorStop(1, 'rgba(120,80,40,0)'); ctx.fillStyle = gg; ctx.fillRect(0, H - FH * 0.5, W, FH * 0.5); }
  // the flare of a volley lights the horizon
  for (const bl of ST.skyBolts || []) { const dt = t - bl.t; if (dt > 0 && dt < 0.25) { const f = 1 - dt / 0.25; ctx.fillStyle = `rgba(255,210,150,${0.18 * f})`; ctx.fillRect(-20, hor - 40, W + 40, 80); } }
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
}
