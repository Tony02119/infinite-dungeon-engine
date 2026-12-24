
// =================================================================== Day 4 additions (rebuilt 2 Nov 2026)
// The new ring of 5,360 houses, the Great Hall of Adventurers (Stone Shields guild),
// the goblin hill and its two caves, the Rule #5 memorial, armies (knights, mages, goblins),
// a night pass with warm lights, and story overlays (labels).
let D4 = null, H4 = [], REMOVED = null, LIGHTS = [], ST = { night: 0, crowds: [], labels: [], show: {} };
const GOB = [0.36, 0.55, 0.22], GOBD = [0.20, 0.32, 0.12];

function day4Data() {
  if (!D4) return;
  // the Day 4 houses are already in C3.houses3 (c4.json); mark them so an episode can build them one by one
  const d3 = C3.day3_count || C3.houses3.length;
  for (const h of H3) if (h.n - 5000 >= d3) { h.day = 4; h.k4 = h.n - 5000 - d3; }
  // the burned south of Day 2 was cleared into a lawn on Day 4: ruins gone, dead trees on the old plots gone
  const burned = H2.filter(h => h.burned); for (const h of burned) h.cleared = true;
  const near = (x, y) => burned.some(h => Math.abs(h.x - x) < 48 && Math.abs(h.y - y) < 48);
  TREES = TREES.filter(tr => !(tr.burnt && near(tr.x, tr.y)));
  // trees cut for the Great Hall, its yard, the path and the square
  const Hh = D4.hall, Sq = D4.square;
  TREES = TREES.filter(tr => !((Math.abs(tr.x - Hh.x) < Hh.w / 2 + 24 && tr.y > Hh.y - Hh.d / 2 - 26 && tr.y < Hh.y + Hh.d / 2 + 30)));
}
const on = k => ST.show[k] !== false;     // every Day 4 element is visible unless the episode hides it

// world point at height h -> screen pixel (device) using the live transform
function scr(x, y, h = 0) { const p = P(x, y, h), m = ctx.getTransform(); return [m.a * p[0] + m.c * p[1] + m.e, m.b * p[0] + m.d * p[1] + m.f]; }
function addLight(x, y, h, r, c, a) { if (ST.night > 0.02) { const [sx, sy] = scr(x, y, h); LIGHTS.push([sx, sy, r * sc * dpr, c, a]); } }

// ---------------------------------------------------------------- ground of Day 4 (drawn before the river)
function stream(pts, wide) {
  for (const [lw, c] of [[wide + 12, [0.20, 0.16, 0.10, 1]], [wide + 6, [0.36, 0.30, 0.20, 1]], [wide, [0.10, 0.22, 0.26, 1]], [wide * 0.7, [0.12, 0.30, 0.36, 1]], [wide * 0.35, [0.17, 0.40, 0.46, 1]]]) {
    smoothPath(pts, false); ctx.strokeStyle = rgba(c, c[3]); ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
  }
}
function drawGround4(t, box) {
  if (!D4) return;
  const G = D4.goblin, X = C3.extra;
  if (X) { for (const P of X.roads) if (P.some(([x, y]) => inBox(x, y, box, 400))) road(P, 12, 9); for (const P of X.streams) if (P.some(([x, y]) => inBox(x, y, box, 900))) stream(P, 14); }
  if (on('goblin') && inBox(-300, 2700, box, 1400)) {
    // the hill sits on a ring of grass inside the forest
    const [hx, hy, hr] = G.hill;
    ell(hx, hy, hr + 42, hr + 42); ctx.fillStyle = pattern('grass', 1.5); ctx.fill(); ell(hx, hy, hr + 42, hr + 42); fs('rgba(8,20,6,0.62)');
    // the dirt clearing: two overlapping circles, darker rim
    ctx.beginPath(); for (const [x, y, r] of G.lobes) { ctx.moveTo(x + r + 6, y); ctx.arc(x, y, r + 6, 0, 2 * PI); } ctx.fillStyle = 'rgba(70,48,26,0.9)'; ctx.fill();
    ctx.beginPath(); for (const [x, y, r] of G.lobes) { ctx.moveTo(x + r, y); ctx.arc(x, y, r, 0, 2 * PI); } ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
    road(G.path, 14, 10);
    stream(G.stream, 16); stream(G.stream_east, 14);
    // log bridge where the path crosses the stream
    const [bx, by] = G.bridge, ang = Math.atan2(G.path[4][1] - G.path[3][1], G.path[4][0] - G.path[3][0]);
    ctx.save(); ctx.translate(bx, by); ctx.rotate(ang);
    rrect(-30, -7, 60, 14, 2); fs(css([0.42, 0.28, 0.15]), css([0.18, 0.11, 0.05]), 1);
    for (let k = -26; k <= 26; k += 6) line([[k, -7], [k, 7]], 'rgba(60,38,18,0.7)', 0.7);
    ctx.restore();
    // the mud and the big three-toed print
    const [px, py] = G.print;
    ell(px, py, 34, 26, 0.2); fs(css([0.42, 0.30, 0.18]));
    ell(px, py, 26, 20, 0.2); fs(css([0.36, 0.25, 0.15]));
    ctx.save(); ctx.translate(px, py); ctx.rotate(-0.15);
    ell(0, 6, 7, 6); fs(css([0.16, 0.10, 0.06]));
    for (const a of [-0.55, 0, 0.55]) { line([[0, 4], [Math.sin(a) * 15, 4 - Math.cos(a) * 16]], css([0.16, 0.10, 0.06]), 5.5); }
    ctx.restore();
  }
  if (on('hall')) {
    const H = D4.hall, S = D4.square;
    rrect(H.x - H.w / 2 - 12, H.y - H.d / 2 - 14, H.w + 24, H.d + 34, 10); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
    line([[0, H.y + H.d / 2], [0, S.y0]], 'rgba(77,56,33,0.9)', 12); line([[0, H.y + H.d / 2], [0, S.y0]], pattern('dirt', 1.5), 9);
    rrect(S.x0, S.y0, S.x1 - S.x0, S.y1 - S.y0, 6); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
    rrect(S.x0, S.y0, S.x1 - S.x0, S.y1 - S.y0, 6); fs(null, 'rgba(77,56,33,0.8)', 1.2);
  }
  if (on('memorial')) { const M = D4.memorial; ell(M.center[0], M.center[1], M.r + 10, M.r + 8); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill(); }
}

