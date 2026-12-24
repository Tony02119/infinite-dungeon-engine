// ---------------------------------------------------------------- Infinite Sea (19 Dec 2026): the new game after the dungeon.
// The endless sea, cut open like the dungeon: a block of water (x in [X0, 0], y in [Y0, 0], the surface at z = 0, the sand below ZB + SED),
// the old ship on it, the Kraken under it. Ship frame: u along the ship (bow to the right of the screen), v across (towards the viewer), h up.
// Keys: sea (1 = this renderer), seaSun (0 midday .. 1 sunset), seaSwell, krA krX krY krZ krS krPose (0 swims, 1 upright) krDir krEye krLook krSw (swim phase speed),
//   shA (the ship), nmA (the names on the hull), bpA (the blueprints of the builds), zsA zsU zsV zsF zsLand zsSit zsFear zsLook zsLooky zsWheel zsMouth,
//   eyA (the eye out of the water), eyU eyV eyS eyLook eyBlink eySpl, keyG (the keyhole in its pupil), tnA (the arm rises and coils), tnOff (it lets go), seaTilt,
//   seaDim (the depths), seaShake, lanA (the lantern)
const SEA = { X0: -110, Y0: -110, ZB: -46, SED: 4.5, SH: [-15.5, -15.5], HL: 8.5, B: 5.4, FB: 1.7, BW: 0.85, MU: 1.0, MH: 14.2, DR: 2.6 };
const SQ2 = 0.70710678;
let SEAEMIT = [], SEAOC = null, SEAOX = null;
function seaW(u, v, h) { const S = SEA.SH; return [S[0] + SQ2 * (u + v), S[1] + SQ2 * (v - u), h || 0]; }
function seaP(u, v, h) { const w = seaW(u, v, h); return ip(w[0], w[1], w[2]); }
const seaMix = (a, b, s) => [a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s];
const seaC = (c, a) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a == null ? 1 : a})`;
function seaPal() {
  const s = clamp(sv('seaSun', 0.3));
  return { s, skyT: seaMix([62, 142, 226], [70, 74, 160], s), skyH: seaMix([214, 238, 252], [255, 190, 122], s), sun: seaMix([255, 252, 238], [255, 220, 150], s),
    far: seaMix([126, 196, 230], [170, 152, 172], s), near: seaMix([24, 156, 204], [28, 116, 166], s), fTop: seaMix([54, 190, 222], [56, 160, 190], s),
    fDeep: seaMix([8, 26, 60], [8, 18, 44], s), sand: seaMix([214, 186, 132], [196, 150, 110], s), foam: seaMix([255, 255, 255], [255, 236, 214], s) };
}
function seaH(x, y, t) { const a = sv('seaSwell', 1); return a * (0.2 * Math.sin(0.33 * x + 0.85 * t) + 0.14 * Math.sin(0.47 * y - 1.25 * t + 1.1) + 0.07 * Math.sin(0.9 * (x + y) + 2.2 * t)); }
function seaPath(pts) { ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); }
function seaEmit(fn) { SEAEMIT.push(fn); }

// ---------------------------------------------------------------- the sky and the far sea
function seaSky(t, P) {
  const L = dgLayer(0.06), hz = L(0, -330)[1];
  const g = ctx.createLinearGradient(0, Math.min(hz - 900, -10), 0, hz); g.addColorStop(0, seaC(P.skyT)); g.addColorStop(1, seaC(P.skyH)); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, Math.max(0, hz + 2));
  const sp = L(150, -330 - 250 * (1 - P.s) - 40), sr = 26 + 10 * P.s;
  glow16(sp, sr * 9, `${P.sun[0] | 0},${P.sun[1] | 0},${(P.sun[2] * 0.85) | 0}`, 0.35 + 0.25 * P.s); glow16(sp, sr * 2.6, `${P.sun[0] | 0},${P.sun[1] | 0},${P.sun[2] | 0}`, 0.6);
  ctx.beginPath(); ctx.arc(sp[0], sp[1], sr, 0, 7); ctx.fillStyle = seaC(P.sun); ctx.fill();
  for (let i = 0; i < 9; i++) {                                                                  // soft clouds, drifting
    const x = ((hash(i, 8101) * 1500 + t * (5 + 4 * hash(i, 8102))) % 1500) - 750, y = -330 - 70 - 330 * hash(i, 8103), p = L(x, y), w = 90 + 130 * hash(i, 8104);
    if (p[1] > hz + 10) continue; ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(1, 0.32);
    for (let j = 0; j < 4; j++) { const cx = (j - 1.5) * w * 0.42, r = w * (0.38 + 0.22 * hash(i * 7 + j, 8105)), cg = ctx.createRadialGradient(cx, 0, 0, cx, 0, r);
      cg.addColorStop(0, `rgba(255,${(250 - 40 * P.s) | 0},${(246 - 70 * P.s) | 0},${0.55 - 0.1 * P.s})`); cg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = cg; ctx.beginPath(); ctx.arc(cx, 0, r, 0, 7); ctx.fill(); }
    ctx.restore(); }
  const g2 = ctx.createLinearGradient(0, hz, 0, hz + 900); g2.addColorStop(0, seaC(seaMix(P.far, P.skyH, 0.35))); g2.addColorStop(0.25, seaC(P.far)); g2.addColorStop(1, seaC(P.near)); ctx.fillStyle = g2; ctx.fillRect(0, hz, vw, vh - hz);
  if (hz > -20 && hz < vh) { ctx.save(); ctx.globalCompositeOperation = 'lighter';                // the sun on the far water
    for (let i = 0; i < 46; i++) { const u = hash(i, 8111), y = hz + 4 + 260 * u * u, x = sp[0] + (hash(i, 8112) - 0.5) * (30 + 220 * u), tw = 0.5 + 0.5 * Math.sin(t * (3 + 4 * hash(i, 8113)) + i);
      ctx.fillStyle = `rgba(255,${(240 - 30 * P.s) | 0},${(200 - 60 * P.s) | 0},${0.5 * tw * (1 - u)})`; ctx.fillRect(x - 6 - 10 * u, y, 12 + 20 * u, 1.2 + u); } ctx.restore(); }
  return hz;
}

// ---------------------------------------------------------------- the block: its outline, the faces, the sand
function seaEdges(t) {
  const K = SEA, n = 44, A = [], B = [];
  for (let i = 0; i <= n; i++) { const x = K.X0 * (1 - i / n); A.push([x, 0, 0.55 * seaH(x, 0, t)]); }                 // the front edge of the face y = 0, from its far end to the corner
  for (let i = 0; i <= n; i++) { const y = K.Y0 * i / n; B.push([0, y, 0.55 * seaH(0, y, t)]); }                       // the front edge of the face x = 0, from the corner to its far end
  return { A, B };
}
function seaSilhouette() { const K = SEA; return dgScreen([[K.X0, 0, 0], [K.X0, K.Y0, 0], [0, K.Y0, 0], [0, K.Y0, K.ZB], [0, 0, K.ZB], [K.X0, 0, K.ZB]]); }
function seaFaces(t, P, E) {
  const K = SEA, zs = K.ZB + K.SED;
  for (const face of [0, 1]) {                                                                   // 0: the face y = 0 (left), 1: the face x = 0 (right)
    const top = face ? E.B : E.A, poly = top.concat(face ? [[0, K.Y0, K.ZB], [0, 0, K.ZB]] : [[0, 0, K.ZB], [K.X0, 0, K.ZB]]);
    seaPath(dgScreen(poly)); const a = ip(0, 0, 0), b = ip(0, 0, zs), g = ctx.createLinearGradient(a[0], a[1], b[0], b[1]);
    g.addColorStop(0, seaC(P.fTop)); g.addColorStop(0.18, seaC(seaMix(P.fTop, P.fDeep, 0.35))); g.addColorStop(1, seaC(seaMix(P.fDeep, [0, 0, 0], 0.15 + 0.4 * clamp(sv('seaDim', 0))))); ctx.fillStyle = g; ctx.fill();
  }
}
function seaSand(t, P) {
  const K = SEA, zs = K.ZB + K.SED;
  for (const face of [0, 1]) {
    const pts = [], n = 40;
    for (let i = 0; i <= n; i++) { const s = i / n, x = face ? 0 : K.X0 * (1 - s), y = face ? K.Y0 * s : 0, w = face ? -y : -x, bump = 0.6 * Math.sin(w * 0.21 + face * 2) + 0.35 * Math.sin(w * 0.57 + 1.3) + 0.9 * hash(Math.round(w / 6), 8121 + face);
      pts.push([x, y, zs + bump]); }
    const poly = pts.concat(face ? [[0, K.Y0, K.ZB], [0, 0, K.ZB]] : [[0, 0, K.ZB], [K.X0, 0, K.ZB]]);
    seaPath(dgScreen(poly)); const a = ip(0, 0, zs), b = ip(0, 0, K.ZB), g = ctx.createLinearGradient(a[0], a[1], b[0], b[1]);
    g.addColorStop(0, seaC(seaMix(P.sand, P.fDeep, 0.35))); g.addColorStop(0.35, seaC(seaMix(P.sand, [40, 30, 20], 0.45))); g.addColorStop(1, seaC([20, 16, 14])); ctx.fillStyle = g; ctx.fill();
    ctx.save(); ctx.clip();                                                                      // strata and shells in the cut
    for (let j = 1; j < 4; j++) { ctx.beginPath(); pts.forEach((q, i) => { const p = ip(q[0], q[1], K.ZB + (zs - K.ZB) * (1 - j / 4) + 0.3 * Math.sin(i * 0.7 + j)); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.strokeStyle = `rgba(30,22,14,${0.25 + 0.05 * j})`; ctx.lineWidth = Math.max(0.5, IS * 0.08); ctx.stroke(); }
    for (let i = 0; i < 30; i++) { const s = hash(i, 8131 + face), w = s * (face ? -K.Y0 : -K.X0), p = face ? ip(0, -w, K.ZB + 0.6 + (zs - K.ZB - 1.2) * hash(i, 8133)) : ip(-w, 0, K.ZB + 0.6 + (zs - K.ZB - 1.2) * hash(i, 8133));
      ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * (0.25 + 0.35 * hash(i, 8134)), IS * (0.14 + 0.15 * hash(i, 8135)), 0, 0, 7); ctx.fillStyle = hash(i, 8136) > 0.6 ? 'rgba(236,222,196,0.55)' : 'rgba(80,70,62,0.5)'; ctx.fill(); }
    ctx.restore();
    ctx.beginPath(); pts.forEach((q, i) => { const p = ip(q[0], q[1], q[2]); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.strokeStyle = seaC(seaMix(P.sand, [255, 255, 255], 0.2), 0.55); ctx.lineWidth = Math.max(0.6, IS * 0.07); ctx.stroke();
  }
}
function seaAbyss() {
  const K = SEA, p0 = ip(K.X0, 0, K.ZB), p1 = ip(0, 0, K.ZB), p2 = ip(0, K.Y0, K.ZB);
  ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.lineTo(vw + 10, p2[1]); ctx.lineTo(vw + 10, vh + 10); ctx.lineTo(-10, vh + 10); ctx.lineTo(-10, p0[1]); ctx.closePath();
  const g = ctx.createLinearGradient(0, p1[1] - 40, 0, p1[1] + 300); g.addColorStop(0, '#081220'); g.addColorStop(1, '#02040a'); ctx.fillStyle = g; ctx.fill();
}

// ---------------------------------------------------------------- what lives in the water: kelp, rocks, fish, bubbles (drawn under the surface, fogged)
function seaFogA(P3) { const d = Math.max(0, Math.min(-P3[0], -P3[1])); return clamp(1 - Math.exp(-d / 34)); }
function seaFloor(t, P) {
  const K = SEA, zs = K.ZB + K.SED;
  for (let i = 0; i < 26; i++) {                                                                // kelp and rocks on the bed, behind the faces
    const near = hash(i, 8147) > 0.5, fx = near ? -2 - 14 * hash(i, 8141) : -4 - 70 * hash(i, 8141), fy = near ? -4 - 70 * hash(i, 8142) : -2 - 14 * hash(i, 8142), w = [fx, fy, zs], f = seaFogA(w), p = ip(fx, fy, zs), kind = hash(i, 8143);
    const col = seaMix(kind > 0.55 ? [40, 120, 70] : [70, 64, 70], P.fDeep, 0.2 + 0.75 * f);
    if (kind > 0.55) { const hgt = (5 + 9 * hash(i, 8144)) * IS, n = 3;
      for (let j = 0; j < n; j++) { ctx.beginPath(); ctx.moveTo(p[0] + (j - 1) * IS * 0.5, p[1]); for (let s = 1; s <= 8; s++) { const u = s / 8; ctx.lineTo(p[0] + (j - 1) * IS * 0.5 + IS * 1.2 * Math.sin(t * 0.9 + u * 3 + i + j) * u, p[1] - hgt * u * (0.7 + 0.3 * hash(j, i))); }
        ctx.strokeStyle = seaC(col, 0.9); ctx.lineWidth = Math.max(0.8, IS * 0.32); ctx.lineCap = 'round'; ctx.stroke(); } }
    else { ctx.beginPath(); ctx.ellipse(p[0], p[1] - IS * 0.8, IS * (1.5 + 2.5 * hash(i, 8145)), IS * (1.0 + 1.2 * hash(i, 8146)), 0, PI, 2 * PI); ctx.fillStyle = seaC(col); ctx.fill(); }
  }
  // an old sunken chest on the sand (a build for later?)
  { const w = [-9, -26, zs], p = ip(w[0], w[1], w[2]), f = seaFogA(w), c = seaMix([120, 80, 40], P.fDeep, 0.25 + 0.7 * f), s = IS;
    ctx.fillStyle = seaC(c); ctx.fillRect(p[0] - 1.4 * s, p[1] - 1.5 * s, 2.8 * s, 1.5 * s); ctx.beginPath(); ctx.ellipse(p[0], p[1] - 1.5 * s, 1.4 * s, 0.7 * s, 0, PI, 2 * PI); ctx.fillStyle = seaC(seaMix(c, [0, 0, 0], 0.15)); ctx.fill();
    ctx.fillStyle = seaC(seaMix([210, 170, 60], P.fDeep, 0.25 + 0.7 * f)); ctx.fillRect(p[0] - 0.2 * s, p[1] - 1.7 * s, 0.4 * s, 0.6 * s); }
}
function seaLife(t, P) {
  ctx.save();
  for (let sch = 0; sch < 3; sch++) {                                                            // small schools of fish
    const T = (t * (0.035 + 0.012 * sch) + 0.33 * sch) % 1, cx = -70 + 80 * T, cy = -6 - 20 * hash(sch, 8151), cz = -8 - 22 * hash(sch, 8152), dir = sch % 2 ? -1 : 1;
    for (let i = 0; i < 9; i++) { const w = [dir > 0 ? cx + 2.2 * hash(i, sch) : -cx - 80 + 2.2 * hash(i, sch) + 80, cy + 2 * hash(i, sch + 9), cz + 1.6 * Math.sin(t * 2 + i)], p = ip(w[0], w[1], w[2]), f = seaFogA(w);
      ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(dir * IS * 0.5, IS * 0.5); ctx.beginPath(); ctx.moveTo(1.2, 0); ctx.quadraticCurveTo(0, -0.55, -0.9, 0); ctx.quadraticCurveTo(0, 0.55, 1.2, 0); ctx.moveTo(-0.8, 0); ctx.lineTo(-1.5, -0.45); ctx.lineTo(-1.5, 0.45); ctx.closePath();
        ctx.fillStyle = seaC(seaMix([230, 190, 90], P.fDeep, 0.2 + 0.7 * f), 0.9); ctx.fill(); ctx.restore(); } }
  for (let i = 0; i < 34; i++) {                                                                  // bubbles rising
    const u = (t * (0.05 + 0.05 * hash(i, 8161)) + hash(i, 8162)) % 1, w = [-2 - 50 * hash(i, 8163), -2 - 50 * hash(i, 8164), SEA.ZB + SEA.SED + (-(SEA.ZB + SEA.SED)) * u], p = ip(w[0] + 0.4 * Math.sin(t * 3 + i), w[1], w[2]);
    ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.6, IS * (0.08 + 0.12 * hash(i, 8165))), 0, 7); ctx.strokeStyle = `rgba(220,248,255,${0.45 * (1 - seaFogA(w)) * Math.min(1, u * 5)})`; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.stroke(); }
  ctx.restore();
}

// ---------------------------------------------------------------- the Kraken: drawn in its own frame (metres, upright: the mantle up, the arms down), then turned for swimming
function seaArm(i, n, o, t, front) {
  const side = (i / (n - 1)) * 2 - 1, bx = side * 4.6, by = front ? 1.6 : 0.6, L = (21 + 7 * hash(i, 8201)) * (front ? 1 : 0.92), N = 26, pose = o.pose;
  let x = bx, y = by, an = PI / 2 - side * (0.55 + 0.4 * pose) * (front ? 0.8 : 1.15); const pts = [];
  for (let j = 0; j <= N; j++) { const s = j / N; pts.push([x, y, (1.25 * Math.pow(1 - s, 0.85) + 0.07) * (front ? 1 : 0.9)]);
    an += (side * 0.05 * pose + 0.11 * Math.sin(o.ph * 1.3 + s * 4.5 + i * 1.7) * (0.4 + 0.9 * s) * (1.4 - 0.6 * pose) + (s > 0.7 ? side * 0.09 * pose : 0));
    x += Math.cos(an) * L / N; y += Math.sin(an) * L / N; }
  return pts;
}
function seaRibbon(pts, fill, edge) {
  const Lf = [], Rt = [];
  for (let j = 0; j < pts.length; j++) { const a = pts[Math.max(0, j - 1)], b = pts[Math.min(pts.length - 1, j + 1)], dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1, nx = -dy / d, ny = dx / d, w = pts[j][2];
    Lf.push([pts[j][0] + nx * w, pts[j][1] + ny * w]); Rt.push([pts[j][0] - nx * w, pts[j][1] - ny * w]); }
  ctx.beginPath(); Lf.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); for (let j = Rt.length - 1; j >= 0; j--) ctx.lineTo(Rt[j][0], Rt[j][1]); ctx.closePath();
  ctx.fillStyle = fill; ctx.fill(); if (edge) { ctx.strokeStyle = edge; ctx.lineWidth = 0.12; ctx.stroke(); }
  return { Lf, Rt };
}
function seaEye(o, R) {                                                                         // the eye, centred on (0, 0), radius R, in the current frame
  const open = clamp(o.eye), look = clamp(o.look || 0, -1, 1);
  ctx.beginPath(); ctx.arc(0, 0, R * 1.16, 0, 7); ctx.fillStyle = '#2a0710'; ctx.fill();            // the socket
  ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, R, R * Math.max(0.04, open), 0, 0, 7); ctx.clip();
  const g = ctx.createRadialGradient(-R * 0.25, -R * 0.3, R * 0.05, 0, 0, R); g.addColorStop(0, '#fff2a0'); g.addColorStop(0.45, '#ffb72e'); g.addColorStop(0.85, '#c25a0c'); g.addColorStop(1, '#5a1a06'); ctx.fillStyle = g; ctx.fillRect(-R, -R, 2 * R, 2 * R);
  for (let k = 0; k < 28; k++) { const a = k / 28 * 2 * PI; ctx.beginPath(); ctx.moveTo(Math.cos(a) * R * 0.35, Math.sin(a) * R * 0.35); ctx.lineTo(Math.cos(a) * R * 0.95, Math.sin(a) * R * 0.95); ctx.strokeStyle = 'rgba(120,40,0,0.35)'; ctx.lineWidth = R * 0.025; ctx.stroke(); }
  const px = look * R * 0.3, pw = R * (0.6 + 0.15 * clamp(o.dil || 0)), ph = R * (0.12 + 0.22 * clamp(o.dil || 0));
  ctx.beginPath(); ctx.moveTo(px - pw * 1.1, 0); ctx.quadraticCurveTo(px, -ph * 2.0, px + pw * 1.1, 0); ctx.quadraticCurveTo(px, ph * 2.0, px - pw * 1.1, 0); ctx.closePath(); ctx.fillStyle = '#0a0204'; ctx.fill();
  ctx.beginPath(); ctx.arc(0, 0, R * 0.98, 0, 7); ctx.strokeStyle = 'rgba(150,20,10,0.45)'; ctx.lineWidth = R * 0.08; ctx.stroke();
  const kg = clamp(o.key || 0); if (kg > 0.01) { ctx.save(); ctx.translate(px, 0); const s = R * 0.44; ctx.globalAlpha = kg; ctx.beginPath(); ctx.arc(0, -s * 0.28, s * 0.36, 0, 7); ctx.moveTo(-s * 0.2, -s * 0.05); ctx.lineTo(s * 0.2, -s * 0.05); ctx.lineTo(s * 0.32, s * 0.62); ctx.lineTo(-s * 0.32, s * 0.62); ctx.closePath(); ctx.fillStyle = '#ff2a3c'; ctx.fill(); ctx.restore(); }
  ctx.beginPath(); ctx.ellipse(-R * 0.38, -R * 0.42, R * 0.2, R * 0.12, -0.5, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.fill();
  ctx.beginPath(); ctx.arc(R * 0.3, R * 0.35, R * 0.07, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.5)'; ctx.fill();
  ctx.restore();
  ctx.beginPath(); ctx.ellipse(0, 0, R * 1.05, R * Math.max(0.05, open) * 1.05, 0, 0, 7); ctx.strokeStyle = '#1a0408'; ctx.lineWidth = R * 0.12; ctx.stroke();
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(0, s * R * open * 1.02, R * 1.08, R * 0.14, 0, s > 0 ? 0 : PI, s > 0 ? PI : 2 * PI); ctx.fillStyle = '#5e1830'; ctx.fill(); }
}
function seaKraken(c, k, o, t) {                                                                 // c: screen point of the base of its head, k: px per metre
  const ph = o.ph, pose = clamp(o.pose);
  ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(k * (o.dir || 1), k); ctx.rotate((1 - pose) * PI / 2); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const skin = '#4e1622', skinD = '#1e070d', skinL = '#7e3440';
  if (!o.noArms) for (let i = 0; i < 4; i++) { const pts = seaArm(i, 4, o, t, false); seaRibbon(pts, skinD); }   // the four arms behind
  // the mantle
  ctx.beginPath(); ctx.moveTo(-6.2, 0.8); ctx.bezierCurveTo(-9.8, -4.5, -9.6, -13.5, -3.6, -17.2); ctx.bezierCurveTo(0.5, -19.6, 7.4, -18.2, 8.6, -12.2); ctx.bezierCurveTo(9.6, -6.8, 8.4, -2.2, 6.2, 0.8); ctx.quadraticCurveTo(0, 3.4, -6.2, 0.8); ctx.closePath();
  const g = ctx.createRadialGradient(-2.6, -12, 1, 0, -7, 13); g.addColorStop(0, skinL); g.addColorStop(0.5, skin); g.addColorStop(1, skinD); ctx.fillStyle = g; ctx.fill();
  for (let i = 0; i < 12; i++) { const u = (i + 0.5 * hash(i, 8219)) / 12, an = PI * (1.1 + 0.8 * u), x = Math.cos(an) * 8.2 + 1.0 * u, y = -8.8 + Math.sin(an) * 9.4; ctx.beginPath(); ctx.ellipse(x, y, 0.3 + 0.35 * hash(i, 8218), 0.22 + 0.25 * hash(i, 8220), an, 0, 7); ctx.fillStyle = skinD; ctx.fill(); }
  ctx.save(); ctx.clip();
  const tg = ctx.createLinearGradient(0, -19, 0, -6); tg.addColorStop(0, 'rgba(10,2,6,0.55)'); tg.addColorStop(1, 'rgba(10,2,6,0)'); ctx.fillStyle = tg; ctx.fillRect(-12, -20, 24, 15);
  for (let i = 0; i < 46; i++) { const x = (hash(i, 8211) - 0.5) * 16, y = -1 - 17 * hash(i, 8212), r = 0.25 + 0.8 * hash(i, 8213); ctx.beginPath(); ctx.ellipse(x, y, r, r * 0.75, 0, 0, 7);
    if (hash(i, 8214) > 0.55) { ctx.strokeStyle = 'rgba(200,90,120,0.4)'; ctx.lineWidth = 0.18; ctx.stroke(); } else { ctx.fillStyle = 'rgba(16,3,8,0.4)'; ctx.fill(); } }
  for (let j = 0; j < 4; j++) { ctx.beginPath(); ctx.moveTo(-6 + j * 0.4, -3 - j * 3.2); ctx.quadraticCurveTo(0, -1.2 - j * 3.2, 6 - j * 0.4, -3 - j * 3.2); ctx.strokeStyle = 'rgba(20,4,10,0.25)'; ctx.lineWidth = 0.35; ctx.stroke(); }
  ctx.beginPath(); ctx.ellipse(-4.2, -11, 1.6, 4.8, 0.3, 0, 7); ctx.fillStyle = 'rgba(190,245,255,0.16)'; ctx.fill();
  for (let i = 0; i < 9; i++) { const x = -6 + 12 * hash(i, 8215), y = -3 - 13 * hash(i, 8216); ctx.beginPath(); ctx.ellipse(x, y, 0.18, 0.9 + 0.8 * hash(i, 8217), 0.2, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.28)'; ctx.fill(); }
  ctx.restore();
  ctx.beginPath(); ctx.moveTo(-4.6, -3.2); ctx.quadraticCurveTo(0, -6.6, 4.6, -3.2); ctx.quadraticCurveTo(0, -5.0, -4.6, -3.2); ctx.closePath(); ctx.fillStyle = skinD; ctx.fill();
  ctx.save(); ctx.translate(0, -0.6); seaEye(o, 3.0); ctx.restore();                            // the eye, one, at the base of the mantle
  if (!o.noArms) for (let i = 0; i < 4; i++) { const pts = seaArm(i, 4, o, t + 0.7, true), r = seaRibbon(pts, skin);       // the four arms in front, with their suckers
    for (let j = 3; j < pts.length - 2; j += 2) { const q = r.Rt[j], w = pts[j][2]; ctx.beginPath(); ctx.ellipse(q[0] * 0.7 + pts[j][0] * 0.3, q[1] * 0.7 + pts[j][1] * 0.3, w * 0.38, w * 0.3, 0, 0, 7); ctx.fillStyle = '#d88aa0'; ctx.fill(); } }
  ctx.restore();
  return ip;
}
let SEAFC = null, SEATQ = null;
function seaClipFaces() { if (!SEAFC) return; ctx.beginPath(); for (const poly of SEAFC) poly.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); ctx.clip(); }
function seaKrakenAt(t, P, under) {                                                               // under: drawn in the water (fogged); else the part above the surface
  const a = clamp(sv('krA', 0)); if (a <= 0.01) return;
  const w = [sv('krX', -24), sv('krY', -22), sv('krZ', -30)], s = sv('krS', 1), c = ip(w[0], w[1], w[2]), o = { pose: sv('krPose', 1), dir: sv('krDir', 1), eye: sv('krEye', 0), look: sv('krLook', 0), dil: sv('krDil', 0), key: sv('keyG', 0), ph: t * sv('krSw', 1.6) };
  const f = under ? clamp(seaFogA(w) * 0.9 + clamp(-w[2] / 60) * 0.25) : 0;
  if (!SEAOC) { SEAOC = document.createElement('canvas'); SEAOX = SEAOC.getContext('2d'); }
  if (SEAOC.width !== ctx.canvas.width || SEAOC.height !== ctx.canvas.height) { SEAOC.width = ctx.canvas.width; SEAOC.height = ctx.canvas.height; }
  const main = ctx; SEAOX.setTransform(1, 0, 0, 1, 0, 0); SEAOX.clearRect(0, 0, SEAOC.width, SEAOC.height); SEAOX.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx = SEAOX; seaKraken(c, IS * s, o, t);
  if (f > 0.01) { ctx.globalCompositeOperation = 'source-atop'; ctx.fillStyle = seaC(seaMix(P.fDeep, P.fTop, clamp(1 + w[2] / 40) * 0.4), f); ctx.fillRect(0, 0, vw, vh); ctx.globalCompositeOperation = 'source-over'; }
  ctx = main; ctx.save(); seaClipFaces(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(SEAOC, 0, 0); ctx.restore();
  const ta = a * clamp(1 + w[2] / 26) * 0.8;
  if (ta > 0.01 && SEATQ) { SEAOX.globalCompositeOperation = 'source-atop'; SEAOX.setTransform(1, 0, 0, 1, 0, 0); SEAOX.fillStyle = 'rgba(4,14,34,0.92)'; SEAOX.fillRect(0, 0, SEAOC.width, SEAOC.height); SEAOX.globalCompositeOperation = 'source-over';
    ctx.save(); seaPath(SEATQ); ctx.clip(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = ta; ctx.filter = `blur(${Math.round(Math.max(2, IS * 0.25 * dpr))}px)`; ctx.drawImage(SEAOC, 0, 0); ctx.filter = 'none'; ctx.restore(); }
  if (o.eye > 0.05) { const e = [c[0], c[1] - IS * s * 0.6]; seaEmit(() => { glow16(e, IS * s * 5.5, '255,170,40', 0.4 * o.eye * a * (1 - 0.5 * f)); glow16(e, IS * s * 2.0, '255,220,120', 0.35 * o.eye * a * (1 - 0.4 * f)); if (o.key > 0.01) glow16(e, IS * s * 1.4, '255,30,50', 0.9 * o.key); }); }
}
function seaShadowTop(t, P) {                                                                     // the Kraken seen from above, through the surface: its dark shape, flattened on the water, blurred
  const a = clamp(sv('krA', 0)) * clamp(sv('krTop', 0)); if (a <= 0.01 || !SEAOC) return;
  const sx = sv('ksX', sv('krX', -24)), sy = sv('ksY', sv('krY', -22)), s = sv('ksS', sv('krS', 1)), p = ip(sx, sy, 0), dir = sv('krDir', 1);
  const main = ctx; SEAOX.setTransform(1, 0, 0, 1, 0, 0); SEAOX.clearRect(0, 0, SEAOC.width, SEAOC.height); SEAOX.setTransform(dpr, 0, 0, dpr, 0, 0); ctx = SEAOX;
  ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(1, 0.62); ctx.translate(-p[0], -p[1]); seaKraken(p, IS * s, { pose: 0, dir, eye: 0, look: 0, ph: t * sv('krSw', 1.6) }, t); ctx.restore();
  ctx.globalCompositeOperation = 'source-atop'; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = 'rgb(6,24,52)'; ctx.fillRect(0, 0, SEAOC.width, SEAOC.height); ctx.globalCompositeOperation = 'source-over'; ctx = main;
  const ke = clamp(sv('ksEye', 0)); if (ke > 0.01) { const e = [p[0] + dir * IS * s * 0.7, p[1]]; seaEmit(() => { glow16(e, IS * s * 4.5, '255,150,30', 0.55 * ke); glow16(e, IS * s * 1.4, '255,220,120', 0.8 * ke); }); }
  ctx.save(); seaPath(SEATQ); ctx.clip(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 0.72 * a; ctx.globalCompositeOperation = 'multiply'; ctx.filter = `blur(${Math.round(Math.max(3, IS * 0.35 * dpr))}px)`; ctx.drawImage(SEAOC, 0, 0); ctx.filter = 'none'; ctx.restore();
}

// ---------------------------------------------------------------- the surface: the top of the block, waves, sparkles, foam on the cut
function seaTopQuad(t, E) { const K = SEA; return dgScreen([[K.X0, K.Y0, 0]].concat(E.A, E.B)); }
function seaTopBase(t, P, E) {
  seaPath(seaTopQuad(t, E)); const a = ip(0, 0, 0), b = ip(SEA.X0 * 0.5, SEA.Y0 * 0.5, 0), g = ctx.createLinearGradient(a[0], a[1], b[0], b[1]);
  g.addColorStop(0, seaC(P.near)); g.addColorStop(0.6, seaC(P.far)); g.addColorStop(1, seaC(seaMix(P.far, P.skyH, 0.35))); ctx.fillStyle = g; ctx.fill();
}
function seaTopOver(t, P, E) {
  const Q = seaTopQuad(t, E); seaPath(Q); const a = ip(0, 0, 0), b = ip(SEA.X0 * 0.5, SEA.Y0 * 0.5, 0), g = ctx.createLinearGradient(a[0], a[1], b[0], b[1]);
  g.addColorStop(0, seaC(P.near, 0.5)); g.addColorStop(0.4, seaC(seaMix(P.near, P.far, 0.5), 0.72)); g.addColorStop(1, seaC(P.far, 0.97)); ctx.fillStyle = g; ctx.fill();
  ctx.save(); seaPath(Q); ctx.clip();
  const cx = ICX, cy = ICY, R = Math.max(60, 1.1 * Math.max(vw, vh) / IS), st = Math.max(1.2, 3.2 * Math.pow(12 / IS, 0.55));
  ctx.lineCap = 'round';
  for (let gx = Math.floor((cx - R) / st) * st; gx < cx + R; gx += st) for (let gy = Math.floor((cy - R) / st) * st; gy < cy + R; gy += st) {     // short crests on a lattice that drifts with the swell
    if (gx > 0.5 || gy > 0.5 || gx < SEA.X0 || gy < SEA.Y0) continue;
    const hsh = hash(Math.round(gx * 3.1 + gy * 7.7), 8301), x = gx + st * hsh + 0.6 * Math.sin(t * 0.7 + gy), y = gy + st * hash(Math.round(gx * 5.3 - gy * 2.9), 8302), ph = Math.sin(0.33 * x + 0.85 * t + 6 * hsh);
    if (ph < 0.2) continue; const p = ip(x, y, 0), L = IS * st * 0.32 * (0.6 + 0.4 * hsh);
    ctx.beginPath(); ctx.moveTo(p[0] - L, p[1]); ctx.quadraticCurveTo(p[0], p[1] - L * 0.18, p[0] + L, p[1]); ctx.strokeStyle = seaC(P.foam, 0.12 + 0.22 * (ph - 0.2)); ctx.lineWidth = Math.max(0.6, IS * 0.09); ctx.stroke(); }
  ctx.globalCompositeOperation = 'lighter';
  if (P.s > 0.2) for (let i = 0; i < 90; i++) { const yy = vh * hash(i, 8341), xx = vw * 0.66 + (hash(i, 8342) - 0.5) * (60 + 0.25 * yy) + 8 * Math.sin(t * 2 + i), tw = Math.max(0, Math.sin(t * (3 + 4 * hash(i, 8343)) + i)); ctx.fillStyle = `rgba(255,${(200 + 30 * hash(i, 8344)) | 0},120,${0.5 * P.s * tw})`; ctx.fillRect(xx - 7, yy, 14, 1.6); }
  for (let i = 0; i < 70; i++) { const x = cx + (hash(i, 8311) - 0.5) * R * 1.6, y = cy + (hash(i, 8312) - 0.5) * R * 1.6, tw = Math.max(0, Math.sin(t * (2.5 + 3 * hash(i, 8313)) + i * 1.7)); if (x > 0 || y > 0) continue;
    const p = ip(x, y, 0), r = Math.max(0.7, IS * 0.12) * (0.6 + tw); ctx.fillStyle = `rgba(255,252,${(230 - 60 * P.s) | 0},${0.55 * tw * tw})`; ctx.beginPath(); ctx.ellipse(p[0], p[1], r * 2.2, r * 0.6, 0, 0, 7); ctx.fill(); }
  ctx.restore();
}
function seaGlass(t, P, E) {                                                                      // the cut faces: light under the surface, rays, motes, the edges
  const K = SEA;
  for (const face of [0, 1]) {
    const top = face ? E.B : E.A, poly = top.concat(face ? [[0, K.Y0, K.ZB + K.SED], [0, 0, K.ZB + K.SED]] : [[0, 0, K.ZB + K.SED], [K.X0, 0, K.ZB + K.SED]]);
    ctx.save(); seaPath(dgScreen(poly)); ctx.clip();
    const a = ip(0, 0, 0), b = ip(0, 0, -9), g = ctx.createLinearGradient(a[0], a[1], b[0], b[1]); g.addColorStop(0, 'rgba(210,250,255,0.32)'); g.addColorStop(1, 'rgba(210,250,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh);
    ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 9; i++) { const w0 = 6 + 13 * i + 4 * Math.sin(t * 0.25 + i), q0 = face ? ip(0, -w0, 0) : ip(-w0, 0, 0), q1 = face ? ip(0, -w0 - 14, K.ZB * 0.7) : ip(-w0 + 6, 0, K.ZB * 0.7), wd = IS * (1.2 + 1.6 * hash(i, 8321 + face));
      const rg = ctx.createLinearGradient(q0[0], q0[1], q1[0], q1[1]); rg.addColorStop(0, `rgba(190,245,255,${0.12 + 0.06 * Math.sin(t * 0.8 + i * 2)})`); rg.addColorStop(1, 'rgba(190,245,255,0)');
      ctx.beginPath(); ctx.moveTo(q0[0] - wd, q0[1]); ctx.lineTo(q0[0] + wd, q0[1]); ctx.lineTo(q1[0] + wd * 2.2, q1[1]); ctx.lineTo(q1[0] - wd * 0.4, q1[1]); ctx.closePath(); ctx.fillStyle = rg; ctx.fill(); }
    for (let i = 0; i < 40; i++) { const w = 2 + 60 * hash(i, 8331 + face), z = -2 + (K.ZB + K.SED + 2) * hash(i, 8333), dz = 0.6 * Math.sin(t * 0.6 + i), p = face ? ip(0, -w, z + dz) : ip(-w, 0, z + dz);
      ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(0.5, IS * 0.05), 0, 7); ctx.fillStyle = `rgba(200,240,255,${0.25 * (1 - Math.abs(z) / 50)})`; ctx.fill(); }
    ctx.restore();
  }
  ctx.save(); ctx.lineJoin = 'round';                                                               // the edges of the cut: a bright meniscus on top, glassy corners
  for (const top of [E.A, E.B]) { ctx.beginPath(); top.forEach((q, i) => { const p = ip(q[0], q[1], q[2]); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.strokeStyle = seaC(P.foam, 0.85); ctx.lineWidth = Math.max(1, IS * 0.14); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = Math.max(2, IS * 0.45); ctx.stroke(); }
  const c0 = ip(0, 0, 0), c1 = ip(0, 0, SEA.ZB + SEA.SED); const eg = ctx.createLinearGradient(c0[0], c0[1], c1[0], c1[1]); eg.addColorStop(0, 'rgba(230,255,255,0.7)'); eg.addColorStop(1, 'rgba(230,255,255,0.08)');
  ctx.beginPath(); ctx.moveTo(c0[0], c0[1]); ctx.lineTo(c1[0], c1[1]); ctx.strokeStyle = eg; ctx.lineWidth = Math.max(1, IS * 0.1); ctx.stroke();
  ctx.restore();
}

// ---------------------------------------------------------------- the ship
function shHB(u) { const L = SEA.HL, B = SEA.B / 2; if (u > 1.2) { const s = clamp((u - 1.2) / (L - 1.2)); return B * Math.pow(Math.max(0, 1 - s * s), 0.6); } if (u < -6.4) { const s = clamp((-6.4 - u) / (L - 6.4)); return B * (1 - 0.25 * s * s); } return B; }
function shSh(u) { return 0.75 * Math.pow(Math.max(0, u) / SEA.HL, 2) + 0.55 * Math.pow(Math.max(0, -u) / SEA.HL, 2.2); }
function shDeck(u) { return SEA.FB + shSh(u); }
function shUs(n, a, b) { const o = []; for (let i = 0; i <= n; i++) o.push(lerp(a, b, i / n)); return o; }
function seaHullUnder(t, P) {                                                                     // the hull under the water line (seen through the surface)
  const us = shUs(30, -SEA.HL, SEA.HL - 0.9), top = us.map(u => seaP(u, shHB(u) * 0.92, 0)), bot = us.slice().reverse().map(u => seaP(u, shHB(u) * 0.35, -SEA.DR * (1 - Math.pow(Math.abs(u) / SEA.HL, 3.5))));
  seaPath(top.concat(bot)); ctx.fillStyle = seaC(seaMix([96, 64, 42], P.near, 0.35)); ctx.fill();
  ctx.beginPath(); bot.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = seaC(seaMix([150, 90, 40], P.near, 0.4)); ctx.lineWidth = Math.max(1, IS * 0.25); ctx.stroke();
}
function seaShipShadow(t, P) { const p = seaP(-0.5, -1.0 - 2.2 * (1 - P.s), 0); ctx.save(); ctx.translate(p[0], p[1]); const g = ctx.createRadialGradient(0, 0, 0, 0, 0, IS * 11); g.addColorStop(0, 'rgba(0,20,40,0.28)'); g.addColorStop(1, 'rgba(0,20,40,0)'); ctx.scale(1, 0.32); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, IS * 11, 0, 7); ctx.fill(); ctx.restore(); }
function seaPlank(x0, y0, x1, y1, col, lw) { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.stroke(); }
function seaSpar(a, b, w, col) { ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.strokeStyle = '#2a1a0e'; ctx.lineWidth = w + Math.max(0.8, IS * 0.06); ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); }
function seaSail(pts, bulge, t, P, o) {                                                           // pts: corners in ship frame [u, h]; bulge in metres towards the viewer
  const n = 14, sp = (u, h, bb) => seaP(u, bb, h), pp = [];
  const [A, B, C, D] = pts;                                                                       // A tack (bottom, at the mast), B head/throat (top, at the mast), C peak/clew (top, aft), D clew (bottom, aft)
  const edge = (p, q, k0, k1) => { for (let i = 0; i <= n; i++) { const s = i / n, b = bulge * (k0 + (k1 - k0) * s) * (0.25 + Math.sin(PI * s) * 0.75); pp.push(sp(lerp(p[0], q[0], s), lerp(p[1], q[1], s), b + 0.08 * Math.sin(t * 2.3 + s * 4))); } };
  edge(A, B, 0.15, 0.15); edge(B, C, 0.15, 0.55); if (D) { edge(C, D, 0.55, 0.9); edge(D, A, 0.9, 0.15); } else edge(C, A, 0.55, 0.15);
  seaPath(pp); const a = pp[0], c2 = pp[Math.floor(pp.length * 0.6)], g = ctx.createLinearGradient(a[0], a[1], c2[0], c2[1]);
  g.addColorStop(0, seaC(seaMix([236, 224, 192], P.sun, 0.25))); g.addColorStop(1, seaC(seaMix([196, 178, 140], [120, 90, 70], 0.2 * P.s))); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = '#4a3a24'; ctx.lineWidth = Math.max(0.6, IS * 0.05); ctx.stroke();
  ctx.save(); seaPath(pp); ctx.clip();
  for (let i = 1; i < 6; i++) { const s = i / 6, top = sp(lerp(B[0], C[0], s), lerp(B[1], C[1], s), bulge * 0.4), bot = sp(lerp(A[0], (D || C)[0], s), lerp(A[1], (D || C)[1], s), bulge * 0.6); seaPlank(top[0], top[1], bot[0], bot[1], 'rgba(90,70,40,0.25)', Math.max(0.4, IS * 0.04)); }
  if (o && o.patch) { const q = sp(o.patch[0], o.patch[1], bulge * 0.7); ctx.fillStyle = 'rgba(170,150,110,0.7)'; ctx.fillRect(q[0] - IS * 0.9, q[1] - IS * 0.7, IS * 1.8, IS * 1.4); ctx.setLineDash([IS * 0.12, IS * 0.1]); ctx.strokeStyle = 'rgba(70,50,30,0.6)'; ctx.lineWidth = Math.max(0.4, IS * 0.04); ctx.strokeRect(q[0] - IS * 0.9, q[1] - IS * 0.7, IS * 1.8, IS * 1.4); ctx.setLineDash([]); }
  if (o && o.tear) { const q = sp(o.tear[0], o.tear[1], bulge * 0.8); ctx.beginPath(); for (let i = 0; i < 12; i++) { const a2 = i / 12 * 2 * PI, r = IS * (0.55 + 0.35 * hash(i, 8401)); ctx.lineTo(q[0] + Math.cos(a2) * r * 1.4, q[1] + Math.sin(a2) * r); } ctx.closePath(); ctx.fillStyle = 'rgba(40,30,20,0.55)'; ctx.fill(); }
  const sh = ctx.createLinearGradient(pp[0][0], 0, pp[n][0] - IS * 6, 0); sh.addColorStop(0, 'rgba(0,0,0,0)'); sh.addColorStop(1, 'rgba(60,40,20,0.18)'); ctx.fillStyle = sh; ctx.fillRect(0, 0, vw, vh);
  ctx.restore();
}
function seaRope(a, b, sag, w, col) { const m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag]; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(m[0], m[1], b[0], b[1]); ctx.strokeStyle = col || 'rgba(40,28,16,0.85)'; ctx.lineWidth = w; ctx.stroke(); }
function seaBarrel(u, v, P) { const p = seaP(u, v, shDeck(u)), s = IS; ctx.save(); ctx.translate(p[0], p[1]); ctx.beginPath(); ctx.ellipse(0, -0.55 * s, 0.48 * s, 0.6 * s, 0, 0, 7); ctx.fillStyle = '#7a4e2a'; ctx.fill(); ctx.strokeStyle = '#2a1a0e'; ctx.lineWidth = Math.max(0.6, s * 0.06); ctx.stroke();
  for (const y of [-0.85, -0.25]) { ctx.beginPath(); ctx.ellipse(0, y * s, 0.47 * s, 0.1 * s, 0, 0, PI); ctx.strokeStyle = '#3a3a40'; ctx.lineWidth = Math.max(0.6, s * 0.08); ctx.stroke(); } ctx.beginPath(); ctx.ellipse(0, -1.12 * s, 0.36 * s, 0.12 * s, 0, 0, 7); ctx.fillStyle = '#9a6a3a'; ctx.fill(); ctx.restore(); }
function seaCrate(u, v, P) { const a = seaP(u - 0.6, v - 0.6, shDeck(u)), s = IS; const top = [seaP(u - 0.6, v - 0.6, shDeck(u) + 1.1), seaP(u + 0.6, v - 0.6, shDeck(u) + 1.1), seaP(u + 0.6, v + 0.6, shDeck(u) + 1.1), seaP(u - 0.6, v + 0.6, shDeck(u) + 1.1)];
  const fr = [seaP(u - 0.6, v + 0.6, shDeck(u)), seaP(u + 0.6, v + 0.6, shDeck(u)), top[2], top[3]]; seaPath(fr); ctx.fillStyle = '#8a6036'; ctx.fill(); ctx.strokeStyle = '#2a1a0e'; ctx.lineWidth = Math.max(0.6, s * 0.06); ctx.stroke();
  seaPath(top); ctx.fillStyle = '#b08050'; ctx.fill(); ctx.stroke(); seaPlank(fr[0][0], fr[0][1], fr[2][0], fr[2][1], '#5a3a1e', Math.max(0.6, s * 0.08)); seaPlank(fr[1][0], fr[1][1], fr[3][0], fr[3][1], '#5a3a1e', Math.max(0.6, s * 0.08)); }
function seaWheel(t, P) { const u = -6.2, p = seaP(u, 0, shDeck(u)), s = IS, c = [p[0], p[1] - 1.3 * s], rot = sv('whR', 0) + 0.15 * Math.sin(t * 0.7);
  seaSpar([p[0], p[1]], [c[0], c[1] + 0.2 * s], Math.max(1, s * 0.22), '#6a4424');
  ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(rot); for (let i = 0; i < 8; i++) { const a = i / 8 * 2 * PI; seaSpar([0, 0], [Math.cos(a) * 0.78 * s, Math.sin(a) * 0.78 * s], Math.max(0.6, s * 0.08), '#a06a38'); }
  ctx.beginPath(); ctx.arc(0, 0, 0.55 * s, 0, 7); ctx.strokeStyle = '#2a1a0e'; ctx.lineWidth = Math.max(1, s * 0.16); ctx.stroke(); ctx.strokeStyle = '#a8703c'; ctx.lineWidth = Math.max(0.8, s * 0.1); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 0.12 * s, 0, 7); ctx.fillStyle = '#d8a050'; ctx.fill(); ctx.restore(); }
function seaLantern(t, P) { const u = -7.6, p = seaP(u, 0.4, shDeck(u) + SEA.BW + 0.9), s = IS, la = clamp(sv('lanA', 0.2 + 0.8 * P.s)); seaPlank(p[0], p[1] + 0.9 * s, p[0], p[1], '#3a2614', Math.max(0.8, s * 0.12));
  ctx.fillStyle = '#2a1a0e'; ctx.fillRect(p[0] - 0.22 * s, p[1] - 0.5 * s, 0.44 * s, 0.5 * s); ctx.fillStyle = `rgba(255,${(200 + 40 * la) | 0},110,${0.4 + 0.6 * la})`; ctx.fillRect(p[0] - 0.15 * s, p[1] - 0.43 * s, 0.3 * s, 0.36 * s);
  if (la > 0.05) seaEmit(() => { glow16([p[0], p[1] - 0.25 * s], s * 3.2, '255,190,90', 0.45 * la); }); }
function seaFlag(t, P) { const top = seaP(SEA.MU, 0, SEA.FB + SEA.MH), s = IS, pts = [];
  for (let i = 0; i <= 10; i++) { const u = i / 10; pts.push([top[0] + u * 2.6 * s, top[1] + 0.12 * s + Math.sin(t * 6 - u * 4) * 0.25 * s * u]); }
  ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); for (let i = 10; i >= 0; i--) ctx.lineTo(pts[i][0], pts[i][1] + 1.5 * s); ctx.closePath(); ctx.fillStyle = '#16141a'; ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = Math.max(0.5, s * 0.05); ctx.stroke();
  const m = pts[5]; ctx.beginPath(); ctx.ellipse(m[0], m[1] + 0.75 * s, 0.36 * s, 0.48 * s, 0, 0, 7); ctx.strokeStyle = '#f2f0e8'; ctx.lineWidth = Math.max(0.8, s * 0.15); ctx.stroke(); }
function seaNames(t, P) {                                                                         // the plates on the hull: ZERO, then YOUR NAME, letter by letter
  const nm = sv('nmA', 0), us = [-6.0, -3.6, -1.2, 1.2, 3.6]; if (IS < 3) return;
  us.forEach((u, i) => {
    const v = shHB(u), h = SEA.FB * 0.5, c = seaP(u, v, h), s = IS, w = 2.0 * s, hh = 0.62 * s, zero = i === 0, pr = zero ? 1 : clamp(nm * 1.4 - (i - 1) * 0.18);
    ctx.fillStyle = zero ? '#e8d6a8' : `rgba(232,214,168,${0.35 + 0.55 * clamp(pr * 3)})`; ctx.fillRect(c[0] - w / 2, c[1] - hh / 2, w, hh); ctx.strokeStyle = '#3a2614'; ctx.lineWidth = Math.max(0.5, s * 0.06); ctx.strokeRect(c[0] - w / 2, c[1] - hh / 2, w, hh);
    for (const dx of [-0.42, 0.42]) { ctx.beginPath(); ctx.arc(c[0] + dx * w, c[1], s * 0.05, 0, 7); ctx.fillStyle = '#5a4a3a'; ctx.fill(); }
    const txt = zero ? 'ZERO' : 'YOUR NAME', n = zero ? 4 : Math.ceil(9 * clamp(pr)); if (n <= 0) return;
    ctx.font = `${Math.max(4, s * 0.42)}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = zero ? '#2a1a0e' : '#b8860b'; ctx.fillText(txt.slice(0, n), c[0], c[1] + s * 0.02);
    if (!zero && pr > 0.02 && pr < 1) seaEmit(() => glow16([c[0], c[1]], s * 1.2, '255,212,59', 0.35 * Math.sin(PI * pr)));
  });
}
function seaBlueprints(t, P) {                                                                    // what the votes can build: a cannon, a crow's nest, a harpoon (ghost plans)
  const b = clamp(sv('bpA', 0)); if (b <= 0.01) return; const s = IS, pulse = 0.75 + 0.25 * Math.sin(t * 5);
  ctx.save(); ctx.globalAlpha = b; ctx.strokeStyle = `rgba(120,200,255,${0.9 * pulse})`; ctx.fillStyle = 'rgba(80,160,255,0.16)'; ctx.lineWidth = Math.max(0.8, s * 0.08); ctx.setLineDash([s * 0.25, s * 0.15]);
  const c1 = seaP(4.2, 1.2, shDeck(4.2)); ctx.beginPath(); ctx.roundRect(c1[0] - 1.3 * s, c1[1] - 1.0 * s, 2.6 * s, 0.75 * s, 0.3 * s); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.arc(c1[0] - 0.7 * s, c1[1] - 0.2 * s, 0.35 * s, 0, 7); ctx.arc(c1[0] + 0.7 * s, c1[1] - 0.2 * s, 0.35 * s, 0, 7); ctx.stroke();
  const c2 = seaP(SEA.MU, 0, SEA.FB + 12.0); ctx.beginPath(); ctx.moveTo(c2[0] - 1.4 * s, c2[1] - 1.1 * s); ctx.lineTo(c2[0] + 1.4 * s, c2[1] - 1.1 * s); ctx.lineTo(c2[0] + 1.0 * s, c2[1]); ctx.lineTo(c2[0] - 1.0 * s, c2[1]); ctx.closePath(); ctx.fill(); ctx.stroke();
  const c3 = seaP(SEA.HL - 0.6, 0, shDeck(SEA.HL - 0.6) + 0.6); ctx.beginPath(); ctx.moveTo(c3[0], c3[1]); ctx.lineTo(c3[0] + 3.4 * s, c3[1] - 1.6 * s); ctx.stroke(); ctx.beginPath(); ctx.moveTo(c3[0] + 3.4 * s, c3[1] - 1.6 * s); ctx.lineTo(c3[0] + 2.8 * s, c3[1] - 1.95 * s); ctx.lineTo(c3[0] + 2.95 * s, c3[1] - 1.2 * s); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.setLineDash([]); ctx.font = `${Math.max(6, s * 0.7)}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = `rgba(190,230,255,${pulse})`;
  for (const [c, dy] of [[c1, -1.8], [c2, -1.9], [[c3[0] + 1.8 * s, c3[1]], -2.6]]) ctx.fillText('?', c[0], c[1] + dy * s);
  ctx.restore();
}
function seaTentPts(t) {                                                                          // the arm that climbs the mast: world points, widths (metres)
  const A = clamp(sv('tnA', 0)), off = clamp(sv('tnOff', 0)); if (A <= 0.01 || off >= 0.995) return null;
  const base = seaW(5.8, 6.4, -1.5), up = seaW(4.2, 3.4, 5.0), m = seaW(SEA.MU, 0, 0), N = 70, pts = [], grow = eInOut3(A) * (1 - eInOut3(off));
  for (let i = 0; i <= N; i++) { const s = i / N; if (s > grow) break; let w;
    if (s < 0.45) { const u = s / 0.45, a = base, b = up; w = [lerp(a[0], b[0], u) + 1.2 * Math.sin(u * PI) * SQ2, lerp(a[1], b[1], u) + 1.2 * Math.sin(u * PI) * SQ2, lerp(a[2], b[2], u * u) + 2.5 * Math.sin(u * PI)]; }
    else { const u = (s - 0.45) / 0.55, ang = PI * 0.25 + u * 2 * PI * 1.35, r = 0.75 + 0.25 * (1 - u), z = SEA.FB + 5.2 + u * 4.2; w = [m[0] + Math.cos(ang) * r, m[1] + Math.sin(ang) * r, z];
      if (u < 0.12) { const k = u / 0.12, b = up; w = [lerp(b[0], w[0], k), lerp(b[1], w[1], k), lerp(b[2], w[2], k)]; } }
    w[2] += 0.15 * Math.sin(t * 4 + s * 9) * (1 - s);
    pts.push([w, 1.5 * Math.pow(1 - s, 0.75) + 0.1, s]); }
  return pts;
}
function seaTentDraw(pts, front, piv, rot) {                                                      // front: the parts nearer than the mast (x + y larger), or the parts behind it
  if (!pts || pts.length < 2) return; const m = seaW(SEA.MU, 0, 0), mk = m[0] + m[1];
  const scr = pts.map(([w, r, s]) => { let p = ip(w[0], w[1], w[2]); if (rot && s > 0.4) { const k = clamp((s - 0.4) / 0.2) * rot, dx = p[0] - piv[0], dy = p[1] - piv[1]; p = [piv[0] + dx * Math.cos(k) - dy * Math.sin(k), piv[1] + dx * Math.sin(k) + dy * Math.cos(k)]; } return [p[0], p[1], r * IS, (w[0] + w[1] > mk) || s < 0.5, w[2]]; });
  let run = []; const flush = () => { if (run.length > 1) { const r = seaRibbon(run.map(q => [q[0], q[1], q[2]]), '#6a1c38'); ctx.save(); ctx.lineWidth = Math.max(0.6, IS * 0.05);
      for (let j = 2; j < run.length - 1; j += 2) { const q = r.Rt[j], w = run[j][2]; ctx.beginPath(); ctx.ellipse(q[0] * 0.65 + run[j][0] * 0.35, q[1] * 0.65 + run[j][1] * 0.35, w * 0.4, w * 0.3, 0, 0, 7); ctx.fillStyle = '#e09ab0'; ctx.fill(); }
      ctx.beginPath(); r.Lf.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = 'rgba(255,170,200,0.35)'; ctx.stroke(); ctx.restore(); } run = []; };
  for (const q of scr) { if (q[3] === front && (front ? true : q[4] > -0.2)) run.push(q); else { if (run.length) run.push(q); flush(); } }
  flush();
}
function seaTentUnder(t) { const pts = seaTentPts(t); if (!pts) return; const sub = pts.filter(q => q[0][2] < 0.1); if (sub.length < 2) return; seaRibbon(sub.map(([w, r]) => { const p = ip(w[0], w[1], w[2]); return [p[0], p[1], r * IS]; }), 'rgba(70,20,40,0.85)'); }
function seaShip(t, P) {
  const a = clamp(sv('shA', 1)); if (a <= 0.01) return; const s = IS;
  const piv = seaP(0, 0, 0), heave = 0.12 * Math.sin(t * 0.9) * s, rot = 0.012 * Math.sin(t * 0.75) + sv('seaTilt', 0);
  const tp = seaTentPts(t);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(0, heave); ctx.translate(piv[0], piv[1]); ctx.rotate(rot); ctx.translate(-piv[0], -piv[1]);
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const us = shUs(34, -SEA.HL, SEA.HL);
  // the far bulwark, inside
  const farTop = us.map(u => seaP(u, -shHB(u), shDeck(u) + SEA.BW)), farDeck = us.map(u => seaP(u, -shHB(u) * 0.97, shDeck(u)));
  seaPath(farTop.concat(farDeck.slice().reverse())); ctx.fillStyle = '#5e3b20'; ctx.fill();
  // the deck
  const nearDeck = us.map(u => seaP(u, shHB(u) * 0.97, shDeck(u)));
  seaPath(farDeck.concat(nearDeck.slice().reverse())); const dg = ctx.createLinearGradient(0, farDeck[17][1], 0, nearDeck[17][1]); dg.addColorStop(0, '#9a6e44'); dg.addColorStop(1, '#c49664'); ctx.fillStyle = dg; ctx.fill();
  ctx.save(); seaPath(farDeck.concat(nearDeck.slice().reverse())); ctx.clip(); for (let v = -2.4; v <= 2.4; v += 0.42) { const a0 = seaP(-SEA.HL, v, shDeck(0)), b0 = seaP(SEA.HL, v, shDeck(0)); seaPlank(a0[0], a0[1], b0[0], b0[1], 'rgba(70,44,24,0.35)', Math.max(0.4, s * 0.035)); }
  const hc = seaP(-1.2, 0, shDeck(-1.2)); ctx.fillStyle = 'rgba(50,32,18,0.6)'; ctx.fillRect(hc[0] - 1.1 * s, hc[1] - 0.55 * s, 2.2 * s, 1.1 * s); for (let k = 0; k < 6; k++) seaPlank(hc[0] - 1.1 * s + k * 0.44 * s, hc[1] - 0.55 * s, hc[0] - 1.1 * s + k * 0.44 * s, hc[1] + 0.55 * s, 'rgba(160,110,60,0.6)', Math.max(0.4, s * 0.05));
  ctx.restore();
  ctx.beginPath(); farTop.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = '#3a2412'; ctx.lineWidth = Math.max(0.8, s * 0.16); ctx.stroke();
  // things on the deck, far side first
  seaCrate(-4.0, -1.5, P); seaBarrel(4.6, -1.5, P); seaBarrel(5.4, -1.1, P);
  if (tp) seaTentDraw(tp, false, piv, sv('seaTilt', 0) * 0);
  // the mast, the spars, the sails, the rigging
  const MU = SEA.MU, FB = SEA.FB, m0 = seaP(MU, 0, shDeck(MU)), m1 = seaP(MU, 0, FB + SEA.MH);
  seaSail([[MU - 0.15, FB + 2.5], [MU - 0.15, FB + 10.6], [MU - 6.4, FB + 12.6], [MU - 7.5, FB + 2.7]], 1.3, t, P, { patch: [MU - 4.6, FB + 8.0], tear: [MU - 5.9, FB + 4.0] });
  seaSail([[MU + 0.25, FB + 11.4], [SEA.HL + 3.1, FB + 2.5], [MU + 4.3, FB + 2.1]], 0.9, t + 0.4, P);
  seaSpar(seaP(SEA.HL - 0.4, 0, shDeck(SEA.HL) + 0.6), seaP(SEA.HL + 3.4, 0, FB + 2.5), Math.max(1, s * 0.22), '#7a5030');
  ctx.beginPath(); ctx.moveTo(m0[0] - 0.2 * s, m0[1]); ctx.lineTo(m1[0] - 0.12 * s, m1[1]); ctx.lineTo(m1[0] + 0.12 * s, m1[1]); ctx.lineTo(m0[0] + 0.2 * s, m0[1]); ctx.closePath(); const mg = ctx.createLinearGradient(m0[0] - 0.2 * s, 0, m0[0] + 0.2 * s, 0); mg.addColorStop(0, '#5a381c'); mg.addColorStop(0.45, '#9a6a3c'); mg.addColorStop(1, '#4a2e16'); ctx.fillStyle = mg; ctx.fill(); ctx.strokeStyle = '#2a1a0e'; ctx.lineWidth = Math.max(0.5, s * 0.05); ctx.stroke();
  seaSpar(seaP(MU, 0.1, FB + 2.3), seaP(MU - 7.8, 0.1, FB + 2.55), Math.max(1, s * 0.18), '#7a5030');
  seaSpar(seaP(MU, 0.1, FB + 10.7), seaP(MU - 6.6, 0.1, FB + 12.75), Math.max(1, s * 0.16), '#7a5030');
  const rp = Math.max(0.5, s * 0.045);
  for (const [u, v] of [[MU - 0.8, -1], [MU + 0.2, -1], [MU + 1.2, -1]]) seaRope(seaP(MU, 0, FB + 11.2), seaP(u, v * shHB(u), shDeck(u) + SEA.BW), 0, rp);
  seaRope(seaP(MU, 0, FB + 13.4), seaP(SEA.HL + 3.3, 0, FB + 2.5), s * 0.3, rp); seaRope(seaP(MU - 6.6, 0, FB + 12.75), seaP(-SEA.HL + 0.5, 0, shDeck(-SEA.HL) + SEA.BW), s * 0.2, rp);
  seaFlag(t, P);
  seaWheel(t, P); seaLantern(t, P);
  // Zero on the deck
  const za = clamp(sv('zsA', 0));
  if (za > 0.01) { const u = sv('zsU', -1.5), v = sv('zsV', 0.3), land = clamp(sv('zsLand', 1)), drop = (1 - eInOut3(land)) * 22, sit = clamp(sv('zsSit', 0)), P3 = seaW(u, v, shDeck(u) + drop);
    dgZero(P3, { t, f: sv('zsF', 1), k: 1.15 * za, sit, fear: sv('zsFear', 0), look: sv('zsLook', 0), looky: sv('zsLooky', 0), mouth: sv('zsMouth', 0), run: sv('zsRun', 0), blink: sv('zsBlink', 0), ears: sv('zsEars', 0), hug: sv('zsHug', 0), glow: 0.7, tilt: sv('zsTilt', 0) });
    const wet = clamp(sv('zsWet', 0)); if (wet > 0.01) for (let i = 0; i < 7; i++) { const u2 = (t * 1.6 + hash(i, 8501)) % 1, q = ip(P3[0], P3[1], P3[2] + 1.3 - 1.2 * u2); ctx.beginPath(); ctx.ellipse(q[0] + (hash(i, 8502) - 0.5) * IS * 0.9, q[1], IS * 0.05, IS * 0.09, 0, 0, 7); ctx.fillStyle = `rgba(200,240,255,${0.8 * wet * (1 - u2)})`; ctx.fill(); } }
  const kd = clamp(sv('kyD', 0)); if (kd > 0.01) { const u = sv('kyU', -0.3), v = sv('kyV', 1.0), fall = (1 - eInOut3(clamp(sv('kyFall', 1)))) * 18, q = seaP(u, v, shDeck(u) + 0.08 + fall); dgKey19(q, IS * 0.5, kd, -0.35 + 3 * (1 - clamp(sv('kyFall', 1)))); seaEmit(() => glow16(q, IS * 1.2, '255,40,60', 0.45 * kd)); }
  seaBarrel(-2.8, 1.5, P);
  seaBlueprints(t, P);
  // the near hull and its bulwark
  const nearTop = us.map(u => seaP(u, shHB(u), shDeck(u) + SEA.BW)), wl = us.slice().reverse().map(u => seaP(Math.min(u, SEA.HL - 0.9 * (1 - 0)), shHB(Math.min(u, SEA.HL - 0.9)) * 0.92, 0));
  seaPath(nearTop.concat(wl)); const hg = ctx.createLinearGradient(0, nearTop[17][1], 0, wl[17][1]); hg.addColorStop(0, '#7a4a28'); hg.addColorStop(0.55, '#5e381c'); hg.addColorStop(1, '#3a2210'); ctx.fillStyle = hg; ctx.fill();
  ctx.save(); seaPath(nearTop.concat(wl)); ctx.clip();
  for (let j = 1; j < 7; j++) { ctx.beginPath(); us.forEach((u, i) => { const h = lerp(0, shDeck(u) + SEA.BW, j / 7), p = seaP(u, shHB(u) * lerp(0.92, 1, j / 7), h); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.strokeStyle = 'rgba(30,16,6,0.45)'; ctx.lineWidth = Math.max(0.4, s * 0.05); ctx.stroke(); }
  ctx.beginPath(); us.forEach((u, i) => { const p = seaP(u, shHB(u), shDeck(u) - 0.05); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.strokeStyle = '#c99a3c'; ctx.lineWidth = Math.max(0.8, s * 0.2); ctx.stroke();
  const sun = ctx.createLinearGradient(nearTop[0][0], 0, nearTop[34][0], 0); sun.addColorStop(0, `rgba(255,200,120,${0.12 * P.s})`); sun.addColorStop(1, 'rgba(255,240,200,0.06)'); ctx.fillStyle = sun; ctx.fillRect(0, 0, vw, vh);
  ctx.restore();
  ctx.beginPath(); nearTop.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = '#2a1608'; ctx.lineWidth = Math.max(1, s * 0.22); ctx.stroke(); ctx.strokeStyle = '#a0703c'; ctx.lineWidth = Math.max(0.6, s * 0.1); ctx.stroke();
  seaNames(t, P);
  const an = seaP(SEA.HL - 2.0, shHB(SEA.HL - 2.0), shDeck(SEA.HL - 2) - 0.3); ctx.save(); ctx.translate(an[0], an[1] + 0.2 * s); ctx.strokeStyle = '#2c2c34'; ctx.lineWidth = Math.max(0.8, s * 0.14); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 1.0 * s); ctx.moveTo(-0.45 * s, 0.75 * s); ctx.quadraticCurveTo(0, 1.25 * s, 0.45 * s, 0.75 * s); ctx.moveTo(-0.3 * s, 0.22 * s); ctx.lineTo(0.3 * s, 0.22 * s); ctx.stroke(); ctx.restore();
  // foam at the water line
  ctx.beginPath(); us.forEach((u, i) => { const uu = Math.min(u, SEA.HL - 0.9), p = seaP(uu, shHB(uu) * 0.92 + 0.15, 0.05 * Math.sin(t * 3 + u)); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.strokeStyle = seaC(P.foam, 0.7); ctx.lineWidth = Math.max(1, s * 0.28); ctx.stroke();
  if (tp) seaTentDraw(tp, true, piv, 0);
  ctx.restore();
  if (tp && tp.length > 2) { const b = ip(...tp[0][0].slice(0, 2), 0); seaFoamRing(b, IS * 1.6, t, P, 0.8); }
}
function seaFoamRing(c, r, t, P, a) { if (a <= 0.01) return; ctx.save(); ctx.beginPath(); ctx.ellipse(c[0], c[1], r * 1.02, r * 0.42, 0, 0, 7); ctx.strokeStyle = seaC(P.foam, 0.55 * a); ctx.lineWidth = Math.max(1, r * 0.07); ctx.stroke();
  for (let i = 0; i < 40; i++) { const an = i / 40 * 2 * PI + 0.3 * Math.sin(t * 0.7 + i), rr = r * (0.92 + 0.22 * hash(i, 8602) + 0.08 * Math.sin(t * 4 + i * 1.7)); ctx.beginPath(); ctx.ellipse(c[0] + Math.cos(an) * rr, c[1] + Math.sin(an) * rr * 0.42, r * (0.05 + 0.06 * hash(i, 8603)), r * (0.025 + 0.02 * hash(i, 8604)), 0, 0, 7); ctx.fillStyle = seaC(P.foam, a * (0.5 + 0.4 * hash(i, 8601))); ctx.fill(); } ctx.restore(); }
function seaSplash(c, size, u, P, sd) {                                                           // a burst of water: c screen point, size px, u 0..1
  if (u <= 0 || u >= 1) return; ctx.save();
  for (let i = 0; i < 46; i++) { const an = -PI / 2 + (hash(i, sd) - 0.5) * 2.4, sp = size * (0.6 + 0.9 * hash(i, sd + 1)), x = c[0] + Math.cos(an) * sp * u * 1.3, y = c[1] + Math.sin(an) * sp * u * 1.6 + size * 2.2 * u * u, r = Math.max(0.6, size * (0.03 + 0.05 * hash(i, sd + 2)) * (1 - 0.5 * u));
    ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = seaC(P.foam, 0.85 * (1 - u)); ctx.fill(); }
  ctx.beginPath(); ctx.ellipse(c[0], c[1], size * (0.5 + 0.9 * u), size * (0.18 + 0.3 * u), 0, 0, 7); ctx.strokeStyle = seaC(P.foam, 0.7 * (1 - u)); ctx.lineWidth = Math.max(1, size * 0.08); ctx.stroke();
  ctx.restore();
}
function seaEyeUp(t, P) {                                                                          // the Kraken's head out of the water beside the ship: the mantle towers, the eye at the surface
  const e = clamp(sv('eyA', 0)); if (e <= 0.005) return; const u = sv('eyU', -12.5), v = sv('eyV', -6), sz = sv('eyS', 0.85), base = seaW(u, v, 0), c0 = ip(base[0], base[1], 0), k = IS * sz;
  const rise = eInOut3(e), z0 = lerp(-19, -0.2, rise), c = ip(base[0], base[1], z0);
  ctx.save(); const W = k * (1.5 + 7.0 * clamp(rise * 1.6)), wl = c0[1];                                                      // keep what is above the water: the band above the water line, and the near half of the ring where it breaks the surface
  ctx.beginPath(); ctx.rect(c0[0] - W * 2, -vh, W * 4, wl + vh); ctx.ellipse(c0[0], wl, W, W * 0.42, 0, 0, PI); ctx.clip();
  seaKraken(c, k, { noArms: 1, pose: 1, dir: 1, eye: sv('eyOpen', 1), look: sv('eyLook', 0), dil: sv('eyDil', 0), key: sv('keyG', 0), ph: t * 0.8 }, t);
  ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 10; i++) { const x = c[0] + (hash(i, 8701) - 0.5) * W * 1.3, yy = c[1] - 15 * k * hash(i, 8702), L = (1 + 2 * hash(i, 8703)) * k, ph = (t * 0.9 + hash(i, 8704)) % 1;     // water running down its skin
    ctx.beginPath(); ctx.moveTo(x, yy + L * ph); ctx.lineTo(x + k * 0.05, yy + L * ph + L * 0.35); ctx.strokeStyle = `rgba(190,240,255,${0.22 * rise * (1 - ph)})`; ctx.lineWidth = Math.max(0.6, k * 0.12); ctx.stroke(); }
  ctx.restore();
  seaFoamRing([c0[0], wl], W * 0.95, t, P, 0.9 * clamp(e * 3));
  const sp = sv('eySpl', 0); if (sp > 0 && sp < 1) seaSplash([c0[0], wl], W * 1.1, sp, P, 8711);
  if (sv('eyOpen', 1) > 0.05) { const ec = [c[0], c[1] - k * 1.0]; seaEmit(() => { glow16(ec, k * 6, '255,170,40', 0.35 * rise); if (sv('keyG', 0) > 0.01) { glow16(ec, k * 2.2, '255,30,50', 0.95 * sv('keyG', 0)); glow16(ec, k * 0.9, '255,200,200', 0.7 * sv('keyG', 0)); } }); }
}
function seaZeroFall(t, P) {                                                                       // Zero lands: a column of sea water falls with him, and splashes on the deck
  const land = sv('zsLand', 1), sp = sv('zsSpl', 0); const u = sv('zsU', -1.5), v = sv('zsV', 0.3), deck = seaP(u, v, shDeck(u));
  if (land < 0.999 && sv('zsA', 0) > 0.01) { const top = seaP(u, v, shDeck(u) + 40), cur = seaP(u, v, shDeck(u) + (1 - eInOut3(land)) * 22 + 0.6); ctx.save(); const g = ctx.createLinearGradient(0, top[1], 0, cur[1]); g.addColorStop(0, 'rgba(120,210,240,0)'); g.addColorStop(1, 'rgba(150,225,250,0.75)');
    ctx.beginPath(); ctx.moveTo(top[0] - IS * 0.5, top[1]); ctx.lineTo(top[0] + IS * 0.5, top[1]); ctx.lineTo(cur[0] + IS * 1.0, cur[1]); ctx.lineTo(cur[0] - IS * 1.0, cur[1]); ctx.closePath(); ctx.fillStyle = g; ctx.fill(); ctx.restore(); }
  if (sp > 0 && sp < 1) seaSplash([deck[0], deck[1]], IS * 2.6, sp, P, 8721);
  const pud = clamp(sv('zsPud', 0)); if (pud > 0.01) { ctx.beginPath(); ctx.ellipse(deck[0], deck[1], IS * 1.6, IS * 0.45, 0, 0, 7); ctx.fillStyle = `rgba(120,200,230,${0.35 * pud})`; ctx.fill(); }
}

// ---------------------------------------------------------------- frame
function renderSea(t) {
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  IS = cam.z; ICX = cam.x; ICY = cam.y; ICZ = 0; SEAEMIT = []; DGEMIT = []; DGLIGHTS = [];
  const P = seaPal(), E = seaEdges(t);
  seaSky(t, P);
  seaTopBase(t, P, E); seaFaces(t, P, E); seaAbyss();
  const K = SEA; SEATQ = seaTopQuad(t, E); SEAFC = [dgScreen(E.A.concat([[0, 0, K.ZB], [K.X0, 0, K.ZB]])), dgScreen(E.B.concat([[0, K.Y0, K.ZB], [0, 0, K.ZB]]))];
  ctx.save(); seaClipFaces(); seaFloor(t, P); seaLife(t, P); ctx.restore();
  seaKrakenAt(t, P, true);
  ctx.save(); seaPath(SEATQ); ctx.clip(); ctx.globalAlpha = 0.85; seaHullUnder(t, P); seaTentUnder(t); ctx.restore();
  seaSand(t, P);
  seaTopOver(t, P, E); seaShadowTop(t, P); seaGlass(t, P, E); seaShipShadow(t, P);
  if (sv('eyV', -6) < 0) seaEyeUp(t, P);
  seaShip(t, P); seaZeroFall(t, P);
  if (sv('eyV', -6) >= 0) seaEyeUp(t, P);
  for (const f of DGEMIT) f(); for (const f of SEAEMIT) f();
  if (P.s > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(255,150,70,${0.35 * P.s})`; ctx.fillRect(0, 0, vw, vh); ctx.restore(); }
  const dk = clamp(sv('seaDark', 0)); if (dk > 0.001) { ctx.fillStyle = `rgba(0,6,16,${dk})`; ctx.fillRect(0, 0, vw, vh); }
  post23(t);
}
// ---------------------------------------------------------------- the transition (in the dungeon, at the gate): the red key goes into the gem, the doors open, the sea comes in
// Keys: kIn (the key goes from Zero's hand into the gem, 0..1), sbA (the flood out of the doorway, 0..1), sbWall (the wave over the wall, 0..1)
function sbSil(pts) { ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); }
function dgTopG20(t) {
  const out = [], ki = clamp(sv('kIn', 0)), u = clamp(sv('sbA', 0)), wv = clamp(sv('sbWall', 0));
  if (ki > 0.01) out.push({ k: 1e4 + 1.5, fn: () => { const zt = gtV(0, 1.75, 6.8 + 1.35), a = [zt[0] + IS * 0.55, zt[1] - IS * 0.6], b = gtV(0, GT.dd + 0.05, 5.75), e = eInOut3(ki);
    const p = [lerp(a[0], b[0], e), lerp(a[1], b[1], e) - IS * 0.8 * Math.sin(PI * e)]; dgKey19(p, IS * (0.55 - 0.15 * e), 1, lerp(-0.9, 1.57, e));
    if (ki > 0.97) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(b, IS * 2.2, '255,40,60', 0.8); ctx.restore(); } } });
  if (u > 0.005) out.push({ k: 1e4 + 3, fn: () => {                                              // the flood out of the doorway: a wide, churning mass of sea water coming at us
    const D = GT.dd, R = 1.0 + 19 * eOut3(u), N = 30, ridge = [], L = [], Rr = [], e = eOut3(u);
    const hwAt = x => 1.6 + 9.5 * Math.pow(x, 0.75) * e + 0.5 * Math.sin(x * 9 + t * 5), hAt = x => lerp(4.5 * Math.min(1, u * 5), 2.0, Math.pow(x, 0.55)) + (x > 0.7 ? 2.8 * Math.sin(PI * (x - 0.7) / 0.3) : 0) + 0.35 * Math.sin(t * 8 + x * 16);
    for (let i = 0; i <= N; i++) { const x = i / N, d = D + R * x; ridge.push(gtV(0.5 * Math.sin(t * 3 + x * 6), d, hAt(x))); L.push(gtV(-hwAt(x), d, 0.2 + 0.6 * (1 - x))); Rr.push(gtV(hwAt(x), d, 0.2 + 0.6 * (1 - x))); }
    const front = gtV(0, D + R + 1.0, 0.6);
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const g = ctx.createLinearGradient(0, ridge[0][1] - IS * 3, 0, front[1]); g.addColorStop(0, '#0d3f78'); g.addColorStop(0.45, '#1f7fbf'); g.addColorStop(1, '#5fd0ee');
    sbSil(L.concat([front], Rr.slice().reverse())); ctx.fillStyle = g; ctx.fill();
    sbSil(ridge.concat([front], Rr.slice().reverse())); ctx.fill(); sbSil(ridge.concat([front], L.slice().reverse())); ctx.fill();
    for (let k = 0; k < 14; k++) { const sx = (k / 13 - 0.5) * 2, ph = (t * 1.6 + hash(k, 8821)) % 1; ctx.beginPath();                 // foam streaks running with the flow
      for (let i = 0; i <= 12; i++) { const x = clamp(ph * 0.6 + i / 12 * 0.5); const q = gtV(sx * hwAt(x) * 0.85, D + R * x, 0.3 + (hAt(x) - 0.3) * (1 - Math.abs(sx)) * 0.9); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }
      ctx.strokeStyle = `rgba(235,252,255,${0.35 + 0.35 * hash(k, 8822)})`; ctx.lineWidth = Math.max(1, IS * (0.12 + 0.18 * hash(k, 8823))); ctx.stroke(); }
    for (const [arr, w, a2] of [[L, 0.45, 0.85], [Rr, 0.45, 0.85]]) { ctx.beginPath(); arr.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = `rgba(240,252,255,${a2})`; ctx.lineWidth = Math.max(1.5, IS * w); ctx.stroke(); }
    for (let i = 0; i < 110; i++) { const x = Math.pow(hash(i, 8801), 0.6), d = D + R * x, hw = hwAt(x), q = gtV((hash(i, 8802) - 0.5) * 2.2 * hw, d, 0.3 + hAt(x) * hash(i, 8803)), r = IS * (0.1 + 0.3 * hash(i, 8804));
      ctx.beginPath(); ctx.arc(q[0], q[1] - IS * Math.abs(Math.sin(t * 5 + i)) * 1.2, r, 0, 7); ctx.fillStyle = `rgba(255,255,255,${0.5 + 0.45 * hash(i, 8805)})`; ctx.fill(); }
    const cg = ctx.createRadialGradient(front[0], front[1] - IS * 2.5, 0, front[0], front[1] - IS * 2.5, IS * 9); cg.addColorStop(0, 'rgba(255,255,255,0.8)'); cg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = cg; ctx.beginPath(); ctx.arc(front[0], front[1] - IS * 2.5, IS * 9, 0, 7); ctx.fill();
    const dg = gtV(0, D, 2.4), mg = ctx.createRadialGradient(dg[0], dg[1], 0, dg[0], dg[1], IS * 4.5); mg.addColorStop(0, 'rgba(230,250,255,0.9)'); mg.addColorStop(1, 'rgba(230,250,255,0)'); ctx.fillStyle = mg; ctx.beginPath(); ctx.arc(dg[0], dg[1], IS * 4.5, 0, 7); ctx.fill();
    ctx.restore(); } });
  if (wv > 0.005) out.push({ k: 1e4 + 5, fn: () => {                                              // the wave rises over the wall, curls, and swallows the goblin on it
    const H = 2.0 + 10.5 * eInOut3(wv), N = 36, crest = [], lip = [];
    for (let i = 0; i <= N; i++) { const x = i / N, s = -13 + 26 * x, prof = 1 - 0.55 * Math.pow(Math.abs(x - 0.5) * 2, 1.6), h = H * prof + 0.7 * Math.sin(x * 13 + t * 6) + 0.4 * Math.sin(x * 31 - t * 9);
      crest.push(gtV(s, 3.0 + 1.2 * prof * wv, h)); lip.push(gtV(s, 3.0 + 1.2 * prof * wv + 0.9, h - 1.6 * prof)); }
    const b0 = gtV(14, 9.5, -2), b1 = gtV(-14, 9.5, -2); ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const g = ctx.createLinearGradient(0, crest[18][1], 0, b0[1]); g.addColorStop(0, '#e8fbff'); g.addColorStop(0.08, '#5cc8ec'); g.addColorStop(0.45, '#1a6fae'); g.addColorStop(1, '#082a52');
    sbSil(crest.concat([b0, b1])); ctx.fillStyle = g; ctx.fill();
    ctx.beginPath(); lip.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = 'rgba(6,40,80,0.45)'; ctx.lineWidth = Math.max(3, IS * 1.4); ctx.stroke();
    for (let k = 0; k < 18; k++) { const x0 = hash(k, 8831), q0 = crest[Math.floor(x0 * N)], q1 = [q0[0] + (hash(k, 8832) - 0.5) * IS * 2, q0[1] + IS * (3 + 6 * hash(k, 8833))]; ctx.beginPath(); ctx.moveTo(q0[0], q0[1] + IS * 0.4); ctx.quadraticCurveTo(q0[0] + IS * 0.8, (q0[1] + q1[1]) / 2, q1[0], q1[1]);
      ctx.strokeStyle = `rgba(230,250,255,${0.25 + 0.3 * hash(k, 8834)})`; ctx.lineWidth = Math.max(1, IS * 0.25); ctx.stroke(); }
    ctx.beginPath(); crest.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = 'rgba(255,255,255,0.97)'; ctx.lineWidth = Math.max(3, IS * 0.8); ctx.stroke();
    for (let i = 0; i < 90; i++) { const q = crest[Math.floor(hash(i, 8811) * N)], r = IS * (0.12 + 0.35 * hash(i, 8812)); ctx.beginPath(); ctx.arc(q[0] + (hash(i, 8813) - 0.5) * IS * 2.5, q[1] - IS * (0.3 + 3.0 * hash(i, 8814)) * (0.5 + 0.5 * Math.sin(t * 6 + i)), r, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.88)'; ctx.fill(); }
    ctx.restore(); } });
  return out;
}
