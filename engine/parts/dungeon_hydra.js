
// =================================================================== INFINITE DUNGEON - Day 17 (16 Dec 2026): the hydra, the blood witch, the new skeleton, the march
// Votes of Day 16: Instagram kyleralbert1 (29 likes): "Add a giant hydra that protects a final room before the crystal room. And for the stranger, let him join us..."
//   TikTok Roman (1 like): "We need a blood witch with a ritual room".
// Rooms cut into the y = 0 face, like the acid cavern:
//   DGHY the hydra's room, right of the Heart room, same floor (a door in its left wall leads to the Heart); a pool of black water in the middle.
//   DGWR the ritual room of the blood witch, under it, right of the acid cavern, same floor as the cavern.
// ST keys:
//   hyB (0..1 the hydra's room: 0..0.4 dug, 0.4..0.7 the water, 0.7..1 torches)  hyA (0..1 the hydra rises: the necks come out of the water)  hyRoar (0..1 the heads lunge, jaws open)
//   hySpl (0..1 a splash)  hyLook (-1..1 the heads turn)  hyN (heads shown, 1..5, default 5)
//   wrB (0..1 the ritual room)  wwA (0..1 the witch rises out of the blood)  wwCast (0..1 drops of blood circle her hands)  wwEye (0..1 her eyes)  wcand (0..1 the candles)
//   nsk (0..1 the new skeleton rises, in the Heart room)  nskF (facing)
//   mrA (0..1 the dead players walk to the gate: white figures on the avenue)  mrMove (how far they have walked, in metres)  mrRed (0..1 the last one carries a red glow: the hidden clue)
const DGHY = { x0: -41.3, x1: -30.4, y0: -6.6, zf: DGHR.zf, zc: DGHR.zf + 7.6, px0: -40.3, px1: -33.9 }; DGHY.zb = DGHY.zf - 2.6; DGHY.zl = DGHY.zf - 0.45;
const DGWR = { x0: -44.3, x1: -31.2, y0: -6.6, zf: DGHR.zf - 11.2, zc: DGHR.zf - 2.9 };
const HYB = [-37.9, -3.3];                                                                       // the hydra's body, under the water
const WWP = [-37.75, -3.2];                                                                       // the blood pool and the witch
const NSKP = [-44.9, -2.6];                                                                       // the new skeleton, in the Heart room

function dgArchClip17(R, ah) { const m = (R.x0 + R.x1) / 2, w = (R.x1 - R.x0) / 2, top = R.zc - ah, pts = R.zb != null ? [[R.x0, 0, R.zf], [R.px0, 0, R.zf], [R.px0, 0, R.zb], [R.px1, 0, R.zb], [R.px1, 0, R.zf], [R.x1, 0, R.zf], [R.x1, 0, top]] : [[R.x0, 0, R.zf], [R.x1, 0, R.zf], [R.x1, 0, top]];
  for (let k = 1; k < 12; k++) { const a = k / 12 * PI; pts.push([m + Math.cos(a) * w, 0, top + Math.sin(a) * ah]); } pts.push([R.x0, 0, top]); return pts; }

