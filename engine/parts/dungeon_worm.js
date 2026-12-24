
// =================================================================== INFINITE DUNGEON - Day 18 (17 Dec 2026): the giant worm, the dragon on its gold, the red key
// Votes of Day 17: Instagram kyleralbert1 (44 likes): "Add a Giant Worm that tunnels through the dungeon freely at its own free will and feeds upon any challengers of
//   the dungeon when hungry. Make this worm have thousands of teeth and the size of 5 trucks". TikTok Tiarnan (4 likes): "add a dragon guarding gold at the bottom of the dungeon".
// ST keys:
//   wtB (0..1 the worm's tunnel, dug along WTP through the rock of the y = 0 face)  wtU (0..1 the worm's head along the tunnel)  wtL (its length, in path fractions, 0.22)
//   dcB (0..1 the gold cave at the bottom: dug, then the gold)  drA (0..1 the dragon)  drE (0..1 one eye opens)  drSm (0..1 smoke from the nostrils)
//   (the cave sits at z -84..-72: set dgZB to -102 so the face does not fade to black there)
//   outside, at the gate (dgTopG18): l8A (0..1 the line of the dead players, compact, up the avenue)  l8Eat (0..1 the worm swallows them, front to back; the last one stays)
//   l8Key (0..1 the last one holds up the red key)  wsA (0..1 the worm rises out of the ground beside the avenue)  wsDive (0..1 it dives onto the line)  wsOpen (0..1 its mouth)
//   wsBack (0..1 it backs away from the last one)
const WTP = [[-23.5, -43.0], [-27.8, -46.6], [-29.4, -52.2], [-29.6, -59.0], [-31.4, -64.4], [-39.0, -65.6], [-47.5, -65.2], [-53.2, -67.0], [-53.6, -70.6], [-52.0, -73.2]];
const DGDC = { x0: -62.0, x1: -34.0, y0: -6.6, zf: -85.0, zc: -72.4 };
const DRP = [-49.5, -3.6];                                                                        // the dragon on the gold
const WSD = 7.2, WSS = 3.1;                                                                        // the worm outside: distance along the avenue, side

function wtPath(u) { const P = WTP, L = []; let tot = 0; for (let i = 1; i < P.length; i++) { const d = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); L.push(d); tot += d; }
  let s = clamp(u) * tot; for (let i = 0; i < L.length; i++) { if (s <= L[i] || i === L.length - 1) { const f = clamp(s / L[i]); return [lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f), Math.atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0])]; } s -= L[i]; } return [P[0][0], P[0][1], 0]; }