// ---------------------------------------------------------------- the Great Hall of Adventurers (Stone Shields)
function drawHall(sun) {
  const H = D4.hall, W = H.w / 2, Dd = H.d / 2, He = H.h, Hr = H.h + 30, Q = (x, y, z) => P(H.x + x, H.y + y, z);
  if (sun[2] > 0.01) { const L = sun[2] * He * 0.9; poly([[H.x - W, H.y + Dd], [H.x + W, H.y + Dd], [H.x + W + sun[0] * L, H.y + Dd + sun[1] * L], [H.x - W + sun[0] * L, H.y - Dd + sun[1] * L]]); fs('rgba(0,0,0,0.32)'); }
  for (const [a, b, n] of [[[-W, Dd], [W, Dd], [0, 1]], [[W, -Dd], [W, Dd], [1, 0]], [[-W, -Dd], [-W, Dd], [-1, 0]]]) {
    if (n[0] * (eye[0] - H.x - (a[0] + b[0]) / 2) + n[1] * (eye[1] - H.y - (a[1] + b[1]) / 2) <= 0) continue;
    const g = 0.70 + 0.12 * (n[0] * -sun[0] + n[1] * -sun[1]);
    poly([Q(...a, 0), Q(...b, 0), Q(...b, He), Q(...a, He)]); fs(css([0.40 * g, 0.25 * g, 0.14 * g]), css([0.14, 0.08, 0.04]), 0.8);
    line([Q(...a, 3), Q(...b, 3)], css([0.30, 0.30, 0.32]), 2.4);                                                  // stone footing
    if (n[1] === 1) {
      const lit = ST.night > 0.2 || (ST.windows ?? 0) > 0.5;
      for (let k = 0; k < 8; k++) { if (k === 3 || k === 4) continue; const wx = -W + 18 + k * (2 * W - 36) / 7;
        poly([Q(wx - 5, Dd, 15), Q(wx + 5, Dd, 15), Q(wx + 4, Dd, 26), Q(wx - 4, Dd, 26)]); fs(lit ? css([1.0, 0.62, 0.22]) : css([0.10, 0.08, 0.07]));
        if (lit) addLight(H.x + wx, H.y + Dd + 3, 20, 22, [1, 0.6, 0.22], 0.6);
        const sh = Q(wx + (2 * W - 36) / 14, Dd + 0.5, He - 3); ell(sh[0], sh[1], 3.4, 3.4); fs(css([0.62, 0.63, 0.66]), css([0.25, 0.25, 0.28]), 0.6);   // shields on the eave
      }
      poly([Q(-14, Dd, 0), Q(14, Dd, 0), Q(14, Dd, 30), Q(-14, Dd, 30)]); fs(css([0.30, 0.18, 0.09]), css([0.12, 0.06, 0.02]), 0.9);   // double door
      line([Q(0, Dd + 0.3, 0), Q(0, Dd + 0.3, 30)], css([0.12, 0.06, 0.02]), 1);
      for (const k of [-1, 1]) line([Q(-14, Dd + 0.3, 10 + k * 8 + 8), Q(14, Dd + 0.3, 10 + k * 8 + 8)], css([0.20, 0.20, 0.22]), 1.1);
      for (const sx of [-26, 26]) {                                                                                  // blue banners with the guild shield
        poly([Q(sx - 6, Dd + 1, 34), Q(sx + 6, Dd + 1, 34), Q(sx + 6, Dd + 1, 12), Q(sx, Dd + 1, 16), Q(sx - 6, Dd + 1, 12)]); fs(css([0.30, 0.42, 0.62]), css([0.12, 0.16, 0.26]), 0.7);
        const e = Q(sx, Dd + 1.2, 26); ell(e[0], e[1], 3, 3); fs(css([0.85, 0.55, 0.20]), css([0.4, 0.25, 0.08]), 0.5);
      }
    }
  }
  // slate roof: two long planes with plank lines, the guild's stone shield on the front edge
  const R = [0.40, 0.38, 0.52], m0 = Q(-W - 7, 0, Hr), m1 = Q(W + 7, 0, Hr), b0 = Q(-W - 7, -Dd - 8, He - 3), b1 = Q(W + 7, -Dd - 8, He - 3), f0 = Q(-W - 7, Dd + 8, He - 3), f1 = Q(W + 7, Dd + 8, He - 3);
  poly([b0, b1, m1, m0]); fs(css(R.map(v => v * 0.62)), css([0.10, 0.10, 0.14]), 0.9);
  poly([m0, m1, f1, f0]); fs(css(R), css([0.10, 0.10, 0.14]), 0.9);
  for (let k = 1; k < 9; k++) { const u = k / 9; line([lerpP(m0, f0, u), lerpP(m1, f1, u)], 'rgba(28,28,40,0.55)', 0.8); line([lerpP(b0, m0, u), lerpP(b1, m1, u)], 'rgba(20,20,30,0.45)', 0.7); }
  line([m0, m1], css([0.22, 0.22, 0.30]), 2.2);
  const em = lerpP(m0, f0, 0.12), emc = [(em[0] + lerpP(m1, f1, 0.12)[0]) / 2, em[1]];
  ell(emc[0], emc[1], 9, 7.5); fs(css([0.62, 0.63, 0.66]), css([0.25, 0.25, 0.28]), 1); ell(emc[0], emc[1], 3.4, 2.8); fs(css([0.85, 0.55, 0.20]));
  const fp = Q(W * 0.62, -4, Hr - 4), ft = Q(W * 0.62, -4, Hr + 26); line([fp, ft], css([0.55, 0.55, 0.58]), 1.6);   // the pole on the roof
}
function lerpP(a, b, u) { return [lerp(a[0], b[0], u), lerp(a[1], b[1], u)]; }
function drawSquareLamps(t) {
  for (const [x, y] of D4.square.lamps) {
    const b = P(x, y, 0), top = P(x, y, 9); line([b, top], css([0.25, 0.22, 0.20]), 1.2);
    ell(top[0], top[1] - 1.5, 2.4, 3); fs(css([1.0, 0.82, 0.35]), css([0.4, 0.3, 0.1]), 0.5);
    addLight(x, y, 10, 22, [1, 0.7, 0.3], 0.75);
  }
}

