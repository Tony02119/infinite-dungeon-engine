// =================================================================== INFINITE DUNGEON · Day 12 (9 Dec 2026): the egg hatches, the spirits come back, Zero becomes King of the Spirits
// Vote of Day 11: Instagram @jacopo.dm12 (18 likes): "Day 2 of asking to make the egg of the dragon hatch, and then add a make zero the king of the spirits".
// In the chamber of the Heart (the egg on its nest of embers since Day 7): the cracks spread, light pours out, the shell bursts in slow motion, a baby dragon climbs out.
// His first look is for Zero. His first sneeze of fire singes Kars. Then every hero who ever died in the dungeon comes back as a spirit and circles the dragon, swords raised;
// Zero steps in: "Kneel." A shockwave; they kneel; a crown of blue fire forms on his head.
// ST keys · hatch: htB (0..1: 0..0.45 the cracks and the light, 0.45..0.55 the burst, 0.55..1 the dragon climbs out) htT (seconds since the burst: the shell pieces fly)
//   baby dragon: bdP ([x, y, z], default the egg) bdF (facing) bdS (size, 1) bdA (alpha) bdLook (0..1 head up, to Zero) bdBlink (0..1) bdFlap (0..1 the little wings flap)
//     bdSneeze (0..1 a puff of fire from the snout) bdSleep (0..1 eyes shut, curled) bdSh (0..1 on Zero's shoulder) bdRoar (0..1 mouth open, a squeak)
//   spirits: spB (0..1 they rise out of the floor) spK (0..1 they kneel) spAtk (0..1 swords raised at the dragon) spC ([x, y]) spRx spRy spN (number drawn, 15)
//   knW (0..1 the shockwave of "Kneel", from Zero) · crB (0..1 the crown of blue fire on Zero's head) · kBurn (0..1 Kars singed: soot and smoke)
function dgHatchShell(P, u, T, t) {                                                           // the shell: the bottom half stays in the nest; the top bursts in pieces
  const c = ip(P[0], P[1], P[2]), s = IS * sv('egS', 1);
  ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(s, s); ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(-0.5, -0.55); for (let i = 0; i <= 10; i++) { const x = -0.5 + i * 0.1, y = -0.55 - (i % 2 ? 0.12 : 0) - 0.04 * Math.sin(i * 1.7); ctx.lineTo(x, y); }
  ctx.ellipse(0, -0.62, EGW, 0.62, 0, 0.12, PI - 0.12); ctx.closePath();
  const g = ctx.createLinearGradient(0, -0.7, 0, 0); g.addColorStop(0, '#d8602a'); g.addColorStop(1, '#5a1420'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.035; ctx.stroke();
  ctx.beginPath(); ctx.ellipse(0, -0.6, 0.44, 0.1, 0, 0, 2 * PI); ctx.fillStyle = `rgba(255,${(200 + 40 * Math.sin(t * 6)) | 0},120,0.85)`; ctx.fill(); ctx.restore();
  if (T > 0 && T < 3.2) for (let i = 0; i < 9; i++) {                                         // the pieces of the top
    const an = -PI * (0.08 + 0.84 * hash(i, 1201)), v = 2.2 + 2.4 * hash(i, 1202), x = Math.cos(an) * v * T * 0.6, y = Math.sin(an) * v * T * 0.6 + 2.6 * T * T, sp = (hash(i, 1203) - 0.5) * 9 * T;
    const q = [c[0] + x * IS * 0.5, c[1] - IS * 1.2 + y * IS * 0.5]; ctx.save(); ctx.globalAlpha = clamp(1.6 - T * 0.5); ctx.translate(q[0], q[1]); ctx.rotate(sp); ctx.scale(IS * 0.3, IS * 0.3);
    ctx.beginPath(); ctx.moveTo(-0.5, 0.2); ctx.lineTo(-0.2, -0.45); ctx.lineTo(0.35, -0.3); ctx.lineTo(0.5, 0.25); ctx.lineTo(0, 0.4); ctx.closePath(); ctx.fillStyle = i % 2 ? '#a8282c' : '#7a1820'; ctx.fill(); ctx.strokeStyle = 'rgba(255,200,90,0.8)'; ctx.lineWidth = 0.06; ctx.stroke(); ctx.restore(); }
}
function dgRays(c, n, R, a, t, col) {                                                         // shafts of light out of the cracks
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) { const an = -PI / 2 + (i - (n - 1) / 2) * 0.32 + 0.06 * Math.sin(t * 2 + i), L = R * (0.7 + 0.3 * Math.sin(t * 3 + i * 2)), w = 0.07 + 0.04 * hash(i, 1211);
    const g = ctx.createLinearGradient(c[0], c[1], c[0] + Math.cos(an) * L, c[1] + Math.sin(an) * L); g.addColorStop(0, `rgba(${col},${0.55 * a})`); g.addColorStop(1, `rgba(${col},0)`);
    ctx.beginPath(); ctx.moveTo(c[0], c[1]); ctx.lineTo(c[0] + Math.cos(an - w) * L, c[1] + Math.sin(an - w) * L); ctx.lineTo(c[0] + Math.cos(an + w) * L, c[1] + Math.sin(an + w) * L); ctx.closePath(); ctx.fillStyle = g; ctx.fill(); }
  ctx.restore();
}
// ---------------------------------------------------------------- the baby dragon: red scales and gold veins like the egg, a big round head, huge amber eyes, tiny wings
function dgBabyDragon(P, o) {
  o = o || {}; const t = o.t || 0, f = o.f || 1, k = o.k || 1, a = clamp(o.a ?? 1); if (a <= 0.01 || k <= 0.01) return null;
  const look = clamp(o.look || 0), blink = clamp(o.blink || 0), flap = clamp(o.flap || 0), sneeze = clamp(o.sneeze || 0), sleep = clamp(o.sleep || 0), roar = clamp(o.roar || 0);
  if (!o.noShadow) dgShadow(P, 0.4 * k, 0.4 * a);
  const c = ip(P[0], P[1], P[2]); let eye = null;
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(c[0], c[1]); ctx.scale(IS * k * f, IS * k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const br = 0.012 * Math.sin(t * 3.1) * (1 - sleep * 0.5), lw = 0.035, RED = '#cc3240', RED2 = '#8e1c2a', GOLD = '#ffcf5a';
  const out = (fill) => { ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.stroke(); };
  // tail
  ctx.beginPath(); ctx.moveTo(-0.2, -0.18); ctx.quadraticCurveTo(-0.62, -0.05 + 0.04 * Math.sin(t * 2.6), -0.66, -0.32 - 0.05 * Math.sin(t * 2.6)); ctx.lineWidth = 0.14; ctx.strokeStyle = DGINK; ctx.stroke(); ctx.lineWidth = 0.09; ctx.strokeStyle = RED; ctx.stroke();
  ctx.beginPath(); const tq = [-0.66, -0.32 - 0.05 * Math.sin(t * 2.6)]; ctx.moveTo(tq[0], tq[1] - 0.1); ctx.lineTo(tq[0] - 0.1, tq[1] + 0.02); ctx.lineTo(tq[0] + 0.06, tq[1] + 0.06); ctx.closePath(); out(RED2);
  // wings (behind)
  const wf = flap * Math.sin(t * 26) * 0.6 + 0.15;
  for (const [dx, sh] of [[-0.06, 0.78], [0.04, 1]]) { ctx.save(); ctx.translate(-0.08 + dx, -0.56 + br); ctx.rotate(-0.4 - wf); ctx.scale(sh, sh);
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-0.1, -0.38); ctx.quadraticCurveTo(-0.24, -0.3, -0.34, -0.16); ctx.quadraticCurveTo(-0.22, -0.12, -0.2, -0.02); ctx.quadraticCurveTo(-0.1, -0.06, 0, 0); out(sh < 1 ? '#6a1420' : '#9a2a36');
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-0.1, -0.38); ctx.strokeStyle = '#f0b050'; ctx.lineWidth = 0.025; ctx.stroke(); ctx.restore(); }
  // feet
  for (const x of [-0.12, 0.12]) { ctx.beginPath(); ctx.ellipse(x, -0.03, 0.09, 0.05, 0, 0, 2 * PI); out(RED2); }
  // body
  ctx.beginPath(); ctx.ellipse(0, -0.34 + br, 0.3, 0.3 + br, 0, 0, 2 * PI); const gb = ctx.createRadialGradient(-0.08, -0.45, 0.05, 0, -0.34, 0.36); gb.addColorStop(0, '#e8505a'); gb.addColorStop(1, RED2); out(gb);
  ctx.beginPath(); ctx.ellipse(0.1, -0.3 + br, 0.15, 0.22, 0.15, 0, 2 * PI); ctx.fillStyle = '#f6c886'; ctx.fill(); for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(0.0, -0.44 + i * 0.07 + br); ctx.quadraticCurveTo(0.1, -0.42 + i * 0.07 + br, 0.22, -0.46 + i * 0.07 + br); ctx.strokeStyle = 'rgba(160,90,40,0.5)'; ctx.lineWidth = 0.015; ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(-0.22, -0.5); ctx.quadraticCurveTo(-0.12, -0.38, -0.2, -0.22); ctx.moveTo(-0.12, -0.6); ctx.quadraticCurveTo(-0.04, -0.5, -0.1, -0.4); ctx.strokeStyle = GOLD; ctx.lineWidth = 0.022; ctx.globalAlpha *= 0.85; ctx.stroke(); ctx.globalAlpha /= 0.85;
  // arms
  ctx.beginPath(); ctx.ellipse(0.2, -0.32 + br, 0.06, 0.1, -0.5, 0, 2 * PI); out(RED);
  // head (looks up at Zero with "look")
  ctx.save(); ctx.translate(0.12, -0.66 + br); ctx.rotate(-0.42 * look + 0.25 * sleep + 0.05 * Math.sin(t * 1.7)); ctx.translate(0, -0.08);
  for (const [x, s] of [[-0.14, 1], [0.02, 0.85]]) { ctx.beginPath(); ctx.moveTo(x, -0.18); ctx.quadraticCurveTo(x - 0.1 * s, -0.36 * s, x - 0.16 * s, -0.36 * s); ctx.quadraticCurveTo(x - 0.06, -0.26, x + 0.06, -0.2); ctx.closePath(); out('#f2e2bc'); }
  ctx.beginPath(); ctx.arc(0, 0, 0.26, 0, 2 * PI); const gh = ctx.createRadialGradient(-0.06, -0.08, 0.04, 0, 0, 0.3); gh.addColorStop(0, '#ec5a62'); gh.addColorStop(1, RED2); out(gh);
  ctx.beginPath(); ctx.ellipse(0.22, 0.07, 0.15, 0.11, 0.1, 0, 2 * PI); out('#d8464e');                                                       // the snout
  ctx.beginPath(); ctx.arc(0.32, 0.03, 0.018, 0, 7); ctx.arc(0.29, 0.06, 0.016, 0, 7); ctx.fillStyle = '#3a0a12'; ctx.fill();
  if (roar > 0.02) { ctx.beginPath(); ctx.ellipse(0.24, 0.14, 0.09, 0.05 + 0.05 * roar, 0.15, 0, 2 * PI); out('#5a0a18'); } else { ctx.beginPath(); ctx.moveTo(0.1, 0.13); ctx.quadraticCurveTo(0.22, 0.17, 0.33, 0.1); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.02; ctx.stroke(); }
  const ex = 0.06, ey = -0.05, er = 0.115, shut = Math.max(blink, sleep);
  if (shut > 0.6) { ctx.beginPath(); ctx.arc(ex, ey, er * 0.8, 0.15 * PI, 0.85 * PI); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.025; ctx.stroke(); }
  else { ctx.save(); ctx.translate(ex, ey); ctx.scale(1, 1 - shut); ctx.beginPath(); ctx.arc(0, 0, er, 0, 7); out('#ffb830'); ctx.beginPath(); ctx.arc(0.02 + 0.02 * look, -0.01 - 0.03 * look, er * 0.55, 0, 7); ctx.fillStyle = '#1a0a08'; ctx.fill();
    ctx.beginPath(); ctx.arc(-0.03, -0.05, er * 0.3, 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); ctx.beginPath(); ctx.arc(0.04, 0.03, er * 0.13, 0, 7); ctx.fill(); ctx.restore(); }
  const m = ctx.getTransform(); eye = [m.e / dpr + 0.3 * IS * k, m.f / dpr];
  const snout = [(m.a * 0.34 + m.c * 0.06 + m.e) / dpr, (m.b * 0.34 + m.d * 0.06 + m.f) / dpr];
  ctx.restore();
  ctx.restore();
  if (sneeze > 0.01) {                                                                         // a puff of fire out of the snout
    const L = IS * k * (0.3 + 1.1 * sneeze), dir = f;
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 9; i++) { const u = (i + 1) / 9, x = snout[0] + dir * L * u, y = snout[1] - IS * k * 0.08 * Math.sin(u * PI) + IS * k * 0.05 * (hash(i, 1221) - 0.5), r = IS * k * (0.05 + 0.13 * u) * (1 - 0.6 * Math.max(0, sneeze - 0.7) / 0.3);
      const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(255,240,170,${0.9 * (1 - u * 0.5)})`); g.addColorStop(0.5, `rgba(255,130,30,${0.7 * (1 - u * 0.4)})`); g.addColorStop(1, 'rgba(200,40,10,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
    ctx.restore(); }
  if (sleep > 0.5) { const q = [c[0] + IS * k * 0.3 * f, c[1] - IS * k * 1.05]; ctx.save(); ctx.globalAlpha = clamp((sleep - 0.5) * 2) * (0.6 + 0.4 * Math.sin(t * 2)); ctx.fillStyle = '#e8f0ff'; ctx.font = `400 ${Math.max(8, IS * k * 0.22)}px Anton`; ctx.fillText('z', q[0], q[1] - IS * 0.1 * ((t * 0.8) % 1)); ctx.font = `400 ${Math.max(6, IS * k * 0.15)}px Anton`; ctx.fillText('z', q[0] + IS * k * 0.14, q[1] - IS * k * 0.2 - IS * 0.1 * ((t * 0.8 + 0.5) % 1)); ctx.restore(); }
  return eye;
}
// ---------------------------------------------------------------- the spirits of the dead heroes: translucent, cyan, a sword each; they rise, circle the dragon, then kneel
function dgSpiritH(P, o) {
  const t = o.t || 0, a = clamp(o.a ?? 1), f = o.f || 1, kn = clamp(o.kneel || 0), atk = clamp(o.atk || 0), sd = o.sd || 0, kind = o.kind || 0; if (a <= 0.01) return;
  const bob = 0.06 * Math.sin(t * 2.2 + sd * 3), c = ip(P[0], P[1], P[2] + 0.15 + bob * (1 - kn)), h = 1.0 - 0.38 * kn;
  ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(IS * f, IS); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha *= a;
  const g = ctx.createLinearGradient(0, -1.6 * h, 0, 0.1); g.addColorStop(0, 'rgba(170,240,255,0.75)'); g.addColorStop(0.7, 'rgba(90,190,255,0.45)'); g.addColorStop(1, 'rgba(60,140,255,0)');
  ctx.save(); ctx.rotate(0.35 * kn);
  ctx.beginPath(); ctx.moveTo(-0.22, -1.15 * h); ctx.quadraticCurveTo(-0.3, -0.7 * h, -0.18 - 0.05 * Math.sin(t * 3 + sd), 0.05); ctx.quadraticCurveTo(0, -0.1 + 0.05 * Math.sin(t * 4 + sd), 0.18 + 0.05 * Math.sin(t * 3.4 + sd), 0.05);
  ctx.quadraticCurveTo(0.3, -0.7 * h, 0.22, -1.15 * h); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
  ctx.beginPath(); ctx.arc(0.02, -1.36 * h, 0.17, 0, 7); ctx.fillStyle = 'rgba(180,245,255,0.7)'; ctx.fill();                                 // the head
  if (kind % 3 === 0) { ctx.beginPath(); ctx.moveTo(-0.17, -1.4 * h); ctx.lineTo(0.2, -1.42 * h); ctx.lineTo(0.18, -1.26 * h); ctx.strokeStyle = 'rgba(220,255,255,0.8)'; ctx.lineWidth = 0.04; ctx.stroke(); }   // a helmet visor
  else if (kind % 3 === 1) { ctx.beginPath(); ctx.moveTo(-0.2, -1.3 * h); ctx.lineTo(0.02, -1.72 * h); ctx.lineTo(0.22, -1.3 * h); ctx.fillStyle = 'rgba(140,220,255,0.5)'; ctx.fill(); }   // a mage's hood
  for (const x of [0.06, 0.14]) { ctx.beginPath(); ctx.arc(x, -1.37 * h + 0.03 * kn, 0.025, 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); }
  ctx.restore();
  const sw = kn > 0.5 ? [0.32, -0.2, 0.32, 0.25] : [0.18, -0.85 * h, 0.18 + 0.5 * Math.sin(0.4 + 0.9 * atk), -0.85 * h - 0.5 * Math.cos(0.4 + 0.9 * atk) - 0.2];
  ctx.beginPath(); ctx.moveTo(sw[0], sw[1]); ctx.lineTo(sw[2], sw[3]); ctx.strokeStyle = 'rgba(200,250,255,0.9)'; ctx.lineWidth = 0.05; ctx.stroke(); ctx.beginPath(); ctx.moveTo(sw[0] - 0.08, sw[1] + (kn > 0.5 ? 0.06 : 0.02)); ctx.lineTo(sw[0] + 0.08, sw[1]); ctx.lineWidth = 0.05; ctx.stroke();
  ctx.restore();
}
function dgCrownB(p, s, a, t) {                                                               // a crown of blue fire, p = the top of the head on screen
  ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(s, s); ctx.globalAlpha *= a;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(0, -0.1, 0, 0, -0.1, 0.7); g.addColorStop(0, 'rgba(80,170,255,0.45)'); g.addColorStop(1, 'rgba(40,90,255,0)'); ctx.fillStyle = g; ctx.fillRect(-0.8, -0.9, 1.6, 1.4); ctx.restore();
  ctx.beginPath(); ctx.ellipse(0, 0, 0.34, 0.1, 0, 0, 2 * PI); ctx.strokeStyle = '#1a3a8a'; ctx.lineWidth = 0.1; ctx.stroke(); ctx.strokeStyle = '#7fd8ff'; ctx.lineWidth = 0.06; ctx.stroke();
  for (let i = 0; i < 5; i++) { const x = -0.28 + i * 0.14, hgt = (i === 2 ? 0.46 : i % 2 ? 0.3 : 0.36) * (0.85 + 0.15 * Math.sin(t * 9 + i * 1.7)), w = 0.07;
    ctx.beginPath(); ctx.moveTo(x - w, 0.0); ctx.quadraticCurveTo(x - w * 0.6, -hgt * 0.6, x + 0.02 * Math.sin(t * 7 + i), -hgt); ctx.quadraticCurveTo(x + w * 0.6, -hgt * 0.6, x + w, 0.0); ctx.closePath();
    const fg = ctx.createLinearGradient(0, 0, 0, -hgt); fg.addColorStop(0, '#1e6ad8'); fg.addColorStop(0.6, '#4fb8ff'); fg.addColorStop(1, '#d8f6ff'); ctx.fillStyle = fg; ctx.fill(); ctx.strokeStyle = 'rgba(10,30,90,0.8)'; ctx.lineWidth = 0.025; ctx.stroke(); }
  ctx.restore();
}
function dgActorsH(zone, t, clipS) {
  const out = []; if (!ST.egP) return out; const E = ST.egP; if (dgZoneOf([E[0], E[1], E[2] + 0.2]) !== zone) return out;
  const hb = clamp(sv('htB', 0)), T = sv('htT', 0), k0 = E[0] + E[1] + 1.0;
  if (hb > 0.001) {
    const c = ip(E[0], E[1], E[2] + 0.75 * sv('egS', 1));
    if (hb < 0.5) out.push({ k: k0 + 0.02, fn: () => { const a = clamp(hb / 0.45); dgRays(c, 7, IS * (1.5 + 2.5 * a), a, t, '255,210,120'); } });
    else out.push({ k: k0, fn: () => dgHatchShell(E, hb, T, t) });
    if (hb > 0.43 && hb < 0.7) out.push({ k: 90, fn: () => { const u = clamp((hb - 0.43) / 0.27); ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], IS * 6 * u + 1); g.addColorStop(0, `rgba(255,230,160,${0.9 * (1 - u)})`); g.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = g; ctx.fillRect(c[0] - IS * 7, c[1] - IS * 7, IS * 14, IS * 14); ctx.restore(); } });
  }
  const bdOn = hb > 0.52 || ST.bdP != null;
  if (bdOn) {
    const up = clamp((hb - 0.52) / 0.4), shld = clamp(sv('bdSh', 0)), Z = ST.zx != null ? [sv('zx', 0), sv('zy', 0), sv('zz', 0)] : null;
    let P = ST.bdP || [E[0], E[1] + 0.05, E[2] + 0.25 + 0.35 * up]; if (shld > 0 && Z) { const S = [Z[0] + 0.2, Z[1] - 0.52, Z[2] + 0.92]; P = [lerp(P[0], S[0], shld), lerp(P[1], S[1], shld), lerp(P[2], S[2], shld)]; }
    const upL = clamp(sv('bdUp', 0)); if (upL > 0 && Z) { const U = [Z[0] + 0.22, Z[1] - 0.22, Z[2] + 1.8], e = upL * upL * (3 - 2 * upL); P = [lerp(P[0], U[0], e), lerp(P[1], U[1], e), lerp(P[2], U[2], e)]; }
    const ks = sv('bdS', 1) * (ST.bdP ? 1 : 0.55 + 0.45 * up) * (1 - 0.3 * shld) * (1 + 0.15 * upL);
    const jet = clamp(sv('bdJet13', 0)); if (jet > 0.001 && ST.jetT13) out.push({ k: 94, fn: () => dgJet13(P, ks, jet, t) });
    out.push({ k: (upL > 0.3 && Z ? Z[0] + Z[1] + 0.08 : shld > 0.5 && Z ? Z[0] + Z[1] - 0.02 : k0 + 0.05), fn: () => dgBabyDragon(P, { t, f: sv('bdF', -1), k: ks, a: sv('bdA', 1), look: sv('bdLook', 0), blink: sv('bdBlink', 0) || (Math.sin(t * 1.3) > 0.985 ? 1 : 0), flap: sv('bdFlap', 0), sneeze: sv('bdSneeze', 0), sleep: sv('bdSleep', 0), roar: sv('bdRoar', 0), noShadow: shld > 0.3 }) });
  }
  const sb = clamp(sv('spB', 0));
  if (sb > 0.001) { const C = ST.spC || [E[0] - 0.5, E[1] - 1.0], rx = sv('spRx', 2.7), ry = sv('spRy', 2.0), N = Math.round(sv('spN', 15)), kn = clamp(sv('spK', 0)), atk = clamp(sv('spAtk', 0));
    for (let i = 0; i < N; i++) { const an = (i / N) * 2 * PI + 0.25 * Math.sin(t * 0.3) * (1 - kn), P = [C[0] + Math.cos(an) * rx, Math.min(-0.35, C[1] + Math.sin(an) * ry), E[2]];
      const rise = clamp(sb * 1.6 - (i / N) * 0.6), f = Math.cos(an) > 0 ? -1 : 1, kd = clamp(kn * 1.4 - (i % 5) * 0.08);
      out.push({ k: P[0] + P[1] + 0.2, fn: () => { ctx.save(); const cut = ip(P[0], P[1], P[2] - 0.05); ctx.beginPath(); ctx.rect(cut[0] - IS * 2, cut[1] - IS * 4, IS * 4, IS * 4 * 1.0 + IS * 0.05); ctx.clip();
        dgSpiritH([P[0], P[1], P[2] - 1.7 * (1 - rise)], { t, a: 0.25 + 0.75 * rise, f, kneel: kd, atk: atk * (1 - kd), sd: i * 1.37, kind: i }); ctx.restore(); } }); }
    out.push({ k: 91, fn: () => { const c = ip(C[0], C[1], E[2]); ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], IS * 5); g.addColorStop(0, `rgba(80,180,255,${0.18 * sb})`); g.addColorStop(1, 'rgba(40,90,255,0)'); ctx.fillStyle = g; ctx.fillRect(c[0] - IS * 6, c[1] - IS * 6, IS * 12, IS * 12); ctx.restore(); } }); }
  const kw = clamp(sv('knW', 0));
  if (kw > 0.001 && kw < 0.999 && ST.zx != null) out.push({ k: 92, fn: () => { const z = ip(sv('zx', 0), sv('zy', 0), sv('zz', 0)); ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (const d of [0, 0.12]) { const u = clamp(kw - d); if (u <= 0) continue; ctx.beginPath(); ctx.ellipse(z[0], z[1], IS * 7 * u * C30 * 1.15, IS * 7 * u * S30 * 1.15, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(150,230,255,${0.85 * (1 - u)})`; ctx.lineWidth = IS * 0.18 * (1 - u) + 1; ctx.stroke(); }
    ctx.restore(); } });
  const cb = clamp(sv('crB', 0));
  if (cb > 0.001 && ST.zx != null) { const Z = [sv('zx', 0), sv('zy', 0), sv('zz', 0)]; out.push({ k: Z[0] + Z[1] + 0.03, fn: () => { const p = ip(Z[0] - 0.02 * sv('zf', 1), Z[1], Z[2] + sv('crH', 1.42)), s = IS * 0.78 * eOutBack(cb, 1.6);
    if (cb < 0.6) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const an = i / 14 * 2 * PI + t * 2, r = IS * 1.6 * (1 - cb / 0.6); ctx.beginPath(); ctx.arc(p[0] + Math.cos(an) * r, p[1] + Math.sin(an) * r * 0.5, IS * 0.05, 0, 7); ctx.fillStyle = 'rgba(170,240,255,0.9)'; ctx.fill(); } ctx.restore(); }
    dgCrownB(p, s, clamp(cb * 2), t); } }); }
  const kb = clamp(sv('kBurn', 0));
  if (kb > 0.01 && ST.kx != null) { const K = [sv('kx', 0), sv('ky', 0), sv('kz', 0)]; out.push({ k: K[0] + K[1] + 0.5, fn: () => { const c = ip(K[0], K[1], K[2] + 0.35); ctx.save();
    for (let i = 0; i < 6; i++) { const u = (t * 0.7 + i / 6) % 1, x = c[0] + IS * 0.25 * Math.sin(i * 2.1 + t), y = c[1] - IS * (0.1 + 0.9 * u); ctx.beginPath(); ctx.arc(x, y, IS * (0.07 + 0.12 * u), 0, 7); ctx.fillStyle = `rgba(40,36,40,${0.55 * kb * (1 - u)})`; ctx.fill(); }
    ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.arc(c[0], c[1] + IS * 0.15, IS * 0.34, 0, 7); ctx.fillStyle = `rgba(90,80,80,${0.6 * kb})`; ctx.fill(); ctx.restore(); } }); }
  const TQf = ST.torch13, TQ = [];                                                               // Day 13: standing torches around the chamber (flat x,y,z list), lit one by one by One's fire
  if (Array.isArray(TQf)) for (let i = 0; i + 2 < TQf.length; i += 3) TQ.push([TQf[i], TQf[i + 1], TQf[i + 2]]);
  if (TQ.length) { const lt = sv('trq13', 0); TQ.forEach((q, i) => out.push({ k: q[0] + q[1] + 0.3, fn: () => dgTorch13(q, clamp(lt - i), t, i) }));
    const dk = clamp(sv('dark13', 0)); if (dk > 0.001) { const fr = TQ.length ? clamp(lt / TQ.length) : 0;
      out.push({ k: 95, fn: () => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(40,34,70,${dk * (1 - 0.8 * fr)})`; ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height); ctx.restore(); } });
      out.push({ k: 96, fn: () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; TQ.forEach((q, i) => { const l = clamp(lt - i); if (l <= 0) return; const c = ip(q[0], q[1], q[2] + 1.75), g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], IS * 3.2);
        g.addColorStop(0, `rgba(255,170,80,${0.35 * l * dk})`); g.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = g; ctx.fillRect(c[0] - IS * 3.2, c[1] - IS * 3.2, IS * 6.4, IS * 6.4); }); ctx.restore(); } }); } }
  const cv = clamp(sv('carve13', 0));
  if (cv > 0.001 && ST.carveP) { const C = ST.carveP; out.push({ k: C[0] + C[1] + 0.6, fn: () => dgCarve13(C, cv, t) }); }
  return out;
}

// ---------------------------------------------------------------- Day 13: the naming of One
function dgTorch13(q, l, t, i) {                                                                 // a standing iron torch; l = 0 dark .. 1 burning
  const b = ip(q[0], q[1], q[2]), top = ip(q[0], q[1], q[2] + 1.6), lw = Math.max(0.6, IS * 0.05);
  ctx.save(); ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(top[0], top[1]); ctx.strokeStyle = '#1a1620'; ctx.lineWidth = lw * 2.6; ctx.stroke(); ctx.strokeStyle = '#4a4250'; ctx.lineWidth = lw * 1.2; ctx.stroke();
  ctx.beginPath(); ctx.ellipse(b[0], b[1], IS * 0.22, IS * 0.11, 0, 0, 2 * PI); ctx.fillStyle = '#2a2430'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(top[0] - IS * 0.2, top[1] - IS * 0.02); ctx.lineTo(top[0] + IS * 0.2, top[1] - IS * 0.02); ctx.lineTo(top[0] + IS * 0.1, top[1] + IS * 0.14); ctx.lineTo(top[0] - IS * 0.1, top[1] + IS * 0.14); ctx.closePath(); ctx.fillStyle = '#3a3240'; ctx.fill(); ctx.strokeStyle = '#120e16'; ctx.lineWidth = lw * 0.6; ctx.stroke();
  if (l > 0.01) { const fl = 1 + 0.12 * Math.sin(t * 17 + i * 3) + 0.08 * Math.sin(t * 29 + i), h = IS * 0.55 * l * fl, w = IS * 0.2 * (0.6 + 0.4 * l);
    ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(top[0], top[1] - h * 0.3, 0, top[0], top[1] - h * 0.3, IS * 1.1); g.addColorStop(0, `rgba(255,190,90,${0.55 * l})`); g.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(top[0], top[1] - h * 0.3, IS * 1.1, 0, 7); ctx.fill();
    ctx.globalCompositeOperation = 'source-over';
    for (const [k, col] of [[1, '#ff6a1a'], [0.68, '#ffb43a'], [0.38, '#fff2b0']]) { ctx.beginPath(); ctx.moveTo(top[0] - w * k, top[1]); ctx.quadraticCurveTo(top[0] - w * k * 0.9, top[1] - h * k * 0.6, top[0] + Math.sin(t * 9 + i) * w * 0.3, top[1] - h * k); ctx.quadraticCurveTo(top[0] + w * k * 0.9, top[1] - h * k * 0.6, top[0] + w * k, top[1]); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); }
    if (l < 1) { ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.arc(top[0], top[1] - h * 0.4, IS * 0.5 * (1 - l) + IS * 0.1, 0, 7); ctx.fillStyle = `rgba(255,230,160,${0.8 * (1 - l)})`; ctx.fill(); } }
  ctx.restore();
}
function dgJet13(P, ks, u, t) {                                                                  // One's first real fire: a jet from his mouth to ST.jetT13, sweeping along ST.jetT13b
  const T0 = ST.jetT13, T1 = ST.jetT13b || T0, sw = clamp(sv('jetS13', 0)), tg = [lerp(T0[0], T1[0], sw), lerp(T0[1], T1[1], sw), lerp(T0[2], T1[2], sw)];
  const f = sv('bdF', -1), m = ip(P[0] + 0.0, P[1], P[2] + 0.42 * ks), e = ip(tg[0], tg[1], tg[2]), dx = e[0] - m[0], dy = e[1] - m[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, grow = clamp(u * 2.2);
  const ex = m[0] + dx * grow, ey = m[1] + dy * grow; ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (const [wd, col, a] of [[IS * 0.55, '255,90,20', 0.55], [IS * 0.32, '255,170,60', 0.8], [IS * 0.13, '255,245,200', 0.95]]) {
    ctx.beginPath(); ctx.moveTo(m[0] + nx * wd * 0.15, m[1] + ny * wd * 0.15); ctx.quadraticCurveTo(m[0] + dx * grow * 0.5 + nx * wd * (1 + 0.2 * Math.sin(t * 20)), m[1] + dy * grow * 0.5 + ny * wd, ex, ey);
    ctx.quadraticCurveTo(m[0] + dx * grow * 0.5 - nx * wd, m[1] + dy * grow * 0.5 - ny * wd * (1 + 0.2 * Math.sin(t * 23)), m[0] - nx * wd * 0.15, m[1] - ny * wd * 0.15); ctx.closePath(); ctx.fillStyle = `rgba(${col},${a * clamp(u * 4) * (u > 0.85 ? (1 - u) / 0.15 : 1)})`; ctx.fill(); }
  for (let i = 0; i < 16; i++) { const k = (t * 2.3 + i / 16) % 1, px = m[0] + dx * grow * k + nx * IS * 0.4 * Math.sin(i * 2.7 + t * 5) * k, py = m[1] + dy * grow * k + ny * IS * 0.4 * Math.cos(i * 1.9 + t * 4) * k;
    ctx.beginPath(); ctx.arc(px, py, IS * (0.05 + 0.06 * (1 - k)), 0, 7); ctx.fillStyle = `rgba(255,${(180 + 60 * (1 - k)) | 0},90,${0.7 * (1 - k) * clamp(u * 4)})`; ctx.fill(); }
  ctx.restore();
}
function dgCarve13(C, a, t) {                                                                    // the hidden clue: an old man carved in the stone of the dais, holding the red crystal
  const p = ip(C[0], C[1], C[2]), s = IS * 0.55; ctx.save(); ctx.globalAlpha = a; ctx.translate(p[0], p[1]); ctx.transform(1, -0.5 * 0.0, 0, 1, 0, 0);
  ctx.beginPath(); ctx.roundRect(-s * 1.1, -s * 1.5, s * 2.2, s * 1.9, s * 0.12); ctx.fillStyle = '#6a6070'; ctx.fill(); ctx.strokeStyle = '#2a2430'; ctx.lineWidth = Math.max(1, s * 0.06); ctx.stroke();
  ctx.beginPath(); ctx.roundRect(-s * 0.95, -s * 1.35, s * 1.9, s * 1.6, s * 0.1); ctx.fillStyle = '#7d7384'; ctx.fill();
  ctx.strokeStyle = '#3a3240'; ctx.lineWidth = Math.max(1, s * 0.07); ctx.lineCap = 'round';
  ctx.beginPath(); ctx.arc(-s * 0.15, -s * 0.78, s * 0.34, 0, 2 * PI); ctx.stroke();                                        // head
  ctx.beginPath(); ctx.moveTo(-s * 0.42, -s * 0.62); ctx.quadraticCurveTo(-s * 0.35, -s * 0.05, -s * 0.15, 0); ctx.quadraticCurveTo(s * 0.05, -s * 0.05, s * 0.12, -s * 0.62); ctx.stroke();   // beard
  ctx.beginPath(); ctx.moveTo(-s * 0.3, -s * 0.84); ctx.lineTo(-s * 0.2, -s * 0.84); ctx.moveTo(-s * 0.08, -s * 0.84); ctx.lineTo(s * 0.02, -s * 0.84); ctx.stroke();   // closed eyes
  ctx.beginPath(); ctx.moveTo(s * 0.12, -s * 0.35); ctx.quadraticCurveTo(s * 0.4, -s * 0.3, s * 0.48, -s * 0.55); ctx.stroke();                             // the arm, raised
  const g = [s * 0.55, -s * 0.78]; ctx.beginPath(); ctx.moveTo(g[0], g[1] - s * 0.22); ctx.lineTo(g[0] + s * 0.13, g[1]); ctx.lineTo(g[0], g[1] + s * 0.22); ctx.lineTo(g[0] - s * 0.13, g[1]); ctx.closePath(); ctx.fillStyle = '#e0283c'; ctx.fill(); ctx.strokeStyle = '#5a0a14'; ctx.lineWidth = Math.max(1, s * 0.04); ctx.stroke();
  ctx.globalCompositeOperation = 'lighter'; const gl = ctx.createRadialGradient(g[0], g[1], 0, g[0], g[1], s * 0.6); gl.addColorStop(0, `rgba(255,60,80,${0.6 + 0.3 * Math.sin(t * 6)})`); gl.addColorStop(1, 'rgba(255,40,60,0)'); ctx.fillStyle = gl; ctx.fillRect(g[0] - s * 0.6, g[1] - s * 0.6, s * 1.2, s * 1.2);
  ctx.restore();
}
