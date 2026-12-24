// =================================================================== INFINITE DUNGEON - Day 10 (5 Dec 2026): the city, in daylight
// set9 = 'city'. A staircase city along the screen's vertical (blocks (i, j) with |i - j| <= 2, i + j <= 8, pitch 14 m, block 10 m, street 4 m),
// so the whole map fits a vertical frame. His home at the top (block 0,0), the university at the bottom (block 4,4).
// His route (R10): out of his door, then right, down, right, down... along the streets to the university plaza.
// Keys: ride10 (metres along R10: the hero on his scooter, pinned to the route) - gps10 0..1 (the route drawn on the map) - ghost10 (0/1: see-through
//   buildings in front of the hero) - cars10 (1: traffic) - c9 (more people, as in the other sets). Non-ASCII text is escaped.
const C10 = { P: 14, B: 5 };                                                                        // pitch, half block
const R10 = [[0, 5.6], [0, 7.8], [20.2, 7.8], [20.2, 21.8], [34.2, 21.8], [34.2, 35.8], [48.2, 35.8], [48.2, 58.6], [54.6, 58.6]];
function r10Len() { let L = 0; for (let i = 1; i < R10.length; i++) L += Math.hypot(R10[i][0] - R10[i - 1][0], R10[i][1] - R10[i - 1][1]); return L; }
function r10At(u) {                                                                                 // position and heading at u metres
  let rest = Math.max(0, u);
  for (let i = 1; i < R10.length; i++) { const a = R10[i - 1], b = R10[i], L = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (rest <= L || i === R10.length - 1) { const k = clamp(rest / L); return { x: lerp(a[0], b[0], k), y: lerp(a[1], b[1], k), dx: (b[0] - a[0]) / L, dy: (b[1] - a[1]) / L }; } rest -= L; }
}
// ---------------------------------------------------------------- text painted on a facade (plane y = const, text along +x) or (plane x = const, text along -y)
function cText(face, x, y, z, txt, sz, fg, bg, bd) {
  const p = ip(x, y, z), px = sz * IS; if (px < 2.5) return; ctx.save(); ctx.translate(p[0], p[1]); ctx.transform(C30, face === 'y' ? S30 : -S30, 0, 1, 0, 0);
  ctx.font = `400 ${px}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; const w = ctx.measureText(txt).width;
  if (bg) { ctx.fillStyle = bg; ctx.fillRect(-w / 2 - px * 0.35, -px * 0.72, w + px * 0.7, px * 1.44); if (bd) { ctx.strokeStyle = bd; ctx.lineWidth = Math.max(0.6, px * 0.08); ctx.strokeRect(-w / 2 - px * 0.35, -px * 0.72, w + px * 0.7, px * 1.44); } }
  ctx.fillStyle = fg; ctx.fillText(txt, 0, px * 0.04); ctx.restore();
}
// ---------------------------------------------------------------- see-through when the hero is behind (a box's silhouette is a convex hexagon)
function cGhost(x0, y0, x1, y1, h) {
  if (!CITY10.foc || sv('ghost10', 0) < 0.5) return 1; const f = CITY10.foc; if ((x0 + x1 + y0 + y1) / 2 <= f.x + f.y + 0.4) return 1;   // behind him: drawn before him
  const H = [ip(x0, y1, 0), ip(x1, y1, 0), ip(x1, y0, 0), ip(x1, y0, h), ip(x0, y0, h), ip(x0, y1, h)], q = ip(f.x, f.y, 1.0);
  let d = 1e9; for (let i = 0; i < 6; i++) { const a = H[i], b = H[(i + 1) % 6], ex = b[0] - a[0], ey = b[1] - a[1], L = Math.hypot(ex, ey) || 1; d = Math.min(d, ((q[0] - a[0]) * ey - (q[1] - a[1]) * ex) / L); }
  return 1 - 0.86 * clamp((d + 0.8 * IS) / (1.4 * IS));
}
// ---------------------------------------------------------------- a building: a box, windows on its two visible faces, a roof rim
function cBld(o) {
  const { x0, y0, x1, y1, h } = o, col = o.col || [150, 150, 160], a = cGhost(x0, y0, x1, y1, h + (o.rh || 0)), lw = Math.max(0.4, IS * 0.03);
  ctx.save(); ctx.globalAlpha = a;
  ibox(x0, y0, 0, x1, y1, h, col, { lw }); const wc = o.win || '#9cc8e6', fl = o.fl || 3, wz = o.wz || 1.1, gs = o.gs || 1.7;
  if (o.glass) { wq([[x0 + 0.3, y1 + 0.02, 0.3], [x1 - 0.3, y1 + 0.02, 0.3], [x1 - 0.3, y1 + 0.02, h - 0.5], [x0 + 0.3, y1 + 0.02, h - 0.5]], o.glass); wq([[x1 + 0.02, y1 - 0.3, 0.3], [x1 + 0.02, y0 + 0.3, 0.3], [x1 + 0.02, y0 + 0.3, h - 0.5], [x1 + 0.02, y1 - 0.3, h - 0.5]], o.glassR || o.glass);
    for (let z = fl; z < h - 0.6; z += fl) { line([ip(x0 + 0.3, y1 + 0.03, z), ip(x1 - 0.3, y1 + 0.03, z)], 'rgba(255,255,255,0.35)', Math.max(0.4, IS * 0.03)); line([ip(x1 + 0.03, y1 - 0.3, z), ip(x1 + 0.03, y0 + 0.3, z)], 'rgba(255,255,255,0.25)', Math.max(0.4, IS * 0.03)); } }
  else if (IS > 3) for (let z = (o.gz ?? fl * 0.45); z + wz < h - 0.4; z += fl) {
    for (let x = x0 + 0.8; x + 0.9 < x1 - 0.4; x += gs) wq([[x, y1 + 0.02, z], [x + 0.9, y1 + 0.02, z], [x + 0.9, y1 + 0.02, z + wz], [x, y1 + 0.02, z + wz]], wc);
    for (let y = y1 - 0.8; y - 0.9 > y0 + 0.4; y -= gs) wq([[x1 + 0.02, y, z], [x1 + 0.02, y - 0.9, z], [x1 + 0.02, y - 0.9, z + wz], [x1 + 0.02, y, z + wz]], wc);
  }
  if (o.rim !== 0) ibox(x0, y0, h, x1, y1, h + 0.25, col.map(c => c * 0.8), { lw: Math.max(0.3, IS * 0.02) });
  if (o.ac && IS > 4) for (let i = 0; i < o.ac; i++) ibox(x0 + 1 + i * 2.2, y0 + 1.2, h + 0.25, x0 + 2.4 + i * 2.2, y0 + 2.4, h + 1.0, [190, 192, 200], { lw: 0.4 });
  if (o.fn) o.fn(a); ctx.restore();
}
function cRoof(x0, y0, x1, y1, h, rh, col) {                                                        // a pitched roof along x
  const ym = (y0 + y1) / 2; wq([[x0, y1, h], [x1, y1, h], [x1, ym, h + rh], [x0, ym, h + rh]], rgbk(col, 0.95)); wq([[x1, y1, h], [x1, y0, h], [x1, ym, h + rh]], rgbk(col, 0.6));
}
function cTree(x, y, s, t) { const k = s || 1; line([ip(x, y, 0), ip(x, y, 1.6 * k)], '#6a4a30', Math.max(0.8, IS * 0.14 * k)); isph([x, y, 2.3 * k], 1.0 * k, [86, 150, 80], { lw: Math.max(0.3, IS * 0.015) }); isph([x - 0.3 * k, y + 0.3 * k, 2.9 * k], 0.7 * k, [104, 170, 92], { lw: Math.max(0.3, IS * 0.015) }); }
function cCar(x, y, dir, col) {                                                                   // a small car along x (dir 'x') or along y
  const L = 1.9, W = 0.85, lw = Math.max(0.3, IS * 0.02); if (dir === 'x') { ibox(x - L, y - W, 0.25, x + L, y + W, 0.95, col, { lw }); ibox(x - 0.9, y - W + 0.1, 0.95, x + 0.7, y + W - 0.1, 1.5, [60, 70, 90], { lw }); }
  else { ibox(x - W, y - L, 0.25, x + W, y + L, 0.95, col, { lw }); ibox(x - W + 0.1, y - 0.7, 0.95, x + W - 0.1, y + 0.9, 1.5, [60, 70, 90], { lw }); }
  for (const [a, b] of dir === 'x' ? [[-1.2, W], [1.2, W]] : [[W, -1.2], [W, 1.2]]) { const p = ip(x + a, y + b, 0.3); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.3, IS * 0.26, 0, 0, 7); ctx.fillStyle = '#16161c'; ctx.fill(); }
}
// ---------------------------------------------------------------- the blocks
const CITY10 = { foc: null };
function c10Blocks(t) {
  const B = [];
  const add = (k, fn) => B.push({ k, fn });
  // (0,0) his home: an old brick apartment block, his door and his scooter spot on the street side
  add(0, () => cBld({ x0: -4.6, y0: -4.6, x1: 4.6, y1: 4.4, h: 12, col: [150, 84, 66], win: '#f2e2b8', fl: 3, ac: 2, fn: () => {
    wq([[-0.7, 4.42, 0], [0.7, 4.42, 0], [0.7, 4.42, 2.2], [-0.7, 4.42, 2.2]], '#3a2a24'); for (let z = 3; z < 12; z += 3) ibox(-2.6, 4.4, z - 0.1, 2.6, 5.1, z, [60, 60, 66], { lw: 0.3 });
    cText('y', 0, 4.44, 2.7, 'NO. 12', 0.45, '#f2e2b8'); } }));
  // (1,0) the notary and the bank, facades on the street of the first leg
  add(14, () => cBld({ x0: 9.2, y0: -4.6, x1: 13.4, y1: 4.6, h: 7, col: [196, 186, 160], win: '#a8c8e0', fl: 3, fn: () => cText('y', 11.3, 4.64, 2.6, 'NOTARY', 0.7, '#2a2a33', '#e8e0c8', '#2a2a33') }));
  add(14.5, () => cBld({ x0: 13.8, y0: -4.6, x1: 18.8, y1: 4.6, h: 9, col: [214, 210, 200], win: '#9cc0dc', fl: 3.6, fn: () => {
    for (let x = 14.4; x < 18.6; x += 1.05) icyl(x, 4.9, 0, 0.22, 3.4, [236, 232, 222], { lw: 0.3 }); ibox(13.8, 4.4, 3.4, 18.8, 5.3, 4.0, [236, 232, 222], { lw: 0.4 }); cText('y', 16.3, 5.32, 3.7, 'BANK', 0.5, '#2a3a5a'); } }));
  // (2,0) offices behind (tall glass)
  add(28, () => cBld({ x0: 23.4, y0: -4.6, x1: 32.6, y1: 4.6, h: 18, col: [96, 120, 150], glass: '#7fa6c8', glassR: '#5c7c9c', fl: 3.2, ac: 3 }));
  // (0,1) the little park, (0,2) houses
  for (const [x, y] of [[-3, 11], [1.2, 10.6], [3.4, 14], [-2, 16.4], [1.5, 17.6]]) add(x + y + 0.5, () => cTree(x, y, 1, t));
  for (const [x0, y0, c] of [[-4.5, 23.5, [226, 196, 160]], [0.6, 23.5, [176, 206, 220]], [-4.5, 28.4, [210, 180, 200]], [0.6, 28.4, [200, 214, 170]]]) add(x0 + y0 + 4, () => cBld({ x0, y0, x1: x0 + 4, y1: y0 + 4, h: 3.2, col: c, win: '#7ab0d8', fl: 3, gs: 1.5, rim: 0, rh: 1.6, fn: () => cRoof(x0, y0, x0 + 4, y0 + 4, 3.2, 1.6, [170, 70, 60]) }));
  // (1,1) her restaurant (low, the entrance on the street of the second leg), its terrace, his ex's boyfriend's red car outside
  add(28, () => cBld({ x0: 9.4, y0: 9.4, x1: 18.6, y1: 18.6, h: 4.0, col: [64, 40, 44], win: '#f6cf86', fl: 4, wz: 2.2, gz: 0.8, gs: 1.6, fn: () => {
    ibox(18.6, 10.4, 2.6, 19.4, 17.6, 2.8, [150, 30, 40], { lw: 0.3 }); cText('x', 18.64, 14, 3.4, 'RESTAURANT', 0.55, '#ffd36a', '#1c1418'); } }));
  // (2,1) the car dealership: a glass showroom with cars inside (its sign faces the third leg)
  add(42, () => cBld({ x0: 23.4, y0: 9.4, x1: 32.6, y1: 18.6, h: 6, col: [210, 214, 222], glass: 'rgba(170,210,236,0.85)', glassR: 'rgba(130,170,200,0.85)', fl: 6, fn: () => {
    cCar(26, 17.2, 'x', [230, 190, 40]); cCar(30.6, 17.2, 'x', [30, 30, 36]); cText('y', 28, 18.64, 5.0, 'LUXURY CARS', 0.62, '#fff', '#1a1a22'); } }));
  // (1,2) houses in front
  for (const [x0, y0, c] of [[9.5, 23.5, [230, 210, 170]], [14.6, 23.5, [190, 210, 226]], [9.5, 28.4, [214, 190, 170]], [14.6, 28.4, [180, 200, 170]]]) add(x0 + y0 + 4, () => cBld({ x0, y0, x1: x0 + 4, y1: y0 + 4, h: 3.2, col: c, win: '#7ab0d8', fl: 3, gs: 1.5, rim: 0, rh: 1.6, fn: () => cRoof(x0, y0, x0 + 4, y0 + 4, 3.2, 1.6, [120, 80, 60]) }));
  // (2,2) the real estate agency (facade on the fourth leg: photos of houses for sale), offices above
  add(56, () => cBld({ x0: 23.4, y0: 23.4, x1: 32.6, y1: 32.6, h: 6, col: [232, 226, 214], win: '#9cc8e6', fl: 3, fn: () => {
    for (let i = 0; i < 4; i++) { const y = 31.4 - i * 2.2; wq([[32.62, y, 0.5], [32.62, y - 1.7, 0.5], [32.62, y - 1.7, 2.1], [32.62, y, 2.1]], '#fff'); wq([[32.63, y - 0.3, 0.8], [32.63, y - 1.4, 0.8], [32.63, y - 1.4, 1.5], [32.63, y - 0.85, 1.9], [32.63, y - 0.3, 1.5]], ['#d06a4a', '#4a8ad0', '#6aa060', '#c8a040'][i]); }
    cText('x', 32.66, 28, 2.8, 'REAL ESTATE', 0.6, '#fff', '#2a6a4a'); } }));
  // (3,1) towers behind
  add(56, () => cBld({ x0: 37.4, y0: 9.4, x1: 46.6, y1: 18.6, h: 14, col: [120, 130, 150], glass: '#8fb0cc', glassR: '#6a88a6', fl: 3.2, ac: 3 }));
  // (3,2) the mall (big, its sign on the fifth leg)
  add(70, () => cBld({ x0: 37.4, y0: 23.4, x1: 46.6, y1: 32.6, h: 8, col: [236, 232, 240], glass: 'rgba(160,200,230,0.9)', glassR: 'rgba(120,160,200,0.9)', fl: 5, fn: () => {
    cText('y', 42, 32.64, 6.2, 'THE MALL', 0.9, '#fff', '#c8323c'); for (const [x, c] of [[39, '#ffd43b'], [45, '#59c8ff']]) wq([[x - 0.6, 32.66, 2], [x + 0.6, 32.66, 2], [x + 0.6, 32.66, 5.6], [x - 0.6, 32.66, 5.6]], c); } }));
  // (2,3) (1,3) houses in front, (3,3) the cafe and student flats
  for (const [x0, y0, c] of [[23.5, 37.5, [226, 196, 160]], [28.6, 37.5, [176, 206, 220]], [23.5, 42.4, [210, 180, 200]], [28.6, 42.4, [200, 214, 170]], [9.5, 37.5, [220, 200, 170]], [14.6, 42.4, [190, 210, 226]]])
    add(x0 + y0 + 4, () => cBld({ x0, y0, x1: x0 + 4, y1: y0 + 4, h: 3.2, col: c, win: '#7ab0d8', fl: 3, gs: 1.5, rim: 0, rh: 1.6, fn: () => cRoof(x0, y0, x0 + 4, y0 + 4, 3.2, 1.6, [160, 76, 60]) }));
  add(84, () => cBld({ x0: 37.4, y0: 37.4, x1: 46.6, y1: 46.6, h: 7, col: [196, 120, 90], win: '#f2e2b8', fl: 3, fn: () => cText('x', 46.64, 42, 1.6, 'BOOKS', 0.6, '#fff', '#5a3a2a') }));
  // (4,2) the campus field, (4,3) the library, (5,3) towers
  add(98, () => cBld({ x0: 51.4, y0: 37.4, x1: 60.6, y1: 46.6, h: 8, col: [200, 170, 130], win: '#a8c8e0', fl: 3.4, fn: () => cText('x', 60.64, 42, 6.0, 'LIBRARY', 0.6, '#3a2a1a') }));
  add(112, () => cBld({ x0: 65.4, y0: 37.4, x1: 74.6, y1: 46.6, h: 12, col: [110, 124, 146], glass: '#86a8c6', glassR: '#6684a2', fl: 3.2 }));
  // (4,4) the university: a hall with columns, a pediment and a clock tower, facing its plaza (south)
  add(108, () => cBld({ x0: 51.4, y0: 51.0, x1: 60.6, y1: 55.6, h: 10, rh: 9.5, col: [226, 214, 190], win: '#a8c8e0', fl: 3.4, fn: () => {
    ibox(54.6, 51.4, 10, 57.4, 54.2, 17, [226, 214, 190], { lw: 0.4 }); const c = ip(56, 54.24, 15.2); ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 0.95, IS * 1.05, 0, 0, 7); ctx.fillStyle = '#fbf6e8'; ctx.fill(); ctx.strokeStyle = '#3a2a1a'; ctx.lineWidth = Math.max(0.5, IS * 0.06); ctx.stroke();
    const h = ((sv('clock10', 8.25)) % 12) / 12 * 2 * PI, m = (sv('clock10', 8.25) % 1) * 2 * PI; line([c, [c[0] + Math.sin(h) * IS * 0.5, c[1] - Math.cos(h) * IS * 0.55]], '#3a2a1a', Math.max(0.5, IS * 0.07)); line([c, [c[0] + Math.sin(m) * IS * 0.8, c[1] - Math.cos(m) * IS * 0.85]], '#3a2a1a', Math.max(0.4, IS * 0.05));
    wq([[54.4, 54.2, 17], [57.6, 54.2, 17], [56, 52.8, 19.5]], '#b23a3a'); wq([[57.6, 54.2, 17], [57.6, 51.4, 17], [56, 52.8, 19.5]], '#8a2a2a');
    for (let x = 52.2; x < 60.4; x += 1.3) icyl(x, 56.1, 0, 0.3, 6.4, [244, 238, 224], { lw: 0.3 }); ibox(51.4, 55.6, 6.4, 60.6, 56.6, 7.2, [240, 232, 214], { lw: 0.4 });
    wq([[51.4, 56.6, 7.2], [60.6, 56.6, 7.2], [56, 56.6, 9.4]], '#efe6cf', 'rgba(40,30,20,0.6)'); cText('y', 56, 56.64, 6.8, 'UNIVERSITY', 0.62, '#2a2a33');
    for (let i = 0; i < 3; i++) ibox(52.2, 56.6 + i * 0.35, 0, 59.8, 56.95 + i * 0.35, 0.3 - i * 0.1, [214, 206, 190], { lw: 0.3 }); } }));
  for (const [x, y] of [[52.2, 60], [59.8, 60]]) add(x + y + 0.5, () => cTree(x, y, 1, t));
  // (3,4) (2,4) foreground houses, (5,4)... the edge
  for (const [x0, y0, c] of [[37.5, 51.5, [226, 196, 160]], [37.5, 56.4, [210, 180, 200]], [23.5, 51.5, [200, 214, 170]]])
    add(x0 + y0 + 4, () => cBld({ x0, y0, x1: x0 + 4, y1: y0 + 4, h: 3.2, col: c, win: '#7ab0d8', fl: 3, gs: 1.5, rim: 0, rh: 1.6, fn: () => cRoof(x0, y0, x0 + 4, y0 + 4, 3.2, 1.6, [150, 70, 64]) }));
  // Day 11: the café across the street from the university (his café): brick, a green awning, its sign on the street side
  add(42.6 + 51.5 + 4, () => cBld({ x0: 42.6, y0: 51.5, x1: 46.6, y1: 55.5, h: 3.6, col: [160, 84, 62], win: '#f2e2b8', fl: 3, gs: 1.5, rim: 0, rh: 1.6, fn: () => { cRoof(42.6, 51.5, 46.6, 55.5, 3.6, 1.4, [60, 70, 64]);
    wq([[46.62, 51.8, 2.2], [46.62, 55.2, 2.2], [47.3, 55.2, 1.8], [47.3, 51.8, 1.8]], '#2f6a4a', 'rgba(20,30,20,0.8)'); for (let i = 0; i < 6; i++) wq([[46.63, 51.8 + i * 0.57, 2.2], [46.63, 52.08 + i * 0.57, 2.2], [47.31, 52.08 + i * 0.57, 1.8], [47.31, 51.8 + i * 0.57, 1.8]], '#f2efe4');
    cText('x', 46.66, 53.5, 2.9, 'CAFE', 0.55, '#fff', '#2f5a3a'); const cs = ST.cafeSign11; if (cs === 'sale') cText('x', 46.66, 53.5, 1.0, 'FOR SALE', 0.42, '#fff', '#d8283c', '#fff'); else if (cs === 'sold') cText('x', 46.66, 53.5, 1.0, 'SOLD', 0.55, '#fff', '#1d9a3a', '#fff'); else if (cs === 'reopen') { cText('x', 46.66, 53.5, 1.15, 'GRAND REOPENING', 0.3, '#ffe9a8', '#7a1e2a', '#ffd43b'); cText('x', 46.66, 53.5, 0.7, 'TONIGHT', 0.3, '#fff', '#7a1e2a', '#ffd43b'); } } }));
  // the far skyline (top of the map)
  for (const [x0, y0, h, c] of [[-4.6, -18.6, 22, [104, 118, 140]], [9.4, -18.6, 34, [90, 108, 136]], [23.4, -18.6, 28, [120, 134, 156]], [-18.6, -4.6, 18, [110, 120, 140]], [-18.6, 9.4, 14, [126, 132, 150]], [37.4, -4.6, 24, [100, 116, 140]]])
    add(x0 + y0 + 9, () => cBld({ x0, y0, x1: x0 + 9.2, y1: y0 + 9.2, h, col: c, glass: '#8aaac6', glassR: '#6886a4', fl: 3.2, ac: 2 }));
  const used = new Set(['0,0', '1,0', '2,0', '0,1', '1,1', '2,1', '0,2', '1,2', '2,2', '3,1', '3,2', '1,3', '2,3', '3,3', '4,2', '4,3', '5,3', '4,4', '3,4', '2,4', '0,-1', '1,-1', '2,-1', '-1,0', '-1,1', '3,0']);
  for (let i = -1; i <= 5; i++) for (let j = -1; j <= 4; j++) { if (used.has(i + ',' + j)) continue; const cx = i * C10.P, cy = j * C10.P;
    if (cx + cy < 28) { const h = 12 + 12 * hash(i * 7 + j, 1201); add(cx + cy, () => cBld({ x0: cx - 4.6, y0: cy - 4.6, x1: cx + 4.6, y1: cy + 4.6, h, col: [104 + 20 * hash(i, j + 1202), 118, 140], glass: '#8aaac6', glassR: '#6886a4', fl: 3.2, ac: 2 })); continue; }
    for (const [dx, dy] of [[-4.5, -4.5], [0.6, -4.5], [-4.5, 0.4], [0.6, 0.4]]) { const x0 = cx + dx, y0 = cy + dy, q = hash(i * 13 + j * 5 + dx, 1203), c = [[226, 196, 160], [176, 206, 220], [210, 180, 200], [200, 214, 170], [220, 200, 170]][Math.floor(q * 5)];
      if (q > 0.86) { add(x0 + y0 + 4.5, () => cTree(x0 + 2, y0 + 2, 1, t)); continue; }
      add(x0 + y0 + 4, () => cBld({ x0, y0, x1: x0 + 4, y1: y0 + 4, h: 3.2, col: c, win: '#7ab0d8', fl: 3, gs: 1.5, rim: 0, rh: 1.6, fn: () => cRoof(x0, y0, x0 + 4, y0 + 4, 3.2, 1.6, [[170, 70, 60], [120, 80, 60], [150, 70, 64]][Math.floor(q * 3)]) })); } }
  return B;
}
// ---------------------------------------------------------------- the streets (asphalt, sidewalks, lane marks)
function c10Ground(t) {
  wSlab(-26, -26, 82, 70, 0, 2.0, '#c9c4b8', [120, 116, 108]);
  for (let i = -1; i <= 5; i++) { const c = i * C10.P + 7;                                           // streets along y (x = c) and along x (y = c)
    wq([[c - 2, -26, 0.01], [c + 2, -26, 0.01], [c + 2, 70, 0.01], [c - 2, 70, 0.01]], '#5a5e68'); wq([[-26, c - 2, 0.011], [82, c - 2, 0.011], [82, c + 2, 0.011], [-26, c + 2, 0.011]], '#5a5e68');
    if (IS > 3) { ctx.save(); ctx.setLineDash([IS * 1.4, IS * 1.4]); line([ip(c, -26, 0.02), ip(c, 70, 0.02)], 'rgba(255,236,170,0.75)', Math.max(0.5, IS * 0.07)); line([ip(-26, c, 0.02), ip(82, c, 0.02)], 'rgba(255,236,170,0.75)', Math.max(0.5, IS * 0.07)); ctx.restore(); } }
}
function c10Flat() {                                                                                // flat ground: the park, the campus field, the university plaza
  wq([[-4.8, 9.2, 0.03], [4.8, 9.2, 0.03], [4.8, 18.8, 0.03], [-4.8, 18.8, 0.03]], '#86bc70');
  wq([[51.2, 23.4, 0.03], [60.8, 23.4, 0.03], [60.8, 32.6, 0.03], [51.2, 32.6, 0.03]], '#6aa85a'); line([ip(56, 23.6, 0.04), ip(56, 32.4, 0.04)], 'rgba(255,255,255,0.8)', Math.max(0.5, IS * 0.06));
  wq([[51.2, 56.6, 0.03], [60.8, 56.6, 0.03], [60.8, 60.8, 0.03], [51.2, 60.8, 0.03]], '#ddd6c6');
}
function c10Gps(t) {                                                                                 // the route on the map, drawn like a GPS line
  const g = clamp(sv('gps10', 0)); if (g <= 0.001) return; const L = r10Len() * g, pts = [ip(R10[0][0], R10[0][1], 0.1)]; let acc = 0;
  for (let i = 1; i < R10.length; i++) { const a = R10[i - 1], b = R10[i], s = Math.hypot(b[0] - a[0], b[1] - a[1]); if (acc + s >= L) { const k = (L - acc) / s; pts.push(ip(lerp(a[0], b[0], k), lerp(a[1], b[1], k), 0.1)); break; } pts.push(ip(b[0], b[1], 0.1)); acc += s; }
  ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.strokeStyle = 'rgba(10,10,20,0.75)'; ctx.lineWidth = Math.max(4, IS * 0.9); ctx.stroke();
  ctx.setLineDash([Math.max(4, IS * 1.2), Math.max(3, IS * 0.7)]); ctx.lineDashOffset = -t * 30; ctx.strokeStyle = '#ffd43b'; ctx.lineWidth = Math.max(2.4, IS * 0.5); ctx.stroke(); ctx.restore();
  const e = pts[pts.length - 1]; ctx.beginPath(); ctx.arc(e[0], e[1], Math.max(4, IS * 0.7), 0, 7); ctx.fillStyle = '#ffd43b'; ctx.fill(); ctx.strokeStyle = '#111'; ctx.lineWidth = 2; ctx.stroke();
}
function set10City(t) {
  const ride = ST.ride10 != null ? r10At(sv('ride10', 0)) : null;
  const C9 = ST.c9 || {}, hero = ride ? { x: ride.x, y: ride.y } : (C9.hero ? Object.assign({}, C9.hero, ST.c9_hero || {}) : null); CITY10.foc = hero;
  c10Ground(t); c10Flat(); const items = c10Blocks(t);
  if (sv('cars10', 1) > 0.5) {                                                                        // traffic on the opposite lanes, and parked cars
    const cols = [[60, 110, 190], [230, 230, 236], [40, 40, 46], [200, 160, 60], [90, 150, 110]];
    for (let i = 0; i < 5; i++) { const c = i * C10.P + 7, s = 6 + 2 * hash(i, 101), ph = hash(i, 102) * 90;
      const xr = -20 + ((ph - t * s) % 96 + 96) % 96; items.push({ k: xr + c - 0.8 + 0.6, fn: () => cCar(xr, c - 0.8, 'x', cols[i % 5]) });
      const yr = -20 + ((ph + 40 - t * s) % 96 + 96) % 96; items.push({ k: c + 0.8 + yr + 0.6, fn: () => cCar(c + 0.8, yr, 'y', cols[(i + 2) % 5]) }); }
    items.push({ k: 20.6 + 14.6 + 1, fn: () => wCar(21.9, 14.6, [196, 30, 40], t) });               // the red car, in front of her restaurant
  }
  if (ride) { const f = ride.dx > 0.5 ? 1 : ride.dy > 0.5 ? -1 : ride.dx < -0.5 ? -1 : 1, o = Object.assign({ t, seed: 3 }, ST.c9r10 || {}, { f, sit: 1, af: 'wheel', ab: 'wheel', noShadow: 1 });
    const dir = rwDirW(ride.dx, ride.dy); o.dir = dir;
    items.push({ k: ride.x + ride.y + 0.4, fn: () => { rwScooter([ride.x, ride.y, 0], { dir }); rwHuman(o.who || 'heroU', [ride.x - 0.18 * ride.dx, ride.y - 0.18 * ride.dy, 0.3], o); } }); }
  else if (ST.scoot10) items.push({ k: ST.scoot10[0] + ST.scoot10[1] + 0.3, fn: () => rwScooter([ST.scoot10[0], ST.scoot10[1], 0], { f: ST.scoot10[2] || 1 }) });
  wActors(t, items); wDraw(items); c10Gps(t);
}
