// =================================================================== INFINITE DUNGEON · Day 2 (23 Nov 2026): the treasure room
// Top comment of Day 2: @stompie_abrahams, "We gotta have a treasure room first to honour each kill" (129 likes, liked by the author). Producer's choices:
// a door behind the Heart, a staircase going even deeper, a treasure room twice the size of the Heart's under it, built by Zero. At dawn, carts of gold
// wait at the cave (22,990 coins, one for every follower who was there when the village burned); the skeletons carry it down. At midnight a thief comes;
// the skeleton patrol catches him in the tunnel. Zero takes back the coin he stole (the hidden clue: coin no. 1).
// ST keys · dgZB (bottom of the block: -100 from Day 2 on) dgDoor (0..1 the door is dug) dgStair (0..1 the stairs are dug) dgVault (0..1: up to 0.45 the room is dug,
//   0.45..0.9 walls, floor, gallery and flight are built, 0.9..1 the fires are lit) dgVGold (0..1 the heaps grow) dgVTop (0..1 the heroes' gold on the top) dgCoin1 (0..1 coin
//   no. 1 on the top) dgEngr (0..1 the number glows) dgCarts (0..1) dgCartGold (0..1 gold left in the carts) dgDawn (0..1) hordeU (metres: far heroes on the path)
//   carriers: cu (metres along the carriers' way, first skeleton) cN cGap · patrol: pu (metres along the heroes' way) pN pGap pdir (1 going down, -1 going up) padv pflare
//   thief: tu (metres along the heroes' way) or tx ty tz · tf (facing) tdir trun tsneak tfear tcoin tlook · tpoof (0..1 the patrol jumps on him) tcl ([x, y, z] his cloak; tclv 0 hides it) tclc (the coin by it)
//   coinCU (cut-in: the coin in Zero's hand) zpick (0..1 Zero holds a pickaxe) zsw (swing phase, 1 per stroke)
const eout = u => 1 - Math.pow(1 - clamp(u), 3);                                          // ease out (cubic)
const DGV = { x0: -17, y0: -9, zf: -83, zc: -69,
  dr: { x0: -3.0, x1: -1.4, h: 2.9 },                                               // the door behind the Heart, in the back wall of the Heart room (plane y = rm.y0)
  p1: { x0: -3.0, ya: -7.0, n: 12, run: 0.467, rise: 0.45, H: 2.9, land: 1.6 },     // the stairs behind it, cut open by the right face: down towards -y, then a landing; the way goes on in the dark
  dw: { x0: -5.6, x1: -3.8, z: -77, h: 2.8 },                                       // where the stairs come out: a doorway high in the back wall of the treasure room
  gl: { x0: -6.4, y1: -7.6 },                                                       // the gallery in front of it, top at dw.z
  fl: { x0: -2.2, n: 12, run: 0.5 },                                                // the grand flight along the right face, from the gallery down to the floor (towards +y)
  heaps: [[-9.5, -4.6, 3.4, 3.0], [-14.0, -6.4, 2.2, 1.9], [-13.6, -1.9, 1.7, 1.3], [-5.0, -3.4, 1.5, 1.1], [-8.6, -7.9, 1.5, 1.1], [-11.9, -8.0, 1.1, 0.8], [-16.0, -3.9, 0.9, 0.7], [-3.6, -1.0, 0.8, 0.5]],
};
{ const P = DGV.p1; P.yEnd = P.ya - P.n * P.run; P.zEnd = DGK.rm.zf - P.n * P.rise; P.yLand = P.yEnd - P.land; }
function dgClipHalf(poly, ax, v, keepGE) { const out = [], ins = p => keepGE ? p[ax] >= v : p[ax] <= v;       // keep the part of a polygon on one side of a plane (axis ax = v)
  for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length], ia = ins(a), ib = ins(b); if (ia) out.push(a); if (ia !== ib) { const u = (v - a[ax]) / (b[ax] - a[ax]); out.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u]); } } return out; }
