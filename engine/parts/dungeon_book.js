// =================================================================== INFINITE DUNGEON - Day 22 (29 Dec 2026): "The Book". Minus takes the thief's power, finds his book, opens it, raises a barrier.
// In the gold cave:  bgA (0..1 the thief's satchel by his ashes)  bgO (0..1 its flap opens)  bgGl (0..1 a red light inside)
//   bkA (0..1 the book, at bkX / bkY / bkZ over the floor)  gsA (0..1 the thief's wisp over his ashes)  gsR (0..1 it rises)  gsU (0..1 it flows into Minus)
//   mnFree (1 = Minus at mnPx / mnPy / mnPz over the floor)  mnInv (0..1 he vanishes: the stolen power)  bkH (0..1 the book in his hands)  bkHO (0..1 open in his hands)  mnCast (0..1 he casts)
// At the gate:  mnQ (1 = Minus at mnQx / mnQy / mnQz, gate frame)  bkGA (0..1 the book floats at bkGx / bkGy / bkGz)  bkBeam (0..1 a red thread from his keyhole to the book's)
//   brA (0..1 the barrier rises: a dome of violet hexagons over the whole gate)  brHit (0..1 a ripple from the point of impact)  brFl (0..1 a flash)
//   arU (0..1 the arrow of the Legendary Hero flies in)  arBrk (0..1 it shatters)  zKeyG (0..1 a glint on Zero's red key)
// The far vista:  lgDome (0..1 the barrier, seen from his ridge)  lgBow (1 = he draws a bow)  lgShot (0..1 the arrow leaves)  lgHit (0..1 a spark on the dome)
// Cut-ins, a new flat style (cn22: 1 the book, 2 the arrow in flight, 3 Minus casting; cam.z = zoom, cam.x / cam.y = pan in pixels):
//   book: bkO (0..1 open)  bkKey (0..1 the keyhole glows)  bkTurn (0..1 the lock turns)  bkCrk (0..1 cracks of light)  bkRune (0..1 the runes light)  bkSil (0..1 Minus from behind)
//         bkFlip (pages turned, a float)  bkPg (1 the clue, 2 chapter I, 3 the chapters)  bkCa (0..1 the ink)  bkInk (0..1 the drawing draws itself)  bkL1 / bkL2 / bkL3 (0..1 a locked chapter lights)  bkGlint (0..1)
//   arrow: arZ (0..1 the dome ahead grows)      cut-in: ciU (0..1 the band slides in)
// Anime overlay, over any picture:  anSpd (0..1 speed lines, towards anSx / anSy)  anImp (impact frames: 1 negative, 2 white, 3 black)  anBar (0..1 letterbox)
const BR22 = { c: [0, 2.2], R: 10.5, hit: [-0.52, 0.5, 0.69] }, BG22 = { bag: [-58.85, -0.7], ash: [-58.95, -1.55] };
const CH22 = [['II', 'SPACE', '74,160,255'], ['III', 'REALITY', '255,212,59'], ['IV', 'CHAOS', '255,59,107']];

// ---------------------------------------------------------------- the anime overlay: speed lines, impact frames, letterbox
function dgAnime22(t) {
  const ci = clamp(sv('ciA', 0)); if (ci > 0.01) { ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; cnCutIn22(t, ci); ctx.restore(); }      // the cut-in, over the scene
  const sp = clamp(sv('anSpd', 0)), im = Math.round(sv('anImp', 0)), bar = clamp(sv('anBar', 0)); if (sp <= 0.01 && !im && bar <= 0.01) return;
  const fx = sv('anSx', vw / 2), fy = sv('anSy', vh / 2), D = Math.hypot(vw, vh), fr = Math.floor(t * 15);
  ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  const lines = (n, r0, r1, wd, col, seed) => { ctx.fillStyle = col; ctx.beginPath(); for (let i = 0; i < n; i++) { const an = (i + hash(i, seed)) / n * 2 * PI, r = D * lerp(r0, r1, hash(i, seed + 1)), w = wd * (0.4 + hash(i, seed + 2));
    ctx.moveTo(fx + Math.cos(an) * r, fy + Math.sin(an) * r); ctx.lineTo(fx + Math.cos(an - w) * D * 1.2, fy + Math.sin(an - w) * D * 1.2); ctx.lineTo(fx + Math.cos(an + w) * D * 1.2, fy + Math.sin(an + w) * D * 1.2); ctx.closePath(); } ctx.fill(); };
  const burst = (col, r) => { ctx.fillStyle = col; ctx.beginPath(); for (let i = 0; i < 28; i++) { const an = i / 28 * 2 * PI, rr = r * (i % 2 ? 0.42 + 0.2 * hash(i, 77 + fr) : 1 + 0.6 * hash(i, 78 + fr)), x = fx + Math.cos(an) * rr, y = fy + Math.sin(an) * rr; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.closePath(); ctx.fill(); };
  if (im === 1) { ctx.globalCompositeOperation = 'difference'; ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, vw, vh); ctx.globalCompositeOperation = 'source-over'; lines(64, 0.12, 0.34, 0.012, 'rgba(255,255,255,0.92)', 311 + fr); }
  else if (im === 2) { ctx.fillStyle = 'rgba(255,255,255,0.95)'; ctx.fillRect(0, 0, vw, vh); lines(84, 0.06, 0.26, 0.017, '#0a0a12', 322 + fr); burst('#0a0a12', 46); }
  else if (im === 3) { ctx.fillStyle = 'rgba(6,4,14,0.93)'; ctx.fillRect(0, 0, vw, vh); lines(84, 0.05, 0.22, 0.017, '#ffffff', 333 + fr); burst('#ffffff', 64); }
  if (sp > 0.01) lines(56, 0.3, 0.55, 0.0065, `rgba(255,255,255,${0.55 * sp})`, 400 + fr);
  if (bar > 0.01) { const h = 84 * eOut3(bar); ctx.fillStyle = '#05040a'; ctx.fillRect(0, 0, vw, h); ctx.fillRect(0, vh - h, vw, h); }
  ctx.restore();
}