function dgFloor17(u0, u1, y0, cell, rgb, sd) { ctx.fillStyle = '#25222c'; ctx.fillRect(u0, y0, u1 - u0, -y0);
  for (let j = 0, y = y0; y < -0.05; j++, y += cell) for (let i = 0, x = u0 - (j % 2) * cell / 2; x < u1; i++, x += cell) { const a = Math.max(x, u0), c = Math.min(x + cell, u1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk(rgb, 0.78 + 0.25 * hash(i * 31 + j, sd)); ctx.fillRect(a + 0.03, y + 0.03, c - a - 0.06, cell - 0.06); } }

// ---------------------------------------------------------------- the hydra
function dgHydraHead17(h, ang, s, roar, t, i, ev) {                                                     // screen point h, direction ang (rad), size s (px)
  ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(ang); if (Math.cos(ang) < 0) ctx.scale(1, -1); ctx.scale(s, s);
  const open = clamp(0.06 + 0.07 * Math.sin(t * 2.1 + i) + 0.62 * roar), lw = 0.05, evs = ev ?? evOn('evHy'), sk = evs ? '#6a2f8a' : '#2f7f6a', skD = evs ? '#3f1a58' : '#1f5a4c';
  for (const sgn of [-1, 1]) { ctx.beginPath(); ctx.moveTo(-0.25, -0.18); ctx.quadraticCurveTo(-0.62, -0.42 - 0.1 * sgn, -0.95, -0.38 - 0.18 * sgn); ctx.quadraticCurveTo(-0.6, -0.3, -0.18, -0.08); ctx.closePath(); ctx.fillStyle = sgn < 0 ? '#d9cfa8' : '#c4b88e'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke(); }
  ctx.save(); ctx.translate(0.05, 0.12); ctx.rotate(open * 0.75);                                     // the lower jaw
  ctx.beginPath(); ctx.moveTo(-0.15, -0.02); ctx.quadraticCurveTo(0.45, 0.16, 0.92, 0.04); ctx.lineTo(0.9, -0.04); ctx.quadraticCurveTo(0.4, 0.02, -0.15, -0.1); ctx.closePath(); ctx.fillStyle = skD; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();
  for (let k = 0; k < 5; k++) { const x = 0.15 + k * 0.15; ctx.beginPath(); ctx.moveTo(x, -0.03); ctx.lineTo(x + 0.04, -0.14); ctx.lineTo(x + 0.08, -0.03); ctx.closePath(); ctx.fillStyle = '#f4efe0'; ctx.fill(); }
  ctx.restore();
  if (open > 0.12) { ctx.beginPath(); ctx.moveTo(0.0, 0.08); ctx.lineTo(0.88, 0.06); ctx.lineTo(0.88, 0.06 + 0.6 * Math.sin(open * 0.75)); ctx.closePath(); ctx.fillStyle = '#7a1420'; ctx.fill(); }
  ctx.beginPath(); ctx.moveTo(-0.5, 0.05); ctx.quadraticCurveTo(-0.5, -0.36, -0.05, -0.36); ctx.quadraticCurveTo(0.55, -0.3, 0.98, -0.06); ctx.quadraticCurveTo(1.02, 0.08, 0.9, 0.12); ctx.quadraticCurveTo(0.4, 0.12, -0.1, 0.18); ctx.quadraticCurveTo(-0.45, 0.2, -0.5, 0.05); ctx.closePath();
  const g = ctx.createLinearGradient(0, -0.36, 0, 0.18); g.addColorStop(0, evs ? '#a254c8' : '#46a083'); g.addColorStop(1, sk); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();
  for (let k = 0; k < 4; k++) { const x = 0.15 + k * 0.16; ctx.beginPath(); ctx.moveTo(x, 0.12); ctx.lineTo(x + 0.035, 0.22); ctx.lineTo(x + 0.07, 0.12); ctx.closePath(); ctx.fillStyle = '#f4efe0'; ctx.fill(); }
  ctx.beginPath(); ctx.moveTo(-0.05, -0.2); ctx.quadraticCurveTo(0.25, -0.34, 0.5, -0.22); ctx.strokeStyle = skD; ctx.lineWidth = 0.07; ctx.stroke();                        // the brow ridge
  ctx.beginPath(); ctx.ellipse(0.3, -0.15, evs ? 0.12 : 0.1, evs ? 0.075 : 0.06, -0.15, 0, 7); ctx.fillStyle = evs ? '#ff4a7a' : '#ffe14a'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.03; ctx.stroke();
  ctx.beginPath(); ctx.ellipse(0.31, -0.15, 0.018, 0.05, 0, 0, 7); ctx.fillStyle = '#1a1206'; ctx.fill();
  ctx.beginPath(); ctx.arc(0.86, -0.04, 0.025, 0, 7); ctx.fillStyle = '#0c1a16'; ctx.fill();
  for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-0.42 + k * 0.1, -0.22 - 0.03 * k); ctx.lineTo(-0.5 + k * 0.1, -0.42 - 0.04 * k); ctx.lineTo(-0.34 + k * 0.1, -0.25 - 0.03 * k); ctx.closePath(); ctx.fillStyle = evs ? '#ffcf4a' : '#7fd6b4'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.025; ctx.stroke(); }
  const m = ctx.getTransform(), eye = [(m.a * 0.3 + m.c * -0.15 + m.e) / dpr, (m.b * 0.3 + m.d * -0.15 + m.f) / dpr];
  ctx.restore(); return eye;
}
function dgHydra17(R, t, clipS, zl) {
  const a = clamp(sv('hyA', 0)); if (a <= 0.01) return; const roar = clamp(sv('hyRoar', 0)), look = sv('hyLook', 0), N = Math.round(sv('hyN', 5)), e = fgE3(a);
  const heads = [], evs = evOn('evHy'), ep = evs ? evPop('evHy') : 0, NH = evs ? 9 : 5;
  for (let i = 0; i < NH; i++) { const c = evs ? (i - 4) * lerp(0.5, 0.66, ep) : i - 2, sw = Math.sin(t * 1.25 + i * 1.7), sw2 = Math.sin(t * 1.6 + i * 2.3), ri = clamp(e * 1.25 - Math.abs(c) * 0.08);
    const D = [-0.3 + 0.12 * c, 0.9 - 0.05 * c, -0.22 - 0.04 * Math.abs(c)], L = Math.hypot(D[0], D[1], D[2]); D[0] /= L; D[1] /= L; D[2] /= L;
    const B = [HYB[0] + c * 0.4, HYB[1] - c * 0.3, zl - 0.4];
    const H = [HYB[0] + 0.2 + c * 0.85 + 0.3 * sw + 0.5 * look + D[0] * 1.0 * roar, HYB[1] + 0.5 - c * 0.7 + D[1] * 1.0 * roar, zl - 0.8 + ri * (4.5 + 0.5 * ep + (0.6 + 0.9 * ep) * (i % 2) - 0.4 * Math.abs(c) + 0.2 * sw2 - 0.5 * roar)];
    heads.push({ i, c, B, H, ri, D }); }
  const order = heads.filter(h => h.i < (evs ? 9 : N)).sort((p, q) => (p.H[0] + p.H[1]) - (q.H[0] + q.H[1]));
  for (const { i, c, B, H, ri, D } of order) { if (ri <= 0.01) continue;
    const P1 = [B[0] - 0.2, B[1] - 0.2, B[2] + 3.6 * ri], P2 = [H[0] - D[0] * 1.4, H[1] - D[1] * 1.4, H[2] - D[2] * 1.4 + 0.3 * ri], pts = [];
    for (let k = 0; k <= 18; k++) { const u = k / 18, w = 1 - u; pts.push([w * w * w * B[0] + 3 * w * w * u * P1[0] + 3 * w * u * u * P2[0] + u * u * u * H[0], w * w * w * B[1] + 3 * w * w * u * P1[1] + 3 * w * u * u * P2[1] + u * u * u * H[1], w * w * w * B[2] + 3 * w * w * u * P1[2] + 3 * w * u * u * P2[2] + u * u * u * H[2]]); }
    const S = pts.map(p => ip(p[0], p[1], p[2])), wid = u => IS * lerp(1.05, 0.5, u);
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (let k = 0; k < 18; k++) { if (pts[k + 1][2] < zl - 0.05) continue; line([S[k], S[k + 1]], DGINK, wid(k / 18) + IS * 0.1); }
    for (let k = 0; k < 18; k++) { if (pts[k + 1][2] < zl - 0.05) continue; line([S[k], S[k + 1]], evs ? (k % 2 ? '#6a2f8a' : '#5a2778') : k % 2 ? '#2f7f6a' : '#2b7563', wid(k / 18)); }
    for (let k = 0; k < 18; k++) { if (pts[k + 1][2] < zl - 0.05) continue; const o = wid(k / 18) * 0.28; line([[S[k][0] + o, S[k][1] + o * 0.3], [S[k + 1][0] + o, S[k + 1][1] + o * 0.3]], evs ? '#ffcf6a' : '#e2d4a2', wid(k / 18) * 0.3); }
    for (let k = 2; k < 17; k += 2) { if (pts[k][2] < zl) continue; const q = S[k], r = wid(k / 18) * 0.16; ctx.beginPath(); ctx.arc(q[0] - wid(k / 18) * 0.18, q[1] - r, r, 0, 7); ctx.fillStyle = evs ? 'rgba(210,150,255,0.5)' : 'rgba(120,210,170,0.45)'; ctx.fill(); }
    const h = S[18], q = S[16], ang = Math.atan2(h[1] - q[1], h[0] - q[0]);
    const eye = dgHydraHead17(h, ang, IS * 1.0, clamp(roar * (1.2 - 0.1 * Math.abs(c))), t, i, evs ? 1 : 0);
    dgEmitC(clipS, () => glow16(eye, IS * (evs ? 0.5 : 0.35), evs ? '255,60,120' : '255,220,90', 0.85 * ri)); dgLight(eye, IS * 1.6, [255, 220, 90], 0.35 * ri, [clipS]);
    const bq = ip(B[0], B[1], zl); for (let r = 0; r < 2; r++) { const u = (t * 0.7 + r * 0.5 + i * 0.13) % 1; ctx.beginPath(); ctx.ellipse(bq[0], bq[1], IS * (0.5 + 0.9 * u), IS * (0.25 + 0.45 * u), 0, 0, 7); ctx.strokeStyle = `rgba(150,230,220,${0.5 * (1 - u) * ri})`; ctx.lineWidth = Math.max(0.6, IS * 0.04); ctx.stroke(); }
  }
}

