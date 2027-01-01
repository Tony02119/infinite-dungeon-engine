// =================================================================== INFINITE DUNGEON · the cast (22 Nov 2026)
// Zero the goblin (our chief), the three heroes (knight, archer, mage), the skeletons. Chibi figures drawn in metres at a point of the
// diorama (feet = world point), flipped to face left or right, with inked outlines like the man of Day 23.
// ST keys · Zero: zx zy zz (position; hidden when zx is not set) zf (facing, 1 = right) zrun (0..1) zears (-1 down .. 1 up) zlook zlooky
//   zblink (0..1 eyes closed) zmouth (0 calm, 1 "o", 2 grin, 3 gasp) zfear (0..1 hands up, shaking) zglow (eyes) zpop (scale) zhat (0..1
//   the knight's helmet) zcoin (0..1 holds a coin) zsit (0..1 curled up asleep) zbang (0..1 "!" over his head)
// Heroes: hu (metres walked by the knight along the path: clearing, gate, stairs, ledge; hidden when not set) hrun (0..1) hvis (0..1)
//   hfight (0..1: on the ledge, weapons out) hatk (attack phase) hfear (0..1) hglint (0..1 a gleam along the sword)
// Skeletons: sk (0..1 they rise, one after the other) skAdv (0..1 they charge)
// Loot: dgGold (0..1) dgShield (0..1) dgGlint (0..1 gleam on the shield) dgOut (0..3 torches gone out on the floor)
function dgIn(P, f, k, fn) { const p = ip(P[0], P[1], P[2]); ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(IS * k * (f || 1), IS * k); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; fn(); ctx.restore(); return p; }
function dgShadow(P, r, a) { const p = ip(P[0], P[1], P[2]), rx = r * IRS * IS; ctx.beginPath(); ctx.ellipse(p[0], p[1], rx, rx * 0.5, 0, 0, 2 * PI); ctx.fillStyle = `rgba(0,0,0,${a ?? 0.36})`; ctx.fill(); }
function dgEmitC(clip, fn) { dgEmit(() => { ctx.save(); if (clip && clip.length) { ctx.beginPath(); for (const poly of (Array.isArray(clip[0][0]) ? clip : [clip])) { poly.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); } ctx.clip(); } fn(); ctx.restore(); }); }      // clip: one polygon or a list of polygons (screen points)
const DGINK = 'rgba(10,12,16,0.9)';
function dgLimb(x0, y0, x1, y1, w, col) { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.strokeStyle = DGINK; ctx.lineWidth = w + 0.05; ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); }
function dgBlobF(fill, lw) { ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw ?? 0.028; ctx.stroke(); }
// ---------------------------------------------------------------- Zero
function dgZeroEyes(o, lit) {                                                                // his eyes, in his own frame (also drawn after the light map: they glow)
  const blink = clamp(o.blink || 0), lx = (o.look || 0) * 0.035, ly = (o.looky || 0) * 0.03, fear = clamp(o.fear || 0), ry = 0.118 * (1 + 0.18 * fear) * Math.max(0.06, 1 - blink);
  for (const ex of [-0.1, 0.2]) { ctx.beginPath(); ctx.ellipse(ex, -0.885, 0.1 * (1 + 0.1 * fear), ry, 0, 0, 2 * PI); const g = ctx.createRadialGradient(ex, -0.885, 0.01, ex, -0.885, 0.12); const ev = clamp(o.eyeV || 0) > 0.5; g.addColorStop(0, ev ? '#f4e2ff' : '#fff6a8'); g.addColorStop(0.6, ev ? '#b98cff' : '#ffd838'); g.addColorStop(1, ev ? '#7a48e0' : '#f0a020'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = lit ? 'rgba(60,36,6,0.9)' : DGINK; ctx.lineWidth = 0.024; ctx.stroke();
    if (blink < 0.75) { ctx.beginPath(); ctx.ellipse(ex + lx + 0.012, -0.885 + ly, 0.024 + 0.02 * fear * 0 + (o.wide ? 0.012 : 0), 0.078 * (1 - blink) * (1 - 0.35 * fear), 0, 0, 2 * PI); ctx.fillStyle = '#1a1206'; ctx.fill(); ctx.beginPath(); ctx.arc(ex + lx - 0.028, -0.925 + ly, 0.022, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.95)'; ctx.fill(); } }
}
function dgZero(P, o) {
  o = o || {}; if ((o.orc ?? sv('zorc', 0)) > 0.5) return dgOrc24(P, { t: o.t, f: o.f, k: sv('zok', 1), pop: o.pop, run: o.run, ph: o.ph, clip: o.clip, glow: o.glow, roar: sv('zroar', 0), grab: sv('zgrab', 0), punch: sv('zpunch', 0), raise: sv('zraise', 0), staff: sv('zostf', 1) });      // Day 24: the ORC KING
  const f = o.f || 1, t = o.t || 0, run = clamp(o.run || 0), ph = o.ph ?? t * 15, ears = clamp(o.ears ?? 0, -1, 1), mouth = o.mouth || 0, fear = clamp(o.fear || 0), k = (o.k || 1) * (o.pop ?? 1), sit = clamp(o.sit || 0), hat = clamp(o.hat || 0), coin = clamp(o.coin || 0), pick = clamp(o.pick || 0), sham = clamp(o.sham || 0), staff = clamp(o.staff || 0), cast = clamp(o.cast || 0);
  if (k <= 0.01) return; dgShadow(P, 0.36 * k, 0.4);
  const SHC = ['#5b3ba0', '#3c2670', '#7a58c8'];                                            // Day 8: the goblin shaman (robe, hood, bone staff, violet eyes)
  const hop = Math.abs(Math.sin(ph)) * 0.09 * run, shake = fear * 0.012 * Math.sin(t * 60), sw = Math.sin(ph) * 0.19 * run, breathe = 0.008 * Math.sin(t * 2.4), skin = '#82bc52', skinD = '#5c9440', skinL = '#a2d86a';
  const body = () => {
    ctx.translate(shake, -hop - 0.0); ctx.rotate(0.16 * run - 0.5 * sit); ctx.translate(0, 0.16 * sit);
    // legs
    for (const [x, s] of [[-0.085, -1], [0.085, 1]]) { const fx = x + s * sw, lift = Math.max(0, s * Math.cos(ph)) * 0.07 * run; dgLimb(x, -0.27, fx, -0.05 - lift, 0.11, skinD); ctx.beginPath(); ctx.ellipse(fx + 0.045, -0.035 - lift, 0.115, 0.055, 0, 0, 2 * PI); dgBlobF(skinD); }
    // scarf tail, flowing behind
    const wv = 0.05 * Math.sin(t * 6.3) + 0.03 * Math.sin(t * 11), tx = -0.52 - 0.34 * run, ty = -0.5 + wv - 0.12 * run;
    ctx.beginPath(); ctx.moveTo(-0.1, -0.63); ctx.quadraticCurveTo(-0.3, -0.7 + wv, tx, ty - 0.06); ctx.lineTo(tx - 0.06, ty + 0.08); ctx.lineTo(tx + 0.07, ty + 0.05); ctx.quadraticCurveTo(-0.28, -0.52 + wv, -0.1, -0.52); ctx.closePath(); dgBlobF('#c8322e');
    // far arm
    const hug = clamp(o.hug || 0), aw = -sw * 0.9, hx0 = lerp(-0.25 + aw * 0.6 + 0.03 * fear, 0.22, hug), hy0 = lerp(lerp(-0.31, -0.74, fear), -0.66, hug);
    dgLimb(-0.15, -0.53, hx0, hy0, 0.075, skinD); ctx.beginPath(); ctx.arc(hx0, hy0, 0.055, 0, 7); dgBlobF(skinD);
    // tunic
    ctx.beginPath(); ctx.moveTo(-0.19, -0.6); ctx.quadraticCurveTo(-0.28, -0.42 - breathe, -0.24, -0.2); ctx.lineTo(-0.16, -0.13); ctx.lineTo(-0.08, -0.2); ctx.lineTo(0, -0.13); ctx.lineTo(0.08, -0.2); ctx.lineTo(0.16, -0.13); ctx.lineTo(0.24, -0.2); ctx.quadraticCurveTo(0.29, -0.42 - breathe, 0.19, -0.6); ctx.closePath(); dgBlobF('#8a623c');
    ctx.beginPath(); ctx.moveTo(-0.25, -0.31); ctx.quadraticCurveTo(0, -0.27, 0.26, -0.31); ctx.strokeStyle = '#34261a'; ctx.lineWidth = 0.05; ctx.stroke(); ctx.beginPath(); ctx.arc(0.04, -0.3, 0.034, 0, 7); dgBlobF('#e8e0c8', 0.016);
    ctx.fillStyle = 'rgba(255,255,255,0.08)'; ctx.beginPath(); ctx.ellipse(0.07, -0.44, 0.1, 0.1, 0, 0, 2 * PI); ctx.fill();
    // scarf around the neck and the iron ring he wears: a zero
    ctx.beginPath(); ctx.ellipse(0.0, -0.6, 0.215, 0.075, 0, 0, 2 * PI); dgBlobF('#dc3e36');
    ctx.beginPath(); ctx.arc(0.05, -0.475, 0.052, 0, 7); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.05; ctx.stroke(); ctx.strokeStyle = '#d4d8e0'; ctx.lineWidth = 0.026; ctx.stroke();
    if (sham > 0.01) { ctx.save(); ctx.globalAlpha *= sham;
      ctx.beginPath(); ctx.moveTo(-0.2, -0.64); ctx.quadraticCurveTo(-0.34, -0.36, -0.4, -0.02); ctx.quadraticCurveTo(0.02, 0.03, 0.42, -0.02); ctx.quadraticCurveTo(0.35, -0.36, 0.22, -0.64); ctx.closePath(); dgBlobF(SHC[0]);
      ctx.beginPath(); ctx.moveTo(-0.39, -0.06); ctx.quadraticCurveTo(0.02, -0.01, 0.41, -0.06); ctx.lineTo(0.42, -0.02); ctx.quadraticCurveTo(0.02, 0.03, -0.4, -0.02); ctx.closePath(); ctx.fillStyle = '#e0b84a'; ctx.fill();
      ctx.beginPath(); ctx.moveTo(0.02, -0.6); ctx.lineTo(0.03, -0.05); ctx.strokeStyle = SHC[1]; ctx.lineWidth = 0.03; ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-0.27, -0.3); ctx.quadraticCurveTo(0.02, -0.26, 0.3, -0.3); ctx.strokeStyle = '#2a1c14'; ctx.lineWidth = 0.05; ctx.stroke();
      for (const [rx, ry] of [[-0.18, -0.16], [0.2, -0.17], [-0.05, -0.42]]) { ctx.beginPath(); ctx.arc(rx, ry, 0.035, 0, 7); ctx.strokeStyle = 'rgba(190,150,255,0.9)'; ctx.lineWidth = 0.014; ctx.stroke(); }
      for (let i = 0; i < 7; i++) { const a = PI * (0.15 + 0.7 * i / 6), bx = 0.02 + Math.cos(a) * 0.2, by = -0.6 + Math.sin(a) * 0.09; ctx.beginPath(); ctx.ellipse(bx, by, 0.022, 0.034, 0, 0, 2 * PI); dgBlobF('#f2ead4', 0.01); }
      ctx.beginPath(); ctx.moveTo(-0.36, -0.7); ctx.bezierCurveTo(-0.6, -0.95, -0.55, -1.3, -0.2, -1.32); ctx.bezierCurveTo(0.2, -1.36, 0.5, -1.12, 0.42, -0.72); ctx.quadraticCurveTo(0.02, -0.56, -0.36, -0.7); ctx.closePath(); dgBlobF(SHC[1]);
      ctx.restore(); }
    // head: ears first (their roots hide behind the skull)
    ctx.save(); ctx.translate(0.02, 0); ctx.rotate((o.tilt || 0) + 0.06 * Math.sin(t * 1.7) * (1 - run));
    const eW = 0.2 * Math.sin(t * 9) * (o.wig || 0), ty2 = -0.96 - 0.25 * ears + 0.03 * Math.sin(t * 3.1), tipX = 0.8 - 0.1 * Math.abs(ears) + 0.1 * run;
    for (const s of [-1, 1]) { const tY = ty2 + 0.1 * run * (s < 0 ? 1 : 0.6) + eW * 0.1 * s; ctx.beginPath(); ctx.moveTo(s * 0.24, -1.0); ctx.quadraticCurveTo(s * (0.24 + tipX) / 2, tY - 0.13, s * tipX - (s > 0 ? 0 : 0) - 0.12 * run, tY); ctx.quadraticCurveTo(s * (0.3 + tipX) / 2, tY + 0.13, s * 0.3, -0.76); ctx.closePath(); dgBlobF(s < 0 ? skin : skinD);
      ctx.beginPath(); ctx.moveTo(s * 0.33, -0.95); ctx.quadraticCurveTo(s * (0.3 + tipX) / 2, tY - 0.05, s * (tipX - 0.12) - 0.12 * run, tY + 0.01); ctx.quadraticCurveTo(s * (0.34 + tipX) / 2, tY + 0.07, s * 0.35, -0.82); ctx.closePath(); ctx.fillStyle = 'rgba(190,112,104,0.75)'; ctx.fill(); }
    ctx.beginPath(); ctx.arc(-0.56, ty2 + 0.1 + 0.1 * run, 0.04, 0, 7); ctx.strokeStyle = '#e8b83a'; ctx.lineWidth = 0.02; ctx.stroke();                   // a gold earring
    ctx.beginPath(); ctx.moveTo(-0.35, -0.9); ctx.bezierCurveTo(-0.37, -1.16, 0.37, -1.2, 0.38, -0.9); ctx.bezierCurveTo(0.39, -0.66, 0.2, -0.56, 0.03, -0.555); ctx.bezierCurveTo(-0.16, -0.56, -0.36, -0.68, -0.35, -0.9); ctx.closePath(); dgBlobF(skin);
    ctx.save(); ctx.clip(); ctx.fillStyle = 'rgba(40,80,30,0.28)'; ctx.beginPath(); ctx.ellipse(-0.16, -0.66, 0.36, 0.2, 0.3, 0, 2 * PI); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,0.13)'; ctx.beginPath(); ctx.ellipse(0.1, -1.03, 0.2, 0.09, -0.1, 0, 2 * PI); ctx.fill(); ctx.restore();
    for (const [fx, fy] of [[-0.24, -0.77], [-0.2, -0.72], [0.3, -0.76]]) { ctx.beginPath(); ctx.arc(fx, fy, 0.012, 0, 7); ctx.fillStyle = 'rgba(40,80,30,0.6)'; ctx.fill(); }
    if (!hat || hat < 0.6) dgZeroEyes(o, false);
    if (fear > 0.3 || mouth === 3) { for (const ex of [-0.1, 0.2]) { ctx.beginPath(); ctx.moveTo(ex - 0.1, -1.06); ctx.quadraticCurveTo(ex, -1.1, ex + 0.1, -1.05); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.022; ctx.stroke(); } }
    else if (mouth === 2) { for (const [ex, s] of [[-0.1, 1], [0.2, -1]]) { ctx.beginPath(); ctx.moveTo(ex - 0.1 * s, -1.045); ctx.lineTo(ex + 0.1 * s, -0.995); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.03; ctx.stroke(); } }
    ctx.beginPath(); ctx.moveTo(0.06, -0.8); ctx.lineTo(0.15, -0.745); ctx.lineTo(0.05, -0.74); ctx.closePath(); dgBlobF(skinD, 0.018);
    if (mouth === 1) { ctx.beginPath(); ctx.ellipse(0.07, -0.665, 0.045, 0.055, 0, 0, 2 * PI); dgBlobF('#2a1014', 0.02); }
    else if (mouth === 3) { ctx.beginPath(); ctx.ellipse(0.06, -0.655, 0.1, 0.085, 0, 0, 2 * PI); dgBlobF('#2a1014', 0.022); ctx.beginPath(); ctx.ellipse(0.06, -0.61, 0.06, 0.035, 0, 0, 2 * PI); ctx.fillStyle = '#d4606a'; ctx.fill(); for (const fx of [0.0, 0.11]) { ctx.beginPath(); ctx.moveTo(fx - 0.022, -0.725); ctx.lineTo(fx, -0.68); ctx.lineTo(fx + 0.022, -0.725); ctx.closePath(); ctx.fillStyle = '#fffbe8'; ctx.fill(); } }
    else if (mouth === 2) { ctx.beginPath(); ctx.moveTo(-0.11, -0.715); ctx.quadraticCurveTo(0.06, -0.585, 0.25, -0.725); ctx.quadraticCurveTo(0.07, -0.655, -0.11, -0.715); ctx.closePath(); dgBlobF('#fffbe8', 0.022); for (const fx of [-0.03, 0.16]) { ctx.beginPath(); ctx.moveTo(fx - 0.024, -0.675); ctx.lineTo(fx, -0.735); ctx.lineTo(fx + 0.024, -0.675); ctx.closePath(); dgBlobF('#fffbe8', 0.014); } }
    else { ctx.beginPath(); ctx.moveTo(-0.04, -0.685); ctx.quadraticCurveTo(0.07, -0.655, 0.19, -0.695); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.024; ctx.stroke(); ctx.beginPath(); ctx.moveTo(-0.012, -0.68); ctx.lineTo(0.008, -0.73); ctx.lineTo(0.03, -0.675); ctx.closePath(); dgBlobF('#fffbe8', 0.014); }
    if (sham > 0.01) { ctx.save(); ctx.globalAlpha *= sham; ctx.beginPath(); ctx.moveTo(-0.3, -1.0); ctx.quadraticCurveTo(0.04, -1.1, 0.36, -1.0); ctx.strokeStyle = SHC[1]; ctx.lineWidth = 0.06; ctx.stroke();
      ctx.beginPath(); ctx.ellipse(0.04, -1.1, 0.085, 0.075, 0, 0, 2 * PI); dgBlobF('#f2ead4', 0.014); for (const ex of [0.005, 0.075]) { ctx.beginPath(); ctx.arc(ex, -1.105, 0.018, 0, 7); ctx.fillStyle = '#2a1830'; ctx.fill(); }
      for (const s2 of [-1, 1]) { ctx.beginPath(); ctx.moveTo(0.04 + s2 * 0.06, -1.15); ctx.quadraticCurveTo(0.04 + s2 * 0.16, -1.24, 0.04 + s2 * 0.12, -1.33); ctx.lineWidth = 0.03; ctx.strokeStyle = '#f2ead4'; ctx.stroke(); }
      ctx.restore(); }
    if (hat > 0.02) { ctx.save(); ctx.translate(0, -0.6 * (1 - hat) * (1 - hat) - 0.02); ctx.rotate(-0.14 * hat);                                  // the knight's helmet, far too big for him
      ctx.beginPath(); ctx.moveTo(-0.43, -0.84); ctx.bezierCurveTo(-0.46, -1.34, 0.46, -1.36, 0.45, -0.84); ctx.lineTo(0.45, -0.74); ctx.lineTo(-0.43, -0.74); ctx.closePath(); dgBlobF('#b6bece'); ctx.fillStyle = 'rgba(255,255,255,0.3)'; ctx.beginPath(); ctx.ellipse(0.12, -1.12, 0.14, 0.07, -0.3, 0, 2 * PI); ctx.fill();
      ctx.beginPath(); ctx.rect(-0.36, -0.97, 0.76, 0.1); dgBlobF('#16141c', 0.02); ctx.beginPath(); ctx.moveTo(0.0, -1.24); ctx.bezierCurveTo(-0.1, -1.5, -0.4, -1.52, -0.56, -1.3 + 0.03 * Math.sin(t * 5)); ctx.bezierCurveTo(-0.36, -1.36, -0.2, -1.3, -0.08, -1.2); ctx.closePath(); dgBlobF('#3f62b0'); ctx.restore(); }
    ctx.restore();
    // near arm (and the coin he bites)
    if (pick > 0.02) { const ph_ = ((o.sw || 0) % 1 + 1) % 1, u = ph_ < 0.68 ? 0.5 - 0.5 * Math.cos(PI * ph_ / 0.68) : ph_ < 0.8 ? 1 - Math.pow((ph_ - 0.68) / 0.12, 2) : 0, be = lerp(0.35, -2.25, u), hx = 0.16 + 0.27 * Math.cos(be), hy = -0.53 + 0.27 * Math.sin(be), ex = hx + 0.62 * Math.cos(be), ey = hy + 0.62 * Math.sin(be), nx = -Math.sin(be), ny = Math.cos(be);      // the pickaxe
      ctx.save(); ctx.globalAlpha *= pick; ctx.beginPath(); ctx.moveTo(hx - 0.08 * Math.cos(be), hy - 0.08 * Math.sin(be)); ctx.lineTo(ex, ey); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.085; ctx.stroke(); ctx.strokeStyle = '#8a5a34'; ctx.lineWidth = 0.05; ctx.stroke();
      ctx.beginPath(); ctx.moveTo(ex + nx * 0.3, ey + ny * 0.3); ctx.quadraticCurveTo(ex + 0.1 * Math.cos(be), ey + 0.1 * Math.sin(be), ex - nx * 0.3, ey - ny * 0.3); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.11; ctx.stroke(); ctx.strokeStyle = '#aeb6c6'; ctx.lineWidth = 0.065; ctx.stroke(); ctx.restore();
      dgLimb(0.16, -0.53, hx, hy, 0.075, skin); ctx.beginPath(); ctx.arc(hx, hy, 0.058, 0, 7); dgBlobF(skin); } else {
    const urn = clamp(o.urn || 0), chalk = clamp(o.chalk || 0), hx1 = lerp(lerp(lerp(lerp(0.27 - aw * 0.6, 0.3, Math.max(fear, coin)), 0.24, urn), 0.36, chalk), 0.42, hug), hy1 = lerp(lerp(lerp(lerp(-0.31, -0.72, Math.max(fear, coin * 0.9)), -0.5, urn), -0.12 + 0.04 * Math.sin(t * 9), chalk), -0.7, hug);
    if (staff > 0.01) { const sx = lerp(hx1, 0.48, cast), sy = lerp(hy1, -0.86, cast), an = -0.05 + 0.75 * cast; ctx.save(); ctx.globalAlpha *= staff; ctx.translate(sx, sy); ctx.rotate(an);
      ctx.beginPath(); ctx.moveTo(0.0, Math.min(0.55, -sy - 0.02)); ctx.lineTo(0.0, -1.0); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.09; ctx.stroke(); ctx.strokeStyle = '#e6d8b8'; ctx.lineWidth = 0.055; ctx.stroke();
      for (const jy of [0.25, -0.25, -0.65]) { ctx.beginPath(); ctx.ellipse(0, jy, 0.05, 0.03, 0, 0, 2 * PI); dgBlobF('#cbbb94', 0.012); }
      ctx.beginPath(); ctx.ellipse(0, -1.06, 0.11, 0.1, 0, 0, 2 * PI); dgBlobF('#f2ead4', 0.016); for (const ex of [-0.04, 0.04]) { ctx.beginPath(); ctx.arc(ex, -1.07, 0.024, 0, 7); ctx.fillStyle = '#2a1830'; ctx.fill(); }
      ctx.beginPath(); ctx.moveTo(-0.1, -1.1); ctx.quadraticCurveTo(-0.22, -1.32, -0.02, -1.42); ctx.moveTo(0.1, -1.1); ctx.quadraticCurveTo(0.22, -1.32, 0.02, -1.42); ctx.strokeStyle = '#f2ead4'; ctx.lineWidth = 0.035; ctx.stroke();
      ctx.beginPath(); ctx.arc(0, -1.3, 0.075, 0, 7); const og = ctx.createRadialGradient(0, -1.3, 0.01, 0, -1.3, 0.08); og.addColorStop(0, '#f6ffe8'); og.addColorStop(0.5, '#8cff9a'); og.addColorStop(1, '#5a3ad0'); ctx.fillStyle = og; ctx.fill(); ctx.restore(); }
    dgLimb(0.16, -0.53, lerp(hx1, 0.48, cast * staff), lerp(hy1, -0.86, cast * staff), 0.075, skin); ctx.beginPath(); ctx.arc(lerp(hx1, 0.48, cast * staff), lerp(hy1, -0.86, cast * staff), 0.058, 0, 7); dgBlobF(skin);
    if (urn > 0.3 && typeof dgUrn === 'function') dgUrn([hx1 - 0.02, hy1 + 0.16], 0.34, 0.024);
    if (chalk > 0.3) { ctx.save(); ctx.translate(hx1 + 0.04, hy1 + 0.02); ctx.rotate(0.5); ctx.beginPath(); ctx.roundRect(-0.025, -0.02, 0.05, 0.14, 0.02); dgBlobF('#f4f2ea', 0.016); ctx.restore(); }
    if (coin > 0.3) { ctx.beginPath(); ctx.arc(hx1 + 0.02, hy1 - 0.07, 0.07, 0, 7); dgBlobF('#f2c23c', 0.02); ctx.beginPath(); ctx.arc(hx1 + 0.0, hy1 - 0.09, 0.022, 0, 7); ctx.fillStyle = '#fff6c8'; ctx.fill(); } }
  };
  const p = dgIn(P, f, k * (1 + 0.15 * sham), body), s = IS * k * (1 + 0.15 * sham);
  if ((o.glow ?? 1) > 0.02 && hat < 0.6 && !sit) dgEmitC(o.clip, () => { const bl = clamp(o.blink || 0); ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(s * f, s); ctx.translate(shake, -hop); ctx.rotate(0.16 * run); ctx.translate(0.02, 0); ctx.rotate((o.tilt || 0) + 0.06 * Math.sin(t * 1.7) * (1 - run)); ctx.globalAlpha = clamp(o.glow ?? 1); dgZeroEyes(o, true); ctx.restore();
    if (bl < 0.8) for (const ex of [-0.08, 0.22]) glow16([p[0] + ex * s * f, p[1] - (0.885 + hop) * s], s * (clamp(o.eyeV || 0) > 0.5 ? 0.6 : 0.42), clamp(o.eyeV || 0) > 0.5 ? '180,120,255' : '255,214,70', (clamp(o.eyeV || 0) > 0.5 ? 0.85 : 0.5) * (o.glow ?? 1) * (1 - bl)); });
  if (staff > 0.01) { const hxS = 0.27, hyS = -0.31, sx = lerp(hxS, 0.48, cast), sy = lerp(hyS, -0.86, cast), an = -0.05 + 0.75 * cast, ox = sx + Math.sin(an) * 1.3, oy = sy - Math.cos(an) * 1.3, q = [p[0] + ox * s * f, p[1] + oy * s]; ST.__zOrb = q;
    dgEmitC(o.clip, () => { const pl = 0.8 + 0.2 * Math.sin(t * 7); glow16(q, s * (0.5 + 0.6 * cast), '150,255,170', 0.6 * staff * pl); glow16(q, s * (0.9 + 0.8 * cast), '150,100,255', 0.35 * staff * pl); }); }
  if ((o.bang || 0) > 0.02) dgEmitC(o.clip, () => { const b = clamp(o.bang), e = eOutBack(b * 1.6, 2), x = p[0], y = p[1] - 1.62 * s; ctx.fillStyle = '#ffd43b'; ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, s * 0.035); ctx.save(); ctx.translate(x, y); ctx.scale(e, e); ctx.beginPath(); ctx.moveTo(-0.06 * s, -0.36 * s); ctx.lineTo(0.06 * s, -0.36 * s); ctx.lineTo(0.03 * s, -0.1 * s); ctx.lineTo(-0.03 * s, -0.1 * s); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 0.05 * s, 0, 7); ctx.fill(); ctx.stroke(); ctx.restore(); });
  return p;
}
// ---------------------------------------------------------------- the heroes
function dgHero(kind, P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, run = clamp(o.run || 0), ph = o.ph ?? t * 9, k = o.k || 1, atk = o.atk || 0, fear = clamp(o.fear || 0), a = clamp(o.a ?? 1); if (a <= 0.01) return;
  dgShadow(P, 0.42 * k, 0.4 * a);
  const hop = Math.abs(Math.sin(ph)) * 0.06 * run, sw = Math.sin(ph) * 0.2 * run, shake = fear * 0.014 * Math.sin(t * 55 + (kind === 'archer' ? 1 : 2)), swing = clamp(atk), sa = Math.sin(swing * PI);
  let tip = null, hand = null, torchTip = null;
  const p = dgIn(P, f, k, () => {
    ctx.globalAlpha = a; ctx.translate(shake, -hop); ctx.rotate(0.07 * run + 0.1 * sa);
    const leg = kind === 'knight' ? '#8892a8' : kind === 'archer' ? '#6a4a34' : null, boot = kind === 'knight' ? '#4a5062' : '#3a2a20';
    if (leg) for (const [x, s] of [[-0.1, -1], [0.1, 1]]) { const fx = x + s * sw, lift = Math.max(0, s * Math.cos(ph)) * 0.07 * run; dgLimb(x, -0.66, fx, -0.1 - lift, 0.15, leg); ctx.beginPath(); ctx.ellipse(fx + 0.05, -0.06 - lift, 0.14, 0.075, 0, 0, 2 * PI); dgBlobF(boot); }
    if (kind === 'knight') {
      const KC = o.pal === 1 ? { cape: '#7a2228', blue: '#b0343a', face: '#d6d0c2', boss: '#c9ccd6' } : { cape: '#2f4a8c', blue: '#3f62b0', face: '#9ea2ac', boss: '#d99a33' };
      const cw = 0.05 * Math.sin(t * 4); ctx.beginPath(); ctx.moveTo(-0.2, -1.24); ctx.quadraticCurveTo(-0.5 - 0.2 * run, -0.9 + cw, -0.42 - 0.3 * run, -0.42 + cw); ctx.lineTo(-0.12, -0.6); ctx.closePath(); dgBlobF(KC.cape);               // cape
      ctx.beginPath(); ctx.roundRect(-0.25, -1.26, 0.5, 0.64, 0.1); dgBlobF('#aab2c6'); ctx.beginPath(); ctx.rect(-0.09, -1.22, 0.18, 0.58); ctx.fillStyle = KC.blue; ctx.fill(); ctx.fillStyle = '#d9a23a'; ctx.fillRect(-0.25, -0.76, 0.5, 0.07);
      ctx.fillStyle = 'rgba(255,255,255,0.28)'; ctx.fillRect(0.12, -1.2, 0.07, 0.36);
      for (const sx of [-0.27, 0.27]) { ctx.beginPath(); ctx.ellipse(sx, -1.2, 0.12, 0.1, 0, 0, 2 * PI); dgBlobF('#c6cddc'); }
      // sword arm
      const ang = lerp(0.5, 1.7, sa) + (o.raise ? -0.5 * o.raise : 0), hx = 0.4 + 0.1 * sa, hy = -0.92 - 0.1 * sa; dgLimb(0.24, -1.16, hx, hy, 0.12, '#8892a8'); hand = [hx, hy];
      ctx.save(); ctx.translate(hx, hy); ctx.rotate(ang); if (sa > 0.15) { ctx.beginPath(); ctx.moveTo(0, -1.0); ctx.arc(0, 0, 1.0, -PI / 2, -PI / 2 - 1.2 * sa, true); ctx.strokeStyle = `rgba(255,255,255,${0.5 * sa})`; ctx.lineWidth = 0.12; ctx.stroke(); }
      ctx.beginPath(); ctx.moveTo(-0.045, -0.06); ctx.lineTo(-0.04, -0.86); ctx.lineTo(0, -0.98); ctx.lineTo(0.04, -0.86); ctx.lineTo(0.045, -0.06); ctx.closePath(); dgBlobF('#e4e9f4', 0.022); ctx.beginPath(); ctx.moveTo(0, -0.1); ctx.lineTo(0, -0.9); ctx.strokeStyle = 'rgba(120,130,150,0.8)'; ctx.lineWidth = 0.014; ctx.stroke();
      const gl = clamp(o.glint || 0); if (gl > 0.01 && gl < 0.99) { const gy = -0.08 - 0.86 * gl; ctx.beginPath(); ctx.moveTo(-0.05, gy + 0.05); ctx.lineTo(0.05, gy - 0.05); ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 0.05; ctx.stroke(); }
      ctx.beginPath(); ctx.roundRect(-0.15, -0.09, 0.3, 0.06, 0.02); dgBlobF('#d9a23a', 0.02); ctx.beginPath(); ctx.roundRect(-0.03, -0.04, 0.06, 0.16, 0.02); dgBlobF('#5a3a24', 0.02); ctx.restore();
      tip = [hx + Math.sin(ang) * 0.98, hy - Math.cos(ang) * 0.98];
      // helmet
      ctx.beginPath(); ctx.moveTo(-0.27, -1.4); ctx.bezierCurveTo(-0.29, -1.86, 0.29, -1.86, 0.28, -1.4); ctx.lineTo(0.28, -1.28); ctx.lineTo(-0.27, -1.28); ctx.closePath(); dgBlobF('#b6bece'); ctx.fillStyle = 'rgba(255,255,255,0.3)'; ctx.beginPath(); ctx.ellipse(0.1, -1.67, 0.09, 0.05, -0.3, 0, 2 * PI); ctx.fill();
      ctx.beginPath(); ctx.rect(-0.2, -1.53, 0.46, 0.085); dgBlobF('#16141c', 0.02); ctx.fillStyle = '#fff'; ctx.fillRect(0.02, -1.505, 0.04, 0.03); ctx.fillRect(0.15, -1.505, 0.04, 0.03);
      ctx.beginPath(); ctx.moveTo(0.0, -1.76); ctx.bezierCurveTo(-0.06, -1.98, -0.28, -2.0, -0.42 - 0.12 * run, -1.82 + 0.03 * Math.sin(t * 5)); ctx.bezierCurveTo(-0.26, -1.88, -0.14, -1.82, -0.06, -1.73); ctx.closePath(); dgBlobF(KC.blue);
      if ((o.torch || 0) > 0.5) { const dr = clamp(o.torchDrop || 0); if (dr < 0.01) { const th = [-0.36 - 0.04 * run, -1.36 + 0.04 * Math.sin(ph)]; dgLimb(-0.2, -1.16, th[0], th[1], 0.12, '#8892a8'); dgLimb(th[0], th[1] + 0.12, th[0] - 0.06, th[1] - 0.4, 0.06, '#6a4a30'); ctx.beginPath(); ctx.arc(th[0], th[1], 0.065, 0, 7); dgBlobF('#c6cddc'); torchTip = [th[0] - 0.07, th[1] - 0.44]; }
        else { ctx.save(); ctx.translate(0.55, -0.06); ctx.rotate(-0.12); dgLimb(0, 0, 0.42, 0, 0.06, '#6a4a30'); ctx.restore(); } }
      else {
      // the round shield of the Stone Shields: grey stone, a gold boss, a blue rim
      ctx.beginPath(); ctx.arc(-0.2, -0.93, 0.37, 0, 7); dgBlobF(KC.blue); ctx.beginPath(); ctx.arc(-0.2, -0.93, 0.3, 0, 7); dgBlobF(KC.face, 0.02); ctx.beginPath(); ctx.arc(-0.2, -0.93, 0.095, 0, 7); dgBlobF(KC.boss, 0.02);
      ctx.beginPath(); ctx.arc(-0.2, -0.93, 0.24, PI * 1.05, PI * 1.6); ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 0.03; ctx.stroke(); }
    } else if (kind === 'archer') {
      const AC = o.pal === 1 ? { cloak: '#5a3a26', tunic: '#7a5a3a', hood: '#6a4430', edge: '#4a2e1e' } : { cloak: '#2c5a3a', tunic: '#3f7a4c', hood: '#2f6340', edge: '#24502f' };
      ctx.beginPath(); ctx.roundRect(-0.3, -1.5, 0.16, 0.6, 0.04); dgBlobF('#7a5234'); for (const dx of [-0.27, -0.22, -0.17]) { ctx.beginPath(); ctx.moveTo(dx, -1.5); ctx.lineTo(dx - 0.02, -1.66); ctx.strokeStyle = '#e8e0c8'; ctx.lineWidth = 0.025; ctx.stroke(); }     // quiver
      const cw = 0.05 * Math.sin(t * 4 + 1); ctx.beginPath(); ctx.moveTo(-0.22, -1.24); ctx.quadraticCurveTo(-0.46 - 0.2 * run, -0.9 + cw, -0.36 - 0.26 * run, -0.5 + cw); ctx.lineTo(-0.1, -0.62); ctx.closePath(); dgBlobF(AC.cloak);
      ctx.beginPath(); ctx.roundRect(-0.23, -1.26, 0.46, 0.64, 0.1); dgBlobF(AC.tunic); ctx.fillStyle = '#6a4a34'; ctx.fillRect(-0.23, -0.78, 0.46, 0.07); ctx.beginPath(); ctx.moveTo(-0.2, -1.22); ctx.lineTo(0.2, -0.8); ctx.strokeStyle = '#6a4a34'; ctx.lineWidth = 0.045; ctx.stroke();
      // bow arm (back) and torch arm (front)
      const draw = sa; ctx.beginPath(); ctx.arc(lerp(-0.34, 0.5, draw), lerp(-1.0, -1.08, draw), 0.5, lerp(-1.1, -PI / 2 + 0.2 - 0.9, draw), lerp(1.1, PI / 2 - 0.2 - 0.6, draw)); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.075; ctx.stroke(); ctx.strokeStyle = '#8a5a34'; ctx.lineWidth = 0.045; ctx.stroke();
      const hx = lerp(0.36 - sw * 0.5, 0.4, draw), hy = lerp(-0.98, -1.1, draw); dgLimb(0.2, -1.16, hx, hy, 0.11, AC.tunic); ctx.beginPath(); ctx.arc(hx, hy, 0.065, 0, 7); dgBlobF('#e2b28c'); hand = [hx, hy];
      if (draw < 0.2 && !o.noTorch) { dgLimb(hx, hy + 0.06, hx + 0.05, hy - 0.42, 0.05, '#6a4a30'); tip = [hx + 0.05, hy - 0.46]; }
      // head in a hood
      ctx.beginPath(); ctx.moveTo(-0.3, -1.3); ctx.bezierCurveTo(-0.36, -1.82, 0.2, -1.92, 0.3, -1.5); ctx.bezierCurveTo(0.32, -1.36, 0.2, -1.26, -0.3, -1.3); ctx.closePath(); dgBlobF(AC.hood);
      ctx.beginPath(); ctx.ellipse(0.06, -1.5, 0.2, 0.19, 0, 0, 2 * PI); dgBlobF('#e2b28c', 0.022); for (const ex of [0.02, 0.16]) { ctx.beginPath(); ctx.ellipse(ex, -1.51, 0.022, 0.03 * (1 + 0.6 * fear), 0, 0, 2 * PI); ctx.fillStyle = '#1a1210'; ctx.fill(); }
      ctx.beginPath(); if (fear > 0.4) ctx.ellipse(0.1, -1.41, 0.035, 0.04, 0, 0, 2 * PI); else { ctx.moveTo(0.04, -1.42); ctx.quadraticCurveTo(0.1, -1.4, 0.16, -1.43); } ctx.strokeStyle = '#5a3024'; ctx.lineWidth = 0.018; ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-0.14, -1.6); ctx.quadraticCurveTo(0.06, -1.78, 0.27, -1.56); ctx.strokeStyle = AC.edge; ctx.lineWidth = 0.05; ctx.stroke();
    } else {
      const MC = o.pal === 1 ? { robe: '#8a2632', trim: '#f2c86a', brim: '#3a1218', orb: '#dff4ff', star: '#ffe27a' } : { robe: '#6a48a6', trim: '#c8aef0', brim: '#4e3486', orb: '#8af4ff', star: '#f2d86a' };
      const hw = 0.05 * Math.sin(ph) * run; ctx.beginPath(); ctx.moveTo(-0.2, -1.26); ctx.lineTo(-0.36 - hw, -0.04); ctx.quadraticCurveTo(0, 0.03, 0.36 - hw, -0.04); ctx.lineTo(0.2, -1.26); ctx.closePath(); dgBlobF(MC.robe);                 // robe
      ctx.beginPath(); ctx.moveTo(-0.345 - hw, -0.12); ctx.quadraticCurveTo(0, -0.05, 0.345 - hw, -0.12); ctx.strokeStyle = MC.trim; ctx.lineWidth = 0.05; ctx.stroke(); for (const [sx, sy] of [[-0.12, -0.5], [0.1, -0.8], [0.16, -0.36], [-0.2, -0.9]]) { ctx.beginPath(); ctx.arc(sx, sy, 0.022, 0, 7); ctx.fillStyle = MC.star; ctx.fill(); }
      ctx.fillStyle = '#d9a23a'; ctx.fillRect(-0.23, -0.82, 0.46, 0.06);
      const hx = 0.4 + 0.22 * sa, hy = -0.98 - 0.1 * sa, tilt = 0.08 + 0.9 * sa; dgLimb(0.2, -1.16, hx, hy, 0.13, MC.robe); hand = [hx, hy];
      ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt); dgLimb(0, 0.86, 0, -0.92, 0.055, '#7a5234'); ctx.beginPath(); ctx.arc(0, -1.02, 0.12, 0, 7); dgBlobF(MC.orb, 0.022); ctx.beginPath(); ctx.arc(-0.035, -1.06, 0.035, 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); ctx.restore(); ctx.beginPath(); ctx.arc(hx, hy, 0.065, 0, 7); dgBlobF('#e2b28c');
      tip = [hx + Math.sin(tilt) * 1.02, hy - Math.cos(tilt) * 1.02];
      ctx.beginPath(); ctx.ellipse(0.04, -1.47, 0.21, 0.2, 0, 0, 2 * PI); dgBlobF('#e2b28c', 0.022); for (const ex of [0.02, 0.16]) { ctx.beginPath(); ctx.ellipse(ex, -1.5, 0.022, 0.03 * (1 + 0.6 * fear), 0, 0, 2 * PI); ctx.fillStyle = '#1a1210'; ctx.fill(); }
      ctx.beginPath(); ctx.moveTo(-0.14, -1.42); ctx.quadraticCurveTo(0.06, -1.36, 0.25, -1.42); ctx.quadraticCurveTo(0.2, -1.08, 0.06, -0.92); ctx.quadraticCurveTo(-0.08, -1.1, -0.14, -1.42); ctx.closePath(); dgBlobF('#f4f0e8', 0.022);                   // beard
      ctx.beginPath(); ctx.ellipse(0.02, -1.62, 0.44, 0.1, -0.05, 0, 2 * PI); dgBlobF(MC.brim); ctx.beginPath(); ctx.moveTo(-0.24, -1.64); ctx.quadraticCurveTo(-0.16, -2.1, -0.34, -2.32 + 0.02 * Math.sin(t * 3)); ctx.quadraticCurveTo(0.1, -2.14, 0.27, -1.65); ctx.closePath(); dgBlobF(MC.robe); ctx.beginPath(); ctx.moveTo(-0.235, -1.7); ctx.quadraticCurveTo(0.02, -1.63, 0.265, -1.71); ctx.strokeStyle = '#d9a23a'; ctx.lineWidth = 0.05; ctx.stroke();
    }
    if (fear > 0.3) for (const [dx, dy] of [[0.34, -1.7], [-0.3, -1.62]]) { const u = (t * 1.6 + dx) % 1; ctx.beginPath(); ctx.ellipse(dx, dy + 0.2 * u, 0.025, 0.045, 0, 0, 2 * PI); ctx.fillStyle = `rgba(170,220,255,${0.9 * (1 - u) * fear})`; ctx.fill(); }
  });
  const s = IS * k, W = q => [p[0] + q[0] * s * f, p[1] + (q[1] - hop) * s];
  if (kind === 'archer' && tip && a > 0.5) { const q = W(tip); dgFlame(q, s * 0.42, t, 77, 1); dgLight([q[0], q[1] - s * 0.2], IS * 6.5, [255, 172, 96], 0.95 * a, o.lclip); dgLight([q[0], q[1] - s * 0.2], IS * 2.4, [255, 232, 190], 0.5 * a); }
  if (kind === 'mage' && tip && a > 0.5) { const q = W(tip), fl = 0.8 + 0.2 * Math.sin(t * 5) + 0.9 * sa; dgLight(q, IS * (4.2 + 2.5 * sa), [120, 230, 255], 0.75 * fl * a, o.lclip); dgEmitC(o.clip, () => { glow16(q, s * (0.55 + 0.6 * sa), '130,240,255', 0.6 * fl * a); if (o.pal === 1) for (let j = 0; j < 3; j++) { const an = t * 9 + j * 2.1, r = s * 0.28; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(q[0] + Math.cos(an) * r * 0.5 + (hash(j + Math.floor(t * 24), 4911) - 0.5) * r * 0.4, q[1] + Math.sin(an) * r * 0.5); ctx.lineTo(q[0] + Math.cos(an) * r, q[1] + Math.sin(an) * r); ctx.strokeStyle = `rgba(200,240,255,${0.8 * a})`; ctx.lineWidth = Math.max(0.6, s * 0.02); ctx.stroke(); ctx.restore(); } }); }
  if (kind === 'knight' && (o.torch || 0) > 0.5) { const dr = clamp(o.torchDrop || 0), q = dr > 0.01 ? W([0.97, -0.13]) : W(torchTip || [-0.44, -1.78]), kk = 1 - clamp((dr - 0.35) / 0.65); if (kk > 0.02) { dgFlame(q, s * 0.4 * kk, t, 91, kk, o.clip); dgLight([q[0], q[1] - s * 0.2], IS * 7.5 * (0.5 + 0.5 * kk), [255, 172, 96], 0.95 * a * kk, o.lclip); dgLight([q[0], q[1] - s * 0.2], IS * 2.4, [255, 232, 190], 0.5 * a * kk); }
    else if (dr < 1) dgEmitC(o.clip, () => { for (let j = 0; j < 4; j++) { const u = clamp(dr * 1.6 - 0.6) , qq = [q[0] + Math.sin(j * 2.1 + t) * s * 0.1, q[1] - s * (0.2 + 0.9 * u) - j * s * 0.12]; ctx.beginPath(); ctx.arc(qq[0], qq[1], s * (0.08 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(170,170,180,${0.3 * (1 - u)})`; ctx.fill(); } }); }
  return { p, tip: tip ? W(tip) : null, hand: hand ? W(hand) : null };
}
// ---------------------------------------------------------------- skeletons: a pile of bones that stands up
function dgBonePile(P, a, sd) { if (a <= 0.01) return; const p = ip(P[0], P[1], P[2]), s = IS; ctx.save(); ctx.globalAlpha = a; ctx.lineCap = 'round';
  for (let i = 0; i < 7; i++) { const an = hash(i, sd) * PI, r = (hash(i, sd + 1) - 0.5) * 0.7, x = p[0] + r * s, y = p[1] + (hash(i, sd + 2) - 0.5) * 0.3 * s, L = (0.16 + 0.16 * hash(i, sd + 3)) * s, dx = Math.cos(an) * L, dy = Math.sin(an) * L * 0.5; ctx.beginPath(); ctx.moveTo(x - dx, y - dy); ctx.lineTo(x + dx, y + dy); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1.2, s * 0.085); ctx.stroke(); ctx.strokeStyle = '#e6e0cc'; ctx.lineWidth = Math.max(0.7, s * 0.05); ctx.stroke(); }
  ctx.beginPath(); ctx.arc(p[0] + 0.06 * s, p[1] - 0.14 * s, 0.15 * s, 0, 7); ctx.fillStyle = '#ece6d4'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.5, s * 0.025); ctx.stroke(); ctx.fillStyle = '#18141c'; for (const dx of [0.0, 0.11]) { ctx.beginPath(); ctx.arc(p[0] + dx * s, p[1] - 0.15 * s, 0.04 * s, 0, 7); ctx.fill(); }
  ctx.restore(); }
function dgSkeleton(P, o) {
  o = o || {}; const evs = o.ev ?? evOn('evSk'), f = o.f || 1, t = o.t || 0, r = clamp(o.rise ?? 1), k = (o.k || 1) * (evs ? 1 + 0.32 * (o.ev ?? evPop('evSk')) : 1), adv = clamp(o.adv || 0), walk = clamp(o.walk || 0), carry = clamp(o.carry || 0), fl = clamp(o.flare || 0); if (r <= 0.02) return;
  const arm = evs ? 0 : clamp(o.arm || 0), swk = evs ? 0 : o.swk || 0, ward = clamp(o.ward || 0), rg = clamp(o.rune ?? 0.6); let bB = null, bT = null;
  const e = eOutBack(clamp((r - 0.1) / 0.9), 1.5), rattle = (r < 1 ? 0.03 * Math.sin(t * 70 + (o.sd || 0)) : 0), atk = adv > 0.05 ? Math.sin(t * 9 + (o.sd || 0)) : 0;
  dgShadow(P, 0.36 * k * e, 0.36);
  const p = dgIn(P, f, k, () => { ctx.translate(rattle, 0); ctx.beginPath(); ctx.rect(-1.6, -3, 3.2, 3.02); ctx.clip(); ctx.translate(0, 1.7 * (1 - e)); ctx.rotate(0.12 * adv + 0.04 * Math.sin(t * 3 + (o.sd || 0))); if (evs) rpCloak24(t, o.sd || 0, 0);
    const B = '#ebe6d6', bone = (x0, y0, x1, y1, w) => { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.strokeStyle = DGINK; ctx.lineWidth = (w || 0.055) + 0.04; ctx.stroke(); ctx.strokeStyle = B; ctx.lineWidth = w || 0.055; ctx.stroke(); };
    const sw = 0.14 * Math.sin((o.ph ?? t * 8) + (o.sd || 0)) * Math.max(adv, walk); ctx.translate(0, -Math.abs(Math.sin((o.ph ?? t * 8) + (o.sd || 0))) * 0.04 * walk);
    bone(-0.09, -0.6, -0.11 - sw, -0.3); bone(-0.11 - sw, -0.3, -0.1 - sw, -0.03); bone(0.09, -0.6, 0.12 + sw, -0.3); bone(0.12 + sw, -0.3, 0.13 + sw, -0.03); bone(-0.16, -0.03, -0.02 - sw, -0.03, 0.05); bone(0.08 + sw, -0.03, 0.22 + sw, -0.03, 0.05);
    bone(0, -1.12, 0, -0.6, 0.06); bone(-0.13, -0.6, 0.13, -0.6, 0.07); for (const y of [-1.02, -0.9, -0.78]) { ctx.beginPath(); ctx.moveTo(-0.17, y - 0.03); ctx.quadraticCurveTo(0, y + 0.06, 0.17, y - 0.03); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.08; ctx.stroke(); ctx.strokeStyle = B; ctx.lineWidth = 0.045; ctx.stroke(); }
    bone(-0.2, -1.1, 0.2, -1.1, 0.06); bone(-0.2, -1.1, -0.3, -0.84); bone(-0.3, -0.84, -0.26, -0.6);
    if (carry > 0.01) { bone(0.2, -1.1, 0.16, -1.36); bone(0.16, -1.36, -0.04, -1.42);                                                        // a sack of gold over the shoulder, behind the head
      ctx.save(); ctx.translate(-0.3, -1.22); ctx.rotate(-0.35); ctx.scale(carry, carry); ctx.beginPath(); ctx.ellipse(0, 0, 0.3, 0.23, 0, 0, 2 * PI); dgBlobF('#8a6238'); ctx.beginPath(); ctx.moveTo(0.22, -0.12); ctx.lineTo(0.34, -0.22); ctx.lineTo(0.3, -0.06); ctx.closePath(); dgBlobF('#7a5230', 0.02);
      for (const [cx, cy] of [[-0.12, -0.18], [0.0, -0.21], [0.11, -0.17]]) { ctx.beginPath(); ctx.ellipse(cx, cy, 0.075, 0.04, 0, 0, 2 * PI); dgBlobF('#f6c63e', 0.018); } ctx.restore(); }
    if (arm > 0.01 && typeof dgRuneArmor === 'function') dgRuneArmor(arm, rg, 1);
    const ha = lerp(-0.2, -1.5, clamp(0.4 * adv + 0.5 * adv * (0.5 + 0.5 * atk))), hx = 0.2 + 0.26 * Math.cos(ha), hy = -1.1 + 0.26 * Math.sin(ha) + 0.3; if (!carry) { bone(0.2, -1.1, 0.34, -0.9); bone(0.34, -0.9, o.nosword ? 0.3 : hx + 0.16, o.nosword ? -0.62 : hy - 0.1); }
    const srot = lerp(0.5, -0.5, adv) + 0.9 * adv * atk; ctx.save(); if (carry || o.nosword) ctx.globalAlpha = 0; ctx.translate(hx + 0.16, hy - 0.1); ctx.rotate(srot);
    if (swk && typeof dgDarkBlade === 'function') { dgDarkBlade(swk, t, (o.sd || 0) * 13); bB = [hx + 0.16 + Math.sin(srot) * 0.08, hy - 0.1 - Math.cos(srot) * 0.08]; bT = [hx + 0.16 + Math.sin(srot) * 0.78, hy - 0.1 - Math.cos(srot) * 0.78]; }
    else if (evs) rpScythe24(t);
    else { ctx.beginPath(); ctx.moveTo(-0.035, 0.04); ctx.lineTo(-0.03, -0.66); ctx.lineTo(0.0, -0.76); ctx.lineTo(0.035, -0.62); ctx.lineTo(0.035, 0.04); ctx.closePath(); dgBlobF('#9a7a62', 0.02); ctx.beginPath(); ctx.rect(-0.11, 0.0, 0.22, 0.045); dgBlobF('#5a4636', 0.018); } ctx.restore();
    ctx.beginPath(); ctx.moveTo(-0.21, -1.36); ctx.bezierCurveTo(-0.23, -1.66, 0.25, -1.66, 0.23, -1.36); ctx.bezierCurveTo(0.22, -1.24, 0.16, -1.2, 0.14, -1.14); ctx.lineTo(-0.1, -1.14); ctx.bezierCurveTo(-0.13, -1.2, -0.2, -1.24, -0.21, -1.36); ctx.closePath(); dgBlobF(B);
    for (const ex of [-0.06, 0.12]) { ctx.beginPath(); ctx.ellipse(ex, -1.38, 0.06, 0.07, 0, 0, 2 * PI); ctx.fillStyle = '#16121a'; ctx.fill(); } ctx.beginPath(); ctx.moveTo(0.03, -1.3); ctx.lineTo(0.0, -1.24); ctx.lineTo(0.06, -1.24); ctx.closePath(); ctx.fillStyle = '#16121a'; ctx.fill();
    for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-0.07 + i * 0.06, -1.2); ctx.lineTo(-0.07 + i * 0.06, -1.14); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.014; ctx.stroke(); }
    if (arm > 0.01 && typeof dgRuneArmor === 'function') dgRuneArmor(arm, rg, 2);
    if (evs) rpCloak24(t, o.sd || 0, 1);
  });
  const s = IS * k, lit = clamp((r - 0.75) / 0.25), SW = q => [p[0] + (q[0] + rattle) * s * f, p[1] + (q[1] + 1.7 * (1 - e)) * s];
  if (lit > 0.02 && swk && bB && typeof dgBladeFx === 'function') dgBladeFx(swk, SW(bB), SW(bT), t, 8300 + Math.round((o.sd || 0) * 7), o.clip, lit);
  if (lit > 0.02 && arm > 0.3) dgEmitC(o.clip, () => { const c = SW([0.02, -0.95]), h = SW([0.03, -1.48]), g = rg * arm; glow16(c, s * (0.22 + 0.5 * ward), '120,210,255', 0.45 * g + 0.6 * ward); glow16(h, s * 0.14, '120,210,255', 0.35 * g); });
  if (ward > 0.01 && typeof dgWard === 'function') dgEmitC(o.clip, () => dgWard(SW([0.02, -0.85]), s * 0.95, ward, t));
  if (lit > 0.02) dgEmitC(o.clip, () => { for (const ex of [-0.06, 0.12]) { const q = [p[0] + (ex + rattle) * s * f, p[1] + (-1.38 + 1.7 * (1 - e)) * s]; ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.6, s * 0.035), 0, 7); const ey = evs ? 1 : clamp(o.eye || 0); ctx.fillStyle = `rgba(${lerp(255, 160, ey) | 0},${lerp(90, 255, ey) | 0},${lerp(80, 170, ey) | 0},${lit})`; ctx.fill(); glow16(q, s * (0.3 + 0.6 * fl), `${lerp(255, 70, ey) | 0},${lerp(60, 255, ey) | 0},${lerp(50, 130, ey) | 0}`, Math.min(1, (0.8 + 0.5 * fl) * lit)); } });
}
// ---------------------------------------------------------------- where everybody is
let DGHP = null;                                                                                  // the way of the heroes: the path on the surface, the cave, the coiled tunnel down to the ledge of the Heart room (points, cumulated lengths on the map)
function dgPathBuild() {
  const H = DGK.sp, R = DGK.rm, P = DGK.path.map(p => [p[0], p[1], 0]); P.push([-11.2, -11.2, 0]);
  const aEnd = Math.acos((R.x0 + H.a) / H.w), sEnd = (aEnd - H.e0) / (2 * Math.PI);                                           // the angle at which the walkers reach the wall of the Heart room
  for (let s = H.S; ; s -= 1 / 180) { const s_ = Math.max(s, sEnd), a = H.e0 + 2 * Math.PI * s_, r = dgSpW(a); P.push([-H.a + Math.cos(a) * r, -H.a + Math.sin(a) * r, dgSpZ(s_)]); if (s <= sEnd) break; }
  P.push([-6.2, -1.3, R.lz]);
  const L = [0]; for (let i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
  return (DGHP = { P, L, len: L[L.length - 1], n0: DGK.path.length + 1 });
}
function dgPathAt(u) {
  const G = DGHP || dgPathBuild(), P = G.P, L = G.L; let lo = 0, hi = P.length - 2; u = Math.max(0, Math.min(G.len, u));
  while (lo < hi) { const m = (lo + hi) >> 1; if (L[m + 1] < u) lo = m + 1; else hi = m; }
  const a = P[lo], b = P[lo + 1], v = clamp((u - L[lo]) / Math.max(1e-6, L[lo + 1] - L[lo])); return { P: [lerp(a[0], b[0], v), lerp(a[1], b[1], v), lerp(a[2], b[2], v)], f: (b[0] - a[0]) - (b[1] - a[1]) >= 0 ? 1 : -1 };
}
function dgPathU(what, j, deg) { const G = DGHP || dgPathBuild(), H = DGK.sp; if (what === 'cave') return G.L[G.n0 - 1]; if (what === 'end') return G.len;                 // lengths along the way: the cave mouth, the end, or coil j at an angle in degrees
  const s = dgSpS(j, deg), i = G.n0 + Math.round((H.S - s) * 180); return G.L[Math.max(0, Math.min(G.P.length - 1, i))]; }
function dgSpVis(P) { const H = DGK.sp; if (P[2] > H.zt - 0.05) return 0; let d = Math.atan2(P[1] + H.a, P[0] + H.a) * 180 / PI; if (d < -135) d += 360; return dgSpFade(d); }      // how much of a walker in the tunnel can be seen: 1 in the open part of a coil, 0 behind the rock
function dgZoneOf(P) { if (P[2] > -0.05) return 'surf'; if (P[2] > -0.5) return 'hid'; const R = DGK.rm; if (P[0] >= R.x0 - 0.05 && P[1] >= R.y0 && P[2] < R.zc && P[2] > R.zf - 0.6) return 'room';
  if (typeof DGV !== 'undefined') { const V = DGV; if (P[0] >= V.x0 - 0.05 && P[1] >= V.y0 - 0.05 && P[2] < V.zc && P[2] > V.zf - 0.6) return 'vault'; if (P[0] >= V.p1.x0 - 0.05 && P[1] < R.y0 && P[1] > V.p1.yLand - 0.1 && P[2] > V.p1.zEnd - 0.6 && P[2] < R.zf + 3) return 'pass'; if (P[2] < -66) return 'hid'; }
  if (typeof DGP !== 'undefined' && sv('dgPit', 0) > 0.001 && P[0] >= DGP.x0 && P[1] >= DGP.y0 && P[0] <= 0.05 && P[1] <= 0.05 && P[2] < dgPTop(P[0], P[1]) && P[2] > DGP.zb - 0.6) return 'pit';
  if (typeof DGC !== 'undefined' && sv('dgCrypt', 0) > 0.001 && P[0] >= DGC.x0 && P[1] >= DGC.y0 && P[0] <= 0.05 && P[1] <= 0.05 && P[2] < dgCTop(P[0], P[1]) && P[2] > DGC.zb - 0.6) return 'crypt';
  if (typeof DGHR !== 'undefined' && sv('lbB', 0) > 0.001 && sv('hMoved', 0) > 0.5 && dgHrtIn(P)) return 'hrt';
  if (typeof DGL !== 'undefined' && sv('lbB', 0) > 0.001 && dgLabIn(P)) return 'lab';
  if (typeof DGOS !== 'undefined' && sv('osB', 0) > 0.001 && dgOssIn(P)) return 'oss';
  if (typeof DGMT !== 'undefined' && sv('mtB', 0) > 0.001 && dgMintIn(P)) return 'mint';
  if (typeof DGFG !== 'undefined' && sv('fgB', 0) > 0.001 && dgForgeIn(P)) return 'forge';
  if (typeof DGAR !== 'undefined' && sv('arB', 0) > 0.001 && dgArmIn(P)) return 'arm';
  return 'tun'; }
function dgInZone(P, zone) { return dgZoneOf(P) === zone; }
const DGSK = [[-6.35, -3.3, DGK.rm.lz, 1], [-7.35, -2.9, DGK.rm.lz, 1], [-4.7, -2.6, DGK.rm.zf, -1], [-0.8, -2.4, DGK.rm.zf, -1], [-0.85, -5.3, DGK.rm.zf, -1]];
const DGFP = { knight: [-6.05, -1.55, DGK.rm.lz], archer: [-6.9, -0.95, DGK.rm.lz], mage: [-7.45, -1.9, DGK.rm.lz] };
function dgActors(zone, t) {
  const out = [], clipS = zone === 'room' ? dgScreen(dgRoomClip()) : zone === 'tun' ? dgSpSlots().map(sl => dgScreen(sl.pts)) : zone === 'vault' ? dgScreen(dgVaultClip()) : zone === 'pass' ? dgScreen(dgPassPoly(sv('dgStair', 1))) : zone === 'pit' && typeof dgPitPolys === 'function' ? dgPitPolys().map(dgScreen) : zone === 'crypt' && typeof dgCryptPolys === 'function' ? dgCryptPolys().map(dgScreen) : zone === 'lab' && typeof dgLabClip === 'function' ? dgScreen(dgLabClip()) : zone === 'hrt' && typeof dgHrtClip === 'function' ? dgScreen(dgHrtClip()) : zone === 'arm' && typeof dgArmClip === 'function' ? dgScreen(dgArmClip()) : zone === 'oss' && typeof dgOssClip === 'function' ? dgScreen(dgOssClip()) : zone === 'forge' && typeof dgForgeClip === 'function' ? dgScreen(dgForgeClip()) : zone === 'mint' && typeof dgMintClip === 'function' ? dgScreen(dgMintClip()) : null, lclip = zone === 'tun' || zone === 'pit' || zone === 'crypt' ? clipS : clipS ? [clipS] : undefined;
  if (ST.zx != null || ST.zu != null) { const zq = ST.zu != null ? dgPathAt(sv('zu', 0)) : null, P = zq ? zq.P : [ST.zx, sv('zy', -0.9), sv('zz', 0)]; if (dgInZone(P, zone) && (zone !== 'tun' || dgSpVis(P) > 0.3)) out.push({ k: P[0] + P[1] + (zone === 'vault' ? Math.max(0, P[2] - DGV.zf) : 0), fn: () => dgZero(P, { t, f: zq && ST.zf == null ? zq.f : sv('zf', 1), run: sv('zrun', 0), ph: ST.zph, ears: sv('zears', 0), look: sv('zlook', 0), looky: sv('zlooky', 0), blink: sv('zblink', 0), mouth: Math.round(sv('zmouth', 0)), fear: sv('zfear', 0), glow: sv('zglow', 1), pop: sv('zpop', 1), hat: sv('zhat', 0), coin: sv('zcoin', 0), urn: sv('zurn', 0), chalk: sv('zchalk', 0), hug: sv('zhug', 0), pick: sv('zpick', 0), sw: sv('zsw', 0), sit: sv('zsit', 0), bang: sv('zbang', 0), tilt: sv('ztilt', 0), wig: sv('zwig', 0), sham: sv('zsham', 0), staff: sv('zstaff', sv('zsham', 0)), eyeV: sv('zeyeV', sv('zsham', 0)), cast: sv('zcast', 0), clip: clipS }) }); }
  if (ST.hu != null && sv('hvis', 1) > 0.01) { const fight = clamp(sv('hfight', 0)), hu = ST.hu;
    ['knight', 'archer', 'mage'].forEach((kind, i) => { const q = dgPathAt(Math.max(0, hu - i * 1.55)), F = DGFP[kind], P = fight > 0 ? [lerp(q.P[0], F[0], fight), lerp(q.P[1], F[1], fight), lerp(q.P[2], F[2], fight)] : q.P; if (!dgInZone(P, zone)) return; const vis = zone === 'tun' ? dgSpVis(P) : 1; if (vis < 0.02) return;
      const atk = fight > 0.5 && sv('hatk', 0) > 0 ? clamp(Math.sin((sv('hatk', 0) + i * 0.33) * 2 * PI) * 1.3) : 0;
      out.push({ k: P[0] + P[1], fn: () => { const r = dgHero(kind, P, { t, f: fight > 0.5 ? 1 : q.f, run: sv('hrun', 0) * (1 - fight), ph: (hu - i * 1.55) * 4.6, a: sv('hvis', 1) * vis, fear: sv('hfear', 0), atk, glint: kind === 'knight' ? sv('hglint', 0) : 0, clip: clipS, lclip });
        if (kind === 'mage' && r && r.tip && atk > 0.55) dgEmitC(clipS, () => { const tg = ip(-6.55, -2.75, DGK.rm.lz + 1.1), a = r.tip; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round';                    // a bolt from the staff
          for (const [w, al] of [[IS * 0.18, 0.35], [IS * 0.05, 1]]) { ctx.beginPath(); ctx.moveTo(a[0], a[1]); for (let j = 1; j <= 6; j++) { const u = j / 6, jt = j < 6 ? IS * 0.32 : 0; ctx.lineTo(lerp(a[0], tg[0], u) + (hash(j + Math.floor(t * 30), 4901) - 0.5) * jt, lerp(a[1], tg[1], u) + (hash(j + Math.floor(t * 30), 4902) - 0.5) * jt); } ctx.strokeStyle = `rgba(150,240,255,${al})`; ctx.lineWidth = Math.max(1, w); ctx.stroke(); }
          glow16(tg, IS * 1.0, '150,240,255', 0.75); ctx.restore(); dgLight(tg, IS * 4, [150, 235, 255], 0.8, lclip); }); } }); }); }
  if (zone === 'room') { const sk = sv('sk', 0), adv = sv('skAdv', 0); if (sk > 0.001 && sv('skHide', 0) < 0.5) DGSK.forEach((S, i) => { const r = clamp(sk * 1.6 - i * 0.15), tgt = i < 2 ? [-6.5, -1.6] : null, P = [S[0] + (tgt ? (tgt[0] - S[0]) * 0.55 * adv : 0), S[1] + (tgt ? (tgt[1] - S[1]) * 0.55 * adv : 0), S[2]];
      out.push({ k: P[0] + P[1], fn: () => dgSkeleton(P, { t, f: i < 2 ? 1 : S[3], rise: r, adv: i < 2 ? adv : adv * 0.5, sd: i * 3.7, eye: sv('skEye', 0), clip: clipS }) }); }); }
  if (typeof dgActorsX === 'function') for (const a of dgActorsX(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsP === 'function') for (const a of dgActorsP(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsC === 'function') for (const a of dgActorsC(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsG === 'function') for (const a of dgActorsG(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsE === 'function') for (const a of dgActorsE(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsH === 'function') for (const a of dgActorsH(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsL === 'function') for (const a of dgActorsL(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsS === 'function') for (const a of dgActorsS(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsQ === 'function') for (const a of dgActorsQ(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsR === 'function') for (const a of dgActorsR(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsT === 'function') for (const a of dgActorsT(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsZ23 === 'function') for (const a of dgActorsZ23(zone, t, clipS, lclip)) out.push(a);
  if (typeof dgActorsZ24 === 'function') for (const a of dgActorsZ24(zone, t, clipS, lclip)) out.push(a);
  return out;
}
// ---------------------------------------------------------------- props of the chamber: bone piles, the loot the heroes left
function dgProps(t, clipS) {
  const out = [], sk = sv('sk', 0), R = DGK.rm;
  DGSK.forEach((S, i) => { const r = clamp(sk * 1.6 - i * 0.15); out.push({ k: S[0] + S[1] - 0.6, fn: () => dgBonePile(S, 1 - clamp(r * 2.2), 4301 + i * 13) }); });
  for (const [x, y, z, sd] of [[-4.5, -5.9, R.zf, 1], [-2.9, -6.0, R.zf, 2], [-7.5, -5.1, R.lz, 3]]) out.push({ k: x + y - 0.6, fn: () => dgBonePile([x, y, z], 0.9, 4400 + sd * 17) });
  const gold = clamp(sv('dgGold', 0)); if (gold > 0.01) out.push({ k: -6.5 - 1.5 - 0.5, fn: () => { const c = [-6.5, -1.5, R.lz]; for (let i = 0; i < 44; i++) { const e = eOutBack(clamp(gold * 2.2 - i * 0.025), 1.6); if (e <= 0) continue; const a = hash(i, 4501) * 6.3, r = Math.sqrt(hash(i, 4502)) * 0.62, lay = Math.floor(hash(i, 4503) * 3), q = ip(c[0] + Math.cos(a) * r * (1 - lay * 0.25), c[1] + Math.sin(a) * r * (1 - lay * 0.25), c[2] + lay * 0.07 * e), rx = IS * 0.085 * e; ctx.beginPath(); ctx.ellipse(q[0], q[1], rx, rx * 0.55, 0, 0, 2 * PI); ctx.fillStyle = i % 4 ? '#f0c038' : '#ffe07a'; ctx.fill(); ctx.strokeStyle = 'rgba(90,56,8,0.9)'; ctx.lineWidth = Math.max(0.4, IS * 0.012); ctx.stroke(); }
      const q = ip(c[0], c[1], c[2] + 0.2); dgLight(q, IS * 2.6, [255, 214, 120], 0.55 * gold, [clipS]); dgEmitC(clipS, () => { for (let i = 0; i < 6; i++) { const u = (t * 0.7 + hash(i, 4511)) % 1, s = ip(c[0] + (hash(i, 4512) - 0.5) * 1.1, c[1] + (hash(i, 4513) - 0.5) * 1.1, c[2] + 0.1 + 0.25 * hash(i, 4514)), r = IS * 0.09 * Math.sin(u * PI) * gold; ctx.strokeStyle = `rgba(255,250,210,${Math.sin(u * PI)})`; ctx.lineWidth = Math.max(0.5, IS * 0.015); ctx.beginPath(); ctx.moveTo(s[0] - r, s[1]); ctx.lineTo(s[0] + r, s[1]); ctx.moveTo(s[0], s[1] - r); ctx.lineTo(s[0], s[1] + r); ctx.stroke(); } }); } });
  const sh = clamp(sv('dgShield', 0)); if (sh > 0.01) out.push({ k: -5.95 - 2.75 - 0.5, fn: () => { const c = ip(-5.95, -2.75, R.lz + 0.03), rx = 0.44 * IRS * IS * eOutBack(sh, 1.4), ry = rx * 0.577;                    // the shield, flat on the stones
      ctx.beginPath(); ctx.ellipse(c[0], c[1] + ry * 0.12, rx, ry, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(0,0,0,0.4)'; ctx.fill();
      ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, 2 * PI); ctx.fillStyle = '#3f62b0'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.5, IS * 0.028); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * 0.82, ry * 0.82, 0, 0, 2 * PI); ctx.fillStyle = '#9ea2ac'; ctx.fill(); ctx.strokeStyle = 'rgba(30,32,44,0.7)'; ctx.lineWidth = Math.max(0.4, IS * 0.015); ctx.stroke();
      for (let i = 0; i < 5; i++) { const a = hash(i, 4521) * 6.3, r = 0.3 + 0.4 * hash(i, 4522); ctx.beginPath(); ctx.moveTo(c[0] + Math.cos(a) * rx * r, c[1] + Math.sin(a) * ry * r); ctx.lineTo(c[0] + Math.cos(a + 0.5) * rx * (r + 0.2), c[1] + Math.sin(a + 0.5) * ry * (r + 0.2)); ctx.strokeStyle = 'rgba(60,62,76,0.6)'; ctx.lineWidth = Math.max(0.4, IS * 0.012); ctx.stroke(); }
      ctx.beginPath(); ctx.ellipse(c[0], c[1] - ry * 0.08, rx * 0.26, ry * 0.26, 0, 0, 2 * PI); ctx.fillStyle = '#d99a33'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.4, IS * 0.018); ctx.stroke(); ctx.beginPath(); ctx.ellipse(c[0] - rx * 0.06, c[1] - ry * 0.16, rx * 0.09, ry * 0.08, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(255,244,200,0.9)'; ctx.fill();
      const gl = clamp(sv('dgGlint', 0)); if (gl > 0.01 && gl < 0.99) dgEmitC(clipS, () => { ctx.save(); ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, ry, 0, 0, 2 * PI); ctx.clip(); ctx.globalCompositeOperation = 'lighter'; const x = c[0] - rx * 1.4 + rx * 2.8 * gl; ctx.beginPath(); ctx.moveTo(x - rx * 0.16, c[1] + ry * 1.2); ctx.lineTo(x + rx * 0.12, c[1] + ry * 1.2); ctx.lineTo(x + rx * 0.62, c[1] - ry * 1.2); ctx.lineTo(x + rx * 0.34, c[1] - ry * 1.2); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.fill(); ctx.restore(); }); } });
  if (typeof dgPropsX === 'function') for (const a of dgPropsX(t, clipS)) out.push(a);
  const outN = sv('dgOut', -1); if (outN >= 0) [[-6.9, -0.8], [-5.9, -1.0], [-7.2, -2.4]].forEach(([x, y], i) => out.push({ k: x + y - 0.5, fn: () => { const a = ip(x, y, R.lz + 0.03), b = ip(x + 0.5, y - 0.12, R.lz + 0.03); line([a, b], DGINK, Math.max(1.2, IS * 0.085)); line([a, b], '#6a4a30', Math.max(0.7, IS * 0.05)); const k = clamp(i + 1 - outN); if (k > 0.02) { dgFlame([b[0], b[1]], IS * 0.36, t, 80 + i, k); dgLight([b[0], b[1] - IS * 0.2], IS * 4.2, [255, 170, 92], 0.85 * k, [clipS]); } else { const u = clamp(outN - i - 1); if (u < 1) dgEmitC(clipS, () => { for (let j = 0; j < 4; j++) { const q = [b[0] + Math.sin(j * 2.1 + t) * IS * 0.1, b[1] - IS * (0.2 + 0.9 * u) - j * IS * 0.12]; ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.08 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(170,170,180,${0.3 * (1 - u)})`; ctx.fill(); } }); } } }));
  return out;
}
