// =================================================================== Day 14 additions (12 Nov 2026)
// The great tree chooses DENJI HEART as leader of the elf city (a leader, not a king): the heart of the tree lights vein by vein, a light
// comes down on a young elf, the elves kneel, the whole city lights up. The alliance: a road of lanterns from the city of the elves to the
// school of magic. The old elder leaves at night with the last page, and carries it north to the QUEEN of the elves on her throne of white roots.
// ST keys: veins14 0..1, heart14 0..1 (flare), beam14 0..1 (light travelling from the heart to Denji), chosen14 0..1 (Denji's aura),
//          kneel14 0..1, glow14 0..1 (the city lights up), lant14 0..1 (lanterns lit from both ends), smile14 0..1, qdark14 0..1 (silhouette),
//          qeyes14 0..1, qpage14 0..1 (the page in the Queen's hand)
let D14 = null;
const WHITE14 = [0.93, 0.95, 0.98], ICE14 = [0.62, 0.84, 1.0];
function day14Data() {
  if (!D14) return;
  const d13 = C3.day13_count || 0;
  for (const h of H3) if (d13 && h.n - 5000 >= d13) { h.day = 14; h.k14 = h.n - 5000 - d13; }
}
function glow14(p, r, col, a) { if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 2 * PI); ctx.fill(); ctx.restore(); }
function lantLit14(i) { const n = D14.lanterns.length, f = sv('lant14', 0); return f > 0 && Math.min(i, n - 1 - i) / (n / 2) < f; }
// ---------------------------------------------------------------- ground
function drawGround14(t, box) {
  if (!D14) return;
  const R = D14.road, mx = (box[0] + box[1]) / 2, my = (box[2] + box[3]) / 2;
  if (mx < 20000 && mx > 1500 && my < 400) {                                             // the road of lanterns (the new part: the ford -> the school)
    const part = R.slice(4);
    line(part, 'rgba(96,80,52,1)', 20); line(part, 'rgba(168,146,104,1)', 14); line(part, 'rgba(190,170,126,0.6)', 5);
    const f = sv('lant14', 0);                                                             // the lit part of the road glows (seen from far): from both ends to the middle
    if (f > 0) { const n = D14.lanterns.length, L = D14.lanterns, k = Math.max(1, Math.round(f * n / 2)), w = Math.max(5, 2.6 / sc);
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      for (const seg of [L.slice(0, k + 1), L.slice(Math.max(0, n - 1 - k))]) if (seg.length > 1) { line(seg, 'rgba(255,190,90,0.22)', w * 3); line(seg, 'rgba(255,226,150,0.55)', w); }
      ctx.restore(); }
    const n = D14.lanterns.length;
    D14.lanterns.forEach((l, i) => { if (!inBox(l[0], l[1], box, 120) || !lantLit14(i)) return; ell(l[0], l[1], 46, 34); fs('rgba(255,214,130,0.16)'); });
  }
  const E = D13 && D13.elfschool;
  if (E && inBox(E.x, E.y, box, 1200)) {                                                 // veins of light on the floor of the school of the elves
    const v = sv('veins14', 0), hf = sv('heart14', 0);
    if (v > 0) { const H = E.heart; ctx.save(); ctx.globalCompositeOperation = 'lighter';
      for (let k = 0; k < 28; k++) { const f = clamp(v * 28 - k * 0.9); if (f <= 0) continue; const a = hash(k, 1401) * 2 * PI, pts = [];
        for (let j = 0; j <= 14; j++) { const u = j / 14 * f, r = H.r + u * (E.r - H.r - 8), aa = a + Math.sin(u * 5 + k) * 0.12; pts.push([H.x + Math.cos(aa) * r, H.y + Math.sin(aa) * r * 0.86]); }
        line(pts, `rgba(120,255,200,${0.14 + 0.2 * hf})`, 3); line(pts, 'rgba(220,255,240,0.55)', 0.8); }
      for (const [rx, ry, r] of E.rings) { ell(rx, ry, r, r * 0.86); fs(null, `rgba(160,255,210,${0.3 * v})`, 1.6); }
      ctx.restore(); }
    const c = sv('chosen14', 0); if (c > 0) { const d = D14.denji; ctx.save(); ctx.globalCompositeOperation = 'lighter';
      for (const r of [20, 30]) { ell(d[0], d[1], r, r * 0.86); fs(null, `rgba(190,255,220,${0.6 * c})`, 1); }
      for (let k = 0; k < 8; k++) { const a = k / 8 * 2 * PI + t * 0.5; line([[d[0] + Math.cos(a) * 20, d[1] + Math.sin(a) * 17], [d[0] + Math.cos(a + 0.5) * 30, d[1] + Math.sin(a + 0.5) * 26]], `rgba(190,255,220,${0.5 * c})`, 0.7); }
      ctx.restore(); glow14(d, 60, '150,255,200', 0.25 * c); }
  }
  const T = D14.throne;
  if (inBox(T.x, T.y, box, 2600)) drawThroneFloor14(t, box);
}
// ---------------------------------------------------------------- tall things
function draws14(box, draw) {
  if (!D14) return;
  D14.lanterns.forEach((l, i) => { if (inBox(l[0], l[1], box, 80)) draw.push([l[1], 40, { lant: i }]); });
  const E = D13 && D13.elfschool;
  if (E && inBox(E.x, E.y, box, 900)) {
    if (sv('veins14', 0) > 0 || sv('heart14', 0) > 0) draw.push([E.heart.y + 3, 40, 'heartfx']);
    if (sv('beam14', 0) > 0 || sv('heart14', 0) > 0) draw.push([E.y + E.r + 400, 40, 'beam']);
  }
  const EL = D12 && D12.elves;
  if (EL && sv('glow14', 0) > 0 && inBox(EL.x, EL.y, box, 3200)) draw.push([EL.y + 6000, 40, 'cityglow']);
  const T = D14.throne;
  if (inBox(T.x, T.y, box, 2200)) { if (QIMG14) draw.push([T.y + 5000, 41, 'qfx2']); else { draw.push([T.y - 600, 41, 'qback']); draw.push([T.seat[1] + 1, 41, 'queen']); draw.push([T.y + 5000, 41, 'qfx']); } }
}
function drawPart14(o, t) {
  if (o === 'heartfx') return drawHeartFx14(t);
  if (o === 'beam') return drawBeam14(t);
  if (o === 'cityglow') return drawCityGlow14(t);
  if (o === 'qback') return drawThroneBack14(t);
  if (o === 'queen') return drawQueen14(t);
  if (o === 'qfx') return drawThroneFx14(t);
  if (o === 'qfx2') return drawThronePaintFx14(t);
  if (o.lant != null) return drawLantern14(o.lant, t);
}
function drawLantern14(i, t) {
  const [x, y] = D14.lanterns[i], lit = lantLit14(i), b = L8(x, y, 0), tp = L8(x, y, 30);
  ell(x + 2, y + 1.5, 4, 2.4); fs('rgba(0,0,0,0.35)');
  line([b, tp], '#3c2c1c', 2.2); line([tp, [tp[0] + 6, tp[1] - 2]], '#3c2c1c', 1.6);
  const l = [tp[0] + 6, tp[1] + 4]; line([[tp[0] + 6, tp[1] - 2], l], '#2a2018', 0.8);
  poly([[l[0] - 3.4, l[1]], [l[0] + 3.4, l[1]], [l[0] + 2.6, l[1] + 7], [l[0] - 2.6, l[1] + 7]]); fs(lit ? 'rgba(255,226,150,1)' : 'rgba(70,80,84,1)', '#2a2018', 0.8);
  poly([[l[0] - 4.4, l[1]], [l[0] + 4.4, l[1]], [l[0], l[1] - 3.6]]); fs('#2f5a40', '#18301f', 0.6);
  if (lit) { const f = 0.85 + 0.15 * Math.sin(t * 7 + i * 1.7); glow14([l[0], l[1] + 3.5], 26, '255,200,110', 0.55 * f); addLightP([l[0], l[1] + 3.5], 110, [1, 0.8, 0.45], 0.9 * f); }
}
// ---------------------------------------------------------------- the heart of the great tree wakes up
function drawHeartFx14(t) {
  const Hh = D13.elfschool.heart, { x, y, r } = Hh, h = 1000, v = sv('veins14', 0), hf = sv('heart14', 0);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const N = 15;
  for (let k = 0; k < N; k++) { const f = clamp(v * N - k * 0.92); if (f <= 0) continue; const dx = (k - (N - 1) / 2) / ((N - 1) / 2) * r * 0.92;
    ctx.beginPath(); for (let j = 0; j <= 40; j++) { const z = j / 40 * h * f, p = L8(x + dx + Math.sin(z * 0.035 + k * 1.3) * 5, y + r, z); j ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }
    ctx.strokeStyle = `rgba(110,255,190,${0.35 + 0.3 * hf})`; ctx.lineWidth = 6; ctx.stroke(); ctx.strokeStyle = 'rgba(235,255,245,0.95)'; ctx.lineWidth = 1.8; ctx.stroke();
    if (f < 1) { const p = L8(x + dx, y + r, h * f); const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 22); g.addColorStop(0, 'rgba(255,255,255,0.95)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(p[0] - 22, p[1] - 22, 44, 44); } }
  if (hf > 0) { const c = L8(x, y + r, 150), pu = 0.85 + 0.15 * Math.sin(t * 9);
    for (const [rad, a] of [[620, 0.55], [300, 0.8], [120, 1]]) { const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], rad * (0.5 + 0.5 * hf)); g.addColorStop(0, `rgba(215,255,235,${a * hf * pu})`); g.addColorStop(0.4, `rgba(110,255,190,${0.45 * a * hf})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(c[0], c[1], rad, 0, 2 * PI); ctx.fill(); }
    for (let k = 0; k < 22; k++) { const a = k / 22 * 2 * PI + t * 0.25, len = (260 + 240 * hash(k, 1411)) * hf, w = 0.05 + 0.04 * hash(k, 1412);
      poly([[c[0], c[1]], [c[0] + Math.cos(a - w) * len, c[1] + Math.sin(a - w) * len], [c[0] + Math.cos(a + w) * len, c[1] + Math.sin(a + w) * len]]); ctx.fillStyle = `rgba(190,255,225,${0.16 * hf})`; ctx.fill(); }
    for (let k = 0; k < 60; k++) { const u = (t * 0.5 + hash(k, 1413)) % 1, a = hash(k, 1414) * 2 * PI, rr = 30 + 420 * u, q = [c[0] + Math.cos(a) * rr, c[1] + Math.sin(a) * rr * 0.8 - u * 60]; ell(q[0], q[1], 2.6 * (1 - u) + 0.6, 2.6 * (1 - u) + 0.6); fs(`rgba(230,255,240,${hf * (1 - u)})`); } }
  ctx.restore();
  addLight(x, y + r, 150, 300 + 700 * hf, [0.6, 1, 0.82], Math.min(1, 0.5 * v + hf));
}
function drawBeam14(t) {                                                                // the light leaves the heart, flies over the students and stops on Denji
  const E = D13.elfschool, Hh = E.heart, b = sv('beam14', 0), d = D14.denji; if (b <= 0) return;
  const u = clamp(b / 0.75), src = [Hh.x, Hh.y + Hh.r, 330], path = (s) => { const a = -0.4 + s * (PI * 1.9), rr = lerp(40, Math.hypot(d[0] - Hh.x, d[1] - Hh.y), s), ea = Math.atan2(d[1] - Hh.y, d[0] - Hh.x);
    const ang = ea + (1 - s) * (PI * 1.9) * 1 - 0 * a; return [Hh.x + Math.cos(ang) * rr, Hh.y + Math.sin(ang) * rr, lerp(src[2], 34, s * s)]; };
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const pts = []; for (let j = 0; j <= 30; j++) { const s = Math.max(0, u - 0.34 + j / 30 * 0.34); const q = path(s); pts.push(L8(q[0], q[1], q[2])); }
  if (u < 1) { line(pts, 'rgba(120,255,200,0.35)', 9); line(pts, 'rgba(235,255,245,0.9)', 2.4); }
  const q = path(u), p = L8(q[0], q[1], q[2]); const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 46); const oa = 1 - clamp((b - 0.75) / 0.2); g.addColorStop(0, `rgba(255,255,255,${oa})`); g.addColorStop(0.3, `rgba(170,255,215,${0.8 * oa})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], 46, 0, 2 * PI); ctx.fill();
  const col = clamp((b - 0.75) / 0.25);                                                 // the column of light on the chosen one
  const ch = 1 - 0.7 * clamp(sv('chosen14', 0));
  if (col > 0) { const g0 = L8(d[0], d[1], 0), top = L8(d[0], d[1], 900), w = 16 + 10 * Math.sin(t * 6) * 0.3;
    const lg = ctx.createLinearGradient(g0[0] - w * 2, 0, g0[0] + w * 2, 0); lg.addColorStop(0, 'rgba(0,0,0,0)'); lg.addColorStop(0.5, `rgba(200,255,228,${0.30 * col * ch})`); lg.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = lg; ctx.fillRect(g0[0] - w * 2, top[1], w * 4, g0[1] - top[1]);
    const lg2 = ctx.createLinearGradient(g0[0] - w * 0.5, 0, g0[0] + w * 0.5, 0); lg2.addColorStop(0, 'rgba(0,0,0,0)'); lg2.addColorStop(0.5, `rgba(255,255,255,${0.28 * col * ch})`); lg2.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = lg2; ctx.fillRect(g0[0] - w * 0.5, top[1], w, g0[1] - top[1]);
    for (let k = 0; k < 26; k++) { const uu = (t * 0.6 + hash(k, 1421)) % 1, a = hash(k, 1422) * 2 * PI + t, rr = 10 + 26 * hash(k, 1423), pp = L8(d[0] + Math.cos(a) * rr, d[1] + Math.sin(a) * rr * 0.8, uu * 120); ell(pp[0], pp[1], 1.8, 1.8); fs(`rgba(230,255,240,${col * (1 - uu)})`); } }
  ctx.restore();
  addLight(q[0], q[1], q[2], 200, [0.6, 1, 0.82], 1 - 0.75 * clamp((b - 0.75) / 0.25));
}
// ---------------------------------------------------------------- the whole city of the elves lights up
function drawCityGlow14(t) {
  const EL = D12.elves, gl = sv('glow14', 0), all = EL.trees;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const G = all[0], R0 = EL.r;
  all.forEach((tr, i) => { const dist = Math.hypot(tr.x - G.x, tr.y - G.y) / R0, f = clamp(gl * 1.5 - dist * 0.5) ; if (f <= 0) return;
    const fl = 0.85 + 0.15 * Math.sin(t * 3 + i), top = L8(tr.x, tr.y, tr.h * 0.8), rad = tr.cr * (tr.type === 'great' ? 1.5 : 1.15);
    const g = ctx.createRadialGradient(top[0], top[1], 0, top[0], top[1], rad); g.addColorStop(0, `rgba(190,255,200,${0.42 * f * fl})`); g.addColorStop(0.6, `rgba(90,230,160,${0.16 * f})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(top[0], top[1], rad, 0, 2 * PI); ctx.fill();
    const n = tr.type === 'great' ? 46 : 9;                                             // windows and lanterns hanging in the branches
    for (let k = 0; k < n; k++) { const a = hash(k, i + 1431) * 2 * PI, rr = tr.cr * (0.15 + 0.8 * hash(k, i + 1432)), z = tr.h * (0.3 + 0.55 * hash(k, i + 1433)), p = L8(tr.x + Math.cos(a) * rr, tr.y + Math.sin(a) * rr * 0.5, z);
      if (hash(k, i + 1434) > f) continue; const s = 3 + 3 * hash(k, i + 1435); ell(p[0], p[1], s, s); fs(k % 3 ? `rgba(255,236,170,${0.95 * f})` : `rgba(200,255,220,${0.95 * f})`); }
    addLight(tr.x, tr.y, tr.h * 0.6, rad * 1.6, [0.7, 1, 0.75], 0.75 * f); });
  // the beam of the great tree, straight up into the sky
  const b = clamp(gl * 2), base = L8(G.x, G.y, G.h * 0.9), w = 60 + 20 * Math.sin(t * 5), topY = base[1] - 6000;
  const lg = ctx.createLinearGradient(base[0] - w * 3, 0, base[0] + w * 3, 0); lg.addColorStop(0, 'rgba(0,0,0,0)'); lg.addColorStop(0.5, `rgba(150,255,205,${0.5 * b})`); lg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = lg; ctx.fillRect(base[0] - w * 3, topY, w * 6, base[1] - topY);
  const lg2 = ctx.createLinearGradient(base[0] - w, 0, base[0] + w, 0); lg2.addColorStop(0, 'rgba(0,0,0,0)'); lg2.addColorStop(0.5, `rgba(255,255,255,${0.85 * b})`); lg2.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = lg2; ctx.fillRect(base[0] - w, topY, w * 2, base[1] - topY);
  const g2 = ctx.createRadialGradient(base[0], base[1], 0, base[0], base[1], 900); g2.addColorStop(0, `rgba(220,255,235,${0.55 * b})`); g2.addColorStop(0.35, `rgba(120,255,190,${0.18 * b})`); g2.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g2; ctx.beginPath(); ctx.arc(base[0], base[1], 900, 0, 2 * PI); ctx.fill();
  const ring = (t * 0.5) % 1; ell(base[0], base[1], 300 + 1500 * ring, (300 + 1500 * ring) * 0.6); fs(null, `rgba(200,255,225,${0.5 * b * (1 - ring)})`, 14);
  ctx.restore();
  addLight(G.x, G.y, G.h * 0.9, 2600, [0.7, 1, 0.8], 0.9 * b);
}
// ---------------------------------------------------------------- units
function unit14(kind, x, y, t, i, extra) {
  extra = extra || {};
  if (kind === 'denji') {                                                               // a young elf: gold hair, green tunic; once chosen: a mantle of leaves and a heart of light
    const c = sv('chosen14', 0), mv = extra.moving, bob = Math.abs(Math.sin(t * 7 + i)) * (mv ? 1.1 : 0.2), K = 1.3;
    ell(x + 1.5, y + 1.5, 4.6 * K, 2.8 * K); fs('rgba(0,0,0,0.38)');
    const b = P(x, y, 0), s = P(x, y, 11 * K + bob), hd = P(x, y, 14.4 * K + bob);
    if (c > 0) { poly([[s[0] - 3.4 * K, s[1] + 1], [s[0] + 3.4 * K, s[1] + 1], [b[0] + 6 * K, b[1] + 1.5], [b[0] - 6 * K, b[1] + 1.5]]); fs(`rgba(46,120,74,${c})`, `rgba(20,60,36,${c})`, 0.7); }
    poly([[b[0] - 3.4 * K, b[1]], [b[0] + 3.4 * K, b[1]], [s[0] + 2.4 * K, s[1]], [s[0] - 2.4 * K, s[1]]]); fs(css([0.30, 0.62, 0.42]), css([0.12, 0.30, 0.20]), 0.8);
    line([[s[0] - 2.2 * K, s[1] + 4.4 * K], [s[0] + 2.2 * K, s[1] + 4.4 * K]], css([0.80, 0.66, 0.30]), 1.2);
    if (c > 0) { const h0 = [s[0], s[1] + 2.4 * K], q = 1.5 * K * (0.9 + 0.1 * Math.sin(t * 6));                                          // the heart of light on his chest
      ctx.beginPath(); ctx.moveTo(h0[0], h0[1] + q); ctx.bezierCurveTo(h0[0] - q * 1.5, h0[1] - q * 0.2, h0[0] - q * 0.6, h0[1] - q * 1.2, h0[0], h0[1] - q * 0.35); ctx.bezierCurveTo(h0[0] + q * 0.6, h0[1] - q * 1.2, h0[0] + q * 1.5, h0[1] - q * 0.2, h0[0], h0[1] + q); fs(`rgba(210,255,230,${c})`);
      glow14(h0, 14, '150,255,200', 0.8 * c); }
    poly([[hd[0] - 2.9 * K, hd[1] - 1.2], [hd[0] + 2.9 * K, hd[1] - 1.2], [hd[0] + 3 * K, hd[1] + 3.4 * K], [hd[0] - 3 * K, hd[1] + 3.4 * K]]); fs(css([0.97, 0.84, 0.46]));
    ell(hd[0], hd[1], 2.5 * K, 2.8 * K); fs(css([0.99, 0.93, 0.85]), css([0.72, 0.60, 0.50]), 0.5);
    for (const sd of [-1, 1]) { poly([[hd[0] + sd * 2.2 * K, hd[1] - 0.2], [hd[0] + sd * 5.2 * K, hd[1] - 2.4 * K], [hd[0] + sd * 2.5 * K, hd[1] + 1 * K]]); fs(css([0.99, 0.93, 0.85])); }
    for (const sd of [-1, 1]) { ell(hd[0] + sd * 0.95 * K, hd[1] + 0.3 * K, 0.5 * K, 0.5 * K); fs('rgba(40,150,100,1)'); }
    ell(hd[0], hd[1] - 1.7 * K, 2.8 * K, 1.5 * K); fs(css([0.97, 0.84, 0.46]));
    if (c > 0) { for (let k = 0; k < 7; k++) { const a = PI + k / 6 * PI, p = [hd[0] + Math.cos(a) * 2.9 * K, hd[1] - 1.2 * K + Math.sin(a) * 1.6 * K]; ell(p[0], p[1] - 0.6, 1.1 * K, 0.6 * K, a); fs(`rgba(120,220,140,${c})`); }   // a circlet of leaves (no crown)
      for (let k = 0; k < 10; k++) { const u = (t * 0.5 + hash(k, 1441)) % 1, a = hash(k, 1442) * 2 * PI + t * 1.4, p = P(x + Math.cos(a) * 9, y + Math.sin(a) * 7, 2 + u * 26); ell(p[0], p[1], 1.5, 0.9, a); fs(`rgba(170,255,190,${c * (1 - u)})`); }
      addLight(x, y, 14, 70, [0.6, 1, 0.8], 0.4 * c); }
    return true;
  }
  if (kind === 'elfkneel') {                                                            // a kneeling elf (kneel14 lowers the body and bows the head)
    i = Math.abs(Math.round(i)); const kn = sv('kneel14', 1) * clamp(1 - hash(i, 1451) * 0.35 + (sv('kneel14', 1) - 1) * 0 ), K = extra.k || 1;
    const hair = [[0.96, 0.84, 0.50], [0.92, 0.92, 0.96], [0.66, 0.34, 0.18], [0.98, 0.90, 0.62]][i % 4], robe = [[0.30, 0.56, 0.38], [0.92, 0.92, 0.86], [0.24, 0.52, 0.56], [0.80, 0.70, 0.40]][(i >> 2) % 4];
    ell(x + 1, y + 1, 4 * K, 2.5 * K); fs('rgba(0,0,0,0.35)');
    const hgt = lerp(10, 6, kn), b = P(x, y, 0), s = P(x, y, hgt * K), hd = P(x, y, (hgt + 2.8) * K);
    poly([[b[0] - (3.4 + 1.2 * kn) * K, b[1]], [b[0] + (3.4 + 1.2 * kn) * K, b[1]], [s[0] + 2.1 * K, s[1]], [s[0] - 2.1 * K, s[1]]]); fs(css(robe), css(robe.map(v => v * 0.5)), 0.7);
    const hy = hd[1] + 1.6 * kn * K;
    ell(hd[0], hy, 2.3 * K, 2.5 * K); fs(css([0.98, 0.92, 0.84]));
    for (const sd of [-1, 1]) { poly([[hd[0] + sd * 2 * K, hy], [hd[0] + sd * 4.6 * K, hy - 2 * K], [hd[0] + sd * 2.2 * K, hy + 0.9 * K]]); fs(css([0.98, 0.92, 0.84])); }
    ell(hd[0], hy - 1.2 * K - 0.8 * kn * K, 2.6 * K, 1.6 * K + 0.8 * kn * K); fs(css(hair));
    return true;
  }
  if (kind === 'hood' || kind === 'spy14') {                                            // the elder's faithful in grey cloaks; the spy: a black hood, no face
    const spy = kind === 'spy14', mv = extra.moving, bob = Math.abs(Math.sin(t * 7 + i * 1.3)) * (mv ? 1.1 : 0.2), K = spy ? 1.12 : 1;
    ell(x + 1, y + 1, 3.8 * K, 2.4 * K); fs('rgba(0,0,0,0.4)');
    const b = P(x, y, 0), s = P(x, y, 10.5 * K + bob), hd = P(x, y, 13 * K + bob), col = spy ? [0.07, 0.07, 0.09] : [[0.36, 0.38, 0.40], [0.30, 0.34, 0.32], [0.40, 0.38, 0.34]][Math.abs(Math.round(i)) % 3];
    poly([[b[0] - 4 * K, b[1]], [b[0] + 4 * K, b[1]], [s[0] + 2.6 * K, s[1]], [s[0] - 2.6 * K, s[1]]]); fs(css(col), css(col.map(v => v * 0.5)), 0.7);
    poly([[hd[0] - 3 * K, hd[1] + 2.4 * K], [hd[0], hd[1] - 3.6 * K], [hd[0] + 3 * K, hd[1] + 2.4 * K]]); fs(css(col.map(v => v * 0.85)), css(col.map(v => v * 0.45)), 0.6);
    ell(hd[0], hd[1] + 0.6 * K, 1.7 * K, 1.9 * K); fs(spy ? '#020203' : css([0.90, 0.86, 0.80]));
    if (!spy && extra.torch && Math.abs(Math.round(i)) % 2 === 0) { const a = P(x + 4, y, 6 + bob), tp = P(x + 5, y, 17 + bob); line([a, tp], '#4a3420', 1.1); const f = 0.8 + 0.2 * Math.sin(t * 13 + i); ell(tp[0], tp[1] - 2 * f, 2 * f, 3 * f); fs('rgba(190,255,220,0.95)'); glow14(tp, 10, '150,255,200', 0.4); addLight(x + 5, y, 17, 36, [0.6, 1, 0.8], 0.4); }
    return true;
  }
  if (kind === 'page14') {                                                              // the torn page, held up (a small glowing parchment)
    const p = P(x, y, extra.h || 12), w = 3.6, h = 4.6, f = 0.85 + 0.15 * Math.sin(t * 5);
    glow14(p, 10, '255,220,150', 0.4 * f);
    poly([[p[0] - w, p[1] - h], [p[0] + w, p[1] - h + 0.8], [p[0] + w - 0.6, p[1] + h], [p[0] - w + 0.8, p[1] + h - 0.6], [p[0] - w - 0.6, p[1]]]); fs('#ead9b0', '#6a4a24', 0.6);
    ell(p[0], p[1] + 0.6, 1.9, 1.3); fs(null, 'rgba(170,20,15,0.95)', 0.7);
    addLight(x, y, 12, 28, [1, 0.85, 0.55], 0.4); return true;
  }
  if (kind === 'book14') {                                                              // the old book of the dwarves (closed, red leather, gold corners)
    const p = P(x, y, extra.h || 9), f = 0.8 + 0.2 * Math.sin(t * 4);
    glow14(p, 18, '255,210,120', 0.45 * f);
    poly([[p[0] - 4.4, p[1] - 3], [p[0] + 4.4, p[1] - 3], [p[0] + 4.4, p[1] + 3], [p[0] - 4.4, p[1] + 3]]); fs('#5a160e', '#2a0804', 0.8);
    line([[p[0] - 3.2, p[1] - 3], [p[0] - 3.2, p[1] + 3]], '#2a0804', 0.8); for (const [dx, dy] of [[4, -2.6], [4, 2.6]]) { ell(p[0] + dx - 0.6, p[1] + dy * 0.85, 0.8, 0.8); fs('#e8c050'); }
    ell(p[0] + 0.8, p[1], 1.3, 1.3); fs(null, '#e8c050', 0.6); addLight(x, y, 9, 50, [1, 0.8, 0.45], 0.7); return true;
  }
  if (kind === 'qguard') {                                                              // the Queen's guard: silver armour, white cloak, a long spear
    const K = 1.25, b = P(x, y, 0), s = P(x, y, 11 * K), hd = P(x, y, 14 * K);
    ell(x + 1, y + 1, 4 * K, 2.5 * K); fs('rgba(0,0,0,0.45)');
    poly([[b[0] - 4.2 * K, b[1]], [b[0] + 4.2 * K, b[1]], [s[0] + 2.6 * K, s[1]], [s[0] - 2.6 * K, s[1]]]); fs(css([0.80, 0.84, 0.90]), css([0.30, 0.34, 0.42]), 0.8);
    poly([[s[0] - 2.4 * K, s[1]], [s[0] + 2.4 * K, s[1]], [s[0] + 1.8 * K, s[1] + 4.6 * K], [s[0] - 1.8 * K, s[1] + 4.6 * K]]); fs(css([0.62, 0.68, 0.78]), css([0.30, 0.34, 0.42]), 0.6);
    ell(hd[0], hd[1], 2.5 * K, 2.8 * K); fs(css([0.72, 0.78, 0.88]), css([0.30, 0.34, 0.42]), 0.6); line([[hd[0], hd[1] - 2.8 * K], [hd[0], hd[1] - 5.4 * K]], css(WHITE14), 1.2);
    line([[hd[0] - 1.6 * K, hd[1] + 0.4], [hd[0] + 1.6 * K, hd[1] + 0.4]], 'rgba(160,220,255,0.95)', 0.9);
    const sd = extra.side || (i % 2 ? 1 : -1), sb = P(x + sd * 5 * K, y, 0), st = P(x + sd * 5 * K, y, 30 * K); line([sb, st], '#b8c0cc', 1.3); poly([[st[0] - 1.6, st[1]], [st[0] + 1.6, st[1]], [st[0], st[1] - 6]]); fs(css(WHITE14));
    return true;
  }
  return false;
}
// ---------------------------------------------------------------- the throne of white roots, far in the north (set at x 60,000)
function root14(pts, w0, w1, col, edge) {                                               // a tapering root along screen points
  for (let j = 0; j < pts.length - 1; j++) { const u = j / (pts.length - 1), w = lerp(w0, w1, u); if (edge) line([pts[j], pts[j + 1]], edge, w + 2); }
  for (let j = 0; j < pts.length - 1; j++) { const u = j / (pts.length - 1), w = lerp(w0, w1, u); line([pts[j], pts[j + 1]], col, w); }
}
let QIMG14 = null; const QS14 = 0.27;                                                   // world units per pixel of the reference picture (941 x 1672)
function qw14(px, py) { const T = D14.throne; return [T.x + (px - 471) * QS14, T.y + (py - 600) * QS14 / COS]; }   // picture pixel -> world (the Queen's belt gem is the anchor)
function drawThroneFloor14(t, box) {
  const T = D14.throne, X = T.x, Y = T.y, dk = sv('qdark14', 0);
  if (QIMG14) {                                                                         // the painted throne of the Queen (the producer's reference picture, upscaled x4, title cropped)
    ctx.fillStyle = '#071230'; ctx.fillRect(box[0] - 600, box[2] - 600, box[1] - box[0] + 1200, box[3] - box[2] + 1200);
    const o = qw14(0, 300), w = 941 * QS14, h = 1372 * QS14 / COS; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(QIMG14, o[0], o[1], w, h);
    const g = ctx.createLinearGradient(0, o[1], 0, o[1] + 12); g.addColorStop(0, '#071230'); g.addColorStop(0.55, '#071230'); g.addColorStop(1, 'rgba(7,18,48,0)'); ctx.fillStyle = g; ctx.fillRect(o[0], o[1] - 1, w, 13);
    if (dk > 0) { ctx.fillStyle = `rgba(3,8,30,${0.8 * dk})`; ctx.fillRect(box[0] - 600, box[2] - 600, box[1] - box[0] + 1200, box[3] - box[2] + 1200); }
    return;
  }
  ctx.fillStyle = '#05080e'; ctx.fillRect(box[0] - 600, box[2] - 600, box[1] - box[0] + 1200, box[3] - box[2] + 1200);
  const g = ctx.createRadialGradient(X, Y + 60, 30, X, Y + 60, T.r * 1.5); g.addColorStop(0, '#2c3a52'); g.addColorStop(0.45, '#162030'); g.addColorStop(1, '#05080e'); ctx.fillStyle = g; ell(X, Y + 160, T.r * 1.5, T.r * 1.9); ctx.fill();
  // the path of pale stones
  const [p0, p1] = T.path; line([p0, p1], 'rgba(20,28,40,1)', 78); line([p0, p1], 'rgba(92,106,128,1)', 64);
  for (let yy = p1[1]; yy < p0[1]; yy += 30) { line([[X - 32, yy], [X + 32, yy]], 'rgba(40,50,66,0.8)', 1.4); line([[X + ((yy / 30) % 2 ? -10 : 10), yy], [X + ((yy / 30) % 2 ? -10 : 10), yy + 30]], 'rgba(40,50,66,0.6)', 1.2); }
  // along the path: dark crowns of the night forest, pale roots creeping to the stones, glowing flowers
  for (let k = 0; k < 150; k++) { const sd = k % 2 ? 1 : -1, yy = Y + 240 + hash(k, 1465) * 1100, x = X + sd * (120 + 520 * hash(k, 1466)), r = 30 + 30 * hash(k, 1467);
    ell(x, yy, r, r * 0.8); fs('rgba(10,18,28,1)'); ell(x - r * 0.2, yy - r * 0.2, r * 0.62, r * 0.5); fs('rgba(18,32,46,1)'); ell(x - r * 0.3, yy - r * 0.3, r * 0.28, r * 0.22); fs('rgba(30,50,68,1)'); }
  for (let k = 0; k < 40; k++) { const sd = k % 2 ? 1 : -1, yy = Y + 260 + k * 24, pts = []; for (let j = 0; j <= 8; j++) { const u = j / 8; pts.push([X + sd * (38 + u * (50 + 60 * hash(k, 1468))), yy + Math.sin(u * 4 + k) * 9 - u * 14]); } root14(pts, 4.5, 0.8, 'rgba(170,182,206,1)', 'rgba(30,40,60,0.9)'); }
  for (let k = 0; k < 70; k++) { const sd = k % 2 ? 1 : -1, x = X + sd * (44 + 70 * hash(k, 1469)), yy = Y + 250 + hash(k, 1470) * 1000, f = 0.6 + 0.4 * Math.sin(t * 1.5 + k); ell(x, yy, 2.2, 1.7); fs(`rgba(200,230,255,${0.9 * f})`); for (let q = 0; q < 5; q++) { const aa = q / 5 * 2 * PI; ell(x + Math.cos(aa) * 3, yy + Math.sin(aa) * 2.3, 1.5, 1.1); fs(`rgba(240,246,255,${0.8 * f})`); } }
  // the white roots crawling out from the throne over the floor
  for (let k = 0; k < 22; k++) { const a = PI * (0.02 + 0.96 * k / 21) + (hash(k, 1461) - 0.5) * 0.2, len = 220 + 420 * hash(k, 1462), pts = [];
    for (let j = 0; j <= 18; j++) { const u = j / 18, r = 36 + u * len, aa = a + Math.sin(u * 4 + k * 1.7) * 0.22 * u + Math.sin(u * 9 + k) * 0.05; pts.push([X + Math.cos(aa) * r * 1.15, Y + 10 + Math.sin(aa) * r * 0.8]); }
    root14(pts, 13 - (k % 3) * 2, 1.2, 'rgba(176,188,210,1)', 'rgba(40,52,76,0.9)');
    const m = pts[9 + (k % 4)], a2 = a + (k % 2 ? 0.7 : -0.7), sub = []; for (let j = 0; j <= 8; j++) { const u = j / 8; sub.push([m[0] + Math.cos(a2) * u * 110, m[1] + Math.sin(a2) * u * 70 + Math.sin(u * 5) * 6]); } root14(sub, 5, 0.8, 'rgba(160,172,196,1)', 'rgba(40,52,76,0.8)'); }
  for (let k = 0; k < 90; k++) { const a = hash(k, 1463) * 2 * PI, r = 90 + 620 * Math.sqrt(hash(k, 1464)), x = X + Math.cos(a) * r, y = Y + 200 + Math.sin(a) * r * 1.2, f = 0.6 + 0.4 * Math.sin(t * 1.5 + k);
    if (Math.abs(x - X) < 40) continue; ell(x, y, 2.6, 2); fs(`rgba(200,230,255,${0.9 * f})`); for (let q = 0; q < 5; q++) { const aa = q / 5 * 2 * PI; ell(x + Math.cos(aa) * 3.4, y + Math.sin(aa) * 2.6, 1.7, 1.2); fs(`rgba(240,246,255,${0.8 * f})`); } if (k % 5 === 0 && dk < 0.5) addLight(x, y, 2, 30, [0.7, 0.85, 1], 0.3 * f); }
  // the dais: three steps of pale stone
  for (const [k, rx] of [[0, 170], [1, 138], [2, 108]]) { const yy = Y + 26 - k * 7; ell(X, yy + 7, rx, rx * 0.5); fs('rgba(110,124,148,1)'); ell(X, yy, rx, rx * 0.5); fs(css([0.46 + 0.05 * k, 0.52 + 0.05 * k, 0.64 + 0.05 * k]), 'rgba(40,52,76,1)', 1.2); }
}
function drawThroneBack14(t) {                                                          // huge pale trunks standing in the dark behind the throne
  const T = D14.throne, X = T.x, Y = T.y;
  for (let k = 0; k < 11; k++) { const a = PI + (k + 0.5) / 11 * PI, r = 430 + 90 * hash(k, 1471), x = X + Math.cos(a) * r, y = Y + Math.sin(a) * r * 0.5 - 40, w = 46 + 44 * hash(k, 1472), b = L8(x, y, 0), tp = L8(x, y, 1500), sh = 0.35 + 0.5 * Math.abs(Math.cos(a)) * 0.6 + 0.2 * hash(k, 1473);
    const g = ctx.createLinearGradient(b[0] - w, 0, b[0] + w, 0); g.addColorStop(0, css(WHITE14.map(v => v * sh * 0.9))); g.addColorStop(0.4, css(WHITE14.map(v => v * sh * 0.7))); g.addColorStop(1, css(WHITE14.map(v => v * sh * 0.25)));
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(b[0] - w * 1.5, b[1]); ctx.quadraticCurveTo(b[0] - w, b[1] - 80, b[0] - w * 0.8, tp[1]); ctx.lineTo(b[0] + w * 0.8, tp[1]); ctx.quadraticCurveTo(b[0] + w, b[1] - 80, b[0] + w * 1.5, b[1]); ctx.closePath(); ctx.fill();
    for (let j = 0; j < 4; j++) { const dx = (hash(k * 7 + j, 1474) - 0.5) * w * 1.3; line([[b[0] + dx, b[1] - 20], [b[0] + dx * 0.8, tp[1]]], 'rgba(20,28,44,0.35)', 1.4); } }
  const top = L8(X, Y - 200, 700); const cg = ctx.createLinearGradient(0, top[1] - 500, 0, top[1] + 200); cg.addColorStop(0, '#05080e'); cg.addColorStop(1, 'rgba(5,8,14,0)'); ctx.fillStyle = cg; ctx.fillRect(X - 1400, top[1] - 1400, 2800, 1600);
}
function drawQueen14(t) {
  const T = D14.throne, X = T.seat[0], Y = T.seat[1], dk = sv('qdark14', 0), sm = clamp(sv('smile14', 0)), ey = sv('qeyes14', 0.5), pg = sv('qpage14', 0);
  const C = (c, a = 1) => dk > 0.5 ? `rgba(4,6,10,${a})` : (typeof c === 'string' ? c : css(c)), EDGE = dk > 0.5 ? 'rgba(90,120,170,0.55)' : 'rgba(70,84,108,1)';
  const Q = (dx, dy, h) => L8(X + dx, Y + dy, h);
  // the back of the throne: a fan of white roots rising like antlers
  for (let k = -7; k <= 7; k++) { const ak = Math.abs(k), top = 250 - ak * 17 + 30 * hash(k + 9, 1481), pts = [];
    for (let j = 0; j <= 16; j++) { const u = j / 16; pts.push(Q(k * 11 + k * 15 * u * u + Math.sin(u * 5 + k) * 5 * u, -26, u * top)); }
    root14(pts, 17 - ak * 0.8, 2, C([0.62 - ak * 0.03, 0.69 - ak * 0.03, 0.82 - ak * 0.025]), EDGE);
    if (ak > 1 && ak % 2 === 0) { const m = pts[10], sd = k > 0 ? 1 : -1, sub = []; for (let j = 0; j <= 6; j++) { const u = j / 6; sub.push([m[0] + sd * u * 34, m[1] - u * 40 - Math.sin(u * 3) * 8]); } root14(sub, 5, 1, C([0.58, 0.65, 0.78]), EDGE); } }
  // the seat and the armrests (roots curling forward)
  q8([Q(-50, -4, 0), Q(50, -4, 0), Q(50, -4, 44), Q(-50, -4, 44)], C([0.52, 0.59, 0.72]), EDGE, 1.2);
  for (const sd of [-1, 1]) { const pts = []; for (let j = 0; j <= 12; j++) { const u = j / 12; pts.push(Q(sd * (46 + 8 * Math.sin(u * PI)), -18 + u * 34, 64 - 30 * u * u + 6 * Math.sin(u * 6))); } root14(pts, 12, 6, C([0.70, 0.76, 0.87]), EDGE); const e = pts[12]; ell(e[0], e[1], 7, 7); fs(C([0.76, 0.82, 0.92]), EDGE, 1); }
  // the Queen: long silver hair behind, white gown, pale face, a crown of white branches
  const HD = Q(0, 0, 118), sh = Q(0, 0, 98);
  poly([[sh[0] - 20, sh[1] - 2], [sh[0] + 20, sh[1] - 2], [sh[0] + 44, sh[1] + 60], [sh[0] + 40, sh[1] + 86], [sh[0] - 40, sh[1] + 86], [sh[0] - 44, sh[1] + 60]]); fs(C([0.10, 0.14, 0.34]), dk > 0.5 ? EDGE : 'rgba(190,205,240,0.9)', 1);
  if (dk < 0.5) for (let k = 0; k < 14; k++) { ell(sh[0] + (hash(k, 1485) - 0.5) * 74, sh[1] + 14 + hash(k, 1486) * 66, 0.9, 0.9); fs('rgba(220,235,255,0.9)'); }
  poly([[HD[0] - 15, HD[1] - 6], [HD[0] + 15, HD[1] - 6], [sh[0] + 27, sh[1] + 48], [sh[0] + 20, sh[1] + 66], [sh[0] - 20, sh[1] + 66], [sh[0] - 27, sh[1] + 48]]); fs(C([0.93, 0.95, 1.0]), EDGE, 0.8);
  const kn = Q(0, 4, 50), ft = Q(0, 64, 0);
  ctx.beginPath(); ctx.moveTo(sh[0] - 17, sh[1] + 2); ctx.lineTo(sh[0] + 17, sh[1] + 2); ctx.lineTo(sh[0] + 14, sh[1] + 34); ctx.lineTo(kn[0] + 30, kn[1]); ctx.quadraticCurveTo(ft[0] + 58, ft[1] - 30, ft[0] + 88, ft[1] + 8);
  ctx.quadraticCurveTo(ft[0], ft[1] + 30, ft[0] - 88, ft[1] + 8); ctx.quadraticCurveTo(ft[0] - 58, ft[1] - 30, kn[0] - 30, kn[1]); ctx.lineTo(sh[0] - 14, sh[1] + 34); ctx.closePath();
  if (dk > 0.5) fs(C(0), EDGE, 1); else { const gg = ctx.createLinearGradient(0, sh[1], 0, ft[1] + 20); gg.addColorStop(0, '#f6f8fc'); gg.addColorStop(0.55, '#dfe8f6'); gg.addColorStop(1, '#a9bedc'); ctx.fillStyle = gg; ctx.fill(); ctx.strokeStyle = EDGE; ctx.lineWidth = 1; ctx.stroke();
    for (let k = -3; k <= 3; k++) { ctx.beginPath(); ctx.moveTo(kn[0] + k * 8, kn[1] + 2); ctx.quadraticCurveTo(ft[0] + k * 18, ft[1] - 20, ft[0] + k * 24, ft[1] + 14 - Math.abs(k) * 2); ctx.strokeStyle = 'rgba(120,140,180,0.45)'; ctx.lineWidth = 1; ctx.stroke(); }
    line([[sh[0] - 12, sh[1] + 33], [sh[0] + 12, sh[1] + 33]], 'rgba(200,214,236,1)', 3); ell(sh[0], sh[1] + 33, 3, 3); fs('rgba(150,220,255,1)', '#fff', 0.6);
    poly([[sh[0] - 9, sh[1] + 2], [sh[0] + 9, sh[1] + 2], [sh[0], sh[1] + 16]]); fs('rgba(244,236,226,1)'); }
  // arms: the left on the armrest, the right holds the page
  line([[sh[0] - 16, sh[1] + 6], [sh[0] - 30, sh[1] + 30], Q(-46, 6, 60)], C('#eef2f9'), 7);
  const hand = pg > 0 ? [sh[0] + 30, sh[1] + 14 - 10 * pg] : Q(46, 6, 60);
  line([[sh[0] + 16, sh[1] + 6], [sh[0] + 30, sh[1] + 30], hand], C('#eef2f9'), 7); ell(hand[0], hand[1], 4, 4); fs(C('#f6ece2'));
  if (pg > 0) { const p = [hand[0] + 4, hand[1] - 12]; if (dk < 0.5) glow14(p, 34, '255,220,150', 0.45 * pg);
    ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(0.14); ctx.globalAlpha = pg; poly([[-9, -12], [9, -11], [8, 12], [-8, 11], [-10, 2]]); fs(C('#ead9b0'), '#6a4a24', 0.8);
    if (dk < 0.5) { ell(0, 2, 5, 3.2); fs(null, 'rgba(60,40,20,0.9)', 0.7); ell(0, 2, 6.6, 4.6); fs(null, 'rgba(170,20,15,0.95)', 1); poly([[-6, -7], [0, -5], [6, -7], [2, -4], [-2, -4]]); fs('rgba(40,26,14,0.9)'); } ctx.restore(); }
  // neck, face
  line([[sh[0], sh[1] + 2], [HD[0], HD[1] + 10]], C('#f4ebe2'), 6);
  ctx.beginPath(); ctx.moveTo(HD[0] - 11, HD[1] - 6); ctx.quadraticCurveTo(HD[0] - 12, HD[1] + 8, HD[0], HD[1] + 15); ctx.quadraticCurveTo(HD[0] + 12, HD[1] + 8, HD[0] + 11, HD[1] - 6); ctx.quadraticCurveTo(HD[0], HD[1] - 18, HD[0] - 11, HD[1] - 6); fs(C('#f7efe8'), dk > 0.5 ? EDGE : 'rgba(150,130,120,0.8)', 0.7);
  for (const sd of [-1, 1]) { poly([[HD[0] + sd * 10.4, HD[1] - 2], [HD[0] + sd * 24, HD[1] - 12], [HD[0] + sd * 11, HD[1] + 4]]); fs(C('#f7efe8'), dk > 0.5 ? EDGE : 'rgba(150,130,120,0.8)', 0.5); }
  // hair framing the face
  ctx.beginPath(); ctx.moveTo(HD[0], HD[1] - 15); ctx.quadraticCurveTo(HD[0] - 16, HD[1] - 14, HD[0] - 13, HD[1] + 6); ctx.quadraticCurveTo(HD[0] - 18, HD[1] + 30, HD[0] - 24, HD[1] + 62); ctx.lineTo(HD[0] - 14, HD[1] + 60); ctx.quadraticCurveTo(HD[0] - 9, HD[1] + 20, HD[0] - 9.5, HD[1] - 4); ctx.quadraticCurveTo(HD[0] - 6, HD[1] - 10, HD[0], HD[1] - 11);
  ctx.quadraticCurveTo(HD[0] + 6, HD[1] - 10, HD[0] + 9.5, HD[1] - 4); ctx.quadraticCurveTo(HD[0] + 9, HD[1] + 20, HD[0] + 14, HD[1] + 60); ctx.lineTo(HD[0] + 24, HD[1] + 62); ctx.quadraticCurveTo(HD[0] + 18, HD[1] + 30, HD[0] + 13, HD[1] + 6); ctx.quadraticCurveTo(HD[0] + 16, HD[1] - 14, HD[0], HD[1] - 15); fs(C([0.90, 0.93, 0.99]), EDGE, 0.6);
  if (dk < 0.5) { for (const sd of [-1, 1]) for (let j = 0; j < 3; j++) { ctx.beginPath(); ctx.moveTo(HD[0] + sd * (11 + j * 1.6), HD[1] + 2); ctx.quadraticCurveTo(HD[0] + sd * (13 + j * 2), HD[1] + 30, HD[0] + sd * (17 + j * 2.4), HD[1] + 58); ctx.strokeStyle = 'rgba(150,166,200,0.5)'; ctx.lineWidth = 0.6; ctx.stroke(); } }
  // eyes (they glow), brows, nose, mouth
  const eg = clamp(ey);
  for (const sd of [-1, 1]) { const ex = HD[0] + sd * 4.8, eyy = HD[1] - 0.5;
    ctx.beginPath(); ctx.moveTo(ex - 3.2, eyy + 0.3 * sd * 0); ctx.quadraticCurveTo(ex, eyy - 2.6 + 0.9 * sm, ex + 3.2, eyy - 0.4 * sd); ctx.quadraticCurveTo(ex, eyy + 1.9 - 0.5 * sm, ex - 3.2, eyy); fs(dk > 0.5 ? `rgba(170,225,255,${0.4 + 0.6 * eg})` : '#fbfdff', dk > 0.5 ? null : 'rgba(40,40,60,0.9)', 0.5);
    if (dk < 0.5) { ell(ex, eyy - 0.2, 1.5, 1.5); fs(`rgba(${Math.round(lerp(90, 150, eg))},${Math.round(lerp(150, 225, eg))},255,1)`); ell(ex, eyy - 0.2, 0.65, 0.65); fs('#0c1830'); ell(ex + 0.5, eyy - 0.7, 0.35, 0.35); fs('#fff');
      line([[ex - 3.6, eyy - 3.4 - 0.3 * sm], [ex + 3 * 1, eyy - 4.2 + sd * 0.5 * 0 - 0.2]], 'rgba(170,180,205,1)', 0.8); line([[ex - 3.2, eyy], [ex + 3.4, eyy - 0.5 * sd - 0.6]], 'rgba(30,30,50,0.9)', 0.6); }
    if (eg > 0) glow14([ex, eyy], dk > 0.5 ? 6 : 5 + 5 * eg, '150,215,255', (dk > 0.5 ? 0.8 : 0.35) * eg); }
  if (dk < 0.5) { line([[HD[0] - 0.4, HD[1] + 1.5], [HD[0] - 1.2, HD[1] + 5.2], [HD[0] + 0.8, HD[1] + 5.6]], 'rgba(170,140,130,0.8)', 0.6);
    ctx.beginPath(); ctx.moveTo(HD[0] - 4.2 - 1 * sm, HD[1] + 9.2 - 1.6 * sm); ctx.quadraticCurveTo(HD[0], HD[1] + 9.4 + 2.6 * sm, HD[0] + 4.2 + 1 * sm, HD[1] + 9.2 - 1.6 * sm); ctx.strokeStyle = 'rgba(150,60,80,1)'; ctx.lineWidth = 1.1; ctx.lineCap = 'round'; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(HD[0] - 3.4, HD[1] + 9.1 - 1.2 * sm); ctx.quadraticCurveTo(HD[0], HD[1] + 8.2, HD[0] + 3.4, HD[1] + 9.1 - 1.2 * sm); ctx.quadraticCurveTo(HD[0], HD[1] + 10.4 + 2.2 * sm, HD[0] - 3.4, HD[1] + 9.1 - 1.2 * sm); fs('rgba(190,96,112,0.85)');
    if (sm > 0.3) for (const sd of [-1, 1]) line([[HD[0] + sd * (5.6 + sm), HD[1] + 7.2 - sm], [HD[0] + sd * (6.2 + sm), HD[1] + 8.8 - sm]], `rgba(170,130,120,${0.7 * sm})`, 0.5); }
  // the crown of white branches with a pale gem
  line([[HD[0] - 11, HD[1] - 8], [HD[0], HD[1] - 12.5], [HD[0] + 11, HD[1] - 8]], C('#ffffff'), 2.2);
  for (let k = -3; k <= 3; k++) { const b = [HD[0] + k * 3.5, HD[1] - 11.5 + Math.abs(k) * 1.1], len = 24 - Math.abs(k) * 4.4, tip = [b[0] + k * 3.4, b[1] - len]; line([b, [b[0] + k * 1.2, b[1] - len * 0.55], tip], C('#ffffff'), 1.8 - Math.abs(k) * 0.2);
    if (Math.abs(k) < 3) { const m = [b[0] + k * 1.2, b[1] - len * 0.55]; line([m, [m[0] + (k >= 0 ? 4 : -4), m[1] - 5]], C('#ffffff'), 0.9); if (k) line([m, [m[0] - (k > 0 ? 3 : -3), m[1] - 4]], C('#ffffff'), 0.8); } }
  ell(HD[0], HD[1] - 12.5, 2.2, 2.6); fs(dk > 0.5 ? 'rgba(170,225,255,0.9)' : 'rgba(160,225,255,1)', '#fff', 0.5); glow14([HD[0], HD[1] - 12.5], 8, '150,215,255', 0.45);
  if (dk < 0.5) addLight(X, Y, 118, 120, [0.7, 0.85, 1], 0.25);
}
function drawThroneFx14(t) {                                                            // a shaft of moonlight on the throne, drifting motes
  const T = D14.throne, X = T.x, Y = T.y, dk = sv('qdark14', 0), a = dk > 0.5 ? 0.35 : 1;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const top = L8(X - 160, Y - 80, 1200), b = L8(X, Y + 20, 0); const g = ctx.createLinearGradient(top[0], top[1], b[0], b[1]); g.addColorStop(0, `rgba(170,205,255,${0.16 * a})`); g.addColorStop(1, 'rgba(170,205,255,0)');
  ctx.fillStyle = g; poly([[top[0] - 60, top[1]], [top[0] + 60, top[1]], [b[0] + 190, b[1] + 40], [b[0] - 190, b[1] + 40]]); ctx.fill();
  for (let k = 0; k < 70; k++) { const u = (t * 0.04 + hash(k, 1491)) % 1, x = X + (hash(k, 1492) - 0.5) * 900 + Math.sin(t * 0.6 + k) * 14, yy = Y + 500 - hash(k, 1493) * 900, p = L8(x, yy, 20 + u * 260); ell(p[0], p[1], 1.6 + hash(k, 1494) * 1.6, 1.6 + hash(k, 1494) * 1.6); fs(`rgba(215,232,255,${0.8 * a * Math.sin(PI * u)})`); }
  ctx.restore();
  if (dk < 0.5) addLight(X, Y + 20, 40, 420, [0.7, 0.82, 1], 0.3);
}

function drawThronePaintFx14(t) {                                                       // life over the painting: light rays, twinkles, ripples, the Queen's eyes, the flying page
  const dk = sv('qdark14', 0), ey = clamp(sv('qeyes14', 0)), pg = clamp(sv('qpage14', 0)), a = 1 - 0.85 * dk;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 5; k++) { const x0 = 40 + k * 150 + Math.sin(t * 0.25 + k) * 30, p0 = qw14(x0 - 160, 300), p1 = qw14(x0 + 240, 1300), w = 9 + 5 * hash(k, 1501), al = (0.05 + 0.04 * Math.sin(t * 0.7 + k * 2)) * a;
    const g = ctx.createLinearGradient(p0[0], p0[1], p1[0], p1[1]); g.addColorStop(0, `rgba(190,220,255,${al * 2})`); g.addColorStop(1, 'rgba(190,220,255,0)'); ctx.fillStyle = g; poly([[p0[0] - w, p0[1]], [p0[0] + w, p0[1]], [p1[0] + w * 3, p1[1]], [p1[0] - w * 3, p1[1]]]); ctx.fill(); }
  for (let k = 0; k < 110; k++) { const px = hash(k, 1502) * 941, py = 330 + hash(k, 1503) * 1340, p = qw14(px + Math.sin(t * 0.5 + k) * 6, py - ((t * 4 + k * 13) % 40)), tw = Math.max(0, Math.sin(t * (1.5 + hash(k, 1504) * 2) + k * 1.9)), r = (0.25 + 0.5 * hash(k, 1505)) * (0.5 + tw);
    if (Math.abs(px - 471) < 70 && py < 640 && py > 440) continue;
    ell(p[0], p[1], r, r); fs(`rgba(${k % 3 ? '255,244,200' : '190,225,255'},${0.9 * tw * a})`);
    if (k % 6 === 0) { const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r * 5); g.addColorStop(0, `rgba(210,230,255,${0.45 * tw * a})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], r * 5, 0, 2 * PI); ctx.fill(); } }
  for (const [rx, ry] of [[130, 1335], [860, 1280], [690, 1025], [40, 1640], [880, 1640], [800, 690]]) { const u = (t * 0.35 + hash(rx, 1506)) % 1, p = qw14(rx, ry); ell(p[0], p[1], (6 + 22 * u) * QS14 * 2, (3 + 11 * u) * QS14 * 2); fs(null, `rgba(120,200,255,${0.5 * (1 - u) * a})`, 0.35); }
  // the Queen's eyes
  if (ey > 0) for (const [ex, eyy] of [[460, 496.8], [483, 496.8]]) { const p = qw14(ex, eyy), r = (dk > 0.5 ? 1.5 : 1.1) + 1.4 * ey, g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r);
    g.addColorStop(0, `rgba(235,248,255,${(dk > 0.5 ? 1 : 0.85) * ey})`); g.addColorStop(0.35, `rgba(110,190,255,${0.7 * ey})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 2 * PI); ctx.fill();
    const fl = ey * (0.7 + 0.3 * Math.sin(t * 5)); line([[p[0] - 2.6 * fl, p[1]], [p[0] + 2.6 * fl, p[1]]], `rgba(190,230,255,${0.7 * ey})`, 0.12); line([[p[0], p[1] - 1.3 * fl], [p[0], p[1] + 1.3 * fl]], `rgba(190,230,255,${0.6 * ey})`, 0.1); }
  if (ey > 0 && dk < 0.5) { const p = qw14(472.5, 464), g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 2.4); g.addColorStop(0, `rgba(200,240,255,${0.8 * ey})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], 2.4, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
  // the last page rises from the elder's hands to the Queen
  if (pg > 0) { const e = pg * pg * (3 - 2 * pg), p0 = qw14(482, 925), p1 = qw14(585, 560), p = [lerp(p0[0], p1[0], e) + Math.sin(e * PI) * 7, lerp(p0[1], p1[1], e)], sc_ = lerp(0.6, 2.7, e), rot = 0.12 + Math.sin(t * 2) * 0.05 + (1 - e) * 0.5;
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let k = 0; k < 14; k++) { const u = k / 14, q = [lerp(p0[0], p[0], u) + Math.sin(u * e * PI) * 7 * u, lerp(p0[1], p[1], u)]; ell(q[0], q[1], 0.5 + 0.5 * u, 0.5 + 0.5 * u); fs(`rgba(255,226,160,${0.5 * u * (1 - e * 0.6)})`); }
    const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 16 * sc_); g.addColorStop(0, 'rgba(255,220,150,0.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], 16 * sc_, 0, 2 * PI); ctx.fill(); ctx.restore();
    ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(rot); ctx.scale(sc_, sc_);
    ctx.beginPath(); ctx.moveTo(-4.6, -6.4); ctx.lineTo(5, -6.2); ctx.lineTo(4.8, 6.4); ctx.lineTo(-4.4, 6.4); for (let k = 0; k <= 10; k++) ctx.lineTo(-5 + (k % 2 ? 0.7 : 0), 6.4 - k * 1.28); ctx.closePath(); fs('#ead9b0', '#6a4a24', 0.25);
    ell(0.2, 1.6, 2.5, 1.6); fs(null, 'rgba(52,34,20,0.95)', 0.22); for (let k = 0; k < 10; k++) { const aa = k * 0.63; ell(0.2 + Math.cos(aa) * 3.6, 1.6 + Math.sin(aa) * 2.6, 0.22, 0.3); fs('rgba(52,34,20,0.8)'); }
    poly([[0.2, -3.2], [-3.2, -4.6], [-2, -3.5], [-2.8, -3.3], [-0.8, -2.9], [1.2, -2.9], [3.2, -3.3], [2.4, -3.5], [3.6, -4.6]]); fs('rgba(52,34,20,0.95)');
    ell(0.2, 1.6, 3.5, 2.5); fs(null, 'rgba(170,20,15,0.95)', 0.35);
    ctx.restore(); }
}
