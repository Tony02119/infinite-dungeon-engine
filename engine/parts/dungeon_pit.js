// =================================================================== INFINITE DUNGEON · Day 3 (24 Nov 2026): the pit (vote of @ligon_m70)
// A trapdoor in the floor of the first coil (coil 5), at the corner where the thief fell; under it, a pit dug in the rock, open on the two cut faces;
// at the bottom, the slimes (two, then three: a slime that eats splits in two). The night: two treasure hunters; the first falls, the second is caught by the patrol.
// ST keys · dgPit 0..1 (0..0.5 the hole goes down, 0.5..0.85 the walls are lined, 0.85..1 the trapdoor is laid) · dgHatch 0..1 (opens) · dgHatchSeam (how visible the seam is)
//   slimes: slN (2 or 3) · slDrop 0..1 (they fall in) · slEat 0..1 (the green one swallows the hunter) · slSplit 0..1 · slGhost 0..1 (blueprint: one slime becomes two) · slLook (-1 up) · slMouth
//   hunters: gu (metres on the heroes' way, the first one), gGap, gN · grun, gfear, gdir · gfall 0..1 (the first one falls) · gu2 (the second one, own position) · g2run, g2fear, g2dir, g2a, gpoof
//   gmap [x, y, z] (the map he dropped) · pitJunk 0..1 (his backpack and bones on the floor of the pit) · mapCU: 1 (the hidden clue: the hunters' map)
const DGP = { j: 5, x0: -3.4, y0: -3.4, zb: -13.9, th: 0.45, hs: 0.0227, hr0: -1.45, hr1: 0.05, hu: 61.0,
  sl: [[-1.55, -1.6], [-0.8, -2.5], [-2.5, -0.85]],                                       // where the slimes sit: the green one (under the trapdoor), the purple one, the new green one
  col: [[120, 230, 80], [176, 110, 240], [120, 230, 80]] };
