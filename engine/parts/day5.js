
// =================================================================== Day 5 additions (2 Nov 2026)
// 1,600 new houses (rows 2032/2050/2068), the two bars in the cleared south (top comment, @walczakcolin & @tobias_rs123),
// the Great Wall, gates and towers turned to stone, the founder's house, forge, kitchen and training camp rebuilt in stone,
// a cutaway of the bar with villagers drinking, and small life: dust, sparkles, birds, cloud shadows.
// Every animation is a pure function of the episode state (ST.*), set per shot with "set" in episode.json.
let D5 = null, CSSF = null;
const STONE = [0.62, 0.60, 0.56], SLATE = [0.36, 0.38, 0.46];
function stoneify(c) { const L = 0.30 * c[0] + 0.59 * c[1] + 0.11 * c[2], v = Math.min(0.86, 0.17 + L * 1.08); return [v * 0.99, v * 0.97, v * 0.95 + Math.max(0, 0.45 - v) * 0.10]; }
function slateify(c) { const L = 0.30 * c[0] + 0.59 * c[1] + 0.11 * c[2], v = 0.20 + L * 0.55; return [v * 0.86, v * 0.92, v * 1.12]; }
const sv = (k, d) => ST[k] == null ? d : ST[k];                // state value with a default
const backE = u => { u = clamp(u); const c = 1.7; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };

function day5Data() {
  if (!D5) return;
  const d4 = C3.day4_count || C3.houses3.length;
  for (const h of H3) if (h.n - 5000 >= d4) { h.day = 5; h.k5 = h.n - 5000 - d4; }
  WALL_PIECES.forEach((p, i) => { p.i = i; });
}

// ---------------------------------------------------------------- stone helpers
function stoneFace(a, b, z0, z1, Q, col, lit, step = 4.5) {
  poly([Q(...a, z0), Q(...b, z0), Q(...b, z1), Q(...a, z1)]); fs(css(col.map(v => Math.min(1, v * lit))), 'rgba(28,26,24,0.85)', 0.6);
  if (sc < 0.9) return;
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]); let i = 0;
  for (let z = z0; z < z1 - 0.5; z += step, i++) {
    const zz = Math.min(z1, z + step);
    if (z > z0) line([Q(...a, z), Q(...b, z)], 'rgba(40,38,34,0.55)', 0.5);
    for (let s = (i % 2 ? 2.6 : 5.6); s < L - 1; s += 6.2) { const u = s / L, q = [lerp(a[0], b[0], u), lerp(a[1], b[1], u)]; line([Q(...q, z + 0.4), Q(...q, zz - 0.4)], 'rgba(40,38,34,0.45)', 0.45); }
  }
  // a few lighter stones and moss at the foot
  for (let k = 0; k < Math.floor(L / 9); k++) { const u = (k + 0.5) / Math.floor(L / 9 + 1), q = [lerp(a[0], b[0], u), lerp(a[1], b[1], u)], zz = z0 + (z1 - z0) * hash(k + L, 7);
    const p0 = Q(...q, zz); ell(p0[0], p0[1], 1.6, 1.0); fs(`rgba(255,255,250,${0.07 + 0.06 * hash(k, 9)})`); }
}
// visible walls of a box (outward normals) + gable roof along x. Returns the local projector.
function stoneBuilding(cx, cy, W, Dd, H, sun, o = {}) {
  const Q = (x, y, z) => P(cx + x, cy + y, z), col = o.col || STONE, Hr = H + (o.rise ?? 16);
  if (sun[2] > 0.01) { const L = sun[2] * Hr * 0.8; poly([[cx - W, cy + Dd], [cx + W, cy + Dd], [cx + W + sun[0] * L, cy + Dd + sun[1] * L], [cx + W + sun[0] * L, cy - Dd + sun[1] * L], [cx - W + sun[0] * L, cy - Dd + sun[1] * L]]); fs('rgba(0,0,0,0.30)'); }
  for (const [a, b, n] of [[[-W, -Dd], [W, -Dd], [0, -1]], [[W, -Dd], [W, Dd], [1, 0]], [[-W, Dd], [-W, -Dd], [-1, 0]], [[-W, Dd], [W, Dd], [0, 1]]]) {
    if (n[0] * (eye[0] - cx - (a[0] + b[0]) / 2) + n[1] * (eye[1] - cy - (a[1] + b[1]) / 2) <= 0) continue;
    stoneFace(a, b, 0, H, Q, col, 0.80 + 0.16 * (n[0] * -sun[0] + n[1] * -sun[1]));
    if (o.face) o.face(a, b, n, Q);
  }
  if (o.noRoof) return Q;
  const R = o.roof || SLATE, e = 4, m0 = Q(-W - e, 0, Hr), m1 = Q(W + e, 0, Hr);
  for (const sx of [-1, 1]) if (sx * (eye[0] - cx - sx * W) > 0) { poly([Q(sx * W, -Dd, H), Q(sx * W, Dd, H), Q(sx * W, 0, Hr)]); fs(css(col.map(v => v * 0.85)), 'rgba(28,26,24,0.8)', 0.6); }
  const b0 = Q(-W - e, -Dd - e, H - 2), b1 = Q(W + e, -Dd - e, H - 2), f0 = Q(-W - e, Dd + e, H - 2), f1 = Q(W + e, Dd + e, H - 2);
  poly([b0, b1, m1, m0]); fs(css(R.map(v => v * 0.66)), 'rgba(16,16,20,0.9)', 0.7);
  poly([m0, m1, f1, f0]); fs(css(R), 'rgba(16,16,20,0.9)', 0.7);
  const rows = Math.max(4, Math.round(Dd / 3));
  for (let k = 1; k < rows; k++) { const u = k / rows; line([lerpP(m0, f0, u), lerpP(m1, f1, u)], 'rgba(20,20,28,0.5)', 0.6); line([lerpP(b0, m0, u), lerpP(b1, m1, u)], 'rgba(20,20,28,0.35)', 0.5); }
  line([m0, m1], css(R.map(v => v * 0.5)), 1.8);
  return Q;
}
// wipe from old to new, bottom-up on screen, with a glowing seam and dust (g = 0..1)
function wipe(g, x0, x1, yBase, yTop, drawOld, drawNew, seed = 0) {
  if (g <= 0) return drawOld(); if (g >= 1) return drawNew();
  const yc = lerp(yBase, yTop, ease(g));
  ctx.save(); ctx.beginPath(); ctx.rect(-1e6, yc, 2e6, 2e6); ctx.clip(); drawNew(); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(-1e6, -2e6, 2e6, 2e6 + yc); ctx.clip(); drawOld(); ctx.restore();
  line([[x0, yc], [x1, yc]], 'rgba(255,220,140,0.85)', 1.2);
  const n = Math.max(3, Math.floor((x1 - x0) / 7));
  for (let k = 0; k < n; k++) {
    const x = lerp(x0, x1, hash(k, seed + 3)), up = (ST.t * 1.7 + hash(k, seed + 5)) % 1;
    ell(x, yc - up * 10, 0.9 + 0.6 * hash(k, 11), 0.9 + 0.6 * hash(k, 11)); fs(`rgba(255,236,170,${0.9 * (1 - up)})`);
    if (k % 3 === 0) { const m = ctx.getTransform(); LIGHTS.push([m.a * x + m.c * yc + m.e, m.b * x + m.d * yc + m.f, 16 * sc * dpr, [1, 0.8, 0.45], 0.5]); }
  }
  dustAt((x0 + x1) / 2, yBase, (x1 - x0) * 0.5, g, seed);
}
// dust puffs in projected coordinates around (x, y), radius r, strength from g (peaks mid-transition)
function dustAt(x, y, r, g, seed) {
  const a = Math.sin(PI * clamp(g)) * 0.55; if (a <= 0.01) return;
  for (let k = 0; k < 7; k++) {
    const age = (ST.t * 0.8 + hash(k, seed)) % 1, px = x + (hash(k, seed + 1) - 0.5) * r * 2 + age * 8, py = y - age * 12 + (hash(k, seed + 2) - 0.5) * 6, rr = 4 + age * 12;
    const gr = ctx.createRadialGradient(px, py, 0, px, py, rr); gr.addColorStop(0, `rgba(205,195,175,${a * (1 - age)})`); gr.addColorStop(1, 'rgba(205,195,175,0)');
    ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(px, py, rr, 0, 2 * PI); ctx.fill();
  }
}

