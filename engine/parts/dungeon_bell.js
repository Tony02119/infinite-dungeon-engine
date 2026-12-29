// =================================================================== INFINITE DUNGEON - Day 20 (23 Dec 2026): the hidden bell, the heroes who kill each other, the magic incubator, the gold egg
// Votes of Day 19: Instagram jerv_mojs (15 likes): "What with the new voice? Anyways i want a hidden bell in the hall of he dungeon that hypnotizes all the heroes heard it
//   to turn on each other until they go for themselves because of the huger to kill". TikTok Jim the juggler (3 likes, first comment): "add a magic incubator to speed up the egg hatching".
// Outside, at the gate (hook dgTopB20 in dgTopG; cave frame: s across, d toward us, h up):
//   blA (0..1 the bell comes down out of the dark of the doorway, on its chain)  blSw (0..1 how far it swings)  blRing (0..1 it rings: purple waves)  blKey (0..1 the red keyhole on the bell glows: the hidden clue)
//   hrA (0..1 the six heroes)  hrW (0..1 they walk up the avenue to the doors)  hrT (1: the knights carry torches)  hrG (0..1 they fight the guards of the avenue)  hrFear (0..1 they shake)  hrHyp (0..1 purple eyes)  hrFight (0..1 they turn on each other)  hrDie (0..1 they fall one after the other: bones)
// Inside, in the gold cave at the bottom (hook dgRooms20 after dgRooms18; the dragon of Day 18 moves with drX, drZ in dgGoldCave18):
//   inB (0..1 the magic incubator: brass base, rune ring, glass dome)  inGlow (0..1)
//   geA (0..1 the gold egg, where the dragon lay)  geIn (0..1 it floats into the incubator)  geCr (0..1 it cracks)  geLt (0..1 light through the cracks)  geWob (0..1 it rocks)
const BELL = [0, 1.8, 4.35];                                                                     // the bell: s, d, the height of its hanging point (inside the doorway)
const HR20 = [                                                                                   // kind, palette, where it stops (s, d), facing while it fights, where it starts down the avenue
  ['knight', 0, -0.95, 2.95, 1, 11.6], ['knight', 1, 0.95, 3.05, -1, 12.4],
  ['archer', 0, -1.15, 4.05, 1, 13.1], ['mage', 1, 0.75, 4.15, -1, 13.8],
  ['mage', 0, -0.6, 5.2, 1, 14.6], ['archer', 1, 1.05, 5.3, -1, 15.3]];
const DIE20 = [3, 0, 4, 1, 5, 2];                                                               // the order in which they fall
const INC = [-57.4, -2.3];                                                                       // the incubator, on the floor of the gold cave
function bl20V(s, d, h) { return ip(...gtW(s, d, h || 0)); }

