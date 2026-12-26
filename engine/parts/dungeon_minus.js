// =================================================================== INFINITE DUNGEON - Day 21 (24-25 Dec 2026): Minus in the gold egg, the thief of the Legendary Hero
// Votes of Day 20: Instagram batfreak22 (27 likes): "The anti hero is sealed in the egg when it hatches the dungeon champion is released".
//   TikTok ED (2 likes): "Inside the egg should be a half goblin half dragon called minus".
// In the egg (drawn by dgGoldEgg20 through dgMinusX21):  mnX (0..1 we see through the shell: Minus curled up, half goblin half dragon)  mnEye (0..1 his eyes)  mnKey (0..1 a small red keyhole on his chest: the hidden clue)
//   mnSeal (0..1 three rings of runes around the egg: the seal)  mnBl (0..1 the egg strikes: a beam of fire toward the thief)
// The thief: thG (0..1 he creeps up the avenue to the doors, at the gate)  thC (0..1 he creeps through the gold cave to the incubator)  thT (0..1 his hand reaches out)  thBurn (0..1 he burns: ash)
const TH21 = { g0: [0.4, 9.6], g1: [0.15, 2.5], c0: [-61.3, -0.4], c1: [-58.95, -1.55] };

function dgMinusX21(o) {                                                               // called inside the egg's local frame, clipped to the shell (units of the egg; y up is negative)
  const x = clamp(o.xr || 0), ey = clamp(o.eye || 0), mk = clamp(o.mark || 0), t = o.t || 0; if (x <= 0.01 && ey <= 0.01) return;
  ctx.save();
  const g = ctx.createRadialGradient(0, -0.72, 0.05, 0, -0.72, 0.75); g.addColorStop(0, `rgba(255,190,90,${0.95 * x})`); g.addColorStop(0.6, `rgba(230,90,20,${0.9 * x})`); g.addColorStop(1, `rgba(90,20,0,${0.9 * x})`);
  ctx.fillStyle = g; dgEggPath(); ctx.fill();                                            // the shell turns translucent: fire inside, Minus dark against it
  ctx.globalAlpha *= x; ctx.fillStyle = 'rgba(15,4,8,0.95)';
  const br = 1.22 * (1 + 0.025 * Math.sin(t * 3));                                       // he breathes
  ctx.save(); ctx.translate(0, -0.66); ctx.scale(br, br);
  ctx.beginPath(); ctx.ellipse(0.02, 0.18, 0.3, 0.36, 0.25, 0, 7); ctx.fill();            // the body, curled
  ctx.beginPath(); ctx.moveTo(0.22, 0.36); ctx.quadraticCurveTo(0.48, 0.5, 0.36, 0.08); ctx.quadraticCurveTo(0.3, -0.12, 0.42, -0.24); ctx.lineWidth = 0.07; ctx.strokeStyle = 'rgba(15,4,8,0.95)'; ctx.stroke();   // the tail, with its spade
  ctx.beginPath(); ctx.moveTo(0.42, -0.24); ctx.lineTo(0.5, -0.3); ctx.lineTo(0.38, -0.33); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-0.1, -0.02); ctx.quadraticCurveTo(-0.46, -0.36, -0.38, 0.08); ctx.quadraticCurveTo(-0.3, -0.04, -0.24, 0.12); ctx.quadraticCurveTo(-0.2, 0.0, -0.1, 0.06); ctx.closePath(); ctx.fill();   // a folded wing
  ctx.beginPath(); ctx.ellipse(-0.04, -0.28, 0.2, 0.17, -0.2, 0, 7); ctx.fill();          // the head
  ctx.beginPath(); ctx.moveTo(-0.2, -0.3); ctx.lineTo(-0.44, -0.4); ctx.lineTo(-0.2, -0.22); ctx.closePath(); ctx.fill();   // goblin ears
  ctx.beginPath(); ctx.moveTo(0.12, -0.32); ctx.lineTo(0.34, -0.36); ctx.lineTo(0.13, -0.24); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-0.08, -0.42); ctx.quadraticCurveTo(-0.1, -0.58, -0.02, -0.62); ctx.quadraticCurveTo(-0.04, -0.5, 0.0, -0.43); ctx.closePath(); ctx.fill();   // two dragon horns
  ctx.beginPath(); ctx.moveTo(0.04, -0.41); ctx.quadraticCurveTo(0.08, -0.56, 0.16, -0.58); ctx.quadraticCurveTo(0.1, -0.48, 0.09, -0.4); ctx.closePath(); ctx.fill();
  ctx.restore();
  ctx.restore();
  return { eyes: ey, mark: mk };
}