// ---------------------------------------------------------------- the Great Wall in stone (sweep from the main gate both ways)
function stoneG(a) {
  const s = sv('wallStone', 0); if (s <= 0) return 0; if (s >= 1) return 1;
  const f = Math.abs(normA(a - C3.wall.main)) / PI;   // 0 at the main gate (north), 1 at the south gate
  return clamp((s * 1.1 - f) / 0.1);
}
function drawStoneWallPiece(p, sun) {
  const Rin = WALLR() - 6, { a0, a1, am } = p, hq = p.hq + 4;
  const pi0 = [Math.cos(a0) * Rin, Math.sin(a0) * Rin], pi1 = [Math.cos(a1) * Rin, Math.sin(a1) * Rin];
  const po0 = [Math.cos(a0) * (Rin + 11), Math.sin(a0) * (Rin + 11)], po1 = [Math.cos(a1) * (Rin + 11), Math.sin(a1) * (Rin + 11)];
  if (sun[2] > 0.01) { const L = sun[2] * hq * 0.6; poly([po0, po1, [po1[0] + sun[0] * L, po1[1] + sun[1] * L], [po0[0] + sun[0] * L, po0[1] + sun[1] * L]]); fs('rgba(0,0,0,0.30)'); }
  const mx = Math.cos(am) * Rin, my = Math.sin(am) * Rin, outward = Math.cos(am) * (eye[0] - mx) + Math.sin(am) * (eye[1] - my) > 0;
  const [fa, fb] = outward ? [po0, po1] : [pi0, pi1], nx = outward ? Math.cos(am) : -Math.cos(am), ny = outward ? Math.sin(am) : -Math.sin(am);
  const lit = clamp(nx * -sun[0] + ny * -sun[1], -1, 1), k = 0.80 + 0.16 * lit + p.k, c = STONE.map(v => v * k);
  poly([P(...fa, 0), P(...fb, 0), P(...fb, hq), P(...fa, hq)]); fs(css(c), 'rgba(30,28,25,0.8)', 0.5);
  if (sc > 0.6) {
    for (let i = 1, z = 4.8; z < hq - 1; z += 4.8, i++) line([P(...fa, z), P(...fb, z)], 'rgba(40,38,34,0.5)', 0.45);
    for (let i = 0, z = 0; z < hq - 1; z += 4.8, i++) { const u = (i + p.i) % 2 ? 0.3 : 0.8, q = [lerp(fa[0], fb[0], u), lerp(fa[1], fb[1], u)]; line([P(...q, z + 0.4), P(...q, Math.min(hq, z + 4.8) - 0.4)], 'rgba(40,38,34,0.45)', 0.45); }
    if (hash(p.i, 5) < 0.22) { const q = [lerp(fa[0], fb[0], 0.5), lerp(fa[1], fb[1], 0.5)], m = P(...q, 2 + 3 * hash(p.i, 6)); ell(m[0], m[1], 2.6, 1.4); fs('rgba(70,105,50,0.55)'); }   // moss
  }
  poly([P(...pi0, hq), P(...pi1, hq), P(...po1, hq), P(...po0, hq)]); fs(css(STONE.map(v => v * (k + 0.1))), 'rgba(30,28,25,0.7)', 0.4);
  if (p.i % 2 === 0) {                                                                               // merlons on the outer edge
    const qa = [Math.cos(a0) * (Rin + 6), Math.sin(a0) * (Rin + 6)], qb = [Math.cos(a1) * (Rin + 6), Math.sin(a1) * (Rin + 6)], h2 = hq + 7;
    const [ma, mb] = outward ? [po0, po1] : [qa, qb];
    poly([P(...ma, hq), P(...mb, hq), P(...mb, h2), P(...ma, h2)]); fs(css(c.map(v => v * 0.98)), 'rgba(30,28,25,0.8)', 0.5);
    poly([P(...qa, h2), P(...qb, h2), P(...po1, h2), P(...po0, h2)]); fs(css(STONE.map(v => v * (k + 0.14))), 'rgba(30,28,25,0.7)', 0.4);
  }
}
function drawWallPiece5(p, sun) {
  const g = stoneG(p.am); if (g <= 0) return drawWallPiece(p, sun); if (g >= 1) return drawStoneWallPiece(p, sun);
  const b = P(p.x, p.y, 0), tp = P(p.x, p.y, p.hq + 12);
  wipe(g, b[0] - 7, b[0] + 7, b[1] + 3, tp[1], () => drawWallPiece(p, sun), () => drawStoneWallPiece(p, sun), p.i);
}
// gates and archer towers: same drawings with every colour turned to stone (CSSF hook in css/rgba)
function asStoneHouse(fn) { return asStone(fn); }
function asStone(fn) { const k = CSSF; CSSF = stoneify; try { fn(); } finally { CSSF = k; } }
function stoneWrap(angle, x, y, h, w, fn) {
  if (D19 && wallG19(angle) > 0) { const g9 = wallG19(angle); if (g9 >= 1) return asWall19(fn); const b = P(x, y, 0), tp = P(x, y, h); return wipe(g9, b[0] - w, b[0] + w, b[1] + 6, tp[1], () => asStone(fn), () => asWall19(fn), Math.round(angle * 100)); }
  const g = stoneG(angle); if (g <= 0) return fn(); if (g >= 1) return asStone(fn);
  const b = P(x, y, 0), tp = P(x, y, h);
  wipe(g, b[0] - w, b[0] + w, b[1] + 6, tp[1], fn, () => asStone(fn), Math.round(angle * 100));
}