function dgBell20(t) {
  const op = clamp((1 - eInOut3(clamp(sv('gtDoor', 0))) - 0.15) / 0.5), a = clamp(sv('blA', 0)) * op; if (a <= 0.01) return; const sw = clamp(sv('blSw', 0)), rg = clamp(sv('blRing', 0)), key = clamp(sv('blKey', 0));
  const top = bl20V(BELL[0], BELL[1], GT.dh), hang = bl20V(BELL[0], BELL[1], BELL[2] + 1.6 * (1 - fgE3(a))), s = IS, ang = 0.32 * sw * Math.sin(t * 6.5);
  const d0 = bl20V(-GT.dw + 0.1, GT.dd, 0), d1 = bl20V(GT.dw - 0.1, GT.dd, 0), d2 = bl20V(GT.dw - 0.1, GT.dd, GT.dh - 0.05), d3 = bl20V(-GT.dw + 0.1, GT.dd, GT.dh - 0.05);
  ctx.save(); ipath([d0, d1, d2, d3]); ctx.clip();                                               // it hangs in the doorway: it comes down from the dark above the lintel
  ctx.globalAlpha = Math.min(1, a * 3);
  line([top, hang], '#2a2830', Math.max(1.2, s * 0.09)); for (let i = 0; i < 6; i++) { const q = [lerp(top[0], hang[0], (i + 0.5) / 6), lerp(top[1], hang[1], (i + 0.5) / 6)]; ctx.beginPath(); ctx.ellipse(q[0], q[1], s * 0.06, s * 0.1, 0, 0, 7); ctx.strokeStyle = '#6a6672'; ctx.lineWidth = Math.max(0.6, s * 0.03); ctx.stroke(); }
  ctx.translate(hang[0], hang[1]); ctx.rotate(ang); ctx.scale(s, s); ctx.lineJoin = 'round';
  const H = 1.75, W = 0.85;
  ctx.beginPath(); ctx.moveTo(-0.16, 0.0); ctx.lineTo(0.16, 0.0); ctx.lineTo(0.2, 0.18); ctx.lineTo(-0.2, 0.18); ctx.closePath(); ctx.fillStyle = '#6a4a1c'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.04; ctx.stroke();   // the crown
  const body = () => { ctx.beginPath(); ctx.moveTo(-0.34, 0.18); ctx.bezierCurveTo(-0.52, 0.2, -0.5, 0.7, -0.52, 1.05); ctx.bezierCurveTo(-0.55, 1.35, -0.75, 1.5, -W, H - 0.08); ctx.quadraticCurveTo(0, H + 0.12, W, H - 0.08);
    ctx.bezierCurveTo(0.75, 1.5, 0.55, 1.35, 0.52, 1.05); ctx.bezierCurveTo(0.5, 0.7, 0.52, 0.2, 0.34, 0.18); ctx.closePath(); };
  const cl = 0.08 * Math.sin(t * 6.5 + 1.2) * sw - ang * 0.6;                                     // the clapper, swinging the other way
  ctx.save(); ctx.translate(0, 0.4); ctx.rotate(cl); line([[0, 0], [0, H - 0.25]], '#3a2a14', 0.06); ctx.beginPath(); ctx.arc(0, H - 0.22, 0.12, 0, 7); ctx.fillStyle = '#4a3418'; ctx.fill(); ctx.restore();
  body(); const g = ctx.createLinearGradient(-W, 0, W, 0); g.addColorStop(0, '#7a5216'); g.addColorStop(0.35, '#e8b84a'); g.addColorStop(0.55, '#ffe08a'); g.addColorStop(1, '#8a5e1a'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.045; ctx.stroke();
  ctx.save(); body(); ctx.clip();
  for (const y of [0.42, 0.5, 1.38, 1.46]) { ctx.beginPath(); ctx.moveTo(-1, y); ctx.quadraticCurveTo(0, y + 0.06, 1, y); ctx.strokeStyle = 'rgba(80,50,10,0.75)'; ctx.lineWidth = 0.03; ctx.stroke(); }
  for (let i = 0; i < 7; i++) { const x = -0.42 + i * 0.14; ctx.beginPath(); ctx.moveTo(x, 1.2); ctx.lineTo(x + 0.05, 1.08); ctx.lineTo(x + 0.1, 1.2); ctx.moveTo(x + 0.02, 1.14); ctx.lineTo(x + 0.08, 1.14); ctx.strokeStyle = 'rgba(90,40,120,0.85)'; ctx.lineWidth = 0.025; ctx.stroke(); }   // runes
  ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.beginPath(); ctx.ellipse(-0.18, 0.9, 0.07, 0.42, 0.08, 0, 7); ctx.fill();
  const kx = 0.16, ky = 0.8, kr = 0.06;                                                          // the small keyhole, engraved: dark, then red (the hidden clue)
  ctx.beginPath(); ctx.arc(kx, ky, kr, 0, 7); ctx.moveTo(kx - kr * 0.55, ky + kr * 0.4); ctx.lineTo(kx - kr * 0.9, ky + kr * 2.6); ctx.lineTo(kx + kr * 0.9, ky + kr * 2.6); ctx.lineTo(kx + kr * 0.55, ky + kr * 0.4); ctx.closePath();
  ctx.fillStyle = key > 0.02 ? `rgb(${lerp(60, 255, key) | 0},${lerp(36, 40, key) | 0},${lerp(14, 50, key) | 0})` : 'rgba(60,36,14,0.9)'; ctx.fill();
  const km = ctx.getTransform(), keyS = [(km.a * kx + km.c * (ky + kr) + km.e) / dpr, (km.b * kx + km.d * (ky + kr) + km.f) / dpr];
  ctx.restore(); ctx.restore();
  const mid = bl20V(BELL[0], BELL[1], BELL[2] - 0.9);
  dgLight(mid, IS * (4 + 6 * rg), rg > 0.05 ? [200, 110, 255] : [255, 200, 110], 0.35 * a + 0.8 * rg);
  dgEmit(() => { if (key > 0.02) { glow16(keyS, IS * 1.0, '255,30,50', key); glow16(keyS, IS * 0.3, '255,210,210', key); }
    if (rg > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 6; i++) { const u = (t * 0.9 + i / 6) % 1, r = IS * (1.2 + 13 * u);
      ctx.beginPath(); ctx.ellipse(mid[0], mid[1] + IS * 0.6, r, r * 0.55, 0, 0, 7); ctx.strokeStyle = `rgba(${i % 2 ? 255 : 190},${i % 2 ? 210 : 110},255,${0.7 * rg * (1 - u)})`; ctx.lineWidth = Math.max(1, IS * (0.16 - 0.1 * u)); ctx.stroke(); }
      glow16(mid, IS * 3.5, '200,120,255', 0.5 * rg); ctx.restore(); } });
}

