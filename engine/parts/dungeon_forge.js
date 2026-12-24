// =================================================================== INFINITE DUNGEON - Day 10 (5 Dec 2026): the ossuary and the forge
// Vote of Day 9: Instagram @blank_j111 (58 likes): a forge room, "the necromancer can raise the dwarfs as the smiths", and he stays hidden.
// TikTok: Thomas, "Just stay hidden".
// The ossuary (DGOS): a room nobody had seen, behind the rock at the left end of coil 4. The missing bones were here: the treasure hunter
//   eaten in the pit on night 3, the ashes of the skeleton burned on night 4 (the urn was empty), and the two dwarves of night 5.
// The forge (DGFG): the left end of coil 3, right next to the armory: a furnace and its chimney, an anvil, bellows, a quench barrel, racks.
// ST keys: osB (0..1 the rock crumbles away and the room appears) osRise (0..1 the two dwarves get up) osFire (0..1 green fire)
//   osGone (0..1 the dwarves have left the ossuary) fgB (0..1 the forge is dug and built: 0..0.35 dig, 0.35..0.7 walls, 0.7..1 the furniture)
//   fgFire (0..1 the furnace) fgDw (0..1 the two smiths are at work) fgHam (hammer phase, one strike per unit; default t * 1.25)
//   fgKey (0..1 the key on the anvil, its red crystal lights up) fgKeyUp (0..1 the key lifts and turns, for the close-up)
//   fgGhost (0..1 a blue plan and a "?" before it is built)
const DGOS = { x0: -22.0, x1: -15.0, y0: -3.0, zf: DGLZ(4) };
const OSDW = [[-19.2, -1.7], [-17.4, -1.2]], OSHUNT = [-21.3, -0.8], OSASH = [-19.9, -0.5]; DGOS.zc = DGOS.zf + 4.4;
const DGFG = { x0: -26.6, x1: -20.6, y0: -2.8, zf: DGLZ(3) }; DGFG.zc = DGFG.zf + 4.8;
function dgArchClip(A, ah) { const m = (A.x0 + A.x1) / 2, w = (A.x1 - A.x0) / 2, top = A.zc - ah, pts = [[A.x0, 0, A.zf], [A.x1, 0, A.zf], [A.x1, 0, top]]; for (let k = 1; k < 12; k++) { const a = k / 12 * PI; pts.push([m + Math.cos(a) * w, 0, top + Math.sin(a) * ah]); } pts.push([A.x0, 0, top]); return pts; }
function dgOssClip() { return dgArchClip(DGOS, 1.0); }
function dgForgeClip() { return dgArchClip(DGFG, 1.0); }
function dgOssIn(P) { const A = DGOS; return P[0] >= A.x0 && P[0] <= A.x1 && P[1] >= A.y0 && P[1] <= 0.05 && P[2] > A.zf - 0.6 && P[2] < A.zc; }
function dgForgeIn(P) { const A = DGFG; return P[0] >= A.x0 && P[0] <= A.x1 && P[1] >= A.y0 && P[1] <= 0.05 && P[2] > A.zf - 0.6 && P[2] < A.zc; }
const fgE3 = u => 1 - Math.pow(1 - clamp(u), 3);
// ---------------------------------------------------------------- bones (sprite units, y down)
function dgBone(x0, y0, x1, y1, w) { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.strokeStyle = DGINK; ctx.lineWidth = (w || 0.05) + 0.035; ctx.lineCap = 'round'; ctx.stroke(); ctx.strokeStyle = '#ddd6c2'; ctx.lineWidth = w || 0.05; ctx.stroke();
  for (const [x, y] of [[x0, y0], [x1, y1]]) { ctx.beginPath(); ctx.arc(x, y, (w || 0.05) * 0.8, 0, 7); ctx.fillStyle = '#ddd6c2'; ctx.fill(); } }
