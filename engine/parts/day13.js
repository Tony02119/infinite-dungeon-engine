// =================================================================== Day 13 additions (11 Nov 2026)
// THE SCHOOL OF MAGIC, east of the walls, built by the dwarves: a moat, a curtain wall of pale stone with 12 round towers and blue
// conical roofs, a great gatehouse with a drawbridge, the great hall with a dome of glass, seven spires (the great spire with a crystal),
// stone bridges between the spires, two wings, a court with a rune circle. Built in order by ST.build13 (0..1) with scaffolds.
// The old wizard, students, spells of fire and ice. The school of the elves inside the great tree (interior set at x 50,000).
let D13 = null;
const STONE13 = [0.86, 0.83, 0.76], STONED13 = [0.52, 0.49, 0.44], ROOF13 = [0.20, 0.30, 0.58], ROOFD13 = [0.10, 0.15, 0.32], GOLD13 = [0.96, 0.78, 0.30], GLASS13 = [0.55, 0.85, 0.95];
function day13Data() {
  if (!D13) return;
  const d12 = C3.day12_count || 0;
  for (const h of H3) if (d12 && h.n - 5000 >= d12) { h.day = 13; h.k13 = h.n - 5000 - d12; }
  const S = D13.school; S.byId = {}; for (const s of S.spires) S.byId[s.id] = s;
}
function bf13(id) { const o = D13.school.order[id] ?? 0; return clamp((sv('build13', 1) - o) / 0.14); }   // build fraction of a piece
function win13(x, y, z, w, h, lit) {                                                     // an arched window
  const a = L8(x - w / 2, y, z), b = L8(x + w / 2, y, z + h);
  ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(a[0], b[1] + w / 2); ctx.quadraticCurveTo((a[0] + b[0]) / 2, b[1] - w * 0.2, b[0], b[1] + w / 2); ctx.lineTo(b[0], a[1]); ctx.closePath();
  fs(lit ? 'rgba(255,214,130,1)' : 'rgba(40,52,70,1)', 'rgba(60,54,46,0.9)', 0.6);
}
function scaffold13(x0, y, x1, z, f) {                                                  // wooden scaffold in front of a rising face
  if (f <= 0 || f >= 1) return;
  const n = Math.max(2, Math.round((x1 - x0) / 18)); const top = z + 14;
  for (let k = 0; k <= n; k++) { const x = lerp(x0, x1, k / n); line([L8(x, y + 3, 0), L8(x, y + 3, top)], 'rgba(120,88,52,0.95)', 1.4); }
  for (let zz = 12; zz < top; zz += 14) line([L8(x0, y + 3, zz), L8(x1, y + 3, zz)], 'rgba(140,104,62,0.95)', 1.2);
  line([L8(x0, y + 3, 0), L8(x1, y + 3, top)], 'rgba(120,88,52,0.7)', 0.9);
}
// ---------------------------------------------------------------- ground: moat, avenue, inner lawns and paving, court, rune circle, the new houses' road
function drawGround13(t, box) {
  if (!D13) return;
  const S = D13.school, X = S.x, Y = S.y, M = S.moat, n = ST.night;
  if (inBox(X, Y, box, 900)) {
    ell(X, Y, M.rx + 120, M.ry + 110); fs('#5f7a3c');
    ell(X, Y, M.rx + 70, M.ry + 64); fs('#6a8542');
    const [ax, ay] = S.avenue[0]; line([[X, ay - 80], [X, S.avenue[1][1]]], 'rgba(150,142,120,1)', 30); line([[X, ay - 80], [X, S.avenue[1][1]]], 'rgba(196,190,170,1)', 22);
    ell(X, Y, M.rx + M.w / 2, M.ry + M.w / 2); fs('#3e5a3a');
    ell(X, Y, M.rx + M.w / 2 - 4, M.ry + M.w / 2 - 4); fs('#2a6a80');
    ell(X, Y, M.rx - M.w / 2, M.ry - M.w / 2); fs('#6a8542');
    for (let k = 0; k < 60; k++) { const a = k / 60 * 2 * PI + 0.05, rx = M.rx + (hash(k, 801) - 0.5) * M.w * 0.6, ry = M.ry + (hash(k, 801) - 0.5) * M.w * 0.6; line([[X + Math.cos(a) * rx - 8, Y + Math.sin(a) * ry], [X + Math.cos(a) * rx + 8, Y + Math.sin(a) * ry]], 'rgba(170,220,235,0.35)', 1.2); }
    // inside the wall: pale paving and lawns
    const RW = S.rw; ell(X, Y, RW - 10, RW * 0.82 - 10); fs('#c9c2ae');
    for (const [lx, ly, rx, ry] of [[X - 250, Y + 200, 100, 70], [X + 250, Y + 200, 100, 70], [X - 280, Y - 180, 70, 90], [X + 280, Y - 180, 70, 90]]) { ell(lx, ly, rx, ry); fs('#6f8f46', 'rgba(150,140,110,1)', 3); for (let k = 0; k < 8; k++) { const a = hash(k, lx) * 2 * PI, r = Math.sqrt(hash(k, ly)) * 0.7; ell(lx + Math.cos(a) * rx * r, ly + Math.sin(a) * ry * r, 9, 7); fs(['rgba(240,120,150,0.9)', 'rgba(250,220,90,0.9)', 'rgba(170,140,240,0.9)'][k % 3]); } }
    for (let gx = -RW; gx < RW; gx += 26) line([[X + gx, Y - RW], [X + gx, Y + RW]], 'rgba(150,142,124,0.35)', 0.8);
    for (let gy = -RW; gy < RW; gy += 26) line([[X - RW, Y + gy], [X + RW, Y + gy]], 'rgba(150,142,124,0.35)', 0.8);
    // the court and its rune circle
    const C = S.court; ell(C.x, C.y, C.r + 30, C.r * 0.9 + 26); fs('#d8d2bd', 'rgba(140,132,110,1)', 3);
    const glow = 0.55 + 0.45 * Math.sin(t * 2.2), rc = `rgba(${n > 0.3 ? 130 : 90},${n > 0.3 ? 220 : 170},255,${0.55 + 0.4 * glow})`;
    for (const r of [C.r, C.r * 0.8, C.r * 0.38]) { ell(C.x, C.y, r, r * 0.9); fs(null, rc, 2.2); }
    for (let k = 0; k < 6; k++) { const a = k / 6 * 2 * PI + t * 0.2, b = a + 2 * PI / 3 * 2; line([[C.x + Math.cos(a) * C.r * 0.8, C.y + Math.sin(a) * C.r * 0.72], [C.x + Math.cos(b) * C.r * 0.8, C.y + Math.sin(b) * C.r * 0.72]], rc, 1.4); }
    for (let k = 0; k < 16; k++) { const a = k / 16 * 2 * PI - t * 0.15, x = C.x + Math.cos(a) * C.r * 0.9, y = C.y + Math.sin(a) * C.r * 0.81; ctx.save(); ctx.translate(x, y); ctx.rotate(a); line([[-3, -2], [3, -2], [0, 3], [-3, -2]], rc, 1); ctx.restore(); }
    addLight(C.x, C.y, 2, C.r * 1.4, [0.55, 0.85, 1], 0.5 * glow);
    // forges of the dwarves (fire on the ground while building)
    const fr = sv('forge13', 0);
    if (fr > 0) for (const [fx, fy] of S.forges) { ell(fx, fy, 16, 10); fs('#2a1a12'); const f = 0.8 + 0.2 * Math.sin(t * 9 + fx); ell(fx, fy, 11 * f, 7 * f); fs(`rgba(255,${120 + 40 * f},40,${fr})`); ell(fx, fy, 5, 3); fs(`rgba(255,240,180,${fr})`); addLight(fx, fy, 6, 80, [1, 0.5, 0.15], 0.9 * fr); }
    // foundations (the plan drawn on the ground before the build)
    if (sv('build13', 1) < 0.05) { ell(X, Y, RW, RW * 0.82); fs(null, 'rgba(120,96,60,0.9)', 4); const H = S.hall; ctx.strokeStyle = 'rgba(120,96,60,0.9)'; ctx.lineWidth = 3; ctx.strokeRect(H.x0, H.y0, H.x1 - H.x0, H.y1 - H.y0); for (const s of S.spires) { ell(s.x, s.y, s.r, s.r); fs(null, 'rgba(120,96,60,0.9)', 3); } }
  }
  if (D13.elfschool && inBox(D13.elfschool.x, D13.elfschool.y, box, 1200)) drawElfSchoolFloor13(t, box);
}
// ---------------------------------------------------------------- tall things
function draws13(box, draw) {
  if (!D13) return;
  const S = D13.school;
  if (inBox(S.x, S.y - 200, box, 1100)) {
    const T = S.towers, n = T.length;
    for (let k = 0; k < n; k++) { const a = T[k], b = T[(k + 1) % n]; if (k === n - 1) { draw.push([S.gate.y - 6, 38, { wseg: [a, { x: S.gate.x + S.gate.w / 2 + S.gate.tr * 0.7, y: S.gate.y + 4 }], id: `t${k}` }]); draw.push([S.gate.y - 6, 38, { wseg: [{ x: S.gate.x - S.gate.w / 2 - S.gate.tr * 0.7, y: S.gate.y + 4 }, b], id: `t${(k + 1) % n}` }]); continue; }
      draw.push([(a.y + b.y) / 2 + (a.y + b.y < 2 * S.y ? -40 : 0), 38, { wseg: [a, b], id: `t${k}` }]); }
    for (const tw of T) draw.push([tw.y + tw.r * 0.5, 38, { tower: tw }]);
    draw.push([S.gate.y + 4, 38, 'gate']);
    draw.push([S.hall.y1, 38, 'hall']);
    for (const s of S.spires) draw.push([s.y + s.r * 0.5, 38, { spire: s }]);
    for (const w of S.wings) draw.push([w.y1, 38, { wing: w }]);
    S.bridges.forEach((b, i) => { const a = S.byId[b[0]], c = S.byId[b[1]]; draw.push([Math.max(a.y, c.y) + 30, 38, { bridge: b, i }]); });
    if (sv('fire13', 0) > 0 || sv('ice13', 0) > 0) draw.push([S.court.y + 60, 38, 'spell']);
    const b13 = sv('build13', 1); if (b13 > 0.01 && b13 < 0.97) for (const c of CRANES13) draw.push([S.y + c[1] + 2, 38, { crane: c }]);
  }
  const E = D13.elfschool;
  if (E && inBox(E.x, E.y, box, 900)) { draw.push([E.y - E.r - 2, 39, 'ewall']); draw.push([E.heart.y + 2, 39, 'heart']); }
}
function drawPart13(o, t) {
  if (o === 'gate') return drawGate13(t);
  if (o === 'hall') return drawHall13(t);
  if (o === 'spell') return drawSpells13(t);
  if (o === 'ewall') return drawElfWall13(t);
  if (o === 'heart') return drawElfHeart13(t);
  if (o.wseg) return drawWallSeg13(o.wseg[0], o.wseg[1], bf13(o.id), t);
  if (o.tower) return drawTower13(o.tower, bf13(`t${o.tower.k}`), t, false);
  if (o.spire) return drawTower13(o.spire, bf13(o.spire.id), t, true);
  if (o.wing) return drawWing13(o.wing, bf13(o.wing.id), t);
  if (o.crane) return drawCrane13(o.crane, t);
  if (o.bridge) return drawBridge13(o.bridge, bf13(`b${o.i}`), t);
}
// ---------------------------------------------------------------- the curtain wall
function drawWallSeg13(a, b, f, t) {
  if (f <= 0) return;
  const S = D13.school, H = S.wall_h * f, th = 16, dx = b.x - a.x, dy = b.y - a.y, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
  let nx = -uy, ny = ux; if (((a.x + b.x) / 2 - S.x) * nx + ((a.y + b.y) / 2 - S.y) * ny < 0) { nx = -nx; ny = -ny; }        // n points outward
  const o0 = [a.x + nx * th / 2, a.y + ny * th / 2], o1 = [b.x + nx * th / 2, b.y + ny * th / 2], i0 = [a.x - nx * th / 2, a.y - ny * th / 2], i1 = [b.x - nx * th / 2, b.y - ny * th / 2];
  const face = (p, q, shade) => { q8([L8(p[0], p[1], 0), L8(q[0], q[1], 0), L8(q[0], q[1], H), L8(p[0], p[1], H)], css(STONE13.map(v => v * shade)), 'rgba(60,54,46,0.9)', 0.9);
    for (let z = 12; z < H - 4; z += 12) line([L8(p[0], p[1], z), L8(q[0], q[1], z)], 'rgba(120,112,98,0.35)', 0.7); };
  const outerFront = ny > 0;
  if (outerFront) { face(i0, i1, 0.72); q8([L8(o0[0], o0[1], H), L8(o1[0], o1[1], H), L8(i1[0], i1[1], H), L8(i0[0], i0[1], H)], css(STONE13.map(v => v * 1.05)), 'rgba(60,54,46,0.8)', 0.6); face(o0, o1, 0.9 + 0.1 * Math.abs(ux)); }
  else { face(o0, o1, 0.7); q8([L8(o0[0], o0[1], H), L8(o1[0], o1[1], H), L8(i1[0], i1[1], H), L8(i0[0], i0[1], H)], css(STONE13.map(v => v * 1.05)), 'rgba(60,54,46,0.8)', 0.6); face(i0, i1, 0.82); }
  if (f > 0.98) { const front = outerFront ? o0 : i0, front1 = outerFront ? o1 : i1, n = Math.floor(L / 9);                  // crenellations on the front edge
    for (let k = 0; k < n; k += 2) { const u0 = k / n, u1 = (k + 1) / n, p = [lerp(front[0], front1[0], u0), lerp(front[1], front1[1], u0)], q = [lerp(front[0], front1[0], u1), lerp(front[1], front1[1], u1)];
      q8([L8(p[0], p[1], H), L8(q[0], q[1], H), L8(q[0], q[1], H + 7), L8(p[0], p[1], H + 7)], css(STONE13.map(v => v * 0.95)), 'rgba(60,54,46,0.9)', 0.6); }
    if (outerFront) for (let k = 1; k < 4; k++) { const u = k / 4; win13(lerp(o0[0], o1[0], u), lerp(o0[1], o1[1], u), H * 0.55, 4, 8, ST.night > 0.25); } }
  scaffold13(Math.min(a.x, b.x), Math.max(a.y, b.y), Math.max(a.x, b.x), H, f);
}
// ---------------------------------------------------------------- round towers and spires
function drawTower13(s, f, t, spire) {
  if (f <= 0) return;
  const { x, y, r } = s, H = s.h * f, n = ST.night;
  ell(x + r * 0.6, y + r * 0.4, r * 1.25, r * 0.9); fs('rgba(0,0,0,0.28)');
  const b = L8(x, y, 0), tp = L8(x, y, H);
  ell(b[0], b[1], r, r); fs(css(STONE13.map(v => v * 0.7)));
  const g = ctx.createLinearGradient(b[0] - r, 0, b[0] + r, 0); g.addColorStop(0, css(STONE13.map(v => v * 1.04))); g.addColorStop(0.45, css(STONE13)); g.addColorStop(1, css(STONE13.map(v => v * 0.55)));
  ctx.fillStyle = g; ctx.fillRect(b[0] - r, tp[1], 2 * r, b[1] - tp[1]);
  for (let z = 14; z < H; z += 14) { ctx.beginPath(); ctx.ellipse(b[0], L8(x, y, z)[1], r, r, 0, 0, PI); ctx.strokeStyle = 'rgba(110,102,88,0.35)'; ctx.lineWidth = 0.7; ctx.stroke(); }
  if (f >= 1) { const rows = Math.floor(s.h / 46); for (let k = 1; k <= rows; k++) { const z = k * 46 - 20; win13(x, y + r, z, r * 0.26, r * 0.5, n > 0.25 && hash(k, x) > 0.3); if (n > 0.25 && hash(k, x) > 0.3 && k % 2) addLight(x, y + r, z, 40, [1, 0.8, 0.45], 0.5); } }
  ell(tp[0], tp[1], r, r); fs(css(STONE13.map(v => v * 1.08)), 'rgba(60,54,46,0.8)', 0.6);
  if (f < 1) { scaffold13(x - r, y + r, x + r, H, f); if (f > 0.05) { const p = L8(x, y + r, H); dustAt(p[0], p[1], 8, 0.5, (x | 0) + (H | 0)); } return; }
  // a ring of corbels and battlements, then the conical roof
  for (let k = 0; k < 10; k++) { const a = PI * (0.05 + 0.9 * k / 9), cx = x + Math.cos(a) * r * 1.08, cy = y + Math.sin(a) * r * 1.08; q8([L8(cx - 2.6, cy, H), L8(cx + 2.6, cy, H), L8(cx + 2.6, cy, H + 7), L8(cx - 2.6, cy, H + 7)], css(STONE13.map(v => v * 0.92)), 'rgba(60,54,46,0.8)', 0.5); }
  const R = r * 1.18, rh = s.roof || r * 2.6, base = L8(x, y, H + 6), apex = L8(x, y, H + 6 + rh);
  ell(base[0], base[1], R, R); fs(css(ROOFD13));
  poly([[base[0] - R, base[1]], [apex[0], apex[1]], [base[0] + R, base[1]]]); const rg = ctx.createLinearGradient(base[0] - R, 0, base[0] + R, 0); rg.addColorStop(0, css(ROOF13.map(v => v * 1.35))); rg.addColorStop(0.5, css(ROOF13)); rg.addColorStop(1, css(ROOFD13)); ctx.fillStyle = rg; ctx.fill();
  ctx.beginPath(); ctx.ellipse(base[0], base[1], R, R, 0, 0, PI); fs(css(ROOF13.map(v => v * 0.9)), css(ROOFD13), 0.8);
  for (let k = 1; k < 4; k++) { const z = H + 6 + rh * k / 4, w = R * (1 - k / 4), p = L8(x, y, z); ctx.beginPath(); ctx.ellipse(p[0], p[1], w, w, 0, 0, PI); ctx.strokeStyle = 'rgba(10,20,50,0.4)'; ctx.lineWidth = 0.8; ctx.stroke(); }
  line([[apex[0], apex[1]], [apex[0], apex[1] - 10]], css(GOLD13), 1.6); ell(apex[0], apex[1] - 11, 2, 2); fs(css(GOLD13));
  if (spire && s.id !== 'great') { const fl = Math.sin(t * 2 + x) * 3; poly([[apex[0], apex[1] - 10], [apex[0] + 14 + fl, apex[1] - 7], [apex[0], apex[1] - 3]]); fs('rgba(40,70,160,1)'); }
  if (s.crystal) { const gl = 0.7 + 0.3 * Math.sin(t * 2.4) + 0.8 * sv('flare13', 0), c = [apex[0], apex[1] - 22];
    poly([[c[0], c[1] - 16], [c[0] + 7, c[1]], [c[0], c[1] + 10], [c[0] - 7, c[1]]]); fs(`rgba(170,240,255,${Math.min(1, 0.6 + 0.3 * gl)})`, 'rgba(255,255,255,0.95)', 1);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const cg = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], 40 + 60 * sv('flare13', 0)); cg.addColorStop(0, `rgba(150,230,255,${0.45 * gl})`); cg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = cg; ctx.fillRect(c[0] - 110, c[1] - 110, 220, 220); ctx.restore();
    addLight(x, y, s.h + rh + 30, 160 + 260 * sv('flare13', 0), [0.6, 0.9, 1], 0.8 * gl); }
}
// ---------------------------------------------------------------- the gatehouse and drawbridge
function drawGate13(t) {
  const G = D13.school.gate, f = bf13('gate'); if (f <= 0) return;
  const { x, y, w } = G, H = G.h * f;
  const M = D13.school.moat; const by0 = y + 14, by1 = D13.school.y + M.ry + M.w;                                         // the drawbridge over the moat
  q8([L8(x - w * 0.42, by0, 0), L8(x + w * 0.42, by0, 0), L8(x + w * 0.42, by1, 0), L8(x - w * 0.42, by1, 0)], '#8a6640', '#3a2814', 1);
  for (let yy = by0 + 6; yy < by1; yy += 6) line([[x - w * 0.42, yy], [x + w * 0.42, yy]], 'rgba(60,40,20,0.6)', 0.8);
  for (const sd of [-1, 1]) line([L8(x + sd * w * 0.42, by0, 40 * f), L8(x + sd * w * 0.42, by1, 2)], '#3a3a40', 1.2);
  // the gate block between the two towers
  q8([L8(x - w / 2, y, 0), L8(x + w / 2, y, 0), L8(x + w / 2, y, H), L8(x - w / 2, y, H)], css(STONE13.map(v => v * 0.95)), 'rgba(60,54,46,0.9)', 1);
  const a0 = L8(x - w * 0.3, y, 0), a1 = L8(x + w * 0.3, y, 52 * f); ctx.beginPath(); ctx.moveTo(a0[0], a0[1]); ctx.lineTo(a0[0], a1[1] + w * 0.3); ctx.quadraticCurveTo(x, a1[1] - w * 0.15, a1[0], a1[1] + w * 0.3); ctx.lineTo(a1[0], a0[1]); ctx.closePath(); fs('#1a1410');
  if (f >= 1) { for (let k = -3; k <= 3; k++) line([[x + k * w * 0.08, a1[1] + 6], [x + k * w * 0.08, a0[1] - 18]], 'rgba(60,60,66,0.9)', 1.1); line([[a0[0], a0[1] - 18], [a1[0], a0[1] - 18]], 'rgba(60,60,66,0.9)', 1.1);
    const bn = L8(x, y + 0.5, H - 8); poly([[bn[0] - 14, bn[1]], [bn[0] + 14, bn[1]], [bn[0] + 14, bn[1] + 30], [bn[0], bn[1] + 38], [bn[0] - 14, bn[1] + 30]]); fs('rgba(30,50,130,1)', css(GOLD13), 1.2);
    const st = [bn[0], bn[1] + 16]; ctx.beginPath(); for (let k = 0; k < 10; k++) { const a = -PI / 2 + k * PI / 5, rr = k % 2 ? 4 : 9; ctx.lineTo(st[0] + Math.cos(a) * rr, st[1] + Math.sin(a) * rr); } ctx.closePath(); fs(css(GOLD13));
    for (let k = 0; k < 7; k++) { const cx = x - w / 2 + (k + 0.5) * w / 7; if (k % 2) continue; q8([L8(cx - 3.5, y, H), L8(cx + 3.5, y, H), L8(cx + 3.5, y, H + 8), L8(cx - 3.5, y, H + 8)], css(STONE13), 'rgba(60,54,46,0.9)', 0.6); } }
  scaffold13(x - w / 2, y, x + w / 2, H, f);
  for (const sd of [-1, 1]) drawTower13({ x: x + sd * (w / 2 + G.tr * 0.7), y: y + 4, r: G.tr, h: G.th, roof: 96, k: 99 }, f, t, false);
}
// ---------------------------------------------------------------- the great hall and its dome of glass
function drawHall13(t) {
  const Hl = D13.school.hall, f = bf13('hall'); if (f <= 0) return;
  const H = Hl.h * f, n = ST.night, { x0, x1, y0, y1 } = Hl, ym = (y0 + y1) / 2;
  q8([L8(x0, y1, 0), L8(x1, y1, 0), L8(x1, y1, H), L8(x0, y1, H)], css(STONE13.map(v => v * 0.96)), 'rgba(60,54,46,0.9)', 1.2);
  for (let z = 14; z < H; z += 14) line([L8(x0, y1, z), L8(x1, y1, z)], 'rgba(120,112,98,0.3)', 0.7);
  if (f >= 1) {
    for (let k = 0; k < 9; k++) { const x = lerp(x0 + 18, x1 - 18, k / 8); q8([L8(x - 4, y1 + 1, 0), L8(x + 4, y1 + 1, 0), L8(x + 4, y1 + 1, H), L8(x - 4, y1 + 1, H)], css(STONE13.map(v => v * 1.06)), 'rgba(60,54,46,0.7)', 0.5); }   // buttresses
    for (let k = 0; k < 8; k++) { const x = lerp(x0 + 18, x1 - 18, (k + 0.5) / 8); win13(x, y1 + 1, 30, 11, 40, n > 0.2); if (n > 0.2 && k % 2) addLight(x, y1 + 10, 40, 70, [1, 0.8, 0.45], 0.6); }
    const dx = (x0 + x1) / 2, d0 = L8(dx - 18, y1 + 1, 0), d1 = L8(dx + 18, y1 + 1, 46);                                                // the great door
    ctx.beginPath(); ctx.moveTo(d0[0], d0[1]); ctx.lineTo(d0[0], d1[1] + 18); ctx.quadraticCurveTo(dx, d1[1] - 8, d1[0], d1[1] + 18); ctx.lineTo(d1[0], d0[1]); ctx.closePath(); fs('#5a3a20', css(GOLD13), 1.4);
    const rr = L8(dx, y1 + 1, 72); ell(rr[0], rr[1], 14, 14); fs(n > 0.2 ? 'rgba(255,200,120,1)' : 'rgba(120,170,220,1)', css(GOLD13), 1.6); for (let k = 0; k < 8; k++) { const a = k / 8 * 2 * PI; line([[rr[0], rr[1]], [rr[0] + Math.cos(a) * 14, rr[1] + Math.sin(a) * 14]], css(GOLD13), 0.8); }
  }
  // the steep blue roof (two slopes)
  const R = Hl.roof * f;
  q8([L8(x0, y0, H), L8(x1, y0, H), L8(x1, ym, H + R), L8(x0, ym, H + R)], css(ROOF13.map(v => v * 0.75)), css(ROOFD13), 1);
  q8([L8(x0 - 4, ym, H + R), L8(x1 + 4, ym, H + R), L8(x1 + 4, y1 + 4, H - 2), L8(x0 - 4, y1 + 4, H - 2)], css(ROOF13), css(ROOFD13), 1);
  if (f >= 1) { for (let k = 1; k < 6; k++) { const yy = lerp(ym, y1 + 4, k / 6), z = lerp(H + R, H - 2, k / 6); line([L8(x0 - 4, yy, z), L8(x1 + 4, yy, z)], 'rgba(10,20,50,0.35)', 0.8); }
    line([L8(x0 - 4, ym, H + R), L8(x1 + 4, ym, H + R)], css(GOLD13), 1.6);
    for (let k = 0; k < 6; k++) { const x = lerp(x0 + 20, x1 - 20, k / 5); if (Math.abs(x - Hl.dome.x) < Hl.dome.r + 10) continue; const p = L8(x, lerp(ym, y1, 0.5), lerp(H + R, H, 0.5)); poly([[p[0] - 6, p[1] + 6], [p[0] + 6, p[1] + 6], [p[0], p[1] - 8]]); fs(css(ROOF13.map(v => v * 1.2)), css(ROOFD13), 0.6); ell(p[0], p[1] + 2, 2.4, 3); fs(n > 0.2 ? 'rgba(255,214,130,1)' : 'rgba(60,80,110,1)'); } }
  scaffold13(x0, y1, x1, H, f);
  // the dome of glass
  const df = bf13('dome'); if (df <= 0) return;
  const Dm = Hl.dome, rd = Dm.r * (0.25 + 0.75 * df), c = L8(Dm.x, Dm.y, Dm.base), top = L8(Dm.x, Dm.y, Dm.base + rd), vy = c[1] - top[1];
  q8([L8(Dm.x - rd - 6, Dm.y + rd, Dm.base - 26), L8(Dm.x + rd + 6, Dm.y + rd, Dm.base - 26), L8(Dm.x + rd + 6, Dm.y + rd, Dm.base), L8(Dm.x - rd - 6, Dm.y + rd, Dm.base)], css(STONE13), 'rgba(60,54,46,0.9)', 0.8);
  ell(c[0], c[1], rd + 6, rd + 6); fs(css(STONE13.map(v => v * 1.05)), 'rgba(60,54,46,0.9)', 0.8);
  ctx.beginPath(); ctx.ellipse(c[0], c[1], rd, vy, 0, PI, 2 * PI); ctx.ellipse(c[0], c[1], rd, rd * 0.5, 0, 0, PI); ctx.closePath();
  const gg = ctx.createLinearGradient(c[0] - rd, top[1], c[0] + rd, c[1]); gg.addColorStop(0, n > 0.3 ? 'rgba(255,220,150,0.95)' : 'rgba(210,245,255,0.95)'); gg.addColorStop(0.5, n > 0.3 ? 'rgba(230,170,90,0.9)' : css(GLASS13)); gg.addColorStop(1, n > 0.3 ? 'rgba(150,90,40,0.9)' : 'rgba(60,120,160,0.95)'); ctx.fillStyle = gg; ctx.fill(); ctx.strokeStyle = css(GOLD13); ctx.lineWidth = 1.6; ctx.stroke();
  for (let k = 1; k < 6; k++) { const w = rd * Math.cos(k / 6 * PI); ctx.beginPath(); ctx.ellipse(c[0], c[1], Math.abs(w), vy, 0, PI, 2 * PI); ctx.strokeStyle = 'rgba(200,170,90,0.9)'; ctx.lineWidth = 0.9; ctx.stroke(); }
  for (let k = 1; k < 4; k++) { const z = rd * k / 4, w = Math.sqrt(rd * rd - z * z), p = L8(Dm.x, Dm.y, Dm.base + z); ctx.beginPath(); ctx.ellipse(p[0], p[1] - (c[1] - L8(Dm.x, Dm.y, Dm.base)[1]) * 0, w, w * 0.5, 0, 0, PI); ctx.strokeStyle = 'rgba(200,170,90,0.9)'; ctx.lineWidth = 0.9; ctx.stroke(); }
  if (df >= 1) { const s = (t * 0.25) % 1, sx = c[0] - rd + 2 * rd * s; ctx.save(); ctx.beginPath(); ctx.ellipse(c[0], c[1], rd, vy, 0, PI, 2 * PI); ctx.clip(); const sg = ctx.createLinearGradient(sx - 14, 0, sx + 14, 0); sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(0.5, 'rgba(255,255,255,0.55)'); sg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = sg; ctx.fillRect(sx - 14, top[1], 28, vy); ctx.restore();
    line([[top[0], top[1]], [top[0], top[1] - 16]], css(GOLD13), 2); ell(top[0], top[1] - 18, 3, 3); fs(css(GOLD13));
    if (n > 0.2) addLight(Dm.x, Dm.y, Dm.base + rd * 0.5, 180, [1, 0.8, 0.45], 0.8); }
}
// ---------------------------------------------------------------- wings
function drawWing13(w, f, t) {
  if (f <= 0) return;
  const H = w.h * f, ym = (w.y0 + w.y1) / 2, n = ST.night;
  q8([L8(w.x0, w.y1, 0), L8(w.x1, w.y1, 0), L8(w.x1, w.y1, H), L8(w.x0, w.y1, H)], css(STONE13.map(v => v * 0.92)), 'rgba(60,54,46,0.9)', 1);
  if (f >= 1) for (let r = 0; r < 2; r++) for (let k = 0; k < 6; k++) { const x = lerp(w.x0 + 12, w.x1 - 12, (k + 0.5) / 6); win13(x, w.y1 + 1, 10 + r * 26, 7, 16, n > 0.2 && hash(k, r + w.x0) > 0.35); }
  const R = w.roof * f;
  q8([L8(w.x0, w.y0, H), L8(w.x1, w.y0, H), L8(w.x1, ym, H + R), L8(w.x0, ym, H + R)], css(ROOF13.map(v => v * 0.75)), css(ROOFD13), 1);
  q8([L8(w.x0 - 3, ym, H + R), L8(w.x1 + 3, ym, H + R), L8(w.x1 + 3, w.y1 + 3, H - 2), L8(w.x0 - 3, w.y1 + 3, H - 2)], css(ROOF13), css(ROOFD13), 1);
  if (f >= 1) { line([L8(w.x0 - 3, ym, H + R), L8(w.x1 + 3, ym, H + R)], css(GOLD13), 1.2); for (const xx of [w.x0 + 24, w.x1 - 24]) { const p = L8(xx, w.y0 + 10, H + R * 0.7); rect8(p[0] - 4, p[1] - 22, 8, 22, css(STONE13.map(v => v * 0.8))); } }
  scaffold13(w.x0, w.y1, w.x1, H, f);
}
// ---------------------------------------------------------------- stone bridges between spires
function drawBridge13(b, f, t) {
  if (f <= 0) return;
  const S = D13.school, a = S.byId[b[0]], c = S.byId[b[1]], z = b[2], n = ST.night;
  const L = Math.hypot(c.x - a.x, c.y - a.y), ux = (c.x - a.x) / L, uy = (c.y - a.y) / L, s0 = a.r, s1 = L - c.r, s1f = lerp(s0, s1, f);
  const P0 = s => [a.x + ux * s, a.y + uy * s];
  const deck = [], under = [];
  for (let k = 0; k <= 16; k++) { const s = lerp(s0, s1f, k / 16), [x, y] = P0(s), u = (s - s0) / (s1 - s0); deck.push(L8(x, y, z)); under.push(L8(x, y, z - 10 - 26 * Math.sin(PI * u) * 0.0 - 16 * (1 - Math.sin(PI * u)))); }
  poly([...deck, ...under.reverse()]); fs(css(STONE13.map(v => v * 0.85)), 'rgba(60,54,46,0.9)', 0.8);
  line(deck, css(STONE13.map(v => v * 1.08)), 5); line(deck.map(p => [p[0], p[1] - 5]), 'rgba(110,100,86,0.9)', 1.2);
  for (let k = 0; k <= 16; k += 2) line([deck[k], [deck[k][0], deck[k][1] - 5]], 'rgba(110,100,86,0.9)', 1);
  if (f >= 1 && n > 0.2) for (let k = 4; k <= 12; k += 4) { const p = [deck[k][0], deck[k][1] - 8]; ell(p[0], p[1], 2, 2.6); fs('rgba(255,214,130,1)'); addLightP(p, 40, [1, 0.8, 0.45], 0.6); }
}
// ---------------------------------------------------------------- wooden cranes of the dwarves while the school rises (relative x, y, height, phase)
const CRANES13 = [[60, -215, 300, 0], [-120, -60, 170, 1.3], [130, -55, 170, 2.1], [-250, -10, 190, 0.7], [250, -10, 190, 2.8], [-320, 200, 150, 1.9], [320, 200, 150, 0.4]];
function drawCrane13(c, t) {
  const S = D13.school, x = S.x + c[0], y = S.y + c[1], h = c[2], ph = t * 0.6 + c[3], sw = Math.sin(ph) * 0.9;
  const b = L8(x, y, 0), top = L8(x, y, h), jx = Math.cos(sw) * h * 0.55, end = L8(x + jx, y + 4, h + 6), back = L8(x - jx * 0.3, y, h);
  line([L8(x - 12, y, 0), top], '#6b4a2a', 2.6); line([L8(x + 12, y, 0), top], '#6b4a2a', 2.6);
  for (let z = 20; z < h; z += 26) line([L8(x - 12 * (1 - z / h), y, z), L8(x + 12 * (1 - z / h), y, z + 13)], 'rgba(107,74,42,0.9)', 1);
  line([back, end], '#7a5632', 3); line([top, end], 'rgba(60,40,24,0.8)', 0.8);
  ell(b[0] - 16, b[1] - 10, 10, 10); fs(null, '#5a3c22', 2.4); for (let k = 0; k < 6; k++) { const a = k / 6 * PI + t * 2; line([[b[0] - 16, b[1] - 10], [b[0] - 16 + Math.cos(a) * 10, b[1] - 10 + Math.sin(a) * 10]], '#5a3c22', 1); }
  const lift = (Math.sin(ph * 1.7) * 0.5 + 0.5) * h * 0.8, st = L8(x + jx, y + 4, h - 10 - (h * 0.8 - lift));
  line([end, st], 'rgba(40,30,20,0.9)', 0.9); rect8(st[0] - 5, st[1], 10, 7, css(STONE13), 'rgba(60,54,46,1)');
}
// ---------------------------------------------------------------- spells in the court: fire13, ice13 progress (0..1)
function drawSpells13(t) {
  const C = D13.school.court, wz = [C.x - 40, C.y - 12], tg = [C.x + 28, C.y - 62], ff = clamp(sv('fire13', 0)), ic = clamp(sv('ice13', 0));
  if (ff > 0) { const fly = clamp(ff / 0.45), x = lerp(wz[0], tg[0], fly), y = lerp(wz[1], tg[1], fly), z = 14 + 36 * Math.sin(PI * fly);
    if (fly < 1) { const p = L8(x, y, z); ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let k = 0; k < 7; k++) { const q = L8(lerp(wz[0], x, 1 - k * 0.07), lerp(wz[1], y, 1 - k * 0.07), z - k); ell(q[0], q[1], 13 - k * 1.3, 13 - k * 1.3); fs(`rgba(255,${150 - k * 12},40,${0.8 - k * 0.1})`); } ell(p[0], p[1], 8, 8); fs('rgba(255,250,220,1)'); ctx.restore(); addLight(x, y, z, 120, [1, 0.5, 0.15], 1); }
    else { const u = clamp((ff - 0.45) / 0.55), r = 12 + 120 * u, p = L8(tg[0], tg[1], 10 + 20 * u); ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); g.addColorStop(0, `rgba(255,250,210,${1 - u})`); g.addColorStop(0.4, `rgba(255,150,40,${0.9 * (1 - u)})`); g.addColorStop(1, 'rgba(200,40,10,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 2 * PI); ctx.fill(); ctx.restore(); addLight(tg[0], tg[1], 20, 260 * (1 - u) + 30, [1, 0.5, 0.15], 1 - u * 0.7);
      for (let k = 0; k < 10; k++) { const a = k / 10 * 2 * PI, q = L8(tg[0] + Math.cos(a) * r * 0.7, tg[1] + Math.sin(a) * r * 0.5, 10 + r * 0.4 * Math.abs(Math.sin(a * 3))); ell(q[0], q[1], 2, 2); fs(`rgba(255,200,80,${1 - u})`); } } }
  if (ic > 0) { const u = clamp(ic / 0.35), w = clamp((ic - 0.35) / 0.65);
    line([L8(wz[0] + 4, wz[1], 18), L8(lerp(wz[0], tg[0], u), lerp(wz[1], tg[1], u), 12)], 'rgba(180,240,255,0.9)', 3.4); line([L8(wz[0] + 4, wz[1], 18), L8(lerp(wz[0], tg[0], u), lerp(wz[1], tg[1], u), 12)], 'rgba(255,255,255,1)', 1.2);
    addLight(tg[0], tg[1], 10, 120, [0.6, 0.9, 1], 0.8);
    if (u >= 1) for (let k = 0; k < 14; k++) { const a = hash(k, 901) * 2 * PI, d = 8 + 46 * hash(k, 902), x = tg[0] + Math.cos(a) * d, y = tg[1] + Math.sin(a) * d * 0.8, h = (22 + 50 * hash(k, 903)) * clamp(w * 1.6 - d / 80), b = L8(x, y, 0), tp = L8(x, y, h); if (h <= 1) continue;
      poly([[b[0] - 6, b[1]], [b[0] + 6, b[1]], [tp[0] + 1, tp[1]]]); fs('rgba(190,240,255,0.92)', 'rgba(255,255,255,0.95)', 0.7); line([[b[0] - 1, b[1]], [tp[0], tp[1] + 4]], 'rgba(255,255,255,0.6)', 0.7); }
    if (u >= 1) { ell(tg[0], tg[1], 60 * w, 44 * w); fs(`rgba(200,240,255,${0.35 * w})`); } }
}
// ---------------------------------------------------------------- units: the old wizard, students, the elder of the elves
function unit13(kind, x, y, t, i, extra) {
  if (kind === 'oldwiz') {
    const bob = Math.abs(Math.sin(t * 6 + i)) * (extra.moving ? 1.2 : 0.2), K = 1.35, up = extra.raise || 0;
    ell(x + 2, y + 2, 5 * K, 3 * K); fs('rgba(0,0,0,0.4)');
    const b = P(x, y, 0), s = P(x, y, 12 * K + bob), hd = P(x, y, 15 * K + bob);
    poly([[b[0] - 5.4 * K, b[1] + 1], [b[0] + 5.4 * K, b[1] + 1], [s[0] + 2.6 * K, s[1]], [s[0] - 2.6 * K, s[1]]]); fs(css([0.42, 0.44, 0.52]), css([0.2, 0.2, 0.26]), 0.8);
    for (let k = 0; k < 5; k++) { const p = P(x + (k - 2) * 1.6, y, 3 + k * 2.2); ell(p[0], p[1], 0.7, 0.7); fs(css(GOLD13)); }
    ell(hd[0], hd[1], 2.8 * K, 3 * K); fs(css([0.92, 0.80, 0.68]));
    poly([[hd[0] - 2.6 * K, hd[1] + 0.6 * K], [hd[0] + 2.6 * K, hd[1] + 0.6 * K], [hd[0] + 0.8 * K, hd[1] + 9 * K], [hd[0], hd[1] + 11 * K], [hd[0] - 0.8 * K, hd[1] + 9 * K]]); fs(css([0.96, 0.96, 0.98]), 'rgba(170,170,180,1)', 0.5);   // the beard
    const hb = P(x, y, 16.5 * K + bob); ell(hb[0], hb[1], 6 * K, 2 * K); fs(css([0.34, 0.36, 0.48]));
    poly([[hb[0] - 3.6 * K, hb[1]], [hb[0] + 3.6 * K, hb[1]], [hb[0] + 2 * K, hb[1] - 9 * K], [hb[0] + 4 * K, hb[1] - 13 * K]]); fs(css([0.38, 0.40, 0.54]), css([0.18, 0.18, 0.26]), 0.6);
    const sb = P(x + 5 * K, y, 0), st = up ? P(x + 6 * K, y, 30 * K + bob) : P(x + 5 * K, y, 22 * K + bob); line([sb, st], '#5a4028', 1.6);
    const gl = 0.7 + 0.3 * Math.sin(t * 5) + up; ell(st[0], st[1], 2.6, 2.6); fs(`rgba(180,240,255,${Math.min(1, gl)})`, 'rgba(255,255,255,1)', 0.6); addLight(x + 6, y, 30, 40 + 50 * up, [0.6, 0.9, 1], 0.8);
    return true;
  }
  if (kind === 'student') {
    const bob = Math.abs(Math.sin(t * 7 + i)) * (extra.moving ? 1.2 : 0.2), col = [[0.20, 0.30, 0.58], [0.50, 0.16, 0.18], [0.18, 0.40, 0.26], [0.52, 0.40, 0.16]][i % 4];
    ell(x + 1, y + 1, 3.6, 2.2); fs('rgba(0,0,0,0.35)');
    const b = P(x, y, 0), s = P(x, y, 10 + bob), hd = P(x, y, 13 + bob);
    poly([[b[0] - 3.6, b[1]], [b[0] + 3.6, b[1]], [s[0] + 2, s[1]], [s[0] - 2, s[1]]]); fs('#1c1c24', css(col), 0.8);
    line([[s[0] - 1.4, s[1] + 1.5], [s[0] + 1.4, s[1] + 1.5]], css(col), 1.2);
    ell(hd[0], hd[1], 2.4, 2.6); fs(css([[0.92, 0.80, 0.68], [0.70, 0.52, 0.38], [0.98, 0.88, 0.78], [0.55, 0.38, 0.26]][i % 4])); ell(hd[0], hd[1] - 1.4, 2.6, 1.4); fs(css([[0.2, 0.14, 0.08], [0.9, 0.8, 0.5], [0.4, 0.22, 0.1], [0.08, 0.06, 0.05]][(i >> 2) % 4]));
    const w0 = P(x + 3, y, 7 + bob), w1 = P(x + 4, y - 2, 14 + bob); line([w0, w1], '#6a4a28', 0.9); ell(w1[0], w1[1], 1, 1); fs(`rgba(${[255, 200, 160][i % 3]},${[200, 240, 220][i % 3]},255,0.95)`);
    return true;
  }
  if (kind === 'elfelder') {
    const K = 1.35, bob = 0.2 * Math.sin(t * 2);
    ell(x + 1.5, y + 1.5, 5 * K, 3 * K); fs('rgba(0,0,0,0.35)');
    const b = P(x, y, 0), s = P(x, y, 12 * K + bob), hd = P(x, y, 15 * K + bob);
    poly([[b[0] - 5.8 * K, b[1] + 1], [b[0] + 5.8 * K, b[1] + 1], [s[0] + 2.6 * K, s[1]], [s[0] - 2.6 * K, s[1]]]); fs(css([0.94, 0.92, 0.84]), css([0.70, 0.60, 0.30]), 0.8);
    line([[s[0], s[1] + 2], [b[0], b[1] - 2]], css(GOLD13), 0.9);
    poly([[hd[0] - 3 * K, hd[1] - 1.5], [hd[0] + 3 * K, hd[1] - 1.5], [hd[0] + 3.6 * K, hd[1] + 9 * K], [hd[0] - 3.6 * K, hd[1] + 9 * K]]); fs(css([0.94, 0.94, 0.98]));
    ell(hd[0], hd[1], 2.6 * K, 2.9 * K); fs(css([0.98, 0.93, 0.86]), css([0.7, 0.6, 0.5]), 0.5);
    for (const sd of [-1, 1]) { poly([[hd[0] + sd * 2.3 * K, hd[1]], [hd[0] + sd * 5.6 * K, hd[1] - 2.6 * K], [hd[0] + sd * 2.6 * K, hd[1] + 1 * K]]); fs(css([0.98, 0.93, 0.86])); }
    for (const sd of [-1, 1]) { ell(hd[0] + sd * 1 * K, hd[1] + 0.2 * K, 0.5 * K, 0.45 * K); fs('rgba(60,200,140,1)'); }
    ell(hd[0], hd[1] - 1.8 * K, 3 * K, 1.5 * K); fs(css([0.96, 0.96, 1]));
    line([[hd[0] - 2.8 * K, hd[1] - 1.6 * K], [hd[0], hd[1] - 2.6 * K], [hd[0] + 2.8 * K, hd[1] - 1.6 * K]], css(GOLD13), 0.6 * K); for (let k = -1; k <= 1; k++) { const p = [hd[0] + k * 1.6 * K, hd[1] - 3.4 * K - (k ? 0 : 1.2 * K)]; poly([[p[0] - 0.8, p[1] + 1.6], [p[0] + 0.8, p[1] + 1.6], [p[0], p[1] - 1.2]]); fs(css(GOLD13)); }
    const sb = P(x - 5 * K, y, 0), st = P(x - 5.5 * K, y, 26 * K); line([sb, st], '#7a5a34', 1.6); for (let k = 0; k < 4; k++) { const a = k / 4 * 2 * PI + t; ell(st[0] + Math.cos(a) * 3, st[1] - 2 + Math.sin(a) * 2, 2.2, 1.2); fs(css(CANOPY[2 + (k % 2)])); }
    ell(st[0], st[1] - 3, 2, 2); fs('rgba(190,255,220,1)'); addLight(x - 6, y, 30, 50, [0.6, 1, 0.8], 0.8);
    return true;
  }
  return false;
}
// ---------------------------------------------------------------- the school of the elves, inside the great tree (interior set)
function drawElfSchoolFloor13(t, box) {
  const E = D13.elfschool, X = E.x, Y = E.y, R = E.r, n = ST.night;
  ctx.fillStyle = '#120c08'; ctx.fillRect(box[0] - 400, box[2] - 400, box[1] - box[0] + 800, box[3] - box[2] + 800);
  ell(X, Y, R + 40, R * 0.86 + 34); fs('#3a2616');
  ell(X, Y, R, R * 0.86); const g = ctx.createRadialGradient(X, Y - 40, 40, X, Y, R); g.addColorStop(0, '#a87c50'); g.addColorStop(1, '#5e4028'); ctx.fillStyle = g; ctx.fill();
  for (let k = 1; k < 14; k++) { ell(X, Y - 40 + k * 2, k * R / 14, k * R * 0.86 / 14); fs(null, `rgba(60,36,18,${0.25 + 0.1 * (k % 2)})`, 1.2); }
  for (let k = 0; k < 9; k++) { const a = PI * 0.05 + k / 8 * PI * 0.9, x0 = X + Math.cos(a) * R, y0 = Y + Math.sin(a) * R * 0.86; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo(x0 - Math.cos(a) * 60, y0 - Math.sin(a) * 30, x0 - Math.cos(a) * 110 + (hash(k, 5) - 0.5) * 40, y0 - Math.sin(a) * 70); ctx.strokeStyle = '#4a3220'; ctx.lineWidth = 14 - k % 3 * 3; ctx.stroke(); }
  for (const [rx, ry, r] of E.rings) { ell(rx, ry, r, r * 0.86); fs(null, 'rgba(160,255,210,0.35)', 1.6); }
  for (let k = 0; k < 40; k++) { const a = hash(k, 951) * 2 * PI, r = R * Math.sqrt(hash(k, 952)) * 0.95, x = X + Math.cos(a) * r, y = Y + Math.sin(a) * r * 0.86; ell(x, y, 3, 2.2); fs('rgba(150,255,200,0.9)'); if (k % 4 === 0) addLight(x, y, 3, 40, [0.5, 1, 0.75], 0.5); }
}
function drawElfWall13(t) {                                                             // the curved back wall of the trunk: bark, shelves of glowing books, leaf windows
  const E = D13.elfschool, X = E.x, Y = E.y, R = E.r, H = 520, n = 28;
  for (let k = 0; k < n; k++) {
    const a0 = PI + k / n * PI, a1 = PI + (k + 1) / n * PI, x0 = X + Math.cos(a0) * R, y0 = Y + Math.sin(a0) * R * 0.86, x1 = X + Math.cos(a1) * R, y1 = Y + Math.sin(a1) * R * 0.86, sh = 0.6 + 0.4 * Math.sin((k + 0.5) / n * PI);
    q8([L8(x0, y0, 0), L8(x1, y1, 0), L8(x1, y1, H), L8(x0, y0, H)], css(BARK.map(v => v * sh * 1.1)), null);
    for (let z = 30; z < 440; z += 34) { q8([L8(x0, y0, z), L8(x1, y1, z), L8(x1, y1, z + 26), L8(x0, y0, z + 26)], css([0.24 * sh, 0.15 * sh, 0.08 * sh]), null);
      for (let b = 0; b < 4; b++) { const u0 = b / 4 + 0.03, u1 = (b + 1) / 4 - 0.03, hh = 16 + 8 * hash(k * 7 + b, z), col = [[0.6, 0.2, 0.2], [0.2, 0.4, 0.6], [0.3, 0.55, 0.3], [0.7, 0.55, 0.2]][(k + b + z) % 4];
        q8([L8(lerp(x0, x1, u0), lerp(y0, y1, u0), z + 2), L8(lerp(x0, x1, u1), lerp(y0, y1, u1), z + 2), L8(lerp(x0, x1, u1), lerp(y0, y1, u1), z + hh), L8(lerp(x0, x1, u0), lerp(y0, y1, u0), z + hh)], css(col.map(v => v * sh)), null);
        if (hash(k * 5 + b, z) > 0.86) { const p = L8(lerp(x0, x1, (u0 + u1) / 2), lerp(y0, y1, (u0 + u1) / 2), z + hh / 2); ell(p[0], p[1], 4, 6); fs('rgba(170,255,220,0.5)'); addLightP(p, 30, [0.6, 1, 0.8], 0.4); } } }
    if (k % 7 === 3) { const p = L8((x0 + x1) / 2, (y0 + y1) / 2, 470); ell(p[0], p[1], 12, 16); fs('rgba(190,255,190,0.85)', 'rgba(60,40,20,1)', 2); addLightP(p, 80, [0.7, 1, 0.7], 0.6); }
  }
  for (let k = 0; k < 3; k++) { const a = PI + (0.2 + k * 0.3) * PI; ctx.beginPath(); for (let j = 0; j <= 20; j++) { const u = j / 20, x = X + Math.cos(a + u * 0.6) * (R - 6), y = Y + Math.sin(a + u * 0.6) * (R - 6) * 0.86, p = L8(x, y, 20 + u * 220); j ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } ctx.strokeStyle = 'rgba(170,130,80,0.9)'; ctx.lineWidth = 6; ctx.stroke(); }   // spiral ramps
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 5; k++) { const sx = X - R * 0.6 + k * R * 0.3 + Math.sin(t * 0.3 + k) * 8, a = L8(sx, Y - R * 0.5, H), b = L8(sx + 60, Y + R * 0.3, 0); const g = ctx.createLinearGradient(a[0], a[1], b[0], b[1]); g.addColorStop(0, 'rgba(255,240,170,0.16)'); g.addColorStop(1, 'rgba(255,240,170,0)'); ctx.fillStyle = g; poly([[a[0] - 10, a[1]], [a[0] + 10, a[1]], [b[0] + 34, b[1]], [b[0] - 34, b[1]]]); ctx.fill(); }
  ctx.restore();
  const top = L8(X, Y - R * 0.86, H); const cg = ctx.createLinearGradient(0, top[1] - 60, 0, top[1] + 20); cg.addColorStop(0, '#0a0604'); cg.addColorStop(1, 'rgba(10,6,4,0)'); ctx.fillStyle = cg; ctx.fillRect(top[0] - R - 40, top[1] - 200, 2 * R + 80, 220);
}
function drawElfHeart13(t) {                                                            // the living heart of the tree: a column of wood with glowing veins
  const Hh = D13.elfschool.heart, { x, y, r } = Hh, h = 1000, b = L8(x, y, 0), tp = L8(x, y, h);
  ell(b[0], b[1], r * 1.6, r * 1.2); fs('rgba(0,0,0,0.3)');
  const g = ctx.createLinearGradient(b[0] - r, 0, b[0] + r, 0); g.addColorStop(0, css(BARKL)); g.addColorStop(0.45, css(BARK)); g.addColorStop(1, css(BARK.map(v => v * 0.4)));
  ctx.fillStyle = g; ctx.fillRect(b[0] - r, tp[1], 2 * r, b[1] - tp[1]); ell(b[0], b[1], r, r * 0.86); fs(css(BARK));
  for (let k = -3; k <= 3; k++) { ctx.beginPath(); for (let j = 0; j <= 30; j++) { const z = j / 30 * h, p = L8(x + k * r * 0.26 + Math.sin(z * 0.04 + k) * 4, y + r, z); j ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } const gl = 0.5 + 0.5 * Math.sin(t * 2 + k); ctx.strokeStyle = `rgba(150,255,210,${(0.45 + 0.4 * gl) * sv('hveins13', 1)})`; ctx.lineWidth = 1.6; ctx.stroke(); }
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const p = L8(x, y + r, 60), gg = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 120); gg.addColorStop(0, `rgba(150,255,210,${0.35 * sv('hveins13', 1)})`); gg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gg; ctx.fillRect(p[0] - 120, p[1] - 120, 240, 240); ctx.restore();
  addLight(x, y + r, 60, 260, [0.55, 1, 0.8], 0.9 * sv('hveins13', 1));
  for (let k = 0; k < 18; k++) { const u = (t * 0.06 + hash(k, 961)) % 1, a = hash(k, 962) * 2 * PI, rr = r + 30 + 120 * hash(k, 963), q = L8(x + Math.cos(a + u * 2) * rr, y + Math.sin(a + u * 2) * rr * 0.86, 20 + u * 220); ell(q[0], q[1], 2.4, 1.6); fs(`rgba(200,255,170,${0.9 * Math.sin(PI * u)})`); }
}
