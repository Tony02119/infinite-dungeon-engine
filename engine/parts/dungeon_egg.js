// =================================================================== INFINITE DUNGEON · Day 6 (28 Nov 2026): the Dragon King's egg, and Kars the parrot
// Votes of Day 5: Instagram @forddenbow, the Dragon King who killed us, but reborn from an egg, to raise him in the dungeon he was protecting (169 likes);
// TikTok Kars: a best friend for Ginger, a tiny parrot that repeats words and spits fireballs. Zero digs under the 22,990 coins and finds the egg; the egg needs fire;
// Kars spits on it; at midnight a thief comes for the egg, Zero whispers "thief", Kars shouts it and sets the treasure room on fire; Ginger catches the thief.
// ST keys · egg: egP ([x, y, z] base) egA (0..1) egS (size, 1) egGlow (0..1 heat) egCrack (0..1) egEye (0..1 the eye opens in the crack) egWob (0..1 it moves) egHalo (0..1 extra glow)
//   egWing (0..1 the shadow of wings on the back wall of the treasure room: the hidden clue) egLip (0..1 a small heap of coins in front of the egg)
//   dgDig0 (0..1 the big heap is dug out) digP ([x, y, z]) digS (0..1 coins fly out of the hole)
//   Kars: kx ky kz (or kG 1: on Ginger's shoulder) kf (facing) kA kFly (0..1 flapping) kph (flap phase) kSpit (0..1 beak open, head forward) kExc (0..1 excited) kSleep (0..1)
//   fireballs: fb (0..1 progress) fbS fbT ([x, y, z]) fbA · fb2 fbS2 fbT2 · kBurst (seconds since the burst began: fireballs everywhere in the treasure room) kBurstN
//   vFire (0..1 the treasure room burns) · lgA (0..1 the legend: a dragon of fire over the mountain) lgP ([x, y, z]) lgS (px per unit)
// dgLab entries with bub: 1 are speech bubbles (no leader line).
const EGH = 1.55, EGW = 0.52;
function dgEggPath() { ctx.beginPath(); ctx.ellipse(0, -0.62, EGW, 0.93, 0, PI, 2 * PI); ctx.ellipse(0, -0.62, EGW, 0.62, 0, 0, PI); ctx.closePath(); }
function dgEgg(P, o) {
  o = o || {}; const t = o.t || 0, a = clamp(o.a ?? 1), k = o.s || 1, glow = clamp(o.glow || 0), crack = clamp(o.crack || 0), eye = clamp(o.eye || 0), wob = clamp(o.wob || 0), halo = clamp(o.halo || 0); if (a <= 0.01) return null;
  const c = ip(P[0], P[1], P[2]), s = IS * k, beat = 0.5 + 0.5 * Math.pow(Math.max(0, Math.sin(t * 5.2)), 6), hot = clamp(glow * (0.8 + 0.2 * beat));
  const gz = o.gz ?? P[2], hgt = Math.max(0, P[2] - gz); dgShadow([P[0], P[1], gz], 0.75 * k * (1 + 0.04 * hgt), 0.45 * a / (1 + 0.08 * hgt));
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(c[0], c[1]); ctx.scale(s, s);
  const rot = wob * (0.07 * Math.sin(t * 17) + 0.05 * Math.sin(t * 29 + 1)) + (o.tilt || 0); ctx.rotate(rot); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  dgEggPath(); const g = ctx.createRadialGradient(-0.16, -0.95, 0.05, 0, -0.7, 1.0);
  g.addColorStop(0, `rgb(${lerp(120, 255, hot) | 0},${lerp(34, 150, hot) | 0},${lerp(40, 60, hot) | 0})`); g.addColorStop(0.45, `rgb(${lerp(78, 196, hot) | 0},${lerp(16, 52, hot) | 0},${lerp(28, 26, hot) | 0})`); g.addColorStop(1, `rgb(${lerp(26, 92, hot) | 0},${lerp(6, 14, hot) | 0},${lerp(14, 16, hot) | 0})`);
  ctx.fillStyle = g; ctx.fill();
  ctx.save(); dgEggPath(); ctx.clip();
  for (let r = 0; r < 9; r++) { const y = -0.1 - r * 0.17, off = (r % 2) * 0.09; for (let i = -4; i <= 4; i++) { const x = i * 0.18 + off; ctx.beginPath(); ctx.arc(x, y, 0.1, 0.15 * PI, 0.85 * PI); ctx.strokeStyle = `rgba(${lerp(10, 90, hot) | 0},${lerp(2, 20, hot) | 0},4,0.55)`; ctx.lineWidth = 0.022; ctx.stroke(); } }
  const vein = (pts, w) => { ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = `rgba(255,${lerp(150, 230, hot) | 0},${lerp(60, 140, hot) | 0},${0.22 + 0.78 * hot})`; ctx.lineWidth = w; ctx.stroke(); };
  for (const V of [[[-0.42, -0.2], [-0.3, -0.42], [-0.34, -0.66], [-0.2, -0.9]], [[0.4, -0.16], [0.3, -0.4], [0.38, -0.62], [0.26, -0.86], [0.3, -1.06]], [[-0.06, -0.04], [0.02, -0.26], [-0.08, -0.44]], [[-0.2, -1.2], [-0.08, -1.32], [-0.12, -1.46]]]) vein(V, 0.03 + 0.02 * hot);
  const cl = crack; if (cl > 0.01) { const C = [[0.06, -1.42], [0.0, -1.24], [0.12, -1.1], [0.02, -0.94], [0.14, -0.8], [0.05, -0.66]], n = Math.max(2, Math.ceil(C.length * cl)); ctx.beginPath(); C.slice(0, n).forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]));
    ctx.strokeStyle = 'rgba(20,4,4,0.95)'; ctx.lineWidth = 0.07; ctx.stroke(); ctx.strokeStyle = `rgba(255,${lerp(200, 250, hot) | 0},150,${0.6 + 0.4 * hot})`; ctx.lineWidth = 0.028; ctx.stroke();
    if (cl > 0.5) { ctx.beginPath(); ctx.moveTo(0.12, -1.1); ctx.lineTo(0.3, -1.04); ctx.lineTo(0.36, -0.92); ctx.moveTo(0.02, -0.94); ctx.lineTo(-0.18, -0.9); ctx.lineTo(-0.26, -0.78); ctx.strokeStyle = 'rgba(20,4,4,0.9)'; ctx.lineWidth = 0.05; ctx.stroke(); ctx.strokeStyle = 'rgba(255,230,150,0.9)'; ctx.lineWidth = 0.02; ctx.stroke(); } }
  if (eye > 0.01) { const ex = 0.08, ey = -1.0, ew = 0.17, eh = 0.085 * eye; ctx.beginPath(); ctx.ellipse(ex, ey, ew + 0.03, eh + 0.03, -0.12, 0, 2 * PI); ctx.fillStyle = '#12040a'; ctx.fill();
    ctx.beginPath(); ctx.ellipse(ex, ey, ew, eh, -0.12, 0, 2 * PI); const gi = ctx.createRadialGradient(ex, ey, 0.01, ex, ey, ew); gi.addColorStop(0, '#fff6b0'); gi.addColorStop(0.5, '#ffc21a'); gi.addColorStop(1, '#d06a08'); ctx.fillStyle = gi; ctx.fill();
    ctx.beginPath(); ctx.ellipse(ex + 0.01, ey, 0.022, Math.max(0.002, eh * 0.95), -0.12, 0, 2 * PI); ctx.fillStyle = '#120404'; ctx.fill(); }
  ctx.beginPath(); ctx.ellipse(-0.2, -1.05, 0.08, 0.22, 0.35, 0, 2 * PI); ctx.fillStyle = `rgba(255,${lerp(150, 240, hot) | 0},${lerp(150, 200, hot) | 0},${0.16 + 0.14 * hot})`; ctx.fill();
  ctx.restore();
  dgEggPath(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035; ctx.stroke();
  ctx.restore();
  const mid = ip(P[0], P[1], P[2] + 0.75 * k), lv = clamp(0.35 * hot + halo + 0.25 * eye);
  dgEmitC(o.clip, () => { glow16(mid, s * (1.6 + 1.6 * hot + 1.2 * halo), '255,140,50', 0.18 + 0.5 * hot + 0.5 * halo); if (eye > 0.01) glow16(ip(P[0], P[1], P[2] + 1.0 * k), s * 0.7, '255,220,90', 0.6 * eye);
    if (hot > 0.3) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 10; i++) { const u = (t * 0.7 + hash(i, 9601)) % 1, q = ip(P[0] + (hash(i, 9602) - 0.5) * 0.9 * k, P[1] + (hash(i, 9603) - 0.5) * 0.9 * k, P[2] + (0.3 + 1.6 * u) * k);
      ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.8, s * 0.035 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(255,${180 + 60 * hash(i, 9604) | 0},90,${(hot - 0.3) * (1 - u)})`; ctx.fill(); } ctx.restore(); } });
  if (lv > 0.01) dgLight(mid, IS * (5 + 7 * lv), [255, 150, 70], 0.55 * lv, o.lclip);
  return { top: ip(P[0], P[1], P[2] + EGH * k), mid };
}
// ---------------------------------------------------------------- Kars, the tiny parrot that repeats everything and spits fireballs
function dgParrot(P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, k = o.k || 1, a = clamp(o.a ?? 1), fly = clamp(o.fly || 0), spit = clamp(o.spit || 0), exc = clamp(o.exc || 0), sleep = clamp(o.sleep || 0), ph = o.ph ?? t * 22; if (a <= 0.01) return null;
  if (fly < 0.5 && !o.noShadow) dgShadow(P, 0.18 * k, 0.3 * a);
  const bob = fly * 0.05 * Math.sin(ph) + exc * 0.06 * Math.abs(Math.sin(t * 13)), puff = 1 + 0.12 * exc + 0.05 * sleep;
  let beak = null;
  dgIn(P, f, k, () => {
    ctx.globalAlpha *= a; ctx.translate(0, -bob);
    if (fly < 0.5) { for (const x of [-0.03, 0.04]) { ctx.beginPath(); ctx.moveTo(x, -0.06); ctx.lineTo(x + 0.02, 0); ctx.moveTo(x - 0.03, 0); ctx.lineTo(x + 0.06, 0); ctx.strokeStyle = '#5a5050'; ctx.lineWidth = 0.022; ctx.stroke(); } }
    ctx.beginPath(); ctx.moveTo(-0.06, -0.12); ctx.lineTo(-0.3, 0.12 - 0.08 * fly); ctx.lineTo(-0.24, 0.16 - 0.08 * fly); ctx.lineTo(-0.02, -0.08); ctx.closePath(); dgBlobF('#2f6fe0', 0.018);
    ctx.beginPath(); ctx.moveTo(-0.05, -0.1); ctx.lineTo(-0.22, 0.17 - 0.08 * fly); ctx.lineTo(-0.16, 0.18 - 0.08 * fly); ctx.closePath(); dgBlobF('#f2c230', 0.014);
    const wingF = an => { ctx.save(); ctx.translate(-0.01, -0.24); ctx.rotate(an); ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(-0.08, -0.04, -0.22, 0.02, -0.26, 0.14); ctx.lineTo(-0.18, 0.12); ctx.lineTo(-0.2, 0.2); ctx.lineTo(-0.1, 0.12); ctx.bezierCurveTo(-0.04, 0.1, 0.04, 0.06, 0, 0); ctx.closePath(); dgBlobF('#2fa860', 0.016);
      ctx.beginPath(); ctx.moveTo(-0.02, 0.01); ctx.bezierCurveTo(-0.08, 0.0, -0.16, 0.04, -0.2, 0.1); ctx.strokeStyle = '#f2c230'; ctx.lineWidth = 0.03; ctx.stroke(); ctx.restore(); };
    if (fly > 0.5) wingF(-1.6 + 1.3 * Math.sin(ph) - 0.2);
    ctx.save(); ctx.scale(puff, puff); ctx.beginPath(); ctx.ellipse(0.0, -0.21, 0.12, 0.17, -0.35, 0, 2 * PI); dgBlobF('#e8322a', 0.02);
    ctx.beginPath(); ctx.ellipse(0.04, -0.16, 0.06, 0.1, -0.3, 0, 2 * PI); ctx.fillStyle = 'rgba(255,150,110,0.45)'; ctx.fill(); ctx.restore();
    if (fly <= 0.5) wingF(0.15 + 0.25 * exc * Math.sin(t * 16)); else wingF(-1.3 + 1.3 * Math.sin(ph + 0.4));
    const hx = 0.07 + 0.05 * spit, hy = -0.4 + 0.03 * spit + 0.04 * sleep;
    for (let i = 0; i < 3; i++) { const fl = 0.04 * Math.sin(t * 20 + i * 2) * (0.3 + exc), h = 0.09 + 0.06 * exc + 0.02 * i; ctx.beginPath(); ctx.moveTo(hx - 0.06 + i * 0.03, hy - 0.08); ctx.quadraticCurveTo(hx - 0.1 + i * 0.03 + fl, hy - 0.08 - h * 0.6, hx - 0.08 + i * 0.035 + fl, hy - 0.08 - h); ctx.quadraticCurveTo(hx - 0.03 + i * 0.03, hy - 0.12, hx - 0.01 + i * 0.03, hy - 0.08); ctx.closePath(); dgBlobF(i === 1 ? '#ffd23a' : '#ff8a1e', 0.014); }
    ctx.beginPath(); ctx.arc(hx, hy, 0.105, 0, 2 * PI); dgBlobF('#e8322a', 0.02);
    ctx.beginPath(); ctx.ellipse(hx + 0.045, hy - 0.005, 0.05, 0.042, 0, 0, 2 * PI); ctx.fillStyle = '#fff6ea'; ctx.fill();
    if (sleep > 0.5) { ctx.beginPath(); ctx.moveTo(hx + 0.025, hy); ctx.quadraticCurveTo(hx + 0.05, hy + 0.012, hx + 0.075, hy); ctx.strokeStyle = '#1a1010'; ctx.lineWidth = 0.014; ctx.stroke(); }
    else { ctx.beginPath(); ctx.arc(hx + 0.052, hy - 0.004, 0.022 + 0.008 * exc, 0, 2 * PI); ctx.fillStyle = '#141010'; ctx.fill(); ctx.beginPath(); ctx.arc(hx + 0.058, hy - 0.012, 0.007, 0, 2 * PI); ctx.fillStyle = '#fff'; ctx.fill(); }
    const op = 0.02 + 0.09 * spit + 0.03 * clamp(o.talk || 0) * Math.abs(Math.sin(t * 25));
    ctx.beginPath(); ctx.moveTo(hx + 0.085, hy + 0.02); ctx.quadraticCurveTo(hx + 0.13, hy + 0.035 + op, hx + 0.12, hy + 0.06 + op); ctx.quadraticCurveTo(hx + 0.1, hy + 0.05 + op, hx + 0.08, hy + 0.045); ctx.closePath(); dgBlobF('#3a3434', 0.012);
    ctx.beginPath(); ctx.moveTo(hx + 0.08, hy - 0.045); ctx.quadraticCurveTo(hx + 0.2, hy - 0.05, hx + 0.19, hy + 0.04 - 0.02 * spit); ctx.quadraticCurveTo(hx + 0.16, hy + 0.0, hx + 0.085, hy + 0.025); ctx.closePath(); dgBlobF('#f4ead6', 0.014);
    if (spit > 0.2) { ctx.beginPath(); ctx.ellipse(hx + 0.12, hy + 0.035 + op * 0.4, 0.025, 0.018 + op * 0.3, 0, 0, 2 * PI); ctx.fillStyle = `rgba(255,190,60,${spit})`; ctx.fill(); }
    const m = ctx.getTransform(); const bx = hx + 0.16, by = hy + 0.03 + op * 0.5; beak = [m.a * bx + m.c * by + m.e, m.b * bx + m.d * by + m.f];
    if (sleep > 0.5) { ctx.font = '400 0.12px Anton'; ctx.fillStyle = `rgba(255,255,255,${0.6 * sleep})`; const z = (t * 0.6) % 1; ctx.fillText('z', hx + 0.08, hy - 0.2 - 0.15 * z); }
  });
  if (exc > 0.05 || spit > 0.3) { const c = ip(P[0], P[1], P[2] + 0.4 * k); dgEmitC(o.clip, () => glow16([c[0], c[1] - IS * k * 0.12], IS * k * (0.4 + 0.5 * exc), '255,150,40', 0.2 + 0.35 * Math.max(exc, spit))); }
  return { beak };
}
function dgFireball(p, r, t, a, trail) {
  if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = 'lighter';
  if (trail) for (let i = trail.length - 1; i >= 0; i--) { const q = trail[i], u = i / trail.length; ctx.beginPath(); ctx.arc(q[0], q[1], r * (1 - 0.6 * u), 0, 7); ctx.fillStyle = `rgba(255,${(150 - 80 * u) | 0},40,${0.4 * a * (1 - u)})`; ctx.fill(); }
  glow16(p, r * 3.2, '255,140,40', 0.7 * a); ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 7); ctx.fillStyle = `rgba(255,200,80,${a})`; ctx.fill(); ctx.beginPath(); ctx.arc(p[0] - r * 0.2, p[1] - r * 0.2, r * 0.55, 0, 7); ctx.fillStyle = `rgba(255,255,220,${a})`; ctx.fill();
  for (let i = 0; i < 5; i++) { const an = t * 9 + i * 1.26, q = [p[0] + Math.cos(an) * r * 1.05, p[1] + Math.sin(an) * r * 1.05]; ctx.beginPath(); ctx.arc(q[0], q[1], r * 0.35, 0, 7); ctx.fillStyle = `rgba(255,120,30,${0.6 * a})`; ctx.fill(); }
  ctx.restore();
}
function dgArc(S, T, u, h) { return [lerp(S[0], T[0], u), lerp(S[1], T[1], u), lerp(S[2], T[2], u) + h * 4 * u * (1 - u)]; }
function dgShot(S, T, u, a, t, clip, size) {                                                   // one fireball from S to T (world), u 0..1, then a burst
  if (u <= 0 || a <= 0.01) return; const r = IS * (size || 0.16);
  if (u < 1) { const P = dgArc(S, T, u, 0.6), p = ip(P[0], P[1], P[2]), tr = []; for (let i = 1; i <= 6; i++) { const Q = dgArc(S, T, Math.max(0, u - i * 0.035), 0.6); tr.push(ip(Q[0], Q[1], Q[2])); }
    dgEmitC(clip, () => dgFireball(p, r, t, a, tr)); dgLight(p, IS * 3.5, [255, 150, 60], 0.7 * a, clip); }
}
function dgBurst(T, v, t, clip, k) {                                                           // where a fireball lands: a flash and a ring of flames
  if (v <= 0 || v >= 1) return; const p = ip(T[0], T[1], T[2]), e = eOut3(v), s = IS * (k || 1);
  dgEmitC(clip, () => { glow16(p, s * (0.6 + 2.2 * e), '255,170,60', 0.9 * (1 - v)); ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 9; i++) { const an = i / 9 * 2 * PI, q = [p[0] + Math.cos(an) * s * 1.3 * e, p[1] + Math.sin(an) * s * 0.65 * e - s * 0.4 * Math.sin(PI * v)];
    ctx.beginPath(); ctx.arc(q[0], q[1], s * 0.12 * (1 - v), 0, 7); ctx.fillStyle = `rgba(255,${160 + 80 * hash(i, 9701) | 0},70,${1 - v})`; ctx.fill(); } ctx.restore(); });
  dgLight(p, s * 6, [255, 160, 70], 0.9 * (1 - v), clip);
}
function dgFlame(p, h, t, sd, a) {                                                             // one tongue of fire, h pixels tall
  if (a <= 0.01 || h < 1) return; const fl = Math.sin(t * 11 + sd * 7) * 0.18 + Math.sin(t * 17 + sd * 3) * 0.1, w = h * 0.42;
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(p[0], p[1]);
  for (const [sc, col] of [[1, 'rgba(255,90,20,0.85)'], [0.7, 'rgba(255,170,40,0.95)'], [0.4, 'rgba(255,240,170,1)']]) { const hh = h * sc * (1 + 0.12 * Math.sin(t * 13 + sd)), ww = w * sc;
    ctx.beginPath(); ctx.moveTo(-ww, 0); ctx.bezierCurveTo(-ww, -hh * 0.45, -ww * 0.2 + fl * ww, -hh * 0.6, fl * ww * 1.6, -hh); ctx.bezierCurveTo(ww * 0.3 + fl * ww, -hh * 0.55, ww, -hh * 0.4, ww, 0); ctx.quadraticCurveTo(0, h * 0.12 * sc, -ww, 0); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); }
  ctx.restore();
}
function dgVaultFire(v, t, clip) {
  const V = DGV, out = []; if (v <= 0.01) return out;
  const pts = []; for (let i = 0; i < 30; i++) { const x = V.x0 + 0.8 + (-V.x0 - 2.6) * hash(i, 9801), y = V.y0 + 0.6 + (-V.y0 - 1.0) * hash(i, 9802); let z = V.zf; for (const h of V.heaps) { const d = Math.hypot(x - h[0], y - h[1]) / h[2]; if (d < 1) z = Math.max(z, V.zf + h[3] * (1 - d * d) * 0.85 * (ST.dgDig0 != null && h === V.heaps[0] ? 1 - 0.7 * clamp(sv('dgDig0', 0)) : 1)); } pts.push([x, y, z, i]); }
  for (const [x, y, z, i] of pts) { const on = clamp(v * 1.6 - hash(i, 9803) * 0.6); if (on <= 0.01) continue; out.push({ k: x + y + 0.2, fn: () => { const p = ip(x, y, z); dgFlame(p, IS * (0.55 + 0.6 * hash(i, 9804)) * on, t, i, 1); } }); }
  out.push({ k: 50, fn: () => dgEmitC(clip, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(255,110,30,${0.16 * v})`; ctx.fillRect(0, 0, vw, vh); ctx.restore();
    for (let i = 0; i < 26; i++) { const u = (t * 0.5 + hash(i, 9811)) % 1, q = ip(V.x0 * hash(i, 9812), V.y0 * hash(i, 9813), V.zf + 1 + 9 * u); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.8, IS * 0.06 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(255,${150 + 80 * hash(i, 9814) | 0},60,${v * (1 - u)})`; ctx.fill(); ctx.restore(); } }) });
  dgLight(ip(-8.5, -4.5, V.zf + 2), IS * 16, [255, 130, 50], 0.6 * v, [clip]);
  return out;
}
function dgCoinSpray(P, s, t, clip) {                                                         // coins flying out of the hole Zero digs
  if (s <= 0.01) return; for (let i = 0; i < 26; i++) { const per = 0.55 + 0.3 * hash(i, 9901), u = ((t + hash(i, 9902) * per) % per) / per, an = hash(i, 9903) * 2 * PI, sp = 1.2 + 1.6 * hash(i, 9904), vz = 3.2 + 2.2 * hash(i, 9905), T = u * per;
    const q = ip(P[0] + Math.cos(an) * sp * T, P[1] + Math.sin(an) * sp * T, P[2] + vz * T - 4.9 * T * T); if (P[2] + vz * T - 4.9 * T * T < P[2] - 1.2) continue; const fl = Math.abs(Math.sin(t * 14 + i));
    ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.1 * s, IS * 0.1 * s * (0.25 + 0.75 * fl), 0, 0, 2 * PI); ctx.fillStyle = fl > 0.7 ? '#fff1a6' : '#f2b827'; ctx.fill(); ctx.strokeStyle = 'rgba(90,50,0,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.015); ctx.stroke(); }
}
function dgWingShadow(v) {                                                                    // the hidden clue: the egg's shadow on the back wall has wings
  if (v <= 0.01 || typeof DGFORMS === 'undefined') return; const V = DGV, E = ST.egP || [-9.5, -4.6, V.zf]; dgPY(V.y0, () => { ctx.save(); ctx.globalAlpha *= 0.82 * v; dgSil(DGFORMS[5], E[0] + 0.3, V.zf + 0.2, 1.75); ctx.restore(); });
}
function dgBubble(L, age, p) {                                                                // a speech bubble
  const e = eOutBack(clamp(age / 0.22), 1.8), px = L.size || 30, q = [p[0] + (L.dx || 0), p[1] + (L.dy ?? -50)];
  ctx.save(); ctx.globalAlpha = clamp(age / 0.06) * (L.t1 != null ? clamp((L.t1 - (age + (L.t0 || 0))) / 0.15) : 1); ctx.translate(q[0], q[1]); ctx.rotate((L.rot || 0) * PI / 180); ctx.scale(e, e);
  ctx.font = `400 ${px}px Anton`; const w = ctx.measureText(L.text).width, h = px * 1.15, pad = px * 0.35;
  ctx.beginPath(); ctx.roundRect(-w / 2 - pad, -h / 2 - pad * 0.6, w + 2 * pad, h + pad * 1.2, px * 0.45); const tx = -(L.dx || 0) * 0.35, ty = h / 2 + pad * 0.6; ctx.moveTo(tx - px * 0.25, ty - 1); ctx.lineTo(tx + px * 0.05, ty + px * 0.55); ctx.lineTo(tx + px * 0.3, ty - 1);
  ctx.fillStyle = L.bg || '#fff'; ctx.strokeStyle = '#0a0a0a'; ctx.lineWidth = Math.max(2.5, px * 0.09); ctx.lineJoin = 'round'; ctx.stroke(); ctx.fill();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = L.col || '#111'; ctx.fillText(L.text, 0, px * 0.05); ctx.restore();
}
function dgLegend(t) {                                                                         // a dragon of fire over the mountain: the old story
  const a = clamp(sv('lgA', 0)); if (a <= 0.01 || typeof DGFORMS === 'undefined') return; const P = ST.lgP || [0, 0, 40], p = ip(P[0], P[1], P[2]), F = DGFORMS[5], sc = sv('lgS', 60) * (1 + 0.01 * Math.sin(t * 2));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(p[0], p[1]); ctx.scale(sc, -sc); ctx.translate(-0.3, 0);
  for (const pass of [0, 1]) { ctx.save(); if (pass === 0) { ctx.filter = `blur(${Math.max(2, sc * 0.18)}px)`; ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = ctx.strokeStyle = 'rgba(255,90,30,0.75)'; } else { ctx.fillStyle = ctx.strokeStyle = 'rgba(70,8,14,0.78)'; }
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (const q of F.P) { ctx.beginPath(); if (q[0] === 'E') { ctx.ellipse(q[1], q[2], q[3], q[4], q[5] || 0, 0, 2 * PI); ctx.fill(); } else if (q[0] === 'C') { ctx.moveTo(q[1], q[2]); ctx.lineTo(q[3], q[4]); ctx.lineWidth = q[5]; ctx.stroke(); } else { q[1].forEach((r, i) => i ? ctx.lineTo(r[0], r[1]) : ctx.moveTo(r[0], r[1])); ctx.closePath(); ctx.fill(); } }
    ctx.restore(); }
  for (const e of F.eye) { ctx.beginPath(); ctx.ellipse(e[0], e[1], 0.16, 0.08, 0, 0, 2 * PI); ctx.fillStyle = `rgba(255,220,90,${0.9 + 0.1 * Math.sin(t * 3)})`; ctx.fill(); }
  ctx.restore();
}
// ---------------------------------------------------------------- the egg falls from the sky (28 Nov, Tony): a trail of fire, the impact, a crater, smoke
function dgEggTrail(P, dz, a, t, clip) {
  if (a <= 0.01 || dz <= 0.2) return; const m = Math.min(dz, 30), top = ip(P[0], P[1], P[2] + 0.8), far = ip(P[0] - 0.12 * m, P[1] - 0.12 * m, P[2] + 0.8 + m * 0.9);
  dgEmitC(clip, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
    for (const [w, col] of [[IS * 1.4, `rgba(255,90,20,${0.35 * a})`], [IS * 0.8, `rgba(255,170,50,${0.6 * a})`], [IS * 0.3, `rgba(255,245,200,${0.9 * a})`]]) { const g = ctx.createLinearGradient(top[0], top[1], far[0], far[1]); g.addColorStop(0, col); g.addColorStop(1, 'rgba(255,80,20,0)'); ctx.strokeStyle = g; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(top[0], top[1]); ctx.lineTo(far[0], far[1]); ctx.stroke(); }
    glow16(ip(P[0], P[1], P[2] + 0.8), IS * 2.6, '255,150,50', 0.8 * a);
    for (let i = 0; i < 14; i++) { const u = (t * 3 + hash(i, 9951)) % 1, q = [lerp(top[0], far[0], u) + (hash(i, 9952) - 0.5) * IS * 0.8, lerp(top[1], far[1], u)]; ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(1, IS * 0.12 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(255,${150 + 80 * hash(i, 9953) | 0},60,${a * (1 - u)})`; ctx.fill(); }
    ctx.restore(); });
  dgLight(ip(P[0], P[1], P[2] + 0.8), IS * 10, [255, 150, 60], 0.8 * a, clip);
}
function dgEggImpact(P, u, t, clip) {
  if (u <= 0 || u >= 1) return; const q = ip(P[0], P[1], P[2]), e = eOut3(u), s = IS;
  dgEmitC(clip, () => { ctx.save(); glow16(q, s * (2 + 6 * e), '255,190,90', 0.9 * (1 - u) * (1 - u));
    ctx.beginPath(); ctx.ellipse(q[0], q[1], s * (1 + 6 * e), s * (0.5 + 3 * e), 0, 0, 2 * PI); ctx.strokeStyle = `rgba(255,236,200,${0.8 * (1 - u)})`; ctx.lineWidth = Math.max(2, s * 0.25 * (1 - u)); ctx.stroke(); ctx.restore(); });
  for (let i = 0; i < 16; i++) { const an = hash(i, 9961) * 2 * PI, sp = 2 + 4 * hash(i, 9962), T = u * 1.6, h = 5 * T - 6 * T * T; if (h < -0.2) continue; const r = ip(P[0] + Math.cos(an) * sp * T, P[1] + Math.sin(an) * sp * T, P[2] + Math.max(0, h));
    ctx.beginPath(); ctx.arc(r[0], r[1], Math.max(1, s * 0.13 * (0.6 + hash(i, 9963))), 0, 7); ctx.fillStyle = i % 3 ? '#6a5a4a' : '#3a2e26'; ctx.fill(); }
  for (let i = 0; i < 12; i++) { const an = i / 12 * 2 * PI, rr = 1 + 3.5 * e, r = ip(P[0] + Math.cos(an) * rr, P[1] + Math.sin(an) * rr, P[2] + 0.4 + 1.2 * e * hash(i, 9964)); ctx.beginPath(); ctx.arc(r[0], r[1], s * (0.4 + 0.9 * e), 0, 7); ctx.fillStyle = `rgba(150,140,125,${0.55 * (1 - u)})`; ctx.fill(); }
  dgLight(q, s * 14, [255, 180, 90], 1.2 * (1 - u), clip);
}
function dgCrater(P, v) {
  if (v <= 0.01) return; dgPZ(P[2] + 0.01, () => { ctx.save(); ctx.globalAlpha *= v; ctx.translate(P[0], P[1]);
    ctx.beginPath(); ctx.ellipse(0, 0, 1.45, 1.45, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(70,52,38,0.75)'; ctx.fill();
    ctx.beginPath(); ctx.ellipse(0, 0, 1.0, 1.0, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(28,20,16,0.85)'; ctx.fill();
    for (let i = 0; i < 9; i++) { const an = i / 9 * 2 * PI + 0.3; ctx.beginPath(); ctx.moveTo(Math.cos(an) * 1.0, Math.sin(an) * 1.0); ctx.lineTo(Math.cos(an + 0.15) * (2.0 + 0.6 * hash(i, 9971)), Math.sin(an + 0.15) * (2.0 + 0.6 * hash(i, 9971))); ctx.strokeStyle = 'rgba(30,22,16,0.7)'; ctx.lineWidth = 0.08; ctx.stroke(); }
    ctx.restore(); });
}
function dgSmoke(P, v, t) {
  if (v <= 0.01) return; for (let i = 0; i < 12; i++) { const u = (t * 0.35 + hash(i, 9981)) % 1, q = ip(P[0] + (hash(i, 9982) - 0.5) * 1.2 + 0.5 * u, P[1] + (hash(i, 9983) - 0.5) * 1.2 - 0.3 * u, P[2] + 0.4 + 4 * u);
    ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.25 + 0.7 * u), 0, 7); ctx.fillStyle = `rgba(110,104,100,${0.42 * v * Math.sin(PI * u)})`; ctx.fill(); }
}
function dgWingGround(P, v) {                                                                   // the hidden clue, outside: the egg's shadow on the ground has wings
  if (v <= 0.01 || typeof DGFORMS === 'undefined') return; const F = DGFORMS[5], g = 0.62;
  dgPZ(P[2] + 0.02, () => { ctx.save(); ctx.globalAlpha *= 0.7 * v; ctx.translate(P[0] - 0.4, P[1] - 0.4); ctx.transform(0.707 * g, -0.707 * g, -0.707 * g, -0.707 * g, 0, 0); ctx.fillStyle = ctx.strokeStyle = '#0b0a14'; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (const q of F.P) { ctx.beginPath(); if (q[0] === 'E') { ctx.ellipse(q[1], q[2], q[3], q[4], q[5] || 0, 0, 2 * PI); ctx.fill(); } else if (q[0] === 'C') { ctx.moveTo(q[1], q[2]); ctx.lineTo(q[3], q[4]); ctx.lineWidth = q[5]; ctx.stroke(); } else { q[1].forEach((r, i) => i ? ctx.lineTo(r[0], r[1]) : ctx.moveTo(r[0], r[1])); ctx.closePath(); ctx.fill(); } }
    ctx.restore(); });
}
// ---------------------------------------------------------------- the actors of Day 6
function dgActorsE(zone, t, clipS, lclip) {
  const out = [];
  if (zone === 'vault') {
    const w = clamp(sv('egWing', 0)); if (w > 0.01) out.push({ k: -999, fn: () => dgWingShadow(w) });
    if (ST.vFire != null) for (const it of dgVaultFire(clamp(sv('vFire', 0)), t, clipS)) out.push(it);
    if (ST.digP != null && sv('digS', 0) > 0.01) { const P = ST.digP; out.push({ k: P[0] + P[1] + 2.5, fn: () => dgCoinSpray(P, clamp(sv('digS', 0)), t, clipS) }); }
  }
  if (ST.egP != null && sv('egA', 1) > 0.01) { const P0 = ST.egP; if (dgZoneOf([P0[0], P0[1], P0[2] + 0.2]) === zone) {
    const dz = Math.max(0, sv('egDz', 0)), P = [P0[0], P0[1], P0[2] + dz], k0 = P0[0] + P0[1] + 1.0;
    const cr = clamp(sv('egCrater', 0)); if (cr > 0.01) out.push({ k: k0 - 2.5, fn: () => dgCrater(P0, cr) });
    const wg = clamp(sv('egWingG', 0)); if (wg > 0.01) out.push({ k: k0 - 2.4, fn: () => dgWingGround(P0, wg) });
    if (dz > 0.2) out.push({ k: k0 + 0.1, fn: () => dgEggTrail(P, dz, clamp(sv('egTrail', 1)), t, clipS) });
    out.push({ k: k0, fn: () => dgEgg(P, { t, a: sv('egA', 1), s: sv('egS', 1), glow: sv('egGlow', 0), crack: sv('egCrack', 0), eye: sv('egEye', 0), wob: sv('egWob', 0), halo: sv('egHalo', 0), tilt: sv('egTilt', 0), gz: P0[2], clip: clipS, lclip }) });
    const hit = clamp(sv('egHit', 0)); if (hit > 0.001 && hit < 0.999) out.push({ k: k0 + 3, fn: () => dgEggImpact(P0, hit, t, clipS) });
    const sm = clamp(sv('egSmoke', 0)); if (sm > 0.01) out.push({ k: k0 + 2, fn: () => dgSmoke(P0, sm, t) });
    const lip = clamp(sv('egLip', 0)); if (lip > 0.01) out.push({ k: k0 + 0.3, fn: () => { dgHeap(P[0] + 0.55, P[1] + 0.55, DGV.zf, 0.95 * lip, 0.55 * lip, 9551, t, 1); } }); } }
  const kpos = () => { if (sv('kG', 0) > 0.5 && ST.gx != null) { const f = sv('gf', 1); return [sv('gx', 0) + 0.05 * f, sv('gy', 0) - 0.05 * f, sv('gz', 0) + 2.12]; } return ST.kx != null ? [sv('kx', 0), sv('ky', 0), sv('kz', 0)] : null; };
  const KP = kpos();
  const KZ = sv('kG', 0) > 0.5 ? Math.min(KP ? KP[2] : 0, sv('gz', 0) + 0.5) : (KP ? Math.max(KP[2] - 3.0, Math.min(KP[2], (ST.egP ? ST.egP[2] : KP[2]) + 0.3)) : 0);
  if (KP && sv('kA', 1) > 0.01 && dgZoneOf([KP[0], KP[1], KZ]) === zone) {
    out.push({ k: KP[0] + KP[1] + (sv('kG', 0) > 0.5 ? 0.6 : 0.3) + (zone === 'vault' ? Math.max(0, KP[2] - DGV.zf) * 0.5 : 0), fn: () => dgParrot(KP, { t, f: sv('kf', 1), k: sv('kS', 1), a: sv('kA', 1), fly: sv('kFly', 0), ph: ST.kph != null ? sv('kph', 0) : t * 22, spit: sv('kSpit', 0), exc: sv('kExc', 0), sleep: sv('kSleep', 0), talk: sv('kTalk', 0), noShadow: sv('kG', 0) > 0.5 || KP[2] > (zone === 'vault' ? DGV.zf + 0.3 : 99), clip: clipS }) }); }
  for (const s of ['', '2', '3']) { if (ST['fb' + s] == null || ST['fbT' + s] == null) continue; const T = ST['fbT' + s], S = ST['fbS' + s] || KP || T; if (dgZoneOf(T) !== zone) continue; const u = sv('fb' + s, 0);
    out.push({ k: 80, fn: () => { dgShot(S, T, Math.min(u, 1), sv('fbA' + s, 1), t, clipS, sv('fbR' + s, 0.16)); if (u > 1) dgBurst(T, clamp((u - 1) / 0.6), t, clipS, 1.2); } }); }
  if (ST.kBurst != null && KP && zone === 'vault') { const b = sv('kBurst', 0), N = Math.round(sv('kBurstN', 14)), V = DGV; if (b > 0) out.push({ k: 81, fn: () => { for (let i = 0; i < N; i++) { const t0 = i * 0.16 + 0.05 * hash(i, 9921), u = (b - t0) / 0.55; if (u <= 0 || u > 2.2) continue;
      const T = [V.x0 + 1 + (-V.x0 - 3) * hash(i, 9922), V.y0 + 0.8 + (-V.y0 - 1.6) * hash(i, 9923), V.zf + 0.3]; if (u < 1) dgShot(KP, T, u, 1, t, clipS, 0.14); else dgBurst(T, clamp((u - 1) / 0.7), t, clipS, 1.0); } } }); }
  return out;
}
