// =================================================================== INFINITE DUNGEON · Day 5 (26 Nov 2026): Ginger the golem (vote of @that_one_ginger__, Instagram)
// and Zero's spirit (TikTok: "make him a stand user"; an original design: a giant Zero made of golden light, swinging a golden pick).
// Zero leaves the dungeon, carves the biggest rock on the mountain, draws a circle around it: the rock opens its eyes. Ginger gets one upgrade
// for every hero beaten (night 5: two dwarves with war hammers; Ginger catches the first one's hammer; the spirit flattens the second one).
// ST keys · golem: gx gy gz (or gu on the heroes' way) gf · gA · gCarve 0..1 (rock -> carved) · gChip (chips fly) · gAwake 0..1 (eyes, moss)
//   gFire 0..1 (green cracks) · gWalk · gph · gPunch 0..1 · gCatch 0..1 (raises his far fist, holding gHam) · gHug 0..1 · gUp 0..2 (upgrades) · gUpFx 0..1 · gLook
//   circle on the ground (outside): gcP [x, y, z] · gcDraw · gcFire · gcSmoke · gcA
//   dwarves: wu (the first one, metres on the heroes' way) wGap · w1u/w2u or w1x.. w2x w2y w2z (own position) · wf1 wf2 · wrun · wA1 wA2 · wSw1 wSw2 (one swing 0..1)
//     wHop1 wHop2 (a jump 0..1) · wHam1 wHam2 (holds his hammer) · wDown1 wDown2 (0..1: poof, gone) · wFear · wSneak2 (crouches)
//   spirit: spA 0..1 · spRise 0..1 · spSw (swings the pick, like zsw) · spK (size) · it stands behind Zero
//   hamP [x, y, z] (a hammer on the floor)
const GCOL = { st: '#9a9284', stD: '#6f685d', stL: '#b8b09f', moss: '#d9692a', mossL: '#f2913f', mossD: '#a54a1c', cry: '#7fe6ff', eye: '#ffcf5a' };
function dgHammerL(x, y, ang, s, iron) {                                                     // a war hammer in local units: handle from (x, y) along ang, head at the end
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang); dgLimb(0, 0.12 * s, 0, -0.95 * s, 0.07 * s, '#7a5432');
  ctx.beginPath(); ctx.roundRect(-0.2 * s, -1.12 * s, 0.4 * s, 0.24 * s, 0.04 * s); dgBlobF(iron || '#8e97a6', 0.03 * s);
  ctx.beginPath(); ctx.roundRect(-0.23 * s, -1.1 * s, 0.07 * s, 0.2 * s, 0.02 * s); dgBlobF('#b8c0cc', 0.02 * s); ctx.beginPath(); ctx.roundRect(0.16 * s, -1.1 * s, 0.07 * s, 0.2 * s, 0.02 * s); dgBlobF('#b8c0cc', 0.02 * s);
  ctx.restore(); }