function dgSkullS(x, y, s, eye) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.ellipse(0, -0.12, 0.3, 0.27, 0, 0, 2 * PI); ctx.rect(-0.17, 0.06, 0.34, 0.16); ctx.fillStyle = '#ddd6c2'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.06; ctx.stroke();
  for (const sd of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sd * 0.11, -0.1, 0.08, 0.09, 0, 0, 2 * PI); ctx.fillStyle = eye || '#1c1418'; ctx.fill(); } ctx.restore(); }
function dgBonePile(P, s, seed) { dgIn(P, 1, s, () => { for (let i = 0; i < 9; i++) { const a = hash(i, seed) * PI, x = (hash(i, seed + 1) - 0.5) * 0.9, y = -0.05 - 0.12 * hash(i, seed + 2); dgBone(x - Math.cos(a) * 0.22, y - Math.sin(a) * 0.06, x + Math.cos(a) * 0.22, y + Math.sin(a) * 0.06, 0.05); }
  dgSkullS(0.18, -0.2, 0.6); dgSkullS(-0.25, -0.12, 0.5); }); }
function dgLyingSkel(P, f, s) { dgIn(P, f, s, () => { dgSkullS(-0.62, -0.16, 0.55); dgBone(-0.4, -0.12, 0.1, -0.12, 0.06); for (const x of [-0.32, -0.22, -0.12]) { ctx.beginPath(); ctx.ellipse(x, -0.14, 0.035, 0.11, 0, 0, 2 * PI); ctx.strokeStyle = '#ddd6c2'; ctx.lineWidth = 0.04; ctx.stroke(); }
  dgBone(0.1, -0.12, 0.42, -0.04); dgBone(0.1, -0.14, 0.38, -0.22); dgBone(0.42, -0.04, 0.7, -0.05); dgBone(0.38, -0.22, 0.66, -0.2); dgBone(-0.3, -0.12, -0.18, 0.06); dgBone(-0.22, -0.16, -0.05, -0.34); }); }