// ---------------------------------------------------------------- the hydra's room
function dgHydraRoom17(t) {
  const b = clamp(sv('hyB', 0)); if (b <= 0.001) return; const A = DGHY, clipW = dgArchClip17(A, 1.9), clipS = dgScreen(clipW), dig = clamp(b / 0.4), wat = clamp((b - 0.4) / 0.3), tq = clamp((b - 0.7) / 0.3), zl = lerp(A.zb + 0.05, A.zl, fgE3(wat)), cx = (A.px0 + A.px1) / 2;
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(cx, -2.5, A.zf + 1.8), R = IS * 12 * fgE3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0a0c10'; ctx.fillRect(0, 0, vw, vh);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zb, A.zc, 9901); ctx.fillStyle = 'rgba(96,130,140,0.30)'; ctx.fillRect(A.x0, A.zb, A.x1 - A.x0, A.zc - A.zb);
    for (let i = 0; i < 9; i++) { const x = A.x0 + 0.6 + i * 1.2, L = 1.2 + 1.6 * hash(i, 9905); ctx.beginPath(); ctx.moveTo(x, A.zc); ctx.lineTo(x + 0.12, A.zc - L); ctx.lineTo(x + 0.24, A.zc); ctx.fillStyle = 'rgba(60,70,78,0.8)'; ctx.fill(); }   // stalactites
    const g = ctx.createLinearGradient(0, A.zf + 2, 0, A.zc); g.addColorStop(0, 'rgba(4,6,8,0)'); g.addColorStop(1, 'rgba(4,6,8,0.6)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 2, A.x1 - A.x0, A.zc - A.zf - 2);
    ctx.fillStyle = 'rgba(200,190,150,0.18)'; for (let i = 0; i < 14; i++) { const x = A.x0 + 0.4 + (A.x1 - A.x0 - 0.8) * hash(i, 9907); ctx.beginPath(); ctx.ellipse(x, A.zf + 0.15, 0.22, 0.09, 0, 0, 7); ctx.fill(); } });          // old bones along the wall
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9911); ctx.fillStyle = 'rgba(96,120,136,0.26)'; ctx.fillRect(A.y0, A.zf, -A.y0, A.zc - A.zf);
    ctx.beginPath(); ctx.moveTo(-3.9, A.zf); ctx.lineTo(-3.9, A.zf + 2.2); ctx.quadraticCurveTo(-2.95, A.zf + 3.3, -2.0, A.zf + 2.2); ctx.lineTo(-2.0, A.zf); ctx.closePath();   // the door to the Heart
    const gd = ctx.createLinearGradient(0, A.zf, 0, A.zf + 3); gd.addColorStop(0, 'rgba(255,80,110,0.85)'); gd.addColorStop(1, 'rgba(60,10,24,0.95)'); ctx.fillStyle = gd; ctx.fill(); ctx.strokeStyle = '#1a1420'; ctx.lineWidth = 0.12; ctx.stroke(); });
  dgPX(A.px0, () => { dgBricks(A.y0, 0, A.zb, A.zf, 0.8, 0.4, 9921, [80, 98, 104], 0.7); });
  dgPZ(A.zb, () => { ctx.fillStyle = '#162024'; ctx.fillRect(A.px0, A.y0, A.px1 - A.px0, -A.y0); });
  dgPZ(A.zf, () => { dgFloor17(A.x0, A.px0, A.y0, 0.8, [92, 104, 112], 9931); dgFloor17(A.px1, A.x1, A.y0, 0.8, [92, 104, 112], 9932); });
  const door = ip(A.x0, -2.95, A.zf + 1.2); dgLight(door, IS * 4, [255, 80, 110], 0.6 * dig, [clipS]);
  const torch = () => { if (tq <= 0.01) return; [[A.x0 + 0.8, -5.6], [A.x1 - 0.8, -5.6], [A.x1 - 0.9, -1.0]].forEach(([x, y], i) => { dgTorch13([x, y, A.zf], tq, t, 60 + i); const c = ip(x, y, A.zf + 1.75); dgLight(c, IS * 6.5, [120, 230, 210], 0.9 * tq, [clipS]); dgEmitC(clipS, () => glow16(c, IS * 0.9, '140,240,220', 0.35 * tq)); }); };
  torch();
  if (wat > 0.01) { const S = [ip(A.px0, A.y0, zl), ip(A.px1, A.y0, zl), ip(A.px1, 0, zl), ip(A.px0, 0, zl)], g = ctx.createLinearGradient(S[0][0], S[0][1], S[2][0], S[2][1]);
    g.addColorStop(0, 'rgba(10,40,48,0.97)'); g.addColorStop(0.5, 'rgba(18,64,72,0.97)'); g.addColorStop(1, 'rgba(8,34,40,0.97)'); ipath(S); ctx.fillStyle = g; ctx.fill();
    ctx.save(); ipath(S); ctx.clip(); ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 10; i++) { const y = A.y0 + (-A.y0) * hash(i, 9941), x0 = A.px0 + (A.px1 - A.px0) * ((hash(i, 9942) + t * 0.03 * (0.5 + hash(i, 9943))) % 1); line([ip(x0, y, zl), ip(x0 + 1.2, y, zl)], 'rgba(140,220,220,0.22)', Math.max(0.6, IS * 0.04)); }
    ctx.restore(); }
  dgHydra17(A, t, clipS, zl);
  if (typeof dgHeroRoom23 === 'function') dgHeroRoom23(3, t, clipS);
  const sp = clamp(sv('hySpl', 0)); if (sp > 0.01 && sp < 0.99) { const c = ip(HYB[0], HYB[1] + 0.5, zl); for (let i = 0; i < 40; i++) { const an = 2 * PI * hash(i, 9951), r = (1.5 + 3 * hash(i, 9952)) * sp, up = (2 + 4 * hash(i, 9953)) * sp - 6 * sp * sp, q = ip(HYB[0] + Math.cos(an) * r, HYB[1] + Math.sin(an) * r * 0.6, zl + Math.max(0, up));
      ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.8, IS * (0.06 + 0.08 * hash(i, 9954))), 0, 7); ctx.fillStyle = `rgba(170,240,240,${0.9 * (1 - sp)})`; ctx.fill(); }
    ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * (1 + 4 * sp), IS * (0.5 + 2 * sp), 0, 0, 7); ctx.strokeStyle = `rgba(190,250,250,${0.8 * (1 - sp)})`; ctx.lineWidth = IS * 0.1; ctx.stroke(); }
  if (dig < 0.999) for (let i = 0; i < 30; i++) { const u = (t * 0.6 + hash(i, 9961)) % 1, q = ip(A.x0 + (A.x1 - A.x0) * hash(i, 9962), A.y0 * hash(i, 9963), A.zf + 0.4 + 4 * hash(i, 9964) + 1.2 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.06 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(180,170,160,${0.35 * (1 - u)})`; ctx.fill(); }
  dgPY(0, () => { ctx.fillStyle = '#3e4a50'; ctx.fillRect(A.px0, A.zb, 0.3, A.zf - A.zb); ctx.fillRect(A.px1 - 0.3, A.zb, 0.3, A.zf - A.zb); ctx.fillRect(A.px0, A.zb, A.px1 - A.px0, 0.3);
    if (wat > 0.01) { const g = ctx.createLinearGradient(0, A.zb, 0, zl); g.addColorStop(0, 'rgba(4,14,18,0.99)'); g.addColorStop(1, 'rgba(16,58,66,0.99)'); ctx.fillStyle = g; ctx.fillRect(A.px0 + 0.3, A.zb + 0.3, A.px1 - A.px0 - 0.6, zl - A.zb - 0.3);
      if (clamp(sv('hyA', 0)) < 0.5) { ctx.fillStyle = 'rgba(40,110,90,0.55)'; ctx.beginPath(); ctx.ellipse(HYB[0], A.zb + 0.9, 1.8, 0.55, 0, 0, 7); ctx.fill(); } } });     // the body, asleep under the water
  ctx.restore();
  if (dig > 0.05) dgLight(ip(cx, -2.5, A.zf + 2.5), IS * 10, [150, 200, 210], 0.5 * dig, [clipS]);
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}

// ---------------------------------------------------------------- the blood witch
function dgWitch17(P, o) {
  const t = o.t || 0, a = clamp(o.a ?? 1), eye = clamp(o.eye ?? 1), cast = clamp(o.cast || 0); if (a <= 0.01) return null; let hands = [], eyes = null;
  dgShadow(P, 0.5 * (o.k || 1), 0.4 * a);
  dgIn(P, 1, o.k || 1.05, () => { ctx.globalAlpha = a; const sw = 0.03 * Math.sin(t * 1.4), up = cast;
    ctx.beginPath(); ctx.moveTo(-0.55, 0); ctx.quadraticCurveTo(-0.5 - sw, -0.9, -0.3, -1.45); ctx.lineTo(0.3, -1.45); ctx.quadraticCurveTo(0.5 - sw, -0.9, 0.55, 0); ctx.quadraticCurveTo(0, 0.08, -0.55, 0); ctx.closePath();       // the robe
    const g = ctx.createLinearGradient(0, -1.45, 0, 0); g.addColorStop(0, '#7a1424'); g.addColorStop(1, '#3a0610'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.03; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.5, -0.06); ctx.quadraticCurveTo(0, 0.02, 0.5, -0.06); ctx.strokeStyle = '#d9a640'; ctx.lineWidth = 0.05; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, -1.4); ctx.lineTo(0, -0.1); ctx.strokeStyle = 'rgba(217,166,64,0.7)'; ctx.lineWidth = 0.03; ctx.stroke();
    for (const s of [-1, 1]) { const hx = s * lerp(0.42, 0.62, up), hy = lerp(-0.85, -1.95, up); dgLimb(s * 0.26, -1.38, s * lerp(0.4, 0.5, up), lerp(-1.05, -1.6, up), 0.17, '#6a1020'); dgLimb(s * lerp(0.4, 0.5, up), lerp(-1.05, -1.6, up), hx, hy, 0.15, '#6a1020');
      ctx.beginPath(); ctx.ellipse(hx, hy - 0.03, 0.07, 0.09, 0, 0, 7); dgBlobF('#e6d2cc', 0.02); for (let k = -1; k <= 1; k++) { ctx.beginPath(); ctx.moveTo(hx + k * 0.03, hy - 0.08); ctx.lineTo(hx + k * 0.035, hy - 0.16); ctx.strokeStyle = '#e6d2cc'; ctx.lineWidth = 0.022; ctx.stroke(); }
      const m = ctx.getTransform(); hands.push([(m.a * hx + m.c * (hy - 0.1) + m.e) / dpr, (m.b * hx + m.d * (hy - 0.1) + m.f) / dpr]); }
    ctx.beginPath(); ctx.moveTo(-0.3, -1.55); ctx.quadraticCurveTo(-0.42, -1.0, -0.36, -0.6); ctx.lineTo(-0.2, -0.75); ctx.lineTo(-0.18, -1.5); ctx.closePath(); ctx.fillStyle = '#120a10'; ctx.fill();     // long black hair
    ctx.beginPath(); ctx.moveTo(0.3, -1.55); ctx.quadraticCurveTo(0.42, -1.0, 0.36, -0.6); ctx.lineTo(0.2, -0.75); ctx.lineTo(0.18, -1.5); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.ellipse(0, -1.72, 0.2, 0.25, 0, 0, 7); dgBlobF('#ecdcd6', 0.025);                                                       // the face
    ctx.beginPath(); ctx.moveTo(-0.24, -1.62); ctx.quadraticCurveTo(-0.3, -2.06, 0, -2.08); ctx.quadraticCurveTo(0.3, -2.06, 0.24, -1.62); ctx.quadraticCurveTo(0.12, -1.92, 0, -1.9); ctx.quadraticCurveTo(-0.12, -1.92, -0.24, -1.62); ctx.closePath(); ctx.fillStyle = '#120a10'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(-0.3, -1.98); ctx.quadraticCurveTo(0, -2.5, 0.3, -1.98); ctx.quadraticCurveTo(0, -2.08, -0.3, -1.98); ctx.fillStyle = '#5a0c18'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.025; ctx.stroke();   // the hood's peak
    for (const ex of [-0.075, 0.075]) { ctx.beginPath(); ctx.ellipse(ex, -1.74, 0.045, 0.022 + 0.01 * eye, 0, 0, 7); ctx.fillStyle = eye > 0.05 ? '#ff3346' : '#2a1014'; ctx.fill(); }
    ctx.beginPath(); ctx.moveTo(-0.06, -1.6); ctx.quadraticCurveTo(0, -1.57, 0.06, -1.6); ctx.strokeStyle = '#7a1424'; ctx.lineWidth = 0.025; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.15, -1.38); ctx.lineTo(0, -1.25); ctx.lineTo(0.15, -1.38); ctx.strokeStyle = '#d9a640'; ctx.lineWidth = 0.03; ctx.stroke(); ctx.beginPath(); ctx.arc(0, -1.22, 0.05, 0, 7); ctx.fillStyle = '#ff3346'; ctx.fill();
    const m = ctx.getTransform(); eyes = [(m.c * -1.74 + m.e) / dpr, (m.d * -1.74 + m.f) / dpr];
  });
  if (eyes && eye > 0.05) dgEmit(() => glow16(eyes, IS * 0.5 * (o.k || 1), '255,40,60', 0.8 * eye * a));
  if (cast > 0.01) dgEmit(() => { for (const h of hands) for (let i = 0; i < 7; i++) { const an = t * 2.4 + i / 7 * 2 * PI, q = [h[0] + Math.cos(an) * IS * 0.4, h[1] + Math.sin(an) * IS * 0.2 - IS * 0.1];
    ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(1, IS * 0.07), 0, 7); ctx.fillStyle = `rgba(220,20,40,${0.95 * cast * a})`; ctx.fill(); } for (const h of hands) glow16(h, IS * 0.7, '255,30,50', 0.6 * cast * a); });
  return hands;
}

// ---------------------------------------------------------------- the ritual room
function dgRitualRoom17(t) {
  const b = clamp(sv('wrB', 0)); if (b <= 0.001) return; const A = DGWR, clipW = dgArchClip17(A, 1.6), clipS = dgScreen(clipW), dig = clamp(b / 0.45), fin = clamp((b - 0.45) / 0.55), cn = clamp(sv('wcand', fin)), cx = (A.x0 + A.x1) / 2;
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(WWP[0], WWP[1], A.zf + 1.5), R = IS * 12 * fgE3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0e0608'; ctx.fillRect(0, 0, vw, vh);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zf, A.zc, 9971); ctx.fillStyle = 'rgba(150,60,70,0.30)'; ctx.fillRect(A.x0, A.zf, A.x1 - A.x0, A.zc - A.zf);
    for (const x of [A.x0 + 1.8, cx - 2.2, cx + 2.2, A.x1 - 1.8]) { ctx.beginPath(); ctx.moveTo(x - 0.45, A.zf + 5.6); ctx.lineTo(x + 0.45, A.zf + 5.6); ctx.lineTo(x + 0.45, A.zf + 2.6); ctx.lineTo(x, A.zf + 2.95); ctx.lineTo(x - 0.45, A.zf + 2.6); ctx.closePath(); ctx.fillStyle = '#6a0c18'; ctx.fill(); ctx.strokeStyle = '#d9a640'; ctx.lineWidth = 0.06; ctx.stroke();   // red banners
      ctx.beginPath(); ctx.arc(x, A.zf + 4.3, 0.18, 0, 7); ctx.strokeStyle = '#d9a640'; ctx.lineWidth = 0.05; ctx.stroke(); }
    const g = ctx.createLinearGradient(0, A.zf + 2, 0, A.zc); g.addColorStop(0, 'rgba(10,2,4,0)'); g.addColorStop(1, 'rgba(10,2,4,0.6)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 2, A.x1 - A.x0, A.zc - A.zf - 2); });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9975); ctx.fillStyle = 'rgba(140,60,70,0.26)'; ctx.fillRect(A.y0, A.zf, -A.y0, A.zc - A.zf); });
  dgPZ(A.zf, () => { dgFloor17(A.x0, A.x1, A.y0, 0.9, [96, 74, 80], 9981); });
  const wl = ip(WWP[0], WWP[1], A.zf + 1); dgLight(wl, IS * 9, [255, 40, 60], (0.45 + 0.3 * fin) * dig, [clipS]);
  if (fin > 0.01) { ctx.save(); ctx.globalAlpha = fin;                                                                    // the altar at the back, the blood pool, the circle
    const [ax, ay] = [WWP[0] + 3.4, -5.4]; ibox(ax - 0.9, ay - 0.45, A.zf, ax + 0.9, ay + 0.45, A.zf + 0.9, [70, 52, 58], { lw: Math.max(0.4, IS * 0.022) }); isph([ax - 0.35, ay, A.zf + 1.08], 0.18, [226, 218, 196], { lw: Math.max(0.4, IS * 0.02) });
    const bk = [ip(ax + 0.05, ay - 0.25, A.zf + 0.92), ip(ax + 0.75, ay - 0.25, A.zf + 0.92), ip(ax + 0.75, ay + 0.25, A.zf + 0.92), ip(ax + 0.05, ay + 0.25, A.zf + 0.92)]; ipath(bk); ctx.fillStyle = '#e8d8b8'; ctx.fill(); ctx.strokeStyle = '#7a1424'; ctx.lineWidth = Math.max(0.6, IS * 0.03); ctx.stroke();
    const c = ip(WWP[0], WWP[1], A.zf + 0.02); ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 1.5 * C30 * 1.15, IS * 1.5 * C30 * 0.575, 0, 0, 7); const gb = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], IS * 1.6); gb.addColorStop(0, '#b0101e'); gb.addColorStop(1, '#5a0410'); ctx.fillStyle = gb; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.6, IS * 0.035); ctx.stroke();
    for (let i = 0; i < 6; i++) { const u = (t * 0.5 + i / 6) % 1; ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 1.5 * u, IS * 0.75 * u, 0, 0, 7); ctx.strokeStyle = `rgba(255,120,130,${0.35 * (1 - u)})`; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(c[0] - IS * 0.4, c[1] - IS * 0.18, IS * 0.35, IS * 0.1, -0.1, 0, 7); ctx.fillStyle = 'rgba(255,190,190,0.4)'; ctx.fill();
    dgRune16(c, IS * 2.9, fin, t, '255,40,60');
    ctx.restore(); }
  const ww = clamp(sv('wwA', 0)); if (ww > 0.01) { const dz = (1 - fgE3(ww)) * 2.3, P = [WWP[0], WWP[1], A.zf - dz], fl = ip(WWP[0], WWP[1], A.zf);
    ctx.save(); if (dz > 0.01) { ctx.beginPath(); ctx.rect(fl[0] - IS * 4, fl[1] - IS * 8, IS * 8, IS * 8 + IS * 0.2); ctx.clip(); }
    dgWitch17(P, { t, a: 1, k: 1.45, eye: sv('wwEye', ww), cast: sv('wwCast', 0) }); ctx.restore();
    if (ww < 0.98) { for (let i = 0; i < 18; i++) { const an = hash(i, 9991) * 2 * PI, u = (t * 1.1 + hash(i, 9992)) % 1, q = ip(WWP[0] + Math.cos(an) * 1.2 * u, WWP[1] + Math.sin(an) * 1.2 * u, A.zf + 2.4 * u); ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.8, IS * 0.06), 0, 7); ctx.fillStyle = `rgba(200,20,40,${0.9 * (1 - u) * Math.sin(PI * ww)})`; ctx.fill(); } } }
  if (cn > 0.01) for (let i = 0; i < 12; i++) { const an = i / 12 * 2 * PI + 0.13, x = WWP[0] + Math.cos(an) * 2.6, y = WWP[1] + Math.sin(an) * 2.6 * 0.95; if (y > -0.35 || y < A.y0 + 0.3) continue;      // candles around the circle
    const h = 0.25 + 0.15 * hash(i, 9995); ibox(x - 0.07, y - 0.07, A.zf, x + 0.07, y + 0.07, A.zf + h, [232, 222, 200], { lw: Math.max(0.3, IS * 0.015) }); const fq = ip(x, y, A.zf + h + 0.05);
    dgFlame(fq, IS * 0.22 * cn, t, 300 + i, 1, clipS); dgLight(fq, IS * 1.6, [255, 170, 90], 0.45 * cn, [clipS]); }
  if (dig < 0.999) for (let i = 0; i < 26; i++) { const u = (t * 0.6 + hash(i, 9997)) % 1, q = ip(A.x0 + (A.x1 - A.x0) * hash(i, 9998), A.y0 * hash(i, 9999), A.zf + 0.4 + 3.6 * hash(i, 9996) + 1.2 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.06 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(180,160,160,${0.35 * (1 - u)})`; ctx.fill(); }
  ctx.restore();
  if (dig > 0.05) dgLight(ip(cx, -2.5, A.zf + 2.5), IS * 9, [200, 150, 150], 0.35 * dig, [clipS]);
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}