// ---------------------------------------------------------------- goblin land: the hill, the two caves, the scratched stone
let HILL = null;
function hillTexture() {
  if (HILL) return HILL;
  const N = 512, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d'), im = g.createImageData(N, N);
  const vn = (x, y, s) => { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, h = (a, b) => hash(a * 157.3 + b * 311.7 + s * 71.1, s);
    const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf); return lerp(lerp(h(xi, yi), h(xi + 1, yi), u), lerp(h(xi, yi + 1), h(xi + 1, yi + 1), u), v); };
  // height field: a dome plus ridged noise (mountain relief), then slope lighting from the upper left
  const Hf = new Float32Array(N * N), Rk = new Float32Array(N * N);
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const dx = (i - N / 2) / (N / 2), dy = (j - N / 2) / (N / 2), r = Math.min(1, Math.hypot(dx, dy)), dome = Math.sqrt(1 - r * r);
    let n = 0, a = 1, f = 5; for (let o = 0; o < 6; o++) { n += a * (1 - Math.abs(vn(i / N * f + 3.1, j / N * f + 1.7, o) * 2 - 1)) ** 2; a *= 0.5; f *= 2.03; }
    n /= 1.97; Hf[j * N + i] = dome * 0.9 + 0.22 * n * Math.sqrt(dome); Rk[j * N + i] = clamp((dome - 0.62) * 4) * clamp((n - 0.30) * 3);
  }
  const L = [-0.55, -0.62, 0.56], k = N / 3;
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const q = j * N + i, hx = (Hf[j * N + Math.min(N - 1, i + 1)] - Hf[j * N + Math.max(0, i - 1)]) * k, hy = (Hf[Math.min(N - 1, j + 1) * N + i] - Hf[Math.max(0, j - 1) * N + i]) * k;
    const nl = Math.hypot(hx, hy, 1), dif = clamp((-hx * L[0] - hy * L[1] + L[2]) / nl);
    const c = mix([0.22, 0.37, 0.15], [0.56, 0.55, 0.50], Rk[q] * 0.9).map(v => v * (0.36 + 0.72 * dif)), p = 4 * q;
    im.data[p] = Math.min(255, c[0] * 255); im.data[p + 1] = Math.min(255, c[1] * 255); im.data[p + 2] = Math.min(255, c[2] * 255); im.data[p + 3] = 255;
  }
  g.putImageData(im, 0, 0); HILL = cv; return cv;
}
function drawGoblinLand(t) {
  const G = D4.goblin, [hx, hy, hr, hh] = G.hill;
  // the hill: a dome of radius hr and height hh, built from projected slices, textured inside its silhouette
  const N = 28, sl = [];
  for (let i = 0; i <= N; i++) { const h = hh * i / N, rh = hr * Math.sqrt(Math.max(0, 1 - (h / hh) ** 2)), p = P(hx, hy, h), s = S(h); sl.push([p[0], p[1], rh * s]); }
  ell(hx + 14, hy + 18, hr * 1.04, hr); fs('rgba(0,0,0,0.38)');
  const sil = () => { ctx.beginPath(); for (const [x, y, r] of sl) if (r > 0.5) { ctx.moveTo(x + r, y); ctx.ellipse(x, y, r, r, 0, 0, 2 * PI); } };
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const [x, y, r] of sl) { x0 = Math.min(x0, x - r); x1 = Math.max(x1, x + r); y0 = Math.min(y0, y - r); y1 = Math.max(y1, y + r); }
  ctx.save(); sil(); ctx.clip(); ctx.filter = 'blur(0.6px)'; ctx.drawImage(hillTexture(), x0, y0, x1 - x0, y1 - y0); ctx.filter = 'none';
  const rg = ctx.createLinearGradient(x0, y0, x1, y1); rg.addColorStop(0, 'rgba(0,0,0,0)'); rg.addColorStop(0.6, 'rgba(0,0,0,0.05)'); rg.addColorStop(1, 'rgba(0,0,0,0.35)');
  ctx.fillStyle = rg; ctx.fillRect(x0, y0, x1 - x0, y1 - y0); ctx.restore();
  // the two caves at the north foot of the hill
  G.caves.forEach(([x, y, r], i) => {
    const m = P(x, y, 4);
    ell(m[0], m[1] + 4, r * 1.6, r * 0.95); fs('rgba(0,0,0,0.35)');
    ell(m[0], m[1], r * 1.25, r * 0.72); fs(css([0.42, 0.42, 0.40]), css([0.16, 0.16, 0.15]), 1.4);              // stone rim
    for (let k = 0; k < 9; k++) { const a = PI + k * PI / 8; line([[m[0] + Math.cos(a) * r * 1.02, m[1] + Math.sin(a) * r * 0.58], [m[0] + Math.cos(a) * r * 1.24, m[1] + Math.sin(a) * r * 0.71]], 'rgba(30,30,30,0.7)', 0.8); }
    ell(m[0], m[1] + 1.5, r, r * 0.55); fs(css([0.03, 0.03, 0.03]));
    if (i === 0 && ST.show.firstCaveLit) { ell(m[0], m[1] + 1.5, r * 0.85, r * 0.45); fs('rgba(170,90,255,0.9)'); addLight(x, y, 3, 60, [0.75, 0.4, 1], 1); }
    if (ST.night > 0.2 || ST.show.caveEyes) for (let e = 0; e < (i === 0 ? 2 : 3); e++) {
      const ex = m[0] - r * 0.4 + e * r * 0.4, ey = m[1] + 2 + (e % 2) * 2; if (Math.sin(t * 2.3 + e * 1.7 + i) < -0.85) continue;
      for (const sd of [-1, 1]) { ell(ex + sd * 1.8, ey, 1.1, 0.8); fs('rgba(255,40,20,1)'); }
    }
  });
  // the stone slab with three claw marks, right of the second cave
  const [sx, sy, ss] = G.slab, q = (u, v, h) => P(sx + u * ss, sy + v * ss * 0.6, h);
  const slab = [q(-1, 0.6, 2), q(-0.6, -0.7, 14), q(0.9, -0.8, 16), q(1.3, -0.1, 8), q(0.7, 0.7, 2)];
  poly(slab.map(p => [p[0] + 4, p[1] + 5])); fs('rgba(0,0,0,0.4)');
  poly(slab); fs(css([0.52, 0.51, 0.48]), css([0.18, 0.18, 0.17]), 1.2);
  for (let k = 0; k < 3; k++) { const u = -0.35 + k * 0.38; line([q(u, -0.55, 13), q(u + 0.32, 0.45, 5)], css([0.08, 0.08, 0.08]), 2.4); }
  // a fallen goblin and his spear (after the battle)
  if (on('body')) {
    const [bx, by] = G.body;
    line([[bx - 32, by + 2], [bx + 6, by - 4]], css([0.34, 0.22, 0.12]), 4); ell(bx + 12, by - 2, 6, 3.5, -0.4); fs(css(GOB), css(GOBD), 0.8);
    for (const sd of [-1, 1]) line([[bx + 14, by - 2], [bx + 24, by - 2 + sd * 7]], css([0.85, 0.82, 0.72]), 1.8);
    drawGoblinHead(bx + 4, by - 4, 0.8, t, true);
  }
}