function dgHeroes20(t, out) {
  const ha = clamp(sv('hrA', 0)); if (ha <= 0.01) return; const w = clamp(sv('hrW', 0)), hy = clamp(sv('hrHyp', 0)), fg = clamp(sv('hrFight', 0)), di = clamp(sv('hrDie', 0)), gF = clamp(sv('hrG', 0)), tor = sv('hrT', 0), fe = clamp(sv('hrFear', 0));
  const st = [];
  HR20.forEach(([kind, pal, s1, d1, f1, d0], i) => {
    const u = fgE3(clamp((w * 1.25 - i * 0.04))), d = lerp(d0, d1, u), s = lerp(s1 * 0.6, s1, u), walk = u > 0.001 && u < 0.999 ? 1 : 0;
    const j = DIE20.indexOf(i), dd = clamp((di * 6 - j) / 0.6), alive = 1 - dd, P = gtW(s, d, 0);
    const f = fg > 0.05 ? f1 : gF > 0.05 ? (s >= 0 ? 1 : -1) : (i % 2 ? -1 : 1), atk = (fg > 0.05 || gF > 0.05) && alive > 0.5 ? (t * 1.7 + i * 0.37) % 1 : 0;
    st[i] = { P, s, d, f, alive, kind };
    out.push({ k: gtK(d), fn: () => {
      if (dd > 0.01) dgBonePile(P, clamp(dd * 1.6), 9701 + i * 7);
      if (alive <= 0.01) return;
      const r = dgHero(kind, P, { t: t + i * 0.7, f, k: 1.12, run: walk * 0.55, ph: (t + i * 0.3) * 8, atk, a: ha * alive, pal, fear: fe, torch: kind === 'knight' && tor > 0.5 ? 1 : 0 }); if (!r) return;
      const head = [r.p[0] + 0.08 * IS * 1.12 * f, r.p[1] - 1.52 * IS * 1.12];
      if (hy > 0.01) dgEmit(() => { for (const dx of [-0.05, 0.08]) glow16([head[0] + dx * IS * f, head[1]], IS * 0.32, '190,80,255', hy * alive); glow16(head, IS * 0.9, '170,90,255', 0.35 * hy * alive);
        ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); for (let q = 0; q < 26; q++) { const an = t * 5 + q * 0.42, rr = IS * 0.05 * q * 0.06 * 10; const x = head[0] + Math.cos(an) * rr, y = head[1] - IS * 1.05 + Math.sin(an) * rr * 0.45; q ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
        ctx.strokeStyle = `rgba(200,120,255,${0.8 * hy * alive})`; ctx.lineWidth = Math.max(0.8, IS * 0.05); ctx.stroke(); ctx.restore(); });
      st[i].r = r;
      if (dd > 0.01 && dd < 0.99) dgEmit(() => { const c = ip(P[0], P[1], P[2] + 1.0); glow16(c, IS * 2.2 * (1 - dd * 0.5), '200,110,255', 0.8 * (1 - dd)); });
    } });
  });
  if (gF > 0.05) out.push({ k: 1e4 + 4, fn: () => {                                               // against the guards of the avenue: sparks where the swords meet
    st.forEach((A, i) => { if (!A || A.alive < 0.5) return; const gs = (A.s >= 0 ? 1 : -1) * 1.85, gd = [4.0, 5.45, 6.9, 8.35].reduce((m, x) => Math.abs(x - A.d) < Math.abs(m - A.d) ? x : m, 4.0); if (Math.abs(gd - A.d) > 1.3) return;
      const u = (t * 1.7 + i * 0.37) % 1; if (Math.abs(u - 0.5) > 0.12) return; const k = 1 - Math.abs(u - 0.5) / 0.12, G = gtW(lerp(A.s, gs, 0.55), lerp(A.d, gd, 0.55), 1.35), m = ip(G[0], G[1], G[2]);
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let q = 0; q < 8; q++) { const an = q * PI / 4 + t * 3 + i; ctx.beginPath(); ctx.moveTo(m[0], m[1]); ctx.lineTo(m[0] + Math.cos(an) * IS * 0.6 * k, m[1] + Math.sin(an) * IS * 0.6 * k); ctx.strokeStyle = `rgba(255,240,200,${k * gF})`; ctx.lineWidth = Math.max(1, IS * 0.06); ctx.stroke(); }
      glow16(m, IS * 1.1, '255,220,160', 0.8 * k * gF); ctx.restore(); }); } });
  if (fg > 0.05) out.push({ k: 1e4 + 5, fn: () => {                                                // the blows between the pairs: sparks on the swords, arrows, bolts
    for (let p = 0; p < 3; p++) { const A = st[2 * p], B = st[2 * p + 1]; if (!A || !B || A.alive < 0.5 || B.alive < 0.5) continue;
      const ca = ip(A.P[0], A.P[1], A.P[2] + 1.15), cb = ip(B.P[0], B.P[1], B.P[2] + 1.15), u = (t * 1.7 + p * 0.37) % 1;
      if (p === 0) { if (Math.abs(u - 0.5) < 0.12) { const m = [(ca[0] + cb[0]) / 2, (ca[1] + cb[1]) / 2 - IS * 0.3], k = 1 - Math.abs(u - 0.5) / 0.12; ctx.save(); ctx.globalCompositeOperation = 'lighter';
        for (let q = 0; q < 8; q++) { const an = q * PI / 4 + t * 3; ctx.beginPath(); ctx.moveTo(m[0], m[1]); ctx.lineTo(m[0] + Math.cos(an) * IS * 0.7 * k, m[1] + Math.sin(an) * IS * 0.7 * k); ctx.strokeStyle = `rgba(255,240,200,${k})`; ctx.lineWidth = Math.max(1, IS * 0.06); ctx.stroke(); } glow16(m, IS * 1.2, '255,220,160', 0.8 * k); ctx.restore(); } }
      else { for (const [S, E, ph] of [[ca, cb, 0], [cb, ca, 0.5]]) { const v = (u + ph) % 1; if (v < 0.5 || v > 0.85) continue; const q = (v - 0.5) / 0.35, x = lerp(S[0], E[0], q), y = lerp(S[1], E[1], q) - IS * 0.8 * Math.sin(PI * q);
        ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16([x, y], IS * 0.6, ph ? '130,240,255' : '200,120,255', 0.9); ctx.beginPath(); ctx.arc(x, y, Math.max(1, IS * 0.12), 0, 7); ctx.fillStyle = 'rgba(255,250,255,0.95)'; ctx.fill(); ctx.restore(); } } } } });
}