// ---------------------------------------------------------------- founder's house, forge, kitchen, camp in stone
function upgrade(key, x0, x1, yB, yT, oldFn, newFn, seed) { wipe(sv(key, 0), x0, x1, yB, yT, oldFn, newFn, seed); }
function drawForgeStone(sun, t) {
  const [x0, y0] = D2.forge, W = 26, Dd = 18, H = 28;
  const Q = stoneBuilding(x0, y0, W, Dd, H, sun, { roof: SLATE, rise: 14, face: (a, b, n, Q) => {
    if (n[1] === 1) { poly([Q(-9, Dd, 0), Q(9, Dd, 0), Q(9, Dd, 13), Q(0, Dd, 16), Q(-9, Dd, 13)]); fs(css([1, 0.48, 0.14]), 'rgba(40,20,8,0.9)', 0.8);
      const fl = 0.75 + 0.25 * Math.sin(t * 11); addLight(x0, y0 + Dd + 4, 6, 40 * fl, [1, 0.5, 0.15], 0.85);
      for (const sx of [-18, 18]) { poly([Q(sx - 3, Dd, 9), Q(sx + 3, Dd, 9), Q(sx + 3, Dd, 15), Q(sx - 3, Dd, 15)]); fs(css([0.95, 0.55, 0.2])); } }
  } });
  // tall stone chimney with a crenellated top and sparks
  const cx = 14, cy = -6, cw = 5.5, top = H + 38;
  for (const [a, b, n] of [[[cx - cw, cy + cw], [cx + cw, cy + cw], [0, 1]], [[cx + cw, cy - cw], [cx + cw, cy + cw], [1, 0]], [[cx - cw, cy - cw], [cx - cw, cy + cw], [-1, 0]]])
    if (n[0] * (eye[0] - x0 - cx) + n[1] * (eye[1] - y0 - cy) > 0) stoneFace(a, b, H - 4, top, Q, STONE, 0.8 + 0.15 * (n[0] * -sun[0] + n[1] * -sun[1]), 4);
  poly([Q(cx - cw, cy - cw, top), Q(cx + cw, cy - cw, top), Q(cx + cw, cy + cw, top), Q(cx - cw, cy + cw, top)]); fs(css([0.12, 0.08, 0.06]), css([0.4, 0.4, 0.38]), 1);
  for (let k = 0; k < 9; k++) { const age = (t * 1.1 + k / 9) % 1, q = P(x0 + cx + 6 * Math.sin(k * 3 + t * 4), y0 + cy - age * 14, top + age * 34); ell(q[0], q[1], 1.3); fs(`rgba(255,160,60,${1 - age})`); if (k % 3 === 0) addLight(x0 + cx, y0 + cy, top + age * 34, 10, [1, 0.55, 0.2], 0.6 * (1 - age)); }
  const an = Q(-16, Dd + 13, 4); rrect(an[0] - 5, an[1] - 2.4, 10, 4.8, 1); fs(css([0.22, 0.23, 0.26]), css([0.1, 0.1, 0.1]), 0.6);
  for (let k = 0; k < 4; k++) line([Q(16 + k * 3, Dd + 8, 0), Q(16 + k * 3, Dd + 8, 12)], css([0.75, 0.77, 0.82]), 0.9);   // weapon rack
  line([Q(14, Dd + 8, 9), Q(26, Dd + 8, 9)], css([0.35, 0.22, 0.1]), 1.2);
}
function drawKitchenStone(t, sun) {
  const [x0, y0] = D2.kitchen, W = 32, Dd = 19, H = 25;
  const Q = stoneBuilding(x0, y0, W, Dd, H, sun, { roof: [0.66, 0.30, 0.20], rise: 15, face: (a, b, n, Q) => {
    if (n[1] !== 1) return;
    for (const sx of [-18, 0, 18]) {                                               // three arches, warm inside
      const pts = [Q(sx - 6, Dd, 0), Q(sx + 6, Dd, 0), Q(sx + 6, Dd, 9)]; for (let k = 1; k < 8; k++) { const a2 = k / 8 * PI; pts.push(Q(sx + 6 * Math.cos(a2), Dd, 9 + 5 * Math.sin(a2))); } pts.push(Q(sx - 6, Dd, 9));
      poly(pts); fs(css([0.95, 0.62, 0.30]), 'rgba(40,24,10,0.9)', 0.8); addLight(x0 + sx, y0 + Dd + 2, 6, 22, [1, 0.6, 0.25], 0.6);
    }
  } });
  const cx = -W + 7, cy = -8, cw = 5, top = H + 30;                             // the oven chimney
  for (const [a, b, n] of [[[cx - cw, cy + cw], [cx + cw, cy + cw], [0, 1]], [[cx + cw, cy - cw], [cx + cw, cy + cw], [1, 0]], [[cx - cw, cy - cw], [cx - cw, cy + cw], [-1, 0]]])
    if (n[0] * (eye[0] - x0 - cx) + n[1] * (eye[1] - y0 - cy) > 0) stoneFace(a, b, H - 4, top, Q, STONE, 0.82, 4);
  for (let k = 0; k < 10; k++) {
    const age = (t * 0.35 + k / 10) % 1, q = P(x0 + cx + age * 30 + 3 * Math.sin(age * 6 + k), y0 + cy - age * 20, top + age * 46), r = 3 + age * 15;
    const g = ctx.createRadialGradient(q[0], q[1], 0, q[0], q[1], r); g.addColorStop(0, `rgba(235,235,235,${0.4 * (1 - age) * Math.min(1, age * 5)})`); g.addColorStop(1, 'rgba(235,235,235,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 2 * PI); ctx.fill();
  }
  const p = P(x0 - 14, y0 + 30, 0); ell(p[0], p[1], 9, 7); fs(css([0.12, 0.11, 0.1]), css([0.3, 0.3, 0.3]), 0.8); ell(p[0], p[1] - 0.5, 7, 5); fs(css([0.55, 0.42, 0.18]));
  addLight(x0 - 14, y0 + 30, 2, 18, [1, 0.5, 0.15], 0.6);
  for (let k = 0; k < 6; k++) { const age = (t * 0.5 + k / 6) % 1, q = P(x0 - 14 + 5 * Math.sin(age * 5 + k), y0 + 30 - age * 16, age * 34), r = 3 + age * 10;
    const g = ctx.createRadialGradient(q[0], q[1], 0, q[0], q[1], r); g.addColorStop(0, `rgba(255,255,255,${0.32 * (1 - age)})`); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 2 * PI); ctx.fill(); }
  for (let k = 0; k < 2; k++) { const b = P(x0 + 16 + k * 10, y0 + Dd + 8, 0); rrect(b[0] - 3.5, b[1] - 9, 7, 9, 2); fs(css([0.48, 0.30, 0.15]), css([0.2, 0.12, 0.05]), 0.6); }   // barrels
}
function drawCampStone(sun, t) {
  const [cx, cy, w, h] = D2.camp, Hw = 10, Q = (x, y, z) => P(cx + x, cy + y, z), W = w / 2, Hh = h / 2;
  // stone barracks along the north side (drawn first: it is behind)
  stoneBuilding(cx, cy - Hh + 16, 44, 9, 15, sun, { roof: SLATE, rise: 11, face: (a, b, n, Q2) => { if (n[1] === 1) for (let k = -3; k <= 3; k++) { poly([Q2(k * 12 - 2, 9, 6), Q2(k * 12 + 2, 9, 6), Q2(k * 12 + 2, 9, 11), Q2(k * 12 - 2, 9, 11)]); fs(ST.night > 0.3 ? css([1, 0.68, 0.3]) : css([0.12, 0.1, 0.1])); } } });
  for (let k = 0; k < 6; k++) {                                                     // training dummies (kept)
    const dx = -W + 20 + (k % 3) * 22, dy = -4 + Math.floor(k / 3) * 26;
    line([Q(dx, dy, 0), Q(dx, dy, 12)], css([0.45, 0.32, 0.18]), 1.4); const p = Q(dx, dy, 11); ell(p[0], p[1], 3.4, 4.2); fs(css([0.86, 0.74, 0.38]), css([0.5, 0.4, 0.15]), 0.5);
    line([Q(dx - 5, dy, 9), Q(dx + 5, dy, 9)], css([0.45, 0.32, 0.18]), 1.2);
  }
  for (let k = 0; k < 3; k++) { const p = Q(30 + k * 16, 24, 6); line([Q(30 + k * 16, 24, 0), p], css([0.4, 0.28, 0.15]), 1.2); ell(p[0], p[1], 5); fs(css([0.9, 0.9, 0.85]), css([0.6, 0.1, 0.1]), 1.6); ell(p[0], p[1], 2); fs(css([0.75, 0.12, 0.12])); }
  // low crenellated stone wall around the yard, a gap for the gate on the south side
  const segs = [[[-W, -Hh], [W, -Hh], [0, -1]], [[W, -Hh], [W, Hh], [1, 0]], [[-W, Hh], [-W, -Hh], [-1, 0]], [[-W, Hh], [-10, Hh], [0, 1]], [[10, Hh], [W, Hh], [0, 1]]];
  for (const [a, b, n] of segs) {
    const vis = n[0] * (eye[0] - cx - (a[0] + b[0]) / 2) + n[1] * (eye[1] - cy - (a[1] + b[1]) / 2) > 0, lit = 0.80 + 0.16 * (n[0] * -sun[0] + n[1] * -sun[1]);
    const ia = [a[0] - n[0] * 4, a[1] - n[1] * 4], ib = [b[0] - n[0] * 4, b[1] - n[1] * 4];
    if (vis) stoneFace(a, b, 0, Hw, Q, STONE, lit, 3.4); else stoneFace(ia, ib, 0, Hw, Q, STONE, 0.7, 3.4);
    poly([Q(...a, Hw), Q(...b, Hw), Q(...ib, Hw), Q(...ia, Hw)]); fs(css(STONE.map(v => v * 0.98)), 'rgba(30,28,25,0.6)', 0.4);
    const L = Math.hypot(b[0] - a[0], b[1] - a[1]);
    for (let s = 2; s < L - 3; s += 8) { const u0 = s / L, u1 = (s + 4) / L, m0 = [lerp(a[0], b[0], u0), lerp(a[1], b[1], u0)], m1 = [lerp(a[0], b[0], u1), lerp(a[1], b[1], u1)];
      poly([Q(...m0, Hw), Q(...m1, Hw), Q(...m1, Hw + 4), Q(...m0, Hw + 4)]); fs(css(STONE.map(v => v * lit))); }
  }
  for (const [dx, dy] of [[-W, -Hh], [W, -Hh], [W, Hh], [-W, Hh], [-10, Hh], [10, Hh]]) {     // corner turrets and gate posts
    const big = Math.abs(dx) === W, r = big ? 7 : 4.5, H = big ? 24 : 16, n = 10, pts = [];
    for (let k = 0; k < n; k++) pts.push([dx + r * Math.cos(2 * PI * k / n), dy + r * Math.sin(2 * PI * k / n)]);
    for (let k = 0; k < n; k++) { const a = pts[k], b = pts[(k + 1) % n], nx = Math.cos(2 * PI * (k + 0.5) / n), ny = Math.sin(2 * PI * (k + 0.5) / n);
      if (nx * (eye[0] - cx - dx) + ny * (eye[1] - cy - dy) <= 0) continue; poly([Q(...a, 0), Q(...b, 0), Q(...b, H), Q(...a, H)]); fs(css(STONE.map(v => v * (0.72 + 0.2 * (nx * -sun[0] + ny * -sun[1])))), 'rgba(30,28,25,0.6)', 0.4); }
    poly(pts.map(p => Q(...p, H))); fs(css(STONE.map(v => v * 1.02)), 'rgba(30,28,25,0.7)', 0.5);
    if (big) { const f0 = Q(dx, dy, H), f1 = Q(dx, dy, H + 18), wv = 2 * Math.sin(t * 4 + dx); line([f0, f1], css([0.3, 0.22, 0.14]), 1.1); poly([f1, Q(dx + 12, dy + wv * 0.3, H + 17), Q(dx + 12, dy + wv * 0.3, H + 10), Q(dx, dy, H + 10)]); fs(css(BORDEAUX), css([0.15, 0.02, 0.04]), 0.5); addLight(cx + dx, cy + dy, H + 4, 24, [1, 0.6, 0.25], 0.7); }
  }
}

