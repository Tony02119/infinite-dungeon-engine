// =================================================================== INFINITE DUNGEON · Day 9 · the real world: people (3 Dec 2026)
// Sprites in the Infinite Dungeon style (dgIn / dgLimb / dgBlobF): flat colours, ink outlines, big heads, about the size of Zero, a bit taller.
// Sprite frame: metres, feet at (0, 0), y up is negative, facing right (f = 1) in a 3/4 view.
// rwHuman(kind, P, o): o.f facing · o.k scale · o.sit 0/1 · o.walk (0..1 speed) · o.t time · o.e expression ('neutral' 'smile' 'smug' 'laugh' 'sad' 'shock' 'angry'
//   'closed' 'down' 'wink') · o.talk (0..1 mouth flaps) · o.look (-1..1) · o.af / o.ab front / back arm ('down' 'hip' 'phone' 'watch' 'bag' 'wine' 'point' 'belly'
//   'up' 'doc' 'fork' 'wave' 'cross' 'headset' 'helmet' 'wheel') · o.bag (FOOD backpack) · o.vr (headset on the eyes, 0..1 lifted) · o.blush · o.sweat · o.a alpha
//   o.bob (laughing shake) · o.glint (a sparkle in the eye) · o.shade (0..1 eyes in shadow)
const RWINK = '#120c10';
const RWK = {
  hero: { skin: '#f0c8a8', hair: '#1c1d2c', hairH: '#38406a', hs: 'messy', top: '#c8323c', topS: '#92202a', style: 'hoodie', leg: '#2a3048', shoe: '#e8e8ee', eye: '#3a4a6a' },
  heroU: { skin: '#f0c8a8', hair: '#1c1d2c', hairH: '#38406a', hs: 'messy', top: '#22306a', topS: '#151e48', style: 'varsity', sleeve: '#efe6cf', sleeveS: '#cfc4a8', leg: '#3a5a8a', shoe: '#e8e8ee', eye: '#3a4a6a' },
  ex: { skin: '#f6d6c2', hair: '#b9824c', hairH: '#e4b47a', hs: 'long', top: '#17131c', topS: '#000', style: 'dress', leg: '#f6d6c2', shoe: '#17131c', lips: '#c8283c', fem: 1, eye: '#2f6a4a', gold: 1 },
  bf: { skin: '#eab48e', hair: '#e8c45e', hairH: '#fff0b0', hs: 'quiff', top: '#1d2c55', topS: '#111a36', style: 'suit', leg: '#1a2448', shoe: '#5a3420', eye: '#2c6cb0', tie: null },
  notary: { skin: '#efc9b0', hair: '#eceae6', hairH: '#fff', hs: 'bald', top: '#4a4c56', topS: '#33343c', style: 'suit', leg: '#33343c', shoe: '#201a18', eye: '#3a2a20', glasses: 1, stache: 1, tie: '#7a2032', old: 1 },
  waiter: { skin: '#d9a07a', hair: '#1a1416', hairH: '#3a3036', hs: 'slick', top: '#16161c', topS: '#000', style: 'vest', leg: '#16161c', shoe: '#0c0c10', eye: '#2a1a10', tie: '#16161c' },
  dinA: { skin: '#f0c8a8', hair: '#5a3424', hairH: '#8a5a3a', hs: 'short', top: '#6a2a3a', topS: '#4a1a28', style: 'shirt', leg: '#2a2630', shoe: '#1a1410', eye: '#3a2a20' },
  dinB: { skin: '#c88a64', hair: '#121014', hairH: '#3a3036', hs: 'bun', top: '#2a6a6a', topS: '#1a4a4a', style: 'dress', leg: '#c88a64', shoe: '#1a1416', eye: '#2a1a10', fem: 1, lips: '#a8283c' },
  dinC: { skin: '#f6d6c2', hair: '#d8d2c8', hairH: '#fff', hs: 'short', top: '#3a4a6a', topS: '#263450', style: 'suit', leg: '#263450', shoe: '#1a1410', eye: '#3a4a6a', glasses: 1, old: 1 },
  dinD: { skin: '#e6b896', hair: '#a8402a', hairH: '#d86a4a', hs: 'long', top: '#c89a3a', topS: '#9a7020', style: 'dress', leg: '#e6b896', shoe: '#5a2a1a', eye: '#3a6a3a', fem: 1, lips: '#c8283c' },
  dad: { skin: '#e8b896', hair: '#4a3a30', hairH: '#6a5a4a', hs: 'thin', top: '#a8946a', topS: '#806e48', style: 'sweater', leg: '#3a3a44', shoe: '#2a2018', eye: '#3a2a20', stache: 1, old: 1 },
  mom: { skin: '#f0c8a8', hair: '#6a4030', hairH: '#8a5a40', hs: 'bun', top: '#7a4a6a', topS: '#5a3450', style: 'sweater', leg: '#3a3040', shoe: '#2a2018', eye: '#3a2a20', fem: 1 },
  sis: { skin: '#f0c8a8', hair: '#2a1c18', hairH: '#4a3428', hs: 'pony', top: '#e0a0b8', topS: '#b87890', style: 'hoodie', leg: '#3a4a6a', shoe: '#f0f0f4', eye: '#3a2a20', fem: 1 },
  banker: { skin: '#e9c2a0', hair: '#2a2018', hairH: '#4a3a2a', hs: 'slick', top: '#20283a', topS: '#141a28', style: 'suit', leg: '#141a28', shoe: '#100c0a', eye: '#3a2a20', glasses: 1, tie: '#c8a040' },
  barista: { skin: '#d9a07a', hair: '#3a2418', hairH: '#6a4430', hs: 'bun', top: '#2f5a3a', topS: '#1f3e28', style: 'vest', leg: '#2a2630', shoe: '#1a1410', eye: '#2a1a10', fem: 1, tie: '#2f5a3a' },
  owner: { skin: '#f0caa8', hair: '#d8d2c8', hairH: '#fff', hs: 'thin', top: '#8a5a3a', topS: '#6a4028', style: 'sweater', leg: '#4a4038', shoe: '#2a2018', eye: '#3a4a6a', stache: 1, old: 1, glasses: 1 },
  bro: { skin: '#eab48e', hair: '#6a3a1a', hairH: '#9a5a2a', hs: 'quiff', top: '#2a7a5a', topS: '#1a5a40', style: 'hoodie', leg: '#2a2a33', shoe: '#f0f0f4', eye: '#2a4a3a' },
  grandpa: { skin: '#f0caa8', hair: '#f2f0ec', hairH: '#fff', hs: 'thin', top: '#7a5236', topS: '#5a3a24', style: 'sweater', leg: '#4a4038', shoe: '#2a2018', eye: '#3a4a6a', beard: 1, old: 1 },
};
function rwArm(sx, sy, hx, hy, col, w, skin) { const ex = (sx + hx) / 2 + (hx > sx ? 0.03 : -0.03), ey = (sy + hy) / 2 + 0.06; ctx.beginPath(); ctx.moveTo(sx, sy); ctx.quadraticCurveTo(ex, ey, hx, hy); ctx.strokeStyle = RWINK; ctx.lineWidth = w + 0.05; ctx.lineCap = 'round'; ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); ctx.beginPath(); ctx.arc(hx, hy, w * 0.55, 0, 7); dgBlobF(skin, 0.022); }
function rwHand(arm, side, o, sitDy) {                                                         // where a hand goes for a pose (front side = +x)
  const t = o.t || 0, s = side, by = sitDy;
  switch (arm) {
    case 'hip': return [s * 0.3, -0.78 + by, s * 0.44, -0.98 + by];
    case 'phone': return [0.3, -1.32 + by];
    case 'phonedown': return [0.28, -0.95 + by];
    case 'watch': return [0.4 + 0.02 * Math.sin(t * 3), -1.5 + by];
    case 'bag': return [s * 0.3, -0.7 + by];
    case 'wine': return [0.3, -1.08 + by];
    case 'point': return [0.62, -1.12 + by];
    case 'belly': return [0.08 * s, -0.86 + by];
    case 'up': return [s * 0.38, -1.78 + by + 0.04 * Math.sin(t * 9)];
    case 'wave': return [s * 0.42, -1.72 + by, 0, 0, 1];
    case 'doc': return [0.36, -1.02 + by];
    case 'fork': return [0.34, -0.96 + by + 0.05 * Math.sin(t * 4)];
    case 'cross': return [-0.06 * s, -0.95 + by];
    case 'headset': return [s * 0.3, -1.5 + by];
    case 'helmet': return [0.3, -0.78 + by];
    case 'wheel': return [0.42, -1.0 + by];
    case 'table': return [0.34, -0.9 + by];
    case 'cup': return [0.32, -1.08 + by];
    case 'brochure': return [0.3, -1.36 + by];
    case 'card': return [0.5, -1.06 + by];
    case 'pen': return [0.38, -0.92 + by + 0.02 * Math.sin(t * 14)];
    case 'shake': return [0.5, -1.0 + by + 0.04 * Math.sin(t * 12)];
    default: return [s * 0.28, -0.7 + by];
  }
}
function rwFace(C, o, hx, hy) {                                                                 // eyes, brows, mouth on a head centred at (hx, hy), facing +x
  const e = o.e || 'neutral', t = o.t || 0, look = (o.look || 0) * 0.025, blink = (Math.floor(t * 1.3 + (o.seed || 0)) % 5 === 0 && (t * 1.3 + (o.seed || 0)) % 1 < 0.12) && e !== 'closed' && e !== 'laugh';
  const ex = [hx - 0.02, hx + 0.15], ey = hy + 0.02, R = C.fem ? 0.042 : 0.038;
  if (o.vr > -1 && o.vr < 0.5) return;                                                       // the headset covers the eyes (vr 0..0.5)
  for (let i = 0; i < 2; i++) { const x = ex[i] + look, w = i ? 1 : 0.86;
    if (e === 'laugh' || e === 'closed' || blink) { ctx.beginPath(); ctx.arc(x, ey + 0.015, R * 0.9 * w, PI * 1.1, PI * 1.9); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.026; ctx.stroke(); continue; }
    if (e === 'wink' && i === 1) { ctx.beginPath(); ctx.moveTo(x - R, ey); ctx.lineTo(x + R, ey - 0.01); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.026; ctx.stroke(); continue; }
    const big = e === 'shock' ? 1.35 : 1; ctx.beginPath(); ctx.ellipse(x, ey, R * w * big, R * 1.25 * big, 0, 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.016; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(x + 0.008 + look * 0.5, ey + 0.004, R * 0.62 * w, R * 0.85, 0, 0, 7); ctx.fillStyle = e === 'shock' ? RWINK : C.eye; ctx.fill(); ctx.beginPath(); ctx.arc(x + 0.002 + look * 0.5, ey - 0.012, R * 0.28, 0, 7); ctx.fillStyle = '#fff'; ctx.fill();
    if (e === 'smug' || e === 'down' || e === 'sad' || e === 'angry') { ctx.beginPath(); ctx.rect(x - R * 1.4, ey - R * 1.6, R * 2.8, R * (e === 'sad' ? 1.1 : 1.45)); ctx.fillStyle = C.skin; ctx.fill(); ctx.beginPath(); ctx.moveTo(x - R * 1.1, ey - R * (e === 'sad' ? 0.45 : 0.15)); ctx.lineTo(x + R * 1.1, ey - R * (e === 'sad' ? 0.45 : 0.15)); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.022; ctx.stroke(); }
    if (C.fem) { ctx.beginPath(); ctx.moveTo(x + R * 0.9, ey - R * 0.6); ctx.lineTo(x + R * 1.5, ey - R * 1.1); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.016; ctx.stroke(); } }
  // brows
  const bt = { angry: [0.03, -0.03], sad: [-0.03, 0.03], smug: [0.0, -0.03], shock: [-0.035, -0.035], laugh: [-0.01, -0.01] }[e] || [0, 0];
  ctx.strokeStyle = C.hs === 'bald' || C.old ? '#9a9080' : RWINK; ctx.lineWidth = 0.022; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(ex[0] - 0.035, ey - 0.075 + bt[0]); ctx.lineTo(ex[0] + 0.03, ey - 0.075 - bt[0] * 0.3); ctx.moveTo(ex[1] - 0.03, ey - 0.075 - bt[1] * 0.3); ctx.lineTo(ex[1] + 0.04, ey - 0.08 + bt[1]); ctx.stroke();
  if (C.glasses) { for (const x of ex) { ctx.beginPath(); ctx.arc(x + look, ey, 0.062, 0, 7); ctx.fillStyle = 'rgba(220,240,255,0.18)'; ctx.fill(); ctx.strokeStyle = '#5a4630'; ctx.lineWidth = 0.016; ctx.stroke(); } ctx.beginPath(); ctx.moveTo(ex[0] + 0.062, ey); ctx.lineTo(ex[1] - 0.062, ey); ctx.stroke(); }
  // mouth
  const mx = hx + 0.07, my = hy + 0.13, talk = clamp(o.talk || 0) * (0.5 + 0.5 * Math.abs(Math.sin(t * 17 + (o.seed || 0)))), m = o.m || ({ laugh: 'laugh', shock: 'o', smile: 'smile', smug: 'smirk', sad: 'frown', angry: 'frown', closed: 'smile', wink: 'smirk' }[e] || 'flat');
  if (C.stache) { ctx.beginPath(); ctx.moveTo(mx - 0.08, my - 0.02); ctx.quadraticCurveTo(mx, my - 0.06, mx + 0.08, my - 0.02); ctx.quadraticCurveTo(mx, my - 0.01, mx - 0.08, my - 0.02); dgBlobF(C.hs === 'bald' ? '#eceae6' : C.hair, 0.012); }
  if (m === 'laugh' || m === 'o' || talk > 0.12) { const w = m === 'laugh' ? 0.08 : m === 'o' ? 0.032 : 0.045, h = m === 'laugh' ? 0.07 : m === 'o' ? 0.042 : 0.02 + 0.05 * talk;
    ctx.beginPath(); ctx.ellipse(mx, my + h * 0.3, w, h, 0, 0, 7); dgBlobF('#5a1822', 0.016); if (m === 'laugh') { ctx.beginPath(); ctx.rect(mx - w * 0.8, my - h * 0.55, w * 1.6, h * 0.35); ctx.fillStyle = '#fff'; ctx.fill(); } }
  else { ctx.beginPath(); if (m === 'smile') { ctx.moveTo(mx - 0.05, my - 0.005); ctx.quadraticCurveTo(mx, my + 0.04, mx + 0.05, my - 0.005); } else if (m === 'smirk') { ctx.moveTo(mx - 0.045, my + 0.01); ctx.quadraticCurveTo(mx + 0.01, my + 0.02, mx + 0.055, my - 0.025); } else if (m === 'frown') { ctx.moveTo(mx - 0.045, my + 0.015); ctx.quadraticCurveTo(mx, my - 0.015, mx + 0.045, my + 0.015); } else { ctx.moveTo(mx - 0.035, my); ctx.lineTo(mx + 0.035, my); }
    ctx.strokeStyle = C.lips || '#5a3024'; ctx.lineWidth = C.lips ? 0.03 : 0.02; ctx.stroke(); }
  if (o.blush) { for (const x of [ex[0] - 0.03, ex[1] + 0.03]) { ctx.beginPath(); ctx.ellipse(x, ey + 0.08, 0.045, 0.02, 0, 0, 7); ctx.fillStyle = `rgba(240,110,120,${0.6 * o.blush})`; ctx.fill(); } }
  if (o.shade) { ctx.save(); ctx.beginPath(); ctx.ellipse(hx, hy, 0.26, 0.25, 0, 0, 7); ctx.clip(); const g = ctx.createLinearGradient(0, hy - 0.25, 0, hy + 0.08); g.addColorStop(0, `rgba(16,10,24,${0.85 * o.shade})`); g.addColorStop(0.85, `rgba(16,10,24,${0.7 * o.shade})`); g.addColorStop(1, 'rgba(16,10,24,0)'); ctx.fillStyle = g; ctx.fillRect(hx - 0.3, hy - 0.3, 0.6, 0.38); ctx.restore();
    if (o.glint) { for (const x of ex) { ctx.beginPath(); ctx.ellipse(x, ey, 0.03, 0.012, 0, 0, 7); ctx.fillStyle = `rgba(255,255,255,${o.glint})`; ctx.fill(); } } }
  if (o.sweat) { ctx.save(); ctx.globalAlpha = o.sweat; ctx.beginPath(); ctx.moveTo(hx + 0.24, hy - 0.16); ctx.quadraticCurveTo(hx + 0.29, hy - 0.06, hx + 0.25, hy - 0.03); ctx.quadraticCurveTo(hx + 0.2, hy - 0.05, hx + 0.24, hy - 0.16); dgBlobF('#bfe6ff', 0.012); ctx.restore(); }
}
function rwHairBack(C, hx, hy, t) {
  if (C.hs === 'long') { ctx.beginPath(); ctx.moveTo(hx - 0.26, hy - 0.06); ctx.bezierCurveTo(hx - 0.34, hy - 0.36, hx + 0.32, hy - 0.38, hx + 0.24, hy - 0.04); ctx.quadraticCurveTo(hx + 0.2, hy + 0.32, hx + 0.06, hy + 0.52); ctx.quadraticCurveTo(hx - 0.2, hy + 0.62, hx - 0.38, hy + 0.5); ctx.quadraticCurveTo(hx - 0.36, hy + 0.2, hx - 0.26, hy - 0.06); dgBlobF(C.hair, 0.024); }
  if (C.hs === 'pony') { ctx.beginPath(); ctx.moveTo(hx - 0.2, hy - 0.16); ctx.quadraticCurveTo(hx - 0.5, hy - 0.1 + 0.03 * Math.sin(t * 5), hx - 0.42, hy + 0.3); ctx.quadraticCurveTo(hx - 0.3, hy + 0.05, hx - 0.18, hy - 0.04); ctx.closePath(); dgBlobF(C.hair, 0.022); }
}
function rwHairFront(C, hx, hy) {
  const H = C.hair; ctx.lineJoin = 'round';
  if (C.hs === 'messy') { ctx.beginPath(); const pts = [[-0.27, 0.02], [-0.3, -0.16], [-0.2, -0.3], [-0.02, -0.34], [0.16, -0.3], [0.27, -0.18], [0.28, -0.04], [0.21, -0.12], [0.17, -0.02], [0.1, -0.14], [0.03, -0.03], [-0.04, -0.14], [-0.12, -0.02], [-0.18, -0.12]];
    pts.forEach(([x, y], i) => i ? ctx.lineTo(hx + x, hy + y) : ctx.moveTo(hx + x, hy + y)); ctx.closePath(); dgBlobF(H, 0.024);
    ctx.beginPath(); ctx.moveTo(hx - 0.02, hy - 0.33); ctx.lineTo(hx + 0.06, hy - 0.46); ctx.lineTo(hx + 0.08, hy - 0.32); ctx.moveTo(hx - 0.12, hy - 0.31); ctx.lineTo(hx - 0.2, hy - 0.42); ctx.lineTo(hx - 0.05, hy - 0.33); dgBlobF(H, 0.02);
    ctx.beginPath(); ctx.moveTo(hx - 0.16, hy - 0.24); ctx.quadraticCurveTo(hx, hy - 0.31, hx + 0.16, hy - 0.24); ctx.strokeStyle = C.hairH; ctx.lineWidth = 0.025; ctx.stroke(); }
  else if (C.hs === 'long') { ctx.beginPath(); ctx.moveTo(hx + 0.18, hy - 0.26); ctx.bezierCurveTo(hx - 0.08, hy - 0.4, hx - 0.32, hy - 0.2, hx - 0.28, hy + 0.2); ctx.quadraticCurveTo(hx - 0.2, hy - 0.04, hx - 0.06, hy - 0.12); ctx.quadraticCurveTo(hx + 0.08, hy - 0.2, hx + 0.18, hy - 0.26); dgBlobF(H, 0.022);
    ctx.beginPath(); ctx.moveTo(hx + 0.17, hy - 0.26); ctx.quadraticCurveTo(hx + 0.3, hy - 0.18, hx + 0.27, hy + 0.06); ctx.quadraticCurveTo(hx + 0.24, hy - 0.1, hx + 0.12, hy - 0.18); ctx.closePath(); dgBlobF(H, 0.02); ctx.beginPath(); ctx.arc(hx - 0.04, hy - 0.12, 0.2, PI * 1.15, PI * 1.6); ctx.strokeStyle = C.hairH; ctx.lineWidth = 0.025; ctx.stroke(); }
  else if (C.hs === 'quiff') { ctx.beginPath(); ctx.moveTo(hx - 0.26, hy - 0.02); ctx.bezierCurveTo(hx - 0.3, hy - 0.3, hx - 0.06, hy - 0.4, hx + 0.12, hy - 0.42); ctx.quadraticCurveTo(hx + 0.32, hy - 0.4, hx + 0.27, hy - 0.2); ctx.quadraticCurveTo(hx + 0.14, hy - 0.26, hx + 0.02, hy - 0.2); ctx.quadraticCurveTo(hx - 0.16, hy - 0.16, hx - 0.26, hy - 0.02); dgBlobF(H, 0.022);
    ctx.beginPath(); ctx.moveTo(hx - 0.12, hy - 0.3); ctx.quadraticCurveTo(hx + 0.06, hy - 0.4, hx + 0.24, hy - 0.32); ctx.strokeStyle = C.hairH; ctx.lineWidth = 0.022; ctx.stroke(); }
  else if (C.hs === 'slick' || C.hs === 'short') { ctx.beginPath(); ctx.moveTo(hx - 0.26, hy - 0.0); ctx.bezierCurveTo(hx - 0.28, hy - 0.34, hx + 0.22, hy - 0.4, hx + 0.27, hy - 0.12); ctx.quadraticCurveTo(hx + 0.12, hy - 0.2, hx - 0.02, hy - 0.18); ctx.quadraticCurveTo(hx - 0.16, hy - 0.14, hx - 0.26, hy - 0.0); dgBlobF(H, 0.022);
    ctx.beginPath(); ctx.moveTo(hx - 0.14, hy - 0.26); ctx.quadraticCurveTo(hx + 0.04, hy - 0.34, hx + 0.2, hy - 0.24); ctx.strokeStyle = C.hairH; ctx.lineWidth = 0.02; ctx.stroke(); }
  else if (C.hs === 'bun') { ctx.beginPath(); ctx.arc(hx - 0.12, hy - 0.32, 0.1, 0, 7); dgBlobF(H, 0.02); ctx.beginPath(); ctx.moveTo(hx - 0.26, hy + 0.02); ctx.bezierCurveTo(hx - 0.28, hy - 0.34, hx + 0.22, hy - 0.38, hx + 0.27, hy - 0.1); ctx.quadraticCurveTo(hx + 0.1, hy - 0.22, hx - 0.06, hy - 0.16); ctx.quadraticCurveTo(hx - 0.2, hy - 0.1, hx - 0.26, hy + 0.02); dgBlobF(H, 0.022); }
  else if (C.hs === 'pony') { ctx.beginPath(); ctx.moveTo(hx - 0.26, hy + 0.0); ctx.bezierCurveTo(hx - 0.28, hy - 0.34, hx + 0.22, hy - 0.38, hx + 0.27, hy - 0.08); ctx.quadraticCurveTo(hx + 0.12, hy - 0.22, hx - 0.04, hy - 0.16); ctx.quadraticCurveTo(hx - 0.18, hy - 0.12, hx - 0.26, hy + 0.0); dgBlobF(H, 0.022); ctx.beginPath(); ctx.arc(hx - 0.2, hy - 0.16, 0.035, 0, 7); dgBlobF('#e05a8a', 0.012); }
  else if (C.hs === 'thin') { ctx.beginPath(); ctx.moveTo(hx - 0.26, hy + 0.04); ctx.quadraticCurveTo(hx - 0.3, hy - 0.2, hx - 0.14, hy - 0.26); ctx.lineTo(hx - 0.12, hy - 0.16); ctx.quadraticCurveTo(hx - 0.2, hy - 0.08, hx - 0.2, hy + 0.06); ctx.closePath(); dgBlobF(H, 0.018);
    ctx.beginPath(); ctx.moveTo(hx - 0.1, hy - 0.3); ctx.quadraticCurveTo(hx + 0.04, hy - 0.36, hx + 0.18, hy - 0.28); ctx.strokeStyle = H; ctx.lineWidth = 0.03; ctx.stroke(); }
  else if (C.hs === 'bald') { ctx.beginPath(); ctx.moveTo(hx - 0.26, hy + 0.04); ctx.quadraticCurveTo(hx - 0.3, hy - 0.14, hx - 0.18, hy - 0.2); ctx.lineTo(hx - 0.16, hy - 0.1); ctx.quadraticCurveTo(hx - 0.21, hy - 0.04, hx - 0.2, hy + 0.06); ctx.closePath(); dgBlobF(H, 0.018);
    ctx.beginPath(); ctx.arc(hx + 0.02, hy - 0.18, 0.08, PI * 1.1, PI * 1.6); ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = 0.025; ctx.stroke(); }
  if (C.beard) { ctx.beginPath(); ctx.moveTo(hx - 0.22, hy + 0.04); ctx.quadraticCurveTo(hx - 0.2, hy + 0.3, hx + 0.06, hy + 0.36); ctx.quadraticCurveTo(hx + 0.26, hy + 0.3, hx + 0.25, hy + 0.04); ctx.quadraticCurveTo(hx + 0.16, hy + 0.17, hx + 0.07, hy + 0.17); ctx.quadraticCurveTo(hx - 0.06, hy + 0.17, hx - 0.22, hy + 0.04); dgBlobF(H, 0.018); }
}
function rwBody(C, o, by) {                                                                     // torso (and skirt) between shoulders (y -1.2) and hips (-0.62), shifted by `by` when seated
  const top = -1.22 + by, hip = -0.6 + by;
  if (C.style === 'dress') { ctx.beginPath(); ctx.moveTo(-0.19, top + 0.06); ctx.lineTo(0.19, top + 0.06); ctx.lineTo(0.24, hip); ctx.quadraticCurveTo(0.3, hip + 0.26, 0.28, hip + 0.32); ctx.lineTo(-0.28, hip + 0.32); ctx.quadraticCurveTo(-0.3, hip + 0.26, -0.24, hip); ctx.closePath(); dgBlobF(C.top);
    ctx.beginPath(); ctx.moveTo(-0.14, top + 0.07); ctx.quadraticCurveTo(0, top + 0.2, 0.14, top + 0.07); ctx.fillStyle = C.skin; ctx.fill();
    if (C.gold) { ctx.beginPath(); ctx.moveTo(-0.1, top + 0.08); ctx.quadraticCurveTo(0, top + 0.18, 0.1, top + 0.08); ctx.strokeStyle = '#f2c84a'; ctx.lineWidth = 0.014; ctx.stroke(); ctx.beginPath(); ctx.arc(0, top + 0.16, 0.022, 0, 7); dgBlobF('#f6d46a', 0.01); }
    for (const sx of [-0.15, 0.15]) { ctx.beginPath(); ctx.moveTo(sx, top + 0.07); ctx.lineTo(sx * 1.1, top - 0.02); ctx.strokeStyle = C.top; ctx.lineWidth = 0.03; ctx.stroke(); }
    return; }
  ctx.beginPath(); ctx.roundRect(-0.24, top, 0.48, hip - top + 0.04, 0.1); dgBlobF(C.top);
  ctx.beginPath(); ctx.roundRect(-0.24, top, 0.14, hip - top + 0.04, [0.1, 0, 0, 0.1]); ctx.fillStyle = C.topS; ctx.globalAlpha *= 0.6; ctx.fill(); ctx.globalAlpha /= 0.6;
  if ((o.stain || 0) > 0.01) { const sn = clamp(o.stain); ctx.save(); ctx.globalAlpha *= 0.85 * sn; ctx.fillStyle = '#4a2a14'; ctx.beginPath(); ctx.ellipse(0.04, top + 0.24, 0.14 * sn + 0.03, 0.11 * sn + 0.02, 0.3, 0, 7); ctx.fill(); for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.ellipse(-0.05 + i * 0.06, top + 0.3 + 0.06 * sn + i * 0.035, 0.022, 0.05 * sn + 0.01, 0, 0, 7); ctx.fill(); } ctx.restore(); }
  if (C.style === 'hoodie') { ctx.beginPath(); ctx.moveTo(-0.2, top + 0.02); ctx.quadraticCurveTo(0, top + 0.14, 0.2, top + 0.02); ctx.strokeStyle = C.topS; ctx.lineWidth = 0.05; ctx.stroke(); for (const x of [-0.05, 0.07]) { ctx.beginPath(); ctx.moveTo(x, top + 0.08); ctx.lineTo(x, top + 0.26); ctx.strokeStyle = '#f2f0ea'; ctx.lineWidth = 0.018; ctx.stroke(); }
    ctx.beginPath(); ctx.roundRect(-0.16, hip - 0.22, 0.34, 0.12, 0.04); ctx.strokeStyle = C.topS; ctx.lineWidth = 0.018; ctx.stroke(); }
  else if (C.style === 'suit' || C.style === 'vest') { ctx.beginPath(); ctx.moveTo(-0.08, top + 0.01); ctx.lineTo(0.02, top + 0.3); ctx.lineTo(0.12, top + 0.01); ctx.closePath(); dgBlobF(C.style === 'vest' ? '#f2f0ea' : '#f2f0ea', 0.014);
    if (C.tie) { ctx.beginPath(); ctx.moveTo(0.02, top + 0.04); ctx.lineTo(-0.03, top + 0.01); ctx.lineTo(-0.03, top + 0.08); ctx.closePath(); ctx.moveTo(0.02, top + 0.04); ctx.lineTo(0.07, top + 0.01); ctx.lineTo(0.07, top + 0.08); ctx.closePath(); dgBlobF(C.tie, 0.01); }
    else { ctx.beginPath(); ctx.moveTo(-0.02, top + 0.06); ctx.quadraticCurveTo(0.02, top + 0.14, 0.08, top + 0.06); ctx.strokeStyle = '#f2c84a'; ctx.lineWidth = 0.016; ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(-0.09, top + 0.01); ctx.lineTo(-0.02, top + 0.32); ctx.moveTo(0.13, top + 0.01); ctx.lineTo(0.06, top + 0.32); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.016; ctx.stroke(); }
  else if (C.style === 'varsity') { ctx.beginPath(); ctx.moveTo(-0.1, top + 0.01); ctx.lineTo(0.02, top + 0.16); ctx.lineTo(0.14, top + 0.01); ctx.closePath(); dgBlobF('#f2f0ea', 0.012);
    ctx.fillStyle = '#efe6cf'; ctx.fillRect(-0.24, hip - 0.04, 0.48, 0.07); ctx.strokeStyle = '#c8323c'; ctx.lineWidth = 0.016; ctx.beginPath(); ctx.moveTo(-0.24, hip - 0.005); ctx.lineTo(0.24, hip - 0.005); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0.04, top + 0.05); ctx.lineTo(0.04, hip - 0.05); ctx.strokeStyle = '#efe6cf'; ctx.lineWidth = 0.014; ctx.stroke();
    ctx.save(); ctx.translate(-0.11, top + 0.24); ctx.scale(o.f || 1, 1); ctx.font = '900 0.17px Anton, Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineWidth = 0.03; ctx.strokeStyle = '#efe6cf'; ctx.strokeText('U', 0, 0); ctx.fillStyle = '#c8323c'; ctx.fillText('U', 0, 0); ctx.restore(); }
  else if (C.style === 'sweater') { for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-0.22, top + 0.16 + i * 0.12); ctx.lineTo(0.22, top + 0.16 + i * 0.12); ctx.strokeStyle = C.topS; ctx.lineWidth = 0.012; ctx.stroke(); } }
}
function rwHuman(kind, P, o) {
  o = o || {}; const C = RWK[kind] || RWK.dinA, f = o.f || 1, k = (o.k || 1) * 0.84, t = o.t || 0, a = clamp(o.a ?? 1); if (a <= 0.01) return;
  const sit = clamp(o.sit || 0), walk = clamp(o.walk || 0), ph = t * 8 + (o.seed || 0), sw = Math.sin(ph) * 0.16 * walk, bob = (o.bob || 0) * 0.03 * Math.sin(t * 22 + (o.seed || 0)), by = sit * 0.064;
  const lie = clamp(o.lie || 0);                                                                  // lying down: the sprite turns around his feet (o.lieA radians at lie = 1, default 60 degrees: along a bed seen in iso)
  if (!o.noShadow && lie < 0.3) dgShadow(P, 0.38 * k, 0.36 * a * (1 - lie / 0.3));
  const back = (o.back || 0) > 0.5;
  const p = rwIn(P, o, k, () => {
    ctx.globalAlpha = a; if (lie > 0) ctx.rotate(lie * (o.lieA ?? PI / 3)); ctx.translate(0, -Math.abs(Math.sin(ph)) * 0.04 * walk + bob);
    const hx = 0.05, hy = -1.5 + by, skin = C.skin;
    // behind: the back arm, the FOOD backpack, long hair
    if (o.pack && !back) { ctx.beginPath(); ctx.roundRect(-0.46, -1.24 + by, 0.34, 0.46, 0.09); dgBlobF('#3c4c6e'); ctx.beginPath(); ctx.roundRect(-0.44, -1.0 + by, 0.28, 0.16, 0.05); dgBlobF('#2e3c5a', 0.012); ctx.fillStyle = '#e8c45e'; ctx.fillRect(-0.32, -0.97 + by, 0.05, 0.03); }
    if (o.bag) { ctx.beginPath(); ctx.roundRect(-0.52, -1.3 + by, 0.42, 0.52, 0.05); dgBlobF('#f2a020'); ctx.fillStyle = '#d48410'; ctx.fillRect(-0.52, -1.3 + by, 0.42, 0.08); ctx.save(); ctx.translate(-0.31, -1.02 + by); ctx.scale(f, 1); ctx.font = '800 0.11px Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#1a1010'; ctx.fillText('FOOD', 0, 0); ctx.restore(); }
    if (!back) rwHairBack(C, hx, hy, t);
    const ab = rwHand(back ? 'down' : (o.ab || 'down'), -1, o, by); rwArm(-0.2, -1.12 + by, ab[0], ab[1], C.sleeveS || C.topS, 0.11, skin);
    // legs
    if (back && sit > 0.5) { }
    else if (sit > 0.5) { for (const [x, s] of [[-0.06, -1], [0.08, 1]]) { dgLimb(x, -0.58 + by, x + 0.34, -0.56 + by, 0.15, C.leg); dgLimb(x + 0.34, -0.56 + by, x + 0.36, -0.12, 0.14, C.leg); ctx.beginPath(); ctx.ellipse(x + 0.41, -0.07, 0.12, 0.065, 0, 0, 2 * PI); dgBlobF(C.shoe); } }
    else for (const [x, s] of [[-0.1, -1], [0.1, 1]]) { const fx = x + s * sw, lift = Math.max(0, s * Math.cos(ph)) * 0.07 * walk, legCol = C.style === 'dress' ? C.skin : C.leg; dgLimb(x, -0.62, fx, -0.1 - lift, C.style === 'dress' ? 0.1 : 0.15, legCol); ctx.beginPath(); ctx.ellipse(fx + 0.05, -0.06 - lift, 0.13, 0.07, 0, 0, 2 * PI); dgBlobF(C.shoe); }
    if (back) { rwBody(Object.assign({}, C, { style: C.style === 'dress' ? 'dress' : 'plain' }), o, by); if (C.style === 'hoodie') { ctx.beginPath(); ctx.ellipse(0.0, -1.16 + by, 0.2, 0.1, 0, 0, 7); dgBlobF(C.topS, 0.02); }
      if (o.pack) { ctx.beginPath(); ctx.roundRect(-0.19, -1.18 + by, 0.38, 0.48, 0.09); dgBlobF('#3c4c6e'); ctx.beginPath(); ctx.roundRect(-0.15, -0.94 + by, 0.3, 0.17, 0.05); dgBlobF('#2e3c5a', 0.012); } }
    else rwBody(C, o, by);
    if ((o.bag || o.pack) && !back) for (const x of [-0.17, 0.15]) { ctx.beginPath(); ctx.moveTo(x, -1.2 + by); ctx.lineTo(x + 0.02, -0.78 + by); ctx.strokeStyle = '#2a2a33'; ctx.lineWidth = 0.05; ctx.stroke(); }
    // head
    ctx.beginPath(); ctx.ellipse(hx - 0.02, hy + 0.17, 0.08, 0.06, 0, 0, 7); ctx.fillStyle = skin; ctx.fill();
    ctx.beginPath(); ctx.ellipse(hx - 0.24, hy + 0.02, 0.05, 0.07, 0, 0, 7); dgBlobF(skin, 0.018);
    ctx.beginPath(); ctx.ellipse(hx, hy, 0.255, 0.245, 0, 0, 2 * PI); dgBlobF(skin, 0.024);
    if (C.gold) { ctx.beginPath(); ctx.arc(hx - 0.24, hy + 0.1, 0.022, 0, 7); dgBlobF('#f6d46a', 0.01); }
    if (back) { rwHairBack(C, hx, hy, t); ctx.beginPath(); ctx.ellipse(hx - 0.01, hy - 0.04, 0.262, 0.238, 0, 0, 2 * PI); dgBlobF(C.hair, 0.024);   // the back of his head
      ctx.strokeStyle = C.hairH; ctx.lineWidth = 0.02; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(hx - 0.12 + i * 0.11, hy - 0.2); ctx.quadraticCurveTo(hx - 0.1 + i * 0.1, hy, hx - 0.14 + i * 0.12, hy + 0.12); ctx.stroke(); }
      if (C.hs === 'messy') for (const [dx, dy] of [[-0.12, -0.24], [0.02, -0.29], [0.15, -0.23]]) { ctx.beginPath(); ctx.moveTo(hx + dx - 0.05, hy + dy + 0.06); ctx.lineTo(hx + dx + 0.02, hy + dy - 0.06); ctx.lineTo(hx + dx + 0.06, hy + dy + 0.06); ctx.closePath(); dgBlobF(C.hair, 0.016); }
      return; }
    rwHairFront(C, hx, hy); rwFace(C, o, hx, hy);
    const vr = o.vr ?? -1; if (vr > -1) { const y = hy + 0.02 - 0.3 * eo3c(vr); ctx.beginPath(); ctx.roundRect(hx - 0.2, y - 0.07, 0.44, 0.14, 0.05); dgBlobF('#2b2e3a', 0.022); ctx.beginPath(); ctx.moveTo(hx - 0.14, y); ctx.lineTo(hx + 0.2, y); ctx.strokeStyle = `rgba(110,230,255,${0.95 * (1 - vr)})`; ctx.lineWidth = 0.025; ctx.stroke(); }
    // the front arm and what it holds
    const af = o.af || 'down', h = rwHand(af, 1, o, by); rwArm(0.2, -1.12 + by, h[0], h[1], C.sleeve || C.top, 0.11, skin);
    if (af === 'phone' || af === 'phonedown') { ctx.save(); ctx.translate(h[0] + 0.02, h[1] - 0.06); ctx.rotate(-0.15); ctx.beginPath(); ctx.roundRect(-0.05, -0.1, 0.1, 0.2, 0.02); dgBlobF('#15161c', 0.014); ctx.fillStyle = o.phoneGlow ? '#8cff9a' : '#7ec8ff'; ctx.fillRect(-0.035, -0.085, 0.07, 0.17); ctx.restore(); }
    if (af === 'watch') { ctx.beginPath(); ctx.ellipse(h[0], h[1] + 0.07, 0.05, 0.035, 0, 0, 7); dgBlobF('#f6d46a', 0.012); }
    if (af === 'wine' || af === 'table') { if (af === 'wine') { ctx.beginPath(); ctx.moveTo(h[0] - 0.05, h[1] - 0.2); ctx.quadraticCurveTo(h[0] - 0.05, h[1] - 0.06, h[0], h[1] - 0.05); ctx.quadraticCurveTo(h[0] + 0.05, h[1] - 0.06, h[0] + 0.05, h[1] - 0.2); ctx.closePath(); ctx.fillStyle = 'rgba(220,240,255,0.5)'; ctx.fill(); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.012; ctx.stroke(); ctx.beginPath(); ctx.moveTo(h[0] - 0.045, h[1] - 0.13); ctx.quadraticCurveTo(h[0], h[1] - 0.04, h[0] + 0.045, h[1] - 0.13); ctx.closePath(); ctx.fillStyle = '#8a1428'; ctx.fill(); } }
    if (af === 'doc') { ctx.save(); ctx.translate(h[0] + 0.08, h[1] - 0.06); ctx.rotate(0.1); ctx.beginPath(); ctx.rect(-0.1, -0.13, 0.2, 0.26); dgBlobF('#f6f0e0', 0.012); for (let i = 0; i < 4; i++) { ctx.fillStyle = 'rgba(60,40,30,0.5)'; ctx.fillRect(-0.07, -0.09 + i * 0.05, 0.14, 0.012); } ctx.restore(); }
    if (af === 'helmet') { ctx.beginPath(); ctx.arc(h[0] + 0.06, h[1] + 0.04, 0.13, PI, 0); ctx.lineTo(h[0] + 0.19, h[1] + 0.08); ctx.lineTo(h[0] - 0.07, h[1] + 0.08); ctx.closePath(); dgBlobF('#c8323c', 0.02); }
    if (af === 'bag') { ctx.beginPath(); ctx.roundRect(h[0] - 0.08, h[1], 0.2, 0.22, 0.02); dgBlobF('#c8a070', 0.016); ctx.beginPath(); ctx.arc(h[0] + 0.02, h[1], 0.05, PI, 0); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.012; ctx.stroke(); }
    if (af === 'cup') { ctx.save(); ctx.translate(h[0] + 0.04, h[1] - 0.04); if (o.pour) ctx.rotate(1.7 * clamp(o.pour)); ctx.beginPath(); ctx.moveTo(-0.055, -0.1); ctx.lineTo(0.055, -0.1); ctx.lineTo(0.04, 0.06); ctx.lineTo(-0.04, 0.06); ctx.closePath(); dgBlobF('#f4f2ec', 0.012); ctx.fillStyle = '#9a6a3a'; ctx.fillRect(-0.05, -0.05, 0.1, 0.05); ctx.beginPath(); ctx.roundRect(-0.065, -0.13, 0.13, 0.035, 0.01); dgBlobF('#3a2a20', 0.01); ctx.restore(); }
    if (af === 'brochure') { ctx.save(); ctx.translate(h[0] - 0.08, h[1] - 0.1); ctx.rotate(-0.06); const W = 0.5, Hh = 0.42; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-W / 2 + i * W / 3, -Hh / 2 + (i === 1 ? 0.0 : 0.02)); ctx.lineTo(-W / 2 + (i + 1) * W / 3, -Hh / 2 + (i === 1 ? 0.02 : 0.0)); ctx.lineTo(-W / 2 + (i + 1) * W / 3, Hh / 2 + (i === 1 ? 0.02 : 0.0)); ctx.lineTo(-W / 2 + i * W / 3, Hh / 2 + (i === 1 ? 0.0 : 0.02)); ctx.closePath(); dgBlobF(i === 1 ? '#f2f4f8' : '#e6eaf2', 0.012); }
      ctx.fillStyle = '#2a5ab0'; ctx.fillRect(-W / 2 + 0.02, -Hh / 2 + 0.03, W - 0.04, 0.09); ctx.fillStyle = '#c8a040'; ctx.beginPath(); ctx.arc(0, 0.04, 0.06, 0, 7); ctx.fill(); ctx.fillStyle = 'rgba(40,50,80,0.45)'; for (let i = 0; i < 3; i++) ctx.fillRect(-W / 2 + 0.05, 0.12 + i * 0.03, W - 0.1, 0.012); ctx.restore(); }
    if (af === 'card') { ctx.save(); ctx.translate(h[0] + 0.05, h[1] - 0.03); ctx.rotate(-0.3); ctx.beginPath(); ctx.roundRect(-0.07, -0.045, 0.14, 0.09, 0.012); dgBlobF(o.cardCol || '#101014', 0.01); ctx.fillStyle = '#c8a040'; ctx.fillRect(-0.05, -0.02, 0.025, 0.02); ctx.restore(); }
    if (af === 'pen') { ctx.save(); ctx.translate(h[0] + 0.02, h[1]); ctx.rotate(0.5); ctx.fillStyle = '#1a2a6a'; ctx.fillRect(-0.012, -0.14, 0.024, 0.16); ctx.restore(); }
    if (o.fx === 'loser') { }
  });
  return p;
}
const eo3c = u => 1 - Math.pow(1 - clamp(u), 3);
// a delivery scooter (side view sprite, about 1.8 m long), facing right
function rwIn(P, o, k, fn) {                                                                    // a side-view sprite laid along its road: o.dir = screen direction of travel (unit), else a plain flip
  if (!o.dir) return dgIn(P, o.f || 1, k, fn); const p = ip(P[0], P[1], P[2]); ctx.save(); ctx.translate(p[0], p[1]); ctx.transform(o.dir[0] * IS * k, o.dir[1] * IS * k, 0, IS * k, 0, 0); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; fn(); ctx.restore(); return p;
}
function rwDirX(f) { return f > 0 ? [C30, S30] : [-C30, -S30]; }                                    // along the world x axis
function rwDirW(dx, dy) { const a = (dx - dy) * C30, b = (dx + dy) * S30, n = Math.hypot(a, b) || 1; return [a / n, b / n]; }   // a world direction on screen
function rwScooter(P, o) {
  o = o || {}; const k = o.k || 1, dir = o.dir || rwDirX(o.f || 1), f = dir[0] < 0 ? -1 : 1; dgShadow(P, 0.9 * k, 0.35);
  return rwIn(P, { dir }, k, () => {
    for (const wx of [-0.62, 0.66]) { ctx.beginPath(); ctx.arc(wx, -0.22, 0.22, 0, 7); dgBlobF('#15151c', 0.04); ctx.beginPath(); ctx.arc(wx, -0.22, 0.09, 0, 7); ctx.fillStyle = '#8a8a96'; ctx.fill(); }
    ctx.beginPath(); ctx.moveTo(-0.86, -0.36); ctx.quadraticCurveTo(-0.82, -0.7, -0.45, -0.7); ctx.lineTo(0.12, -0.7); ctx.lineTo(0.28, -0.36); ctx.lineTo(0.45, -0.36); ctx.lineTo(0.5, -1.02); ctx.lineTo(0.64, -1.02); ctx.lineTo(0.62, -0.34); ctx.quadraticCurveTo(0.78, -0.32, 0.86, -0.24); ctx.lineTo(-0.42, -0.24); ctx.quadraticCurveTo(-0.78, -0.24, -0.86, -0.36); ctx.closePath(); dgBlobF('#c8323c', 0.04);
    ctx.beginPath(); ctx.moveTo(-0.58, -0.72); ctx.quadraticCurveTo(-0.24, -0.82, 0.08, -0.72); ctx.lineTo(0.04, -0.66); ctx.lineTo(-0.58, -0.66); ctx.closePath(); dgBlobF('#1d1d26', 0.03);
    ctx.beginPath(); ctx.moveTo(0.4, -1.05); ctx.lineTo(0.78, -1.07); ctx.strokeStyle = RWINK; ctx.lineWidth = 0.06; ctx.stroke(); ctx.beginPath(); ctx.arc(0.8, -0.74, 0.06, 0, 7); dgBlobF('#fff6c0', 0.02);
    ctx.beginPath(); ctx.roundRect(-1.02, -1.32, 0.56, 0.5, 0.05); dgBlobF('#f2a020', 0.04); ctx.save(); ctx.translate(-0.74, -1.06); ctx.scale(f, 1); ctx.font = '800 0.14px Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#1a1010'; ctx.fillText('FOOD', 0, 0); ctx.restore();
  });
}
