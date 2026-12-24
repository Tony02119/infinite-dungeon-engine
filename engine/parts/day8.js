
// =================================================================== Day 8 additions (5 Nov 2026)
// The triangle library of the south-east (stone wings, copper roof, glass pyramid over a courtyard with a fir, the observatory and its telescope),
// the Librarian Guild, and the hall of the dragon inside the mountain (lava rivers, giant columns, the fresco, the dragon skull, the old book).
let D8 = null;
function day8Data() {
  if (!D8) return;
  const d7 = C3.day7_count || 0;
  for (const h of H3) if (d7 && h.n - 5000 >= d7) { h.day = 8; h.k8 = h.n - 5000 - d7; }
}
const STONE8 = [0.84, 0.80, 0.72], COPPER = [0.33, 0.60, 0.52], BRASS = [0.80, 0.62, 0.28], BONE = [0.86, 0.82, 0.70];
const shade = (c, k) => c.map(v => Math.min(1, v * k));
const L8 = (x, y, h) => [x, y - h * KT / COS];                                   // orthographic lift (tall interior objects)

// ---------------------------------------------------------------- the library
function libGeom() {
  const L = D8.library, A = L.A, B = L.B, C = L.C, cx = (A[0] + B[0] + C[0]) / 3, cy = (A[1] + B[1] + C[1]) / 3;
  const ab = Math.hypot(B[0] - A[0], B[1] - A[1]), r_in = ab / (2 * Math.sqrt(3)), s = (r_in - L.wing) / r_in;
  const I = [A, B, C].map(([x, y]) => [cx + (x - cx) * s, cy + (y - cy) * s]);
  return { A, B, C, I, cx, cy };
}
function wallFace(p, q, h0, h1, col, edge = 'rgba(40,32,24,0.8)') { poly([P(p[0], p[1], h0), P(q[0], q[1], h0), P(q[0], q[1], h1), P(p[0], p[1], h1)]); fs(css(col), edge, 0.8); }
function fir8(x, y, h, s = 1) {
  const b = P(x, y, h); line([b, P(x, y, h + 6 * s)], css([0.35, 0.22, 0.12]), 1.6 * s);
  for (const [z, w, c] of [[5, 9, 0.22], [11, 7, 0.26], [16, 5, 0.30], [20, 3, 0.34]]) { poly([P(x - w * s, y, h + z * s), P(x + w * s, y, h + z * s), P(x, y, h + (z + 7) * s)]); fs(css([0.12, c + 0.18, 0.18]), 'rgba(10,30,15,0.7)', 0.6); }
}
function drawLibrary8(t, sun) {
  const Lb = D8.library, G = libGeom(), V = [G.A, G.B, G.C], I = G.I, b = sv('lib', 1), gl = sv('glass', 1), tw = sv('tower', 1), night = ST.night || 0;
  const H = Lb.h * clamp(b / 0.55), roofA = clamp((b - 0.55) / 0.3), lit = night > 0.25 ? clamp((night - 0.25) / 0.3) : 0;
  if (b < 0) return;
  if (b <= 0.001) { // the plot, staked out
    poly(V.map(([x, y]) => [x, y])); fs('rgba(120,100,60,0.25)', 'rgba(250,240,200,0.8)', 1.2); return;
  }
  // grounds: paved plaza, flower beds, the path to the entrance
  poly(V.map(([x, y]) => { const dx = x - G.cx, dy = y - G.cy, k = 1.22; return [G.cx + dx * k, G.cy + dy * k]; })); fs(css([0.66, 0.62, 0.55]), 'rgba(60,50,40,0.5)', 1);
  ell(G.cx + 30, G.cy + 34, 150, 120); fs('rgba(0,0,0,0.18)');
  // courtyard: paving, a fir in the middle, benches and reading tables
  poly(I); fs(css([0.74, 0.70, 0.62]), 'rgba(60,50,40,0.6)', 0.8);
  for (let k = 1; k < 6; k++) { const u = k / 6; line([[lerp(I[0][0], I[2][0], u), lerp(I[0][1], I[2][1], u)], [lerp(I[1][0], I[2][0], u), lerp(I[1][1], I[2][1], u)]], 'rgba(80,70,60,0.25)', 0.6); }
  ell(G.cx, G.cy + 4, 13, 10); fs(css([0.30, 0.45, 0.22]));
  fir8(G.cx, G.cy + 4, 0, 1.25);
  for (const [dx, dy] of [[-22, 14], [22, 14], [0, -20]]) { const p = P(G.cx + dx, G.cy + dy, 3); rrect(p[0] - 5, p[1] - 2, 10, 4, 1); fs(css([0.45, 0.30, 0.16])); if (lit) addLight(G.cx + dx, G.cy + dy, 6, 14, [1, 0.8, 0.5], 0.5 * lit); }
  // inner face of the north wing (seen through the courtyard)
  wallFace(I[0], I[1], 0, H, shade(STONE8, 0.78));
  for (let k = 1; k < 7; k++) { const u = k / 7, x = lerp(I[0][0], I[1][0], u), y = lerp(I[0][1], I[1][1], u); poly([P(x - 3, y, 6), P(x + 3, y, 6), P(x + 3, y, Math.min(H, 16)), P(x - 3, y, Math.min(H, 16))]); fs(lit ? 'rgba(255,205,120,0.95)' : css([0.25, 0.32, 0.40])); }
  // outer faces: the two south-facing wings (A-C faces south-west, C-B faces south-east)
  for (const [p, q, light] of [[G.A, G.C, 0.92], [G.C, G.B, 0.72]]) {
    wallFace(p, q, 0, H, shade(STONE8, light));
    const len = Math.hypot(q[0] - p[0], q[1] - p[1]), n = Math.floor(len / 17);
    for (let k = 1; k < n; k++) { const u = k / n, x = lerp(p[0], q[0], u), y = lerp(p[1], q[1], u); if (H < 8) break;
      if (k % 4 === 0) { line([P(x, y, 0), P(x, y, H)], css(shade(STONE8, light * 0.8)), 2.4); continue; }                                  // buttress
      const top = Math.min(H - 3, 19), dx = (q[0] - p[0]) / len * 3.2, dy = (q[1] - p[1]) / len * 3.2, arch = [];
      arch.push(P(x - dx, y - dy, 4), P(x + dx, y + dy, 4), P(x + dx, y + dy, top - 3)); for (let a = 1; a < 6; a++) { const v = Math.cos(a / 6 * PI); arch.push(P(x + dx * v, y + dy * v, top - 3 + 3 * Math.sin(a / 6 * PI))); } arch.push(P(x - dx, y - dy, top - 3));
      poly(arch); fs(lit ? `rgba(255,${190 + 30 * hash(k, 2)},110,1)` : css([0.22, 0.30, 0.40]), 'rgba(60,45,30,0.9)', 0.5);
      if (lit) addLight(x, y + 4, 10, 18, [1, 0.75, 0.4], 0.55 * lit);
      if (!lit) { const g1 = P(x - dx * 0.4, y - dy * 0.4, top - 5), g2 = P(x + dx * 0.4, y + dy * 0.4, 8); line([g1, g2], 'rgba(220,235,255,0.35)', 0.6); }
    }
    if (H > 20) line([P(p[0], p[1], H - 2), P(q[0], q[1], H - 2)], css(shade(STONE8, light * 1.1)), 1.4);                                  // cornice
    for (let k = 0; k < 5; k++) { const u = 0.1 + 0.8 * hash(k, p[0]), x = lerp(p[0], q[0], u), y = lerp(p[1], q[1], u);                     // ivy
      for (let j = 0; j < 7; j++) { const z = H * (0.1 + 0.6 * hash(k * 9 + j, 4)), e = P(x + (hash(j, k) - 0.5) * 8, y, z); ell(e[0], e[1], 3, 2.4); fs(`rgba(${50 + 20 * hash(j, 1)},${110 + 30 * hash(j, 2)},55,0.85)`); } }
  }
  // entrance porch, centred on the south-west wing: columns, pediment, the guild banner
  { const p = G.A, q = G.C, mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, len = Math.hypot(q[0] - p[0], q[1] - p[1]), ux = (q[0] - p[0]) / len, uy = (q[1] - p[1]) / len, nx = uy, ny = -ux;   // outward normal (south-west)
    const ox = -nx * 12, oy = -ny * 12;
    if (H > 12) {
      for (let k = 0; k < 3; k++) { const sx = mx + ox * (1 - k / 3), sy = my + oy * (1 - k / 3); poly([P(sx - ux * 26, sy - uy * 26, 0), P(sx + ux * 26, sy + uy * 26, 0), P(sx + ux * 26, sy + uy * 26, 2 + k), P(sx - ux * 26, sy - uy * 26, 2 + k)]); fs(css(shade(STONE8, 1.0 - k * 0.05)), 'rgba(60,50,40,0.5)', 0.5); }
      for (let k = -2; k <= 2; k++) { const x = mx + ox * 0.8 + ux * k * 10, y = my + oy * 0.8 + uy * k * 10; line([P(x, y, 3), P(x, y, H)], css(shade(STONE8, 1.05)), 3.2); line([P(x + 0.8, y, 3), P(x + 0.8, y, H)], 'rgba(255,255,255,0.35)', 0.7); }
      const e1 = P(mx + ox - ux * 28, my + oy - uy * 28, H), e2 = P(mx + ox + ux * 28, my + oy + uy * 28, H), e3 = P(mx + ox, my + oy, H + 14);
      poly([e1, e2, e3]); fs(css(shade(STONE8, 1.08)), 'rgba(60,50,40,0.8)', 0.8);
      const bk = P(mx + ox, my + oy, H + 5); ell(bk[0] - 2.4, bk[1], 2.6, 1.6); fs(css(BRASS)); ell(bk[0] + 2.4, bk[1], 2.6, 1.6); fs(css(BRASS));                         // a carved open book
      const dr = P(mx, my, 0); poly([P(mx - ux * 6, my - uy * 6, 0), P(mx + ux * 6, my + uy * 6, 0), P(mx + ux * 6, my + uy * 6, 13), P(mx, my, 16), P(mx - ux * 6, my - uy * 6, 13)]); fs(lit ? 'rgba(255,200,120,1)' : css([0.30, 0.18, 0.10]), 'rgba(30,20,10,0.9)', 0.6);
      if (lit) addLight(mx + ox, my + oy, 8, 40, [1, 0.75, 0.4], 0.8 * lit);
      for (const sd of [-1, 1]) { const lx = mx + ox * 1.6 + ux * sd * 34, ly = my + oy * 1.6 + uy * sd * 34; line([P(lx, ly, 0), P(lx, ly, 12)], css([0.2, 0.2, 0.22]), 1.2); const lp = P(lx, ly, 13); ell(lp[0], lp[1], 1.8, 2.2); fs(lit ? 'rgba(255,210,120,1)' : css([0.6, 0.6, 0.55])); if (lit) addLight(lx, ly, 12, 22, [1, 0.8, 0.45], 0.9 * lit); }
    }
  }
  // the copper roofs: three mitred wings, outer and inner slopes, a ridge with a brass crest
  if (roofA > 0) {
    ctx.save(); ctx.globalAlpha = roofA;
    const order = [[0, 1], [2, 0], [1, 2]];                                       // north wing first, then the south-west and south-east wings
    for (const [i, j] of order) {
      const Po = V[i], Qo = V[j], Pi = I[i], Qi = I[j], Pm = [(Po[0] + Pi[0]) / 2, (Po[1] + Pi[1]) / 2], Qm = [(Qo[0] + Qi[0]) / 2, (Qo[1] + Qi[1]) / 2], Hr = Lb.ridge;
      const outN = [((Po[1] + Qo[1]) / 2 - G.cy), 0]; const southOut = outN[0] > 0;
      const slope = (a, b2, c, d, k) => { poly([P(a[0], a[1], H), P(b2[0], b2[1], H), P(c[0], c[1], Hr), P(d[0], d[1], Hr)]); fs(css(shade(COPPER, k)), 'rgba(20,45,40,0.9)', 0.7); };
      slope(Pi, Qi, Qm, Pm, southOut ? 0.72 : 1.05); slope(Po, Qo, Qm, Pm, southOut ? 1.08 : 0.7);
      for (let k = 1; k < 9; k++) { const u = k / 9; line([P(lerp(Po[0], Qo[0], u), lerp(Po[1], Qo[1], u), H), P(lerp(Pm[0], Qm[0], u), lerp(Pm[1], Qm[1], u), Hr)], 'rgba(20,50,45,0.35)', 0.6); }
      line([P(Pm[0], Pm[1], Hr), P(Qm[0], Qm[1], Hr)], css(BRASS), 1.4);
      for (let k = 1; k < 4; k++) { const u = k / 4, x = lerp(Po[0], Qo[0], u) * 0.6 + lerp(Pm[0], Qm[0], u) * 0.4, y = lerp(Po[1], Qo[1], u) * 0.6 + lerp(Pm[1], Qm[1], u) * 0.4, z = H + (Hr - H) * 0.4;   // dormer windows
        const d = P(x, y, z); rrect(d[0] - 2.6, d[1] - 3, 5.2, 4.2, 1.2); fs(lit ? 'rgba(255,205,120,1)' : css([0.25, 0.33, 0.40]), 'rgba(20,45,40,0.9)', 0.5); }
    }
    ctx.restore();
  }
  // the glass pyramid over the courtyard
  if (gl > 0 && roofA >= 1) {
    const ap = [G.cx, G.cy, Lb.h + Lb.glass * ease(gl)];
    const faces = [[I[0], I[1]], [I[2], I[0]], [I[1], I[2]]];
    for (const [p, q] of faces) {
      const f = [P(p[0], p[1], Lb.h), P(q[0], q[1], Lb.h), P(ap[0], ap[1], ap[2])], south = (p[1] + q[1]) / 2 > G.cy;
      poly(f); fs(lit ? `rgba(255,215,140,${0.28 + 0.1 * south})` : `rgba(${south ? 175 : 150},${south ? 220 : 200},${south ? 240 : 230},${0.30 + 0.1 * south})`, 'rgba(230,240,245,0.9)', 0.9);
      for (let k = 1; k < 4; k++) { const u = k / 4; line([P(lerp(p[0], ap[0], u), lerp(p[1], ap[1], u), lerp(Lb.h, ap[2], u)), P(lerp(q[0], ap[0], u), lerp(q[1], ap[1], u), lerp(Lb.h, ap[2], u))], 'rgba(230,240,245,0.55)', 0.5);
        line([P(lerp(p[0], q[0], u), lerp(p[1], q[1], u), Lb.h), P(ap[0], ap[1], ap[2])], 'rgba(230,240,245,0.45)', 0.5); }
    }
    const sh = (t * 0.25) % 1, g1 = P(lerp(I[2][0], ap[0], sh), lerp(I[2][1], ap[1], sh), lerp(Lb.h, ap[2], sh));                              // a moving glint
    if (!lit) { const g = ctx.createRadialGradient(g1[0], g1[1], 0, g1[0], g1[1], 14); g.addColorStop(0, 'rgba(255,255,255,0.65)'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(g1[0] - 14, g1[1] - 14, 28, 28); }
    if (lit) addLight(G.cx, G.cy, Lb.h + 10, 70, [1, 0.8, 0.45], 0.8 * lit);
    const tp = P(ap[0], ap[1], ap[2]); ell(tp[0], tp[1], 1.8); fs(css(BRASS));
  }
  // turrets on the two north corners (low, so the houses behind stay visible)
  if (roofA > 0) for (const v of [G.A, G.B]) { const [x, y] = v, r = 8, h = H + 6;
    const b1 = P(x - r, y, 0), b2 = P(x + r, y, 0), t1 = P(x - r, y, h), t2 = P(x + r, y, h); poly([b1, b2, t2, t1]); fs(css(shade(STONE8, 0.9)), 'rgba(50,40,30,0.8)', 0.7);
    const tt = P(x, y, h); ell(tt[0], tt[1], r * sc / sc, r * 0.8); fs(css(shade(STONE8, 1.0)));
    poly([P(x - r - 1, y, h), P(x + r + 1, y, h), P(x, y, h + 18 * roofA)]); fs(css(shade(COPPER, 0.95)), 'rgba(20,45,40,0.9)', 0.7); }
  // the observatory at the south tip: a round tower, a copper dome with a slit, a brass telescope
  if (tw > 0) {
    const T = Lb.tower, th = T.h * clamp(tw / 0.7), r = T.r;
    ell(T.x + 10, T.y + 8, r * 1.3, r * 0.9); fs('rgba(0,0,0,0.25)');
    const b1 = P(T.x - r, T.y, 0), b2 = P(T.x + r, T.y, 0), t1 = P(T.x - r, T.y, th), t2 = P(T.x + r, T.y, th);
    const gr = ctx.createLinearGradient(b1[0], 0, b2[0], 0); gr.addColorStop(0, css(shade(STONE8, 1.05))); gr.addColorStop(0.6, css(shade(STONE8, 0.85))); gr.addColorStop(1, css(shade(STONE8, 0.6)));
    poly([b1, b2, t2, t1]); ctx.fillStyle = gr; ctx.fill(); ctx.strokeStyle = 'rgba(50,40,30,0.8)'; ctx.lineWidth = 0.8; ctx.stroke();
    const bb = P(T.x, T.y, 0); ell(bb[0], bb[1], r, r * 0.86); ctx.strokeStyle = 'rgba(50,40,30,0.6)'; ctx.stroke();
    for (const z of [th * 0.33, th * 0.66]) { const p = P(T.x, T.y, z); ctx.beginPath(); ctx.ellipse(p[0], p[1], r * S(z), r * 0.86 * S(z), 0, 0, PI); ctx.strokeStyle = 'rgba(60,48,36,0.6)'; ctx.lineWidth = 1; ctx.stroke(); }
    for (const [z, a] of [[th * 0.2, 0.2], [th * 0.5, -0.4], [th * 0.78, 0.5]]) { const w = P(T.x + Math.sin(a) * r * 0.9, T.y + Math.cos(a) * r * 0.5, z); rrect(w[0] - 2, w[1] - 4, 4, 8, 2); fs(lit ? 'rgba(255,205,120,1)' : css([0.24, 0.30, 0.38])); if (lit) addLight(T.x, T.y + r, z, 18, [1, 0.75, 0.4], 0.6 * lit); }
    if (tw > 0.7) {
      const dt = P(T.x, T.y, th), dr = r * S(th) * 1.08, dk = clamp((tw - 0.7) / 0.3);
      ctx.save(); ctx.beginPath(); ctx.ellipse(dt[0], dt[1], dr, dr * 0.86, 0, 0, 2 * PI); ctx.fillStyle = css(shade(STONE8, 0.95)); ctx.fill();
      ctx.beginPath(); ctx.ellipse(dt[0], dt[1], dr, dr * dk, 0, PI, 2 * PI); ctx.ellipse(dt[0], dt[1], dr, dr * 0.3, 0, 0, PI);
      const dg = ctx.createRadialGradient(dt[0] - dr * 0.4, dt[1] - dr * 0.6, 1, dt[0], dt[1] - dr * 0.3, dr * 1.2); dg.addColorStop(0, css(shade(COPPER, 1.35))); dg.addColorStop(1, css(shade(COPPER, 0.6)));
      ctx.fillStyle = dg; ctx.fill(); ctx.strokeStyle = 'rgba(20,45,40,0.9)'; ctx.lineWidth = 0.8; ctx.stroke(); ctx.restore();
      const sa = sv('scope', -2.2), slit = [Math.cos(sa), Math.sin(sa)];
      line([[dt[0], dt[1] - dr * 0.1], [dt[0] + slit[0] * dr * 0.9, dt[1] - dr * dk * 0.95 + slit[1] * dr * 0.2]], 'rgba(20,25,30,0.9)', 3);
      const s0 = [dt[0] + slit[0] * dr * 0.3, dt[1] - dr * 0.5], s1 = [s0[0] + slit[0] * dr * 1.5 * dk, s0[1] + slit[1] * dr * 1.3 * dk - dr * 0.5 * dk];
      line([s0, s1], css(BRASS), 3.4); line([s0, s1], 'rgba(255,240,190,0.6)', 0.9); ell(s1[0], s1[1], 2, 2); fs(css(shade(BRASS, 0.8)));
      const fl = P(T.x, T.y, th + r * 0.9 + 4); line([P(T.x, T.y, th + r * 0.8), fl], css([0.3, 0.3, 0.3]), 0.8);
      poly([fl, [fl[0] + 9, fl[1] + 1 + Math.sin(t * 5) * 0.8], [fl[0] + 9, fl[1] + 6], [fl[0], fl[1] + 5]]); fs(css([0.14, 0.18, 0.40]));      // the guild pennant (navy)
      const pb = [fl[0] + 4.5, fl[1] + 3]; ell(pb[0] - 1.2, pb[1], 1.2, 0.8); fs('#fff'); ell(pb[0] + 1.2, pb[1], 1.2, 0.8); fs('#fff');
    }
  }
}

// ---------------------------------------------------------------- the hall of the dragon (interior set, x 30,000) — v2
// A dwarven throne hall: flagstone floor with a rune medallion, a processional path, two lava channels crossed by stone bridges,
// colonnades with braziers, statues of dwarf kings in the side walls, hanging banners and iron chandeliers, a great forge (north-west),
// the throne on its dais under the fresco (north wall, between two giant carved dwarves), and the dragon skull in the rock (north-east).
const ROCK8 = [0.36, 0.32, 0.29], SLAB = [0.50, 0.45, 0.40], GOLD8 = [0.86, 0.66, 0.26], RED8 = [0.55, 0.10, 0.08];
function hallNear(box) { const Hh = D8.hall; return inBox(Hh.x, Hh.y, box, 2600); }
function rect8(x, y, w, h, col) { ctx.fillStyle = col; ctx.fillRect(x, y, w, h); }
function q8(pts, col, edge, lw) { poly(pts); fs(col, edge, lw); }
function drawGround8(t, box) {
  if (!D8 || !hallNear(box)) return;
  const Hh = D8.hall, X = Hh.x, Y = Hh.y, w = Hh.w, N = Y - Hh.n, Sx = Y + Hh.s;
  // the rock around the hall
  ctx.fillStyle = '#16120f'; ctx.fillRect(box[0] - 400, box[2] - 400, box[1] - box[0] + 800, box[3] - box[2] + 800);
  for (let k = 0; k < 220; k++) { const x = X + (hash(k, 1) - 0.5) * 2600, y = Y + (hash(k, 2) - 0.5) * 2200, r = 25 + 80 * hash(k, 3); if (Math.abs(x - X) < w + 20 && y > N - 30 && y < Sx + Hh.stairs) continue;
    ell(x, y, r, r * 0.7); fs(`rgba(${42 + 22 * hash(k, 4)},${36 + 18 * hash(k, 4)},${30 + 14 * hash(k, 4)},1)`); }
  // the floor: big flagstones in two tones
  for (let gx = -w; gx < w; gx += 60) for (let gy = N; gy < Sx; gy += 60) { const k = hash(Math.round(gx), Math.round(gy)); rect8(X + gx, gy, 60, 60, css(SLAB.map(v => v * (0.82 + 0.22 * k)))); }
  for (let gx = -w; gx <= w; gx += 60) line([[X + gx, N], [X + gx, Sx]], 'rgba(30,24,20,0.55)', 1);
  for (let gy = N; gy <= Sx; gy += 60) line([[X - w, gy], [X + w, gy]], 'rgba(30,24,20,0.55)', 1);
  // the processional path: polished red stone with gold borders and anvil inlays
  rect8(X - 58, N + 120, 116, Sx - N - 120, css(RED8.map(v => v * 1.4)));
  for (let gy = N + 140; gy < Sx; gy += 70) { q8([[X, gy - 16], [X + 22, gy], [X, gy + 16], [X - 22, gy]], css(GOLD8.map(v => v * 0.9))); q8([[X, gy - 9], [X + 12, gy], [X, gy + 9], [X - 12, gy]], css(RED8)); }
  for (const sd of [-1, 1]) { line([[X + sd * 58, N + 120], [X + sd * 58, Sx]], css(GOLD8), 3); line([[X + sd * 48, N + 120], [X + sd * 48, Sx]], css(GOLD8.map(v => v * 0.8)), 1.2); }
  // the rune medallion
  const [mx, my, mr] = Hh.medallion, rn = sv('runes8', 1);
  for (const [r, c, lw] of [[mr, GOLD8, 5], [mr * 0.82, GOLD8, 2], [mr * 0.45, GOLD8, 3]]) { ell(mx, my, r, r); ctx.strokeStyle = css(c); ctx.lineWidth = lw; ctx.stroke(); }
  for (let k = 0; k < 24; k++) { const a = k / 24 * 2 * PI + t * 0.05, r = mr * 0.91; ctx.save(); ctx.translate(mx + Math.cos(a) * r, my + Math.sin(a) * r); ctx.rotate(a); rect8(-3, -4, 6, 8, `rgba(255,${150 + 60 * hash(k, 3)},70,${0.5 + 0.5 * rn})`); ctx.restore(); }
  for (let k = 0; k < 8; k++) { const a = k / 8 * 2 * PI; line([[mx + Math.cos(a) * mr * 0.45, my + Math.sin(a) * mr * 0.45], [mx + Math.cos(a) * mr * 0.82, my + Math.sin(a) * mr * 0.82]], css(GOLD8), 2); }
  if (rn > 0) addLight(mx, my, 0, 90, [1, 0.6, 0.3], 0.35 * rn);
  // two lava channels with stone curbs, crossed by stone bridges
  const [ly0, ly1] = Hh.lavaY;
  for (const sd of [-1, 1]) {
    const x0 = X + sd * Hh.lava - Hh.lavaW / 2;
    rect8(x0 - 8, ly0, Hh.lavaW + 16, ly1 - ly0, '#2a2420');
    const g = ctx.createLinearGradient(x0, 0, x0 + Hh.lavaW, 0); g.addColorStop(0, '#8a2406'); g.addColorStop(0.5, '#ff8a1c'); g.addColorStop(1, '#8a2406'); ctx.fillStyle = g; ctx.fillRect(x0, ly0, Hh.lavaW, ly1 - ly0);
    for (let k = 0; k < 40; k++) { const y = ly0 + ((hash(k, 5) * (ly1 - ly0) + t * (40 + 20 * hash(k, 6))) % (ly1 - ly0)), x = x0 + Hh.lavaW * (0.2 + 0.6 * hash(k, 7)), r = 3 + 6 * hash(k, 8);
      const gg = ctx.createRadialGradient(x, y, 0, x, y, r); gg.addColorStop(0, 'rgba(255,245,170,0.95)'); gg.addColorStop(1, 'rgba(255,160,40,0)'); ctx.fillStyle = gg; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
    for (let k = 0; k < 18; k++) { const y = ly0 + ((hash(k, 9) * (ly1 - ly0) + t * 30) % (ly1 - ly0)), x = x0 + Hh.lavaW * hash(k, 10); ell(x, y, 6 + 4 * hash(k, 11), 2.4); fs('rgba(70,18,6,0.6)'); }
    for (let y = ly0 + 40; y < ly1; y += 120) addLight(x0 + Hh.lavaW / 2, y, 2, 60, [1, 0.45, 0.12], 0.45);
    for (const xx of [x0 - 6, x0 + Hh.lavaW + 6]) line([[xx, ly0], [xx, ly1]], css(GOLD8.map(v => v * 0.7)), 2.2);
    for (const by of [-160, 0, 160, 320]) { const yb = Y + by; rect8(x0 - 14, yb - 14, Hh.lavaW + 28, 28, css(SLAB.map(v => v * 1.05))); line([[x0 - 14, yb + 14], [x0 + Hh.lavaW + 14, yb + 14]], 'rgba(20,14,10,0.8)', 2); line([[x0 - 14, yb - 14], [x0 + Hh.lavaW + 14, yb - 14]], 'rgba(255,230,180,0.25)', 1); }
  }
  // the side walls: rock masses with a lit inner rim
  for (const sd of [-1, 1]) { const xe = X + sd * w; rect8(sd > 0 ? xe : xe - 900, N - 200, 900, Sx - N + 400, '#221c18');
    const gr = ctx.createLinearGradient(xe, 0, xe + sd * 90, 0); gr.addColorStop(0, '#5a4d42'); gr.addColorStop(1, 'rgba(34,28,24,0)'); ctx.fillStyle = gr; ctx.fillRect(Math.min(xe, xe + sd * 90), N - 200, 90, Sx - N + 400);
    line([[xe, N], [xe, Sx]], 'rgba(255,210,150,0.35)', 2); }
  // the great stairs at the south, flanked by braziers
  for (let k = 0; k < 10; k++) { const y0 = Sx + k * (Hh.stairs / 10), ww = 170 + k * 6; rect8(X - ww, y0, 2 * ww, Hh.stairs / 10, css(SLAB.map(v => v * (k % 2 ? 0.75 : 0.9)))); line([[X - ww, y0], [X + ww, y0]], 'rgba(0,0,0,0.6)', 1.6); }
  rect8(X - 40, Sx, 80, Hh.stairs, css(RED8.map(v => v * 1.2)));
  for (const sd of [-1, 1]) { const x = X + sd * 200, y = Sx + 30, f = 1 + 0.15 * Math.sin(t * 9 + sd); const b = L8(x, y, 26);
    q8([L8(x - 10, y, 0), L8(x + 10, y, 0), L8(x + 7, y, 26), L8(x - 7, y, 26)], '#3a332d', '#111', 0.8); ell(b[0], b[1], 12, 4); fs('#2a2420');
    ell(b[0], b[1] - 8 * f, 9 * f, 13 * f); fs('rgba(255,150,50,0.95)'); ell(b[0], b[1] - 6 * f, 4, 6); fs('rgba(255,235,160,0.95)'); addLight(x, y, 26, 110, [1, 0.55, 0.2], 0.9 * sv('torches', 1)); }
}
function hallDraws(box, draw) {
  if (!D8 || !hallNear(box)) return;
  const Hh = D8.hall;
  draw.push([Hh.y - Hh.n - 1, 20, 'wall']);
  for (const c of Hh.cols) draw.push([c[1], 20, { col: c }]);
  for (const c of Hh.statues) draw.push([c[1] - 2, 20, { statue: c }]);
  for (const c of Hh.banners) draw.push([c[1] + 1, 20, { banner: c }]);
  for (const c of Hh.chandeliers) draw.push([c[1] + 300, 20, { chand: c }]);
  draw.push([Hh.forge[1], 20, 'forge']);
  draw.push([Hh.throne[1], 20, 'throne']);
  draw.push([Hh.skull[1], 20, 'skull']);
  draw.push([Hh.lectern[1], 20, 'lectern']);
}
function statue8(x, y, H, glow) {                                                     // a dwarf king carved in stone, both hands on a great axe
  const Q = (dx, z) => L8(x + dx, y, z), w = H * 0.24, st = css(ROCK8.map(v => v * 1.6)), sd = css(ROCK8.map(v => v * 1.1)), ed = 'rgba(20,16,12,0.9)';
  q8([Q(-w * 1.2, 0), Q(w * 1.2, 0), Q(w * 1.2, H * 0.08), Q(-w * 1.2, H * 0.08)], sd, ed, 1);                               // plinth
  q8([Q(-w, H * 0.08), Q(w, H * 0.08), Q(w * 0.8, H * 0.62), Q(-w * 0.8, H * 0.62)], st, ed, 1);                             // robe
  q8([Q(w * 0.15, H * 0.08), Q(w, H * 0.08), Q(w * 0.8, H * 0.62), Q(w * 0.1, H * 0.62)], sd, null);                           // shade
  q8([Q(-w * 0.55, H * 0.66), Q(w * 0.55, H * 0.66), Q(w * 0.32, H * 0.3), Q(0, H * 0.22), Q(-w * 0.32, H * 0.3)], css(ROCK8.map(v => v * 1.85)), ed, 0.8);   // beard
  for (let k = -2; k <= 2; k++) line([Q(k * w * 0.16, H * 0.64), Q(k * w * 0.1, H * 0.3)], 'rgba(30,24,20,0.45)', 0.8);
  const hd = Q(0, H * 0.74); ell(hd[0], hd[1], w * 0.5, w * 0.46); fs(st, ed, 1);
  q8([Q(-w * 0.58, H * 0.8), Q(w * 0.58, H * 0.8), Q(w * 0.36, H * 0.95), Q(-w * 0.36, H * 0.95)], css(GOLD8.map(v => v * 0.8)), ed, 0.8);   // gilded crown-helm
  for (const s2 of [-1, 1]) { const e = Q(s2 * w * 0.2, H * 0.76); ell(e[0], e[1], 1.6, 1.2); fs(glow > 0.05 ? `rgba(255,150,60,${glow})` : '#140f0c'); }
  line([Q(0, H * 0.02), Q(0, H * 0.7)], css([0.30, 0.24, 0.18]), 3);                                                         // the axe haft between the hands
  const ax = Q(0, H * 0.7); q8([[ax[0] - 9, ax[1] - 4], [ax[0] + 9, ax[1] - 4], [ax[0] + 12, ax[1] + 4], [ax[0], ax[1] + 1], [ax[0] - 12, ax[1] + 4]], css([0.62, 0.62, 0.66]), ed, 0.8);
  for (const s2 of [-1, 1]) { const hnd = Q(s2 * 3, H * 0.52); ell(hnd[0], hnd[1], 3, 2.4); fs(st, ed, 0.6); }
  const fade = ctx.createLinearGradient(0, Q(0, H)[1], 0, Q(0, H * 0.7)[1]); fade.addColorStop(0, 'rgba(10,8,6,0.5)'); fade.addColorStop(1, 'rgba(10,8,6,0)');
}
function drawHallPart(o, t) {
  const Hh = D8.hall, X = Hh.x, Y = Hh.y;
  if (o === 'wall') return drawHallWall(t);
  if (o === 'skull') return drawSkull8(t);
  if (o === 'throne') return drawThrone8(t);
  if (o === 'forge') return drawForge8(t);
  if (o === 'lectern') { const [x, y] = Hh.lectern, gl = sv('bookGlow', 0.6);
    q8([L8(x - 9, y, 0), L8(x + 9, y, 0), L8(x + 5, y, 18), L8(x - 5, y, 18)], css(ROCK8.map(v => v * 1.5)), '#111', 0.8);
    q8([L8(x - 12, y - 4, 18), L8(x + 12, y - 4, 18), L8(x + 12, y + 4, 22), L8(x - 12, y + 4, 22)], css(ROCK8.map(v => v * 1.7)), '#111', 0.8);
    if (sv('bookOn', 1) > 0.5) { const p = L8(x, y, 23);
      q8([[p[0] - 10, p[1]], [p[0], p[1] + 2.5], [p[0] + 10, p[1]], [p[0] + 10, p[1] - 5], [p[0], p[1] - 2.5], [p[0] - 10, p[1] - 5]], css([0.45, 0.12, 0.08]), '#2a0805', 0.8);
      q8([[p[0] - 9, p[1] - 5], [p[0], p[1] - 3], [p[0] + 9, p[1] - 5], [p[0], p[1] - 7.5]], '#ecdcb4'); line([[p[0], p[1] - 3], [p[0], p[1] - 7.5]], '#8a6a30', 0.6);
      if (gl > 0) addLight(x, y, 24, 34, [1, 0.78, 0.45], 0.7 * gl); }
    return; }
  if (o.statue) { const [x, y] = o.statue; statue8(x, y, 130, 0.6 * sv('runes8', 1)); return; }
  if (o.banner) { const [x, y] = o.banner, sw = Math.sin(t * 1.3 + x * 0.01 + y * 0.03) * 1.5, top = 300, bot = 150;
    line([L8(x, y, top + 60), L8(x, y, top)], 'rgba(60,55,50,0.8)', 1.2);
    q8([L8(x - 11, y, top), L8(x + 11, y, top), L8(x + 11 + sw, y, bot + 14), L8(x + sw, y, bot), L8(x - 11 + sw, y, bot + 14)], css(RED8.map(v => v * 1.5)), '#1a0505', 0.8);
    line([L8(x - 11, y, top - 6), L8(x + 11, y, top - 6)], css(GOLD8), 1.6);
    const em = L8(x + sw * 0.6, y, top - 60); q8([[em[0] - 6, em[1] - 2], [em[0] + 6, em[1] - 2], [em[0] + 4, em[1] + 2], [em[0] - 4, em[1] + 2]], css(GOLD8)); rect8(em[0] - 1.5, em[1] + 2, 3, 5, css(GOLD8));   // a golden anvil
    return; }
  if (o.chand) { const [x, y] = o.chand, h = 210, c = L8(x, y, h), r = 46;
    for (const a of [0, 2.1, 4.2]) line([L8(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.5, h), L8(x, y, h + 200)], 'rgba(70,64,58,0.9)', 1.2);
    ctx.beginPath(); ctx.ellipse(c[0], c[1], r, r * 0.5, 0, 0, 2 * PI); ctx.strokeStyle = '#2a2622'; ctx.lineWidth = 4; ctx.stroke(); ctx.strokeStyle = css(GOLD8.map(v => v * 0.7)); ctx.lineWidth = 1.2; ctx.stroke();
    for (let k = 0; k < 12; k++) { const a = k / 12 * 2 * PI, p = [c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r * 0.5], f = 1 + 0.2 * Math.sin(t * 10 + k); ell(p[0], p[1] - 4 * f, 2.2 * f, 3.6 * f); fs('rgba(255,190,90,0.95)'); }
    addLight(x, y - h * KT / COS, 0, 130, [1, 0.7, 0.4], 0.55); return; }
  // a column: plinth, fluted shaft with gold bands, a brazier, the capital lost in the dark
  const [x, y] = o.col, r = Hh.colR, h = Hh.colH, inner = x < X ? 1 : -1;
  ell(x + 6, y + 6, r * 1.6, r); fs('rgba(0,0,0,0.45)');
  q8([L8(x - r - 7, y, 0), L8(x + r + 7, y, 0), L8(x + r + 7, y, 18), L8(x - r - 7, y, 18)], css(ROCK8.map(v => v * 1.45)), '#111', 0.8);
  q8([L8(x - r - 3, y, 18), L8(x + r + 3, y, 18), L8(x + r + 3, y, 26), L8(x - r - 3, y, 26)], css(ROCK8.map(v => v * 1.7)), '#111', 0.6);
  const b1 = L8(x - r, y, 26), b2 = L8(x + r, y, 26), t1 = L8(x - r, y, h), t2 = L8(x + r, y, h);
  const g = ctx.createLinearGradient(b1[0], 0, b2[0], 0); g.addColorStop(0, '#4a4038'); g.addColorStop(inner > 0 ? 0.7 : 0.3, '#a8927a'); g.addColorStop(1, '#3a322b');
  q8([b1, b2, t2, t1], null); ctx.fillStyle = g; ctx.fill();
  for (let k = 1; k < 6; k++) { const u = -r + 2 * r * k / 6; line([L8(x + u, y, 26), L8(x + u, y, h)], 'rgba(30,24,20,0.35)', 0.8); }
  for (const z of [60, 66, 200, 206]) line([L8(x - r, y, z), L8(x + r, y, z)], css(GOLD8), 1.6);
  for (let k = 0; k < 4; k++) { const z = 90 + k * 22, p = L8(x, y, z); rect8(p[0] - 2, p[1] - 3, 4, 6, `rgba(255,170,70,${0.35 + 0.55 * sv('runes8', 1) * (0.6 + 0.4 * Math.sin(t * 2 + k + x * 0.1))})`); }
  const cap = L8(x, y, h); const fade = ctx.createLinearGradient(0, cap[1], 0, L8(x, y, h * 0.55)[1]); fade.addColorStop(0, 'rgba(14,11,9,1)'); fade.addColorStop(1, 'rgba(14,11,9,0)'); q8([b1, b2, t2, t1], null); ctx.fillStyle = fade; ctx.fill();
  const bz = L8(x + inner * (r + 6), y + 2, 120), f = 1 + 0.15 * Math.sin(t * 11 + x + y);                                     // brazier on its iron arm
  line([L8(x + inner * r, y, 112), bz], '#2a2622', 2); ell(bz[0], bz[1], 8, 3); fs('#2a2622');
  ell(bz[0], bz[1] - 6 * f, 6 * f, 9 * f); fs('rgba(255,150,50,0.95)'); ell(bz[0], bz[1] - 5 * f, 3, 4.5); fs('rgba(255,235,160,0.95)');
  addLight(x + inner * (r + 6), y + 2, 0, 95, [1, 0.58, 0.25], 0.85);
}
function drawThrone8(t) {
  const [x, y] = D8.hall.throne, Q = (dx, dy, z) => L8(x + dx, y + dy, z), ed = 'rgba(20,14,10,0.9)';
  for (let k = 0; k < 3; k++) { const w = 110 - k * 22, d = 70 - k * 14, z0 = k * 8, z1 = z0 + 8;                                // the dais, three steps
    q8([Q(-w, -d, z1), Q(w, -d, z1), Q(w, d, z1), Q(-w, d, z1)], css(SLAB.map(v => v * (1.05 + k * 0.06))), ed, 0.8);
    q8([Q(-w, d, z0), Q(w, d, z0), Q(w, d, z1), Q(-w, d, z1)], css(SLAB.map(v => v * 0.7)), ed, 0.8); }
  rect8(Q(-30, 0, 24)[0], Q(-30, -6, 24)[1], 60, 50, css(RED8.map(v => v * 1.3)));
  const z = 24;
  q8([Q(-26, -10, z), Q(26, -10, z), Q(26, -10, z + 120), Q(14, -10, z + 135), Q(0, -10, z + 142), Q(-14, -10, z + 135), Q(-26, -10, z + 120)], css(ROCK8.map(v => v * 1.6)), ed, 1.2);   // the high back
  q8([Q(-18, -9, z + 30), Q(18, -9, z + 30), Q(18, -9, z + 112), Q(0, -9, z + 124), Q(-18, -9, z + 112)], css(RED8.map(v => v * 1.2)), ed, 0.8);
  const sun = Q(0, -8, z + 90); ctx.beginPath(); ctx.arc(sun[0], sun[1], 9, 0, 2 * PI); ctx.strokeStyle = css(GOLD8); ctx.lineWidth = 2; ctx.stroke();
  for (let k = 0; k < 8; k++) { const a = k / 8 * 2 * PI; line([[sun[0] + Math.cos(a) * 11, sun[1] + Math.sin(a) * 11], [sun[0] + Math.cos(a) * 16, sun[1] + Math.sin(a) * 16]], css(GOLD8), 1.6); }
  q8([Q(-26, -10, z), Q(26, -10, z), Q(26, 14, z + 4), Q(-26, 14, z + 4)], css(ROCK8.map(v => v * 1.4)), ed, 0.8);                                // seat
  q8([Q(-22, -6, z + 4), Q(22, -6, z + 4), Q(22, 12, z + 8), Q(-22, 12, z + 8)], css(RED8.map(v => v * 1.6)), ed, 0.6);                             // cushion
  for (const s2 of [-1, 1]) { q8([Q(s2 * 26, -10, z), Q(s2 * 34, -10, z), Q(s2 * 34, 16, z + 28), Q(s2 * 26, 16, z + 28)], css(ROCK8.map(v => v * 1.5)), ed, 0.8);
    const g = Q(s2 * 30, 16, z + 30); ell(g[0], g[1], 4, 3); fs(css(GOLD8)); }
  for (const s2 of [-1, 1]) { const x2 = x + s2 * 90, y2 = y + 40, b = L8(x2, y2, 46), f = 1 + 0.15 * Math.sin(t * 9 + s2 * 3);                    // braziers by the dais
    q8([L8(x2 - 8, y2, 0), L8(x2 + 8, y2, 0), L8(x2 + 5, y2, 46), L8(x2 - 5, y2, 46)], '#3a332d', '#111', 0.8); ell(b[0], b[1], 11, 4); fs('#2a2420');
    ell(b[0], b[1] - 8 * f, 9 * f, 13 * f); fs('rgba(255,150,50,0.95)'); ell(b[0], b[1] - 6 * f, 4, 6); fs('rgba(255,235,160,0.95)'); addLight(x2, y2, 0, 120, [1, 0.58, 0.25], 0.9); }
}
function drawForge8(t) {
  const [x, y] = D8.hall.forge, Q = (dx, dy, z) => L8(x + dx, y + dy, z), ed = 'rgba(15,10,8,0.95)', beat = (t * 1.6) % 1;
  q8([Q(-80, -40, 0), Q(80, -40, 0), Q(60, -40, 150), Q(-60, -40, 150)], css(ROCK8.map(v => v * 1.3)), ed, 1.2);                               // the hood
  q8([Q(-60, -40, 150), Q(60, -40, 150), Q(24, -40, 330), Q(-24, -40, 330)], css(ROCK8.map(v => v * 1.1)), ed, 1);                           // chimney into the dark
  const fade = ctx.createLinearGradient(0, Q(0, -40, 330)[1], 0, Q(0, -40, 170)[1]); fade.addColorStop(0, 'rgba(14,11,9,1)'); fade.addColorStop(1, 'rgba(14,11,9,0)'); q8([Q(-60, -40, 150), Q(60, -40, 150), Q(24, -40, 330), Q(-24, -40, 330)], null); ctx.fillStyle = fade; ctx.fill();
  const mouth = [Q(-44, -38, 0), Q(44, -38, 0), Q(44, -38, 50)]; for (let k = 1; k < 10; k++) { const a = k / 10 * PI; mouth.push(Q(44 * Math.cos(a), -38, 50 + 30 * Math.sin(a))); } mouth.push(Q(-44, -38, 50));
  poly(mouth); const mg = ctx.createRadialGradient(Q(0, -38, 30)[0], Q(0, -38, 30)[1], 2, Q(0, -38, 30)[0], Q(0, -38, 30)[1], 60); mg.addColorStop(0, '#fff2b0'); mg.addColorStop(0.4, '#ffa030'); mg.addColorStop(1, '#a02a06'); ctx.fillStyle = mg; ctx.fill();
  for (let k = 0; k < 16; k++) { const age = (t * 0.9 + hash(k, 1)) % 1, p = Q((hash(k, 2) - 0.5) * 70, -36, 20 + age * 140); ell(p[0], p[1], 1.2); fs(`rgba(255,200,90,${1 - age})`); }
  addLight(x, y - 20, 0, 190, [1, 0.5, 0.15], 1);
  q8([Q(-14, 30, 0), Q(14, 30, 0), Q(10, 30, 16), Q(-10, 30, 16)], '#2a2622', '#000', 0.8);                                                // the anvil
  q8([Q(-20, 30, 16), Q(18, 30, 16), Q(26, 30, 22), Q(-14, 30, 24)], '#4a4a50', '#000', 0.8);
  const bar = Q(2, 30, 25); rect8(bar[0] - 9, bar[1] - 2, 18, 3, `rgba(255,${160 + 60 * (1 - beat)},60,1)`);
  if (beat < 0.25) for (let k = 0; k < 14; k++) { const a = -PI * hash(k, 7), r = beat * 4 * (20 + 25 * hash(k, 8)); ell(bar[0] + Math.cos(a) * r, bar[1] + Math.sin(a) * r * 0.7, 1.3); fs(`rgba(255,220,120,${1 - beat * 4})`); }
  addLight(x + 2, y + 30, 25, 60, [1, 0.7, 0.3], 0.6 + 0.4 * (beat < 0.2 ? 1 : 0));
  const crb = Q(60, 22, 0); ell(crb[0], crb[1], 14, 8); fs('#2a2420'); ell(crb[0], crb[1] - 2, 11, 6); fs('#ff9a30'); addLight(x + 60, y + 22, 4, 50, [1, 0.5, 0.15], 0.7);   // a crucible of molten iron
  for (const [dx, dy, ph] of [[-22, 38, 0], [26, 40, 0.5]]) { const bx = x + dx, by = y + dy, up = (beat + ph) % 1 < 0.5;                      // two smiths
    unit7('dwarf', bx, by, t, dx, { moving: false });
    const hp = L8(bx + (dx < 0 ? 6 : -6), by, up ? 26 : 16); line([L8(bx + (dx < 0 ? 3 : -3), by, 10), hp], '#5a3a1c', 1.4); rect8(hp[0] - 3, hp[1] - 2, 6, 4, '#555'); }
}
function drawHallWall(t) {
  const Hh = D8.hall, X = Hh.x, yW = Hh.y - Hh.n, H = Hh.wallH, F = Hh.fresco, fr = sv('fresco', 1);
  const Q = (u, v) => L8(X + u, yW, v);
  q8([Q(-900, 0), Q(900, 0), Q(900, H), Q(-900, H)], '#3a312a');
  for (let k = 0; k < 80; k++) { const u = (hash(k, 1) - 0.5) * 1700, v = H * hash(k, 2), p = Q(u, v); ell(p[0], p[1], 18 + 34 * hash(k, 3), 7 + 12 * hash(k, 4)); fs(`rgba(${60 + 22 * hash(k, 5)},${50 + 18 * hash(k, 5)},${42 + 14 * hash(k, 5)},0.7)`); }
  for (let v = 30; v < H; v += 46) line([Q(-900, v), Q(900, v)], 'rgba(20,16,12,0.35)', 1);                                                   // masonry courses
  for (let u = -880; u < 900; u += 70) for (let v = 0; v < H; v += 46) line([Q(u + (v / 46 % 2) * 35, v), Q(u + (v / 46 % 2) * 35, v + 46)], 'rgba(20,16,12,0.25)', 0.8);
  // the two giants carved in the wall, flanking the fresco
  for (const [gx] of Hh.giants) statue8(gx, yW + 2, 300, 0.8 * sv('runes8', 1));
  // the fresco, in a carved and gilded frame
  const [u0, u1, v0, v1] = F;
  q8([Q(u0 - 18, v0 - 18), Q(u1 + 18, v0 - 18), Q(u1 + 18, v1 + 30), Q(0, v1 + 54), Q(u0 - 18, v1 + 30)], css(ROCK8.map(v => v * 1.5)), '#110c08', 2);
  q8([Q(u0 - 8, v0 - 8), Q(u1 + 8, v0 - 8), Q(u1 + 8, v1 + 8), Q(u0 - 8, v1 + 8)], css(GOLD8.map(v => v * 0.85)), '#110c08', 1);
  ctx.save(); q8([Q(u0, v0), Q(u1, v0), Q(u1, v1), Q(u0, v1)], null); ctx.clip();
  const sky = ctx.createLinearGradient(0, Q(0, v1)[1], 0, Q(0, v0)[1]); sky.addColorStop(0, '#6a2e18'); sky.addColorStop(0.55, '#c8652e'); sky.addColorStop(1, '#f2b25a');
  ctx.fillStyle = sky; q8([Q(u0, v0), Q(u1, v0), Q(u1, v1), Q(u0, v1)], null); ctx.fill();
  q8([Q(u0, v0), Q(u0, v0 + 110), Q(-170, v0 + 170), Q(-80, v0 + 120), Q(20, v0 + 190), Q(120, v0 + 115), Q(200, v0 + 160), Q(u1, v0 + 95), Q(u1, v0)], '#5a3a26');   // the mountain
  const city = [[-215, 40], [-185, 72], [-155, 55], [-125, 98], [-95, 62], [-62, 84], [-28, 118], [8, 80], [42, 104], [78, 66], [112, 90], [148, 52], [182, 74], [214, 46]];
  for (const [u, hgt] of city) { q8([Q(u - 13, v0 + 4), Q(u + 13, v0 + 4), Q(u + 13, v0 + hgt), Q(u, v0 + hgt + 16), Q(u - 13, v0 + hgt)], '#2b1d14', '#120b07', 0.8);
    for (let k = 0; k < 3; k++) { const p = Q(u, v0 + 14 + k * (hgt / 4)); rect8(p[0] - 1.6, p[1] - 2.4, 3.2, 4.8, '#f0a848'); } }
  q8([Q(u0, v0), Q(u1, v0), Q(u1, v0 + 24), Q(u0, v0 + 24)], '#3a281c');
  for (let u = u0 + 10; u < u1; u += 22) q8([Q(u, v0 + 24), Q(u + 10, v0 + 24), Q(u + 10, v0 + 32), Q(u, v0 + 32)], '#3a281c');                 // battlements
  for (let k = 0; k < 30; k++) { const u = -225 + 450 * hash(k, 12), base = v0 + 20 + 70 * hash(k, 13), hh = 40 + 70 * hash(k, 14), fl = Math.sin(t * 3 + k) * 4;
    q8([Q(u - 11, base), Q(u + 11, base), Q(u + 3 + fl, base + hh), Q(u - 2, base + hh * 0.6)], `rgba(${225 + 30 * hash(k, 15)},${80 + 70 * hash(k, 16)},30,0.88)`); }
  const dx = 110, dz = v0 + 205, sw = Math.sin(t * 1.2) * 4, D = '#1e0f08';                                                               // the dragon
  q8([Q(dx - 20, dz - 8), Q(dx - 160, dz + 75 + sw), Q(dx - 120, dz + 32), Q(dx - 140, dz + 44 + sw), Q(dx - 76, dz + 10), Q(dx - 96, dz + 18), Q(dx - 30, dz - 2)], D, '#000', 1);
  q8([Q(dx + 20, dz - 8), Q(dx + 160, dz + 85 - sw), Q(dx + 122, dz + 36), Q(dx + 142, dz + 50 - sw), Q(dx + 80, dz + 10), Q(dx + 100, dz + 22), Q(dx + 30, dz - 2)], D, '#000', 1);
  for (const s2 of [-1, 1]) for (let k = 1; k < 4; k++) line([Q(dx + s2 * 24, dz), Q(dx + s2 * (40 + k * 30), dz + 20 + k * 16)], 'rgba(120,50,20,0.6)', 1);   // wing bones
  q8([Q(dx - 24, dz - 22), Q(dx + 24, dz - 22), Q(dx + 18, dz + 16), Q(dx - 18, dz + 16)], '#2a140a');
  line([Q(dx, dz + 12), Q(dx - 22, dz + 36), Q(dx - 52, dz + 32)], '#2a140a', 8); q8([Q(dx - 52, dz + 23), Q(dx - 78, dz + 26), Q(dx - 54, dz + 40)], '#2a140a');
  for (const s2 of [-1, 1]) line([Q(dx - 54, dz + 36), Q(dx - 50 + s2 * 4, dz + 48)], '#2a140a', 2);
  line([Q(dx, dz - 20), Q(dx + 34, dz - 54), Q(dx + 78, dz - 50), Q(dx + 92, dz - 60)], '#2a140a', 4);
  const ey = Q(dx - 62, dz + 32); ell(ey[0], ey[1], 2.2, 1.6); fs('#ffd040');
  const cone = [Q(dx - 76, dz + 28), Q(-150, v0 + 40), Q(-20, v0 + 30)]; poly(cone);
  const cg = ctx.createLinearGradient(cone[0][0], cone[0][1], cone[1][0], cone[1][1]); cg.addColorStop(0, 'rgba(255,245,180,0.95)'); cg.addColorStop(1, 'rgba(255,90,20,0.65)'); ctx.fillStyle = cg; ctx.fill();
  for (let k = 0; k < 40; k++) { const u = u0 + (u1 - u0) * hash(k, 20), v = v0 + (v1 - v0) * hash(k, 21); line([Q(u, v), Q(u + 14 * (hash(k, 22) - 0.5), v + 10 * (hash(k, 23) - 0.5)), Q(u + 20 * (hash(k, 24) - 0.5), v + 16 * (hash(k, 25) - 0.5))], 'rgba(30,18,10,0.4)', 0.7); }
  ctx.restore();
  for (let k = 0; k < 14; k++) { const u = u0 + (u1 - u0) * (k + 0.5) / 14, p = Q(u, v1 + 18); rect8(p[0] - 3, p[1] - 4, 6, 8, `rgba(255,170,70,${0.35 + 0.6 * sv('runes8', 1)})`); }   // a rune frieze over the frame
  if (fr < 1) { q8([Q(u0 - 20, v0 - 20), Q(u1 + 20, v0 - 20), Q(u1 + 20, v1 + 56), Q(u0 - 20, v1 + 56)], `rgba(10,7,5,${0.9 * (1 - fr)})`); }
  for (let k = 0; k < 6; k++) { const u = (k < 3 ? -1 : 1) * (u1 + 40 + (k % 3) * 0), v = 80 + (k % 3) * 90, lit = clamp(fr * 3 - (k % 3)), p = Q(u, v);   // torches either side of the fresco
    line([Q(u, v - 18), p], '#222', 2); if (lit > 0) { const f = 1 + 0.15 * Math.sin(t * 12 + k); ell(p[0], p[1] - 5 * f, 4 * f, 7 * f); fs(`rgba(255,160,60,${lit})`); addLight(X + u, yW + 4, 0, 120, [1, 0.6, 0.25], 0.7 * lit); } }
  if (fr > 0) { addLight(X - 60, yW + 20, 0, 300 * fr, [1, 0.7, 0.45], 0.45 * fr); }
}
function drawSkull8(t) {
  // a dragon skull in the rock (north-east corner), snout towards the hall, horns sweeping back into the stone
  const [x, y] = D8.hall.skull, gl = sv('skullGlow', 0), k = 0.85;
  ell(x + 20, y - 60, 210, 120); fs('#1d1814');
  for (let j = 0; j < 30; j++) { const a = PI + hash(j, 1) * PI, r = 130 + 80 * hash(j, 2), p = L8(x + Math.cos(a) * r, y - 30 + Math.sin(a) * r * 0.5, 10 + 60 * hash(j, 3)); ell(p[0], p[1], 20 + 22 * hash(j, 4), 10 + 9 * hash(j, 5)); fs(`rgba(${54 + 18 * hash(j, 6)},${46 + 14 * hash(j, 6)},${40 + 12 * hash(j, 6)},1)`); }
  const Z = (dx, dy, h) => L8(x + dx * k, y + dy * k, h * k);
  const top = (u) => 58 - 30 * u, half = (u) => u < 0.35 ? 78 - 20 * (u / 0.35) : 58 - 34 * ((u - 0.35) / 0.65), yy = (u) => -90 + 200 * u;
  for (const sd of [-1, 1]) { const pts = []; for (let j = 0; j <= 14; j++) { const u = j / 14; pts.push(Z(sd * (60 + 60 * u + 20 * Math.sin(u * 3)), -80 - 110 * u, 60 + 70 * Math.sin(u * 2.2))); }
    for (let j = 0; j < pts.length - 1; j++) line([pts[j], pts[j + 1]], css(shade(BONE, 0.7 + 0.25 * (j / 14))), (12 - j * 0.7) * k); }
  q8([Z(-40, yy(0.45), 0), Z(40, yy(0.45), 0), Z(22, yy(1.06), 0), Z(-22, yy(1.06), 0)], css(shade(BONE, 0.55)), '#1c140c', 1);
  for (let j = 0; j <= 10; j++) { const u = 0.5 + 0.5 * j / 10, w = half(u) * 0.62; for (const sd of [-1, 1]) { const p = Z(sd * w, yy(u), 2); q8([[p[0] - 2, p[1]], [p[0] + 2, p[1]], [p[0], p[1] - 8]], css(shade(BONE, 1.1)), '#2a2016', 0.5); } }
  const N = 16, L = [], R = [];
  for (let j = 0; j <= N; j++) { const u = j / N; L.push([-half(u), yy(u), top(u)]); R.push([half(u), yy(u), top(u)]); }
  for (const [side, k0] of [[L, 0.75], [R, 0.55]]) for (let j = 0; j < N; j++) { const a = side[j], b = side[j + 1]; q8([Z(a[0], a[1], 8), Z(b[0], b[1], 8), Z(b[0], b[1], b[2]), Z(a[0], a[1], a[2])], css(shade(BONE, k0 + 0.1 * (j / N))), '#2a2016', 0.5); }
  q8([Z(-half(1), yy(1), 8), Z(half(1), yy(1), 8), Z(half(1), yy(1), top(1)), Z(-half(1), yy(1), top(1))], css(shade(BONE, 0.9)), '#2a2016', 0.8);
  for (let j = 0; j <= 12; j++) { const u = 0.45 + 0.55 * j / 12; for (const sd of [-1, 1]) { const p = Z(sd * half(u), yy(u), 9); q8([[p[0] - 2.2, p[1]], [p[0] + 2.2, p[1]], [p[0], p[1] + 7 + 3 * (j % 2)]], css(shade(BONE, 1.15)), '#2a2016', 0.5); } }
  for (const sd of [-1, 1]) { const p = Z(sd * half(0.9) * 0.6, yy(1), 10); q8([[p[0] - 3, p[1]], [p[0] + 3, p[1]], [p[0], p[1] + 14]], css(shade(BONE, 1.2)), '#2a2016', 0.6); }
  poly([...L.map(([a, b, h]) => Z(a, b, h)), ...R.slice().reverse().map(([a, b, h]) => Z(a, b, h))]);
  const g = ctx.createLinearGradient(Z(-70, 0, 60)[0], 0, Z(70, 0, 60)[0], 0); g.addColorStop(0, css(shade(BONE, 1.08))); g.addColorStop(1, css(shade(BONE, 0.72))); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = '#2a2016'; ctx.lineWidth = 1.2; ctx.stroke();
  line([Z(0, yy(0.05), top(0.05) + 4), Z(0, yy(0.95), top(0.95) + 2)], 'rgba(120,100,70,0.6)', 1.6);
  for (const sd of [-1, 1]) {
    const e = Z(sd * 42, yy(0.3), top(0.3)); ctx.beginPath(); ctx.ellipse(e[0], e[1], 15 * k, 10 * k, sd * 0.4, 0, 2 * PI); ctx.fillStyle = '#0c0806'; ctx.fill();
    ctx.beginPath(); ctx.ellipse(e[0], e[1] - 4, 17 * k, 11 * k, sd * 0.4, PI * 1.05, PI * 1.95); ctx.strokeStyle = css(shade(BONE, 1.15)); ctx.lineWidth = 3; ctx.stroke();
    if (gl > 0) { const gg = ctx.createRadialGradient(e[0], e[1], 0, e[0], e[1], 18); gg.addColorStop(0, `rgba(255,70,20,${0.95 * gl})`); gg.addColorStop(1, 'rgba(255,60,20,0)'); ctx.fillStyle = gg; ctx.fillRect(e[0] - 18, e[1] - 18, 36, 36); addLight(x + sd * 36, y - 70, 0, 70, [1, 0.25, 0.1], gl); }
    const n = Z(sd * 12, yy(0.9), top(0.9)); ctx.beginPath(); ctx.ellipse(n[0], n[1], 4.4, 2.6, sd * 0.5, 0, 2 * PI); ctx.fillStyle = '#120c08'; ctx.fill();
  }
  for (let j = 0; j < 7; j++) line([Z(-40 + 13 * j, yy(0.12 + 0.05 * (j % 3)), top(0.1)), Z(-34 + 13 * j + 6 * hash(j, 3), yy(0.22 + 0.04 * (j % 2)), top(0.2)), Z(-30 + 13 * j, yy(0.3), top(0.3))], 'rgba(60,45,30,0.55)', 0.8);
  for (let j = 0; j < 12; j++) { const u = -0.5 + hash(j, 31), p = L8(x + u * 190, y - 100 - 30 * hash(j, 32), 40 + 40 * hash(j, 33)); ell(p[0], p[1], 24 + 18 * hash(j, 34), 12 + 8 * hash(j, 35)); fs(`rgba(${50 + 16 * hash(j, 36)},${44 + 12 * hash(j, 36)},${38 + 10 * hash(j, 36)},1)`); }
  addLight(x - 60, y + 60, 0, 90, [1, 0.6, 0.3], 0.2);
}

// ---------------------------------------------------------------- units: librarians, the guild banner, the old book carried
function unit8(kind, x, y, t, i, extra) {
  if (kind === 'scholar') {
    const rb = extra.robe || [[0.30, 0.22, 0.14], [0.22, 0.30, 0.22], [0.36, 0.28, 0.40]][i % 3], k = 1.15, bob = extra.moving ? Math.abs(Math.sin(t * 7 + i)) : 0;
    ell(x + 1.5, y + 1.5, 4.5, 2.8); fs('rgba(0,0,0,0.35)');
    poly([P(x - 4 * k, y, 0), P(x + 4 * k, y, 0), P(x + 2.4 * k, y, 9 * k + bob), P(x - 2.4 * k, y, 9 * k + bob)]); fs(css(rb), css(shade(rb, 0.5)), 0.6);
    const hp = P(x, y, 11.5 * k + bob); ell(hp[0], hp[1], 2.4 * k, 2.4 * k); fs(css([0.9, 0.72, 0.56]), css([0.3, 0.18, 0.1]), 0.5);
    ell(hp[0], hp[1] - 1.4 * k, 2.6 * k, 1.6 * k); fs(css(extra.hair || [0.25, 0.17, 0.10]));
    line([[hp[0] - 1.8, hp[1] + 0.2], [hp[0] + 1.8, hp[1] + 0.2]], 'rgba(30,30,30,0.9)', 0.6);                                   // spectacles
    const bk = P(x + 3 * k, y + 1, 6 * k + bob); rrect(bk[0] - 2.4, bk[1] - 1.6, 4.8, 3.2, 0.6); fs(css(extra.bookCol || [0.55, 0.15, 0.10]), '#200', 0.4);
    if (extra.lantern) { const lp = P(x - 3.4 * k, y, 7 * k); ell(lp[0], lp[1], 1.4, 1.8); fs('rgba(255,210,120,1)'); addLight(x - 3, y, 7, 22, [1, 0.8, 0.45], 0.9); }
    return true;
  }
  if (kind === 'gbanner') {
    const b = P(x, y, 0), tp = P(x, y, 32), wv = 2 * Math.sin(t * 4 + i);
    line([b, tp], css([0.35, 0.24, 0.12]), 1.6);
    poly([tp, P(x + 17, y + wv * 0.3, 31), P(x + 17, y + wv * 0.3, 19), P(x, y, 20)]); fs(css([0.14, 0.18, 0.40]), '#0a0c1e', 0.6);
    const c = P(x + 8.5, y + wv * 0.15, 25.5); ell(c[0] - 2.4, c[1], 2.6, 1.8); fs('#f4ead0'); ell(c[0] + 2.4, c[1], 2.6, 1.8); fs('#f4ead0'); line([[c[0], c[1] - 1.8], [c[0], c[1] + 1.8]], '#8a6a30', 0.6);
    return true;
  }
  if (kind === 'tome') {                                                                         // the old book, glowing
    const p = P(x, y, extra.z ?? 10), gl = 0.7 + 0.3 * Math.sin(t * 3);
    const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 18); g.addColorStop(0, `rgba(255,200,100,${0.7 * gl})`); g.addColorStop(1, 'rgba(255,200,100,0)'); ctx.fillStyle = g; ctx.fillRect(p[0] - 18, p[1] - 18, 36, 36);
    rrect(p[0] - 4, p[1] - 3, 8, 6, 0.8); fs(css([0.45, 0.12, 0.08]), '#2a0805', 0.6); line([[p[0] - 3, p[1] - 1], [p[0] + 3, p[1] - 1]], css(BRASS), 0.6);
    addLight(x, y, extra.z ?? 10, 30, [1, 0.75, 0.4], 0.8);
    return true;
  }
  return false;
}