// ---------------------------------------------------------------- the bars
function patron(x, y, t, seed, o = {}) {
  const col = o.color || OUTFITS[Math.floor(hash(seed, 3) * 6)], sit = o.sit ? 3 : 0, bob = Math.sin(t * 2.2 + seed) * 0.35;
  ell(x + 1, y + 1, 3.6, 2.4); fs('rgba(0,0,0,0.30)');
  if (!o.sit) for (const sd of [-1, 1]) line([P(x + sd * 1.3, y, 0), P(x + sd * 1.2, y, 5)], css([0.22, 0.16, 0.12]), 1.8);
  const tb = P(x, y, 5 - sit), tt = P(x, y, 10.5 - sit + bob * 0.3);
  line([tb, tt], css(col.map(v => v * 0.4)), 5.8); line([tb, tt], css(col), 4.8);
  if (o.apron) line([P(x, y + 0.6, 5 - sit), P(x, y + 0.6, 9.5 - sit)], css([0.94, 0.92, 0.86]), 3.2);
  const hp = P(x, y, 13 - sit + bob * 0.3);
  // the mug: on the table, lifted for a sip, all lifted together at a cheers
  const ch = (ST.cheers || []).reduce((m, c0) => Math.max(m, t >= c0 && t < c0 + 1.4 ? Math.sin(PI * clamp((t - c0) / 1.4)) : 0), 0);
  const sip = Math.max(0, Math.sin(t * 0.7 + seed * 2.3) - 0.82) / 0.18, lift = Math.max(ch, sip * 0.7);
  if (o.mug !== false) {
    const hx = x + (o.mx ?? 3.4), hy = y + (o.my ?? 0), mz = 8 - sit + lift * 7 + (ch > 0 ? Math.sin(t * 18 + seed) * 0.5 * ch : 0);
    const m = P(hx, hy, mz); line([P(x + 1.5, y, 9 - sit), m], css([0.88, 0.68, 0.52]), 1.3);
    rrect(m[0] - 1.6, m[1] - 2.6, 3.2, 3.8, 0.6); fs(css([0.98, 0.72, 0.18]), css([0.35, 0.22, 0.08]), 0.45);
    ell(m[0], m[1] - 2.7, 1.8, 0.9); fs('rgba(255,252,240,1)');
    if (ch > 0.85 && (hash(seed, 9) < 0.5)) { ell(m[0] + 1.5, m[1] - 4, 0.7); fs('rgba(255,255,255,0.9)'); }
  }
  ell(hp[0], hp[1], 2.4); fs(css([0.9, 0.7, 0.54]), css([0.3, 0.18, 0.1]), 0.5);
  if (o.hat === 'bartender') { ell(hp[0], hp[1] - 1.3, 2.6, 1.6); fs(css([0.18, 0.12, 0.08])); line([[hp[0] - 1.5, hp[1] + 0.8], [hp[0] + 1.5, hp[1] + 0.8]], css([0.25, 0.15, 0.08]), 0.9); }
  else ell(hp[0], hp[1] - 1.0, 2.4, 1.6), fs(css([[0.34, 0.2, 0.1], [0.12, 0.1, 0.08], [0.75, 0.58, 0.3], [0.5, 0.25, 0.1]][Math.floor(hash(seed, 4) * 4)]));
}
function barLayout(b) {
  if (b._lay) return b._lay;
  const tables = b.id === 'west' ? [[-36, 6], [-22, 25], [18, 6], [38, 25], [40, -10]] : [[-38, -8], [-38, 22], [-14, 8], [24, 24], [36, 2]];
  const seats = []; tables.forEach(([tx, ty], i) => { for (let k = 0; k < 4; k++) { const a = PI / 4 + k * PI / 2 + i; seats.push([tx + Math.cos(a) * 9, ty + Math.sin(a) * 7, tx, ty, i * 4 + k]); } });
  const bar = b.id === 'west' ? [-50, 12] : [-12, 50];     // counter x range (along the back), y = -16
  return (b._lay = { tables, seats, bar });
}
function drawBar(b, t, sun) {
  const g = sv('bar_' + b.id, 1), cut = sv('cut_' + b.id, 0); if (g <= 0) return;
  const W = b.w / 2, Dd = b.d / 2, He = b.h, Q = (x, y, z) => P(b.x + x, b.y + y, z), L = barLayout(b), lit = ST.night > 0.2 || (ST.windows ?? 0) > 0.5;
  const gf = clamp(g / 0.2), gw = clamp((g - 0.18) / 0.47), gr = clamp((g - 0.62) / 0.26), gs = clamp((g - 0.88) / 0.12);
  const wallH = He * ease(gw), cutH = lerp(wallH, 7, ease(cut)), backH = wallH;
  if (sun[2] > 0.01 && gw > 0) { const Ls = sun[2] * (wallH + 20 * gr) * 0.8; poly([[b.x - W, b.y + Dd], [b.x + W, b.y + Dd], [b.x + W + sun[0] * Ls, b.y + Dd + sun[1] * Ls], [b.x + W + sun[0] * Ls, b.y - Dd + sun[1] * Ls], [b.x - W + sun[0] * Ls, b.y - Dd + sun[1] * Ls]]); fs('rgba(0,0,0,0.30)'); }
  // foundation stones + plank floor
  ctx.save(); ctx.globalAlpha = gf;
  poly([Q(-W - 2, -Dd - 2, 0), Q(W + 2, -Dd - 2, 0), Q(W + 2, Dd + 2, 0), Q(-W - 2, Dd + 2, 0)]); fs(css([0.50, 0.49, 0.46]), 'rgba(30,28,25,0.8)', 0.8);
  poly([Q(-W + 2, -Dd + 2, 1), Q(W - 2, -Dd + 2, 1), Q(W - 2, Dd - 2, 1), Q(-W + 2, Dd - 2, 1)]); fs(css([0.55, 0.37, 0.21]));
  if (sc > 0.8) for (let x = -W + 6; x < W - 2; x += 5) line([Q(x, -Dd + 2, 1), Q(x, Dd - 2, 1)], 'rgba(60,36,18,0.55)', 0.5);
  ctx.restore();
  const plaster = [0.88, 0.82, 0.68], beam = [0.36, 0.22, 0.12];
  // the back wall (inner face, seen in the cutaway) with shelves and bottles
  if (cut > 0.02 && gw > 0) {
    poly([Q(-W, -Dd, 0), Q(W, -Dd, 0), Q(W, -Dd, backH), Q(-W, -Dd, backH)]); fs(css(plaster.map(v => v * 0.78)), css(beam), 0.8);
    for (let x = -W; x <= W; x += 20) line([Q(x, -Dd + 0.3, 0), Q(x, -Dd + 0.3, backH)], css(beam), 1.6);
    for (const z of [14, 21]) { line([Q(L.bar[0], -Dd + 1, z), Q(L.bar[1], -Dd + 1, z)], css([0.42, 0.26, 0.13]), 1.6);
      for (let x = L.bar[0] + 2; x < L.bar[1] - 1; x += 3.2) { const q = Q(x, -Dd + 1.2, z + 0.3), hc = [[0.25, 0.55, 0.30], [0.55, 0.20, 0.18], [0.80, 0.62, 0.20], [0.30, 0.35, 0.60]][Math.floor(hash(x, z) * 4)]; rrect(q[0] - 0.9, q[1] - 4.2, 1.8, 4.2, 0.6); fs(css(hc)); } }
    // inner faces of the side walls (knee height in the cutaway)
    for (const sx of [-1, 1]) { poly([Q(sx * W, -Dd, 0), Q(sx * W, Dd, 0), Q(sx * W, Dd, cutH), Q(sx * W, -Dd, backH)]); fs(css(plaster.map(v => v * 0.7)), css(beam), 0.8); }
    // fireplace on the east wall
    const fx = b.id === 'west' ? W - 1 : -W + 1, fy = -2, sd = b.id === 'west' ? -1 : 1;
    poly([Q(fx, fy - 9, 0), Q(fx, fy + 9, 0), Q(fx + sd * 6, fy + 9, 0), Q(fx + sd * 6, fy - 9, 0)]); fs(css([0.45, 0.44, 0.42]), 'rgba(30,28,25,0.8)', 0.6);
    const fl = 1 + 0.2 * Math.sin(t * 13) + 0.1 * Math.sin(t * 23), fp = Q(fx + sd * 3, fy, 3);
    for (const [rr, c] of [[4.5, [1, 0.35, 0.05]], [3, [1, 0.65, 0.15]], [1.6, [1, 0.95, 0.6]]]) { ell(fp[0], fp[1] - 1, rr * 0.8 * fl, rr * fl); fs(rgba(c, 0.95)); }
    addLight(b.x + fx + sd * 3, b.y + fy, 4, 46 * fl, [1, 0.5, 0.18], 0.9);
    // interior, sorted from the back
    const items = [];
    items.push([-16, 'counter']);
    const bt = b.id === 'west' ? -20 : 18, bx = bt + 14 * Math.sin(t * 0.6 + (b.id === 'west' ? 0 : 2));
    items.push([-24, 'bartender', bx]);
    items.push([-28, 'barrels']);
    for (let k = 0; k < 4; k++) { const x = lerp(L.bar[0] + 6, L.bar[1] - 6, (k + 0.5) / 4); items.push([-9, 'stand', x, k]); }
    L.tables.forEach(([tx, ty], i) => items.push([ty, 'table', tx, i]));
    L.seats.forEach(([sx, sy, tx, ty, i]) => items.push([sy, 'seat', sx, i, tx - sx, ty - sy]));
    items.sort((a, c) => a[0] - c[0]);
    for (const it of items) {
      const [y, kind] = it;
      if (kind === 'counter') {
        const [c0, c1] = L.bar; poly([Q(c0, -16, 0), Q(c1, -16, 0), Q(c1, -16, 10), Q(c0, -16, 10)]); fs(css([0.42, 0.25, 0.12]), css([0.18, 0.1, 0.05]), 0.8);
        poly([Q(c0 - 1, -21, 10), Q(c1 + 1, -21, 10), Q(c1 + 1, -14, 10), Q(c0 - 1, -14, 10)]); fs(css([0.62, 0.42, 0.22]), css([0.25, 0.15, 0.07]), 0.6);
        for (let x = c0 + 6; x < c1; x += 12) { const q = Q(x, -17, 10); rrect(q[0] - 1.6, q[1] - 2.8, 3.2, 3.6, 0.6); fs(css([0.98, 0.72, 0.18]), css([0.35, 0.22, 0.08]), 0.4); ell(q[0], q[1] - 2.9, 1.8, 0.9); fs('#fffcf0'); }
        for (const x of [c0 + 3, c1 - 3]) { const q = Q(x, -18, 11); ell(q[0], q[1], 2.4, 1.6); fs(css([1, 0.85, 0.5])); addLight(b.x + x, b.y - 18, 12, 26, [1, 0.72, 0.35], 0.75); }   // candles
      } else if (kind === 'bartender') {
        patron(b.x + it[2], b.y + y, t, 77 + (b.id === 'west' ? 0 : 5), { color: [0.20, 0.20, 0.22], apron: true, hat: 'bartender', mx: 0, my: 3 });
        // the tap: foam pouring every few seconds
        const pour = Math.max(0, Math.sin(t * 1.3) - 0.3); if (pour > 0) { const p0 = Q(it[2] + 3, -20, 13), p1 = Q(it[2] + 3, -20, 9); line([p0, p1], `rgba(255,200,80,${pour})`, 1); }
      } else if (kind === 'barrels') {
        const bx0 = b.id === 'west' ? 30 : -46;
        for (let k = 0; k < 3; k++) { const q = Q(bx0 + k * 8, -30, 0); rrect(q[0] - 3.6, q[1] - 10, 7.2, 10, 2.4); fs(css([0.50, 0.31, 0.15]), css([0.2, 0.12, 0.05]), 0.6); line([[q[0] - 3.6, q[1] - 3], [q[0] + 3.6, q[1] - 3]], css([0.3, 0.3, 0.32]), 0.8); line([[q[0] - 3.6, q[1] - 7], [q[0] + 3.6, q[1] - 7]], css([0.3, 0.3, 0.32]), 0.8); }
        const q = Q(bx0 + 4, -30, 10); rrect(q[0] - 3.6, q[1] - 9, 7.2, 9, 2.4); fs(css([0.55, 0.35, 0.17]), css([0.2, 0.12, 0.05]), 0.6);
      } else if (kind === 'stand') patron(b.x + it[2], b.y + y, t, 200 + it[3] * 13 + (b.id === 'west' ? 0 : 50), { mx: 0, my: -3 });
      else if (kind === 'table') {
        const [, , tx, i] = it, top = Q(tx, y, 6);
        line([Q(tx, y, 0), top], css([0.3, 0.18, 0.08]), 2); ell(top[0], top[1], 7.4, 5.6); fs(css([0.58, 0.38, 0.20]), css([0.25, 0.14, 0.06]), 0.7);
        const cnd = Q(tx, y, 7); ell(cnd[0], cnd[1] - 1.2, 0.9, 1.6); fs('rgba(255,210,120,1)'); addLight(b.x + tx, b.y + y, 8, 16, [1, 0.7, 0.32], 0.55);
      } else if (kind === 'seat') { const [, , sx, i, dx, dy] = it, d = Math.hypot(dx, dy) || 1; patron(b.x + sx, b.y + y, t, 400 + i + (b.id === 'west' ? 0 : 99), { sit: true, mx: dx / d * 4, my: dy / d * 3 }); }
    }
  }
  // outer faces: front (south) and the visible side, timber frame on plaster, windows, the door
  const outer = (a, c, n, top0, top1) => {
    const kf = 0.82 + 0.15 * (n[0] * -sun[0] + n[1] * -sun[1]);
    poly([Q(...a, 0), Q(...c, 0), Q(...c, top1), Q(...a, top0)]); fs(css(plaster.map(v => v * kf)), css(beam), 0.9);
    const stoneTop = Math.min(5, top0); poly([Q(...a, 0), Q(...c, 0), Q(...c, stoneTop), Q(...a, stoneTop)]); fs(css(STONE.map(v => v * kf * 0.9)), 'rgba(30,28,25,0.8)', 0.5);
    const Ln = Math.hypot(c[0] - a[0], c[1] - a[1]);
    for (let s = 0; s <= Ln + 0.1; s += 14) { const u = s / Ln, q = [lerp(a[0], c[0], u), lerp(a[1], c[1], u)]; line([Q(...q, stoneTop), Q(...q, lerp(top0, top1, u))], css(beam), 1.7); }
    if (Math.min(top0, top1) > 16) line([Q(...a, 16), Q(...c, 16)], css(beam), 1.5);
    line([Q(...a, Math.min(top0, top1)), Q(...c, Math.min(top0, top1))], css(beam), 1.8);
    return kf;
  };
  if (gw > 0) {
    for (const sx of [-1, 1]) if (sx * (eye[0] - b.x - sx * W) > 0) {
      outer([sx * W, -Dd], [sx * W, Dd], [sx, 0], cut > 0.02 ? backH : wallH, cutH);
      if (cutH > 20) for (const yy of [-14, 12]) { poly([Q(sx * W, yy - 4, 8), Q(sx * W, yy + 4, 8), Q(sx * W, yy + 4, 14), Q(sx * W, yy - 4, 14)]); fs(lit ? css([1, 0.70, 0.32]) : css([0.10, 0.09, 0.10]), css(beam), 0.8); }
    }
    outer([-W, Dd], [W, Dd], [0, 1], cutH, cutH);
    if (cutH > 14) for (const wx of [-42, -24, 24, 42]) {
      poly([Q(wx - 5, Dd, 8), Q(wx + 5, Dd, 8), Q(wx + 5, Dd, 15), Q(wx - 5, Dd, 15)]); fs(lit ? css([1, 0.70, 0.32]) : css([0.10, 0.09, 0.10]), css(beam), 0.9);
      line([Q(wx, Dd + 0.3, 8), Q(wx, Dd + 0.3, 15)], css(beam), 0.7); if (lit) addLight(b.x + wx, b.y + Dd + 3, 11, 20, [1, 0.62, 0.25], 0.65);
      const fb = Q(wx, Dd + 1.5, 7); rrect(fb[0] - 6, fb[1] - 1.5, 12, 3, 1); fs(css([0.45, 0.28, 0.14])); for (let k = -2; k <= 2; k++) { ell(fb[0] + k * 2.4, fb[1] - 2, 1.2); fs(css([[0.9, 0.3, 0.3], [0.95, 0.8, 0.3], [0.9, 0.5, 0.75]][(k + 3) % 3])); }   // flower boxes
    }
    const dh = Math.min(cutH, 20); poly([Q(-7, Dd, 0), Q(7, Dd, 0), Q(7, Dd, dh), Q(-7, Dd, dh)]); fs(lit ? css([0.98, 0.66, 0.28]) : css([0.36, 0.21, 0.11]), css(beam), 1);
    if (lit) addLight(b.x, b.y + Dd + 6, 4, 30, [1, 0.6, 0.25], 0.8);
    // scaffolding while it goes up
    if (g < 0.9) { ctx.save(); ctx.globalAlpha = clamp((0.9 - g) / 0.1); for (const [x, y] of [[-W - 5, Dd + 4], [-W / 3, Dd + 4], [W / 3, Dd + 4], [W + 5, Dd + 4]]) line([Q(x, y, 0), Q(x, y, He + 10)], css([0.78, 0.62, 0.38]), 1.4);
      for (const hh of [He * 0.4, He * 0.85]) line([Q(-W - 5, Dd + 4, hh), Q(W + 5, Dd + 4, hh)], css([0.78, 0.62, 0.38]), 1.2); ctx.restore(); }
  }
  // the roof: drops in while building, lifts away in the cutaway
  if (gr > 0 && cut < 0.999) {
    const dz = 60 * (1 - ease(gr)) + 90 * ease(cut), e = 6, Hr = He + 24, R = b.roof;
    ctx.save(); ctx.globalAlpha = Math.min(ease(gr) * 1.2, 1) * (1 - ease(cut));
    const m0 = Q(-W - e, 0, Hr + dz), m1 = Q(W + e, 0, Hr + dz), b0 = Q(-W - e, -Dd - e, He - 2 + dz), b1 = Q(W + e, -Dd - e, He - 2 + dz), f0 = Q(-W - e, Dd + e, He - 2 + dz), f1 = Q(W + e, Dd + e, He - 2 + dz);
    for (const sx of [-1, 1]) if (sx * (eye[0] - b.x - sx * W) > 0) { poly([Q(sx * W, -Dd, He + dz), Q(sx * W, Dd, He + dz), Q(sx * W, 0, Hr + dz)]); fs(css(plaster.map(v => v * 0.8)), css(beam), 0.9); line([Q(sx * W, 0, He + dz), Q(sx * W, 0, Hr + dz)], css(beam), 1.4); }
    poly([b0, b1, m1, m0]); fs(css(R.map(v => v * 0.6)), 'rgba(30,14,10,0.9)', 0.8);
    poly([m0, m1, f1, f0]); fs(css(R), 'rgba(30,14,10,0.9)', 0.8);
    for (let k = 1; k < 10; k++) { const u = k / 10; line([lerpP(m0, f0, u), lerpP(m1, f1, u)], 'rgba(40,16,10,0.45)', 0.6); }
    if (sc > 1) for (let k = 0; k < 10; k++) for (let j = 0; j < 22; j++) { const u = (k + 0.5) / 10, v = (j + (k % 2) * 0.5) / 22; if (v > 1) continue; const p0 = lerpP(lerpP(m0, f0, u), lerpP(m1, f1, u), v); line([[p0[0], p0[1] - 1.2], [p0[0], p0[1] + 1.2]], 'rgba(40,16,10,0.25)', 0.4); }
    line([m0, m1], css(R.map(v => v * 0.45)), 2.4);
    // chimney with smoke
    const cx = W - 22, cy = -10, top = Hr + 8 + dz, cq = (x, y, z) => Q(cx + x, cy + y, z);
    poly([cq(-4, 4, Hr - 8 + dz), cq(4, 4, Hr - 8 + dz), cq(4, 4, top), cq(-4, 4, top)]); fs(css(STONE.map(v => v * 0.85)), 'rgba(30,28,25,0.8)', 0.6);
    poly([cq(-4, -4, top), cq(4, -4, top), cq(4, 4, top), cq(-4, 4, top)]); fs(css([0.1, 0.08, 0.07]), css(STONE), 0.8);
    ctx.restore();
    if (gr >= 1 && cut < 0.05) for (let k = 0; k < 10; k++) {
      const age = (t * 0.3 + k / 10 + (b.id === 'west' ? 0 : 0.5)) % 1, q = P(b.x + cx + age * 40 + 4 * Math.sin(age * 6 + k), b.y + cy - age * 24, Hr + 8 + age * 50), r = 3 + age * 16;
      const gg = ctx.createRadialGradient(q[0], q[1], 0, q[0], q[1], r); gg.addColorStop(0, `rgba(230,230,230,${0.38 * (1 - age) * Math.min(1, age * 5)})`); gg.addColorStop(1, 'rgba(230,230,230,0)'); ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 2 * PI); ctx.fill();
    }
  }
  // porch: lanterns by the door, barrels, the hanging sign with a mug, a small beer garden with string lights
  if (gs > 0) {
    const k = backE(gs);
    for (const sx of [-12, 12]) { const q = Q(sx, Dd + 2, 17 * k); ell(q[0], q[1], 1.8 * k, 2.4 * k); fs(css([1, 0.84, 0.45]), css([0.2, 0.15, 0.1]), 0.5); addLight(b.x + sx, b.y + Dd + 2, 17, 26, [1, 0.68, 0.3], 0.85); }
    for (const [x, y] of [[-W + 8, Dd + 9], [-W + 15, Dd + 10]]) { const q = Q(x, y, 0); rrect(q[0] - 3.6 * k, q[1] - 9 * k, 7.2 * k, 9 * k, 2.4); fs(css([0.50, 0.31, 0.15]), css([0.2, 0.12, 0.05]), 0.6); }
    const sx = b.sign === 'left' ? -W + 26 : W - 26, py = Dd + 12, ph = 30, sw = 0.25 * Math.sin(t * 1.6);
    line([Q(sx, py, 0), Q(sx, py, ph * k)], css([0.32, 0.2, 0.1]), 1.8); line([Q(sx, py, ph * k), Q(sx + 14, py, ph * k)], css([0.32, 0.2, 0.1]), 1.4);
    const hx = sx + 9, top = ph * k - 2, bw = 7 * k, bh = 10 * k, sx2 = Math.sin(sw) * 3;
    const s0 = Q(hx - bw, py, top), s1 = Q(hx + bw, py, top), s2 = Q(hx + bw + sx2, py, top - bh), s3 = Q(hx - bw + sx2, py, top - bh);
    line([Q(hx - bw * 0.7, py, ph * k), s0], css([0.2, 0.2, 0.2]), 0.5); line([Q(hx + bw * 0.7, py, ph * k), s1], css([0.2, 0.2, 0.2]), 0.5);
    poly([s0, s1, s2, s3]); fs(css([0.40, 0.24, 0.12]), css([0.9, 0.75, 0.35]), 1);
    const mc = [(s0[0] + s2[0]) / 2, (s0[1] + s2[1]) / 2];
    rrect(mc[0] - 3.2 * k, mc[1] - 3 * k, 5 * k, 6.4 * k, 0.8); fs(css([1, 0.78, 0.2])); ell(mc[0] - 0.7 * k, mc[1] - 3.4 * k, 3 * k, 1.5 * k); fs('#fffcf0');
    ctx.beginPath(); ctx.arc(mc[0] + 2.6 * k, mc[1], 2 * k, -1.2, 1.2); ctx.strokeStyle = css([1, 0.78, 0.2]); ctx.lineWidth = 1.1; ctx.stroke();
    const gx = b.sign === 'left' ? 22 : -46;                                         // beer garden
    for (const [px2, py2] of [[gx, Dd + 14], [gx + 28, Dd + 14], [gx, Dd + 38], [gx + 28, Dd + 38]]) line([Q(px2, py2, 0), Q(px2, py2, 18 * k)], css([0.32, 0.2, 0.1]), 1.1);
    for (const [pa, pb2] of [[[gx, Dd + 14], [gx + 28, Dd + 14]], [[gx, Dd + 38], [gx + 28, Dd + 38]], [[gx, Dd + 14], [gx, Dd + 38]], [[gx + 28, Dd + 14], [gx + 28, Dd + 38]]]) {
      const pts = []; for (let s = 0; s <= 8; s++) { const u = s / 8; pts.push(Q(lerp(pa[0], pb2[0], u), lerp(pa[1], pb2[1], u), 18 * k - 3 * Math.sin(PI * u))); }
      line(pts, 'rgba(40,30,20,0.8)', 0.4); for (let s = 1; s < 8; s += 1) { ell(pts[s][0], pts[s][1] + 0.6, 0.9); fs(['#ffd56b', '#ff8a5c', '#9fe0ff'][s % 3]); if (s % 2) { const wx = lerp(pa[0], pb2[0], s / 8), wy = lerp(pa[1], pb2[1], s / 8); addLight(b.x + wx, b.y + wy, 15, 9, [1, 0.8, 0.45], 0.7); } }
    }
    for (const [tx, ty] of [[gx + 8, Dd + 22], [gx + 20, Dd + 31]]) { const tp = Q(tx, ty, 6); line([Q(tx, ty, 0), tp], css([0.3, 0.18, 0.08]), 1.5); rrect(tp[0] - 7, tp[1] - 2.5, 14, 5, 1.5); fs(css([0.58, 0.38, 0.20]), css([0.25, 0.14, 0.06]), 0.6);
      for (const sd of [-1, 1]) patron(b.x + tx, b.y + ty + sd * 6, t, 600 + tx * 3 + sd + (b.id === 'west' ? 0 : 41), { sit: true, mx: 0, my: -sd * 3 }); }
  }
}

