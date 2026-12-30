// =================================================================== INFINITE DUNGEON · Day 4 (25 Nov 2026): the necromancer (vote of @axev03, Instagram) and the arrow wall (vote of @moto.k$awx, TikTok)
// A crypt dug under coil 3, at the corner (open on the two cut faces like the pit), with a stairwell in the floor of coil 3; the necromancer, in the thief's cloak,
// green fire in his hand: broken skeletons get back up. In coil 2, at the corner: one loose stone, and behind it a wall full of arrow holes.
// The night: a knight, an archer and a priest. The priest's light shatters the patrol, the necromancer raises it again (all but one: burnt to ash);
// the archer steps on the loose stone; the knight goes on alone to the door of the Heart room.
// ST keys · dgCrypt 0..1 (0..0.5 dug, 0.5..0.85 walls, 0.85..1 furnished) · dgCryptA (light of the crypt) · cryHole 0..1 (the stairwell in coil 3)
//   arrow wall: dgArrow 0..1 (built) · dgPlate 0..1 (the stone sinks) · qVolley 0..1 (the arrows fly; Day 23: qVP [x, y, z] = one target for the whole volley) · arrGhost 0..1 (blueprint of the volley)
//   necromancer: nu (metres on the heroes' way) or nx ny nz · nf · nA · nWalk · nCast 0..1 (raises his hand) · nFire 0..1 · nStaff
//   heroes of night 4: qu (the knight, metres on the heroes' way), qGap, qku/qau/qpu (own positions), qdir, qrun, qkA/qaA/qpA, qkf/qaf/qpf, qkAtk/qaAtk/qpAtk (fighting)
//     qaDown/qpDown 0..1 (they fall) · qLight 0..1 (the priest's light) · qkArrows 0..1 (arrows in the knight's shield) · qFear
//   patrol (dungeon_vault.js): pshat 0..1 (they fall apart) · praise 0..1 (they get back up) · pash (index of the one burnt to ash, -1 none) · peye 0..1 (red to green eyes)
//   ash: ashP [x, y, z] · ashA · ashBurn 0..1 · Zero: zurn 0..1 (carries the ashes in an urn)
const DGC = { j: 3, x0: -4.0, y0: -4.0, zb: -35.3, th: 0.45, hd: 45, hs: 0.017, hr0: -2.9, hr1: -1.95 };
function dgCFloor(x, y) { const H = DGK.sp, d = Math.atan2(y + H.a, x + H.a) * 180 / PI; return dgSpZ(dgSpS(DGC.j, d)); }
function dgCTop(x, y) { return dgCFloor(x, y) - DGC.th; }
function dgCZb() { const p = clamp(sv('dgCrypt', 0)), dg = eOut3(clamp(p / 0.5)); return lerp(dgCTop(-2, -2) + 0.1, DGC.zb, dg); }
function dgCryptPolys() {
  if (clamp(sv('dgCrypt', 0)) <= 0.001) return []; const C = DGC, zb = dgCZb(), n = 8, A = [], B = [];
  for (let i = 0; i <= n; i++) { const x = lerp(C.x0, 0, i / n); A.push([x, 0, dgCTop(x, 0)]); }
  for (let i = n; i >= 0; i--) { const x = lerp(C.x0, 0, i / n); A.push([x, 0, Math.min(dgCTop(x, 0) - 0.02, zb)]); }
  for (let i = 0; i <= n; i++) { const y = lerp(C.y0, 0, i / n); B.push([0, y, dgCTop(0, y)]); }
  for (let i = n; i >= 0; i--) { const y = lerp(C.y0, 0, i / n); B.push([0, y, Math.min(dgCTop(0, y) - 0.02, zb)]); }
  return [A, B];
}
function dgGreenFlame(p, s, t, seed, k, clip) {                                              // a green flame at screen point p (s = height in px)
  k = k ?? 1; if (k <= 0.02) return; const f1 = Math.sin(t * 11 + seed * 3.1), f2 = Math.sin(t * 17.3 + seed * 1.7), f3 = Math.sin(t * 7.1 + seed);
  for (const [w, h, col, dx] of [[0.42, 1.0, 'rgba(40,190,90,0.95)', 0.10], [0.3, 0.74, 'rgba(130,255,140,0.98)', 0.06], [0.16, 0.44, 'rgba(230,255,226,1)', 0.03]]) {
    const hh = h * s * k * (0.88 + 0.12 * f1), ww = w * s * (0.9 + 0.1 * f2), tx = p[0] + dx * s * f3 * 2 + 0.08 * s * f2, ty = p[1] - hh;
    ctx.beginPath(); ctx.moveTo(p[0] - ww, p[1] - ww * 0.3); ctx.bezierCurveTo(p[0] - ww * 1.25, p[1] - hh * 0.45, tx - ww * 0.2, ty + hh * 0.3, tx, ty); ctx.bezierCurveTo(tx + ww * 0.3, ty + hh * 0.35, p[0] + ww * 1.25, p[1] - hh * 0.4, p[0] + ww, p[1] - ww * 0.3); ctx.quadraticCurveTo(p[0], p[1] + ww * 0.7, p[0] - ww, p[1] - ww * 0.3); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); }
  (clip ? f => dgEmitC(clip, f) : dgEmit)(() => { glow16([p[0], p[1] - s * 0.45], s * 2.6 * k, '80,255,140', 0.5 * k); for (let i = 0; i < 4; i++) { const u = (t * (0.7 + 0.4 * hash(i, seed)) + hash(i, seed + 5)) % 1; ctx.beginPath(); ctx.arc(p[0] + Math.sin(u * 9 + i + seed) * s * 0.35, p[1] - s * (0.8 + 1.9 * u), Math.max(0.5, s * 0.045 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(150,255,${170 - 60 * u | 0},${0.9 * (1 - u) * k})`; ctx.fill(); } });
}
function dgCandle(P, t, sd, k, clip) { const b = ip(P[0], P[1], P[2]), h = ip(P[0], P[1], P[2] + 0.28), w = Math.max(1, IS * 0.07); line([b, h], DGINK, w * 1.6); line([b, h], '#d8d2bc', w); dgGreenFlame([h[0], h[1] - w * 0.3], IS * 0.28, t, sd, k, clip); dgLight([h[0], h[1] - IS * 0.15], IS * 2.6, [110, 255, 150], 0.45 * k, clip); }
// ---------------------------------------------------------------- the crypt
function dgCrypt(t) {
  const p = clamp(sv('dgCrypt', 0)); if (p <= 0.001) return; const C = DGC, polys = dgCryptPolys(), scr = polys.map(dgScreen), zb = dgCZb(), brick = clamp((p - 0.5) / 0.35), fur = clamp((p - 0.85) / 0.15), lit = clamp(sv('dgCryptA', 1));
  if (!scr.some(q => q.some(pt => onScreen(pt, 300)))) return;
  ctx.save(); ctx.beginPath(); for (const q of scr) { q.forEach((pt, i) => i ? ctx.lineTo(pt[0], pt[1]) : ctx.moveTo(pt[0], pt[1])); ctx.closePath(); } ctx.clip();
  ctx.fillStyle = '#06060c'; ctx.fillRect(0, 0, vw, vh);
  const wall = (col, k) => { ctx.fillStyle = rgbk(col, k); ctx.fill(); ctx.strokeStyle = 'rgba(8,8,18,0.7)'; ctx.lineWidth = 0.04; ctx.stroke(); };
  const niches = (w0, w1, z0) => { if (fur <= 0.01) return; ctx.save(); ctx.globalAlpha *= fur; for (let i = 0; i < 3; i++) { const u = lerp(w0 + 0.7, w1 - 0.7, i / 2), v = z0 + 1.45;            // arched niches, a skull in each
      dgArch(u - 0.34, u + 0.34, v, 0.78, '#0d0c16', 'rgba(8,8,18,0.8)', 0.04); ctx.beginPath(); ctx.ellipse(u, v + 0.2, 0.15, 0.17, 0, 0, 2 * PI); ctx.fillStyle = '#d8d2bc'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.025; ctx.stroke();
      ctx.fillStyle = '#16121a'; for (const dx of [-0.06, 0.06]) { ctx.beginPath(); ctx.ellipse(u + dx, v + 0.23, 0.04, 0.05, 0, 0, 2 * PI); ctx.fill(); } } ctx.restore(); };
  dgPX(C.x0, () => { ctx.beginPath(); ctx.moveTo(C.y0, zb); ctx.lineTo(0, zb); for (let i = 0; i <= 8; i++) { const y = lerp(0, C.y0, i / 8); ctx.lineTo(y, dgCTop(C.x0, y) + 0.05); } ctx.closePath(); wall([74, 82, 84], 1); dgPitBricks(C.y0, 0, zb, dgCTop(C.x0, 0), brick); niches(C.y0, 0, zb); });
  dgPY(C.y0, () => { ctx.beginPath(); ctx.moveTo(C.x0, zb); ctx.lineTo(0, zb); for (let i = 0; i <= 8; i++) { const x = lerp(0, C.x0, i / 8); ctx.lineTo(x, dgCTop(x, C.y0) + 0.05); } ctx.closePath(); wall([98, 108, 110], 1); dgPitBricks(C.x0, 0, zb, dgCTop(0, C.y0), brick); niches(C.x0, 0, zb); });
  dgPZ(zb, () => { ctx.beginPath(); ctx.rect(C.x0, C.y0, -C.x0, -C.y0); wall([56, 62, 66], 1);
    if (fur > 0.01) { const g = clamp(sv('nCast', 0)) * 0.6 + 0.4; ctx.save(); ctx.globalAlpha *= fur; ctx.strokeStyle = `rgba(110,255,150,${0.55 * g})`; ctx.lineWidth = 0.05; ctx.beginPath(); ctx.arc(-1.6, -1.6, 1.05, 0, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.arc(-1.6, -1.6, 0.82, 0, 2 * PI); ctx.stroke();     // a circle of runes on the floor
      for (let i = 0; i < 12; i++) { const a0 = i / 12 * 2 * PI, r0 = 0.86, r1 = 1.0, m = 0.06 * (i % 3 + 1); ctx.beginPath(); ctx.moveTo(-1.6 + Math.cos(a0) * r0, -1.6 + Math.sin(a0) * r0); ctx.lineTo(-1.6 + Math.cos(a0 + m) * r1, -1.6 + Math.sin(a0 + m) * r1); ctx.lineTo(-1.6 + Math.cos(a0 + 2 * m) * r0, -1.6 + Math.sin(a0 + 2 * m) * r0); ctx.stroke(); }     // runes
      ctx.beginPath(); ctx.ellipse(-1.6, -1.6, 0.3, 0.34, 0, 0, 2 * PI); ctx.stroke(); ctx.restore(); }
    if (p < 0.5) for (let i = 0; i < 10; i++) { ctx.beginPath(); ctx.arc(C.x0 * hash(i, 8101), C.y0 * hash(i, 8102), 0.12 + 0.12 * hash(i, 8103), 0, 7); ctx.fillStyle = 'rgba(40,36,54,0.8)'; ctx.fill(); } });
  dgLight(ip(-1.8, -1.8, zb + 1.4), IS * 3.4, [130, 150, 150], 0.16, scr);
  const wk = 1 - clamp((p - 0.86) / 0.1); if (wk > 0.01) { const a0 = ip(-3.9, -3.9, zb + 1.0), a1 = ip(-3.6, -3.6, zb + 1.75); line([a0, a1], DGINK, Math.max(1.5, IS * 0.09)); line([a0, a1], '#6a4a30', Math.max(1, IS * 0.055));     // while he digs: a torch in the corner
    dgFlame(a1, IS * 0.55 * wk, t, 181, 1); dgLight([a1[0], a1[1] - IS * 0.2], IS * 5.5, [255, 190, 130], 0.85 * wk, scr); dgLight([a1[0], a1[1] - IS * 0.2], IS * 2.2, [255, 232, 190], 0.4 * wk, scr); }
  const items = [];
  if (fur > 0.01) {
    items.push({ k: -3.0 - 1.7, fn: () => { ctx.save(); ctx.globalAlpha *= fur; dgPrism([[-3.55, -2.6], [-2.45, -2.6], [-2.45, -0.75], [-3.55, -0.75]], zb, zb + 0.85, [118, 122, 128], { top: [140, 146, 150] });        // a stone sarcophagus, its lid pushed aside
      dgPrism([[-3.62, -2.25], [-2.5, -2.25], [-2.5, -0.45], [-3.62, -0.45]], zb + 0.85, zb + 1.0, [132, 138, 142], { top: [158, 164, 168] }); const q = ip(-3.0, -2.45, zb + 0.86), r = IS * 0.18; ctx.beginPath(); ctx.ellipse(q[0], q[1], r * 1.6, r * 0.5, 0, 0, 2 * PI); ctx.fillStyle = '#07060c'; ctx.fill(); ctx.restore(); } });
    for (const [x, y, sd] of [[-3.4, -3.4, 1], [-0.6, -3.5, 2], [-3.5, -0.4, 3], [-1.0, -0.6, 4], [-2.4, -0.7, 5]]) items.push({ k: x + y, fn: () => { ctx.save(); ctx.globalAlpha *= fur; dgCandle([x, y, zb], t, 811 + sd, fur * lit, scr); ctx.restore(); } });
    items.push({ k: -2.2 - 3.6, fn: () => dgBonePile([-2.2, -3.6, zb], fur, 8201) });
  }
  const A = typeof dgActors === 'function' ? dgActors('crypt', t) : []; for (const a of A) items.push(a);
  items.sort((u, v) => u.k - v.k); for (const it of items) it.fn();
  ctx.restore();
  for (const q of scr) line(q, 'rgba(8,10,20,0.85)', Math.max(0.5, IS * 0.032));
}
// ---------------------------------------------------------------- in the tunnel: the stairwell of the crypt (coil 3), the loose stone and the holes (coil 2)
const DGA = { j: 2, deg: 45, hs: 0.016, dr0: -1.2, dr1: -0.2, holes: [[66, 0.75], [66, 1.25], [71, 1.0], [71, 1.5], [76, 0.75], [76, 1.25], [81, 1.0]] };
function dgQuad(j, deg, hs, dr0, dr1, dz) { const sc = dgSpS(j, deg), s0 = sc - hs, s1 = sc + hs; return [dgSpPt(s0, dr0, dz), dgSpPt(s0, dr1, dz), dgSpPt(s1, dr1, dz), dgSpPt(s1, dr0, dz)]; }
function dgHolePt(deg, dz) { const H = DGK.sp, dr = -Math.sqrt(Math.max(0, H.r * H.r - Math.pow(dz - H.f * H.r, 2))) + 0.05; return dgSpPt(dgSpS(DGA.j, deg), dr, dz); }
function dgPlateC() { const Q = dgQuad(DGA.j, DGA.deg, DGA.hs, DGA.dr0, DGA.dr1, 0); return [0, 1, 2].map(i => (Q[0][i] + Q[1][i] + Q[2][i] + Q[3][i]) / 4); }
function dgTunnelX4(t, items, scr) {
  if (ST.sumP != null && sv('sumA', 1) > 0.01) { const S = ST.sumP, dr = clamp(sv('sumDraw', 0)), fi = clamp(sv('sumFire', 0)), a = clamp(sv('sumA', 1)), R = 0.95;            // Zero's summoning circle, drawn in chalk on the floor
    items.push({ k: 1e5, fn: () => { ctx.save(); ctx.globalAlpha *= a; dgPZ(S[2] + 0.015, () => { ctx.lineCap = 'round';
      const col = fi > 0.02 ? `rgba(${lerp(240, 130, fi) | 0},255,${lerp(240, 160, fi) | 0},0.95)` : 'rgba(240,240,232,0.92)';
      if (dr > 0.001) { ctx.strokeStyle = 'rgba(20,18,30,0.5)'; ctx.lineWidth = 0.16; ctx.beginPath(); ctx.arc(S[0], S[1], R, -PI / 2, -PI / 2 + 2 * PI * dr); ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = 0.09; ctx.stroke(); }
      const ru = clamp((dr - 0.55) / 0.45); if (ru > 0.01) { ctx.lineWidth = 0.045; ctx.strokeStyle = col; ctx.beginPath(); ctx.arc(S[0], S[1], R * 0.62, 0, 2 * PI * ru); ctx.stroke();
        for (let i = 0; i < Math.floor(10 * ru); i++) { const an = i / 10 * 2 * PI, r0 = R * 0.68, r1 = R * 0.9; ctx.beginPath(); ctx.moveTo(S[0] + Math.cos(an) * r0, S[1] + Math.sin(an) * r0); ctx.lineTo(S[0] + Math.cos(an + 0.15) * r1, S[1] + Math.sin(an + 0.15) * r1); ctx.lineTo(S[0] + Math.cos(an + 0.3) * r0, S[1] + Math.sin(an + 0.3) * r0); ctx.stroke(); } } });
      ctx.restore(); if (fi > 0.02) { const c = ip(S[0], S[1], S[2]); dgLight([c[0], c[1] - IS * 0.4], IS * 6, [110, 255, 150], 0.9 * fi * a, scr);
        for (let i = 0; i < 10; i++) { const an = i / 10 * 2 * PI + 0.2, q = ip(S[0] + Math.cos(an) * R, S[1] + Math.sin(an) * R, S[2]); dgGreenFlame(q, IS * 0.42 * fi * (0.8 + 0.4 * hash(i, 8901)), t, 8900 + i, a, scr); } } } });
    const sm = clamp(sv('sumSmoke', 0)); if (sm > 0.001 && sm < 0.999) dgEmitC(scr, () => { const c = ip(S[0], S[1], S[2]); for (let i = 0; i < 16; i++) { const an = hash(i, 8911) * 2 * PI, u = clamp(sm * 1.3 - hash(i, 8912) * 0.3), r = IS * (0.3 + 0.6 * u) * (0.7 + 0.5 * hash(i, 8913)), q = [c[0] + Math.cos(an) * IS * 0.9 * u, c[1] - IS * (0.2 + 1.8 * u) * (0.6 + 0.6 * hash(i, 8914)) + Math.sin(an) * IS * 0.25];
      ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 7); ctx.fillStyle = `rgba(${22 + 20 * hash(i, 8915) | 0},${24 + 18 * hash(i, 8915) | 0},${30 + 16 * hash(i, 8915) | 0},${0.85 * Math.sin(PI * Math.min(1, sm * 1.1))})`; ctx.fill(); } }); }
  const ch = clamp(sv('cryHole', 0)); if (ch > 0.01) { const C = DGC, Q = dgQuad(C.j, C.hd, C.hs, C.hr0, C.hr1, 0.012), c = Q.reduce((u, q) => u + q[0] + q[1] + q[2], 0) / 4;
    items.push({ k: c + 0.5, fn: () => { const S = dgScreen(Q); ctx.save(); ctx.globalAlpha *= ch; ipath(S); const g = ctx.createLinearGradient(S[0][0], S[0][1], S[2][0], S[2][1]); g.addColorStop(0, '#020205'); g.addColorStop(1, '#0a1210'); ctx.fillStyle = g; ctx.fill();
      for (let i = 1; i <= 3; i++) { const u = i / 4, a = [lerp(S[0][0], S[3][0], u), lerp(S[0][1], S[3][1], u) + IS * 0.12 * i], b = [lerp(S[1][0], S[2][0], u), lerp(S[1][1], S[2][1], u) + IS * 0.12 * i]; line([a, b], `rgba(90,110,100,${0.6 - 0.12 * i})`, Math.max(0.6, IS * 0.03)); }      // steps going down
      ipath(S); ctx.strokeStyle = 'rgba(14,12,24,0.9)'; ctx.lineWidth = Math.max(0.5, IS * 0.025); ctx.stroke(); ctx.restore();
      const m = ip(c / 3 * 0 + (Q[0][0] + Q[2][0]) / 2, (Q[0][1] + Q[2][1]) / 2, (Q[0][2] + Q[2][2]) / 2); dgEmitC(scr, () => glow16(m, IS * 1.6, '90,255,140', 0.22 * ch * (0.8 + 0.2 * Math.sin(t * 3)))); } }); }
  const ar = clamp(sv('dgArrow', 0)); if (ar <= 0.01) return;
  const pl = clamp(sv('dgPlate', 0)), Q = dgQuad(DGA.j, DGA.deg, DGA.hs, DGA.dr0, DGA.dr1, 0.012 - 0.06 * pl), c = Q.reduce((u, q) => u + q[0] + q[1] + q[2], 0) / 4;
  items.push({ k: c + 0.55, fn: () => { const S = dgScreen(Q); ctx.save(); ctx.globalAlpha *= ar; ipath(S); ctx.fillStyle = rgbk([150, 142, 158], 0.97 - 0.25 * pl); ctx.fill(); ctx.strokeStyle = `rgba(14,12,24,${0.35 + 0.5 * pl})`; ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke(); ctx.restore(); } });
  DGA.holes.forEach(([deg, dz], i) => { const P = dgHolePt(deg, dz); items.push({ k: P[0] + P[1] + P[2] + 0.45, fn: () => { const q = ip(P[0], P[1], P[2]), e = eOutBack(clamp(ar * 1.4 - i * 0.06), 1.6); if (e <= 0.01) return; ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.09 * e, IS * 0.11 * e, 0, 0, 2 * PI); ctx.fillStyle = '#05040a'; ctx.fill(); ctx.strokeStyle = 'rgba(150,140,160,0.5)'; ctx.lineWidth = Math.max(0.4, IS * 0.015); ctx.stroke();
    const v = clamp(sv('qVolley', 0)); if (v <= 0.001 && sv('arrGhost', 0) <= 0.01) { ctx.beginPath(); ctx.moveTo(q[0] - IS * 0.02, q[1]); ctx.lineTo(q[0] + IS * 0.06, q[1] - IS * 0.02); ctx.strokeStyle = 'rgba(200,200,210,0.55)'; ctx.lineWidth = Math.max(0.5, IS * 0.02); ctx.stroke(); } } }); });     // an arrowhead waits in each hole
}
// ---------------------------------------------------------------- the arrows: a volley from the holes towards the targets
function dgArrowSprite(a, b, s, al) { const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, tail = [b[0] - ux * s, b[1] - uy * s];
  ctx.save(); ctx.globalAlpha *= al; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(tail[0], tail[1]); ctx.lineTo(b[0], b[1]); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1.2, s * 0.09); ctx.stroke(); ctx.strokeStyle = '#a07a52'; ctx.lineWidth = Math.max(0.7, s * 0.05); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(b[0] + ux * s * 0.14, b[1] + uy * s * 0.14); ctx.lineTo(b[0] - uy * s * 0.07, b[1] + ux * s * 0.07); ctx.lineTo(b[0] + uy * s * 0.07, b[1] - ux * s * 0.07); ctx.closePath(); ctx.fillStyle = '#c8ccd8'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.4, s * 0.02); ctx.stroke();
  for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(tail[0] + ux * s * 0.18, tail[1] + uy * s * 0.18); ctx.lineTo(tail[0] - uy * s * 0.09 * sg, tail[1] + ux * s * 0.09 * sg); ctx.lineTo(tail[0], tail[1]); ctx.closePath(); ctx.fillStyle = '#e8e0d0'; ctx.fill(); }
  ctx.restore(); }
function dgVolley(v, targets, clip) {
  if (v <= 0.001 || !targets.length) return; const s = IS * 0.75;
  DGA.holes.forEach(([deg, dz], i) => { for (let r = 0; r < 2; r++) { const n = i * 2 + r, pi = clamp((v - n * 0.035) / 0.2); if (pi <= 0 || pi >= 1) continue; const T = targets[n % targets.length], H = dgHolePt(deg, dz), P0 = ip(H[0], H[1], H[2]), P1 = ip(T[0] + (hash(n, 8301) - 0.5) * 0.5, T[1] + (hash(n, 8302) - 0.5) * 0.5, T[2] + (hash(n, 8303) - 0.3) * 0.6), b = [lerp(P0[0], P1[0], pi), lerp(P0[1], P1[1], pi)];
    dgEmitC(clip, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.moveTo(lerp(P0[0], P1[0], Math.max(0, pi - 0.35)), lerp(P0[1], P1[1], Math.max(0, pi - 0.35))); ctx.lineTo(b[0], b[1]); ctx.strokeStyle = 'rgba(255,240,210,0.35)'; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke(); ctx.restore(); });
    dgArrowSprite(P0, b, s, 1); } });
}
function dgVolleyGhost(u, t) {                                                               // a blueprint: the stone, and the arrows' way
  if (u <= 0.01) return; const c = dgPlateC(), C = ip(c[0], c[1], c[2]); ctx.save(); ctx.globalAlpha = clamp(u * 1.5); ctx.setLineDash([IS * 0.12, IS * 0.09]); ctx.strokeStyle = '#a8e2ff'; ctx.lineWidth = Math.max(1, IS * 0.04);
  glow16([C[0], C[1] - IS * 0.6], IS * 3.0, '120,200,255', 0.16 * clamp(u * 1.5)); const e = clamp((u - 0.25) / 0.6);
  for (const [deg, dz] of DGA.holes) { const H = dgHolePt(deg, dz), P0 = ip(H[0], H[1], H[2]), P1 = ip(c[0], c[1], c[2] + 1.0); ctx.beginPath(); ctx.moveTo(P0[0], P0[1]); ctx.lineTo(lerp(P0[0], P1[0], e), lerp(P0[1], P1[1], e)); ctx.stroke(); }
  ctx.setLineDash([]); ctx.beginPath(); ctx.ellipse(C[0], C[1], IS * 0.6, IS * 0.3, 0, 0, 2 * PI); ctx.stroke(); ctx.restore();
}
// ---------------------------------------------------------------- the necromancer: the thief's cloak, a hood, green fire in his hand
function dgNecro(P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, rise = clamp(o.rise ?? 1), k = (o.k || 1) * (0.75 + 0.25 * rise), a = clamp(o.a ?? 1) * clamp(rise * 1.4), cast = clamp(o.cast || 0), walk = clamp(o.walk || 0), ph = o.ph ?? t * 6, fire = clamp(o.fire ?? 1); if (a <= 0.01) return null;
  dgShadow(P, 0.44 * k, 0.4 * a); P = [P[0], P[1], P[2] - 0.9 * (1 - eOut3(rise))];
  const bob = Math.abs(Math.sin(ph)) * 0.035 * walk, sway = 0.025 * Math.sin(t * 1.6), fl = 0.05 * Math.sin(t * 3.1) + 0.06 * walk * Math.sin(ph);
  let hand = null, staffTip = null;
  const p = dgIn(P, f, k, () => {
    ctx.globalAlpha = a; ctx.translate(0, -bob); ctx.rotate(sway + 0.05 * walk);
    if (o.staff !== 0) { dgLimb(-0.33, -0.02, -0.4, -2.0, 0.06, '#6a5a48'); ctx.beginPath(); ctx.moveTo(-0.4, -2.0); ctx.quadraticCurveTo(-0.58, -2.2, -0.44, -2.32); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.09; ctx.stroke(); ctx.strokeStyle = '#6a5a48'; ctx.lineWidth = 0.05; ctx.stroke();      // a crooked staff
      ctx.beginPath(); ctx.ellipse(-0.4, -2.08, 0.13, 0.12, 0, 0, 2 * PI); dgBlobF('#e4dec8', 0.022); ctx.fillStyle = '#121016'; for (const dx of [-0.045, 0.045]) { ctx.beginPath(); ctx.arc(-0.4 + dx, -2.09, 0.03, 0, 7); ctx.fill(); } staffTip = [-0.4, -2.09]; }   // a skull on top
    ctx.beginPath(); ctx.moveTo(-0.2, -1.34); ctx.quadraticCurveTo(-0.62 - 0.12 * walk, -0.8 + fl, -0.66 - 0.18 * walk + fl, -0.06); ctx.lineTo(-0.2, -0.3); ctx.closePath(); dgBlobF('#211e30');          // the cloak, flowing behind
    ctx.beginPath(); ctx.moveTo(-0.25, -1.32); ctx.quadraticCurveTo(-0.36, -0.7, -0.47 - fl * 0.5, -0.04);                                       // the robe: the thief's cloak, a ragged hem
    for (let i = 0; i <= 8; i++) ctx.lineTo(lerp(-0.47 - fl * 0.5, 0.47 + fl * 0.5, i / 8), i % 2 ? -0.13 : -0.01);
    ctx.quadraticCurveTo(0.36, -0.7, 0.25, -1.32); ctx.closePath(); dgBlobF('#29263a');
    ctx.beginPath(); ctx.moveTo(-0.06, -1.26); ctx.lineTo(-0.13, -0.08); ctx.lineTo(0.13, -0.08); ctx.lineTo(0.08, -1.26); ctx.closePath(); ctx.fillStyle = '#17151f'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(-0.4, -0.5); ctx.lineTo(-0.46, -0.06); ctx.moveTo(0.4, -0.5); ctx.lineTo(0.46, -0.06); ctx.strokeStyle = '#4a4660'; ctx.lineWidth = 0.03; ctx.stroke();
    ctx.fillStyle = '#4e2a22'; ctx.beginPath(); ctx.moveTo(-0.3, -0.84); ctx.lineTo(0.3, -0.84); ctx.lineTo(0.31, -0.77); ctx.lineTo(-0.31, -0.77); ctx.closePath(); ctx.fill();                       // the belt, small bones hanging from it
    for (const [x, L] of [[-0.18, 0.22], [-0.08, 0.16], [0.2, 0.2]]) dgLimb(x, -0.78, x + 0.02, -0.78 + L, 0.035, '#e4dec8');
    ctx.beginPath(); ctx.ellipse(0.04, -0.8, 0.07, 0.065, 0, 0, 2 * PI); dgBlobF('#e4dec8', 0.018); ctx.fillStyle = '#121016'; for (const dx of [0.015, 0.065]) { ctx.beginPath(); ctx.arc(dx, -0.81, 0.016, 0, 7); ctx.fill(); }
    if (o.staff !== 0) { dgLimb(-0.2, -1.2, -0.37, -0.95, 0.15, '#29263a'); ctx.beginPath(); ctx.arc(-0.38, -0.93, 0.055, 0, 7); dgBlobF('#c6d0c0', 0.02); }
    const hx = lerp(0.34, 0.44, cast), hy = lerp(-0.84, -1.86, eOut3(cast)); dgLimb(0.2, -1.2, hx, hy, 0.16, '#29263a'); ctx.beginPath(); ctx.arc(hx, hy, 0.06, 0, 7); dgBlobF('#c6d0c0', 0.02); hand = [hx, hy - 0.08];     // his hand, bony and pale
    ctx.beginPath(); ctx.moveTo(-0.29, -1.26); ctx.bezierCurveTo(-0.36, -1.72, -0.12, -2.0, 0.08, -2.06); ctx.bezierCurveTo(0.2, -1.86, 0.36, -1.62, 0.31, -1.26); ctx.quadraticCurveTo(0.02, -1.18, -0.29, -1.26); ctx.closePath(); dgBlobF('#2f2c40');     // the hood
    ctx.beginPath(); ctx.ellipse(0.07, -1.5, 0.155, 0.18, 0.05, 0, 2 * PI); ctx.fillStyle = '#06050a'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(-0.06, -1.36); ctx.quadraticCurveTo(0.07, -1.3, 0.2, -1.36); ctx.quadraticCurveTo(0.07, -1.38, -0.06, -1.36); ctx.closePath(); ctx.fillStyle = '#9aa696'; ctx.fill();      // a pale chin
    ctx.beginPath(); ctx.moveTo(-0.25, -1.3); ctx.bezierCurveTo(-0.3, -1.68, -0.1, -1.94, 0.08, -2.0); ctx.strokeStyle = '#4a4660'; ctx.lineWidth = 0.028; ctx.stroke();
  });
  const s = IS * k, Wp = q => [p[0] + q[0] * s * f, p[1] + (q[1] - bob) * s], H = Wp(hand), eyes = [[0.0, -1.53], [0.13, -1.53]].map(Wp);
  dgEmitC(o.clip, () => { for (const e of eyes) { ctx.beginPath(); ctx.ellipse(e[0], e[1], Math.max(0.8, s * 0.035), Math.max(0.6, s * 0.022), 0, 0, 2 * PI); ctx.fillStyle = `rgba(170,255,180,${a})`; ctx.fill(); glow16(e, s * (0.28 + 0.4 * cast), '90,255,140', 0.9 * a); }
    if (staffTip) { const q = Wp(staffTip); glow16(q, s * 0.4, '90,255,140', 0.35 * a); } });
  if (fire > 0.02) { dgGreenFlame([H[0], H[1] + s * 0.06], s * (0.36 + 0.5 * cast) * fire, t, 8401, a, o.clip); dgLight(H, IS * (3.5 + 5 * cast), [110, 255, 150], (0.7 + 0.5 * cast) * fire * a, o.lclip); }
  return { p, hand: H };
}
// ---------------------------------------------------------------- the priest of night 4: a white robe, a sun on a staff
function dgPriest(P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, run = clamp(o.run || 0), ph = o.ph ?? t * 9, k = o.k || 1, atk = clamp(o.atk || 0), fear = clamp(o.fear || 0), a = clamp(o.a ?? 1), lt = clamp(o.light || 0); if (a <= 0.01) return null;
  dgShadow(P, 0.42 * k, 0.4 * a);
  const hop = Math.abs(Math.sin(ph)) * 0.06 * run, shake = fear * 0.014 * Math.sin(t * 55 + 3), raise = Math.max(Math.sin(atk * PI), lt > 0.02 ? 1 : 0);
  let tip = null;
  const p = dgIn(P, f, k, () => {
    ctx.globalAlpha = a; ctx.translate(shake, -hop); ctx.rotate(0.07 * run);
    const hw = 0.05 * Math.sin(ph) * run; ctx.beginPath(); ctx.moveTo(-0.21, -1.26); ctx.lineTo(-0.38 - hw, -0.04); ctx.quadraticCurveTo(0, 0.03, 0.38 - hw, -0.04); ctx.lineTo(0.21, -1.26); ctx.closePath(); dgBlobF('#ece6d8');      // white robe
    ctx.beginPath(); ctx.moveTo(-0.365 - hw, -0.13); ctx.quadraticCurveTo(0, -0.06, 0.365 - hw, -0.13); ctx.strokeStyle = '#d9a23a'; ctx.lineWidth = 0.05; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.05, -1.24); ctx.lineTo(-0.08, -0.1); ctx.lineTo(0.08, -0.1); ctx.lineTo(0.05, -1.24); ctx.closePath(); ctx.fillStyle = '#d9a23a'; ctx.fill();            // a gold stole
    ctx.fillStyle = '#b08a3a'; ctx.fillRect(-0.24, -0.84, 0.48, 0.06);
    ctx.beginPath(); ctx.arc(0.0, -1.02, 0.07, 0, 7); dgBlobF('#f2c84a', 0.02);                                                              // a sun on his chest
    const hx = 0.38 + 0.12 * raise, hy = lerp(-0.98, -1.5, raise), tilt = lerp(0.06, -0.12, raise); dgLimb(0.2, -1.16, hx, hy, 0.13, '#ece6d8');
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt); dgLimb(0, 0.86 - 0.3 * raise, 0, -0.92, 0.055, '#d9c08a');
    for (let i = 0; i < 8; i++) { const an = i / 8 * 2 * PI + t * 0.6; ctx.beginPath(); ctx.moveTo(Math.cos(an) * 0.12, -1.06 + Math.sin(an) * 0.12); ctx.lineTo(Math.cos(an) * 0.22, -1.06 + Math.sin(an) * 0.22); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.06; ctx.stroke(); ctx.strokeStyle = '#f2c84a'; ctx.lineWidth = 0.035; ctx.stroke(); }
    ctx.beginPath(); ctx.arc(0, -1.06, 0.13, 0, 7); dgBlobF('#f6d468', 0.022); ctx.restore(); ctx.beginPath(); ctx.arc(hx, hy, 0.065, 0, 7); dgBlobF('#e2b28c');
    tip = [hx + Math.sin(tilt) * 1.06, hy - Math.cos(tilt) * 1.06];
    ctx.beginPath(); ctx.ellipse(0.05, -1.48, 0.21, 0.2, 0, 0, 2 * PI); dgBlobF('#e2b28c', 0.022);                                             // head: short dark hair, a gold circlet
    ctx.beginPath(); ctx.moveTo(-0.16, -1.5); ctx.bezierCurveTo(-0.18, -1.76, 0.24, -1.78, 0.26, -1.52); ctx.quadraticCurveTo(0.08, -1.6, -0.16, -1.5); ctx.closePath(); dgBlobF('#5a3e2a', 0.02);
    ctx.beginPath(); ctx.moveTo(-0.16, -1.56); ctx.quadraticCurveTo(0.05, -1.62, 0.26, -1.56); ctx.strokeStyle = '#f2c84a'; ctx.lineWidth = 0.035; ctx.stroke();
    for (const ex of [0.02, 0.16]) { ctx.beginPath(); ctx.ellipse(ex, -1.49, 0.022, 0.03 * (1 + 0.6 * fear), 0, 0, 2 * PI); ctx.fillStyle = '#1a1210'; ctx.fill(); }
    ctx.beginPath(); if (fear > 0.4) ctx.ellipse(0.1, -1.39, 0.035, 0.04, 0, 0, 2 * PI); else { ctx.moveTo(0.04, -1.4); ctx.quadraticCurveTo(0.1, -1.37, 0.16, -1.41); } ctx.strokeStyle = '#5a3024'; ctx.lineWidth = 0.018; ctx.stroke();
  });
  const s = IS * k, W = q => [p[0] + q[0] * s * f, p[1] + (q[1] - hop) * s], T = W(tip);
  if (a > 0.3) { dgLight(T, IS * (3.5 + 10 * lt), [255, 226, 150], (0.55 + 0.6 * lt) * a, o.lclip); dgEmitC(o.clip, () => { glow16(T, s * (0.5 + 3.2 * lt), '255,226,150', (0.45 + 0.5 * lt) * a);
    if (lt > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 12; i++) { const an = i / 12 * 2 * PI + t * 0.4, L = s * (1.2 + 3.5 * lt) * (0.7 + 0.3 * hash(i, 8501)); ctx.beginPath(); ctx.moveTo(T[0], T[1]); ctx.lineTo(T[0] + Math.cos(an - 0.05) * L, T[1] + Math.sin(an - 0.05) * L); ctx.lineTo(T[0] + Math.cos(an + 0.05) * L, T[1] + Math.sin(an + 0.05) * L); ctx.closePath(); ctx.fillStyle = `rgba(255,236,180,${0.35 * lt})`; ctx.fill(); } ctx.restore(); } }); }
  return { p, tip: T };
}
// ---------------------------------------------------------------- odds and ends: a figure lying down, arrows in the knight's shield, a pile of ash, an urn
function dgLying(P, down, f, fn) { if (down <= 0.001) return fn(); const p = ip(P[0], P[1], P[2]); ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(-f * eOut3(down) * 1.35); ctx.scale(1, 1 - 0.25 * down); ctx.translate(-p[0], -p[1]); const r = fn(); ctx.restore(); return r; }
function dgShieldArrows(p, k, f, n, sd) { const s = IS * k, c = [p[0] + (-0.2) * s * f, p[1] - 0.93 * s]; for (let i = 0; i < n; i++) { const a = hash(i, sd) * 2 * PI, r = 0.22 * Math.sqrt(hash(i, sd + 1)), q = [c[0] + Math.cos(a) * r * s * f, c[1] + Math.sin(a) * r * s * 0.9], d = [-f * (0.8 + 0.3 * hash(i, sd + 2)), -0.25 + 0.5 * hash(i, sd + 3)];
  dgArrowSprite([q[0] - d[0] * s, q[1] - d[1] * s], [q[0] - d[0] * s * 0.05, q[1] - d[1] * s * 0.05], s * 0.6, 1); } }
function dgAsh(P, a, burn, t, clip) { if (a <= 0.01) return; const q = ip(P[0], P[1], P[2]), s = IS; ctx.save(); ctx.globalAlpha = a;
  ctx.beginPath(); ctx.ellipse(q[0], q[1], s * 0.62, s * 0.26, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(30,28,34,0.55)'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(q[0] - s * 0.5, q[1]); ctx.quadraticCurveTo(q[0] - s * 0.2, q[1] - s * 0.34, q[0] + s * 0.05, q[1] - s * 0.3); ctx.quadraticCurveTo(q[0] + s * 0.3, q[1] - s * 0.26, q[0] + s * 0.52, q[1]); ctx.quadraticCurveTo(q[0], q[1] + s * 0.14, q[0] - s * 0.5, q[1]); ctx.closePath(); ctx.fillStyle = '#8a8690'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.5, s * 0.025); ctx.stroke();
  for (let i = 0; i < 14; i++) { ctx.beginPath(); ctx.arc(q[0] + (hash(i, 8601) - 0.5) * s * 0.9, q[1] - s * 0.18 * hash(i, 8602), Math.max(0.5, s * 0.03), 0, 7); ctx.fillStyle = i % 3 ? '#b4b0b8' : '#5a5660'; ctx.fill(); }
  ctx.restore();
  if (burn > 0.01) dgEmitC(clip, () => { for (let i = 0; i < 9; i++) { const u = (t * (0.5 + 0.4 * hash(i, 8611)) + hash(i, 8612)) % 1, x = q[0] + (hash(i, 8613) - 0.5) * s * 0.8, y = q[1] - s * 0.15 - u * s * 1.6; ctx.beginPath(); ctx.arc(x + Math.sin(u * 7 + i) * s * 0.1, y, Math.max(0.6, s * 0.035 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(255,${150 + 80 * (1 - u) | 0},80,${burn * (1 - u)})`; ctx.fill(); }
    glow16([q[0], q[1] - s * 0.1], s * 0.9, '255,140,60', 0.35 * burn); });
}
function dgUrn(c, s, lw, empty) { ctx.beginPath(); ctx.moveTo(c[0] - s * 0.35, c[1] - s * 0.95); ctx.lineTo(c[0] + s * 0.35, c[1] - s * 0.95); ctx.quadraticCurveTo(c[0] + s * 0.2, c[1] - s * 0.8, c[0] + s * 0.42, c[1] - s * 0.5); ctx.quadraticCurveTo(c[0] + s * 0.5, c[1] - s * 0.05, c[0] + s * 0.25, c[1]); ctx.lineTo(c[0] - s * 0.25, c[1]); ctx.quadraticCurveTo(c[0] - s * 0.5, c[1] - s * 0.05, c[0] - s * 0.42, c[1] - s * 0.5); ctx.quadraticCurveTo(c[0] - s * 0.2, c[1] - s * 0.8, c[0] - s * 0.35, c[1] - s * 0.95); ctx.closePath();
  ctx.fillStyle = '#7a7a88'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw ?? Math.max(0.5, s * 0.08); ctx.stroke(); ctx.beginPath(); ctx.moveTo(c[0] - s * 0.4, c[1] - s * 0.45); ctx.lineTo(c[0] + s * 0.4, c[1] - s * 0.45); ctx.strokeStyle = '#d9a23a'; ctx.lineWidth = (lw ?? Math.max(0.5, s * 0.08)) * 0.9; ctx.stroke();
  if (empty) { ctx.beginPath(); ctx.ellipse(c[0], c[1] - s * 0.95, s * 0.33, s * 0.1, 0, 0, 2 * PI); ctx.fillStyle = '#0a0810'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw ?? Math.max(0.5, s * 0.06); ctx.stroke();      // the lid off, lying beside it
    ctx.beginPath(); ctx.ellipse(c[0] + s * 0.75, c[1] - s * 0.05, s * 0.36, s * 0.13, 0.15, 0, 2 * PI); ctx.fillStyle = '#7a7a88'; ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.arc(c[0] + s * 0.75, c[1] - s * 0.14, s * 0.07, 0, 7); ctx.fillStyle = '#d9a23a'; ctx.fill(); } }
// ---------------------------------------------------------------- the actors of Day 4 (hooked into dgActors for every zone)
let QTG = [];
function dgActorsC(zone, t, clipS, lclip) {
  const out = [];
  if (ST.nu != null || ST.nx != null) { const q = ST.nu != null ? dgPathAt(sv('nu', 0)) : { P: [ST.nx, sv('ny', 0), sv('nz', 0)], f: 1 }, vis = dgVisIn(q.P, zone);           // the necromancer
    if (vis >= 0.3 && sv('nA', 1) > 0.01) { const f = ST.nf != null ? sv('nf', 1) : sv('ndir', 1) * q.f; out.push({ k: q.P[0] + q.P[1] + 0.04, fn: () => { const r = dgNecro(q.P, { t, f, a: sv('nA', 1) * vis, rise: sv('nRise', 1), cast: sv('nCast', 0), walk: sv('nWalk', 0), ph: sv('nu', t * 1.2) * 4.4, fire: sv('nFire', 1), staff: sv('nStaff', 1), clip: clipS, lclip }), wp = clamp(sv('nWisp', 0));
      if (r && wp > 0.001 && wp < 0.999 && ST.pu != null) { const pu = sv('pu', 0), N = Math.round(sv('pN', 2)), gap = sv('pGap', 1.5), dir = sv('pdir', -1), ash = Math.round(sv('pash', -1));        // green wisps from his hand to the bones
        dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; for (let i = 0; i < N; i++) { if (i === ash) continue; const Q = dgPathAt(pu - dir * i * gap).P, e = ip(Q[0], Q[1], Q[2] + 0.3), h = r.hand, m = [(h[0] + e[0]) / 2, Math.min(h[1], e[1]) - IS * 1.5], pr = clamp(wp * 1.6 - i * 0.12);
          if (pr <= 0) continue; ctx.beginPath(); for (let j = 0; j <= 24; j++) { const v = j / 24 * pr, x = (1 - v) * (1 - v) * h[0] + 2 * v * (1 - v) * m[0] + v * v * e[0], y = (1 - v) * (1 - v) * h[1] + 2 * v * (1 - v) * m[1] + v * v * e[1] + Math.sin(v * 12 + t * 8 + i) * IS * 0.08; j ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
          ctx.strokeStyle = `rgba(120,255,160,${0.75 * (1 - Math.max(0, wp - 0.7) / 0.3)})`; ctx.lineWidth = Math.max(1, IS * 0.07); ctx.stroke(); if (pr >= 1) glow16([e[0], e[1]], IS * 0.9, '100,255,150', 0.6); } ctx.restore(); }); } } }); } }
  if (ST.qu != null) { const gap = sv('qGap', 1.5), dir = sv('qdir', 1), tg = [];
    [['knight', 'k'], ['archer', 'a'], ['priest', 'p']].forEach(([kind, c], i) => {
      const u = ST['q' + c + 'u'] != null ? sv('q' + c + 'u', 0) : sv('qu', 0) - i * gap, a = sv('q' + c + 'A', 1); if (a <= 0.01) return;
      const q0 = dgPathAt(u), sd = sv('qSide', 0), q = sd ? { P: [q0.P[0] - 0.92 * sd, q0.P[1] - 0.92 * sd, q0.P[2]], f: q0.f } : q0, vis = dgVisIn(q.P, zone); if (vis < 0.3) return; const f = ST['q' + c + 'f'] != null ? sv('q' + c + 'f', 1) : (dir > 0 ? q.f : -q.f), dn = clamp(sv('q' + c + 'Down', 0)), fight = sv('q' + c + 'Atk', 0);
      const atk = fight > 0.05 ? ((t * (kind === 'archer' ? 1.1 : 1.5) + i * 0.37) % 1) * Math.min(1, fight) : 0, P = q.P;
      out.push({ k: P[0] + P[1] + 0.02 * i, fn: () => dgLying(P, dn, f, () => {
        if (kind === 'priest') { const r = dgPriest(P, { t, f, run: sv('qrun', 0) * (1 - dn), ph: u * 4.6 + i, a: a * vis, atk: Math.max(atk, sv('qBeam', 0) > 0.01 ? 0.5 : 0), fear: sv('qFear', 0), light: sv('qLight', 0) * (1 - dn), clip: clipS, lclip }), bm = clamp(sv('qBeam', 0));
          if (r && bm > 0.001 && ST.qBeamT != null) { const T = ST.qBeamT, e = ip(T[0], T[1], T[2] + 0.9), g = clamp(bm / 0.25), b = [lerp(r.tip[0], e[0], g), lerp(r.tip[1], e[1], g)], fl = bm < 0.98 ? 1 : 0;
            dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; for (const [w, al] of [[IS * 0.55, 0.22], [IS * 0.22, 0.55], [IS * 0.07, 1]]) { ctx.beginPath(); ctx.moveTo(r.tip[0], r.tip[1]); ctx.lineTo(b[0], b[1]); ctx.strokeStyle = `rgba(255,236,170,${al * fl * (0.85 + 0.15 * Math.sin(t * 40))})`; ctx.lineWidth = w; ctx.stroke(); }
              if (g >= 1) glow16(e, IS * 1.6, '255,200,110', 0.8 * fl); ctx.restore(); }); if (g >= 1 && fl) dgLight(e, IS * 7, [255, 214, 140], 1.0, lclip); }
          return r; }
        const r = dgHero(kind, P, { t, f, run: sv('qrun', 0) * (1 - dn), ph: u * 4.6 + i, a: a * vis, atk, fear: sv('qFear', 0), pal: 1, clip: clipS, lclip });
        if (kind === 'knight' && sv('qkArrows', 0) > 0.01 && r) dgShieldArrows(r.p, 1, f, Math.round(7 * sv('qkArrows', 0)), 8701);
        if (kind === 'knight' && sv('qkPoof', 0) > 0.001) dgPoof(P, sv('qkPoof', 0), clipS);
        if (kind === 'archer' && atk > 0.55 && r && r.hand && sv('qaAtk', 0) > 0.5) { const h = r.hand, L = IS * 2.2 * (atk - 0.55) / 0.45; dgArrowSprite([h[0], h[1]], [h[0] + f * L, h[1] + L * 0.18], IS * 0.6, 1); }
        return r; }) });
      tg.push([P[0], P[1], P[2] + 1.0]); });
    QTG = tg; }
  { const v = sv('qVolley', 0); if (zone === 'tun' && v > 0.001) { const tg = ST.qVT || (ST.qVP ? [ST.qVP] : (ST.qu != null ? QTG.slice(1).concat(QTG.slice(0, 1)) : [])); out.push({ k: 99, fn: () => dgVolley(v, tg, clipS) }); } }
  if (ST.ashP != null && dgVisIn(ST.ashP, zone) >= 0.3) { const P = ST.ashP; out.push({ k: P[0] + P[1] - 0.1, fn: () => dgAsh(P, sv('ashA', 1), sv('ashBurn', 0), t, clipS) }); }
  if (ST.urnP != null && dgVisIn(ST.urnP, zone) >= 0.3) { const P = ST.urnP; const ua = clamp(sv('urnA', 1)); if (ua > 0.01) out.push({ k: P[0] + P[1] + 0.05, fn: () => { const q = ip(P[0], P[1], P[2]); dgShadow(P, 0.2, 0.35); dgUrn(q, IS * 0.36, undefined, sv('urnEmpty', 0) > 0.5); dgEmitC(clipS, () => glow16([q[0], q[1] - IS * 0.2], IS * 0.9, '255,214,140', 0.25 * sv('urnGlow', 0) * (sv('urnEmpty', 0) > 0.5 ? 0 : 1))); } }); }
  if (ST.kshP != null && dgVisIn(ST.kshP, zone) >= 0.3) { const P = ST.kshP, ka = clamp(sv('kshA', 1)); if (ka > 0.01) out.push({ k: P[0] + P[1] - 0.2, fn: () => { const c = ip(P[0], P[1], P[2] + 0.03), rx = 0.44 * IRS * IS, ry = rx * 0.577;                // the knight's shield, left at the door, full of arrows
      ctx.beginPath(); ctx.ellipse(c[0], c[1] + ry * 0.12, rx, ry, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(0,0,0,0.4)'; ctx.fill(); ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, 2 * PI); ctx.fillStyle = '#b0343a'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.5, IS * 0.028); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * 0.8, ry * 0.8, 0, 0, 2 * PI); ctx.fillStyle = '#d6d0c2'; ctx.fill(); ctx.beginPath(); ctx.ellipse(c[0], c[1] - ry * 0.06, rx * 0.25, ry * 0.25, 0, 0, 2 * PI); ctx.fillStyle = '#c9ccd6'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.4, IS * 0.018); ctx.stroke();
      for (let i = 0; i < 7; i++) { const a = hash(i, 8801) * 2 * PI, r = 0.65 * Math.sqrt(hash(i, 8802)), q = [c[0] + Math.cos(a) * rx * r, c[1] + Math.sin(a) * ry * r], d = [(hash(i, 8803) - 0.5) * 0.6, -1]; dgArrowSprite([q[0] - d[0] * IS * 0.5, q[1] - d[1] * IS * 0.5], q, IS * 0.55, 1); } } }); }
  if (zone === 'tun' && sv('arrGhost', 0) > 0.01) out.push({ k: 100, fn: () => dgVolleyGhost(sv('arrGhost', 0), t) });
  return out;
}
