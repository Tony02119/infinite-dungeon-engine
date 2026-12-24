// =================================================================== Day 16 additions (14 Nov 2026)
// THE BEAST TAMERS (top comment, @dikiek_): the white wolves of the ice forest, a griffin of the canyons (@lmoffat2025 commands the archers from its back,
// @jeetsthere is his second), a golem of the stone forest (@elioftheland), a stag of light of the miracle forest. The yard of the guild east of the walls.
// The last rat nests in the ruins of the west. The trail of the shaman, to the edge of the Black Forest, where bigger beasts are waiting.
// ST keys: built16 · yard16 (0..1 the yard is built) · tame16 (rune collars) · rune16 (the stone circle glows) · nests16 (0..5 nests crushed) ·
//          trail16 (0..1 the green trail) · beast16 (0..1 the beasts of the Black Forest) · heal16 (rings of the stag)
// Units: wolf (k sit bow growl howl tame) · griffin (z k rider 1|2|3 perch aim flap) · golem (k wake smash tame) · stag (k heal) · tamer (hero 1|4 hand kneel)
let D16 = null;
const F16 = (x, y, K, f, z) => (dx, up) => [x + f * dx * K, y - (z || 0) * 0.7 - up * K];
const face16 = e => e.rot != null && Math.abs(Math.cos(e.rot)) > 0.15 ? (Math.cos(e.rot) >= 0 ? 1 : -1) : (e.face === -1 ? -1 : 1);
function glow16(p, r, col, a) { if (a <= 0.005) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 2 * PI); ctx.fill(); ctx.restore(); }
function rock16(cx, cy, rx, ry, seed, c, lw) {
  const pts = [], n = 8; for (let k = 0; k < n; k++) { const a = k / n * 2 * PI + 0.3 * hash(seed, 3), q = 0.84 + 0.28 * hash(seed, k + 5); pts.push([cx + Math.cos(a) * rx * q, cy + Math.sin(a) * ry * q]); }
  poly(pts); fs(css(c), css(c.map(v => v * 0.42)), lw || 0.8);
  poly([pts[4], pts[5], pts[6], pts[7], [cx + rx * 0.1, cy - ry * 0.05]]); fs(css(c.map(v => Math.min(1, v * 1.24))));
  line([[cx - rx * 0.4, cy + ry * 0.05], [cx - rx * 0.05, cy + ry * 0.3], [cx + rx * 0.3, cy + ry * 0.12]], css(c.map(v => v * 0.5)), (lw || 0.8) * 0.8);
}
function clr16(x, y, pad) { for (const c of D16.clear) { const r = c[2] + pad; if ((x - c[0]) ** 2 + (y - c[1]) ** 2 < r * r) return true; } return false; }
function day16Data() {
  if (!D16) return;
  const d15 = C3.day15_count || 0;
  for (const h of H3) if (d15 && h.n - 5000 >= d15) { h.day = 16; h.k16 = h.n - 5000 - d15; }
}
// ---------------------------------------------------------------- ground
function drawGround16(t, box) {
  if (!D16) return;
  const Y = D16.yard, Pl = D16.places, yg = sv('yard16', 1);
  if (yg > 0 && inBox(Y.x, Y.y, box, 560)) yardGround16(t, yg);
  if (inBox(Pl.wolves[0], Pl.wolves[1], box, 500)) {                                     // the clearing of the white wolves: packed snow, a frozen pond, paw prints
    const [x, y] = Pl.wolves; ell(x, y, 270, 176); fs('rgba(244,250,255,0.9)'); ell(x + 30, y + 26, 200, 120); fs('rgba(214,232,246,0.7)');
    ell(x + 130, y + 70, 76, 40); fs('#a9d8ee', '#ffffff', 3); ell(x + 122, y + 64, 50, 24); fs('#c9ecfa');
    for (let k = 0; k < 4; k++) { const a = hash(k, 1605) * 6.28; line([[x + 130, y + 70], [x + 130 + Math.cos(a) * 60, y + 70 + Math.sin(a) * 30]], 'rgba(255,255,255,0.8)', 1.2); }
    for (let k = 0; k < 60; k++) { const a = hash(k, 1606) * 6.28, r = Math.sqrt(hash(k, 1607)) * 230, px = x + Math.cos(a) * r, py = y + Math.sin(a) * r * 0.62; ell(px, py, 2.2, 1.5); fs('rgba(150,180,210,0.6)'); ell(px + 4, py + 2.4, 2.2, 1.5); fs('rgba(150,180,210,0.6)'); }
    for (let k = 0; k < 9; k++) { const a = hash(k, 1608) * 6.28, px = x + Math.cos(a) * 240, py = y + Math.sin(a) * 150; ell(px, py, 30 + 20 * hash(k, 1609), 12 + 6 * hash(k, 1610)); fs('rgba(255,255,255,0.95)'); }
  }
  if (inBox(Pl.griffin[0], Pl.griffin[1], box, 600)) {                                    // the foot of the griffin's rock
    const [x, y] = Pl.griffin; ell(x, y + 10, 330, 200); fs('rgba(214,150,96,0.55)');
    for (let k = 0; k < 26; k++) { const a = hash(k, 1612) * 6.28, r = 200 + 130 * hash(k, 1613), px = x + Math.cos(a) * r, py = y + 10 + Math.sin(a) * r * 0.6; rock16(px, py, 7 + 12 * hash(k, 1614), 4 + 6 * hash(k, 1615), k + 300, [0.74, 0.44, 0.26], 0.7); }
  }
  if (inBox(Pl.golem[0], Pl.golem[1], box, 500)) {                                        // the stone circle: a floor of slabs, a spiral rune, the back stones
    const [x, y] = Pl.golem, rn = sv('rune16', 0.35), f = 0.75 + 0.25 * Math.sin(t * 2.2);
    ell(x, y, 236, 150); fs('rgba(120,124,128,0.75)'); ell(x, y, 168, 104); fs('#8b8e94', '#5a5d66', 3); ell(x, y, 112, 70); fs('#9a9da4', '#6a6d76', 2);
    for (let k = 0; k < 12; k++) { const a = k / 12 * 2 * PI; line([[x + Math.cos(a) * 112, y + Math.sin(a) * 70], [x + Math.cos(a) * 168, y + Math.sin(a) * 104]], '#5a5d66', 2); }
    const sp = []; for (let k = 0; k <= 60; k++) { const a = k / 60 * 5 * PI, r = k / 60 * 100; sp.push([x + Math.cos(a) * r, y + Math.sin(a) * r * 0.62]); }
    line(sp, '#50545e', 4); line(sp, `rgba(110,255,225,${rn * f})`, 2.2); if (rn > 0.05) { glow16([x, y], 150, '90,255,220', 0.22 * rn * f); addLightP([x, y], 240, [0.5, 1, 0.9], 0.5 * rn); }
    for (let k = 0; k < 9; k++) { const a = k / 9 * 2 * PI + 0.2; if (Math.sin(a) < 0.1) menhir16(x + Math.cos(a) * 200, y + Math.sin(a) * 124, k, t, rn); }
  }
  if (inBox(Pl.stag[0], Pl.stag[1], box, 500)) {                                          // the glade of the stag: a pond of light, flowers, glowing mushrooms
    const [x, y] = Pl.stag; ell(x, y, 262, 168); fs('rgba(150,226,150,0.6)'); ell(x - 20, y + 10, 190, 118); fs('rgba(190,246,170,0.55)');
    ell(x - 110, y + 60, 82, 46); fs('#e2ffff', '#ffffff', 3); ell(x - 110, y + 60, 70, 38); fs('#7fe9f2'); ell(x - 122, y + 52, 40, 18); fs('#c4fbff');
    glow16([x - 110, y + 60], 110, '150,250,255', 0.3); addLightP([x - 110, y + 60], 160, [0.6, 1, 1], 0.5);
    for (let k = 0; k < 90; k++) { const a = hash(k, 1616) * 6.28, r = Math.sqrt(hash(k, 1617)) * 245, px = x + Math.cos(a) * r, py = y + Math.sin(a) * r * 0.63; if (Math.hypot((px - x + 110) / 86, (py - y - 60) / 50) < 1) continue;
      const c = ['255,150,210', '255,240,150', '150,240,255', '255,255,255'][k % 4], tw = 0.7 + 0.3 * Math.sin(t * 3 + k); ell(px, py, 2.6, 1.9); fs(`rgba(${c},${tw})`); if (k % 6 === 0) { ell(px, py - 3, 4.2, 2.4); fs('rgba(255,120,190,0.95)'); ell(px, py - 1, 1.2, 2.4); fs('#f7f1e2'); } }
  }
  if (sv('clean19', 0) < 0.5) for (const [k, n] of D16.nests.entries()) if (inBox(n[0], n[1], box, 140)) { const dead = clamp(sv('nests16', 0) - k);                 // sludge round each nest
    ell(n[0], n[1] + 8, 104, 54); fs(`rgba(46,60,24,${0.7 - 0.25 * dead})`); for (let j = 0; j < 8; j++) { const a = hash(k * 9 + j, 1618) * 6.28; ell(n[0] + Math.cos(a) * 80, n[1] + 8 + Math.sin(a) * 40, 14 + 12 * hash(j, k + 1619), 8 + 6 * hash(j, k + 1620)); fs(`rgba(110,180,60,${0.6 * (1 - dead * 0.7)})`); } }
  if (inBox(Pl.edge[0], Pl.edge[1], box, 700)) { const [x, y] = Pl.edge; ell(x, y + 50, 330, 170); fs('rgba(92,126,70,0.9)'); ell(x - 10, y + 60, 240, 116); fs('rgba(120,150,88,0.75)'); for (let k = 0; k < 40; k++) { const a = hash(k, 1655) * 6.28, r = Math.sqrt(hash(k, 1656)) * 300; ell(x + Math.cos(a) * r, y + 50 + Math.sin(a) * r * 0.5, 9 + 8 * hash(k, 1657), 3 + 2 * hash(k, 1658)); fs(k % 2 ? 'rgba(150,176,104,0.7)' : 'rgba(70,104,56,0.6)'); } }
  const tr = sv('trail16', 0);
  if (tr > 0) {                                                                           // the trail of the shaman: drops of green fire
    const T = D16.trail; let L = 0; const seg = []; for (let k = 1; k < T.length; k++) { seg.push(Math.hypot(T[k][0] - T[k - 1][0], T[k][1] - T[k - 1][1])); L += seg[k - 1]; }
    const stp = sc < 0.3 ? 90 : 36, r0 = Math.max(3.2, (sc < 0.3 ? 7.5 : 3.4) / sc);
    for (let s = 0, k = 0, acc = 0, j = 0; s < L * tr; s += stp, j++) { while (k < seg.length - 1 && s > acc + seg[k]) { acc += seg[k]; k++; }
      const u = clamp((s - acc) / seg[k]), nx = -(T[k + 1][1] - T[k][1]) / seg[k], ny = (T[k + 1][0] - T[k][0]) / seg[k], w = Math.sin(j * 1.7) * 26, px = lerp(T[k][0], T[k + 1][0], u) + nx * w, py = lerp(T[k][1], T[k + 1][1], u) + ny * w;
      if (!inBox(px, py, box, 40)) continue; const f = 0.7 + 0.3 * Math.sin(t * 4 + j), fresh = clamp((L * tr - s) / 300);
      ell(px, py, r0 * 1.5, r0); fs(`rgba(120,235,70,${0.9 * f})`); ell(px, py, r0 * 0.6, r0 * 0.4); fs('rgba(235,255,190,0.95)'); if (j % 2 === 0) glow16([px, py], r0 * 6, '120,255,70', 0.3 * f * (0.5 + 0.5 * fresh)); if (j % 3 === 0) addLightP([px, py], 30 / Math.max(sc, 0.3), [0.5, 1, 0.3], 0.55); }
  }
}
function menhir16(x, y, k, t, rn) {                                                      // a standing stone of the circle
  const h = 62 + 34 * hash(k, 1621), w = 15 + 6 * hash(k, 1622), tp = LF15(x + (hash(k, 1623) - 0.5) * 8, y, h);
  ell(x + 8, y + 4, w * 1.5, w * 0.6); fs('rgba(0,0,0,0.3)');
  poly([[x - w, y], [x + w, y], [tp[0] + w * 0.66, tp[1] + 6], [tp[0] + w * 0.2, tp[1] - 5], [tp[0] - w * 0.7, tp[1] + 3]]); fs('#7c7f86', '#3c3e46', 1.2);
  poly([[x - w, y], [x - w * 0.2, y], [tp[0] - w * 0.1, tp[1]], [tp[0] - w * 0.7, tp[1] + 3]]); fs('#9b9ea6');
  ell(tp[0] - w * 0.1, tp[1] + 4, w * 0.7, 3.4); fs('rgba(90,140,70,0.9)');
  const m = [(x + tp[0]) / 2, (y + tp[1]) / 2], f = 0.7 + 0.3 * Math.sin(t * 2.2 + k);
  line([[m[0] - 4, m[1] - 8], [m[0] + 4, m[1] - 2], [m[0] - 3, m[1] + 5], [m[0] + 3, m[1] + 11]], '#484b54', 2.4); if (rn > 0.05) { line([[m[0] - 4, m[1] - 8], [m[0] + 4, m[1] - 2], [m[0] - 3, m[1] + 5], [m[0] + 3, m[1] + 11]], `rgba(110,255,225,${rn * f})`, 1.4); glow16(m, 22, '90,255,220', 0.3 * rn * f); }
}
function yardGround16(t, g) {                                                            // the yard of the guild: packed earth, a training ring, a pond for the stag, a floor of stone for the golem
  const Y = D16.yard, a = clamp(g * 4);
  ctx.save(); ctx.globalAlpha = a;
  line(Y.path, '#7d6846', 34); line(Y.path, '#b89a68', 24);
  ell(Y.x, Y.y, Y.rx + 16, Y.ry + 12); fs('#56743a'); ell(Y.x, Y.y, Y.rx, Y.ry); fs('#ab9160');
  for (let k = 0; k < 54; k++) { const an = hash(k, 1601) * 6.28, r = Math.sqrt(hash(k, 1602)) * 0.92, px = Y.x + Math.cos(an) * Y.rx * r, py = Y.y + Math.sin(an) * Y.ry * r; ell(px, py, 14 + 26 * hash(k, 1603), 7 + 12 * hash(k, 1604)); fs(k % 3 ? 'rgba(124,150,72,0.55)' : 'rgba(150,124,82,0.6)'); }
  ell(Y.x, Y.y + 86, 96, 56); fs('#c6ac7c', '#86704c', 3); ell(Y.x, Y.y + 86, 66, 38); fs(null, 'rgba(255,255,255,0.55)', 2);
  ell(Y.x - 196, Y.y + 96, 66, 38); fs('#e2ffff', '#ffffff', 3); ell(Y.x - 196, Y.y + 96, 56, 31); fs('#7fe0ec'); ell(Y.x - 204, Y.y + 90, 30, 13); fs('#c4fbff');
  for (let k = 0; k < 22; k++) { const an = hash(k, 1624) * 6.28, px = Y.x - 196 + Math.cos(an) * (74 + 16 * hash(k, 1625)), py = Y.y + 96 + Math.sin(an) * (44 + 10 * hash(k, 1626)); ell(px, py, 2.6, 1.9); fs(['#ff96d2', '#fff096', '#96f0ff'][k % 3]); }
  ell(Y.x + 196, Y.y + 96, 72, 44); fs('#8b8e94', '#5a5d66', 3); ell(Y.x + 196, Y.y + 96, 46, 28); fs('#9a9da4', '#6a6d76', 2);
  { const sp = []; for (let k = 0; k <= 40; k++) { const an = k / 40 * 4 * PI, r = k / 40 * 40; sp.push([Y.x + 196 + Math.cos(an) * r, Y.y + 96 + Math.sin(an) * r * 0.62]); } line(sp, 'rgba(110,255,225,0.8)', 1.8); }
  ctx.restore();
  fence16(t, g, false);
}
function fence16(t, g, front) {                                                          // the ring of posts and rails (back half with the ground, front half after the units), the gate on the north side
  const Y = D16.yard, N = 84, shown = Math.floor(N * clamp(g / 0.45)); let prev = null;
  for (let k = 0; k <= N; k++) { const kk = k % N, a = -PI / 2 + kk / N * 2 * PI, sn = Math.sin(a), isF = sn > 0.02; if (kk >= shown || isF !== front || Math.abs(kk) < 2 || kk > N - 2) { prev = null; continue; }
    const x = Y.x + Math.cos(a) * Y.rx, y = Y.y + sn * Y.ry, tp = LF15(x, y, 15);
    if (prev) { line([LF15(prev[0], prev[1], 6), LF15(x, y, 6)], '#6b4a26', 1.8); line([LF15(prev[0], prev[1], 12), LF15(x, y, 12)], '#7d5a30', 1.8); }
    line([[x, y], tp], '#4a3218', 4.2); line([[x, y], tp], '#8a6436', 2.6); prev = [x, y]; }
  if (!front && g > 0.4) { const gx = Y.gate[0], gy = Y.gate[1], h = 46 * clamp((g - 0.4) / 0.3);                                         // the gate: two trunks, a beam, a skull with horns
    for (const sd of [-1, 1]) { const b = [gx + sd * 26, gy], tp = LF15(b[0], b[1], h); line([b, tp], '#3c2814', 8); line([b, tp], '#7d5a30', 5.4); }
    const l = LF15(gx - 32, gy, h), r = LF15(gx + 32, gy, h); line([l, r], '#3c2814', 8); line([l, r], '#8a6436', 5.4);
    if (g > 0.75) { const c = LF15(gx, gy, h + 5); ell(c[0], c[1], 7, 6); fs('#efe7d0', '#5a5240', 0.8); for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(c[0] + sd * 5, c[1] - 2); ctx.quadraticCurveTo(c[0] + sd * 18, c[1] - 2, c[0] + sd * 20, c[1] - 14); ctx.strokeStyle = '#efe7d0'; ctx.lineWidth = 2.6; ctx.lineCap = 'round'; ctx.stroke(); ell(c[0] + sd * 2.6, c[1] - 0.6, 1.5, 1.8); fs('#1a1410'); } } }
}
// ---------------------------------------------------------------- tall things
function draws16(box, draw) {
  if (!D16) return;
  const Y = D16.yard, Pl = D16.places, g = sv('yard16', 1);
  if (g > 0 && inBox(Y.x, Y.y, box, 560)) { draw.push([Y.y - 80, 43, 'hall']); draw.push([Y.y - 20, 43, 'dens']); draw.push([Y.y - 30, 43, 'eyrie']); draw.push([Y.y + Y.ry + 8, 43, 'fence']); }
  if (inBox(Pl.griffin[0], Pl.griffin[1], box, 520)) draw.push([Pl.griffin[1] - 1, 43, 'mesa']);
  if (inBox(Pl.wolves[0], Pl.wolves[1], box, 520)) draw.push([Pl.wolves[1] - 96, 43, 'den']);
  if (inBox(Pl.golem[0], Pl.golem[1], box, 520)) draw.push([Pl.golem[1] + 130, 43, 'stones']);
  if (sv('clean19', 0) < 0.5) D16.nests.forEach((n, k) => { if (inBox(n[0], n[1], box, 140)) draw.push([n[1] + 10, 43, { nest: k }]); });
  if (inBox(Pl.edge[0], Pl.edge[1], box, 1400)) for (const sd of [-1, 1]) draw.push([Pl.edge[1] - 96, 43, { totem: sd }]);
  { const bx = sv('bx16', Pl.beast[0]), by = sv('by16', Pl.beast[1]); if (sv('beast16', 0) > 0 && inBox(bx, by, box, 1400)) draw.push([by + 70, 43, 'beasts']); }
  if (sc >= 0.5 && D15 && biome15(cam.x, cam.y) === 3) draw.push([box[3] + 9500, 43, { snow: box }]);
}
function drawPart16(o, t) {
  if (o === 'hall') return drawLodge16(t);
  if (o === 'dens') return drawDens16(t);
  if (o === 'eyrie') return drawEyrie16(t);
  if (o === 'fence') return fence16(t, sv('yard16', 1), true);
  if (o === 'mesa') return drawMesa16(t);
  if (o === 'den') return drawWolfDen16(t);
  if (o === 'stones') { const [x, y] = D16.places.golem; for (let k = 0; k < 9; k++) { const a = k / 9 * 2 * PI + 0.2; if (Math.sin(a) >= 0.1) menhir16(x + Math.cos(a) * 200, y + Math.sin(a) * 124, k, t, sv('rune16', 0.35)); } return; }
  if (o === 'beasts') return drawBeasts16(t);
  if (o.nest != null) return drawNest16(o.nest, t);
  if (o.totem) return drawTotem16(o.totem, t);
  if (o.snow) { const b = o.snow, w = b[1] - b[0], h = b[3] - b[2]; for (let k = 0; k < 110; k++) { const x = b[0] + ((hash(k, 1627) + t * 0.02 * (0.5 + hash(k, 1628)) + Math.sin(t * 0.7 + k) * 0.004) % 1) * w, y = b[2] + ((hash(k, 1629) + t * 0.11 * (0.6 + 0.8 * hash(k, 1630))) % 1) * h, r = (0.9 + 1.5 * hash(k, 1631)) / sc * 1.5; ell(x, y, r, r); fs(`rgba(255,255,255,${0.55 + 0.4 * hash(k, 1632)})`); } }
}
function drawLodge16(t) {                                                                // the lodge of the guild: a hall of logs, a roof of green shingles, a horned skull over the door, banners with a paw
  const Y = D16.yard, g = sv('yard16', 1), b = clamp((g - 0.3) / 0.5), e = b * b * (3 - 2 * b); if (e <= 0.01) return;
  const x = Y.x, y = Y.y - 60, w = 92, Hw = 36 * e, Hr = 70 * e, L = (dx, dy, h) => LF15(x + dx, y + dy, h);
  ell(x + 12, y + 8, w + 26, 30); fs('rgba(0,0,0,0.3)');
  poly([L(-w, 0, 0), L(w, 0, 0), L(w, 0, Hw), L(-w, 0, Hw)]); fs('#7a5630', '#3a2612', 1.4);
  for (let k = 1; k < 6; k++) line([L(-w, 0, Hw * k / 6), L(w, 0, Hw * k / 6)], 'rgba(50,32,14,0.55)', 1.1);
  for (const dx of [-w, -w / 2, w / 2, w]) line([L(dx, 0, 0), L(dx, 0, Hw)], '#4a3218', 3.4);
  poly([L(-w - 10, 6, Hw - 3), L(w + 10, 6, Hw - 3), L(w + 3, -44, Hr), L(-w - 3, -44, Hr)]); fs('#3f5a36', '#1c2a16', 1.4);                // the roof
  for (let k = 1; k < 6; k++) { const u = k / 6; line([[lerp(L(-w - 10, 6, Hw - 3)[0], L(-w - 3, -44, Hr)[0], u), lerp(L(-w - 10, 6, Hw - 3)[1], L(-w - 3, -44, Hr)[1], u)], [lerp(L(w + 10, 6, Hw - 3)[0], L(w + 3, -44, Hr)[0], u), lerp(L(w + 10, 6, Hw - 3)[1], L(w + 3, -44, Hr)[1], u)]], 'rgba(20,34,16,0.6)', 1.1); }
  for (let k = 0; k < 15; k++) { const u = (k + 0.5) / 15; line([[lerp(L(-w - 10, 6, Hw - 3)[0], L(w + 10, 6, Hw - 3)[0], u), L(0, 6, Hw - 3)[1]], [lerp(L(-w - 3, -44, Hr)[0], L(w + 3, -44, Hr)[0], u), L(0, -44, Hr)[1]]], 'rgba(100,140,84,0.4)', 0.9); }
  line([L(-w - 6, -44, Hr), L(w + 6, -44, Hr)], '#2a1c0e', 4.2);
  for (const sd of [-1, 1]) { const r0 = L(sd * (w + 4), -44, Hr); ctx.beginPath(); ctx.moveTo(r0[0], r0[1]); ctx.quadraticCurveTo(r0[0] + sd * 12, r0[1] - 4, r0[0] + sd * 16, r0[1] - 20 * e); ctx.strokeStyle = '#2a1c0e'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.stroke(); ell(r0[0] + sd * 17, r0[1] - 22 * e, 4.2, 3.2); fs('#2a1c0e'); }
  const d0 = L(-17, 0, 0), d1 = L(17, 0, 0), dt = L(0, 0, 30 * e); ctx.beginPath(); ctx.moveTo(d0[0], d0[1]); ctx.lineTo(d0[0], dt[1] + 9); ctx.quadraticCurveTo(d0[0], dt[1], dt[0], dt[1]); ctx.quadraticCurveTo(d1[0], dt[1], d1[0], dt[1] + 9); ctx.lineTo(d1[0], d1[1]); ctx.closePath(); fs('#1c120a', '#c8a050', 1.6);   // the door
  glow16([dt[0], dt[1] + 14], 30, '255,170,70', 0.4); addLightP([dt[0], dt[1] + 14], 70, [1, 0.6, 0.25], 0.8);
  if (g > 0.85) { const a = clamp((g - 0.85) / 0.15), c = L(0, 2, 40 * e);                                                                   // the skull of a beast
    ctx.save(); ctx.globalAlpha = a; ell(c[0], c[1], 9.5, 8); fs('#efe7d0', '#5a5240', 1); poly([[c[0] - 5, c[1] + 4], [c[0] + 5, c[1] + 4], [c[0] + 2.6, c[1] + 13], [c[0] - 2.6, c[1] + 13]]); fs('#e6dcc2', '#5a5240', 0.8);
    for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(c[0] + sd * 7, c[1] - 3); ctx.quadraticCurveTo(c[0] + sd * 26, c[1] - 2, c[0] + sd * 28, c[1] - 20); ctx.strokeStyle = '#efe7d0'; ctx.lineWidth = 3.4; ctx.lineCap = 'round'; ctx.stroke(); ell(c[0] + sd * 3.6, c[1] - 0.6, 2.2, 2.6); fs('#1a1410'); }
    for (const sd of [-1, 1]) { const bx = sd * 52, top = L(bx, 1, Hw - 4), wv = Math.sin(t * 2.4 + sd) * 2;                                // banners with a paw
      poly([[top[0] - 9, top[1]], [top[0] + 9, top[1]], [top[0] + 9 + wv, top[1] + 21], [top[0] + wv, top[1] + 17], [top[0] - 9 + wv, top[1] + 21]]); fs('#2f6b3a', '#173a1e', 0.9);
      ell(top[0] + wv * 0.5, top[1] + 11, 3.4, 2.8); fs('#f3f1e4'); for (let k = -1; k <= 1; k++) { ell(top[0] + wv * 0.4 + k * 3, top[1] + 6.4 - Math.abs(k) * -1.2, 1.3, 1.5); fs('#f3f1e4'); } }
    ctx.restore(); }
  if (b < 1 && b > 0) { const p = L(0, 0, Hw); dustAt(p[0], p[1] + 20, 80, b, 1633); dustAt(p[0] - 50, p[1] + 26, 50, b, 1634); }
}
function drawDens16(t) {                                                                 // three dens of logs for the wolves
  const Y = D16.yard, g = sv('yard16', 1), e = clamp((g - 0.5) / 0.4); if (e <= 0.01) return;
  for (let k = 0; k < 3; k++) { const x = Y.x - 232 + k * 38, y = Y.y - 14 + (k % 2) * 16, tp = LF15(x, y, 26 * e);
    ell(x + 5, y + 3, 24, 9); fs('rgba(0,0,0,0.28)'); ctx.beginPath(); ctx.moveTo(x - 19, y); ctx.quadraticCurveTo(x - 19, tp[1], x, tp[1]); ctx.quadraticCurveTo(x + 19, tp[1], x + 19, y); ctx.closePath(); fs('#7a5630', '#3a2612', 1.2);
    for (let j = 1; j < 4; j++) { const yy = lerp(y, tp[1], j / 4), ww = 19 * Math.sqrt(1 - (j / 4) ** 2 * 0.8); line([[x - ww, yy], [x + ww, yy]], 'rgba(50,32,14,0.55)', 1); }
    ctx.beginPath(); ctx.moveTo(x - 9, y); ctx.quadraticCurveTo(x - 9, lerp(y, tp[1], 0.62), x, lerp(y, tp[1], 0.62)); ctx.quadraticCurveTo(x + 9, lerp(y, tp[1], 0.62), x + 9, y); ctx.closePath(); fs('#120c06');
    ell(x, tp[1] + 1, 15, 4); fs('rgba(240,246,255,0.85)'); }
}
function drawEyrie16(t) {                                                                // the eyrie: four trunks, a platform, a nest; the griffins land here (z = 96)
  const Y = D16.yard, g = sv('yard16', 1), e = clamp((g - 0.55) / 0.45); if (e <= 0.01) return;
  const x = Y.x + 214, y = Y.y - 20, H = 96 * e, c = LF15(x, y, H);
  ell(x + 10, y + 6, 40, 15); fs('rgba(0,0,0,0.28)');
  for (const [dx, dy] of [[-26, -9], [26, -9], [-30, 9], [30, 9]]) { const tp = LF15(x + dx * 0.6, y + dy * 0.6, H); line([[x + dx, y + dy], tp], '#3c2814', 6.4); line([[x + dx, y + dy], tp], '#84603a', 4.2); }
  for (let k = 1; k < 4; k++) { const a = LF15(x - 28 + k * 2.6, y + 9, H * k / 4), b2 = LF15(x + 28 - k * 2.6, y + 9, H * k / 4); line([a, b2], '#6b4a26', 2.2); }
  for (let k = 0; k < 9; k++) { const a = LF15(x + 36, y + 9, H * k / 9); line([[a[0], a[1]], [a[0] + 7, a[1]]], '#4a3218', 1.4); } line([[x + 36, y + 9], LF15(x + 36, y + 9, H)], '#4a3218', 1.4); line([[x + 43, y + 9], LF15(x + 43, y + 9, H)], '#4a3218', 1.4);
  ell(c[0], c[1], 44, 19); fs('#84603a', '#3c2814', 1.4); ell(c[0], c[1] - 3, 34, 14); fs('#5a3c20');
  for (let k = 0; k < 30; k++) { const a = hash(k, 1635) * 6.28; line([[c[0] + Math.cos(a) * 30, c[1] - 3 + Math.sin(a) * 12], [c[0] + Math.cos(a + 0.5) * 38, c[1] - 4 + Math.sin(a + 0.5) * 15]], k % 2 ? '#8a6a3c' : '#4a3218', 1.6); }
  if (e > 0.9) { const p0 = LF15(x - 40, y - 4, H), p1 = LF15(x - 40, y - 4, H + 34), wv = Math.sin(t * 2.6) * 2.4; line([p0, p1], '#3c2814', 2.4); poly([p1, [p1[0] - 20, p1[1] + 5 + wv], [p1[0], p1[1] + 13]]); fs('#2f6b3a', '#173a1e', 0.8); }
}
function drawMesa16(t) {                                                                 // the rock of the griffin: a butte of red sandstone, a nest on top
  const [x, y] = D16.places.griffin, R = D16.rock.r, H = D16.rock.h, n = 16;
  const ring = (z, q) => { const pts = []; for (let k = 0; k < n; k++) { const a = k / n * 2 * PI, r = R * q * (0.88 + 0.2 * hash(k, 1611)); pts.push(LF15(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.62, z)); } return pts; };
  ell(x + R * 0.55, y + R * 0.32, R * 1.5, R * 0.74); fs('rgba(70,26,8,0.34)');
  const st = 12; for (let k = 0; k <= st; k++) { const u = k / st, q = 1.16 - 0.34 * u + 0.05 * Math.sin(k * 2.3), c = [[0.60, 0.28, 0.16], [0.78, 0.42, 0.22], [0.88, 0.54, 0.30], [0.70, 0.34, 0.19]][k % 4]; poly(ring(H * u, q)); fs(css(c.map(v => v * (0.74 + 0.26 * u))), 'rgba(70,26,8,0.35)', 1); }
  poly(ring(H, 0.8)); fs(css([0.95, 0.70, 0.44]), css([0.5, 0.24, 0.12]), 1.6);
  for (let k = 0; k < 14; k++) { const a = hash(k, 1636) * 6.28, r = Math.sqrt(hash(k, 1637)) * R * 0.66, p = LF15(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.62, H); ell(p[0], p[1], 9 + 9 * hash(k, 1638), 3 + 3 * hash(k, 1639)); fs('rgba(200,128,74,0.6)'); }
  const c = LF15(x - 52, y - 14, H);                                                                                                        // the nest
  ell(c[0], c[1], 33, 16); fs('#6a4826', '#2e1c0c', 1.4); ell(c[0], c[1] - 2, 23, 10); fs('#2e1c0c');
  for (let k = 0; k < 44; k++) { const a = hash(k, 1640) * 6.28; line([[c[0] + Math.cos(a) * 22, c[1] - 1 + Math.sin(a) * 10], [c[0] + Math.cos(a + 0.45) * 33, c[1] - 2 + Math.sin(a + 0.45) * 15]], ['#8a6a3c', '#4a3218', '#a88654'][k % 3], 1.5); }
  for (const [ex, ey] of [[-6, -3], [5, -1], [-1, -6]]) { ell(c[0] + ex, c[1] + ey, 3.6, 3); fs('#f6efd8', '#a89868', 0.6); }
  { const eg = sv('egg16', 0), wb = eg > 0 && eg < 1 ? Math.sin(t * 34) * 0.22 : 0, ex = c[0] + 13, ey = c[1] + 2; ctx.save(); ctx.translate(ex, ey); ctx.rotate(wb); ell(0, 0, 3.8, 3.2); fs('#f6efd8', '#a89868', 0.6);
    if (eg > 0.05) { line([[-2.6, -0.6], [-1, 0.9], [0.3, -0.8], [1.6, 0.8], [2.8, -0.4]].slice(0, 2 + Math.round(clamp(eg) * 3)), '#3a2a14', 0.55); } ctx.restore(); if (eg > 0 && eg < 1) { glow16([ex, ey], 13, '255,224,120', 0.8 * Math.sin(PI * eg)); } }
  for (let k = 0; k < 5; k++) { const p = LF15(x + 40 + 22 * hash(k, 1641) * (k - 2), y + 30 + 8 * hash(k, 1642), H), a2 = hash(k, 1643) * 3.14; line([[p[0] - Math.cos(a2) * 7, p[1] - Math.sin(a2) * 3], [p[0] + Math.cos(a2) * 7, p[1] + Math.sin(a2) * 3]], '#efe7d0', 2); }
}
function drawWolfDen16(t) {                                                              // the den of the white wolves: a rock under the snow, a dark mouth, icicles
  const [wx, wy] = D16.places.wolves, x = wx - 40, y = wy - 100;
  ell(x + 14, y + 10, 128, 40); fs('rgba(60,90,130,0.28)');
  const pts = [[x - 112, y], [x - 96, y - 46], [x - 54, y - 86], [x - 6, y - 104], [x + 46, y - 92], [x + 92, y - 54], [x + 114, y]]; poly(pts); fs('#7f8a98', '#3c4654', 1.6);
  poly([[x - 96, y - 46], [x - 54, y - 86], [x - 6, y - 104], [x + 46, y - 92], [x + 92, y - 54], [x + 60, y - 62], [x + 10, y - 80], [x - 40, y - 66], [x - 80, y - 38]]); fs('#f4f9ff');
  ctx.beginPath(); ctx.moveTo(x - 40, y); ctx.quadraticCurveTo(x - 44, y - 54, x, y - 56); ctx.quadraticCurveTo(x + 46, y - 54, x + 42, y); ctx.closePath(); fs('#0e1420', '#2c3644', 1.4);
  for (let k = 0; k < 7; k++) { const ix = x - 34 + k * 11.5, top = y - 40 - 14 * Math.sin((k + 0.5) / 7 * PI); poly([[ix - 2.6, top], [ix + 2.6, top], [ix, top + 11 + 9 * hash(k, 1644)]]); fs('rgba(214,240,255,0.95)'); }
  line([[x - 80, y - 20], [x - 60, y - 34], [x - 66, y - 52]], 'rgba(40,50,64,0.6)', 1.4); line([[x + 70, y - 14], [x + 62, y - 36]], 'rgba(40,50,64,0.6)', 1.4);
}
function drawNest16(k, t) {                                                              // a nest of toxic rats in a ruin: rubble, bones, green ooze, eyes in the hole; crushed when nests16 > k
  const [x, y] = D16.nests[k], v = sv('nests16', 0) - k, dead = clamp(v), hgt = 34 * (1 - 0.72 * dead);
  ctx.save(); ctx.translate(x, y); ctx.scale(1.8, 1.8); ctx.translate(-x, -y);
  ell(x + 6, y + 4, 50, 18); fs('rgba(0,0,0,0.3)');
  for (let j = 0; j < 9; j++) { const a = j / 9 * 2 * PI + k, r = 30 * (1 + 0.55 * dead), px = x + Math.cos(a) * r, py = y + Math.sin(a) * r * 0.5 - (Math.sin(a) < 0 ? 4 : 0); rock16(px, py - 5, 12 + 6 * hash(j, k + 1645), 8 + 4 * hash(j, k + 1646), k * 20 + j, [0.42, 0.40, 0.36], 0.9); }
  const tp = LF15(x, y, hgt); poly([[x - 36, y], [x + 36, y], [tp[0] + 20, tp[1] + 5], [tp[0] + 4, tp[1] - 3], [tp[0] - 18, tp[1] + 4]]); fs('#4a463c', '#1e1c16', 1.3);
  poly([[x - 36, y], [x - 6, y], [tp[0] - 2, tp[1]], [tp[0] - 18, tp[1] + 4]]); fs('#5e5a4c');
  for (let j = 0; j < 6; j++) { const bx = x - 28 + 11 * j, by = y - 3 - hgt * 0.5 * hash(j, k + 1647), a2 = hash(j, k + 1648) * 3.14; line([[bx - Math.cos(a2) * 6, by - Math.sin(a2) * 3], [bx + Math.cos(a2) * 6, by + Math.sin(a2) * 3]], '#d9d0b4', 1.8); }
  if (dead < 0.5) { ctx.beginPath(); ctx.moveTo(x - 13, y); ctx.quadraticCurveTo(x - 14, y - 22, x, y - 23); ctx.quadraticCurveTo(x + 14, y - 22, x + 13, y); ctx.closePath(); fs('#07090a', '#2a3a18', 1.2);
    for (let j = 0; j < 4; j++) { const ex = x - 8 + j * 5.4, ey = y - 6 - (j % 2) * 8, bl = Math.sin(t * 1.7 + j * 2 + k) > -0.85 ? 1 : 0.1; for (const sd of [-1, 1]) { ell(ex + sd * 1.3, ey, 0.9, 0.7); fs(`rgba(170,255,80,${bl})`); } }
    glow16([x, y - 10], 26, '120,255,60', 0.35); addLightP([x, y - 10], 60, [0.5, 1, 0.3], 0.7);
    for (let j = 0; j < 4; j++) { const u = (t * 0.3 + hash(j, k + 1649)) % 1, p = LF15(x + Math.sin(u * 5 + j) * 8, y, hgt + u * 46); ell(p[0], p[1], 5 + 10 * u, 4 + 7 * u); fs(`rgba(120,180,70,${0.4 * (1 - u)})`); } }
  else { for (let j = 0; j < 5; j++) { const u = (t * 0.22 + hash(j, k + 1650)) % 1, p = LF15(x + (hash(j, k) - 0.5) * 50 + u * 14, y, 6 + u * 70); ell(p[0], p[1], 7 + 16 * u, 5 + 11 * u); fs(`rgba(70,66,60,${0.5 * (1 - u)})`); }
    ell(x, y - 2, 30, 9); fs('rgba(20,20,16,0.6)'); }
  if (v > 0 && v < 1) { const p = [x, y - 6]; for (let j = 0; j < 3; j++) { const u = clamp(v * 1.4 - j * 0.15); if (u <= 0 || u >= 1) continue; ell(p[0], p[1] + 6, 30 + 90 * u, (30 + 90 * u) * 0.42); fs(null, `rgba(230,220,190,${0.8 * (1 - u)})`, 3); } dustAt(x, y - 6, 60, v, 1651 + k); dustAt(x + 30, y, 40, v, 1661 + k);
    for (let j = 0; j < 12; j++) { const a = hash(j, k + 1652) * 6.28, d = v * (50 + 60 * hash(j, k + 1653)), p2 = LF15(x + Math.cos(a) * d, y + Math.sin(a) * d * 0.5, Math.sin(PI * Math.min(1, v * 1.2)) * (30 + 40 * hash(j, k + 1654))); ell(p2[0], p2[1], 3.4, 2.6); fs(j % 3 ? '#4a463c' : 'rgba(130,220,60,0.9)'); } }
  ctx.restore();
}
function drawTotem16(sd, t) {                                                            // the border of the Black Forest: two totems of the dark elves, a violet lantern
  const [ex, ey] = D16.places.edge, x = ex + sd * 150, y = ey - 110, tp = LF15(x, y, 74), f = 0.7 + 0.3 * Math.sin(t * 2.6 + sd);
  ell(x + 5, y + 3, 12, 5); fs('rgba(0,0,0,0.4)'); line([[x, y], tp], '#08060e', 8); line([[x, y], tp], '#1c1626', 5);
  for (let k = 0; k < 3; k++) { const p = LF15(x, y, 20 + k * 17); line([[p[0] - 9, p[1] + 3], [p[0] + 9, p[1] - 3]], '#2a2038', 3); }
  ell(tp[0], tp[1] - 6, 7.4, 8.4); fs('#e9e6f2', '#2a2038', 1); for (const s2 of [-1, 1]) { ell(tp[0] + s2 * 2.7, tp[1] - 7, 1.9, 2.3); fs('#08060e'); line([[tp[0] + s2 * 5, tp[1] - 12], [tp[0] + s2 * 15, tp[1] - 22], [tp[0] + s2 * 13, tp[1] - 30]], '#e9e6f2', 2); }
  const l = LF15(x - sd * 13, y, 52); line([LF15(x, y, 62), [l[0], l[1] - 9]], '#1c1626', 1.6); ell(l[0], l[1], 4.4, 5.6); fs(`rgba(200,130,255,${f})`, '#1c1626', 0.9); glow16(l, 32, '170,90,255', 0.5 * f); addLightP(l, 90, [0.7, 0.4, 1], 0.9 * f);
}
// ---------------------------------------------------------------- the beasts of the Black Forest
function drawBeasts16(t) {
  const bx = sv('bx16', D16.places.beast[0]), by = sv('by16', D16.places.beast[1]), v = clamp(sv('beast16', 0)); if (v <= 0) return;
  const rr = clamp((v - 0.42) / 0.58), rise = rr * rr * (3 - 2 * rr), INK = '#0a0712', RIM = 'rgba(165,105,245,0.75)';
  const SL = 1 - clamp(sv('sleep16', 0)), eye = (p, w, h, rot, open, col) => { if (open <= 0.01) return; ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(rot); ell(0, 0, w, h * open); fs(`rgba(${col || '205,125,255'},1)`); ell(0, 0, w * 0.52, h * 0.62 * open); fs('rgba(250,235,255,1)'); ell(0, 0, w * 0.13, h * 0.9 * open); fs('#12041c'); ctx.restore(); glow16(p, w * 3.2, '165,80,255', 0.5 * open); addLightP(p, w * 4.6, [0.7, 0.4, 1], 0.8 * open); };
  const fog = (p, r, a) => { ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(1, 0.8); glow16([0, 0], r, '120,74,210', a); ctx.restore(); };
  { const hz = clamp(v * 3); ctx.save(); ctx.translate(bx, by - 150); ctx.scale(1, 0.62); glow16([0, 0], 820, '104,66,196', 0.55 * hz); ctx.restore(); }
  // ---- the serpent (west): a neck as tall as a tower, a frill of spines
  { const s = 1.0, x0 = bx - 250, y0 = by + 30, e0 = clamp((v - 0.2) / 0.14), k = 0.3 + 0.7 * rise, sw = Math.sin(t * 0.9) * 14, U = (dx, up) => [x0 + dx * s, y0 - up * k * s];
    fog(U(30, 250), 300, 0.5 * Math.max(e0, rise)); ctx.save(); ctx.globalAlpha = clamp(rise * 2.5 + e0 * 0.35);
    const N = 22, sp = []; for (let j = 0; j <= N; j++) { const u = j / N; sp.push(U(Math.sin(u * 4.2) * 60 * (1 - u * 0.35) + sw * u, u * 330)); }
    for (let j = 0; j < N; j++) { line([sp[j], sp[j + 1]], RIM, 78 - 44 * j / N + 5); }
    for (let j = 0; j < N; j++) { line([sp[j], sp[j + 1]], INK, 78 - 44 * j / N); }
    for (let j = 3; j < N; j += 2) { const p = sp[j], q = sp[j + 1] || sp[j], dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1, wd = (78 - 44 * j / N) / 2; poly([[p[0] - dy / l * wd, p[1] + dx / l * wd], [q[0] - dy / l * wd, q[1] + dx / l * wd], [p[0] - dy / l * (wd + 30), p[1] + dx / l * (wd + 30) - 12]]); fs(INK, RIM, 1.6); }
    for (let j = 2; j < N; j++) { const p = sp[j], q = sp[j + 1], dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1, wd = (78 - 44 * j / N) / 2, nx = -dy / l, ny = dx / l;   // scales and belly plates
      for (let m = -2; m <= 2; m++) { const c = [p[0] + nx * wd * m * 0.36, p[1] + ny * wd * m * 0.36]; ctx.beginPath(); ctx.arc(c[0], c[1], wd * 0.2, Math.atan2(dy, dx) - 1.2, Math.atan2(dy, dx) + 1.2); ctx.strokeStyle = 'rgba(150,100,235,0.38)'; ctx.lineWidth = 1.2; ctx.stroke(); }
      line([[p[0] - nx * wd * 0.75, p[1] - ny * wd * 0.75], [p[0] - nx * wd * 0.95, p[1] - ny * wd * 0.95]], 'rgba(120,80,190,0.45)', 2); }
    const h = sp[N]; poly([[h[0] - 44, h[1] + 14], [h[0] - 26, h[1] - 34], [h[0] + 34, h[1] - 26], [h[0] + 96, h[1] + 6], [h[0] + 60, h[1] + 34], [h[0] - 10, h[1] + 40]]); fs(INK, RIM, 2.6);
    for (const [hx, hy] of [[-30, -32], [-6, -34]]) { poly([[h[0] + hx - 7, h[1] + hy + 6], [h[0] + hx + 7, h[1] + hy + 4], [h[0] + hx - 16, h[1] + hy - 44]]); fs(INK, RIM, 1.8); }
    if (rise > 0.6) { const tg = Math.sin(t * 7) * 6; line([[h[0] + 92, h[1] + 10], [h[0] + 124, h[1] + 14 + tg], [h[0] + 140, h[1] + 6 + tg]], 'rgba(225,90,160,0.9)', 2.6); line([[h[0] + 124, h[1] + 14 + tg], [h[0] + 140, h[1] + 24 + tg]], 'rgba(225,90,160,0.9)', 2.6); }
    line([[h[0] + 92, h[1] + 12], [h[0] + 50, h[1] + 24], [h[0] - 6, h[1] + 30]], 'rgba(150,100,235,0.6)', 2); for (let m = 0; m < 5; m++) { const px = h[0] + 80 - m * 16; poly([[px, h[1] + 13 + m * 2], [px + 4, h[1] + 13 + m * 2], [px + 2, h[1] + 21 + m * 2]]); fs('#d8d0f0'); }   // jaw and teeth
    ell(h[0] + 88, h[1] + 2, 3, 2); fs('#1c1230'); for (const [hx, hy] of [[-30, -32], [-6, -34]]) for (let m = 1; m < 4; m++) { const u = m / 4, a0 = [h[0] + hx - 7 + (-16 + 7) * u * 0.5, h[1] + hy + 6 - 50 * u], w = 7 * (1 - u); line([[a0[0] - w, a0[1] + 2], [a0[0] + w, a0[1]]], 'rgba(150,100,235,0.55)', 1.4); }
    ctx.restore(); eye([h[0] + 34, h[1] - 6], 13, 6.4, 0.25, e0 * SL); eye([h[0] + 6, h[1] - 12], 9, 4.4, 0.25, e0 * 0.8 * SL); }
  // ---- the winged one (east): two wings that open above the trees
  { const s = 1.05, x0 = bx + 250, y0 = by + 10, e0 = clamp((v - 0.34) / 0.14), k = 0.3 + 0.7 * rise, op = rise * (0.82 + 0.18 * Math.sin(t * 1.3)), U = (dx, up) => [x0 + dx * s, y0 - up * k * s];
    fog(U(0, 220), 320, 0.5 * Math.max(e0, rise)); ctx.save(); ctx.globalAlpha = clamp(rise * 2.5 + e0 * 0.35);
    for (const sd of [-1, 1]) { const sh = U(sd * 34, 180), tip = U(sd * (70 + 150 * op), 232 + 96 * op), f1 = U(sd * (60 + 140 * op), 120 + 20 * op), f2 = U(sd * (40 + 96 * op), 70), f3 = U(sd * 30, 60);
      ctx.beginPath(); ctx.moveTo(sh[0], sh[1]); ctx.lineTo(tip[0], tip[1]); ctx.quadraticCurveTo((tip[0] + f1[0]) / 2 - sd * 26, (tip[1] + f1[1]) / 2, f1[0], f1[1]); ctx.quadraticCurveTo((f1[0] + f2[0]) / 2 - sd * 18, (f1[1] + f2[1]) / 2 - 22, f2[0], f2[1]); ctx.quadraticCurveTo((f2[0] + f3[0]) / 2, (f2[1] + f3[1]) / 2 - 20, f3[0], f3[1]); ctx.closePath(); fs(INK, RIM, 2.6);
      line([sh, tip], RIM, 3.4); line([sh, f1], 'rgba(165,105,245,0.45)', 2.2); line([sh, f2], 'rgba(165,105,245,0.45)', 2.2); poly([[tip[0] - 5, tip[1] + 3], [tip[0] + 5, tip[1] + 3], [tip[0] + sd * 8, tip[1] - 24]]); fs(INK, RIM, 1.6); }
    for (const sd of [-1, 1]) { for (let m = 0; m < 3; m++) { const c = U(sd * (60 + 40 * m) * op, 150 + 30 * m * op + 10 * hash(m, 1630)); ell(c[0], c[1], 7 - m, 4 - m * 0.6); fs('#2a1c40', 'rgba(165,105,245,0.7)', 1.2); }   // torn membranes
      for (let m = 0; m < 3; m++) { const c0 = U(sd * 30, 8), c1 = U(sd * (36 + m * 8), -6); poly([c0, c1, U(sd * (30 + m * 8), 4)]); fs('#d8d0f0'); } }                                   // claws
    ctx.beginPath(); const b0 = U(-46, 0), b1 = U(46, 0), tp = U(0, 214); ctx.moveTo(b0[0], b0[1]); ctx.quadraticCurveTo(b0[0] - 14, tp[1] + 30, tp[0] - 30, tp[1] + 6); ctx.lineTo(tp[0] + 30, tp[1] + 6); ctx.quadraticCurveTo(b1[0] + 14, tp[1] + 30, b1[0], b1[1]); ctx.closePath(); fs(INK, RIM, 2.6);
    const h = U(0, 232); ell(h[0], h[1], 38, 30); fs(INK, RIM, 2.6); for (const sd of [-1, 1]) { poly([[h[0] + sd * 16, h[1] - 18], [h[0] + sd * 36, h[1] - 10], [h[0] + sd * 46, h[1] - 72]]); fs(INK, RIM, 2.2); }
    poly([[h[0] - 12, h[1] + 22], [h[0] + 12, h[1] + 22], [h[0] + 5, h[1] + 44], [h[0] - 5, h[1] + 44]]); fs(INK, RIM, 1.8);
    for (let m = 0; m < 6; m++) { const y0 = U(0, 40 + m * 26); line([[y0[0] - 30 + m * 3, y0[1]], [y0[0] + 30 - m * 3, y0[1] - 4]], 'rgba(150,100,235,0.4)', 2); }   // ribs
    ctx.restore(); for (const sd of [-1, 1]) eye([h[0] + sd * 15, h[1] - 2], 10.5, 5.4, sd * 0.42, e0 * SL); }
  // ---- the great one (centre): a wolf as tall as the Great Wall, horns, a rider of the dark elves on its neck
  { const s = 1.3, x0 = bx, y0 = by + 60, e0 = clamp(v / 0.16), k = 0.3 + 0.7 * rise, br = Math.sin(t * 1.5) * 5, U = (dx, up) => [x0 + dx * s, y0 - (up * k + br * rise) * s];
    fog(U(0, 190), 380, 0.55 * Math.max(e0, rise)); ctx.save(); ctx.globalAlpha = clamp(rise * 2.5 + e0 * 0.35);
    const sh = U(0, 96); ell(sh[0], sh[1], 190 * s, 104 * s * k); fs(INK, RIM, 3);
    for (let j = 0; j < 9; j++) { const u = j / 8, px = lerp(-150, 150, u), top = U(px, 96 + 90 * Math.sqrt(Math.max(0, 1 - (px / 190) ** 2)) + 34); poly([[top[0] - 13 * s, top[1] + 40 * s * k], [top[0] + 13 * s, top[1] + 40 * s * k], [top[0] + (u - 0.5) * 26, top[1]]]); fs(INK, RIM, 2); }
    for (const sd of [-1, 1]) { const e1 = U(sd * 50, 236), e2 = U(sd * 84, 216), e3 = U(sd * 78, 318); poly([e1, e2, e3]); fs(INK, RIM, 2.6); poly([[lerp(e1[0], e2[0], 0.4), e1[1] - 4], [lerp(e1[0], e2[0], 0.8), e2[1] - 6], [e3[0] - sd * 4, e3[1] + 30]]); fs('#1c1230'); }
    const hd = U(0, 196); ell(hd[0], hd[1], 86 * s, 70 * s * (0.5 + 0.5 * k)); fs(INK, RIM, 3);    for (let m = 0; m < 70; m++) { const a = PI + m / 69 * PI, r0 = [sh[0] + Math.cos(a) * 190 * s * 0.96, sh[1] + Math.sin(a) * 104 * s * k * 0.96], l = (12 + 14 * hash(m, 1641)) * s; line([r0, [r0[0] + Math.cos(a - 0.4) * l, r0[1] + Math.sin(a - 0.4) * l]], m % 3 ? INK : 'rgba(165,105,245,0.55)', 3); }   // fur along the back
    for (let m = 0; m < 40; m++) { const a = hash(m, 1642) * 6.28, r = Math.sqrt(hash(m, 1643)) * 0.85, p0 = [sh[0] + Math.cos(a) * 180 * s * r, sh[1] + Math.sin(a) * 96 * s * k * r]; line([p0, [p0[0] - 6 * s, p0[1] + 9 * s]], 'rgba(120,80,190,0.3)', 1.6); }
    { const sc0 = U(-110, 120); for (let m = 0; m < 3; m++) { const f2 = 0.6 + 0.4 * Math.sin(t * 2 + m); line([[sc0[0] + m * 14 * s, sc0[1] - 26 * s], [sc0[0] + m * 14 * s + 22 * s, sc0[1] + 20 * s]], `rgba(200,120,255,${0.8 * f2})`, 3); glow16([sc0[0] + m * 14 * s + 11 * s, sc0[1]], 26 * s, '190,110,255', 0.25 * f2); } }   // glowing scars

    for (const sd of [-1, 1]) { const r0 = U(sd * 64, 232); ctx.beginPath(); ctx.moveTo(r0[0], r0[1]); ctx.quadraticCurveTo(r0[0] + sd * 96 * s, r0[1] - 10 * s, r0[0] + sd * 84 * s, r0[1] - 104 * s * k); ctx.quadraticCurveTo(r0[0] + sd * 60 * s, r0[1] - 34 * s, r0[0] + sd * 6, r0[1] + 22 * s); ctx.closePath(); fs('#19112a', RIM, 2.6); }
    for (const sd of [-1, 1]) { const r0 = U(sd * 64, 232), c1 = [r0[0] + sd * 96 * s, r0[1] - 10 * s], e1 = [r0[0] + sd * 84 * s, r0[1] - 104 * s * k];             // ridges on the horns
      for (let m = 1; m < 8; m++) { const u = m / 8, bx = (1 - u) * (1 - u) * r0[0] + 2 * u * (1 - u) * c1[0] + u * u * e1[0], by = (1 - u) * (1 - u) * r0[1] + 2 * u * (1 - u) * c1[1] + u * u * e1[1], w = 12 * s * (1 - u * 0.8); line([[bx - w * 0.7, by + w * 0.4], [bx + w * 0.7, by - w * 0.4]], 'rgba(165,105,245,0.5)', 2); } }
    { const cc = U(0, 128); for (let m = -5; m <= 5; m++) { const p0 = [cc[0] + m * 15 * s, cc[1] + Math.abs(m) * m * 0.4 * s - Math.abs(m) * 3 * s]; ell(p0[0], p0[1], 7 * s, 4.4 * s, m * 0.1); fs(null, '#6a6680', 3.2); ell(p0[0], p0[1], 7 * s, 4.4 * s, m * 0.1); fs(null, '#a8a4c0', 1.2); } }   // a heavy chain collar
    const sn = U(0, 150); ell(sn[0], sn[1], 44 * s, 36 * s * (0.5 + 0.5 * k)); fs(INK, RIM, 2.6); ell(sn[0], sn[1] - 14 * s * k, 15 * s, 9 * s); fs('#1c1230', RIM, 1.6);
    for (const sd of [-1, 1]) { const f0 = [sn[0] + sd * 20 * s, sn[1] + 22 * s * k]; poly([[f0[0] - 7 * s, f0[1]], [f0[0] + 7 * s, f0[1]], [f0[0], f0[1] + 34 * s * k]]); fs('#e9e0ff', '#5a3c8c', 1.2); }
    ctx.restore();
    for (const sd of [-1, 1]) eye(U(sd * 36, 206), 19 * s, 8.6 * s, sd * 0.38, e0 * Math.max(SL, sd < 0 ? clamp(sv('eye16', 0)) : 0));
    if (sv('sleep16', 0) > 0.5 && rise > 0.5) { const sn2 = U(0, 150); for (let m = 0; m < 4; m++) { const u = (t * 0.35 + m / 4) % 1; ell(sn2[0] + (m % 2 ? 1 : -1) * 22 * s + u * 30 * s, sn2[1] + 20 * s - u * 40 * s, (10 + 30 * u) * s, (6 + 16 * u) * s); fs(`rgba(150,120,210,${0.25 * (1 - u)})`); } }   // slow breath in the cold
    if (rise > 0.75) { const a = clamp((rise - 0.75) / 0.25), p = U(-118, 262), f = 0.75 + 0.25 * Math.sin(t * 3); ctx.save(); ctx.globalAlpha = a;                                // the rider and the lantern (tiny: it gives the size)
      poly([[p[0] - 5, p[1] + 14], [p[0] + 5, p[1] + 14], [p[0] + 2.6, p[1]], [p[0] - 2.6, p[1]]]); fs('#0d0b14', 'rgba(200,140,255,0.9)', 0.9); ell(p[0], p[1] - 3, 3, 3.3); fs('#e9e6f2'); line([[p[0] + 4, p[1] + 10], [p[0] + 16, p[1] - 16]], '#b9b4c8', 1.2);
      ell(p[0] + 16, p[1] - 19, 3.4, 4.2); fs(`rgba(220,160,255,${f})`); ctx.restore(); glow16([p[0] + 16, p[1] - 19], 30, '190,110,255', 0.6 * a * f); addLightP([p[0] + 16, p[1] - 19], 70, [0.75, 0.45, 1], a); }
  }
}
// ---------------------------------------------------------------- units
function rider16(p, K, f, type, t, aim) {                                                // 1 the commander (red cape, gold helm), 2 his second (blue cape, silver helm), 3 an archer of the guild (green hood)
  const cape = [[0.84, 0.13, 0.12], [0.16, 0.40, 0.84], [0.24, 0.52, 0.28]][type - 1], body = [[0.32, 0.23, 0.16], [0.27, 0.26, 0.32], [0.38, 0.29, 0.18]][type - 1], wv = Math.sin(t * 9 + type) * 1.3;
  const sh = [p[0], p[1] - 7.4 * K], hd = [p[0] + f * 0.6 * K, p[1] - 10.3 * K];
  poly([[sh[0] - f * 1.2 * K, sh[1] - 0.6 * K], [sh[0] - f * 10.5 * K, sh[1] + (1.2 + wv) * K], [sh[0] - f * 9.5 * K, sh[1] + (5.6 + wv * 0.6) * K], [sh[0] - f * 2 * K, sh[1] + 5.2 * K]]); fs(css(cape), css(cape.map(v => v * 0.5)), 0.5 * K);
  line([[p[0] + f * 0.6 * K, p[1] - 1.4 * K], [p[0] + f * 2.4 * K, p[1] + 2.6 * K]], css(body.map(v => v * 0.7)), 2.1 * K);
  poly([[p[0] - 2.5 * K, p[1]], [p[0] + 2.5 * K, p[1]], [sh[0] + 2.2 * K, sh[1]], [sh[0] - 2.2 * K, sh[1]]]); fs(css(body), css(body.map(v => v * 0.45)), 0.6 * K);
  ell(hd[0], hd[1], 2.3 * K, 2.4 * K); fs(css([0.93, 0.78, 0.64]), 'rgba(60,36,20,0.9)', 0.5 * K);
  if (type < 3) { ctx.beginPath(); ctx.ellipse(hd[0], hd[1] - 0.4 * K, 2.6 * K, 2.5 * K, 0, PI, 2 * PI); ctx.closePath(); fs(css(type === 1 ? [0.97, 0.78, 0.22] : [0.82, 0.85, 0.90]), 'rgba(40,30,10,0.8)', 0.5 * K); line([[hd[0], hd[1] - 2.8 * K], [hd[0] - f * 3.2 * K, hd[1] - 4.8 * K + wv * 0.3 * K]], css(cape), 1.5 * K); }
  else { poly([[hd[0] - 2.8 * K, hd[1] + 0.6 * K], [hd[0] - f * 0.6 * K, hd[1] - 4.2 * K], [hd[0] + 2.8 * K, hd[1] + 0.6 * K]]); fs(css(cape.map(v => v * 0.85)), css(cape.map(v => v * 0.4)), 0.4 * K); }
  const bw = [sh[0] + f * 4.8 * K, sh[1] + 1.2 * K]; line([[sh[0] + f * 1.6 * K, sh[1] + 1.2 * K], bw], css(body), 1.5 * K);
  ctx.beginPath(); ctx.ellipse(bw[0], bw[1], 2.2 * K, 6.2 * K, f * 0.3, f > 0 ? -PI / 2 : PI / 2, f > 0 ? PI / 2 : PI * 1.5); ctx.strokeStyle = '#5a3c20'; ctx.lineWidth = 1.1 * K; ctx.stroke();
  if (aim) { const a0 = [bw[0] - f * 3.8 * K, bw[1] - 1 * K], a1 = [bw[0] + f * 5.2 * K, bw[1] + 2 * K], fl = 0.8 + 0.2 * Math.sin(t * 13 + type); line([a0, a1], '#e8d8b0', 0.8 * K); ell(a1[0], a1[1], 1.9 * K * fl, 1.9 * K * fl); fs('rgba(255,150,40,1)'); glow16(a1, 7 * K, '255,140,40', 0.5); addLightP(a1, 26, [1, 0.6, 0.25], 0.6); }
}
function wolf16(x, y, t, i, e) {                                                         // a white wolf of the ice forest
  const K = e.k || 0.85, f = face16(e), run = e.moving ? 1 : 0, ph = t * 14 + hash(i, 1661) * 6.28, sit = e.sit ? 1 : 0, bow = clamp(e.bow || 0), growl = clamp(e.growl || 0), howl = clamp(e.howl || 0), tame = clamp(e.tame ?? sv('tame16', 0));
  const bob = run ? Math.abs(Math.sin(ph)) * 1.3 : 0.25 * Math.sin(t * 2.2 + i), Q = F16(x, y, K, f), W = [0.95, 0.97, 1.0], Wd = [0.74, 0.81, 0.90], EDGE = 'rgba(70,95,130,0.85)';
  ell(x, y + 1, 9.5 * K, 3 * K); fs('rgba(0,0,0,0.3)');
  const hip = sit ? Q(-4.2, 3.8) : Q(-5.5, 7.6 + bob), sh = sit ? Q(3.4, 8.8) : Q(5, 8.4 + bob * 0.8 - 2.4 * bow);
  const tw = Math.sin(t * (run ? 9 : 3.4) + i) * (growl > 0.3 ? 0.3 : 1.1), tl0 = sit ? Q(-7.4, 2.6) : Q(-8.6, 8 + bob), tl1 = sit ? Q(-13.4, 1.4 + tw * 0.4) : Q(-15.2, (run ? 8.6 : 5) + bob + tw);
  line([tl0, tl1], css(Wd), 3.8 * K); line([tl0, tl1], css(W), 2.5 * K);
  const leg = (dx, top, phs, far) => { const s = run ? Math.sin(ph + phs) : 0, lift = run ? Math.max(0, Math.cos(ph + phs)) * 2.4 : 0, a = Q(dx, top), kn = Q(dx + s * 2.2 - 0.5, top * 0.5 + lift * 0.5), ft = Q(dx + s * 5, lift), c = far ? Wd.map(v => v * 0.92) : W;
    line([a, kn, ft], EDGE, 2.9 * K); line([a, kn, ft], css(c), 2.1 * K); line([ft, [ft[0] + f * 1.5 * K, ft[1]]], css(c), 2.2 * K); };
  if (sit) leg(4.4, 8, 0, true); else { leg(-6.6, 6.6 + bob, 0, true); leg(4.2, 7 + bob, PI, true); }
  const bc = [(hip[0] + sh[0]) / 2, (hip[1] + sh[1]) / 2], ang = Math.atan2(sh[1] - hip[1], sh[0] - hip[0]);
  ell(bc[0], bc[1], (sit ? 6.4 : 8.2) * K, 4.3 * K, ang); fs(css(W), EDGE, 0.7 * K);
  if (sit) { ell(hip[0], hip[1], 5 * K, 4.2 * K); fs(css(W), EDGE, 0.7 * K); line([Q(-3.6, 1), Q(-0.6, 0.6)], css(W), 2.4 * K); }
  ell(bc[0] - f * 0.5 * K, bc[1] + 2.3 * K, 5.6 * K, 1.7 * K, ang); fs(css(Wd));
  ell(sh[0], sh[1] + 0.4 * K, 4.5 * K, 4.9 * K); fs(css(W), EDGE, 0.7 * K);
  if (e.hurt > 0.02) for (let k = 0; k < 3; k++) line([[bc[0] - (2.6 - k * 1.8) * K, bc[1] - 2.2 * K], [bc[0] - (1.2 - k * 1.8) * K, bc[1] + 1.4 * K]], `rgba(170,22,30,${0.9 * e.hurt})`, 0.8 * K);
  if (growl > 0.1) for (let k = 0; k < 6; k++) { const u = k / 5, p = [lerp(hip[0], sh[0], u), lerp(hip[1], sh[1], u) - 3.6 * K]; poly([[p[0] - 1.2 * K, p[1] + 1.2 * K], [p[0] + 1.2 * K, p[1] + 1.2 * K], [p[0] - f * 0.8 * K, p[1] - 2.6 * K * growl]]); fs(css(W), EDGE, 0.4 * K); }
  if (sit) leg(5.6, 8.2, 0, false); else { leg(-4.6, 6.6 + bob, PI, false); leg(6.2, 7 + bob, 0, false); }
  const hd = sit ? Q(6.8, 13.2 + 2.2 * howl - 5 * bow) : Q(9.8, 11.6 + bob * 0.6 - 6.6 * bow + 2.6 * howl - 1.4 * growl), sn = [hd[0] + f * (4.8 - 1.8 * howl) * K, hd[1] + (1.3 - 4.6 * howl + 0.8 * bow) * K];
  line([sh, hd], EDGE, 6 * K); line([sh, hd], css(W), 5.2 * K);
  for (const sd of [1, 0]) { const ex = hd[0] - f * (0.2 + sd * 1.8) * K; poly([[ex - 1.2 * K, hd[1] - 1.9 * K], [ex + 1.2 * K, hd[1] - 2.1 * K], [ex - f * growl * 2.4 * K, hd[1] - (5.6 - 1.8 * growl) * K]]); fs(css(sd ? Wd : W), EDGE, 0.5 * K); }
  ell(hd[0], hd[1], 3.4 * K, 3.1 * K); fs(css(W), EDGE, 0.7 * K);
  poly([[hd[0] + f * 1.4 * K, hd[1] - 1.6 * K], sn, [hd[0] + f * 1.2 * K, hd[1] + 2.3 * K]]); fs(css(W), EDGE, 0.6 * K);
  if (growl > 0.3 || howl > 0.5) { const m0 = [hd[0] + f * 1.6 * K, hd[1] + 1.9 * K], m1 = [sn[0] - f * 0.4 * K, sn[1] + (1.5 + 0.8 * growl) * K]; poly([m0, sn, m1]); fs('#5a1420'); for (let k = 0; k < 3; k++) { const u = 0.3 + k * 0.25, p = [lerp(m0[0], sn[0], u), lerp(m0[1], sn[1], u) + 0.3 * K]; poly([[p[0] - 0.4 * K, p[1]], [p[0] + 0.4 * K, p[1]], [p[0], p[1] + 1 * K]]); fs('#ffffff'); } }
  ell(sn[0], sn[1], 0.95 * K, 0.8 * K); fs('#1a1c22');
  const ey = [hd[0] + f * 1.3 * K, hd[1] - 0.7 * K]; ell(ey[0], ey[1], 0.8 * K, 0.62 * K); fs(growl > 0.3 ? 'rgba(130,235,255,1)' : '#1c3a6a'); line([[ey[0] - f * 1 * K, ey[1] - 1.1 * K], [ey[0] + f * 1 * K, ey[1] - (0.7 - 0.5 * growl) * K]], EDGE, 0.5 * K);
  if (growl > 0.3) { glow16(ey, 5 * K, '120,220,255', 0.7 * growl); addLightP(ey, 16, [0.5, 0.9, 1], 0.8 * growl); }
  if (tame > 0.02) { const c0 = [lerp(sh[0], hd[0], 0.3) - f * 0.6 * K, lerp(sh[1], hd[1], 0.3) + 3.4 * K], c1 = [lerp(sh[0], hd[0], 0.3) + f * 1.4 * K, lerp(sh[1], hd[1], 0.3) - 3.2 * K], fl = 0.75 + 0.25 * Math.sin(t * 4 + i);
    line([c0, c1], `rgba(30,90,120,${tame})`, 1.7 * K); line([c0, c1], `rgba(110,240,255,${tame * fl})`, 1 * K); glow16([(c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2], 5 * K, '90,230,255', 0.45 * tame * fl); addLightP([(c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2], 14, [0.4, 0.9, 1], 0.6 * tame); }
  if (e.breath && Math.sin(t * 1.6 + i) > 0.2) { const u = (t * 0.8 + hash(i, 1662)) % 1; ell(sn[0] + f * (2 + 6 * u) * K, sn[1] - u * 2 * K, (1 + 3 * u) * K, (0.8 + 2 * u) * K); fs(`rgba(255,255,255,${0.5 * (1 - u)})`); }
  return true;
}
function griffin16(x, y, t, i, e) {                                                      // a griffin of the canyons: a lion's body, an eagle's head and wings; z lifts it above its shadow
  const K = e.k || 1.5, f = face16(e), z = e.z || 0, perch = e.perch ? 1 : 0, w = t * (e.flap || 7.5) + hash(i, 1671) * 6.28, c = perch ? 0 : 0.5 + 0.5 * Math.cos(w), bob = perch ? 0.2 * Math.sin(t * 2 + i) : Math.sin(w + 0.7) * 1.7;
  const Q0 = F16(x, y, K, f, z), Q = (dx, up) => Q0(dx, up + bob + (perch ? 5.6 : 0)), TAN = [0.84, 0.64, 0.34], TAND = [0.60, 0.42, 0.20], CREAM = [0.98, 0.94, 0.84], BROWN = [0.56, 0.38, 0.20], DARKF = [0.30, 0.21, 0.13], GOLD = [0.99, 0.78, 0.20], EDGE = 'rgba(60,38,16,0.85)';
  const sa = 0.36 * clamp(1 - z / 700, 0.35, 1), sk = 1 + z / 500; { const zs = (e.sz || 0) * 0.7, zz = Math.max(0, z - (e.sz || 0)), sk2 = 1 + zz / 500; ell(x - zz * 0.06, y + 1.5 - zs, (13 + 4 * c) * K * sk2, (5 + 14 * c * (1 - perch)) * K * sk2); fs(`rgba(0,0,0,${0.36 * clamp(1 - zz / 700, 0.35, 1)})`); }
  const wing = (dir, len, dk) => {
    const r0 = Q(6.5, 4.4), r1 = Q(-6.5, 3.4), tip = [r0[0] - f * (2 + 8 * (1 - c)) * K, r0[1] + dir * len * K], el = [lerp(r0[0], tip[0], 0.45) + f * 4.2 * K, lerp(r0[1], tip[1], 0.45)], n = 10, edge = [];
    for (let k = 0; k <= n; k++) { const u = k / n, ax = lerp(tip[0], r1[0], u), ay = lerp(tip[1], r1[1], u), out = 10 * Math.sin(u * PI * 0.88 + 0.3) + (k % 2 ? 0 : 2.2); edge.push([ax - f * out * K, ay + dir * (k % 2 ? 0 : 1.1) * K]); }
    ctx.beginPath(); ctx.moveTo(r0[0], r0[1]); ctx.quadraticCurveTo(el[0], el[1], tip[0], tip[1]); for (const p of edge) ctx.lineTo(p[0], p[1]); ctx.closePath(); fs(css(CREAM.map(v => v * dk)), EDGE, 0.6 * K);
    const cm = [lerp(tip[0], r1[0], 0.42) - f * 3 * K, lerp(tip[1], r1[1], 0.42)], ct = [lerp(el[0], tip[0], 0.62), lerp(el[1], tip[1], 0.62)];
    ctx.beginPath(); ctx.moveTo(r0[0], r0[1]); ctx.quadraticCurveTo(el[0], el[1], ct[0], ct[1]); ctx.lineTo(cm[0], cm[1]); ctx.lineTo(r1[0], r1[1]); ctx.closePath(); fs(css(BROWN.map(v => v * dk)));
    for (let k = 1; k < n; k++) line([[lerp(el[0], edge[k][0], 0.3), lerp(el[1], edge[k][1], 0.3)], edge[k]], 'rgba(70,48,26,0.5)', 0.45 * K);
    for (let k = 0; k <= n; k += 2) { ell(edge[k][0] + f * 0.9 * K, edge[k][1] - dir * 0.3 * K, 1.7 * K, 1.1 * K); fs(css(DARKF.map(v => v * dk))); }
    ctx.beginPath(); ctx.moveTo(r0[0], r0[1]); ctx.quadraticCurveTo(el[0], el[1], tip[0], tip[1]); ctx.strokeStyle = css(TAND.map(v => v * dk)); ctx.lineWidth = 1.5 * K; ctx.lineCap = 'round'; ctx.stroke();
  };
  if (!perch) wing(-1, 17 + 22 * c, 0.86);
  const tl = []; for (let k = 0; k <= 8; k++) { const u = k / 8; tl.push(Q(-11 - u * 11, 3.4 + Math.sin(u * 3 + t * 3 + i) * 2.2 * u + (perch ? -2 * u : 1.5 * u))); }
  line(tl, EDGE, 2.2 * K); line(tl, css(TAN), 1.5 * K); ell(tl[8][0], tl[8][1], 2 * K, 1.5 * K); fs(css(DARKF));
  const hleg = (far) => { const a = Q(-9, 2.4), b2 = perch ? Q(-10.6, -1.6) : Q(-13.6, 0.6), c2 = perch ? Q(-8.8, -5.4) : Q(-18.2, 1.6), cl = far ? TAND : TAN; line([a, b2, c2], EDGE, 3.4 * K); line([a, b2, c2], css(cl), 2.6 * K); ell(c2[0] + (perch ? f * 1.2 * K : -f * 0.6 * K), c2[1], 2 * K, 1.4 * K); fs(css(cl), EDGE, 0.4 * K); };
  hleg(true);
  const bd = Q(-3.6, 3); ell(bd[0], bd[1], 9.6 * K, 4.7 * K, perch ? -f * 0.2 : 0); fs(css(TAN), EDGE, 0.7 * K); ell(bd[0] - f * 1 * K, bd[1] + 2.2 * K, 7 * K, 2 * K); fs(css(TAND));
  hleg(false);
  const fleg = (o) => { const a = Q(5.5 - o, 2.6), b2 = perch ? Q(6.3 - o, -2.2) : Q(9.6, -0.8), c2 = perch ? Q(6.9 - o, -5.3) : Q(12.6, -2.4); line([a, b2, c2], EDGE, 2.6 * K); line([a, b2, c2], css(GOLD), 1.8 * K); for (let k = -1; k <= 1; k++) line([c2, [c2[0] + f * 2.2 * K, c2[1] + (k * 1.3 + 0.8) * K]], '#2a1c0c', 0.8 * K); };
  if (perch) fleg(2.6); fleg(0);
  const ch = perch ? Q(5.4, 6.4) : Q(6, 4.6); ell(ch[0], ch[1], 5.5 * K, 5.3 * K); fs(css(CREAM), EDGE, 0.7 * K);
  for (let k = 0; k < 7; k++) { const a = hash(k, 1672) * 2.4 + 0.4, r = 1.6 + 2.8 * hash(k, 1673); line([[ch[0] + Math.cos(a) * r * K - 1 * K, ch[1] + Math.sin(a) * r * K * 0.8], [ch[0] + Math.cos(a) * r * K + 1 * K, ch[1] + Math.sin(a) * r * K * 0.8 + 0.5 * K]], 'rgba(150,120,80,0.6)', 0.5 * K); }
  if (perch) { for (let k = 3; k >= 0; k--) { const p = Q(-9 - k * 2.3, 5.2 - k * 1.0); ell(p[0], p[1], 3 * K, 1.3 * K, -f * 0.36); fs(css(k % 2 ? CREAM : DARKF), EDGE, 0.3 * K); } const fw = Q(-2.6, 7.2); ell(fw[0], fw[1], 10 * K, 3.9 * K, -f * 0.24); fs(css(BROWN), EDGE, 0.6 * K); ell(fw[0] + f * 2 * K, fw[1] - 0.6 * K, 6 * K, 2.2 * K, -f * 0.24); fs(css(TAND)); for (let k = 0; k < 4; k++) { const p = Q(-6 + k * 2.6, 6.4 + k * 0.5); line([[p[0], p[1] - 1.6 * K], [p[0] - f * 1.6 * K, p[1] + 1.8 * K]], 'rgba(60,38,16,0.5)', 0.45 * K); } }
  if (e.rider) rider16(Q(-1.2, 6.2), 1.12 * Math.sqrt(K / 1.5), f, e.rider, t, e.aim ?? 1);
  const hd = perch ? Q(9.6, 12.4) : Q(11.6, 8.8), bk = [hd[0] + f * 2.4 * K, hd[1] - 0.6 * K];
  line([ch, hd], EDGE, 5.8 * K); line([ch, hd], css(CREAM), 5 * K);
  for (let k = 0; k < 3; k++) { const p0 = [hd[0] - f * 2 * K, hd[1] - (1.6 - k * 1.2) * K]; poly([[p0[0], p0[1] - 0.8 * K], [p0[0], p0[1] + 0.8 * K], [p0[0] - f * (5.4 - k) * K, p0[1] - (1.8 - k * 1.5) * K + Math.sin(t * 8 + k) * 0.4 * K]]); fs(css(k === 1 ? CREAM : BROWN), EDGE, 0.4 * K); }
  ell(hd[0], hd[1], 3.6 * K, 3.3 * K); fs(css(CREAM), EDGE, 0.7 * K);
  poly([[bk[0], bk[1] - 1.5 * K], [bk[0] + f * 3.8 * K, bk[1] - 0.2 * K], [bk[0] + f * 4.6 * K, bk[1] + 2.4 * K], [bk[0] + f * 2.6 * K, bk[1] + 1.4 * K], [bk[0], bk[1] + 1.9 * K]]); fs(css(GOLD), '#5a3a08', 0.6 * K);
  line([[bk[0] + f * 0.2 * K, bk[1] + 0.7 * K], [bk[0] + f * 2.8 * K, bk[1] + 0.9 * K]], '#5a3a08', 0.4 * K);
  const ey = [hd[0] + f * 1.1 * K, hd[1] - 0.8 * K]; ell(ey[0], ey[1], 0.95 * K, 0.8 * K); fs('#ffb020', '#1a1008', 0.4 * K); ell(ey[0] + f * 0.15 * K, ey[1], 0.4 * K, 0.5 * K); fs('#1a1008'); line([[ey[0] - f * 1.3 * K, ey[1] - 1.4 * K], [ey[0] + f * 1.5 * K, ey[1] - 0.7 * K]], '#3a2a14', 0.7 * K);
  if (!perch) wing(1, 12 + 17 * c, 1);
  return true;
}
function golem16(x, y, t, i, e) {                                                        // a golem of the stone forest: boulders, moss, runes; wake 0 = a heap of stones, smash 0 > 1 (fists up) > 2 (slam)
  const K = e.k || 1.0, f = face16(e), wk = clamp(e.wake ?? 1), w = wk * wk * (3 - 2 * wk), sm = e.smash || 0, mv = e.moving ? 1 : 0, ph = t * 3.4 + hash(i, 1681) * 6.28, tame = clamp(e.tame ?? 1);
  const stp = mv ? Math.sin(ph) : 0, bob = (mv ? Math.abs(Math.sin(ph)) * 1.5 : 0.35 * Math.sin(t * 1.3)) * w, Q = F16(x, y, K, f), S1 = [0.58, 0.59, 0.63], S2 = [0.46, 0.47, 0.53], S3 = [0.66, 0.67, 0.70];
  const col = tame > 0.5 ? '110,255,225' : '255,150,40', glw = w * (0.7 + 0.3 * Math.sin(t * 3 + i)), shk = w > 0.03 && w < 0.97 ? 1 : 0;
  ell(x, y + 2, (17 + 4 * (1 - w)) * K, 6.5 * K); fs('rgba(0,0,0,0.36)');
  const part = (dx, up, rx, ry, seed, hx, hup, c) => { const p = Q(lerp(hx, dx, w) + shk * Math.sin(t * 31 + seed) * 0.35, lerp(hup, up, w) + shk * Math.cos(t * 27 + seed) * 0.35); rock16(p[0], p[1], rx * K, ry * K, seed + 40, c || S1, 0.9 * K); return p; };
  const cyc = sm % 2, up = cyc < 1 ? cyc * cyc * (3 - 2 * cyc) : 1 - (cyc - 1) ** 2, slam = sm >= 1.999 && cyc < 1 ? 1 - up : (cyc >= 1 ? (cyc - 1) ** 2 : 0);                 // up: fists raised · slam: fists on the ground in front
  const fist = (sd) => { const hang = [sd * 18.5 + stp * sd * 1.5, 12 + bob], rais = [sd * 13 + 5, 47], grd = [sd * 7 + 15, 4.6], a = sm > 0 ? (cyc < 1 ? [lerp(sm >= 1.999 ? grd[0] : hang[0], rais[0], up), lerp(sm >= 1.999 ? grd[1] : hang[1], rais[1], up)] : [lerp(rais[0], grd[0], (cyc - 1) ** 2), lerp(rais[1], grd[1], (cyc - 1) ** 2)]) : hang; return a; };
  const lift = (sd) => Math.max(0, stp * sd) * 3.2;
  part(-6.4 - stp * 2.6, 2.6 + lift(-1), 5.6, 3.2, 1, -10, 2.6); part(6.4 + stp * 2.6, 2.6 + lift(1), 5.6, 3.2, 2, 9, 2.6);
  part(-5.6 - stp * 1.2, 9.4 + bob * 0.4, 4.3, 5.6, 3, -3.4, 3.6, S2); part(5.6 + stp * 1.2, 9.4 + bob * 0.4, 4.3, 5.6, 4, 3.8, 4.2, S2);
  part(0, 16.4 + bob, 8.2, 4.7, 5, 0, 7.2, S2);
  const fa = fist(-1), ua = Q(lerp(-15.5, lerp(-16.8, fa[0], 0.45), w), lerp(3.2, lerp(31, fa[1], 0.45), w) + bob * (sm ? 0 : 1)); rock16(ua[0], ua[1], 4.3 * K, 6 * K, 46, S2, 0.9 * K);
  const fp = part(fa[0], fa[1], 5.8, 5.6, 7, -19.5, 3.2, S3);
  const tor = part(0, 26.4 + bob, 12.6, 9.6, 6, 0, 12, S1);
  part(-13.6, 31.6 + bob, 6.2, 5.1, 8, -11, 5.2, S3); part(13.6, 31.6 + bob, 6.2, 5.1, 9, 11.4, 5.6, S3);
  const hd = part(1.6, 38.8 + bob, 6.6, 5.5, 10, 2, 19.5, S3);
  const fb = fist(1), ub = Q(lerp(15.5, lerp(16.8, fb[0], 0.45), w), lerp(3.2, lerp(31, fb[1], 0.45), w) + bob * (sm ? 0 : 1)); rock16(ub[0], ub[1], 4.3 * K, 6 * K, 47, S2, 0.9 * K);
  const fq = part(fb[0], fb[1], 5.8, 5.6, 11, 19.8, 3.2, S3);
  ell(tor[0] - 5 * K * f, tor[1] - 7.4 * K, 6 * K, 2.4 * K); fs('rgba(86,136,60,0.92)'); ell(hd[0], hd[1] - 4.6 * K, 4.2 * K, 1.5 * K); fs('rgba(96,150,66,0.92)'); ell(hd[0] + f * 1 * K, hd[1] + 0.4 * K, 4.6 * K, 1.7 * K); fs('#23252c');   // moss, the dark slit of the eyes
  { const s0 = Q(lerp(-11, -14, w), lerp(7.6, 35.6, w) + bob), s1 = [s0[0] - 1 * K, s0[1] - 6 * K]; line([s0, s1], '#4a3218', 0.9 * K); ell(s1[0], s1[1] - 1.6 * K, 2.8 * K, 2.3 * K); fs('rgba(70,140,60,1)'); ell(s1[0] - 0.6 * K, s1[1] - 2.2 * K, 1.5 * K, 1.2 * K); fs('rgba(120,190,90,1)'); }
  if (glw > 0.02) {                                                                                                                         // the runes and the eyes
    const sp = []; for (let k = 0; k <= 26; k++) { const a = k / 26 * 3.4 * PI, r = k / 26 * 6.6 * K; sp.push([tor[0] + Math.cos(a) * r, tor[1] + Math.sin(a) * r * 0.8]); }
    line(sp, 'rgba(30,34,40,0.8)', 1.5 * K); line(sp, `rgba(${col},${glw})`, 0.9 * K); glow16(tor, 15 * K, col, 0.4 * glw); addLightP(tor, 50 * K, tame > 0.5 ? [0.5, 1, 0.9] : [1, 0.6, 0.25], 0.8 * glw);
    for (const sd of [-1, 1]) { const ey = [hd[0] + (f * 1 + sd * 2) * K, hd[1] + 0.4 * K]; ell(ey[0], ey[1], 1.35 * K, 1.0 * K); fs(`rgba(${col},${glw})`); glow16(ey, 4.4 * K, col, 0.6 * glw); }
    for (const q of [fp, fq]) { line([[q[0] - 2.4 * K, q[1]], [q[0], q[1] - 2 * K], [q[0] + 2.4 * K, q[1]], [q[0], q[1] + 2 * K], [q[0] - 2.4 * K, q[1]]], `rgba(${col},${glw * 0.9})`, 0.7 * K); }
  }
  if (shk) { dustAt(x, y - 4 * K, 22 * K, w, 1682 + i); dustAt(x + 12 * K, y - 2 * K, 16 * K, w, 1683 + i); }
  if (sm > 0 && (cyc > 1.86 || (sm >= 1.999 && cyc < 0.3))) { const u = cyc > 1.86 ? (cyc - 1.86) / 0.44 : (cyc + 0.14) / 0.44, c0 = Q(15, 2); for (let k = 0; k < 2; k++) { const uu = clamp(u * 1.2 - k * 0.2); if (uu <= 0 || uu >= 1) continue; ell(c0[0], c0[1] + 2 * K, (10 + 34 * uu) * K, (4 + 13 * uu) * K); fs(null, `rgba(240,230,205,${0.85 * (1 - uu)})`, 1.6 * K); } dustAt(c0[0], c0[1], 20 * K, u, 1684 + i); }
  if (mv && Math.abs(stp) > 0.92) dustAt(x + f * stp * 6 * K, y, 9 * K, 0.5, 1685 + i);
  return true;
}
function stag16(x, y, t, i, e) {                                                         // the stag of light of the miracle forest: it heals whoever walks beside it
  const K = e.k || 0.95, f = face16(e), kn = clamp(e.kneel || 0), mv = e.moving ? 1 : 0, ph = t * 8 + hash(i, 1691) * 6.28, bob = mv ? Math.abs(Math.sin(ph)) * 1.1 : 0.3 * Math.sin(t * 1.6), heal = clamp(e.heal ?? sv('heal16', 0)), Q = F16(x, y, K, f);
  const C1 = [1.0, 0.99, 0.90], C2 = [0.99, 0.88, 0.56], EDGE = 'rgba(190,140,50,0.9)';
  for (let k = 0; k < 3; k++) { const u = (t * 0.42 + k / 3) % 1; ell(x, y + 1, (9 + 30 * u) * K, (3.4 + 11 * u) * K); fs(null, `rgba(255,238,150,${0.75 * (1 - u)})`, 1.1 * K); }
  if (heal > 0.02) for (let k = 0; k < 3; k++) { const u = (t * 0.5 + k / 3) % 1; ell(x, y + 1, (20 + 90 * u) * K, (8 + 34 * u) * K); fs(null, `rgba(150,255,170,${0.8 * heal * (1 - u)})`, 1.8 * K); }
  ell(x, y + 1, 12 * K, 4 * K); fs('rgba(255,240,170,0.5)'); glow16(Q(1, 9), 34 * K, '255,236,160', 0.34); addLightP(Q(1, 9), 70 * K, [1, 0.92, 0.6], 0.9);
  const leg = (dx, top, phs, far, fr) => { const s = mv ? Math.sin(ph + phs) : 0, lf = mv ? Math.max(0, Math.cos(ph + phs)) * 2 : 0, q = kn * (fr || 0), a = Q(dx, top), kj = Q(dx + s * 2 + 0.4 + 2.6 * q, (top * 0.5 + lf * 0.5) * (1 - 0.8 * q)), ft = Q(dx + s * 4.4 - 2.8 * q, lf + 0.5 * q); line([a, kj, ft], EDGE, 1.9 * K); line([a, kj, ft], css(far ? C2 : C1), 1.2 * K); ell(ft[0], ft[1], 0.9 * K, 0.7 * K); fs('#c89a3c'); };
  leg(-6, 9 + bob, 0, true); leg(4.4, 9.6 + bob - 5.5 * kn, PI, true, 1);
  const hip = Q(-5.4, 10.8 + bob), sh = Q(4.6, 11.8 + bob - 5.5 * kn), bc = [(hip[0] + sh[0]) / 2, (hip[1] + sh[1]) / 2];
  ell(bc[0], bc[1], 8 * K, 4 * K, Math.atan2(sh[1] - hip[1], sh[0] - hip[0])); fs(css(C1), EDGE, 0.7 * K); ell(bc[0], bc[1] + 2 * K, 5.6 * K, 1.6 * K); fs(css(C2));
  line([Q(-8.6, 11.4 + bob), Q(-10.4, 12.6 + bob)], css(C1), 2 * K);
  for (let k = 0; k < 5; k++) { const p = [lerp(hip[0], sh[0], 0.15 + k * 0.17), bc[1] - (0.6 + (k % 2) * 1.3) * K]; ell(p[0], p[1], 0.75 * K, 0.6 * K); fs('rgba(255,222,120,0.95)'); }
  leg(-4.2, 9 + bob, PI, false); leg(6, 9.6 + bob - 5.5 * kn, 0, false, 1);
  const hd = Q(8.6 + 2.4 * kn, 18.6 + bob - 11 * kn), sn = [hd[0] + f * 4.2 * K, hd[1] + (1.5 + 2.4 * kn) * K];
  line([sh, hd], EDGE, 4.4 * K); line([sh, hd], css(C1), 3.6 * K);
  ell(hd[0], hd[1], 2.7 * K, 2.4 * K); fs(css(C1), EDGE, 0.6 * K); poly([[hd[0] + f * 1.2 * K, hd[1] - 1.4 * K], sn, [hd[0] + f * 1 * K, hd[1] + 2 * K]]); fs(css(C1), EDGE, 0.5 * K); ell(sn[0], sn[1], 0.7 * K, 0.6 * K); fs('#7a5a2a');
  poly([[hd[0] - f * 1.4 * K, hd[1] - 1.4 * K], [hd[0] - f * 4.6 * K, hd[1] - 2.6 * K], [hd[0] - f * 1.8 * K, hd[1] + 0.2 * K]]); fs(css(C2), EDGE, 0.4 * K);
  ell(hd[0] + f * 1 * K, hd[1] - 0.5 * K, 0.7 * K, 0.6 * K); fs('#3a6ad0');
  for (const sd of [0, 1]) { const b0 = [hd[0] - f * (0.2 + sd * 1.2) * K, hd[1] - 2 * K], dk = sd ? 0.88 : 1, P1 = (dx, up) => [b0[0] - f * dx * K, b0[1] - up * K], main = [P1(0, 0), P1(1.6, 4), P1(4.6, 7.4), P1(6.4, 11.6), P1(5.6, 15.6)];
    line(main, EDGE, 1.7 * K); line(main, css(C2.map(v => v * dk)), 1.1 * K);
    const tips = [main[4]]; for (const [j, dx, up] of [[1, -3.4, 4.2], [2, -3.2, 5], [3, -3.4, 4.6], [3, 2.6, 3.6]]) { const p0 = main[j], p1 = [p0[0] - f * dx * K, p0[1] - up * K]; line([p0, p1], EDGE, 1.4 * K); line([p0, p1], css(C2.map(v => v * dk)), 0.9 * K); tips.push(p1); }
    for (const p of tips) { ell(p[0], p[1], 0.8 * K, 0.8 * K); fs('#ffffff'); if (!sd) glow16(p, 4 * K, '255,244,190', 0.6 + 0.3 * Math.sin(t * 5 + p[0])); } }
  for (let k = 0; k < 9; k++) { const u = (t * 0.33 + hash(k, 1692 + i)) % 1, a = hash(k, 1693 + i) * 6.28, r = (6 + 14 * hash(k, 1694)) * K, p = Q(Math.cos(a) * r / K, 2 + u * 26); ell(p[0], p[1] + Math.sin(a) * r * 0.2, 0.9 * K * (1 - u * 0.5), 0.9 * K * (1 - u * 0.5)); fs(`rgba(${heal > 0.02 && k % 2 ? '170,255,180' : '255,246,190'},${0.95 * (1 - u)})`); }
  return true;
}
function tamer16(x, y, t, i, e) {                                                        // a beast tamer: a green hood, an open hand; hero 1 = a mantle of white fur (the founder), hero 4 = a grey cloak and a staff of runes
  const K = e.k || 1.12, f = face16(e), hero = e.hero || 0, hand = clamp(e.hand || 0), kn = e.kneel ? 1 : 0, bob = e.moving ? Math.abs(Math.sin(t * 7 + i)) : 0.15 * Math.sin(t * 2 + i), Q = F16(x, y, K, f, e.z || 0);
  const cl = hero === 1 ? [0.18, 0.44, 0.30] : hero === 2 ? [0.32, 0.23, 0.16] : hero === 4 ? [0.46, 0.47, 0.52] : [[0.26, 0.48, 0.28], [0.36, 0.44, 0.22], [0.22, 0.42, 0.38]][i % 3];
  ell(x + 1, y + 1 - (e.sz ?? e.z ?? 0) * 0.7, 4 * K, 2.4 * K); fs('rgba(0,0,0,0.35)');
  const top = kn ? 5 : 7.4, b0 = Q(0, 0), sh = Q(0, top + bob), hd = Q(0.5, top + 2.9 + bob);
  poly([[b0[0] - 3.7 * K, b0[1]], [b0[0] + 3.7 * K, b0[1]], [sh[0] + 2.3 * K, sh[1]], [sh[0] - 2.3 * K, sh[1]]]); fs(css(cl), css(cl.map(v => v * 0.42)), 0.7 * K);
  line([[lerp(b0[0], sh[0], 0.45) - 2.9 * K, lerp(b0[1], sh[1], 0.45)], [lerp(b0[0], sh[0], 0.45) + 2.9 * K, lerp(b0[1], sh[1], 0.45)]], '#5a3c1c', 0.9 * K);
  if (hero === 1) { ell(sh[0], sh[1] + 0.9 * K, 3.9 * K, 2 * K); fs('#f4f6fa', 'rgba(90,110,140,0.8)', 0.5 * K); for (let k = -2; k <= 2; k++) line([[sh[0] + k * 1.4 * K, sh[1] + 1.8 * K], [sh[0] + k * 1.6 * K, sh[1] + 3.2 * K]], '#f4f6fa', 0.8 * K); }
  if (hero === 2) { poly([[sh[0] - f * 1.2 * K, sh[1]], [sh[0] - f * 5.4 * K, sh[1] + 6.4 * K + Math.sin(t * 8) * 0.8 * K], [sh[0] - f * 1.6 * K, sh[1] + 6.6 * K]]); fs('#d62220', '#6a100e', 0.5 * K); }
  if (hero === 4) { for (const sd of [-1, 1]) { ell(sh[0] + sd * 2.6 * K, sh[1] + 0.5 * K, 1.9 * K, 1.4 * K); fs('#8d9098', '#3c3e46', 0.5 * K); } const s0 = Q(-3.6, 0), s1 = Q(-4.2, 15.5 + bob), fl = 0.75 + 0.25 * Math.sin(t * 4); line([s0, s1], '#4a3218', 1.2 * K); rock16(s1[0], s1[1] - 1.4 * K, 1.9 * K, 1.9 * K, 77, [0.6, 0.62, 0.66], 0.5 * K); ell(s1[0], s1[1] - 1.4 * K, 0.8 * K, 0.8 * K); fs(`rgba(110,255,225,${fl})`); glow16([s1[0], s1[1] - 1.4 * K], 7 * K, '90,255,220', 0.5 * fl); addLightP([s1[0], s1[1] - 1.4 * K], 22, [0.5, 1, 0.9], 0.7); }
  ell(hd[0], hd[1], 2.3 * K, 2.4 * K); fs(css([0.93, 0.78, 0.64]), 'rgba(60,36,20,0.9)', 0.5 * K);
  if (hero === 2) { ctx.beginPath(); ctx.ellipse(hd[0], hd[1] - 0.4 * K, 2.6 * K, 2.5 * K, 0, PI, 2 * PI); ctx.closePath(); fs('#f7c738', 'rgba(40,30,10,0.8)', 0.5 * K); line([[hd[0], hd[1] - 2.8 * K], [hd[0] - f * 3.2 * K, hd[1] - 4.8 * K]], '#d62220', 1.5 * K); }
  else { ctx.beginPath(); ctx.ellipse(hd[0] - f * 0.3 * K, hd[1] - 0.3 * K, 2.7 * K, 2.7 * K, 0, PI, 2 * PI); ctx.closePath(); fs(css(cl.map(v => v * 0.86)), css(cl.map(v => v * 0.4)), 0.4 * K);
    poly([[hd[0] - f * 1.6 * K, hd[1] - 0.8 * K], [hd[0] - f * 4.2 * K, hd[1] + 1.9 * K], [hd[0] - f * 1.5 * K, hd[1] + 2.2 * K]]); fs(css(cl.map(v => v * 0.86))); }
  ell(hd[0] + f * 1.1 * K, hd[1] + 0.1 * K, 0.4 * K, 0.45 * K); fs('#2a1c12');
  const a0 = [sh[0] + f * 1.9 * K, sh[1] + 1.2 * K], a1 = [sh[0] + f * (3 + 4.4 * hand) * K, sh[1] + (4 - 3.4 * hand) * K]; line([a0, a1], css(cl.map(v => v * 0.8)), 1.5 * K); ell(a1[0], a1[1], 0.95 * K, 0.85 * K); fs(css([0.93, 0.78, 0.64]));
  if (hand > 0.3) { glow16(a1, 6.5 * K, '120,230,255', 0.45 * hand); addLightP(a1, 18, [0.5, 0.9, 1], 0.5 * hand); }
  return true;
}
function unit16(kind, x, y, t, i, extra) {
  extra = extra || {}; i = Math.abs(Math.round(i));
  if (kind === 'wolf') return wolf16(x, y, t, i, extra);
  if (kind === 'griffin') return griffin16(x, y, t, i, extra);
  if (kind === 'golem') return golem16(x, y, t, i, extra);
  if (kind === 'stag') return stag16(x, y, t, i, extra);
  if (kind === 'tamer') return tamer16(x, y, t, i, extra);
  return false;
}