function dgPFloor(x, y) { const H = DGK.sp; let d = Math.atan2(y + H.a, x + H.a) * 180 / PI; return dgSpZ(dgSpS(DGP.j, d)); }          // the floor of coil 5 above (x, y)
function dgPTop(x, y) { return dgPFloor(x, y) - DGP.th; }
function dgPHatchC() { return dgPathAt(DGP.hu).P; }                                         // the middle of the trapdoor: where they walk, at the corner
function dgPZb() { const p = clamp(sv('dgPit', 0)), dg = eOut3(clamp(p / 0.5)); return lerp(dgPTop(-1.7, -1.7) + 0.1, DGP.zb, dg); }
function dgPitPolys() {                                                                      // the openings of the pit on the two cut faces (world polygons): Y = 0 and X = 0
  if (clamp(sv('dgPit', 0)) <= 0.001) return []; const P = DGP, zb = dgPZb(), n = 8, A = [], B = [];
  for (let i = 0; i <= n; i++) { const x = lerp(P.x0, 0, i / n); A.push([x, 0, dgPTop(x, 0)]); }
  for (let i = n; i >= 0; i--) { const x = lerp(P.x0, 0, i / n); A.push([x, 0, Math.min(dgPTop(x, 0) - 0.02, zb)]); }
  for (let i = 0; i <= n; i++) { const y = lerp(P.y0, 0, i / n); B.push([0, y, dgPTop(0, y)]); }
  for (let i = n; i >= 0; i--) { const y = lerp(P.y0, 0, i / n); B.push([0, y, Math.min(dgPTop(0, y) - 0.02, zb)]); }
  return [A, B];
}
function dgPitBricks(w0, w1, z0, z1, a) {                                                    // courses of stone in a plane drawn in (u, z) metres
  if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = 'rgba(14,12,24,0.55)'; ctx.lineWidth = 0.035;
  for (let z = z0, r = 0; z < z1; z += 0.42, r++) { ctx.beginPath(); ctx.moveTo(w0, z); ctx.lineTo(w1, z); ctx.stroke(); for (let u = w0 + (r % 2 ? 0.3 : 0); u < w1; u += 0.6) { ctx.beginPath(); ctx.moveTo(u, z); ctx.lineTo(u, Math.min(z1, z + 0.42)); ctx.stroke(); } }
  ctx.restore();
}
function dgPit(t) {
  const p = clamp(sv('dgPit', 0)); if (p <= 0.001) return; const P = DGP, polys = dgPitPolys(), scr = polys.map(dgScreen), zb = dgPZb(), brick = clamp((p - 0.5) / 0.35);
  if (!scr.some(q => q.some(pt => onScreen(pt, 200)))) return;
  ctx.save(); ctx.beginPath(); for (const q of scr) { q.forEach((pt, i) => i ? ctx.lineTo(pt[0], pt[1]) : ctx.moveTo(pt[0], pt[1])); ctx.closePath(); } ctx.clip();
  ctx.fillStyle = '#07060d'; ctx.fillRect(0, 0, vw, vh);
  const wall = (col, k) => { ctx.fillStyle = rgbk(col, k); ctx.fill(); ctx.strokeStyle = 'rgba(8,8,18,0.7)'; ctx.lineWidth = 0.04; ctx.stroke(); };
  dgPX(P.x0, () => { ctx.beginPath(); ctx.moveTo(P.y0, zb); ctx.lineTo(0, zb); for (let i = 0; i <= 8; i++) { const y = lerp(0, P.y0, i / 8); ctx.lineTo(y, dgPTop(P.x0, y) + 0.05); } ctx.closePath(); wall([88, 84, 108], 1); dgPitBricks(P.y0, 0, zb, dgPTop(P.x0, 0), brick); });     // the back walls
  dgPY(P.y0, () => { ctx.beginPath(); ctx.moveTo(P.x0, zb); ctx.lineTo(0, zb); for (let i = 0; i <= 8; i++) { const x = lerp(0, P.x0, i / 8); ctx.lineTo(x, dgPTop(x, P.y0) + 0.05); } ctx.closePath(); wall([116, 110, 136], 1); dgPitBricks(P.x0, 0, zb, dgPTop(0, P.y0), brick); });
  dgPZ(zb, () => { ctx.beginPath(); ctx.rect(P.x0, P.y0, -P.x0, -P.y0); wall([66, 62, 82], 1);                                                       // the floor, and the slime on it
    if (p > 0.6) { ctx.save(); ctx.globalAlpha = clamp((p - 0.6) * 3) * clamp(sv('slA', 1)); for (const [x, y, r, c] of [[-1.55, -1.6, 1.0, 0], [-0.8, -2.5, 0.7, 1], [-2.5, -0.85, 0.6, 0]]) { ctx.beginPath(); ctx.ellipse(x, y, r, r * 0.8, 0.6, 0, 2 * PI); ctx.fillStyle = c ? 'rgba(150,90,210,0.35)' : 'rgba(110,210,70,0.35)'; ctx.fill(); } ctx.restore(); }
    if (p < 0.5) { for (let i = 0; i < 10; i++) { ctx.beginPath(); ctx.arc(P.x0 * hash(i, 7101), P.y0 * hash(i, 7102), 0.12 + 0.12 * hash(i, 7103), 0, 7); ctx.fillStyle = 'rgba(40,36,54,0.8)'; ctx.fill(); } } });
  dgLight(ip(-1.6, -1.6, zb + 1.4), IS * 3.2, [150, 140, 200], 0.18, scr);
  const wk = 1 - clamp((p - 0.86) / 0.1); if (wk > 0.01) { const a0 = ip(-3.3, -3.3, zb + 1.0), a1 = ip(-3.0, -3.0, zb + 1.75); line([a0, a1], DGINK, Math.max(1.5, IS * 0.09)); line([a0, a1], '#6a4a30', Math.max(1, IS * 0.055));     // while he digs: a torch stuck in the corner
    dgFlame(a1, IS * 0.55 * wk, t, 131, 1); dgLight([a1[0], a1[1] - IS * 0.2], IS * 5.5, [255, 190, 130], 0.85 * wk, scr); dgLight([a1[0], a1[1] - IS * 0.2], IS * 2.2, [255, 232, 190], 0.4 * wk, scr); }                    // a little light from above, so the pit is never pitch black
  const A = typeof dgActors === 'function' ? dgActors('pit', t) : []; A.sort((u, v) => u.k - v.k); for (const a of A) a.fn();
  ctx.restore();
  if (sv('slGhost', 0) > 0.01) { const g = sv('slGhost', 0); dgEmit(() => dgSlimeGhost([-0.9, -0.9, -11.3], g, t)); }        // the blueprint floats in front of the pit, over the light
  for (const q of scr) line(q, 'rgba(8,10,20,0.85)', Math.max(0.5, IS * 0.032));
}
// ---------------------------------------------------------------- the trapdoor, laid in the floor of coil 5 (an item of the tunnel)
function dgHatchQ(dz) { const P = DGP, H = DGK.sp, sc = dgSpS(P.j, 45 + (DGP.hu - 61.0) * 0), s0 = sc - P.hs, s1 = sc + P.hs;                // its four corners on the floor
  return [dgSpPt(s0, P.hr0, dz || 0), dgSpPt(s0, P.hr1, dz || 0), dgSpPt(s1, P.hr1, dz || 0), dgSpPt(s1, P.hr0, dz || 0)]; }