function wmMaw(c, R, open, t, front) {                                                            // a round maw full of rings of teeth (screen centre c, radius R px)
  ctx.save(); ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.fillStyle = '#c98676'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, R * 0.06); ctx.stroke();
  const r0 = R * (0.35 + 0.5 * open); ctx.beginPath(); ctx.arc(c[0], c[1], r0, 0, 7); const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], r0); g.addColorStop(0, '#120406'); g.addColorStop(0.7, '#4a0c14'); g.addColorStop(1, '#8a2a30'); ctx.fillStyle = g; ctx.fill();
  for (let ring = 0; ring < 4; ring++) { const rr = r0 * (1 - ring * 0.22), n = 18 + ring * 4, h = rr * 0.22, sp = (ring % 2 ? 1 : -1) * t * 0.6;
    for (let k = 0; k < n; k++) { const a = k / n * 2 * PI + sp, a2 = a + PI / n; ctx.beginPath(); ctx.moveTo(c[0] + Math.cos(a - PI / n * 0.8) * rr, c[1] + Math.sin(a - PI / n * 0.8) * rr); ctx.lineTo(c[0] + Math.cos(a2 - PI / n) * (rr - h), c[1] + Math.sin(a2 - PI / n) * (rr - h)); ctx.lineTo(c[0] + Math.cos(a + PI / n * 0.8) * rr, c[1] + Math.sin(a + PI / n * 0.8) * rr); ctx.closePath();
      ctx.fillStyle = ring ? '#e8e0cc' : '#fbf6e8'; ctx.fill(); ctx.strokeStyle = 'rgba(40,20,20,0.6)'; ctx.lineWidth = Math.max(0.4, R * 0.012); ctx.stroke(); } }
  for (let k = 0; k < 8; k++) { const a = k / 8 * 2 * PI + 0.2; ctx.beginPath(); ctx.moveTo(c[0] + Math.cos(a) * R * 0.97, c[1] + Math.sin(a) * R * 0.97); ctx.lineTo(c[0] + Math.cos(a) * (r0 + R * 0.04), c[1] + Math.sin(a) * (r0 + R * 0.04)); ctx.strokeStyle = 'rgba(120,60,56,0.6)'; ctx.lineWidth = Math.max(0.6, R * 0.03); ctx.stroke(); }
  ctx.restore();
}
function wmSeg(c, r, i, dark) { ctx.beginPath(); ctx.arc(c[0], c[1], r, 0, 7); const g = ctx.createRadialGradient(c[0] - r * 0.35, c[1] - r * 0.35, r * 0.1, c[0], c[1], r); g.addColorStop(0, dark ? '#b57a6c' : '#e0a596'); g.addColorStop(1, dark ? '#6a3a34' : '#9a5a50'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.8, r * 0.07); ctx.stroke();
  ctx.beginPath(); ctx.arc(c[0], c[1], r * 0.78, 0, 7); ctx.strokeStyle = 'rgba(90,40,36,0.45)'; ctx.lineWidth = Math.max(0.5, r * 0.05); ctx.stroke(); }