// ---------------------------------------------------------------- the barrier: a dome of hexagons over the gate (a sphere of radius R shows as a circle of radius IRS * R in this projection)
function dgDome22(t) {
  const a = clamp(sv('brA', 0)); if (a <= 0.005) return;
  if (sv('brBrk', 0) > 0.001 && typeof dgDomeBreak23 === 'function') { dgDomeBreak23(t); return; }      // Day 23: the barrier breaks
  const C = BR22.c, R = BR22.R * Math.max(0.02, eOutBack(a, 0.5)), c = gtP(C[0], C[1], 0), Rs = IRS * R * IS, ry = 0.70710678 * R * IS;
  const hit = clamp(sv('brHit', 0)), fl = clamp(sv('brFl', 0)), HN = BR22.hit, h = 0.125, q3 = 0.8660254;
  const S2 = (x, y) => { const rho = Math.min(1, Math.hypot(x, y)), phi = Math.atan2(y, x), th = rho * PI / 2, s = Math.sin(th); return gtP(C[0] + R * s * Math.cos(phi), C[1] + R * s * Math.sin(phi), R * Math.cos(th)); };
  dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round';
    const out = () => { ctx.beginPath(); ctx.arc(c[0], c[1], Rs, PI, 2 * PI); ctx.ellipse(c[0], c[1], Rs, ry, 0, 0, PI); ctx.closePath(); };
    const g = ctx.createRadialGradient(c[0], c[1] - Rs * 0.3, Rs * 0.15, c[0], c[1] - Rs * 0.1, Rs * 1.05); g.addColorStop(0, 'rgba(130,70,255,0.02)'); g.addColorStop(0.7, 'rgba(130,70,255,0.08)'); g.addColorStop(1, 'rgba(200,140,255,0.28)');
    out(); ctx.fillStyle = g; ctx.fill();
    const wv = (t * 0.25) % 1.5, rf = hit * 3.4, lw = Math.max(0.6, IS * 0.03); let n = 0;
    for (let r = -7; r <= 7; r++) for (let q = -7; q <= 7; q++) { const x = h * 2 * q3 * (q + 0.5 * (r & 1)), y = h * 1.5 * r, rho = Math.hypot(x, y); if (rho > 1.04) continue; n++;
      if (a < 1 && hash(n, 2201) > a * 1.5) continue;
      const th = Math.min(1, rho) * PI / 2, phi = Math.atan2(y, x), nx = Math.sin(th) * Math.cos(phi), ny = Math.sin(th) * Math.sin(phi), nz = Math.cos(th), front = ny >= -0.05;
      let gl = Math.max(0, 1 - Math.abs(rho - wv) / 0.13) * 0.5 + (hash(n, Math.floor(t * 4) + 2203) > 0.95 ? 0.5 : 0);
      if (hit > 0.001 && hit < 0.999) { const d = Math.acos(clamp(nx * HN[0] + ny * HN[1] + nz * HN[2], -1, 1)); gl += 1.8 * Math.max(0, 1 - Math.abs(d - rf) / 0.36) * (1 - hit); }
      ctx.beginPath(); for (let k = 0; k < 6; k++) { const an = PI / 6 + k * PI / 3, p = S2(x + h * Math.cos(an), y + h * Math.sin(an)); k ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } ctx.closePath();
      if (gl > 0.02) { ctx.fillStyle = `rgba(200,165,255,${Math.min(0.75, 0.32 * gl) * (front ? 1 : 0.4)})`; ctx.fill(); }
      ctx.strokeStyle = `rgba(205,175,255,${(front ? 0.3 : 0.1) + 0.2 * Math.min(1, gl)})`; ctx.lineWidth = lw; ctx.stroke(); }
    out(); ctx.strokeStyle = 'rgba(160,100,255,0.35)'; ctx.lineWidth = Math.max(2, IS * 0.24); ctx.stroke(); ctx.strokeStyle = 'rgba(240,225,255,0.85)'; ctx.lineWidth = Math.max(1, IS * 0.06); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(c[0], c[1], Rs, ry, 0, PI, 2 * PI); ctx.strokeStyle = 'rgba(190,140,255,0.22)'; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke();
    if (hit > 0.001 && hit < 0.999) { const hp = gtP(C[0] + R * HN[0], C[1] + R * HN[1], R * HN[2]); glow16(hp, IS * (2 + 10 * hit), '255,240,210', 0.9 * (1 - hit)); }
    if (fl > 0.01) { out(); ctx.fillStyle = `rgba(220,190,255,${0.35 * fl})`; ctx.fill(); }
    if (a > 0.02 && a < 0.995 && sv('mnQ', 0) > 0.5) { const m = gtP(sv('mnQx', 0.25), sv('mnQy', 2.1), sv('mnQz', 9.9) + 0.45), k = Math.sin(PI * a), fr = Math.floor(t * 20);      // arcs of magic, from the book to the rising dome
      for (let i = 0; i < 7; i++) { const an = PI + (i + 0.5) / 7 * PI, e_ = [c[0] + Math.cos(an) * Rs, c[1] + Math.sin(an) * Rs]; ctx.beginPath(); ctx.moveTo(m[0], m[1]); for (let j = 1; j <= 5; j++) { const u = j / 5, jg = j < 5 ? (hash(i * 9 + j, fr + 2211) - 0.5) * IS * 1.4 : 0; ctx.lineTo(lerp(m[0], e_[0], u) + jg, lerp(m[1], e_[1], u) + jg * 0.6); }
        ctx.strokeStyle = `rgba(170,110,255,${0.5 * k})`; ctx.lineWidth = Math.max(1.5, IS * 0.16); ctx.stroke(); ctx.strokeStyle = `rgba(245,235,255,${0.9 * k})`; ctx.lineWidth = Math.max(0.8, IS * 0.05); ctx.stroke(); }
      glow16(m, IS * 2.2, '200,160,255', 0.8 * k); }
    ctx.restore(); });
  dgLight([c[0], c[1] - Rs * 0.35], Rs * 1.5, [150, 100, 255], 0.28 * a + 0.6 * fl);
}

// ---------------------------------------------------------------- the arrow of the Legendary Hero: it flies in from the night, hits the barrier and shatters
function dgArrow22(t) {
  const u = clamp(sv('arU', 0)), bk = clamp(sv('arBrk', 0)); if ((u <= 0.001 || u >= 0.999) && (bk <= 0.001 || bk >= 0.999)) return;
  const C = BR22.c, R = BR22.R, HN = BR22.hit, H = [C[0] + R * HN[0], C[1] + R * HN[1], R * HN[2]], S = [H[0] - 16, H[1] + 4, H[2] + 9.5], at = k => gtP(lerp(S[0], H[0], k), lerp(S[1], H[1], k), lerp(S[2], H[2], k));
  dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
    if (u > 0.001 && u < 0.999) { const p = at(u), p0 = at(Math.max(0, u - 0.14)), p1 = at(Math.max(0, u - 0.6));
      const lg = ctx.createLinearGradient(p1[0], p1[1], p[0], p[1]); lg.addColorStop(0, 'rgba(255,200,90,0)'); lg.addColorStop(1, 'rgba(255,225,140,0.85)');
      ctx.strokeStyle = lg; ctx.lineWidth = Math.max(2, IS * 0.2); ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p[0], p[1]); ctx.stroke();
      ctx.strokeStyle = 'rgba(255,252,230,1)'; ctx.lineWidth = Math.max(1.5, IS * 0.08); ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p[0], p[1]); ctx.stroke(); glow16(p, IS * 1.5, '255,225,150', 0.95); }
    if (bk > 0.001 && bk < 0.999) { const hp = gtP(H[0], H[1], H[2]);
      for (let i = 0; i < 20; i++) { const an = PI + (hash(i, 2231) - 0.5) * 2.6 - 0.45, sp = IS * (2.5 + 7 * hash(i, 2232)), x = hp[0] + Math.cos(an) * sp * bk, y = hp[1] + Math.sin(an) * sp * bk + IS * 7 * bk * bk, L = IS * (0.5 + 1.3 * hash(i, 2233)), ro = an + (hash(i, 2234) - 0.5) * 14 * bk + i;
        ctx.strokeStyle = `rgba(255,${215 + 30 * hash(i, 2235) | 0},150,${1 - bk * bk})`; ctx.lineWidth = Math.max(1.5, IS * (i % 3 ? 0.1 : 0.17)); ctx.beginPath(); ctx.moveTo(x - Math.cos(ro) * L / 2, y - Math.sin(ro) * L / 2); ctx.lineTo(x + Math.cos(ro) * L / 2, y + Math.sin(ro) * L / 2); ctx.stroke(); }
      for (let i = 0; i < 18; i++) { const an = hash(i, 2241) * 2 * PI, sp = IS * (1 + 7 * hash(i, 2242)) * eOut3(bk), x = hp[0] + Math.cos(an) * sp, y = hp[1] + Math.sin(an) * sp * 0.8 + IS * 3 * bk * bk; ctx.beginPath(); ctx.arc(x, y, Math.max(0.8, IS * 0.06 * (1 - bk)), 0, 7); ctx.fillStyle = `rgba(255,240,200,${1 - bk})`; ctx.fill(); } }
    ctx.restore(); });
}

// ---------------------------------------------------------------- the book in the world (closed): black leather, gold corners, a red keyhole
function dgBook22(P, o) {
  const t = o.t || 0, a = clamp(o.a ?? 1), gw = clamp(o.glow ?? 0.6); if (a <= 0.01) return;
  const c = ip(P[0], P[1], P[2]), s = IS * (o.k || 1), bob = 0.05 * Math.sin(t * 2.2), em = fn => (o.clip ? dgEmitC(o.clip, fn) : dgEmit(fn));
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(c[0], c[1] + bob * s); ctx.scale(s, s); ctx.rotate(0.08 * Math.sin(t * 1.3) + (o.rot || 0)); ctx.lineJoin = 'round'; ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035;
  ctx.beginPath(); ctx.roundRect(-0.2, -0.27, 0.46, 0.6, 0.03); ctx.fillStyle = '#0a0810'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.roundRect(-0.21, -0.29, 0.44, 0.6, 0.02); ctx.fillStyle = '#d8c9a0'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.roundRect(-0.25, -0.32, 0.46, 0.6, 0.03); ctx.fillStyle = '#17151c'; ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#0a090d'; ctx.fillRect(-0.25, -0.32, 0.07, 0.6);
  ctx.fillStyle = '#d4a82a'; for (const [x, y, sx, sy] of [[0.21, -0.32, -1, 1], [0.21, 0.28, -1, -1]]) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + sx * 0.11, y); ctx.lineTo(x, y + sy * 0.11); ctx.closePath(); ctx.fill(); }
  ctx.beginPath(); ctx.arc(0.02, -0.03, 0.13, 0, 7); ctx.strokeStyle = 'rgba(212,168,42,0.7)'; ctx.lineWidth = 0.015; ctx.stroke();
  ctx.fillStyle = '#ff2638'; ctx.beginPath(); ctx.arc(0.02, -0.06, 0.04, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(0.0, -0.05); ctx.lineTo(0.04, -0.05); ctx.lineTo(0.055, 0.06); ctx.lineTo(-0.015, 0.06); ctx.closePath(); ctx.fill();
  ctx.restore();
  const k = [c[0] + 0.02 * s, c[1] + (bob - 0.03) * s]; em(() => { glow16(k, s * 0.3, '255,40,60', 0.8 * gw * a); glow16(k, s * 0.12, '255,200,205', 0.7 * gw * a); });
  if (o.clip) dgLight(k, s * 2.2, [255, 120, 110], 0.22 * gw * a, [o.clip]);
}