function dgMinusFx21(t, P, k, clipS) {                                                     // screen-space light of Minus: eyes, keyhole, seal rings (P = the egg's base point)
  const ey = clamp(sv('mnEye', 0)), mk = clamp(sv('mnKey', 0)), se = clamp(sv('mnSeal', 0)), xr = clamp(sv('mnX', 0));
  const E = (dx, dy) => { const c = ip(P[0], P[1], P[2]); return [c[0] + dx * IS * k, c[1] + dy * IS * k]; };
  dgEmitC(clipS, () => {
    if (ey > 0.02) for (const [dx, dy] of [[-0.13, -1.0], [0.02, -1.03]]) { glow16(E(dx, dy), IS * k * 0.22, '255,60,20', ey); glow16(E(dx, dy), IS * k * 0.07, '255,240,170', ey); }
    if (mk > 0.02) { glow16(E(0.02, -0.5), IS * k * 0.3, '255,20,40', mk); const c = E(0.02, -0.5), r = IS * k * 0.035; ctx.save(); ctx.fillStyle = `rgba(255,90,90,${mk})`; ctx.beginPath(); ctx.arc(c[0], c[1] - r, r, 0, 7); ctx.moveTo(c[0] - r * 0.6, c[1]); ctx.lineTo(c[0] + r * 0.6, c[1]); ctx.lineTo(c[0], c[1] + r * 2.2); ctx.closePath(); ctx.fill(); ctx.restore(); }
    if (se > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const c = E(0, -0.75);
      for (let i = 0; i < 3; i++) { const rx = IS * k * (0.75 + 0.12 * i), ry = rx * 0.34, rot = [0.35, -0.5, 1.4][i] + t * (0.4 + 0.2 * i) * (i % 2 ? -1 : 1);
        ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, ry, Math.sin(rot) * 0.6, 0, 7); ctx.strokeStyle = `rgba(255,${150 + 40 * i},60,${0.55 * se})`; ctx.lineWidth = Math.max(1, IS * 0.025); ctx.stroke();
        for (let q = 0; q < 6; q++) { const an = q * PI / 5 + t * (1 + i * 0.3); const x = c[0] + Math.cos(an) * rx, y = c[1] + Math.sin(an) * ry; ctx.fillStyle = `rgba(255,230,150,${0.85 * se})`; ctx.fillRect(x - IS * 0.025, y - IS * 0.025, IS * 0.05, IS * 0.05); } }
      glow16(c, IS * k * 1.4, '255,120,40', 0.2 * se); ctx.restore(); }
  });
}

function dgThiefCave21(t, clipS) {
  const c = clamp(sv('thC', 0)), a = clamp(sv('thA', 0)), bu = clamp(sv('thBurn', 0)), bl = clamp(sv('mnBl', 0)), tt = clamp(sv('thT', 0)); if (a <= 0.01) return;
  const u = fgE3(c), P = [lerp(TH21.c0[0], TH21.c1[0], u), lerp(TH21.c0[1], TH21.c1[1], u), DGDC.zf];
  if (bu > 0.3) dgBonePile(P, clamp((bu - 0.3) / 0.5), 21021);
  if (bu < 0.95) dgHero('archer', P, { t, f: 1, k: 1.05, run: c > 0.01 && c < 0.99 ? 0.35 : 0, ph: t * 6, atk: tt * 0.5, a: a * (1 - clamp((bu - 0.45) / 0.5)), pal: 1, fear: clamp(bu * 2), noTorch: 1 });
  const E = ip(INC[0], INC[1], DGDC.zf + (clamp(sv('mnA', 0)) > 0.5 ? 2.55 : 1.5)), H = ip(P[0], P[1], P[2] + 1.1);
  dgEmitC(clipS, () => {
    if (bl > 0.02) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const w = IS * 0.5 * Math.sin(PI * bl);
      ctx.beginPath(); ctx.moveTo(E[0], E[1]); ctx.lineTo(H[0], H[1]); ctx.strokeStyle = `rgba(255,140,40,${0.9 * Math.sin(PI * bl)})`; ctx.lineWidth = Math.max(2, w); ctx.stroke(); ctx.strokeStyle = `rgba(255,250,210,${Math.sin(PI * bl)})`; ctx.lineWidth = Math.max(1, w * 0.35); ctx.stroke();
      const r = IS * 6 * bl; ctx.beginPath(); ctx.ellipse(E[0], E[1], r, r * 0.45, 0, 0, 7); ctx.strokeStyle = `rgba(255,180,90,${0.7 * (1 - bl)})`; ctx.lineWidth = Math.max(1, IS * 0.2); ctx.stroke(); ctx.restore(); }
    if (bu > 0.02 && bu < 0.98) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const k = Math.sin(PI * bu);
      for (let i = 0; i < 9; i++) { const ph = (t * 2.2 + i * 0.37) % 1, x = H[0] + (hash(i, 2121) - 0.5) * IS * 1.0, y = H[1] + IS * 0.9 - ph * IS * 2.6;
        ctx.beginPath(); ctx.ellipse(x, y, IS * 0.22 * (1 - ph), IS * 0.42 * (1 - ph), 0, 0, 7); ctx.fillStyle = `rgba(255,${120 + 80 * ph},40,${0.75 * k * (1 - ph)})`; ctx.fill(); }
      glow16(H, IS * 2.4, '255,130,40', 0.8 * k); ctx.restore(); }
  });
  if (bu > 0.02) dgLight(H, IS * 6 * Math.sin(PI * bu), [255, 140, 50], 0.9, [clipS]);
}

function dgTopM21(t) {                                                                     // the thief at the gate: past the bell, without a sound
  const g = clamp(sv('thG', 0)), a = clamp(sv('thA', 0)); if (a <= 0.01 || g <= 0.001 || g >= 0.999) return [];
  const u = fgE3(g), s = lerp(TH21.g0[0], TH21.g1[0], u), d = lerp(TH21.g0[1], TH21.g1[1], u), P = gtW(s, d, 0);
  return [{ k: gtK(d) + 0.01, fn: () => dgHero('archer', P, { t, f: -1, k: 1.12, run: 0.3, ph: t * 6, a, pal: 1, noTorch: 1 }) }];
}