// ---------------------------------------------------------------- an undead dwarf: the dwarf of night 5, grey skin, a pale beard, green eyes; lie (1 = on his back)
function dgDwarfU(P, o) {
  o = o || {}; const lie = clamp(o.lie || 0), a = clamp(o.a ?? 1); if (a <= 0.01) return null; let eyeP = null;
  const p = dgIn(P, o.f || 1, o.k || 1, () => {
    ctx.globalAlpha = a; if (lie > 0) { ctx.translate(0.1 * lie, -0.05 * lie); ctx.rotate(-PI / 2 * lie); }
    const sw = clamp(o.sw || 0), an = sw < 0.5 ? lerp(-0.6, -2.7, eOut3(sw / 0.5)) : lerp(-2.7, -4.6, Math.pow((sw - 0.5) / 0.5, 2)), hx = 0.12 + 0.12 * Math.cos(an + 2.4), hy = -0.62 + 0.1 * Math.sin(an + 2.4), skin = '#a7b4a0', tunic = '#3e4a44';
    for (const [x, s] of [[-0.12, -1], [0.12, 1]]) { dgLimb(x, -0.34, x, -0.08, 0.14, '#3a3430'); ctx.beginPath(); ctx.ellipse(x + 0.05, -0.05, 0.14, 0.07, 0, 0, 2 * PI); dgBlobF('#2a2420'); }
    ctx.beginPath(); ctx.moveTo(-0.3, -0.32); ctx.quadraticCurveTo(-0.4, -0.65, -0.3, -0.86); ctx.lineTo(0.32, -0.86); ctx.quadraticCurveTo(0.42, -0.65, 0.32, -0.32); ctx.closePath(); dgBlobF(tunic, 0.03);
    ctx.beginPath(); ctx.rect(-0.33, -0.42, 0.66, 0.08); ctx.fillStyle = '#2a2420'; ctx.fill(); ctx.beginPath(); ctx.roundRect(-0.36, -0.86, 0.72, 0.36, 0.06); ctx.fillStyle = 'rgba(70,40,30,0.55)'; ctx.fill();   // a leather apron
    if (o.ham !== 0) dgHammerL(hx, hy, an + PI / 2 + PI, 0.9);
    dgLimb(-0.24, -0.78, hx - 0.02, hy, 0.11, tunic); dgLimb(0.26, -0.78, hx + 0.03, hy + 0.02, 0.11, tunic); ctx.beginPath(); ctx.arc(hx, hy, 0.07, 0, 7); dgBlobF(skin);
    ctx.beginPath(); ctx.ellipse(0.04, -1.0, 0.2, 0.19, 0, 0, 2 * PI); dgBlobF(skin, 0.024);
    ctx.beginPath(); ctx.moveTo(-0.17, -0.98); ctx.quadraticCurveTo(-0.24, -0.6, 0.0, -0.44); ctx.quadraticCurveTo(0.28, -0.56, 0.25, -0.98); ctx.quadraticCurveTo(0.05, -0.9, -0.17, -0.98); ctx.closePath(); dgBlobF('#c9c4bc', 0.026);
    ctx.strokeStyle = '#8e887e'; ctx.lineWidth = 0.02; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-0.08 + 0.08 * i, -0.86); ctx.quadraticCurveTo(-0.06 + 0.07 * i, -0.66, -0.02 + 0.05 * i, -0.52); ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(0.17, -0.99, 0.05, 0.045, 0, 0, 2 * PI); dgBlobF('#8e9c88', 0.02);
    const eo = clamp(o.eyes ?? 1); ctx.beginPath(); ctx.arc(0.08, -1.04, 0.035 + 0.02 * eo, 0, 7); ctx.fillStyle = eo > 0.05 ? `rgba(${lerp(30, 120, eo) | 0},${lerp(30, 255, eo) | 0},${lerp(30, 140, eo) | 0},1)` : '#1a1210'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(-0.2, -1.02); ctx.bezierCurveTo(-0.22, -1.28, 0.3, -1.3, 0.28, -1.02); ctx.closePath(); dgBlobF('#6e7686', 0.026); ctx.beginPath(); ctx.rect(-0.22, -1.06, 0.52, 0.05); dgBlobF('#565e6c', 0.02);
    const m = ctx.getTransform(); eyeP = [m.a * 0.08 + m.c * -1.04 + m.e, m.b * 0.08 + m.d * -1.04 + m.f];
  });
  return eyeP ? [eyeP[0] / dpr, eyeP[1] / dpr] : p;
}
// ---------------------------------------------------------------- the key: an old iron key, a red crystal set in its bow (sprite units, size s metres)
function dgKeyS(cx, cy, s, glow, rot) {
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot || 0); ctx.scale(s, s); ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.arc(0, -0.32, 0.2, 0, 2 * PI); ctx.moveTo(0.1, -0.32); ctx.arc(0, -0.32, 0.1, 0, 2 * PI, true); ctx.fillStyle = '#b08a48'; ctx.fill('evenodd'); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035; ctx.stroke();
  ctx.beginPath(); ctx.roundRect(-0.035, -0.13, 0.07, 0.56, 0.02); ctx.fillStyle = '#b08a48'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(0.035, 0.24); ctx.lineTo(0.16, 0.24); ctx.lineTo(0.16, 0.31); ctx.lineTo(0.1, 0.31); ctx.lineTo(0.1, 0.37); ctx.lineTo(0.16, 0.37); ctx.lineTo(0.16, 0.43); ctx.lineTo(0.035, 0.43); ctx.closePath(); ctx.fillStyle = '#b08a48'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(0, -0.43); ctx.lineTo(0.075, -0.32); ctx.lineTo(0, -0.21); ctx.lineTo(-0.075, -0.32); ctx.closePath(); ctx.fillStyle = `rgb(${lerp(120, 255, glow) | 0},${lerp(20, 60, glow) | 0},${lerp(30, 80, glow) | 0})`; ctx.fill(); ctx.lineWidth = 0.025; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-0.02, -0.38); ctx.lineTo(0.02, -0.34); ctx.strokeStyle = 'rgba(255,230,230,0.9)'; ctx.lineWidth = 0.02; ctx.stroke(); ctx.restore();
}
// ---------------------------------------------------------------- the ossuary
function dgOssRoom(t) {
  const b = clamp(sv('osB', 0)); if (b <= 0.001) return;
  const A = DGOS, cx = (A.x0 + A.x1) / 2, clipW = dgOssClip(), clipS = dgScreen(clipW), rise = clamp(sv('osRise', 0)), fire = clamp(sv('osFire', 0)), gone = clamp(sv('osGone', 0));
  ctx.save(); ipath(clipS); ctx.clip();
  if (b < 0.999) { const c = ip(cx, A.y0 * 0.6, A.zf + 1.4), R = IS * 8 * fgE3(b) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0a080e'; ctx.fillRect(0, 0, vw, vh);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zf, A.zc, 9701); dgBricks(A.x0, A.x1, A.zf, A.zc, 0.9, 0.5, 9711, [80, 74, 82], 0.7);
    for (let r = 0; r < 2; r++) for (let i = 0; i < Math.floor((A.x1 - A.x0 - 0.4) / 1.2); i++) { const x = A.x0 + 0.9 + i * 1.2, z = A.zf + 1.3 + r * 1.25;                                // niches full of skulls
      ctx.fillStyle = '#120e14'; ctx.beginPath(); ctx.roundRect(x - 0.45, z - 0.38, 0.9, 0.82, [0.35, 0.35, 0.04, 0.04]); ctx.fill();
      ctx.save(); ctx.translate(x, z + 0.02); ctx.scale(1, -1); dgSkullS(-0.18, 0.12, 0.42); dgSkullS(0.2, 0.14, 0.4); dgSkullS(0.0, 0.0, 0.46); ctx.restore(); }
    ctx.strokeStyle = 'rgba(220,220,230,0.18)'; ctx.lineWidth = 0.02; for (const [x, z] of [[A.x0 + 0.1, A.zc - 1.2], [A.x1 - 0.1, A.zc - 1.3]]) for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(x, z); ctx.lineTo(x + (x < cx ? 1 : -1) * (0.2 + k * 0.15), z + 0.5 - k * 0.1); ctx.stroke(); }   // cobwebs
    const g = ctx.createLinearGradient(0, A.zf + 1.5, 0, A.zc); g.addColorStop(0, 'rgba(4,3,8,0)'); g.addColorStop(1, 'rgba(4,3,8,0.6)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 1.5, A.x1 - A.x0, A.zc - A.zf - 1.5); });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9721); dgBricks(A.y0, 0, A.zf, A.zc, 0.9, 0.5, 9731, [74, 68, 78], 0.6); });
  dgPZ(A.zf, () => { ctx.fillStyle = '#1e1a20'; ctx.fillRect(A.x0, A.y0, A.x1 - A.x0, -A.y0); for (let i = 0; i < 40; i++) { ctx.beginPath(); ctx.ellipse(lerp(A.x0, A.x1, hash(i, 9741)), lerp(A.y0, 0, hash(i, 9742)), 0.25, 0.15, 0, 0, 7); ctx.fillStyle = 'rgba(60,54,62,0.5)'; ctx.fill(); } });
  const items = [], add = (k, fn) => items.push({ k, fn });
  add(A.x0 + 1.0 - 2.4, () => dgBonePile([A.x0 + 1.0, -2.4, A.zf], 1.1, 9751));
  add(OSHUNT[0] + OSHUNT[1], () => dgLyingSkel([OSHUNT[0], OSHUNT[1], A.zf], 1, 1.1));                                                          // the treasure hunter (night 3)
  add(OSASH[0] + OSASH[1], () => { icyl(OSASH[0], OSASH[1], A.zf, 0.34, 0.5, [150, 144, 156]); const p = ip(OSASH[0], OSASH[1], A.zf + 0.5);      // the ashes (night 4), in a stone bowl
    ctx.beginPath(); ctx.ellipse(p[0], p[1] - IS * 0.06, IS * 0.36, IS * 0.16, 0, PI, 0); ctx.fillStyle = '#8a8690'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.4, IS * 0.02); ctx.stroke(); });
  for (const [i, x, y] of [[0, OSDW[0][0], OSDW[0][1]], [1, OSDW[1][0], OSDW[1][1]]]) {                                                               // the two dwarves (night 5), on stone slabs
    add(x + y - 0.3, () => { ibox(x - 0.9, y - 0.45, A.zf, x + 0.5, y + 0.45, A.zf + 0.35, [96, 92, 100], { lw: Math.max(0.3, IS * 0.02) }); });
    if (gone < 0.999) add(x + y, () => { const k = clamp((rise - i * 0.15) / 0.85), lie = 1 - eOutBack(k, 1.4), e = dgDwarfU([x - 0.15 + 0.15 * (1 - lie), y, A.zf + 0.35 * lie], { f: i ? -1 : 1, lie, sw: clamp(sv('osSw', 0)) * 0.5, eyes: k, a: 1 - gone, k: 1.05 });
      if (k > 0.05 && e) dgEmitC(clipS, () => glow16(e, IS * 0.5, '120,255,140', 0.8 * k * (1 - gone))); }); }
  items.sort((a, c) => a.k - c.k); for (const it of items) it.fn();
  if (typeof dgActors === 'function') { const ac = dgActors('oss', t); ac.sort((a, c) => a.k - c.k); for (const a of ac) a.fn(); }
  if (b < 0.999) for (let i = 0; i < 30; i++) { const u = (b * 2.2 + hash(i, 9771)) % 1, q = ip(lerp(A.x0, A.x1, hash(i, 9772)), A.y0 * hash(i, 9773) * 0.3, A.zf + A.zc - A.zf - 3.6 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.06 + 0.06 * hash(i, 9774)), 0, 7); ctx.fillStyle = `rgba(150,140,150,${0.6 * (1 - u)})`; ctx.fill(); }
  ctx.restore();
  const cl = ip(cx, -1.4, A.zf + 1.2); dgLight(cl, IS * 7, [150, 210, 170], 0.55 + 0.5 * fire, [clipS]); dgLight(ip(A.x0 + 0.8, -0.5, A.zf + 1.4), IS * 4, [255, 190, 120], 0.5, [clipS]); dgLight(ip(OSASH[0], OSASH[1], A.zf + 0.9), IS * 3.2, [255, 200, 150], 0.7, [clipS]); dgLight(ip(OSHUNT[0], OSHUNT[1], A.zf + 0.5), IS * 3.2, [255, 200, 150], 0.6, [clipS]); dgLight(ip(A.x1 - 0.5, -0.4, A.zf + 1.0), IS * 3.5, [255, 180, 110], 0.35, [clipS]);
  if (fire > 0.01) dgEmitC(clipS, () => { for (const [x, y] of OSDW) { const g = ip(x, y, A.zf + 0.3); glow16([g[0], g[1] - IS * 0.4], IS * (1.6 + 0.8 * fire), '90,255,120', 0.55 * fire);
    for (let i = 0; i < 14; i++) { const u = (t * (0.6 + 0.4 * hash(i, 9781)) + hash(i, 9782)) % 1, q = [g[0] + (hash(i, 9783) - 0.5) * IS * 1.6, g[1] - IS * 2.0 * u]; ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.09 * (1 - u) + 0.5, IS * 0.2 * (1 - u) + 0.5, 0, 0, 7); ctx.fillStyle = `rgba(110,255,130,${0.85 * fire * (1 - u)})`; ctx.fill(); } } });
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
// ---------------------------------------------------------------- the forge
function dgForgeGhost(t) {
  const a = clamp(sv('fgGhost', 0)); if (a <= 0.01 || typeof dgBlueprint !== 'function') return; const A = DGFG, cx = (A.x0 + A.x1) / 2;
  dgBlueprint(dgForgeClip(), e => { const c = ip(cx, -1.3, A.zf); ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 1.2 * e, IS * 0.6 * e, 0, 0, 2 * PI); ctx.stroke(); }, a, t);
  const c = ip(cx, -1.4, A.zf + 2.2), px = Math.max(16, IS * 2.0);
  dgEmit(() => { ctx.save(); ctx.globalAlpha = clamp(a * 1.5 - 0.5); ctx.font = `400 ${px}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = 'rgba(150,230,255,0.95)'; ctx.fillText('?', c[0], c[1] + Math.sin(t * 4) * IS * 0.08); ctx.restore(); });
}
function dgForgeRoom(t) {
  const b = clamp(sv('fgB', 0)); if (b <= 0.001) { dgForgeGhost(t); return; }
  const A = DGFG, cx = (A.x0 + A.x1) / 2, clipW = dgForgeClip(), clipS = dgScreen(clipW), dig = clamp(b / 0.35), bld = clamp((b - 0.35) / 0.35), prop = clamp((b - 0.7) / 0.3),
    fire = clamp(sv('fgFire', prop)), dw = clamp(sv('fgDw', 0)), key = clamp(sv('fgKey', 0)), keyUp = clamp(sv('fgKeyUp', 0)), ham = sv('fgHam', t * 1.25), fl = 0.85 + 0.15 * Math.sin(t * 11) * Math.sin(t * 7.3);
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(cx, A.y0 * 0.6, A.zf + 1.6), R = IS * 8 * fgE3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#100a0a'; ctx.fillRect(0, 0, vw, vh); const bw = fgE3(bld);
  const FX = A.x0 + 0.4, FW = 2.4;                                                                     // the furnace: x FX .. FX + FW against the back wall
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zf, A.zc, 9801); if (bld > 0) dgBricks(A.x0, A.x1, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.4, 9811, [118, 78, 62], 0.82);
    if (prop > 0.01) { const e = eOutBack(prop, 1.3);                                                  // racks on the back wall: tongs, hammers, a row of blades for the armory
      for (let i = 0; i < 4; i++) { const x = A.x1 - 0.6 - i * 0.55; ctx.save(); ctx.translate(x, A.zf + 2.2); ctx.scale(e, -e); ctx.fillStyle = '#9aa4b2'; ctx.beginPath(); ctx.moveTo(-0.05, 0.9); ctx.lineTo(0.05, 0.9); ctx.lineTo(0.05, -0.4); ctx.lineTo(0, -0.55); ctx.lineTo(-0.05, -0.4); ctx.closePath(); ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.03; ctx.stroke(); ctx.fillStyle = '#5a4030'; ctx.fillRect(-0.12, 0.85, 0.24, 0.07); ctx.fillRect(-0.035, 0.92, 0.07, 0.3); ctx.restore(); }
      ctx.fillStyle = '#5a4030'; ctx.fillRect(A.x1 - 2.6, A.zf + 3.3, 2.3, 0.1); for (let i = 0; i < 3; i++) { ctx.save(); ctx.translate(A.x1 - 2.2 + i * 0.75, A.zf + 3.25); ctx.scale(e, -e); dgHammerL(0, 0, 0, 0.55); ctx.restore(); } }
    const g = ctx.createLinearGradient(0, A.zf + 2, 0, A.zc); g.addColorStop(0, 'rgba(6,3,2,0)'); g.addColorStop(1, 'rgba(6,3,2,0.5)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 2, A.x1 - A.x0, A.zc - A.zf - 2); });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9821); if (bld > 0) dgBricks(A.y0, 0, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.4, 9831, [106, 70, 58], 0.66); });
  dgPZ(A.zf, () => { ctx.fillStyle = '#2a1c18'; ctx.fillRect(A.x0, A.y0, A.x1 - A.x0, -A.y0); if (bld > 0.2) for (let j = 0, y = A.y0; y < -0.05; j++, y += 0.9) for (let i = 0, x = A.x0 - (j % 2) * 0.45; x < A.x1; i++, x += 0.9) { const a = Math.max(x, A.x0), c = Math.min(x + 0.9, A.x1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk([110, 84, 72], 0.8 + 0.2 * hash(i * 31 + j, 9841)); ctx.fillRect(a + 0.04, y + 0.04, c - a - 0.08, 0.82); } });
  const items = [], add = (k, fn) => items.push({ k, fn }); let anvTop = null, mouth = null;
  if (prop > 0.01) { const e = eOutBack(prop, 1.3);
    add(FX + A.y0 - 0.5, () => { const z1 = A.zf + 2.3 * e; ibox(FX, A.y0, A.zf, FX + FW, A.y0 + 1.5, z1, [120, 88, 74], { lw: Math.max(0.4, IS * 0.03) });          // the furnace and its chimney
      ibox(FX + 0.6, A.y0, z1, FX + FW - 0.6, A.y0 + 0.9, A.zc + 0.5, [104, 76, 64], { lw: Math.max(0.4, IS * 0.03) });
      const m0 = ip(FX + 0.5, A.y0 + 1.51, A.zf + 0.3), m1 = ip(FX + FW - 0.5, A.y0 + 1.51, A.zf + 0.3), mt = ip(FX + FW / 2, A.y0 + 1.51, A.zf + 1.5 * e); mouth = mt;
      ctx.beginPath(); ctx.moveTo(m0[0], m0[1]); ctx.lineTo(m1[0], m1[1]); ctx.quadraticCurveTo(m1[0], mt[1] - IS * 0.2, mt[0], mt[1]); ctx.quadraticCurveTo(m0[0], mt[1] - IS * 0.2, m0[0], m0[1]); ctx.closePath();
      const g = ctx.createLinearGradient(0, m0[1], 0, mt[1]); g.addColorStop(0, `rgba(255,${(150 + 80 * fl) | 0},60,${0.4 + 0.6 * fire})`); g.addColorStop(1, `rgba(200,40,10,${0.3 + 0.6 * fire})`); ctx.fillStyle = fire > 0.02 ? g : '#1a1210'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.5, IS * 0.04); ctx.stroke(); });
    add(FX + FW + 0.5 - 1.6, () => { ibox(FX + FW + 0.1, -2.2, A.zf + 0.3, FX + FW + 0.9, -1.3, A.zf + 0.7, [120, 80, 50], { lw: 0.4 }); });   // the bellows
    add(cx + 0.4 - 1.3, () => { const x = cx + 0.4, y = -1.3, z = A.zf; ibox(x - 0.25, y - 0.2, z, x + 0.25, y + 0.2, z + 0.55, [70, 66, 72], { lw: Math.max(0.3, IS * 0.025) });      // the anvil
      ibox(x - 0.55, y - 0.28, z + 0.55, x + 0.45, y + 0.28, z + 0.85, [92, 96, 106], { lw: Math.max(0.3, IS * 0.025) }); const h0 = ip(x - 0.55, y, z + 0.8), h1 = ip(x - 0.95, y, z + 0.72);
      ctx.beginPath(); ctx.moveTo(h0[0], h0[1] - IS * 0.12); ctx.lineTo(h1[0], h1[1]); ctx.lineTo(h0[0], h0[1] + IS * 0.08); ctx.closePath(); ctx.fillStyle = '#6a7080'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.3, IS * 0.02); ctx.stroke(); anvTop = ip(x, y, z + 0.86); });
    add(A.x1 - 0.7 - 0.6, () => { icyl(A.x1 - 0.7, -0.6, A.zf, 0.38, 0.75, [110, 76, 46]); const p = ip(A.x1 - 0.7, -0.6, A.zf + 0.75); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.38 * IRS * C30 * 1.15, IS * 0.38 * IRS * C30 * 1.15 * 0.577, 0, 0, 7); ctx.fillStyle = '#2a4a5a'; ctx.fill(); });   // the quench barrel
    add(A.x0 + 0.5 - 0.4, () => dgBrazier(A.x0 + 0.5, -0.4, t, 9851, A.zf, prop, [clipS], 0.7)); }
  if (dw > 0.01) { const a = clamp(dw * 1.5);                                                         // the two smiths: one strikes the anvil, one feeds the fire
    const ph = ham % 1, sw = ph < 0.55 ? ph / 0.55 * 0.5 : 0.5 + (ph - 0.55) / 0.45 * 0.5;
    add(cx - 0.6 - 1.0, () => { const e = dgDwarfU([cx - 0.5, -1.0, A.zf], { f: 1, sw, a, k: 1.05 }); if (e) dgEmitC(clipS, () => glow16(e, IS * 0.45, '120,255,140', 0.8 * a)); });
    add(FX + FW / 2 + 0.2 - 0.9, () => { const e = dgDwarfU([FX + FW / 2 + 0.3, A.y0 + 2.0, A.zf], { f: -1, sw: 0.08 + 0.05 * Math.sin(t * 2), a, k: 1.0, ham: 1 }); if (e) dgEmitC(clipS, () => glow16(e, IS * 0.45, '120,255,140', 0.8 * a)); }); }
  if (typeof dgActors === 'function') for (const a of dgActors('forge', t)) items.push(a);
  items.sort((a, c) => a.k - c.k); for (const it of items) it.fn();
  if (key > 0.01 && anvTop) { const lift = fgE3(keyUp), p = [anvTop[0] + IS * 0.05, anvTop[1] - IS * (0.12 + 1.3 * lift)], rot = keyUp * PI * 2 * 0.15 + 0.9 * (1 - lift);   // the key on the anvil
    dgEmit(() => { glow16([p[0], p[1] - IS * 0.25], IS * (0.8 + 0.6 * key), '255,40,60', 0.75 * key * (0.8 + 0.2 * Math.sin(t * 5))); dgKeyS(p[0], p[1], IS * (0.55 + 0.25 * lift), key, rot); }); }
  if (dw > 0.01 && anvTop) { const ph = ham % 1, hit = ph >= 0.97 || ph < 0.18 ? (ph >= 0.97 ? 0 : 1 - ph / 0.18) : 0;               // sparks at every strike
    if (hit > 0.01) dgEmit(() => { glow16(anvTop, IS * 1.6 * hit, '255,200,120', 0.7 * hit); for (let i = 0; i < 18; i++) { const an = -PI * hash(i, 9861 + Math.floor(ham)), r = IS * (0.3 + 1.4 * (1 - hit)) * (0.5 + hash(i, 9862)); ctx.beginPath(); ctx.arc(anvTop[0] + Math.cos(an) * r, anvTop[1] + Math.sin(an) * r * 0.8 + IS * 0.4 * (1 - hit) * (1 - hit), Math.max(0.6, IS * 0.05), 0, 7); ctx.fillStyle = `rgba(255,${(190 + 60 * hash(i, 9863)) | 0},90,${hit})`; ctx.fill(); } }); }
  if (dig < 0.999 || (bld > 0 && bld < 0.999)) for (let i = 0; i < 26; i++) { const u = (t * 0.6 + hash(i, 9871)) % 1, q = ip(A.x0 + (A.x1 - A.x0) * hash(i, 9872), A.y0 * hash(i, 9873), A.zf + 0.6 + 3 * hash(i, 9874) + 1.2 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.05 + 0.08 * u), 0, 7); ctx.fillStyle = `rgba(180,170,170,${0.35 * (1 - u)})`; ctx.fill(); }
  ctx.restore();
  if (dig > 0.05) dgLight(ip(cx, -1.4, A.zf + 1.6), IS * 7, [255, 190, 130], 0.45 * dig, [clipS]);
  if (fire > 0.01 && mouth) { dgLight([mouth[0], mouth[1] + IS * 0.4], IS * 9, [255, 140, 60], 0.95 * fire * fl, [clipS]); dgEmitC(clipS, () => glow16([mouth[0], mouth[1] + IS * 0.4], IS * 2.2, '255,150,60', 0.55 * fire * fl)); }
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
