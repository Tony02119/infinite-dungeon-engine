// =================================================================== INFINITE DUNGEON · Day 9 (3 Dec 2026): the cursed treasure room, at the entrance (left end of coil 5, the first coil after the cave)
// Vote of Day 8: @sampat10504 (92 likes): "a cursed treasure room at the entrance where if the adventurers take the treasure they are cursed to become monsters in the dungeon".
// ST keys: ctB (0..1: 0..0.35 dig, 0.35..0.7 walls, 0.7..0.9 the gold, the chests and the sigil, 0.9..1 the runes and the fires) ctGold (0..1 the gold; follows ctB by default)
//   ctCurse (0..1 the curse flares: violet light, wisps rising from the gold, a ghost skull over the heap) ctGrab (0..1 one coin lifts off the big heap and turns violet)
//   ctGhost (0..1 a blue plan and a "?" before it is built)
const DGCT = { x0: -21.0, x1: -13.6, y0: -3.0, zf: DGLZ(5) }; DGCT.zc = DGCT.zf + 5.0;
function dgCurseClip() { const A = DGCT, m = (A.x0 + A.x1) / 2, w = (A.x1 - A.x0) / 2, top = A.zc - 1.1, pts = [[A.x0, 0, A.zf], [A.x1, 0, A.zf], [A.x1, 0, top]]; for (let k = 1; k < 12; k++) { const a = k / 12 * PI; pts.push([m + Math.cos(a) * w, 0, top + Math.sin(a) * 1.1]); } pts.push([A.x0, 0, top]); return pts; }
const ctE3 = u => 1 - Math.pow(1 - clamp(u), 3);
const ctV = (k, a = 1) => `rgba(${lerp(130, 215, k) | 0},${lerp(70, 140, k) | 0},255,${a * (0.55 + 0.45 * k)})`;
function dgCurseGhost(t) {
  const a = clamp(sv('ctGhost', 0)); if (a <= 0.01) return; const A = DGCT, cx = (A.x0 + A.x1) / 2;
  dgBlueprint(dgCurseClip(), e => { const c = ip(cx, -1.5, A.zf); ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 1.6 * IRS * e, IS * 0.92 * IRS * e, 0, 0, 2 * PI); ctx.stroke();
    for (const [x, y, h] of [[cx, -1.5, 1.3], [A.x0 + 1.3, -2.0, 0.6], [A.x1 - 1.3, -1.0, 0.5]]) { const b = ip(x, y, A.zf), q = ip(x, y, A.zf + h * e); ctx.beginPath(); ctx.moveTo(b[0] - IS * 0.8 * e, b[1]); ctx.lineTo(q[0], q[1]); ctx.lineTo(b[0] + IS * 0.8 * e, b[1]); ctx.stroke(); } }, a, t);
  const c = ip(cx, -1.5, A.zf + 2.3), px = Math.max(16, IS * 2.0);
  dgEmit(() => { ctx.save(); ctx.globalAlpha = clamp(a * 1.5 - 0.5); ctx.font = `400 ${px}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = 'rgba(150,230,255,0.95)'; ctx.fillText('?', c[0], c[1] + Math.sin(t * 4) * IS * 0.08); ctx.restore(); });
}
function dgCurseSkull(s, eyes) {                                                               // a skull in sprite coordinates (y down), s = metres
  ctx.save(); ctx.scale(s, s); ctx.beginPath(); ctx.ellipse(0, -0.12, 0.34, 0.31, 0, 0, 2 * PI); ctx.rect(-0.2, 0.08, 0.4, 0.2); ctx.fillStyle = '#e8e0f4'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.05; ctx.stroke();
  for (const sd of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sd * 0.13, -0.1, 0.09, 0.1, 0, 0, 2 * PI); ctx.fillStyle = eyes > 0.05 ? `rgba(${lerp(40, 190, eyes) | 0},${lerp(20, 110, eyes) | 0},${lerp(50, 255, eyes) | 0},1)` : '#24142e'; ctx.fill(); }
  ctx.beginPath(); ctx.moveTo(0, 0.0); ctx.lineTo(-0.05, 0.08); ctx.lineTo(0.05, 0.08); ctx.closePath(); ctx.fillStyle = '#24142e'; ctx.fill();
  ctx.strokeStyle = '#24142e'; ctx.lineWidth = 0.03; ctx.beginPath(); for (const x of [-0.1, 0, 0.1]) { ctx.moveTo(x, 0.12); ctx.lineTo(x, 0.26); } ctx.stroke(); ctx.restore();
}
function dgCurseRoom(t) {
  const b = clamp(sv('ctB', 0)); if (b <= 0.001) { dgCurseGhost(t); return; }
  const A = DGCT, cx = (A.x0 + A.x1) / 2, clipW = dgCurseClip(), clipS = dgScreen(clipW), dig = clamp(b / 0.35), bld = clamp((b - 0.35) / 0.35), prop = clamp((b - 0.7) / 0.2), rn = clamp((b - 0.9) / 0.1),
    cu = clamp(sv('ctCurse', 0)), gl = clamp(rn * 0.55 + cu), bw = ctE3(bld), gold = clamp(sv('ctGold', prop)), grab = clamp(sv('ctGrab', 0));
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(cx, A.y0 * 0.6, A.zf + 1.6), R = IS * 9 * ctE3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0d0912'; ctx.fillRect(0, 0, vw, vh);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zf, A.zc, 9201); if (bld > 0) dgBricks(A.x0, A.x1, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.42, 9211, [100, 88, 126], 0.86);
    if (prop > 0.01) { const e = eOutBack(prop, 1.4);                                                                                     // the sigil of the curse on the back wall: two rings, six marks and a skull
      ctx.save(); ctx.translate(cx, A.zf + 2.65); ctx.scale(e, e); ctx.strokeStyle = ctV(gl, 0.95); ctx.lineWidth = 0.07; ctx.beginPath(); ctx.arc(0, 0, 0.78, 0, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 0.6, 0, 2 * PI); ctx.stroke();
      for (let k = 0; k < 6; k++) { const an = k / 6 * 2 * PI + 0.26; ctx.beginPath(); ctx.moveTo(Math.cos(an) * 0.6, Math.sin(an) * 0.6); ctx.lineTo(Math.cos(an) * 0.78, Math.sin(an) * 0.78); ctx.stroke(); }
      ctx.scale(1, -1); dgCurseSkull(1.1, gl); ctx.restore();
      for (const x of [A.x0 + 0.9, A.x1 - 0.9]) { ctx.save(); ctx.translate(x, A.zf + 2.2); ctx.scale(e, e); ctx.fillStyle = '#4a2a5a'; ctx.fillRect(-0.35, -1.6, 0.7, 2.1); ctx.strokeStyle = ctV(gl, 0.85); ctx.lineWidth = 0.05; ctx.strokeRect(-0.28, -1.5, 0.56, 1.9);   // two violet banners
        ctx.beginPath(); ctx.moveTo(-0.15, 0.05); ctx.lineTo(0, -0.25); ctx.lineTo(0.15, 0.05); ctx.moveTo(0, -0.25); ctx.lineTo(0, -0.9); ctx.stroke(); ctx.restore(); } }
    const g = ctx.createLinearGradient(0, A.zf + 2, 0, A.zc); g.addColorStop(0, 'rgba(4,3,12,0)'); g.addColorStop(1, 'rgba(4,3,12,0.5)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 2, A.x1 - A.x0, A.zc - A.zf - 2); });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9221); if (bld > 0) dgBricks(A.y0, 0, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.42, 9231, [92, 82, 118], 0.7); });
  line([ip(A.x0, A.y0, A.zf), ip(A.x0, A.y0, A.zc)], 'rgba(6,6,16,0.7)', Math.max(0.6, IS * 0.05));
  dgPZ(A.zf, () => { ctx.fillStyle = '#271f2e'; ctx.fillRect(A.x0, A.y0, A.x1 - A.x0, -A.y0); if (bld > 0.2) for (let j = 0, y = A.y0; y < -0.05; j++, y += 1.0) for (let i = 0, x = A.x0 - (j % 2) * 0.5; x < A.x1; i++, x += 1.0) { const a = Math.max(x, A.x0), c = Math.min(x + 1, A.x1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk([116, 104, 132], 0.84 + 0.2 * hash(i * 31 + j, 9241)); ctx.fillRect(a + 0.04, y + 0.04, c - a - 0.08, Math.min(1, -y) - 0.08); }
    if (prop > 0.01) { const e = eOutBack(prop, 1.3); ctx.save(); ctx.translate(cx, -1.5); ctx.scale(e, e); ctx.strokeStyle = ctV(gl, 0.6 + 0.4 * gl); ctx.lineWidth = 0.07;                 // the circle of runes around the gold
      ctx.beginPath(); ctx.arc(0, 0, 2.05, 0, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 1.75, 0, 2 * PI); ctx.stroke();
      for (let k = 0; k < 16; k++) { const an = k / 16 * 2 * PI + t * 0.25 * gl; ctx.save(); ctx.rotate(an); ctx.beginPath(); ctx.moveTo(1.8, -0.07); ctx.lineTo(1.98, 0); ctx.lineTo(1.8, 0.07); ctx.moveTo(1.88, -0.09); ctx.lineTo(1.88, 0.09); ctx.stroke(); ctx.restore(); } ctx.restore(); } });
  const items = [], add = (k, fn) => items.push({ k, fn }); let top = null;
  if (prop > 0.01 || gold > 0.01) { const e = eOutBack(clamp(prop * 1.2), 1.5), gg = ctE3(gold);
    add(cx - 1.5, () => { top = dgHeap(cx, -1.5, A.zf, 1.55 * (0.45 + 0.55 * gg), 1.35 * gg, 9301, t, gg); });
    add(A.x0 + 1.3 - 2.0, () => dgHeap(A.x0 + 1.3, -2.0, A.zf, 0.85 * (0.4 + 0.6 * gg), 0.6 * gg, 9311, t, gg * 0.7));
    add(A.x1 - 1.3 - 1.0, () => dgHeap(A.x1 - 1.3, -1.0, A.zf, 0.8 * (0.4 + 0.6 * gg), 0.5 * gg, 9321, t, gg * 0.7));
    add(A.x0 + 1.0 - 0.6, () => dgChest(A.x0 + 1.0, -0.6, A.zf, e, 9331, true));
    add(A.x1 - 1.1 - 2.3, () => dgChest(A.x1 - 1.1, -2.3, A.zf, e * 0.9, 9341, true));
    add(cx + 1.6 - 2.5, () => { if (e > 0.3) { const p = ip(cx + 1.6, -2.5, A.zf); dgGemP([p[0], p[1] - IS * 0.2], IS * 0.32 * e, '#d22a4a'); const q = ip(cx - 1.8, -0.4, A.zf); dgGemP([q[0], q[1] - IS * 0.2], IS * 0.3 * e, '#2a8ad2'); } });
    add(A.x1 - 0.6 - 0.5, () => dgBrazier(A.x1 - 0.6, -0.5, t, 9400, A.zf, rn, [clipS], 0.8));
    add(A.x0 + 0.6 - 2.5, () => dgBrazier(A.x0 + 0.6, -2.5, t, 9410, A.zf, rn, [clipS], 0.8)); }
  items.sort((a, c) => a.k - c.k); for (const it of items) it.fn();
  if (top && gold > 0.6) { dgCrown([top[0], top[1] + IS * 0.1], IS * 0.42 * clamp((gold - 0.6) / 0.3)); }
  if (dig < 0.999 || (bld > 0 && bld < 0.999)) for (let i = 0; i < 26; i++) { const u = (t * 0.6 + hash(i, 9501)) % 1, q = ip(A.x0 + (A.x1 - A.x0) * hash(i, 9502), A.y0 * hash(i, 9503), A.zf + 0.6 + 3 * hash(i, 9504) + 1.2 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.05 + 0.08 * u), 0, 7); ctx.fillStyle = `rgba(180,170,180,${0.35 * (1 - u)})`; ctx.fill(); }
  if (gold > 0.01 && gold < 0.999) for (let i = 0; i < 30; i++) { const u = ((gold * 3 + hash(i, 9511)) % 1), q = ip(cx + (hash(i, 9512) - 0.5) * 3.2, -1.5 + (hash(i, 9513) - 0.5) * 2, A.zf + 4.2 - 3.6 * u); ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.13, IS * 0.07, 0, 0, 7); ctx.fillStyle = '#f6c63e'; ctx.fill(); ctx.strokeStyle = 'rgba(110,64,8,0.8)'; ctx.lineWidth = Math.max(0.35, IS * 0.012); ctx.stroke(); }   // coins raining in
  ctx.restore();
  if (dig > 0.05) dgLight(ip(cx, -1.6, A.zf + 1.6), IS * 7.5, [255, 190, 130], 0.5 * Math.max(dig * (1 - rn), 0.35), [clipS]);
  const gc = ip(cx, -1.5, A.zf + 0.4), wl = ip(cx, A.y0, A.zf + 2.65), pl = 0.8 + 0.2 * Math.sin(t * 3);
  if (gold > 0.05) dgLight(gc, IS * 6, [255, 210, 120], 0.45 * gold, [clipS]);
  if (gl > 0.01) { dgLight(gc, IS * (6 + 3 * cu), [170, 90, 255], (0.45 * gl + 0.4 * cu) * pl, [clipS]); dgLight(wl, IS * 5, [180, 110, 255], 0.55 * gl, [clipS]);
    dgEmitC(clipS, () => { glow16(gc, IS * (2.2 + 1.5 * cu), '170,100,255', (0.3 * gl + 0.35 * cu) * pl); glow16(wl, IS * 1.6, '190,130,255', 0.45 * gl);
      if (cu > 0.01) { for (let i = 0; i < 22; i++) { const u = (t * (0.25 + 0.2 * hash(i, 9601)) + hash(i, 9602)) % 1, q = ip(cx + (hash(i, 9603) - 0.5) * 3.0, -1.5 + (hash(i, 9604) - 0.5) * 1.8, A.zf + 0.5 + 3.4 * u);   // violet wisps
          ctx.beginPath(); ctx.arc(q[0] + Math.sin(t * 2 + i) * IS * 0.15, q[1], IS * (0.06 + 0.1 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(200,140,255,${0.8 * cu * Math.sin(u * PI)})`; ctx.fill(); }
        const sp = ip(cx, -1.5, A.zf + 2.6 + 0.15 * Math.sin(t * 2.2)), k = eOutBack(cu, 1.3);                                                                     // the ghost skull over the gold
        ctx.save(); ctx.globalAlpha = 0.75 * cu; ctx.translate(sp[0], sp[1]); ctx.scale(IS * 1.5 * k, IS * 1.5 * k); dgCurseSkull(1, 1); ctx.restore(); glow16([sp[0], sp[1] - IS * 0.2], IS * 1.6, '190,120,255', 0.5 * cu); } }); }
  if (grab > 0.01 && top) { const g2 = clamp(grab), p = [top[0] + IS * 0.4, top[1] - IS * (0.3 + 1.6 * ctE3(g2))], col = g2 < 0.5 ? '#f6c63e' : '#a46cff';           // one coin lifts off the heap and turns violet
    dgEmit(() => { ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(Math.max(0.15, Math.abs(Math.cos(g2 * 3 * PI))), 1); ctx.beginPath(); ctx.arc(0, 0, IS * 0.35, 0, 7); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = 'rgba(40,20,10,0.9)'; ctx.lineWidth = Math.max(0.6, IS * 0.04); ctx.stroke(); ctx.restore(); glow16(p, IS * 1.2, g2 < 0.5 ? '255,220,120' : '190,120,255', 0.6); }); }
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
