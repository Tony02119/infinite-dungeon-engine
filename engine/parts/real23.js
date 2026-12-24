// =================================================================== Day 23 · THE REAL WORLD, in true isometric 2.5D (21 Nov 2026)
// Built with the producer's skills. isometric-animation: true iso (ground axes at ±30°, no perspective, nothing shrinks with distance),
// every block shaded from one fixed light (top lightest, left face mid, right face darkest), towers that rise bottom-up staggered by
// their position, an exploded view that lifts his floor open, a small slow camera drift. motion-design: eased moves, anticipation,
// three motion layers (primary action, secondary lights and props, ambient cars, dust and flicker). kinetic-typography: text on the
// holograms and the notification revealed with a mask.
// Camera: the engine camera (cam.x, cam.y = ground point at the centre of the frame, in metres; cam.z = logical pixels per metre)
// plus ST.icz23 (height in metres of the point at the centre of the frame).
// ST keys: real23 · black23 · grid23 (0..1 the street grid draws on) · build23 (0..1 the towers rise) · lights23 (0..1 lights on)
//   vr23 (0..1 lit windows turn into pulsing cyan: other people in headsets) · open23 (0..1 his floor opens)
//   wake23 (0 lying, headset on .. 1 sitting up, headset off) · hold23 (0..1 headset raised) · blink23 · look23 (-1..1 head turn)
//   phone23 (0..1 phone lights) · note23 (0..1 notification card) · wing23 (0..1 wings across the moon) · hgglow23 (0..1)
//   holo23 (0..1 the two choice panels build) · pickR23 / pickN23 (0..1 lift + glow) · mini23 (0..1 the tiny worlds on the panels)
//   mon23 (0 GAME OVER .. 1 the choice menu on the monitor) · dim23 (0..1 darken the room)
const C30 = 0.8660254, S30 = 0.5, IRS = 1.2247449;
let IS = 1, ICX = 0, ICY = 0, ICZ = 0, CITY = null, WTEX = null;
function ip(X, Y, Z) { return [vw / 2 + ((X - ICX) - (Y - ICY)) * C30 * IS, vh / 2 + ((X - ICX) + (Y - ICY)) * S30 * IS - ((Z || 0) - ICZ) * IS]; }
function ipath(pts) { ctx.beginPath(); for (let i = 0; i < pts.length; i++) { const p = pts[i]; i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } ctx.closePath(); }
const LGT = (() => { const l = [0.2, 0.6, 1.0], n = Math.hypot(l[0], l[1], l[2]); return l.map(v => v / n); })();
function shadeN(n) { return 0.42 + 0.58 * Math.max(0, n[0] * LGT[0] + n[1] * LGT[1] + n[2] * LGT[2]); }
function rgbk(c, k, a) { return `rgba(${Math.round(Math.min(255, c[0] * k))},${Math.round(Math.min(255, c[1] * k))},${Math.round(Math.min(255, c[2] * k))},${a ?? 1})`; }
const eOutBack = (u, c = 1.2) => { u = clamp(u); return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
const eOut3 = u => 1 - Math.pow(1 - clamp(u), 3), eInOut3 = u => { u = clamp(u); return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
const eOutExpo = u => { u = clamp(u); return u >= 1 ? 1 : 1 - Math.pow(2, -10 * u); };
function onScreen(p, m) { m = m || 0; return p[0] > -m && p[0] < vw + m && p[1] > -m && p[1] < vh + m; }
// an axis-aligned block: top, left (+y) and right (+x) faces, shaded from the fixed light
function ibox(x0, y0, z0, x1, y1, z1, col, o) {
  o = o || {}; const A = ip(x0, y1, z0), B = ip(x1, y1, z0), C = ip(x1, y0, z0), At = ip(x0, y1, z1), Bt = ip(x1, y1, z1), Ct = ip(x1, y0, z1), Dt = ip(x0, y0, z1), a = o.a ?? 1;
  if (!o.noL) { ipath([A, B, Bt, At]); ctx.fillStyle = rgbk(col, o.kl ?? 0.74, a); ctx.fill(); }
  if (!o.noR) { ipath([B, C, Ct, Bt]); ctx.fillStyle = rgbk(col, o.kr ?? 0.55, a); ctx.fill(); }
  if (!o.noT) { ipath([At, Bt, Ct, Dt]); ctx.fillStyle = rgbk(col, o.kt ?? 0.95, a); ctx.fill(); }
  const lw = o.lw ?? Math.min(2.2, Math.max(0.4, IS * 0.025));
  if (lw > 0.05) { ctx.lineJoin = 'round'; ctx.strokeStyle = o.st || `rgba(8,10,16,${0.7 * a})`; ctx.lineWidth = lw;
    ctx.beginPath(); ctx.moveTo(At[0], At[1]); ctx.lineTo(Dt[0], Dt[1]); ctx.lineTo(Ct[0], Ct[1]); ctx.lineTo(C[0], C[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(A[0], A[1]); ctx.closePath();
    ctx.moveTo(At[0], At[1]); ctx.lineTo(Bt[0], Bt[1]); ctx.lineTo(Ct[0], Ct[1]); ctx.moveTo(Bt[0], Bt[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); }
}
// an oriented block (centre c, half-axis vectors a, b, d): only the faces turned to the viewer, shaded by their normal
function obox(c, a, b, d, col, o) {
  o = o || {}; const V = [1, 1, 1], ax = [a, b, d], fl = [];
  for (let i = 0; i < 3; i++) for (const s of [1, -1]) {
    const v = ax[i], L = Math.hypot(v[0], v[1], v[2]) || 1, n = [s * v[0] / L, s * v[1] / L, s * v[2] / L]; if (n[0] + n[1] + n[2] <= 0.0001) continue;
    const p = ax[(i + 1) % 3], q = ax[(i + 2) % 3], fc = [c[0] + s * v[0], c[1] + s * v[1], c[2] + s * v[2]];
    const pts = [[1, 1], [1, -1], [-1, -1], [-1, 1]].map(([m1, m2]) => ip(fc[0] + m1 * p[0] + m2 * q[0], fc[1] + m1 * p[1] + m2 * q[1], fc[2] + m1 * p[2] + m2 * q[2]));
    fl.push([n, pts, i, s]);
  }
  for (const [n, pts, i, s] of fl) { ipath(pts); ctx.fillStyle = o.face && o.face[i * 2 + (s > 0 ? 0 : 1)] ? o.face[i * 2 + (s > 0 ? 0 : 1)] : rgbk(col, shadeN(n), o.a ?? 1); ctx.fill(); ctx.strokeStyle = o.st || 'rgba(8,10,16,0.75)'; ctx.lineWidth = o.lw ?? Math.max(0.4, IS * 0.012); ctx.lineJoin = 'round'; ctx.stroke(); }
  return fl;
}
function isph(c, r, col, o) {                                                               // a shaded sphere (heads, lamp bulbs)
  o = o || {}; const p = ip(c[0], c[1], c[2]), R = r * IRS * IS, g = ctx.createRadialGradient(p[0] - R * 0.35, p[1] - R * 0.45, R * 0.1, p[0], p[1], R);
  g.addColorStop(0, rgbk(col, 1.15)); g.addColorStop(0.7, rgbk(col, 0.85)); g.addColorStop(1, rgbk(col, 0.6)); ctx.beginPath(); ctx.arc(p[0], p[1], R, 0, 2 * PI); ctx.fillStyle = g; ctx.fill();
  if (o.lw !== 0) { ctx.strokeStyle = 'rgba(8,10,16,0.8)'; ctx.lineWidth = o.lw ?? Math.max(0.4, IS * 0.012); ctx.stroke(); } return [p, R];
}
function icyl(cx, cy, z0, r, h, col, o) {                                                   // an upright cylinder (tanks, cans, lamp bases)
  o = o || {}; const b = ip(cx, cy, z0), t = ip(cx, cy, z0 + h), rx = r * IRS * C30 * 1.0 * IS * 1.155, ry = rx * 0.577;
  ctx.beginPath(); ctx.ellipse(b[0], b[1], rx, ry, 0, 0, PI); ctx.lineTo(t[0] - rx, t[1]); ctx.ellipse(t[0], t[1], rx, ry, 0, PI, 0, true); ctx.closePath();
  const g = ctx.createLinearGradient(b[0] - rx, 0, b[0] + rx, 0); g.addColorStop(0, rgbk(col, 0.85)); g.addColorStop(0.55, rgbk(col, 0.7)); g.addColorStop(1, rgbk(col, 0.48)); ctx.fillStyle = g; ctx.fill();
  ctx.strokeStyle = 'rgba(8,10,16,0.75)'; ctx.lineWidth = o.lw ?? Math.max(0.4, IS * 0.012); ctx.stroke();
  ctx.beginPath(); ctx.ellipse(t[0], t[1], rx, ry, 0, 0, 2 * PI); ctx.fillStyle = o.top || rgbk(col, 0.98); ctx.fill(); ctx.stroke();
}
// draw on a vertical plane: u along +x (or -y) in metres, v downward, local units = centimetres
function plane(o, along, fn) {                                                              // along: 'x' (a +y facing face) or 'y' (a +x facing face, u along +y)
  const ux = C30 * IS / 100, uy = (along === 'x' ? S30 : -S30) * IS / 100;
  ctx.save(); ctx.setTransform(dpr * ux, dpr * uy, 0, dpr * IS / 100, dpr * o[0], dpr * o[1]); fn(); ctx.restore();
}
// ---------------------------------------------------------------- window textures (one cell = 3 m wide; rows = floors, row 0 = ground floor)
const STY23 = [
  { base: [40, 56, 78], fh: 3.6, win: [0.06, 0.12, 0.88, 0.76], pl: 0.58, warm: 0.25, glass: 1 },                 // glass towers
  { base: [96, 54, 44], fh: 3.0, win: [0.24, 0.22, 0.52, 0.56], pl: 0.42, warm: 0.85 },                            // brick
  { base: [78, 80, 90], fh: 3.0, win: [0.16, 0.2, 0.68, 0.6], pl: 0.4, warm: 0.55 },                                // concrete
  { base: [104, 94, 82], fh: 3.0, win: [0.2, 0.2, 0.6, 0.6], pl: 0.0, warm: 0.7 },                                  // his building (stucco)
];
const TXK = 6, TXC = 20, TXR = 60;                                                          // texture pixels per metre, cells, rows
function wstate(s, v, col, row) {                                                           // 0 dark · 1 warm · 2 cool · 3 tv, and whether it glows cyan in vr mode
  const st = STY23[s], h1 = hash(v * 7919 + col * 131 + row * 17, 901 + s), h2 = hash(v * 7919 + col * 131 + row * 17, 951 + s);
  if (row === 0 && s !== 0) return [h1 < 0.55 ? 1 : 0, false];
  const lit = h1 < st.pl ? (h2 < st.warm ? 1 : h2 < st.warm + (1 - st.warm) * 0.7 ? 2 : 3) : 0;
  return [lit, lit > 0 && hash(v * 31 + col * 7 + row * 3, 977) < 0.55];
}
const WCOL = [null, [255, 204, 140], [196, 222, 255], [120, 160, 255]];
function wtex23() {
  if (WTEX) return WTEX; WTEX = [];
  for (let s = 0; s < STY23.length; s++) { WTEX[s] = [];
    for (let v = 0; v < 4; v++) { const st = STY23[s], cw = 3 * TXK, chh = st.fh * TXK, W = TXC * cw, H = TXR * chh, mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; };
      const dk = mk(), lt = mk(), vr = mk(), d = dk.getContext('2d'), l = lt.getContext('2d'), r = vr.getContext('2d');
      for (let col = 0; col < TXC; col++) for (let row = 0; row < TXR; row++) {
        const [lit, isvr] = wstate(s, v, col, row), x = col * cw + st.win[0] * cw, y = row * chh + st.win[1] * chh, w = st.win[2] * cw, h = st.win[3] * chh;
        if (st.glass) { d.fillStyle = 'rgba(16,26,42,0.92)'; d.fillRect(x, y, w, h); d.fillStyle = 'rgba(150,180,220,0.10)'; d.fillRect(x, y + h * 0.1, w * 0.18, h * 0.8); }
        else if (row === 0 && s !== 0) { d.fillStyle = 'rgba(14,18,26,0.95)'; d.fillRect(col * cw + 2, 4, cw - 4, chh - 6); }
        else { d.fillStyle = 'rgba(14,18,28,0.95)'; d.fillRect(x, y, w, h); d.fillStyle = 'rgba(140,170,210,0.12)'; d.fillRect(x + 1, y + 1, w * 0.3, h - 2); }
        if (lit) { const c = WCOL[lit], X = row === 0 && s !== 0 ? col * cw + 2 : x, Y = row === 0 && s !== 0 ? 4 : y, Ww = row === 0 && s !== 0 ? cw - 4 : w, Hh = row === 0 && s !== 0 ? chh - 6 : h;
          const g = l.createLinearGradient(0, Y, 0, Y + Hh); g.addColorStop(0, `rgba(${c[0]},${c[1]},${c[2]},0.98)`); g.addColorStop(1, `rgba(${c[0] * 0.8 | 0},${c[1] * 0.7 | 0},${c[2] * 0.6 | 0},0.95)`); l.fillStyle = g; l.fillRect(X, Y, Ww, Hh);
          if (!st.glass && hash(col * 13 + row, v + 991) < 0.35) { l.fillStyle = 'rgba(60,40,30,0.55)'; l.fillRect(X, Y, Ww * 0.28, Hh); }                       // a curtain
          if (hash(col * 17 + row, v + 993) < 0.18) { l.fillStyle = 'rgba(20,16,14,0.6)'; l.beginPath(); l.arc(X + Ww * 0.6, Y + Hh * 0.45, Hh * 0.13, 0, 7); l.fill(); l.fillRect(X + Ww * 0.6 - Hh * 0.13, Y + Hh * 0.55, Hh * 0.26, Hh * 0.45); }   // someone at the window
          if (isvr) { r.fillStyle = 'rgba(110,235,255,1)'; r.fillRect(X, Y, Ww, Hh); } }
      }
      WTEX[s][v] = { dk, lt, vr, pdk: null, plt: null, pvr: null };
    }
  }
  return WTEX;
}
function pat23(s, v, k) { const T = wtex23()[s][v], key = 'p' + k; if (!T[key]) T[key] = ctx.createPattern(T[k], 'repeat'); return T[key]; }
// ---------------------------------------------------------------- the city
const PB = 56, NBX = 7;
function city23() {
  if (CITY) return CITY;
  const blds = [], trees = [], lamps = [], cars = [], parks = [], blocks = [];
  for (let i = -NBX; i <= NBX; i++) for (let j = -NBX; j <= NBX; j++) {
    const bx = i * PB - 11, by = j * PB - 11; if (Math.abs(bx - by) > 420 || Math.abs(bx + by) > 1000) continue;
    blocks.push({ x0: bx - 22, y0: by - 22, x1: bx + 22, y1: by + 22, d: Math.hypot(bx, by) });
    for (const [di, dj] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
      const lx = bx + di * 11, ly = by + dj * 11, k = (i + 20) * 1000 + (j + 20) * 10 + (di + 1) + (dj + 1) / 2, dist = Math.hypot(lx, ly);
      if (Math.abs(lx) < 1 && Math.abs(ly) < 1) continue;                                   // his lot
      const front = Math.abs(lx - ly) < 46 && lx + ly > 10 && lx + ly < 170;               // keep the lots in front of his tower low so his floor stays visible
      if (hash(k, 3) < 0.07 || (front && lx + ly < 60)) { parks.push({ x0: lx - 10, y0: ly - 10, x1: lx + 10, y1: ly + 10 }); for (let q = 0; q < 6; q++) trees.push({ x: lx - 8 + 16 * hash(k, q + 10), y: ly - 8 + 16 * hash(k, q + 20), r: 2 + 1.5 * hash(k, q + 30), d: dist }); continue; }
      const dd = Math.hypot(lx + 170, ly + 180), tall = 160 * Math.exp(-Math.pow(dd / 190, 2)), hb = (12 + tall) * (0.55 + 0.75 * hash(k, 4));
      let s = hb > 70 ? 0 : (hash(k, 5) < 0.5 ? 1 : 2); const fh = STY23[s].fh;
      let h = Math.max(2, Math.round((front ? Math.min(hb, 10) : hb) / fh)) * fh; if (front) s = 1;
      const w = [12, 15, 18][Math.floor(hash(k, 6) * 3)], dpt = [12, 15, 18][Math.floor(hash(k, 7) * 3)], jx = (hash(k, 8) - 0.5) * (20 - w) * 0.8, jy = (hash(k, 9) - 0.5) * (20 - dpt) * 0.8;
      const b = { x0: lx - w / 2 + jx, y0: ly - dpt / 2 + jy, x1: lx + w / 2 + jx, y1: ly + dpt / 2 + jy, h, sty: s, v: Math.floor(hash(k, 11) * 4), ofs: Math.floor(hash(k, 12) * 12), dist, k };
      b.tank = s > 0 && hash(k, 13) < 0.35; b.ac = Math.floor(hash(k, 14) * 3); b.ant = s === 0 && h > 80; blds.push(b);
    }
  }
  const HIS = { x0: -4.5, y0: -3, x1: 4.5, y1: 3, h: 45, sty: 3, v: 0, ofs: 0, dist: 0, k: 7, his: true, ac: 1 };
  blds.push(HIS); let tallest = blds[0]; for (const b of blds) if (b.h > tallest.h) tallest = b; tallest.heli = true;
  trees.push({ x: 7, y: 6, r: 2.2, d: 10 }, { x: -6, y: 7.5, r: 1.8, d: 10 }, { x: 7.5, y: -5, r: 1.6, d: 10 });
  for (const bl of blocks) for (const [ex, ey] of [[0, 0], [1, 0], [0, 1], [1, 1], [0.5, 0], [0.5, 1], [0, 0.5], [1, 0.5]]) lamps.push({ x: lerp(bl.x0 + 1, bl.x1 - 1, ex), y: lerp(bl.y0 + 1, bl.y1 - 1, ey), d: bl.d });
  for (let c = 0; c < 110; c++) {                                                           // cars on the streets (x-streets at y = j*PB + 17, y-streets at x = i*PB + 17)
    const alongX = hash(c, 21) < 0.5, line = (Math.floor(hash(c, 22) * (2 * NBX)) - NBX) * PB + 17, dir = hash(c, 23) < 0.5 ? 1 : -1;
    cars.push({ alongX, line, lane: dir * 2.6, dir, v: 8 + 7 * hash(c, 24), ph: hash(c, 25) * 2000, col: [[170, 40, 40], [40, 90, 170], [200, 200, 205], [30, 30, 34], [190, 150, 40], [60, 130, 90]][Math.floor(hash(c, 26) * 6)] });
  }
  const maxD = Math.max(...blds.map(b => b.dist)); for (const b of blds) b.dl = 0.04 + 0.62 * b.dist / maxD; HIS.dl = 0;
  CITY = { blds, trees, lamps, cars, parks, blocks, maxD, HIS }; return CITY;
}
function rise23(b) { if (b.his) return 1 - Math.pow(1 - clamp(sv('build23', 1) / 0.14), 3) * (sv('build23', 1) < 0.14 ? 1 : 0); return eOutBack((sv('build23', 1) - b.dl) / 0.26, 0.9); }
function lit23(b) { return clamp((sv('lights23', 1) - b.dl * 0.9) / 0.28); }
// a building face: origin at its base-left corner, u along the face (metres), v up; z0..z1 in metres from the ground
function bface(o, along, w, z0, z1, b, col, litH, t) {
  const st = STY23[b.sty], ux = C30 * IS, uy = (along === 'x' ? S30 : -S30) * IS, cellPx = 3 * IS;
  ctx.save(); ctx.setTransform(dpr * ux / TXK, dpr * uy / TXK, 0, -dpr * IS / TXK, dpr * o[0], dpr * o[1]);
  const W = w * TXK, Z0 = z0 * TXK, Z1 = z1 * TXK; ctx.fillStyle = col; ctx.fillRect(0, Z0, W, Z1 - Z0);
  const fogUp = ctx.createLinearGradient(0, 0, 0, Math.max(1, Z1)); fogUp.addColorStop(0, 'rgba(255,170,90,0.10)'); fogUp.addColorStop(0.25, 'rgba(255,170,90,0)'); ctx.fillStyle = fogUp; ctx.fillRect(0, Z0, W, Z1 - Z0);   // warm uplight from the street
  if (!b.his) {
    const off = b.ofs * 3 * TXK; ctx.translate(-off, 0);
    ctx.fillStyle = pat23(b.sty, b.v, 'dk'); ctx.fillRect(off, Z0, W, Z1 - Z0);
    const lh = Math.min(Z1, litH * TXK); if (lh > Z0) { ctx.fillStyle = pat23(b.sty, b.v, 'lt'); ctx.fillRect(off, Z0, W, lh - Z0);
      const vr = clamp(sv('vr23', 0)); if (vr > 0.01) { ctx.globalAlpha = vr * (0.75 + 0.25 * Math.sin(t * 3.1 + b.k)); ctx.fillStyle = pat23(b.sty, b.v, 'vr'); ctx.fillRect(off, Z0, W, lh - Z0); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = vr * 0.45; ctx.fillRect(off, Z0, W, lh - Z0); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; } }
  }
  ctx.restore();
}
function drawBld23(b, t) {
  const r = rise23(b); if (r <= 0.002) return; const st = STY23[b.sty], h = b.h * r, lift = b.his ? 14 * eInOut3(sv('open23', 0)) : 0;
  const L = ip(b.x0, b.y1, 0), R = ip(b.x1, b.y1, 0), top = ip(b.x1, b.y1, h + lift); if (!onScreen([(L[0] + R[0]) / 2, (top[1] + R[1]) / 2], (R[0] - L[0]) + (R[1] - top[1]))) return;
  const lh = h * lit23(b), base = st.base, kN = 0.82;
  if (b.his) { hisBld23(b, h, lift, t); return; }
  bface(ip(b.x0, b.y1, 0), 'x', b.x1 - b.x0, 0, h, b, rgbk(base, 0.74 * kN), lh, t);
  bface(ip(b.x1, b.y1, 0), 'y', b.y1 - b.y0, 0, h, b, rgbk(base, 0.55 * kN), lh, t);
  const T = [ip(b.x0, b.y0, h), ip(b.x1, b.y0, h), ip(b.x1, b.y1, h), ip(b.x0, b.y1, h)]; ipath(T); ctx.fillStyle = rgbk(base, 0.95 * kN); ctx.fill();
  const lw = Math.min(1.6, Math.max(0.35, IS * 0.03)); ctx.strokeStyle = 'rgba(6,8,14,0.85)'; ctx.lineWidth = lw; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(L[0], L[1]); ctx.lineTo(...ip(b.x0, b.y1, h)); ctx.moveTo(R[0], R[1]); ctx.lineTo(...ip(b.x1, b.y1, h)); ctx.moveTo(...ip(b.x1, b.y0, 0)); ctx.lineTo(...ip(b.x1, b.y0, h)); ctx.stroke();
  if (r > 0.9) roof23(b, h, t);
}
function roof23(b, h, t) {
  const cx = (b.x0 + b.x1) / 2, cy = (b.y0 + b.y1) / 2, k = b.k, gray = [86, 90, 100];
  ibox(b.x0 + 0.4, b.y0 + 0.4, h, b.x1 - 0.4, b.y1 - 0.4, h + 0.6, STY23[b.sty].base, { noT: true, kl: 0.5, kr: 0.4, lw: Math.max(0.3, IS * 0.015) });   // parapet inside edge
  for (let q = 0; q < (b.ac || 0); q++) { const x = b.x0 + 2 + (b.x1 - b.x0 - 5) * hash(k, 40 + q), y = b.y0 + 2 + (b.y1 - b.y0 - 5) * hash(k, 50 + q); ibox(x, y, h, x + 2.2, y + 1.6, h + 1.3, gray); }
  if (b.tank) { const x = cx + (b.x1 - b.x0) * 0.2, y = cy - (b.y1 - b.y0) * 0.2; for (const [dx, dy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const a = ip(x + dx * 1.3, y + dy * 1.3, h), c = ip(x + dx * 1.3, y + dy * 1.3, h + 2.5); line([a, c], '#2a2420', Math.max(0.5, IS * 0.18)); } icyl(x, y, h + 2.5, 2, 4.2, [110, 78, 56]); }
  if (b.ant) { const a = ip(cx, cy, h), c = ip(cx, cy, h + 22); line([a, c], '#666', Math.max(0.6, IS * 0.25)); const on = Math.sin(t * 3.2 + k) > 0.3; if (on) { glow16(c, Math.max(4, IS * 6), '255,40,40', 0.9); ctx.beginPath(); ctx.arc(c[0], c[1], Math.max(1.2, IS * 0.6), 0, 7); ctx.fillStyle = '#ff5050'; ctx.fill(); } }
  if (b.heli) { const p = ip(cx, cy, h + 0.05), R = Math.min(b.x1 - b.x0, b.y1 - b.y0) * 0.36 * IS * IRS; ctx.beginPath(); ctx.ellipse(p[0], p[1], R, R * 0.577, 0, 0, 2 * PI); ctx.strokeStyle = 'rgba(240,220,90,0.9)'; ctx.lineWidth = Math.max(0.6, IS * 0.3); ctx.stroke();
    ctx.font = `bold ${Math.max(6, IS * 5)}px sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(1, 0.577); ctx.fillStyle = 'rgba(240,220,90,0.9)'; ctx.fillText('H', 0, 0); ctx.restore(); }
}
// ---------------------------------------------------------------- his building: stucco tower, 15 floors; floor 5 is his studio
const HB = { x0: -4.5, y0: -3, x1: 4.5, y1: 3, fh: 3, fl: 5 };
const RZ = HB.fl * HB.fh;
function hisWin23(o, along, w, z0, z1, t, k0) {                                              // the windows of his building, one by one (they are big on screen)
  const n = Math.round(w / 3), rows = Math.round((z1 - z0) / 3), ux = C30 * IS, uy = (along === 'x' ? S30 : -S30) * IS;
  ctx.save(); ctx.setTransform(dpr * ux, dpr * uy, 0, -dpr * IS, dpr * o[0], dpr * o[1]);
  for (let r = 0; r < rows; r++) for (let c = 0; c < n; c++) {
    const fl = Math.round(z0 / 3) + r, x = c * 3 + 0.75, y = z0 + r * 3 + 0.7, ww = 1.5, hh = 1.6, mine = fl === HB.fl && along === 'x' && c === 1;
    const lit = fl === 0 ? hash(c + k0, 702) < 0.6 : mine || (fl !== HB.fl && hash(c * 7 + fl * 13 + k0, 703) < 0.42), lt = lit23({ dl: 0.02 + fl * 0.004 });
    ctx.fillStyle = '#121620'; ctx.fillRect(x, y, ww, hh);
    if (lit && lt > 0) { if (mine) { const p = 0.6 + 0.4 * Math.sin(t * 2.6); ctx.fillStyle = `rgba(${90 + 40 * p | 0},${200 + 40 * p | 0},255,${lt})`; } else ctx.fillStyle = `rgba(255,${190 + 30 * hash(c, fl) | 0},130,${lt * 0.95})`; ctx.fillRect(x, y, ww, hh);
      if (!mine && hash(c * 3 + fl, 705) < 0.4) { ctx.fillStyle = 'rgba(70,46,34,0.55)'; ctx.fillRect(x, y, ww * 0.3, hh); } }
    ctx.strokeStyle = 'rgba(200,190,175,0.85)'; ctx.lineWidth = 0.12; ctx.strokeRect(x, y, ww, hh); ctx.beginPath(); ctx.moveTo(x + ww / 2, y); ctx.lineTo(x + ww / 2, y + hh); ctx.stroke();
    ctx.fillStyle = 'rgba(70,64,58,0.9)'; ctx.fillRect(x - 0.12, y - 0.18, ww + 0.24, 0.16);                    // sill
  }
  ctx.restore();
  if (along === 'x') { const g = ip(HB.x0 + 3 * 1 + 1.5, HB.y1, RZ + 1.5); if (lit23({ dl: 0.03 }) > 0 && sv('open23', 0) < 0.6) glow16(g, Math.max(6, IS * 4), '110,220,255', 0.55 * (0.6 + 0.4 * Math.sin(t * 2.6)) * (1 - sv('open23', 0))); }
}
function hisBld23(b, h, lift, t) {
  const op = eInOut3(sv('open23', 0)), base = STY23[3].base, rows = Math.round(h / 3), full = h >= 44.9;
  const seg = (z0, z1, dz, a, slideX, slideY) => {                                            // a slice of the tower between z0 and z1, raised by dz
    if (z1 <= z0) return; ctx.save(); ctx.globalAlpha = a;
    const L0 = ip(b.x0, b.y1 + slideY, z0 + dz), R0 = ip(b.x1 + slideX, b.y1 + slideY, z0 + dz);
    // left face (+y) and right face (+x)
    const lf = [ip(b.x0, b.y1 + slideY, z0 + dz), ip(b.x1, b.y1 + slideY, z0 + dz), ip(b.x1, b.y1 + slideY, z1 + dz), ip(b.x0, b.y1 + slideY, z1 + dz)];
    const rf = [ip(b.x1 + slideX, b.y1, z0 + dz), ip(b.x1 + slideX, b.y0, z0 + dz), ip(b.x1 + slideX, b.y0, z1 + dz), ip(b.x1 + slideX, b.y1, z1 + dz)];
    ipath(lf); ctx.fillStyle = rgbk(base, 0.74 * 0.85); ctx.fill(); ipath(rf); ctx.fillStyle = rgbk(base, 0.55 * 0.85); ctx.fill();
    for (let z = Math.ceil(z0 / 3) * 3; z <= z1; z += 3) { line([ip(b.x0, b.y1 + slideY, z + dz), ip(b.x1, b.y1 + slideY, z + dz)], 'rgba(40,34,30,0.35)', Math.max(0.3, IS * 0.05)); line([ip(b.x1 + slideX, b.y1, z + dz), ip(b.x1 + slideX, b.y0, z + dz)], 'rgba(40,34,30,0.35)', Math.max(0.3, IS * 0.05)); }
    hisWin23(ip(b.x0, b.y1 + slideY, dz), 'x', 9, z0, z1, t, 11); hisWin23(ip(b.x1 + slideX, b.y1, dz), 'y', 6, z0, z1, t, 23);
    ctx.strokeStyle = 'rgba(6,8,14,0.9)'; ctx.lineWidth = Math.min(1.8, Math.max(0.4, IS * 0.03)); ipath(lf); ctx.stroke(); ipath(rf); ctx.stroke();
    ctx.restore();
  };
  if (op <= 0.001 || !full) { seg(0, h, 0, 1, 0, 0); topHis23(b, h, 0, t); return; }
  seg(0, RZ, 0, 1, 0, 0);
  const T0 = [ip(b.x0, b.y0, RZ), ip(b.x1, b.y0, RZ), ip(b.x1, b.y1, RZ), ip(b.x0, b.y1, RZ)]; ipath(T0); ctx.fillStyle = rgbk(base, 0.6); ctx.fill();
  room23(t, op);
  const fa = clamp(1 - op * 1.6); if (fa > 0.01) seg(RZ, RZ + 3, 0, fa, 4 * op, 4 * op);                                    // his front walls slide away
  seg(RZ + 3, h, lift, 1, 0, 0); topHis23(b, h, lift, t);
  if (op > 0.02 && op < 0.98) { for (let q = 0; q < 14; q++) { const u = hash(q, 731), p = ip(lerp(b.x0, b.x1, u), b.y1 + 0.3, RZ + 3 + lift * (0.2 + 0.8 * hash(q, 732))); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.6, IS * 0.08), 0, 7); ctx.fillStyle = `rgba(255,230,180,${0.6 * (1 - op)})`; ctx.fill(); } }   // dust as it opens
}
function topHis23(b, h, lift, t) {
  const base = STY23[3].base, T = [ip(b.x0, b.y0, h + lift), ip(b.x1, b.y0, h + lift), ip(b.x1, b.y1, h + lift), ip(b.x0, b.y1, h + lift)]; ipath(T); ctx.fillStyle = rgbk(base, 0.95 * 0.85); ctx.fill(); ctx.strokeStyle = 'rgba(6,8,14,0.9)'; ctx.lineWidth = Math.min(1.8, Math.max(0.4, IS * 0.03)); ctx.stroke();
  if (h >= 44.9) { ibox(b.x0 + 1, b.y0 + 1, h + lift, b.x0 + 3.2, b.y0 + 2.6, h + lift + 1.3, [86, 90, 100]); icyl(b.x1 - 2.4, b.y0 + 2.2, h + lift, 1.2, 3, [110, 78, 56]); }
}
// ---------------------------------------------------------------- his studio (room coordinates: u along x 0..9, w along y 0..6, z 0..3 above his floor)
function RP(u, w, z) { return ip(HB.x0 + u, HB.y0 + w, RZ + z); }
function rbox(u0, w0, z0, u1, w1, z1, col, o) { ibox(HB.x0 + u0, HB.y0 + w0, RZ + z0, HB.x0 + u1, HB.y0 + w1, RZ + z1, col, o); }
function rquad(pts, fill, st, lw) { ipath(pts.map(p => RP(p[0], p[1], p[2]))); ctx.fillStyle = fill; ctx.fill(); if (st) { ctx.strokeStyle = st; ctx.lineWidth = lw || Math.max(0.3, IS * 0.01); ctx.stroke(); } }
function addG(p, r, rgb, a) { if (a <= 0.002) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(p[0], p[1], r, r, 0, 0, 2 * PI); ctx.fill(); ctx.restore(); }
function room23(t, op) {
  const dim = 1 - 0.35 * clamp(sv('dim23', 0)), mon = clamp(sv('mon23', 0)), monRGB = mon > 0.5 ? '110,210,255' : '255,70,50', mw = 0.75 + 0.25 * Math.sin(t * 5.3) * Math.sin(t * 2.1);
  // the shell: floor, planks, rug, the two back walls with their cut tops, window, poster, calendar, shelf
  rquad([[0, 0, 0], [9, 0, 0], [9, 6, 0], [0, 6, 0]], rgbk([74, 56, 44], dim));
  ctx.strokeStyle = 'rgba(30,20,14,0.45)'; ctx.lineWidth = Math.max(0.3, IS * 0.008); ctx.beginPath(); for (let w = 0.3; w < 6; w += 0.3) { const a = RP(0, w, 0), b = RP(9, w, 0); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); } ctx.stroke();
  rquad([[2.3, 2.1, 0.005], [6.4, 2.1, 0.005], [6.4, 4.7, 0.005], [2.3, 4.7, 0.005]], rgbk([54, 46, 86], dim), 'rgba(10,8,20,0.6)');
  rquad([[2.55, 2.35, 0.006], [6.15, 2.35, 0.006], [6.15, 4.45, 0.006], [2.55, 4.45, 0.006]], 'rgba(0,0,0,0)', 'rgba(200,160,90,0.5)', Math.max(0.4, IS * 0.02));
  rquad([[0, 0, 0], [0, 6, 0], [0, 6, 3], [0, 0, 3]], rgbk([66, 74, 100], dim), 'rgba(8,10,16,0.8)');
  rquad([[0, 0, 0], [9, 0, 0], [9, 0, 3], [0, 0, 3]], rgbk([80, 86, 110], dim), 'rgba(8,10,16,0.8)');
  rbox(-0.25, -0.25, 3, 0, 6, 3.02, [60, 58, 58], { lw: 0.4 }); rbox(0, -0.25, 3, 9, 0, 3.02, [60, 58, 58], { lw: 0.4 });
  rbox(-0.25, 6, 0, 0, 6.02, 3, [60, 58, 58], { noT: true, lw: 0.4 }); rbox(9, -0.25, 0, 9.02, 0, 3, [60, 58, 58], { noT: true, lw: 0.4 });
  rquad([[0, 0, 0], [9, 0, 0], [9, 0, 0.12], [0, 0, 0.12]], rgbk([50, 52, 66], dim)); rquad([[0, 0, 0], [0, 6, 0], [0, 6, 0.12], [0, 0, 0.12]], rgbk([46, 48, 60], dim));
  window23(t); poster23(t, dim); calendar23(t, dim);
  rbox(0, 0.5, 1.92, 0.32, 2.2, 1.97, [92, 70, 52]);
  for (let q = 0; q < 9; q++) { const w0 = 0.6 + q * 0.13; rbox(0.04, w0, 1.97, 0.26, w0 + 0.1, 1.97 + 0.18 + 0.08 * hash(q, 761), [[150, 50, 50], [50, 90, 150], [200, 170, 60], [60, 120, 80]][q % 4], { lw: 0.3 }); }
  isph([HB.x0 + 0.16, HB.y0 + 1.95, RZ + 2.05], 0.05, [90, 150, 70], { lw: 0.3 });
  moonFloor23(t);
  // the furniture, painted back to front (isometric depth: u + w)
  const items = [], add = (u0, w0, u1, w1, fn) => items.push({ k: (u0 + u1 + w0 + w1) / 2, fn });
  add(0.15, 0.05, 1.75, 2.35, () => {
    rbox(0.15, 0.05, 0, 1.75, 0.15, 0.95, [80, 58, 44]); rbox(0.15, 0.15, 0, 1.75, 2.35, 0.35, [86, 62, 46]); rbox(0.2, 0.2, 0.35, 1.7, 2.3, 0.52, [196, 196, 210]);
    rbox(0.45, 0.25, 0.52, 1.45, 0.65, 0.64, [220, 222, 232], { lw: 0.35 });
    man23(t, true);
    const wk = clamp(sv('wake23', 0)); rbox(0.18, lerp(1.25, 1.55, wk), 0.52, 1.72, 2.32, 0.7, [64, 88, 136]); rquad([[0.18, 1.75, 0.701], [1.72, 1.75, 0.701], [1.72, 1.81, 0.701], [0.18, 1.81, 0.701]], 'rgba(220,200,140,0.5)');
    man23(t, false);
  });
  add(1.95, 0.15, 2.55, 0.75, () => { rbox(1.95, 0.15, 0, 2.55, 0.75, 0.55, [90, 66, 48]); rquad([[1.95, 0.75, 0.42], [2.55, 0.75, 0.42], [2.55, 0.75, 0.44], [1.95, 0.75, 0.44]], 'rgba(30,20,14,0.6)'); icyl(HB.x0 + 2.4, HB.y0 + 0.3, RZ + 0.55, 0.06, 0.25, [70, 70, 76]); icyl(HB.x0 + 2.4, HB.y0 + 0.3, RZ + 0.8, 0.12, 0.16, [210, 196, 160]); phone23(t); });
  add(4.4, 0.15, 7.4, 0.95, () => {
    rbox(4.4, 0.15, 0.72, 7.4, 0.95, 0.78, [96, 70, 50]);
    for (const [u, w] of [[4.48, 0.2], [7.3, 0.2], [4.48, 0.85], [7.3, 0.85]]) rbox(u, w, 0, u + 0.06, w + 0.06, 0.72, [40, 40, 44], { lw: 0.3 });
    rbox(5.68, 0.3, 0.78, 5.92, 0.5, 0.92, [30, 30, 34], { lw: 0.3 }); rbox(5.0, 0.45, 0.92, 6.6, 0.53, 1.78, [24, 24, 28]); monitor23(t, mon);
    rbox(5.2, 0.62, 0.78, 6.3, 0.84, 0.8, [40, 42, 48], { lw: 0.3 }); rbox(6.45, 0.66, 0.78, 6.58, 0.8, 0.81, [40, 42, 48], { lw: 0.3 });
    icyl(HB.x0 + 7.05, HB.y0 + 0.55, RZ + 0.78, 0.035, 0.12, [60, 160, 90]); icyl(HB.x0 + 7.18, HB.y0 + 0.7, RZ + 0.78, 0.035, 0.12, [200, 60, 60]);
    hourglass23r(t);
  });
  add(7.6, 0.2, 8.15, 0.95, () => { rbox(7.6, 0.2, 0, 8.15, 0.95, 0.95, [30, 32, 40]); rquad([[7.62, 0.95, 0.15], [8.12, 0.95, 0.15], [8.12, 0.95, 0.85], [7.62, 0.95, 0.85]], 'rgba(0,0,0,0)', `hsla(${(t * 60) % 360},90%,60%,0.9)`, Math.max(0.5, IS * 0.02)); addG(RP(7.9, 1.1, 0.5), 1.2 * IS, '200,90,255', 0.18); });
  add(5.45, 1.45, 6.05, 2.05, () => chair23(t));
  add(0.28, 5.33, 0.72, 5.77, () => { icyl(HB.x0 + 0.5, HB.y0 + 5.55, RZ, 0.22, 0.4, [150, 90, 60]); for (let q = 0; q < 7; q++) { const a = q / 7 * 2 * PI, p = [HB.x0 + 0.5 + Math.cos(a) * 0.2, HB.y0 + 5.55 + Math.sin(a) * 0.2, RZ + 0.75 + 0.25 * hash(q, 771)]; isph(p, 0.17, [50, 110, 60], { lw: 0.3 }); } });
  add(2.7, 2.75, 3.45, 3.35, () => { for (let q = 0; q < 3; q++) rbox(2.7 + q * 0.05, 2.75 - q * 0.03, q * 0.06, 3.3 + q * 0.05, 3.35 - q * 0.03, q * 0.06 + 0.055, [200, 170, 120], { lw: 0.3 }); });
  add(1.95, 2.55, 2.45, 3.05, () => { for (let q = 0; q < 4; q++) icyl(HB.x0 + 2.0 + 0.4 * hash(q, 781), HB.y0 + 2.6 + 0.4 * hash(q, 782), RZ, 0.035, 0.12, [[60, 160, 90], [200, 60, 60], [60, 90, 200], [220, 200, 60]][q]); });
  if (sv('holo23', 0) > 0.01) for (const p of holoPanels23()) add(p.u0, 3.2, p.u1, 4.1, () => holoPanel23(t, p));
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
  // lights (additive): monitor glow, moonbeam and dust, the beams from the headset to the panels
  addG(RP(5.8, 1.1, 1.2), 3.2 * Math.min(IS, 90), monRGB, (mon > 0.5 ? 0.26 : 0.3) * mw * dim);
  moonBeam23(t);
  if (sv('holo23', 0) > 0.01) holoBeams23(t);
}
function moonFloor23(t) {
  const d = [0.85, 0.1, -0.55], hit = (w, z) => { const s = z / 0.55; return [d[0] * s, w + d[1] * s, 0.01]; }, wd = 1 - 0.5 * clamp(sv('dim23', 0));
  const P0 = hit(2.95, 0.95), P1 = hit(5.15, 0.95), P2 = hit(5.15, 2.4), P3 = hit(2.95, 2.4);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ipath([P0, P1, P2, P3].map(p => RP(p[0], p[1], p[2]))); ctx.fillStyle = `rgba(150,170,230,${0.13 * wd})`; ctx.fill();
  const bars = [[3.95, 4.15], [2.95, 5.15]]; ctx.fillStyle = `rgba(0,0,0,${0.08 * wd})`; ctx.globalCompositeOperation = 'source-over';
  const m0 = hit(4.0, 0.95), m1 = hit(4.1, 0.95), m2 = hit(4.1, 2.4), m3 = hit(4.0, 2.4); ipath([m0, m1, m2, m3].map(p => RP(p[0], p[1], p[2]))); ctx.fill();          // the window bar's shadow
  ctx.restore();
}
function moonBeam23(t) {
  const d = [0.85, 0.1, -0.55], hit = (w, z) => { const s = z / 0.55; return [d[0] * s, w + d[1] * s, 0.01]; }, wd = 1 - 0.5 * clamp(sv('dim23', 0)), P0 = hit(2.95, 0.95), P2 = hit(5.15, 2.4), P3 = hit(2.95, 2.4);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  ipath([RP(0, 2.9, 2.45), RP(0, 5.2, 2.45), RP(P2[0], P2[1], 0), RP(P3[0], P3[1], 0)]); const a = RP(0, 4, 1.7), b = RP((P2[0] + P0[0]) / 2, 4.6, 0); const g = ctx.createLinearGradient(a[0], a[1], b[0], b[1]); g.addColorStop(0, `rgba(160,180,240,${0.07 * wd})`); g.addColorStop(1, 'rgba(160,180,240,0)'); ctx.fillStyle = g; ctx.fill();
  for (let k = 0; k < 26; k++) { const u = (t * 0.03 + hash(k, 821)) % 1, s = hash(k, 822), w = lerp(3, 5.1, hash(k, 823)), z = lerp(2.3, 0.4, s); const p = RP(d[0] * (2.45 - z) / 0.55 * 0.5 + 0.2 + 0.3 * Math.sin(t * 0.4 + k), w + 0.2 * Math.sin(t * 0.3 + k * 2), z + 0.3 * u); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.4, IS * 0.012), 0, 7); ctx.fillStyle = `rgba(220,230,255,${0.5 * Math.sin(u * PI) * wd})`; ctx.fill(); }
  ctx.restore();
}
function calendar23(t, dim) {                                                                    // on the back wall above the nightstand: 23 days crossed out, one by one (ST.cal23 0..1)
  const c = clamp(sv('cal23', 1));
  plane(RP(2.62, 0.012, 2.2), 'x', () => {                                                       // 84 x 96 cm
    ctx.fillStyle = rgbk([232, 228, 214], dim); ctx.fillRect(0, 0, 84, 96); ctx.fillStyle = rgbk([190, 50, 46], dim); ctx.fillRect(0, 0, 84, 16);
    ctx.fillStyle = '#2a2a2a'; ctx.beginPath(); ctx.arc(42, -2, 2.2, 0, 7); ctx.fill();
    ctx.font = '400 9px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#fff'; ctx.fillText('DAYS', 42, 8.5);
    for (let i = 0; i < 30; i++) { const col = i % 6, row = Math.floor(i / 6), x = 4 + col * 13, y = 20 + row * 15;
      ctx.strokeStyle = 'rgba(60,60,60,0.35)'; ctx.lineWidth = 0.6; ctx.strokeRect(x, y, 12, 14); ctx.font = '400 6px Anton'; ctx.fillStyle = 'rgba(40,40,40,0.8)'; ctx.textAlign = 'left'; ctx.fillText(String(i + 1), x + 1.5, y + 4.5);
      if (i < 23) { const u = clamp(c * 23 * 1.15 - i * 1.0), a = clamp(u * 2), b2 = clamp(u * 2 - 1); ctx.strokeStyle = '#c8201c'; ctx.lineWidth = 1.8; ctx.lineCap = 'round';
        if (a > 0) { ctx.beginPath(); ctx.moveTo(x + 2, y + 3); ctx.lineTo(x + 2 + 8 * a, y + 3 + 9 * a); ctx.stroke(); }
        if (b2 > 0) { ctx.beginPath(); ctx.moveTo(x + 10, y + 3); ctx.lineTo(x + 10 - 8 * b2, y + 3 + 9 * b2); ctx.stroke(); } }
    }
  });
  rquad([[2.62, 0.013, 1.24], [3.46, 0.013, 1.24], [3.46, 0.013, 2.2], [2.62, 0.013, 2.2]], 'rgba(0,0,0,0)', 'rgba(8,10,16,0.6)');
}
function hourglass23r(t) {                                                                     // the small golden hourglass on the desk: the top bulb shattered, sand spilled
  const cx = HB.x0 + 4.78, cy = HB.y0 + 0.6, z0 = RZ + 0.78, g = clamp(sv('hgglow23', 0.3)), gold = [214, 168, 70];
  addG(ip(cx, cy, z0 + 0.1), 0.28 * IS, '255,200,90', 0.12 * g + 0.03);
  // spilled sand: a low heap and grains on the desk, and three shards
  const heap = ip(cx + 0.09, cy + 0.07, z0); ctx.beginPath(); ctx.ellipse(heap[0], heap[1], 0.075 * IRS * IS, 0.075 * IRS * IS * 0.577, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(214,170,80,0.95)'; ctx.fill();
  const ht = ip(cx + 0.09, cy + 0.07, z0 + 0.02); ctx.beginPath(); ctx.moveTo(heap[0] - 0.075 * IRS * IS, heap[1]); ctx.quadraticCurveTo(ht[0], ht[1] - 0.01 * IS, heap[0] + 0.075 * IRS * IS, heap[1]); ctx.closePath(); ctx.fillStyle = '#e6c06a'; ctx.fill();
  for (let k = 0; k < 18; k++) { const p = ip(cx + 0.02 + 0.2 * hash(k, 861), cy - 0.05 + 0.25 * hash(k, 862), z0 + 0.001); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.3, IS * 0.0025), 0, 7); ctx.fillStyle = '#e0b860'; ctx.fill(); }
  for (let k = 0; k < 3; k++) { const p = ip(cx - 0.06 + 0.18 * hash(k, 864), cy + 0.1 + 0.08 * hash(k, 865), z0 + 0.001), s = IS * (0.012 + 0.01 * hash(k, 866)), a = hash(k, 867) * 6; ctx.beginPath(); ctx.moveTo(p[0] + Math.cos(a) * s, p[1] + Math.sin(a) * s * 0.6); ctx.lineTo(p[0] + Math.cos(a + 2.2) * s * 0.8, p[1] + Math.sin(a + 2.2) * s * 0.5); ctx.lineTo(p[0] + Math.cos(a + 4) * s * 0.6, p[1] + Math.sin(a + 4) * s * 0.4); ctx.closePath(); ctx.fillStyle = 'rgba(220,235,250,0.75)'; ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.lineWidth = Math.max(0.3, IS * 0.002); ctx.stroke(); }
  // base plate
  icyl(cx, cy, z0, 0.07, 0.014, gold, { lw: Math.max(0.3, IS * 0.002) });
  // the two bulbs as bodies of revolution (profile r(z)), the top one broken off with a jagged edge
  const prof = (za, zb, r0, neck, bottom) => { const pts = []; for (let i = 0; i <= 16; i++) { const s = i / 16, z = lerp(za, zb, s), r = bottom ? r0 * Math.pow(Math.sin(PI * (0.08 + 0.84 * s)), 0.7) * (1 - 0.86 * Math.pow(s, 3)) + neck * s : r0 * Math.pow(Math.sin(PI * (0.08 + 0.84 * s)), 0.7) * (1 - 0.86 * Math.pow(1 - s, 3)) + neck * (1 - s); pts.push([z, r]); } return pts; };
  const lo = prof(z0 + 0.014, z0 + 0.118, 0.055, 0.006, true), hi = prof(z0 + 0.118, z0 + 0.222, 0.055, 0.006, false);
  const side = (pts, sgn) => pts.map(([z, r]) => { const c = ip(cx, cy, z); return [c[0] + sgn * r * IRS * IS, c[1]]; });
  // sand inside the bottom bulb
  const sl = lo.filter(([z]) => z < z0 + 0.07), L = side(sl, -1), R = side(sl, 1).reverse(); ctx.beginPath(); L.concat(R).forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); ctx.fillStyle = '#d9b05a'; ctx.fill();
  const glass = (pts, cut) => { const Lp = side(pts, -1), Rp = side(pts, 1).reverse(); ctx.beginPath(); Lp.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); if (cut) { const n = 7, a = Lp[Lp.length - 1], b = Rp[0]; for (let k = 1; k < n; k++) { const u = k / n; ctx.lineTo(lerp(a[0], b[0], u), lerp(a[1], b[1], u) + (k % 2 ? -1 : 0.4) * IS * 0.022 * (0.5 + hash(k, 868))); } } Rp.forEach(p => ctx.lineTo(p[0], p[1])); ctx.closePath();
    ctx.fillStyle = 'rgba(190,220,240,0.22)'; ctx.fill(); ctx.strokeStyle = 'rgba(235,245,255,0.85)'; ctx.lineWidth = Math.max(0.4, IS * 0.0022); ctx.stroke();
    const hl = side(pts.slice(2, -3), -0.55); ctx.beginPath(); hl.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.strokeStyle = 'rgba(255,255,255,0.6)'; ctx.lineWidth = Math.max(0.4, IS * 0.004); ctx.stroke(); };
  glass(lo, false); glass(hi.slice(0, 7), true);
  { const c0 = ip(cx - 0.02, cy, z0 + 0.1), c1 = ip(cx + 0.012, cy, z0 + 0.075), c2 = ip(cx - 0.008, cy, z0 + 0.05); ctx.beginPath(); ctx.moveTo(c0[0], c0[1]); ctx.lineTo(c1[0], c1[1]); ctx.lineTo(c2[0], c2[1]); ctx.strokeStyle = 'rgba(255,255,255,0.85)'; ctx.lineWidth = Math.max(0.4, IS * 0.0018); ctx.stroke(); }
  for (let k = 0; k < 3; k++) { const a = PI * (0.25 + 0.25 * k), b0 = ip(cx + Math.cos(a) * 0.04, cy + Math.sin(a) * 0.02, z0 + 0.165), tp = ip(cx + Math.cos(a) * 0.05, cy + Math.sin(a) * 0.025, z0 + 0.2 + 0.012 * k), w2 = IS * 0.008; ctx.beginPath(); ctx.moveTo(b0[0] - w2, b0[1]); ctx.lineTo(tp[0], tp[1]); ctx.lineTo(b0[0] + w2, b0[1]); ctx.closePath(); ctx.fillStyle = 'rgba(215,235,250,0.55)'; ctx.fill(); ctx.strokeStyle = 'rgba(245,250,255,0.9)'; ctx.lineWidth = Math.max(0.3, IS * 0.0015); ctx.stroke(); }
  // three posts and the top plate (still standing), a crack line
  for (let k = 0; k < 3; k++) { const a = PI / 2 + k * 2 * PI / 3, x = cx + Math.cos(a) * 0.064, y = cy + Math.sin(a) * 0.064; line([ip(x, y, z0 + 0.012), ip(x, y, z0 + 0.226)], '#a8801e', Math.max(0.5, IS * 0.008)); line([ip(x, y, z0 + 0.012), ip(x, y, z0 + 0.226)], '#f0cc70', Math.max(0.3, IS * 0.003)); }
  icyl(cx, cy, z0 + 0.222, 0.07, 0.014, gold, { lw: Math.max(0.3, IS * 0.002) });
  const gl = 0.5 + 0.5 * Math.sin(t * 2.2); if (g > 0.5) { const s = ip(cx - 0.03, cy, z0 + 0.16); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,255,255,${0.8 * gl * g})`; ctx.lineWidth = Math.max(0.5, IS * 0.003); const r = IS * 0.03 * (0.6 + 0.4 * gl); ctx.beginPath(); ctx.moveTo(s[0] - r, s[1]); ctx.lineTo(s[0] + r, s[1]); ctx.moveTo(s[0], s[1] - r); ctx.lineTo(s[0], s[1] + r); ctx.stroke(); ctx.restore(); }
  if (g > 0.4) for (let k = 0; k < 8; k++) { const u = (t * 0.5 + hash(k, 871)) % 1, p = ip(cx + (hash(k, 872) - 0.5) * 0.14, cy + (hash(k, 873) - 0.5) * 0.14, z0 + 0.05 + u * 0.3); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.4, IS * 0.003), 0, 7); ctx.fillStyle = `rgba(255,220,120,${g * Math.sin(u * PI)})`; ctx.fill(); }
}
function phone23(t) {
  const ph = clamp(sv('phone23', 0)), bz = sv('buzz23', 0) > 0 ? 0.006 * Math.sin(t * 70) : 0, p0 = [2.02 + bz, 0.42, 0.55];
  rbox(p0[0], p0[1], p0[2], p0[0] + 0.17, p0[1] + 0.3, p0[2] + 0.012, [20, 20, 24], { lw: 0.3 });
  rquad([[p0[0] + 0.012, p0[1] + 0.012, 0.563], [p0[0] + 0.158, p0[1] + 0.012, 0.563], [p0[0] + 0.158, p0[1] + 0.288, 0.563], [p0[0] + 0.012, p0[1] + 0.288, 0.563]], ph > 0.02 ? `rgba(${130 + 60 * ph | 0},${180 + 40 * ph | 0},255,${0.35 + 0.65 * ph})` : '#050608');
  if (ph > 0.02) { addG(RP(p0[0] + 0.08, p0[1] + 0.15, 0.6), 0.9 * IS, '130,180,255', 0.35 * ph); const pr = RP(p0[0] + 0.085, p0[1] + 0.1, 0.564); ctx.beginPath(); ctx.ellipse(pr[0], pr[1], IS * 0.05, IS * 0.02, 0, 0, 2 * PI); ctx.fillStyle = `rgba(255,255,255,${0.8 * ph})`; ctx.fill(); }
}
// the two choices: holographic panels in front of the bed, built bottom-up from the headset in his hands; one lifts when it is named
function holoPanels23() { return [{ u0: 0.15, u1: 1.85, txt: 'RESTART', sub: 'BACK TO DAY 1', rgb: '255,212,59', k: clamp(sv('pickR23', 0)), m: clamp(sv('miniR23', 0)), d: 0 }, { u0: 2.15, u1: 3.85, txt: 'NEW GAME', sub: 'A NEW WORLD', rgb: '110,210,255', k: clamp(sv('pickN23', 0)), m: clamp(sv('miniN23', 0)), d: 0.15 }]; }
const HOLW = 3.25;
function holoGeo23(p) { const h = clamp(sv('holo23', 0)), a = eOutBack(clamp((h - p.d) / 0.6), 1.4), op = clamp((h - p.d) / 0.25), lift = -0.5 * (1 - a) + 0.22 * eOutBack(p.k, 1.6); return { a, op, z0: 0.8 + lift, z1: 1.8 + lift, h }; }
function holoPanel23(t, p) {
  const G = holoGeo23(p); if (G.op <= 0) return; const { z0, z1 } = G;
  ctx.save(); ctx.globalAlpha = G.op;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ipath([RP(p.u0, HOLW - 0.25, 0.012), RP(p.u1, HOLW - 0.25, 0.012), RP(p.u1, HOLW + 0.35, 0.012), RP(p.u0, HOLW + 0.35, 0.012)]); ctx.fillStyle = `rgba(${p.rgb},${0.07 + 0.14 * p.k})`; ctx.fill(); ctx.restore();
  const Q = [RP(p.u0, HOLW, z0), RP(p.u1, HOLW, z0), RP(p.u1, HOLW, z1), RP(p.u0, HOLW, z1)]; ipath(Q); ctx.fillStyle = `rgba(${p.rgb},${0.13 + 0.17 * p.k})`; ctx.fill(); ctx.strokeStyle = `rgba(${p.rgb},0.95)`; ctx.lineWidth = Math.max(0.6, IS * (0.02 + 0.015 * p.k)); ctx.stroke();
  glow16(RP((p.u0 + p.u1) / 2, HOLW, (z0 + z1) / 2), (0.9 + 0.6 * p.k) * IS, p.rgb, 0.16 + 0.3 * p.k);
  plane(RP(p.u0, HOLW, z1), 'x', () => {                                                        // 170 x 100 cm, text revealed with a mask (kinetic)
    const rev = eOutExpo(clamp((G.h - p.d - 0.2) / 0.4)); ctx.save(); ctx.beginPath(); ctx.rect(0, 0, 170, 100); ctx.clip();
    ctx.font = '400 34px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = `rgba(${p.rgb},1)`; ctx.fillText(p.txt, 85, 48 + 50 * (1 - rev));
    ctx.font = '400 13px Anton'; ctx.fillStyle = `rgba(255,255,255,${0.85 * rev})`; ctx.fillText(p.sub, 85, 72 + 40 * (1 - rev)); ctx.restore();
    for (let k = 0; k < 7; k++) { const y = ((t * 18 + k * 14) % 100); ctx.fillStyle = `rgba(${p.rgb},0.08)`; ctx.fillRect(0, y, 170, 1.2); }
  });
  if (p.m > 0.01) mini23(p, t);
  ctx.restore();
}
function holoBeams23(t) {
  const hs = holdPos23(); if (!hs) return; const hp = ip(...hs);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (const p of holoPanels23()) { const G = holoGeo23(p); if (G.op <= 0) continue; for (const c of [[p.u0, G.z0], [p.u1, G.z0], [p.u1, G.z1], [p.u0, G.z1]]) { const q = RP(c[0], HOLW, c[1]); const gr = ctx.createLinearGradient(hp[0], hp[1], q[0], q[1]); const bm = sv('beam23', 1); gr.addColorStop(0, `rgba(${p.rgb},${0.35 * G.op * bm})`); gr.addColorStop(1, `rgba(${p.rgb},${(0.08 + 0.1 * p.k) * G.op * bm})`); ctx.strokeStyle = gr; ctx.lineWidth = clamp(IS * 0.01, 0.4, 2.2); ctx.beginPath(); ctx.moveTo(hp[0], hp[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); } }
  ctx.restore();
}
function mini23(p, t) {                                                                         // tiny worlds standing on the floor in front of each panel
  const m = p.m, cu = (p.u0 + p.u1) / 2, cw = HOLW + 0.55;
  const disc = RP(cu, cw, 0.02), R = 0.42 * IS * IRS; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.ellipse(disc[0], disc[1], R, R * 0.577, 0, 0, 2 * PI); ctx.fillStyle = `rgba(${p.rgb},${0.18 * clamp(m * 3)})`; ctx.fill(); ctx.strokeStyle = `rgba(${p.rgb},${0.7 * clamp(m * 3)})`; ctx.lineWidth = Math.max(0.5, IS * 0.012); ctx.stroke(); ctx.restore();
  if (p.txt === 'RESTART') { const n = 7; for (let k = 0; k < n; k++) { const a = k / n * 2 * PI, r = k ? 0.24 : 0, x = HB.x0 + cu + Math.cos(a) * r, y = HB.y0 + cw + Math.sin(a) * r, g = eOutBack(clamp(m * 1.6 - k * 0.1), 1.6); if (g <= 0) continue; const s = k ? 0.06 : 0.09, zb = RZ + 0.02, zt = zb + s * 1.2 * g; ibox(x - s, y - s, zb, x + s, y + s, zt, k ? [200, 170, 120] : [150, 110, 80], { lw: 0.3 }); const tp = ip(x, y, zt + s * 0.9 * g); ctx.beginPath(); ctx.moveTo(...ip(x - s, y + s, zt)); ctx.lineTo(tp[0], tp[1]); ctx.lineTo(...ip(x + s, y - s, zt)); ctx.lineTo(...ip(x + s, y + s, zt)); ctx.closePath(); ctx.fillStyle = '#a04a30'; ctx.fill(); ctx.strokeStyle = 'rgba(8,10,16,0.6)'; ctx.lineWidth = 0.4; ctx.stroke(); } }
  else { const g = eOutBack(clamp(m * 1.3), 1.6); for (let k = 0; k < 5; k++) { const a = k / 5 * 2 * PI + 0.4, r = 0.18 + 0.08 * (k % 2), x = HB.x0 + cu + Math.cos(a) * r, y = HB.y0 + cw + Math.sin(a) * r, hh = (0.2 + 0.25 * hash(k, 881)) * g, b0 = ip(x, y, RZ + 0.02), tp = ip(x, y, RZ + 0.02 + hh), s = 0.07 * IS * IRS; ctx.beginPath(); ctx.moveTo(b0[0] - s, b0[1]); ctx.lineTo(tp[0], tp[1]); ctx.lineTo(b0[0] + s, b0[1]); ctx.closePath(); ctx.fillStyle = 'rgba(170,230,255,0.9)'; ctx.fill(); ctx.strokeStyle = 'rgba(230,250,255,0.9)'; ctx.lineWidth = Math.max(0.3, IS * 0.006); ctx.stroke(); }
    const pl = ip(HB.x0 + cu, HB.y0 + cw, RZ + 0.02 + 0.55 * g + 0.05 * Math.sin(t * 2)); ctx.beginPath(); ctx.arc(pl[0], pl[1], 0.09 * IS * IRS * g, 0, 7); ctx.fillStyle = '#e8f6ff'; ctx.fill(); glow16(pl, 0.3 * IS, '150,220,255', 0.5 * g); }
}
function window23(t) {
  const W = [[0, 2.9, 0.9], [0, 5.2, 0.9], [0, 5.2, 2.45], [0, 2.9, 2.45]].map(p => RP(p[0], p[1], p[2]));
  ctx.save(); ipath(W); ctx.clip();
  const c = [(W[0][0] + W[2][0]) / 2, (W[0][1] + W[2][1]) / 2], px = (c[0] - vw / 2) * 0.18, py = (c[1] - vh / 2) * 0.18, sz = 2.3 * IS;   // contents shift less than the frame: they are far away
  const g = ctx.createLinearGradient(0, c[1] - sz, 0, c[1] + sz); g.addColorStop(0, '#060a18'); g.addColorStop(1, '#1c2240'); ctx.fillStyle = g; ctx.fillRect(c[0] - sz * 2, c[1] - sz * 2, sz * 4, sz * 4);
  for (let k = 0; k < 30; k++) { ctx.beginPath(); ctx.arc(c[0] - px + (hash(k, 801) - 0.5) * sz * 1.8, c[1] - py + (hash(k, 802) - 0.7) * sz, Math.max(0.4, sz * 0.006), 0, 7); ctx.fillStyle = `rgba(255,255,255,${0.4 + 0.5 * hash(k, 803)})`; ctx.fill(); }
  const mx = c[0] - px - sz * 0.1, my = c[1] - py - sz * 0.22, mr = sz * 0.16; glow16([mx, my], mr * 3.2, '200,215,255', 0.5); ctx.beginPath(); ctx.arc(mx, my, mr, 0, 7); ctx.fillStyle = '#eef1f8'; ctx.fill();
  ctx.fillStyle = 'rgba(190,195,210,0.6)'; ctx.beginPath(); ctx.arc(mx + mr * 0.3, my - mr * 0.2, mr * 0.22, 0, 7); ctx.fill(); ctx.beginPath(); ctx.arc(mx - mr * 0.35, my + mr * 0.3, mr * 0.15, 0, 7); ctx.fill();
  const wg = clamp(sv('wing23', 0)); if (wg > 0.01 && wg < 0.99) { const x = mx - mr * 3.4 + mr * 6.8 * wg, y = my + mr * 0.35 - mr * 0.7 * wg, s = mr * 1.25, fl = Math.sin(t * 7.5), up = 0.55 * fl;
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.1); ctx.fillStyle = '#02030a';
    ctx.beginPath(); ctx.ellipse(0, 0, s * 0.42, s * 0.11, 0, 0, 2 * PI); ctx.fill();                                             // body
    ctx.beginPath(); ctx.moveTo(s * 0.35, -s * 0.04); ctx.quadraticCurveTo(s * 0.62, -s * 0.2, s * 0.78, -s * 0.12); ctx.lineTo(s * 0.92, -s * 0.1); ctx.lineTo(s * 0.8, -s * 0.03); ctx.quadraticCurveTo(s * 0.6, -s * 0.06, s * 0.38, s * 0.06); ctx.closePath(); ctx.fill();   // neck and head
    ctx.beginPath(); ctx.moveTo(-s * 0.38, -s * 0.03); ctx.quadraticCurveTo(-s * 0.8, s * 0.02, -s * 1.15, -s * 0.12); ctx.lineTo(-s * 1.25, -s * 0.06); ctx.lineTo(-s * 1.14, -s * 0.04); ctx.quadraticCurveTo(-s * 0.8, s * 0.1, -s * 0.36, s * 0.05); ctx.closePath(); ctx.fill();   // tail
    for (const [k, d] of [[1, 0], [0.8, 0.08]]) { ctx.beginPath(); ctx.moveTo(s * 0.12, -s * 0.05); ctx.quadraticCurveTo(s * 0.05 + d * s, -s * (0.55 + up * 0.6) * k, -s * 0.35 + d * s, -s * (0.95 * k + up * 0.9)); ctx.lineTo(-s * 0.3 + d * s, -s * (0.55 * k + up * 0.45)); ctx.lineTo(-s * 0.42 + d * s, -s * (0.5 * k + up * 0.3));
      ctx.lineTo(-s * 0.3 + d * s, -s * 0.2 * k); ctx.lineTo(-s * 0.2, -s * 0.05); ctx.closePath(); ctx.globalAlpha = k === 1 ? 1 : 0.85; ctx.fill(); }
    ctx.restore(); }
  for (let k = 0; k < 9; k++) { const bx = c[0] - px * 1.4 - sz * 0.9 + k * sz * 0.22, h = sz * (0.25 + 0.35 * hash(k, 811)); ctx.fillStyle = '#0a0f1e'; ctx.fillRect(bx, c[1] + sz * 0.6 - h, sz * 0.18, h + sz); for (let q = 0; q < 6; q++) if (hash(k * 9 + q, 812) < 0.5) { ctx.fillStyle = 'rgba(255,200,120,0.8)'; ctx.fillRect(bx + sz * 0.03 + (q % 2) * sz * 0.07, c[1] + sz * 0.6 - h + sz * 0.04 + Math.floor(q / 2) * sz * 0.07, sz * 0.03, sz * 0.03); } }
  ctx.restore();
  ctx.strokeStyle = 'rgba(210,205,195,0.95)'; ctx.lineWidth = Math.max(0.5, IS * 0.035); ipath(W); ctx.stroke(); const m1 = RP(0, 4.05, 0.9), m2 = RP(0, 4.05, 2.45), m3 = RP(0, 2.9, 1.7), m4 = RP(0, 5.2, 1.7); ctx.beginPath(); ctx.moveTo(m1[0], m1[1]); ctx.lineTo(m2[0], m2[1]); ctx.moveTo(m3[0], m3[1]); ctx.lineTo(m4[0], m4[1]); ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke();
  rbox(0, 2.8, 0.82, 0.16, 5.3, 0.9, [190, 186, 176], { lw: 0.3 });
  for (const [w0, w1] of [[2.55, 3.05], [5.05, 5.55]]) { const sw = 0.03 * Math.sin(t * 0.8 + w0); rquad([[0.02, w0, 0.35], [0.02, w1, 0.35], [0.02, w1 + sw, 2.65], [0.02, w0 + sw, 2.65]], 'rgba(120,60,70,0.95)', 'rgba(30,10,14,0.8)'); for (let q = 1; q < 4; q++) { const a = RP(0.02, lerp(w0, w1, q / 4), 0.35), b = RP(0.02, lerp(w0, w1, q / 4) + sw, 2.65); line([a, b], 'rgba(60,24,30,0.6)', Math.max(0.3, IS * 0.01)); } }
}
function poster23(t, dim) {
  const o = RP(5.0, 0.01, 2.85);
  plane(o, 'x', () => {                                                                        // 180 x 90 cm, units in cm, y down
    ctx.fillStyle = rgbk([18, 40, 26], dim); ctx.fillRect(0, 0, 180, 90); ctx.strokeStyle = '#c9a54a'; ctx.lineWidth = 3; ctx.strokeRect(3, 3, 174, 84);
    ctx.save(); ctx.translate(48, 47); ctx.scale(1, 0.62); for (let r = 34; r > 4; r -= 7) { ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.strokeStyle = r % 2 ? 'rgba(120,180,90,0.9)' : 'rgba(200,150,80,0.9)'; ctx.lineWidth = 3; ctx.stroke(); } ctx.restore();
    ctx.font = '400 21px Anton'; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = '#ffd43b'; ctx.fillText('INFINITE', 92, 44); ctx.fillStyle = '#fff'; ctx.fillText('WOOD', 92, 68);
    ctx.font = '400 9px Anton'; ctx.fillStyle = 'rgba(255,255,255,0.7)'; ctx.fillText('1 FOLLOWER = 1 HOUSE', 92, 82);
  });
  rquad([[5.0, 0.012, 1.95], [6.8, 0.012, 1.95], [6.8, 0.012, 2.85], [5.0, 0.012, 2.85]], 'rgba(0,0,0,0)', 'rgba(8,10,16,0.8)');
}
function monitor23(t, mon) {                                                                   // the screen is the +y face of the monitor: 160 x 86 cm
  const o = RP(5.0, 0.53, 1.78);
  plane(o, 'x', () => {
    if (mon < 0.5) { const g = ctx.createLinearGradient(0, 0, 0, 86); g.addColorStop(0, '#3a0806'); g.addColorStop(1, '#120202'); ctx.fillStyle = g; ctx.fillRect(4, 4, 152, 78);
      ctx.save(); ctx.translate(80, 52); ctx.scale(1, 0.55); for (let r = 26; r > 4; r -= 6) { ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.strokeStyle = `rgba(255,${120 + r * 3},40,0.8)`; ctx.lineWidth = 2.5; ctx.stroke(); } ctx.restore();
      for (let k = 0; k < 14; k++) { const x = 30 + 100 * hash(k, 841), y = 50 + 20 * hash(k, 842), f = 4 + 4 * Math.sin(t * 9 + k); ctx.beginPath(); ctx.moveTo(x - 2, y); ctx.lineTo(x, y - f); ctx.lineTo(x + 2, y); ctx.fillStyle = 'rgba(255,170,40,0.9)'; ctx.fill(); }
      ctx.font = '400 20px Anton'; ctx.textAlign = 'center'; ctx.fillStyle = `rgba(255,80,60,${0.75 + 0.25 * Math.sin(t * 4)})`; ctx.fillText('GAME OVER', 80, 30); }
    else { ctx.fillStyle = '#04070c'; ctx.fillRect(4, 4, 152, 78); ctx.font = '400 11px Anton'; ctx.textAlign = 'center'; ctx.fillStyle = '#fff'; ctx.fillText('INFINITE WOOD', 80, 20);
      for (const [k, txt, c] of [[0, 'RESTART', '255,212,59'], [1, 'NEW GAME', '110,210,255']]) { const y = 30 + k * 24, p = k ? sv('pickN23', 0) : sv('pickR23', 0); ctx.fillStyle = `rgba(${c},${0.18 + 0.4 * p})`; ctx.fillRect(40, y, 80, 18); ctx.strokeStyle = `rgba(${c},1)`; ctx.lineWidth = 1.5; ctx.strokeRect(40, y, 80, 18); ctx.fillStyle = `rgba(${c},1)`; ctx.fillText(txt, 80, y + 14); } }
    ctx.strokeStyle = '#0a0a0c'; ctx.lineWidth = 6; ctx.strokeRect(1, 1, 158, 84);
  });
}
function chair23(t) {
  const c = [5.75, 1.75]; for (let k = 0; k < 5; k++) { const a = k / 5 * 2 * PI, p0 = RP(c[0], c[1], 0.08), p1 = RP(c[0] + Math.cos(a) * 0.32, c[1] + Math.sin(a) * 0.32, 0.03); line([p0, p1], '#222', Math.max(0.5, IS * 0.03)); }
  line([RP(c[0], c[1], 0.08), RP(c[0], c[1], 0.45)], '#333', Math.max(0.6, IS * 0.04));
  rbox(c[0] - 0.28, c[1] - 0.26, 0.45, c[0] + 0.28, c[1] + 0.26, 0.55, [40, 40, 46]); rbox(c[0] - 0.27, c[1] + 0.2, 0.55, c[0] + 0.27, c[1] + 0.3, 1.25, [40, 40, 46]);
  rquad([[c[0] - 0.2, c[1] + 0.2, 0.75], [c[0] + 0.2, c[1] + 0.2, 0.75], [c[0] + 0.2, c[1] + 0.2, 1.15], [c[0] - 0.2, c[1] + 0.2, 1.15]], 'rgba(200,40,50,0.85)');
  rbox(c[0] - 0.3, c[1] - 0.1, 0.6, c[0] + 0.25, c[1] + 0.18, 0.66, [90, 96, 120], { lw: 0.3 });              // a hoodie thrown on the chair
}
// the man: hips on the bed; torso swings from lying (towards the pillow) to sitting up; the headset goes from his face to his hands
function pose23() {
  const wk = clamp(sv('wake23', 0)), hold = clamp(sv('hold23', 0)), rise = eInOut3(clamp((wk - 0.25) / 0.75)), don = eInOut3(clamp(sv('don23', 0))), off = clamp(wk / 0.35) * (1 - don);
  const H = [HB.x0 + 0.95, HB.y0 + 1.45, RZ + 0.62];
  const dL = [0, -1, 0], dS = [0, -0.18, 1], d0 = [lerp(dL[0], dS[0], rise), lerp(dL[1], dS[1], rise), lerp(dL[2], dS[2], rise)], dn = Math.hypot(d0[0], d0[1], d0[2]), dir = d0.map(v => v / dn);
  const nrm = [0, dir[2], -dir[1]], nn = Math.hypot(...nrm) || 1, n = nrm.map(v => v / nn);
  const at = (s, nOff, uOff) => [H[0] + dir[0] * s + n[0] * (nOff || 0) + (uOff || 0), H[1] + dir[1] * s + n[1] * (nOff || 0), H[2] + dir[2] * s + n[2] * (nOff || 0)];
  const handRest = [[H[0] - 0.24, H[1] + 0.05, H[2] + 0.06], [H[0] + 0.24, H[1] + 0.05, H[2] + 0.06]];
  const handHead = [at(0.86, 0.12, -0.12), at(0.86, 0.12, 0.12)], gripX = 0.11 + 0.075 * clamp(sv('grip23', 0)), handHold = [at(0.3 + 0.12 * hold, 0.32 + 0.1 * hold, -gripX), at(0.3 + 0.12 * hold, 0.32 + 0.1 * hold, gripX)];
  const pull = Math.sin(clamp(wk / 0.5) * PI);
  const hands = [0, 1].map(i => { const a = handRest[i], b = handHead[i], c = handHold[i], u = clamp(wk / 0.25), v = clamp((wk - 0.25) / 0.5); const h0 = v > 0 ? [lerp(b[0], c[0], v), lerp(b[1], c[1], v), lerp(b[2], c[2], v)] : [lerp(a[0], b[0], u * pull), lerp(a[1], b[1], u * pull), lerp(a[2], b[2], u * pull)]; return don > 0 ? [lerp(h0[0], b[0], don), lerp(h0[1], b[1], don), lerp(h0[2], b[2], don)] : h0; });
  const hc = [(hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2 + 0.04, (hands[0][2] + hands[1][2]) / 2 + 0.04], face = at(0.8, 0.1), m = clamp((off - 0.5) * 2);
  const hsPos = off < 0.5 ? face : [lerp(face[0], hc[0], m), lerp(face[1], hc[1], m), lerp(face[2], hc[2], m)];
  const th = -0.62 * (1 - rise), dxn = [dir[1] * n[2] - dir[2] * n[1], dir[2] * n[0] - dir[0] * n[2], dir[0] * n[1] - dir[1] * n[0]], fn = [0, 1, 2].map(i => n[i] * Math.cos(th) + dxn[i] * Math.sin(th));
  const side = [dir[1] * fn[2] - dir[2] * fn[1], dir[2] * fn[0] - dir[0] * fn[2], dir[0] * fn[1] - dir[1] * fn[0]];
  const head = at(0.8, 0.02), faceP = [head[0] + fn[0] * 0.1 + dir[0] * 0.02, head[1] + fn[1] * 0.1 + dir[1] * 0.02, head[2] + fn[2] * 0.1 + dir[2] * 0.02];
  const hsP = off < 0.5 ? faceP : [lerp(faceP[0], hc[0], m), lerp(faceP[1], hc[1], m), lerp(faceP[2], hc[2], m)];
  return { wk, hold, rise, off, H, dir, n, fn, side, head, at, hands, hsPos: hsP };
}
function holdPos23() { const P = pose23(); return P.off >= 0.5 ? P.hsPos : null; }
function man23(t, under) {
  if (under === false) return;
  const { wk, hold, off, dir, n, fn, side, head, at, hands, hsPos } = pose23();
  const hood = [62, 72, 104], skin = [214, 170, 136];
  obox(at(0.31), dir.map(v => v * 0.31), [0.2, 0, 0], n.map(v => v * 0.1), hood);
  const look = sv('look23', 0);
  const shoulders = [at(0.52, 0, -0.22), at(0.52, 0, 0.22)], armW = Math.max(1, 0.085 * IS * IRS);
  const drawArm = i => { const s = ip(...shoulders[i]), hd = ip(...hands[i]), el = ip((shoulders[i][0] + hands[i][0]) / 2 + (i ? 0.06 : -0.06), (shoulders[i][1] + hands[i][1]) / 2 + 0.05, (shoulders[i][2] + hands[i][2]) / 2 - 0.06);
    ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(s[0], s[1]); ctx.lineTo(el[0], el[1]); ctx.lineTo(hd[0], hd[1]); ctx.strokeStyle = 'rgba(8,10,16,0.85)'; ctx.lineWidth = armW + Math.max(0.6, IS * 0.02); ctx.stroke(); ctx.strokeStyle = rgbk(hood, 0.9); ctx.lineWidth = armW; ctx.stroke();
    ctx.beginPath(); ctx.arc(hd[0], hd[1], armW * 0.55, 0, 7); ctx.fillStyle = rgbk(skin, 1); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,16,0.7)'; ctx.lineWidth = Math.max(0.4, IS * 0.01); ctx.stroke(); };
  const front = off >= 0.5;                                                                        // arms in front of the chest once the headset is off
  if (!front) { drawArm(0); drawArm(1); }
  const [hp, hr] = isph(head, 0.115, skin);
  const hair = ip(head[0] - fn[0] * 0.04 + dir[0] * 0.02, head[1] - fn[1] * 0.05 + dir[1] * 0.02, head[2] - fn[2] * 0.05 + dir[2] * 0.03);
  ctx.beginPath(); ctx.arc(hair[0], hair[1], hr * 0.92, 0, 7); ctx.fillStyle = '#2a1c14'; ctx.fill(); ctx.save(); ctx.beginPath(); ctx.arc(hp[0], hp[1], hr, 0, 7); ctx.clip();
  const fc = ip(head[0] + fn[0] * 0.09 + look * 0.03, head[1] + fn[1] * 0.09, head[2] + fn[2] * 0.09);
  ctx.beginPath(); ctx.arc(fc[0], fc[1], hr * 0.78, 0, 7); ctx.fillStyle = rgbk(skin, 1.02); ctx.fill(); ctx.restore();
  const eyeOpen = 1 - clamp(sv('blink23', 0));
  for (const s of [-1, 1]) { const e = ip(head[0] + fn[0] * 0.11 + side[0] * s * 0.045 + look * 0.02 + dir[0] * 0.02, head[1] + fn[1] * 0.11 + side[1] * s * 0.045 + dir[1] * 0.02, head[2] + fn[2] * 0.11 + side[2] * s * 0.045 + dir[2] * 0.02);
    if (eyeOpen > 0.15) { ctx.beginPath(); ctx.ellipse(e[0], e[1], hr * 0.13, hr * 0.13 * eyeOpen, 0, 0, 2 * PI); ctx.fillStyle = '#16100c'; ctx.fill(); ctx.beginPath(); ctx.arc(e[0] - hr * 0.04, e[1] - hr * 0.04, hr * 0.04, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.fill(); }
    else line([[e[0] - hr * 0.13, e[1]], [e[0] + hr * 0.13, e[1]]], '#16100c', Math.max(0.5, IS * 0.006)); }
  const mo = ip(head[0] + fn[0] * 0.11 - dir[0] * 0.05, head[1] + fn[1] * 0.11 - dir[1] * 0.05, head[2] + fn[2] * 0.11 - dir[2] * 0.05); line([[mo[0] - hr * 0.15, mo[1]], [mo[0] + hr * 0.15, mo[1] + hr * 0.02]], '#5a3024', Math.max(0.5, IS * 0.006));
  // the headset: on his face (strap over the head), then in his hands; its visor: cyan in the game, red at GAME OVER (ST.visor23), cyan again when it projects
  const hsN = off < 0.5 ? fn : [0, 1, 0], hsD = off < 0.5 ? dir : [0, 0, 1], hsS = off < 0.5 ? side : [1, 0, 0];
  if (off < 0.5) { const a = ip(head[0] + side[0] * 0.118 + fn[0] * 0.05, head[1] + side[1] * 0.118 + fn[1] * 0.05, head[2] + side[2] * 0.118 + fn[2] * 0.05), b = ip(head[0] - side[0] * 0.118 + fn[0] * 0.05, head[1] - side[1] * 0.118 + fn[1] * 0.05, head[2] - side[2] * 0.118 + fn[2] * 0.05), c = ip(head[0] - fn[0] * 0.16 + dir[0] * 0.09, head[1] - fn[1] * 0.16 + dir[1] * 0.09, head[2] - fn[2] * 0.16 + dir[2] * 0.09);
    ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(c[0], c[1], b[0], b[1]); ctx.strokeStyle = '#2a2c34'; ctx.lineWidth = Math.max(0.8, IS * 0.03); ctx.lineCap = 'round'; ctx.stroke(); }
  obox(hsPos, hsS.map(v => v * 0.112), hsD.map(v => v * 0.05), hsN.map(v => v * 0.05), [235, 236, 242]);
  const vr = clamp(sv('visor23', 0)), pul = 0.6 + 0.4 * Math.sin(t * 3.4), vg = off < 0.5 ? pul : 0.35 + 0.65 * clamp(sv('holo23', 0) + hold * 0.5);
  const rgb = off < 0.5 && vr > 0.5 ? [255, 70, 50] : [40, 210, 255], vf = [hsPos[0] + hsN[0] * 0.051, hsPos[1] + hsN[1] * 0.051, hsPos[2] + hsN[2] * 0.051], vp = ip(...vf);
  const q = [[1, 1], [1, -1], [-1, -1], [-1, 1]].map(([a, b]) => ip(vf[0] + a * hsS[0] * 0.1 + b * hsD[0] * 0.04, vf[1] + a * hsS[1] * 0.1 + b * hsD[1] * 0.04, vf[2] + a * hsS[2] * 0.1 + b * hsD[2] * 0.04)); ipath(q); ctx.fillStyle = `rgba(${rgb[0]},${rgb[1] * (0.85 + 0.15 * vg) | 0},${rgb[2]},${0.75 + 0.25 * vg})`; ctx.fill();
  addG(vp, Math.max(6, (off < 0.5 ? 0.9 : 0.6) * IS), rgb.join(','), 0.45 * vg * sv('vglow23', 1));
  const gb = clamp(sv('gob23', 0)); if (gb > 0.02) { ipath(q); ctx.fillStyle = `rgba(4,10,22,${0.88 * gb})`; ctx.fill(); } if (gb > 0.02) for (const sg of [-1, 1]) { const e = ip(vf[0] + sg * hsS[0] * 0.05, vf[1] + sg * hsS[1] * 0.05, vf[2] + sg * hsS[2] * 0.05), r = Math.max(1.2, IS * 0.03);                         // two goblin eyes in the visor
    ctx.save(); ctx.translate(e[0], e[1]); ctx.rotate(sg * 0.35 - 0.5); ctx.scale(1, eOutBack(gb, 2)); ctx.beginPath(); ctx.ellipse(0, 0, r * 1.25, r, 0, 0, 2 * PI); ctx.fillStyle = '#ffd83a'; ctx.fill(); ctx.strokeStyle = '#1a1206'; ctx.lineWidth = Math.max(0.5, IS * 0.004); ctx.stroke(); ctx.beginPath(); ctx.ellipse(0, 0, r * 0.22, r * 0.8, 0, 0, 2 * PI); ctx.fillStyle = '#1a1206'; ctx.fill(); ctx.restore(); addG(e, r * 6, '255,214,60', 0.6 * gb); }
  if (front) { drawArm(0); drawArm(1); }
}

// the floating notification above his phone: an iso card lifted along Z; the text stays readable (screen space)
function note23(t) {
  const n = clamp(sv('note23', 0)); if (n <= 0.01) return; const lift = eOutBack(clamp(n * 3.2), 1.3), a = clamp(n * 8);
  const anc = RP(2.1, 0.57, 0.6), p = RP(2.1, 0.57, 0.62 + 0.75 * lift);
  ctx.save(); ctx.globalAlpha = a; ctx.setLineDash([3, 3]); line([anc, p], 'rgba(150,200,255,0.8)', 1.2); ctx.setLineDash([]);
  const W = 300, H = 78, x = p[0] - W / 2, y = p[1] - H - 8; ctx.beginPath(); ctx.roundRect(x, y, W, H, 16); ctx.fillStyle = 'rgba(14,18,28,0.94)'; ctx.fill(); ctx.strokeStyle = 'rgba(150,200,255,0.9)'; ctx.lineWidth = 1.5; ctx.stroke();
  ctx.beginPath(); ctx.arc(x + 38, y + H / 2, 21, 0, 7); ctx.fillStyle = '#4cd964'; ctx.fill(); ctx.fillStyle = '#0a0a0a'; ctx.beginPath(); ctx.moveTo(x + 26, y + H / 2 + 2); ctx.lineTo(x + 38, y + H / 2 - 11); ctx.lineTo(x + 50, y + H / 2 + 2); ctx.closePath(); ctx.fill(); ctx.fillRect(x + 30, y + H / 2 + 2, 16, 10);
  const rev = eOutExpo(clamp((n - 0.1) / 0.25)); ctx.save(); ctx.beginPath(); ctx.rect(x + 68, y + 6, W - 78, H - 12); ctx.clip();
  ctx.font = '400 17px Anton'; ctx.textAlign = 'left'; ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.fillText('INFINITE WOOD \u00b7 NOW', x + 72, y + 30 + 26 * (1 - rev));
  const cnt = Math.round(23090 * eOut3(clamp((n - 0.12) / 0.7))); ctx.font = '400 27px Anton'; ctx.fillStyle = '#ffd43b'; ctx.fillText(cnt.toLocaleString('en-US') + ' FOLLOWERS', x + 72, y + 62 + 26 * (1 - rev));
  ctx.restore(); ctx.restore();
}
// ---------------------------------------------------------------- ground: blocks, sidewalks, parks, streets, markings, lamp pools; trees, lamps, cars
function ground23(t, C) {
  const g = sv('grid23', 1), b = sv('build23', 1), L = sv('lights23', 1);
  ctx.fillStyle = '#0b0f18'; ctx.fillRect(0, 0, vw, vh);
  for (const bl of C.blocks) { const a = clamp((b - bl.d / C.maxD * 0.62) / 0.12); if (a <= 0) continue; const q = [ip(bl.x0, bl.y0, 0), ip(bl.x1, bl.y0, 0), ip(bl.x1, bl.y1, 0), ip(bl.x0, bl.y1, 0)];
    if (Math.max(q[0][0], q[1][0], q[2][0], q[3][0]) < 0 || Math.min(q[0][0], q[1][0], q[2][0], q[3][0]) > vw || Math.max(q[0][1], q[1][1], q[2][1], q[3][1]) < 0 || Math.min(q[0][1], q[1][1], q[2][1], q[3][1]) > vh) continue;
    ctx.globalAlpha = a; ipath(q); ctx.fillStyle = '#1a2030'; ctx.fill(); const q2 = [ip(bl.x0 + 2, bl.y0 + 2, 0), ip(bl.x1 - 2, bl.y0 + 2, 0), ip(bl.x1 - 2, bl.y1 - 2, 0), ip(bl.x0 + 2, bl.y1 - 2, 0)]; ipath(q2); ctx.fillStyle = '#121824'; ctx.fill(); }
  for (const pk of C.parks) { const a = clamp((b - Math.hypot((pk.x0 + pk.x1) / 2, (pk.y0 + pk.y1) / 2) / C.maxD * 0.62) / 0.12); if (a <= 0) continue; ctx.globalAlpha = a; ipath([ip(pk.x0, pk.y0, 0), ip(pk.x1, pk.y0, 0), ip(pk.x1, pk.y1, 0), ip(pk.x0, pk.y1, 0)]); ctx.fillStyle = '#10241a'; ctx.fill(); }
  ctx.globalAlpha = 1;
  // lane markings and crosswalks
  const mk = clamp((b - 0.3) / 0.3); if (mk > 0) { ctx.save(); ctx.globalAlpha = mk; ctx.setLineDash([Math.max(2, 3 * IS), Math.max(2, 4 * IS)]); ctx.strokeStyle = 'rgba(220,200,120,0.45)'; ctx.lineWidth = Math.max(0.4, IS * 0.15); ctx.beginPath();
    for (let i = -NBX - 1; i <= NBX; i++) { const s = i * PB + 17, a0 = ip(s, -1000, 0), a1 = ip(s, 1000, 0), b0 = ip(-1000, s, 0), b1 = ip(1000, s, 0); ctx.moveTo(a0[0], a0[1]); ctx.lineTo(a1[0], a1[1]); ctx.moveTo(b0[0], b0[1]); ctx.lineTo(b1[0], b1[1]); } ctx.stroke(); ctx.restore(); }
  // the street grid drawing itself on (glowing lines from his building outward)
  if (g > 0.001 && b < 1) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = clamp(1 - b * 1.4); const len = 1000 * eOut3(g);
    for (let i = -NBX - 1; i <= NBX; i++) { const s = i * PB + 17, near = Math.abs(s) / 400, l2 = Math.max(0, len - Math.abs(s) * 0.8); if (l2 <= 0) continue;
      for (const [p0, p1] of [[ip(s, -l2, 0), ip(s, l2, 0)], [ip(-l2, s, 0), ip(l2, s, 0)]]) { ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.strokeStyle = 'rgba(90,200,255,0.25)'; ctx.lineWidth = Math.max(2, IS * 3); ctx.stroke(); ctx.strokeStyle = 'rgba(200,240,255,0.9)'; ctx.lineWidth = Math.max(0.8, IS * 0.6); ctx.stroke(); } }
    ctx.restore(); }
  // light pools under the lamps
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (const lp of C.lamps) { const on = clamp((L - lp.d / C.maxD * 0.55) / 0.1); if (on <= 0) continue; const p = ip(lp.x, lp.y, 0); if (!onScreen(p, 60)) continue; const r = 9 * IS * IRS; const gg = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); gg.addColorStop(0, `rgba(255,190,110,${0.3 * on})`); gg.addColorStop(1, 'rgba(255,190,110,0)'); ctx.fillStyle = gg; ctx.beginPath(); ctx.ellipse(p[0], p[1], r, r * 0.577, 0, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
}
function car23(c, t, C) {
  const L = sv('lights23', 1); if (L < 0.35) return null; const len = 2000, s = (((c.ph + c.dir * c.v * t) % len) + len) % len - len / 2;
  const x = c.alongX ? s : c.line + c.lane, y = c.alongX ? c.line + c.lane : s; return { x, y, z: (x + y), draw: () => {
    const hl = c.alongX ? 2.2 : 0.95, hw = c.alongX ? 0.95 : 2.2; ibox(x - hl, y - hw, 0.25, x + hl, y + hw, 1.1, c.col, { lw: Math.max(0.3, IS * 0.02) }); ibox(x - hl * 0.55, y - hw * 0.55, 1.1, x + hl * 0.45, y + hw * 0.45, 1.6, [40, 50, 70], { lw: Math.max(0.3, IS * 0.02) });
    const fx = c.alongX ? x + c.dir * 2.3 : x, fy = c.alongX ? y : y + c.dir * 2.3, bx = c.alongX ? x - c.dir * 2.3 : x, by = c.alongX ? y : y - c.dir * 2.3;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const f = ip(fx, fy, 0.7), b = ip(bx, by, 0.7), cone = ip(c.alongX ? x + c.dir * 9 : x, c.alongX ? y : y + c.dir * 9, 0);
    const g = ctx.createRadialGradient(cone[0], cone[1], 0, cone[0], cone[1], 7 * IS); g.addColorStop(0, 'rgba(255,240,200,0.22)'); g.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(cone[0], cone[1], 7 * IS, 4 * IS, 0, 0, 2 * PI); ctx.fill();
    ctx.beginPath(); ctx.arc(f[0], f[1], Math.max(0.8, IS * 0.45), 0, 7); ctx.fillStyle = 'rgba(255,250,230,1)'; ctx.fill(); ctx.beginPath(); ctx.arc(b[0], b[1], Math.max(0.7, IS * 0.35), 0, 7); ctx.fillStyle = 'rgba(255,40,40,0.9)'; ctx.fill(); ctx.restore(); } };
}
function lamp23(lp, t, C) { return { x: lp.x, y: lp.y, z: lp.x + lp.y, draw: () => { const L = sv('lights23', 1), on = clamp((L - lp.d / C.maxD * 0.55) / 0.1), b = ip(lp.x, lp.y, 0), h = ip(lp.x, lp.y, 6); line([b, h], '#3a3f50', Math.max(0.5, IS * 0.18)); ctx.beginPath(); ctx.arc(h[0], h[1], Math.max(0.8, IS * 0.4), 0, 7); ctx.fillStyle = on > 0.1 ? '#ffe2a8' : '#555'; ctx.fill(); if (on > 0.1) glow16(h, Math.max(3, IS * 3), '255,200,120', 0.55 * on); } }; }
function tree23(tr, t, C) { return { x: tr.x, y: tr.y, z: tr.x + tr.y, draw: () => { const a = clamp((sv('build23', 1) - tr.d / C.maxD * 0.62) / 0.15); if (a <= 0) return; const r = tr.r * eOutBack(a, 1.4); const b = ip(tr.x, tr.y, 0), m = ip(tr.x, tr.y, r * 1.2); line([b, m], '#3a2a1c', Math.max(0.5, IS * 0.25)); isph([tr.x, tr.y, r * 1.6], r, [34, 74, 46], { lw: Math.max(0.3, IS * 0.02) }); } }; }
// ---------------------------------------------------------------- frame
function renderReal23(t) {
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  if (sv('black23', 0) > 0.99 && sv('grid23', 0) <= 0.001) { ctx.fillStyle = '#000'; ctx.fillRect(0, 0, vw, vh); post23(t); return; }
  IS = cam.z; ICX = cam.x; ICY = cam.y; ICZ = sv('icz23', 0);
  const C = city23();
  ground23(t, C);
  if (sv('build23', 1) > 0.001) {
    const items = [];
    for (const b of C.blds) items.push({ z: (b.x0 + b.x1 + b.y0 + b.y1) / 2, draw: () => drawBld23(b, t) });
    for (const tr of C.trees) { const p = ip(tr.x, tr.y, 0); if (onScreen(p, 60)) items.push(tree23(tr, t, C)); }
    for (const lp of C.lamps) { const p = ip(lp.x, lp.y, 0); if (onScreen(p, 40)) items.push(lamp23(lp, t, C)); }
    for (const c of C.cars) { const it = car23(c, t, C); if (it && onScreen(ip(it.x, it.y, 0), 40)) items.push(it); }
    items.sort((a, b) => a.z - b.z); for (const it of items) it.draw();
  }
  note23(t);
  const fog = ctx.createLinearGradient(0, 0, 0, vh * 0.5); fog.addColorStop(0, 'rgba(18,24,48,0.55)'); fog.addColorStop(1, 'rgba(18,24,48,0)'); ctx.fillStyle = fog; ctx.fillRect(0, 0, vw, vh * 0.5);
  const bk = sv('black23', 0); if (bk > 0.001) { ctx.fillStyle = `rgba(0,0,0,${bk})`; ctx.fillRect(0, 0, vw, vh); }
  post23(t);
}
