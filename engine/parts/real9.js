// =================================================================== INFINITE DUNGEON · Day 9 · the real world, as isometric dioramas (3 Dec 2026)
// The same true isometric as the dungeon (ip, ibox, icyl, isph from real23.js), cut-open sets on a slab of ground, people as sprites (real9_people.js).
// ST keys: real9 · set9 ('resto' 'notary' 'home' 'street' 'room') · icz9 (height of the point at the centre of the frame) · night9 (0..1)
//   cast: ST.c9 = { name: { who: kind, x, y, z, f, k (scale), sit, walk, e, m, talk, af, ab, bag, vr, look, bob, blush, sweat, shade, glint, a } } (each field may be keyed in a shot)
//   props: scoot9 [x, y, f] (his scooter) · car9 [x, y] (the red car) · rain9 (0..1) · env9 (0..1 the envelope on the desk) · envGlow9 · monitor9 (0..1 the dungeon on his screen)
//   post (also over the dungeon): gray9 (0..1) · glitch9 (0..1) · msg9 (0..1 the notary's message slides in) · pause9 (0..1) · press9 (0..1) · disc9 (0..1) · bank9 (0..1 the phone)
let RW9T = 0;
function wq(pts, fill, st, lw) { ipath(pts.map(p => ip(p[0], p[1], p[2]))); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (st) { ctx.strokeStyle = st; ctx.lineWidth = lw || Math.max(0.4, IS * 0.012); ctx.lineJoin = 'round'; ctx.stroke(); } }
function wglow(P, r, rgb, a) { const p = ip(P[0], P[1], P[2]); if (a <= 0.003) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const R = r * IS, g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], R); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`); ctx.fillStyle = g; ctx.fillRect(p[0] - R, p[1] - R, 2 * R, 2 * R); ctx.restore(); }
function wWallY(x0, x1, y, z0, z1, col) { wq([[x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1]], col); }        // a face of the plane y = const (seen from +y)
function wWallX(x, y0, y1, z0, z1, col) { wq([[x, y0, z0], [x, y1, z0], [x, y1, z1], [x, y0, z1]], col); }        // a face of the plane x = const (seen from +x)
function wSlab(x0, y0, x1, y1, z, d, top, side) { ibox(x0, y0, z - d, x1, y1, z, side, { kt: 1, lw: Math.max(0.5, IS * 0.02) }); wq([[x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z]], top); }
function wTable(x, y, r, cloth, t) { icyl(x, y, 0, 0.07, 0.72, [40, 30, 28], { lw: 0.5 }); icyl(x, y, 0.72, r, 0.05, cloth); }
function wCandle(x, y, z, t, seed) { icyl(x, y, z, 0.03, 0.12, [240, 232, 210], { lw: 0.3 }); const f = 0.85 + 0.15 * Math.sin(t * 13 + seed), p = ip(x, y, z + 0.17); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.025, IS * 0.05 * f, 0, 0, 7); ctx.fillStyle = '#ffd36a'; ctx.fill(); wglow([x, y, z + 0.17], 1.4, '255,190,110', 0.5 * f); }
function wChair(x, y, f, col) { ibox(x - 0.22, y - 0.22, 0.42, x + 0.22, y + 0.22, 0.48, col, { lw: 0.5 }); for (const [dx, dy] of [[-0.18, -0.18], [0.18, -0.18], [-0.18, 0.18], [0.18, 0.18]]) ibox(x + dx - 0.03, y + dy - 0.03, 0, x + dx + 0.03, y + dy + 0.03, 0.42, [30, 22, 20], { lw: 0.3 }); const bx = f > 0 ? x - 0.24 : x + 0.18; ibox(bx, y - 0.22, 0.48, bx + 0.06, y + 0.22, 1.1, col, { lw: 0.5 }); }
function wPlant(x, y, z, s) { icyl(x, y, z, 0.22 * s, 0.42 * s, [150, 90, 60], { lw: 0.4 }); for (let q = 0; q < 7; q++) { const a = q / 7 * 2 * PI; isph([x + Math.cos(a) * 0.18 * s, y + Math.sin(a) * 0.18 * s, z + (0.6 + 0.25 * hash(q, 9771)) * s], 0.2 * s, [50, 110, 60], { lw: 0.4 }); } }
function wFrame(plane, a0, a1, z0, z1, art) {                                                       // a framed picture on a wall (plane 'y' at y = 0 face, or 'x' at x = 0 face)
  const P = (u, z) => plane === 'y' ? [u, 0.02, z] : [0.02, u, z]; wq([P(a0, z0), P(a1, z0), P(a1, z1), P(a0, z1)], '#c8a050', 'rgba(20,12,8,0.8)');
  const m = 0.08; wq([P(a0 + m, z0 + m), P(a1 - m, z0 + m), P(a1 - m, z1 - m), P(a0 + m, z1 - m)], art);
}
function wWindowX(y0, y1, z0, z1, t, day) {                                                         // a window in the wall x = 0 (night city or morning sky)
  const P = (u, z) => [0.02, u, z]; wq([P(y0, z0), P(y1, z0), P(y1, z1), P(y0, z1)], day ? '#bfe0f4' : '#0e1a34', 'rgba(20,14,10,0.9)', Math.max(0.8, IS * 0.05));
  ctx.save(); ipath([P(y0, z0), P(y1, z0), P(y1, z1), P(y0, z1)].map(q => ip(...q))); ctx.clip();
  if (!day) for (let i = 0; i < 30; i++) { const q = ip(0.02, lerp(y0, y1, hash(i, 9801)), lerp(z0, z1, hash(i, 9802))); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.02 + 0.05 * hash(i, 9803)), 0, 7); ctx.fillStyle = hash(i, 9804) > 0.5 ? 'rgba(255,200,120,0.8)' : 'rgba(140,190,255,0.7)'; ctx.fill(); }
  else { const g = ip(0.02, (y0 + y1) / 2, z1 - 0.3); ctx.beginPath(); ctx.arc(g[0], g[1], IS * 0.5, 0, 7); ctx.fillStyle = 'rgba(255,250,220,0.8)'; ctx.fill(); }
  ctx.restore(); line([ip(0.02, (y0 + y1) / 2, z0), ip(0.02, (y0 + y1) / 2, z1)], 'rgba(20,14,10,0.9)', Math.max(0.6, IS * 0.035)); line([ip(0.02, y0, (z0 + z1) / 2), ip(0.02, y1, (z0 + z1) / 2)], 'rgba(20,14,10,0.9)', Math.max(0.6, IS * 0.035));
}
function wCar(x, y, col, t) {                                                                     // a low sports car along x (red), with gold rims
  ibox(x - 2.1, y - 0.9, 0.22, x + 2.1, y + 0.9, 0.8, col, { lw: Math.max(0.4, IS * 0.02) }); ibox(x - 1.0, y - 0.8, 0.8, x + 0.8, y + 0.8, 1.2, [30, 34, 48], { lw: Math.max(0.4, IS * 0.02) });
  for (const [dx, dy] of [[-1.3, 0.92], [1.3, 0.92]]) { const p = ip(x + dx, y + dy, 0.3); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.34, IS * 0.3, 0, 0, 7); ctx.fillStyle = '#111'; ctx.fill(); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.17, IS * 0.15, 0, 0, 7); ctx.fillStyle = '#e0b040'; ctx.fill(); }
  const hl = ip(x + 2.12, y + 0.5, 0.6); wglow([x + 2.6, y + 0.5, 0.3], 3, '255,240,200', 0.25); ctx.beginPath(); ctx.arc(hl[0], hl[1], Math.max(1, IS * 0.1), 0, 7); ctx.fillStyle = '#fffbe6'; ctx.fill();
}
function wLamp(x, y, t) { line([ip(x, y, 0), ip(x, y, 4.2)], '#3a3f50', Math.max(0.8, IS * 0.1)); const h = ip(x, y, 4.2); ctx.beginPath(); ctx.arc(h[0], h[1], Math.max(1.5, IS * 0.2), 0, 7); ctx.fillStyle = '#ffe2a8'; ctx.fill(); wglow([x, y, 4.2], 2.4, '255,210,140', 0.5); wglow([x, y, 0], 3.5, '255,190,110', 0.22); }
function wBooks(plane, a0, a1, z, seed) {                                                         // a shelf of book spines on a wall
  const P = (u, zz, d) => plane === 'y' ? [u, d, zz] : [d, u, zz]; ibox(plane === 'y' ? a0 : 0, plane === 'y' ? 0 : a0, z - 0.06, plane === 'y' ? a1 : 0.3, plane === 'y' ? 0.3 : a1, z, [92, 62, 40], { lw: 0.5 });
  for (let u = a0 + 0.04, i = 0; u < a1 - 0.08; i++) { const w = 0.06 + 0.06 * hash(i, seed), h = 0.32 + 0.14 * hash(i, seed + 1), c = [[150, 50, 50], [50, 90, 150], [200, 170, 60], [60, 120, 80], [120, 70, 140], [180, 120, 70]][Math.floor(hash(i, seed + 2) * 6)];
    if (plane === 'y') ibox(u, 0.04, z, u + w, 0.26, z + h, c, { lw: 0.3, kl: 0.9 }); else ibox(0.04, u, z, 0.26, u + w, z + h, c, { lw: 0.3, kr: 0.8 }); u += w + 0.01; }
}
function wActors(t, items) {                                                                      // the cast of the shot (c.who = which person), sorted with the furniture
  const C9 = ST.c9 || {}; for (const name in C9) { const c = Object.assign({}, C9[name], ST['c9_' + name] || {}); for (const [kk, f] of [['c9e_', 'e'], ['c9m_', 'm'], ['c9af_', 'af'], ['c9ab_', 'ab']]) if (ST[kk + name] != null) c[f] = ST[kk + name];
    if (!c || (c.a ?? 1) <= 0.01) continue; const o = Object.assign({ t, seed: name.length * 1.7 }, c);
    if (c.ride) { items.push({ k: c.x + c.y + (c.dk || 0), fn: () => { rwScooter([c.x, c.y, c.z || 0], { f: c.f || 1 }); rwHuman(c.who || name, [c.x - 0.18 * (c.f || 1), c.y, (c.z || 0) + 0.3], Object.assign(o, { dir: rwDirX(c.f || 1), sit: 1, af: 'wheel', ab: 'wheel', noShadow: 1 })); } }); continue; }
    items.push({ k: c.x + c.y + (c.dk || 0), fn: () => rwHuman(c.who || name, [c.x, c.y, c.z || 0], o) }); }
  const sc = ST.scoot9; if (sc) items.push({ k: sc[0] + sc[1], fn: () => rwScooter([sc[0], sc[1], sc[3] || 0], { f: sc[2] || 1, k: 1 }) });
}
function wDraw(items) { items.sort((a, b) => a.k - b.k); for (const it of items) it.fn(); }
// ---------------------------------------------------------------- the restaurant (evening): interior 0..11 x 0..8, the sidewalk, the street, his scooter and the red car outside
function set9Resto(t) {
  wSlab(-0.4, -0.4, 14.5, 17, 0, 1.6, '#2a2a34', [58, 44, 40]);
  wq([[0, 8.2, 0.005], [14.5, 8.2, 0.005], [14.5, 11.2, 0.005], [0, 11.2, 0.005]], '#4a4a56'); wq([[11.2, 0, 0.005], [14.5, 0, 0.005], [14.5, 8.2, 0.005], [11.2, 8.2, 0.005]], '#4a4a56');
  wq([[-0.4, 11.4, 0.004], [14.5, 11.4, 0.004], [14.5, 17, 0.004], [-0.4, 17, 0.004]], '#1c2029'); ctx.save(); ctx.setLineDash([IS * 1.2, IS * 1.2]); line([ip(-0.4, 14.2, 0.01), ip(14.5, 14.2, 0.01)], 'rgba(230,210,140,0.6)', Math.max(0.6, IS * 0.08)); ctx.restore();
  line([ip(-0.4, 11.3, 0.02), ip(14.5, 11.3, 0.02)], '#6a6a76', Math.max(0.8, IS * 0.12));
  // floor: dark wood and a red runner
  wq([[0, 0, 0.1], [11, 0, 0.1], [11, 8, 0.1], [0, 8, 0.1]], '#4a2e22'); ctx.strokeStyle = 'rgba(20,10,6,0.4)'; ctx.lineWidth = Math.max(0.3, IS * 0.01); ctx.beginPath(); for (let y = 0.5; y < 8; y += 0.5) { const a = ip(0, y, 0.1), b = ip(11, y, 0.1); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); } ctx.stroke();
  ibox(0, 7.95, -0.4, 11, 8.05, 0.1, [74, 46, 34], { noT: false, lw: 0.6 }); ibox(10.95, 0, -0.4, 11.05, 8, 0.1, [74, 46, 34], { lw: 0.6 });
  // the two back walls: burgundy, dark wainscot, lamps, pictures, the big window with the city
  ibox(-0.3, -0.3, 0, 11, 0, 3.8, [70, 26, 36], { noL: false, lw: 0.6 }); ibox(-0.3, 0, 0, 0, 8, 3.8, [70, 26, 36], { lw: 0.6 });
  wWallY(0, 11, 0.01, 0.1, 1.1, '#3a1a14'); wWallX(0.01, 0, 8, 0.1, 1.1, '#2e140f'); line([ip(0, 0.02, 1.1), ip(11, 0.02, 1.1)], '#c8a050', Math.max(0.6, IS * 0.04)); line([ip(0.02, 0, 1.1), ip(0.02, 8, 1.1)], '#c8a050', Math.max(0.6, IS * 0.04));
  wWindowX(1.2, 6.8, 1.3, 3.4, t, false);
  wFrame('y', 0.8, 2.6, 1.7, 3.0, '#2a4a6a'); wFrame('y', 3.2, 5.6, 1.6, 3.1, '#7a5a2a');
  for (const [x, y] of [[3.0, 0.05], [6.2, 0.05]]) { const p = [x, y + 0.1, 2.6]; ibox(x - 0.08, y, 2.4, x + 0.08, y + 0.18, 2.75, [200, 160, 80], { lw: 0.4 }); wglow(p, 2.2, '255,190,110', 0.4); }
  // the bar and the pick-up counter, bottles on the wall, the sign
  for (const z of [1.7, 2.35]) { ibox(6.6, 0, z - 0.05, 10.6, 0.32, z, [92, 62, 40], { lw: 0.4 }); for (let i = 0; i < 14; i++) { const x = 6.8 + i * 0.27, c = [[60, 120, 70], [140, 60, 40], [200, 180, 120], [80, 60, 120]][(i + Math.round(z * 10)) % 4]; icyl(x, 0.16, z, 0.07, 0.3 + 0.08 * hash(i, z * 10), c, { lw: 0.3 }); } }
  ibox(6.5, 0.6, 0, 10.6, 1.5, 1.05, [64, 36, 28], { lw: 0.6 }); ibox(6.4, 0.55, 1.05, 10.7, 1.6, 1.12, [210, 204, 196], { lw: 0.5 });
  ibox(7.0, 1.0, 1.12, 7.5, 1.35, 1.5, [196, 158, 110], { lw: 0.4 }); ibox(7.65, 1.0, 1.12, 8.1, 1.35, 1.42, [196, 158, 110], { lw: 0.4 });
  const sg = ip(8.6, 0.04, 3.2); ctx.save(); ctx.font = `400 ${Math.max(8, IS * 0.42)}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = 'rgba(255,120,150,0.95)'; ctx.fillText('PICK-UP', sg[0], sg[1]); ctx.restore(); wglow([8.6, 0.2, 3.2], 2.2, '255,90,130', 0.35);
  // tables, chairs, the cast, plants
  const items = [];
  const TB = [[2.6, 4.2], [2.6, 6.8], [6.4, 4.6], [8.8, 6.8]];
  TB.forEach(([x, y], i) => { items.push({ k: x + y + 0.01, fn: () => { wTable(x, y, 0.62, [236, 232, 224]); wCandle(x, y, 0.77, t, i); if (i === 0) { const g = ip(x + 0.2, y - 0.25, 0.77); ctx.beginPath(); ctx.ellipse(g[0], g[1], IS * 0.12, IS * 0.06, 0, 0, 7); ctx.fillStyle = '#e8e4dc'; ctx.fill(); ctx.strokeStyle = 'rgba(40,30,20,0.5)'; ctx.stroke(); } } });
    items.push({ k: x - 0.85 + y - 0.02, fn: () => wChair(x - 0.85, y, 1, [92, 30, 36]) }); items.push({ k: x + 0.85 + y - 0.02, fn: () => wChair(x + 0.85, y, -1, [92, 30, 36]) }); });
  items.push({ k: 0.6 + 7.6, fn: () => wPlant(0.6, 7.5, 0.1, 1.2) }); items.push({ k: 10.4 + 0.4 + 2, fn: () => wPlant(10.3, 2.4, 0.1, 1.0) });
  items.push({ k: 12.2 + 9.2, fn: () => wLamp(12.2, 9.4, t) });
  if (ST.car9) items.push({ k: ST.car9[0] + ST.car9[1] + 1, fn: () => wCar(ST.car9[0], ST.car9[1], [196, 30, 40], t) });
  ibox(0, 7.9, 0.1, 4.0, 8.12, 0.55, [90, 40, 46], { lw: 0.5 }); ibox(6.0, 7.9, 0.1, 11, 8.12, 0.55, [90, 40, 46], { lw: 0.5 });          // the cut front walls (low)
  wActors(t, items); wDraw(items);
  ibox(10.88, 0, 0.1, 11.1, 3.0, 0.55, [90, 40, 46], { lw: 0.5 }); ibox(10.88, 5.5, 0.1, 11.1, 8.1, 0.55, [90, 40, 46], { lw: 0.5 });
  for (const [x, y] of [[2.6, 4.2], [6.4, 4.6], [8.8, 6.8], [2.6, 6.8]]) wglow([x, y, 3.3], 3.2, '255,200,140', 0.18);
}
// ---------------------------------------------------------------- the notary's office (morning): 0..8 x 0..6, books on both walls, a window, the desk, the envelope
function set9Notary(t) {
  wSlab(-0.4, -0.4, 8.6, 7.2, 0, 1.4, '#3a3230', [70, 56, 48]);
  wq([[0, 0, 0.08], [8.2, 0, 0.08], [8.2, 6.6, 0.08], [0, 6.6, 0.08]], '#6a4a34'); wq([[1.6, 1.2, 0.09], [6.8, 1.2, 0.09], [6.8, 5.4, 0.09], [1.6, 5.4, 0.09]], '#5a2a2e', 'rgba(200,160,90,0.6)');
  ibox(-0.3, -0.3, 0, 8.2, 0, 3.6, [176, 160, 136], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 6.6, 3.6, [176, 160, 136], { lw: 0.6 });
  wWallY(0, 8.2, 0.01, 0.08, 1.0, '#6a4630'); wWallX(0.01, 0, 6.6, 0.08, 1.0, '#5a3a26');
  for (const z of [1.3, 1.85, 2.4, 2.95]) { wBooks('x', 0.3, 3.2, z, 9100 + z * 10); wBooks('y', 4.6, 7.9, z, 9200 + z * 10); }
  const P = (u, z) => [u, 0.02, z]; wq([P(1.0, 1.2), P(3.6, 1.2), P(3.6, 3.3), P(1.0, 3.3)], '#cfe6f6', 'rgba(40,30,20,0.9)', Math.max(0.8, IS * 0.05));
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; wq([[1.0, 0.05, 1.2], [3.6, 0.05, 1.2], [5.4, 2.6, 0.09], [2.8, 2.6, 0.09]], 'rgba(255,240,200,0.10)'); ctx.restore();
  wFrame('x', 3.6, 4.8, 2.0, 3.0, '#e8dcc0'); wFrame('x', 4.9, 6.0, 2.0, 2.9, '#d6c8a8');
  const items = [];
  items.push({ k: 3.0 + 2.4 + 0.3, fn: () => { ibox(3.0, 1.7, 0, 5.0, 3.1, 0.78, [96, 60, 38], { lw: 0.6 }); ibox(2.95, 1.65, 0.78, 5.05, 3.15, 0.84, [110, 70, 44], { lw: 0.5 });
    wq([[3.3, 2.0, 0.845], [3.9, 2.0, 0.845], [3.9, 2.6, 0.845], [3.3, 2.6, 0.845]], '#f2ecdc', 'rgba(60,40,20,0.5)');
    icyl(4.6, 1.95, 0.84, 0.05, 0.36, [200, 170, 80], { lw: 0.3 }); ibox(4.35, 1.85, 1.18, 4.85, 2.1, 1.32, [40, 110, 60], { lw: 0.4 }); wglow([4.6, 2.05, 1.1], 1.8, '255,230,150', 0.45);
    const e = clamp(sv('env9', 1)); if (e > 0.01) { const c = [4.15, 2.75, 0.85], w = 0.45 * e, d = 0.3 * e; wq([[c[0] - w, c[1] - d, c[2]], [c[0] + w, c[1] - d, c[2]], [c[0] + w, c[1] + d, c[2]], [c[0] - w, c[1] + d, c[2]]], '#efe3c4', 'rgba(60,40,20,0.8)');
      const s = ip(c[0], c[1], c[2] + 0.02); dgGemP([s[0], s[1] + IS * 0.06], IS * 0.12 * e, '#e0283c'); const gl = clamp(sv('envGlow9', 0.4)) * (0.75 + 0.25 * Math.sin(t * 4)); wglow([c[0], c[1], c[2] + 0.05], 1.0 + 1.2 * gl, '255,50,70', 0.45 * gl); } } });
  items.push({ k: 2.2 + 2.4 - 0.05, fn: () => wChair(2.2, 2.4, 1, [60, 30, 26]) }); items.push({ k: 5.8 + 2.4 - 0.05, fn: () => wChair(5.8, 2.4, -1, [60, 30, 26]) });
  items.push({ k: 7.4 + 0.7, fn: () => { ibox(7.1, 0.3, 0, 7.8, 0.9, 2.4, [86, 54, 34], { lw: 0.5 }); const c = ip(7.45, 0.92, 1.8); ctx.beginPath(); ctx.arc(c[0], c[1], IS * 0.22, 0, 7); ctx.fillStyle = '#f2ead4'; ctx.fill(); ctx.strokeStyle = '#2a1a10'; ctx.lineWidth = Math.max(0.5, IS * 0.02); ctx.stroke(); line([c, [c[0], c[1] - IS * 0.15]], '#2a1a10', Math.max(0.5, IS * 0.02)); line([c, [c[0] + IS * 0.1, c[1]]], '#2a1a10', Math.max(0.5, IS * 0.02)); } });
  items.push({ k: 0.7 + 5.8, fn: () => wPlant(0.7, 5.8, 0.08, 1.1) });
  wActors(t, items); wDraw(items);
}
// ---------------------------------------------------------------- his family's dining room (evening): 0..7 x 0..5
function set9Home(t) {
  wSlab(-0.4, -0.4, 7.6, 6.0, 0, 1.4, '#34302e', [64, 52, 46]);
  wq([[0, 0, 0.08], [7.2, 0, 0.08], [7.2, 5.4, 0.08], [0, 5.4, 0.08]], '#7a6048');
  ibox(-0.3, -0.3, 0, 7.2, 0, 3.4, [120, 132, 110], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 5.4, 3.4, [120, 132, 110], { lw: 0.6 });
  for (let i = 0; i < 12; i++) { line([ip(0.3 + i * 0.6, 0.02, 0.08), ip(0.3 + i * 0.6, 0.02, 3.4)], 'rgba(255,255,255,0.08)', Math.max(0.5, IS * 0.05)); }
  wFrame('y', 1.0, 2.2, 1.8, 2.6, '#9ab0c8'); wFrame('y', 2.5, 3.3, 1.9, 2.6, '#c8b090'); wFrame('x', 1.0, 2.0, 1.8, 2.5, '#b0c8a0');
  const tv = [[5.0, 0.05, 1.2], [6.8, 0.05, 1.2], [6.8, 0.05, 2.2], [5.0, 0.05, 2.2]]; wq(tv, '#10141c', '#000'); wglow([5.9, 0.3, 1.7], 2.2, '120,180,255', 0.25 + 0.05 * Math.sin(t * 7));
  const items = [];
  items.push({ k: 3.2 + 2.3 + 0.3, fn: () => { ibox(1.9, 1.7, 0, 4.5, 2.9, 0.74, [130, 86, 52], { lw: 0.6 }); for (const [x, y] of [[2.4, 2.0], [3.2, 2.0], [4.0, 2.0], [2.6, 2.6], [3.8, 2.6]]) { const p = ip(x, y, 0.745); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.18, IS * 0.1, 0, 0, 7); ctx.fillStyle = '#f2f0ea'; ctx.fill(); ctx.strokeStyle = 'rgba(40,30,20,0.4)'; ctx.stroke(); } } });
  for (const [x, y, f] of [[1.5, 2.3, 1], [2.8, 1.2, 1], [3.8, 1.2, 1]]) items.push({ k: x + y - 0.05, fn: () => wChair(x, y, f, [110, 72, 44]) });
  items.push({ k: 6.4 + 4.6, fn: () => wPlant(6.4, 4.6, 0.08, 1.0) });
  wActors(t, items); wDraw(items);
  line([ip(3.2, 2.3, 3.4), ip(3.2, 2.3, 2.5)], '#2a2a2a', Math.max(0.5, IS * 0.03)); icyl(3.2, 2.3, 2.3, 0.35, 0.2, [220, 200, 150], { lw: 0.4 }); wglow([3.2, 2.3, 2.2], 3.4, '255,220,160', 0.35);
}
// ---------------------------------------------------------------- a street at night (delivery, rain, the red car): sidewalk y 0..3 under shop fronts, road y 3..9
function set9Street(t) {
  wSlab(-2, -6, 22, 12, 0, 1.4, '#1c2029', [44, 46, 54]);
  for (let i = 0; i < 6; i++) { const x0 = -2 + i * 4, h = 6 + 5 * hash(i, 9301), col = [[96, 54, 44], [78, 80, 90], [70, 62, 84]][i % 3]; ibox(x0, -6, 0, x0 + 3.9, -0.2, h, col, { lw: 0.6 });
    for (let r = 0; r < Math.floor(h / 2.4); r++) for (let c = 0; c < 3; c++) { const lit = hash(i * 31 + r * 7 + c, 9302) > 0.45, x = x0 + 0.5 + c * 1.2, z = 2.8 + r * 2.4; if (z > h - 0.8) continue; wq([[x, -0.18, z], [x + 0.7, -0.18, z], [x + 0.7, -0.18, z + 1.1], [x, -0.18, z + 1.1]], lit ? '#f2c878' : '#1a2234'); }
    wq([[x0 + 0.3, -0.18, 0.1], [x0 + 3.6, -0.18, 0.1], [x0 + 3.6, -0.18, 2.2], [x0 + 0.3, -0.18, 2.2]], ['#e8c070', '#7ab8e0', '#e07a9a'][i % 3]); wglow([x0 + 2, 0.4, 1.2], 2.6, ['255,200,120', '140,200,255', '255,120,170'][i % 3], 0.3); }
  wq([[-2, -0.2, 0.02], [22, -0.2, 0.02], [22, 3, 0.02], [-2, 3, 0.02]], '#3a3c46'); line([ip(-2, 3, 0.03), ip(22, 3, 0.03)], '#6a6a76', Math.max(0.8, IS * 0.12));
  ctx.save(); ctx.setLineDash([IS * 1.2, IS * 1.2]); line([ip(-2, 6, 0.02), ip(22, 6, 0.02)], 'rgba(230,210,140,0.6)', Math.max(0.6, IS * 0.08)); ctx.restore();
  const items = []; for (const x of [2, 10, 18]) items.push({ k: x + 2.6, fn: () => wLamp(x, 2.6, t) });
  if (ST.car9) items.push({ k: ST.car9[0] + ST.car9[1] + 1, fn: () => wCar(ST.car9[0], ST.car9[1], [196, 30, 40], t) });
  wActors(t, items); wDraw(items);
}
// ---------------------------------------------------------------- his room (night): 0..6 x 0..4.5, the bed, the desk and the monitor (the dungeon), a poster, the window
function set9Room(t) {
  wSlab(-0.4, -0.4, 6.4, 5.0, 0, 1.4, '#2a2a36', [52, 50, 60]);
  wq([[0, 0, 0.08], [6, 0, 0.08], [6, 4.6, 0.08], [0, 4.6, 0.08]], '#4a3a30'); wq([[1.6, 1.6, 0.09], [4.4, 1.6, 0.09], [4.4, 3.6, 0.09], [1.6, 3.6, 0.09]], '#36305a');
  ibox(-0.3, -0.3, 0, 6, 0, 3.0, [66, 74, 100], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 4.6, 3.0, [60, 66, 92], { lw: 0.6 });
  const dy9 = sv('day9', 0) > 0.5; wWindowX(1.6, 3.4, 1.2, 2.6, t, dy9); if (!dy9) { const m = ip(0.02, 2.0, 2.3); ctx.beginPath(); ctx.arc(m[0], m[1], IS * 0.18, 0, 7); ctx.fillStyle = '#f4f0d8'; ctx.fill(); }
  wFrame('y', 0.5, 1.6, 1.5, 2.6, '#c8323c'); const pp = ip(1.05, 0.03, 2.05); ctx.save(); ctx.font = `400 ${Math.max(5, IS * 0.16)}px Anton`; ctx.textAlign = 'center'; ctx.fillStyle = '#ffd43b'; ctx.fillText('LEVEL UP', pp[0], pp[1]); ctx.restore();
  const items = [];
  const bl = clamp(sv('blanket9', 0)); if (bl > 0.01) items.push({ k: 3.4, fn: () => { ctx.save(); ctx.globalAlpha = bl; ibox(0.1, 1.15, 0.52, 1.56, 2.18, 0.82, [64, 88, 136], { lw: 0.5 }); ctx.restore(); } });
  items.push({ k: 0.9 + 1.0, fn: () => { ibox(0.05, 0.1, 0, 1.6, 2.2, 0.36, [86, 62, 46], { lw: 0.5 }); ibox(0.1, 0.15, 0.36, 1.55, 2.15, 0.52, [196, 196, 210], { lw: 0.5 }); ibox(0.2, 0.2, 0.52, 1.2, 0.6, 0.64, [220, 222, 232], { lw: 0.4 }); ibox(0.1, 1.1, 0.52, 1.56, 2.18, 0.66, [64, 88, 136], { lw: 0.5 }); } });
  items.push({ k: 4.0 + 0.6, fn: () => { ibox(2.8, 0.1, 0.72, 5.4, 0.9, 0.78, [96, 70, 50], { lw: 0.5 }); for (const [u, w] of [[2.88, 0.15], [5.3, 0.15], [2.88, 0.8], [5.3, 0.8]]) ibox(u, w, 0, u + 0.06, w + 0.06, 0.72, [40, 40, 44], { lw: 0.3 });
    ibox(3.6, 0.22, 0.78, 4.8, 0.3, 1.55, [24, 24, 28], { lw: 0.5 }); const mon = clamp(sv('monitor9', 1)), sc = [[3.66, 0.31, 0.84], [4.74, 0.31, 0.84], [4.74, 0.31, 1.49], [3.66, 0.31, 1.49]]; wq(sc, mon > 0.5 ? '#3a2a5a' : '#0a0a10');
    if (mon > 0.5) { const c = ip(4.2, 0.32, 1.16); ctx.save(); ipath(sc.map(q => ip(...q))); ctx.clip(); ctx.fillStyle = '#8f6cff'; ctx.beginPath(); ctx.arc(c[0], c[1], IS * 0.12, 0, 7); ctx.fill(); ctx.fillStyle = '#ffd24a'; ctx.fillRect(c[0] - IS * 0.3, c[1] + IS * 0.12, IS * 0.6, IS * 0.06); ctx.restore(); wglow([4.2, 0.6, 1.2], 2.6, '150,110,255', 0.35); } } });
  items.push({ k: 5.5 + 3.9, fn: () => wPlant(5.5, 3.9, 0.08, 0.9) });
  wActors(t, items); wDraw(items);
}
// ---------------------------------------------------------------- the university lecture hall (morning): 0..10 x 0..7, tiered rows, the board, the professor
function set9Uni(t) {
  wSlab(-0.4, -0.4, 10.4, 7.6, 0, 1.4, '#30343c', [66, 62, 60]);
  wq([[0, 0, 0.08], [10, 0, 0.08], [10, 7.2, 0.08], [0, 7.2, 0.08]], '#8a7a66');
  ibox(-0.3, -0.3, 0, 10, 0, 4.2, [206, 200, 186], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 7.2, 4.2, [196, 190, 176], { lw: 0.6 });
  wq([[1.0, 0.02, 1.2], [6.4, 0.02, 1.2], [6.4, 0.02, 3.2], [1.0, 0.02, 3.2]], '#24443a', '#6a4a2a', Math.max(0.8, IS * 0.06));
  const bp = (u, z) => ip(u, 0.03, z); ctx.save(); ctx.strokeStyle = 'rgba(240,240,230,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.025); ctx.beginPath(); const a = bp(1.5, 2.8), b = bp(4.2, 2.8); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); for (let i = 0; i < 3; i++) { const c = bp(1.5, 2.3 - i * 0.35), d = bp(5.5 - i * 0.8, 2.3 - i * 0.35); ctx.moveTo(c[0], c[1]); ctx.lineTo(d[0], d[1]); } ctx.stroke(); ctx.restore();
  for (let i = 0; i < 3; i++) wq([[0.02, 1.2 + i * 2.0, 1.4], [0.02, 2.6 + i * 2.0, 1.4], [0.02, 2.6 + i * 2.0, 3.4], [0.02, 1.2 + i * 2.0, 3.4]], '#cfe6f6', 'rgba(60,50,40,0.8)', Math.max(0.6, IS * 0.04));
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; wq([[0.05, 1.2, 3.4], [0.05, 6.6, 3.4], [4.6, 7.0, 0.1], [4.6, 1.4, 0.1]], 'rgba(255,245,210,0.07)'); ctx.restore();
  const items = [];
  items.push({ k: 3.6 + 1.0, fn: () => ibox(2.8, 0.7, 0, 4.4, 1.3, 1.0, [120, 84, 56], { lw: 0.5 }) });
  for (let r = 0; r < 3; r++) { const y0 = 2.6 + r * 1.5, z = 0.1 + r * 0.45; items.push({ k: 1 + y0 - 0.4, fn: () => { ibox(0.4, y0 - 0.5, 0, 9.6, y0 + 0.9, z, [110, 100, 92], { lw: 0.5 }); ibox(0.6, y0 - 0.45, z, 9.4, y0 - 0.1, z + 0.75, [150, 110, 76], { lw: 0.5 }); } }); }
  wActors(t, items); wDraw(items);
}
// ---------------------------------------------------------------- frame
function renderReal9(t) {
  RW9T = t; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  IS = cam.z; ICX = cam.x; ICY = cam.y; ICZ = sv('icz9', 0);
  const city = ST.set9 === 'city', day = ST.set9 === 'notary' || ST.set9 === 'uni' || ST.set9 === 'bank' || (ST.set9 === 'cafe' && !(sv('night12', 0) > 0.5)) || sv('day9', 0) > 0.5; const g = ctx.createLinearGradient(0, 0, 0, vh); g.addColorStop(0, city ? '#8ccaf0' : day ? '#2a3448' : '#0c1020'); g.addColorStop(1, city ? '#eef4f0' : day ? '#141a26' : '#05070e'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh);
  if (!city) for (let i = 0; i < 40; i++) { const x = hash(i, 9901) * vw, y = hash(i, 9902) * vh * 0.7, r = 4 + 18 * hash(i, 9903); ctx.save(); ctx.globalCompositeOperation = 'lighter'; const gg = ctx.createRadialGradient(x, y, 0, x, y, r); gg.addColorStop(0, `rgba(${hash(i, 9904) > 0.5 ? '255,200,120' : '140,180,255'},0.10)`); gg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gg; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore(); }
  const S = ST.set9; if (S === 'resto') set9Resto(t); else if (S === 'notary') set9Notary(t); else if (S === 'home') set9Home(t); else if (S === 'street') set9Street(t); else if (S === 'room') set9Room(t); else if (S === 'uni') set9Uni(t); else if (S === 'city') set10City(t); else if (S === 'bank') set11Bank(t); else if (S === 'cafe') set11Cafe(t); else if (S === 'exroom') set12ExRoom(t); else if (S === 'pent13') set13Pent(t);
  const rn = sv('rain9', 0); if (rn > 0.01) { ctx.save(); ctx.strokeStyle = `rgba(180,210,255,${0.45 * rn})`; ctx.lineWidth = 1.3; for (let i = 0; i < 160; i++) { const x = (hash(i, 9911) * vw + t * 40) % vw, y = (hash(i, 9912) * vh + t * 900) % vh; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 5, y + 20); ctx.stroke(); } ctx.restore(); }
  if (typeof dgLabels === 'function') dgLabels(t);
  post23(t);
}
// ---------------------------------------------------------------- screen effects, over the real world and over the dungeon (the game freezes, the message, pause, quit, the bank)
function post9(t) {
  const gr = clamp(sv('gray9', 0)), gl = clamp(sv('glitch9', 0)), msg = clamp(sv('msg9', 0)), pm = clamp(sv('pause9', 0)), pr = clamp(sv('press9', 0)), dc = clamp(sv('disc9', 0)), bk = clamp(sv('bank9', 0));
  const lt = clamp(sv('letter9', 0)), sy = clamp(sv('sys9', 0)), lh = clamp(sv('life9', 0));
  if (typeof post11 === 'function') post11(t);
  if (typeof post12 === 'function') post12(t);
  if (typeof post13 === 'function') post13(t);
  if (gr + gl + msg + pm + dc + bk + lt + sy + lh + clamp(sv('fb9', 0)) <= 0.001) return;
  ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  const fb = clamp(sv('fb9', 0)); if (fb > 0.01) { ctx.globalAlpha = 0.85 * fb; ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = '#808080'; ctx.fillRect(0, 0, vw, vh); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
    ctx.fillStyle = `rgba(40,60,90,${0.18 * fb})`; ctx.fillRect(0, 0, vw, vh); const vg = ctx.createRadialGradient(vw / 2, vh / 2, vh * 0.3, vw / 2, vh / 2, vh * 0.75); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(0,0,0,${0.55 * fb})`); ctx.fillStyle = vg; ctx.fillRect(0, 0, vw, vh); }
  if (gr > 0.01) { ctx.globalAlpha = gr; ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = '#808080'; ctx.fillRect(0, 0, vw, vh); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; ctx.fillStyle = `rgba(8,8,14,${0.22 * gr})`; ctx.fillRect(0, 0, vw, vh);
    for (let i = 0; i < 5; i++) { const y = hash(Math.floor(t * 8) + i, 9921) * vh; ctx.fillStyle = `rgba(255,60,80,${0.22 * gr * hash(i, 9922)})`; ctx.fillRect(0, y, vw, 2 + 5 * hash(i, 9923)); } }
  if (gl > 0.01) { const cv = ctx.canvas; for (let i = 0; i < 10; i++) { const y = hash(Math.floor(t * 24) * 7 + i, 9931) * vh, h = 8 + 70 * hash(Math.floor(t * 24) + i, 9932), dx = (hash(Math.floor(t * 24) + i, 9933) - 0.5) * 120 * gl; ctx.drawImage(cv, 0, y * dpr, cv.width, h * dpr, dx, y, vw, h); } }
  if (msg > 0.01 && pm < 0.05) { const y = lerp(-140, 250, eOutBack(msg, 1.3)); ctx.beginPath(); ctx.roundRect(26, y - 80, vw - 52, 160, 26); ctx.fillStyle = 'rgba(246,246,250,0.97)'; ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,0.3)'; ctx.lineWidth = 2; ctx.stroke();
    ctx.beginPath(); ctx.roundRect(48, y - 60, 46, 46, 11); ctx.fillStyle = '#34c759'; ctx.fill(); ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.ellipse(71, y - 39, 14, 11, 0, 0, 7); ctx.fill();
    ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillStyle = '#6b6b74'; ctx.font = '700 14px Inter'; ctx.fillText('MESSAGES', 108, y - 48); ctx.textAlign = 'right'; ctx.fillText('now', vw - 46, y - 48); ctx.textAlign = 'left';
    ctx.fillStyle = '#111'; ctx.font = '800 20px Inter'; ctx.fillText("Notary's office", 108, y - 22); ctx.fillStyle = '#1a1a1a'; ctx.font = '600 19px Inter'; ctx.fillText('Your grandfather has passed away.', 48, y + 14); ctx.fillText('Please come to our office tomorrow.', 48, y + 42); }
  if (pm > 0.01) { ctx.globalAlpha = pm; ctx.fillStyle = 'rgba(6,4,14,0.72)'; ctx.fillRect(0, 0, vw, vh); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '400 56px Anton'; ctx.fillStyle = '#fff'; ctx.fillText('PAUSED', vw / 2, 300);
    ['RESUME', 'SETTINGS', 'QUIT GAME'].forEach((s, i) => { const y = 400 + i * 86, q = i === 2, k = q ? 1 - 0.08 * Math.sin(pr * PI) : 1; ctx.save(); ctx.translate(vw / 2, y); ctx.scale(k, k); ctx.beginPath(); ctx.roundRect(-150, -32, 300, 64, 14); ctx.fillStyle = q ? (pr > 0.4 ? '#ff4a3a' : 'rgba(255,74,58,0.25)') : 'rgba(255,255,255,0.08)'; ctx.fill(); ctx.strokeStyle = q ? '#ff4a3a' : 'rgba(255,255,255,0.3)'; ctx.lineWidth = 2; ctx.stroke(); ctx.font = '800 22px Inter'; ctx.fillStyle = '#fff'; ctx.fillText(s, 0, 2); ctx.restore(); });
    const cx = lerp(420, 300, clamp(pr * 1.5)), cy = lerp(700, 590, clamp(pr * 1.5)); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx, cy + 34); ctx.lineTo(cx + 9, cy + 26); ctx.lineTo(cx + 17, cy + 42); ctx.lineTo(cx + 23, cy + 39); ctx.lineTo(cx + 15, cy + 23); ctx.lineTo(cx + 27, cy + 23); ctx.closePath(); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = '#111'; ctx.lineWidth = 2.5; ctx.stroke(); ctx.globalAlpha = 1; }
  if (dc > 0.01) { const k = Math.max(1, Math.round(1 + dc * 36)), cv = ctx.canvas; if (k > 1) { const tmp = document.createElement('canvas'); tmp.width = Math.ceil(cv.width / k); tmp.height = Math.ceil(cv.height / k); tmp.getContext('2d').drawImage(cv, 0, 0, tmp.width, tmp.height); ctx.imageSmoothingEnabled = false; ctx.drawImage(tmp, 0, 0, tmp.width, tmp.height, 0, 0, vw, vh); ctx.imageSmoothingEnabled = true; }
    ctx.fillStyle = `rgba(0,0,0,${clamp((dc - 0.5) * 2)})`; ctx.fillRect(0, 0, vw, vh); ctx.globalAlpha = clamp(dc * 4) * clamp((1 - dc) * 5 + 0.0001 + (dc > 0.98 ? 0 : 0.2)); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '400 58px Anton'; ctx.lineJoin = 'round'; ctx.lineWidth = 10; ctx.strokeStyle = '#0a0a0a'; ctx.strokeText('DISCONNECTED', vw / 2, 470); ctx.fillStyle = '#ff4a3a'; ctx.fillText('DISCONNECTED', vw / 2, 470); ctx.globalAlpha = 1; }
  if (bk > 0.01) { const y = lerp(vh + 400, vh * 0.47, eOutBack(clamp(bk * 3.4), 1.2)), dep = clamp((bk - 0.5) * 3); ctx.save(); ctx.translate(vw / 2, y); ctx.rotate(-0.04); ctx.beginPath(); ctx.roundRect(-160, -310, 320, 620, 40); ctx.fillStyle = '#14151b'; ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = 5; ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-144, -292, 288, 584, 28); const g = ctx.createLinearGradient(0, -292, 0, 292); g.addColorStop(0, '#1f3a6a'); g.addColorStop(1, '#0e1a34'); ctx.fillStyle = g; ctx.fill();
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#cfe4ff'; ctx.font = '800 20px Inter'; ctx.fillText('MY BANK', 0, -230); ctx.fillStyle = '#8fb0e0'; ctx.font = '700 14px Inter'; ctx.fillText(ST.bkLbl || 'BALANCE', 0, -150); ctx.font = '400 42px Anton'; ctx.fillStyle = dep > 0.5 ? '#8cff9a' : '#fff'; ctx.fillText(dep > 0.5 ? (ST.bkBal1 || '$1,000,312.40') : (ST.bkBal0 || '$312.40'), 0, -106);
    if (dep > 0.01) { const ny = lerp(-400, -10, eOutBack(dep, 1.6)); ctx.globalAlpha = clamp(dep * 3); ctx.beginPath(); ctx.roundRect(-130, ny - 52, 260, 104, 18); ctx.fillStyle = 'rgba(245,248,255,0.97)'; ctx.fill(); ctx.strokeStyle = '#8cff9a'; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = '#1a2a1a'; ctx.font = '800 13px Inter'; ctx.fillText('DEPOSIT RECEIVED', 0, ny - 26); ctx.font = '400 30px Anton'; ctx.fillStyle = '#1d9a3a'; ctx.fillText(ST.bkDep || '+$1,000,000.00', 0, ny + 6); ctx.fillStyle = '#55605a'; ctx.font = '700 11px Inter'; ctx.fillText(ST.bkDepL || 'INHERITANCE TRANSFER', 0, ny + 34); ctx.globalAlpha = 1; }
    ctx.fillStyle = '#9fe2ff'; ctx.font = '800 13px Inter'; ctx.fillText('[ SYSTEM ] FOLLOWER REWARDS', 0, 150); ctx.font = '400 30px Anton'; ctx.fillStyle = '#ffffff'; ctx.fillText('$' + Math.round(sv('rew9', 0)).toLocaleString('en-US'), 0, 188); ctx.font = '700 12px Inter'; ctx.fillStyle = '#8fb0e0'; ctx.fillText('+$100 PER NEW FOLLOWER', 0, 222);
    ctx.restore(); }
  if (lh > 0.01) { ctx.globalAlpha = lh; ctx.beginPath(); ctx.roundRect(14, 14, 252, 84, 12); ctx.fillStyle = 'rgba(10,8,16,0.8)'; ctx.fill(); ctx.strokeStyle = '#ffd43b'; ctx.lineWidth = 2; ctx.stroke();
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.font = '400 22px Anton'; ctx.fillStyle = '#ffd43b'; ctx.fillText('REAL LIFE', 28, 36); ctx.font = '800 12px Inter'; ctx.fillStyle = '#cfc6e8'; ctx.fillText(String(ST.lifeT9 || 'DAY 9'), 132, 36);
    const bal = sv('bal9', 312.4); ctx.font = '800 12px Inter'; ctx.fillStyle = '#9a90b8'; const bl9 = ST.balL9 || 'BALANCE'; ctx.fillText(bl9, 28, 62); const bx9 = Math.max(96, 28 + ctx.measureText(bl9).width + 10); ctx.font = '400 22px Anton'; ctx.fillStyle = bal > 1000 ? '#8cff9a' : '#ffffff'; ctx.fillText('$' + bal.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }), bx9, 63);
    ctx.font = '800 11px Inter'; ctx.fillStyle = '#9a90b8'; ctx.fillText('ZERO \u00b7 GOBLIN SHAMAN IN THE GAME', 28, 86); ctx.globalAlpha = 1; }
  if (lt > 0.01) { const e = eOutBack(clamp(lt * 1.4), 1.3), op = clamp((lt - 0.45) * 2.5); ctx.save(); ctx.translate(vw / 2, vh * 0.44); ctx.rotate(-0.04); ctx.scale(e, e);
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.beginPath(); ctx.roundRect(-200, -150, 400, 300, 6); ctx.fillStyle = '#f2e8d0'; ctx.fill(); ctx.shadowBlur = 0; ctx.strokeStyle = '#3a2a1a'; ctx.lineWidth = 3; ctx.stroke();
    if (op < 0.99) { ctx.globalAlpha = 1 - op; ctx.beginPath(); ctx.moveTo(-200, -150); ctx.lineTo(0, 10); ctx.lineTo(200, -150); ctx.strokeStyle = '#b8a47a'; ctx.lineWidth = 4; ctx.stroke(); ctx.beginPath(); for (let i = 0; i < 14; i++) { const an = i / 14 * 2 * PI, r = i % 2 ? 40 : 46; ctx.lineTo(Math.cos(an) * r, 10 + Math.sin(an) * r); } ctx.closePath(); ctx.fillStyle = '#a8141e'; ctx.fill(); ctx.strokeStyle = '#111'; ctx.lineWidth = 3; ctx.stroke();
      ctx.beginPath(); ctx.moveTo(0, -18); ctx.lineTo(16, 10); ctx.lineTo(0, 38); ctx.lineTo(-16, 10); ctx.closePath(); ctx.fillStyle = '#ff3a52'; ctx.fill(); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(0, 10, 0, 0, 10, 110); g.addColorStop(0, `rgba(255,60,80,${0.5 * (1 - op)})`); g.addColorStop(1, 'rgba(255,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(-120, -100, 240, 220); ctx.globalCompositeOperation = 'source-over'; }
    if (op > 0.01) { ctx.globalAlpha = op; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#2a1a10'; ctx.font = 'italic 600 22px Georgia, serif'; ctx.fillText('Log in, Zero.', 0, -10); ctx.font = 'italic 400 16px Georgia, serif'; ctx.fillText('\u2014 Grandpa', 60, 40); ctx.globalAlpha = 1; }
    ctx.restore(); }
  if (sy > 0.01) { const e = eOutBack(clamp(sy * 1.5), 1.4), x = vw / 2, y = vh * 0.36; ctx.save(); ctx.translate(x, y); ctx.scale(e, e); ctx.globalAlpha = clamp(sy * 3);
    ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(0, 0, 0, 0, 0, 300); g.addColorStop(0, 'rgba(80,180,255,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, 600, 600); ctx.globalCompositeOperation = 'source-over';
    ctx.beginPath(); ctx.roundRect(-225, -130, 450, 260, 10); ctx.fillStyle = 'rgba(8,20,44,0.92)'; ctx.fill(); ctx.strokeStyle = '#59c8ff'; ctx.lineWidth = 3; ctx.stroke(); ctx.beginPath(); ctx.roundRect(-215, -120, 430, 240, 6); ctx.strokeStyle = 'rgba(89,200,255,0.4)'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#9fe2ff'; ctx.font = '800 16px Inter'; ctx.fillText('[ SYSTEM ]', 0, -92); ctx.font = '400 34px Anton'; ctx.fillStyle = '#ffffff'; ctx.fillText('FOLLOWER REWARD', 0, -48); ctx.font = '800 17px Inter'; ctx.fillStyle = '#9fe2ff'; ctx.fillText('UNLOCKED', 0, -14);
    const k = clamp((sy - 0.5) * 2.5); ctx.globalAlpha = clamp(sy * 3) * k; ctx.font = '400 40px Anton'; ctx.fillStyle = '#8cff9a'; ctx.fillText('1 NEW FOLLOWER = $100', 0, 40); ctx.font = '700 13px Inter'; ctx.fillStyle = '#7ab0d0'; ctx.fillText('paid to your account \u00b7 source: unknown', 0, 84);
    ctx.restore(); }
  ctx.restore();
}