// ---------------------------------------------------------------- Rule #5: 24 candles around the goblin chief's head
function drawMemorial(t) {
  if (ST.wallDead && typeof drawWallDead12 === 'function') { drawWallDead12(t); drawOneCandle12(t); return; }   // Day 12: the wall of the dead and one candle
  const M = D4.memorial, [cx, cy] = M.center, n = M.candles;
  for (let k = 0; k < n; k++) {
    const a = 2 * PI * k / n + 0.13 * hash(k, 51), r = M.r * (0.92 + 0.12 * hash(k, 52)), x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
    const b = P(x, y, 0), tp = P(x, y, 4); line([b, tp], css([0.95, 0.92, 0.84]), 1.6);
    const fl = 1 + 0.25 * Math.sin(t * 13 + k * 1.7); ell(tp[0], tp[1] - 1.3 * fl, 1.0, 1.7 * fl); fs('rgba(255,196,96,1)');
    addLight(x, y, 5, 10, [1, 0.62, 0.25], 0.55);
  }
  if (on('pike')) {
    const [px, py] = M.pike, H = 34, top = P(px, py, H);
    ell(px, py + 1, 3, 2); fs('rgba(0,0,0,0.4)');
    line([P(px, py, 0), top], css([0.30, 0.20, 0.10]), 2.2);
    drawChiefHead(top[0], top[1] - 3, 1.6);
  }
}
// the goblin chief's head: long ears, closed eyes, a crown of white spikes
function drawChiefHead(x, y, s) {
  for (const sd of [-1, 1]) { poly([[x + sd * 3.4 * s, y - 0.5 * s], [x + sd * 12 * s, y - 5.5 * s], [x + sd * 3.8 * s, y + 2.2 * s]]); fs(css(GOB), css(GOBD), 0.5 * s); }
  ell(x, y, 4.6 * s, 3.8 * s); fs(css(GOB), css(GOBD), 0.6 * s);
  for (const sd of [-1, 1]) line([[x + sd * 0.8 * s, y - 0.2 * s], [x + sd * 2.6 * s, y - 0.2 * s]], css([0.10, 0.14, 0.06]), 0.6 * s);
  for (let k = -2; k <= 2; k++) { const bx = x + k * 1.7 * s; poly([[bx - 0.9 * s, y - 3.2 * s], [bx + 0.9 * s, y - 3.2 * s], [bx, y - (8 - Math.abs(k)) * s]]); fs(css([0.90, 0.92, 0.96]), css([0.4, 0.42, 0.48]), 0.3 * s); }
}