function dgRooms17(t) { dgHydraRoom17(t); dgRitualRoom17(t); }

// ---------------------------------------------------------------- the new skeleton, in the Heart room (dgActors hook)
function dgActorsT(zone, t, clipS) {
  const out = []; if (zone !== 'hrt') return out; const r = clamp(sv('nsk', 0)); if (r <= 0.01) return out; const P = [NSKP[0], NSKP[1], DGHR.zf];
  out.push({ k: P[0] + P[1], fn: () => { dgSkeleton(P, { t, f: sv('nskF', -1), rise: r, sd: 17.3, flare: r < 1 ? 1 : 0, clip: clipS }); if (r < 0.98) { const c = ip(P[0], P[1], P[2] + 0.05); dgEmitC(clipS, () => glow16(c, IS * 1.6, '140,255,160', 0.6 * Math.sin(PI * r))); dgLight(c, IS * 4, [140, 255, 160], 0.8 * Math.sin(PI * r), [clipS]); } } });
  return out;
}

// ---------------------------------------------------------------- the dead players walking to the gate (dgTopG hook)
function dgTopG17(t) {
  const out = [], a = clamp(sv('mrA', 0)); if (a <= 0.01) return out; const mv = sv('mrMove', 0), red = clamp(sv('mrRed', 0));
  for (let i = 0; i < 11; i++) { const d = 6.4 + i * 1.25 - mv + 0.15 * Math.sin(i * 2.7), s = (i % 2 ? 0.75 : -0.75) + 0.25 * Math.sin(i * 1.9); if (d < 2.9) continue; const W = gtW(s, d), last = i === 10;
    out.push({ k: gtK(d), fn: () => { dgStranger14(W, { t: t + i * 0.37, a: a * clamp((20 - d) / 3), walk: 1 }); if (last && red > 0.01) { const c = ip(W[0], W[1], W[2] + 1.0); dgEmit(() => { glow16(c, IS * 0.9, '255,30,40', 0.95 * red); ctx.beginPath(); ctx.arc(c[0], c[1], Math.max(1, IS * 0.12), 0, 7); ctx.fillStyle = `rgba(255,60,60,${red})`; ctx.fill(); }); dgLight(c, IS * 3, [255, 40, 50], 0.9 * red); } } }); }
  return out;
}
