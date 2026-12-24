
// =================================================================== Day 7 additions (4 Nov 2026)
// The expedition to the east (200 people, carts, a rider, a mage, guards), the east road, a river, hills, the chasm and its rope bridge,
// the mountain and the dwarf city carved in its cliff: giant statues, glowing forges, iron doors that open, crossbowmen, the dwarf king.
let D7 = null, MTEX = null;
const ROCK = [0.40, 0.36, 0.32], IRON = [0.22, 0.23, 0.26];
function day7Data() {
  if (!D7) return;
  const d6 = C3.day6_count || C3.houses3.length;
  for (const h of H3) if (h.n - 5000 >= d6) { h.day = 7; h.k7 = h.n - 5000 - d6; }
}
function mountainTexture() {
  if (MTEX) return MTEX;
  const N = 512, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d'), im = g.createImageData(N, N);
  const vn = (x, y, s) => { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, h = (a, b) => hash(a * 157.3 + b * 311.7 + s * 71.1, s);
    const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf); return lerp(lerp(h(xi, yi), h(xi + 1, yi), u), lerp(h(xi, yi + 1), h(xi + 1, yi + 1), u), v); };
  const Hf = new Float32Array(N * N);
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const dx = (i - N / 2) / (N / 2), dy = (j - N / 2) / (N / 2), r = Math.min(1, Math.hypot(dx, dy)), dome = Math.pow(Math.max(0, 1 - r), 0.8);
    let n = 0, a = 1, f = 4; for (let o = 0; o < 6; o++) { n += a * (1 - Math.abs(vn(i / N * f + 7.1, j / N * f + 2.7, o) * 2 - 1)) ** 2; a *= 0.5; f *= 2.07; }
    Hf[j * N + i] = dome * 0.85 + 0.35 * (n / 1.97) * dome;
  }
  const L = [-0.55, -0.62, 0.56], k = N / 2.5;
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const q = j * N + i, hx = (Hf[j * N + Math.min(N - 1, i + 1)] - Hf[j * N + Math.max(0, i - 1)]) * k, hy = (Hf[Math.min(N - 1, j + 1) * N + i] - Hf[Math.max(0, j - 1) * N + i]) * k;
    const nl = Math.hypot(hx, hy, 1), dif = clamp((-hx * L[0] - hy * L[1] + L[2]) / nl), h = Hf[q];
    let c = mix([0.26, 0.32, 0.20], [0.50, 0.47, 0.45], clamp((h - 0.08) * 3));
    c = mix(c, [0.92, 0.94, 0.97], clamp((h - 0.62) * 5));                                          // snow on the peaks
    c = c.map(v => v * (0.35 + 0.75 * dif)); const p = 4 * q;
    im.data[p] = Math.min(255, c[0] * 255); im.data[p + 1] = Math.min(255, c[1] * 255); im.data[p + 2] = Math.min(255, c[2] * 255); im.data[p + 3] = 255;
  }
  g.putImageData(im, 0, 0); MTEX = cv; return cv;
}
function dome7(x0, y0, r, hh, tex, alpha = 1) {
  hh = Math.min(hh, A * 0.38); const N = 26, sl = []; for (let i = 0; i <= N; i++) { const h = hh * i / N, rh = r * Math.sqrt(Math.max(0, 1 - (h / hh) ** 2)), p = P(x0, y0, h), s = S(h); sl.push([p[0], p[1], rh * s]); }
  ell(x0 + 18, y0 + 22, r * 1.04, r); fs('rgba(0,0,0,0.35)');
  const sil = () => { ctx.beginPath(); for (const [x, y, rr] of sl) if (rr > 0.5) { ctx.moveTo(x + rr, y); ctx.ellipse(x, y, rr, rr, 0, 0, 2 * PI); } };
  let a = 1e9, b = -1e9, c = 1e9, d = -1e9; for (const [x, y, rr] of sl) { a = Math.min(a, x - rr); b = Math.max(b, x + rr); c = Math.min(c, y - rr); d = Math.max(d, y + rr); }
  ctx.save(); ctx.globalAlpha = alpha; sil(); ctx.clip(); ctx.filter = 'blur(0.6px)'; ctx.drawImage(tex, a, c, b - a, d - c); ctx.filter = 'none';
  const rg = ctx.createLinearGradient(a, c, b, d); rg.addColorStop(0, 'rgba(0,0,0,0)'); rg.addColorStop(1, 'rgba(0,0,0,0.3)'); ctx.fillStyle = rg; ctx.fillRect(a, c, b - a, d - c); ctx.restore();
}