// ---------------------------------------------------------------- the thief's satchel, by his ashes
function dgBag22(P, o) {
  const a = clamp(o.a ?? 1), op = clamp(o.open || 0), gw = clamp(o.glow || 0); if (a <= 0.01) return;
  const c = ip(P[0], P[1], P[2]), s = IS * 1.15;
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(c[0], c[1]); ctx.scale(s, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.ellipse(0, 0.02, 0.4, 0.1, 0, 0, 7); ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(-0.24, -0.3); ctx.quadraticCurveTo(-0.62, -0.5, -0.46, 0.0); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.085; ctx.stroke(); ctx.strokeStyle = '#5a3418'; ctx.lineWidth = 0.045; ctx.stroke();      // the strap, on the floor
  ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035;
  if (op > 0.5) { const fy = -0.42 - 0.3 * (op - 0.5) * 2; ctx.beginPath(); ctx.moveTo(-0.27, -0.42); ctx.lineTo(0.27, -0.42); ctx.lineTo(0.22, fy); ctx.quadraticCurveTo(0, fy - 0.06, -0.22, fy); ctx.closePath(); ctx.fillStyle = '#3d2212'; ctx.fill(); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(-0.31, 0); ctx.quadraticCurveTo(-0.36, -0.24, -0.27, -0.42); ctx.lineTo(0.27, -0.42); ctx.quadraticCurveTo(0.36, -0.24, 0.31, 0); ctx.quadraticCurveTo(0, 0.05, -0.31, 0); ctx.closePath(); ctx.fillStyle = '#8a5428'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-0.22, -0.06); ctx.quadraticCurveTo(0, -0.01, 0.22, -0.06); ctx.strokeStyle = 'rgba(50,26,10,0.7)'; ctx.lineWidth = 0.02; ctx.setLineDash([0.04, 0.04]); ctx.stroke(); ctx.setLineDash([]); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035;
  if (op > 0.5) { ctx.beginPath(); ctx.ellipse(0, -0.42, 0.26, 0.06, 0, 0, 7); ctx.fillStyle = '#1a0d08'; ctx.fill(); ctx.stroke(); }
  else { const fy = -0.42 + 0.3 * (1 - op * 2); ctx.beginPath(); ctx.moveTo(-0.29, -0.43); ctx.lineTo(0.29, -0.43); ctx.lineTo(0.25, fy - 0.03); ctx.quadraticCurveTo(0, fy + 0.07, -0.25, fy - 0.03); ctx.closePath(); ctx.fillStyle = '#6a3c1c'; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-0.05, fy - 0.04, 0.1, 0.09, 0.015); ctx.fillStyle = '#d4a82a'; ctx.fill(); ctx.stroke(); }
  ctx.restore();
  if (gw > 0.01) { const m = [c[0], c[1] - 0.44 * s]; dgEmitC(o.clip, () => { glow16(m, s * 0.8, '255,40,60', 0.8 * gw * a); glow16(m, s * 0.32, '255,200,210', 0.6 * gw * a); }); dgLight(m, s * 2.6, [255, 50, 70], 0.7 * gw, [o.clip]); }
}

// ---------------------------------------------------------------- the thief's wisp: what is left of him and of his power; it flows into Minus
function dgWisp22(t, a, u, B, clipS) {
  const z = DGDC.zf, r = clamp(sv('gsR', 1)), A = [BG22.ash[0], BG22.ash[1], z + 0.3 + 1.3 * eOut3(r)], e = eInOut3(u), at = q => [lerp(A[0], B[0], q), lerp(A[1], B[1], q), lerp(A[2], B[2], q) + 0.5 * Math.sin(PI * q)], P = at(e);
  const c = ip(P[0], P[1], P[2]), s = IS * 1.15 * (1 - 0.62 * e), k = a * (1 - 0.3 * e * e), b0 = ip(BG22.ash[0], BG22.ash[1], z + 0.1);
  dgEmitC(clipS, () => {
    if (e > 0.03 && e < 0.995) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 1; i <= 7; i++) { const q = ip(...at(Math.max(0, e - 0.07 * i))); ctx.beginPath(); ctx.arc(q[0], q[1], IS * 0.17 * (1 - i / 8), 0, 7); ctx.fillStyle = `rgba(190,170,255,${0.55 * a * (1 - i / 8)})`; ctx.fill(); } ctx.restore(); }      // its trail
    ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(s, s);
    const w = Math.sin(t * 3.1) * 0.06, g = ctx.createRadialGradient(0, -0.05, 0.02, 0, 0.1, 0.75); g.addColorStop(0, `rgba(225,210,255,${0.85 * k})`); g.addColorStop(0.45, `rgba(150,120,240,${0.5 * k})`); g.addColorStop(1, 'rgba(90,60,200,0)');
    ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.moveTo(-0.24, 0.02); ctx.bezierCurveTo(-0.3, -0.34, -0.06, -0.5, 0.02, -0.56); ctx.bezierCurveTo(0.12, -0.46, 0.3, -0.3, 0.24, 0.02);
    ctx.bezierCurveTo(0.2, 0.3, 0.12 + w, 0.5, 0.05 + 2 * w, 0.85); ctx.bezierCurveTo(-0.02 + w, 0.55, -0.2, 0.34, -0.24, 0.02); ctx.closePath(); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = `rgba(235,225,255,${0.6 * k})`; ctx.lineWidth = 0.022; ctx.stroke();
    ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = `rgba(14,8,30,${0.85 * k})`; for (const ex of [-0.09, 0.09]) { ctx.beginPath(); ctx.ellipse(ex, -0.12, 0.04, 0.06, 0, 0, 7); ctx.fill(); }
    ctx.restore();
    if (e < 0.05) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 7; i++) { const ph = (t * 0.9 + i / 7) % 1, x = b0[0] + (hash(i, 2251) - 0.5) * IS * 0.9, y = b0[1] - ph * IS * 1.7; ctx.beginPath(); ctx.arc(x, y, IS * 0.07 * (1 - ph), 0, 7); ctx.fillStyle = `rgba(190,170,255,${0.6 * a * (1 - ph)})`; ctx.fill(); } ctx.restore(); }
  });
  dgLight(c, IS * 3, [150, 120, 255], 0.6 * k, [clipS]);
}
function mnCaveP22() { return [sv('mnPx', INC[0]), sv('mnPy', INC[1]), DGDC.zf + sv('mnPz', 1.45)]; }
function dgBookCave22(t, clipS, after) {
  const z = DGDC.zf;
  if (!after) { const ba = clamp(sv('bgA', 0)); if (ba > 0.01) dgBag22([BG22.bag[0], BG22.bag[1], z], { a: ba, open: sv('bgO', 0), glow: sv('bgGl', 0), clip: clipS });
    const ga = clamp(sv('gsA', 0)); if (ga > 0.01) { const M = mnCaveP22(); dgWisp22(t, ga, clamp(sv('gsU', 0)), [M[0], M[1], M[2] + 0.55], clipS); } }
  else { const ka = clamp(sv('bkA', 0)); if (ka > 0.01) dgBook22([sv('bkX', BG22.bag[0]), sv('bkY', BG22.bag[1]), z + sv('bkZ', 0.5)], { t, a: ka, k: sv('bkK', 1), glow: sv('bkGw', 0.7), clip: clipS }); }
}

