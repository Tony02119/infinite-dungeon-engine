// =================================================================== Day 22 additions (20 Nov 2026)
// THE SUPREME SORCERER (top comment, @ali_aldarwish_15, "day 17 of asking"): a sorcerer of time magic. At six in the morning time stops (arrows,
// rain and birds frozen in the air). He arrives at the School of Magic, the old wizard bows, a tower falls and he rebuilds it stone by stone, then he
// draws a clock circle around the whole city and a golden dome of time closes over it. Arrows fired at it stop in the air. His protégé: @shuvra65187.
// ST keys: built22 · freeze22 (0..1 time stopped: frozen rain and a golden ripple) · fx22 fy22 (where the ripple starts) · tow22 (0 standing .. 1 fallen;
//          drive it back to 0 to rewind) · ring22 (0..1 the clock circle drawn on the ground) · dome22 (0..1 the dome rises and closes) · dglow22 (dome glow)
//          arrows22 (0..1 arrows flying in from the north; they stop at the dome) · eyes22 (0..1 the eyes in the north; look22 0..1 they look away)
let D22 = null;
const TGOLD = '255,206,90', TGOLDW = '255,240,190';
function day22Data() {
  if (!D22) return;
  const d21 = C3.day21_count || 0;
  for (const h of H3) if (d21 && h.n - 5000 >= d21) { h.day = 22; h.k22 = h.n - 5000 - d21; }
}
function drawGround22(t, box) {
  if (!D22) return; const r = clamp(sv('ring22', 0)), R = D22.dome.r;
  if (r > 0.01) { ctx.save();                                                             // the clock circle drawn on the ground round the whole city
    const a1 = -PI / 2 + r * 2 * PI; ctx.globalCompositeOperation = 'lighter';
    for (const [w, a] of [[60, 0.18], [22, 0.5], [7, 0.95]]) { ctx.beginPath(); ctx.arc(0, 0, R, -PI / 2, a1); ctx.strokeStyle = `rgba(${w > 30 ? TGOLD : TGOLDW},${a})`; ctx.lineWidth = w; ctx.stroke(); }
    ctx.beginPath(); ctx.arc(0, 0, R - 160, -PI / 2, a1); ctx.strokeStyle = `rgba(${TGOLD},0.55)`; ctx.lineWidth = 6; ctx.stroke();
    for (let k = 0; k < 60; k++) { const a = -PI / 2 + k / 60 * 2 * PI; if (a > a1) break; const big = k % 5 === 0, r0 = R - (big ? 150 : 70); line([[Math.cos(a) * r0, Math.sin(a) * r0], [Math.cos(a) * (R - 10), Math.sin(a) * (R - 10)]], `rgba(${TGOLDW},0.9)`, big ? 16 : 6); }
    const NUM = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']; ctx.font = 'bold 150px serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    for (let k = 0; k < 12; k++) { const a = -PI / 2 + k / 12 * 2 * PI; if (a > a1) break; ctx.fillStyle = `rgba(${TGOLDW},0.95)`; ctx.fillText(NUM[k], Math.cos(a) * (R - 300), Math.sin(a) * (R - 300)); }
    const tip = [Math.cos(a1) * R, Math.sin(a1) * R]; if (r < 0.999) { glow16(tip, 300, TGOLD, 0.9); }
    ctx.restore(); }
}
// ---------------------------------------------------------------- the practice tower (falls, then rewinds stone by stone)
function tower22(t) {
  const [tx, ty] = D22.tower, u = clamp(sv('tow22', 0)), N = 14, rv = sv('rew22', 0);
  ell(tx + 4, ty + 4, 30, 14); fs('rgba(0,0,0,0.3)');
  for (let k = 0; k < N; k++) { const h0 = k * 9, dirx = (hash(k, 2201) - 0.3) * 160, diry = (hash(k, 2202) - 0.2) * 70, f = clamp(u * 1.4 - (N - 1 - k) * 0.03), e = f * f;
    const x = tx + dirx * e, y = ty + diry * e, z = h0 * (1 - e) + 4 * e, rot = (hash(k, 2203) - 0.5) * 2.4 * e; const p = P(x, y, z);
    ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(rot);
    const w = 22 - k * 0.4; ctx.fillStyle = css([0.66, 0.62, 0.56].map(v => v * (0.9 + 0.12 * hash(k, 2204)))); ctx.fillRect(-w, -9, 2 * w, 9); ctx.strokeStyle = 'rgba(40,34,28,0.9)'; ctx.lineWidth = 1.2; ctx.strokeRect(-w, -9, 2 * w, 9);
    line([[-w * 0.3, -9], [-w * 0.3, 0]], 'rgba(40,34,28,0.5)', 0.8); line([[w * 0.4, -9], [w * 0.4, 0]], 'rgba(40,34,28,0.5)', 0.8);
    if (rv > 0.01 && f > 0.02 && f < 0.98) { ctx.strokeStyle = `rgba(${TGOLDW},${0.9 * rv})`; ctx.lineWidth = 2.5; ctx.strokeRect(-w - 2, -11, 2 * w + 4, 13); }
    ctx.restore();
    if (rv > 0.01 && f > 0.02 && f < 0.98) glow16(p, 30, TGOLD, 0.5 * rv); }
  const top = P(tx, ty, N * 9 * (1 - clamp(u * 1.4)) + 4); if (u < 0.05) { poly([[top[0] - 18, top[1]], [top[0] + 18, top[1]], [top[0], top[1] - 40]]); fs('#6a3a2a', '#2a160c', 1.2); }
  if (u > 0.02 && u < 0.98 && !rv) dustAt(tx, ty, 90, 0.8 * u, Math.floor(t * 4));
}
// ---------------------------------------------------------------- frozen time: rain, arrows, birds
function frozen22(t) {
  const f = clamp(sv('freeze22', 0)); if (f <= 0.01) return; const cx = sv('fx22', 0), cy = sv('fy22', 0), T = sv('ft22', 0) + (1 - f) * t;
  const span = 1600 / Math.max(0.05, sc / 1.714);
  const px = 1 / Math.max(0.02, sc);                                                     // one screen pixel in world units
  for (let k = 0; k < 420; k++) { const x = cx + (hash(k, 2211) - 0.5) * span, y = cy + (hash(k, 2212) - 0.5) * span * 1.8;      // raindrops hanging in the air
    const L = (55 + 35 * hash(k, 2214)) * px, fall = (1 - f) * ((t * 900 * px + hash(k, 2213) * 4000 * px) % (span * 1.8));
    const yy = y + fall; line([[x, yy], [x + 4 * px, yy + L]], `rgba(205,228,255,${0.6 + 0.3 * f})`, 5 * px); ell(x + 4 * px, yy + L + 3 * px, 6 * px, 8 * px); fs(`rgba(235,247,255,${0.7 + 0.3 * f})`);
    if (f > 0.5) glow16([x + 3 * px, yy + L], 12 * px, TGOLD, 0.25 * f); }
  if (f > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(90,70,20,${0.18 * f})`; ctx.fillRect(cx - span, cy - span * 1.2, span * 2, span * 2.4); ctx.restore(); }
  const ra = sv('rip22', 0); if (ra > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let k = 0; k < 3; k++) { const rr = (ra * 1.2 - k * 0.15) * span * 0.9; if (rr <= 0) continue; ctx.beginPath(); ctx.ellipse(cx, cy, rr, rr * 0.86, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(${TGOLD},${0.6 * (1 - ra) + 0.15})`; ctx.lineWidth = 10 - k * 3; ctx.stroke(); } ctx.restore(); }
}
function frozenThings22(t) {                                                              // an arrow, a bird and a falling leaf, stopped in the air in front of the camera
  const f = clamp(sv('freeze22', 0)), list = D22.frozen || []; if (!list.length) return;
  for (const o of list) { const p = P(o[0], o[1], o[2]); const kind = o[3];
    if (kind === 'arrow') { line([[p[0] - 30, p[1] + 10], [p[0] + 30, p[1] - 10]], '#6a4a28', 3); poly([[p[0] + 30, p[1] - 15], [p[0] + 42, p[1] - 14], [p[0] + 31, p[1] - 5]]); fs('#c8c8c8', '#333', 1); for (const s of [-1, 1]) line([[p[0] - 30, p[1] + 10], [p[0] - 38, p[1] + 10 + s * 7]], '#e8e0d0', 2.5); }
    else if (kind === 'bird') { const w = f > 0.5 ? 0.6 : Math.sin(t * 14); ctx.beginPath(); ctx.moveTo(p[0] - 22, p[1] - 10 * w); ctx.quadraticCurveTo(p[0] - 10, p[1] - 4, p[0], p[1]); ctx.quadraticCurveTo(p[0] + 10, p[1] - 4, p[0] + 22, p[1] - 10 * w); ctx.strokeStyle = '#2a2a2a'; ctx.lineWidth = 3.5; ctx.stroke(); }
    if (f > 0.02) { glow16(p, 50, TGOLD, 0.35 * f); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.arc(p[0], p[1], 34, 0, 2 * PI); ctx.strokeStyle = `rgba(${TGOLDW},${0.5 * f})`; ctx.lineWidth = 2; ctx.stroke(); ctx.restore(); } }
}
// ---------------------------------------------------------------- the dome of time
function dome22(t) {
  const d = clamp(sv('dome22', 0)); if (d <= 0.01) return; const R = D22.dome.r, H = D22.dome.h * 0.7, gl = sv('dglow22', 1);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const latMax = d * PI / 2;                                                                // it rises from the ground ring and closes at the top
  const fill = ctx.createRadialGradient(0, -H * 0.55, R * 0.1, 0, -H * 0.3, R * 1.05); fill.addColorStop(0, `rgba(255,220,130,${0.05 * gl})`); fill.addColorStop(0.8, `rgba(255,200,90,${0.07 * gl})`); fill.addColorStop(1, `rgba(255,190,80,${0.16 * gl})`);
  ctx.beginPath(); ctx.ellipse(0, 0, R, R, 0, 0, PI); for (let k = 0; k <= 40; k++) { const ph = latMax * k / 40, r = R * Math.cos(ph), yy = -H * Math.sin(ph); } ctx.closePath();
  ctx.beginPath(); ctx.moveTo(-R, 0); for (let k = 0; k <= 60; k++) { const a = PI + k / 60 * PI, ph = latMax; ctx.lineTo(Math.cos(a) * R * Math.max(Math.cos(ph), 0.0), Math.sin(a) * R * 0.0 - H * Math.sin(ph) * Math.sin(-a + PI) * 0 + Math.sin(a) * R); }
  ctx.closePath();
  // envelope: base circle front half + the silhouette of the lifted latitude circles
  ctx.beginPath(); const N = 90;
  for (let k = 0; k <= N; k++) { const a = PI + k / N * PI; let best = 1e9, bx = 0; for (let j = 0; j <= 16; j++) { const ph = latMax * j / 16, r = R * Math.cos(ph), yy = -H * Math.sin(ph) + Math.sin(a) * r; if (yy < best) { best = yy; bx = Math.cos(a) * r; } } k ? ctx.lineTo(bx, best) : ctx.moveTo(bx, best); }
  ctx.lineTo(R, 0); ctx.ellipse(0, 0, R, R, 0, 0, PI); ctx.closePath(); ctx.fillStyle = fill; ctx.fill();
  for (let j = 0; j <= 8; j++) { const ph = latMax * j / 8, r = R * Math.cos(ph), yy = -H * Math.sin(ph); if (r < 20) continue; ctx.beginPath(); ctx.ellipse(0, yy, r, r, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(${TGOLD},${(j === 0 ? 0.6 : 0.22) * gl})`; ctx.lineWidth = j === 0 ? 40 : 14; ctx.stroke(); }
  for (let m = 0; m < 24; m++) { const a = m / 24 * 2 * PI + t * 0.03; ctx.beginPath(); for (let j = 0; j <= 20; j++) { const ph = latMax * j / 20, r = R * Math.cos(ph), x = Math.cos(a) * r, y = Math.sin(a) * r - H * Math.sin(ph); j ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.strokeStyle = `rgba(${TGOLD},${0.18 * gl})`; ctx.lineWidth = 10; ctx.stroke(); }
  if (d > 0.97) { const top = [0, -H], hs = [[t * 0.05, R * 0.55, 30], [t * 0.6, R * 0.8, 18]];               // the hands of the clock turning on the top of the dome
    for (const [a, L, w] of hs) { line([top, [top[0] + Math.cos(a) * L, top[1] + Math.sin(a) * L * 0.6]], `rgba(${TGOLDW},${0.55 * gl})`, w); } glow16(top, 260, TGOLD, 0.5 * gl); }
  ctx.restore();
}
function arrows22(t) {                                                                    // arrows flying from the north forest; they stop on the dome with a golden ripple
  const a = clamp(sv('arrows22', 0)); if (a <= 0.01) return; const R = D22.dome.r, H = D22.dome.h * 0.7;
  for (let k = 0; k < 26; k++) { const x = -900 + 1800 * hash(k, 2231), st = hash(k, 2232) * 0.5, u = clamp((a - st) / 0.35);
    const yHit = -Math.sqrt(Math.max(0, R * R - x * x)) - H * 0.35 * (1 - Math.abs(x) / R), y0 = yHit - 1600, y = lerp(y0, yHit, u), z = 200;
    if (u <= 0) continue; const p = [x, y - z * 0.7]; line([[p[0], p[1] - 90], p], '#3a2a18', 9); poly([[p[0] - 12, p[1]], [p[0] + 12, p[1]], [p[0], p[1] + 28]]); fs('#bbb', '#222', 2); for (const sd of [-1, 1]) line([[p[0], p[1] - 90], [p[0] + sd * 12, p[1] - 106]], '#eee', 5);
    if (u >= 1) { const rr = 30 + 60 * hash(k, 2233); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.ellipse(p[0], p[1] + 10, rr, rr * 0.45, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(${TGOLDW},0.8)`; ctx.lineWidth = 4; ctx.stroke(); glow16([p[0], p[1] + 10], rr * 1.6, TGOLD, 0.45); ctx.restore(); } }
}
function eyes22(t) {
  const w = clamp(sv('eyes22', 0)); if (w <= 0.01) return; const lk = clamp(sv('look22', 0)), x = sv('ex22', 0) - 120 * lk, y = sv('ey22', -8000), op = 1 - lk * 0.9;
  for (const sd of [-1, 1]) { const e = [x + sd * 70, y]; glow16(e, 120 * w * op, '120,200,255', 0.5 * w * op); ell(e[0] - 10 * lk, e[1], 26, 9 * op); fs(`rgba(225,245,255,${w * op})`); addLightP(e, 260, [0.55, 0.8, 1], 1.2 * w * op); }
}
// ---------------------------------------------------------------- the Supreme Sorcerer and his protégé
function sorc22(x, y, t, i, e) {
  const K = e.k || 1.6, f = face16(e), bob = 0.3 * Math.sin(t * 2 + i), cast = clamp(e.cast || 0), z = e.z || 0, Q = F16(x, y, K, f, z);
  ell(x + 1, y + 1, 5 * K, 2.6 * K); fs('rgba(0,0,0,0.35)');
  const hb = Q(0, 22 + bob); const RG = 9 * K;                                                // the clock halo behind him
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (const [r, w, sp] of [[RG, 0.6 * K, 0.4], [RG * 0.7, 0.4 * K, -0.9]]) { ctx.beginPath(); ctx.arc(hb[0], hb[1], r, 0, 2 * PI); ctx.strokeStyle = `rgba(${TGOLD},${0.75})`; ctx.lineWidth = w; ctx.stroke();
    for (let k = 0; k < 12; k++) { const a = k / 12 * 2 * PI + t * sp; line([[hb[0] + Math.cos(a) * r * 0.9, hb[1] + Math.sin(a) * r * 0.9], [hb[0] + Math.cos(a) * r * 1.08, hb[1] + Math.sin(a) * r * 1.08]], `rgba(${TGOLDW},0.9)`, 0.35 * K); } }
  line([hb, [hb[0] + Math.cos(t * 0.8) * RG * 0.55, hb[1] + Math.sin(t * 0.8) * RG * 0.55]], `rgba(${TGOLDW},0.9)`, 0.45 * K); line([hb, [hb[0] + Math.cos(t * 5) * RG * 0.8, hb[1] + Math.sin(t * 5) * RG * 0.8]], `rgba(${TGOLDW},0.9)`, 0.3 * K); glow16(hb, RG * 1.4, TGOLD, 0.35 + 0.4 * cast); ctx.restore();
  poly([Q(-6, 0), Q(6, 0), Q(3.6, 14 + bob), Q(-3.6, 14 + bob)]); fs('#1b2350', '#0a0e24', 0.5 * K);                                  // the long robe, midnight blue
  poly([Q(-6, 0), Q(6, 0), Q(5.2, 2.2), Q(-5.2, 2.2)]); fs(`rgba(${TGOLD},1)`);                                                         // gold hem
  line([Q(0, 1), Q(0, 13.5 + bob)], `rgba(${TGOLD},0.95)`, 0.5 * K);
  for (let k = 0; k < 3; k++) { const c = Q(-2.5 + k * 2.5, 6 + (k % 2) * 3); ctx.beginPath(); ctx.arc(c[0], c[1], 1 * K, 0, 2 * PI); ctx.strokeStyle = `rgba(${TGOLD},0.9)`; ctx.lineWidth = 0.25 * K; ctx.stroke(); line([c, [c[0], c[1] - 0.8 * K]], `rgba(${TGOLD},0.9)`, 0.2 * K); }   // little clocks embroidered
  poly([Q(-4.4, 13 + bob), Q(4.4, 13 + bob), Q(3.2, 17 + bob), Q(-3.2, 17 + bob)]); fs('#24306a', '#0a0e24', 0.4 * K);                // mantle
  const hd = Q(0.3, 19.2 + bob); ell(hd[0], hd[1], 2.4 * K, 2.6 * K); fs(css([0.80, 0.62, 0.46]), 'rgba(60,40,30,0.7)', 0.3 * K);
  poly([[hd[0] - 3.4 * K, hd[1] + 0.4 * K], [hd[0], hd[1] - 4.2 * K], [hd[0] + 3.4 * K, hd[1] + 0.4 * K], [hd[0] + 2.6 * K, hd[1] - 1.2 * K], [hd[0] - 2.6 * K, hd[1] - 1.2 * K]]); fs('#1b2350', '#0a0e24', 0.3 * K);   // the hood
  for (const sd of [-1, 1]) { ell(hd[0] + sd * 0.9 * K + f * 0.5 * K, hd[1] + 0.2 * K, 0.42 * K, 0.36 * K); fs(`rgba(${TGOLDW},1)`); }   // eyes glowing gold
  glow16([hd[0] + f * 0.5 * K, hd[1]], 3 * K, TGOLD, 0.4 + 0.4 * cast);
  const sb = Q(5.2, 0), stt = Q(5.6 + cast * 0.8, 24 + cast * 6 + bob); line([sb, stt], '#3a2614', 0.8 * K);                          // the staff with an hourglass
  const hg = stt; poly([[hg[0] - 1.6 * K, hg[1] - 2.4 * K], [hg[0] + 1.6 * K, hg[1] - 2.4 * K], [hg[0], hg[1]], [hg[0] + 1.6 * K, hg[1] + 2.4 * K], [hg[0] - 1.6 * K, hg[1] + 2.4 * K], [hg[0], hg[1]]]); fs(`rgba(255,235,170,0.95)`, `rgba(${TGOLD},1)`, 0.3 * K);
  glow16(hg, 6 * K, TGOLD, 0.6 + 0.4 * cast); addLightP(hg, 60 * K, [1, 0.85, 0.5], 0.8 + cast);
  if (cast > 0.02) { const h2 = Q(-5 - 2 * cast, 20 + 4 * cast + bob); line([Q(-3, 15 + bob), h2], '#24306a', 0.9 * K); glow16(h2, 7 * K * cast, TGOLD, 0.8 * cast); }
  return true;
}
function protege22(x, y, t, i, e) {
  const K = e.k || 1.25, f = face16(e), bob = 0.3 * Math.sin(t * 2.2 + i), Q = F16(x, y, K, f, e.z || 0);
  ell(x + 1, y + 1, 4 * K, 2.2 * K); fs('rgba(0,0,0,0.35)');
  poly([Q(-4.4, 0), Q(4.4, 0), Q(2.8, 12 + bob), Q(-2.8, 12 + bob)]); fs('#3a5aa8', '#16224a', 0.4 * K); poly([Q(-4.4, 0), Q(4.4, 0), Q(3.8, 1.6), Q(-3.8, 1.6)]); fs(`rgba(${TGOLD},0.9)`);
  const hd = Q(0.2, 14.6 + bob); ell(hd[0], hd[1], 2.3 * K, 2.5 * K); fs(css([0.86, 0.70, 0.54]), 'rgba(60,40,30,0.7)', 0.3 * K); ell(hd[0], hd[1] - 1.5 * K, 2.5 * K, 1.4 * K); fs('#2a1a10');
  for (const sd of [-1, 1]) { ell(hd[0] + sd * 0.8 * K + f * 0.5 * K, hd[1] + 0.2 * K, 0.35 * K, 0.35 * K); fs('#1a1a1a'); }
  const bk = Q(-3.4, 8 + bob); poly([[bk[0] - 2.2 * K, bk[1] - 1.6 * K], [bk[0] + 2.2 * K, bk[1] - 1.6 * K], [bk[0] + 2.2 * K, bk[1] + 1.6 * K], [bk[0] - 2.2 * K, bk[1] + 1.6 * K]]); fs('#6a2a1a', `rgba(${TGOLD},1)`, 0.3 * K);   // a book
  const hg = Q(3.4, 9 + bob); ell(hg[0], hg[1], 1.1 * K, 1.1 * K); fs(`rgba(${TGOLDW},0.95)`); glow16(hg, 4 * K, TGOLD, 0.6);                                             // a small light in his hand
  return true;
}
function unit22(kind, x, y, t, i, extra) {
  extra = extra || {}; i = Math.abs(Math.round(i));
  if (kind === 'sorc') return sorc22(x, y, t, i, extra);
  if (kind === 'protege') return protege22(x, y, t, i, extra);
  if (kind === 'oldbow') { const b = clamp(extra.bow || 0), f = extra.face || 1, p = P(x, y, 0); ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(f * 0.45 * b); ctx.translate(-p[0], -p[1]); unit13('oldwiz', x, y, t, i, extra); ctx.restore(); return true; }
  return false;
}
function draws22(box, draw) {
  if (!D22) return;
  const [tx, ty] = D22.tower; if (inBox(tx, ty, box, 250)) draw.push([ty, 48, { h: 'tower' }]);
  if (sv('freeze22', 0) > 0.01) draw.push([1e6 - 2, 48, { h: 'frozen' }]);
  if ((D22.frozen || []).length && sv('things22', 0) > 0.5) draw.push([1e6 - 2, 48, { h: 'things' }]);
  if (sv('arrows22', 0) > 0.01) draw.push([1e6 - 1, 48, { h: 'arrows' }]);
  if (sv('dome22', 0) > 0.01) draw.push([1e6 + 2, 48, { h: 'dome' }]);
  if (sv('eyes22', 0) > 0.01) draw.push([1e6 + 3, 48, { h: 'eyes' }]);
}
function drawPart22(o, t) {
  if (o.h === 'tower') tower22(t); else if (o.h === 'frozen') frozen22(t); else if (o.h === 'things') frozenThings22(t); else if (o.h === 'arrows') arrows22(t); else if (o.h === 'dome') dome22(t); else if (o.h === 'eyes') eyes22(t);
}
