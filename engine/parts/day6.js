
// =================================================================== Day 6 additions (3 Nov 2026)
// The caravan of the west road and 1,300 houses of the west, the cathedral of @jude_rag (built stone by stone, bells, rose window,
// a golden light that heals), goblins and great trolls who crush the new houses of the west, flaming arrows, lightning, the third footprint,
// and the spy on the cathedral roof. Everything is a pure function of ST.* (episode "set").
let D6 = null;
const CREAM = [0.82, 0.78, 0.70], CSLATE = [0.30, 0.33, 0.43], GOLD6 = [1, 0.82, 0.42];

function day6Data() {
  if (!D6) return;
  const d5 = C3.day5_count || C3.houses3.length;
  for (const h of H3) if (h.n - 5000 >= d5) { h.day = 6; h.k6 = h.n - 5000 - d5; }
  const idx = new Map(D6.crushed.map((n, i) => [n, i]));
  for (const h of H3) if (idx.has(h.n)) h.crushIdx = idx.get(h.n);
}
const isCrushed = h => h.crushIdx != null && h.crushIdx < sv('crushN', 0);

// ---------------------------------------------------------------- the cathedral
function lancet(Q, a, b, u, z0, z1, w, lit, glow) {
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, c = [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];
  const p = (s, z) => Q(c[0] + ux * s, c[1] + uy * s, z), pts = [p(-w, z0), p(w, z0), p(w, z1 - w)];
  for (let k = 1; k < 6; k++) { const an = k / 6 * PI / 2; pts.push(p(w * Math.cos(an) * (1 - 0) , z1 - w + (w * 1.4) * Math.sin(an))); }
  pts.push(p(0, z1 + w * 0.4)); for (let k = 5; k > 0; k--) { const an = k / 6 * PI / 2; pts.push(p(-w * Math.cos(an), z1 - w + (w * 1.4) * Math.sin(an))); } pts.push(p(-w, z1 - w));
  poly(pts); fs(glow > 0.05 ? rgba([lerp(0.16, 1, glow * 0.9), lerp(0.22, 0.78, glow), lerp(0.42, 0.45, glow)], 1) : css([0.14, 0.18, 0.32].map(v => v * lit)), 'rgba(40,36,30,0.9)', 0.6);
}
function catWall(Q, a, b, z0, z1, sun, n, opts = {}) {
  const lit = 0.80 + 0.16 * (n[0] * -sun[0] + n[1] * -sun[1]);
  stoneFace(a, b, z0, z1, Q, CREAM, lit, 5);
  if (opts.windows && z1 - z0 > 14) { const k = opts.windows; for (let i = 0; i < k; i++) lancet(Q, a, b, (i + 0.5) / k, z0 + (z1 - z0) * 0.25, z0 + (z1 - z0) * 0.78, Math.min(3.2, (Math.hypot(b[0] - a[0], b[1] - a[1]) / k) * 0.22), lit, opts.glow || 0); }
}
const vis6 = (cx, cy, mx, my, n) => n[0] * (eye[0] - cx - mx) + n[1] * (eye[1] - cy - my) > 0;
function gableY(Q, x0, x1, y0, y1, zE, zR, col, dz, a) {   // roof along y: eaves at x0/x1 (height zE), ridge at the middle (zR)
  const xm = (x0 + x1) / 2, e = 3;
  ctx.save(); ctx.globalAlpha *= a;
  for (const [xa, side] of [[x0 - e, -1], [x1 + e, 1]]) {
    const lit = clamp(0.62 + 0.3 * (side * -sun6[0]));
    poly([Q(xa, y0 - e, zE + dz), Q(xa, y1 + e, zE + dz), Q(xm, y1 + e, zR + dz), Q(xm, y0 - e, zR + dz)]); fs(css(col.map(v => v * lit)), 'rgba(16,16,22,0.9)', 0.7);
    if (sc > 0.8) for (let k = 1; k < 8; k++) { const u = k / 8; line([Q(lerp(xa, xm, u), y0 - e, lerp(zE, zR, u) + dz), Q(lerp(xa, xm, u), y1 + e, lerp(zE, zR, u) + dz)], 'rgba(18,18,26,0.35)', 0.5); }
  }
  line([Q(xm, y0 - e, zR + dz), Q(xm, y1 + e, zR + dz)], css(col.map(v => v * 0.5)), 1.6);
  ctx.restore();
}
function gableX(Q, x0, x1, y0, y1, zE, zR, col, dz, a) {   // roof along x: eaves at y0/y1, ridge at the middle
  const ym = (y0 + y1) / 2, e = 3;
  ctx.save(); ctx.globalAlpha *= a;
  poly([Q(x0 - e, y0 - e, zE + dz), Q(x1 + e, y0 - e, zE + dz), Q(x1 + e, ym, zR + dz), Q(x0 - e, ym, zR + dz)]); fs(css(col.map(v => v * 0.62)), 'rgba(16,16,22,0.9)', 0.7);
  poly([Q(x0 - e, ym, zR + dz), Q(x1 + e, ym, zR + dz), Q(x1 + e, y1 + e, zE + dz), Q(x0 - e, y1 + e, zE + dz)]); fs(css(col), 'rgba(16,16,22,0.9)', 0.7);
  if (sc > 0.8) for (let k = 1; k < 7; k++) { const u = k / 7; line([Q(x0 - e, lerp(ym, y1 + e, u), lerp(zR, zE, u) + dz), Q(x1 + e, lerp(ym, y1 + e, u), lerp(zR, zE, u) + dz)], 'rgba(18,18,26,0.35)', 0.5); }
  line([Q(x0 - e, ym, zR + dz), Q(x1 + e, ym, zR + dz)], css(col.map(v => v * 0.5)), 1.6);
  ctx.restore();
}
function spire(Q, x, y, z0, z1, r, col, a) {
  if (z1 <= z0 + 0.5) return; const n = 8, pts = [];
  for (let k = 0; k < n; k++) pts.push([x + r * Math.cos(2 * PI * k / n + PI / 8), y + r * Math.sin(2 * PI * k / n + PI / 8)]);
  ctx.save(); ctx.globalAlpha *= a;
  for (let k = 0; k < n; k++) { const p0 = pts[k], p1 = pts[(k + 1) % n], nx = Math.cos(2 * PI * (k + 0.5) / n + PI / 8), ny = Math.sin(2 * PI * (k + 0.5) / n + PI / 8);
    if (nx * (eye[0] - D6.cathedral.x - x) + ny * (eye[1] - D6.cathedral.y - y) <= 0) continue;
    poly([Q(...p0, z0), Q(...p1, z0), Q(x, y, z1)]); fs(css(col.map(v => v * (0.6 + 0.3 * (nx * -sun6[0] + ny * -sun6[1])))), 'rgba(16,16,22,0.9)', 0.5); }
  const tp = Q(x, y, z1 + 6); line([Q(x, y, z1), tp], css([0.95, 0.80, 0.35]), 1.4); line([Q(x - 2.4, y, z1 + 4), Q(x + 2.4, y, z1 + 4)], css([0.95, 0.80, 0.35]), 1.2);
  ctx.restore();
}
let sun6 = [-0.55, 0.42, 1];
function drawCathedral(t, sun) {
  sun6 = sun;
  const C = D6.cathedral, cx = C.x, cy = C.y, Q = (x, y, z) => P(cx + x, cy + y, z), g = sv('cathedral', 1); if (g <= 0) return;
  const NW = C.nave_w / 2, L2 = C.len / 2, AW = NW + C.aisle, H = C.h, Ha = 26, TY = C.trans_y, TD = C.trans_d / 2, TW = C.trans_w / 2, TH = C.tower_h;
  const gf = clamp(g / 0.12), gc = clamp((g - 0.12) / 0.3), gw = clamp((g - 0.36) / 0.24), gr = clamp((g - 0.58) / 0.17), gs = clamp((g - 0.75) / 0.15), gl = clamp((g - 0.9) / 0.1) * sv('rose', 1);
  const glow = Math.max(gl, ST.night > 0.3 ? 0.85 * gl : 0), bell = (ST.bells || []).reduce((m, b0) => Math.max(m, t >= b0 && t < b0 + 2.4 ? Math.exp(-(t - b0) * 1.6) : 0), 0);
  // shadow
  if (sun[2] > 0.01 && gw > 0) { const Ls = sun[2] * (H + 40 * gr) * 0.8 * gw; poly([[cx - AW, cy + L2], [cx + AW, cy + L2], [cx + AW + sun[0] * Ls, cy + L2 + sun[1] * Ls], [cx + TW + sun[0] * Ls, cy + TY + sun[1] * Ls], [cx - TW + sun[0] * Ls, cy - L2 + sun[1] * Ls]]); fs('rgba(0,0,0,0.3)'); }
  // the plan in gold on the ground (foundations)
  const plan = [[-NW, -L2], [-NW, TY - TD], [-TW, TY - TD], [-TW, TY + TD], [-AW, TY + TD], [-AW, L2], [AW, L2], [AW, TY + TD], [TW, TY + TD], [TW, TY - TD], [NW, TY - TD], [NW, -L2]];
  ctx.save(); ctx.globalAlpha = gf;
  poly(plan.map(([x, y]) => Q(x * 1.04, y * 1.02, 0))); fs(css([0.56, 0.54, 0.50]), 'rgba(40,36,30,0.8)', 1);
  ell(...Q(0, -L2, 0), NW * 1.04, NW * 0.86 * 1.04); fs(css([0.56, 0.54, 0.50]));
  if (g < 0.4) { const a = 1 - clamp((g - 0.25) / 0.15); poly(plan.map(([x, y]) => Q(x, y, 0.5))); fs(null, `rgba(255,215,120,${0.9 * a})`, 1.6); addLight(cx, cy, 2, 120, [1, 0.8, 0.4], 0.5 * a); }
  ctx.restore();
  if (gc <= 0) return;
  const colZ = i => H * ease(clamp(gc * 1.6 - i * 0.06));
  // apse (north), drawn first
  if (gw > 0) { const n = 9; for (let k = 0; k < n; k++) { const a0 = PI + k * PI / n, a1 = a0 + PI / n, am = (a0 + a1) / 2, p0 = [NW * Math.cos(a0), -L2 + NW * Math.sin(a0)], p1 = [NW * Math.cos(a1), -L2 + NW * Math.sin(a1)];
      if (vis6(cx, cy, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, [Math.cos(am), Math.sin(am)])) catWall(Q, p0, p1, 0, H * gw, sun, [Math.cos(am), Math.sin(am)], { windows: 1, glow }); } }
  // transept ends and walls (behind the nave on the camera side)
  if (gw > 0) for (const sx of [-1, 1]) {
    if (vis6(cx, cy, sx * TW, TY, [sx, 0])) catWall(Q, [sx * TW, TY - TD], [sx * TW, TY + TD], 0, H * gw, sun, [sx, 0], { windows: 2, glow });
    catWall(Q, [sx * AW, TY + TD], [sx * TW, TY + TD], 0, H * gw, sun, [0, 1], { windows: 2, glow });
  }
  // columns rising (nave arcades), then the walls fill between them
  if (gw < 1) for (const sx of [-1, 1]) for (let i = 0; i <= 10; i++) { const y = -L2 + 10 + i * (C.len - 20) / 10, z = colZ(i + (sx > 0 ? 0.5 : 0)); if (z < 1) continue;
    const b = Q(sx * NW, y, 0), tp = Q(sx * NW, y, z); line([b, tp], css(CREAM.map(v => v * 0.55)), 4.6); line([b, tp], css(CREAM), 3.4);
    if (z > H * 0.97 && i < 10) { const y2 = y + (C.len - 20) / 10, m = Q(sx * NW, (y + y2) / 2, H + 6); ctx.beginPath(); ctx.moveTo(...tp); ctx.quadraticCurveTo(m[0], m[1], ...Q(sx * NW, y2, colZ(i + 1))); ctx.strokeStyle = css(CREAM); ctx.lineWidth = 2; ctx.stroke(); } }
  if (gw > 0) for (const sx of [-1, 1]) {
    // aisle outer wall (low) and the nave clerestory above it
    if (vis6(cx, cy, sx * AW, (TY + TD + L2) / 2, [sx, 0])) catWall(Q, [sx * AW, TY + TD], [sx * AW, L2], 0, Ha * gw, sun, [sx, 0], { windows: 6, glow });
    if (vis6(cx, cy, sx * NW, -L2 / 2, [sx, 0])) catWall(Q, [sx * NW, -L2], [sx * NW, TY - TD], 0, H * gw, sun, [sx, 0], { windows: 2, glow });
    if (vis6(cx, cy, sx * NW, (TY + L2) / 2, [sx, 0]) && gw > 0.5) catWall(Q, [sx * NW, TY + TD], [sx * NW, L2], Ha, Ha + (H - Ha) * clamp((gw - 0.5) * 2), sun, [sx, 0], { windows: 6, glow });
  }
  // roofs drop in: aisles (lean-to), transept, nave
  if (gr > 0) {
    const dz = 50 * (1 - ease(gr)), a = Math.min(1, ease(gr) * 1.3);
    for (const sx of [-1, 1]) { ctx.save(); ctx.globalAlpha = a; const lit = clamp(0.6 + 0.3 * (sx * -sun[0]));
      poly([Q(sx * (AW + 2), TY + TD, Ha + dz), Q(sx * (AW + 2), L2, Ha + dz), Q(sx * NW, L2, Ha + 12 + dz), Q(sx * NW, TY + TD, Ha + 12 + dz)]); fs(css(CSLATE.map(v => v * lit)), 'rgba(16,16,22,0.9)', 0.6); ctx.restore(); }
    // flying buttresses over the aisles
    ctx.save(); ctx.globalAlpha = a;
    for (const sx of [-1, 1]) for (let i = 0; i < 6; i++) { const y = TY + TD + 12 + i * (L2 - TY - TD - 18) / 5, p0 = Q(sx * (AW + 3), y, Ha + 8 + dz), p1 = Q(sx * (NW + 1), y, H - 6 + dz), m = Q(sx * (AW - 4), y, H + 4 + dz);
      line([Q(sx * (AW + 3), y, 0), p0], css(CREAM.map(v => v * 0.8)), 3.2); ctx.beginPath(); ctx.moveTo(...p0); ctx.quadraticCurveTo(m[0], m[1], ...p1); ctx.strokeStyle = css(CREAM.map(v => v * 0.85)); ctx.lineWidth = 2.2; ctx.stroke();
      const pin = Q(sx * (AW + 3), y, Ha + 16 + dz); line([p0, pin], css(CREAM), 1.6); }
    ctx.restore();
    gableX(Q, -TW, TW, TY - TD, TY + TD, H, H + 28, CSLATE, dz, a);
    gableY(Q, -NW, NW, -L2, L2, H, H + 30, CSLATE, dz, a);
    // the crossing spire
    const sz = H + 30 + (C.spire_h - H - 30) * ease(gs);
    if (gs > 0) { ctx.save(); ctx.globalAlpha = a; const b0 = H + 22; for (const [a2, b2, n] of [[[-9, 9], [9, 9], [0, 1]], [[9, -9], [9, 9], [1, 0]], [[-9, -9], [-9, 9], [-1, 0]]]) if (vis6(cx, cy, 0, TY, n)) stoneFace([a2[0], TY + a2[1]], [b2[0], TY + b2[1]], H + 10, b0 + 14, Q, CREAM, 0.85, 4); ctx.restore();
      spire(Q, 0, TY, b0 + 14, sz, 9, CSLATE, a); }
  }
  // the two west-front towers (south), then the façade between them
  if (gw > 0) {
    const tz = Math.max(H * gw, TH * ease(clamp((g - 0.4) / 0.35)));
    for (const sx of [-1, 1]) {
      const x0 = sx > 0 ? NW : -AW, x1 = sx > 0 ? AW : -NW, y0 = L2 - 18, y1 = L2 + 6;
      for (const [a2, b2, n] of [[[x0, y1], [x1, y1], [0, 1]], [[x1, y0], [x1, y1], [1, 0]], [[x0, y0], [x0, y1], [-1, 0]]]) if (vis6(cx, cy, (a2[0] + b2[0]) / 2, (a2[1] + b2[1]) / 2, n)) {
        catWall(Q, a2, b2, 0, tz, sun, n);
        if (tz > TH * 0.8) { const z0 = TH - 26, z1 = TH - 8; lancet(Q, a2, b2, 0.5, z0, z1, 3.4, 0.6, 0); }                              // the belfry
      }
      poly([Q(x0, y0, tz), Q(x1, y0, tz), Q(x1, y1, tz), Q(x0, y1, tz)]); fs(css(CREAM.map(v => v * 0.95)), 'rgba(30,28,25,0.8)', 0.5);
      if (gr > 0) spire(Q, (x0 + x1) / 2, (y0 + y1) / 2, TH, TH + 50 * ease(gr), 11.5, CSLATE, 1);
      if (bell > 0.01) { const bp = Q((x0 + x1) / 2, y1, TH - 17); ell(bp[0], bp[1], 6, 5); fs(`rgba(255,220,130,${0.8 * bell})`); addLight(cx + (x0 + x1) / 2, cy + y1, TH - 17, 90 * bell + 20, [1, 0.82, 0.45], bell); }
    }
    // façade: portal, rose window, gable
    const fz = H * gw;
    catWall(Q, [-NW, L2 + 2], [NW, L2 + 2], 0, fz, sun, [0, 1]);
    if (gw > 0.9) {
      poly([Q(-NW, L2 + 2, H), Q(NW, L2 + 2, H), Q(0, L2 + 2, H + 30)]); fs(css(CREAM.map(v => v * 0.92)), 'rgba(30,28,25,0.8)', 0.6);
      const dp = [Q(-9, L2 + 2.5, 0), Q(9, L2 + 2.5, 0), Q(9, L2 + 2.5, 16)]; for (let k = 1; k < 8; k++) { const an = k / 8 * PI; dp.push(Q(9 * Math.cos(an), L2 + 2.5, 16 + 10 * Math.sin(an))); } dp.push(Q(-9, L2 + 2.5, 16));
      poly(dp); fs(ST.night > 0.3 || glow > 0.5 ? css([1, 0.74, 0.36]) : css([0.30, 0.20, 0.12]), 'rgba(40,24,10,0.9)', 0.8);
      if (ST.night > 0.3) addLight(cx, cy + L2 + 8, 6, 40, [1, 0.7, 0.3], 0.8);
      // the rose window
      const rz = 34, rr = 11;
      const pr = (r, an) => Q(r * Math.cos(an), L2 + 2.6, rz + r * Math.sin(an));
      const cols = [[0.85, 0.18, 0.20], [0.20, 0.35, 0.85], [0.95, 0.75, 0.20], [0.25, 0.65, 0.35], [0.55, 0.25, 0.75], [0.20, 0.55, 0.85]];
      for (let k = 0; k < 12; k++) { const a0 = k * PI / 6, a1 = a0 + PI / 6, c = cols[k % 6], gg = 0.25 + 0.75 * glow;
        poly([pr(2.6, a0), pr(rr, a0), pr(rr, (a0 + a1) / 2), pr(rr, a1), pr(2.6, a1)]); fs(css(c.map(v => Math.min(1, v * gg + 0.15 * glow))), 'rgba(30,26,22,0.95)', 0.5); }
      ell(...pr(0, 0), 2.6, 2.4); fs(css([1, 0.9, 0.5].map(v => v * (0.3 + 0.7 * glow)))); ctx.beginPath(); { const c0 = pr(0, 0); ctx.ellipse(c0[0], c0[1], rr + 1.5, rr + 1.4, 0, 0, 2 * PI); } ctx.strokeStyle = css(CREAM.map(v => v * 0.75)); ctx.lineWidth = 2; ctx.stroke();
      if (glow > 0.05) { addLight(cx, cy + L2 + 4, rz, 70 * glow, [1, 0.6, 0.8], 0.7 * glow); addLight(cx, cy + L2 + 4, rz, 40 * glow, [0.5, 0.6, 1], 0.6 * glow); }
    }
  }
  // the spy on the roof ridge (hidden clue)
  if (ST.roofSpy) { const p = Q(0, 22, H + 30 + 0.5); spyFigure(p[0], p[1], t); }
}
function spyFigure(bx, by, t) {
  const k = 1.5; ctx.save(); ctx.translate(bx, by); ctx.scale(k, k);
  poly([[-4.2, 0], [4.2, 0], [2.4, -10], [-2.4, -10]]); fs(css([0.10, 0.11, 0.14]), css([0.32, 0.36, 0.46]), 0.7);
  ell(0, -12, 3.2, 3.4); fs(css([0.08, 0.09, 0.12]), css([0.34, 0.38, 0.5]), 0.6); ell(0, -11.2, 1.9, 1.6); fs(css([0.01, 0.01, 0.02]));
  for (const sd of [-1, 1]) { ell(sd * 0.8, -11.2, 0.45, 0.3); fs('rgba(255,220,120,0.9)'); }
  const wv = Math.sin(t * 3) * 1.5; poly([[-4.2, -1], [-9, 2 + wv], [-4, -6]]); fs(css([0.09, 0.10, 0.13]));                       // the cloak in the wind
  ctx.restore();
}