// ---------------------------------------------------------------- ground of Day 5: bar yards, paths, the clue
function drawGround5(t, box) {
  if (!D5) return;
  for (const b of D5.bars) {
    if (!inBox(b.x, b.y, box, 160) || sv('bar_' + b.id, 1) <= 0) continue;
    const g = clamp(sv('bar_' + b.id, 1) / 0.2);
    ctx.save(); ctx.globalAlpha = g;
    rrect(b.x - b.w / 2 - 14, b.y - b.d / 2 - 12, b.w + 28, b.d + 64, 12); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
    rrect(b.x - b.w / 2 - 14, b.y - b.d / 2 - 12, b.w + 28, b.d + 64, 12); fs(null, 'rgba(77,56,33,0.7)', 1.2);
    ctx.restore();
  }
  const [px, py] = D5.clue.print2;
  if (inBox(px, py, box, 80)) {
    ell(px, py, 36, 28, -0.3); fs(css([0.40, 0.29, 0.17])); ell(px, py, 28, 21, -0.3); fs(css([0.34, 0.24, 0.14]));
    ctx.save(); ctx.translate(px, py); ctx.rotate(0.35); ell(0, 6, 7, 6); fs(css([0.14, 0.09, 0.05]));
    for (const a of [-0.55, 0, 0.55]) line([[0, 4], [Math.sin(a) * 16, 4 - Math.cos(a) * 17]], css([0.14, 0.09, 0.05]), 5.5);
    ctx.restore();
  }
}

