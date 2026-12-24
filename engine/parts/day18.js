// =================================================================== Day 18 additions (16 Nov 2026)
// THE SHADOW CLAN (top comment, @its__shivansh_here, "day 15 of asking"): shadows that leave the feet of the villagers at night, a leader on the roofs,
// two seconds (@bynrapz, @zak5him), an advisor (@jeppie1604). First mission: the Black Forest, the camp of the dark elves, under the sleeping beasts.
// At dawn every shadow comes home, and one villager has no shadow.
// ST keys: built18 · cage18 (0..1 the empty cage in the camp: the hidden clue) · sleep16 / eye16 (see day16.js) · dawn18 (0..1 long shadows of dawn)
// Units: shade (k rise face moving) · shadowlord (hero 1 leader · 2 second · 3 advisor, k, face, blade) · walker (a villager with its long dawn shadow, noshadow 1)
let D18 = null;
function day18Data() {
  if (!D18) return;
  const d17 = C3.day17_count || 0;
  for (const h of H3) if (d17 && h.n - 5000 >= d17) { h.day = 18; h.k18 = h.n - 5000 - d17; }
  if (D16) D16.clear = (D16.clear || []).concat(D18.clear || []);
}
function drawGround18(t, box) {
  if (!D18) return;
  const [x, y] = D18.camp; if (!inBox(x, y, box, 400)) return;
  ell(x, y, 270, 160); fs('rgba(26,20,36,0.9)'); ell(x, y + 10, 200, 112); fs('rgba(40,30,52,0.85)');
  for (let k = 0; k < 40; k++) { const a = hash(k, 1801) * 6.28, r = Math.sqrt(hash(k, 1802)) * 220; ell(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.58, 10 + 10 * hash(k, 1803), 4 + 3 * hash(k, 1804)); fs('rgba(60,44,80,0.5)'); }
  ell(x, y + 20, 26, 12); fs('#120c18', '#3a2a50', 2);                                                        // the fire pit
}
function draws18(box, draw) {
  if (!D18) return; const [x, y] = D18.camp;
  if (inBox(x, y, box, 400)) { for (let k = 0; k < 7; k++) { const a = -PI * 0.92 + k / 6 * PI * 0.84, tx = x + Math.cos(a) * 170, ty = y + Math.sin(a) * 96; draw.push([ty, 44, { tent: [tx, ty, k] }]); }
    draw.push([y + 20, 44, 'fire']); draw.push([y + 70, 44, 'cage']); for (const [dx, dy] of [[-120, 60], [130, 50], [-40, -80], [80, -70]]) draw.push([y + dy, 44, { lamp: [x + dx, y + dy] }]); }
}
function drawPart18(o, t) {
  const [x, y] = D18.camp;
  if (o.tent) { const [tx, ty, k] = o.tent, w = 46 + 10 * hash(k, 1805), h = 62 + 14 * hash(k, 1806), tp = LF15(tx, ty, h);
    ell(tx + 6, ty + 4, w * 1.1, w * 0.36); fs('rgba(0,0,0,0.4)');
    poly([[tx - w, ty], [tx + w, ty], tp]); fs('#1c1528', '#3c2c56', 1.4); poly([[tx - w, ty], [tx - w * 0.1, ty], tp]); fs('#2a2038');
    poly([[tx - 9, ty], [tx + 9, ty], [tp[0], tp[1] + h * 0.45]]); fs('#07050a'); line([tp, [tp[0] - 8, tp[1] - 14]], '#3c2c56', 2); line([tp, [tp[0] + 8, tp[1] - 14]], '#3c2c56', 2); return; }
  if (o === 'fire') { const p = [x, y + 16], f = 0.8 + 0.2 * Math.sin(t * 9); for (let k = 0; k < 5; k++) { const u = (t * 1.3 + k / 5) % 1; ell(p[0] + Math.sin(t * 5 + k) * 4, p[1] - 8 - u * 26, 9 * (1 - u), 12 * (1 - u)); fs(`rgba(${170 - 40 * u},${90 - 40 * u},255,${0.8 * (1 - u)})`); }
    glow16(p, 46, '150,80,255', 0.3 * f); addLightP(p, 130, [0.65, 0.4, 1], 0.55 * f); return; }
  if (o === 'cage') { const c = clamp(sv('cage18', 0)); if (c <= 0) return; const cx = x + 150, cy = y + 70; ctx.save(); ctx.globalAlpha = c;                       // the hidden clue: an empty cage, its door open
    const tp = LF15(cx, cy, 44); ell(cx, cy, 20, 8); fs('rgba(10,8,14,0.8)', '#8a86a0', 1.4);
    for (let k = 0; k < 9; k++) { const a = PI * (0.1 + k / 8 * 0.8) + PI, bx = cx + Math.cos(a) * 20, by = cy + Math.sin(a) * 8; line([[bx, by], [bx, by - 44]], '#9a96b0', 1.6); }
    ell(tp[0], tp[1], 20, 8); fs(null, '#9a96b0', 1.6); line([[cx + 14, cy + 5], [cx + 34, cy + 12], [cx + 34, cy - 32], [tp[0] + 14, tp[1] + 5]], '#9a96b0', 1.6);
    line([[cx + 20, cy + 12], [cx + 30, cy + 22], [cx + 36, cy + 20]], '#6a6680', 1.2); ctx.restore(); return; }
  if (o.lamp) { const [lx, ly] = o.lamp, tp = LF15(lx, ly, 40), f = 0.75 + 0.25 * Math.sin(t * 2.5 + lx); line([[lx, ly], tp], '#0e0a14', 3); ell(tp[0], tp[1] + 6, 4.6, 6); fs(`rgba(200,130,255,${f})`, '#1c1626', 1); glow16([tp[0], tp[1] + 6], 22, '170,90,255', 0.4 * f); addLightP([tp[0], tp[1] + 6], 70, [0.7, 0.4, 1], 0.5 * f); }
}
function smoke18(x, y, t, i, n, r, a) {                                                 // wisps of black smoke rising
  for (let k = 0; k < n; k++) { const u = (t * 0.55 + hash(k, i * 7 + 1812)) % 1, dx = (hash(k, i + 1813) - 0.5) * r * 2 + Math.sin(t * 2 + k) * r * 0.3; ell(x + dx, y - u * r * 3.2, r * (0.35 + 0.5 * u), r * (0.3 + 0.4 * u)); fs(`rgba(10,6,18,${a * (1 - u)})`); }
}
function shade18(x, y, t, i, e) {                                                        // a shadow: flat and alive on the ground (rise 0), a figure of smoke standing up (rise 1)
  const K = e.k || 1.15, f = face16(e), r = clamp(e.rise ?? 0), mv = e.moving ? 1 : 0, ph = t * 9 + hash(i, 1811) * 6.28, a = e.alpha ?? 0.9;
  ctx.save(); ctx.globalAlpha = a;
  if (r < 0.98) {                                                                         // flat: a body of ink with ragged edges, arms and legs moving, a violet rim
    const L = 15 * K * (1 - r), s = mv ? Math.sin(ph) : 0; ctx.save(); ctx.translate(x, y); ctx.scale(-f, 0.42);
    const ink = 'rgba(6,3,12,0.92)'; ctx.fillStyle = ink; ctx.strokeStyle = ink; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(0, -1.6 * K); ctx.quadraticCurveTo(L * 0.4, -2.8 * K, L * 0.78, -1.8 * K); ctx.lineTo(L * 0.8, 1.8 * K); ctx.quadraticCurveTo(L * 0.4, 2.8 * K, 0, 1.6 * K); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.ellipse(L * 0.93, 0, 2.6 * K, 2.3 * K, 0, 0, 2 * PI); ctx.fill();
    ctx.lineWidth = 1.5 * K; for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(L * 0.72, sd * 1.6 * K); ctx.lineTo(L * (0.5 + 0.1 * s * sd), sd * (5 + 1.2 * s * sd) * K); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(L * 0.05, sd * 1.2 * K); ctx.lineTo(-L * 0.2 + s * sd * 2 * K, sd * 2.6 * K); ctx.stroke(); }
    ctx.globalAlpha *= 0.5; for (let k = 0; k < 6; k++) { const u = (k + 0.5) / 6, w = Math.sin(t * 6 + k * 1.7 + i) * 0.6 * K; ctx.beginPath(); ctx.ellipse(u * L * 0.8, (k % 2 ? 1 : -1) * (2.2 * K + w), 1.1 * K, 0.7 * K, 0, 0, 2 * PI); ctx.fill(); }
    ctx.restore(); smoke18(x - f * L * 0.4, y - L * 0.1, t, i, 3, 2 * K, 0.35 * (1 - r)); }
  if (r > 0.02) { const Q = F16(x, y, K, f), h = r, s = mv ? Math.sin(ph) : 0, wob = Math.sin(t * 3 + i) * 0.5, INK = 'rgba(5,3,10,0.97)', RIM = 'rgba(150,110,235,0.7)';
    const sh = Q(0, 8.4 * h + wob * 0.15), hd = Q(0.4, 11.2 * h);
    for (let k = 0; k < 6; k++) { const u = (t * 0.8 + k / 6 + hash(i, k)) % 1, p = Q((hash(k, i + 1814) - 0.5) * 6, u * 3 * h); ell(p[0], p[1], (1.6 - u) * K, (1.2 - u * 0.8) * K); fs(`rgba(6,3,12,${0.6 * (1 - u)})`); }                    // the smoke at its feet
    ctx.beginPath(); const b0 = Q(-3.2 - s * 0.6, 0.6), b1 = Q(3.2 + s * 0.6, 0.6); ctx.moveTo(b0[0], b0[1]);
    for (let k = 1; k < 7; k++) { const u = k / 7, p = Q(lerp(-3.2, 3.2, u), 0.6 + (k % 2 ? 1.6 : 0) + Math.sin(t * 7 + k) * 0.4); ctx.lineTo(p[0], p[1]); }                // ragged hem made of smoke
    ctx.lineTo(b1[0], b1[1]); ctx.lineTo(sh[0] + 2.4 * K, sh[1]); ctx.quadraticCurveTo(sh[0], sh[1] - 1 * K, sh[0] - 2.4 * K, sh[1]); ctx.closePath(); fs(INK, RIM, 0.5 * K);
    line([[sh[0] + f * 0.4 * K, sh[1] + 1 * K], Q(0.6, 3)], 'rgba(120,80,210,0.35)', 0.4 * K); line([[sh[0] - f * 0.8 * K, sh[1] + 1.4 * K], Q(-1.2, 2.6)], 'rgba(120,80,210,0.3)', 0.4 * K);   // violet veins
    for (const sd of [-1, 1]) { const a0 = [sh[0] + sd * 2 * K, sh[1] + 0.6 * K], a1 = Q(sd * (3.6 + 0.4 * wob), 4.6 * h + s * sd * 0.8), a2 = Q(sd * 3.2, 2.8 * h); line([a0, a1, a2], INK, 1.2 * K); ell(a2[0], a2[1], 0.8 * K, 0.6 * K); fs(INK); }
    ctx.beginPath(); ctx.moveTo(hd[0] - 2.6 * K, hd[1] + 2 * K); ctx.quadraticCurveTo(hd[0] - 3 * K, hd[1] - 3.2 * K, hd[0] - f * 0.4 * K, hd[1] - 3.6 * K * h); ctx.quadraticCurveTo(hd[0] + 3 * K, hd[1] - 2.6 * K, hd[0] + 2.6 * K, hd[1] + 2 * K); ctx.closePath(); fs(INK, RIM, 0.5 * K);    // a hood of smoke
    ell(hd[0] + f * 0.6 * K, hd[1] + 0.2 * K, 1.8 * K, 1.5 * K); fs('#000000');
    if (h > 0.55) for (const sd of [0, 1]) { const ey = [hd[0] + f * (0.1 + sd * 1.2) * K, hd[1]]; ell(ey[0], ey[1], 0.5 * K, 0.24 * K, f * 0.2); fs('rgba(235,225,255,1)'); glow16(ey, 2.6 * K, '200,170,255', 0.55); }
    smoke18(hd[0], hd[1] - 2 * K, t, i, 4, 1.4 * K, 0.4); }
  ctx.restore(); return true;
}
function lord18(x, y, t, i, e) {                                                         // 1 the leader (red scarf, two daggers) · 2 a second (grey scarf, a long blade on the back) · 3 the advisor (a scroll, a little lantern)
  const K = e.k || 1.4, f = face16(e), hero = e.hero || 1, z = e.z || 0, Q = F16(x, y, K, f, z), wv = Math.sin(t * 3 + i), wv2 = Math.sin(t * 4.4 + i * 2), mv = e.moving ? 1 : 0, s = mv ? Math.sin(t * 9 + i) : 0;
  const SC = hero === 1 ? [0.80, 0.10, 0.12] : hero === 2 ? [0.62, 0.64, 0.70] : [0.40, 0.32, 0.62], CL = '#120f19', CL2 = '#1f1a29', LE = '#3a2a1e', MET = '#c9ccd6', RIM = 'rgba(130,110,190,0.6)';
  ell(x, y + 0.6 - z * 0.7, 4.8 * K, 1.9 * K); fs('rgba(0,0,0,0.5)');
  const top = 8, sh = Q(0, top), hd = Q(0.6, top + 2.9);
  // cape, tattered, in the wind
  ctx.beginPath(); const c0 = [sh[0] - f * 1.6 * K, sh[1] - 0.2 * K]; ctx.moveTo(c0[0], c0[1]);
  const hem = []; for (let k = 0; k <= 6; k++) { const u = k / 6; hem.push(Q(-1.2 - u * (6.4 + 1.4 * wv) , 0.6 + u * (2.2 + wv) + (k % 2 ? 0.9 : 0))); }
  ctx.quadraticCurveTo(...Q(-5 - wv, 6), hem[6][0], hem[6][1]); for (let k = 5; k >= 0; k--) ctx.lineTo(hem[k][0], hem[k][1]); ctx.lineTo(...Q(1, 0.4)); ctx.closePath(); fs(CL, RIM, 0.5 * K);
  ctx.beginPath(); ctx.moveTo(hem[2][0], hem[2][1]); ctx.lineTo(hem[4][0], hem[4][1]); ctx.lineTo(...Q(-3.4, 3)); ctx.closePath(); fs(css(SC.map(v => v * 0.35)));                 // the lining
  if (hero === 2) { const b0 = Q(-2.4, 2.8), b1 = Q(2.6, 13); line([b0, b1], '#2a2230', 1.1 * K); line([Q(-1.8, 3.8), b1], MET, 0.6 * K); line([Q(1.4, 10.4), Q(3.4, 11.2)], '#6a5a2a', 0.8 * K); }
  // legs and boots
  for (const sd of [1, -1]) { const k0 = Q(sd * 1.1, 4), k1 = Q(sd * 1.2 + s * sd * 1.2, 2), k2 = Q(sd * 1.0 + s * sd * 2, 0); line([k0, k1, k2], CL2, 1.6 * K); line([k1, k2], LE, 1.7 * K); ell(k2[0] + f * 0.7 * K, k2[1], 1.2 * K, 0.6 * K); fs('#1a120c'); line([[k1[0] - 0.8 * K, k1[1] + 0.6 * K], [k1[0] + 0.8 * K, k1[1] + 0.2 * K]], '#5a4430', 0.4 * K); }
  // body, coat, straps, belt with knives
  poly([Q(-2.6, 3.4), Q(2.6, 3.4), [sh[0] + 2.3 * K, sh[1]], [sh[0] - 2.3 * K, sh[1]]]); fs(CL2, RIM, 0.5 * K);
  poly([Q(-2.8, 3.6), Q(2.8, 3.6), Q(3.2, 1.4), Q(0.4, 2.2), Q(-3.2, 1.4)]); fs(CL, RIM, 0.4 * K);                                               // coat skirt
  line([[sh[0] - f * 2 * K, sh[1] + 0.6 * K], Q(f * 2.2, 4)], LE, 0.7 * K); line([[sh[0] + f * 2 * K, sh[1] + 0.6 * K], Q(-f * 2.2, 4)], LE, 0.5 * K);
  line([Q(-2.6, 4), Q(2.6, 4)], LE, 0.9 * K); ell(...Q(0, 4), 0.6 * K, 0.5 * K); fs('#b89a4a');
  for (const k of [-1.8, -0.9, 1.4]) { const p = Q(k, 4.2); line([p, [p[0], p[1] + 1.6 * K]], MET, 0.4 * K); ell(p[0], p[1], 0.35 * K, 0.35 * K); fs('#2a1e14'); }
  // arms with bracers; daggers / scroll
  const arm = (sd, far) => { const s0 = [sh[0] + sd * 2.1 * K, sh[1] + 0.5 * K], el = Q(sd * 3.2, top - 2.6), hn = hero === 3 && sd > 0 ? Q(2.8, top - 2.2) : Q(sd * 2.9 + (sd > 0 ? 0.8 : 0), top - 4.6);
    line([s0, el, hn], far ? CL : CL2, 1.3 * K); line([[lerp(el[0], hn[0], 0.3), lerp(el[1], hn[1], 0.3)], [lerp(el[0], hn[0], 0.8), lerp(el[1], hn[1], 0.8)]], LE, 1.4 * K); line([[lerp(el[0], hn[0], 0.5) - 0.6 * K, lerp(el[1], hn[1], 0.5)], [lerp(el[0], hn[0], 0.5) + 0.6 * K, lerp(el[1], hn[1], 0.5)]], MET, 0.3 * K);
    ell(hn[0], hn[1], 0.65 * K, 0.6 * K); fs('#2a2026'); return hn; };
  const hb = arm(-1, true), hf = arm(1, false);
  const dag = (hn, dir) => { if (e.blade === 0) return; const tip = [hn[0] + f * dir * 0.6 * K, hn[1] + 3.8 * K], g0 = [hn[0] - 0.9 * K, hn[1] + 0.3 * K], g1 = [hn[0] + 0.9 * K, hn[1] + 0.3 * K];
    poly([[hn[0] - 0.35 * K, hn[1] + 0.4 * K], [hn[0] + 0.35 * K, hn[1] + 0.4 * K], tip]); fs(MET, '#4a4e5a', 0.2 * K); line([g0, g1], '#8a7a4a', 0.4 * K);
    if (Math.sin(t * 1.3 + i + dir) > 0.92) glow16([lerp(hn[0], tip[0], 0.6), lerp(hn[1], tip[1], 0.6)], 3.2 * K, '255,255,255', 0.8); };
  if (hero === 1) { dag(hb, -1); dag(hf, 1); } else if (hero === 3) { ctx.save(); ctx.translate(hf[0], hf[1]); ell(0, 0, 1.3 * K, 2.6 * K); fs('#e8dcb8', '#5a4a2a', 0.3 * K); line([[-1.2 * K, -2.4 * K], [1.2 * K, -2.4 * K]], '#8a6a3a', 0.6 * K); line([[-1.2 * K, 2.4 * K], [1.2 * K, 2.4 * K]], '#8a6a3a', 0.6 * K); ctx.restore();
    const lp = [hb[0], hb[1] + 1.8 * K], fl = 0.8 + 0.2 * Math.sin(t * 7); line([hb, lp], '#2a2026', 0.3 * K); ell(lp[0], lp[1], 0.8 * K, 1 * K); fs(`rgba(255,200,110,${fl})`, '#2a2026', 0.2 * K); glow16(lp, 6 * K, '255,190,100', 0.5 * fl); addLightP(lp, 26, [1, 0.75, 0.4], 0.6 * fl); }
  else dag(hf, 1);
  // scarf and hood
  poly([[sh[0] - 2.4 * K, sh[1] - 0.4 * K], [sh[0] + 2.4 * K, sh[1] - 0.4 * K], [sh[0] + 1.6 * K, sh[1] + 1.4 * K], [sh[0] - f * 0.6 * K, sh[1] + 2.2 * K], [sh[0] - 1.8 * K, sh[1] + 1.2 * K]]); fs(css(SC), css(SC.map(v => v * 0.45)), 0.4 * K);
  for (const [lx, ly, ph2] of [[-5.6, 0.4, 0], [-4.8, -0.9, 1.4]]) { const a0 = [sh[0] - f * 1.4 * K, sh[1] + 0.4 * K], a1 = Q(lx - wv2 * 0.8, top + ly + wv2 * 0.5 + Math.sin(t * 5 + ph2) * 0.4), a2 = Q(lx - 1.4 - wv2, top + ly - 0.4 + Math.sin(t * 6 + ph2) * 0.6);
    poly([a0, a1, a2, [a0[0], a0[1] + 0.9 * K]]); fs(css(SC.map(v => v * 0.9)), css(SC.map(v => v * 0.4)), 0.3 * K); }
  ctx.beginPath(); ctx.moveTo(hd[0] - 2.7 * K, hd[1] + 2.4 * K); ctx.quadraticCurveTo(hd[0] - 3.2 * K, hd[1] - 2.6 * K, hd[0] - f * 1.2 * K, hd[1] - 3.4 * K); ctx.quadraticCurveTo(hd[0] + 3.2 * K, hd[1] - 2.8 * K, hd[0] + 2.7 * K, hd[1] + 2.4 * K); ctx.closePath(); fs(CL, RIM, 0.5 * K);
  line([[hd[0] - f * 2 * K, hd[1] - 2 * K], [hd[0] - f * 2.4 * K, hd[1] + 1.6 * K]], 'rgba(60,50,80,0.8)', 0.4 * K);                                                  // a fold of the hood
  ell(hd[0] + f * 0.8 * K, hd[1] + 0.2 * K, 1.9 * K, 1.8 * K); fs('#2c211c');
  poly([[hd[0] + f * (-0.6) * K, hd[1] + 0.5 * K], [hd[0] + f * 2.7 * K, hd[1] + 0.3 * K], [hd[0] + f * 2.2 * K, hd[1] + 2.2 * K], [hd[0] - f * 0.2 * K, hd[1] + 2.4 * K]]); fs(css(SC.map(v => v * 0.7)));   // the mask on the lower face
  const ey = [hd[0] + f * 1.5 * K, hd[1] - 0.2 * K]; ell(ey[0], ey[1], 0.45 * K, 0.26 * K); fs('rgba(250,245,235,1)'); ell(ey[0] + f * 0.15 * K, ey[1], 0.2 * K, 0.22 * K); fs('#1a1010');
  line([[ey[0] - f * 0.7 * K, ey[1] - 0.6 * K], [ey[0] + f * 0.6 * K, ey[1] - 0.4 * K]], '#0a0808', 0.35 * K);
  return true;
}
function darkelf18(x, y, t, i, e) {                                                      // a dark elf: grey-violet skin, long white hair, black armour with silver trims, a rune on the chest, a glaive
  const K = e.k || 1.45, f = face16(e), mv = e.moving ? 1 : 0, s = mv ? Math.sin(t * 8 + i) : 0, br = 0.2 * Math.sin(t * 1.8 + i), wv = Math.sin(t * 2.4 + i), look = e.look ? -1 : 1;
  const SKIN = '#8e84ac', SKIN2 = '#5a5076', HAIR = '#e4e0ee', AR = '#15121e', AR2 = '#221d2e', TR = '#8a86a6', VI = [0.78, 0.45, 1.0], Q = F16(x, y, K, f), ey = clamp(sv('deyes15', 1) * 2);
  ell(x + 0.6, y + 0.7, 5 * K, 2 * K); fs('rgba(0,0,0,0.55)');
  const top = 10.6, sh = Q(0, top + br), hd = Q(0.5, top + 3.6 + br);
  // cape: long, jagged hem, violet lining
  ctx.beginPath(); ctx.moveTo(sh[0] - f * 2 * K, sh[1]); const hem = []; for (let k = 0; k <= 8; k++) { const u = k / 8; hem.push(Q(-1.8 - u * (3.4 + 0.8 * wv), (k % 2 ? 1.2 : 0.2) + u * 0.6)); }
  ctx.lineTo(...Q(-6 - wv * 0.8, 3)); for (let k = 8; k >= 0; k--) ctx.lineTo(hem[k][0], hem[k][1]); ctx.lineTo(...Q(1.2, 1)); ctx.closePath(); fs('#0f0b16', 'rgba(150,90,220,0.7)', 0.5 * K);
  poly([Q(-5.4 - wv * 0.8, 3), hem[8], hem[5], Q(-3.4, 4)]); fs('#3a2458');
  // hair at the back, long to the waist
  ctx.beginPath(); ctx.moveTo(hd[0] - f * 1.6 * K, hd[1] - 1.6 * K); ctx.quadraticCurveTo(hd[0] - f * 4.4 * K, hd[1] + 3 * K, ...Q(-3.2 - wv * 0.5, top - 5)); ctx.lineTo(...Q(-1.4, top - 4.2)); ctx.quadraticCurveTo(hd[0] - f * 1 * K, hd[1] + 2 * K, hd[0] + f * 0.4 * K, hd[1] - 1.4 * K); ctx.closePath(); fs(HAIR, 'rgba(150,140,180,0.8)', 0.4 * K);
  for (let k = 0; k < 4; k++) line([[hd[0] - f * (1.4 + k * 0.5) * K, hd[1] + k * 0.6 * K], Q(-2.6 - k * 0.3 - wv * 0.5, top - 4.6 + k * 0.4)], 'rgba(170,160,200,0.7)', 0.25 * K);
  // glaive in the far hand
  if (e.weapon !== 'bow') { const g0 = Q(2.8, -0.2), g1 = Q(3.4, top + 8); line([g0, g1], '#0c0a12', 1.2 * K); line([g0, g1], '#5a4c70', 0.6 * K); for (let k = 1; k < 5; k++) { const p = [lerp(g0[0], g1[0], k / 5), lerp(g0[1], g1[1], k / 5)]; line([[p[0] - 0.4 * K, p[1]], [p[0] + 0.4 * K, p[1]]], TR, 0.3 * K); }
    ctx.beginPath(); ctx.moveTo(g1[0], g1[1]); ctx.quadraticCurveTo(g1[0] + f * 3.6 * K, g1[1] + 0.6 * K, g1[0] + f * 3 * K, g1[1] + 4.6 * K); ctx.quadraticCurveTo(g1[0] + f * 1.8 * K, g1[1] + 2 * K, g1[0], g1[1] + 2.4 * K); ctx.closePath(); fs('#d6d4e6', '#4a4660', 0.3 * K);
    ctx.beginPath(); ctx.moveTo(g1[0] + f * 0.6 * K, g1[1] + 0.8 * K); ctx.quadraticCurveTo(g1[0] + f * 3 * K, g1[1] + 1.2 * K, g1[0] + f * 2.8 * K, g1[1] + 3.8 * K); ctx.strokeStyle = `rgba(${VI.map(v => v * 255 | 0)},0.9)`; ctx.lineWidth = 0.3 * K; ctx.stroke();
    poly([[g1[0], g1[1]], [g1[0] - 0.5 * K, g1[1] - 2.4 * K], [g1[0] + 0.5 * K, g1[1] - 2.4 * K]]); fs('#d6d4e6'); glow16([g1[0] + f * 1.8 * K, g1[1] + 2 * K], 3 * K, '180,110,255', 0.25 * ey); }
  // legs: greaves, silver knee plates, pointed boots
  for (const sd of [1, -1]) { const k0 = Q(sd * 1.2, 5.6), k1 = Q(sd * 1.3 + s * sd * 1.3, 2.8), k2 = Q(sd * 1.1 + s * sd * 2.2, 0); line([k0, k1, k2], AR, 1.8 * K); line([k1, k2], AR2, 1.6 * K);
    poly([[k1[0] - 0.8 * K, k1[1] - 0.4 * K], [k1[0] + 0.8 * K, k1[1] - 0.4 * K], [k1[0], k1[1] + 1 * K]]); fs(TR); poly([[k2[0] - 0.7 * K, k2[1] - 0.6 * K], [k2[0] + f * 2.2 * K, k2[1] + 0.1 * K], [k2[0] - 0.6 * K, k2[1] + 0.4 * K]]); fs('#0c0a12', TR, 0.2 * K); }
  // body armour
  poly([Q(-2.2, 5.4), Q(2.2, 5.4), [sh[0] + 2.4 * K, sh[1]], [sh[0] - 2.4 * K, sh[1]]]); fs(AR, TR, 0.4 * K);
  poly([Q(-2.6, 5.8), Q(2.6, 5.8), Q(3, 3.2), Q(1, 4), Q(0, 2.8), Q(-1, 4), Q(-3, 3.2)]); fs(AR2, TR, 0.35 * K);                                             // the tassets
  line([Q(-2.3, 5.8), Q(2.3, 5.8)], '#0a0810', 0.8 * K); poly([Q(-0.6, 6.2), Q(0.6, 6.2), Q(0.4, 5.4), Q(-0.4, 5.4)]); fs(TR);
  line([Q(-1.6, top - 0.8), Q(0, top - 2.2), Q(1.6, top - 0.8)], TR, 0.35 * K); line([Q(-1.4, 7.2), Q(0, 6.6), Q(1.4, 7.2)], TR, 0.3 * K);
  { const rc = Q(0, top - 2.6); poly([[rc[0], rc[1] - 1 * K], [rc[0] + 0.6 * K, rc[1]], [rc[0], rc[1] + 1 * K], [rc[0] - 0.6 * K, rc[1]]]); fs(`rgba(200,130,255,${0.6 + 0.4 * ey})`); glow16(rc, 3 * K, '190,110,255', 0.5 * ey); }
  // near arm with bracer
  { const s0 = [sh[0] + f * 2 * K, sh[1] + 0.6 * K], el = Q(2.8, top - 3), hn = Q(2.9, top - 6.2); line([s0, el, hn], AR, 1.4 * K); line([[lerp(el[0], hn[0], 0.2), lerp(el[1], hn[1], 0.2)], [lerp(el[0], hn[0], 0.85), lerp(el[1], hn[1], 0.85)]], AR2, 1.5 * K);
    for (const u of [0.35, 0.65]) line([[lerp(el[0], hn[0], u) - 0.7 * K, lerp(el[1], hn[1], u)], [lerp(el[0], hn[0], u) + 0.7 * K, lerp(el[1], hn[1], u)]], TR, 0.25 * K); ell(hn[0], hn[1], 0.6 * K, 0.6 * K); fs(SKIN); }
  // pauldrons with three spikes
  for (const sd of [-1, 1]) { const c = [sh[0] + sd * 2.4 * K, sh[1] + 0.5 * K]; ell(c[0], c[1], 1.4 * K, 1.0 * K); fs(AR2, '#4a4560', 0.25 * K);
    for (let k = 0; k < 3; k++) poly([[c[0] + (k - 1) * 0.9 * K - 0.35 * K, c[1] - 0.6 * K], [c[0] + (k - 1) * 0.9 * K + 0.35 * K, c[1] - 0.6 * K], [c[0] + (k - 1) * 0.9 * K + sd * 0.9 * K, c[1] - (1.2 + (k === 1 ? 0.4 : 0)) * K]]); fs(AR, TR, 0.25 * K); }
  // head: face, ears swept back, eyes, circlet, front hair
  const fh = [hd[0] + f * look * 0.3 * K, hd[1]], ff = f * look;
  ell(fh[0], fh[1], 2.1 * K, 2.6 * K); fs(SKIN, SKIN2, 0.4 * K);
  poly([[fh[0] - ff * 1.4 * K, fh[1] - 0.2 * K], [fh[0] - ff * 6.2 * K, fh[1] - 2.8 * K], [fh[0] - ff * 1.6 * K, fh[1] + 1 * K]]); fs(SKIN, SKIN2, 0.3 * K); line([[fh[0] - ff * 2 * K, fh[1] + 0.1 * K], [fh[0] - ff * 5 * K, fh[1] - 2.1 * K]], SKIN2, 0.3 * K);
  ell(fh[0] - ff * 2.6 * K, fh[1] + 0.6 * K, 0.35 * K, 0.35 * K); fs(TR);
  line([[fh[0] + ff * 0.5 * K, fh[1] - 0.9 * K], [fh[0] + ff * 2 * K, fh[1] - 0.6 * K]], '#1c1626', 0.35 * K);
  { const e0 = [fh[0] + ff * 1.25 * K, fh[1] - 0.15 * K]; ell(e0[0], e0[1], 0.6 * K, 0.22 * K, -ff * 0.25); fs(`rgba(${210 + 40 * ey},${130 + 60 * ey},255,1)`); if (ey > 0.05) { glow16(e0, 1.6 * K, '200,120,255', 0.45 * ey); addLightP(e0, 10, [0.75, 0.45, 1], 0.3 * ey); } }
  line([[fh[0] + ff * 1.9 * K, fh[1] + 0.1 * K], [fh[0] + ff * 2.2 * K, fh[1] + 0.9 * K], [fh[0] + ff * 1.8 * K, fh[1] + 1 * K]], SKIN2, 0.3 * K); line([[fh[0] + ff * 1 * K, fh[1] + 1.7 * K], [fh[0] + ff * 1.8 * K, fh[1] + 1.6 * K]], '#2a1e36', 0.3 * K);
  ctx.beginPath(); ctx.ellipse(fh[0] - ff * 0.5 * K, fh[1] - 1.1 * K, 2.3 * K, 1.7 * K, 0, PI, 2 * PI); ctx.closePath(); fs(HAIR, 'rgba(150,140,180,0.8)', 0.3 * K);
  poly([[fh[0] + ff * 1.8 * K, fh[1] - 1.4 * K], [fh[0] + ff * 2.3 * K, fh[1] + 1.8 * K], [fh[0] + ff * 1.4 * K, fh[1] - 0.2 * K]]); fs(HAIR);
  line([[fh[0] - 2.3 * K, fh[1] - 1.3 * K], [fh[0] + 2.3 * K, fh[1] - 1.3 * K]], TR, 0.35 * K); { const g = [fh[0] + ff * 0.9 * K, fh[1] - 1.4 * K]; ell(g[0], g[1], 0.4 * K, 0.4 * K); fs('rgba(210,140,255,1)'); glow16(g, 1.2 * K, '200,120,255', 0.4); }
  return true;
}
function folk18(x, y, t, i, e) {                                                         // a villager with more detail: hair, hat, sleeves, an apron, something in the hands; a long shadow at dawn (noshadow 1: none)
  const K = e.k || 1.05, f = face16(e), mv = e.moving ? 1 : 0, s = mv ? Math.sin(t * 8 + i) : 0, bob = mv ? Math.abs(s) * 0.4 : 0.1 * Math.sin(t * 2 + i), Q = F16(x, y, K, f);
  const H = (k) => hash(i, 1820 + k), SK = ['#f1d2b8', '#d9a982', '#a8754e', '#6e4a32'][Math.floor(H(1) * 4)], TU = [[0.70, 0.25, 0.20], [0.24, 0.42, 0.66], [0.30, 0.52, 0.30], [0.62, 0.48, 0.22], [0.50, 0.32, 0.56], [0.80, 0.72, 0.52]][Math.floor(H(2) * 6)],
    HA = ['#3a2416', '#7a4a20', '#d8b060', '#1c1410', '#9a9090'][Math.floor(H(3) * 5)], hat = Math.floor(H(4) * 4), carry = Math.floor(H(5) * 4), skirt = H(6) > 0.5, L = 30 * K * clamp(sv('dawn18', 1));
  if (!e.noshadow) { ctx.save(); ctx.translate(x, y); ctx.globalAlpha = 0.5; ctx.fillStyle = '#100a14'; ctx.beginPath(); ctx.moveTo(-2.4 * K, 0); ctx.lineTo(2.4 * K, 0); ctx.lineTo(-L * 0.86 + 2 * K, -L * 0.42); ctx.lineTo(-L * 0.86 - 2 * K, -L * 0.42); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.ellipse(-L * 0.93, -L * 0.45, 2.6 * K, 2 * K, -0.45, 0, 2 * PI); ctx.fill(); ctx.restore();
    ell(x + 0.5, y + 0.5, 3.2 * K, 1.4 * K); fs('rgba(0,0,0,0.3)'); }
  const sh = Q(0, 7.4 + bob), hd = Q(0.4, 10 + bob);
  for (const sd of [1, -1]) { const a = Q(sd * 0.9, 3.4), b = Q(sd * 0.9 + s * sd * 1.6, 0); line([a, b], '#3a2c22', 1.2 * K); ell(b[0] + f * 0.5 * K, b[1], 0.9 * K, 0.45 * K); fs('#2a1c12'); }
  if (skirt) poly([Q(-2.6, 0.6), Q(2.6, 0.6), Q(1.8, 4.4), Q(-1.8, 4.4)]); else poly([Q(-1.8, 3), Q(1.8, 3), Q(1.8, 4.4), Q(-1.8, 4.4)]); fs(css(TU.map(v => v * 0.7)), 'rgba(40,30,20,0.6)', 0.3 * K);
  poly([Q(-2, 4), Q(2, 4), [sh[0] + 1.9 * K, sh[1]], [sh[0] - 1.9 * K, sh[1]]]); fs(css(TU), 'rgba(40,30,20,0.6)', 0.35 * K);
  line([Q(-1.9, 4.4), Q(1.9, 4.4)], '#4a3020', 0.6 * K);
  if (H(7) > 0.5) { poly([Q(-1.3, 6.4), Q(1.3, 6.4), Q(1.6, 2.2), Q(-1.6, 2.2)]); fs('rgba(236,228,206,0.95)', 'rgba(120,110,90,0.6)', 0.25 * K); }                // apron
  line([[sh[0] - 1.2 * K, sh[1] + 0.2 * K], [sh[0], sh[1] + 1 * K], [sh[0] + 1.2 * K, sh[1] + 0.2 * K]], 'rgba(255,255,255,0.4)', 0.3 * K);
  const hn = Q(2.6, 4.8 + s * 0.3); line([[sh[0] + f * 1.8 * K, sh[1] + 0.4 * K], hn], css(TU.map(v => v * 0.85)), 1.1 * K); ell(hn[0], hn[1], 0.55 * K, 0.55 * K); fs(SK);
  line([[sh[0] - f * 1.8 * K, sh[1] + 0.4 * K], Q(-2.4 - s * 0.6, 4.6)], css(TU.map(v => v * 0.75)), 1.1 * K);
  if (carry === 1) { ell(hn[0] + f * 0.6 * K, hn[1] + 1.2 * K, 1.8 * K, 1.2 * K); fs('#a07a40', '#5a4020', 0.3 * K); for (const c of ['#d03030', '#e0b030', '#60a040']) { ell(hn[0] + f * (0.6 + (c.charCodeAt(2) % 3 - 1) * 0.7) * K, hn[1] + 0.3 * K, 0.5 * K, 0.5 * K); fs(c); } }
  else if (carry === 2) { ell(hn[0] + f * 0.4 * K, hn[1] + 0.2 * K, 1.8 * K, 0.7 * K, f * 0.4); fs('#c88a40', '#7a4a1a', 0.3 * K); }
  else if (carry === 3) { const p = [hn[0], hn[1] + 1.4 * K]; line([hn, p], '#4a3a2a', 0.25 * K); poly([[p[0] - 1 * K, p[1] - 0.4 * K], [p[0] + 1 * K, p[1] - 0.4 * K], [p[0] + 0.8 * K, p[1] + 1.4 * K], [p[0] - 0.8 * K, p[1] + 1.4 * K]]); fs('#7a6a5a', '#3a2e22', 0.3 * K); }
  ell(hd[0], hd[1], 1.9 * K, 2.1 * K); fs(SK, 'rgba(80,50,30,0.7)', 0.3 * K);
  ctx.beginPath(); ctx.ellipse(hd[0] - f * 0.2 * K, hd[1] - 0.5 * K, 2.1 * K, 1.9 * K, 0, PI, 2 * PI); ctx.closePath(); fs(HA);
  if (H(8) > 0.6) poly([[hd[0] - f * 1.6 * K, hd[1] - 0.6 * K], [hd[0] - f * 2.4 * K, hd[1] + 2.6 * K], [hd[0] - f * 0.8 * K, hd[1] + 1.4 * K]]); fs(HA);
  ell(hd[0] + f * 1 * K, hd[1] + 0.1 * K, 0.28 * K, 0.32 * K); fs('#1c1410');
  if (e.hood) { ctx.beginPath(); ctx.moveTo(hd[0] - 2.6 * K, hd[1] + 2.4 * K); ctx.quadraticCurveTo(hd[0] - 3 * K, hd[1] - 3 * K, hd[0] - f * 0.8 * K, hd[1] - 3.4 * K); ctx.quadraticCurveTo(hd[0] + 3 * K, hd[1] - 2.6 * K, hd[0] + 2.6 * K, hd[1] + 2.4 * K); ctx.closePath(); fs('#3a3440', '#1a161e', 0.4 * K);
    ell(hd[0] + f * 0.8 * K, hd[1] + 0.3 * K, 1.7 * K, 1.7 * K); fs('#0c0a0e'); poly([[sh[0] - 2.2 * K, sh[1] - 0.3 * K], [sh[0] + 2.2 * K, sh[1] - 0.3 * K], Q(2.4, 0.4), Q(-2.4, 0.4)]); fs('rgba(58,52,64,0.92)', '#1a161e', 0.3 * K); return true; }
  if (hat === 1) { ell(hd[0], hd[1] - 1.5 * K, 3.2 * K, 0.9 * K); fs('#d8b860', '#8a6a2a', 0.3 * K); ell(hd[0], hd[1] - 2.1 * K, 1.6 * K, 1 * K); fs('#e0c070'); }
  else if (hat === 2) { ctx.beginPath(); ctx.ellipse(hd[0], hd[1] - 1.1 * K, 2.2 * K, 1.6 * K, 0, PI, 2 * PI); ctx.closePath(); fs('#6a3020'); }
  return true;
}
function unit18(kind, x, y, t, i, extra) {
  extra = extra || {}; i = Math.abs(Math.round(i));
  if (kind === 'shade') return shade18(x, y, t, i, extra);
  if (kind === 'shadowlord') return lord18(x, y, t, i, extra);
  if (kind === 'walker' || kind === 'folk') return folk18(x, y, t, i, extra);
  if (kind === 'darkelf') return darkelf18(x, y, t, i, extra);
  return false;
}