// ---------------------------------------------------------------- crushed houses
function drawRubble(h, t) {
  const k = h.sc / 0.19 * 1.25, x = h.x, y = h.y, roof = h.tint || [0.6, 0.3, 0.2];
  ell(x, y + 1, 11 * k, 8 * k); fs('rgba(30,24,18,0.75)');
  poly([P(x - 7 * k, y + 3 * k, 0), P(x + 7 * k, y + 4 * k, 0), P(x + 5 * k, y - 3 * k, 3 * k), P(x - 6 * k, y - 2 * k, 2.5 * k)]); fs(css([0.40, 0.30, 0.20]), 'rgba(30,18,10,0.9)', 0.4);
  poly([P(x - 6 * k, y - 4 * k, 4 * k), P(x + 1 * k, y - 5 * k, 6 * k), P(x + 2 * k, y + 1 * k, 2 * k), P(x - 5 * k, y + 1 * k, 1 * k)]); fs(css(roof.map(v => v * 0.75)), 'rgba(30,18,10,0.9)', 0.4);
  poly([P(x + 1 * k, y - 2 * k, 3 * k), P(x + 7 * k, y - 4 * k, 2 * k), P(x + 6 * k, y + 2 * k, 0.5 * k)]); fs(css(roof.map(v => v * 0.6)), 'rgba(30,18,10,0.9)', 0.4);
  for (let j = 0; j < 3; j++) { const a = hash(h.n, j) * 3.1; line([P(x - Math.cos(a) * 6 * k, y - Math.sin(a) * 4 * k, 1), P(x + Math.cos(a) * 6 * k, y + Math.sin(a) * 4 * k, 3 * k * hash(h.n, j + 3))], css([0.32, 0.20, 0.10]), 1.1 * k); }
}