// --------------------------------------------------------------- armies
function drawGoblinHead(x, y, s, t, dead) {
  for (const sd of [-1, 1]) { poly([[x + sd * 3 * s, y - 1 * s], [x + sd * 9 * s, y - 4 * s], [x + sd * 3.5 * s, y + 1.5 * s]]); fs(css(GOB), css(GOBD), 0.5 * s); }
  ell(x, y, 4 * s, 3.4 * s); fs(css(GOB), css(GOBD), 0.6 * s);
  for (const sd of [-1, 1]) { ell(x + sd * 1.5 * s, y - 0.4 * s, 0.75 * s, 0.6 * s); fs(dead ? css([0.15, 0.1, 0.08]) : 'rgba(255,40,20,1)'); }
  if (!dead) { const m = ctx.getTransform(); LIGHTS.push([m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f, 5 * s * sc * dpr, [1, 0.1, 0.05], 0.5]); }
}
function unit(kind, x, y, t, i, extra) {
  const ph = hash(i, 31) * 6.28, bob = Math.abs(Math.sin(t * 7 + ph)) * (extra.moving ? 1.6 : 0.3);
  if (!(extra && extra.noshadow)) { ell(x + 1.5, y + 1.5, 4.2, 2.8); fs('rgba(0,0,0,0.35)'); }
  if (kind === 'knight') {
    const b = P(x, y, 2 + bob), hd = P(x, y, 10 + bob);
    ell(hd[0], hd[1], 2.6); fs(css([0.80, 0.82, 0.86]), css([0.3, 0.3, 0.34]), 0.5);
    line([P(x + 3.5, y, 4 + bob), P(x + 4.5, y - 1, 15 + bob)], css([0.92, 0.94, 0.98]), 1.1);
    ell(b[0], b[1] - 2, 4.6, 4.2); fs(css([0.70, 0.72, 0.76]), css([0.28, 0.28, 0.32]), 0.7);                       // round shield
    ell(b[0], b[1] - 2, 1.4); fs(css(extra.color || [0.20, 0.38, 0.70]));
  } else if (kind === 'mage') {
    const b = P(x, y, 0), tp = P(x, y, 17 + bob);
    poly([[b[0] - 4, b[1]], [b[0] + 4, b[1]], tp]); fs(css([0.42, 0.24, 0.66]), css([0.18, 0.08, 0.3]), 0.6);
    const hb = P(x, y, 11 + bob); ell(hb[0], hb[1], 4.4, 1.5); fs(css([0.36, 0.20, 0.58]));
    const st = P(x + 4, y, 19 + bob); line([P(x + 4, y, 0), st], css([0.4, 0.28, 0.16]), 0.9);
    const pulse = 0.7 + 0.3 * Math.sin(t * 6 + ph); ell(st[0], st[1], 1.8); fs('rgba(235,170,255,1)'); addLight(x + 4, y, 19, 14 * pulse, [0.8, 0.45, 1], 0.7);
  } else if (kind === 'goblin') {
    const b = P(x, y, 1 + bob); ell(b[0], b[1], 3.2, 2.6); fs(css([0.35, 0.24, 0.14]), css([0.15, 0.1, 0.06]), 0.5);
    const hd = P(x, y, 7 + bob); drawGoblinHead(hd[0], hd[1], 0.75, t, false);
    if (extra.torch && (!extra.fewTorches || i % 4 === 0)) { const tp = P(x - 3, y, 13); line([P(x - 3, y, 3), tp], css([0.35, 0.22, 0.1]), 0.8); ell(tp[0], tp[1], 1.4, 2); fs('rgba(255,150,50,1)'); addLight(x - 3, y, 13, extra.fewTorches ? 14 : 18, [1, 0.5, 0.15], extra.fewTorches ? 0.45 : 0.7); }
  } else if (kind === 'chief') {
    const s = 3, b = P(x, y, 4);
    ell(b[0], b[1] - 4, 6 * s, 5 * s); fs(css([0.35, 0.24, 0.14]), css([0.12, 0.08, 0.05]), 1);
    const hd = P(x + 4, y, 20); drawGoblinHead(hd[0], hd[1], s * 0.9, t, false);
    for (const sd of [-1, 1]) line([[hd[0] + sd * 3, hd[1] - 9], [hd[0] + sd * 6, hd[1] - 20]], css([0.9, 0.86, 0.72]), 2);  // horns
    const sh = P(x - 7, y + 2, 9); ell(sh[0], sh[1], 8 * s * 0.8, 7 * s * 0.8); fs(css([0.45, 0.28, 0.16]), css([0.12, 0.07, 0.04]), 1.5);
    for (let k = -1; k <= 1; k++) line([[sh[0] + k * 4 - 2, sh[1] - 9], [sh[0] + k * 4 + 2, sh[1] + 9]], css([0.75, 0.08, 0.08]), 2.2);  // three claw marks
    const cl = P(x + 12, y, 14); ell(cl[0], cl[1] - 4, 6, 7); fs(css([1.0, 0.55, 0.1])); addLight(x + 12, y, 16, 30, [1, 0.5, 0.15], 0.6);
  } else {                                                                                                         // villager
    const c = extra.color || OUTFITS[i % 6], b = P(x, y, 4 + bob), hd = P(x, y, 10 + bob);
    line([P(x, y, 1), b], css(c.map(v => v * 0.5)), 4.6); line([P(x, y, 1.5), b], css(c), 3.6);
    ell(hd[0], hd[1], 2.4); fs(css([0.9, 0.7, 0.54]), css([0.3, 0.18, 0.1]), 0.5);
    if (extra.torch) { const tp = P(x + 3, y, 13); line([P(x + 3, y, 4), tp], css([0.35, 0.22, 0.1]), 0.8); ell(tp[0], tp[1], 1.4, 2); fs('rgba(255,170,60,1)'); addLight(x + 3, y, 13, 18, [1, 0.55, 0.2], 0.6); }
  }
}
// formations -> unit positions. Every formation is a pure function of its parameters (no state between frames).
function formation(f) {
  const out = [], n = f.n | 0;
  if (f.shape === 'arc') {             // centre cx,cy · radius r · angles a0..a1 · rows · row gap
    const rows = f.rows || 1, per = Math.ceil(n / rows);
    for (let k = 0; k < n; k++) { const row = Math.floor(k / per), j = k % per, u = per > 1 ? j / (per - 1) : 0.5, a = lerp(f.a0, f.a1, u), r = f.r + row * (f.gap || 9);
      out.push([f.cx + Math.cos(a) * r + (hash(k, 41) - 0.5) * (f.jit || 2), f.cy + Math.sin(a) * r * (f.squash || 1) + (hash(k, 42) - 0.5) * (f.jit || 2)]); }
  } else if (f.shape === 'block') {    // x,y centre · w,h · rotation
    const cols = Math.max(1, Math.round(Math.sqrt(n * f.w / f.h))), rows = Math.ceil(n / cols), ca = Math.cos(f.rot || 0), sa = Math.sin(f.rot || 0);
    for (let k = 0; k < n; k++) { const u = (k % cols + 0.5) / cols - 0.5, v = (Math.floor(k / cols) + 0.5) / rows - 0.5, lx = u * f.w + (hash(k, 43) - 0.5) * (f.jit || 2), ly = v * f.h + (hash(k, 44) - 0.5) * (f.jit || 2);
      out.push([f.x + lx * ca - ly * sa, f.y + lx * sa + ly * ca]); }
  } else if (f.shape === 'column') {   // along a polyline path, head at fraction p, spacing
    const pts = f.path; let L = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); L += d; }
    const at = s => { s = clamp(s, 0, L); for (let i = 0; i < seg.length; i++) { if (s <= seg[i]) { const u = s / seg[i]; return [lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u)]; } s -= seg[i]; } return pts[pts.length - 1]; };
    const width = f.width || 3, head = f.p * L;
    for (let k = 0; k < n; k++) { const row = Math.floor(k / width), col = k % width, s = head - row * (f.spacing || 8), q = at(s), q2 = at(s + 1), dx = q2[0] - q[0], dy = q2[1] - q[1], dl = Math.hypot(dx, dy) || 1, o = (col - (width - 1) / 2) * (f.spacing || 8);
      if (s < 0) continue; out.push([q[0] - dy / dl * o + (hash(k, 45) - 0.5) * 2, q[1] + dx / dl * o + (hash(k, 46) - 0.5) * 2, Math.atan2(dy, dx)]); }
  } else if (f.shape === 'points') out.push(...f.pts);
  const alive = f.alive == null ? 1 : f.alive;   // fraction still standing (fallen units are dropped from the end)
  return out.slice(0, Math.round(out.length * alive));
}
function crowdDraws(box) {
  const list = [];
  ST.crowds.forEach((f, ci) => { const pts = formation(f); pts.forEach(([x, y, ang], i) => { if (inBox(x, y, box, 20)) list.push([y + 0.2, 12, { kind: f.kind, x, y, i: i + ci * 7919, extra: (f.face && ang != null) ? Object.assign({}, f, { rot: ang + (f.face === 'back' ? PI : 0) }) : f }]); }); });
  return list;
}