function dgVaultClip() { const V = DGV; return [[V.x0, 0, V.zc], [0, 0, V.zc], [0, V.y0, V.zc], [0, V.y0, V.zf], [0, 0, V.zf], [V.x0, 0, V.zf]]; }
function dgPassPoly(s) {                                                                       // the opening of the stairs on the right face (plane x = 0), dug up to s
  const P = DGV.p1, zr = DGK.rm.zf, pts = [[0, P.ya, zr + P.H], [0, P.yEnd, P.zEnd + 3.1], [0, P.yLand, P.zEnd + 3.1], [0, P.yLand, P.zEnd], [0, P.yEnd, P.zEnd]];
  for (let k = P.n; k >= 1; k--) { const y = P.ya - (k - 1) * P.run; pts.push([0, y, zr - k * P.rise], [0, y, zr - (k - 1) * P.rise]); }
  const s_ = s ?? 1; return s_ >= 0.999 ? pts : dgClipHalf(pts, 1, P.ya - s_ * (P.ya - P.yLand), true);
}
function dgDeepClipOut() {                                                                    // clip that leaves out the openings of the stairs and the treasure room (for the veins)
  const s = clamp(sv('dgStair', 0)), v = clamp(sv('dgVault', 0)), pit = (typeof dgPitPolys === 'function' ? dgPitPolys() : []).concat(typeof dgCryptPolys === 'function' ? dgCryptPolys() : []); if (s <= 0.001 && v <= 0.001 && !pit.length) return;
  ctx.beginPath(); ctx.rect(-50, -50, vw + 100, vh + 100); for (const poly of [s > 0.001 ? dgPassPoly(s) : null, v > 0.001 ? dgVaultClip() : null, ...pit]) { if (!poly || poly.length < 3) continue; const q = dgScreen(poly); q.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); } ctx.clip('evenodd');
}
// ---------------------------------------------------------------- small things: heaps of gold, chests, a crown, goblets, gems
function dgHeap(x, y, z, r, h, sd, t, glint) {                                               // a heap of gold coins on a floor (r: radius, h: height, metres)
  if (h < 0.02 || r < 0.05) return; const c = ip(x, y, z), rx = r * IRS * IS * 0.82, ry = rx * 0.577, H = h * IS, T = [c[0], c[1] - H];
  const sil = () => { ctx.beginPath(); ctx.moveTo(c[0] - rx, c[1]); ctx.bezierCurveTo(c[0] - rx * 0.78, c[1] - H * 0.5, T[0] - rx * 0.42, T[1] - H * 0.02, T[0], T[1]); ctx.bezierCurveTo(T[0] + rx * 0.42, T[1] - H * 0.02, c[0] + rx * 0.78, c[1] - H * 0.5, c[0] + rx, c[1]); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, PI); ctx.closePath(); };
  sil(); const g = ctx.createLinearGradient(c[0] - rx * 0.6, T[1], c[0] + rx * 0.7, c[1] + ry); g.addColorStop(0, '#fff3a6'); g.addColorStop(0.35, '#f6c63e'); g.addColorStop(0.8, '#c88a1c'); g.addColorStop(1, '#8a5a10'); ctx.fillStyle = g; ctx.fill();
  ctx.save(); sil(); ctx.clip(); const n = Math.min(160, Math.round(18 + r * r * 14)), cw = Math.max(0.8, IS * 0.13);
  for (let i = 0; i < n; i++) { const a = hash(i, sd) * 2 - 1, f = Math.pow(hash(i, sd + 1), 0.7) * Math.pow(Math.max(0, 1 - a * a), 0.9), px = c[0] + a * rx * 0.96, py = c[1] - f * H + ry * (hash(i, sd + 2) - 0.3) * 0.6 * (1 - f);
    ctx.beginPath(); ctx.ellipse(px, py, cw, cw * (0.45 + 0.2 * hash(i, sd + 3)), (hash(i, sd + 4) - 0.5) * 0.8, 0, 2 * PI); ctx.fillStyle = i % 5 ? '#f8d050' : '#ffeb8a'; ctx.fill(); ctx.strokeStyle = 'rgba(120,70,8,0.75)'; ctx.lineWidth = Math.max(0.35, IS * 0.012); ctx.stroke(); }
  ctx.restore(); sil(); ctx.strokeStyle = 'rgba(70,40,6,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.022); ctx.stroke();
  for (let i = 0; i < Math.round(3 + r * 3); i++) { const a = hash(i, sd + 9) * 2 * PI, rr = 1.02 + 0.25 * hash(i, sd + 10), px = c[0] + Math.cos(a) * rx * rr, py = c[1] + Math.abs(Math.sin(a)) * ry * rr; ctx.beginPath(); ctx.ellipse(px, py, cw, cw * 0.5, 0, 0, 2 * PI); ctx.fillStyle = '#f2c23c'; ctx.fill(); ctx.strokeStyle = 'rgba(110,64,8,0.8)'; ctx.lineWidth = Math.max(0.35, IS * 0.012); ctx.stroke(); }   // stray coins on the floor
  if (glint > 0.01) dgEmit(() => { for (let i = 0; i < Math.round(2 + r * 1.6); i++) { const u = (t * (0.45 + 0.3 * hash(i, sd + 20)) + hash(i, sd + 21)) % 1, a = hash(i, sd + 22) * 1.6 - 0.8, f = hash(i, sd + 23) * (1 - a * a), s = Math.sin(u * PI), px = c[0] + a * rx * 0.85, py = c[1] - f * H * 0.95, rr = Math.max(1.5, IS * 0.22) * s * glint;
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,250,215,${0.9 * s * glint})`; ctx.lineWidth = Math.max(0.6, IS * 0.02); ctx.beginPath(); ctx.moveTo(px - rr, py); ctx.lineTo(px + rr, py); ctx.moveTo(px, py - rr); ctx.lineTo(px, py + rr); ctx.stroke(); glow16([px, py], rr * 1.6, '255,230,150', 0.4 * s * glint); ctx.restore(); } });
  return T;
}
function dgChest(x, y, z, e, sd, open) {                                                     // a chest bound in gold, its lid open on its gold
  if (e <= 0.01) return; const w = 0.62 * e, d = 0.42 * e, h = 0.52 * e;
  ibox(x - w, y - d, z, x + w, y + d, z + h, [118, 70, 36], { lw: Math.max(0.4, IS * 0.02) });
  for (const xx of [x - w * 0.62, x + w * 0.62]) { ipath([ip(xx - 0.05, y + d, z), ip(xx + 0.05, y + d, z), ip(xx + 0.05, y + d, z + h), ip(xx - 0.05, y + d, z + h)]); ctx.fillStyle = '#e0a83a'; ctx.fill(); }
  ipath([ip(x - 0.08, y + d, z + h * 0.45), ip(x + 0.08, y + d, z + h * 0.45), ip(x + 0.08, y + d, z + h * 0.8), ip(x - 0.08, y + d, z + h * 0.8)]); ctx.fillStyle = '#f2c84a'; ctx.fill(); ctx.strokeStyle = 'rgba(60,30,6,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.015); ctx.stroke();
  if (open) { dgHeap(x, y, z + h, Math.max(0.1, w * 0.95), 0.26 * e, sd, 0, 0); const a = ip(x - w, y - d, z + h), b = ip(x + w, y - d, z + h), b2 = ip(x + w, y - d - 0.22 * e, z + h + 0.55 * e), a2 = ip(x - w, y - d - 0.22 * e, z + h + 0.55 * e);
    ipath([a, b, b2, a2]); ctx.fillStyle = rgbk([118, 70, 36], 0.8); ctx.fill(); ctx.strokeStyle = 'rgba(30,16,8,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke(); }
  else { ibox(x - w, y - d, z + h, x + w, y + d, z + h * 1.35, [132, 80, 42], { lw: Math.max(0.4, IS * 0.02) }); }
}
function dgCrown(p, s) {                                                                     // a crown at a screen point (s: pixels)
  ctx.save(); ctx.translate(p[0], p[1]); ctx.beginPath(); ctx.moveTo(-s, 0); ctx.lineTo(-s, -s * 0.7); ctx.lineTo(-s * 0.5, -s * 0.32); ctx.lineTo(0, -s * 0.95); ctx.lineTo(s * 0.5, -s * 0.32); ctx.lineTo(s, -s * 0.7); ctx.lineTo(s, 0); ctx.closePath();
  ctx.fillStyle = '#ffd24a'; ctx.fill(); ctx.strokeStyle = 'rgba(80,44,6,0.9)'; ctx.lineWidth = Math.max(0.6, s * 0.09); ctx.stroke();
  for (const [dx, col] of [[-0.55, '#e0404e'], [0, '#3aa0ff'], [0.55, '#e0404e']]) { ctx.beginPath(); ctx.arc(dx * s, -s * 0.2, s * 0.13, 0, 7); ctx.fillStyle = col; ctx.fill(); }
  ctx.fillStyle = 'rgba(255,255,255,0.45)'; ctx.fillRect(-s * 0.85, -s * 0.12, s * 1.7, s * 0.08); ctx.restore();
}
function dgGoblet(p, s) { ctx.save(); ctx.translate(p[0], p[1]); ctx.beginPath(); ctx.moveTo(-s * 0.45, 0); ctx.lineTo(s * 0.45, 0); ctx.lineTo(s * 0.12, -s * 0.15); ctx.lineTo(s * 0.1, -s * 0.6); ctx.quadraticCurveTo(s * 0.6, -s * 0.7, s * 0.55, -s * 1.2); ctx.lineTo(-s * 0.55, -s * 1.2); ctx.quadraticCurveTo(-s * 0.6, -s * 0.7, -s * 0.1, -s * 0.6); ctx.lineTo(-s * 0.12, -s * 0.15); ctx.closePath();
  ctx.fillStyle = '#f0b83a'; ctx.fill(); ctx.strokeStyle = 'rgba(80,44,6,0.9)'; ctx.lineWidth = Math.max(0.5, s * 0.08); ctx.stroke(); ctx.beginPath(); ctx.arc(0, -s * 0.85, s * 0.12, 0, 7); ctx.fillStyle = '#e0404e'; ctx.fill(); ctx.restore(); }
function dgGemP(p, s, col) { ctx.beginPath(); ctx.moveTo(p[0], p[1] - s); ctx.lineTo(p[0] + s * 0.7, p[1] - s * 0.3); ctx.lineTo(p[0], p[1] + s * 0.35); ctx.lineTo(p[0] - s * 0.7, p[1] - s * 0.3); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = 'rgba(10,10,20,0.8)'; ctx.lineWidth = Math.max(0.4, s * 0.12); ctx.stroke(); ctx.fillStyle = 'rgba(255,255,255,0.6)'; ctx.fillRect(p[0] - s * 0.18, p[1] - s * 0.55, s * 0.22, s * 0.18); }
function dgRaw(u0, u1, v0, v1, sd) {                                                          // raw rock, freshly dug (plane coordinates)
  ctx.fillStyle = '#2c2734'; ctx.fillRect(u0, v0, u1 - u0, v1 - v0);
  for (let i = 0; i < 70; i++) { const u = lerp(u0, u1, hash(i, sd)), v = lerp(v0, v1, hash(i, sd + 1)), r = 0.3 + 0.9 * hash(i, sd + 2); ctx.beginPath(); ctx.ellipse(u, v, r, r * 0.6, hash(i, sd + 3) * 3, 0, 2 * PI); ctx.fillStyle = i % 3 ? 'rgba(70,62,80,0.55)' : 'rgba(18,16,24,0.5)'; ctx.fill(); }
  ctx.strokeStyle = 'rgba(12,10,18,0.55)'; ctx.lineWidth = 0.06; for (let i = 0; i < 14; i++) { const u = lerp(u0, u1, hash(i, sd + 5)), v = lerp(v0, v1, hash(i, sd + 6)); ctx.beginPath(); ctx.moveTo(u, v); ctx.lineTo(u + 0.6 * (hash(i, sd + 7) - 0.5), v + 0.8); ctx.lineTo(u + 0.2, v + 1.4); ctx.stroke(); }
}
function dgArch(u0, u1, v0, h, fill, edge, lw) { const r = (u1 - u0) / 2, c = (u0 + u1) / 2; ctx.beginPath(); ctx.moveTo(u0, v0); ctx.lineTo(u0, v0 + h - r); ctx.arc(c, v0 + h - r, r, PI, 0, true); ctx.lineTo(u1, v0); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (edge) { ctx.strokeStyle = edge; ctx.lineWidth = lw || 0.1; ctx.stroke(); } }
function dgCarve(text, u, v, hgt, flip, glow, t) {                                           // big numbers carved in a wall (plane coordinates, hgt in metres), inlaid with gold
  ctx.save(); ctx.translate(u, v); ctx.scale((flip ? -1 : 1) * hgt / 100, -hgt / 100); ctx.font = '400 100px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillStyle = 'rgba(8,6,12,0.85)'; ctx.fillText(text, 3, 4); ctx.fillStyle = '#c89632'; ctx.fillText(text, 0, 0); ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(60,34,6,0.9)'; ctx.strokeText(text, 0, 0);
  ctx.restore();
}
// ---------------------------------------------------------------- the door behind the Heart (drawn by dgRoom in the plane of its back wall: u = x, v = z)
function dgDoorPlane(t) {
  const p = clamp(sv('dgDoor', 0)); if (p <= 0.001) return; const D = DGV.dr, zr = DGK.rm.zf, c = (D.x0 + D.x1) / 2, w = (D.x1 - D.x0) * (0.25 + 0.75 * eout(p)), h = D.h * (0.2 + 0.8 * eout(clamp(p * 1.25)));
  if (p > 0.6) { const e = clamp((p - 0.6) / 0.4); for (let i = 0; i < 9; i++) { const a = PI - i / 8 * PI, r = w / 2 + 0.22; ctx.save(); ctx.translate(c + Math.cos(a) * r, zr + h - w / 2 + Math.sin(a) * r); ctx.rotate(a - PI / 2); ctx.fillStyle = rgbk([160, 154, 176], 0.9 * e + 0.1); ctx.fillRect(-0.2, -0.17, 0.4, 0.34); ctx.strokeStyle = 'rgba(14,12,22,0.8)'; ctx.lineWidth = 0.05; ctx.strokeRect(-0.2, -0.17, 0.4, 0.34); ctx.restore(); }
    for (const s of [-1, 1]) { ctx.fillStyle = rgbk([150, 144, 166], 0.9); ctx.fillRect(c + s * (w / 2 + 0.05) - (s > 0 ? 0 : 0.34), zr, 0.34, h - w / 2); ctx.strokeStyle = 'rgba(14,12,22,0.7)'; ctx.lineWidth = 0.05; ctx.strokeRect(c + s * (w / 2 + 0.05) - (s > 0 ? 0 : 0.34), zr, 0.34, h - w / 2); } }
  dgArch(c - w / 2, c + w / 2, zr, h, '#07060c', null);
  const lit = clamp(sv('dgStair', 0)) * clamp(sv('dgTorch', 1)); if (lit > 0.01) { ctx.save(); dgArch(c - w / 2, c + w / 2, zr, h, null, null); ctx.clip(); const g = ctx.createLinearGradient(0, zr, 0, zr + h); g.addColorStop(0, `rgba(255,170,90,${0.45 * lit})`); g.addColorStop(0.5, `rgba(255,140,70,${0.12 * lit})`); g.addColorStop(1, 'rgba(255,140,70,0)'); ctx.fillStyle = g; ctx.fillRect(c - w, zr, 2 * w, h);
    ctx.strokeStyle = `rgba(255,200,140,${0.35 * lit})`; ctx.lineWidth = 0.05; for (let k = 0; k < 4; k++) { const v = zr + 0.12 + k * 0.1; ctx.beginPath(); ctx.moveTo(c - w / 2 + 0.1 + k * 0.08, v); ctx.lineTo(c + w / 2, v); ctx.stroke(); } ctx.restore(); }
}
// ---------------------------------------------------------------- the stairs behind the door, in section on the right face
function dgPassage(t) {
  const s = clamp(sv('dgStair', 0)); if (s <= 0.001) return;
  const P = DGV.p1, zr = DGK.rm.zf, poly = dgPassPoly(s); if (poly.length < 3) return; const scr = dgScreen(poly), kT = clamp(sv('dgTorch', 1)), lw = Math.max(0.4, IS * 0.02);
  ctx.save(); ipath(scr); ctx.clip(); ctx.fillStyle = '#0b0a14'; ctx.fillRect(0, 0, vw, vh);
  dgPX(P.x0, () => { dgBricks(P.yLand, P.ya, P.zEnd - 0.6, zr + P.H + 0.6, 0.9, 0.45, 5101, [116, 110, 134], 0.7);
    dgArch(P.yLand + 0.25, P.yEnd - 0.05, P.zEnd, 2.6, '#06050b', rgbk([150, 144, 168], 0.8), 0.12);                                                  // the way goes on, in the dark
    const g = ctx.createLinearGradient(0, P.zEnd + 2, 0, zr + P.H + 0.6); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.55)'); ctx.fillStyle = g; ctx.fillRect(P.yLand, P.zEnd + 2, P.ya - P.yLand, zr + P.H + 0.6 - P.zEnd - 2); });
  dgPY(P.yLand, () => dgBricks(P.x0, 0, P.zEnd, P.zEnd + 3.2, 0.9, 0.45, 5111, [124, 118, 142], 0.8));
  const items = [], add = (k, fn) => items.push({ k, fn });
  add(P.x0 + P.yLand + P.zEnd - 2, () => ibox(P.x0, P.yLand, P.zEnd - 0.8, 0, P.yEnd, P.zEnd, [146, 140, 156], { lw }));
  for (let k = P.n; k >= 1; k--) { const y0 = P.ya - k * P.run, y1 = y0 + P.run, z1 = zr - k * P.rise; add(P.x0 / 2 + y0 + z1, () => ibox(P.x0, y0, z1 - 0.8, 0, y1, z1, [146, 140, 156], { lw, noL: false })); }
  const ty = -10.2, tz = zr - (P.ya - ty) / P.run * P.rise + 2.0; add(P.x0 + ty + tz, () => dgTorch([P.x0 + 0.02, ty, tz], 'x', t, 56, kT, [scr]));
  dgLight(ip(-1.2, -9.5, zr - 2.6), IS * 6.5, [255, 186, 120], 0.45 * kT, [scr]);
  if (typeof dgActors === 'function') for (const a of dgActors('pass', t)) items.push(a);
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
  if (s < 0.999) { const yc = P.ya - s * (P.ya - P.yLand), zc = Math.max(P.zEnd, zr - (P.ya - yc) / P.run * P.rise); for (let i = 0; i < 14; i++) { const u = (t * 0.9 + hash(i, 5121)) % 1, q = ip(-1.5 + (hash(i, 5122) - 0.5) * 2.6, yc + 0.2, zc + 0.3 + 2.4 * hash(i, 5123) + 0.5 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.08 + 0.12 * u), 0, 7); ctx.fillStyle = `rgba(170,160,170,${0.5 * (1 - u)})`; ctx.fill(); } }
  ctx.restore();
  ipath(scr); ctx.strokeStyle = 'rgba(8,10,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.stroke();
}
// ---------------------------------------------------------------- the treasure room
function dgVaultRoom(t) {
  const v = clamp(sv('dgVault', 0)); if (v <= 0.001) return;
  const V = DGV, clipW = dgVaultClip(), clipS = dgScreen(clipW), dig = clamp(v / 0.45), bld = clamp((v - 0.45) / 0.45), fire = clamp((v - 0.9) / 0.1), kT = clamp(sv('dgTorch', 1)) * fire, lw = Math.max(0.4, IS * 0.02), gold = clamp(sv('dgVGold', 0));
  const bw = eout(clamp(bld / 0.7)), bf = clamp((bld - 0.15) / 0.6), bg = eout(clamp((bld - 0.35) / 0.55)), bs = clamp((bld - 0.55) / 0.45);
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(-4.7, -8.6, -77.5), R = IS * 26 * eout(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0c0a12'; ctx.fillRect(0, 0, vw, vh);
  dgPY(V.y0, () => { dgRaw(V.x0, 0, V.zf, V.zc, 5201); const top = lerp(V.zf, V.zc, bw); if (bld > 0) dgBricks(V.x0, 0, V.zf, top, 1.0, 0.5, 5211, [130, 120, 140], 0.88);         // the back wall
    if (bld > 0.2) { for (const x of [-15.2, -12.0, -8.8]) dgArch(x - 1.1, x + 1.1, V.zf, 4.2, 'rgba(14,12,22,0.35)', rgbk([170, 160, 180], 0.8), 0.1); }
    if (bw > 0.6) dgArch(V.dw.x0, V.dw.x1, V.dw.z, V.dw.h, '#06050b', rgbk([176, 168, 190], 0.9), 0.14);
    const g = ctx.createLinearGradient(0, V.zf + 4, 0, V.zc); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.55)'); ctx.fillStyle = g; ctx.fillRect(V.x0, V.zf + 4, -V.x0, V.zc - V.zf - 4); });
  dgPX(V.x0, () => { dgRaw(V.y0, 0, V.zf, V.zc, 5221); const top = lerp(V.zf, V.zc, bw); if (bld > 0) dgBricks(V.y0, 0, V.zf, top, 1.0, 0.5, 5231, [122, 114, 136], 0.72);               // the left wall: the number
    if (bld > 0.95 && sv('dgEngrA', 1) > 0.01) { const e = clamp(sv('dgEngr', 0)); ctx.save(); ctx.globalAlpha *= clamp(sv('dgEngrA', 1)); dgCarve('22,990', -4.0, -77.2, 1.8, true, e, t); ctx.strokeStyle = rgbk([200, 160, 70], 0.8); ctx.lineWidth = 0.08; ctx.beginPath(); ctx.moveTo(-1.3, -78.5); ctx.lineTo(-6.7, -78.5); ctx.moveTo(-1.3, -75.9); ctx.lineTo(-6.7, -75.9); ctx.stroke(); ctx.restore(); }
    const g = ctx.createLinearGradient(0, V.zf + 6, 0, V.zc); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.5)'); ctx.fillStyle = g; ctx.fillRect(V.y0, V.zf + 6, -V.y0, V.zc - V.zf - 6); });
  line([ip(V.x0, V.y0, V.zf), ip(V.x0, V.y0, V.zc)], 'rgba(6,8,16,0.7)', Math.max(0.6, IS * 0.05));
  dgPZ(V.zf, () => { ctx.fillStyle = '#2a2532'; ctx.fillRect(V.x0, V.y0, -V.x0, -V.y0); const yl = lerp(V.y0, 0, bf);                                       // the floor: flagstones laid from the back
    for (let j = 0, y = V.y0; y < yl - 0.05; j++, y += 1.2) for (let i = 0, x = V.x0 - (j % 2) * 0.6; x < 0; i++, x += 1.2) { const a = Math.max(x, V.x0), b = Math.min(x + 1.2, 0); if (b - a < 0.1) continue; ctx.fillStyle = rgbk([128, 118, 134], 0.88 + 0.22 * hash(i * 37 + j, 5241)); ctx.fillRect(a + 0.04, y + 0.04, b - a - 0.08, Math.min(1.2, yl - y) - 0.08); } });
  const items = [], add = (k, fn) => items.push({ k, fn });
  if (bg > 0.01) { const zt = lerp(V.zf, V.dw.z, bg); add(V.gl.x0 / 2 + (V.y0 + V.gl.y1) / 2 - 3, () => { ibox(V.gl.x0, V.y0, V.zf, 0, V.gl.y1, zt, [140, 132, 150], { lw });                       // the gallery
    if (bg > 0.98) dgPY(V.gl.y1, () => { for (const x of [-5.3, -3.6]) dgArch(x - 0.6, x + 0.6, V.zf, 2.4, 'rgba(14,12,22,0.4)', rgbk([180, 172, 194], 0.7), 0.08); ctx.fillStyle = rgbk([170, 162, 184], 0.8); ctx.fillRect(V.gl.x0, zt - 0.25, -V.gl.x0, 0.25); }); }); }
  for (let k = 1; k < V.fl.n; k++) { const e = clamp(bs * V.fl.n - (k - 1)); if (e <= 0.01) continue; const y0 = V.gl.y1 + (k - 1) * V.fl.run, y1 = y0 + V.fl.run, z1 = V.dw.z - k * (V.dw.z - V.zf) / V.fl.n;      // the grand flight
    add(V.fl.x0 / 2 + y0 + 0.3, () => ibox(V.fl.x0, y0, V.zf, 0, y1, lerp(V.zf, z1, eout(e)), [150, 142, 158], { lw })); }
  const dg0 = clamp(sv('dgDig0', 0)), H = V.heaps.map((h, i) => ({ x: h[0], y: h[1], r: h[2] * (0.55 + 0.45 * eout(clamp(gold * 1.7 - i * 0.1))) * (i === 0 ? 1 + 0.15 * dg0 : 1), h: h[3] * eout(clamp(gold * 1.7 - i * 0.1)) * (i === 0 ? 1 - 0.72 * dg0 : 1), i }));
  for (const hp of H) add(hp.x + hp.y + hp.r * 0.2, () => { const T = dgHeap(hp.x, hp.y, V.zf, hp.r, hp.h, 5300 + hp.i * 31, t, fire);
    if (hp.i === 0 && T) { const top = clamp(sv('dgVTop', 0)); if (top > 0.01) { const e = eOutBack(top, 1.5); for (let i = 0; i < 9; i++) { const q = [T[0] + (hash(i, 5401) - 0.5) * IS * 1.0, T[1] + IS * 0.12 * hash(i, 5402) - IS * 0.05]; ctx.beginPath(); ctx.ellipse(q[0], q[1] - IS * 0.3 * (1 - e), IS * 0.14 * e, IS * 0.07 * e, 0, 0, 2 * PI); ctx.fillStyle = '#ffe680'; ctx.fill(); ctx.strokeStyle = 'rgba(110,64,8,0.85)'; ctx.lineWidth = Math.max(0.4, IS * 0.014); ctx.stroke(); } }
      if (gold > 0.85) dgCrown([T[0] + IS * 0.5, T[1] + IS * 0.32], IS * 0.32 * eOutBack(clamp((gold - 0.85) / 0.15), 1.6)); } });
  if (gold > 0.15) { const e = eOutBack(clamp((gold - 0.15) / 0.3), 1.4); add(-15.8 - 7.7, () => dgChest(-15.8, -7.7, V.zf, e, 5501, true)); add(-12.4 - 4.3, () => dgChest(-12.4, -4.3, V.zf, e, 5511, true)); add(-6.6 - 1.2, () => dgChest(-6.6, -1.2, V.zf, e, 5521, false));
    add(-11.5 - 2.6 + 1, () => { const p = ip(-11.5, -2.6, V.zf); dgGoblet(p, IS * 0.5 * e); dgGoblet([p[0] + IS * 0.9, p[1] + IS * 0.25], IS * 0.42 * e); });
    add(0, () => { for (let i = 0; i < 18; i++) { const x = V.x0 + 1 + (-V.x0 - 3.5) * hash(i, 5531), y = V.y0 + 0.8 + (-V.y0 - 1.2) * hash(i, 5532), p = ip(x, y, V.zf); dgGemP(p, IS * (0.1 + 0.06 * hash(i, 5533)) * e, ['#e0404e', '#3aa0ff', '#3ad07a', '#c070ff'][i % 4]); } }); }
  for (const [x, y, z, sd] of [[-16.0, -0.9, V.zf, 1], [-16.0, -8.1, V.zf, 2], [-7.1, -8.2, V.zf, 3], [-5.9, -8.4, V.dw.z, 4]]) add(x + y + (z > V.zf ? -1 : 0), () => dgBrazier(x, y, t, 5600 + sd, z, kT, [clipS], 1.0));
  for (const y of [-7.6, -0.9]) add(V.x0 + y + 1, () => dgTorch([V.x0 + 0.02, y, V.zf + 3.6], 'x', t, 5610 + Math.round(y), kT, [clipS]));
  if (fire > 0.01) { dgLight(ip(-9, -4.5, V.zf + 3), IS * 15, [255, 196, 120], 0.38 * kT * (0.4 + 0.6 * gold), [clipS]); for (const hp of H) if (hp.h > 0.1) dgLight(ip(hp.x, hp.y, V.zf + hp.h * 0.7), IS * (2.5 + hp.r * 2.2), [255, 210, 110], 0.42 * fire * clamp(hp.h), [clipS]); }
  else { dgLight(ip(-4.7, -8.3, -76.5), IS * 12, [255, 180, 110], 0.85 * clamp(dig * 2), [clipS]); if (bld > 0) dgLight(ip(-8, -4.5, V.zf + 2), IS * 14, [255, 190, 130], 0.5 * bld, [clipS]); }
  const c1 = clamp(sv('dgCoin1', 0)); if (c1 > 0.01 && H[0].h > 0.1) add(H[0].x + H[0].y + 3, () => { const q = ip(H[0].x, H[0].y, V.zf + H[0].h + 0.05), e = eOutBack(c1, 2), r = IS * 0.2 * e; ctx.beginPath(); ctx.ellipse(q[0], q[1] - IS * 0.5 * (1 - e), r, r * 0.55, 0, 0, 2 * PI); ctx.fillStyle = '#ffe680'; ctx.fill(); ctx.strokeStyle = 'rgba(110,64,8,0.9)'; ctx.lineWidth = Math.max(0.5, IS * 0.02); ctx.stroke();
    dgEmit(() => { const g = clamp(1 - Math.abs(c1 - 0.5) * 2) + 0.25; glow16(q, IS * 1.3, '255,236,160', 0.55 * g); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,255,230,${0.9 * g})`; ctx.lineWidth = Math.max(0.8, IS * 0.03); const rr = IS * 0.7 * g; ctx.beginPath(); ctx.moveTo(q[0] - rr, q[1]); ctx.lineTo(q[0] + rr, q[1]); ctx.moveTo(q[0], q[1] - rr); ctx.lineTo(q[0], q[1] + rr); ctx.stroke(); ctx.restore(); }); });
  if (typeof dgActors === 'function') for (const a of dgActors('vault', t)) items.push(a);
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
  if (dig < 0.999 || (bld > 0 && bld < 0.999)) { const yc = bld > 0 ? lerp(V.zf, V.zc, bw) : V.zf + 4; for (let i = 0; i < 40; i++) { const u = (t * 0.6 + hash(i, 5701)) % 1, q = ip(V.x0 * hash(i, 5702), V.y0 * hash(i, 5703), V.zf + 1 + 8 * hash(i, 5704) + 1.5 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.06 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(180,170,170,${0.35 * (1 - u)})`; ctx.fill(); } }
  ctx.restore();
  if (fire > 0.01 && sv('dgEngr', 0) > 0.01) dgEmitC(clipS, () => { const e = clamp(sv('dgEngr', 0)), p = ip(V.x0, -4.0, -77.2); glow16(p, IS * 4.5, '255,200,90', 0.35 * e); dgPX(V.x0, () => { ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.6 * e; dgCarve('22,990', -4.0, -77.2, 1.8, true, 0, t); }); });
  ipath(clipS); ctx.strokeStyle = 'rgba(8,10,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
function dgDeep(t) { dgPassage(t); dgVaultRoom(t); }
// ---------------------------------------------------------------- on the surface: the carts at the cave, far heroes, dawn
function dgWheel(c, ax, r, col) { const N = 18, P = []; for (let i = 0; i < N; i++) { const a = i / N * 2 * PI; P.push(ip(c[0] + ax[0] * Math.cos(a) * r, c[1] + ax[1] * Math.cos(a) * r, c[2] + Math.sin(a) * r)); } ipath(P); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = 'rgba(20,12,6,0.9)'; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.stroke();
  const h = ip(c[0], c[1], c[2]); for (let i = 0; i < 4; i++) { const a = i / 4 * PI; line([ip(c[0] + ax[0] * Math.cos(a) * r, c[1] + ax[1] * Math.cos(a) * r, c[2] + Math.sin(a) * r), ip(c[0] - ax[0] * Math.cos(a) * r, c[1] - ax[1] * Math.cos(a) * r, c[2] - Math.sin(a) * r)], 'rgba(40,24,10,0.9)', Math.max(0.5, IS * 0.03)); } ctx.beginPath(); ctx.arc(h[0], h[1], Math.max(1, IS * 0.07), 0, 7); ctx.fillStyle = '#3a2a1a'; ctx.fill(); }
function dgCart(x, y, yaw, gold, t, sd) {                                                    // a cart full of gold (yaw: direction of the shaft)
  const a = [Math.cos(yaw), Math.sin(yaw)], b = [-a[1], a[0]], L = 1.15, W = 0.7, zc = 0.95, hz = 0.32;
  const side = (a[0] + a[1]) * 0 + (b[0] + b[1]) > 0 ? 1 : -1, wr = 0.5;
  for (const s of [-1, 1]) if (s !== side) for (const u of [-0.62, 0.62]) dgWheel([x + a[0] * u * L + b[0] * s * (W + 0.06), y + a[1] * u * L + b[1] * s * (W + 0.06), wr], a, wr, '#6a4a2c');
  obox([x, y, zc], [a[0] * L, a[1] * L, 0], [b[0] * W, b[1] * W, 0], [0, 0, hz], [126, 84, 44], { lw: Math.max(0.4, IS * 0.02) });
  const sh0 = ip(x + a[0] * L, y + a[1] * L, zc - 0.1), sh1 = ip(x + a[0] * (L + 1.3), y + a[1] * (L + 1.3), 0.25); line([sh0, sh1], 'rgba(30,18,8,0.9)', Math.max(1, IS * 0.09)); line([sh0, sh1], '#7a5232', Math.max(0.6, IS * 0.05));
  if (gold > 0.01) { const p = dgHeap(x, y, zc + hz, 0.95, 0.75 * gold, sd, t, 1); }
  for (const u of [-0.62, 0.62]) dgWheel([x + a[0] * u * L + b[0] * side * (W + 0.06), y + a[1] * u * L + b[1] * side * (W + 0.06), wr], a, wr, '#7a5632');
}
const DGCARTS = [[-3.4, 5.4, 0.35], [-6.3, 3.4, 0.9], [-0.9, 8.3, 0.2]];
function dgTopX(t) {
  const out = [], n = clamp(sv('dgCarts', 0)); if (n > 0.01) DGCARTS.forEach(([sx, d, yaw], i) => { const p = dgCaveW(sx, d), g = clamp(sv('dgCartGold', 1) * 3 - i); out.push({ k: p[0] + p[1] + 0.8, fn: () => dgCart(p[0], p[1], yaw, g, t, 5800 + i * 17) }); });
  if (ST.hordeU != null) { const u = sv('hordeU', 0); ['archer', 'knight', 'mage', 'archer', 'knight', 'archer', 'mage', 'archer'].forEach((kind, i) => { const q = dgPathAt(Math.max(0, u - i * 1.7 - (i % 2) * 0.4)), P = [q.P[0] + (i % 2 ? 0.7 : -0.6), q.P[1], 0]; if (u - i * 1.7 < 0) return;
    out.push({ k: P[0] + P[1], fn: () => dgHero(kind, P, { t, f: q.f, run: 1, ph: (u - i * 1.7) * 4.6 + i, a: 1 }) }); }); }
  return out;
}
function dgDawnSky(t) { const d = clamp(sv('dgDawn', 0)); if (d <= 0.01) return; const g = ctx.createLinearGradient(0, 0, 0, vh); g.addColorStop(0, `rgba(60,70,150,${0.35 * d})`); g.addColorStop(0.32, `rgba(255,150,130,${0.5 * d})`); g.addColorStop(0.48, `rgba(255,196,140,${0.6 * d})`); g.addColorStop(1, `rgba(255,170,120,${0.2 * d})`); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh); }
// ---------------------------------------------------------------- the thief
function dgThief(P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, run = clamp(o.run || 0), sneak = clamp(o.sneak || 0), ph = o.ph ?? t * 9, k = o.k || 1, fear = clamp(o.fear || 0), a = clamp(o.a ?? 1), coin = clamp(o.coin || 0), look = clamp(o.look || 0); if (a <= 0.01) return null;
  dgShadow(P, 0.4 * k, 0.4 * a);
  const hop = Math.abs(Math.sin(ph)) * (0.06 * run + 0.025 * sneak), sw = Math.sin(ph) * (0.24 * run + 0.13 * sneak), crouch = 0.17 * sneak + 0.05 * run, lean = 0.2 * run + 0.16 * sneak - 0.08 * fear, shake = fear * 0.012 * Math.sin(t * 50);
  let hand = null;
  const p = dgIn(P, f, k, () => {
    ctx.globalAlpha = a; ctx.translate(shake, -hop + crouch);
    for (const [x, s] of [[-0.09, -1], [0.09, 1]]) { const fx = x + s * sw, lift = Math.max(0, s * Math.cos(ph)) * (0.1 * run + 0.06 * sneak), kx = (x + fx) / 2 + 0.09 * sneak + 0.04 * run; dgLimb(x, -0.62 + crouch * 0.4, kx, -0.34 - lift * 0.6, 0.13, '#272533'); dgLimb(kx, -0.34 - lift * 0.6, fx, -0.08 - lift, 0.12, '#272533'); ctx.beginPath(); ctx.ellipse(fx + 0.05, -0.05 - lift, 0.12, 0.055, 0, 0, 2 * PI); dgBlobF('#17141c'); }
    ctx.translate(0, 0); ctx.rotate(lean);
    const cw = 0.05 * Math.sin(t * 4.2) + 0.12 * run * Math.sin(ph * 0.5); ctx.beginPath(); ctx.moveTo(-0.14, -1.3); ctx.quadraticCurveTo(-0.62 - 0.4 * run, -0.98 + cw, -0.52 - 0.5 * run, -0.24 + cw * 1.5); ctx.lineTo(-0.3, -0.3); ctx.lineTo(-0.12, -0.46); ctx.closePath(); dgBlobF('#29263a');         // cloak
    ctx.beginPath(); ctx.moveTo(-0.45 - 0.4 * run, -0.5 + cw); ctx.lineTo(-0.52 - 0.5 * run, -0.24 + cw * 1.5); ctx.strokeStyle = '#4a4660'; ctx.lineWidth = 0.035; ctx.stroke();
    dgLimb(-0.14, -1.12, -0.26 - 0.12 * run + 0.06 * sneak, lerp(-0.78, -0.95, sneak), 0.1, '#302d3e');                                                    // far arm
    ctx.beginPath(); ctx.roundRect(-0.21, -1.24, 0.42, 0.66, 0.12); dgBlobF('#393650'); ctx.fillStyle = '#4e2a22'; ctx.fillRect(-0.21, -0.8, 0.42, 0.06); ctx.beginPath(); ctx.roundRect(0.07, -0.79, 0.15, 0.17, 0.05); dgBlobF('#7a5232', 0.02);
    ctx.beginPath(); ctx.moveTo(-0.18, -1.2); ctx.lineTo(0.17, -0.86); ctx.strokeStyle = '#4e2a22'; ctx.lineWidth = 0.04; ctx.stroke();
    ctx.save(); ctx.translate(0.03, -1.46); ctx.rotate(-0.25 * look + 0.06 * Math.sin(t * 1.3));                                                        // the hood: no face, two eyes
    ctx.beginPath(); ctx.moveTo(-0.28, 0.24); ctx.bezierCurveTo(-0.38, -0.12, -0.3, -0.42, -0.62 - 0.12 * run, -0.5 + 0.03 * Math.sin(t * 3)); ctx.bezierCurveTo(-0.12, -0.52, 0.32, -0.36, 0.3, 0.02); ctx.bezierCurveTo(0.28, 0.2, 0.12, 0.27, -0.28, 0.24); ctx.closePath(); dgBlobF('#2d2a3e');
    ctx.beginPath(); ctx.ellipse(0.08, -0.02, 0.17, 0.16, 0.1, 0, 2 * PI); ctx.fillStyle = '#0a0910'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(-0.08, 0.06); ctx.quadraticCurveTo(0.1, 0.14, 0.26, 0.04); ctx.lineTo(0.24, 0.16); ctx.quadraticCurveTo(0.08, 0.24, -0.08, 0.17); ctx.closePath(); dgBlobF('#6e2a36', 0.02);
    for (const ex of [0.02, 0.15]) { ctx.beginPath(); ctx.ellipse(ex + 0.02 * look, -0.04, 0.03 * (1 + 0.5 * fear), 0.022 * (1 + 0.8 * fear), 0, 0, 2 * PI); ctx.fillStyle = '#f6e8a8'; ctx.fill(); }
    ctx.restore();
    const hx = lerp(0.3, 0.24, sneak) + 0.12 * run, hy = lerp(-0.86, -1.02, sneak) - 0.1 * coin; dgLimb(0.14, -1.12, hx, hy, 0.1, '#393650'); ctx.beginPath(); ctx.arc(hx, hy, 0.055, 0, 7); dgBlobF('#c8a080', 0.02); hand = [hx, hy];
    if (coin > 0.3) { ctx.beginPath(); ctx.arc(hx + 0.05, hy - 0.06, 0.065, 0, 7); dgBlobF('#f6c63e', 0.02); }
  });
  const s = IS * k; if (a > 0.3) dgEmitC(o.clip, () => { for (const ex of [0.05, 0.18]) glow16([p[0] + ex * s * f, p[1] - (1.5 + hop - crouch) * s], s * 0.18, '255,240,170', 0.5 * a); });
  return { p, hand: hand ? [p[0] + hand[0] * s * f, p[1] + hand[1] * s] : null };
}
function dgCloak(P, coin, t, clip) {                                                         // what is left of him: his cloak on the stones, and the coin
  const p = ip(P[0], P[1], P[2]), s = IS; ctx.save(); ctx.translate(p[0], p[1]);
  ctx.beginPath(); ctx.moveTo(-0.75 * s, 0.05 * s); ctx.bezierCurveTo(-0.7 * s, -0.25 * s, -0.2 * s, -0.36 * s, 0.25 * s, -0.3 * s); ctx.bezierCurveTo(0.6 * s, -0.26 * s, 0.85 * s, -0.08 * s, 0.7 * s, 0.12 * s); ctx.bezierCurveTo(0.4 * s, 0.3 * s, -0.4 * s, 0.32 * s, -0.75 * s, 0.05 * s); ctx.closePath();
  ctx.fillStyle = '#2b2838'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.6, s * 0.03); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(0.25 * s, -0.3 * s); ctx.quadraticCurveTo(0.62 * s, -0.55 * s, 0.85 * s, -0.42 * s); ctx.quadraticCurveTo(0.7 * s, -0.25 * s, 0.55 * s, -0.2 * s); ctx.closePath(); ctx.fillStyle = '#2f2c40'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-0.5 * s, 0.0); ctx.quadraticCurveTo(0, -0.12 * s, 0.4 * s, -0.02 * s); ctx.strokeStyle = 'rgba(90,86,110,0.7)'; ctx.lineWidth = Math.max(0.5, s * 0.025); ctx.stroke();
  ctx.restore();
  if (coin > 0.01) { const q = [p[0] + 0.95 * s, p[1] + 0.1 * s]; ctx.beginPath(); ctx.ellipse(q[0], q[1], s * 0.13 * coin, s * 0.07 * coin, 0, 0, 2 * PI); ctx.fillStyle = '#f6c63e'; ctx.fill(); ctx.strokeStyle = 'rgba(110,64,8,0.9)'; ctx.lineWidth = Math.max(0.4, s * 0.015); ctx.stroke(); dgEmitC(clip, () => glow16(q, s * 0.7, '255,226,140', 0.45 * coin * (0.75 + 0.25 * Math.sin(t * 5)))); }
}
function dgPoof(P, u, clip) {                                                                // the patrol jumps on him: a cloud of dust and bones
  if (u <= 0.001 || u >= 0.999) return; const p = ip(P[0], P[1], P[2] + 0.8), s = IS;
  for (let i = 0; i < 12; i++) { const a = hash(i, 5901) * 2 * PI, d = (0.2 + 0.8 * hash(i, 5902)) * u * 1.4 * s, q = [p[0] + Math.cos(a) * d, p[1] + Math.sin(a) * d * 0.6 - u * 0.4 * s], r = s * (0.35 + 0.35 * hash(i, 5903)) * (0.6 + u); ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 7); ctx.fillStyle = `rgba(${150 + 40 * hash(i, 5904) | 0},${146 + 30 * hash(i, 5904) | 0},${160},${0.85 * (1 - u)})`; ctx.fill(); }
  for (let i = 0; i < 6; i++) { const a = hash(i, 5911) * 2 * PI, d = u * (0.8 + 0.6 * hash(i, 5912)) * s, q = [p[0] + Math.cos(a) * d, p[1] + Math.sin(a) * d * 0.5 - Math.sin(u * PI) * s * 0.6], L = s * 0.18, an = t_ => a + u * 9; ctx.beginPath(); ctx.moveTo(q[0] - Math.cos(an()) * L, q[1] - Math.sin(an()) * L); ctx.lineTo(q[0] + Math.cos(an()) * L, q[1] + Math.sin(an()) * L); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1.2, s * 0.08); ctx.stroke(); ctx.strokeStyle = '#ebe6d6'; ctx.lineWidth = Math.max(0.7, s * 0.045); ctx.stroke(); }
  for (let i = 0; i < 5; i++) { const q = [p[0] + (hash(i, 5921) - 0.5) * s * 1.6 * u, p[1] - s * (0.3 + 0.8 * hash(i, 5922)) * u]; ctx.font = `400 ${Math.max(8, s * 0.5) | 0}px Anton`; ctx.textAlign = 'center'; ctx.fillStyle = `rgba(255,255,255,${0.9 * (1 - u)})`; ctx.fillText(['!', '#', '*', '!', '@'][i], q[0], q[1]); }
}
// ---------------------------------------------------------------- everybody new: the carriers, the patrol, the thief
let DGCP = null;                                                                             // the carriers' way: from the carts, through the cave, down the coil, across the Heart room, behind the Heart, down the stairs, to the gold
function dgCPBuild() {
  const G = DGHP || dgPathBuild(), R = DGK.rm, V = DGV, c0 = dgCaveW(-3.0, 4.4); const P = [[c0[0], c0[1], 0]].concat(G.P.slice(G.n0 - 1, G.P.length - 1));
  P.push([-5.6, -0.75, R.lz], [-0.5, -0.75, R.zf], [-0.6, -5.0, R.zf], [-2.2, -6.2, R.zf], [-2.2, -7.2, R.zf], [-1.5, V.p1.yEnd + 0.1, V.p1.zEnd], [-1.5, V.p1.yLand + 0.7, V.p1.zEnd], [-3.6, V.p1.yLand + 0.7, V.p1.zEnd], [-5.0, -12.2, -74.0],
    [(V.dw.x0 + V.dw.x1) / 2, V.y0 - 0.5, V.dw.z], [(V.dw.x0 + V.dw.x1) / 2, V.y0 + 0.7, V.dw.z], [-1.1, V.gl.y1 - 0.4, V.dw.z], [-1.1, V.gl.y1 + 0.2, V.dw.z - 0.5], [-1.1, -1.7, V.zf], [-3.0, -1.0, V.zf], [-6.6, -3.0, V.zf]);
  const L = [0]; for (let i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1], 0.6 * (P[i][2] - P[i - 1][2])));
  return (DGCP = { P, L, len: L[L.length - 1] });
}
function dgCPAt(u) { const G = DGCP || dgCPBuild(), P = G.P, L = G.L; u = Math.max(0, Math.min(G.len, u)); let i = 0; while (i < P.length - 2 && L[i + 1] < u) i++; const a = P[i], b = P[i + 1], v = clamp((u - L[i]) / Math.max(1e-6, L[i + 1] - L[i]));
  return { P: [lerp(a[0], b[0], v), lerp(a[1], b[1], v), lerp(a[2], b[2], v)], f: (b[0] - a[0]) - (b[1] - a[1]) >= 0 ? 1 : -1 }; }
function dgVisIn(P, zone) { const z = dgZoneOf(P); if (z !== zone) return 0; return zone === 'tun' ? dgSpVis(P) : 1; }
function dgActorsX(zone, t, clipS, lclip) {
  const out = [];
  if (ST.cu != null) { const cu = sv('cu', 0), N = Math.round(sv('cN', 5)), gap = sv('cGap', 1.9), G = DGCP || dgCPBuild();                                   // the carriers
    for (let i = 0; i < N; i++) { const u = cu - i * gap; if (u < 0) continue; const q = dgCPAt(u), vis = dgVisIn(q.P, zone); if (vis < 0.3) continue; const carry = u < G.len - 0.4 ? 1 : 0;
      out.push({ k: q.P[0] + q.P[1] + (zone === 'vault' ? 0.6 : 0), fn: () => dgSkeleton(q.P, { t, f: q.f, rise: 1, walk: u < G.len - 0.05 ? 1 : 0, ph: u * 4.2 + i, carry, nosword: 1, sd: i * 2.3 + 1, clip: clipS }) }); } }
  if (ST.pu != null) { const pu = sv('pu', 0), N = Math.round(sv('pN', 2)), gap = sv('pGap', 1.5), dir = sv('pdir', -1), adv = sv('padv', 0);                 // the patrol, on the heroes' way
    const shat = clamp(sv('pshat', 0)), rais = clamp(sv('praise', 0)), ash = Math.round(sv('pash', -1)), eye = sv('peye', 0), PO = ST.pOff || null;
    for (let i = 0; i < N; i++) { const u = pu - dir * i * gap, q0 = dgPathAt(u), q = PO && PO[i] ? { P: [q0.P[0] + PO[i][0], q0.P[1] + PO[i][1], q0.P[2]], f: q0.f } : q0, vis = dgVisIn(q.P, zone); if (vis < 0.3) continue;
      const si = clamp(shat * 1.5 - i * sv('pStag', 0.12)), ri = i === ash ? 0 : clamp(rais * 1.5 - i * sv('pRStag', 0.16)), down = clamp(si * 4) * (1 - ri), r0 = i === N - 1 ? sv('prise', 1) : 1, rise = Math.min(r0, 1 - down), pile = si > 0 ? 1 - ri : 0;
      if (pile > 0.01) out.push({ k: q.P[0] + q.P[1] - 0.3, fn: () => dgBonePile(q.P, pile * (i === ash ? 1 - clamp(sv('ashA', 0)) : 1), 4600 + i * 11) });
      if (si > 0.01 && si < 0.6) out.push({ k: q.P[0] + q.P[1] + 0.4, fn: () => dgPoof(q.P, si / 0.6, clipS) });
      const gear = clamp(sv('pgear', 1) * 1.6 - i * sv('pgStag', 0.1)), armI = clamp(sv('parm', 0)) * gear, swI = sv('pswk', 0) > 0 && gear > 0.5 ? (sv('pswk', 0) > 2.5 ? (i % 2 ? 2 : 1) : Math.round(sv('pswk', 0))) : 0, wd = Math.round(sv('pwI', -1)) === i ? sv('pward', 0) : 0;
      out.push({ k: q.P[0] + q.P[1], fn: () => dgSkeleton(q.P, { t, f: ST.pf != null ? sv('pf', 1) : dir > 0 ? q.f : -q.f, rise, walk: sv('pwalk', 1) * (1 - down), ph: u * 4.6 + i * 1.3, adv, flare: sv('pflare', 0), sd: i * 3.1 + 7, eye: si > 0 && ri > 0 ? 1 : eye, arm: armI, swk: swI, ward: wd, rune: clamp(0.5 + sv('arGlow', 0) * 0.5 + wd), clip: clipS }) }); } }
  if (ST.tu != null || ST.tx != null) { const q = ST.tu != null ? dgPathAt(sv('tu', 0)) : { P: [ST.tx, sv('ty', 0), sv('tz', 0)], f: 1 }, vis = dgVisIn(q.P, zone);                // the thief
    if (vis >= 0.3 && sv('ta', 1) > 0.01) { const dir = sv('tdir', 1), f = ST.tf != null ? sv('tf', 1) : (dir > 0 ? q.f : -q.f);
      out.push({ k: q.P[0] + q.P[1] + 0.05, fn: () => dgThief(q.P, { t, f, run: sv('trun', 0), sneak: sv('tsneak', 0), ph: sv('tu', t * 1.4) * 4.4, fear: sv('tfear', 0), coin: sv('tcoin', 0), look: sv('tlook', 0), a: sv('ta', 1), clip: clipS }) }); }
    if (sv('tpoof', 0) > 0.001 && vis >= 0.3) out.push({ k: q.P[0] + q.P[1] + 0.4, fn: () => dgPoof(q.P, sv('tpoof', 0), clipS) }); }
  if (ST.tcl != null && sv('tclv', 1) > 0.5) { const P = ST.tcl, vis = dgVisIn(P, zone); if (vis >= 0.3) out.push({ k: P[0] + P[1] - 0.2, fn: () => dgCloak(P, sv('tclc', 0), t, clipS) }); }
  return out;
}
function dgPropsX(t, clipS) {                                                                 // in the Heart room: rubble at the foot of the new door
  const out = [], p = clamp(sv('dgDoor', 0)); if (p <= 0.05) return out; const D = DGV.dr, zr = DGK.rm.zf, y = DGK.rm.y0;
  out.push({ k: (D.x0 + D.x1) / 2 + y + 0.2, fn: () => { for (let i = 0; i < 14; i++) { const x = lerp(D.x0 - 0.4, D.x1 + 0.4, hash(i, 6001)), yy = y + 0.15 + 0.9 * hash(i, 6002), r = 0.08 + 0.14 * hash(i, 6003), q = ip(x, yy, zr); ctx.beginPath(); ctx.ellipse(q[0], q[1] - r * IS * 0.4, r * IS, r * IS * 0.7, hash(i, 6004) * 2, 0, 2 * PI); ctx.fillStyle = rgbk([128, 120, 140], 0.75 + 0.3 * hash(i, 6005)); ctx.fill(); ctx.strokeStyle = 'rgba(12,10,20,0.6)'; ctx.lineWidth = Math.max(0.3, IS * 0.012); ctx.stroke(); } } });
  return out;
}
// ---------------------------------------------------------------- cut-in: the coin in Zero's hand (the hidden clue of Day 2: coin no. 1)
function renderCoinCU(t) {
  const W = vw, Hh = vh, c = [W / 2 + cam.x, Hh * 0.47 + cam.y], s = 170 * cam.z;
  const g = ctx.createRadialGradient(c[0], c[1], 20, c[0], c[1], Hh * 0.75); g.addColorStop(0, '#3a2a1c'); g.addColorStop(0.5, '#161018'); g.addColorStop(1, '#06050a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, Hh);
  glow16(c, s * 2.4, '255,190,90', 0.35);
  ctx.save(); ctx.translate(c[0], c[1]); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.ellipse(-s * 0.15, s * 0.95, s * 1.3, s * 0.75, -0.25, 0, 2 * PI); ctx.fillStyle = '#82bc52'; ctx.fill(); ctx.strokeStyle = '#0c0e10'; ctx.lineWidth = s * 0.05; ctx.stroke();      // his palm
  ctx.fillStyle = 'rgba(40,80,30,0.3)'; ctx.beginPath(); ctx.ellipse(s * 0.2, s * 1.2, s * 0.9, s * 0.4, -0.2, 0, 2 * PI); ctx.fill();
  const tl = 0.04 * Math.sin(t * 3); ctx.rotate(tl);
  ctx.beginPath(); ctx.arc(0, 0, s, 0, 7); const cg = ctx.createRadialGradient(-s * 0.35, -s * 0.4, s * 0.1, 0, 0, s); cg.addColorStop(0, '#fff6b8'); cg.addColorStop(0.5, '#f6c63e'); cg.addColorStop(1, '#b07818'); ctx.fillStyle = cg; ctx.fill(); ctx.strokeStyle = '#4a2c06'; ctx.lineWidth = s * 0.05; ctx.stroke();
  ctx.beginPath(); ctx.arc(0, 0, s * 0.84, 0, 7); ctx.strokeStyle = 'rgba(120,72,10,0.8)'; ctx.lineWidth = s * 0.03; ctx.stroke();
  for (let i = 0; i < 36; i++) { const a = i / 36 * 2 * PI; ctx.beginPath(); ctx.arc(Math.cos(a) * s * 0.92, Math.sin(a) * s * 0.92, s * 0.022, 0, 7); ctx.fillStyle = 'rgba(120,72,10,0.8)'; ctx.fill(); }
  ctx.font = `400 ${s * 1.15 | 0}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = 'rgba(110,64,8,0.85)'; ctx.fillText('1', -s * 0.05, s * 0.08); ctx.fillStyle = '#ffe680'; ctx.fillText('1', -s * 0.1, s * 0.03);
  ctx.restore();
  for (const [dx, dy, a0] of [[-0.95, 0.55, 0.3], [-1.12, 0.1, 0.1], [0.98, 0.42, -0.2]]) { ctx.save(); ctx.translate(c[0] + dx * s, c[1] + dy * s); ctx.rotate(a0); ctx.beginPath(); ctx.roundRect(-s * 0.16, -s * 0.12, s * 0.42, s * 0.3, s * 0.14); ctx.fillStyle = '#82bc52'; ctx.fill(); ctx.strokeStyle = '#0c0e10'; ctx.lineWidth = s * 0.045; ctx.stroke(); ctx.restore(); }      // fingertips
  const sh = (t * 0.8) % 1; ctx.save(); ctx.beginPath(); ctx.arc(c[0], c[1], s, 0, 7); ctx.clip(); ctx.globalCompositeOperation = 'lighter'; const x = c[0] - s * 1.6 + s * 3.2 * sh; ctx.beginPath(); ctx.moveTo(x - s * 0.2, c[1] + s); ctx.lineTo(x + s * 0.1, c[1] + s); ctx.lineTo(x + s * 0.5, c[1] - s); ctx.lineTo(x + s * 0.2, c[1] - s); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,230,0.35)'; ctx.fill(); ctx.restore();
}
