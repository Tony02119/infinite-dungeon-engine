// =================================================================== Day 20 additions (18 Nov 2026)
// THE SLEEPING GIANT (top comment, @d4vi_4r4uj0, "day 16 of asking"): a mountain east of the walls, right next to the dwarves, was a giant of stone
// asleep for ages. The cracks begin to glow, the mountain trembles, the face emerges, the giant sits up, stands, walks to the east gate of the
// Second Wall, kneels, takes an apple from the Chosen One, and sits down beside the wall for the night as the protector of the village.
// Design (after the producer's schematic): warm layered stone with strata, lichen and thick moss, amber cracks that glow when he wakes, a stern
// square face with a heavy brow and pupil-less amber eyes, moss for hair, a beard of hanging moss, glowing spiral runes on both shoulders, forest
// on the shoulders, waterfalls pouring from the shoulders with mist at his feet, big flat hands with long rectangular fingers.
// ST keys: built20 · gx20 gy20 (where his feet are) · gpose20 (0 lying = the mountain · 1 sitting · 2 standing · 3 kneeling · 4 sitting at the wall;
//          fractions blend) · gwalk20 (walk phase, radians; 0 = still) · gcrack20 (0..1 the cracks glow) · geyes20 (0..1 eyes open) ·
//          glook20 (0..1 head turned north) · ghand20 (0..1 right hand down on the ground, palm up) · glift20 (0..1 right hand up to the shoulder) ·
//          gwater20 (0..1 waterfalls) · gmist20 (0..1 mist at the feet) · gpool20 (0..1 the pool and stream left where he lay) ·
//          ghole20 (0..1 the hollow he left) · gclue20 (0..1 the second face in the hollow) · gtree20 (speaking tree, off) · gwarm20 (warm eyes)
let D20 = null;
const GK = 26;                                                                            // world units per giant unit (he stands about 1,250 tall)
const GPARTS = ['luarm', 'ruarm', 'lfarm', 'rfarm', 'lshoulder', 'rshoulder', 'neck', 'lthigh', 'rthigh', 'lshin', 'rshin', 'lfoot', 'rfoot', 'hips', 'belly', 'chest', 'head', 'lhand', 'rhand'];
// poses: [dx, dy, up, rx, ry] in giant units (dx east, dy south, up height)
const GPOSE = {
  //            lie (head west, on his back)   sit (legs south)         stand                   kneel (right knee down)   sit at the wall
  head:      [[-26, 0, 7, 5.6, 5.2],      [0, 0, 29, 5.6, 5.2],   [0, 0, 45, 5.6, 5.2],   [0, 3, 35, 5.6, 5.2],   [0, 0, 29, 5.6, 5.2]],
  neck:      [[-20, 0, 6, 3.5, 2.8],      [0, 0, 24, 3.5, 2.5],   [0, 0, 40, 3.5, 2.5],   [0, 2, 30, 3.5, 2.5],   [0, 0, 24, 3.5, 2.5]],
  lshoulder: [[-15, 6, 8, 5, 4.2],        [-11, 0, 21, 5, 4.2],   [-11, 0, 37, 5, 4.2],   [-11, 2, 27, 5, 4.2],   [-11, 0, 21, 5, 4.2]],
  rshoulder: [[-15, -6, 8, 5, 4.2],       [11, 0, 21, 5, 4.2],    [11, 0, 37, 5, 4.2],    [11, 2, 27, 5, 4.2],    [11, 0, 21, 5, 4.2]],
  chest:     [[-9, 0, 12, 11, 7],         [0, 0, 17, 11, 7],      [0, 0, 33, 11, 7],      [0, 2, 23, 11, 7],      [0, 0, 17, 11, 7]],
  belly:     [[-1, 0, 10, 9, 6],          [0, 0, 10, 9, 6],       [0, 0, 26, 9, 6],       [0, 0, 16, 9, 6],       [0, 0, 10, 9, 6]],
  hips:      [[6, 0, 8, 7.5, 4.5],        [0, 0, 4, 7.5, 4],      [0, 0, 20, 7.5, 4],     [0, 0, 10, 7.5, 4],     [0, 0, 4, 7.5, 4]],
  lthigh:    [[14, 3, 6, 6.5, 4.2],       [-4, 4, 3, 4.2, 6.5],   [-4, 0, 15, 4.2, 6.5],  [-4, -1, 6, 4.2, 6.5],  [-4, 4, 3, 4.2, 6.5]],
  rthigh:    [[14, -3, 6, 6.5, 4.2],      [4, 4, 3, 4.2, 6.5],    [4, 0, 15, 4.2, 6.5],   [4, 0, 8, 6.5, 4.2],    [4, 4, 3, 4.2, 6.5]],
  lshin:     [[22, 3.5, 4, 6.5, 3.6],     [-4.5, 9, 1.5, 3.6, 6], [-4.5, 0, 6, 3.6, 6.5], [-4.5, -3, 1.5, 6, 3.6], [-4.5, 9, 1.5, 3.6, 6]],
  rshin:     [[22, -3.5, 4, 6.5, 3.6],    [4.5, 9, 1.5, 3.6, 6],  [4.5, 0, 6, 3.6, 6.5],  [5.5, 4, 4, 3.6, 6],    [4.5, 9, 1.5, 3.6, 6]],
  lfoot:     [[28, 4, 3, 4, 2.5],         [-5, 14, 0, 5.5, 2.5],  [-5, 0, 0, 5.5, 2.5],   [-5, -6, 0, 5.5, 2.5],  [-5, 14, 0, 5.5, 2.5]],
  rfoot:     [[28, -4, 3, 4, 2.5],        [5, 14, 0, 5.5, 2.5],   [5, 0, 0, 5.5, 2.5],    [6, 8, 0, 5.5, 2.5],    [5, 14, 0, 5.5, 2.5]],
  luarm:     [[-14, 10, 4, 6, 3.6],       [-13.5, 1, 15, 3.6, 6], [-13.5, 0, 31, 3.6, 6], [-13.5, 1, 21, 3.6, 6], [-13.5, 1, 15, 3.6, 6]],
  ruarm:     [[-14, -10, 4, 6, 3.6],      [13.5, 1, 15, 3.6, 6],  [13.5, 0, 31, 3.6, 6],  [14, 3, 22, 3.6, 6],    [13.5, 1, 15, 3.6, 6]],
  lfarm:     [[-6, 11, 3, 6, 3.2],        [-15, 3, 8, 3.2, 6],    [-15, 0, 22, 3.2, 6],   [-15, 2, 14, 3.2, 6],   [-15, 3, 8, 3.2, 6]],
  rfarm:     [[-6, -11, 3, 6, 3.2],       [15, 3, 8, 3.2, 6],     [15, 0, 22, 3.2, 6],    [16, 8, 16, 3.2, 6],    [15, 3, 8, 3.2, 6]],
  lhand:     [[2, 10, 2, 3.6, 3.2],       [-15, 6, 1, 4, 3.4],    [-15.5, 0, 15, 3.6, 3.2], [-15.5, 3, 8, 3.6, 3.2], [-15, 6, 1, 4, 3.4]],
  rhand:     [[2, -10, 2, 3.6, 3.2],      [15, 6, 1, 4, 3.4],     [15.5, 0, 15, 3.6, 3.2],  [16, 13, 12, 3.6, 3.2],  [15, 6, 1, 4, 3.4]],
};
const GHAND_GROUND = [10, 20, 1], GHAND_SHOULDER = [12, 1, 30];                           // the right hand kneeling: on the ground palm up, then up at the shoulder
const GL = [0.74, 0.70, 0.60], GM = [0.56, 0.53, 0.46], GD = [0.34, 0.33, 0.30], GLINE = 'rgba(28,24,20,0.9)', AMBER = '255,176,60';
function day20Data() {
  if (!D20) return;
  const d19 = C3.day19_count || 0;
  for (const h of H3) if (d19 && h.n - 5000 >= d19) { h.day = 20; h.k20 = h.n - 5000 - d19; }
  if (D16) D16.clear = (D16.clear || []).concat(D20.clear || []);
}
function gpose20() {                                                                      // the blended pose: name -> [dx, dy, up, rx, ry]
  const p = clamp(sv('gpose20', 0), 0, 4), i = Math.min(3, Math.floor(p)), u = p - i, out = {};
  for (const n of GPARTS) { const a = GPOSE[n][i], b = GPOSE[n][i + 1]; out[n] = a.map((v, k) => lerp(v, b[k], u)); }
  const hd = clamp(sv('ghand20', 0)), lf = clamp(sv('glift20', 0));
  if (hd > 0 || lf > 0) { const g = GHAND_GROUND, s = GHAND_SHOULDER, tgt = [lerp(g[0], s[0], lf), lerp(g[1], s[1], lf), lerp(g[2], s[2], lf)], h = out.rhand, w = Math.max(hd, lf);
    h[0] = lerp(h[0], tgt[0], w); h[1] = lerp(h[1], tgt[1], w); h[2] = lerp(h[2], tgt[2], w);
    const fa = out.rfarm; fa[0] = lerp(fa[0], (h[0] + out.ruarm[0]) / 2 + 1, w); fa[1] = lerp(fa[1], (h[1] + out.ruarm[1]) / 2, w); fa[2] = lerp(fa[2], (h[2] + out.ruarm[2]) / 2, w); }
  const wk = sv('gwalk20', 0);
  if (wk) { const s = Math.sin(wk), c = Math.cos(wk);
    for (const [n, f] of [['lfoot', 1], ['lshin', 0.7], ['lthigh', 0.35]]) { out[n][1] += 4.5 * s * f; out[n][2] += 2.4 * Math.max(0, c) * f; }
    for (const [n, f] of [['rfoot', 1], ['rshin', 0.7], ['rthigh', 0.35]]) { out[n][1] -= 4.5 * s * f; out[n][2] += 2.4 * Math.max(0, -c) * f; }
    for (const [n, f] of [['lhand', 1], ['lfarm', 0.6], ['luarm', 0.25]]) out[n][1] -= 3 * s * f;
    for (const [n, f] of [['rhand', 1], ['rfarm', 0.6], ['ruarm', 0.25]]) out[n][1] += 3 * s * f;
    for (const n of ['hips', 'belly', 'chest', 'lshoulder', 'rshoulder', 'neck', 'head', 'luarm', 'ruarm', 'lfarm', 'rfarm', 'lhand', 'rhand']) out[n][2] += 0.9 * Math.abs(c); }
  return out;
}
function gpt20(part, dx, dy, up) { const gx = sv('gx20', D20.sleep[0]), gy = sv('gy20', D20.sleep[1]); return [gx + (part[0] + (dx || 0)) * GK, gy + (part[1] + (dy || 0)) * GK - 0.7 * (part[2] + (up || 0)) * GK]; }
function galive20() { return Math.max(clamp(sv('gcrack20', 0)), 0.75 * clamp(sv('geyes20', 0))); }
// ---------------------------------------------------------------- the stone
function gpath20(pts) { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); }
function gstone20(pts, seed, o) {                                                         // fill a carved stone shape: gradient, strata, lichen, moss, cracks (glowing when alive), snow or moss cap, outline
  o = o || {}; const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), w = x1 - x0, h = y1 - y0, lit = o.lit ?? 1, glow = o.glow || 0;
  if (w < 2 || h < 2) return;
  ctx.save(); gpath20(pts); ctx.clip();
  const g = o.vgrad ? ctx.createLinearGradient(0, y0, 0, y1) : ctx.createLinearGradient(x0, y0, x0 + w * 0.5, y1); g.addColorStop(0, css(GL.map(v => v * lit))); g.addColorStop(o.vgrad ? 0.6 : 0.45, css(GM.map(v => v * lit))); g.addColorStop(1, css(GD.map(v => v * lit))); ctx.fillStyle = g; ctx.fillRect(x0 - 2, y0 - 2, w + 4, h + 4);
  const nb = Math.max(3, Math.round(h / Math.max(14, w * 0.22)));                                                                               // strata
  for (let k = 0; k < nb; k++) { const yb = y0 + h * (k + 0.5) / nb + (hash(seed, k + 11) - 0.5) * h * 0.12, bw = h / nb * (0.3 + 0.3 * hash(seed, k + 12)), sl = (hash(seed, k + 13) - 0.5) * h * 0.12, wb = (hash(seed, k + 14) - 0.5) * h * 0.1;
    ctx.beginPath(); ctx.moveTo(x0 - 4, yb); ctx.quadraticCurveTo(x0 + w * 0.5, yb + wb, x1 + 4, yb + sl); ctx.lineTo(x1 + 4, yb + sl + bw); ctx.quadraticCurveTo(x0 + w * 0.5, yb + bw + wb, x0 - 4, yb + bw); ctx.closePath(); ctx.fillStyle = `rgba(20,18,16,${0.08 + 0.06 * hash(seed, k + 15)})`; ctx.fill();
    ctx.beginPath(); ctx.moveTo(x0 - 4, yb - 1); ctx.quadraticCurveTo(x0 + w * 0.5, yb + wb - 1, x1 + 4, yb + sl - 1); ctx.strokeStyle = 'rgba(255,250,235,0.12)'; ctx.lineWidth = 1; ctx.stroke(); }
  for (let k = 0; k < 7; k++) { const px = x0 + w * hash(seed, k + 21), py = y0 + h * hash(seed, k + 22), r = Math.max(2, w * (0.03 + 0.05 * hash(seed, k + 23))); ell(px, py, r, r * 0.7); fs(`rgba(${k % 2 ? '225,220,195' : '200,205,175'},${0.18 + 0.12 * hash(seed, k + 24)})`); }    // lichen
  for (let k = 0; k < (o.moss ?? 6); k++) { const px = x0 + w * (0.1 + 0.8 * hash(seed, k + 31)), py = y0 + h * (0.15 + 0.8 * hash(seed, k + 32)), r = Math.max(3, w * (0.07 + 0.11 * hash(seed, k + 33)));
    const mg = ctx.createRadialGradient(px, py, 0, px, py, r); mg.addColorStop(0, 'rgba(86,142,62,0.9)'); mg.addColorStop(0.7, 'rgba(66,118,52,0.6)'); mg.addColorStop(1, 'rgba(50,90,40,0)'); ctx.fillStyle = mg; ctx.beginPath(); ctx.ellipse(px, py, r * 1.3, r, 0, 0, 2 * PI); ctx.fill(); }   // moss
  for (let k = 0; k < (o.cracks ?? 3); k++) { const px = x0 + w * (0.15 + 0.7 * hash(seed, k + 41)), py = y0 + h * (0.1 + 0.5 * hash(seed, k + 42)), L = h * (0.25 + 0.35 * hash(seed, k + 43)), pts2 = [[px, py]];              // cracks
    for (let j = 1; j < 5; j++) pts2.push([px + (hash(seed, k * 9 + j + 44) - 0.5) * w * 0.16 * j * 0.5, py + L * j / 4]);
    line(pts2, 'rgba(18,16,14,0.75)', Math.min(2.6, Math.max(1, w * 0.014)));
    if (glow > 0.02) { line(pts2, `rgba(255,120,30,${0.35 * glow})`, Math.min(7, Math.max(2.5, w * 0.03))); line(pts2, `rgba(${AMBER},${0.9 * glow})`, Math.min(2.4, Math.max(1, w * 0.012))); line(pts2, `rgba(255,240,200,${0.6 * glow})`, Math.min(1, Math.max(0.5, w * 0.005))); for (const q of [1, 3]) glow16(pts2[q], Math.min(60, Math.max(8, w * 0.18)), '255,150,50', 0.28 * glow); } }
  if (o.snow > 0.01) { ctx.save(); ctx.globalAlpha = o.snow; ctx.beginPath(); ctx.moveTo(x0 - 4, y0 - 4); ctx.lineTo(x1 + 4, y0 - 4); const sy = y0 + h * (o.snowFrac || 0.22); ctx.lineTo(x1 + 4, sy - h * 0.04);
    for (let k = 6; k >= 0; k--) { const u = k / 6; ctx.quadraticCurveTo(x0 + w * (u + 0.08), sy + h * 0.08 * (k % 2 ? 1 : -0.4) + h * 0.06 * hash(seed, k + 51), x0 + w * u, sy + h * 0.03 * hash(seed, k + 52)); }
    ctx.closePath(); ctx.fillStyle = 'rgba(248,251,255,0.96)'; ctx.fill(); ctx.strokeStyle = 'rgba(160,180,205,0.5)'; ctx.lineWidth = 1; ctx.stroke(); ctx.restore(); }
  if (o.mosscap > 0.01) { ctx.save(); ctx.globalAlpha = o.mosscap; ctx.beginPath(); ctx.moveTo(x0 - 4, y0 - 4); ctx.lineTo(x1 + 4, y0 - 4); const sy = y0 + h * (o.capFrac || 0.2); ctx.lineTo(x1 + 4, sy);
    for (let k = 8; k >= 0; k--) { const u = k / 8; ctx.quadraticCurveTo(x0 + w * (u + 0.06), sy + h * 0.09 * (k % 2 ? 1 : -0.3), x0 + w * u, sy + h * 0.04 * hash(seed, k + 53)); }
    ctx.closePath(); const cg = ctx.createLinearGradient(0, y0, 0, sy + h * 0.1); cg.addColorStop(0, 'rgba(92,150,66,0.97)'); cg.addColorStop(1, 'rgba(60,110,48,0.9)'); ctx.fillStyle = cg; ctx.fill();
    for (let k = 0; k < 9; k++) { const gx_ = x0 + w * (0.08 + 0.84 * hash(seed, k + 54)), gy_ = y0 + h * 0.06 + h * (o.capFrac || 0.2) * 0.8 * hash(seed, k + 55), s_ = Math.max(3, w * 0.03); for (let j = -1; j <= 1; j++) line([[gx_ + j * s_ * 0.5, gy_], [gx_ + j * s_ * 0.9, gy_ - s_ * (1.4 + 0.6 * hash(seed, k * 3 + j + 56))]], 'rgba(120,190,80,0.9)', Math.max(0.8, s_ * 0.18)); }   // grass tufts
    ctx.restore(); }
  ctx.restore();
  gpath20(pts); ctx.strokeStyle = o.soft ? 'rgba(28,24,20,0.45)' : GLINE; ctx.lineWidth = Math.min(3, Math.max(1.2, w * 0.012)); ctx.lineJoin = 'round'; ctx.stroke();
}
function gblob20(cx, cy, rx, ry, seed, n) { const pts = []; n = n || 14; for (let k = 0; k < n; k++) { const a = k / n * 2 * PI, q = 0.9 + 0.2 * hash(seed, k + 7); pts.push([cx + Math.cos(a) * rx * q, cy + Math.sin(a) * ry * q]); } return pts; }
function gtrees20(cx, cy, rx, ry, seed, n, a, t, lift) {                                 // small trees standing on a part (pines and round trees)
  if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a;
  for (let k = 0; k < n; k++) { const ang = hash(seed, k + 100) * 6.28, r = 0.15 + 0.75 * hash(seed, k + 110), px = cx + Math.cos(ang) * rx * r, py = cy + Math.sin(ang) * ry * r * 0.5 - (lift || 0) * (1 - r), s = (0.55 + 0.5 * hash(seed, k + 120)) * Math.max(10, rx * 0.11), sw = Math.sin(t * 1.3 + k) * s * 0.08;
    line([[px, py], [px + sw, py - s * 1.1]], '#3a2a18', Math.max(1, s * 0.16));
    if (k % 3 === 0) { poly([[px + sw - s * 0.55, py - s * 0.9], [px + sw + s * 0.55, py - s * 0.9], [px + sw, py - s * 2.2]]); fs('#2a5a30', 'rgba(20,40,20,0.6)', 0.8); poly([[px + sw - s * 0.4, py - s * 1.4], [px + sw + s * 0.4, py - s * 1.4], [px + sw, py - s * 2.3]]); fs('#3d7d3a'); }
    else { ell(px + sw, py - s * 1.4, s * 0.7, s * 0.9); fs(k % 2 ? '#2f6a35' : '#3d7d3a', 'rgba(20,40,20,0.6)', 0.8); ell(px + sw - s * 0.2, py - s * 1.65, s * 0.38, s * 0.4); fs('#5b9a4a'); } }
  ctx.restore();
}
function grune20(P, name, t, alive, lie) {                                                // the carved spiral rune on a shoulder, glowing amber when he is alive
  const S = P[name], c = gpt20(S, name === 'lshoulder' ? 0.3 : -0.3, 0.1, S[4] * 0.05 + (lie || 0) * 4), R = S[3] * GK * 0.62 * (1 + 0.22 * (lie || 0)), f = 0.8 + 0.2 * Math.sin(t * 2.4 + (name === 'lshoulder' ? 0 : 1.7));
  ctx.beginPath(); for (let k = 0; k <= 60; k++) { const a = k / 60 * 3.6 * PI, r = k / 60 * R; k ? ctx.lineTo(c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r * 0.8) : ctx.moveTo(c[0], c[1]); }
  ctx.strokeStyle = 'rgba(20,18,14,0.7)'; ctx.lineWidth = Math.max(2, R * 0.09); ctx.lineCap = 'round'; ctx.stroke();
  if (alive > 0.02) { ctx.strokeStyle = `rgba(255,120,30,${0.4 * alive * f})`; ctx.lineWidth = Math.max(3, R * 0.14); ctx.stroke(); ctx.strokeStyle = `rgba(${AMBER},${0.95 * alive * f})`; ctx.lineWidth = Math.max(1.5, R * 0.055); ctx.stroke(); ctx.strokeStyle = `rgba(255,245,210,${0.7 * alive * f})`; ctx.lineWidth = Math.max(0.7, R * 0.02); ctx.stroke();
    glow16(c, R * 1.6, '255,160,50', 0.35 * alive * f); addLightP(c, R * 2.4, [1, 0.65, 0.25], 1.0 * alive * f); }
}
function gfall20(P, name, t, w) {                                                         // a waterfall from the top of a shoulder straight down to the ground, with spray at the bottom
  if (w <= 0.01) return; const S = P[name], sd = name === 'lshoulder' ? -1 : 1, top = gpt20(S, sd * 0.55, 0.2, S[4] * 0.3), gnd = gpt20([S[0] + sd * 0.55, S[1] + 0.9, 0, 0, 0], 0, 0, 0), H = gnd[1] - top[1]; if (H < 10) return;
  const W = 0.9 * GK * (0.6 + 0.4 * w); ctx.save(); ctx.globalAlpha = w;
  const g = ctx.createLinearGradient(top[0] - W, 0, top[0] + W, 0); g.addColorStop(0, 'rgba(170,215,240,0.35)'); g.addColorStop(0.5, 'rgba(235,248,255,0.9)'); g.addColorStop(1, 'rgba(170,215,240,0.35)');
  ctx.beginPath(); ctx.moveTo(top[0] - W * 0.6, top[1]); ctx.lineTo(top[0] + W * 0.6, top[1]); ctx.lineTo(gnd[0] + W * 1.1, gnd[1]); ctx.lineTo(gnd[0] - W * 1.1, gnd[1]); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
  for (let k = 0; k < 6; k++) { const u0 = ((t * 0.9 + k / 6) % 1), x = top[0] + (hash(k, 601) - 0.5) * W * 1.2, y0 = top[1] + u0 * H * 0.85, y1 = Math.min(gnd[1], y0 + H * 0.18); line([[x, y0], [x + (hash(k, 602) - 0.5) * 3, y1]], 'rgba(255,255,255,0.85)', Math.max(1, W * 0.12)); }   // falling streaks
  for (let k = 0; k < 7; k++) { const u = (t * 0.6 + hash(k, 603)) % 1, px = gnd[0] + (hash(k, 604) - 0.5) * W * 4 * (0.4 + u), py = gnd[1] - u * W * 2.2; ell(px, py, W * (0.6 + 1.2 * u), W * (0.45 + 0.9 * u)); fs(`rgba(240,250,255,${0.55 * (1 - u)})`); }   // spray
  ctx.restore();
}
function gmist20(P, t, m) {                                                               // mist drifting around his feet
  if (m <= 0.01) return; const gx = sv('gx20', D20.sleep[0]), gy = sv('gy20', D20.sleep[1]), pose = clamp(sv('gpose20', 0), 0, 4), lie = clamp(1 - pose), spread = (14 + 18 * lie) * GK;
  ctx.save(); ctx.globalAlpha = m;
  for (let k = 0; k < 26; k++) { const u = (t * 0.07 + hash(k, 610)) % 1, px = gx + (hash(k, 611) - 0.5) * spread * 2 + Math.sin(t * 0.5 + k) * 30, py = gy + (3 + 12 * hash(k, 612) * (1 - 0.5 * lie)) * GK + (hash(k, 613) - 0.5) * 6 * GK, r = (1.6 + 2.6 * hash(k, 614)) * GK * (0.7 + 0.5 * Math.sin(t * 0.8 + k));
    const mg = ctx.createRadialGradient(px, py, 0, px, py, r); mg.addColorStop(0, `rgba(240,246,250,${0.22 + 0.18 * hash(k, 615)})`); mg.addColorStop(1, 'rgba(240,246,250,0)'); ctx.fillStyle = mg; ctx.beginPath(); ctx.ellipse(px, py, r * 1.6, r * 0.7, 0, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
}
// ---------------------------------------------------------------- the head
function ghead20(P, t, lie, alive) {
  const H = P.head, c = gpt20(H, 0, 0, lie * 3), rx = H[3] * GK * (1 + 0.45 * lie), ry = H[4] * GK * (1 + 0.45 * lie), lk = clamp(sv('glook20', 0)), op = clamp(sv('geyes20', 0)), warm = sv('gwarm20', 1);
  const x = c[0] - rx * 0.1 * lk, y = c[1];
  const pts = [[x - rx * 0.95, y - ry * 0.5], [x - rx * 0.62, y - ry * 1.02], [x + rx * 0.05, y - ry * 1.14], [x + rx * 0.66, y - ry * 1.0], [x + rx * 0.98, y - ry * 0.42], [x + rx * 0.96, y + ry * 0.62], [x + rx * 0.7, y + ry * 1.06], [x - rx * 0.66, y + ry * 1.08], [x - rx * 0.97, y + ry * 0.66]];
  gstone20(pts, 77, { lit: 1.04, moss: 2, cracks: 3, glow: alive * 0.7, snow: 0.75 * lie, snowFrac: 0.22, mosscap: 1 - 0.75 * lie, capFrac: 0.22 });
  const col = warm > 0.5 ? [255, 190, 70] : [160, 220, 255], ex = x - rx * 0.1 - rx * 0.5 * lk, ey = y - ry * 0.08;
  ctx.save(); gpath20(pts); ctx.clip();
  for (const sd of [-1, 1]) { const far = sd < 0 ? 1 - 0.85 * lk : 1, p = [ex + sd * rx * 0.42, ey + ry * 0.02], w = rx * 0.3 * (1 - 0.45 * lk * (sd < 0 ? 1 : 0.4)), h = ry * 0.2; if (far <= 0.05) continue; ctx.save(); ctx.globalAlpha = far;
    ell(p[0], p[1] + h * 0.1, w * 1.2, h * 1.5); fs(`rgba(16,13,12,${0.35 + 0.6 * Math.max(op, alive * 0.4)})`);                                                                 // the deep socket
    if (op > 0.02) { ell(p[0], p[1], w, h * op); fs(`rgba(${col},1)`); const ig = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], w * 0.8); ig.addColorStop(0, 'rgba(255,248,215,1)'); ig.addColorStop(0.5, `rgba(${col},0.6)`); ig.addColorStop(1, `rgba(${col},0)`); ctx.save(); ctx.beginPath(); ctx.ellipse(p[0], p[1], w * 0.8, h * 0.8 * op, 0, 0, 2 * PI); ctx.fillStyle = ig; ctx.fill(); ctx.restore();
      glow16(p, w * 2.6, `${col}`, 0.6 * op); addLightP(p, w * 4.5, warm > 0.5 ? [1, 0.75, 0.3] : [0.6, 0.85, 1], 0.9 * op); }
    else line([[p[0] - w, p[1]], [p[0] + w, p[1]]], 'rgba(10,8,8,0.8)', Math.max(2, rx * 0.025));                                                                                      // the closed lid: a crack
    const b0 = [ex + sd * rx * 0.1, ey - ry * 0.22], b1 = [ex + sd * rx * 0.8, ey - ry * 0.44], bw = ry * 0.16;                                                                              // the heavy brow, lower at the centre
    poly([[b0[0], b0[1] - bw * 0.3], [b1[0], b1[1] - bw * 0.9], [b1[0] + sd * rx * 0.06, b1[1] + bw * 0.4], [b0[0], b0[1] + bw * 0.9]]); fs(css(GD.map(v => v * 0.85)), 'rgba(18,16,14,0.8)', Math.max(1.2, rx * 0.02));
    line([[b0[0], b0[1] - bw * 0.3], [b1[0], b1[1] - bw * 0.9]], 'rgba(255,250,235,0.18)', Math.max(1, rx * 0.012));
    ctx.restore(); }
  const nx = x - rx * 0.1 - rx * 0.3 * lk; poly([[nx - rx * 0.1, ey - ry * 0.1], [nx + rx * 0.1, ey - ry * 0.1], [nx + rx * 0.22, ey + ry * 0.46], [nx, ey + ry * 0.52], [nx - rx * 0.22, ey + ry * 0.46]]); fs(css(GM.map(v => v * 1.04)), 'rgba(28,24,20,0.6)', Math.max(1, rx * 0.015));   // the broad nose
  poly([[nx - rx * 0.1, ey - ry * 0.1], [nx + rx * 0.1, ey - ry * 0.1], [nx + rx * 0.04, ey + ry * 0.44], [nx - rx * 0.1, ey + ry * 0.4]]); fs(css(GL.map(v => v * 0.98)));
  ctx.beginPath(); ctx.moveTo(nx - rx * 0.34, y + ry * 0.6); ctx.lineTo(nx + rx * 0.3, y + ry * 0.58); ctx.lineTo(nx + rx * 0.36, y + ry * 0.66); ctx.strokeStyle = 'rgba(12,10,8,0.85)'; ctx.lineWidth = Math.max(2, rx * 0.028); ctx.lineCap = 'round'; ctx.stroke();                 // the stern mouth
  ctx.beginPath(); ctx.moveTo(x - rx * 0.8, y + ry * 0.82); ctx.quadraticCurveTo(nx, y + ry * 0.9, x + rx * 0.8, y + ry * 0.8); ctx.strokeStyle = 'rgba(20,18,14,0.5)'; ctx.lineWidth = Math.max(1.4, rx * 0.018); ctx.stroke();                                                     // the jaw line
  ctx.restore();
  for (let k = 0; k < 13; k++) { const u = (k + 0.5) / 13, bx = lerp(pts[7][0], pts[6][0], u) + (hash(k, 61) - 0.5) * 6, by = lerp(pts[7][1], pts[6][1], u) - 5, L = ry * (0.16 + 0.3 * hash(k, 62)) * (0.5 + 0.5 * (1 - Math.abs(u - 0.5) * 1.6)), sw = Math.sin(t * 1.4 + k) * 2;   // a beard of hanging moss
    line([[bx, by], [bx + sw * 0.5, by + L * 0.6], [bx + sw, by + L]], k % 3 ? '#3f7a3a' : '#5a4a2c', Math.max(1.6, rx * 0.028)); ell(bx + sw, by + L, Math.max(2, rx * 0.032), Math.max(2, rx * 0.026)); fs(k % 3 ? '#5b9a4a' : '#3d7d3a'); }
}
// ---------------------------------------------------------------- hands and feet
function ghand20(P, t, name, alive) {
  const Hd = P[name], c = gpt20(Hd, 0, 0, 0), rx = Hd[3] * GK, ry = Hd[4] * GK, open = name === 'rhand' ? Math.max(clamp(sv('ghand20', 0)), clamp(sv('glift20', 0))) : 0, sd = name === 'rhand' ? 1 : -1, low = clamp((6 - Hd[2]) / 6);
  gstone20([[c[0] - rx * 0.95, c[1] - ry * 0.6], [c[0] + rx * 0.95, c[1] - ry * 0.65], [c[0] + rx * 1.05, c[1] + ry * 0.5], [c[0] - rx * 1.05, c[1] + ry * 0.55]], name === 'rhand' ? 91 : 92, { lit: 0.96, moss: 2, cracks: 2, glow: alive * 0.4 });
  const L = ry * (0.7 + 1.1 * Math.max(open, low)), fw = rx * 0.2, lw = Math.max(1, rx * 0.012);
  for (let k = 0; k < 4; k++) { const u = (k - 1.5) / 1.5, x0 = c[0] + u * rx * 0.74, y0 = c[1] + ry * 0.45, len = L * (0.86 + 0.14 * Math.cos(u * 1.2)), y1 = y0 + len, bend = Math.max(open, low) > 0.5 ? 0 : fw * 0.8;
    const pts = [[x0 - fw, y0 - fw * 0.4], [x0 + fw, y0 - fw * 0.4], [x0 + fw * 0.98 + bend * 0.2, y1 - fw * 0.5], [x0 + fw * 0.7, y1 + fw * 0.45], [x0 - fw * 0.7, y1 + fw * 0.45], [x0 - fw * 0.98 + bend * 0.2, y1 - fw * 0.5]];
    gstone20(pts, 93 + k, { lit: 0.98, moss: 1, cracks: 1, glow: alive * 0.3 });
    for (const q of [0.36, 0.68]) { ctx.beginPath(); ctx.moveTo(x0 - fw * 0.9, lerp(y0, y1, q)); ctx.quadraticCurveTo(x0, lerp(y0, y1, q) + fw * 0.3, x0 + fw * 0.9, lerp(y0, y1, q)); ctx.strokeStyle = 'rgba(20,18,16,0.65)'; ctx.lineWidth = lw * 1.3; ctx.stroke(); } }
  { const x0 = c[0] + sd * rx * 0.95, y0 = c[1] - ry * 0.15, x1 = x0 + sd * rx * 0.55 * (0.6 + 0.6 * Math.max(open, low)), y1 = y0 + ry * 0.5; gstone20([[x0, y0 - fw], [x1, y1 - fw * 0.8], [x1 + sd * fw * 0.5, y1], [x1, y1 + fw * 0.8], [x0, y0 + fw]], 97, { lit: 0.98, moss: 0, cracks: 1, glow: alive * 0.3 }); }   // the thumb
}
function gfoot20(P, name, alive) {
  const F = P[name], c = gpt20(F, 0, 0, 0), rx = F[3] * GK, ry = F[4] * GK, sd = name === 'rfoot' ? 1 : -1;
  gstone20([[c[0] - rx, c[1] - ry * 0.4], [c[0] + rx * 0.9, c[1] - ry * 0.6], [c[0] + rx * 1.05, c[1] + ry * 0.5], [c[0] + rx * 0.5, c[1] + ry * 1.0], [c[0] - rx * 0.7, c[1] + ry * 0.95], [c[0] - rx * 1.05, c[1] + ry * 0.3]], name === 'rfoot' ? 81 : 82, { lit: 0.9, moss: 3, cracks: 2, glow: alive * 0.3 });
  for (let k = 0; k < 3; k++) { const u = (k - 1) / 1.2, tx = c[0] + sd * rx * 0.1 + u * rx * 0.62, ty = c[1] + ry * 0.95 + (1 - Math.abs(u)) * ry * 0.2; gstone20(gblob20(tx, ty, rx * 0.26, ry * 0.3, 83 + k, 8), 83 + k, { lit: 0.96, moss: 0, cracks: 0 }); }   // the toes
}
// ---------------------------------------------------------------- the mountain he was
function gbase20(t, lie) {                                                                // the base of the mountain under the lying body: a long low mound with forest
  if (lie <= 0.01) return; const gx = sv('gx20', D20.sleep[0]), gy = sv('gy20', D20.sleep[1]);
  ctx.save(); ctx.globalAlpha = lie;
  const pts = []; for (let k = 0; k < 24; k++) { const a = k / 24 * 2 * PI, q = 1 + 0.08 * hash(k, 420); pts.push([gx + 1 * GK + Math.cos(a) * 33 * GK * q, gy + Math.sin(a) * 14 * GK * q * (Math.sin(a) < 0 ? 0.75 : 1)]); }
  gstone20(pts, 500, { lit: 1.0, moss: 18, cracks: 2, glow: 0, snow: 0, vgrad: 1, soft: 1 });
  for (let k = 0; k < 140; k++) { const a = hash(k, 410) * 6.28, r = Math.sqrt(hash(k, 411)) * 0.96, px = gx + 1 * GK + Math.cos(a) * 32 * GK * r, py = gy + Math.sin(a) * 13.5 * GK * r * (Math.sin(a) < 0 ? 0.75 : 1), s_ = 8 + 8 * hash(k, 413), sw = Math.sin(t * 1.3 + k) * 0.8;   // the forest on the slopes
    line([[px, py], [px + sw, py - s_]], '#3a2a18', 1.5); if (k % 3 === 0) { poly([[px + sw - s_ * 0.55, py - s_ * 0.8], [px + sw + s_ * 0.55, py - s_ * 0.8], [px + sw, py - s_ * 2.1]]); fs('#2a5a30', 'rgba(20,40,20,0.6)', 0.8); } else { ell(px + sw, py - s_ * 1.2, s_ * 0.62, s_ * 0.8); fs(k % 2 ? '#2f6a35' : '#3d7d3a', 'rgba(20,40,20,0.6)', 0.8); ell(px + sw - s_ * 0.15, py - s_ * 1.45, s_ * 0.32, s_ * 0.34); fs('#5b9a4a'); } }
  ctx.restore();
}
function drawGiant20(t) {
  if (!D20) return;
  const P = gpose20(), pose = clamp(sv('gpose20', 0), 0, 4), frac = pose - Math.floor(pose), moving = (frac > 0.02 && frac < 0.98) || sv('gwalk20', 0) !== 0, lie = clamp(1 - pose), alive = galive20(), water = clamp(sv('gwater20', 0));
  const order = GPARTS.slice().sort((a, b) => (P[a][1] - P[b][1]) || (GPARTS.indexOf(a) - GPARTS.indexOf(b)));
  { const c = gpt20(P.hips, 0, 0, -P.hips[2]); ell(c[0] + 20, c[1] + 24, (lie > 0.5 ? 30 : 15) * GK * 0.6, 4 * GK); fs('rgba(0,0,0,0.3)'); }                                    // the shadow on the ground
  gbase20(t, lie);
  const SNOW = { lshoulder: 0.8, rshoulder: 0.8, chest: 0.9, neck: 0.3, belly: 0.5, hips: 0.3 }, CAP = { lshoulder: 0.9, rshoulder: 0.9, chest: 0.6, belly: 0.4 };
  for (const n of order) {
    const p = P[n], c = gpt20(p, 0, 0, 0), rx = p[3] * GK, ry = p[4] * GK, bulge = lie * p[2] * GK * 0.7 * 1.15;
    ctx.save();
    if (n === 'lhand' || n === 'rhand') ghand20(P, t, n, alive);
    else if (n === 'lfoot' || n === 'rfoot') gfoot20(P, n, alive);
    else if (n === 'head') ghead20(P, t, lie, alive);
    else {
      const sc_ = 1 + 0.22 * lie, pts = gblob20(c[0], c[1] - bulge * 0.5, rx * sc_, ry * sc_ + bulge * 0.5, n.length * 7 + n.charCodeAt(0) + n.charCodeAt(1), 14);
      gstone20(pts, n.length * 7 + n.charCodeAt(0) + n.charCodeAt(1), { lit: n === 'chest' || n === 'lshoulder' || n === 'rshoulder' ? 1.04 : 0.94, moss: n === 'chest' ? 7 : 5, cracks: lie > 0.5 ? (n === 'chest' || n === 'belly' ? 9 : 5) : (n === 'chest' ? 4 : 2), glow: alive * 0.8, snow: (SNOW[n] || 0) * lie, snowFrac: 0.18, mosscap: (CAP[n] || 0) * (1 - lie), capFrac: 0.16, vgrad: lie > 0.5 ? 1 : 0, soft: lie > 0.5 ? 1 : 0 });
      if (n === 'lshoulder' || n === 'rshoulder') { gtrees20(c[0] + (n === 'lshoulder' ? -rx * 0.45 : rx * 0.45), c[1] - bulge * 0.4 - ry * 0.3, rx * 0.5, ry * 0.6, n.charCodeAt(0) * 3, 6, 1, t, bulge * 0.3); grune20(P, n, t, alive, lie); gfall20(P, n, t, water * (1 - lie)); }
      if (n === 'chest') gtrees20(c[0], c[1] - bulge * 0.4, rx, ry, 303, 5, 1, t, bulge * 0.3);
      if (lie > 0.02 && n !== 'neck') gtrees20(c[0], c[1] - bulge * 0.4, rx, ry, n.charCodeAt(0) * 5 + n.length, 16, lie, t, bulge * 0.3);
    }
    ctx.restore();
    if (moving && (n === 'lfoot' || n === 'rfoot' || n === 'hips' || n === 'lhand')) { const b = gpt20(p, 0, 0, -p[2]); dustAt(b[0], b[1], rx * 1.3, 0.6, n.charCodeAt(0) + Math.floor(t * 3)); }
  }
  if (sv('gwalk20', 0)) for (const n of ['lfoot', 'rfoot']) { const p = P[n]; if (p[2] < 0.4) { const b = gpt20(p, 0, 0, 0); dustAt(b[0], b[1] + 10, p[3] * GK * 1.6, 0.8, n.charCodeAt(0) + 77); } }
  gmist20(P, t, clamp(sv('gmist20', 0)));
}
function drawGround20(t, box) {
  if (!D20) return; const [sx, sy] = D20.sleep, hole = clamp(sv('ghole20', 0)), clue = clamp(sv('gclue20', 0)), pool = clamp(sv('gpool20', 0));
  if (hole > 0 && inBox(sx, sy, box, 1000)) { ctx.save(); ctx.globalAlpha = hole;
    const pts = []; for (const n of GPARTS) { const p = GPOSE[n][0]; pts.push([sx + p[0] * GK, sy + p[1] * GK, p[3] * GK, p[4] * GK]); }
    for (const [x, y, rx, ry] of pts) { ell(x, y + 6, rx * 1.15, ry * 1.15); fs('rgba(40,36,30,0.9)'); }
    for (const [x, y, rx, ry] of pts) { ell(x, y + 6, rx * 0.95, ry * 0.95); fs('rgba(62,56,46,0.95)'); ell(x - rx * 0.2, y - ry * 0.1, rx * 0.5, ry * 0.4); fs('rgba(84,76,62,0.8)'); }
    for (let k = 0; k < 40; k++) { const q = pts[k % pts.length], a = hash(k, 301) * 6.28, r = 0.3 + 0.7 * hash(k, 302); line([[q[0] + Math.cos(a) * q[2] * r, q[1] + Math.sin(a) * q[3] * r], [q[0] + Math.cos(a) * q[2] * r + 8, q[1] + Math.sin(a) * q[3] * r + 5]], 'rgba(30,28,22,0.6)', 1.2); }
    if (clue > 0) { const hx = sx + GPOSE.head[0][0] * GK + 30, hy = sy + 20, rx = 120; ctx.globalAlpha = hole * clue;                                                             // the second face, asleep, in the floor of the hollow
      ell(hx, hy + 4, rx * 1.04, rx * 0.74); fs('rgba(30,27,22,0.9)'); ell(hx, hy, rx, rx * 0.7); fs('rgba(112,104,88,0.97)', 'rgba(40,36,30,0.9)', 2); ell(hx - rx * 0.15, hy - rx * 0.2, rx * 0.5, rx * 0.26); fs('rgba(140,130,110,0.6)'); for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(hx + sd * rx * 0.55, hy - rx * 0.08); ctx.quadraticCurveTo(hx + sd * rx * 0.33, hy + rx * 0.04, hx + sd * rx * 0.12, hy - rx * 0.06); ctx.strokeStyle = 'rgba(30,28,22,0.95)'; ctx.lineWidth = 4; ctx.stroke(); }
      line([[hx - rx * 0.04, hy], [hx - rx * 0.08, hy + rx * 0.22], [hx + rx * 0.04, hy + rx * 0.24]], 'rgba(30,28,22,0.8)', 3); ctx.beginPath(); ctx.moveTo(hx - rx * 0.26, hy + rx * 0.4); ctx.quadraticCurveTo(hx, hy + rx * 0.47, hx + rx * 0.26, hy + rx * 0.39); ctx.strokeStyle = 'rgba(30,28,22,0.8)'; ctx.lineWidth = 3; ctx.stroke(); }
    ctx.restore(); }
  if (pool > 0 && inBox(sx, sy, box, 1400)) { ctx.save(); ctx.globalAlpha = pool;                                                                                                   // the water that ran off him: a pool and a stream going south
    const px = sx + 2 * GK, py = sy + 9 * GK; ell(px, py, 7 * GK, 2.6 * GK); fs('rgba(70,130,170,0.75)', 'rgba(40,80,110,0.6)', 2); ell(px - 1.5 * GK, py - 0.5 * GK, 3 * GK, 1 * GK); fs('rgba(160,210,235,0.5)');
    const st = [[px + 5 * GK, py + 1 * GK], [px + 9 * GK, py + 5 * GK], [px + 11 * GK, py + 11 * GK], [px + 10 * GK, py + 18 * GK], [px + 13 * GK, py + 26 * GK]]; line(st, 'rgba(40,80,110,0.7)', 1.6 * GK); line(st, 'rgba(90,150,190,0.85)', 1.0 * GK);
    for (let k = 0; k < 8; k++) { const u = (t * 0.25 + k / 8) % 1, i = Math.min(st.length - 2, Math.floor(u * (st.length - 1))), f = u * (st.length - 1) - i; ell(lerp(st[i][0], st[i + 1][0], f), lerp(st[i][1], st[i + 1][1], f), 0.5 * GK, 0.2 * GK); fs('rgba(220,240,250,0.6)'); }
    ctx.restore(); }
}
function draws20(box, draw) {
  if (!D20) return; const gx = sv('gx20', D20.sleep[0]), gy = sv('gy20', D20.sleep[1]);
  if (inBox(gx, gy, box, 1700)) draw.push([gy + 5 * GK, 46, 'giant']);
}
function drawPart20(o, t) { if (o === 'giant') drawGiant20(t); }