// ---------------------------------------------------------------- Ginger
function dgGolem(P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, k = o.k || 1, a = clamp(o.a ?? 1); if (a <= 0.01) return null;
  const carve = clamp(o.carve ?? 1), body = clamp((carve - 0.62) / 0.16), rock = 1 - clamp((carve - 0.62) / 0.16), dust = carve > 0.5 && carve < 0.95 ? Math.sin(PI * (carve - 0.5) / 0.45) : 0, awake = clamp(o.awake ?? 1), walk = clamp(o.walk || 0), ph = o.ph ?? t * 4;
  const punch = clamp(o.punch || 0), cat = clamp(o.catch || 0), hug = clamp(o.hug || 0), up = clamp(o.up || 0, 0, 2), fire = clamp(o.fire || 0), look = o.look || 0;
  dgShadow(P, 0.85 * k, 0.45 * a);
  const bob = Math.abs(Math.sin(ph)) * 0.05 * walk, sw = Math.sin(ph) * 0.13 * walk, breathe = 0.012 * Math.sin(t * 1.7) * awake;
  let eyesW = null, fistW = null, chest = null; const EG = GCOL.eyeG || '255,200,90', FG = GCOL.fireG || '90,255,140', FR = GCOL.fireRGB || [140, 255, 150];
  const p = dgIn(P, f, k, () => {
    ctx.globalAlpha = a;
    if (rock > 0.01) { ctx.save(); ctx.globalAlpha = a * rock; ctx.beginPath();                                                   // the rock, before he is carved
      const sh = 1 - 0.12 * clamp(carve / 0.6); for (let i = 0; i <= 18; i++) { const an = i / 18 * 2 * PI, r = (1 + 0.12 * (hash(i % 18, 9101) - 0.5)) * sh; const x = Math.cos(an) * 1.05 * r, y = -1.1 * sh + Math.sin(an) * 1.1 * r; i ? ctx.lineTo(x, Math.min(0, y)) : ctx.moveTo(x, Math.min(0, y)); }
      ctx.closePath(); dgBlobF(GCOL.st, 0.04); ctx.beginPath(); ctx.ellipse(-0.3, -1.45, 0.45, 0.25, -0.3, 0, 2 * PI); ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.fill();
      ctx.strokeStyle = 'rgba(40,36,30,0.55)'; ctx.lineWidth = 0.03; const cl = clamp(carve / 0.6);                                   // chisel lines, more and more
      for (let i = 0; i < Math.floor(14 * cl); i++) { const x = -0.8 + 1.6 * hash(i, 9111), y = -1.8 + 1.6 * hash(i, 9112); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 0.25 * (hash(i, 9113) - 0.5), y + 0.3 * hash(i, 9114)); ctx.stroke(); }
      ctx.restore(); }
    if (body <= 0.01) return;
    const pw = clamp(punch / 0.35), ps = clamp((punch - 0.35) / 0.2), idle = (1 - walk) * awake * 0.02 * Math.sin(t * 0.9 + 1.3);
    const lean = (punch > 0 ? -0.09 * eOut3(pw) * (1 - ps) + 0.13 * eOut3(ps) : 0) + 0.07 * eOut3(cat) + 0.05 * hug + idle + clamp(o.lean || 0, -0.4, 0.4);
    ctx.globalAlpha = a * body; ctx.translate(0, -bob - breathe + 0.06 * eOut3(cat) * (1 - cat) * 4 * 0.25); ctx.rotate(lean);
    const fs = 0.23 * (1 + 0.35 * clamp(up)), fistFar = [lerp(lerp(-0.72, 0.62, hug), 1.05, eOut3(cat)), lerp(lerp(-0.72, -1.25, hug), -1.95, eOut3(cat))];
    // far arm (behind)
    const sh0 = [-0.55, -1.62]; dgLimb(sh0[0], sh0[1], lerp(sh0[0] - 0.05, fistFar[0], 0.55), lerp(-1.15, fistFar[1], 0.55), 0.3, GCOL.stD); dgLimb(lerp(sh0[0] - 0.05, fistFar[0], 0.55), lerp(-1.15, fistFar[1], 0.55), fistFar[0], fistFar[1], 0.28, GCOL.stD);
    if (cat > 0.05 && o.ham) dgHammerL(fistFar[0], fistFar[1] + 0.05, 0.55 + 0.9 * (1 - cat), 1.0);
    ctx.beginPath(); ctx.ellipse(fistFar[0], fistFar[1], fs, fs * 0.9, 0, 0, 2 * PI); dgBlobF(GCOL.stD, 0.035);
    // legs
    for (const [x, s] of [[-0.3, -1], [0.3, 1]]) { const fx = x + s * sw; ctx.beginPath(); ctx.roundRect(fx - 0.2, -0.82, 0.4, 0.84, 0.12); dgBlobF(s < 0 ? GCOL.stD : GCOL.st, 0.035); ctx.beginPath(); ctx.ellipse(fx + 0.06, -0.04, 0.27, 0.1, 0, 0, 2 * PI); dgBlobF(GCOL.stD, 0.03); }
    // torso: a broad block, narrow at the hips
    ctx.beginPath(); ctx.moveTo(-0.5, -0.72); ctx.quadraticCurveTo(-0.72, -1.2, -0.7, -1.68); ctx.quadraticCurveTo(-0.62, -1.9, -0.3, -1.92); ctx.lineTo(0.38, -1.92); ctx.quadraticCurveTo(0.7, -1.9, 0.76, -1.66); ctx.quadraticCurveTo(0.74, -1.2, 0.52, -0.72); ctx.quadraticCurveTo(0, -0.62, -0.5, -0.72); ctx.closePath(); dgBlobF(GCOL.st, 0.04);
    ctx.beginPath(); ctx.moveTo(-0.45, -1.78); ctx.quadraticCurveTo(0.05, -1.86, 0.62, -1.76); ctx.lineTo(0.6, -1.5); ctx.quadraticCurveTo(0.05, -1.6, -0.5, -1.52); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,0.1)'; ctx.fill();
    const cracks = [[[-0.3, -1.5], [-0.18, -1.3], [-0.26, -1.08]], [[0.35, -1.45], [0.22, -1.2], [0.36, -0.98]], [[0.0, -0.85], [0.08, -1.0]]];
    for (const c of cracks) { ctx.beginPath(); c.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = fire > 0.02 ? `rgba(${lerp(50, FR[0], fire) | 0},${lerp(44, FR[1], fire) | 0},${lerp(38, FR[2], fire) | 0},0.95)` : 'rgba(50,44,38,0.75)'; ctx.lineWidth = 0.035 + 0.03 * fire; ctx.stroke(); }
    chest = [0.05, -1.3];
    if (up > 1.01) { const u2 = clamp(up - 1); ctx.beginPath(); ctx.arc(chest[0], chest[1], 0.16, 0, 2 * PI); ctx.fillStyle = `rgba(255,200,90,${0.9 * u2})`; ctx.fill(); ctx.strokeStyle = `rgba(90,50,20,${u2})`; ctx.lineWidth = 0.03; ctx.stroke();      // upgrade 2: a rune of gold on his chest
      ctx.beginPath(); ctx.moveTo(chest[0], chest[1] - 0.1); ctx.lineTo(chest[0] + 0.08, chest[1] + 0.06); ctx.lineTo(chest[0] - 0.08, chest[1] + 0.06); ctx.closePath(); ctx.strokeStyle = `rgba(120,60,10,${u2})`; ctx.stroke(); }
    // shoulders: moss, and from upgrade 1, crystals
    const mossK = eOut3(awake);
    for (const [cx, cy] of [[-0.52, -1.9], [0.58, -1.9]]) { if (up > 0.01) { const u1 = eOutBack(clamp(up), 1.6); for (let i = 0; i < 3; i++) { const an = -1.9 + i * 0.4 + (cx > 0 ? 0.25 : -0.25), L = (0.28 + 0.1 * i) * u1, w = 0.06 * u1;
        ctx.beginPath(); ctx.moveTo(cx - w, cy + 0.02); ctx.lineTo(cx + Math.cos(an) * L * 0.25 - w * 0.4, cy + Math.sin(an) * L); ctx.lineTo(cx + w, cy + 0.02); ctx.closePath(); dgBlobF(GCOL.cry, 0.02); } }
      if (mossK > 0.01) for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.arc(cx + (i / 4 - 0.5) * 0.36, cy + 0.03 - 0.03 * Math.sin(i / 4 * PI), 0.065 * mossK * (0.8 + 0.4 * hash(i, 9123)), 0, 7); dgBlobF(i % 3 ? GCOL.moss : GCOL.mossL, 0.018); } }
    // head: a small boulder sunk between the shoulders, ginger moss on top
    const hx = 0.06 + 0.03 * look, hy = -2.1;
    ctx.beginPath(); ctx.moveTo(hx - 0.3, hy + 0.2); ctx.lineTo(hx - 0.34, hy - 0.12); ctx.quadraticCurveTo(hx - 0.3, hy - 0.26, hx - 0.1, hy - 0.27); ctx.lineTo(hx + 0.22, hy - 0.25); ctx.quadraticCurveTo(hx + 0.36, hy - 0.2, hx + 0.35, hy - 0.05); ctx.lineTo(hx + 0.3, hy + 0.2); ctx.quadraticCurveTo(hx, hy + 0.27, hx - 0.3, hy + 0.2); ctx.closePath(); dgBlobF(GCOL.st, 0.04);
    ctx.beginPath(); ctx.moveTo(hx - 0.25, hy - 0.15); ctx.lineTo(hx + 0.25, hy - 0.16); ctx.lineTo(hx + 0.22, hy - 0.06); ctx.lineTo(hx - 0.24, hy - 0.04); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(hx - 0.3, hy + 0.05); ctx.quadraticCurveTo(hx, hy - 0.02, hx + 0.3, hy + 0.05); ctx.strokeStyle = 'rgba(60,54,46,0.6)'; ctx.lineWidth = 0.03; ctx.stroke();       // the brow
    if (mossK > 0.01) { for (let i = 0; i < 9; i++) { const u = i / 8, x = lerp(hx - 0.3, hx + 0.32, u), y = hy - 0.22 - 0.1 * Math.sin(u * PI) * mossK, r = (0.085 + 0.03 * hash(i, 9141)) * mossK; ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); dgBlobF(i % 3 === 1 ? GCOL.mossL : GCOL.moss, 0.022); }
      for (let i = 0; i < 7; i++) { ctx.beginPath(); ctx.arc(hx - 0.24 + 0.08 * i, hy - 0.27 - 0.08 * Math.sin((i + 0.5) / 7 * PI) * mossK, 0.02 * mossK, 0, 7); ctx.fillStyle = GCOL.mossD; ctx.fill(); }
      ctx.beginPath(); ctx.moveTo(hx - 0.3, hy - 0.14); ctx.quadraticCurveTo(hx - 0.36, hy + 0.0, hx - 0.31, hy + 0.08); ctx.lineWidth = 0.05; ctx.strokeStyle = GCOL.moss; ctx.stroke(); }
    eyesW = [[hx - 0.08 + 0.04 * look, hy + 0.06], [hx + 0.14 + 0.04 * look, hy + 0.06]];
    const blink = awake > 0.9 && ((t + 0.7) % 3.7) < 0.13 ? 0.15 : 1;
    for (const e of eyesW) { ctx.beginPath(); ctx.ellipse(e[0], e[1], 0.065, (0.03 + 0.03 * awake) * blink, 0, 0, 2 * PI); ctx.fillStyle = awake > 0.05 ? GCOL.eye : '#2a2620'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.02; ctx.stroke(); }
    if (awake > 0.3 && (o.smile || hug > 0.3)) { ctx.beginPath(); ctx.moveTo(hx - 0.06, hy + 0.17); ctx.quadraticCurveTo(hx + 0.05, hy + 0.23, hx + 0.16, hy + 0.17); ctx.strokeStyle = 'rgba(40,34,28,0.9)'; ctx.lineWidth = 0.03; ctx.stroke(); }
    // near arm: hanging, punching forward, or hugging
    const pf = punch > 0 ? (ps > 0 ? [lerp(0.28, 1.45, eOut3(ps)), lerp(-1.5, -1.42, ps)] : [lerp(0.72, 0.28, eOut3(pw)), lerp(-0.72, -1.5, eOut3(pw))]) : [0.72 + 0.03 * Math.sin(t * 0.9), -0.72],
      pe = punch > 0 ? (ps > 0 ? [lerp(0.35, 1.05, ps), lerp(-1.25, -1.5, ps)] : [lerp(0.82, 0.35, pw), lerp(-1.15, -1.25, pw)]) : [0.82, -1.15];
    const sh1 = [0.6, -1.62], fistN = [lerp(pf[0], 0.82, hug), lerp(pf[1], -1.12, hug)], el = [lerp(pe[0], 0.95, hug), lerp(pe[1], -1.25, hug)];
    dgLimb(sh1[0], sh1[1], el[0], el[1], 0.32, GCOL.st); dgLimb(el[0], el[1], fistN[0], fistN[1], 0.3, GCOL.st);
    ctx.beginPath(); ctx.ellipse(fistN[0], fistN[1], fs, fs * 0.9, 0, 0, 2 * PI); dgBlobF(GCOL.st, 0.035); ctx.beginPath(); ctx.ellipse(fistN[0] - fs * 0.25, fistN[1] - fs * 0.3, fs * 0.4, fs * 0.25, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(255,255,255,0.15)'; ctx.fill();
    fistW = fistN;
  });
  const s = IS * k, Wp = q => [p[0] + q[0] * s * f, p[1] + (q[1] - bob) * s];
  if (body > 0.3 && awake > 0.05 && eyesW) dgEmitC(o.clip, () => { for (const e of eyesW) glow16(Wp(e), s * 0.32, EG, 0.8 * awake * a); });
  if (fire > 0.02) dgEmitC(o.clip, () => glow16(Wp([0.05, -1.2]), s * 1.6, FG, 0.45 * fire * a));
  if (up > 1.01 && chest) dgEmitC(o.clip, () => glow16(Wp(chest), s * 0.5, '255,200,90', 0.6 * clamp(up - 1) * a));
  if (punch > 0.35 && punch < 0.62 && fistW) { const F = Wp(fistW), B = Wp([0.3, -1.5]); dgEmitC(o.clip, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(B[0], B[1]); ctx.lineTo(F[0], F[1]); ctx.strokeStyle = 'rgba(255,240,210,0.35)'; ctx.lineWidth = s * 0.35; ctx.stroke(); ctx.restore(); }); }
  const ufx = clamp(o.upFx || 0); if (ufx > 0.001 && ufx < 0.999) dgEmitC(o.clip, () => { const c = Wp([0.05, -1.3]); glow16(c, s * (1.2 + 1.6 * ufx), '255,220,120', 0.9 * Math.sin(PI * ufx) * a);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const an = i / 14 * 2 * PI, r = s * (0.5 + 1.6 * ufx); ctx.beginPath(); ctx.arc(c[0] + Math.cos(an) * r, c[1] + Math.sin(an) * r * 0.8, Math.max(1, s * 0.05 * (1 - ufx)), 0, 7); ctx.fillStyle = `rgba(255,236,170,${1 - ufx})`; ctx.fill(); } ctx.restore(); });
  if (dust > 0.01) dgEmitC(o.clip, () => { for (let i = 0; i < 18; i++) { const an = hash(i, 9151) * 2 * PI, r = s * (0.5 + 0.9 * hash(i, 9152)) * (0.6 + 0.6 * dust), q = [p[0] + Math.cos(an) * s * 0.9, p[1] - s * (0.5 + 1.2 * hash(i, 9153)) + Math.sin(an) * s * 0.3];
    ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 7); ctx.fillStyle = `rgba(${200 + 30 * hash(i, 9154) | 0},${192 + 30 * hash(i, 9154) | 0},${176 + 30 * hash(i, 9154) | 0},${0.85 * dust})`; ctx.fill(); } });
  const ch = o.chip || 0; if (ch > 0.001) dgEmitC(o.clip, () => { for (let i = 0; i < 10; i++) { const u = (t * 2.2 + hash(i, 9131)) % 1, sx = (hash(i, 9132) - 0.5) * 1.6, q = Wp([sx * 0.6 + sx * u, -1.4 + 0.6 * hash(i, 9133) - 1.2 * u + 1.6 * u * u]);      // chips of stone
    ctx.beginPath(); ctx.rect(q[0], q[1], Math.max(1, s * 0.06), Math.max(1, s * 0.05)); ctx.fillStyle = `rgba(190,182,166,${ch * (1 - u)})`; ctx.fill(); } });
  return { p, fist: fistW ? Wp(fistW) : null };
}
// ---------------------------------------------------------------- the dwarves: short, wide, a huge beard, an iron cap, a war hammer
function dgDwarf(P, o) {
  o = o || {}; const f = o.f || 1, t = o.t || 0, k = o.k || 1, a = clamp(o.a ?? 1); if (a <= 0.01) return null;
  const run = clamp(o.run || 0), ph = o.ph ?? t * 10, swg = clamp(o.sw || 0), hop = clamp(o.hop || 0), fear = clamp(o.fear || 0), sneak = clamp(o.sneak || 0), ham = o.ham ?? 1, pal = o.pal || 0;
  const beard = pal ? ['#c9c4bc', '#9e978c'] : ['#d2672a', '#9c4318'], tunic = pal ? '#4a6a8a' : '#7a3a3a';
  dgShadow(P, 0.42 * k, 0.4 * a * (1 - 0.5 * Math.sin(PI * hop)));
  const jump = Math.sin(PI * hop) * 0.75, bob = Math.abs(Math.sin(ph)) * 0.05 * run, sw = Math.sin(ph) * 0.12 * run, shake = fear * 0.012 * Math.sin(t * 55);
  let lamp = null;
  const p = dgIn(P, f, k, () => {
    const fly = clamp(o.fly || 0), sq = clamp(o.squash || 0); ctx.globalAlpha = a;
    if (fly > 0) { ctx.translate(-2.4 * eOut3(fly), -1.3 * Math.sin(PI * Math.min(1, fly * 1.2))); ctx.translate(0, -0.6); ctx.rotate(-fly * 5.5); ctx.translate(0, 0.6); }
    if (sq > 0) ctx.scale(1 + 0.7 * sq, 1 - 0.78 * sq);
    ctx.translate(shake, -bob - jump + 0.18 * sneak); ctx.rotate(0.12 * run + 0.25 * sneak - 0.25 * hop * (1 - hop) * 4 * 0.3);
    for (const [x, s] of [[-0.12, -1], [0.12, 1]]) { const fx = x + s * sw + (hop > 0 ? s * 0.06 : 0); dgLimb(x, -0.34, fx, -0.08, 0.14, '#4a3a2c'); ctx.beginPath(); ctx.ellipse(fx + 0.05, -0.05, 0.14, 0.07, 0, 0, 2 * PI); dgBlobF('#3a2a1e'); }
    ctx.beginPath(); ctx.moveTo(-0.3, -0.32); ctx.quadraticCurveTo(-0.4, -0.65, -0.3, -0.86); ctx.lineTo(0.32, -0.86); ctx.quadraticCurveTo(0.42, -0.65, 0.32, -0.32); ctx.closePath(); dgBlobF(tunic, 0.03);   // a barrel of a body
    ctx.beginPath(); ctx.rect(-0.33, -0.42, 0.66, 0.08); ctx.fillStyle = '#3a2a1e'; ctx.fill(); ctx.beginPath(); ctx.rect(-0.05, -0.44, 0.1, 0.12); dgBlobF('#e0b040', 0.02);
    lamp = [-0.22, -0.4]; ctx.beginPath(); ctx.roundRect(lamp[0] - 0.05, lamp[1], 0.1, 0.13, 0.02); dgBlobF('#ffd27a', 0.02);                        // a little lantern on his belt
    // the hammer, two hands: on his shoulder (0), up over his head (0.5), slammed down in front (1)
    const an = swg < 0.5 ? lerp(-0.6, -2.7, eOut3(swg / 0.5)) : lerp(-2.7, -4.6, Math.pow((swg - 0.5) / 0.5, 2)), hx = 0.12 + 0.12 * Math.cos(an + 2.4), hy = -0.62 + 0.1 * Math.sin(an + 2.4);
    if (ham > 0.5) { dgHammerL(hx, hy, an + PI / 2 + PI, 0.9); }
    dgLimb(-0.24, -0.78, hx - 0.02, hy, 0.11, tunic); dgLimb(0.26, -0.78, hx + 0.03, hy + 0.02, 0.11, tunic); ctx.beginPath(); ctx.arc(hx, hy, 0.07, 0, 7); dgBlobF('#e2a77c');
    ctx.beginPath(); ctx.ellipse(0.04, -1.0, 0.2, 0.19, 0, 0, 2 * PI); dgBlobF('#e2a77c', 0.024);                                                  // face
    ctx.beginPath(); ctx.moveTo(-0.17, -0.98); ctx.quadraticCurveTo(-0.24, -0.6, 0.0, -0.44); ctx.quadraticCurveTo(0.28, -0.56, 0.25, -0.98); ctx.quadraticCurveTo(0.05, -0.9, -0.17, -0.98); ctx.closePath(); dgBlobF(beard[0], 0.026);   // the beard
    ctx.strokeStyle = beard[1]; ctx.lineWidth = 0.02; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-0.08 + 0.08 * i, -0.86); ctx.quadraticCurveTo(-0.06 + 0.07 * i, -0.66, -0.02 + 0.05 * i, -0.52); ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(0.17, -0.99, 0.05, 0.045, 0, 0, 2 * PI); dgBlobF('#d0906a', 0.02);                                             // nose
    ctx.beginPath(); ctx.arc(0.08, -1.04, 0.022 * (1 + 0.5 * fear), 0, 7); ctx.fillStyle = '#1a1210'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(0.0, -1.1); ctx.lineTo(0.15, -1.08 - 0.03 * fear); ctx.strokeStyle = beard[1]; ctx.lineWidth = 0.035; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.2, -1.02); ctx.bezierCurveTo(-0.22, -1.28, 0.3, -1.3, 0.28, -1.02); ctx.closePath(); dgBlobF('#8e97a6', 0.026);    // iron cap
    ctx.beginPath(); ctx.rect(-0.22, -1.06, 0.52, 0.05); dgBlobF('#6e7686', 0.02); ctx.beginPath(); ctx.rect(0.13, -1.06, 0.035, 0.12); dgBlobF('#6e7686', 0.015);
  });
  const s = IS * k, L = [p[0] + lamp[0] * s * f, p[1] + (lamp[1] - jump) * s];
  if (a > 0.3) { dgLight(L, IS * 3.2, [255, 200, 130], 0.6 * a, o.lclip); dgEmitC(o.clip, () => glow16(L, s * 0.35, '255,210,140', 0.6 * a)); }
  return { p };
}
// ---------------------------------------------------------------- Zero's spirit: a giant Zero of golden light, behind him, with a golden pick
let SPCV = null;
function dgSpirit(P, o) {
  const a = clamp(o.a || 0); if (a <= 0.01) return; const rise = eOut3(clamp(o.rise ?? 1)), keep = ctx, W = keep.canvas.width, H = keep.canvas.height;
  if (!SPCV || SPCV.width !== W || SPCV.height !== H) SPCV = new OffscreenCanvas(W, H);
  const g = SPCV.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H); g.setTransform(keep.getTransform());
  const Q = [P[0], P[1], P[2] - 0.8 * (1 - rise)], shd = dgShadow, emit = dgEmit, lit = dgLight;
  ctx = g; dgShadow = () => {}; dgEmit = () => {}; dgLight = () => {};
  try { dgZero(Q, { t: o.t, f: o.f || 1, k: (o.k || 3.2) * (0.55 + 0.45 * rise), mouth: o.mouth ?? 2, ears: 1, glow: 0, pick: 1, sw: o.sw || 0, look: 0.4 }); } finally { ctx = keep; dgShadow = shd; dgEmit = emit; dgLight = lit; }
  const c = ip(Q[0], Q[1], Q[2] + 1.6 * (o.k || 3.2) * 0.5);
  dgLight(c, IS * 9, [255, 214, 130], 1.1 * a, o.lclip);
  dgEmit(() => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = 'blur(10px) grayscale(1) sepia(1) saturate(4) brightness(1.7)'; ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.55 * a; ctx.drawImage(SPCV, 0, 0);
    ctx.filter = 'grayscale(1) sepia(0.8) saturate(2.6) brightness(1.75)'; ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.58 * a; ctx.drawImage(SPCV, 0, 0);
    ctx.filter = 'blur(2px) grayscale(1) sepia(1) saturate(3) brightness(1.9)'; ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.3 * a; ctx.drawImage(SPCV, 0, 0); ctx.restore();
    if (o.front) { const em = dgEmit, lt = dgLight; dgEmit = fn => fn(); dgLight = () => {}; try { o.front(); } finally { dgEmit = em; dgLight = lt; } } });      // Zero (and his foe) stay in front of the spirit
  dgEmit(() => { glow16(c, IS * 4.5, '255,210,110', 0.4 * a); ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 16; i++) { const u = (o.t * (0.4 + 0.3 * hash(i, 9201)) + hash(i, 9202)) % 1, x = c[0] + (hash(i, 9203) - 0.5) * IS * 3, y = c[1] + IS * 1.5 - u * IS * 4;
    ctx.beginPath(); ctx.arc(x, y, Math.max(0.8, IS * 0.05 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(255,230,160,${a * (1 - u)})`; ctx.fill(); } ctx.restore(); });
}
// ---------------------------------------------------------------- a magic circle drawn on the grass, outside
function dgGroundCircle(S, dr, fi, a, t, clip) {
  if (a <= 0.01) return; const R = 2.1, pts = (r, a0, a1, n) => { const o = []; for (let i = 0; i <= n; i++) { const an = lerp(a0, a1, i / n); o.push(ip(S[0] + r * Math.cos(an), S[1] + r * Math.sin(an), S[2] + 0.01)); } return o; };
  const col = fi > 0.02 ? `rgba(${lerp(240, 130, fi) | 0},255,${lerp(240, 160, fi) | 0},0.95)` : 'rgba(244,242,232,0.95)';
  ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const strokeP = (P, w) => { if (P.length < 2) return; ctx.beginPath(); P.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = 'rgba(20,30,20,0.45)'; ctx.lineWidth = w * 1.9; ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); };
  if (dr > 0.001) strokeP(pts(R, -PI / 2, -PI / 2 + 2 * PI * dr, Math.max(2, Math.round(64 * dr))), Math.max(1.2, IS * 0.09));
  const ru = clamp((dr - 0.55) / 0.45); if (ru > 0.01) { strokeP(pts(R * 0.72, 0, 2 * PI * ru, Math.max(2, Math.round(48 * ru))), Math.max(1, IS * 0.06));
    for (let i = 0; i < Math.floor(12 * ru); i++) { const an = i / 12 * 2 * PI; strokeP([ip(S[0] + Math.cos(an) * R * 0.76, S[1] + Math.sin(an) * R * 0.76, S[2]), ip(S[0] + Math.cos(an + 0.12) * R * 0.94, S[1] + Math.sin(an + 0.12) * R * 0.94, S[2]), ip(S[0] + Math.cos(an + 0.24) * R * 0.76, S[1] + Math.sin(an + 0.24) * R * 0.76, S[2])], Math.max(0.8, IS * 0.045)); } }
  ctx.restore();
  if (fi > 0.02) { const c = ip(S[0], S[1], S[2]); dgLight([c[0], c[1] - IS * 0.6], IS * 9, [110, 255, 150], 0.8 * fi * a, clip);
    for (let i = 0; i < 14; i++) { const an = i / 14 * 2 * PI + 0.2, q = ip(S[0] + Math.cos(an) * R, S[1] + Math.sin(an) * R, S[2]); dgGreenFlame(q, IS * 0.5 * fi * (0.8 + 0.4 * hash(i, 9301)), t, 9300 + i, a, clip); } }
}
function dgImpact(P, u, clip) { const q = ip(P[0], P[1], P[2]), s = IS, e = eOut3(u);
  ctx.save(); ctx.strokeStyle = `rgba(30,24,20,${0.8 * (1 - u * 0.5)})`; ctx.lineWidth = Math.max(1, s * 0.04); for (let i = 0; i < 6; i++) { const an = i / 6 * 2 * PI + 0.4; ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(q[0] + Math.cos(an) * s * 0.9 * Math.min(1, u * 3), q[1] + Math.sin(an) * s * 0.45 * Math.min(1, u * 3)); ctx.stroke(); } ctx.restore();
  dgEmitC(clip, () => { ctx.save(); ctx.beginPath(); ctx.ellipse(q[0], q[1], s * (0.4 + 1.8 * e), s * (0.2 + 0.9 * e), 0, 0, 2 * PI); ctx.strokeStyle = `rgba(230,220,200,${0.8 * (1 - u)})`; ctx.lineWidth = Math.max(1.5, s * 0.12 * (1 - u)); ctx.stroke();
    for (let i = 0; i < 10; i++) { const an = i / 10 * 2 * PI, r = s * (0.3 + 1.6 * e), y = q[1] - s * 1.2 * Math.sin(PI * Math.min(1, u * 1.3)) * hash(i, 9401); ctx.beginPath(); ctx.arc(q[0] + Math.cos(an) * r, y + Math.sin(an) * r * 0.4, Math.max(1, s * 0.07 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(200,190,170,${1 - u})`; ctx.fill(); }
    ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 5; i++) { const an = i / 5 * 2 * PI + u * 3, r = s * (0.6 + 0.6 * e); glow16([q[0] + Math.cos(an) * r, q[1] - s * 0.9 + Math.sin(an) * r * 0.4], s * 0.25, '255,230,150', 0.9 * (1 - u)); } ctx.restore(); }); }