// ---------------------------------------------------------------- inside: the tunnel and the worm in it; the gold cave and the dragon
function dgTunnel18(t) {
  const b = clamp(sv('wtB', 0)); if (b <= 0.001) return; const R = 1.05, n = 120;
  const pts = []; for (let i = 0; i <= n; i++) { const u = i / n * b, q = wtPath(u); pts.push(ip(q[0], 0, q[1])); }
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const pl = (w, col) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); };
  pl(IS * R * 2 + IS * 0.35, '#2a1c18'); pl(IS * R * 2, '#4a3028'); pl(IS * R * 1.4, '#22140f');
  for (let i = 3; i < pts.length; i += 4) { const a = pts[i - 1], c = pts[i], an = Math.atan2(c[1] - a[1], c[0] - a[0]) + PI / 2; line([[c[0] + Math.cos(an) * IS * R, c[1] + Math.sin(an) * IS * R], [c[0] - Math.cos(an) * IS * R, c[1] - Math.sin(an) * IS * R]], 'rgba(120,84,70,0.45)', Math.max(0.6, IS * 0.06)); }
  const head = sv('wtU', -1), len = sv('wtL', 0.22);
  if (head > 0) { const N = 26; for (let k = N; k >= 0; k--) { const u = head - len * k / N; if (u < 0 || u > b) continue; const q = wtPath(u), c = ip(q[0], 0, q[1]); wmSeg(c, IS * R * (k ? 0.92 : 0.98), k, k % 2); }
    const q = wtPath(Math.min(head, b)), c = ip(q[0], 0, q[1]); wmMaw(c, IS * R * 0.95, 0.5 + 0.3 * Math.sin(t * 5), t); }
  ctx.restore();
}
function dgDragon18(P, o) {                                                                       // a big red dragon curled on its gold; P = the middle of its body on the pile
  const t = o.t || 0, a = clamp(o.a ?? 1), e = clamp(o.eye || 0), sm = clamp(o.smoke || 0); if (a <= 0.01) return; const br = 0.04 * Math.sin(t * 1.1);
  let eyeS = null, nose = null;
  dgIn(P, 1, 1.9, () => { ctx.globalAlpha = a; const sc = '#a8262c', scD = '#6e1418', bel = '#e9bb6e', lw = 0.035;
    ctx.beginPath(); ctx.moveTo(1.1, -0.2); ctx.bezierCurveTo(2.6, -0.1, 3.2, 0.5, 2.2, 0.75); ctx.bezierCurveTo(1.2, 0.95, 0.4, 0.7, 0.0, 0.55); ctx.lineTo(0.05, 0.38); ctx.bezierCurveTo(0.5, 0.5, 1.4, 0.7, 2.1, 0.5); ctx.bezierCurveTo(2.7, 0.3, 2.1, 0.05, 1.0, 0.0); ctx.closePath(); ctx.fillStyle = scD; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();   // the tail
    for (let k = 0; k < 6; k++) { const x = 0.5 + k * 0.32; ctx.beginPath(); ctx.moveTo(x, 0.42 + 0.05 * Math.sin(k)); ctx.lineTo(x + 0.08, 0.3); ctx.lineTo(x + 0.16, 0.45); ctx.fillStyle = '#e0b060'; ctx.fill(); }
    ctx.beginPath(); ctx.moveTo(-0.2, -1.25 + br); ctx.quadraticCurveTo(0.6, -2.45 + br, 1.7, -1.55 + br); ctx.lineTo(1.25, -1.2); ctx.lineTo(0.95, -1.75 + br); ctx.lineTo(0.7, -1.1); ctx.lineTo(0.35, -1.85 + br); ctx.lineTo(0.2, -1.05); ctx.closePath(); ctx.fillStyle = '#6a1418'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();   // the folded wing
    ctx.beginPath(); ctx.ellipse(0.35, -0.55 + br * 0.5, 1.25, 0.75 + br, 0, 0, 7); const g = ctx.createLinearGradient(0, -1.3, 0, 0.2); g.addColorStop(0, '#c8343a'); g.addColorStop(1, sc); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();   // the body
    ctx.beginPath(); ctx.ellipse(0.25, -0.18, 0.95, 0.3, 0, 0, PI); ctx.fillStyle = bel; ctx.fill();
    for (let k = 0; k < 7; k++) { const x = -0.65 + k * 0.32; ctx.beginPath(); ctx.moveTo(x, -1.22 + 0.12 * Math.abs(k - 3) / 3 + br); ctx.lineTo(x + 0.1, -1.45 + 0.12 * Math.abs(k - 3) / 3 + br); ctx.lineTo(x + 0.2, -1.2 + 0.12 * Math.abs(k - 3) / 3 + br); ctx.fillStyle = '#e0b060'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.02; ctx.stroke(); }   // the spines
    for (const x of [0.9, -0.3]) { ctx.beginPath(); ctx.ellipse(x, -0.08, 0.28, 0.16, 0, 0, 7); ctx.fillStyle = scD; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke(); for (let k = -1; k <= 1; k++) { ctx.beginPath(); ctx.moveTo(x + k * 0.1 - 0.18, -0.02); ctx.lineTo(x + k * 0.1 - 0.28, 0.04); ctx.strokeStyle = '#f4ead0'; ctx.lineWidth = 0.035; ctx.stroke(); } }
    ctx.beginPath(); ctx.moveTo(-0.6, -0.9 + br); ctx.bezierCurveTo(-1.3, -1.2, -1.6, -0.7, -1.7, -0.35); ctx.lineTo(-1.35, -0.25); ctx.bezierCurveTo(-1.25, -0.6, -1.0, -0.65, -0.55, -0.45); ctx.closePath(); ctx.fillStyle = sc; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();   // the neck, down to the gold
    ctx.save(); ctx.translate(-1.95, -0.32); const hd = '#b52e34';                                                                                                  // the head, resting on the gold
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(0.35, -0.22); ctx.quadraticCurveTo(0.65 + 0.06 * s, -0.55, 0.95, -0.6 - 0.08 * s); ctx.quadraticCurveTo(0.6, -0.36, 0.42, -0.12); ctx.closePath(); ctx.fillStyle = s < 0 ? '#efe2c0' : '#d8c8a0'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.025; ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(0.5, -0.05); ctx.quadraticCurveTo(0.45, -0.32, 0.15, -0.3); ctx.quadraticCurveTo(-0.3, -0.27, -0.5, -0.1); ctx.quadraticCurveTo(-0.58, 0.05, -0.45, 0.1); ctx.quadraticCurveTo(0, 0.12, 0.5, 0.08); ctx.closePath(); ctx.fillStyle = hd; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.45, 0.04); ctx.quadraticCurveTo(0, 0.08, 0.4, 0.04); ctx.strokeStyle = '#4a0c10'; ctx.lineWidth = 0.025; ctx.stroke(); for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-0.35 + k * 0.12, 0.05); ctx.lineTo(-0.32 + k * 0.12, 0.11); ctx.lineTo(-0.29 + k * 0.12, 0.05); ctx.fillStyle = '#f4ead0'; ctx.fill(); }
    ctx.beginPath(); ctx.ellipse(-0.47, -0.08, 0.025, 0.015, 0, 0, 7); ctx.fillStyle = '#2a0608'; ctx.fill();
    ctx.beginPath(); ctx.ellipse(0.08, -0.16, 0.09, 0.012 + 0.045 * e, 0, 0, 7); ctx.fillStyle = e > 0.05 ? '#ffd23a' : '#5a1014'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.02; ctx.stroke();
    if (e > 0.05) { ctx.beginPath(); ctx.ellipse(0.08, -0.16, 0.012, 0.04 * e, 0, 0, 7); ctx.fillStyle = '#1a0a02'; ctx.fill(); }
    const m = ctx.getTransform(); eyeS = [(m.a * 0.08 + m.c * -0.16 + m.e) / dpr, (m.b * 0.08 + m.d * -0.16 + m.f) / dpr]; nose = [(m.a * -0.5 + m.c * -0.08 + m.e) / dpr, (m.b * -0.5 + m.d * -0.08 + m.f) / dpr];
    ctx.restore(); });
  if (e > 0.05 && eyeS) dgEmit(() => glow16(eyeS, IS * 0.7, '255,200,60', 0.9 * e * a));
  if (sm > 0.01 && nose) dgEmit(() => { for (let i = 0; i < 6; i++) { const u = (t * 0.5 + i / 6) % 1, q = [nose[0] - IS * (0.3 + 1.4 * u), nose[1] - IS * (0.2 + 1.2 * u)]; ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.12 + 0.35 * u), 0, 7); ctx.fillStyle = `rgba(190,180,176,${0.4 * (1 - u) * sm * a})`; ctx.fill(); } });
}
function dgGoldCave18(t) {
  const b = clamp(sv('dcB', 0)); if (b <= 0.001) return; const A = DGDC, clipW = dgArchClip17(A, 1.8), clipS = dgScreen(clipW), dig = clamp(b / 0.45), gold = clamp((b - 0.45) / 0.55);
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(DRP[0], DRP[1], A.zf + 1.5), R = IS * 16 * fgE3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0c0a08'; ctx.fillRect(0, 0, vw, vh);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zf, A.zc, 9601); ctx.fillStyle = 'rgba(170,120,60,0.26)'; ctx.fillRect(A.x0, A.zf, A.x1 - A.x0, A.zc - A.zf);
    const g = ctx.createLinearGradient(0, A.zf + 3, 0, A.zc); g.addColorStop(0, 'rgba(8,6,4,0)'); g.addColorStop(1, 'rgba(8,6,4,0.6)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 3, A.x1 - A.x0, A.zc - A.zf - 3); });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9605); ctx.fillStyle = 'rgba(170,120,60,0.22)'; ctx.fillRect(A.y0, A.zf, -A.y0, A.zc - A.zf); });
  dgPZ(A.zf, () => { dgFloor17(A.x0, A.x1, A.y0, 1.0, [104, 90, 72], 9611); });
  if (gold > 0.01) { const gh = 1.9 * fgE3(gold);                                                                        // the hoard: a mound of coins, chests, cups
    for (let i = 0; i < 260; i++) { const an = hash(i, 9621) * 2 * PI, r = Math.sqrt(hash(i, 9622)) * 5.2, x = DRP[0] + Math.cos(an) * r * 1.25, y = DRP[1] + Math.sin(an) * r * 0.5; if (y > -0.25 || y < A.y0 + 0.2) continue;
      const z = A.zf + gh * Math.max(0, 1 - (r / 5.2) * (r / 5.2)) * (0.85 + 0.3 * hash(i, 9623)), q = ip(x, y, z); ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.16, IS * 0.08, 0, 0, 7); ctx.fillStyle = hash(i, 9624) > 0.3 ? '#f2c13a' : '#d99a1c'; ctx.fill(); ctx.strokeStyle = 'rgba(110,70,10,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke(); }
    [[DRP[0] + 4.6, -5.2], [DRP[0] - 5.2, -4.8], [DRP[0] + 5.6, -1.4]].forEach(([x, y], i) => { ibox(x - 0.55, y - 0.35, A.zf, x + 0.55, y + 0.35, A.zf + 0.6, [126, 70, 34], { lw: Math.max(0.4, IS * 0.022) }); ibox(x - 0.58, y - 0.38, A.zf + 0.6, x + 0.58, y + 0.38, A.zf + 0.72, [220, 170, 60], { lw: Math.max(0.4, IS * 0.02) }); });
    for (let i = 0; i < 14; i++) { const x = DRP[0] + (hash(i, 9631) - 0.5) * 9, y = -0.6 - 5 * hash(i, 9632), q = ip(x, y, A.zf + 0.6 + 1.2 * hash(i, 9633)); const s = Math.sin(t * 3 + i * 1.7); if (s < 0.6) continue; dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(q[0], q[1]); for (const [w, h] of [[IS * 0.35, IS * 0.05], [IS * 0.05, IS * 0.35]]) { ctx.beginPath(); ctx.ellipse(0, 0, w * (s - 0.6) * 2.5, h * (s - 0.6) * 2.5, 0, 0, 7); ctx.fillStyle = 'rgba(255,240,180,0.9)'; ctx.fill(); } ctx.restore(); }); }
    dgLight(ip(DRP[0], DRP[1], A.zf + 1.5), IS * 14, [255, 190, 80], 0.9 * gold, [clipS]); }
  const da = clamp(sv('drA', 0)); if (da > 0.01) dgDragon18([DRP[0] + 0.8 + sv('drX', 0), DRP[1] + 0.5, A.zf + 1.5 * clamp(gold) + sv('drZ', 0)], { t, a: da, eye: sv('drE', 0), smoke: sv('drSm', 0.5) });
  [[A.x0 + 1, -5.8], [A.x1 - 1, -5.8], [A.x1 - 1.2, -1.0], [A.x0 + 1.2, -1.0]].forEach(([x, y], i) => { dgTorch13([x, y, A.zf], dig, t, 80 + i); dgLight(ip(x, y, A.zf + 1.75), IS * 7, [255, 170, 90], 0.8 * dig, [clipS]); });
  ctx.restore();
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
function dgRooms18(t) { dgTunnel18(t); dgGoldCave18(t); }