// ---------------------------------------------------------------- new units: trolls, carts, wounded (glowing when healed)
function unit6(kind, x, y, t, i, extra) {
  if (kind === 'troll') {
    const s = extra.s || 1.7, ph = hash(i, 31) * 6.28, walk = extra.moving ? Math.sin(t * 3.4 + ph) : 0, bob = Math.abs(walk) * 1.5 * s;
    const skin = [0.36, 0.43, 0.32], dark = [0.10, 0.12, 0.08];
    ell(x + 5 * s, y + 4 * s, 15 * s, 8 * s); fs('rgba(0,0,0,0.4)');
    for (const sd of [-1, 1]) line([P(x + sd * 4.5 * s, y + walk * sd * 2 * s, 0), P(x + sd * 4 * s, y, 14 * s + bob)], css(skin.map(v => v * 0.75)), 5.5 * s);
    const bd = P(x, y, 24 * s + bob); ell(bd[0], bd[1], 11 * s, 13 * s); fs(css(skin), css(dark), 1.2 * s);
    ell(bd[0] + 1.5 * s, bd[1] + 3 * s, 6.5 * s, 7 * s); fs(css(skin.map(v => Math.min(1, v * 1.18))));
    line([[bd[0] - 9 * s, bd[1] + 6 * s], [bd[0] + 9 * s, bd[1] + 7 * s]], css([0.38, 0.26, 0.14]), 3 * s);                         // a belt of hide
    const sw = extra.smash ? Math.sin(t * 2.6 + ph) : -0.3, ang = lerp(-0.7, 1.5, (sw + 1) / 2), hand = P(x + 10 * s, y, 27 * s + bob);
    line([P(x - 7 * s, y, 30 * s + bob), P(x - 13 * s, y + 2 * s, 17 * s + bob)], css(skin.map(v => v * 0.85)), 4.2 * s);
    line([P(x + 7 * s, y, 30 * s + bob), hand], css(skin.map(v => v * 0.85)), 4.2 * s);
    const tip = P(x + 10 * s + Math.cos(ang) * 20 * s, y, 27 * s + bob + Math.sin(ang) * 20 * s);
    line([hand, tip], css([0.36, 0.24, 0.12]), 3.4 * s); ell(tip[0], tip[1], 4.4 * s, 4 * s); fs(css([0.40, 0.27, 0.14]), css([0.15, 0.09, 0.04]), 0.8 * s);
    const hd = P(x, y, 41 * s + bob); ell(hd[0], hd[1], 6.5 * s, 5.5 * s); fs(css(skin), css(dark), 1 * s);
    for (const sd of [-1, 1]) { ell(hd[0] + sd * 2.4 * s, hd[1] - 1 * s, 1.1 * s, 0.9 * s); fs('rgba(255,210,60,1)'); line([[hd[0] + sd * 2 * s, hd[1] + 2.5 * s], [hd[0] + sd * 2.6 * s, hd[1] + 0.6 * s]], css([0.95, 0.92, 0.82]), 1 * s); }
    addLight(x, y, 41 * s, 10 * s, [1, 0.8, 0.2], 0.5);
    if (extra.smash && sw < -0.85) { const g = P(x + 10 * s + Math.cos(-0.7) * 20 * s, y, 4); dustAt(g[0], g[1], 14 * s, 0.6, i); }
    if (extra.hit) { const hp = P(x, y, 30 * s); for (let k = 0; k < 5; k++) { const a = t * 9 + k * 1.26, q = [hp[0] + Math.cos(a) * 9 * s, hp[1] + Math.sin(a) * 11 * s]; line([hp, q], `rgba(200,225,255,${0.7 * extra.hit})`, 0.8); } addLight(x, y, 30 * s, 40, [0.7, 0.8, 1], 0.5 * extra.hit); }
    return true;
  }
  if (kind === 'cart') {
    const bob = Math.abs(Math.sin(t * 6 + i)) * 0.6, d = extra.dir || -1, ro = extra.rot || 0, ca = Math.cos(ro), sa = Math.sin(ro);   // dir -1: going west->east (ox in front, to the east); rot turns the whole cart
    const W = (dx, dy, h) => P(x + dx * ca - dy * sa, y + dx * sa + dy * ca, h);
    ell(x + 2, y + 3, 14 * Math.abs(ca) + 6 * Math.abs(sa), 6 * Math.abs(ca) + 14 * Math.abs(sa)); fs('rgba(0,0,0,0.35)');
    for (const wx of [-6, 6]) for (const wy of [-4.5, 4.5]) { const w = W(wx, wy, 2.6); ell(w[0], w[1], 2.6, 2.6); fs(css([0.25, 0.16, 0.08]), css([0.12, 0.07, 0.03]), 0.6); }
    poly([W(-9, -4.5, 4 + bob), W(9, -4.5, 4 + bob), W(9, 4.5, 4 + bob), W(-9, 4.5, 4 + bob)]); fs(css([0.52, 0.34, 0.18]), css([0.2, 0.12, 0.05]), 0.6);
    const cv = []; for (let k = 0; k <= 8; k++) { const a = PI * k / 8; cv.push(W(-8, 4.5 * Math.cos(a), 6 + bob + 8 * Math.sin(a))); } for (let k = 8; k >= 0; k--) { const a = PI * k / 8; cv.push(W(8, 4.5 * Math.cos(a), 6 + bob + 8 * Math.sin(a))); }
    if (Math.abs(sa) > 0.5) { const fr = []; for (let k = 0; k <= 8; k++) { const a = PI * k / 8; fr.push(W(8 * -d, 4.5 * Math.cos(a), 6 + bob + 8 * Math.sin(a))); } poly(fr); fs(css([0.80, 0.76, 0.64]), css([0.45, 0.40, 0.32]), 0.6); }
    else { poly(cv); fs(css([0.90, 0.86, 0.74]), css([0.45, 0.40, 0.32]), 0.6); }
    if (Math.abs(sa) > 0.5) { const top = []; for (let k = 0; k <= 8; k++) top.push(W(-8 + 16 * k / 8, -4.5, 6 + bob + 4)); for (let k = 8; k >= 0; k--) top.push(W(-8 + 16 * k / 8, 4.5, 6 + bob + 4)); poly(top); fs(css([0.90, 0.86, 0.74]), css([0.45, 0.40, 0.32]), 0.6);
      for (let k = 1; k < 4; k++) line([W(-8 + 4 * k, -4.5, 10 + bob), W(-8 + 4 * k, 4.5, 10 + bob)], 'rgba(120,105,80,0.6)', 0.6); }
    const ob = W(-d * 15, 0, 5 + bob * 1.5); ell(ob[0], ob[1], 6.5 * Math.abs(ca) + 4 * Math.abs(sa), 4 * Math.abs(ca) + 6.5 * Math.abs(sa)); fs(css([0.42, 0.28, 0.16]), css([0.15, 0.09, 0.04]), 0.6);
    const oh = W(-d * 21, 0, 7 + bob * 1.5); ell(oh[0], oh[1], 2.8, 2.4); fs(css([0.36, 0.24, 0.13])); for (const sd of [-1, 1]) line([[oh[0], oh[1] - 1], [oh[0] + sd * 3, oh[1] - 3.5]], css([0.92, 0.88, 0.76]), 0.9);
    line([W(-d * 9, 0, 5), ob], css([0.3, 0.2, 0.1]), 0.9);
    if (ST.night > 0.2) { const lp = W(-d * 9, -4, 10); ell(lp[0], lp[1], 1.2, 1.6); fs('rgba(255,200,100,1)'); const q = [x - d * 9 * ca + 4 * sa, y - d * 9 * sa - 4 * ca]; addLight(q[0], q[1], 10, 16, [1, 0.65, 0.3], 0.7); }
    return true;
  }
  if (kind === 'wounded') {
    unit('villager', x, y, t, i, Object.assign({}, extra, { moving: true, color: extra.glow > 0.5 ? null : [0.55, 0.45, 0.40] }));
    const gl = extra.glow || 0;
    if (gl > 0.02) { const p = P(x, y, 8), r = 7 + 3 * Math.sin(t * 5 + i); ell(p[0], p[1], r, r * 1.2); fs(`rgba(255,226,140,${0.28 * gl})`); if (i % 3 === 0) addLight(x, y, 8, 18, [1, 0.85, 0.45], 0.3 * gl);
      for (let k = 0; k < 3; k++) { const age = (t * 0.9 + hash(i, k + 1)) % 1, q = P(x + (hash(i, k + 7) - 0.5) * 8, y, 6 + age * 18); ell(q[0], q[1], 0.9); fs(`rgba(255,240,180,${gl * (1 - age)})`); } }
    else { const p = P(x + 1, y, 9); line([[p[0] - 1.5, p[1]], [p[0] + 1.5, p[1]]], 'rgba(200,30,30,0.9)', 1); }
    return true;
  }
  return false;
}

