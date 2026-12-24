// =================================================================== Day 11 additions (8 Nov 2026)
// THE ARENA, south-west of the south gate, west of the river: an oval of sand, three tiers of stone stands, two gates (red west,
// blue east), the commander's balcony, a grate over the cells. The Royal Army (Bin, Crainee, red tabards). Duels. The elf's cage.
let D11 = null;
const SAND = [0.82, 0.70, 0.48], STAND = [0.78, 0.74, 0.66], STANDD = [0.46, 0.42, 0.36], ROYAL = [0.66, 0.12, 0.14], ROYALD = [0.36, 0.05, 0.07], GOLD11 = [0.95, 0.76, 0.30], BLUE11 = [0.18, 0.36, 0.72];
const SEG = 28;
function day11Data() {
  if (!D11) return;
  const d10 = C3.day10_count || 0;
  for (const h of H3) if (d10 && h.n - 5000 >= d10) { h.day = 11; h.k11 = h.n - 5000 - d10; }
}
function arenaNear(box, pad) { return D11 && inBox(D11.arena.x, D11.arena.y, box, pad || 700); }
// ring geometry: tier i (0 inner .. 2 outer) spans radii rx+i*w .. rx+(i+1)*w, top at height (i+1)*h
function tierR(i) { const A = D11.arena; return [A.rx + i * A.tier_w, A.ry + i * A.tier_w, A.rx + (i + 1) * A.tier_w, A.ry + (i + 1) * A.tier_w, (i + 1) * A.tier_h]; }
function onRing(ax, ay, rx, ry, a) { return [ax + Math.cos(a) * rx, ay + Math.sin(a) * ry]; }
function royalFlag(x, y, w, h, t) {                                                 // the Royal Army banner, screen space: red field, gold sword
  const sw = Math.sin(t * 1.4 + x * 0.01) * 1.5;
  poly([[x - w / 2, y], [x + w / 2, y], [x + w / 2 + sw, y + h * 0.75], [x + sw, y + h], [x - w / 2 + sw, y + h * 0.75]]); fs(css(ROYAL), css(ROYALD), 0.8);
  line([[x + sw * 0.5, y + h * 0.18], [x + sw * 0.5, y + h * 0.72]], css(GOLD11), Math.max(1, w * 0.1)); line([[x - w * 0.22 + sw * 0.5, y + h * 0.3], [x + w * 0.22 + sw * 0.5, y + h * 0.3]], css(GOLD11), Math.max(1, w * 0.1));
  line([[x - w / 2 - 1, y], [x + w / 2 + 1, y]], css(GOLD11), 1.4);
}
// ---------------------------------------------------------------- ground
function drawGround11(t, box) {
  if (!D11 || !arenaNear(box, 900)) return;
  const A = D11.arena, X = A.x, Y = A.y, [prx, pry] = A.palisade_r;
  // the clearing: trampled earth fading to grass
  const CR = A.clear || 430; ell(X, Y, CR + 30, CR + 30); fs('#5f7a3c'); ell(X, Y, CR, CR); fs('#6a8542');                                                              // the clearing: grass, then trampled earth
  for (let k = 0; k < 90; k++) { const a = hash(k, 58) * 2 * PI, r = CR - 20 + 50 * hash(k, 59); ell(X + Math.cos(a) * r, Y + Math.sin(a) * r, 26 + 30 * hash(k, 60), 18 + 20 * hash(k, 60)); fs(hash(k, 57) > 0.5 ? '#5f7a3c' : '#6a8542'); }
  const g = ctx.createRadialGradient(X, Y, prx * 0.8, X, Y, prx + 110); g.addColorStop(0, 'rgba(118,104,70,1)'); g.addColorStop(0.7, 'rgba(118,104,70,0.6)'); g.addColorStop(1, 'rgba(118,104,70,0)'); ctx.fillStyle = g; ctx.fillRect(X - prx - 120, Y - pry - 120, 2 * prx + 240, 2 * pry + 240);
  for (let k = 0; k < 160; k++) { const a = hash(k, 61) * 2 * PI, r = 0.75 + 0.5 * hash(k, 62); const x = X + Math.cos(a) * prx * r, y = Y + Math.sin(a) * pry * r; ell(x, y, 5 + 9 * hash(k, 63), 3 + 5 * hash(k, 64)); fs(`rgba(${96 + 30 * hash(k, 65)},${82 + 26 * hash(k, 65)},${54 + 18 * hash(k, 65)},0.8)`); }
  // the road from the south gate
  const R = D11.road; if (R.length > 1) { line(R, 'rgba(112,96,64,1)', 26); line(R, 'rgba(136,118,80,0.9)', 18); for (let k = 0; k < 70; k++) { const u = hash(k, 66), i = Math.min(R.length - 2, Math.floor(u * (R.length - 1))), v = u * (R.length - 1) - i, x = R[i][0] + (R[i + 1][0] - R[i][0]) * v + (hash(k, 67) - 0.5) * 12, y = R[i][1] + (R[i + 1][1] - R[i][1]) * v + (hash(k, 68) - 0.5) * 12; ell(x, y, 2.5, 1.6); fs('rgba(90,76,50,0.7)'); } }
  // footprints of the stands, then the sand
  const [ox, oy] = [A.rx + A.tiers * A.tier_w, A.ry + A.tiers * A.tier_w];
  ell(X, Y, ox + 8, oy + 8); fs(css(STAND.map(v => v * 0.85)));
  ell(X, Y, A.rx, A.ry); fs(css(SAND), css([0.55, 0.45, 0.30]), 2);
  for (let k = 0; k < 120; k++) { const a = hash(k, 71) * 2 * PI, r = Math.sqrt(hash(k, 72)) * 0.95; ell(X + Math.cos(a) * A.rx * r, Y + Math.sin(a) * A.ry * r, 4 + 8 * hash(k, 73), 2 + 4 * hash(k, 73)); fs(`rgba(${200 + 30 * hash(k, 74)},${175 + 25 * hash(k, 74)},${125 + 20 * hash(k, 74)},0.55)`); }
  ell(X, Y, A.rx * 0.55, A.ry * 0.55); fs(null, 'rgba(120,95,60,0.55)', 1.6);                                                     // the fighting circle
  line([[X - A.rx * 0.08, Y], [X + A.rx * 0.08, Y]], 'rgba(120,95,60,0.6)', 1.4); line([[X, Y - A.ry * 0.1], [X, Y + A.ry * 0.1]], 'rgba(120,95,60,0.6)', 1.4);
  const sun = ST.night < 0.3 ? 1 - ST.night / 0.3 : 0;                                                                              // the stands' shadow on the west of the sand
  if (sun > 0) { ctx.save(); ctx.beginPath(); ctx.ellipse(X, Y, A.rx, A.ry, 0, 0, 2 * PI); ctx.clip(); const sg = ctx.createLinearGradient(X - A.rx, 0, X - A.rx * 0.35, 0); sg.addColorStop(0, `rgba(40,30,20,${0.38 * sun})`); sg.addColorStop(1, 'rgba(40,30,20,0)'); ctx.fillStyle = sg; ctx.fillRect(X - A.rx, Y - A.ry, A.rx, 2 * A.ry); ctx.restore(); }
  // the grate over the cells, south edge of the sand
  const [gx, gy] = A.grate; rrect(gx - 12, gy - 5, 24, 10, 2); fs('#2a2622', '#111', 1); for (let k = -9; k <= 9; k += 4.5) line([[gx + k, gy - 4], [gx + k, gy + 4]], '#4a4440', 1); line([[gx - 11, gy], [gx + 11, gy]], '#4a4440', 1);
  const cg = ctx.createRadialGradient(gx, gy, 0, gx, gy, 20); cg.addColorStop(0, 'rgba(150,80,255,0.25)'); cg.addColorStop(1, 'rgba(150,80,255,0)'); ctx.fillStyle = cg; ctx.fillRect(gx - 20, gy - 20, 40, 40);
  // the queue of volunteers' tents, east side, outside the palisade
  if (A.palisade !== 0) for (let k = 0; k < 14; k++) { const x = X + prx + 40 + (k % 4) * 46 + (hash(k, 81) - 0.5) * 10, y = Y - 120 + Math.floor(k / 4) * 70 + (hash(k, 82) - 0.5) * 14; ell(x + 6, y + 6, 16, 9); fs('rgba(0,0,0,0.25)'); }
}
// ---------------------------------------------------------------- tall things of the arena (kind 29)
function arena11Draws(box, draw) {
  if (!arenaNear(box, 900)) return;
  const A = D11.arena, X = A.x, Y = A.y;
  for (let i = 0; i < A.tiers; i++) for (let s = 0; s < SEG; s++) { const a = (s + 0.5) / SEG * 2 * PI, [r0x, r0y, r1x, r1y] = tierR(i); const [px, py] = onRing(X, Y, (r0x + r1x) / 2, (r0y + r1y) / 2, a); draw.push([py + (Math.sin(a) < 0 ? -40 : 0), 29, { tier: i, s }]); }
  draw.push([A.gates.west[1] + 1, 29, { gate: 'west' }]); draw.push([A.gates.east[1] + 1, 29, { gate: 'east' }]);
  draw.push([A.balcony[1] - 36, 29, { balcony: 1 }]);
  const [prx, pry] = A.palisade_r;
  if (A.palisade !== 0) for (let s = 0; s < 44; s++) { const a = s / 44 * 2 * PI; if (Math.abs(Math.sin(a)) < 0.12 && Math.cos(a) > 0) continue; const [px, py] = onRing(X, Y, prx, pry, a); draw.push([py, 29, { post: [px, py] }]); }
  if (A.palisade !== 0) for (let k = 0; k < 14; k++) { const x = X + prx + 40 + (k % 4) * 46 + (hash(k, 81) - 0.5) * 10, y = Y - 120 + Math.floor(k / 4) * 70 + (hash(k, 82) - 0.5) * 14; draw.push([y + 8, 29, { tent: [x, y, k] }]); }
  if (ST.duel) draw.push([ST.duel.y + 2, 29, { duel: 1 }]);
}
function drawArenaPart11(o, t) {
  const A = D11.arena, X = A.x, Y = A.y, night = ST.night;
  if (o.tier != null) {
    const i = o.tier, s = o.s, a0 = s / SEG * 2 * PI, a1 = (s + 1) / SEG * 2 * PI, [r0x, r0y, r1x, r1y, h] = tierR(i), hb = i * A.tier_h;
    const p00 = onRing(X, Y, r0x, r0y, a0), p01 = onRing(X, Y, r0x, r0y, a1), p10 = onRing(X, Y, r1x, r1y, a0), p11 = onRing(X, Y, r1x, r1y, a1);
    const north = Math.sin((a0 + a1) / 2) < 0;
    const shade = 0.78 + 0.22 * Math.max(0, Math.cos((a0 + a1) / 2 - 0.3));
    // the step face: inner wall of this tier (visible on the north half), the outer riser everywhere
    q8([L8(p00[0], p00[1], 0), L8(p01[0], p01[1], 0), L8(p01[0], p01[1], h), L8(p00[0], p00[1], h)], css(STANDD.map(v => v * (north ? 0.9 + 0.2 * (1 - shade) : 1.1))), 'rgba(20,16,12,0.6)', 0.6);
    q8([L8(p10[0], p10[1], 0), L8(p11[0], p11[1], 0), L8(p11[0], p11[1], h), L8(p10[0], p10[1], h)], css(STANDD.map(v => v * (0.85 + 0.3 * shade))), 'rgba(20,16,12,0.6)', 0.6);
    q8([L8(p00[0], p00[1], h), L8(p01[0], p01[1], h), L8(p11[0], p11[1], h), L8(p10[0], p10[1], h)], css(STAND.map(v => v * shade)), 'rgba(40,34,26,0.7)', 0.6);
    // the aisle every 7 segments
    if (s % 7 === 0) { const m0 = L8(p00[0], p00[1], h), m1 = L8(p10[0], p10[1], h); line([m0, m1], css(STANDD), 2.2); }
    // spectators: coloured dots on the step, cheering
    const n = 5, cheer = sv('cheer', 0.4);
    for (let k = 0; k < n; k++) { const u = (k + 0.5) / n, a = a0 + (a1 - a0) * u, rr = 0.35 + 0.3 * hash(s * 31 + k, i + 90), [px, py] = onRing(X, Y, r0x + (r1x - r0x) * rr, r0y + (r1y - r0y) * rr, a); const col = [[0.85, 0.30, 0.25], [0.25, 0.45, 0.80], [0.90, 0.75, 0.30], [0.35, 0.65, 0.40], [0.80, 0.80, 0.85], [0.55, 0.35, 0.65]][(s * 7 + k * 3 + i) % 6];
      const jump = cheer * Math.max(0, Math.sin(t * 9 + hash(s, k) * 6.28)) * 2.2, p = L8(px, py, h + 4 + jump); ell(p[0], p[1], 1.6, 2.2); fs(css(col)); ell(p[0], p[1] - 2.4, 1.1, 1.1); fs(css([0.92, 0.80, 0.66]));
      if (cheer > 0.5 && (s + k) % 3 === 0) { line([[p[0] - 1.6, p[1] - 1], [p[0] - 2.6, p[1] - 4 - jump]], css(col), 0.7); line([[p[0] + 1.6, p[1] - 1], [p[0] + 2.6, p[1] - 4 - jump]], css(col), 0.7); } }
    // torches on the top tier
    if (i === A.tiers - 1 && s % 2 === 0) { const [tx, ty] = onRing(X, Y, r1x - 4, r1y - 4, (a0 + a1) / 2); const tp = L8(tx, ty, h + 12); line([L8(tx, ty, h), tp], '#3a2a1a', 1.2);
      if (night > 0.1) { const f = 1 + 0.2 * Math.sin(t * 11 + s); ell(tp[0], tp[1] - 2 * f, 1.8 * f, 3 * f); fs('rgba(255,160,60,0.95)'); addLight(tx, ty, h + 14, 46, [1, 0.6, 0.25], 0.6); } else { ell(tp[0], tp[1], 1.4, 1.4); fs('#2a2018'); } }
    return;
  }
  if (o.gate) {                                                                        // a gate tower through the stands: two square towers, an arch, a banner
    const east = o.gate === 'east', [gx, gy] = A.gates[o.gate], col = east ? BLUE11 : ROYAL, H = A.tiers * A.tier_h + 26, w = 16, dpth = 3 * A.tier_w + 12, dir = east ? 1 : -1;
    for (const sd of [-1, 1]) { const ty = gy + sd * 20; q8([L8(gx - dpth / 2 * dir - w / 2 * dir, ty, 0), L8(gx + dpth / 2 * dir + w / 2 * dir, ty, 0), L8(gx + dpth / 2 * dir + w / 2 * dir, ty, H), L8(gx - dpth / 2 * dir - w / 2 * dir, ty, H)], css(STAND.map(v => v * 0.9)), 'rgba(30,24,18,0.8)', 0.8); }
    const a0 = L8(gx - dpth / 2 * dir, gy - 20, 0), a1 = L8(gx - dpth / 2 * dir, gy + 20, 0), a2 = L8(gx - dpth / 2 * dir, gy - 20, H), a3 = L8(gx - dpth / 2 * dir, gy + 20, H);
    q8([a0, a1, a3, a2], css(STAND.map(v => v * 0.95)), 'rgba(30,24,18,0.8)', 0.8);                                                  // the front face (towards the sand)
    const arch = L8(gx - dpth / 2 * dir, gy, 0); ctx.beginPath(); ctx.moveTo(arch[0] - 9, arch[1]); ctx.lineTo(arch[0] - 9, arch[1] - 14); ctx.quadraticCurveTo(arch[0], arch[1] - 26, arch[0] + 9, arch[1] - 14); ctx.lineTo(arch[0] + 9, arch[1]); ctx.closePath(); fs('#120e0c');
    const top = L8(gx, gy, H); rect8(top[0] - dpth / 2 - w / 2, top[1] - 6, dpth + w, 12, css(STAND.map(v => v * 1.05)));
    for (const sd of [-1, 1]) { const b = L8(gx + sd * 22, gy, H + 2); line([b, [b[0], b[1] - 30]], '#3a2a1a', 1.6); royalFlag(b[0], b[1] - 30, 12, 20, t); }
    if (east) { ctx.save(); ctx.globalCompositeOperation = 'source-atop'; ctx.restore(); }
    const bf = L8(gx + dir * (dpth / 2 + 2), gy, H - 6); ell(bf[0], bf[1], 7, 7); fs(css(col), css(GOLD11), 1.2);                   // the gate's colour disc
    return;
  }
  if (o.balcony) {                                                                     // the commander's box on the north tier: wood, two banners
    const [bx, by] = A.balcony, H = A.tiers * A.tier_h, w = 36, d = 16;
    q8([L8(bx - w / 2, by + d, H), L8(bx + w / 2, by + d, H), L8(bx + w / 2, by + d, H + 10), L8(bx - w / 2, by + d, H + 10)], '#5a3f28', '#2a1a10', 0.8);
    rect8(L8(bx - w / 2, by - d, H + 10)[0], L8(bx, by - d, H + 10)[1], w, 2 * d, '#7a5a3a');
    for (let k = -2; k <= 2; k++) line([L8(bx + k * 9, by - d, H + 10), L8(bx + k * 9, by + d, H + 10)], 'rgba(40,24,12,0.5)', 0.8);
    q8([L8(bx - w / 2, by - d, H + 10), L8(bx + w / 2, by - d, H + 10), L8(bx + w / 2, by - d, H + 40), L8(bx - w / 2, by - d, H + 40)], '#4a3222', '#2a1a10', 0.8);   // back wall
    const r0 = L8(bx - w / 2 - 2, by - d, H + 40), r1 = L8(bx + w / 2 + 2, by - d, H + 40); q8([[r0[0], r0[1]], [r1[0], r1[1]], [r1[0] - 4, r1[1] - 8], [r0[0] + 4, r0[1] - 8]], css(ROYAL), css(ROYALD), 0.8);   // canopy
    const f1 = L8(bx - 12, by - d + 1, H + 38), f2 = L8(bx + 12, by - d + 1, H + 38); royalFlag(f1[0], f1[1], 12, 22, t);
    poly([[f2[0] - 6, f2[1]], [f2[0] + 6, f2[1]], [f2[0] + 6, f2[1] + 16], [f2[0], f2[1] + 22], [f2[0] - 6, f2[1] + 16]]); fs(css([0.16, 0.40, 0.26]), '#0a2014', 0.8); fir10(f2[0], f2[1] + 9, 2.6, css([0.95, 0.9, 0.75]));
    return;
  }
  if (o.post) { const [px, py] = o.post; line([L8(px, py, 0), L8(px, py, 16)], '#5a4630', 2.4); const tp = L8(px, py, 16); ell(tp[0], tp[1], 1.4, 1); fs('#6a5438'); return; }
  if (o.tent) { const [x, y, k] = o.tent, col = [[0.80, 0.72, 0.56], [0.66, 0.30, 0.26], [0.30, 0.42, 0.66]][k % 3]; const b0 = L8(x - 14, y + 8, 0), b1 = L8(x + 14, y + 8, 0), tp = L8(x, y, 18); poly([b0, b1, tp]); fs(css(col), 'rgba(20,14,8,0.7)', 0.7); const bk = L8(x - 14, y - 8, 0), bk2 = L8(x + 14, y - 8, 0); q8([bk, bk2, tp, tp], css(col.map(v => v * 0.8))); return; }
  if (o.duel) return drawDuel11(t);
}
// ---------------------------------------------------------------- fighters and the Royal Army
function fighter11(kind, x, y, t, i, extra) {                                        // kinds: farmer, knight2, axeman, spearman, royal, bin, crainee
  const ph = hash(i, 51) * 6.28, bob = Math.abs(Math.sin(t * 8 + ph)) * (extra.moving ? 1.5 : 0.2), K = extra.k || 1, lean = extra.lean || 0, down = extra.down || 0;
  const B = (dx, dy, h) => P(x + dx + lean * h * 0.06, y + dy, h * K * (1 - down * 0.85));
  ell(x + 1.5, y + 1.5, 4.4 * K, 2.8 * K); fs('rgba(0,0,0,0.4)');
  const body = (c0, c1, w) => { const b = B(0, 0, 0), s = B(0, 0, 10 + bob); poly([[b[0] - w * K, b[1]], [b[0] + w * K, b[1]], [s[0] + 2.4 * K, s[1]], [s[0] - 2.4 * K, s[1]]]); fs(css(c0), css(c1), 0.6); return s; };
  const head = (c, cap) => { const hd = B(0, 0, 13 + bob); ell(hd[0], hd[1], 2.6 * K, 2.8 * K); fs(css(c), css(c.map(v => v * 0.5)), 0.5); return hd; };
  const weapon = extra.weapon || 'none', raise = extra.raise || 0;
  if (kind === 'farmer') { body([0.52, 0.38, 0.22], [0.25, 0.17, 0.08], 4); const hd = head([0.92, 0.80, 0.66]); ell(hd[0], hd[1] - 1.5 * K, 4.2 * K, 1.4 * K); fs(css([0.86, 0.72, 0.40]), css([0.5, 0.4, 0.2]), 0.5); ell(hd[0], hd[1] - 2.2 * K, 2 * K, 1.4 * K); fs(css([0.86, 0.72, 0.40]));
    const g0 = B(3.5, 0, 2 + raise * 6), g1 = B(4 + raise * 2, -1, 20 + raise * 8 + bob); line([g0, g1], '#6a4a2a', 1); for (const dx of [-1.6, 0, 1.6]) line([[g1[0] + dx, g1[1] + 1], [g1[0] + dx * 1.3, g1[1] - 3.5]], css(SILV), 0.9); return true; }
  if (kind === 'knight2') { body([0.70, 0.72, 0.78], [0.28, 0.28, 0.34], 4.4); const hd = head([0.80, 0.82, 0.88]); rect8(hd[0] - 2 * K, hd[1] - 0.2 * K, 4 * K, 1.1 * K, '#0b0810'); line([[hd[0], hd[1] - 3 * K], [hd[0] - 1.5 * K, hd[1] - 7 * K]], css(BLUE11), 1.6);
    const sh = B(-3.6, 1, 6 + bob); ell(sh[0], sh[1], 3.6 * K, 4 * K); fs(css([0.62, 0.64, 0.70]), css([0.28, 0.28, 0.32]), 0.7); ell(sh[0], sh[1], 1.2 * K); fs(css(BLUE11));
    const g0 = B(3.5, 0, 6 + bob), g1 = raise ? B(4, -1, 24 + bob) : B(9 + lean * 2, 0, 4 + bob); line([g0, g1], css([0.94, 0.95, 1]), 1.3); line([B(2, 0, 6.5 + bob), B(5, 0, 5.5 + bob)], css(GOLD11), 1.2); return true; }
  if (kind === 'axeman') { body([0.42, 0.30, 0.22], [0.18, 0.12, 0.08], 4.6); const hd = head([0.88, 0.72, 0.58]); ell(hd[0], hd[1] - 1.8 * K, 2.4 * K, 1.2 * K); fs(css([0.35, 0.22, 0.12]));
    const g0 = B(3.5, 0, 4 + bob), g1 = B(2 - raise * 3, -2, 20 + raise * 6 + bob); line([g0, g1], '#5a4028', 1.2); poly([[g1[0] - 1, g1[1] + 2], [g1[0] + 4.5, g1[1] - 2.5], [g1[0] + 3, g1[1] + 4]]); fs(css(SILV), css(SILVD), 0.5); return true; }
  if (kind === 'spearman') { body([0.30, 0.42, 0.34], [0.12, 0.2, 0.14], 4); const hd = head([0.90, 0.78, 0.64]); const sh = B(-3.4, 1, 6 + bob); ell(sh[0], sh[1], 3 * K, 3.4 * K); fs(css([0.46, 0.34, 0.22]), css([0.2, 0.14, 0.08]), 0.7);
    const g0 = B(3.5, 0, 0), g1 = B(5 + lean * 3, -1, 24 + bob); line([g0, g1], '#6a4a2a', 1); poly([[g1[0] - 1.3, g1[1] + 1], [g1[0] + 1.3, g1[1] + 1], [g1[0], g1[1] - 4]]); fs(css(SILV)); return true; }
  if (kind === 'royal') { body(ROYAL, ROYALD, 4.2); const ch = B(0, 0, 7 + bob); line([[ch[0], ch[1] - 2 * K], [ch[0], ch[1] + 2 * K]], css(GOLD11), 0.9); const hd = head([0.78, 0.80, 0.86]); rect8(hd[0] - 2 * K, hd[1] - 0.2 * K, 4 * K, 1 * K, '#0b0810');
    const sh = B(-3.6, 1, 6 + bob); ell(sh[0], sh[1], 3.4 * K, 3.8 * K); fs(css(ROYAL), css(GOLD11), 0.8); line([[sh[0], sh[1] - 2 * K], [sh[0], sh[1] + 2 * K]], css(GOLD11), 0.8);
    const g0 = B(3.5, 0, 0), g1 = B(3.5, 0, 22 + bob); line([g0, g1], '#6a4a2a', 0.9); poly([[g1[0] - 1.2, g1[1] + 1], [g1[0] + 1.2, g1[1] + 1], [g1[0], g1[1] - 3.5]]); fs(css(SILV)); return true; }
  if (kind === 'bin') {                                                                // Bin, commander of the Royal Army: red cape, gold-trimmed armour, gold helm with a red plume, long sword
    const KK = 1.3 * K; const b = B(0, 0, 0), s = B(0, 0, 12 * 1.3 + bob), hd = B(0, 0, 15 * 1.3 + bob);
    poly([[b[0] - 5.6 * KK, b[1] + 1], [b[0] + 5.6 * KK, b[1] + 1], [s[0] + 3 * KK, s[1]], [s[0] - 3 * KK, s[1]]]); fs(css(ROYAL), css(ROYALD), 0.8);
    const ch = B(0, 0, 8 * 1.3 + bob); ell(ch[0], ch[1], 3.4 * KK, 3.4 * KK); fs(css(GOLD11), css([0.5, 0.36, 0.1]), 0.7); ell(ch[0], ch[1], 1.3 * KK); fs(css(ROYAL));
    ell(hd[0], hd[1], 3.2 * KK, 3.4 * KK); fs(css(GOLD11), css([0.5, 0.36, 0.1]), 0.7); rect8(hd[0] - 2.6 * KK, hd[1] - 0.2 * KK, 5.2 * KK, 1.2 * KK, '#0b0810');
    line([[hd[0], hd[1] - 3 * KK], [hd[0] - 1.5 * KK, hd[1] - 9 * KK], [hd[0] - 4 * KK, hd[1] - 11 * KK]], css(ROYAL), 2.2);
    const g0 = B(4.5 * 1.3, 0, 8 * 1.3 + bob), g1 = raise ? B(5.5 * 1.3, 0, 30 * 1.3 + bob) : B(7 * 1.3, 0, 1); line([g0, g1], css([0.95, 0.96, 1]), 1.6); line([B(2.5 * 1.3, 0, 8.5 * 1.3 + bob), B(6.5 * 1.3, 0, 7.5 * 1.3 + bob)], css(GOLD11), 1.6);
    addLight(x, y, 10, 20, [1, 0.8, 0.4], 0.3); return true; }
  if (kind === 'crainee') {                                                            // Crainee, his second: red cape, silver helm, the Royal Army standard
    const KK = 1.2 * K; const b = B(0, 0, 0), s = B(0, 0, 12 * 1.2 + bob), hd = B(0, 0, 15 * 1.2 + bob);
    poly([[b[0] - 5 * KK, b[1] + 1], [b[0] + 5 * KK, b[1] + 1], [s[0] + 2.8 * KK, s[1]], [s[0] - 2.8 * KK, s[1]]]); fs(css(ROYAL), css(ROYALD), 0.8);
    const ch = B(0, 0, 7.5 * 1.2 + bob); ell(ch[0], ch[1], 3 * KK, 3.2 * KK); fs(css(SILV), css(SILVD), 0.6); line([[ch[0], ch[1] - 2 * KK], [ch[0], ch[1] + 2 * KK]], css(GOLD11), 1);
    ell(hd[0], hd[1], 3 * KK, 3.2 * KK); fs(css(SILV), css(SILVD), 0.6); rect8(hd[0] - 2.4 * KK, hd[1] - 0.2 * KK, 4.8 * KK, 1.2 * KK, '#0b0810');
    const p0 = B(4 * 1.2, 0, 0), p1 = B(4 * 1.2, 0, 34 * 1.2 + bob); line([p0, p1], '#5a4028', 1.3); royalFlag(p1[0] + 6, p1[1], 11, 18, t); return true; }
  return false;
}
function unit11(kind, x, y, t, i, extra) { return fighter11(kind, x, y, t, i, extra); }
// ---------------------------------------------------------------- the duel: ST.duel = {x, y, a: axis angle, k1, k2, ph, win (0..1), speed}
function drawDuel11(t) {
  const d = ST.duel, s = d.speed || 1, win = clamp(sv('duelwin', d.win || 0)), tt = t * s + (d.ph || 0);
  const ca = Math.cos(d.a || 0), sa = Math.sin(d.a || 0), gap = 13;
  const l1 = Math.max(0, Math.sin(tt * 3.1)) * 6, l2 = Math.max(0, Math.sin(tt * 3.1 + 2.0)) * 6;                              // lunges
  const x1 = d.x - ca * (gap - l1 + win * 4), y1 = d.y - sa * (gap - l1 + win * 4), x2 = d.x + ca * (gap - l2), y2 = d.y + sa * (gap - l2);
  fighter11(d.k1, x1, y1, t, 1, { moving: win < 0.5, lean: l1 * 0.3, raise: win, k: d.s1 || 1 });                                // the farmer (winner) on the left
  fighter11(d.k2, x2, y2, t, 2, { moving: win < 0.5, lean: -l2 * 0.3, down: win, k: d.s2 || 1 });                               // the knight (loser) on the right
  const clash = Math.max(0, Math.sin(tt * 3.1 + 1.0)); if (win < 0.5 && clash > 0.92) { const c = P(d.x, d.y, 14); for (let k = 0; k < 6; k++) { const a = k / 6 * 2 * PI + tt; line([[c[0], c[1]], [c[0] + Math.cos(a) * 6, c[1] + Math.sin(a) * 6]], 'rgba(255,245,200,0.95)', 1.2); } ell(c[0], c[1], 2.2, 2.2); fs('rgba(255,255,255,1)'); addLight(d.x, d.y, 14, 30, [1, 0.9, 0.7], 0.6); }
  if (win < 0.5 && Math.abs(l1 - l2) > 4) dustAt(P(d.x, d.y, 0)[0], P(d.x, d.y, 0)[1] + 2, 6, 0.3, (tt * 3) | 0);
}
// ---------------------------------------------------------------- the elf's cage, in the hidden hall (kind 30), drawn in front of what stands inside it
function cage11Draws(box, draw) { if (D11 && D10 && hall10Near(box)) draw.push([D11.cage[1] + 14, 30, 'cage']); }
function drawCage11(t) {
  const [cx, cy] = D11.cage, w = 28, dpt = 24, H = 34;
  ell(cx, cy + dpt / 2 + 4, w * 0.9, 6); fs('rgba(0,0,0,0.45)');
  const bar = (x, y) => line([L8(x, y, 0), L8(x, y, H)], '#3a3a44', 1.6);
  const op = clamp(sv('cageopen', 0)), hx = cx + 1 * (w / 3.5), dl = 2 * (w / 3.5);                                    // the door: the front bars right of the hinge swing open towards the camera
  for (let k = -3; k <= 3; k++) { if (op > 0.02 && k >= 2) continue; bar(cx + k * (w / 3.5), cy + dpt / 2); }
  if (op > 0.02) { const a = op * 1.7; for (let k = 1; k <= 2; k++) { const r = k * (w / 3.5), x = hx + Math.cos(a) * r, y = cy + dpt / 2 + Math.sin(a) * r; bar(x, y); }
    for (const z of [H, H * 0.5, 2]) line([L8(hx, cy + dpt / 2, z), L8(hx + Math.cos(a) * dl, cy + dpt / 2 + Math.sin(a) * dl, z)], '#4a4a54', 1.6); }
  for (let k = -3; k <= 3; k += 6) for (let j = -1; j <= 1; j++) bar(cx + k * (w / 3.5), cy + j * dpt / 2);
  for (const z of [H, H * 0.5, 2]) { line([L8(cx - w / 2 - 1, cy + dpt / 2, z), L8(op > 0.02 ? hx : cx + w / 2 + 1, cy + dpt / 2, z)], '#4a4a54', 1.6); line([L8(cx - w / 2 - 1, cy - dpt / 2, z), L8(cx - w / 2 - 1, cy + dpt / 2, z)], '#4a4a54', 1.2); line([L8(cx + w / 2 + 1, cy - dpt / 2, z), L8(cx + w / 2 + 1, cy + dpt / 2, z)], '#4a4a54', 1.2); }
  if (op < 0.05) { const lk = L8(cx + w / 2 - 3, cy + dpt / 2, H * 0.5); rect8(lk[0] - 2, lk[1] - 3, 4, 5, css(GOLD11)); }
  const tp = L8(cx, cy, H); for (let k = -3; k <= 3; k++) line([L8(cx + k * (w / 3.5), cy - dpt / 2, H), L8(cx + k * (w / 3.5), cy + dpt / 2, H)], '#3a3a44', 1.2);
  ptorch(cx - w / 2 - 14, cy - 10, 30, t, 7, false); ptorch(cx + w / 2 + 14, cy - 10, 30, t, 8, false);
}