function dgTunnelX(t, items, scr) {
  const p = clamp(sv('dgPit', 0)); if (p <= 0.85) return; const a = clamp((p - 0.85) / 0.15), h = clamp(sv('dgHatch', 0)), seam = sv('dgHatchSeam', 0.35), Q = dgHatchQ(0.012), c = Q.reduce((u, q) => u + q[0] + q[1] + q[2], 0) / 4;
  items.push({ k: c + 0.6, fn: () => { const S = dgScreen(Q); ctx.save(); ctx.globalAlpha *= a;
    if (h < 0.02) { ipath(S); ctx.fillStyle = rgbk([150, 142, 158], 0.97); ctx.fill(); ctx.strokeStyle = `rgba(14,12,24,${seam})`; ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke();
      const m = dgScreen([dgHatchQ(0.012)[0].map((v, i) => (Q[0][i] + Q[2][i]) / 2)])[0]; ctx.beginPath(); ctx.ellipse(m[0], m[1], IS * 0.12, IS * 0.06, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(14,12,24,${seam * 0.8})`; ctx.lineWidth = Math.max(0.3, IS * 0.015); ctx.stroke(); }    // a ring to lift it
    else { ipath(S); const g = ctx.createLinearGradient(S[0][0], S[0][1], S[2][0], S[2][1]); g.addColorStop(0, '#020205'); g.addColorStop(1, '#0c0a16'); ctx.fillStyle = g; ctx.fill();
      ctx.save(); ipath(S); ctx.clip(); const th = h * PI / 2 * 0.95, L = P => [P[0], P[1], P[2]], hinge = [Q[1], Q[2]];                       // the slab swings down on its outer edge
      const dr = DGP.hr1 - DGP.hr0, sc = dgSpS(DGP.j, 45), fr = [dgSpPt(sc + DGP.hs, DGP.hr1 - dr * Math.cos(th), 0.012 - dr * Math.sin(th)), dgSpPt(sc - DGP.hs, DGP.hr1 - dr * Math.cos(th), 0.012 - dr * Math.sin(th))];
      ipath(dgScreen([hinge[0], hinge[1], fr[0], fr[1]])); ctx.fillStyle = rgbk([96, 90, 110], 1); ctx.fill(); ctx.strokeStyle = 'rgba(14,12,24,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke(); ctx.restore();
      ipath(S); ctx.strokeStyle = 'rgba(14,12,24,0.9)'; ctx.lineWidth = Math.max(0.5, IS * 0.025); ctx.stroke(); }
    ctx.restore(); } });
}
// ---------------------------------------------------------------- the slimes
function dgSlime(P, o) {
  o = o || {}; const evs = o.ev ?? evOn('evSl'), t = o.t || 0, k = (o.k || 1) * (evs ? 1 + 0.75 * (o.ev ?? evPop('evSl')) : 1), a = clamp(o.a ?? 1), col = o.col || [120, 230, 80], eat = clamp(o.eat || 0), inner = clamp(o.inner || 0), sd = o.sd || 0; if (a <= 0.01) return;
  const ph = t * 2.4 + sd, wob = Math.sin(ph), sq = o.sq || 0, w = 0.42 * (1 + 0.38 * eat), h = 0.6 * (1 + 0.45 * eat), sx = (1 + 0.07 * wob + 0.25 * sq), sy = (1 - 0.07 * wob - 0.3 * sq);
  dgShadow(P, 0.46 * k * (1 + 0.3 * eat), 0.32 * a);
  const p = dgIn(P, o.f || 1, k, () => { ctx.globalAlpha *= a; ctx.scale(sx, sy);
    const body = () => { ctx.beginPath(); ctx.moveTo(-w, -0.02); ctx.bezierCurveTo(-w * 1.04, -h * 0.58, -w * 0.55, -h, 0, -h); ctx.bezierCurveTo(w * 0.55, -h, w * 1.04, -h * 0.58, w, -0.02); ctx.quadraticCurveTo(0, 0.07, -w, -0.02); ctx.closePath(); };
    body(); const g = ctx.createRadialGradient(-w * 0.3, -h * 0.7, 0.02, 0, -h * 0.4, w * 1.3); g.addColorStop(0, `rgba(${Math.min(255, col[0] + 90)},${Math.min(255, col[1] + 60)},${Math.min(255, col[2] + 80)},0.95)`); g.addColorStop(0.55, `rgba(${col[0]},${col[1]},${col[2]},0.86)`); g.addColorStop(1, `rgba(${col[0] * 0.45 | 0},${col[1] * 0.45 | 0},${col[2] * 0.45 | 0},0.9)`);
    ctx.fillStyle = g; ctx.fill();
    if (inner > 0.01) { ctx.save(); body(); ctx.clip(); ctx.globalAlpha *= inner * 0.85; ctx.translate(0.05 * Math.sin(t * 3), -h * 0.45 + 0.12 * (1 - inner)); ctx.rotate(0.5 + 0.3 * Math.sin(t * 2)); ctx.scale(1.45, 1.45);      // the one it swallowed, seen through it
      ctx.fillStyle = 'rgba(30,24,40,0.9)'; ctx.beginPath(); ctx.arc(0, -0.2, 0.11, 0, 7); ctx.fill(); ctx.beginPath(); ctx.roundRect(-0.1, -0.1, 0.2, 0.32, 0.06); ctx.fill(); for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(s * 0.08, 0); ctx.lineTo(s * 0.26, -0.22); ctx.lineWidth = 0.06; ctx.strokeStyle = 'rgba(30,24,40,0.9)'; ctx.stroke(); }
      ctx.restore(); }
    for (let i = 0; i < 4; i++) { const u = (t * 0.35 + hash(i, 7201 + sd)) % 1; ctx.beginPath(); ctx.arc((hash(i, 7202 + sd) - 0.5) * w * 1.2, -0.06 - u * h * 0.8, 0.025 + 0.02 * hash(i, 7203), 0, 7); ctx.fillStyle = `rgba(255,255,255,${0.45 * Math.sin(u * PI)})`; ctx.fill(); }   // bubbles
    body(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(-w * 0.42, -h * 0.72, w * 0.2, h * 0.09, -0.5, 0, 2 * PI); ctx.fillStyle = 'rgba(255,255,255,0.65)'; ctx.fill(); ctx.beginPath(); ctx.arc(-w * 0.12, -h * 0.84, 0.03, 0, 7); ctx.fill();
    const lx = 0.04 * (o.lookx || 0), ly = 0.05 * (o.look || 0), ey = -h * 0.56 + ly, ew = 0.17 * (1 + 0.3 * eat);
    for (const ex of [-ew, ew]) { ctx.beginPath(); ctx.ellipse(ex + lx * 0.5, ey, 0.085, 0.1, 0, 0, 2 * PI); ctx.fillStyle = '#fbfff4'; ctx.fill(); ctx.strokeStyle = '#121018'; ctx.lineWidth = 0.022; ctx.stroke();       // big white eyes, dark pupils
      ctx.beginPath(); ctx.ellipse(ex + lx * 1.4, ey + 0.02 + ly * 0.6, 0.042, 0.055, 0, 0, 2 * PI); ctx.fillStyle = '#121018'; ctx.fill(); ctx.beginPath(); ctx.arc(ex + lx * 1.4 - 0.014, ey - 0.006 + ly * 0.6, 0.014, 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); }
    const m = Math.max(clamp(o.mouth || 0), evs ? 0.9 : 0), my = ey + 0.17;
    if (m > 0.05) { ctx.beginPath(); ctx.moveTo(-0.2 + lx, my - 0.02); ctx.quadraticCurveTo(lx, my + 0.02 + 0.16 * m, 0.2 + lx, my - 0.02); ctx.quadraticCurveTo(lx, my + 0.01, -0.2 + lx, my - 0.02); ctx.closePath(); ctx.fillStyle = '#3a0f2a'; ctx.fill(); ctx.strokeStyle = '#121018'; ctx.lineWidth = 0.022; ctx.stroke();   // a wide grin, open
      ctx.fillStyle = '#fbfff4'; for (const tx of [-0.12, -0.04, 0.04, 0.12]) { ctx.beginPath(); ctx.moveTo(tx - 0.025 + lx, my - 0.005); ctx.lineTo(tx + lx, my + 0.045 * m); ctx.lineTo(tx + 0.025 + lx, my - 0.005); ctx.closePath(); ctx.fill(); } }
    else { ctx.beginPath(); ctx.moveTo(-0.11 + lx, my); ctx.quadraticCurveTo(lx, my + 0.06, 0.11 + lx, my); ctx.strokeStyle = '#121018'; ctx.lineWidth = 0.025; ctx.stroke(); }
    if (evs) slCrown24(w, h, t);                                                                 // Day 24: a slime king
  });
  const c = [p[0], p[1] - IS * k * h * 0.45];
  dgLight(c, IS * k * 3.6, col, 0.75 * a, o.lclip); dgEmitC(o.clip, () => glow16(c, IS * k * 0.95, `${col[0]},${col[1]},${col[2]}`, 0.28 * a));
}
function dgSlimeGhost(P, u, t) {                                                             // a blueprint: one slime becomes two (shown above the pit)
  if (u <= 0.01) return; const s = IS * 3.2, c = ip(P[0], P[1], P[2]), e = eOutBack(u, 1.6), d = s * 0.62 * clamp((u - 0.35) / 0.5);
  ctx.save(); ctx.globalAlpha = clamp(u * 1.5); ctx.setLineDash([s * 0.06, s * 0.045]); ctx.strokeStyle = '#a8e2ff'; glow16([c[0], c[1] - s * 0.3], s * 1.2, '120,200,255', 0.18 * clamp(u * 1.5));
  for (const dx of d > 1 ? [-d, d] : [0]) { ctx.save(); ctx.translate(c[0] + dx, c[1]); ctx.scale(s * e * (d > 1 ? 0.8 : 1), s * e * (d > 1 ? 0.8 : 1)); ctx.beginPath(); ctx.moveTo(-0.42, 0); ctx.bezierCurveTo(-0.44, -0.35, -0.23, -0.6, 0, -0.6); ctx.bezierCurveTo(0.23, -0.6, 0.44, -0.35, 0.42, 0); ctx.closePath(); ctx.lineWidth = 0.035; ctx.stroke(); ctx.fillStyle = 'rgba(143,212,255,0.12)'; ctx.fill(); ctx.restore(); }
  ctx.restore();
}
// ---------------------------------------------------------------- the treasure hunters
function dgHunter(P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, run = clamp(o.run || 0), ph = o.ph ?? t * 9, k = o.k || 1, fear = clamp(o.fear || 0), a = clamp(o.a ?? 1), fall = clamp(o.fall || 0), kind = o.kind || 0; if (a <= 0.01) return;
  if (fall < 0.05) dgShadow(P, 0.4 * k, 0.38 * a);
  const hop = Math.abs(Math.sin(ph)) * 0.06 * run, sw = Math.sin(ph) * 0.2 * (run + 0.5 * (o.walk || 0)), shake = fear * 0.014 * Math.sin(t * 55 + kind);
  let tip = null;
  const p = dgIn(P, f, k, () => {
    ctx.globalAlpha = a; ctx.translate(shake, -hop); ctx.rotate(0.07 * run + fall * 0.5 * Math.sin(t * 9));
    const C = kind ? { shirt: '#2f7a7a', vest: '#245a5c', pant: '#3a3a4c', cap: '#d9a23a', pack: '#6a4a34', roll: '#9a4a3a' } : { shirt: '#c9933a', vest: '#6a4528', pant: '#4a3a5a', cap: '#d0602a', pack: '#8a5a34', roll: '#4a6a8a' };
    // backpack and bedroll, behind
    ctx.beginPath(); ctx.roundRect(-0.48, -1.32, 0.3, 0.6, 0.08); dgBlobF(C.pack); ctx.beginPath(); ctx.roundRect(-0.52, -1.46, 0.38, 0.16, 0.08); dgBlobF(C.roll);
    if (!kind) { dgLimb(-0.36, -1.3, -0.5, -1.86, 0.04, '#7a5a3a'); ctx.beginPath(); ctx.moveTo(-0.56, -1.86); ctx.lineTo(-0.44, -1.86); ctx.lineTo(-0.47, -2.02); ctx.lineTo(-0.53, -2.02); ctx.closePath(); dgBlobF('#9aa0aa', 0.02); }   // a shovel
    // legs
    for (const [x, s] of [[-0.1, -1], [0.1, 1]]) { const fx = x + s * sw + fall * s * 0.2, lift = Math.max(0, s * Math.cos(ph)) * 0.07 * run; dgLimb(x, -0.66, fx, -0.1 - lift - fall * 0.1, 0.15, C.pant); ctx.beginPath(); ctx.ellipse(fx + 0.05, -0.06 - lift - fall * 0.1, 0.14, 0.075, 0, 0, 2 * PI); dgBlobF('#3a2a20'); }
    // body
    ctx.beginPath(); ctx.roundRect(-0.23, -1.26, 0.46, 0.66, 0.1); dgBlobF(C.shirt); ctx.beginPath(); ctx.moveTo(-0.23, -1.2); ctx.lineTo(-0.05, -1.2); ctx.lineTo(-0.02, -0.62); ctx.lineTo(-0.23, -0.62); ctx.closePath(); dgBlobF(C.vest, 0.02);
    ctx.beginPath(); ctx.moveTo(0.23, -1.2); ctx.lineTo(0.07, -1.2); ctx.lineTo(0.06, -0.62); ctx.lineTo(0.23, -0.62); ctx.closePath(); dgBlobF(C.vest, 0.02); ctx.fillStyle = '#4a3020'; ctx.fillRect(-0.23, -0.78, 0.46, 0.07);
    ctx.beginPath(); ctx.moveTo(-0.2, -1.22); ctx.lineTo(0.2, -0.8); ctx.strokeStyle = '#4a3020'; ctx.lineWidth = 0.04; ctx.stroke();                       // the strap of the pack
    // arms: the front one holds the torch (or the lantern), the back one swings (or both up when he falls)
    const up = fall > 0.05 || fear > 0.7 ? 1 : 0, hx = up ? 0.34 : 0.36 - sw * 0.4, hy = up ? -1.78 : -0.98, bx = up ? -0.3 : -0.28 + sw * 0.4, by = up ? -1.8 : -0.72;
    dgLimb(-0.2, -1.16, bx, by, 0.11, C.shirt); ctx.beginPath(); ctx.arc(bx, by, 0.065, 0, 7); dgBlobF('#e2b28c');
    if (kind && !up) { ctx.save(); ctx.translate(bx, by); ctx.rotate(-0.5); ctx.beginPath(); ctx.roundRect(-0.05, -0.2, 0.1, 0.4, 0.04); dgBlobF('#efe2c0', 0.02); ctx.restore(); }      // a rolled map
    dgLimb(0.2, -1.16, hx, hy, 0.11, C.shirt); ctx.beginPath(); ctx.arc(hx, hy, 0.065, 0, 7); dgBlobF('#e2b28c');
    if (o.lit !== 0 && !up) { if (!kind) { dgLimb(hx, hy + 0.06, hx + 0.05, hy - 0.42, 0.05, '#6a4a30'); tip = [hx + 0.05, hy - 0.46]; }
      else { ctx.beginPath(); ctx.moveTo(hx, hy + 0.02); ctx.lineTo(hx, hy + 0.12); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.025; ctx.stroke(); ctx.beginPath(); ctx.roundRect(hx - 0.09, hy + 0.12, 0.18, 0.24, 0.04); dgBlobF('#3a3440', 0.022); ctx.beginPath(); ctx.roundRect(hx - 0.06, hy + 0.16, 0.12, 0.16, 0.03); ctx.fillStyle = '#ffd890'; ctx.fill(); tip = [hx, hy + 0.24]; } }
    // head
    ctx.beginPath(); ctx.ellipse(0.06, -1.5, 0.21, 0.2, 0, 0, 2 * PI); dgBlobF('#e2b28c', 0.022);
    for (const ex of [0.02, 0.16]) { ctx.beginPath(); ctx.ellipse(ex, -1.51, 0.022, 0.03 * (1 + 0.8 * fear), 0, 0, 2 * PI); ctx.fillStyle = '#1a1210'; ctx.fill(); }
    ctx.beginPath(); if (fear > 0.4 || fall > 0.05) ctx.ellipse(0.1, -1.4, 0.04, 0.05, 0, 0, 2 * PI); else { ctx.moveTo(0.03, -1.42); ctx.quadraticCurveTo(0.1, -1.38, 0.17, -1.42); } ctx.strokeStyle = '#5a3024'; ctx.lineWidth = 0.02; ctx.stroke();
    if (!kind) { ctx.beginPath(); ctx.moveTo(-0.16, -1.58); ctx.quadraticCurveTo(0.06, -1.78, 0.28, -1.58); ctx.lineTo(0.26, -1.52); ctx.quadraticCurveTo(0.06, -1.62, -0.16, -1.52); ctx.closePath(); dgBlobF(C.cap, 0.02);          // a bandana
      ctx.beginPath(); ctx.moveTo(-0.15, -1.56); ctx.quadraticCurveTo(-0.3, -1.52 + 0.03 * Math.sin(t * 6), -0.34 - 0.1 * run, -1.44); ctx.quadraticCurveTo(-0.26, -1.5, -0.15, -1.52); ctx.closePath(); dgBlobF(C.cap, 0.02);
      ctx.beginPath(); ctx.moveTo(-0.02, -1.36); ctx.quadraticCurveTo(0.1, -1.3, 0.22, -1.38); ctx.strokeStyle = 'rgba(90,60,40,0.5)'; ctx.lineWidth = 0.03; ctx.stroke(); }                                       // stubble
    else { ctx.beginPath(); ctx.moveTo(-0.17, -1.56); ctx.bezierCurveTo(-0.16, -1.86, 0.28, -1.86, 0.29, -1.56); ctx.closePath(); dgBlobF(C.cap, 0.022); ctx.beginPath(); ctx.arc(0.06, -1.8, 0.06, 0, 7); dgBlobF('#f2e6c8', 0.02);    // a knit cap
      ctx.beginPath(); ctx.roundRect(-0.12, -1.3, 0.32, 0.08, 0.04); dgBlobF('#c8322e', 0.02); }                                                                                               // a scarf
    if (fear > 0.3 || fall > 0.05) for (const [dx, dy] of [[0.34, -1.7], [-0.3, -1.62]]) { const u = (t * 1.6 + dx) % 1; ctx.beginPath(); ctx.ellipse(dx, dy + 0.2 * u, 0.025, 0.045, 0, 0, 2 * PI); ctx.fillStyle = `rgba(170,220,255,${0.9 * (1 - u)})`; ctx.fill(); }
  });
  const s = IS * k, W = q => [p[0] + q[0] * s * f, p[1] + (q[1] - hop) * s];
  if (tip && a > 0.5) { const q = W(tip); if (!kind) { dgFlame(q, s * 0.42, t, 91, 1); dgLight([q[0], q[1] - s * 0.2], IS * 6.5, [255, 172, 96], 0.95 * a, o.lclip); dgLight([q[0], q[1] - s * 0.2], IS * 2.4, [255, 232, 190], 0.5 * a); }
    else { dgLight(q, IS * 5.2, [255, 200, 120], 0.85 * a, o.lclip); dgEmitC(o.clip, () => glow16(q, s * 0.5, '255,210,140', 0.55 * a)); } }
  return { p, tip: tip ? W(tip) : null };
}
function dgPitJunk(P, a) {                                                                   // what the slime spat out: his backpack, his torch, a few bones
  if (a <= 0.01) return; const s = IS; ctx.save(); ctx.globalAlpha = a; const q = ip(P[0], P[1], P[2]);
  ctx.save(); ctx.translate(q[0] - s * 0.3, q[1] - s * 0.12); ctx.rotate(-0.4); ctx.beginPath(); ctx.roundRect(-s * 0.2, -s * 0.16, s * 0.42, s * 0.3, s * 0.06); ctx.fillStyle = '#8a5a34'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.5, s * 0.028); ctx.stroke(); ctx.beginPath(); ctx.roundRect(-s * 0.24, -s * 0.24, s * 0.5, s * 0.11, s * 0.05); ctx.fillStyle = '#4a6a8a'; ctx.fill(); ctx.stroke(); ctx.restore();
  ctx.beginPath(); ctx.moveTo(q[0] + s * 0.1, q[1] + s * 0.05); ctx.lineTo(q[0] + s * 0.55, q[1] - s * 0.1); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, s * 0.07); ctx.stroke(); ctx.strokeStyle = '#6a4a30'; ctx.lineWidth = Math.max(0.6, s * 0.04); ctx.stroke();      // the torch, out
  ctx.restore(); if (sv('pitBones', 1) > 0.5) dgBonePile([P[0] + 0.5, P[1] - 0.3, P[2]], a, 7301);
}
// ---------------------------------------------------------------- the actors of Day 3 (hooked into dgActors for every zone)
function dgActorsP(zone, t, clipS, lclip) {
  const out = [], P = DGP;
  if (zone === 'pit') { const zb = dgPZb(), drop = sv('slDrop', 1), eat = clamp(sv('slEat', 0)), split = clamp(sv('slSplit', 0)), N = Math.round(sv('slN', 2)), look = sv('slLook', 0), mouth = sv('slMouth', 0), A = clamp(sv('slA', 1));
    if (A > 0.01) for (let i = 0; i < Math.min(2, N + (split > 0.01 ? 0 : 0)); i++) {
      const sp = P.sl[i], di = clamp(drop * 1.25 - i * 0.25), h0 = dgPTop(sp[0], sp[1]) + 0.3, z = lerp(h0, zb, di * di), land = di >= 1 ? clamp(1 - (drop * 1.25 - i * 0.25 - 1) * 6) : 0;
      if (di <= 0.001) continue;
      if (i === 0 && split > 0.001) {                                                         // the green one splits: two greens move apart
        const e = eOut3(clamp((split - 0.15) / 0.7)), b = P.sl[2], m = [lerp(sp[0], b[0], 0.5 * e), lerp(sp[1], b[1], 0.5 * e)], n2 = [lerp(sp[0], b[0], e), lerp(sp[1], b[1], e)], kk = lerp(1.12, 0.96, e);
        for (const [x, y, sd] of [[sp[0], sp[1], 1], [n2[0], n2[1], 3]]) out.push({ k: x + y, fn: () => dgSlime([x, y, zb], { t, k: kk, col: P.col[0], sd, look, mouth, sq: 0.35 * Math.sin(split * PI * 3) * (1 - split), clip: clipS, lclip }) });
        if (split < 0.8) out.push({ k: m[0] + m[1] + 0.01, fn: () => { const q = ip(m[0], m[1], zb), r = IS * 0.3 * (1 - split); ctx.beginPath(); ctx.ellipse(q[0], q[1] - IS * 0.2, r * 1.2, r, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(120,230,80,0.8)'; ctx.fill(); } });
        continue; }
      out.push({ k: sp[0] + sp[1], fn: () => dgSlime([sp[0], sp[1], z], { t, k: 1, col: P.col[i], sd: i * 2.1, eat: i === 0 ? eat : 0, inner: i === 0 ? clamp(sv('slInner', 0)) : 0, look, lookx: sv('slLookX', 0), mouth: i === 0 ? Math.max(mouth, clamp(sv('slGulp', 0))) : mouth, sq: land * 0.5, a: A, clip: clipS, lclip }) }); }
    if (N >= 3 && split <= 0.001) { const b = P.sl[2]; out.push({ k: b[0] + b[1], fn: () => dgSlime([b[0], b[1], zb], { t, k: 0.92, col: P.col[2], sd: 3, look, mouth, clip: clipS, lclip }) }); }
    if (sv('pitJunk', 0) > 0.01) out.push({ k: -2.9 - 0.9 + 0.1, fn: () => dgPitJunk([-2.9, -0.9, zb], sv('pitJunk', 0)) });
  }
  if (ST.gu != null || ST.gu2 != null) { const gap = sv('gGap', 1.6), N = Math.round(sv('gN', 2));                                                     // the two treasure hunters
    for (let i = 0; i < N; i++) { let q, fl = 0, run, fear, dirv, ph, a;
      if (i === 0) { if (ST.gu == null) continue; const fa = clamp(sv('gfall', 0)); q = dgPathAt(sv('gu', 0)); run = sv('grun', 0); fear = sv('gfear', 0); dirv = sv('gdir', 1); ph = sv('gu', 0) * 4.6; a = sv('ga', 1);
        if (fa > 0) { const c = dgPHatchC(), zt = dgPZb() + 0.9; q = { P: [lerp(c[0], P.sl[0][0], fa), lerp(c[1], P.sl[0][1], fa), lerp(c[2], zt, fa * fa)], f: q.f }; fl = 1; a *= 1 - clamp((sv('slEat', 0) - 0.05) * 6); } }
      else { const u = ST.gu2 != null ? sv('gu2', 0) : sv('gu', 0) - gap * i; q = dgPathAt(u); run = sv('g2run', sv('grun', 0)); fear = sv('g2fear', sv('gfear', 0)); dirv = sv('g2dir', sv('gdir', 1)); ph = u * 4.6 + 1.3; a = sv('g2a', sv('ga', 1)); }
      if (a <= 0.01) continue; const vis = fl ? (dgZoneOf(q.P) === zone ? 1 : 0) : dgVisIn(q.P, zone); if (vis < 0.3) continue;
      const f = dirv > 0 ? q.f : -q.f, PP = q.P, kind = i;
      out.push({ k: PP[0] + PP[1] + 0.03 * i, fn: () => dgHunter(PP, { t, f, run, fear, ph, a, kind, fall: fl, walk: run < 0.2 && sv('gwalk', 1) > 0.5 ? 1 : 0, clip: clipS, lclip }) });
      if (i === 1 && sv('gpoof', 0) > 0.001) out.push({ k: PP[0] + PP[1] + 0.4, fn: () => dgPoof(PP, sv('gpoof', 0), clipS) }); } }
  if (ST.dgDrag != null && zone === 'tun') { const [u0, u1] = ST.dgDrag, a = clamp(sv('dgDragA', 1));                                   // the hidden clue of Day 3: where the thief's cloak lay, only a stain and drag marks, going deeper
    out.push({ k: -99, fn: () => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      const st = dgPathAt(u0).P, q0 = ip(st[0], st[1], st[2] + 0.01); ctx.beginPath(); ctx.ellipse(q0[0], q0[1], IS * 0.55, IS * 0.24, 0.2, 0, 2 * PI); ctx.fillStyle = 'rgba(28,18,30,0.5)'; ctx.fill();
      for (const off of [-0.22, 0.04, 0.24]) { ctx.beginPath(); for (let i = 0; i <= 30; i++) { const u = lerp(u0, u1, i / 30), A_ = dgPathAt(u).P, B_ = dgPathAt(u + 0.1).P, dx = B_[0] - A_[0], dy = B_[1] - A_[1], L = Math.hypot(dx, dy) || 1, w = off + 0.04 * Math.sin(u * 7 + off * 9), q = ip(A_[0] - dy / L * w, A_[1] + dx / L * w, A_[2] + 0.01); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }
        ctx.strokeStyle = `rgba(24,16,28,${0.5 - Math.abs(off) * 0.6})`; ctx.lineWidth = Math.max(1, IS * (0.07 - Math.abs(off) * 0.1)); ctx.stroke(); }
      ctx.restore(); } }); }
  if (ST.gmap != null && zone === dgZoneOf(ST.gmap)) { const M = ST.gmap; out.push({ k: M[0] + M[1] - 0.2, fn: () => { const q = ip(M[0], M[1], M[2]), s = IS; ctx.save(); ctx.translate(q[0], q[1]); ctx.scale(1, 0.55); ctx.rotate(0.4); ctx.beginPath(); ctx.rect(-s * 0.22, -s * 0.16, s * 0.44, s * 0.32); ctx.fillStyle = '#efe2c0'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.6, s * 0.03); ctx.stroke(); ctx.beginPath(); ctx.arc(s * 0.08, 0, s * 0.05, 0, 7); ctx.fillStyle = '#4a8ad0'; ctx.fill(); ctx.restore(); } }); }
  return out;
}
// ---------------------------------------------------------------- cut-in: the map the second hunter dropped (the hidden clue of Day 3): the mountain, the spiral... and a lake, with an X
function renderMapCU(t) {
  const W = vw, Hh = vh, c = [W / 2 + cam.x, Hh * 0.47 + cam.y], s = 190 * cam.z;
  const g = ctx.createRadialGradient(c[0] - s * 0.6, c[1] - s * 0.8, 20, c[0], c[1], Hh * 0.8); g.addColorStop(0, '#5a4636'); g.addColorStop(0.45, '#2a2230'); g.addColorStop(1, '#08070c'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, Hh);     // the stone of the tunnel, lit by a torch
  ctx.strokeStyle = 'rgba(10,8,16,0.6)'; ctx.lineWidth = 2; for (let y = -2; y < 8; y++) { ctx.beginPath(); ctx.moveTo(0, c[1] + y * s * 0.55 - s); ctx.lineTo(W, c[1] + y * s * 0.55 - s + W * 0.2); ctx.stroke(); }
  ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(-0.12 + 0.01 * Math.sin(t * 2)); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const pw = s * 1.25, ph = s * 0.95; ctx.beginPath(); ctx.moveTo(-pw, -ph); for (let i = 1; i <= 10; i++) ctx.lineTo(-pw + 2 * pw * i / 10, -ph + (hash(i, 7401) - 0.5) * s * 0.05);
  for (let i = 1; i <= 8; i++) ctx.lineTo(pw + (hash(i, 7402) - 0.5) * s * 0.05, -ph + 2 * ph * i / 8); for (let i = 9; i >= 0; i--) ctx.lineTo(-pw + 2 * pw * i / 10, ph + (hash(i, 7403) - 0.5) * s * 0.05); ctx.closePath();
  const pg = ctx.createLinearGradient(-pw, -ph, pw, ph); pg.addColorStop(0, '#f2e4c2'); pg.addColorStop(1, '#cdb48a'); ctx.fillStyle = pg; ctx.fill(); ctx.strokeStyle = '#3a2a18'; ctx.lineWidth = s * 0.02; ctx.stroke();
  const ink = 'rgba(60,40,24,0.9)'; ctx.strokeStyle = ink; ctx.lineWidth = s * 0.018;
  ctx.beginPath(); ctx.moveTo(-s * 0.95, -s * 0.05); ctx.lineTo(-s * 0.45, -s * 0.72); ctx.lineTo(-s * 0.05, -s * 0.05); ctx.stroke();                  // the mountain
  ctx.beginPath(); ctx.moveTo(-s * 0.6, -s * 0.52); ctx.lineTo(-s * 0.45, -s * 0.72); ctx.lineTo(-s * 0.3, -s * 0.52); ctx.lineTo(-s * 0.4, -s * 0.58); ctx.lineTo(-s * 0.5, -s * 0.5); ctx.stroke();
  ctx.beginPath(); for (let i = 0; i <= 60; i++) { const u = i / 60, a = u * 5.3 * 2 * PI, x = -s * 0.45 + Math.cos(a) * s * 0.22, y = s * 0.02 + u * s * 0.72 + Math.sin(a) * s * 0.06; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke();      // the spiral
  ctx.beginPath(); ctx.arc(-s * 0.45, s * 0.82, s * 0.07, 0, 7); ctx.stroke(); ctx.fillStyle = ink; for (const dx of [-0.025, 0.025]) { ctx.beginPath(); ctx.arc(-s * 0.45 + dx * s, s * 0.81, s * 0.012, 0, 7); ctx.fill(); }   // a skull at the bottom
  ctx.setLineDash([s * 0.04, s * 0.04]); ctx.beginPath(); ctx.moveTo(s * 1.05, -s * 0.8); ctx.quadraticCurveTo(s * 0.4, -s * 0.5, -s * 0.2, -s * 0.12); ctx.stroke(); ctx.setLineDash([]);           // the path from the forest
  for (const [x, y] of [[0.8, -0.72], [0.98, -0.55], [0.66, -0.56]]) { ctx.beginPath(); ctx.moveTo(s * x, s * y); ctx.lineTo(s * (x - 0.05), s * (y + 0.1)); ctx.lineTo(s * (x + 0.05), s * (y + 0.1)); ctx.closePath(); ctx.stroke(); }   // trees
  ctx.beginPath(); ctx.ellipse(s * 0.52, s * 0.42, s * 0.36, s * 0.2, -0.1, 0, 2 * PI); ctx.fillStyle = 'rgba(70,130,200,0.55)'; ctx.fill(); ctx.stroke();       // a lake, under the mountain
  for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(s * (0.36 + 0.1 * i), s * (0.4 + 0.05 * (i % 2))); ctx.quadraticCurveTo(s * (0.41 + 0.1 * i), s * (0.36 + 0.05 * (i % 2)), s * (0.46 + 0.1 * i), s * (0.4 + 0.05 * (i % 2))); ctx.stroke(); }
  ctx.strokeStyle = '#b8261e'; ctx.lineWidth = s * 0.04; for (const d of [1, -1]) { ctx.beginPath(); ctx.moveTo(s * (0.52 - 0.09), s * (0.42 - 0.09 * d)); ctx.lineTo(s * (0.52 + 0.09), s * (0.42 + 0.09 * d)); ctx.stroke(); }     // and an X on it
  ctx.restore();
  glow16([c[0] - s * 1.2, c[1] - s * 1.3], s * 1.6, '255,170,90', 0.22);
}