// ---------------------------------------------------------------- ground of the east: road, river, hills, chasm, ledge, the rope bridge
function drawGround7(t, box) {
  if (!D7) return;
  if (D7.road.some(([x, y]) => inBox(x, y, box, 600))) road(D7.road.slice(0, -1), 14, 10);
  if (D7.stream.some(([x, y]) => inBox(x, y, box, 300))) { stream(D7.stream, 26); const c = D7.ford; ctx.save(); ctx.translate(c[0], c[1]); rrect(-34, -9, 68, 18, 2); fs(css([0.46, 0.31, 0.17]), css([0.18, 0.11, 0.05]), 1); for (let k = -30; k <= 30; k += 6) line([[k, -9], [k, 9]], 'rgba(60,38,18,0.7)', 0.7); ctx.restore(); }
  const C = D7.chasm;
  if (inBox((C.x0 + C.x1) / 2, C.y0, box, (C.x1 - C.x0) / 2 + 200)) {
    const pts = []; for (let x = C.x0; x <= C.x1; x += 40) pts.push([x, C.y0 + 10 * Math.sin(x / 70) + 6 * Math.sin(x / 23)]);
    const bot = []; for (let x = C.x1; x >= C.x0; x -= 40) bot.push([x, C.y1 + 12 * Math.sin(x / 61 + 1) + 5 * Math.sin(x / 19)]);
    ctx.save(); poly([...pts, ...bot]); ctx.clip();
    const g = ctx.createLinearGradient(0, C.y0, 0, C.y1); g.addColorStop(0, '#06070a'); g.addColorStop(1, '#14120f'); ctx.fillStyle = g; ctx.fillRect(C.x0 - 10, C.y0 - 30, C.x1 - C.x0 + 20, C.y1 - C.y0 + 60);
    // the far (north) wall, seen going down; layers of rock fading into the dark
    for (let k = 0; k < 7; k++) { const d = (k + 1) / 7 * C.depth, a = 0.75 * (1 - k / 7);
      ctx.beginPath(); pts.forEach(([x, y], i) => { const p = P(x, y, -d * 0.18); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); for (let i = pts.length - 1; i >= 0; i--) { const p = P(pts[i][0], pts[i][1], -d * 0.18 + 6); ctx.lineTo(p[0], p[1]); }
      ctx.fillStyle = `rgba(${Math.round(80 * a)},${Math.round(72 * a)},${Math.round(64 * a)},1)`; ctx.fill(); }
    for (let k = 0; k < 18; k++) { const age = (t * 0.05 + hash(k, 7)) % 1, x = lerp(C.x0, C.x1, hash(k, 8)), y = lerp(C.y0, C.y1, 0.3 + 0.5 * hash(k, 9)), rr = 60 + 60 * hash(k, 10);
      const gg = ctx.createRadialGradient(x + age * 60, y, 0, x + age * 60, y, rr); gg.addColorStop(0, `rgba(170,180,200,${0.10 * Math.sin(PI * age)})`); gg.addColorStop(1, 'rgba(170,180,200,0)'); ctx.fillStyle = gg; ctx.fillRect(x - rr + age * 60, y - rr, 2 * rr, 2 * rr); }
    ctx.restore();
    line(pts, css(ROCK.map(v => v * 0.8)), 4); line(bot, css(ROCK.map(v => v * 0.9)), 5);
    // the ledge in front of the city: paved stone
    const Lg = D7.ledge; poly([[Lg.x0, Lg.y0], [Lg.x1, Lg.y0], ...pts.filter(([x]) => x >= Lg.x0 && x <= Lg.x1).reverse()]); fs(css([0.34, 0.32, 0.30]), 'rgba(30,26,22,0.6)', 1);
    if (sc > 0.8) for (let x = Lg.x0 + 20; x < Lg.x1; x += 20) line([[x, Lg.y0], [x + 4, Lg.y1 - 6]], 'rgba(40,36,32,0.25)', 0.6);
    drawBridge7(t);
  }
}
function drawBridge7(t) {
  const B = D7.bridge, sw = sv('sway', 0.4) * Math.sin(t * 1.7), w = B.w / 2, n = 22;
  const deck = []; for (let i = 0; i <= n; i++) { const u = i / n, y = lerp(B.y0, B.y1, u), sag = Math.sin(PI * u); deck.push([B.x + sw * 6 * sag, y, -10 * sag]); }
  for (const sd of [-1, 1]) { const p = P(B.x + sd * (w + 3), B.y0, 0); line([P(B.x + sd * (w + 3), B.y0, 0), P(B.x + sd * (w + 3), B.y0, 16)], css([0.36, 0.24, 0.12]), 2.4); line([P(B.x + sd * (w + 3), B.y1, 0), P(B.x + sd * (w + 3), B.y1, 16)], css([0.36, 0.24, 0.12]), 2.4); }
  for (let i = 0; i < n; i++) { const [x, y, h] = deck[i], [x2, y2, h2] = deck[i + 1];
    poly([P(x - w, y, h), P(x + w, y, h), P(x2 + w, y2 + 1.2, h2), P(x2 - w, y2 + 1.2, h2)]); fs(css([0.52, 0.36, 0.20].map(v => v * (0.85 + 0.15 * hash(i, 3)))), 'rgba(40,24,10,0.9)', 0.6); }
  for (const sd of [-1, 1]) { line(deck.map(([x, y, h]) => P(x + sd * (w + 2), y, h + 12 - 4 * Math.sin(PI * (y - B.y0) / (B.y1 - B.y0)))), css([0.70, 0.58, 0.40]), 1.2);
    for (let i = 0; i <= n; i += 2) { const [x, y, h] = deck[i]; line([P(x + sd * (w + 2), y, h), P(x + sd * (w + 2), y, h + 12 - 4 * Math.sin(PI * i / n))], css([0.65, 0.52, 0.34]), 0.6); } }
}

// ---------------------------------------------------------------- the mountain and the carved cliff of the dwarf city
// a mountain peak: low-poly facets in three rings (rock, rock with snow streaks, snow cap), lit from the upper left. Heights use an orthographic
// lift (no perspective blow-up when the camera is close), so a peak keeps its shape at every zoom.
const LIFT = (x, y, h) => [x, y - h * KT / COS];
const PEAKS = {};
function peakMesh(k, x, y, r, h) {
  if (PEAKS[k]) return PEAKS[k];
  const N = 14, rings = [[0, 1.0, 0.16], [0.28, 0.74, 0.2], [0.55, 0.47, 0.24], [0.78, 0.22, 0.28]], V = [];
  const ax = x + (hash(k, 91) - 0.5) * r * 0.25, ay = y + (hash(k, 92) - 0.5) * r * 0.2;
  rings.forEach(([hz, rr, jit], ri) => { const row = []; for (let n = 0; n < N; n++) { const a = (n + (ri % 2) * 0.5) / N * 2 * PI + (hash(k * 31 + n, ri) - 0.5) * 0.35,
    q = rr * r * (1 - jit + 2 * jit * hash(k * 17 + n, ri + 5)), cx = lerp(x, ax, hz), cy = lerp(y, ay, hz);
    row.push([cx + Math.cos(a) * q, cy + Math.sin(a) * q * 0.9, h * hz * (0.9 + 0.2 * hash(k * 7 + n, ri + 9))]); } V.push(row); });
  const apex = [ax, ay, h], F = [];
  const RN = rings.length;
  for (let ri = 0; ri < RN; ri++) for (let n = 0; n < N; n++) {
    const a = V[ri][n], b = V[ri][(n + 1) % N];
    if (ri < RN - 1) { const c = V[ri + 1][n], d = V[ri + 1][(n + 1) % N]; F.push([[a, b, d], ri]); F.push([[a, d, c], ri]); }
    else F.push([[a, b, apex], ri]);
  }
  const L = [-0.55, -0.62, 0.56], ln = Math.hypot(...L);
  for (const f of F) { const [p, q, w] = f[0], u = [q[0] - p[0], q[1] - p[1], q[2] - p[2]], v = [w[0] - p[0], w[1] - p[1], w[2] - p[2]];
    let n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; if (n[2] < 0) n = n.map(z => -z); const nl = Math.hypot(...n);
    f.push(clamp((n[0] * L[0] + n[1] * L[1] + n[2] * L[2]) / (nl * ln)), (p[1] + q[1] + w[1]) / 3 + (p[2] + q[2] + w[2]) / 3 * 0.01, (p[2] + q[2] + w[2]) / 3 / h); }
  F.sort((a, b) => a[3] - b[3]);
  return (PEAKS[k] = F);
}
function drawPeak7(o, t) {
  const [x, y, r, h] = o.p, F = peakMesh(o.k, x, y, r, h);
  ell(x + r * 0.25, y + r * 0.12, r * 1.05, r * 0.8); fs('rgba(0,0,0,0.28)');
  const far = clamp((-y - 600) / 900) * 0.25;
  for (const [tri, ri, lit, , hz] of F) {
    const snow = ri === 3 || (ri === 2 && hash(Math.round(tri[0][0] * 7 + tri[1][1]), 3) < 0.55);
    let c = snow ? [0.94, 0.95, 0.99] : ri === 0 ? [0.30, 0.34, 0.25] : mix([0.40, 0.38, 0.36], [0.55, 0.52, 0.52], hash(Math.round(tri[0][0]), 8));
    const warm = ST.nightTint ? 0.5 : 0.15, sh = lit < 0.35;
    c = c.map((v, j) => v * (0.30 + 0.85 * lit) * (lit > 0.5 ? [1, 0.92, 0.82][j] * warm + (1 - warm) : 1) + (sh ? [0, 0.02, 0.07][j] : 0)); c = mix(c, [0.62, 0.68, 0.80], far);
    poly(tri.map(([a, b, z]) => LIFT(a, b, z))); fs(css(c), `rgba(25,25,32,${snow ? 0.18 : 0.35})`, 0.6);
  }
  for (const [vx, vy] of D7.vents) { if (Math.hypot(vx - x, vy - y) > r * 0.8 || Math.hypot(vx - x, vy - y) > Math.min(...D7.peaks.map(q => Math.hypot(vx - q[0], vy - q[1]))) + 1) continue;
    const hh = h * Math.max(0, 1 - Math.hypot(vx - x, vy - y) / r) * 0.8, p = LIFT(vx, vy, hh);
    ell(p[0], p[1], 7, 4.5); fs('rgba(255,140,40,0.95)'); addLight(vx, vy - hh * 0.7, 0, 60, [1, 0.5, 0.15], 0.9);
    for (let k = 0; k < 9; k++) { const age = (t * 0.22 + k / 9 + hash(vx, 1)) % 1, q = LIFT(vx + age * 60, vy - age * 30, hh + age * 150), rr = 7 + age * 34;
      const g = ctx.createRadialGradient(q[0], q[1], 0, q[0], q[1], rr); g.addColorStop(0, `rgba(90,85,80,${0.45 * (1 - age)})`); g.addColorStop(1, 'rgba(90,85,80,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(q[0], q[1], rr, 0, 2 * PI); ctx.fill(); }
  }
}
function dwarfStatue(x, y, H, glow) {
  const Q = (dx, z) => P(x + dx, y, z), w = 26;
  poly([Q(-w, 0), Q(w, 0), Q(w * 0.8, H * 0.62), Q(-w * 0.8, H * 0.62)]); fs(css(ROCK.map(v => v * 1.15)), 'rgba(30,26,22,0.9)', 1);           // body
  poly([Q(-w * 0.55, H * 0.62), Q(w * 0.55, H * 0.62), Q(w * 0.3, H * 0.36), Q(0, H * 0.3), Q(-w * 0.3, H * 0.36)]); fs(css(ROCK.map(v => v * 1.3)), 'rgba(30,26,22,0.9)', 0.8);   // the beard
  for (let k = -2; k <= 2; k++) line([Q(k * 4, H * 0.6), Q(k * 2.6, H * 0.38)], 'rgba(30,26,22,0.5)', 0.8);
  const hd = Q(0, H * 0.74); ell(hd[0], hd[1], w * 0.42, w * 0.38); fs(css(ROCK.map(v => v * 1.2)), 'rgba(30,26,22,0.9)', 1);
  poly([Q(-w * 0.5, H * 0.8), Q(w * 0.5, H * 0.8), Q(w * 0.35, H * 0.92), Q(-w * 0.35, H * 0.92)]); fs(css(ROCK.map(v => v * 1.0)), 'rgba(30,26,22,0.9)', 0.8);   // helmet
  for (const sd of [-1, 1]) { const e = Q(sd * 4.5, H * 0.75); ell(e[0], e[1], 1.6, 1.2); fs(glow > 0.05 ? `rgba(255,150,50,${glow})` : 'rgba(20,18,16,1)'); if (glow > 0.05) addLight(x + sd * 4.5, y, H * 0.75, 18, [1, 0.55, 0.2], glow); }
  line([Q(w * 0.9, 4), Q(w * 0.9, H * 0.55)], css(ROCK.map(v => v * 0.85)), 4); const hm = Q(w * 0.9, H * 0.58); rrect(hm[0] - 9, hm[1] - 7, 18, 12, 2); fs(css(ROCK.map(v => v * 0.95)), 'rgba(30,26,22,0.9)', 1);
}
function drawCliff7(t, sun) {
  const KS = 0.56, C = D7.cliff, Dr = D7.doors, H = C.h, op = sv('doors', 0), fire = 0.8 + 0.2 * Math.sin(t * 7) * Math.sin(t * 3.1), glow = Math.max(op, sv('runes', 0));
  const Q = (x, z) => P(x, C.y, z * KS);
  // the rock face, with strata
  const top = []; for (let x = C.x0; x <= C.x1; x += 20) top.push(Q(x, H + 18 * Math.sin(x / 47) + 10 * Math.sin(x / 17)));
  poly([Q(C.x0, 0), Q(C.x1, 0), ...top.slice().reverse()]); fs(css(ROCK), 'rgba(24,20,16,0.95)', 1.2);
  for (let k = 1; k < 9; k++) { const z = H * k / 9; line([Q(C.x0, z + 4 * Math.sin(k)), Q(C.x1, z - 3 * Math.cos(k))], 'rgba(30,26,22,0.35)', 0.8); }
  // the carved façade: a big frame, columns, windows with forge light
  poly([Q(Dr.x - 190, 0), Q(Dr.x + 190, 0), Q(Dr.x + 190, 150), Q(Dr.x - 190, 150)]); fs(css(ROCK.map(v => v * 1.18)), 'rgba(30,26,22,0.9)', 1.2);
  for (let k = -4; k <= 4; k++) { if (Math.abs(k) < 2) continue; const x = Dr.x + k * 40; poly([Q(x - 7, 0), Q(x + 7, 0), Q(x + 7, 150), Q(x - 7, 150)]); fs(css(ROCK.map(v => v * 1.32)), 'rgba(30,26,22,0.6)', 0.6); }
  for (const z of [104, 128]) for (let k = -4; k <= 4; k++) { if (Math.abs(k) < 2 && z === 104) continue; const x = Dr.x + k * 40 + 20; if (x > Dr.x + 186) continue;
    const f = fire * (0.7 + 0.3 * hash(k, z)); poly([Q(x - 6, z), Q(x + 6, z), Q(x + 6, z + 12), Q(x, z + 16), Q(x - 6, z + 12)]); fs(`rgba(255,${Math.round(120 + 60 * f)},40,${0.95})`, 'rgba(30,20,10,0.9)', 0.6); addLight(x, C.y + 2, (z + 6) * KS, 18 * f, [1, 0.5, 0.15], 0.5); }
  // the frieze: a dragon carved across the top of the façade (glows when the runes wake)
  const dr = []; for (let k = 0; k <= 40; k++) { const u = k / 40, x = Dr.x - 170 + 340 * u, z = 162 + 6 * Math.sin(u * 12) * (1 - u) + (u > 0.85 ? (u - 0.85) * 60 : 0); dr.push(Q(x, z)); }
  line(dr, glow > 0.05 ? `rgba(255,170,60,${0.4 + 0.6 * glow})` : 'rgba(30,26,22,0.8)', 2.2);
  for (const [ux, s] of [[0.35, 1], [0.55, -1]]) { const b = Q(Dr.x - 170 + 340 * ux, 164), w1 = Q(Dr.x - 170 + 340 * ux + 30 * s, 192), w2 = Q(Dr.x - 170 + 340 * ux + 60 * s, 176); line([b, w1, w2], glow > 0.05 ? `rgba(255,170,60,${0.4 + 0.6 * glow})` : 'rgba(30,26,22,0.8)', 1.8); }
  const hdp = Q(Dr.x + 175, 174); ell(hdp[0], hdp[1], 7, 5); fs(glow > 0.05 ? `rgba(255,170,60,${0.5 + 0.5 * glow})` : 'rgba(30,26,22,0.9)');
  if (glow > 0.05) addLight(Dr.x, C.y, 92, 80 * glow, [1, 0.55, 0.2], 0.4 * glow);
  // the gate: pointed arch frame, runes, two iron leaves (open: the leaves fold away, the hall burns inside)
  const arch = (s, z0, z1) => { const pts = [Q(Dr.x - s, 0), Q(Dr.x - s, z0)]; for (let k = 1; k < 10; k++) { const a = k / 10 * PI; pts.push(Q(Dr.x - s * Math.cos(a), z0 + (z1 - z0) * Math.sin(a))); } pts.push(Q(Dr.x + s, z0), Q(Dr.x + s, 0)); return pts; };
  poly(arch(Dr.w / 2 + 12, Dr.h * 0.7, Dr.h + 14)); fs(css(ROCK.map(v => v * 0.9)), 'rgba(24,20,16,0.95)', 1.4);
  poly(arch(Dr.w / 2, Dr.h * 0.7, Dr.h)); fs(op > 0.02 ? `rgba(${Math.round(150 + 80 * op)},${Math.round(60 + 50 * fire * op)},25,1)` : css([0.08, 0.07, 0.07]));
  if (op > 0.02) {
    addLight(Dr.x, C.y + 6, 16, 110 * op, [1, 0.55, 0.2], 0.7); addLight(Dr.x, C.y + 50, 2, 90 * op, [1, 0.6, 0.25], 0.45 * op);
    for (let k = 0; k < 4; k++) { const z = 10 + k * 18, w = Dr.w * 0.36 * (1 - k * 0.15); poly([Q(Dr.x - w, z), Q(Dr.x + w, z), Q(Dr.x + w * 0.9, z + 6), Q(Dr.x - w * 0.9, z + 6)]); fs(`rgba(150,60,20,${0.35 * op})`); }   // the hall's arches inside
    const sp = 40; for (let k = 0; k < sp; k++) { const age = (t * 1.2 + hash(k, 3)) % 1, x = Dr.x + (hash(k, 4) - 0.5) * Dr.w * 0.8, q = P(x, C.y + 4 + age * 30, 6 + age * 70); ell(q[0], q[1], 0.9); fs(`rgba(255,200,90,${(1 - age) * op})`); }
  }
  const ow = Dr.w / 2 * (1 - ease(op));                                                              // iron leaves slide into the rock
  for (const sd of [-1, 1]) { if (ow < 0.5) break;
    const xa = Dr.x + sd * (Dr.w / 2 - ow) * 0 + (sd < 0 ? -Dr.w / 2 : Dr.w / 2 - ow * 1), x0 = sd < 0 ? Dr.x - Dr.w / 2 : Dr.x + Dr.w / 2 - ow, x1 = x0 + ow;
    poly([Q(x0, 0), Q(x1, 0), Q(x1, Dr.h * 0.7 + (sd < 0 ? (x1 - Dr.x + Dr.w / 2) / Dr.w * 30 : 30 - (x0 - Dr.x - Dr.w / 2 + ow) / Dr.w * 30) * 0), Q(x0, Dr.h * 0.7)]); fs(css(IRON), 'rgba(10,10,12,1)', 1);
    for (const z of [12, 32, 52]) line([Q(x0, z), Q(x1, z)], css([0.36, 0.36, 0.40]), 2);
    for (let k = 0; k < 4; k++) for (const z of [12, 32, 52]) { const p = Q(lerp(x0, x1, (k + 0.5) / 4), z); ell(p[0], p[1], 1.2); fs(css([0.55, 0.55, 0.58])); }
  }
  for (let k = 0; k < 9; k++) { const a = (k + 0.5) / 9 * PI, p = Q(Dr.x - (Dr.w / 2 + 6) * Math.cos(a), Dr.h * 0.7 + (Dr.h + 7 - Dr.h * 0.7) * Math.sin(a));        // runes on the arch
    ell(p[0], p[1], 1.6, 1.6); fs(glow > 0.05 ? `rgba(255,180,80,${0.5 + 0.5 * glow})` : 'rgba(60,54,48,1)'); }
  for (const [sx, sy, sh] of D7.statues) dwarfStatue(sx, sy + 2, sh * KS, Math.max(op, sv('runes', 0)));
  // braziers at the foot of the façade
  for (const dx of [-120, 120]) { const b = P(Dr.x + dx, C.y + 14, 0), tp = P(Dr.x + dx, C.y + 14, 14); line([b, tp], css([0.25, 0.25, 0.28]), 2.2); const f = 1 + 0.2 * Math.sin(t * 13 + dx);
    ell(tp[0], tp[1] - 3 * f, 4 * f, 6 * f); fs('rgba(255,150,50,0.95)'); addLight(Dr.x + dx, C.y + 14, 16, 60, [1, 0.55, 0.2], 0.9); }
}
// ---------------------------------------------------------------- units: rider, dwarf (with crossbow on the walls), the king, our banner
function unit7(kind, x, y, t, i, extra) {
  const h0 = extra.z || 0;
  if (kind === 'rider') {
    // the horse faces its direction of travel: extra.rot (radians, 0 = east) when given, else dir (+1 east, -1 west)
    const bob = Math.abs(Math.sin(t * 8 + i)) * 1.4, ro = extra.rot ?? ((extra.dir ?? 1) < 0 ? PI : 0), ca = Math.cos(ro), sa = Math.sin(ro);
    const W = (dx, dy, h) => P(x + dx * ca - dy * sa, y + dx * sa + dy * ca, h);
    const sAng = Math.atan2(sa * COS, ca), lenK = Math.hypot(ca, sa * COS);                   // screen angle and foreshortening of the body
    ell(x + 2, y + 3, 4.5 + 6.5 * Math.abs(ca), 4.5 + 5 * Math.abs(sa)); fs('rgba(0,0,0,0.35)');
    for (const [lx, ly, ph] of [[-6, -1.8, 0], [-3, 1.8, 1.6], [5, -1.8, 0.8], [8, 1.8, 2.4]]) { const sw = Math.sin(t * 8 + ph) * 2; line([W(lx, ly, 6 + bob), W(lx + sw, ly, 0)], css([0.30, 0.18, 0.09]), 1.6); }
    const b = W(0, 0, 9 + bob); ell(b[0], b[1], Math.max(4.6, 10 * lenK), 4.6, sAng); fs(css([0.48, 0.30, 0.15]), css([0.18, 0.10, 0.05]), 0.7);
    line([W(-9, 0, 11 + bob), W(-13, 0, 6 + bob)], css([0.15, 0.10, 0.06]), 1.6);                                                                         // tail
    const front = sa > 0.3;                                                               // coming towards the camera: the head is drawn after the rider
    const head = () => { const nk = W(9, 0, 13 + bob), hd = W(13, 0, 15 + bob); line([W(7, 0, 10 + bob), nk], css([0.46, 0.28, 0.14]), 3.4); ell(hd[0], hd[1], Math.max(2.2, 3.2 * lenK), 2.2, sAng); fs(css([0.44, 0.27, 0.13]), css([0.18, 0.10, 0.05]), 0.6); };
    if (!front) head();
    const rb = W(-1, 0, 13 + bob), rt = W(-1, 0, 20 + bob); line([rb, rt], css([0.25, 0.42, 0.30]), 4.2);
    poly([W(-4, -2, 19 + bob), W(2, 0, 19 + bob), W(-4, 2, 19 + bob), W(-9, 0, 12 + bob)]); fs(css([0.55, 0.12, 0.16]));                                     // a red cape behind
    const rh = W(-1, 0, 23 + bob); ell(rh[0], rh[1], 2.3); fs(css([0.9, 0.7, 0.54]), css([0.3, 0.18, 0.1]), 0.5); ell(rh[0], rh[1] - 1, 2.4, 1.6); fs(css([0.30, 0.20, 0.12]));
    if (front) head();
    return true;
  }
  if (kind === 'dwarf' || kind === 'king' || kind === 'xbow') {
    const k = kind === 'king' ? 1.8 : 1.15, bob = extra.moving ? Math.abs(Math.sin(t * 7 + i)) * 1 : 0, beard = kind === 'king' ? [0.92, 0.92, 0.88] : [[0.55, 0.30, 0.12], [0.75, 0.45, 0.15], [0.35, 0.22, 0.12], [0.62, 0.58, 0.52]][Math.floor(hash(i, 5) * 4)];
    if (h0 < 1) { ell(x + 1.5, y + 1.5, 4.6 * k, 3 * k); fs('rgba(0,0,0,0.35)'); }
    const b = P(x, y, h0 + 2 * k + bob), tp = P(x, y, h0 + 7.5 * k + bob);
    ell((b[0] + tp[0]) / 2, (b[1] + tp[1]) / 2, 4.2 * k, 4.4 * k); fs(css(kind === 'king' ? [0.55, 0.10, 0.12] : IRON.map(v => v * 1.6)), css([0.1, 0.1, 0.12]), 0.6);
    const hp = P(x, y, h0 + 10.5 * k + bob); ell(hp[0], hp[1], 2.5 * k, 2.4 * k); fs(css([0.88, 0.68, 0.52]), css([0.3, 0.18, 0.1]), 0.5);
    poly([[hp[0] - 2.4 * k, hp[1] + 0.6 * k], [hp[0] + 2.4 * k, hp[1] + 0.6 * k], [hp[0] + 1 * k, hp[1] + 5.5 * k], [hp[0], hp[1] + 6.5 * k], [hp[0] - 1 * k, hp[1] + 5.5 * k]]); fs(css(beard));
    if (kind === 'king') { for (let j = -2; j <= 2; j++) { poly([[hp[0] + j * 1.2 * k - 0.7 * k, hp[1] - 1.8 * k], [hp[0] + j * 1.2 * k + 0.7 * k, hp[1] - 1.8 * k], [hp[0] + j * 1.2 * k, hp[1] - 4.4 * k]]); fs(css([0.98, 0.80, 0.25])); }
      rrect(hp[0] - 3 * k, hp[1] - 2.4 * k, 6 * k, 1.4 * k, 0.4); fs(css([0.95, 0.75, 0.20])); addLight(x, y, h0 + 12 * k, 14, [1, 0.85, 0.4], 0.5);
      line([P(x + 5 * k, y, h0), P(x + 5 * k, y, h0 + 15 * k)], css([0.55, 0.45, 0.30]), 1.4); }
    else { ell(hp[0], hp[1] - 1.6 * k, 2.8 * k, 1.8 * k); fs(css([0.50, 0.50, 0.55]), css([0.2, 0.2, 0.22]), 0.5); }
    if (kind === 'xbow') { const aim = extra.aim ?? 1, a0 = P(x - 4, y + 2 * aim, h0 + 7 * k), a1 = P(x + 4, y + 2 * aim, h0 + 7 * k); line([a0, a1], css([0.4, 0.28, 0.14]), 1.4); line([P(x, y, h0 + 7 * k), P(x, y + 7 * aim, h0 + 6 * k)], css([0.35, 0.24, 0.12]), 1.4);
      const tip = P(x, y + 8 * aim, h0 + 6 * k); ell(tip[0], tip[1], 0.8); fs(css([0.8, 0.8, 0.85])); }
    else if (kind === 'dwarf') { const ax = P(x + 4 * k, y, h0 + 12 * k + bob); line([P(x + 3 * k, y, h0 + 4 * k), ax], css([0.40, 0.28, 0.16]), 1.2); poly([[ax[0], ax[1]], [ax[0] + 3 * k, ax[1] + 1 * k], [ax[0] + 3 * k, ax[1] + 4 * k], [ax[0], ax[1] + 3 * k]]); fs(css([0.72, 0.74, 0.78])); }
    return true;
  }
  if (kind === 'banner') {
    const b = P(x, y, 0), tp = P(x, y, 34), wv = 2.5 * Math.sin(t * 4 + i);
    line([b, tp], css([0.35, 0.24, 0.12]), 1.6);
    poly([tp, P(x + 18, y + wv * 0.3, 33), P(x + 18, y + wv * 0.3, 20), P(x, y, 21)]); fs(css(BORDEAUX), css([0.15, 0.02, 0.04]), 0.6);
    const fx_ = x + 9, fy = y + wv * 0.15; line([P(fx_, fy, 21.5), P(fx_, fy, 23)], css([0.45, 0.30, 0.15]), 1);
    for (const [z0, w] of [[23, 5], [25.5, 4], [28, 2.8]]) { poly([P(fx_ - w, fy, z0), P(fx_ + w, fy, z0), P(fx_, fy, z0 + 4)]); fs(css([0.20, 0.55, 0.28]), css([0.95, 0.85, 0.45]), 0.5); }
    return true;
  }
  return false;
}