// ---------------------------------------------------------------- ground of Day 6: the parvis, the third footprint
function drawGround6(t, box) {
  if (!D6) return;
  const C = D6.cathedral;
  if (inBox(C.x, C.y, box, 300) && sv('cathedral', 1) > 0) {
    const a = clamp(sv('cathedral', 1) / 0.12); ctx.save(); ctx.globalAlpha = a;
    rrect(C.x - C.trans_w / 2 - 16, C.y - C.len / 2 - 40, C.trans_w + 32, C.len + 100, 16); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
    rrect(C.x - 46, C.y + C.len / 2 + 8, 92, 46, 6); fs(css([0.60, 0.58, 0.54]), 'rgba(60,56,50,0.8)', 1);
    for (let k = 1; k < 6; k++) line([[C.x - 46 + k * 92 / 6, C.y + C.len / 2 + 8], [C.x - 46 + k * 92 / 6, C.y + C.len / 2 + 54]], 'rgba(60,56,50,0.4)', 0.6);
    ctx.restore();
  }
  const [px, py] = D6.print3;
  if (inBox(px, py, box, 80) && sv('print3', 1) > 0) {
    ell(px, py, 34, 26, 0.5); fs(css([0.40, 0.29, 0.17])); ell(px, py, 26, 20, 0.5); fs(css([0.34, 0.24, 0.14]));
    ctx.save(); ctx.translate(px, py); ctx.rotate(1.2); ell(0, 6, 7, 6); fs(css([0.14, 0.09, 0.05]));
    for (const a of [-0.55, 0, 0.55]) line([[0, 4], [Math.sin(a) * 16, 4 - Math.cos(a) * 17]], css([0.14, 0.09, 0.05]), 5.5);
    ctx.restore();
  }
}