// ---------------------------------------------------------------- the actors of Day 5
function dgActorsG(zone, t, clipS, lclip) {
  const out = [];
  if (ST.gcP != null && zone === 'surf') { const S = ST.gcP; out.push({ k: S[0] + S[1] - 4.5, fn: () => dgGroundCircle(S, sv('gcDraw', 0), sv('gcFire', 0), sv('gcA', 1), t, clipS) });
    const sm = clamp(sv('gcSmoke', 0)); if (sm > 0.001 && sm < 0.999) out.push({ k: S[0] + S[1] + 3, fn: () => { const c = ip(S[0], S[1], S[2]); for (let i = 0; i < 22; i++) { const an = hash(i, 9311) * 2 * PI, u = clamp(sm * 1.3 - hash(i, 9312) * 0.3), r = IS * (0.4 + 0.9 * u) * (0.7 + 0.5 * hash(i, 9313)), q = [c[0] + Math.cos(an) * IS * 1.8 * u, c[1] - IS * (0.3 + 2.6 * u) * (0.6 + 0.6 * hash(i, 9314)) + Math.sin(an) * IS * 0.4];
      ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 7); ctx.fillStyle = `rgba(${150 + 40 * hash(i, 9315) | 0},${160 + 40 * hash(i, 9315) | 0},${150 + 30 * hash(i, 9315) | 0},${0.7 * Math.sin(PI * Math.min(1, sm * 1.1))})`; ctx.fill(); } } }); }
  if (ST.gx != null || ST.gu != null) { const q = ST.gu != null ? dgPathAt(sv('gu', 0)) : { P: [ST.gx, sv('gy', 0), sv('gz', 0)], f: 1 }, vis = dgVisIn(q.P, zone);
    if (vis >= 0.3 && sv('gA', 1) > 0.01) { const f = ST.gf != null ? sv('gf', 1) : q.f; out.push({ k: q.P[0] + q.P[1] + 0.03, fn: () => dgGolem(q.P, { t, f, a: sv('gA', 1) * vis, carve: sv('gCarve', 1), chip: sv('gChip', 0), awake: sv('gAwake', 1), fire: sv('gFire', 0), walk: sv('gWalk', 0), ph: sv('gph', t * 4),
      punch: sv('gPunch', 0), catch: sv('gCatch', 0), ham: sv('gHam', 0) > 0.5, hug: sv('gHug', 0), lean: sv('gLean', 0), up: sv('gUp', 0), upFx: sv('gUpFx', 0), look: sv('gLook', 0), smile: sv('gSmile', 0) > 0.5, clip: clipS, lclip }) }); } }
  if (ST.wu != null || ST.w1x != null || ST.w2x != null || ST.w1u != null || ST.w2u != null) { const gap = sv('wGap', 1.3);
    [1, 2].forEach(i => { const a = sv('wA' + i, 1); if (a <= 0.01) return; let P, f;
      if (ST['w' + i + 'x'] == null && ST.wu == null && ST['w' + i + 'u'] == null) return;
      if (ST['w' + i + 'x'] != null) { P = [sv('w' + i + 'x', 0), sv('w' + i + 'y', 0), sv('w' + i + 'z', 0)]; f = sv('wf' + i, 1); }
      else { const u = ST['w' + i + 'u'] != null ? sv('w' + i + 'u', 0) : sv('wu', 0) - (i - 1) * gap, q = dgPathAt(u), sd = sv('wSide', 0); P = sd ? [q.P[0] - 0.92 * sd, q.P[1] - 0.92 * sd, q.P[2]] : q.P; f = ST['wf' + i] != null ? sv('wf' + i, 1) : q.f; }
      const vis = dgVisIn(P, zone); if (vis < 0.3) return; const dn = clamp(sv('wDown' + i, 0));
      if (dn < 0.35) out.push({ k: P[0] + P[1] + 0.01 * i, fn: () => dgDwarf(P, { t, f, k: 1, a: a * vis * (1 - clamp((dn - 0.2) / 0.15)), run: sv('wrun' + i, sv('wrun', 0)), ph: t * 10 + i * 1.7, sw: sv('wSw' + i, 0), hop: sv('wHop' + i, 0), ham: sv('wHam' + i, 1), fear: sv('wFear' + i, sv('wFear', 0)), sneak: i === 2 ? sv('wSneak2', 0) : 0, fly: sv('wFly' + i, 0), squash: sv('wSq' + i, 0), pal: i - 1, clip: clipS, lclip }) });
      const fl = clamp(sv('wFly' + i, 0)), PP = fl > 0 ? [P[0] - 1.7 * f * fl * 0.7, P[1] + 1.7 * f * fl * 0.7, P[2]] : P;
      if (dn > 0.001 && dn < 0.999) out.push({ k: P[0] + P[1] + 0.5, fn: () => dgPoof(PP, dn, clipS) });
      const hit = clamp(sv('wHit' + i, 0)); if (hit > 0.001 && hit < 0.999) out.push({ k: PP[0] + PP[1] + 0.6, fn: () => dgImpact(PP, hit, clipS) });
      if (dn >= 0.6) out.push({ k: P[0] + P[1] - 0.1, fn: () => { const q = ip(PP[0], PP[1], PP[2]); ctx.save(); ctx.translate(q[0], q[1]); ctx.scale(IS, IS); ctx.lineCap = 'round'; ctx.beginPath(); ctx.ellipse(0, -0.05, 0.3, 0.12, 0, 0, 2 * PI); ctx.fillStyle = '#8e97a6'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.03; ctx.stroke(); ctx.restore(); } });   // his iron cap, left behind
    }); }
  if (ST.hamP != null && dgVisIn(ST.hamP, zone) >= 0.3 && sv('hamA', 1) > 0.01) { const P = ST.hamP; out.push({ k: P[0] + P[1] - 0.05, fn: () => { const q = ip(P[0], P[1], P[2]); ctx.save(); ctx.translate(q[0], q[1]); ctx.scale(IS, IS); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; dgHammerL(-0.4, -0.08, 1.35, 0.85); ctx.restore(); } }); }
  if (sv('spA', 0) > 0.01 && ST.zx != null) { const Z = [ST.zx, sv('zy', 0), sv('zz', 0)], P = [Z[0] - 0.55, Z[1] - 0.55, Z[2]]; if (dgZoneOf(Z) === zone) out.push({ k: P[0] + P[1] - 0.3, fn: () => dgSpirit(P, { t, f: sv('spF', sv('zf', 1)), a: sv('spA', 0), rise: sv('spRise', 1), sw: sv('spSw', 0), k: sv('spK', 3.2), mouth: Math.round(sv('spMouth', 2)), clip: clipS, lclip,
      front: () => { if (ST.w2x != null && sv('wA2', 1) > 0.01 && sv('wDown2', 0) < 0.35) { const W2 = [sv('w2x', 0), sv('w2y', 0), sv('w2z', 0)]; dgDwarf(W2, { t, f: sv('wf2', 1), a: sv('wA2', 1) * (1 - clamp((sv('wDown2', 0) - 0.2) / 0.15)), sw: sv('wSw2', 0), ham: sv('wHam2', 1), fear: sv('wFear2', sv('wFear', 0)), sneak: sv('wSneak2', 0), squash: sv('wSq2', 0), run: sv('wrun2', sv('wrun', 0)), ph: t * 10 + 3.4, pal: 1 }); }
        dgZero(Z, { t, f: sv('zf', 1), ears: sv('zears', 0), look: sv('zlook', 0), looky: sv('zlooky', 0), mouth: Math.round(sv('zmouth', 0)), fear: sv('zfear', 0), glow: sv('zglow', 1), pop: sv('zpop', 1), bang: sv('zbang', 0), hug: sv('zhug', 0), wig: sv('zwig', 0) }); } }) }); }
  return out;
}