// ---------------------------------------------------------------- outside: the line of the dead, the worm out of the ground, the red key
function dgTopG18(t) {
  const out = [], la = clamp(sv('l8A', 0)), eat = clamp(sv('l8Eat', 0)), key = clamp(sv('l8Key', 0)), N = 11;
  if (la > 0.01) for (let i = 0; i < N; i++) { const last = i === N - 1, d = 3.3 + i * 0.85 + (last ? 1.6 : 0), s = (i % 2 ? 0.6 : -0.6) + 0.2 * Math.sin(i * 1.9), gone = last ? 0 : clamp((eat * 1.3 - (1 - i / (N - 1)) * 0.3) / 0.15), W = gtW(s, d);
    if (gone >= 0.99) continue;
    out.push({ k: gtK(d), fn: () => { dgStranger14(W, { t: t + i * 0.37, a: la * (1 - gone), walk: last ? 0 : 0.4, hands: last ? 0.55 * key : 0 });
      if (last && key > 0.01) { const c = ip(W[0], W[1], W[2] + 2.35); dgEmit(() => { glow16(c, IS * 1.3, '255,30,40', 0.95 * key); ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(-0.5); const s2 = IS * 0.3;
        ctx.beginPath(); ctx.arc(0, -s2 * 0.6, s2 * 0.4, 0, 7); ctx.lineWidth = s2 * 0.22; ctx.strokeStyle = `rgba(255,60,60,${key})`; ctx.stroke(); ctx.fillStyle = `rgba(255,60,60,${key})`; ctx.fillRect(-s2 * 0.1, -s2 * 0.2, s2 * 0.2, s2 * 1.2); ctx.fillRect(0, s2 * 0.6, s2 * 0.4, s2 * 0.16); ctx.fillRect(0, s2 * 0.85, s2 * 0.3, s2 * 0.14); ctx.restore(); }); dgLight(c, IS * 4, [255, 40, 50], 0.9 * key); } } }); }
  const wa = clamp(sv('wsA', 0)); if (wa > 0.01) { const dv = clamp(sv('wsDive', 0)), op = clamp(sv('wsOpen', 0.6)), bk = clamp(sv('wsBack', 0));
    const base = gtW(WSS, WSD, 0), top = gtW(WSS * 0.6, WSD - 0.6 - 1.5 * bk, 0.5 + 9.5 * fgE3(wa) - 2.2 * bk), dive = gtW(0, 4.6 + 1.5 * dv, 0.8);
    const H = [lerp(top[0], dive[0], fgE3(dv)), lerp(top[1], dive[1], fgE3(dv)), lerp(top[2], dive[2], fgE3(dv))], C1 = [base[0], base[1], base[2] + 5.5 * wa], C2 = [H[0] + (base[0] - H[0]) * 0.2, H[1] + (base[1] - H[1]) * 0.2, H[2] + 2.5];
    out.push({ k: gtK(WSD) + 0.3, fn: () => { const n = 22, segs = [];
      for (let k = 0; k <= n; k++) { const u = k / n, w = 1 - u, p = [w * w * w * base[0] + 3 * w * w * u * C1[0] + 3 * w * u * u * C2[0] + u * u * u * H[0], w * w * w * base[1] + 3 * w * w * u * C1[1] + 3 * w * u * u * C2[1] + u * u * u * H[1], w * w * w * base[2] + 3 * w * w * u * C1[2] + 3 * w * u * u * C2[2] + u * u * u * H[2]]; if (p[2] < -0.2) continue; segs.push([ip(p[0], p[1], p[2]), u]); }
      for (const [c, u] of segs) wmSeg(c, IS * lerp(2.0, 1.75, u), 0, Math.round(u * 22) % 2);
      const hc = ip(H[0], H[1], H[2]); wmMaw(hc, IS * 1.9, op, t);
      const gq = ip(base[0], base[1], 0); for (let i = 0; i < 16; i++) { const an = hash(i, 9661) * 2 * PI, r = IS * (2.2 + 1.2 * hash(i, 9662)), q = [gq[0] + Math.cos(an) * r, gq[1] + Math.sin(an) * r * 0.5]; ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * (0.3 + 0.3 * hash(i, 9663)), IS * 0.2, an, 0, 7); ctx.fillStyle = '#5a4a3a'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.stroke(); }
    } }); }
  return out;
}
