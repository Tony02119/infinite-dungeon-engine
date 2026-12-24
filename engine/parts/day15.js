// =================================================================== Day 15 additions (13 Nov 2026)
// THE WORLD GETS BIGGER: nine new forests round the old one (swamp, black forest, ice, blood, canyons, stone, miracle, celestial, diamond) and plains,
// drawn procedurally (a painted map texture when far, live trees when near). THE ROT KING: a rat as tall as the Great Hall, a crown of bones,
// a swamp shaman on its back, a tide of toxic rats, a green breath, a dome of black water. The west is destroyed (mine, houses outside the walls,
// the west gate of the second wall, a wedge between the walls). THE MAGIC ARCHERS: arrows of flame, of lightning, and one arrow that grows.
// ST keys: rkx15 rky15 rkdir15 rks15 rkrise15 rkwalk15 rkroar15 rkbreath15 rkdead15 rknosham15 rkstuck15 · dome15 domehit15 bounce15 ·
//          tide15 (front, 0..1 of the path) tideL15 tideN15 tideflow15 · rotA15 rotB15 fog15 mine15 breach15 · volley15 + ST.arw15 · giant15 + ST.ga15 · deyes15
let D15 = null, TEX15 = null;
const LF15 = (x, y, h) => [x, y - h * 0.7];
const BIO15 = [
  { g: [0.07, 0.14, 0.06], c: [[0.10, 0.27, 0.13], [0.13, 0.34, 0.16], [0.18, 0.40, 0.17], [0.10, 0.27, 0.13], [0.13, 0.34, 0.16], [0.52, 0.30, 0.10]], d: 0.92, s: 'round' },                       // 0 the endless green wood
  { g: [0.24, 0.27, 0.10], c: [[0.36, 0.40, 0.12], [0.44, 0.46, 0.16], [0.26, 0.33, 0.16]], d: 0.55, s: 'droop' },                       // 1 swamp
  { g: [0.06, 0.05, 0.09], c: [[0.09, 0.07, 0.13], [0.14, 0.10, 0.20], [0.05, 0.05, 0.08]], d: 0.9, s: 'dead' },                         // 2 black forest
  { g: [0.82, 0.89, 0.95], c: [[0.16, 0.34, 0.36], [0.22, 0.42, 0.44], [0.28, 0.48, 0.50]], d: 0.8, s: 'fir' },                          // 3 ice
  { g: [0.22, 0.05, 0.06], c: [[0.58, 0.07, 0.09], [0.78, 0.12, 0.11], [0.42, 0.04, 0.08]], d: 0.9, s: 'round' },                        // 4 blood
  { g: [0.82, 0.58, 0.36], c: [[0.80, 0.44, 0.24], [0.68, 0.34, 0.19], [0.88, 0.54, 0.30]], d: 0.3, s: 'mesa' },                         // 5 canyons
  { g: [0.38, 0.39, 0.40], c: [[0.54, 0.54, 0.56], [0.64, 0.64, 0.66], [0.44, 0.44, 0.48]], d: 0.75, s: 'pillar' },                      // 6 stone
  { g: [0.36, 0.62, 0.42], c: [[0.97, 0.58, 0.82], [0.52, 0.91, 0.96], [0.78, 0.64, 0.99], [0.99, 0.91, 0.58]], d: 0.8, s: 'round', glow: 1 },   // 7 miracle
  { g: [0.64, 0.80, 0.96], c: [[0.96, 0.97, 1.0], [0.84, 0.92, 1.0], [1.0, 0.94, 0.74]], d: 0.6, s: 'round', glow: 1 },                  // 8 celestial
  { g: [0.86, 0.80, 0.98], c: [[0.98, 0.62, 0.92], [0.62, 0.95, 1.0], [0.78, 0.70, 1.0]], d: 0.85, s: 'crystal', glow: 1 },                // 9 diamond
  { g: [0.44, 0.62, 0.27], c: [[0.20, 0.48, 0.22], [0.28, 0.56, 0.24]], d: 0.05, s: 'round' },                                           // 10 plains
];
function vn15(x, y) { const ix = Math.floor(x), iy = Math.floor(y), fx = x - ix, fy = y - iy, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy);
  return lerp(lerp(hash(ix, iy * 57 + 11), hash(ix + 1, iy * 57 + 11), u), lerp(hash(ix, iy * 57 + 68), hash(ix + 1, iy * 57 + 68), u), v); }