// --------------------------------------------------------------- night: darken, then add lights
function nightPass(t) {
  const n = ST.night; if (n <= 0.01) return;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const W = canvas.width, Hh = canvas.height, top = mix([1, 1, 1], ST.nightTint || [0.30, 0.33, 0.50], n);
  ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = css(top); ctx.fillRect(0, 0, W, Hh);
  ctx.globalCompositeOperation = 'lighter';
  for (const [x, y, r, c, a] of LIGHTS) { if (x < -r || y < -r || x > W + r || y > Hh + r) continue; ctx.globalAlpha = clamp(a * n); drawGlow(x, y, r, c); }
  ctx.restore();
}
const GLOWS = {};
function drawGlow(x, y, r, c) {
  const key = c.join(','); let g = GLOWS[key];
  if (!g) { g = document.createElement('canvas'); g.width = g.height = 64; const gc = g.getContext('2d'), gr = gc.createRadialGradient(32, 32, 0, 32, 32, 32);
    gr.addColorStop(0, rgba(c, 1)); gr.addColorStop(0.25, rgba(c, 0.5)); gr.addColorStop(1, rgba(c, 0)); gc.fillStyle = gr; gc.fillRect(0, 0, 64, 64); GLOWS[key] = g; }
  ctx.drawImage(g, x - r, y - r, 2 * r, 2 * r);
}
// warm windows, wall torches and gate fires at night (deterministic: hash of the house number)
function worldLights(vis, t) {
  if (ST.night <= 0.02) return;
  for (const h of vis) if (!h.burned && hash(h.n, 17) < (ST.windows ?? 0.18)) addLight(h.x, h.y + 4, 6, h.small ? 9 : 14, [1, 0.62, 0.28], 0.55 + 0.15 * Math.sin(t * 2 + h.n));
  const R = WALLR();
  for (const [a] of C3.wall.towers) addLight(Math.cos(a) * R, Math.sin(a) * R, C3.wall.tower_h + 6, 34, [1, 0.55, 0.2], 0.75);
  for (const g of C3.wall.gates) for (const sd of [-1, 1]) { const ux = -Math.sin(g), uy = Math.cos(g); addLight(Math.cos(g) * R + ux * sd * 22, Math.sin(g) * R + uy * sd * 22, C3.wall.h + 18, 30, [1, 0.6, 0.25], 0.8); }
  if (!ST.fireOut) addLight(-14, 60, 3, 30, [1, 0.5, 0.15], 0.9);   // the first campfire
}
// --------------------------------------------------------------- labels pinned to the world (names, "THE STONE SHIELDS")
function drawLabels() {
  for (const L of ST.labels) {
    const [sx, sy] = scr(L.x, L.y, L.h || 20); const a = L.a == null ? 1 : L.a; if (a <= 0) continue;
    ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = a; const x = sx / dpr, y = sy / dpr;
    ctx.font = `700 ${L.size || 9}px Anton`; const w1 = ctx.measureText(L.text).width;
    ctx.font = `600 ${(L.size || 9) * 0.72}px Inter`; const w2 = L.sub ? ctx.measureText(L.sub).width : 0;
    const w = Math.max(w1, w2) + 14, hgt = L.sub ? (L.size || 9) * 2.2 : (L.size || 9) * 1.55;
    rrect(x - w / 2, y - hgt, w, hgt, 5); fs(L.bg || 'rgba(32,20,52,0.92)', L.border || 'rgba(255,255,255,0.85)', 1);
    ctx.textAlign = 'center'; ctx.fillStyle = L.color || '#fff'; ctx.font = `400 ${L.size || 9}px Anton`; ctx.fillText(L.text, x, y - hgt + (L.size || 9) * 1.15);
    if (L.sub) { ctx.font = `600 ${(L.size || 9) * 0.72}px Inter`; ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.fillText(L.sub, x, y - 4); }
    ctx.restore();
  }
}