// ---------------------------------------------------------------- Minus with the book (called from dgMinus21, in his own frame) and the lights around him
function dgMinusBook22(o, t, lw) {
  const b = clamp(o.book || 0), op = clamp(o.bookOpen || 0), shape = pts => { ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); };
  ctx.save(); ctx.globalAlpha *= b; ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.lineJoin = 'round';
  if (op < 0.5) { ctx.translate(0.07, -0.34); ctx.rotate(-0.1);
    ctx.beginPath(); ctx.roundRect(-0.13, -0.17, 0.3, 0.38, 0.02); ctx.fillStyle = '#d8c9a0'; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-0.16, -0.2, 0.3, 0.38, 0.02); ctx.fillStyle = '#1a1426'; ctx.fill(); ctx.stroke(); ctx.fillStyle = '#0b0812'; ctx.fillRect(-0.16, -0.2, 0.05, 0.38);
    ctx.fillStyle = '#d4a82a'; shape([[0.14, -0.2], [0.07, -0.2], [0.14, -0.13]]); ctx.fill(); shape([[0.14, 0.18], [0.07, 0.18], [0.14, 0.11]]); ctx.fill();
    ctx.fillStyle = '#ff2638'; ctx.beginPath(); ctx.arc(0.01, -0.04, 0.03, 0, 7); ctx.fill(); shape([[-0.005, -0.03], [0.025, -0.03], [0.035, 0.05], [-0.015, 0.05]]); ctx.fill();
  } else { ctx.translate(0.06, -0.3);
    shape([[-0.32, -0.15], [0, -0.07], [0.32, -0.15], [0.32, 0.09], [0, 0.17], [-0.32, 0.09]]); ctx.fillStyle = '#1a1426'; ctx.fill(); ctx.stroke();
    shape([[-0.29, -0.16], [0, -0.08], [0, 0.14], [-0.29, 0.06]]); ctx.fillStyle = '#f4ead0'; ctx.fill(); ctx.stroke(); shape([[0.29, -0.16], [0, -0.08], [0, 0.14], [0.29, 0.06]]); ctx.fillStyle = '#e6d9b4'; ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(60,40,24,0.6)'; ctx.lineWidth = lw * 0.5; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-0.25, -0.1 + i * 0.055); ctx.lineTo(-0.04, -0.045 + i * 0.055); ctx.moveTo(0.25, -0.1 + i * 0.055); ctx.lineTo(0.04, -0.045 + i * 0.055); ctx.stroke(); } }
  ctx.restore();
  ctx.save(); ctx.globalAlpha *= b; ctx.strokeStyle = DGINK; ctx.lineWidth = lw; for (const hx of op < 0.5 ? [-0.1, 0.22] : [-0.25, 0.37]) { ctx.beginPath(); ctx.arc(hx, op < 0.5 ? -0.2 : -0.22, 0.045, 0, 7); ctx.fillStyle = '#78b83e'; ctx.fill(); ctx.stroke(); } ctx.restore();
}
function dgMinusFx22(o, t, ec, s, f, a) {
  const fk = o.fxk ?? 1, inv = clamp(o.inv || 0), cast = clamp(o.cast || 0) * fk, bo = clamp(o.book || 0) * clamp(o.bookOpen || 0) * fk, bc = [ec[0] + f * 0.02 * s, ec[1] + 0.5 * s];
  if (inv > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const ea = clamp(inv * 4) * clamp((1 - inv) / 0.3); if (ea > 0.01) for (const ex of [-0.07, 0.09]) glow16([ec[0] + f * (ex - 0.01) * s, ec[1]], s * 0.1, '255,60,60', ea);
    const fr = Math.floor(t * 10); for (let i = 0; i < 7; i++) { const x = bc[0] + (hash(i, fr + 2261) - 0.5) * s * 1.1, y = bc[1] - 0.15 * s + (hash(i, fr + 2262) - 0.5) * s * 1.3, r = s * (0.03 + 0.06 * hash(i, fr + 2263)), al = 0.8 * Math.min(1, inv * 2) * hash(i, fr + 2264);
      ctx.strokeStyle = `rgba(210,200,255,${al})`; ctx.lineWidth = Math.max(0.8, s * 0.012); ctx.beginPath(); ctx.moveTo(x - r, y); ctx.lineTo(x + r, y); ctx.moveTo(x, y - r); ctx.lineTo(x, y + r); ctx.stroke(); }
    ctx.restore(); }
  if (bo > 0.02) { glow16(bc, s * 0.75, '190,140,255', 0.7 * bo * a); glow16(bc, s * 0.3, '255,245,220', 0.8 * bo * a);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; for (let i = 0; i < 5; i++) { if (i === 2) continue; const an = -PI / 2 + (i - 2) * 0.46 + 0.05 * Math.sin(t * 2 + i), L = s * (0.9 + 0.5 * hash(i, 2271)) * (0.85 + 0.15 * Math.sin(t * 5 + i)), lg = ctx.createLinearGradient(bc[0], bc[1], bc[0] + Math.cos(an) * L, bc[1] + Math.sin(an) * L);
      lg.addColorStop(0, `rgba(230,200,255,${0.5 * bo * a})`); lg.addColorStop(1, 'rgba(160,110,255,0)'); ctx.strokeStyle = lg; ctx.lineWidth = s * 0.07; ctx.beginPath(); ctx.moveTo(bc[0], bc[1]); ctx.lineTo(bc[0] + Math.cos(an) * L, bc[1] + Math.sin(an) * L); ctx.stroke(); } ctx.restore(); }
  if (cast > 0.02) { glow16(bc, s * 1.7, '160,100,255', 0.55 * cast * a); ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 8; i++) { const an = t * 2.4 + i * PI / 4, x = bc[0] + Math.cos(an) * s * 0.95, y = bc[1] + Math.sin(an) * s * 0.34, back = Math.sin(an) < 0; ctx.beginPath(); ctx.arc(x, y, s * 0.05, 0, 7); ctx.fillStyle = `rgba(215,185,255,${(back ? 0.35 : 0.9) * cast * a})`; ctx.fill(); }
    ctx.beginPath(); ctx.ellipse(bc[0], bc[1], s * 0.95, s * 0.34, 0, 0, 7); ctx.strokeStyle = `rgba(190,150,255,${0.45 * cast * a})`; ctx.lineWidth = Math.max(1, s * 0.025); ctx.stroke(); ctx.restore(); }
}