function dgTopB20(t) {
  const out = [];
  if (clamp(sv('blA', 0)) > 0.01) out.push({ k: gtK(GT.dd) + 0.06, fn: () => dgBell20(t) });
  dgHeroes20(t, out);
  return out;
}

// ---------------------------------------------------------------- inside: the magic incubator and the gold egg, in the gold cave (DGDC, engine/parts/dungeon_worm.js)
function dgGoldEgg20(P, o) {
  const t = o.t || 0, a = clamp(o.a ?? 1), k = o.s || 1, cr = clamp(o.crack || 0), lt = clamp(o.light || 0), wob = clamp(o.wob || 0); if (a <= 0.01) return null;
  const c = ip(P[0], P[1], P[2]), s = IS * k;
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(c[0], c[1]); ctx.scale(s, s); ctx.rotate(wob * 0.08 * Math.sin(t * 15)); ctx.lineJoin = 'round';
  dgEggPath(); const g = ctx.createRadialGradient(-0.18, -0.98, 0.04, 0, -0.7, 1.0); g.addColorStop(0, '#fff6c8'); g.addColorStop(0.35, '#ffd65a'); g.addColorStop(0.75, '#d99a1c'); g.addColorStop(1, '#7a4a0a'); ctx.fillStyle = g; ctx.fill();
  ctx.save(); dgEggPath(); ctx.clip();
  for (let r = 0; r < 8; r++) { const y = -0.12 - r * 0.18, off = (r % 2) * 0.1; for (let i = -4; i <= 4; i++) { ctx.beginPath(); ctx.arc(i * 0.2 + off, y, 0.11, 0.15 * PI, 0.85 * PI); ctx.strokeStyle = 'rgba(120,70,10,0.45)'; ctx.lineWidth = 0.022; ctx.stroke(); } }
  if (cr > 0.01) { const C = [[0.04, -1.45], [-0.04, -1.26], [0.1, -1.12], [-0.02, -0.96], [0.12, -0.8], [0.02, -0.64], [0.1, -0.5]], n = Math.max(2, Math.ceil(C.length * cr));
    ctx.beginPath(); C.slice(0, n).forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = 'rgba(40,20,4,0.95)'; ctx.lineWidth = 0.07; ctx.stroke(); ctx.strokeStyle = `rgba(255,255,230,${0.5 + 0.5 * lt})`; ctx.lineWidth = 0.03; ctx.stroke();
    if (cr > 0.5) { ctx.beginPath(); ctx.moveTo(0.1, -1.12); ctx.lineTo(0.3, -1.06); ctx.lineTo(0.38, -0.92); ctx.moveTo(-0.02, -0.96); ctx.lineTo(-0.22, -0.9); ctx.lineTo(-0.3, -0.76); ctx.moveTo(0.02, -0.64); ctx.lineTo(-0.2, -0.56); ctx.strokeStyle = 'rgba(40,20,4,0.9)'; ctx.lineWidth = 0.05; ctx.stroke(); ctx.strokeStyle = `rgba(255,255,230,${0.5 + 0.5 * lt})`; ctx.lineWidth = 0.022; ctx.stroke(); } }
  if (typeof dgMinusX21 === 'function') dgMinusX21({ xr: o.xr, eye: o.eye, mark: o.mark, t });
  ctx.fillStyle = 'rgba(255,255,255,0.3)'; ctx.beginPath(); ctx.ellipse(-0.22, -1.05, 0.08, 0.24, 0.35, 0, 7); ctx.fill();
  ctx.restore(); dgEggPath(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035; ctx.stroke(); ctx.restore();
  const mid = ip(P[0], P[1], P[2] + 0.8 * k);
  dgEmitC(o.clip, () => { glow16(mid, s * (1.6 + 1.0 * lt), '255,210,90', (0.25 + 0.25 * lt) * (1 - 0.8 * clamp(o.xr || 0)));
    if (lt > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const top = ip(P[0], P[1], P[2] + 1.1 * k); for (let i = 0; i < 7; i++) { const an = -PI / 2 + (i - 3) * 0.32 + 0.05 * Math.sin(t * 2 + i), L = s * (2.2 + 1.4 * hash(i, 9771)) * lt;
      ctx.beginPath(); ctx.moveTo(top[0], top[1]); ctx.lineTo(top[0] + Math.cos(an - 0.05) * L, top[1] + Math.sin(an - 0.05) * L); ctx.lineTo(top[0] + Math.cos(an + 0.05) * L, top[1] + Math.sin(an + 0.05) * L); ctx.closePath(); ctx.fillStyle = `rgba(255,240,170,${0.32 * lt})`; ctx.fill(); } ctx.restore(); } });
  dgLight(mid, IS * (6 + 4 * lt), [255, 200, 90], 0.5 + 0.25 * lt, o.lclip);
  return { mid };
}
function dgIncubator20(t, b, gl, clipS) {
  if (b <= 0.01) return null; const z0 = DGDC.zf, [x, y] = INC, base = clamp(b / 0.4), ring = clamp((b - 0.35) / 0.3), dome = clamp((b - 0.6) / 0.4), lw = Math.max(0.4, IS * 0.024);
  const R = 1.15, hb = 0.75 * eOut3(base);
  if (hb > 0.01) { const c0 = ip(x, y, z0), c1 = ip(x, y, z0 + hb), rx = IS * R * 1.22, ry = rx * 0.5;                                       // the brass base: a short drum
    ctx.beginPath(); ctx.moveTo(c0[0] - rx, c0[1]); ctx.ellipse(c0[0], c0[1], rx, ry, 0, PI, 0, true); ctx.lineTo(c1[0] + rx, c1[1]); ctx.ellipse(c1[0], c1[1], rx, ry, 0, 0, PI); ctx.closePath();
    const g = ctx.createLinearGradient(c0[0] - rx, 0, c0[0] + rx, 0); g.addColorStop(0, '#6a4a1a'); g.addColorStop(0.45, '#d8a84a'); g.addColorStop(1, '#5a3a12'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(c1[0], c1[1], rx, ry, 0, 0, 7); ctx.fillStyle = '#3a2a40'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.stroke();
    for (let i = 0; i < 6; i++) { const an = 0.25 + i * 0.45, q = [c0[0] + Math.cos(an) * rx * 0.98, lerp(c0[1], c1[1], 0.5) + Math.sin(an) * ry]; if (Math.sin(an) < 0) continue; ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.6, IS * 0.06), 0, 7); ctx.fillStyle = '#ffe08a'; ctx.fill(); }
    for (const sx of [-1, 1]) { const p0 = ip(x + sx * R * 0.9, y, z0 + hb * 0.5), p1 = ip(x + sx * (R + 0.6), y - 0.3, z0 + hb * 0.5), p2 = ip(x + sx * (R + 0.6), y - 0.3, z0 + 0.05); line([p0, p1, p2], '#8a6a2a', Math.max(1, IS * 0.12)); } }   // two brass pipes
  const top = ip(x, y, z0 + hb), rx = IS * R * 1.1, ry = rx * 0.5;
  if (ring > 0.01) dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 10; i++) { const an = t * 1.4 + i * PI / 5, q = [top[0] + Math.cos(an) * rx * 0.85, top[1] + Math.sin(an) * ry * 0.85];   // the rune ring
      ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.8, IS * 0.09) * ring, 0, 7); ctx.fillStyle = `rgba(150,240,255,${0.85 * ring})`; ctx.fill(); }
    ctx.beginPath(); ctx.ellipse(top[0], top[1], rx * 0.85, ry * 0.85, 0, 0, 7); ctx.strokeStyle = `rgba(120,220,255,${0.6 * ring})`; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke(); ctx.restore(); });
  return { top, hb, dome, rx, ry };
}
function dgDome20(I, t, gl, clipS) {
  if (!I || I.dome <= 0.01) return; const { top, rx } = I, Hd = IS * 2.5 * eOut3(I.dome), lw = Math.max(0.4, IS * 0.024);
  ctx.save(); ctx.beginPath(); ctx.moveTo(top[0] - rx, top[1]); ctx.bezierCurveTo(top[0] - rx, top[1] - Hd * 1.1, top[0] + rx, top[1] - Hd * 1.1, top[0] + rx, top[1]); ctx.ellipse(top[0], top[1], rx, rx * 0.5, 0, 0, PI); ctx.closePath();
  const g = ctx.createLinearGradient(top[0] - rx, 0, top[0] + rx, 0); g.addColorStop(0, `rgba(140,220,255,${0.22 + 0.2 * gl})`); g.addColorStop(0.3, 'rgba(255,255,255,0.08)'); g.addColorStop(1, `rgba(120,200,255,${0.25 + 0.2 * gl})`); ctx.fillStyle = g; ctx.fill();
  ctx.strokeStyle = 'rgba(200,240,255,0.85)'; ctx.lineWidth = lw * 1.2; ctx.stroke();
  ctx.beginPath(); ctx.ellipse(top[0] - rx * 0.45, top[1] - Hd * 0.5, rx * 0.1, Hd * 0.3, 0.2, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fill();
  const kn = [top[0], top[1] - Hd * 0.83]; ctx.beginPath(); ctx.arc(kn[0], kn[1], IS * 0.16, 0, 7); ctx.fillStyle = '#d8a84a'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.stroke(); ctx.restore();
  dgEmitC(clipS, () => { glow16([top[0], top[1] - Hd * 0.4], IS * (2.0 + 1.2 * gl), '120,220,255', 0.18 + 0.22 * gl); });
  dgLight([top[0], top[1] - Hd * 0.4], IS * (5 + 5 * gl), [120, 220, 255], 0.4 + 0.5 * gl, [clipS]);
}
function dgRooms20(t) {
  if (clamp(sv('dcB', 0)) < 0.99) return; const ib = clamp(sv('inB', 0)), ga = clamp(sv('geA', 0)); if (ib <= 0.01 && ga <= 0.01 && clamp(sv('thA', 0)) <= 0.01 && clamp(sv('mnA', 0)) <= 0.01 && clamp(sv('mnHat', 0)) <= 0.01) return;
  const A = DGDC, clipS = dgScreen(dgArchClip17(A, 1.8)), gi = fgE3(clamp(sv('geIn', 0))), gl = clamp(sv('inGlow', 0));
  ctx.save(); ipath(clipS); ctx.clip();
  const I = dgIncubator20(t, ib, gl, clipS);
  const E0 = [DRP[0] - 0.3, DRP[1] + 0.4, A.zf + 1.55], E1 = [INC[0], INC[1], A.zf + 0.8 + 0.08 * Math.sin(t * 2.2)];
  if (ga > 0.01) { const P = [lerp(E0[0], E1[0], gi), lerp(E0[1], E1[1], gi), lerp(E0[2], E1[2], gi) + 3.2 * Math.sin(PI * gi)];
    if (gi > 0.01 && gi < 0.99) dgEmitC(clipS, () => { const a_ = ip(...E0), b_ = ip(P[0], P[1], P[2] + 0.7); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.moveTo(a_[0], a_[1]); ctx.quadraticCurveTo((a_[0] + b_[0]) / 2, b_[1] - IS * 2, b_[0], b_[1]); ctx.strokeStyle = 'rgba(140,230,255,0.6)'; ctx.lineWidth = Math.max(1, IS * 0.18); ctx.stroke(); ctx.restore(); });
    dgGoldEgg20(P, { t, a: ga, s: 0.95, crack: sv('geCr', 0), light: sv('geLt', 0), wob: sv('geWob', 0), clip: clipS, lclip: [clipS], xr: sv('mnX', 0), eye: sv('mnEye', 0), mark: sv('mnKey', 0) });
    if (typeof dgMinusFx21 === 'function') dgMinusFx21(t, P, 0.95, clipS); }
  if (clamp(sv('inBrk', 0)) < 0.5) dgDome20(I, t, gl, clipS);
  if (typeof dgThiefCave21 === 'function') dgThiefCave21(t, clipS);
  if (typeof dgBookCave22 === 'function') dgBookCave22(t, clipS, 0);
  if (typeof dgMinusCave21 === 'function') dgMinusCave21(t, clipS);
  if (typeof dgBookCave22 === 'function') dgBookCave22(t, clipS, 1);
  ctx.restore();
}