function biome15(x, y) {
  const wx = x + 1500 * (vn15(x / 2800 + 7.3, y / 2800) - 0.5) + 380 * (vn15(x / 640, y / 640 + 3.1) - 0.5), wy = y + 1500 * (vn15(x / 2800, y / 2800 + 19.7) - 0.5) + 380 * (vn15(x / 640 + 5.2, y / 640) - 0.5);
  let best = 0, bv = 1;
  for (const b of D15.biomes) for (const l of b.lobes) { const d = Math.hypot(wx - l[0], wy - l[1]) / l[2]; if (d < bv) { bv = d; best = b.id; } }
  return best;
}
function free15(x, y, far) {                                                            // far: only the places are kept free (the far map also covers the old forest with clumps)
  const O = D15.occ, i = Math.floor((x - O.x0) / O.cell), j = Math.floor((y - O.y0) / O.cell);
  if (i >= 0 && j >= 0 && i < O.w && j < O.h && (far ? O.prows : O.rows)[j].charCodeAt(i) === 49) return false;
  for (const c of D15.clear) if ((x - c[0]) ** 2 + (y - c[1]) ** 2 < c[2] * c[2]) return false;
  return true;
}
const CELLS15 = new Map();
function cell15(cs, i, j) {
  const key = cs * 1e10 + (i + 40000) * 1e5 + (j + 40000); let o = CELLS15.get(key); if (o !== undefined) return o;
  const x = (i + 0.15 + 0.7 * hash(i, j * 31 + cs)) * cs, y = (j + 0.15 + 0.7 * hash(i * 17 + 5, j + cs)) * cs, Bd = D15.bounds; o = 0;
  if (x > Bd[0] && x < Bd[1] && y > Bd[2] && y < Bd[3]) { const b = biome15(x, y);
    if (hash(i * 7 + 3, j * 13 + 1) < BIO15[b].d && free15(x, y, cs === 330) && !(D16 && clr16(x, y, 0))) o = { x, y, b, s: cs / 46 * (0.75 + 0.5 * hash(i, j + 99)), k: Math.floor(hash(i * 3 + 1, j * 7 + 2) * 1000) }; }
  CELLS15.set(key, o); return o;
}
function initDay15() {                                                                  // lazy: needs ALLH and the data of the other days
  if (D15.init) return; D15.init = 1;
  const T = D15.tide, C = [0]; for (let k = 1; k < T.length; k++) C.push(C[k - 1] + Math.hypot(T[k][0] - T[k - 1][0], T[k][1] - T[k - 1][1]));
  D15.tl = C; D15.tL = C[C.length - 1];
  D15.clear = [[D15.lair[0], D15.lair[1], 380], [D15.black_spot[0], D15.black_spot[1], 240]];
  for (let s = 0; s < C[3]; s += 140) { const q = tideAt15(s); D15.clear.push([q[0], q[1], 150]); }
  D15.crev = [[19500, -7600], [20300, -4200], [21400, -1200], [22400, 1600], [23800, 4600]];
  const A = [], B = [];
  for (const h of ALLH) { const r = Math.hypot(h.x, h.y), a = (Math.atan2(h.y, h.x) * 180 / PI + 360) % 360;
    if (r > 2360 && a >= 150 && a <= 215) A.push([Math.abs(a - 180), h]); else if (r > 1300 && r < 2338 && Math.abs(a - 180) <= 12) B.push([-r + Math.abs(a - 180) * 10, h]); }
  A.sort((p, q) => p[0] - q[0]).forEach(([, h], i) => { h.rot15 = 1; h.rotk = i / A.length; });
  B.sort((p, q) => p[0] - q[0]).forEach(([, h], i) => { h.rot15 = 2; h.rotk = i / B.length; });
}
function day15Data() {
  if (!D15) return;
  const d14 = C3.day14_count || 0;
  for (const h of H3) if (d14 && h.n - 5000 >= d14) { h.day = 15; h.k15 = h.n - 5000 - d14; }
}
const rot15h = h => h.rot15 && sv(h.rot15 === 1 ? 'rotA15' : 'rotB15', 0) > h.rotk;
function slime15(h, t) {                                                                // toxic ooze on the rubble, a wisp of green smoke
  if (h.n % 3) return; const k = h.sc / 0.19 * 1.25, f = 0.8 + 0.2 * Math.sin(t * 3 + h.n);
  ell(h.x + 1, h.y + 2, 7 * k * f, 4 * k * f); fs('rgba(84,140,40,0.6)'); ell(h.x - 2 * k, h.y + 1, 2.4 * k, 1.5 * k); fs('rgba(150,220,80,0.7)');
  if (h.n % 9 === 0) for (let j = 0; j < 3; j++) { const u = (t * 0.25 + hash(h.n, j)) % 1, p = P(h.x + Math.sin(u * 5 + j) * 3, h.y, 4 + u * 26 * k); ell(p[0], p[1], (2 + 5 * u) * k, (1.6 + 4 * u) * k); fs(`rgba(110,170,70,${0.35 * (1 - u)})`); }
  if (h.n % 9 === 0) addLight(h.x, h.y, 4, 40, [0.5, 1, 0.3], 0.4);
}
// ---------------------------------------------------------------- one tree of a biome (lod 0 near, 1 middle, 2 far texture)
function tree15(o, t, lod) {
  const B = BIO15[o.b], s = o.s, x = o.x, y = o.y, c = B.c[o.k % B.c.length], c2 = B.c[(o.k + 1) % B.c.length], R = 15 * s, H = 30 * s, sway = lod ? 0 : Math.sin(t * 1.2 + o.k) * 0.8 * s;
  if (lod === 0 && B.s !== 'mesa') { ell(x + 5 * s, y + 3 * s, R * 0.9, R * 0.5); fs('rgba(0,0,0,0.28)'); }
  if (B.s === 'fir') {
    if (!lod) line([[x, y], LF15(x, y, H * 0.5)], '#3a2a1c', 2.4 * s);
    for (let k = 0; k < 3; k++) { const w = R * (1 - k * 0.26), a = LF15(x - w, y, H * (0.25 + k * 0.4)), b = LF15(x + w, y, H * (0.25 + k * 0.4)), p = LF15(x + sway, y, H * (1.05 + k * 0.4));
      poly([a, b, p]); fs(css(k % 2 ? c2 : c)); if (lod < 2 || k === 2) { poly([[lerp(a[0], p[0], 0.5), lerp(a[1], p[1], 0.5)], [lerp(b[0], p[0], 0.5), lerp(b[1], p[1], 0.5)], p]); fs('rgba(240,248,255,0.92)'); } }
    return;
  }
  if (B.s === 'mesa' || B.s === 'pillar') {
    const pil = B.s === 'pillar', n = pil ? 6 : 7, rr = pil ? R * 0.5 : R * (1.5 + 1.2 * hash(o.k, 3)), hh = pil ? H * (1.1 + 1.2 * hash(o.k, 4)) : H * (0.7 + 0.8 * hash(o.k, 5)), ring = z => { const pts = []; for (let k = 0; k < n; k++) { const a = k / n * 2 * PI + o.k, q = rr * (0.75 + 0.4 * hash(o.k, k + 9)); pts.push(LF15(x + Math.cos(a) * q, y + Math.sin(a) * q * 0.62, z)); } return pts; };
    if (!lod) { ell(x + rr * 0.5, y + rr * 0.3, rr * 1.2, rr * 0.6); fs('rgba(0,0,0,0.25)'); }
    const st = lod === 2 ? 2 : 5; for (let k = 0; k <= st; k++) { poly(ring(hh * k / st)); fs(css(c2.map(v => v * (0.55 + 0.25 * k / st)))); }
    poly(ring(hh)); fs(css(c), css(c2.map(v => v * 0.5)), 0.6 * s);
    if (pil && o.k % 3 === 0) { const p = LF15(x, y, hh + R * 0.3); ell(p[0], p[1], R * 0.95, R * 0.6); fs(css(c.map(v => v * 0.9)), css(c2.map(v => v * 0.5)), 0.6 * s); if (!lod) line([[p[0] - R * 0.5, p[1]], [p[0], p[1] + R * 0.2], [p[0] + R * 0.4, p[1] - R * 0.2]], 'rgba(40,40,44,0.5)', 0.6 * s); }
    return;
  }
  if (B.s === 'crystal') {
    for (let k = 0; k < (lod === 2 ? 2 : 3); k++) { const dx = (k - 1) * R * 0.55, hh = H * (0.9 + 1.1 * hash(o.k, k + 2)), w = R * 0.34, b0 = [x + dx - w, y], b1 = [x + dx + w, y], tp = LF15(x + dx * 1.7, y, hh), md = LF15(x + dx * 1.2, y + 2 * s, hh * 0.3);
      poly([b0, md, tp]); fs(css(c)); poly([md, b1, tp]); fs(css(c2.map(v => v * 0.8)));
      if (!lod) line([md, tp], 'rgba(255,255,255,0.9)', 0.6 * s); }
    if (lod < 2 && (o.k + Math.floor(t * 2)) % 7 === 0) { const p = LF15(x, y, H * 1.4); ell(p[0], p[1], 2.2 * s, 2.2 * s); fs('rgba(255,255,255,0.95)'); }
    return;
  }
  if (B.s === 'dead') {
    if (lod < 2) { const tp = LF15(x + sway, y, H * 1.1); line([[x, y], tp], '#0c0a12', 3 * s);
      for (let k = 0; k < 5; k++) { const z = H * (0.45 + 0.14 * k), a = LF15(x, y, z), sd = k % 2 ? 1 : -1, e = LF15(x + sd * R * (0.9 - 0.1 * k) + sway, y, z + H * 0.35); line([a, [(a[0] + e[0]) / 2, a[1] - 2 * s], e], '#100c18', 1.6 * s); } }
    const p = LF15(x + sway, y, H * 0.95); ell(p[0], p[1], R * 0.9, R * 0.62); fs(css(c), 'rgba(110,60,170,0.5)', 0.8 * s); ell(p[0] - R * 0.2, p[1] - R * 0.2, R * 0.5, R * 0.34); fs(css(c2));
    return;
  }
  const dr = B.s === 'droop', p = LF15(x + sway, y, H * (dr ? 0.6 : 0.85)), rx = R * (dr ? 1.25 : 1), ry = R * (dr ? 0.62 : 0.78);
  if (!lod) line([[x, y], p], dr ? '#2a2414' : '#3a2a1c', 2.6 * s);
  ell(p[0], p[1], rx, ry); fs(css(c.map(v => v * 0.72))); ell(p[0] - rx * 0.16, p[1] - ry * 0.22, rx * 0.74, ry * 0.72); fs(css(c));
  if (lod < 2) { ell(p[0] - rx * 0.3, p[1] - ry * 0.42, rx * 0.36, ry * 0.32); fs(css(c.map(v => Math.min(1, v * 1.25)))); }
  if (dr && !lod) for (let k = -2; k <= 2; k++) line([[p[0] + k * rx * 0.36, p[1] + ry * 0.5], [p[0] + k * rx * 0.4 + sway, p[1] + ry * 0.5 + 9 * s]], css(c2.map(v => v * 0.8)), 0.9 * s);
  if (B.glow && lod < 2 && (o.k + Math.floor(t * 1.5)) % 5 === 0) { ell(p[0] + rx * 0.3, p[1] - ry * 0.5, 1.8 * s, 1.8 * s); fs('rgba(255,255,255,0.95)'); }
}
function pools15(box, lod) {                                                            // swamp water, frozen lakes, pools of blood, glowing ponds
  const cs = 520, COL = { 1: ['#16302a', 'rgba(170,190,70,0.7)'], 3: ['#bfe3f2', '#ffffff'], 4: ['#5a0a0e', '#8a1418'], 7: ['#7fe9f2', '#d8ffff'] };
  for (let j = Math.floor(box[2] / cs); j <= Math.floor(box[3] / cs); j++) for (let i = Math.floor(box[0] / cs); i <= Math.floor(box[1] / cs); i++) {
    const x = (i + 0.5) * cs, y = (j + 0.5) * cs, b = biome15(x, y), C = COL[b]; if (!C || hash(i * 5 + 2, j * 9 + 4) > (b === 1 ? 0.85 : 0.5) || !free15(x, y) || (D16 && clr16(x, y, 190))) continue;
    const rx = 80 + 130 * hash(i, j * 3 + 7), ry = rx * 0.6; ell(x, y, rx + 8, ry + 6); fs(C[1]); ell(x, y, rx, ry); fs(C[0]);
    if (lod < 2) { if (b === 3) for (let k = 0; k < 4; k++) { const a = hash(i + k, j) * 6.28; line([[x, y], [x + Math.cos(a) * rx * 0.8, y + Math.sin(a) * ry * 0.8]], 'rgba(255,255,255,0.7)', 1.2); }
      if (b === 1) for (let k = 0; k < 7; k++) { const a = hash(i, j + k) * 6.28, r = hash(i + k, j + 3); ell(x + Math.cos(a) * rx * r * 0.8, y + Math.sin(a) * ry * r * 0.8, 9, 6); fs('rgba(70,120,50,0.9)'); } }
  }
  if (inBox(21500, -1500, box, 7000)) { line(D15.crev, '#7a4424', 300); line(D15.crev, '#3a1c10', 190); line(D15.crev, '#3f8fb0', 26); }
}
function buildTex15() {
  const [x0, x1, y0, y1] = D15.bounds, U = 16, W = Math.round((x1 - x0) / U), H = Math.round((y1 - y0) / U), gw = Math.ceil(W / 4), gh = Math.ceil(H / 4);
  const small = new OffscreenCanvas(gw, gh), sx = small.getContext('2d'), im = sx.createImageData(gw, gh);
  for (let j = 0; j < gh; j++) for (let i = 0; i < gw; i++) { const x = x0 + (i + 0.5) * 64, y = y0 + (j + 0.5) * 64, b = biome15(x, y), g = BIO15[b].g, n = 0.86 + 0.28 * vn15(x / 300, y / 300 + 40), k = (j * gw + i) * 4;
    im.data[k] = g[0] * 255 * n; im.data[k + 1] = g[1] * 255 * n; im.data[k + 2] = g[2] * 255 * n; im.data[k + 3] = free15(x, y) ? 255 : 0; }
  sx.putImageData(im, 0, 0);
  const g = new OffscreenCanvas(W, H), f = new OffscreenCanvas(W, H), keep = ctx, box = [x0, x1, y0, y1];
  ctx = g.getContext('2d'); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(small, 0, 0, W, H); ctx.setTransform(1 / U, 0, 0, 1 / U, -x0 / U, -y0 / U); pools15(box, 2);
  ctx = f.getContext('2d'); ctx.setTransform(1 / U, 0, 0, 1 / U, -x0 / U, -y0 / U);
  const cs = 330; for (let j = Math.floor(y0 / cs); j <= Math.floor(y1 / cs); j++) for (let i = Math.floor(x0 / cs); i <= Math.floor(x1 / cs); i++) { const o = cell15(cs, i, j); if (o) tree15(o, 0, 2); }
  const tile = new OffscreenCanvas(256, 256); ctx = tile.getContext('2d'); ctx.fillStyle = css(BIO15[0].g); ctx.fillRect(0, 0, 256, 256);          // the endless wood beyond the map
  for (let k = 0; k < 150; k++) { const tx = hash(k, 1581) * 256, ty = Math.floor(k / 150 * 256), r = 5 + 4 * hash(k, 1583), c = BIO15[0].c[k % 6];
    for (const ox of [-256, 0, 256]) for (const oy of [-256, 0, 256]) { ell(tx + ox, ty + oy, r, r * 0.78); fs(css(c.map(v => v * 0.72))); ell(tx + ox - r * 0.16, ty + oy - r * 0.2, r * 0.74, r * 0.56); fs(css(c)); } }
  ctx = keep; TEX15 = { g, f, x0, y0, w: x1 - x0, h: y1 - y0, pat: ctx.createPattern(tile, 'repeat') };
}
// ---------------------------------------------------------------- ground
function drawGround15(t, box) {
  if (!D15) return; initDay15();
  if (!inBox(-3000, 0, box, 1) || sc < 0.5 || box[0] < -3400) {                          // the new world (skipped when the camera stays inside the old village)
    if (!TEX15) buildTex15();
    const T = TEX15, far = sc < 0.09;
    if (far) { T.pat.setTransform(new DOMMatrix().scale(16)); ctx.fillStyle = T.pat;
      for (const [a, b, c2, d2] of [[box[0], T.x0, box[2], box[3]], [T.x0 + T.w, box[1], box[2], box[3]], [T.x0, T.x0 + T.w, box[2], T.y0], [T.x0, T.x0 + T.w, T.y0 + T.h, box[3]]]) if (b > a && d2 > c2) ctx.fillRect(a, c2, b - a, d2 - c2); }
    ctx.drawImage(T.g, T.x0, T.y0, T.w, T.h);
    if (far) ctx.drawImage(T.f, T.x0, T.y0, T.w, T.h);
    else { pools15(box, sc < 0.55 ? 1 : 0); lair15(t, box);
      if (sc < 0.55) { const cs = sc < 0.2 ? 150 : 80; for (let j = Math.floor((box[2] - 60) / cs); j <= Math.floor((box[3] + 200) / cs); j++) for (let i = Math.floor(box[0] / cs); i <= Math.floor(box[1] / cs); i++) { const o = cell15(cs, i, j); if (o) tree15(o, t, 1); } } }
  }
  rotGround15(t, box); drawTide15(t, box);
}
function lair15(t, box) {                                                               // the black pool of the Rot King: scum, bubbles, bones, a giant ribcage
  const [x, y] = D15.lair; if (!inBox(x, y, box, 600)) return;
  ell(x, y, 372, 262); fs('#2a3318'); ell(x, y, 340, 236); fs('#0c1512'); ell(x - 40, y - 30, 250, 150); fs('#101d18');
  for (let k = 0; k < 16; k++) { const a = hash(k, 1521) * 6.28, r = Math.sqrt(hash(k, 1522)); ell(x + Math.cos(a) * 300 * r, y + Math.sin(a) * 200 * r, 22 + 30 * hash(k, 1523), 10 + 12 * hash(k, 1524)); fs('rgba(90,130,40,0.5)'); }
  for (let k = 0; k < 14; k++) { const u = (t * 0.4 + hash(k, 1525)) % 1, a = hash(k, 1526) * 6.28, r = hash(k, 1527) * 0.8; ell(x + Math.cos(a) * 300 * r, y + Math.sin(a) * 200 * r, 3 + 9 * u, 2 + 6 * u); fs(null, `rgba(170,230,90,${0.8 * (1 - u)})`, 1.4); }
  for (let k = 0; k < 9; k++) { const bx = x + 250 - k * 16, by = y + 196 + (k % 2) * 6, tp = LF15(bx - 30, by - 20, 60 - Math.abs(k - 4) * 6); ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(bx + 14, tp[1], tp[0], tp[1]); ctx.strokeStyle = '#d9d0b4'; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.stroke(); }
  for (let k = 0; k < 40; k++) { const a = hash(k, 1528) * 6.28, r = 1.02 + 0.12 * hash(k, 1529), bx = x + Math.cos(a) * 340 * r, by = y + Math.sin(a) * 236 * r, a2 = hash(k, 1530) * 3.14; line([[bx - Math.cos(a2) * 9, by - Math.sin(a2) * 5], [bx + Math.cos(a2) * 9, by + Math.sin(a2) * 5]], '#cfc6a8', 2.4); if (k % 5 === 0) { ell(bx, by - 4, 6, 5); fs('#d9d0b4', '#5a5240', 0.8); } }
  const rs = sv('rkrise15', 1), kx = sv('rkx15', 1e9);
  if (rs < 0.45 && Math.hypot(kx - x, sv('rky15', 0) - y) < 400) { const f = (1 - rs / 0.45) * (0.7 + 0.3 * Math.sin(t * 4)); ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (const [ex, ey] of [[150, -4], [186, 14]]) { const g = ctx.createRadialGradient(kx + ex, sv('rky15', 0) + ey, 0, kx + ex, sv('rky15', 0) + ey, 34); g.addColorStop(0, `rgba(255,60,30,${f})`); g.addColorStop(0.25, `rgba(255,40,20,${0.6 * f})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(kx + ex, sv('rky15', 0) + ey, 34, 0, 2 * PI); ctx.fill(); } ctx.restore(); } if (rs < 1 && Math.hypot(kx - x, sv('rky15', 0) - y) < 400) for (let k = 0; k < 4; k++) { const u = (t * 0.7 + k / 4) % 1; ell(kx, sv('rky15', 0) + 10, 120 + 200 * u, 60 + 100 * u); fs(null, `rgba(190,240,120,${0.6 * (1 - u)})`, 3); }
}
function tideAt15(s) {
  const T = D15.tide, C = D15.tl; let k = 0; while (k < T.length - 2 && C[k + 1] < s) k++;
  const u = clamp((s - C[k]) / (C[k + 1] - C[k])), a = T[k], b = T[k + 1], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1;
  return [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), -dy / L, dx / L, dx / L, dy / L];
}
function drawTide15(t, box) {                                                           // thousands of rats flowing along the path, as far as the front
  const N = sv('tideN15', 0); if (N <= 0) return;
  const front = sv('tide15', 0) * D15.tL, tail = sv('tideL15', 0.4) * D15.tL, flow = sv('tideflow15', 1), r0 = Math.max(3.4, 2.0 / sc), near = sc > 0.9, s0 = Math.max(0, front - tail);
  for (let s = s0; s < front; s += 70) { const q = tideAt15(s); if (!inBox(q[0], q[1], box, q[2] + 120)) continue; ell(q[0], q[1], 84 + q[2] * 0.12, q[2] * 0.92); fs(`rgba(14,12,10,${0.07 * Math.min(1, (s - s0) / (tail * 0.4 + 1) + 0.2)})`); }
  for (let k = 0; k < N; k++) {
    const fr = (((hash(k, 1541) - t * 0.045 * flow) % 1) + 1) % 1, s = front - tail * fr * fr; if (s < 0) continue;
    const q = tideAt15(s), off = (hash(k, 1542) - 0.5) * 2 * q[2] * (0.35 + 0.65 * hash(k, 1543)), wob = Math.sin(t * 9 + k) * 3, x = q[0] + q[3] * off + q[5] * wob, y = q[1] + q[4] * off + q[6] * wob;
    if (!inBox(x, y, box, 10)) continue;
    const g = 0.10 + 0.08 * hash(k, 1544); ell(x, y, r0 * 1.5, r0, Math.atan2(q[6], q[5])); fs(`rgb(${g * 255 | 0},${g * 235 | 0},${g * 215 | 0})`);
    if (near) { line([[x - q[5] * flow * r0 * 1.4, y - q[6] * flow * r0 * 1.4], [x - q[5] * flow * r0 * 3.6, y - q[6] * flow * r0 * 3.6 + Math.sin(t * 12 + k) * 1.5]], 'rgba(150,110,110,0.9)', 0.8); ell(x + q[5] * flow * r0 * 1.2, y + q[6] * flow * r0 * 1.2 - 0.6, 0.9, 0.9); fs('rgba(170,255,80,1)'); }
  }
}
// ---------------------------------------------------------------- tall things
function draws15(box, draw) {
  if (!D15) return; initDay15();
  if (sc >= 0.55 && (box[0] < -3400 || box[1] > 16000 || box[2] < -9000 || box[3] > 4400)) { const cs = 46;
    for (let j = Math.floor((box[2] - 40) / cs); j <= Math.floor((box[3] + 80) / cs); j++) for (let i = Math.floor(box[0] / cs); i <= Math.floor(box[1] / cs); i++) { const o = cell15(cs, i, j); if (o) draw.push([o.y, 42, { tr: o }]); } }
  const kx = sv('rkx15', 1e9), ky = sv('rky15', 0);
  if (kx < 1e8 && inBox(kx, ky, box, 900)) { draw.push([ky + 40, 42, 'king']); if (sv('dome15', 0) > 0) draw.push([ky + 230, 42, 'dome']); if (sv('bounce15', 0) > 0) draw.push([ky + 5000, 42, 'bounce']); }
  if (sv('breach15', 0) > 0 && inBox(D15.gate2[0], D15.gate2[1], box, 300)) draw.push([D15.gate2[1] + 70, 42, 'breach']);
  if (inBox(D15.mine[0], D15.mine[1], box, 400)) draw.push([D15.mine[1] + 60, 42, 'mine']);
  if (ST.arw15 && sv('volley15', 0) > 0) draw.push([box[3] + 9000, 42, 'volley']);
  if (ST.ga15 && sv('giant15', 0) > 0 && sv('giant15', 0) < 1) draw.push([box[3] + 9001, 42, 'giant']);
  if (sv('fog15', 0) > 0) draw.push([box[3] + 8000, 42, 'fog']);
  if (sv('deyes15', 0) > 0) draw.push([box[3] + 8500, 42, 'deyes']);
  if (sc >= 0.09 && sc < 3 && (box[0] < -4000 || box[2] < -9500)) draw.push([box[3] + 7000, 42, { mist: box }]);
}
function drawPart15(o, t) {
  if (o.tr) return tree15(o.tr, t, 0);
  if (o === 'king') return drawRotKing15(t);
  if (o === 'dome') return drawDome15(t);
  if (o === 'bounce') return drawBounce15(t);
  if (o === 'breach') return drawBreach15(t);
  if (o === 'mine') return drawMine15(t);
  if (o === 'volley') return drawVolley15(t);
  if (o === 'giant') return drawGiant15(t);
  if (o === 'fog') return drawFog15(t);
  if (o === 'deyes') return drawDarkEyes15(t);
  if (o.mist) return drawMist15(t, o.mist);
}
function drawMist15(t, box) {                                                           // green mist on the swamp, purple fog in the black forest, clouds over the celestial forest
  const cs = 700, COL = { 1: '150,200,90', 2: '120,70,180', 8: '255,255,255' };
  for (let j = Math.floor(box[2] / cs); j <= Math.floor(box[3] / cs); j++) for (let i = Math.floor(box[0] / cs); i <= Math.floor(box[1] / cs); i++) {
    const x = (i + hash(i, j)) * cs + Math.sin(t * 0.15 + i) * 120, y = (j + hash(j, i + 3)) * cs, b = biome15(x, y), C = COL[b]; if (!C) continue;
    const r = 300 + 260 * hash(i + 7, j), a = b === 8 ? 0.75 : 0.34, yy = y - (b === 8 ? 160 : 30); ctx.save(); ctx.translate(x, yy); ctx.scale(1, 0.42); const g = ctx.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0, `rgba(${C},${a})`); g.addColorStop(0.6, `rgba(${C},${a * 0.5})`); g.addColorStop(1, `rgba(${C},0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, r, 0, 2 * PI); ctx.fill(); ctx.restore();
  }
}
// ---------------------------------------------------------------- THE ROT KING
function sham15(p, K, t, cast, face) {                                                  // the swamp shaman at screen point p (feet): skull mask, antlers, feather cloak, a staff with a green flame
  const up = cast ? 1 : 0;
  poly([[p[0] - 9 * K, p[1]], [p[0] + 9 * K, p[1]], [p[0] + 5 * K, p[1] - 20 * K], [p[0] - 5 * K, p[1] - 20 * K]]); fs('#2c3a26', '#141c10', 0.8 * K);
  for (let k = -3; k <= 3; k++) line([[p[0] + k * 2.6 * K, p[1] - 3 * K], [p[0] + k * 3 * K, p[1] + 1.5 * K]], ['#7a3a2a', '#c8b060', '#3a6a5a'][(k + 3) % 3], 1.1 * K);
  const h = [p[0] + face * 1.5 * K, p[1] - 25 * K]; ell(h[0], h[1], 5.4 * K, 6 * K); fs('#e6dfc6', '#5a5240', 0.7 * K);
  for (const sd of [-1, 1]) { ell(h[0] + sd * 2.1 * K, h[1] - 0.6 * K, 1.3 * K, 1.7 * K); fs('#0a0a08'); ell(h[0] + sd * 2.1 * K, h[1] - 0.6 * K, 0.6 * K, 0.6 * K); fs('rgba(150,255,80,1)');
    line([[h[0] + sd * 3.6 * K, h[1] - 4.6 * K], [h[0] + sd * 7.5 * K, h[1] - 11 * K], [h[0] + sd * 6 * K, h[1] - 15 * K]], '#d9d0b4', 1.3 * K); line([[h[0] + sd * 7.5 * K, h[1] - 11 * K], [h[0] + sd * 10.5 * K, h[1] - 12.5 * K]], '#d9d0b4', 1 * K); }
  line([[h[0] - 1.6 * K, h[1] + 3.4 * K], [h[0] + 1.6 * K, h[1] + 3.4 * K]], '#0a0a08', 0.8 * K);
  const s0 = [p[0] + face * 9 * K, p[1] - 2 * K], s1 = [p[0] + face * (10 + 2 * up) * K, p[1] - (33 + 9 * up) * K]; line([s0, s1], '#3c2c1c', 1.6 * K);
  const f = 0.8 + 0.2 * Math.sin(t * 11), fr = (3.4 + 3 * up) * K * f; ell(s1[0], s1[1] - fr * 0.6, fr * 0.7, fr); fs('rgba(150,255,70,0.95)'); ell(s1[0], s1[1] - fr * 0.4, fr * 0.36, fr * 0.56); fs('rgba(235,255,190,1)');
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(s1[0], s1[1], 0, s1[0], s1[1], (14 + 22 * up) * K); g.addColorStop(0, `rgba(140,255,70,${0.5 + 0.3 * up})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(s1[0], s1[1], (14 + 22 * up) * K, 0, 2 * PI); ctx.fill(); ctx.restore();
}
function drawRotKing15(t) {
  const x = sv('rkx15', 0), y = sv('rky15', 0), d = sv('rkdir15', 1), K = sv('rks15', 1.3), rise = clamp(sv('rkrise15', 1)), dead = clamp(sv('rkdead15', 0)), wk = sv('rkwalk15', 0) * (1 - dead), roar = clamp(sv('rkroar15', 0)), br = clamp(sv('rkbreath15', 0));
  if (rise < 0.03) return; ctx.save(); ctx.globalAlpha = clamp(rise * 2.2);
  const ph = t * 5.2, bob = Math.sin(ph * 2) * 3 * wk, hk = (1 - 0.6 * dead) * (0.25 + 0.75 * rise), sink = (1 - rise) * 46;
  const Q = (dx, dy, h) => L8(x + d * dx * K, y + dy * K, Math.max(0, h * hk + bob - sink) * K);
  const FUR = [0.21, 0.19, 0.18], FURD = [0.09, 0.08, 0.08], FURL = [0.36, 0.32, 0.29], SKIN = [0.66, 0.44, 0.44], BONE = '#e6dfc6';
  ell(x + d * 10 * K, y + 14 * K, 160 * K, 64 * K); fs(`rgba(0,0,0,${0.42 * rise})`);
  const tail = []; for (let j = 0; j <= 22; j++) { const u = j / 22; tail.push(Q(-96 - u * 200, 18 + Math.sin(u * 5 - t * 2.4 * (1 - dead)) * 36 * u, 40 * (1 - u) * (1 - u) + 3)); }
  for (let j = 0; j < 22; j++) line([tail[j], tail[j + 1]], css(SKIN.map(v => v * (0.82 - 0.25 * j / 22))), (16 - 13 * j / 22) * K);
  const leg = (dx, dy, phs, front) => { const sw = Math.sin(ph + phs) * 18 * wk, lf = Math.max(0, Math.cos(ph + phs)) * 10 * wk, hip = Q(dx, dy, 44), foot = Q(dx + sw + (front ? 12 : -4), dy + (dy > 0 ? 18 : -8), lf);
    line([hip, foot], css(FURD), 22 * K); ell(foot[0] + d * 7 * K, foot[1], 14 * K, 7 * K); fs(css(SKIN.map(v => v * 0.8)), css(FURD), K);
    for (let c = -1; c <= 1; c++) line([[foot[0] + d * 14 * K, foot[1] + c * 4 * K], [foot[0] + d * 27 * K, foot[1] + c * 6.5 * K + 2 * K]], BONE, 2.4 * K); };
  leg(-64, -32, 0, false); leg(60, -32, PI, true);
  const hb = Q(-50, 0, 64), ch = Q(36, 0, 60), sq = 0.55 + 0.45 * hk;
  ell(hb[0], hb[1], 78 * K, 58 * K * sq); fs(css(FUR), css(FURD), 2 * K); ell(ch[0], ch[1], 66 * K, 50 * K * sq); fs(css(FUR), css(FURD), 2 * K);
  ell((hb[0] + ch[0]) / 2, (hb[1] + ch[1]) / 2 - 4 * K, 72 * K, 44 * K * sq); fs(css(FUR));
  ell(hb[0] - d * 6 * K, hb[1] - 24 * K * sq, 50 * K, 24 * K * sq); fs(css(FURL.map(v => v * 0.75))); ell(ch[0], ch[1] - 22 * K * sq, 40 * K, 20 * K * sq); fs(css(FURL.map(v => v * 0.75)));
  for (let k = 0; k < 70; k++) { const u = hash(k, 1551), v = hash(k, 1552) - 0.5, bx = lerp(hb[0] - d * 60 * K, ch[0] + d * 50 * K, u), by = (hb[1] + ch[1]) / 2 + v * 80 * K * sq; line([[bx, by], [bx - d * 9 * K, by + 6 * K]], k % 4 ? 'rgba(20,18,18,0.55)' : 'rgba(110,100,92,0.5)', 1.6 * K); }
  for (let k = 0; k < 6; k++) { const bx = hb[0] + d * (-34 + k * 15) * K, by = hb[1] + 16 * K * sq; ctx.beginPath(); ctx.moveTo(bx, by - 26 * K * sq); ctx.quadraticCurveTo(bx - d * 10 * K, by, bx + d * 2 * K, by + 22 * K * sq); ctx.strokeStyle = BONE; ctx.lineWidth = 3 * K; ctx.lineCap = 'round'; ctx.stroke(); }   // ribs showing through the rot
  ell(hb[0] + d * 4 * K, hb[1] + 14 * K * sq, 44 * K, 24 * K * sq); fs('rgba(60,20,24,0.45)');
  for (let k = 0; k < 9; k++) { const u = hash(k, 1553), v = hash(k, 1554) - 0.5, bx = lerp(hb[0] - d * 50 * K, ch[0] + d * 40 * K, u), by = (hb[1] + ch[1]) / 2 + v * 60 * K * sq, f = 0.7 + 0.3 * Math.sin(t * 3 + k), r = (5 + 6 * hash(k, 1555)) * K; ell(bx, by, r, r * 0.7); fs(`rgba(130,220,60,${0.85 * f * (1 - dead * 0.6)})`); ell(bx - r * 0.2, by - r * 0.2, r * 0.4, r * 0.3); fs('rgba(220,255,150,0.9)'); }
  leg(-72, 32, PI, false); leg(52, 32, 0, true);
  if (!sv('rknosham15', 0)) sham15(Q(-14, 2, 112), 2.3 * K, t, sv('dome15', 0) > 0.05, d);
  // the head: skull, snout, ears, red eyes, yellow incisors, the crown of bones
  const drop = 22 * dead, hd = Q(114, 8, 62 - drop), sn = Q(170 + 8 * roar, 12, 46 - drop - 4 * roar), jaw = Q(160, 14, 30 - drop - 16 * roar);
  for (const [ex, ey, eh] of [[92, -16, 96 - drop], [90, 26, 92 - drop]]) { const e = Q(ex, ey, eh); ell(e[0], e[1], 15 * K, 19 * K, d * 0.3); fs(css(FURD), '#050505', K); ell(e[0] + d * 2 * K, e[1] + 2 * K, 9 * K, 13 * K, d * 0.3); fs(css(SKIN.map(v => v * 0.85))); }
  if (roar > 0.05) { poly([hd, sn, jaw]); fs('#5a0e14'); line([[sn[0] - d * 6 * K, sn[1] + 6 * K], [jaw[0] - d * 2 * K, jaw[1] - 2 * K]], '#c03040', 5 * K); }
  line([Q(120, 12, 40 - drop - 8 * roar), jaw], css(FUR.map(v => v * 0.9)), 20 * K);
  ell(hd[0], hd[1], 42 * K, 34 * K); fs(css(FUR), css(FURD), 2 * K);
  line([hd, sn], css(FUR), 40 * K); line([[lerp(hd[0], sn[0], 0.5), lerp(hd[1], sn[1], 0.5) - 8 * K], [sn[0], sn[1] - 5 * K]], css(FURL.map(v => v * 0.8)), 14 * K);
  ell(sn[0] + d * 16 * K, sn[1] + 2 * K, 10 * K, 8 * K); fs(css(SKIN), '#3a1418', K);
  for (const sd of [0, 1]) { const tx = sn[0] + d * (4 + sd * 9) * K, ty = sn[1] + 14 * K; poly([[tx - 4 * K, ty], [tx + 4 * K, ty], [tx + 2.4 * K, ty + (30 + 8 * roar) * K], [tx - 1.5 * K, ty + (30 + 8 * roar) * K]]); fs('#e8d680', '#6a5a20', 0.8 * K); }
  for (let k = 0; k < 6; k++) { const a = (k - 2.5) * 0.24; line([[sn[0] + d * 6 * K, sn[1] + 4 * K], [sn[0] + d * (6 + Math.cos(a) * 44) * K, sn[1] + (4 + Math.sin(a) * 44) * K]], 'rgba(230,230,220,0.7)', 0.9 * K); }
  const ea = 1 - dead;
  for (const [ex, ey, eh, r] of [[132, 22, 70 - drop, 8.5], [136, -6, 76 - drop, 6]]) { const e = Q(ex, ey, eh); ell(e[0], e[1], r * K * 1.25, r * K); fs('#160406'); if (ea > 0.02) { ell(e[0], e[1], r * K * 0.9, r * K * 0.74); fs(`rgba(255,40,30,${ea})`); ell(e[0] + d * 1.4 * K, e[1] - 1 * K, r * K * 0.3, r * K * 0.3); fs(`rgba(255,220,180,${ea})`);
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(e[0], e[1], 0, e[0], e[1], r * K * 4.5); g.addColorStop(0, `rgba(255,60,30,${0.6 * ea})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(e[0], e[1], r * K * 4.5, 0, 2 * PI); ctx.fill(); ctx.restore(); } }
  const cr = Q(108, 6, 98 - drop); ell(cr[0], cr[1], 30 * K, 13 * K); fs(null, BONE, 5 * K);
  for (let k = 0; k < 9; k++) { const a = PI + k / 8 * PI, bx = cr[0] + Math.cos(a) * 30 * K, by = cr[1] + Math.sin(a) * 13 * K, ln = (26 + 16 * hash(k, 1556)) * K, tx = bx + Math.cos(a) * 9 * K, ty = by - ln; line([[bx, by], [tx, ty]], BONE, 5 * K); ell(tx, ty, 3.4 * K, 3.4 * K); fs(BONE, '#5a5240', 0.6 * K); line([[bx, by], [tx, ty]], 'rgba(90,82,64,0.5)', 1 * K); }
  for (let k = 0; k < 5; k++) { const a = k / 4 * PI, bx = cr[0] + Math.cos(a) * 30 * K, by = cr[1] + Math.sin(a) * 13 * K; line([[bx, by], [bx + Math.cos(a) * 7 * K, by - (20 + 10 * hash(k, 1557)) * K]], BONE, 4.4 * K); }
  const sk = [cr[0] + d * 22 * K, cr[1] + 9 * K]; ell(sk[0], sk[1], 7 * K, 8 * K); fs(BONE, '#5a5240', 0.8 * K); for (const sd of [-1, 1]) { ell(sk[0] + sd * 2.6 * K, sk[1] - 1 * K, 1.8 * K, 2.2 * K); fs('#0a0a08'); }
  if (sv('rkstuck15', 0) > 0) { const a0 = Q(100, 6, 104 - drop), a1 = Q(330, -30, 300 - drop); line([a0, a1], '#6a4a2a', 9 * K); line([a0, a1], 'rgba(255,230,150,0.55)', 3 * K); for (const sd of [-1, 1]) poly([a1, [a1[0] - d * 34 * K, a1[1] + (26 + sd * 20) * K], [a1[0] - d * 60 * K, a1[1] + (40 + sd * 12) * K]]), fs('rgba(120,220,255,0.9)', '#fff', K); }
  if (br > 0) { const m = Q(182, 14, 34 - drop); for (let k = 0; k < 30; k++) { const u = (t * 0.55 + hash(k, 1558)) % 1, px = m[0] + d * u * 560 * br * K, py = m[1] + (hash(k, 1559) - 0.5) * 300 * u * K + 30 * u * K, r = (22 + 120 * u) * K; ell(px, py, r, r * 0.62); fs(`rgba(${110 + 60 * hash(k, 1560) | 0},225,60,${0.3 * (1 - u) * br})`); } addLight(x + d * 300 * K, y, 40, 500 * K, [0.5, 1, 0.3], 0.8 * br); }
  ctx.restore(); addLight(x + d * 130 * K, y, 70 * K, 160 * K, [1, 0.3, 0.2], 0.9 * ea);
}
function drawDome15(t) {                                                                // the dome of black water
  const x = sv('rkx15', 0), y = sv('rky15', 0), K = sv('rks15', 1.3), a = clamp(sv('dome15', 0)), hit = clamp(sv('domehit15', 0)), R = 215 * K * (0.6 + 0.4 * a), c = L8(x, y + 20 * K, 0), top = c[1] - R * 1.05;
  ell(c[0], c[1], R, R * 0.42); fs(`rgba(6,10,16,${0.55 * a})`, `rgba(120,170,200,${0.7 * a})`, 3 * K);
  ctx.beginPath(); ctx.ellipse(c[0], c[1], R, R * 1.05, 0, PI, 2 * PI); ctx.ellipse(c[0], c[1], R, R * 0.42, 0, 0, PI); ctx.closePath();
  const g = ctx.createRadialGradient(c[0] - R * 0.3, c[1] - R * 0.6, R * 0.1, c[0], c[1] - R * 0.3, R * 1.1); g.addColorStop(0, `rgba(60,90,120,${0.5 * a})`); g.addColorStop(0.5, `rgba(8,14,26,${0.72 * a})`); g.addColorStop(1, `rgba(2,4,10,${0.86 * a})`); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = `rgba(150,200,230,${0.8 * a})`; ctx.lineWidth = 3 * K; ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.ellipse(c[0], c[1], R, R * 1.05, 0, PI, 2 * PI); ctx.ellipse(c[0], c[1], R, R * 0.42, 0, 0, PI); ctx.clip();
  for (let k = 0; k < 7; k++) { const u = (t * 0.5 + k / 7) % 1, yy = lerp(top, c[1] + R * 0.3, u), w = R * Math.sqrt(Math.max(0, 1 - ((yy - c[1]) / (R * 1.05)) ** 2)); ell(c[0], yy, w, w * 0.2); fs(null, `rgba(140,190,220,${0.4 * a * (1 - u)})`, 2.4 * K); }
  for (let k = 0; k < 16; k++) { const dx = (hash(k, 1561) - 0.5) * 1.8 * R, u = (t * 0.8 + hash(k, 1562)) % 1; line([[c[0] + dx, top + u * R * 1.3], [c[0] + dx, top + u * R * 1.3 + 26 * K]], `rgba(90,130,160,${0.5 * a})`, 2 * K); }
  ctx.restore();
  ctx.beginPath(); ctx.ellipse(c[0] - R * 0.35, c[1] - R * 0.62, R * 0.22, R * 0.1, -0.5, 0, 2 * PI); fs(`rgba(210,235,250,${0.35 * a})`);
  if (hit > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.ellipse(c[0], c[1], R * 1.02, R * 1.07, 0, PI, 2 * PI); ctx.strokeStyle = `rgba(170,230,255,${hit})`; ctx.lineWidth = 9 * K; ctx.stroke(); ctx.restore(); }
  addLight(x, y, 80, 300 * K, [0.4, 0.6, 0.9], 0.6 * a);
}
function drawBounce15(t) {                                                              // the mages' lightning bounces off the dome
  const x = sv('rkx15', 0), y = sv('rky15', 0), K = sv('rks15', 1.3), a = clamp(sv('bounce15', 0)), R = 215 * K, c = L8(x, y + 20 * K, 0), seed = Math.floor(t / 0.07);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 4; k++) { if (hash(seed, k + 7) > 0.75) continue; const an = PI * (1.15 + 0.7 * hash(Math.floor(t / 0.3), k)), hx = c[0] + Math.cos(an) * R, hy = c[1] + Math.sin(an) * R * 1.05, sx = hx + (hash(k, 1571) - 0.3) * 700, sy = hy - 1500, ox = hx + Math.cos(an) * 520, oy = hy + Math.sin(an) * 260 + 120;
    const bolt = (p, q, n) => { const pts = [p]; for (let j = 1; j < n; j++) { const u = j / n; pts.push([lerp(p[0], q[0], u) + (hash(seed + j, k) - 0.5) * 70, lerp(p[1], q[1], u) + (hash(seed, j + k * 9) - 0.5) * 50]); } pts.push(q); return pts; };
    for (const [pts, w] of [[bolt([sx, sy], [hx, hy], 12), 1], [bolt([hx, hy], [ox, oy], 7), 0.8]]) { line(pts, `rgba(120,180,255,${0.5 * a})`, 16 * w); line(pts, `rgba(235,245,255,${a})`, 4 * w); }
    const g = ctx.createRadialGradient(hx, hy, 0, hx, hy, 90); g.addColorStop(0, `rgba(220,240,255,${0.9 * a})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(hx, hy, 90, 0, 2 * PI); ctx.fill(); }
  ctx.restore(); addLight(x, y, 150, 700, [0.7, 0.85, 1], a);
}
// ---------------------------------------------------------------- the destroyed west
function drawBreach15(t) {                                                              // the west gate of the second wall, broken: rubble, stumps of towers, dust
  const [gx, gy] = D15.gate2, b = clamp(sv('breach15', 0)), ST0 = [0.62, 0.60, 0.56];
  ell(gx + 30, gy, 120, 120); fs('rgba(20,16,12,0.5)');
  for (let k = 0; k < 60; k++) { const a = hash(k, 1591) * 6.28, r = Math.sqrt(hash(k, 1592)), fl = b < 1 ? (1 - b) * 60 * hash(k, 1593) : 0, x = gx + 20 + Math.cos(a) * 62 * r + b * 70 * hash(k, 1594), y = gy + Math.sin(a) * 96 * r, s = 6 + 12 * hash(k, 1595), h = 4 + 14 * hash(k, 1596) + fl, sh = 0.6 + 0.5 * hash(k, 1597);
    q8([L8(x - s, y, h), L8(x + s, y, h), L8(x + s, y, h + s * 0.9), L8(x - s, y, h + s * 0.9)], css(ST0.map(v => v * sh * 0.8)), 'rgba(40,36,30,0.9)', 0.6); q8([L8(x - s, y, h + s * 0.9), L8(x + s, y, h + s * 0.9), L8(x + s * 0.7, y - s * 0.8, h + s * 0.9), L8(x - s * 1.1, y - s * 0.8, h + s * 0.9)], css(ST0.map(v => v * sh)), 'rgba(40,36,30,0.9)', 0.6); }
  for (const sd of [-1, 1]) { const x = gx, y = gy + sd * 62, bb = L8(x, y, 0), tp = L8(x, y, 34 + 10 * sd); ctx.fillStyle = css(ST0.map(v => v * 0.8)); ctx.fillRect(bb[0] - 17, tp[1], 34, bb[1] - tp[1]); poly([[bb[0] - 17, tp[1]], [bb[0] - 8, tp[1] - 12], [bb[0], tp[1] - 3], [bb[0] + 9, tp[1] - 16], [bb[0] + 17, tp[1]]]); fs(css(ST0), 'rgba(40,36,30,0.9)', 0.8); }
  if (b < 1) for (let k = 0; k < 8; k++) dustAt(gx + 30 + (hash(k, 1598) - 0.5) * 120, gy + (hash(k, 1599) - 0.5) * 180, 30, 1 - b, k + 3);
  for (let k = 0; k < 6; k++) { const u = (t * 0.2 + hash(k, 1600)) % 1, p = L8(gx + 20 + (hash(k, 1601) - 0.5) * 100, gy + (hash(k, 1602) - 0.5) * 150, 20 + u * 220); ell(p[0], p[1], 16 + 44 * u, 12 + 30 * u); fs(`rgba(70,90,60,${0.3 * (1 - u) * b})`); }
}
function rotGround15(t, box) {                                                         // the ground of the destroyed west: sludge where the tide passed
  const A = clamp(sv('rotA15', 0)), B = clamp(sv('rotB15', 0)); if ((A <= 0 && B <= 0) || !inBox(-1900, 0, box, 1700)) return;
  const arc = (r0, r1, a0, a1) => { ctx.beginPath(); ctx.arc(0, 0, r1, a0, a1); ctx.arc(0, 0, r0, a1, a0, true); ctx.closePath(); };
  if (A > 0) { arc(2352, 2440, PI - A * PI / 6, PI + A * 35 * PI / 180); fs('rgba(34,40,16,0.72)'); }
  if (B > 0) { const r0 = lerp(2338, 1290, B); arc(r0, 2338, PI - 12.5 * PI / 180, PI + 12.5 * PI / 180); fs('rgba(34,40,16,0.66)'); }
  for (let k = 0; k < 260; k++) { const inA = k % 4 === 0, a = inA ? PI + (hash(k, 1661) - 0.46) * 1.1 * A : PI + (hash(k, 1661) - 0.5) * 0.42, r = inA ? 2360 + 70 * hash(k, 1662) : lerp(2330, 1300, hash(k, 1662));
    if (!inA && r < lerp(2338, 1290, B)) continue; if (inA && A <= 0) continue; const x = Math.cos(a) * r, y = Math.sin(a) * r, s = 8 + 22 * hash(k, 1663), f = 0.75 + 0.25 * Math.sin(t * 2 + k);
    ell(x, y, s, s * 0.6); fs(`rgba(${k % 3 ? '110,190,50' : '20,24,10'},${0.5 * f})`); }
}
function drawMine15(t) {                                                                // the gold mine: a rocky mound, the timbered mouth, rails, carts of gold, huts; destroyed with mine15
  const [mx, my] = D15.mine, m = clamp(sv('mine15', 0)), RK = [0.46, 0.42, 0.38];
  ell(mx, my + 20, 190, 110); fs('#5a4a34');
  for (let k = 0; k <= 6; k++) { const pts = []; for (let j = 0; j < 9; j++) { const a = j / 9 * 6.283, q = (150 - k * 17) * (0.8 + 0.4 * hash(j, 1671)); pts.push(L8(mx + Math.cos(a) * q, my - 50 + Math.sin(a) * q * 0.5, k * 15 * (1 - 0.55 * m))); } poly(pts); fs(css(RK.map(v => v * (0.6 + 0.07 * k))), 'rgba(40,34,28,0.6)', 0.8); }
  const e0 = L8(mx - 26, my - 10, 0), e1 = L8(mx + 26, my - 10, 44 * (1 - 0.6 * m)); ctx.fillStyle = '#0c0a08'; ctx.fillRect(e0[0], e1[1], e1[0] - e0[0], e0[1] - e1[1]);
  if (m < 0.5) { line([e0, [e0[0], e1[1]]], '#6b4a2a', 7); line([[e1[0], e0[1]], e1], '#6b4a2a', 7); line([[e0[0] - 6, e1[1]], [e1[0] + 6, e1[1]]], '#7a5632', 8); }
  for (const sd of [-1, 1]) line([[mx + sd * 7, my - 8], [mx + sd * 7 + 150, my + 70]], '#3a3a40', 1.6); for (let k = 0; k < 12; k++) line([[mx - 9 + k * 12.5, my - 8 + k * 6.5], [mx + 9 + k * 12.5, my - 8 + k * 6.5]], '#5a4028', 1.6);
  for (const [cx, cy] of [[mx + 60, my + 24], [mx + 118, my + 54]]) { const a = L8(cx - 11, cy, 4 * (1 - m)), b = L8(cx + 11, cy, 15 * (1 - m) + 4); ctx.fillStyle = '#5a4028'; ctx.fillRect(a[0], b[1], 22, a[1] - b[1]); ell((a[0] + b[0]) / 2, b[1], 11, 5); fs(m > 0.5 ? '#3a4a20' : '#f0c84a', '#8a6a20', 0.8); }
  for (const [hx, hy] of [[mx - 120, my + 50], [mx - 70, my + 78], [mx + 10, my + 86]]) { if (m > 0.5) { ell(hx, hy, 17, 11); fs('rgba(30,24,18,0.8)'); line([L8(hx - 12, hy, 1), L8(hx + 10, hy - 4, 9)], '#4a3420', 3); continue; }
    q8([L8(hx - 14, hy, 0), L8(hx + 14, hy, 0), L8(hx + 14, hy, 15), L8(hx - 14, hy, 15)], '#8a6844', '#3a2814', 0.8); poly([L8(hx - 17, hy + 1, 14), L8(hx + 17, hy + 1, 14), L8(hx, hy - 8, 30)]); fs('#7a3424', '#3a1810', 0.8); }
  if (m > 0) { ell(mx - 10, my + 30, 120 * m, 60 * m); fs(`rgba(110,200,50,${0.5 * m})`);
    for (let k = 0; k < 9; k++) { const u = (t * 0.16 + hash(k, 1615)) % 1, p = L8(mx + (hash(k, 1616) - 0.5) * 200, my + (hash(k, 1617) - 0.5) * 90, 10 + u * 300); ell(p[0], p[1], 20 + 60 * u, 14 + 40 * u); fs(`rgba(60,70,50,${0.4 * (1 - u) * m})`); } }
}
function drawFog15(t) {                                                                 // the green cloud lying on the destroyed west
  const f = sv('fog15', 0), front = sv('tide15', 0) * D15.tL;
  for (let k = 0; k < 70; k++) { const s = D15.tl[3] + hash(k, 1621) * (D15.tL - D15.tl[3]); if (s > front) continue; const q = tideAt15(s), off = (hash(k, 1622) - 0.5) * 2 * q[2], x = q[0] + q[3] * off + Math.sin(t * 0.3 + k) * 30, y = q[1] + q[4] * off, r = 90 + 130 * hash(k, 1623), p = L8(x, y, 30);
    ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(1, 0.5); const g = ctx.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0, `rgba(150,230,70,${0.2 * f})`); g.addColorStop(1, 'rgba(120,210,60,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, r, 0, 2 * PI); ctx.fill(); ctx.restore(); }
}
// ---------------------------------------------------------------- the magic archers' arrows
function arrowSrc15(i) { const A = ST.arw15; if (A.from) return A.from[i % A.from.length]; const [cx, cy, r, a0, a1, z] = A.arc, a = lerp(a0, a1, hash(i, 1631)); return [cx + Math.cos(a) * r, cy + Math.sin(a) * r, z]; }
function drawVolley15(t) {                                                              // ST.arw15 = { from: [[x, y, z]…] or arc: [cx, cy, r, a0, a1, z], to: [x, y, z], n, kind: 'fire' | 'bolt' | 'mix', spread, grow }
  const A = ST.arw15, v = sv('volley15', 0), n = A.n || 40, sp = A.spread ?? 60;
  ctx.save();
  for (let i = 0; i < n; i++) {
    const o = hash(i, 1632) * 0.5, u = (v - o) / 0.5; if (u <= 0 || u > 1.25) continue;
    const s = arrowSrc15(i), tg = [A.to[0] + (hash(i, 1633) - 0.5) * sp * 2, A.to[1] + (hash(i, 1634) - 0.5) * sp, A.to[2] * (0.4 + 0.8 * hash(i, 1635))], bolt = A.kind === 'bolt' || (A.kind === 'mix' && i % 2), col = bolt ? '80,190,255' : '255,120,20', arc = Math.hypot(tg[0] - s[0], tg[1] - s[1]) * 0.16;
    const at = uu => L8(lerp(s[0], tg[0], uu), lerp(s[1], tg[1], uu), lerp(s[2], tg[2], uu) + Math.sin(PI * uu) * arc), gr = 1 + (A.grow || 0) * Math.min(1, u);
    if (u <= 1) { const pts = []; for (let j = 0; j <= 6; j++) { const q = at(Math.max(0, u - 0.1 + j / 6 * 0.1)); pts.push(bolt && j % 2 && j < 6 ? [q[0] + (hash(i + j, Math.floor(t * 30)) - 0.5) * 10, q[1] + (hash(j, i + Math.floor(t * 30)) - 0.5) * 10] : q); }
      line(pts, 'rgba(30,16,8,0.45)', 6 * gr); line(pts, `rgba(${col},0.95)`, 3.6 * gr); line(pts, 'rgba(255,252,235,0.95)', 1.2 * gr); const h = pts[6]; ell(h[0], h[1], 3.6 * gr, 3.6 * gr); fs(`rgba(${col},1)`, 'rgba(255,255,255,0.9)', 0.8); }
    else { const e = (u - 1) / 0.25, h = at(1), r = (10 + 46 * e) * gr; ell(h[0], h[1], r, r * 0.7); fs(`rgba(${col},${0.75 * (1 - e)})`); ell(h[0], h[1], r * 0.45, r * 0.3); fs(`rgba(255,250,220,${0.8 * (1 - e)})`); }
  }
  ctx.restore(); addLight(A.to[0], A.to[1], A.to[2], 400, A.kind === 'bolt' ? [0.6, 0.8, 1] : [1, 0.6, 0.25], 0.8 * Math.min(1, v * 2));
}
function drawGiant15(t) {                                                               // ST.ga15 = { from: [x, y, z], to: [x, y, z] } : one arrow that grows as tall as a tower
  const G = ST.ga15, u = clamp(sv('giant15', 0)), e = u * u, k = 1 + 26 * e, at = uu => L8(lerp(G.from[0], G.to[0], uu), lerp(G.from[1], G.to[1], uu), lerp(G.from[2], G.to[2], uu) + Math.sin(PI * uu) * 120);
  const h = at(u), b = at(Math.max(0, u - 0.02)), dx = h[0] - b[0], dy = h[1] - b[1], L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, len = 12 * k, tl = [h[0] - ux * len, h[1] - uy * len];
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let j = 0; j < 12; j++) { const q = at(Math.max(0, u - j * 0.02)); ell(q[0], q[1], (3 + j) * (1 + k * 0.12), (3 + j) * (1 + k * 0.12)); fs(`rgba(${j % 2 ? '120,220,255' : '255,220,120'},${0.3 * (1 - j / 12)})`); } ctx.restore();
  line([tl, h], 'rgba(40,140,255,0.9)', 1.3 * k); line([tl, h], '#ffe9a8', 0.8 * k); line([tl, h], '#ffffff', 0.25 * k);
  poly([[h[0] + ux * 2.2 * k, h[1] + uy * 2.2 * k], [h[0] - ux * 1.4 * k - uy * 1.3 * k, h[1] - uy * 1.4 * k + ux * 1.3 * k], [h[0] - ux * 1.4 * k + uy * 1.3 * k, h[1] - uy * 1.4 * k - ux * 1.3 * k]]); fs('#f4fbff', 'rgba(120,220,255,1)', 0.25 * k);
  for (const sd of [-1, 1]) { poly([tl, [tl[0] - ux * 2.4 * k + sd * uy * 1.5 * k, tl[1] - uy * 2.4 * k - sd * ux * 1.5 * k], [tl[0] + ux * 2 * k, tl[1] + uy * 2 * k]]); fs('rgba(120,220,255,0.9)'); }
  addLight(lerp(G.from[0], G.to[0], u), lerp(G.from[1], G.to[1], u), 100, 300 + 400 * e, [0.7, 0.9, 1], 1);
}
function drawDarkEyes15(t) {                                                            // violet eyes opening in the Black Forest
  const [bx, by] = D15.black_spot, n = Math.round(sv('deyes15', 0) * 60);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) { const a = hash(k, 1641) * 6.28, r = 150 + 520 * Math.sqrt(hash(k, 1642)), x = bx + Math.cos(a) * r, y = by + Math.sin(a) * r * 0.7, p = L8(x, y, 14 + 10 * hash(k, 1643)), bl = Math.sin(t * 0.9 + k * 2.1) > -0.92 ? 1 : 0.1;
    for (const sd of [-1, 1]) { ell(p[0] + sd * 2.6, p[1], 1.5, 1.0); fs(`rgba(200,120,255,${bl})`); } const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 14); g.addColorStop(0, `rgba(170,80,255,${0.5 * bl})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], 14, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
}
// ---------------------------------------------------------------- units
function unit15(kind, x, y, t, i, extra) {
  extra = extra || {}; i = Math.abs(Math.round(i));
  if (kind === 'rat') {                                                                 // a toxic rat (the size of a dog)
    const K = extra.k || 1, f = extra.face || 1, run = extra.moving ? Math.sin(t * 16 + i) : 0, g = 0.12 + 0.08 * hash(i, 1651);
    ell(x + 1, y + 1, 5 * K, 2.4 * K); fs('rgba(0,0,0,0.35)');
    const b = P(x, y, 2.6 * K + Math.abs(run) * 0.8), h = P(x + f * 4.6 * K, y, 3 * K + Math.abs(run) * 0.8), tl = P(x - f * 5 * K, y, 2 * K);
    line([tl, [tl[0] - f * 6 * K, tl[1] + run * 1.6 - 1]], 'rgba(160,115,115,1)', 0.9 * K);
    ell(b[0], b[1], 5 * K, 3 * K); fs(css([g, g * 0.92, g * 0.86]), '#050505', 0.4 * K); ell(h[0], h[1], 2.8 * K, 2.2 * K); fs(css([g * 1.2, g * 1.1, g]));
    ell(h[0] - f * 0.6 * K, h[1] - 2 * K, 1.2 * K, 1.4 * K); fs('rgba(150,100,100,1)'); ell(h[0] + f * 1.2 * K, h[1] - 0.4 * K, 0.7 * K, 0.7 * K); fs('rgba(170,255,80,1)');
    if (i % 4 === 0) { ell(b[0] - f * K, b[1] - K, 1.6 * K, 1.1 * K); fs('rgba(130,220,60,0.9)'); }
    return true;
  }
  if (kind === 'marcher') {                                                             // a magic archer: an elf (even i) or a villager, the arrow glows (fire, lightning or growing)
    const z = extra.z || 0, elf = extra.elf ?? (i % 2 === 0), aim = extra.aim ?? 1, f = extra.face || -1, el = extra.el ?? i % 3, COL = ['255,140,40', '140,210,255', '255,235,150'][el], bob = extra.moving ? Math.abs(Math.sin(t * 7 + i)) : 0, K = 1.1;
    if (!z) { ell(x + 1, y + 1, 3.6 * K, 2.2 * K); fs('rgba(0,0,0,0.35)'); }
    const b = P(x, y, z), s = P(x, y, z + 10 * K + bob), hd = P(x, y, z + 13 * K + bob), cl = elf ? [0.30, 0.58, 0.40] : [[0.50, 0.30, 0.18], [0.24, 0.34, 0.52], [0.52, 0.44, 0.24]][i % 3];
    poly([[b[0] - 3.4 * K, b[1]], [b[0] + 3.4 * K, b[1]], [s[0] + 2.2 * K, s[1]], [s[0] - 2.2 * K, s[1]]]); fs(css(cl), css(cl.map(v => v * 0.45)), 0.7);
    ell(hd[0], hd[1], 2.4 * K, 2.6 * K); fs(css(elf ? [0.98, 0.92, 0.84] : [[0.92, 0.80, 0.68], [0.70, 0.52, 0.38]][i % 2]));
    if (elf) { for (const sd of [-1, 1]) { poly([[hd[0] + sd * 2 * K, hd[1]], [hd[0] + sd * 4.8 * K, hd[1] - 2 * K], [hd[0] + sd * 2.2 * K, hd[1] + 0.9 * K]]); fs(css([0.98, 0.92, 0.84])); } ell(hd[0], hd[1] - 1.3 * K, 2.6 * K, 1.5 * K); fs(css([0.96, 0.84, 0.50])); }
    else { poly([[hd[0] - 2.8 * K, hd[1] + 0.4], [hd[0], hd[1] - 4.4 * K], [hd[0] + 2.8 * K, hd[1] + 0.4]]); fs(css(cl.map(v => v * 0.8))); }
    const bw = [s[0] + f * 4.4 * K, s[1] + 1.5 * K]; ctx.beginPath(); ctx.ellipse(bw[0], bw[1], 2.2 * K, 6.4 * K, 0, f > 0 ? -PI / 2 : PI / 2, f > 0 ? PI / 2 : PI * 1.5); ctx.strokeStyle = '#5a3c20'; ctx.lineWidth = 1.1 * K; ctx.stroke();
    if (aim) { const a0 = [bw[0] - f * 4 * K, bw[1]], a1 = [bw[0] + f * 5 * K, bw[1] - 0.6 * K]; line([[bw[0], bw[1] - 6.4 * K], a0, [bw[0], bw[1] + 6.4 * K]], 'rgba(230,230,220,0.8)', 0.4 * K); line([a0, a1], '#d8c8a0', 0.8 * K);
      const fl = 0.8 + 0.2 * Math.sin(t * 12 + i); ell(a1[0], a1[1], 1.8 * K * fl, 1.8 * K * fl); fs(`rgba(${COL},1)`); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ell(a1[0], a1[1], 5 * K, 5 * K); fs(`rgba(${COL},0.35)`); ctx.restore(); addLight(x, y, z + 12, 40, el === 1 ? [0.6, 0.8, 1] : [1, 0.6, 0.25], 0.5); }
    return true;
  }
  if (kind === 'delf') {                                                                // a dark elf of the Black Forest
    const K = extra.k || 1.25, bob = 0.2 * Math.sin(t * 2 + i), b = P(x, y, 0), s = P(x, y, 12 * K + bob), hd = P(x, y, 15 * K + bob), ey = clamp(sv('deyes15', 1) * 2);
    ell(x + 1, y + 1, 4.6 * K, 2.8 * K); fs('rgba(0,0,0,0.5)');
    poly([[b[0] - 5.4 * K, b[1] + 1], [b[0] + 5.4 * K, b[1] + 1], [s[0] + 2.6 * K, s[1]], [s[0] - 2.6 * K, s[1]]]); fs('#0d0b14', 'rgba(140,80,200,0.8)', 0.7);
    poly([[hd[0] - 3 * K, hd[1] - 1], [hd[0] + 3 * K, hd[1] - 1], [hd[0] + 3.4 * K, hd[1] + 8 * K], [hd[0] - 3.4 * K, hd[1] + 8 * K]]); fs('#e9e6f2');
    ell(hd[0], hd[1], 2.5 * K, 2.8 * K); fs('#4a4460', '#1a1626', 0.5);
    for (const sd of [-1, 1]) { poly([[hd[0] + sd * 2.2 * K, hd[1]], [hd[0] + sd * 5.6 * K, hd[1] - 2.6 * K], [hd[0] + sd * 2.5 * K, hd[1] + 1 * K]]); fs('#4a4460'); ell(hd[0] + sd * 1 * K, hd[1] + 0.2 * K, 0.6 * K, 0.45 * K); fs(`rgba(210,130,255,${ey})`); }
    ell(hd[0], hd[1] - 1.8 * K, 2.9 * K, 1.5 * K); fs('#f4f2fa');
    const sb = P(x + 5 * K, y, 2), st = P(x + 6.5 * K, y, 24 * K); ctx.beginPath(); ctx.moveTo(sb[0], sb[1]); ctx.quadraticCurveTo(sb[0] + 4 * K, (sb[1] + st[1]) / 2, st[0], st[1]); ctx.strokeStyle = '#b9b4c8'; ctx.lineWidth = 1.2 * K; ctx.stroke();
    if (ey > 0) addLight(x, y, 15, 26, [0.7, 0.4, 1], 0.6 * ey);
    return true;
  }
  if (kind === 'shaman') { const b = P(x, y, 0); ell(x + 1, y + 1, 5, 3); fs('rgba(0,0,0,0.4)'); sham15([b[0], b[1] - (extra.moving ? Math.abs(Math.sin(t * 8)) * 1.5 : 0)], extra.k || 0.62, t, false, extra.face || -1); return true; }
  return false;
}