// ---------------------------------------------------------------- effects: flaming arrows, lightning, golden wave, crush dust
function fxDraw6(e, t) {
  if (e.type === 'arrows') {
    const T = e.u * e.dur, fly = e.fly || 0.9;
    for (let i = 0; i < e.count; i++) {
      const s0 = i * e.every, u = (T - s0) / fly; if (u < 0 || u > 1) continue;
      const src = e.from[i % e.from.length], k = i * 7.31, tx = e.to[0] + (e.spread || 60) * Math.sin(k), ty = e.to[1] + (e.spread || 60) * 0.6 * Math.cos(k * 1.7);
      const pos = v => [lerp(src[0], tx, v), lerp(src[1], ty, v), lerp(src[2] || 92, 2, v) + 80 * Math.sin(PI * v)];
      const a = P(...pos(Math.max(0, u - 0.06))), b = P(...pos(u)); line([a, b], 'rgba(255,190,90,0.9)', 1.3); ell(b[0], b[1], 1.6); fs('rgba(255,240,160,1)');
      const q = pos(u); addLight(q[0], q[1], q[2], 18, [1, 0.55, 0.15], 0.9);
      if (u > 0.94) { const g = P(tx, ty, 1); ell(g[0], g[1], 4, 3); fs('rgba(255,150,60,0.8)'); addLight(tx, ty, 2, 26, [1, 0.5, 0.15], 0.9); }
    }
    return true;
  }
  if (e.type === 'lightning') {
    const T = e.u * e.dur;
    for (let i = 0; i < e.count; i++) {
      const lt = T - i * e.every; if (lt < 0 || lt > 0.35) continue;
      const k = i * 5.17, x = e.x0 + (e.spread || 40) * Math.sin(k), y = e.y0 + (e.spread || 40) * 0.6 * Math.cos(k * 1.3), a = 1 - lt / 0.35;
      const pts = []; for (let j = 0; j <= 10; j++) { const h = 420 * (1 - j / 10), jx = j === 10 ? 0 : (hash(i * 13 + j, 3) - 0.5) * 30, jy = j === 10 ? 0 : (hash(i * 13 + j, 4) - 0.5) * 14; pts.push(P(x + jx, y + jy, h)); }
      line(pts, `rgba(170,200,255,${0.5 * a})`, 6); line(pts, `rgba(255,255,255,${a})`, 2);
      const g = P(x, y, 1); ell(g[0], g[1], 22 * (1 - a) + 6, 16 * (1 - a) + 4); fs(`rgba(200,220,255,${0.6 * a})`);
      addLight(x, y, 60, 260 * a, [0.7, 0.8, 1], a);
    }
    return true;
  }
  if (e.type === 'wave') {
    const r = (e.r || 900) * ease(e.u), a = 1 - e.u, p = P(e.x0, e.y0, 1);
    ctx.beginPath(); ctx.ellipse(e.x0, e.y0, r, r, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(255,220,130,${0.55 * a})`; ctx.lineWidth = 10 / Math.max(sc, 0.25); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(e.x0, e.y0, r * 0.97, r * 0.97, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(255,245,200,${0.35 * a})`; ctx.lineWidth = 3 / Math.max(sc, 0.25); ctx.stroke();
    for (let k = 0; k < 12; k++) { const an = k * PI / 6; addLight(e.x0 + Math.cos(an) * r, e.y0 + Math.sin(an) * r, 10, 60 + r * 0.05, [1, 0.85, 0.5], 0.6 * a); }
    return true;
  }
  if (e.type === 'heal') {
    for (let k = 0; k < (e.n || 30); k++) { const age = (e.u * 2 + hash(k, 2)) % 1, x = e.x0 + (hash(k, 3) - 0.5) * (e.r || 80), y = e.y0 + (hash(k, 4) - 0.5) * (e.r || 80) * 0.6, q = P(x, y, 4 + age * 40);
      ell(q[0], q[1], 1.3); fs(`rgba(255,236,170,${(1 - age) * Math.sin(PI * e.u)})`); }
    addLight(e.x0, e.y0, 20, (e.r || 80) * 1.1, [1, 0.85, 0.5], 0.3 * Math.sin(PI * e.u));
    return true;
  }
  return false;
}
