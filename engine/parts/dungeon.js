// =================================================================== INFINITE DUNGEON · the dungeon diorama (22 Nov 2026)
// The new game chosen by the vote of Day 23 (NEW GAME, @cecile._.chen, 72 likes). Same rules, other side: we are the monsters.
// Look: a mountain cut open like a model, in true isometric 2.5D (same projection and helpers as engine/parts/real23.js: ip, ibox, isph...).
// The block of rock occupies X <= 0, Y <= 0, Z <= 0 (metres). Its two cut faces meet at the corner (0, 0): the left face is the plane
// Y = 0, the right face the plane X = 0. On top: a moonlit clearing and a wide mountain with a cave mouth: the way in. From the cave a
// tunnel coils down around the corner of the block like the spring of a shock absorber: the front half of every coil is cut open
// by the two faces, the back half stays in the rock. At the very bottom, at the corner: the Heart room.
// Light: everything is painted lit, then multiplied by a light map (dark blue ambient + warm torches + the red Heart), then the glows.
// Camera: cam.x, cam.y = ground point at the centre of the frame with the height folded in (X - Z, Y - Z); cam.z = pixels per metre.
// ST keys: dg (1 = this renderer) · dgAmb (underground ambient 0..1.5) · dgHeart (0..1) · dgPhase (heartbeat phase, 1 = one lub-dub)
//   dgFast (0..1 frantic) · dgTorch (room torches 0..1) · dgTorchS (stairs torches 0..1) · dgDust (0..1 dust falling from the ceiling)
//   dgBlack (0..1) · actors, ghosts, labels, visions: see dungeon_chars.js and dungeon_fx.js
const DGK = {
  X0: -46, Y0: -46, ZB: -88,
  sp: { a: 6, R: 6.3, r: 3.5, f: 0.5, w: 4.5, e0: 125 * Math.PI / 180, turns: 5, zt: -4.5, s0: -0.042 },   // the coiled tunnel: axis (-a, -a), centre-line radius R, tube radius r, floor f * r under the centre-line, walkers at radius w; bottom end at angle e0 (the door of the Heart room), top end at 225 degrees and height zt, under the cave
  cv: [-11.5, -11.5], mx: -25.5, my: -25.5,                                                       // the cave mouth (it faces the corner), the mountain
  st: { d: 3.5 }, co: { H: 5.0 },                                                                 // the arch of the tunnel on the ledge of the Heart room: width, height
  rm: { x0: -8, y0: -6.6, zf: -65.5, zc: -55.3, lx: -5.4, lz: -61 },
  fs: { n: 12, run: 0.43, rise: 0.375, w: 1.5 }, hx: -2.3, hy: -3.3, hz: -61.5,
  path: [[-3.2, -46.6], [-2.9, -34], [-3.4, -24], [-3.6, -15.5], [-5.5, -9.6], [-10.2, -10.4]],
};
{ const H = DGK.sp; H.S = H.turns + (225 * Math.PI / 180 - H.e0) / (2 * Math.PI); H.P = (H.zt - DGK.rm.lz) / H.S; H.wf = H.r * Math.sqrt(1 - H.f * H.f); H.hw = Math.acos(H.a / (H.R + H.r)) * 180 / Math.PI; }   // S turns from the bottom end up to the top end, P metres down per turn, half-width of the floor, half-angle of an opening
let DGLM = null, DGLIGHTS = [], DGEMIT = [], DGVEINS = null;
function dgSub(pts) { pts.forEach((p, i) => { const q = ip(p[0], p[1], p[2]); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }); ctx.closePath(); }
function dgPX(x0, fn) { const o = ip(x0, 0, 0); ctx.save(); ctx.transform(-C30 * IS, S30 * IS, 0, -IS, o[0], o[1]); fn(); ctx.restore(); }      // plane X = x0 (faces +x): draw in (Y, Z) metres
function dgPY(y0, fn) { const o = ip(0, y0, 0); ctx.save(); ctx.transform(C30 * IS, S30 * IS, 0, -IS, o[0], o[1]); fn(); ctx.restore(); }       // plane Y = y0 (faces +y): draw in (X, Z) metres
function dgPZ(z0, fn) { const o = ip(0, 0, z0); ctx.save(); ctx.transform(C30 * IS, S30 * IS, -C30 * IS, S30 * IS, o[0], o[1]); fn(); ctx.restore(); }   // plane Z = z0: draw in (X, Y) metres
function dgLight(p, r, rgb, a, clip) { if (a > 0.004 && r > 0.5) DGLIGHTS.push([p, r, rgb, a, clip]); }
function dgEmit(fn) { DGEMIT.push(fn); }
function dgBeat(ph) { const f = ph - Math.floor(ph); return Math.max(Math.exp(-f / 0.075), f > 0.27 ? 0.72 * Math.exp(-(f - 0.27) / 0.085) : 0); }
function dgPhase(t) { return sv('dgPhase', t / 1.1538); }
function dgFlight() { const R = DGK.rm, F = DGK.fs, pts = []; for (let k = F.n - 1; k >= 1; k--) pts.push([R.lx + k * F.run, 0, R.lz - k * F.rise], [R.lx + (k - 1) * F.run, 0, R.lz - k * F.rise]); pts.push([R.lx, 0, R.lz]); return pts; }   // the profile of the last flight on the cut, from the floor up to the ledge
function dgRoomClip() { const R = DGK.rm, F = DGK.fs; return [[R.x0, 0, R.zc], [0, 0, R.zc], [0, R.y0, R.zc], [0, R.y0, R.zf], [0, 0, R.zf], [R.lx + (F.n - 1) * F.run, 0, R.zf]].concat(dgFlight(), [[R.x0, 0, R.lz]]); }
function dgScreen(pts) { return pts.map(p => ip(p[0], p[1], p[2])); }
function dgBricks(u0, u1, z0, z1, bw, bh, seed, col, k) {                                     // masonry in plane coordinates
  ctx.fillStyle = rgbk(col, k * 0.58); ctx.fillRect(u0, z0, u1 - u0, z1 - z0);
  for (let r = 0, z = z0; z < z1 - 0.01; r++, z += bh) { const h = Math.min(bh, z1 - z); let u = u0 - bw * (0.15 + 0.6 * hash(r, seed)), c = 0;
    while (u < u1) { const w = bw * (0.75 + 0.6 * hash(r * 41 + c, seed + 1)), a = Math.max(u, u0), b = Math.min(u + w, u1); if (b - a > 0.08) { ctx.fillStyle = rgbk(col, k * (0.9 + 0.2 * hash(r * 59 + c, seed + 2))); ctx.fillRect(a + 0.03, z + 0.03, b - a - 0.06, h - 0.06); ctx.fillStyle = 'rgba(255,255,255,0.06)'; ctx.fillRect(a + 0.03, z + h - 0.11, b - a - 0.06, 0.08); } u += w; c++; } }
}
// ---------------------------------------------------------------- the backdrop: night sky, moon, far ridges (depth layers 0 and 1, slow parallax)
function dgLayer(k) { const P0 = ip(0, 0, 0), zk = Math.pow(IS / 12, k * 1.3); return (lx, ly) => [vw / 2 + (P0[0] - 340) * k + lx * zk, 400 + (P0[1] - 400) * k + ly * zk]; }
function dgBackdrop(t) {
  const g = ctx.createLinearGradient(0, 0, 0, vh); g.addColorStop(0, '#0b1338'); g.addColorStop(0.42, '#1a2152'); g.addColorStop(1, '#05060e'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh);
  const L0 = dgLayer(0.06), L1 = dgLayer(0.2), L2 = dgLayer(0.32);
  for (let i = 0; i < 170; i++) { const p = L0((hash(i, 3301) - 0.5) * 1000, -600 + hash(i, 3302) * 680); if (p[1] < -4 || p[1] > vh || p[0] < -4 || p[0] > vw + 4) continue;
    const tw = 0.55 + 0.45 * Math.sin(t * (0.8 + 2 * hash(i, 3303)) + i), r = 0.5 + 1.2 * hash(i, 3304) * hash(i, 3305); ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 7); ctx.fillStyle = `rgba(${220 + 35 * hash(i, 3306) | 0},228,255,${0.3 + 0.65 * tw * hash(i, 3307)})`; ctx.fill(); }
  const m = L0(-42, -322), mr = 46 * Math.pow(IS / 12, 0.08);
  glow16(m, mr * 4.2, '150,175,255', 0.34); glow16(m, mr * 1.9, '200,215,255', 0.4);
  const mg = ctx.createRadialGradient(m[0] - mr * 0.3, m[1] - mr * 0.3, mr * 0.1, m[0], m[1], mr); mg.addColorStop(0, '#fffdf2'); mg.addColorStop(1, '#d9dcec'); ctx.beginPath(); ctx.arc(m[0], m[1], mr, 0, 7); ctx.fillStyle = mg; ctx.fill();
  for (const [dx, dy, r] of [[0.32, -0.2, 0.2], [-0.36, 0.3, 0.15], [0.1, 0.42, 0.11], [-0.2, -0.38, 0.09], [0.5, 0.25, 0.07]]) { ctx.beginPath(); ctx.arc(m[0] + dx * mr, m[1] + dy * mr, r * mr, 0, 7); ctx.fillStyle = 'rgba(176,182,208,0.55)'; ctx.fill(); }
  for (let i = 0; i < 5; i++) { const p = L0(((hash(i, 3311) * 1100 + t * (4 + 3 * hash(i, 3312))) % 1100) - 550, -470 + 330 * hash(i, 3313)), w = 120 + 120 * hash(i, 3314); const cg = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], w); cg.addColorStop(0, 'rgba(120,140,210,0.13)'); cg.addColorStop(1, 'rgba(120,140,210,0)'); ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(1, 0.28); ctx.translate(-p[0], -p[1]); ctx.fillStyle = cg; ctx.beginPath(); ctx.arc(p[0], p[1], w, 0, 7); ctx.fill(); ctx.restore(); }
  for (const [L, by, amp, col, rim, sd] of [[L1, -318, 70, '#131b49', 'rgba(130,150,230,0.28)', 3321], [L2, -268, 54, '#0d1336', 'rgba(110,130,210,0.18)', 3331]]) {
    const top = []; for (let x = -760; x <= 760; x += 38) { const k = x / 38; top.push(L(x, by - amp * (0.5 + 0.5 * Math.sin(k * 0.9 + sd)) * (0.55 + 0.45 * hash(Math.round(k), sd)) - amp * 0.35 * Math.max(0, Math.sin(k * 0.31 + sd * 2)))); }
    ctx.beginPath(); ctx.moveTo(top[0][0], top[0][1]); for (const p of top) ctx.lineTo(p[0], p[1]); const e = L(760, by + 700), s = L(-760, by + 700); ctx.lineTo(e[0], e[1]); ctx.lineTo(s[0], s[1]); ctx.closePath(); ctx.fillStyle = col; ctx.fill();
    ctx.beginPath(); ctx.moveTo(top[0][0], top[0][1]); for (const p of top) ctx.lineTo(p[0], p[1]); ctx.strokeStyle = rim; ctx.lineWidth = 1.2; ctx.stroke(); }
  if (typeof dgDawnSky === 'function') dgDawnSky(t);
}
// ---------------------------------------------------------------- the top: a moonlit clearing, the mountain, pines, the gatehouse
function dgPrism(P, z0, z1, col, o) {                                                        // a prism on a polygon (counter-clockwise): the sides turned to the viewer, then the top
  o = o || {}; const n = P.length, F = [];
  for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n], nx = b[1] - a[1], ny = -(b[0] - a[0]), L = Math.hypot(nx, ny) || 1; if (nx + ny <= 0) continue; F.push({ a, b, k: shadeN([nx / L, ny / L, 0]), d: a[0] + a[1] + b[0] + b[1], i }); }
  F.sort((u, v) => u.d - v.d); const lw = o.lw ?? Math.max(0.4, IS * 0.022);
  for (const f of F) { const q = [ip(f.a[0], f.a[1], z0), ip(f.b[0], f.b[1], z0), ip(f.b[0], f.b[1], z1), ip(f.a[0], f.a[1], z1)]; ipath(q); ctx.fillStyle = rgbk(col, f.k * (0.94 + 0.12 * hash(f.i, o.seed || 1))); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,22,0.5)'; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke();
    if (o.snow) { ctx.beginPath(); ctx.moveTo(q[3][0], q[3][1]); ctx.lineTo(q[2][0], q[2][1]); const m = 5; for (let k = 0; k <= m; k++) { const u = 1 - k / m, d = (0.25 + 0.5 * hash(f.i * 7 + k, 3350)) * o.snow * IS * (k % 2 ? 1 : 0.45); ctx.lineTo(lerp(q[3][0], q[2][0], u), lerp(q[3][1], q[2][1], u) + d); } ctx.closePath(); ctx.fillStyle = rgbk([232, 238, 252], f.k + 0.2); ctx.fill(); }
    else if (o.crack) { const u = 0.3 + 0.4 * hash(f.i, 3351); line([[lerp(q[3][0], q[2][0], u), lerp(q[3][1], q[2][1], u)], [lerp(q[0][0], q[1][0], u + 0.08), lerp(q[0][1], q[1][1], u + 0.08) - (q[0][1] - q[3][1]) * 0.35]], 'rgba(10,12,26,0.35)', lw * 0.8); } }
  ipath(P.map(p => ip(p[0], p[1], z1))); ctx.fillStyle = rgbk(o.top || col, o.kt ?? 1.02); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,22,0.5)'; ctx.lineWidth = lw; ctx.stroke();
}
function dgBlob(cx, cy, R, n, seed, ky) { const P = []; for (let i = 0; i < n; i++) { const a = i / n * 2 * PI, r = R * (0.8 + 0.38 * hash(i, seed)); P.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r * (ky || 0.94)]); } return P; }
function dgMountain(t) {
  const K = DGK, Z = [0, 4.2, 8.6, 13, 17.4, 21.4, 24.6], R = [19, 15.6, 12.2, 8.8, 5.6, 2.8];
  for (let i = 0; i < 6; i++) { const u = i / 5, col = [lerp(94, 136, u), lerp(100, 142, u), lerp(132, 172, u)], top = i < 2 ? [72, 108, 86] : i < 4 ? [150, 156, 182] : [232, 238, 252];
    dgPrism(dgBlob(K.mx - 0.35 * i, K.my - 0.35 * i, R[i], 14 - i, 3360 + i), Z[i], Z[i + 1], col, { top, snow: i >= 4 ? 0.9 : i === 3 ? 0.4 : 0, crack: i < 3, seed: 3370 + i, kt: i < 2 ? 0.95 : 1.02 }); }
}
function dgCaveW(sx, d, h) { const C = DGK.cv, q = 0.70710678; return [C[0] + q * sx + q * d, C[1] - q * sx + q * d, h || 0]; }      // cave frame: sx across the mouth, d towards the viewer, h up
function dgCave(t) {                                                                           // the way in: a cave mouth in a spur of rock at the foot of the mountain, facing us
  const lw = Math.max(0.5, IS * 0.03), W = dgCaveW, P2 = L => L.map(([sx, d]) => W(sx, d).slice(0, 2)), M = (sx, h) => { const p = W(sx, 1.53, h); return ip(p[0], p[1], p[2]); };
  dgPrism(P2([[4.5, 1.5], [-4.7, 1.5], [-6.3, -0.2], [-6.0, -2.6], [-4.4, -4.9], [-1.6, -6.0], [1.9, -5.8], [4.6, -4.6], [6.1, -2.2], [6.2, -0.1]]), 0, 5.6, [110, 114, 144], { top: [80, 110, 92], crack: true, seed: 3391, kt: 0.95 });
  if (sv('gtOn', 0) < 0.5) dgPrism(P2([[3.2, 1.0], [-2.2, 1.1], [-4.2, -0.4], [-4.0, -2.9], [-1.2, -4.6], [2.4, -4.2], [4.3, -2.2], [4.4, -0.2]]), 5.6, 8.2, [120, 124, 154], { top: [86, 114, 96], seed: 3392, kt: 0.96 });
  if (sv('gtOn', 0) < 0.5) dgPrism(P2([[1.4, 0.2], [-1.4, 0.4], [-2.4, -1.4], [-0.8, -3.0], [1.6, -2.6], [2.6, -1.0]]), 8.2, 9.7, [128, 132, 162], { top: [150, 156, 182], seed: 3398, kt: 1.0 });
  const A = [[-2.7, 0], [-2.85, 1.5], [-2.3, 2.9], [-1.2, 3.85], [0.2, 4.2], [1.5, 3.8], [2.45, 2.7], [2.85, 1.3], [2.7, 0]], top = sx => { for (let i = 1; i < A.length - 1; i++) if (sx <= A[i + 1][0]) { const u = (sx - A[i][0]) / (A[i + 1][0] - A[i][0]); return lerp(A[i][1], A[i + 1][1], clamp(u)); } return 0; };
  const path = () => { ctx.beginPath(); A.forEach(([sx, h], i) => { const q = M(sx, h); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }); ctx.closePath(); };
  const c0 = M(0, 4.2), c1 = M(0, 0), g = ctx.createLinearGradient(0, c0[1], 0, c1[1]); g.addColorStop(0, '#030308'); g.addColorStop(0.6, '#0a0814'); g.addColorStop(1, '#1c1428'); path(); ctx.fillStyle = g; ctx.fill();
  ctx.save(); path(); ctx.clip(); for (let i = 0; i < 5; i++) { const sx = -2.0 + i * 1.0 + 0.3 * hash(i, 3393), L = 0.7 + 0.9 * hash(i, 3394), h = top(sx) + 0.15; ipath([M(sx - 0.3, h), M(sx + 0.3, h), M(sx + 0.05, h - L)]); ctx.fillStyle = rgbk([84, 86, 118], 0.8); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,20,0.7)'; ctx.lineWidth = lw * 0.7; ctx.stroke(); }          // teeth of stone
  for (const [sx, L] of [[-1.9, 0.5], [1.7, 0.7], [0.5, 0.35]]) { ipath([M(sx - 0.28, 0), M(sx + 0.28, 0), M(sx, L)]); ctx.fillStyle = rgbk([74, 76, 108], 0.8); ctx.fill(); }
  ctx.restore(); path(); ctx.strokeStyle = 'rgba(8,10,20,0.9)'; ctx.lineWidth = lw * 1.7; ctx.lineJoin = 'round'; ctx.stroke();
  for (let i = 0; i < A.length - 1; i++) { const a = A[i], b = A[i + 1], mx = (a[0] + b[0]) / 2 * 1.13, mh = (a[1] + b[1]) / 2 * 1.07 + 0.1, r = 0.36 + 0.2 * hash(i, 3395), q = M(mx, mh); ctx.beginPath(); ctx.ellipse(q[0], q[1], r * IS * 0.9, r * IS * 0.62, 0.4 * (hash(i, 3396) - 0.5), 0, 2 * PI); ctx.fillStyle = rgbk([150, 152, 176], 0.82 + 0.2 * hash(i, 3397)); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,20,0.75)'; ctx.lineWidth = lw * 0.8; ctx.stroke(); }     // the stones of the arch
  const kq = M(0.2, 5.0), ks = Math.max(1.4, IS * 0.3);                                                                                                     // the mark of the Heart over the mouth
  ctx.beginPath(); ctx.moveTo(kq[0], kq[1] - ks * 1.5); ctx.lineTo(kq[0] + ks * 0.7, kq[1]); ctx.lineTo(kq[0], kq[1] + ks * 1.5); ctx.lineTo(kq[0] - ks * 0.7, kq[1]); ctx.closePath(); ctx.fillStyle = '#ff5a66'; ctx.fill(); ctx.strokeStyle = 'rgba(40,6,14,0.9)'; ctx.lineWidth = lw; ctx.stroke();
  for (const [sx, L, sd] of [[-4.1, 2.7, 1], [-3.5, 1.7, 2], [-1.3, 1.0, 3], [1.9, 0.9, 4], [3.5, 2.2, 5], [4.0, 3.1, 6]]) { const sw = 0.12 * Math.sin(t * 1.1 + sd * 1.7), a = M(sx, 5.6), b = M(sx + sw * 0.5, 5.6 - L * 0.5), c = M(sx + sw, 5.6 - L);      // ivy over the mouth
    ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(b[0], b[1], c[0], c[1]); ctx.strokeStyle = '#3f7a52'; ctx.lineWidth = Math.max(0.6, IS * 0.05); ctx.lineCap = 'round'; ctx.stroke();
    for (let i = 1; i <= Math.round(L * 2.2); i++) { const u = i / (L * 2.2), q = M(sx + sw * u * u, 5.6 - L * u), r = Math.max(0.7, IS * 0.085); ctx.beginPath(); ctx.ellipse(q[0] + (i % 2 ? r : -r) * 0.9, q[1], r, r * 0.6, i % 2 ? 0.5 : -0.5, 0, 2 * PI); ctx.fillStyle = i % 3 ? '#4f9a62' : '#356b48'; ctx.fill(); } }
  dgPrism(P2([[-4.9, 2.3], [-7.4, 1.6], [-8.2, -0.6], [-6.4, -1.6], [-4.8, -0.2]]), 0, 2.3, [116, 120, 148], { top: [82, 112, 94], seed: 3399, kt: 0.95 });                                                // a shoulder of rock on the left
  if (sv('gtOn', 0) < 0.5) for (const [sx, d, tl] of [[-2.5, 4.5, -0.1], [1.3, 7.0, 0.12]]) { const b = W(sx, d), q0 = ip(b[0], b[1], 0), q1 = ip(b[0] + tl, b[1] - tl, 1.55), r = Math.max(1, IS * 0.2);                                // skulls on stakes: the last warning
    line([q0, q1], '#2a1c14', Math.max(1, IS * 0.1)); line([q0, q1], '#6a4a30', Math.max(0.6, IS * 0.055));
    ctx.beginPath(); ctx.arc(q1[0], q1[1] - r * 0.5, r, 0, 2 * PI); ctx.fillStyle = '#d8d2c0'; ctx.fill(); ctx.strokeStyle = 'rgba(8,10,20,0.8)'; ctx.lineWidth = Math.max(0.5, IS * 0.025); ctx.stroke(); ctx.fillStyle = '#d8d2c0'; ctx.fillRect(q1[0] - r * 0.55, q1[1] + r * 0.2, r * 1.1, r * 0.55);
    ctx.fillStyle = '#14121e'; ctx.beginPath(); ctx.arc(q1[0] - r * 0.38, q1[1] - r * 0.45, r * 0.25, 0, 7); ctx.arc(q1[0] + r * 0.38, q1[1] - r * 0.45, r * 0.25, 0, 7); ctx.fill(); }
  dgEmit(() => { const b = dgBeat(dgPhase(t)), on = clamp(sv('dgHeart', 1)); glow16(M(0, 1.5), IS * (1.7 + 0.9 * b), '255,56,70', (0.22 + 0.4 * b) * on); glow16(kq, ks * 3.2, '255,70,84', (0.35 + 0.4 * b) * on); });
}
function dgPine(x, y, h, seed, t) {
  const b = ip(x, y, 0), tr = ip(x, y, h * 0.24); line([b, tr], '#4a3628', Math.max(1, IS * 0.2));
  for (let i = 0; i < 3; i++) { const zb = h * (0.15 + 0.25 * i), zt = Math.min(h, zb + h * (0.46 - 0.03 * i)), r = h * (0.29 - 0.07 * i), c = ip(x, y, zb), tp = ip(x, y, zt), rx = r * IRS * IS, ry = rx * 0.577;
    tp[0] += Math.sin(t * 0.9 + seed + i * 0.6) * 0.012 * h * (i + 1) * IS;
    ctx.beginPath(); ctx.moveTo(tp[0], tp[1]); ctx.lineTo(c[0] - rx, c[1]); ctx.ellipse(c[0], c[1], rx, ry, 0, PI, PI / 2, true); ctx.closePath(); ctx.fillStyle = rgbk([52, 112, 84], 1 - 0.06 * i); ctx.fill();
    ctx.beginPath(); ctx.moveTo(tp[0], tp[1]); ctx.lineTo(c[0] + rx, c[1]); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, PI / 2, false); ctx.closePath(); ctx.fillStyle = rgbk([32, 78, 66], 1 - 0.06 * i); ctx.fill();
    ctx.beginPath(); ctx.moveTo(c[0] - rx, c[1]); ctx.lineTo(tp[0], tp[1]); ctx.lineTo(c[0] + rx, c[1]); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, PI, false); ctx.strokeStyle = 'rgba(8,14,20,0.6)'; ctx.lineWidth = Math.max(0.4, IS * 0.022); ctx.lineJoin = 'round'; ctx.stroke(); }
}
function dgFlame(p, s, t, seed, k, clip) {                                                         // a flame at screen point p, s = height in px
  k = k ?? 1; if (k <= 0.02) return; const f1 = Math.sin(t * 11 + seed * 3.1), f2 = Math.sin(t * 17.3 + seed * 1.7), f3 = Math.sin(t * 7.1 + seed);
  for (const [w, h, col, dx] of [[0.42, 1.0, 'rgba(255,120,30,0.95)', 0.10], [0.3, 0.74, 'rgba(255,196,70,0.98)', 0.06], [0.16, 0.44, 'rgba(255,250,214,1)', 0.03]]) {
    const hh = h * s * k * (0.88 + 0.12 * f1), ww = w * s * (0.9 + 0.1 * f2), tx = p[0] + dx * s * f3 * 2 + 0.08 * s * f2, ty = p[1] - hh;
    ctx.beginPath(); ctx.moveTo(p[0] - ww, p[1] - ww * 0.3); ctx.bezierCurveTo(p[0] - ww * 1.25, p[1] - hh * 0.45, tx - ww * 0.2, ty + hh * 0.3, tx, ty); ctx.bezierCurveTo(tx + ww * 0.3, ty + hh * 0.35, p[0] + ww * 1.25, p[1] - hh * 0.4, p[0] + ww, p[1] - ww * 0.3); ctx.quadraticCurveTo(p[0], p[1] + ww * 0.7, p[0] - ww, p[1] - ww * 0.3); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); }
  (clip ? f => dgEmitC(clip, f) : dgEmit)(() => { glow16([p[0], p[1] - s * 0.45], s * 2.6 * k, '255,150,60', 0.5 * k); for (let i = 0; i < 4; i++) { const u = (t * (0.7 + 0.4 * hash(i, seed)) + hash(i, seed + 5)) % 1; ctx.beginPath(); ctx.arc(p[0] + Math.sin(u * 9 + i + seed) * s * 0.35, p[1] - s * (0.8 + 1.9 * u), Math.max(0.5, s * 0.045 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(255,${190 - 80 * u | 0},90,${0.9 * (1 - u) * k})`; ctx.fill(); } });
}
function dgTorch(P, wall, t, seed, k, clip) {                                                // a wall torch at world P; wall: 'x' on a +x-facing wall, 'y' on a +y-facing wall
  const b = ip(P[0], P[1], P[2]), o = wall === 'x' ? [0.32, 0.0] : [0.0, 0.32], h = ip(P[0] + o[0], P[1] + o[1], P[2] + 0.34), lw = Math.max(1, IS * 0.07);
  line([b, h], '#2c2018', lw * 1.5); line([b, h], '#6a4a30', lw); ctx.beginPath(); ctx.arc(h[0], h[1], lw * 1.1, 0, 7); ctx.fillStyle = '#3a3a44'; ctx.fill();
  if (k > 0.02) { const fl = 0.86 + 0.14 * Math.sin(t * 13 + seed) * Math.sin(t * 7.7 + seed * 2); dgFlame([h[0], h[1] - lw * 0.6], IS * 0.55, t, seed, k); dgLight([h[0], h[1] - IS * 0.3], IS * 6.2, [255, 170, 92], 0.92 * k * fl, clip); dgLight([h[0], h[1] - IS * 0.3], IS * 2.6, [255, 226, 170], 0.5 * k * fl); }
}
function dgBrazier(x, y, t, seed, z, k, clip, sc) {                                            // a brazier standing on the ground, or on a floor at height z (k: flame, clip: screen polygons for its light, sc: size)
  z = z || 0; k = k ?? 1; sc = sc || 1; icyl(x, y, z, 0.26 * sc, 0.75 * sc, [112, 110, 122]); const c = ip(x, y, z + 0.75 * sc), rx = 0.44 * sc * IRS * IS;
  ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, rx * 0.577, 0, 0, 2 * PI); ctx.fillStyle = '#2a2630'; ctx.fill(); ctx.strokeStyle = 'rgba(8,10,20,0.8)'; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.stroke(); if (k <= 0.02) return;
  const fl = 0.88 + 0.12 * Math.sin(t * 12 + seed); dgFlame([c[0], c[1]], IS * 0.95 * sc, t, seed, k, clip); dgLight([c[0], c[1] - IS * 0.5 * sc], IS * 7.5, [255, 172, 96], 0.95 * fl * k, clip); dgLight([c[0], c[1] - IS * 0.5 * sc], IS * 2.8, [255, 230, 180], 0.5 * fl * k, clip);
}
function dgShroom(P, n, t, sd, clip) {                                                         // a tuft of glowing mushrooms on a floor at world P
  for (let i = 0; i < n; i++) { const x = P[0] + (hash(i, sd) - 0.5) * 0.8, y = P[1] + (hash(i, sd + 1) - 0.5) * 0.8, h = 0.2 + 0.3 * hash(i, sd + 2), b = ip(x, y, P[2]), c = ip(x, y, P[2] + h), w = IS * (0.1 + 0.09 * hash(i, sd + 3));
    line([b, c], '#bfeee6', Math.max(0.6, IS * 0.035)); ctx.beginPath(); ctx.ellipse(c[0], c[1], w, w * 0.6, 0, PI, 2 * PI); ctx.closePath(); ctx.fillStyle = '#7ff0e0'; ctx.fill(); }
  const q = ip(P[0], P[1], P[2] + 0.3), tw = 0.75 + 0.25 * Math.sin(t * 1.3 + sd); dgLight(q, IS * 2.3, [90, 240, 224], 0.5 * tw, clip); dgEmitC(clip, () => glow16(q, IS * 0.8, '100,240,224', 0.38 * tw));
}
function dgTop(t) {
  const K = DGK, T = [ip(K.X0, K.Y0, 0), ip(0, K.Y0, 0), ip(0, 0, 0), ip(K.X0, 0, 0)];
  ipath(T); const g = ctx.createLinearGradient(T[0][0], T[0][1], T[2][0], T[2][1]); g.addColorStop(0, '#3f6e58'); g.addColorStop(1, '#54895e'); ctx.fillStyle = g; ctx.fill();
  ctx.save(); ipath(T); ctx.clip();
  dgPZ(0, () => {
    for (let i = 0; i < 34; i++) { const x = K.X0 * hash(i, 3421), y = K.Y0 * hash(i, 3422); ctx.beginPath(); ctx.ellipse(x, y, 1.6 + 3.4 * hash(i, 3423), 1.2 + 2.2 * hash(i, 3424), hash(i, 3425) * 3, 0, 2 * PI); ctx.fillStyle = i % 3 ? 'rgba(44,92,70,0.42)' : 'rgba(120,170,104,0.3)'; ctx.fill(); }
    ctx.lineJoin = 'round'; ctx.lineCap = 'round'; const P = K.path;
    for (const [w, c] of [[2.1, 'rgba(60,54,48,0.9)'], [1.7, '#8f8672'], [1.1, '#a39a84']]) { ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) ctx.lineTo(P[i][0], P[i][1]); ctx.strokeStyle = c; ctx.lineWidth = w; ctx.stroke(); }
    for (let i = 0; i < 90; i++) { const u = hash(i, 3431) * (P.length - 1), a = P[Math.floor(u)], b = P[Math.min(P.length - 1, Math.floor(u) + 1)], f = u % 1, x = lerp(a[0], b[0], f) + (hash(i, 3432) - 0.5) * 1.3, y = lerp(a[1], b[1], f) + (hash(i, 3433) - 0.5) * 1.3; ctx.beginPath(); ctx.ellipse(x, y, 0.14 + 0.16 * hash(i, 3434), 0.1 + 0.1 * hash(i, 3435), 0, 0, 2 * PI); ctx.fillStyle = i % 2 ? 'rgba(190,182,160,0.8)' : 'rgba(70,64,58,0.6)'; ctx.fill(); }
  });
  ctx.restore();
  const P = K.path, C = K.cv, dPath = (x, y) => { let d = 1e9; for (let i = 0; i < P.length - 1; i++) { const a = P[i], b = P[i + 1], vx = b[0] - a[0], vy = b[1] - a[1], u = clamp(((x - a[0]) * vx + (y - a[1]) * vy) / (vx * vx + vy * vy)); d = Math.min(d, Math.hypot(x - a[0] - vx * u, y - a[1] - vy * u)); } return d; };
  const free = (x, y, m) => Math.hypot(x - K.mx, y - K.my) > 22.5 + m && dPath(x, y) > 1.5 + m && Math.hypot(x - C[0] + 1.5, y - C[1] + 1.5) > 7.4 + m;
  if (IS > 9) for (let i = 0; i < 700; i++) { const x = K.X0 * hash(i, 3441), y = K.Y0 * hash(i, 3442); if (!free(x, y, -0.6)) continue; const p = ip(x, y, 0); if (!onScreen(p, 10)) continue; const h = IS * (0.16 + 0.2 * hash(i, 3443)), sw = Math.sin(t * 1.4 + i) * h * 0.25;
    if (i % 9 === 0) { ctx.beginPath(); ctx.arc(p[0], p[1] - h * 0.5, Math.max(0.6, IS * 0.05), 0, 7); ctx.fillStyle = i % 2 ? '#f4efe0' : '#f6d86a'; ctx.fill(); continue; }
    ctx.strokeStyle = i % 2 ? 'rgba(130,186,116,0.8)' : 'rgba(40,86,62,0.8)'; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.beginPath(); ctx.moveTo(p[0] - h * 0.3, p[1]); ctx.lineTo(p[0] - h * 0.45 + sw, p[1] - h * 0.8); ctx.moveTo(p[0], p[1]); ctx.lineTo(p[0] + sw, p[1] - h); ctx.moveTo(p[0] + h * 0.3, p[1]); ctx.lineTo(p[0] + h * 0.5 + sw, p[1] - h * 0.75); ctx.stroke(); }
  const items = [{ k: K.mx + K.my + 6, fn: () => dgMountain(t) }, { k: C[0] + C[1] + 2.2, fn: () => dgCave(t) }];
  for (const [x, y, h] of [[-43.5, -2.5, 6], [-40, -7.5, 5.2], [-36.5, -2.2, 5.6], [-33, -6.5, 6.4], [-29.5, -1.8, 4.8], [-26, -4.6, 5.4], [-22.5, -1.5, 4.4], [-19.5, -3.8, 3.8], [-44, -13, 6.2], [-41.5, -19, 5.4], [-15, -1.1, 3.2], [-9, -0.9, 2.8],
    [-7.6, -30, 5.6], [-8.4, -36.5, 6], [-7, -42.5, 5.2], [-12, -44.2, 5.8], [-6.8, -24.6, 4.6], [-18, -44.6, 6.2], [-1.1, -7.2, 3.0], [-44.5, -27, 6.4], [-44, -40, 6], [-36, -44.5, 5.6], [-27, -45, 6.2]].concat(K.X0 < -50 ? [[-49.5, -3.2, 5.6], [-53.5, -8.5, 6.2], [-57.5, -2.4, 5.2], [-61.5, -6.8, 6.0], [-65, -2.0, 5.4], [-51.5, -16, 5.8], [-58.5, -21.5, 6.4], [-64.5, -14.5, 5.6], [-55, -31, 6.0], [-63.5, -36, 6.2], [-50.5, -41.5, 5.4], [-60.5, -44.6, 6.0], [-48.5, -27.5, 5.2]].filter(q => q[0] > K.X0 + 1) : [])) items.push({ k: x + y, fn: () => dgPine(x, y, h, x * 7 + y, t) });
  for (const [x, y, r, h, sd] of [[-24.4, -2.6, 0.9, 0.9, 1], [-1.4, -21.5, 1.0, 0.9, 2], [-37.5, -11.5, 1.2, 1.1, 4], [-1.0, -3.4, 0.6, 0.5, 5], [-17.6, -6.2, 0.7, 0.6, 6], [-5.0, -1.2, 0.5, 0.42, 8], [-1.2, -36, 0.8, 0.7, 9], [-13.2, -4.4, 0.55, 0.5, 10], [-8.4, -5.6, 0.6, 0.5, 11]]) if (sd !== 11 || sv('gtOn', 0) < 0.5) items.push({ k: x + y + r, fn: () => dgPrism(dgBlob(x, y, r, 7, 3450 + sd), 0, h, [118, 122, 146], { top: [146, 150, 172], seed: 3460 + sd }) });
  for (const sx of [-3.9, 3.9]) { const b = dgCaveW(sx, 2.9); items.push({ k: b[0] + b[1] + 0.3, fn: () => dgBrazier(b[0], b[1], t, sx * 9) }); }
  if (typeof dgActors === 'function') for (const a of dgActors('surf', t)) items.push(a);
  if (typeof dgTopX === 'function') for (const a of dgTopX(t)) items.push(a);
  if (typeof dgTopG === 'function') for (const a of dgTopG(t)) items.push(a);
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
}
// ---------------------------------------------------------------- the two cut faces: soil, strata of stone blocks, roots, crystals, a fossil
function dgCrystals(side, u, z, s, rgb, seed, t) {                                           // in plane coordinates; the glow is added in world space
  for (let i = 0; i < 5; i++) { const a = -0.9 + i * 0.45 + 0.2 * hash(i, seed), L = s * (0.55 + 0.6 * hash(i, seed + 1)), w = s * 0.14, dx = Math.sin(a), dy = Math.cos(a);
    ctx.beginPath(); ctx.moveTo(u - dy * w, z + dx * w); ctx.lineTo(u + dx * L * 0.7 - dy * w * 1.2, z + dy * L * 0.7 + dx * w * 1.2); ctx.lineTo(u + dx * L, z + dy * L); ctx.lineTo(u + dx * L * 0.7 + dy * w * 1.2, z + dy * L * 0.7 - dx * w * 1.2); ctx.lineTo(u + dy * w, z - dx * w); ctx.closePath();
    ctx.fillStyle = `rgba(${rgb[0]},${rgb[1]},${rgb[2]},0.92)`; ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = 0.03; ctx.stroke(); }
  const W = side ? [0, u, z + s * 0.5] : [u, 0, z + s * 0.5], tw = 0.7 + 0.3 * Math.sin(t * 1.7 + seed);
  dgEmit(() => glow16(ip(W[0], W[1], W[2]), IS * s * 1.9, rgb.join(','), 0.5 * tw)); dgLight(ip(W[0], W[1], W[2]), IS * s * 3.4, rgb, 0.55 * tw);
}
function dgRock(side, t) {
  const K = DGK, u0 = side ? K.Y0 : K.X0, kf = side ? 0.7 : 0.94, sg = side ? -1 : 1;
  const LAY = [[-2.4, [126, 126, 154]], [-9, [104, 108, 144]], [-17.5, [86, 90, 132]], [-27, [70, 72, 116]], [-37, [58, 60, 102]], [-49, [48, 50, 90]], [-62, [40, 40, 78]], [-75, [30, 30, 62]]];
  const wave = s => 0.55 * Math.sin(s * 0.31 + 1.3) + 0.3 * Math.sin(s * 0.83 + 0.4), colAt = (u, z) => { const zz = z - 1.4 * wave(u * sg); let c = LAY[0][1]; for (const [zb, cc] of LAY) if (zz < zb) c = cc; return c; };
  ctx.fillStyle = rgbk([46, 48, 82], kf); ctx.fillRect(u0, K.ZB, -u0, -K.ZB);
  for (let z = -1.4, r = 0; z > K.ZB; r++) { const h = 1.1 + 0.8 * hash(r, 3501 + side); let u = u0 - 2.2 * hash(r, 3502 + side), c = 0;
    while (u < 0) { const w = 1.5 + 2.0 * hash(r * 37 + c, 3503 + side), a = Math.max(u, u0), b = Math.min(u + w, 0); if (b - a > 0.1) { ctx.fillStyle = rgbk(colAt((a + b) / 2, z - h / 2), kf * (0.9 + 0.2 * hash(r * 53 + c, 3504 + side))); ctx.fillRect(a + 0.035, z - h + 0.035, b - a - 0.07, h - 0.07); ctx.fillStyle = 'rgba(255,255,255,0.055)'; ctx.fillRect(a + 0.035, z - 0.13, b - a - 0.07, 0.09);
        if (hash(r * 71 + c, 3505 + side) < 0.14) { ctx.strokeStyle = 'rgba(14,16,34,0.4)'; ctx.lineWidth = 0.035; ctx.beginPath(); ctx.moveTo(a + (b - a) * 0.3, z - 0.1); ctx.lineTo(a + (b - a) * 0.45, z - h * 0.5); ctx.lineTo(a + (b - a) * 0.38, z - h + 0.1); ctx.stroke(); } }
      u += w; c++; }
    z -= h; }
  const soil = ctx.createLinearGradient(0, 0, 0, -2.6); soil.addColorStop(0, rgbk([98, 72, 54], kf)); soil.addColorStop(1, rgbk([78, 58, 50], kf));
  ctx.beginPath(); ctx.moveTo(u0, 0); ctx.lineTo(0, 0); for (let u = 0; u > u0 - 0.6; u -= 0.6) ctx.lineTo(Math.max(u, u0), -1.75 + 0.55 * wave(u * sg * 1.9 + 4)); ctx.closePath(); ctx.fillStyle = soil; ctx.fill();
  for (let i = 0; i < 46; i++) { const u = u0 * hash(i, 3511 + side), z = -0.3 - 1.2 * hash(i, 3512 + side); ctx.beginPath(); ctx.ellipse(u, z, 0.1 + 0.18 * hash(i, 3513), 0.07 + 0.1 * hash(i, 3514), 0, 0, 2 * PI); ctx.fillStyle = rgbk([150, 140, 132], kf * (0.7 + 0.4 * hash(i, 3515))); ctx.fill(); }
  ctx.lineCap = 'round'; for (let i = 0; i < 16; i++) { const u = u0 * hash(i, 3521 + side), L = 1.2 + 2.8 * hash(i, 3522 + side); ctx.beginPath(); ctx.moveTo(u, -0.1); for (let s = 0.3; s <= L; s += 0.3) ctx.lineTo(u + 0.28 * Math.sin(s * 2.3 + i) + 0.12 * s * (hash(i, 3523) - 0.5), -0.1 - s); ctx.strokeStyle = rgbk([58, 42, 34], kf); ctx.lineWidth = 0.09 * (0.6 + 0.6 * hash(i, 3524)); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(u0, 0.02); ctx.lineTo(0, 0.02); for (let u = 0, i = 0; u > u0 - 0.35; u -= 0.35, i++) ctx.lineTo(Math.max(u, u0), -(i % 2 ? 0.16 : 0.42 + 0.3 * hash(i, 3531 + side))); ctx.closePath(); ctx.fillStyle = rgbk([70, 124, 84], side ? 0.78 : 1); ctx.fill();
  for (let i = 0; i < 130; i++) { const u = u0 * hash(i, 3541 + side), z = -3 - (-K.ZB - 9) * hash(i, 3542 + side); ctx.beginPath(); ctx.arc(u, z, 0.05 + 0.05 * hash(i, 3543), 0, 7); ctx.fillStyle = i % 5 ? 'rgba(14,16,34,0.35)' : 'rgba(236,196,96,0.85)'; ctx.fill(); }
  const CR = side ? [[-8, -5.2, 0.9, [96, 232, 224], 1], [-19.5, -14.5, 1.1, [176, 128, 255], 2], [-15, -27, 1.0, [96, 232, 224], 3], [-24, -36, 1.2, [176, 128, 255], 4], [-4.5, -14.2, 0.8, [176, 128, 255], 9], [-17, -46, 1.1, [96, 232, 224], 17], [-9.5, -47.6, 0.8, [176, 128, 255], 18], [-21, -60, 1.2, [176, 128, 255], 19], [-13.5, -72, 1.0, [96, 232, 224], 20], [-4, -35.9, 0.7, [96, 232, 224], 21], [-23, -79, 0.9, [96, 232, 224], 22], [-34, -18, 1.1, [176, 128, 255], 23], [-39, -47, 1.2, [96, 232, 224], 24], [-31, -66, 1.0, [176, 128, 255], 25], [-41, -9, 0.9, [96, 232, 224], 26]]
    : [[-31, -8.6, 0.9, [96, 232, 224], 5], [-9.8, -20.5, 1.2, [176, 128, 255], 6], [-25, -29.5, 1.0, [96, 232, 224], 7], [-5.2, -22.6, 0.8, [96, 232, 224], 8], [-22, -13.4, 0.8, [176, 128, 255], 10], [-28, -44, 1.1, [96, 232, 224], 11], [-24.5, -58, 1.0, [176, 128, 255], 12], [-30, -70, 1.2, [96, 232, 224], 13], [-8.5, -32.6, 0.8, [176, 128, 255], 14], [-22, -77, 0.9, [176, 128, 255], 15], [-5.5, -44.2, 0.7, [96, 232, 224], 16], [-37, -24, 1.1, [176, 128, 255], 27], [-41, -52, 1.2, [96, 232, 224], 28], [-35.5, -80, 1.0, [96, 232, 224], 29], [-16, -36, 0.9, [96, 232, 224], 30], [-43, -36, 0.9, [176, 128, 255], 31]];
  for (const [u, z, s, rgb, sd] of CR) { if (!side && typeof dgLabHole === 'function' && dgLabHole(u, z + s * 0.5)) continue; dgCrystals(side, u, z, s, rgb, 3550 + sd, t); }
  if (!side) { ctx.strokeStyle = 'rgba(214,206,184,0.5)'; ctx.lineWidth = 0.09; ctx.beginPath(); for (let a = 0; a < 15; a += 0.25) { const r = 0.12 + 0.065 * a, x = -33.2 + Math.cos(a) * r, z = -19 + Math.sin(a) * r; a ? ctx.lineTo(x, z) : ctx.moveTo(x, z); } ctx.stroke(); }     // an ammonite
  else { ctx.strokeStyle = 'rgba(214,206,184,0.45)'; ctx.lineWidth = 0.07; ctx.save(); ctx.translate(-4, -21); ctx.beginPath(); ctx.moveTo(-15.5, -21); ctx.lineTo(-12.6, -21.3); for (let k = 0; k < 6; k++) { ctx.moveTo(-15 + k * 0.4, -21.05 - k * 0.04); ctx.lineTo(-15.1 + k * 0.4, -20.5 + 0.06 * k); ctx.moveTo(-15 + k * 0.4, -21.05 - k * 0.04); ctx.lineTo(-15.1 + k * 0.4, -21.65 + 0.03 * k); } ctx.stroke(); ctx.beginPath(); ctx.ellipse(-12.3, -21.32, 0.34, 0.24, 0, 0, 2 * PI); ctx.stroke(); ctx.restore(); }   // a fish
  if (side) {                                                                                 // a hidden lake, deep in the rock (nobody has found it yet)
    ctx.save(); ctx.translate(-14, 0); const cave = () => { ctx.beginPath(); ctx.moveTo(-21.5, -26.6); ctx.bezierCurveTo(-22.6, -23.6, -19.5, -21.6, -17.4, -22.3); ctx.bezierCurveTo(-15.5, -20.4, -12.6, -21.2, -11.2, -22.4); ctx.bezierCurveTo(-9.2, -22.0, -8.4, -24.6, -9.3, -26.6); ctx.closePath(); };
    ctx.save(); cave(); ctx.fillStyle = '#0b1026'; ctx.fill(); ctx.clip(); const wg = ctx.createLinearGradient(0, -25.2, 0, -26.8); wg.addColorStop(0, 'rgba(120,250,236,0.95)'); wg.addColorStop(1, 'rgba(30,120,150,0.9)'); ctx.fillStyle = wg; ctx.fillRect(-23, -27, 15, 1.8);
    ctx.fillStyle = 'rgba(210,255,250,0.8)'; for (let i = 0; i < 9; i++) ctx.fillRect(-21.5 + 1.35 * i + 0.4 * Math.sin(t * 0.8 + i), -25.28 - 0.05 * Math.sin(t * 1.6 + i * 2), 0.7, 0.06);
    ctx.fillStyle = rgbk([70, 74, 118], kf); for (const [x, L] of [[-20.2, 1.0], [-18.6, 0.6], [-16.2, 1.3], [-14.1, 0.8], [-12.4, 1.1], [-10.6, 0.7]]) { ctx.beginPath(); ctx.moveTo(x - 0.3, -20.2); ctx.lineTo(x, -22.2 - L); ctx.lineTo(x + 0.3, -20.2); ctx.closePath(); ctx.fill(); }
    ctx.restore(); cave(); ctx.strokeStyle = 'rgba(8,10,20,0.7)'; ctx.lineWidth = 0.07; ctx.stroke(); ctx.restore();
    const lw = [0, -29.2, -25.0], tw = 0.8 + 0.2 * Math.sin(t * 1.1); dgEmit(() => glow16(ip(lw[0], lw[1], lw[2]), IS * 6.5, '90,236,224', 0.3 * tw)); dgLight(ip(lw[0], lw[1], lw[2]), IS * 8.5, [90, 236, 224], 0.75 * tw); }
  const fd = ctx.createLinearGradient(0, K.ZB + 17, 0, K.ZB); fd.addColorStop(0, 'rgba(5,6,14,0)'); fd.addColorStop(0.75, 'rgba(5,6,14,0.94)'); fd.addColorStop(1, 'rgba(5,6,14,1)'); ctx.fillStyle = fd; ctx.fillRect(u0 - 1, K.ZB - 1, -u0 + 2, 18);
}
function dgFaces(t) {
  const K = DGK, R = K.rm;
  dgPY(0, () => { dgRock(0, t); ctx.save(); ctx.beginPath(); ctx.moveTo(R.x0, R.zf); ctx.lineTo(R.lx + (K.fs.n - 1) * K.fs.run, R.zf); for (const q of dgFlight()) ctx.lineTo(q[0], q[2]); ctx.lineTo(R.x0, R.lz); ctx.closePath(); ctx.fillStyle = rgbk([164, 158, 172], 0.9); ctx.fill(); ctx.clip();
    ctx.strokeStyle = 'rgba(40,40,60,0.45)'; ctx.lineWidth = 0.035; for (let x = R.x0 - 5; x < 0; x += 0.4) { ctx.beginPath(); ctx.moveTo(x, R.zf); ctx.lineTo(x + 4.6, R.zf + 4.6); ctx.stroke(); } ctx.restore(); });
  dgPX(0, () => dgRock(1, t));
  const lw = Math.max(0.6, IS * 0.03); line([ip(0, 0, 0), ip(0, 0, K.ZB + 14)], 'rgba(190,200,240,0.16)', lw); line([ip(K.X0, 0, 0), ip(0, 0, 0), ip(0, K.Y0, 0)], 'rgba(10,14,24,0.55)', lw);
}
// ---------------------------------------------------------------- the way down: a tunnel coiled like a spring around the corner of the block
// s = turns counted from the bottom end (the arch on the ledge of the Heart room) up to the cave. Angle = e0 + 2 pi s: going down, the angle decreases, so a coil shows on the
// left face (136..44 degrees), wraps the corner, shows on the right face (46..-46 degrees), then spends half a turn in the rock. Floor height = rm.lz + P * max(0, s).
function dgSpZ(s) { return DGK.rm.lz + DGK.sp.P * Math.max(0, s); }
function dgSpPt(s, dr, dz) { const H = DGK.sp, a = H.e0 + 2 * PI * s, r = H.R + (dr || 0); return [-H.a + Math.cos(a) * r, -H.a + Math.sin(a) * r, dgSpZ(s) + (dz || 0)]; }      // a point of the tunnel: dr across (towards the outside of the coil), dz above the floor
function dgSpS(j, deg) { return j + (deg * PI / 180 - DGK.sp.e0) / (2 * PI); }                                                                                                  // s of coil j at an angle in degrees
function dgClipBlock(P) { for (const ax of [0, 1]) { const out = []; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length], ia = a[ax] <= 0, ib = b[ax] <= 0; if (ia) out.push(a); if (ia !== ib) { const u = a[ax] / (a[ax] - b[ax]); out.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u]); } } P = out; if (P.length < 3) return null; } return P; }   // keep what is inside the block (X <= 0, Y <= 0)
function dgSpW(a) { const c = Math.cos(a), s = Math.sin(a); return DGK.sp.w + (c > 0 && s > 0 ? 4.4 * c * c * s * s : 0); }                             // where they walk: 1.5 m behind the cut faces, a little wider around the corner (a: angle)
function dgSpFade(d) { const H = DGK.sp, e = clamp(Math.max(0, d - (80 + H.hw), 4 - H.hw - d) / 24); return (1 - e) * (1 - e) * (1 + 2 * e) * (1 - 0.35 * e); }                 // 1 in the open part of a coil, 0 once the tunnel is deep in the rock (d: angle in degrees)
function dgSpSlots() {                                                                         // the openings of the coils on the two cut faces: one band per coil, which wraps the corner (world polygons in the planes Y = 0 and X = 0)
  const H = DGK.sp; if (H.slots) return H.slots; const out = [], D = PI / 180, R = DGK.rm, zl = R.lz + DGK.co.H;
  for (let j = 0; j <= Math.ceil(H.S); j++) for (const side of [0, 1]) { const up = [], lo = [], dMax = side ? 45 : 90 + H.hw - 0.02, dMin = side ? 0.02 - H.hw : 45, L = [];
    for (let d = dMax; d > dMin; d -= 1.5) L.push(d); L.push(dMin);
    for (const d of L) { const s_ = dgSpS(j, d); if (s_ < H.s0 || s_ > H.S) continue;
      const rp = H.a / (side ? Math.cos(d * D) : Math.sin(d * D)), off = rp - H.R; if (Math.abs(off) >= H.r) continue;
      const hh = Math.sqrt(H.r * H.r - off * off), zf = dgSpZ(s_), zc = zf + H.f * H.r, u = -H.a + rp * (side ? Math.sin(d * D) : Math.cos(d * D)), zt = !side && j === 0 ? Math.min(zc + hh, zl) : zc + hh, zb = Math.abs(off) < H.wf ? zf : zc - hh;
      up.push(side ? [0, u, zt] : [u, 0, zt]); lo.push(side ? [0, u, zb] : [u, 0, zb]); }
    if (!side && j === 0 && up.length) { up.push([R.x0, 0, zl]); lo.push([R.x0, 0, R.lz]); }                                                 // the last metres, up to the Heart room
    if (up.length > 1) out.push({ j, side, ol: side ? up.concat(lo.slice().reverse()) : up.slice().reverse().concat(lo), pts: up.concat(lo.slice().reverse()) }); }       // ol: the outline, open where the band goes on (the corner, the room)
  return (H.slots = out);
}
function dgSpFacets(j, dA, dB, items) {                                                        // the inside of coil j between two angles (degrees, dA > dB): four rings of slabs, and the courses of the wall that are turned to the viewer, cut by the faces of the block
  const H = DGK.sp, D = PI / 180, lw = Math.max(0.3, IS * 0.014), fr = H.f * H.r, RG = [H.R - H.wf, 4.7, 6.2, 7.7, H.R + H.wf];
  const cen = F => F.reduce((u, p) => u + p[0] + p[1] + p[2], 0) / F.length, scrP = F => F.map(p => ip(p[0], p[1], p[2]));
  const add = (F, bias, col, kk, f1, f2, la) => { const G = dgClipBlock(F); if (!G) return; items.push({ k: cen(G) + bias, fn: () => { ipath(scrP(G));                    // f1, f2: how dark the two ends of the slab are (the tunnel fades into the rock)
    if (Math.abs(f1 - f2) < 0.004) ctx.fillStyle = rgbk(col, kk * f1); else { const a = scrP(F), g = ctx.createLinearGradient((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2, (a[3][0] + a[2][0]) / 2, (a[3][1] + a[2][1]) / 2); g.addColorStop(0, rgbk(col, kk * f1)); g.addColorStop(1, rgbk(col, kk * f2)); ctx.fillStyle = g; }
    ctx.fill(); ctx.strokeStyle = `rgba(8,10,22,${la * (f1 + f2) / 2})`; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); } }); };
  for (let row = 0; row < 20; row++) { const sh = row % 2 ? 5 : 0;
    for (let d = Math.ceil(dA / 10) * 10 + 10; d > dB - 10; d -= 10) { const d1 = Math.min(dA, d - sh), d2 = Math.max(dB, d - 10 - sh); if (d1 - d2 < 0.5) continue;
      const s1 = dgSpS(j, d1), s2 = dgSpS(j, d2); if (s2 < H.s0 - 0.03 || s1 > H.S + 0.02) continue;
      const dm = (d1 + d2) / 2, f1 = dgSpFade(d1), f2 = dgSpFade(d2); if (f1 + f2 < 0.004) continue;
      const q = ip(...dgSpPt((s1 + s2) / 2, 0, fr)); if (q[1] < -8 * IS || q[1] > vh + 8 * IS || q[0] < -11 * IS || q[0] > vw + 11 * IS) continue;
      const id = Math.round(d) * 7 + j * 131 + row * 17;
      if (row < 4) add([dgSpPt(s1, RG[row] - H.R), dgSpPt(s1, RG[row + 1] - H.R), dgSpPt(s2, RG[row + 1] - H.R), dgSpPt(s2, RG[row] - H.R)], 0, [150, 142, 158], 0.9 + 0.16 * hash(id, 3651), f1, f2, 0.42);
      else { const t0 = (-30 + 15 * (row - 4)) * D, t1 = t0 + 15 * D, tm = (t0 + t1) / 2, am = dm * D; if (-(Math.cos(tm) * (Math.cos(am) + Math.sin(am)) + Math.sin(tm)) < 0.02) continue;
        const Wp = (s_, th) => dgSpPt(s_, H.r * Math.cos(th), fr + H.r * Math.sin(th)), hm = H.r * Math.sin(tm) + fr;
        add([Wp(s1, t0), Wp(s1, t1), Wp(s2, t1), Wp(s2, t0)], -0.5, [118, 112, 138], clamp(1.04 - 0.15 * hm, 0.34, 1) * (0.93 + 0.14 * hash(id, 3652)), f1, f2, 0.36); } } }
}
function dgTunnel(t) {
  const H = DGK.sp, slots = dgSpSlots(), scr = slots.map(sl => dgScreen(sl.pts)), kS = clamp(sv('dgTorchS', 1)), nj = Math.ceil(H.S);
  ctx.save(); ctx.beginPath(); for (const q of scr) { q.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); } ctx.clip();
  ctx.fillStyle = '#06070f'; ctx.fillRect(0, 0, vw, vh);
  const items = []; for (let j = 0; j <= nj; j++) dgSpFacets(j, 158, -68, items);
  for (let j = 0; j <= nj; j++) { for (const d of [84, 6]) { const s_ = dgSpS(j, d); if (s_ < 0.02 || s_ > H.S) continue; const p = dgSpPt(s_, 3.65 - H.R, 0), q = ip(p[0], p[1], p[2]); if (q[1] < -140 || q[1] > vh + 140) continue;       // a brazier at the foot of the inner wall in the middle of each opening, and its glow on the stone
      items.push({ k: p[0] + p[1] + p[2] + 0.4, fn: () => dgBrazier(p[0], p[1], t, 60 + j * 2 + (d < 45 ? 1 : 0), p[2], kS, scr, 0.8) });
      const c = dgSpPt(s_, 4.6 - H.R, 1.0); dgLight(ip(c[0], c[1], c[2]), IS * 7.5, [255, 196, 140], 0.3 * kS, scr); }
    for (const [d, rr, n] of [[113, 3.75, 3], [41, 3.9, 4], [-27, 3.7, 3]]) { const s_ = dgSpS(j, d), sd = 3660 + j * 7 + Math.round(d); if (s_ < 0.05 || s_ > H.S || hash(j, sd) < 0.3) continue; const p = dgSpPt(s_, rr - H.R, 0), q = ip(p[0], p[1], p[2]); if (q[1] < -60 || q[1] > vh + 60) continue;
      items.push({ k: p[0] + p[1] + p[2] + 0.4, fn: () => dgShroom(p, n, t, sd, scr) }); } }
  { const c = dgSpPt(0.02, 4.4 - H.R, 1.0); dgLight(ip(c[0], c[1], c[2]), IS * 6.5, [255, 196, 140], 0.34 * kS, scr); }                                    // the last metres before the Heart room
  if (typeof dgTunnelX === 'function') dgTunnelX(t, items, scr);                              // Day 3: the trapdoor in the floor of coil 5
  if (typeof dgTunnelX4 === 'function') dgTunnelX4(t, items, scr);                            // Day 4: the stairwell of the crypt, the loose stone, the arrow holes
  items.sort((u, v) => u.k - v.k); for (const it of items) it.fn();
  if (typeof dgActors === 'function') { const A = dgActors('tun', t); A.sort((u, v) => u.k - v.k); for (const a of A) a.fn(); }
  ctx.restore();
  for (const sl of slots) { const q = dgScreen(sl.ol); if (q.some(p => onScreen(p, 80))) line(q, 'rgba(8,10,20,0.8)', Math.max(0.5, IS * 0.032)); }
}
function dgChain(a, b, sag, t, sd) {
  const P = []; for (let i = 0; i <= 14; i++) { const u = i / 14, s = 4 * u * (1 - u); P.push(ip(lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) - sag * s + 0.02 * Math.sin(t * 2 + sd + u * 6) * s)); }
  line(P, 'rgba(8,10,18,0.9)', Math.max(1.2, IS * 0.085)); ctx.setLineDash([Math.max(1.5, IS * 0.09), Math.max(1.2, IS * 0.07)]); line(P, '#8a8c98', Math.max(0.7, IS * 0.045)); ctx.setLineDash([]);
}
function dgGem(c, r, hh, rot, pal, o) {                                                      // a faceted crystal (hexagonal bipyramid), faces turned to the viewer
  o = o || {}; const n = 6, ring = [], top = [c[0], c[1], c[2] + hh], bot = [c[0], c[1], c[2] - hh], F = [];
  for (let i = 0; i < n; i++) { const a = rot + i / n * 2 * PI; ring.push([c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r, c[2] + hh * 0.14]); }
  for (let i = 0; i < n; i++) for (const ap of [top, bot]) { const a = ring[i], b = ring[(i + 1) % n], u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], v = [ap[0] - a[0], ap[1] - a[1], ap[2] - a[2]];
    let nx = u[1] * v[2] - u[2] * v[1], ny = u[2] * v[0] - u[0] * v[2], nz = u[0] * v[1] - u[1] * v[0]; const m = [(a[0] + b[0] + ap[0]) / 3 - c[0], (a[1] + b[1] + ap[1]) / 3 - c[1], (a[2] + b[2] + ap[2]) / 3 - c[2]];
    if (nx * m[0] + ny * m[1] + nz * m[2] < 0) { nx = -nx; ny = -ny; nz = -nz; } const L = Math.hypot(nx, ny, nz) || 1; if (nx + ny + nz <= 0) continue;
    F.push({ q: [ip(...a), ip(...b), ip(...ap)], k: Math.max(0, (nx * 0.169 + ny * 0.507 + nz * 0.845) / L), d: m[0] + m[1] + m[2] }); }
  F.sort((x, y) => x.d - y.d);
  for (const f of F) { const k = clamp(0.15 + 0.95 * f.k + (o.boost || 0)); ipath(f.q); ctx.fillStyle = `rgb(${lerp(pal[0][0], pal[1][0], k) | 0},${lerp(pal[0][1], pal[1][1], k) | 0},${lerp(pal[0][2], pal[1][2], k) | 0})`; ctx.fill(); ctx.strokeStyle = o.edge || 'rgba(255,190,200,0.6)'; ctx.lineWidth = o.lw ?? Math.max(0.4, IS * 0.02); ctx.lineJoin = 'round'; ctx.stroke(); }
}
function dgHeartState(t) { const ph = dgPhase(t), b = dgBeat(ph), on = clamp(sv('dgHeart', 1)), K = DGK, P = ST.hP || [K.hx, K.hy, K.hz]; return { ph, b, on, c: [P[0], P[1], P[2] + sv('hDz', 0) + 0.1 * Math.sin(t * 1.3)], s: 1 + 0.075 * b * on }; }      // hP [x, y, z]: the Heart moved (Day 7: to the end of the labyrinth)
function dgHeartCrystal(t, clip) {
  const H = dgHeartState(t), { b, on, c, s } = H, fast = clamp(sv('dgFast', 0)), p = ip(...c), pal = [[110, 6, 34], [255, 104 + 60 * b * on, 120 + 50 * b * on]], crk = clamp(sv('dgCrack', 0));
  dgGem(c, 0.62 * s, 1.18 * s, t * (0.45 + 1.2 * fast), pal, { boost: 0.16 * b * on + 0.1 * on - 0.25 * (1 - on) });
  if (crk > 0.01) { ctx.strokeStyle = `rgba(255,255,255,${0.95 * crk})`; ctx.lineWidth = Math.max(0.8, IS * 0.03); ctx.lineJoin = 'miter'; for (let k = 0; k < 4; k++) { ctx.beginPath(); let x = p[0] + (hash(k, 3701) - 0.5) * IS * 0.3, y = p[1] - IS * 0.9; ctx.moveTo(x, y); for (let j = 0; j < 6; j++) { x += (hash(k * 9 + j, 3702) - 0.5) * IS * 0.5; y += IS * 0.33; ctx.lineTo(x, y); } ctx.stroke(); } }
  dgLight(p, IS * (9.5 + 3.5 * b + 4 * fast), [255, 66, 70], (0.42 + 0.5 * b) * on, clip); dgLight(p, IS * (3.2 + b), [255, 214, 214], (0.6 + 0.3 * b) * on, clip); dgLight(p, IS * (16 + 6 * b), [150, 30, 44], (0.16 + 0.2 * b) * on);
  dgEmit(() => { glow16(p, Math.max(IS * (2.3 + 1.3 * b), 30 + 14 * b), '255,70,84', (0.34 + 0.4 * b) * on); glow16(p, Math.max(IS * (0.9 + 0.3 * b), 9 + 3 * b), '255,220,224', (0.3 + 0.35 * b) * on);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 7; i++) { const a = t * (0.16 + 0.5 * fast) * (i % 2 ? 1 : -1) + i * 0.9, L = IS * (3.2 + 2.2 * hash(i, 3711) + 2.5 * b), w = 0.06 + 0.05 * hash(i, 3712); ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(p[0] + Math.cos(a - w) * L, p[1] + Math.sin(a - w) * L * 0.8); ctx.lineTo(p[0] + Math.cos(a + w) * L, p[1] + Math.sin(a + w) * L * 0.8); ctx.closePath(); const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], L); g.addColorStop(0, `rgba(255,90,100,${(0.1 + 0.16 * b) * on})`); g.addColorStop(1, 'rgba(255,90,100,0)'); ctx.fillStyle = g; ctx.fill(); }
    for (let i = 0; i < 18; i++) { const u = (t * (0.22 + 0.2 * hash(i, 3721) + 0.5 * fast) + hash(i, 3722)) % 1, a = hash(i, 3723) * 6.3 + t * 0.3, r = 0.5 + 1.6 * hash(i, 3724), q = ip(c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r, c[2] - 1.6 + 3.6 * u); ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.5, IS * 0.03), 0, 7); ctx.fillStyle = `rgba(255,${110 + 80 * hash(i, 3725) | 0},120,${0.85 * Math.sin(u * PI) * on})`; ctx.fill(); }
    ctx.restore(); });
}
function dgShards(t, front) { const H = dgHeartState(t); for (let i = 0; i < 4; i++) { const a = t * 0.8 + i * PI / 2, x = H.c[0] + Math.cos(a) * 1.45, y = H.c[1] + Math.sin(a) * 1.45; if ((x + y > H.c[0] + H.c[1]) !== front) continue; dgGem([x, y, H.c[2] + 0.5 * Math.sin(t * 1.1 + i * 1.7)], 0.13, 0.3, t * 1.4 + i, [[130, 10, 40], [255, 130, 140]], { lw: Math.max(0.3, IS * 0.01), boost: 0.2 * H.b * H.on }); } }
// ---------------------------------------------------------------- the Heart chamber, open at the corner: a tall hall, a ledge where the stairs arrive, the Heart floating over its altar
function dgStepBox(k) { const R = DGK.rm, F = DGK.fs; return [R.lx + (k - 1) * F.run, -F.w, R.zf, R.lx + k * F.run, 0, R.lz - k * F.rise]; }
function dgRoom(t) {
  const K = DGK, R = K.rm, S = K.st, clipW = dgRoomClip(), clipS = dgScreen(clipW), kT = clamp(sv('dgTorch', 1)), H = dgHeartState(t), lw = Math.max(0.4, IS * 0.02);
  ctx.save(); ctx.beginPath(); dgSub(clipW); ctx.clip();
  ctx.fillStyle = '#0a0b16'; ctx.fillRect(0, 0, vw, vh);
  { const it = []; dgSpFacets(0, 158, 100, it); it.sort((u, v) => u.k - v.k); for (const f of it) f.fn(); }                                                    // the end of the tunnel, seen through its arch
  { const q = dgSpPt(1 / 360, 3.65 - K.sp.R, 0); dgBrazier(q[0], q[1], t, 53, q[2], kT, [clipS], 0.8); }                                                              // a brazier just inside the mouth of the tunnel: it lights the ledge
  dgPZ(R.zf, () => { ctx.fillStyle = rgbk([58, 54, 70], 1); ctx.fillRect(R.lx - 0.3, R.y0, -R.lx + 0.3, -R.y0);                                     // flagstones
    for (let j = 0, y = R.y0; y < 0; j++, y += 1.1) for (let i = 0, x = R.lx - 0.3 - (j % 2) * 0.55; x < 0; i++, x += 1.1) { const a = Math.max(x, R.lx - 0.3), b = Math.min(x + 1.1, 0), d = Math.hypot((a + b) / 2 - K.hx, y + 0.55 - K.hy); if (b - a < 0.1) continue; ctx.fillStyle = rgbk(d < 2.05 ? [108, 96, 120] : [132, 124, 140], 0.9 + 0.2 * hash(i * 31 + j, 3801)); ctx.fillRect(a + 0.035, y + 0.035, b - a - 0.07, Math.min(1.1, -y) - 0.07); }
    ctx.strokeStyle = 'rgba(20,18,30,0.5)'; ctx.lineWidth = 0.035; ctx.beginPath(); ctx.moveTo(-3.9, -0.5); ctx.lineTo(-3.4, -1.1); ctx.lineTo(-3.5, -1.7); ctx.moveTo(-0.5, -4.9); ctx.lineTo(-1.0, -5.5); ctx.lineTo(-0.9, -6.2); ctx.stroke(); });
  dgPY(R.y0, () => { dgBricks(R.x0, 0, R.zf, R.zc, 0.95, 0.5, 3821, [124, 118, 142], 0.88);                                                         // the right back wall: niches with skulls, the banner of the Heart
    for (const x of [-4.0, -0.75]) { ctx.beginPath(); ctx.moveTo(x - 0.45, R.zf + 1.9); ctx.lineTo(x - 0.45, R.zf + 3.1); ctx.arc(x, R.zf + 3.1, 0.45, PI, 0, true); ctx.lineTo(x + 0.45, R.zf + 1.9); ctx.closePath(); ctx.fillStyle = '#14121e'; ctx.fill(); ctx.strokeStyle = rgbk([156, 150, 172], 0.9); ctx.lineWidth = 0.08; ctx.stroke();
      ctx.beginPath(); ctx.arc(x, R.zf + 2.36, 0.26, 0, 7); ctx.fillStyle = '#cfc8b6'; ctx.fill(); ctx.fillRect(x - 0.15, R.zf + 1.99, 0.3, 0.22); ctx.fillStyle = '#14121e'; ctx.beginPath(); ctx.arc(x - 0.1, R.zf + 2.39, 0.07, 0, 7); ctx.arc(x + 0.1, R.zf + 2.39, 0.07, 0, 7); ctx.fill(); }
    const bx = -2.3, bt = R.zf + 7.5; ctx.beginPath(); ctx.moveTo(bx - 0.78, bt); ctx.lineTo(bx + 0.78, bt); ctx.lineTo(bx + 0.78, bt - 3.0); ctx.lineTo(bx, bt - 3.5); ctx.lineTo(bx - 0.78, bt - 3.0); ctx.closePath(); ctx.fillStyle = '#6e1a22'; ctx.fill(); ctx.strokeStyle = '#c9a54a'; ctx.lineWidth = 0.06; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(bx, bt - 0.6); ctx.lineTo(bx - 0.36, bt - 1.5); ctx.lineTo(bx, bt - 2.4); ctx.lineTo(bx + 0.36, bt - 1.5); ctx.closePath(); ctx.fillStyle = '#ff5a68'; ctx.fill(); ctx.strokeStyle = '#ffd0d4'; ctx.lineWidth = 0.04; ctx.stroke(); ctx.beginPath(); ctx.moveTo(bx - 0.36, bt - 1.5); ctx.lineTo(bx + 0.36, bt - 1.5); ctx.moveTo(bx, bt - 0.6); ctx.lineTo(bx, bt - 2.4); ctx.stroke();
    const g = ctx.createLinearGradient(0, R.zf + 4.5, 0, R.zc); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.6)'); ctx.fillStyle = g; ctx.fillRect(R.x0, R.zf + 4.5, -R.x0, R.zc - R.zf - 4.5);
    if (typeof dgDoorPlane === 'function') dgDoorPlane(t); });
  dgPX(R.x0, () => { dgBricks(R.y0, -S.d, R.lz, R.zc, 0.95, 0.5, 3811, [118, 112, 136], 0.64); dgBricks(-S.d, 0, R.lz + K.co.H, R.zc, 0.95, 0.5, 3815, [118, 112, 136], 0.64);          // the left back wall above the ledge, the doorway of the corridor
    ctx.strokeStyle = rgbk([150, 144, 168], 0.7); ctx.lineWidth = 0.16; ctx.beginPath(); ctx.moveTo(-S.d, R.lz); ctx.lineTo(-S.d, R.lz + K.co.H); ctx.lineTo(0, R.lz + K.co.H); ctx.stroke(); });
  line([ip(R.x0, R.y0, R.zf), ip(R.x0, R.y0, R.zc)], 'rgba(6,8,16,0.7)', Math.max(0.6, IS * 0.05));
  dgPX(R.lx, () => { dgBricks(R.y0, 0, R.zf, R.lz, 0.95, 0.5, 3831, [126, 120, 144], 0.62);                                                         // the face of the ledge: three blind arches
    for (const y of [-4.9, -3.1, -1.3]) { ctx.beginPath(); ctx.moveTo(y - 0.6, R.zf); ctx.lineTo(y - 0.6, R.zf + 2.0); ctx.arc(y, R.zf + 2.0, 0.6, PI, 0, true); ctx.lineTo(y + 0.6, R.zf); ctx.closePath(); ctx.fillStyle = 'rgba(14,12,24,0.3)'; ctx.fill(); ctx.strokeStyle = rgbk([156, 150, 172], 0.7); ctx.lineWidth = 0.09; ctx.stroke(); }
    ctx.fillStyle = rgbk([150, 144, 166], 0.62); ctx.fillRect(R.y0, R.lz - 0.3, -R.y0, 0.3); });
  dgPZ(R.lz, () => { ctx.fillStyle = rgbk([60, 56, 72], 1); ctx.fillRect(R.x0, R.y0, R.lx - R.x0, -R.y0); for (let j = 0, y = R.y0; y < 0; j++, y += 0.9) for (let i = 0, x = R.x0 - (j % 2) * 0.45; x < R.lx; i++, x += 0.9) { const a = Math.max(x, R.x0), b = Math.min(x + 0.9, R.lx); if (b - a < 0.1) continue; ctx.fillStyle = rgbk([142, 134, 150], 0.9 + 0.2 * hash(i * 29 + j, 3841)); ctx.fillRect(a + 0.03, y + 0.03, b - a - 0.06, Math.min(0.9, -y) - 0.06); } });
  line([ip(R.lx, R.y0, R.lz), ip(R.lx, 0, R.lz)], 'rgba(255,255,255,0.18)', Math.max(0.4, IS * 0.03));
  const items = [], add = (k, fn) => items.push({ k, fn });
  for (let k = 1; k < K.fs.n; k++) { const b = dgStepBox(k); add((b[0] + b[3]) / 2 + (b[1] + b[4]) / 2 - 1, () => ibox(b[0], b[1], b[2], b[3], b[4], b[5], [146, 140, 156], { lw, noL: true })); }             // the last flight, down to the floor
  for (const [x0, x1] of [[-5.38, -4.75], [-0.72, -0.04]]) add(x0 + R.y0 - 1, () => { ibox(x0, R.y0, R.zf, x1, R.y0 + 0.45, R.zc, [138, 132, 152], { lw }); ibox(x0 - 0.08, R.y0, R.zf, x1 + 0.08, R.y0 + 0.55, R.zf + 0.4, [152, 146, 164], { lw }); });
  add(-0.75 + R.y0 - 0.5, () => dgTorch([-0.38, R.y0 + 0.47, R.zf + 4.6], 'y', t, 51, kT, [clipS]));
  add(R.lx - 6.1, () => dgTorch([R.lx + 0.02, -6.05, R.zf + 3.0], 'x', t, 52, kT, [clipS]));
  dgLight(ip(R.x0 + 0.9, -1.9, R.lz + 1.4), IS * 5.5, [255, 186, 120], 0.3 * kT, [clipS]);                                                          // the light of the tunnel on the ledge
  const HM = sv('hMoved', 0) > 0.5;
  if (!HM) add(-7.0 - 3.9 - 1, () => { const c = ip(-7.0, -3.9, R.lz), rx = 0.8 * IRS * IS; ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, rx * 0.577, 0, 0, 2 * PI); ctx.fillStyle = '#b89a52'; ctx.fill(); ctx.strokeStyle = 'rgba(8,10,20,0.6)'; ctx.lineWidth = lw; ctx.stroke(); ctx.strokeStyle = 'rgba(96,74,36,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.02); for (let i = 0; i < 28; i++) { const a = hash(i, 3851) * 6.3, r = hash(i, 3852) * 0.72, q = ip(-7.0 + Math.cos(a) * r, -3.9 + Math.sin(a) * r, R.lz + 0.02); ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(q[0] + Math.cos(i) * IS * 0.2, q[1] + Math.sin(i) * IS * 0.08); ctx.stroke(); } });      // his straw bed
  const hk = K.hx + K.hy;
  if (!HM) add(hk - 1.6, () => { icyl(K.hx, K.hy, R.zf, 1.3, 0.22, [118, 110, 130], { lw }); icyl(K.hx, K.hy, R.zf + 0.22, 0.85, 0.45, [140, 132, 150], { lw, top: rgbk([88, 60, 84], 1) }); });
  if (!HM) add(hk - 0.4, () => { dgChain([H.c[0], H.c[1], H.c[2] + 1.05], [-1.3, -4.6, R.zc + 0.4], 0.35, t, 1); dgChain([H.c[0], H.c[1], H.c[2] + 1.05], [-3.5, -2.1, R.zc + 0.4], 0.35, t, 2); dgChain([H.c[0], H.c[1], H.c[2] - 0.95], [-0.6, -5.3, R.zf + 0.04], 0.3, t, 3); dgShards(t, false); });
  if (!HM) add(hk, () => dgHeartCrystal(t, [clipS]));
  if (!HM) add(hk + 0.4, () => { dgShards(t, true); dgChain([H.c[0], H.c[1], H.c[2] - 0.95], [-0.55, -1.7, R.zf + 0.04], 0.3, t, 4); dgChain([H.c[0], H.c[1], H.c[2] - 0.95], [-4.1, -2.0, R.zf + 0.04], 0.3, t, 5); });
  for (const [x, y, z, n, sd] of [[-0.3, -2.1, R.zf, 3, 2], [-7.65, -0.4, R.lz, 3, 3], [-0.4, -6.1, R.zf, 3, 4], [-3.6, -6.2, R.zf, 4, 1]]) add(x + y - 0.5, () => { for (let i = 0; i < n; i++) { const px = x + (hash(i, 3860 + sd) - 0.5) * 0.5, py = y + (hash(i, 3870 + sd) - 0.5) * 0.5, h = 0.16 + 0.2 * hash(i, 3880 + sd), b = ip(px, py, z), tp = ip(px, py, z + h), r = IS * (0.09 + 0.06 * hash(i, 3890 + sd)); line([b, tp], '#d8e8e4', Math.max(0.6, IS * 0.035)); ctx.beginPath(); ctx.ellipse(tp[0], tp[1], r, r * 0.55, 0, PI, 0); ctx.closePath(); ctx.fillStyle = '#7af0e0'; ctx.fill(); ctx.strokeStyle = 'rgba(8,30,30,0.7)'; ctx.lineWidth = Math.max(0.3, IS * 0.012); ctx.stroke(); }
    const q = ip(x, y, z + 0.25), tw = 0.75 + 0.25 * Math.sin(t * 1.3 + sd); dgLight(q, IS * 1.9, [90, 240, 224], 0.5 * tw, [clipS]); dgEmit(() => glow16(q, IS * 0.75, '100,240,224', 0.4 * tw)); });        // glowing mushrooms
  if (typeof dgProps === 'function') for (const a of dgProps(t, clipS)) items.push(a);
  if (typeof dgActors === 'function') for (const a of dgActors('room', t)) items.push(a);
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
  const dust = clamp(sv('dgDust', 0)); if (dust > 0.01) { ctx.fillStyle = `rgba(190,180,170,${0.75 * dust})`; for (let i = 0; i < 46; i++) { const u = (t * (0.5 + 0.5 * hash(i, 3901)) + hash(i, 3902)) % 1, x = R.x0 * hash(i, 3903), y = R.y0 * hash(i, 3904), q = ip(x, y, R.zc - 0.2 - (R.zc - R.zf) * u * u); ctx.fillRect(q[0], q[1], Math.max(0.6, IS * 0.03), Math.max(1.2, IS * (0.05 + 0.12 * u))); } }
  ctx.restore();
  if (!HM) dgEmit(() => {                                                                             // the circle of runes around the altar and the beam under the Heart, lit by every beat
    ctx.save(); ctx.beginPath(); for (const q of clipS) ctx.lineTo(q[0], q[1]); ctx.closePath(); ctx.clip(); ctx.globalCompositeOperation = 'lighter';
    const c = ip(K.hx, K.hy, R.zf + 0.01), a = (0.22 + 0.7 * H.b) * H.on; for (const [r, w] of [[1.95, 0.05], [1.62, 0.025]]) { ctx.beginPath(); ctx.ellipse(c[0], c[1], r * IRS * IS, r * IRS * IS * 0.577, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(255,70,84,${a})`; ctx.lineWidth = Math.max(0.6, IS * w); ctx.stroke(); }
    for (let i = 0; i < 10; i++) { const an = i / 10 * 2 * PI + 0.2, q = ip(K.hx + Math.cos(an) * 1.79, K.hy + Math.sin(an) * 1.79, R.zf + 0.01), s = IS * 0.1; ctx.strokeStyle = `rgba(255,96,104,${a})`; ctx.lineWidth = Math.max(0.5, IS * 0.02); ctx.beginPath(); const h1 = hash(i, 3911), h2 = hash(i, 3912); ctx.moveTo(q[0] - s, q[1] - s * 0.3 * h1); ctx.lineTo(q[0] + s * (h2 - 0.3), q[1] - s * 0.6); ctx.lineTo(q[0] + s, q[1] + s * 0.3 * h2); ctx.moveTo(q[0] - s * 0.4, q[1] + s * 0.5); ctx.lineTo(q[0] + s * 0.5 * h1, q[1] - s * 0.1); ctx.stroke(); }
    const b0 = ip(K.hx, K.hy, R.zf + 0.67), b1 = ip(H.c[0], H.c[1], H.c[2] - 1.0), bw = IS * 0.5, g = ctx.createLinearGradient(0, b0[1], 0, b1[1]); g.addColorStop(0, `rgba(255,80,96,${(0.3 + 0.3 * H.b) * H.on})`); g.addColorStop(1, 'rgba(255,80,96,0.02)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(b0[0] - bw, b0[1]); ctx.lineTo(b0[0] + bw, b0[1]); ctx.lineTo(b1[0] + bw * 0.25, b1[1]); ctx.lineTo(b1[0] - bw * 0.25, b1[1]); ctx.closePath(); ctx.fill();
    ctx.restore(); });
  line(dgScreen([[R.x0, 0, R.lz + K.co.H]].concat(clipW)), 'rgba(8,10,20,0.8)', Math.max(0.5, IS * 0.032));                                           // open where the tunnel comes in
  for (const [x, y, sd] of [[-7.3, 0, 1], [-6.2, 0, 2], [-4.4, 0, 3], [-3.0, 0, 4], [-1.5, 0, 5], [-0.45, 0, 10], [0, -0.9, 6], [0, -2.5, 7], [0, -4.1, 8], [0, -5.7, 9]]) { const L = 0.4 + 0.9 * hash(sd, 3921), w = 0.17 + 0.13 * hash(sd, 3922), a = y ? [0, y + w, R.zc] : [x - w, 0, R.zc], b = y ? [0, y - w, R.zc] : [x + w, 0, R.zc], c = y ? [0, y, R.zc - L] : [x, 0, R.zc - L]; ipath([ip(...a), ip(...b), ip(...c)]); ctx.fillStyle = rgbk([84, 86, 126], y ? 0.6 : 0.82); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,20,0.7)'; ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke(); }   // stalactites on the cut
}
// ---------------------------------------------------------------- the veins of the Heart in the rock (glow, after the light map)
function dgVeinsBuild() {
  const V = [], grow = (side, u, z, a, n, d0, w, sd) => { const pts = [[u, z]]; let d = d0; for (let i = 0; i < n; i++) { a += (hash(i, sd) - 0.5) * 0.9; u += Math.cos(a) * 0.85; z += Math.sin(a) * 0.85; if (u > -0.15) u = -0.15; pts.push([u, z]); if (hash(i, sd + 7) < 0.2 && n - i > 4) grow(side, u, z, a + (hash(i, sd + 9) < 0.5 ? 0.9 : -0.9), Math.floor((n - i) * 0.6), d + (i + 1) * 0.85, w * 0.65, sd + 31 + i); } V.push({ side, pts, d0, w }); };
  const R = DGK.rm;
  grow(0, -6.8, R.zf - 0.05, -PI / 2 - 0.5, 20, 0, 1, 4001); grow(0, -4.0, R.zf - 0.05, -PI / 2 - 0.1, 26, 0, 1, 4031); grow(0, -1.2, R.zf - 0.05, -PI / 2 + 0.1, 22, 0, 1, 4061); grow(0, -8.2, R.zf + 0.9, PI + 0.5, 14, 0, 0.8, 4091);
  grow(1, -1.0, R.zf - 0.05, -PI / 2 + 0.05, 24, 0, 1, 4121); grow(1, -3.6, R.zf - 0.05, -PI / 2 - 0.35, 22, 0, 1, 4151); grow(1, -6.7, R.zf + 1.5, PI + 0.3, 20, 0, 1, 4181); grow(1, -6.7, R.zf + 4.4, PI + 0.12, 18, 0, 0.9, 4211); grow(0, -12.6, R.zf + 2.2, PI - 0.1, 22, 0, 0.9, 4301); grow(1, -13, R.zf + 3.0, PI - 0.2, 22, 0, 0.9, 4331);
  return V;
}
function dgVeins(t) {
  if (!DGVEINS) DGVEINS = dgVeinsBuild(); const ph = dgPhase(t), on = clamp(sv('dgHeart', 1)) * clamp(sv('dgVeins', 1)); if (on <= 0.01) return;
  ctx.save(); if (typeof dgDeepClipOut === 'function') dgDeepClipOut(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  for (const v of DGVEINS) { const P = v.pts.map(([u, z]) => v.side ? ip(0, u, z) : ip(u, 0, z)); if (!P.some(p => onScreen(p, 40))) continue;
    for (let i = 0; i < P.length - 1; i++) { const d = v.d0 + i * 0.85, b = dgBeat(ph - d * 0.03), fade = Math.max(0, 1 - d / 26), a = (0.14 + 0.62 * b) * fade * on, w = v.w * (1 - 0.6 * i / P.length); if (a < 0.01) continue;
      ctx.beginPath(); ctx.moveTo(P[i][0], P[i][1]); ctx.lineTo(P[i + 1][0], P[i + 1][1]); ctx.strokeStyle = `rgba(255,50,64,${a * 0.5})`; ctx.lineWidth = Math.max(1.5, IS * 0.22 * w); ctx.stroke(); ctx.strokeStyle = `rgba(255,150,150,${a})`; ctx.lineWidth = Math.max(0.6, IS * 0.06 * w); ctx.stroke(); } }
  ctx.restore();
}
// ---------------------------------------------------------------- light map: ambient per surface + lights, multiplied over the picture
function dgLightPass(t) {
  if (!DGLM) DGLM = document.createElement('canvas'); if (DGLM.width !== vw || DGLM.height !== vh) { DGLM.width = vw; DGLM.height = vh; }
  const L = DGLM.getContext('2d'), K = DGK, amb = sv('dgAmb', 1), moon = sv('dgMoon', 1), P = q => { L.beginPath(); q.forEach((p, i) => i ? L.lineTo(p[0], p[1]) : L.moveTo(p[0], p[1])); L.closePath(); };
  L.setTransform(1, 0, 0, 1, 0, 0); L.globalCompositeOperation = 'source-over'; L.fillStyle = `rgb(${196 * moon + 30 | 0},${206 * moon + 30 | 0},${228 * moon + 27 | 0})`; L.fillRect(0, 0, vw, vh);
  const dw = clamp(sv('dgDawn', 0)), mx = (a, b) => lerp(a * moon, b, dw) | 0;                // dawn: the top warms up
  const T = [ip(K.X0, K.Y0, 0), ip(0, K.Y0, 0), ip(0, 0, 0), ip(K.X0, 0, 0)], g = L.createLinearGradient(T[0][0], T[0][1], T[2][0], T[2][1]); g.addColorStop(0, `rgb(${mx(150, 250)},${mx(170, 206)},${mx(226, 180)})`); g.addColorStop(1, `rgb(${mx(118, 230)},${mx(138, 180)},${mx(200, 160)})`); P(T); L.fillStyle = g; L.fill();
  const under = `rgb(${Math.min(255, 72 * amb) | 0},${Math.min(255, 76 * amb) | 0},${Math.min(255, 132 * amb) | 0})`, top = `rgb(${96 * moon | 0},${110 * moon | 0},${168 * moon | 0})`;
  for (const side of [0, 1]) { const o = ip(0, 0, 0); L.save(); side ? L.transform(-C30 * IS, S30 * IS, 0, -IS, o[0], o[1]) : L.transform(C30 * IS, S30 * IS, 0, -IS, o[0], o[1]); const u0 = side ? K.Y0 : K.X0, gg = L.createLinearGradient(0, 0.3, 0, -4.5); gg.addColorStop(0, top); gg.addColorStop(1, under); L.fillStyle = gg; L.fillRect(u0 - 0.5, K.ZB - 2, -u0 + 0.5, -K.ZB + 2.05); L.restore(); }
  L.globalCompositeOperation = 'lighter'; const lk = sv('dgLk', 1);                         // dgLk: gain of every lamp (close-ups at night: lower it so the dark stays around the torch)
  for (const [p, r, rgb, a0, clip] of DGLIGHTS) { const a = a0 * lk; if (p[0] < -r || p[0] > vw + r || p[1] < -r || p[1] > vh + r) continue; L.save(); if (clip) { L.beginPath(); for (const q of clip) { q.forEach((s, i) => i ? L.lineTo(s[0], s[1]) : L.moveTo(s[0], s[1])); L.closePath(); } L.clip(); }
    const gr = L.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); gr.addColorStop(0, `rgba(${rgb[0]},${rgb[1]},${rgb[2]},${Math.min(1, a)})`); gr.addColorStop(0.45, `rgba(${rgb[0]},${rgb[1]},${rgb[2]},${Math.min(1, a) * 0.42})`); gr.addColorStop(1, `rgba(${rgb[0]},${rgb[1]},${rgb[2]},0)`); L.fillStyle = gr; L.fillRect(p[0] - r, p[1] - r, 2 * r, 2 * r); L.restore(); }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply'; ctx.imageSmoothingEnabled = true; ctx.drawImage(DGLM, 0, 0, vw * dpr, vh * dpr); ctx.restore();
}
function dgAtmos(t) {
  const y0 = ip(0, 0, DGK.ZB + 15)[1], y1 = ip(0, 0, DGK.ZB + 2)[1]; if (y0 < vh) { const g = ctx.createLinearGradient(0, y0, 0, Math.max(y0 + 1, y1)); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.9)'); ctx.fillStyle = g; ctx.fillRect(0, y0, vw, vh - y0); }
  const bk = clamp(sv('dgBlack', 0)); if (bk > 0.001) { ctx.fillStyle = `rgba(0,0,0,${bk})`; ctx.fillRect(0, 0, vw, vh); }
}
// ---------------------------------------------------------------- frame
function renderDungeon(t) {
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  IS = cam.z; ICX = cam.x; ICY = cam.y; ICZ = 0; DGLIGHTS = []; DGEMIT = []; DGK.ZB = sv('dgZB', -88); DGK.X0 = sv('dgX0', -46);          // Day 7 (30 Nov): the block grows to the left for the big maze                // Day 2 on: the block goes deeper (the treasure room)
  if (sv('dgSheet', 0) > 0.5 && typeof renderSheet === 'function') { renderSheet(t); return; }
  if (sv('dgBlack', 0) > 0.995) { ctx.fillStyle = '#000'; ctx.fillRect(0, 0, vw, vh); if (typeof dgOverlay === 'function') dgOverlay(t); post23(t); return; }
  if (sv('vcu', 0) > 0.5 && typeof renderVisorCU === 'function') { renderVisorCU(t); post23(t); return; }
  if (sv('mapCU', 0) > 0.5 && typeof renderMapCU === 'function') { renderMapCU(t); if (typeof dgOverlay === 'function') dgOverlay(t); post23(t); return; }
  if (sv('coinCU', 0) > 0.5 && typeof renderCoinCU === 'function') { renderCoinCU(t); if (typeof dgOverlay === 'function') dgOverlay(t); post23(t); return; }
  if (sv('cn24', 0) > 0.5 && typeof dgCine24 === 'function') { dgCine24(t); if (typeof dgAnime22 === 'function') dgAnime22(t); if (typeof dgFx23 === 'function') dgFx23(t); post23(t); return; }      // Day 24: the evolutions' cut-ins
  if (sv('cn23', 0) > 0.5 && typeof dgCine23 === 'function') { dgCine23(t); if (typeof dgAnime22 === 'function') dgAnime22(t); if (typeof dgFx23 === 'function') dgFx23(t); post23(t); return; }      // Day 23: the hero's cut-ins
  if (sv('cn22', 0) > 0.5 && typeof dgCine22 === 'function') { dgCine22(t); if (typeof dgAnime22 === 'function') dgAnime22(t); if (typeof dgFx23 === 'function') dgFx23(t); post23(t); return; }      // Day 22: flat cut-ins
  if (sv('dgVista', 0) > 0.5 && typeof dgVista === 'function') { dgVista(t); if (typeof dgAnime22 === 'function') dgAnime22(t); if (typeof dgFx23 === 'function') dgFx23(t); post23(t); return; }
  dgBackdrop(t); dgTop(t); dgFaces(t); dgTunnel(t); if (typeof dgPit === 'function') dgPit(t); if (typeof dgCrypt === 'function') dgCrypt(t); if (typeof dgArmory === 'function') { dgArmory(t); if (typeof dgCurseRoom === 'function') dgCurseRoom(t); dgLabRoom(t); if (typeof dgHeartRoom === 'function') dgHeartRoom(t); if (typeof dgAcidRoom === 'function') dgAcidRoom(t); if (typeof dgRooms17 === 'function') dgRooms17(t); if (typeof dgRooms18 === 'function') dgRooms18(t); if (typeof dgRooms20 === 'function') dgRooms20(t); if (typeof dgOssRoom === 'function') { dgOssRoom(t); dgForgeRoom(t); if (typeof dgMintRoom === 'function') dgMintRoom(t); } } dgRoom(t); if (typeof dgDeep === 'function') dgDeep(t);
  if (typeof dgWorldFx23 === 'function') dgWorldFx23(t);
  if (typeof dgWorldFx24 === 'function') dgWorldFx24(t);
  dgLightPass(t);
  dgVeins(t); for (const f of DGEMIT) f();
  if (typeof dgOverlay === 'function') dgOverlay(t);
  dgAtmos(t); if (typeof dgAnime22 === 'function') dgAnime22(t); if (typeof dgFx23 === 'function') dgFx23(t); post23(t);
}