// ---------------------------------------------------------------- life: dust bursts, sparkles, birds, cloud shadows
function fxDraw5(e, t) {
  if (e.type === 'dust') { const p = P(e.x0, e.y0, 0); dustAt(p[0], p[1], e.r || 30, Math.min(1, e.u * 2) * (1 - e.u) * 2, e.seed || 1); return true; }
  if (e.type === 'sparkle') { for (let k = 0; k < (e.n || 14); k++) { const a = hash(k, 3) * 2 * PI, r = (e.r || 30) * e.u * (0.4 + 0.6 * hash(k, 4)), p = P(e.x0 + Math.cos(a) * r, e.y0 + Math.sin(a) * r * 0.7, (e.h || 20) + 20 * e.u * hash(k, 5)); ell(p[0], p[1], 1.4 * (1 - e.u) + 0.3); fs(`rgba(255,235,160,${1 - e.u})`); addLight(e.x0, e.y0, e.h || 20, 30 * (1 - e.u), [1, 0.85, 0.5], 0.3); } return true; }
  if (e.type === 'birds') {
    for (let k = 0; k < (e.n || 7); k++) {
      const x = lerp(e.x0, e.x1, e.u) + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 14, y = lerp(e.y0, e.y1, e.u) + Math.ceil(k / 2) * 12, h = e.h || 160, p = P(x, y, h), fl = Math.sin(t * 9 + k * 1.3) * 3, s = (e.s || 1);
      line([[p[0] - 5 * s, p[1] - fl * s], [p[0], p[1]], [p[0] + 5 * s, p[1] - fl * s]], 'rgba(20,18,16,0.85)', 1.1 * s);
      ell(x + 40, y + 60, 3 * s, 1.6 * s); fs('rgba(0,0,0,0.12)');
    }
    return true;
  }
  return false;
}
function drawCloudShadows(t, box) {
  const a = ST.clouds || 0; if (a <= 0) return;
  const S0 = 1400;
  for (let gx = Math.floor((box[0] - 900) / S0); gx <= Math.ceil((box[1] + 900) / S0); gx++) for (let gy = Math.floor((box[2] - 900) / S0); gy <= Math.ceil((box[3] + 900) / S0); gy++) {
    const x = gx * S0 + hash(gx, gy) * S0 + t * 22, y = gy * S0 + hash(gy, gx + 7) * S0 + t * 9, r = 300 + 300 * hash(gx + gy, 3);
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(10,14,24,${0.22 * a})`); g.addColorStop(0.6, `rgba(10,14,24,${0.12 * a})`); g.addColorStop(1, 'rgba(10,14,24,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x, y, r * 1.4, r, 0.3, 0, 2 * PI); ctx.fill();
  }
}
// the two fronts of the stone sweep: a glow and sparks where the wall is turning, the stone arc outlined when seen from far
function drawWallFronts(t) {
  const s = sv('wallStone', 0); if (s <= 0 || s >= 1) return;
  const R = WALLR(), m = C3.wall.main, f = clamp(s * 1.1 - 0.05);
  if (sc < 0.7) {
    for (const sd of [-1, 1]) { ctx.beginPath(); const a0 = m, a1 = m + sd * f * PI; ctx.arc(0, 0, R, Math.min(a0, a1), Math.max(a0, a1)); ctx.strokeStyle = 'rgba(235,230,218,0.55)'; ctx.lineWidth = 3 / sc; ctx.stroke(); }
  }
  for (const sd of [-1, 1]) {
    const a = m + sd * f * PI, x = Math.cos(a) * R, y = Math.sin(a) * R;
    addLight(x, y, 40, sc < 0.7 ? 60 / sc * 0.4 : 120, [1, 0.85, 0.5], 1);
    for (let k = 0; k < 16; k++) { const age = (t * 1.4 + hash(k, 21)) % 1, aa = a + (hash(k, 22) - 0.5) * 0.05, p = P(Math.cos(aa) * R, Math.sin(aa) * R, 20 + age * 70); ell(p[0], p[1], (1.6 + hash(k, 23)) / Math.max(sc, 0.4) * 0.6); fs(`rgba(255,236,170,${1 - age})`); }
  }
}
// ---------------------------------------------------------------- the spy: a hooded shadow climbs the east wall and slips inside (ST.spy = {a, u})
function spyPos(a, u) {
  const R = WALLR(), ca = Math.cos(a), sa = Math.sin(a), at = (r, h) => [ca * r, sa * r, h];
  if (u < 0.2) return [...at(lerp(R + 90, R + 9, ease(u / 0.2)), 0), 'run'];
  if (u < 0.62) return [...at(R + 9, 66 * ((u - 0.2) / 0.42)), 'climb'];
  if (u < 0.72) { const v = (u - 0.62) / 0.1; return [...at(lerp(R + 9, R - 9, v), 66 + 8 * Math.sin(PI * v)), 'over']; }
  if (u < 0.8) { const v = (u - 0.72) / 0.08; return [...at(R - 12, 66 * (1 - v * v)), 'drop']; }
  return [...at(lerp(R - 12, R - 130, ease((u - 0.8) / 0.2)), 0), 'gone'];
}
function drawSpy(sp, t) {
  const [x, y, h, ph] = spyPos(sp.a, sp.u), R = WALLR(), al = ph === 'gone' ? clamp(1 - (sp.u - 0.8) / 0.18) : 1; if (al <= 0) return;
  ctx.save(); ctx.globalAlpha = al;
  if (ph === 'climb' || ph === 'over') {                                       // the rope from the grapple on the merlons
    const top = P(Math.cos(sp.a) * (R + 6), Math.sin(sp.a) * (R + 6), 70), hk = P(Math.cos(sp.a) * (R + 9), Math.sin(sp.a) * (R + 9), Math.max(0, h - 4));
    line([top, hk], 'rgba(150,130,100,0.8)', 0.6); line([P(Math.cos(sp.a) * (R + 9), Math.sin(sp.a) * (R + 9), 0), hk], 'rgba(150,130,100,0.5)', 0.5);
    ell(top[0], top[1], 1.4, 1); fs(css([0.55, 0.55, 0.6]));
  }
  if (h < 2) { ell(x + 1.5, y + 1.5, 4, 2.6); fs('rgba(0,0,0,0.45)'); }
  addLight(x, y, h + 8, 26, [0.55, 0.65, 1], 0.55);                      // a cold glint of moonlight on the cloak
  const SK = 1.7, b0 = P(x, y, h); ctx.save(); ctx.translate(b0[0], b0[1]); ctx.scale(SK, SK); ctx.translate(-b0[0], -b0[1]);
  const b = P(x, y, h), climb = ph === 'climb', bob = ph === 'run' || ph === 'gone' ? Math.abs(Math.sin(t * 12)) * 1.2 : 0;
  const body = [[b[0] - 4.2, b[1]], [b[0] + 4.2, b[1]], [b[0] + 2.4, b[1] - 10 - bob], [b[0] - 2.4, b[1] - 10 - bob]];
  poly(body); fs(css([0.10, 0.11, 0.14]), css([0.32, 0.36, 0.46]), 0.7);                                  // cloak with a cold rim light
  const hd = [b[0], b[1] - 12 - bob]; ell(hd[0], hd[1], 3.2, 3.4); fs(css([0.08, 0.09, 0.12]), css([0.34, 0.38, 0.5]), 0.6);
  ell(hd[0], hd[1] + 0.8, 1.9, 1.6); fs(css([0.01, 0.01, 0.02]));                                           // the face is never seen
  if (climb) { const s = Math.sin(t * 9) * 2; line([[b[0] - 2.5, b[1] - 8], [b[0] - 3.5, b[1] - 15 - s]], css([0.1, 0.11, 0.14]), 1.6); line([[b[0] + 2.5, b[1] - 8], [b[0] + 3.5, b[1] - 15 + s]], css([0.1, 0.11, 0.14]), 1.6); }
  if (sp.eyes && (ph === 'drop' || ph === 'gone')) { for (const sd of [-1, 1]) { ell(hd[0] + sd * 0.8, hd[1] + 0.8, 0.45, 0.3); fs('rgba(255,220,120,0.9)'); } }
  ctx.restore(); ctx.restore();
}