// ---------------------------------------------------------------- at the gate: the barrier, the arrow, the book in the air, the glint on Zero's key
function dgTopBook22(t) {
  const out = []; dgDome22(t); dgArrow22(t);
  const kg = clamp(sv('zKeyG', 0)); if (kg > 0.01) { const zt = gtP(0, 1.75, 8.15), k = [zt[0] + IS * 0.55, zt[1] - IS * 0.6]; dgEmit(() => { glow16(k, IS * 0.9, '255,50,70', 0.8 * kg); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,235,235,${kg})`; ctx.lineCap = 'round';
    const r = IS * 0.5 * (0.6 + 0.4 * Math.sin(t * 9)); ctx.lineWidth = Math.max(1, IS * 0.03); ctx.beginPath(); ctx.moveTo(k[0] - r, k[1]); ctx.lineTo(k[0] + r, k[1]); ctx.moveTo(k[0], k[1] - r); ctx.lineTo(k[0], k[1] + r); ctx.stroke(); ctx.restore(); }); }
  const ba = clamp(sv('bkGA', 0)); if (ba > 0.01) { const G = [sv('bkGx', 1.95), sv('bkGy', 1.75), sv('bkGz', 7.75)], P = gtW(G[0], G[1], G[2]), bm = clamp(sv('bkBeam', 0));
    out.push({ k: 1e4 + 6, fn: () => dgBook22(P, { t, a: ba, k: sv('bkGk', 1), glow: sv('bkGw', 0.7), clip: null }) });
    if (bm > 0.01) { const free = sv('mnQ', 0) > 0.5, M = free ? [sv('mnQx', 0.95), sv('mnQy', 1.75), sv('mnQz', 6.95)] : MN21.g[3], f = sv('mnF', -1) >= 0 ? 1 : -1, m = gtP(M[0], M[1], M[2] + 0.5), b = ip(P[0], P[1], P[2]); m[0] += f * 0.0625 * IS; b[0] += 0.02 * IS; b[1] -= 0.03 * IS;
      dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; const e = [lerp(m[0], b[0], bm), lerp(m[1], b[1], bm)], mx = (m[0] + e[0]) / 2, my = (m[1] + e[1]) / 2 + IS * 0.14 * Math.sin(t * 9);
        for (const [w, col] of [[0.16, `rgba(255,30,60,${0.5 * bm})`], [0.05, `rgba(255,225,230,${0.95 * bm})`]]) { ctx.strokeStyle = col; ctx.lineWidth = Math.max(1, IS * w); ctx.beginPath(); ctx.moveTo(m[0], m[1]); ctx.quadraticCurveTo(mx, my, e[0], e[1]); ctx.stroke(); }
        glow16(m, IS * 0.5, '255,40,60', bm); glow16(e, IS * 0.4, '255,120,130', bm); ctx.restore(); }); } }
  return out;
}

// ---------------------------------------------------------------- the far vista: the barrier seen from his ridge, the bow, the shot
function dgVistaArms22(col) {
  if (sv('lgBow', 0) < 0.5) return false; const hx = clamp(sv('lgShot', 0)) > 0.001 ? 78 : 12;
  ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(28, -140); ctx.lineTo(58, -144); ctx.lineTo(84, -147); ctx.moveTo(-26, -140); ctx.lineTo(-46, -152); ctx.lineTo(12, -147); ctx.stroke();
  ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(78, -212); ctx.quadraticCurveTo(114, -147, 78, -82); ctx.stroke();
  ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(78, -212); ctx.lineTo(hx, -147); ctx.lineTo(78, -82); ctx.stroke(); return true;
}
function dgVista22(t, layer, mp, ms, H, hs) {
  const dm = clamp(sv('lgDome', 0)), sh = clamp(sv('lgShot', 0)), ht = clamp(sv('lgHit', 0)), dc = [mp[0] - 2 * ms, mp[1] + 40 * ms], dr = 64 * ms, hp = [dc[0] - dr * 0.62, dc[1] - dr * 0.72];
  if (!layer) { if (dm <= 0.01) return; const r = dr * Math.max(0.02, eOutBack(dm, 0.8)), pu = 0.85 + 0.15 * Math.sin(t * 3);
    glow16([dc[0], dc[1] - r * 0.4], r * 2.6, '150,100,255', 0.4 * dm * pu);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(dc[0], dc[1] - r * 0.3, r * 0.1, dc[0], dc[1], r); g.addColorStop(0, 'rgba(140,80,255,0.05)'); g.addColorStop(0.75, 'rgba(150,90,255,0.2)'); g.addColorStop(1, 'rgba(215,170,255,0.55)');
    ctx.beginPath(); ctx.arc(dc[0], dc[1], r, PI, 2 * PI); ctx.ellipse(dc[0], dc[1], r, r * 0.22, 0, 0, PI); ctx.closePath(); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = `rgba(240,225,255,${0.9 * pu})`; ctx.lineWidth = 1.4 * ms; ctx.stroke();
    ctx.strokeStyle = 'rgba(210,180,255,0.35)'; ctx.lineWidth = 0.8 * ms; for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.ellipse(dc[0], dc[1], r * Math.sin(i * PI / 8), r, 0, PI, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.ellipse(dc[0], dc[1] - r * Math.sin(i * PI / 8), r * Math.cos(i * PI / 8), r * 0.22 * Math.cos(i * PI / 8), 0, 0, PI); ctx.stroke(); }
    if (ht > 0.01 && ht < 0.99) { ctx.beginPath(); ctx.arc(hp[0], hp[1], dr * 1.2 * ht, 0, 7); ctx.strokeStyle = `rgba(255,240,220,${0.9 * (1 - ht)})`; ctx.lineWidth = 2 * ms; ctx.stroke(); }
    ctx.restore(); if (ht > 0.01 && ht < 0.99) glow16(hp, dr * (0.5 + 2 * ht), '255,240,210', 1 - ht);
    return; }
  if (sv('lgBow', 0) < 0.5) return; const b0 = [H[0] + 12 * hs, H[1] - 147 * hs], b1 = [H[0] + 118 * hs, H[1] - 148 * hs];
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  if (sh <= 0.001) { ctx.strokeStyle = 'rgba(255,236,170,0.95)'; ctx.lineWidth = 2 * hs; ctx.beginPath(); ctx.moveTo(b0[0], b0[1]); ctx.lineTo(b1[0], b1[1]); ctx.stroke(); glow16(b1, 26 * hs, '255,215,120', 0.7 + 0.2 * Math.sin(t * 8)); }
  else if (sh < 0.999) { const at = k => [lerp(b1[0], hp[0], k), lerp(b1[1], hp[1], k) - 46 * hs * Math.sin(PI * k)];
    ctx.strokeStyle = 'rgba(255,225,140,0.95)'; ctx.lineWidth = 3.4 * hs * (1 - 0.5 * sh); ctx.beginPath(); for (let i = 0; i <= 12; i++) { const q = at(Math.max(0, sh - 0.5 * (1 - i / 12))); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); } ctx.stroke(); glow16(at(sh), 40 * hs * (1 - 0.6 * sh), '255,230,160', 1); glow16(at(sh), 12 * hs, '255,255,240', 1); }
  ctx.restore();
}

// ---------------------------------------------------------------- cut-ins (flat pictures, a new style): the book, the arrow in flight, Minus casting
function cnGlyph22(i, x, y, r) {
  const G = [[[-1, -1, -1, 1], [-1, -1, 1, 0], [1, 0, -1, 1]], [[0, -1, 0, 1], [-1, -0.2, 1, -0.2], [-1, 1, 1, 1]], [[-1, -1, 1, -1], [1, -1, -1, 1], [-1, 1, 1, 1]], [[-1, 1, 0, -1], [0, -1, 1, 1], [-0.5, 0.2, 0.5, 0.2]],
    [[-1, -1, -1, 1], [1, -1, 1, 1], [-1, 0, 1, 0]], [[0, -1, -1, 0], [-1, 0, 0, 1], [0, 1, 1, 0], [1, 0, 0, -1]], [[-1, -1, 1, 1], [1, -1, -1, 1]], [[-1, 0, 1, 0], [0, -1, 0, 1], [-0.7, -0.7, 0.7, 0.7]]][i % 8];
  ctx.beginPath(); for (const [a, b, c, d] of G) { ctx.moveTo(x + a * r, y + b * r); ctx.lineTo(x + c * r, y + d * r); } ctx.stroke();
}
function cnHeroInk22(col) {
  ctx.fillStyle = ctx.strokeStyle = col; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(-22, -152); ctx.bezierCurveTo(-50, -120, -66, -60, -74, -8); ctx.bezierCurveTo(-56, -22, -40, -14, -28, -30); ctx.lineTo(14, -150); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-24, 0); ctx.lineTo(-17, -78); ctx.lineTo(-25, -148); ctx.bezierCurveTo(-30, -168, 30, -168, 26, -148); ctx.lineTo(18, -78); ctx.lineTo(26, 0); ctx.lineTo(8, 0); ctx.lineTo(1, -66); ctx.lineTo(-7, 0); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.ellipse(-27, -146, 15, 12, 0, 0, 7); ctx.fill(); ctx.beginPath(); ctx.ellipse(28, -146, 15, 12, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-15, -166); ctx.bezierCurveTo(-18, -200, 18, -200, 15, -166); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(-12, -186); ctx.lineTo(-30, -214); ctx.lineTo(-6, -196); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(12, -186); ctx.lineTo(30, -214); ctx.lineTo(6, -196); ctx.closePath(); ctx.fill();
  ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(-26, -140); ctx.lineTo(-14, -98); ctx.lineTo(34, -92); ctx.moveTo(28, -140); ctx.lineTo(40, -104); ctx.lineTo(36, -92); ctx.stroke();
  ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(36, -112); ctx.lineTo(36, 4); ctx.stroke(); ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(22, -96); ctx.lineTo(50, -96); ctx.stroke();
}
function cnBookClosed22(t, key, turn, crk, rune, pulse) {
  const INK = '#0a0a12', rr = (x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  glow16([0, 0], 340, '255,30,60', 0.1 + 0.14 * key * (0.6 + 0.4 * pulse));
  ctx.strokeStyle = INK; ctx.lineWidth = 5;
  rr(-134, -184, 300, 400, 12); ctx.fillStyle = '#08060d'; ctx.fill(); ctx.stroke();
  rr(-142, -192, 298, 398, 6); ctx.fillStyle = '#cdbd92'; ctx.fill(); ctx.lineWidth = 3; ctx.stroke();
  ctx.strokeStyle = 'rgba(90,70,40,0.5)'; ctx.lineWidth = 1; for (let i = 1; i < 5; i++) { ctx.beginPath(); ctx.moveTo(150 + i * 1.5, -186 + i * 1.5); ctx.lineTo(150 + i * 1.5, 200 + i * 1.5); ctx.moveTo(-110, 200 + i * 1.5); ctx.lineTo(150 + i * 1.5, 200 + i * 1.5); ctx.stroke(); }
  const cg = ctx.createLinearGradient(-150, -200, 150, 200); cg.addColorStop(0, '#2a2038'); cg.addColorStop(0.5, '#171222'); cg.addColorStop(1, '#0c0913');
  ctx.strokeStyle = INK; ctx.lineWidth = 5; rr(-150, -200, 300, 400, 12); ctx.fillStyle = cg; ctx.fill(); ctx.stroke();
  ctx.save(); rr(-150, -200, 300, 400, 12); ctx.clip();
  ctx.fillStyle = 'rgba(255,255,255,0.04)'; ctx.beginPath(); ctx.moveTo(-60, -200); ctx.lineTo(40, -200); ctx.lineTo(-150, 120); ctx.lineTo(-150, -40); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#0a0810'; ctx.fillRect(-150, -200, 36, 400); ctx.strokeStyle = INK; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-114, -200); ctx.lineTo(-114, 200); ctx.stroke();
  for (const y of [-160, -84, 0, 84, 160]) { ctx.fillStyle = '#3d3020'; ctx.fillRect(-150, y - 6, 36, 12); ctx.fillStyle = '#c9a227'; ctx.fillRect(-150, y - 1, 36, 2); }
  ctx.restore();
  ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (const [x, y, sx, sy] of [[150, -200, -1, 1], [150, 200, -1, -1]]) { ctx.beginPath(); ctx.moveTo(x, y + sy * 12); ctx.lineTo(x, y + sy * 62); ctx.lineTo(x + sx * 20, y + sy * 42); ctx.lineTo(x + sx * 42, y + sy * 20); ctx.lineTo(x + sx * 62, y); ctx.lineTo(x + sx * 12, y); ctx.quadraticCurveTo(x, y, x, y + sy * 12); ctx.closePath(); ctx.fillStyle = '#c9a227'; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(x + sx * 16, y + sy * 16, 4, 0, 7); ctx.fillStyle = '#fff0b0'; ctx.fill(); }
  rr(-100, -178, 232, 356, 8); ctx.strokeStyle = 'rgba(201,162,39,0.5)'; ctx.lineWidth = 2; ctx.stroke();
  const cx = 18, cy = -6; ctx.strokeStyle = 'rgba(201,162,39,0.65)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, 98, 0, 7); ctx.stroke(); ctx.beginPath(); ctx.arc(cx, cy, 68, 0, 7); ctx.stroke();
  for (let i = 0; i < 8; i++) { const an = -PI / 2 + i * PI / 4, lit = clamp(rune * 8 - i), x = cx + Math.cos(an) * 83, y = cy + Math.sin(an) * 83;
    if (lit > 0.02) glow16([x, y], 24, '255,50,70', 0.7 * lit); ctx.strokeStyle = `rgb(${lerp(120, 255, lit) | 0},${lerp(98, 90, lit) | 0},${lerp(40, 90, lit) | 0})`; ctx.lineWidth = 2.6; cnGlyph22(i, x, y, 8); }
  ctx.beginPath(); ctx.arc(cx, cy, 34, 0, 7); ctx.fillStyle = '#08060d'; ctx.fill(); ctx.strokeStyle = '#c9a227'; ctx.lineWidth = 3; ctx.stroke();
  glow16([cx, cy], 70 + 26 * pulse * key, '255,30,55', 0.35 + 0.55 * key);
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(turn * PI / 2); const kg = ctx.createLinearGradient(0, -18, 0, 22); kg.addColorStop(0, '#ff6a74'); kg.addColorStop(1, '#c0001c'); ctx.fillStyle = kg;
  ctx.beginPath(); ctx.arc(0, -6, 11, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(-5, -2); ctx.lineTo(5, -2); ctx.lineTo(9, 20); ctx.lineTo(-9, 20); ctx.closePath(); ctx.fill(); ctx.restore();
  if (crk > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let j = 0; j < 9; j++) { const an = j * 2 * PI / 9 + 0.3 + (hash(j, 2301) - 0.5) * 0.4, L = (150 + 120 * hash(j, 2302)) * crk; ctx.beginPath(); ctx.moveTo(cx, cy);
      for (let k = 1; k <= 6; k++) { const d = L * k / 6, jg = (hash(j * 7 + k, 2303) - 0.5) * 26; ctx.lineTo(cx + Math.cos(an) * d - Math.sin(an) * jg, cy + Math.sin(an) * d + Math.cos(an) * jg); }
      ctx.strokeStyle = `rgba(255,70,90,${0.55 * crk})`; ctx.lineWidth = 7; ctx.stroke(); ctx.strokeStyle = `rgba(255,240,235,${0.95 * crk})`; ctx.lineWidth = 2.2; ctx.stroke(); }
    ctx.restore(); glow16([cx, cy], 220 * crk, '255,200,200', 0.6 * crk); }
}
function cnBookOpen22(t) {
  const INK = '#0a0a12', BRN = '#2b1c12', fl = sv('bkFlip', 0), pg = Math.round(sv('bkPg', 0)), ca = clamp(sv('bkCa', 1)), ink = clamp(sv('bkInk', 1)), f = fl - Math.floor(fl), flipping = f > 0.02 && f < 0.98;
  const page = sx => { ctx.beginPath(); ctx.moveTo(0, -158); ctx.quadraticCurveTo(sx * 60, -178, sx * 232, -164); ctx.lineTo(sx * 232, 160); ctx.quadraticCurveTo(sx * 60, 146, 0, 166); ctx.closePath(); };
  glow16([0, -10], 420, '255,225,170', 0.2);
  ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-250, -180, 500, 364, 12); ctx.fillStyle = '#120e1a'; ctx.fill(); ctx.stroke();
  for (const sx of [-1, 1]) { for (let i = 4; i >= 1; i--) { ctx.save(); ctx.translate(sx * i * 2.2, i * 1.7); page(sx); ctx.fillStyle = '#bfae84'; ctx.fill(); ctx.strokeStyle = 'rgba(60,44,26,0.8)'; ctx.lineWidth = 1; ctx.stroke(); ctx.restore(); }
    const g = ctx.createLinearGradient(0, 0, sx * 232, 0); g.addColorStop(0, '#b9a981'); g.addColorStop(0.12, '#f1e7c8'); g.addColorStop(0.55, '#f8f0d8'); g.addColorStop(1, '#e4d6b0'); page(sx); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke(); }
  ctx.strokeStyle = 'rgba(50,34,20,0.55)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, -158); ctx.lineTo(0, 166); ctx.stroke();
  const scrib = (x0, y0, w, n, seed, al) => { ctx.strokeStyle = `rgba(43,28,18,${al})`; ctx.lineWidth = 1.6; for (let j = 0; j < n; j++) for (let x = 0; x < w - 8; x += 13) { if (hash(j * 31 + x, seed) < 0.16) continue; cnGlyph22(Math.floor(hash(j * 17 + x, seed + 1) * 8), x0 + x + 5, y0 + j * 19, 4); } };
  if (ca > 0.01 && pg) { ctx.save(); ctx.globalAlpha = ca; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.textBaseline = 'alphabetic';
    if (pg === 1) {                                                                              // the clue: the Legendary Hero, a red keyhole on his chest
      scrib(-212, -128, 190, 14, 2311, 0.55);
      ctx.save(); ctx.translate(118, 112); ctx.strokeStyle = BRN; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(-86, -250, 172, 276, 6); ctx.stroke(); ctx.lineWidth = 1; ctx.beginPath(); ctx.roundRect(-80, -244, 160, 264, 4); ctx.stroke();
      ctx.translate(10, 0); ctx.scale(0.98, 0.98); cnHeroInk22(BRN);
      ctx.fillStyle = '#ff1a30'; ctx.beginPath(); ctx.arc(0, -126, 7.5, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(-3.5, -123); ctx.lineTo(3.5, -123); ctx.lineTo(6.5, -106); ctx.lineTo(-6.5, -106); ctx.closePath(); ctx.fill();
      const gg = ctx.createRadialGradient(0, -118, 2, 0, -118, 34); gg.addColorStop(0, 'rgba(255,60,80,0.55)'); gg.addColorStop(1, 'rgba(255,60,80,0)'); ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(0, -118, 34, 0, 7); ctx.fill(); ctx.restore(); }
    else if (pg === 2) {                                                                         // chapter I: barriers
      ctx.fillStyle = BRN; ctx.textAlign = 'center'; ctx.font = '400 124px Anton'; ctx.fillText('I', -118, 2); ctx.font = '400 38px Anton'; ctx.fillText('BARRIERS', -118, 56);
      ctx.strokeStyle = BRN; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-192, 72); ctx.lineTo(-44, 72); ctx.stroke(); scrib(-204, 94, 176, 3, 2321, 0.5); scrib(-204, -140, 176, 1, 2322, 0.5);
      ctx.save(); ctx.translate(118, 62); ctx.strokeStyle = BRN; ctx.fillStyle = 'rgba(43,28,18,0.14)'; ctx.lineWidth = 2.4;
      ctx.beginPath(); ctx.rect(-44, -34, 88, 54); ctx.rect(-66, -62, 22, 82); ctx.rect(44, -62, 22, 82); for (let i = -3; i <= 3; i += 2) ctx.rect(i * 11 - 5, -42, 10, 8); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-12, 20); ctx.lineTo(-12, -4); ctx.arc(0, -4, 12, PI, 0); ctx.lineTo(12, 20); ctx.fillStyle = BRN; ctx.fill(); ctx.beginPath(); ctx.moveTo(-104, 20); ctx.lineTo(104, 20); ctx.stroke();
      const gg = ctx.createRadialGradient(0, -20, 10, 0, -20, 124); gg.addColorStop(0, `rgba(120,70,255,${0.26 * ink})`); gg.addColorStop(1, 'rgba(120,70,255,0)'); ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(0, -20, 124, 0, 7); ctx.fill();
      const LEN = 330; ctx.setLineDash([LEN, LEN]); ctx.lineDashOffset = LEN * (1 - ink); ctx.strokeStyle = '#6a3cff'; ctx.lineWidth = 4.5; ctx.beginPath(); ctx.arc(0, 20, 98, PI, 2 * PI); ctx.stroke(); ctx.setLineDash([]);
      if (ink > 0.5) { const k = (ink - 0.5) * 2; ctx.strokeStyle = `rgba(106,60,255,${0.65 * k})`; ctx.lineWidth = 1.6; for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.ellipse(0, 20, 98 * Math.sin(i * PI / 8), 98, 0, PI, 2 * PI); ctx.stroke(); }
        for (let i = 1; i < 3; i++) { const an = i * PI / 6.5; ctx.beginPath(); ctx.moveTo(-98 * Math.cos(an), 20 - 98 * Math.sin(an)); ctx.lineTo(98 * Math.cos(an), 20 - 98 * Math.sin(an)); ctx.stroke(); } }
      ctx.restore(); scrib(26, -140, 186, 2, 2323, 0.5); }
    else if (pg >= 4 && typeof cnPage23 === 'function') cnPage23(pg, t, BRN, INK, scrib);                                   // Day 23: REALITY (4), the chapters with their seals opening (5)
    else if (pg === 3) {                                                                         // the chapters: I is open, three are locked
      ctx.fillStyle = BRN; ctx.textAlign = 'center'; ctx.font = '400 22px Anton'; ctx.fillText('CHAPTERS', -118, -116); ctx.strokeStyle = BRN; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-184, -104); ctx.lineTo(-52, -104); ctx.stroke();
      ctx.font = '400 88px Anton'; ctx.fillStyle = '#5a2fe0'; ctx.fillText('I', -118, -8); ctx.font = '400 34px Anton'; ctx.fillText('BARRIERS', -118, 34);
      ctx.strokeStyle = '#6a3cff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(-118, 108, 46, PI, 2 * PI); ctx.closePath(); ctx.fillStyle = 'rgba(106,60,255,0.18)'; ctx.fill(); ctx.stroke();
      ctx.save(); ctx.translate(-118, 136); ctx.rotate(-0.08); ctx.font = '400 20px Anton'; ctx.fillStyle = '#5a2fe0'; ctx.fillText('OPEN', 0, 0); ctx.restore();
      const gl = clamp(sv('bkGlint', 0));
      for (let i = 0; i < 3; i++) { const L = clamp(sv('bkL' + (i + 1), 0)), y = -98 + i * 98, [num, name, col] = CH22[i], shk = L > 0.01 && L < 0.99 ? Math.sin(L * 22) * 4 * (1 - L) : 0;
        ctx.save(); ctx.translate(shk, y);
        if (L > 0.01) { const hg = ctx.createRadialGradient(52, 0, 4, 52, 0, 70); hg.addColorStop(0, `rgba(${col},${0.5 * L})`); hg.addColorStop(1, `rgba(${col},0)`); ctx.fillStyle = hg; ctx.beginPath(); ctx.arc(52, 0, 70, 0, 7); ctx.fill(); }
        ctx.setLineDash([9, 5]); ctx.strokeStyle = INK; ctx.lineWidth = 7; for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(12, s * 30); ctx.lineTo(224, -s * 30); ctx.stroke(); }
        ctx.strokeStyle = '#9a9aa6'; ctx.lineWidth = 3.4; for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(12, s * 30); ctx.lineTo(224, -s * 30); ctx.stroke(); } ctx.setLineDash([]);
        ctx.textAlign = 'left'; ctx.font = '400 34px Anton'; ctx.lineWidth = 8; ctx.strokeStyle = L > 0.01 ? INK : '#f3ead0'; ctx.strokeText(name, 92, 14); ctx.fillStyle = L > 0.01 ? `rgb(${col})` : BRN; ctx.fillText(name, 92, 14);
        ctx.font = '400 15px Anton'; ctx.lineWidth = 5; ctx.strokeStyle = '#f3ead0'; ctx.strokeText(num, 93, -22); ctx.fillStyle = 'rgba(43,28,18,0.8)'; ctx.fillText(num, 93, -22);
        ctx.beginPath(); for (let k = 0; k < 24; k++) { const an = k * PI / 12, r = k % 2 ? 31 : 27; k ? ctx.lineTo(52 + Math.cos(an) * r, Math.sin(an) * r) : ctx.moveTo(52 + r, 0); } ctx.closePath(); ctx.fillStyle = L > 0.01 ? `rgb(${col})` : '#7a1a22'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
        ctx.beginPath(); ctx.arc(52, 0, 19, 0, 7); ctx.strokeStyle = 'rgba(10,10,18,0.4)'; ctx.lineWidth = 2; ctx.stroke();
        const g2 = Math.sin(PI * clamp(gl * 2.2 - i * 0.6)); ctx.fillStyle = g2 > 0.02 ? `rgb(${lerp(10, 255, g2) | 0},${lerp(10, 38, g2) | 0},${lerp(18, 56, g2) | 0})` : INK;
        ctx.beginPath(); ctx.arc(52, -4, 7, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(48.5, -1); ctx.lineTo(55.5, -1); ctx.lineTo(58.5, 12); ctx.lineTo(45.5, 12); ctx.closePath(); ctx.fill();
        if (g2 > 0.02) { ctx.strokeStyle = `rgba(255,255,255,${g2})`; ctx.lineWidth = 2.4; const r = 30 * g2; ctx.beginPath(); ctx.moveTo(52 - r, 0); ctx.lineTo(52 + r, 0); ctx.moveTo(52, -r); ctx.lineTo(52, r); ctx.stroke(); }
        ctx.restore(); } }
    ctx.restore(); }
  if (flipping) { const x = 232 * Math.cos(PI * f), lift = 50 * Math.sin(PI * f);
    ctx.fillStyle = 'rgba(20,12,6,0.22)'; ctx.beginPath(); ctx.moveTo(0, -158); ctx.lineTo(x * 0.92, -162); ctx.lineTo(x * 0.92, 162); ctx.lineTo(0, 166); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(0, -158); ctx.quadraticCurveTo(x * 0.3, -180 - lift * 0.7, x, -164 - lift); ctx.lineTo(x, 160 - lift); ctx.quadraticCurveTo(x * 0.3, 146 - lift * 0.7, 0, 166); ctx.closePath();
    if (Math.abs(x) > 2) { const g = ctx.createLinearGradient(0, 0, x, 0); g.addColorStop(0, '#c9b98f'); g.addColorStop(1, f < 0.5 ? '#fbf4de' : '#e9dcb8'); ctx.fillStyle = g; ctx.fill(); } ctx.strokeStyle = INK; ctx.lineWidth = 2.5; ctx.stroke(); }
}
function cnSil22(t, a, key, warm) {                                                                   // Minus under the book, in its red light (his head and his ears, at the bottom of the picture)
  const IS0 = IS, X0 = ICX, Y0 = ICY, Z0 = ICZ, y = 1168 + 190 * (1 - eOut3(a)) + 5 * Math.sin(t * 1.7); IS = 330; ICX = 0; ICY = 0; ICZ = 0;
  ctx.save(); ctx.translate(0, y - vh / 2); dgMinus21([0, 0, 0], { t, a: 1, k: 1, f: 1, fly: 0, grin: 0.15, direct: 1, fxk: 0.25 }); ctx.restore(); IS = IS0; ICX = X0; ICY = Y0; ICZ = Z0;
  const g = ctx.createLinearGradient(0, 730, 0, vh); g.addColorStop(0, 'rgba(8,5,14,0)'); g.addColorStop(0.35, 'rgba(8,5,14,0.16)'); g.addColorStop(1, 'rgba(8,5,14,0.7)'); ctx.fillStyle = g; ctx.fillRect(0, 730, vw, vh - 730);
  glow16([vw / 2, 770], 280, warm ? '255,215,150' : '255,40,60', warm ? 0.2 : 0.14 + 0.2 * key);
}
function cnBook22(t) {
  const z = cam.z, bo = clamp(sv('bkO', 0)), key = clamp(sv('bkKey', 0.6)), sil = clamp(sv('bkSil', 0)), bx = vw / 2 - cam.x, by = 430 - cam.y, pulse = 0.5 + 0.5 * Math.sin(t * 5.2);
  const bg = ctx.createRadialGradient(bx, by, 20, bx, by, 640); bg.addColorStop(0, bo > 0.5 ? '#3a2a5a' : '#2c1236'); bg.addColorStop(0.55, '#0d0816'); bg.addColorStop(1, '#030208'); ctx.fillStyle = bg; ctx.fillRect(0, 0, vw, vh);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 46; i++) { const u = (t * (0.03 + 0.05 * hash(i, 2281)) + hash(i, 2282)) % 1, x = (hash(i, 2283) * 700 - 80) + 30 * Math.sin(t * 0.7 + i), y = vh * 1.05 - u * vh * 1.15, r = 1 + 2.4 * hash(i, 2284);
    ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = i % 3 ? `rgba(255,90,70,${0.35 * Math.sin(PI * u)})` : `rgba(180,130,255,${0.4 * Math.sin(PI * u)})`; ctx.fill(); } ctx.restore();
  if (bo > 0.5) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(bx, by); for (let i = 0; i < 14; i++) { const an = -PI / 2 + (i - 6.5) * 0.2 + 0.03 * Math.sin(t * 1.3 + i), L = 720, w = 0.035 + 0.03 * hash(i, 2291), g = ctx.createLinearGradient(0, 0, Math.cos(an) * L, Math.sin(an) * L);
      g.addColorStop(0, `rgba(255,235,190,${0.16 + 0.05 * Math.sin(t * 3 + i)})`); g.addColorStop(1, 'rgba(180,130,255,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(an - w) * L, Math.sin(an - w) * L); ctx.lineTo(Math.cos(an + w) * L, Math.sin(an + w) * L); ctx.closePath(); ctx.fill(); } ctx.restore(); }
  ctx.save(); ctx.translate(bx, by + 6 * Math.sin(t * 1.3)); ctx.scale(z, z); ctx.rotate((bo > 0.5 ? 0 : -0.06) + 0.018 * Math.sin(t * 0.9)); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  if (bo <= 0.5) cnBookClosed22(t, key, clamp(sv('bkTurn', 0)), clamp(sv('bkCrk', 0)), clamp(sv('bkRune', 0)), pulse); else cnBookOpen22(t);
  ctx.restore();
  if (sil > 0.01) cnSil22(t, sil, key, bo > 0.5);
}
function cnArrow22(t) {
  const z = cam.z, az = clamp(sv('arZ', 0)), INK = '#0a0a12';
  const g = ctx.createLinearGradient(0, 0, 0, vh); g.addColorStop(0, '#050824'); g.addColorStop(0.55, '#1b2360'); g.addColorStop(1, '#2a2a66'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh);
  ctx.lineCap = 'round';
  for (let i = 0; i < 70; i++) { const sp = 300 + 900 * hash(i, 2331), x = vw + 80 - ((t * sp + hash(i, 2332) * 900) % (vw + 260)), y = hash(i, 2333) * vh, L = 20 + sp * 0.09; ctx.strokeStyle = `rgba(225,232,255,${0.25 + 0.5 * hash(i, 2334)})`; ctx.lineWidth = 1 + hash(i, 2335); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + L, y - L * 0.12); ctx.stroke(); }
  for (let i = 0; i < 6; i++) { const sp = 500 + 260 * i, w = 260 + 120 * hash(i, 2341), x = vw + w - ((t * sp + hash(i, 2342) * 1400) % (vw + 2 * w + 300)), y = 120 + 130 * i + 40 * hash(i, 2343); ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12); ctx.scale(1, 0.16); const cg = ctx.createRadialGradient(0, 0, 0, 0, 0, w); cg.addColorStop(0, 'rgba(20,24,70,0.85)'); cg.addColorStop(1, 'rgba(20,24,70,0)'); ctx.fillStyle = cg; ctx.beginPath(); ctx.arc(0, 0, w, 0, 7); ctx.fill(); ctx.restore(); }
  const dc = [vw * 0.8 + 30 * (1 - az), vh * 0.68 - 10 * az], dr = 28 + 170 * az * az; glow16([dc[0], dc[1] - dr * 0.4], dr * 2.4, '150,100,255', 0.45);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const dg = ctx.createRadialGradient(dc[0], dc[1] - dr * 0.3, dr * 0.1, dc[0], dc[1], dr); dg.addColorStop(0, 'rgba(140,80,255,0.08)'); dg.addColorStop(0.75, 'rgba(150,90,255,0.25)'); dg.addColorStop(1, 'rgba(215,170,255,0.6)');
  ctx.beginPath(); ctx.arc(dc[0], dc[1], dr, PI, 2 * PI); ctx.ellipse(dc[0], dc[1], dr, dr * 0.22, 0, 0, PI); ctx.closePath(); ctx.fillStyle = dg; ctx.fill(); ctx.strokeStyle = 'rgba(240,225,255,0.9)'; ctx.lineWidth = 1.5 + 1.5 * az; ctx.stroke();
  ctx.strokeStyle = 'rgba(210,180,255,0.4)'; ctx.lineWidth = 1; for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.ellipse(dc[0], dc[1], dr * Math.sin(i * PI / 8), dr, 0, PI, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.ellipse(dc[0], dc[1] - dr * Math.sin(i * PI / 8), dr * Math.cos(i * PI / 8), dr * 0.22 * Math.cos(i * PI / 8), 0, 0, PI); ctx.stroke(); } ctx.restore();
  ctx.fillStyle = '#080a1e'; ctx.beginPath(); ctx.moveTo(-10, vh); ctx.lineTo(-10, dc[1] + 30); ctx.quadraticCurveTo(vw * 0.5, dc[1] - 6, vw + 10, dc[1] + 16); ctx.lineTo(vw + 10, vh); ctx.closePath(); ctx.fill();                               // the dark land under it
  const fr = Math.floor(t * 30), ax = vw * 0.42 + (hash(fr, 2351) - 0.5) * 5 - cam.x, ay = vh * 0.44 + (hash(fr, 2352) - 0.5) * 5 + 8 * Math.sin(t * 6) - cam.y;
  ctx.save(); ctx.translate(ax, ay); ctx.rotate(0.2); ctx.scale(z, z); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 9; i++) { const y = (hash(i, 2361) - 0.5) * 34, L = 300 + 500 * hash(i, 2362), x0 = -150 - ((t * 900 + hash(i, 2363) * 300) % 200), lg = ctx.createLinearGradient(x0 - L, 0, x0, 0); lg.addColorStop(0, 'rgba(255,200,90,0)'); lg.addColorStop(1, `rgba(255,225,150,${0.35 + 0.4 * hash(i, 2364)})`); ctx.strokeStyle = lg; ctx.lineWidth = 2 + 4 * hash(i, 2365); ctx.beginPath(); ctx.moveTo(x0 - L, y); ctx.lineTo(x0, y); ctx.stroke(); } ctx.restore();
  glow16([150, 0], 120, '255,215,130', 0.7); glow16([0, 0], 260, '255,200,100', 0.22);
  ctx.strokeStyle = INK; ctx.lineWidth = 15; ctx.beginPath(); ctx.moveTo(-190, 0); ctx.lineTo(120, 0); ctx.stroke(); const sg = ctx.createLinearGradient(-190, 0, 120, 0); sg.addColorStop(0, '#b8862a'); sg.addColorStop(1, '#fff0b8'); ctx.strokeStyle = sg; ctx.lineWidth = 8; ctx.stroke();
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(-196, 0); ctx.lineTo(-236, s * 30); ctx.lineTo(-176, s * 30); ctx.lineTo(-140, 0); ctx.closePath(); ctx.fillStyle = s < 0 ? '#f4f0e6' : '#d8d2c2'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(196, 0); ctx.lineTo(112, -34); ctx.lineTo(128, 0); ctx.lineTo(112, 34); ctx.closePath(); ctx.fillStyle = '#fffbe6'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.stroke();
  ctx.restore();
}
function cnCutIn22(t, over) {
  const u = clamp(sv('ciU', 1)), e = eOutBack(u, 1.1), INK = '#0a0a12', A = over == null ? 1 : clamp(over);
  ctx.fillStyle = over == null ? '#05040c' : `rgba(5,4,12,${0.66 * A})`; ctx.fillRect(0, 0, vw, vh);
  const sl = (1 - eOut3(clamp(u * 1.6))) * (vw + 60), band = () => { ctx.beginPath(); ctx.moveTo(-20 + sl, 388); ctx.lineTo(vw + 20 + sl, 270); ctx.lineTo(vw + 20 + sl, 640); ctx.lineTo(-20 + sl, 758); ctx.closePath(); };
  ctx.save(); ctx.globalAlpha = A; band(); ctx.clip();
  const g = ctx.createLinearGradient(0, 300, vw, 720); g.addColorStop(0, '#2a1470'); g.addColorStop(0.5, '#6a2ad0'); g.addColorStop(1, '#c0307a'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh);
  ctx.save(); ctx.rotate(-0.2); for (let i = 0; i < 44; i++) { const sp = 700 + 1500 * hash(i, 2371), L = 120 + 300 * hash(i, 2372), x = vw + 400 - ((t * sp + hash(i, 2373) * 1500) % (vw + 900)), y = 250 + hash(i, 2374) * 720; ctx.fillStyle = `rgba(255,255,255,${0.1 + 0.3 * hash(i, 2375)})`; ctx.fillRect(x, y, L, 1.5 + 5 * hash(i, 2376)); } ctx.restore();
  const mx = lerp(vw + 300, vw * 0.5, e), my = 700, IS0 = IS, X0 = ICX, Y0 = ICY, Z0 = ICZ; IS = 290; ICX = 0; ICY = 0; ICZ = 0;
  ctx.save(); ctx.translate(mx - vw / 2, my - vh / 2); dgMinus21([0, 0, 0], { t, a: 1, k: 1, f: -1, fly: 1, grin: 1, book: 1, bookOpen: 1, cast: 1, direct: 1, fxk: 0.3 }); ctx.restore(); IS = IS0; ICX = X0; ICY = Y0; ICZ = Z0;
  ctx.restore();
  ctx.save(); ctx.globalAlpha = A; band(); ctx.lineJoin = 'round'; ctx.strokeStyle = INK; ctx.lineWidth = 12; ctx.stroke(); ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 5; ctx.stroke(); ctx.restore();
}
function dgCine22(t) {
  const m = Math.round(sv('cn22', 0)); ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  if (m === 1) cnBook22(t); else if (m === 2) cnArrow22(t); else if (m === 3) cnCutIn22(t);
  ctx.restore();
}
