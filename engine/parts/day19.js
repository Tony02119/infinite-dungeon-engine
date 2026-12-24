// =================================================================== Day 19 additions (17 Nov 2026)
// THE MERCHANT GUILD (top comment, @shlo_k09, "18th day saying"): a guild hall on the market square, convoys of supplies, golden scales, the chests of the town.
// The gold is spent: the Great Wall is rebuilt in pale cut stone with iron gates and fire on every tower; every house inside the Great Wall becomes
// stone and tiles with a smoking chimney; the founder's cabin becomes a stone house with a little tower. At closing time the one with no shadow buys a map.
// ST keys: built19 · guild19 (0..1 the hall) · gold19 (0..1 chests fill) · wall19 (0..1 sweep of the new wall, from the main gate) · town19 (0..1 sweep of the houses, from the centre out)
//          founder19 (0..1) · coinrain19 (0..1 coins falling on the square) · map19 (0..1 the map on the counter)
// Units: merchant (hero 1 master · 2 second · 3 cashier, k, face, hand) · coin (a falling coin)
let D19 = null;
const TILE19 = [0.78, 0.36, 0.22], WSTONE19 = [0.84, 0.80, 0.70];
function day19Data() {
  if (!D19) return;
  const d18 = C3.day18_count || 0;
  for (const h of H3) if (d18 && h.n - 5000 >= d18) { h.day = 19; h.k19 = h.n - 5000 - d18; }
}
function town19ify(c) { const L = 0.30 * c[0] + 0.59 * c[1] + 0.11 * c[2], v = Math.min(0.94, 0.30 + L * 1.05); return [v * 1.0, v * 0.95, v * 0.84]; }      // warm cut stone
function tile19ify(c) { const L = 0.30 * c[0] + 0.59 * c[1] + 0.11 * c[2], v = 0.35 + L * 0.9; return [Math.min(1, v * 1.05), v * 0.50, v * 0.32]; }        // terracotta tiles
function wall19ify(c) { const L = 0.30 * c[0] + 0.59 * c[1] + 0.11 * c[2], v = Math.min(0.96, 0.30 + L * 1.15); return [v * 1.0, v * 0.97, v * 0.90]; }    // pale limestone
let ROOFF19 = null;
function asTown19(fn) { const a = CSSF, b = ROOFF19; CSSF = town19ify; ROOFF19 = tile19ify; try { fn(); } finally { CSSF = a; ROOFF19 = b; } }
function asWall19(fn) { const a = CSSF; CSSF = wall19ify; try { fn(); } finally { CSSF = a; } }
function townG19(o) { const s = sv('town19', 0); if (s <= 0) return 0; if (s >= 1) return 1; return clamp((s * 1.2 - Math.hypot(o.x, o.y) / 2340) / 0.2); }
function wall2G19(a) { const s = sv('wall219', 0); if (s <= 0) return 0; if (s >= 1) return 1; return clamp((s * 1.1 - Math.abs(normA(a - PI)) / PI) / 0.1); }
function as2W19(a, fn) { const g = D19 ? wall2G19(a) : 0; return g >= 0.5 ? asWall19(fn) : asStone(fn); }
function wallG19(a) { const s = sv('wall19', 0); if (s <= 0) return 0; if (s >= 1) return 1; return clamp((s * 1.1 - Math.abs(normA(a - C3.wall.main)) / PI) / 0.1); }
function chimney19(o, t) {                                                               // smoke from the chimney of a stone house
  if (sc < 0.45) return; const k = o.sc, p = P(o.x + 17.5 * k, o.y - 14.5 * k, 39 * k);
  for (let j = 0; j < 4; j++) { const u = (t * 0.45 + j / 4 + hash(o.n, 19)) % 1; ell(p[0] + Math.sin(t + j + o.n) * 2 + u * 8, p[1] - u * 26, 2 + 6 * u, 1.6 + 4.6 * u); fs(`rgba(220,214,206,${0.5 * (1 - u)})`); }
}
function simple19(h, sun) {                                                             // far away: a stone block with a terracotta roof
  const k = h.sc, x = h.x, y = h.y, HW = 30 * k, HH = 24 * k, Hr = 33 * k, roof = TILE19;
  if (sun[2] > 0.01) { const L = sun[2] * 26 * k; rrect(x - HW + sun[0] * L, y - HH + sun[1] * L, 2 * HW, 2 * HH, 1.5); fs('rgba(0,0,0,0.32)'); }
  const lit = sun[2] > 0.01 ? 0.5 - 0.5 * sun[1] : 0.5;
  const a = P(x - HW, y - HH, 17 * k), b = P(x + HW, y - HH, 17 * k), m0 = P(x - HW, y, Hr), m1 = P(x + HW, y, Hr), d0 = P(x - HW, y + HH, 17 * k), d1 = P(x + HW, y + HH, 17 * k), g0 = P(x - HW, y + HH, 0), g1 = P(x + HW, y + HH, 0);
  poly([d0, d1, g1, g0]); fs(css([0.80, 0.75, 0.64]));
  const dk = roof.map(v => v * 0.55); poly([a, b, m1, m0]); fs(css(mix(dk, roof, 0.3 + 0.6 * lit))); poly([m0, m1, d1, d0]); fs(css(mix(dk, roof, 0.3 + 0.6 * (1 - lit)))); line([m0, m1], css(roof.map(v => v * 0.5)), 0.8);
}
function house19(o, sun, t, drawOld, detail) {                                           // called for every house inside the Great Wall
  const g = townG19(o); if (g <= 0) return drawOld();
  const drawNew = () => { if (detail) asTown19(drawOld); else simple19(o, sun); };
  if (g >= 1) { drawNew(); chimney19(o, t); return; }
  const b = P(o.x, o.y + 24 * o.sc, 0), tp = P(o.x, o.y, 44 * o.sc);
  wipe(g, b[0] - 34 * o.sc, b[0] + 34 * o.sc, b[1], tp[1], drawOld, drawNew, o.n % 997);
}
function wallFire19(a, t) {                                                              // a brazier on top of a tower of the Great Wall
  const g = wallG19(a); if (g < 1) return; const R = WALLR(), x = Math.cos(a) * R, y = Math.sin(a) * R, H = C3.wall.tower_h + 26, b = P(x, y, H), f = 0.8 + 0.2 * Math.sin(t * 9 + a * 5);
  ell(b[0], b[1], 5, 2.2); fs('#3a3430', '#18140f', 0.6);
  for (let k = 0; k < 4; k++) { const u = (t * 1.6 + k / 4 + a) % 1; ell(b[0] + Math.sin(t * 7 + k + a) * 1.6, b[1] - 2 - u * 12, 3.6 * (1 - u * 0.6), 5 * (1 - u * 0.5)); fs(`rgba(255,${190 - 120 * u | 0},${60 - 40 * u | 0},${0.95 * (1 - u)})`); }
  glow16([b[0], b[1] - 5], 22, '255,170,70', 0.5 * f); addLight(x, y, H + 6, 70, [1, 0.62, 0.3], 0.9 * f);
}
function wallBanner19(a, t) {                                                            // a long green-and-gold banner hanging on the outer face
  const g = wallG19(a); if (g < 1) return; const R = WALLR() + 12, x = Math.cos(a) * R, y = Math.sin(a) * R, H = C3.wall.h + 4, w = Math.sin(t * 2 + a * 3) * 1.2;
  const p0 = P(x, y, H), p1 = P(x, y, H - 26); poly([[p0[0] - 4, p0[1]], [p0[0] + 4, p0[1]], [p1[0] + 4 + w, p1[1]], [p1[0] + w, p1[1] + 5], [p1[0] - 4 + w, p1[1]]]); fs('#1f5e3a', '#0d2a18', 0.6);
  ell(p0[0] + w * 0.4, (p0[1] + p1[1]) / 2, 2.4, 2.4); fs('#e8c050');
}
// ---------------------------------------------------------------- the guild hall
function draws19(box, draw) {
  if (!D19) return; const G = D19.guild;
  if (sv('guild19', 0) > 0 && inBox(G.x, G.y, box, 200)) { draw.push([G.y - 26, 45, 'hall']); draw.push([G.y + 18, 45, 'counter']); draw.push([G.y - 4, 45, 'stock']); }
  if (sv('wall19', 0) > 0) { const W = C3.wall; for (let k = 0; k < W.towers.length; k++) { const a = W.towers[k]; if (inBox(Math.cos(a) * WALLR(), Math.sin(a) * WALLR(), box, 80)) draw.push([Math.sin(a) * WALLR() + 30, 45, { fire: a }]); }
    for (let k = 0; k < 48; k++) { const a = k / 48 * 2 * PI + 0.04; if (Math.sin(a) > -0.1 && inBox(Math.cos(a) * WALLR(), Math.sin(a) * WALLR(), box, 60)) draw.push([Math.sin(a) * WALLR() + 14, 45, { banner: a }]); } }
  if (sv('coinrain19', 0) > 0 && inBox(G.x, G.y, box, 300)) draw.push([G.y + 200, 45, 'coins']);
}
function drawPart19(o, t) {
  const G = D19.guild, g = sv('guild19', 1);
  if (o.fire != null) return wallFire19(o.fire, t);
  if (o.banner != null) return wallBanner19(o.banner, t);
  if (o === 'hall') return hall19(G, g, t);
  if (o === 'counter') return counter19(G, g, t);
  if (o === 'stock') return stock19(G, g, t);
  if (o === 'coins') { const r = sv('coinrain19', 0); for (let k = 0; k < 70; k++) { const u = (t * 0.9 + hash(k, 1901)) % 1, x = G.x - 120 + 240 * hash(k, 1902), y = G.y - 40 + 90 * hash(k, 1903), p = P(x, y, (1 - u) * 160), sp = Math.abs(Math.cos(t * 9 + k)); if (u > r) continue;
      ell(p[0], p[1], 2.6 * sp + 0.6, 2.6); fs('#f5c842', '#8a6410', 0.5); if (k % 4 === 0) glow16(p, 7, '255,220,120', 0.5); } }
}
function hall19(G, g, t) {                                                               // a two-storey hall: stone ground floor, timber upper floor, green-and-gold awnings, a golden coin sign
  const e = clamp(g * 1.3), x = G.x, y = G.y - 30, W = 62, Dp = 22, H1 = 22 * e, H2 = 44 * e, Hr = 62 * e, L = (dx, dy, h) => P(x + dx, y + dy, h);
  if (e <= 0.01) return;
  ell(x + 10, y + 6, W + 20, 14); fs('rgba(0,0,0,0.3)');
  poly([L(-W, Dp, 0), L(W, Dp, 0), L(W, Dp, H1), L(-W, Dp, H1)]); fs('#b9ad98', '#5a5040', 1);
  for (let z = 4; z < H1; z += 4.4) line([L(-W, Dp, z), L(W, Dp, z)], 'rgba(90,80,64,0.5)', 0.5);
  for (const dx of [-44, -16, 16, 44]) { const a0 = L(dx - 8, Dp, 0), a1 = L(dx + 8, Dp, 16 * e); ctx.beginPath(); ctx.moveTo(a0[0], a0[1]); ctx.lineTo(a0[0], a1[1] + 6); ctx.quadraticCurveTo(a0[0] + 8, a1[1] - 2, a0[0] + 16, a1[1] + 6); ctx.lineTo(a0[0] + 16, a0[1]); ctx.closePath(); fs('#2a1c10', '#6a5030', 0.8);
    glow16([a0[0] + 8, a1[1] + 12], 14, '255,190,100', 0.35); }
  poly([L(-W, Dp, H1), L(W, Dp, H1), L(W, Dp, H2), L(-W, Dp, H2)]); fs('#e6d8b8', '#5a4028', 1);
  for (const dx of [-W, -W / 2, 0, W / 2, W]) line([L(dx, Dp, H1), L(dx, Dp, H2)], '#5a3c20', 2.4);
  for (let k = 0; k < 4; k++) { const dx = -W + W / 4 + k * W / 2; line([L(dx - W / 4, Dp, H1), L(dx + W / 4, Dp, H2)], '#5a3c20', 1.6); line([L(dx + W / 4, Dp, H1), L(dx - W / 4, Dp, H2)], '#5a3c20', 1.6); }
  line([L(-W, Dp, H1), L(W, Dp, H1)], '#5a3c20', 2.4);
  for (const dx of [-36, 0, 36]) { const p = L(dx, Dp, H1 + 10 * e); poly([[p[0] - 6, p[1] + 3], [p[0] + 6, p[1] + 3], [p[0] + 6, p[1] - 6], [p[0] - 6, p[1] - 6]]); fs(NIGHT ? 'rgba(255,196,110,0.95)' : '#2c2a30', '#4a3020', 1); }
  poly([L(-W - 6, Dp + 6, H2 - 2), L(W + 6, Dp + 6, H2 - 2), L(W + 2, -Dp - 6, Hr), L(-W - 2, -Dp - 6, Hr)]); fs('#9a4228', '#4a1c10', 1);
  for (let k = 1; k < 8; k++) { const u = k / 8; line([[lerp(L(-W - 6, Dp + 6, H2 - 2)[0], L(-W - 2, -Dp - 6, Hr)[0], u), lerp(L(-W - 6, Dp + 6, H2 - 2)[1], L(-W - 2, -Dp - 6, Hr)[1], u)], [lerp(L(W + 6, Dp + 6, H2 - 2)[0], L(W + 2, -Dp - 6, Hr)[0], u), lerp(L(W + 6, Dp + 6, H2 - 2)[1], L(W + 2, -Dp - 6, Hr)[1], u)]], 'rgba(70,24,12,0.6)', 0.8); }
  for (let k = 0; k < 9; k++) { const dx = -W + 8 + k * (2 * W - 16) / 8, a0 = L(dx - 7, Dp + 2, H1 + 1), a1 = L(dx + 7, Dp + 2, H1 + 1), b0 = L(dx - 7, Dp + 14, H1 - 7), b1 = L(dx + 7, Dp + 14, H1 - 7);   // striped awning
    poly([a0, a1, b1, b0]); fs(k % 2 ? '#e8c050' : '#1f5e3a', 'rgba(20,20,10,0.6)', 0.5); }
  if (e > 0.85) { const s0 = L(0, Dp + 4, H2 + 4), r = 11; ell(s0[0], s0[1] - r, r, r); fs('#f2c94a', '#7a5a10', 2); ell(s0[0], s0[1] - r, r * 0.66, r * 0.66); fs(null, '#a07a20', 1.2);
    ctx.save(); ctx.font = 'bold 11px sans-serif'; ctx.fillStyle = '#5a3c08'; ctx.textAlign = 'center'; ctx.fillText('G', s0[0], s0[1] - r + 4); ctx.restore(); glow16([s0[0], s0[1] - r], 30, '255,215,110', 0.35); }
  if (g < 1) dustAt(...L(0, Dp, 0), 70, g, 1904);
}
function counter19(G, g, t) {                                                            // the long counter, the golden scales, a ledger, a little chest
  if (g < 0.6) return; const x = G.x, y = G.y + 6, a = clamp((g - 0.6) / 0.3), L = (dx, dy, h) => P(x + dx, y + dy, h);
  ctx.save(); ctx.globalAlpha = a;
  poly([L(-40, 6, 0), L(40, 6, 0), L(40, 6, 11), L(-40, 6, 11)]); fs('#6a4426', '#2a1a0c', 0.8);
  for (let k = -36; k <= 36; k += 9) line([L(k, 6, 1), L(k, 6, 10)], 'rgba(40,24,10,0.6)', 0.6);
  poly([L(-42, -4, 11), L(42, -4, 11), L(42, 8, 11), L(-42, 8, 11)]); fs('#8a5c34', '#2a1a0c', 0.8);
  { const b = L(-18, 1, 11), tp = L(-18, 1, 30), sw = Math.sin(t * 1.6) * 1.6; line([b, tp], '#c89a30', 1.6); line([[tp[0] - 12, tp[1] + sw], [tp[0] + 12, tp[1] - sw]], '#e2b440', 1.6);   // golden scales
    for (const sd of [-1, 1]) { const q = [tp[0] + sd * 12, tp[1] - sd * sw]; line([q, [q[0] - 4, q[1] + 8]], '#c89a30', 0.5); line([q, [q[0] + 4, q[1] + 8]], '#c89a30', 0.5); ell(q[0], q[1] + 8, 5, 1.8); fs('#e8bc48', '#7a5a10', 0.6); }
    if (sv('gold19', 0) > 0.2) for (let k = 0; k < 3; k++) { ell(tp[0] - 12 + k * 1.6, tp[1] + 6.4 - k * 0.8 + sw, 1.6, 0.8); fs('#f5d050'); } }
  { const p = L(8, 1, 11); poly([[p[0] - 8, p[1]], [p[0] + 8, p[1]], [p[0] + 9, p[1] - 4], [p[0] - 9, p[1] - 4]]); fs('#efe2c0', '#5a4020', 0.6); line([[p[0], p[1]], [p[0], p[1] - 4]], '#5a4020', 0.6);
    for (let k = 0; k < 3; k++) { line([[p[0] - 7, p[1] - 1 - k], [p[0] - 2, p[1] - 1 - k]], 'rgba(60,40,20,0.6)', 0.3); line([[p[0] + 2, p[1] - 1 - k], [p[0] + 7, p[1] - 1 - k]], 'rgba(60,40,20,0.6)', 0.3); } }
  { const c = L(28, 1, 11), op = sv('gold19', 0); poly([[c[0] - 7, c[1]], [c[0] + 7, c[1]], [c[0] + 7, c[1] - 7], [c[0] - 7, c[1] - 7]]); fs('#5a3418', '#2a1408', 0.6); line([[c[0] - 7, c[1] - 3.5], [c[0] + 7, c[1] - 3.5]], '#c89a30', 0.8);
    if (op > 0) { ell(c[0], c[1] - 7, 6.4, 2.4 * op); fs('#f5c842'); glow16([c[0], c[1] - 8], 16, '255,215,110', 0.5 * op); } }
  const mp = sv('map19', 0); if (mp > 0) { const p = L(-2, 2, 11.5); ctx.save(); ctx.globalAlpha = a * mp; poly([[p[0] - 9, p[1] + 3], [p[0] + 9, p[1] + 2], [p[0] + 8, p[1] - 6], [p[0] - 8, p[1] - 5]]); fs('#e6d4a8', '#5a4020', 0.6);
    ell(p[0] - 1, p[1] - 1.5, 5, 2.2); fs('#1c1426'); ell(p[0] + 3.4, p[1] - 2.6, 0.9, 0.9); fs('#b070ff'); ctx.restore();
    const cn = L(10, 3, 11.4); ell(cn[0], cn[1], 2.4, 1.2); fs('#1a1422', '#7a50c0', 0.6); glow16(cn, 6, '170,90,255', 0.5 * mp); }
  ctx.restore();
}
function stock19(G, g, t) {                                                              // crates, barrels, sacks and racks of potions, scrolls and weapons, both sides of the hall
  if (g < 0.5) return; const a = clamp((g - 0.5) / 0.4); ctx.save(); ctx.globalAlpha = a;
  const crate = (x, y, h, c) => { const b0 = P(x - 6, y + 5, 0), b1 = P(x + 6, y + 5, 0), t0 = P(x - 6, y + 5, h), t1 = P(x + 6, y + 5, h), u0 = P(x - 6, y - 5, h), u1 = P(x + 6, y - 5, h);
    poly([b0, b1, t1, t0]); fs(c || '#9a6a3a', '#3a2410', 0.6); line([b0, t1], 'rgba(58,36,16,0.6)', 0.6); line([b1, t0], 'rgba(58,36,16,0.6)', 0.6); poly([t0, t1, u1, u0]); fs('#b88a52', '#3a2410', 0.6); };
  const barrel = (x, y) => { const b = P(x, y, 0), tp = P(x, y, 12); poly([[b[0] - 5, b[1]], [b[0] + 5, b[1]], [tp[0] + 5, tp[1]], [tp[0] - 5, tp[1]]]); fs('#7a4a24', '#2a1608', 0.6); for (const f of [0.25, 0.75]) line([[b[0] - 5.4, lerp(b[1], tp[1], f)], [b[0] + 5.4, lerp(b[1], tp[1], f)]], '#3a3a40', 0.9); ell(tp[0], tp[1], 5, 2); fs('#9a6a3a', '#2a1608', 0.5); };
  const rack = (x, y, kind) => { const L = (dx, h) => P(x + dx, y, h); poly([L(-10, 0), L(10, 0), L(10, 20), L(-10, 20)]); fs('#4a2e18', '#1a0e06', 0.6); for (const h of [6, 13]) line([L(-10, h), L(10, h)], '#7a5030', 1.2);
    for (let k = 0; k < 6; k++) { const dx = -8 + (k % 3) * 8, h = k < 3 ? 7 : 14, p = L(dx, h); if (kind === 'potion') { ell(p[0], p[1] - 2, 1.8, 2.2); fs(['#d03050', '#30a0e0', '#60d060'][k % 3]); glow16([p[0], p[1] - 2], 4, '255,255,255', 0.25); }
      else if (kind === 'scroll') { ell(p[0], p[1] - 1.6, 3, 1.4); fs('#efe2c0', '#7a6040', 0.4); } else { line([[p[0], p[1]], [p[0], p[1] - 9]], '#c9ccd6', 1); line([[p[0] - 2, p[1] - 2], [p[0] + 2, p[1] - 2]], '#8a6a3a', 0.8); } } };
  const x = G.x, y = G.y;
  crate(x - 76, y - 6, 10); crate(x - 70, y + 8, 10); crate(x - 73, y + 1, 20, '#a87a44'); barrel(x - 90, y + 14); barrel(x - 84, y + 22);
  crate(x + 76, y - 6, 10); barrel(x + 88, y + 12); crate(x + 72, y + 12, 10, '#8a5a2a');
  rack(x - 54, y - 2, 'potion'); rack(x + 54, y - 2, 'scroll'); rack(x + 34, y - 4, 'weapon');
  ctx.restore();
}
function founder19(o, sun, t, drawOld) {                                                 // the founder's cabin, better: pale stone, tiles, a round tower with a green-and-gold banner, lanterns
  const g = sv('founder19', 0); if (g <= 0) return drawOld();
  const drawNew = () => {
    asTown19(drawOld);
    const tx = -40, ty = -14, R = 11, H = 64, b = P(tx, ty, 0), tp = P(tx, ty, H);
    ell(b[0] + 6, b[1] + 3, R + 4, 5); fs('rgba(0,0,0,0.3)');
    poly([[b[0] - R, b[1]], [b[0] + R, b[1]], [tp[0] + R, tp[1]], [tp[0] - R, tp[1]]]); fs('#d8ccb4', '#5a5040', 1);
    for (let z = 6; z < H; z += 6) { const p = P(tx, ty, z); ctx.beginPath(); ctx.ellipse(p[0], p[1], R, R * 0.4, 0, 0, PI); ctx.strokeStyle = 'rgba(90,80,64,0.45)'; ctx.lineWidth = 0.6; ctx.stroke(); }
    const w0 = P(tx + 4, ty + R, H * 0.55); poly([[w0[0] - 2.4, w0[1]], [w0[0] + 2.4, w0[1]], [w0[0] + 2.4, w0[1] - 7], [w0[0] - 2.4, w0[1] - 7]]); fs(NIGHT ? 'rgba(255,196,110,0.95)' : '#2c2a30');
    ell(tp[0], tp[1], R, R * 0.42); fs('#c8bca4', '#5a5040', 1); for (let k = 0; k < 6; k++) { const a = k / 6 * PI; const q = [tp[0] + Math.cos(a) * R, tp[1] + Math.sin(a) * R * 0.42]; poly([[q[0] - 2.2, q[1]], [q[0] + 2.2, q[1]], [q[0] + 2.2, q[1] - 5], [q[0] - 2.2, q[1] - 5]]); fs('#d8ccb4', '#5a5040', 0.6); }
    const cp = P(tx, ty, H + 2), ct = P(tx, ty, H + 22); poly([[cp[0] - R - 2, cp[1]], [cp[0] + R + 2, cp[1]], ct]); fs('#9a4228', '#4a1c10', 1);
    const f0 = P(tx, ty, H + 22), f1 = P(tx, ty, H + 40), wv = Math.sin(t * 2.6) * 2; line([f0, f1], '#3a2a1a', 1.2); poly([f1, [f1[0] + 16, f1[1] + 3 + wv], [f1[0], f1[1] + 8]]); fs('#1f5e3a', '#0d2a18', 0.6); ell(f1[0] + 5, f1[1] + 4 + wv * 0.4, 1.6, 1.6); fs('#e8c050');
    for (const [lx, ly] of [[-24, 30], [24, 30]]) { const q = P(lx, ly, 0), q1 = P(lx, ly, 18); line([q, q1], '#2a2420', 1.4); ell(q1[0], q1[1] + 3, 2.6, 3.2); fs('rgba(255,200,110,0.95)', '#2a2420', 0.6); glow16([q1[0], q1[1] + 3], 18, '255,190,100', 0.45); addLight(lx, ly, 18, 60, [1, 0.75, 0.4], 0.8); }
    chimney19(o, t);
  };
  if (g >= 1) return drawNew();
  const b0 = P(0, 34, 0), b1 = P(0, -28, 90); wipe(g, -56, 56, b0[1], b1[1], drawOld, drawNew, 1905);
}
// ---------------------------------------------------------------- units
function merchant19(x, y, t, i, e) {                                                     // 1 the guild master (green coat, fur collar, gold chain, a ledger) · 2 his second (blue coat, a purse) · 3 the boy at the register (apron, a cap)
  const K = e.k || 1.4, f = face16(e), hero = e.hero || 1, mv = e.moving ? 1 : 0, s = mv ? Math.sin(t * 8 + i) : 0, Q = F16(x, y, K, f, e.z || 0), hand = clamp(e.hand || 0);
  const COAT = hero === 1 ? [0.14, 0.40, 0.26] : hero === 2 ? [0.18, 0.30, 0.58] : [0.62, 0.36, 0.20], SK = hero === 3 ? '#f0cfae' : hero === 2 ? '#c9946a' : '#e2b48c', HAIR = hero === 1 ? '#2a1a10' : hero === 2 ? '#141010' : '#8a5a20', small = hero === 3 ? 0.84 : 1;
  ell(x, y + 0.6, 4.6 * K, 1.9 * K); fs('rgba(0,0,0,0.4)');
  const top = 8 * small, sh = Q(0, top), hd = Q(0.4, top + 2.8);
  for (const sd of [1, -1]) { const a = Q(sd * 1.1, 3.6 * small), b = Q(sd * 1.1 + s * sd * 1.6, 0); line([a, b], '#2a2026', 1.4 * K); ell(b[0] + f * 0.7 * K, b[1], 1.2 * K, 0.6 * K); fs('#3a2414'); }
  poly([Q(-2.8, 0.8), Q(2.8, 0.8), [sh[0] + 2.2 * K, sh[1]], [sh[0] - 2.2 * K, sh[1]]]); fs(css(COAT), css(COAT.map(v => v * 0.45)), 0.5 * K);
  line([[sh[0] + f * 0.2 * K, sh[1] + 0.6 * K], Q(0.2, 1)], css(COAT.map(v => v * 0.55)), 0.4 * K);
  for (let k = 0; k < 4; k++) { const p = Q(0.6 * f, top - 1.4 - k * 1.5); ell(p[0], p[1], 0.35 * K, 0.35 * K); fs('#e8c050'); }
  line([Q(-2.4, 4 * small), Q(2.4, 4 * small)], '#3a2414', 0.8 * K);
  if (hero === 3) { poly([Q(-1.8, 6.8), Q(1.8, 6.8), Q(2, 1.2), Q(-2, 1.2)]); fs('#ece2c8', '#7a6a50', 0.3 * K); }
  if (hero === 1) { ctx.beginPath(); ctx.ellipse(sh[0], sh[1] + 0.4 * K, 2.8 * K, 1.3 * K, 0, 0, 2 * PI); fs('#d8c8a8', '#7a6a50', 0.3 * K); for (let k = 0; k < 7; k++) { const u = k / 6; line([[sh[0] - 2.4 * K + u * 4.8 * K, sh[1] + 0.8 * K], [sh[0] - 2.4 * K + u * 4.8 * K, sh[1] + 1.6 * K]], '#c0b090', 0.3 * K); }
    const c0 = [sh[0] - 1.4 * K, sh[1] + 1.4 * K], c1 = [sh[0] + 1.4 * K, sh[1] + 1.4 * K], cm = [sh[0], sh[1] + 3.2 * K]; ctx.beginPath(); ctx.moveTo(...c0); ctx.quadraticCurveTo(cm[0], cm[1] + 0.6 * K, ...c1); ctx.strokeStyle = '#f2c94a'; ctx.lineWidth = 0.5 * K; ctx.stroke(); ell(cm[0], cm[1] + 0.4 * K, 0.8 * K, 0.8 * K); fs('#f2c94a', '#8a6410', 0.2 * K); }
  const hn = Q(2.6 + 1.6 * hand, top - 3.4 + 2.6 * hand); line([[sh[0] + f * 2 * K, sh[1] + 0.5 * K], hn], css(COAT.map(v => v * 0.85)), 1.2 * K); ell(hn[0], hn[1], 0.6 * K, 0.6 * K); fs(SK);
  line([[sh[0] - f * 2 * K, sh[1] + 0.5 * K], Q(-2.4, top - 4)], css(COAT.map(v => v * 0.75)), 1.2 * K);
  if (hero === 1) { const p = Q(-2.6, top - 4.6); poly([[p[0] - 1.6 * K, p[1]], [p[0] + 1.6 * K, p[1]], [p[0] + 1.6 * K, p[1] - 2.6 * K], [p[0] - 1.6 * K, p[1] - 2.6 * K]]); fs('#6a2a1a', '#2a1008', 0.3 * K); line([[p[0], p[1]], [p[0], p[1] - 2.6 * K]], '#e8c050', 0.3 * K); }
  if (hero === 2) { const p = Q(-2.6, top - 5); ell(p[0], p[1], 1.3 * K, 1.5 * K); fs('#8a5a2a', '#3a2010', 0.3 * K); ell(p[0], p[1] - 1.2 * K, 0.7 * K, 0.4 * K); fs('#e8c050'); }
  if (hand > 0.5) { ell(hn[0] + f * 0.8 * K, hn[1] - 0.4 * K, 0.8 * K, 0.8 * K); fs('#f5c842', '#8a6410', 0.2 * K); glow16(hn, 4 * K, '255,215,110', 0.4); }
  ell(hd[0], hd[1], 2.1 * K, 2.3 * K); fs(SK, 'rgba(80,50,30,0.7)', 0.3 * K);
  ctx.beginPath(); ctx.ellipse(hd[0] - f * 0.3 * K, hd[1] - 0.6 * K, 2.3 * K, 2 * K, 0, PI, 2 * PI); ctx.closePath(); fs(HAIR);
  ell(hd[0] + f * 1.1 * K, hd[1] + 0.1 * K, 0.3 * K, 0.34 * K); fs('#1c1410');
  if (hero === 1) { line([[hd[0] + f * 0.4 * K, hd[1] + 1.2 * K], [hd[0] + f * 1.6 * K, hd[1] + 1.1 * K]], HAIR, 0.5 * K); ell(hd[0], hd[1] - 1.8 * K, 2.8 * K, 0.8 * K); fs('#1c3a28', '#0c1a10', 0.3 * K); ell(hd[0], hd[1] - 2.4 * K, 1.8 * K, 1.1 * K); fs('#245a3a'); line([[hd[0] - f * 1 * K, hd[1] - 2.6 * K], [hd[0] - f * 2.8 * K, hd[1] - 4.4 * K]], '#e8c050', 0.4 * K); }
  if (hero === 3) { ctx.beginPath(); ctx.ellipse(hd[0], hd[1] - 1.2 * K, 2.3 * K, 1.3 * K, 0, PI, 2 * PI); ctx.closePath(); fs('#3a5a8a'); line([[hd[0], hd[1] - 1.2 * K], [hd[0] + f * 3 * K, hd[1] - 1 * K]], '#2a4a7a', 0.7 * K); }
  return true;
}
function unit19(kind, x, y, t, i, extra) {
  extra = extra || {}; i = Math.abs(Math.round(i));
  if (kind === 'merchant') return merchant19(x, y, t, i, extra);
  return false;
}
